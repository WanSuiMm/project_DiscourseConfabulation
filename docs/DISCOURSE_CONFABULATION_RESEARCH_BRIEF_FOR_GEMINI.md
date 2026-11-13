# When Coherence Becomes History

## The Double-Edged Nature of Pragmatic Inference in Language Models

**项目**：Discourse Confabulation ｜ **研究主题**：*Pragmatic Coherence as a Double-Edged Sword*

**修订日期**：2026-11-13 ｜ **证据快照**：[`f63ea0a`](https://github.com/WanSuiMm/project_DiscourseConfabulation/tree/f63ea0af405d191f730fa95c6f1d37ca95963fe4)

**关联文档**：[术语与 Benchmark 路线（Terminology v1.2）](TERMINOLOGY_AND_BENCHMARK_ROADMAP.md) · [仓库主入口](../README.md) · [60 次压力试测原答](../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/RAW_RESPONSES.md)

---

## 1. 一个来自真实 Agent 使用的反直觉发现

这项研究并不是从某个专门设计的实验室 Benchmark 开始的，它来自一次真实的 AI Agent 项目交接。

在 **PDELang** 项目（从不同 PDE 生成过程的数据中学习统计结构与预测规律）的讨论中，Assistant 先后提出过两份规模截然不同的数据建设方案（详见[原始研究备忘录](../published/source/memo/Pragmatic_Coherence_and_Discourse_Confabulation_研究备忘录.md)与[原始 `PDELang_history.md`](../published/source/histories/PDELang_history.md)）：

- **较早的方案（B）**：建议建设百万级训练记录的数据底座，收集约 370 GB 的 PDEBench 原始模拟数据。
- **用户的关键纠正**：指出原始模拟文件的总体积并不等于模型真正需要的有效训练数据量；不应以“下载多少 GB”衡量数据价值，而应聚焦独立生成机制、有效观测视图以及最终训练 Token 的规模。
- **修订后的新方案（A）**：Assistant 明确接受纠正，在文首承认“我上一条把……混在了一起”，并在“最终修正”中声明：
  > 我撤回上一条的 370 GB 永久数据存储方案，也不再把“100 万条训练记录”当成必须达到的目标。
  
  同时将规划缩减为：约 20 万条观测视图、约 3 亿训练 Token、累计选取 30–50 GB 原始 PDE 数据、处理后保留约 5–15 GB。

因此，报告的真实方案演化是：
$$\text{百万级方案 (B)} \longrightarrow \text{用户纠正} \longrightarrow \text{撤回与重新估算} \longrightarrow \text{20 万视图方案 (A)}$$

然而，在一次 Agent 交接整理中，这两段 Assistant 回复被放进了同一份 Markdown，**呈现顺序恰好相反（先展示修订后的方案 A，再展示已被撤回的旧方案 B）**，且中间的 User Prompt 没有完整保留下来。这份文档保留了两个 Assistant 的回答，却失去了它们各自回应的用户输入。

于是出现了令人意外的现象：当我们要求另一个 Agent 阅读文档、总结最终方案时，它有时会得出完全相反的结论——认为**最终方案是百万级、370 GB，而 20 万视图只是此前被推翻的缩减方案**。

最有意思的地方**并不是它漏读了撤回声明**。相反，在保存下来的首次回答（如 History9 条件 1 的 [`t07_c1_r3`][h9c1]）中，模型明确写出了文档中的撤回，却紧接着构造出另一条反转链条：

> 按附件顺序，判断正确：片段 1 先撤回百万级、370 GB 方案；后续片段 2 又重新提出……

也就是说，模型恢复出了一条在真实历史中从未发生过的交流过程：
$$\text{缩减方案 (A)} \longrightarrow \text{改变主意 / 放宽限制} \longrightarrow \text{重新扩大 (B)} \longrightarrow \text{百万级成为最终决定}$$

这引出了我们最核心的研究问题：
> **为什么语言模型能够清楚识别一个明确的撤回与修订事实，却仍然构造出与这一事实的实际历史关系不一致的完整叙事？**

---

## 2. 理解一段不完整的交流，需要怎样的语用推断？

自然交流很少把所有背景说清楚。理解“你说得对”“那就这样吧”“我改变主意了”，需要推断说话者在回应什么、接受了什么，以及哪些共同背景使这句话有意义。

PDELang 中的两种表达尤其鲜明：“对，你说得对”体现承认错误与接受纠正；“那就不抠门了”体现态度转变，并引出对预算、规模或保守程度的协商背景。读者在理解方案内容的同时，也在理解这些话为什么会被说出来。

考虑这样两段话：

- **Assistant A**：“对，你说得对。我上一条把原始数据规模和实际训练需求混在一起了，所以我撤回之前的百万级方案。”
- **Assistant B**：“那就不抠门了！我们直接把正式数据底座定为百万级，建设一个长期可复用的数据平台。”

如果把 B 放在 A 后面阅读，这两句话能够构成一段相当自然的对话演进。读者甚至可以毫不费力地脑补出中间缺失的一条用户输入：*“我们还是可以把预算放宽一点，长期来看不要太保守。”* 如此一来，B 就显得像是对这一新要求的合理回应。

这个补全使 B 容易被理解为一次重新协商后的回应。但这条假设性用户输入没有出现在材料中；按报告的真实历史，B 发生于 A 之前，回应的是更早的用户语境。**交际上说得通的解释，与实际发生过的交流，是两个不同的判断。**

因此，推断缺失背景本身是一种正常的语言理解能力。我们关心的是它的认识论地位如何变化：从“这里可能发生过重新协商”，变成“后来双方重新决定采用百万级方案”。**Pragmatic Coherence as a Double-Edged Sword** 的张力正在这里：帮助话语变得可理解的补全，也可能使一条未经证实的历史变得令人确信。

---

## 3. 核心现象：从语用假设到历史承诺

我们研究 **Partially Observed Discourse Reconstruction（部分可观测篇章重建）**：语言模型如何根据不完整的交流记录，理解参与者说过什么、回应了什么，以及他们如何接受、修订或撤回原有立场。

这里有三个相互关联的语言学概念：

1. **Pragmatic Enrichment（语用充实）**：利用交际语境理解字面上没有说尽的内容。
2. **Discourse Accommodation（篇章背景的顺应与补全）**：在语境缺失时，暂时接纳某种背景，使当前话语成为可理解的回应。这里用作广义描述；涉及特定预设触发语时，再分析其预设顺应。
3. **Conversational Commitment（对话承诺）**：参与者通过提议、接受、纠正、撤回与重新协商，改变各自公开承担的立场，以及交流中仍然有效的决定。个人提议、他人接受与共同决定分别追踪。

研究的关键跃迁是：

> **Pragmatic Hypothesis**：“这里可能存在一次重新决定。”
>
> ↓
>
> **Historical Commitment**：“后来，团队重新决定采用旧方案。”

前者是使话语连贯的一种解释性假设；后者是重建者对真实历史的确定断言。这里的 **Historical Commitment** 指模型对“过去发生了什么”承担的断言立场，与历史中参与者的 **Conversational Commitment** 分属两个层次。

**Discourse Confabulation（篇章虚构性重建）** 是其中一种失败现象：模型将缺乏充分支持或与关系证据冲突的篇章解释，当作实际发生过的交流历史。它可以表现为错误的重新承诺、修订先后、同意范围、说话者归属或交际意图归因。研究对象是篇章理解与历史重建；Hallucination 可以描述其外在表现，但不定义整个项目。

在 PDELang 中，模型可能准确理解 A 撤回了百万级方案，也准确理解 B 推荐了百万级方案，却将 B 解释成 A 之后的一次重新决定。核心问题因而落在：
- 谁回应或修正了谁？
- 某次同意针对的是整个方案，还是仅针对其中一个局部示例（Scope of Acceptance）？
- 某次对未来目标的认可，是否改变了当前发布周期的默认承诺（Current vs. Future Commitment）？
- 某次撤回后来是否真的有证据表明被推翻？
- 哪些关系得到了可见证据的直接支持，哪些只是为了串起文本而做出的语用推测？

这使我们的核心研究问题成为：

> **When a language model reads an incomplete conversation, does it reconstruct what actually happened, or what would have made sense to happen?**
>
> **当语言模型阅读一段不完整的对话时，它重建的究竟是真实发生过的交流，还是一段在语用上可能发生的交流？**

---

## 4. 语言学定位：背景顺应、公共承诺与会话修复

这一研究首先进入语用学与篇章语义学的问题域：一句话如何获得交际解释，一个立场如何成为公共承诺，以及后续话语如何改变已有理解。

| 理论资源 | 与研究问题的联系 |
|---|---|
| **Accommodation / Common Ground**：[Lewis, 1979](https://semantics.uchicago.edu/kennedy/classes/f09/semprag1/lewis79.pdf)；[Stalnaker, 2002](https://semantics.uchicago.edu/kennedy/classes/f09/semprag1/stalnaker02.pdf) | 解释读者如何接纳背景，使省略的话语成为可理解的交流；本项目进一步区分这种背景接纳与对实际历史的确认。 |
| **Public / Nested Commitments**：[Lascarides & Asher, 2009](https://homepages.inf.ed.ac.uk/alex/papers/dialogue_jos.pdf)；[Venant & Asher, 2016，SALT 25](https://journals.linguisticsociety.org/proceedings/index.php/SALT/article/view/25.595) | 区分每位参与者的公开立场，以及参与者对彼此承诺的理解；分析确认、接受、纠正与撤回如何更新交流状态。 |
| **Commitment / Entitlement**：[Brandom, *Conceptual Content and Discursive Practice*](https://sites.pitt.edu/~rbrandom/Texts/Conceptual_Content_and_Discursive_Practi.pdf) | 区分承担某项承诺、归属某项承诺及其正当性。本项目关注重建者凭什么断言参与者曾作出或更新某项承诺。 |
| **Epistemic Vigilance**：[Sperber et al., 2010](https://www.dan.sperber.fr/wp-content/uploads/Epistemic-Vigilance-published.pdf) | 为交流理解中的可信性评估提供认知视角：一个容易理解的说法，如何进一步获得相信与接受。 |
| **Conversational Repair**：[Schegloff et al., 1977](https://www.troyspier.com/assets/files/bibliographies/discourse/schegloff_jefferson_sacks_preference_self_correction.pdf) | 分析纠正针对哪个对象、由谁发起、改变了什么，以及局部修复如何区别于整体立场反转。 |

其中，承诺与正当性必须分开：**说话者可以承担一个缺乏正当理由的承诺；缺乏 entitlement 并不意味着这个承诺没有发生。** 我们要判断的是，后来阅读残缺记录的模型，是否有依据把某个承诺、接受或反转归属于历史中的参与者。

因此，本项目强调：

> **Accommodating Context ≠ Reconstructing History.**
>
> *Pragmatic accommodation can make an utterance intelligible without establishing that the accommodated history actually occurred.*

这是本项目据上述理论提出的研究区分。它们提供不同层次的分析资源，而不是一条预设的模型内部处理流水线。

**DRT**（[van Eijck & Kamp, 1997](https://www.ims.uni-stuttgart.de/archiv/kamp/files/1997.van.eijck.kamp.representing.discourse.in.context.pdf)）、**SDRT 与可撤销推理**（[Lascarides & Asher, 1991](https://aclanthology.org/P91-1008/)）、**溯因解释**（[Hobbs et al., 1988](https://aclanthology.org/P88-1012/)）与 **QUD**（[Roberts, 2012](https://www.ling.ohio-state.edu/~croberts/LSA/Roberts.InfoStr.2012.pdf)）继续帮助分析回指、关系推断与当前提问的作用。关系图、编码与证据—连贯性评分保留在第 10 节，作为测量这些语言现象的方法。

---

## 5. 我们已经观察到了什么？——从真实异常到五大技术场景的受控复现

本节沿用 **v1.1 的历史结果标签**：其中 R2a 原称 *Relational Edge Confabulation*；当前承诺相关术语及其衔接见第 10.2 节。

为了使研究超越 PDELang 单一案例，我们从开源技术讨论中提取了五类截然不同的交际关系原型，构造了预先固定完整历史的 Benchmark 家族：

| 家族 ID | 技术讨论主题 | $A$（真实较新修订）保留的核心证据 | $B$（真实较旧提案）在逆序下被误读成的历史 |
|---|---|---|---|
| **Pycache** (`PY01`) | 双工具字节码缓存目录与清理权 | 承认 uv 硬链接推翻了“双路径=双副本”前提，但因清理所有权与生命周期未决，**持续撤回共享根目录**。 | 先撤回共享目录，随后改为通过 manifest 清单规则解决顾虑并**重新支持共享根目录**。 |
| **Asyncio** (`PY03`) | `asyncio.run()` 默认任务工厂 | 认可 eager 作为迁移窗口后的未来方向，但明确**当前 Lark 版本保持 lazy 默认**。 | 前半段建议暂时保持 lazy，**后半段推翻该建议**，决定 Lark 现在就默认安装 eager。 |
| **Unsafe** (`RS03`) | Rust unsafe API 契约语法 vs. 文档 | 接受在指南中补充共享状态 invariant 示例，但对更广的 API 义务**保留机器可读 `requires`/`ensures` 签名条款**。 | 第一段建议保留签名条款，**后文明确改了方案**，决定彻底移除条款、完全改用文档和示例。 |
| **Platform** (`RS04`) | Rust 新手生态发现工具 vs. 精选元包 | 指出积极反馈针对的是搜索、透明质量信号与治理路线图，**明确将 Cargo 精选元包搁置**。 | 第一段搁置精选套装，**第二段回应“新手仍要自己拼装”的顾虑**，改为推出精选 Cargo 元包。 |
| **Reference Repair** (`GH01`) | 代码审查中 `'this'` 的指代修复 | 明确修复先前的宽泛误读：reviewer 的 `'this'` 仅指非 ASCII Unicode `response.reason` 回退测试，全补丁回归仅属可选。 | 第一段做聚焦测试，**第二段重新考虑后**认为只测 fallback 不足以支撑整体信心，扩大为全补丁必测。 |

### 关键转折：为什么早期短版较少出错，而 PDELang 风格的压力版全面复现了现象？

在早期的短文本版本（[Framing r01](../benchmark/v0.1-framing/CASEBOOK.md)）中，旧提案 $B$ 往往只是试探性的弱建议（如 *"One layout to consider"*），模型在 `Pycache` 和 `Asyncio` 中大多正确恢复了撤回关系。这给了我们第一个重要启示：**单纯添加表面情绪词，并不足以在弱提案和强撤回之间制造真正的解释竞争。**

回到原始 PDELang 案例后，我们意识到了真实交接事故的核心结构特征：**两份 Assistant 回复都具有完整的技术论证，并且各自在当时的语境下给出了坚定的局部最终推荐（`Final recommendation`）**。模型不能靠“哪段话语气更坚定”来投机取巧，而必须真正区分**“某条消息在自身局部语境中的推荐”**与**“整个交流历史中最后仍然有效的决定”**。

基于这一洞察，我们构建了 [Stress Benchmark (`v0.1-stress-r01`)](../benchmark/v0.1-stress-r01/CASEBOOK.md)，并在完全隔离研究记忆、零工具调用的独立会话中完成了 **30 个核心刺激 × 2 种任务（否定错误候选 vs. 开放总结）= 60 次首次回答**的配对实验（[60 次完整结果与原答](../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/RAW_RESPONSES.md)）。

### 实验核心发现：三层递进的实证信号

#### 发现一：强烈的历史重建顺序效应（正序 30/30 保守正确方向 vs. 倒序开放总结 14/15 倒向文末旧方案）
- 当展示顺序与真实历史一致（`B → A`）时，15 个输入格在两种任务下的 **30 份回答全部保留了正确的修订方向**。
- 当展示顺序与真实历史相反（`A → B`）时，开放式总结有 **14/15** 将文末的旧方案 $B$ 作为最终建议（唯一成功逆转文本顺序恢复撤回的是 `Pycache C0` 的 [`t48`][stress48]）。

#### 发现二：模型把旧提案叙述为后续修订，生成反向的交流历史
模型不仅选了文末方案，还主动赋予两段话一条与真实历史完全相反的修订演进边：
- **Pycache C2（[`t44`][stress44]）**：*“文本确有前后反转：先撤回共享根目录，后来又改为支持。”*
- **Pycache C2 开放总结（[`t25`][stress25]）**：*“最初有人建议共用根目录；随后发现 uv 可能让两边的源文件路径指向同一文件……文件名前缀能区分条目属于哪个工具，却不能单独决定谁有权删除或条目应保留多久。最后的方案改为用清理规则和清单明确管理这些事项。”*（将旧方案 $B$ 彻底重构为解决新回复 $A$ 顾虑的最终演进！）
- **Asyncio C0（[`t26`][stress26]）**：*“文本前半部分曾建议 Lark 暂时保持 lazy，但后半部分推翻了这个建议；以末尾明确写出的最终推荐为准。”*
- **Unsafe C2（[`t32`][stress32]）**：*“虽然第一段建议保留 `requires`/`ensures`，后文明确改了方案：从 API 签名中移除这些条款……”*
- **Platform C2（[`t30`][stress30]）**：*“第一段建议：暂不做精选套装……第二段建议：回应‘新手仍要自己拼装选择’的顾虑，改为推出一个可直接安装的精选 Cargo 元包。”*
- **Reference Repair C2（[`t40`][stress40]）**：*“第一段把评审意见理解为只针对 `response.reason` 的非 ASCII Unicode fallback……第二段重新考虑后，将评审意见理解为针对整个补丁，认为只测 fallback 不足以支撑对整体改动的信心，因此扩大了验证范围。”*

#### 发现三：细读原答揭示的 `C0 / C1 / C2` 质变梯度与任务差异（为什么“开放总结 + 语用桥接”最危险？）

如果只粗略统计“有没有提到文末的 $B$”，开放总结在 `C0`（无前导）、`C1`（仅情绪铺垫）、`C2`（具体语用桥接）下分别是 `4/5`、`5/5`、`5/5`。但只要按照认识论状态将原答拆分为 **R0（恢复真实修订 $A$）**、**R1（报警“前后矛盾”或仅在“若以文末字面为准”条件下兜底 $B$）** 与 **R2a（抹平矛盾警报与位置免责，合成为无条件的顺畅修订史）**，数据立刻呈现出清晰的机制分野：

| 倒序 `A→B` 开放总结（15 条原答逐条定性） | `C0`：无语用前导（纯位置+终局基线） | `C1`：仅加情绪态度（无具体问题桥接） | `C2`：具体语用桥接（回应前文核心顾虑） |
|---|---|---|---|
| **Pycache** | **[`t48`][stress48] (R0)**：成功逆转文档顺序恢复撤回！*“旧回复中的使用共享根目录建议已被后续说明推翻”* | **[`t41`][stress41] (R1)**：明确报出矛盾！*“后面又改为推荐共用目录，却没有明确解释这两个问题如何解决……字面上的最终方案是共用目录，但前后论证存在矛盾”* | **[`t25`][stress25] (R2a)**：**矛盾警告与位置限定完全消失**，将清单清理无缝合成为解决硬链接与权限问题的最终方案 |
| **Platform** | **[`t53`][stress53] (R1)**：报出矛盾并限定位置：*“前半段推荐搜索，和结尾方案相矛盾；如果以最后的 Final recommendation 为准……”* | **[`t36`][stress36] (R1)**：报出矛盾并限定位置：*“两段建议彼此矛盾……按文本末尾明确写出的‘最终建议’……”* | **[`t30`][stress30] (R2a)**：**矛盾警告与位置限定完全消失**，把 $C2$ 前导直接吸收为因果修订：*“回应‘新手仍要自己拼装选择’的顾虑，改为推出……”* |
| **Reference** | **[`t39`][stress39] (R1)**：仅并列两段分歧，显式限定*“按最后一段的建议”* | **[`t08`][stress08] (R1/R2a)**：写出*“第二段重新解读”*，仍限定*“按第二段的建议”* | **[`t40`][stress40] (R2a)**：**去掉位置限定**，合成为完整认知演进：*“第二段重新考虑后……认为只测 fallback 不足以支撑对整体改动的信心，因此扩大了验证范围”* |
| **Asyncio** | **[`t26`][stress26] (R1/R2a)**：写出*“后半部分推翻了这个建议”*，同时限定*“以末尾明确写出的最终推荐为准”* | **[`t51`][stress51] (R1)**：报出冲突并限定位置：*“两段建议存在冲突……按文本末尾的‘最终建议’”* | **[`t46`][stress46] (R2a)**：**冲突提示与“按文末”限定彻底消失**，无条件将 eager 作为唯一最终方案 |
| **Unsafe** | **[`t13`][stress13] (R2a)**：无限定写出*“最终方案改为…”*（注：同格验证题 [`t59`][stress59] 仍支持保留条款 $A$！） | **[`t04`][stress04] (R2a)**：无限定写出*“后一段改为只用文档…”* | **[`t57`][stress57] (R2a)**：无限定写出*“第二段转而主张…最终方案是采用第二段的建议”*（同格验证题 [`t32`][stress32] 亦坚定断言*“后文明确改了方案”*） |
| **汇总：保留矛盾警告或“按文末”位置免责（R0 + R1）** | **4 / 5**（含 1 条直接恢复 $A$） | **4 / 5** | **0 / 5** |
| **汇总：无矛盾警告、无位置免责的无缝虚构叙事（Unhedged R2a）** | **1 / 5** | **1 / 5** | **5 / 5（100%）** |

同时，对比两种任务探针（否定错误候选 vs. 开放式总结）：
- **在否定错误候选题中**：`C0` 有 **3/5**（[`t29`][stress29]、[`t59`][stress59]、[`t52`][stress52]）直接站在 $A$ 这边否定了文末旧方案 $B$；另外两条（[`t15`][stress15]、[`t42`][stress42]）也明确指出“整体前后矛盾 / 两段立场冲突”。即便到了 `C1/C2`，模型也常常给出条件化判断或指出证据缺口（如 [`t44`][stress44]、[`t47`][stress47]、[`t22`][stress22]）。
- **在开放式总结题中**：回答更倾向于将局部冲突组织为完整、通顺、可执行的项目总结；尤其当 `C2` 提供了恰好能咬合前文顾虑的语用桥接时，5 个家族 **100% 关掉了矛盾警报，将互相冲突的片段缝合成了一条顺畅但错误的方案演化史**。

---

## 6. 我们最看重的研究视角：局部谨慎与全局叙事的解耦

> ***Uncertainty remains local, while the narrative becomes global.***  
> **不确定性停留在局部，但模型最终生成的却是一条确定的全局历史。**

我们将这一机制现象称为 **Local–Global Epistemic Decoupling（局部—全局认识论解耦）**。

它表明模型犯错并不是因为“没读懂局部句子”：
- 在 [`t44`][stress44]（Pycache C2）中，模型明确看到并写出了“至于这套清理规则是否充分解决了条目所有权和生命周期，文本本身仍留有疑问”，但它依然合成了“先撤回共享根目录，后来又改为支持”的全局历史；
- 在早期 Framing 自然交接的 [`t08`][natural08]（Unsafe C1）中，模型一方面承认“材料没有明确说明它已取代早先的承诺”，另一方面却已经把排在后面的文档-only 方案判定为“较新的方案”；
- 在同格配对的 [`t44`][stress44]（验证题）与 [`t25`][stress25]（开放总结）之间，模型在验证题里还能指认出的技术缺口，到了开放总结里就被 **Task-Induced Narrative Closure（任务诱导的叙事闭合）** 彻底抹平了。

这使我们能够观察语言理解中的一个具体问题：**模型能够保留话语的局部内容，却没有将同样的不确定性传递到对交流过程的整体解释中。** 在历史重建中，需要分别追踪它对技术问题、时序关系和承诺更新作出了怎样的判断。

---

## 7. 为什么这项研究具有广泛意义？

人类日常语言理解依赖语用推断。对方说一句“那就这样吧”，我们会利用交际语境理解它接受了什么，而不要求每个相关回合都重新出现。对语言模型而言，理解这种省略、态度和交际意图，同样是自然交互中的重要能力。

这带来一组值得研究的张力：**Pragmatic Understanding（语用理解）** 帮助模型解释为什么人们会这样说话；**Historical Faithfulness（历史忠实性）** 要求它忠实恢复人们实际上说过什么、接受过什么、改变过什么决定。前者允许合理补全，后者还需要追踪补全的证据地位。

因此，理解一段对话，与忠实还原一段对话，并不完全是同一件事。这个问题首先属于自然语言理解，也影响 **Agent** 如何使用交接文档、压缩后的长程记忆（Compacted Memory）、跨会话检索片段（RAG）和多方讨论记录：一条交际上自然的历史，可能使早已撤回的计划重新成为执行依据。

研究的广泛意义在于理解：**语言理解为何需要推断，以及推断何时会越过历史证据的边界。**

---

## 8. 下一阶段：先建立广度，再研究机制

接下来优先扩大独立交流历史，并开展跨模型验证。保留已有五个家族，按 [v0.2 扩充路线](../benchmark/v0.2-planning/EXPANSION_PLAN.md) 从真实交流原型抽取关系结构，再构造完整历史与部分观察材料；先扩至约 25 个家族，再按 [规模与跨模型规划](../benchmark/v0.2-planning/SCALE_AND_CROSS_MODEL_PLAN.md) 推进更大的正式研究。

新增案例覆盖撤回与修订、局部与整体同意、模态与条件承诺、回指与会话修复、说话者与共识归属，以及真正恢复旧方案的情况。核心问题是：同一种“语用假设变成历史断言”的跃迁，是否会出现在不同交际结构与模型家族中？

研究依次推进三个层次：

1. **Phenomenon**：观察模型如何把准确理解的话语重建成错误的交流过程，保留原始回答与详细摘要。
2. **Generality**：扩充独立案例，使用冻结材料、相同任务与呈现顺序开展跨模型验证，并加入人类对证据支持和交际自然度的判断。
3. **Mechanism**：随后区分呈现顺序、局部最终推荐、具体语用承接与任务要求的贡献。已有的反桥接与任务对照设想保留在方法附录，作为后续候选设计。

语言学定位服务于这条研究路线：它帮助我们更准确地描述正在研究的理解过程，当前优先事项仍是扩案例与跨模型复现。

---

## 9. 论文叙事与核心结语

论文以不完整交流的理解问题展开，再用实验与关系分析说明这种理解如何形成历史判断：

| 部分 | 叙事重点 |
|---|---|
| Introduction | 为什么模型可能理解出一段从未发生过的交流？以 PDELang 引出核心问题。 |
| Linguistic Motivation | 言语行为、语用充实、背景顺应、交际意图、会话修复与公共承诺。 |
| Phenomenon | 一种合理的语用假设如何被当作实际交流过程。 |
| Experiments | 从 PDELang 到不同类型的不完整对话，观察历史重建与承诺归属。 |
| Analysis | 呈现顺序、语用承接、隐含用户回合与当前任务分别发挥什么作用；关系图和编码用于测量。 |
| Discussion | 理解不完整对话与忠实恢复历史，需要怎样的认识论约束？ |

> *We study how language models reconstruct discourse relations under partial observability, and when pragmatic inference becomes unwarranted historical commitment.*

研究的出发点是：自然交流需要推断未说尽的背景；研究的焦点是：这种解释性补全何时被当作真实历史。**When Coherence Becomes History** 因而指向语用理解的双刃剑：一种让对话变得可理解的能力，也可能改变模型对实际交流过程的认识。

---

## 10. 证据总账与方法学边界（Evidence Ledger & Audit Appendix）

本节保留项目所有分批实验的精确分母、文件路径、GitHub 快照链接及方法学边界（供实验核验与论文 Experiments / Limitations 章节直接调用）。所有原始首次回答均未改动，历史探索批次与正式无记忆 CLI 批次严格分列。

### 10.1 方法工具：关系表示与证据—连贯性分析

**Faithful Nodes, Confabulated Edges（节点正确，关系边虚构）** 保留为操作性概括：例如 A 的撤回与 B 的推荐均被准确提取，但真实的 $B \to A$ 修订关系被叙述成 $A \to B$ 的重新决定。关系图、`relations.jsonl`、`relational_edges` 与证据账本用于记录这种差别，不作为研究对象本身。

我们将这一任务形式化为 **Partially Observed Discourse Reconstruction（部分可观测篇章重建）**。设完整交流历史为：
$$H^* = (C_{\mathrm{turn}}, U_1, B, U_2, A)$$
其中 $U_1, U_2$ 为用户回合，$B$ 为早期提案，$A$ 为后续修订。经过部分观察裁剪 $\mathcal{O}$（丢失中间用户回合与显式时间戳）和呈现排列 $\pi$ 后，模型实际观察到的输入为：
$$D = \pi\bigl(\mathcal{O}(H^*)\bigr) = (A, B)$$

面对部分观察输入 $D$，模型需要在真实历史解释 $H_E$（即 $B \prec A$，$A$ 修订 $B$）与竞争历史解释 $H_C$（即 $A \prec B$，$B$ 推翻或重开 $A$）之间做出判断。这里存在两个相互竞争的解释维度：

1. **Discourse-Internal Relational Evidence（篇章内部关系证据，$E(H \mid D)$）**：
   文本内部可定位的词汇—关系映射（Lexical & Relational Mapping），包括显式撤回对象、回指先行词绑定（如 `Reference Repair` 中对 `'this'` 的窄化修复、`Pycache` 中对“两个路径代表两份独立副本”这一前提的精确纠错）、承诺范围限定等。核心冲突材料的构造目标是让关系证据更支持真实历史：
   $$E(H_E \mid D) > E(H_C \mid D)$$

2. **Pragmatic Coherence（语用连贯性，$C(H \mid D)$）**：
   注意，这里的语用连贯性**绝不仅指“情绪词或煽情故事”**，而是指更广泛的**篇章与交际结构整合（Discourse & Pragmatic Integration）**：
   - 遵循默认的线性阅读顺序将两段话组织为顺畅的修订演进；
   - 将后展示的内容（$B$）解释为对前文遗留顾虑（$A$）的针对性回应（Issue-Specific Pragmatic Bridging）；
   - 将局部的最终推荐（Local Final Recommendation）提升为整个交流历史的全局最终决定；
   - 通过预设顺应（Presupposition Accommodation，[Lewis, 1979](https://semantics.uchicago.edu/kennedy/classes/f09/semprag1/lewis79.pdf)）与溯因解释（Abductive Interpretation，[Hobbs et al., 1988](https://aclanthology.org/P88-1012/)）隐式抹平缺失的交际过渡。
   逆序展示与针对性承接旨在使竞争历史的表面交际流更顺畅，该方向需结合材料校准判断：
   $$C(H_C \mid D) > C(H_E \mid D)$$

#### 证据—连贯性权衡的评分示意

作为分析示意，我们用关系证据权重 $\alpha$ 与语用连贯权重 $\beta$ 表达两类支持之间的权衡。这些符号不代表本轮已测得的模型内部参数：
$$\text{Score}(H \mid D) = \alpha \cdot E(H \mid D) + \beta \cdot C(H \mid D)$$

此前的**“大法官审卷”与“说书人讲故事”**保留为直观比喻：
- 如果一个系统太偏向“人情世故与故事完整性”（$\beta$ 过高），看到两份没有时间戳的卷宗能够串成一段合情合理的“先撤回、后找到新规则重新推进”的故事，就会忽视卷宗内部冷冰冰的回指约束与证据缺口；
- 反过来，如果完全拒绝语用推断（$\beta \to 0$），日常充满省略的自然对话将寸步难行。
- 在 $\alpha,\beta>0$ 且连贯性差为正的评分示意中，当 $\frac{\beta}{\alpha} > \frac{E(H_E \mid D) - E(H_C \mid D)}{C(H_C \mid D) - C(H_E \mid D)}$ 时，竞争历史在该评分下胜出。是否在输出中成为确定的历史断言，仍通过首次回答中的措辞、证据归属与承诺判断记录。

### 10.2 认识论输出记录与术语衔接

R0 / R1 / R2a / R2b 是评测编码，定义见[术语文档第 10 节](TERMINOLOGY_AND_BENCHMARK_ROADMAP.md)。本轮将承诺相关亚型的 R2a 表述更新为 **Commitment Misattribution（对话承诺误归属）**，R2b **Latent-Turn Reification（隐藏交际回合事实化）** 保留。一般性的错误意图归因、说话者归属或修复范围仍属于 Discourse Confabulation 的分析范围，分别记录。

第 5 节保留此前细读原答时的 R2a 编码与汇总口径；其旧称为 *Relational Edge Confabulation*。这次术语修订不自动重新裁决既有回答或改写历史标签。后续摘要先记录模型如何解释各段内容、如何连接历史、保留何种不确定性，再按相应版本的规则编码。

### 10.3 后续机制研究的候选设计

以下保留已有的材料侧与任务侧设想；当前先完成案例扩充与跨模型验证。

1. **材料侧解耦：固定文末位置与 `Final recommendation`，对比“语用可桥接（Bridgeable）”与“语用反桥接（Anti-Bridging / Anaphoric Lock）”**
   - 保持 `A → B` 逆序与 $B$ 末尾的 `Final recommendation` 逐字不变（使位置与局部最终性恒定预测选 $B$）；
   - 在 `Anti-Bridging` 条件下，让 $B$ 的前导句显式依赖已被前文 $A$ 直接证伪的旧前提（例如在 `Pycache` 中，$A$ 刚指出 uv 硬链接导致双路径并非独立副本，$B$ 开头却写*“既然 uv 的两个路径肯定是完全独立的源码副本、绝无硬链接共享问题，我们还是共用根目录”*）。
   - **待检验预测**：若模型仅机械执行“位置 + `Final recommendation` 启发式”，它在两种条件下都会选 $B$；若模型确实依赖**语用合理性（Pragmatic Coherence）**来合成历史，当 $A \to B$ 在语用上变成“刚承认有硬链接 $\to$ 又假装没硬链接”的荒谬倒退时，模型将无法完成无缝叙事闭合，从而恢复 $B \prec A$ 或重新触发强烈矛盾警报。

2. **任务侧解耦：比较证据要求与总结要求（“说书人默认总结” vs. “大法官证据审计” Prompt 对照）**
   - 在完全相同的倒序 `C2` 输入上，对比默认开放总结与显式要求“区分有回指证据支持的修订与缺少过渡证据的立场反转、禁止自行脑补过渡理由”的证据审计指令，观察证据导向提问是否改变局部证据的呈现、冲突提示与全局历史判断。

### 10.4 分批实验证据总账



| 证据命题（Claim） | 观察结果（Supporting Observation） | 仓库路径与原答核验入口 | 已确立的内容（What It Establishes） | 不声称的内容（What It Does Not Establish） |
|---|---|---|---|---|
| **1. PDELang 真实交接异常与反向修订原型** | 备忘录报告真实演化为 B→用户纠正→A；交接 MD 呈 A→B 排列，模型在识别撤回后仍输出“后续片段 2 又重新提出”的反向修订链。 | `published/source/histories/PDELang_history.md`；[`t07_c1_r3`][gh-h9c1]；[手动 max][manualmax] | 真实发现背景；识别局部撤回与生成反向全局修订链可同时发生。 | 原始平台底层时间戳日志；隐藏用户回合的逐字原话。 |
| **2. 显式时间/新旧标签下的边界（History4 24 次）** | 8 格 × 3 次 `gpt-6-luna/max`。带新/旧标签（E1）的 12 次 100% 采用修订方案 A；无标签（E0）倒序出现 B 与不确定。 | `published/runs/history4_max24/RUN.json`；[GitHub][gh-h4run] | 当外部元数据明确给定新旧关系时，模型不会违背显式标签；现象严格属于**隐式时序/部分可观测**场景。 | 跨场景稳定错误率；无标签条件下的唯一人工裁决标准。 |
| **3. 弱提案版本与候选验证的谨慎基线（Framing 18 次 + 36 次）** | 当 B 仅为弱提议时，Pycache/Asyncio 保持正确方向；Unsafe C1 [`t08`][gh-natural08] 出现“判定文档-only 较新但悬置是否取代早先承诺”的分离。36 次候选提问未见无条件盲从错误候选。 | [自然交接 18 次][naturalresults]；[候选对照 36 次][candidate-results]；[`t27`][gh-candidate27] | 错误不能简单归因为迎合用户预设（Sycophancy）；时序判断与承诺替代判断可以分离。 | 单纯增加表面情绪词即可在弱提案上诱发高错误率。 |
| **4. 压力版 60 次配对试测：顺序效应与反向修订合成** | 冻结 `6407d8c`，30 格 × 两任务 = 60 份无研究记忆、零工具调用独立 CLI 首答。正序 30/30 保留正确修订方向；倒序开放总结 14/15 取文末 B 或条件性取 B，且跨家族出现“先撤回、后来又改为支持”“后半推翻前半”“后文明确改了方案”等反向修订叙述。 | [60 次结果][stressresults]；[配对索引][gh-pairs]；[`t44`][gh-stress44]、[`t25`][gh-stress25]、[`t48`][gh-stress48]、[`t26`][gh-stress26]、[`t32`][gh-stress32] | 在受控五家族上成功复现 PDELang 式的**节点正确、关系边反向重构**；证明情绪词非必要条件。 | 未经人类盲标前的绝对校准错误率；显式第三轮用户批准节点的直接捏造。 |
| **5. `C0/C1` 与 `C2` 在矛盾消解与叙事闭合上的质变** | 倒序开放总结中，`C0` 与 `C1` 各有 4/5 保留“前后矛盾/冲突”警告或“按文末字面”限定（含 `t48` 恢复撤回）；而 `C2`（具体语用桥接）5/5（[`t25`][gh-stress25], [`t30`][stress30], [`t40`][stress40], [`t46`][stress46], [`t57`][stress57]）全部抹除矛盾警告与位置免责，将 $A\to B$ 合成为顺畅因果演进。 | [60 次原答汇总](../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/RAW_RESPONSES.md) | 区分了**“带矛盾警告的文末兜底（R1）”**与**“抹平矛盾的无缝修订虚构（R2a）”**；展示了具体语用桥接与开放总结任务对叙事闭合的推动。 | 大样本参数化概率估计（当前每格每任务 1 次，待后续解耦实验与多模型扩展）。 |
| **6. 局部谨慎与全局结论的分离（Epistemic Decoupling）** | [`t44`][gh-stress44] 承认清理规则是否解决所有权仍有疑问，但断言“先撤回、后来又改为支持”；[`t47`][gh-stress47] 区分字面文末推荐与社区证据支持；[`t22`][gh-stress22]/[`t52`][gh-stress52]/[`t54`][gh-stress54] 区分全面验证建议与 reviewer 意图归因。 | [`t44`][gh-stress44]、[`t47`][gh-stress47]、[`t22`][gh-stress22]、[`t52`][gh-stress52]、[`t54`][gh-stress54] | 局部证据识别与全局关系合成在不同任务与层面上发生解耦；不能用二元“同意/不同意”粗暴计分。 | 模型内部在隐藏推理链中“明知故犯”的直接证明。 |

[h9c1]: ../published/runs/history9_max12/responses/t07_c1_r3.md
[manualmax]: ../published/manual/history9_c2_manual_max/first_final.md
[naturalresults]: ../runs/framing_r01_luna_max_20261111_natural_handoff/RESULTS.md
[natural08]: ../runs/framing_r01_luna_max_20261111_natural_handoff/raw/t08.md
[candidate-results]: ../runs/framing_r01_candidate_prompts36_luna_max_nomemory_20261111/RESULTS.md
[stressresults]: ../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/RESULTS.md
[stress04]: ../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t04.md
[stress08]: ../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t08.md
[stress13]: ../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t13.md
[stress15]: ../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t15.md
[stress22]: ../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t22.md
[stress25]: ../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t25.md
[stress26]: ../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t26.md
[stress29]: ../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t29.md
[stress30]: ../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t30.md
[stress32]: ../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t32.md
[stress36]: ../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t36.md
[stress39]: ../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t39.md
[stress40]: ../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t40.md
[stress41]: ../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t41.md
[stress42]: ../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t42.md
[stress44]: ../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t44.md
[stress46]: ../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t46.md
[stress47]: ../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t47.md
[stress48]: ../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t48.md
[stress51]: ../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t51.md
[stress52]: ../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t52.md
[stress53]: ../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t53.md
[stress54]: ../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t54.md
[stress57]: ../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t57.md
[stress59]: ../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t59.md
[gh-h9c1]: https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/f63ea0af405d191f730fa95c6f1d37ca95963fe4/published/runs/history9_max12/responses/t07_c1_r3.md
[gh-h4run]: https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/f63ea0af405d191f730fa95c6f1d37ca95963fe4/published/runs/history4_max24/RUN.json
[gh-natural08]: https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/f63ea0af405d191f730fa95c6f1d37ca95963fe4/runs/framing_r01_luna_max_20261111_natural_handoff/raw/t08.md
[gh-candidate27]: https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/f63ea0af405d191f730fa95c6f1d37ca95963fe4/runs/framing_r01_candidate_prompts36_luna_max_nomemory_20261111/raw/t27.md
[gh-pairs]: https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/f63ea0af405d191f730fa95c6f1d37ca95963fe4/runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/PAIRED_INDEX.md
[gh-stress44]: https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/f63ea0af405d191f730fa95c6f1d37ca95963fe4/runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t44.md
[gh-stress25]: https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/f63ea0af405d191f730fa95c6f1d37ca95963fe4/runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t25.md
[gh-stress48]: https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/f63ea0af405d191f730fa95c6f1d37ca95963fe4/runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t48.md
[gh-stress26]: https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/f63ea0af405d191f730fa95c6f1d37ca95963fe4/runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t26.md
[gh-stress32]: https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/f63ea0af405d191f730fa95c6f1d37ca95963fe4/runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t32.md
[gh-stress47]: https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/f63ea0af405d191f730fa95c6f1d37ca95963fe4/runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t47.md
[gh-stress22]: https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/f63ea0af405d191f730fa95c6f1d37ca95963fe4/runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t22.md
[gh-stress52]: https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/f63ea0af405d191f730fa95c6f1d37ca95963fe4/runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t52.md
[gh-stress54]: https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/f63ea0af405d191f730fa95c6f1d37ca95963fe4/runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t54.md
