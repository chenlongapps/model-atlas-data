"""Build JSON and Benchmark result TOML using Python 3.11+."""

import argparse
from contextlib import ExitStack
from datetime import date
import json
import math
from pathlib import Path
import re
import sys
import tempfile
import tomllib
from urllib.parse import urlsplit

if __package__:
    from . import benchmark_results, logo_resources
else:
    import benchmark_results
    import logo_resources


ROOT = Path(__file__).resolve().parent.parent
SLUG = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")
RESULT_TEXT_FIELDS = ("name", "metric", "version", "dataset", "effort", "variant", "harness", "source", "date",
                      "cost_unit", "cost_source", "source_type", "evaluator", "unit", "published_date")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def text(value):
    return isinstance(value, str) and bool(value.strip())


def number(value):
    return type(value) in (int, float) and (type(value) is int or math.isfinite(value))


def fields(data, types, label):
    require(isinstance(data, dict), f"{label}: expected a table")
    for key, expected in types.items():
        if key in data:
            require(type(data[key]) is expected, f"{label}.{key}: expected {expected.__name__}")
            if expected is str:
                require(text(data[key]), f"{label}.{key}: expected a nonempty string")


def http_url(value):
    if not text(value):
        return False
    parsed = urlsplit(value)
    return parsed.scheme in ("http", "https") and bool(parsed.netloc)


def validate_parameter_metadata(data):
    """Validate only our parameter convention; other metadata stays open."""
    metadata = data.get("metadata", {})
    require(isinstance(metadata, dict), "metadata: expected a table")
    if "modelatlas" not in metadata:
        return
    atlas = metadata["modelatlas"]
    require(isinstance(atlas, dict), "metadata.modelatlas: expected a table")
    if "parameters" not in atlas:
        return
    params = atlas["parameters"]
    label = "metadata.modelatlas.parameters"
    require(isinstance(params, dict), f"{label}: expected a table")
    counts = {"total_billion", "active_billion"}

    def observation(entry, where, allowed):
        require(isinstance(entry, dict), f"{where}: expected a table")
        require(not entry.keys() - allowed, f"{where}: unsupported fields")
        for key in counts & entry.keys():
            require(number(entry[key]) and entry[key] > 0,
                    f"{where}.{key}: expected a finite positive number")
        if counts <= entry.keys():
            require(entry["active_billion"] <= entry["total_billion"],
                    f"{where}: active_billion exceeds total_billion")
        if counts & entry.keys() or "sources" in entry:
            sources = entry.get("sources")
            require(isinstance(sources, list) and bool(sources) and all(http_url(v) for v in sources),
                    f"{where}.sources: expected a nonempty array of HTTP(S) URLs")
            require(len(sources) == len(set(sources)), f"{where}.sources: duplicate URLs")
        if "notes" in entry:
            require(text(entry["notes"]), f"{where}.notes: expected a nonempty string")

    observation(params, label, counts | {"sources", "notes", "components"})
    components = params.get("components", [])
    if "components" in params:
        require(isinstance(components, list) and bool(components),
                f"{label}.components: expected a nonempty array of tables")
    require(bool(params.keys() & counts) or bool(components),
            f"{label}: at least one model or component parameter count is required")
    seen = set()
    for index, component in enumerate(components):
        where = f"{label}.components[{index}]"
        observation(component, where, counts | {"name", "sources", "notes"})
        require(text(component.get("name")), f"{where}.name: required nonempty string")
        require(bool(component.keys() & counts), f"{where}: at least one parameter count is required")
        require(component["name"] not in seen, f"{where}.name: duplicate component name")
        seen.add(component["name"])


