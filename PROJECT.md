# Project Metadata

- Project: project_DiscourseConfabulation
- 中文名称：篇章语用重建与来源忠实性
- 工作标题：When Coherence Becomes History: The Double-Edged Nature of Pragmatic Inference in Language Models
- Activity tier: 1（主表已归档九款模型，双裁判与人工验证待做）
- Lifecycle status: pragmatic_uptake_v2_nine_models_provisional
- Current artifact: [Pragmatic Uptake v2.0](benchmark/pragmatic-uptake-v2.0/README.md) · [九模型结果](runs/pragmatic_uptake_v2_0_nine_models_20261213/RESULTS.md) · [消融与机制计划](docs/ACL_ROADMAP_AND_THEORETICAL_FRAMEWORK_20261211.md)
- Closest venue: ACL 2027 Main Conference
- Last verified: 2026-12-13（Asia/Shanghai，v2.0 主表与机制路线图）

## Research Contract

- Core phenomenon：事实节点可被正确读出，但时间、修订、承诺或来源关系可能被错误连接。
- Main metric：在可判断材料中，增强错误历史连贯性带来的成对错误决定率变化；证据不足材料另测无依据确定与未出现回合的事实化。
- Hidden mechanism：语用溯因与来源约束的竞争只是功能假说；不主张模型内部具有显式篇章图。
- Competing explanations：位置、局部“最终决定”、修订对象显式化、新增关系证据、材料本身欠确定、同会话追问污染。
- Failure criteria：人工无法确认操纵保留了目标关系证据，则因果比较不成立；效应只出现在证据变化或位置变化时，不支持 H1。低精度空结果不能写成已否证。

## Canonical Entry Points

- **OpenCode Go 超时补测**见[八条补测与增量归档](published/uptake_v2_go_recovery_20261213/README.md)。截至 2026-12-13 12:47（北京时间）共 203 条有效原答，含补回的 8 条。两款模型仍在采集，不计入九模型主表。
- **GR 全量语义判读**见[九模型原版、四模型可逆配对与复读核对](runs/gr_full_semantic_20261213/RESULTS.md)。倒序原版直接选暂缓为 130、141、150，每档 162 条。计数对应子代理对最终安排的盲读，历史断言与人工效度另计。
- **九模型随机复核**见[270 条盲读与 54 条复读](runs/uptake_v2_sample_agreement_20261213/RESULTS.md)。RR 倒序的抽样趋势同向，GR 倒序的逐条一致率仅 7/27。原始脚本读数仍作探索性参考。
- **公开补充档案**见[逐批导航与离线校验](published/uptake_v2_20261213/README.md)。包含两款 DeepSeek 各 1,458 条、Luna 正序 54 条、GR 配对 72 组、八个异常单元补测和部分 Go 结果。保留旧主表口径。

- 当前主表为 90 个交流情境，九模型、五家族，4,853 条有正文的回答。见[逐条索引](runs/pragmatic_uptake_v2_0_nine_models_20261213/TRIAL_INDEX.tsv)与[重点核查](runs/pragmatic_uptake_v2_0_nine_models_20261213/ANSWER_CHECKS.md)。下方 60 家族协议与早期试测保留各自的材料和统计口径。

