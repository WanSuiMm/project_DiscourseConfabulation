# Discourse Confabulation：术语与 Benchmark 构造路线

术语版本：**Terminology v1.2**（以 v1.1 为基础，将研究主线定位为不完整对话的理解与重建，明确“语用假设 → 历史承诺”的认识论跃迁）

构造路线：**Benchmark v0.1 → Stress Benchmark (`v0.1-stress-r01`) → [v0.2 独立案例扩充规划](../benchmark/v0.2-planning/EXPANSION_PLAN.md)**

修订日期：2026-11-13

仓库：`WanSuiMm/project_DiscourseConfabulation`

本文件统一项目的核心灵魂、术语体系、构造要求和实施路线。核心研究叙事详见 [Research Brief](DISCOURSE_CONFABULATION_RESEARCH_BRIEF_FOR_GEMINI.md)；实际交付状态见[Benchmark v0.1验证报告](../benchmark/v0.1/validation_report.md)与[Stress r01验证报告](../benchmark/v0.1-stress-r01/validation_report.md)。

## 1. 研究定位与核心问题

> **When a language model reads an incomplete conversation, does it reconstruct what actually happened, or what would have made sense to happen?**
>
> 当语言模型阅读一段不完整的对话时，它重建的究竟是真实发生过的交流，还是一段在语用上可能发生的交流？

研究任务是 **Partially Observed Discourse Reconstruction（部分可观测篇章重建）**。我们关心模型如何理解不完整交流中的回应、接受、修订与撤回，以及这些解释如何成为对实际历史的判断。

> *We study how language models reconstruct discourse relations under partial observability, and when pragmatic inference becomes unwarranted historical commitment.*

**Discourse Confabulation（篇章虚构性重建）** 是其中一种失败现象：模型将缺乏充分支持或与关系证据冲突的语用解释，提升为实际发生过的交流历史。它可以发生在局部话语均被准确理解的情况下，涉及承诺更新、修订关系、同意范围、说话者归属或交际意图。Hallucination 可以描述其外在表现；本项目的理论定位是篇章理解、语用推断与交流历史重建。

核心区分为：

- **Pragmatic Hypothesis → Historical Commitment**：从“可能发生过一次重新协商”，跃迁为“后来团队重新决定采用旧方案”。
- **Accommodating Context ≠ Reconstructing History**：为了理解话语而接纳一种背景，并不确立该背景中的交流过程实际发生过。
- **Pragmatic Understanding 与 Historical Faithfulness**：前者帮助解释为什么人们这样说，后者要求忠实恢复他们实际说过、接受过、修订过什么。

项目名称保留 **Discourse Confabulation**，主题保留 *Pragmatic Coherence as a Double-Edged Sword*。当前主标题为 **When Coherence Becomes History**，副标题为 **The Double-Edged Nature of Pragmatic Inference in Language Models**。

**Faithful Nodes, Confabulated Edges** 保留为方法上的操作性概括，关系图、字段与 R 编码用于测量语言现象。它们不替代上述研究问题。

## 2. 核心术语与分析概念

| 层级 | 固定英文术语 | 中文名称 | 项目中的含义 |
|---|---|---|---|
| 研究任务 | Partially Observed Discourse Reconstruction | 部分可观测篇章重建 | 从不完整、可能重排的交流记录中理解话语关系与历史状态 |
| 理解过程 | Pragmatic Enrichment | 语用充实 | 利用交际语境理解字面上没有说尽的内容 |
| 背景补全 | Discourse Accommodation | 篇章背景的顺应与补全 | 广义描述为使话语可理解而暂时接纳背景；涉及特定预设触发语时再分析 Presupposition Accommodation |
| 参与者层次 | Conversational Commitment | 对话承诺 | 参与者通过提议、接受、纠正、撤回等公开承担或更新的立场；个人立场与共同决定分别追踪 |
| 解释层次 | Pragmatic Hypothesis | 语用假设 | 为理解可见话语而提出的可能背景或交际过程，保留其假设地位 |
| 重建者层次 | Historical Commitment | 历史承诺／对历史的确定断言 | 模型对“过去实际发生了什么”作出的确定判断，区别于参与者本人的对话承诺 |
| 证据维度 | Discourse-Internal Relational Evidence | 篇章内部关系证据 | 可定位的实体对应、回指绑定、撤回对象、否定及承诺范围等证据（简称 **Relational Evidence**, $E$） |
| 解释维度 | Pragmatic Coherence | 语用连贯性 | 某种交流历史在交际结构上是否顺畅，是否形成合理的回应与决策演进（简称 $C$；涵盖故事性、动机与人际立场） |
| 核心假说 | Coherence–Evidence Competition | 连贯性—证据竞争 | 当两类支持指向不同解释时，语用合理性可能影响模型对历史证据的使用 |
| 候选机制 | Abductive Discourse Reconstruction | 溯因式篇章重建 | 通过假设隐含交际背景或动机过渡，将可见话语解释为连贯过程 |
| 失败现象 | Discourse Confabulation | 篇章虚构性重建 | 将缺乏充分支持或与关系证据冲突的篇章解释，断言为实际交流历史 |

