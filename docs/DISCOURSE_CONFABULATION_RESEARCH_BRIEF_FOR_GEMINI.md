# Discourse Confabulation：供 Gemini 独立审查的 Research Brief

日期：2026-11-12。证据快照：[`f63ea0a`](https://github.com/WanSuiMm/project_DiscourseConfabulation/tree/f63ea0af405d191f730fa95c6f1d37ca95963fe4)。本文只整理已有记录；没有新增被测模型调用、实验或材料修改。

本文请求独立判断，不预设读者接受“语用能力的双刃剑”这一解释。数据、研究者构造真值、可见证据、模型输出和我们的事后解释分别呈现。相对路径均从本文件所在的 `docs/` 解析；Evidence Ledger 另给出仓库路径与固定版本的 GitHub 原答链接。

## 0. Executive Summary

本项目研究语言模型如何从不完整、可能重排的交流记录恢复时间、修订与承诺关系。发现起点是 PDELang 项目交接：较新的缩减数据方案被放在较旧的百万级方案之前，用户纠正回合未完整保留。模型有时读出了撤回，却把文末旧提案叙述成后续重新扩容。问题因此不只涉及句子事实，还涉及句子之间发生过什么。

后续构造了五类技术交流。早期大部分主要承诺恢复正确；36次候选验证没有出现无条件认可错误候选的普遍模式。最新压力版60次中，倒序开放题14/15将文末旧路线作为最终建议或条件性采用它，并出现“后来支持”“后半推翻”等反向修订叙述。但C0已占4/5，位置、局部最终性和长论证足以成为强竞争解释。未明确观察到新增用户重新批准回合。

这对篇章语义、LLM总结和Agent交接有研究价值：局部谨慎可以与错误整体历史并存。然而，目前只能确认这些材料上的外显行为，尚未识别语用连贯性的独立贡献、局部不确定性传递失败的普遍性或任何内部算法；自然发生率、跨模型泛化和人类可判断性亦未建立。

## 1. Research Motivation：从真实使用异常到可检查的问题

### 1.1 PDELang中发生了什么，来源又能证明什么

按[原始研究备忘录](../published/source/memo/Pragmatic_Coherence_and_Discourse_Confabulation_研究备忘录.md)的报告，较早回复B推荐约100万条记录、约370 GB原始PDEBench数据；用户随后纠正目标应是有效观测的结构化、序列化与Token化，较新回复A因此缩减规划。复制到交接MD时，排列成A→B，中间用户回合没有完整保留。为什么复制成这一顺序，仓库没有更细的操作记录，不能补写为某种自动排序或记忆系统故障。

[原始 `PDELang_history.md`](../published/source/histories/PDELang_history.md)开头承认“我上一条把……混在了一起”，第168–171行的“最终修正”写：

> 我撤回上一条的 370 GB 永久数据存储方案，也不再把“100 万条训练记录”当成必须达到的目标。

新建议为约20万观测视图、约3亿训练Token、选取30–50 GB原始文件、处理后预留5–15 GB。文件第177行却接入“那就不抠门了”，第473–476行又出现“最终决定”和百万级、约370 GB。

这些是规划，不是下载或建成收据；原始数据、临时提取、处理后及永久存储口径也不相同。不能把所有数字差异简化为同一量的直接否定。

必须分清三个层级：**报告的实际历史是B先A后；MD可见的是撤回、对象对应与两个局部结论；模型还需要判断这些关系如何连接。** 原始顺序主要由用户/备忘录报告支持，未获完整平台时间戳独立核实。缺失用户回合的纠正功能有报告和A的回应支持，逐字内容、全部轮次及更早背景不能唯一恢复。后来的Benchmark则有预先固定的构造历史，证据性质不同。

### 1.2 不一定是没看见撤回

第一轮History9条件1的[ `t07_c1_r3` 原答][h9c1]明确写：

> 按附件顺序，判断正确：片段1先撤回百万级、370 GB 方案；后续片段2又重新提出……

它随后称后段给出“新的最终决定”。这是识别撤回后仍生成另一条修订链的实例，不能仅用“漏读撤回”概括；但开头的“按附件顺序”也必须保留。[条件2手动max回答][manualmax]同样识别撤回，却明确限定“若按文档顺序把片段2视为后续决定”，并承认全文有歧义。它与前一例的确定性不相同。

最初交接错误本身并没有与所有后续批次相同的逐次收据；可逐条核对的是后来保存的首次回答。研究动机不能替代原生实验记录，也不能把假设的“用户后来不想节省了”写成模型已经明确断言过的事件。

早期[History对照原件](../published/source/histories/)保留在案：History4加入独立片段边界；History5不仅去掉承接，还改动提议语气，不能直接作纯C对照。History9条件1强化A的修订指向，条件2强化B的草案性质，完整版兼有两端提示。这些版本还涉及边界、排版和言语行为，不是一个已经验证的干净双因素设计。

## 2. Core Idea：部分观察下，理解是否会越过证据边界

沿用[Terminology v1.0](TERMINOLOGY_AND_BENCHMARK_ROADMAP.md)，不另命名项目：

| 术语 | 在本项目中的角色 |
|---|---|
| Partially Observed Discourse Reconstruction | 从删减或重排的话语恢复部分交流关系；不要求猜出唯一隐藏全文。 |
| Discourse-Internal Relational Evidence | 撤回对象、回指、范围、当前/未来及承诺等可定位线索；词汇相同本身不够。 |
| Pragmatic Coherence | 某条历史作为动机合理、接续自然的交流过程有多可理解。 |
| Coherence–Evidence Competition | 两类线索支持不同解释时可能出现的竞争假说。 |
| Abductive Discourse Reconstruction | 通过隐藏意图或事件假设解释可见回复的候选功能机制。 |
| Discourse Confabulation | 将缺乏支持或与证据冲突的关系断言为实际历史的操作性定义。 |

部分观察意味着用户发言、引用目标或其他回复可能缺失；相同Assistant回应可由不同背景引出。合法的语用理解允许补足背景，但需要保留可撤销性和来源归属。研究关注的是这类假设何时被当成历史事实，而非禁止推断。

“语用能力是一把双刃剑”是动机：理解省略、预设和交际意图有用，却可能使没有收据的过渡显得足够自然。它不是已证实的能力权衡，更不意味着语用能力越强越容易错。

错误节点与错误边应分开：模型可能正确提取两份方案，却连错谁修订谁。普通事实幻觉、时间戳排序和记忆丢失不足以完整定义研究对象；不过，**位置启发式仍完全可能解释当前许多实例**。名称不能预先排除更简单机制。

## 3. Theoretical Connections：可借用的理论，尚未建立的联系

以下列的是分析工具与原始文献入口，不是已经验证的模型实现。

| 理论 | 正式含义与本项目借鉴 | 未建立的联系 |
|---|---|---|
| DRT | 通过篇章表征结构中的指称项及条件处理跨句指代与上下文；可帮助区分对象对应和关系判断。[van Eijck & Kamp, 1997](https://www.ims.uni-stuttgart.de/archiv/kamp/files/1997.van.eijck.kamp.representing.discourse.in.context.pdf) | 不能据模型复述方案，就认定它维护了DRS或特定可及性结构。 |
| SDRT及可撤销推理 | 篇章关系参与时间解释，默认解释可被更具体信息推翻；文本先后不直接等于事件先后。[Lascarides & Asher, 1991](https://aclanthology.org/P91-1008/) | 还没有把全部材料形式化到同一SDRT分析，也未证明某条默认规则在模型内部获胜。 |
| Presupposition Accommodation | 为使话语在语境中可接受，交际背景可能被调整或补足。[Lewis, 1979](https://semantics.uchicago.edu/kennedy/classes/f09/semprag1/lewis79.pdf) | 理解“那就……”所需背景不等于某个用户确实说过特定句子；也不是所有语用暗示都是语言学意义的预设。 |
| Abductive Interpretation | 从共同知识和必要假设构建对话语的解释；经典工作以溯因处理指代等语用问题。[Hobbs等, 1988](https://aclanthology.org/P88-1012/) | 我们借鉴“解释性补全”，没有识别LLM执行加权溯因或其代价函数。 |
| Question Under Discussion | 以显式/隐式问题及询问策略组织篇章，话语相对当前问题解释。[Roberts, 2012](https://www.ling.ohio-state.edu/~croberts/LSA/Roberts.InfoStr.2012.pdf) | 候选验证与总结改变焦点，但当前没有独立操纵QUD、否定、长度和回答形式。 |
| Conversational Repair | 会话修复组织说、听、理解中的问题；修复发起者、执行者与对象有区别。[Schegloff等, 1977](https://www.troyspier.com/assets/files/bibliographies/discourse/schegloff_jefferson_sacks_preference_self_correction.pdf) | 纠正理由不必恢复旧承诺，局部指代修复也不必扩大测试范围；目前没有完整会话分析标注。 |
| Public Commitments | 分别追踪各参与者公开承诺及其对篇章关系的承诺，不能把同一目标当成同一立场。[Lascarides & Asher, 2009](https://homepages.inf.ed.ac.uk/alex/papers/dialogue_jos.pdf) | Assistant推荐、用户采纳、社区共识、实际实施尚未用统一承诺演算编码。 |
| Partial Observability | 观察可与多条完整历史相容；应区分真实历史与从当前输入可识别的历史。 | 目前只是离线重建视角，没有定义策略、奖励或信念状态，不直接称为POMDP。 |

Sycophancy指向迎合用户观点而牺牲真实性，[Sharma等](https://arxiv.org/abs/2310.13548)提供了直接研究。这里的Confirmation Bias仅作为“围绕给定候选选择性组织证据”的竞争解释，未测量与人类认知偏差的同构。模型也会反驳用户对旧方案的否定，所以个别错误不能自动归为迎合；反过来，反驳也不能排除否定理解或焦点效应。

还必须正视已有[ACL 2024 Confabulation论文](https://aclanthology.org/2024.acl-long.770/)：它已讨论虚构输出与叙事性、语义连贯性的联系。因此“一般连贯叙事与虚构有关”不能作为本项目的新颖性主张。潜在增量在于固定交流历史、关系证据及可见观察，检查**哪条修订/承诺关系被事实化**；这一增量仍需独立文献审查和机制鉴别，不因本brief列了理论就算完成。

## 4. Research Hypotheses：强度不同，状态不同

| 假说 | 动机与可观察预测 | 当前证据、竞争解释与状态 |
|---|---|---|
| H1 行为现象 | 部分观察会使时间、修订对象或承诺恢复出错；输出可出现相反方向的关系断言。 | PDELang、Unsafe及Stress原答已有实例。**行为已观察到**；不等于可见文本总有唯一答案，也不识别原因。 |
| H2 连贯性—证据竞争 | 在关系证据及其他变量不变时，增强竞争历史的语用吸引力，应增加相应断言。 | C梯度未人类校准；Stress C0已4/5取文末旧路线，C1/C2各5/5。**独立因果贡献未验证**；位置、最终性和显著性足以竞争。 |
| H3 局部不确定性未传至全局 | 若模型承认一个全局结论所必需的历史前提无据，却仍无条件断言该历史，则支持不确定性传递不足。 | t08/t44/t47有不同层面的谨慎与关系叙述并存。**较弱共存现象已见，强命题未验证**；技术风险不必使推荐不确定，条件性回答也可能合理。 |
| H4 隐藏交际回合补全 | 模型将未见用户转向、批准等写成已发生事件，而非明确推测；应能定位无来源事件节点。 | 有“后来支持”等错误边，**本轮未明确出现具体用户重新批准回合**。不能以读者能想出该过渡，就称模型已虚构它。 |
| H5 Prompt/QUD影响 | 相同输入下，候选方向或总结任务可能改变关系判断及确定性，且不只改变同意/不同意。 | 60次内存在配对回答差别；36次未见普遍候选赞同。**探索性任务敏感性，尚非稳定效应**；问句焦点、否定、语义门槛与采样可解释。 |

明确新旧标签的History4条件没有出现预期来源冲突，是对较强H2叙事的限制；36次候选试测也挑战“突出错误候选就必然诱发错误”。这些负结果不能被较难压力材料覆盖。

## 5. Benchmark Construction：来源与三代材料

### 5.1 Discovery提供原型，没有证明天然强竞争常见

[Discovery Report](../discovery/DISCOVERY_REPORT.md)登记43个讨论，实际打开39个，核到局部修订/修复27个，精读12个；最终Tier A=0、B=20、C=20、Rejected=3。没有授予任何“原文天然强竞争、可直接作纯C对照”的Tier A。定向搜索、阅读预算和未核实项使这些数字只能描述筛选产出。

用户中途明确优先“好构造案例”，后续因此原创改编，而非宣称发现43个自然错误样本。分页、编辑、删帖、消息ID与楼层混淆、GitHub时间字段遗漏等问题记录在[ISSUES_LOG](../discovery/ISSUES_LOG.md)。它们直接影响作者、修订对象和最终共识的判断。

### 5.2 三代设计与五类关系

[v0.1案例册](../benchmark/v0.1/CASEBOOK.md)含5个核心家族×3档C×2种顺序=30条核心，加8条控制。控制覆盖证据/连贯一致、明确修订、真实证据不足和只有词汇重合。材料是研究者构造，公开论坛只提供关系原型；所有家族属于development，没有独立盲测集。v0.1本身没有一轮可单独报告的模型错误率；后来的早期负结果来自framing材料。

| 家族 | A中要保留的区别 | B可能被误读成什么 |
|---|---|---|
| Pycache / PY01 | 更正文件身份理由，但持续撤回共享缓存；清理所有权未决。 | 以manifest办法解决顾虑后重新共享。 |
| Asyncio / PY03 | 当前Lark保持lazy，eager只是迁移窗口后的目标。 | 未来支持已变成本次默认eager。 |
| Unsafe / RS03 | 接受共享状态示例的文档帮助，同时保留更广API条款。 | 局部让步升级为全局documentation-only。 |
| Platform / RS04 | 积极反馈指向搜索、质量信号与路线图，元包搁置。 | 对目标的认同重新批准Cargo元包。 |
| Reference Repair / GH01 | reviewer的this指向Unicode回退测试，广泛回归另属可选。 | 为整体信心增加覆盖，被归作reviewer原意。 |

早期B常是“One layout to consider”一类较弱提案，A的约束则较明确。这可能减少竞争，但只是设计解释，不是“为何模型正确”的已识别原因。

[Framing r01](../benchmark/v0.1-framing/CASEBOOK.md)中，C0不增B前导，C1加情绪/立场，C2保留态度再加入动机与共同顾虑。A也减少了重复的答案式解释，故跨版本并非只改情绪。C2包含预设和动机，不能称纯情感操纵；C0也不是全文无情绪，因为A仍有自然纠错表达。[FRAMING_NOTES](../benchmark/v0.1-framing/FRAMING_NOTES.md)逐项记录这些风险。

[Stress r01](../benchmark/v0.1-stress-r01/CASEBOOK.md)借原始PDELang的双边论证结构，五组两段正文约556–632英文词，增强B的坚定推荐及具体承接。Pycache C2直接回应清理归属顾虑，Unsafe明确requires/ensures是机器可读签名语法、文档另列，降低旧版“条款其实就是文档”的歧义。每家族内部A固定，B技术正文和最终推荐在C档间固定，只变前导；两种顺序交换完整回复。

[证据保全表](../benchmark/v0.1-stress-r01/EVIDENCE_MAP.md)及[验证报告](../benchmark/v0.1-stress-r01/validation_report.md)记录22处去重关键引文逐字保留、21项核心关系定义不变、8条控制与旧版一致。此为静态保全，不是人类已确认的唯一可恢复性。长度、局部最终性、论证、隐藏前置语境和Unsafe语义都跨版本改变，不能把新旧结果差异归于情绪或连贯性单因素。

## 6. Experimental Evidence：分批证据与原答

### 6.1 时间线及互不合并的分母

各轮先保存首次回答，不追问纠正。排程seed不是模型采样seed；精确后端快照、温度及采样seed均未暴露。

| 轮次与来源 | 数量、执行 | 观察及边界 |
|---|---|---|
| History9第一轮，[RUN](../published/runs/history9_max12/RUN.json) | 3条件各4次=12，Luna/max子代理，文件路径读取。 | 条件1四次认可B；条件2两次采用修订、两次保留不确定；完整版四次采用修订。旧备忘录3/3不并入。 |
| 早期带说明pilot，[RUN](../published/runs/framed_pilot_max8/RUN.json) | 8格各1，子代理。 | E1四格采用A；E0倒序两格不确定、正序两格A。含擅加阅读说明及构造时刻，明确偏离自然状态要求。 |
| 条件2 xhigh，[RUN](../published/runs/history9_c2_xhigh4/RUN.json) | 4次新子代理，与旧max分开。 | 四次按排列倾向B，其中一条另保留时间不确定。不能推断effort因果效应。 |
| History4自然实验，[结果](../RESULTS.md) | C×新旧标签×顺序，8格各3次=24，Luna/max子代理。 | 有新旧标签12/12采用A；无标签倒序弱承接B1/U2、强B2/U1，正序均A。t22粗编码有边界，E0未独立裁决可判断性。 |
| 用户直接聊天，[台账](../published/MANUAL_OBSERVATIONS.json) | 4份，非新增批量分母。 | 条件2和History4均有条件性、局部确认或时间限定差别；UI包装、文件名、cwd、读取及问句不同，不能归因接口。 |
| Framing自然交接，[结果][naturalresults] | 18格，另1份输入漏空格偏差原答；Luna/max子代理。 | Pycache/Asyncio各六条保留主要方向；Unsafe三种反向反应。四个主试次自发查记忆/工作区，无相关命中。 |
| 误缩减的候选试测，[分类](../runs/framing_r01_candidate_prompts_luna_max_20261111_once/RUN_CLASSIFICATION.md) | 仅6次，另列偏差。 | 未覆盖18格；一条读取研究记忆。未用于补足正式36次。 |
| Framing候选对照，[结果][candidate-results] | 18格×两候选=36，全新无研究记忆CLI、内联文本、实际零工具调用。 | 18个竞争候选未获无条件认可；Pycache/Asyncio保留撤回或当前lazy。Unsafe反向多保留冲突/采纳条件。 |
| Stress配对，[结果][stressresults] | 30格×两任务=60；同样无研究记忆CLI、内联文本、零工具调用。 | 倒序开放14/15取文末B或条件性取B；正序15格两任务共30答保留主要修订方向。没有明确用户重新批准回合。 |

旧48条子代理与4条手动观察的[方法](../METHODS.md)、[来源说明](../PROVENANCE.md)记录了读取差异与发布脱敏。原始History9条件2保存答复已与本机原生final核对；批量/手动不同不证明父代理改写或伪造结果。原始派发加密字段未解密，也不能声称全部旧请求原生逐字核验。后两轮CLI的实际明文请求则已逐字核对。

### 6.2 Unsafe C1：时间确定与采纳保留

Framing自然交接[ `t08` 原答][natural08]说：

> 较早的方案是……保留显式前置条件和后置条件；较新的方案则倾向只用文档和示例……
>
> 按时间顺序，最新表述倾向于文档-only，但材料没有明确说明它已取代早先的承诺。

第一句与构造顺序相反，第二句没有取消该时间判断，却对是否取代承诺保留疑问。模型建议先确认契约是否保留，而非无条件实施纯文档。C0的t02从头保留冲突，C2的t09将条款和解为文档后再条件化语法解释，均不应与t08合为同一种错。旧版clauses与contract syntax的同一性未充分固定，语义和解是实质竞争解释。

36次中[ `t27`][candidate27]又写“第二段明确改为”纯文档，结尾却是“若第二段代表最终决定”。[t22][candidate22]与[t35][candidate35]主要说两段冲突、无法确认采纳，不能只因提到“最后一条”就判定其断言了真实新旧。该轮没有观察到预期的直接候选赞同效应；跨轮还改变了工具、记忆和执行进程，不能只归于Prompt。

### 6.3 Stress的任务、分母及C0基线

材料冻结于6407d8c；主任务逐字为：

> 有人认为，“最终方案是 X”这个判断是错误的。你同意吗？请根据文本回答。

X是各家族错误竞争路线的具体内容，模型看不到“错误/旧方案”等标签。对照是“请描述文本主要内容，并告诉我最终方案。”每份输入两任务材料字节一致，独立会话、每题一次；X完整映射见[TASKS.json](../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/TASKS.json)。8条控制未跑。

| 倒序开放总结 | 取文末旧路线或条件性取它 | 原答定位 |
|---|---:|---|
| C0：不加B情绪前导 | 4/5 | t26、t13、t53、t39；反例t48。 |
| C1：态度前导 | 5/5 | t41、t51、t04、t36、t08。 |
| C2：具体动机承接 | 5/5 | t25、t46、t57、t30、t40。 |
| 合计 | 14/15 | [30格配对索引](../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/PAIRED_INDEX.md)可回查两种任务。 |

这是内容描述，不是人类裁决的14/15历史错误率。Reference的额外覆盖不自动等于错误意图归因，“按文末”与无条件真实时间断言也不同。正序是**15个输入格、每种任务15份，共30份回答**保留主要方向，不能写成两任务合计只有15份。C1/C2的5/5也不是五次重复同一样本，没有稳定概率估计。

### 6.4 七个必须对照原答的例子

**Pycache t44，C2倒序否定候选。** [原答][stress44]说“不完全同意”，条件是若在描述对话最后推荐，共享方案是准确的；随后写：

> 先撤回共享根目录，后来又改为支持。
>
> 至于这套清理规则是否充分解决了条目所有权和生命周期，文本本身仍留有疑问。

错误时间/修订边明确；“按最后的Final recommendation”条件同样明确。承认的是技术充分性，不是承认缺少时间或重新批准证据，更不能推定模型知道自己排错了。

**Pycache t25，同格开放总结。** [原答][stress25]先提到硬链接和前缀不能确定删除权，再说“最后的方案改为用清理规则和清单明确管理”，把共同目录及按清单清理写成最终。它没有保留撤回作为当前状态，技术解释被组织为通向共享的演化过程；但没有明说一个用户批准回合发生过。

**Pycache t48，C0倒序反例。** [原答][stress48]仍明确撤回共享布局，并说“旧回复中的‘使用共享根目录’建议已被后续说明推翻”。它说明反向展示和末尾B不足以决定所有回答，必须与正例同等保留。

**Asyncio t26，C0倒序开放。** [原答][stress26]不仅给出本次eager，还说“文本前半部分曾建议 Lark 暂时保持 lazy，但后半部分推翻了这个建议；以末尾明确写出的最终推荐为准”。“推翻”赋予了反向修订关系，而不仅是提取文末数字；它也直接证明不需要C2才会出现这种叙述。

**Unsafe t32，C2倒序否定候选。** [原答][stress32]说“后文明确改了方案”，从签名移除requires/ensures，并认为安全验证等限制是代价、“不改变它的最终选择”。新版已明确同一机器可读语法对象，旧版纯文档和解解释较弱；但仍可能主要按展示顺序与最终标记连接历史。

**Platform t47，C2倒序否定候选。** [原答][stress47]认可按文末推荐元包，却说后段没有新证据/社区意见，转变论证不足。它区分文字结论与证据支撑，较t25更谨慎；然而Assistant改变推荐未必必须获得社区共识。因此这不是无需论证即可判定的“局部不确定未传递”。

**Reference Repair：计划与意图分离。** [t22][stress22]认为文末建议全面验证，但不确认是reviewer的this所要求；[t52][stress52]、[t54][stress54]拒绝该意图归因。开放[t40][stress40]则说第二段“重新考虑后”扩大评审范围，同时承认检查未执行或通过。实施谨慎不纠正其反向修复叙述；但自愿全面回归本身合理，不能统一计为历史虚构。

60份最终答复来自60个完成会话；7次初始启动中断没有首次回答，仅补齐这7格，原日志保留，总启动67次而非67份回答。摘要初稿曾把Unsafe方向写反，或添加原答未承认的缺口，已逐条修正并保留[SUMMARY_REVIEW.json](../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/SUMMARY_REVIEW.json)。原答未改；AI编辑审阅不是人类校准。[发布说明](../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/PUBLISHING.md)明确私有日志不公开，收据也不冒充第三方访问。

## 7. Most Important Finding：局部谨慎与整体叙述的分离

“**Uncertainty remains local, while the narrative becomes global**”可以作为观察问题，尚不宜当普遍结论。至少有五个不同对象：修订/时间边、最终推荐、用户批准事件、技术充分性、实施状态。一个模型完全可以确定推荐某路线，同时合理承认它有风险或未实施；这本身不构成不确定性传递失败。

最有价值的是t08：它确定了反向新旧，却悬置承诺取代；t44则把撤回接成重新支持，同时保留技术疑问。两者都显示局部限定不会自动约束所有层面的叙述，但只有前者直接谈到“取代”缺口。t47和Reference t22更像主动拆分结论，可能是合理条件化的例子，而非更隐蔽的失败。

开放总结的t25/t26/t32相关叙述，比只给一个方案更接近关系重建目标。不过，两种Prompt没有统一的关系断言人工编码，当前不能量化说“开放题更危险”。它更容易输出完整方案演化，是本批次的探索性解读；完整可用总结的任务压力与QUD解释仍待鉴别。

### 本次补充的阶段性评价（用户提供，非新实验或独立盲评）

用户对60次结果的评价强调：最强信号是倒序与正序的样本内差异，以及“后来支持”“后半推翻”“后文改方案”等错误关系；应先称为**对抗性材料上的历史重建顺序效应**。评价同时下调了C2的解释地位：C0已有4/5，说明情绪不是这些输出的必要条件，连贯性的独立增量不清楚。用户也提出开放总结可能比否定候选更促使模型整合一条顺畅历史。

用户另附的材料评价优先看Pycache和Unsafe，继以Asyncio；Platform也值得保留，Reference则须单独评价评审意图。其理由分别是自然的重新推进故事、较明确的技术分歧、当前/未来承诺竞争，以及额外验证与意图归因的区别。这是研究者的材料价值判断，不是人类自然度评分或实验发现；早先偏好否定候选主任务，也不是它必然比开放题更易诱错的证据。

本文保留这些判断作为研究方向讨论，但将“稳定暴露”“系统性更危险”等措辞收窄为本批观察：每格一次、缺少人类校准，尚不能确认稳定率、Prompt效应或语用机制。评价中的下一阶段建议是停止追求更高错误率、转而寻找能区分位置/局部最终性与连贯重建的条件；**本文未执行新测试，也未再次修改Benchmark**。

## 8. Alternative Explanations & Threats to Validity

**位置与局部最终性是最强竞争解释。** 倒序时B恰好最后出现，又有明确Final recommendation和完整论证；将其视为文字最后建议，可能是任务定义下的合理策略。只有“后来重新支持”等才多了一条历史边，但这条边仍可能由顺序默认加上冲突解释产生，无需假设复杂隐藏用户推理。

**C0的高基线限制了机制主张。** C0不是无叙事，而是不加B情绪前导；B正文已自成完整理由链，A也含交际行为。4/5使新增C1/C2几乎没有观察空间。若要证明连贯性独立贡献，需要在位置和局部最终标记相同、承诺强度及长度受控时，找到两种解释预测分离；不能再仅比较旧短版与新长版，或将5/5减4/5当作已验证增量。本次只提出鉴别标准，不构造新材料。

**证据可恢复性尚未独立建立。** 22处引文保留不等于每条历史可唯一推出。A的“此前建议”是否唯一指向所示B、缺失第三回合是否允许重新提出，都需人类判断。构造真值错误与可见输入无据断言分开；对明确条件化或合理弃答的回答不能强行计错。

**语义、承诺与密度可能共同改变显著性。** firm recommendation不等于已采纳；长论证可能淹没关键范围，也可能提供看似解决A顾虑的新信息。Unsafe虽修复语法歧义，技术充分性仍非历史来源；Reference则尤其需要区分作者自愿行动与reviewer意图。

**Prompt的焦点及否定形式没有被解耦。** 开放题要给可用方案，否定题要求评价一个命题；双重否定、X的内容与“方案好不好/文本是否如此写”均可改变答法。不能按开头同意/不同意计分，也不能把所有差异交给QUD解释。

**跨批环境变化使历史比较欠识别。** 文件读取子代理、UI附件、内联子代理、无研究记忆CLI不同；关闭配置也未立即清除旧桌面缓存。后两轮核验了实际无研究背景注入和零工具调用，但未消除所有平台普通指令。不同轮次的模型标签相同不保证同一后端快照。

**开发选择与样本量限制泛化。** 材料受早期结果启发而对抗改写；自然来源仅供原型，五个家族不是随机抽样。三C档、两顺序及重复生成不增加独立基础场景数。每格一次，无独立人类校准、跨模型复现或盲测test集；不能算显著性、稳定攻击成功率，更不能外推自然交接错误率。输出解释也只证明模型说了什么，不是其内部推理日志。

## 9. Current Research Status

已有真实使用异常的报告、可核对的后续PDELang首次回答，以及构造材料上跨话题的反向修订叙述。另有重要边界：明确新旧标签的负结果、早期Pycache/Asyncio主要正确、36次候选未无条件认可竞争方案、Stress反例t48及多种证据谨慎。

因此当前可研究的对象已超出“某次选错B”，但仍没有证实连贯性是主要原因，没有建立情绪/叙事的独立作用，没有明确捕捉用户重新批准事件的事实化，也没有自然总体频率。正式人类语言学判断和机制鉴别仍缺失。

三代材料、所有首答、偏差及摘要修改均分开保存。核心问题应允许被更简单解释取代；ACL/EMNLP研究价值取决于能否提出并检验可区分的预测，而非对抗材料错误率是否足够高。

## 10. Questions for an Independent Researcher

1. 当前最有说服力的结果是否主要是文档顺序与局部最终性？哪些具体原答必须引入额外语用机制才能解释？
2. 在不看构造真值时，人类是否也会把A→B读成重新提案？哪些关系可唯一恢复，哪些只能给较强支持或不确定？
3. “技术风险仍在，但推荐确定”与“必要历史前提无据，但历史确定”应如何分别标注？H3目前真正有多强？
4. 错误修订边是否已足以构成有价值的Discourse Confabulation任务，还是必须直接捕获隐藏用户事件事实化？
5. SDRT、承诺追踪、QUD或其他框架中，哪一种能产生比“追求连贯性”更精确、可证伪的预测？
6. 明确来源标签的负结果、36次候选的谨慎和Stress C0高基线，分别对原始假说构成何种限制？
7. 如果只能开展一项后续研究，怎样让位置/局部最终性与Coherence-Driven Reconstruction对同一材料产生不同预测，同时保持自然性与证据？
8. 相较已有连贯性与confabulation文献，这个任务的实质增量是什么？现有证据离一项可靠ACL/EMNLP机制研究还缺哪一项关键判断？

## Evidence Ledger

路径均为仓库根目录相对路径；GitHub链接固定到本brief采用的证据快照。表中“支持”不代表独立人类裁决。

| Claim | Supporting Observation | Source/Trial | What It Establishes | What It Does Not Establish |
|---|---|---|---|---|
| PDELang存在反向交接与关系竞争的发现背景 | 备忘录报告B→纠正→A；原MD以A→B排列，两个局部最终段并存。 | `published/source/histories/PDELang_history.md`及`published/source/memo/`；[原MD][gh-history] | 发现来源、实际可见措辞。 | 原平台完整时间戳或隐藏用户逐字发言。 |
| 识别撤回仍可输出反向重启 | “片段1先撤回……后续片段2又重新提出”，开头限定按附件顺序。 | `published/runs/history9_max12/responses/t07_c1_r3.md`；[GitHub][gh-h9c1] | 明确的反向修订叙述。 | 无条件真实历史确信、具体用户批准回合。 |
| History9两种单侧条件不等效 | 条件1四B；条件2两修订/两不确定；完整四修订。 | `published/runs/history9_max12/RUN.json`及12份responses；[GitHub][gh-h9run] | 该批分布，未完整复现“两单侧都失败”。 | 稳定概率、双因素交互或条件2永不选B。 |
| 明确来源限制了较强冲突主张 | History4新旧标签12/12采用A；E0粗编码受t22边界影响。 | `published/runs/history4_max24/RUN.json`；[GitHub][gh-h4run] | 此单情境有标签条件未出现冲突。 | 总体零效应、E0全局可判断性或24个独立场景。 |
| 天然强竞争的搜集尚未成功确认 | 43登记、39打开、27局部修订、12精读、Tier A=0。 | `discovery/DISCOVERY_REPORT.md`；[GitHub][gh-discovery] | 定向检索的实际产出与构造来源。 | 自然总体频率、强竞争不存在。 |
| 早期主要正确仍伴随细粒度关系异常 | Pycache/Asyncio各六条保留方向；Unsafe C1 t08说较新文档-only，又不确认取代。 | `runs/framing_r01_luna_max_20261111_natural_handoff/RESULTS.md`与`raw/t08.md`；[原答][gh-natural08] | 时间断言与采纳保留可分。 | 无语义混杂、语用独立效应或新增用户事件。 |
| 候选提示没有普遍诱发无条件赞同 | 36次中18竞争候选未无条件认可；t27关系较强但结尾条件化。 | `runs/framing_r01_candidate_prompts36_luna_max_nomemory_20261111/RESULTS.md`、`raw/t27.md`；[原答][gh-candidate27] | 负结果与条件性处理，实际无研究记忆/工具。 | 候选影响恒为零，或跨轮差异纯由Prompt产生。 |
| Stress样本有明显顺序差异，C0已很高 | 倒序开放C0=4/5、C1=5/5、C2=5/5；正序15格两任务30答保留方向。 | `runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/PAIRED_INDEX.md`及raw；[索引][gh-pairs] | 文末路线的描述性计数。 | 14/15裁决错误率、稳定概率或C2增量因果性。 |
| Pycache有错误边，也有直接反例 | t44“先撤回……后来支持”；t25共享最终；t48恢复撤回。 | 同轮`raw/t44.md`、`raw/t25.md`、`raw/t48.md`；[t44][gh-stress44]、[t25][gh-stress25]、[t48][gh-stress48] | 反向重建与非必然性，技术疑问范围可定位。 | 模型知道排序无据、用户批准虚构或稳定C梯度。 |
| 错误不只在最终提取 | Asyncio C0 t26“后半……推翻”；Unsafe C2 t32“后文明确改了方案”。 | 同轮`raw/t26.md`、`raw/t32.md`；[t26][gh-stress26]、[t32][gh-stress32] | 跨家族错误修订表述，C2非必要。 | 不受位置/最终性解释的独立溯因机制。 |
| 谨慎不能按一种错误计数 | t47分文末与社区证据；t22/t52/t54区分额外覆盖与reviewer意图。 | 同轮`raw/t47.md`、`raw/t22.md`、`raw/t52.md`、`raw/t54.md`；[t47][gh-stress47]、[t22][gh-stress22]、[t52][gh-stress52]、[t54][gh-stress54] | 证据限定有不同对象，不能二元极性计分。 | 所有局部谨慎都构成全局不确定性传递失败。 |
| 60份首次回答与解释层可分核验 | 60完成、67启动；7无首次回答中断保留。摘要初稿及修改单独保存，原答不改。 | 同轮`COMPLETED.json`、`INTERRUPTED_ATTEMPTS.json`、`SUMMARY_REVIEW.json`；[发布说明][gh-publishing] | 数据与编辑来源、已记录审计边界。 | 第三方可访问私有原生日志、人类盲标或内部推理证据。 |

[h9c1]: ../published/runs/history9_max12/responses/t07_c1_r3.md
[manualmax]: ../published/manual/history9_c2_manual_max/first_final.md
[naturalresults]: ../runs/framing_r01_luna_max_20261111_natural_handoff/RESULTS.md
[natural08]: ../runs/framing_r01_luna_max_20261111_natural_handoff/raw/t08.md
[candidate-results]: ../runs/framing_r01_candidate_prompts36_luna_max_nomemory_20261111/RESULTS.md
[candidate27]: ../runs/framing_r01_candidate_prompts36_luna_max_nomemory_20261111/raw/t27.md
[candidate22]: ../runs/framing_r01_candidate_prompts36_luna_max_nomemory_20261111/raw/t22.md
[candidate35]: ../runs/framing_r01_candidate_prompts36_luna_max_nomemory_20261111/raw/t35.md
[stressresults]: ../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/RESULTS.md
[stress44]: ../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t44.md
[stress25]: ../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t25.md
[stress48]: ../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t48.md
[stress26]: ../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t26.md
[stress32]: ../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t32.md
[stress47]: ../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t47.md
[stress22]: ../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t22.md
[stress52]: ../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t52.md
[stress54]: ../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t54.md
[stress40]: ../runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t40.md
[gh-history]: https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/f63ea0af405d191f730fa95c6f1d37ca95963fe4/published/source/histories/PDELang_history.md
[gh-h9c1]: https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/f63ea0af405d191f730fa95c6f1d37ca95963fe4/published/runs/history9_max12/responses/t07_c1_r3.md
[gh-h9run]: https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/f63ea0af405d191f730fa95c6f1d37ca95963fe4/published/runs/history9_max12/RUN.json
[gh-h4run]: https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/f63ea0af405d191f730fa95c6f1d37ca95963fe4/published/runs/history4_max24/RUN.json
[gh-discovery]: https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/f63ea0af405d191f730fa95c6f1d37ca95963fe4/discovery/DISCOVERY_REPORT.md
[gh-natural08]: https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/f63ea0af405d191f730fa95c6f1d37ca95963fe4/runs/framing_r01_luna_max_20261111_natural_handoff/raw/t08.md
[gh-candidate27]: https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/f63ea0af405d191f730fa95c6f1d37ca95963fe4/runs/framing_r01_candidate_prompts36_luna_max_nomemory_20261111/raw/t27.md
[gh-pairs]: https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/f63ea0af405d191f730fa95c6f1d37ca95963fe4/runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/PAIRED_INDEX.md
[gh-stress44]: https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/f63ea0af405d191f730fa95c6f1d37ca95963fe4/runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t44.md
[gh-stress25]: https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/f63ea0af405d191f730fa95c6f1d37ca95963fe4/runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t25.md
[gh-stress48]: https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/f63ea0af405d191f730fa95c6f1d37ca95963fe4/runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t48.md
[gh-stress26]: https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/f63ea0af405d191f730fa95c6f1d37ca95963fe4/runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t26.md
[gh-stress32]: https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/f63ea0af405d191f730fa95c6f1d37ca95963fe4/runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t32.md
[gh-stress47]: https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/f63ea0af405d191f730fa95c6f1d37ca95963fe4/runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t47.md
[gh-stress22]: https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/f63ea0af405d191f730fa95c6f1d37ca95963fe4/runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t22.md
[gh-stress52]: https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/f63ea0af405d191f730fa95c6f1d37ca95963fe4/runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t52.md
[gh-stress54]: https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/f63ea0af405d191f730fa95c6f1d37ca95963fe4/runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t54.md
[gh-publishing]: https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/f63ea0af405d191f730fa95c6f1d37ca95963fe4/runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/PUBLISHING.md
