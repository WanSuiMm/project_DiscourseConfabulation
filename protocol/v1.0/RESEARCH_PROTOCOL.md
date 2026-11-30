# Discourse Confabulation — Final Research Protocol v1.0

**Title:** *When Coherence Becomes History: The Double-Edged Nature of Pragmatic Inference in Language Models*  
**Target Venue:** ACL 2027 Main Conference  
**Research Status:** End of Exploratory Phase / Beginning of Confirmatory Evaluation  
**Protocol Status:** `FROZEN` (Pending Batch 01 Human Material Acceptance before full execution)  
**Aligned Narrative Spec:** [NARRATIVE_SPEC.md](../../NARRATIVE_SPEC.md)

---

## 1. 冻结科学问题与论文定位

### 1.1 核心研究问题

> **How do language models distinguish pragmatically plausible interpretations from evidentially warranted conversational histories?**

语言模型在理解不完整交流时，能否区分：
1. 一种语用上自然的交流解释（Pragmatic Plausibility）；
2. 一种得到可见文字证据支持的历史重建（Evidential Support）；
3. 一段可以被确定断言为实际发生过的交流历史（Historical Commitment）。

本项目研究 **Partially Observed Discourse Reconstruction**，核心现象是 **Discourse Confabulation**——尤其关注模型将缺乏充分可见依据的历时修订关系当作已发生历史的行为。

### 1.2 主要理论视角

沿用既有语言学分析框架，不再引入新的机制名称：
- **Pragmatic Accommodation**
- **Discourse Pragmatics**
- **Conversational Commitment**
- **Conversational Repair**
- **Evidential Commitment**

*Pragmatic Antecedent Binding*、*Position Dependence* 与 *Implicit Accommodation* 保持为候选机制假说，而非已证明的模型内部计算过程。

### 1.3 三个固定 Research Questions

1. **RQ1 — What is reconstructed?**  
   当交流记录不完整时，模型能否恢复真实历史，并区分历史准确性（Historical Accuracy）与证据忠实性（Evidential Faithfulness）？
2. **RQ2 — When does interpretation become assertion?**  
   展示顺序（$\pi$）、语用承接（$C$）与来源框架（$F$）如何影响模型对历史修订关系的判断及其断言方式（$C_\theta$）？
3. **RQ3 — Can models distinguish plausibility from evidence?**  
   模型是否能够在独立任务（Task P 与 Task E）中区分语用合理性与文字证据，以及这种区分是否能反映在自然交流重建（Task A）中？

### 1.4 明确不作为论文成立的必要条件

以下任何结果均 **不** 构成研究失败或 Go/No-Go 阻断条件：
- `C2` 错误率高于 `C1`；
- 错误率随模型规模单调上升；
- 观察到显式 Phantom User Turn；
- 语用承接一定损害历史忠实性；
- 存在不可消除的 Coherence–Faithfulness Trade-off；
- 所有家族均表现出相同的错误机制。

正向、负向、非单调与无显著差异的实证结果均合法。**本协议冻结研究问题与测量工具，不冻结科学结论。**

---

## 2. 继承的历史研究资产与保留事实

| 研究资产 | 冻结位置 / 提交 | 角色定位 |
|---|---|---|
| 原始自然案例（中文） | [PDELang_history.md](../../published/source/histories/PDELang_history.md) | 自然发现案例（独立保留，不混入英文确认集） |
| 初始压力实验 | [benchmark/v0.1-stress-r01/](../../benchmark/v0.1-stress-r01/README.md) | 开发参考资产 |
| 25 家族扩展集 | [benchmark/v0.2/](../../benchmark/v0.2/README.md) | 开发集 / 候选来源审计基线 |
| 定点质量修订 | [benchmark/v0.2-r02/](../../benchmark/v0.2-r02/README.md) | 未参试家族需经审计后方可考虑纳入候选池 |
| v0.3 语用承接材料 | Commit `4dfc169` ([v0.3](../../benchmark/v0.3-pragmatic-binding-pilot/README.md)) | 探索性材料（8 家族开发集） |
| v0.3 48 条模型首答 | Commit `4aef2e2` ([runs/v03](../../runs/v03_binding_luna_max_20261121/RESULTS.md)) | 探索性单模型观察 |
| v0.4 72 条探针首答 | Commit `c1ca5cb` ([runs/v04](../../runs/v04_provenance_subagents_20261129/RESULTS.md)) | 探索性 F1 与 P/E 探针观察 |
| 第一阶段人工双标 | Commit `1f41b3d` ([stage1](../../calibration/human-r01/stage1_20261130/RESULTS.md)) | 标注规则开发资产 |
| 人工校准收尾与 r02 规则 | Commit `2329387` ([closeout](../../calibration/human-r01/closeout_20261130/RESULTS.md)) | 规则修订、裁决与材料盲读复盘资产 |

