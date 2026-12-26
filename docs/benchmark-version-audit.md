# Benchmark 版本核验记录（2026-12-26）

基线：`c11f1fe`。本次是版本元数据治理，而非更新评测成绩。核对官方方法、发布历史和已有原始报告；没有可核实正式版本时省略，已知实验条件不得删除。已有同版不同写法不擅自合并为兼容版本。历史分数未重新评测或复核每个数字，来源网页可能随时间变化。

## 定义（含归档）

| 定义 ID | 原版本 | 新版本 | 证据 / 说明 |
| --- | --- | --- | --- |
| [automationbench-v1.0.6](../archive/benchmarks/automationbench-v1.0.6.toml) | `1.0.6` | `1.0.6` | [正式发布，保持历史版本](https://github.com/zapier/AutomationBench/blob/main/CHANGELOG.md) |
| [chartography](../archive/benchmarks/chartography.toml) | `unspecified` | 省略 | [未明确正式版本；省略](https://surgehq.ai/benchmarks/chartography) |
| [deepswe-v1.1](../archive/benchmarks/deepswe-v1.1.toml) | `1.1` | `1.1` | [正式发布，保持历史版本](https://deepswe.datacurve.ai/blog/deepswe-v1-1) |
| [gdpval-aa-v2.1](../archive/benchmarks/gdpval-aa-v2.1.toml) | `2.1` | `2.1` | [正式发布，保持历史版本](https://artificialanalysis.ai/evaluations/gdpval-aa) |
| [humanitys-last-exam](../archive/benchmarks/humanitys-last-exam.toml) | `unspecified` | 省略 | [未明确正式版本；省略](https://lastexam.ai/) |
| [osworld-v2.1](../archive/benchmarks/osworld-v2.1.toml) | `osworld-v2.1` | `osworld-v2.1` | [正式发布，保持历史版本](https://github.com/xlang-ai/OSWorld-V2/blob/main/benchmark_releases/osworld-v2.1.json) |
| [swe-bench-pro-v2](../archive/benchmarks/swe-bench-pro-v2.toml) | `2.0.0` | `2.0.0` | [正式发布，保持历史版本](https://huggingface.co/datasets/ScaleAI/SWE-bench_Pro) |
| [terminal-bench-science-v0.1](../archive/benchmarks/terminal-bench-science-v0.1.toml) | `0.1.0` | `0.1.0` | [正式发布，保持历史版本](https://www.tbench.ai/news/terminal-bench-science-0-1) |
| [terminal-bench-v4](../archive/benchmarks/terminal-bench-v4.toml) | `4.0.0` | `4.0.0` | [正式发布，保持历史版本](https://github.com/harbor-framework/terminal-bench/releases) |
| [artificial-analysis-intelligence-index-v5.1.1](../benchmarks/artificial-analysis-intelligence-index-v5.1.1.toml) | `5.1.1` | `5.1.1` | [正式发布，保持历史版本](https://artificialanalysis.ai/methodology/intelligence-benchmarking) |
| [modeldial-coding](../benchmarks/modeldial-coding.toml) | `five-axis-b25-f20-mc25-a15-m15-backend7-sql25-gorm20-mainline-c2c3-cube-once-half-up-20261130` | `V3` | [2026-11-30 公告正式命名 V3](https://modeldial.com/about) |
| [modeldial-writing](../benchmarks/modeldial-writing.toml) | `zh-writing-22-v1-api-v1-action-feedback-50-50-v3` | 省略 | [未明确正式版本；省略](https://modeldial.com/leaderboard/writing) |
| [terminal-bench-v4.1](../benchmarks/terminal-bench-v4.1.toml) | `4.1.0` | `4.1.0` | [正式发布，保持历史版本](https://github.com/harbor-framework/terminal-bench/releases) |
| [vals-index-v2.3](../benchmarks/vals-index-v2.3.toml) | `2.3` | `2.3` | [正式发布，保持历史版本](https://www.vals.ai/benchmarks/vals_index) |

## 历史成绩版本清单

检查全部 2928 条模型成绩；原含版本的 121 组名称/版本、原无版本的 231 组名称。修改 219 条；移除 95 条版本字段；其他字段除必要的 dataset 子集/场次外保持不变。

以下是逐组审计；链接为公开核验入口或原始模型报告，原始成绩各自的 source 保留。对于来源目前无法读取的内部标识，删除版本值并在原记录注释保留。无法核实公开格式的历史标签不补推。注意，同一版本名称不代表各 Harness、任务拆分、评分条件可比较。

| 原评测名称 | 原版本 | 新版本 | 条数 | 核验来源 / 结论 |
| --- | --- | --- | ---: | --- |
| AA-Briefcase | `1.1` | `1.1` | 32 | [保留正式版本/原始公开报告中的版本写法](https://artificialanalysis.ai/methodology/intelligence-benchmarking) |
| AA-Omniscience | `1.1` | `1.1` | 42 | [保留正式版本/原始公开报告中的版本写法](https://artificialanalysis.ai/methodology/intelligence-benchmarking) |
| AIME | `2026` | 省略 | 1 | [比赛年度，不是 benchmark 版本；dataset=2026](https://maa.org/math-competitions/) |
| APEX-Agents | `1.1` | `1.1` | 3 | [保留正式版本/原始公开报告中的版本写法](https://www.mercor.com/blog/introducing-apex-agents-1-1/) |
| Agents' Last Exam | `1` | `1` | 1 | [保留正式版本/原始公开报告中的版本写法](https://agents-last-exam.org/demo) |
| Agents' Last Exam | `1.0` | `1.0` | 1 | [保留正式版本/原始公开报告中的版本写法](https://agents-last-exam.org/demo) |
| Agents' Last Exam | `1.1` | `1.1` | 24 | [保留正式版本/原始公开报告中的版本写法](https://agents-last-exam.org/demo) |
| Apex Bench | `1.1` | `1.1` | 1 | [保留正式版本/原始公开报告中的版本写法](https://www.mercor.com/blog/introducing-apex-agents-1-1/) |
| Artificial Analysis Coding Agent Index | `1.1` | `1.1` | 3 | [保留正式版本/原始公开报告中的版本写法](https://artificialanalysis.ai/methodology/coding-agents-benchmarking) |
| Artificial Analysis Coding Agent Index | `1.4` | `1.4` | 1 | [保留正式版本/原始公开报告中的版本写法](https://artificialanalysis.ai/methodology/coding-agents-benchmarking) |
| Artificial Analysis Coding Agent Index | `2.0` | `2.0` | 1 | [保留正式版本/原始公开报告中的版本写法](https://artificialanalysis.ai/methodology/coding-agents-benchmarking) |
| Artificial Analysis Intelligence Index | `4.0` | `4.0` | 1 | [保留正式版本/原始公开报告中的版本写法](https://artificialanalysis.ai/methodology/intelligence-benchmarking) |
| Artificial Analysis Intelligence Index | `4.1` | `4.1` | 3 | [保留正式版本/原始公开报告中的版本写法](https://artificialanalysis.ai/methodology/intelligence-benchmarking) |
| Artificial Analysis Intelligence Index | `4.1.1` | `4.1.1` | 1 | [保留正式版本/原始公开报告中的版本写法](https://artificialanalysis.ai/methodology/intelligence-benchmarking) |
| Artificial Analysis Intelligence Index | `4.3` | `4.3` | 3 | [保留正式版本/原始公开报告中的版本写法](https://artificialanalysis.ai/methodology/intelligence-benchmarking) |
| Artificial Analysis Intelligence Index | `5.0` | `5.0` | 1 | [保留正式版本/原始公开报告中的版本写法](https://artificialanalysis.ai/methodology/intelligence-benchmarking) |
| Artificial Analysis Intelligence Index | `5.0.1` | `5.0.1` | 140 | [保留正式版本/原始公开报告中的版本写法](https://artificialanalysis.ai/methodology/intelligence-benchmarking) |
| Artificial Analysis Intelligence Index | `5.1.1` | `5.1.1` | 111 | [保留正式版本/原始公开报告中的版本写法](https://artificialanalysis.ai/methodology/intelligence-benchmarking) |
| AutomationBench | `1.0.6` | `1.0.6` | 92 | [保留正式版本/原始公开报告中的版本写法](https://github.com/zapier/AutomationBench/blob/main/CHANGELOG.md) |
| AutomationBench-AA | `1.0.6` | `1.0.6` | 8 | [保留正式版本/原始公开报告中的版本写法](https://github.com/zapier/AutomationBench/blob/main/CHANGELOG.md) |
| BenchCAD | `2.1` | `2.1` | 10 | [保留正式版本/原始公开报告中的版本写法](https://benchcad.com/blog/benchcad-2-1.html) |
| BioMysteryBench | `1` | 省略 | 4 | [公开评测页面未核实正式 v1 标记；不从默认 API 值或首版推断](https://www.anthropic.com/research/Evaluating-Claude-For-Bioinformatics-With-BioMysteryBench) |
| CWE-Bench | `2` | `2` | 1 | [保留正式版本/原始公开报告中的版本写法](https://cwe-bench.com/v2) |
| Chartography | `unspecified` | 省略 | 9 | [占位符；Surge 官方未公布正式版号](https://surgehq.ai/benchmarks/chartography) |
| ClawEval | `1.1` | `1.1` | 1 | [保留正式版本/原始公开报告中的版本写法](https://github.com/claw-eval/claw-eval) |
| ClawEval | `20260325` | 省略 | 1 | [日期标签；无法确认其为公开正式版本，保留原值注释及 105 queries 条件](https://huggingface.co/tencent/Hy3) |
| Code Migration v1.1 | `1.1` | `1.1` | 2 | [保留正式版本/原始公开报告中的版本写法](https://www.vals.ai/benchmarks/vals_index) |
| CritPt | `2` | `2` | 2 | [保留正式版本/原始公开报告中的版本写法](https://critpt.com) |
| CritPt v2 (Hard Subset) | `2` | `2` | 18 | [保留正式版本/原始公开报告中的版本写法](https://artificialanalysis.ai/methodology/intelligence-benchmarking) |
| CursorBench | `3.2.0` | `3.2.0` | 1 | [保留正式版本/原始公开报告中的版本写法](https://cursor.com/en-US/cursorbench) |
| CursorBench | `4.0` | `4.0` | 4 | [保留正式版本/原始公开报告中的版本写法](https://cursor.com/en-US/cursorbench) |
| CursorBench | `4.1` | `4.1` | 1 | [保留正式版本/原始公开报告中的版本写法](https://cursor.com/en-US/cursorbench) |
| DeepSWE | `1.0` | `1.0` | 1 | [保留正式版本/原始公开报告中的版本写法](https://deepswe.datacurve.ai/blog/deepswe-v1-1) |
| DeepSWE | `1.1` | `1.1` | 135 | [保留正式版本/原始公开报告中的版本写法](https://deepswe.datacurve.ai/blog/deepswe-v1-1) |
| E-Bench (internal) | `2.0` | 省略 | 1 | [内部评测号；公开 Hy4 页面无可核实的正式发布记录，原标记保留注释](https://hy.tencent.ai/research/hy4?langVersion=en) |
| EMB | `1.1` | `1.1` | 1 | [保留正式版本/原始公开报告中的版本写法](https://www.vals.ai/benchmarks/vals_index) |
| EMB v1.1 | `1.1` | `1.1` | 6 | [保留正式版本/原始公开报告中的版本写法](https://www.vals.ai/benchmarks/vals_index) |
| Finance Agent | `1.1` | `1.1` | 1 | [保留正式版本/原始公开报告中的版本写法](https://www.vals.ai/benchmarks/vals_index) |
| Finance Agent | `2` | `2` | 2 | [保留正式版本/原始公开报告中的版本写法](https://www.vals.ai/benchmarks/vals_index) |
| Finance Agent | `2.1` | `2.1` | 1 | [保留正式版本/原始公开报告中的版本写法](https://www.vals.ai/benchmarks/vals_index) |
| Finance Agent | `v2` | `v2` | 3 | [保留正式版本/原始公开报告中的版本写法](https://www.vals.ai/benchmarks/vals_index) |
| Finance Agent v2.1 | `2.1` | `2.1` | 6 | [保留正式版本/原始公开报告中的版本写法](https://www.vals.ai/benchmarks/vals_index) |
| FinanceAgent | `1.1` | `1.1` | 1 | [保留正式版本/原始公开报告中的版本写法](https://www.vals.ai/benchmarks/vals_index) |
| Frontier-Bench | `v0.1` | `v0.1` | 1 | [保留正式版本/原始公开报告中的版本写法](https://www.anthropic.com/claude-opus-5-system-card) |
| FrontierCode | `1.1` | `1.1` | 5 | [保留正式版本/原始公开报告中的版本写法](https://cognition.com/blog/frontier-code-1.1) |
| FrontierCode | `1.1 Main` | `1.1` | 1 | [Cognition 1.1 正式版，Main 是子集；dataset=Main](https://cognition.com/blog/frontier-code-1.1) |
| FrontierCode | `2.0` | `2.0` | 12 | [保留正式版本/原始公开报告中的版本写法](https://cognition.com/blog/frontier-code-2.0) |
| FrontierCode | `v1` | `v1` | 1 | [保留正式版本/原始公开报告中的版本写法](https://cognition.com/blog/frontier-code-1.1) |
| FrontierCode 2.0-AA | `2.0` | `2.0` | 1 | [保留正式版本/原始公开报告中的版本写法](https://artificialanalysis.ai/methodology/intelligence-benchmarking) |
| FrontierCode-AA | `2.0` | `2.0` | 12 | [保留正式版本/原始公开报告中的版本写法](https://artificialanalysis.ai/methodology/intelligence-benchmarking) |
| FrontierMath | `v2` | `v2` | 4 | [保留正式版本/原始公开报告中的版本写法](https://epoch.ai/frontiermath/tiers-1-4) |
| FrontierSWE | `2` | `2` | 1 | [保留正式版本/原始公开报告中的版本写法](https://www.frontierswe.com/blog/v2) |
| GDM-MRCR | `v2` | `v2` | 5 | [保留正式版本/原始公开报告中的版本写法](https://deepmind.google/research/evals/) |
| GDPval | `2` | `2` | 2 | [保留正式版本/原始公开报告中的版本写法](https://openai.com/index/introducing-gpt-6-2-astra-sol/) |
| GDPval-AA | `2` | `2` | 8 | [保留正式版本/原始公开报告中的版本写法](https://artificialanalysis.ai/evaluations/gdpval-aa) |
| GDPval-AA | `2.1` | `2.1` | 76 | [保留正式版本/原始公开报告中的版本写法](https://artificialanalysis.ai/evaluations/gdpval-aa) |
| GDPval-AA | `v2` | `v2` | 4 | [保留正式版本/原始公开报告中的版本写法](https://artificialanalysis.ai/evaluations/gdpval-aa) |
| GameFix Bench (internal) | `2.0` | 省略 | 1 | [内部评测号；公开 Hy4 页面无可核实的正式发布记录，原标记保留注释](https://hy.tencent.ai/research/hy4?langVersion=en) |
| HLAB-Vals-1.1 | `1.1` | `1.1` | 7 | [保留正式版本/原始公开报告中的版本写法](https://www.vals.ai/benchmarks/vals_index) |
| HMMT | `February 2026` | 省略 | 1 | [比赛场次，不是 benchmark 版本；dataset=February 2026](https://www.hmmt.org/) |
| HMMT | `November 2025` | 省略 | 1 | [比赛场次，不是 benchmark 版本；dataset=November 2025](https://www.hmmt.org/) |
| Harvey LAB-AA | `1.1` | `1.1` | 11 | [保留正式版本/原始公开报告中的版本写法](https://artificialanalysis.ai/methodology/intelligence-benchmarking) |
| Harvey Legal Agent Benchmark | `1.1` | `1.1` | 2 | [保留正式版本/原始公开报告中的版本写法](https://www.vals.ai/benchmarks/vals_index) |
| Humanity's Last Exam | `unspecified` | 省略 | 13 | [占位符；HLE 官网/论文未公布正式版号](https://lastexam.ai/) |
| Hy-Backend (internal) | `3.0` | 省略 | 1 | [内部评测号；公开 Hy4 页面无可核实的正式发布记录，原标记保留注释](https://hy.tencent.ai/research/hy4?langVersion=en) |
| Hy-BrowseComp (internal) | `2.0` | 省略 | 1 | [内部评测号；公开 Hy4 页面无可核实的正式发布记录，原标记保留注释](https://hy.tencent.ai/research/hy4?langVersion=en) |
| Hy-CompanyBench (internal) | `2.0` | 省略 | 1 | [内部评测号；公开 Hy4 页面无可核实的正式发布记录，原标记保留注释](https://hy.tencent.ai/research/hy4?langVersion=en) |
| Hy-SWE Max Verified (internal) | `2.0` | 省略 | 1 | [内部评测号；公开 Hy4 页面无可核实的正式发布记录，原标记保留注释](https://hy.tencent.ai/research/hy4?langVersion=en) |
| Immigration | `1` | 省略 | 1 | [公开评测页面未核实正式 v1 标记；不从默认 API 值或首版推断](https://www.vals.ai/benchmarks/immigration) |
| Kimi Code Bench | `v2` | `v2` | 1 | [保留正式版本/原始公开报告中的版本写法](https://huggingface.co/moonshotai/Kimi-K2.7-Code) |
| LAB-Bench | `2` | `2` | 1 | [保留正式版本/原始公开报告中的版本写法](https://blog.google/innovation-and-ai/models-and-research/gemini-models/3-8-flash-and-3-8-flash-cyber/) |
| Legal Research Bench | `1` | `1` | 8 | [保留正式版本/原始公开报告中的版本写法](https://www.vals.ai/benchmarks/legal_research_v1) |
| LiveCodeBench | `6` | `6` | 2 | [保留正式版本/原始公开报告中的版本写法](https://livecodebench.github.io/) |
| LiveCodeBench | `v6` | `v6` | 1 | [保留正式版本/原始公开报告中的版本写法](https://livecodebench.github.io/) |
| LongBench | `2` | `2` | 2 | [保留正式版本/原始公开报告中的版本写法](https://longbench2.github.io/) |
| MRCR | `2` | `2` | 5 | [保留正式版本/原始公开报告中的版本写法](https://deepmind.google/research/evals/) |
| ModelDial Coding | `five-axis-b25-f20-mc25-a15-m15-backend7-sql25-gorm20-mainline-c2c3-cube-once-half-up-20261130` | `V3` | 123 | [2026-11-30 官网正式 V3 公告；原政策 ID 保存在 benchmark-sources.md](https://modeldial.com/about) |
| ModelDial Writing | `zh-writing-22-v1-api-v1-action-feedback-50-50-v3` | 省略 | 43 | [官方写作榜无正式版号；cycle_id 不是版本，保存在 benchmark-sources.md](https://modeldial.com/leaderboard/writing) |
| MysteryMechanism | `1` | 省略 | 4 | [公开评测页面未核实正式 v1 标记；不从默认 API 值或首版推断](https://www.vals.ai/benchmarks/mysterymechanism) |
| OSWorld | `2.0` | `2.0` | 15 | [保留正式版本/原始公开报告中的版本写法](https://github.com/xlang-ai/OSWorld-V2/blob/main/benchmark_releases/osworld-v2.1.json) |
| OSWorld | `2.1` | `2.1` | 6 | [保留正式版本/原始公开报告中的版本写法](https://github.com/xlang-ai/OSWorld-V2/blob/main/benchmark_releases/osworld-v2.1.json) |
| OSWorld | `osworld-v2.1` | `osworld-v2.1` | 10 | [保留正式版本/原始公开报告中的版本写法](https://github.com/xlang-ai/OSWorld-V2/blob/main/benchmark_releases/osworld-v2.1.json) |
| OSWorld | `v2.1` | `v2.1` | 2 | [保留正式版本/原始公开报告中的版本写法](https://github.com/xlang-ai/OSWorld-V2/blob/main/benchmark_releases/osworld-v2.1.json) |
| OmniDocBench | `1.5` | `1.5` | 3 | [保留正式版本/原始公开报告中的版本写法](https://github.com/opendatalab/OmniDocBench) |
| OpenAI MRCR | `v2` | `v2` | 4 | [保留正式版本/原始公开报告中的版本写法](https://openai.com/index/introducing-gpt-5-4-mini-and-nano/) |
| PostTrainBench | `1.2` | `1.2` | 1 | [保留正式版本/原始公开报告中的版本写法](https://posttrainbench.com/blog/posttrainbench-1-2/) |
| ProgramBench | `1` | 省略 | 2 | [公开评测页面未核实正式 v1 标记；不从默认 API 值或首版推断](https://github.com/facebookresearch/ProgramBench/releases) |
| ProofBench v1.1 | `1.1` | `1.1` | 1 | [保留正式版本/原始公开报告中的版本写法](https://www.vals.ai/benchmarks/proof_bench) |
| SWE Marathon | `1.1` | `1.1` | 1 | [保留正式版本/原始公开报告中的版本写法](https://github.com/abundant-ai/swe-marathon/releases) |
| SWE-Bench Pro | `1` | `1` | 1 | [保留正式版本/原始公开报告中的版本写法](https://huggingface.co/datasets/ScaleAI/SWE-bench_Pro) |
| SWE-Bench Pro | `2` | `2` | 1 | [保留正式版本/原始公开报告中的版本写法](https://huggingface.co/datasets/ScaleAI/SWE-bench_Pro) |
| SWE-Marathon | `1.1` | `1.1` | 2 | [保留正式版本/原始公开报告中的版本写法](https://github.com/abundant-ai/swe-marathon/releases) |
| SWE-bench Multimodal | `1` | 省略 | 1 | [公开评测页面未核实正式 v1 标记；不从默认 API 值或首版推断](https://www.vals.ai/benchmarks/swebench-multimodal) |
| SWE-bench Pro | `2.0.0` | `2.0.0` | 18 | [保留正式版本/原始公开报告中的版本写法](https://huggingface.co/datasets/ScaleAI/SWE-bench_Pro) |
| SWE-bench Pro | `V2` | `V2` | 2 | [保留正式版本/原始公开报告中的版本写法](https://huggingface.co/datasets/ScaleAI/SWE-bench_Pro) |
| SkillsBench | `1.1` | `1.1` | 1 | [保留正式版本/原始公开报告中的版本写法](https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B) |
| SpreadsheetBench | `1` | `1` | 1 | [保留正式版本/原始公开报告中的版本写法](https://spreadsheetbench.github.io/) |
| SpreadsheetBench | `2` | `2` | 2 | [保留正式版本/原始公开报告中的版本写法](https://spreadsheetbench.github.io/) |
| Tax Agent Bench | `1` | 省略 | 7 | [公开评测页面未核实正式 v1 标记；不从默认 API 值或首版推断](https://www.vals.ai/benchmarks/tax_agent_bench) |
| Terminal-Bench | `2.0` | `2.0` | 10 | [保留正式版本/原始公开报告中的版本写法](https://github.com/harbor-framework/terminal-bench/releases) |
| Terminal-Bench | `2.1` | `2.1` | 64 | [保留正式版本/原始公开报告中的版本写法](https://github.com/harbor-framework/terminal-bench/releases) |
| Terminal-Bench | `3.0` | `3.0` | 2 | [保留正式版本/原始公开报告中的版本写法](https://github.com/harbor-framework/terminal-bench/releases) |
| Terminal-Bench | `4.0` | `4.0` | 19 | [保留正式版本/原始公开报告中的版本写法](https://github.com/harbor-framework/terminal-bench/releases) |
| Terminal-Bench | `4.0.0` | `4.0.0` | 154 | [保留正式版本/原始公开报告中的版本写法](https://github.com/harbor-framework/terminal-bench/releases) |
| Terminal-Bench | `4.1` | `4.1` | 2 | [保留正式版本/原始公开报告中的版本写法](https://github.com/harbor-framework/terminal-bench/releases) |
| Terminal-Bench | `4.1.0` | `4.1.0` | 75 | [保留正式版本/原始公开报告中的版本写法](https://github.com/harbor-framework/terminal-bench/releases) |
| Terminal-Bench-Science | `0.1` | `0.1` | 6 | [保留正式版本/原始公开报告中的版本写法](https://www.tbench.ai/news/terminal-bench-science-0-1) |
| Terminal-Bench-Science | `0.1.0` | `0.1.0` | 92 | [保留正式版本/原始公开报告中的版本写法](https://www.tbench.ai/news/terminal-bench-science-0-1) |
| USAMO | `2026` | 省略 | 1 | [比赛年度，不是 benchmark 版本；dataset=2026](https://maa.org/math-competitions/) |
| Vals Finance Index | `1` | `1` | 7 | [保留正式版本/原始公开报告中的版本写法](https://www.vals.ai/benchmarks/finance_index) |
| Vals Index | `2.2` | `2.2` | 42 | [保留正式版本/原始公开报告中的版本写法](https://www.vals.ai/benchmarks/vals_index) |
| Vals Index | `2.3` | `2.3` | 40 | [保留正式版本/原始公开报告中的版本写法](https://www.vals.ai/benchmarks/vals_index) |
| Vals Legal Index | `1` | `1` | 8 | [保留正式版本/原始公开报告中的版本写法](https://www.vals.ai/benchmarks/legal_index) |
| Vals Science Index | `1` | `1` | 1 | [保留正式版本/原始公开报告中的版本写法](https://www.vals.ai/benchmarks/science_index) |
| Vals Science Index | `1.0` | `1.0` | 4 | [保留正式版本/原始公开报告中的版本写法](https://www.vals.ai/benchmarks/science_index) |
| Vending-Bench | `2` | `2` | 2 | [保留正式版本/原始公开报告中的版本写法](https://andonlabs.com/evals/vending-bench-2) |
| Vibe Code Bench | `1.1` | `1.1` | 1 | [保留正式版本/原始公开报告中的版本写法](https://www.vals.ai/benchmarks/vals_index) |
| Vibe Code Bench 1-100 v1.1 | `1.1` | `1.1` | 2 | [保留正式版本/原始公开报告中的版本写法](https://www.vals.ai/benchmarks/vcb-1-100-v1-1) |
| Vibe Code Bench v1.1 | `1.1` | `1.1` | 6 | [保留正式版本/原始公开报告中的版本写法](https://www.vals.ai/benchmarks/vals_index) |
| Video-MME | `2` | `2` | 1 | [保留正式版本/原始公开报告中的版本写法](https://github.com/MME-Benchmarks/Video-MME-v2) |
| WebExploitBench | `1.2` | `1.2` | 1 | [保留正式版本/原始公开报告中的版本写法](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/) |

## 原本无版本的名称

未从当前版本反推历史成绩，以下原本缺失 version 的记录保持缺失。

- $OneMillion-Bench（1 条）
- 3DArena-Modeling (internal)（1 条）
- AA-AnalystAgent（1 条）
- AA-Briefcase（2 条）
- AA-LCR（3 条）
- AA-Omniscience（3 条）
- AIME 2026（4 条）
- AIME26（1 条）
- APEX-Agents（2 条）
- APEX-Agents-AA（1 条）
- ARC-AGI-1（2 条）
- ARC-AGI-2（6 条）
- ARC-AGI-3（2 条）
- Agent Arena Index（1 条）
- AgentArena（1 条）
- Agentic IF Index（2 条）
- Agents' First Exam-IF (internal)（1 条）
- Agents' Last Exam（20 条）
- Aider Polyglot（31 条）
- AndroidBench（1 条）
- AndroidWorld（2 条）
- ApexBench（1 条）
- Artificial Analysis Coding Agent Index（15 条）
- Artificial Analysis Coding Index（27 条）
- Artificial Analysis Intelligence Index（1 条）
- ArxivMath（1 条）
- AudioVideoBench（1 条）
- AutoCatBench (internal)（1 条）
- AutomationBench（15 条）
- AutomationBench-AA（15 条）
- BabyVision（6 条）
- BenchCAD（1 条）
- BioMysteryBench（3 条）
- BrowseComp（20 条）
- BuddyVQA Atlas（1 条）
- BuddyVQA Atlas (internal)（2 条）
- CL-bench（1 条）
- CL-bench-life（1 条）
- CMT Benchmark（1 条）
- CTI-REALM（2 条）
- CVE Rediscovery（1 条）
- CharXiv Reasoning（17 条）
- Chartography（54 条）
- Chinese SimpleQA（2 条）
- Claw-Eval（2 条）
- Claw-eval（3 条）
- ClawEval-MM（4 条）
- CoWorkBench（3 条）
- CodeArena（1 条）
- Codeforces（3 条）
- ComplexConstraints（1 条）
- CorpusQA（2 条）
- CritPt（2 条）
- CyScenarioBench（1 条）
- CyberGym（8 条）
- DAYJOB: Finance（1 条）
- DAYJOB: Healthcare（1 条）
- DAYJOB: Law（1 条）
- DAYJOB: Tax（1 条）
- DSBench-FullStack（2 条）
- DSBench-Hard（3 条）
- DailyOmni（1 条）
- De novo binder design（1 条）
- DeepSWE（6 条）
- DeepSearch QA（1 条）
- DeepSearchQA（5 条）
- EEBench（2 条）
- ERQA（2 条）
- Economics Index（1 条）
- Engineering Index（1 条）
- EnterpriseOps-Gym-AA（1 条）
- ExcelFixBench（1 条）
- ExploitBench（5 条）
- ExploitGym（6 条）
- FORTE（1 条）
- FairPoliticsQA（1 条）
- FinCRAFT（1 条）
- FinFIRST（1 条）
- FinSearchComp Verified（1 条）
- Finance & Accounting Index（1 条）
- Foundation Model Bench (internal)（1 条）
- FrontierCode（2 条）
- FrontierMath（8 条）
- FrontierSWE（4 条）
- FrontierScience（2 条）
- GDP.PDF（1 条）
- GDP.pdf（24 条）
- GDP.pdf-AA（1 条）
- GDP.xlsx（1 条）
- GDPval（8 条）
- GDPval-AA（7 条）
- GPQA（1 条）
- GPQA Diamond（29 条）
- GPQA-Diamond（2 条）
- GeneBench（2 条）
- Goal2Repo (internal)（1 条）
- GraphWalks（1 条）
- Graphwalks（4 条）
- HANDBOOK.md Agents（1 条）
- HLAB-Vals-1.1（1 条）
- HLE-Diamond（46 条）
- HLE-Verified（1 条）
- HMMT（2 条）
- HR-Bench（1 条）
- Harvey Legal Agent Benchmark（3 条）
- HealthBench（3 条）
- HealthBench Professional（4 条）
- HorizonMath（1 条）
- Humanity's Last Exam（211 条）
- Humanity’s Last Exam（1 条）
- Hy-FrontierMath T5 (internal)（1 条）
- Hy-LifeSearch (internal)（1 条）
- IFBench（7 条）
- IFEval（1 条）
- IMOAnswerBench（4 条）
- IntPhys2（1 条）
- JFBench（1 条）
- JobBench（14 条）
- Kimi Claw 24/7 Bench（1 条）
- LMArena Text-to-Video Arena（1 条）
- LVBench（4 条）
- Legal Index（1 条）
- LiveCodeBench（5 条）
- LiveCodeBench Pro（2 条）
- LiveCodeBench V6（2 条）
- LiveCodeBench v6（1 条）
- Long Context Reasoning（2 条）
- MCP Atlas（17 条）
- MCP Mark Verified（1 条）
- MKA（2 条）
- MLE-Bench（2 条）
- MLS Bench Lite（1 条）
- MLS-Bench-Lite（1 条）
- MMLU（1 条）
- MMLU-Pro（5 条）
- MMMU Pro（11 条）
- MMMU-Pro（3 条）
- MRCR（2 条）
- MRCRv2（2 条）
- MathArena Apex（4 条）
- MathArena Apex Shortlist（2 条）
- MathVision（4 条）
- MdCoEditBench（1 条）
- MiMo Code Bench（3 条）
- MiMo Coding Bench（1 条）
- MiMo Cyber Bench（3 条）
- MiMo VisualCoding（2 条）
- NL2Repo（15 条）
- OSWorld-Verified（20 条）
- OmniDocBench（1 条）
- PHYBench（1 条）
- PLawBench（1 条）
- PPTCoEditBench（1 条）
- PPTFixBench（1 条）
- PPTGen-Bench (internal)（1 条）
- PPTGenBench（1 条）
- PRBench（2 条）
- PaperBench（1 条）
- ParseBench（1 条）
- PerceptionBench（1 条）
- Personal Superintelligence Index（1 条）
- PinchBench（1 条）
- PostTrainBench（2 条）
- Program Bench（3 条）
- ProgramBench（11 条）
- ProofBench (internal)（1 条）
- QwenQoderBench（1 条）
- QwenReactBench（1 条）
- QwenSVGBench（1 条）
- QwenSWEBench（2 条）
- RealWorldQA（2 条）
- RecreationBench（2 条）
- Remote Labor Index（1 条）
- Riemann-bench（1 条）
- RoboDojo Sim（1 条）
- SEC-Bench Pro（4 条）
- SEC-bench Pro（1 条）
- SRE-Bench（1 条）
- SWE Bench Pro（2 条）
- SWE Marathon（2 条）
- SWE-Atlas Codebase QnA（30 条）
- SWE-Atlas Refactoring（11 条）
- SWE-Atlas Test Writing（12 条）
- SWE-Bench Multilingual（16 条）
- SWE-Bench Multimodal（1 条）
- SWE-Bench Pro（69 条）
- SWE-Bench Verified（42 条）
- SWE-MM（1 条）
- SWE-Marathon（2 条）
- SWE-bench Pro（4 条）
- SWE-bench Verified（2 条）
- SWE-sweep（3 条）
- SciCode（33 条）
- ScreenSpot-Pro（1 条）
- SimpleQA-Verified（2 条）
- SimpleVQA（1 条）
- SkillsBench（1 条）
- Strategy & Ops Index（1 条）
- SuperChem（1 条）
- Tag-bench (internal)（1 条）
- TenureTrail (internal)（1 条）
- Terminal Bench 2.0（1 条）
- Terminal Bench 2.1（2 条）
- Terminal-Bench 2.1（6 条）
- Terminal-Bench Hard（22 条）
- Terminal-Bench-Science（2 条）
- Tool-Decathlon（1 条）
- Toolathlon（11 条）
- Toolathlon-Verified（11 条）
- Translation（1 条）
- Vals RSI Index（1 条）
- Video-Index（1 条）
- Video-MME（1 条）
- VideoHolmes（1 条）
- Vision2Web（2 条）
- WANDR（1 条）
- WebArena-Verified（1 条）
- WebCraftBench (internal)（1 条）
- WideSearch（2 条）
- WildClawBench（1 条）
- WordEditBench（1 条）
- WorkSpaceBench（1 条）
- WorldVQA（1 条）
- ZeroBench（5 条）
- ZeroBench-main（2 条）
- olmOCR-bench（1 条）
- sudo L7（1 条）
- tau3-bench（2 条）
- τ3 Banking（3 条）
- τ²-Bench Telecom（5 条）
- τ³-Telecom（1 条）

## 口径保护

ModelDial 的 policy_id、cycle_id 与快照标识见 [来源与口径](benchmark-sources.md#modeldial)。旧编号仍有溯源意义，不能把新政策或新周期和旧成绩自动混合。其它删除项保留原始 source、必要的原标签注释或 dataset；比赛场次和 FrontierCode Main 必须区分。
