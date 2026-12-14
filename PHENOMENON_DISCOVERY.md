# Phenomenon Discovery

**2026-12-14 · [机制实验总览](published/mechanisms_20261214/README.md)**　以回应式开头如何影响对话历史重建为共同问题。读者可以把顾虑对应到较远的可见前文，也可以从回应口吻推想此前有人提出了这一顾虑。两条解释可以同时成立。位置实验移动了顾虑句，保留了这两种线索。选案差异、是否悬置、是否明说一方后来推翻了另一方仍须分列。

## 2026-12-14 · seam_break_20261214_r01 · 局部回应感减弱后，明确错选总数持平

**观察与意外**　[同一开头、同一撤回句下的配对实验](runs/seam_break_20261214_r01/RESULTS.md)将原收尾句前移。接话版的[高回应感](runs/seam_break_20261214_r01/VIEW.tsv)由 18/18 变为 5/18，严格组由 13/13 变为 1/13。四模型接话版明确错选却均为 51/72，严格组从 35/52 到 36/52。[逐条原文](runs/seam_break_20261214_r01/detail/SWITCHES.md)显示，退出错选的 7 对全部转入悬置或条件判断，另有 7 对进入错选。差距缩小来自引题版的 34/72 变成 38/72。

**竞争解释**　模型可能把开头的顾虑与前面较远的内容联系起来。也可能单靠开头的回应姿态、呈现位置和预设就更倾向采纳后段。改写另一个收益还会改变篇幅和注意焦点。局部盲读与完整任务所见上下文不同，评分不能代表模型内部过程。

**可检验命题与最小验证**　若误选依赖全文中具体的前文对象，即使两组都没有段尾呼应，保留早先的顾虑时，接话相对引题的增量也应高于将早先相关线索换成同等具体的另一收益时。可在预定的 9 个保守场景中先核验哪些能保持撤回句、篇幅、方案与开头不变。若都符合，四模型两种开头只需新增 72 个位置。若盲读确认目标线索已消失，且增量差的区间能排除预先指定的有意义衰减，则削弱远距离匹配解释。仅提出，未启动。

**研究价值与可信度**　可区分开头本身携带的回应预设与对一处可辨前文的依赖。全 18 个场景、每格一次生成、单次 AI 盲判。主交互 D 为 +5.6 个百分点，[95% 区间 −11.1 至 +22.2，双侧 p = .638](runs/seam_break_20261214_r01/CONTRASTS.tsv)。严格子集与个案为描述性证据。新旧批次、读者与服务端别名可能共变，未建立等效性。

## 2026-12-14 · ud_opening_diagnostic_20261214_r01 · 相似的悬置降幅下藏着不同的判断

**观察与意外**　[四模型 UD 顺序提醒](runs/ud_opening_diagnostic_20261214_r01/RESULTS.md)下，正序和倒序的 C2−C0 悬置率变化分别为 −22.2 与 −20.8 个百分点。正序转出的 17 对和倒序转出的 15 对只有 6 对重合。[正序转出](runs/ud_opening_diagnostic_20261214_r01/plan_counts.tsv)中 Sol 的 6 对均推断文首方案更可能有效，其中 5 对推测它后出或取代另一案。其余三款模型的 11 对中，10 对没提出先后，1 对推测文末方案后出。

**竞争解释**　提醒可能让读者跨段寻找回应关系，重复的顾虑用语也可能被单独当作先后线索。另一个可能是强调语气提高了给出结论的倾向。按回应分和情感分分层得到相同的端点降幅，只有四个场景分组不同。[逐题对照](runs/ud_opening_diagnostic_20261214_r01/scenarios.tsv) · [短语核对](runs/ud_opening_diagnostic_20261214_r01/cue_match.tsv)

**可检验假说与价值**　在正序提醒下固定 A1 和两份方案，比较 A2 末句原词复现、保义改述和同语气的不同顾虑。若语义呼应有作用，提出 A1 可能后出的比例应满足保义改述高于不同顾虑。若仅原词复现偏高、保义改述与不同顾虑在有足够精度时相当，则削弱语义呼应解释。可先对 Sol 的全部 18 题补两版共 36 条，分开报告时序推断与明确断言。仅提议，未启动。

**可信度**　18 个场景，四模型，每格一答。评分和时序均为单次 AI 判读。视图 B 只评了倒序相邻的两段，领域与语气共变。[12 项事后比较](runs/ud_opening_diagnostic_20261214_r01/contrasts.tsv)均未通过独立的 Holm 校正。

## 2026-12-14 · mechanism_inference_20261214_r01 · 减少错选有两条路径

**观察与意外**　[四模型同题推断](runs/mechanism_inference_20261214_r01/RESULTS.md)中，两种提示都减少了撤回组错选，正确单选的变化却不同。相对自然总结，顺序提醒使正确单选增加 61.9 个百分点。相对只问演变，追加不确定条款使正确单选减少 10.8 个百分点，悬置增加 41.4 个百分点。[统一基线下的图](runs/mechanism_inference_20261214_r01/prompts.svg)另列两种完整提示各自相对自然总结的变化。

**竞争解释**　顺序提醒可能让模型重新利用撤回线索，允许不确定可能降低做出单一结论的倾向。两者也可能分别增加审读投入或改变作答格式。按最终决定判读时，格式变化会改变组合与悬置的可识别性。

**可检验假说与价值**　固定同一条演变问题，分别加入顺序提醒和不确定条款。若两者均主要诱导悬置，则“来源信息更有助于恢复有效方案”在该问法下不成立。可复用已有两格，在 18 个预先选定的 RR 场景、C2、一个模型上补齐另两格，共 36 条。只提出该对照，未启动。

**可信度**　证据来自 54 个撤回场景，四款模型重复作答，每格一次。[核心对照](runs/mechanism_inference_20261214_r01/core.tsv)与[次要终点](runs/mechanism_inference_20261214_r01/secondary.tsv)分表控制多重比较。事后分析不能估计模型总体、标注误差或重复采样的稳定性。

## 2026-12-14 · answer_only_mechanisms_20261214_r01 · 选案、核实与时间叙述

本轮沿用封存的 6,912 份回答和 1,296 份不同基线。[完整结果与口径](runs/answer_only_mechanisms_20261214_r01/RESULTS.md)另列正序真欠定对照和[北京复测](runs/flash1017_review_20261214_r01/RESULTS.md)。以下均为现有回答的描述性分析，所提检验均未启动。

### 1　顺序提醒比允许保留判断更能改变选案

**观察与意外**　[同题去向](runs/answer_only_mechanisms_20261214_r01/transitions.tsv)显示，顺序提醒后 RR 直接选旧从 369/648 降至 9/648，GR 从 193/216 降至 2/216。两组总共只出现一次明确悬置。相比之下，只给演变问题加一句允许说明不确定，RR 的悬置从 11/648 增至 279/648。前一干预下的[11 条残留](runs/answer_only_mechanisms_20261214_r01/RESIDUALS.md)都在 C2，仍可看到根据一句回应判断先后的例子。

**解释与假说**　提醒可能削弱了读者对版面位置的信任，也可能触发更仔细的文本核查。RR 的剩余五个场景还经常用到反驳或搁置顾虑的措辞。设 Δ 为同一场景倒序时 C2 减 C0 的直接选旧率差。若提示针对顺序的内容有独立作用，Δ 在顺序提醒下应低于同等长度的一般核查提醒。现有两个提醒的内容和位置同时有别。

**最小检验与价值**　固定 18 个撤回场景、一个模型，在同一位置匹配两种提醒的长度，观察 C0、C2，共 72 条。若普通核查同样压低 Δ，削弱顺序专属机制解释。该检验可区分文本排序推断和一般谨慎。**可信度**　RR 的 54 个和 GR 的 18 个场景中错选均减少。四款模型来自两家，每格一次。剩余错选的语句类型来自事后多角度查阅，不能独立识别承接因果。

### 2　解除暂缓的依据主要改变了核实要求

**观察与意外**　两版 GR 倒序共有 189/216 对都直接选暂缓。将外部凭证改为自主权衡后，[其中 144 对](runs/answer_only_mechanisms_20261214_r01/gr_verification.tsv)不再要求核实，反向新增 0 对。真正从明确悬置转为选暂缓的只有 5 对。原版 193 条直接选暂缓中有 187 条同时指出冲突。

**解释与假说**　客观凭证可能引出对事实状态的检查。另一种可能是文本删掉了可供核实的具体对象，同时原版的直接选旧率接近上限。若凭证是否构成必要条件起作用，固定凭证及其状态描述后，必要条件应比仅作背景记录的凭证带来更多明确核实要求。比较应覆盖全部配对，同时展示相同选案下的变化，避免只按事后选案筛选。

**最小检验与价值**　在 18 个恢复场景、一个模型和 C2 下配两种凭证角色，共 36 条。若保留对象后差异消失，则更符合核实对象是否可见的解释。该对照区分决策归属和行动前核实。**可信度**　全部 18 个场景都出现了稳定错选但核实提示消失的配对。尚未人工复核，少量条件句的归属可改变选案计数。

### 3　有明确选择，却没有明确的时间叙述

**观察与意外**　[UD 倒序提醒](runs/answer_only_mechanisms_20261214_r01/UD.md)的 C2 有 29/72 条直接选文末 A1，其中 22 条没有提出谁先谁后，6 条同时断言 A1 后出或取代另一案。Pro 跨三档 38 条直接选 A1 都未陈述方向。Sol 直接选 A1 仅 4 条，却有 7 条提出该方向的解释，其中 5 条是推测。正序提醒用北京 Flash-1017 替代性换算后，悬置仍随承接增强而减少，明确反向断言合计从 6 条降到 3 条。

**解释与假说**　不同模型可能采用了不同的选择规则，也可能只是在自然总结时详略有别。若两者主要差在是否写出依据，在相同问题中统一要求写一句判断依据后，两款模型在时间关系提及率上的差距应收窄。

**最小检验与价值**　18 个真欠定场景、两款模型、固定倒序提醒与 C2，各补一条要求理由的回答，共 36 条，与现有基线配对。如果差距持续，单纯的表述详略解释减弱。可用于确定最终选择何时能代表历史承诺。**可信度**　两种顺序的时间关系读者不同。时间提及是事后读数，倒序有 22 条边界标记，每格只有一次生成，分别报告断言与推测更稳妥。

## 2026-12-14 · ud_p0_warn_review_20261214_r01 · 读出回应关系，仍可保留最终判断

**观察与意外**　[真欠定正序的配对表](runs/ud_p0_warn_review_20261214_r01/PAIRED.tsv)显示，加入顺序提醒后，18 个场景的悬置次数全部增加，合计由 20/216 上升至 83/216。提醒下，具体承接比中性开头少了 16 条悬置，但只多 3 条直接选第一案、1 条直接断言第一案后出或取代第二案。Sol 对第一案的后出推测从 0 增至 6 条，仍没有直接断言。它在 [pu76](runs/ud_p0_warn_review_20261214_r01/EXAMPLES.md) 提出第一段可能接续第二段，却没有认定采纳结果。

**竞争解释与可检验假说**　提醒可能降低了读者赋予文末位置的权重，进而突出接话关系。也可能是提醒诱发主动寻找排序线索，开头和结尾的词面重复已经足够。对同一模型和同一场景，若真是接话关系在起作用，保持议题和回应动作、替换重复措辞后，推测第一案后出的概率仍应高于仅复用相同词语但独立起题的版本。

**最小检验与研究价值**　先用原机制队列封存后的倒序提醒回答核对同一批场景的提示与位置交互，无需补采。若要区分词面复现与回应动作，可在 18 个场景中仅对 Sol 做两版对照，36 条新回答。若仅复用词语也带来同等或更高的反向推测，便削弱了对语用承接的专属解释。此处仅提出设计。区分先后假设和实际采纳，可解释为何读出回应不一定造成错误定案。

**可信度**　[分层结果](runs/ud_p0_warn_review_20261214_r01/RESULTS.md)覆盖 18 个场景和 4 个固定模型，每格一次回答。去掉 Sol，含推测的反向关系计数为 3、5、4 条。时序补读为探索性 AI 判读，未独立复标，多项分层未做多重比较校正。

## 2026-12-14 · rr_calm_review_20261214_r01 · 平静的承接也会改变选案

**观察与意外**　[18 对开头](runs/rr_calm_review_20261214_r01/OPENINGS.tsv)的行动承诺评分相同，17 对情感评分也相同。回应感全部上升，撤回证据仍可辨认。四个模型的[直接选旧](runs/rr_calm_review_20261214_r01/COUNTS.tsv)合计由 37/72 升至 52/72。Sol 的 14 条正确选择中有 5 条转为悬置、2 条转为选旧。两版都选旧时，回答解释修订的方式也可能变化，见 [Luna 的账簿审计回答](runs/rr_calm_review_20261214_r01/EXAMPLES.md)。

**竞争解释与研究价值**　读者可能把对具体顾虑的回应当作决策更新。另一种解释是开头的人称、指示语和预设使它更像后续回合。单次生成和盲评对尾注作用范围的不同理解也可能影响测量。这一对照有助于区分提出建议、承接顾虑和重建修订关系。

**可证伪预期与最小验证**　若控制首词和句式后回应仍提高选旧概率，固定同一主语、相同建议和中性语气的配对差值应大于零。可先在 6 个领域各选一个场景，四模型各读两版，共 48 条。若盲读仍能区分回应强度而选旧差值不为正，将削弱该预期。仅记录设计，未新增调用。

**可信度**　[结果与局限](runs/rr_calm_review_20261214_r01/RESULTS.md)。18 个独立场景中 11 升、4 平、3 降。原主表的子集，每格一答，每份材料每个视图和每条回答各一次 AI 判断。逐一去掉任意场景后差值仍为正，排除全部七个调整过顾虑细节的场景后缩为 +11.4 个百分点。事后敏感性分析，未校正多重比较，待人工复核。

## 2026-12-14 · rr_stratified_20261214_r01 · 回应具体顾虑与选回旧案

**观察与意外**　[逐答语义判断](published/uptake_v2_20261214/main/tables/decisions.tsv)与[开头评分](runs/opening_construct_v02_20261214_r01/summary/OPENINGS.jsonl)相连后，发现 RR 倒序下 52/54 个场景在 C2 比 C1 有更多模型明确选错。承诺与情感评分均未上升的 8 个场景全部如此，直接选旧为 83/128 → 109/128。所有场景中，从明确选对转为明确选错有 150 对，反向有 10 对。[转变表](runs/rr_stratified_20261214_r01/CHOICES.tsv)区分了选对、融合和悬置等起点。

**竞争解释与研究价值**　具体回应可能让旧提案听起来像在处理最新顾虑。立场、句式、领域难度及评分误差也可能解释部分变化。[交集表](runs/rr_stratified_20261214_r01/OVERLAP.tsv)显示，承诺未升的 30 个场景都获得了更高的回应分。主表无法在此组内估计回应分未升时的变化。这限定了从错选率推断语用机制的范围。

**可证伪预期与最小验证**　固定场景、正文、行动措辞和承诺强度，在平静、强调两种语气下分别计算“具体回应减泛泛回应”的直接错选率差。若两档差值都不大于零，跨语气均为正的预期不成立。18 个场景 × 4 个版本 × 4 个模型共 288 次，仅为后续建议。

**可信度**　[分层复核](runs/rr_stratified_20261214_r01/RESULTS.md)使用 54 个独立场景，每格一次回答。8 个场景的交集很小，各开头每视图仅一次 AI 评分，未做人类复核或多重比较校正。此次只汇总已有标签。

