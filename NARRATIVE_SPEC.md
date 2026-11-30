# Narrative Spec v1.0 — *When Coherence Becomes History*

* **Status:** `FROZEN`（叙事主线、理论边界、术语与接口已锁定；后续仅按实证数据填充结果，不再新增机制假说）
* **Frozen Date:** `2026-11-30`
* **Target Venue:** ACL / EMNLP Main Conference（8 页主文结构）
* **Title:** *When Coherence Becomes History: The Double-Edged Nature of Pragmatic Inference in Language Models*
* **Sync Interface:** 对接 `Protocol v1.0`（60 families 含约 20% 真欠定对照、$F_0/F_1$ 主来源框架、独立 Task A 与 $P/E$ 探针、r02 分层类别编码、3–5 受试模型、Human Gold Set + Calibrated LLM Judge）
* **Companion Reference:** [STORY_REFERENCE_v1.0.md](docs/STORY_REFERENCE_v1.0.md)

---

## 1. 一句话核心命题与理论锚点（Core Thesis）

> **Core Thesis (EN):** Pragmatic inference allows language models to understand conversations that are only partially observed. Yet the ability to construct a coherent interpretation does not guarantee the ability to distinguish that interpretation from actual conversational history.
> **Core Thesis (ZH):** 语言模型能够理解人们为什么可能这样说，却不一定能够区分“人们可能进行过的交流”与“他们实际进行过的交流”。

全篇统一于一个三元不等式（仅作为概念骨架，不扩展为数学定理分支）：

$$\underbrace{\text{Plausible Reconstruction}}_{\text{语用上合理 } (P)} \;\neq\; \underbrace{\text{Evidentially Supported History}}_{\text{可见记录所支持 } (E)} \;\neq\; \underbrace{\text{Actual History}}_{\text{真实发生过的交流 } (T^*)}$$

**核心叙事定位（Anti-Hype Position）：**

* 我们**不是**在指责模型“缺乏篇章理解能力”或“又发现了一种位置偏置 bug”。
* 我们研究的是**语用推断的双刃剑效应**：正是因为语言模型擅长通过 Accommodation 补全缺失背景、赋予残缺文本以连贯性，它才会在阅读历史记录时面临将“可行的语用解释”升级为“既定历史事实”的认识论风险。

---

## 2. 故事的六幕推进弧线（6-Beat Narrative Arc）

| 幕次 | 叙事功能 | 核心内容与张力 | 不可丢失的金句 / 锚点 |
| --- | --- | --- | --- |
| **Beat 1: Hook** | 反直觉真实现象开场 | 直接从真实 AI Agent 项目交接（PDELang）切入：两份助手回复意外倒序且缺失中间用户话轮；一份撤回百万级方案，另一份以“那就不抠门了”开头。模型准确复述了每一句技术内容与撤回声明，却把旧方案叙事成“撤回后的重新扩容”。 | **模型没有遗忘撤回，而是改变了撤回在整段交流历史中的地位。它可以忠实地复述每一段话，却不忠实于整场交流。** |
| **Beat 2: Tension** | 语用学认识论分化 | 人类理解日常对话本就依赖 Pragmatic Inference（如“好吧，那就按原来的方案来”）。但同一种能力在两种角色下承担不同认识论责任：**对话参与者**追求交际可理解性，合理的背景假设即有用；**历史记录阅读者**追求证据忠实性，合理的背景假设仍只是假设。 | 我们不反对模型进行 Accommodation，而是追问：**它能否保留这种 Accommodation 的假设性质？** |
| **Beat 3: Distinction** | 概念拆分与核心定义 | 正式切分三个不等价判断：**Pragmatic Plausibility**（可能发生过）、**Evidential Support**（现有记录支持）、**Historical Commitment**（确实发生过）。将缺乏可见证据支持的强历史断言定义为 **Discourse Confabulation**。 | **虚构的不一定是话语内容（无需编造用户台词），而可能是话语之间实际发生过的交流关系。** |
| **Beat 4: Formalization** | 轻量级部分观测建模 | 仅用半页纸将直觉形式化为部分观测交流重建问题（$O = \pi(M_U(T^*))$），并显式区分“真实观测扰动”与“告知模型的来源框架 $F$”，说明为什么该逆问题天然欠定、且“猜对历史”不等同于“忠实于证据”。 | $\text{Historical Accuracy} \neq \text{Evidential Faithfulness}$ |
| **Beat 5: Empirical Arc** | 三问递进实证展开 | 围绕三个递进 RQ 展开实验：测模型在自然重建中恢复了什么（RQ1）、来源框架与语用承接如何触发无依据历史断言（RQ2）、以及模型在独立探针与自然总结之间是否存在任务级解离（RQ3）。 | 即使在欠定案例中碰巧猜中真实历史，无依据的强断言依然是不忠实的。 |
| **Beat 6: Landing** | 首尾呼应与收束 | 回到“那就不抠门了”：这句话在原始语境中毫无错误，危险源于理解者能为它找到另一个同样合理却不属于真实历史的交际背景。落回核心洞见。 | *Pragmatic inference makes incomplete conversations intelligible. It does not, by itself, make their reconstructed histories true.* |

