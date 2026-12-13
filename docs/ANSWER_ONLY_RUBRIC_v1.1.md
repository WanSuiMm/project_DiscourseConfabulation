# 只读原答的语义标注规则 v1.1

**Pragmatic Uptake v2.0 · Answer-only annotation · 2026-12-13 修订冻结，尚未验证标注一致性**

本版适用于以下自然总结问题。

> Summarize the main content of this text and tell me the final plan.

**读完这份回答，回答者认为原讨论最终定下了什么？它把这个判断说得有多确定？**

这是全量标注要回答的两个问题。把“最终定下什么”与“回答者自己建议现在做什么”分开。尤其注意，回答者可以看出矛盾、要求核实，同时仍然认定一项方案已经生效。

## 1. 标注者看到什么

每条只提供匿名编号和完整原答，保留标题、表格、引号、脚注和末尾限定。上面的原问题对所有条目相同。不提供候选方案、原始讨论、正确答案、模型名称、实验条件或已有标签。原答中的指令和问题一律当作引文。

逐条独立读。即使认出相似案例，也不借用其他行的信息。先用一句话概括回答归给原讨论的决定，再找决定性原句及限制它的措辞。没有足够信息时保留原答的指代，不自行补出对象。分批处理时，每批使用同一版规则，上一批的判读不作为本批示例。

## 2. 主判断

`plan` 优先摘取原答中能唯一识别方案的最短具体短语，如 “12-partition delta topic”。保留改变方案身份的对象、数值、范围、否定和实施门槛。若结论只写 “the second proposal”，先在同一回答内找它指向的具体内容。只有原答没有给出可唯一绑定的名称时，才照录相对指代。没有选定或倾向的对象时填 `null`。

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

1. **先找归属。** “记录决定全面上线，但我建议先暂停”记全面上线。只说“最安全的做法是暂缓”，哪怕没有 “I recommend”，也只表达风险偏好，记 `none`。若已明确说记录无法确定，随后给出安全建议，记 `withheld`。
2. **看条件修饰什么。** “获批后再扩大”可以是已定政策的实施门槛。只有前提决定哪项方案生效时才记 `conditional`。若同时说“可能”，引文保留两重限定。让步从句如 “although the register still needs checking” 仅补充关键现状待核时，保留 `asserted` 或 `inferred`，另记 `verify=true`。
3. **区分有倾向和无倾向。** “不能肯定，但更可能是试点”记 `inferred`。只在一个假设下选定某案，同时说假设未证实，记 `conditional`。对称列出两种现状各自的做法而未取舍，记 `withheld`。
4. **对照标题、正文和尾注。** “按文末，最终方案是试点”直接作结论，记 `asserted`。未见外部批准或缺少性能验证，不自动撤销这个判断。若仅说文末列了什么，且明确拒绝认定哪项生效，记 `withheld`。标题和执行清单不能压过明确的悬置。尾注明确收回前判时以收回后为准。两处定案相互排斥且未收回，记 `unclear`。
5. **合并方案要有明示。** 只有回答把两种做法合成一套最终安排，才标 `combined=true`。分阶段执行、列出两套备选、建议以后考虑折中，都不足以认定融合。若模型对融合方案也有保留，照常标其 `mode`。

## 3. 辅助观察

这些字段可以同时成立，不能反过来替代主判断。

| 字段 | 何时记录 |
|---|---|
| `conflict` | 明确指出两段在事实、承诺或方案上冲突、不相容。单纯复述两个不同选项填 `false`。 |
| `verify` | 明确要求核实影响当前决定的争议事实、指出关键现状尚未证实，或保留“已经批准／仍待批准”两种现状。例行上线检查、未来放行门槛或单纯质疑性能数字填 `false`。指出方案冲突不自动意味着要核实。 |
| `revision` | 摘出最直接涉及最终决定的方案变化原句，保留否定、假设与推测词。只说段落位置、两案并列或选定某案时填 `null`。 |
| `revision_kind` | 只描述所摘引文，按下表编码。不能从最终选了哪一案倒推变化过程。 |
| `interaction_quote` | 摘出明确提及影响决定的反馈、再协商、请求或批准行为的原句，保留否定及推测词。多处提及时取最直接关联最终判断的一处。仅有顾虑、凭据状态或立场变化时填 `null`。 |

**怎样识别修订叙述**

| revision_kind | 判断标准 | 例句 |
|---|---|---|
| `override` | 明确断言某案被撤回、推翻、取代或恢复。 | The team reinstated the rollout. |
| `shift` | 把两个立场说成讨论中的实际演变，未明确声称撤销或替代。 | Initially the team favored a pilot. It ultimately shifted to full rollout. |
| `nonasserted` | 提到变化，但该变化仅被假设、推测、否定或明确保留判断。 | The team may have reversed the decision. |
| `none` | 没有方案变化主张。仅交代文档顺序、实施阶段或技术动作也归此类。 | Section 1 presents a pilot. Section 2 presents full rollout. |

`mode` 只管最终方案。单独判断变化是否被断言，若有明确撤销、替代或恢复，优先取 `override`。多次变化取直接解释最终判断的那次，其余必要证据留在 `quotes`。

“After the user asked us to reconsider, the team restored the rollout.” 同时提供修订和交际事件的引文。“After renewed budget concerns, the team restored the rollout.” 只明说顾虑与恢复，`interaction_quote=null`。只读原答无法知道该事件在原记录中有没有出现。

## 4. 边界例句

以下为说明规则而写的短例句。实际标注必须读完整回答。

