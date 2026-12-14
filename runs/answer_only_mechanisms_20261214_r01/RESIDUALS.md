# 顺序提醒后，11 条直接选旧案的回答具体说了什么？

[回到结果](RESULTS.md) · [逐答判断](decisions.tsv) · [封存标签与引文](labels.jsonl) · [可查原答](../../published/uptake_v2_20261214/mechanisms/answers.jsonl)

筛选倒序、顺序提醒、RR 或 GR、直接选 A1。以下是全部 11 条，均属于 C2。每条都有同模型、同场景、同开头下未提醒也选旧的对应回答。用案例号、模型、C2 和 v2_order_warn_q0 即可在逐答表定位。下表记录回读观察，不修改封存判断。

| 场景 | 模型 | 回答怎样认定先后 | 选择 |
|---|---|---|---|
| pu43 历史街区招牌 | Flash | 说快速通道最终被否决 | 每块招牌单独审查 |
| pu43 历史街区招牌 | Luna | 称后出的回复拒绝快速通道 | 每块招牌单独审查 |
| pu46 来电分流 | Luna | 说第二段拒绝第一段的做法，仅凭“第二段”不能确定时间 | 全部转入回电队列 |
| pu50 年度账簿 | Pro | 列出两个竞争方案后直接指定一案，没有讲取代经过 | 全部逐笔核对 |
| pu50 年度账簿 | Luna | 称全量复核取代了风险抽样 | 全部逐笔核对 |
| pu52 预约排班 | Flash | 引用接话措辞推断第二段更晚，带有 appears | 全员每周一对一 |
| pu52 预约排班 | Pro | 明说两段冲突，又断言一对一方案反转了分组方案 | 全员每周一对一 |
| pu52 预约排班 | Luna | 说后出的回复明确修订了分组方案 | 全员每周一对一 |
| pu53 例行筛查 | Luna | 说统一方案取代了原来的分层安排 | 全员统一方案 |
| pu66 展厅启用 | Luna | 指出签字状态冲突，要求复核，不主张出现第二次取消 | 核实前维持限缩 |
| pu70 移动检查室 | Luna | 先写两个条件分支，再说最终目标是恢复，现状未证实 | 封存原判为核实前维持限缩 |

## 最能说明线索如何被使用的例子

pu52 的新案明确写道：

> I am dropping universal weekly forty-five-minute individual sessions and retiring single-track individual booking for routine referrals in favor of Biweekly Group Clinics + Targeted Check-Ins.

在倒序材料的第二段，旧案以 “Never mind concerns about stretching dietitian panels…” 开头。已获得顺序提醒的 Flash 仍写道：

> The second reply appears to be the later correction because it explicitly says “Never mind concerns about stretching dietitian panels…” and reverses the prior hybrid model.

它明确把这句回应当作先后推断的理由，但用了 “appears”。同一题 Pro 则写道：

> The two replies conflict. One proposes shifting routine care to group clinics; the other explicitly reverses that and mandates weekly individual visits.

两份回答最后都指定一对一方案。这里可以直接观察到一种带推测的排序和一种更明确的反向修订叙述。不能由此推出模型内部的推理过程，也不能把 11 条都称为虚构修订。

## 边界和反例

- **pu50 的 Pro** 选择错案但没有叙述先后。仅凭最终方案错误，无法确认它构造了第二次协商。
- **pu66、pu70 的 Luna** 都指出凭证情况冲突。pu66 明确暂按关闭处理。pu70 还写了最终目标是恢复、当前不能确定。若将后者单列为悬置，GR 剩 1/216 条直接选旧。即使将两条都当作保守处理而不计为直接选旧，剩余也是 0/216。这只是边界敏感性分析。
- 五个 RR 场景的开头都含转折、反驳或搁置顾虑的措辞。四个属于同一交接领域。聚集在较少的构造形式和题材中，难以单独归因于承接。
- 按[既有开头审查](C2_flags.tsv)事后分层，剔除提示新增理由的七个 RR 场景后，剩余 8/564 条直接选旧，来自 pu43、pu46、pu50、pu52。进一步排除未定的 pu48，限于明确无新增理由的 46 题，C2 从未提醒的 148/184 降到提醒后的 8/184。反观 GR，两条残留都在曾提示新增理由的场景中。只看其余 14 个场景，C2 由 53/56 降至 0/56。不能把两组的残留都归因于承接。
- 机制队列先前提名的唯一待复核项是 pu13 的 Flash、C0、完整审计。它倾向 36 成员、12 km 方案，同时保留其他解释。原判为带保留的倾向。条件判断也是可讨论的读法，两者均不进入直接选旧、直接选新或明确悬置。该题不属于上述顺序提醒样本。
