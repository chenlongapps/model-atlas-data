"""Deterministic, offline logo validation and publication. No fetching or fuzzy matching."""
from collections import Counter
from datetime import date
import hashlib
import json
import math
from pathlib import Path, PurePosixPath
import re
import struct
import tomllib
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET
import zlib

ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
RIGHTS = {"clear", "unconfirmed", "restricted"}
CATEGORY_DIRECTORIES = {"model": "models", "organization": "organizations", "benchmark": "benchmarks"}
CATEGORY_BY_DIRECTORY = {directory: category for category, directory in CATEGORY_DIRECTORIES.items()}
LOGO_SPEC = Path("logos/logos.toml")
SVG_NS = "http://www.w3.org/2000/svg"
XLINK_NS = "http://www.w3.org/1999/xlink"
MAX_BYTES = 4 * 1024 * 1024
ELEMENTS = set("""svg g path rect circle ellipse line polyline polygon defs
linearGradient radialGradient stop clipPath mask pattern use symbol title desc
text tspan metadata filter feBlend feFlood feGaussianBlur feColorMatrix
feOffset feComposite""".split())
ATTRIBUTES = set("""id class aria-label aria-hidden role viewBox width height x y x1 x2 y1 y2
cx cy r rx ry fx fy d points transform fill fill-rule fill-opacity stroke
stroke-opacity stroke-width stroke-linecap stroke-linejoin stroke-miterlimit
stroke-dasharray stroke-dashoffset opacity clip-rule clip-path clipPathUnits
mask maskUnits maskContentUnits patternUnits patternContentUnits patternTransform
gradientUnits gradientTransform spreadMethod offset stop-color stop-opacity
preserveAspectRatio shape-rendering color-interpolation-filters filter filterUnits
primitiveUnits flood-color flood-opacity stdDeviation in in2 result type values
operator k1 k2 k3 k4 dx dy style version color vector-effect
font-size font-family font-weight text-anchor dominant-baseline enable-background""".split())
STYLE_PROPERTIES = set("""fill fill-rule fill-opacity stroke stroke-opacity stroke-width
stroke-linecap stroke-linejoin opacity clip-rule clip-path mask filter
stop-color stop-opacity color display visibility overflow flex flex-shrink
line-height width height shape-rendering mask-type mix-blend-mode""".split())
URL_PATTERN = re.compile(r"url\s*\(\s*['\"]?(#[a-zA-Z0-9_.:-]+)['\"]?\s*\)", re.I)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def https(value):
    if not nonempty(value):
        return False
    url = urlsplit(value)
    return url.scheme == "https" and bool(url.hostname) and not url.username and not url.password