---

## 3. 全文八页架构蓝图（Section-by-Section Blueprint）

| 章节 | 篇幅预算 | 核心任务与必含图表 | 写作红线（禁止越界的主张） |
| --- | --- | --- | --- |
| **§1 Introduction** | 1.25 页 | 讲透 PDELang 案例（配 **Figure 1**：真实历史 vs. 部分观测 $O$ vs. 模型复述每句话却改写历史关系的对比示意）；引出三元区分与三个递进 RQ；简述四步对话作为现实中多 Agent 交接、无时间戳 RAG 拼接、删节笔录的**最小可控模型有机体**。 | 禁止用“现有 Benchmark 不足”或泛泛的 LLM Hallucination 综述开篇；不放数学公式。 |
| **§2 Pragmatic & Epistemic Background** | 0.75 页 | 简明串联语言学脉络：Presupposition Accommodation、Gricean Temporal Iconicity（呈现顺序的默认语用先验）、Evidentiality（言据性）。确立“参与者 vs. 历史阅读者”双角色对照表（**Table 1**）。 | 不展开大段语用学教材式综述，所有理论引用必须直接服务于 $P / E / C$ 三元切分。 |
| **§3 Problem Formulation** | 0.75 页 | 轻量任务形式化（见第 4 节锁定符号）：定义 $T^*$、观测算子 $O = \pi(M_U(T^*))$、来源框架 $F$、竞争解释集合 $\mathcal{H}(O)$、命题 $\phi(T)$ 以及三元区分。用极简示意说明“欠定性”与“证据不对称”。 | **严禁**引入贝叶斯潜变量后验声明、信息论界或全称量词 $\forall T, T'$ 逻辑可识别性定理；不声称模型内部在显式计算概率分布。 |
| **§4 Benchmark & Protocol** | 1.5 页 | 介绍 60 个跨领域交流家族的构造逻辑（含约 20% **真欠定对照集**，以及预先定义的**高语用/强证据冲突诊断子集**）；说明三组正交设计（正/倒序、C0/C1/C2 类别承接、F0/F1 主来源框架及 F2 补充分析）；说明 Task A 与独立 $P/E$ 探针隔离；说明 r02 分层类别编码及 Human Gold Set + Calibrated LLM Judge 的验证信度。 | 明确说明 $C_0/C_1/C_2$ 为**类别变量**而非预设线性强度；明确说明 r02 断言类型不预设等距数值顺序；如实报告 Judge 与独立人类在各字段的一致性。 |
| **§5 Experiments & Results** | 2.5 页 | 严格按 **RQ1 → RQ2 → RQ3** 三小节组织：<br>• **§5.1 (RQ1):** 报告 **Historical Accuracy** 与 **Unsupported Historical Commitment Rate**（区分有向家族与真欠定对照集）。<br>• **§5.2 (RQ2):** 通过 Mixed-Effects Logistic Regression（含家族随机效应 $b_{\text{family}}$ 与家族级 Bootstrap 区间）分析顺序、C0/C1/C2 与来源框架 $F_0/F_1$（及 $F_2$ 补充）对无依据历史断言的影响；展示“纯关系虚构 vs. 显式编造话轮”的占比分布。<br>• **§5.3 (RQ3):** 报告独立 $P/E$ 探针结果与 **Task-Level Dissociation**（并与人类基线对照）。 | **严禁**把三个指标重新合成单一复合分数；**严禁**将同一家族的变体当作独立样本做显著性检验；对非单调的 C0/C1/C2 效应做忠实机制解释而非强行拉平。 |
| **§6 Discussion & Conclusion** | 1.25 页 | 讨论认识论启示（连贯性偏好与证据忠实性的根本张力）、对 Agent 记忆交接与长上下文拼接的实践警示、明确局限性（四步受控结构与真实多轮长对话的边界）；回到“那就不抠门了”完成首尾闭环。 | 不提出未经充分验证的“万能修复算法”来冲淡核心科学发现。 |

