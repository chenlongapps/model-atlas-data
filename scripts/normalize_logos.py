"""Offline SVG viewport normalization; original vector elements are never retraced.

Requires the system librsvg/cairo libraries and Pillow only for visual maintenance.
The regular repository validator has no renderer dependency.
"""
from __future__ import annotations

import argparse
import ctypes as C
import ctypes.util
from dataclasses import dataclass
import json
import math
from pathlib import Path
import re
import tomllib
import xml.etree.ElementTree as ET

try:
    from .logo_resources import SVG_NS, validate_svg
except ImportError:
    from logo_resources import SVG_NS, validate_svg

ROOT = re.compile(r"<svg\b(?:[^>\"']|\"[^\"]*\"|'[^']*')*>")
SIZE = 1024
# Named exceptions are official clear-space rules, not arbitrary size overrides.
# Square padding may be added, never removed, for these assets and variants.
PRESERVE = {
    "openai": "https://openai.com/brand/",
    "assemblyai": "https://www.assemblyai.com/media",
    "elevenlabs": "https://elevenlabs.io/brand",
    "fish-audio": "https://docs.fish.audio/developer-guide/resources/brand",
}


def root_attr(text, name, value=None):
    """Change only the root start tag; keep original child XML byte-for-byte."""
    match = next((m for m in ROOT.finditer(text)
                  if text.rfind("<!--", 0, m.start()) <= text.rfind("-->", 0, m.start())), None)
    if not match:
        raise ValueError("missing root svg start tag")
    tag = match.group()
    pat = re.compile(r"\s+" + re.escape(name) + r"\s*=\s*(['\"])(.*?)\1", re.S)
    if value is None:
        tag = pat.sub("", tag)
    elif pat.search(tag):
        tag = pat.sub(lambda m: " " + name + '="' + value + '"', tag, count=1)
    else:
        tag = tag[:-1] + " " + name + '="' + value + '">'
    return text[:match.start()] + tag + text[match.end():]


def strip_size(text):
    root = ET.fromstring(text)
    text = root_attr(root_attr(text, "width"), "height")
    if root.get("style"):
        style = root.get("style")
        parts = [v for v in style.split(";") if v.partition(":")[0].strip().lower()
                 not in {"width", "height", "min-width", "min-height", "max-width", "max-height"}]
        if parts != style.split(";"):
            text = root_attr(text, "style", ";".join(parts) if any(p.strip() for p in parts) else None)
    return text


def viewbox(text):
    r = ET.fromstring(text)
    raw = r.get("viewBox")
    if raw:
        values = tuple(float(x) for x in re.split(r"[\s,]+", raw.strip()))
    else:
        # Only infer definite, positive px/number dimensions. Never guess percent/em.
        def dimension(key):
            val = r.get(key, "")
            if not re.fullmatch(r"(?:\d+(?:\.\d*)?|\.\d+)(?:px)?", val):
                raise ValueError("missing viewBox and no definite pixel dimensions")
            return float(val.removesuffix("px"))
        values = (0.0, 0.0, dimension("width"), dimension("height"))
    if len(values) != 4 or not all(math.isfinite(v) for v in values) or min(values[2:]) <= 0:
        raise ValueError("invalid viewBox")
    return values


def fmt(box):
    return " ".join(format(0.0 if v == 0 else v, ".12g") for v in box)


def square(box):
    x, y, w, h = box
    s = max(w, h)
    return x+(w-s)/2, y+(h-s)/2, s, s


class Rectangle(C.Structure):
    _fields_ = [(k, C.c_double) for k in ("x", "y", "width", "height")]


