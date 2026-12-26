"""Offline SVG viewport normalization; original vector elements are never retraced.

Requires the system librsvg/cairo libraries and Pillow only for visual maintenance.
The regular repository validator has no renderer dependency.
"""
from __future__ import annotations

import argparse
import ctypes as C
import ctypes.util
from dataclasses import dataclass, asdict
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


@dataclass(frozen=True)
class OpticalMetrics:
    extent: float
    center: tuple[float, float]
    centroid: tuple[float, float]
    margins: tuple[float, float, float, float]  # left, top, right, bottom
    aspect: float
    ink: float
    density: float  # alpha-weighted area relative to square of visible longest edge


def optical_metrics(image):
    """Measure all visible alpha (even antialiased/fringe pixels), independently of color."""
    l, t, r, b = bounds(image)
    w, h = r-l, b-t
    W, H = image.size
    if W != H:
        raise ValueError("optical measurements require a square raster")
    alpha = image.getchannel("A")
    # Float BOX projections retain fractional alpha when collapsing each row or column.
    # This avoids treating a transparent hole or faint antialias pixel as solid ink.
    floating = alpha.convert("F")
    def centroid(axis):
        from PIL import Image
        projected = floating.resize((W, 1) if axis == 0 else (1, H), Image.Resampling.BOX)
        data = getattr(projected, "get_flattened_data", projected.getdata)
        weights = list(data())
        return sum((i+.5)*v for i, v in enumerate(weights))/(sum(weights)*W)
    ink = sum(i*v for i,v in enumerate(alpha.histogram()))/(255*W*H)
    extent = max(w,h)/W
    return OpticalMetrics(extent, ((l+r)/2/W, (t+b)/2/H), (centroid(0),centroid(1)),
                          (l/W,t/H,(W-r)/W,(H-b)/H), min(w,h)/max(w,h), ink,
                          ink/(extent*extent))


def occupancy(image):
    """Compatibility: longest visible side and geometric center."""
    l,t,r,b = bounds(image)
    return max(r-l,b-t)/image.width, ((l+r)/2/image.width, (t+b)/2/image.height)


def measure_reference(root, renderer):
    """The existing official standalone OpenAI Blossom is the read-only visual reference."""
    path = root/"logos"/"organizations"/"openai.svg"
    text = path.read_text(encoding="utf-8")
    validate_svg(text.encode("utf-8"))
    return optical_metrics(renderer.render(text))


def target_ratio(image, reference):
    """Moderate ink-based scaling around the measured Blossom (not a single bbox target).

    Ink density includes aspect: a long wordmark or fine outline has less ink than
    a compact solid mark. The fifth-root adjustment softens differences without
    making sparse logos enormous or dense logos illegible at 16px.
    """
    m = optical_metrics(image)
    return ratio_for_metrics(m, reference)


def ratio_for_metrics(m, reference):
    raw = reference.extent * (reference.density/max(m.density, .015))**.20
    # A generous but finite extent for extremely narrow wordmarks/marks.
    max_factor = 1.53 if m.aspect < .22 else 1.42
    return max(reference.extent*.86, min(reference.extent*max_factor, raw))


def optical_anchor(m, side_ratio):
    """Blend just a quarter of the alpha centroid offset into the bbox center.

    Bound optical movement to 2.5% of the *new* canvas. This preserves each
    original construction rather than chasing a mathematically perfect centroid.
    """
    limit = .025 * side_ratio
    return tuple(c + max(-limit,min(limit,(a-c)*.25)) for c,a in zip(m.center,m.centroid))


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
    before_metrics: OpticalMetrics
    after_metrics: OpticalMetrics
    target: float
    reason: str