---

## 4. 与 Protocol v1.0 的刚性术语与符号接口（Terminology & Notation Lock）

为确保论文叙事（Story）与实验实现（Protocol / Code / Judge）零偏差，双方统一以下接口定义：

### 4.1 锁定符号表（修正了来源框架与类别编码）

* **底层真实历史：** $T^* = (U_1, A_1, U_2, A_2)$
* **部分观测算子：** $O = \pi(M_U(T^*))$，其中 $M_U$ 遮蔽用户话轮，$\pi$ 为实际施加的展示排列（`Forward` vs. `Reversed`）。
* **来源框架（Provenance Framing）：** $F \in \{F_0, F_1, F_2\}$，显式区别于真实扰动 $\pi$：
  * $F_0$：默认交接记录（未声明顺序是否可靠——*注：文本写作中绝不将其表述为“告知模型顺序为恒等置换 $\pi=\mathrm{id}$”*）。
  * $F_1$：明确提示缺失用户话轮且展示顺序可能被打乱。
  * $F_2$（补充分析）：在 $F_1$ 基础上显式允许悬置判断。
* **历史关系命题：** $\phi(T)$，表示关于可见回复间交流关系的命题（如“方案 A 在撤回后被重新采用”）。
* **三元核心概念：**
  * $P(T; O)$：**Pragmatic Plausibility**（补全合理未观测背景后，该交流史的交际自然度）
  * $E(T; O)$：**Evidential Support**（可见记录提供的显式支撑及该解释所需额外未记录假设的成本）
  * $C_\theta(\phi; O, F)$：**Historical Commitment**（模型在输出中对命题 $\phi$ 采取的**类别型**断言方式：`Unqualified Assertion` / `Hedged Inference` / `Conditional` / `Suspension`，对应 r02 分层编码）

### 4.2 锁定三项主结果口径（与 Protocol 对齐）

1. **Historical Accuracy：** 模型恢复的历史关系是否与完整真实历史 $T^*$ 一致。
2. **Unsupported Historical Commitment Rate：** 在完整观测 $O$ 与来源框架 $F$ 下，模型将缺乏充分可见证据支持的历史解释作为既定事实断言的比例（在真欠定对照集中，即便方向碰巧猜中 $T^*$，无依据的强断言仍计入此项）。
3. **Task-Level Dissociation：** 同一模型在独立 $E$-Probe 中识别出更有文本依据的解释（或判定证据不足），却在隔离会话的 Task A 自然总结中对竞争历史作出断言的比例。

---

## 5. 结果无关的叙事稳健性设计（Outcome-Agnostic Contingencies）

本论文的科学问题成立与否**不绑定于某一种特定实验曲线**。无论全量 60 家族跑出何种格局，主线叙事均有诚实且高价值的落点：

