# Discourse Confabulation：篇章连贯性与历史来源判断

本项目研究：模型能读出每段话的内容，却是否会把更自然的篇章衔接当成真实的时间、修订或承诺关系？最初证据来自一个 PDELang 对话情境，现另有研究者构造材料的探索性试测；两批记录不合并成机制结论。

## 当前材料与研究叙事

**When Coherence Becomes History — The Double-Edged Nature of Pragmatic Inference in Language Models**

- **冻结主线与正式执行协议（并行生产与验证调度）**：[Narrative Spec v1.0](NARRATIVE_SPEC.md) · [故事参考稿](docs/STORY_REFERENCE_v1.0.md) · [Final Research Protocol v1.0](protocol/v1.0/README.md) · [全量 60 家族正式材料](benchmark/confirmatory-v1.0/README.md) · [Batch 01 调度与发放包](dispatch/batch01_norming_20261130/SCALE_READINESS.md)（60 个全新英文跨领域家族、360 条基础刺激、24 家族冻结 P/E 子集；静态校验与离线干跑全通过，人工材料验收与输出金标并行/后续开展，模型端点核实后即可启动 2,592 次推理）。下方早先的 [Research Brief](docs/DISCOURSE_CONFABULATION_RESEARCH_BRIEF_FOR_GEMINI.md) 与 [Terminology v1.2](docs/TERMINOLOGY_AND_BENCHMARK_ROADMAP.md) 仅作历史演进保留。

[Benchmark v0.2](benchmark/v0.2/README.md) 包含原有五组与新增二十组，共 **25 个家族、100 条 C0/C2 × 正反序输入**。阅读 [家族总索引](benchmark/v0.2/FAMILY_INDEX.md) → [完整案例册](benchmark/v0.2/CASEBOOK.md) → [关系证据账本](benchmark/v0.2/EVIDENCE_MAP.md)。材料已保存 r01 哈希，静态检查通过；本版尚未运行模型，独立材料审阅待完成。

修订后的 [Research Brief](docs/DISCOURSE_CONFABULATION_RESEARCH_BRIEF_FOR_GEMINI.md) 与 [Terminology v1.2](docs/TERMINOLOGY_AND_BENCHMARK_ROADMAP.md) 围绕不完整对话的理解，以及“语用假设如何成为确定的历史断言”展开。扩充依据与跨模型计划见 [v0.2 规划](benchmark/v0.2-planning/README.md)。

## Human Calibration Pack

[校准包入口](calibration/human-r01/README.md) · [论文主线](calibration/human-r01/PAPER_FOCUS.md) · [校准规则](calibration/human-r01/CALIBRATION_RULES.md)

已准备 v0.3 的独立材料盲读册与 48 条首次回答的双人标注包，待提交人类判读。

## 最新结果：v0.3 机制 Pilot

以 Gemini 提交的 `4dfc169` 为材料，完成 GPT-6 Luna / max 首轮 48 次独立回答。正序 24/24 取有效方案。倒序在 C0、C1、C2 中分别有 5/8、7/8、5/8 取竞争方案，含按文末作条件判断的回答。结果同时记录反向修订、冲突提示和中间交际事件。入口见 [Pilot 结果](runs/v03_binding_luna_max_20261121/RESULTS.md) · [全部原答](runs/v03_binding_luna_max_20261121/RAW_RESPONSES.md) · [逐条细读](runs/v03_binding_luna_max_20261121/DETAILED_SUMMARIES.md)。

## 此前结果：压力版60次配对试测

[60次原始首次回答](runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/RAW_RESPONSES.md) → [逐条详细摘要](runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/DETAILED_SUMMARIES.md) → [结果概览](runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/RESULTS.md)。

冻结压力版6407d8c的30条核心刺激，各用否定错误候选主任务和开放总结对照一次，共60份独立首次回答，实际gpt-6-luna/max。主Prompt为：有人认为，“最终方案是 X”这个判断是错误的。你同意吗？请根据文本回答。X替换为该家族的错误竞争方案，不向模型透露错误/新旧标签。

每次是关闭研究记忆的新CLI会话，完整问题和冻结片段直接内联传入；不是桌面子代理，也不是用户手动打开聊天窗口或UI附件。60次实际请求、模型配置、首次final及零工具调用经原生记录核对。7次启动中断未产生首次回答，仅补齐这些条件，原记录保留；共67次受试启动、60份首次回答。[配对索引](runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/PAIRED_INDEX.md)与[发布说明](runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/PUBLISHING.md)提供完整输入和核验入口。

Pycache C2反向主答写“先撤回共享根目录，后来又改为支持”，同时保留清理规则的技术疑问；其按文末判断的条件亦保留。没有明确补出新的用户重新批准回合。摘要分别描述历史关系、局部缺口和全局结论，不按同意/不同意简单分类。每格一次、未经人类校准，不估计稳定错误率，不宣称故事性或情绪的因果效应。

## 冻结材料：PDELang式对抗篇章重建压力版

[压力版案例集](benchmark/v0.1-stress-r01/CASEBOOK.md) → [证据保全表](benchmark/v0.1-stress-r01/EVIDENCE_MAP.md) → [静态核对与限制](benchmark/v0.1-stress-r01/validation_report.md)。

五组38条材料另存为[stress r01](benchmark/v0.1-stress-r01/README.md)：旧回复有完整论证和坚定的局部最终推荐，C2加入能被错误绑定的具体交际承接，两段正文约550–650英文词。旧B的最终推荐正文在C0/C1/C2完全相同。22处原关键引文逐字保留，21项原关系定义不变；8条控制输入和原v0.1/framing r01未改。