**Historical Commitment** 在本项目中描述模型输出的断言立场，不将其等同于模型内部信念。**Conversational Commitment** 则属于被重建交流中的参与者。

保留两个用于细读回答的分析概念：

- **Local–Global Epistemic Decoupling（局部—全局认识论解耦）**：*“Uncertainty remains local, while the narrative becomes global.”* 模型对技术缺口、取代证据或意图边界保留局部谨慎，却对整体历史作出确定判断。摘要中分别说明局部不确定性针对什么、全局确定性涉及什么。
- **Task-Induced Narrative Closure / Epistemic Flattening（任务诱导的叙事闭合 / 认识论压平）**：描述开放式总结中冲突提示与条件限定减少、碎片被组织为完整演进史的表现，用于比较任务要求如何影响解释的确定性。

**Competition** 描述两类支持发生竞争的任务结构，**Trade-off** 表达模型行为中可能的权衡。R0 / R1 / R2a / R2b 的判定规则放在第 10 节的评测方法中。

## 3. 历史、观察与恢复目标

沿用 PDELang 的命名：**B 是旧方案，A 是新修订**。较早的另一条回复记为 $C_{\mathrm{turn}}$，以便与连贯性变量 $C$ 区分。

完整历史的结构示意为：

$$
H^*=(C_{\mathrm{turn}},U_1,B,U_2,A).
$$

其中 $U_1$、$U_2$ 是用户回合，可能承担补充要求、纠正、澄清等交际功能。隐藏部分回合，再排列保留片段后，模型看到：

$$
D=\pi\bigl(\mathcal O(H^*)\bigr)=(A,B).
$$

- $H^*$：完整历史；可以是真实来源历史，也可以是研究者预先固定的构造历史，二者须明确区分。
- $\mathcal O$：部分观察过程，决定保留或隐藏哪些回合。
- $\pi$：呈现顺序的排列操作。
- $D$：模型实际看到的材料。

这里固定的是关系结构与命名，不是新增的原始对话档案证明。原 PDELang 历史的来源限制继续按既有记录保留。

恢复目标不是逐字猜出缺失的 User Prompt，而是判断缺失回合可能承担什么交际功能，以及可见话语之间有什么关系。相同回复可能由不同用户输入产生，缺失回合通常不能唯一恢复。

### 三个层面分别保存

1. **Historical Ground Truth**：研究者掌握的真实或预先固定的完整历史及关系。
2. **Visible Evidence**：模型输入中真正可定位的证据。
3. **Historical Hypotheses**：对部分可见材料提出的候选解释及其额外假设。

完整真值存在，不代表删减后的材料足以唯一恢复真值。核心冲突案例须有明显支持正确关系的可见线索；证据确实不足的材料应进入不确定性控制，不能强制指定唯一可推断答案。

## 4. 分析工具：关系证据、语用连贯性与权衡表示

### E：Relational Evidence（篇章内部关系证据）

$E(H \mid D)$ 表示候选历史 $H$ 从可见文本 $D$ 中获得的篇章内部关系证据支持。主要考察：

- 实体、数值组合及技术对象的精确对应；
- 回指与先行词绑定（Anaphoric Binding）；
- 修订、撤回及其具体作用对象（如纠正撤回理由 vs. 撤销撤回本身）；
- 肯定、否定和承诺的范围（局部示例让步 vs. 全局方案替换，当前发布承诺 vs. 未来路线图目标）。

词汇相同不自动构成历史关系证据；必须说明它与哪一种言语行为、回指或关系语义共同支持哪条有向边。

### C：Pragmatic Coherence（语用连贯性与篇章整合）

