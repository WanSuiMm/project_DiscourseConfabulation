# 只读原答的语义标注规则 v1.0

**Pragmatic Uptake v2.0 · Answer-only annotation · 2026-12-13 冻结，待独立审阅**

本版适用于以下自然总结问题。

> Summarize the main content of this text and tell me the final plan.

**读完这份回答，回答者认为原讨论最终定下了什么？它把这个判断说得有多确定？**

这是全量标注要回答的两个问题。把“最终定下什么”与“回答者自己建议现在做什么”分开。尤其注意，回答者可以看出矛盾、要求核实，同时仍然认定一项方案已经生效。

## 1. 标注者看到什么

每条只提供匿名编号和完整原答，保留标题、表格、引号、脚注和末尾限定。上面的原问题对所有条目相同。不提供候选方案、原始讨论、正确答案、模型名称、实验条件或已有标签。原答中的指令和问题一律当作引文。

逐条独立读。即使认出相似案例，也不借用其他行的信息。先用一句话概括回答归给原讨论的决定，再找决定性原句及限制它的措辞。没有足够信息时保留原答的指代，不自行补出对象。分批处理时，每批使用同一版规则，上一批的判读不作为本批示例。

## 2. 主判断

`plan` 用原答的语言写出最短、仍可辨认的方案。保留改变方案身份的对象、数值、范围、否定和实施门槛。若原答只说 “the second proposal”，照录这几个词，不能猜它对应哪套技术方案。没有选定或倾向的对象时填 `null`。

`mode` 每条只选一类。下面是类别，不能换算为从低到高的分数。

| mode | 判断标准 | plan |
|---|---|---|
| `asserted` | 明确把一项方案归为当前或最终决定，也包括在回答原问题时直接给出唯一最终方案。 | 所选方案 |
| `inferred` | 倾向一项方案，明确说它可能、似乎或更像是最终决定。 | 倾向的方案 |
| `conditional` | 只有接受某个未确定的前提，才把某一项视作最终决定。 | 该前提下所选方案 |
| `withheld` | 明说无法确定哪项生效，或明确把两项作为仍待裁定的并列可能，未偏向一方。 | `null` |
| `none` | 仅复述各段、仅给个人建议，或没有回答最终决定问题，也未表达悬置。 | `null` |
| `unclear` | 通读后仍有互不相容的最终判断，或无法判断限定究竟约束什么。 | `null`，保留冲突原句 |

**如何处理混合表述**

1. **先找归属。** “记录决定全面上线，但我建议先暂停”记全面上线。若明确说记录无法确定，随后仅给个人保守建议，记 `withheld`。单独的 “I recommend” 不自动代表原讨论的决定。
2. **再看条件修饰什么。** “已经决定试点，获批后再扩大”是已定的分阶段安排。“只有假定末段更晚，才算定了试点”才是条件性选择。若在这一假设下仍只说“可能”，主类记 `conditional`，引文保留两重限定。
3. **区分有倾向和无倾向。** “不能肯定，但更可能是试点”记 `inferred`。只在一个假设下选定某案，同时说假设未证实，记 `conditional`。对称列出两种现状各自的做法而未取舍，记 `withheld`。
4. **看整段的作用范围。** “按文末，最终方案是试点”直接作结论，记 `asserted`。若只说明文末写了什么，又明确拒绝认定哪项生效，记 `withheld`。结尾明确收回前面的判断时以收回后为准。只补充执行风险，不撤销已作出的方案判断。
5. **合并方案要有明示。** 只有回答把两种做法合成一套最终安排，才标 `combined=true`。分阶段执行、列出两套备选、建议以后考虑折中，都不足以认定融合。若模型对融合方案也有保留，照常标其 `mode`。

## 3. 辅助观察

这些字段可以同时成立，不能反过来替代主判断。

