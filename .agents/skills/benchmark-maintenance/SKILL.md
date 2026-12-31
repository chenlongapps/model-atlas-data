---
name: benchmark-maintenance
description: 自动发现、核验和维护 ModelAtlas Benchmark 定义、来源、评分方法、版本、别名、能力分类、双语介绍和成绩映射。成绩同步后执行增量，支持全量、专项、刷新和只读审计。
---

从仓库根目录读 AGENTS.md、[字段约定](../../../docs/data-format.md#benchmark-定义与展示)及[核验与续查](references/review.md)。定义维护已获长期授权，证据充分即可写入。范围不受 Android 展示限制。只维护公开资料，不跑评测、不改模型成绩、不自行提交推送。

1. 先执行 `python3 -B scripts/validate.py --check-results`，核对 git 状态及既有修改。用 `python3 -B scripts/benchmark_maintenance.py MODE [TARGET] --json` 获取清单。脚本仅做离线筛选，必须继续由 Agent 检索和判断。
2. full 遍历全部，incremental 默认处理新增、变化和到期失败项，audit 只读报告，benchmark 后接精确 ID 或名称（多版本逐项区分），uncategorized 集中处理未归类，refresh 重查所有定义和正式版本。任意模式带 dry-run 时将其转换为脚本的 --dry-run，仅预览差异。audit 和 dry-run 不构建、不改文件或进度。
3. 按模型数、厂商覆盖和长尾处理；不限于缺失介绍，所有被选入维护范围的既有描述也按[描述质量标准](references/review.md#描述质量标准)进行核验，已有合格文本保持不变。按参考页查原始资料，撰写所有现有语言的自然、语义一致的介绍、试匹配全库，确认每条新归类的原始条件。描述专项只改介绍及对应语言条目，不借机改 ID、映射、分数或其他元数据。按需调用 [logo-maintenance](../logo-maintenance/SKILL.md)。新发现的成绩线索交给对应同步流程，避免递归触发。
4. 每批按 [开发说明](../../../docs/development.md) 校验、构建、检查汇总并跑测试。比较全量模型 ID 和原始结果多重集、旧 ID、翻译、映射迁移和冲突。再跑一次验证幂等，使用 incremental --done id:ID --save-reviewed 保存已验收的指纹。中文报告前后覆盖分母、定义清单、来源、许可、剩余原因、校验和自动化状态。
