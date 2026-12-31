---
name: logo-maintenance
description: Review and maintain ModelAtlas benchmark, lab and model-brand logos when models are added, assets are missing, branding changes, or mappings are questioned. Research identities and rights online; use offline scripts to validate and publish.
---

# Logo 维护

先读仓库 AGENTS.md、docs/logos.md、docs/logo-coverage.md。处理模型研发机构、模型品牌、Benchmark 项目及发布机构；不把 API 服务商、母公司或模型基座当作开发机构，也不修改模型资料、分数及版本。

1. 用 Python tomllib 读取所有 `models/<lab>/<model-id>.toml`，按真实路径和存在的 `family` 字段列出机构、家族、模型。与 `logos/logos.toml` 和核验清单比较，优先补新增及缺失品牌；不能由名称模糊猜测。
2. 逐机构及品牌查官网、品牌指南、媒体包、官方仓库，确认当前标识和身份。按实际品牌主体选择唯一分类目录：模型品牌/家族/独立模型 → `logos/models/`；研发机构、研究实验室、企业、开源组织、API 服务商、推理及托管平台 → `logos/organizations/`；Benchmark 项目、评测机构、评测平台及排行榜 → `logos/benchmarks/`。同一标识只存一份，跨类型引用复用映射；评测回退不改变资源分类，主文件与变体必须同目录。可参考 Lobe Icons、Models.dev 和 Simple Icons，但核对实际素材来源、许可、官方视觉与商标指南；保留原许可及版权声明。收录门槛只看素材真实可追溯、身份与映射准确，授权状况只记录不拦截：开源许可或官方条款明确允许识别性使用的标 `rights = "clear"`；真实但授权未明确的用 `license = "UNCONFIRMED: ..."`、`rights = "unconfirmed"`；条款明确禁止使用或再分发、或须审批而未获批准的用 `license = "RESTRICTED: ..."`、`rights = "restricted"`，并在 notes 记录条款依据与撤除条件。`license_url` 指向实际查阅的官方来源/条款。不得声称已获得授权，不因放宽而伪造、重绘或改色；如权利人明确异议或更新禁止条款，撤除相关资源与映射。
3. 优先独立、原色、透明的 SVG；不重绘、不改色。必要时选官方高清透明 PNG，不放大冒充高清，不包装位图为 SVG。仅使用被动自包含的安全 SVG，拒绝脚本、外部引用和不安全 CSS。保留官方变体及各自来源；无独立 logo 时按已核实的机构映射回退，不重复写同一图。模型展示统一按 `[models]`（完整模型 ID 覆盖）→ `[families]`（精确 `<lab>/<family>`）→ `[labs]`（机构回退）解析；允许跨目录复用（如 `organizations/deepseek.svg` 直接用于 `deepseek/deepseek` 家族），不改资源分类、不复制文件、不新增重复 ID。家族没有独立标识但有已核实品牌 Logo 或机构 Logo 时直接复用，不写与机构回退重复的冗余 `[families]` 条目；不为每个版本建映射，只有版本专属图形（如 Mistral 品牌页按精确型号标注的像素图标）或来源明确标注另一产品品牌的型号才写 `[models]` 覆盖并附来源 URL。
4. 每完成一批，记录官网、资产出处、许可、精确映射（新增/修改/删除及依据 URL）、被否决的同名或疑似品牌候选和真正未覆盖原因到 `docs/logo-coverage.md`。检查确实新增/变更的家族，不自动覆盖已核实素材；同内容复用 ID。新增或调整 `logos/logos.toml`，并只把资源放入对应分类目录。未确认的映射省略。严禁按名称相似、基座权重仓库或 API 文档托管关系推断品牌：同名不同企标识不混用（如 Deepgram Nova 不能复用 Amazon Nova 图标），母公司/集团图标不自动充当旗下模型品牌 Logo，基座微调模型不挂基座品牌 Logo。家族统计区分独立家族 Logo、品牌 Logo 复用、机构 Logo 回退、真正缺失：正常品牌复用和机构回退不算缺失，只有 `missing.families`（与 `family_stats.missing` 一致）才是真正缺失；独立家族 Logo 覆盖率与最终可用率分开报告，不为追求覆盖率做不准确映射。
5. 运行 `python3 scripts/validate.py`、`python3 scripts/build.py`、`python3 scripts/validate.py --check-results`、`python3 scripts/logo_coverage.py`、现有 Python 和 Web 测试。确认构建后的 `logos.json` 每个资源都有 `category`，源文件与发布路径一致，旧扁平路径兼容别名可用。实际用浏览器渲染新资产，逐一检查 24/32/48px 浅/深背景、比例、清晰度、透明可见性、品牌匹配；单色图应使用可读底色，不自行改官方色。临时预览不提交。
6. 再核对默认分支最新状态，保证无关模型、Benchmark 和已有映射未改；按用户要求提交 PR，不擅自合并或公开额外素材。不运行来自素材库的代码，不创建自动爬虫；联网识别由 Agent 完成。

构建不访问网络，不能替代品牌授权和图形真实性核验。真正缺失为正常状态，客户端自行使用占位图；不要为了消除缺失或独立标识空缺而伪造、凑数或误映射品牌。

7. 新增或修改 SVG 按 [SVG 尺寸与可见边界规范](../../../docs/logos.md#svg-尺寸与可见边界规范) 执行：根无固定宽高或尺寸 CSS，正方形有效 viewBox，保留原始坐标和品牌安全区域，以现有 OpenAI Blossom 实际渲染为基准，用 Alpha 外接边界、墨量密度和有限光学居中差异化确定留白；不要套统一填充比例或裁掉官方安全区域，OpenAI 两版保持原始视觉与文件。先运行 `scripts/normalize_logos.py` 预览再按路径 `--apply`，并用 `--check` 以及 `scripts/validate.py --check-logo-render` 实际渲染校验。16/24/32/48/64px 实际渲染、统一容器浅深色前后对比并核对变体、细线、长字标和重心；不重绘或栅格化原 SVG、不修改 PNG、映射或来源。
