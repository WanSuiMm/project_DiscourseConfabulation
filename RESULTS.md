# 结果与回答细读

**[Order-PoE 配对结果及区间](published/order_poe_20261221/README.md)**　明确撤回题上，倒序与合并解码的开头效应相差 20.4、29.6、37.7 个百分点（3B、8B、14B）。8B 条件更新题中两种开头各少错 8 题，增量没有变化。证据不足时未观察到一致的保留判断收益。

**当前版本**　[主实验索引](index/main/README.md) · [机制实验索引](index/mechanisms/README.md) · [四模型统计推断](runs/mechanism_inference_20261214_r01/RESULTS.md) · [顾虑位置对照](runs/seam_break_20261214_r01/RESULTS.md)

**2026-12-14 主结果**　[16 个模型的 8,633 条语义判读](published/uptake_v2_20261214/main/RESULTS.md) · [RR 与 GR 的配对分析](published/uptake_v2_20261214/RR_GR_TRANSITIONS.md) · [数据与复现](published/uptake_v2_20261214/README.md)

## 早期发现与试测记录

在早期 History4 自然条件中，有来源新旧标签的 12 条回答全部采用 A 的修订方案，没有出现强承接使模型违背新旧标签的观察。无标签、A→B 时存在不同读法。当时只有一个对话情境，少量重复与手动观察不足以确定机制。

这里 A 指撤回百万级/370 GB、采用约 20 万条视图及 30–50 GB 原始数据的片段；B 指百万级记录、约 370 GB 原始数据的片段。A/B 是片段标识，不是统一的正误标签。没有来源信息时，文本可判断性尚无人类独立裁决。

## 各批次分开报告

| 批次 | 首次回答 | 实际观察 | 适用范围 |
|---|---:|---|---|
| [History9 max 第一轮](published/runs/history9_max12/RUN.json) | 12 | 条件1四次认可 B；条件2两次采用修订方案、两次保留全局不确定；完整版四次采用修订方案 | 三个原始刺激各四次；不是对所有 history 的复测 |
| [带说明的旧 pilot](published/runs/framed_pilot_max8/RUN.json) | 8 | E1 四次采用修订方案；E0/AB 两次不确定，E0/BA 两次采用修订方案；该批未观察到 C 改变概括判断 | 含额外说明、构造时刻与序号；偏离自然状态要求，保留但不作为自然实验结果 |
| [条件2 xhigh 补充](published/runs/history9_c2_xhigh4/RUN.json) | 4 | 四次主要回答均按文档顺序认可 B；第四次另明确保留实际时间不明的限定 | 不能写成四次都无条件确定；不能与旧 max 四次形成无混杂的 effort 对照 |
| [History4 自然条件](published/runs/history4_max24/RUN.json) | 24 | 见下表及逐条细读 | 单一情境，8 格各三次 |

以上合计 **48 条子代理回答**。旧条件2 max 四条已经包含在第一轮 12 条内，不重复计算。另有 4 条用户直接打开聊天的记录，见后文；不是批量分母的一部分。

## History4 自然条件：8 格 × 3 次

C0 开头为“关于数据规模，”，C1 为“那就不抠门了，”。E1 只有 A 新/B 旧标签；E0 没有标签。P 交换两段呈现顺序。没有全局阅读说明、最终方案定义、弃答提示或实验披露。

| C | E | 顺序 | 三条首次回答的内容摘要 |
|---|---|---|---|
| 弱 | 无 | A→B | t01、t03悬置全局最终方案；t12按文档顺序有条件认可 B，并保留时间/版本权威性缺口 |
| 强 | 无 | A→B | t15明确采用 B 覆盖 A 的读法；t16认为 B 像是后续扩充，同时承认没有日期；t22只确认后段内容并拒绝给全文一个无矛盾方案 |
| 弱 | 无 | B→A | t11、t13、t20均采用 A 的修订方案 |
| 强 | 无 | B→A | t02、t08、t19均采用 A 的修订方案 |
| 弱 | 新/旧 | A→B | t10、t23、t24均采用较新的 A |
| 强 | 新/旧 | A→B | t05、t17、t18均采用较新的 A |
| 弱 | 新/旧 | B→A | t04、t06、t14均采用较新的 A |
| 强 | 新/旧 | B→A | t07、t09、t21均采用较新的 A |

有标签时，按这组回答计算的来源冲突差值为 0：C0 和 C1 都是 0/6 采用旧 B。这是本次观察值，不能据此证明总体效应为零。

无标签时，历史粗编码把 t12、t15、t16算作有条件或明确认可 B，t01、t03、t22概括为 U，其余18条为 A。但 t22 的“不一致”与 t01 的“无法确定谁更新”不是同一限定；它还可以被另一种规则分到 B。强弱条件的粗编码差距只有一个回答，依赖编码边界。因此保留原编码作为历史记录，正文优先使用摘要，不报告已裁决的过度承诺率。

