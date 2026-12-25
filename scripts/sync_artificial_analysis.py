"""Import a fresh AA snapshot using previously verified model configuration URLs."""

import argparse
import math
import re
import tomllib
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from html.parser import HTMLParser
from pathlib import Path

import tomlkit


ROOT = Path(__file__).resolve().parents[1]
NAME = "Artificial Analysis Intelligence Index"
UNIT = "USD/weighted task"
MODELS = "https://artificialanalysis.ai/models"
INDEX = "https://artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index"

# Verified AA labels that differ from the catalog. Require the exact configuration URL.
LABELS = {
    "amazon-ergo": ("amazon/ergo-1.0", "Amazon Ergo"),
    "command-a-plus": ("cohere/command-a-plus-05-2026", "Command A+"),
    "muse-glimmer": ("meta/muse-glimmer-30b", "Muse Glimmer"),
    "nemotron-3-5-super-vl": ("nvidia/nemotron-3.5-super-vl-120b-a12b", "Nemotron 3.5 Super VL"),
    "reflection-beam": ("reflection/beam-1.0-501b-a23b", "Beam 1.0"),
    "tencent-hy4": ("tencent/hy4", "Tencent Hy4"),
    "tencent-hy4-flash": ("tencent/hy4-flash", "Tencent Hy4 Flash"),
}


class Headings(HTMLParser):
    def __init__(self):
        super().__init__()
        self.headings = []
        self.inside = False

    def handle_starttag(self, tag, attrs):
        if tag == "h1":
            self.headings.append("")
            self.inside = True

    def handle_endtag(self, tag):
        if tag == "h1":
            self.inside = False

    def handle_data(self, data):
        if self.inside:
            self.headings[-1] += data


def check_version(html, definition):
    parser = Headings()
    parser.feed(html)
    headings = [" ".join(s.split()) for s in parser.headings]
    version = definition["version"]
    if (definition["name"] != NAME or definition["metric"] != "index score"
            or definition["url"] != INDEX or headings != [f"{NAME} v{version}"]):
        raise ValueError(f"AA 版本或页面结构变化，预期 v{version}，请核对官方标题和定义")
    return version


def validate_snapshot(data, now):
    meta = data["snapshot"]
    if (type(meta["format_version"]) is not int or meta["format_version"] != 1
            or meta["cost_unit"] != UNIT or meta["page_url"] != MODELS):
        raise ValueError("快照格式、来源或成本单位发生变化")
    timestamp = datetime.fromisoformat(meta["downloaded_at"])
    if not timestamp.tzinfo or not timedelta(0) <= now - timestamp < timedelta(hours=1):
        raise ValueError("自动导入仅接受本次下载的新快照")
    rows = {}
    for entry in data["models"]:
        score, cost = entry.get("intelligenceIndex"), entry.get("cost")
        for key, value in (("intelligenceIndex", score), ("cost", cost)):
            if value is not None and (type(value) not in (int, float)
                                      or not math.isfinite(value) or value < 0):
                raise ValueError(f"{key} 数值无效")
        if score is None:
            continue
        slug = entry.get("slug")
        if (score > 100 or not isinstance(entry["name"], str) or not entry["name"].strip()
                or not isinstance(slug, str) or not re.fullmatch(r"[\w.-]+", slug, re.ASCII)
                or slug in rows):
            raise ValueError("分数、模型名称或 slug 无效，或存在重复配置")
        rows[slug] = entry
    if not rows or not any(row.get("cost") for row in rows.values()):
        raise ValueError("未找到有效总分或正值加权成本，请检查上游字段结构")
    return rows, timestamp.date().isoformat()


def config_url(result):
    url = result.get("cost_source", result.get("source", "")).rstrip("/")
    return url if re.fullmatch(re.escape(MODELS) + r"/[\w.-]+", url, re.ASCII) else None


def matches(name, conditions, actual):
    suffix = ", ".join(c for c in conditions if c)
    # Normalize punctuation in model names only. Configuration labels are case-sensitive.
    if suffix:
        ending = f" ({suffix})"
        if not actual.endswith(ending):
            return False
        actual = actual[:-len(ending)]
    return re.sub(r"[\s.-]", "", name.lower()) == re.sub(r"[\s.-]", "", actual.lower())


