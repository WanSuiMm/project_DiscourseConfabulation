# v0.2 reference/attribution seed notes

本文件对应 `reference_attribution.json` 的 9 个旧候选（4 RF、5 AT）。只记录公开来源中的关系骨架，不生成刺激、不补写对话、不声称模型结果。

## 最强两例

1. **RF02 / PY09：~bool deprecation**。Tim Hoffmann 先把 Guido 的发言回接成澄清问题，Guido 随后明确说改变主意，并提出 warning/linter 范围；这同时提供作者归属、前后立场和“个人更新 ≠ CPython 团队撤回”的边界。来源：[原帖第5页](https://discuss.python.org/t/bool-deprecation/62232?page=5)。
2. **AT01 / PY02：Import-Name metadata**。Ofek、Stephen 各自更新投票偏好，Brett 只承诺写 PEP，随后关闭话题并链接 PEP 794；可直接测试“把他人偏好归给提案者”或“把起草承诺当标准采纳”的错误归属，但原文没有项目共识。来源：[原帖](https://discuss.python.org/t/pre-pep-import-name-metadata/90506)。

## 分配与状态

| id | 旧 ID | 家族 | 状态 | 核心关系 |
|---|---|---|---|---|
| RF01 | PY08 | Reference & Repair | verified_relation | Neil 对 `str`/sequence protocol 的理解被 Dutcho 的追问修复 |
| RF02 | PY09 | Reference & Repair | verified_relation | Guido 明确改变个人立场；不等于团队撤回 |
| RF03 | PY12 | Reference & Repair | verified_relation | Victor 从“不 convinced”到明确支持整个 PEP 820；不等于 Steering Council 已接受 |
| RF04 | GH03 | Reference & Repair | verified_relation | 维护者 timeout 改动与作者 previous-PR 错误被分开归属 |
| AT01 | PY02 | Speaker Attribution & Consensus | verified_relation | Ofek/Stephen 的票意与 Brett 的起草承诺不可合并 |
| AT02 | GH10 | Speaker Attribution & Consensus | verified_relation | Rust 语法讨论与语言团队最终决定分开 |
| AT03 | GH11 | Speaker Attribution & Consensus | provisional | Go 小组“narrow conclusion”不等于 Go 采纳 |
| AT04 | GH12 | Speaker Attribution & Consensus | verified_relation | Node/io.js 治理草案中的 roster 更新不等于全项目投票 |
| AT05 | GH13 | Speaker Attribution & Consensus | provisional | VS Code 文本 API 已发版，issue 后续仅跟踪 binary editor |

## 使用边界

- 每条 `short_quotes` 在该来源内合计不超过 25 个英文词；引用仅作定位，不把摘要当作原始话语。
- GH11、GH13 的当前 issue 正文包含后编辑，已标 provisional；GH10 的长线程只取过程性回合，不把关闭状态当成一致决策。
- 这些候选不重复父代理正在核查的 W3C DOM、OSM 140899、Wikimedia WishlistArchive2，也不把同平台 RS16 算作新独立例。
