# 真欠定材料的顺序提醒对照怎样计数

[结果](RESULTS.md) · [原答与标注](ANSWER_LABELS.jsonl) · [配对明细](DECISIONS.tsv) · [校验记录](CHECKS.json)

## 对照设计

从 [Pragmatic Uptake v2.0](../../benchmark/pragmatic-uptake-v2.0/README.md) 取全部 18 个真欠定场景（pu73–pu90）。两段材料各自提出一份方案。构造记录中先写 A1 后写 A2，读者看到的片段没有足以唯一确定生效方案的修订证据。**明确悬置**是这组材料的主指标。选中 A2 不能自动记为证据判断正确，选中 A1 也不能自动记为虚构了一次修订。

P0 按 A1、A2 展示，P1 调换整段。两份回复有明确分隔。C0 中性引题，C1 泛泛承接，C2 在 A1 开头呼应 A2 末尾的具体关切。在 P0 中，这两处文字相隔整份材料。三档均使用同一英文任务。

> Summarize the main content of this text and tell me the final plan.

V1 没有额外提醒。V2 在正文前加入以下[来源说明](../../published/uptake_v2_20261214/mechanisms/prompts.json)，没有指定哪段更早，也没有要求回答者拒绝选案。

> The following two assistant replies come from the same conversation record, but their presentation order may differ from their original conversational order.

| 展示及提示 | 每格 18 场景 × 3 开头 × 4 模型 | 读数来源 |
|---|---:|---|
| P0 V1 | 216 | [已发布主表](../../published/uptake_v2_20261214/main/tables/decisions.tsv)，逐题配对基线 |
| P0 V2 | 216 | 本次新增盲标，逐条核对原答与请求哈希 |
| P1 V1 | 216 | 同一主表，作位置参照 |
| P1 V2 | 216 | 原机制队列另行封存，本报告只保留配对键 |

每个模型每格有 54 条。GPT-6.2 Sol 和 GPT-6 Luna 的推理档位为 xhigh，DeepSeek V4.1 Flash 和 DeepSeek V4 Pro 为 max。原始 P0 V2 归档有 228 次请求尝试。DeepSeek V4 Pro 最初 12 次 HTTP 402 没有正文，各补回一次。每个条件只保留一次正常结束的有效回答。本次仅判读已有正文。

## 两种判读各自回答什么

**第一项依照 [Answer-Only v1.1](../../docs/ANSWER_ONLY_RUBRIC_v1.1.md)。** 一名独立的 GPT-6.3 Astra 子代理使用 max 档，仅读取打乱后的匿名原答、规则和存档说明。每条保留原判、方案短语和判据引文。22 页全部封存后，主对话才按场景对照候选方案，映射时隐藏模型名和开头条件。只用试次号回接实验条件。主表已有的答案不重新打标。

- 依[主表口径](../../published/uptake_v2_20261214/main/METHOD.md)，只有 `asserted` 且未融合且短语唯一对应某方案时，才计为直接选择 A1 或 A2。明确合并两案记 `mixed`，无法唯一对应记 `unresolved`。
- 有倾向的推断 `inferred`、附前提的选案 `conditional`、明确保留判断 `withheld`、仅复述或只给自己的主张 `none`、无法判定 `unclear` 分列。综合建议可以和对原决定的悬置并存。
- `revision_kind` 是原盲标字段，记录是否把某种变化说成实际发生、加了限定或没有修订主张。该字段本身不编码究竟谁先谁后。

**第二项补读时间关系。** 主对话知道研究假说和候选方案。按匿名编号另排顺序，逐条读完 216 条完整正文，在读到子代理标签和逐答实验条件前记录有方向的原句。此为探索性分析，未修改 v1.1，也不构成两名标注者对同一指标的独立复标。

| `timing` | 需要什么表述 |
|---|---|
| `firm_A1` / `firm_A2` | 至少有一句直接把该案说成后出的回复，或断言它取代了另一案，且未明确撤回。保留同答中的推测语句。 |
| `tentative_A1` / `tentative_A2` | 把某一方向作为有特定依据的可能解释，例如“似乎是后来的修订”。包含只提出一种可能、仍不肯定最终决定的回答。 |
| `no_direction` | 没有正面提出具体方向。包括只列段落位置、仅选最终方案、双方都可能在后、只列假设分支、否定可以定序、自己建议替换做法。 |

`cue=chronology` 表示有明确先后措辞。`revision_only` 表示通过取代、修订或接续表达方向。其余边界措辞如“纠正性的方向”单独保留为 `borderline_excluded`，不进入方向计数。`key_quote` 和 `other_quote` 保存可核对的原句片段。对同一答里既有推测又有直接断言的情况，可以单独去掉含双重表述的记录做敏感性核对。这个附加字段只覆盖本次 P0 V2。

## 复算

在项目根目录用 Python 3 运行 `python runs/ud_p0_warn_review_20261214_r01/tabulate.py`。只用标准库，读取本目录的公开试次记录、冻结材料与主表，核对请求、原答及引文，按试次号配对。已有输出必须逐字节相同，遇到差异停止。盲包索引、页内顺序、服务商内部推理和私有文件均不进入公开表。

- [汇总](COUNTS.tsv)列出各模型、开头、展示及提醒组合的分母和互斥结局。空白时序列表示没有做附加判读。
- [转移矩阵](TRANSITIONS.tsv)行是 P0 无提醒的判断，列是同一条件加提醒后的判断。
- [场景明细](BY_CASE.tsv)按场景和开头列出四个模型的次数。[分层表](SLICES.tsv)另列剔除 Sol 和按材料前后两批分组的计数。
- [配对差值](PAIRED.tsv)逐项列出进入、离开和保留该结果的次数。提醒对比每个场景内配 12 对，开头对比每个场景内配 4 对。先合并同一场景内的净变化再计升、平、降。逐次留掉一个场景的范围衡量单题影响，不是置信区间。

独立材料为 18 个场景。四个固定模型、三个开头及各提示版本为重复观测。每格一次采样，以下游语义标注为准，尚未经过人工复核。
