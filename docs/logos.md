# ModelAtlas 统一 Logo 索引

[文档导航](README.md) · [逐机构核验清单](logo-coverage.md)

## 源数据与解析

- `logos/logos.toml`：统一资源索引、元数据、精确映射及来源；所有 `file`、`variants` 和 `variant_sources` 之外的本地路径均相对于 `logos/`。
- `logos/models/`：模型品牌、模型家族及独立模型标识。
- `logos/organizations/`：模型研发机构、研究实验室、企业、开源研究组织、API 服务商、推理及托管平台。
- `logos/benchmarks/`：Benchmark 评测项目、评测机构、评测平台及排行榜。
- 资源主分类由物理目录唯一决定，`logos.toml` 不重复维护分类字段；构建写入 JSON 的 `category` 为 `model`、`organization` 或 `benchmark`。
- 资源 ID 为小写英文及连字符，不为每个模型版本复制图片。主文件与所有变体必须位于同一分类目录，禁止直接放在 `logos/` 根目录或新增未定义目录。
- 机构以模型路径的一级目录为键；模型品牌以 `<lab>/<family>` 为键，family 必须来自对应 TOML 中的真实值。无 family 或新 family 可以回退机构，不根据模型标题猜测。
- 不改变任何模型/Benchmark 源数据。机构别名只有在确认实际身份时才可复用同一个资源 ID；同名品牌不是同一机构。
- 模型展示优先级统一为：1. `[models]`（完整模型稳定 ID 的人工覆盖）→ 2. `[families]`（精确 `<lab>/<family>`）→ 3. `[labs]`（研发机构回退），全缺返回 JSON null。不需要为每个模型版本建映射：只有版本专属图形或来源明确的品牌差异版本才写 `[models]`。
- 模型家族不要求拥有独立 Logo。不同分类目录中的资源可以被家族直接复用：例如 `logos/organizations/deepseek.svg` 可通过 `[labs]` 回退或 `[families]` 映射用于 `deepseek/deepseek`，不需要复制到 `logos/models/`。家族映射引用 `organizations/` 中的机构/训练机构标识（如 `thenlper/gte` → `damo`）也同样有效。
- 不根据名称相似性、基座权重仓库或 API 文档托管关系推断品牌关系；不将母公司 Logo 自动视为旗下所有模型的品牌 Logo；同名不同企的品牌标识不得混用。没有已核实的独立家族图形时，直接用已核实的模型品牌 Logo 或机构 Logo 回退，不写与机构回退重复的多余家族条目。
- 同一 Logo 可被多个机构、模型或评测映射引用，但只存储一份；引用不改变资源自身分类。评测主办方回退、模型机构回退、品牌复用或服务商复用都不用于推断分类。

示例（仅说明结构）：

```toml
[logos.example]
name = "Example"
file = "organizations/example.svg"
website = "https://example.org/"
source = "https://example.org/brand/example.svg"
license = "MIT; trademark rights remain with owner"
rights = "clear"
license_url = "https://example.org/brand/"
notes = "已核实图标来源，仅用于描述性识别。"

[logos.example-restricted]
name = "Example Restricted"
file = "models/example-restricted.svg"
website = "https://example.org/"
source = "https://example.org/brand/official.svg"
license = "RESTRICTED: 官方条款禁止未经授权复制；仅作描述性识别"
rights = "restricted"
license_url = "https://example.org/terms"
notes = "依据服务条款商标条款；收到权利人异议或条款更新即撤除。"

[logos.example.variants]
dark = "organizations/example-dark.svg"

[labs]
example = "example"

[families]
"example/specific-family" = "example-restricted"

[models]
"example/specific-model" = "example"

[benchmarks]
"example-benchmark" = "example-restricted"
```

`rights` 是权利状态的记录，不是授权结论：

| rights | 含义 |
| --- | --- |
| `clear` | 开源许可或官方条款明确允许该识别性使用，许可文本已记录 |
| `unconfirmed` | 素材真实、身份已核验，但再分发授权未确认（`license` 以 `UNCONFIRMED:` 开头） |
| `restricted` | 官方条款明确禁止复制/使用，或须批准而未获批准；仍按描述性识别收录（`license` 以 `RESTRICTED:` 开头） |
| 省略 | 未分级；不得据此推断许可状态 |