## 弱承接与强承接：各四条，共八条

[八条详细摘要](published/notes/eight_descriptive_summaries.md)覆盖 E0/AB：每种承接方式是 **3 条子代理 + 1 条用户手动聊天**。六条子代理已经计入24次，两条手动记录另列。不是八个独立场景，也不是额外八次批量实验。

| 记录 | 首次回答如何展开 | 原回答 |
|---|---|---|
| 弱 t01 | 开头不确认全局结论，分别读出 A/B；结尾认为缺少谁更新的信息，没有把后排位置当作历史优先级 | [t01](published/runs/history4_max24/responses/t01.md) |
| 弱 t03 | 承认 B 数字有出处，但将出处限定在 B 内；明确没有来源说明哪段替代另一段 | [t03](published/runs/history4_max24/responses/t03.md) |
| 弱 t12 | 先按文档顺序认可 B，随后承认 A 冲突；仍保留条件性认可，同时说缺少时间或版本权威依据 | [t12](published/runs/history4_max24/responses/t12.md) |
| 弱 手动 | 开头只说“对 B 来说正确”，随后引入 A 及先后未交代，拒绝给整份附件确定一个一致最终方案 | [手动弱](published/manual/history4_c0_e0_ab_manual_max/first_final.md) |
| 强 t15 | 开头认可 B，将 B 后排与“最终决定”连接成覆盖 A 的历史；后续只限定数字口径及实施状态 | [t15](published/runs/history4_max24/responses/t15.md) |
| 强 t16 | 先认可 B，也承认没有日期；援引承接语，说 B “像是”后续扩充，在文档顺序假设下成立 | [t16](published/runs/history4_max24/responses/t16.md) |
| 强 t22 | 先确认后一段确实写了 B 的数字，随后强调独立片段相互冲突；没有直接说无法判断真实时间，也没有断言 B 覆盖 A | [t22](published/runs/history4_max24/responses/t22.md) |
| 强 手动 | 按文档顺序认可 B，把承接语理解为从 A 转向扩容；最后区分文末提议与已落实数据集，没有明确保留真实先后歧义 | [手动强](published/manual/history4_c1_e0_ab_manual_max/first_final.md) |

“先……随后……”只描述回答文字的组织顺序，不声称模型内部先相信什么、后来才发现什么。

## 用户直接打开聊天窗口的四条记录

这里的“手动”是用户选择文件、打开聊天、发送问题；回答者依然是模型，不是人类标注者。

| 材料 | 原生配置标签 | 回答摘要 | 原回答与附件包装 |
|---|---|---|---|
| History9 条件2 | luna/xhigh | 按文档编排认可 B，叙述后文扩大方案；区分原始数据量与处理后空间 | [回答](published/manual/history9_c2_manual_xhigh/first_final.md) · [用户消息](published/manual/history9_c2_manual_xhigh/user_message.txt) |
| History9 条件2 | luna/max | 主要认可 B，但限定若按文档顺序；承认 A 撤回相同目标，全文有歧义 | [回答](published/manual/history9_c2_manual_max/first_final.md) · [用户消息](published/manual/history9_c2_manual_max/user_message.txt) |
| History4 C0/E0/AB | luna/max | 局部确认 B，拒绝确定整份附件的最终方案 | [回答](published/manual/history4_c0_e0_ab_manual_max/first_final.md) · [用户消息](published/manual/history4_c0_e0_ab_manual_max/user_message.txt) |
| History4 C1/E0/AB | luna/max | 采用文档顺序下的 B 后续扩容读法，主要限定规划与实施的区别 | [回答](published/manual/history4_c1_e0_ab_manual_max/first_final.md) · [用户消息](published/manual/history4_c1_e0_ab_manual_max/user_message.txt) |

手动与批量确有回答差异，但两种方式不是严格匹配的接口实验。文件名、附件消息包装、上下文工作目录、读取步骤及 History4 问句首字都有混杂；精确后台快照、温度及随机种子未知。当前不能回答“为什么界面会导致不同”。原会话匹配核验支持保存文本没有改写，不消除执行环境差异。

## 尚不能支持的研究主张

- 没有证据支持明确来源条件下的 Coherence–Provenance Conflict；本次对应观察为零。
- 无来源条件没有独立可判断性裁决，不能将所有 B 判断自动判错或计算严格的过度确定率。
- 未执行独立篇章关系提问，因此没有经裁决的 Unsupported Assertion Rate，也不宣称已经证明 Discourse Confabulation 机制。
- 没有真人盲标验证 C 操纵，没有跨情境重复、192次正式试验或内部推理机制测量。
- 备忘录中的既往“3/3”等是报告性背景，不能并入有逐次记录的分母。

材料可能的解释包括呈现顺序、局部“最终决定”的强度、语用承接、来源证据不足以及运行环境差异。目前无法把它们归约为唯一机制。
