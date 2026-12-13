# 来源、盲读与离线核对

## 文件怎么读

查看[汇总](RESULTS.md)或下载 [READER.html](READER.html) 后在浏览器离线打开。页面默认显示原版 P1 C2，可以用编号搜索，切换模型、承接、顺序、语义判断或复读分歧。原回答保留 Markdown 源文本，浅黄标出首读者给出的决定句，绿线标出核实提示。遇到限定或转折请结合全文阅读。网页不加载外部资源。

- [PLAN.md](PLAN.md) 记录分派规则，[GUIDE.md](GUIDE.md) 是各读者看到的判断标准。[books/](books/) 是匿名全文，[labels/](labels/) 是 12 个独立子代理交回的原始四列。每位读者读七册，不接触索引和其他人的判断。
- [INDEX.tsv](INDEX.tsv) 保存首读与复读的分工、文件和行号。首读 ID 由 `reader` 加三位 `id` 构成，复读 ID 用 `secondary` 加 `secondary_id`。在 INDEX 中直接用 `book` 的首字母加 `id`，请保留前导零。
- [READINGS.tsv](READINGS.tsv) 一条回答一行。原答从仓库根目录下 `source` 所指 JSONL 文件的 `line` 行读取，行号从 1 起。核对该行的 `request_sha256` 与 `raw_response` 原字符串的 UTF-8 SHA-256。引文行号从 1 起，仅计非空行，不改变行内原文。
- [SECOND_READ.tsv](SECOND_READ.tsv) 保留两份独立判断。[AGREEMENT.tsv](AGREEMENT.tsv) 分别按直接选择 A1、是否有核实提示计算一致率与 κ。阳性一致率为两人都标有的次数乘二，除以两人标有的总次数。复读不进入主表分母。
- [CELLS.tsv](CELLS.tsv)、[TOTALS.tsv](TOTALS.tsv)、[CONTRASTS.tsv](CONTRASTS.tsv) 和 [FAMILIES.tsv](FAMILIES.tsv) 提供分格、合计、同格转入转出和家族结果。`pooled` 汇总该版本所有模型，`paired4` 只取四款可配对模型，`remaining5` 是原版其余五款。同一回答会出现在多个汇总行，勿相加。
- [PAIRS.tsv](PAIRS.tsv) 与 [PAIRED_COUNTS.tsv](PAIRED_COUNTS.tsv) 对照原版和可逆版。同模型、同家族、同顺序、同承接配对。`A1_lost_V` 指两版一直选 A1，核实提示只见于原版。
- [PRIOR_27.tsv](PRIOR_27.tsv) 和 [PRIOR_72_PAIRS.tsv](PRIOR_72_PAIRS.tsv) 通过原答哈希核对旧记录。此前四模型记录的 Q1、Q2 对应此处的 QA1、QA2。旧记录均单列。
- [OPENINGS.tsv](OPENINGS.tsv) 核对配对两版的开头与正文，按原始字符串相等判断。[复读敏感性](REREAD_SENSITIVITY.tsv) 仅替换有复读的 108 个位置，其他首读固定。这两项属于判读后的描述性核查。

引文定位校核中，J044 原填第 5 行，仅为标题。原读者改指第 6 行，判断 L 与核实提示第 14 行未变。

## 材料和配置

[九模型主表索引](../pragmatic_uptake_v2_0_nine_models_20261213/TRIAL_INDEX.tsv) 提供原版记录。[原版](../../benchmark/pragmatic-uptake-v2.0/episodes.jsonl)与[可逆版](../../benchmark/gr-reversibility-ablation-v1.0/episodes.jsonl) 均以 A2 为有效方案。两个版本的 18 个家族一一匹配。以下配置直接来自原始归档，读者使用的 Codex 配置另见计划。

| 表中简称 | 归档模型 ID | 归档推理配置 |
|---|---|---|
| Astra | gpt-6.3-astra | xhigh |
| Sol | gpt-6.2-sol | xhigh |
| Luna | gpt-6-luna | xhigh |
| DS-Flash | deepseek-flash | max |
| DS-Pro | deepseek-v4-pro | max |
| GLM-5.4 | glm-5.4 | thinking_enabled |
| Haiku55 | opencode-go/claude-haiku-5-5 | max |
| MiMo-Flash | opencode-go/mimo-v2.6-flash | default_thinking |
| MiMo-Pro | opencode-go/mimo-v2.6-pro | default_thinking |

## 复核

在仓库根目录，使用 Python 3.10 以上版本和标准库即可。原答存档和本轮目录需同时在场。先执行只读核对。

```powershell
python -B runs/gr_full_semantic_20261213/verify.py
```

如需从既有读者标记重建所有派生表，请使用单独的仓库副本，依次执行同目录下的 `assemble.py`、`browse.py` 和 `verify.py`。文件校验和按原始字节计算，检出时请保留 LF 换行。制册脚本 `prepare.py` 只用于新目录的首次编册，已有册时会停止。脚本均不代替读者判断。新开读者会话无法保证得到逐字相同的意见。
