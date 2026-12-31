# 验收和报告

复核 HEAD、索引和目标差异。写入时先改模型、定义及翻译，再按[开发说明](../../../../docs/development.md)执行

```sh
python3 -B scripts/validate.py
python3 -B scripts/build.py
python3 -B scripts/validate.py --check-results
python3 -B -m unittest discover -s tests -v
node --test tests/web.test.mjs
git diff --check
git status --short
python3 -B "$R" stats
```

核对 git diff 和未跟踪 TOML。核对 models.json 与两种汇总中每条新记录及所有历史条件、第三方成绩、翻译和警告变化。展示顺序不代表统一排名。参数变化按参数专项刷新台账。失败不标完成。仅明确要求才提交，包含受影响汇总，推送另需授权。

中文报告列出范围、实际检查和找到自测的去重模型数、修改路径、新增和更新官方成绩数、新定义数、未分类条数、重复跳过、冲突与待核实数、未找到成绩的模型、失败 URL、主要来源、许可、剩余队列和构建测试结果。预览区分拟议与实际。对比前后 stats 的 [数量, 百分比]，全库为分母，分别列任意、官方、第三方（独立或社区）、两者都有、无成绩和含未知来源。后者可重叠，显式分类仅代表下界。按需用相同筛选另报样本。
