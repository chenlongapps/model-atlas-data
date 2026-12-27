# 主要榜单：按入口核实

仅在[目标定义](coverage.md)涉及对应榜单时加载。下列版本和字段是核对线索，每轮先读当前方法及条款。详细任务数、回退和成本字段查[来源口径](../../../../docs/benchmark-sources.md)，旧争议查[核验记录](../../../../docs/review-notes.md)。分别记录榜单、代码、题目、成绩与费用的许可及明确限制；公开事实性成绩和费用不因授权状态未知直接跳过，执行主 Skill 的收录规则。

## ModelDial

1. 核对[许可](https://modeldial.com/data-license)、[方法](https://modeldial.com/method)、[API](https://modeldial.com/agent)和[上次快照及署名](../../../../docs/benchmark-sources.md#modeldial)。更新批次及修改说明，保留 ModelDial 编程榜回链及 CC BY 4.0 链接。
2. [编程榜](https://modeldial.com/leaderboard/coding)与 [overview](https://modeldial.com/data/overview.json) 核对 `snapshot.batch_id`、`qualityPolicy` 和 `qualityPublication.policy_id`。[2026-11-30 官方公告](https://modeldial.com/about)明确编程 V3；仅在榜单及方法均确认同版时填 `version = "V3"`，将 `qualityPolicy` / `qualityPublication.policy_id` 作为口径溯源而非版本。对照已记录的政策 ID；任何政策变化（即使仍称 V3）或无法核实时，停止该榜写入并报告，遍历 `snapshot.entries`，按 `model_id` 和 `candidate_id` 排除 `hiddenModelIds`。只取 `score_policy=five-axis`、`five_axis_variant=mainline` 且五轴完整的 `overall_score`。确认第三轴为 `mainline_closure_score`；旧 Skill、`qualityScores` 仍可能指知识轴。勿用历史分、V1 三轴或自行加权。
3. 用精确 `candidate_id` 取 `metrics[candidate_id].overall.estimated_api_cost_usd`，核对 `cost_coverage` 及费用范围后按 `USD/evaluation` 保存，部分覆盖不填。`variant` 保留候选 ID、重评或共享上下文等条件。连接名不能推断 Harness。
4. 从[写作榜](https://modeldial.com/leaderboard/writing)的 Dataset JSON-LD `distribution.contentUrl` 找到[公开 JSON](https://modeldial.com/data/writing-leaderboard.json)，核对 `board_id=writing`、八项能力和 50:50 权重。目前官网未正式命名版本，省略 `version`。逐条核对 `rows[].cycle_id` 与已记录周期一致，取 `summary.score` 作总分；周期改变或不可确认时暂停该榜同步并报告，不能与旧周期混合；保留 `configuration_id`、`score_origin` 及重要 `review_provenance`。不用 `schema_version`、`revision` 作评测版本。
5. 两榜按 `model_id`、官方名称、版本及日期核验。原样保留 `reasoning_effort`，包括显式 `default` 和 `max+high`；编程 `effortDisplayNames` 若有不同另记展示名，`unknown` 仅在官方明确映射时采用展示档并注明原值。不要拆分合并档。逐项核查快照与页面差异，分别报告数量，不限于默认最高档，不用展示精度或发布时间替代原值。

## Artificial Analysis Intelligence Index

- [条款](https://artificialanalysis.ai/terms-of-use)限制自动查询和复制，仍须遵守其明确限制，使用可合法访问和使用的导出、API、快照或发布方正式公开的独立引用。若官方模型卡或发布公告明确公布 AA Index 总分及版本，可按主 Skill 独立核实、记录来源和公开精度，不推算小数或成本，也不冒充 AA 榜单精确值。指定快照只读该文件；要求本地最新时仅在仓库 `temp/` 中核对来源和时间，无法确定时报告，不用旧文件替代在线最新数据。
- [模型配置](https://artificialanalysis.ai/models) → [Index](https://artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index) → [方法](https://artificialanalysis.ai/methodology/intelligence-benchmarking)。按实际配置 slug、机构、版本、档位、工具和回退核验；快照日期、格式号不能定版。5.1.1 为综合点数，需核实九项组成、Terminal-Bench 的 mini-swe-agent 3.1.0 压缩和 FrontierPhysics 判分变化；旧 5.0.1 独立保留。总分成本 `USD/weighted task`，分项 `USD/task`，不能互借或重算。旧零成本和当前重定价须复核。
- Index 定义只覆盖总分，不自动纳入其组成评测或旧版。
- 对比 `models` 中的 `name`、实际 `slug`、`intelligenceIndex` 和 `cost`。检查重复配置、数值范围和缺失项，拒绝布尔值、非有限值及负数。零分有效；缺值或条目消失时保留已有数据。`[snapshot]` 仅用于溯源，下载时间和 `releaseDate` 不作成绩日期。缺少版本或配置证据时只报告候选。
- `cost` 只取 `intelligenceIndexCostPerTask.cost.total`。不导入未经核实的零成本，不用总费用或 token 单价推算。更新当前观测成本时保留旧值、快照日期和依据，不当作评测日账单。
- 有合规的新快照和对应 Index 页面时，按[导入脚本说明](../../../../docs/benchmark-sources.md#aa-index-同步脚本)预览。逐项列出模型路径、配置、原值、新值及依据；脚本不支持按模型筛选，不直接批量应用。按主流程仅写入范围内已核实的变化。

## Vals Index

- 从[更新公告](https://www.vals.ai/)和 [Index](https://www.vals.ai/benchmarks/vals_index) 核实版本、现行域名和官方引用资源，旧域、带哈希资源须重新确认归属。页面保留权利；公开 JSON 不等于自动访问授权。授权未知本身不作为事实性数据排除门槛；继续遵守明确限制，必要时通过合法的官方公开报告核实。
- Index 2.3 是 GDP 加权 performance score（%）；2.2 和更早版本独立保留。对照同版 overall、模型页、原始精度和配置；行业指数、Finance Agent、Legal Research、Tax Agent 等分别查独立方法，不代算总分或借用分项 Harness。核实内部 ID、API 后缀和部署日期，注意 MiMo、Beam、Nemotron、Terra 等争议。
- overall 同配置 `cost_per_test` 为 `USD/test`。核对实际 effort、token 上限及 Default Fallback；无回退事后重评分不可冒充独立重跑或继承费用。

## Terminal-Bench 官方

- [4.1 榜单](https://www.tbench.ai/leaderboard/terminal-bench/4.1) 对照[重评说明](https://www.tbench.ai/news/terminal-bench-4-1)、[4.0](https://www.tbench.ai/leaderboard/terminal-bench/4.0)及 [Science](https://www.tbench.ai/news/terminal-bench-science-0-1)。复查 [robots](https://www.tbench.ai/robots.txt)（调研时禁止 `/api/`、`/docs/`），只用允许的公开渠道。榜单和整次成本的授权状态按主 Skill 记录；不得仅因授权状态未知跳过可合法获取且已核实的事实性数值。
- 查所有档位和 Agent，核对模型、版本、提交、任务集和验证器。全量 66 项版 `4.1.0` 兼容 `4.1`，task resolution rate（%）；63 项 CPU-only、Science、旧验证器、AA/Vals 与厂商 cheating-adjusted accuracy 分开。重评可复用旧产物，不能视作零成本重跑。看同一行精确 `metrics.accuracy` 和 `total_cost_usd`（`USD/evaluation`），不拿整数展示覆盖。
- 实测判重例：官方 `Anthropic` + `Fable 5.2` / `Opus 5.5` 可用各自行内厂商链接核对 Claude 全名。两者 Claude Code、max、330 trials，均显示 65.8%，原值均为 65.76%，费用与置信区间却不同。Opus 的 `source` 是重评公告，`cost_source` 才是榜单。以模型和运行条件回查两个字段与注释，不能只按榜单 URL 查重。不要把榜单元数据日期或入榜时间自动填作评测日。
