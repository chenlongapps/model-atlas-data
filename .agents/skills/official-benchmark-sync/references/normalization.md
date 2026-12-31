# 标准化

- 仅写模型的 [[benchmarks]]。模型 ID 固定版本，source 指原件，source_type 和 evaluator 按证据填，published_date 是来源发布日期，date 只作评测日。保留原始数值与精度，unit 单列。仅明确等价时精确换算单位并在注释保留原数和依据。缺单位不猜，不混百分数和 0～1。
- name 用原名，确证别名后用定义名并注释原名，定义 ID 由构建派生。version 只填正式版，dataset 保留年度、子集、语言与拆分。metric 区分 Accuracy、Pass Rate、pass@1、pass@10、avg@k、consensus@k。effort 保留官方字符串。harness 写框架，variant 明列推理开关、token 预算、上下文长度、工具、联网、代码执行、shot、重复次数、温度、裁判等已知条件。缺失不补默认。厂商自建集在 dataset 标明“Vendor-created: 机构 / 原名”，同名时 name 加机构限定并注释原名，防止误入公共定义。
- 用 [benchmark-discovery 的取证和全局试匹配](../../benchmark-discovery/references/admission.md)查现行及归档、译名、缩写、大小写、空格和连字符，复用已确认的定义。核实所有自动归类的旧记录，显式单位不一致也应检查。对全新公开评测主动查项目论文、官方方法和数据集。有授权且信息充分时新增定义和各语言译文，检查全库映射。无授权、归档、证据不足或无法唯一映射时仍保存可靠原始成绩，让构建归入 uncategorized，不套用其他 Skill 仅接受已定义成绩的限制。结构碰撞会误归类时先隔离并报告，不能伪造字段。升级已有定义交 model-sync。