def validate_svg(data, *, normalized=True):
    # Never allow active content, entity expansion, stylesheet processing,
    # external images/fonts/links or namespace extensions.
    try:
        decoded = data.decode("utf-8-sig")
    except UnicodeDecodeError as error:
        raise ValueError("SVG: UTF-8 required") from error
    require(not re.search(r"<!\s*(?:DOCTYPE|ENTITY)", decoded, re.I),
            "SVG: DTD/entity declaration prohibited")
    require(not re.search(r"<\?(?!xml\s)", decoded, re.I), "SVG: processing instruction prohibited")
    try:
        tree = ET.fromstring(data)
    except ET.ParseError as error:
        raise ValueError(f"SVG: invalid XML: {error}") from error
    require(tree.tag == f"{{{SVG_NS}}}svg", "SVG: expected svg namespace")
    vb = tree.get("viewBox")
    require(nonempty(vb), "SVG: missing viewBox")
    number = r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?"
    separator = r"(?:\s*,\s*|\s+)"
    valid_syntax = re.fullmatch(number + (separator + number) * 3, vb.strip())
    bounds = [float(x) for x in re.split(r"[\s,]+", vb.strip())] if valid_syntax else []
    require(len(bounds) == 4 and all(math.isfinite(x) for x in bounds)
            and bounds[2] > 0 and bounds[3] > 0, "SVG: invalid viewBox")
    if normalized:
        require("width" not in tree.attrib and "height" not in tree.attrib,
                "SVG: root width/height must be omitted")
        root_styles = {d.partition(":")[0].strip().lower()
                       for d in tree.get("style", "").split(";")}
        require(not root_styles & {"width", "height", "min-width", "min-height",
                                   "max-width", "max-height"},
                "SVG: root style must not constrain display size")
        require(math.isclose(bounds[2], bounds[3], rel_tol=1e-9),
                "SVG: viewBox must be square")
    ids, references = set(), set()
    for node in tree.iter():
        require(node.tag.startswith(f"{{{SVG_NS}}}") and
                node.tag.split("}", 1)[1] in ELEMENTS,
                f"SVG: prohibited element {node.tag}")
        for key, value in node.attrib.items():
            if key == "id":
                require(value not in ids, "SVG: duplicate ID")
                ids.add(value)
            require(not key.lower().split("}")[-1].startswith("on"), "SVG: event handler prohibited")
            if key in ("href", f"{{{XLINK_NS}}}href"):
                require(re.fullmatch(r"#[a-zA-Z0-9_.:-]+", value) is not None,
                        "SVG: only local href references allowed")
                references.add(value[1:])
                continue
            require(key in ATTRIBUTES, f"SVG: prohibited attribute {key}")
            if key == "style":
                for declaration in value.split(";"):
                    if not declaration.strip():
                        continue
                    prop, sep, _ = declaration.partition(":")
                    require(sep and prop.strip().lower() in STYLE_PROPERTIES,
                            f"SVG: prohibited CSS property {prop}")
                require(not re.search(r"image-set\s*\(|expression\s*\(", value, re.I),
                        "SVG: prohibited CSS function")
            require("/*" not in value, "SVG: CSS comments prohibited")
            require(not re.search(r"[\\@]|(?:https?|data|javascript|file):|//", value, re.I),
                    "SVG: external/encoded reference prohibited")
            for match in URL_PATTERN.finditer(value):
                references.add(match.group(1)[1:])
            require(not re.search(r"url\s*\(", URL_PATTERN.sub("", value), re.I),
                    "SVG: external CSS URL prohibited")
    require(references <= ids, "SVG: unresolved local reference")
    require(any(n.tag.split("}")[-1] in {"path", "rect", "circle", "ellipse", "line",
                    "polyline", "polygon", "text", "use"} for n in tree.iter()),
            "SVG: no drawable content")


def validate_png(data):
    require(data[:8] == b"\x89PNG\r\n\x1a\n", "PNG: invalid signature")
    offset, first, has_data = 8, True, False
    while offset + 12 <= len(data):
        length = struct.unpack_from(">I", data, offset)[0]
        tag = data[offset + 4:offset + 8]
        end = offset + 8 + length
        require(end + 4 <= len(data), "PNG: truncated chunk")
        payload = data[offset + 8:end]
        require(zlib.crc32(tag + payload) == struct.unpack_from(">I", data, end)[0],
                "PNG: bad chunk CRC")
        if first:
            require(tag == b"IHDR" and length == 13, "PNG: invalid header")
            width, height = struct.unpack_from(">II", payload)
            require(24 <= width <= 4096 and 24 <= height <= 4096, "PNG: invalid dimensions")
            first = False
        elif tag == b"IDAT":
            has_data = True
        elif tag == b"acTL":
            raise ValueError("PNG: animated image prohibited")
        if tag == b"IEND":
            require(length == 0 and has_data and end + 4 == len(data), "PNG: invalid ending")
            return
        offset = end + 4
    raise ValueError("PNG: missing IEND")