class Renderer:
    """Render self-contained, safety-checked SVGs into a transparent Cairo page."""
    def __init__(self):
        from PIL import Image
        self.Image = Image
        def library(name):
            path = ctypes.util.find_library(name)
            if not path:
                raise RuntimeError(f"install system library {name}")
            return C.CDLL(path)
        r, c, g = map(library, ("rsvg-2", "cairo", "gobject-2.0"))
        ptr = C.c_void_p
        def bind(lib, name, result, *args):
            f = getattr(lib, name)
            f.restype, f.argtypes = result, args
            return f
        self.new = bind(r, "rsvg_handle_new_from_data", ptr, C.c_char_p, C.c_size_t, ptr)
        self.draw = bind(r, "rsvg_handle_render_document", C.c_int, ptr, ptr, C.POINTER(Rectangle), ptr)
        self.surface = bind(c, "cairo_image_surface_create", ptr, C.c_int, C.c_int, C.c_int)
        self.ctx = bind(c, "cairo_create", ptr, ptr)
        self.pixels = bind(c, "cairo_image_surface_get_data", ptr, ptr)
        self.flush = bind(c, "cairo_surface_flush", None, ptr)
        self.stride = bind(c, "cairo_image_surface_get_stride", C.c_int, ptr)
        self.destroy = bind(c, "cairo_destroy", None, ptr)
        self.surface_destroy = bind(c, "cairo_surface_destroy", None, ptr)
        self.unref = bind(g, "g_object_unref", None, ptr)

    def render(self, text, size=SIZE):
        data = text.encode("utf-8")
        handle = self.new(data, len(data), None)
        if not handle:
            raise ValueError("librsvg could not load document")
        surface = self.surface(0, size, size)
        context = self.ctx(surface)
        try:
            if not self.draw(handle, context, C.byref(Rectangle(0, 0, size, size)), None):
                raise ValueError("librsvg could not render document")
            self.flush(surface)
            stride = self.stride(surface)
            return self.Image.frombytes("RGBA", (size, size),
                C.string_at(self.pixels(surface), stride * size), "raw", "BGRa", stride)
        finally:
            self.destroy(context)
            self.surface_destroy(surface)
            self.unref(handle)


def bounds(image):
    # Alpha>0 preserves even faint strokes/antialiased extremities; no color-based crop.
    box = image.getchannel("A").getbbox()
    if not box:
        raise ValueError("blank/fully transparent SVG")
    return box


def visible_box(vb, image):
    x, y, s, _ = square(vb)
    l, t, r, b = bounds(image)
    scale = s / image.width
    return x+l*scale, y+t*scale, (r-l)*scale, (b-t)*scale


def occupancy(image):
    l,t,r,b = bounds(image)
    return max(r-l,b-t)/image.width, ((l+r)/2/image.width, (t+b)/2/image.height)


def target_ratio(image):
    l,t,r,b = bounds(image)
    w,h = r-l,b-t
    alpha = image.getchannel("A").crop((l,t,r,b))
    coverage = sum(i*v for i,v in enumerate(alpha.histogram()))/(255*w*h)
    aspect = min(w,h)/max(w,h)
    if aspect > .94 and coverage > .89:
        return .86
    if aspect < .42 or coverage < .23:
        return .94
    return .92


def viewport_reference(text, old, new):
    # A nested, explicit viewport preserves original clipping, percentage lengths
    # and coordinate-dependent filters. The original internal paths/styles survive.
    x,y,w,h = old
    nested = text
    # Strip XML declaration (if present) from the nested document only.
    nested = re.sub(r"^\ufeff?\s*<\?xml[^?]*\?>\s*", "", nested, count=1)
    for key,val in zip(("x","y","width","height"),(x,y,w,h)):
        nested = root_attr(nested, key, fmt((val,)))
    return f'<svg xmlns="{SVG_NS}" viewBox="{fmt(new)}">\n{nested.strip()}\n</svg>\n'


def difference(a,b):
    """Compare premultiplied channels to ignore invisible RGB in transparent pixels."""
    from PIL import ImageChops, ImageStat
    # Both images composited on black and white: detects changes to color + alpha.
    totals = []
    for rgb in ((0,0,0,255),(255,255,255,255)):
        bg = a.copy(); bg.paste(rgb,(0,0,*a.size))
        d = ImageChops.difference(
            _composite(bg,a),
            _composite(bg,b))
        totals.append(sum(ImageStat.Stat(d.convert("RGB")).mean)/3/255)
    return max(totals)


def _composite(bg,img):
    from PIL import Image
    return Image.alpha_composite(bg,img)


@dataclass
class Result:
    text: str
    before: tuple
    after: tuple
    fixed: bool
    missing: bool
    nonsquare: bool
    visual: bool
    wrapped: bool
    protected: bool
    visual_delta: float


