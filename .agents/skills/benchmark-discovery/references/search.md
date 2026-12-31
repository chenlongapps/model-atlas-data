# 发现与续查

## 建立候选池

从仓库根目录用 `python3 -B` 在内存清点。对照 `benchmark-results/uncategorized/*.toml` 的 `unranked` 和模型原文、注释。汇总文件名不是正式名称，归档只用于查重。汇总过期时也可用以下片段从源数据恢复视图。

```python
from collections import Counter
from pathlib import Path
import tomllib
from scripts.build import load_sources
from scripts.benchmark_results import collect_results, definition_index, matching_definitions

models, definitions, locales = load_sources(Path("."))
archive = [tomllib.loads(p.read_text(encoding="utf-8"))
           for p in Path("archive/benchmarks").glob("*.toml")]
view, warnings = collect_results(models, definitions)
pending = view["uncategorized"]
print(len(models), len(definitions), len(archive), len(pending), warnings)
print(Counter(d["category"] for d in definitions.values()))
for name, group in pending.items():
    rows = group["unranked"]
    print(name, len(rows), Counter((r["result"].get("version"), r["result"].get("metric"))
                                   for r in rows))
```

- 从定义及成绩 URL 追溯平台目录、其他专项榜、历史快照、方法和发布说明。结合[来源口径](../../../../docs/benchmark-sources.md)、[版本核验](../../../../docs/benchmark-version-audit.md)和 Git 历史查旧名称。主动查独立第三方机构、评测官网、GitHub、论文引用与排行榜。
- 从厂商官网、公告、技术报告、Hugging Face 和 ModelScope 官方模型卡，追到 arXiv 正文和附录的评测表、列标题、脚注及原论文。横向比较多份主流报告，跟进反复出现的项目，也保留首次出现的新项目。搜索摘要只用于定位。
- 每轮用中文与英文交叉检索，例如「能力名 + 评测集 + 测试集划分」「机构 + 技术报告 + 评测结果」「modality + benchmark + leaderboard」「model + evaluation appendix + metric」。再按地区用原语名、缩写和新发现的任务词扩展，不能只搜固定名单。
- 按模型类型与能力交叉查漏，包括通用语言、推理、编程、Agent、多模态、图像生成与编辑、视频生成与理解、语音识别/理解/合成、Embedding、Reranker、OCR、文档理解、专业领域及新体系。区分综合与独立子项。持续榜、静态学术评测、停更历史项目、新发布项目、厂商专项和区域语言评测均可收录。无总量、热度、年份、最少模型数或持续更新要求。

## 分批与恢复

1. 首轮按渠道、来源、模型 ID 范围及评测版本建立有序队列。全量涵盖所有已知入口、模型及新发现分支。增量优先比较上次基线至当前的模型、未分类项、来源更新与新发布，轮查旧来源和失败项。无基线先盘点并分批，不把本地无差异视为外部无更新。
2. 可写全量每批在 Git 忽略的 `temp/benchmark-discovery/progress.md` 更新进度，增量可沿用。按模式和筛选范围分区，保存基线 HEAD、检查时间、检索词、稳定来源 URL、模型/版本范围、页码或最后稳定键、已完成范围、待核验及原因、受限项、剩余队列和下一步。只记定位信息，不存成绩副本、凭证或受限内容。只读时在回复中给出续查位置。
3. 恢复时校验范围、HEAD 差异、来源版本和排序。优先重查变化或游标失效的分片，保留其余已完成范围。分页、折叠行或附录不全标部分完成。查证和入库分开记录，写入通过校验才标入库完成。进度缺失时采用上次报告或重建基线，不假定已查完。

## 每轮报告

- 模式、范围、基线与来源数。按实际检查的独立原文或数据集去重，同一文档分页、镜像不重复计数，搜索命中和本地文件另列。给出主要 URL、许可与署名要求。
- 分列新评测、已有评测、归档命中、重复候选、拟增和实增正式定义数。按能力分类列出现行覆盖、本轮发现、未覆盖或未查范围。未分类名称数不等于新评测数。
- 分列拟增与实增成绩、修正、涉及去重模型数和路径、历史归类条数。历史归类只计原未分类且现唯一匹配的旧记录，不计入新增。列出同条件重复、冲突、跳过及结构缺口。
- 对每个来源和目标区分「已检查但没有公开成绩」（仅限完整核对的范围）、「尚未检查」、「访问受限」和「证据不足」。列待核验项目、缺少什么、剩余扫描范围和续查位置。报告校验、构建、测试、警告和 Git 差异，未执行说明原因。