def validate_model(data):
    """Basic structure checks only; preserve unknown JSON-compatible fields."""
    require(type(data.get("schema")) is int and data["schema"] == 2, "expected schema = 2")
    require(text(data.get("name")), "name: required nonempty string")
    fields(data, {**{key: str for key in ("description", "family", "type", "knowledge",
                                        "release_date", "last_updated", "license")},
                  "open_weights": bool, "v2_only": bool, "modalities": dict,
                  "capabilities": dict, "limit": dict, "metadata": dict,
                  "links": list, "weights": list, "benchmarks": list}, "model")
    validate_parameter_metadata(data)
    require("lab_display_name" not in data.get("metadata", {}).get("modelatlas", {}),
            "metadata.modelatlas.lab_display_name is generated from config/labs.toml")
    for key, values in data.get("modalities", {}).items():
        if key in ("input", "output"):
            require(isinstance(values, list) and all(text(v) for v in values),
                    f"modalities.{key}: expected an array of strings")
    caps = data.get("capabilities", {})
    fields(caps, {"tools": dict, "reasoning": dict, "temperature": bool,
                  "top_p": bool, "top_k": bool}, "capabilities")
    for key in ("tools", "reasoning"):
        if key in caps:
            fields(caps[key], {"supported": bool}, f"capabilities.{key}")
    limits = data.get("limit", {})
    for key in ("context", "input", "output", "request_bytes"):
        if key in limits:
            require(number(limits[key]) and limits[key] >= 0, f"limit.{key}: invalid number")
    for key in ("links", "weights"):
        for entry in data.get(key, []):
            fields(entry, {field: str for field in ("url", "label", "type", "format", "quantization")}, key)
            require(http_url(entry.get("url")), f"{key}.url: expected an HTTP(S) URL")
    seen = set()
    for index, result in enumerate(data.get("benchmarks", [])):
        label = f"benchmarks[{index}]"
        fields(result, {key: str for key in RESULT_TEXT_FIELDS}, label)
        require(text(result.get("name")), f"{label}.name: required")
        if "version" in result:
            require(benchmark_results.valid_version(result["version"]), f"{label}.version: omit unknown or placeholder versions")
        score = result.get("score")
        require(number(score) or text(score), f"{label}.score: expected a finite number or nonempty string")
        if "source" in result:
            require(http_url(result["source"]), f"{label}.source: expected an HTTP(S) URL")
        if "source_type" in result:
            require(result["source_type"] in ("official", "independent", "community"),
                    f"{label}.source_type: expected official, independent or community")
        if "source_type" in result or "evaluator" in result or "published_date" in result:
            require("source" in result, f"{label}.source: provenance requires a source URL")
        if "published_date" in result:
            value = result["published_date"]
            try:
                valid = date.fromisoformat(value).isoformat() == value
            except ValueError:
                valid = False
            require(valid, f"{label}.published_date: expected YYYY-MM-DD")
        require(("cost" in result) == ("cost_unit" in result),
                f"{label}.cost: cost and cost_unit must be supplied together")
        if "cost" in result:
            require(number(result["cost"]) and result["cost"] >= 0,
                    f"{label}.cost: expected a finite nonnegative number")
            require(http_url(result.get("cost_source", result.get("source"))),
                    f"{label}.cost_source: cost requires an HTTP(S) cost_source or source")
        if "cost_source" in result:
            require("cost" in result and http_url(result["cost_source"]),
                    f"{label}.cost_source: expected an HTTP(S) URL and cost")
        # Cost is an observation, not an evaluation condition. Cost metadata must
        # not hide duplicate/conflicting scores. Preserve future conditions.
        # Missing effort stays distinct from any explicit value; never infer defaults.
        # Reclassifying a run or dating its publication cannot create a new run.
        observations = {"score", "source_type", "published_date", "unit", *benchmark_results.COST_FIELDS}
        identity = json.dumps({k: v for k, v in result.items() if k not in observations},
                              sort_keys=True, allow_nan=False)
        require(identity not in seen, f"{label}: duplicate or conflicting benchmark record")
        seen.add(identity)


