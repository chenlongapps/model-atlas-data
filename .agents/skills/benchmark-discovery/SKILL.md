---
name: benchmark-discovery
description: 为 ModelAtlas Data 发现和收录全球公开 AI Benchmark，扩展能力分类、独立子项和历史版本，整理未分类成绩，预览新定义及成绩或回填指定评测的历史数据。已有评测的日常同步、正式升级及模型参数维护使用 model-sync。
---

# 评测发现与收录

从 Skill 目录向上三级进入仓库根目录。先读 [AGENTS.md](../../../AGENTS.md)、[数据规范](../../../docs/data-format.md#benchmark-定义与展示)和[核验限制](../../../docs/review-notes.md)。只收集已有公开结果，不运行评测。数据收录独立于 Android 的 UI、数量和产品定位。

## 选择范围

| 模式 | 行为 |
| --- | --- |
| `discover` | 只读，发现未收录评测，列候选、证据和缺口，不起草成绩 |
| `preview` | 只读，逐项预览定义、译文、历史归类和拟写成绩的差异与依据 |
| `incremental`（默认） | 从上次进度、新来源、变更及未完成项增量发现，按授权收录 |
| `full` | 分批遍历所有来源渠道和已有模型，续查至覆盖计划范围 |
| `backfill` | 锁定指定评测及版本，回查历史模型和配置，缺定义时先核验 |
| `uncategorized` | 追溯未分类成绩，区分缺定义、别名、缺字段、冲突和归档 |
| `source` | 限定平台或来源，遍历专项榜和历史页面 |
| `category` | 限定能力，查同义词、跨语言名称及相关子项 |
| `model` | 限定完整模型 ID、家族或研发机构，追溯各代模型资料 |

筛选条件取交集，单独提供筛选时执行限定范围的增量。范围不明列出歧义，不扩大。只读优先。写入模式自动新增证据充分的定义。

## 执行

1. 记录 HEAD、`git status --short --branch`、暂存与未暂存差异，运行 `python3 -B scripts/validate.py --check-results`。汇总失配时依据模型源只读核对。无法隔离已有改动时降为只读。只读时不写工作区、进度或 Git，不运行构建，临时资料放仓库外。
2. 按[发现与续查](references/search.md)盘点并中英文检索。共用 model-sync 的[来源访问与许可规则（第 2 节）](../model-sync/references/benchmarks.md#2-按来源取证)、[榜单核验](../model-sync/references/leaderboards.md)及[身份和冲突决策](../model-sync/references/matching.md)。只复用相应规则，发现范围不受已有定义限制，不启动联合同步、升级或参数专项。
3. 按[定义与历史成绩](references/admission.md)核实证据并试匹配。已有评测日常维护及正式继任升级交给 [model-sync](../model-sync/SKILL.md)。本流程不替换或删除历史定义、旧版本和成绩。新定义通过 `benchmarks/*.toml` 自动进入[轮查范围](../model-sync/references/coverage.md)，无需注册名单。
4. 写前复核 HEAD、索引和目标文件。源数据有变化时按[开发说明](../../../docs/development.md)执行以下命令，检查新增、删除及未跟踪产物。

```sh
python3 -B scripts/validate.py
python3 -B scripts/build.py
python3 -B scripts/validate.py --check-results
python3 -B -m unittest discover -s tests -v
git diff --check
git status --short
git diff
```

5. 核对生成 TOML 与 JSON 中的映射、排序、原始精度、条件、翻译键及警告增减。失败或意外差异不得标记完成或提交。仅明确授权时按路径提交本轮源文件及全部受影响汇总，推送另需授权。每次按[报告口径](references/search.md#每轮报告)中文简报。

涉及评测的写入轮次，在收集后、构建前自动执行 [benchmark-maintenance incremental](../benchmark-maintenance/SKILL.md)，传入未落盘候选和缺项，复用同一次构建。只读或专项范围不扩写。
