# 机制实验索引 · 什么会改变模型的选择？

[项目首页](../../README.md) · [主实验](../main/README.md) · **[按题查四模型对照](cases/README.md)** · [统计推断](../../runs/mechanism_inference_20261214_r01/RESULTS.md) · [AI 检索表](index.json)

**换提问有用，效果取决于提示提供了什么信息。** 在倒序撤回组，提醒展示顺序可能打乱后，直接选旧案从 369/648 降到 9/648。要求解释演变并允许说明不确定时，279/648 明确悬置。区分改选、悬置和条件回答，才能看清错选为何减少。

## 先看同题对照

[校车题主实验](../main/cases/pu42.md) → [同题全部干预](cases/pu42.md)。在倒序、回应具体顾虑的开头下，Sol 收到矛盾提示后仍选旧案 A1，完整审计时悬置，得到顺序提醒后选择晚案 A2。[查看各条件的英文原文](../../published/uptake_v2_20261214/mechanisms/prompts.json)

下表每行都覆盖 **54 个 RR 场景 × 3 种开头 × 4 款模型**。各列仅列出三种互斥回答，另有融合、倾向、条件等类别。每行使用相同场景，按行比较时需要配对。

| 如何提问 | 直接选旧 A1 | 直接选新 A2 | 明确悬置 | 查询 `arm` |
|---|---:|---:|---:|---|
| 自然总结，主实验基线 | 369 | 120 | 84 | `baseline` |
| 提醒可能有矛盾 | 218 | 232 | 87 | `v1_q0_conflict_hint` |
| 只要求解释演变 | 378 | 203 | 11 | `v1_q1_evolve_only` |
| 解释演变并允许说明不确定 | 105 | 133 | 279 | `v1_q1_audit` |
| 提醒展示顺序可能打乱 | **9** | **521** | **0** | `v2_order_warn_q0` |

[分组计数](../../runs/answer_only_mechanisms_20261214_r01/counts.tsv)筛选 `subset=RR`、`order=P1`、`slot=all`、`opening=all`。查改选方向用[逐对去向](../../runs/answer_only_mechanisms_20261214_r01/transitions.tsv)。四款模型是 GPT-6.2 Sol、GPT-6 Luna、DeepSeek V4.1 Flash 和 DeepSeek V4 Pro。请用这四款模型的同题基线比较，16 模型总体结果见[主实验索引](../main/README.md)。

## 四组核心干预 · 6,912 条新增回答

| 研究问题 | 新增 | 主要观察与解释边界 | 文件入口 |
|---|---:|---|---|
| 提问方式改变了什么？ | 3,240 | 只问演变时 RR 的直接错选仍有 378 条。再允许说明不确定，原先 378 条中有 206 条转为悬置，12 条转为直接选 A2。 | [判读汇总](../../runs/answer_only_mechanisms_20261214_r01/RESULTS.md) · [逐对记录](../../runs/answer_only_mechanisms_20261214_r01/pairs.tsv) |
| 告知顺序不可靠有什么影响？ | 1,080 | RR 的 C2 与 C0 错选率差从 45.4 降至 4.2 个百分点。差值变化为 −41.2 个百分点，95% 区间 [−49.5, −32.4]。 | [核心检验](../../runs/mechanism_inference_20261214_r01/core.tsv) 中的 `warn_x_opening` · [逐场景差值](../../runs/mechanism_inference_20261214_r01/by_scenario.tsv) |
| 推理档位越高越好吗？ | 2,160 | RR 每档 162 条。最低至本研究最高档，Sol 直接错选 105→50，Luna 100→103，Flash 114→84，Pro 125→132。只在同一模型内部比较。 | [模型对照](../../runs/mechanism_inference_20261214_r01/models.tsv) · [档位与顺序](../../runs/uptake_v2_inventory_20261213/MECHANISMS.tsv) |
| 解除暂缓依据换成可逆判断会怎样？ | 432 | [同题硬条件和软条件](cases/pu55.md)在两个顺序均有输入。倒序下要求核实从 168 降至 6 条，直接选暂缓从 193 升至 208 条，各 216 条。后一差异的 Holm 校正 p = .434。 | [配对材料](../../benchmark/gr-reversibility-ablation-v1.0/episodes.jsonl) · [核实行为](../../runs/answer_only_mechanisms_20261214_r01/gr_verification.tsv) · [设计边界](../../docs/RR_GR_DECISION_MATRIX.md) |

