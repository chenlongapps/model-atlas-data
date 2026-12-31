# Logo 覆盖率与核验清单

由 `python3 scripts/build.py && python3 scripts/logo_coverage.py` 更新。历史核查保留在下方，当前映射以 `logos/logos.toml` 为准。

| 类别 | 总数 | 已覆盖 | 缺失 | 覆盖率 |
|---|---:|---:|---:|---:|
| 模型研发机构 | 152 | 135 | 17 | 88.82% |
| 模型家族（最终可用 Logo） | 537 | 519 | 18 | 96.65% |
| API 服务商 | 344 | 341 | 3 | 99.13% |
| 评测机构及榜单维护方 | 38 | 38 | 0 | 100.00% |
| 评测项目（含主办方回退） | 186 | 179 | 7 | 96.24% |
| 模型实际展示 | 1208 | 1187 | 21 | 98.26% |
| 现行评测 | 186 | 179 | 7 | 96.24% |
| 归档评测 | 0 | 0 | 0 | — |
| 评测独立标识 | 186 | 58 | 128 | 31.18% |

家族分母为真实 lab/family 组合，不含无 family 的模型。模型家族的「已覆盖/缺失」按最终可用 Logo/真正缺失统计，正常品牌复用和机构回退不计为缺失。评测按定义 ID 计数，含历史版本。评测机构为人工核验的独立目录，包含联办方和有成绩来源的榜单维护方，不把全部来源域名当作主办机构。

- 499 个资源 ID，默认 SVG 473（94.79%），PNG 26。含变体共 524 个文件，合计 6,235,619 字节。
- 主分类：模型 56，机构与供应商 406，Benchmark 37；合计 499，每个资源仅计一个主分类。
- 默认 SVG 中官方原图 80，其他原图 316，提取 25，自动描摹 10，AI 辅助 42，人工重建 0。
- 额外变体 dark 25，light 0，monochrome 0。默认文件不重复计入变体。原图允许无损清理，不表示拥有商标授权。
- 来源按资源 ID 统计，Models.dev 250，品牌站点、官方仓库或发布渠道 179，Lobe Icons 65，其他第三方 4，Simple Icons 1。
- 权利状态按资源 ID 统计，clear 329，unconfirmed 112，restricted 58。

## 家族 Logo 覆盖率与判定规则

| 指标 | 数量 | 占家族总数比例 | 含义 |
|---|---:|---:|---|
| 家族总数 | 537 | 100.00% | 实际存在的 lab/family 组合（不含无 family 的模型） |
| 独立家族 Logo | 25 | 4.66% | 使用本家族专属、未与其他家族或服务商共享的模型目录 Logo |
| 品牌 Logo 复用 | 118 | 21.97% | 使用对应模型品牌 Logo（含多家族共享品牌及已核实发布品牌图标复用） |
| 机构 Logo 回退 | 376 | 70.02% | 使用研发机构或训练机构 Logo 回退（含显式引用机构目录资源） |
| 最终可用 Logo | 519 | 96.65% | 独立家族 Logo、品牌 Logo 复用、机构 Logo 回退三者之和 |
| 真正缺失 | 18 | 3.35% | 家族映射、统一模型覆盖与机构回退均无法找到 Logo 的家族 |

- 独立家族 Logo 覆盖率：**25/537（4.66%）**；最终可用 Logo 率：**519/537（96.65%）**。两者分别计算。
- 恒等式：独立家族 Logo 25 + 品牌 Logo 复用 118 + 机构 Logo 回退 376 = 最终可用 519；最终可用 519 + 真正缺失 18 = 家族总数 537。每个家族只进入一个状态桶，不重复计数。

解析优先级与资源复用规则：

1. 单个模型的展示 Logo 优先级为 `[models]`（完整模型 ID 覆盖）→ `[families]`（`<lab>/<family>`）→ `[labs]`（机构回退），全缺为 `null`。
2. 家族级有效 Logo 默认取 `[families]`，无则取 `[labs]`；若家族内所有模型都因 `[models]` 覆盖解析到同一个不同于默认值的 Logo，则家族有效 Logo 取该值、映射层级记为 `models`。
3. 映射可以跨目录引用资源（例如家族映射或机构回退引用 `logos/organizations/deepseek.svg`），不移动源文件、不复制图片、不新增资源 ID，资源 `category` 只由物理目录决定。
4. 状态互斥判定：无有效 Logo 为「真正缺失」；经 `[labs]` 回退、或目标 Logo 本身是机构映射/机构目录资源时为「机构 Logo 回退」；其余显式映射中，若目标 Logo 被多个家族共享、同时用于其他模型的 `[models]` 覆盖、或兼作服务商资源，记为「品牌 Logo 复用」，否则为「独立家族 Logo」。
5. 「映射层级」表示给出家族有效 Logo 的映射表；部分模型另有 `[models]` 覆盖时，末列给出覆盖数量与目标，精确模型映射仍以 `logos.json` 的 `models` 为准。

### 全部家族映射追溯表

| 家族 | 状态 | Logo ID | Logo 名称 | 资源主分类 | 映射层级 | 模型数 | 模型级覆盖说明 |
|---|---|---|---|---|---|---:|---|
| `abacusai/dracarys` | 机构 Logo 回退 | `abacusai` | Abacus.AI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `abacusai/smaug-flash` | 机构 Logo 回退 | `abacusai` | Abacus.AI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `affine/affine` | 机构 Logo 回退 | `affine` | Affine | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `ai21/jamba-large` | 机构 Logo 回退 | `ai21` | AI21 Labs | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `ai21/jamba-mini` | 机构 Logo 回退 | `ai21` | AI21 Labs | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `aion-labs/aion` | 机构 Logo 回退 | `aion-labs` | Aion Labs | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `aion-labs/aion-mini` | 机构 Logo 回退 | `aion-labs` | Aion Labs | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `aion-labs/aion-rp` | 机构 Logo 回退 | `aion-labs` | Aion Labs | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `aisingapore/sea-lion` | 机构 Logo 回退 | `aisingapore` | AI Singapore | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `aleph-alpha/kolibri` | 机构 Logo 回退 | `aleph-alpha` | Aleph Alpha | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `alibaba/gte` | 机构 Logo 回退 | `alibaba` | Alibaba Group | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `alibaba/happyhorse` | 独立家族 Logo | `happyhorse` | HappyHorse | model（models/） | [families] 家族映射 | 2 | 无 |
| `alibaba/happywan` | 独立家族 Logo | `happywan` | HappyWan | model（models/） | [families] 家族映射 | 2 | 无 |
| `alibaba/qwen` | 品牌 Logo 复用 | `qwen` | Qwen | model（models/） | [families] 家族映射 | 27 | 无 |
| `alibaba/qwen-asr` | 品牌 Logo 复用 | `qwen` | Qwen | model（models/） | [families] 家族映射 | 3 | 无 |
| `alibaba/qwen-asr-flash` | 品牌 Logo 复用 | `qwen` | Qwen | model（models/） | [families] 家族映射 | 4 | 无 |
| `alibaba/qwen-audio` | 品牌 Logo 复用 | `qwen` | Qwen | model（models/） | [families] 家族映射 | 1 | 无 |
| `alibaba/qwen-coder` | 品牌 Logo 复用 | `qwen` | Qwen | model（models/） | [families] 家族映射 | 5 | 无 |
| `alibaba/qwen-coder-flash` | 品牌 Logo 复用 | `qwen` | Qwen | model（models/） | [families] 家族映射 | 1 | 无 |
| `alibaba/qwen-coder-plus` | 品牌 Logo 复用 | `qwen` | Qwen | model（models/） | [families] 家族映射 | 1 | 无 |
| `alibaba/qwen-decision` | 机构 Logo 回退 | `alibaba` | Alibaba Group | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `alibaba/qwen-embedding` | 品牌 Logo 复用 | `qwen` | Qwen | model（models/） | [families] 家族映射 | 5 | 无 |
| `alibaba/qwen-embedding-flash` | 品牌 Logo 复用 | `qwen` | Qwen | model（models/） | [families] 家族映射 | 1 | 无 |
| `alibaba/qwen-flash` | 品牌 Logo 复用 | `qwen` | Qwen | model（models/） | [families] 家族映射 | 6 | 无 |
| `alibaba/qwen-image` | 品牌 Logo 复用 | `qwen` | Qwen | model（models/） | [families] 家族映射 | 4 | 无 |
| `alibaba/qwen-image-pro` | 品牌 Logo 复用 | `qwen` | Qwen | model（models/） | [families] 家族映射 | 2 | 无 |
| `alibaba/qwen-image-turbo` | 品牌 Logo 复用 | `qwen` | Qwen | model（models/） | [families] 家族映射 | 1 | 无 |
| `alibaba/qwen-max` | 品牌 Logo 复用 | `qwen` | Qwen | model（models/） | [families] 家族映射 | 11 | 无 |
| `alibaba/qwen-mt-plus` | 品牌 Logo 复用 | `qwen` | Qwen | model（models/） | [families] 家族映射 | 1 | 无 |
| `alibaba/qwen-omni` | 品牌 Logo 复用 | `qwen` | Qwen | model（models/） | [families] 家族映射 | 3 | 无 |
| `alibaba/qwen-omni-flash` | 品牌 Logo 复用 | `qwen` | Qwen | model（models/） | [families] 家族映射 | 2 | 无 |
| `alibaba/qwen-plus` | 品牌 Logo 复用 | `qwen` | Qwen | model（models/） | [families] 家族映射 | 4 | 无 |
| `alibaba/qwen-reranker` | 品牌 Logo 复用 | `qwen` | Qwen | model（models/） | [families] 家族映射 | 3 | 无 |
| `alibaba/qwen-tts` | 品牌 Logo 复用 | `qwen` | Qwen | model（models/） | [families] 家族映射 | 2 | 无 |
| `alibaba/qwen-tts-flash` | 品牌 Logo 复用 | `qwen` | Qwen | model（models/） | [families] 家族映射 | 2 | 无 |
| `alibaba/qwen-tts-plus` | 品牌 Logo 复用 | `qwen` | Qwen | model（models/） | [families] 家族映射 | 2 | 无 |
| `alibaba/qwen-turbo` | 品牌 Logo 复用 | `qwen` | Qwen | model（models/） | [families] 家族映射 | 1 | 无 |
| `alibaba/qwen-vl` | 品牌 Logo 复用 | `qwen` | Qwen | model（models/） | [families] 家族映射 | 5 | 无 |
| `alibaba/qwen-vl-flash` | 品牌 Logo 复用 | `qwen` | Qwen | model（models/） | [families] 家族映射 | 1 | 无 |
| `alibaba/qwen-vl-max` | 品牌 Logo 复用 | `qwen` | Qwen | model（models/） | [families] 家族映射 | 1 | 无 |
| `alibaba/qwen-vl-plus` | 品牌 Logo 复用 | `qwen` | Qwen | model（models/） | [families] 家族映射 | 2 | 无 |
| `alibaba/qwq` | 品牌 Logo 复用 | `qwen` | Qwen | model（models/） | [families] 家族映射 | 2 | 无 |
| `alibaba/tongyi-embedding-vision` | 机构 Logo 回退 | `alibaba` | Alibaba Group | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `alibaba/tongyi-embedding-vision-flash` | 机构 Logo 回退 | `alibaba` | Alibaba Group | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `alibaba/wan` | 独立家族 Logo | `wan` | Wan | model（models/） | [families] 家族映射 | 4 | 无 |
| `alibaba/z-image-turbo` | 机构 Logo 回退 | `alibaba` | Alibaba Group | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `allenai/molmo` | 机构 Logo 回退 | `allenai` | Ai2 | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `allenai/olmocr` | 机构 Logo 回退 | `allenai` | Ai2 | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `amazon/ergo` | 机构 Logo 回退 | `amazon` | Amazon | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `amazon/nova-lite` | 品牌 Logo 复用 | `nova` | Nova | model（models/） | [families] 家族映射 | 4 | 无 |
| `amazon/nova-micro` | 品牌 Logo 复用 | `nova` | Nova | model（models/） | [families] 家族映射 | 2 | 无 |
| `amazon/nova-premier` | 品牌 Logo 复用 | `nova` | Nova | model（models/） | [families] 家族映射 | 1 | 无 |
| `amazon/nova-pro` | 品牌 Logo 复用 | `nova` | Nova | model（models/） | [families] 家族映射 | 2 | 无 |
| `amazon/titan-embed` | 机构 Logo 回退 | `amazon` | Amazon | organization（organizations/） | [labs] 机构映射 | 3 | 无 |
| `anthracite-org/magnum` | 机构 Logo 回退 | `anthracite-org` | Anthracite | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `anthropic/claude-fable` | 品牌 Logo 复用 | `claude` | Claude | model（models/） | [families] 家族映射 | 3 | 无 |
| `anthropic/claude-haiku` | 品牌 Logo 复用 | `claude` | Claude | model（models/） | [families] 家族映射 | 5 | 无 |
| `anthropic/claude-mythos` | 品牌 Logo 复用 | `claude` | Claude | model（models/） | [families] 家族映射 | 3 | 无 |
| `anthropic/claude-opus` | 品牌 Logo 复用 | `claude` | Claude | model（models/） | [families] 家族映射 | 12 | 无 |
| `anthropic/claude-sonnet` | 品牌 Logo 复用 | `claude` | Claude | model（models/） | [families] 家族映射 | 10 | 无 |
| `apodex/apodex-mini` | 机构 Logo 回退 | `apodex` | Apodex | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `arcee-ai/trinity-large` | 机构 Logo 回退 | `arcee-ai` | Arcee AI | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `arcee-ai/trinity-mini` | 机构 Logo 回退 | `arcee-ai` | Arcee AI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `arcee-ai/trinity-nano` | 机构 Logo 回退 | `arcee-ai` | Arcee AI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `assemblyai/assemblyai-tts` | 机构 Logo 回退 | `assemblyai` | AssemblyAI | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `assemblyai/assemblyai-universal` | 机构 Logo 回退 | `assemblyai` | AssemblyAI | organization（organizations/） | [labs] 机构映射 | 3 | 无 |
| `ath-maas/ovis-ocr` | 独立家族 Logo | `ovis` | Ovis | model（models/） | [families] 家族映射 | 1 | 无 |
| `baai/bge` | 机构 Logo 回退 | `baai` | BAAI | organization（organizations/） | [labs] 机构映射 | 3 | 无 |
| `baai/bge-base` | 机构 Logo 回退 | `baai` | BAAI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `baai/bge-large` | 机构 Logo 回退 | `baai` | BAAI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `baai/bge-reranker` | 机构 Logo 回退 | `baai` | BAAI | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `baai/bge-small` | 机构 Logo 回退 | `baai` | BAAI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `baichuan/baichuan-m` | 机构 Logo 回退 | `baichuan` | Baichuan AI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `baidu/cobuddy` | 机构 Logo 回退 | `baidu` | Baidu | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `baidu/ernie` | 品牌 Logo 复用 | `ernie` | ERNIE / 文心 | model（models/） | [families] 家族映射 | 4 | 无 |
| `baidu/ernie-light-dt` | 品牌 Logo 复用 | `ernie` | ERNIE / 文心 | model（models/） | [families] 家族映射 | 1 | 无 |
| `baidu/unlimited-svg` | 机构 Logo 回退 | `baidu` | Baidu | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `baseten/bison` | 机构 Logo 回退 | `baseten` | Baseten | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `baseten/elephant` | 机构 Logo 回退 | `baseten` | Baseten | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `baseten/groundhog` | 机构 Logo 回退 | `baseten` | Baseten | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `baseten/joey` | 机构 Logo 回退 | `baseten` | Baseten | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `baseten/mammoth` | 机构 Logo 回退 | `baseten` | Baseten | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `black-forest-labs/flux` | 机构 Logo 回退 | `black-forest-labs` | Black Forest Labs | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `black-forest-labs/flux-dev` | 机构 Logo 回退 | `black-forest-labs` | Black Forest Labs | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `black-forest-labs/flux-flex` | 机构 Logo 回退 | `black-forest-labs` | Black Forest Labs | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `black-forest-labs/flux-klein` | 机构 Logo 回退 | `black-forest-labs` | Black Forest Labs | organization（organizations/） | [labs] 机构映射 | 3 | 无 |
| `black-forest-labs/flux-kontext-dev` | 机构 Logo 回退 | `black-forest-labs` | Black Forest Labs | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `black-forest-labs/flux-kontext-max` | 机构 Logo 回退 | `black-forest-labs` | Black Forest Labs | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `black-forest-labs/flux-kontext-pro` | 机构 Logo 回退 | `black-forest-labs` | Black Forest Labs | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `black-forest-labs/flux-max` | 机构 Logo 回退 | `black-forest-labs` | Black Forest Labs | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `black-forest-labs/flux-pro` | 机构 Logo 回退 | `black-forest-labs` | Black Forest Labs | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `black-forest-labs/flux-schnell` | 机构 Logo 回退 | `black-forest-labs` | Black Forest Labs | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `black-forest-labs/flux-video` | 机构 Logo 回退 | `black-forest-labs` | Black Forest Labs | organization（organizations/） | [labs] 机构映射 | 4 | 无 |
| `bria/fibo` | 机构 Logo 回退 | `bria` | Bria AI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `butler/cicero` | 机构 Logo 回退 | `butler` | Butler Compute | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `bytedance-seed/coze-turbo` | 机构 Logo 回退 | `bytedance-seed` | ByteDance Seed | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `bytedance-seed/seed` | 机构 Logo 回退 | `bytedance-seed` | ByteDance Seed | organization（organizations/） | [labs] 机构映射 | 6 | 2 个模型覆盖至 `doubao`×2（部分成员显示与家族有效 Logo 不同） |
| `bytedance-seed/seed-code` | 机构 Logo 回退 | `bytedance-seed` | ByteDance Seed | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `bytedance-seed/seed-embedding` | 品牌 Logo 复用 | `doubao` | Doubao | model（models/） | [models] 模型覆盖 | 1 | 1 个模型覆盖至 `doubao`×1 |
| `bytedance-seed/seed-flash` | 品牌 Logo 复用 | `doubao` | Doubao | model（models/） | [models] 模型覆盖 | 1 | 1 个模型覆盖至 `doubao`×1 |
| `bytedance-seed/seed-lite` | 品牌 Logo 复用 | `doubao` | Doubao | model（models/） | [models] 模型覆盖 | 2 | 2 个模型覆盖至 `doubao`×2 |
| `bytedance-seed/seed-mini` | 机构 Logo 回退 | `bytedance-seed` | ByteDance Seed | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `bytedance-seed/seed-oss` | 机构 Logo 回退 | `bytedance-seed` | ByteDance Seed | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `bytedance-seed/seed-pro` | 机构 Logo 回退 | `bytedance-seed` | ByteDance Seed | organization（organizations/） | [labs] 机构映射 | 2 | 1 个模型覆盖至 `doubao`×1（部分成员显示与家族有效 Logo 不同） |
| `bytedance-seed/seed-translation` | 品牌 Logo 复用 | `doubao` | Doubao | model（models/） | [models] 模型覆盖 | 1 | 1 个模型覆盖至 `doubao`×1 |
| `bytedance-seed/seed-tts` | 机构 Logo 回退 | `bytedance-seed` | ByteDance Seed | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `bytedance-seed/seed-turbo` | 机构 Logo 回退 | `bytedance-seed` | ByteDance Seed | organization（organizations/） | [labs] 机构映射 | 2 | 1 个模型覆盖至 `doubao`×1（部分成员显示与家族有效 Logo 不同） |
| `bytedance-seed/seedance` | 机构 Logo 回退 | `bytedance-seed` | ByteDance Seed | organization（organizations/） | [labs] 机构映射 | 4 | 无 |
| `bytedance-seed/seedance-flash` | 机构 Logo 回退 | `bytedance-seed` | ByteDance Seed | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `bytedance-seed/seedance-mini` | 机构 Logo 回退 | `bytedance-seed` | ByteDance Seed | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `bytedance-seed/seedance-pro` | 机构 Logo 回退 | `bytedance-seed` | ByteDance Seed | organization（organizations/） | [labs] 机构映射 | 3 | 无 |
| `bytedance-seed/seedream` | 机构 Logo 回退 | `bytedance-seed` | ByteDance Seed | organization（organizations/） | [labs] 机构映射 | 3 | 无 |
| `bytedance-seed/seedream-flash` | 机构 Logo 回退 | `bytedance-seed` | ByteDance Seed | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `bytedance-seed/seedream-lite` | 机构 Logo 回退 | `bytedance-seed` | ByteDance Seed | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `bytedance-seed/seedream-pro` | 机构 Logo 回退 | `bytedance-seed` | ByteDance Seed | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `bytedance-seed/stable-diffusion` | 机构 Logo 回退 | `bytedance-seed` | ByteDance Seed | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `bytedance-seed/ui-tars` | 机构 Logo 回退 | `bytedance-seed` | ByteDance Seed | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `canopylabs/orpheus` | 机构 Logo 回退 | `canopylabs` | Canopy Labs | organization（organizations/） | [labs] 机构映射 | 3 | 无 |
| `cartesia/sonic` | 机构 Logo 回退 | `cartesia` | Cartesia | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `cloudflare/clef` | 机构 Logo 回退 | `cloudflare` | Cloudflare | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `cloudflare/clef-flash` | 机构 Logo 回退 | `cloudflare` | Cloudflare | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `cognitivecomputations/dolphin` | 独立家族 Logo | `dolphin` | Dolphin | model（models/） | [families] 家族映射 | 1 | 无 |
| `cohere/aya` | 品牌 Logo 复用 | `aya` | Aya | model（models/） | [families] 家族映射 | 2 | 无 |
| `cohere/aya-tiny` | 品牌 Logo 复用 | `aya` | Aya | model（models/） | [families] 家族映射 | 4 | 无 |
| `cohere/aya-vision` | 品牌 Logo 复用 | `aya` | Aya | model（models/） | [families] 家族映射 | 2 | 无 |
| `cohere/cohere-embed` | 机构 Logo 回退 | `cohere` | Cohere | organization（organizations/） | [labs] 机构映射 | 3 | 无 |
| `cohere/cohere-embed-fast` | 机构 Logo 回退 | `cohere` | Cohere | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `cohere/cohere-embed-light` | 机构 Logo 回退 | `cohere` | Cohere | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `cohere/cohere-embed-pro` | 机构 Logo 回退 | `cohere` | Cohere | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `cohere/cohere-rerank` | 机构 Logo 回退 | `cohere` | Cohere | organization（organizations/） | [labs] 机构映射 | 3 | 无 |
| `cohere/cohere-rerank-fast` | 机构 Logo 回退 | `cohere` | Cohere | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `cohere/cohere-rerank-pro` | 机构 Logo 回退 | `cohere` | Cohere | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `cohere/cohere-transcribe` | 机构 Logo 回退 | `cohere` | Cohere | organization（organizations/） | [labs] 机构映射 | 3 | 无 |
| `cohere/cohere-transcribe-nano` | 机构 Logo 回退 | `cohere` | Cohere | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `cohere/command-a` | 机构 Logo 回退 | `cohere` | Cohere | organization（organizations/） | [labs] 机构映射 | 5 | 无 |
| `cohere/command-a-plus` | 机构 Logo 回退 | `cohere` | Cohere | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `cohere/command-r` | 机构 Logo 回退 | `cohere` | Cohere | organization（organizations/） | [labs] 机构映射 | 3 | 无 |
| `cohere/command-r-plus` | 机构 Logo 回退 | `cohere` | Cohere | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `cohere/north-mini` | 机构 Logo 回退 | `cohere` | Cohere | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `cohere/north-small` | 机构 Logo 回退 | `cohere` | Cohere | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `deepgram/aura` | 机构 Logo 回退 | `deepgram` | Deepgram | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `deepgram/deepgram-flux` | 机构 Logo 回退 | `deepgram` | Deepgram | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `deepgram/deepgram-flux-transcribe` | 机构 Logo 回退 | `deepgram` | Deepgram | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `deepgram/deepgram-nova` | 机构 Logo 回退 | `deepgram` | Deepgram | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `deepreinforce/ornith` | 独立家族 Logo | `ornith` | Ornith | model（models/） | [families] 家族映射 | 6 | 无 |
| `deepseek/deepseek` | 机构 Logo 回退 | `deepseek` | DeepSeek | organization（organizations/） | [labs] 机构映射 | 10 | 无 |
| `deepseek/deepseek-flash` | 机构 Logo 回退 | `deepseek` | DeepSeek | organization（organizations/） | [labs] 机构映射 | 7 | 无 |
| `deepseek/deepseek-ocr` | 机构 Logo 回退 | `deepseek` | DeepSeek | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `deepseek/deepseek-pro` | 机构 Logo 回退 | `deepseek` | DeepSeek | organization（organizations/） | [labs] 机构映射 | 3 | 无 |
| `deepseek/deepseek-r` | 机构 Logo 回退 | `deepseek` | DeepSeek | organization（organizations/） | [labs] 机构映射 | 5 | 无 |
| `elevenlabs/elevenlabs` | 机构 Logo 回退 | `elevenlabs` | ElevenLabs | organization（organizations/） | [labs] 机构映射 | 3 | 无 |
| `elevenlabs/elevenlabs-flash` | 机构 Logo 回退 | `elevenlabs` | ElevenLabs | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `elevenlabs/elevenlabs-multilingual` | 机构 Logo 回退 | `elevenlabs` | ElevenLabs | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `elevenlabs/elevenlabs-turbo` | 机构 Logo 回退 | `elevenlabs` | ElevenLabs | organization（organizations/） | [labs] 机构映射 | 3 | 无 |
| `elevenlabs/scribe` | 机构 Logo 回退 | `elevenlabs` | ElevenLabs | organization（organizations/） | [labs] 机构映射 | 4 | 无 |
| `elorian-labs/glimpse` | 机构 Logo 回退 | `elorian-labs` | Elorian Labs | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `essentialai/rnj` | 机构 Logo 回退 | `essentialai` | Essential AI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `fireworks/ember` | 机构 Logo 回退 | `fireworks` | Fireworks AI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `fish-audio/fish-drama` | 机构 Logo 回退 | `fish-audio` | Fish Audio | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `fish-audio/fish-s` | 机构 Logo 回退 | `fish-audio` | Fish Audio | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `fish-audio/fish-s-pro` | 机构 Logo 回退 | `fish-audio` | Fish Audio | organization（organizations/） | [labs] 机构映射 | 3 | 无 |
| `fish-audio/fish-transcribe` | 机构 Logo 回退 | `fish-audio` | Fish Audio | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `fish-audio/fish-transcribe-pro` | 机构 Logo 回退 | `fish-audio` | Fish Audio | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `gnani/evon` | 机构 Logo 回退 | `gnani` | Gnani.ai | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `google/chirp` | 机构 Logo 回退 | `google` | Google | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `google/gemini` | 品牌 Logo 复用 | `gemini` | Gemini | model（models/） | [families] 家族映射 | 5 | 无 |
| `google/gemini-computer-use` | 品牌 Logo 复用 | `gemini` | Gemini | model（models/） | [families] 家族映射 | 1 | 无 |
| `google/gemini-decision` | 品牌 Logo 复用 | `gemini` | Gemini | model（models/） | [families] 家族映射 | 2 | 无 |
| `google/gemini-deep-research` | 品牌 Logo 复用 | `gemini` | Gemini | model（models/） | [families] 家族映射 | 1 | 无 |
| `google/gemini-deep-research-max` | 品牌 Logo 复用 | `gemini` | Gemini | model（models/） | [families] 家族映射 | 1 | 无 |
| `google/gemini-embedding` | 品牌 Logo 复用 | `gemini` | Gemini | model（models/） | [families] 家族映射 | 3 | 无 |
| `google/gemini-flash` | 品牌 Logo 复用 | `gemini` | Gemini | model（models/） | [families] 家族映射 | 9 | 无 |
| `google/gemini-flash-lite` | 品牌 Logo 复用 | `gemini` | Gemini | model（models/） | [families] 家族映射 | 8 | 无 |
| `google/gemini-live` | 品牌 Logo 复用 | `gemini` | Gemini | model（models/） | [families] 家族映射 | 6 | 无 |
| `google/gemini-live-duplex` | 品牌 Logo 复用 | `gemini` | Gemini | model（models/） | [families] 家族映射 | 1 | 无 |
| `google/gemini-live-translate` | 品牌 Logo 复用 | `gemini` | Gemini | model（models/） | [families] 家族映射 | 2 | 无 |
| `google/gemini-omni-flash` | 品牌 Logo 复用 | `gemini` | Gemini | model（models/） | [families] 家族映射 | 3 | 无 |
| `google/gemini-pro` | 品牌 Logo 复用 | `gemini` | Gemini | model（models/） | [families] 家族映射 | 5 | 无 |
| `google/gemini-robotics-er` | 品牌 Logo 复用 | `gemini` | Gemini | model（models/） | [families] 家族映射 | 2 | 无 |
| `google/gemini-robotics-er-live` | 品牌 Logo 复用 | `gemini` | Gemini | model（models/） | [families] 家族映射 | 1 | 无 |
| `google/gemini-transcribe` | 品牌 Logo 复用 | `gemini` | Gemini | model（models/） | [families] 家族映射 | 4 | 无 |
| `google/gemini-tts-flash` | 品牌 Logo 复用 | `gemini` | Gemini | model（models/） | [families] 家族映射 | 3 | 无 |
| `google/gemini-tts-flash-lite` | 品牌 Logo 复用 | `gemini` | Gemini | model（models/） | [families] 家族映射 | 1 | 无 |
| `google/gemini-tts-pro` | 品牌 Logo 复用 | `gemini` | Gemini | model（models/） | [families] 家族映射 | 1 | 无 |
| `google/gemma` | 品牌 Logo 复用 | `gemma` | Gemma | model（models/） | [families] 家族映射 | 12 | 无 |
| `google/gemma-diffusion` | 品牌 Logo 复用 | `gemma` | Gemma | model（models/） | [families] 家族映射 | 1 | 无 |
| `google/gemma-embedding` | 品牌 Logo 复用 | `gemma` | Gemma | model（models/） | [families] 家族映射 | 2 | 无 |
| `google/genie` | 机构 Logo 回退 | `google` | Google | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `google/google-text-embedding` | 机构 Logo 回退 | `google` | Google | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `google/lyria` | 机构 Logo 回退 | `google` | Google | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `google/lyria-clip` | 机构 Logo 回退 | `google` | Google | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `google/lyria-pro` | 机构 Logo 回退 | `google` | Google | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `google/lyria-realtime` | 机构 Logo 回退 | `google` | Google | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `google/nano-banana` | 品牌 Logo 复用 | `gemini` | Gemini | model（models/） | [families] 家族映射 | 5 | 无 |
| `google/nano-banana-lite` | 品牌 Logo 复用 | `gemini` | Gemini | model（models/） | [families] 家族映射 | 1 | 无 |
| `google/nano-banana-pro` | 品牌 Logo 复用 | `gemini` | Gemini | model（models/） | [families] 家族映射 | 2 | 无 |
| `google/veo` | 机构 Logo 回退 | `google` | Google | organization（organizations/） | [labs] 机构映射 | 4 | 无 |
| `google/veo-lite` | 机构 Logo 回退 | `google` | Google | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `gryphe/mythomax` | 真正缺失 | — | — | — | —（未解析到） | 1 | 无 |
| `hexgrad/kokoro` | 真正缺失 | — | — | — | —（未解析到） | 1 | 无 |
| `heygen/heygen-avatar` | 机构 Logo 回退 | `heygen` | HeyGen | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `heygen/heygen-video` | 机构 Logo 回退 | `heygen` | HeyGen | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `heygen/heygen-voice` | 机构 Logo 回退 | `heygen` | HeyGen | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `heygen/heygen-voice-turbo` | 机构 Logo 回退 | `heygen` | HeyGen | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `huawei/pangu-flash` | 机构 Logo 回退 | `huawei` | Huawei | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `huawei/pangu-pro` | 机构 Logo 回退 | `huawei` | Huawei | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `ibm/granite` | 机构 Logo 回退 | `ibm` | IBM | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `ibm/granite-embedding` | 机构 Logo 回退 | `ibm` | IBM | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `ibm/granite-micro` | 机构 Logo 回退 | `ibm` | IBM | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `ibm/granite-small` | 机构 Logo 回退 | `ibm` | IBM | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `inception/mercury` | 机构 Logo 回退 | `inception` | Inception Labs | organization（organizations/） | [labs] 机构映射 | 3 | 无 |
| `inception/mercury-decide` | 机构 Logo 回退 | `inception` | Inception Labs | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `inception/mercury-edit` | 机构 Logo 回退 | `inception` | Inception Labs | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `inclusionai/ling-air` | 品牌 Logo 复用 | `ling` | Ling / Ring (百灵) | model（models/） | [families] 家族映射 | 1 | 无 |
| `inclusionai/ling-flash` | 品牌 Logo 复用 | `ling` | Ling / Ring (百灵) | model（models/） | [families] 家族映射 | 9 | 无 |
| `inclusionai/ling-tiny` | 品牌 Logo 复用 | `ling` | Ling / Ring (百灵) | model（models/） | [families] 家族映射 | 1 | 无 |
| `inclusionai/lingsante` | 机构 Logo 回退 | `inclusionai` | inclusionAI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `inclusionai/ming-image` | 机构 Logo 回退 | `inclusionai` | inclusionAI | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `inclusionai/ring` | 品牌 Logo 复用 | `ling` | Ling / Ring (百灵) | model（models/） | [families] 家族映射 | 1 | 无 |
| `inference-net/schematron-small` | 机构 Logo 回退 | `inference-net` | Inference.net | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `inference-net/schematron-turbo` | 机构 Logo 回退 | `inference-net` | Inference.net | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `intfloat/e5-base` | 真正缺失 | — | — | — | —（未解析到） | 1 | 无 |
| `intfloat/e5-large` | 真正缺失 | — | — | — | —（未解析到） | 1 | 无 |
| `intfloat/e5-multilingual` | 真正缺失 | — | — | — | —（未解析到） | 2 | 无 |
| `inworld/inworld-stt` | 机构 Logo 回退 | `inworld` | Inworld | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `inworld/inworld-tts` | 机构 Logo 回退 | `inworld` | Inworld | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `inworld/inworld-tts-flash` | 机构 Logo 回退 | `inworld` | Inworld | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `inworld/inworld-tts-max` | 机构 Logo 回退 | `inworld` | Inworld | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `inworld/inworld-tts-mini` | 机构 Logo 回退 | `inworld` | Inworld | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `jaredpalmer/kev` | 真正缺失 | — | — | — | —（未解析到） | 1 | 无 |
| `k2-fsa/omnivoice` | 机构 Logo 回退 | `k2-fsa` | k2-fsa | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `krea/krea` | 机构 Logo 回退 | `krea` | Krea | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `krea/krea-large` | 机构 Logo 回退 | `krea` | Krea | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `krea/krea-medium` | 机构 Logo 回退 | `krea` | Krea | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `krea/krea-medium-turbo` | 机构 Logo 回退 | `krea` | Krea | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `kuaishou/kling` | 品牌 Logo 复用 | `klingai` | Kling AI | model（models/） | [families] 家族映射 | 5 | 无 |
| `kuaishou/kling-flash` | 品牌 Logo 复用 | `klingai` | Kling AI | model（models/） | [families] 家族映射 | 1 | 无 |
| `kuaishou/kling-image` | 品牌 Logo 复用 | `klingai` | Kling AI | model（models/） | [families] 家族映射 | 3 | 无 |
| `kuaishou/kling-image-omni` | 品牌 Logo 复用 | `klingai` | Kling AI | model（models/） | [families] 家族映射 | 2 | 无 |
| `kuaishou/kling-omni` | 品牌 Logo 复用 | `klingai` | Kling AI | model（models/） | [families] 家族映射 | 2 | 无 |
| `kuaishou/kling-turbo` | 品牌 Logo 复用 | `klingai` | Kling AI | model（models/） | [families] 家族映射 | 2 | 无 |
| `langchain/raven` | 机构 Logo 回退 | `langchain` | LangChain | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `leonardo/lucid` | 机构 Logo 回退 | `leonardo` | Leonardo.Ai | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `leonardo/phoenix` | 机构 Logo 回退 | `leonardo` | Leonardo.Ai | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `levanto/levanto-sage` | 机构 Logo 回退 | `levanto` | Levanto Labs | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `lightonai/lightonocr` | 独立家族 Logo | `lightonocr` | LightOnOCR | model（models/） | [families] 家族映射 | 3 | 无 |
| `lightricks/ltx` | 机构 Logo 回退 | `lightricks` | Lightricks | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `liquid/lfm` | 机构 Logo 回退 | `liquid` | Liquid AI | organization（organizations/） | [labs] 机构映射 | 3 | 无 |
| `liquid/lfm-embedding` | 机构 Logo 回退 | `liquid` | Liquid AI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `liquid/liquid-decision` | 机构 Logo 回退 | `liquid` | Liquid AI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `literal-labs/whittle` | 机构 Logo 回退 | `literal-labs` | Literal Labs | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `luma/ray` | 机构 Logo 回退 | `luma` | Luma AI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `lykon/dreamshaper` | 真正缺失 | — | — | — | —（未解析到） | 1 | 无 |
| `magicpath/juice` | 机构 Logo 回退 | `magicpath` | MagicPath | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `mancer/weaver` | 真正缺失 | — | — | — | —（未解析到） | 1 | 无 |
| `meituan/longcat` | 品牌 Logo 复用 | `longcat` | LongCat | model（models/） | [families] 家族映射 | 3 | 无 |
| `meituan/longcat-flash` | 品牌 Logo 复用 | `longcat` | LongCat | model（models/） | [families] 家族映射 | 1 | 无 |
| `meragpt/decider` | 机构 Logo 回退 | `meragpt` | meraGPT | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `meragpt/restyler` | 机构 Logo 回退 | `meragpt` | meraGPT | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `meta/llama` | 机构 Logo 回退 | `meta` | Meta | organization（organizations/） | [labs] 机构映射 | 11 | 无 |
| `meta/llama-guard` | 机构 Logo 回退 | `meta` | Meta | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `meta/llama-prompt-guard` | 机构 Logo 回退 | `meta` | Meta | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `meta/muse-ember` | 机构 Logo 回退 | `meta` | Meta | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `meta/muse-glimmer` | 机构 Logo 回退 | `meta` | Meta | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `meta/muse-image` | 机构 Logo 回退 | `meta` | Meta | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `meta/muse-realtime` | 机构 Logo 回退 | `meta` | Meta | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `meta/muse-spark` | 机构 Logo 回退 | `meta` | Meta | organization（organizations/） | [labs] 机构映射 | 4 | 无 |
| `meta/muse-transcribe` | 机构 Logo 回退 | `meta` | Meta | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `meta/muse-video` | 机构 Logo 回退 | `meta` | Meta | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `meta/muse-wonder` | 机构 Logo 回退 | `meta` | Meta | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `microsoft/harrier-oss` | 机构 Logo 回退 | `microsoft` | Microsoft | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `microsoft/mai-code` | 机构 Logo 回退 | `microsoft` | Microsoft | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `microsoft/mai-code-flash` | 机构 Logo 回退 | `microsoft` | Microsoft | organization（organizations/） | [labs] 机构映射 | 3 | 无 |
| `microsoft/mai-image` | 机构 Logo 回退 | `microsoft` | Microsoft | organization（organizations/） | [labs] 机构映射 | 3 | 无 |
| `microsoft/mai-image-flash` | 机构 Logo 回退 | `microsoft` | Microsoft | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `microsoft/mai-image-pro` | 机构 Logo 回退 | `microsoft` | Microsoft | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `microsoft/mai-thinking` | 机构 Logo 回退 | `microsoft` | Microsoft | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `microsoft/mai-transcribe` | 机构 Logo 回退 | `microsoft` | Microsoft | organization（organizations/） | [labs] 机构映射 | 3 | 无 |
| `microsoft/mai-voice` | 机构 Logo 回退 | `microsoft` | Microsoft | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `microsoft/mai-voice-flash` | 机构 Logo 回退 | `microsoft` | Microsoft | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `microsoft/microsoft-decision` | 机构 Logo 回退 | `microsoft` | Microsoft | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `microsoft/phi` | 机构 Logo 回退 | `microsoft` | Microsoft | organization（organizations/） | [labs] 机构映射 | 3 | 无 |
| `microsoft/phi-mini` | 机构 Logo 回退 | `microsoft` | Microsoft | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `microsoft/wizardlm` | 机构 Logo 回退 | `microsoft` | Microsoft | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `mindlab/macaron-tall` | 机构 Logo 回退 | `mindlab` | Mind Lab | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `mindlab/macaron-venti` | 机构 Logo 回退 | `mindlab` | Mind Lab | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `minimax/hailuo` | 独立家族 Logo | `hailuo` | Hailuo | model（models/） | [families] 家族映射 | 3 | 无 |
| `minimax/minimax` | 机构 Logo 回退 | `minimax` | MiniMax | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `minimax/minimax-asr` | 机构 Logo 回退 | `minimax` | MiniMax | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `minimax/minimax-h` | 机构 Logo 回退 | `minimax` | MiniMax | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `minimax/minimax-h-image` | 机构 Logo 回退 | `minimax` | MiniMax | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `minimax/minimax-h-lite` | 机构 Logo 回退 | `minimax` | MiniMax | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `minimax/minimax-h-max` | 机构 Logo 回退 | `minimax` | MiniMax | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `minimax/minimax-image` | 机构 Logo 回退 | `minimax` | MiniMax | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `minimax/minimax-m` | 机构 Logo 回退 | `minimax` | MiniMax | organization（organizations/） | [labs] 机构映射 | 11 | 无 |
| `minimax/minimax-m-flash` | 机构 Logo 回退 | `minimax` | MiniMax | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `minimax/minimax-speech` | 机构 Logo 回退 | `minimax` | MiniMax | organization（organizations/） | [labs] 机构映射 | 6 | 无 |
| `mistral/codestral` | 独立家族 Logo | `codestral` | Codestral | model（models/） | [families] 家族映射 | 3 | 无 |
| `mistral/codestral-embed` | 独立家族 Logo | `codestral-embed` | Codestral Embed | model（models/） | [families] 家族映射 | 1 | 无 |
| `mistral/devstral` | 品牌 Logo 复用 | `devstral-2` | Devstral 2 | model（models/） | [models] 模型覆盖 | 1 | 1 个模型覆盖至 `devstral-2`×1 |
| `mistral/devstral-medium` | 机构 Logo 回退 | `mistral` | Mistral AI | organization（organizations/） | [labs] 机构映射 | 2 | 1 个模型覆盖至 `devstral-2`×1（部分成员显示与家族有效 Logo 不同） |
| `mistral/devstral-small` | 机构 Logo 回退 | `mistral` | Mistral AI | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `mistral/magistral-medium` | 独立家族 Logo | `magistral-medium` | Magistral Medium | model（models/） | [families] 家族映射 | 1 | 无 |
| `mistral/magistral-small` | 机构 Logo 回退 | `mistral` | Mistral AI | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `mistral/ministral` | 机构 Logo 回退 | `mistral` | Mistral AI | organization（organizations/） | [labs] 机构映射 | 9 | 2 个模型覆盖至 `ministral-3-3b`×2（部分成员显示与家族有效 Logo 不同） |
| `mistral/mistral` | 机构 Logo 回退 | `mistral` | Mistral AI | organization（organizations/） | [labs] 机构映射 | 2 | 1 个模型覆盖至 `mistral-7b`×1（部分成员显示与家族有效 Logo 不同） |
| `mistral/mistral-embed` | 独立家族 Logo | `mistral-embed` | Mistral Embed | model（models/） | [families] 家族映射 | 1 | 无 |
| `mistral/mistral-flash` | 独立家族 Logo | `mistral-flash` | Mistral 5 Flash | model（models/） | [families] 家族映射 | 1 | 无 |
| `mistral/mistral-large` | 机构 Logo 回退 | `mistral` | Mistral AI | organization（organizations/） | [labs] 机构映射 | 7 | 4 个模型覆盖至 `mistral-large-3`×1、`mistral-large-4`×3（部分成员显示与家族有效 Logo 不同） |
| `mistral/mistral-medium` | 机构 Logo 回退 | `mistral` | Mistral AI | organization（organizations/） | [labs] 机构映射 | 6 | 2 个模型覆盖至 `mistral-medium-3`×2（部分成员显示与家族有效 Logo 不同） |
| `mistral/mistral-moderation` | 机构 Logo 回退 | `mistral` | Mistral AI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `mistral/mistral-nano` | 独立家族 Logo | `mistral-nano` | Mistral 5 Nano | model（models/） | [families] 家族映射 | 1 | 无 |
| `mistral/mistral-nemo` | 机构 Logo 回退 | `mistral` | Mistral AI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `mistral/mistral-ocr` | 机构 Logo 回退 | `mistral` | Mistral AI | organization（organizations/） | [labs] 机构映射 | 3 | 1 个模型覆盖至 `mistral-ocr-4-1`×1（部分成员显示与家族有效 Logo 不同） |
| `mistral/mistral-small` | 机构 Logo 回退 | `mistral` | Mistral AI | organization（organizations/） | [labs] 机构映射 | 7 | 2 个模型覆盖至 `mistral-small-4`×2（部分成员显示与家族有效 Logo 不同） |
| `mistral/mixtral` | 机构 Logo 回退 | `mistral` | Mistral AI | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `mistral/pixtral` | 机构 Logo 回退 | `mistral` | Mistral AI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `mistral/pixtral-large` | 独立家族 Logo | `pixtral-large` | Pixtral Large | model（models/） | [families] 家族映射 | 2 | 无 |
| `mistral/voxtral-mini` | 机构 Logo 回退 | `mistral` | Mistral AI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `mistral/voxtral-small` | 机构 Logo 回退 | `mistral` | Mistral AI | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `mistral/voxtral-transcribe` | 机构 Logo 回退 | `mistral` | Mistral AI | organization（organizations/） | [labs] 机构映射 | 8 | 无 |
| `mistral/voxtral-tts` | 独立家族 Logo | `voxtral-tts` | Voxtral TTS | model（models/） | [families] 家族映射 | 3 | 无 |
| `mixedbread/mxbai-embed` | 机构 Logo 回退 | `mixedbread` | Mixedbread | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `mixedbread/toast` | 机构 Logo 回退 | `mixedbread` | Mixedbread | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `moondream/moondream` | 独立家族 Logo | `moondream` | Moondream | model（models/） | [families] 家族映射 | 1 | 无 |
| `moonshotai/kimi` | 品牌 Logo 复用 | `kimi` | Kimi | model（models/） | [families] 家族映射 | 9 | 无 |
| `moonshotai/kimi-code` | 品牌 Logo 复用 | `kimi` | Kimi | model（models/） | [families] 家族映射 | 2 | 无 |
| `moonshotai/kimi-flash` | 品牌 Logo 复用 | `kimi` | Kimi | model（models/） | [families] 家族映射 | 1 | 无 |
| `moonshotai/kimi-pro` | 品牌 Logo 复用 | `kimi` | Kimi | model（models/） | [families] 家族映射 | 2 | 无 |
| `morph/morph-fast` | 机构 Logo 回退 | `morph` | Morph | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `morph/morph-large` | 机构 Logo 回退 | `morph` | Morph | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `morph/morph-prism` | 机构 Logo 回退 | `morph` | Morph | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `morph/morph-reflex` | 机构 Logo 回退 | `morph` | Morph | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `motif-technologies/motif` | 机构 Logo 回退 | `motif-technologies` | Motif Technologies | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `nace-ai/drex` | 机构 Logo 回退 | `nace-ai` | Nace AI | organization（organizations/） | [labs] 机构映射 | 6 | 无 |
| `nex-agi/nex-n-pro` | 机构 Logo 回退 | `nex-agi` | Nex AGI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `nomic-ai/nomic-embed` | 机构 Logo 回退 | `nomic-ai` | Nomic | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `nousresearch/hermes` | 机构 Logo 回退 | `nousresearch` | Nous Research | organization（organizations/） | [labs] 机构映射 | 4 | 无 |
| `nvidia/nemotron` | 机构 Logo 回退 | `nvidia` | NVIDIA | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `nvidia/nemotron-asr` | 机构 Logo 回退 | `nvidia` | NVIDIA | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `nvidia/nemotron-bolt` | 机构 Logo 回退 | `nvidia` | NVIDIA | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `nvidia/nemotron-cascade` | 机构 Logo 回退 | `nvidia` | NVIDIA | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `nvidia/nemotron-decision` | 机构 Logo 回退 | `nvidia` | NVIDIA | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `nvidia/nemotron-embed` | 机构 Logo 回退 | `nvidia` | NVIDIA | organization（organizations/） | [labs] 机构映射 | 6 | 无 |
| `nvidia/nemotron-lightning` | 机构 Logo 回退 | `nvidia` | NVIDIA | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `nvidia/nemotron-mini` | 机构 Logo 回退 | `nvidia` | NVIDIA | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `nvidia/nemotron-nano` | 机构 Logo 回退 | `nvidia` | NVIDIA | organization（organizations/） | [labs] 机构映射 | 4 | 无 |
| `nvidia/nemotron-rerank` | 机构 Logo 回退 | `nvidia` | NVIDIA | organization（organizations/） | [labs] 机构映射 | 3 | 无 |
| `nvidia/nemotron-safety` | 机构 Logo 回退 | `nvidia` | NVIDIA | organization（organizations/） | [labs] 机构映射 | 4 | 无 |
| `nvidia/nemotron-super` | 机构 Logo 回退 | `nvidia` | NVIDIA | organization（organizations/） | [labs] 机构映射 | 5 | 无 |
| `nvidia/nemotron-ultra` | 机构 Logo 回退 | `nvidia` | NVIDIA | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `nvidia/nemotron-voice` | 机构 Logo 回退 | `nvidia` | NVIDIA | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `nvidia/parakeet` | 机构 Logo 回退 | `nvidia` | NVIDIA | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `openai/gpt` | 机构 Logo 回退 | `openai` | OpenAI | organization（organizations/） | [labs] 机构映射 | 21 | 无 |
| `openai/gpt-astra` | 机构 Logo 回退 | `openai` | OpenAI | organization（organizations/） | [labs] 机构映射 | 7 | 无 |
| `openai/gpt-audio` | 机构 Logo 回退 | `openai` | OpenAI | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `openai/gpt-audio-mini` | 机构 Logo 回退 | `openai` | OpenAI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `openai/gpt-codex` | 机构 Logo 回退 | `openai` | OpenAI | organization（organizations/） | [labs] 机构映射 | 5 | 无 |
| `openai/gpt-codex-mini` | 机构 Logo 回退 | `openai` | OpenAI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `openai/gpt-codex-spark` | 机构 Logo 回退 | `openai` | OpenAI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `openai/gpt-image` | 机构 Logo 回退 | `openai` | OpenAI | organization（organizations/） | [labs] 机构映射 | 9 | 无 |
| `openai/gpt-image-mini` | 机构 Logo 回退 | `openai` | OpenAI | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `openai/gpt-live` | 机构 Logo 回退 | `openai` | OpenAI | organization（organizations/） | [labs] 机构映射 | 3 | 无 |
| `openai/gpt-luna` | 机构 Logo 回退 | `openai` | OpenAI | organization（organizations/） | [labs] 机构映射 | 3 | 无 |
| `openai/gpt-mini` | 机构 Logo 回退 | `openai` | OpenAI | organization（organizations/） | [labs] 机构映射 | 4 | 无 |
| `openai/gpt-nano` | 机构 Logo 回退 | `openai` | OpenAI | organization（organizations/） | [labs] 机构映射 | 3 | 无 |
| `openai/gpt-oss` | 机构 Logo 回退 | `openai` | OpenAI | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `openai/gpt-oss-safeguard` | 机构 Logo 回退 | `openai` | OpenAI | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `openai/gpt-pro` | 机构 Logo 回退 | `openai` | OpenAI | organization（organizations/） | [labs] 机构映射 | 4 | 无 |
| `openai/gpt-realtime` | 机构 Logo 回退 | `openai` | OpenAI | organization（organizations/） | [labs] 机构映射 | 4 | 无 |
| `openai/gpt-realtime-mini` | 机构 Logo 回退 | `openai` | OpenAI | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `openai/gpt-realtime-translate` | 机构 Logo 回退 | `openai` | OpenAI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `openai/gpt-sol` | 机构 Logo 回退 | `openai` | OpenAI | organization（organizations/） | [labs] 机构映射 | 6 | 无 |
| `openai/gpt-terra` | 机构 Logo 回退 | `openai` | OpenAI | organization（organizations/） | [labs] 机构映射 | 3 | 无 |
| `openai/gpt-transcribe` | 机构 Logo 回退 | `openai` | OpenAI | organization（organizations/） | [labs] 机构映射 | 4 | 无 |
| `openai/gpt-transcribe-mini` | 机构 Logo 回退 | `openai` | OpenAI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `openai/gpt-tts` | 机构 Logo 回退 | `openai` | OpenAI | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `openai/gpt-tts-mini` | 机构 Logo 回退 | `openai` | OpenAI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `openai/o` | 机构 Logo 回退 | `openai` | OpenAI | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `openai/o-deep-research` | 机构 Logo 回退 | `openai` | OpenAI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `openai/o-deep-research-mini` | 机构 Logo 回退 | `openai` | OpenAI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `openai/o-mini` | 机构 Logo 回退 | `openai` | OpenAI | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `openai/o-pro` | 机构 Logo 回退 | `openai` | OpenAI | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `openai/omni-moderation` | 机构 Logo 回退 | `openai` | OpenAI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `openai/text-embedding` | 机构 Logo 回退 | `openai` | OpenAI | organization（organizations/） | [labs] 机构映射 | 3 | 无 |
| `openai/whisper` | 机构 Logo 回退 | `openai` | OpenAI | organization（organizations/） | [labs] 机构映射 | 5 | 无 |
| `openbmb/minicpm` | 品牌 Logo 复用 | `minicpm` | MiniCPM | model（models/） | [families] 家族映射 | 2 | 无 |
| `openbmb/minicpm-v` | 品牌 Logo 复用 | `minicpm` | MiniCPM | model（models/） | [families] 家族映射 | 2 | 无 |
| `opendatalab/mineru` | 独立家族 Logo | `mineru` | MinerU | model（models/） | [families] 家族映射 | 1 | 无 |
| `ovh/olala-mini` | 机构 Logo 回退 | `ovh` | OVHcloud | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `paddlepaddle/paddleocr` | 独立家族 Logo | `paddleocr` | PaddleOCR | model（models/） | [families] 家族映射 | 2 | 无 |
| `paperinstruments/ultramarine` | 机构 Logo 回退 | `paperinstruments` | Paper Instruments | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `particle-ai/particle` | 机构 Logo 回退 | `particle-ai` | Particle AI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `perceptron/perceptron-mk` | 机构 Logo 回退 | `perceptron` | Perceptron | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `perplexity/pplx-decider` | 机构 Logo 回退 | `perplexity` | Perplexity | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `perplexity/pplx-decider-flash` | 机构 Logo 回退 | `perplexity` | Perplexity | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `perplexity/pplx-embed` | 机构 Logo 回退 | `perplexity` | Perplexity | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `perplexity/pplx-embed-context` | 机构 Logo 回退 | `perplexity` | Perplexity | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `perplexity/sonar` | 机构 Logo 回退 | `perplexity` | Perplexity | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `perplexity/sonar-deep-research` | 机构 Logo 回退 | `perplexity` | Perplexity | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `perplexity/sonar-pro` | 机构 Logo 回退 | `perplexity` | Perplexity | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `perplexity/sonar-reasoning-pro` | 机构 Logo 回退 | `perplexity` | Perplexity | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `pfnet/plamo-embedding` | 独立家族 Logo | `plamo` | PLaMo | model（models/） | [families] 家族映射 | 1 | 无 |
| `phocinae/phocinae-largha` | 机构 Logo 回退 | `phocinae` | Phocinae | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `pipecat-ai/phonellm-mini` | 机构 Logo 回退 | `pipecat-ai` | Pipecat | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `pixilabai/blink` | 机构 Logo 回退 | `pixilabai` | Pixilab AI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `pixverse/pixverse` | 真正缺失 | — | — | — | —（未解析到） | 2 | 无 |
| `poolside/laguna-m` | 机构 Logo 回退 | `poolside` | Poolside | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `poolside/laguna-s` | 机构 Logo 回退 | `poolside` | Poolside | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `poolside/laguna-xs` | 机构 Logo 回退 | `poolside` | Poolside | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `prime-intellect/intellect` | 机构 Logo 回退 | `prime-intellect` | Prime Intellect | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `pruna/p-image-edit` | 机构 Logo 回退 | `pruna` | Pruna AI | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `pruna/p-image-ideogram` | 机构 Logo 回退 | `pruna` | Pruna AI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `quiverai/arrow` | 机构 Logo 回退 | `quiverai` | QuiverAI | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `radixark/daisyrose` | 机构 Logo 回退 | `radixark` | RadixArk | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `recraft/recraft` | 机构 Logo 回退 | `recraft` | Recraft | organization（organizations/） | [labs] 机构映射 | 12 | 无 |
| `recraft/recraft-creative-upscale` | 机构 Logo 回退 | `recraft` | Recraft | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `recraft/recraft-crisp-upscale` | 机构 Logo 回退 | `recraft` | Recraft | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `recraft/recraft-flash` | 机构 Logo 回退 | `recraft` | Recraft | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `recraft/recraft-pro` | 机构 Logo 回退 | `recraft` | Recraft | organization（organizations/） | [labs] 机构映射 | 8 | 无 |
| `recraft/recraft-remove-background` | 机构 Logo 回退 | `recraft` | Recraft | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `recursive/flint` | 机构 Logo 回退 | `recursive` | Recursive | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `reflection/beam` | 机构 Logo 回退 | `reflection` | Reflection | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `rekaai/reka` | 机构 Logo 回退 | `rekaai` | Reka AI | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `relace/relace-apply` | 机构 Logo 回退 | `relace` | Relace | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `relace/relace-search` | 机构 Logo 回退 | `relace` | Relace | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `resemble-ai/chatterbox` | 机构 Logo 回退 | `resemble-ai` | Resemble AI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `resemble-ai/chatterbox-multilingual` | 机构 Logo 回退 | `resemble-ai` | Resemble AI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `resemble-ai/chatterbox-turbo` | 机构 Logo 回退 | `resemble-ai` | Resemble AI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `respan/span` | 机构 Logo 回退 | `respan` | Respan | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `runway/runway-aleph` | 机构 Logo 回退 | `runway` | Runway | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `runway/runway-gen` | 机构 Logo 回退 | `runway` | Runway | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `sakana/fugu` | 机构 Logo 回退 | `sakana` | Sakana AI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `sakana/fugu-max` | 机构 Logo 回退 | `sakana` | Sakana AI | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `sakana/fugu-ultra` | 机构 Logo 回退 | `sakana` | Sakana AI | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `sakana/sakana-namazu` | 机构 Logo 回退 | `sakana` | Sakana AI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `salesforce/sov-omni-mini` | 真正缺失 | — | — | — | —（未解析到） | 1 | 无 |
| `sao10k/euryale` | 真正缺失 | — | — | — | —（未解析到） | 2 | 无 |
| `sao10k/lunaris` | 真正缺失 | — | — | — | —（未解析到） | 1 | 无 |
| `sarvam/sarvam` | 机构 Logo 回退 | `sarvam` | Sarvam AI | organization（organizations/） | [labs] 机构映射 | 3 | 无 |
| `sarvam/sarvam-prism` | 机构 Logo 回退 | `sarvam` | Sarvam AI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `sdaia/allam` | 机构 Logo 回退 | `sdaia` | Saudi Data & AI Authority | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `sensenova/sensenova-flash` | 品牌 Logo 复用 | `sensenova` | SenseNova | model（models/） | [families] 家族映射 | 1 | 无 |
| `sentence-transformers/clip` | 机构 Logo 回退 | `sentence-transformers` | Sentence Transformers | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `sentence-transformers/minilm` | 机构 Logo 回退 | `sentence-transformers` | Sentence Transformers | organization（organizations/） | [labs] 机构映射 | 3 | 无 |
| `sentence-transformers/mpnet` | 机构 Logo 回退 | `sentence-transformers` | Sentence Transformers | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `sesame/csm` | 机构 Logo 回退 | `sesame` | Sesame | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `shibing624/text2vec` | 独立家族 Logo | `text2vec` | text2vec | model（models/） | [families] 家族映射 | 1 | 无 |
| `sourceful/riverflow-fast` | 品牌 Logo 复用 | `riverflow` | Riverflow | model（models/） | [families] 家族映射 | 2 | 无 |
| `sourceful/riverflow-pro` | 品牌 Logo 复用 | `riverflow` | Riverflow | model（models/） | [families] 家族映射 | 4 | 无 |
| `stabilityai/stable-diffusion` | 机构 Logo 回退 | `stabilityai` | Stability AI | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `stepfun/step` | 机构 Logo 回退 | `stepfun` | StepFun AI | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `stepfun/step-audio` | 机构 Logo 回退 | `stepfun` | StepFun AI | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `stepfun/step-flash` | 机构 Logo 回退 | `stepfun` | StepFun AI | organization（organizations/） | [labs] 机构映射 | 3 | 无 |
| `stepfun/step-vision` | 机构 Logo 回退 | `stepfun` | StepFun AI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `subquadratic/subq-savant` | 机构 Logo 回退 | `subquadratic` | Subquadratic | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `subquadratic/subq-snap` | 机构 Logo 回退 | `subquadratic` | Subquadratic | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `substrate-ai/orion-plus` | 品牌 Logo 复用 | `orion-llms` | Orion LLMs | model（models/） | [families] 家族映射 | 2 | 无 |
| `substrate-ai/orion-pro` | 品牌 Logo 复用 | `orion-llms` | Orion LLMs | model（models/） | [families] 家族映射 | 1 | 无 |
| `surogate/rune` | 机构 Logo 回退 | `surogate` | Surogate | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `swiss-ai/apertus` | 独立家族 Logo | `apertus` | Apertus | model（models/） | [families] 家族映射 | 4 | 无 |
| `tbc/mischief` | 机构 Logo 回退 | `tbc` | The Biological Computing Co. | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `tencent/hy` | 品牌 Logo 复用 | `hunyuan` | Tencent Hy (混元) | model（models/） | [families] 家族映射 | 4 | 无 |
| `tencent/hy-decision` | 机构 Logo 回退 | `tencent` | Tencent | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `tencent/hy-flash` | 品牌 Logo 复用 | `hunyuan` | Tencent Hy (混元) | model（models/） | [families] 家族映射 | 2 | 无 |
| `tencent/hy-image` | 品牌 Logo 复用 | `hunyuan` | Tencent Hy (混元) | model（models/） | [families] 家族映射 | 1 | 无 |
| `tencent/hy-mt` | 品牌 Logo 复用 | `hunyuan` | Tencent Hy (混元) | model（models/） | [families] 家族映射 | 6 | 无 |
| `tencent/kinfra-embedding` | 机构 Logo 回退 | `tencent` | Tencent | organization（organizations/） | [labs] 机构映射 | 4 | 无 |
| `tether/visionpsy` | 品牌 Logo 复用 | `qvac` | QVAC | model（models/） | [families] 家族映射 | 1 | 无 |
| `thedrummer/cydonia` | 真正缺失 | — | — | — | —（未解析到） | 1 | 无 |
| `thedrummer/skyfall` | 真正缺失 | — | — | — | —（未解析到） | 1 | 无 |
| `thedrummer/unslopnemo` | 真正缺失 | — | — | — | —（未解析到） | 1 | 无 |
| `thenlper/gte` | 机构 Logo 回退 | `damo` | Alibaba DAMO Academy | organization（organizations/） | [families] 家族映射 | 2 | 无 |
| `thinkingmachines/inkling` | 机构 Logo 回退 | `thinkingmachines` | Thinking Machines Lab | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `thinkingmachines/inkling-mini` | 机构 Logo 回退 | `thinkingmachines` | Thinking Machines Lab | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `thinkingmachines/inkling-mini-base` | 机构 Logo 回退 | `thinkingmachines` | Thinking Machines Lab | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `thinkingmachines/inkling-small` | 机构 Logo 回退 | `thinkingmachines` | Thinking Machines Lab | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `tngtech/chimera` | 机构 Logo 回退 | `tngtech` | TNG Technology Consulting GmbH | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `trendyol/asure` | 机构 Logo 回退 | `trendyol` | Trendyol | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `turion/turion-extract` | 机构 Logo 回退 | `turion` | Turion AI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `turion/turion-jev` | 机构 Logo 回退 | `turion` | Turion AI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `typesafe/jev` | 机构 Logo 回退 | `typesafe` | TypeSafe AI | organization（organizations/） | [labs] 机构映射 | 4 | 无 |
| `unbiased/pareto` | 机构 Logo 回退 | `unbiased` | Unbiased AI | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `undi95/remm` | 真正缺失 | — | — | — | —（未解析到） | 1 | 无 |
| `upstage/solar` | 机构 Logo 回退 | `upstage` | Upstage | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `upstage/solar-mini` | 机构 Logo 回退 | `upstage` | Upstage | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `upstage/solar-pro` | 机构 Logo 回退 | `upstage` | Upstage | organization（organizations/） | [labs] 机构映射 | 3 | 无 |
| `vispark/vispark-vision-large` | 机构 Logo 回退 | `vispark` | Vispark | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `vispark/vispark-vision-medium` | 机构 Logo 回退 | `vispark` | Vispark | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `vispark/vispark-vision-small` | 机构 Logo 回退 | `vispark` | Vispark | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `vivgrid/viv` | 机构 Logo 回退 | `vivgrid` | Vivgrid | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `vllm-sr/d3` | 机构 Logo 回退 | `vllm-sr` | vLLM Semantic Router | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `vllm-sr/d3-flash` | 机构 Logo 回退 | `vllm-sr` | vLLM Semantic Router | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `vllm-sr/d3-mini` | 机构 Logo 回退 | `vllm-sr` | vLLM Semantic Router | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `voyageai/voyage` | 机构 Logo 回退 | `voyageai` | Voyage AI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `voyageai/voyage-code` | 机构 Logo 回退 | `voyageai` | Voyage AI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `voyageai/voyage-large` | 机构 Logo 回退 | `voyageai` | Voyage AI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `voyageai/voyage-lite` | 机构 Logo 回退 | `voyageai` | Voyage AI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `voyageai/voyage-multimodal` | 机构 Logo 回退 | `voyageai` | Voyage AI | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `voyageai/voyage-rerank` | 机构 Logo 回退 | `voyageai` | Voyage AI | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `voyageai/voyage-rerank-lite` | 机构 Logo 回退 | `voyageai` | Voyage AI | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `whereisai/uae` | 真正缺失 | — | — | — | —（未解析到） | 1 | 无 |
| `writer/palmyra` | 机构 Logo 回退 | `writer` | WRITER | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `writer/palmyra-vision` | 机构 Logo 回退 | `writer` | WRITER | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `xai/grok` | 品牌 Logo 复用 | `grok` | Grok | model（models/） | [families] 家族映射 | 11 | 无 |
| `xai/grok-build` | 品牌 Logo 复用 | `grok` | Grok | model（models/） | [families] 家族映射 | 1 | 无 |
| `xai/grok-code` | 品牌 Logo 复用 | `grok` | Grok | model（models/） | [families] 家族映射 | 1 | 无 |
| `xai/grok-imagine-image` | 品牌 Logo 复用 | `grok` | Grok | model（models/） | [families] 家族映射 | 3 | 无 |
| `xai/grok-imagine-video` | 品牌 Logo 复用 | `grok` | Grok | model（models/） | [families] 家族映射 | 2 | 无 |
| `xai/grok-imagine-video-lite` | 品牌 Logo 复用 | `grok` | Grok | model（models/） | [families] 家族映射 | 1 | 无 |
| `xai/grok-transcribe` | 品牌 Logo 复用 | `grok` | Grok | model（models/） | [families] 家族映射 | 1 | 无 |
| `xai/grok-tts` | 品牌 Logo 复用 | `grok` | Grok | model（models/） | [families] 家族映射 | 1 | 无 |
| `xai/grok-voice` | 品牌 Logo 复用 | `grok` | Grok | model（models/） | [families] 家族映射 | 1 | 无 |
| `xiaofengalg/mechvl` | 真正缺失 | — | — | — | —（未解析到） | 1 | 无 |
| `xiaomi/mimo` | 品牌 Logo 复用 | `mimo` | Xiaomi MiMo | model（models/） | [families] 家族映射 | 1 | 无 |
| `xiaomi/mimo-asr` | 品牌 Logo 复用 | `mimo` | Xiaomi MiMo | model（models/） | [families] 家族映射 | 1 | 无 |
| `xiaomi/mimo-flash` | 品牌 Logo 复用 | `mimo` | Xiaomi MiMo | model（models/） | [families] 家族映射 | 3 | 无 |
| `xiaomi/mimo-omni` | 品牌 Logo 复用 | `mimo` | Xiaomi MiMo | model（models/） | [families] 家族映射 | 1 | 无 |
| `xiaomi/mimo-pro` | 品牌 Logo 复用 | `mimo` | Xiaomi MiMo | model（models/） | [families] 家族映射 | 6 | 无 |
| `xiaomi/mimo-tts` | 品牌 Logo 复用 | `mimo` | Xiaomi MiMo | model（models/） | [families] 家族映射 | 4 | 无 |
| `xiaomi/xiaomi-ocr` | 机构 Logo 回退 | `xiaomi` | Xiaomi | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `zhipuai/autoglm` | 独立家族 Logo | `autoglm` | AutoGLM | model（models/） | [families] 家族映射 | 1 | 无 |
| `zhipuai/cogvideox` | 独立家族 Logo | `cogvideo` | CogVideoX | model（models/） | [families] 家族映射 | 1 | 无 |
| `zhipuai/cogview` | 独立家族 Logo | `cogview` | CogView | model（models/） | [families] 家族映射 | 1 | 无 |
| `zhipuai/glm` | 机构 Logo 回退 | `zhipuai` | Z.ai (智谱) | organization（organizations/） | [labs] 机构映射 | 9 | 无 |
| `zhipuai/glm-air` | 机构 Logo 回退 | `zhipuai` | Z.ai (智谱) | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `zhipuai/glm-asr` | 机构 Logo 回退 | `zhipuai` | Z.ai (智谱) | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `zhipuai/glm-embedding` | 机构 Logo 回退 | `zhipuai` | Z.ai (智谱) | organization（organizations/） | [labs] 机构映射 | 2 | 无 |
| `zhipuai/glm-flash` | 机构 Logo 回退 | `zhipuai` | Z.ai (智谱) | organization（organizations/） | [labs] 机构映射 | 5 | 无 |
| `zhipuai/glm-flash-legal` | 机构 Logo 回退 | `zhipuai` | Z.ai (智谱) | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `zhipuai/glm-image` | 机构 Logo 回退 | `zhipuai` | Z.ai (智谱) | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `zhipuai/glm-ocr` | 机构 Logo 回退 | `zhipuai` | Z.ai (智谱) | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `zhipuai/glm-tts` | 机构 Logo 回退 | `zhipuai` | Z.ai (智谱) | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `zhipuai/glm-turbo` | 机构 Logo 回退 | `zhipuai` | Z.ai (智谱) | organization（organizations/） | [labs] 机构映射 | 1 | 无 |
| `zhipuai/glmv` | 品牌 Logo 复用 | `glm-v` | GLM-V | model（models/） | [families] 家族映射 | 2 | 无 |
| `zhipuai/glmv-flash` | 品牌 Logo 复用 | `glm-v` | GLM-V | model（models/） | [families] 家族映射 | 1 | 无 |
| `zhipuai/glmv-turbo` | 品牌 Logo 复用 | `glm-v` | GLM-V | model（models/） | [families] 家族映射 | 1 | 无 |

## 来源快照和限制

2026-12-26 核对 [Models.dev API](https://models.dev/api.json) 330 个 ID，覆盖 327 个。[上游源码](https://github.com/anomalyco/models.dev/tree/e6f49335744537cf5a8025098676ee4f1713c825/providers) 另有 9 个 ID。[Android](https://github.com/chenlongapps/model-atlas-android/blob/f52b48b5aeba41f6cfe6d85ed7c94cf274fa3d7f/app/src/main/java/io/github/chenlongapps/modelatlas/ui/modeldetail/ProviderLogo.kt) 212 个映射中有 5 个仅见于[历史快照](https://github.com/anomalyco/models.dev/tree/c6cf55c3ed6ca56cccaaa639c4b19b996a705ded/providers)（ai21、clarifai、lilac、llmtech、tempr）。表中按并集计数，目录不表示当前可购买性。

受限资源按品牌逐项列出，收录不代表已获得授权。客户端应按自身授权决定是否展示。
- [alibaba](https://home.alibabagroup.com/en-US/resource-logos) 集团媒体库英文竖版标志；云服务另用 aliyun。媒体素材限指定编辑用途。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。 按原 PNG 描摹并修整，非官方 SVG。依据集团媒体库 PNG 的透明度边界分段拟合图形和英文字标，保留原橙色和字腔。
- [allenai](https://allenai.org/terms/2026-12-01) 第9节限制品牌标识使用。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [amazon](https://aws.amazon.com/trademark-guidelines/) 第三方文字引用许可不包括图形。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。 基于原 PNG 进行 AI 辅助重绘，非官方 SVG。依据官方触屏图标 PNG 手工建模白色微笑箭头，以轮廓采样优化上下弧线的贝塞尔控制点，保留深蓝方底。
- [andonlabs](https://pion.andonlabs.com/legal/terms) 官方 GitHub 组织 https://github.com/AndonLabs 的 460×460 标识；官网发布 Vending-Bench 2，页面直连 403，官方站点索引和 GitHub 组织身份核实。仅用于识别，未取得授权；收到权利人异议或条款更新即撤除。
- [anthropic](https://assets.claude.com/f7874b435aabdaee5f836e888b4439b9b56a934b.pdf) 品牌指引要求预先批准。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [arc-prize](https://arcprize.org/terms) 官方品牌包 Primary Logo；不使用 Secret Logo（ARC-AGI-1 秘密数据集符号）或 Verified Badge 冒充评测标识。Terms §2 将网站内容及标志限定于个人非商业/内部用途，并要求其他商业利用事前书面许可；未取得授权，仅供识别，收到异议即撤除；按官方比例保留颜色、字形和安全区域。
- [azure](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks) 图形商标须单独授权。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [bedrock](https://aws.amazon.com/trademark-guidelines/) 第三方文字引用许可不包括图形。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [bria](https://bria.ai/legal-lobby) 网站内容限指定个人用途。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [canopylabs](https://tos.canopylabs.ai/) 商标使用须书面同意。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [cartesia](https://www.cartesia.ai/legal/terms) 第4.2节限制复制标识。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [claude](https://assets.claude.com/f7874b435aabdaee5f836e888b4439b9b56a934b.pdf) 品牌指引要求预先批准。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [cloudflare](https://www.cloudflare.com/trademark/) 标志使用须书面授权。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [cognition](https://cognition.com/legal/website-terms-of-use) FrontierCode 与 Cognition 首页共用官方 favicon，非独立评测标识。原 SVG 的 CSS 明确指定普通黑色和深色白色，拆为原始两种主题呈现；默认 feBlend normal 属性省略，滤镜及路径保留。仅非背书识别；商业使用需事先授权，权利人异议时撤除。
- [cohere](https://cohere.com/terms-of-use) 第 9 节限制标识使用。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [deepseek](https://github.com/deepseek-ai/awesome-deepseek-integration/blob/main/docs/_logo%20svg/guidelines.md) 官方 ICON.svg，静态化原配色。项目 CC0 不授予商标权。品牌指示性使用附实际接入等条件。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [elorian-labs](https://platform.elorian.ai/terms) 服务素材分发和公开展示受限。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [fireworks](https://fireworks.ai/terms-of-service) 站点知识产权复制受限。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [gemini](https://partnermarketinghub.withgoogle.com/brands/google/branding-guidelines/how-to-show-googles-brand/) 企业及产品图标须申请许可。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [google](https://partnermarketinghub.withgoogle.com/brands/google/branding-guidelines/how-to-show-googles-brand/) 企业及产品图标须申请许可。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [hailuo](https://hailuoai.video/doc/terms-of-service.html) 图形商标需要事先书面同意。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [happyhorse](https://terms.alicdn.com/legal-agreement/terms/c_end_product_protocol/20260424133304918/20260424133304918.html) 服务协议限制复制标志。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [happywan](https://terms.alicdn.com/legal-agreement/terms/c_end_product_protocol/20261201181559640/20261201181559640.html) 服务协议限定内容使用范围。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [huawei](https://www.huawei.com/en/legal) 标志使用须书面许可。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [ibm](https://www.ibm.com/legal/copyright-trademark) 图形商标使用须申请。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [inworld](https://inworld.ai/brand) 媒体包有适用对象限制。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [kimi](https://www.kimi.ai/policies/logo-usage-terms) 限编辑、媒体和非商业宣传用途。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [klingai](https://kling.ai/docs/user-policy) 品牌使用受限，见 license_url，未取得品牌授权。仅作识别，收到权利人异议或限制条款更新即撤除。
- [liquid](https://www.liquid.ai/terms-conditions) 标识须事先书面批准。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [literal-labs](https://www.literal-labs.ai/about/brand-guide.html) 限自用或媒体报道。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。 官方矢量素材提取：从官网页首内嵌 SVG 提取同款完整路径，按原图标设置黑色、透明背景与方形视口；保留品牌指南授权限制。 原图来源：https://www.literal-labs.ai/images/favicon/apple-touch-icon.png
- [maa-amc](https://maa.org/wp-content/uploads/2025/05/MAA-Logo-Guidelines.pdf) 由 MAA 官方 AMC 参赛者门户展示的原生 204×70 PNG，官方 AMC 页面与竞赛指南明确 AIME 属 MAA AMC；保留完整 Icosahedron、MAA、AMC 字标。指南规定不得改变组件比例/颜色且有最小印刷尺寸与安全间距；授权未取得，仅识别，不表示背书，权利人异议即撤除。
- [meta](https://www.meta.com/brand/resources/meta/company-brand/) 公司标识使用须批准。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [microsoft](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks) 图形商标须单独授权。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [mimo](https://mimo.xiaomi.com/legal/service-agreement) 第 6.3 条要求事先书面同意。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [minimax](https://minimax.cn/brand-vi) 权限不可转让，超出适用场景须批准。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [nace-ai](https://www.nace.ai/policies/terms-of-service) 官方仓库 MIT，适用品牌条款另见 license_url。第10节要求许可，服务调用例外未核实。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [nova](https://aws.amazon.com/trademark-guidelines/) 品牌使用受限，见 license_url，未取得品牌授权。仅作识别，收到权利人异议或限制条款更新即撤除。
- [nvidia](https://www.nvidia.com/en-us/about-nvidia/legal-info/logo-brand-usage/) 官方品牌指南提供的 NVIDIA 垂直（首选）组合标识；仅去掉画布空白，眼形与文字比例未改动。有授权、完整组合及最小尺寸限制。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [openai](https://openai.com/brand/) 官方品牌包 Blossom 黑白两版，保留安全边距。用途限于明确允许的场景。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [ovh](https://www.ovhcloud.com/sites/default/files/external_files/trademark-usage-policy-en-30december-24.pdf) 官方标志使用须书面许可。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [particle-ai](https://particle.ai/terms) 宣传使用品牌须书面同意。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。 官方矢量素材提取：提取官网内嵌斜纹球矢量路径，按 Webclip 配准角度、裁切及各色带。 原图来源：https://cdn.prod.website-files.com/6ace8efc702b317d7a00de14/6ace8efc702b317d7a00dfac_Webclip.png
- [pfnet](https://www.preferred.jp/en/company/logo/) 标志使用须申请。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [quiverai](https://quiver.ai/legal/terms/) 服务内容复制和分发受限。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [qwen](https://qwen.ai/termsservice) 官方 Qwen 标识：qwen.ai 页面 og:image 与站点 favicon.ico 内嵌 PNG 字节一致，80×80 原始尺寸，未缩放、未改色。Qwen 服务条款 V.IP 明确禁止未经授权复制、修改、使用和发布该标志（2026-12-25 核验记录，条款页为客户端渲染，未重新取得纯文本）。按描述性识别收录，不表示已获许可；收到权利人异议或条款更新即撤除。仅映射 Qwen/QwQ 模型家族，不作为 Alibaba 机构标识。 图标库 SVG：Lobe Icons 同色路径按原图对齐留白。图标库 MIT 声明见 docs/third-party-notices.txt，不改变品牌使用限制。 原图来源：https://img.alicdn.com/imgextra/i4/O1CN01OXv3EM1FN8t9W4P79_!!6000000000474-2-tps-80-80.png
- [radixark](https://www.radixark.com/tos) 商标使用需要书面许可。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。 官方矢量素材提取：从官网字标提取前两条橙色图形路径，按原 favicon 对齐透明边距。 原图来源：https://www.radixark.com/images/radixark-favicon.png
- [rekaai](https://reka.ai/legal/terms-of-use) 第4.2节限制第三方产品中的使用。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [relace](https://relace.ai/legal/terms-of-use) 服务素材分发受限。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [sarvam](https://www.sarvam.ai/brand-guidelines) 权限不可转让，产品界面使用受限。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [sierra](https://sierra.ai/using-our-brand) 官方品牌指南 Primary symbol 素材包 Pinecone_green.svg；原始路径保留，至少四周 1/3 图形宽或高的留白，使用描述性识别且不暗示背书；按指南链接官网。收到权利人异议或条款更新即撤除。
- [stabilityai](https://stability.ai/2025-terms-of-service) 商标须事先许可。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [stanford](https://identity.stanford.edu/visual-identity/overview/) 校方标志用于校方活动，第三方使用受限。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。 官方矢量素材提取：提取官方同款图标的五条路径，内联填色并按原 PNG 还原红色 #8c191b、方形画布与留白。 原图来源：https://www-media.stanford.edu/assets/favicon/favicon-192x192.png
- [subquadratic](https://subq.ai/terms) 公开使用标志要求书面同意。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [tencent](https://www.tencent.com/newsroom/media-resources/logos/) 限指定个人或编辑用途。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [tether-data](https://tether.io/media/) 官网 Data 部门页头独立图形，非 USDt 代币图案。品牌素材有第三方使用限制。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [thinkingmachines](https://thinkingmachines.ai/legal/terms/) 出版宣传中使用品牌特征需书面同意。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。 基于原 PNG 进行 AI 辅助重绘，非官方 SVG。按原图测量两层同心圆角矩形的边界、圆角和填色，保留外角透明。
- [twelvelabs](https://www.twelvelabs.io/legal/tm-usage-guidelines) 机构及模型标志均要求书面同意。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [vertexai](https://partnermarketinghub.withgoogle.com/brands/google/branding-guidelines/how-to-show-googles-brand/) 企业及产品图标须申请许可。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。
- [xiaomi](https://mimo.xiaomi.com/legal/service-agreement) 第 6.3 条要求事先书面同意。仅供识别，不表示获得商标授权或背书。收到权利人异议或限制条款更新即撤除。 官方矢量素材提取：提取官网页头内联 SVG 的外轮廓和 mi 字形，移除悬停房屋图形，按原图还原位置及橙色。 原图来源：https://i02.appmifile.com/i18n/scm/favicon.png

## 缺失与复核方向

机构和真正缺失家族按下方同名机构章节查阅官网、已查来源与逐项原因。机构缺图应复查品牌包和授权；真正缺失家族指家族映射、统一模型覆盖与机构回退均无可用 Logo 的家族。品牌复用与机构回退是正常覆盖方式，不是资源收集失败。模型展示缺失另见 logos.json 的 missing.models 或 Explorer 的“只看缺失”（含无 family 模型的缺口）。

### 模型研发机构缺失

- `cognitivecomputations` · [官网](https://huggingface.co/cognitivecomputations) · [核查依据](#audit-cognitivecomputations)
- `gryphe` · [官网](https://huggingface.co/Gryphe) · [核查依据](#audit-gryphe)
- `hexgrad` · [官网](https://github.com/hexgrad) · [核查依据](#audit-hexgrad)
- `intfloat` · [官网](https://huggingface.co/intfloat) · [核查依据](#audit-intfloat)
- `jaredpalmer` · [官网](https://jaredpalmer.com/) · [核查依据](#audit-jaredpalmer)
- `lykon` · [官网](https://huggingface.co/Lykon) · [核查依据](#audit-lykon)
- `mancer` · [官网](https://mancer.tech/) · [核查依据](#audit-mancer)
- `moondream` · [官网](https://moondream.ai/) · [核查依据](#audit-moondream)
- `pixverse` · 需核实官网及品牌身份
- `salesforce` · 需核实官网及品牌身份
- `sao10k` · [官网](https://huggingface.co/Sao10K) · [核查依据](#audit-sao10k)
- `shibing624` · [官网](https://github.com/shibing624) · [核查依据](#audit-shibing624)
- `thedrummer` · [官网](https://huggingface.co/TheDrummer) · [核查依据](#audit-thedrummer)
- `thenlper` · [官网](https://huggingface.co/thenlper) · [核查依据](#audit-thenlper)
- `undi95` · [官网](https://huggingface.co/Undi95) · [核查依据](#audit-undi95)
- `whereisai` · [官网](https://huggingface.co/WhereIsAI) · [核查依据](#audit-whereisai)
- `xiaofengalg` · [官网](https://huggingface.co/XiaofengAlg) · [核查依据](#audit-xiaofengalg)

### 真正缺失的模型家族

- `gryphe/mythomax` · [官网](https://huggingface.co/Gryphe) · [核查依据](#audit-gryphe)
- `hexgrad/kokoro` · [官网](https://github.com/hexgrad) · [核查依据](#audit-hexgrad)
- `intfloat/e5-base` · [官网](https://huggingface.co/intfloat) · [核查依据](#audit-intfloat)
- `intfloat/e5-large` · [官网](https://huggingface.co/intfloat) · [核查依据](#audit-intfloat)
- `intfloat/e5-multilingual` · [官网](https://huggingface.co/intfloat) · [核查依据](#audit-intfloat)
- `jaredpalmer/kev` · [官网](https://jaredpalmer.com/) · [核查依据](#audit-jaredpalmer)
- `lykon/dreamshaper` · [官网](https://huggingface.co/Lykon) · [核查依据](#audit-lykon)
- `mancer/weaver` · [官网](https://mancer.tech/) · [核查依据](#audit-mancer)
- `pixverse/pixverse` · 需核实官网及品牌身份
- `salesforce/sov-omni-mini` · 需核实官网及品牌身份
- `sao10k/euryale` · [官网](https://huggingface.co/Sao10K) · [核查依据](#audit-sao10k)
- `sao10k/lunaris` · [官网](https://huggingface.co/Sao10K) · [核查依据](#audit-sao10k)
- `thedrummer/cydonia` · [官网](https://huggingface.co/TheDrummer) · [核查依据](#audit-thedrummer)
- `thedrummer/skyfall` · [官网](https://huggingface.co/TheDrummer) · [核查依据](#audit-thedrummer)
- `thedrummer/unslopnemo` · [官网](https://huggingface.co/TheDrummer) · [核查依据](#audit-thedrummer)
- `undi95/remm` · [官网](https://huggingface.co/Undi95) · [核查依据](#audit-undi95)
- `whereisai/uae` · [官网](https://huggingface.co/WhereIsAI) · [核查依据](#audit-whereisai)
- `xiaofengalg/mechvl` · [官网](https://huggingface.co/XiaofengAlg) · [核查依据](#audit-xiaofengalg)

### 模型实际展示缺失

- `gryphe/mythomax-l2-13b` · [官网](https://huggingface.co/Gryphe) · [核查依据](#audit-gryphe)
- `hexgrad/kokoro-82m` · [官网](https://github.com/hexgrad) · [核查依据](#audit-hexgrad)
- `intfloat/e5-base-v2` · [官网](https://huggingface.co/intfloat) · [核查依据](#audit-intfloat)
- `intfloat/e5-large-v2` · [官网](https://huggingface.co/intfloat) · [核查依据](#audit-intfloat)
- `intfloat/multilingual-e5-large` · [官网](https://huggingface.co/intfloat) · [核查依据](#audit-intfloat)
- `intfloat/multilingual-e5-large-instruct` · [官网](https://huggingface.co/intfloat) · [核查依据](#audit-intfloat)
- `jaredpalmer/kev-4b` · [官网](https://jaredpalmer.com/) · [核查依据](#audit-jaredpalmer)
- `lykon/dreamshaper-8-lcm` · [官网](https://huggingface.co/Lykon) · [核查依据](#audit-lykon)
- `mancer/weaver` · [官网](https://mancer.tech/) · [核查依据](#audit-mancer)
- `pixverse/pixverse-v6` · 需核实官网及品牌身份
- `pixverse/pixverse-v7` · 需核实官网及品牌身份
- `salesforce/sov-omni-1-mini` · 需核实官网及品牌身份
- `sao10k/l3-lunaris-8b` · [官网](https://huggingface.co/Sao10K) · [核查依据](#audit-sao10k)
- `sao10k/l3.1-euryale-70b` · [官网](https://huggingface.co/Sao10K) · [核查依据](#audit-sao10k)
- `sao10k/l3.3-euryale-70b` · [官网](https://huggingface.co/Sao10K) · [核查依据](#audit-sao10k)
- `thedrummer/cydonia-24b-v4.1` · [官网](https://huggingface.co/TheDrummer) · [核查依据](#audit-thedrummer)
- `thedrummer/skyfall-36b-v2` · [官网](https://huggingface.co/TheDrummer) · [核查依据](#audit-thedrummer)
- `thedrummer/unslopnemo-12b` · [官网](https://huggingface.co/TheDrummer) · [核查依据](#audit-thedrummer)
- `undi95/remm-slerp-l2-13b` · [官网](https://huggingface.co/Undi95) · [核查依据](#audit-undi95)
- `whereisai/uae-large-v1` · [官网](https://huggingface.co/WhereIsAI) · [核查依据](#audit-whereisai)
- `xiaofengalg/mechvl-4b-rl` · [官网](https://huggingface.co/XiaofengAlg) · [核查依据](#audit-xiaofengalg)

### API 服务商

- `above` [above.dev](https://above.dev/docs) · 通用闪电或终端图形，未确认专属品牌。复查官方品牌包、页头及高清站点图标。
- `ainetcafe` [ainetcafe](https://ainetcafe.com/k3/guides/) · 官网 favicon 仅为闪电 emoji，不作品牌图形。复查官方品牌包、页头及高清站点图标。
- `dinference` [DInference](https://dinference.com) · 官网以通用终端提示符作为 favicon 和站点 Logo，缺少可区分的专属标识。复查官方品牌包、页头及高清站点图标。

### 评测机构及榜单维护方


### 评测项目（含主办方回退）

- `gpqa` [GPQA](https://arxiv.org/abs/2311.12022) · 未确认独立标识或可用主办方。复查官方品牌包、页头及高清站点图标。
- `gpqa-diamond` [GPQA Diamond](https://arxiv.org/abs/2311.12022) · 未确认独立标识或可用主办方。复查官方品牌包、页头及高清站点图标。
- `gpqa-diamond-pass1` [GPQA Diamond](https://arxiv.org/abs/2311.12022) · 未确认独立标识或可用主办方。复查官方品牌包、页头及高清站点图标。
- `math` [MATH](https://arxiv.org/abs/2103.03874) · 未确认独立标识或可用主办方。复查官方品牌包、页头及高清站点图标。
- `mmlu-redux` [MMLU-Redux](https://arxiv.org/abs/2406.04127) · 未确认独立标识或可用主办方。复查官方品牌包、页头及高清站点图标。
- `scicode` [SciCode](https://arxiv.org/abs/2407.13168) · 未确认独立标识或可用主办方。复查官方品牌包、页头及高清站点图标。
- `screenspot-pro` [ScreenSpot-Pro](https://arxiv.org/abs/2504.07981) · 未确认独立标识或可用主办方。复查官方品牌包、页头及高清站点图标。

### 仅有主办方标识的评测

- `aa-3d-v1` [AA-3D](https://artificialanalysis.ai/articles/aa-3d) · 暂无已核实独立图标，使用 `artificial-analysis`，后续复查项目发布页。
- `aa-analystagent` [AA-AnalystAgent](https://artificialanalysis.ai/methodology/intelligence-benchmarking) · 暂无已核实独立图标，使用 `artificial-analysis`，后续复查项目发布页。
- `aa-briefcase-v1.1` [AA-Briefcase](https://artificialanalysis.ai/evaluations/aa-briefcase) · 暂无已核实独立图标，使用 `artificial-analysis`，后续复查项目发布页。
- `aa-briefcase-v1.1-rubric` [AA-Briefcase](https://artificialanalysis.ai/evaluations/aa-briefcase) · 暂无已核实独立图标，使用 `artificial-analysis`，后续复查项目发布页。
- `aa-coding-agent-index-v1.1` [Artificial Analysis Coding Agent Index](https://artificialanalysis.ai/methodology/coding-agents-benchmarking) · 暂无已核实独立图标，使用 `artificial-analysis`，后续复查项目发布页。
- `aa-coding-agent-index-v1.4` [Artificial Analysis Coding Agent Index](https://artificialanalysis.ai/methodology/coding-agents-benchmarking) · 暂无已核实独立图标，使用 `artificial-analysis`，后续复查项目发布页。
- `aa-coding-agent-index-v2.0` [Artificial Analysis Coding Agent Index](https://artificialanalysis.ai/methodology/coding-agents-benchmarking) · 暂无已核实独立图标，使用 `artificial-analysis`，后续复查项目发布页。
- `aa-coding-agent-index-v2.1` [Artificial Analysis Coding Agent Index](https://artificialanalysis.ai/agents/coding-agents) · 暂无已核实独立图标，使用 `artificial-analysis`，后续复查项目发布页。
- `aa-coding-index` [Artificial Analysis Coding Index](https://artificialanalysis.ai/articles/north-mini-code-cohere-s-small-coding-focused-moe-model) · 暂无已核实独立图标，使用 `artificial-analysis`，后续复查项目发布页。
- `aa-lcr-v1.1` [AA-LCR](https://huggingface.co/datasets/ArtificialAnalysis/AA-LCR) · 暂无已核实独立图标，使用 `artificial-analysis`，后续复查项目发布页。
- `aa-omniscience-v1.1` [AA-Omniscience](https://artificialanalysis.ai/evaluations/omniscience) · 暂无已核实独立图标，使用 `artificial-analysis`，后续复查项目发布页。
- `aa-omniscience-v1.1-accuracy` [AA-Omniscience](https://artificialanalysis.ai/evaluations/omniscience) · 暂无已核实独立图标，使用 `artificial-analysis`，后续复查项目发布页。
- `aa-omniscience-v1.1-hallucination` [AA-Omniscience](https://artificialanalysis.ai/evaluations/omniscience) · 暂无已核实独立图标，使用 `artificial-analysis`，后续复查项目发布页。
- `aider-polyglot` [Aider Polyglot](https://aider.chat/docs/leaderboards/) · 暂无已核实独立图标，使用 `aider`，后续复查项目发布页。
- `aime-2024-cons64` [AIME 2024](https://arxiv.org/pdf/2501.12948v2#page=61) · 暂无已核实独立图标，使用 `maa-amc`，后续复查项目发布页。
- `aime-2024-pass1` [AIME 2024](https://arxiv.org/pdf/2501.12948v2#page=41) · 暂无已核实独立图标，使用 `maa-amc`，后续复查项目发布页。
- `aime-2025` [AIME 2025](https://math-ai-org.github.io/aime25/) · 暂无已核实独立图标，使用 `maa-amc`，后续复查项目发布页。
- `aime-2026` [AIME 2026](https://huggingface.co/meta-models/Muse-Glimmer-30B) · 暂无已核实独立图标，使用 `maa-amc`，后续复查项目发布页。
- `aime-2026-avg16` [AIME 2026](https://huggingface.co/openpangu/openPangu-2.0-Flash) · 暂无已核实独立图标，使用 `maa-amc`，后续复查项目发布页。
- `androidworld` [AndroidWorld](https://github.com/google-research/android_world) · 暂无已核实独立图标，使用 `google`，后续复查项目发布页。
- `anthropic-organic-chemistry` [Organic Chemistry](https://www.anthropic.com/claude-opus-4-6-system-card#page=46) · 暂无已核实独立图标，使用 `anthropic`，后续复查项目发布页。
- `anthropic-phylogenetics` [Phylogenetics](https://www.anthropic.com/claude-opus-4-6-system-card#page=46) · 暂无已核实独立图标，使用 `anthropic`，后续复查项目发布页。
- `anthropic-structural-biology` [Structural Biology](https://www.anthropic.com/claude-opus-4-6-system-card#page=46) · 暂无已核实独立图标，使用 `anthropic`，后续复查项目发布页。
- `apex-agents-aa` [APEX-Agents-AA](https://artificialanalysis.ai/evaluations/apex-agents-aa) · 暂无已核实独立图标，使用 `artificial-analysis`，后续复查项目发布页。
- `apex-agents-v1.1` [APEX-Agents](https://www.mercor.com/blog/introducing-apex-agents-1-1/) · 暂无已核实独立图标，使用 `mercor`，后续复查项目发布页。
- `arc-agi-1` [ARC-AGI-1](https://arcprize.org/arc-agi/1) · 暂无已核实独立图标，使用 `arc-prize`，后续复查项目发布页。
- `arc-agi-2` [ARC-AGI-2](https://arcprize.org/arc-agi/2) · 暂无已核实独立图标，使用 `arc-prize`，后续复查项目发布页。
- `artificial-analysis-intelligence-index-v4.0` [Artificial Analysis Intelligence Index](https://artificialanalysis.ai/methodology/intelligence-benchmarking) · 暂无已核实独立图标，使用 `artificial-analysis`，后续复查项目发布页。
- `artificial-analysis-intelligence-index-v4.1` [Artificial Analysis Intelligence Index](https://artificialanalysis.ai/methodology/intelligence-benchmarking) · 暂无已核实独立图标，使用 `artificial-analysis`，后续复查项目发布页。
- `artificial-analysis-intelligence-index-v4.1.1` [Artificial Analysis Intelligence Index](https://artificialanalysis.ai/methodology/intelligence-benchmarking) · 暂无已核实独立图标，使用 `artificial-analysis`，后续复查项目发布页。
- `artificial-analysis-intelligence-index-v4.3` [Artificial Analysis Intelligence Index](https://artificialanalysis.ai/methodology/intelligence-benchmarking) · 暂无已核实独立图标，使用 `artificial-analysis`，后续复查项目发布页。
- `artificial-analysis-intelligence-index-v5` [Artificial Analysis Intelligence Index](https://artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index) · 暂无已核实独立图标，使用 `artificial-analysis`，后续复查项目发布页。
- `artificial-analysis-intelligence-index-v5.0` [Artificial Analysis Intelligence Index](https://artificialanalysis.ai/methodology/intelligence-benchmarking) · 暂无已核实独立图标，使用 `artificial-analysis`，后续复查项目发布页。
- `artificial-analysis-intelligence-index-v5.0.2` [Artificial Analysis Intelligence Index](https://artificialanalysis.ai/methodology/intelligence-benchmarking) · 暂无已核实独立图标，使用 `artificial-analysis`，后续复查项目发布页。
- `artificial-analysis-intelligence-index-v5.1.1` [Artificial Analysis Intelligence Index](https://artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index) · 暂无已核实独立图标，使用 `artificial-analysis`，后续复查项目发布页。
- `automationbench-aa` [AutomationBench-AA](https://artificialanalysis.ai/evaluations/automationbench-aa) · 暂无已核实独立图标，使用 `artificial-analysis`，后续复查项目发布页。
- `automationbench-aa-v1.0.6` [AutomationBench-AA](https://artificialanalysis.ai/evaluations/automationbench-aa) · 暂无已核实独立图标，使用 `artificial-analysis`，后续复查项目发布页。
- `automationbench-v1.0.6` [AutomationBench](https://zapier.com/benchmarks) · 暂无已核实独立图标，使用 `zapier`，后续复查项目发布页。
- `automationbench-v1.0.6-pass1` [AutomationBench](https://github.com/zapier/AutomationBench) · 暂无已核实独立图标，使用 `zapier`，后续复查项目发布页。
- `biomysterybench` [BioMysteryBench](https://www.vals.ai/benchmarks/biomysterybench) · 暂无已核实独立图标，使用 `anthropic`，后续复查项目发布页。
- `browsecomp` [BrowseComp](https://openai.com/index/browsecomp/) · 暂无已核实独立图标，使用 `openai`，后续复查项目发布页。
- `c-simpleqa-correct` [C-SimpleQA](https://arxiv.org/abs/2411.07140) · 暂无已核实独立图标，使用 `openstellar-team`，后续复查项目发布页。
- `chartography` [Chartography](https://surgehq.ai/benchmarks/chartography) · 暂无已核实独立图标，使用 `surge-ai`，后续复查项目发布页。
- `chartography-accuracy` [Chartography](https://surgehq.ai/benchmarks/chartography) · 暂无已核实独立图标，使用 `surge-ai`，后续复查项目发布页。
- `chartography-pass1` [Chartography](https://surgehq.ai/benchmarks/chartography) · 暂无已核实独立图标，使用 `surge-ai`，后续复查项目发布页。
- `chinese-simpleqa` [Chinese SimpleQA](https://arxiv.org/abs/2411.07140) · 暂无已核实独立图标，使用 `openstellar-team`，后续复查项目发布页。
- `code-migration-v1.1` [Code Migration v1.1](https://www.vals.ai/benchmarks/code-migration-v1-1) · 暂无已核实独立图标，使用 `vals-ai`，后续复查项目发布页。
- `codeforces-percentile` [Codeforces](https://arxiv.org/pdf/2501.12948v2#page=41) · 暂无已核实独立图标，使用 `codeforces`，后续复查项目发布页。
- `codeforces-rating` [Codeforces](https://arxiv.org/pdf/2501.12948v2#page=41) · 暂无已核实独立图标，使用 `codeforces`，后续复查项目发布页。
- `cursorbench-v3.2.0` [CursorBench](https://cursor.com/en-US/cursorbench) · 暂无已核实独立图标，使用 `cursor`，后续复查项目发布页。
- `cursorbench-v4.0` [CursorBench](https://cursor.com/en-US/cursorbench) · 暂无已核实独立图标，使用 `cursor`，后续复查项目发布页。
- `cursorbench-v4.1` [CursorBench](https://cursor.com/en-US/cursorbench) · 暂无已核实独立图标，使用 `cursor`，后续复查项目发布页。
- `deepsearchqa` [DeepSearchQA](https://huggingface.co/datasets/google/deepsearchqa) · 暂无已核实独立图标，使用 `google`，后续复查项目发布页。
- `deepswe-v1.1` [DeepSWE](https://deepswe.datacurve.ai/) · 暂无已核实独立图标，使用 `datacurve`，后续复查项目发布页。
- `deepswe-v1.1-resolved` [DeepSWE](https://deepswe.datacurve.ai/blog/deepswe-v1-1) · 暂无已核实独立图标，使用 `datacurve`，后续复查项目发布页。
- `drop` [DROP](https://arxiv.org/abs/1903.00161) · 暂无已核实独立图标，使用 `allenai`，后续复查项目发布页。
- `emb-v1.1` [EMB v1.1](https://www.vals.ai/benchmarks/emb-v1-1) · 暂无已核实独立图标，使用 `vals-ai`，后续复查项目发布页。
- `enterpriseops-gym-aa` [EnterpriseOps-Gym-AA](https://artificialanalysis.ai/methodology/intelligence-benchmarking) · 暂无已核实独立图标，使用 `artificial-analysis`，后续复查项目发布页。
- `finance-agent-v2.1` [Finance Agent v2.1](https://www.vals.ai/benchmarks/fabv2-1) · 暂无已核实独立图标，使用 `vals-ai`，后续复查项目发布页。
- `frames` [FRAMES](https://arxiv.org/abs/2409.12941) · 暂无已核实独立图标，使用 `google`，后续复查项目发布页。
- `frontiercode-v2` [FrontierCode](https://cognition.com/frontiercode) · 暂无已核实独立图标，使用 `cognition`，后续复查项目发布页。
- `frontiermath` [FrontierMath](https://arxiv.org/abs/2411.04872) · 暂无已核实独立图标，使用 `epoch-ai`，后续复查项目发布页。
- `frontiermath-v2-tier-1-3` [FrontierMath](https://epoch.ai/frontiermath) · 暂无已核实独立图标，使用 `epoch-ai`，后续复查项目发布页。
- `frontiermath-v2-tier-4` [FrontierMath](https://epoch.ai/frontiermath) · 暂无已核实独立图标，使用 `epoch-ai`，后续复查项目发布页。
- `gdm-mrcr-v2` [GDM-MRCR](https://github.com/google-deepmind/eval_hub/blob/master/eval_hub/mrcr_v2/README.md) · 暂无已核实独立图标，使用 `google`，后续复查项目发布页。
- `gdp-pdf-aa` [GDP.pdf](https://artificialanalysis.ai/evaluations/gdp-pdf) · 暂无已核实独立图标，使用 `artificial-analysis`，后续复查项目发布页。
- `gdpval` [GDPval](https://openai.com/index/gdpval/) · 暂无已核实独立图标，使用 `openai`，后续复查项目发布页。
- `gdpval-aa-v2` [GDPval-AA](https://artificialanalysis.ai/evaluations/gdpval-aa) · 暂无已核实独立图标，使用 `artificial-analysis`，后续复查项目发布页。
- `gdpval-aa-v2.1` [GDPval-AA](https://artificialanalysis.ai/evaluations/gdpval-aa) · 暂无已核实独立图标，使用 `artificial-analysis`，后续复查项目发布页。
- `gdpval-v2` [GDPval](https://openai.com/index/introducing-gpt-6-2-astra-sol/) · 暂无已核实独立图标，使用 `openai`，后续复查项目发布页。
- `graphwalks` [GraphWalks](https://openai.com/index/gpt-4-1/) · 暂无已核实独立图标，使用 `openai`，后续复查项目发布页。
- `harvey-lab-aa-v1.1` [Harvey LAB-AA](https://artificialanalysis.ai/evaluations/harvey-lab-aa) · 暂无已核实独立图标，使用 `artificial-analysis`，后续复查项目发布页。
- `healthbench` [HealthBench](https://arxiv.org/abs/2505.08775) · 暂无已核实独立图标，使用 `openai`，后续复查项目发布页。
- `healthbench-professional` [HealthBench Professional](https://arxiv.org/abs/2604.27470) · 暂无已核实独立图标，使用 `openai`，后续复查项目发布页。
- `hlab-vals-v1.1` [HLAB-Vals-1.1](https://www.vals.ai/benchmarks/hlab) · 暂无已核实独立图标，使用 `vals-ai`，后续复查项目发布页。
- `hle-verified` [HLE-Verified](https://arxiv.org/abs/2602.13964) · 暂无已核实独立图标，使用 `skyeval`，后续复查项目发布页。
- `humaneval` [HumanEval](https://arxiv.org/abs/2107.03374) · 暂无已核实独立图标，使用 `openai`，后续复查项目发布页。
- `ifbench` [IFBench](https://github.com/allenai/IFBench) · 暂无已核实独立图标，使用 `allenai`，后续复查项目发布页。
- `ifeval` [IFEval](https://arxiv.org/abs/2311.07911) · 暂无已核实独立图标，使用 `google`，后续复查项目发布页。
- `immigration-bench` [Immigration Bench](https://www.vals.ai/benchmarks/immigration) · 暂无已核实独立图标，使用 `vals-ai`，后续复查项目发布页。
- `lab-bench-figqa` [LAB-Bench FigQA](https://arxiv.org/abs/2407.10362) · 暂无已核实独立图标，使用 `futurehouse`，后续复查项目发布页。
- `legal-research-bench-v1` [Legal Research Bench](https://www.vals.ai/benchmarks/legal_research) · 暂无已核实独立图标，使用 `vals-ai`，后续复查项目发布页。
- `math-500` [MATH-500](https://github.com/openai/prm800k) · 暂无已核实独立图标，使用 `openai`，后续复查项目发布页。
- `matharena-apex` [MathArena Apex](https://matharena.ai/apex/) · 暂无已核实独立图标，使用 `matharena`，后续复查项目发布页。
- `matharena-apex-shortlist` [MathArena Apex Shortlist](https://matharena.ai/?comp=apex--shortlist_2025) · 暂无已核实独立图标，使用 `matharena`，后续复查项目发布页。
- `mcp-atlas` [MCP Atlas](https://labs.scale.com/leaderboard/mcp_atlas) · 暂无已核实独立图标，使用 `scale-ai`，后续复查项目发布页。
- `mgsm` [MGSM](https://github.com/google-research/url-nlp/tree/main/mgsm) · 暂无已核实独立图标，使用 `google`，后续复查项目发布页。
- `mmlu` [MMLU](https://arxiv.org/abs/2009.03300) · 暂无已核实独立图标，使用 `cais`，后续复查项目发布页。
- `mmlu-pro` [MMLU-Pro](https://arxiv.org/abs/2406.01574) · 暂无已核实独立图标，使用 `tiger-lab`，后续复查项目发布页。
- `mmlu-pro-em` [MMLU-Pro](https://arxiv.org/abs/2406.01574) · 暂无已核实独立图标，使用 `tiger-lab`，后续复查项目发布页。
- `mmmlu` [MMMLU](https://huggingface.co/datasets/openai/MMMLU) · 暂无已核实独立图标，使用 `openai`，后续复查项目发布页。
- `modeldial-coding` [ModelDial Coding](https://modeldial.com/leaderboard/coding) · 暂无已核实独立图标，使用 `modeldial`，后续复查项目发布页。
- `modeldial-writing` [ModelDial Writing](https://modeldial.com/leaderboard/writing) · 暂无已核实独立图标，使用 `modeldial`，后续复查项目发布页。
- `nl2repo-bench` [NL2Repo-Bench](https://proceedings.mlr.press/v306/ding26j.html) · 暂无已核实独立图标，使用 `multimodal-art-projection`，后续复查项目发布页。
- `omnidocbench-v1.5` [OmniDocBench](https://github.com/opendatalab/OmniDocBench) · 暂无已核实独立图标，使用 `opendatalab`，后续复查项目发布页。
- `omnidocbench-v1.5-edit-distance` [OmniDocBench](https://github.com/opendatalab/OmniDocBench) · 暂无已核实独立图标，使用 `opendatalab`，后续复查项目发布页。
- `openai-mrcr-v2` [OpenAI MRCR](https://huggingface.co/datasets/openai/mrcr) · 暂无已核实独立图标，使用 `openai`，后续复查项目发布页。
- `paperbench` [PaperBench](https://openai.com/index/paperbench/) · 暂无已核实独立图标，使用 `openai`，后续复查项目发布页。
- `proofbench-v1.1` [ProofBench v1.1](https://www.vals.ai/benchmarks/proof_bench) · 暂无已核实独立图标，使用 `vals-ai`，后续复查项目发布页。
- `realworldqa` [RealWorldQA](https://huggingface.co/datasets/xai-org/RealworldQA) · 暂无已核实独立图标，使用 `xai`，后续复查项目发布页。
- `simpleqa` [SimpleQA](https://arxiv.org/abs/2411.04368) · 暂无已核实独立图标，使用 `openai`，后续复查项目发布页。
- `simpleqa-verified` [SimpleQA Verified](https://arxiv.org/abs/2509.07968) · 暂无已核实独立图标，使用 `google`，后续复查项目发布页。
- `swe-atlas-qna` [SWE-Atlas Codebase QnA](https://labs.scale.com/leaderboard/sweatlas-qna) · 暂无已核实独立图标，使用 `scale-ai`，后续复查项目发布页。
- `swe-atlas-qna-pass1` [SWE-Atlas Codebase QnA](https://artificialanalysis.ai/methodology/coding-agents-benchmarking) · 暂无已核实独立图标，使用 `scale-ai`，后续复查项目发布页。
- `swe-atlas-refactoring` [SWE-Atlas Refactoring](https://labs.scale.com/leaderboard/sweatlas-refactoring) · 暂无已核实独立图标，使用 `scale-ai`，后续复查项目发布页。
- `swe-atlas-tw` [SWE-Atlas Test Writing](https://labs.scale.com/leaderboard/sweatlas-tw) · 暂无已核实独立图标，使用 `scale-ai`，后续复查项目发布页。
- `swe-bench-pro` [SWE-bench Pro](https://labs.scale.com/leaderboard/swe_bench_pro_public) · 暂无已核实独立图标，使用 `scale-ai`，后续复查项目发布页。
- `swe-bench-pro-hard-aa` [SWE-Bench Pro](https://artificialanalysis.ai/methodology/coding-agents-benchmarking) · 暂无已核实独立图标，使用 `artificial-analysis`，后续复查项目发布页。
- `swe-bench-pro-v2` [SWE-bench Pro](https://huggingface.co/datasets/ScaleAI/SWE-bench_Pro) · 暂无已核实独立图标，使用 `scale-ai`，后续复查项目发布页。
- `swe-bench-pro-v2-hard` [SWE-bench Pro](https://huggingface.co/datasets/ScaleAI/SWE-bench_Pro) · 暂无已核实独立图标，使用 `scale-ai`，后续复查项目发布页。
- `tau2-telecom` [τ²-Bench Telecom](https://arxiv.org/abs/2506.07982) · 暂无已核实独立图标，使用 `sierra`，后续复查项目发布页。
- `tax-agent-bench` [Tax Agent Bench](https://www.vals.ai/benchmarks/tax_agent_bench) · 暂无已核实独立图标，使用 `vals-ai`，后续复查项目发布页。
- `vals-finance-index-v1` [Vals Finance Index](https://www.vals.ai/benchmarks/finance_index) · 暂无已核实独立图标，使用 `vals-ai`，后续复查项目发布页。
- `vals-index-v2.2` [Vals Index](https://www.vals.ai/benchmarks/vals_index) · 暂无已核实独立图标，使用 `vals-ai`，后续复查项目发布页。
- `vals-index-v2.3` [Vals Index](https://www.vals.ai/benchmarks/vals_index) · 暂无已核实独立图标，使用 `vals-ai`，后续复查项目发布页。
- `vals-legal-index-v1` [Vals Legal Index](https://www.vals.ai/benchmarks/legal_index) · 暂无已核实独立图标，使用 `vals-ai`，后续复查项目发布页。
- `vals-science-index-v1` [Vals Science Index](https://www.vals.ai/benchmarks/science_index) · 暂无已核实独立图标，使用 `vals-ai`，后续复查项目发布页。
- `vending-bench-v2` [Vending-Bench](https://andonlabs.com/evals/vending-bench-2) · 暂无已核实独立图标，使用 `andonlabs`，后续复查项目发布页。
- `vibe-code-bench-1-100-v1.1` [Vibe Code Bench 1-100 v1.1](https://www.vals.ai/benchmarks/vcb-1-100-v1-1) · 暂无已核实独立图标，使用 `vals-ai`，后续复查项目发布页。
- `vibe-code-bench-v1.1` [Vibe Code Bench v1.1](https://www.vals.ai/benchmarks/vibe-code) · 暂无已核实独立图标，使用 `vals-ai`，后续复查项目发布页。
- `wide-search` [WideSearch](https://arxiv.org/abs/2508.07999) · 暂无已核实独立图标，使用 `bytedance-seed`，后续复查项目发布页。

## 逐机构与家族核验记录

### 2026-12-26 PNG 矢量化核验（含主题变体）

以 [`f2e6a5c` 的原始资源](https://github.com/chenlongapps/model-atlas-data/tree/f2e6a5ce6642192864141c26aedd66f9a90b0e84/logos) 为比较基准。逐图的原始出处、矢量来源、处理方法及许可见 [Logo 索引](../logos/logos.toml) 的 `source`、`variant_sources`、`notes`、`conversion` 和 `license_url`。保留全部 ID、映射及权利分级。旧版记录中的 PNG 链接用于溯源；客户端请依据新版索引加载文件。

| 物理分类 | SVG 前 → 后 | PNG 前 → 后 |
|---|---:|---:|
| 模型 | 44 → 59 | 15 → 0 |
| 机构与供应商 | 358 → 407 | 52 → 3 |
| Benchmark | 13 → 17 | 4 → 0 |
| 合计 | 415 → 483 | 71 → 3 |

按 486 个文件计，SVG 占比从 85.39% 提升至 99.38%，图形文件从 4,463,620 减至 1,751,184 字节。68 个替换文件包括 15 个官方矢量提取件、1 个 Lobe Icons 图标（Qwen）、44 个 AI 辅助重绘件和 8 个经修整的描摹件。Aya、AMD Token Lab、Apodex 和 HeyGen 各含默认与深色两版。AI 辅助和描摹件均非官方 SVG。

- 以 Chrome 等比例渲染 16、24、32、48、64、128、256、512 px，检查透明、白、黑和浅深界面背景。Aider 辉光、Ling、Wan、SDAIA 和商汤的渐变为近似还原；K2 的笔刷纹理有少量简化。横向字标宜提供足够宽度。
- HeyGen 独立 SVG 原件内嵌位图，按同一透明轮廓重建两版。Nomic 官网 favicon 笔画及圆角有别，StepFun 官网 favicon 配色相反，均沿用原 PNG 的构图和颜色。
- 保留 `anthracite-org.png`（煤块裂纹、刻字高光与投影在分层描摹后失真）、`damo.png`（64 px 印章毛边及笔画断口在拟合后过于规整）和 `orcarouter.png`（虎鲸背部、尾鳍与腹部的立体光影未能准确还原）。三者均位于 `organizations/`。

以下为历史核验基线，保留当时的判断与证据。本次新增项见各节复核记录。


本清单记录人工联网核验的证据和缺口；不把模型文件或指标数据复制到文档。缺失条目留空，不推断或伪造标志。核验基线：2026-12-25，原始默认分支 `80aa72043096fa079fabf50292c5c504c52e1d9f`。

本次核验：150/150 个机构（路径 ID），模型版本总计 1197；机构映射 78，家族映射 85，资源 ID 120，模型覆盖 626，实际文件 132（2026-12-26 新增 `qwen`）。

2026-12-26 新规则：收录门槛只看素材真实可追溯、身份与映射准确；授权状况改为 `rights` 分级记录（`clear` / `unconfirmed` / `restricted`），条款明确禁止或须审批而未获批准的以 `RESTRICTED` 收录并在 notes 记录条款依据与撤除条件。未确认身份、形状或版本映射仍留空。

图标许可不等同于商标许可。每项均以真实已核验文件为准；组织/品牌映射详见 logos/logos.toml。

<a id="audit-abacusai"></a>

## `abacusai` (2 个版本)
- 官网：https://abacus.ai/；身份依据：https://abacus.ai/smaug。
- 机构 Logo：`abacusai`。已收集开源来源品牌标识；与官网身份核对。
- 家族 `dracarys`：无已核实独立 Logo；按可用机构标志回退。Dracarys 官方模型卡未确认独立标志；回退机构。；依据：https://huggingface.co/abacusai/Dracarys-Llama-3.1-70B-Instruct。
- 家族 `smaug-flash`：无已核实独立 Logo；按可用机构标志回退。Smaug 系列官方页面未确认可再分发的独立标志；回退机构。；依据：https://abacus.ai/smaug。

<a id="audit-affine"></a>

## `affine` (1 个版本)
- 官网：https://affine.io/；身份依据：https://affine.io/affine-i-9b.html。
- 机构 Logo：`affine`。官方身份及原始素材已核验；授权未明确，按 2026-12-25 新规则收录。
- 旧核查记录（保留历史）：缺失。身份核对：Bittensor Subnet 120（非 AFFiNE 文档应用）。官网资产在 https://github.com/AffineFoundation/affine/tree/main/website，存在 affine-logo.png 和 favicon.svg，但仓库根无许可证，授权待确认。
- 家族 `affine`：无已核实独立 Logo；按可用机构标志回退。在该系列的官方发布页/模型卡未确认具有可再分发的独立图形标识；由客户端回退至同机构标识或占位。；依据：https://affine.io/affine-i-9b.html。

- 新规则复核：`affine`（https://raw.githubusercontent.com/AffineFoundation/affine/main/website/favicon.svg）。具体许可状态与原图处理见 logos/logos.toml。历史家族条目的“暂缺”如已被明确映射或机构回退替代，以当前精确索引为准。

<a id="audit-ai21"></a>

## `ai21` (2 个版本)
- 官网：https://www.ai21.com/；身份依据：https://www.ai21.com/blog/announcing-jamba-model-family/。
- 机构 Logo：`ai21`。AI21 Labs 公开品牌标识、Jamba 系列同一研发机构；官方服务条款核查未确认 Jamba 独立可分发标识。
- 家族 `jamba-large`, `jamba-mini`：无已核实独立 Logo；按可用机构标志回退。在该系列的官方发布页/模型卡未确认具有可再分发的独立图形标识；由客户端回退至同机构标识或占位。；依据：https://www.ai21.com/blog/announcing-jamba-model-family/。

<a id="audit-aion-labs"></a>

## `aion-labs` (4 个版本)
- 官网：https://www.aionlabs.ai/；身份依据：https://www.aionlabs.ai/models/。
- 机构 Logo：`aion-labs`。已收集开源来源品牌标识；与官网身份核对。
- 家族 `aion`, `aion-mini`, `aion-rp`：无已核实独立 Logo；按可用机构标志回退。在该系列的官方发布页/模型卡未确认具有可再分发的独立图形标识；由客户端回退至同机构标识或占位。；依据：https://www.aionlabs.ai/models/。

<a id="audit-aisingapore"></a>

## `aisingapore` (1 个版本)
- 官网：https://aisingapore.org/；身份依据：https://sea-lion.ai/about/。
- 机构 Logo：`aisingapore`。官方身份及原始素材已核验；授权未明确，按 2026-12-25 新规则收录。
- 旧核查记录（保留历史）：缺失。官网标记及 SEA-LION 独立图形已识别，https://sea-lion.ai/terms-of-use/ 保留网站资产知识产权，未找到标识再分发授权；暂留空。
- 家族 `sea-lion`：无已核实独立 Logo；按可用机构标志回退。在该系列的官方发布页/模型卡未确认具有可再分发的独立图形标识；由客户端回退至同机构标识或占位。；依据：https://sea-lion.ai/about/。

- 新规则复核：`aisingapore`（https://aisingapore.org/wp-content/uploads/2022/08/AISG-Vertical-Logo-wo-tagline-RGB-Full-Colour-2-e1661302345866.png）。具体许可状态与原图处理见 logos/logos.toml。历史家族条目的“暂缺”如已被明确映射或机构回退替代，以当前精确索引为准。

<a id="audit-aleph-alpha"></a>

## `aleph-alpha` (1 个版本)
- 官网：https://aleph-alpha.com/；身份依据：https://aleph-alpha.com/news/kolibri-souveraene-ki-made-in-germany/。
- 机构 Logo：`aleph-alpha`。已收集开源来源品牌标识；与官网身份核对。
- 家族 `kolibri`：无已核实独立 Logo；按可用机构标志回退。Kolibri 发布曾有蜂鸟图案；原发布链接已重定向至 Bienenelfe，未核实当前可再分发的独立标志。；依据：https://aleph-alpha.com/news/kolibri-souveraene-ki-made-in-germany/。

<a id="audit-alibaba"></a>

## `alibaba` (114 个版本)
- 2026-12-26 补充核验：机构 `alibaba` → [alibaba](https://ali-home-data.oss-cn-hangzhou.aliyuncs.com/ecms-files/886024452/227dd295-99df-4f13-86b8-767b17c69c04.png)、家族 `alibaba/happyhorse` → [happyhorse](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/happyhorse.svg)、家族 `alibaba/happywan` → [happywan](https://www.happywan.com/icon.svg?icon.3owuqr659wit-.svg)。以下保留早期核查记录。
- 官网：https://www.alibabagroup.com/；身份依据：https://qwen.ai/。
- 机构 Logo：缺失。已识别 Alibaba Group 机构标识；官方媒体库仅向具有资质的媒体授权编辑用途，其他用途须书面许可，暂不提交企业标识。Qwen 家族已按 2026-12-26 规则单独收录 `qwen`（`rights = restricted`），不用它冒充集团标识。避免混淆 Alibaba.com 电商标志、阿里云服务商标志与集团品牌。https://home.alibabagroup.com/en-US/resource-logos Qwen/通义服务条款也明确未经授权不得复制相关图形；保留独立 Wan 官方 Apache-2.0 仓库素材。
- 家族 `gte`：无已核实独立 Logo；按可用机构标志回退。GTE 模型发布属 Alibaba NLP，未核实独立图形。；依据：https://huggingface.co/Alibaba-NLP/gte-large-en-v1.5。
- 家族 `happyhorse`：无已核实独立 Logo；按可用机构标志回退。官方条款明确禁止未经授权复制标志；暂不收录。；依据：https://terms.alicdn.com/legal-agreement/terms/c_end_product_protocol/20260424133304918/20260424133304918.html。
- 家族 `happywan`：无已核实独立 Logo；按可用机构标志回退。新品牌正式发布，但官网素材未确认再分发授权；暂不收录独立标识。；依据：https://terms.alicdn.com/legal-agreement/terms/c_end_product_protocol/20261201181559640/20261201181559640.html。
- 家族 `qwen`, `qwen-asr`, `qwen-asr-flash`, `qwen-audio`, `qwen-coder`, `qwen-coder-flash`, `qwen-coder-plus`, `qwen-decision`, `qwen-embedding`, `qwen-embedding-flash`, `qwen-flash`, `qwen-image`, `qwen-image-pro`, `qwen-image-turbo`, `qwen-max`, `qwen-mt-plus`, `qwen-omni`, `qwen-omni-flash`, `qwen-plus`, `qwen-reranker`, `qwen-tts`, `qwen-tts-flash`, `qwen-tts-plus`, `qwen-turbo`, `qwen-vl`, `qwen-vl-flash`, `qwen-vl-max`, `qwen-vl-plus`, `qwq`：`qwen`（`rights = restricted`）。官方现用蓝色标识，取自 qwen.ai 页面 og:image 与站点 favicon.ico 内嵌 PNG（字节一致，80×80，未缩放未改色）。Qwen 服务条款 V.IP 明确禁止未经授权复制、修改、使用和发布该标志；按描述性识别收录，不表示已获许可，收到异议即撤除。历史开源仓库的旧紫色文字组合标志不采用。；依据：https://qwen.ai/termsservice。
- 家族 `tongyi-embedding-vision`, `tongyi-embedding-vision-flash`：无已核实独立 Logo；按可用机构标志回退。通义 embedding 视觉系列，未确认独立图形。；依据：https://help.aliyun.com/zh/model-studio/embedding。
- 家族 `wan`：`wan`。官方 Wan 模型仓库独立标识。；依据：https://github.com/Wan-Video/Wan2.1。
- 家族 `z-image-turbo`：无已核实独立 Logo；按可用机构标志回退。独立模型名称非 Qwen，官方项目未核实独立标志再分发许可。；依据：https://github.com/Tongyi-MAI/Z-Image。

<a id="audit-allenai"></a>

## `allenai` (2 个版本)
- 2026-12-26 补充核验：机构 `allenai` → [allenai](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/ai2-color.svg)。以下保留早期核查记录。
- 官网：https://allenai.org/；身份依据：https://allenai.org/open-models。
- 机构 Logo：缺失。已查 Ai2、Molmo、olmOCR；Ai2 最新使用条款 §9 要求每次使用品牌标志均预先书面批准，未确认授权。https://allenai.org/terms/2026-12-01
- 家族 `molmo`, `olmocr`：无已核实独立 Logo；按可用机构标志回退。在该系列的官方发布页/模型卡未确认具有可再分发的独立图形标识；由客户端回退至同机构标识或占位。；依据：https://allenai.org/open-models。

<a id="audit-amazon"></a>

## `amazon` (16 个版本)
- 2026-12-26 补充核验：机构 `amazon` → [amazon](https://www.aboutamazon.com/_next/static/media/apple-touch-icon.706b1b87.png)、家族 `amazon/nova-lite` → [nova](https://github.com/anomalyco/models.dev/blob/e6f49335744537cf5a8025098676ee4f1713c825/providers/nova/logo.svg)、家族 `amazon/nova-micro` → [nova](https://github.com/anomalyco/models.dev/blob/e6f49335744537cf5a8025098676ee4f1713c825/providers/nova/logo.svg)、家族 `amazon/nova-premier` → [nova](https://github.com/anomalyco/models.dev/blob/e6f49335744537cf5a8025098676ee4f1713c825/providers/nova/logo.svg)、家族 `amazon/nova-pro` → [nova](https://github.com/anomalyco/models.dev/blob/e6f49335744537cf5a8025098676ee4f1713c825/providers/nova/logo.svg)、模型 `amazon/nova-2-5-sonic` → [nova](https://github.com/anomalyco/models.dev/blob/e6f49335744537cf5a8025098676ee4f1713c825/providers/nova/logo.svg)、模型 `amazon/nova-2-multimodal-embeddings` → [nova](https://github.com/anomalyco/models.dev/blob/e6f49335744537cf5a8025098676ee4f1713c825/providers/nova/logo.svg)、模型 `amazon/nova-2-sonic` → [nova](https://github.com/anomalyco/models.dev/blob/e6f49335744537cf5a8025098676ee4f1713c825/providers/nova/logo.svg)。以下保留早期核查记录。
- 官网：https://aws.amazon.com/；身份依据：https://docs.aws.amazon.com/bedrock/latest/userguide/model-cards.html。
- 机构 Logo：缺失。Amazon/AWS 与 Nova 独立品牌标识已识别，但未取得要求的授权。https://aws.amazon.com/trademark-guidelines/
- 家族 `ergo`, `nova-lite`, `nova-micro`, `nova-premier`, `nova-pro`, `titan-embed`：无已核实独立 Logo；按可用机构标志回退。Amazon Nova/Titan/Ergo 标志需授权；AWS Trademark Guidelines ©2026 规定第三方合理使用纯文本、不含 Logo。；依据：https://aws.amazon.com/trademark-guidelines/。
- 未声明 family 的模型（仅使用经核实的明确覆盖或机构回退）：`amazon/nova-2-5-sonic`, `amazon/nova-2-multimodal-embeddings`, `amazon/nova-2-sonic`。

<a id="audit-anthracite-org"></a>

## `anthracite-org` (1 个版本)
- 2026-12-26 复核已收录 机构 anthracite-org。具体原图与权利状态见 logos/logos.toml，以下保留旧核查记录。
- 官网：https://huggingface.co/anthracite-org；身份依据：https://huggingface.co/anthracite-org/magnum-v4-72b。
- 机构 Logo：缺失。官方 HF 组织与 Magnum 模型卡已核对；未找到有明确再分发条件的机构/模型标识，不将头像视为品牌。
- 家族 `magnum`：无已核实独立 Logo；按可用机构标志回退。在该系列的官方发布页/模型卡未确认具有可再分发的独立图形标识；由客户端回退至同机构标识或占位。；依据：https://huggingface.co/anthracite-org/magnum-v4-72b。

<a id="audit-anthropic"></a>

## `anthropic` (33 个版本)
- 2026-12-26 补充核验：机构 `anthropic` → [anthropic](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/anthropic.svg)、家族 `anthropic/claude-fable` → [claude](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/claude-color.svg)、家族 `anthropic/claude-haiku` → [claude](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/claude-color.svg)、家族 `anthropic/claude-mythos` → [claude](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/claude-color.svg)、家族 `anthropic/claude-opus` → [claude](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/claude-color.svg)、家族 `anthropic/claude-sonnet` → [claude](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/claude-color.svg)。以下保留早期核查记录。
- 官网：https://www.anthropic.com/；身份依据：https://claude.com/。
- 机构 Logo：缺失。授权待确认：Anthropic 和 Claude 标识均适用官方预先批准规定；不以第三方 MIT 许可替代品牌授权。https://assets.claude.com/f7874b435aabdaee5f836e888b4439b9b56a934b.pdf
- 家族 `claude-fable`, `claude-haiku`, `claude-mythos`, `claude-opus`, `claude-sonnet`：无已核实独立 Logo；按可用机构标志回退。Claude 系列独立星形标识已确认，Anthropic 官方 Trademark Guidelines 要求预先批准及由其供应指定图形。；依据：https://assets.claude.com/f7874b435aabdaee5f836e888b4439b9b56a934b.pdf。

<a id="audit-apodex"></a>

## `apodex` (1 个版本)
- 2026-12-26 复核已收录 机构 apodex。具体原图与权利状态见 logos/logos.toml，以下保留旧核查记录。
- 官网：https://www.apodex.com/；身份依据：https://huggingface.co/apodex/Apodex-1.1-mini。
- 机构 Logo：缺失。官网有实际图片标识，但无独立资产许可；未确认再分发权。
- 家族 `apodex-mini`：无已核实独立 Logo；按可用机构标志回退。在该系列的官方发布页/模型卡未确认具有可再分发的独立图形标识；由客户端回退至同机构标识或占位。；依据：https://huggingface.co/apodex/Apodex-1.1-mini。

<a id="audit-arcee-ai"></a>

## `arcee-ai` (4 个版本)
- 官网：https://www.arcee.ai/；身份依据：https://www.arcee.ai/trinity。
- 机构 Logo：`arcee-ai`。已收集开源来源品牌标识；与官网身份核对。
- 家族 `trinity-large`, `trinity-mini`, `trinity-nano`：无已核实独立 Logo；按可用机构标志回退。在该系列的官方发布页/模型卡未确认具有可再分发的独立图形标识；由客户端回退至同机构标识或占位。；依据：https://www.arcee.ai/trinity。

<a id="audit-assemblyai"></a>

## `assemblyai` (5 个版本)
- 官网：https://www.assemblyai.com/；身份依据：https://www.assemblyai.com/newsroom。
- 机构 Logo：`assemblyai`。已收集开源来源品牌标识；与官网身份核对。
- 家族 `assemblyai-tts`, `assemblyai-universal`：无已核实独立 Logo；按可用机构标志回退。在该系列的官方发布页/模型卡未确认具有可再分发的独立图形标识；由客户端回退至同机构标识或占位。；依据：https://www.assemblyai.com/newsroom。

<a id="audit-ath-maas"></a>

## `ath-maas` (1 个版本)
- 2026-12-26 补充核验：机构 `ath-maas` → [ath-maas](https://cdn-avatars.huggingface.co/v1/production/uploads/666a9d46a638e57bb7907929/CRc-9MCuH2q9hjTScyTPE.png)。以下保留早期核查记录。
- 2026-12-26 复核已收录 家族 ovis-ocr → ovis。具体原图与权利状态见 logos/logos.toml，以下保留旧核查记录。
- 官网：https://huggingface.co/ATH-MaaS；身份依据：https://huggingface.co/ATH-MaaS/OvisOCR3。
- 机构 Logo：缺失。核对 ATH-MaaS 机构/模型页；未找到可授权的 Ovis 或 ATH 独立图形，不使用其他阿里产品标志。
- 家族 `ovis-ocr`：无已核实独立 Logo；按可用机构标志回退。在该系列的官方发布页/模型卡未确认具有可再分发的独立图形标识；由客户端回退至同机构标识或占位。；依据：https://huggingface.co/ATH-MaaS/OvisOCR3。

<a id="audit-baai"></a>

## `baai` (8 个版本)
- 官网：https://www.baai.ac.cn/；身份依据：https://github.com/FlagOpen/FlagEmbedding。
- 机构 Logo：`baai`。已收集开源来源品牌标识；与官网身份核对。
- 家族 `bge`, `bge-base`, `bge-large`, `bge-reranker`, `bge-small`：无已核实独立 Logo；按可用机构标志回退。在该系列的官方发布页/模型卡未确认具有可再分发的独立图形标识；由客户端回退至同机构标识或占位。；依据：https://github.com/FlagOpen/FlagEmbedding。

<a id="audit-baichuan"></a>

## `baichuan` (1 个版本)
- 官网：https://www.baichuan-ai.com/；身份依据：https://www.baichuan-ai.com/blog/baichuan-M2。
- 机构 Logo：`baichuan`。已收集开源来源品牌标识；与官网身份核对。
- 家族 `baichuan-m`：无已核实独立 Logo；按可用机构标志回退。在该系列的官方发布页/模型卡未确认具有可再分发的独立图形标识；由客户端回退至同机构标识或占位。；依据：https://www.baichuan-ai.com/blog/baichuan-M2。

<a id="audit-baidu"></a>

## `baidu` (7 个版本)
- 官网：https://www.baidu.com/；身份依据：https://github.com/PaddlePaddle/ERNIE。
- 机构 Logo：`baidu`。已收集开源来源品牌标识；与官网身份核对。
- 家族 `cobuddy`：无已核实独立 Logo；按可用机构标志回退。未确认 CoBuddy 的模型品牌与百度其他产品标志对应关系。；依据：https://huggingface.co/baidu。
- 家族 `ernie`：`ernie`。文心大模型品牌标志。；依据：https://github.com/PaddlePaddle/ERNIE。
- 家族 `ernie-light-dt`：`ernie`。文心 ERNIE Light 由百度发布，复用文心品牌。；依据：https://github.com/PaddlePaddle/ERNIE。
- 家族 `unlimited-svg`：无已核实独立 Logo；按可用机构标志回退。官方命名 ERNIE Unlimited SVG；未找到独立 SVG 品牌图形，暂回退百度。；依据：https://github.com/PaddlePaddle/ERNIE。

<a id="audit-baseten"></a>

## `baseten` (5 个版本)
- 官网：https://labs.baseten.co/；身份依据：https://labs.baseten.co/articles/bison-1-and-groundhog-1-frontier-american-backbone-decision-models。
- 机构 Logo：`baseten`。Base Labs 为 Baseten 自有研究部门；其 bison 等型号不冒用其他机构的品牌标志。仅复用实际母机构标识。
- 家族 `bison`, `elephant`, `groundhog`, `joey`, `mammoth`：无已核实独立 Logo；按可用机构标志回退。在该系列的官方发布页/模型卡未确认具有可再分发的独立图形标识；由客户端回退至同机构标识或占位。；依据：https://labs.baseten.co/articles/bison-1-and-groundhog-1-frontier-american-backbone-decision-models。

<a id="audit-black-forest-labs"></a>

## `black-forest-labs` (18 个版本)
- 官网：https://bfl.ai/；身份依据：https://bfl.ai/brand。
- 机构 Logo：`black-forest-labs`。官网 press kit 小尺寸官方机构标志；FLUX 各版本使用同机构标识，避免将相同图形重复存储。
- 家族 `flux`, `flux-dev`, `flux-flex`, `flux-klein`, `flux-kontext-dev`, `flux-kontext-max`, `flux-kontext-pro`, `flux-max`, `flux-pro`, `flux-schnell`, `flux-video`：无已核实独立 Logo；按可用机构标志回退。在该系列的官方发布页/模型卡未确认具有可再分发的独立图形标识；由客户端回退至同机构标识或占位。；依据：https://bfl.ai/brand。

<a id="audit-bria"></a>

## `bria` (1 个版本)
- 2026-12-26 补充核验：机构 `bria` → [bria](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/briaai-color.svg)。以下保留早期核查记录。
- 官网：https://bria.ai/；身份依据：https://bria.ai/fibo。
- 机构 Logo：缺失。已查 Bria AI FIBO 官方模型及机构图形；Bria 网站条款 2022 明确将含品牌图形的内容限于个人信息用途，其他用途须事先书面许可。现行 legal lobby 也未找到独立商标素材再分发的明确许可，暂不提交。https://bria.ai/legal-lobby；https://pages.bria.ai/hubfs/Terms%20and%20Conditions/Bria%20-%20Website%20Terms%20of%20Use%20%28August%2030%2C%202022%29.pdf
- 家族 `fibo`：无已核实独立 Logo；按可用机构标志回退。在该系列的官方发布页/模型卡未确认具有可再分发的独立图形标识；由客户端回退至同机构标识或占位。；依据：https://bria.ai/fibo。

<a id="audit-butler"></a>

## `butler` (1 个版本)
- 官网：https://butlercompute.com/；身份依据：https://huggingface.co/butler-compute/Cicero。
- 机构 Logo：`butler`。已收集开源来源品牌标识；与官网身份核对。
- 家族 `cicero`：无已核实独立 Logo；按可用机构标志回退。在该系列的官方发布页/模型卡未确认具有可再分发的独立图形标识；由客户端回退至同机构标识或占位。；依据：https://huggingface.co/butler-compute/Cicero。

<a id="audit-bytedance-seed"></a>

## `bytedance-seed` (37 个版本)
- 2026-12-26 补充核验：模型 `bytedance-seed/seed-1-6` → [doubao](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/doubao-color.svg)、模型 `bytedance-seed/seed-1-6-flash` → [doubao](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/doubao-color.svg)、模型 `bytedance-seed/seed-2.0-lite` → [doubao](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/doubao-color.svg)、模型 `bytedance-seed/seed-2.0-pro` → [doubao](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/doubao-color.svg)、模型 `bytedance-seed/seed-2.1-lite` → [doubao](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/doubao-color.svg)、模型 `bytedance-seed/seed-2.2-turbo` → [doubao](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/doubao-color.svg)、模型 `bytedance-seed/seed-character-251128` → [doubao](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/doubao-color.svg)、模型 `bytedance-seed/seed-translation` → [doubao](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/doubao-color.svg)。以下保留早期核查记录。
- 官网：https://seed.bytedance.com/en/；身份依据：https://seed.bytedance.com/en/。
- 机构 Logo：`bytedance-seed`。已收集开源来源品牌标识；与官网身份核对。
- 家族 `coze-turbo`：无已核实独立 Logo；按可用机构标志回退。Coze 平台品牌存在，但未获得模型独立标识可再分发授权；不映射平台 logo。；依据：https://www.coze.com/open/docs/guides/terms_of_service?_lang=en。
- 家族 `seed`, `seed-code`, `seed-embedding`, `seed-flash`, `seed-lite`, `seed-mini`, `seed-oss`, `seed-pro`, `seed-translation`, `seed-tts`, `seed-turbo`, `ui-tars`：无已核实独立 Logo；按可用机构标志回退。在该系列的官方发布页/模型卡未确认具有可再分发的独立图形标识；由客户端回退至同机构标识或占位。；依据：https://seed.bytedance.com/en/。
- 家族 `seedance`：无已核实独立 Logo；按可用机构标志回退。Seedance 正式品牌，未核实可分发独立标识。；依据：https://seed.bytedance.com/en/。
- 家族 `seedance-flash`：无已核实独立 Logo；按可用机构标志回退。Seedance Flash 同系列。；依据：https://seed.bytedance.com/en/。
- 家族 `seedance-mini`：无已核实独立 Logo；按可用机构标志回退。Seedance Mini 同系列。；依据：https://seed.bytedance.com/en/。
- 家族 `seedance-pro`：无已核实独立 Logo；按可用机构标志回退。Seedance Pro 同系列。；依据：https://seed.bytedance.com/en/。
- 家族 `seedream`：无已核实独立 Logo；按可用机构标志回退。Seedream 模型系列未核实可分发独立标识。；依据：https://seed.bytedance.com/en/。
- 家族 `seedream-flash`：无已核实独立 Logo；按可用机构标志回退。Seedream Flash 同系列。；依据：https://seed.bytedance.com/en/。
- 家族 `seedream-lite`：无已核实独立 Logo；按可用机构标志回退。Seedream Lite 同系列。；依据：https://seed.bytedance.com/en/。
- 家族 `seedream-pro`：无已核实独立 Logo；按可用机构标志回退。Seedream Pro 同系列。；依据：https://seed.bytedance.com/en/。
- 家族 `stable-diffusion`：无已核实独立 Logo；按可用机构标志回退。目录所属机构为 ByteDance Seed，不将 Stability AI 品牌按系列文本自动套入。；依据：https://seed.bytedance.com/en/。

<a id="audit-canopylabs"></a>

## `canopylabs` (3 个版本)
- 2026-12-26 补充核验：机构 `canopylabs` → [canopylabs](https://canopylabs.ai/logo.svg)。以下保留早期核查记录。
- 官网：https://canopylabs.ai/；身份依据：https://github.com/canopyai/Orpheus-TTS。
- 机构 Logo：缺失。Canopy Labs 官网 logo.svg 及 Orpheus 项目均核查；网站条款要求每次使用商标获书面许可，未找到特例。https://tos.canopylabs.ai/
- 家族 `orpheus`：无已核实独立 Logo；按可用机构标志回退。在该系列的官方发布页/模型卡未确认具有可再分发的独立图形标识；由客户端回退至同机构标识或占位。；依据：https://github.com/canopyai/Orpheus-TTS。

<a id="audit-cartesia"></a>

## `cartesia` (1 个版本)
- 2026-12-26 补充核验：机构 `cartesia` → [cartesia](https://cartesia.ai/favicon.svg)。以下保留早期核查记录。
- 官网：https://www.cartesia.ai/；身份依据：https://www.cartesia.ai/sonic。
- 机构 Logo：缺失。Cartesia favicon.svg、Sonic 品牌已核查；官网条款 §4.2 明确未获书面授权不得复制 logo。https://www.cartesia.ai/legal/terms
- 家族 `sonic`：无已核实独立 Logo；按可用机构标志回退。在该系列的官方发布页/模型卡未确认具有可再分发的独立图形标识；由客户端回退至同机构标识或占位。；依据：https://www.cartesia.ai/sonic。

<a id="audit-cloudflare"></a>

## `cloudflare` (3 个版本)
- 2026-12-26 补充核验：机构 `cloudflare` → [cloudflare](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/cloudflare-color.svg)。以下保留早期核查记录。
- 官网：https://www.cloudflare.com/；身份依据：https://developers.cloudflare.com/ai/models/%40cf/cloudflare/clef-flash/。
- 机构 Logo：缺失。授权待确认：官方商标指南明确要求书面许可才能使用 Logo（非网站保护徽章）；未用 Lobe 替代规避。https://www.cloudflare.com/trademark/
- 家族 `clef`, `clef-flash`：无已核实独立 Logo；按可用机构标志回退。Clef 是 Cloudflare 自研决策模型；官方模型页、发布公告未见可单独授权再分发的 Clef 标志。；依据：https://blog.cloudflare.com/clef-decision-models/。

<a id="audit-cognitivecomputations"></a>

## `cognitivecomputations` (1 个版本)
- 官网：https://huggingface.co/cognitivecomputations；身份依据：https://huggingface.co/dphn/Dolphin-Mistral-24B-Venice-Edition。
- 机构 Logo：缺失。未找到独立 Cognitive Computations 的可再分发机构标志；Dolphin 是其合作开发模型品牌，按家族引用，不当作机构标志。
- 家族 `dolphin`：`dolphin`。已收集 Dolphin 模型品牌；官方卡确认 dphn/Cognitive Computations 联合发布。；依据：https://huggingface.co/dphn/Dolphin-Mistral-24B-Venice-Edition。

<a id="audit-cohere"></a>

## `cohere` (38 个版本)
- 2026-12-26 补充核验：机构 `cohere` → [cohere](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/cohere-color.svg)。以下保留早期核查记录。
- 官网：https://cohere.com/；身份依据：https://cohere.com/blog/reimagined-brand。
- 机构 Logo：缺失。授权待确认：官方 terms-of-use 第9节要求书面同意使用其 Solution 中 Logo；新闻中心提供媒体包，但未证明资源库再分发许可，保留待审。https://cohere.com/terms-of-use ; https://cohere.com/newsroom
- 家族 `aya`, `aya-tiny`, `aya-vision`：`aya`。Aya 开放科学社区的原版蓝白两种透明图形已核实，Apache-2.0 项目：https://github.com/Cohere-Labs-Community/aya-annotations-ui/tree/d2c0416f28227a593592b67e180dfa9347741ef5/frontend/public；Cohere Labs 官网确认三者均属 Aya 系列。仅用于模型来源识别，不替代 Cohere 机构标记。
- 家族 `cohere-embed`, `cohere-embed-fast`, `cohere-embed-light`, `cohere-embed-pro`：无已核实独立 Logo；按可用机构标志回退。Embed 模型系列，未找到独立可再分发品牌标志。；依据：https://cohere.com/embed。
- 家族 `cohere-rerank`, `cohere-rerank-fast`, `cohere-rerank-pro`：无已核实独立 Logo；按可用机构标志回退。Rerank 模型系列，未找到独立可再分发品牌标志。；依据：https://cohere.com/rerank。
- 家族 `cohere-transcribe`, `cohere-transcribe-nano`：无已核实独立 Logo；按可用机构标志回退。Transcribe 模型系列，未找到独立可再分发品牌标志。；依据：https://cohere.com/transcribe。
- 家族 `command-a`, `command-a-plus`, `command-r`, `command-r-plus`：无已核实独立 Logo；按可用机构标志回退。Command A 有视觉标志；不能将 A 的标识泛化给 R，也未确认品牌标志再分发许可。；依据：https://cohere.com/command。
- 家族 `north-mini`, `north-small`：无已核实独立 Logo；按可用机构标志回退。North 是平台品牌；未把 North 产品图标强行用于 North Mini Code / Small Translate，许可待核实。；依据：https://cohere.com/newsroom。

<a id="audit-deepgram"></a>

## `deepgram` (7 个版本)
- 官网：https://deepgram.com/；身份依据：https://deepgram.com/company/newsroom。
- 机构 Logo：`deepgram`。已收集官方当前 favicon；品牌文档核对。https://design.dx.deepgram.com/brand/foundations/logos
- 家族 `aura`：无已核实独立 Logo；按可用机构标志回退。Aura TTS，无独立可用标志；回退机构。；依据：https://deepgram.com/product/text-to-speech。
- 家族 `deepgram-flux`, `deepgram-flux-transcribe`：无已核实独立 Logo；按可用机构标志回退。Flux TTS/STT 为 Deepgram 模型名称，无独立可用标志；回退机构。；依据：https://deepgram.com/。
- 家族 `deepgram-nova`：无已核实独立 Logo；按可用机构标志回退。Nova ASR，无独立可用标志；回退机构。；依据：https://deepgram.com/product/speech-to-text。

<a id="audit-deepreinforce"></a>

## `deepreinforce` (6 个版本)
- 2026-12-26 复核已收录 机构 deepreinforce。具体原图与权利状态见 logos/logos.toml，以下保留旧核查记录。
- 官网：https://deep-reinforce.com/；身份依据：https://github.com/ornith-ai/Ornith-1。
- 机构 Logo：缺失。机构官网重定向至 Ornith AI；未确认区别于模型品牌的现行机构图标；不将模型品牌冒作机构标识。
- 家族 `ornith`：`ornith`。已收集官方 Ornith 品牌标志；全部 Ornith 版本共用官方源码仓库素材。；依据：https://github.com/ornith-ai/Ornith-1。

<a id="audit-deepseek"></a>

## `deepseek` (26 个版本)
- 2026-12-26 补充核验：机构 `deepseek` → [deepseek](https://raw.githubusercontent.com/deepseek-ai/awesome-deepseek-integration/main/docs/_logo%20svg/ICON.svg)。以下保留早期核查记录。
- 官网：https://www.deepseek.com/；身份依据：https://github.com/deepseek-ai/awesome-deepseek-integration/blob/main/docs/_logo%20svg/guidelines.md。
- 机构 Logo：缺失。授权待确认：官方品牌指引仅允许实际接入 DeepSeek 模型/API 或采用未改动前端时合理指示性使用，非著作权授权。当前数据与 Benchmark 资源库未确认符合前提。
- 家族 `deepseek`, `deepseek-flash`, `deepseek-ocr`, `deepseek-pro`, `deepseek-r`：无已核实独立 Logo；按可用机构标志回退。DeepSeek Flash、Pro、R、OCR 为产品版本，未见独立可再分发图标；机构指引前提未满足。；依据：https://huggingface.co/deepseek-ai。

<a id="audit-elevenlabs"></a>

## `elevenlabs` (12 个版本)
- 官网：https://elevenlabs.io/；身份依据：https://elevenlabs.io/brand。
- 机构 Logo：`elevenlabs`。已收集第三方品牌材料许可的官方 11 图形。
- 家族 `elevenlabs`, `elevenlabs-flash`, `elevenlabs-multilingual`, `elevenlabs-turbo`：无已核实独立 Logo；按可用机构标志回退。TTS 模型系列使用 ElevenLabs 机构 11 logo；不混用 ElevenAgents/Creative/API 平台视觉。；依据：https://elevenlabs.io/brand。
- 家族 `scribe`：无已核实独立 Logo；按可用机构标志回退。Scribe STT 产品名称；未发现独立可用品牌 Logo。；依据：https://elevenlabs.io/。

<a id="audit-elorian-labs"></a>

## `elorian-labs` (1 个版本)
- 2026-12-26 补充核验：机构 `elorian-labs` → [elorian-labs](https://elorian.ai/assets/favicon.svg)。以下保留早期核查记录。
- 官网：https://elorian.ai/；身份依据：https://elorian.ai/blog/introducing-glimpse。
- 机构 Logo：缺失。授权待确认：官网和 Glimpse 公告存在视觉素材，但服务条款限制再分发及公开展示 Service materials；未找到适用的独立授权标志。https://platform.elorian.ai/terms
- 家族 `glimpse`：无已核实独立 Logo；按可用机构标志回退。Glimpse 是 Elorian 首个视觉推理模型，未找到获准独立品牌 Logo。；依据：https://elorian.ai/models。

<a id="audit-essentialai"></a>

## `essentialai` (1 个版本)
- 官网：https://www.essential.ai/；身份依据：https://github.com/Essential-AI/rnj-1-assets。
- 机构 Logo：`essentialai`。已收集与官方标识一致、MIT 来源的 SVG。
- 家族 `rnj`：无已核实独立 Logo；按可用机构标志回退。Rnj 模型资料使用 Essential AI 机构标志；未见独立模型品牌图标。；依据：https://huggingface.co/EssentialAI/rnj-1-instruct。

<a id="audit-fastino"></a>

## `fastino` (1 个版本)
- 官网：https://fastino.ai/；身份依据：https://github.com/fastino-ai/GLiNER2。
- 机构 Logo：`fastino`。官方身份及原始素材已核验；授权未明确，按 2026-12-25 新规则收录。
- 旧核查记录（保留历史）：缺失。已确认 Fastino Labs 与 GLiNER2 PII 归属；官网 favicon 有，但未找到明确允许再分发的独立素材；官方 Apache-2.0 代码仓库只有产品宣传 banner，不用其裁切或充当 Logo。
- 未声明 family 的模型（仅使用经核实的明确覆盖或机构回退）：`fastino/gliner2-pii`。

- 新规则复核：`fastino`（https://framerusercontent.com/images/BU0La3IUiZGo2xQijEN5Sc5do.png）。具体许可状态与原图处理见 logos/logos.toml。历史家族条目的“暂缺”如已被明确映射或机构回退替代，以当前精确索引为准。

<a id="audit-fireworks"></a>

## `fireworks` (1 个版本)
- 2026-12-26 补充核验：机构 `fireworks` → [fireworks](https://fireworks.ai/icon.svg?26fd47f5c5eddcac)。以下保留早期核查记录。
- 官网：https://fireworks.ai/；身份依据：https://fireworks.ai/models/fireworks/ember-1。
- 机构 Logo：缺失。授权待确认：官方当前 favicon 为深酒红色（https://fireworks.ai/icon.svg?26fd47f5c5eddcac），Lobe 紫色和 Models.dev 单色旧资产不足以核实当前彩色品牌授权；网站条款限制复制其知识产权，未确认适用再分发许可。https://fireworks.ai/terms-of-service
- 家族 `ember`：无已核实独立 Logo；按可用机构标志回退。Fireworks 自研 Ember-1 模型页未有独立品牌标志。；依据：https://fireworks.ai/models/fireworks/ember-1。

<a id="audit-fish-audio"></a>

## `fish-audio` (8 个版本)
- 官网：https://fish.audio/；身份依据：https://docs.fish.audio/developer-guide/resources/brand。
- 机构 Logo：`fish-audio`。已收集官方明确允许再分发的品牌资源，含深色变体。
- 家族 `fish-drama`：无已核实独立 Logo；按可用机构标志回退。Drama 语音模型，未找到独立可用品牌图标；回退机构。；依据：https://fish.audio/。
- 家族 `fish-s`, `fish-s-pro`：无已核实独立 Logo；按可用机构标志回退。Fish Speech/S2 系列未找到区别于 Fish Audio 的独立授权 logo。；依据：https://huggingface.co/fishaudio/s2-pro。
- 家族 `fish-transcribe`, `fish-transcribe-pro`：无已核实独立 Logo；按可用机构标志回退。Transcribe 语音识别系列未找到独立可用标志。；依据：https://fish.audio/。

<a id="audit-gnani"></a>

## `gnani` (1 个版本)
- 官网：https://www.gnani.ai/；身份依据：https://www.gnani.ai/about-us。
- 机构 Logo：`gnani`。已核验官方 favicon 与 MIT Models.dev 提供的同一机构标识。
- 家族 `evon`：无已核实独立 Logo；按可用机构标志回退。Evon TTS 归 Gnani，未找到独立可用模型标志。；依据：https://www.gnani.ai/。

<a id="audit-google"></a>

## `google` (97 个版本)
- 2026-12-26 补充核验：机构 `google` → [google](https://www.gstatic.com/images/branding/productlogos/googleg/v6/24px.svg)、家族 `google/gemini` → [gemini](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/gemini-color.svg)、家族 `google/gemini-computer-use` → [gemini](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/gemini-color.svg)、家族 `google/gemini-decision` → [gemini](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/gemini-color.svg)、家族 `google/gemini-deep-research` → [gemini](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/gemini-color.svg)、家族 `google/gemini-deep-research-max` → [gemini](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/gemini-color.svg)、家族 `google/gemini-embedding` → [gemini](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/gemini-color.svg)、家族 `google/gemini-flash` → [gemini](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/gemini-color.svg)、家族 `google/gemini-flash-lite` → [gemini](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/gemini-color.svg)、家族 `google/gemini-live` → [gemini](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/gemini-color.svg)、家族 `google/gemini-live-duplex` → [gemini](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/gemini-color.svg)、家族 `google/gemini-live-translate` → [gemini](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/gemini-color.svg)、家族 `google/gemini-omni-flash` → [gemini](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/gemini-color.svg)、家族 `google/gemini-pro` → [gemini](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/gemini-color.svg)、家族 `google/gemini-robotics-er` → [gemini](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/gemini-color.svg)、家族 `google/gemini-robotics-er-live` → [gemini](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/gemini-color.svg)、家族 `google/gemini-transcribe` → [gemini](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/gemini-color.svg)、家族 `google/gemini-tts-flash` → [gemini](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/gemini-color.svg)、家族 `google/gemini-tts-flash-lite` → [gemini](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/gemini-color.svg)、家族 `google/gemini-tts-pro` → [gemini](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/gemini-color.svg)。以下保留早期核查记录。
- 官网：https://www.google.com/；身份依据：https://about.google/brand-resource-center/guidance/。
- 机构 Logo：缺失。Google 总体品牌规则要求 Logo/产品图标申请权限；一般资料引用限纯文字，站点未获批准，Gemma 专项指南为例外。https://partnermarketinghub.withgoogle.com/brands/google/branding-guidelines/how-to-show-googles-brand/
- 家族 `chirp`：无已核实独立 Logo；按可用机构标志回退。Google Chirp ASR 系列未确认独立可再分发标识。；依据：https://cloud.google.com/speech-to-text/docs/models/chirp-3。
- 家族 `gemini`, `gemini-computer-use`, `gemini-decision`, `gemini-deep-research`, `gemini-deep-research-max`, `gemini-embedding`, `gemini-flash`, `gemini-flash-lite`, `gemini-live`, `gemini-live-duplex`, `gemini-live-translate`, `gemini-omni-flash`, `gemini-pro`, `gemini-robotics-er`, `gemini-robotics-er-live`, `gemini-transcribe`, `gemini-tts-flash`, `gemini-tts-flash-lite`, `gemini-tts-pro`：无已核实独立 Logo；按可用机构标志回退。Gemini 有独立标识；Google 产品图标需要批准，未获许可，不使用 Lobe 图标绕过。；依据：https://gemini.google.com/。
- 家族 `gemma`, `gemma-diffusion`, `gemma-embedding`：`gemma`。Gemma 系列官方品牌适用于各经核实的 Gemma 架构具体版本；按专项指引准确引用官方分发并附署名。；依据：https://gemma.ai/。
- 家族 `genie`：无已核实独立 Logo；按可用机构标志回退。Genie 世界模型未确认独立可再分发标识。；依据：https://deepmind.google/models/genie/。
- 家族 `google-text-embedding`：无已核实独立 Logo；按可用机构标志回退。Google Text Embedding 未确认独立品牌图标，机构 Logo 授权待确认。；依据：https://cloud.google.com/vertex-ai/generative-ai/docs/embeddings/get-text-embeddings。
- 家族 `lyria`, `lyria-clip`, `lyria-pro`, `lyria-realtime`：无已核实独立 Logo；按可用机构标志回退。Lyria 音乐系列未确认独立可再分发标识。；依据：https://deepmind.google/models/lyria/。
- 家族 `nano-banana`, `nano-banana-lite`, `nano-banana-pro`：无已核实独立 Logo；按可用机构标志回退。Nano Banana 有推广图形，但未确认独立品牌 Logo 再分发许可；不能直接改用 Gemini 或水果插图。；依据：https://deepmind.google/models/gemini-image/。
- 家族 `veo`, `veo-lite`：无已核实独立 Logo；按可用机构标志回退。Veo 视频系列未确认独立可再分发标识。；依据：https://deepmind.google/models/veo/。

<a id="audit-gryphe"></a>

## `gryphe` (1 个版本)
- 官网：https://huggingface.co/Gryphe；身份依据：https://huggingface.co/Gryphe/MythoMax-L2-13b。
- 机构 Logo：缺失。个人社区发布者；未找到正式公开品牌/许可标识，不能将个人头像或基础模型机构 Logo 作为 Gryphe。
- 家族 `mythomax`：无已核实独立 Logo；按可用机构标志回退。MythoMax 是 Gryphe 合并模型；官方模型卡未有独立许可 Logo。；依据：https://huggingface.co/Gryphe/MythoMax-L2-13b。

<a id="audit-hexgrad"></a>

## `hexgrad` (1 个版本)
- 官网：https://github.com/hexgrad；身份依据：https://github.com/hexgrad/kokoro。
- 机构 Logo：缺失。个人/项目发布者；官方 Kokoro Apache-2.0 仓库只有演示 UI wave 和 Hugging Face logo 等，并无可信独立 hexgrad mark；不使用个人头像。
- 家族 `kokoro`：无已核实独立 Logo；按可用机构标志回退。Kokoro 模型卡未有明确可再分发的独立品牌图标；不使用示例波形或第三方应用 Logo。；依据：https://huggingface.co/hexgrad/Kokoro-82M。

<a id="audit-heygen"></a>

## `heygen` (4 个版本)
- 官网：https://www.heygen.com/；身份依据：https://www.heygen.com/brand-kit。
- 机构 Logo：`heygen`。已收集官方品牌指南提供的高清原始 PNG（官方 SVG 是内嵌位图），深浅变体。
- 家族 `heygen-avatar`, `heygen-video`, `heygen-voice`, `heygen-voice-turbo`：无已核实独立 Logo；按可用机构标志回退。HeyGen Avatar、Video、Voice/Turbo 在官方 Models 列表以系列名称出现；未发现独立标志。；依据：https://www.heygen.com/brand-kit。

<a id="audit-huawei"></a>

## `huawei` (2 个版本)
- 2026-12-26 补充核验：机构 `huawei` → [huawei](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/huawei-color.svg)。以下保留早期核查记录。
- 官网：https://www.huawei.com/；身份依据：https://huggingface.co/openpangu/openPangu-2.0-Flash。
- 机构 Logo：缺失。授权待确认：Huawei 官方 Terms of Use 明确禁止未经书面许可使用商标/Logo，openPangu 模型许可亦不授予商标许可。https://www.huawei.com/en/legal
- 家族 `pangu-flash`, `pangu-pro`：无已核实独立 Logo；按可用机构标志回退。openPangu Flash、Pro 模型不等同于 Ascend/Huawei Cloud；未核实独立品牌许可；模型协议不授予商标 Logo。；依据：https://huggingface.co/openpangu。

<a id="audit-ibm"></a>

## `ibm` (4 个版本)
- 2026-12-26 补充核验：机构 `ibm` → [ibm](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/ibm.svg)。以下保留早期核查记录。
- 官网：https://www.ibm.com/；身份依据：https://www.ibm.com/granite。
- 机构 Logo：缺失。授权待确认：IBM 明确公平使用只限文本引用，使用任何 IBM Logo 需申请许可。https://www.ibm.com/legal/copyright-trademark
- 家族 `granite`, `granite-embedding`, `granite-micro`, `granite-small`：无已核实独立 Logo；按可用机构标志回退。Granite 官网存在渐变立方图案，但未确认独立商标/品牌资产再分发许可；模型 Apache-2.0 不自动授予商标权。；依据：https://www.ibm.com/granite。

<a id="audit-inception"></a>

## `inception` (5 个版本)
- 官网：https://www.inceptionlabs.ai/；身份依据：https://www.inceptionlabs.ai/。
- 机构 Logo：`inception`。已收集核实的当前 MIT Models.dev 来源标识。
- 家族 `mercury`, `mercury-decide`, `mercury-edit`：无已核实独立 Logo；按可用机构标志回退。Mercury、Mercury Decide、Mercury Edit 为模型系列，官网未找到独立可用 Logo，不采用 Mercury 金融公司图标。；依据：https://www.inceptionlabs.ai/。

<a id="audit-inclusionai"></a>

## `inclusionai` (14 个版本)
- 官网：https://www.inclusion-ai.org/；身份依据：https://github.com/inclusionAI。
- 机构 Logo：`inclusionai`。收集了当前官方站点源码的机构图标；与独立 Ling/Ring 百灵标志严格区分。
- 家族 `ling-air`, `ling-flash`, `ling-tiny`：`ling`。Ling 官方 repo Logo；该系列不同规模共享。；依据：https://github.com/inclusionAI/Ling。
- 家族 `lingsante`：无已核实独立 Logo；按可用机构标志回退。LingSante 医疗模型名称与 Ling 系列有关，但未核实当前可用的同一视觉品牌/独立 Logo。；依据：https://huggingface.co/inclusionAI/LingSante-3.1-air-VL。
- 家族 `ming-image`：无已核实独立 Logo；按可用机构标志回退。Ming Image 有独立官方仓库；未发现可信品牌图标，Ming 其他模型架构图不能用于 Ming Image。；依据：https://github.com/inclusionAI/Ming-Image。
- 家族 `ring`：`ling`。Ring 官方 repo 使用与 Ling 字节相同百灵标志，且官方说明源自 Ling；只存一份。；依据：https://github.com/inclusionAI/Ring。

<a id="audit-inference-net"></a>

## `inference-net` (2 个版本)
- 官网：https://inference.net/；身份依据：https://inference.net/models/schematron-8b/。
- 机构 Logo：`inference-net`。已收集官方品牌页公开下载的彩色 mark 及暗色变体。
- 家族 `schematron-small`, `schematron-turbo`：无已核实独立 Logo；按可用机构标志回退。Schematron V2 Small/Turbo 属同一模型族；官方模型/发布页未有独立 Logo。；依据：https://fast.inference.net/blog/schematron/。

<a id="audit-intfloat"></a>

## `intfloat` (4 个版本)
- 官网：https://huggingface.co/intfloat；身份依据：https://huggingface.co/intfloat/e5-base-v2。
- 机构 Logo：缺失。个人研究者发布账号；未找到独立机构品牌，不使用 Hugging Face 头像或 Microsoft Logo 混淆。
- 家族 `e5-base`, `e5-large`, `e5-multilingual`：无已核实独立 Logo；按可用机构标志回退。E5 / multilingual-e5 模型卡与研究资料未提供授权独立图形标志。；依据：https://huggingface.co/intfloat/multilingual-e5-large。

<a id="audit-inworld"></a>

## `inworld` (5 个版本)
- 2026-12-26 补充核验：机构 `inworld` → [inworld](https://inworld.ai/media/brand/kit/inworld-icon-black.svg)。以下保留早期核查记录。
- 官网：https://inworld.ai/；身份依据：https://inworld.ai/brand。
- 机构 Logo：缺失。授权待确认：官网当前新版品牌包限定 press、partners、event organizers 引用，其他用途先询问；公开可再分发资源库未确认适用，未采用旧版图标。
- 家族 `inworld-stt`, `inworld-tts`, `inworld-tts-flash`, `inworld-tts-max`, `inworld-tts-mini`：无已核实独立 Logo；按可用机构标志回退。Realtime TTS/STT 产品只有分类色彩区分，未见独立模型 logo；官方机构品牌授权范围待确认。；依据：https://inworld.ai/brand。

<a id="audit-jaredpalmer"></a>

## `jaredpalmer` (1 个版本)
- 官网：https://jaredpalmer.com/；身份依据：https://github.com/jaredpalmer/kev。
- 机构 Logo：缺失。个人发布者；没有可靠机构品牌图形，禁止个人照片、GitHub/HF 普通头像或 Cognition Logo 代替。
- 家族 `kev`：无已核实独立 Logo；按可用机构标志回退。Kev 官方 GitHub 与模型卡无独立品牌素材，名称/emoji 不是可验证标志。；依据：https://github.com/jaredpalmer/kev。

<a id="audit-k2-fsa"></a>

## `k2-fsa` (1 个版本)
- 2026-12-26 复核已收录 机构 k2-fsa。具体原图与权利状态见 logos/logos.toml，以下保留旧核查记录。
- 官网：https://github.com/k2-fsa；身份依据：https://github.com/k2-fsa/OmniVoice。
- 机构 Logo：缺失。未找到可再分发的独立组织图形标识；官方项目许可不自动包含品牌授权。
- 家族 `omnivoice`：无已核实独立 Logo；按可用机构标志回退。未核实该型号系列独立图形标识；不依据型号名称推导。；依据：https://huggingface.co/k2-fsa/OmniVoice。

<a id="audit-krea"></a>

## `krea` (4 个版本)
- 官网：https://www.krea.ai/；身份依据：https://www.krea.ai/press。
- 机构 Logo：`krea`。对照官方 press kit 标识后选择同形状的 Lobe 独立 MIT 矢量；官方 press 专用原文件未纳入通用资源库。
- 家族 `krea`：无已核实独立 Logo；按可用机构标志回退。Krea 3 有独立官方字标，官网原 PNG 为 1330×613；官方仅许可编辑性报道与合作公告，通用库转分发未确认。同形状独立 MIT Krea 机构标识可回退。；依据：https://www.krea.ai/press。
- 家族 `krea-large`, `krea-medium`, `krea-medium-turbo`：无已核实独立 Logo；按可用机构标志回退。未核实该型号系列独立图形标识；不依据型号名称推导。；依据：https://www.krea.ai/krea-2。

<a id="audit-kuaishou"></a>

## `kuaishou` (15 个版本)
- 2026-12-26 补充核验：家族 `kuaishou/kling` → [klingai](https://github.com/anomalyco/models.dev/blob/e6f49335744537cf5a8025098676ee4f1713c825/providers/klingai/logo.svg)、家族 `kuaishou/kling-flash` → [klingai](https://github.com/anomalyco/models.dev/blob/e6f49335744537cf5a8025098676ee4f1713c825/providers/klingai/logo.svg)、家族 `kuaishou/kling-image` → [klingai](https://github.com/anomalyco/models.dev/blob/e6f49335744537cf5a8025098676ee4f1713c825/providers/klingai/logo.svg)、家族 `kuaishou/kling-image-omni` → [klingai](https://github.com/anomalyco/models.dev/blob/e6f49335744537cf5a8025098676ee4f1713c825/providers/klingai/logo.svg)、家族 `kuaishou/kling-omni` → [klingai](https://github.com/anomalyco/models.dev/blob/e6f49335744537cf5a8025098676ee4f1713c825/providers/klingai/logo.svg)、家族 `kuaishou/kling-turbo` → [klingai](https://github.com/anomalyco/models.dev/blob/e6f49335744537cf5a8025098676ee4f1713c825/providers/klingai/logo.svg)。以下保留早期核查记录。
- 官网：https://www.kuaishou.com/；身份依据：https://ir.kuaishou.com/node/9911/pdf。
- 机构 Logo：`kuaishou`。官方投资料核实快手机构标识；Commons PD-textlogo 原比例高清 PNG 为可用替代。现有横向字标在 24px 较小，建议宽容器，不裁切。Kling 图形授权单独核验。
- 家族 `kling`, `kling-flash`, `kling-image`, `kling-image-omni`, `kling-omni`, `kling-turbo`：无已核实独立 Logo；按可用机构标志回退。存在独立 Kling 品牌图形；官方服务条款 4.10 禁止未经同意公开转载自有内容；需核实可再分发授权，不使用第三方图标规避。；依据：https://kling.ai/docs/user-policy。

<a id="audit-kwaipilot"></a>

## `kwaipilot` (1 个版本)
- 官网：https://kwaipilot.ai/；身份依据：https://huggingface.co/Kwaipilot。
- 机构 Logo：`kwaipilot`。Kwaipilot 独立研发组织品牌；Lobe 图标标识官网身份。
- 模型 `kwaipilot/kat-coder-v2.5-dev`：kat-coder。该模型源文件无 family，用精确稳定 ID 指向官方模型卡标识。；依据：https://huggingface.co/Kwaipilot/KAT-Coder-V2.5-Dev/blob/7be56fe773e72b6f5ca93c1ae45d828ddb893922/README.md?code=true。
- 未声明 family 的模型（仅使用经核实的明确覆盖或机构回退）：`kwaipilot/kat-coder-v2.5-dev`。

<a id="audit-langchain"></a>

## `langchain` (1 个版本)
- 官网：https://www.langchain.com/；身份依据：https://www.langchain.com/brand-assets。
- 机构 Logo：`langchain`。官网品牌资料与 Lobe 独立 MIT 矢量对照为同一新版浅蓝标识。保留原品牌色。官方媒体包原文件不作为通用可分发素材。
- 家族 `raven`：无已核实独立 Logo；按可用机构标志回退。未核实该型号系列独立图形标识；不依据型号名称推导。；依据：https://www.langchain.com/blog/raven-1-evaluating-agent-trajectories。

<a id="audit-leonardo"></a>

## `leonardo` (2 个版本)
- 2026-12-26 补充核验：机构 `leonardo` → [leonardo](https://docs.leonardo.ai/apple-touch-icon.png)。以下保留早期核查记录。
- 官网：https://leonardo.ai/；身份依据：https://leonardo.ai/models。
- 机构 Logo：缺失。官方模型目录明确 Phoenix/Lucid 为旗下模型；未查得具备再分发许可的品牌独立图形资源。
- 家族 `lucid`, `phoenix`：无已核实独立 Logo；按可用机构标志回退。未核实该型号系列独立图形标识；不依据型号名称推导。；依据：https://leonardo.ai/models。

<a id="audit-levanto"></a>

## `levanto` (2 个版本)
- 官网：https://levanto.ai/；身份依据：https://levanto.ai/model。
- 机构 Logo：`levanto`。复核 OpenClaw MIT 项目中真实 Levanto favicon 蓝色首字母图形（512px 原图），有官方标识出处记录；仅用于描述性识别。https://github.com/openclaw/openclaw/blob/b8a5b16f55ba91f0c5c1ba73315e400522031924/extensions/ACTIVITY_ICON_SOURCES.md
- 家族 `levanto-sage`：无已核实独立 Logo；按可用机构标志回退。未核实该型号系列独立图形标识；不依据型号名称推导。；依据：https://levanto.ai/model。

<a id="audit-lightonai"></a>

## `lightonai` (3 个版本)
- 2026-12-26 复核已收录 机构 lightonai。具体原图与权利状态见 logos/logos.toml，以下保留旧核查记录。
- 官网：https://www.lighton.ai/；身份依据：https://github.com/lightonai/LightOnOCR。
- 机构 Logo：缺失。实际检查官方 Apache-2.0 项目 https://github.com/lightonai/LightOnOCR/blob/36755d461be079737860a5f03ae0c803501269e9/README.md 。LightOnOCR-3 官方 logo.png 为 1540×1021 带背景的横向宣传图，24/32/48px 不可辨读；32×32 viewer favicon 非高清独立模型标志。机构标识仍未确认。从原官方项目 Apache-2.0 仓库复核 32px favicon 在 Web 20px 正常可辨，按原尺寸收录为 LightOnOCR 模型家族标识，不放大或裁切。
- 家族 `lightonocr`：`lightonocr`：使用官方项目原始 32px favicon；不可将其冒充 LightOn 机构 Logo。现有官方名为 logo 的图片是带背景及文字的宣传图（小尺寸实际不可辨读），不能裁切或冒充独立图形。；依据：https://github.com/lightonai/LightOnOCR/blob/36755d461be079737860a5f03ae0c803501269e9/docs/lightonocr3_logo.png。

<a id="audit-lightricks"></a>

## `lightricks` (1 个版本)
- 官网：https://www.lightricks.com/；身份依据：https://www.lightricks.com/about。
- 机构 Logo：`lightricks`。Lightricks 机构品牌由 Lobe Icons 提供对应独立图形；LTX 模型标识单独核查。
- 家族 `ltx`：无已核实独立 Logo；按可用机构标志回退。未核实该型号系列独立图形标识；不依据型号名称推导。；依据：https://github.com/Lightricks/LTX-Video。

<a id="audit-liquid"></a>

## `liquid` (5 个版本)
- 2026-12-26 补充核验：机构 `liquid` → [liquid](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/liquid.svg)。以下保留早期核查记录。
- 官网：https://www.liquid.ai/；身份依据：https://www.liquid.ai/。
- 机构 Logo：缺失。官网明确规定未经预先书面同意不得使用 Liquid AI logo；不以 MIT 图标许可替代品牌权利。https://www.liquid.ai/terms-conditions
- 家族 `lfm`, `lfm-embedding`, `liquid-decision`：无已核实独立 Logo；按可用机构标志回退。未核实该型号系列独立图形标识；不依据型号名称推导。；依据：https://www.liquid.ai/。

<a id="audit-literal-labs"></a>

## `literal-labs` (1 个版本)
- 2026-12-26 补充核验：机构 `literal-labs` → [literal-labs](https://www.literal-labs.ai/images/favicon/apple-touch-icon.png)。以下保留早期核查记录。
- 官网：https://www.literal-labs.ai/；身份依据：https://www.literal-labs.ai/about/brand-guide.html。
- 机构 Logo：缺失。官方品牌指南明确仅供其自身或媒体报道使用，非媒体/商业用途须明确同意；公共资源库转分发待确认。
- 家族 `whittle`：无已核实独立 Logo；按可用机构标志回退。未核实该型号系列独立图形标识；不依据型号名称推导。；依据：https://www.literal-labs.ai/docs/whittle/。

<a id="audit-luma"></a>

## `luma` (1 个版本)
- 官网：https://lumalabs.ai/；身份依据：https://lumalabs.ai/llm-info。
- 机构 Logo：`luma`。Luma AI 的 Ray2 已确认，Lobe 提供同品牌独立图形；非 Ray2 独立标志。
- 家族 `ray`：无已核实独立 Logo；按可用机构标志回退。未核实该型号系列独立图形标识；不依据型号名称推导。；依据：https://lumalabs.ai/llm-info。

<a id="audit-lykon"></a>

## `lykon` (1 个版本)
- 官网：https://huggingface.co/Lykon；身份依据：https://huggingface.co/Lykon/dreamshaper-8-lcm。
- 机构 Logo：缺失。Lykon 为独立模型发布者，DreamShaper 为模型系列；不当成机构，也不使用个人头像或生成示例图作 logo。
- 家族 `dreamshaper`：无已核实独立 Logo；按可用机构标志回退。未核实该型号系列独立图形标识；不依据型号名称推导。；依据：https://huggingface.co/Lykon/DreamShaper。

<a id="audit-magicpath"></a>

## `magicpath` (1 个版本)
- 2026-12-26 复核已收录 机构 magicpath。具体原图与权利状态见 logos/logos.toml，以下保留旧核查记录。
- 官网：https://www.magicpath.ai/；身份依据：https://github.com/MagicPathAI。
- 机构 Logo：缺失。官方品牌身份确认；未找到再分发许可的图形或 Juice 独立标识，不能使用营销截图。
- 家族 `juice`：无已核实独立 Logo；按可用机构标志回退。未核实该型号系列独立图形标识；不依据型号名称推导。；依据：https://www.magicpath.ai/。

<a id="audit-mancer"></a>

## `mancer` (1 个版本)
- 官网：https://mancer.tech/；身份依据：https://mancer.tech/。
- 机构 Logo：缺失。官网为 Mancer 推理服务；Weaver 研发/品牌身份缺少可验证第一方独立图形资料，不能以服务商图标替代。
- 家族 `weaver`：无已核实独立 Logo；按可用机构标志回退。未核实该型号系列独立图形标识；不依据型号名称推导。；依据：https://mancer.tech/。

<a id="audit-meituan"></a>

## `meituan` (4 个版本)
- 官网：https://www.meituan.com/；身份依据：https://www.meituan.com/。
- 机构 Logo：`meituan`。确认机构独立于 LongCat；Commons PD-textlogo 高清透明英文组合标记为可用素材，保持原比例不裁切，优先用 LongCat 模型图形。
- 家族 `longcat`, `longcat-flash`：`longcat`。LongCat 品牌覆盖系列；采用独立图形，不将其作为美团机构 logo。；依据：https://huggingface.co/meituan-longcat。

<a id="audit-meragpt"></a>

## `meragpt` (2 个版本)
- 官网：https://meragpt.com/；身份依据：https://meragpt.com/docs/models。
- 机构 Logo：`meragpt`。官网及条款确认 Okyasoft Pte Ltd 以 meraGPT 名义经营并发布 Decider 和 Restyler；Models.dev 同名提供商图形只在品牌相等时复用。
- 家族 `decider`, `restyler`：无已核实独立 Logo；按可用机构标志回退。未核实该型号系列独立图形标识；不依据型号名称推导。；依据：https://meragpt.com/docs。

<a id="audit-meta"></a>

## `meta` (31 个版本)
- 2026-12-26 补充核验：机构 `meta` → [meta](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/meta-color.svg)。以下保留早期核查记录。
- 官网：https://ai.meta.com/；身份依据：https://www.meta.com/brand/resources/meta/company-brand/。
- 机构 Logo：缺失。Meta 2026-06 官方品牌指南明确全部 Meta logo 使用须批准。Llama 开源许可不等于 logo 授权，保留缺失。
- 家族 `llama`, `llama-guard`, `llama-prompt-guard`：无已核实独立 Logo；按可用机构标志回退。Meta 官方资料使用 Meta 标识与 Llama 文字；未找到独立可再分发图形标志。；依据：https://ai.meta.com/static-resource/responsible-use-guide/。
- 家族 `muse-ember`, `muse-glimmer`, `muse-image`, `muse-realtime`, `muse-spark`, `muse-transcribe`, `muse-video`, `muse-wonder`：无已核实独立 Logo；按可用机构标志回退。已核实 Muse 独立产品视觉与模型家族关系；Meta 官方品牌要求审批，Muse 产品标志再分发条件未确认；不使用相似图形。；依据：https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/。

<a id="audit-microsoft"></a>

## `microsoft` (27 个版本)
- 2026-12-26 补充核验：机构 `microsoft` → [microsoft](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/microsoft-color.svg)。以下保留早期核查记录。
- 官网：https://www.microsoft.com/；身份依据：https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks。
- 机构 Logo：缺失。Microsoft 图形商标需单独许可；官方允许特定场景文字引用不等于图形可再分发。
- 家族 `harrier-oss`, `mai-code`, `mai-code-flash`, `mai-image`, `mai-image-flash`, `mai-image-pro`, `mai-thinking`, `mai-transcribe`, `mai-voice`, `mai-voice-flash`, `microsoft-decision`, `phi`, `phi-mini`, `wizardlm`：无已核实独立 Logo；按可用机构标志回退。已核实 Microsoft 研发家族归属；未找到独立正式图形授权，不以 Copilot、Azure 或其他产品图标替换。；依据：https://huggingface.co/microsoft。

<a id="audit-mindlab"></a>

## `mindlab` (3 个版本)
- 官网：https://macaron.im/mindlab/research/macaron-v1-preview；身份依据：https://github.com/MindLab-Research/Macaron-V1。
- 机构 Logo：`mindlab`。官方身份及原始素材已核验；授权未明确，按 2026-12-25 新规则收录。
- 旧核查记录（保留历史）：缺失。官方机构为 Macaron 的 Mind Lab，不是 mindlab.ai 同名公司；暂无可再分发的独立图形。
- 家族 `macaron-tall`, `macaron-venti`：无已核实独立 Logo；按可用机构标志回退。未核实该型号系列独立图形标识；不依据型号名称推导。；依据：https://github.com/MindLab-Research/Macaron-V1。

- 新规则复核：`mindlab`（https://mindlab-web.oss-accelerate.aliyuncs.com/mindlab-favicon.10f1912ad725.png）。具体许可状态与原图处理见 logos/logos.toml。历史家族条目的“暂缺”如已被明确映射或机构回退替代，以当前精确索引为准。

<a id="audit-minimax"></a>

## `minimax` (33 个版本)
- 2026-12-26 补充核验：机构 `minimax` → [minimax](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/minimax-color.svg)、家族 `minimax/hailuo` → [hailuo](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/hailuo-color.svg)。以下保留早期核查记录。
- 官网：https://www.minimax.io/；身份依据：https://minimax.cn/brand-vi。
- 机构 Logo：缺失。2026 官方 MiniMax 品牌书要求许可不可转让、未经覆盖的场景须批准；共享资源库转分发未获批准，暂保留缺失。
- 家族 `hailuo`, `minimax-h`, `minimax-h-image`, `minimax-h-lite`, `minimax-h-max`：无已核实独立 Logo；按可用机构标志回退。Hailuo 为独立产品品牌，官方条款要求图形商标事先书面同意；新 H 系列不自动推定等同于 Hailuo 标识。；依据：https://hailuoai.video/doc/terms-of-service.html。
- 家族 `minimax`, `minimax-asr`, `minimax-image`, `minimax-m`, `minimax-m-flash`, `minimax-speech`：无已核实独立 Logo；按可用机构标志回退。未核实该型号系列独立图形标识；不依据型号名称推导。；依据：https://minimax.cn/brand-vi。

<a id="audit-mistral"></a>

## `mistral` (70 个版本)
- 官网：https://mistral.ai/；身份依据：https://mistral.ai/brand/。
- 机构 Logo：`mistral`。官方身份及原始素材已核验；授权未明确，按 2026-12-25 新规则收录。
- 旧核查记录（保留历史）：缺失。品牌官网已公开新版独立 logo 和模型像素图并禁止旧/非官方版。下载 PNG/ZIP 403；另从官方页面实际取回 17 个展示 SVG。指南仅明确伙伴/协作者使用，通用库独立再分发许可未明确；不发布、不采用旧 Lobe M。
- 家族 `codestral`：`codestral`。官方品牌映射，授权未明确；来源：https://mistral.ai/cms-media/api/media/file/Icon-Model-Codestral.svg。
- 家族 `codestral-embed`：`codestral-embed`。官方品牌映射，授权未明确；来源：https://mistral.ai/cms-media/api/media/file/Icon-Model-Codestral%20Embed.svg。
- 家族 `devstral`, `devstral-medium`, `devstral-small`：无已核实独立 Logo；按可用机构标志回退。官网存在特定模型（不自动涵盖全部系列版本）图形，已实际下载确认 SVG 文件；https://mistral.ai/brand/ 对通用公共库再分发无明确授权，保留未覆盖。；依据：https://mistral.ai/cms-media/api/media/file/icon-m-code-window.svg。
- 家族 `magistral-medium`, `magistral-small`：无已核实独立 Logo；按可用机构标志回退。官网存在特定模型（不自动涵盖全部系列版本）图形，已实际下载确认 SVG 文件；https://mistral.ai/brand/ 对通用公共库再分发无明确授权，保留未覆盖。；依据：https://mistral.ai/cms-media/api/media/file/Icon-Model-Magistral.svg。
- 家族 `ministral`：无已核实独立 Logo；按可用机构标志回退。官网存在特定模型（不自动涵盖全部系列版本）图形，已实际下载确认 SVG 文件；https://mistral.ai/brand/ 对通用公共库再分发无明确授权，保留未覆盖。；依据：https://mistral.ai/cms-media/api/media/file/Icon-Model-Ministraux.svg。
- 家族 `mistral`：无已核实独立 Logo；按可用机构标志回退。官网存在特定模型（不自动涵盖全部系列版本）图形，已实际下载确认 SVG 文件；https://mistral.ai/brand/ 对通用公共库再分发无明确授权，保留未覆盖。；依据：https://mistral.ai/cms-media/api/media/file/Icon-Model-7b.svg。
- 家族 `mistral-embed`：`mistral-embed`。官方品牌映射，授权未明确；来源：https://mistral.ai/cms-media/api/media/file/Icon-Model-Embed.svg。
- 家族 `mistral-flash`：`mistral-flash`。官方品牌映射，授权未明确；来源：https://mistral.ai/cms-media/api/media/file/Icon-Model-M5%20flash-1.svg。
- 家族 `mistral-large`：无已核实独立 Logo；按可用机构标志回退。官网存在特定模型（不自动涵盖全部系列版本）图形，已实际下载确认 SVG 文件；https://mistral.ai/brand/ 对通用公共库再分发无明确授权，保留未覆盖。；依据：https://mistral.ai/cms-media/api/media/file/big-cat-icon.svg。
- 家族 `mistral-medium`：无已核实独立 Logo；按可用机构标志回退。官网存在特定模型（不自动涵盖全部系列版本）图形，已实际下载确认 SVG 文件；https://mistral.ai/brand/ 对通用公共库再分发无明确授权，保留未覆盖。；依据：https://mistral.ai/cms-media/api/media/file/2a1ffaf3-f171-460b-be1b-fc734aa776aa.svg。
- 家族 `mistral-moderation`：无已核实独立 Logo；按可用机构标志回退。官网存在特定模型（不自动涵盖全部系列版本）图形，已实际下载确认 SVG 文件；https://mistral.ai/brand/ 对通用公共库再分发无明确授权，保留未覆盖。；依据：https://mistral.ai/cms-media/api/media/file/Icon-Model-Moderation.svg。
- 家族 `mistral-nano`：`mistral-nano`。官方品牌映射，授权未明确；来源：https://mistral.ai/cms-media/api/media/file/Icon-Model-M5%20nano.svg。
- 家族 `mistral-nemo`, `mixtral`, `pixtral`, `voxtral-mini`, `voxtral-small`, `voxtral-transcribe`：无已核实独立 Logo；按可用机构标志回退。官网像素图仅标明其他具体型号或子系列，不强行映射；通用再分发权尚待确认。；依据：https://mistral.ai/brand/。
- 家族 `mistral-ocr`：无已核实独立 Logo；按可用机构标志回退。官网存在特定模型（不自动涵盖全部系列版本）图形，已实际下载确认 SVG 文件；https://mistral.ai/brand/ 对通用公共库再分发无明确授权，保留未覆盖。；依据：https://mistral.ai/cms-media/api/media/file/ocr.svg。
- 家族 `mistral-small`：无已核实独立 Logo；按可用机构标志回退。官网存在特定模型（不自动涵盖全部系列版本）图形，已实际下载确认 SVG 文件；https://mistral.ai/brand/ 对通用公共库再分发无明确授权，保留未覆盖。；依据：https://mistral.ai/cms-media/api/media/file/Icon-Model-Small.svg。
- 家族 `pixtral-large`：`pixtral-large`。官方品牌映射，授权未明确；来源：https://mistral.ai/cms-media/api/media/file/Icon-Model-Pixtral-1.svg。
- 家族 `voxtral-tts`：`voxtral-tts`。官方品牌映射，授权未明确；来源：https://mistral.ai/cms-media/api/media/file/voxtral-tts-icon.svg。

- 新规则复核：`mistral`（https://mistral.ai/brand/）；`mistral-nano`（https://mistral.ai/cms-media/api/media/file/Icon-Model-M5%20nano.svg）；`mistral-flash`（https://mistral.ai/cms-media/api/media/file/Icon-Model-M5%20flash-1.svg）；`mistral-large-4`（https://mistral.ai/cms-media/api/media/file/big-cat-icon.svg）；`mistral-large-3`（https://mistral.ai/cms-media/api/media/file/Icon-Model-Large%203.svg）；`mistral-medium-3`（https://mistral.ai/cms-media/api/media/file/2a1ffaf3-f171-460b-be1b-fc734aa776aa.svg）；`mistral-small-4`（https://mistral.ai/cms-media/api/media/file/Icon-Model-Small.svg）；`mistral-ocr-4-1`（https://mistral.ai/cms-media/api/media/file/ocr.svg）；`devstral-2`（https://mistral.ai/cms-media/api/media/file/icon-m-code-window.svg）；`codestral`（https://mistral.ai/cms-media/api/media/file/Icon-Model-Codestral.svg）；`codestral-embed`（https://mistral.ai/cms-media/api/media/file/Icon-Model-Codestral%20Embed.svg）；`magistral-medium`（https://mistral.ai/cms-media/api/media/file/Icon-Model-Magistral.svg）；`ministral-3-3b`（https://mistral.ai/cms-media/api/media/file/Icon-Model-Ministraux.svg）；`voxtral-tts`（https://mistral.ai/cms-media/api/media/file/voxtral-tts-icon.svg）；`mistral-embed`（https://mistral.ai/cms-media/api/media/file/Icon-Model-Embed.svg）；`pixtral-large`（https://mistral.ai/cms-media/api/media/file/Icon-Model-Pixtral-1.svg）；`mistral-7b`（https://mistral.ai/cms-media/api/media/file/Icon-Model-7b.svg）。具体许可状态与原图处理见 logos/logos.toml。历史家族条目的“暂缺”如已被明确映射或机构回退替代，以当前精确索引为准。

<a id="audit-mixedbread"></a>

## `mixedbread` (2 个版本)
- 官网：https://www.mixedbread.com/；身份依据：https://www.mixedbread.com/press。
- 机构 Logo：`mixedbread`。官方身份及原始素材已核验；授权未明确，按 2026-12-25 新规则收录。
- 旧核查记录（保留历史）：缺失。实际下载并渲染官网 81399-byte 彩色 SVG（https://www.mixedbread.com/images/brand/logos/logo.svg），官方许可仅用于文章、演示及合作材料；通用库原件转分发须确认。未发现同品牌独立再分发许可素材，暂不提交。
- 家族 `mxbai-embed`, `toast`：无已核实独立 Logo；按可用机构标志回退。未核实该型号系列独立图形标识；不依据型号名称推导。；依据：https://www.mixedbread.com/docs/agent/models。

- 新规则复核：`mixedbread`（https://www.mixedbread.com/images/brand/logos/logo.svg）。具体许可状态与原图处理见 logos/logos.toml。历史家族条目的“暂缺”如已被明确映射或机构回退替代，以当前精确索引为准。

<a id="audit-moondream"></a>

## `moondream` (1 个版本)
- 2026-12-26 复核已收录 家族 moondream → moondream。具体原图与权利状态见 logos/logos.toml，以下保留旧核查记录。
- 官网：https://moondream.ai/；身份依据：https://github.com/m87-labs/moondream。
- 机构 Logo：缺失。官方 Moondream 为 M87 Labs 旗下模型品牌，服务条款保留标识权且无独立转发授权；不采用头像。
- 家族 `moondream`：无已核实独立 Logo；按可用机构标志回退。未核实该型号系列独立图形标识；不依据型号名称推导。；依据：https://moondream.ai/terms。

<a id="audit-moonshotai"></a>

## `moonshotai` (14 个版本)
- 2026-12-26 补充核验：家族 `moonshotai/kimi` → [kimi](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/kimi-color.svg)、家族 `moonshotai/kimi-code` → [kimi](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/kimi-color.svg)、家族 `moonshotai/kimi-flash` → [kimi](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/kimi-color.svg)、家族 `moonshotai/kimi-pro` → [kimi](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/kimi-color.svg)。以下保留早期核查记录。
- 官网：https://www.moonshot.ai/；身份依据：https://www.moonshot.ai/。
- 机构 Logo：`moonshotai`。机构独立 Moonshot 标识由 Lobe MIT 提供；与 Kimi 模型品牌不同。Kimi 官方许可不覆盖通用资源库，因此 Kimi 家族回退机构标识。
- 家族 `kimi`, `kimi-code`, `kimi-flash`, `kimi-pro`：无已核实独立 Logo；按可用机构标志回退。Kimi 独立模型品牌已确认，但官方 logo 条款仅许可编辑、媒体和非商业宣传；公共通用资源库许可未确认。回退已核实独立 Moonshot AI 机构标识。；依据：https://www.kimi.ai/policies/logo-usage-terms。

<a id="audit-morph"></a>

## `morph` (4 个版本)
- 官网：https://www.morphllm.com/；身份依据：https://www.morphllm.com/models。
- 机构 Logo：`morph`。品牌资料页允许用于介绍 Morph（https://www.morphllm.com/brand）；官方 SVG 下载返回 429，采用 Lobe Icons 同一绿色图形；未发现 Fast Apply、Large、Prism、Reflex 独立可复用标识。
- 家族 `morph-fast`, `morph-large`, `morph-prism`, `morph-reflex`：无已核实独立 Logo；按可用机构标志回退。已核对官方模型资料；未找到独立的可用标识，回退至机构 Logo。；依据：https://www.morphllm.com/models。

<a id="audit-motif-technologies"></a>

## `motif-technologies` (1 个版本)
- 官网：https://motiftech.io/en/；身份依据：https://motiftech.io/en/resources/models/。
- 机构 Logo：`motif-technologies`。官方身份及原始素材已核验；授权未明确，按 2026-12-25 新规则收录。
- 旧核查记录（保留历史）：缺失。官方页面确认 Motif 3，且取得 https://motiftech.io/icon.svg?7a665e46bb21634b；训练示例仓库无标识，官网 SVG 包含 CSS 且无明确素材再分发条款；授权待确认。
- 家族 `motif`：无已核实独立 Logo；按可用机构标志回退。已核对官方模型资料；未找到独立的可用标识，保留缺失。；依据：https://motiftech.io/en/resources/models/。

- 新规则复核：`motif-technologies`（https://motiftech.io/icon.svg?7a665e46bb21634b）。具体许可状态与原图处理见 logos/logos.toml。历史家族条目的“暂缺”如已被明确映射或机构回退替代，以当前精确索引为准。

<a id="audit-nace-ai"></a>

## `nace-ai` (6 个版本)
- 2026-12-26 补充核验：机构 `nace-ai` → [nace-ai](https://raw.githubusercontent.com/nace-ai/open-webui-nace/709cc2a582457e7796c9801f35091e492a85d7a0/docs/assets/nace-logo-black.svg)。以下保留早期核查记录。
- 官网：https://www.nace.ai/；身份依据：https://www.nace.ai/drex。
- 机构 Logo：缺失。Drex 机构与模型品牌确认；二轮已找到官方 MIT 仓库 https://github.com/nace-ai/open-webui-nace/tree/709cc2a582457e7796c9801f35091e492a85d7a0/docs/assets 中真实黑白 SVG，但 https://www.nace.ai/policies/terms-of-service 第 10 节限制 Nace/Drex 名称和 Logo 使用须许可（实际调用服务的应用例外），且模型许可仅授予归属说明所需用途。未确认本目录符合，暂不复制；Web 以中性缩写占位。
- 家族 `drex`：无已核实独立 Logo；按可用机构标志回退。独立标识及其再分发授权未核实。；依据：https://huggingface.co/nace-ai/drex-v2.0/blob/main/LICENSE。

<a id="audit-nex-agi"></a>

## `nex-agi` (1 个版本)
- 官网：https://nex-agi.com/；身份依据：https://nex-agi.com/n2/。
- 机构 Logo：`nex-agi`。官方身份及原始素材已核验；授权未明确，按 2026-12-25 新规则收录。
- 旧核查记录（保留历史）：缺失。Nex AGI 与上海创智学院关联及 Nex-N2-Pro 明确；官方模型卡含 NEX_logo.svg，但下载超时；官方 Nex-N1 代码仓库亦有相同标识而无许可证，授权待确认。
- 家族 `nex-n-pro`：无已核实独立 Logo；按可用机构标志回退。Nex-N2-Pro 使用 NEX 系列标志；暂缺可再分发素材。；依据：https://huggingface.co/nex-agi/Nex-N2-Pro/blob/main/figures/NEX_logo.svg。

- 新规则复核：`nex-agi`（https://nex-agi.com/favicon.svg）。具体许可状态与原图处理见 logos/logos.toml。历史家族条目的“暂缺”如已被明确映射或机构回退替代，以当前精确索引为准。

<a id="audit-nomic-ai"></a>

## `nomic-ai` (2 个版本)
- 官网：https://www.nomic.ai/；身份依据：https://www.nomic.ai/news/nomic-embed-text-v1。
- 机构 Logo：`nomic-ai`。官方 Graphic Gallery 提供网站/合作方资料的下载；Web clip 为官方独立图形，256×256，原始像素、不放大。
- 家族 `nomic-embed`：无已核实独立 Logo；按可用机构标志回退。已核对官方模型资料；未找到独立的可用标识，回退至机构 Logo。；依据：https://www.nomic.ai/news/nomic-embed-text-v1。

<a id="audit-nousresearch"></a>

## `nousresearch` (4 个版本)
- 官网：https://nousresearch.com/；身份依据：https://nousresearch.com/freedom-at-the-frontier-hermes-3。
- 机构 Logo：`nousresearch`。Nous 官方展示品牌及 Hermes 模型发布；Hermes Agent 是不同产品，禁止用其 Agent 标志代替模型。采用 Lobe 机构图形。
- 家族 `hermes`：无已核实独立 Logo；按可用机构标志回退。未找到 Hermes 模型独立可复用标志，Hermes Agent 图标不适用。；依据：https://nousresearch.com/freedom-at-the-frontier-hermes-3。

<a id="audit-nvidia"></a>

## `nvidia` (38 个版本)
- 2026-12-26 补充核验：机构 `nvidia` 改用官方品牌指南的垂直（首选）格式 [nvidia-logo-vert.svg](https://www.nvidia.com/content/dam/en-zz/Solutions/about-nvidia/logo-and-brand/nvidia-logo-vert.svg)，替换此前横向宣传册图形（[旧来源](https://www.nvidia.com/content/dam/en-zz/Solutions/about-nvidia/nvidia-brochure/images/nvidia-logo-black.svg)）。仅去掉画布空白，未改动眼形与文字比例。以下保留早期核查记录。
- 官网：https://www.nvidia.com/；身份依据：https://www.nvidia.com/en-us/about-nvidia/legal-info/logo-brand-usage/。
- 机构 Logo：缺失。官方指南需明确书面授权；列举 logo garden/教育用途，但禁止拆分眼形和文字、低于最小尺寸及第三方品牌图样。Lobe/Models.dev 独立眼形不符合，不收录。Nemotron、Parakeet、Cosmos 的独立可用标识授权未核实。
- 家族 `nemotron`, `nemotron-asr`, `nemotron-bolt`, `nemotron-cascade`, `nemotron-decision`, `nemotron-embed`, `nemotron-lightning`, `nemotron-mini`, `nemotron-nano`, `nemotron-rerank`, `nemotron-safety`, `nemotron-super`, `nemotron-ultra`, `nemotron-voice`, `parakeet`：无已核实独立 Logo；按可用机构标志回退。已核对官方模型资料；未找到独立的可用标识，保留缺失。；依据：https://www.nvidia.com/en-us/about-nvidia/legal-info/logo-brand-usage/。
- 未声明 family 的模型（仅使用经核实的明确覆盖或机构回退）：`nvidia/cosmos-reason2-8b`, `nvidia/ising-calibration-1.5-31b`, `nvidia/riva-translate-4b-instruct-v2`。

<a id="audit-openai"></a>

## `openai` (111 个版本)
- 2026-12-26 补充核验：机构 `openai` → [openai](https://assets.ctfassets.net/kftzwdyauwt9/1HZOG40P2AQ264b9J2jklX/c16adce3ceff2f2c98669a1c5e100dd9/OpenAI-logos.zip)。以下保留早期核查记录。
- 官网：https://openai.com/；身份依据：https://openai.com/brand/。
- 机构 Logo：缺失。官方指南仅允许明确授权目的，要求原样图形及不暗示合作；公共 Logo 素材库及再分发许可未明确，暂不收录。ChatGPT/Codex 是产品品牌，不能把产品图形直接视作所有模型名称的独立品牌。
- 家族 `gpt`, `gpt-astra`, `gpt-audio`, `gpt-audio-mini`, `gpt-image`, `gpt-image-mini`, `gpt-live`, `gpt-luna`, `gpt-mini`, `gpt-nano`, `gpt-oss`, `gpt-oss-safeguard`, `gpt-pro`, `gpt-realtime`, `gpt-realtime-mini`, `gpt-realtime-translate`, `gpt-sol`, `gpt-terra`, `gpt-transcribe`, `gpt-transcribe-mini`, `gpt-tts`, `gpt-tts-mini`, `o`, `o-deep-research`, `o-deep-research-mini`, `o-mini`, `o-pro`, `omni-moderation`, `text-embedding`, `whisper`：无已核实独立 Logo；按可用机构标志回退。已核对官方模型资料；未找到独立的可用标识，保留缺失。；依据：https://openai.com/brand/。
- 家族 `gpt-codex`, `gpt-codex-mini`, `gpt-codex-spark`：无已核实独立 Logo；按可用机构标志回退。Codex 有产品标识；未证实该图形可独立表示 Codex 模型家族并再分发。；依据：https://openai.com/brand/。

<a id="audit-openbmb"></a>

## `openbmb` (4 个版本)
- 官网：https://openbmb.cn/；身份依据：https://github.com/OpenBMB。
- 机构 Logo：`openbmb`。官方身份及原始素材已核验；授权未明确，按 2026-12-25 新规则收录。
- 旧核查记录（保留历史）：缺失。官方机构 SVG https://openbmb.cn/favicon.svg 已核实，但未找到其再分发条款；MiniCPM 品牌使用官方 Apache-2.0 项目素材。
- 家族 `minicpm`, `minicpm-v`：`minicpm`。复用 MiniCPM 正式模型品牌，V 为同品牌多模态模型。；依据：https://github.com/OpenBMB/MiniCPM。

- 新规则复核：`openbmb`（https://openbmb.cn/favicon.svg）。具体许可状态与原图处理见 logos/logos.toml。历史家族条目的“暂缺”如已被明确映射或机构回退替代，以当前精确索引为准。

<a id="audit-opendatalab"></a>

## `opendatalab` (1 个版本)
- 官网：https://github.com/opendatalab；身份依据：https://github.com/opendatalab/MinerU。
- 机构 Logo：`opendatalab`。机构及独立 MinerU 官方图形来自同一官方项目；遵循项目许可附加条款。
- 家族 `mineru`：`mineru`。有独立官方项目图形。；依据：https://github.com/opendatalab/MinerU/blob/430521fba26f5997bb8ed1fd0e884c395b0c43b4/docs/images/logo.svg。

<a id="audit-ovh"></a>

## `ovh` (1 个版本)
- 2026-12-26 补充核验：机构 `ovh` → [ovh](https://github.com/anomalyco/models.dev/blob/e6f49335744537cf5a8025098676ee4f1713c825/providers/ovhcloud/logo.svg)。以下保留早期核查记录。
- 官网：https://www.ovhcloud.com/；身份依据：https://corporate.ovhcloud.com/en-ie/newsroom/news/ovh-olala-mini/。
- 机构 Logo：缺失。官方商标政策规定使用 OVHcloud Logo 始终需要书面许可：https://www.ovhcloud.com/sites/default/files/external_files/trademark-usage-policy-en-30december-24.pdf；虽已取得官方图形不转存；Olala 无独立可用标志。
- 家族 `olala-mini`：无已核实独立 Logo；按可用机构标志回退。已核对官方模型资料；未找到独立的可用标识，保留缺失。；依据：https://corporate.ovhcloud.com/en-ie/newsroom/news/ovh-olala-mini/。

<a id="audit-paddlepaddle"></a>

## `paddlepaddle` (2 个版本)
- 官网：https://www.paddlepaddle.org.cn/en；身份依据：https://github.com/PaddlePaddle/PaddleOCR。
- 机构 Logo：`paddlepaddle`。PaddlePaddle 组织与 PaddleOCR 项目可区分；官方项目素材、保留版权及比例。
- 家族 `paddleocr`：`paddleocr`。PaddleOCR 项目有独立图形标识。；依据：https://github.com/PaddlePaddle/PaddleOCR。

<a id="audit-paperinstruments"></a>

## `paperinstruments` (1 个版本)
- 2026-12-26 补充核验：机构 `paperinstruments` → [paperinstruments](https://www.paperinstruments.com/favicon.svg)。以下保留早期核查记录。
- 官网：https://www.paperinstruments.com/；身份依据：https://huggingface.co/paperinstruments/Ultramarine-1-Flash。
- 机构 Logo：缺失。Paper Instruments model card 有 assets/paper-instruments-mark.svg，下载返回 401；模型有独立许可证及访问限制，不依据模型许可假定 Logo 授权；未取得可再分发素材。
- 家族 `ultramarine`：无已核实独立 Logo；按可用机构标志回退。已核对官方模型资料；未找到独立的可用标识，保留缺失。；依据：https://huggingface.co/paperinstruments/Ultramarine-1-Flash。

<a id="audit-particle-ai"></a>

## `particle-ai` (1 个版本)
- 2026-12-26 补充核验：机构 `particle-ai` → [particle-ai](https://cdn.prod.website-files.com/6ace8efc702b317d7a00de14/6ace8efc702b317d7a00dfac_Webclip.png)。以下保留早期核查记录。
- 官网：https://particle.ai/；身份依据：https://particle.ai/blog/introducing-particle-1。
- 机构 Logo：缺失。官方标志已定位并下载 512px webclip；https://particle.ai/terms 禁止未经书面同意在宣传使用名称、商标或 Logo；公共再分发许可不明确，暂不提交。勿混淆 particle.io IoT 公司。
- 家族 `particle`：无已核实独立 Logo；按可用机构标志回退。已核对官方模型资料；未找到独立的可用标识，保留缺失。；依据：https://particle.ai/blog/introducing-particle-1。

<a id="audit-perceptron"></a>

## `perceptron` (2 个版本)
- 官网：https://www.perceptron.inc/；身份依据：https://www.perceptron.inc/blog/introducing-perceptron-mk1-5。
- 机构 Logo：`perceptron`。模型 Mk1/Mk1.5 属于同一 Perceptron 品牌；官方 favicon 确认波形图案，Lobe Icons 提供适合小尺寸单色版本。
- 家族 `perceptron-mk`：无已核实独立 Logo；按可用机构标志回退。已核对官方模型资料；未找到独立的可用标识，回退至机构 Logo。；依据：https://www.perceptron.inc/blog/introducing-perceptron-mk1-5。

<a id="audit-perplexity"></a>

## `perplexity` (11 个版本)
- 官网：https://www.perplexity.ai/；身份依据：https://docs.perplexity.ai/。
- 机构 Logo：`perplexity`。官方新闻室提供媒体标识（https://www.perplexity.ai/ru/hub/newsroom）；Lobe Icons 提供可识别彩色图形。Sonar、PPLX 系列独立图形未核实；不采用 Comet/Computer 的产品标志。
- 家族 `pplx-decider`, `pplx-decider-flash`, `pplx-embed`, `pplx-embed-context`, `sonar`, `sonar-deep-research`, `sonar-pro`, `sonar-reasoning-pro`：无已核实独立 Logo；按可用机构标志回退。已核对官方模型资料；未找到独立的可用标识，回退至机构 Logo。；依据：https://docs.perplexity.ai/。

<a id="audit-pfnet"></a>

## `pfnet` (1 个版本)
- 2026-12-26 补充核验：机构 `pfnet` → [pfnet](https://www.preferred.jp/images/common/logo.svg)。以下保留早期核查记录。
- 官网：https://www.preferred.jp/；身份依据：https://www.preferred.jp/en/business/genai。
- 机构 Logo：缺失。PFN 官方 Logo 使用需提交申请，要求完整文字及图形：https://www.preferred.jp/en/company/logo；PLaMo 独立图形已下载 https://plamo.preferredai.jp/plm_b_full_rgb.png，但未找到素材可再分发许可，暂不提交。
- 家族 `plamo-embedding`：`plamo`。官方品牌映射，授权未明确；来源：https://plamo.preferredai.jp/plm_b_full_rgb.png。

- 新规则复核：`plamo`（https://plamo.preferredai.jp/plm_b_full_rgb.png）。具体许可状态与原图处理见 logos/logos.toml。历史家族条目的“暂缺”如已被明确映射或机构回退替代，以当前精确索引为准。

<a id="audit-phocinae"></a>

## `phocinae` (1 个版本)
- 官网：https://phocinae.github.io/Phocinae-Largha-150M-v1/；身份依据：https://github.com/Phocinae/Phocinae-Largha-150M-v1。
- 机构 Logo：`phocinae`。项目及模型共享 Phocinae 标识，不重复存储。
- 家族 `phocinae-largha`：无已核实独立 Logo；按可用机构标志回退。已核对官方模型资料；未找到独立的可用标识，回退至机构 Logo。；依据：https://github.com/Phocinae/Phocinae-Largha-150M-v1。

<a id="audit-pipecat-ai"></a>

## `pipecat-ai` (1 个版本)
- 官网：https://www.pipecat.ai/；身份依据：https://www.pipecat.ai/labs/phonellm-alpha-2。
- 机构 Logo：`pipecat-ai`。PhoneLLM 模型由 Pipecat Labs 发布，无可用独立品牌图形；官方代码项目图形回退。
- 家族 `phonellm-mini`：无已核实独立 Logo；按可用机构标志回退。已核对官方模型资料；未找到独立的可用标识，回退至机构 Logo。；依据：https://www.pipecat.ai/labs/phonellm-alpha-2。

<a id="audit-pixilabai"></a>

## `pixilabai` (1 个版本)
- 官网：https://pixilab.ai/l/en-US/；身份依据：https://huggingface.co/PixilabAI/Blink-v0.3-26B-A4B-NVFP4。
- 机构 Logo：`pixilabai`。官方身份及原始素材已核验；授权未明确，按 2026-12-25 新规则收录。
- 旧核查记录（保留历史）：缺失。公司网页和模型卡确认身份；官网连接超时，未找到独立 Blink 图形或可信且有许可的机构素材。
- 家族 `blink`：无已核实独立 Logo；按可用机构标志回退。已核对官方模型资料；未找到独立的可用标识，保留缺失。；依据：https://huggingface.co/PixilabAI/Blink-v0.3-26B-A4B-NVFP4。

- 新规则复核：`pixilabai`（https://pixilab.ai/favicon.svg）。具体许可状态与原图处理见 logos/logos.toml。历史家族条目的“暂缺”如已被明确映射或机构回退替代，以当前精确索引为准。

<a id="audit-poolside"></a>

## `poolside` (4 个版本)
- 官网：https://poolside.ai/；身份依据：https://poolside.ai/models。
- 机构 Logo：`poolside`。官方 Laguna 系列 XS/S/M 均为 Poolside 品牌。初选 Lobe 彩色图标渲染为空，换用 Models.dev 机构单色图标。
- 家族 `laguna-m`, `laguna-s`, `laguna-xs`：无已核实独立 Logo；按可用机构标志回退。已核对官方模型资料；未找到独立的可用标识，回退至机构 Logo。；依据：https://poolside.ai/models。

<a id="audit-prime-intellect"></a>

## `prime-intellect` (1 个版本)
- 官网：https://www.primeintellect.ai/；身份依据：https://www.primeintellect.ai/blog/intellect-4。
- 机构 Logo：`prime-intellect`。官方身份及原始素材已核验；授权未明确，按 2026-12-25 新规则收录。
- 旧核查记录（保留历史）：缺失。官方模型卡使用 Prime Intellect 机构图形，官网 SVG 为细长白色字标；官方 GitHub 项目未含独立标识，官网素材无已核实再分发许可，暂不收录。
- 家族 `intellect`：无已核实独立 Logo；按可用机构标志回退。已核对官方模型资料；未找到独立的可用标识，保留缺失。；依据：https://www.primeintellect.ai/blog/intellect-4。

- 新规则复核：`prime-intellect`（https://www.primeintellect.ai/icons/logo-icon.png）。具体许可状态与原图处理见 logos/logos.toml。历史家族条目的“暂缺”如已被明确映射或机构回退替代，以当前精确索引为准。

<a id="audit-prism-ml"></a>

## `prism-ml` (2 个版本)
- 2026-12-26 补充核验：机构 `prism-ml` → [prism-ml](https://cdn.prod.website-files.com/697a3312d33c2cc715ec3899/69cc2465f1715bb4a2a56ca1_webclip.png)。以下保留早期核查记录。
- 官网：https://prismml.com/；身份依据：https://prismml.com/news/ternary-bonsai。
- 机构 Logo：缺失。PrismML 机构图形无明确再分发许可。两条原始数据未定义 family；均明确 Ternary Bonsai 版本，通过精确模型 ID 映射官方 Apache 项目的独立 Bonsai 标记。
- 模型 `prism-ml/ternary-bonsai-2.5-27b`：bonsai。该模型的官方 Ternary Bonsai 品牌，原模型无 family 字段，精确 ID 指定。；依据：https://prismml.com/news/ternary-bonsai。
- 模型 `prism-ml/ternary-bonsai-27b`：bonsai。该模型的官方 Ternary Bonsai 品牌，原模型无 family 字段，精确 ID 指定。；依据：https://prismml.com/news/ternary-bonsai。
- 未声明 family 的模型（仅使用经核实的明确覆盖或机构回退）：`prism-ml/ternary-bonsai-2.5-27b`, `prism-ml/ternary-bonsai-27b`。

<a id="audit-pruna"></a>

## `pruna` (3 个版本)
- 官网：https://www.pruna.ai/；身份依据：https://www.pruna.ai/p-image。
- 机构 Logo：`pruna`。官方身份及原始素材已核验；授权未明确，按 2026-12-25 新规则收录。
- 旧核查记录（保留历史）：缺失。授权待确认：官方 Logo kit 明确用于 press、partnerships、media（https://www.pruna.ai/logokit）；未确认允许作为通用 Android/Web 独立资源文件再分发，暂不提交。
- 家族 `p-image-edit`, `p-image-ideogram`：无已核实独立 Logo；按可用机构标志回退。未发现可独立再分发的 P-Image 标识；机构素材用途受限，保留缺失。；依据：https://www.pruna.ai/p-image。

- 新规则复核：`pruna`（https://framerusercontent.com/images/wxKEp77qXD8k0nzQaAs9eStJON8.png）。具体许可状态与原图处理见 logos/logos.toml。历史家族条目的“暂缺”如已被明确映射或机构回退替代，以当前精确索引为准。

<a id="audit-quiverai"></a>

## `quiverai` (2 个版本)
- 2026-12-26 补充核验：机构 `quiverai` → [quiverai](https://www.quiver.ai/favicon.svg)。以下保留早期核查记录。
- 官网：https://quiver.ai/；身份依据：https://quiver.ai/models/。
- 机构 Logo：缺失。官方模型列表确认 Arrow 2/Telos；介绍页使用宣传画而非独立可复用 Logo。官网 SVG 连接超时，条款 https://quiver.ai/legal/terms/ 限制复制分发服务内容，未找到单独许可的品牌素材。
- 家族 `arrow`：无已核实独立 Logo；按可用机构标志回退。已核对官方模型资料；未找到独立的可用标识，保留缺失。；依据：https://quiver.ai/models/。

<a id="audit-radixark"></a>

## `radixark` (1 个版本)
- 2026-12-26 补充核验：机构 `radixark` → [radixark](https://www.radixark.com/images/radixark-favicon.png)。以下保留早期核查记录。
- 官网：https://www.radixark.com/；身份依据：https://huggingface.co/RadixArk/DaisyRose-27B。
- 机构 Logo：缺失。授权待确认：官方服务条款 https://www.radixark.com/tos 明确商标需书面许可；模型权重 Apache-2.0 不等于品牌授权。DaisyRose 模型卡 assets 未发现授权标志。
- 家族 `daisyrose`：无已核实独立 Logo；按可用机构标志回退。核对官方模型资料，未确认独立、可再分发的小尺寸模型标志；保留缺失。；依据：https://huggingface.co/RadixArk/DaisyRose-27B。

<a id="audit-recraft"></a>

## `recraft` (24 个版本)
- 官网：https://www.recraft.ai/；身份依据：https://www.recraft.ai/blog/recraft-v4-1-more-beautiful-by-nature。
- 机构 Logo：`recraft`。已收集 MIT 图标库的独立图形标志；与官方品牌身份对应，非模型生成的样例 Logo。直接抓取官网内容受 https://www.recraft.ai/legal/terms 约束，未直接抓取官网素材。
- 家族 `recraft`, `recraft-creative-upscale`, `recraft-crisp-upscale`, `recraft-flash`, `recraft-pro`, `recraft-remove-background`：无已核实独立 Logo；按可用机构标志回退。核对官方模型资料，未确认独立、可再分发的小尺寸模型标志；回退机构标志。；依据：https://www.recraft.ai/docs。

<a id="audit-recursive"></a>

## `recursive` (2 个版本)
- 官网：https://recursive.com/；身份依据：https://recursive.com/updates/introducing-recursive-flint。
- 机构 Logo：`recursive`。已收集官方 Apache-2.0 项目仓库的图形标志，保留原始文件与商标归属。
- 家族 `flint`：无已核实独立 Logo；按可用机构标志回退。核对官方模型资料，未确认独立、可再分发的小尺寸模型标志；保留缺失。；依据：https://recursive.com/updates/introducing-recursive-flint。

<a id="audit-reflection"></a>

## `reflection` (1 个版本)
- 官网：https://reflection.ai/；身份依据：https://reflection.ai/。
- 机构 Logo：`reflection`。已收集 MIT Lobe Icons 彩色 Reflection 标志。官方将 Beam 和标志认定为商标：https://reflection.ai/legal/consumer-terms-of-service；未取得独立商标许可，限描述性识别。
- 家族 `beam`：无已核实独立 Logo；按可用机构标志回退。核对官方模型资料，未确认独立、可再分发的小尺寸模型标志；回退机构标志。；依据：https://huggingface.co/reflection/Beam-1.0-501B-A23B。

<a id="audit-rekaai"></a>

## `rekaai` (2 个版本)
- 2026-12-26 补充核验：机构 `rekaai` → [rekaai](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/reka.svg)。以下保留早期核查记录。
- 官网：https://reka.ai/；身份依据：https://reka.ai/reka-edge。
- 机构 Logo：缺失。授权待确认：Lobe Icons 有 reka.svg，但官方条款 §4.2 限制第三方产品服务中的标志使用（https://reka.ai/legal/terms-of-use），暂不分发。
- 家族 `reka`：无已核实独立 Logo；按可用机构标志回退。核对官方模型资料，未确认独立、可再分发的小尺寸模型标志；保留缺失。；依据：https://reka.ai/reka-edge。

<a id="audit-relace"></a>

## `relace` (2 个版本)
- 2026-12-26 补充核验：机构 `relace` → [relace](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/relace.svg)。以下保留早期核查记录。
- 官网：https://relace.ai/；身份依据：https://relace.ai/legal/terms-of-use。
- 机构 Logo：缺失。授权待确认：Lobe Icons 有 relace.svg，官方条款保留 Logo 权利且禁止分发从该服务获取的素材。未找到品牌方对再分发的额外许可。
- 家族 `relace-apply`, `relace-search`：无已核实独立 Logo；按可用机构标志回退。核对官方模型资料，未确认独立、可再分发的小尺寸模型标志；保留缺失。；依据：https://relace.ai。

<a id="audit-resemble-ai"></a>

## `resemble-ai` (3 个版本)
- 2026-12-26 复核已收录 机构 resemble-ai。具体原图与权利状态见 logos/logos.toml，以下保留旧核查记录。
- 官网：https://www.resemble.ai/；身份依据：https://github.com/resemble-ai/chatterbox。
- 机构 Logo：缺失。授权待确认：官方模型 README 中是 Resemble AI 横向标志的 GitHub 附件；未发现可确认授权且适合小图的独立 Chatterbox 或 Resemble 标志。模型代码 MIT 不单独授权商标附件。
- 家族 `chatterbox`, `chatterbox-multilingual`, `chatterbox-turbo`：无已核实独立 Logo；按可用机构标志回退。核对官方模型资料，未确认独立、可再分发的小尺寸模型标志；保留缺失。；依据：https://github.com/resemble-ai/chatterbox/blob/master/README.md。

<a id="audit-respan"></a>

## `respan` (2 个版本)
- 官网：https://www.respan.ai/；身份依据：https://www.respan.ai/about。
- 机构 Logo：`respan`。已收集 Models.dev 明确 labs/respan 下 MIT SVG；官方 https://www.respan.ai/brand 公开品牌下载并支持在内容中识别 Respan。官网服务条款限制服务素材（https://www.respan.ai/legal/terms-of-use），独立 MIT 文件只用于识别。
- 家族 `span`：无已核实独立 Logo；按可用机构标志回退。核对官方模型资料，未确认独立、可再分发的小尺寸模型标志；回退机构标志。；依据：https://www.respan.ai/blog/introducing-span-1。

<a id="audit-ricursiveai"></a>

## `ricursiveai` (1 个版本)
- 官网：https://www.ricursive.com/；身份依据：https://www.ricursive.com/ripple。
- 机构 Logo：`ricursiveai`。已收集 Commons 官方官网来源 PD-textlogo 的完整几何部分。按 SVG 原有 4 个独立路径完整提取标志、移除文字行，原色、几何和比例完全保留。与 Recursive 区分。
- 未声明 family 的模型（仅使用经核实的明确覆盖或机构回退）：`ricursiveai/ripple-65b-preview`。

<a id="audit-runway"></a>

## `runway` (2 个版本)
- 官网：https://runway.com/；身份依据：https://runway.com/brand-guidelines。
- 机构 Logo：`runway`。已收集 MIT Runway 独立标志；官方允许在小尺寸场景独立使用 symbol。
- 家族 `runway-aleph`, `runway-gen`：无已核实独立 Logo；按可用机构标志回退。核对官方模型资料，未确认独立、可再分发的小尺寸模型标志；回退机构标志。；依据：https://runway.com/。

<a id="audit-runwayml"></a>

## `runwayml` (2 个版本)
- 官网：https://runway.com/；身份依据：https://runway.com/brand-guidelines。
- 机构 Logo：`runway`。复用 Runway 官方同一机构标志；官方明确名称为 Runway，不另建 RunwayML 品牌。
- 未声明 family 的模型（仅使用经核实的明确覆盖或机构回退）：`runwayml/aleph-2`, `runwayml/gen-4.5`。

<a id="audit-sakana"></a>

## `sakana` (6 个版本)
- 官网：https://sakana.ai/；身份依据：https://sakana.ai/company-info/?lang=en。
- 机构 Logo：`sakana`。已收集 MIT Lobe Icons Sakana 鱼群标志，官方公司信息解释该标志；Fugu / Namazu 页面核查未找到可授权独立小图。
- 家族 `fugu`, `fugu-max`, `fugu-ultra`, `sakana-namazu`：无已核实独立 Logo；按可用机构标志回退。核对官方模型资料，未确认独立、可再分发的小尺寸模型标志；回退机构标志。；依据：https://sakana.ai/api-platform/。

<a id="audit-sao10k"></a>

## `sao10k` (3 个版本)
- 官网：https://huggingface.co/Sao10K；身份依据：https://huggingface.co/Sao10K/L3.1-70B-Euryale-v2.2。
- 机构 Logo：缺失。个人模型作者公开模型及赞助页 https://ko-fi.com/sao10k；未找到可核实且可再分发的作者或 Euryale/Lunaris 品牌图，不使用个人头像或 Llama 的标志冒充。
- 家族 `euryale`, `lunaris`：无已核实独立 Logo；按可用机构标志回退。核对官方模型资料，未确认独立、可再分发的小尺寸模型标志；保留缺失。；依据：https://huggingface.co/Sao10K。

<a id="audit-sarvam"></a>

## `sarvam` (4 个版本)
- 2026-12-26 补充核验：机构 `sarvam` → [sarvam](https://www.sarvam.ai/favicon.svg)。以下保留早期核查记录。
- 官网：https://www.sarvam.ai/；身份依据：https://www.sarvam.ai/models。
- 机构 Logo：缺失。授权待确认：官网有新版官方 Logomark，但 https://www.sarvam.ai/brand-guidelines 明确仅用批准文件且权限不可转移、限制产品 UI 使用；Models.dev sarvam 图标需确认符合新品牌，暂不再分发。
- 家族 `sarvam`, `sarvam-prism`：无已核实独立 Logo；按可用机构标志回退。核对官方模型资料，未确认独立、可再分发的小尺寸模型标志；保留缺失。；依据：https://www.sarvam.ai/blogs/sarvam-prism。

<a id="audit-sdaia"></a>

## `sdaia` (1 个版本)
- 2026-12-26 复核已收录 机构 sdaia。具体原图与权利状态见 logos/logos.toml，以下保留旧核查记录。
- 官网：https://sdaia.gov.sa/；身份依据：https://ai.azure.com/catalog/models/ALLaM-2-7b-instruct?publisher=SDAIA。
- 机构 Logo：缺失。政府机构 NCAI/SDAIA 开发 ALLaM，未确认政府标识再分发授权或 ALLaM 独立授权图标；不使用微软/IBM 服务商标志。 Commons SDAIA 图声明 141 个 SVG 校验错误且上传者权益来源不明；ALLaM.jpg 上传者称自创，不是官方图授权：https://commons.wikimedia.org/wiki/File:علام_-_ALLaM.jpg。
- 家族 `allam`：无已核实独立 Logo；按可用机构标志回退。核对官方模型资料，未确认独立、可再分发的小尺寸模型标志；保留缺失。；依据：https://ai.azure.com/catalog/models/ALLaM-2-7b-instruct?publisher=SDAIA。

<a id="audit-sensenova"></a>

## `sensenova` (1 个版本)
- 2026-12-26 补充核验：机构 `sensenova` → [sensetime](https://www.sensetime.com/assets/logo-frame10.png)。以下保留早期核查记录。
- 官网：https://www.sensetime.com/en/；身份依据：https://www.sensetime.com/en/news/sensenova-6-9-flash-20261216-1725。
- 机构 Logo：缺失。路径 ID sensenova 为商汤模型品牌而非独立公司；无确认可再分发的 SenseTime 公司小图，使用独立模型品牌映射而非伪造机构标识。
- 家族 `sensenova-flash`：`sensenova`。SenseNova 6.9 Flash 属 SenseTime 的 SenseNova 品牌，复用该品牌标志。；依据：https://www.sensetime.com/en/news/sensenova-6-9-flash-20261216-1725。

<a id="audit-sentence-transformers"></a>

## `sentence-transformers` (7 个版本)
- 官网：https://www.sbert.net/；身份依据：https://www.sbert.net/docs/sentence_transformer/pretrained_models.html。
- 机构 Logo：`sentence-transformers`。已收集官方 Apache-2.0 项目仓库的图形标志，保留原始文件与商标归属。
- 家族 `clip`, `minilm`, `mpnet`：无已核实独立 Logo；按可用机构标志回退。核对官方模型资料，未确认独立、可再分发的小尺寸模型标志；保留缺失。；依据：https://www.sbert.net/docs/sentence_transformer/pretrained_models.html。

<a id="audit-sesame"></a>

## `sesame` (1 个版本)
- 官网：https://www.sesame.com/；身份依据：https://github.com/SesameAILabs/csm。
- 机构 Logo：`sesame`。官方身份及原始素材已核验；授权未明确，按 2026-12-25 新规则收录。
- 旧核查记录（保留历史）：缺失。已核实 Sesame AI Labs 的 CSM 1B，未确认品牌素材再分发权，非 Sesame HR；不使用非官方头像。
- 家族 `csm`：无已核实独立 Logo；按可用机构标志回退。核对官方模型资料，未确认独立、可再分发的小尺寸模型标志；保留缺失。；依据：https://github.com/SesameAILabs/csm。

- 新规则复核：`sesame`（https://www.sesame.com/favicon.svg?v=3）。具体许可状态与原图处理见 logos/logos.toml。历史家族条目的“暂缺”如已被明确映射或机构回退替代，以当前精确索引为准。

<a id="audit-shibing624"></a>

## `shibing624` (1 个版本)
- 官网：https://github.com/shibing624；身份依据：https://github.com/shibing624/text2vec。
- 机构 Logo：缺失。仅已收集作者官方项目 text2vec 标志，无法核实个人作者独立标志；模型家族映射。
- 家族 `text2vec`：`text2vec`。官方项目独立图形标志；使用于准确识别该项目及模型家族。；依据：https://github.com/shibing624/text2vec/blob/073e29c2135bc7805202f69322beb02c358dbe7e/docs/t2v-logo.png。

<a id="audit-sourceful"></a>

## `sourceful` (6 个版本)
- 2026-12-26 补充核验：机构 `sourceful` → [sourceful](https://sourceful.com/)。以下保留早期核查记录。
- 官网：https://www.riverflow.ai/about；身份依据：https://www.riverflow.ai/research/introducing-sourceful-riverflow-1。
- 机构 Logo：缺失。Sourceful 与 Riverflow 官网关系已确定；Riverflow 官网提供 favicon，但尚无再分发条款，未发现 Lobe/Models.dev 对应许可文件，暂缺。 Riverflow 官方有独立品牌 favicon https://www.riverflow.ai/favicon.svg，但授权未明，不将其误作 Sourceful 机构图标。
- 家族 `riverflow-fast`, `riverflow-pro`：`riverflow`。官方品牌映射，授权未明确；来源：https://www.riverflow.ai/favicon.svg。

- 新规则复核：`riverflow`（https://www.riverflow.ai/favicon.svg）。具体许可状态与原图处理见 logos/logos.toml。历史家族条目的“暂缺”如已被明确映射或机构回退替代，以当前精确索引为准。

<a id="audit-stabilityai"></a>

## `stabilityai` (17 个版本)
- 2026-12-26 补充核验：机构 `stabilityai` → [stabilityai](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/stability-color.svg)。以下保留早期核查记录。
- 官网：https://stability.ai/；身份依据：https://stability.ai/。
- 机构 Logo：缺失。授权待确认：官网 https://stability.ai/2025-terms-of-service 明确商标 Logo 使用需事先书面许可，暂不纳入 Lobe Icons 候选；模型权重许可不代表 Logo 许可。
- 家族 `stable-diffusion`：无已核实独立 Logo；按可用机构标志回退。核对官方模型资料，未确认独立、可再分发的小尺寸模型标志；保留缺失。；依据：https://stability.ai/。
- 未声明 family 的模型（仅使用经核实的明确覆盖或机构回退）：`stabilityai/stable-image-conservative-upscale`, `stabilityai/stable-image-control-sketch`, `stabilityai/stable-image-control-structure`, `stabilityai/stable-image-core`, `stabilityai/stable-image-creative-upscale`, `stabilityai/stable-image-erase-object`, `stabilityai/stable-image-fast-upscale`, `stabilityai/stable-image-inpaint`, `stabilityai/stable-image-outpaint`, `stabilityai/stable-image-remove-background`, `stabilityai/stable-image-search-and-recolor`, `stabilityai/stable-image-search-and-replace`, `stabilityai/stable-image-style-guide`, `stabilityai/stable-image-style-transfer`, `stabilityai/stable-image-ultra`。

<a id="audit-stepfun"></a>

## `stepfun` (8 个版本)
- 官网：https://www.stepfun.com/；身份依据：https://www.stepfun.com/about。
- 机构 Logo：`stepfun`。二次查证已取得 StepFun 自身新版模型文档中明确标记的 PNG（https://github.com/stepfun-ai/Step-5-Preview/blob/d2da53fbabb701723fdf20371bff959ddbebfd20/assets/stepfun-logo.png）。同仓库的 StepFun Model License 1.0 §1 覆盖模型文档，§3 允许描述模型来源的合理惯常商标使用；Step 3.5 Flash 官方 Apache-2.0 文档也使用同形标识，仅限真实研发来源标注。保留原始图形，不视为通用商标许可。
- 家族 `step`, `step-audio`, `step-flash`, `step-vision`：无已核实独立 Logo；按可用机构标志回退。核对官方模型资料，未确认独立、可再分发的小尺寸模型标志；保留缺失。；依据：https://www.stepfun.com/about。

<a id="audit-subquadratic"></a>

## `subquadratic` (4 个版本)
- 2026-12-26 补充核验：机构 `subquadratic` → [subquadratic](https://subq.ai/favicon.svg)。以下保留早期核查记录。
- 官网：https://subq.ai/；身份依据：https://subq.ai/about。
- 机构 Logo：缺失。授权待确认：https://subq.ai/terms 规定双方公开使用 Logo 需书面同意。官网识别彩色方格图形；未发现适合本次用途的开放许可图标。
- 家族 `subq-savant`, `subq-snap`：无已核实独立 Logo；按可用机构标志回退。核对官方模型资料，未确认独立、可再分发的小尺寸模型标志；保留缺失。；依据：https://subq.ai/introducing-subq-snap。

<a id="audit-substrate-ai"></a>

## `substrate-ai` (3 个版本)
- 2026-12-26 复核已收录 机构 substrate-ai，家族 orion-pro / orion-plus → orion-llms。具体原图与权利状态见 logos/logos.toml，以下保留旧核查记录。
- 官网：https://substrate.ai/en/；身份依据：https://substrate.ai/en/。
- 机构 Logo：缺失。已确认西班牙 Substrate AI 研发 Orion、Serenity Edge 文档 https://docs.serenityedge.ai/docs/models/；无确认可再分发的小尺寸标志，不采用 Serenity Edge 服务商标志。
- 家族 `orion-plus`, `orion-pro`：无已核实独立 Logo；按可用机构标志回退。核对官方模型资料，未确认独立、可再分发的小尺寸模型标志；保留缺失。；依据：https://docs.serenityedge.ai/docs/models/。

<a id="audit-surogate"></a>

## `surogate` (1 个版本)
- 官网：https://surogate.ai/；身份依据：https://invergent.ai/blog/rune/。
- 机构 Logo：`surogate`。已收集官方 Apache-2.0 项目仓库的图形标志，保留原始文件与商标归属。
- 家族 `rune`：无已核实独立 Logo；按可用机构标志回退。核对官方模型资料，未确认独立、可再分发的小尺寸模型标志；保留缺失。；依据：https://huggingface.co/surogate/rune-26b-a4b-GGUF。

<a id="audit-swiss-ai"></a>

## `swiss-ai` (4 个版本)
- 2026-12-26 复核已收录 机构 swiss-ai。具体原图与权利状态见 logos/logos.toml，以下保留旧核查记录。
- 官网：https://www.swiss-ai.org/；身份依据：https://www.apertus-ai.org/pages/about/。
- 机构 Logo：缺失。Swiss AI Initiative 是 ETH Zurich、EPFL 和 CSCS 的研究合作组织，不是同名用户协会 swissai.ch 或模型托管站。机构标识候选 https://github.com/swiss-ai/www-apertus/blob/9ee4dd2014744c71f12963329a844edafea4e408/static/images/logos/swiss-ai.jpeg 为 200×200 不透明 JPEG，未确认更高质量可分发素材；Apertus 独立品牌已核实。
- 家族 `apertus`：`apertus`。官方模型站项目的 Apertus AV 图形 favicon；FAQ 确认标志设计者 Florian Molinari。；依据：https://apertus-ai.org/docs/faq/。

<a id="audit-tbc"></a>

## `tbc` (1 个版本)
- 官网：https://www.tbc.co/；身份依据：https://www.tbc.co/product/mischief-2。
- 机构 Logo：`tbc`。官方身份及原始素材已核验；授权未明确，按 2026-12-25 新规则收录。
- 旧核查记录（保留历史）：缺失。已核对 The Biological Computing Co. 官网的 256px 黑白图形触屏图标（https://cdn.prod.website-files.com/6a5e313cdc30c3120fae4fd7/6a5e313cdc30c3120fae4ff7_tbc-256px.jpg）；为不透明 JPEG，官网媒体页与 Brandfetch 未明确可再分发许可，暂不提交。
- 家族 `mischief`：无已核实独立 Logo；按可用机构标志回退。官方发布页为 TBC mischief 视频模型，未核实独立品牌图形及许可。；依据：https://www.tbc.co/press-releases/the-biological-computing-co-launches-mischief-2-delivering-14x-faster-ai-video-generation-through-discoveries-from-living-neurons。

- 新规则复核：`tbc`（https://cdn.prod.website-files.com/6a5e313cdc30c3120fae4fd7/6a5e313cdc30c3120fae4ff7_tbc-256px.jpg）。具体许可状态与原图处理见 logos/logos.toml。历史家族条目的“暂缺”如已被明确映射或机构回退替代，以当前精确索引为准。

<a id="audit-tencent"></a>

## `tencent` (17 个版本)
- 2026-12-26 补充核验：机构 `tencent` → [tencent](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/tencent-color.svg)。以下保留早期核查记录。
- 官网：https://www.tencent.com/；身份依据：https://www.tencent.com/en-us/articles/2202386.html。
- 机构 Logo：缺失。机构品牌已核实；官方图库 https://www.tencent.com/newsroom/media-resources/logos/ 限个人或编辑用途，企业标识再分发许可待确认。未把 HY 模型图标替代腾讯机构；独立 HY 系列品牌已收集。
- 家族 `hy`：`hunyuan`。官方将 Hunyuan 更名为 Tencent Hy，当前官网标识与开源图标一致。；依据：https://hy.tencent.com/。
- 家族 `hy-flash`：`hunyuan`。Hy Flash 系列属于官方 Hy 模型品牌。；依据：https://github.com/Tencent-Hunyuan/Hy4。
- 家族 `hy-image`：`hunyuan`。Hy Image 是同一 Hunyuan 模型系列；官方站对应图像能力与品牌。；依据：https://hy.tencent.com/。
- 家族 `hy-mt`：`hunyuan`。Hy-MT 为混元翻译系列，沿用 HY 标识。；依据：https://huggingface.co/tencent/Hy-MT3-1.8B。
- 家族 `kinfra-embedding`：无已核实独立 Logo；按可用机构标志回退。腾讯官方向量模型文档确认 Kinfra 系列；没有独立品牌图形证据，不将 HY 或 TokenHub 图标套用。；依据：https://cloud.tencent.com/document/product/1823/133515。

<a id="audit-tether"></a>

## `tether` (1 个版本)
- 2026-12-26 补充核验：机构 `tether` → [tether-data](https://tether.io/wp-content/themes/tether-io-theme/assets/images/data/icon-data.svg)。以下保留早期核查记录。
- 官网：https://tether.io/；身份依据：https://qvac.tether.io/models/visionpsy。
- 机构 Logo：缺失。发布方 Tether Data/QVAC 已核实；Tether.io 品牌页限制第三方标记使用场景（https://tether.io/media/），Simple Icons Tether 图标别名 USDt，不能充当 AI 研发机构图标。保留机构缺失状态；仅对确切的 VisionPsy 家族使用官方 QVAC 发布品牌图标，不视为独立模型商标。
- 家族 `visionpsy`：`qvac`。QVAC 官方模型发布页标题明确为 QVAC VisionPsy；使用 Tether Data 官方开源仓库的 QVAC 品牌图标（与现行官网品牌图形一致），仅覆盖此已核实家族，非独立 VisionPsy 模型标志。；依据：https://qvac.tether.io/models/visionpsy。

<a id="audit-thedrummer"></a>

## `thedrummer` (3 个版本)
- 官网：https://huggingface.co/TheDrummer；身份依据：https://huggingface.co/TheDrummer/models?p=5。
- 机构 Logo：缺失。模型发布者 TheDrummer 的个人模型主页已核实；未找到可再分发的正式机构标识，不使用个人头像或角色插画。
- 家族 `cydonia`：无已核实独立 Logo；按可用机构标志回退。模型卡出现插图；未确认其为独立且可再分发的品牌标志。；依据：https://huggingface.co/TheDrummer/Cydonia-24B-v4.1。
- 家族 `skyfall`：无已核实独立 Logo；按可用机构标志回退。作者模型页无已核实独立 Logo；禁止使用头像和模型示例图片。；依据：https://huggingface.co/TheDrummer/Skyfall-31B-v4。
- 家族 `unslopnemo`：无已核实独立 Logo；按可用机构标志回退。作者公开模型列表核实该家族；未发现可授权标志。；依据：https://huggingface.co/TheDrummer/models?p=5。

<a id="audit-thenlper"></a>

## `thenlper` (2 个版本)
- 2026-12-26 补充核验：模型 `thenlper/gte-base` → [damo](https://img.alicdn.com/tfs/TB11wf2XwDqK1RjSZSyXXaxEVXa-64-64.png)、模型 `thenlper/gte-large` → [damo](https://img.alicdn.com/tfs/TB11wf2XwDqK1RjSZSyXXaxEVXa-64-64.png)。以下保留早期核查记录。
- 官网：https://huggingface.co/thenlper；身份依据：https://huggingface.co/thenlper/gte-base。
- 机构 Logo：缺失。GTE 官方模型卡确认训练方 Alibaba DAMO Academy，thenlper 是上传者 ID，不是已知独立机构。阿里巴巴集团媒体库许可待确认，不冒用集团/阿里云品牌；仅记录研发关系。
- 家族 `gte`：无已核实独立 Logo；按可用机构标志回退。模型卡明确 Alibaba DAMO Academy 训练；未核实 GTE 独立图形，且集团标识待授权。；依据：https://huggingface.co/thenlper/gte-large。

<a id="audit-thinkingmachines"></a>

## `thinkingmachines` (5 个版本)
- 2026-12-26 补充核验：机构 `thinkingmachines` → [thinkingmachines](https://thinkingmachines.ai/images/apple-touch-icon.png)。以下保留早期核查记录。
- 官网：https://thinkingmachines.ai/；身份依据：https://thinkingmachines.ai/inkling/。
- 机构 Logo：缺失。核实官方公司字标及网站 180px touch icon https://thinkingmachines.ai/images/apple-touch-icon.png；官方服务条款 https://thinkingmachines.ai/legal/terms/ 对出版或宣传中的使用品牌特征要求事先书面同意。未使用 Models.dev 单色角括号图形替代，授权待确认。
- 家族 `inkling`, `inkling-mini`, `inkling-mini-base`, `inkling-small`：无已核实独立 Logo；按可用机构标志回退。官方 Inkling 页确认该模型系列；没有核实到独立可再分发的 Inkling 图形标识，官方模型卡头图为 Thinking Machines 公司文字。；依据：https://thinkingmachines.ai/inkling/。

<a id="audit-tngtech"></a>

## `tngtech` (1 个版本)
- 2026-12-26 复核已收录 机构 tngtech。具体原图与权利状态见 logos/logos.toml，以下保留旧核查记录。
- 官网：https://www.tngtech.com/en/；身份依据：https://www.tngtech.com/en/about-us/news/release-of-deepseek-r1t-chimera/。
- 机构 Logo：缺失。已找到作者 MIT 模型卡引用的官方 TNG 公司 SVG（https://images.ctfassets.net/m0jozvmb6niy/7xCHZtQfGzp1lCmrC07vvy/81510474abada3d19ddd84a251c350a2/TNG-Logo_mitSchutzzone_160x50px.svg）；实际为长横向字标，24px 不清晰；外链公司标志本身非 MIT 模型权重许可对象，授权待确认。
- 家族 `chimera`：无已核实独立 Logo；按可用机构标志回退。TNG 官网确认 Chimera 为其发布；未核实独立图形，不把底座 DeepSeek 标识当成 Chimera 品牌。；依据：https://huggingface.co/tngtech/DeepSeek-TNG-R1T2-Chimera。

<a id="audit-trendyol"></a>

## `trendyol` (1 个版本)
- 2026-12-26 补充核验：机构 `trendyol` → [trendyol](https://cdn-avatars.huggingface.co/v1/production/uploads/61f3e7560d42e7d665ceead4/xkpBpAVeNIXSLevPQ67mk.png)。以下保留早期核查记录。
- 官网：https://www.trendyol.com/；身份依据：https://huggingface.co/Trendyol/Trendyol-LLM-Asure-12B。
- 机构 Logo：缺失。官网条款 https://www.trendyol.com/en/terms-of-use 规定 Logo 等素材公司所有；机构品牌公开再分发授权待确认。模型官方 README 的 Asure 图形已下载核验，内容为带大面积留白的甜品碗插画而非小尺寸标识，且模型卡 Gemma 许可未明确授予插画分发权，因此不提交。
- 家族 `asure`：无已核实独立 Logo；按可用机构标志回退。模型官方 1536×1024 PNG https://huggingface.co/Trendyol/Trendyol-LLM-Asure-12B/resolve/main/trendyol_llm_asure.png 为甜品碗插画，24px 不清晰，版权及生成来源未核实。；依据：https://huggingface.co/Trendyol/Trendyol-LLM-Asure-12B/blob/df1164d37f47080ba5fbc1ff4defa0c7a1a218a5/README.md。

<a id="audit-turion"></a>

## `turion` (2 个版本)
- 官网：https://turion.ai/；身份依据：https://turion.ai/models/。
- 机构 Logo：`turion`。机构标志已收集；官方页面明确 Jev 与 Extract 是自身训练的模型，不套用同名 TypeSafe Jev 或 Gemma 标识。
- 家族 `turion-extract`, `turion-jev`：无已核实独立 Logo；按可用机构标志回退。官方模型列表确认该系列无单独图形证据；回退 Turion 机构标志。；依据：https://turion.ai/models/。

<a id="audit-twelvelabs"></a>

## `twelvelabs` (2 个版本)
- 2026-12-26 补充核验：机构 `twelvelabs` → [twelvelabs](https://www.twelvelabs.io/favicon.svg)。以下保留早期核查记录。
- 官网：https://www.twelvelabs.io/；身份依据：https://www.twelvelabs.io/blog/twelvelabs-name-logo-story-en。
- 机构 Logo：缺失。已核实机构及 Marengo、Pegasus 两个模型品牌均有独立图形。官方商标指南明确禁止未获书面同意使用所有 TL logo（含两个模型 logo），故全部暂缺。https://www.twelvelabs.io/legal/tm-usage-guidelines
- 模型 `twelvelabs/marengo3.0`：缺失。官方具备独立模型 Logo，但书面同意未取得；留空。；依据：https://www.twelvelabs.io/legal/tm-usage-guidelines。
- 模型 `twelvelabs/pegasus1.5`：缺失。官方具备独立模型 Logo，但书面同意未取得；留空。；依据：https://www.twelvelabs.io/legal/tm-usage-guidelines。
- 未声明 family 的模型（仅使用经核实的明确覆盖或机构回退）：`twelvelabs/marengo3.0`, `twelvelabs/pegasus1.5`。

<a id="audit-typesafe"></a>

## `typesafe` (4 个版本)
- 官网：https://typesafe.ai/；身份依据：https://typesafe.ai/blog/introducing-system-one-models-and-jev。
- 机构 Logo：`typesafe`。机构标志已收集，非 Turion AI。
- 家族 `jev`：无已核实独立 Logo；按可用机构标志回退。Jev 发布公告证实模型品牌属于 TypeSafe；未核实有独立图形，回退机构标识。；依据：https://typesafe.ai/blog/jev-1-16。

<a id="audit-unbiased"></a>

## `unbiased` (2 个版本)
- 官网：https://unbiased.ai/；身份依据：https://unbiased.ai/sunsetting/。
- 机构 Logo：`unbiased`。机构品牌收集完成；Circuit & Chisel 的 Unbiased/Pareto 产品已终止，数据保留历史身份。
- 家族 `pareto`：无已核实独立 Logo；按可用机构标志回退。官方停止服务公告确认 Pareto 品牌关系，未核实独立图形；回退历史机构标志。；依据：https://unbiased.ai/sunsetting/。

<a id="audit-undi95"></a>

## `undi95` (1 个版本)
- 官网：https://huggingface.co/Undi95；身份依据：https://huggingface.co/Undi95/models。
- 机构 Logo：缺失。个人模型作者身份已核实；无独立机构图形许可，不使用个人头像。
- 家族 `remm`：无已核实独立 Logo；按可用机构标志回退。ReMM 系列官方集合有模型名，未确认独立 Logo；不使用底座 MythoMax 或其他作者标志。；依据：https://huggingface.co/collections/Undi95/remm-series。

<a id="audit-upstage"></a>

## `upstage` (6 个版本)
- 官网：https://www.upstage.ai/；身份依据：https://www.upstage.ai/resources/brand-resource-center。
- 机构 Logo：`upstage`。已采用 Upstage 官方紫色条形公司标识的 MIT 版本；品牌中心提到产品图标但未核实可单独再分发的 Solar 矢量图形。
- 家族 `solar`, `solar-mini`, `solar-pro`：无已核实独立 Logo；按可用机构标志回退。Solar 为 Upstage 官方模型品牌；官方品牌中心未找到能明确识别为独立 Solar 标志且具再分发依据的素材，回退 Upstage。；依据：https://www.upstage.ai/resources/brand-resource-center。

<a id="audit-vispark"></a>

## `vispark` (3 个版本)
- 官网：https://vispark.in/；身份依据：https://blog.vispark.in/vision-ai/。
- 机构 Logo：`vispark`。采用已核实机构图形的单色版本；独立 Vision 品牌图形未核实。
- 家族 `vispark-vision-large`, `vispark-vision-medium`, `vispark-vision-small`：无已核实独立 Logo；按可用机构标志回退。官网 Vision 页面确认同系列三种尺寸；没有独立图形资产证据，回退 Vispark。；依据：https://vispark.in/lab。

<a id="audit-vivgrid"></a>

## `vivgrid` (1 个版本)
- 官网：https://vivgrid.com/；身份依据：https://vivgrid.com/docs/models/viv-fast。
- 机构 Logo：`vivgrid`。已明确核实 Vivgrid 自研 viv-fast；采用单色机构标志。
- 家族 `viv`：无已核实独立 Logo；按可用机构标志回退。官方文档明确 viv-fast 自研多模态模型，未发现独立模型品牌图形，回退 Vivgrid。；依据：https://vivgrid.com/docs/models/viv-fast。

<a id="audit-vllm-sr"></a>

## `vllm-sr` (3 个版本)
- 官网：https://vllm-sr.ai/；身份依据：https://github.com/vllm-project/semantic-router。
- 机构 Logo：`vllm-sr`。已采集官方 vLLM Semantic Router V 图形源码，非通用推理服务 vLLM 的随意替代。
- 家族 `d3`, `d3-flash`, `d3-mini`：无已核实独立 Logo；按可用机构标志回退。d3 官方卡确认 Decision 3.0 属于 vLLM Semantic Router，未发现 d3 各规格独立图形；回退发布机构。；依据：https://huggingface.co/vllm-sr/d3-flash。

<a id="audit-voyageai"></a>

## `voyageai` (9 个版本)
- 官网：https://www.voyageai.com/；身份依据：https://www.mongodb.com/docs/voyageai/models/。
- 机构 Logo：`voyageai`。已收集 Voyage AI 品牌标志，保留品牌独立于 MongoDB。
- 家族 `voyage`, `voyage-code`, `voyage-large`, `voyage-lite`, `voyage-multimodal`, `voyage-rerank`, `voyage-rerank-lite`：无已核实独立 Logo；按可用机构标志回退。官方 Embedding/Reranker 模型列表确认该系列归 Voyage AI，无独立图形证据；回退机构。；依据：https://docs.voyageai.com/docs/introduction。

<a id="audit-whereisai"></a>

## `whereisai` (1 个版本)
- 官网：https://huggingface.co/WhereIsAI；身份依据：https://huggingface.co/WhereIsAI/UAE-Large-V1。
- 机构 Logo：缺失。UAE 官方模型主页及 AnglE GitHub https://github.com/SeanLee97/AnglE 已核实；未找到具来源及分发许可的机构独立图形。
- 家族 `uae`：无已核实独立 Logo；按可用机构标志回退。Universal AnglE Embeddings 是项目模型家族，未找到独立已许可 Logo；不以作者头像替代。；依据：https://huggingface.co/WhereIsAI/UAE-Large-V1。

<a id="audit-writer"></a>

## `writer` (3 个版本)
- 官网：https://writer.com/；身份依据：https://writer.com/models/。
- 机构 Logo：`writer`。已核实官方媒体资源区品牌使用规则，收集黑白两版原始独立图标，不修改图形。
- 家族 `palmyra`, `palmyra-vision`：无已核实独立 Logo；按可用机构标志回退。Palmyra 为 WRITER 自研系列；官网未提供独立可核实的 Palmyra 图形，回退官方 WRITER 品牌。；依据：https://writer.com/models/。

<a id="audit-xai"></a>

## `xai` (22 个版本)
- 官网：https://spacexsi.com/；身份依据：https://spacexsi.com/legal/brand-guidelines。
- 机构 Logo：`xai`。当前官方公司名及 Grok 品牌已核实，官方品牌包原始图形；不混淆 X/Twitter。
- 家族 `grok`, `grok-build`, `grok-code`, `grok-imagine-image`, `grok-imagine-video`, `grok-imagine-video-lite`, `grok-transcribe`, `grok-tts`, `grok-voice`：`grok`。官方文档证实同一 Grok 品牌的模型，不为不同版本重复收录；优先独立 Grok 图形。；依据：https://grok.com/product/download。

<a id="audit-xiaofengalg"></a>

## `xiaofengalg` (1 个版本)
- 官网：https://huggingface.co/XiaofengAlg；身份依据：https://huggingface.co/XiaofengAlg/MechVL-4B-RL。
- 机构 Logo：缺失。个人研究者 XiaofengShi 模型发布主页及公开项目 https://github.com/xiaofengShi/MechVQA 已核实；未发现可分发机构图形，不使用头像。
- 家族 `mechvl`：无已核实独立 Logo；按可用机构标志回退。官方 MechVL 模型卡未发现独立品牌图形及相应授权。；依据：https://huggingface.co/XiaofengAlg/MechVL-4B-RL。

<a id="audit-xiaomi"></a>

## `xiaomi` (17 个版本)
- 2026-12-26 补充核验：机构 `xiaomi` → [xiaomi](https://i02.appmifile.com/i18n/scm/favicon.png)、家族 `xiaomi/mimo` → [mimo](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/xiaomimimo.svg)、家族 `xiaomi/mimo-asr` → [mimo](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/xiaomimimo.svg)、家族 `xiaomi/mimo-flash` → [mimo](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/xiaomimimo.svg)、家族 `xiaomi/mimo-omni` → [mimo](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/xiaomimimo.svg)、家族 `xiaomi/mimo-pro` → [mimo](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/xiaomimimo.svg)、家族 `xiaomi/mimo-tts` → [mimo](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/xiaomimimo.svg)。以下保留早期核查记录。
- 官网：https://www.mi.com/；身份依据：https://mimo.xiaomi.com/。
- 机构 Logo：缺失。官方 MiMo 站已核实独立 MiMo 品牌，Simple Icons 小米及 Lobe XiaomiMiMo 均有对应标志；但 MiMo 服务协议 6.3 明确要求小米品牌标识使用前获得书面同意，公开素材授权待核实，不通过第三方镜像规避。https://mimo.xiaomi.com/legal/service-agreement
- 家族 `mimo`, `mimo-asr`, `mimo-flash`, `mimo-omni`, `mimo-pro`, `mimo-tts`：无已核实独立 Logo；按可用机构标志回退。MiMo 官方项目识别明确；独立品牌素材暂缺书面许可。；依据：https://mimo.xiaomi.com/legal/service-agreement。
- 家族 `xiaomi-ocr`：无已核实独立 Logo；按可用机构标志回退。未找到 Xiaomi OCR 独立授权品牌标识，不套用 MiMo。；依据：https://www.mi.com/。

<a id="audit-zhipuai"></a>

## `zhipuai` (30 个版本)
- 官网：https://www.zhipuai.cn/en；身份依据：https://huggingface.co/zai-org。
- 机构 Logo：`zhipuai`。公司 Z.ai 现行品牌已收集；官方 GLM-V、CogView、CogVideoX、Open-AutoGLM 独立图形已经官方仓库核实，普通 GLM 家族使用机构标识，不拿旧 ChatGLM 产品图标泛化所有模型。
- 家族 `autoglm`：`autoglm`。Open-AutoGLM 官方项目及模型共享独立图形。；依据：https://github.com/zai-org/Open-AutoGLM。
- 家族 `cogvideox`：`cogvideo`。CogVideoX 官方仓库核实独立图形。；依据：https://github.com/zai-org/CogVideo。
- 家族 `cogview`：`cogview`。CogView4 官方仓库核实独立图形。；依据：https://github.com/zai-org/CogView4。
- 家族 `glm`：无已核实独立 Logo；按可用机构标志回退。GLM 官方仓库顶图为 Z.ai 公司标识；不新增重复品牌文件。；依据：https://github.com/zai-org/GLM-4.5。
- 家族 `glm-air`：无已核实独立 Logo；按可用机构标志回退。GLM 的 Air 型号，未确认独立图形。；依据：https://huggingface.co/zai-org。
- 家族 `glm-asr`：无已核实独立 Logo；按可用机构标志回退。官方 GLM-ASR 仓库已核查，未确认独立品牌图形。；依据：https://github.com/zai-org/GLM-ASR。
- 家族 `glm-embedding`：无已核实独立 Logo；按可用机构标志回退。GLM 嵌入系列未核实独立图形。；依据：https://huggingface.co/zai-org。
- 家族 `glm-flash`：无已核实独立 Logo；按可用机构标志回退。GLM 的 Flash 型号，未确认独立图形。；依据：https://huggingface.co/zai-org。
- 家族 `glm-flash-legal`：无已核实独立 Logo；按可用机构标志回退。GLM Flash 法律版本，未确认独立图形。；依据：https://huggingface.co/zai-org。
- 家族 `glm-image`：无已核实独立 Logo；按可用机构标志回退。官方 GLM-Image 仓库已核查，未确认独立品牌图形。；依据：https://github.com/zai-org/GLM-Image。
- 家族 `glm-ocr`：无已核实独立 Logo；按可用机构标志回退。官方 GLM-OCR 仓库已核查，未确认独立品牌图形。；依据：https://github.com/zai-org/GLM-OCR。
- 家族 `glm-tts`：无已核实独立 Logo；按可用机构标志回退。官方 GLM-TTS 仓库已核查，未确认独立品牌图形。；依据：https://github.com/zai-org/GLM-TTS。
- 家族 `glm-turbo`：无已核实独立 Logo；按可用机构标志回退。GLM 的 Turbo 型号，未确认独立图形。；依据：https://huggingface.co/zai-org。
- 家族 `glmv`, `glmv-flash`, `glmv-turbo`：`glm-v`。官方 GLM-V 仓库核实同一模型品牌图形。；依据：https://github.com/zai-org/GLM-V。

## 二次补齐核验（2026-12-25）

用户提供的 [model-atlas-logo](https://github.com/chenlongapps/model-atlas-logo/tree/eb982131836cbe723cd17dcc78aab23f8917c480) 仓库只有 ModelAtlas 自有应用图标、字标与设计参考，默认分支以外未发现其他分支或 Tag；没有可用于第三方模型机构的品牌素材。不能将 ModelAtlas 自身 Logo 当成模型 Logo。Cohere 新闻中心提供的实际媒体包已下载核验，含当前官方 RGB/单色 SVG 和 PNG，但归档无许可说明，尚不能确认独立资源库再分发范围。DeepSeek 官方 Harness 品牌使用讨论 #2309 尚未获官方答复。Mistral-common 官方源码内为旧版标识，不能替代新版品牌；Vibe 是独立开发工具。MiniMax Code 公开授权清单仅包括其产品字标及相关文档，不等于模型机构标记授权。其余明确禁止或仍未确认授权的资源继续保持缺失，未采用服务商标识或其他模型的图形。

## 授权规则复核补充（2026-12-25）

- Cohere 明确在 Terms of Use §9 要求对官网/Solution 内 Logo 使用获明示书面同意；媒体包没有补充授权文本，保留 Aya 已核实项目 Logo，其余暂缺。
- Apodex 消费者条款、Moondream 条款 §6.4、Resemble 官方服务条款及媒体条款、Substrate AI 官网 Legal notice §2 均明确限制相关内容或 Logo 的使用/再分发，继续排除。
- Inworld 官网品牌指南要求媒体、合作伙伴、活动场景以外先咨询；非媒体通用资源再分发仍不提交。
- Mistral 品牌页面面向伙伴及协作者提供原始图形；独立资料库授权未明确，按新规则标记 UNCONFIRMED，不声称获得许可；其商业客户协议 §14.4 对合同双方公开使用有审批要求。
- AI Singapore 站点通用条款保留 IP；其学生推广计划中的批准条款适用于该计划，不提供目录分发授权。本库原样收录官方机构图标，状态为未确认。
- OpenAI、Anthropic、Google/Gemini、Alibaba/Qwen、Meta、NVIDIA、Microsoft、MiniMax、DeepSeek 等上文已有适用明确约束的品牌保留现状，不能用第三方图标库绕行；未知或个人账号不伪造标识。

## 家族映射策略审计与复用修复（2026-12-26）

本次只调整映射与统计口径，未新增、删除、移动或复制任何 Logo 图片文件（资源 ID 仍为 463 个，默认 SVG 396、PNG 67、含变体 486 个文件；主分类仍为模型 56、机构与供应商 393、Benchmark 14）。未修改任何模型 `family` 字段、模型资料、Benchmark 数据或 Android 仓库。

### 映射策略与口径变更

- 模型展示优先级保持 `[models]` → `[families]` → `[labs]`；构建新增家族级解析结果 `families`、原始家族表 `family_overrides`、逐家族追溯 `family_details` 与六指标 `family_stats`，并把 `missing.families` 修正为“真正缺失家族”。品牌复用与机构回退不再被记为缺失。
- 跨目录引用继续允许且被明确测试：`deepseek/deepseek` 等 5 个 DeepSeek 家族通过 `[labs].deepseek = "deepseek"` 引用 `logos/organizations/deepseek.svg`（家族状态为机构 Logo 回退、Logo 为 `deepseek`，不是缺失）；`thenlper/gte` 通过 `[families]` 显式引用 `organizations/damo.png`。资源物理目录与 `category` 不变，旧扁平 URL `logos/{id}.svg|png` 兼容别名不变。

### 本次家族映射变更及身份核验依据

新增 `[families]`（4 条）：

| 家族 | 目标 Logo（物理路径） | 家族内模型 | 身份核验依据 |
|---|---|---|---|
| `google/nano-banana` | `gemini`（`models/gemini.svg`） | `gemini-2.5-flash-image`、`gemini-3.1-flash-image`、`gemini-3.1-flash-image-preview`、`gemini-nano-banana-2.1`、`gemini-nano-banana-3` | Google 官方 Gemini 图像生成文档与模型页将 Nano Banana / Nano Banana 2 / Gemini Nano Banana 3 归为 Gemini 图像模型，官方 API 型号均以 `gemini-` 开头（`https://ai.google.dev/gemini-api/docs/image-generation`、`https://ai.google.dev/gemini-api/docs/models/gemini-2.5-flash-image`、`https://ai.google.dev/gemini-api/docs/models/gemini-nano-banana-3`，各模型 TOML 注释来源 URL）。原先回退 Google 企业图标，现复用 Gemini 模型品牌图标（品牌复用）。 |
| `google/nano-banana-pro` | `gemini`（`models/gemini.svg`） | `gemini-3-pro-image`、`gemini-3-pro-image-preview` | 官方型号 `gemini-3-pro-image` 即 Gemini 3 Pro Image（Nano Banana Pro），见 `https://ai.google.dev/gemini-api/docs/image-generation` 及模型 TOML 注释来源。复用 Gemini 品牌 Logo。 |
| `google/nano-banana-lite` | `gemini`（`models/gemini.svg`） | `gemini-3.1-flash-lite-image` | 官方型号 `gemini-3.1-flash-lite-image`（Nano Banana 2 Lite）见 `https://ai.google.dev/gemini-api/docs/models/gemini-3.1-flash-lite-image`。复用 Gemini 品牌 Logo。 |
| `thenlper/gte` | `damo`（`organizations/damo.png`） | `gte-base`、`gte-large` | 两张模型卡明确训练机构为 Alibaba DAMO Academy，`thenlper` 为上传账号而非独立机构（`https://huggingface.co/thenlper/gte-base`、`https://huggingface.co/thenlper/gte-large`）。原两条 `[models]` 覆盖与该家族完全等价，收敛为一条家族映射；模型最终 Logo 不变（`damo`），机构回退状态不变，映射层级由 `models` 变为 `families`。 |

删除 `[families]`（1 条）：

- `"alibaba/qwen-decision" = "qwen"`：本地 `family` 字段虽为 `qwen-decision`，但官方文档标题与 API 型号仅为 `decision-model`（预览快照 `decision-model-preview-2026-09-24`），Model Studio 模型选择页把「决策模型 decision-model」单列在 Qwen 文本/视觉模型之外，页面与模型卡均未声明 Qwen 品牌（`https://help.aliyun.com/en/model-studio/decision-model-preview`、`https://www.alibabacloud.com/help/tc/model-studio/models`、`https://docs.bailian.console.aliyun.com/en/model-studio/decision-model-tuning-guide`）。按“不按名称/本地字段推断品牌”删除该映射，家族回退到 `[labs].alibaba`（`alibaba` 图标，机构回退），模型展示仍为非空 Logo，不再误挂 Qwen 图标。不修改模型 TOML 的 `family` 字段。

修改 `[families]`：0 条。`[labs]` 映射：0 条变更。

新增 `[models]`（3 条，均为精确到型号的证据）：

- `"bytedance-seed/doubao-embedding-vision" = "doubao"`：官方 Ark 模型卡标题为 `Doubao-embedding-vision`（`https://ark.volcengine.com/models/doubao-embedding-vision.md`，见模型 TOML 第 1–5 行注释），此前误显示 ByteDance Seed 机构图标。同步把 `doubao` 资源 `notes` 中适用范围文字补充 `Doubao-embedding-vision` 及对应 URL（权利分级 `unconfirmed` 不变）。
- `"mistral/mistral-large-latest" = "mistral-large-4"`：该模型 TOML `weights` 为 `https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B`，与已映射到 `mistral-large-4` 的 `mistral-large-4`、`mistral-large-4-1t-a52b` 权重仓库完全相同；官网品牌页对应图标标注 `Mistral Large 4`（`https://mistral.ai/brand/`）。
- `"mistral/mistral-small-latest" = "mistral-small-4"`：该模型 TOML `weights` 为 `https://huggingface.co/mistralai/Mistral-Small-4-119B-2603`，与已映射到 `mistral-small-4` 的 `mistral-small-2603` 权重仓库完全相同；官网品牌页对应图标标注 `Mistral Small 4`（`https://mistral.ai/brand/`）。

删除 `[models]`（2 条）：`thenlper/gte-base`、`thenlper/gte-large`（由上方新增的 `[families]["thenlper/gte"]` 等价替代，减少按版本重复维护）。修改 `[models]` 目标值：0 条。

### 经复核但明确不做的映射（防误映射记录）

- `deepgram/deepgram-nova`（如 `deepgram/nova-3`）不复用 `nova`：`nova` 素材来自 Models.dev Amazon Nova 服务商图标，而 Deepgram Nova 是 Deepgram 自研语音识别模型，属同名不同企品牌；保持 Deepgram 机构回退。
- `google/veo*`、`google/lyria*`、`google/genie`、`google/google-text-embedding` 不映射 `gemini`：它们只是托管在 Gemini API / Gemini Enterprise 文档站下（或 `text-embedding-*` 旧嵌入型号），本身型号为 Veo、Lyria、Genie、Text Embedding，非 Gemini 品牌；继续用 Google 机构回退。
- `aisingapore/sea-lion`（Gemma-SEA-LION）、`baai/bge`（BGE-multilingual-Gemma2）不映射 `gemma`；`deepseek/deepseek-r` 中 Qwen3 蒸馏型号（如 `deepseek-r1-0528-qwen3-8b`）和 `literal-labs/whittle`（Qwen3.5 基座）不映射 `qwen`：基座权重不等于模型品牌（其中 `deepseek-r` 已用 DeepSeek 标识）。
- `inclusionai/ming-image` 不映射 `ling`：文档位于 `developer.ant-ling.com` 只说明 API 托管/平台关系，模型本身品牌为 Ming Image，未见 Ling 模型品牌标识声明；继续 inclusionAI 机构回退。
- `bytedance-seed` 其余 `seed*` / `seedance*` / `seedream*` 家族不整体映射 `doubao`：仅已有明确 `doubao-seed-*` Ark 型号注释的 8 个版本及上述 Doubao Embedding 保持 `[models]` 精确覆盖；家族其余版本（含 `seed-oss` 等开源权重系列）回退 ByteDance Seed 机构 Logo，部分家族标记 `mixed` 并可在 `family_details.model_overrides` 追溯。
- `mistral` 品牌页（`https://mistral.ai/brand/`）逐图标核实：`Ministral 3 (3B)`、`Mistral 5 Nano`、`Mistral 5 Flash`、`Mistral Large 3`、`Mistral Large 4`、`Mistral Medium 3`、`Mistral Small 4`、`OCR 4.1`、`Devstral 2`、`Magistral Medium` 等图标均按精确型号命名。因此不把 `devstral-2` 图标扩到 Devstral Small 2、不把 `ministral-3-3b` 扩到全部 Ministral 3 型号、不把 `mistral-large-3/4` 或 `mistral-medium-3` 扩到整个 Large/Medium 家族；未命中精确型号的成员继续 Mistral 像素猫机构 Logo 回退。`magistral-medium-latest` 虽权重仓库为 Mistral-Medium-3.5（基座关系），但型号为 Magistral Medium，保持其既有 `magistral-medium` 家族图标。
- `tether/visionpsy` → `qvac` 与 `sensenova/sensenova-flash` → `sensenova` 保留原映射，但不再计为“独立家族 Logo”：前者 notes 明确为 QVAC 发布品牌图标而非 VisionPsy 独立商标，后者为 SenseNova 模型品牌标识用于其子系列，两者均归入“品牌 Logo 复用”。同理 `qwen`（28 个家族共享）、`claude`、`gemini`、`grok`、`nova`、`mimo`、`klingai` 等多家族共享品牌图标全部计入“品牌 Logo 复用”而非独立标识。
- `meta/llama*`（`llama`、`llama-guard`、`llama-prompt-guard`）维持 Meta 机构 Logo 回退：历史核验确认 Meta 官方资料使用 Meta 标识加 Llama 文字、未找到可确认的独立 Llama 图形文件，本次按范围约定不做大规模重新收集。家族显示 Meta Logo，状态为机构回退，不计缺失。

### 需要人工确认的事项

1. 16 个真正缺失家族（共 18 个模型，与 `missing.models` 完全一致）：`gryphe/mythomax`、`hexgrad/kokoro`、`intfloat/e5-base`、`intfloat/e5-large`、`intfloat/e5-multilingual`、`jaredpalmer/kev`、`lykon/dreamshaper`、`mancer/weaver`、`sao10k/euryale`、`sao10k/lunaris`、`thedrummer/cydonia`、`thedrummer/skyfall`、`thedrummer/unslopnemo`、`undi95/remm`、`whereisai/uae`、`xiaofengalg/mechvl`。多为个人/小团队发布账号下的微调模型，其发布机构也无已核实机构 Logo；按规范不采集个人头像顶替。若后续要补，需确认是否存在非个人头像的官方项目/机构标识。
2. `meta/llama*` 是否后续单独收录经授权的 Llama 品牌图形：当前依官方资料用 Meta 标识回退，若后续确认 Llama 独立图形及权利分级可再补模型品牌映射。
3. 非 Qwen 品牌的 Alibaba 子系列（`alibaba/gte`、`alibaba/tongyi-embedding-vision*`、`alibaba/z-image-turbo` 以及移除误映射后的 `alibaba/qwen-decision`）目前按 `[labs].alibaba` 回退到阿里巴巴集团图标：虽属机构回退而非缺失，但集团企业图标较泛，若后续核实通义/DAMO 或对应子品牌的合规图标，可替换为更精确的品牌或研发机构标识。
4. `google/veo*`、`google/lyria*` 与 `inclusionai/lingsante`（LingSante 医疗子品牌，`inclusionAI/LingSante-3.1-air-VL` 为 Ling 微调衍生）：当前分别回退 Google、inclusionAI 机构图标；是否复用 Ling 品牌或补独立标识需品牌方进一步确认。
5. Mistral 品牌页新出现的其他型号像素图标（如 `Crashstral`、`Leanstral`、`Timestral`、`Clipstral`、`Mistral Moderation 2`）本次未新增素材；若模型库后续加入对应型号，可按 `mistral.ai/brand/` 精确标签新增到 `logos/models/` 并做精确 `[models]` 或单型号家族映射。

以上历史核验条目中的“按可用机构标志回退”在新口径下均计为机构 Logo 回退（可用），不再视为缺失；历史段落保留原始上下文，当前映射以 `logos/logos.toml` 和上方自动生成表为准。

## Benchmark 定义恢复与机构回退（2026-12-31）

本轮按[定义与来源清单](benchmark-maintenance.md)复用既有资产。Terminal-Bench 与其 Science 项目分别复用各自标识。Artificial Analysis、Vals AI 等按具体评测的维护方回退，Anthropic 自建任务按报告中的机构归属回退。未因厂商转载第三方成绩而改用厂商标识。未新增或修改图片，沿用 logos.toml 中各资源原有的来源与授权标记。

## Benchmark Logo 全量核验（2026-12-31）

范围：基于提交 `ad061ce` 中全部 186 个 Benchmark 定义，逐项目核实正式发布方、独立品牌和版本之间的关系；缺失或回退项均复查官方项目网站、代码仓库、数据卡、论文或品牌资源中的其他来源。权利分类只是记录，不等同获得再分发授权。不同定义共享同一文件，未通过第三方页面展示关系或作者任职关系推断主办方。

### 统计口径与结果

独立项目标识按一项代表性主定义计数，同一品牌的其他版本、子集或指标归入系列复用；仅有上一层系列标识的子项目仍归系列复用，不计为独立标识。主办机构/评测平台均回退，和直接项目品牌计数严格互斥。本文上方自动生成的「评测独立标识」沿用原脚本的直接映射口径（含系列复用），因此 58 是项目/系列直接映射总数，不是 58 个独立专属图标。

| 指标 | 修改前 | 修改后 | 变化 |
|---|---:|---:|---:|
| Benchmark 总数 | 186 | 186 | 0 |
| 独立项目标识 | 4 | 21 | +17 |
| 系列复用 | 17 | 37 | +20 |
| 平台／机构回退 | 87 | 121 | +34 |
| 缺失 | 78 | 7 | -71 |
| 独立项目覆盖率 | 2.15% | 11.29% | +9.14 个百分点 |
| 项目/系列直接覆盖率 | 11.29% | 31.18% | +19.89 个百分点 |
| 最终可用率 | 58.06% | 96.24% | +38.17 个百分点 |

- 新增 36 个资源 ID（13 个 SVG、23 个 PNG 默认文件，另有 2 个官方 SVG 深色变体）；新增 71 个可用映射，修正 6 个已有映射；最终 179 个定义可用，共引用 57 个不同 Logo ID。新增权利状态：clear 1、unconfirmed 30、restricted 5。

- 6 项纠正：BenchCAD 由错误计为主办方回退改为项目直接品牌；HLE-Diamond 使用官方网站新找到的专属蓝钻标志；CritPt Hard 两条及 OpenRCA 由平台／机构回退改为项目品牌；Terminal-Bench Hard 改为真实 Terminal-Bench 系列标识。

- 现有 Aider（AI 辅助重建）、OSWorld 和 Terminal-Bench（旧的官方 PNG 描摹）已对照官方原图；尚未找到同图案的官方原生 SVG，原标识与官方像素图案一致，保留已发布 SVG 路径及稳定 ID，未新增人工描摹。原始 PNG 可复核：[Aider](https://aider.chat/assets/icons/apple-touch-icon.png)、[OSWorld](https://osworld-v2.xlang.ai/static/images/favicon.png)、[Terminal-Bench](https://www.tbench.ai/fav.png)。小尺寸 CRT 像素、细线或长字标是原品牌设计；没有用错误品牌、推测标志或自行重绘来改善清晰度。

- 原始 PNG 保留官方比例、像素和底板；部分官方资源（ARC Prize、CritPt、LongBench、MAA AMC）是文字标识或狭长图形，在 24px 容器内不适合单独读文字；保留原版，客户端应同时显示 Benchmark 名称并尊重 `preferred_background`。Sierra 品牌安全区通过留白验证。所有新增 SVG 使用已有光学规范化工具，只处理画布或无渲染影响的元数据。

### 逐定义双轮核验记录

| Benchmark ID | 修改前 | 修改后 | Logo ID／主办方 | 证据（含替代检索）及判定 |
|---|---|---|---|---|
| `aa-3d-v1` | 平台／机构回退 | 平台／机构回退 | `artificial-analysis` / `artificial-analysis` | [来源1](https://artificialanalysis.ai/articles/aa-3d) · [来源2](https://artificialanalysis.ai/evaluations/aa-3d) · [来源3](https://artificialanalysis.ai/methodology/aa-3d) · [来源4](https://artificialanalysis.ai/img/logo-icon.svg)；官网评测页、方法页/发布页（含其他官方导航项）使用共享 Artificial Analysis 品牌 /img/logo-icon.svg；未找到可确认的独立项目标志，拒绝把新闻封面/模型图标当评测标识。 |
| `aa-analystagent` | 平台／机构回退 | 平台／机构回退 | `artificial-analysis` / `artificial-analysis` | [来源1](https://artificialanalysis.ai/methodology/intelligence-benchmarking) · [来源2](https://artificialanalysis.ai/evaluations/aa-analyst-agent) · [来源3](https://artificialanalysis.ai/img/logo-icon.svg)；官网评测页、方法页/发布页（含其他官方导航项）使用共享 Artificial Analysis 品牌 /img/logo-icon.svg；未找到可确认的独立项目标志，拒绝把新闻封面/模型图标当评测标识。 |
| `aa-briefcase-v1.1` | 平台／机构回退 | 平台／机构回退 | `artificial-analysis` / `artificial-analysis` | [来源1](https://artificialanalysis.ai/evaluations/aa-briefcase) · [来源2](https://artificialanalysis.ai/articles/aa-briefcase) · [来源3](https://artificialanalysis.ai/img/logo-icon.svg)；官网评测页、方法页/发布页（含其他官方导航项）使用共享 Artificial Analysis 品牌 /img/logo-icon.svg；未找到可确认的独立项目标志，拒绝把新闻封面/模型图标当评测标识。 |
| `aa-briefcase-v1.1-rubric` | 平台／机构回退 | 平台／机构回退 | `artificial-analysis` / `artificial-analysis` | [来源1](https://artificialanalysis.ai/evaluations/aa-briefcase) · [来源2](https://artificialanalysis.ai/articles/aa-briefcase) · [来源3](https://artificialanalysis.ai/img/logo-icon.svg)；官网评测页、方法页/发布页（含其他官方导航项）使用共享 Artificial Analysis 品牌 /img/logo-icon.svg；未找到可确认的独立项目标志，拒绝把新闻封面/模型图标当评测标识。 |
| `aa-coding-agent-index-v1.1` | 平台／机构回退 | 平台／机构回退 | `artificial-analysis` / `artificial-analysis` | [来源1](https://artificialanalysis.ai/methodology/coding-agents-benchmarking) · [来源2](https://artificialanalysis.ai/agents/coding-agents) · [来源3](https://artificialanalysis.ai/img/logo-icon.svg)；官网评测页、方法页/发布页（含其他官方导航项）使用共享 Artificial Analysis 品牌 /img/logo-icon.svg；未找到可确认的独立项目标志，拒绝把新闻封面/模型图标当评测标识。 |
| `aa-coding-agent-index-v1.4` | 平台／机构回退 | 平台／机构回退 | `artificial-analysis` / `artificial-analysis` | [来源1](https://artificialanalysis.ai/methodology/coding-agents-benchmarking) · [来源2](https://artificialanalysis.ai/agents/coding-agents) · [来源3](https://artificialanalysis.ai/img/logo-icon.svg)；官网评测页、方法页/发布页（含其他官方导航项）使用共享 Artificial Analysis 品牌 /img/logo-icon.svg；未找到可确认的独立项目标志，拒绝把新闻封面/模型图标当评测标识。 |
| `aa-coding-agent-index-v2.0` | 平台／机构回退 | 平台／机构回退 | `artificial-analysis` / `artificial-analysis` | [来源1](https://artificialanalysis.ai/methodology/coding-agents-benchmarking) · [来源2](https://artificialanalysis.ai/agents/coding-agents) · [来源3](https://artificialanalysis.ai/img/logo-icon.svg)；官网评测页、方法页/发布页（含其他官方导航项）使用共享 Artificial Analysis 品牌 /img/logo-icon.svg；未找到可确认的独立项目标志，拒绝把新闻封面/模型图标当评测标识。 |
| `aa-coding-agent-index-v2.1` | 平台／机构回退 | 平台／机构回退 | `artificial-analysis` / `artificial-analysis` | [来源1](https://artificialanalysis.ai/agents/coding-agents) · [来源2](https://artificialanalysis.ai/methodology/coding-agents-benchmarking) · [来源3](https://artificialanalysis.ai/img/logo-icon.svg)；官网评测页、方法页/发布页（含其他官方导航项）使用共享 Artificial Analysis 品牌 /img/logo-icon.svg；未找到可确认的独立项目标志，拒绝把新闻封面/模型图标当评测标识。 |
| `aa-coding-index` | 平台／机构回退 | 平台／机构回退 | `artificial-analysis` / `artificial-analysis` | [来源1](https://artificialanalysis.ai/articles/north-mini-code-cohere-s-small-coding-focused-moe-model) · [来源2](https://artificialanalysis.ai/agents/coding-agents) · [来源3](https://artificialanalysis.ai/methodology/coding-agents-benchmarking) · [来源4](https://artificialanalysis.ai/img/logo-icon.svg)；官网评测页、方法页/发布页（含其他官方导航项）使用共享 Artificial Analysis 品牌 /img/logo-icon.svg；未找到可确认的独立项目标志，拒绝把新闻封面/模型图标当评测标识。 |
| `aa-lcr-v1.1` | 平台／机构回退 | 平台／机构回退 | `artificial-analysis` / `artificial-analysis` | [来源1](https://huggingface.co/datasets/ArtificialAnalysis/AA-LCR) · [来源2](https://artificialanalysis.ai/articles/announcing-aa-lcr) · [来源3](https://artificialanalysis.ai/img/logo-icon.svg)；官网评测页、方法页/发布页（含其他官方导航项）使用共享 Artificial Analysis 品牌 /img/logo-icon.svg；未找到可确认的独立项目标志，拒绝把新闻封面/模型图标当评测标识。 |
| `aa-omniscience-v1.1` | 平台／机构回退 | 平台／机构回退 | `artificial-analysis` / `artificial-analysis` | [来源1](https://artificialanalysis.ai/evaluations/omniscience) · [来源2](https://artificialanalysis.ai/methodology/intelligence-benchmarking) · [来源3](https://artificialanalysis.ai/img/logo-icon.svg)；官网评测页、方法页/发布页（含其他官方导航项）使用共享 Artificial Analysis 品牌 /img/logo-icon.svg；未找到可确认的独立项目标志，拒绝把新闻封面/模型图标当评测标识。 |
| `aa-omniscience-v1.1-accuracy` | 平台／机构回退 | 平台／机构回退 | `artificial-analysis` / `artificial-analysis` | [来源1](https://artificialanalysis.ai/evaluations/omniscience) · [来源2](https://artificialanalysis.ai/methodology/intelligence-benchmarking) · [来源3](https://artificialanalysis.ai/img/logo-icon.svg)；官网评测页、方法页/发布页（含其他官方导航项）使用共享 Artificial Analysis 品牌 /img/logo-icon.svg；未找到可确认的独立项目标志，拒绝把新闻封面/模型图标当评测标识。 |
| `aa-omniscience-v1.1-hallucination` | 平台／机构回退 | 平台／机构回退 | `artificial-analysis` / `artificial-analysis` | [来源1](https://artificialanalysis.ai/evaluations/omniscience) · [来源2](https://artificialanalysis.ai/methodology/intelligence-benchmarking) · [来源3](https://artificialanalysis.ai/img/logo-icon.svg)；官网评测页、方法页/发布页（含其他官方导航项）使用共享 Artificial Analysis 品牌 /img/logo-icon.svg；未找到可确认的独立项目标志，拒绝把新闻封面/模型图标当评测标识。 |
| `agents-last-exam-v1.1` | 缺失 | 独立项目标识 | `agents-last-exam` | [来源1](https://agents-last-exam.org/leaderboard) · [来源2](https://agents-last-exam.org/) · [来源3](https://github.com/rdi-berkeley/agents-last-exam) · [来源4](https://agents-last-exam.org/media/brand/agenthle-logo.jpg)；官方首页导航 alt 明确 Agents’ Last Exam logo（800×801 PNG）；同一项目的分数/通过率复用同一标识。 |
| `agents-last-exam-v1.1-pass` | 缺失 | 系列复用 | `agents-last-exam` | [来源1](https://agents-last-exam.org/leaderboard) · [来源2](https://agents-last-exam.org/) · [来源3](https://github.com/rdi-berkeley/agents-last-exam) · [来源4](https://agents-last-exam.org/media/brand/agenthle-logo.jpg)；官方首页导航 alt 明确 Agents’ Last Exam logo（800×801 PNG）；同一项目的分数/通过率复用同一标识。 |
| `aider-polyglot` | 平台／机构回退 | 平台／机构回退 | `aider` / `aider` | [来源1](https://aider.chat/docs/leaderboards/) · [来源2](https://github.com/Aider-AI/aider/blob/5dc9490bb35f9729ef2c95d00a19ccd30c26339c/aider/website/assets/icons/apple-touch-icon.png)；只有 Aider 评测工具/平台标志，保持回退。页面原始 Apple Touch PNG 为 CRT 像素风；有原生 PNG 可替换 AI 重绘 SVG，但需 URL 兼容决策。 |
| `aime-2024-cons64` | 缺失 | 平台／机构回退 | `maa-amc` / `maa-amc` | [来源1](https://arxiv.org/pdf/2501.12948v2#page=61) · [来源2](https://maa.org/student-programs/amc/) · [来源3](https://maa.org/amcreg/) · [来源4](https://maa.edvistas.com/datamate/studentlogin.aspx) · [来源5](https://portal.maa.org/Competitions/s/login/) · [来源6](https://maa.edvistas.com/eviAppFiles/evicore/districtlogos/982v13.png)；MAA AMC 竞赛主办方明确 AIME 是邀请赛；独立 AIME 图标未找到，保持主办方回退。官方旧素材库521、主站403，官方参赛者平台提供原始 AMC 签名；不采用参赛AI模型、答案集或评测第三方标志。 |
| `aime-2024-pass1` | 缺失 | 平台／机构回退 | `maa-amc` / `maa-amc` | [来源1](https://arxiv.org/pdf/2501.12948v2#page=41) · [来源2](https://maa.org/student-programs/amc/) · [来源3](https://maa.org/amcreg/) · [来源4](https://maa.edvistas.com/datamate/studentlogin.aspx) · [来源5](https://portal.maa.org/Competitions/s/login/) · [来源6](https://maa.edvistas.com/eviAppFiles/evicore/districtlogos/982v13.png)；MAA AMC 竞赛主办方明确 AIME 是邀请赛；独立 AIME 图标未找到，保持主办方回退。官方旧素材库521、主站403，官方参赛者平台提供原始 AMC 签名；不采用参赛AI模型、答案集或评测第三方标志。 |
| `aime-2025` | 缺失 | 平台／机构回退 | `maa-amc` / `maa-amc` | [来源1](https://math-ai-org.github.io/aime25/) · [来源2](https://maa.org/student-programs/amc/) · [来源3](https://maa.org/amcreg/) · [来源4](https://maa.edvistas.com/datamate/studentlogin.aspx) · [来源5](https://portal.maa.org/Competitions/s/login/) · [来源6](https://maa.edvistas.com/eviAppFiles/evicore/districtlogos/982v13.png)；MAA AMC 竞赛主办方明确 AIME 是邀请赛；独立 AIME 图标未找到，保持主办方回退。官方旧素材库521、主站403，官方参赛者平台提供原始 AMC 签名；不采用参赛AI模型、答案集或评测第三方标志。 |
| `aime-2026` | 缺失 | 平台／机构回退 | `maa-amc` / `maa-amc` | [来源1](https://huggingface.co/meta-models/Muse-Glimmer-30B) · [来源2](https://maa.org/student-programs/amc/) · [来源3](https://maa.org/amcreg/) · [来源4](https://maa.edvistas.com/datamate/studentlogin.aspx) · [来源5](https://portal.maa.org/Competitions/s/login/) · [来源6](https://maa.edvistas.com/eviAppFiles/evicore/districtlogos/982v13.png)；MAA AMC 竞赛主办方明确 AIME 是邀请赛；独立 AIME 图标未找到，保持主办方回退。官方旧素材库521、主站403，官方参赛者平台提供原始 AMC 签名；不采用参赛AI模型、答案集或评测第三方标志。 |
| `aime-2026-avg16` | 缺失 | 平台／机构回退 | `maa-amc` / `maa-amc` | [来源1](https://huggingface.co/openpangu/openPangu-2.0-Flash) · [来源2](https://maa.org/student-programs/amc/) · [来源3](https://maa.org/amcreg/) · [来源4](https://maa.edvistas.com/datamate/studentlogin.aspx) · [来源5](https://portal.maa.org/Competitions/s/login/) · [来源6](https://maa.edvistas.com/eviAppFiles/evicore/districtlogos/982v13.png)；MAA AMC 竞赛主办方明确 AIME 是邀请赛；独立 AIME 图标未找到，保持主办方回退。官方旧素材库521、主站403，官方参赛者平台提供原始 AMC 签名；不采用参赛AI模型、答案集或评测第三方标志。 |
| `alpacaeval-v2` | 缺失 | 系列复用 | `alpacaeval` | [来源1](https://github.com/tatsu-lab/alpaca_eval) · [来源2](https://tatsu-lab.github.io/alpaca_eval/) · [来源3](https://github.com/tatsu-lab/alpaca_eval/blob/main/docs/AlpacaFarm_small.png) · [来源4](https://raw.githubusercontent.com/tatsu-lab/alpaca_eval/main/docs/AlpacaFarm_small.png)；官方 AlpacaEval 页 favicon 和标题图片均为 AlpacaFarm_small.png，实为同系列 AlpacaFarm 项目品牌复用；非独立单版评测图标。 |
| `androidworld` | 平台／机构回退 | 平台／机构回退 | `google` / `google` | [来源1](https://github.com/google-research/android_world) · [来源2](https://google-research.github.io/android_world/) · [来源3](https://arxiv.org/abs/2405.14573) · [来源4](https://www.gstatic.com/images/branding/productlogos/googleg/v6/24px.svg)；项目站点无专属 Logo；论文与 repo 确认 Google Research/Google DeepMind，维持机构 Logo（非 Android 产品标志）。 |
| `anthropic-organic-chemistry` | 平台／机构回退 | 平台／机构回退 | `anthropic` / `anthropic` | [来源1](https://www.anthropic.com/claude-opus-4-6-system-card#page=46) · [来源2](https://www-cdn.anthropic.com/14e4fb01875d2a69f646fa5e574dea2b1c0ff7b5.pdf#page=46) · [来源3](https://assets.claude.com/14e4fb01875d2a69f646fa5e574dea2b1c0ff7b5.pdf#page=46) · [来源4](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/anthropic.svg)；官方 system card 将三项作为 Anthropic 自制评测，并无单独项目站点/标识，保留研发方回退，不采用通用化学/生物图像。 |
| `anthropic-phylogenetics` | 平台／机构回退 | 平台／机构回退 | `anthropic` / `anthropic` | [来源1](https://www.anthropic.com/claude-opus-4-6-system-card#page=46) · [来源2](https://www-cdn.anthropic.com/14e4fb01875d2a69f646fa5e574dea2b1c0ff7b5.pdf#page=46) · [来源3](https://assets.claude.com/14e4fb01875d2a69f646fa5e574dea2b1c0ff7b5.pdf#page=46) · [来源4](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/anthropic.svg)；官方 system card 将三项作为 Anthropic 自制评测，并无单独项目站点/标识，保留研发方回退，不采用通用化学/生物图像。 |
| `anthropic-structural-biology` | 平台／机构回退 | 平台／机构回退 | `anthropic` / `anthropic` | [来源1](https://www.anthropic.com/claude-opus-4-6-system-card#page=46) · [来源2](https://www-cdn.anthropic.com/14e4fb01875d2a69f646fa5e574dea2b1c0ff7b5.pdf#page=46) · [来源3](https://assets.claude.com/14e4fb01875d2a69f646fa5e574dea2b1c0ff7b5.pdf#page=46) · [来源4](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/anthropic.svg)；官方 system card 将三项作为 Anthropic 自制评测，并无单独项目站点/标识，保留研发方回退，不采用通用化学/生物图像。 |
| `apex-agents-aa` | 平台／机构回退 | 平台／机构回退 | `artificial-analysis` / `artificial-analysis` | [来源1](https://artificialanalysis.ai/evaluations/apex-agents-aa) · [来源2](https://www.mercor.com/apex/apex-agents-leaderboard/) · [来源3](https://www.mercor.com/apex/) · [来源4](https://www.mercor.com/brand/) · [来源5](https://artificialanalysis.ai/img/logo-icon.svg)；APEX 官方榜单确认 Mercor 创建，研究其品牌包无 APEX 自有图标；AA 版本由 AA 使用 Mercor 数据子集及 Stirrup 框架评分，官方 AA 页面也显示 Mercor Logo。保持原 AA 评测版本回退，以区分 AA 评测者与 Mercor 原榜单。 |
| `apex-agents-v1.1` | 缺失 | 平台／机构回退 | `mercor` / `mercor` | [来源1](https://www.mercor.com/blog/introducing-apex-agents-1-1/) · [来源2](https://www.mercor.com/apex/apex-agents-leaderboard/) · [来源3](https://www.mercor.com/apex/) · [来源4](https://www.mercor.com/brand/) · [来源5](https://artificialanalysis.ai/evaluations/apex-agents-aa) · [来源6](https://cdn.sanity.io/files/h6s14f4z/production/4b58c545ad5154f6a69d3cf756f0d324875ff535.svg?dl=mercor-symbol-standard-indigo.svg)；APEX 官方榜单确认 Mercor 创建，研究其品牌包无 APEX 自有图标；AA 版本由 AA 使用 Mercor 数据子集及 Stirrup 框架评分，官方 AA 页面也显示 Mercor Logo。 |
| `arc-agi-1` | 缺失 | 平台／机构回退 | `arc-prize` / `arc-prize` | [来源1](https://arcprize.org/arc-agi/1) · [来源2](https://arcprize.org/) · [来源3](https://arcprize.org/brand-kit) · [来源4](https://github.com/arcprize/docs/blob/main/docs.json) · [来源5](https://arcprize.org/terms) · [来源6](https://arcprize.org/media/images/arc-prize-logo.svg)；ARC-AGI-1/2 原站同用 ARC Prize 官方标志；品牌包 Primary Logo 指向官方向量，Secret Logo 仅代表秘密数据集符号，Verified Badge 不能用于一般评测。采用主持方回退而非独立评测标识。 |
| `arc-agi-2` | 缺失 | 平台／机构回退 | `arc-prize` / `arc-prize` | [来源1](https://arcprize.org/arc-agi/2) · [来源2](https://arcprize.org/) · [来源3](https://arcprize.org/brand-kit) · [来源4](https://github.com/arcprize/docs/blob/main/docs.json) · [来源5](https://arcprize.org/terms) · [来源6](https://arcprize.org/media/images/arc-prize-logo.svg)；ARC-AGI-1/2 原站同用 ARC Prize 官方标志；品牌包 Primary Logo 指向官方向量，Secret Logo 仅代表秘密数据集符号，Verified Badge 不能用于一般评测。采用主持方回退而非独立评测标识。 |
| `artificial-analysis-intelligence-index-v4.0` | 平台／机构回退 | 平台／机构回退 | `artificial-analysis` / `artificial-analysis` | [来源1](https://artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index) · [来源2](https://artificialanalysis.ai/brand-kit/) · [来源3](https://artificialanalysis.ai/img/logo-icon.svg)；官方所有版本页面和品牌包仅使用 AA 图标，无另行 Intelligence Index 品牌；维持官方评测平台回退。 |
| `artificial-analysis-intelligence-index-v4.1` | 平台／机构回退 | 平台／机构回退 | `artificial-analysis` / `artificial-analysis` | [来源1](https://artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index) · [来源2](https://artificialanalysis.ai/brand-kit/) · [来源3](https://artificialanalysis.ai/img/logo-icon.svg)；官方所有版本页面和品牌包仅使用 AA 图标，无另行 Intelligence Index 品牌；维持官方评测平台回退。 |
| `artificial-analysis-intelligence-index-v4.1.1` | 平台／机构回退 | 平台／机构回退 | `artificial-analysis` / `artificial-analysis` | [来源1](https://artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index) · [来源2](https://artificialanalysis.ai/brand-kit/) · [来源3](https://artificialanalysis.ai/img/logo-icon.svg)；官方所有版本页面和品牌包仅使用 AA 图标，无另行 Intelligence Index 品牌；维持官方评测平台回退。 |
| `artificial-analysis-intelligence-index-v4.3` | 平台／机构回退 | 平台／机构回退 | `artificial-analysis` / `artificial-analysis` | [来源1](https://artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index) · [来源2](https://artificialanalysis.ai/brand-kit/) · [来源3](https://artificialanalysis.ai/img/logo-icon.svg)；官方所有版本页面和品牌包仅使用 AA 图标，无另行 Intelligence Index 品牌；维持官方评测平台回退。 |
| `artificial-analysis-intelligence-index-v5` | 平台／机构回退 | 平台／机构回退 | `artificial-analysis` / `artificial-analysis` | [来源1](https://artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index) · [来源2](https://artificialanalysis.ai/brand-kit/) · [来源3](https://artificialanalysis.ai/img/logo-icon.svg)；官方所有版本页面和品牌包仅使用 AA 图标，无另行 Intelligence Index 品牌；维持官方评测平台回退。 |
| `artificial-analysis-intelligence-index-v5.0` | 平台／机构回退 | 平台／机构回退 | `artificial-analysis` / `artificial-analysis` | [来源1](https://artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index) · [来源2](https://artificialanalysis.ai/brand-kit/) · [来源3](https://artificialanalysis.ai/img/logo-icon.svg)；官方所有版本页面和品牌包仅使用 AA 图标，无另行 Intelligence Index 品牌；维持官方评测平台回退。 |
| `artificial-analysis-intelligence-index-v5.0.2` | 平台／机构回退 | 平台／机构回退 | `artificial-analysis` / `artificial-analysis` | [来源1](https://artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index) · [来源2](https://artificialanalysis.ai/brand-kit/) · [来源3](https://artificialanalysis.ai/img/logo-icon.svg)；官方所有版本页面和品牌包仅使用 AA 图标，无另行 Intelligence Index 品牌；维持官方评测平台回退。 |
| `artificial-analysis-intelligence-index-v5.1.1` | 平台／机构回退 | 平台／机构回退 | `artificial-analysis` / `artificial-analysis` | [来源1](https://artificialanalysis.ai/evaluations/artificial-analysis-intelligence-index) · [来源2](https://artificialanalysis.ai/brand-kit/) · [来源3](https://artificialanalysis.ai/img/logo-icon.svg)；官方所有版本页面和品牌包仅使用 AA 图标，无另行 Intelligence Index 品牌；维持官方评测平台回退。 |
| `automationbench-aa` | 平台／机构回退 | 平台／机构回退 | `artificial-analysis` / `artificial-analysis` | [来源1](https://artificialanalysis.ai/evaluations/automationbench-aa) · [来源2](https://github.com/zapier/AutomationBench) · [来源3](https://artificialanalysis.ai/brand-kit/) · [来源4](https://artificialanalysis.ai/img/logo-icon.svg)；AA 自行运行适配版本，官网方法链接 AA 标识，导航另用 Zapier 图标；未发现专属 AutomationBench-AA 标志，现有 AA 维护平台回退合理。 |
| `automationbench-aa-v1.0.6` | 平台／机构回退 | 平台／机构回退 | `artificial-analysis` / `artificial-analysis` | [来源1](https://artificialanalysis.ai/evaluations/automationbench-aa) · [来源2](https://github.com/zapier/AutomationBench) · [来源3](https://artificialanalysis.ai/brand-kit/) · [来源4](https://artificialanalysis.ai/img/logo-icon.svg)；AA 自行运行适配版本，官网方法链接 AA 标识，导航另用 Zapier 图标；未发现专属 AutomationBench-AA 标志，现有 AA 维护平台回退合理。 |
| `automationbench-v1.0.6` | 平台／机构回退 | 平台／机构回退 | `zapier` / `zapier` | [来源1](https://github.com/zapier/AutomationBench) · [来源2](https://zapier.com/benchmarks) · [来源3](https://zapier.com/blog/introducing-automationbench/) · [来源4](https://zapier.com/)；官方代码 README、可视化器、发布博客和榜单无独立标志，Zapier 确认为发起方，补 pass1 维持同系列一致。 |
| `automationbench-v1.0.6-pass1` | 缺失 | 平台／机构回退 | `zapier` / `zapier` | [来源1](https://github.com/zapier/AutomationBench) · [来源2](https://zapier.com/benchmarks) · [来源3](https://zapier.com/blog/introducing-automationbench/) · [来源4](https://zapier.com/)；官方代码 README、可视化器、发布博客和榜单无独立标志，Zapier 确认为发起方，补 pass1 维持同系列一致。 |
| `babyvision` | 缺失 | 独立项目标识 | `babyvision` | [来源1](https://unipat.ai/benchmarks/BabyVision) · [来源2](https://github.com/UniPat-AI/BabyVision) · [来源3](https://unipat.ai/blog/BabyVision) · [来源4](https://media.unipat.ai/media/85df0574a79c25fe854a92386ec1d5489e10ea56f81ba18eab7747e53bb10004/baby_logo2.png)；官网实际主视觉机器人宝宝图标，GitHub README 另有旧版宝宝标识，采用当前站点原图。 |
| `benchcad-v2.1` | 平台／机构回退 | 独立项目标识 | `benchcad` | [来源1](https://benchcad.com/) · [来源2](https://github.com/BenchCAD/BenchCAD_webpage) · [来源3](https://benchcad.com/assets/img/favicon.svg?v=2)；现有 SVG 与官网源图内部路径、矩形、遮罩全部一致，仅 viewBox 已规范；Benchmark 项目本身标识，原来错误归为机构回退，调整为直接映射。 |
| `biomysterybench` | 平台／机构回退 | 平台／机构回退 | `anthropic` / `anthropic` | [来源1](https://www.anthropic.com/research/Evaluating-Claude-For-Bioinformatics-With-BioMysteryBench) · [来源2](https://huggingface.co/datasets/Anthropic/BioMysteryBench-full) · [来源3](https://www.vals.ai/benchmarks/biomysterybench) · [来源4](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/anthropic.svg)；Anthropic 研发并发布，Vals 仅榜单；官方发布文和数据卡无独立 Logo，保留发起方标识。 |
| `browsecomp` | 平台／机构回退 | 平台／机构回退 | `openai` / `openai` | [来源1](https://openai.com/index/browsecomp/) · [来源2](https://github.com/openai/simple-evals) · [来源3](https://arxiv.org/abs/2504.12516) · [来源4](https://assets.ctfassets.net/kftzwdyauwt9/1HZOG40P2AQ264b9J2jklX/c16adce3ceff2f2c98669a1c5e100dd9/OpenAI-logos.zip)；官方博客和代码库无独立 Logo，OpenAI 为项目开发方，保留回退。 |
| `c-eval` | 缺失 | 独立项目标识 | `c-eval` | [来源1](https://cevalbenchmark.com/) · [来源2](https://github.com/hkust-nlp/ceval) · [来源3](https://raw.githubusercontent.com/hkust-nlp/ceval/main/resources/title.png) · [来源4](https://raw.githubusercontent.com/hkust-nlp/ceval/main/resources/logo.png)；官网 HTTP 503，转向官方仓库找到 resources/logo.png 并与 README 标题相核。 |
| `c-simpleqa-correct` | 缺失 | 平台／机构回退 | `openstellar-team` / `openstellar-team` | [来源1](https://arxiv.org/abs/2411.07140) · [来源2](https://github.com/LivingFutureLab/ChineseSimpleQA) · [来源3](https://huggingface.co/datasets/OpenStellarTeam/Chinese-SimpleQA) · [来源4](https://huggingface.co/OpenStellarTeam) · [来源5](https://cdn-avatars.huggingface.co/v1/production/uploads/67323f3879aeec81e23b717f/5LteRphlFfCQf88nAPk3I.jpeg)；论文原始链接与 README 标题显示 OpenStellarTeam 行星形标记，官方数据集同组织发布；图标为团队标识，非独立 Benchmark。原项目页 404，官方仓库和组织图可核对。 |
| `chartography` | 平台／机构回退 | 平台／机构回退 | `surge-ai` / `surge-ai` | [来源1](https://surgehq.ai/benchmarks/chartography) · [来源2](https://surgehq.ai/blog/chartography) · [来源3](https://surgehq.ai/benchmarks) · [来源4](https://cdn.prod.website-files.com/68dc970bd6e945ea3fb0f426/68e340b3dfa20e2c97749a3a_Logo.svg)；官方页面使用 Surge AI Logo，独立 OG 是图表新闻插图，不当作标志。发起方 Surge AI，补 pass1 同品牌回退。 |
| `chartography-accuracy` | 平台／机构回退 | 平台／机构回退 | `surge-ai` / `surge-ai` | [来源1](https://surgehq.ai/benchmarks/chartography) · [来源2](https://surgehq.ai/blog/chartography) · [来源3](https://surgehq.ai/benchmarks) · [来源4](https://cdn.prod.website-files.com/68dc970bd6e945ea3fb0f426/68e340b3dfa20e2c97749a3a_Logo.svg)；官方页面使用 Surge AI Logo，独立 OG 是图表新闻插图，不当作标志。发起方 Surge AI，补 pass1 同品牌回退。 |
| `chartography-pass1` | 缺失 | 平台／机构回退 | `surge-ai` / `surge-ai` | [来源1](https://surgehq.ai/benchmarks/chartography) · [来源2](https://surgehq.ai/blog/chartography) · [来源3](https://surgehq.ai/benchmarks) · [来源4](https://cdn.prod.website-files.com/68dc970bd6e945ea3fb0f426/68e340b3dfa20e2c97749a3a_Logo.svg)；官方页面使用 Surge AI Logo，独立 OG 是图表新闻插图，不当作标志。发起方 Surge AI，补 pass1 同品牌回退。 |
| `charxiv-reasoning` | 缺失 | 系列复用 | `charxiv` | [来源1](https://charxiv.github.io/) · [来源2](https://princeton-nlp.github.io/CharXiv/) · [来源3](https://github.com/princeton-nlp/CharXiv) · [来源4](https://charxiv.github.io/static/images/charxiv_logo.png)；新 GitHub 页面无独立 favicon；转至原始项目页发现实际页首/Favicon 原始 503px Logo。Reasoning 两个计分定义均属于同一套件。 |
| `charxiv-reasoning-pass1` | 缺失 | 系列复用 | `charxiv` | [来源1](https://charxiv.github.io/) · [来源2](https://princeton-nlp.github.io/CharXiv/) · [来源3](https://github.com/princeton-nlp/CharXiv) · [来源4](https://charxiv.github.io/static/images/charxiv_logo.png)；新 GitHub 页面无独立 favicon；转至原始项目页发现实际页首/Favicon 原始 503px Logo。Reasoning 两个计分定义均属于同一套件。 |
| `chinese-simpleqa` | 缺失 | 平台／机构回退 | `openstellar-team` / `openstellar-team` | [来源1](https://arxiv.org/abs/2411.07140) · [来源2](https://github.com/LivingFutureLab/ChineseSimpleQA) · [来源3](https://huggingface.co/datasets/OpenStellarTeam/Chinese-SimpleQA) · [来源4](https://huggingface.co/OpenStellarTeam) · [来源5](https://cdn-avatars.huggingface.co/v1/production/uploads/67323f3879aeec81e23b717f/5LteRphlFfCQf88nAPk3I.jpeg)；论文原始链接与 README 标题显示 OpenStellarTeam 行星形标记，官方数据集同组织发布；图标为团队标识，非独立 Benchmark。原项目页 404，官方仓库和组织图可核对。 |
| `cluewsc` | 缺失 | 系列复用 | `clue-benchmark` | [来源1](https://github.com/CLUEbenchmark/CLUE) · [来源2](https://www.cluebenchmarks.com/) · [来源3](https://raw.githubusercontent.com/CLUEbenchmark/CLUE/master/resources/img/CLUEbenchmark.jpg) · [来源4](https://www.cluebenchmarks.com/static/img/logo.png)；CLUE 官方 README 明确 CLUEWSC2020 是其子任务；官网 Logo 与 README 历史截图吻合，复用套件标志，非独立。 |
| `code-migration-v1.1` | 平台／机构回退 | 平台／机构回退 | `vals-ai` / `vals-ai` | [来源1](https://www.vals.ai/benchmarks/code-migration-v1-1) · [来源2](https://huggingface.co/datasets/vals-ai/code_migration) · [来源3](https://github.com/vals-ai/code-migration-public) · [来源4](https://www.vals.ai/favicon-dark.svg)；Vals 自有评测，项目官网仅有 Vals 标识，数据集无独立标志，保留平台回退。 |
| `codeforces-percentile` | 缺失 | 平台／机构回退 | `codeforces` / `codeforces` | [来源1](https://codeforces.com/) · [来源2](https://codeforces.com/codeforces.org/s/47232/manifest.json) · [来源3](https://codeforces.com/blog/entry/5518) · [来源4](https://codeforces.com/codeforces.org/s/47232/android-icon-192x192.png)；实际是平台竞赛 rating/percentile 指标，不是另设的评测项目；官网 manifest 证实 192px 原色图标，第三方向量重绘不收。 |
| `codeforces-rating` | 缺失 | 平台／机构回退 | `codeforces` / `codeforces` | [来源1](https://codeforces.com/) · [来源2](https://codeforces.com/codeforces.org/s/47232/manifest.json) · [来源3](https://codeforces.com/blog/entry/5518) · [来源4](https://codeforces.com/codeforces.org/s/47232/android-icon-192x192.png)；实际是平台竞赛 rating/percentile 指标，不是另设的评测项目；官网 manifest 证实 192px 原色图标，第三方向量重绘不收。 |
| `critpt-v2-full` | 缺失 | 独立项目标识 | `critpt` | [来源1](https://critpt.com/) · [来源2](https://github.com/CritPt-Benchmark/CritPt-Benchmark.github.io) · [来源3](https://github.com/CritPt-Benchmark/CritPt) · [来源4](https://artificialanalysis.ai/evaluations/critpt-v2) · [来源5](https://critpt.com/figures/CritPt_Cavolini.png)；官方网页页首明确 CritPt 标志，源码同一图；选原始较大字标，AA 仅第三方低清图；改用独立项目。 |
| `critpt-v2-hard` | 平台／机构回退 | 系列复用 | `critpt` | [来源1](https://critpt.com/) · [来源2](https://github.com/CritPt-Benchmark/CritPt) · [来源3](https://artificialanalysis.ai/evaluations/critpt-v2?critpt-subset=hard) · [来源4](https://critpt.com/figures/CritPt_Cavolini.png)；Hard 是 CritPt 第二版评测子集，复用官方项目字标，替换 AA 平台回退。 |
| `critpt-v2-hard-pass1` | 平台／机构回退 | 系列复用 | `critpt` | [来源1](https://critpt.com/) · [来源2](https://github.com/CritPt-Benchmark/CritPt) · [来源3](https://artificialanalysis.ai/evaluations/critpt-v2?critpt-subset=hard) · [来源4](https://critpt.com/figures/CritPt_Cavolini.png)；Hard 是 CritPt 第二版评测子集，复用官方项目字标，替换 AA 平台回退。 |
| `cursorbench-v3.2.0` | 缺失 | 平台／机构回退 | `cursor` / `cursor` | [来源1](https://cursor.com/en-US/cursorbench) · [来源2](https://cursor.com/blog/cursorbench) · [来源3](https://cursor.com/brand) · [来源4](https://ptht05hbb1ssoooe.public.blob.vercel-storage.com/assets/brand/cursor-brand-assets.zip)；官方 benchmark 页面和发布文章未找到独立品牌图形；与 Cursor 官网共用 favicon，品牌包提供真正独立 Cursor cube；按主办方回退。 |
| `cursorbench-v4.0` | 缺失 | 平台／机构回退 | `cursor` / `cursor` | [来源1](https://cursor.com/en-US/cursorbench) · [来源2](https://cursor.com/blog/cursorbench) · [来源3](https://cursor.com/brand) · [来源4](https://ptht05hbb1ssoooe.public.blob.vercel-storage.com/assets/brand/cursor-brand-assets.zip)；官方 benchmark 页面和发布文章未找到独立品牌图形；与 Cursor 官网共用 favicon，品牌包提供真正独立 Cursor cube；按主办方回退。 |
| `cursorbench-v4.1` | 缺失 | 平台／机构回退 | `cursor` / `cursor` | [来源1](https://cursor.com/en-US/cursorbench) · [来源2](https://cursor.com/blog/cursorbench) · [来源3](https://cursor.com/brand) · [来源4](https://ptht05hbb1ssoooe.public.blob.vercel-storage.com/assets/brand/cursor-brand-assets.zip)；官方 benchmark 页面和发布文章未找到独立品牌图形；与 Cursor 官网共用 favicon，品牌包提供真正独立 Cursor cube；按主办方回退。 |
| `deepsearchqa` | 平台／机构回退 | 平台／机构回退 | `google` / `google` | [来源1](https://huggingface.co/datasets/google/deepsearchqa) · [来源2](https://www.kaggle.com/benchmarks/google/dsqa/leaderboard) · [来源3](https://blog.google/innovation-and-ai/technology/developers-tools/deep-research-agent-gemini-api/) · [来源4](https://www.gstatic.com/images/branding/productlogos/googleg/v6/24px.svg)；Google DeepMind 数据集与 Kaggle 官方榜单均未发现专属标志，官方发布博客证实归属；保留 Google 回退，不使用 Kaggle/HF 标志。 |
| `deepswe-v1.1` | 平台／机构回退 | 平台／机构回退 | `datacurve` / `datacurve` | [来源1](https://deepswe.datacurve.ai/) · [来源2](https://deepswe.datacurve.ai/favicon.svg) · [来源3](https://github.com/datacurve-ai/deep-swe) · [来源4](https://huggingface.co/datasets/datacurve/deep-swe)；官方榜单 favicon 的两条 path、底板与库内 Datacurve 标识完全一致；GitHub/HF 无另一专属标志，复用已有 Datacurve，不计独立。 |
| `deepswe-v1.1-resolved` | 平台／机构回退 | 平台／机构回退 | `datacurve` / `datacurve` | [来源1](https://deepswe.datacurve.ai/) · [来源2](https://deepswe.datacurve.ai/favicon.svg) · [来源3](https://github.com/datacurve-ai/deep-swe) · [来源4](https://huggingface.co/datasets/datacurve/deep-swe)；官方榜单 favicon 的两条 path、底板与库内 Datacurve 标识完全一致；GitHub/HF 无另一专属标志，复用已有 Datacurve，不计独立。 |
| `drop` | 缺失 | 平台／机构回退 | `allenai` / `allenai` | [来源1](https://arxiv.org/abs/1903.00161) · [来源2](https://allenai.org/data/drop) · [来源3](https://github.com/allenai/allennlp-reading-comprehension/blob/master/allennlp_rc/eval/drop_eval.py) · [来源4](https://registry.opendata.aws/allenai-drop/) · [来源5](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/ai2-color.svg)；论文所列官方项目 allennlp.org/drop 与 Ai2 数据主页，现跳转 Ai2 官方代码；开放数据注册也确认 Ai2 管理。无独立 Logo，复用 Ai2。 |
| `emb-v1.1` | 平台／机构回退 | 平台／机构回退 | `vals-ai` / `vals-ai` | [来源1](https://www.vals.ai/benchmarks/emb-v1-1) · [来源2](https://github.com/vals-ai/emb-public-dataset) · [来源3](https://www.vals.ai/favicon-dark.svg)；官方榜单 HTML favicon/页头 Logo 均是 Vals，公开样本仓库无独立标识。维持评测方回退。 |
| `enterpriseops-gym-aa` | 平台／机构回退 | 平台／机构回退 | `artificial-analysis` / `artificial-analysis` | [来源1](https://artificialanalysis.ai/articles/announcing-enterpriseops-gym-aa) · [来源2](https://artificialanalysis.ai/evaluations/enterprise-ops-gym-aa) · [来源3](https://github.com/ServiceNow/EnterpriseOps-Gym/blob/main/docs/index.html) · [来源4](https://artificialanalysis.ai/img/logo-icon.svg)；当前定义为 Artificial Analysis 独立评测协议；官方项目页使用通用功能 emoji/框架示意图而非品牌标志，AA 官方榜单显示 AA 标志，保留评测主办方回退。 |
| `finance-agent-v2.1` | 平台／机构回退 | 平台／机构回退 | `vals-ai` / `vals-ai` | [来源1](https://www.vals.ai/benchmarks/fabv2-1) · [来源2](https://huggingface.co/datasets/vals-ai/finance_agent) · [来源3](https://www.vals.ai/favicon-dark.svg)；官方榜单 HTML 使用 Vals favicon 与页头，数据卡无独立标志；继续使用 Vals 回退。 |
| `frames` | 缺失 | 平台／机构回退 | `google` / `google` | [来源1](https://arxiv.org/abs/2409.12941) · [来源2](https://huggingface.co/datasets/google/frames-benchmark) · [来源3](https://github.com/google-deepmind/gbench/blob/main/docs/evals/frames.md) · [来源4](https://www.gstatic.com/images/branding/productlogos/googleg/v6/24px.svg)；Google 官方 FRAMES 数据集和 Google DeepMind 官方评测文档确认实际项目归属；无独立标识，复用 Google，而不是 HF。 |
| `frontiercode-v2` | 缺失 | 平台／机构回退 | `cognition` / `cognition` | [来源1](https://cognition.com/frontiercode) · [来源2](https://cognition.com/blog/frontier-code-2.0) · [来源3](https://cognition.com/) · [来源4](https://cognition.com/legal/website-terms-of-use) · [来源5](https://cognition.com/icon.svg?icon.3dp9d-eigztrd.svg)；官网榜单和公司首页共用 Cognition 原生主题 SVG；发布图为文章封面，非独立 Logo；按主办方回退。品牌指南地址访问超时，网站条款确认商业复制需事先许可。 |
| `frontiermath` | 缺失 | 平台／机构回退 | `epoch-ai` / `epoch-ai` | [来源1](https://epoch.ai/frontiermath) · [来源2](https://epoch.ai/frontiermath/tiers-1-4/about) · [来源3](https://epoch.ai/latest/openai-and-frontiermath) · [来源4](https://epoch.ai/favicon.svg) · [来源5](https://epoch.ai/about/press)；官方网站、技术报告及创建声明证实 Epoch AI；FrontierMath 项目卡片是数学符号图案封面，并非独立标识；官网 favicon 为 Epoch AI。保留其真实机构回退，不用资助方 OpenAI。 |
| `frontiermath-v2-tier-1-3` | 缺失 | 平台／机构回退 | `epoch-ai` / `epoch-ai` | [来源1](https://epoch.ai/frontiermath) · [来源2](https://epoch.ai/frontiermath/tiers-1-4/about) · [来源3](https://epoch.ai/latest/openai-and-frontiermath) · [来源4](https://epoch.ai/favicon.svg) · [来源5](https://epoch.ai/about/press)；官方网站、技术报告及创建声明证实 Epoch AI；FrontierMath 项目卡片是数学符号图案封面，并非独立标识；官网 favicon 为 Epoch AI。保留其真实机构回退，不用资助方 OpenAI。 |
| `frontiermath-v2-tier-4` | 缺失 | 平台／机构回退 | `epoch-ai` / `epoch-ai` | [来源1](https://epoch.ai/frontiermath) · [来源2](https://epoch.ai/frontiermath/tiers-1-4/about) · [来源3](https://epoch.ai/latest/openai-and-frontiermath) · [来源4](https://epoch.ai/favicon.svg) · [来源5](https://epoch.ai/about/press)；官方网站、技术报告及创建声明证实 Epoch AI；FrontierMath 项目卡片是数学符号图案封面，并非独立标识；官网 favicon 为 Epoch AI。保留其真实机构回退，不用资助方 OpenAI。 |
| `gdm-mrcr-v2` | 平台／机构回退 | 平台／机构回退 | `google` / `google` | [来源1](https://github.com/google-deepmind/eval_hub/blob/master/eval_hub/mrcr_v2/README.md) · [来源2](https://github.com/google-deepmind/gbench/blob/main/docs/evals/mrcr.md) · [来源3](https://www.gstatic.com/images/branding/productlogos/googleg/v6/24px.svg)；Google DeepMind 开源内部版本，文档无独立图形；使用已有 Google，而不把另一个 OpenAI MRCR 当作同一版本。 |
| `gdp-pdf-aa` | 平台／机构回退 | 平台／机构回退 | `artificial-analysis` / `artificial-analysis` | [来源1](https://artificialanalysis.ai/evaluations/gdp-pdf) · [来源2](https://github.com/surge-ai/gdp-pdf) · [来源3](https://artificialanalysis.ai/methodology/intelligence-benchmarking) · [来源4](https://artificialanalysis.ai/img/logo-icon.svg)；AA 独立评测方案明确区分 Surge 原始实现，原始 GitHub 仓库无独立标志；保留 AA 评测主办方回退。 |
| `gdpval` | 平台／机构回退 | 平台／机构回退 | `openai` / `openai` | [来源1](https://openai.com/index/gdpval/) · [来源2](https://huggingface.co/datasets/openai/gdpval) · [来源3](https://huggingface.co/datasets/openai/gdpval/tree/main) · [来源4](https://assets.ctfassets.net/kftzwdyauwt9/1HZOG40P2AQ264b9J2jklX/c16adce3ceff2f2c98669a1c5e100dd9/OpenAI-logos.zip)；官方 OpenAI 研究公告和数据集（含 v2）确认归属，无单独标识；直接 HTTP 页面403，但搜索索引及官方数据卡可验证，继续使用 OpenAI。 |
| `gdpval-aa-v2` | 平台／机构回退 | 平台／机构回退 | `artificial-analysis` / `artificial-analysis` | [来源1](https://artificialanalysis.ai/evaluations/gdpval-aa) · [来源2](https://artificialanalysis.ai/methodology/intelligence-benchmarking) · [来源3](https://huggingface.co/datasets/openai/gdpval) · [来源4](https://artificialanalysis.ai/img/logo-icon.svg)；评测为 AA 自有评估方案，OpenAI 提供数据集；没有独立 GDPval-AA 或 GDPval 标志，保留 AA 评测主办方回退。 |
| `gdpval-aa-v2.1` | 平台／机构回退 | 平台／机构回退 | `artificial-analysis` / `artificial-analysis` | [来源1](https://artificialanalysis.ai/evaluations/gdpval-aa) · [来源2](https://artificialanalysis.ai/methodology/intelligence-benchmarking) · [来源3](https://huggingface.co/datasets/openai/gdpval) · [来源4](https://artificialanalysis.ai/img/logo-icon.svg)；评测为 AA 自有评估方案，OpenAI 提供数据集；没有独立 GDPval-AA 或 GDPval 标志，保留 AA 评测主办方回退。 |
| `gdpval-v2` | 平台／机构回退 | 平台／机构回退 | `openai` / `openai` | [来源1](https://openai.com/index/gdpval/) · [来源2](https://huggingface.co/datasets/openai/gdpval) · [来源3](https://huggingface.co/datasets/openai/gdpval/tree/main) · [来源4](https://assets.ctfassets.net/kftzwdyauwt9/1HZOG40P2AQ264b9J2jklX/c16adce3ceff2f2c98669a1c5e100dd9/OpenAI-logos.zip)；官方 OpenAI 研究公告和数据集（含 v2）确认归属，无单独标识；直接 HTTP 页面403，但搜索索引及官方数据卡可验证，继续使用 OpenAI。 |
| `gpqa` | 缺失 | 缺失 | — | [来源1](https://arxiv.org/abs/2311.12022) · [来源2](https://github.com/idavidrein/gpqa) · [来源3](https://huggingface.co/datasets/Idavidrein/gpqa) · [来源4](https://jacksonpetty.org/gpqa/) · [来源5](https://archive.nyu.edu/handle/2451/74631)；官方论文、作者仓库、数据卡及作者项目页均无独立标志；个人维护、多机构作者，NYU 仅为档案收录，不足以认定官方主办品牌，故不使用 Google/NYU/HF 等 Logo。 |
| `gpqa-diamond` | 缺失 | 缺失 | — | [来源1](https://arxiv.org/abs/2311.12022) · [来源2](https://github.com/idavidrein/gpqa) · [来源3](https://huggingface.co/datasets/Idavidrein/gpqa) · [来源4](https://jacksonpetty.org/gpqa/) · [来源5](https://archive.nyu.edu/handle/2451/74631)；官方论文、作者仓库、数据卡及作者项目页均无独立标志；个人维护、多机构作者，NYU 仅为档案收录，不足以认定官方主办品牌，故不使用 Google/NYU/HF 等 Logo。 |
| `gpqa-diamond-pass1` | 缺失 | 缺失 | — | [来源1](https://arxiv.org/abs/2311.12022) · [来源2](https://github.com/idavidrein/gpqa) · [来源3](https://huggingface.co/datasets/Idavidrein/gpqa) · [来源4](https://jacksonpetty.org/gpqa/) · [来源5](https://archive.nyu.edu/handle/2451/74631)；官方论文、作者仓库、数据卡及作者项目页均无独立标志；个人维护、多机构作者，NYU 仅为档案收录，不足以认定官方主办品牌，故不使用 Google/NYU/HF 等 Logo。 |
| `graphwalks` | 平台／机构回退 | 平台／机构回退 | `openai` / `openai` | [来源1](https://openai.com/index/gpt-4-1/) · [来源2](https://huggingface.co/datasets/openai/graphwalks) · [来源3](https://huggingface.co/datasets/openai/graphwalks/tree/main) · [来源4](https://assets.ctfassets.net/kftzwdyauwt9/1HZOG40P2AQ264b9J2jklX/c16adce3ceff2f2c98669a1c5e100dd9/OpenAI-logos.zip)；OpenAI 官方模型发布和独立数据卡无专属标志，维持 OpenAI 回退。 |
| `harvey-lab-aa-v1.1` | 平台／机构回退 | 平台／机构回退 | `artificial-analysis` / `artificial-analysis` | [来源1](https://artificialanalysis.ai/evaluations/harvey-lab-aa) · [来源2](https://artificialanalysis.ai/articles/harvey-lab-aa) · [来源3](https://github.com/harveyai/harvey-labs) · [来源4](https://artificialanalysis.ai/img/logo-icon.svg)；AA 基于 Harvey LAB 的独立评测实现，官方项目仓库无独立专属标识；继续使用 AA 评测主办方回退。 |
| `healthbench` | 平台／机构回退 | 平台／机构回退 | `openai` / `openai` | [来源1](https://openai.com/index/healthbench/) · [来源2](https://arxiv.org/abs/2505.08775) · [来源3](https://arxiv.org/abs/2604.27470) · [来源4](https://huggingface.co/datasets/openai/healthbench) · [来源5](https://huggingface.co/datasets/openai/healthbench-professional) · [来源6](https://assets.ctfassets.net/kftzwdyauwt9/1HZOG40P2AQ264b9J2jklX/c16adce3ceff2f2c98669a1c5e100dd9/OpenAI-logos.zip)；官方发布页和两版官方数据卡均确认 OpenAI；直接访问发布页403但搜索索引及数据卡可读，未见专用标志；维护 OpenAI 回退。 |
| `healthbench-professional` | 平台／机构回退 | 平台／机构回退 | `openai` / `openai` | [来源1](https://openai.com/index/healthbench/) · [来源2](https://arxiv.org/abs/2505.08775) · [来源3](https://arxiv.org/abs/2604.27470) · [来源4](https://huggingface.co/datasets/openai/healthbench) · [来源5](https://huggingface.co/datasets/openai/healthbench-professional) · [来源6](https://assets.ctfassets.net/kftzwdyauwt9/1HZOG40P2AQ264b9J2jklX/c16adce3ceff2f2c98669a1c5e100dd9/OpenAI-logos.zip)；官方发布页和两版官方数据卡均确认 OpenAI；直接访问发布页403但搜索索引及数据卡可读，未见专用标志；维护 OpenAI 回退。 |
| `hlab-vals-v1.1` | 平台／机构回退 | 平台／机构回退 | `vals-ai` / `vals-ai` | [来源1](https://www.vals.ai/benchmarks/hlab) · [来源2](https://github.com/harveyai/harvey-labs) · [来源3](https://www.vals.ai/favicon-dark.svg)；Vals 官方榜单 HTML 页头与 favicon 均为 Vals，Harvey LAB 原始仓库无独立标志；Vals 执行该独立协议，保留 Vals 回退。 |
| `hle-diamond` | 系列复用 | 独立项目标识 | `hle-diamond` | [来源1](https://lastexam.ai/) · [来源2](https://lastexam.ai/blog/hle-diamond) · [来源3](https://lastexam.ai/_next/static/media/hle_diamond_logo.ee191f34.svg)；原 HLE 标志错误复用，官网 2026-09-22 发布条目明确标注 HLE-Diamond Logo，带蓝色钻石的独立版本，改为真实专项标识。 |
| `hle-pass1` | 系列复用 | 系列复用 | `humanitys-last-exam` | [来源1](https://lastexam.ai/) · [来源2](https://lastexam.ai/_next/static/media/hle_logo.42325f6d.svg) · [来源3](https://arxiv.org/abs/2501.14249)；同 HLE 原始项目指标变体，继续复用真实 HLE 源标识，不使用 Diamond 版本。 |
| `hle-verified` | 缺失 | 平台／机构回退 | `skyeval` / `skyeval` | [来源1](https://arxiv.org/abs/2602.13964) · [来源2](https://github.com/SKYLENAGE-AI/HLE-Verified) · [来源3](https://huggingface.co/datasets/skylenage-ai/HLE-Verified) · [来源4](https://huggingface.co/skylenage-ai) · [来源5](https://cdn-avatars.huggingface.co/v1/production/uploads/68d29966b368904f7508f616/7huto_f8PzzYUWaAZhrYP.png)；独立第三方纠错项目，并非原CAIS/Scale HLE版本；官方仓库与HF未见单独标志；使用当前官方发布组织 SKYEVAL 图形，避免误标 HLE。 |
| `humaneval` | 平台／机构回退 | 平台／机构回退 | `openai` / `openai` | [来源1](https://arxiv.org/abs/2107.03374) · [来源2](https://github.com/openai/human-eval) · [来源3](https://assets.ctfassets.net/kftzwdyauwt9/1HZOG40P2AQ264b9J2jklX/c16adce3ceff2f2c98669a1c5e100dd9/OpenAI-logos.zip)；官方评测论文、OpenAI 官方仓库仅文字名称与说明，无独立 logo；保持原回退。 |
| `humanitys-last-exam` | 独立项目标识 | 独立项目标识 | `humanitys-last-exam` | [来源1](https://lastexam.ai/) · [来源2](https://lastexam.ai/_next/static/media/hle_logo.42325f6d.svg)；官方站点题头 HLE SVG 与已有资源来源相符；独立 HLE 标志保留。 |
| `ifbench` | 平台／机构回退 | 平台／机构回退 | `allenai` / `allenai` | [来源1](https://github.com/allenai/IFBench) · [来源2](https://huggingface.co/collections/allenai/ifbench-683f590687f61b512558cdf1) · [来源3](https://huggingface.co/datasets/allenai/IFBench_test) · [来源4](https://github.com/lobehub/lobe-icons/blob/c71762f85b4eb965f369de91a1063cd5cebbd623/packages/static-svg/icons/ai2-color.svg)；Ai2 项目官方仓库、官方数据组织；无独立图形标识，维持现有机构回退。 |
| `ifeval` | 缺失 | 平台／机构回退 | `google` / `google` | [来源1](https://arxiv.org/abs/2311.07911) · [来源2](https://github.com/google-research/google-research/tree/master/instruction_following_eval) · [来源3](https://huggingface.co/datasets/google/IFEval) · [来源4](https://www.gstatic.com/images/branding/productlogos/googleg/v6/24px.svg)；官方论文直接指向Google Research源码，数据集同组织发布；无独立标志且不是正式支持产品，仅研究发布方标识。 |
| `immigration-bench` | 平台／机构回退 | 平台／机构回退 | `vals-ai` / `vals-ai` | [来源1](https://www.vals.ai/benchmarks/immigration) · [来源2](https://vals-ai.com/benchmarks/immigration) · [来源3](https://www.vals.ai/favicon-dark.svg)；官方页面证实Vals与Talent Mobility Fund联合开发；HTML只见Vals自身Logo，无项目独立标识。 |
| `jobbench` | 缺失 | 独立项目标识 | `jobbench` | [来源1](https://job-bench.github.io/) · [来源2](https://github.com/Job-Bench/Job-Bench.github.io) · [来源3](https://github.com/Job-Bench/job-bench-eval) · [来源4](https://huggingface.co/datasets/JobBench/job-bench) · [来源5](https://job-bench.github.io/icon.svg?icon.0taljcrlt80qn.svg)；官方站声明SVG favicon，与项目站点源码src/app/icon.svg和正式benchmark名一致。 |
| `lab-bench-figqa` | 缺失 | 平台／机构回退 | `futurehouse` / `futurehouse` | [来源1](https://github.com/Future-House/LAB-Bench) · [来源2](https://www.futurehouse.org/research/lab-bench-measuring-capabilities-of-language-models-for-biology-research) · [来源3](https://huggingface.co/datasets/futurehouse/lab-bench) · [来源4](https://cdn.prod.website-files.com/669f0d63ca36f46df2e0682f/66a3bbd71dc20fd088202b11_FutureHouse%20Webclip.png)；FigQA是FutureHouse LAB-Bench的组成子任务；官方仓库553个文件无logo命名资源，发布文章无独立标志；官方机构Apple Touch Icon回退。 |
| `legal-research-bench-v1` | 平台／机构回退 | 平台／机构回退 | `vals-ai` / `vals-ai` | [来源1](https://www.vals.ai/benchmarks/legal_research) · [来源2](https://www.vals.ai/benchmarks/legal_research?trk=public_post_comment-text) · [来源3](https://www.vals.ai/favicon-dark.svg)；官网榜单HTML仅见Vals官方图标，未发现评测独立标志。 |
| `livecodebench` | 缺失 | 独立项目标识 | `livecodebench` | [来源1](https://livecodebench.github.io/) · [来源2](https://github.com/LiveCodeBench/LiveCodeBench) · [来源3](https://github.com/LiveCodeBench/livecodebench.github.io) · [来源4](https://huggingface.co/spaces/livecodebench/leaderboard) · [来源5](https://livecodebench.github.io/images/favicon.svg)；官方官网已声明独立favicon，源码public/images/favicon.svg；不同计分协议/版本为同一品牌。 |
| `livecodebench-cot` | 缺失 | 系列复用 | `livecodebench` | [来源1](https://livecodebench.github.io/) · [来源2](https://github.com/LiveCodeBench/LiveCodeBench) · [来源3](https://github.com/LiveCodeBench/livecodebench.github.io) · [来源4](https://huggingface.co/spaces/livecodebench/leaderboard) · [来源5](https://livecodebench.github.io/images/favicon.svg)；官方官网已声明独立favicon，源码public/images/favicon.svg；不同计分协议/版本为同一品牌。 |
| `livecodebench-v6-avg3` | 缺失 | 系列复用 | `livecodebench` | [来源1](https://livecodebench.github.io/) · [来源2](https://github.com/LiveCodeBench/LiveCodeBench) · [来源3](https://github.com/LiveCodeBench/livecodebench.github.io) · [来源4](https://huggingface.co/spaces/livecodebench/leaderboard) · [来源5](https://livecodebench.github.io/images/favicon.svg)；官方官网已声明独立favicon，源码public/images/favicon.svg；不同计分协议/版本为同一品牌。 |
| `livecodebench-v6-pass1` | 缺失 | 系列复用 | `livecodebench` | [来源1](https://livecodebench.github.io/) · [来源2](https://github.com/LiveCodeBench/LiveCodeBench) · [来源3](https://github.com/LiveCodeBench/livecodebench.github.io) · [来源4](https://huggingface.co/spaces/livecodebench/leaderboard) · [来源5](https://livecodebench.github.io/images/favicon.svg)；官方官网已声明独立favicon，源码public/images/favicon.svg；不同计分协议/版本为同一品牌。 |
| `longbench-v2` | 缺失 | 独立项目标识 | `longbench` | [来源1](https://longbench2.github.io/) · [来源2](https://github.com/THUDM/LongBench) · [来源3](https://longbench2.github.io/static/images/logo.png)；官方项目首页标注 Logo，原仓库 README 另有同名 logo.gif，无独立图形子标识；选静态透明官网原图。 |
| `lvbench-pass1` | 缺失 | 独立项目标识 | `lvbench` | [来源1](https://lvbench.github.io/) · [来源2](https://github.com/zai-org/LVBench) · [来源3](https://huggingface.co/datasets/zai-org/LVBench) · [来源4](https://lvbench.github.io/static/images/lvbench.jpg)；官网题头展示明确 Logo 摄像机与书本标志；未发现更好官方SVG或透明PNG；保留原白底。 |
| `math` | 缺失 | 缺失 | — | [来源1](https://arxiv.org/abs/2103.03874) · [来源2](https://github.com/hendrycks/math) · [来源3](https://danhendrycks.com/)；官方原论文及源仓库均无独立图标（仓库37文件无Logo）；EleutherAI和其他第三方托管不能作为主办方，作者后来的雇主亦不映射。 |
| `math-500` | 平台／机构回退 | 平台／机构回退 | `openai` / `openai` | [来源1](https://github.com/openai/prm800k) · [来源2](https://arxiv.org/abs/2305.20050) · [来源3](https://assets.ctfassets.net/kftzwdyauwt9/1HZOG40P2AQ264b9J2jklX/c16adce3ceff2f2c98669a1c5e100dd9/OpenAI-logos.zip)；PRM800K明确选取MATH 500题；无独立评测标识，已有OpenAI发布者回退保留。 |
| `matharena-apex` | 缺失 | 平台／机构回退 | `matharena` / `matharena` | [来源1](https://matharena.ai/apex/) · [来源2](https://matharena.ai/?comp=apex--shortlist_2025) · [来源3](https://huggingface.co/MathArena) · [来源4](https://github.com/eth-sri/matharena) · [来源5](https://matharena.ai/static/images/logo.png)；Apex及Shortlist均属于MathArena独立榜单平台的比赛类别；官网共享MathArena图形，无各项目独立Logo，按平台回退。 |
| `matharena-apex-shortlist` | 缺失 | 平台／机构回退 | `matharena` / `matharena` | [来源1](https://matharena.ai/apex/) · [来源2](https://matharena.ai/?comp=apex--shortlist_2025) · [来源3](https://huggingface.co/MathArena) · [来源4](https://github.com/eth-sri/matharena) · [来源5](https://matharena.ai/static/images/logo.png)；Apex及Shortlist均属于MathArena独立榜单平台的比赛类别；官网共享MathArena图形，无各项目独立Logo，按平台回退。 |
| `mathvision` | 缺失 | 独立项目标识 | `mathvision` | [来源1](https://mathllm.github.io/mathvision/) · [来源2](https://github.com/mathllm/MATH-V) · [来源3](https://huggingface.co/datasets/MathLLMs/MathVision) · [来源4](https://mathllm.github.io/mathvision/static/logos/mathvision_logo.png)；项目官网rel=icon以及题头独立图标；官方仓库/数据集确认身份。 |
| `mcp-atlas` | 平台／机构回退 | 平台／机构回退 | `scale-ai` / `scale-ai` | [来源1](https://labs.scale.com/leaderboard/mcp_atlas) · [来源2](https://scale.com/blog/mcp-atlas) · [来源3](https://github.com/scaleapi/mcp-atlas) · [来源4](https://huggingface.co/datasets/ScaleAI/MCP-Atlas) · [来源5](https://scale.com/favicon.svg)；榜单请求403；官方发布文章、官方仓库和HF复核，只见项目文字标题，保留Scale AI回退而非MCP协议品牌。 |
| `mgsm` | 平台／机构回退 | 平台／机构回退 | `google` / `google` | [来源1](https://github.com/google-research/url-nlp/tree/main/mgsm) · [来源2](https://arxiv.org/abs/2210.03057) · [来源3](https://www.gstatic.com/images/branding/productlogos/googleg/v6/24px.svg)；Google Research官方项目明确身份，无独立图标；现有Google回退。 |
| `mmlu` | 缺失 | 平台／机构回退 | `cais` / `cais` | [来源1](https://github.com/hendrycks/test) · [来源2](https://arxiv.org/abs/2009.03300) · [来源3](https://huggingface.co/datasets/cais/mmlu) · [来源4](https://huggingface.co/api/datasets/cais/mmlu/commits/main) · [来源5](https://cdn.prod.website-files.com/63fe96aeda6bea77ac7d3000/69cf08b22029149dfc7085f7_CAIS%20Logomark%20256.png)；原作者项目无logo；CAIS作为当前正式MMLU数据发布方，HF仓库历史含原论文第一作者hendrycks参与维护的metadata修订；只标记当前维护方，不称为原始主办方或独立Logo。 |
| `mmlu-pro` | 缺失 | 平台／机构回退 | `tiger-lab` / `tiger-lab` | [来源1](https://arxiv.org/abs/2406.01574) · [来源2](https://github.com/TIGER-AI-Lab/MMLU-Pro) · [来源3](https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro) · [来源4](https://huggingface.co/spaces/TIGER-Lab/MMLU-Pro) · [来源5](https://github.com/TIGER-AI-Lab) · [来源6](https://huggingface.co/TIGER-Lab) · [来源7](https://avatars.githubusercontent.com/u/144196744?size=512&v=4)；官方项目仓库唯一大图为评测图示，Leaderboard是通用奖章emoji；两个官方组织页面相同老虎吉祥物，作为主办研究组回退，不映射大学。 |
| `mmlu-pro-em` | 缺失 | 平台／机构回退 | `tiger-lab` / `tiger-lab` | [来源1](https://arxiv.org/abs/2406.01574) · [来源2](https://github.com/TIGER-AI-Lab/MMLU-Pro) · [来源3](https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro) · [来源4](https://huggingface.co/spaces/TIGER-Lab/MMLU-Pro) · [来源5](https://github.com/TIGER-AI-Lab) · [来源6](https://huggingface.co/TIGER-Lab) · [来源7](https://avatars.githubusercontent.com/u/144196744?size=512&v=4)；官方项目仓库唯一大图为评测图示，Leaderboard是通用奖章emoji；两个官方组织页面相同老虎吉祥物，作为主办研究组回退，不映射大学。 |
| `mmlu-redux` | 缺失 | 缺失 | — | [来源1](https://github.com/aryopg/mmlu-redux) · [来源2](https://huggingface.co/datasets/edinburgh-dawg/mmlu-redux) · [来源3](https://www.research.ed.ac.uk/en/datasets/mmlu-redux/) · [来源4](https://huggingface.co/edinburgh-dawg)；原仓库673文件未找到Logo；HF组图为风景/狗插画，不能独立核验为正式品牌Logo，大学机构目录不能据任职关系硬映射。 |
| `mmmlu` | 平台／机构回退 | 平台／机构回退 | `openai` / `openai` | [来源1](https://huggingface.co/datasets/openai/MMMLU) · [来源2](https://openai.com/index/learning-to-reason-with-llms/) · [来源3](https://assets.ctfassets.net/kftzwdyauwt9/1HZOG40P2AQ264b9J2jklX/c16adce3ceff2f2c98669a1c5e100dd9/OpenAI-logos.zip)；官方OpenAI数据组织发布，无独立标识，维持原回退。 |
| `mmmu` | 缺失 | 独立项目标识 | `mmmu` | [来源1](https://mmmu-benchmark.github.io/) · [来源2](https://github.com/MMMU-Benchmark/MMMU) · [来源3](https://arxiv.org/abs/2311.16502) · [来源4](https://mmmu-benchmark.github.io/static/images/mmmu_icon2.png)；官方网站题头与导航均明确标注Logo，原图高分辨率透明。 |
| `mmmu-pro` | 缺失 | 系列复用 | `mmmu` | [来源1](https://mmmu-benchmark.github.io/) · [来源2](https://github.com/MMMU-Benchmark/MMMU) · [来源3](https://huggingface.co/datasets/MMMU/MMMU_Pro) · [来源4](https://mmmu-benchmark.github.io/static/images/mmmu_icon2.png)；官方MMMU项目主页明确宣布MMMU-Pro，同一Logo图形，复用系列。 |
| `modeldial-coding` | 平台／机构回退 | 平台／机构回退 | `modeldial` / `modeldial` | [来源1](https://modeldial.com/leaderboard/coding) · [来源2](https://modeldial.com/leaderboard/writing) · [来源3](https://modeldial.com/en/about) · [来源4](https://modeldial.com/brand/modeldial-b1-micro-32.svg)；官网直接请求403不绕过；官方索引介绍明确平台级多榜单套件，未找到单榜专属标志。保留之前已验证的ModelDial双主题标志。 |
| `modeldial-writing` | 平台／机构回退 | 平台／机构回退 | `modeldial` / `modeldial` | [来源1](https://modeldial.com/leaderboard/coding) · [来源2](https://modeldial.com/leaderboard/writing) · [来源3](https://modeldial.com/en/about) · [来源4](https://modeldial.com/brand/modeldial-b1-micro-32.svg)；官网直接请求403不绕过；官方索引介绍明确平台级多榜单套件，未找到单榜专属标志。保留之前已验证的ModelDial双主题标志。 |
| `nl2repo-bench` | 缺失 | 平台／机构回退 | `multimodal-art-projection` / `multimodal-art-projection` | [来源1](https://proceedings.mlr.press/v306/ding26j.html) · [来源2](https://github.com/multimodal-art-projection/NL2RepoBench) · [来源3](https://m-a-p.ai/) · [来源4](https://huggingface.co/m-a-p) · [来源5](https://m-a-p.ai/assets/images/favicon/safari-pinned-tab.svg)；论文链接官方项目仓库，仓库页无评测独立标识；官网品牌favicon与Apple Touch符号一致，仅发布研究社区回退。 |
| `omnidocbench-v1.5` | 缺失 | 平台／机构回退 | `opendatalab` / `opendatalab` | [来源1](https://github.com/opendatalab/OmniDocBench) · [来源2](https://opendatalab.com/omnidocbench) · [来源3](https://huggingface.co/datasets/opendatalab/OmniDocBench) · [来源4](https://github.com/opendatalab/MinerU/blob/430521fba26f5997bb8ed1fd0e884c395b0c43b4/docs/images/datalab_logo.png)；官方代码/数据发布主体 OpenDataLab；仓库树无 Logo，官网 SPA favicon 路径返回 HTML，官方论文为图表而非标识。复用已存在 OpenDataLab 资源（现有 AI 辅助矢量明确注明，不新造）。 |
| `omnidocbench-v1.5-edit-distance` | 缺失 | 平台／机构回退 | `opendatalab` / `opendatalab` | [来源1](https://github.com/opendatalab/OmniDocBench) · [来源2](https://opendatalab.com/omnidocbench) · [来源3](https://huggingface.co/datasets/opendatalab/OmniDocBench) · [来源4](https://github.com/opendatalab/MinerU/blob/430521fba26f5997bb8ed1fd0e884c395b0c43b4/docs/images/datalab_logo.png)；官方代码/数据发布主体 OpenDataLab；仓库树无 Logo，官网 SPA favicon 路径返回 HTML，官方论文为图表而非标识。复用已存在 OpenDataLab 资源（现有 AI 辅助矢量明确注明，不新造）。 |
| `openai-mrcr-v2` | 平台／机构回退 | 平台／机构回退 | `openai` / `openai` | [来源1](https://huggingface.co/datasets/openai/mrcr) · [来源2](https://openai.com/index/gpt-4-1/) · [来源3](https://assets.ctfassets.net/kftzwdyauwt9/1HZOG40P2AQ264b9J2jklX/c16adce3ceff2f2c98669a1c5e100dd9/OpenAI-logos.zip)；OpenAI 发布自己的 MRCR 数据，数据卡与发布页只含机构标识，无独立项目标。 |
| `openrca` | 平台／机构回退 | 独立项目标识 | `openrca` | [来源1](https://microsoft.github.io/OpenRCA/) · [来源2](https://microsoft.github.io/OpenRCA/openrca_logo_back4.svg) · [来源3](https://github.com/microsoft/OpenRCA)；官方站 HTML favicon、标题 OpenRCA Logo 明确标识；SVG 原图安全 XML 检查通过，预览为水豚与齿轮。 |
| `osworld-v2-binary` | 系列复用 | 系列复用 | `osworld` | [来源1](https://osworld-v2.xlang.ai/) · [来源2](https://os-world.github.io/) · [来源3](https://osworld-v2.xlang.ai/static/images/favicon.png) · [来源4](https://os-world.github.io/static/images/favicon.png) · [来源5](https://github.com/xlang-ai/OSWorld-V2) · [来源6](https://xlang.ai/blog/osworld-verified)；V1/V2 官方 favicon 200×200 原始 PNG SHA256 相同，皆为键盘鼠标黑图；HTML 无原生项目 SVG 或深色变体。原 PNG 与现有 traced SVG 24/32/48px 对照：图案一致，PNG 因原始画布略大但 SVG 已规范留白、可见细节差异小，保留原 SVG 兼容 URL；浅底板。 |
| `osworld-v2-partial` | 系列复用 | 系列复用 | `osworld` | [来源1](https://osworld-v2.xlang.ai/) · [来源2](https://os-world.github.io/) · [来源3](https://osworld-v2.xlang.ai/static/images/favicon.png) · [来源4](https://os-world.github.io/static/images/favicon.png) · [来源5](https://github.com/xlang-ai/OSWorld-V2) · [来源6](https://xlang.ai/blog/osworld-verified)；V1/V2 官方 favicon 200×200 原始 PNG SHA256 相同，皆为键盘鼠标黑图；HTML 无原生项目 SVG 或深色变体。原 PNG 与现有 traced SVG 24/32/48px 对照：图案一致，PNG 因原始画布略大但 SVG 已规范留白、可见细节差异小，保留原 SVG 兼容 URL；浅底板。 |
| `osworld-v2.1` | 独立项目标识 | 独立项目标识 | `osworld` | [来源1](https://osworld-v2.xlang.ai/) · [来源2](https://os-world.github.io/static/images/favicon.png) · [来源3](https://github.com/xlang-ai/OSWorld-V2) · [来源4](https://osworld-v2.xlang.ai/static/images/favicon.png)；同系列 Logo 现有资源已核实；未发现可替换的原生 SVG 或深色变体。 |
| `osworld-v2.1-partial` | 系列复用 | 系列复用 | `osworld` | [来源1](https://osworld-v2.xlang.ai/) · [来源2](https://os-world.github.io/) · [来源3](https://osworld-v2.xlang.ai/static/images/favicon.png) · [来源4](https://os-world.github.io/static/images/favicon.png) · [来源5](https://github.com/xlang-ai/OSWorld-V2) · [来源6](https://xlang.ai/blog/osworld-verified)；V1/V2 官方 favicon 200×200 原始 PNG SHA256 相同，皆为键盘鼠标黑图；HTML 无原生项目 SVG 或深色变体。原 PNG 与现有 traced SVG 24/32/48px 对照：图案一致，PNG 因原始画布略大但 SVG 已规范留白、可见细节差异小，保留原 SVG 兼容 URL；浅底板。 |
| `osworld-verified` | 系列复用 | 系列复用 | `osworld` | [来源1](https://osworld-v2.xlang.ai/) · [来源2](https://os-world.github.io/) · [来源3](https://osworld-v2.xlang.ai/static/images/favicon.png) · [来源4](https://os-world.github.io/static/images/favicon.png) · [来源5](https://github.com/xlang-ai/OSWorld-V2) · [来源6](https://xlang.ai/blog/osworld-verified)；V1/V2 官方 favicon 200×200 原始 PNG SHA256 相同，皆为键盘鼠标黑图；HTML 无原生项目 SVG 或深色变体。原 PNG 与现有 traced SVG 24/32/48px 对照：图案一致，PNG 因原始画布略大但 SVG 已规范留白、可见细节差异小，保留原 SVG 兼容 URL；浅底板。 |
| `paperbench` | 平台／机构回退 | 平台／机构回退 | `openai` / `openai` | [来源1](https://openai.com/index/paperbench/) · [来源2](https://github.com/openai/frontier-evals/tree/main/project/paperbench) · [来源3](https://proceedings.mlr.press/v267/starace25a.html) · [来源4](https://assets.ctfassets.net/kftzwdyauwt9/1HZOG40P2AQ264b9J2jklX/c16adce3ceff2f2c98669a1c5e100dd9/OpenAI-logos.zip)；官方发布页请求 403；搜索公开索引与 OpenAI frontier-evals 仓库树，只有评测图示，没有项目 Logo 文件。paperbench.net 同名无关项目。保留 OpenAI 主办方。 |
| `programbench` | 缺失 | 独立项目标识 | `programbench` | [来源1](https://programbench.com/) · [来源2](https://programbench.com/static/images/apple-touch-icon.png) · [来源3](https://github.com/facebookresearch/ProgramBench) · [来源4](https://www.swebench.com/)；官网原始透明 180² mascot，官方 SWE-bench 侧栏 186×200 同形态版本也核实。采用项目自己的正方形原始 Apple-touch-icon。 |
| `programbench-almost` | 缺失 | 系列复用 | `programbench` | [来源1](https://programbench.com/) · [来源2](https://programbench.com/static/images/apple-touch-icon.png) · [来源3](https://www.vals.ai/benchmarks/programbench?task=almost) · [来源4](https://github.com/facebookresearch/ProgramBench) · [来源5](https://www.swebench.com/img/programbench-icon.png)；官方 ProgramBench 同一数据集的 Almost 指标；官网及 SWE-bench 侧栏标识，不误用 Vals 平台。 |
| `proofbench-v1.1` | 平台／机构回退 | 平台／机构回退 | `vals-ai` / `vals-ai` | [来源1](https://www.vals.ai/benchmarks/proof_bench) · [来源2](https://www.vals.ai/benchmarks/proof_bench_v1) · [来源3](https://epoch.ai/benchmarks/proofbench) · [来源4](https://www.vals.ai/favicon-dark.svg)；Vals AI 联合 Lean 4 专家创建，官网下载 HTML 只有 Vals favicon/机构标及排行榜图标；版本页和论文索引没有独立 Mark。保留 Vals AI（不是 Lean 标或 Epoch）。 |
| `realworldqa` | 缺失 | 平台／机构回退 | `xai` / `xai` | [来源1](https://spacexsi.com/news/grok-1.5v) · [来源2](https://huggingface.co/datasets/xai-org/RealworldQA) · [来源3](https://huggingface.co/datasets/xai-org/RealworldQA/blob/main/README.md) · [来源4](https://spacexsi.com/images/brand/spacex-logos-svg.zip)；官方现品牌 SpaceXSI 的原发布仍明确称自己的 RealWorldQA；发布页与数据卡没有独立标识。采用现有已核实 xai（SpaceXSI）机构资源。 |
| `scicode` | 缺失 | 缺失 | — | [来源1](https://scicode-bench.github.io/) · [来源2](https://github.com/scicode-bench/SciCode) · [来源3](https://github.com/scicode-bench/scicode-bench.github.io) · [来源4](https://huggingface.co/datasets/SciCode1/SciCode) · [来源5](https://squidfunk.github.io/mkdocs-material/setup/changing-the-logo-and-icons/)；官网 favicon 是 MkDocs Material 默认书本 icon（生成器明确 mkdocs-material，默认 assets/images/favicon.png），不是项目标；官方 GitHub/HF/论文无独立 Logo，多机构作者未证实单一主办方，不回退 Artificial Analysis 或 Princeton HAL 后续榜单。 |
| `screenspot-pro` | 缺失 | 缺失 | — | [来源1](https://github.com/likaixin2000/ScreenSpot-Pro-GUI-Grounding) · [来源2](https://huggingface.co/datasets/likaixin/ScreenSpot-Pro) · [来源3](https://arxiv.org/abs/2504.07981)；仓库树没有 logo/favicon/icon，仅论文与样本截图，HF 发布者个人账号不是标识。作者机构不证明主办方，不用 GitHub/HF 图标。 |
| `simpleqa` | 平台／机构回退 | 平台／机构回退 | `openai` / `openai` | [来源1](https://openai.com/index/introducing-simpleqa/) · [来源2](https://github.com/openai/simple-evals) · [来源3](https://arxiv.org/abs/2411.04368) · [来源4](https://assets.ctfassets.net/kftzwdyauwt9/1HZOG40P2AQ264b9J2jklX/c16adce3ceff2f2c98669a1c5e100dd9/OpenAI-logos.zip)；原 SimpleQA 为 OpenAI 发布，论文/代码无独立标与设计资源。保留 OpenAI 主办方。 |
| `simpleqa-verified` | 缺失 | 平台／机构回退 | `google` / `google` | [来源1](https://huggingface.co/datasets/google/simpleqa-verified) · [来源2](https://deepmind.google/research/evals/) · [来源3](https://arxiv.org/abs/2509.07968) · [来源4](https://huggingface.co/datasets/google/simpleqa-verified/blob/main/README.md?code=true) · [来源5](https://www.gstatic.com/images/branding/productlogos/googleg/v6/24px.svg)；Google DeepMind 与 Google Research 联合发布 SimpleQA Verified（不是原版 OpenAI SimpleQA），官方数据卡和 DeepMind 项目列表无独立标。用 Google 机构已核实 Logo。 |
| `swe-atlas-qna` | 平台／机构回退 | 平台／机构回退 | `scale-ai` / `scale-ai` | [来源1](https://scale.com/blog/swe-atlas-complete) · [来源2](https://github.com/scaleapi/SWE-Atlas) · [来源3](https://labs.scale.com/papers/sweatlas) · [来源4](https://labs.scale.com/leaderboard/sweatlas-tw) · [来源5](https://scale.com/favicon.svg)；Scale AI 明确开发的 suite；官方博客 hero 是抽象图表，站点 favicon 是 Scale AI，官方代码 README 无项目标。Labs 直接访问403，使用官方博客与论文索引复核。保留 Scale，不混用 SWE-bench 或 ModelAtlas 标。 |
| `swe-atlas-qna-pass1` | 平台／机构回退 | 平台／机构回退 | `scale-ai` / `scale-ai` | [来源1](https://scale.com/blog/swe-atlas-complete) · [来源2](https://github.com/scaleapi/SWE-Atlas) · [来源3](https://labs.scale.com/papers/sweatlas) · [来源4](https://labs.scale.com/leaderboard/sweatlas-tw) · [来源5](https://scale.com/favicon.svg)；Scale AI 明确开发的 suite；官方博客 hero 是抽象图表，站点 favicon 是 Scale AI，官方代码 README 无项目标。Labs 直接访问403，使用官方博客与论文索引复核。保留 Scale，不混用 SWE-bench 或 ModelAtlas 标。 |
| `swe-atlas-refactoring` | 平台／机构回退 | 平台／机构回退 | `scale-ai` / `scale-ai` | [来源1](https://scale.com/blog/swe-atlas-complete) · [来源2](https://github.com/scaleapi/SWE-Atlas) · [来源3](https://labs.scale.com/papers/sweatlas) · [来源4](https://labs.scale.com/leaderboard/sweatlas-tw) · [来源5](https://scale.com/favicon.svg)；Scale AI 明确开发的 suite；官方博客 hero 是抽象图表，站点 favicon 是 Scale AI，官方代码 README 无项目标。Labs 直接访问403，使用官方博客与论文索引复核。保留 Scale，不混用 SWE-bench 或 ModelAtlas 标。 |
| `swe-atlas-tw` | 平台／机构回退 | 平台／机构回退 | `scale-ai` / `scale-ai` | [来源1](https://scale.com/blog/swe-atlas-complete) · [来源2](https://github.com/scaleapi/SWE-Atlas) · [来源3](https://labs.scale.com/papers/sweatlas) · [来源4](https://labs.scale.com/leaderboard/sweatlas-tw) · [来源5](https://scale.com/favicon.svg)；Scale AI 明确开发的 suite；官方博客 hero 是抽象图表，站点 favicon 是 Scale AI，官方代码 README 无项目标。Labs 直接访问403，使用官方博客与论文索引复核。保留 Scale，不混用 SWE-bench 或 ModelAtlas 标。 |
| `swe-bench-multilingual` | 缺失 | 系列复用 | `swe-bench` | [来源1](https://www.swebench.com/) · [来源2](https://www.swebench.com/img/swe-llama.svg) · [来源3](https://github.com/SWE-bench/SWE-bench) · [来源4](https://github.com/SWE-bench/SWE-bench/blob/main/docs/guides/datasets.md)；官方统一榜单的 Verified / Multilingual / Multimodal 同品牌变体，页面 header 使用相同原始 llama。 |
| `swe-bench-multimodal` | 缺失 | 系列复用 | `swe-bench` | [来源1](https://www.swebench.com/) · [来源2](https://www.swebench.com/img/swe-llama.svg) · [来源3](https://github.com/SWE-bench/SWE-bench) · [来源4](https://github.com/SWE-bench/SWE-bench/blob/main/docs/guides/datasets.md)；官方统一榜单的 Verified / Multilingual / Multimodal 同品牌变体，页面 header 使用相同原始 llama。 |
| `swe-bench-pro` | 平台／机构回退 | 平台／机构回退 | `scale-ai` / `scale-ai` | [来源1](https://scale.com/blog/swe-bench-pro) · [来源2](https://labs.scale.com/blog/swe-bench-pro-v2) · [来源3](https://github.com/scaleapi/SWE-bench_Pro-os) · [来源4](https://huggingface.co/datasets/ScaleAI/SWE-bench_Pro) · [来源5](https://scaleapi.github.io/SWE-bench_Pro-os/) · [来源6](https://scale.com/favicon.svg)；Scale AI Pro 及 Hard 属于独立维护套件，非 SWE-bench 项目直接变体。官方项目/数据/博客无可核实独立 Logo，Labs 网页403。保留真实 Scale 机构标。 |
| `swe-bench-pro-hard-aa` | 平台／机构回退 | 平台／机构回退 | `artificial-analysis` / `artificial-analysis` | [来源1](https://artificialanalysis.ai/methodology/coding-agents-benchmarking) · [来源2](https://scale.com/blog/swe-bench-pro) · [来源3](https://github.com/scaleapi/SWE-bench_Pro-os) · [来源4](https://artificialanalysis.ai/img/logo-icon.svg)；硬件/任务筛选为 Artificial Analysis 的 Hard-AA 子集，不是 Scale 原版完整评测。官方 Pro 项目没有独立 Logo，不将普通 SWE-bench 误作 Scale。保留 AA 该适配评测主办方。 |
| `swe-bench-pro-v2` | 平台／机构回退 | 平台／机构回退 | `scale-ai` / `scale-ai` | [来源1](https://scale.com/blog/swe-bench-pro) · [来源2](https://labs.scale.com/blog/swe-bench-pro-v2) · [来源3](https://github.com/scaleapi/SWE-bench_Pro-os) · [来源4](https://huggingface.co/datasets/ScaleAI/SWE-bench_Pro) · [来源5](https://scaleapi.github.io/SWE-bench_Pro-os/) · [来源6](https://scale.com/favicon.svg)；Scale AI Pro 及 Hard 属于独立维护套件，非 SWE-bench 项目直接变体。官方项目/数据/博客无可核实独立 Logo，Labs 网页403。保留真实 Scale 机构标。 |
| `swe-bench-pro-v2-hard` | 平台／机构回退 | 平台／机构回退 | `scale-ai` / `scale-ai` | [来源1](https://scale.com/blog/swe-bench-pro) · [来源2](https://labs.scale.com/blog/swe-bench-pro-v2) · [来源3](https://github.com/scaleapi/SWE-bench_Pro-os) · [来源4](https://huggingface.co/datasets/ScaleAI/SWE-bench_Pro) · [来源5](https://scaleapi.github.io/SWE-bench_Pro-os/) · [来源6](https://scale.com/favicon.svg)；Scale AI Pro 及 Hard 属于独立维护套件，非 SWE-bench 项目直接变体。官方项目/数据/博客无可核实独立 Logo，Labs 网页403。保留真实 Scale 机构标。 |
| `swe-bench-verified` | 缺失 | 系列复用 | `swe-bench` | [来源1](https://www.swebench.com/) · [来源2](https://www.swebench.com/img/swe-llama.svg) · [来源3](https://github.com/SWE-bench/SWE-bench) · [来源4](https://openai.com/index/introducing-swe-bench-verified/)；官方 SWE-bench Logo 覆盖本官方 Verified leaderboard（不是仅由合作方 OpenAI 标识代替）；其他版本复用。 |
| `swe-bench-verified-avg3` | 缺失 | 系列复用 | `swe-bench` | [来源1](https://www.swebench.com/) · [来源2](https://www.swebench.com/img/swe-llama.svg) · [来源3](https://github.com/SWE-bench/SWE-bench) · [来源4](https://github.com/SWE-bench/SWE-bench/blob/main/docs/guides/datasets.md)；官方统一榜单的 Verified / Multilingual / Multimodal 同品牌变体，页面 header 使用相同原始 llama。 |
| `tau2-telecom` | 缺失 | 平台／机构回退 | `sierra` / `sierra` | [来源1](https://github.com/sierra-research/tau2-bench) · [来源2](https://taubench.com/) · [来源3](https://sierra.ai/using-our-brand) · [来源4](https://github.com/sierra-research) · [来源5](https://cdn.sanity.io/files/ca4jck6w/production/dd3efef2638cc8fc6635f6a27ac863c74cc49f2d.zip)；官方 README、论文与 leaderboard 确认 Sierra Research 维护；taubench.com 403，无独立标识；查官方品牌指南确认 Sierra 原生图形可识别，授权限制如实记录。 |
| `tax-agent-bench` | 平台／机构回退 | 平台／机构回退 | `vals-ai` / `vals-ai` | [来源1](https://www.vals.ai/benchmarks/tax_agent_bench) · [来源2](https://www.vals.ai/) · [来源3](https://www.vals.ai/benchmarks/vals_index_v2_2) · [来源4](https://www.vals.ai/favicon-dark.svg)；逐 benchmark 实际下载官方排行榜页面检查看到唯一 Vals AI 品牌（同样的 favicon、页眉和页脚）；另查 Vals 官方方法介绍，无单独图形；保留 Vals 平台回退。 |
| `terminal-bench-hard` | 平台／机构回退 | 系列复用 | `terminal-bench` | [来源1](https://artificialanalysis.ai/evaluations/terminalbench-hard) · [来源2](https://artificialanalysis.ai/methodology/intelligence-benchmarking?version=4.2) · [来源3](https://www.tbench.ai/) · [来源4](https://github.com/harbor-framework/terminal-bench) · [来源5](https://www.tbench.ai/fav.png)；AA 方法说明采用 Terminal-Bench-core hard 子集；是同系列评测而非 AA 自有品牌，复用官方 Terminal-Bench 系列图形，保留实际成绩执行方不变。 |
| `terminal-bench-science-v0.1` | 独立项目标识 | 独立项目标识 | `terminal-bench-science` | [来源1](https://www.terminal-bench-science.ai/) · [来源2](https://www.terminal-bench-science.ai/favicon.svg?v=7) · [来源3](https://www.tbench.ai/news/terminal-bench-science-0-1) · [来源4](https://terminal-bench-science.ai/favicon.svg?v=7)；官方独立项目 favicon SVG 实际下载，图形与现有 SVG 一致；不替换原生标识；同版本不同评分定义复用。 |
| `terminal-bench-science-v0.1-accuracy` | 系列复用 | 系列复用 | `terminal-bench-science` | [来源1](https://www.terminal-bench-science.ai/) · [来源2](https://www.terminal-bench-science.ai/favicon.svg?v=7) · [来源3](https://www.tbench.ai/news/terminal-bench-science-0-1) · [来源4](https://terminal-bench-science.ai/favicon.svg?v=7)；官方独立项目 favicon SVG 实际下载，图形与现有 SVG 一致；不替换原生标识；同版本不同评分定义复用。 |
| `terminal-bench-science-v0.1-pass1` | 系列复用 | 系列复用 | `terminal-bench-science` | [来源1](https://www.terminal-bench-science.ai/) · [来源2](https://www.terminal-bench-science.ai/favicon.svg?v=7) · [来源3](https://www.tbench.ai/news/terminal-bench-science-0-1) · [来源4](https://terminal-bench-science.ai/favicon.svg?v=7)；官方独立项目 favicon SVG 实际下载，图形与现有 SVG 一致；不替换原生标识；同版本不同评分定义复用。 |
| `terminal-bench-v2.0` | 系列复用 | 系列复用 | `terminal-bench` | [来源1](https://www.tbench.ai/) · [来源2](https://www.tbench.ai/fav.png) · [来源3](https://github.com/harbor-framework/terminal-bench) · [来源4](https://github.com/harbor-framework/terminal-bench-1)；当前官网 logo 头部仅文字，官方 512px PNG favicon 同现有 traced 图形一致；无官方原生 SVG 发现。保留当前兼容路径及现有高质量图形，原始 PNG 已留待评估；系列各定义复用。 |
| `terminal-bench-v2.0-accuracy` | 系列复用 | 系列复用 | `terminal-bench` | [来源1](https://www.tbench.ai/) · [来源2](https://www.tbench.ai/fav.png) · [来源3](https://github.com/harbor-framework/terminal-bench) · [来源4](https://github.com/harbor-framework/terminal-bench-1)；当前官网 logo 头部仅文字，官方 512px PNG favicon 同现有 traced 图形一致；无官方原生 SVG 发现。保留当前兼容路径及现有高质量图形，原始 PNG 已留待评估；系列各定义复用。 |
| `terminal-bench-v2.1` | 系列复用 | 系列复用 | `terminal-bench` | [来源1](https://www.tbench.ai/) · [来源2](https://www.tbench.ai/fav.png) · [来源3](https://github.com/harbor-framework/terminal-bench) · [来源4](https://github.com/harbor-framework/terminal-bench-1)；当前官网 logo 头部仅文字，官方 512px PNG favicon 同现有 traced 图形一致；无官方原生 SVG 发现。保留当前兼容路径及现有高质量图形，原始 PNG 已留待评估；系列各定义复用。 |
| `terminal-bench-v2.1-accuracy` | 系列复用 | 系列复用 | `terminal-bench` | [来源1](https://www.tbench.ai/) · [来源2](https://www.tbench.ai/fav.png) · [来源3](https://github.com/harbor-framework/terminal-bench) · [来源4](https://github.com/harbor-framework/terminal-bench-1)；当前官网 logo 头部仅文字，官方 512px PNG favicon 同现有 traced 图形一致；无官方原生 SVG 发现。保留当前兼容路径及现有高质量图形，原始 PNG 已留待评估；系列各定义复用。 |
| `terminal-bench-v2.1-pass1` | 系列复用 | 系列复用 | `terminal-bench` | [来源1](https://www.tbench.ai/) · [来源2](https://www.tbench.ai/fav.png) · [来源3](https://github.com/harbor-framework/terminal-bench) · [来源4](https://github.com/harbor-framework/terminal-bench-1)；当前官网 logo 头部仅文字，官方 512px PNG favicon 同现有 traced 图形一致；无官方原生 SVG 发现。保留当前兼容路径及现有高质量图形，原始 PNG 已留待评估；系列各定义复用。 |
| `terminal-bench-v3.0-pass1` | 系列复用 | 系列复用 | `terminal-bench` | [来源1](https://www.tbench.ai/) · [来源2](https://www.tbench.ai/fav.png) · [来源3](https://github.com/harbor-framework/terminal-bench) · [来源4](https://github.com/harbor-framework/terminal-bench-1)；当前官网 logo 头部仅文字，官方 512px PNG favicon 同现有 traced 图形一致；无官方原生 SVG 发现。保留当前兼容路径及现有高质量图形，原始 PNG 已留待评估；系列各定义复用。 |
| `terminal-bench-v4` | 系列复用 | 系列复用 | `terminal-bench` | [来源1](https://www.tbench.ai/) · [来源2](https://www.tbench.ai/fav.png) · [来源3](https://github.com/harbor-framework/terminal-bench) · [来源4](https://github.com/harbor-framework/terminal-bench-1)；当前官网 logo 头部仅文字，官方 512px PNG favicon 同现有 traced 图形一致；无官方原生 SVG 发现。保留当前兼容路径及现有高质量图形，原始 PNG 已留待评估；系列各定义复用。 |
| `terminal-bench-v4.0.0-accuracy` | 系列复用 | 系列复用 | `terminal-bench` | [来源1](https://www.tbench.ai/) · [来源2](https://www.tbench.ai/fav.png) · [来源3](https://github.com/harbor-framework/terminal-bench) · [来源4](https://github.com/harbor-framework/terminal-bench-1)；当前官网 logo 头部仅文字，官方 512px PNG favicon 同现有 traced 图形一致；无官方原生 SVG 发现。保留当前兼容路径及现有高质量图形，原始 PNG 已留待评估；系列各定义复用。 |
| `terminal-bench-v4.0.0-pass1` | 系列复用 | 系列复用 | `terminal-bench` | [来源1](https://www.tbench.ai/) · [来源2](https://www.tbench.ai/fav.png) · [来源3](https://github.com/harbor-framework/terminal-bench) · [来源4](https://github.com/harbor-framework/terminal-bench-1)；当前官网 logo 头部仅文字，官方 512px PNG favicon 同现有 traced 图形一致；无官方原生 SVG 发现。保留当前兼容路径及现有高质量图形，原始 PNG 已留待评估；系列各定义复用。 |
| `terminal-bench-v4.1` | 独立项目标识 | 独立项目标识 | `terminal-bench` | [来源1](https://www.tbench.ai/) · [来源2](https://www.tbench.ai/fav.png) · [来源3](https://github.com/harbor-framework/terminal-bench) · [来源4](https://github.com/harbor-framework/terminal-bench-1)；当前官网 logo 头部仅文字，官方 512px PNG favicon 同现有 traced 图形一致；无官方原生 SVG 发现。保留当前兼容路径及现有高质量图形，原始 PNG 已留待评估；系列各定义复用。 |
| `toolathlon` | 缺失 | 独立项目标识 | `toolathlon` | [来源1](https://github.com/hkust-nlp/Toolathlon) · [来源2](https://toolathlon.xyz/introduction) · [来源3](https://raw.githubusercontent.com/hkust-nlp/Toolathlon/main/assets/toolathlon.svg) · [来源4](https://github.com/hkust-nlp/Toolathlon/blob/main/LICENSE) · [来源5](https://huggingface.co/datasets/hkust-nlp/Toolathlon)；README 明示 Toolathlon Logo；官方站点 favicon 与字标矢量中的独立扳手/螺丝刀图形一致，提取原组三段路径。Verified 是该项目正式版本，共用标识。 |
| `toolathlon-pass1` | 缺失 | 系列复用 | `toolathlon` | [来源1](https://github.com/hkust-nlp/Toolathlon) · [来源2](https://toolathlon.xyz/introduction) · [来源3](https://raw.githubusercontent.com/hkust-nlp/Toolathlon/main/assets/toolathlon.svg) · [来源4](https://github.com/hkust-nlp/Toolathlon/blob/main/LICENSE) · [来源5](https://huggingface.co/datasets/hkust-nlp/Toolathlon)；README 明示 Toolathlon Logo；官方站点 favicon 与字标矢量中的独立扳手/螺丝刀图形一致，提取原组三段路径。Verified 是该项目正式版本，共用标识。 |
| `toolathlon-verified` | 缺失 | 系列复用 | `toolathlon` | [来源1](https://github.com/hkust-nlp/Toolathlon) · [来源2](https://toolathlon.xyz/introduction) · [来源3](https://raw.githubusercontent.com/hkust-nlp/Toolathlon/main/assets/toolathlon.svg) · [来源4](https://github.com/hkust-nlp/Toolathlon/blob/main/LICENSE) · [来源5](https://huggingface.co/datasets/hkust-nlp/Toolathlon)；README 明示 Toolathlon Logo；官方站点 favicon 与字标矢量中的独立扳手/螺丝刀图形一致，提取原组三段路径。Verified 是该项目正式版本，共用标识。 |
| `toolathlon-verified-pass1` | 缺失 | 系列复用 | `toolathlon` | [来源1](https://github.com/hkust-nlp/Toolathlon) · [来源2](https://toolathlon.xyz/introduction) · [来源3](https://raw.githubusercontent.com/hkust-nlp/Toolathlon/main/assets/toolathlon.svg) · [来源4](https://github.com/hkust-nlp/Toolathlon/blob/main/LICENSE) · [来源5](https://huggingface.co/datasets/hkust-nlp/Toolathlon)；README 明示 Toolathlon Logo；官方站点 favicon 与字标矢量中的独立扳手/螺丝刀图形一致，提取原组三段路径。Verified 是该项目正式版本，共用标识。 |
| `vals-finance-index-v1` | 平台／机构回退 | 平台／机构回退 | `vals-ai` / `vals-ai` | [来源1](https://www.vals.ai/benchmarks/finance_index) · [来源2](https://www.vals.ai/) · [来源3](https://www.vals.ai/benchmarks/vals_index_v2_2) · [来源4](https://www.vals.ai/favicon-dark.svg)；逐 benchmark 实际下载官方排行榜页面检查看到唯一 Vals AI 品牌（同样的 favicon、页眉和页脚）；另查 Vals 官方方法介绍，无单独图形；保留 Vals 平台回退。 |
| `vals-index-v2.2` | 平台／机构回退 | 平台／机构回退 | `vals-ai` / `vals-ai` | [来源1](https://www.vals.ai/benchmarks/vals_index) · [来源2](https://www.vals.ai/) · [来源3](https://www.vals.ai/benchmarks/vals_index_v2_2) · [来源4](https://www.vals.ai/favicon-dark.svg)；逐 benchmark 实际下载官方排行榜页面检查看到唯一 Vals AI 品牌（同样的 favicon、页眉和页脚）；另查 Vals 官方方法介绍，无单独图形；保留 Vals 平台回退。 |
| `vals-index-v2.3` | 平台／机构回退 | 平台／机构回退 | `vals-ai` / `vals-ai` | [来源1](https://www.vals.ai/benchmarks/vals_index) · [来源2](https://www.vals.ai/) · [来源3](https://www.vals.ai/benchmarks/vals_index_v2_2) · [来源4](https://www.vals.ai/favicon-dark.svg)；逐 benchmark 实际下载官方排行榜页面检查看到唯一 Vals AI 品牌（同样的 favicon、页眉和页脚）；另查 Vals 官方方法介绍，无单独图形；保留 Vals 平台回退。 |
| `vals-legal-index-v1` | 平台／机构回退 | 平台／机构回退 | `vals-ai` / `vals-ai` | [来源1](https://www.vals.ai/benchmarks/legal_index) · [来源2](https://www.vals.ai/) · [来源3](https://www.vals.ai/benchmarks/vals_index_v2_2) · [来源4](https://www.vals.ai/favicon-dark.svg)；逐 benchmark 实际下载官方排行榜页面检查看到唯一 Vals AI 品牌（同样的 favicon、页眉和页脚）；另查 Vals 官方方法介绍，无单独图形；保留 Vals 平台回退。 |
| `vals-science-index-v1` | 平台／机构回退 | 平台／机构回退 | `vals-ai` / `vals-ai` | [来源1](https://www.vals.ai/benchmarks/science_index) · [来源2](https://www.vals.ai/) · [来源3](https://www.vals.ai/benchmarks/vals_index_v2_2) · [来源4](https://www.vals.ai/favicon-dark.svg)；逐 benchmark 实际下载官方排行榜页面检查看到唯一 Vals AI 品牌（同样的 favicon、页眉和页脚）；另查 Vals 官方方法介绍，无单独图形；保留 Vals 平台回退。 |
| `vending-bench-v2` | 缺失 | 平台／机构回退 | `andonlabs` / `andonlabs` | [来源1](https://andonlabs.com/evals/vending-bench-2) · [来源2](https://andonlabs.com/join) · [来源3](https://github.com/AndonLabs) · [来源4](https://pion.andonlabs.com/legal/terms) · [来源5](https://avatars.githubusercontent.com/u/145998633?v=4&s=512)；官网发布者及官方加入页面确认 Andon Labs 的自有评测，项目未确认独立标识；直连 403，只采官方 GitHub 组织图形，不使用第三方猜测。 |
| `vibe-code-bench-1-100-v1.1` | 平台／机构回退 | 平台／机构回退 | `vals-ai` / `vals-ai` | [来源1](https://www.vals.ai/benchmarks/vcb-1-100-v1-1) · [来源2](https://www.vals.ai/) · [来源3](https://www.vals.ai/benchmarks/vals_index_v2_2) · [来源4](https://www.vals.ai/favicon-dark.svg)；逐 benchmark 实际下载官方排行榜页面检查看到唯一 Vals AI 品牌（同样的 favicon、页眉和页脚）；另查 Vals 官方方法介绍，无单独图形；保留 Vals 平台回退。 |
| `vibe-code-bench-v1.1` | 平台／机构回退 | 平台／机构回退 | `vals-ai` / `vals-ai` | [来源1](https://www.vals.ai/benchmarks/vibe-code) · [来源2](https://www.vals.ai/) · [来源3](https://www.vals.ai/benchmarks/vals_index_v2_2) · [来源4](https://www.vals.ai/favicon-dark.svg)；逐 benchmark 实际下载官方排行榜页面检查看到唯一 Vals AI 品牌（同样的 favicon、页眉和页脚）；另查 Vals 官方方法介绍，无单独图形；保留 Vals 平台回退。 |
| `video-mme` | 缺失 | 独立项目标识 | `video-mme` | [来源1](https://video-mme.github.io/home_page.html) · [来源2](https://video-mme.github.io/static/images/video-mme.png) · [来源3](https://github.com/MME-Benchmarks/Video-MME)；官网同一 PNG 同时为 favicon 和标题图标，另有官方 GitHub 项目链接。 |
| `webarena-avg5` | 缺失 | 系列复用 | `webarena` | [来源1](https://webarena.dev/) · [来源2](https://webarena.dev/og/) · [来源3](https://github.com/web-arena-x/web-arena-x.github.io/blob/master/index.html) · [来源4](https://github.com/web-arena-x/webarena) · [来源5](https://webarena.dev/static/images/webarena-logo.png)；官方项目集 WebArena-x 首页图标 WA 代表 WebArena 系列，原始 WebArena 路由明确从首页进入；原 favicon 404；选原图形系列标识而非主办单位。 |
| `wide-search` | 缺失 | 平台／机构回退 | `bytedance-seed` / `bytedance-seed` | [来源1](https://widesearch-seed.github.io/) · [来源2](https://github.com/ByteDance-Seed/WideSearch) · [来源3](https://seed.bytedance.com/en/) · [来源4](https://github.com/anomalyco/models.dev/blob/d725998cca8cc05d35d4681e02c37ca1e0a224a3/labs/bytedance-seed/logo.svg)；项目官网仅纯文字、流程图；官方仓库递归 tree 无 Logo 或 favicon。ByteDance Seed 官方研发项目且机构品牌已存在，复用准确机构回退。 |
| `zerobench` | 缺失 | 独立项目标识 | `zerobench` | [来源1](https://zerobench.github.io/) · [来源2](https://zerobench.github.io/assets/figures/zerobench_logo2.png) · [来源3](https://github.com/jonathan-roberts1/zerobench)；官方 favicon/og:image/tw:image 都同一图；官方项目代码未确认更高分辨率原图，111×154 真实透明标识仍高于 48px。 |

### 仍缺失的定义（7 项）

- `gpqa`：官方论文、作者仓库、数据卡及作者项目页均无独立标志；个人维护、多机构作者，NYU 仅为档案收录，不足以认定官方主办品牌，故不使用 Google/NYU/HF 等 Logo。
- `gpqa-diamond`：官方论文、作者仓库、数据卡及作者项目页均无独立标志；个人维护、多机构作者，NYU 仅为档案收录，不足以认定官方主办品牌，故不使用 Google/NYU/HF 等 Logo。
- `gpqa-diamond-pass1`：官方论文、作者仓库、数据卡及作者项目页均无独立标志；个人维护、多机构作者，NYU 仅为档案收录，不足以认定官方主办品牌，故不使用 Google/NYU/HF 等 Logo。
- `math`：官方原论文及源仓库均无独立图标（仓库37文件无Logo）；EleutherAI和其他第三方托管不能作为主办方，作者后来的雇主亦不映射。
- `mmlu-redux`：原仓库673文件未找到Logo；HF组图为风景/狗插画，不能独立核验为正式品牌Logo，大学机构目录不能据任职关系硬映射。
- `scicode`：官网 favicon 是 MkDocs Material 默认书本 icon（生成器明确 mkdocs-material，默认 assets/images/favicon.png），不是项目标；官方 GitHub/HF/论文无独立 Logo，多机构作者未证实单一主办方，不回退 Artificial Analysis 或 Princeton HAL 后续榜单。
- `screenspot-pro`：仓库树没有 logo/favicon/icon，仅论文与样本截图，HF 发布者个人账号不是标识。作者机构不证明主办方，不用 GitHub/HF 图标。

后续新定义按同一顺序核验；是否在 Android 展示不影响收录。仅当找到可信官方标志或明确维护机构时补充，未知保持缺失。