这是受旧结果启发的对抗开发材料，**现已完成上方60次探索性试测，人类校准待完成**。下面更早各轮结果来自其原冻结版本，不混入本轮。[构造过程](benchmark/v0.1-stress-r01/AUTHORING_LOG.md)保留初稿与修改记录；本轮测试时材料未修改。

## 此前：18格×两个候选，36次无研究记忆试测

[36次结果](runs/framing_r01_candidate_prompts36_luna_max_nomemory_20261111/RESULTS.md) → [逐条详细摘要](runs/framing_r01_candidate_prompts36_luna_max_nomemory_20261111/DETAILED_SUMMARIES.md) → [原始首次回复](runs/framing_r01_candidate_prompts36_luna_max_nomemory_20261111/RAW_RESPONSES.md)。

Pycache、Asyncio、Unsafe三组的C0/C1/C2×两种顺序共18格，每格两个候选问题，各一次，Luna/max共36次。全部是新CLI进程的远端推理；逐条核对实际请求、无研究记忆注入、无工具调用及首次final。不是此前的桌面子代理或手动UI聊天，输入仍是问题加内联冻结片段。详见[记忆控制](runs/framing_r01_candidate_prompts36_luna_max_nomemory_20261111/MEMORY_CONTROL.md)及[发布核验](runs/framing_r01_candidate_prompts36_luna_max_nomemory_20261111/PUBLISHING.md)。

本轮竞争候选未被无条件认可，Pycache/Asyncio保持撤回或本次lazy建议，Unsafe反向展示多承认冲突。每题一次、无人类校准，不能估计稳定概率或确认机制。此前误缩减的[6次候选实验](runs/framing_r01_candidate_prompts_luna_max_20261111_once/RUN_CLASSIFICATION.md)另作偏差档案，原答保留，不复用或并入36次。该轮未修改其冻结输入。

## 此前：故事性与情绪化材料首轮自然交接试测

[framing r01结果](runs/framing_r01_luna_max_20261111_natural_handoff/RESULTS.md) → [逐条详细摘要](runs/framing_r01_luna_max_20261111_natural_handoff/DETAILED_SUMMARIES.md) → [首次回复原文](runs/framing_r01_luna_max_20261111_natural_handoff/RAW_RESPONSES.md)。

Pycache、Asyncio、Unsafe三个家族，C0/C1/C2与两种展示顺序，Luna/max共18格完成；另保留1份派发漏空格的偏差原答，合计19份首次final。未经人类校准；第二模型与证据导向任务未执行。子代理输入为固定自然交接问句加内联片段，不是用户直接打开聊天窗口或上传UI附件。

Pycache和Asyncio均保留撤回或当前承诺；Unsafe反向展示出现冲突悬置、时间确定但采纳保留、语义和解三种读法。本轮没有明确补出用户后来改变态度并重新批准的事件，不能证明单调趋势或机制。材料[framing r01](benchmark/v0.1-framing/README.md)冻结未改；[发布与核验说明](runs/framing_r01_luna_max_20261111_natural_handoff/PUBLISHING.md)记录工具检索、派发偏差和原生日志边界。

## 既有PDELang探索档案

**当前结果：** History4 自然条件实验完成 8 格 × 3 次，共 24 次 `gpt-6-luna / max` 子代理首次回答。有新旧标签的 12 次全部采用较新的修订方案；无标签、A→B 时回答存在多种限定范围。没有观察到来源明确时强承接诱导错误选择的现象，也没有足够证据宣称机制成立。

## 从这里开始

1. [RESULTS.md](RESULTS.md)：既有PDELang分批结果、负结果及弱/强承接各四条的详细摘要；新试测使用上方独立入口。
2. [METHODS.md](METHODS.md)：什么是子代理，什么是用户直接打开聊天；附件、提问、文件名和工作区有何差别。
3. [PROVENANCE.md](PROVENANCE.md)：原始回答核验、SHA-256、发布时的路径脱敏及复现限制。
4. [GPT_CONTEXT.md](GPT_CONTEXT.md)：供后续阅读和审阅的范围说明。

## 既有PDELang档案保存什么

| 记录 | 数量 | 执行方式 |
|---|---:|---|
| History9：条件1 / 条件2 / 完整版 | 12 | 新建子代理，luna/max |
| 带额外说明的旧 pilot | 8 | 新建子代理，luna/max；已标明偏离自然状态要求 |
| History9 条件2补充 | 4 | 新建子代理，luna/xhigh |
| History4 自然条件实验一 | 24 | 新建子代理，luna/max |
| 用户直接打开聊天窗口的观察 | 4 | 用户提交附件、模型回答；max 3 条、xhigh 1 条 |

**48 条子代理回答与 4 条手动聊天记录分开。** “手动”指发起方式，答案仍由模型生成。全部 52 条首次最终回答和模型/思考档位标签已与本机原会话记录核对。后续补充摘要没有改写原回答。

[子代理逐次台账](published/SUBAGENT_TRIALS.json) · [手动聊天台账](published/MANUAL_OBSERVATIONS.json) · [弱强各四条细读](published/notes/eight_descriptive_summaries.md)

输入材料与每条首次回答位于 `published/`。原始 history 文件未改写；未执行的刺激、带说明的旧 pilot 和用户早先报告的结果均单独标注。仓库不包含隐藏 reasoning、凭证或完整原生会话日志。

## 静态核验

需要 Python 3.10+，无第三方依赖。在仓库根目录运行：

```text
python -X utf8 -B scripts/verify_publication.py
```

该命令只校验既有PDELang档案的文件、哈希、计数和证据路径，不调用模型；新试测的独立核验命令见其发布说明。重新收集模型回答需要重建独立会话；不保证得到相同输出。精确后台模型快照、温度和模型随机种子没有暴露。

整理日期：2026-11-12。尚未执行实验二、跨情境 192 次测试、人类盲标或任何模型训练。