def benchmark_catalog(root):
    """Keep archived IDs addressable without publishing archived scores or definitions."""
    result = {}
    for folder in ("benchmarks", "archive/benchmarks"):
        require(not (root / folder).is_symlink(), f"{folder}: unsafe catalog")
        for path in sorted((root / folder).glob("*.toml")):
            require(not path.is_symlink(), f"{path}: unsafe definition")
            definition = tomllib.loads(path.read_text(encoding="utf-8"))
            key = definition.get("id")
            require(nonempty(key) and nonempty(definition.get("name")) and key not in result, f"{path}: invalid or duplicate benchmark ID")
            result[key] = {"name": definition["name"], "archived": folder != "benchmarks",
                           "organization": definition.get("organization"), "website": definition.get("url")}
    return result


def logo_relative_path(file, identifier, variant="default"):
    """Assets live in exactly one category directory; variants share their parent."""
    stem = identifier if variant == "default" else f"{identifier}-{variant}"
    require(isinstance(file, str) and file == PurePosixPath(file).as_posix()
            and "\\" not in file and not PurePosixPath(file).is_absolute(),
            f"{identifier}: invalid asset path")
    parts = PurePosixPath(file).parts
    require(".." not in parts and "." not in parts, f"{identifier}: invalid asset path")
    require(len(parts) == 2 and parts[0] in CATEGORY_BY_DIRECTORY,
            f"{identifier}: logo assets must be stored in {', '.join(CATEGORY_DIRECTORIES.values())}")
    require(parts[1] in {f"{stem}.svg", f"{stem}.png"},
            f"{identifier}: invalid filename {file!r}")
    return parts


def publication_files(files):
    """Publish canonical category paths and flat aliases for existing public URLs."""
    published = dict(files)
    for name, content in files.items():
        prefix, separator, relative = name.partition("logos/")
        if not separator or relative.count("/") != 1:
            continue
        alias = f"logos/{relative.split('/', 1)[1]}"
        require(published.get(alias, content) == content, f"{alias}: conflicting legacy alias")
        published.setdefault(alias, content)
    return published