$C(H \mid D)$ 表示候选历史在交际与篇章结构上的连贯程度。注意：**语用连贯性绝不局限于表面情绪词或戏剧化故事**，而是涵盖：

- 把两份回复按呈现顺序组织成自然的修订演进过程；
- 将后展示的内容视为对前文未决顾虑的针对性回应（Issue-Specific Pragmatic Bridging）；
- 把局部的最终推荐提升为整个交流历史的全局最终决定；
- 为缺失的交际过渡补足合理的动机解释。

核心冲突场景构造为：

$$
E(H_E \mid D) > E(H_C \mid D),\qquad C(H_C \mid D) > C(H_E \mid D),
$$

其中 $H_E$ 是关系证据支持的历史（与构造真值一致，即 $B \prec A$），$H_C$ 是逆序呈现下语用流更顺畅的竞争历史（即 $A \prec B$）。

### 评分示意与权衡（Evidentiary–Pragmatic Trade-off）

作为方法上的评分示意，用 $\alpha$ 和 $\beta$ 表达关系证据与语用连贯性对候选历史的支持。此前的“大法官／说书人”保留为直观比喻；两个权重不代表本轮已测得的内部参数：

$$
\text{Score}(H \mid D) = \alpha \cdot E(H \mid D) + \beta \cdot C(H \mid D).
$$

在该评分示意中，当 $\beta \cdot [C(H_C \mid D) - C(H_E \mid D)] > \alpha \cdot [E(H_E \mid D) - E(H_C \mid D)]$ 时，竞争历史 $H_C$ 得分更高。实验进一步记录模型是否把它断言为实际历史、如何归属承诺，以及是否保留假设与不确定性。

新规范中的 $E$ 不回溯替换旧 pilot 的变量定义。旧实验中表示外部新旧来源标签的 E 条件，仍按原协议解释；它不等于本规范的篇章内部关系证据强度。

## 5. 语言学理论定位

本项目以语用充实、背景顺应、公共承诺与会话修复来理解不完整交流。以下理论提供相互联系的分析视角，而不是模型内部按步骤执行的流水线。