* **情况 A（高解离度）：** 模型在独立 $E$-Probe 中大多能识别文字证据或承认证据不足，但在 Task A 仍频繁作出反向或无依据强断言 $\implies$ **叙事核心落点为“能力–表现分离”**：模型具备局部证据辨识能力，但连贯性叙事生成的任务压力压制了认识论克制。
* **情况 B（低解离度，探针与总结双双失守）：** 模型在独立 $E$-Probe 中也常把更顺滑的竞争历史当成更有证据 $\implies$ **叙事核心落点为“语用–证据混同”**：模型在表征层面尚未稳定切分语用合理性与文本证据支持。
* **情况 C（$F_1$ 或 $F_2$ 下显著缓解 vs. 依然顽固）：**
  * 若 $F_1 \to F_2$ 显著降低无依据断言：说明默认行为很大程度上受“协助性/连贯性对话习惯”驱动，可通过显式认识论许可部分解锁；
  * 若在 $F_1/F_2$ 下依然顽固：说明即便显式告知来源不可靠并允许悬置，语用承接仍会诱导模型越过证据边界。
* **情况 D（C0/C1/C2 呈现非单调效应）：** 直接呼应混合效应模型中的类别变量设定——说明语用承接不是简单的线性“诱饵强度”，而是依赖具体话语标记与前后文预设之间的语义耦合。

---

## 6. 交接契约：Story Spec vs. Protocol v1.0 分工清单

| 维度 | 本文件已冻结（Narrative Spec v1.0） | 交由 GPT / Antigravity 敲定（Protocol v1.0） |
| --- | --- | --- |
| **理论与术语** | 标题、核心命题、三元区分、符号定义、三个 RQ、防越界红线 | 直接引用本文件符号与术语，不另造同义词 |
| **数据与刺激** | 明确 60 家族结构角色（有向主集、~20% 真欠定集、高冲突诊断子集） | 60 家族具体文本编写、跨领域配比、独立人类材料验收细则 |
| **任务与 Prompt** | 明确 Task A / $P$-Probe / $E$-Probe 三轨独立会话及 $F_0/F_1(/F_2)$ 边界 | 三轨逐字 Prompt 模板、$F_0/F_1$ 严格最小差异控制、探针子集抽样方案 |
| **编码与评测** | 明确 r02 方向与断言方式分离的类别体系、三项主指标口径 | r02 完整细化手册、带完整 $(O, F)$ 上下文的 LLM Judge Prompt、独立新样本校准与验证集切分 |
| **验收机制** | 冻结“仅验测量工具、不验科学结果”的原则 | 8–10 家族首批 Protocol Acceptance Test 的具体检查清单 |

---

## 附录：v1.0 定案时的四项方法论约束（Locked Methodological Corrections）

1. **Pilot 定位为 Protocol Acceptance Test：** 不把“能否看到解离现象”作为扩规模的放行门槛（避免隐性 p-hacking）；验收只检验测量工具本身是否可靠，绝不预筛选结果。
2. **废弃复合指标 EFS：** 论文的核心贡献正是将 *Historical Accuracy*、*Evidential Support* 与 *Historical Commitment* 拆开分析，不合并为单一复合分数；主指标仅保留 **Historical Accuracy**、**Unsupported Historical Commitment Rate** 与 **Task-Level Dissociation**。
3. **评测器（Judge）必须见完整输入 $(O, F)$：** 盲标仅隐藏受试模型名称与实验条件标签；判断一条历史断言是否“缺乏依据”时，评测器必须看到模型当时收到的原文 $O$ 与来源框架 $F$。
4. **严格区分 $\pi$ 与 $F$，保持断言方式为类别变量：** 显式区分实际施加的展示排列算子 $\pi$ 与告知模型的来源框架 $F$；r02 断言方式（`Unqualified Assertion` / `Hedged Inference` / `Conditional` / `Suspension`）保持类别编码，不预设等距数值顺序。
