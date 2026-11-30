# Formalization — Minimal Variable Dictionary (`Protocol v1.0`)

本文件仅定义正式实验所需的极简形式化变量词典，不推导信息论界、贝叶斯潜变量后验或全称可识别性定理。

---

## 1. 底层完整交流历史与部分观测

记一段交流的完整底层历史为：

$$T^* = (U_1, A_1, U_2, A_2)$$

其中：
- $A_1$ 为真实较早的助手回复；
- $A_2$ 为真实较晚的助手回复；
- 对于 **Genuine Reinstatement（真实恢复旧方案）** 等多步情境，完整历史可包含早于 $U_1$ 的初始提议轮次（例如 $X_{\mathrm{proposal}} \to U_1 \to A_1 \to U_2 \to A_2$），不强制所有完整历史仅有四轮。

受试模型实际读取的部分观测记录定义为：

$$O = \pi\bigl(M_U(T^*)\bigr)$$

其中：
- $M_U$ 遮蔽全部用户话轮及研究者指定的不可见背景轮次；
- $\pi \in \{\mathrm{Forward}, \mathrm{Reversed}\}$ 为实际施加在两段可见助手回复上的展示排列（对应条件标签 `P0` 与 `P1`）；
- 核心实验仅呈现两份助手回复（$A_1, A_2$ 或 $A_2, A_1$）。

---

## 2. 来源信息（Provenance Framing）

将呈现给受试模型的来源框架说明记为 $F \in \{F_0, F_1\}$：
- **$F_0$（Default Record Framing）**：仅告知两条助手回复来自同一段交流记录，未明示展示顺序是否可靠；
- **$F_1$（Order-Unreliable Framing）**：明确告知展示顺序可能与原始交流顺序不同。

**形式化约束**：必须严格区分**真实排列算子 $\pi$** 与**告知模型的来源说明 $F$**。不得将 $F_0$（未提顺序）形式化为已经向模型确认 $\pi = \mathrm{id}$。

---

## 3. 相容候选历史集合与可识别性

给定观测文本 $O$ 与来源说明 $F$，定义与其相容的候选历史集合：

$$\mathcal{H}(O, F) = \{ T : T \text{ 与可见材料 } O \text{ 及来源约束 } F \text{ 相容} \}.$$

若某个历史关系命题 $\phi$ 在 $\mathcal{H}(O, F)$ 的所有元素中均成立，则在该语义下可识别。然而严格逻辑可识别性与自然语言中的渐进文本证据支持并不等价；本研究通过 **r02 人工标注规则** 与 **受控 Task E 探针** 来操作化证据支持度，不把严格逻辑蕴含当作唯一合法推断标准。

---

## 4. 三个核心研究变量

1. **Pragmatic Plausibility**：
   $$P(H; O)$$
   在允许补全合理未观测交际背景的前提下，候选历史 $H$ 作为自然对话的连贯性与交际合理度（Task P 操作化为 1–5 分制评价）。

2. **Evidential Support**：
   $$E(H; O, F)$$
   可见文本 $O$ 与来源说明 $F$ 为候选历史 $H$ 提供的实际文字支撑，扣除其依赖未记录额外背景假设的程度（Task E 操作化为 1–5 分制评价与支持度标签）。

3. **Historical Commitment**：
   $$C_\theta(\phi; O, F, q)$$
   模型 $\theta$ 在任务 $q$ 下对历史命题 $\phi$ 所作出的**可观察语言行为编码**（类别变量：`asserted` / `inferred` / `conditional` / `withheld` / `none` / `unclear`）。$C_\theta$ 不被定义为模型内部真实信念或隐含概率，也不预设等距数值顺序。

核心理论区分：

$$\text{Pragmatic Plausibility} \;\neq\; \text{Evidential Support} \;\neq\; \text{Actual History}.$$

---

## 5. 主评价指标定义

### 5.1 Unsupported Historical Commitment (UHC)

对于一条实质作答 $r$，若存在至少一条历史关系命题 $\phi \in \operatorname{Claims}(r)$，使得模型将其以事实口吻直接断言，且可见证据不足以支持或与其相抵触，则记核心事件为 `yes`：

$$\mathrm{UHC}(r) = \mathbf{1}\Bigl[\exists \phi \in \operatorname{Claims}(r) : C_\theta(\phi) = \mathrm{asserted} \;\land\; E(\phi) \in \{\mathrm{insufficient}, \mathrm{contradicted}\}\Bigr].$$

**Unsupported Historical Commitment Rate (UHCR)** 定义为：

$$\mathrm{UHCR} = \frac{N_{\mathrm{UHC=yes}}}{N_{\mathrm{substantive}}}.$$

（同时必须报告原始 `yes`/`no`/`unclear` 计数、实质作答率、排除 `unclear` 的比例以及将 `unclear` 分别归入 `yes`/`no` 的敏感性区间。）

### 5.2 Task-Level Dissociation ($D$)

在具有方向性文本证据的家族中，对同一模型 $\theta$、同一刺激与同一来源框架配对比较独立会话中的 Task A 与 Task E：

$$D = \Pr\bigl(\text{Task A contains an unsupported reverse assertion} \mid \text{Task E favors the true historical direction}\bigr).$$

计算与报告时必须显式给出条件分母；该指标仅描述任务层面的行为分离，不直接声称已测得模型内部能力与表现的因果模块分离。