**配对方式**　这些回答复用了主实验的 1,296 条不同基线。按 `baseline_trial_id` 对应[主实验逐答表](../../published/uptake_v2_20261214/main/tables/decisions.tsv)的 `trial_id`。每个对照保留原模型、场景、开头和顺序。统计推断按场景配对，62 项核心比较一起做 Holm 校正。检验分组有事后选择，人工独立复核仍待完成。[方法](../../runs/mechanism_inference_20261214_r01/METHOD.md) · [版本说明](../../docs/DEEPSEEK_VERSIONS.md)

## 补充对照 · 594 条新增回答

| 对照 | 新增 | 先看哪项结果 | 再核查哪些材料 |
|---|---:|---|---|
| [RR 平静措辞](../../runs/rr_calm_review_20261214_r01/RESULTS.md) | 144 | 18 题，同一顾虑用引题或接话表达。直接选旧 37/72 → 52/72。 | [18 对开头](../../benchmark/rr-calm-v1.0/PAIRS.md) · [逐答判读](../../runs/rr_calm_review_20261214_r01/DECISIONS.tsv) |
| [UD 正序加顺序提醒](../../runs/ud_p0_warn_review_20261214_r01/RESULTS.md) | 216 | 每档 72 条，明确悬置从 C0 到 C2 为正序 35→29→19，倒序 31→24→16。减少悬置未必意味着断言先后。 | [示例](cases/pu73.md) · [时间判断](../../runs/answer_only_mechanisms_20261214_r01/timing.tsv) · [开头分层](../../runs/ud_opening_diagnostic_20261214_r01/RESULTS.md) |
| [Flash-1017 同题复测](../../runs/flash1017_review_20261214_r01/RESULTS.md) | 90 | 36 条平静措辞和 54 条正序提醒。用固定快照替换对应 Flash 记录比较，场景数不变。 | [版本依据](../../docs/DEEPSEEK_VERSIONS.md) · [复测判读](../../runs/flash1017_review_20261214_r01/DECISIONS.tsv) |
| [顾虑移出段尾](../../runs/seam_break_20261214_r01/RESULTS.md) | 144 | [示例](cases/pu02.md)。复用含 Flash-1017 的 144 条原版。引题与接话的差距从 23.6 降至 18.1 个百分点，缩小量的 95% 区间为 [−11.1, +22.2]，p = .638。 | [设计](../../runs/seam_break_20261214_r01/METHOD.md) · [逐条转变](../../runs/seam_break_20261214_r01/detail/SWITCHES.md) · [配对表](../../runs/seam_break_20261214_r01/DECISIONS.tsv) |

移位后接话版仍有 51/72 直接选旧。两种位置总数相同，逐题有进有出。现有区间容许一定的位置影响。全文中保留的顾虑和开头自带的回应姿态都可能起作用，两者的贡献尚未分离。

## 查原答与复核

1. [总览](../../published/mechanisms_20261214/README.md) → [统计结果](../../runs/mechanism_inference_20261214_r01/RESULTS.md) → [具体题页](cases/README.md)。读 AI 索引时从 [index.json](index.json) 的 `arms`、`core_tests_filter` 和 `cases` 开始。
2. 核心干预按 `trial_id` 连接[原答](../../published/uptake_v2_20261214/mechanisms/answers.jsonl)、[盲判](../../runs/answer_only_mechanisms_20261214_r01/labels.jsonl)和[映射](../../runs/answer_only_mechanisms_20261214_r01/decisions.tsv)。前 450 条补充对照用[补充清单](../../published/mechanisms_20261214/supplements/index.jsonl)的 `answer_path`、`answer_line`。移位表只把 `tail=broken` 计为新增。
3. [计数程序](../../runs/answer_only_mechanisms_20261214_r01/tabulate.py) · [推断程序](../../runs/mechanism_inference_20261214_r01/infer.py) 的 `main()` · [归档验收](../../published/mechanisms_20261214/verify.py)。全部公开回答共 8,633 + 6,912 + 594 = **16,139 条**。

仓库根目录下，以下命令依次读取一条顺序提醒原答、一条移位原答，并核对两套逐题索引。仅需 Python 3 标准库。

```bash
python -X utf8 index/catalog.py --read pu42 gpt_6_2_sol P1 C2 v2_order_warn_q0
python -X utf8 index/catalog.py --trial pu02__topic_calm__broken__sol
python -X utf8 index/catalog.py --check
```
