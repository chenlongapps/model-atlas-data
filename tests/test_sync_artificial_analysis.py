import tempfile
import tomllib
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

from scripts.sync_artificial_analysis import (
    INDEX, MODELS, NAME, UNIT, check_version, plan, validate_snapshot,
)


class SyncAA(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.path = self.root / "models/lab/example.toml"
        self.path.parent.mkdir(parents=True)
        self.path.write_text(f'''schema = 2
name = "Example"

[[benchmarks]]
name = "{NAME}"
version = "5.0.1"
metric = "index score"
effort = "Max"
variant = "Default Fallback"
score = 12.3 # historical
source = "{MODELS}/example"
''')
        self.now = datetime.now(timezone.utc)
        self.meta = dict(format_version=1, cost_unit=UNIT, page_url=MODELS,
                         downloaded_at=self.now.isoformat())
        self.row = dict(name="Example (Max, Default Fallback)", slug="example",
                        intelligenceIndex=32.123456789, cost=0.61)

    def sync(self):
        data = dict(snapshot=self.meta, models=[self.row])
        rows, day = validate_snapshot(data, self.now)
        changes, notes = plan(self.root, rows, "5.1.1", day)
        for path, text in changes.items():
            path.write_text(text)
        return changes

    def test_append_and_refresh_cost(self):
        original = self.path.read_text()
        self.sync()
        self.assertTrue(self.path.read_text().startswith(original))
        self.assertFalse(self.sync())
        self.row["cost"] = 0.53
        self.sync()
        text = self.path.read_text()
        self.assertIn("previously 0.61", text)
        before, after = tomllib.loads(text)["benchmarks"]
        self.assertEqual(before["score"], 12.3)
        self.assertEqual(after["score"], self.row["intelligenceIndex"])
        self.assertEqual(after["cost"], 0.53)
        self.assertEqual(after["cost_unit"], UNIT)
        self.assertFalse(self.sync())
        self.row["cost"] = 0.49
        self.sync()
        self.assertIn("previously 0.53", self.path.read_text())

    def test_missing_or_zero_cost_preserves_values(self):
        other = self.row | dict(slug="other")
        for cost in (None, 0, 1.25, None, 0):
            rows, day = validate_snapshot(
                dict(snapshot=self.meta, models=[other, self.row | dict(cost=cost)]), self.now)
            changes, _ = plan(self.root, rows, "5.1.1", day)
            for path, text in changes.items():
                path.write_text(text)
            result = tomllib.loads(self.path.read_text())["benchmarks"][-1]
            self.assertEqual(result["score"], self.row["intelligenceIndex"])
            self.assertEqual("cost" in result, "cost_unit" in result)
        self.assertEqual(result["cost"], 1.25)

    def test_refine_headline(self):
        self.path.write_text(self.path.read_text() + f'''
[[benchmarks]]
name = "{NAME}"
# AA's v5.1.1 leaderboard summary reports this score to whole points.
score = 32
metric = "index score"
version = "5.1.1"
effort = "Max"
variant = "Default Fallback"
source = "{INDEX}"
''')
        self.sync()
        rows = tomllib.loads(self.path.read_text())["benchmarks"]
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[1]["score"], self.row["intelligenceIndex"])
        self.assertNotIn("whole points", self.path.read_text())
        self.assertFalse(self.sync())

    def test_current_release_takes_priority_over_historical_preview_slug(self):
        self.sync()
        preview = self.path.with_name("preview.toml")
        previous = self.path.read_text().rsplit("[[benchmarks]]", 1)[0]
        preview.write_text(previous.replace('name = "Example"', 'name = "Example Preview"'))
        self.row["cost"] = 0.7
        self.assertEqual(set(self.sync()), {self.path})
        self.assertFalse(self.sync())

    def test_conflicting_score_and_wrong_effort(self):
        self.sync()
        original = self.path.read_text()
        self.row["intelligenceIndex"] += 1
        with self.assertRaises(ValueError):
            self.sync()
        self.row["name"] = "Example (max, Default Fallback)"
        with self.assertRaises(ValueError):
            self.sync()
        self.assertEqual(self.path.read_text(), original)

    def test_schema_drift(self):
        for change in (dict(cost=0), dict(cost=-1), dict(cost=None), dict(slug=None),
                       dict(intelligenceIndex=False), dict(intelligenceIndex=float("nan")),
                       dict(intelligenceIndex=None), dict(intelligenceIndex=101)):
            with self.subTest(change=change), self.assertRaises(ValueError):
                validate_snapshot(dict(snapshot=self.meta, models=[self.row | change]), self.now)
        with self.assertRaises(ValueError):
            validate_snapshot(dict(snapshot=self.meta, models=[self.row] * 2), self.now)
        with self.assertRaises(ValueError):
            validate_snapshot(dict(snapshot=self.meta, models=[self.row]), self.now + timedelta(days=1))

    def test_version(self):
        definition = dict(name=NAME, version="5.1.1", metric="index score", url=INDEX)
        html = f"<h1>{NAME} <span>v5.1.1</span></h1>"
        self.assertEqual(check_version(html, definition), "5.1.1")
        for page in ("", html * 2, html.replace("5.1.1", "5.2")):
            with self.assertRaises(ValueError):
                check_version(page, definition)
