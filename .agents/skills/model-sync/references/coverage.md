# 定义筛选与轮查

从仓库根目录运行以下默认轮查片段（`python3 -B`，只读）。明确指定评测时按[范围规则](benchmarks.md#1-确定范围和基线)替换 `targets`，来源筛选在遍历前应用。始终用全部定义判断唯一性，不能先过滤定义使歧义消失。现有汇总为空也要检查定义对应的来源。

```python
from pathlib import Path
import tomllib
from scripts.build import benchmark_selection
from scripts.benchmark_results import definition_index, matching_definitions

root = Path(".")
definitions = {}
for path in sorted((root / "benchmarks").rglob("*.toml")):
    definition = tomllib.loads(path.read_text(encoding="utf-8"))
    key = definition.pop("id")
    if key in definitions:
        raise ValueError(f"重复评测 ID: {key}")
    definitions[key] = definition
index = definition_index(definitions.items())
targets = benchmark_selection(root, definitions)
if not targets:
    raise SystemExit("精选配置缺失或为空，停止默认评测轮查")

def target(result):
    matches = matching_definitions(result, index)
    return matches[0] if len(matches) == 1 and matches[0] in targets else None

for key in targets:
    path = Path("benchmark-results") / f"{key}.toml"
    rows = tomllib.loads(path.read_text(encoding="utf-8"))["results"]
    assert all(target(row["result"]) == key for row in rows)
    print(key, len(rows))
```

上述片段用于读取本地基线。先查官方版本；有升级时按[升级规则](upgrades.md)用拟新增后的全部定义重建 `index` 并更新 `targets`，再对每条候选调用 `target(result)`。使用统一索引匹配名称、版本、指标和显式别名，datasets 子集精确命中优先，显式单位不符否决；定义和成绩均无正式版本时才按无版本规则匹配，仍须独立核实同一评测口径。返回 `None` 直接跳过。通过后仍须核实实验条件、模型、来源和许可。

- 日常按定义的 `url`、`methodology` 和已有记录的 `source`、`cost_source` 合并请求。优先一次取齐目标版本的全部配置，对比新档位、修订和成本，覆盖已有模型及尚无该项成绩的模型。核对分页、折叠行、筛选、任务集和完整性，仅深入调查差异。
- 默认每周一全查目标定义及其兼容版本的全部来源、历史配置、费用缺口和失败项；已知漏跑或上次成功全查超过七天则补查。不能保证周一执行且无历史状态时直接全查。受限或不完整的来源报告缺口，不将部分检查称为全查。
- 新入选的定义按官方入口重新探索；移出精选范围的定义停止日常轮查，保留历史记录。参考文档中的榜单名称不决定范围。
