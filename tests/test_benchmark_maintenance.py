import json
from pathlib import Path
import tempfile
import unittest

from scripts import benchmark_maintenance as maintenance
from scripts import benchmark_results as results
from scripts import build


class MaintenanceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.definition = dict(id="exam", name="Exam", category="knowledge", metric="accuracy",
                               unit="percent", higher_is_better=True, version="2", aliases=["X"],
                               metric_aliases=["Accuracy"], compatible_versions=["2.0"])

    def test_exact_selectors_preserve_conditions(self):
        index = results.definition_index([("exam", self.definition)])
        row = dict(name="X", metric="Accuracy", version="2.0", unit="percent", variant="tools")
        self.assertEqual(["exam"], results.matching_definitions(row, index))
        for change in (dict(name="x"), dict(version="1"), dict(metric="pass@1"), dict(unit="points")):
            self.assertFalse(results.matching_definitions(row | change, index))
        for k in ("metric", "version"):
            self.assertFalse(results.matching_definitions({i: v for i, v in row.items() if i != k}, index))
        model = {"lab/m": {"benchmarks": [row | dict(score=1), row | dict(score=2, variant="no tools")]}}
        data, _ = results.collect_results(model, {"exam": self.definition})
        self.assertEqual(["no tools", "tools"], [r["result"]["variant"] for r in data["benchmarks"]["exam"]["results"]])

    def test_dataset_selection_never_guesses_or_falls_back_on_unit_conflict(self):
        hard = self.definition | dict(datasets=["Hard"], unit="points")
        index = results.definition_index([("exam", self.definition), ("hard", hard)])
        row = dict(name="Exam", version="2", metric="accuracy")
        self.assertFalse(list(results.selector_conflicts(index)))
        self.assertEqual(["hard"], results.matching_definitions(row | dict(dataset="Hard"), index))
        self.assertEqual(["exam"], results.matching_definitions(row, index))
        self.assertFalse(results.matching_definitions(row | dict(dataset="Hard", unit="percent"), index))
        only = results.definition_index([("hard", hard)])
        self.assertFalse(results.matching_definitions(row, only))
        self.assertFalse(results.matching_definitions(row | dict(dataset="hard"), only))
        self.assertTrue(list(results.selector_conflicts(results.definition_index([("a", hard), ("b", hard)]))))

    def test_metadata_and_translations(self):
        build.validate_definition(self.definition)
        for invalid in (dict(sources=["file:///a"]), dict(aliases=["Exam"]), dict(aliases=["X", "X"]),
                        dict(capabilities=[]), dict(verified_on="2026-02-29"), dict(scoring=False),
                        dict(metric_aliases=[""]), dict(min_score=2, max_score=1), dict(datasets="Hard")):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                build.validate_definition(self.definition | invalid)
        with self.assertRaises(ValueError):
            build.check_references({}, {"exam": self.definition}, {"zh": {"benchmark": {"detail": {"exam": "说明"}}}})

    def test_inventory_upstream_and_resume(self):
        def write(path, body):
            file = self.root / path
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text(body)

        data = 'schema = 2\nname = "Model"\n'
        write("models/lab/m.toml", data + '\n[[benchmarks]]\nname="X"\nscore=42\nmetric="Accuracy"\nversion="2"\n')
        write("up/models/lab/m.toml", '[[benchmarks]]\nname="Unknown"\nmetric="F1"\nscore=10\n')
        write("benchmarks/exam.toml", "".join(f"{k} = {json.dumps(v)}\n" for k, v in self.definition.items())
              + 'description="Intro"\nscoring="Share"\nurl="https://example.org"\n')
        write("i18n/zh-CN.toml", '[benchmark.description]\nexam="简介"\n[benchmark.scoring]\nexam="比例"\n')
        report = maintenance.inventory(self.root, self.root / "up")
        self.assertEqual(report, maintenance.inventory(self.root, self.root / "up"))
        self.assertEqual(1, report["summary"]["linked"])
        self.assertEqual(0, report["summary"]["unmatched_names"])
        tasks = report["tasks"]
        self.assertEqual(["models/lab/m.toml"], tasks["name:Unknown"]["upstream"])
        self.assertEqual(["id:exam"], maintenance.select(tasks, {}, "benchmark", "X"))
        state = {k: dict(fingerprint=v["fingerprint"]) for k, v in tasks.items()}
        self.assertEqual([], maintenance.select(tasks, state, "incremental"))
        state["name:Unknown"]["retry"] = "2000-01-01"
        self.assertEqual(["name:Unknown"], maintenance.select(tasks, state, "incremental"))
        self.assertFalse((self.root / "temp").exists())
        write("config/labs.toml", '[display_names]\nlab="Lab"')
        build.build(self.root, self.root / "dist")
        output = json.loads((self.root / "dist/benchmarks.json").read_text())
        self.assertEqual("Intro", output["exam"]["description"])
        self.assertEqual("Share", output["exam"]["scoring"])
        write("benchmarks/conflict.toml", (self.root / "benchmarks/exam.toml").read_text().replace('"exam"', '"other"'))
        with self.assertRaisesRegex(ValueError, "ambiguous benchmark alias"):
            build.build(self.root, self.root / "dist")

    def test_portable_checkpoint_excludes_unresolved_or_changed_items(self):
        (self.root / "scripts").mkdir()
        tasks = {key: dict(fingerprint="new", missing=[]) for key in
                 ("id:ok", "id:retry", "id:changed", "id:missing", "name:raw")}
        tasks["id:missing"]["missing"] = ["source"]
        state = {key: dict(fingerprint="new") for key in tasks}
        state["id:retry"]["retry"] = "2099-01-01"
        state["id:changed"]["fingerprint"] = "old"
        maintenance.save_reviewed(self.root, tasks, state)
        self.assertEqual({"id:ok": "new"}, json.loads((self.root / maintenance.REVIEWED).read_text()))