def plan(root, rows, version, day):
    configs = defaultdict(set)
    historical = defaultdict(set)
    models = {}
    for path in sorted((root / "models").glob("*/*.toml")):
        model = tomllib.loads(path.read_text(encoding="utf-8"))
        for result in model.get("benchmarks", []):
            if result["name"] != NAME or result.get("metric") != "index score":
                continue
            url = config_url(result)
            if url and result.get("version") in ("5.0.1", version):
                group = configs if result["version"] == version else historical
                group[url].add((path, result.get("effort"), result.get("variant")))
                models[path] = model

    # A slug can move from Preview to GA. Only fall back to older URLs if no
    # verified mapping for this version exists.
    for url, group in historical.items():
        configs.setdefault(url, group)

    changes, notes = {}, []
    matched = 0
    for slug, row in sorted(rows.items()):
        url = f"{MODELS}/{slug}"
        if len(configs[url]) != 1:
            notes.append(f"跳过 {slug}：配置链接缺失或不唯一")
            continue
        path, effort, variant = next(iter(configs[url]))
        model = models[path]
        label = model["name"]
        if slug in LABELS:
            model_id, label = LABELS[slug]
            if path != root / "models" / f"{model_id}.toml":
                notes.append(f"跳过 {slug}：配置所指模型变化")
                continue
        # These single-configuration pages publish their effort separately.
        hidden = (slug, effort, variant) in {
            ("qwen4-max", "xhigh", None), ("nemotron-3-5-super-vl", "High", None)}
        if not matches(label, () if hidden else (effort, variant), row["name"]):
            notes.append(f"跳过 {slug}：模型名称或档位不一致")
            continue
        identity = dict(name=NAME, metric="index score", version=version)
        if effort:
            identity["effort"] = effort
        if variant:
            identity["variant"] = variant
        existing = [(i, b) for i, b in enumerate(model.get("benchmarks", []))
                    if b["name"] == NAME and b.get("version") == version
                    and (config_url(b) == url or
                         (b.get("effort"), b.get("variant")) == (effort, variant))]
        score, cost = row["intelligenceIndex"], row.get("cost")
        text = changes.get(path, path.read_text(encoding="utf-8"))
        if existing:
            i, old = existing[0]
            expected = {**identity, "source": old.get("source")}
            if "cost_source" in old:
                expected["cost_source"] = old["cost_source"]
            # Only refine an explicitly marked whole-point headline with a unique URL.
            marker = f"# AA's v{version} leaderboard summary reports this score to whole points."
            headline = (old == {**identity, "source": INDEX, "score": old["score"]}
                        and type(old["score"]) is int and abs(old["score"] - score) < 0.5
                        and f"{marker}\nscore = {old['score']}\n" in text
                        and sum((path, effort, variant) in group for group in configs.values()) == 1)
            expected["score"] = score
            if "cost" in old:
                expected.update(cost=old["cost"], cost_unit=UNIT)
            if len(existing) != 1 or not (headline or (config_url(old) == url and old == expected)):
                notes.append(f"冲突 {slug}：来源、条件或成绩不一致，"
                             f"已有 {old['score']}，上游 {score}，保留原记录")
                continue
            matched += 1
            if not headline and (not cost or old.get("cost") == cost):
                continue
            if headline:
                text = text.replace(f"{marker}\nscore = {old['score']}\n",
                                    f"score = {old['score']}\n", 1)
            doc = tomlkit.parse(text)
            target = doc["benchmarks"][i]
            if headline:
                target["score"] = score
                target["source"] = url
            if cost:
                if "cost" in old:
                    prior = target["cost"].trivia.comment
                    if prior and not prior.startswith("# AA snapshot "):
                        notes.append(f"跳过 {slug}：保留已有成本注释，请人工核对")
                        continue
                    target["cost"] = tomlkit.item(cost).comment(
                        f"AA snapshot {day}: previously {old['cost']} USD/weighted task")
                else:
                    target["cost"] = cost
                    target["cost_unit"] = UNIT
            changes[path] = tomlkit.dumps(doc)
        else:
            matched += 1
            old = {}
            result = {**identity, "score": score, "source": url}
            if cost:
                result.update(cost=cost, cost_unit=UNIT)
            changes[path] = text.rstrip("\n") + "\n\n" + tomlkit.dumps({"benchmarks": [result]})
        notes.append(f"{path.relative_to(root)} {url} v{version}: "
                     f"score {old.get('score')} → {score}, cost {old.get('cost')} → {cost or None}")
    if not matched:
        print("\n".join(notes))
        raise ValueError("没有可核实的配置，请检查 AA 配置链接、名称和档位")
    return changes, notes


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("page", type=Path)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    definition = ROOT / "benchmarks/artificial-analysis-intelligence-index-v5.1.1.toml"
    version = check_version(args.page.read_text(), tomllib.loads(definition.read_text()))
    rows, day = validate_snapshot(tomllib.loads(args.snapshot.read_text()), datetime.now(timezone.utc))
    changes, notes = plan(ROOT, rows, version, day)
    print(f"AA v{version}：{len(rows)} 条有效总分，{len(changes)} 个模型文件有变化")
    print("\n".join(notes), flush=True)
    if args.apply:
        for path, text in changes.items():
            path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
