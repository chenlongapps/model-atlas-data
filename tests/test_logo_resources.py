import hashlib
import json
from pathlib import Path
import subprocess
import struct
import zlib
import tempfile
import unittest

from scripts.build import build
from scripts.logo_resources import load, validate_svg, validate_png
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
        self.assertEqual(index["missing"]["families"], ["lab/brand-family-v2"])
        asset = index["logos"]["brand"]
        for path, info in [(asset["file"], asset), (asset["variants"]["dark"], asset["variant_info"]["dark"])]:
            content = (self.out / path).read_bytes()
            self.assertEqual(info["size"], len(content))
            self.assertEqual(info["sha256"], hashlib.sha256(content).hexdigest())
            self.assertEqual(info["format"], "svg")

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
