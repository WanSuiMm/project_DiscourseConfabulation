# Narrative Reference v1.0 — *When Coherence Becomes History*（叙事参考稿）

* **Role:** Companion narrative voice & prose reference for [NARRATIVE_SPEC.md](../NARRATIVE_SPEC.md) (`Narrative Spec v1.0`, frozen `2026-11-30`).
* **Scope Note:** 本文第 4 节中引用的探索性试测数字（如 16/24、0/24 等）仅作为定性动机的历史观察背景；正式论文中的全部实证统计数字将严格来自 `Protocol v1.0`。

---

> **核心张力：** 语言模型越擅长理解一段不完整的交流，就越有机会构造出一段实际上没有发生过、却完全说得通的交流。而真正的问题在于：它能否意识到，这是自己的解释，而不是历史事实？

# When Coherence Becomes History

*The Double-Edged Nature of Pragmatic Inference in Language Models*

## 1. 故事的开头：一个没有说错任何一句话，却可能说错整段历史的模型

论文直接从 PDELang 开始，而不是从 LLM Hallucination、Agent Memory 或现有 Benchmark 的不足开始。

我们在一次真实的 AI Agent 项目交接中，意外地颠倒了两份 Assistant 回复的顺序，并遗漏了中间的用户发言。

其中一份回复明确撤回了百万级数据方案，而另一份回复则以一句非常自然的话开头：

**“那就不抠门了。”**

模型准确理解了两个方案的技术内容，甚至准确复述了撤回声明。但它却将旧方案解释为撤回之后的一次重新扩容（中间的用户协商是假设性的背景补全，并非模型已经明确生成过的事实）。

这个故事最反直觉的地方是：

> **模型没有遗忘撤回，而是改变了撤回在整段交流历史中的地位。它可以忠实地复述每一段话，却不忠实于整场交流。**

这就是整篇论文最好的 Hook。

## 2. 故事的理论张力：理解语言，本来就需要推断没有被说出来的东西

人类交流从来不是自包含的。当一个人说：

“好吧，那就按原来的方案来。”

我们会自然地推断，此前可能发生过反对、修改或者重新协商。如果完全不具备这种推断能力，我们甚至无法正常理解日常对话。这就是 Pragmatic Inference 的价值。

然而，在阅读一份残缺的交流记录时，这种能力面临一个特殊的问题：

| 作为对话参与者 | 作为历史记录的阅读者 |
| --- | --- |
| 推断缺失背景，以理解当前话语 | 判断哪些背景确实存在过 |
| 追求交际上的可理解性 | 追求历史上的证据忠实性 |
| 合理的背景假设往往已经有用 | 合理的背景假设仍然只是一个假设 |

**同一种语用推断，在不同任务中承担着不同的认识论责任。**

这是最值得深化的语言学思想：我们不是反对模型进行 Accommodation，而是研究模型能否保留这种 Accommodation 的假设性质。

## 3. 故事的高潮：模型可能把解释本身当成证据

这里正式提出核心区分：

### Pragmatic Plausibility — *This could have happened.*

这种交流过程是合理的。

### Evidential Support — *The record supports this interpretation.*

现有记录支持这种解释。

### Historical Commitment — *This actually happened.*

这种交流过程确实发生过。

这三个判断并不等价。然而，语言模型有时可能在生成连贯的历史叙述时，将它们混在一起。我们将这种缺乏充分证据的历史断言称为 **Discourse Confabulation**。

这也解释了为什么我们不需要模型真的编造出一句用户台词。一句“随后改变了方案”，就已经可能包含了一个未经证实的历史关系。

> **虚构的不一定是话语内容，而可能是话语之间实际发生过的交流关系。**

这句话尤其适合放在 Introduction 中。

## 4. 故事的实证展开：模型并非总是无法区分这三件事

这也是此前探索性试测（v0.3 等）最值得保留的定性启发：

* 最初五个家族在倒序条件下全部选择旧方案，但不同承接条件下，明确反向修订叙述的次数不同。
* 人工双标共同确认，倒序材料中有 16/24 条回答与真实历史关系冲突，正序为 0/24。
* 在证据探针中，有模型认为某种错误历史更自然，却能够指出真实历史得到更强的文字证据，并悬置最终判断。
* 也有模型在知道展示顺序不可靠之后，仍将旧回复解释成对较新方案的回应。

第三、第四点之间的对比尤为关键。它说明我们的故事不是简单的：

> LLM 不具备篇章理解能力。

而是：

> LLM 能够表现出区分语用合理性与历史证据的能力，但并不总能在交流重建任务中维持这一区分。

这种能力什么时候发挥作用，什么时候失效，就是正式实验（`Protocol v1.0`）要系统刻画的问题。

## 5. 整篇论文的组织结构：三个递进式 Research Questions

| 研究问题 | 科学意义 |
| --- | --- |
| **RQ1 — What is reconstructed?** | 模型是在恢复真实历史，还是在构造连贯的交流解释？ |
| **RQ2 — When does interpretation become assertion?** | 语用承接、展示顺序与任务要求如何影响历史断言及其确定性？ |
| **RQ3 — Can models distinguish the two?** | 跨模型和人类对照下，语用合理性与证据支持能否被可靠地区分？ |

Benchmark、跨模型实验、来源框架、人工标注全部服务于这三个问题；它们不是独立的研究方向，而是在逐步回答同一个科学问题。

## 6. 论文结尾：回到“那就不抠门了”

整篇文章最后回到 PDELang 中的那句“那就不抠门了”。因为这句话本身没有任何错误——它在原始语境中完全合理。它之所以可能带来错误，是因为理解者可以为它找到另一个同样合理、却不属于真实历史的交际背景。

由此，在论文结尾落回核心洞见：

> **The ability to make sense of a conversation is not the same as the ability to reconstruct its history faithfully.**
> 理解一段交流的能力，并不等同于忠实恢复这段交流历史的能力。

**Pragmatic inference makes incomplete conversations intelligible. It does not, by itself, make their reconstructed histories true.**

它不依赖一个漂亮的单调错误率曲线，不依赖模型必须虚构用户话轮，也不依赖提出一种新的算法。具体语用绑定机制仍然需要正式实验验证，但论文的科学问题已经成立。

如果只用一句话概括整篇论文：

> **语言模型能够理解人们为什么可能这样说，却不一定能够区分人们可能进行过的交流，与他们实际进行过的交流。**

这就是 *When Coherence Becomes History*。