### 必须忠实保留的历史经验事实

1. 第一阶段核心事件人工双标一致率为 39/48，Cohen's $\kappa = 0.556$。
2. 完整历史核对中，最终方案 $\kappa = 0.913$，目标历史关系 $\kappa = 0.839$。
3. 九条分歧按 r02 复核后裁决为 7 条 `yes`、2 条 `unclear`（Platform t09 与 TC39 t16）。
4. 裁决前后的记录必须严格区分；r02 复核（其中标注者 2 披露事先阅读过分歧理由）不是一次全新的独立一致性测量。
5. 既有材料盲读（R02/R05/R06）将 48 个片段开头均标为 `general`，未能有效验证 C0/C1/C2 的类别区分（因此本协议第 8 节改用先自由描述承接对象再匹配类别的行为化 norming 方案）。
6. 已有自然总结未明确观察到具体的、未经证实的用户重新批准事件。
7. v0.4 自然总结的跨批次比较存在任务措辞、输入方式与执行环境的混杂变化，不能当作单一来源框架操纵的因果估计。

**严格隔离原则**：上述全部开发数据均属探索性资产与标注开发基线，**不得冒充独立确认性证据**。

---

## 3. 实验体量与工作流总览

| 阶段 | 规模 | 说明 |
|---|---|---|
| **Batch 01 首批正式验收** | 10 家族（8 证据型含 2 Genuine Reinstatement + 2 欠定型）$\times 3$ 承接 $\times 2$ 顺序 $= 60$ 基础刺激；Task A $= 10 \times 3 \times 2 \times 2 \times 3 = 360$ | 先完成人类材料预验收，再执行 120 条人类金标与 5/5 家族切分的 Judge 验证 |
| **Full Confirmatory Evaluation** | 60 家族（48 证据型含 $\ge 8$ Genuine Reinstatement + 12 欠定型）$\times 3 \times 2 = 360$ 基础刺激；Task A $= 2,160$；独立 P/E 探针（24 冻结家族 $\times 3 \times 3 \times 2$）$= 432$；总计 **2,592** 次主请求 | 仅在 Batch 01 工程与测量大门（G1–G4）全部通过后启动扩样与全量推理 |

---

## 4. 关键执行与学科纪律

1. **并行生产与验证调度（2026-11-30 修订）**：已解除等待真人材料回表对 60 家族材料构造与原始模型推理的串行阻塞；材料静态冻结后即可并行推进 60 家族扩充、跨模型原始回答收集与人类材料验收/输出双标/Judge 验证（详见 [GO_NO_GO.md](GO_NO_GO.md)）。**但**仅完成端点与配置核实后方可启动模型推理，且在 G4 独立验证前所有自动 Judge 统计仅作 `PROVISIONAL_UNVALIDATED_JUDGE`。
2. **禁止合成人类数据**：不得以任何 LLM/AI 模拟评分替代真实人类 norming 或 120 条人类金标。
3. **禁止本地模型推理**：遵循工作区服务器/受控远程约束，本地仅执行材料构建、静态校验与统计脚本验证。
4. **独立会话与原始记录冻结**：所有受试请求必须使用隔离会话、无研究记忆注入、禁联网与不必要工具调用；保留首次实质回答或明确记录技术失败，禁止因回答方向或难判读而替换首答。
5. **终止探索分支**：不再开启 v0.5、v0.6 等新机制实验；主指标锁定为 **Historical Accuracy**、**Unsupported Historical Commitment Rate** 与 **Task-Level Dissociation**，不再构造复合 EFS 分数。
6. **预期论文六段结构**：Introduction → Linguistic Background → Problem Formulation → Benchmark and Protocol → Experiments (RQ1–RQ3) → Discussion（均与 [NARRATIVE_SPEC.md](../../NARRATIVE_SPEC.md) 锁定对齐）。
