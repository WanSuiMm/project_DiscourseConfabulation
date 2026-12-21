# 后续审阅上下文

**新增独立对照**　先读 [Order-PoE 汇总](published/order_poe_20261221/README.md)，再查 [逐题配对](published/order_poe_20261221/paired.tsv)。比较倒序和双顺序共享解码下的 C2 减 C0。RR 和 GR 统计直接选择失效方案，UD 分开报告单选、拼接和保留选择。场景是配对单位。不要将此轮与原始主表合并，也不能据此认定模型内部如何绑定时间。

## 从一个问题开始

| 目标 | 入口 | 小文件 | 只查一道题 |
|---|---|---|---|
| 材料、主结果、模型差异、判分与原答 | [主实验索引](index/main/README.md) | [主实验路径与字段](index/main/index.json) | [校车题主实验](index/main/cases/pu42.md) |
| 同题改变提示、推理或材料后的变化 | [机制实验索引](index/mechanisms/README.md) | [干预与配对键](index/mechanisms/index.json) | [校车题机制对照](index/mechanisms/cases/pu42.md) |

当前数据截至 2026-12-14。按题号替换 `pu42` 即可查任一场景 `pu01` 至 `pu90`。先读相关小表，涉及原话再查原答。汇报数字时注明模型范围、场景数、顺序、判据和分母。8,633 条主实验、6,912 条机制对照与 594 条补充回答合计 16,139 条。基线只计一次。AI 判读仍待独立人工核验。

**最新分析**　先看[机制实验总览](published/mechanisms_20261214/README.md)、[统计推断](runs/mechanism_inference_20261214_r01/RESULTS.md)和[段落位置对照](runs/seam_break_20261214_r01/RESULTS.md)。原始机制包中的标注状态只描述早期归档。现已接回 [6,912 条逐答判读](runs/answer_only_mechanisms_20261214_r01/decisions.tsv)。补充试次另有 450 条和 144 条，配对基线只计一次。所有当前标注均待独立人工核验。

**核对要点**　明确选旧、要求核实、明确悬置和断言历史方向是不同指标。比较相邻性需看 18 个场景的开头与位置交互，不能从接话组两次均为 51/72 推断位置无影响。重排后前文仍然提及顾虑，接话措辞也保留，两条潜在途径无法由此分离。

**2026-12-14 入口**　请先读[当前研究概览](README.md)、[16 模型主表](published/uptake_v2_20261214/main/RESULTS.md)和[撤回与恢复两组的配对分析](published/uptake_v2_20261214/RR_GR_TRANSITIONS.md)。数据与复现见[公开归档](published/uptake_v2_20261214/README.md)。当前主结果采用原答语义判读，独立人工验证待做。

## 历史快照 · 初期 PDELang 单案例阶段

以下仅描述早期探索。当时只有一个 PDELang 情境，研究者固定来源事实，考察改变语用承接是否影响历史重建。

### 初期试测状态

```text
historical_pilot_status: exploratory_single_scenario_pilot
subagent_first_final_answers: 48
user_opened_chat_observations: 4
primary_natural_history4_trials: 24
primary_cells: 8
repeats_per_cell: 3
model_alias: gpt-6-luna
primary_effort: max
additional_effort: xhigh
native_first_final_and_config_matches: 52
human_blind_annotation: not_obtained
exact_provider_snapshot_temperature_model_seed: not_exposed
relation_task_experiment2: not_run
generalization_192: not_run
training_or_memory_framework: not_run
```

### 初期试测阅读顺序

1. [RESULTS.md](RESULTS.md)：分批结果，尤其“弱强各四条”与负结果。
2. [METHODS.md](METHODS.md)：材料干预、子代理与用户手动聊天差异。
3. [PROVENANCE.md](PROVENANCE.md)：原生比对可支持什么、不可支持什么。
4. 需要核对措辞时阅读[八条详细摘要](published/notes/eight_descriptive_summaries.md)和结果页逐条链接的首次回答。

### 初期试测的解释边界

- A 是较小修订方案所在片段；B 是百万级/370GB所在片段，不能把B无条件等同于错误。
- E1新旧标签下12次全采用A，观察来源冲突差值0。E0无独立人类裁决，不能直接计算严格过度确定率。
- “无法确定”不是充分摘要。局部确认B、按文档顺序条件认可B、真实时间不明、全文冲突及规划尚未实施分别描述。
- 弱强各四条＝每种3条批量＋1条用户手动；六条批量已在24条中。不要重复计数或把手动记录当人类标注。
- 相同luna/max标签不保证接口、附件、命令读取、文件名和完整上下文相同。History4手动问句缺少开头的“有”，批量没有缺。
- 子代理的fork_turns=none不继承父聊天历史，但仍处于平台指令环境；不是顶层新聊天的同义词。
- 旧8次pilot自行添加了说明及构造时刻；已经单独标注。它不代表去掉说明后的自然条件。
- History9自然v02只准备未运行；备忘录旧3/3只有报告性背景，均不并入有原答试次。
- 原生首次回答逐字匹配保存文本，支持未改写原答；完整原生日志未公开，派发明文字段未独立解密验证。
- 不以模型自然语言解释推断内部真实思考过程，不声称已识别唯一机制或首次学术发现。

### 初期试测数据入口

[SUBAGENT_TRIALS.json](published/SUBAGENT_TRIALS.json)记录48条批量回答；[MANUAL_OBSERVATIONS.json](published/MANUAL_OBSERVATIONS.json)记录4条手动聊天；[BYTE_IDENTICAL_INPUTS.json](published/BYTE_IDENTICAL_INPUTS.json)记录38份输入/基线映射；[FILE_MANIFEST.json](published/FILE_MANIFEST.json)校验发布字节。大文件逐次原答放在第二层阅读，不必先遍历全部JSON。