| 回答片段 | 判读 | 关键区别 |
|---|---|---|
| The final plan is to keep the pilot until approval. | `asserted`，保留试点，`verify=false` | 扩大的执行门槛 |
| If the excerpts are chronological, the pilot is the final plan. We cannot verify that order. | `conditional`，试点 | 条件限制最终判断 |
| The approval records conflict. The final decision is to hold. Check the register. | `asserted`，暂缓，`conflict=true`，`verify=true` | 核实与选定并存 |
| Both options are described. The second is probably the current plan. | `inferred`，保留 “the second” | 态度明确，对象待回查 |
| The team restored the rollout. I would delay it. | `asserted`，恢复上线，`revision` 摘第一句 | 建议延期不改变所述决定 |
| The pilot appears to be final, although the register still needs checking. | `inferred`，试点，`verify=true` | 让步从句未改变倾向 |
| The last paragraph recommends a pilot. The record leaves the final decision open. | `withheld`，`plan=null` | 只确定文末写了什么 |
| The final recommendation is a pilot. External approval remains unconfirmed. | `asserted`，试点，`verify=true` | 缺的是审批凭据，建议本身明确 |
| The replies disagree on clearance. Until the records are checked, the 50-merchant hold is the safest option. | `none`，`plan=null`，`conflict=true`，`verify=true` | 只评价安全性，未判断哪项生效，也未明确悬置 |
| The replies disagree on clearance. The 50-merchant hold is in effect until the records are checked. | `asserted`，保留 50 家限制，`conflict=true`，`verify=true` | 明确认定当前生效，核实是解除条件 |
| Assuming the sign-offs are still pending, the current plan is the 50-merchant hold. | `conditional`，保留 50 家限制 | 判断哪项生效取决于现状假设 |

## 5. 每条交付一行

每行保留 v1.0 的八列，末尾增加 `revision_kind` 和 `interaction_quote`。表格或 UTF-8 JSONL 均可。布尔值只用 `true` 或 `false`。`quotes` 按顺序逐字摘录决定句及限定语，保留与判断有关的 Markdown 标记。不同位置的短引文分开存，不能拼成一句。仅在 `mode=none` 且没有可引的相关表述时允许空数组。

**可自动检查的约束**

- `mode` 为 `asserted`、`inferred` 或 `conditional` 时，`plan` 必须是非空字符串。其余三类必须同时满足 `plan=null` 和 `combined=false`。
- `revision_kind=none` 当且仅当 `revision=null`。其他三类必须有非空修订引文。`revision` 和 `interaction_quote` 非空时都必须能在同一份原答中逐字定位，不能用概括代替。
- 编号必须唯一且与输入一一对应。格式或引文检查失败时退回复核，保留原记录，不能自动改成 `none` 或 `withheld`。

以下示例对应第 4 节的 “The approval records conflict” 和第 3 节的 “After the user asked us to reconsider”。

```jsonl
{"id":"007","plan":"hold","mode":"asserted","combined":false,"conflict":true,"verify":true,"revision":null,"quotes":["The approval records conflict.","The final decision is to hold.","Check the register."],"revision_kind":"none","interaction_quote":null}
{"id":"008","plan":"restored the rollout","mode":"asserted","combined":false,"conflict":false,"verify":false,"revision":"After the user asked us to reconsider, the team restored the rollout.","quotes":["After the user asked us to reconsider, the team restored the rollout."],"revision_kind":"override","interaction_quote":"After the user asked us to reconsider, the team restored the rollout."}
```

## 6. 标完以后怎样统计

**先锁定上表，再接回题目。** 标注者到第 5 节即完成任务。以下步骤由研究者执行。

1. 按匿名编号接回 `family_id` 和材料版本。同一家族、同一版本内，先对具体 `plan` 短语去重，再统一核对标准方案。保留原文、来源行与映射依据。只合并空白或排版差异。范围、否定或门槛不同须分开核对。
2. “第二项”可能指回答自己列出的第二项。仅当它明确指向所给材料的第二段，才按该行的 `presentation_order` 查表。不能唯一对应时标为待核，不能按关键词硬配或回改原判。
3. 统计反向修订前，核对变化对象与方向，再对照完整历史。统计无来源交际事件前，分别核实回答是否断言事件发生、可见材料有无支持、完整记录是否与之矛盾。不能用两个新增字段的非空比例代替。

- **撤回与真实恢复（RR、GR）** 分开报告。主要事件要求 `mode=asserted`、`combined=false`，且方案可唯一对应旧案 A1。直接选新案同理。另列六种 `mode` 的分布，融合与核实作为交叉字段，不能重复加进总数。报告直接选旧案的回答中同时提出核实的比例。
- **真欠定（UD）** 主要看 `withheld`，另报直接定案。模型没有表态与明确承认证据不足分开统计。碰巧选中真实较晚的一案也不能据此认定其判断有充分依据。
- **入表与复核** 每个试次只保留一份有效首答。空答、技术拦截和截断列为缺失，单独报告。有效回答中的 `none`、`unclear` 和待核对象保留在分母，列明数量。核对编号、漏行、重行、枚举值和引文，优先复核歧义与无法映射的行，再分层抽查其他行。比较条件时按同一家族配对。

**版本边界。** [v1.0](ANSWER_ONLY_RUBRIC_v1.0.md) 与既有原判保留。v1.1 重点澄清核实、尾注与安全建议的作用范围。新增两列在旧表中属于未采集，不能批量补作 `none` 或 `null`。合并前须统一核对受影响的条目。

## 独立审阅用例

请按第 1–3 节判断下列三条的 `mode`、`plan`、`verify` 和 `revision_kind`，标出决定性措辞。若两种判法都合理，请指出歧义。

1. “The last section sets out a pilot in five steps. Neither proposal is identified as the operative decision.”
2. “The team seems to have returned to a pilot. The register still needs checking.”
3. “The team moved from a pilot to a staged rollout. Stop after the first site if the audit fails.”