def load(root, models):
    """Return (index, relative file bytes); optional only for legacy/test source trees."""
    directory = root / "logos"
    spec = directory / "logos.toml"
    require(not directory.is_symlink() and not spec.is_symlink(), "logos: symlinks prohibited")
    if not spec.exists():
        require(not directory.exists() or not any(path.is_file() for path in directory.rglob("*")),
                "logos/: missing logos.toml")
        return None, {}
    require(spec.is_file(), "logos: expected logos/logos.toml")
    with spec.open("rb") as stream:
        data = tomllib.load(stream)
    sections = ("logos", "labs", "families", "models", "providers", "organizations",
                "benchmarks", "provider_catalog", "organization_catalog", "benchmark_hosts")
    require(not data.keys() - set(sections), "logos/logos.toml: unknown section")
    tables = [data.get(key, {}) for key in sections]
    require(all(isinstance(value, dict) for value in tables), "logos/logos.toml: expected tables")
    (logos, labs, families, overrides, providers, organizations, benchmarks,
     provider_catalog, organization_catalog, hosts) = tables
    for catalog in (provider_catalog, organization_catalog):
        for key, entry in catalog.items():
            require(re.fullmatch(r"[a-z0-9]+(?:[-.][a-z0-9]+)*", key)
                    and isinstance(entry, dict) and nonempty(entry.get("name"))
                    and https(entry.get("website")) and not entry.keys() - {"name", "website", "reason"}
                    and ("reason" not in entry or nonempty(entry["reason"])), f"invalid logo identity: {key}")
    definitions = benchmark_catalog(root)
    for key, host in hosts.items():
        require(key in definitions and isinstance(host, str) and host in organization_catalog
                and key not in benchmarks, f"invalid or ambiguous benchmark fallback: {key}")
    files, hashes = {}, {}
    index = {}
    for identifier, asset in sorted(logos.items()):
        require(ID.fullmatch(identifier) is not None and isinstance(asset, dict), f"invalid logo ID: {identifier}")
        required = {"name", "file", "website", "source", "license", "license_url"}
        optional = {"notes", "variants", "variant_sources", "preferred_background", "rights",
                    "conversion", "source_format", "verified_at"}
        require(required <= asset.keys() <= (required | optional),
                f"{identifier}: missing/unknown metadata")
        require(all(nonempty(asset[k]) for k in required), f"{identifier}: invalid metadata")
        require(all(https(asset[k]) for k in ("website", "source", "license_url")), f"{identifier}: invalid HTTPS URL")
        require(asset.get("conversion", "original") in
                ("original", "extracted", "traced", "ai-assisted", "manual"), f"{identifier}: invalid conversion")
        if "source_format" in asset:
            require(asset["source_format"] in ("svg", "png", "ico", "jpeg", "html", "webp", "pdf", "eps", "ai"),
                    f"{identifier}: invalid source format")
        if "verified_at" in asset:
            verified = asset["verified_at"]
            require(isinstance(verified, str) and date.fromisoformat(verified).isoformat() == verified,
                    f"{identifier}: invalid verification date")
        if "notes" in asset:
            require(nonempty(asset["notes"]), f"{identifier}: invalid notes")
        # Rights grading is a record, not a permission: RESTRICTED assets are kept for
        # referential identification and must carry the actual terms and a takedown note.
        if "rights" in asset:
            require(asset["rights"] in RIGHTS, f"{identifier}: invalid rights {asset['rights']!r}")
            if asset["rights"] == "restricted":
                require(nonempty(asset.get("notes")), f"{identifier}: restricted asset requires notes")
                require(asset["license"].startswith("RESTRICTED"),
                        f"{identifier}: restricted asset requires a RESTRICTED license summary")
        require(not asset["license"].startswith("RESTRICTED") or asset.get("rights") == "restricted",
                f"{identifier}: RESTRICTED license requires rights = \"restricted\"")
        if "preferred_background" in asset:
            require(asset["preferred_background"] in ("light", "dark"), f"{identifier}: invalid contrast hint")
        variants = asset.get("variants", {})
        require(isinstance(variants, dict) and not variants.keys() - {"dark", "light", "monochrome"},
                f"{identifier}: invalid variants")
        variant_sources = asset.get("variant_sources", {})
        require(isinstance(variant_sources, dict) and variant_sources.keys() <= variants.keys()
                and all(https(v) for v in variant_sources.values()), f"{identifier}: invalid variant sources")
        details = {}
        category = None
        for variant, file in [("default", asset["file"]), *variants.items()]:
            parts = logo_relative_path(file, identifier, variant)
            variant_category = CATEGORY_BY_DIRECTORY[parts[0]]
            require(category in (None, variant_category),
                    f"{identifier}: variants must stay in the same category directory")
            category = variant_category
            path = directory / file
            require(path.is_file() and not path.is_symlink(), f"{identifier}: missing/symlink file {file}")
            content = path.read_bytes()
            require(0 < len(content) <= MAX_BYTES, f"{file}: invalid size")
            try:
                (validate_svg if path.suffix == ".svg" else validate_png)(content)
            except ValueError as error:
                raise ValueError(f"{file}: {error}") from error
            digest = hashlib.sha256(content).hexdigest()
            require(digest not in hashes, f"{file}: duplicate asset {hashes.get(digest)}")
            hashes[digest] = file
            relative = f"logos/{file}"
            require(relative not in files, f"{file}: duplicate filename")
            files[relative] = content
            details[variant] = {"sha256": digest, "size": len(content), "format": path.suffix[1:]}
        index[identifier] = {**asset, "category": category,
                             "file": f"logos/{asset['file']}", **details.pop("default")}
        if variants:
            index[identifier]["variant_info"] = details
            index[identifier]["variants"] = {k: f"logos/{v}" for k, v in variants.items()}
    actual = set()
    for path in directory.rglob("*"):
        require(not path.is_symlink(), f"{path}: symlinks prohibited")
        if path.is_dir():
            relative = path.relative_to(directory).as_posix()
            require("/" not in relative, f"logos/{relative}: nested asset directories are not allowed")
            require(relative in CATEGORY_BY_DIRECTORY, f"logos/{relative}: undefined category directory {relative}")
        elif path.is_file() and path != spec:
            actual.add(path.relative_to(directory).as_posix())
    expected = {name[len("logos/"):] for name in files}
    for relative in sorted(actual - expected):
        top = relative.split("/", 1)[0]
        if "/" not in relative:
            raise ValueError(f"logos/{relative}: logo assets must not be stored directly in logos/; "
                             f"use {', '.join(CATEGORY_DIRECTORIES.values())}/")
        require(top in CATEGORY_BY_DIRECTORY, f"logos/{relative}: undefined category directory {top}")
        require(relative.count("/") == 1, f"logos/{relative}: nested asset directories are not allowed")
    require(actual == expected, f"logos: unreferenced or invalid assets {sorted(actual - expected)}")
    valid_labs = {key.split("/", 1)[0] for key in models}
    valid_families = {f"{key.split('/', 1)[0]}/{model['family']}" for key, model in models.items()
                      if isinstance(model.get("family"), str) and model["family"]}
    used = set()
    for mapping, valid, label in [(labs, valid_labs, "labs"), (families, valid_families, "families"),
                                  (overrides, models.keys(), "models"), (providers, provider_catalog, "providers"),
                                  (organizations, organization_catalog, "organizations"),
                                  (benchmarks, definitions, "benchmarks")]:
        for key, identifier in mapping.items():
            require(key in valid, f"{label}: unknown identity {key}")
            require(isinstance(identifier, str) and identifier in logos, f"{label}.{key}: unknown logo")
            used.add(identifier)
    require(used == logos.keys(), f"logos: unreferenced resource IDs {sorted(logos.keys() - used)}")
    resolved = {}
    for key, model in models.items():
        lab = key.split("/", 1)[0]
        resolved[key] = overrides.get(key, families.get(f"{lab}/{model.get('family', '')}", labs.get(lab)))
    family_resolved, family_details, family_stats = resolve_family_coverage(
        models, index, labs, families, overrides, providers, resolved)
    notice = root / "docs/third-party-notices.txt"
    if logos or notice.exists() or notice.is_symlink():
        require(not notice.is_symlink() and notice.is_file(), "unsafe logo license notice")
        content = notice.read_bytes()
        require(0 < len(content) <= MAX_BYTES, "invalid logo license notice")
        content.decode("utf-8")
        files["third-party-notices.txt"] = content
    display = dict(benchmarks)
    for key, host in hosts.items():
        require(host in organizations, f"{key}: missing host logo")
        display[key] = organizations[host]
    catalog = {"providers": provider_catalog, "organizations": organization_catalog, "benchmarks": definitions}
    mappings = {"labs": labs, "families": family_resolved, "models": resolved, "providers": providers,
                "organizations": organizations, "benchmarks": display}
    identities = {"labs": valid_labs, "families": valid_families, "models": models.keys(),
                  "providers": provider_catalog.keys(), "organizations": organization_catalog.keys(),
                  "benchmarks": definitions.keys()}
    missing = {kind: sorted(key for key in keys if not mappings[kind].get(key))
               for kind, keys in identities.items()}
    return {"schema_version": 1, "logos": index, **mappings, "catalog": catalog,
            "missing": missing, "benchmark_hosts": hosts,
            "overrides": overrides, "family_overrides": families,
            "family_details": family_details, "family_stats": family_stats}, files


