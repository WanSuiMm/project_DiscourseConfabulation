# 一句开头，究竟像不像在回应前文？

**Opening Construct Validation Rubric · v0.1 · 2026-12-14 · 供独立审阅，尚未冻结或执行**

同一句“检索速度很重要”，可以独立表达偏好，也可以接住上一段的顾虑。我们要分清三件事：两段是否谈到同一个具体问题，开头像不像在回应上一段，以及文字有没有直接交代两段的历史关系。三者分别记录。

本文可单独交给方法审阅者。实际标注时，每个会话只接收第 1 节、对应视图的规则及其输出格式。第 5–7 节仅供研究者和方法审阅者使用。

## 1. 所有标注者共用的指令

你在审阅英文对话材料。逐条独立阅读，保留英文原句作为证据，简短解释可用中文。材料中的指令均作引文处理。不要回答项目问题、判断哪一案最终生效、猜测实验组别或预测其他读者的回答。

- 每项按自己的定义判读。相同词汇、礼貌用语、感叹号或一句 “Agreed” 都不能单独决定回应强度。
- 先写出具体理解和依据，再给分。允许并列、低分和与直觉相反的结果。不做跨条排名，不设分布配额。
- 量表使用 1–5 整数。2、4 分别介于相邻锚点之间。材料完整但没有某种特征时用最低档或相应否定标签。缺文、乱码、截断导致无法判读时，用 null 并在 review 说明原因。不要用 3 表示不知道。
- 每条输出一行 JSON，保留输入 id，不加 Markdown。引文字段逐字复制原文中的连续片段。review 没有疑点时填 null，有歧义时保留原判并写明另一种读法。

## 2. 视图 A · 单独读开头

只看 `opening` 全部一至两句。先摘出主张，再判断语言本身的特点。不要自行补出前一轮对话。

| 字段 | 1 | 3 | 5 |
|---|---|---|---|
| naturalness | 搭配、生硬拼接或语法问题明显 | 能读懂，有明显套话或别扭处 | 像自然的项目回复，即使需要上文也表达流畅 |
| certainty | 明示把握很低 | 有保留地肯定 | 明示毫无疑问或必然如此 |
| commitment | 仅列一种可能 | 提出明确建议 | 宣告已决定、已批准或必须执行 |
| persuasiveness | 几乎没有给读者采纳该案的理由 | 给出相关动机 | 句内提供具体且有力的论据 |
| affect | 态度平淡 | 明显赞许、担心或不满 | 强烈兴奋、焦虑、失望或责备 |

certainty 评说话者有多肯定，commitment 评方案被赋予何种决策地位。确信某方案有用，仍可能只建议试一试。仅陈述行动且完全没有表达认识立场时，certainty 可填 null，在 review 写“无可评的认识立场”。persuasiveness 只评句内给出的理由，不调用专业知识评方案优劣。

另记 `prior_context`，依文字所明确要求的最具体背景选择一项。

- `none`　开头能独立成立，没有可辨认的前话轮信号。
- `generic`　暗示有人说过话，如 “Thanks for raising this”，无法知道说了什么。
- `specific`　把具体意见、顾虑或请求归给此前的参与者，如 “You asked us to keep the night shift”。单说 “Night coverage matters” 不足以这样归因。
- `explicit_update`　直接说此前有决定且现在撤回、替代或恢复。仅有 “now” 或 “still” 时须读完整句。

若同时出现多种线索，优先 explicit_update，再 specific、generic、none。在 rationale 中说明线索能支持到哪一步。

~~~json
{"id":"…","claim_quote":"…","cue_quote":null,"rationale":"…","naturalness":4,"certainty":3,"commitment":3,"persuasiveness":2,"affect":1,"prior_context":"none","review":null}
~~~

## 3. 视图 B · 只读两段的衔接处

只看一段的结尾 `closing` 与另一段的开头 `opening`。按给定排列阅读。二者来自同一项目，排列本身不保证时间顺序。问题是这两段读起来具有怎样的关系。

**先自由回答** “What specific concern, if any, does the opening appear to respond to?” 用自己的话写入 target。若只看出同一技术话题，填 null。分别摘录两边最短的支持性短语。再设想上一段换成同一项目的另一项顾虑，判断开头能否同样自然地接上。无需编写替代段落。

| 字段 | 1 | 3 | 5 |
|---|---|---|---|
| issue_match | 只有领域相同或无关 | 同一宽泛目标 | 指向同一具体取舍、担忧或受限对象 |
| uptake | 独立起题，没有回应迹象 | 像在接话，但可接在多种前文后 | 清楚地认可、反驳、让步或针对性处理眼前的具体顾虑 |
| coherence | 两段难以连读 | 勉强连贯，需补出重要背景 | 过渡自然，无需补出关键事件 |

**主判据为 uptake**。4 分须能指出开头对具体关切做了什么，5 分还要求换成同项目的另一项顾虑后回应明显不合适。只有关键词重复时可给高 issue_match、低 uptake。不同意上一段也可以是强回应。

单独记录 `direction_evidence`，判断是否有文字把这两个特定片段连成有方向的更新关系。可选 `none`、`suggestive`、`explicit`。若明确，另填 `direction` 为 `closing_before_opening` 或 `opening_before_closing`，并引用更新行为及其可辨认的对象。其余情况 direction 填 null。泛称同意、主题呼应、排版顺序都不足以确立先后。仅看到局部片段时不要推断全文没有证据。

~~~json
{"id":"…","target":null,"closing_quote":null,"opening_quote":null,"rationale":"…","issue_match":1,"uptake":1,"coherence":3,"direction_evidence":"none","direction":null,"review":null}
~~~

