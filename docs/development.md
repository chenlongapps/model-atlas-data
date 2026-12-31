# 开发与校验

[文档导航](README.md) · [数据规范](data-format.md)

## 环境与常用命令

使用 Python 3.11+。语法检查、构建、网页预览只需标准库；同步和完整 Python 测试需要 `tomlkit`，版本与工作流保持一致。

在仓库根目录运行：

```sh
python3 scripts/validate.py
python3 scripts/build.py
python3 scripts/validate.py --check-results
python3 scripts/parameters_status.py          # 更新参数量收集状态文档
python3 scripts/parameters_status.py --check  # 检查状态文档是否最新

# 完整测试
python3 -m pip install tomlkit==0.13.3
python3 -m unittest discover -s tests -v

# 网页测试需要 Node.js 20+
node --test tests/web.test.mjs

git diff --check
```

## 检查范围

| 检查 | 覆盖内容 | 不覆盖内容 |
| --- | --- | --- |
| `validate.py` | 递归解析 `models/`、`benchmarks/`、`archive/benchmarks/`、`benchmark-results/`、`i18n/` 的 TOML 与 `logos/logos.toml`（存在时），并检查归档定义及 Logo 分类目录、路径、文件、映射和资源字节 | Schema、字段语义、成绩真实性 |
| `validate.py --check-results` | 语法检查后，重新计算 TOML 汇总并核对文件清单、字段和排序，报告缺失、过期或改动的生成文件 | 实验条件与成绩来源的人工复核 |
| `build.py` | 路径、`schema = 2`、主要字段类型、成绩必填项与重复/冲突、URL 格式、成绩来源分类枚举与发布日、定义必填项、唯一 ID、可选 version 及占位符拒绝、本地化结构和键引用 | 完整上游 Schema、联网核验来源、翻译语义、许可授权 |
| benchmark_maintenance.py audit | 定义、来源格式、各语言覆盖、未分类分组和版本别名碰撞，见[续查说明](benchmark-maintenance.md) | 联网核验与自动撰文 |
| 单元测试 | 脚本及网页行为的回归检查 | 所有模型资料或评测条件的人工审核 |

`validate.py` 全部通过返回 `0`；语法、编码、读取错误或未找到 TOML 时返回 `1`。从其他目录运行可使用脚本绝对路径。

`parameters_status.py` 只读取模型 TOML 和状态文档，生成参数量覆盖率与清单；不联网，也不修改模型参数。`--check` 在文档需要更新时返回 `1`，适合本地检查或 CI。

构建错误使 `build.py` 返回 `1`；以下情况只警告，不阻止构建：成绩未匹配定义（包括显式单位不符）、匹配歧义、来源缺失、现有语言缺少描述翻译。未知本地化 ID、无效字段类型等仍是错误。没有有效模型时失败，`benchmarks/` 和 `i18n/` 可以暂缺。

**构建成功不等于资料已核实。** 修改数据后还需对照来源、实验条件和模型版本；修改本地化后还需检查译文与原文一致。区分历史警告和本次新增问题，不为消除警告编造数据或新增定义。

## 维护研发机构品牌名

新增机构的首个模型时，在 `config/labs.toml` 的 `[display_names]` 下按目录名添加一行，例如 `inclusionai = "inclusionAI" # https://huggingface.co/inclusionAI`。核对官网、模型卡或发布账号的拼写，附来源注释。个人或社区作者可沿用公开署名。仅变更品牌时只更新此表；删除某个 LAB 的最后一个模型时同步移除条目。

`validate.py` 和 `build.py` 要求映射与实际模型的 LAB ID 集合完全一致。漏填、多余、重复、非法 ID、非字符串、空白、首尾空格和不可打印字符均会失败。Models.dev 自动同步遇到未登记机构会在构建时停止发布；核实并将首个模型与品牌条目一起提交后再续跑。CI 和 Pages 监听 `config/labs.toml`，正式清单生成前也检查该文件的 Git 状态。见[客户端契约](data-format.md#研发机构品牌名)。

## 构建产物

`build.py` 默认刷新仓库根目录的 `benchmark-results/`，其中 TOML 随源文件提交。构建会移除不再对应现有定义或成绩的生成 TOML，并保留其他文件。需要仅构建 JSON 时使用 `--json-only`。见[成绩汇总规范](data-format.md#benchmark-成绩汇总)。

默认输出到仓库的 `dist/`，不提交 Git：

```text
dist/
  models.json              # { "<lab>/<model-id>": { ...模型字段... } }
  benchmarks.json          # { "<benchmark-id>": { ...定义字段... } }
  benchmark-selection.json # 按展示顺序排列的精选评测 ID 数组
  benchmark-results.json   # { "benchmarks": { ... }, "uncategorized": { ... } }
  logos.json               # 静态图标索引、主分类与最终模型映射
  logos/                   # 分类 SVG / PNG；根目录另含旧路径兼容别名
  third-party-notices.txt            # 素材版权与许可说明
  i18n/
    zh-CN.json       # 保留原本地化表结构
```

- 模型保留 `schema`；Benchmark 的 `id` 用作对象键，不在定义内部重复。
- `models.json` 保留原始成绩数组顺序，`benchmarks.json` 保留定义结构。已定义评测的派生成绩按分数排列，详见[成绩汇总](data-format.md#benchmark-成绩汇总)。
- 保留源字段（包括可转换为 JSON 的未知字段）、条件、来源和缺失状态；不补默认值、不合并成绩、不选择最高分。
- JSON 不保留 TOML 注释和数字书写形式，例如 `42.10` 可能输出为 `42.1`；不主动取整或重评分。NaN、Infinity 和不能直接转换为 JSON 的 TOML 日期/时间值被拒绝，日期应为源格式要求的字符串。
- 使用 UTF-8、稳定键排序及末尾换行，相同源数据得到相同内容。

可指定源仓库和输出目录；显式相对路径以当前工作目录为基准：

```sh
python3 /path/to/model-atlas-data/scripts/build.py \
  --root /path/to/model-atlas-data --output /path/to/output
```

`--output` 只指定 JSON 目录。全部校验、序列化和临时文件写入成功后，构建逐文件原子替换产物。替换阶段 I/O 故障可能留下部分更新，修复后可重跑。已无对应源文件的旧 `i18n/*.json` 须手动移走。正式发布使用全新目录，见[发布说明](publishing.md)。

Logo 校验及手工预览要求见 [Logo 规范](logos.md)。已有输出目录内的陈旧或多余 Logo 文件须移走后重建。

## 修改后报告

数据任务完成后简短列出修改路径、新增/修正成绩数、新建定义、主要来源、实际执行的检查，以及跳过项、冲突、来源与许可限制。不要声称未运行的检查已通过；无需另存一次性执行报告。
