"""Refresh the generated summary, preserving the per-lab research log below it."""
from collections import Counter
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
MARKER = "## 逐机构与家族核验记录"
LABELS = {"labs": "模型研发机构", "providers": "API 服务商",
          "organizations": "评测机构及榜单维护方", "benchmarks": "评测项目（含主办方回退）", "models": "模型实际展示"}
MISSING_LABELS = {"labs": "模型研发机构缺失", "families": "真正缺失的模型家族", "models": "模型实际展示缺失"}
FAMILY_STATUS_LABELS = {
    "dedicated": "独立家族 Logo",
    "brand_reuse": "品牌 Logo 复用",
    "lab_fallback": "机构 Logo 回退",
    "missing": "真正缺失",
}
LAYER_LABELS = {
    "models": "[models] 模型覆盖",
    "families": "[families] 家族映射",
    "labs": "[labs] 机构映射",
}
CATEGORY_LABELS = {"model": "model（models/）", "organization": "organization（organizations/）",
                   "benchmark": "benchmark（benchmarks/）"}
BT = chr(96)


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


def cell(text):
    return str(text).replace("|", "\\|").replace("\n", " ")


def code(value):
    return BT + str(value) + BT


def family_section(index):
    stats = index["family_stats"]
    details = index["family_details"]
    total = stats["total"]

    def rate(count):
        return f"{count / total:.2%}" if total else "—"

    lines = ["## 家族 Logo 覆盖率与判定规则", "",
             "| 指标 | 数量 | 占家族总数比例 | 含义 |",
             "|---|---:|---:|---|",
             f"| 家族总数 | {total} | {rate(total)} | 实际存在的 lab/family 组合（不含无 family 的模型） |",
             f"| 独立家族 Logo | {stats['dedicated']} | {rate(stats['dedicated'])} | 使用本家族专属、未与其他家族或服务商共享的模型目录 Logo |",
             f"| 品牌 Logo 复用 | {stats['brand_reuse']} | {rate(stats['brand_reuse'])} | 使用对应模型品牌 Logo（含多家族共享品牌及已核实发布品牌图标复用） |",
             f"| 机构 Logo 回退 | {stats['lab_fallback']} | {rate(stats['lab_fallback'])} | 使用研发机构或训练机构 Logo 回退（含显式引用机构目录资源） |",
             f"| 最终可用 Logo | {stats['available']} | {rate(stats['available'])} | 独立家族 Logo、品牌 Logo 复用、机构 Logo 回退三者之和 |",
             f"| 真正缺失 | {stats['missing']} | {rate(stats['missing'])} | 家族映射、统一模型覆盖与机构回退均无法找到 Logo 的家族 |",
             "",
             f"- 独立家族 Logo 覆盖率：**{stats['dedicated']}/{total}（{rate(stats['dedicated'])}）**；"
             f"最终可用 Logo 率：**{stats['available']}/{total}（{rate(stats['available'])}）**。两者分别计算。",
             f"- 恒等式：独立家族 Logo {stats['dedicated']} + 品牌 Logo 复用 {stats['brand_reuse']} + "
             f"机构 Logo 回退 {stats['lab_fallback']} = 最终可用 {stats['available']}；最终可用 {stats['available']} + "
             f"真正缺失 {stats['missing']} = 家族总数 {total}。每个家族只进入一个状态桶，不重复计数。",
             "",
             "解析优先级与资源复用规则：",
             "",
             f"1. 单个模型的展示 Logo 优先级为 {code('[models]')}（完整模型 ID 覆盖）→ {code('[families]')}（{code('<lab>/<family>')}）→ {code('[labs]')}（机构回退），全缺为 {code('null')}。",
             f"2. 家族级有效 Logo 默认取 {code('[families]')}，无则取 {code('[labs]')}；若家族内所有模型都因 {code('[models]')} 覆盖解析到同一个不同于默认值的 Logo，则家族有效 Logo 取该值、映射层级记为 {code('models')}。",
             f"3. 映射可以跨目录引用资源（例如家族映射或机构回退引用 {code('logos/organizations/deepseek.svg')}），不移动源文件、不复制图片、不新增资源 ID，资源 {code('category')} 只由物理目录决定。",
             f"4. 状态互斥判定：无有效 Logo 为「真正缺失」；经 {code('[labs]')} 回退、或目标 Logo 本身是机构映射/机构目录资源时为「机构 Logo 回退」；其余显式映射中，若目标 Logo 被多个家族共享、同时用于其他模型的 {code('[models]')} 覆盖、或兼作服务商资源，记为「品牌 Logo 复用」，否则为「独立家族 Logo」。",
             f"5. 「映射层级」表示给出家族有效 Logo 的映射表；部分模型另有 {code('[models]')} 覆盖时，末列给出覆盖数量与目标，精确模型映射仍以 {code('logos.json')} 的 {code('models')} 为准。",
             "",
             "### 全部家族映射追溯表", "",
             "| 家族 | 状态 | Logo ID | Logo 名称 | 资源主分类 | 映射层级 | 模型数 | 模型级覆盖说明 |",
             "|---|---|---|---|---|---|---:|---|"]
    assets = index["logos"]
    for key in sorted(details):
        item = details[key]
        lid = item["logo"]
        asset = assets.get(lid) if lid else None
        ovs = item["model_overrides"]
        if ovs:
            targets = Counter(ovs.values())
            target_text = "、".join(f"{code(t)}×{n}" for t, n in sorted(targets.items()))
            note = f"{len(ovs)} 个模型覆盖至 {target_text}"
            if item["mixed"]:
                note += "（部分成员显示与家族有效 Logo 不同）"
        else:
            note = "无"
        layer = LAYER_LABELS.get(item["layer"], item["layer"]) if lid else "—（未解析到）"
        lines.append(
            f"| {code(key)} | {FAMILY_STATUS_LABELS[item['status']]} | {code(lid) if lid else '—'} | "
            f"{cell(asset['name']) if asset else '—'} | {CATEGORY_LABELS[asset['category']] if asset else '—'} | "
            f"{layer} | {item['model_count']} | {note} |")
    lines.append("")
    return lines


