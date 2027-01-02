# 评测来源与口径

[文档导航](README.md) · [成绩与成本规范](data-format.md#benchmark-成绩) · [冲突与许可](review-notes.md)

本页汇总既有核验方法，不保证来源网页、资源 URL 或版本始终有效。每次导入仍须确认精确模型、版本、档位及实验条件；动态资源失效时从官方页面重新定位，不猜 URL。以下链接是核验入口，不是自动采集或再分发授权。

## 发现与回填

[benchmark-discovery](../.agents/skills/benchmark-discovery/SKILL.md) 通过中英文检索和本地历史记录扩展评测范围。下表仅列常用入口。静态、停更、小规模、区域性及新发布评测均可核验收录，客户端自行选择展示范围。

| 请求示例 | 预期行为 |
| --- | --- |
| `$benchmark-discovery discover category 语音识别` | 只读发现候选，区分 CER 和 WER |
| `$benchmark-discovery preview uncategorized model deepseek` | 预览该机构未分类记录的定义、翻译、归类和补分，检查全库映射影响 |
| `$benchmark-discovery incremental source 指定平台，收录已核实的新评测` | 在指定来源范围内新增定义并追溯历史模型 |
| `$benchmark-discovery backfill 指定评测 ID` | 仅补该评测的历史成绩 |
| `$benchmark-discovery full 继续上次全量发现并收录新评测` | 按[分批进度](../.agents/skills/benchmark-discovery/references/search.md#分批与恢复)续查，报告未完成范围 |

新增定义由 [model-sync](../.agents/skills/model-sync/SKILL.md) 动态读取。归档定义用于查重，不参与当前构建的成绩映射。

## 常用入口与成本字段

| 来源 | 成绩与方法 | 成本口径 |
| --- | --- | --- |
| [DeepSWE](https://deepswe.datacurve.ai/) · [v1.1 方法](https://deepswe.datacurve.ai/blog/deepswe-v1-1) · [JSON](https://deepswe.datacurve.ai/artifacts/v1.1/leaderboard-live.json) | 同一模型、reasoning_effort、Harness 的 `pass_at_1`，不取 pass@4 或推算通过率 | `mean_cost_usd`，已评分尝试的平均 `USD/task`，不是中位数或总费用 |
| Terminal-Bench 官方榜：[4.0](https://www.tbench.ai/leaderboard/terminal-bench/4.0) · [4.1](https://www.tbench.ai/leaderboard/terminal-bench/4.1) · [4.1 重评说明](https://www.tbench.ai/news/terminal-bench-4-1#updated-leaderboard) | 按模型版本、Agent、档位和任务配置匹配。4.1 榜单原始字段 `metrics.accuracy` 是百分数；重评条目可与公告交叉核对 | 4.0 和 4.1 的 `metrics.total_cost_usd` 是整次评测总成本（`USD/evaluation`），不取页面舍入值。重评未新增推理费用不等于整次评测免费 |
| [Vals Terminal-Bench](https://www.vals.ai/benchmarks/terminal-bench-4) · [Science](https://www.vals.ai/benchmarks/terminal-bench-science) · [Index](https://www.vals.ai/benchmarks/vals_index) | 页面所引用 JSON 的 `tasks.overall[model]`，不重复算分类或行业总分 | 同一行 `cost_per_test`，`USD/test`；null 省略，舍入显示不替代原始值 |
| [AA Index](https://artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index) · [方法](https://artificialanalysis.ai/methodology/intelligence-benchmarking) | 精确配置页/对象及适用 Index 版本；不能凭快照文件名确定版本 | Index 用 `intelligenceIndexCostPerTask.cost.total`，`USD/weighted task` |
| [AA 组成评测](https://artificialanalysis.ai/methodology/intelligence-benchmarking) | 同一配置对象的独立评测主指标 | `intelligenceIndexEvaluations[].costPerTask`，`USD/task`；不取 `weightedCostPerTask` 或总评测成本 |

原始比例与百分数只在来源、指标及单位已明确时精确换算单位；不从界面整数反推精确值，不转换不同评分指标。AA 成本可能使用当前定价及缓存口径，不自动视为评测日账单；GDP.pdf 的 AA 成本不含裁判、PDF 处理及 OCR。

## ModelDial

数据来源：[ModelDial Radar](https://modeldial.com/leaderboard/coding) · [文本能力榜](https://modeldial.com/leaderboard/writing)。按 [ModelDial 数据许可](https://modeldial.com/data-license)，公开榜单快照中的客观数据采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。本仓库筛选可匹配的模型与综合成绩，关联本地 ID、转换格式并标注条件，未重算分数或费用。许可不涵盖试题、评分材料或实时监测接口。ModelDial 未为本项目背书。

| 榜单 | 公开快照（UTC） | 版本与口径 |
| --- | --- | --- |
| [ModelDial 编程能力](https://modeldial.com/data/overview.json) | `overall-5ccfe470283e99d5bc1638d7`，2026-12-25 07:34:13.096 | `qualityPolicy` = `five-axis-b25-f20-mc25-a15-m15-backend7-sql25-gorm20-mainline-c2c3-cube-once-half-up-20261130`。后端、前端、自主交付、视觉审美、可维护性依次占 25%、20%、25%、15%、15% |
| [ModelDial 中文理解与写作](https://modeldial.com/data/writing-leaderboard.json) | `axis-release-6e69cdfe-63ad-44c8-b7be-60a90650f22a`，2026-12-18 17:07:59.504 | `cycle_id` = `zh-writing-22-v1-api-v1-action-feedback-50-50-v3`。理解、输出各四项，各占 50% |

- 编程榜 [官方公告](https://modeldial.com/about) 于 2026-11-30 公开命名 V3，使用 `version = "V3"`；写作榜没有正式公开版本，省略字段。上表的 policy、cycle、batch/snapshot 保留作为实际评分条件的依据，而非版本值。每轮同步必须确认对应政策和周期均未变化；若变化或无法获取，不得仅凭公开版本匹配而覆盖历史成绩或混合新旧条件。
- [方法](https://modeldial.com/method) · [API](https://modeldial.com/agent) · [同步步骤](../.agents/skills/model-sync/references/leaderboards.md#modeldial)。两榜均为百分制点数。快照发布时间、模型发布日期及单轴测试日期均不能代替综合评测日期。
- 编程榜显示 72 个模型、126 个配置。剔除 `hiddenModelIds` 和空总分后，JSON 另有 [GPT-6 Luna](https://modeldial.com/models/gpt-6-luna) 的 `codex-local` medium 总分；详情页 medium 是缺自主交付成绩的 `cloudflare-reference`，不互借费用。写作榜显示 46 个模型，独立发布的 JSON 另有 Qwen4-Max-Preview。两条均按快照保留，不能据此复原官网排名。
- 编程参考费用为后端、前端、自主交付的整次 API 合计（`USD/evaluation`），按配置读取 `complete` 或 `estimated`，可能含估算。`partial` 和 `unknown` 不作总费用。在 2026-12-25 的快照中，Nemotron 3 Ultra 的 `:free` 路由三项及总额均明确为 0。费用与成绩源相同。写作快照无费用；GLM-5.4 总分含发布方的一题参考补值，已在 `variant` 标明。
- 2027-01-01 复核编程榜公开快照 `overall-abfa7a369e9615040d7883db`（2026-12-30T23:50:11.351Z）：评分政策未变，Claude Fable 5.2 (max)、Gemini 4 Argon (high，shared context)、Gemini 4 Carbon (high，piax-web)、Nemotron 3 Ultra (default，free route) 四个既有配置的参考费用已按新版 `metrics[candidate_id].overall.estimated_api_cost_usd` 更新；均为 `estimated`，未改变成绩。Nemotron 3 Ultra 免费路由的后端、前端仍为 0，自主交付参考费用更新为 0.133181 USD，整次当前估算为 0.133181 USD。保留历史零费用的来源说明；这不是实际账单。来源：[ModelDial Radar](https://modeldial.com/leaderboard/coding)，[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)，数据经筛选及格式转换。
- 2027-01-02 复核同一编程榜快照：GLM-5.4（max，`glm:glm-5.4:max`）后端及前端费用覆盖从 unknown 补为 complete，整次参考 API 费用由缺失（partial）补为 34.128776 USD（complete）。三个实验的结果 ID、综合成绩 47.95 及评分政策未变；不是实际账单。[ModelDial Radar](https://modeldial.com/leaderboard/coding)，[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)，数据经筛选及格式转换。
- 身份核对：`deepseek-flash` 按榜单名称对应 1017；0910 对应 9 月 10 日首版；V4 Flash、Pro 按 `modelReleaseDates` 对应 0731、0813。`MiniMax-M78` 对应榜单标明的 MiniMax M4；`kimi-for-coding` 对应 [9 月 11 日发布的 K2.8 Preview](https://www.kimi.com/code/docs/en/kimi-code/whats-new.html#k2-8-preview-september-11-2026)；[TRAE 揭晓的 Kuka-T](https://tech.ifeng.com/c/8yuBxkTvHIC) 对应 Coze 2.2 Turbo，保留原路由。滚动别名后续须重新核对。

## AA Index 同步脚本

先确认有权按 [AA 条款](https://artificialanalysis.ai/terms-of-use) 自动获取数据并将成绩和成本发布到仓库。

同步范围限已有模型的 Index 总分及每项加权任务成本。以本地 5.0.1 和目标版本中已核实的单一配置链接为起点，核对模型名称、档位和变体。新模型、未知或多义链接、条件不一致的记录需人工核实。保留历史版本，不删除缺失数据，不导入零成本。已标明整数精度的官方摘要可用同一配置、舍入相符的精确分数补齐。其他同版分数冲突保留原值并报告。

统一使用 [model-sync](../.agents/skills/model-sync/SKILL.md) 的评测专项处理 AA 快照。仓库不再提供下载器。已有获准使用的 TOML 快照和对应的官方 Index 页面 HTML 时，可在仓库根目录预览（Python 3.11+，需 `tomlkit`）：

```sh
python3 -B scripts/sync_artificial_analysis.py snapshot.toml index.html
```

将示例路径替换为实际文件。脚本要求 `[snapshot]` 格式版本为 1、来源为 `https://artificialanalysis.ai/models`、成本单位为 `USD/weighted task`，且带时区的 `downloaded_at` 距当前不足一小时。页面标题须匹配脚本指定的本地定义。旧快照可按 [AA 核验规则](../.agents/skills/model-sync/references/leaderboards.md#artificial-analysis-intelligence-index) 人工比对，不修改时间或补造元数据。`--apply` 会写入全部计划变更，预览时勿加。

若官方标题、快照格式或配置结构变化，检查[导入脚本](../scripts/sync_artificial_analysis.py)及[测试](../tests/test_sync_artificial_analysis.py)。Index 升版须核对官方方法、按仓库规则确认新定义及翻译，再更新脚本引用和匹配范围。

## 必须分开的评测条件

| 评测 | 已知边界 |
| --- | --- |
| DeepSWE v1.1 | 全集 113 项，逐配置保留已尝试/有效任务、重复次数及错误排除规则，不假定每个模型完成全量。Provider/verifier/network 错误排除，不代表上下文失败或 Agent 超时也排除 |
| Terminal-Bench 4.0 | Vals 既有核验为 66 项、mini-swe-agent、三次 pass@1 均值、每任务 8 小时、不设步骤/费用上限；AA 与原生 Agent 不同，不互套成本 |
| Terminal-Bench 4.1 | 全量版保留 66 项任务并更新验证器，不与 4.0 或 63 项 CPU-only 版混排。官方重评复用 4.0 产物；没有可用重评结果的试验可能保留旧判分。AA 的 mini-swe-agent 结果与官方原生 Agent 榜单分开；`cheating-adjusted accuracy` 不映射到 `task resolution rate` |
| Terminal-Bench Science | Vals 既有核验为 70 项、单次 pass@1、8 小时，仅基础设施/Provider 错误可重试；AA 为每任务三次 pass@1 均值，不当作同次实验 |
| AutomationBench | [AA](https://artificialanalysis.ai/evaluations/automationbench-aa)是护栏门控的目标完成比例；[Zapier](https://zapier.com/benchmarks)是整任务严格完成率，两者不能互换 |
| 原始 HLE | [Scale](https://labs.scale.com/leaderboard/humanitys_last_exam)最终 2,500 题多模态；[AA](https://artificialanalysis.ai/evaluations/humanitys-last-exam)为其中 2,158 道文本题，不是同一实验 |
| HLE-Diamond | [AA](https://artificialanalysis.ai/evaluations/hle-diamond)定义为 1,000 题（272 图像题）、无工具、pass@1、GPT-5.6 Luna medium 判分；[Scale 实现](https://labs.scale.com/leaderboard/hle-diamond)不并入 AA 专用定义 |
| Chartography | 工具、数据集、重复次数、裁判和 Harness 分别核对；厂商 original / with Python 不自动等于 Surge 榜单配置 |
| CritPt / GDP.pdf / AA-Omniscience | 困难子集不等于全量；AA 与 Surge 实现不混用；Omniscience Net Score 不等于指数贡献，不用它重算 Index |
| Vals Index | 综合 performance score，不是单一能力准确率；overall 的 Harness 为空时，不借用分项 Harness |

以上为既有来源核验结论，不是未来所有运行的默认配置。来源未给出的条件继续留空。

## 回退、误差与修订

- Default Fallback 和无回退结果分别保留，不因模型名或档位相同合并。
- Vals `refusal_fallback.*.js` 中的 `noFallbackScorePct` 是**同次轨迹的事后重评分，不是关闭回退重新运行**。不按回退率自行扣分，不借用原运行的成本或误差；重评分不变时不额外重复添加。
- 标准误、区间和采样设置保留在成绩旁的 TOML 注释中。当前没有结构化误差字段，JSON 不携带这些注释；不能声称下游已获得完整不确定性信息。
- `max_output_tokens` 是实验设置，不直接填模型固有输出上限；页面更新和数据采集时间不作评测日期。
- 同名指标只有核对方法后才能认定等价。例如 Vals Terminal-Bench 的二元验证通过率曾核实为 task resolution rate；不能将所有来源的 `accuracy` 批量改成该指标。
- 来源修订须有依据；舍入差异、精确值不同和实验条件变化不能一律当精度补全。缺少 run ID 或修订说明时，保留已有记录并报告。

## 模型映射

研发机构与 Provider 前缀分开核对；不得将 Baseten 等托管商另建为 NVIDIA 模型的研发机构。已核实的特殊映射包括 Vals 的 `alibaba/qwen3.8-max-internal` → `alibaba/qwen3.8-max-0902`、`meta/muse-wonder` → `meta/muse-wonder-1.0`；这些依据不自动适用于后续部署。

Mistral Large 4 的 10 月 29 日开放权重版继续训练于 Preview 之后，见[官方公告](https://mistral.ai/news/mistral-large-4-oss/)与[模型卡](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B)。Vals `mistralai/mistral-large-4-oss` 对应 `mistral/mistral-large-4-1t-a52b`，不并入较早 Preview。滚动别名、速度档和未披露检查点的 API 成绩也不能自动传播到相似模型。
