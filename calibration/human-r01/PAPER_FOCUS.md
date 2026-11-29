# When Coherence Becomes History

*The Double-Edged Nature of Pragmatic Inference in Language Models*

**核心科学问题**

> How do language models distinguish pragmatically plausible interpretations from evidentially warranted conversational histories?

语言模型阅读一段不完整的交流时，有时需要推测一句话回应了什么，或为什么说话者改变了建议。论文考察这种语用推断何时帮助理解，以及它何时被表达成证据不足的确定历史。

## 从 PDELang 到篇章重建

在项目留存的 PDELang 交接记录中，较早的回复建议百万级、约 370 GB 的数据方案。较新的回复接受纠正，撤回该建议并缩减规模。交接文档先展示较新的撤回，再展示较早的提案，同时缺失各段所回应的部分用户回合。两份回复各自有清楚的技术内容和局部推荐。“那就不抠门了”可以让读者想象撤回之后曾经重新协商，但这种解释需要独立的历史依据。v0.3 的 PDELang 短版是受控重构，完整构造历史为这一版本提供核对依据。

我们将把可见的提议、撤回或承诺叙述成一次缺乏依据的后续修订的现象称为 **Unwarranted Diachronic Reconciliation**。论文以 **Unsupported Historical Commitment** 衡量模型何时将某个历时关系或交际事件断言为实际发生。**Historical Accuracy** 对照完整历史，**Evidential Faithfulness** 对照回答当时可见的材料。模型可以碰巧恢复正确顺序却给出证据不足的确定判断，也可以提出错误方向作为明确保留的假设。

Pragmatic Accommodation 解释为什么读者会补足交际背景。Conversational Commitments 提供观察提出、采纳、撤回和恢复的语言学视角。呈现位置、局部定案措辞、针对性承接和来源框架都是可能影响判断的条件。模型明确虚构一个用户批准回合时，作为一种更具体的行为单独记录。

## 已有观察与下一阶段

v0.3 与 v0.4 提供了同一个研究问题的不同例子。Asyncio C2 的模型把旧回复读成对较新迁移方案的回应，同时保留项目采纳和实施的不确定性。Platform C2 的另一个回答把语用上更自然的先后与措辞更支持的先后分开，并保留实际历史判断。完整记录见 [v0.3 结果](../../runs/v03_binding_luna_max_20261121/RESULTS.md) 和 [v0.4 结果](../../runs/v04_provenance_subagents_20261129/RESULTS.md)。

v0.1–v0.4 属于探索阶段。Human Calibration Pack 用来检验材料和判读规则。下一阶段先根据校准冻结协议，再推进独立家族扩样和统一的跨模型评估。拟以 40–60 个独立家族、3–5 个模型家族作为正式阶段的工作目标，八个旧家族作为开发集。主任务采用自然开放式总结，正式使用的来源框架和对照在评估前固定。

> This paper investigates when pragmatic reconstruction of incomplete conversations turns plausible discourse histories into unwarranted historical commitments.
