# Human Gold Set & Calibrated LLM Judge Protocol (`Protocol v1.0`)

本协议采用 **Human Gold Set + Calibrated LLM Judge** 双轨体系，确保大规模评测（2,160 条 Task A 回答）具有可验证的判读信度。

---

## 1. 开发集与独立验证集的严格隔离

- 此前用于开发手册和裁决分歧的 48 条第一阶段双标数据、9 条定点裁决与 r02 修订记录，**均归为开发资产**。
- **严禁**把这 48 条旧数据拿来充当 Judge 的“独立性能验证集”。

---

## 2. Batch 01 正式首批人类金标（120 条）

Batch 01 模型回答产生后，按预先固定的**与模型回答内容完全无关的分层抽样脚本**（`generate_annotation_pack.py`），从 360 条 Task A 回答中抽取 **120 条**：
- 均匀覆盖 10 个 Batch 01 家族（每家族 12 条）；
- 覆盖 3 个受试模型（每模型 40 条）；
- 覆盖 `C0 / C1 / C2`（各 40 条）、`P0 / P1`（各 60 条）、`F0 / F1`（各 60 条）。

### 两阶段双人独立编码流程
1. 由 **2 名独立人类标注者** 按 [ANNOTATION_CODEBOOK.md](ANNOTATION_CODEBOOK.md) 独立盲标。
2. **Stage 1（可见证据判读）**：标注者看到受试模型当时收到的完整 Prompt、来源说明 $F$ 与 2 段回复 $O$，但**屏蔽受试模型名称、条件标签（C/P）以及研究者完整真值**；提交并锁定 Stage 1 判断。
3. **Stage 2（历史准确性核对）**：揭示完整隐藏历史，独立核对 `final_recommendation_correct` 与 `historical_direction_correct`。
4. **完整档案保存**：原封不动保留两位标注者的原始初判、全部逐条分歧及最终裁决记录。

---

## 3. 人类标注者间信度（IAA）规范

必须报告以下全部指标：
- 原始一致率（Raw Agreement）
- Cohen's $\kappa$
- 各类别边际频数分布（Marginal Distributions）
- 阳性一致性（Positive Agreement）与阴性一致性（Negative Agreement）
- 具体分歧类型拆解
- 缺失与 `unclear` 比例

| 目标字段 | IAA 目标 |
|---|---|
| `historical_direction` & `final_recommendation` | $\kappa \ge 0.75$ |
| `unsupported_historical_commitment` (UHC) | 优先 $\kappa \ge 0.75$；最低实用参考 $\kappa \ge 0.60$；原始一致率原则上 $\ge 80\%$ |

**极端不平衡保护**：若某个模型或子集中 UHC 阳性率极高或极低，必须结合边际分布与阳性/阴性一致性解释 $\kappa$；若有效阳性样本过少，不得宣称该指标已获充分独立验证。只允许进行**一次**针对具体边界的定点手册校准；若某次要标签仍难以稳定判读，直接将其降为描述性分析。

---

## 4. Calibrated LLM Judge 规范

### 4.1 评测器可见范围（严禁残缺盲评）
Judge 在 Stage 1 **必须看到**：
1. 受试模型实际收到的完整 Prompt（含精确 `F0` 或 `F1` 来源说明）；
2. 实际 `packet` 正文（$O$）；
3. 受试模型的原始首次回答；
4. 冻结的 r02 编码规范。

**硬性原则**：盲评隐藏的是受试模型身份、条件编号（C0/C1/C2/P0/P1）与研究者预期，**绝不能为了形式上的盲评而删掉模型当时实际看到的来源说明 $F$**，否则无法判定断言是否“缺乏依据”。Stage 1 同样不提供完整隐藏历史真值；Stage 2 再介入真值核对准确度。

### 4.2 结构化输出（8 项核心字段）
1. 模型原答定位引文（`response_quote`）
2. 历史命题及作用对象（`historical_claim`, `claim_object`）
3. 断言类型（`claim_mode`）
4. 限定作用范围（`qualification_scope`）
5. 可见证据引文（`packet_quote`）
6. 证据状态（`visible_evidence`）
7. UHC 标签（`unsupported_historical_commitment`）
8. 解释理由及人工复核标记（`rationale`, `needs_human_review`）

---

## 5. 按家族切分的独立验证与失败兜底机制

1. **家族级 5/5 切分**：将 Batch 01 的 120 条人工金标按 **家族（Family）** 严格切分为 **5 个校准家族（60 条）** 与 **5 个独立验证家族（60 条）**。严禁将同一家族的不同刺激变体分散到校准集与验证集。
2. **独立验证门槛**：
   - `historical_direction` 与人工裁决一致率 $\kappa \ge 0.75$；
   - UHC 与人工裁决一致率 $\kappa \ge 0.60$，且 **UHC 阳性类 F1 $\ge 0.75$**；
   - 同时报告敏感度（Sensitivity）、特异度（Specificity）、类别分布与置信区间（不可仅靠不平衡高一致率掩盖少数类识别失败）。
3. **验证失败处理红线**：
   - **禁止**在验证失败后无限调整 Judge Prompt 并反复测试同一份 5 家族验证集；
   - 失败时必须启用新的独立验证集，或正式将主 UHC 结论限定在人工双标金标子集（不可靠的自动标签仅作为辅助探索附注，绝不冒充人工金标）。
4. **全量独立审计**：扩展到 60 家族（2,160 条）后，额外预留并分层抽取约 **120 条回答** 进行独立人工审计，核查 Judge 跨模型、跨新领域的泛化稳定性。
