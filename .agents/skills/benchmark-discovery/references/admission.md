# 定义与历史成绩

## 逐项取证

在内存为候选记录正式名称、原文别名、建议 ID、机构、官网或论文、方法和成绩直链（表号/列/脚注）、用途、适用模型、分类、版本依据、数据集与划分、指标、单位、方向、实验条件、中英文描述及许可。区分评测发布者和实际测试方。身份、评分含义或原始依据不明时列待核验，不编造定义或成绩。定义证据完整时可无成绩，缺少某次实验的证据只暂缓该次成绩。

1. 检索现行与归档定义、翻译、历史成绩和来源。大小写、空格、标点、简称、译名仅用于召回，用发布方、官方引用、方法和测试集确认是否同一项。已有定义复用，归档命中单列，核验后用原 ID 恢复并迁移翻译，避免双份定义。确认独立意义的子项要有独立任务或评分依据，不把每个展示列当成评测。
2. 按[定义规范](../../../../docs/data-format.md#benchmark-定义与展示)拟定 `benchmarks/<id>.toml`。使用稳定唯一的英文短 ID，核对文件名、归档 ID 和翻译键。填写 `id/name/category/metric/unit/higher_is_better`、英文 `description`，据实填 `organization/url/methodology`。优先复用准确分类，允许新分类。为 `i18n/*.toml` 的 `[benchmark.description]` 按 ID 加译文，核对简体中文与英文语义。仅显式声明核实的别名，不猜展示权重。
3. 正式版本以官方为准，缺省规则见数据规范。不同年份、场次、语言、子集和划分按实际写 `dataset`，不能拿快照日期当版本。不兼容版本或独立指标分定义，不能放宽 `compatible_versions` 凑匹配。区别 pass@1 与 pass@k、CER 与 WER，逐项核实准确率、错误率、Elo 和成本的单位与方向。独立成本指标要有明确计费分母，同次实验附带费用遵循[成本字段](../../../../docs/data-format.md#benchmark-成绩的成本)。

## 试匹配与回填

沿用[盘点片段](search.md#建立候选池)中的变量。将通过身份核验的完整定义字典放进列表 `proposals`，对全库比较合并前后结果，限定模型也须检查全局影响。

```python
from scripts.build import validate_definition
from scripts.benchmark_results import selector_conflicts

planned = definitions.copy()
for proposal in proposals:
    validate_definition(proposal)
    key = proposal["id"]
    assert key not in planned and all(d["id"] != key for d in archive)
    planned[key] = {k: v for k, v in proposal.items() if k != "id"}
before = definition_index(definitions.items())
after = definition_index(planned.items())
for selector, ids in selector_conflicts(after):
    if dict(selector_conflicts(before)).get(selector) != ids:
        print("新增歧义", selector, ids)
for model_id, model in models.items():
    for i, result in enumerate(model.get("benchmarks", [])):
        old = matching_definitions(result, before)
        new = matching_definitions(result, after)
        if old != new:
            print(model_id, i, old, new, result)
```

- 构建按 `name/version/metric` 精确匹配，含显式兼容版本、名称和指标别名。缺指标不能命中。显式 datasets 精确命中的专项优先，否则只考虑通用定义。单位不一致否决唯一匹配，测试方和工具条件保留原文。逐条核实自动归类，若有误收、歧义或原匹配受损，暂停相关定义，剔除后重新试算。不得改旧记录凑匹配。结构无法区分时报告具体冲突键、受影响记录、建议的可选判别字段及旧数据缺省和客户端兼容方案，未经设计不扩展 Schema。
- 对新定义和指定回填目标，从 `models` 全集列出适用模型（遵守用户筛选），包括历史快照、开闭源、无成绩模型。优先从同榜全页或同份报告一次取齐，再按缺口查历代模型卡、论文附录和历史榜。用[匹配规则](../../model-sync/references/matching.md)核对具体 checkpoint、实际运行、转载及冲突。每条拟增记录必须在 `after` 唯一命中预期 ID，并与本地和本批判重。未决冲突保留原值并报告。
- 将 zero-shot/few-shot、工具、推理开关、采样与预算据实保留在 `variant` 等对应字段，官方推理档位用 `effort`，Agent 框架用 `harness`，官方自测和独立测试保留各自 `source` 及实验条件。按[成绩规范](../../../../docs/data-format.md#benchmark-成绩)保留原始精度，不推算、不补零、不混排。映射成功不保证可比。
- 核实后先写定义和翻译，再向对应模型 `[[benchmarks]]` 追加新成绩。已有可归类记录由构建自动迁移，勿复制。比较预期与实得归类，未分类文件减少须能逐条解释。禁止直接编辑 `benchmark-results/` 或 `dist/`。
