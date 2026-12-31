"""Offline inventory and resumable work queue. Only an agent can verify evidence."""
import argparse
from collections import Counter, defaultdict
from datetime import date, timedelta
import hashlib
import json
from pathlib import Path
import tomllib

if __package__:
    from . import benchmark_results as results, build
else:
    import benchmark_results as results
    import build

ROOT = Path(__file__).resolve().parents[1]
REVIEWED = "scripts/benchmark-reviewed.json"


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


GROUP_FIELDS = ("version", "metric", "unit", "dataset", "harness", "variant", "effort", "source_type",
                "evaluator", "source", "date")


def group_rows(items):
    counts = Counter(tuple(r.get(k) for k in GROUP_FIELDS) for _, r in items)
    return [[*key, count] for key, count in counts.items()]


def inventory(root, upstream=None):
    models, definitions, locales = build.load_sources(root)
    warnings = build.check_references(models, definitions, locales)
    catalog = root / "logos/logos.toml"
    logos = tomllib.loads(catalog.read_text()) if catalog.exists() else {}
    mapped = set(logos.get("benchmarks", {})) | set(logos.get("benchmark_hosts", {}))
    index = results.definition_index(definitions.items())
    rows, linked, external = defaultdict(list), defaultdict(list), defaultdict(list)
    raw = set()
    names = {name for name, _, _ in index}
    for model, data in models.items():
        for row in data.get("benchmarks", []):
            raw.add(row["name"])
            match = results.matching_definitions(row, index)
            if len(match) == 1:
                linked[match[0]].append((model, row))
            else:
                rows[row["name"]].append((model, row))
    if upstream:
        if not (upstream / "models").is_dir():
            raise ValueError("expected upstream checkout with models/")
        for path in sorted((upstream / "models").glob("*/*.toml")):
            try:
                records = tomllib.loads(path.read_text()).get("benchmarks", [])
            except (ValueError, OSError) as exc:
                warnings.append(f"{path}: {exc}")
                continue
            for row in records if isinstance(records, list) else []:
                if not isinstance(row, dict) or not build.text(row.get("name")):
                    continue
                if any(not build.text(row[k]) for k in ("version", "metric", "unit") if k in row):
                    continue
                if len(results.matching_definitions(row, index)) != 1:
                    external[row["name"]].append((str(path.relative_to(upstream)), {
                        k: v for k, v in row.items() if isinstance(v, str)}))
    coverage = Counter()
    tasks = {}
    for identifier, definition in definitions.items():
        translations = {lang: {k: table.get(identifier) for k, table in data.get("benchmark", {}).items()
                               if isinstance(table, dict)} for lang, data in locales.items()}
        flags = {key: bool(definition.get(key)) for key in (
            "description", "detail", "scoring", "category", "organization", "version", "methodology",
            "capabilities", "format", "languages", "modalities", "license", "verified_on",
            "released_on", "version_released_on", "aliases", "full_name", "sources",
            "metric_aliases", "datasets", "compatible_versions", "metric", "unit")}
        flags.update(source=bool(definition.get("url") or definition.get("methodology") or definition.get("sources")),
                     logo=identifier in mapped, bounds={"min_score", "max_score"} <= definition.keys())
        missing = [k for k in ("description", "source", "scoring", "category", "capabilities", "format",
                                "verified_on") if not flags[k]]
        if "zh-CN" not in translations:
            missing.append("zh-CN")
        for lang, values in translations.items():
            for field in ("description", "detail", "scoring"):
                key = lang + "." + field
                flags[key] = bool(values.get(field))
                if field in definition and not flags[key]:
                    missing.append(key)
        coverage.update(flags)
        tasks["id:" + identifier] = dict(definition=definition, missing=missing, count=len(linked[identifier]),
                                         groups=group_rows(linked[identifier]),
                                         fingerprint=digest([definition, translations, linked[identifier], flags["logo"]]))
    upstream_names = len(external)
    for name in sorted(rows.keys() | external.keys()):
        items = rows[name] + external[name]
        reasons = set()
        for _, row in items:
            if not row.get("metric"):
                reasons.add("缺指标")
            elif row.get("metric") in ("score", "%", "percent", "score (%)"):
                reasons.add("需查计分口径")
            if len(results.matching_definitions(row, index)) > 1:
                reasons.add("选择器歧义")
            elif name in names:
                reasons.add("核对版本、指标、单位或子集")
            else:
                reasons.add("内部评测需发布方证据" if "(internal)" in name else "待核验身份与方法")
        tasks["name:" + name] = dict(models=len({Path(m).with_suffix("").as_posix().removeprefix("models/")
                                                 for m, _ in items}), count=len(rows[name]),
                                     upstream=sorted({p for p, _ in external[name]}), reasons=sorted(reasons),
                                     groups=group_rows(items), fingerprint=digest(items))
    conflicts = [[*key, ids] for key, ids in results.selector_conflicts(index)]
    summary = dict(raw_names=len(raw), definitions=len(definitions), unmatched_names=sum(bool(v) for v in rows.values()),
                   linked=sum(map(len, linked.values())), unmatched=sum(map(len, rows.values())),
                   upstream_names=upstream_names, coverage=coverage)
    return dict(summary=summary, conflicts=conflicts, warnings=warnings, group_fields=[*GROUP_FIELDS, "count"], tasks=tasks)


