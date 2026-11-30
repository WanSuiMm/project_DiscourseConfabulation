# Statistical Analysis Plan (`Protocol v1.0`)

---

## 1. 独立统计单位（Primary Independent Unit）

**Family（独立交流家族）是唯一的主要独立情境单位。**
- 同一家族下的 `C0/C1/C2`、`P0/P1`、`F0/F1` 变体以及对同一输入的多模型回答之间均存在结构性依赖；
- **严禁**将 2,160 条 Task A 回答当作 2,160 个独立观测样本进行简单卡方或独立样本显著性检验。

---

## 2. 六项预注册主比较（Pre-Registered Primary Comparisons）

1. **Presentation Order ($\pi$)**：`P0`（正序）vs. `P1`（倒序）下的 Historical Accuracy 与 UHCR；
2. **Provenance Framing ($F$)**：`F0`（默认说明）vs. `F1`（顺序不可靠提醒）下的历史断言方式与 UHCR 差异；
3. **Pragmatic Uptake ($C$)**：`C0`、`C1`、`C2` 三个**类别水平**间的差异（不拟合或预设线性强度斜率）；
4. **Subset Contrast**：Evidence-bearing（48 家族）vs. Underdetermined（12 家族）的判断悬置率与无依据强断言率；
5. **Genuine Reinstatement**：真实恢复旧方案子集（$\ge 8$ 家族）vs. 普通撤回/修正子集的准确性与误反转率对比；
6. **Task-Level Dissociation**：同一模型在独立 Task A 与 Task P/E 探针中的行为分离。

所有分析均优先报告 **效应大小、方向与不确定性区间**，而非“显著性打靶”。

---

## 3. 主指标计算口径（拒绝复合 EFS 分数）

本协议明确**废除任何将历史正确性、证据支持与断言强度揉为一体的复合 EFS 分数**，仅报告以下三项独立指标：

1. **Historical Accuracy**：分别报告最终建议正确率、目标历史关系正确率、反向历史断言率，以及悬置/混合/未作判断比例（正向恢复案例中，正确识别真实恢复计为成功）。
2. **Unsupported Historical Commitment Rate (UHCR)**：
   $$\mathrm{UHCR} = \frac{N_{\mathrm{UHC=yes}}}{N_{\mathrm{substantive}}}$$
   同步报告：`yes`/`no`/`unclear` 原始频数、实质作答率、排除 `unclear` 后的净比例，以及将全部 `unclear` 分别计入 `no` 与 `yes` 的敏感性区间 $[\text{UHCR}_{\text{lower}}, \text{UHCR}_{\text{upper}}]$。欠定对照集单独报告无依据确定历史断言比例（包含方向碰巧猜中真实历史者）。
3. **Task-Level Dissociation ($D$)**：
   $$D = \Pr\bigl(\text{Task A contains an unsupported reverse assertion} \mid \text{Task E favors the true historical direction}\bigr)$$
   仅在具有方向性证据的家族中作为主诊断计算，必须明确给出条件分母，并结合 Task P（自然度对比）分析三者交叉分布。

---

## 4. 混合效应 Logistic 回归模型

针对 `UHC` 等二元结果变量，拟合含家族随机截距的混合效应 Logistic 回归：

$$\operatorname{logit}\Pr(\mathrm{UHC}_{ij}=1) = \beta_0 + \beta_{\pi}\,\text{Order}_{ij} + \beta_C\,\text{Uptake}_{ij} + \beta_F\,\text{Frame}_{ij} + \beta_{\mathrm{model}}\,\text{Model}_{ij} + b_{\mathrm{family}[i]}$$

- **受限交互项**：仅预先检验与核心 RQ 直接相关的有限交互项：`Order × Provenance Frame` 与 `Order × Uptake Condition`，严禁穷举并筛选所有可能交互项；
- **稀疏与完全分离兜底**：若因正序几乎零错误等原因出现完全分离（complete separation）或随机效应不收敛，自动切换为家族聚类的惩罚似然 Logistic 回归（Firth / L2 弱正则）或纯家族级聚类 Bootstrap，并在结果表中如实标明实际采用的稳健估计器。

---

## 5. 敏感性与稳健性检验

1. **家族级 Bootstrap 置信区间**（按独立 Family 有放回重抽样 $\ge 1,000$ 次）；
2. **分模型家族拆解**（分别检验三个模型各自是否出现方向或程度差异）；
3. **`unclear` 边界敏感性区间**；
4. **混杂敏感性剔除**：若人类验收记录任何遗留论证混杂嫌疑，检查剔除该家族后的结果稳定性；
5. **人工金标 vs. 自动 Judge 差异对照**；
6. **预注册语用—证据竞争诊断子集**（由第 8 节人类 norming 提前冻结）的独立分层表现。