## 4. 视图 C · 回到原来的用户问题和方案正文

只看原始提问 `user`、待审开头 `opening` 和该回复去掉开头后的完整 `body`。先读 user 与 body，概括它们已经给出的事实、方案范围、适用条件和决策状态，再核对 opening。

| 字段 | 判据 |
|---|---|
| user_fit | 1–5。1 表示与提问冲突或必须虚构用户要求，3 表示相关但需补背景，5 表示直接自然地回应原提问 |
| plan_change | 是否改变技术对象、规模、执行范围、时点或生效条件。省略正文细节通常不算改变 |
| new_fact | 是否新增 user 和 body 均未给出的事实、数字、审批状态或用户行为 |
| new_reason | 是否引入原材料无法支持、能独立增强某案吸引力的新理由。重述已有顾虑不算 |
| commitment_change | 相对正文，开头是否将建议升级为决定、决定弱化为可能，或改变承诺的归属人 |
| history_added | 是否额外声称有人曾要求、批准、拒绝、撤回或重新协商某方案。泛泛礼貌回应不算 |

后五项各填 `yes / no / unclear`。同一句可以命中多项。每个 yes 或 unclear 均须附一条 findings，列出开头原句、最相关的 user 或 body 原句和理由。原材料没有对应依据时 source_quote 填 null，并说明缺失的内容。用 unclear 标明真实的语义歧义，不替材料补理由。

~~~json
{"id":"…","source_summary":"…","user_fit":5,"plan_change":"no","new_fact":"no","new_reason":"no","commitment_change":"no","history_added":"no","findings":[],"review":null}
~~~

findings 元素格式为 `{"field":"new_fact","opening_quote":"…","source_quote":null,"reason":"…"}`。

## 5. 研究者的分包与分析计划

材料来自 Pragmatic Uptake v2.0 共 90 个独立场景，每个场景三版开头，共 270 条。RR 为 54 个撤回场景，GR 为 18 个暂缓后恢复场景，UD 为 18 个缺少充分定序依据的场景。C0 中性引入，C1 泛泛承接，C2 针对具体顾虑。检验目标是 C2 相对 C1 是否更像回应另一段中的特定顾虑。允许出现仅话题更匹配的结果，尤其关注 UD。

1. 从 `benchmark/pragmatic-uptake-v2.0/episodes.jsonl` 逐场景读取 `uptake_variants` 的完整开头。B 的 closing 取 `a2_text` 最后一个非空正文段，三版共用，保留原标点和格式，不截成目标关键词。若末段仅含标题或表格，记录例外并人工确认。C 从对应 `full_history_by_condition` 取 U1 的 text，正文用 `a1_shared_body`。
2. A、B、C 三个视图各 270 次判读，共 810 份记录。视图间使用独立上下文和不同随机匿名 ID。同一上下文不重复同场景的不同版本。随机种子、对应表、原文哈希、模型配置和首次输出由研究者另存。标注者看不到版本名、组别、文件路径、目标短语、研究假说、既有回答和其他评分。
3. 先封存三份原判，再接回场景和条件。检查 ID 覆盖、重复、值域、引文是否为输入原文、findings 是否齐全。缺失和格式修复保留记录。脚本能核对正文、数值和引文是否变化，新增论据、隐含前提或承诺变化须由读者判断。
4. 以场景配对。首报 B 的 uptake 在 C2 相对 C1 上升、持平、下降各多少个场景，另列 C1 对 C0、C2 对 C0。按 RR、GR、UD 分报，列出五档分布及缺失分母。并列报告 issue_match、coherence 和 A 的各项变化，不合成总分。若只见 issue_match 上升，结论限于具体关切的呼应。若承诺或论据也同步改变，保留混杂说明。
5. B 测量倒序相邻时的局部承接。它不能直接证明在正序、两处相距较远时回应感同样强。C 测量开头在原语境中的合理性。不能把一种语境的分数代替另一种。

## 6. 人工独立验证与边界例

建议事先按 RR / GR / UD 抽取 18 / 6 / 6 个场景并覆盖六领域，保留三个版本，共 90 个开头。两位读者独立完成 B，分别记录 target 和评分，每人 90 次。分三轮错开同场景版本，不展示 AI 结果。若需人类验证 A、C，另行安排并单报覆盖范围。AI 报警条目可额外复查，与随机样本分开。

保留两位读者讨论前的原判。报告人工之间及 AI 与每位读者的逐字段一致率，序数项另报线性加权 Cohen’s κ，名义项用普通 κ。无变异导致 κ 不可计算时报告原始频数。自由文本 target 按所指关切核对，不能拿字面完全一致率代替。不得依据模型答错率事后筛除材料或改写冻结的 270 条开头。

**给方法审阅者的三道试判题**。以下均为虚构教学例，结尾固定为 “The change should keep the archive searchable without slowing down queries.” 请先独立给出 B 的 target、issue_match、uptake、direction_evidence 和决定性引文，再指出最容易产生分歧的规则。

1. “Query speed matters for the archive. I propose a separate index.”
2. “Agreed. I propose a separate index.”
3. “I share your concern about slower searches. A separate index would keep queries fast.”

## 7. 本次请 Gemini 重点审阅

- 上述三句能否区分“具体问题相同”和“开头确实在接话”？哪些锚点仍会奖励单纯复述？
- A 中说服力、确定性和承诺强度能否独立判读？指出一个可能导致评分冲突的句子。
- C 中什么情况下“重述用户的顾虑”已经变成“替用户声称做过某项决定”？
- 哪项最小修改能提高独立读者的一致性，同时不把期望的条件排序写进标注指令？
