# ModelAtlas Data

[ModelAtlas Android](https://github.com/chenlongapps/model-atlas-android) 的 AI 模型数据仓库，基于 [Models.dev](https://github.com/anomalyco/models.dev) 格式维护模型资料和已公开的 Benchmark 成绩，**不运行评测**。

以 TOML 为源数据，构建 JSON 供应用使用；保留成绩来源与实验条件，不把不同版本或配置混成排名。

**[在线浏览](https://chenlongapps.github.io/model-atlas-data/) · [文档导航](docs/README.md) · [维护规则](AGENTS.md)**

## 快速开始

需要 Python 3.11+，以下命令无需第三方依赖：

```sh
python3 scripts/validate.py  # TOML 语法检查
python3 scripts/build.py     # 结构检查，生成 benchmark-results/ TOML 和 dist/ JSON
python3 scripts/validate.py --check-results  # 校验汇总与源数据一致
python3 scripts/preview.py   # 本地网页预览
```

预览地址：<http://127.0.0.1:8000/>，`Ctrl+C` 停止。测试、输出目录及检查范围见[开发与校验](docs/development.md)。

## 仓库结构

| 路径 | 内容 |
| --- | --- |
| `models/<lab>/<model-id>.toml` | 一个模型一个文件，包含该模型的原始成绩 |
| `benchmarks/` | 评测定义，不重复维护成绩 |
| `benchmark-results/` | 自动生成并随仓库提交，按定义 ID 或未分类评测名称汇总成绩 |
| `logos/` | `logos/logos.toml` 索引与 `models/`、`organizations/`、`benchmarks/` 分类 Logo、来源、`rights` 分级（clear/unconfirmed/restricted）及精确映射 |
| `i18n/` | 模型和评测描述的翻译 |
| `scripts/`、`tests/` | 校验、构建、同步及测试 |
| `web/` | Web Explorer 静态网页 |
| `dist/` | 生成的 JSON，不直接修改、不提交 Git |

## 数据使用

ModelDial 编程能力与中文理解与写作成绩来源：[ModelDial Radar](https://modeldial.com/leaderboard/coding) · [文本能力榜](https://modeldial.com/leaderboard/writing)，采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。本站筛选可匹配的综合成绩并转换格式，保留原分值。详见[快照批次与许可](docs/benchmark-sources.md#modeldial)。

发布站点提供下列端点，前缀为 `https://chenlongapps.github.io/model-atlas-data/`：

| 端点 | 内容 |
| --- | --- |
| [models.json](https://chenlongapps.github.io/model-atlas-data/models.json) | 模型 ID → 档案、[研发机构品牌名](docs/data-format.md#研发机构品牌名)（`metadata.modelatlas.lab_display_name`）及逐条成绩 |
| [benchmarks.json](https://chenlongapps.github.io/model-atlas-data/benchmarks.json) | 评测 ID → 定义 |
| [benchmark-selection.json](https://chenlongapps.github.io/model-atlas-data/benchmark-selection.json) | Web 精选评测 ID 数组，按展示顺序排列 |
| [benchmark-results.json](https://chenlongapps.github.io/model-atlas-data/benchmark-results.json) | 评测 ID → 按分数排列的成绩，含未分类评测 |
| [i18n/zh-CN.json](https://chenlongapps.github.io/model-atlas-data/i18n/zh-CN.json) | 简体中文描述 |
| [logos.json](https://chenlongapps.github.io/model-atlas-data/logos.json) | [Logo 预览](https://chenlongapps.github.io/model-atlas-data/#/logos)、模型/家族解析结果、家族覆盖统计与追溯、主分类、相对路径、格式、大小和 SHA-256 |
| [manifest.json](https://chenlongapps.github.io/model-atlas-data/manifest.json) | 数据版本、Git 提交、发布包生成时间及文件哈希 |
| [llms.txt](https://chenlongapps.github.io/model-atlas-data/llms.txt) | 面向 AI 的数据导航 |

- 缺失值表示未知，不是零或默认配置；不同模型版本、指标、数据集、档位及 Harness 不自动可比。
- 按名称、版本和指标关联定义；无官方正式版本时省略 version，双方均无版本才能匹配。每个已定义评测的 `results` 按分数排列。未能唯一匹配定义的成绩按原名放入 `uncategorized`，沿用原有顺序。格式和排序规则见[成绩汇总](docs/data-format.md#benchmark-成绩汇总)。
- 构建检查不证明来源真实性或许可。Models.dev 的 [MIT 声明](LICENSE.models-dev)不覆盖第三方评测数据及模型权重，分发前须核对[许可与待核实事项](docs/review-notes.md)。

Logo 文件随静态发布包提供，无需依赖第三方图标服务；`logos.json` 的 `rights` 字段记录每个素材的权利状态（`clear` / `unconfirmed` / `restricted`），`restricted` 表示条款明确禁止或须审批而未获批准、仅按描述性识别使用，收到权利人异议即撤除。SVG 采用无固定显示尺寸的正方形 viewBox；客户端按比例负责最终尺寸，保留官方安全区域。详见 [Logo 资源规范](docs/logos.md)。

## 维护数据

Web 的 `#/benchmarks` 列表、计数和分类筛选由 [config/benchmark-selection.toml](config/benchmark-selection.toml) 控制。按展示顺序添加 `[[benchmarks]]`，用 `id` 固定定义，或用正式 `name` 和 `version = "latest"` 跟随仓库内最新版本。构建按数字分段比较版本号（允许 `v` / `V` 前缀，忽略末尾的零段），不参与比较的版本可用 ID 指定。无匹配、最高版本有多个定义或选择重复时构建失败。

列表默认显示精选评测，可用“显示全部评测”按钮切换为全量；精选为空或加载失败时直接显示全部。修改配置后运行 `python3 scripts/build.py`。要恢复全部展示，可将文件内容替换为 `benchmarks = []`。全局搜索、详情页和全量数据保持不变。

`model-sync` 的默认评测轮查也使用此配置。配置为空时暂停默认评测轮查；可明确指定其他评测或要求同步全部已收录评测。参数同步独立执行。

修改前阅读 [AGENTS.md](AGENTS.md)，具体格式见[数据规范](docs/data-format.md)。成绩只在模型 TOML 的 `[[benchmarks]]` 中维护，修改后运行构建并提交生成的 TOML。未知项省略，保留有效来源、原始精度及条件。可靠的 Benchmark 定义、别名、版本与翻译已授权自动维护。

[benchmark-maintenance](.agents/skills/benchmark-maintenance/SKILL.md) 支持 `full`、`incremental`、`audit`、`benchmark <id-or-name>`、`uncategorized`、`refresh` 和 `full dry-run`。在 Agent 中运行 `$benchmark-maintenance incremental` 续查。普通命令 `python3 -B scripts/benchmark_maintenance.py audit --json` 只读输出覆盖率、源链接、条件与候选，不能代替联网核验。见[维护流程及本轮清单](docs/benchmark-maintenance.md)和[兼容字段](docs/data-format.md#benchmark-定义与展示)。

按模型查厂商自测成绩用 [official-benchmark-sync](.agents/skills/official-benchmark-sync/SKILL.md)，包括未定义的评测。来源分类见[成绩来源](docs/data-format.md#成绩来源)。例如

- `$official-benchmark-sync model openai/gpt-4o-mini dry-run` 预览单模型
- `$official-benchmark-sync lab deepseek` 检查一个机构
- `$official-benchmark-sync incremental` 续查新模型、更新与失败项
- `$official-benchmark-sync full 分批续查，收录证据充分的新评测定义` 遍历全库
- `$official-benchmark-sync audit dry-run` 只读复核

本地运行 `python3 -B .agents/skills/official-benchmark-sync/scripts/review.py stats` 查看覆盖率。进度留在 Git 忽略的 `temp/official-benchmark-sync/`，换工作区需单独迁移。统计以显式分类为准，历史未标注成绩仍计入任意成绩。

用 [benchmark-discovery](.agents/skills/benchmark-discovery/SKILL.md) 发现新评测、预览未分类成绩的归属或回填历史成绩。已有评测的日常更新由 [model-sync](.agents/skills/model-sync/SKILL.md) 负责。见[调用示例与续查](docs/benchmark-sources.md#发现与回填)。

### 模型参数量

使用 `metadata.modelatlas.parameters`，分别记录完整总量和每 token 激活量，单位 B；不从名称推断。见[字段规范](docs/data-format.md#模型参数量)与[核验方法](docs/model-parameters.md)。

### 组件参数量及兼容策略

`components` 独立记录有来源的组件，不求和填完整总量；旧消费者不能回退到组件之和。见[组件规范](docs/data-format.md#组件参数量及兼容策略)。

### Benchmark 成绩的推理档位

`effort` 原样保留来源档位与大小写，缺失不等于默认值；其他条件保留在 `variant` 等字段。见[档位规范](docs/data-format.md#推理档位)。

### Benchmark 成绩的成本

`cost` 与 `cost_unit` 成对提供，可用 `cost_source` 单独溯源；不同计费口径不混用。它们与 `effort` 是 ModelAtlas 扩展，严格上游消费者须显式处理。见[成本规范](docs/data-format.md#benchmark-成绩的成本)。

### 数据校验

每次修改 TOML 后运行语法检查及构建，并按改动运行测试；还须人工核对来源与条件。见[检查范围与测试命令](docs/development.md)。

## 更多文档

- [网页、图表与 GitHub Pages 发布](docs/publishing.md)
- [Models.dev 自动同步与翻译](docs/models-dev-sync.md)
- [开放权重模型参数量收集状态](docs/model-parameters-status.md)
- [评测来源、成本字段与实验口径](docs/benchmark-sources.md)
- [历史 Benchmark 版本核验记录](docs/benchmark-version-audit.md)

自动同步每小时检查上游，导入后重建并校验成绩汇总。新模型基本字段合法即可导入，未通过校验或无法唯一映射的上游成绩逐条跳过并报告。已有模型只更新基本信息，有翻译的描述保留待人工核验。历史执行报告不再单独维护，仍有影响的限制集中在[待核实事项](docs/review-notes.md)。