def report(index, log):
    websites = {}
    for section in re.split(r"^## ", log, flags=re.M):
        lab = re.match(BT + r"([^" + BT + r"]+)" + BT, section)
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
             f"由 {code('python3 scripts/build.py && python3 scripts/logo_coverage.py')} 更新。历史核查保留在下方，当前映射以 {code('logos/logos.toml')} 为准。", "",
             "| 类别 | 总数 | 已覆盖 | 缺失 | 覆盖率 |",
             "|---|---:|---:|---:|---:|"]

    def row(label, count, total):
        rate = f"{count / total:.2%}" if total else "—"
        lines.append(f"| {label} | {total} | {count} | {total-count} | {rate} |")

    row("模型研发机构", sum(bool(v) for v in index["labs"].values()),
        len(index["labs"]) + len(index["missing"]["labs"]))
    family_total = index["family_stats"]["total"]
    row("模型家族（最终可用 Logo）", index["family_stats"]["available"], family_total)
    for kind in ("providers", "organizations", "benchmarks", "models"):
        count = sum(bool(v) for v in index[kind].values())
        row(LABELS[kind], count, count + len(index["missing"][kind]))
    definitions = index["catalog"]["benchmarks"]
    for archived, label in [(False, "现行评测"), (True, "归档评测")]:
        ids = [k for k, v in definitions.items() if v["archived"] == archived]
        row(label, sum(k in index["benchmarks"] for k in ids), len(ids))
    row("评测独立标识", len(index["benchmarks"]) - len(index["benchmark_hosts"]), len(definitions))
    lines += ["", "家族分母为真实 lab/family 组合，不含无 family 的模型。模型家族的「已覆盖/缺失」按最终可用 Logo/真正缺失统计，正常品牌复用和机构回退不计为缺失。评测按定义 ID 计数，含历史版本。"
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
    lines.append("")
    lines += family_section(index)
    lines += ["## 来源快照和限制", "",
              f"2026-12-26 核对 [Models.dev API](https://models.dev/api.json) 330 个 ID，覆盖 327 个。"
              f"[上游源码](https://github.com/anomalyco/models.dev/tree/e6f49335744537cf5a8025098676ee4f1713c825/providers) 另有 9 个 ID。"
              "[Android](https://github.com/chenlongapps/model-atlas-android/blob/f52b48b5aeba41f6cfe6d85ed7c94cf274fa3d7f/app/src/main/java/io/github/chenlongapps/modelatlas/ui/modeldetail/ProviderLogo.kt) "
              "212 个映射中有 5 个仅见于[历史快照](https://github.com/anomalyco/models.dev/tree/c6cf55c3ed6ca56cccaaa639c4b19b996a705ded/providers)"
              "（ai21、clarifai、lilac、llmtech、tempr）。表中按并集计数，目录不表示当前可购买性。", "",
              "受限资源按品牌逐项列出，收录不代表已获得授权。客户端应按自身授权决定是否展示。"]
    for key, asset in assets.items():
        if asset["rights"] == "restricted":
            lines.append(f"- [{key}]({asset['license_url']}) {asset['notes']}")
    lines += ["", "## 缺失与复核方向", "",
              "机构和真正缺失家族按下方同名机构章节查阅官网、已查来源与逐项原因。"
              "机构缺图应复查品牌包和授权；真正缺失家族指家族映射、统一模型覆盖与机构回退均无可用 Logo 的家族。"
              "品牌复用与机构回退是正常覆盖方式，不是资源收集失败。模型展示缺失另见 logos.json 的 missing.models 或 Explorer 的“只看缺失”（含无 family 模型的缺口）。", ""]
    for kind in ("labs", "families", "models"):
        lines += [f"### {MISSING_LABELS[kind]}", ""]
        for key in index["missing"][kind]:
            lab = key.split("/", 1)[0]
            site = websites.get(lab)
            link = f"[官网]({site}) · [核查依据](#audit-{lab})" if site else "需核实官网及品牌身份"
            lines.append(f"- {code(key)} · {link}")
        if not index["missing"][kind]:
            lines.append("- 无")
        lines.append("")
    for kind in ("providers", "organizations", "benchmarks"):
        lines += [f"### {LABELS[kind]}", ""]
        for key in index["missing"][kind]:
            a = index["catalog"][kind][key]
            reason = a.get("reason", "未确认独立标识或可用主办方。")
            action = "核实授权范围或申请许可。" if "许可" in reason else "复查官方品牌包、页头及高清站点图标。"
            lines.append(f"- {code(key)} [{a['name']}]({a['website']}) · {reason}{action}")
        lines.append("")
    lines += ["### 仅有主办方标识的评测", ""]
    for key, host in index["benchmark_hosts"].items():
        a = definitions[key]
        lines.append(f"- {code(key)} [{a['name']}]({a['website']}) · 暂无已核实独立图标，使用 {code(host)}，后续复查项目发布页。")
    return "\n".join(lines) + "\n\n"


if __name__ == "__main__":
    path = ROOT / "docs/logo-coverage.md"
    _, marker, log = path.read_text(encoding="utf-8").partition(MARKER)
    if not marker:
        raise SystemExit("Missing research log marker")
    data = json.loads((ROOT / "dist/logos.json").read_text(encoding="utf-8"))
    path.write_text(report(data, log) + marker + log, encoding="utf-8")
