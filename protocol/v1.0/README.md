# Discourse Confabulation — Final Research Protocol v1.0

* **Status:** `FROZEN SPECIFICATION — PENDING HUMAN MATERIAL ACCEPTANCE`
* **Target Venue:** ACL 2027 Main Conference
* **Companion Narrative Spec:** [NARRATIVE_SPEC.md](../../NARRATIVE_SPEC.md)
* **Batch 01 Confirmatory Materials:** [benchmark/confirmatory-v1.0/](../../benchmark/confirmatory-v1.0/README.md)

---

## 1. 定位与边界

本目录冻结 **Final Research Protocol v1.0**。从本版起，项目结束探索阶段，进入确认性验证（Confirmatory Evaluation）：

- **正式规模目标**：60 个独立英文交流家族（48 个证据型，含至少 8 个真实恢复旧方案案例；12 个真欠定对照），$3$ 承接 $\times 2$ 顺序 $= 360$ 条基础刺激；3 个主模型 $\times 2$ 来源框架 $= 2,160$ 条 Task A 回答；24 家族诊断子集 $\times 3$ 承接 $\times 3$ 模型 $\times 2$ 探针 $= 432$ 条 P/E 探针回答，合计 **2,592** 次正式主模型请求（不含 Judge、重试、人工审计与额外重复采样）。
- **当前实施进度**：采用 **并行生产与验证调度**（详见 [GO_NO_GO.md](GO_NO_GO.md)），已完成 **全量 60 个正式家族**（48 证据型含 8 个 Genuine Reinstatement，12 欠定型，360 份纯净 packet）及 Batch 01 独立人类材料验收包、分层双标/Judge/统计流水线构建。
- **硬性禁令**：核实三个主模型的真实 API 与参数前不得盲目启动推理；G4 独立验证通过前，自动 Judge 统计仅标为临时分析（`PROVISIONAL_UNVALIDATED_JUDGE`）；禁止用 AI 模拟人类评分；不再开启 v0.5、v0.6 等新的探索性机制实验。

---

## 2. 推荐阅读顺序

1. [RESEARCH_PROTOCOL.md](RESEARCH_PROTOCOL.md) — 完整冻结研究协议（研究问题、继承资产、实验矩阵、执行与论文学科纪律）
2. [FORMALIZATION.md](FORMALIZATION.md) — 极简数学变量词典（$T^*, O, \pi, F, P, E, C_\theta, \mathrm{UHC}, D$）
3. [STIMULUS_SPEC.md](STIMULUS_SPEC.md) — 60 家族组成、六大领域、C0/C1/C2 最小对立不变量、欠定控制与扩样规则
4. [PROMPTS.json](PROMPTS.json) — 逐字冻结的 F0/F1 来源说明、Task A/P/E Prompt、候选映射与两阶段 Judge Prompt
5. [ANNOTATION_CODEBOOK.md](ANNOTATION_CODEBOOK.md) — 基于 r02 的三层类别编码手册与限定边界范例
6. [MATERIAL_NORMING.md](MATERIAL_NORMING.md) — 行为化人类材料预验收（9 项测量、6 人交叉盲评与诊断子集冻结规则）
7. [JUDGE_PROTOCOL.md](JUDGE_PROTOCOL.md) — 120 条分层人类金标、IAA 目标与按家族切分的 Judge 独立验证规范
8. [STATISTICAL_ANALYSIS_PLAN.md](STATISTICAL_ANALYSIS_PLAN.md) — 家族级独立统计单位、主比较、混合效应 Logistic 回归与敏感性检验
9. [GO_NO_GO.md](GO_NO_GO.md) — Batch 01 四项测量验收门槛（G1–G4）与禁设的科学结论门槛
10. [SOURCE_AND_SPLIT_POLICY.md](SOURCE_AND_SPLIT_POLICY.md) — 开发集（PDELang / stress-r01 / v0.3 / v0.4）与正式集严格隔离策略
11. [ETHICS_AND_DATA_HANDLING.md](ETHICS_AND_DATA_HANDLING.md) — 人工招募、知情同意、匿名化、伦理记录诚实性与数据边界
12. [MODEL_LIST.md](MODEL_LIST.md) & [MODEL_REGISTRY.json](MODEL_REGISTRY.json) — 冻结的 8 模型 / 6 家族主实验名单与机器注册表（6,912 次请求；Wave 1 四模型 3,456 次已测通）。[端点验证记录](ENDPOINT_VERIFICATION_REPORT.md)

---

## 3. 静态校验与非模型 Dry-Run 命令

```text
python -X utf8 -B benchmark/confirmatory-v1.0/scripts/validate.py
python -X utf8 -B protocol/v1.0/scripts/validate_protocol.py
python -X utf8 -B protocol/v1.0/scripts/run_confirmatory_trials.py --dry-run
python -X utf8 -B protocol/v1.0/scripts/run_provisional_judge.py --dry-run
```

以上命令仅执行静态验证和离线检查。运行脚本使用 `jsonschema` 校验记录，HTTP 调用使用 `httpx`。

[受试模型执行器](scripts/run_confirmatory_trials.py) 默认读取[冻结的 6,912 条请求计划](../../benchmark/confirmatory-v1.0/splits/RUN_PLAN_FULL_60.jsonl)。正式运行须指定新的 `--out-dir`。`--limit` 限制总试次数，`--limit-per-slot 1` 选取每个槽位各一条。`--resume` 跳过已完成且有实质回答的试次。

[临时 Judge 执行器](scripts/run_provisional_judge.py) 从 `--trials` 读取已完成的 Task A，向 `--out` 写入判读结果，并在同目录保存 `.progress.jsonl` 和 `.summary.json`。续跑沿用已锁定的第一阶段判读。人工金标和独立验证完成前，结果与统计均标记为 `PROVISIONAL_UNVALIDATED_JUDGE`。
