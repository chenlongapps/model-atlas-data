import unittest

from scripts.logo_resources import validate_svg
from scripts.normalize_logos import (
    Renderer, bounds, normalize, root_attr, strip_size, viewbox,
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
        except (ImportError, RuntimeError, OSError) as error:
            raise unittest.SkipTest(f"optional SVG maintenance renderer unavailable: {error}")

    def test_off_center_rect_and_idempotence(self):
        source = logo('<rect x="4" y="1" width="8" height="3" fill="#112233"/>',
                      'width="32" height="20" viewBox="0 0 32 20"')
        result = normalize(source, self.renderer)
        self.assertTrue(result.fixed and result.nonsquare and result.visual)
        self.assertAlmostEqual(result.after[0],.92,delta=.025)
        for pos in result.after[1]:
            self.assertAlmostEqual(pos,.5,delta=.007)
        self.assertIn('<rect x="4" y="1" width="8" height="3" fill="#112233"/>',result.text)
        self.assertEqual(normalize(result.text,self.renderer).text,result.text)
        validate_svg(result.text.encode())

    def test_percentage_background_preserves_viewport(self):
        source = logo('<rect width="100%" height="100%" fill="red"/><circle cx="12" cy="12" r="4" fill="blue"/>')
        result = normalize(source,self.renderer)
        self.assertTrue(result.wrapped)
        self.assertIn('<rect width="100%" height="100%" fill="red"/>',result.text)
        self.assertAlmostEqual(result.after[0],.86,delta=.02)
        self.assertEqual(normalize(result.text,self.renderer).text,result.text)

    def test_clearspace_is_not_trimmed(self):
        source = logo('<circle cx="12" cy="12" r="4"/>')
        self.assertEqual(normalize(source,self.renderer,protected=True).text,source)

    def test_transparent_rejected(self):
        source = logo('<rect width="20" height="20" opacity="0"/>')
        with self.assertRaisesRegex(ValueError,'blank'):
            bounds(self.renderer.render(source))
        with self.assertRaisesRegex(ValueError,'blank'):
            normalize(source,self.renderer)


if __name__ == "__main__":
    unittest.main()
