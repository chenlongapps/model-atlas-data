---
name: official-benchmark-sync
description: 按模型、机构或全库检索、补录和审计模型研发方公开的官方自测成绩，覆盖未定义评测、同系列报告、图表与多语言资料。支持增量续查、全量和 dry-run。第三方榜单日常更新用 model-sync，按评测发现和历史回填用 benchmark-discovery。
---

# 官方 Benchmark 成绩同步

从本目录向上三级进入仓库根。先读 [AGENTS.md](../../../AGENTS.md)、[成绩规范](../../../docs/data-format.md#benchmark-成绩)及[待核实事项](../../../docs/review-notes.md)。只收集现有模型公开实测结果，不运行评测。第三方已有成绩、定义清单、客户端展示和单模型数量均不限制采集。

1. 记录 HEAD、工作区和索引差异，运行 `python3 -B scripts/validate.py --check-results`。汇总不一致时以模型源只读核查。若严格校验阻止脚本加载，用 tomllib 逐个只读解析目标，定位重复、冲突、错误 URL 或语法问题并单列。无法隔离并发变更时暂停受影响写入。设 `R=.agents/skills/official-benchmark-sync/scripts/review.py`，运行 `python3 -B "$R" stats` 保存全库基线，按下表选择队列。
2. 按[来源与进度](references/sources.md)分组联网，逐一确认[模型与评测者](references/extraction.md)，整份报告一次提取。只有选定范围内唯一对应的模型进入写入计划。
3. 按[标准化](references/normalization.md)试匹配，按[冲突决策](references/deduplication.md)合并本批与历史。审计逐条复查来源有效性、身份、表格原值、缺漏与重复。开放权重按[参数专项](../model-sync/references/parameters.md)复核本批编辑模型。
4. 按[验收和报告](references/validation.md)执行。dry-run 覆盖所有模式，只报告拟议差异与续查位置，使用 python3 -B，不改工作区、进度、Git 或远端，不构建。审计默认只读，明确要求修正才写。

| 调用 | 传给 review.py 的参数 |
| --- | --- |
| model 完整 ID | full --model lab/model-id（可重复） |
| lab 机构目录 | full --lab lab |
| full | full，遍历全部模型 |
| incremental（默认） | incremental，优先新收录、少成绩、近期发布和到期项，结合更新公告 |
| audit | audit，列出全部来源与疑似同条件行号（从 0 起） |

筛选取交集，无匹配或版本歧义不扩大范围。脚本只辅助盘点、排程与记录，不自动认定可信来源。可靠定义自动创建，保留核实成绩。

涉及评测的写入轮次，在收集后、构建前自动执行 [benchmark-maintenance incremental](../benchmark-maintenance/SKILL.md)，传入未落盘候选和缺项，复用同一次构建。只读或专项范围不扩写。