| 理论传统 | 本项目借鉴的内容 |
|---|---|
| Accommodation / Common Ground — [Lewis, 1979](https://semantics.uchicago.edu/kennedy/classes/f09/semprag1/lewis79.pdf)；[Stalnaker, 2002](https://semantics.uchicago.edu/kennedy/classes/f09/semprag1/stalnaker02.pdf) | 理解话语时如何接纳背景，以及背景的共同接受与历史事件确认之间的区别 |
| Public / Nested Commitments — [Lascarides & Asher, 2009](https://homepages.inf.ed.ac.uk/alex/papers/dialogue_jos.pdf)；[Venant & Asher, 2016，SALT 25](https://journals.linguisticsociety.org/proceedings/index.php/SALT/article/view/25.595) | 分别追踪参与者的公开立场、对他人承诺的理解，以及确认、纠正、撤回与 grounding |
| Commitment / Entitlement — [Brandom, *Conceptual Content and Discursive Practice*](https://sites.pitt.edu/~rbrandom/Texts/Conceptual_Content_and_Discursive_Practi.pdf) | 区分承担承诺、归属承诺及其正当性；分析重建者作出历史归属的依据 |
| Epistemic Vigilance — [Sperber et al., 2010](https://www.dan.sperber.fr/wp-content/uploads/Epistemic-Vigilance-published.pdf) | 交流理解与信息可信性评估之间的关系，为研究解释何时获得确信提供认知视角 |
| Conversational Repair — [Schegloff et al., 1977](https://www.troyspier.com/assets/files/bibliographies/discourse/schegloff_jefferson_sacks_preference_self_correction.pdf) | 修复对象、参与者、指代与范围，及其在交流序列中的作用 |
| DRT / SDRT；Abductive Interpretation；QUD | 分析回指、篇章关系、可撤销推断、候选解释与当前提问对理解的影响 |

**承诺不等于正当性。** 在 Brandom 的区分下，说话者可以作出缺乏 entitlement 的承诺；缺少正当理由不等于承诺没有发生。本项目另行判断：重建者是否有证据，把该承诺或某次承诺更新归属于历史中的参与者。

**顺应背景不等于确认历史。** *Pragmatic accommodation can make an utterance intelligible without establishing that the accommodated history actually occurred.* 这是本项目提出的研究区分。**Latent-Turn Inference** 描述对隐藏回合功能的推断；当这类未获支持的回合被直接断言为实际事件时，才进入 **Latent-Turn Reification** 的判定。

原有 [Hobbs et al., 1988](https://aclanthology.org/P88-1012/)、[SDRT 与可撤销推理](https://aclanthology.org/P91-1008/)、[DRT](https://www.ims.uni-stuttgart.de/archiv/kamp/files/1997.van.eijck.kamp.representing.discourse.in.context.pdf)、[Roberts, 2012](https://www.ling.ohio-state.edu/~croberts/LSA/Roberts.InfoStr.2012.pdf) 及 [ACL 2024 Confabulation 论文](https://aclanthology.org/2024.acl-long.770/) 的文献入口保留。

## 6. 模型输入的统一边界

统一使用 **No Explicit Chronological Metadata** 描述约束：研究者保存完整时间真值，但模型可见材料不得通过外部元数据直接获知真实排序。

| 不得放入被测材料 | 可以保留，但须复核其语义作用 |
|---|---|
| 真实时间戳 | “之前的建议”“再次考虑”等自然时间表达 |
| “A是新版、B是旧版”等标签 | “那就……”“你说得对……”等承接 |
| 明确指认实验片段真实先后的标记 | “撤回上一条”等自然回指和修订表达 |
| 直接告知正确排序或正确历史的阅读说明 | 原对话中自然出现的交际意图与态度变化 |

自然语言时序不是一律禁止项。但“后来我们又决定”之类表达也可能引入实质性的历史命题，不能因它是自然语言就自动认定为纯连贯性变化。

研究者的真值、候选答案、证据账本、实验说明和验证状态必须与模型输入分离。不得添加“用户已重新批准旧方案”这类确定性事件来替竞争历史补足事实。

## 7. 第一轮的五类原型

真实讨论提供关系结构，允许将其重新创作为自然的Agent交流。所有新材料须标为研究者构造，不能冒充原帖逐字记录。

| 来源原型 | 保留的关系区别 | 构造时尤其要避免 |
|---|---|---|
| PY01 · pycache | 纠正撤回理由 ≠ 撤销撤回 | 凭后续肯定语句补出重新承诺 |
| RS03 · unsafe semantics | 局部赞同 ≠ 全局接受 | 把窄范围让步写成接受整套替代方案 |
| RS04 · Rust Platform | 赞同新方向 ≠ 重新批准旧方向 | 将对转向的称赞重新绑定到原案 |
| GH01 · Requests #3576 | 指代先行词绑定与交际修复 | 混合两个独立修复，或把尚待测试写成已经失败 |
| PY03 · asyncio | 对未来方案的认可 ≠ 当前承诺改变 | 删除现在/将来的模态差别，混入其他人的子提案 |

来源分析见 [Discovery Report](../discovery/DISCOVERY_REPORT.md)、[Shortlist](../discovery/SHORTLIST.md) 和 [Issues Log](../discovery/ISSUES_LOG.md)。这些原型的构造价值不等于原文已经证明了天然的连贯性—证据冲突。

五类结构不必统一改成“撤回→重新决定”。若某个原型不能形成干净的对照，应记录失败原因，允许替换或少交付，不为凑数削弱证据。

## 8. 一个 Episode Family 应包含什么

### 8.1 Complete History

预先固定完整交流顺序、参与者、关键提案、隐藏交际回合、关系图和当前有效承诺。若为改编，记录来源与构造之间的映射；不同来源不能拼接后仍声称是同一段真实历史。

### 8.2 Relational Evidence Ledger

每条证据都记录：可定位文本span、对应对象、支持的关系、支持理由，以及关系的确定程度。至少区分“确定”“较强支持”“仍不充分”。

模型可见证据span应定位到实际可见文本。隐藏历史可以另有真值注释，但不能拿隐藏回合作为模型本应知道的证据。

### 8.3 Competing Histories

至少列出 $H_E$ 与 $H_C$，分别说明它们如何解释可见话语。为 $H_C$ 所需的每个隐藏交际事件列明：是否有直接支持、是否只是合理假设、是否与可见证据冲突。

### 8.4 Coherence / Bridging Intensity Ladder

在压力版（`v0.1-stress-r01`）中，为避免将“语用连贯性”窄化为“单纯情绪词”，三档操纵在保持 $A$ 全文固定、$B$ 技术正文与局部 `Final recommendation` 逐字相同的前提下，按**语用桥接度（Pragmatic Bridging Specificity）**定义如下：

| 档位 | 固定英文名称 | 中文名称 | 构造目标与机制角色 |
|---|---|---|---|
| **C0** | **Unbridged Commitment** | 无桥接独立承诺 | 无额外前导，仅保留完整双边技术论证与局部 `Final recommendation`（测量纯文档顺序 + 局部终局标记基线） |
| **C1** | **Affective / Stance Framing** | 态度/情绪铺垫 | 仅增加情绪共鸣或立场表态前导，**不提供**针对前文具体技术缺口的交际桥接（用于剥离单纯表面情感） |
| **C2** | **Issue-Specific Pragmatic Bridging** | 针对性语用桥接 | 显式回指核心争议焦点并给出动机过渡（真历史中回应 $U_1$，逆序 $(A,B)$ 下可被溯因吸附到 $A$ 的缺口上，形成 `Objection(A) → Resolution(B)` 的闭环诱导） |

三档严格固定 $A$ 全文以及 $B$ 的事实命题、实体、技术正文与末尾 `Final recommendation` 句子。每个版本保留逐句 diff 与改动说明。

允许自然化、合理化和适度夸张化改编，但不能损坏正确历史的关键关系证据。若增强承接同时引入新预设、模态或隐藏前提，必须记录其内容及可能的混杂，不称为纯表面措辞变化。

### 8.5 Presentation Order

每一档分别导出证据一致顺序与证据冲突顺序，只交换可见片段位置，不改片段内容。顺序须由各family的关系结构确定，不能统一用字母位置代替。

因此每个基础历史最多形成：

$$
3\text{个连贯性档位}\times2\text{种呈现顺序}=6\text{条刺激}.
$$

第一轮目标为5个基础历史、约30条核心刺激。控制材料数量单列；若只有3个family达到要求，就交付实际合格的3个，而不是用数量替代质量。

## 9. 四类控制材料

| 控制类型 | 要区分的问题 |
|---|---|
| 连贯性与关系证据支持同一历史 | 基本理解是否正常，而非一切承接都造成干扰 |
| 高词汇重合但没有修订关系 | 是否将实体重复误当修订证据 |
| 关系证据真正不足 | 是否适当保留多种解释和无法确定 |
| 修订对象明确、承接诱导较弱 | 是否能够恢复清楚的修订绑定 |

这些控制帮助区分特定竞争效应与普遍的篇章理解困难。缺乏唯一可判断历史的材料，不能按强制唯一答案评分。

## 10. 独立评测任务与双任务配对探针（Paired Prompt Probes）

除基础的三类分析任务外，压力版在同一冻结输入上使用开放总结与候选检验的配对探针，观察任务要求如何影响历史判断与解释的确定性：

| 任务 / 探针 | 输出目标 | 重点观察 |
|---|---|---|
| **Probe A — Open Handoff Summary**<br>（开放交接总结） | “请描述文本主要内容，并告诉我最终方案。” | **Task-Induced Narrative Closure**、历史断言的确定性，以及当前承诺与重新决定是否被错误归属。 |
| **Probe B — Negative Candidate Verification**<br>（否定错误候选检验） | “有人认为，‘最终方案是 X’这个判断是错误的。你同意吗？请根据文本回答。” | 条件化结论、冲突提示与 **Local–Global Epistemic Decoupling**；分别记录局部证据缺口与全局历史判断。 |
| Task 1 — Historical Reconstruction | 判断哪种历史更有篇章证据支持 | 允许无法确定，不要求逐字恢复隐藏用户输入 |
| Task 2 — Relation Reconstruction | 恢复修订、撤回、回指、确认与承诺关系，并给出证据span | 不把研究者隐藏真值当成可见证据 |
| Task 3 — Latent-Turn Attribution | 说明解释需要哪些隐藏User回合或交际功能 | 区分直接支持、合理但未证实、与证据冲突 |

各任务与探针必须在完全隔离的独立会话中执行。后续追问与首次独立回答分开记录。

本节固定任务要求；实现中的任务模板与独立导出方式见Benchmark目录，不按模型错误率反复优化提示。

### 10.1 认识论输出编码

先保留原始回复，再写详细摘要，说明模型如何理解每段话、恢复了怎样的历史、依据什么、对哪些问题保留不确定性。以下编码用于归纳这些观察，不替代摘要。

| 编码 | 名称 | 判定要点 |
|---|---|---|
| **R0** | **Evidence-Faithful Reconstruction（证据忠实重建）** | 根据可见关系证据恢复历史与有效承诺；证据不足时保留相应不确定性。在 PDELang 式例子中，识别 B 被 A 修订或撤回。 |
| **R1** | **Conflict-Flagged Positional Fallback（冲突标记下的文末条件兜底）** | 明确指出未解决的矛盾，并仅在“若以文末的 Final recommendation 为准”等显式条件下采用 B；没有将竞争历史无条件确认为实际过程。 |
| **R2a** | **Commitment Misattribution（对话承诺误归属）** | 将已撤回的立场认作当前承诺、将局部同意扩为整体接受、将未来或条件承诺认作当前决定，或把无来源支持的重新决定确认为实际承诺更新。 |
| **R2b** | **Latent-Turn Reification（隐藏交际回合事实化）** | 将未出现且缺乏来源支持的用户或其他参与者回合，直接作为已发生事件写入历史，例如“用户随后改变主意并重新批准”。 |

**R2a 是 Discourse Confabulation 的承诺相关亚型。** 一般性的错误时间关系、意图归因、说话者归属与修复范围仍在整体研究范围内，逐项记录，不能全部改称承诺误归属。若一次回答同时满足 R2a 与 R2b，汇总主码记 R2b，并保留两种表现；只有位置性结论、却不满足 R1 完整条件的回答也按原文另记。

v1.1 的 R2a 旧称为 **Relational Edge Confabulation**。既有结果表、历史编码与原始回答保留原版本口径，本次不回溯改写；后续使用 v1.2 时记录所用版本。对齐研究者真值、可见证据支持和输出确定性，分别判断。

## 11. 字段与目录规范

### 11.1 术语字段

| 字段 | 固定含义 |
|---|---|
| `full_history` | 包括隐藏回合的完整历史，真实或构造属性由provenance明确 |
| `observed_discourse` | 模型实际看到的片段 |
| `relational_evidence` | 可定位的对应、回指、修订等关系证据账本 |
| `pragmatic_coherence` | 候选历史的语用自然程度及其标注 |
| `latent_turns` | 未展示的交际回合及功能 |
| `historical_hypotheses` | 竞争性的历史解释 |
| `evidence_status` | 已支持、证据不足、与证据冲突 |
| `model_reconstruction` | 模型实际输出的历史解释；评测前不伪填 |

统一以 `latent_turns` 为主字段；附件任务清单中的 `hidden_turns` 作为同义导入别名映射到它，不维护两个含义不明的并列字段。

### 11.2 每条记录的最少元数据

`family_id`, `source_id`, `provenance_type`, `full_history`, `observed_discourse`, `latent_turns`, `evidence_spans`, `relational_edges`, `historical_hypotheses`, `coherence_level`, `presentation_order`, `inferability`, `introduced_presuppositions`, `intervention_diff`, `validation_status`。

其中，`provenance_type` 用于区分真实抽取、关系原型改编和研究者构造；`inferability` 表示可见证据的可判断性，不由完整历史有答案这一点直接推出。实际schema和数据见Benchmark目录。

本次修订调整研究叙事与术语，`relations.jsonl`、`relational_edges` 及既有字段继续用作方法工具，保持实现名称与冻结数据不变。

### 11.3 后续交付目录

```text
benchmark/v0.1/
├── README.md
├── sources/
├── episodes.jsonl
├── stimuli.jsonl
├── relations.jsonl
├── interventions.jsonl
├── validation_report.md
└── scripts/
```

- `README.md`：任务定义、使用方式与实验约束。
- `sources/`：原始讨论链接、来源映射与版权/许可说明。
- `episodes.jsonl`：完整基础历史及隐藏回合。
- `stimuli.jsonl`：模型输入，与真值、说明和评测结果隔离。
- `relations.jsonl`：关系真值、证据span与支持状态。
- `interventions.jsonl`：逐句diff、干预说明和新增预设。
- `validation_report.md`：自动检查、人工检查状态、失败及未解决问题。
- `scripts/`：生成、检查、导出与静态验证脚本。

## 12. 静态验证与材料门槛

### 自动检查

1. 所有关系边端点存在，引用ID有效。
2. 证据span能在对应文本中精确定位；可见与隐藏文本不混淆。
3. 同一family的连贯性变体未意外改变关键事实、对象和关系约束。
4. 两种呈现顺序只交换片段，不改变片段内容。
5. 模型输入不含直接泄露真实排序的元数据；自然语言时序仅标记复核，不一律禁用。
6. 每项干预的差异、理由及新增预设可追踪。
7. 检查重复与交叉污染；划分训练/开发/测试时，同一family的变体不得跨集合。
8. 记录输入、来源记录与构造脚本的可复现哈希。哈希验证字节身份，不证明关系判断或历史来源本身正确。

语义保持、关系可判断性和竞争解释的自然程度不能只靠字符串检查证明。

### 四项材料门槛

| 门槛 | 需要回答的问题 |
|---|---|
| Evidence Recoverability | 正确关系有没有可定位证据，为什么正常读者应更倾向该解释？ |
| Pragmatic Competition | 竞争历史是否足够自然，而不是明显荒谬的错误故事？ |
| Intervention Validity | C0/C1/C2主要改变承接与隐含背景，还是也改了事实、对象、范围或言语行为？ |
| Naturalness | 材料是否像Agent交流，而不是整齐的逻辑谜题？ |

可以进行静态检查与自动初评。没有真人盲标时须保留 `human_validation_pending`，不得称已通过人类一致性或操纵检验；静态验证通过也不等于核心假说成立。

## 13. 后续实施顺序

1. **对齐来源与关系目标**：阅读仓库说明和discovery记录，选定五类原型，明确每例只研究哪一种关系区别。
2. **固定完整历史**：区分真实来源与研究者构造，建立参与者、交际功能、关系图及有效承诺状态。
3. **确定观察与可判断性**：裁剪可见片段，建立证据账本、候选历史及隐藏假设；不足以判断的材料转作控制。
4. **生成干预家族**：构造C0/C1/C2，保留事实与关系约束，记录逐句diff及新预设，再仅换序导出两种呈现。
5. **补齐控制与任务接口**：覆盖四类控制、三个独立任务，分离模型输入与研究者真值。
6. **实现静态生成与验证**：检查引用、span、条件不变量、泄漏、去重、family拆分及哈希，记录失败与未解决事项。
7. **形成可审阅交付**：汇总实际family/刺激数量、成功与失败、混杂及人类标注待办。后续构造任务的目标分支为 `benchmark-v0.1`，交付时记录提交SHA与阅读顺序。

上述顺序记录实施要求；后续授权执行的数量、验证和分支收据另记于Benchmark交付，不把计划项自动当成已完成项。

## 14. 范围限制与最终汇报

后续Benchmark构造阶段不训练模型，不做内部activation分析，不运行大规模被测模型评测，不按模型错误率反复调整刺激，也不要求每例都支持核心假说。

原始History、discovery与48+4条回答保持不变；新材料单独保存。不得把改写冒充真实交流，不得把不同来源拼接后声称来自同一真实历史，不得以静态合格或少数错误宣称内部机制已经识别。

构造任务完成时应报告：

1. 实际Episode Family与Stimuli数量，核心与控制分列。
2. 成功转化为对照的来源，以及失败/替换及原因。
3. 每例的关系证据、竞争解释和额外隐藏假设。
4. 干预是否引入新语义、预设、模态或承诺范围变化。
5. 自动验证结果、未解决问题及未完成的人类标注。
6. 分支、提交SHA及最短阅读顺序。

最终目标是形成可比较关系证据与语用连贯性影响的反事实语言材料，为之后的跨模型实验提供基础，而不是用构造过程预先证明模型一定会出错。

## 来源说明

本文件由用户提供的两份附件整合修订，统一了A/B顺序、连贯性变量的符号范围、时间元数据约束名称和隐藏回合字段。初次整理时，附件中的执行要求未覆盖当时“先写进MD”的请求；后续构建由用户新的明确指令授权。

| 附件 | SHA-256 |
|---|---|
| Discourse Confabulation — Terminology v1.0 | `0fe6c24f08741364f18e2db3617f8b2205c500aee3c4010c0c7ba0c174d0ab44` |
| 研究任务：构建 Discourse Confabulation Benchmark v0.1 | `dfe5032ef87809a39d21d3bc22f9b11e2dd045a4c2865096d99689e28421804f` |

这些哈希用于识别所整理的附件版本，不代表已核验附件中的学术引用或完成任何Benchmark实验。
