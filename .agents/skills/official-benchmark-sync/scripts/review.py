"""Local queue, audit and coverage. Run from the ModelAtlas repository root."""
import argparse
from collections import Counter, defaultdict
from datetime import date
import hashlib
import json
from pathlib import Path
import sys
import tempfile

sys.path.insert(0, str(Path.cwd()))
from scripts.build import http_url, load_sources
from scripts.benchmark_results import collect_results

STATE = Path("temp/official-benchmark-sync/progress.json")
STATES = ("collected", "empty", "failed", "pending", "recheck")


def coverage(models):
    counts = Counter()
    for model in models.values():
        kinds = {r.get("source_type") for r in model.get("benchmarks", [])}
        official = "official" in kinds
        third = bool(kinds & {"independent", "community"})
        counts.update(dict(any=bool(kinds), official=official, third_party=third,
                           both=official and third, none=not kinds, unknown=None in kinds))
    return {k: [v, round(100 * v / len(models), 3)] for k, v in counts.items()}


def fingerprint(model):
    return hashlib.sha256(json.dumps(model, sort_keys=True).encode()).hexdigest()


def queue(models, history, mode, today, days, changed):
    rows = []
    for key, model in models.items():
        old = history.get(key, {})
        state = old.get("status", "unchecked")
        if old and (old["digest"] != fingerprint(model) or changed.intersection(old["sources"])
                    or (today - date.fromisoformat(old["checked"])).days >= days):
            state = "recheck"
        if mode == "incremental" and state in ("collected", "empty"):
            continue
        count = len(model.get("benchmarks", []))
        rows.append((key, state, count, model.get("release_date", ""), old.get("checked", "")))
    rows.sort(key=lambda r: r[3], reverse=True)
    # Retry older failures before new work, defer same-day failures to avoid starvation.
    def priority(row):
        _, state, count, _, checked = row
        if state == "recheck":
            return 0, checked, count
        if state in ("failed", "pending") and checked < today.isoformat():
            return 1, checked, count
        return 2, checked, count

    rows.sort(key=priority)
    return rows


def audit(model):
    groups = defaultdict(list)
    for i, r in enumerate(model.get("benchmarks", [])):
        key = tuple(r.get(k) for k in ("name", "version", "metric", "dataset", "effort", "variant", "harness"))
        groups[key].append(i)
    return [ids for ids in groups.values() if len(ids) > 1]


def save(history, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False, encoding="utf-8") as out:
        json.dump(history, out, sort_keys=True, indent=2, ensure_ascii=False)
    Path(out.name).replace(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["stats", "full", "incremental", "audit", "record"])
    parser.add_argument("--model", action="append")
    parser.add_argument("--lab")
    parser.add_argument("--days", type=int, default=90)
    parser.add_argument("--changed", action="append", default=[], help="updated source URL")
    parser.add_argument("--limit", type=int)
    parser.add_argument("--status", choices=STATES)
    parser.add_argument("--source", action="append")
    parser.add_argument("--note", default="")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    all_models, definitions, _ = load_sources(Path("."))
    models = {k: m for k, m in all_models.items()
              if (not args.lab or k.split("/")[0] == args.lab)
              and (not args.model or k in args.model)}
    if not models or set(args.model or []) - models.keys() or args.days < 0 or (args.limit is not None and args.limit <= 0):
        parser.error("invalid scope, days or limit")
    if args.mode == "stats":
        view, _ = collect_results(models, definitions)
        print(json.dumps(dict(models=len(models), coverage=coverage(models),
                              definitions=len(definitions),
                              uncategorized=sum(len(v["unranked"]) for v in view["uncategorized"].values()),
                              scores=Counter(r.get("source_type", "unknown") for m in models.values()
                                             for r in m.get("benchmarks", [])))))
        return
    today = date.today()
    history = json.loads(STATE.read_text("utf-8")) if STATE.exists() else {}
    if args.mode == "record":
        if not (args.model and args.status and args.source and all(map(http_url, args.source))):
            parser.error("record requires explicit --model, --status and HTTP(S) --source")
        for key, model in models.items():
            found = any(r.get("source_type") == "official" for r in model.get("benchmarks", []))
            if args.status in ("collected", "empty") and found != (args.status == "collected"):
                parser.error(f"{key}: status contradicts classified scores")
            history[key] = dict(status=args.status, checked=today.isoformat(), digest=fingerprint(model),
                                sources=sorted(set(args.source)), note=args.note)
        if not args.dry_run:
            save(history, STATE)
        return
    rows = queue(models, history, args.mode, today, args.days, set(args.changed))
    for key, status, count, released, checked in rows[:args.limit]:
        row = dict(model=key, status=status, scores=count, released=released, previous=history.get(key))
        if args.mode == "audit":
            row["compare_indexes"] = audit(models[key])
            row["sources"] = [(i, r.get("source_type"), r.get("evaluator"), r.get("source"))
                              for i, r in enumerate(models[key].get("benchmarks", []))]
        print(json.dumps(row, ensure_ascii=False))


if __name__ == "__main__":
    main()