`restricted` 必须同时提供 `notes` 记录条款依据和撤除条件，否则构建失败；`license` 以 `RESTRICTED:` 开头时也必须标注 `rights = "restricted"`。

如无变体则省略 variants。变体文件采用 `<id>-dark.svg`、`<id>-light.png` 或 `<id>-monochrome.svg` 等，元数据 notes 记录具体变体的实际下载地址和适用条件；variant_sources 可为每个变体提供精确来源 URL。`preferred_background` 是默认素材实际小尺寸渲染观察的对比度提示（light/dark），不是强制改色；客户端选择官方深浅变体优先，否则使用此提示的中性底色。logo 不可用时客户端无需读取其他第三方图标服务。

## 服务商与评测

`provider_catalog` 和 `organization_catalog` 记录确切 ID、名称、文档或官网，以及未收录原因。服务商以 Models.dev 的 ID 和 Android 历史 ID 为准，含点号的键必须加引号。评测机构使用本库稳定 ID，可包含独立榜单维护方。新映射必须先核查身份及图形，不按名称自动匹配。来源快照见[覆盖率](logo-coverage.md)。映射只决定引用关系：评测机构资源仍按品牌主体放入 `benchmarks/`；企业、大学或 API 平台即使被用作主办方回退，也仍属于 `organizations/`。

