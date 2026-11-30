# Batch 01 到 60 家族正式实验

2026-11-30。以 GitHub 的冻结提交 `3d6d27b` 为基线。Batch 01 有 10 个家族、60 份刺激，静态和离线流程检查已通过。下面记录正式扩样前的工作与目前进度。

| 步骤 | 当前进度 | 还差什么 |
| --- | --- | --- |
| **G1 · 真人材料验收** | 静态通过。8 个发放包已备好，真人回表 0/8 | R01–R06 共 60 个倒序评分，R07–R08 共 20 个正序核查。核验自然度、承接区分、内部矛盾及两组欠定对照。 |
| **G2 · 模型执行准备** | 离线流程通过。3 个模型位仍待核实 | 落定实际模型 ID、服务商端点、思考参数和预算。确认隔离会话、实际输入与完整日志。 |
| **Batch 01 · 360 条 Task A** | 待 G1 与 G2 放行 | 按冻结矩阵跑 10 个家族、3 档承接、两种展示顺序、两种来源框架、3 个模型。保存首答和失败记录。 |
| **G3 · 120 条真人金标** | 等待 Batch 01 首答 | 从 360 条分层抽取 120 条，交两位真人独立判读，分开记录可见证据判断与揭盲后的历史核对，再核验一致性。 |
| **G4 · Judge 验收** | 等待人类金标 | 按家族 5／5 分开校准和独立验证。若 Judge 未达门槛，按协议启用预先说明的人工判读方案。 |
| **正式扩到 60 家族** | 已构造 10 个首批家族 | G1–G4 完成后执行。若 Batch 01 符合纳入规则，新增 50 家族（40 个证据型、10 个欠定型，证据型至少 6 个真实恢复）。正式矩阵总计 2,592 次主模型请求。 |

启动 360 条之前需确认执行记录的口径。主协议将 360 条定义为 G3 和 G4 所需的 Batch 01 验收运行。协议入口的一处措辞写成了等整个 Batch 01 验收完成后才跑这 360 条。当前先开展 G1，后续按确认的执行顺序记录放行。

G1–G4 检查材料、执行和测量的可靠性。模型结果的效应方向、显著性与错误率由数据决定。 [主协议](https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/3d6d27b/protocol/v1.0/RESEARCH_PROTOCOL.md) · [放行规则](https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/3d6d27b/protocol/v1.0/GO_NO_GO.md) · [验收状态](https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/3d6d27b/benchmark/confirmatory-v1.0/acceptance/ACCEPTANCE_STATUS.json)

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
