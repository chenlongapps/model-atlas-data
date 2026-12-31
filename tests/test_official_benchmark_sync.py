import json
import os
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import tomllib
import unittest

from scripts.build import ROOT, build, validate_model

SCRIPT = ROOT / ".agents/skills/official-benchmark-sync/scripts/review.py"
review = runpy.run_path(str(SCRIPT))
ROW = dict(name="Bench", metric="accuracy", score=0.5, source="https://example.org",
           source_type="official", evaluator="Lab", published_date="2026-01-01", unit="ratio")


class OfficialTests(unittest.TestCase):
    def test_provenance_and_identity(self):
        def check(*rows):
            validate_model(dict(schema=2, name="Model", benchmarks=list(rows)))

        check(ROW, dict(ROW, evaluator="Other", source_type="independent"),
              dict(ROW, effort="default"), dict(ROW, evaluator="Team", source_type="community"))
        for key, value in (("source_type", "vendor"), ("evaluator", " "), ("unit", 2),
                           ("published_date", "2026-02-29"), ("published_date", "20260101")):
            with self.subTest(key=key), self.assertRaisesRegex(ValueError, key):
                check(dict(ROW, **{key: value}))
        with self.assertRaisesRegex(ValueError, "source"):
            check({k: v for k, v in ROW.items() if k != "source"})
        for delta in [dict(published_date="2025-01-01"), dict(source_type="community"), dict(unit="percent")]:
            with self.assertRaisesRegex(ValueError, "duplicate"):
                check(ROW, dict(ROW, **delta))

    def test_legacy_and_different_scales(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "models/lab").mkdir(parents=True)
            (root / "benchmarks").mkdir()
            (root / "benchmarks/b.toml").write_text(
                'id="b"\nname="Bench"\nmetric="accuracy"\nunit="ratio"\ncategory="math"\nhigher_is_better=true')
            rows = [ROW, dict(name="Bench", score=1, metric="accuracy"),
                    dict(ROW, variant="with tools", unit="percent", score=50)]
            data = 'schema=2\nname="Model"\n'
            for row in rows:
                data += '[[benchmarks]]\n' + ''.join(f'{k}={json.dumps(v)}\n' for k, v in row.items())
            (root / "models/lab/model.toml").write_text(data)
            (root / "config").mkdir()
            (root / "config/labs.toml").write_text('[display_names]\nlab="Lab"')
            build(root, root / "dist")
            view = json.loads((root / "dist/benchmark-results.json").read_text())
            self.assertEqual([r["result"] for r in view["benchmarks"]["b"]["results"]], rows[1::-1])
            self.assertEqual(view["uncategorized"]["Bench"]["unranked"][0]["result"], rows[2])
            self.assertEqual(tomllib.loads((root / "benchmark-results/b.toml").read_text()),
                             view["benchmarks"]["b"])
            self.assertEqual(json.loads((root / "dist/models.json").read_text())["lab/model"]["benchmarks"], rows)

    def test_coverage_and_cross_page_review(self):
        m = dict(benchmarks=[ROW, dict(ROW, source="https://example.org/mirror"),
                             dict(ROW, variant="tools", source_type="community")])
        self.assertEqual(review["audit"](m), [[0, 1]])
        totals = review["coverage"]({"a": m, "b": {"benchmarks": [{}]}, "c": {}})
        self.assertEqual(totals["any"], [2, 66.667])
        for name in ("none", "official", "both", "third_party", "unknown"):
            self.assertEqual(totals[name], [1, 33.333])

    def test_progress_dry_run_and_resume(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "models/lab").mkdir(parents=True)
            p = root / "models/lab/m.toml"
            p.write_text('schema=2\nname="Model"\n')

            def run(*args):
                return subprocess.check_output([sys.executable, "-B", SCRIPT, *args],
                                               cwd=root, text=True, env=dict(os.environ, PYTHONPATH=str(ROOT)))

            command = ("record", "--model", "lab/m", "--status", "empty", "--source", ROW["source"])
            run(*command, "--dry-run")
            self.assertFalse((root / "temp").exists())
            self.assertEqual(json.loads(run("incremental"))["status"], "unchecked")
            run(*command)
            self.assertEqual(run("incremental"), "")
            self.assertEqual(json.loads(run("full", "--lab", "lab"))["status"], "empty")
            self.assertEqual(json.loads(run("incremental", "--changed", ROW["source"]))["status"], "recheck")
            p.write_text('schema=2\nname="Updated"\n')
            self.assertEqual(json.loads(run("incremental"))["status"], "recheck")
