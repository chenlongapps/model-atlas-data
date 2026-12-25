# 主要榜单：按入口核实

仅在[目标定义](coverage.md)涉及对应榜单时加载。下列版本和字段是核对线索，每轮先读当前方法及条款。详细任务数、回退和成本字段查[来源口径](../../../../docs/benchmark-sources.md)，旧争议查[核验记录](../../../../docs/review-notes.md)。榜单、代码、题目、成绩与费用的许可分别确认。

## Artificial Analysis Intelligence Index

- [条款](https://artificialanalysis.ai/terms-of-use)限制自动查询和复制，需核实当前授权、渠道和分发范围。仅使用许可覆盖的导出、API 或快照。指定快照只读该文件；要求本地最新时仅在仓库 `temp/` 中核对来源和时间，无法确定时报告，不用旧文件替代在线最新数据。
- [模型配置](https://artificialanalysis.ai/models) → [Index](https://artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index) → [方法](https://artificialanalysis.ai/methodology/intelligence-benchmarking)。按实际配置 slug、机构、版本、档位、工具和回退核验；快照日期、格式号不能定版。5.1.1 为综合点数，需核实九项组成、Terminal-Bench 的 mini-swe-agent 3.1.0 压缩和 FrontierPhysics 判分变化；旧 5.0.1 独立保留。总分成本 `USD/weighted task`，分项 `USD/task`，不能互借或重算。旧零成本和当前重定价须复核。
- Index 定义只覆盖总分，不自动纳入其组成评测或旧版。
- 对比 `models` 中的 `name`、实际 `slug`、`intelligenceIndex` 和 `cost`。检查重复配置、数值范围和缺失项，拒绝布尔值、非有限值及负数。零分有效；缺值或条目消失时保留已有数据。`[snapshot]` 仅用于溯源，下载时间和 `releaseDate` 不作成绩日期。缺少版本或配置证据时只报告候选。
- `cost` 只取 `intelligenceIndexCostPerTask.cost.total`。不导入未经核实的零成本，不用总费用或 token 单价推算。更新当前观测成本时保留旧值、快照日期和依据，不当作评测日账单。
- 有合规的新快照和对应 Index 页面时，按[导入脚本说明](../../../../docs/benchmark-sources.md#aa-index-同步脚本)预览。逐项列出模型路径、配置、原值、新值及依据；脚本不支持按模型筛选，不直接批量应用。按主流程仅写入范围内已核实的变化。

## Vals Index

- 从[更新公告](https://www.vals.ai/)和 [Index](https://www.vals.ai/benchmarks/vals_index) 核实版本、现行域名和官方引用资源，旧域、带哈希资源须重新确认归属。页面保留权利，未见仓库已确认的开放数据许可；公开 JSON 不能推定可采集或分发。
- Index 2.2 是 GDP 加权 performance score（%）；2.1 已列归档。对照同版 overall、模型页、原始精度和配置；行业指数、Finance Agent、Legal Research、Tax Agent 等分别查独立方法，不代算总分或借用分项 Harness。核实内部 ID、API 后缀和部署日期，注意 MiMo、Beam、Nemotron、Terra 等争议。
- overall 同配置 `cost_per_test` 为 `USD/test`。核对实际 effort、token 上限及 Default Fallback；无回退事后重评分不可冒充独立重跑或继承费用。

## Terminal-Bench 官方

- [4.1 榜单](https://www.tbench.ai/leaderboard/terminal-bench/4.1) 对照[重评说明](https://www.tbench.ai/news/terminal-bench-4-1)、[4.0](https://www.tbench.ai/leaderboard/terminal-bench/4.0)及 [Science](https://www.tbench.ai/news/terminal-bench-science-0-1)。复查 [robots](https://www.tbench.ai/robots.txt)（调研时禁止 `/api/`、`/docs/`），只用允许的公开渠道。榜单和整次成本再分发权待确认。
- 查所有档位和 Agent，核对模型、版本、提交、任务集和验证器。全量 66 项版 `4.1.0` 兼容 `4.1`，task resolution rate（%）；63 项 CPU-only、Science、旧验证器、AA/Vals 与厂商 cheating-adjusted accuracy 分开。重评可复用旧产物，不能视作零成本重跑。看同一行精确 `metrics.accuracy` 和 `total_cost_usd`（`USD/evaluation`），不拿整数展示覆盖。
- 实测判重例：官方 `Anthropic` + `Fable 5.2` / `Opus 5.5` 可用各自行内厂商链接核对 Claude 全名。两者 Claude Code、max、330 trials，均显示 65.8%，原值均为 65.76%，费用与置信区间却不同。Opus 的 `source` 是重评公告，`cost_source` 才是榜单。以模型和运行条件回查两个字段与注释，不能只按榜单 URL 查重。不要把榜单元数据日期或入榜时间自动填作评测日。