def normalize(text, renderer, protected=False, ratio=None):
    if re.search(r"<!\s*(?:DOCTYPE|ENTITY)|<\?(?!xml\s)", text, re.I):
        raise ValueError("unsafe XML declaration")
    old = viewbox(text)
    root = ET.fromstring(text)
    stripped = strip_size(text)
    missing = root.get("viewBox") is None
    if missing:
        stripped = root_attr(stripped, "viewBox", fmt(old))
    validate_svg(stripped.encode("utf-8"), normalized=False)
    # render at a square client container with aspect-preserving intrinsic viewBox
    original = renderer.render(stripped)
    before = occupancy(original)
    bx,by,bw,bh = visible_box(old,original)
    goal = ratio or target_ratio(original)
    nonsquare = not math.isclose(old[2],old[3],rel_tol=1e-9)
    if protected:
        # Do not trim built-in clear space. Add room to almost edge-to-edge
        # media-kit symbols, using more than the ordinary minimum margin.
        new = square(old)
        if before[0] > .89:
            side = max(new[2], max(bw,bh)/.88)
            new = (new[0]+(new[2]-side)/2,new[1]+(new[3]-side)/2,side,side)
    elif (not nonsquare and abs(before[0]-goal) <= .012
          and max(abs(v-.5) for v in before[1]) <= .006):
        new = old
    else:
        side = max(bw,bh)/goal
        new = (bx+bw/2-side/2, by+bh/2-side/2, side, side)
    # Preserve even original viewport-sensitive marks exactly using a nested reference,
    # but prefer plain root viewBox edits when the two render identically.
    candidate = root_attr(stripped, "viewBox", fmt(new)) if new != old else stripped
    wrapped = False
    err = 0.0
    if new != old:
        reference = viewport_reference(stripped,old,new)
        ref_img = renderer.render(reference)
        actual = renderer.render(candidate)
        err = difference(ref_img, actual)
        if err > .0005 or max(abs(x-y) for x,y in zip(bounds(ref_img),bounds(actual))) > 2:
            candidate, actual, wrapped = reference, ref_img, True
            err = 0.0
    else:
        actual = renderer.render(candidate)
    validate_svg(candidate.encode("utf-8"))
    after = occupancy(actual)
    if not protected and (abs(after[0]-goal) > .025 or max(abs(v-.5) for v in after[1]) > .02):
        raise ValueError(f"unexpected normalized bounds: {after} target {goal}")
    return Result(candidate,before,after,bool(root.get("width") or root.get("height") or strip_size(text)!=text),
                  missing,nonsquare,new!=old,wrapped,protected,err)


def selected_files(root, requested):
    directories = [root/"logos"/d for d in ("models","organizations","benchmarks")]
    if (root/"logos").is_symlink() or any(p.is_symlink() for p in directories):
        raise ValueError("symlinked logo directory")
    files = sorted(p for directory in directories for p in directory.glob("*.svg"))
    if any(p.is_symlink() or not p.is_file() for p in files):
        raise ValueError("unsafe logo file")
    if requested:
        chosen = {Path(p).resolve() for p in requested}
        if not chosen <= {p.resolve() for p in files}:
            raise ValueError("selected paths must be existing repository SVG logos")
        files = [p for p in files if p.resolve() in chosen]
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", help="optional SVG paths")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--apply", action="store_true", help="write verified normalization")
    modes.add_argument("--check", action="store_true", help="verify format and nonblank render; optical metrics are warnings")
    parser.add_argument("--report", type=Path, help="optional JSON report (outside repository)")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    spec = tomllib.loads((root/"logos/logos.toml").read_text())["logos"]
    protected = {root/"logos"/f for k,v in spec.items() if k in PRESERVE
                 for f in [v["file"],*v.get("variants",{}).values()]}
    files = selected_files(root,args.files)
    renderer = Renderer()
    report, pending, failed = [], [], False
    for path in files:
        try:
            text = path.read_bytes().decode("utf-8")
            if args.check:
                validate_svg(text.encode("utf-8"))
                image = renderer.render(text)
                occupy, center = occupancy(image)
                report.append({"file":str(path.relative_to(root)),"occupancy":occupy,"center":center,
                               "protected":path in protected})
                if path not in protected and (not .83 <= occupy <= .96 or max(abs(c-.5) for c in center) > .02):
                    print(f"warning: {path.name}: optical occupancy={occupy:.3f}, center={center}")
            else:
                r = normalize(text,renderer,path in protected)
                row = vars(r).copy(); row.pop("text")
                changed = r.text != text
                report.append(dict(file=str(path.relative_to(root)), changed=changed,
                                   before_bytes=len(text.encode()),after_bytes=len(r.text.encode()),**row))
                if changed:
                    pending.append((path,r.text))
        except Exception as exc:
            failed = True
            report.append({"file":str(path.relative_to(root)),"error":str(exc)})
            print(f"ERROR {path}: {exc}")
    if args.apply and not failed:
        for path,text in pending:
            path.write_bytes(text.encode("utf-8"))
    if args.report:
        args.report.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(f"SVG: {len(files)} scanned, {len(pending)} {'updated' if args.apply and not failed else 'proposed'}, {sum('error' in r for r in report)} errors")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
