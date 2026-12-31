import hashlib
import json
from pathlib import Path
import subprocess
import struct
import zlib
import tempfile
import unittest

from scripts.build import build
from scripts.logo_resources import load, output_files, resolve_family_coverage, validate_svg, validate_png
from scripts.logo_coverage import report as coverage_report
from scripts.manifest import create_manifest

SVG = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path fill="#112233" d="M0 0h24v24H0Z"/></svg>'
SPEC = '''
[logos.lab]
name = "Lab"
file = "organizations/lab.svg"
source = "https://example.org/logo.svg"
website = "https://example.org"
license = "MIT"
license_url = "https://example.org/license"
[logos.brand]
name = "Brand"
file = "models/brand.svg"
source = "https://example.org/brand.svg"
website = "https://example.org"
license = "MIT"
license_url = "https://example.org/license"
[logos.brand.variants]
dark = "models/brand-dark.svg"
[labs]
lab = "lab"
[families]
"lab/brand-family" = "brand"
[models]
"lab/explicit" = "lab"
'''


class LogoTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name) / "repo"
        self.out = Path(temporary.name) / "out"
        for key, family in [("lab/explicit","brand-family"), ("lab/normal","brand-family"),
                            ("lab/unknown","brand-family-v2"), ("other/missing",None)]:
            self.write(self.root / f"models/{key}.toml",
                       f'schema = 2\nname = "{key}"\n' + (f'family = "{family}"\n' if family else ""))
        self.write(self.root / "logos/logos.toml", SPEC)
        self.write(self.root / "config/labs.toml", '[display_names]\nlab="Lab"\nother="Other"')
        self.write(self.root / "logos/organizations/lab.svg", SVG)
        self.write(self.root / "logos/models/brand.svg", SVG.replace(b"#112233", b"#334455"))
        self.write(self.root / "logos/models/brand-dark.svg", SVG.replace(b"#112233", b"#ffffff"))
        self.write(self.root / "LICENSE.models-dev", "fixture")
        self.write(self.root / "docs/third-party-notices.txt", "fixture assets notice")

    @staticmethod
    def write(path, value):
        path.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(value, str):
            path.write_text(value, encoding="utf-8")
        else:
            path.write_bytes(value)

    def build(self):
        return build(self.root, self.out, write_results=False)

    def test_precedence_exact_matching_and_missing(self):
        self.build()
        output = json.loads((self.out / "logos.json").read_text())
        self.assertEqual(output["models"], {"lab/explicit": "lab", "lab/normal": "brand",
                                            "lab/unknown": "lab", "other/missing": None})
        self.assertEqual(output["logos"]["brand"]["file"], "logos/models/brand.svg")
        self.assertEqual(output["logos"]["brand"]["category"], "model")
        self.assertEqual(output["logos"]["brand"]["variants"], {"dark":"logos/models/brand-dark.svg"})
        self.assertEqual(output["logos"]["lab"]["category"], "organization")
        self.assertEqual((self.out / "logos/models/brand.svg").read_bytes(),
                         (self.out / "logos/brand.svg").read_bytes())
        self.assertEqual((self.out / "logos/organizations/lab.svg").read_bytes(), SVG)
        self.assertEqual((self.out / "logos/lab.svg").read_bytes(), SVG)
        self.assertNotIn("logo", json.loads((self.out / "models.json").read_text())["lab/normal"])

    def test_category_directories_and_variant_colocation(self):
        spec = self.root / "logos/logos.toml"
        spec.write_text(SPEC.replace('dark = "models/brand-dark.svg"', 'dark = "organizations/brand-dark.svg"'))
        self.write(self.root / "logos/organizations/brand-dark.svg", SVG.replace(b"#112233", b"#ffffff"))
        with self.assertRaisesRegex(ValueError, "same category directory"):
            self.build()
        (self.root / "logos/organizations/brand-dark.svg").unlink()
        spec.write_text(SPEC)
        self.write(self.root / "logos/stray.svg", SVG)
        with self.assertRaisesRegex(ValueError, "directly in logos/"):
            self.build()
        (self.root / "logos/stray.svg").unlink()
        self.write(self.root / "logos/unknown/stray.svg", SVG)
        with self.assertRaisesRegex(ValueError, "undefined category directory"):
            self.build()
        (self.root / "logos/unknown/stray.svg").unlink()
        (self.root / "logos/unknown").rmdir()
        self.write(self.root / "logos/models/nested/stray.svg", SVG)
        with self.assertRaisesRegex(ValueError, "nested asset directories"):
            self.build()
        (self.root / "logos/models/nested/stray.svg").unlink()
        (self.root / "logos/models/nested").rmdir()
        spec.write_text(SPEC.replace('file = "models/brand.svg"', 'file = "../models/brand.svg"'))
        with self.assertRaisesRegex(ValueError, "invalid asset path"):
            self.build()
        spec.write_text(SPEC)

    def test_logo_catalog_and_file_integrity(self):
        self.write(self.root / "archive/benchmarks/legacy.toml", 'id = "legacy"\nname = "Old test"')
        self.write(self.root / "logos/logos.toml", SPEC + """
[provider_catalog]
"provider.ai" = { name = "Provider", website = "https://example.org/" }
[providers]
"provider.ai" = "lab"
[organization_catalog]
host = { name = "Host", website = "https://example.org/" }
[organizations]
host = "brand"
[benchmark_hosts]
legacy = "host"
""")
        self.build()
        index = json.loads((self.out / "logos.json").read_text())
        self.assertEqual(index["schema_version"], 1)
        self.assertEqual(index["providers"], {"provider.ai": "lab"})
        self.assertEqual(index["benchmarks"], {"legacy": "brand"})
        self.assertTrue(index["catalog"]["benchmarks"]["legacy"]["archived"])
        self.assertEqual(index["missing"]["models"], ["other/missing"])
        self.assertEqual(index["missing"]["families"], [])
        asset = index["logos"]["brand"]
        for path, info in [(asset["file"], asset), (asset["variants"]["dark"], asset["variant_info"]["dark"])]:
            content = (self.out / path).read_bytes()
            self.assertEqual(info["size"], len(content))
            self.assertEqual(info["sha256"], hashlib.sha256(content).hexdigest())
            self.assertEqual(info["format"], "svg")

    def test_family_fallback_and_trace_in_base_fixture(self):
        self.build()
        index = json.loads((self.out / "logos.json").read_text())
        self.assertEqual(index["families"], {"lab/brand-family": "brand", "lab/brand-family-v2": "lab"})
        self.assertEqual(index["family_overrides"], {"lab/brand-family": "brand"})
        self.assertEqual(index["family_stats"], {
            "total": 2, "dedicated": 1, "brand_reuse": 0,
            "lab_fallback": 1, "available": 2, "missing": 0})
        d1 = index["family_details"]["lab/brand-family"]
        self.assertEqual((d1["logo"], d1["status"], d1["layer"], d1["mixed"]),
                         ("brand", "dedicated", "families", True))
        self.assertEqual(d1["model_overrides"], {"lab/explicit": "lab"})
        d2 = index["family_details"]["lab/brand-family-v2"]
        self.assertEqual((d2["logo"], d2["status"], d2["layer"]), ("lab", "lab_fallback", "labs"))
        # Normal lab fallback is not counted as family missing.
        self.assertEqual(index["missing"]["families"], [])
        self.assertEqual(index["missing"]["models"], ["other/missing"])

    def test_family_cross_directory_reuse_and_shared_brand(self):
        self.write(self.root / "logos/organizations/institute.svg",
                   SVG.replace(b"#112233", b"#556677"))
        extra = """
[logos.institute]
name = "Institute"
file = "organizations/institute.svg"
source = "https://example.org/institute.svg"
website = "https://example.org/institute"
license = "MIT"
license_url = "https://example.org/license"

[provider_catalog]
inst = { name = "Inst Provider", website = "https://example.org/" }
[providers]
inst = "institute"
"""
        spec = self.root / "logos/logos.toml"
        # Explicit family mapping references an organizations/ resource directly.
        text = (SPEC + extra).replace(
            '"lab/brand-family" = "brand"',
            '"lab/brand-family" = "brand"\n"lab/brand-family-v2" = "institute"')
        spec.write_text(text, encoding="utf-8")
        self.build()
        index = json.loads((self.out / "logos.json").read_text())
        # Resource category and physical directory unchanged; no duplicate resource ID.
        self.assertEqual(index["logos"]["institute"]["category"], "organization")
        self.assertEqual(index["logos"]["institute"]["file"], "logos/organizations/institute.svg")
        self.assertTrue((self.out / "logos/organizations/institute.svg").is_file())
        self.assertFalse((self.out / "logos/models/institute.svg").exists())
        self.assertEqual(index["models"]["lab/unknown"], "institute")
        # Explicit family mapping layer is families, target is an org logo -> lab_fallback status.
        d = index["family_details"]["lab/brand-family-v2"]
        self.assertEqual((d["logo"], d["layer"], d["status"]), ("institute", "families", "lab_fallback"))
        self.assertEqual(index["missing"]["families"], [])

    def test_family_true_missing_uniform_overrides_and_brand_reuse(self):
        self.write(self.root / "config/labs.toml", '[display_names]\nlab="Lab"\nother="Other"\norphan="Orphan"')
        for mid, fam in [("orphan/a", "solo"), ("other/m1", "brand"), ("other/m2", "brand")]:
            self.write(self.root / f"models/{mid}.toml",
                       f'schema = 2\nname = "{mid}"\nfamily = "{fam}"\n')
        spec = self.root / "logos/logos.toml"
        text = SPEC.replace('"lab/brand-family" = "brand"',
                            '"lab/brand-family" = "brand"\n"other/brand" = "brand"')
        # [models] is the last table in SPEC; extend it with uniform overrides for other/brand.
        text = text + '"other/m1" = "brand"\n"other/m2" = "brand"\n'
        spec.write_text(text, encoding="utf-8")
        self.build()
        index = json.loads((self.out / "logos.json").read_text())
        # orphan/solo has no family mapping, no lab logo and no model override -> truly missing.
        self.assertEqual(index["missing"]["families"], ["orphan/solo"])
        self.assertIsNone(index["families"]["orphan/solo"])
        self.assertEqual(index["family_details"]["orphan/solo"]["status"], "missing")
        # other/brand is mapped to shared brand logo -> brand_reuse via families layer.
        self.assertEqual(index["family_details"]["other/brand"]["status"], "brand_reuse")
        self.assertEqual(index["family_details"]["other/brand"]["layer"], "families")
        # Uniform model overrides that differ from lab default set layer to models.
        details_models = {"x/u1": {"family": "u"}, "x/u2": {"family": "u"}}
        _, details, _ = resolve_family_coverage(
            details_models, {"b": {"category": "model"}, "lablogo": {"category": "organization"}},
            {"x": "lablogo"}, {}, {"x/u1": "b", "x/u2": "b"}, {}, {"x/u1": "b", "x/u2": "b"})
        self.assertEqual((details["x/u"]["layer"], details["x/u"]["logo"]), ("models", "b"))
        # Partial override on a missing lab keeps only overridden models traceable and marks mixed.
        _, partial, _ = resolve_family_coverage(
            {"x/u1": {"family": "p"}, "x/u2": {"family": "p"}},
            {"b": {"category": "model"}}, {}, {}, {"x/u1": "b"}, {}, {"x/u1": "b", "x/u2": None})
        self.assertTrue(partial["x/p"]["mixed"])
        self.assertEqual(partial["x/p"]["model_overrides"], {"x/u1": "b"})
        s = index["family_stats"]
        self.assertEqual(s["available"], s["dedicated"] + s["brand_reuse"] + s["lab_fallback"])
        self.assertEqual(s["total"], s["available"] + s["missing"])

    def test_coverage_report_lists_all_family_metrics_and_trace(self):
        self.build()
        index = json.loads((self.out / "logos.json").read_text())
        for asset in index["logos"].values():
            asset.setdefault("conversion", "original")
            asset.setdefault("rights", "clear")
        log = "## " + chr(96) + "lab" + chr(96) + "\n- 官网：https://example.org/\n"
        out = coverage_report(index, log)
        for heading in ("## 家族 Logo 覆盖率与判定规则", "| 家族总数 |", "| 独立家族 Logo |",
                        "| 品牌 Logo 复用 |", "| 机构 Logo 回退 |", "| 最终可用 Logo |",
                        "| 真正缺失 |", "### 全部家族映射追溯表"):
            self.assertIn(heading, out)
        self.assertIn(chr(96) + "lab/brand-family" + chr(96), out)
        self.assertIn(chr(96) + "lab/brand-family-v2" + chr(96), out)
        self.assertIn("[labs] 机构映射", out)

    def test_real_repository_family_and_alias_contract(self):
        repo = Path(__file__).resolve().parents[1]
        out = self.root.parent / "real-dist"
        build(repo, out, write_results=False)
        index = json.loads((out / "logos.json").read_text())
        # DeepSeek logo lives in organizations/ but serves all DeepSeek families without being missing.
        self.assertFalse(any(k.startswith("deepseek/") for k in index["missing"]["families"]))
        self.assertEqual(index["family_details"]["deepseek/deepseek"]["logo"], "deepseek")
        self.assertNotEqual(index["family_details"]["deepseek/deepseek"]["status"], "missing")
        deepseek_models = {k: v for k, v in index["models"].items() if k.startswith("deepseek/")}
        self.assertTrue(deepseek_models)
        self.assertEqual(set(deepseek_models.values()), {"deepseek"})
        # Explicit family mapping referencing organizations/damo.png works cross-directory.
        thenlper = index["family_details"]["thenlper/gte"]
        self.assertEqual((thenlper["logo"], thenlper["layer"]), ("damo", "families"))
        damo = index["logos"]["damo"]
        self.assertEqual(damo["category"], "organization")
        self.assertTrue(damo["file"].startswith("logos/organizations/"))
        # Legacy flat URLs resolve to byte-identical content and hashes are exact.
        self.assertEqual((out / "logos/damo.png").read_bytes(), (out / damo["file"]).read_bytes())
        self.assertEqual((out / "logos/deepseek.svg").read_bytes(), (out / "logos/organizations/deepseek.svg").read_bytes())
        hashes = output_files(repo, out)
        self.assertIn("logos/damo.png", hashes)
        self.assertIn("logos/organizations/damo.png", hashes)
        for name, info in hashes.items():
            content = (out / name).read_bytes()
            self.assertEqual(info["sha256"], hashlib.sha256(content).hexdigest())
            self.assertEqual(info["size"], len(content))
        # Six family metrics never double-count.
        s = index["family_stats"]
        self.assertEqual(s["available"], s["dedicated"] + s["brand_reuse"] + s["lab_fallback"])
        self.assertEqual(s["total"], s["available"] + s["missing"])
        self.assertEqual(s["missing"], len(index["missing"]["families"]))

    def test_invalid_new_metadata_and_identity(self):
        for section in ("providers", "organizations", "benchmarks", "benchmark_hosts"):
            with self.subTest(section=section), self.assertRaises(ValueError):
                self.write(self.root / "logos/logos.toml", SPEC + f'\n[{section}]\nunknown = "brand"')
                self.build()
        for key in ("verified_at", "conversion", "source_format"):
            with self.subTest(key=key), self.assertRaises(ValueError):
                self.write(self.root / "logos/logos.toml", SPEC.replace("[logos.lab]", f'[logos.lab]\n{key} = "invalid"'))
                self.build()

    def test_invalid_mapping_and_missing_assets(self):
        spec = self.root / "logos/logos.toml"
        spec.write_text(SPEC.replace('"lab/brand-family"', '"lab/nonexistent"'))
        with self.assertRaisesRegex(ValueError, "unknown identity"):
            self.build()
        spec.write_text(SPEC)
        (self.root / "logos/models/brand.svg").unlink()
        with self.assertRaisesRegex(ValueError, "missing/symlink"):
            self.build()

    def test_duplicate_and_unreferenced_and_symlink(self):
        logo = self.root / "logos/models/brand.svg"
        logo.write_bytes(SVG)
        with self.assertRaisesRegex(ValueError, "duplicate asset"):
            self.build()
        logo.write_bytes(SVG.replace(b"#112233", b"#334455"))
        junk = self.root / "logos/models/junk.svg"
        junk.write_bytes(SVG)
        with self.assertRaisesRegex(ValueError, "unreferenced"):
            self.build()
        junk.unlink()
        logo.unlink()
        logo.symlink_to(self.root / "logos/organizations/lab.svg")
        with self.assertRaisesRegex(ValueError, "symlink"):
            self.build()

    def test_active_and_external_svg_content_is_rejected(self):
        cases = [b'<script>alert(1)</script>', b'<foreignObject/>',
                 b'<path onclick="alert(1)"/>', b'<use href="https://example.org/a.svg#x"/>',
                 b'<path style="fill:url(https://example.org/a)"/>', b'<image href="a.png"/>',
                 b'<path style="background-image:image-set(\'a.png\')"/>',
                 b'<path fill="url(#missing)"/>']
        for case in cases:
            with self.subTest(case=case), self.assertRaises(ValueError):
                validate_svg(SVG.replace(b"</svg>", case + b"</svg>"))
        with self.assertRaises(ValueError):
            validate_svg(b'<!DOCTYPE svg [<!ENTITY x "a">]>' + SVG)
        with self.assertRaises(ValueError):
            validate_svg(SVG.decode().encode("utf-16"))
        validate_svg(SVG.replace(b'<path fill="#112233"', b'<defs><linearGradient id="a"><stop stop-color="#fff"/></linearGradient></defs><path fill="url(#a)"'))

    def test_png_integrity_and_dimensions(self):
        def chunk(tag, contents):
            return struct.pack(">I", len(contents)) + tag + contents + struct.pack(">I", zlib.crc32(tag + contents))
        header = struct.pack(">IIBBBBB", 24, 24, 8, 6, 0, 0, 0)
        pixels = b"".join(b"\x00" + b"\x12\x34\x56\xff" * 24 for _ in range(24))
        data = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header) + chunk(b"IDAT", zlib.compress(pixels)) + chunk(b"IEND", b"")
        validate_png(data)
        with self.assertRaisesRegex(ValueError, "truncated|missing"):
            validate_png(data[:-4])
        with self.assertRaisesRegex(ValueError, "CRC"):
            validate_png(data[:-1] + bytes([data[-1] ^ 1]))
        with self.assertRaisesRegex(ValueError, "dimensions"):
            validate_png(data[:8] + chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 6, 0, 0, 0)) + data[33:])

    def test_contrast_hint_and_invalid_value(self):
        spec = self.root / "logos/logos.toml"
        spec.write_text(SPEC.replace('name = "Lab"', 'name = "Lab"\npreferred_background = "light"'))
        self.build()
        self.assertEqual(json.loads((self.out / "logos.json").read_text())["logos"]["lab"]["preferred_background"], "light")
        spec.write_text(spec.read_text().replace('preferred_background = "light"', 'preferred_background = "blue"'))
        with self.assertRaisesRegex(ValueError, "contrast hint"):
            self.build()

    def test_rights_grading_and_restricted_invariants(self):
        spec = self.root / "logos/logos.toml"
        graded = SPEC.replace('license = "MIT"\nlicense_url = "https://example.org/license"\n[logos.brand]',
                              'license = "MIT"\nrights = "clear"\nlicense_url = "https://example.org/license"\n[logos.brand]')
        spec.write_text(graded)
        self.build()
        logos = json.loads((self.out / "logos.json").read_text())["logos"]
        self.assertEqual(logos["lab"]["rights"], "clear")
        self.assertNotIn("rights", logos["brand"])
        spec.write_text(graded.replace('rights = "clear"', 'rights = "granted"'))
        with self.assertRaisesRegex(ValueError, "invalid rights"):
            self.build()
        # A restricted asset keeps its real terms, a note and the takedown rationale.
        restricted = graded.replace(
            'license = "MIT"\nrights = "clear"',
            'license = "RESTRICTED: terms prohibit unauthorized reproduction; referential use only"\n'
            'rights = "restricted"')
        spec.write_text(restricted)
        with self.assertRaisesRegex(ValueError, "requires notes"):
            self.build()
        spec.write_text(restricted.replace('name = "Lab"', 'name = "Lab"\nnotes = "Clause X; remove on objection."'))
        self.build()
        self.assertEqual(json.loads((self.out / "logos.json").read_text())["logos"]["lab"]["rights"], "restricted")
        spec.write_text(restricted.replace('name = "Lab"', 'name = "Lab"\nnotes = "No rights grade."')
                        .replace('rights = "restricted"', 'rights = "clear"'))
        with self.assertRaisesRegex(ValueError, "RESTRICTED license requires rights"):
            self.build()

    def test_artifact_validation_and_old_manifest_compatibility(self):
        self.build()
        self.write(self.out / "LICENSE.models-dev", "fixture")
        def git(*args):
            subprocess.run(["git", *args], cwd=self.root, check=True, capture_output=True)
        git("init", "-q")
        git("add", ".")
        git("-c", "user.name=Test", "-c", "user.email=test@example.org", "commit", "-qm", "fixture")
        manifest = create_manifest(self.root, self.out)
        self.assertEqual(set(manifest["files"]), {"models.json", "benchmarks.json", "LICENSE.models-dev"})
        self.assertEqual(set(manifest["logo_files"]), {
            "logos.json", "logos/organizations/lab.svg", "logos/models/brand.svg", "logos/models/brand-dark.svg",
            "logos/lab.svg", "logos/brand.svg", "logos/brand-dark.svg", "third-party-notices.txt"})
        canonical = json.dumps(manifest["logo_files"], ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
        self.assertEqual(manifest["logo_version"], "sha256:" + hashlib.sha256(canonical).hexdigest())
        (self.out / "logos/organizations/lab.svg").write_bytes(b"tampered")
        with self.assertRaisesRegex(ValueError, "mismatched"):
            create_manifest(self.root, self.out)

    def test_stale_asset_refused_before_replacing_output(self):
        self.build()
        stale = self.out / "logos/old.svg"
        self.write(stale, SVG)
        old = (self.out / "models.json").read_bytes()
        with self.assertRaisesRegex(ValueError, "stale logo output"):
            self.build()
        self.assertEqual(old, (self.out / "models.json").read_bytes())


if __name__ == "__main__":
    unittest.main()