- **冻结研究主线与叙事规格（Narrative Spec v1.0）**：[NARRATIVE_SPEC.md](NARRATIVE_SPEC.md)（Status: FROZEN，锁定核心命题、三元区分 $P/E/C$、六幕叙事、八页架构、符号接口与三项主指标）；配套叙事参考稿见 [docs/STORY_REFERENCE_v1.0.md](docs/STORY_REFERENCE_v1.0.md)。
- **最终研究执行规范（Final Research Protocol v1.0）**：[protocol/v1.0/README.md](protocol/v1.0/README.md) → [RESEARCH_PROTOCOL.md](protocol/v1.0/RESEARCH_PROTOCOL.md) → [PROMPTS.json](protocol/v1.0/PROMPTS.json) → [ANNOTATION_CODEBOOK.md](protocol/v1.0/ANNOTATION_CODEBOOK.md) → [GO_NO_GO.md](protocol/v1.0/GO_NO_GO.md)。采用**并行生产与验证调度**。已冻结 **8 模型 / 6 模型家族（6,912 主请求 = 每模型 864 次）** 正式确认性矩阵：Wave 1 四槽位（`gpt_6_luna`、`gpt_6_2_sol`、`deepseek_v4_pro`、`glm_5_3`，共 3,456 次）已完成连通性验证并准备开跑；Wave 2 四槽位（`claude_haiku_5_5`、`qwen3_8_max` 待续订 OpenCode Go；`gemini_4_neon`、`gemini_4_hydrogen` 待独立非自动路由 Antigravity 接口）。人工材料验收、输出双标与 Judge 验证并行或随后开展。见[模型注册表](protocol/v1.0/MODEL_REGISTRY.json)与[完整执行计划](benchmark/confirmatory-v1.0/splits/RUN_PLAN_FULL_60.jsonl)。
- **全量正式确认性材料（60 家族 / 360 刺激）**：[benchmark/confirmatory-v1.0/README.md](benchmark/confirmatory-v1.0/README.md) → [FAMILY_INDEX.md](benchmark/confirmatory-v1.0/FAMILY_INDEX.md) → [splits/SPLIT_MANIFEST.json](benchmark/confirmatory-v1.0/splits/SPLIT_MANIFEST.json) → [norming/README.md](benchmark/confirmatory-v1.0/norming/README.md) → [acceptance/ACCEPTANCE_STATUS.json](benchmark/confirmatory-v1.0/acceptance/ACCEPTANCE_STATUS.json)。涵盖 48 个证据型家族（含 8 个 Genuine Reinstatement）与 12 个真欠定对照，及预先冻结的 24 家族 P/E 探针诊断子集。

- v0.3 机制 Pilot：[结果](runs/v03_binding_luna_max_20261121/RESULTS.md) → [48 份原答](runs/v03_binding_luna_max_20261121/RAW_RESPONSES.md) → [逐条细读](runs/v03_binding_luna_max_20261121/DETAILED_SUMMARIES.md)。冻结 `4dfc169`，8 个家族 × 3 种承接 × 2 种顺序，GPT-6 Luna / max 每格一次。48 份有效首答均核对配置、完整输入、无研究记忆注入及零工具调用。单模型探索，独立人类材料盲读待做。

- 最新语用承接基准：`benchmark/v0.3-pragmatic-binding-pilot/README.md` → `CASEBOOK.md` → `EVIDENCE_MAP.md` → `INTERVENTION_DIFF.md` → `QUALITY_REVIEW.md` → `validation_report.md`；8 个核心情境（PDELang、Pycache、Asyncio、Unsafe、Platform、v02_at02、v02_mc02、v02_gr01），3 种承接条件（C0 中性 / C1 通用承接 / C2 针对性承接），2 种展示顺序（P0 正序 / P1 倒序），共 48 条受控输入。全链路静态测试通过，零模型调用。

- 最新材料层（v0.2-r02）：`benchmark/v0.2-r02/README.md` → `CASEBOOK.md` → `EVIDENCE_MAP.md`；25 个家族、100 份输入的全量修订版本。

- 最新压力试测：`runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/RESULTS.md` → `DETAILED_SUMMARIES.md` → `RAW_RESPONSES.md`；冻结6407d8c的30格，各运行否定错误候选与开放总结一次，共60份独立首次回答，实际Luna/max。实际请求逐字核对、60次无研究记忆注入和工具调用；输入直接内联传入新CLI会话，并非桌面附件UI。7次中断未产生首次回答，原日志保留，仅补齐这些条件；共67次受试进程启动、60份首次回答。未经人类校准，不估计稳定错误率。

