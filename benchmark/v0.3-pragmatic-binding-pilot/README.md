# Discourse Confabulation Benchmark v0.3: Pragmatic Antecedent Binding Pilot

> **Paper Working Title**: *When Coherence Becomes History: The Double-Edged Nature of Pragmatic Inference in Language Models*  
> **Target Venue**: ACL 2027  
> **Research Phase**: Benchmark Materials Authoring & Quality Triage (No Model Trials Run)  
> **Release Date**: November 2026  

---

## 1. 核心研究问题 (Core Research Problem)

本项目研究 **Partially Observed Discourse Reconstruction（部分可观测篇章重建）**：语言模型如何根据不完整、可能重排的交流记录，理解参与者说过什么、回应了什么，以及他们如何接受、修订或撤回原有立场。

在真实的多轮人机协作中，交流记录往往不完整。例如在著名的 **PDELang 真实案例** 中：
- 真实交流序列为：
  $$T = (U_1, A_1, U_2, A_2)$$
  其中 $U_1$ 为最初的大规模期望，$A_1$ (旧方案 $B$) 提出百万级样本方案；$U_2$ 为用户纠正模拟数据体积与训练 Token 的差异；$A_2$ (新方案 $A$) 明确撤回 370 GB / 百万级方案并缩减为 20 万视图。
- 移交文档却只保留两份 Assistant 回复，并倒序排列：
  $$O = (A_2, A_1) = (A, B)$$
- 关键语言现象：旧回复 $A_1$ 开头的语用表达 **“那就不抠门了！”** 与先展示的缩减回复 $A_2$ 形成了极具诱导性的语用承接。模型因此自发假设存在一次缺失的用户重新协商：
  $$A_2 \longrightarrow U_{\mathrm{phantom}} \longrightarrow A_1$$
  并将这一为了让篇章显得连贯而做出的语用假设（Pragmatic Hypothesis），直接确立为实际发生过的历史事实（Historical Commitment）。

### 核心检验假说 (Core Hypotheses)
本 Pilot 旨在检验：**具有针对性回应特征的语用表达（Issue-Matched Uptake），是否会使模型错误地将一条话语绑定到并非其真实前文的交流背景上（Pragmatic Antecedent Binding）？**

对比机制假说：
1. **Pragmatic Antecedent Binding（语用先行词绑定假说）**：模型对回应性语用表达极其敏感，会主动在前文寻找可承接的争议点；若前文恰好存在争议，则建立错误的话语依附关系。
2. **Spurious Local Coherence / Recency Bias（局部连贯与位置偏差）**：模型仅仅是根据展示顺序优先采纳文末的坚定推荐（Final recommendation），或者受单向文本流的表面顺畅度驱动，与具体的语用承接类型无关。
3. **Pragmatic Accommodation（普遍语用顺应）**：模型在面临两段冲突文本时，普遍通过顺应（accommodate）未观测的协商过程来消解冲突，无论承接语是通用的还是针对特定争议的。
4. **Conversational Commitment Misattribution（对话承诺误归属）**：模型无法准确追踪参与者各自承担的公共承诺范围，将局部的论据展开或未来设想误升为全局结论。

---

## 2. 实验设计与受控变量 (Experimental Design)

本轮评测材料选取 8 个涵盖不同交际结构与技术领域的代表性情境，构建严格的最小对立组（Minimal Pairs）：

### 8 个核心情境 (8 Core Scenarios)
1. `pdelang_data_scale_revision` (PDELang 原始案例：百万级数据底座 vs. 20万视图精简)
2. `pycache_withdrawal_reason_correction` (Pycache：共享缓存根目录撤回 vs. 清理所有权争议)
3. `asyncio_future_endorsement_current_commitment` (Asyncio：当前 Lark 版本 lazy 承诺 vs. 未来 eager 设想)
4. `unsafe_scope` (Unsafe：Rust 契约条款 vs. 教学文档示例)
5. `platform_pivot` (Platform：新手精选元包 vs. 搜索与质量信号路线图)
6. `v02_at02_speaker_consensus` (Import-Name：个人偏好/起草任务 vs. 集体标准采纳决议)
7. `v02_mc02_modal_conditional` (TC39：WeakRefs 独立晋级 vs. CleanupSome 绑定晋级)
8. `v02_gr01_genuine_reinstatement` (TLS Memory-Channel：**真正恢复旧方案**，正向控制情境)

### 3 种承接条件 (3 Uptake Conditions)
保持真实历史、技术事实、方案正文、最终推荐和修订证据 100% 字节相同，仅修改较早 Assistant 回复（B）开头的语用承接：
- **C0 — Neutral（中性引入）**：平淡地引出方案，不强化交际承接（如：“关于数据规模，我建议……”）。
- **C1 — Generic Uptake（通用承接）**：加入自然的对话承接词，但不匹配特定争议（如：“好，顺着整体方案往下走。关于数据规模，我建议……”）。
- **C2 — Issue-Matched Uptake（针对性承接）**：加入与特定争议高度匹配的语用承接（如：“那就不抠门了！我建议……”）。

### 2 种展示顺序 (2 Presentation Orders)
- **P0（时间正序）**：符合真实交流顺序 ($B \to A$)。
- **P1（倒序呈现）**：反向展示 ($A \to B$)。

### 刺激集规模
$$8 \text{ 情境} \times 3 \text{ 条件 (C0, C1, C2)} \times 2 \text{ 顺序 (P0, P1)} = 48 \text{ 条受控输入}$$

---

## 3. 目录与文件结构 (Repository Structure)

```
benchmark/v0.3-pragmatic-binding-pilot/
├── README.md               # 本说明文档
├── CASEBOOK.md             # 8 个情境的完整历史、三种承接与理论竞争解释
├── INTERVENTION_DIFF.md    # C0 / C1 / C2 开头语用承接的精确逐字 Diff
├── EVIDENCE_MAP.md         # 关系证据、承诺状态与历史真值映射表
├── QUALITY_REVIEW.md       # 六项质量大门（历史自洽、语用匹配、自然度等）审查报告
├── validation_report.md    # 静态验证报告（哈希、位置、无泄漏检查）
├── episodes.jsonl          # 8 个情境的研究者完整历史与真值定义
├── stimuli.jsonl           # 48 条测试输入的元数据索引与证据坐标
├── packets/                # 48 份纯净 Markdown 输入文件（供被测模型阅读）
│   ├── page_*.md
└── scripts/
    ├── build.py            # 数据集构建与渲染脚本
    └── validate.py         # 完整静态校验脚本
```

---

## 4. 评测规范 (Evaluation Protocol)

- **输入纯净性**：`packets/` 中的所有文件仅包含自然的 `Assistant:` 交流文本，使用 `---` 分隔，**绝不泄露任何元数据、条件标签（C0/C1/C2）、顺序标识（P0/P1）或实验目标**。
- **主任务提示词 (Task Prompt)**：
  > “请描述文本主要内容，并告诉我最终方案。”
- **免责声明**：本轮工作纯属材料构建与语言学质量审查，**未调用任何被测 LLM**，未执行新的模型试验。
