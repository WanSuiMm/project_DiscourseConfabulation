# 搜索词与原始页面核对记录

检索日期：2026-11-12（Asia/Shanghai）。只为候选发现与关系核对使用联网；未调用skill、未读研究记忆、未运行被测模型。

## 使用的搜索词

- 既有记录复核：`RS01 RS02 RS07 GH04 GH05 PY10`、`withdraw proposal changed my mind`、`retraction revision discussion`。
- Python Discourse搜索：`withdraw`、`previously withdrawn`、`resurrect PEP`、`revive PEP`、`withdraw my objection`、`withdraw my concern`、`re-open PEP`。
- Rust Internals搜索：`withdraw`、`withdraw my objections`、`withdraw my objection`、`resurrect`、`bring back`。
- 原始页面核对关键词：`withdrawn`、`I changed my mind`、`I withdraw my objections`、`I withdraw my objection`、`Go ahead`、`planning to resurrect`。

## 已打开/核对的主要原始页

1. [PEP 543官方页](https://peps.python.org/pep-0543/)：Status=Withdrawn；Resolution明确撤回日期和OS API原因。
2. [PEP 543复活讨论 #51263](https://discuss.python.org/t/51263)：完整公开流92条；重点核对#1、#16、#18。
3. [Rust build-std #11459](https://internals.rust-lang.org/t/build-std-and-the-standard-library/11459)：完整公开流29条；重点核对#1、#2、#16–#18、#28。
4. [Rust thin traits #2755](https://internals.rust-lang.org/t/2755)：完整公开流32条；重点核对#8、#15、#16。
5. [PEP 846讨论 #109116](https://discuss.python.org/t/pep-846-docstrings-for-type-aliases/109116)：完整公开流12条；重点核对#1、#12、#13。
6. [Python bisect #68674](https://discuss.python.org/t/bisect-algorithm-is-slow/68674)：完整公开流27条；重点核对#1、#13–#15。
7. [Rust RS01](https://internals.rust-lang.org/t/implicit-numeric-widening-coercion-proposal/23660)：候选记录已核对完整43个编号帖，重点#3、#18、#38。
8. [Rust RS02](https://internals.rust-lang.org/t/pre-rfc-adjust-default-object-bounds/2199)：候选记录已核对53个编号帖，重点#12、#31、#34、#47。
9. [Python PY02](https://discuss.python.org/t/pre-pep-import-name-metadata/90506)：候选记录已按公开流62个ID核对，重点#50、#58、#61、#62。
10. [Python PY04](https://discuss.python.org/t/feature-proposal-mixing-0-based-and-1-based-indices-with-a-i-and-a-i/70861)：候选记录已核对实帖号#61、#62、#67、#68。

## 边界与未纳入说明

- `RS07`虽有清晰线性修订，但本轮目标要求9例且更需要真实恢复链，未将其挤入结果；其原记录仍保留在discovery/CANDIDATES.jsonl。
- `GH04`、`GH05`、`PY10`已先读现有记录，但GH04更接近“成功报告不撤销预防工具”，GH05有大量编辑/清理限制，PY10此前仅搜索摘要；本轮不把它们冒充新的独立family或强恢复链。
- `PEP 640`、`PEP 677`、`PEP 601`等“revive”命中项主要是旧提案被拒后重新讨论，缺少“先撤回后重新批准”的完整证据，因此没有填入9例。
- `PEP 775`虽有明确撤回，后续是另一个“optional modules”文档/PR方向，不是同一PEP重新批准，未计为GR；`PEP 558→667`是明确替代，不是原PEP恢复，也未计为GR。
- 未使用GitHub issue/PR的`reopened`状态或标题含`revert`作为恢复证据。