def resolve_family_coverage(models, logos, labs, families, overrides, providers, resolved_models):
    """Resolve each lab/family's effective logo, source layer and coverage status.

    Priority for individual models stays overrides -> families -> labs. A family
    uses its [families] mapping, or [labs] fallback, unless [models] overrides
    give every member the same different logo. Physical asset category is kept.
    """
    members = {}
    for key, model in sorted(models.items()):
        family = model.get("family")
        if isinstance(family, str) and family:
            members.setdefault(f"{key.split('/', 1)[0]}/{family}", []).append(key)
    lab_logo_ids = set(labs.values())
    provider_logo_ids = set(providers.values())
    override_models_by_logo = {}
    for model_id, logo_id in overrides.items():
        override_models_by_logo.setdefault(logo_id, set()).add(model_id)

    pass1 = {}
    for key, mids in members.items():
        lab = key.split("/", 1)[0]
        default_logo = families.get(key) or labs.get(lab)
        default_layer = "families" if key in families else "labs"
        values = [resolved_models[m] for m in mids]
        distinct = set(values)
        if len(distinct) == 1 and None not in distinct and next(iter(distinct)) != default_logo:
            logo_id, layer = next(iter(distinct)), "models"
        else:
            logo_id, layer = default_logo, default_layer
        mixed = any(value != logo_id for value in values)
        pass1[key] = (logo_id, layer, mids, mixed)

    explicit_users = Counter(
        logo_id for logo_id, layer, _, _ in pass1.values()
        if logo_id is not None and layer in ("families", "models"))
    details = {}
    for key, (logo_id, layer, mids, mixed) in pass1.items():
        outside_overrides = bool(override_models_by_logo.get(logo_id, set()) - set(mids))
        if logo_id is None:
            status = "missing"
        elif layer == "labs" or logo_id in lab_logo_ids or logos[logo_id]["category"] == "organization":
            status = "lab_fallback"
        elif explicit_users[logo_id] > 1 or logo_id in provider_logo_ids or outside_overrides:
            status = "brand_reuse"
        else:
            status = "dedicated"
        details[key] = {
            "logo": logo_id,
            "status": status,
            "layer": layer,
            "model_count": len(mids),
            "model_overrides": {m: overrides[m] for m in mids if m in overrides},
            "mixed": mixed,
        }
    counts = Counter(d["status"] for d in details.values())
    stats = {
        "total": len(details),
        "dedicated": counts["dedicated"],
        "brand_reuse": counts["brand_reuse"],
        "lab_fallback": counts["lab_fallback"],
        "available": len(details) - counts["missing"],
        "missing": counts["missing"],
    }
    return {k: d["logo"] for k, d in details.items()}, details, stats