def validate_definition(data):
    for key in ("id", "name", "category", "metric", "unit"):
        require(text(data.get(key)), f"{key}: required nonempty string")
    if "version" in data:
        require(benchmark_results.valid_version(data["version"]), "version: omit unknown or placeholder versions")
    require(SLUG.fullmatch(data["id"]), "id: invalid Benchmark ID")
    require(type(data.get("higher_is_better")) is bool, "higher_is_better: required boolean")
    fields(data, {key: str for key in ("description", "organization", "url", "methodology")}, "benchmark")
    fields(data, {key: str for key in ("detail", "scoring", "format", "full_name", "license",
                                        "verified_on", "released_on", "version_released_on")}, "benchmark")
    for key in ("verified_on", "released_on", "version_released_on"):
        if key in data:
            require(date.fromisoformat(data[key]).isoformat() == data[key], f"{key}: expected YYYY-MM-DD")
    for key in ("aliases", "metric_aliases", "datasets", "capabilities", "languages", "modalities", "sources"):
        if key not in data:
            continue
        values = data[key]
        require(isinstance(values, list) and values and all(map(text, values))
                and len(set(values)) == len(values), f"{key}: expected unique nonempty strings")
        if key == "sources":
            require(all(map(http_url, values)), "sources: expected HTTP(S) URLs")
        if key in ("aliases", "metric_aliases"):
            require(data["name" if key == "aliases" else "metric"] not in values, f"{key}: redundant alias")
    if "min_score" in data and "max_score" in data:
        require(number(data["min_score"]) and number(data["max_score"])
                and data["min_score"] < data["max_score"], "invalid score range")
    if "popularity" in data:
        require(number(data["popularity"]) and 0 <= data["popularity"] <= 1,
                "popularity: expected a finite number between 0 and 1")
    if "compatible_versions" in data:
        versions = data["compatible_versions"]
        require("version" in data, "compatible_versions: a formal version is required")
        require(isinstance(versions, list) and all(benchmark_results.valid_version(version) for version in versions),
                "compatible_versions: expected an array of formal version strings")
        require(len(versions) == len(set(versions)) and data["version"] not in versions,
                "compatible_versions: entries must be unique and differ from version")
    for key in ("min_score", "max_score"):
        if key in data:
            require(number(data[key]), f"{key}: expected a finite number")
    for key in ("url", "methodology"):
        if key in data:
            require(http_url(data[key]), f"{key}: expected an HTTP(S) URL")


def load_sources(root):
    models, definitions, locales = {}, {}, {}
    errors = []
    for directory in ("models", "benchmarks", "i18n"):
        base = root / directory
        require(not base.is_symlink(), f"{directory}/: symlink not allowed")
        require(not base.exists() or base.is_dir(), f"{directory}/: expected a directory")
        for path in sorted(base.rglob("*.toml")):
            relative = path.relative_to(root)
            try:
                require(not any((root / p).is_symlink() for p in (relative, *relative.parents)),
                        "symlink not allowed")
                with path.open("rb") as source:
                    data = tomllib.load(source)
                if directory == "models":
                    require(len(relative.parts) == 3
                            and all(SLUG.fullmatch(v) for v in (relative.parts[1], path.stem)),
                            "expected models/<lab>/<model-id>.toml")
                    validate_model(data)
                    models[f"{relative.parts[1]}/{path.stem}"] = data
                elif directory == "benchmarks":
                    validate_definition(data)
                    identifier = data["id"]
                    require(identifier not in definitions, f"duplicate Benchmark ID: {identifier}")
                    definitions[identifier] = {k: v for k, v in data.items() if k != "id"}
                else:
                    require(len(relative.parts) == 2 and SLUG.fullmatch(path.stem),
                            "expected i18n/<language>.toml")
                    locales[path.stem] = data
            except (OSError, ValueError, TypeError) as error:
                errors.append(f"{relative.as_posix()}: {error}")
    if not models:
        errors.append("models/: 未找到有效模型文件。")
    require(not errors, "\n".join(errors))
    return models, definitions, locales


def lab_names(root, labs):
    path = root / "config/labs.toml"
    require(not path.parent.is_symlink() and not path.is_symlink(), "config/labs.toml: symlink not allowed")
    with path.open("rb") as source:
        try:
            data = tomllib.load(source)
        except ValueError as error:
            raise ValueError(f"config/labs.toml: {error}") from error
    require(set(data) == {"display_names"} and isinstance(data["display_names"], dict),
            "config/labs.toml: expected [display_names]")
    names = data["display_names"]
    for lab, name in names.items():
        require(SLUG.fullmatch(lab), f"config/labs.toml: invalid LAB ID {lab!r}")
        require(text(name) and name == name.strip() and name.isprintable(),
                f"config/labs.toml: invalid display name for {lab}")
    require(names.keys() == labs, f"config/labs.toml: missing LAB IDs {sorted(labs - names.keys())}, "
            f"unknown LAB IDs {sorted(names.keys() - labs)}")
    return names