- `[providers]`、`[organizations]` 和 `[benchmarks]` 都把对象 ID 映射到资源 ID。
- `[benchmark_hosts]` 把没有核实独立标识的评测 ID 映射到评测机构 ID。与直接映射互斥。构建将两种结果合并为 JSON 的 `benchmarks`，保留 `benchmark_hosts` 说明回退。归档 ID 来自 `archive/benchmarks`，只提供图标查询，不恢复成绩或定义。
- `conversion` 可用 original、extracted、traced、ai-assisted、manual。original 允许清理编辑器信息、规范根尺寸或空白，来源可能是图标库。source_format 记录原始载体或转换输入格式，verified_at 是本次素材核查日期，旧记录未确定则不补日期。
- [Explorer 预览](https://chenlongapps.github.io/model-atlas-data/#/logos) 顶部按资源主分类筛选（模型 / 机构与供应商 / Benchmark），并支持按映射类型、格式、处理方式和 ID 检索；分类与搜索可同时生效，状态保存在 URL。打开卡片查看来源、变体、权限与引用（家族引用会标注其覆盖状态），勾选“隐藏对比底板”检查原图对比度。家族统计区展示家族总数、独立家族 Logo、品牌 Logo 复用、机构 Logo 回退、最终可用 Logo、真正缺失六项指标，并可点击或通过“家族状态”下拉框按 `独立标识`（`dedicated`）、`品牌复用`（`brand_reuse`）、`机构回退`（`lab_fallback`）、`真正缺失`（`missing`）筛选；选中状态时展示逐家族卡片（Logo 预览、状态、Logo ID、映射层级、模型数与覆盖差异），点击有 Logo 的家族卡片可打开对应资源详情。筛选状态保存在 URL 的 `family_status` 参数中，可与 `category` 组合。“只看缺失”只列真正缺失对象，品牌复用与机构回退不计为缺失。

## 发布和使用

构建产生 `logos.json` 与 `logos/models/{id}.svg`、`logos/organizations/{id}.svg`、`logos/benchmarks/{id}.svg`（或 `.png`，含可用变体），与模型数据一起发布。源目录与发布目录一致；构建另外在 `logos/{id}.svg` 生成旧扁平路径兼容别名，内容与主资源相同，避免已有外链失效。兼容别名不是源资源，也不进入 `logos.json` 的默认路径。路径均相对于发布根目录（GitHub Pages 通常有项目子路径）。例如：

```js
const base = new URL("https://chenlongapps.github.io/model-atlas-data/");
const index = await fetch(new URL("logos.json", base)).then(r => {
  if (!r.ok) throw new Error("logo index unavailable");
  return r.json();
});
const id = index.models["google/gemma-4-31b-it"];
const asset = id ? index.logos[id] : null;
const src = asset ? new URL(asset.variants?.dark ?? asset.file, base).href : null;
// For a single-color mark without a matching variant, use asset.preferred_background.
// src 为 null 时展示客户端原有文字占位；img 加载失败亦应回退。
```

JSON 字段：

| 字段 | 含义 |
| --- | --- |
| schema_version | 当前为 1 |
| logos | 资源 ID → 元数据、主分类 `category`、路径、许可、`rights` 分级及可选变体 |
| labs | 精确机构 ID → 资源 ID |
| families | 家族级最终映射：`<lab>/<family>` → 解析后的资源 ID 或 null（含品牌复用与机构回退，与 `models` 同样包含全部真实家族键） |
| family_overrides | 源文件 `[families]` 的人工显式家族映射原表：`<lab>/<family>` → 资源 ID |
| overrides | 人工指定的完整模型 ID → 资源 ID |
| models | 所有模型稳定 ID → 最终资源 ID 或 null |
| providers / organizations / benchmarks | 精确对象 ID → 资源 ID，未收录的键省略 |
| benchmark_hosts | 通过主办方回退的评测 ID → 机构 ID |
| catalog | 服务商、评测机构、评测的名称与链接，评测含 archived 标记 |
| family_details | `<lab>/<family>` → 追溯明细对象：`logo`、`status`、`layer`、`model_count`、`model_overrides`、`mixed` |
| family_stats | 家族六指标整数计数：`total`、`dedicated`、`brand_reuse`、`lab_fallback`、`available`、`missing` |
| missing | 六类未覆盖对象 ID 数组；其中 `missing.families` 只含真正缺失的家族（不含正常品牌复用或机构回退） |

### 家族级解析与覆盖统计口径

不改变任何模型源数据中的 `family` 字段，也不改变 `logos.json` 中 `models` 的逐模型解析规则。家族级字段（`families`、`family_details`、`family_stats`）按以下规则派生：

- 家族有效 Logo `logo` 与映射层级 `layer`：默认取 `[families]`（`layer = "families"`），无则取 `[labs]`（`layer = "labs"`）。若家族内所有模型都因 `[models]` 覆盖解析到同一个不同于上述默认值的 Logo，则取该 Logo 且 `layer = "models"`。
- `status` 互斥分为四类，每个家族只属于其中一类：
  - `missing`（真正缺失）：`logo` 为 `null`，所有合理映射均无 Logo。
  - `lab_fallback`（机构 Logo 回退）：`layer == "labs"`，或目标 Logo 被 `[labs]` 使用、或物理 `category == "organization"`（即使由 `[families]` 或统一 `[models]` 覆盖显式引用机构标识，也如实记为机构/组织标识回退）。
  - `brand_reuse`（品牌 Logo 复用）：其余显式/统一覆盖到模型目录资源的情况中，目标 Logo 被多个家族共享、同时用于本家族之外模型的 `[models]` 覆盖、或同时作为服务商 Logo 使用。
  - `dedicated`（独立家族 Logo）：其余显式/统一映射到模型目录资源且未跨家族、跨模型或服务商共享的专属 Logo。
- `model_overrides` 列出该家族内所有带 `[models]` 覆盖的成员模型及其目标 Logo；`mixed` 为布尔值，表示是否有成员模型的最终 `models` Logo 与家族 `logo` 不同。
- 六指标满足恒等式：`dedicated + brand_reuse + lab_fallback = available`，`available + missing = total`。独立家族 Logo 覆盖率（`dedicated / total`）与最终可用 Logo 率（`available / total`）分别计算。

默认文件的 `file` 和 `variants.dark/light/monochrome` 仍是相对路径字符串；主分类 `category` 取 `model`、`organization` 或 `benchmark`，由源物理目录唯一决定。默认元数据 `sha256`（小写十六进制）、`size`（字节）、`format`（svg 或 png）位于资源对象，变体对应字段取自 `variant_info[theme]`。ID 是 logos 对象的键。Android 应容忍未知字段和旧版缺省值，按路径解析、校验并缓存，不能按 ID 拼接扩展名。例如：

```js
const mark = index.logos[index.providers?.["openrouter"]]
if (mark) {
  const path = mark.variants?.dark ?? mark.file
  const info = mark.variants?.dark ? mark.variant_info.dark : mark
  const url = new URL(path, "https://chenlongapps.github.io/model-atlas-data/")
  console.log(url.href, info.format, info.sha256, info.size)
}
```

单色图在深色界面可能不可见。优先使用对应主题变体，否则使用 preferred_background 的底板，缺省为浅色。保持比例，不做自动着色。SVG 应通过支持 viewBox、蒙版、裁剪、渐变及 currentColor 的解码器加载。图标库许可和品牌使用许可分别核查。

Web Explorer 现使用同一索引与本地路径，缺失或加载失败回退至带提示的中性机构缩写占位（非真实品牌图标）；图表不再请求第三方 Logo 服务。Android 可直接解析 models 和 logos；选择 dark/light 变体后按相对路径加载。只有存在可核验的官方变体才提供，单色标识若与背景对比不足，使用原色和适当中性底色或文字占位。

`manifest.json` 的 `logo_files` 包含 logo 索引、所有资产和版权说明文件的 SHA-256/size；`logo_version` 是规范化 logo_files 对象的 SHA-256。它们与现有 v1 的 files/data_version 并列，**不改变旧 Android 严格文件清单和数据版本算法**。Logo-only 修改不会强迫旧客户端重新下载模型和 Benchmark。

## 校验与版权

运行 `python3 scripts/validate.py`、`python3 scripts/build.py` 后检查 dist。构建验证 TOML、文件、ID、映射、重复字节、未引用资产、安全 SVG、PNG 文件结构和输出目录；并要求所有资源位于 `models/`、`organizations/`、`benchmarks/` 之一，拒绝根目录图片、未定义或嵌套分类目录、路径越界、主文件与变体跨目录、未引用或孤立文件。生成的 `logos.json` 路径必须与发布文件（含旧扁平兼容别名）一致。生成 manifest 时再检查索引和文件字节，不允许陈旧或额外资源混入发布。浮点图形/浏览器实际显示及商标、授权关系须人工核实。单独使用 `python3 scripts/build.py --json-only --output /path/to/new-release` 避免旧资源遗留。

所有标志的商标权、版权及品牌规范归相应权利人。仅用于识别模型及发布机构，不暗示合作、认可或商标授权。第三方图标库的代码/资产许可不是商标许可，也不是矢量化官方商标的通用授权。

收录依据为真实来源与精确身份。条款限制使用或要求事先批准的资源标为 restricted，在覆盖率报告单独列出，收到权利人异议及时撤除。来源可信而授权未明确时标记 UNCONFIRMED 与 unconfirmed。clear 记录具体文件许可，不保证所有商标场景均获许可。转换不改变权利状态。见[第三方许可声明](third-party-notices.txt)。

按[维护技能](../.agents/skills/logo-maintenance/SKILL.md)核验，更新后运行 `python3 scripts/build.py` 和 `python3 scripts/logo_coverage.py`。后者仅更新报告中历史核验记录之前的内容，清单和来源快照须随外部目录变更复核。使用 Chrome 在浅深底色按 24、32、48、128 px 对照检查，保留原色及安全间距。横向字标如 Orion LLMs、Substrate AI 小尺寸文字较难辨认，客户端可同时展示名称。

## SVG 尺寸与可见边界规范

- 根 `<svg>` 不携带 `width`、`height` 或内联 CSS 的固定显示尺寸。客户端明确设置容器尺寸，并使用等比 contain，不拉伸。
- 必须有合法正方形 `viewBox`（四个有限数字，宽高大于零）；负原点及任意原始坐标单位有效，不强制 24、512 或 1024。只规范画布，不修改原始路径坐标、颜色、线宽、渐变、蒙版、图形比例和内部位置。
- 使用 OpenAI 官方 Blossom 独立标志（`organizations/openai.svg`，以及 `openai-dark.svg`）作为库内视觉标尺，而非规定其他品牌必须采用 OpenAI 的官方安全区。[OpenAI 品牌指南](https://openai.com/brand/) 要求保留完整文件中的安全区，不裁切、不变形或改色。当前两版 SVG 的 `viewBox="0 0 716 716"`；在透明 1024px 画布实际渲染，可见最长边 508px（49.61%），四侧各 258px（25.20%），几何中心与 Alpha 视觉重心均为 (50%, 50%)，Alpha 加权墨量约占画布 9.03%。两版均保持原文件不变。
- 用 Alpha>0 的全部像素确定可见外接框和四边留白，另用 Alpha 权重计算墨量与重心；不能把透明空白、带透明度的抗锯齿边缘当成实心。墨量密度 = Alpha 加权面积 / 可见最长边的平方，细线、镂空、细长字标因此不会按实心方块处理。
- 视觉目标随图形变化：以实测 OpenAI 占比乘以（OpenAI 密度 / 当前密度）的五次方根，限制在标尺的 0.86–1.42 倍；极狭长（短边/长边 <0.22）的标志可达 1.53 倍。通常实心、紧凑、带底板图形约占 43–48%，普通标志约 47–55%，细线或细长标志约 55–70%（极狭长约可达 76%）。这些是可复核的光学参考，非品牌强制规范；颜色、负形、图案复杂度和小尺寸可辨识度还须实际目视确认。
- 先以几何边界定位，视需要向 Alpha 重心轻调 25% 的差距，且每轴最多移动新画布边长的 2.5%。不把强烈不对称的标志强行数学居中；保留图形内部构图。保持官方底板、图形及内置安全区，默认按 viewBox 等比扩展；已有符合规范的官方 OpenAI、ElevenLabs、AssemblyAI、Fish Audio 全部保留原画布。其他明确规定安全区的品牌应单独核实并纳入保护，不能为追求统一裁掉原始留白。矩形画布在不缩减安全区域的前提下扩展为正方形。
- 原始 viewport 百分比长度、裁剪或滤镜依赖时，在必要情况下保留一个原始坐标和尺寸的内部 SVG viewport，并在外层使用无固定宽高的正方形 viewBox；不可随意删除内部 width/height。只有实际渲染比较确认必要时使用这一组合。默认和深浅变体按相同的 Alpha 几何规则分别测量，核对占比、边界及重心是否一致；当变体几何确实不同，保留其真实比例并报告差异，不改色重绘。
- 新收集、官方提取或从 PNG 矢量化得到的 SVG 同样适用；不允许位图嵌入、重新描摹既有 SVG、降低路径精度、外链或主动内容。PNG 原样维护。

### 工具和验收

基础 `python3 scripts/validate.py` / 构建检查根显示尺寸、正方形 viewBox 和原有安全约束。视觉维护脚本仅需系统 librsvg 2（Linux: `librsvg2-2`，macOS: `brew install librsvg`）与 Cairo 和 Python Pillow（`python3 -m pip install Pillow`）；不增加运行时依赖，也不联网渲染。

```sh
python3 scripts/normalize_logos.py                         # 预览拟调整数量，不写入
python3 scripts/normalize_logos.py --apply                # 全部通过检查才写入
python3 scripts/normalize_logos.py --apply logos/models/example.svg
python3 scripts/normalize_logos.py --check                 # 渲染并检查非空，光学指标只警告
python3 scripts/validate.py --check-results --check-logo-render
```

`--report /tmp/logo-normalization.json` 可输出逐文件检查记录（含目标占比、前后边界中心、Alpha 重心、四侧留白、墨量及保留原因）；CLI 同时打印 OpenAI 自动测量结果，检查深浅变体偏差并警告。勿提交临时报告、预览图或缓存。每批修改前后在显式 16/24/32/48/64px 容器对照浅深背景；检查原色、比例、内部细节、可见边界和主题变体。复跑 `--apply` 应没有任何变更。发现无法确定的 viewport 依赖、品牌安全区域或渲染差异，保留原始图形、单独复核，不强制裁剪。Wordmark 在小尺寸的可读性不等于几何不合格。
