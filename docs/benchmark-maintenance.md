# Benchmark 自动维护

[项目 Skill](../.agents/skills/benchmark-maintenance/SKILL.md) 已有持续写入授权。覆盖全部可信来源，不按客户端展示范围筛选。原始成绩只在模型文件维护。见[定义与语言字段](data-format.md#benchmark-定义与展示)。

| Agent 指令 | 范围 |
| --- | --- |
| $benchmark-maintenance full | 全量盘点，按缺项、模型覆盖、厂商和长尾分批核验 |
| $benchmark-maintenance full dry-run | 只读预览全量方案 |
| $benchmark-maintenance incremental | 新增、变更、缺项与到期重试 |
| $benchmark-maintenance audit | 只读检查覆盖和冲突 |
| $benchmark-maintenance benchmark GPQA | 精确 ID、原名或已声明别名，多版本分别核对 |
| $benchmark-maintenance uncategorized | 全部未匹配或歧义记录 |
| $benchmark-maintenance refresh | 重查来源、方法和正式版本，包含本地无变化的定义 |

Python 进行离线扫描、匹配与检查点管理。--json 返回证据、分组和指纹，groups 各列顺序见 group_fields。先用 validate.py --check-results 核对派生汇总，再从源数据重算清单。

~~~sh
python3 -B scripts/benchmark_maintenance.py full --dry-run --json
python3 -B scripts/benchmark_maintenance.py incremental --limit 20
python3 -B scripts/benchmark_maintenance.py benchmark 'GPQA Diamond' --json
python3 -B scripts/benchmark_maintenance.py audit
~~~

1. model-sync、official-benchmark-sync 和 benchmark-discovery 在收集后交接线索。Agent 结合[版本资料](benchmark-version-audit.md)追溯发布者、测试方、计分、工具与子集。新正式版本单独建定义，绝不改旧成绩的版本。证据不足时保留原始成绩。
2. 写入定义、译文和品牌映射，运行[开发校验](development.md)，全库核对所有原始记录、精度、实验条件和旧关联。仅通过构建不能证明来源真实性。
3. 验收后给 incremental 追加 --done id:定义ID 和 --save-reviewed。可重复 --done，脚本仅共享验收通过的现行定义指纹到 [benchmark-reviewed.json](../scripts/benchmark-reviewed.json)。指纹涵盖定义、翻译、所关联的原始记录和 Logo 可用性。与对应数据一起保留，勿手改。内容未变时跳过。外部网页变更要通过 refresh 或同步任务的版本检查发现。重复查阅没有实质变化时不滚动日期。
4. 失败时追加 --retry 'name:原名' '失败原因与证据 URL' 或 --retry id:定义ID '原因与证据 URL'。本地 temp/benchmark-maintenance/progress.json 保存七天后再试的状态。指纹变化立即重排，新检出会重查本地失败项。full、refresh 和 uncategorized 按范围绕过筛选。处理完一批再用 --limit 取下一批。

[Models.dev 同步](models-dev-sync.md) 每小时第 17 分钟及手动触发。Benchmark queue 在构建后、提交判断前扫描整个上游 models 和本地候选，记录上游提交、路径与候选，包含因现有模型跳过的线索。PR 检查执行只读审计。可将 PATH 换成含 models 的上游仓库根目录复现。

~~~sh
python3 -B scripts/benchmark_maintenance.py incremental --upstream PATH
~~~

工作流进入默认分支后才运行新增步骤。Actions 未配置语义核验 Agent。项目 Agent 可按日志中的上游提交与路径消费队列。历史成绩回填交给对应同步流程。日志过期后可从上游重建。无人值守联网核验需另有能运行此 Skill 的 Agent 调度，离线盘点不需要新密钥。

## 2026-12-31 全量批次

基线 a5973dc。1,208 个模型，3,052 条原始成绩，按 name 精确去重共 313 个名称。8 个定义增到 186 个，涉及 128 个正式名称。恢复 9 个归档 ID，其余新增 169 个，含从旧提交追溯的项目。定义按 ID 统计，独立版本、子集和指标可共用名称。没有重跑评测或重新实测厂商报告的数字。

| 项目 | 基线 | 本轮 |
| --- | ---: | ---: |
| 唯一关联成绩 | 417 | 2388 |
| 未分类成绩 | 2635 | 664 |
| 至少一条未分类的原名 | 308 | 252 |
| 全部未分类的原名 | 305 | 185 |
| 部分未分类的原名 | 3 | 67 |
| 多重匹配成绩 | 0 | 0 |

原有 417 条关联保持不变。664 条未分类中 135 条缺指标。8 个定义暂未匹配本地成绩，分别为 AA-3D 1.0、编码智能体指数 2.1、AA-LCR 1.1、AIME 2025、MMMLU、MMMU、NL2Repo-Bench、OmniDocBench 1.5 overall。例如 MMMLU 没有明确指标。以下为批次快照，后续以实时 audit 和 incremental 为准。

- [编码智能体指数](https://artificialanalysis.ai/agents/coding-agents) 已有 2.1，15 条未标版本的成绩保留未分类。不同版本的[智能指数](https://artificialanalysis.ai/methodology/intelligence-benchmarking)也分开。
- [AutomationBench-AA](https://artificialanalysis.ai/evaluations/automationbench-aa) 按护栏与完成的目标给分，[Zapier](https://github.com/zapier/AutomationBench) 的严格完成率要求全部检查通过。只有明确标出 AA 指标的同名记录才进入该 AA 定义。
- [CritPt](https://artificialanalysis.ai/evaluations/critpt-v2) 全量和困难子集、FrontierMath 不同难度段用 dataset 区分。Anthropic 内部专项也要求原始数据集标签。同一评测下的工具、预算、代理和执行方仍分别保留，数值排序不表示可直接排名。
- 所有定义均有两种语言的简介和评分解读。22 项另有独立 detail 段落。来源覆盖指有项目、作者论文、方法页或厂商官方报告可回查，未把每条链接的实时可用性、所有字段或再分发许可视为已确认。Logo 包含 21 个直接映射和 87 个机构回退，见[核验清单](logo-coverage.md)。

## 定义字段覆盖

按非空字段计数，分母分别为 8 和 186。source 为任一来源，sources 仅指补充链接。版本、别名和许可证等可选字段不强制填充。

| 字段 | 基线 | 本轮 |
| --- | ---: | ---: |
| description | 8 (100.0%) | 186 (100.0%) |
| detail | 0 (0.0%) | 22 (11.8%) |
| scoring | 0 (0.0%) | 186 (100.0%) |
| category | 8 (100.0%) | 186 (100.0%) |
| organization | 6 (75.0%) | 129 (69.4%) |
| version | 4 (50.0%) | 82 (44.1%) |
| methodology | 8 (100.0%) | 47 (25.3%) |
| capabilities | 0 (0.0%) | 186 (100.0%) |
| format | 0 (0.0%) | 186 (100.0%) |
| languages | 0 (0.0%) | 26 (14.0%) |
| modalities | 0 (0.0%) | 73 (39.2%) |
| license | 0 (0.0%) | 6 (3.2%) |
| verified_on | 0 (0.0%) | 186 (100.0%) |
| released_on | 0 (0.0%) | 1 (0.5%) |
| version_released_on | 0 (0.0%) | 3 (1.6%) |
| aliases | 0 (0.0%) | 21 (11.3%) |
| full_name | 0 (0.0%) | 16 (8.6%) |
| sources | 0 (0.0%) | 45 (24.2%) |
| metric_aliases | 0 (0.0%) | 23 (12.4%) |
| datasets | 0 (0.0%) | 10 (5.4%) |
| compatible_versions | 1 (12.5%) | 10 (5.4%) |
| metric | 8 (100.0%) | 186 (100.0%) |
| unit | 8 (100.0%) | 186 (100.0%) |
| source | 8 (100.0%) | 186 (100.0%) |
| logo | 5 (62.5%) | 108 (58.1%) |
| bounds | 1 (12.5%) | 162 (87.1%) |
| zh-CN.description | 8 (100.0%) | 186 (100.0%) |
| zh-CN.detail | 0 (0.0%) | 22 (11.8%) |
| zh-CN.scoring | 0 (0.0%) | 186 (100.0%) |

## 正式定义与证据

点击 ID 查完整引用与限制。新增表示相对基线不在现行或归档目录，可能沿用历史 ID。

| 变动 | 定义 | 来源 | 版本 | 指标 | 关联 |
| --- | --- | --- | --- | --- | ---: |
| 新增 | [aa-3d-v1](../benchmarks/aa-3d-v1.toml) | [AA-3D](https://artificialanalysis.ai/articles/aa-3d) | 1.0 | Elo | 0 |
| 新增 | [aa-analystagent](../benchmarks/aa-analystagent.toml) | [AA-AnalystAgent](https://artificialanalysis.ai/methodology/intelligence-benchmarking) |  | pass^5 | 1 |
| 新增 | [aa-briefcase-v1.1](../benchmarks/aa-briefcase-v1.1.toml) | [AA-Briefcase](https://artificialanalysis.ai/evaluations/aa-briefcase) | 1.1 | Elo | 27 |
| 新增 | [aa-briefcase-v1.1-rubric](../benchmarks/aa-briefcase-v1.1-rubric.toml) | [AA-Briefcase](https://artificialanalysis.ai/evaluations/aa-briefcase) | 1.1 | rubric pass rate | 4 |
| 新增 | [aa-coding-agent-index-v1.1](../benchmarks/aa-coding-agent-index-v1.1.toml) | [Artificial Analysis Coding Agent Index](https://artificialanalysis.ai/methodology/coding-agents-benchmarking) | 1.1 | index score | 3 |
| 新增 | [aa-coding-agent-index-v1.4](../benchmarks/aa-coding-agent-index-v1.4.toml) | [Artificial Analysis Coding Agent Index](https://artificialanalysis.ai/methodology/coding-agents-benchmarking) | 1.4 | index score | 1 |
| 新增 | [aa-coding-agent-index-v2.0](../benchmarks/aa-coding-agent-index-v2.0.toml) | [Artificial Analysis Coding Agent Index](https://artificialanalysis.ai/methodology/coding-agents-benchmarking) | 2.0 | index score | 1 |
| 新增 | [aa-coding-agent-index-v2.1](../benchmarks/aa-coding-agent-index-v2.1.toml) | [Artificial Analysis Coding Agent Index](https://artificialanalysis.ai/agents/coding-agents) | 2.1 | index score | 0 |
| 新增 | [aa-coding-index](../benchmarks/aa-coding-index.toml) | [Artificial Analysis Coding Index](https://artificialanalysis.ai/articles/north-mini-code-cohere-s-small-coding-focused-moe-model) |  | index | 27 |
| 新增 | [aa-lcr-v1.1](../benchmarks/aa-lcr-v1.1.toml) | [AA-LCR](https://huggingface.co/datasets/ArtificialAnalysis/AA-LCR) | 1.1 | pass@1 | 0 |
| 新增 | [aa-omniscience-v1.1](../benchmarks/aa-omniscience-v1.1.toml) | [AA-Omniscience](https://artificialanalysis.ai/evaluations/omniscience) | 1.1 | Net Score | 18 |
| 新增 | [aa-omniscience-v1.1-accuracy](../benchmarks/aa-omniscience-v1.1-accuracy.toml) | [AA-Omniscience](https://artificialanalysis.ai/evaluations/omniscience) | 1.1 | accuracy | 12 |
| 新增 | [aa-omniscience-v1.1-hallucination](../benchmarks/aa-omniscience-v1.1-hallucination.toml) | [AA-Omniscience](https://artificialanalysis.ai/evaluations/omniscience) | 1.1 | hallucination rate | 11 |
| 新增 | [agents-last-exam-v1.1](../benchmarks/agents-last-exam-v1.1.toml) | [Agents' Last Exam](https://agents-last-exam.org/leaderboard) | 1.1 | average rubric score | 12 |
| 新增 | [agents-last-exam-v1.1-pass](../benchmarks/agents-last-exam-v1.1-pass.toml) | [Agents' Last Exam](https://agents-last-exam.org/leaderboard) | 1.1 | task pass rate | 11 |
| 新增 | [aider-polyglot](../benchmarks/aider-polyglot.toml) | [Aider Polyglot](https://aider.chat/docs/leaderboards/) |  | percent correct | 31 |
| 新增 | [aime-2024-cons64](../benchmarks/aime-2024-cons64.toml) | [AIME 2024](https://arxiv.org/pdf/2501.12948v2#page=61) |  | cons@64 | 2 |
| 新增 | [aime-2024-pass1](../benchmarks/aime-2024-pass1.toml) | [AIME 2024](https://arxiv.org/pdf/2501.12948v2#page=41) |  | pass@1 | 3 |
| 新增 | [aime-2025](../benchmarks/aime-2025.toml) | [AIME 2025](https://math-ai-org.github.io/aime25/) |  | accuracy | 0 |
| 新增 | [aime-2026](../benchmarks/aime-2026.toml) | [AIME 2026](https://huggingface.co/meta-models/Muse-Glimmer-30B) |  | accuracy | 1 |
| 新增 | [aime-2026-avg16](../benchmarks/aime-2026-avg16.toml) | [AIME 2026](https://huggingface.co/openpangu/openPangu-2.0-Flash) |  | Avg@16 | 2 |
| 新增 | [alpacaeval-v2](../benchmarks/alpacaeval-v2.toml) | [AlpacaEval](https://github.com/tatsu-lab/alpaca_eval) | 2.0 | LC-winrate | 1 |
| 新增 | [androidworld](../benchmarks/androidworld.toml) | [AndroidWorld](https://github.com/google-research/android_world) |  | score | 2 |
| 新增 | [anthropic-organic-chemistry](../benchmarks/anthropic-organic-chemistry.toml) | [Organic Chemistry](https://www.anthropic.com/claude-opus-4-6-system-card#page=46) |  | accuracy | 1 |
| 新增 | [anthropic-phylogenetics](../benchmarks/anthropic-phylogenetics.toml) | [Phylogenetics](https://www.anthropic.com/claude-opus-4-6-system-card#page=46) |  | accuracy | 1 |
| 新增 | [anthropic-structural-biology](../benchmarks/anthropic-structural-biology.toml) | [Structural Biology](https://www.anthropic.com/claude-opus-4-6-system-card#page=46) |  | accuracy | 2 |
| 新增 | [apex-agents-aa](../benchmarks/apex-agents-aa.toml) | [APEX-Agents-AA](https://artificialanalysis.ai/evaluations/apex-agents-aa) |  | pass@1 | 1 |
| 新增 | [apex-agents-v1.1](../benchmarks/apex-agents-v1.1.toml) | [APEX-Agents](https://www.mercor.com/blog/introducing-apex-agents-1-1/) | 1.1 | pass@1 | 2 |
| 新增 | [arc-agi-1](../benchmarks/arc-agi-1.toml) | [ARC-AGI-1](https://arcprize.org/arc-agi/1) |  | accuracy | 3 |
| 新增 | [arc-agi-2](../benchmarks/arc-agi-2.toml) | [ARC-AGI-2](https://arcprize.org/arc-agi/2) |  | accuracy | 7 |
| 新增 | [artificial-analysis-intelligence-index-v4.0](../benchmarks/artificial-analysis-intelligence-index-v4.0.toml) | [Artificial Analysis Intelligence Index](https://artificialanalysis.ai/methodology/intelligence-benchmarking) | 4.0 | index score | 1 |
| 新增 | [artificial-analysis-intelligence-index-v4.1](../benchmarks/artificial-analysis-intelligence-index-v4.1.toml) | [Artificial Analysis Intelligence Index](https://artificialanalysis.ai/methodology/intelligence-benchmarking) | 4.1 | index score | 3 |
| 新增 | [artificial-analysis-intelligence-index-v4.1.1](../benchmarks/artificial-analysis-intelligence-index-v4.1.1.toml) | [Artificial Analysis Intelligence Index](https://artificialanalysis.ai/methodology/intelligence-benchmarking) | 4.1.1 | index score | 1 |
| 新增 | [artificial-analysis-intelligence-index-v4.3](../benchmarks/artificial-analysis-intelligence-index-v4.3.toml) | [Artificial Analysis Intelligence Index](https://artificialanalysis.ai/methodology/intelligence-benchmarking) | 4.3 | index score | 3 |
| 新增 | [artificial-analysis-intelligence-index-v5](../benchmarks/artificial-analysis-intelligence-index-v5.toml) | [Artificial Analysis Intelligence Index](https://artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index) | 5.0.1 | index score | 140 |
| 新增 | [artificial-analysis-intelligence-index-v5.0](../benchmarks/artificial-analysis-intelligence-index-v5.0.toml) | [Artificial Analysis Intelligence Index](https://artificialanalysis.ai/methodology/intelligence-benchmarking) | 5.0 | index score | 1 |
| 新增 | [artificial-analysis-intelligence-index-v5.0.2](../benchmarks/artificial-analysis-intelligence-index-v5.0.2.toml) | [Artificial Analysis Intelligence Index](https://artificialanalysis.ai/methodology/intelligence-benchmarking) | 5.0.2 | index score | 1 |
| 更新 | [artificial-analysis-intelligence-index-v5.1.1](../benchmarks/artificial-analysis-intelligence-index-v5.1.1.toml) | [Artificial Analysis Intelligence Index](https://artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index) | 5.1.1 | index score | 112 |
| 新增 | [automationbench-aa](../benchmarks/automationbench-aa.toml) | [AutomationBench-AA](https://artificialanalysis.ai/evaluations/automationbench-aa) |  | guardrail-gated objective completion rate | 12 |
| 新增 | [automationbench-aa-v1.0.6](../benchmarks/automationbench-aa-v1.0.6.toml) | [AutomationBench-AA](https://artificialanalysis.ai/evaluations/automationbench-aa) | 1.0.6 | AutomationBench-AA Score | 9 |
| 归档恢复 | [automationbench-v1.0.6](../benchmarks/automationbench-v1.0.6.toml) | [AutomationBench](https://zapier.com/benchmarks) | 1.0.6 | task_completed_correctly | 86 |
| 新增 | [automationbench-v1.0.6-pass1](../benchmarks/automationbench-v1.0.6-pass1.toml) | [AutomationBench](https://github.com/zapier/AutomationBench) | 1.0.6 | pass@1 | 2 |
| 新增 | [babyvision](../benchmarks/babyvision.toml) | [BabyVision](https://arxiv.org/abs/2601.06521) |  | accuracy | 1 |
| 新增 | [benchcad-v2.1](../benchmarks/benchcad-v2.1.toml) | [BenchCAD](https://benchcad.com/) | 2.1 | score (0–1) | 10 |
| 新增 | [biomysterybench](../benchmarks/biomysterybench.toml) | [BioMysteryBench](https://www.vals.ai/benchmarks/biomysterybench) |  | accuracy | 4 |
| 新增 | [browsecomp](../benchmarks/browsecomp.toml) | [BrowseComp](https://openai.com/index/browsecomp/) |  | accuracy | 17 |
| 新增 | [c-eval](../benchmarks/c-eval.toml) | [C-Eval](https://arxiv.org/abs/2305.08322) |  | EM | 1 |
| 新增 | [c-simpleqa-correct](../benchmarks/c-simpleqa-correct.toml) | [C-SimpleQA](https://arxiv.org/abs/2411.07140) |  | Correct | 1 |
| 归档恢复 | [chartography](../benchmarks/chartography.toml) | [Chartography](https://surgehq.ai/benchmarks/chartography) |  | accuracy (mean; Pass@1) | 45 |
| 新增 | [chartography-accuracy](../benchmarks/chartography-accuracy.toml) | [Chartography](https://surgehq.ai/benchmarks/chartography) |  | accuracy | 4 |
| 新增 | [chartography-pass1](../benchmarks/chartography-pass1.toml) | [Chartography](https://surgehq.ai/benchmarks/chartography) |  | pass@1 | 3 |
| 新增 | [charxiv-reasoning](../benchmarks/charxiv-reasoning.toml) | [CharXiv Reasoning](https://arxiv.org/abs/2406.18521) |  | accuracy | 11 |
| 新增 | [charxiv-reasoning-pass1](../benchmarks/charxiv-reasoning-pass1.toml) | [CharXiv Reasoning](https://arxiv.org/abs/2406.18521) |  | pass@1 | 1 |
| 新增 | [chinese-simpleqa](../benchmarks/chinese-simpleqa.toml) | [Chinese SimpleQA](https://arxiv.org/abs/2411.07140) |  | pass@1 | 2 |
| 新增 | [cluewsc](../benchmarks/cluewsc.toml) | [CLUEWSC](https://github.com/CLUEbenchmark/CLUE) |  | EM | 1 |
| 新增 | [code-migration-v1.1](../benchmarks/code-migration-v1.1.toml) | [Code Migration v1.1](https://www.vals.ai/benchmarks/code-migration-v1-1) | 1.1 | hidden-test pass rate | 2 |
| 新增 | [codeforces-percentile](../benchmarks/codeforces-percentile.toml) | [Codeforces](https://arxiv.org/pdf/2501.12948v2#page=41) |  | percentile | 1 |
| 新增 | [codeforces-rating](../benchmarks/codeforces-rating.toml) | [Codeforces](https://arxiv.org/pdf/2501.12948v2#page=41) |  | rating | 6 |
| 新增 | [critpt-v2-full](../benchmarks/critpt-v2-full.toml) | [CritPt](https://artificialanalysis.ai/evaluations/critpt-v2) | 2 | accuracy | 1 |
| 新增 | [critpt-v2-hard](../benchmarks/critpt-v2-hard.toml) | [CritPt v2 (Hard Subset)](https://artificialanalysis.ai/evaluations/critpt-v2?critpt-subset=hard) | 2 | accuracy | 18 |
| 新增 | [critpt-v2-hard-pass1](../benchmarks/critpt-v2-hard-pass1.toml) | [CritPt](https://artificialanalysis.ai/evaluations/critpt-v2?critpt-subset=hard) | 2 | pass@1 | 1 |
| 新增 | [cursorbench-v3.2.0](../benchmarks/cursorbench-v3.2.0.toml) | [CursorBench](https://cursor.com/en-US/cursorbench) | 3.2.0 | score | 1 |
| 新增 | [cursorbench-v4.0](../benchmarks/cursorbench-v4.0.toml) | [CursorBench](https://cursor.com/en-US/cursorbench) | 4.0 | score | 4 |
| 新增 | [cursorbench-v4.1](../benchmarks/cursorbench-v4.1.toml) | [CursorBench](https://cursor.com/en-US/cursorbench) | 4.1 | score | 1 |
| 新增 | [deepsearchqa](../benchmarks/deepsearchqa.toml) | [DeepSearchQA](https://huggingface.co/datasets/google/deepsearchqa) |  | F1 | 5 |
| 归档恢复 | [deepswe-v1.1](../benchmarks/deepswe-v1.1.toml) | [DeepSWE](https://deepswe.datacurve.ai/) | 1.1 | pass@1 | 102 |
| 新增 | [deepswe-v1.1-resolved](../benchmarks/deepswe-v1.1-resolved.toml) | [DeepSWE](https://deepswe.datacurve.ai/blog/deepswe-v1-1) | 1.1 | resolve rate | 16 |
| 新增 | [drop](../benchmarks/drop.toml) | [DROP](https://arxiv.org/abs/1903.00161) |  | F1 | 2 |
| 新增 | [emb-v1.1](../benchmarks/emb-v1.1.toml) | [EMB v1.1](https://www.vals.ai/benchmarks/emb-v1-1) | 1.1 | modeling score | 4 |
| 新增 | [enterpriseops-gym-aa](../benchmarks/enterpriseops-gym-aa.toml) | [EnterpriseOps-Gym-AA](https://artificialanalysis.ai/methodology/intelligence-benchmarking) |  | strict pass@1 success rate | 1 |
| 新增 | [finance-agent-v2.1](../benchmarks/finance-agent-v2.1.toml) | [Finance Agent v2.1](https://www.vals.ai/benchmarks/fabv2-1) | 2.1 | partial credit | 6 |
| 新增 | [frames](../benchmarks/frames.toml) | [FRAMES](https://arxiv.org/abs/2409.12941) |  | accuracy | 1 |
| 新增 | [frontiercode-v2](../benchmarks/frontiercode-v2.toml) | [FrontierCode](https://cognition.com/frontiercode) | 2.0 | weighted rubric score | 20 |
| 新增 | [frontiermath](../benchmarks/frontiermath.toml) | [FrontierMath](https://arxiv.org/abs/2411.04872) |  | accuracy | 8 |
| 新增 | [frontiermath-v2-tier-1-3](../benchmarks/frontiermath-v2-tier-1-3.toml) | [FrontierMath](https://epoch.ai/frontiermath) | v2 | accuracy | 3 |
| 新增 | [frontiermath-v2-tier-4](../benchmarks/frontiermath-v2-tier-4.toml) | [FrontierMath](https://epoch.ai/frontiermath) | v2 | accuracy | 1 |
| 新增 | [gdm-mrcr-v2](../benchmarks/gdm-mrcr-v2.toml) | [GDM-MRCR](https://github.com/google-deepmind/eval_hub/blob/master/eval_hub/mrcr_v2/README.md) | v2 | accuracy | 5 |
| 新增 | [gdp-pdf-aa](../benchmarks/gdp-pdf-aa.toml) | [GDP.pdf](https://artificialanalysis.ai/evaluations/gdp-pdf) |  | all-pass rate | 20 |
| 新增 | [gdpval](../benchmarks/gdpval.toml) | [GDPval](https://openai.com/index/gdpval/) |  | wins or ties | 6 |
| 新增 | [gdpval-aa-v2](../benchmarks/gdpval-aa-v2.toml) | [GDPval-AA](https://artificialanalysis.ai/evaluations/gdpval-aa) | 2 | Elo | 12 |
| 归档恢复 | [gdpval-aa-v2.1](../benchmarks/gdpval-aa-v2.1.toml) | [GDPval-AA](https://artificialanalysis.ai/evaluations/gdpval-aa) | 2.1 | Elo rating | 76 |
| 新增 | [gdpval-v2](../benchmarks/gdpval-v2.toml) | [GDPval](https://openai.com/index/introducing-gpt-6-2-astra-sol/) | 2 | task score (%) | 2 |
| 新增 | [gpqa](../benchmarks/gpqa.toml) | [GPQA](https://arxiv.org/abs/2311.12022) |  | accuracy | 2 |
| 新增 | [gpqa-diamond](../benchmarks/gpqa-diamond.toml) | [GPQA Diamond](https://arxiv.org/abs/2311.12022) |  | accuracy | 18 |
| 新增 | [gpqa-diamond-pass1](../benchmarks/gpqa-diamond-pass1.toml) | [GPQA Diamond](https://arxiv.org/abs/2311.12022) |  | pass@1 | 6 |
| 新增 | [graphwalks](../benchmarks/graphwalks.toml) | [GraphWalks](https://openai.com/index/gpt-4-1/) |  | F1 | 8 |
| 新增 | [harvey-lab-aa-v1.1](../benchmarks/harvey-lab-aa-v1.1.toml) | [Harvey LAB-AA](https://artificialanalysis.ai/evaluations/harvey-lab-aa) | 1.1 | hallucination-gated all-pass rate | 11 |
| 新增 | [healthbench](../benchmarks/healthbench.toml) | [HealthBench](https://arxiv.org/abs/2505.08775) |  | score | 3 |
| 新增 | [healthbench-professional](../benchmarks/healthbench-professional.toml) | [HealthBench Professional](https://arxiv.org/abs/2604.27470) |  | length-normalized weighted rubric score | 2 |
| 新增 | [hlab-vals-v1.1](../benchmarks/hlab-vals-v1.1.toml) | [HLAB-Vals-1.1](https://www.vals.ai/benchmarks/hlab) | 1.1 | all-pass rate | 6 |
| 新增 | [hle-diamond](../benchmarks/hle-diamond.toml) | [HLE-Diamond](https://artificialanalysis.ai/evaluations/hle-diamond) |  | accuracy | 44 |
| 新增 | [hle-pass1](../benchmarks/hle-pass1.toml) | [Humanity's Last Exam](https://lastexam.ai/) |  | pass@1 | 9 |
| 新增 | [hle-verified](../benchmarks/hle-verified.toml) | [HLE-Verified](https://arxiv.org/abs/2602.13964) |  | accuracy | 1 |
| 新增 | [humaneval](../benchmarks/humaneval.toml) | [HumanEval](https://arxiv.org/abs/2107.03374) |  | functional correctness | 1 |
| 归档恢复 | [humanitys-last-exam](../benchmarks/humanitys-last-exam.toml) | [Humanity's Last Exam](https://lastexam.ai/) |  | accuracy | 199 |
| 新增 | [ifbench](../benchmarks/ifbench.toml) | [IFBench](https://github.com/allenai/IFBench) |  | accuracy | 3 |
| 新增 | [ifeval](../benchmarks/ifeval.toml) | [IFEval](https://arxiv.org/abs/2311.07911) |  | Prompt Strict | 1 |
| 新增 | [immigration-bench](../benchmarks/immigration-bench.toml) | [Immigration Bench](https://www.vals.ai/benchmarks/immigration) |  | average answer accuracy | 1 |
| 新增 | [jobbench](../benchmarks/jobbench.toml) | [JobBench](https://arxiv.org/abs/2605.26329) |  | mean rubric score | 2 |
| 新增 | [lab-bench-figqa](../benchmarks/lab-bench-figqa.toml) | [LAB-Bench FigQA](https://arxiv.org/abs/2407.10362) |  | accuracy | 2 |
| 新增 | [legal-research-bench-v1](../benchmarks/legal-research-bench-v1.toml) | [Legal Research Bench](https://www.vals.ai/benchmarks/legal_research) | 1 | all-pass accuracy | 7 |
| 新增 | [livecodebench](../benchmarks/livecodebench.toml) | [LiveCodeBench](https://arxiv.org/abs/2403.07974) |  | pass@1 | 4 |
| 新增 | [livecodebench-cot](../benchmarks/livecodebench-cot.toml) | [LiveCodeBench](https://arxiv.org/pdf/2501.12948v2#page=41) |  | Pass@1-COT | 1 |
| 新增 | [livecodebench-v6-avg3](../benchmarks/livecodebench-v6-avg3.toml) | [LiveCodeBench V6](https://github.com/LiveCodeBench/LiveCodeBench) |  | Avg@3 | 2 |
| 新增 | [livecodebench-v6-pass1](../benchmarks/livecodebench-v6-pass1.toml) | [LiveCodeBench](https://github.com/LiveCodeBench/LiveCodeBench) | v6 | pass@1 | 1 |
| 新增 | [longbench-v2](../benchmarks/longbench-v2.toml) | [LongBench](https://github.com/THUDM/LongBench) | 2 | score | 1 |
| 新增 | [lvbench-pass1](../benchmarks/lvbench-pass1.toml) | [LVBench](https://arxiv.org/abs/2406.08035) |  | pass@1 | 3 |
| 新增 | [math](../benchmarks/math.toml) | [MATH](https://arxiv.org/abs/2103.03874) |  | accuracy | 1 |
| 更新 | [math-500](../benchmarks/math-500.toml) | [MATH-500](https://github.com/openai/prm800k) |  | pass@1 | 3 |
| 新增 | [matharena-apex](../benchmarks/matharena-apex.toml) | [MathArena Apex](https://matharena.ai/apex/) |  | pass@1 | 3 |
| 新增 | [matharena-apex-shortlist](../benchmarks/matharena-apex-shortlist.toml) | [MathArena Apex Shortlist](https://matharena.ai/?comp=apex--shortlist_2025) |  | pass@1 | 2 |
| 新增 | [mathvision](../benchmarks/mathvision.toml) | [MATH-Vision](https://arxiv.org/abs/2402.14804) |  | score | 4 |
| 新增 | [mcp-atlas](../benchmarks/mcp-atlas.toml) | [MCP Atlas](https://labs.scale.com/leaderboard/mcp_atlas) |  | success rate | 9 |
| 更新 | [mgsm](../benchmarks/mgsm.toml) | [MGSM](https://github.com/google-research/url-nlp/tree/main/mgsm) |  | accuracy | 1 |
| 新增 | [mmlu](../benchmarks/mmlu.toml) | [MMLU](https://arxiv.org/abs/2009.03300) |  | accuracy | 2 |
| 新增 | [mmlu-pro](../benchmarks/mmlu-pro.toml) | [MMLU-Pro](https://arxiv.org/abs/2406.01574) |  | accuracy | 1 |
| 新增 | [mmlu-pro-em](../benchmarks/mmlu-pro-em.toml) | [MMLU-Pro](https://arxiv.org/abs/2406.01574) |  | EM | 3 |
| 新增 | [mmlu-redux](../benchmarks/mmlu-redux.toml) | [MMLU-Redux](https://arxiv.org/abs/2406.04127) |  | EM | 1 |
| 新增 | [mmmlu](../benchmarks/mmmlu.toml) | [MMMLU](https://huggingface.co/datasets/openai/MMMLU) |  | accuracy | 0 |
| 新增 | [mmmu](../benchmarks/mmmu.toml) | [MMMU](https://arxiv.org/abs/2311.16502) |  | accuracy | 0 |
| 新增 | [mmmu-pro](../benchmarks/mmmu-pro.toml) | [MMMU-Pro](https://arxiv.org/abs/2409.02813) |  | accuracy | 11 |
| 更新 | [modeldial-coding](../benchmarks/modeldial-coding.toml) | [ModelDial Coding](https://modeldial.com/leaderboard/coding) | V3 | overall score | 125 |
| 更新 | [modeldial-writing](../benchmarks/modeldial-writing.toml) | [ModelDial Writing](https://modeldial.com/leaderboard/writing) |  | overall score | 47 |
| 新增 | [nl2repo-bench](../benchmarks/nl2repo-bench.toml) | [NL2Repo-Bench](https://proceedings.mlr.press/v306/ding26j.html) |  | average test pass rate | 0 |
| 新增 | [omnidocbench-v1.5](../benchmarks/omnidocbench-v1.5.toml) | [OmniDocBench](https://github.com/opendatalab/OmniDocBench) | 1.5 | overall | 0 |
| 新增 | [omnidocbench-v1.5-edit-distance](../benchmarks/omnidocbench-v1.5-edit-distance.toml) | [OmniDocBench](https://github.com/opendatalab/OmniDocBench) | 1.5 | overall edit distance | 2 |
| 新增 | [openai-mrcr-v2](../benchmarks/openai-mrcr-v2.toml) | [OpenAI MRCR](https://huggingface.co/datasets/openai/mrcr) | v2 | Mean Match Ratio | 4 |
| 更新 | [openrca](../benchmarks/openrca.toml) | [OpenRCA](https://github.com/microsoft/OpenRCA) |  | accuracy | 4 |
| 新增 | [osworld-v2-binary](../benchmarks/osworld-v2-binary.toml) | [OSWorld](https://github.com/xlang-ai/OSWorld-V2) | 2.0 | binary completion rate | 3 |
| 新增 | [osworld-v2-partial](../benchmarks/osworld-v2-partial.toml) | [OSWorld](https://github.com/xlang-ai/OSWorld-V2) | 2.0 | partial score | 6 |
| 归档恢复 | [osworld-v2.1](../benchmarks/osworld-v2.1.toml) | [OSWorld](https://github.com/xlang-ai/OSWorld-V2) | osworld-v2.1 | binary task completion rate | 6 |
| 新增 | [osworld-v2.1-partial](../benchmarks/osworld-v2.1-partial.toml) | [OSWorld](https://github.com/xlang-ai/OSWorld-V2) | osworld-v2.1 | mean partial score | 12 |
| 新增 | [osworld-verified](../benchmarks/osworld-verified.toml) | [OSWorld-Verified](https://os-world.github.io/) |  | success rate | 16 |
| 新增 | [paperbench](../benchmarks/paperbench.toml) | [PaperBench](https://openai.com/index/paperbench/) |  | score | 1 |
| 新增 | [programbench](../benchmarks/programbench.toml) | [ProgramBench](https://www.vals.ai/benchmarks/programbench) |  | fully resolved rate | 2 |
| 新增 | [programbench-almost](../benchmarks/programbench-almost.toml) | [ProgramBench](https://www.vals.ai/benchmarks/programbench) |  | share of rollouts passing at least 95% of tests | 2 |
| 新增 | [proofbench-v1.1](../benchmarks/proofbench-v1.1.toml) | [ProofBench v1.1](https://www.vals.ai/benchmarks/proof_bench) | 1.1 | proof success rate | 1 |
| 新增 | [realworldqa](../benchmarks/realworldqa.toml) | [RealWorldQA](https://huggingface.co/datasets/xai-org/RealworldQA) |  | score | 2 |
| 新增 | [scicode](../benchmarks/scicode.toml) | [SciCode](https://arxiv.org/abs/2407.13168) |  | percent correct | 27 |
| 新增 | [screenspot-pro](../benchmarks/screenspot-pro.toml) | [ScreenSpot-Pro](https://arxiv.org/abs/2504.07981) |  | accuracy | 1 |
| 新增 | [simpleqa](../benchmarks/simpleqa.toml) | [SimpleQA](https://arxiv.org/abs/2411.04368) |  | Correct | 1 |
| 新增 | [simpleqa-verified](../benchmarks/simpleqa-verified.toml) | [SimpleQA Verified](https://arxiv.org/abs/2509.07968) |  | pass@1 | 2 |
| 新增 | [swe-atlas-qna](../benchmarks/swe-atlas-qna.toml) | [SWE-Atlas Codebase QnA](https://labs.scale.com/leaderboard/sweatlas-qna) |  | score | 12 |
| 新增 | [swe-atlas-qna-pass1](../benchmarks/swe-atlas-qna-pass1.toml) | [SWE-Atlas Codebase QnA](https://artificialanalysis.ai/methodology/coding-agents-benchmarking) |  | pass@1 | 16 |
| 新增 | [swe-atlas-refactoring](../benchmarks/swe-atlas-refactoring.toml) | [SWE-Atlas Refactoring](https://labs.scale.com/leaderboard/sweatlas-refactoring) |  | score | 11 |
| 新增 | [swe-atlas-tw](../benchmarks/swe-atlas-tw.toml) | [SWE-Atlas Test Writing](https://labs.scale.com/leaderboard/sweatlas-tw) |  | score | 12 |
| 新增 | [swe-bench-multilingual](../benchmarks/swe-bench-multilingual.toml) | [SWE-bench Multilingual](https://www.swebench.com/multilingual.html) |  | resolved | 13 |
| 新增 | [swe-bench-multimodal](../benchmarks/swe-bench-multimodal.toml) | [SWE-bench Multimodal](https://arxiv.org/abs/2410.03859) |  | task resolution rate | 2 |
| 新增 | [swe-bench-pro](../benchmarks/swe-bench-pro.toml) | [SWE-bench Pro](https://labs.scale.com/leaderboard/swe_bench_pro_public) |  | resolve rate | 48 |
| 新增 | [swe-bench-pro-hard-aa](../benchmarks/swe-bench-pro-hard-aa.toml) | [SWE-Bench Pro](https://artificialanalysis.ai/methodology/coding-agents-benchmarking) |  | pass@1 | 14 |
| 归档恢复 | [swe-bench-pro-v2](../benchmarks/swe-bench-pro-v2.toml) | [SWE-bench Pro](https://huggingface.co/datasets/ScaleAI/SWE-bench_Pro) | 2.0.0 | task resolution rate | 18 |
| 新增 | [swe-bench-pro-v2-hard](../benchmarks/swe-bench-pro-v2-hard.toml) | [SWE-bench Pro](https://huggingface.co/datasets/ScaleAI/SWE-bench_Pro) | 2.0.0 | task resolution rate | 1 |
| 新增 | [swe-bench-verified](../benchmarks/swe-bench-verified.toml) | [SWE-bench Verified](https://openai.com/index/introducing-swe-bench-verified/) |  | resolved | 43 |
| 新增 | [swe-bench-verified-avg3](../benchmarks/swe-bench-verified-avg3.toml) | [SWE-bench Verified](https://openai.com/index/introducing-swe-bench-verified/) |  | Avg@3 | 2 |
| 新增 | [tau2-telecom](../benchmarks/tau2-telecom.toml) | [τ²-Bench Telecom](https://arxiv.org/abs/2506.07982) |  | success rate | 3 |
| 新增 | [tax-agent-bench](../benchmarks/tax-agent-bench.toml) | [Tax Agent Bench](https://www.vals.ai/benchmarks/tax_agent_bench) |  | citation-adjusted all-pass accuracy | 6 |
| 新增 | [terminal-bench-hard](../benchmarks/terminal-bench-hard.toml) | [Terminal-Bench Hard](https://artificialanalysis.ai/evaluations/terminalbench-hard) |  | success rate | 22 |
| 归档恢复 | [terminal-bench-science-v0.1](../benchmarks/terminal-bench-science-v0.1.toml) | [Terminal-Bench-Science](https://www.tbench.ai/news/terminal-bench-science-0-1) | 0.1.0 | task resolution rate | 71 |
| 新增 | [terminal-bench-science-v0.1-accuracy](../benchmarks/terminal-bench-science-v0.1-accuracy.toml) | [Terminal-Bench-Science](https://www.tbench.ai/news/terminal-bench-science-0-1) | 0.1.0 | accuracy | 14 |
| 新增 | [terminal-bench-science-v0.1-pass1](../benchmarks/terminal-bench-science-v0.1-pass1.toml) | [Terminal-Bench-Science](https://www.tbench.ai/news/terminal-bench-science-0-1) | 0.1.0 | pass@1 | 8 |
| 新增 | [terminal-bench-v2.0](../benchmarks/terminal-bench-v2.0.toml) | [Terminal-Bench](https://www.tbench.ai/leaderboard/terminal-bench/2.0) | 2.0 | success rate | 8 |
| 新增 | [terminal-bench-v2.0-accuracy](../benchmarks/terminal-bench-v2.0-accuracy.toml) | [Terminal-Bench](https://www.tbench.ai/leaderboard/terminal-bench/2.0) | 2.0 | accuracy | 4 |
| 新增 | [terminal-bench-v2.1](../benchmarks/terminal-bench-v2.1.toml) | [Terminal-Bench](https://www.tbench.ai/leaderboard/terminal-bench/2.1) | 2.1 | success rate | 21 |
| 新增 | [terminal-bench-v2.1-accuracy](../benchmarks/terminal-bench-v2.1-accuracy.toml) | [Terminal-Bench](https://www.tbench.ai/leaderboard/terminal-bench/2.1) | 2.1 | accuracy | 5 |
| 新增 | [terminal-bench-v2.1-pass1](../benchmarks/terminal-bench-v2.1-pass1.toml) | [Terminal-Bench](https://www.tbench.ai/leaderboard/terminal-bench/2.1) | 2.1 | pass@1 | 28 |
| 新增 | [terminal-bench-v3.0-pass1](../benchmarks/terminal-bench-v3.0-pass1.toml) | [Terminal-Bench](https://www.tbench.ai/leaderboard/terminal-bench/3.0) | 3.0 | pass@1 | 1 |
| 归档恢复 | [terminal-bench-v4](../benchmarks/terminal-bench-v4.toml) | [Terminal-Bench](https://www.tbench.ai/) | 4.0.0 | task resolution rate | 149 |
| 新增 | [terminal-bench-v4.0.0-accuracy](../benchmarks/terminal-bench-v4.0.0-accuracy.toml) | [Terminal-Bench](https://www.tbench.ai/leaderboard/terminal-bench/4.0) | 4.0.0 | accuracy | 8 |
| 新增 | [terminal-bench-v4.0.0-pass1](../benchmarks/terminal-bench-v4.0.0-pass1.toml) | [Terminal-Bench](https://www.tbench.ai/leaderboard/terminal-bench/4.0) | 4.0.0 | pass@1 | 10 |
| 更新 | [terminal-bench-v4.1](../benchmarks/terminal-bench-v4.1.toml) | [Terminal-Bench](https://www.tbench.ai/leaderboard/terminal-bench/4.1) | 4.1.0 | task resolution rate | 75 |
| 新增 | [toolathlon](../benchmarks/toolathlon.toml) | [Toolathlon](https://github.com/hkust-nlp/Toolathlon) |  | success rate | 6 |
| 新增 | [toolathlon-pass1](../benchmarks/toolathlon-pass1.toml) | [Toolathlon](https://github.com/hkust-nlp/Toolathlon) |  | pass@1 | 2 |
| 新增 | [toolathlon-verified](../benchmarks/toolathlon-verified.toml) | [Toolathlon-Verified](https://github.com/hkust-nlp/Toolathlon) |  | success rate | 1 |
| 新增 | [toolathlon-verified-pass1](../benchmarks/toolathlon-verified-pass1.toml) | [Toolathlon-Verified](https://github.com/hkust-nlp/Toolathlon) |  | pass@1 | 3 |
| 新增 | [vals-finance-index-v1](../benchmarks/vals-finance-index-v1.toml) | [Vals Finance Index](https://www.vals.ai/benchmarks/finance_index) | 1 | performance score | 5 |
| 新增 | [vals-index-v2.2](../benchmarks/vals-index-v2.2.toml) | [Vals Index](https://www.vals.ai/benchmarks/vals_index) | 2.2 | performance score | 42 |
| 更新 | [vals-index-v2.3](../benchmarks/vals-index-v2.3.toml) | [Vals Index](https://www.vals.ai/benchmarks/vals_index) | 2.3 | performance score | 50 |
| 新增 | [vals-legal-index-v1](../benchmarks/vals-legal-index-v1.toml) | [Vals Legal Index](https://www.vals.ai/benchmarks/legal_index) | 1 | performance score | 6 |
| 新增 | [vals-science-index-v1](../benchmarks/vals-science-index-v1.toml) | [Vals Science Index](https://www.vals.ai/benchmarks/science_index) | 1.0 | performance score | 4 |
| 新增 | [vending-bench-v2](../benchmarks/vending-bench-v2.toml) | [Vending-Bench](https://andonlabs.com/evals/vending-bench-2) | 2 | bank balance (USD) | 2 |
| 新增 | [vibe-code-bench-1-100-v1.1](../benchmarks/vibe-code-bench-1-100-v1.1.toml) | [Vibe Code Bench 1-100 v1.1](https://www.vals.ai/benchmarks/vcb-1-100-v1-1) | 1.1 | mean consecutive passing iteration percentage | 2 |
| 新增 | [vibe-code-bench-v1.1](../benchmarks/vibe-code-bench-v1.1.toml) | [Vibe Code Bench v1.1](https://www.vals.ai/benchmarks/vibe-code) | 1.1 | test pass rate | 4 |
| 新增 | [video-mme](../benchmarks/video-mme.toml) | [Video-MME](https://arxiv.org/abs/2405.21075) |  | score | 1 |
| 新增 | [webarena-avg5](../benchmarks/webarena-avg5.toml) | [WebArena](https://arxiv.org/abs/2307.13854) |  | Average@5 | 1 |
| 新增 | [wide-search](../benchmarks/wide-search.toml) | [WideSearch](https://arxiv.org/abs/2508.07999) |  | average item F1 | 1 |
| 新增 | [zerobench](../benchmarks/zerobench.toml) | [ZeroBench](https://arxiv.org/abs/2502.09696) |  | pass@5 | 6 |

## 未分类续查清单

按覆盖模型数优先。以下原因根据记录和当前映射归纳，未逐项完成全部长尾来源的联网核验。原名链接指向一条原始报告线索。全部链接、条件与各组数量可用 benchmark 模式加 --json 复查。39 个全部缺指标的名称与未标版本的编码智能体指数已设置本地七天重试，另 212 项留在下一批。

| 原名 | 模型 | 成绩 | 条件组 | 已有部分匹配 | 续查方向 |
| --- | ---: | ---: | ---: | --- | --- |
| [AutomationBench](https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B) | 16 | 18 | 17 | 是 | 核对版本、指标、单位或子集、缺指标、需查计分口径 |
| [DeepSWE](https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B) | 15 | 24 | 23 | 是 | 核对版本、指标、单位或子集、缺指标、需查计分口径 |
| [Terminal-Bench](https://huggingface.co/Qwen/Qwen3.8-27B) | 15 | 20 | 20 | 是 | 核对版本、指标、单位或子集、缺指标、需查计分口径 |
| [FrontierCode](https://www.anthropic.com/claude-fable-and-mythos-5-2) | 13 | 13 | 12 | 是 | 核对版本、指标、单位或子集、缺指标、需查计分口径 |
| [Agents' Last Exam](https://huggingface.co/Qwen/Qwen3.8-27B) | 12 | 23 | 21 | 是 | 核对版本、指标、单位或子集、缺指标、需查计分口径 |
| [Chartography](https://surgehq.ai/benchmarks/chartography) | 11 | 11 | 11 | 是 | 核对版本、指标、单位或子集、缺指标、需查计分口径 |
| [Humanity's Last Exam](https://huggingface.co/Qwen/Qwen3.6-35B-A3B/raw/main/README.md) | 11 | 18 | 18 | 是 | 核对版本、指标、单位或子集、缺指标、需查计分口径 |
| [Artificial Analysis Coding Agent Index](https://artificialanalysis.ai/agents/coding-agents) | 9 | 15 | 10 | 是 | 需查历史版本，不能套用现版 |
| [Terminal-Bench-Science](https://www.anthropic.com/claude-fable-and-mythos-5-2) | 9 | 9 | 9 | 是 | 核对版本、指标、单位或子集、缺指标、需查计分口径 |
| [JobBench](https://huggingface.co/Qwen/Qwen3.8-27B) | 8 | 12 | 11 | 是 | 核对版本、指标、单位或子集、缺指标、需查计分口径 |
| [MCP Atlas](https://www.anthropic.com/claude-opus-4-6-system-card#page=29) | 8 | 10 | 9 | 是 | 核对版本、指标、单位或子集、缺指标、需查计分口径 |
| [NL2Repo](https://qwen.ai/blog?id=qwen3.7) | 8 | 15 | 15 | 否 | 核对版本、指标、单位或子集、缺指标、需查计分口径 |
| [CyberGym](https://www.anthropic.com/claude-opus-4-6-system-card#page=29) | 7 | 9 | 9 | 否 | 待核验身份与方法、需查计分口径 |
| [Finance Agent](https://www.vals.ai/models/alibaba_qwen4-max) | 7 | 8 | 7 | 否 | 待核验身份与方法 |
| [GPQA Diamond](https://huggingface.co/Qwen/Qwen3.8-27B) | 7 | 9 | 8 | 是 | 核对版本、指标、单位或子集、缺指标、需查计分口径 |
| [GDPval-AA](https://www.anthropic.com/news/claude-fable-5-mythos-5) | 6 | 7 | 7 | 是 | 核对版本、指标、单位或子集 |
| [ProgramBench](https://mp.weixin.qq.com/s/pJUt0xwD6H-WMyzd8TjZaQ) | 6 | 9 | 9 | 是 | 核对版本、指标、单位或子集、缺指标、需查计分口径 |
| [SWE-Bench Pro](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) | 6 | 9 | 9 | 是 | 核对版本、指标、单位或子集、缺指标、需查计分口径 |
| [SciCode](https://qwen.ai/blog?id=qwen3.7) | 6 | 6 | 5 | 是 | 核对版本、指标、单位或子集、缺指标、需查计分口径 |
| [BrowseComp](https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash) | 5 | 5 | 5 | 是 | 核对版本、指标、单位或子集、缺指标、需查计分口径 |
| [GDP.pdf](https://artificialanalysis.ai/models/qwen4-max) | 5 | 5 | 4 | 是 | 核对版本、指标、单位或子集、需查计分口径 |
| [OSWorld](https://www.anthropic.com/claude-fable-and-mythos-5-1) | 5 | 7 | 5 | 是 | 核对版本、指标、单位或子集、缺指标 |
| [Toolathlon-Verified](https://api-docs.deepseek.com/updates/) | 5 | 7 | 7 | 是 | 核对版本、指标、单位或子集、缺指标、需查计分口径 |
| [AA-Omniscience](https://artificialanalysis.ai/models/gemini-4-neon) | 4 | 4 | 4 | 是 | 核对版本、指标、单位或子集、缺指标、需查计分口径 |
| [CharXiv Reasoning](https://huggingface.co/Qwen/Qwen3.8-27B) | 4 | 7 | 6 | 是 | 核对版本、指标、单位或子集、缺指标、需查计分口径 |
| [FrontierSWE](https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B) | 4 | 5 | 5 | 否 | 待核验身份与方法、需查计分口径 |
| [Harvey Legal Agent Benchmark](https://blog.google/innovation-and-ai/models-and-research/gemini-models/3-8-flash-and-3-8-flash-cyber/) | 4 | 5 | 4 | 否 | 待核验身份与方法、需查计分口径 |
| [IMOAnswerBench](https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash) | 4 | 4 | 4 | 否 | 待核验身份与方法、需查计分口径 |
| [LiveCodeBench](https://huggingface.co/Qwen/Qwen3.8-27B) | 4 | 5 | 4 | 是 | 核对版本、指标、单位或子集、缺指标、需查计分口径 |
| [MMMU-Pro](https://www.anthropic.com/claude-opus-4-6-system-card#page=35) | 4 | 5 | 5 | 否 | 核对版本、指标、单位或子集、缺指标、需查计分口径 |
| [MRCR](https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B) | 4 | 7 | 7 | 否 | 待核验身份与方法、需查计分口径 |
| [OSWorld-Verified](https://huggingface.co/Qwen/Qwen3.8-27B) | 4 | 5 | 5 | 是 | 核对版本、指标、单位或子集、缺指标、需查计分口径 |
| [SWE-Bench Multilingual](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) | 4 | 4 | 4 | 是 | 核对版本、指标、单位或子集、缺指标、需查计分口径 |
| [SWE-Marathon](https://research.meta.ai/static/muse-wonder-model-card) | 4 | 4 | 4 | 否 | 待核验身份与方法、需查计分口径 |
| [SWE-bench Pro](https://docs.qwencloud.com/developer-guides/getting-started/latest-model) | 4 | 5 | 5 | 是 | 核对版本、指标、单位或子集、缺指标、需查计分口径 |
| [AA-Briefcase](https://www.anthropic.com/claude-fable-and-mythos-5-2) | 3 | 3 | 3 | 是 | 核对版本、指标、单位或子集 |
| [AA-LCR](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16) | 3 | 3 | 3 | 否 | 核对版本、指标、单位或子集、缺指标、需查计分口径 |
| [APEX-Agents](https://mp.weixin.qq.com/s/pJUt0xwD6H-WMyzd8TjZaQ) | 3 | 3 | 3 | 是 | 核对版本、指标、单位或子集、缺指标、需查计分口径 |
| [AutomationBench-AA](https://mp.weixin.qq.com/s/pJUt0xwD6H-WMyzd8TjZaQ) | 3 | 3 | 3 | 是 | 核对版本、指标、单位或子集、缺指标、需查计分口径 |
| [BabyVision](https://huggingface.co/Qwen/Qwen3.8-27B) | 3 | 5 | 5 | 是 | 核对版本、指标、单位或子集、缺指标、需查计分口径 |
| [BioMysteryBench](https://mp.weixin.qq.com/s/pJUt0xwD6H-WMyzd8TjZaQ) | 3 | 4 | 4 | 是 | 核对版本、指标、单位或子集、缺指标、需查计分口径 |
| [DSBench-Hard](https://api-docs.deepseek.com/updates/) | 3 | 3 | 3 | 否 | 待核验身份与方法、需查计分口径 |
| [ExploitBench](https://openai.com/index/gpt-6-astra/) | 3 | 5 | 5 | 否 | 待核验身份与方法、需查计分口径 |
| [ExploitGym](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash) | 3 | 6 | 6 | 否 | 待核验身份与方法、需查计分口径 |
| [HMMT](https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash) | 3 | 4 | 4 | 否 | 待核验身份与方法 |
| [MysteryMechanism](https://www.vals.ai/benchmarks/mysterymechanism) | 3 | 4 | 3 | 否 | 待核验身份与方法 |
| [Program Bench](https://huggingface.co/moonshotai/Kimi-K2.7-Code) | 3 | 3 | 3 | 否 | 待核验身份与方法、缺指标、需查计分口径 |
| [SWE Marathon](https://www.kimi.com/blog/kimi-k3) | 3 | 3 | 3 | 否 | 待核验身份与方法 |
| [SWE-sweep](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) | 3 | 4 | 4 | 否 | 待核验身份与方法 |
| [τ3 Banking](https://huggingface.co/reflection/Beam-1.0-501B-A23B) | 3 | 3 | 2 | 否 | 待核验身份与方法、缺指标 |
| [ARC-AGI-3](https://www.anthropic.com/claude-opus-5-system-card) | 2 | 2 | 2 | 否 | 待核验身份与方法 |
| [CTI-REALM](https://console.sakana.ai/models) | 2 | 2 | 1 | 否 | 待核验身份与方法、缺指标 |
| [ClawEval](https://static.stepfun.com/blog/step-3.7-flash/) | 2 | 2 | 2 | 否 | 待核验身份与方法 |
| [CorpusQA](https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash) | 2 | 2 | 2 | 否 | 待核验身份与方法 |
| [CritPt](https://huggingface.co/reflection/Beam-1.0-501B-A23B) | 2 | 2 | 2 | 是 | 核对版本、指标、单位或子集、缺指标 |
| [DSBench-FullStack](https://api-docs.deepseek.com/updates/) | 2 | 2 | 2 | 否 | 待核验身份与方法、需查计分口径 |
| [DeepSearchQA](https://huggingface.co/reflection/Beam-1.0-501B-A23B) | 2 | 2 | 2 | 是 | 核对版本、指标、单位或子集、缺指标、需查计分口径 |
| [EMB v1.1](https://www.vals.ai/_astro/benchmark_view_emb_v1_1.BClPXHvL.json) | 2 | 2 | 2 | 是 | 核对版本、指标、单位或子集 |
| [HLE-Diamond](https://deepmind.google/models/model-cards/gemini-4-hydrogen/) | 2 | 2 | 2 | 是 | 核对版本、指标、单位或子集、缺指标、需查计分口径 |
| [HealthBench Professional](https://mp.weixin.qq.com/s/pJUt0xwD6H-WMyzd8TjZaQ) | 2 | 2 | 2 | 是 | 核对版本、指标、单位或子集、缺指标、需查计分口径 |
| [IFBench](https://huggingface.co/Qwen/Qwen3.8-27B) | 2 | 4 | 4 | 是 | 核对版本、指标、单位或子集、缺指标、需查计分口径 |
| [LiveCodeBench Pro](https://console.sakana.ai/models) | 2 | 2 | 1 | 否 | 待核验身份与方法、缺指标 |
| [Long Context Reasoning](https://console.sakana.ai/models) | 2 | 2 | 1 | 否 | 待核验身份与方法、缺指标 |
| [MKA](https://deepmind.google/models/model-cards/gemini-4-hydrogen/) | 2 | 2 | 2 | 否 | 待核验身份与方法 |
| [MMLU-Pro](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16) | 2 | 2 | 2 | 是 | 核对版本、指标、单位或子集、缺指标、需查计分口径 |
| [MRCRv2](https://console.sakana.ai/models) | 2 | 2 | 1 | 否 | 待核验身份与方法、缺指标 |
| [OmniDocBench](https://huggingface.co/Qwen/Qwen3.8-27B) | 2 | 2 | 2 | 是 | 核对版本、指标、单位或子集、需查计分口径 |
| [PostTrainBench](https://hy.tencent.ai/research/hy4?langVersion=en) | 2 | 3 | 3 | 否 | 待核验身份与方法、需查计分口径 |
| [SEC-Bench Pro](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash) | 2 | 4 | 4 | 否 | 待核验身份与方法、需查计分口径 |
| [SWE Bench Pro](https://console.sakana.ai/models) | 2 | 2 | 1 | 否 | 待核验身份与方法、缺指标 |
| [SWE-Atlas Codebase QnA](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) | 2 | 2 | 2 | 是 | 核对版本、指标、单位或子集、缺指标 |
| [SWE-Bench Verified](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16) | 2 | 2 | 2 | 是 | 核对版本、指标、单位或子集、缺指标 |
| [SkillsBench](https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B) | 2 | 2 | 2 | 否 | 待核验身份与方法 |
| [SpreadsheetBench](https://huggingface.co/inclusionAI/Ling-3.0-flash-Fin) | 2 | 3 | 3 | 否 | 待核验身份与方法、需查计分口径 |
| [Terminal Bench 2.1](https://console.sakana.ai/models) | 2 | 2 | 1 | 否 | 待核验身份与方法、缺指标 |
| [Toolathlon](https://openai.com/index/introducing-gpt-5-4-mini-and-nano/) | 2 | 3 | 2 | 是 | 核对版本、指标、单位或子集、需查计分口径 |
| [Vals Finance Index](https://www.vals.ai/_astro/benchmark_view_finance_index.DyW6srHB.json) | 2 | 2 | 2 | 是 | 核对版本、指标、单位或子集 |
| [Vals Legal Index](https://www.vals.ai/_astro/benchmark_view_legal_index.D3brxS62.json) | 2 | 2 | 2 | 是 | 核对版本、指标、单位或子集 |
| [Vibe Code Bench v1.1](https://www.vals.ai/_astro/benchmark_view_vibe_code_bench.DLGw-pgN.json) | 2 | 2 | 2 | 是 | 核对版本、指标、单位或子集、需查计分口径 |
| [tau3-bench](https://huggingface.co/inclusionAI/Ling-3.0-flash-Fin) | 2 | 2 | 2 | 否 | 待核验身份与方法、需查计分口径 |
| [$OneMillion-Bench](https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [3DArena-Modeling (internal)](https://hy.tencent.ai/research/hy4?langVersion=en) | 1 | 1 | 1 | 否 | 内部评测需发布方证据、需查计分口径 |
| [AIME](https://z.ai/blog/glm-5.2) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [AIME 2025](https://www.anthropic.com/claude-opus-4-6-system-card#page=25) | 1 | 1 | 1 | 否 | 核对版本、指标、单位或子集、缺指标 |
| [AIME 2026](https://huggingface.co/reflection/Beam-1.0-501B-A23B) | 1 | 1 | 1 | 是 | 核对版本、指标、单位或子集、缺指标 |
| [AIME26](https://console.sakana.ai/models?model=sakana-namazu) | 1 | 1 | 1 | 否 | 待核验身份与方法、缺指标 |
| [Agent Arena Index](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [AgentArena](https://mp.weixin.qq.com/s/pJUt0xwD6H-WMyzd8TjZaQ) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [Agentic IF Index](https://research.meta.ai/blog/introducing-muse-spark-1-3) | 1 | 2 | 2 | 否 | 待核验身份与方法、需查计分口径 |
| [Agents' First Exam-IF (internal)](https://hy.tencent.ai/research/hy4?langVersion=en) | 1 | 1 | 1 | 否 | 内部评测需发布方证据、需查计分口径 |
| [Aider Polyglot](https://arxiv.org/pdf/2501.12948v2#page=41) | 1 | 1 | 1 | 是 | 核对版本、指标、单位或子集 |
| [AndroidBench](https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [Apex Bench](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) | 1 | 1 | 1 | 否 | 待核验身份与方法、缺指标 |
| [ApexBench](https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Vision-Exp) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [ArenaHard](https://arxiv.org/pdf/2501.12948v2#page=41) | 1 | 1 | 1 | 否 | 待核验身份与方法、缺指标 |
| [Artificial Analysis Intelligence Index](https://artificialanalysis.ai/articles/north-mini-code-cohere-s-small-coding-focused-moe-model) | 1 | 1 | 1 | 是 | 核对版本、指标、单位或子集 |
| [ArxivMath](https://huggingface.co/tencent/Hy3) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [AudioVideoBench](https://hy.tencent.ai/research/hy4-flash) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [AutoCatBench (internal)](https://hy.tencent.ai/research/hy4?langVersion=en) | 1 | 1 | 1 | 否 | 内部评测需发布方证据、需查计分口径 |
| [BenchCAD](https://openai.com/index/gpt-6-astra/) | 1 | 1 | 1 | 是 | 核对版本、指标、单位或子集 |
| [BioPipelineBench](https://www.anthropic.com/claude-opus-4-6-system-card#page=45) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [BuddyVQA Atlas](https://hy.tencent.ai/research/hy4-flash) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [BuddyVQA Atlas (internal)](https://hy.tencent.ai/research/hy4?langVersion=en) | 1 | 2 | 2 | 否 | 内部评测需发布方证据、需查计分口径 |
| [CL-bench](https://huggingface.co/tencent/Hy3) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [CL-bench-life](https://huggingface.co/tencent/Hy3) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [CMT Benchmark](https://huggingface.co/tencent/Hy3) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [CNMO 2024](https://arxiv.org/pdf/2501.12948v2#page=41) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [CVE Rediscovery](https://www.anthropic.com/claude-fable-and-mythos-5-2) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [CWE-Bench](https://deepmind.google/models/model-cards/gemini-4-neon/) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [Claw-Eval](https://huggingface.co/XiaomiMiMo/MiMo-V2.5) | 1 | 2 | 2 | 否 | 待核验身份与方法、需查计分口径 |
| [Claw-eval](https://huggingface.co/deepreinforce-ai/Ornith-1.0-35B) | 1 | 3 | 3 | 否 | 待核验身份与方法、需查计分口径 |
| [ClawEval-MM](https://huggingface.co/Qwen/Qwen3.8-27B) | 1 | 4 | 4 | 否 | 待核验身份与方法 |
| [CoWorkBench](https://huggingface.co/Qwen/Qwen3.8-27B) | 1 | 3 | 3 | 否 | 待核验身份与方法、需查计分口径 |
| [Code Migration v1.1](https://openai.com/index/introducing-gpt-6-3-astra/) | 1 | 1 | 1 | 是 | 核对版本、指标、单位或子集、缺指标 |
| [CodeArena](https://mp.weixin.qq.com/s/pJUt0xwD6H-WMyzd8TjZaQ) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [ComplexConstraints](https://surgehq.ai/benchmarks/complex-constraints) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [CyScenarioBench](https://www.anthropic.com/claude-fable-and-mythos-5-2) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [DAYJOB: Finance](https://surgehq.ai/benchmarks/dayjob-finance) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [DAYJOB: Healthcare](https://surgehq.ai/benchmarks/dayjob-healthcare) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [DAYJOB: Law](https://surgehq.ai/benchmarks/dayjob-law) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [DAYJOB: Tax](https://surgehq.ai/benchmarks/dayjob-tax) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [DailyOmni](https://huggingface.co/XiaomiMiMo/MiMo-V2.5) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [Data Science (internal)](https://openai.com/index/introducing-gpt-6-3-astra/) | 1 | 1 | 1 | 否 | 内部评测需发布方证据、缺指标 |
| [De novo binder design](https://www.anthropic.com/claude-fable-and-mythos-5-2) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [DeepSearch QA](https://huggingface.co/meta-models/Muse-Glimmer-30B) | 1 | 1 | 1 | 否 | 待核验身份与方法、缺指标 |
| [E-Bench (internal)](https://hy.tencent.ai/research/hy4?langVersion=en) | 1 | 1 | 1 | 否 | 内部评测需发布方证据、需查计分口径 |
| [EEBench](https://x.ai/news/grok-4-7) | 1 | 2 | 2 | 否 | 待核验身份与方法、需查计分口径 |
| [EMB](https://www.vals.ai/models/alibaba_qwen4-max) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [ERQA](https://huggingface.co/Qwen/Qwen3.8-27B) | 1 | 2 | 2 | 否 | 待核验身份与方法、需查计分口径 |
| [Economics Index](https://artificialanalysis.ai/models/gemini-4-neon) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [Engineering Index](https://artificialanalysis.ai/models/gemini-4-neon) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [ExcelFixBench](https://hy.tencent.ai/research/hy4-flash) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [FORTE](https://github.com/meituan-longcat/longcat-2.0) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [FairPoliticsQA](https://console.sakana.ai/models?model=sakana-namazu) | 1 | 1 | 1 | 否 | 待核验身份与方法、缺指标 |
| [FinCRAFT](https://huggingface.co/inclusionAI/Ling-3.0-flash-Fin) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [FinFIRST](https://huggingface.co/inclusionAI/Ling-3.0-flash-Fin) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [FinSearchComp Verified](https://huggingface.co/inclusionAI/Ling-3.0-flash-Fin) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [Finance & Accounting Index](https://artificialanalysis.ai/models/gemini-4-neon) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [FinanceAgent](https://openai.com/index/introducing-gpt-5-5/) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [Foundation Model Bench (internal)](https://hy.tencent.ai/research/hy4?langVersion=en) | 1 | 1 | 1 | 否 | 内部评测需发布方证据、需查计分口径 |
| [Frontier-Bench](https://www.anthropic.com/claude-opus-5-system-card) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [FrontierCode 2.0-AA](https://research.meta.ai/blog/muse-ember) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [FrontierCode-AA](https://artificialanalysis.ai/models/qwen4-max) | 1 | 1 | 1 | 是 | 核对版本、指标、单位或子集 |
| [FrontierScience](https://huggingface.co/tencent/Hy3) | 1 | 2 | 2 | 否 | 待核验身份与方法、需查计分口径 |
| [GDP.PDF](https://blog.google/innovation-and-ai/models-and-research/gemini-models/3-8-flash-and-3-8-flash-cyber/) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [GDP.xlsx](https://surgehq.ai/benchmarks/gdp-xlsx) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [GDPval](https://x.ai/news/grok-4-7) | 1 | 2 | 2 | 是 | 核对版本、指标、单位或子集 |
| [GPQA-Diamond](https://huggingface.co/openpangu/openPangu-2.0-Flash/blob/5b78fc70a06dd27c5c4c5e918c46c49531d357b4/README.md) | 1 | 2 | 2 | 否 | 核对版本、指标、单位或子集 |
| [GameFix Bench (internal)](https://hy.tencent.ai/research/hy4?langVersion=en) | 1 | 1 | 1 | 否 | 内部评测需发布方证据、需查计分口径 |
| [GeneBench](https://openai.com/index/introducing-gpt-5-5/) | 1 | 2 | 1 | 否 | 待核验身份与方法 |
| [Goal2Repo (internal)](https://hy.tencent.ai/research/hy4?langVersion=en) | 1 | 1 | 1 | 否 | 内部评测需发布方证据、需查计分口径 |
| [GraphWalks](https://deepmind.google/models/model-cards/gemini-4-neon/) | 1 | 1 | 1 | 是 | 核对版本、指标、单位或子集 |
| [Graphwalks](https://openai.com/index/introducing-gpt-5-4-mini-and-nano/) | 1 | 4 | 2 | 否 | 核对版本、指标、单位或子集 |
| [HANDBOOK.md Agents](https://surgehq.ai/benchmarks/handbook) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [HLAB-Vals-1.1](https://mp.weixin.qq.com/s/pJUt0xwD6H-WMyzd8TjZaQ) | 1 | 2 | 2 | 是 | 核对版本、指标、单位或子集、缺指标 |
| [HR-Bench](https://huggingface.co/XiaomiMiMo/MiMo-V2.5) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [Harvey Legal Agent Benchmark-AA](https://openai.com/index/introducing-gpt-6-3-astra/) | 1 | 1 | 1 | 否 | 待核验身份与方法、缺指标 |
| [HorizonMath](https://huggingface.co/tencent/Hy3) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [Humanity’s Last Exam](https://console.sakana.ai/models) | 1 | 1 | 1 | 否 | 核对版本、指标、单位或子集、缺指标 |
| [Hy-Backend (internal)](https://hy.tencent.ai/research/hy4?langVersion=en) | 1 | 1 | 1 | 否 | 内部评测需发布方证据、需查计分口径 |
| [Hy-BrowseComp (internal)](https://hy.tencent.ai/research/hy4?langVersion=en) | 1 | 1 | 1 | 否 | 内部评测需发布方证据、需查计分口径 |
| [Hy-CompanyBench (internal)](https://hy.tencent.ai/research/hy4?langVersion=en) | 1 | 1 | 1 | 否 | 内部评测需发布方证据、需查计分口径 |
| [Hy-FrontierMath T5 (internal)](https://hy.tencent.ai/research/hy4?langVersion=en) | 1 | 1 | 1 | 否 | 内部评测需发布方证据、需查计分口径 |
| [Hy-LifeSearch (internal)](https://hy.tencent.ai/research/hy4?langVersion=en) | 1 | 1 | 1 | 否 | 内部评测需发布方证据、需查计分口径 |
| [Hy-SWE Max Verified (internal)](https://hy.tencent.ai/research/hy4?langVersion=en) | 1 | 1 | 1 | 否 | 内部评测需发布方证据、需查计分口径 |
| [IFEval](https://github.com/meituan-longcat/longcat-2.0) | 1 | 1 | 1 | 否 | 核对版本、指标、单位或子集 |
| [IntPhys2](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) | 1 | 1 | 1 | 否 | 待核验身份与方法、缺指标 |
| [JFBench](https://console.sakana.ai/models?model=sakana-namazu) | 1 | 1 | 1 | 否 | 待核验身份与方法、缺指标 |
| [Julius DeepFinance](https://openai.com/index/introducing-gpt-6-3-astra/) | 1 | 1 | 1 | 否 | 待核验身份与方法、缺指标 |
| [Kimi Claw 24/7 Bench](https://huggingface.co/moonshotai/Kimi-K2.7-Code) | 1 | 1 | 1 | 否 | 待核验身份与方法、缺指标 |
| [Kimi Code Bench](https://huggingface.co/moonshotai/Kimi-K2.7-Code) | 1 | 1 | 1 | 否 | 待核验身份与方法、缺指标 |
| [LAB-Bench](https://blog.google/innovation-and-ai/models-and-research/gemini-models/3-8-flash-and-3-8-flash-cyber/) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [LMArena Text-to-Video Arena](https://venturebeat.com/technology/googles-gemini-omni-flash-hits-the-api-turning-enterprise-video-production-into-a-conversation) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [LVBench](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) | 1 | 1 | 1 | 是 | 核对版本、指标、单位或子集、需查计分口径 |
| [Legal Index](https://artificialanalysis.ai/models/gemini-4-neon) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [Legal Research Bench](https://www.vals.ai/models/alibaba_qwen4-max) | 1 | 1 | 1 | 是 | 核对版本、指标、单位或子集 |
| [LiveCodeBench v6](https://console.sakana.ai/models?model=sakana-namazu) | 1 | 1 | 1 | 否 | 待核验身份与方法、缺指标 |
| [LongBench](https://huggingface.co/reflection/Beam-1.0-501B-A23B) | 1 | 1 | 1 | 是 | 核对版本、指标、单位或子集、缺指标 |
| [MCP Mark Verified](https://huggingface.co/moonshotai/Kimi-K2.7-Code) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [MLE-Bench](https://deepmind.google/models/model-cards/gemini-3-5-flash-lite/) | 1 | 2 | 2 | 否 | 待核验身份与方法 |
| [MLS Bench Lite](https://huggingface.co/moonshotai/Kimi-K2.7-Code) | 1 | 1 | 1 | 否 | 待核验身份与方法、缺指标 |
| [MLS-Bench-Lite](https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [MMLU](https://arxiv.org/pdf/2501.12948v2#page=41) | 1 | 1 | 1 | 是 | 核对版本、指标、单位或子集、缺指标 |
| [MMMLU](https://www.anthropic.com/claude-opus-4-6-system-card#page=25) | 1 | 1 | 1 | 否 | 核对版本、指标、单位或子集、缺指标 |
| [MMMU](https://openai.com/index/gpt-4o-mini-advancing-cost-efficient-intelligence/) | 1 | 1 | 1 | 否 | 核对版本、指标、单位或子集、缺指标 |
| [MathArena Apex](https://huggingface.co/tencent/Hy3) | 1 | 1 | 1 | 是 | 核对版本、指标、单位或子集、需查计分口径 |
| [MdCoEditBench](https://hy.tencent.ai/research/hy4-flash) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [MiMo Code Bench](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL) | 1 | 3 | 3 | 否 | 待核验身份与方法、需查计分口径 |
| [MiMo Coding Bench](https://huggingface.co/XiaomiMiMo/MiMo-V2.5) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [MiMo Cyber Bench](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL) | 1 | 3 | 3 | 否 | 待核验身份与方法、需查计分口径 |
| [MiMo VisualCoding](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL) | 1 | 2 | 2 | 否 | 待核验身份与方法、需查计分口径 |
| [OpenAI MRCR](https://openai.com/index/introducing-gpt-5-4-mini-and-nano/) | 1 | 4 | 2 | 是 | 核对版本、指标、单位或子集 |
| [PHYBench](https://huggingface.co/tencent/Hy3) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [PLawBench](https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [PPTCoEditBench](https://hy.tencent.ai/research/hy4-flash) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [PPTFixBench](https://hy.tencent.ai/research/hy4-flash) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [PPTGen-Bench (internal)](https://hy.tencent.ai/research/hy4?langVersion=en) | 1 | 1 | 1 | 否 | 内部评测需发布方证据、需查计分口径 |
| [PPTGenBench](https://hy.tencent.ai/research/hy4-flash) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [PRBench](https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B) | 1 | 2 | 2 | 否 | 待核验身份与方法、需查计分口径 |
| [ParseBench](https://huggingface.co/lightonai/LightOnOCR-3-0.8B) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [PerceptionBench](https://research.meta.ai/blog/muse-ember) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [Personal Superintelligence Index](https://research.meta.ai/blog/muse-ember) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [PinchBench](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [ProofBench (internal)](https://hy.tencent.ai/research/hy4?langVersion=en) | 1 | 1 | 1 | 否 | 内部评测需发布方证据、需查计分口径 |
| [QwenQoderBench](https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [QwenReactBench](https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [QwenSVGBench](https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [QwenSWEBench](https://huggingface.co/Qwen/Qwen3.8-27B) | 1 | 2 | 2 | 否 | 待核验身份与方法 |
| [Real-World Finance](https://www.anthropic.com/claude-opus-4-6-system-card#page=28) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [RecreationBench](https://huggingface.co/Qwen/Qwen3.8-27B) | 1 | 2 | 2 | 否 | 待核验身份与方法、需查计分口径 |
| [Remote Labor Index](https://www.anthropic.com/claude-fable-and-mythos-5-2) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [Riemann-bench](https://surgehq.ai/benchmarks/riemann-bench) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [RoboDojo Sim](https://www.anthropic.com/claude-fable-and-mythos-5-2) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [SEC-bench Pro](https://deepmind.google/models/model-cards/gemini-4-neon/) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [SRE-Bench](https://openai.com/index/gpt-6-astra/) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [SWE-MM](https://huggingface.co/Qwen/Qwen3.8-27B) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [SimpleQA](https://github.com/openai/simple-evals) | 1 | 1 | 1 | 是 | 核对版本、指标、单位或子集、缺指标 |
| [SimpleVQA](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) | 1 | 1 | 1 | 否 | 待核验身份与方法、缺指标 |
| [Strategy & Ops Index](https://artificialanalysis.ai/models/gemini-4-neon) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [SuperChem](https://huggingface.co/tencent/Hy3) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [THU-ResearchMath](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) | 1 | 1 | 1 | 否 | 待核验身份与方法、缺指标 |
| [Tag-bench (internal)](https://hy.tencent.ai/research/hy4?langVersion=en) | 1 | 1 | 1 | 否 | 内部评测需发布方证据、需查计分口径 |
| [Tax Agent Bench](https://www.vals.ai/models/alibaba_qwen4-max) | 1 | 1 | 1 | 是 | 核对版本、指标、单位或子集 |
| [TenureTrail (internal)](https://hy.tencent.ai/research/hy4?langVersion=en) | 1 | 1 | 1 | 否 | 内部评测需发布方证据、需查计分口径 |
| [Terminal Bench 2.0](https://huggingface.co/zai-org/GLM-4.7) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [Terminal-Bench 2.1](https://huggingface.co/deepreinforce-ai/Ornith-1.0-35B) | 1 | 6 | 6 | 否 | 待核验身份与方法、需查计分口径 |
| [Tool-Decathlon](https://z.ai/blog/glm-5.2) | 1 | 1 | 1 | 否 | 核对版本、指标、单位或子集、需查计分口径 |
| [Translation](https://console.sakana.ai/models?model=sakana-namazu) | 1 | 1 | 1 | 否 | 待核验身份与方法、缺指标 |
| [USAMO](https://huggingface.co/tencent/Hy3) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [Vals RSI Index](https://www.vals.ai/benchmarks/rsi_index) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [Vals Science Index](https://www.vals.ai/_astro/benchmark_view_science_index.bYk4V6bY.json) | 1 | 1 | 1 | 是 | 核对版本、指标、单位或子集 |
| [Vending-Bench 2](https://www.anthropic.com/claude-opus-4-6-system-card#page=28) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [Vibe Code Bench](https://www.vals.ai/models/alibaba_qwen4-max) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [Video-Index](https://mp.weixin.qq.com/s/pJUt0xwD6H-WMyzd8TjZaQ) | 1 | 1 | 1 | 否 | 待核验身份与方法、缺指标 |
| [Video-MME](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) | 1 | 1 | 1 | 是 | 核对版本、指标、单位或子集、缺指标 |
| [VideoHolmes](https://huggingface.co/XiaomiMiMo/MiMo-V2.5) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [Vision2Web](https://huggingface.co/Qwen/Qwen3.8-27B) | 1 | 2 | 2 | 否 | 待核验身份与方法、需查计分口径 |
| [WANDR](https://www.anthropic.com/claude-fable-and-mythos-5-2) | 1 | 1 | 1 | 否 | 待核验身份与方法 |
| [WebArena-Verified](https://huggingface.co/Qwen/Qwen3.8-27B) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [WebCraftBench (internal)](https://hy.tencent.ai/research/hy4?langVersion=en) | 1 | 1 | 1 | 否 | 内部评测需发布方证据、需查计分口径 |
| [WebExploitBench](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [WideSearch](https://huggingface.co/tencent/Hy3) | 1 | 1 | 1 | 是 | 核对版本、指标、单位或子集、需查计分口径 |
| [WildClawBench](https://huggingface.co/tencent/Hy3) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [WordEditBench](https://hy.tencent.ai/research/hy4-flash) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [WorkSpaceBench](https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [WorldVQA](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) | 1 | 1 | 1 | 否 | 待核验身份与方法、缺指标 |
| [ZeroBench](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) | 1 | 1 | 1 | 是 | 核对版本、指标、单位或子集、缺指标 |
| [olmOCR-bench](https://huggingface.co/lightonai/LightOnOCR-3-0.8B) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [sudo L7](https://surgehq.ai/benchmarks/sudo-l7) | 1 | 1 | 1 | 否 | 待核验身份与方法、需查计分口径 |
| [τ²-Bench Telecom](https://openai.com/index/introducing-gpt-5-4-mini-and-nano/) | 1 | 2 | 1 | 是 | 核对版本、指标、单位或子集 |
| [τ²-bench](https://www.anthropic.com/claude-opus-4-6-system-card#page=21) | 1 | 2 | 2 | 否 | 待核验身份与方法、缺指标 |
| [τ³-Telecom](https://mistral.ai/news/vibe-remote-agents-mistral-medium-3-5/) | 1 | 1 | 1 | 否 | 待核验身份与方法 |

## 上游线索

[Models.dev 快照](https://github.com/anomalyco/models.dev/tree/fea4a0fa589797c71f59ba80bf27c606273eae91/models) 有 198 个含未关联成绩的名称，其中以下 27 个原名未出现在本地模型。点击查看示例路径。核对版本、指标、身份和是否已用别名收录后再决定是否补录，不计入本地统计。

- [AA-3D](https://github.com/anomalyco/models.dev/blob/fea4a0fa589797c71f59ba80bf27c606273eae91/models/openai/gpt-6.2-astra.toml) · 核对版本、指标、单位或子集
- [APEX-Agents Pro](https://github.com/anomalyco/models.dev/blob/fea4a0fa589797c71f59ba80bf27c606273eae91/models/moonshotai/kimi-k3.2-flash.toml) · 待核验身份与方法、缺指标
- [Agent Last Exam](https://github.com/anomalyco/models.dev/blob/fea4a0fa589797c71f59ba80bf27c606273eae91/models/moonshotai/kimi-k3.2-flash.toml) · 待核验身份与方法、缺指标
- [Agent's Last Exam](https://github.com/anomalyco/models.dev/blob/fea4a0fa589797c71f59ba80bf27c606273eae91/models/meta/muse-glimmer-1.5.toml) · 待核验身份与方法
- [BioMystery](https://github.com/anomalyco/models.dev/blob/fea4a0fa589797c71f59ba80bf27c606273eae91/models/moonshotai/kimi-k3.2-flash.toml) · 待核验身份与方法、缺指标
- [ChartoGraphy](https://github.com/anomalyco/models.dev/blob/fea4a0fa589797c71f59ba80bf27c606273eae91/models/moonshotai/kimi-k3.2-flash.toml) · 待核验身份与方法、缺指标
- [Code Arena: WebDev](https://github.com/anomalyco/models.dev/blob/fea4a0fa589797c71f59ba80bf27c606273eae91/models/google/gemini-helium.toml) · 待核验身份与方法
- [EnterpriseOps-Gym](https://github.com/anomalyco/models.dev/blob/fea4a0fa589797c71f59ba80bf27c606273eae91/models/prime-intellect/intellect-4.toml) · 待核验身份与方法、需查计分口径
- [FutureSim](https://github.com/anomalyco/models.dev/blob/fea4a0fa589797c71f59ba80bf27c606273eae91/models/prime-intellect/intellect-4.toml) · 待核验身份与方法
- [GDP.pdf - AA](https://github.com/anomalyco/models.dev/blob/fea4a0fa589797c71f59ba80bf27c606273eae91/models/moonshotai/kimi-k3.2-flash.toml) · 待核验身份与方法、缺指标
- [GameDevBench](https://github.com/anomalyco/models.dev/blob/fea4a0fa589797c71f59ba80bf27c606273eae91/models/prime-intellect/intellect-4.toml) · 待核验身份与方法、需查计分口径
- [OCRBench](https://github.com/anomalyco/models.dev/blob/fea4a0fa589797c71f59ba80bf27c606273eae91/models/ath-maas/ovisocr3.toml) · 待核验身份与方法、缺指标
- [OWE Bench](https://github.com/anomalyco/models.dev/blob/fea4a0fa589797c71f59ba80bf27c606273eae91/models/moonshotai/kimi-k3.2-flash.toml) · 待核验身份与方法、缺指标
- [OfficeQA Pro](https://github.com/anomalyco/models.dev/blob/fea4a0fa589797c71f59ba80bf27c606273eae91/models/moonshotai/kimi-k3.2-flash.toml) · 待核验身份与方法、缺指标
- [PI-AutomationBench](https://github.com/anomalyco/models.dev/blob/fea4a0fa589797c71f59ba80bf27c606273eae91/models/prime-intellect/intellect-4.toml) · 待核验身份与方法、需查计分口径
- [PI-OfficeQA](https://github.com/anomalyco/models.dev/blob/fea4a0fa589797c71f59ba80bf27c606273eae91/models/prime-intellect/intellect-4.toml) · 待核验身份与方法、需查计分口径
- [Physical-Engineering's Last Exam](https://github.com/anomalyco/models.dev/blob/fea4a0fa589797c71f59ba80bf27c606273eae91/models/moonshotai/kimi-k3.2-flash.toml) · 待核验身份与方法、缺指标
- [Real5-OmniDocBench](https://github.com/anomalyco/models.dev/blob/fea4a0fa589797c71f59ba80bf27c606273eae91/models/xiaomi/xiaomi-ocr-0.toml) · 待核验身份与方法
- [RuneScapeBench](https://github.com/anomalyco/models.dev/blob/fea4a0fa589797c71f59ba80bf27c606273eae91/models/prime-intellect/intellect-4.toml) · 待核验身份与方法
- [SWE-Atlas-QnA](https://github.com/anomalyco/models.dev/blob/fea4a0fa589797c71f59ba80bf27c606273eae91/models/sakana/fugu-max-v2.toml) · 待核验身份与方法、缺指标
- [SWE-Fish 2.0](https://github.com/anomalyco/models.dev/blob/fea4a0fa589797c71f59ba80bf27c606273eae91/models/sakana/fugu-max-v2.toml) · 待核验身份与方法、缺指标
- [SWE-marathon](https://github.com/anomalyco/models.dev/blob/fea4a0fa589797c71f59ba80bf27c606273eae91/models/moonshotai/kimi-k3.2-flash.toml) · 待核验身份与方法、缺指标
- [Tau3-Banking](https://github.com/anomalyco/models.dev/blob/fea4a0fa589797c71f59ba80bf27c606273eae91/models/sakana/fugu-max-v2.toml) · 待核验身份与方法、缺指标
- [Terminal-Bench 4.0](https://github.com/anomalyco/models.dev/blob/fea4a0fa589797c71f59ba80bf27c606273eae91/models/sakana/fugu-max-v2.toml) · 待核验身份与方法、缺指标
- [Terminal-Bench 4.1](https://github.com/anomalyco/models.dev/blob/fea4a0fa589797c71f59ba80bf27c606273eae91/models/subquadratic/subq-savant-1.5.toml) · 待核验身份与方法、缺指标
- [Terminal-Bench Science](https://github.com/anomalyco/models.dev/blob/fea4a0fa589797c71f59ba80bf27c606273eae91/models/deepseek/deepseek-v4.1-flash-1214.toml) · 待核验身份与方法、缺指标
- [Terminal-Bench-Science 0.1](https://github.com/anomalyco/models.dev/blob/fea4a0fa589797c71f59ba80bf27c606273eae91/models/sakana/fugu-max-v2.toml) · 待核验身份与方法、缺指标
