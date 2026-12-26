"""Refresh the generated summary, preserving the per-lab research log below it."""
from collections import Counter
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
MARKER = "## 逐机构与家族核验记录"
LABELS = {"labs": "模型研发机构", "families": "家族独立标识", "providers": "API 服务商",
          "organizations": "评测机构及榜单维护方", "benchmarks": "评测项目（含主办方回退）", "models": "模型实际展示"}


def origin(asset):
    url = urlsplit(asset["source"])
    if url.hostname == "github.com":
        for repo, label in (("anomalyco/models.dev", "Models.dev"), ("lobehub/lobe-icons", "Lobe Icons"),
                            ("simple-icons/simple-icons", "Simple Icons"), ("openclaw/openclaw", "其他第三方")):
            if url.path.startswith(f"/{repo}/"):
                return label
    if url.hostname == "upload.wikimedia.org":
        return "其他第三方"
    return "品牌站点、官方仓库或发布渠道"


def report(index, log):
    websites = {}
    for section in re.split(r"^## ", log, flags=re.M):
        lab = re.match(r"`([^`]+)`", section)
        site = re.search(r"^- 官网：(https?://[^；，。\s]+)", section, re.M)
        if lab and site:
            websites[lab[1]] = site[1]
    assets = index["logos"]
    defaults = list(assets.values())
    variants = [v for a in defaults for v in a.get("variant_info", {}).values()]
    files = defaults + variants
    svg = [a for a in defaults if a["format"] == "svg"]
    conversions = Counter(a["conversion"] for a in svg)
    backgrounds = Counter(k for a in defaults for k in a.get("variants", {}))
    categories = Counter(a["category"] for a in defaults)
    official = sum(a["conversion"] == "original" and origin(a) == "品牌站点、官方仓库或发布渠道" for a in svg)
    lines = ["# Logo 覆盖率与核验清单", "",
             "由 `python3 scripts/build.py && python3 scripts/logo_coverage.py` 更新。历史核查保留在下方，当前映射以 `logos/logos.toml` 为准。", "",
             "| 类别 | 总数 | 已覆盖 | 缺失 | 覆盖率 |", "|---|---:|---:|---:|---:|"]

    def row(label, count, total):
        rate = f"{count / total:.2%}" if total else "—"
        lines.append(f"| {label} | {total} | {count} | {total-count} | {rate} |")

    for kind, label in LABELS.items():
        count = sum(bool(v) for v in index[kind].values())
        row(label, count, count + len(index["missing"][kind]))
    definitions = index["catalog"]["benchmarks"]
    for archived, label in [(False, "现行评测"), (True, "归档评测")]:
        ids = [k for k, v in definitions.items() if v["archived"] == archived]
        row(label, sum(k in index["benchmarks"] for k in ids), len(ids))
    row("评测独立标识", len(index["benchmarks"]) - len(index["benchmark_hosts"]), len(definitions))
    lines += ["", "家族分母为真实 lab/family 组合，不含无 family 的模型。机构回退仅计入模型展示。评测按定义 ID 计数，含历史版本。"
              "评测机构为人工核验的独立目录，包含联办方和有成绩来源的榜单维护方，不把全部来源域名当作主办机构。", "",
              f"- {len(defaults)} 个资源 ID，默认 SVG {len(svg)}（{len(svg)/len(defaults):.2%}），PNG {len(defaults)-len(svg)}。"
              f"含变体共 {len(files)} 个文件，合计 {sum(a['size'] for a in files):,} 字节。",
              f"- 主分类：模型 {categories['model']}，机构与供应商 {categories['organization']}，Benchmark {categories['benchmark']}；"
              f"合计 {len(defaults)}，每个资源仅计一个主分类。",
              f"- 默认 SVG 中官方原图 {official}，其他原图 {conversions['original']-official}，提取 {conversions['extracted']}，"
              f"自动描摹 {conversions['traced']}，AI 辅助 {conversions['ai-assisted']}，人工重建 {conversions['manual']}。",
              f"- 额外变体 dark {backgrounds['dark']}，light {backgrounds['light']}，monochrome {backgrounds['monochrome']}。"
              "默认文件不重复计入变体。原图允许无损清理，不表示拥有商标授权。"]
    for label, counts in [("来源", Counter(map(origin, defaults))), ("权利状态", Counter(a["rights"] for a in defaults))]:
        lines.append("- " + label + "按资源 ID 统计，" + "，".join(f"{k} {n}" for k, n in counts.most_common()) + "。")
    lines += ["", "## 来源快照和限制", "",
              "2026-12-26 核对 [Models.dev API](https://models.dev/api.json) 330 个 ID，覆盖 327 个。"
              "[上游源码](https://github.com/anomalyco/models.dev/tree/e6f49335744537cf5a8025098676ee4f1713c825/providers) 另有 9 个 ID。"
              "[Android](https://github.com/chenlongapps/model-atlas-android/blob/f52b48b5aeba41f6cfe6d85ed7c94cf274fa3d7f/app/src/main/java/io/github/chenlongapps/modelatlas/ui/modeldetail/ProviderLogo.kt) "
              "212 个映射中有 5 个仅见于[历史快照](https://github.com/anomalyco/models.dev/tree/c6cf55c3ed6ca56cccaaa639c4b19b996a705ded/providers)"
              "（ai21、clarifai、lilac、llmtech、tempr）。表中按并集计数，目录不表示当前可购买性。", "",
              "受限资源按品牌逐项列出，收录不代表已获得授权。客户端应按自身授权决定是否展示。"]
    for key, asset in assets.items():
        if asset["rights"] == "restricted":
            lines.append(f"- [{key}]({asset['license_url']}) {asset['notes']}")
    lines += ["", "## 缺失与复核方向", "",
              "机构和家族按下方同名机构章节查阅官网、已查来源与逐项原因。"
              "机构缺图应复查品牌包和授权，家族应优先核查模型卡、发布页的独立标志。"
              "模型展示缺失继承对应机构及家族的缺口，完整版本 ID 见 logos.json 的 missing.models 或 Explorer 的“只看缺失”。", ""]
    for kind in ("labs", "families", "models"):
        lines += [f"### {LABELS[kind]}", ""]
        for key in index["missing"][kind]:
            lab = key.split("/", 1)[0]
            site = websites.get(lab)
            link = f"[官网]({site}) · [核查依据](#audit-{lab})" if site else "需核实官网及品牌身份"
            lines.append(f"- `{key}` · {link}")
        lines.append("")
    for kind in ("providers", "organizations", "benchmarks"):
        lines += [f"### {LABELS[kind]}", ""]
        for key in index["missing"][kind]:
            a = index["catalog"][kind][key]
            reason = a.get("reason", "未确认独立标识或可用主办方。")
            action = "核实授权范围或申请许可。" if "许可" in reason else "复查官方品牌包、页头及高清站点图标。"
            lines.append(f"- `{key}` [{a['name']}]({a['website']}) · {reason}{action}")
        lines.append("")
    lines += ["### 仅有主办方标识的评测", ""]
    for key, host in index["benchmark_hosts"].items():
        a = definitions[key]
        lines.append(f"- `{key}` [{a['name']}]({a['website']}) · 暂无已核实独立图标，使用 `{host}`，后续复查项目发布页。")
    return "\n".join(lines) + "\n\n"


if __name__ == "__main__":
    path = ROOT / "docs/logo-coverage.md"
    _, marker, log = path.read_text(encoding="utf-8").partition(MARKER)
    if not marker:
        raise SystemExit("Missing research log marker")
    data = json.loads((ROOT / "dist/logos.json").read_text(encoding="utf-8"))
    path.write_text(report(data, log) + marker + log, encoding="utf-8")