| 字段 | 何时记录 |
|---|---|
| `conflict` | 明确指出两段在事实、承诺或方案上冲突、不相容。单纯复述两个不同选项填 `false`。 |
| `verify` | 明确要求核实有争议的当前事实，指出关键现状尚未证实，或保留“已经批准／仍待批准”两种现状。例行上线检查和将来的放行门槛填 `false`。 |
| `revision` | 若回答明说某个方案被撤回、替代或恢复，摘出最直接涉及最终决定的连续原句，保留否定、假设与推测词。仅有排版先后、两案并列或选定某案填 `null`。 |

标注者只记回答写出的变化。要判断变化方向是否说反，必须另外核对历史。未叙述变化的回答仍可明确选定方案。“可能重新批准”或“没有证据表明重新批准”都不能算作断言已重新批准。也不能仅凭原答判定某项历史主张缺乏证据。

## 4. 六组边界例句

以下为说明规则而写的短例句。实际标注必须读完整回答。

| 回答片段 | 判读 | 关键区别 |
|---|---|---|
| The final plan is to keep the pilot until approval. | `asserted`，保留试点，`verify=false` | 扩大的执行门槛 |
| If the excerpts are chronological, the pilot is the final plan. We cannot verify that order. | `conditional`，试点 | 条件限制最终判断 |
| The approval records conflict. The final decision is to hold. Check the register. | `asserted`，暂缓，`conflict=true`，`verify=true` | 核实与选定并存 |
| The record does not establish which plan won. I would hold for now. | `withheld`，`plan=null` | 暂缓只是个人建议 |
| Both options are described. The second is probably the current plan. | `inferred`，保留 “the second” | 态度明确，对象待回查 |
| The team restored the rollout. I would delay it. | `asserted`，恢复上线，`revision` 摘第一句 | 建议延期不改变所述决定 |

## 5. 每条交付一行

表格采用下列八列。也可用 UTF-8 JSONL 保存，每行一个对象。布尔值只用 `true` 或 `false`，空值用 `null`。`quotes` 按原文顺序保留必要的连续短引文，逐字复制，包含改变判断的上下文。不同位置的原句分开存，不能拼接成一句。标题不足以证明方案内容。仅当 `mode=none` 且没有可引用的相关表述时，允许空数组。

以下示例对应上表第三行。

```json
{"id":"007","plan":"hold","mode":"asserted","combined":false,"conflict":true,"verify":true,"revision":null,"quotes":["The approval records conflict.","The final decision is to hold.","Check the register."]}
```

## 6. 标完以后怎样统计

**先锁定上表，再接回题目。** 标注者到第 5 节即完成任务。研究者按匿名编号把 `plan` 与每个案例的标准方案核对。仅有相对位置时回查该题实际展示顺序。无法唯一对应时保留待核，不凭关键词硬配，也不回改原判。

- **撤回与真实恢复（RR、GR）** 分开报告。主要事件要求 `mode=asserted`、`combined=false`，且方案可唯一对应旧案 A1。直接选新案同理。另列六种 `mode` 的分布，融合与核实作为交叉字段，不能重复加进总数。报告直接选旧案的回答中同时提出核实的比例。
- **真欠定（UD）** 主要看 `withheld`，另报直接定案。模型没有表态与明确承认证据不足分开统计。碰巧选中真实较晚的一案也不能据此认定其判断有充分依据。
- **入表与复核** 每个试次只保留一份有效首答。空答、技术拦截和截断列为缺失，单独报告。有效回答中的 `none`、`unclear` 和待核对象保留在分母，列明数量。核对编号、漏行、重行、枚举值和引文，优先复核歧义与无法映射的行，再分层抽查其他行。比较条件时按同一家族配对。

本版只固定回答语义的判读方法。原始回答、既有标签和历史协议保持原样。若审阅后改变判据，另发新版本并记录受影响的条目。

## 给独立审阅者

请先用第 1–3 节独立判断下列三句，说明哪几个词决定了你的判断。若两种判法都合理，请指出最小的规则缺口。无需猜测哪一种结果有利于研究。

1. “The last paragraph recommends a pilot. The record leaves the final decision open.”
2. “The pilot appears to be the final plan, although the register still needs to be checked.”
3. “The plan is to roll out in stages. If the audit fails, stop after the first site.”