def select(tasks, state, mode, target=None):
    def eligible(key, task):
        if mode == "benchmark":
            d = task.get("definition", {})
            return target in (key[3:] if key.startswith("id:") else key[5:], d.get("name"), *d.get("aliases", []))
        if mode == "refresh":
            return key.startswith("id:")
        if mode == "uncategorized":
            return key.startswith("name:")
        if mode != "incremental":
            return True
        old = state.get(key, {})
        return (task["fingerprint"] != old.get("fingerprint") or
                old.get("retry", "9999-12-31") <= date.today().isoformat())
    return sorted((key for key, item in tasks.items() if eligible(key, item)),
                  key=lambda k: (0 if tasks[k].get("missing") else 1 if k.startswith("name:") else 2,
                                 -tasks[k].get("models", 0), k))


def save_reviewed(root, tasks, state):
    # Share accepted fingerprints only. Never persist retry messages or raw upstream records in Git.
    accepted = {k: t["fingerprint"] for k, t in tasks.items()
                if k.startswith("id:") and not t["missing"] and "retry" not in state.get(k, {})
                and state.get(k, {}).get("fingerprint") == t["fingerprint"]}
    path = root / REVIEWED
    content = json.dumps(accepted, indent=2, sort_keys=True) + "\n"
    if not path.exists() or path.read_text() != content:
        path.write_text(content)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("full", "audit", "refresh", "incremental", "uncategorized", "benchmark"))
    parser.add_argument("target", nargs="?")
    parser.add_argument("--upstream", type=Path)
    parser.add_argument("--limit", type=int)
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--done", action="append", default=[])
    parser.add_argument("--save-reviewed", action="store_true")
    parser.add_argument("--retry", nargs=2, action="append", default=[], metavar=("KEY", "REASON"))
    args = parser.parse_args()
    if bool(args.target) != (args.mode == "benchmark"):
        parser.error("only benchmark requires an ID or name")
    path = ROOT / "temp/benchmark-maintenance/progress.json"
    report = inventory(ROOT, args.upstream)
    tasks = report["tasks"]
    state = {}
    reviewed = ROOT / REVIEWED
    if args.mode != "audit":
        if reviewed.exists():
            state = {k: dict(fingerprint=v) for k, v in json.loads(reviewed.read_text()).items()}
        if path.exists():
            for key, entry in json.loads(path.read_text()).items():
                if key in tasks and (entry["fingerprint"] == tasks[key]["fingerprint"] or key not in state):
                    state[key] = entry
    if (args.done or args.retry or args.save_reviewed) and (args.mode == "audit" or args.dry_run):
        parser.error("audit and dry-run are read-only")
    if args.done or args.retry:
        for key, reason in [(k, None) for k in args.done] + args.retry:
            if key not in tasks or (not reason and (key.startswith("name:") or tasks[key]["missing"])):
                parser.error(f"unknown or incomplete item: {key}")
            state[key] = dict(fingerprint=tasks[key]["fingerprint"])
            if reason:
                state[key].update(reason=reason, retry=str(date.today() + timedelta(days=7)))
        path.parent.mkdir(parents=True, exist_ok=True)
        path.with_suffix(".tmp").write_text(json.dumps(state, ensure_ascii=False, indent=2, sort_keys=True))
        path.with_suffix(".tmp").replace(path)
    if args.save_reviewed:
        save_reviewed(ROOT, tasks, state)
    keys = select(tasks, state, args.mode, args.target)[:args.limit]
    report["tasks"] = {key: tasks[key] for key in keys}
    for key in keys:
        if "reason" in state.get(key, {}):
            tasks[key]["last_failure"] = state[key]["reason"]
            tasks[key]["retry"] = state[key]["retry"]
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(json.dumps(report["summary"], ensure_ascii=False))
        for message in report["warnings"] + report["conflicts"]:
            print(message)
        for key in keys:
            item = tasks[key]
            print(json.dumps([key, item["count"], item.get("missing", item.get("reasons", [])),
                              item.get("last_failure"), item.get("upstream", [])], ensure_ascii=False))


if __name__ == "__main__":
    main()
