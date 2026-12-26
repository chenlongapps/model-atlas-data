import unittest
from pathlib import Path

from scripts.logo_resources import validate_svg
from scripts.normalize_logos import (
    Renderer, bounds, normalize, root_attr, strip_size, viewbox, optical_metrics,
    target_ratio, optical_anchor, measure_reference,
)

NS = 'http://www.w3.org/2000/svg'


def logo(body, attrs='viewBox="0 0 24 24"'):
    return f'<svg xmlns="{NS}" {attrs}>{body}</svg>'


class GeometryTests(unittest.TestCase):
    def test_root_only_attributes_and_style(self):
        source = logo('<rect width="9" height="7"/>',
                      'width="24" height="12" style="width: 24px; color: red" viewBox="0 0 24 12"')
        stripped = strip_size(source)
        self.assertIn('<rect width="9" height="7"/>', stripped)
        self.assertIn('color: red', stripped)
        self.assertNotIn('width="24"', stripped)
        self.assertNotIn('width: 24px', stripped)

    def test_static_validation(self):
        for attrs in ('width="24" viewBox="0 0 24 24"',
                      'height="24" viewBox="0 0 24 24"',
                      'style="width:24px" viewBox="0 0 24 24"',
                      'viewBox="0 0 24 12"', 'viewBox="0 0 inf inf"',
                      'viewBox="0 0 -1 -1"', 'viewBox="0 0 4"', 'viewBox="0,,0,24,24"'):
            with self.subTest(attrs=attrs), self.assertRaises(ValueError):
                validate_svg(logo('<rect width="2" height="2"/>', attrs).encode())
        validate_svg(logo('<rect width="2" height="2"/>', 'viewBox="-1 -2 24 24"').encode())

    def test_missing_viewbox_dimensions(self):
        self.assertEqual(viewbox(logo('<path/>', 'width="20px" height="10"')), (0,0,20,10))
        with self.assertRaises(ValueError):
            viewbox(logo('<path/>', 'width="100%" height="100%"'))

    def test_root_edit_preserves_child_bytes(self):
        source = logo('<path d="M0.123456789 1.987654321Z" fill="currentColor"/>')
        self.assertIn('d="M0.123456789 1.987654321Z" fill="currentColor"',
                      root_attr(source, 'viewBox', '-1 -1 26 26'))


class RasterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        try:
            cls.renderer = Renderer()
            cls.reference = measure_reference(Path(__file__).resolve().parents[1], cls.renderer)
        except (ImportError, RuntimeError, OSError) as error:
            raise unittest.SkipTest(f"optional SVG maintenance renderer unavailable: {error}")

    def test_off_center_rect_and_idempotence(self):
        source = logo('<rect x="4" y="1" width="8" height="3" fill="#112233"/>',
                      'width="32" height="20" viewBox="0 0 32 20"')
        result = normalize(source, self.renderer, reference=self.reference)
        self.assertTrue(result.fixed and result.nonsquare and result.visual)
        self.assertAlmostEqual(result.after[0],target_ratio(self.renderer.render(strip_size(source)),self.reference),delta=.025)
        for pos in result.after[1]:
            self.assertAlmostEqual(pos,.5,delta=.007)
        self.assertIn('<rect x="4" y="1" width="8" height="3" fill="#112233"/>',result.text)
        self.assertEqual(normalize(result.text,self.renderer,reference=self.reference).text,result.text)
        validate_svg(result.text.encode())

    def test_percentage_background_preserves_viewport(self):
        source = logo('<rect width="100%" height="100%" fill="red"/><circle cx="12" cy="12" r="4" fill="blue"/>')
        result = normalize(source,self.renderer,reference=self.reference)
        self.assertTrue(result.wrapped)
        self.assertIn('<rect width="100%" height="100%" fill="red"/>',result.text)
        self.assertAlmostEqual(result.after[0],target_ratio(self.renderer.render(source),self.reference),delta=.02)
        self.assertEqual(normalize(result.text,self.renderer,reference=self.reference).text,result.text)

    def test_clearspace_is_not_trimmed(self):
        source = logo('<circle cx="12" cy="12" r="4"/>')
        self.assertEqual(normalize(source,self.renderer,protected=True).text,source)

    def test_actual_openai_reference_is_immutable(self):
        root = Path(__file__).resolve().parents[1] / "logos/organizations"
        ref = self.reference
        self.assertAlmostEqual(ref.extent, .496, delta=.005)
        self.assertAlmostEqual(ref.ink, .0903, delta=.003)
        for margin in ref.margins:
            self.assertAlmostEqual(margin,.252,delta=.005)
        for name in ("openai.svg","openai-dark.svg"):
            source = (root/name).read_text()
            self.assertEqual(normalize(source,self.renderer,protected=True).text,source)
            self.assertEqual(optical_metrics(self.renderer.render(source)),ref)

    def test_shape_sensitive_optical_weight_and_transparent_voids(self):
        dense = logo('<rect x="2" y="2" width="20" height="20"/>')
        sparse = logo('<rect x="2" y="2" width="20" height="20" fill="none" stroke="black" stroke-width="1"/>')
        narrow = logo('<rect x="2" y="10" width="20" height="4"/>')
        d,s,n = [self.renderer.render(x) for x in (dense,sparse,narrow)]
        self.assertLess(target_ratio(d,self.reference),self.reference.extent)
        self.assertGreater(target_ratio(s,self.reference),self.reference.extent)
        self.assertGreater(target_ratio(n,self.reference),self.reference.extent)
        self.assertLess(optical_metrics(s).ink,optical_metrics(d).ink)
        for text in (dense,sparse,narrow):
            result = normalize(text,self.renderer,reference=self.reference)
            self.assertGreaterEqual(min(result.after_metrics.margins),.07)
            self.assertEqual(normalize(result.text,self.renderer,reference=self.reference).text,result.text)
            self.assertIn(text.split(">")[1],result.text)

    def test_asymmetric_centroid_is_bounded_and_color_independent(self):
        body = '<path d="M2 2 H22 V5 H6 V22 H2 Z" fill="black"/>'
        light = logo(body)
        dark = logo(body.replace('black','white'))
        before = optical_metrics(self.renderer.render(light))
        self.assertNotEqual(before.center,before.centroid)
        a,b = [normalize(x,self.renderer,reference=self.reference) for x in (light,dark)]
        self.assertEqual(viewbox(a.text),viewbox(b.text))
        self.assertEqual(a.after_metrics,b.after_metrics)
        self.assertLess(max(abs(c-.5) for c in optical_anchor(a.after_metrics,1)),.01)
        self.assertLessEqual(max(abs(c-.5) for c in a.after_metrics.center),.031)
        self.assertLess(max(abs(x-.5) for x in a.after_metrics.centroid),
                        max(abs(x-.5) for x in before.centroid))
        self.assertEqual(normalize(a.text,self.renderer,reference=self.reference).text,a.text)

    def test_transparent_rejected(self):
        source = logo('<rect width="20" height="20" opacity="0"/>')
        with self.assertRaisesRegex(ValueError,'blank'):
            bounds(self.renderer.render(source))
        with self.assertRaisesRegex(ValueError,'blank'):
            normalize(source,self.renderer)


if __name__ == "__main__":
    unittest.main()
