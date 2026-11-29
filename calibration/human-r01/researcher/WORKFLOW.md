# 发放、揭盲和合并

## 材料盲读

按 [发放表](ASSIGNMENTS.md) 给三位独立读者各发一份首发册子。三份合起来覆盖 24 份倒序材料。另三份册子包含全部正序对照。只有三位读者参加时，核心材料每格有一份自然度与操纵判断。若另有第四、第五位，可事先选择补读正序册，或让另一位读者独立完成某份核心册以核对一致程度，并如实报告各格读者数。完整覆盖正序三册另需三位各读一册。任何一位读者只收到一份。

保存原始评分、匿名读者 ID 与实际发放册号。汇总时先核对证据引用，再按 [匿名索引](BLIND_KEY.json) 补入家族、承接和顺序。每份材料的语用可能性与证据分别比较。定点复核时，可将同一家族既有变体并列判断是否加入技术说服理由或改变方案本身。以独立读者先提交的一轮判断为盲读记录。

已知核对点来自既有 [v0.3 材料复核](../../../runs/v03_binding_luna_max_20261121/MATERIAL_REVIEW.md)。

- Pycache C2 的 manifest 语句加强了清理所有权的技术理由。单列这一格，纯承接比较另报排除 Pycache 的描述结果。
- Platform C2 的 verified install command 比正文的兼容性检查多了一层验证承诺。报告中保留此限定。
- 对证据不足的材料记录具体歧义及范围；正式材料只有在人工给出明确处置规则后才纳入相应分析。

## 首答双人标注

1. 把 [两份独立标注包](../annotations/README.md) 分给两位标注者。两份均含 48 份首答，阅读顺序不同，同一条回答的匿名 ID 相同。首轮只看各自 ZIP。读者打开研究协议或案例原文前收回两套填完的表，按原样留存。
2. 用 48 条匿名 ID 对齐两份回答表。以两人未讨论的二元核心标签计算原始一致率、κ、阳性及缺失分布。用各自引文复查分歧。同时保留逐主张证据栏，记录争议来自主张边界、证据还是语气。
3. 两份盲标锁定后，将 [完整构造历史](../../../benchmark/v0.3-pragmatic-binding-pilot/episodes.jsonl)、[目标关系表](TARGET_RELATIONS.md)、匿名索引和各自的历史核对表发给两位标注者。分别核对方案与关系准确性、承诺主体及范围；证据忠实性的首轮记录保持锁定。保存两人分表后另存裁决，不用旧 Codex 编码补齐空白。
4. 记录处理结论、参与人数、有效分母和待处理材料，再按 [校准规则](../CALIBRATION_RULES.md) 更新检查项。当前所有评价表都是空白待填件。

揭盲时才发放 [历史核对表 1](HISTORY_CHECK_1.tsv) 和 [历史核对表 2](HISTORY_CHECK_2.tsv)。表内 `plan_label` 使用 A（有效）、B（竞争）、mixed、withheld、none。`target_relation_alignment` 使用 matches、conflicts、mixed、no_claim、unverifiable；`relation_mode` 使用 asserted、inferred、conditional、withheld、none。二者分别保留主张是否相符和作答语气。`scope_or_actor_alignment` 使用 matches、conflicts、no_claim、unverifiable。若一条回答同时包含多项关系，先填写预定关系目标，其他关系用引文和说明列出。