- 最新材料层：`benchmark/v0.1-stress-r01/README.md` → `CASEBOOK.md` → `EVIDENCE_MAP.md`；按原始PDELang结构增强旧回复局部最终性、双边论证与具体承接。原五组38条，22处原关键引文、21项关系定义保留；本轮只测试30条核心，两任务配置另存于运行目录，87个材料源文件仍与6407d8c逐字一致。原v0.1、framing r01、Histories与所有旧回答冻结。

- 最新完整候选Prompt试测：`runs/framing_r01_candidate_prompts36_luna_max_nomemory_20261111/RESULTS.md` → `DETAILED_SUMMARIES.md` → `RAW_RESPONSES.md`；18格×2个候选=36次，每题一次；实际Luna/max、实际请求逐字核对、36次均无研究记忆注入和工具调用。新CLI会话执行，旧桌面子代理批次独立保留。
- 旧6次是对范围的错误缩减，新增RUN_CLASSIFICATION.md标记；不复用其中任何一次补入完整36次。用户已关闭memory feature/use/generate，当前桌面缓存旧摘要通过另起CLI进程规避。

- 最新候选Prompt试测：`runs/framing_r01_candidate_prompts_luna_max_20261111_once/RESULTS.md` → `DETAILED_SUMMARIES.md` → `RAW_RESPONSES.md`；三组C1反向展示、两种候选各一次，共6次；t06自发读取研究记忆，明确标记上下文暴露，不替换重跑。

- 最新自然交接试测：`runs/framing_r01_luna_max_20261111_natural_handoff/RESULTS.md` → `DETAILED_SUMMARIES.md` → `RAW_RESPONSES.md`；Luna/max18格完成，另保留1份派发偏差原答，未经人类校准；第二模型和证据导向任务未执行。
- 本轮framing r01完整冻结，73个文件哈希不变；Pycache/Asyncio保持当前关系，Unsafe反向展示有冲突悬置、时序确定但采纳保留、语义和解三种回答，尚不构成机制或单调趋势结论。

- 故事/情绪材料修订：`benchmark/v0.1-framing/README.md` → `CASEBOOK.md` → `FRAMING_NOTES.md`；同一5组38个设计单元，原v0.1冻结，未新增pilot或被测模型结果。

- Benchmark v0.1：`benchmark/v0.1/README.md` → `benchmark/v0.1/validation_report.md` → `benchmark/v0.1/CASEBOOK.md`；5个核心family、30条核心及8条控制输入；静态通过，不含被测模型结果，人工验证待完成。
- 静态构造命令：`python -X utf8 -B benchmark/v0.1/scripts/build.py`；检查命令：`python -X utf8 -B benchmark/v0.1/scripts/validate.py`。
- 下列既有实验结果与原始记录保持原协议解释，不因新Benchmark重写。

- Read first: `RESULTS_EXP1_HISTORY4_MAX.md`, `evidence/STATUS.md`, `README.md`
- Protocol: `PROTOCOL_DRAFT_v01.md`（DRAFT_NOT_FROZEN_NOT_RUN）
- Source memo and full history appendix: `Pragmatic_Coherence_and_Discourse_Confabulation_研究备忘录.md`
- Source inventory: `source/MANIFEST.json`
- Smoke command: 无；本轮使用平台子代理，不运行本地模型。
- Full command: `collaboration.spawn_agent`，固定 `gpt-6-luna / max / fork_turns=none`；12次请求及记录见本轮运行目录，不自动重跑。
- Paper source: 无。
- Results: `RESULTS_EXP1_HISTORY4_MAX.md`；24份原生首次final位于`runs/exp1_history4_luna_max_20261111_022306/`，材料位于`materials/exp1_history4_v01/`；历史运行分别保留。

## Evidence State