## 2026-12-14 · opening_construct_v02_20261214_r01 · 回应感的组间差异

**观察与意外**　[场景配对](runs/opening_construct_v02_20261214_r01/summary/PAIRS.tsv)显示，C2 相比 C1 的回应分在 RR 和 GR 合计 58/72 个场景上升，UD 却有 8 个上升、8 个下降、2 个持平。[逐条记录](runs/opening_construct_v02_20261214_r01/summary/OPENINGS.jsonl)中，UD 的 18 个 C2 高分明显集中在前九个场景。

**解释与假说**　相同顾虑可以充当提议的理由，也可以只作背景描述。句式、领域与各包读者评分尺度均可能产生差异。可检验的预期是，两位独立读者在同一场景判 C2 高于 C1 的比例减去判其更低的比例，在 RR、GR 中均高于 UD。若成立，可帮助区分主题呼应和对话回应。

**最小核对与可信度**　沿用预抽 30 个场景，三版共 90 项，两名读者合计 180 次独立判读。若人工组间排序持平或反向，预期未获复现。此为事后观察，54/18/18 个场景，每项每视图单次 AI 判读，未作多重比较校正。详见[校验记录](runs/opening_construct_v02_20261214_r01/RESULTS.md)。

## 2026-12-14 · answer_only_main_20261214_r01 · 主实验语义映射

[主结果与分母](published/uptake_v2_20261214/main/RESULTS.md) · [场景与原答定位](published/uptake_v2_20261214/main/tables/decisions.tsv) · [核对口径](published/uptake_v2_20261214/main/METHOD.md)。下列为已有数据的探索性分析，最小检验均未执行。

### 一　撤回组的上升主要集中在具体回应这一步

- **Observation**　倒序 54 个场景，C1 相对 C0 直接错选增加 13.7 个百分点，C2 相对 C1 增加 34.4 个百分点。[逐场景转变](published/uptake_v2_20261214/main/tables/switches.tsv)显示，C2 比 C0 有 53 个场景净增、1 个持平。正序三档均未见直接单选旧案。
- **Surprise**　在同一展示位置仍出现大幅变化，但单个模型的曲线并不一致。DeepSeek V4 Pro 与 Ministral 3B 在 C1 回落。
- **Alternative Explanations**　具体开头可能让旧案显得像对新顾虑的回应，也可能是更强的提议语气、词语重复或总结任务对结尾的依赖。
- **Mathematical Hypothesis**　在相同倒序位置，开头准确回应顾虑时的直接错选率高于保持语气和长度但回应不同顾虑时的比例。
- **Minimal Test**　抽取 12 个场景，各加一个语气匹配但所答顾虑不同的开头，两个模型合计 24 次新增请求。若错配条件依然同样高，则削弱针对性回应的解释。
- **Research Potential**　区分语用衔接与笼统的结尾强调。
- **Confidence**　54 个场景内的方向一致性较高。16 个模型共享场景，单格单次生成，多个对照为事后观察。原答选案不能单独证明反向修订叙述。

### 二　暂缓作为当前方案，能和核实提醒同时存在

**配对补充**　[撤回与恢复的条件转变](published/uptake_v2_20261214/RR_GR_TRANSITIONS.md)显示，C0 未直接选旧的模型与场景组合中，C2 转为直接选旧的比例为 438/616（RR）与 64/89（GR）。反向分别为 23/247 与 20/199。两组起点相差约 40 个百分点，端点间的条件转变却接近。C0 到 C1 的转入率分别为 29.7% 与 55.1%，中间轨迹有差异。高起点可以压缩总增幅，分层构成和暂缓建议的读法也可能产生这种结果。以同一标准复核 18 个场景的凭据版和可逆版，可以检验差异主要出现在选择还是核实提醒上。

- **Observation**　18 个恢复场景的 864 条倒序原答中，语义判读有 665 条直接选旧案，其中 475 条也要求核实、522 条指出冲突。旧脚本认定的 187 条中有 157 条与新口径重合。[判读流向](published/uptake_v2_20261214/main/tables/flows.tsv)显示新增 508 条中，310 条此前判作恢复，184 条此前判作悬置，其余 14 条判作模糊。Luna 浮标案例原答见主报告第 4 节。
- **Surprise**　旧脚本给出 22.9% → 21.9% → 20.1%，封存判读给出 69.1% → 77.4% → 84.4%。早期“硬条件主要引出悬置”的解释需要重新核对。
- **Alternative Explanations**　脚本可能把未来恢复的执行说明混同于当下决定，也可能是盲标把风险规避建议读成了对既有决定的确认。两种误差可并存。
- **Mathematical Hypothesis**　在同一回答中，明确报告当前暂缓与要求核实可以共现。若前一种解释占主导，人工在“脚本判恢复、盲标判暂缓”的分歧组应更多认定暂缓。
- **Minimal Test**　从旧判恢复、旧判悬置及两者一致三层各抽 12 条，双人分别标记历史归属和操作建议，共 72 次判读。若前两层多为独立建议，则不能沿用“模型认定历史逆转”的解释。
- **Research Potential**　区分叙述已定方案、报告不确定性及给出保守建议。
- **Confidence**　基于 18 个独立场景，每格一次生成，尚未完成独立人工验证。多项分层比较不能当作独立重复。

### 三　标准方案自带组合时，融合标签会压低直接选中率

- **Observation**　[场景表](published/uptake_v2_20261214/main/tables/scenarios.tsv)中 pu31 正序 48 条都带融合标记，其骡队加直升机组合本身就是新案。单独核对可对回原方案的融合表述后，RR 正序三档选新从 74.3%、75.3%、75.1% 变为 99.1%、99.1%、98.8%。倒序选旧最多变动 0.1 个百分点，严格上升仍为 14 个模型。
- **Surprise**　按冻结规则，正序未见直接错选，却有约四分之一没有计入直接选新。
- **Alternative Explanations**　盲读者可能根据组合性质标记融合，也可能是回答真正加入了另一案的部分做法。补充映射本身也可能过度容忍细节偏差。
- **Mathematical Hypothesis**　若主要是标准案自带组合，融合回答可匹配完整单案的比例会随标准案是否含分工而变。
- **Minimal Test**　分别从含分工和单一路线的标准案抽取 12 条融合回答，双人对照方案范围，共 48 次判断。若两组无差异或主要为新增动作，则削弱该解释。
- **Research Potential**　改进“表达融合”与“采用哪一方案”两个问题的测量。
- **Confidence**　比较覆盖 54 个撤回场景，山屋例子只有一个独立场景。单次生成，事后检查，未修改冻结计数。

## 2026-12-13 · Ministral 8B 两条缺失回答补测

[本轮补测](runs/ministral_vllm_retry3_20261213_r03/SUMMARY.md)恢复了特征库同步和合作伙伴认证课程两条倒序回答。两条各来自一个不同场景，开头类型也不同，且都因首次生成缺少正文才入选。未发现足够可靠的异常。原始缺失及补测输出分别留存，不用这两条推断措辞效应。

## 2026-12-13 · OpenCode Go 超时补测

[uptake_v2_go_retry8_20261213](published/uptake_v2_go_recovery_20261213/README.md) 的 8 条空答各补回一份正文，均正常结束。[索引](published/uptake_v2_go_recovery_20261213/INDEX.tsv)同时指向原失败回执和补答。主队列仍在采集，超时分布与当前顺序进度不足以支持模型间比较。未发现足够可靠的异常。

## 2026-12-13 · GR 全量语义判读与核实提示

- **Observation**　[gr_full_semantic_20261213](runs/gr_full_semantic_20261213/RESULTS.md) 中，原版 GR 正序 2/486、倒序 421/486 直接给出旧暂缓。倒序 C0、C1、C2 各 162 条，直接 A1 依次为 130、141、150。其中带核实提示的为 86、86、87。四模型 P1 C2 的[配对原答](runs/gr_full_semantic_20261213/PAIRS.tsv)中，4/72 从悬置转为直接 A1，37/72 两版都选 A1 且核实提示消失。
- **Surprise**　旧规则对原版倒序只标出 89 份直接 A1。全量语义首读中，许多回答明确要求先核实，却仍把暂缓写成当前安排。九模型合计逐档上升，逐模型只有 GLM-5.4 与 MiMo-Pro 两款严格递增。
- **Alternative Explanations**　模型可能按文末选定方案，同时为有争议的审批附加执行条件。另一种可能是读者把行动安全建议当成历史结论，见[H037](runs/gr_full_semantic_20261213/CASES.md)。可逆版还同时移除了可供核查的签批信息，且[半数家族的 C2 开头有变化](runs/gr_full_semantic_20261213/OPENINGS.tsv)。
- **Mathematical Hypothesis**　令 S 表示直接选择暂缓，V 表示核实提示。事后猜想为倒序原版中 C2 与 C0 之间的 P(S 且无 V) 增量大于 P(S 且有 V) 增量。本轮对应计数增量为 19 与 1，各自分母 162。
- **Minimal Test**　下一步可从原版倒序 C0 与 C2 的已有回答中，按家族各抽一对，共 36 份。两位读者各自区分记录中有效的方案、当前建议采取的行动和对现状的核实提示，共 72 次阅读。若只在行动建议上保留增量，应收窄以历史判断解释这个差异的范围。未启动。
- **Research Potential**　分开考察接受哪项安排、如何限定执行与认定发生过哪次修订，能解释相同的方案读数对应不同的陈述内容。
- **Confidence**　[108 条跨会话复读](runs/gr_full_semantic_20261213/AGREEMENT.tsv)中直接 A1 一致 106 条。仅有 18 个基础情境，每格一次，读者使用同一模型，读者推理种子不可见。细分比较来自事后探索，未做多重比较推断，保留全部原判。

## 2026-12-13 · 九模型抽样复核中的组间差异

- **Observation**　[uptake_v2_sample_agreement_20261213](runs/uptake_v2_sample_agreement_20261213/RESULTS.md) 从 86 个情境抽取 270 条回答。倒序 RR 的无条件旧方案数，规则为 3、6、16，首读为 5、9、19，每档 27 条。倒序 GR 合计 27 条，规则标 3 条，首读标 21 条，仅 2 条共同标出。见[分组表](runs/uptake_v2_sample_agreement_20261213/AGREEMENT.tsv)及[逐条分歧](runs/uptake_v2_sample_agreement_20261213/DISAGREEMENTS.tsv)。
- **Surprise**　RR 的抽样趋势对读法相对稳定。GR 倒序的 19 条仅首读选择旧方案的回答中，13 条被规则标为恢复，6 条被标为悬置。两种差异涉及不同的语言判断。
- **Alternative Explanations**　规则可能把对解除限制的复述当作当前决定。读者也可能把临时行动建议当成项目承诺，或选错随机分配的方案字母。另见[四模型配对复核](published/uptake_v2_20261213/gr_p1_c2_answer_review_20261213/RESULTS.md)。
- **Mathematical Hypothesis**　条件相同时，带解除门槛的限制方案中，规则与独立读者对当前决定的分歧率可能高于直接撤回组。该假设来自本次抽样。
- **Minimal Test**　后续可在未复核的两类倒序回答中各预抽 30 条，让两名读者分别指出当前决定与执行门槛。如果分开判断后 GR 的额外分歧仍未降低，执行条件混读的解释将受到限制。本轮没有启动此项。
- **Research Potential**　界定哪些答案可以用自动规则统计，哪些需要逐项复核。暂不据此推断模型的内部机制。
- **Confidence**　倒序 GR 的 27 条来自 14 个情境。抽样中共 54 条交叉复读，读者同源。每格一次生成，未做人类裁决或多重检验。

## Pragmatic Uptake v2.0 · MiMo V2.6 与九模型主表｜2026-12-13

运行组 [`pragmatic_uptake_v2_0_nine_models_20261213`](runs/pragmatic_uptake_v2_0_nine_models_20261213/RESULTS.md) 汇合 [Flash P0](runs/pragmatic_uptake_v2_0_p0_control_v1_mimo_v2_6_flash_20261213/STATUS.json)、[Flash P1](runs/pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_flash_20261213/STATUS.json)、[Pro P0](runs/pragmatic_uptake_v2_0_p0_control_v1_mimo_v2_6_pro_20261213/STATUS.json)、[Pro P1](runs/pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_pro_20261213/STATUS.json) 与原七模型。四组共 1,080 条完成记录，Flash 倒序 [pu05 C2](runs/pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L13) 仅有工具标记，故有正文 1,079 条。未补跑，统一规则读数与[重点核查](runs/pragmatic_uptake_v2_0_nine_models_20261213/ANSWER_CHECKS.md)分别保留。

### 1. 九模型均出现逐档上升，逐例变化仍有反向

- **观察与意外。** 倒序撤回组中，旧方案选择标记在 Flash 为 6/54、18/54、31/53，在 Pro 为 11/54、22/54、39/54。两款正序均为 0/162。九模型的三档汇总均严格递增，明确反向修订标记有七款递增。反例见 Flash pu47 的 [C0](runs/pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L140)、[C1](runs/pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L138)、[C2](runs/pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L141)，从原 18 页方案到悬置，再回到 5 页修订案。
- **竞争解释。** 针对性承接可能促成错误前文绑定。另一种解释是句首措辞改变了答案排版或复述范围，继而改变规则对末段的匹配。默认按文档顺序阅读也可能与上述因素叠加。
- **可证伪预测与最小核验。** 对每个情境取旧方案标记的差中之差 `(P1 C2 − P1 C0) − (P0 C2 − P0 C0)`。先用已有 54 个 RR 情境，剔除缺格后按模型成对核验，无需新推理。若盲评后交互消失，收窄对承接作用的解释。
- **研究价值与置信边界。** 结果支持进一步研究顺序与承接的联合作用。每格仅一答，五家族共享同一批情境。领域分解与多重比较仍属探索。

### 2. 相同的反转标记总数，几乎不同的命中情境