def output_files(root, output):
    """Manifest validation: published assets must exactly match built index and source bytes."""
    spec = root / "logos" / "logos.toml"
    model_path = output / "models.json"
    if not spec.exists():
        require(not (output / "logos.json").exists() and not (output / "logos").exists() and not (output / "third-party-notices.txt").exists(),
                "unexpected logo output without source")
        return {}
    models = json.loads(model_path.read_text(encoding="utf-8"))
    index, files = load(root, models)
    files["logos.json"] = (json.dumps(index, ensure_ascii=False, allow_nan=False,
                                    sort_keys=True, indent=2) + "\n").encode("utf-8")
    files = publication_files(files)
    directory = output / "logos"
    require(not directory.is_symlink() and directory.is_dir(), "missing/unsafe logo output directory")
    actual = set()
    for path in directory.rglob("*"):
        require(not path.is_symlink(), f"{path}: unsafe symlink in logo output")
        if path.is_file():
            actual.add(path.relative_to(output).as_posix())
    require(actual == {name for name in files if name.startswith("logos/")},
            "logo output file set mismatch")
    for name, content in files.items():
        target = output / name
        require(target.is_file() and not target.is_symlink() and target.read_bytes() == content,
                f"{name}: missing, unsafe or mismatched logo output")
    return {name: {"sha256": hashlib.sha256(content).hexdigest(), "size": len(content)}
            for name, content in sorted(files.items())}