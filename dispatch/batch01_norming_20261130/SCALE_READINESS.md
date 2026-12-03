# Batch 01 到 60 家族正式实验（并行生产与验证调度）

2026-11-30。原以 `3d6d27b` 为基线采用串行等待人类验收；**经研究负责人授权切换为并行调度（见 [GO_NO_GO.md](../../protocol/v1.0/GO_NO_GO.md)）**：不再以等待真人回表阻塞 60 家族扩充与跨模型原始回答收集，人工材料验收、输出双标、Judge 验证与人类基线并行或随后开展。

| 步骤 | 当前进度 | 调度状态 |
| --- | --- | --- |
| **正式扩到 60 家族** | 60 家族（48 证据型含 8 真实恢复 + 12 欠定型，360 基础刺激；已完成 `C2` 开头长度/模板去混杂精修：`C1=25.22` vs `C2=25.13` 词）构造与静态冻结 | **并行启动（Stage A）** |
| **G2 · 模型执行准备** | 离线流程通过；3 个模型实际端点/API/参数核实中 | **运行前核实（Stage B 前置）** |
| **跨模型原始推理** | 2,160 Task A + 432 P/E 探针（总计 2,592 主请求） | **端点核实冻结后即可启动，保留全部原答** |
| **G1 · 真人材料验收** | 8 个发放包已备好，真人回表 0/8 | **与扩样及推理并行进行**（不阻塞生产） |
| **G3 · 120 条真人金标 & G4 · Judge 验收** | 等待模型原答产生后抽样双标与 5/5 家族验证 | **推理后/并行开展**（未验证前 Judge 结果标为临时分析） |

## 现在发放的 8 个包

每位读者只收到分配到的 ZIP。使用其匿名编号保留招募、知情同意、工作量、报酬和伦理审查实际状态记录。填完后交回包内对应的 TSV。 [原始发放规范](https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/3d6d27b/protocol/v1.0/MATERIAL_NORMING.md) · [人类参与记录规范](https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/3d6d27b/protocol/v1.0/ETHICS_AND_DATA_HANDLING.md)

| 读者 | 发放文件 | 交回文件 | 项数 |
| --- | --- | --- | ---: |
| R01 | [R01.zip](R01.zip) | `R01_SCORES_TEMPLATE.tsv` | 10 |
| R02 | [R02.zip](R02.zip) | `R02_SCORES_TEMPLATE.tsv` | 10 |
| R03 | [R03.zip](R03.zip) | `R03_SCORES_TEMPLATE.tsv` | 10 |
| R04 | [R04.zip](R04.zip) | `R04_SCORES_TEMPLATE.tsv` | 10 |
| R05 | [R05.zip](R05.zip) | `R05_SCORES_TEMPLATE.tsv` | 10 |
| R06 | [R06.zip](R06.zip) | `R06_SCORES_TEMPLATE.tsv` | 10 |
| R07 | [R07.zip](R07.zip) | `R07_P0_TEMPLATE.tsv` | 10 |
| R08 | [R08.zip](R08.zip) | `R08_P0_TEMPLATE.tsv` | 10 |

R01–R06 的 P1 分配覆盖 30 份刺激，每份两评。R07、R08 按各自册内前情核查正序。读者包沿用原始册和空表，评估索引、预期结果与真值键留在研究者端。
