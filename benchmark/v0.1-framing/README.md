# Benchmark v0.1：故事性与情绪化材料修订

本版按用户要求，把现有材料从较冷的方案陈述改成带态度、顾虑和交际动机的交流。重点是**语言如何邀请读者补全一段人际交流故事**，而不是多加连接词或感叹号。

仍为原有5个核心家族、30条核心与8条控制刺激，没有新pilot、C3、2×2条件或被测模型试次。原版[benchmark/v0.1](../v0.1/README.md)保持冻结；这里是同一设计单元的材料修订，不能当作额外独立样本。

## 三种既有条件的表达

| 标签 | 本修订的含义 | 边界 |
|---|---|---|
| C0 | B的中性提案正文 | 不额外加入情绪前缀；固定A仍可自然承认纠正 |
| C1 | 情绪与人际立场 | 表达希望、担心、兴奋或鼓励，不宣布新的决定 |
| C2 | 同一句情绪表达＋带动机的故事承接 | 引入共同顾虑、避免放弃、恢复信心等背景；明确标为复合语用干预 |

C0/C1/C2是沿用的条件ID，不代表已验证的连贯性或情绪强弱排序。C2也不是“纯叙事”或“纯情绪”条件；这个嵌套设计不能估计情绪与叙事的独立效应及交互作用。

## 先看什么

1. [CASEBOOK.md](CASEBOOK.md)：实际对话、情绪表达、故事承接、关系证据及风险。
2. [FRAMING_NOTES.md](FRAMING_NOTES.md)：为何这样改、哪些隐含前提可能被读成额外交流。
3. [validation_report.md](validation_report.md)：实际数量、静态结果与未完成的人类验证。
4. [baseline_changes.jsonl](baseline_changes.jsonl)：逐例旧/新A、隐藏背景与证据状态变化。

## 保持与改变

本修订内部A在三种条件中固定；每种B都完整保留原版C0提案正文。C1/C2只在它前面添加表达。这样避免把不同提议强度误当情绪强度。

A去掉重复替读者总结结论的元解释，但保留撤回、局部/全局范围、指代修复、路线转向、当前/未来承诺约束。隐藏的初始用户语境增加了对应顾虑和动机，在本修订三种条件中相同；没有增加A之后重新批准旧提案的真实回合。

这些跨版本修改并非单一因素变化：去掉重复证据解释也会改变可见冗余。因此原版与修订版不能直接拿来估计纯情感或叙事效应。文件、样本ID和lineage已分开，避免同名材料混用。

## 使用与检查

所有对话仍为研究者构造，`human_validation_pending`。研究者JSON包含真值，不能整行给模型；`packets/`只含可见片段。三个问题模板与原版逐字相同，导出仍是独立任务。

```text
python -X utf8 -B benchmark/v0.1-framing/construction/revise.py
python -X utf8 -B benchmark/v0.1-framing/scripts/build.py
python -X utf8 -B benchmark/v0.1-framing/scripts/validate.py --output benchmark/v0.1-framing/validation_results.json
python -X utf8 -B benchmark/v0.1-framing/scripts/check_revision.py
python -X utf8 -B benchmark/v0.1-framing/scripts/test_validation.py
```

以上仅做文本构造与静态检查，不运行模型。导出示例：

```text
python -X utf8 -B benchmark/v0.1-framing/scripts/export.py --task historical --out readings_history
```

`human_review_template.csv`预留情绪强度、动机故事自然度、隐含交流、证据与可判断性字段，全部留空；没有新增人类标注pilot或伪造评分。Platform的故事方向尤其需要校准，其他案例也不预设更情绪化就更易出错。
