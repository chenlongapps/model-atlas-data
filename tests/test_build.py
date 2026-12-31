from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import tomllib
import unittest
from unittest.mock import patch

from scripts.build import ROOT, main


MODEL = '''schema = 2
name = "Example"
description = "Example model"
open_weights = false
release_date = "2026-10-01"

[modalities]
input = ["text", "image/png"]
output = ["text"]

[capabilities]
tools = { supported = true }
reasoning = { supported = false }
temperature = true

[limit]
context = 128_000
output = 8_192
'''
RESULT = '''
[[benchmarks]]
name = "Example Bench"
score = 42.10
version = "1.0"
metric = "accuracy"
dataset = "full set"
variant = "without tools"
harness = "Example Harness"
source = "https://example.com/results"
date = "2026-10-01"
'''
DEFINITION = '''id = "example-bench"
name = "Example Bench"
version = "1.0"
category = "reasoning"
description = "Example benchmark"
metric = "accuracy"
unit = "percent"
higher_is_better = true
url = "https://example.com/bench"
'''
LOCALE = '''[model.descriptions]
"lab/example" = "模型描述。"
[benchmark.description]
"example-bench" = "评测描述。"
'''


class BuildTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.root = self.base / "repo"
        self.output = self.root / "dist"
        self.write("models/lab/example.toml", MODEL + RESULT)
        self.write("config/labs.toml", '[display_names]\nlab = "Lab.AI"')
        self.write("benchmarks/filename-need-not-match-id.toml", DEFINITION)
        self.write("i18n/zh-CN.toml", LOCALE)

    def write(self, path, content):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(content, bytes):
            target.write_bytes(content)
        else:
            target.write_text(content, encoding="utf-8")
        return target

    def run_build(self, *args):
        stdout, stderr = StringIO(), StringIO()
        with redirect_stdout(stdout), redirect_stderr(stderr):
            code = main(["--root", str(self.root), *args])
        return code, stdout.getvalue(), stderr.getvalue()

    def read_json(self, path, output=None):
        return json.loads(((output or self.output) / path).read_text(encoding="utf-8"))

    def assert_failure(self, message):
        # Validation/serialization failures must not replace even one existing artifact.
        old = self.write("dist/models.json", b"old models\n")
        code, stdout, stderr = self.run_build()
        self.assertEqual(code, 1, stderr)
        self.assertEqual(stdout, "")
        self.assertIn(message, stderr)
        self.assertEqual(old.read_bytes(), b"old models\n")
        self.assertFalse((self.output / "benchmarks.json").exists())
        return stderr

    def test_lab_registry_is_required_and_exact(self):
        (self.root / "config/labs.toml").unlink()
        self.assert_failure("config/labs.toml")
        for entry in ('', 'lab = ""', 'lab = "  "', 'lab = " A"', 'lab = "a\\nb"',
                      'lab = 1', 'lab = {}', 'lab = "A"\nlab = "B"', '"bad/id" = "A"',
                      'lab = "A"\nprovider = "B"', 'Lab = "A"'):
            with self.subTest(entry=entry):
                self.write("config/labs.toml", "[display_names]\n" + entry)
                self.assert_failure("config/labs.toml")
        self.write("config/labs.toml", '[display_names]\nlab = "Lab.AI"')
        self.write("models/new/model.toml", MODEL)
        self.assert_failure("missing LAB IDs ['new']")

    def test_model_cannot_override_lab_name(self):
        self.write("models/lab/example.toml", MODEL + '\n[metadata.modelatlas]\nlab_display_name="Override"')
        self.assert_failure("generated from config/labs.toml")

    def test_selection_uses_numeric_versions_and_preserves_full_catalog(self):
        for version in ("1.9", "1.10"):
            self.write(f"benchmarks/bench-{version}.toml",
                       DEFINITION.replace("example-bench", f"bench-{version}").replace("1.0", version))
        self.write("config/benchmark-selection.toml", '''
[[benchmarks]]
name = "Example Bench"
version = "latest"
[[benchmarks]]
id = "example-bench"
''')
        code, _, stderr = self.run_build()
        self.assertEqual(code, 0, stderr)
        self.assertEqual(self.read_json("benchmark-selection.json"), ["bench-1.10", "example-bench"])
        self.assertEqual(len(self.read_json("benchmarks.json")), 3)

    def test_invalid_selection_fails_before_writing(self):
        latest = '[[benchmarks]]\nname = "Example Bench"\nversion = "latest"\n'
        self.write("config/benchmark-selection.toml", '[[benchmarks]]\nid = "missing"')
        self.assert_failure("unknown ID missing")
        self.write("config/benchmark-selection.toml", latest + '[[benchmarks]]\nid = "example-bench"')
        self.assert_failure("duplicate ID example-bench")
        self.write("config/benchmark-selection.toml", latest)
        self.write("benchmarks/other.toml", DEFINITION.replace("example-bench", "other")
                   .replace("1.0", "1.0.0").replace("accuracy", "score"))
        self.assert_failure("ambiguous latest")

    def test_builds_direct_id_maps_and_separate_localization(self):
        code, stdout, stderr = self.run_build()
        self.assertEqual(code, 0, stderr)
        self.assertIn("1 个模型，1 个 Benchmark 定义，1 个语言文件", stdout)
        self.assertEqual(stderr, "")
        model = tomllib.loads(MODEL + RESULT)
        model["metadata"] = {"modelatlas": {"lab_display_name": "Lab.AI"}}
        self.assertEqual(self.read_json("models.json"), {"lab/example": model})
        definition = tomllib.loads(DEFINITION)
        del definition["id"]
        self.assertEqual(self.read_json("benchmarks.json"), {"example-bench": definition})
        self.assertEqual(self.read_json("benchmark-selection.json"), [])
        self.assertEqual(self.read_json("i18n/zh-CN.json"), tomllib.loads(LOCALE))
        raw = (self.output / "i18n/zh-CN.json").read_bytes()
        self.assertIn("模型描述。".encode(), raw)
        self.assertTrue(raw.endswith(b"\n"))
        self.assertNotIn(b"\r", raw)

    def test_sorts_defined_results_in_both_directions_and_uses_model_id_for_ties(self):
        source_path = "models/lab/example.toml"
        variant = RESULT.replace("without tools", "with tools")
        self.write(source_path, MODEL + RESULT + variant)
        self.write("models/lab/z.toml", MODEL + RESULT + 'cost = 1.1\ncost_unit = "USD/task"\n'
                   + variant.replace("42.10", "55"))
        self.write("models/lab/a.toml", MODEL + RESULT.replace("42.10", "20"))
        self.write("models/lab/b.toml", MODEL + RESULT.replace("42.10", "90"))
        for identifier, result in (
            ("dataset", RESULT.replace("full set", "subset")),
            ("effort", RESULT + 'effort = "default"\n'),
            ("harness", RESULT.replace("Example Harness", "Different Harness")),
            ("source", RESULT.replace("/results", "/other")),
            ("date", RESULT.replace("2026-10-01", "2026-10-02")),
            ("version", RESULT.replace("1.0", "1.1")),
            ("missing", RESULT.replace('dataset = "full set"\n', "")),
            ("text", RESULT.replace("42.10", '"42.1 ± 0.2"')),
        ):
            self.write(f"models/lab/{identifier}.toml", MODEL + result)
        definition = DEFINITION + 'compatible_versions = ["1.1"]\n'
        original = (self.root / source_path).read_bytes()
        tied = ["dataset", "date", "effort", "example", "example", "harness", "missing", "source", "version", "z"]
        for higher, expected_order in (
            ("true", ["b", "z", *tied, "a", "text"]),
            ("false", ["a", *tied, "z", "b", "text"]),
        ):
            with self.subTest(higher_is_better=higher):
                self.write("benchmarks/filename-need-not-match-id.toml",
                           definition.replace("higher_is_better = true", f"higher_is_better = {higher}"))
                code, _, stderr = self.run_build()
                self.assertEqual(code, 0, stderr)
                document = self.read_json("benchmark-results.json")["benchmarks"]["example-bench"]
                toml = self.root / "benchmark-results/example-bench.toml"
                self.assertEqual(tomllib.loads(toml.read_text()), document)
                rows = document["results"]
                self.assertEqual([row["model_id"] for row in rows], [f"lab/{model}" for model in expected_order])
                self.assertEqual([row["result"]["variant"] for row in rows if row["model_id"] == "lab/example"],
                                 ["without tools", "with tools"])
                self.assertEqual(next(row["result"]["cost"] for row in rows
                                      if row["model_id"] == "lab/z" and row["result"]["variant"] == "without tools"), 1.1)
                self.assertEqual(rows[-1]["result"]["score"], "42.1 ± 0.2")
                self.assertEqual((self.root / source_path).read_bytes(), original)

    def test_uncategorized_keeps_original_names_fields_and_unranked_order(self):
        names = ("Same Name", "same-name", "路径/评测", "../../unsafe", "Example Bench")
        self.write("models/lab/example.toml", MODEL)
        weird_fields = r'''
"field.with.dots" = { "a b" = ["A\u007f\nB", 42, true, { "" = -0.0 }] }
model_id = "source extension"
'''
        for identifier, score in (("a", "1"), ("z", "90")):
            self.write(f"models/lab/{identifier}.toml", MODEL + "".join(
                RESULT.replace("Example Bench", name).replace("42.10", score) + weird_fields for name in names))
        self.write("benchmarks/ambiguous.toml", DEFINITION.replace("example-bench", "also-example"))
        code, _, stderr = self.run_build()
        self.assertEqual(code, 0, stderr)
        self.assertIn("未匹配 8 条，歧义 2 条", stderr)
        results = self.read_json("benchmark-results.json")
        self.assertEqual(set(results["uncategorized"]), set(names))
        self.assertEqual(results["benchmarks"]["example-bench"], {"results": []})
        uncategorized = self.root / "benchmark-results/uncategorized"
        documents = [tomllib.loads(path.read_text()) for path in uncategorized.glob("*.toml")]
        toml_by_name = {doc["unranked"][0]["result"]["name"]: doc for doc in documents}
        self.assertEqual(len(documents), len(names))
        self.assertEqual(toml_by_name, results["uncategorized"])
        for name, document in toml_by_name.items():
            self.assertEqual(document["groups"], [])
            self.assertEqual([row["model_id"] for row in document["unranked"]], ["lab/a", "lab/z"])
            self.assertEqual([row["result"]["score"] for row in document["unranked"]], [1, 90])
            for row in document["unranked"]:
                source = self.read_json("models.json")[row["model_id"]]["benchmarks"]
                self.assertEqual(row["result"], next(result for result in source if result["name"] == name))

    def test_rebuild_replaces_stale_generated_files_and_json_only_leaves_them_alone(self):
        model = self.root / "models/lab/example.toml"
        model.write_text(MODEL + RESULT.replace("Example Bench", "Unmapped"))
        self.assertEqual(self.run_build()[0], 0)
        stale, = (self.root / "benchmark-results/uncategorized").glob("*.toml")
        keep = self.write("benchmark-results/keep.txt", "unrelated file")
        model.write_text(MODEL + RESULT)
        self.assertEqual(self.run_build("--json-only")[0], 0)
        self.assertEqual(self.read_json("benchmark-results.json")["uncategorized"], {})
        self.assertTrue(stale.is_file())
        self.assertEqual(self.run_build()[0], 0)
        self.assertFalse(stale.exists())
        self.assertEqual(keep.read_text(), "unrelated file")

    def test_build_does_not_delete_unmarked_toml_files(self):
        manual = self.write("benchmark-results/manual.toml", 'name = "Manual"\n')
        self.assert_failure("missing generated file header")
        self.assertEqual(manual.read_text(), 'name = "Manual"\n')

    def test_optional_benchmark_popularity_round_trips_without_a_default(self):
        for value in (None, "0", "1", "0.98"):
            with self.subTest(value=value):
                content = DEFINITION + (f"popularity = {value}\n" if value is not None else "")
                self.write("benchmarks/filename-need-not-match-id.toml", content)
                code, _, stderr = self.run_build()
                self.assertEqual(code, 0, stderr)
                expected = tomllib.loads(content)
                del expected["id"]
                self.assertEqual(self.read_json("benchmarks.json")["example-bench"], expected)

    def test_benchmark_popularity_rejects_invalid_types_ranges_and_nonfinite_values(self):
        for value in ('true', 'false', '"0.98"', '[]', '{}', '-0.01', '1.01', 'nan', 'inf', '-inf'):
            with self.subTest(value=value):
                self.write("benchmarks/filename-need-not-match-id.toml", DEFINITION + f"popularity = {value}\n")
                self.assert_failure("popularity: expected a finite number between 0 and 1")

    def test_preserves_all_result_conditions_order_unknown_fields_and_missing_values(self):
        content = MODEL.replace('name = "Example"', 'name = "Example"\nfuture_field = { enabled = true }')
        content += RESULT + RESULT.replace("42.10", "39.125").replace("without tools", "with tools")
        self.write("models/lab/example.toml", content)
        self.assertEqual(self.run_build()[0], 0)
        model = self.read_json("models.json")["lab/example"]
        self.assertEqual(model.pop("metadata"), {"modelatlas": {"lab_display_name": "Lab.AI"}})
        self.assertEqual(model, tomllib.loads(content))
        self.assertNotIn("input", model["limit"])
        self.assertNotIn("i18n", model)
        self.assertNotIn("results", self.read_json("benchmarks.json")["example-bench"])

    def test_optional_effort_preserves_official_names_and_legacy_records(self):
        legacy = RESULT.replace('variant = "without tools"', 'variant = "xhigh effort; without tools"')
        efforts = ("xhigh", "XHigh", "Adaptive/Max", "Vendor Tier 7", "default")
        content = MODEL + legacy + ''.join(RESULT + f'effort = "{effort}"\n' for effort in efforts)
        self.write("models/lab/example.toml", content)
        code, _, stderr = self.run_build()
        self.assertEqual(code, 0, stderr)
        self.assertEqual(stderr, "")
        results = self.read_json("models.json")["lab/example"]["benchmarks"]
        self.assertEqual(results, tomllib.loads(content)["benchmarks"])
        self.assertNotIn("effort", results[0])
        self.assertEqual(results[0]["variant"], "xhigh effort; without tools")
        self.assertEqual([r["effort"] for r in results[1:]], list(efforts))
        self.assertTrue(all(r["variant"] == "without tools" for r in results[1:]))

    def test_parameter_metadata_round_trips_without_filling_missing_counts(self):
        for values in ('total_billion = 0.35', 'active_billion = 3',
                       'total_billion = 671\nactive_billion = 37\nnotes = "Reported precision"'):
            with self.subTest(values=values):
                content = MODEL + RESULT + '\n[metadata.modelatlas.parameters]\n' + values
                content += '\nsources = ["https://example.com/model-card"]\n'
                self.write("models/lab/example.toml", content)
                self.assertEqual(self.run_build()[0], 0)
                actual = self.read_json("models.json")["lab/example"]
                self.assertEqual(actual["metadata"]["modelatlas"].pop("lab_display_name"), "Lab.AI")
                self.assertEqual(actual, tomllib.loads(content))

    def test_parameter_metadata_rejects_invalid_counts_sources_and_shapes(self):
        from scripts.build import validate_parameter_metadata
        valid = {"total_billion": 8, "sources": ["https://example.com/card"]}
        invalid = [None, [], {}, {"sources": valid["sources"]},
                   *({**valid, "total_billion": v} for v in
                     (True, "8", 0, -1, float("nan"), float("inf"), float("-inf"))),
                   {**valid, "active_billion": 9}, {**valid, "active_billion": False},
                   *({**valid, "sources": v} for v in (None, [], "https://example.com", [42],
                     ["file:///card"], ["https://example.com/card"] * 2)),
                   *({**valid, "notes": v} for v in ("", "   ", 42)),
                   {**valid, "total": 8}]
        for params in invalid:
            with self.subTest(params=params), self.assertRaisesRegex(ValueError, "parameters"):
                validate_parameter_metadata({"metadata": {"modelatlas": {"parameters": params}}})
        with self.assertRaisesRegex(ValueError, "modelatlas"):
            validate_parameter_metadata({"metadata": {"modelatlas": "invalid"}})
        validate_parameter_metadata({"metadata": {"unrelated": [1, 2], "modelatlas": {"future": True}}})

    def test_invalid_parameters_fail_build_before_replacing_artifacts(self):
        self.write("models/lab/example.toml", MODEL + RESULT
                   + '\n[metadata.modelatlas.parameters]\ntotal_billion = 0\nsources = ["https://example.com"]\n')
        self.assert_failure("parameters.total_billion")

    def test_components_round_trip_without_inventing_a_complete_total(self):
        for prefix in ('', 'total_billion = 20\nsources = ["https://example.com/full"]\n'):
            content = MODEL + RESULT + '\n[metadata.modelatlas.parameters]\n' + prefix + '''
notes = "Only independently sourced observations; never sum components."
[[metadata.modelatlas.parameters.components]]
name = "Vision Encoder"
total_billion = 0.4
sources = ["https://example.com/vision"]
[[metadata.modelatlas.parameters.components]]
name = "Language Model"
total_billion = 12
active_billion = 3
sources = ["https://example.com/language"]
'''
            with self.subTest(prefix=prefix):
                self.write("models/lab/example.toml", content)
                self.assertEqual(self.run_build()[0], 0)
                actual = self.read_json("models.json")["lab/example"]
                self.assertEqual(actual["metadata"]["modelatlas"].pop("lab_display_name"), "Lab.AI")
                self.assertEqual(actual, tomllib.loads(content))
                if not prefix:
                    self.assertNotIn("total_billion", actual["metadata"]["modelatlas"]["parameters"])
                    self.assertNotIn("sources", actual["metadata"]["modelatlas"]["parameters"])

    def test_components_reject_invalid_values_and_unverifiable_observations(self):
        from scripts.build import validate_parameter_metadata
        valid = {"name": "Transformer", "total_billion": 7, "sources": ["https://example.com/card"]}
        invalid = [None, "invalid", {}, [], [None], [valid, valid],
                   *([{**valid, "name": v}] for v in (None, "", "   ", 42)),
                   [{"name": "Transformer", "sources": valid["sources"]}],
                   [{"name": "Transformer", "total_billion": 7}],
                   *([{**valid, "total_billion": v}] for v in (True, 0, -1, "7", float("nan"))),
                   [{**valid, "active_billion": 8}], [{**valid, "sources": []}],
                   [{**valid, "components": [valid]}], [{**valid, "notes": ""}]]
        for components in invalid:
            with self.subTest(components=components), self.assertRaisesRegex(ValueError, "parameters"):
                validate_parameter_metadata({"metadata": {"modelatlas": {"parameters": {"components": components}}}})

    def test_effort_must_be_a_nonempty_string(self):
        for value in ('42', 'true', '[]', '{}', '""', '"   "'):
            with self.subTest(value=value):
                self.write("models/lab/example.toml", MODEL + RESULT + f'effort = {value}\n')
                self.assert_failure(".effort:")

    def test_effort_is_part_of_duplicate_and_conflict_identity(self):
        for effort in (None, "xhigh", "Adaptive/Max"):
            record = RESULT + (f'effort = "{effort}"\n' if effort is not None else '')
            for score in ("42.10", "99.0"):
                with self.subTest(effort=effort, score=score):
                    self.write("models/lab/example.toml", MODEL + record + record.replace("42.10", score))
                    self.assert_failure("duplicate or conflicting benchmark record")

    def test_effort_and_variant_are_independent_conditions(self):
        content = MODEL + RESULT
        content += RESULT + 'effort = "default"\n'
        content += RESULT + 'effort = "xhigh"\n'
        content += RESULT.replace("without tools", "with tools") + 'effort = "xhigh"\n'
        self.write("models/lab/example.toml", content)
        code, _, stderr = self.run_build()
        self.assertEqual(code, 0, stderr)
        self.assertEqual(stderr, "")
        self.assertEqual(self.read_json("models.json")["lab/example"]["benchmarks"],
                         tomllib.loads(content)["benchmarks"])

    def test_repeated_build_has_identical_bytes_and_leaves_unrelated_files_alone(self):
        self.write("dist/keep.txt", "not a generated file")
        self.assertEqual(self.run_build()[0], 0)
        def generated():
            return {p.relative_to(self.root): p.read_bytes()
                    for base in (self.output, self.root / "benchmark-results") for p in base.rglob("*") if p.is_file()}

        before = generated()
        self.assertEqual(self.run_build()[0], 0)
        self.assertEqual(before, generated())
        self.assertEqual(list(self.base.glob(".model-atlas-build-*")), [])
        self.assertEqual(list(self.root.glob(".model-atlas-build-*")), [])

    def test_optional_cost_round_trips_without_defaults_or_unit_conversion(self):
        content = MODEL + RESULT
        for index, (cost, unit) in enumerate(((0, "USD/task"), (3.6589264906126227, "USD/weighted task"),
                                             (4718.65, "USD/evaluation"), (18.70, "USD/test"))):
            content += RESULT + f'effort = "Tier {index}"\ncost = {cost!r}\ncost_unit = "{unit}"\n'
            if index == 1:
                content += 'cost_source = "https://example.com/costs"\n'
        self.write("models/lab/example.toml", content)
        code, _, stderr = self.run_build()
        self.assertEqual(code, 0, stderr)
        results = self.read_json("models.json")["lab/example"]["benchmarks"]
        self.assertEqual(results, tomllib.loads(content)["benchmarks"])
        self.assertNotIn("cost", results[0])
        self.assertNotIn("cost_unit", results[0])
        self.assertNotIn("cost_source", results[1])

    def test_cost_requires_a_nonnegative_number_unit_and_verifiable_source(self):
        for extra in ('cost = -1\ncost_unit = "USD/task"',
                      'cost = true\ncost_unit = "USD/task"',
                      'cost = "1.20"\ncost_unit = "USD/task"',
                      'cost = nan\ncost_unit = "USD/task"',
                      'cost = inf\ncost_unit = "USD/task"',
                      'cost = -inf\ncost_unit = "USD/task"',
                      'cost = 1.2', 'cost_unit = "USD/task"',
                      'cost = 1.2\ncost_unit = "   "', 'cost = 1.2\ncost_unit = 42',
                      'cost = 1.2\ncost_unit = "USD/task"\ncost_source = "file:///costs"',
                      'cost_source = "https://example.com/costs"'):
            with self.subTest(extra=extra):
                self.write("models/lab/example.toml", MODEL + RESULT + extra + '\n')
                self.assert_failure(".cost")
        result = RESULT.replace('source = "https://example.com/results"\n', '')
        self.write("models/lab/example.toml", MODEL + result + 'cost = 1.2\ncost_unit = "USD/task"\n')
        self.assert_failure("cost requires an HTTP(S)")
        self.write("models/lab/example.toml", MODEL + result + 'cost = 1.2\ncost_unit = "USD/task"\n'
                   'cost_source = "https://example.com/costs"\n')
        self.assertEqual(self.run_build()[0], 0)

    def test_cost_metadata_cannot_hide_duplicate_or_conflicting_scores(self):
        for score in ("42.10", "99.0"):
            for first_cost in ('', 'cost = 1.0\ncost_unit = "USD/task"\n'):
                with self.subTest(score=score, first_cost=first_cost):
                    second = RESULT.replace("42.10", score) + 'cost = 2.0\ncost_unit = "USD/test"\n'
                    second += 'cost_source = "https://example.com/other-costs"\n'
                    self.write("models/lab/example.toml", MODEL + RESULT + first_cost + second)
                    self.assert_failure("duplicate or conflicting benchmark record")

    def test_sorts_map_keys_but_not_source_arrays(self):
        self.write("models/aaa/z.toml", MODEL)
        self.write("config/labs.toml", '[display_names]\nlab = "Lab.AI"\naaa = "A & B"')
        self.assertEqual(self.run_build()[0], 0)
        self.assertEqual(self.read_json("models.json")["aaa/z"]["metadata"]["modelatlas"]["lab_display_name"], "A & B")
        self.assertEqual(list(self.read_json("models.json")), ["aaa/z", "lab/example"])
        self.assertEqual(self.read_json("models.json")["lab/example"]["modalities"]["input"],
                         ["text", "image/png"])

    def test_custom_output_and_execution_from_another_directory(self):
        destination = self.base / "custom" / "data"
        result = subprocess.run([sys.executable, "-B", str(ROOT / "scripts/build.py"),
                                 "--root", str(self.root), "--output", str(destination)],
                                cwd=self.base, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("lab/example", self.read_json("models.json", destination))
        self.assertFalse(self.output.exists())

    def test_default_root_is_the_script_repository(self):
        with patch("scripts.build.ROOT", self.root), redirect_stdout(StringIO()), redirect_stderr(StringIO()):
            self.assertEqual(main([]), 0)
        self.assertIn("lab/example", self.read_json("models.json"))

    def test_multiple_language_files_keep_their_source_structure(self):
        self.write("i18n/en.toml", LOCALE.replace("模型描述。", "Model description.")
                   .replace("评测描述。", "Benchmark description."))
        self.assertEqual(self.run_build()[0], 0)
        source = tomllib.loads((self.root / "i18n/en.toml").read_text())
        self.assertEqual(self.read_json("i18n/en.json"), source)
        self.assertEqual(self.read_json("i18n/zh-CN.json"), tomllib.loads(LOCALE))

    def test_reports_all_toml_and_encoding_errors(self):
        self.write("models/lab/broken.toml", "invalid = [")
        self.write("i18n/broken.toml", b'name = "\xff"')
        stderr = self.assert_failure("models/lab/broken.toml:")
        self.assertIn("i18n/broken.toml:", stderr)

    def test_read_error_is_reported_without_writing_output(self):
        with patch.object(Path, "open", side_effect=PermissionError("denied")):
            code, _, stderr = self.run_build()
        self.assertEqual(code, 1)
        self.assertIn("models/lab/example.toml: denied", stderr)
        self.assertFalse(self.output.exists())

    def test_source_directory_cannot_be_a_regular_file(self):
        (self.root / "benchmarks/filename-need-not-match-id.toml").unlink()
        (self.root / "benchmarks").rmdir()
        self.write("benchmarks", "not a directory")
        self.assert_failure("benchmarks/: expected a directory")

    def test_bad_model_path_schema_and_field_types(self):
        for path, content, message in (
            ("models/wrong.toml", MODEL, "expected models/<lab>/<model-id>.toml"),
            ("models/lab/example.toml", MODEL.replace("schema = 2", "schema = true"), "schema = 2"),
            ("models/lab/example.toml", MODEL.replace("open_weights = false", 'open_weights = "false"'), "model.open_weights"),
            ("models/lab/example.toml", MODEL.replace('input = ["text", "image/png"]', 'input = [42]'), "modalities.input"),
            ("models/lab/example.toml", MODEL.replace("context = 128_000", "context = true"), "limit.context"),
        ):
            with self.subTest(message=message):
                target = self.write(path, content)
                self.assert_failure(message)
                if path != "models/lab/example.toml":
                    target.unlink()
                self.write("models/lab/example.toml", MODEL + RESULT)

    def test_no_models_is_an_error(self):
        (self.root / "models/lab/example.toml").unlink()
        self.assert_failure("未找到有效模型")

    def test_duplicate_or_conflicting_results_are_not_silently_merged(self):
        for extra in (RESULT, RESULT.replace("42.10", "99.0")):
            with self.subTest(extra=extra):
                self.write("models/lab/example.toml", MODEL + RESULT + extra)
                self.assert_failure("duplicate or conflicting benchmark record")

    def test_result_required_fields_types_and_source_url(self):
        for old, new, message in (
            ('name = "Example Bench"', '', '.name: required'),
            ('score = 42.10', '', '.score:'),
            ('score = 42.10', 'score = true', '.score:'),
            ('metric = "accuracy"', 'metric = 42', '.metric:'),
            ('https://example.com/results', 'file:///results', '.source:'),
        ):
            with self.subTest(message=message):
                self.write("models/lab/example.toml", MODEL + RESULT.replace(old, new))
                self.assert_failure(message)

    def test_string_scores_are_preserved(self):
        self.write("models/lab/example.toml", MODEL + RESULT.replace("42.10", '"42.1 ± 0.2"'))
        self.assertEqual(self.run_build()[0], 0)
        self.assertEqual(self.read_json("models.json")["lab/example"]["benchmarks"][0]["score"], "42.1 ± 0.2")

    def test_invalid_or_duplicate_definitions_fail(self):
        path = "benchmarks/filename-need-not-match-id.toml"
        for old, new, message in (
            ('metric = "accuracy"', '', 'metric: required'),
            ('higher_is_better = true', 'higher_is_better = "true"', 'higher_is_better:'),
            ('id = "example-bench"', 'id = "../unsafe"', 'id: invalid'),
        ):
            with self.subTest(message=message):
                self.write(path, DEFINITION.replace(old, new))
                self.assert_failure(message)
        self.write(path, DEFINITION)
        self.write("benchmarks/duplicate.toml", DEFINITION)
        self.assert_failure("duplicate Benchmark ID")

    def test_unmatched_and_ambiguous_mappings_warn_and_preserve_results(self):
        content = MODEL + RESULT.replace('version = "1.0"\n', '')
        self.write("models/lab/example.toml", content)
        code, _, stderr = self.run_build()
        self.assertEqual(code, 0, stderr)
        self.assertIn("未匹配 1 条，歧义 0 条", stderr)
        result = self.read_json("models.json")["lab/example"]["benchmarks"][0]
        self.assertNotIn("version", result)
        self.assertEqual(result, tomllib.loads(content)["benchmarks"][0])
        self.write("models/lab/example.toml", MODEL + RESULT)
        self.write("benchmarks/other.toml", DEFINITION.replace('id = "example-bench"', 'id = "other"'))
        code, _, stderr = self.run_build()
        self.assertEqual(code, 0, stderr)
        self.assertIn("未匹配 0 条，歧义 1 条", stderr)

    def test_missing_version_matches_only_a_versionless_definition(self):
        content = MODEL + RESULT.replace('version = "1.0"\n', '')
        definition = DEFINITION.replace('version = "1.0"\n', '')
        self.write("models/lab/example.toml", content)
        self.write("benchmarks/filename-need-not-match-id.toml", definition)
        code, _, stderr = self.run_build()
        self.assertEqual(code, 0, stderr)
        self.assertNotIn("Benchmark 定义映射", stderr)
        result = self.read_json("models.json")["lab/example"]["benchmarks"][0]
        self.assertNotIn("version", result)
        self.assertNotIn("version", self.read_json("benchmarks.json")["example-bench"])
        self.assertEqual(self.read_json("benchmark-results.json")["benchmarks"]["example-bench"]["results"][0]["result"], result)
        self.assertNotIn("version", tomllib.loads((self.root / "benchmark-results/example-bench.toml").read_text())["results"][0]["result"])

    def test_placeholder_versions_are_rejected(self):
        for placeholder in ("unspecified", "unknown", "latest", "default", "N/A"):
            with self.subTest(placeholder=placeholder):
                self.write("models/lab/example.toml", MODEL + RESULT.replace('version = "1.0"', f'version = "{placeholder}"'))
                self.assert_failure("omit unknown or placeholder versions")
                self.write("models/lab/example.toml", MODEL + RESULT)
                self.write("benchmarks/filename-need-not-match-id.toml", DEFINITION.replace('version = "1.0"', f'version = "{placeholder}"'))
                self.assert_failure("omit unknown or placeholder versions")
        self.write("benchmarks/filename-need-not-match-id.toml", DEFINITION.replace('version = "1.0"', 'compatible_versions = ["1.0"]'))
        self.assert_failure("a formal version is required")

    def test_declared_compatible_version_is_counted_as_a_mapping(self):
        result = RESULT.replace('version = "1.0"', 'version = "5.0.1"')
        definition = DEFINITION.replace('version = "1.0"', 'version = "5.0"\ncompatible_versions = ["5.0.1"]')
        self.write("models/lab/example.toml", MODEL + result)
        self.write("benchmarks/filename-need-not-match-id.toml", definition)
        code, _, stderr = self.run_build()
        self.assertEqual(code, 0, stderr)
        self.assertEqual(stderr, "")

    def test_absent_optional_source_and_translation_warn_without_filling(self):
        self.write("models/lab/example.toml", MODEL + RESULT.replace('source = "https://example.com/results"\n', ''))
        self.write("i18n/zh-CN.toml", "[model.descriptions]\n[benchmark.description]\n")
        code, _, stderr = self.run_build()
        self.assertEqual(code, 0, stderr)
        self.assertIn("1 条成绩未提供 source", stderr)
        self.assertIn("缺少 1 个 model 描述翻译", stderr)
        self.assertIn("缺少 1 个 benchmark 描述翻译", stderr)
        self.assertEqual(self.read_json("i18n/zh-CN.json"), {"model": {"descriptions": {}}, "benchmark": {"description": {}}})

    def test_invalid_localization_shape_values_or_dangling_keys_fail(self):
        for content, message in (
            ('model = "wrong"', 'expected dict'),
            ('[model]\ndescriptions = []', 'expected dict'),
            (LOCALE.replace('"lab/example"', '"lab/missing"'), 'unknown ID lab/missing'),
            (LOCALE.replace('"example-bench"', '"missing"'), 'unknown ID missing'),
            (LOCALE.replace('"模型描述。"', '42'), 'expected a nonempty string'),
        ):
            with self.subTest(message=message):
                self.write("i18n/zh-CN.toml", content)
                self.assert_failure(message)

    def test_non_json_toml_values_fail_before_writes(self):
        for value in ("nan", "inf", "-inf", "2026-10-01", "12:30:00"):
            with self.subTest(value=value):
                content = MODEL.replace('name = "Example"', f'name = "Example"\nfuture = {value}') + RESULT
                self.write("models/lab/example.toml", content)
                self.assert_failure("models.json: JSON serialization failed")

    def test_optional_directories_can_be_absent(self):
        (self.root / "benchmarks/filename-need-not-match-id.toml").unlink()
        (self.root / "benchmarks").rmdir()
        (self.root / "i18n/zh-CN.toml").unlink()
        (self.root / "i18n").rmdir()
        code, _, stderr = self.run_build()
        self.assertEqual(code, 0, stderr)
        self.assertEqual(self.read_json("benchmarks.json"), {})
        self.assertFalse((self.output / "i18n").exists())

    def test_stale_locale_requires_manual_removal(self):
        stale = self.write("dist/i18n/removed.json", "old translation")
        self.assert_failure("无对应语言源文件")
        self.assertEqual(stale.read_text(), "old translation")

    def test_invalid_output_directory_shape_fails_before_replacements(self):
        self.write("dist/i18n", "not a directory")
        self.assert_failure("expected a directory")

    def test_symlinked_input_or_output_is_rejected_without_overwriting_target(self):
        source = self.root / "models/lab/example.toml"
        source.unlink()
        outside = self.base / "outside.toml"
        outside.write_text(MODEL + RESULT)
        source.symlink_to(outside)
        self.assert_failure("symlink not allowed")
        source.unlink()
        self.write("models/lab/example.toml", MODEL + RESULT)
        (self.output / "models.json").unlink()
        (self.output / "models.json").symlink_to(outside)
        code, _, stderr = self.run_build()
        self.assertEqual(code, 1)
        self.assertIn("symlink not allowed", stderr)
        self.assertEqual(outside.read_text(), MODEL + RESULT)

    def test_staging_write_failure_leaves_existing_outputs_untouched(self):
        old = self.write("dist/models.json", "old models")
        with patch.object(Path, "write_text", side_effect=OSError("disk full")):
            code, _, stderr = self.run_build()
        self.assertEqual(code, 1)
        self.assertIn("disk full", stderr)
        self.assertEqual(old.read_text(), "old models")
        self.assertFalse((self.output / "benchmarks.json").exists())
        self.assertEqual(list(self.root.glob(".model-atlas-build-*")), [])


if __name__ == "__main__":
    unittest.main()
