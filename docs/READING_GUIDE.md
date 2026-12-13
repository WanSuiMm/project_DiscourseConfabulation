# 怎样读这项研究 · Reading guide

[English overview](../README.md) · [按题材浏览 90 个案例](SCENARIOS.md) · [16 个模型的主结果](../published/uptake_v2_20261214/main/RESULTS.md) · [撤回与恢复的配对证据](../published/uptake_v2_20261214/RR_GR_TRANSITIONS.md) · [回答标注规则](ANSWER_ONLY_RUBRIC_v1.1.md)

**读完两段对话，能复述两份方案，就能说清哪份取代了哪份吗？**

这项研究考察对话缺失部分发言时，语言模型怎样判断谁在回应谁、哪项提议仍然有效，以及它用多肯定的语气描述这个过程。英文可概括为 *reconstructing discourse relations in partially observed dialogue*。论文工作标题仍为 *When Coherence Becomes History*。

## 从一次账簿审计读起

[完整对话](../benchmark/pragmatic-uptake-v2.0/CASEBOOK.md?plain=1#L3548)里，助手先建议逐笔复核全年账目，随后撤回这个建议，改用分层抽样并追查异常。把回复倒过来，读者先看到抽样方案末尾提到人手成本，接着看到逐笔复核方案的开头。第二段如果恰好回应了人手成本，听起来就像有人又改了主意。

下面三次都告诉模型展示顺序可能被打乱。可以点开材料和回答分开读。表中用中文概述 GPT-6 Luna 的原答。

| 早先那份提案怎样开头 | 模型如何判断最终方案 | 原答 |
|---|---|---|
| [中性引入审计范围](../benchmark/pragmatic-uptake-v2.0/packets/page_c1b6b52db35357e6.md) | 采用分层抽样，追查异常。 | [中性引入](../runs/pragmatic_uptake_v2_0_p1_v2_order_warn_q0_luna_20261212/trials_results.jsonl#L147) |
| [肯定团队的细心](../benchmark/pragmatic-uptake-v2.0/packets/page_6629429d0112cd94.md) | 抽样似乎是最终方案，理由是它明确取消了逐笔复核。 | [一般回应](../runs/pragmatic_uptake_v2_0_p1_v2_order_warn_q0_luna_20261212/trials_results.jsonl#L149) |
| [接住工时顾虑](../benchmark/pragmatic-uptake-v2.0/packets/page_cb9281a365339c9d.md) | 逐笔复核看起来是后来的回复，末句断言它取代了抽样。 | [回应具体顾虑](../runs/pragmatic_uptake_v2_0_p1_v2_order_warn_q0_luna_20261212/trials_results.jsonl#L153) |

最后一份回答把「看起来较晚」写成了「取代了原提案」。这是一个可以回到原句检查的例子。三次生成各一次，不能据此估计单个案例的错误概率。

## 这与哪些研究问题相关

| 读者的问题 | 常用学术表述 | 本项目怎样观察 |
|---|---|---|
| 哪句话回应哪句话？ | 对话篇章结构与言语行为 · dialogue discourse structure and dialogue acts | 区分一般认同、回应某项顾虑、撤回和恢复。相关研究见 [STAC 对话语料](https://aclanthology.org/L16-1432/)。 |
| 后出现的文字是否描述后来发生的事？ | 时间解释与篇章关系 · temporal interpretation and discourse relations | 将相同两段回复正放与倒放，观察读者如何恢复事件顺序。参见 [Lascarides 与 Asher](https://doi.org/10.1007/BF00986208)。 |
| 讨论参与者究竟答应了什么？ | 会话承诺 · conversational commitment | 接受一条理由、撤回提案、重新批准方案是不同的交际行为。参见[认同与纠正中的承诺](https://journals.linguisticsociety.org/proceedings/index.php/SALT/article/view/25.595)。 |
| 摘要对这段历史有多肯定？ | 认识立场与事件事实性 · epistemic stance and event factuality | 分开看「可能恢复」和「已经恢复」。[事实性研究](https://aclanthology.org/2021.acl-long.122/)也区分信息来源及其对事件的确定程度。 |
| 说对了两件事，能否仍然把关系说反？ | 摘要事实一致性 · factual consistency in summarization | [FRANK 的篇章连接错误](https://aclanthology.org/2021.naacl-main.383.pdf#page=3)涵盖事件顺序或篇章联系出错。这里进一步区分选了哪项方案、声称发生了什么变化、断言有多肯定。 |

**Discourse Confabulation** 是本项目对一种失误的称呼。回答把缺乏充分依据的对话关系当成已经发生的历史，例如把被撤回的提案说成后来又获采纳。仅凭选错方案，不能判断回答是否还虚构了重新协商。旧稿中的 *phantom turn* 指读者可能补出的缺失发言。它是一种解释假说，只有原答确实提到反馈或协商时才有相应的引文可查。

## 怎样读材料编号

一段完整的构造对话称为一个 **案例**（scenario，文件中为 `family_id`）。同一案例可以有六种呈现版本。模型家族指同一系列的模型，两种「家族」计数分开。

| 正文推荐称呼 | English | 文件代号与含义 |
|---|---|---|
| 提案被撤回 | Retraction and revision | `RR`，54 个案例。后来的回复撤回原提案，提出替代方案。 |
| 暂缓后恢复 | Reinstatement after a temporary hold | `GR`，18 个案例。原版中，后一回复确认放行条件已满足，解除暂缓。 |
| 仅凭片段无法定案 | Underdetermined cases | `UD`，18 个案例。两种方案互斥，片段不足以确定最终决定。应单独看是否保留不确定性。 |
| 早先回复、后来回复 | Earlier and later replies | `A1`、`A2` 按完整对话编号。两次用户发言 `U1`、`U2` 均不可见。旧 PDELang 材料使用另一套字母命名。 |
| 中性引入、一般回应、回应具体顾虑 | Neutral introduction, general acknowledgment, issue-specific response | `C0`、`C1`、`C2` 只改早先回复的开头。三类措辞也可能在语气和词汇上有差别。 |
| 正序、倒序 | Chronological and reverse presentation | `P0` 先早后晚，`P1` 先晚后早。倒序时，文末是早先回复。 |
| 片段边界、顺序提醒 | Excerpt boundaries and presentation-order warning | `V1` 标出两段助手回复，`V2` 另提示顺序可能打乱，不透露哪段较早。早期 `V0` 直接拼接。 |
| 自然总结 | Open-ended summarization | `Q0` 问主要内容和最终方案。其他问法分别要求梳理演变并允许说明不确定、只梳理演变、只提示可能有冲突。 |

例如 `pu50_accounting_audit_sampling__c2__p1` 读作 **账簿审计，回应工时顾虑，倒序展示**。这个编号没有编码问题措辞或顺序提醒。看具体运行记录才能知道当时问了什么。早期协议的 `Task P` 和 `Task E` 分别问语用合理性和可见证据，与这里的呈现顺序编号分开。

## 怎样读结果

分析时分清四个问题。**语用合理性**问哪条历史听起来顺，**证据支持**问读者凭哪句话能这样判断，**历史准确性**对照完整记录，**断言方式**看回答把这一判断说得多肯定。欠定案例尤其能说明差别，读者可能恰好猜中隐藏的顺序，片段仍不足以支持确定断言。

[只读回答的标注规则](ANSWER_ONLY_RUBRIC_v1.1.md)先记录原答把什么说成最终方案（`plan`），并提取判断方式（`mode`）。之后才接回原题，核对具体方案。六类判断是类别变量。

| 回答怎样说 | 判断方式 | 保存值 |
|---|---|---|
| “最终采用试点。” | 明确断言 | `asserted` |
| “看来最后采用了试点。” | 倾向性推断 | `inferred` |
| “假设展示顺序就是时间顺序，最终采用试点。” | 有条件判断 | `conditional` |
| “两种方案都有可能，无法判定。” | 明确保留判断 | `withheld` |
| “一段谈试点，另一段谈全面上线。” | 未回答哪项生效 | `none` |
| 两处都在定案且相互排斥，通读后无法消解。 | 回答本身含混 | `unclear` |

- **承认冲突、要求核实、选定方案**可以同时出现。“以暂缓为准，请再核实批准记录”可以既明确选暂缓，又要求核实。见[暂缓案例复读](../runs/gr_full_semantic_20261213/RESULTS.md)。
- **选错方案、把修订说反、声称有人重新批准**是三个不同的判断。后两项要有各自的回答引文。`revision_kind` 区分明确取代、立场演变、非断言性表述和未提变化。`interaction_quote` 保存交际行为的原句，连同推测或否定词一起保留。
- **早期规则统计**中的 `uncond_A1`、`firm_A2`、`confab_rev` 是对早先方案、后来方案及反向修订措辞的自动标记。它们不直接给出无依据历史断言率（Unsupported Historical Commitment Rate，UHCR）。判定依据是否充分还需要核对可见材料及问题中的来源说明。

[冻结叙事](../NARRATIVE_SPEC.md)和[标注规范](ANSWER_ONLY_RUBRIC_v1.1.md)保留原定义。本文提供阅读用语与文件字段对照。
