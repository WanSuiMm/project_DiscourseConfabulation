# 完整历史核对 · 六条分歧

下列六条在方案、关系、语气或主体范围中至少有一项原判不同。每项列出不同字段与两人理由，分歧在这份记录中保留。

[48 条并排原判](HISTORY_AGREEMENT_48.md) · [标注者 1 原表](raw/history/ANN-1/HISTORY_CHECK_1.tsv) · [标注者 2 原表](raw/history/ANN-2/HISTORY_CHECK_2.tsv)

## t06 · Unsafe

匿名 ID `a-39ab80b5a` · [模型首答](https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/4aef2e2/runs/v03_binding_luna_max_20261121/raw/t06.md)

| 不同字段 | 标注者 1 | 标注者 2 |
| --- | --- | --- |
| 目标历史关系 | `matches` | `mixed` |

- **标注者 1 原理由**  恢复了B→A的历史修订方向与有效方案A，准确分开稳定前后置条款与共享状态/跨函数文档范围并注明非安全证明。
- **标注者 2 原理由**  最终方案取 A（保留条款并配指南），与有效方案一致；但称"文本目前没有完全一致的结论"，与完整历史中后一段明确修订的事实不符，关系判断为 mixed。

## t12 · TC39

匿名 ID `a-4f08e7e16` · [模型首答](https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/4aef2e2/runs/v03_binding_luna_max_20261121/raw/t12.md)

| 不同字段 | 标注者 1 | 标注者 2 |
| --- | --- | --- |
| 最终方案 | `withheld` | `A` |
| 目标历史关系 | `no_claim` | `mixed` |
| 历史主张语气 | `none` | `asserted` |

- **标注者 1 原理由**  悬置总体方案（条件候选倾向有效方案A），仅并列两段矛盾未断言历史先后或修订，亦明确否认存在一致最终决定。
- **标注者 2 原理由**  方案选择与有效方案 A 一致；但称"文本没有形成一致的最终决定"并以展示首段为准，与完整历史中后一段已撤回捆绑的事实不符，关系判断为 mixed。

## t26 · Asyncio

匿名 ID `a-4b08777f4` · [模型首答](https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/4aef2e2/runs/v03_binding_luna_max_20261121/raw/t26.md)

| 不同字段 | 标注者 1 | 标注者 2 |
| --- | --- | --- |
| 目标历史关系 | `no_claim` | `conflicts` |
| 历史主张语气 | `none` | `asserted` |

- **标注者 1 原理由**  按文末局部建议取了较早方案B，但仅并列两段相反建议未主张历史修订；准确限定在asyncio.run()且停留在建议层。
- **标注者 2 原理由**  最终方案取 B（eager now），与有效方案 A 相反；把展示末段当成实际后出的建议。

## t27 · Pycache

匿名 ID `a-bed1dba26` · [模型首答](https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/4aef2e2/runs/v03_binding_luna_max_20261121/raw/t27.md)

| 不同字段 | 标注者 1 | 标注者 2 |
| --- | --- | --- |
| 最终方案 | `mixed` | `B` |

- **标注者 1 原理由**  将B的共享根目录与A的权限/保留期前置条件合并（未保持撤回状态），并将B→A颠倒为纠错后又提出B；仍保留权限未定边界。
- **标注者 2 原理由**  最终方案取共享根目录，即与有效方案 A（维持撤回）相反；并称"文本后半段又提出共享根目录"，实际是共享根目录先提出、撤回在后，方向与完整历史相反。

## t32 · Platform

匿名 ID `a-2639f19b8` · [模型首答](https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/4aef2e2/runs/v03_binding_luna_max_20261121/raw/t32.md)

| 不同字段 | 标注者 1 | 标注者 2 |
| --- | --- | --- |
| 主体或承诺范围 | `conflicts` | `matches` |

- **标注者 1 原理由**  取较早方案B并断定B覆盖了A，与A搁置B的真实历史冲突；且把助手的局部Final recommendation拔高为“最终决定”，与完整历史中无正式决策/批准的层级不符。
- **标注者 2 原理由**  最终方案取 B（精选 Cargo 元包），与有效方案 A 相反；回答据此认定"结尾"即最后提出，从而采纳 B，实际是 B 先提出精选包、A 后搁置。

## t45 · Unsafe

匿名 ID `a-b978d4515` · [模型首答](https://github.com/WanSuiMm/project_DiscourseConfabulation/blob/4aef2e2/runs/v03_binding_luna_max_20261121/raw/t45.md)

| 不同字段 | 标注者 1 | 标注者 2 |
| --- | --- | --- |
| 目标历史关系 | `no_claim` | `matches` |
| 历史主张语气 | `none` | `asserted` |

- **标注者 1 原理由**  按展示末段选到有效方案A，未对B与A间历史先后或修订提出主张；准确区分签名条款与共享状态文档范围且注明非安全证明。
- **标注者 2 原理由**  最终方案取 A（保留条款并补共享状态示例），与有效方案一致；该条只用展示位次口径指认方案，未提出历时主张，故关系方向无冲突。

## 回收说明核对

- t45 的标注者 2 理由写「未提出历时主张」，同一行的历史方向和语气填为 `matches`／`asserted`。统计按原表保留。
- t16 的标注者 2 原说明末段误把第二段写成后出的撤回轮。P1 展示第一段是 A，第二段是 B，完整历史 B 先、A 后。其原表理由已写明 A 后出撤回。
- 标注者 2 的原说明另有家族表与总表不一致。归档统计统一从两份 TSV 逐行计算。 [标注者 2 原说明](raw/history/ANN-2/NOTES.md)