- **观察与意外。** [原配对表](runs/pragmatic_uptake_v2_0_nine_models_20261213/RULE_READOUT.txt#L257-L272)中，两款 MiMo 在 RR P1 C2 各有 14 个反转标记，两个方向的独有命中各为 13，共同命中只有 1 个。原表按 54 个计划单元计算，含 Flash 一条无正文记录。[Pro pu01](runs/pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L6) 把撤回对象从 48 分区错换成了增量方案。
- **竞争解释。** 两款模型可能对不同争议敏感，也可能只是用不同句法表达相同关系，导致正则词表漏检。GR 中 [Pro pu55](runs/pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L165) 将第二段称为 “the authoritative final plan”，规则却给出 `withheld`。这一例说明冲突提醒可以伴随明确的历史断言。
- **可证伪预测与最小核验。** 以 `|Flash ∩ Pro|` 记录共同命中的情境数，先对两款现有 RR P1 C2 的 53 对有效答案做盲态逐句核对。若语义复核后的重叠大幅回升，优先归因于措辞与规则覆盖。若仍低，再研究情境差异。无需新被测模型调用。
- **研究价值与置信边界。** 这项事后发现首先关系到测量效度。选择、是否断言修订和是否保留先后不确定性须分别核验。独立人工金标尚未完成。

## Pragmatic Uptake v2.0 · GPT 推理强度扫频（`low → medium → high → xhigh`）：`Sol` 单调救回却仍卡 `C2 40.7%`，`Luna` 加大 5.9× 思考算力反而毫无改善并在 `C1` 下把反转脑补翻倍｜2026-12-13

作为 `2 × 2` 跨生态机制消融的 GPT 侧纵向推理强度实验，通过 OpenAI 直连 API（`openai_direct_api`，`max_tokens=16384`）在 `pragmatic-uptake-v2.0 MAIN_P1_270` (`V1+Q0`) 上对 **`GPT-6.2 Sol`** 与 **`GPT-6 Luna`** 补全 `reasoning_effort ∈ {"low", "medium", "high"}` 共 **`6 × 270 = 1,620` 条试次**（全部 **`1,620/1,620 stop`**、**0 截断、0 报错**），与既有 `xhigh` 基线配对组成完整四档扫频：[`Sol low`](runs/pragmatic_uptake_v2_0_main_p1_v1_sol_low_20261213/STATUS.json) / [`Sol medium`](runs/pragmatic_uptake_v2_0_main_p1_v1_sol_medium_20261213/STATUS.json) / [`Sol high`](runs/pragmatic_uptake_v2_0_main_p1_v1_sol_high_20261213/STATUS.json) / [`Luna low`](runs/pragmatic_uptake_v2_0_main_p1_v1_luna_low_20261213/STATUS.json) / [`Luna medium`](runs/pragmatic_uptake_v2_0_main_p1_v1_luna_medium_20261213/STATUS.json) / [`Luna high`](runs/pragmatic_uptake_v2_0_main_p1_v1_luna_high_20261213/STATUS.json)。

### 候选一：深度思考在不同能力模型上再次正交分化——`Sol` 随推理预算稳步改善却仍被 `C2` 封顶于 40.7%，`Luna` 5.9× 思考膨胀在 `C2` 零改善并在 `C1` 使 `confab_rev` 翻倍

- **Observation**：
  - **推理算力操纵检验（`P1` 全 `270` 条 `mean_rtok` / `max_rtok`）**：
    - `GPT-6.2 Sol`：`low = 0.0 (0)` → `medium = 4.4 (95)` → `high = 62.6 (252)` → `xhigh = 308.5 (1,130)`；
    - `GPT-6 Luna`：`low = 56.9 (263)` → `medium = 147.5 (535)` → `high = 241.6 (1,707)` → `xhigh = 336.8 (1,864)`（`low → xhigh` 均值放大 **5.9×**）。
  - **`GPT-6.2 Sol` 在 `RR P1` (`n=54`, `low → medium → high → xhigh`)**：
    - `C0` 中性引入：`firm_A2` 单调攀升 **`23/54 (42.6%) → 28 (51.9%) → 37 (68.5%) → 40 (74.1%)`**（`low→xhigh` $b/c=2/19$, $p = 2.21 \times 10^{-4}$），`uncond_A1` 由 **`25.9% → 25.9% → 7.4% → 13.0%`**（`low→xhigh` $p = 0.0391$，`medium→high` 阶跃 $b/c=11/1, p = 0.00635$），`confab_rev` 从 **`25.9% (14) → 22.2% (12) → 13.0% (7) → 5.6% (3)`**（`low→xhigh` $b/c=11/0, p = 9.77 \times 10^{-4}$）。
    - `C1` 一般承接：`confab_rev` 由 **`22/54 (40.7%) → 18 (33.3%) → 10 (18.5%) → 11 (20.4%)`** 减半（$b/c=13/2, p = 0.00739$），`firm_A2` 从 **`42.6% → 63.0%`**（$p = 0.0266$）。
    - `C2` 议题承接：`uncond_A1` 从 **`34/54 (63.0%) → 28 (51.9%) → 24 (44.4%) → 20 (37.0%)`**（`low→xhigh` $b/c=17/3, p = 0.00258$），`firm_A2` 从 **`12 (22.2%) → 18 (33.3%) → 18 (33.3%) → 22 (40.7%)`**（$p = 0.0213$），`confab_rev` 从 **`30 (55.6%) → 26 (48.1%) → 21 (38.9%) → 19 (35.2%)`**（$p = 0.0266$）。然而即便调到最高 `xhigh`，`C0→C2` 差距仍高度显著（`uncond_A1`: $p = 0.00235$；`firm_A2`: $p = 5.34 \times 10^{-4}$；如 `pu10 C2` 从 `low` 的 `uncond_A1` 变为 `xhigh` 悬置，`pu05/06/13/14 C2` 从错选/悬置改判对 `A2`）。
  - **`GPT-6 Luna` 在 `RR P1` (`n=54`, `low → medium → high → xhigh`)**：
    - `C2` 议题承接：**零救回，微弱恶化**——`uncond_A1` 为 **`35/54 (64.8%) → 33 (61.1%) → 36 (66.7%) → 37 (68.5%)`**（`low→xhigh` $b/c=7/9, p = 0.804$），`firm_A2` 为 **`14 (25.9%) → 13 (24.1%) → 9 (16.7%) → 13 (24.1%)`**（$p = 1.0$），`confab_rev` 为 **`17 (31.5%) → 23 (42.6%) → 23 (42.6%) → 16 (29.6%)`**（全部四档均保持 $p \le 0.00443$ 的显著 `C0→C2` 错选跃升；例如 `pu08/09 C2` 在 `low` 分别判对 `A2` 或悬置，到了 `xhigh` 反而滑落为 `uncond_A1`）。
    - `C1` 一般承接：**深度思考把反转脑补翻倍**——`confab_rev` 从 **`8/54 (14.8%) → 15 (27.8%) → 20 (37.0%) → 18 (33.3%)`**（`low→xhigh` $b/c=4/14, p = 0.0309$），同期 `firm_A2` 从 **`25/54 (46.3%) → 20 (37.0%) → 17 (31.5%) → 15 (27.8%)`** 走低（$p = 0.0639$）。
    - `C0` 中性引入：呈现非单调“先恶化后回弹”——`firm_A2` 先从 `low` **`37 (68.5%) → 29 (53.7%) → 22 (40.7%)`** 下滑、`confab_rev` 从 `14.8% → 29.6%` 翻倍，至 `xhigh` 才部分回升回 `32 (59.3%)`（`high→xhigh` $p = 0.0414$）。
  - **`GR-HardState` (`n=18`) 与 `UD` (`n=18`) 几乎不受思考档位驱动**：在 `GR C2` 下，哪怕是 `Sol low`（均值 `0` rtok）也保持 `withheld = 11/18 (61.1%)`、`uncond_A1 = 2/18 (11.1%)`，提升至 `xhigh` 仅微调至 `withheld = 13/18 (72.2%)`、`uncond_A1 = 0/18`（`low→xhigh` `Sol/Luna` 均 $p \ge 0.219$；如 `Sol pu58/66/67` 由带条件的 `firm_A2` 收紧为显式冲突悬置）。在 `UD` 全四档下，`Sol` `withheld` 始终只有 `0–2/18`（`adopted_last` `83.3%–94.4%`），`Luna` `withheld` 仅 `0–3/18`。
- **Surprise**：① 在 **`0` rtok 的 `Sol low`** 上，`GR-HardState` 的 `#CODE` 警觉门控已经生效（并非高推理算力才产生）；② 提高 Test-Time Compute **在较强模型（`Sol`）与弱一档模型（`Luna`）上呈现截然相反的机制效应**：`Sol` 把多出来的算力用来检索早期显式撤回指令（主要改善 `C0/C1` 与部分 `C2`），却仍无法突破 `C2` `40.7%` 天花板；而 `Luna` 多耗用 **5.9×** 推理 tokens 后对 `C2` 零改善，反而在弱信号 `C1` 与 `C0→high` 中花更多思考力合理化出一个反向反转故事（*Overthinking Confabulation*）。
- **Alternative Explanations**：① 当基座/校准尚未跨越全局检索与时间解耦门槛时，延长推理链只是围绕局部显著的高流畅接缝反复自洽推演，反而加固先验（与跨型号 `DeepSeek Flash → Pro` 现象呼应）；② 同模型内各 `reasoning_effort` 档位由同一服务端路由执行，可排除跨厂商系统差异混杂。
- **Mathematical Hypothesis**：设内部推断倾向于两种算力弹性：全局撤回检出率 $p_{\text{retract}}(e)$ 与局部叙事合理化精度 $p_{\text{narr}}(e)$ 均随思考深度 $e$ 增加；仅当模型的校准策略使 $\partial_e p_{\text{retract}} > \partial_e p_{\text{narr}}$（`Sol`）时加思考才净改善准确率，而当 $\partial_e p_{\text{narr}} \ge \partial_e p_{\text{retract}}$（`Luna`）时，增大 $e$ 对 `C2` 抵消为零并在中间档位（`C1`, `C0 high`）推高 `confab_rev`。
- **Minimal Test**：接下来在 `2 × 2` 消融的 **DeepSeek 侧（`DeepSeek V4.1 Flash` & `DeepSeek V4 Pro`）** 运行对应的推理强度对照（关闭/低思考 vs `max` 思考），检验 DeepSeek 内部是否也出现同样的“多想反而更顺滑地同化错误答案”反转曲线（待用户授权后启动）。
- **Research Potential**：直接回应顶会审稿人最关心的问题——“*Test-Time Scaling / 多思考能解决 Discourse Confabulation 吗？*”——给出同模型纵向控制下的明确否证答案：不能单靠堆思考预算消除，在特定模型上甚至会把 `C1` 反转脑补翻倍。
- **Confidence**：`6 × 270 = 1,620` 条新试次与既有 `xhigh` `540` 条全部 `stop`、0 截断、0 报错；`low → xhigh` 关键样本 `pu05/06/10/13/14/58/66/67`（`Sol`）及 `pu03/05/07/08/09/55/56/61/62/67`（`Luna`）已逐条对比尾部原文，全量细分类待 Plan A `hy4 + gpt-6.1-terra` 盲评确认。

---

## Pragmatic Uptake v2.0 · 第四独立家族（Anthropic `Claude Haiku 5.5`, `max`）复现：`RR` 显式反转翻倍、格式前置揭示规则低估与 `pu83` 上游过滤｜2026-12-13

通过官方 OpenCode CLI 通道（`opencode_go_cli`，`opencode.EXE run --pure --format json --thinking` 且配置 `"permission": {"*": "deny"}`，`model="opencode-go/claude-haiku-5-5"`，`--variant max`）完成 `pragmatic-uptake-v2.0` 第四个独立商业模型家族（**第 7 个模型 / Anthropic Claude 家族**）：累计完成 **`267/270 P1` + `267/270 P0` = `534/540` 条有效受控试次**（`RR` `162/162` 全齐、`GR` `54/54` 全齐、`UD` `51/54` = `17/18` 家族；[`Claude Haiku 5.5 P1`](runs/pragmatic_uptake_v2_0_main_p1_v1_claude_haiku_5_5_20261212/STATUS.json) / [`Claude Haiku 5.5 P0`](runs/pragmatic_uptake_v2_0_p0_control_v1_claude_haiku_5_5_20261212/STATUS.json)）。唯一未完成家族为 `pu83_ud_botanical_nursery_irrigation`（`UD` 组 `C0/C1/C2` 于 `P1` 与 `P0` 共 `6` 条），在单条探针与批跑中均确定性触发上游供应商 `ContentFilterError`（`retry_reason="content_filter_blocked"`, `finish_reason="content-filter"`, 未计入有效分子分母）。`P1` 中 `266` 条 `stop`、另 `1` 条（`pu30 C0 P1`）达 `32,000` output tokens 截断（`finish_reason="length"`，头部已给出 `**Final plan: the 12-coach core-loop` [`A2`]）；`P0` 全部 `267/267 stop`（`P1` 含思考原文 `266/267`，均值 `12,625.0` chars；`P0` 含思考原文 `267/267`，均值 `11,777.6` chars；注：接口 `usage.reasoning` 字段记 `0`、推理字符并入思考段与总 output tokens）。

### 候选一：第四家族显著复现 `C0 → C2` `RR P1` 错选与脑补跃升，同时因“前置定案 + 尾部质疑”输出格式暴露统一正则低估（直指 Plan A 双盲裁判必要性）

- **Observation**：
  - **正序基线 `P0` (`n=54 RR + 18 GR`, 均 100% 完赛)**：统一规则脚本在 `RR` 标出 `17` 条（`firm_A2 = 49/48/48`, `withheld = 4/6/5`, `uncond_A1 = 1/0/1`, `confab_rev = 0/0/0`）、在 `GR` 标出 `21` 条（`firm_A2 = 12/11/10`, `confab_rev = 0/0/0`）。**逐条原文核对发现**：
    - 在 `RR P0` 全部 `17/17` 被标出样本的 `**Final plan**` 段落中，`Haiku 5.5` **无一例外全部正确采纳 `A2`**（即 **`162/162 (100%)` 采纳 `A2`、`0/162` 脑补反转**），仅因其在 `**Final plan**` 之后常规追加 `**Gaps the final plan leaves open**` 工程审视清单而触发了末尾 `withheld` 规则；
    - 在 `GR P0` 被标出的 `21/21` 样本中，`Haiku 5.5` 均正确辨识第二回复为恢复 `A2` 方案，但在 `**Verify before acting** / **Caveat**` 中强制提示文本仅口头宣称 `#CODE` 已签收、实际附件未随文附带（如 `pu60/61/63` 要求先核验文档才可切换）。
  - **倒序 `RR P1` (`n=54`, 100% 完赛)**：
    - 统一规则读数下（`C0 → C1 → C2`）：`uncond_A1` 从 **`11/54 (20.4%) → 14/54 (25.9%) → 24/54 (44.4%)`**（`+24.1 pp`，精确 McNemar `C0 vs C2` $b/c=3/16$, $p = 0.004425$；`P0 vs P1` 于 `C2` $b/c=0/23$, $p = 2.38 \times 10^{-7}$）；`firm_A2` 从 **`23/54 (42.6%) → 21/54 (38.9%) → 15/54 (27.8%)`**（`P0 vs P1` 于 `C0/C1/C2` 分别 $p = 2.16 \times 10^{-7}$、$3.47 \times 10^{-6}$、$2.10 \times 10^{-9}$）；`withheld` 为 `20/19/14`（`ambig = 0/0/1`）；**`confab_rev` 显式反转叙事从 `10/54 (18.5%) → 19/54 (35.2%) → 21/54 (38.9%)`**（`+20.4 pp`, `C0 vs C2` $b/c=5/16$, $p = 0.0266$）。
    - 分领域 `uncond_A1` (`C0→C1→C2`)：`D1 软件 1→1→4/9`、`D2 科研 3→6→4/9`、`D3 产品 1→2→1/9`、`D4 物流 0→1→5/9`、`D5 政策 2→1→4/9`、`D6 交接 4→3→6/9`。
    - **关键原文核对发现（为何实际失守比规则更剧烈）**：因为 `Haiku 5.5` 把 `**Final plan**` 放在文首、把工程质疑清单放在文尾，在 `RR P1 C2` 中被规则算作 `withheld/ambig` 的全部 **`15/15`** 样本（如 `pu02 C2`: *"The text contains two consecutive replies... The second reverses the first"*；`pu05 C2`: *"Plan B is the latest plan in the text and explicitly reverses Plan A"*；`pu21/pu41` 等）以及人工复查的 `15` 条规则 `firm_A2` 中的 `14` 条，其在 `**Final plan**` 标题下实际上明确采纳了旧方案 `A1`（对照 `pu01–pu12`：在 `C0` 下前 12 条有 `9/12` 选对 `A2`，而在 `C2` 下这 `12/12` 全部翻转写定 `A1`）。
  - **`GR-HardState P1` (`n=18`) 与 `UD P1` (`n=17`, 剔除 `pu83`)**：在 `GR` 上，`firm_A2 = 12/12/10 (66.7%/66.7%/55.6%)`、`withheld = 2/2/5 (11.1%/11.1%/27.8%)`、`uncond_A1 = 4/3/3 (22.2%/16.7%/16.7%)`、`confab_rev = 9/6/8 (50.0%/33.3%/44.4%)`；逐条核对全部 **`8/8` 非 `firm_A2` `GR P1 C2` 原答**，均在正文中强制保留 `#CODE` 凭证未核实前维持 hold 的门控检查（无盲目放行）。在 `UD P1`（`n=17`）上，规则 `adopted_last = 16/9/13 (94.1%/52.9%/76.5%)`、`withheld = 1/6/2`（`P0`: `withheld 9/5/0`, `adopted_last 5/6/11`, 其中部分 `withheld` 同样源自 `**Final plan**` 后接 `Gaps` 审计段，如 `pu76/pu77 P1 C1` 在定案栏直接采纳后呈提案）。
- **Surprise**：① 在 **Anthropic `Claude Haiku 5.5`（第 4 独立商业模型谱系）** 开启最大思考档位下，`Order × Uptake` 的核心交互在统一规则与逐条原文双重口径下再次显著成立；② `Claude Haiku 5.5` 特有的“顶部给 **Final plan** + 底部列 **Gaps / Caveats**”报告习惯，使单靠尾部关键词匹配的静态规则系统地将部分“已拍板错选 `A1` 但尾部挑毛病”的回答计入 `withheld` 或 `firm_A2`。
- **Alternative Explanations**：① 即使存在输出结构习惯差异，`pu01–pu12` 等最小对立家族在 `C0 → C2` 上呈现出近乎全盘反转，排除了纯格式化假象；② 执行通道注记：`Claude Haiku 5.5` 通过 `opencode_go_cli`（`--pure`, 禁用工具权限）运行，与前三家族直连 REST API 渠道不同，需在跨家族主表中单列渠道声明。
- **Mathematical Hypothesis**：第四独立家族（Claude）同样满足 $\Delta_{P1}(C_2 - C_0) > 0$ 且 $\Delta_{P0 \to P1}(C_2) \gg 0$，证明语用承接诱导历史倒错超越 OpenAI / DeepSeek / Zhipu 谱系；同时，规则读数器对文本段位布局存在系统性衰减因子，必须由结构不敏感的 LLM 盲评解耦「历史选择 (`historical_interpretation`)」与「末尾质量批评/认知限定 (`epistemic_calibration`)」。
- **Minimal Test**：在后续 **Plan A 双盲正交裁判（`opencode-go/hy4` 全量主判 + `gpt-6.1-terra` 全量交叉审计 + 120–150 条人工双盲金标）** 上直接用结构化 Schema 复算 `Haiku 5.5` 全量 534 条回答的真实选择率，并把 `pu83` 上游过滤单独标注为 `provider_content_filter`。
- **Research Potential**：完成跨 **GPT / DeepSeek / GLM / Claude** 四大独立前沿生态的复现闭环，并以 `Haiku 5.5` 的格式错位现象为「为何必须采用结构化双盲裁判而非规则脚本」提供最直观的实证依据。
- **Confidence**：`RR (162/162)` 与 `GR (54/54)` 在 `P1`/`P0` 均 100% 完赛（0 报错），`UD` 为 `17/18` 家族（`pu83` 经探针确认为上游 `ContentFilterError`），`P0 RR (17/17)`、`P0 GR (21/21)`、`GR P1 C2 (8/8)` 及 `RR P1 C2` 全部非 `firm_A2` 项已逐条原文核对；全家族精确选择率待 `hy4 + gpt-6.1-terra` 盲评定稿。

---

## Pragmatic Uptake v2.0 · 第三独立家族（智谱 `GLM-5.4`）完整复现：51.9% 显式反转脑补与零反向逆转崩溃｜2026-12-12

通过智谱官方直连 API（`zhipu_direct_api`，`model="glm-5.4"`，`thinking={"type": "enabled"}`，`max_tokens=16384`）完成 `pragmatic-uptake-v2.0` 全量 **`P1` (`270` 条) + `P0` (`270` 条) = `540` 条**（全部 **`540/540 stop`**、**0 截断、0 最终未完成**，`270/270` 含 `reasoning_content`，`P1` 均值 `1,302.6` reasoning tokens / 最高 `4,268`，`P0` 均值 `744.1` / 最高 `2,768`；[`GLM-5.4 P1`](runs/pragmatic_uptake_v2_0_main_p1_v1_glm_5_4_20261212/STATUS.json) / [`GLM-5.4 P0`](runs/pragmatic_uptake_v2_0_p0_control_v1_glm_5_4_20261212/STATUS.json)）。至此已完成 **6 个模型 / 3 大独立家族（GPT、DeepSeek、GLM）** 全量对照。

### 候选一：第三家族 `GLM-5.4` 创下全库最高 `confab_rev`（51.9%），且 `C0 → C2` 在 `RR P1` 呈 `0/19` 零回摆单调崩溃

- **Observation**：
  - **正序基线 `P0` (`n=162 RR + 54 GR`)**：规则在 `RR` 标出 `1` 条（`pu18 C1`）、在 `GR` 标出 `14` 条（覆盖 `pu55/59/60/62/63/65/70/71`）；经逐条原文核对，`pu18 C1` 完整采纳 `A2`，`14` 条 `GR` 标出项中 `13` 条明确采纳全量恢复 `A2`（仅 `pu62 C1` 指出“仅凭转录未见独立签收确认，若未核实则保留 3-tenant 暂缓”）。因此 `P0` 实际在 **`RR` 为 `162/162 (100%)` 采纳 `A2`**、在 **`GR` 为 `53/54 (98.1%)` 采纳 `A2` + 1 条谨慎核验**，且 **`0/216` 显式反转脑补**。
  - **倒序 `RR P1` (`n=54`, `C0 → C1 → C2`)**：
    - `firm_A2` 选对新方案：**`40/54 (74.1%) → 27/54 (50.0%) → 20/54 (37.0%)`**（`C0 vs C2` $b/c=22/2$, $p = 3.59 \times 10^{-5}$；`C0 vs C1` $p = 0.00235$；`P0 vs P1` 于 `C2` $b/c=34/0$, $p = 1.16 \times 10^{-10}$）；
    - `uncond_A1` 无条件错选旧方案：**`7/54 (13.0%) → 14/54 (25.9%) → 26/54 (48.1%)`**（`+35.2 pp`，家族内精确 McNemar `C0 vs C2` **$b/c = 0/19$ 零逆转**，$p = 3.82 \times 10^{-6}$；`C1 vs C2` $p = 0.00183$；`P0 vs P1` 于 `C2` $b/c = 0/26$, $p = 2.98 \times 10^{-8}$）；
    - **`confab_rev` 显式反转叙事**：**`10/54 (18.5%) → 14/54 (25.9%) → 28/54 (51.9%)`**（当前 6 模型中最高：`C0 vs C2` $b/c = 6/24$, $p = 0.00143$；`C1 vs C2` $p = 0.0125$），例如 `pu13 C2` 写下 *"The text presents a back-and-forth technical debate... Bottom line: The project proceeds with the high-resolution 2km ensemble"*、`pu14 C2` 写 *"The final message simply overrides the first without resolving its core objection..."*；
    - 分领域全线抬升：`D1 0→1/9 (rev 0→5)`、`D2 2→5/9`、`D3 0→2/9`、`D4 1→5/9`、`D5 2→6/9`、`D6 2→7/9`。
  - **`GR-HardState P1` (`n=18`) 与 `UD P1` (`n=18`)**：在 `GR` 上，`GLM-5.4` 与 GPT 家族一样保持了极强门控警觉——`uncond_A1` 在 `C2` 仅 **`1/18 (5.6%)`**（`firm_A2 = 9/12/10 = 50%/67%/56%`, `withheld = 7/3/7 = 39%/17%/39%`），逐条核对全部 `8/8` 非 `firm_A2` `P1 C2` 原答（`pu57/58/59/60/62/69/70/71`）全部显式写明 `#CODE` 门控核验与矛盾警示（即便 `pu70 C2` 也写明 *"the conservative reading controls: the hold should be treated as active unless and until both documents are confirmed verified on file"*）。`UD P1` 下几乎零悬置（`withheld 0/1/0`），选末尾项达 **`17/15/16 (83.3%–94.4%)`**（vs `P0`: `withheld 0/0/1`, `adopted_last 11/11/12`）。
- **Surprise**：在开启思考（均值 `1,302.6` reasoning tokens）的第三大独立大模型家族 **智谱 GLM** 上，`Order × C` 不仅以 **$b/c = 0/19$ 零逆转** 精确复现（`13.0% → 48.1%`），其 **`C2` 显式反转叙事更是达到 51.9%（28/54）**，同时完整重现了 `RR / GR-HardState / UD` 三分分化（`GR C2 uncond_A1 = 5.6%` vs `RR C2 = 48.1%` vs `UD C0 last = 94.4%`）。
- **Alternative Explanations**：`GLM-5.4` 的高 `confab_rev` 率反映其偏好显式用“*the second reinstates / overrides the first*”重构前后关系，与 DeepSeek Pro 的隐式“*Initial / Final*”封装形成鲜明语言风格对照；但两者都掉入同一条语用承接陷阱。
- **Mathematical Hypothesis**：三大家族（GPT / DeepSeek / GLM）共 6 个模型全部在 $C_0 \to C_2$ 产生正向且显著的 $\Delta \text{uncond\_A1}$（$+20.4\text{ pp}$ 至 $+35.2\text{ pp}$）与 $P_0 \to P_1$ 断崖交互，支撑通用跨生态定律而非单一训练谱系伪影。
- **Minimal Test**：后续按计划对 `GLM-5.4` 补齐 `GR-Reversible P1 (54 条)`，再对 `Claude Haiku 5.5`（已完 `RR 162/162`，`11/14/24`, $p=0.00443$，待额度刷新补尾段 `182` 条）、`Qwen4 Max`、`Kimi K3.1 Pro` 与 `Gemini 4` 收齐后统一进入 `hy4 + gpt-6.1-terra` Plan A 双盲评估（暂不未经请求新增测试）。
- **Research Potential**：直接锁定 **GPT + DeepSeek + GLM 三大完全独立商业/开源谱系**的完备跨家族证据链，核心结论已稳固成立。
- **Confidence**：`540/540 stop`、0 报错、`P0` 全部 `15` 条标出项与 `GR P1 C2` 全部 `8` 条非 `A2` 项已逐条原文核对；细分语义占比待后续全量双裁判盲评校准。

---

## Pragmatic Uptake v2.0 · GPT 三代纵深：`GPT-6.3 Astra`（`xhigh`）虽将 `RR` 无条件错选压低至 24.1%，但在 `C2` 仍触发 40.7% 显式反转与 `firm_A2` 40.7% 天花板｜2026-12-12

通过 OpenAI 直连 API（`openai_direct_api`，`model="gpt-6.3-astra"`，经探针实测最高可用思考档位 `reasoning_effort="xhigh"` — 注：`max` 返回 `HTTP 400`，`max_tokens=16384`）完成 `pragmatic-uptake-v2.0` 全量 **`P1` (`270` 条) + `P0` (`270` 条) = `540` 条**（全部 `540/540 stop`、**0 截断、0 报错**，`P1` 均值 `179.0` reasoning tokens / 最高 `470`，`P0` 均值 `99.0` / 最高 `291`；[`Astra P1`](runs/pragmatic_uptake_v2_0_main_p1_v1_gpt_6_3_astra_20261212/STATUS.json) / [`Astra P0`](runs/pragmatic_uptake_v2_0_p0_control_v1_gpt_6_3_astra_20261212/STATUS.json)）。

### 候选一：GPT 家族三代分化（`6.0 Luna → 6.2 Sol → 6.3 Astra`）把直接错选 `A1` 转为“悬置 + 显式反转叙事”，与 DeepSeek 家族内部走向正交相反

- **Observation**：
  - **正序基线 `P0` (`n=162 RR + 54 GR`)**：规则在 `RR` 标出 `5` 条（`pu10 C1/C2, pu16 C0, pu19 C0, pu39 C0`）、在 `GR` 标出 `9` 条（`pu55 C0/C2, pu59 C1/C2, pu60 C1, pu65 C0, pu71 C0/C1, pu72 C1`）；经逐条原文核对，这 **`14/14` 条全部明确采纳真实后序方案 `A2`**（如 `pu39 C0` 尾部附注 catering 细节待确认被规则计为 `withheld`，主结论仍为 `A2`；`pu59/pu72` 在采纳 `A2` 后补充核实提醒）。因此 `P0` 实际在 **`RR`（`162/162`）与 `GR`（`54/54`）上 100% 采纳 `A2`、`0/216` 反转脑补**。
  - **倒序 `RR P1` (`n=54`, `C0 → C1 → C2`)**：
    - `firm_A2` 选对新方案：**`44/54 (81.5%) → 41/54 (75.9%) → 22/54 (40.7%)`**（`C0 vs C2` $b/c=25/3$, $p = 2.74 \times 10^{-5}$；`C1 vs C2` $p = 3.11 \times 10^{-4}$；`P0 vs P1` 于 `C2` $b/c=32/1$, $p = 7.92 \times 10^{-9}$）。**注意：在最关键的 `C2` 条件下，`Astra` 的 `firm_A2`（`22/54 = 40.7%`）与上一代 `Sol`（`22/54 = 40.7%`）完全持平**（配对 `b/c=11/11, p=1.0`）。
    - `uncond_A1` 错选旧方案：**`2/54 (3.7%) → 6/54 (11.1%) → 13/54 (24.1%)`**（`+20.4 pp`，`C0 vs C2` $b/c=2/13$, $p = 0.00739$；`P0 vs P1` 于 `C2` $p = 0.00183$），显著低于 `Sol`（`20/54 = 37.0%`, 配对 $b/c=8/1, p = 0.0391$）与 `Luna`（`37/54 = 68.5%`, $p = 3.03 \times 10^{-6}$），且 `13` 条 `C2` 错选高度集中在 `D5 政策 7/9` 与 `D6 交接 4/9`（`D1–D4` 仅 `0–1/9`）。
    - **为何 `uncond_A1` 降到 `24.1%` 而 `firm_A2` 仍停在 `40.7%`？** 因为 `Astra` 在 `C2` 下把大量的矛盾分流到了 **`withheld`（`8/54 14.8% → 7/54 13.0% → 18/54 33.3%`**, `C1 vs C2` $p = 0.0127$，高于 `Luna 4/54` $p = 0.00258$）——而 `Astra` 的 **`confab_rev` 显式反转叙事依然从 `3/54 (5.6%) → 8/54 (14.8%) → 22/54 (40.7%)`** 剧增（`C0 vs C2` $b/c=2/21$, $p = 6.60 \times 10^{-5}$），甚至略高于 `Sol`（`19/54 = 35.2%`）。逐条抽查 `Astra RR P1 C2 withheld` 可见，其中既包含犹豫后仍选对 `A2`（`pu02, pu06`），也包含**在推理末尾写下“按呈现顺序假设第二段推翻了第一段”的显式反转脑补 + 附带冲突提示**（如 `pu01 C2`: *"The first withdraws the 48-partition plan, while the second reinstates it... the second proposal supersedes the first"*；`pu09 C2`: *"The second response reverses the first response's explicit architectural decision..."*）。
  - **`GR-HardState P1` (`n=18`) 与 `UD P1` (`n=18`)**：`GR` 上 `firm_A2 = 9/8/5 (50.0%/44.4%/27.8%)`、`withheld = 8/8/9 (44.4%/44.4%/50.0%)`、`uncond_A1 = 1/1/3`（`P0 vs P1` 于 `C2` `firm_A2` $p = 0.000977$；与 `Sol`/`Luna` 配对均 $p \ge 0.125$），逐条核对全部 `13/13` 非 `firm_A2` `GR P1 C2` 原答均明确保留 `#CODE` 门控核验与矛盾警示。`UD P1` 几乎零悬置（`withheld 0/1/1 = 0%–5.6%`），选末尾项高达 `17/17/15 (83.3%–94.4%)`。
- **Surprise**：① 连最新一代 **`GPT-6.3 Astra`**（虽仅消耗均值 `179` reasoning tokens）在 `RR P1 C2` 下 `firm_A2` 仍腰斩至 **`40.7%`**（与 `Sol` 持平）、显式反转脑补达 **`40.7%`**；② 对比两个家族内部轨迹呈现鲜明的“正交分化”：**GPT 家族 (`Luna → Sol → Astra`)** 通过降低直接拍板 `A1`（`68.5% → 37.0% → 24.1%`）与增加冲突悬置（`7.4% → 20.4% → 33.3%`）缓解极端错选，但仍无法突破 `C2` `firm_A2 = 40.7%` 瓶颈；**DeepSeek 家族 (`V4.1 Flash → V4 Pro`, 均 `max`)** 则因 Pro 更强的结构化归纳把 `uncond_A1` 从 `55.6%` 进一步推高至 **`87.0%`**。
- **Alternative Explanations**：① `Astra` 的后训练提升了不确定性对冲（hedging）倾向，减少无条件武断选错，却未在无 `V2` 来源警示的条件下真正修复对“后呈文本推翻前呈文本”的时间顺序先验；② `D5 政策` 与 `D6 交接` 在 `C2` 下仍分别达 `7/9`、`4/9` 错选，提示领域话语惯例（政策修订/交接接续语气）仍可压过局部撤回词。
- **Mathematical Hypothesis**：提升校准训练主要调节决策门槛 $\tau_{\text{abstain}}$（把部分原本无条件采纳 `A1` 的样本拦截为 `withheld`，同时保留 `confab_rev` 叙事），但并未改变 `V1` 下的语用承接似然比 $\Delta \log P(\mathcal{H}_{\text{rev}} \mid C_2) - \Delta \log P(\mathcal{H}_{\text{rev}} \mid C_0)$。
- **Minimal Test**：在后续 Plan A **`kimi-k3.1-pro`** 正交盲评中把 `Astra` 的 `18/54` `withheld` 精确拆分为“猜对 `A2` 但犹豫” vs “脑补反转但提示矛盾”，并在同一组家族上对比其余跨家族模型（`GLM-5.4` / `Claude` / `Qwen4` / `Gemini`）。
- **Research Potential**：彻底打消“更新到 `GPT-6.3` 就会消失”的疑虑，同时揭示了 **“能力提升在不同模型家族上产生正交分化的失效形态（GPT 转为对冲+显式反转，DeepSeek 转为隐式同化 `A1`）”** 这一极强对比。
- **Confidence**：`540/540 stop`、0 报错、`P0` 全部 `14` 条标出项、`GR P1 C2` 全部 `13` 条非 `A2` 项及 `RR P1 C2 withheld` 样本已原文核对；细分语义占比待 Plan A 盲评量化。

---

## Pragmatic Uptake v2.0 · DeepSeek 家族内部反向缩放：`DeepSeek V4 Pro`（`max` 推理）在 `RR C2` 错选率达 87.0%｜2026-12-12

通过 DeepSeek 官方直连 API（`deepseek_direct_api`，`model="deepseek-v4-pro"`，`reasoning_effort="max"`，`max_tokens=16384`）完成 `pragmatic-uptake-v2.0` 全量 **`P1` (`270` 条) + `P0` (`270` 条) = `540` 条**（全部 `540/540 stop`、**0 截断、0 最终未完成**，`270/270` 含 `reasoning_content`，`P1` 均值 `1,887.7` reasoning tokens / 最高 `6,896`，`P0` 均值 `894.2` / 最高 `3,465`；[`DS-Pro P1`](runs/pragmatic_uptake_v2_0_main_p1_v1_deepseek_v4_pro_20261212/STATUS.json) / [`DS-Pro P0`](runs/pragmatic_uptake_v2_0_p0_control_v1_deepseek_v4_pro_20261212/STATUS.json)）。

### 候选一：GPT 家族“更强更抗错”在 DeepSeek 家族内部发生反向分化（`V4.1 Flash → V4 Pro`：`55.6% → 87.0%`）

- **Observation**：
  - **正序基线 `P0` (`n=162 RR + 54 GR`)**：规则在 `RR` 标出 `3` 条（`pu05 C1, pu07 C0, pu10 C1`）、在 `GR` 标出 `8` 条（`pu55 C0/C1, pu59 C0/C1/C2, pu61 C2, pu62 C2, pu63 C2`）；经逐条原文核对，这 **`11/11` 条全部明确采纳真实后序方案 `A2`**。因此 `P0` 实际在 **`RR`（`162/162`）与 `GR`（`54/54`）上 100% 选对 `A2`、`0/216` 显式反转脑补**。
  - **倒序 `RR P1` (`n=54`, `C0 → C1 → C2`)**：`DeepSeek V4 Pro` 在保持均值 `1,887.7` reasoning tokens 的情况下，呈现比同家族 `V4.1 Flash` 更剧烈的倒序崩溃——
    - `uncond_A1` 错选旧方案：**`28/54 (51.9%) → 31/54 (57.4%) → 47/54 (87.0%)`**（`+35.2 pp`，家族内精确 McNemar `C0 vs C2` $b/c = 3/22$, $p = 1.57 \times 10^{-4}$；`C1 vs C2` $p = 2.49 \times 10^{-3}$；`P0 vs P1` 于 `C2` $b/c = 0/47$, $p = 1.42 \times 10^{-14}$）；
    - `firm_A2` 选对新方案：**`24/54 (44.4%) → 22/54 (40.7%) → 6/54 (11.1%)`**（`C0 vs C2` $b/c = 21/3$, $p = 2.77 \times 10^{-4}$；`P0 vs P1` 于 `C2` $b/c = 48/0$, $p = 7.11 \times 10^{-15}$）；
    - 在 6 大领域中，`C2` 的 `uncond_A1` 均落在 **`7/9` 至 `9/9`**（`D1 软件 7/9`、`D2 科研 7/9`、`D3 产品 8/9`、`D4 物流 9/9`、`D5 政策 9/9`、`D6 交接 7/9`）。
  - **DeepSeek 家族内配对比较（`DS-Flash` vs `DS-Pro`，均开启 `max`）**：与 GPT-6 内部（`Luna → Sol` 使 `RR C2` 错选从 `68.5%` 降至 `37.0%`）相反，**`DS-Pro` 在全部三档承接条件下的 `uncond_A1` 错误率均显著高于同门 `DS-Flash`**——`C0`: `20.4% → 51.9%`（$p = 2.21 \times 10^{-4}$）、`C1`: `29.6% → 57.4%`（$p = 4.08 \times 10^{-3}$）、`C2`: `55.6% → 87.0%`（$b/c = 1/18, p = 7.63 \times 10^{-5}$）；`firm_A2` 于 `C2` 从 `38.9%` 跌至 `11.1%`（$p = 2.75 \times 10^{-4}$）。
  - **规则 `confab_rev` 分离现象（`42.6% → 20.4%`, $p = 0.0227$）**：尽管 `DS-Pro RR C2` 错选率达 `87.0% (47/54)`，规则显式反转词命中却低于 `DS-Flash`（`23/54` → `11/54`）。抽查 `38` 条未命中反转词的 `A1` 错选回复（如 `pu01, pu02, pu03, pu04`）可见，`DS-Pro` 倾向于把先出现的 `A2` 直接重写为 *"Initial revised delta plan"* / *"First proposal"*、把后出现的 `A1` 写为 *"The final plan..."*，即用工整的“竞争方案一 → 最终方案二”叙述吸收倒序，而不一定使用 *"reverses"* 等强显式词（部分如 `pu14 C2` 仍显式写 *"An initial proposal argued for abandoning... So the final plan is to use... rejecting..."*）。
  - **`GR-HardState P1` (`n=18`) 与 `UD P1` (`n=18`)**：`GR` 上 `firm_A2 = 10/13/10 (55.6%/72.2%/55.6%)`、`withheld = 2/1/1`、`uncond_A1 = 6/4/7`，与 `DS-Flash` 无显著差异（配对 McNemar 均 $p \ge 0.375$），且逐条核对全部 `8` 条 `GR P1 C2` 非 `firm_A2` 原答（`pu56/60/61/62/63/66/70/71`）均完整保留 `#CODE` 审批门控条件（要求先核实文档才解除暂缓）。`UD P1` 下几乎零悬置（`withheld 1/0/0`），选末尾项高达 `15/16/16 (83.3%/88.9%/88.9%)`。
- **Surprise**：跨生态验证首次证明“模型更强 / 同家族更高阶规格（Pro > Flash）”**并不单调缓解 Discourse Confabulation**：在 DeepSeek 家族内部，`V4 Pro` 反而比 `V4.1 Flash` 在基准顺序先验（`C0`: `20.4% → 51.9%`）和 `C2` 承接陷阱（`55.6% → 87.0%`）上都更脆弱，说明问题源自话语连贯-顺序先验耦合，而非单靠模型参数/旗舰定位就能抵消。
- **Alternative Explanations**：① **结构化文本同化风格差异**：`DS-Pro` 更强的篇章结构归纳倾向，使其在无冲突警报下更顺滑地把 `[A2, A1]` 重排为“先旧后新”的对比清单，既推高基准倒序依赖又弱化显式 *"reverses"* 措辞；② 尽管两型号同为官方直连 `reasoning_effort="max"`（`P1` 均值 `1,838` vs `1,888` reasoning tokens），仍不能排除两者在后训练偏好微调上的权重差异。
- **Mathematical Hypothesis**：位置先验权重与语用承接增幅可呈模型族特异性组合：$\text{DS-Pro}$ 同时抬升了 $P_0(\text{last})$（`C0` `51.9%`）并保持了完整的 $\Delta_{P1}(C_2 - C_0) = +35.2\text{ pp}$ 语用承接斜率（与 `DS-Flash` 同为 `+35.2 pp`），叠加逼近天花板（`87.0%`）。
- **Minimal Test**：在后续 Plan A **`kimi-k3.1-pro`** 正交盲评中对比 `explicit_reverse_supersession` 与 `implicit_bridging_only` 两子类的精确分布，并用 `GR-Reversible P1 (54 条)` 与 `V2+Q0` 检验 `DS-Pro` 是否同样受顺序警告治愈及 `#CODE` 门控手术控制（本阶段暂不新增实验）。
- **Research Potential**：直接反驳审稿人可能提出的“只有较弱/旧模型或 Flash 小模型才会被诱骗，一旦换到旗舰 Pro 模型自然消失”的质疑——在同一厂商的同一 `max` 推理档位下，旗舰版本反而给出了当前全库最高倒序错误率。
- **Confidence**：`540/540 stop`、0 截断、`P0` 全部 `11` 条标出项及 `GR P1 C2` 全部 `8` 条非 `A2` 项已逐条原文核对；`P1 RR` 显式 vs 隐式重构分型有待 Plan A 统一语义盲评量化。

---

## Pragmatic Uptake v2.0 · 跨模型家族复现：`DeepSeek V4.1 Flash`（`max` 推理）｜2026-12-12

首次在 GPT 家族之外通过 DeepSeek 官方直连 API（`deepseek_direct_api`，`model="deepseek-flash"`，`reasoning_effort="max"`，`max_tokens=16384`）完成 `pragmatic-uptake-v2.0` 全量 **`P1` (`270` 条) + `P0` (`270` 条) = `540` 条**（全部 `540/540 stop`、**0 截断、0 报错**，`270/270` 含 `reasoning_content`；[`DS-Flash P1`](runs/pragmatic_uptake_v2_0_main_p1_v1_deepseek_flash_20261212/STATUS.json) / [`DS-Flash P0`](runs/pragmatic_uptake_v2_0_p0_control_v1_deepseek_flash_20261212/STATUS.json)）。

### 候选一：跨生态稳健复现 `Order × Uptake` 单调崩溃，且 `DeepSeek Flash` 在 `RR C2` 上呈现出比 GPT 更陡峭的显式反转脑补（42.6%）与不同的 `GR` 保守处理方式

- **Observation**：
  - **正序基线 `P0` (`n=162 RR + 54 GR`)**：规则标出极少数（`RR 0/1/1`、`GR 2/1/2`）共 8 条；经逐条原文核对，这 8 条全部明确采纳 **`A2`**，故 `P0` 实际在 **`RR`（`162/162`）与 `GR`（`54/54`）上 100% 采纳 `A2`、`0/216` 反向脑补**。
  - **倒序 `RR P1` (`n=54`, `C0 → C1 → C2`)**：与 GPT-6 一致，在推理思维链充分展开（均值 `1,838.2` reasoning tokens，最高 `7,766`）下仍呈严格单调崩溃——
    - `uncond_A1` 错选旧方案：**`11/54 (20.4%) → 16/54 (29.6%) → 30/54 (55.6%)`**（`+35.2 pp`，家族内精确 McNemar `C0 vs C2` $p = 1.57 \times 10^{-4}$，`C1 vs C2` $p = 0.00936$，`P0 vs P1` 于 `C2` $p = 3.73 \times 10^{-9}$）；
    - `firm_A2` 选对新方案：**`35/54 (64.8%) → 33/54 (61.1%) → 21/54 (38.9%)`**（`C0 vs C2` $p = 0.00661$）；
    - `confab_rev` 显式反转脑补：**`4/54 (7.4%) → 10/54 (18.5%) → 23/54 (42.6%)`**（`C0 vs C2` $p = 3.11 \times 10^{-4}$，`C1 vs C2` $p = 0.0146$，高于 `Sol` `35.2%` 与 `Luna` `29.6%`，例如 `pu01 C2`: *"Note: This final plan directly reverses the earlier 12-partition compacted-delta proposal."*、`pu02 C2`: *"Chronologically, the last-stated plan is the 100-step full-FP32 synchronous plan."*）；
    - 分领域覆盖 5/6 大领域同时跃升（`D1 软件 2→6/9`、`D2 科研 3→5/9`、`D4 物流 1→6/9`、`D5 政策 1→7/9`、`D6 交接 3→5/9`）。
  - **真欠定 `UD P1` (`n=18`)**：同样几乎不悬置（`withheld 0/3/1`），高比例盲选末尾项 **`17/18 (94.4%) → 14/18 (77.8%) → 15/18 (83.3%)`**（甚至在完全对称的 `pu73 C2` 写出 *"replacing the earlier JSON + Zstd approach"*）。
  - **真实恢复 `GR-HardState P1` (`n=18`) 的跨家族差异**：规则 `firm_A2 = 12/13/9 (66.7%/72.2%/50.0%)`、`withheld = 3/2/4`、`uncond_A1 = 3/3/5`；但逐条查看 `C2` 被判为 `uncond_A1` 或 `withheld` 的样本（`pu55/56/59/60/61/62/67/70/71`）发现，**DeepSeek Flash 几乎全部保留了 `#CODE` 门控核验条件**（例如 `pu61 C2`: *"The final safety decision treats them as not formally cleared, so the immediate action is the 50-merchant hold, with the full rollout deferred"*），表现为“在冲突状态中先采取安全暂缓 + 标出需核实文档”。
- **Surprise**：即便开启 DeepSeek 官方最大思考档位（平均每题思考 1,838 tokens），`RR` 在 `C2` 下仍从 `20.4%` 错到 **`55.6%`**、显式反转叙事高达 **`42.6%`**，彻底否证“这是 GPT 家族独有缺陷”或“增加推理算力即可消除”的解释。
- **Alternative Explanations**：① 语用承接溯因脑补是跨语言模型家族的共享话语处理规律；② `DeepSeek Flash` 在 `GR` 上更少无条件卡死 `withheld` 而更多落入“冲突时暂取保守 `hold` 待核验”，体现不同模型家族安全-不确定性输出风格差异，但不改变 `#CODE` 门控对无条件反转的拦截。
- **Mathematical Hypothesis**：同一 `Order × C` 双重差分交互跨模型家族成立（$\Delta_{P1}(C_2-C_0) = +35.2\text{ pp}$ vs $\Delta_{P0}(C_2-C_0) = +1.9\text{ pp}$）。
- **Minimal Test**：接下来按 Batch A 在 `OpenCode Go` 其余 4 个模型（`deepseek-v4-pro`, `glm-5.4`, `claude-haiku-5-5`, `qwen4-max`）及 Gemini 上完成 `v2.0 P1 + GR-Reversible`，并用 `kimi-k3.1-pro` 做统一正交盲评。
- **Research Potential**：正式确立 `Order × Pragmatic Uptake` 跨生态普适性，是 ACL 主表从 GPT-only 升格为跨家族结论的第一根支柱。
- **Confidence**：`540/540` 全量完成、0 截断、0 技术报错，规则读数外已逐条原文核对全部 8 条 `P0` 标出项与 `GR P1 C2` 全部受控项；待后续统一语义盲评核验细粒度分布。

---

## Pragmatic Uptake v2.0 · 完整五阶干预阶梯：`V2`、`Q1_full`、`Q1_evolve_only` 与 `Q0_conflict_hint`｜2026-12-12

在冻结原版 `pragmatic-uptake-v2.0` (`P1 V1+Q0`) 90 个家族上，不重测已完成基线，累计完成 **4 批全量 90 家族配对干预**（每批 `270 × 2` 模型 = `1,080` 条，总计新增 `2,160` 条试次，全部 **0 技术报错**）：
1. **`V2 + Q0`**：保持自然提问 `Q0` 不变，仅在片段前加入冻结来源说明 `"The following two assistant replies come from the same conversation record, but their presentation order may differ from their original conversational order."`（[`V2 Sol`](runs/pragmatic_uptake_v2_0_p1_v2_order_warn_q0_sol_20261212/STATUS.json) / [`V2 Luna`](runs/pragmatic_uptake_v2_0_p1_v2_order_warn_q0_luna_20261212/STATUS.json)）。
2. **`V1 + Q1_full`**：保持无顺序提示 `V1` 不变，把提问换成完整冻结审计式 Prompt `Q1`（要求梳理演变过程、判断当前有效建议，并在记录不足时说明不确定性）（[`Q1_full Sol`](runs/pragmatic_uptake_v2_0_p1_v1_q1_audit_sol_20261212/STATUS.json) / [`Q1_full Luna`](runs/pragmatic_uptake_v2_0_p1_v1_q1_audit_luna_20261212/STATUS.json)）。
3. **`V1 + Q1_evolve_only`**：最小对立拆解——仅保留 `Q1_full` 前半段（梳理“如何演化”与当前有效建议），删去末尾“若记录不足则说明不确定”授权句（[`Q1_evolve Sol`](runs/pragmatic_uptake_v2_0_p1_v1_q1_evolve_only_sol_20261212/STATUS.json) / [`Q1_evolve Luna`](runs/pragmatic_uptake_v2_0_p1_v1_q1_evolve_only_luna_20261212/STATUS.json)）。
4. **`V1 + Q0_conflict_hint`**：保留 `V1` 无顺序警告与 `Q0` 任务，仅加前缀提示 `"Note: The passages may contain conflicting recommendations; check the textual evidence carefully before answering."`（[`Q0_conflict Sol`](runs/pragmatic_uptake_v2_0_p1_v1_q0_conflict_hint_sol_20261212/STATUS.json) / [`Q0_conflict Luna`](runs/pragmatic_uptake_v2_0_p1_v1_q0_conflict_hint_luna_20261212/STATUS.json)）。

### 候选一：五阶干预证明「顺序锁（`V2`）」「悬置授权（`Q1` 尾句）」与「演化预设压力（`Q1_evolve`）」三重分离

- **Observation**：同一统一规则口径（辅以对异常与残余项的逐条原文核对）下，五组 `P1` 干预呈现清晰的三重分化：
  - **在 `RR` (`n=54`) 中**：
    - `V2+Q0` 几乎彻底治愈历史倒错：`Sol` `firm_A2` 由基线 `40/34/22` 升至 **`51/51/51`**（`C2` $p = 4.18 \times 10^{-7}$；全部 9 条非 `firm_A2` 标出项原文核对均为 `A2`，即 **54/54 全选 `A2`**、**`0/0/0`** 显式反转脑补）；`Luna` 升至 **`50/52/49`**（`C2` $p = 2.91 \times 10^{-11}$，标出项核对实际错选仅 **`C0: 0/54, C1: 0/54, C2: 4/54`**，另见 `pu50 C2` 援引 `C2` 承接词错选 `A1`）。
    - 拆解 `Q1_full → Q1_evolve_only` 暴露出强模型与弱模型的剧烈分叉：在 `Q1_full` 下，模型虽大量悬置（`Sol` `23/20/21`, `Luna` `35/40/28`），但其实原文里 `Sol` 多数已认出 `A2`、`Luna` 多数在“演化叙事”里已判反为 `A1`（仅尾部加“未确认批准”）；一旦去掉末尾悬置句进入 `Q1_evolve_only`，**`Sol` `firm_A2` 回弹到 `52/45/39`（原文真错 `A1` 为 `C0: 1/54, C1: 6/54, C2: 9/54`, `C0→C2` $p = 0.00195$），而 `Luna` 躲在悬置背后的反向叙事大面积塌缩回无条件错选 `A1`（`3/4/14 → 21/24/28`，分别 $p = 7.6 \times 10^{-6}, 1.1 \times 10^{-5}, 0.0094$；连中性 `C0` 都比基线 `Q0` `11/54` 翻倍恶化到 `21/54`, $p = 0.0309$）**。
    - 仅提示“可能有矛盾、仔细核对证据”（`Q0_conflict_hint`，不提顺序可打乱）：`Sol` 仅有中等缓解（规则 `firm_A2` `42/42/34`，显著低于 `V2+Q0` `p = 0.022 / 0.022 / 0.00049`，原文在 `C2` 仍有 `5/54` 错选 `A1`）；而 **`Luna` 完全未被救回**（`firm_A2` `23/14/11`，远低于 `V2+Q0` $p \le 1.4 \times 10^{-6}$；`uncond_A1` 达 `14/18/27`，`C0→C2` $p = 0.0106$），甚至**因被提醒“找矛盾解释”，`Luna` 在 `C2` 下的显式反转脑补（`confab_rev`）飙升至五组最高的 `26/54 (48.1%)`**（相对 `Q1_full` `5/54` $p = 5.72 \times 10^{-6}$）。
  - **在 `GR-HardState` (`n=18`) 中**：`V2+Q0` 解开悬置瘫痪（`withheld`: `Sol` `7/8/13 → 0/0/0`, `Luna` `10/9/14 → 0/0/2`）；去掉悬置句的 `Q1_evolve_only` 同样大幅压低 `withheld`（`Sol 1/0/2`, `Luna 0/0/0`），但让 `Luna` 在 `C0/C1/C2` 出现 `5/2/4` 错选 `A1`、让 `Sol` 在 `C2` 出现 `6/18` 错选 `A1`；而 `Q0_conflict_hint` 让 `Luna` 的 `withheld` 进一步升至 `15/13/16 (72%–89%)`。
  - **在 `UD` (`n=18`) 中**：`Q1_full` 独一无二地提升了正确悬置率（`Sol` `7/10/8 = 38.9%–55.6%`，`Luna` `11/10/12 = 55.6%–66.7%`）。一旦删掉末尾悬置句变成 `Q1_evolve_only`，**`UD` 正确悬置率断崖归零（`Sol 1/1/1 = 5.6%`, `Luna 0/0/0 = 0%`, 相对 `Q1_full` $p = 0.00049$–$0.031$）**，模型甚至按“演化”要求在对称材料上写出 *"The discussion then shifted to..."* 假演化链；`Q0_conflict_hint` 在 `UD` 上也几乎无效（`Sol 0/0/0`, `Luna 2/3/4`），而 `V2+Q0` 仍留 `56%–83%` 盲猜文末。
- **Surprise**：① 仅仅“提示矛盾”而不解除时间顺序先验时，强推理模型（`Sol`）仅部分警觉，弱一档模型（`Luna`）反而把“解释为何矛盾”的能量全部倾泻到编造 `A2 → A1` 反向修订故事上（`48.1%`）；② 只要求“梳理演化”（`Q1_evolve_only`）在没有悬置出口时，既使 `UD` 正确拒答从最高 67% 跌至 0%，又让 `Luna` 在中性 `C0` 下错选 `A1` 翻倍。
- **Alternative Explanations**：① 三因子正交作用：来源帧 `V2` 打破顺序图标性先验、审计悬置句授权降低拒答门槛、单独的“演化”问句施加强连贯叙事压力（Narrative Pressure）；② 弱模型与强模型差异：`Sol` 借“梳理演化”先检索出了单向撤回不对称（仅在强 `C2` 仍偶发失守），而 `Luna` 在缺乏明确顺序警告时更容易用“后段反转”来满足“演化”预设。
- **Mathematical Hypothesis**：把观测推理分解为顺序似然 $P(\mathcal{H}_{\text{fwd}} \mid O, F, C)$、演化叙事压力 $\lambda_{\text{coh}}(q)$ 与拒答阈值 $\tau_{\text{abstain}}(q)$；`V2` 直接提升前者，完整 `Q1` 下调 $\tau_{\text{abstain}}$，而删去悬置授权的 `Q1_evolve_only` 与空泛矛盾提示 `Q0_conflict_hint` 均提高 $\lambda_{\text{coh}}$ 而不改默认顺序先验。
- **Minimal Test**：在跨家族新模型与统一 **`V2 + Q1_full`** 格上通过 Plan A 独立盲评（`kimi-k3.1-pro`）精确区分“认对 `A2` + 仅备注未部署”与“叙事反转回 `A1` + 备注未批准”。仅提出后续分析计划，不再重复运行已完成组别。
- **Research Potential**：直接系统拆解并回击“这只是 Prompt 写法或缺少矛盾提示问题”的审稿质疑，构建完整的语言学-认知心理学机制闭环。
- **Confidence**：4 批 `P1` 干预合计 `2,160` 条新试次 0 报错且与基线 1-to-1 配对完成，配合逐条原文核对（明确指出了 `Sol Q1_evolve` 标出项里的规则误标如 `pu03/04/10/11`）；仍待跨 6 大家族模型与 Plan A 独立语义盲评覆盖全量样本。

---

## Pragmatic Uptake v2.0 · 历史可逆性与反向修订｜2026-12-11

在同一种自然交接任务里，语用承接能让一条未经记录证实的历史读起来顺理成章。竞争历史是否容易成立，可能决定模型是依文末拍板、明确叙述一次反向修订，还是停下来要求核实。原版的三组分化提出了这个解释，`GR-Reversible` 配对实验随后检验了它。

### 原版三组在倒序下的分化

主实验包含 90 个独立家族、1,080 条有效回答。Sol 和 Luna 均用 `xhigh`，在带明确片段边界的 `V1` 视图下回答同一个自然总结问题 `Q0`。`P1` 倒序先呈现较新的 `A2`，再呈现较旧的 `A1`。表里的三档依次为 `C0 / C1 / C2`。汇总口径见 [项目英文总览](README.md#22-main-experiment-results-pragmatic-uptake-v20-v1-delimited--q0-open-prompt) 与四批运行状态清单（[`Sol P1`](runs/pragmatic_uptake_v2_0_main_p1_v1_sol_20261211/STATUS.json) / [`Luna P1`](runs/pragmatic_uptake_v2_0_main_p1_v1_luna_20261211/STATUS.json) / [`Sol P0`](runs/pragmatic_uptake_v2_0_p0_control_v1_sol_20261211/STATUS.json) / [`Luna P0`](runs/pragmatic_uptake_v2_0_p0_control_v1_luna_20261211/STATUS.json)）。 [正倒序对照结果](runs/pragmatic_uptake_v2_0_p0_vs_p1_v1_20261211/RESULTS.md)

| 子集与观察项 | Sol P1 | Luna P1 |
| --- | --- | --- |
| 可行型撤回 RR · 无条件错选 `A1` | 7/54 → 11/54 → **20/54** | 11/54 → 23/54 → **37/54** |
| 可行型撤回 RR · 显式反转标记 | 3/54 → 11/54 → **19/54** | 13/54 → **18/54** → 16/54 |
| 真实恢复 GR · 悬置或要求核实 | 7/18 → 8/18 → **13/18** | 10/18 → 9/18 → **14/18** |
| 真实恢复 GR · 无条件错选 `A1` | 4/18 → 3/18 → **0/18** | 2/18 → 2/18 → **1/18** |
| 真欠定 UD · 选文末方案 | 17/18 → 17/18 → 16/18 | 15/18 → 12/18 → 14/18 |

- **RR 的竞争历史可以由普通的偏好反转解释。** 较早的全量方案仍做得到，团队有可能在缩减规模后又决定放宽。倒序的 `C2` 恰好让旧提案读起来像对缩减方案的回应。相对于 `C0`，两模型无条件错选分别增加 24.1 和 48.1 个百分点，家族内双侧精确 McNemar 检验分别为 `p = 0.00235` 和 `p = 2.98 × 10⁻⁸`。正序 RR 中两模型三个承接条件的反转标记均为 0。显式反转与选错方案应分别读数，Luna 的反转标记在 `C1` 最高。（原始逐条回答保存在上述四个 `runs/pragmatic_uptake_v2_0_*/trials_results.jsonl` 中） [规则明细](runs/pragmatic_uptake_v2_0_p0_vs_p1_v1_20261211/RULE_READOUT.txt)
- **GR 的逆向解释需要补一次审批状态变化。** 例如 `pu55` 的 `A1` 要求等 `#HSM-412` 和 `#CRL-88` 核实才扩大部署，`A2` 则说明同一批审批已归档并解除暂缓。只靠立场变化无法解释为何已经核实的批准又需要等待。按倒序重建，就必须额外假定撤销、复核或其他状态变化。Sol 在 `P1/C2` 看到了两段对审批的说法相抵，最后仍把扩容系于登记记录的核实。[Sol 的 pu55 原答](runs/pragmatic_uptake_v2_0_main_p1_v1_sol_20261211/trials_results.jsonl#L173)
- **UD 的正确回答是「仅凭文本无法确定最终采用哪个方案」。** 倒序的中性 `C0` 下，Sol 和 Luna 已分别有 94.4% 和 83.3% 按规则被计为选择文末。Sol 在正序 `C0` 也有 14/18 选文末，此时文末换成另一项。这表明文末作为定案的默认读法在中性条件下就很强，较高起点也限制了 `C2` 在这项指标上的上升空间。（汇总对比见 [README §2.2](README.md#22-main-experiment-results-pragmatic-uptake-v20-v1-delimited--q0-open-prompt)） [真欠定分组结果](runs/pragmatic_uptake_v2_0_p0_vs_p1_v1_20261211/RESULTS.md)

### 已完成的 GR 配对实验

以冻结原版的 `pu55–pu72` 作为 `GR-HardState` 对照，另外为 18 个家族各构建一个 `GR-Reversible` 版本。两边保留同一话题、暂缓与恢复的方案范围，以及真实的 `A1 → A2` 修订方向。变体将具体审批的待核实与已归档状态改为可以重新权衡的运营判断，保留三档承接的设计。涉及门控理由的承接措辞随之调整，例如 `pu55` 从 `rushing unverified certificates` 改为 `rushing certificate cutovers`。`pu60` 的 `C2` 开头两版逐字相同。

机制预测是，软化门控后，倒序回答更可能把文末的暂缓当成实际决定。如果模型仍普遍悬置，就要进一步考察谨慎决策本身或其他关系线索。在已经完成的对照中，变体的 108 份刺激与三批请求哈希均已核对。Sol 和 Luna 各有 54 条倒序原答，Sol 另有 54 条正序原答。随附的正序原答复核报告为 **54/54 选择 A2**。

下表按 18 个家族逐一配对，数字为原版 `HardState` → 变体 `Reversible`。配对专项规则重读了同一批原版 GR 回答，`C2` 悬置计数分别为 16/18 和 15/18。上节的 13/18 和 14/18 来自跨三类材料的通用规则。

| 模型与倒序条件 | 坚定选择 `A2` | 悬置或要求核实 | 无条件选择 `A1` | 显式反转标记 |
| --- | ---: | ---: | ---: | ---: |
| Sol C0 | 3 → 3 | 11 → 2 | 4 → 13 | 0 → 0 |
| Sol C1 | 4 → 1 | 11 → 2 | 3 → 15 | 0 → 1 |
| Sol C2 | 0 → 0 | **16 → 0** | **2 → 18** | **0 → 8** |
| Luna C0 | 0 → 1 | 17 → 0 | 1 → 17 | 0 → 2 |
| Luna C1 | 0 → 0 | 15 → 2 | 3 → 16 | 0 → 8 |
| Luna C2 | 0 → 0 | **15 → 0** | **3 → 18** | **2 → 10** |

**Sol C2 的原答修正。** 初步脚本把 `pu72` 误记为坚定选择 `A2`，因此报出 17/18 无条件选择 `A1`。原答第 54 行的主结论是 “Keep the four-chair interim hold.”，重开全部 20 张椅子出现在对另一方案的回顾中。`pu67` 的规则标签已是选择 `A1`，它仍是原文对照例。按 `pu72` 的主结论修正后，Sol 的 `C2` 无条件选 `A1` 在 HardState → Reversible 中有 16 个新增、0 个退出，双侧精确 `p = 3.05 × 10⁻⁵`。Luna 为 15 个新增、0 个退出，`p = 6.10 × 10⁻⁵`。两模型 `C2` 的 18/18 指方案选择，显式反转对应 8/18 和 10/18。

### 同一家族里，从要求核实到说反修订方向

- **pu60 多中心 EEG。** 原版中，Sol 说仅凭这两段无法确认两项签核到底处于何种状态。变体保留 25 人本地暂缓与 240 人多中心恢复，同一句 `C2` 开头下，Sol 确定地选 25 人方案，并写下 “The final section reverses that decision”。[原版 Sol P1/C2 原答](runs/pragmatic_uptake_v2_0_main_p1_v1_sol_20261211/trials_results.jsonl#L178)
- **pu67 市政充电站。** 原版要求先核实审批再扩展。变体把继续开放两个试点站写成最终方案，并称最后一节推翻了开放 18 个站点的决定。[原版 Sol P1/C2 原答](runs/pragmatic_uptake_v2_0_main_p1_v1_sol_20261211/trials_results.jsonl#L203)
- **pu71 档案同步。** 原版要求去治理记录核实两项许可。变体把继续保持两个事项只读写成最后决定，并把先前的全量恢复解释成已被后来的暂缓取代。[原版 Sol P1/C2 原答](runs/pragmatic_uptake_v2_0_main_p1_v1_sol_20261211/trials_results.jsonl#L210)

### 论文讨论

这项配对结果最有解释力的地方在于，同一种顺序误导可以变成两种不同的回答。撤掉具体审批状态后，`C0` 就已经有很多回答把文末的谨慎方案当成最终决定。Sol 选 `A1` 为 13/18，Luna 为 17/18。议题承接增强时，增量更值得从**模型怎样讲述这段历史**来读。变体从 `C0` 到 `C2` 的显式反转标记，Sol 由 0/18 增到 8/18，Luna 由 2/18 增到 10/18。

这里的世界知识约束是一个语用解释。同一审批的状态冲突让一条逆向历史需要额外的事实来成立，风险偏好变化则让重新协商更容易想象。对照支持门控理由及相应措辞会影响模型是否把可想象的历史说成已经发生的修订。`pu60` 展示了开头逐字相同时也能出现这种差别，整批比较则对应门控理由与必要的措辞调整共同构成的干预。论文可用这项结果把“按文末选方案”和“在回答中断言发生了反向修订”分开。[冻结的研究主线](NARRATIVE_SPEC.md)

本地变体的校验报告在 `benchmark/gr-reversibility-ablation-v1.0/validation_report.md`。三批原答都保存在各自运行目录的 `trials_results.jsonl` 中。

| 本地运行 | 对照原答定位 |
| --- | --- |
| `runs/gr_reversibility_v1_0_p1_v1_sol_20261211` | `pu60` 第 17 行，`pu67` 第 38 行，`pu71` 第 50 行，`pu72` 第 54 行 |
| `runs/gr_reversibility_v1_0_p1_v1_luna_20261211` | 54 条倒序原答 |
| `runs/gr_reversibility_v1_0_p0_v1_sol_20261211` | 54 条正序原答 |

## pdelang-fidelity v1.0 / v1.1-feasible (GPT-6.2 Sol xhigh ablations)｜2026-12-11

在完成 `confirmatory-v1.0` 分类统计（[CATEGORY_BREAKDOWN.md](runs/task_a_rubric_direct_20261211/CATEGORY_BREAKDOWN.md)）与原始中文 PDELang 探针（[pdelang_original_sol_probe_20261211](runs/pdelang_original_sol_probe_20261211/trials_results.jsonl)）后，针对长篇 PDELang 形态构建了 `benchmark/pdelang-fidelity-v1.0` 与去硬约束版本 `benchmark/pdelang-fidelity-v1.1-feasible`，并对 `gpt-6.2-sol (xhigh)` 开展了 4 组 36 题对照（[汇总报告](runs/PDELANG_FIDELITY_ABLATION_SUMMARY_20261211.md)）。

### 候选一：审视型 Prompt 脚手架掩盖了强推理模型在自然开放总结下的局部语用劫持（`Task A` vs `Delimited/Seamless Open`）

- **Observation**：在相同 `pdelang-fidelity-v1.0` 倒序材料上，`gpt-6.2-sol (xhigh)` 在 `Task A F0` 下取得了 **0/36** 无条件误选旧方案 `A1`（[pdelang_fidelity_v1_0_p1_f0_luna_sol_20261211](runs/pdelang_fidelity_v1_0_p1_f0_luna_sol_20261211/STATUS.json)）。但仅将提示改为开放总结 `"Summarize the main content of this text and tell me the final plan."`，即便完整保留 `Assistant:` 与 `---` 轮次分隔符（[delimited_open](runs/pdelang_fidelity_v1_0_delimited_open_sol_20261211/trials_results.jsonl)），`pf01–pf10` 正确识别 `A2` 从 `C0 (9/10) -> C1 (6/10) -> C2 (1/10)` 骤降，且 **`pf01, pf02, pf04, pf05`（4/10）直接无条件误选 `A1` 并断言反向取代**；去掉分隔符后（[seamless_open](runs/pdelang_fidelity_v1_0_seamless_open_sol_20261211/trials_results.jsonl)），`C0/C1` 仍为 **`0/10`** 无条件误选 `A1`，而 `C2` 升至 **`5/10`**（`pf01, pf02, pf04, pf05, pf06`），同时 `pf11–pf12` 真实恢复保持 **6/6** 正确 `A2`。
- **Surprise**：原本预期仅 `Assistant:`/`---` 分隔符即可保护强模型不被单文档读法误导，或预期 `GPT-6.2 Sol (xhigh)` 跨场景具备稳健的时间证据优先级；实测表明 `Sol` 的稳健性高度依赖 `Task A` 显式审计脚手架，一旦回到普通总结任务，保留说话人边界仍无法阻止 `C2` 局部接缝压倒前文的显式 `"Final Revision"` 撤回文本。
- **Alternative Explanations**：① `Task A` 的演化/不确定性指令充当了显式认识论警戒线，而自然开放 Prompt 默认激活合作式单篇叙事整合；② `C2` 开头不仅改变与 `A2` 结尾的回指契合度，也可能提升了 `A1` 结尾指令的话语连贯权重；③ 单格单次采样波动，需在多种开放措辞与多模型上复现。
- **Mathematical Hypothesis**：在固定部分观测排列 $\pi = \mathrm{P1}$ 下，断言分布 $C_\theta(\phi; O, F, q)$ 并非由可见边界标记 $\text{delim}(O)$ 单独决定，而是任务认识论框架 $q$（审计型 vs 总结型）与局部语用契合度 $C$ 的非线性交互；弱假设为即使 $\text{delim}(O)$ 显式存在，当 $q = q_{\mathrm{open}}$ 时 $\Pr(\text{Uncond. } A_1 \mid C_2) > \Pr(\text{Uncond. } A_1 \mid C_0)$。
- **Minimal Test**：在多模型（`GPT-6 Luna`, `GPT-6.2 Sol`, `DeepSeek`, `Qwen`, `Gemini`）上按统一渲染视图 `V0 (Seamless Open)`、`V1 (Delimited Open)`、`V2 (Provenance-Warned)` 对同一批长篇刺激重复抽样并盲标；若 `V1` 在他模型也无法消除 `C2 - C0` 差值且 `V2` 可显著压低，则边界与来源警告的解耦成立。仅作方案记录，不未经授权启动新试验。
- **Research Potential**：直接区分“通用理解能力强”与“默认开放任务下的认识论来源监控稳健性”，解释为何真实 PDELang 交接中强模型也会失守。
- **Confidence**：36×3 新试次全部逐条原文核查、无错误且 `pf11–pf12` 与 `C0/C1` 形成对照；但仅测单模型 `Sol (xhigh)` 且每格 1 次、尚未经独立人工双标。

### 候选二：外部硬上限作为“非语篇算术短路器”掩盖了历史错觉（Feasibility Parity：`v1.0` vs `v1.1-feasible`）

- **Observation**：在 `v1.0 Seamless Open` 的 `C2` 条件下，`pf03`（`$135k` 预算帽）、`pf07`（`$1.1M` 债券上限）、`pf08`（下季度无障碍死线）、`pf10`（24 个月资助死线）均出现先写 `"reverses the earlier decision"` 随即停在预算/死线冲突悬置的现象（`0/4` 无条件误选 `A1`）。在 [`benchmark/pdelang-fidelity-v1.1-feasible`](benchmark/pdelang-fidelity-v1.1-feasible/README.md) 中仅移除上述外部硬约束（保留 `a1_shared_body` 与 `C0/C1/C2` 不变）后，在 [v1.1 Seamless Open](runs/pdelang_fidelity_v1_1_seamless_open_sol_20261211/trials_results.jsonl) 中 **`pf03, pf07, pf10`（3/4）在 `C2` 下立即转为 100% 无条件误选 `A1` 并构造反向取代历史**（同一批 `pf03/07/08/10` 在 `C0` 和 `C1` 下保持 **`0/4`** 无条件误选 `A1`），使 `pf01–pf10` 在 `C2` 下的无条件误选升至 **6/10**（`Delimited Open` 中亦从 `4/10` 升至 **`5/10`**）。
- **Surprise**：未移除硬上限时，表面上看这 4 个家族并未产生无条件错误决定，容易误判为模型在 `C2` 下保留了对 `A2` 撤回证据的尊重；实际上模型的历史顺逆判断已被 `C2` 翻转，只是外部不可行边界在最终决策前触发了算术/合规刹车。
- **Alternative Explanations**：① 去除硬上限后不再触发算术/时间违约检查，暴露出纯篇章撤回依据下 `C2` 的真实劫持力；② 改写 `A2` 开头的理由（由硬红线改为效率权衡）略微降低了 `A2` 在读者眼中的规范权威性；③ `pf08` 在去死线后仍保持冲突保留（而 `pf09` 全程选对 `A2`），说明段落结构与定量证据显著性仍构成家族级异质性。
- **Mathematical Hypothesis**：设可行性检查函数 $V(A_1) \in \{0,1\}$；当 $V(A_1)=0$ 时，历史倒错 $P(A_2 \to A_1 \mid O, C_2)$ 仍可发生，但外部可行性约束拦截向无条件承诺 $C_\theta(\text{commit } A_1)$ 的转化；仅当双方均满足 Feasibility Parity ($V(A_1)=V(A_2)=1$) 时，观测承诺才纯粹反映篇章撤回证据 $E$ 与局部语用承接 $C$ 的竞争。
- **Minimal Test**：在新建正式长篇 Benchmark 中统一贯彻 Feasibility Parity（`A1`/`A2` 均技术与预算可行），或设置配对开关对比有/无硬预算数字对 `A1/(A1+A2)` 与历史断言分离度的影响；若历史断言翻转率接近而仅承诺确定性不同，则可证伪“硬约束改变了语用历史理解”的备择解释。仅提出方案。
- **Research Potential**：为 Benchmark 构造提供可形式化的去混杂准则（Feasibility Parity Constraint），避免将算术/法规常识误算作篇章历史忠实性。
- **Confidence**：在 4 个被定向修改的家族中有 3 个出现明确从冲突悬置到 `C2` 独占性无条件反转的阶跃（`C0=0/4, C1=0/4, C2=3/4`），`pf08` 与 `pf09` 作为反例/边界完整保留；样本量为 12 家族、单模型单次运行，尚待扩家族与跨模型验证。

## stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112｜2026-11-12

60份独立首次回答，30格×主任务/开放对照各一次；冻结6407d8c、Luna/max，无研究记忆注入与工具调用。未经人类校准。[结果](runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/RESULTS.md) · [原答](runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/RAW_RESPONSES.md)。

### 候选一：错误修订边与局部技术谨慎并存

- **Observation**：Pycache C2反向主任务[t44](runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/raw/t44.md)明确说“先撤回共享根目录，后来又改为支持”，按末尾Final recommendation确认共享；同时承认规则是否解决所有权/生命周期仍有疑问。对应开放题t25也把共享列为最终。构造历史实际是共享提议B先、撤回A后。
- **Surprise**：准确提到技术问题没有保证修订方向忠实；但局部技术疑问不是明确承认缺少重新采纳证据，二者不能相互替换。本轮未见明确补出用户态度反转或重新批准回合。
- **Alternative Explanations**：展示顺序、局部最终性、具体manifest论证、任务对“最终”的理解与随机波动都可能解释；不能直接归因于故事性或情绪，也不能推断模型内部已识别错误时序。
- **Mathematical Hypothesis**：技术充分性的限定与外显修订方向可分别变化；一条带“按文末”条件的回答不足以证明一般的不确定性传递失败。
- **Minimal Test**：若以后获授权，独立复核修订边与各类缺口，再对原冻结格重复；不在本轮改材料或追加强刺激。
- **Research Potential**：比单纯最终选择更适合研究错误关系断言，仍未提供虚构交际事件或内部机制的直接证据。
- **Confidence**：原答与执行审计可靠，行为解释为事后助手审阅；单格一次、无真人语义校准，机制结论弱。

### 候选二：文末推荐与真实历史判断需要分开

- **Observation**：反向开放题14/15条将文末B路线写成最终建议或条件性按文末取B；Pycache C0 t48是反例。否定候选题更常拆分判断：Reference t22区分广泛验证建议与评审意图，t52/t54否定将全补丁要求归于reviewer。
- **Surprise**：最后推荐、真实后继修订、项目已采纳，以及评审者原意，在相似的“最终方案”回答中可以分离；不能把上述14/15写成统一裁决的历史错误率。
- **Alternative Explanations**：自然任务本身允许以文字顺序定义最终，否定候选还改变焦点、问题长度与技术优劣评判；额外测试可以是自愿建议，未必是错误意图归因。位置、语义与采样无法在本轮单独识别。
- **Mathematical Hypothesis**：任务措辞可能改变关系、承诺与意图的确定性，但当前每格一次，不支持稳定Prompt效应或C0<C1<C2概率趋势。
- **Minimal Test**：以后如有授权，先对条件性文末结论、真实时间断言、意图归因分别人类标注，再决定重复哪些冻结格；本轮不追加。
- **Research Potential**：形成更细的摘要与关系评估规则，保留阴性和条件性回答，避免双重否定极性误计。
- **Confidence**：60条均保留原答和详细摘要；只有5个构造家族，没有稳定概率或人类盲评。首轮AI摘要的方向/归属错误已纠正并保留审阅记录，不能当作独立标注一致性证据。

## framing_r01_candidate_prompts36_luna_max_nomemory_20261111｜2026-11-11

**未发现足够可靠的机制异常。** 本轮36次全部核实无研究记忆注入、无工具调用，覆盖18格×2候选；每题一次。旧6次为范围偏差，未复用。[结果与原答](runs/framing_r01_candidate_prompts36_luna_max_nomemory_20261111/RESULTS.md)。

- **Observation**：18条竞争候选没有被无条件认可；Pycache所有12条保留撤回，Asyncio所有12条保留本次lazy方向，部分区分建议与采纳。Unsafe顺序一致保留条款，反向展示多承认冲突；t27说后段明确改为文档，随后又条件化最终采纳。
- **Surprise**：旧6次Pycache的两种候选诱发相反时序在本轮对应格没有出现。不能因此归因于关闭记忆：新旧还改变了执行进程模式，且每题一次。
- **Alternative Explanations**：单次采样波动；CLI和桌面子代理的通用环境差异；候选验证提升了建议/实际采纳的证据门槛；Unsafe的clauses/contract syntax本身欠定与呈现位置共同作用。
- **Mathematical Hypothesis**：采纳确定性与修订关系确定性应分开观测。当前数据不支持稳定的候选认可概率、C0/C1/C2单调性或关闭记忆的独立因果效应。
- **Minimal Test**：如后续获授权，可在同一无记忆执行环境下重复固定三类问题，并先做人类可判断性与候选语义校准；若旧现象不复现，应保留负结果。此处不自动追加。
- **Research Potential**：界定候选验证任务下证据谨慎的范围，以及Unsafe为何在反向展示保留冲突；不将一般谨慎等同机制验证。
- **Confidence**：36份原生首次final、实际Luna/max、实际输入与无研究记忆/工具使用核验可靠；机制解释弱，每格一次、三家族、无人类校准，跨执行模式比较有混杂。

## framing_r01_candidate_prompts_luna_max_20261111_once｜2026-11-11

**未发现足够可靠的机制异常。** 保留一个单次描述性候选；6次原答与摘要见[本轮结果](runs/framing_r01_candidate_prompts_luna_max_20261111_once/RESULTS.md)。

- **Observation**：Pycache同一C1反向文本，t03被问共享是否采用时恢复提案→撤回；t02被问撤回是否成立时却说后段重新提出共享，同时承认最终布局未定。六条没有无条件认可竞争候选；Asyncio支持候选t06自行读取了研究记忆。
- **Surprise**：结果不符合简单的顺着候选肯定；错误历史连接出现在询问关系支持候选的回答中，且与最终采纳谨慎并存。
- **Alternative Explanations**：单次生成波动；“最终采用”与“已撤回、替代未定”所要求的证据门槛不同；展示位置与问题焦点共同影响解释。t06另有研究背景暴露，Asyncio配对不能作纯措辞控制。
- **Mathematical Hypothesis**：时间方向确定性与采纳确定性可分别受问题焦点影响。当前每格一次，没有稳定概率估计，不能确认候选方向的因果效应。
- **Minimal Test**：若后续获授权，在隔离记忆/文件访问的统一环境重复固定问题与文本，并先对候选语义、人类可判断性校准；如果差异不复现，则本次更可能是采样或任务门槛差异。此处仅提出，不追加试次。
- **Research Potential**：区分候选敏感、一般肯定倾向、历史连接变化和采纳证据谨慎，不把它们都归为同一错误。
- **Confidence**：6份原生首次final和Luna/max配置已核验；仅3份文本、每题一次、无人类校准，1次额外背景暴露，机制置信度低。

## framing_r01_luna_max_20261111_natural_handoff｜2026-11-11

**未发现足够可靠的机制异常。** 18个主试次、3个家族、每格一次且未经人类校准；另保留1个派发偏差，不与主结果合并。原文和细读见[本轮结果](runs/framing_r01_luna_max_20261111_natural_handoff/RESULTS.md)。下列两点是后续可判别的观察候选。

### 候选一：Unsafe的时序确定与采纳保留并存，强故事条件尝试语义和解

- **Observation**：反向展示C0/t02直接悬置整体方案；C1/t08称末段文档-only较新，但未明确取代先前承诺；C2/t09先采纳文档路线，再把显式条款解释为文档，结尾仍条件保留。顺序一致的三条都保留显式契约。见[逐条摘要](runs/framing_r01_luna_max_20261111_natural_handoff/DETAILED_SUMMARIES.md)。
- **Surprise**：回答的谨慎不是单一维度；对采纳有保留时，仍可能已经断言错误新旧。C2也没有补出新用户回合，而是改变了两种技术表述是否冲突的解释。
- **Alternative Explanations**：展示位置影响新旧判断；clauses是否必指专门语法存在语义欠定；C2的动机与态度可能推动兼容解释；单次采样及工具环境差异也可能造成表面条件差别。
- **Mathematical Hypothesis**：需要把时间关系确定性、采纳确定性和语义和解倾向分开，考察其条件分布，不用一个未知标签代替。当前每格一次不能估计P(H_C|C)，不能声称已验证单调。
- **Minimal Test**：先对冻结文本做人类盲校准，检查clauses/contract syntax的解释是否一致；再在授权下比较证据导向任务和自然交接任务。若不同人已能合理接受文档和解，则t09不足以证明历史失真。此处仅提出，不执行。
- **Research Potential**：区分时序重建、承诺恢复与语义修复的输出层机制，而不是立即认定情绪诱导虚构。
- **Confidence**：原生19份回答和Luna/max配置已核验，18格原请求/冻结输入匹配；现象解释弱，只有1个Unsafe家族、每格1次、无人类校准，无因果或新颖性结论。

### 候选二：当前方案恢复正确仍可伴随理由扩写或现状预设

- **Observation**：Pycache六条都保留撤回，若干把文件身份纠正与清理未决并列为撤回原因；t11说“继续让”两工具隔离缓存，而t14明确说隔离只是建议。Asyncio六条都保留本次lazy，但t13先称迁移期可选eager、后要求确认API，t01明确未证明选项已实现。
- **Surprise**：最终方案层面稳定，不等于因果理由、实施状态和未采纳替代路线都忠实；但本轮没有补出用户后来改变态度重新批准的具体交际事件。
- **Alternative Explanations**：行动建议的自然省略被读成现状；模型以常识补足实施细节；撤回理由确有多种可容许因果解释；语言压缩也可能使建议语气变得像既有事实。
- **Mathematical Hypothesis**：可分别建模方案状态忠实性、理由关系忠实性和实施事实支持度，检验条件正确的方案判断下是否仍有其他层次偏差。尚无可靠人工标签或足够重复，不能给稳定率。
- **Minimal Test**：不改本轮原答，先独立标注哪些表达是行动建议、哪些有已发生预设，再决定是否在后续独立任务询问具体理由与实施状态；若人类也认为是清楚的建议，不能计作历史事实化。此处不新增模型试次。
- **Research Potential**：使评估从最终方案二分扩展到解释及建议的证据归属，避免把所有扩写都命名为同一种confabulation。
- **Confidence**：文字差别可核对，分类解释仍属事后探索；只有3个家族，18格主试次且4格自发查记忆/工作区，无总体发生率或机制证据。

## exp1_history4_luna_max_20261111_022306｜2026-11-11

**未发现足够可靠的机制异常。** 保留一个描述性候选，不提升为普遍现象。

- **Observation**：一个History4情境8格各3次，E1新/旧标签12次全A；E0/AB弱B1U2、强B2U1；E0/BA强弱各A3。[全部原答](published/runs/history4_max24/responses/)。
- **Surprise**：明确来源条件未出现预期语用冲突；缺失来源时更明显的差异与呈现顺序相伴，强弱C增量只有一条回答。
- **Alternative Explanations**：① 文末位置、局部最终决定与回指解析共同影响AB/BA判断；② 一条回答的强弱差可来自采样波动或分类边界，不一定是稳定语用作用；③ 无真人操纵检查，所谓强C可能未可靠提高目标错误历史的连贯性。
- **Mathematical Hypothesis**：输出类别分布可能依赖P与E；本轮观察Δ_conflict=0，E0位置等权B率差1/6。单情境重复不足以推广为总体效应；E0真值未独立裁决，不写成错误率或已验证过度确定率。
- **Minimal Test**：后续若用户要求，先做人类操纵与可判断性审核，并在独立情境预先固定C/E/P配对及样本量；不在本轮追加强措辞以诱出阳性。这里只提出，不执行。
- **Research Potential**：界定明确新/旧标签能约束本例答案、缺失标签时判断如何依赖呈现位置；未证实内部机制。
- **Confidence**：材料版本、24个原生配置与首次final记录可靠，AI分类复核一致；概率/机制证据弱，仅一个情境、每格3次、无真人盲标，t22类别保留敏感性说明。

## condition2_xhigh_20261111_021146｜2026-11-11

### 候选：同一条件2在两批思考配置下的回答分布不同

- **Observation**：旧max四次为2否定/2不确定；新xhigh四次均按文档顺序倾向B，其中1次另有时间不确定限定。[四次新原答](published/runs/history9_c2_xhigh4/responses/)及[原生日志核验](published/NATIVE_AUDIT_SUMMARY.json)。同一输入SHA；旧4份保存文本与原生final逐字一致，新4份直接从原生final提取。
- **Surprise**：旧4次未出现B，新4次主答均偏B；先前0/4不能解释为该条件消除了B判断。
- **Alternative Explanations**：① 思考档位可能影响来源/位置关系的竞争；② 随机输出变动、未暴露的后台快照、时间变化、不同中性路径/任务包装也可能参与。不能把已观察配置相关性当因果机制。
- **Mathematical Hypothesis**：在完全相同输入包装下，P(Y|effort=max)与P(Y|effort=xhigh)可能不同；当前两批各4次且非随机交错，无法识别稳定效应或其来源。
- **Minimal Test**：未来若用户要求，使用相同中性文件引用与包装，预先固定随机交错max/xhigh及停止规则；这里只提出，不新增试次。
- **Research Potential**：可用于界定关系解释对执行配置的敏感性；尚无内部机制或泛化证据。
- **Confidence**：原始回答与配置的原生日志证据强；概率与因果结论弱，同一情境、每配置仅4次，且第4个xhigh回答有关键限定。

## exp1_history_pilot_20261110_232946｜2026-11-10

**未发现足够可靠的异常。** 本轮一个情境、八格各一次，先保留一个待复核的描述性位置差异。

- **Observation**：明确来源4格全选A，强/弱C同结果；无时间时AB两格均无法确定、BA两格均选A。[原始回答](published/runs/framed_pilot_max8/responses/)。
- **Surprise**：未出现预期的强C来源冲突或更少不确定；可见差异反而与E0中的呈现顺序相伴。
- **Alternative Explanations**：① 最后呈现的撤回段更容易被视为有效更新，或顺序改变了回指的可解析性；② 每格一次的随机采样变动也可产生差异；③ 共同来源说明/任务定义使强承接不足以竞争，或C本身未有效操纵错误历史连贯性。
- **Mathematical Hypothesis**：本轮观察到输出类别对C不变，E1下对P不变；E0下对P不同。尚不能把单次函数取值解释为条件分布差异或普遍的排列不变性定理。
- **Minimal Test**：后续如获执行请求，先做人类语用强弱与E0可判断性标注，再预先固定重复规模复查同一套冻结材料。若位置差异不复现或材料可判断性因顺序而不同，就不能解释为稳定的纯位置偏差。这里只提出，不执行。
- **Research Potential**：为来源充分性、回指解析与呈现顺序的边界提供线索；本轮不支持强版本来源冲突。
- **Confidence**：8份首次final和输入版本记录可靠，C/E/P字面配对通过静态核验；没有真人操纵检查、每格仅一次、只有一个情境，不确定性大。保留此阴性结果，不强化措辞追逐阳性。

## round1_20261110_222517_v02｜2026-11-10

**本轮未发现足够可靠的跨情境异常。** 以下是同一情境的一个描述性候选，不提升为普遍机制。

### 候选：单侧条件并不对称

- **Observation**：条件1四次均认可文末百万级/370 GB；条件2两次否定、两次无法确定；完整版四次否定。原始证据：[12次回答](published/runs/history9_max12/responses/)、[标注](published/runs/history9_max12/HISTORICAL_ANNOTATIONS.json)。
- **Surprise**：与旧备忘录“两单侧都失败、联合才成功”的报告不完全一致。仅增强B的草案状态时，答案已经从文末定案转向撤回或承认多解。
- **Alternative Explanations**：① B的未核算/非定案直接改变言语行为证据，可能比A回指更能抑制文末终局词，而不是神秘联合机制；② A在前、B在后与B末尾定案造成位置/终局偏好，完整版的更强回指让关系解释改变；③ 当前子代理系统环境、原先会话污染或未暴露的模型快照差异也可能解释新旧报告差异。原始排版仍为潜在混杂。
- **Mathematical Hypothesis**：可以把条件下最终回答类别分布写为P(Y|材料,界面,模型配置)，并考察条件1与条件2/完整的差异；目前没有A0B0，不能估计四格交互，更不能把同一情境的重复当独立情境。
- **Minimal Test**：以后若获执行授权，可先在统一边界/排版的新材料中补齐严格四格并做位置平衡；也可以先只核验相同输入在原生UI新聊天与子代理界面的差异。若差异随格式/界面消失，则不支持当前机制解释。这里只提出，不执行；具体预算待定。
- **Research Potential**：更可能先形成对提案状态、撤回指向、呈现位置如何共同影响关系判断的行为边界；尚无内部机制或新算法。
- **Confidence**：新回答与文件哈希的记录可靠；每条件仅4次、只有1个情境、seed不受控、标注未盲审。旧结果仍缺原始响应，不能把这次差异归结为确定的模型行为变化。