def check_references(models, definitions, locales):
    warnings = []
    for language, data in locales.items():
        label = f"i18n/{language}.toml"
        fields(data, {"model": dict, "benchmark": dict}, label)
        for section, key, sources in (("model", "descriptions", models),
                                      ("benchmark", "description", definitions),
                                      ("benchmark", "detail", definitions),
                                      ("benchmark", "scoring", definitions)):
            tables = data.get(section, {})
            fields(tables, {key: dict}, f"{label}:{section}")
            translations = tables.get(key, {})
            for identifier, value in translations.items():
                require(identifier in sources, f"{label}:{section}.{key}: unknown ID {identifier}")
                require(text(value), f"{label}:{section}.{key}.{identifier}: expected a nonempty string")
                if key in ("detail", "scoring"):
                    require(key in sources[identifier], f"{label}: missing source {key} for {identifier}")
            source_key = "description" if section == "model" else key
            missing = sum(source_key in source and identifier not in translations
                          for identifier, source in sources.items())
            if missing:
                warnings.append(f"{label}: 缺少 {missing} 个 {section} 描述翻译（允许缺失，不填充回退值）。")
    return warnings


def benchmark_selection(root, definitions):
    path = root / "config/benchmark-selection.toml"
    require(not path.is_symlink(), f"{path}: symlink not allowed")
    if not path.exists():
        return []
    with path.open("rb") as source:
        config = tomllib.load(source)
    require(set(config) == {"benchmarks"} and isinstance(config["benchmarks"], list),
            f"{path.name}: expected [[benchmarks]]")
    selected = []
    for n, entry in enumerate(config["benchmarks"], 1):
        label = f"{path.name}: benchmarks #{n}"
        fields(entry, {"id": str, "name": str, "version": str}, label)
        if set(entry) == {"id"}:
            identifier = entry["id"]
            require(identifier in definitions, f"{label}: unknown ID {identifier}")
        else:
            require(set(entry) == {"name", "version"} and entry["version"] == "latest",
                    f"{label}: expected id or name with version = 'latest'")
            name = entry["name"]
            versions = {}
            for key, definition in definitions.items():
                if definition["name"] != name:
                    continue
                version = definition.get("version", "")
                if re.fullmatch(r"[vV]?[0-9]+(?:\.[0-9]+)*", version):
                    parts = [int(p) for p in version.lstrip("vV").split(".")]
                    while len(parts) > 1 and parts[-1] == 0:
                        parts.pop()
                    versions.setdefault(tuple(parts), []).append(key)
            require(versions, f"{label}: no numeric version for {name}")
            latest = versions[max(versions)]
            require(len(latest) == 1, f"{label}: ambiguous latest for {name}; specify id: {latest}")
            identifier = latest[0]
        require(identifier not in selected, f"{label}: duplicate ID {identifier}")
        selected.append(identifier)
    return selected