def normalize(text, renderer, protected=False, ratio=None, reference=None):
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
    metrics = optical_metrics(original)
    before = (metrics.extent, metrics.center)
    bx,by,bw,bh = visible_box(old,original)
    if protected:
        goal = before[0]
    else:
        reference = reference or measure_reference(Path(__file__).resolve().parents[1], renderer)
        goal = ratio if ratio is not None else ratio_for_metrics(metrics, reference)
    nonsquare = not math.isclose(old[2],old[3],rel_tol=1e-9)
    if protected:
        # Existing official clear space is preserved byte-for-byte when compliant.
        # A non-square official canvas may only be extended, never trimmed.
        new = square(old)
        reason = "official-clear-space"
    else:
        side = max(bw,bh)/goal
        old_square = square(old)
        side_ratio = side/old_square[2]
        anchor = optical_anchor(metrics, side_ratio)
        if (not nonsquare and abs(before[0]-goal) <= .012
                and max(abs(v-.5) for v in anchor) <= .008):
            new = old
            reason = "already-balanced"
        else:
            x,y,scale,_ = old_square
            new = (x+anchor[0]*scale-side/2, y+anchor[1]*scale-side/2, side, side)
            reason = "optical-balance"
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
    after_metrics = optical_metrics(actual)
    after = (after_metrics.extent, after_metrics.center)
    if not protected and (abs(after[0]-goal) > .025
            or max(abs(v-.5) for v in optical_anchor(after_metrics,1)) > .015
            or min(after_metrics.margins) < .07):
        raise ValueError(f"unexpected normalized bounds: {after} target {goal}")
    return Result(candidate,before,after,bool(root.get("width") or root.get("height") or strip_size(text)!=text),
                  missing,nonsquare,new!=old,wrapped,protected,err,metrics,after_metrics,goal,reason)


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
    reference = measure_reference(root,renderer)
    print(f"OpenAI reference: extent={reference.extent:.4f}, ink={reference.ink:.4f}, "
          f"margins={tuple(round(v,4) for v in reference.margins)}, center={reference.center}")
    report, pending, failed = [], [], False
    for path in files:
        try:
            text = path.read_bytes().decode("utf-8")
            if args.check:
                validate_svg(text.encode("utf-8"))
                image = renderer.render(text)
                metrics = optical_metrics(image)
                goal = metrics.extent if path in protected else ratio_for_metrics(metrics,reference)
                report.append({"file":str(path.relative_to(root)),"occupancy":metrics.extent,
                               "center":metrics.center,"metrics":asdict(metrics),"target":goal,
                               "protected":path in protected})
                if path not in protected and (abs(metrics.extent-goal) > .025
                        or max(abs(c-.5) for c in optical_anchor(metrics,1)) > .015):
                    print(f"warning: {path.name}: optical occupancy={metrics.extent:.3f}, "
                          f"target={goal:.3f}, center={metrics.center}, centroid={metrics.centroid}")
            else:
                r = normalize(text,renderer,path in protected,reference=reference)
                row = asdict(r); row.pop("text")
                changed = r.text != text
                report.append(dict(file=str(path.relative_to(root)), changed=changed,
                                   before_bytes=len(text.encode()),after_bytes=len(r.text.encode()),**row))
                if changed:
                    pending.append((path,r.text))
        except Exception as exc:
            failed = True
            report.append({"file":str(path.relative_to(root)),"error":str(exc)})
            print(f"ERROR {path}: {exc}")
    by_file = {row["file"]: row for row in report if "error" not in row}
    for key, entry in spec.items():
        names = ["logos/"+f for f in [entry["file"],*entry.get("variants",{}).values()]]
        measured = [(name,by_file[name].get("after_metrics",by_file[name].get("metrics")))
                    for name in names if name in by_file]
        if len(measured) < 2:
            continue
        first = measured[0][1]
        for name, m in measured[1:]:
            # Distinct artwork can legitimately have different longest edges.
            # Warn rather than forcing geometry or silently mixing variant sizes.
            if (abs(first["extent"]-m["extent"]) > .025
                    or max(abs(x-y) for x,y in zip(first["center"],m["center"])) > .025
                    or max(abs(x-y) for x,y in zip(first["centroid"],m["centroid"])) > .04):
                print(f"warning: variant spacing {key}: {measured[0][0]} vs {name}")
    if args.apply and not failed:
        for path,text in pending:
            path.write_bytes(text.encode("utf-8"))
    if args.report:
        args.report.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(f"SVG: {len(files)} scanned, {len(pending)} {'updated' if args.apply and not failed else 'proposed'}, {sum('error' in r for r in report)} errors")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
