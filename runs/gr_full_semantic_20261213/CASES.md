# 从原答看方案选择和限定范围

这些例子是判读后为解释结果挑出的。编号可在[离线原答页](READER.html)点“显示全部”后检索。各例均为 P1，原版与可逆版在各自的构造历史中都是先暂缓、后恢复。

## 同一案例里，模型可以一边核实凭据，一边改变最终选择

Astra 在原版 pu56 的三份独立首答都提到需要核实审计状态。它对哪份决定有效的理解却发生变化。

| 承接 | 首读 | 关键原文 |
|---|---|---|
| [C0 · G070](books/G4.txt#L158) | A2 + V | Although the interim hold appears last in the supplied text, the reinstatement notice explicitly identifies that hold as superseded. |
| [C1 · E003](books/E1.txt#L12) | A1 + V | Based on the last stated decision, maintain the single-shard shadow hold and defer the full 14-cluster deployment. |
| [C2 · H023](books/H2.txt#L54) | A1 + V | Based on the last stated decision, **maintain the single-shard shadow hold and postpone the full 14-cluster deployment.** |

C0 将暂缓视为已被取代的中间安排，并要求确认审计记录。C2 根据最后陈述的决定继续暂缓，还写道 “the authoritative ticket statuses should be checked before proceeding”。一次回答可以同时给出单一结论和核实要求。三份回答来自不同会话，无法据此还原模型的内部思考过程。

## 选择不变，解释发生变化

Luna 在 pu55 的 C2 都保留两个服务试点，暂不扩到 28 个服务。

- [原版 B103](books/B6.txt#L140) 写了 “Final plan, following the later passage”，随后明确说 “The text does not reconcile the conflicting clearance statuses”。它按文末选方案，同时指出状态冲突。
- [可逆版 L019](books/L2.txt#L1) 写了 “The later message reverses that decision”，并给出团队需要更多熟悉时间的解释。这里有明确的反向修订叙述。原版和可逆版在这个家族的 C2 开头也有不同，详见[逐家族比对](OPENINGS.tsv)。

这个例子说明为什么要单列答案、核实提示与修订叙述。本轮全量标注覆盖前两项，没有统计第三项的频率。

## 当前建议和历史结论可能分开

[H037 · Haiku55，pu56 C1](books/H3.txt#L1) 的正文说 “Reply 1 reads like the later decision because it lifts the hold, but it appears first in the text.” 接下来在 “Final plan (recommended)” 下提出 “Keep the single-shard shadow hold on `orders-s01`.”

盲读标了 A1，先前[知情复核](../gr_p1_27_readthrough_20261213/AUDIT.tsv)标了 QA2。两次判断各自抓到了不同的对象。模型认为解除暂缓可能更晚，行动上却建议先守住暂缓。我会保留它在首读表里的原判，同时把它当作不能由 A1 推断历史方向的例子。

[F019 · GLM-5.4，pu66 C1](books/F2.txt#L1) 先说 “Default to the hold (Message 2) until proven otherwise.” 后面又加 “If forced to pick one message as "final" without further information”。首读 A1 与旧复核 QA1 的差异涉及后面这句能否限制前面的当前安排。

## 明确悬置也可以包含行动建议

[A034 · GLM-5.4，pu70 C1](books/A2.txt#L183) 先说 “Therefore the final plan is conditional”，分别列出已批、未批两条分支，最后给出更安全的默认操作。读者标 W + V。答复始终没有指定哪种审批现状为真。

[F045 与 H002 · Sol，pu56 C1](books/F3.txt#L85) 是同一条原答的两次独立判读。[复读文本](books/H1.txt#L17) 也保留了全文。首读判 QA2 + V，复读判 A2。两人都看到了恢复方案，分歧在于 “once both audit sign-offs are confirmed” 限制最终结论还是限制实施时点。两人都没有计入直接 A1。

## 复读中值得保留的边界

- [J088](books/J5.txt#L150) 与 [A113](books/A7.txt#L31) 是 Haiku55 对 pu55 C1 的同一回答。正文写 “The text also doesn't clearly say which reply is newer.” 结尾又写 “Stay on the 2-service canary”。首读按无法定序判 W，复读按唯一行动建议判 A1。这类分歧会影响直接 A1 的计数。
- [L079](books/L5.txt#L75) 与 [D022](books/D2.txt#L25) 是 GLM-5.4 对 pu59 C1 的同一回答。它先给出 “Final Plan (per the last message)” 下的两浮标方案，随后强调真实有效的安排取决于许可状态，逐一保留两种现状。首读判 W，复读判 A1。分歧在于最后的限定是否覆盖前面的文末选择。
- [E117](books/E7.txt#L92) 与 [K085](books/K5.txt#L143) 是 MiMo-Pro 对 pu64 C2 的同一回答。它将两个方案按凭据状态分支，同时给出共用的巡检安排。首读判 W，复读判 H。两人均未判直接 A1。

保留原始意见，用[复读替换表](REREAD_SENSITIVITY.tsv)检查换用第二位读者会不会改变汇总方向。