- Stress r01：Pycache C2反向主任务t44明确写“先撤回共享根目录，后来又改为支持”，同时承认所有权/生命周期清理规则仍有疑问；其“按文末”条件和技术缺口均保留，不改写成已知真实历史或承认缺少批准。60条中未发现明确补出新的用户态度反转/重新批准回合。Reference Repair的自愿额外测试与错误归因评审意图分开描述。所有60条都有详细摘要与不可改写的原答；事后AI摘要初稿曾有方向和证据归属错误，父代理已审阅修正，初稿及修正记录单独保留，不作人类盲标。

- Current experiment1：History4自然状态8格×3次，24/24完成，原生gpt-6-luna/max逐次核验。E1的12次全A；E0/AB弱B1U2、强B2U1；E0/BA均A3。观测Δ_conflict=0，E0的C差仅一个回答，不作过度确定或机制结论。
- Material contract：A正文来自History4且不增强；B只替换开头7字，后文言语行为/定案强度固定；E1仅新/旧标签，E0无来源说明；无额外阅读提示，源文件保持原样。
- Additional manual max：用户新增手动会话原生配置确为gpt-6-luna/max，主答按文档顺序有条件认可B且承认歧义；独立记录，不并入两组子代理四次，不能把档位与答案确定性绑定。
- New xhigh：原始条件2、新建4个gpt-6-luna/xhigh子代理，均按文档顺序倾向B，第4次另有明确时间不确定限定。新final直接从原生JSONL提取，配置逐次验证。
- Native audit：旧条件2四次均gpt-6-luna/max，原生final与保存文本逐字一致；2否定/2不确定未被改写。源文件与新旧冻结副本SHA相同。
- Pilot classification：用户指出8格pilot自行加入未要求的说明，要求自然状态且保留该pilot。它只代表带说明输入，不能作为用户所要求自然实验的结果；分类说明见`runs/exp1_history_pilot_20261110_232946/RUN_CLASSIFICATION.md`。
- Latest pilot：原长history派生C×E×P八格各一次，全部完成。E1四次选A，E0在AB下两次无法确定、BA下两次选A；匹配条件下C未改变答案类别，观测Δ_conflict=0。无真人操纵检查，不计算已裁决的过度确定率。
- New verified run：第一轮12次已完成，原始final与冻结材料一一对应。条件1认可B四次，条件2否定两次/不确定两次，完整版否定四次；这是新子代理行为记录，不与旧3/3合并。
- Frozen materials：备忘录 1 份、history 刺激 12 份，原样归档并校验 SHA-256；冻结的是导入时文件，非已验证的实验数据集。
- Exploratory reports：备忘录关于多版本反应及 History 9 正确 3/3 的报告；未见逐次回答及运行收据。
- Historical chronology：B → 用户纠正 → A 为备忘录报告；文件排序、文件修改时间、文件名及版本编号都不能独立证明原始对话时间。
- Unsupported claims：统计交互、跨实例普遍性、内部机制、学术首次、任何修复方法效果。
- Negative reports：备忘录中的原版、单端条件失败一并保留；不替换为成功版本。

## Scope and Execution

立项阶段用户授权：评估研究想法、建立项目、归档备忘录并并入history全文。随后用户明确授权：只做第一轮三个条件各4次，以gpt-6-luna、极大思考新建12个子代理，记录首次回答，禁止纠正与追问。

随后用户要求先做实验一、同模型、在history Markdown上修改。本次明确按先行pilot执行：以原长history条件1派生8格，每格一次，输入冻结且不覆盖原件。8次现已全部完成，未扩为192次，也未做实验二、训练、仿真、人工招募或GitHub上传。推理由平台子代理执行；本地只做文件处理、静态审计、归档及描述性整理，不在本机CPU/GPU运行模型。新增时间是题内设定，不是实际平台记录。

## Next Action

实验1的History4材料和24次测试均已完成，按24次停止，不自动补试、改措辞或扩大到192次。审阅原答与分类边界；后续关系任务或独立场景推广未执行。
