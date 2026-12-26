# 机构与模型品牌 Logo

[文档导航](README.md) · [逐机构核验清单](logo-coverage.md)

## 源数据与解析

- `logos/`：本地安全静态 SVG 或 PNG；资源 ID 为小写英文及连字符，不为每个模型版本复制图片。
- `logos.toml`：资源元数据、精确映射及来源。机构以模型路径的一级目录为键；模型品牌以 `<lab>/<family>` 为键，family 必须来自对应 TOML 中的真实值。无 family 或新 family 可以回退机构，不根据模型标题猜测。
- 不改变任何模型/Benchmark 源数据。机构别名只有在确认实际身份时才可复用同一个资源 ID；同名品牌不是同一机构。
- `[models]`（可选）使用完整模型稳定 ID 覆盖；之后依次尝试 `[families]`、`[labs]`，全缺返回 JSON null。没有独立标识的各版本只用机构标识。

示例（仅说明结构）：

```toml
[logos.example]
name = "Example"
file = "example.svg"
website = "https://example.org/"
source = "https://example.org/brand/example.svg"
license = "MIT; trademark rights remain with owner"
rights = "clear"
license_url = "https://example.org/brand/"
notes = "已核实图标来源，仅用于描述性识别。"

[logos.example-restricted]
name = "Example Restricted"
file = "example-restricted.svg"
website = "https://example.org/"
source = "https://example.org/brand/official.svg"
license = "RESTRICTED: 官方条款禁止未经授权复制；仅作描述性识别"
rights = "restricted"
license_url = "https://example.org/terms"
notes = "依据服务条款商标条款；收到权利人异议或条款更新即撤除。"

[logos.example.variants]
dark = "example-dark.svg"

[labs]
example = "example"

[families]
"example/specific-family" = "example"

[models]
"example/specific-model" = "example"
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

## 发布和使用

构建产生 `logos.json` 与 `logos/{id}.svg` / `logos/{id}.png`（及可用变体），与模型数据一起发布。路径均相对于发布根目录（GitHub Pages 通常有项目子路径）。例如：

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
| logos | 资源 ID → 元数据、路径、许可、`rights` 分级及可选变体 |
| labs | 精确机构 ID → 资源 ID |
| families | 精确 `<lab>/<family>` → 资源 ID |
| overrides | 人工指定的完整模型 ID → 资源 ID |
| models | 所有模型稳定 ID → 最终资源 ID 或 null |

Web Explorer 现使用同一索引与本地路径，缺失或加载失败回退至带提示的中性机构缩写占位（非真实品牌图标）；图表不再请求第三方 Logo 服务。Android 可直接解析 models 和 logos；选择 dark/light 变体后按相对路径加载。只有存在可核验的官方变体才提供，单色标识若与背景对比不足，使用原色和适当中性底色或文字占位。

`manifest.json` 的 `logo_files` 包含 logo 索引、所有资产和版权说明文件的 SHA-256/size；`logo_version` 是规范化 logo_files 对象的 SHA-256。它们与现有 v1 的 files/data_version 并列，**不改变旧 Android 严格文件清单和数据版本算法**。Logo-only 修改不会强迫旧客户端重新下载模型和 Benchmark。

## 校验与版权

运行 `python3 scripts/validate.py`、`python3 scripts/build.py` 后检查 dist。构建验证 TOML、文件、ID、映射、重复字节、未引用资产、安全 SVG、PNG 文件结构和输出目录；生成 manifest 时再检查索引和文件字节，不允许陈旧或额外资源混入发布。浮点图形/浏览器实际显示及商标、授权关系须人工核实。单独使用 `python3 scripts/build.py --json-only --output /path/to/new-release` 避免旧资源遗留。

所有标志的商标权、版权及品牌规范归相应权利人。仅用于识别模型及发布机构，不暗示合作、认可或商标授权。第三方图标库的代码/资产许可不是商标许可，也不是矢量化官方商标的通用授权。

收录门槛只看**素材是否真实可追溯**与**身份是否准确**：官方页面、官方媒体包或官方仓库的原始素材，身份、品牌版本与映射经核验即可收录，授权状况只记录、不拦截。素材真实但授权未明确的，`license` 写 `UNCONFIRMED:`，`license_url` 指向实际查阅的官方来源或条款；条款明确禁止或须批准而未获批准的，`license` 写 `RESTRICTED:` 并标注 `rights = "restricted"`，同时在 `notes` 记录条款依据。两者都不得表述为已获许可。

`restricted` 资产属于有意的风险承担：官方条款仍可能构成合同约束，权利人可要求撤除；收到明确限制、异议或条款更新时应立即移除相关资源与映射，无需等待确认。此项不改变图形真实性与身份规则——不重绘、不改色、不放大位图冒充高清、不把位图包装成 SVG、不用个人头像或其他公司标识顶替、不能用第三方图标库绕开明确限制。保留每个实际素材的来源、许可说明和必要版权文本；Lobe Icons、Models.dev、Simple Icons 等素材如被采用，见[第三方许可声明](third-party-notices.txt) 及 `logos.toml` 中的逐项记录；需要其他用途时请自行取得相应品牌权利。

后续维护遵循 [Logo 维护 Skill](../.agents/skills/logo-maintenance/SKILL.md)，按真实来源逐项核验而不是自动猜测或批量拷贝图标库。