def build(root, output, *, write_results=True):
    models, definitions, locales = load_sources(root)
    names = lab_names(root, {key.split("/")[0] for key in models})
    for key, model in models.items():
        atlas = model.setdefault("metadata", {}).setdefault("modelatlas", {})
        atlas["lab_display_name"] = names[key.split("/")[0]]
    selection = benchmark_selection(root, definitions)
    index = benchmark_results.definition_index(definitions.items())
    for selector, ids in benchmark_results.selector_conflicts(index):
        if any(selector[0] != definitions[i]["name"] or selector[2] != definitions[i]["metric"]
               for i in ids):
            raise ValueError(f"ambiguous benchmark alias: {selector} {ids}")
    results, warnings = benchmark_results.collect_results(models, definitions)
    warnings.extend(check_references(models, definitions, locales))
    documents = {Path("models.json"): models, Path("benchmarks.json"): definitions,
                 Path("benchmark-selection.json"): selection,
                 Path(benchmark_results.JSON_FILE): results}
    documents.update({Path("i18n") / f"{language}.json": data for language, data in locales.items()})
    logo_index, logo_files = logo_resources.load(root, models)
    if logo_index is not None:
        documents[Path("logos.json")] = logo_index
    # Serialize everything before touching existing output. Reject TOML dates and NaN/Infinity
    # rather than silently changing their types or emitting nonstandard JSON.
    serialized = {}
    for path, data in documents.items():
        try:
            serialized[path] = json.dumps(data, ensure_ascii=False, allow_nan=False,
                                          sort_keys=True, indent=2) + "\n"
        except (ValueError, TypeError) as error:
            raise ValueError(f"{path.as_posix()}: JSON serialization failed: {error}") from error
    require(not output.is_symlink(), f"{output}: symlink not allowed")
    require(not output.exists() or output.is_dir(), f"{output}: expected a directory")
    require(not (output / "i18n").is_symlink(), f"{output / 'i18n'}: symlink not allowed")
    require(not (output / "i18n").exists() or (output / "i18n").is_dir(),
            f"{output / 'i18n'}: expected a directory")
    # Refuse stale language artifacts instead of silently publishing them or deleting files.
    for path in sorted((output / "i18n").glob("*.json")):
        require(path.relative_to(output) in documents, f"{path}: 无对应语言源文件，请先移走旧产物。")
    logo_dir = output / "logos"
    require(not logo_dir.is_symlink(), f"{logo_dir}: symlink not allowed")
    require(not logo_dir.exists() or logo_dir.is_dir(), f"{logo_dir}: expected a directory")
    # Obsolete generated assets are refused, never silently published. Canonical
    # category paths and compatibility aliases are both checked.
    published_logos = logo_resources.publication_files(logo_files)
    for path in logo_dir.rglob("*"):
        require(not path.is_symlink(), f"{path}: symlink not allowed")
        if path.is_file():
            require(path.relative_to(output).as_posix() in published_logos,
                    f"{path}: stale logo output; use a clean output directory")
    if logo_index is None:
        require(not (output / "logos.json").exists(), "stale logos.json")
    serialized.update({Path(path): content for path, content in published_logos.items()})
    for path in serialized:
        target = output / path
        require(not target.is_symlink(), f"{target}: symlink not allowed")
        require(not target.exists() or target.is_file(), f"{target}: expected a file")
    batches = [(output, serialized)]
    stale_results = []
    if write_results:
        results_dir = root / benchmark_results.DIRECTORY
        toml = benchmark_results.toml_documents(results)
        existing = benchmark_results.existing_toml(results_dir)
        for path, content in existing.items():
            require(content.startswith(benchmark_results.GENERATED),
                    f"{results_dir / path}: missing generated file header")
        stale_results = [results_dir / path for path in existing.keys() - toml.keys()]
        batches.append((results_dir, {path: content for path, content in toml.items()
                                      if existing.get(path) != content}))

    # Stage each batch on its destination filesystem before installing any files.
    with ExitStack() as stack:
        replacements = []
        for destination, files in batches:
            if not files:
                continue
            destination.parent.mkdir(parents=True, exist_ok=True)
            stage = Path(stack.enter_context(
                tempfile.TemporaryDirectory(prefix=".model-atlas-build-", dir=destination.parent)))
            for path, content in files.items():
                temporary = stage / path
                temporary.parent.mkdir(parents=True, exist_ok=True)
                if isinstance(content, bytes):
                    temporary.write_bytes(content)
                else:
                    temporary.write_text(content, encoding="utf-8", newline="\n")
                replacements.append((temporary, destination / path))
        # Remove obsolete names before installing replacements, including case-only renames.
        for path in sorted(stale_results):
            path.unlink(missing_ok=True)
        for temporary, target in replacements:
            target.parent.mkdir(parents=True, exist_ok=True)
            temporary.replace(target)
    if logo_index is not None:
        logo_dir.mkdir(exist_ok=True)
    return len(models), len(definitions), len(locales), warnings


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT, help="source repository (default: script's repository)")
    parser.add_argument("--output", type=Path, help="output directory (default: <root>/dist)")
    parser.add_argument("--json-only", action="store_true", help="leave benchmark-results/ unchanged")
    args = parser.parse_args(argv)
    try:
        root = args.root.resolve()
        output = args.output.absolute() if args.output is not None else root / "dist"
        models, definitions, locales, warnings = build(root, output, write_results=not args.json_only)
        for warning in warnings:
            print(f"警告：{warning}", file=sys.stderr)
        print(f"构建完成：{models} 个模型，{definitions} 个 Benchmark 定义，{locales} 个语言文件 → {output}")
        return 0
    except (OSError, ValueError, TypeError) as error:
        print(f"构建失败：{error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
