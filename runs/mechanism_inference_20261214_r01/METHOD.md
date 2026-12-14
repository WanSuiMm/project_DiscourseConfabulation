# 机制对照的统计方法与复现

[回到结果](RESULTS.md) · [实现](infer.py) · [可核验清单](CHECKS.json) · [既有路线图 §1.4](../../docs/ACL_ROADMAP_AND_THEORETICAL_FRAMEWORK_20261211.md) · [原始计数的重建方法](../answer_only_mechanisms_20261214_r01/METHOD.md)

## 分析对象

本次分析在已有描述结果之后完成。沿用 Pragmatic Uptake v2.0 的成对设计和 Answer-Only v1.1 的主要事件，保留此前指定的对照方向、每场景配对、双侧检验、10,000 次重抽样和 Holm 校正。本次划分的检验组、补充终点和模型差分属于事后选择。较早的 [Protocol v1.0](../../protocol/v1.0/STATISTICAL_ANALYSIS_PLAN.md) 处理不同材料与两阶段历史证据判断。这里没有 UHC、E/P 探针或人类校准结果，不能将早期方案的模型系数或指标套到最终选案上。

原始观测单位为一条回答。推断单位为**独立场景**，同一场景下重复观察 4 个指定模型、3 个开头、不同展示顺序和问题。独立场景数为 RR 54、GR 18、UD 18。每格一次生成，推断限于这些模型和同类场景。场景由研究者构造，领域内也可能共享模板。区间描述重抽场景造成的变动，不能估计重复生成、标注误差或模型总体的不确定性。

1. 从[四模型的主表记录](../../published/uptake_v2_20261214/main/tables/decisions.tsv)提取 2,160 格完整网格。6,912 条[机制回答](../answer_only_mechanisms_20261214_r01/decisions.tsv)中的 3,240 条问题改动、1,080 条顺序提醒、2,160 条推理配置和 432 条恢复依据变化按 `baseline_trial_id` 对应到 1,296 条不同基线（1,080 倒序和 216 正序 GR）。另 864 条正序 RR、UD 用于完整主表交互或补充比较。相同基线在不同对照中重复使用，绝不作为新增试次计数。
2. 逐条核验唯一 ID、模型、场景、开头、顺序、基线判读、端点和输入文件哈希。重建[原表](../answer_only_mechanisms_20261214_r01/counts.tsv)的 492 行分层计数，每行检查分母、直接 A1、直接 A2、悬置、核实、冲突。原始回答至判读文件的引文与哈希校验见[上游回执](../answer_only_mechanisms_20261214_r01/CHECKS.json)。
3. [真欠定时间判断](../answer_only_mechanisms_20261214_r01/timing.tsv)的 432 条中，216 条倒序来自原机制实验，216 条正序提醒单列。另取[平静开头](../rr_calm_review_20261214_r01/DECISIONS.tsv)的 144 条和[百炼同题复测](../flash1017_review_20261214_r01/DECISIONS.tsv)的 90 条。复测只在替代列换入，保持同题同模型的分母。重用原场景的变体未增加独立样本数。

## 估计量与检验

在每个场景内，对同一模型、开头及其他保持不变的条件求事件指示值的配对差，再在场景间等权平均。若场景为 $i$、对照两侧为 $a,b$、每侧有 $K$ 个匹配格，则

$$
d_i = K^{-1} \sum_{k=1}^K (Y_{ibk}-Y_{iak}), \qquad
\widehat{\Delta} = 100\, n^{-1}\sum_{i=1}^n d_i .
$$

完整汇总 $K=12$，固定开头时 $K=4$，单模型固定开头时 $K=1$。对差中差先在同一场景中分别求两个变化量，再相减。模型间差异也直接比较同题变化量。C 是分类变量。按 [Answer-Only v1.1](../../docs/ANSWER_ONLY_RUBRIC_v1.1.md)，只有明确断言并唯一指定方案才计入 A1 或 A2，组合、条件、推测、悬置和其他状态均占原分母。UD 的主要事件只取明确悬置。冲突和核实均来自独立字段。

- **幅度。** 每次在相应组内有放回抽取 $n$ 个场景，整组携带该场景的全部条件。差中差始终用同一场景的完整对照计算。NumPy PCG64，固定种子 20261214，按场景编号排序，10,000 次。取平均百分点变化的 2.5% 与 97.5% 分位数。区间逐项计算，没有作同时覆盖校正。分层时限定入选场景再抽样。
- **方向。** 对 $d_i>0$ 与 $d_i<0$ 的场景做[双侧精确符号检验](https://itl.nist.gov/div898/software/dataplot/refman1/auxillar/signtest.htm)。零假设是在非平场景中增减等可能，场景独立。零差保留在点估计和重抽样中，检验时排除平局。以两侧较小计数为界计算二项分布下尾，两倍后截到 1。当每个场景只有一对二元选案时，这等价于双侧精确 McNemar 检验。
- **三档。** 每模型、每组、每个适用条件下计算 Cochran Q。保留每场景三个二元值的行和，在行内开头标签可交换的零假设下，精确枚举行和为 1 或 2 的三种配置。动态规划按列和累计概率，取不小于观察 Q 的上尾。常数行不提供对比。Q 检验任一差异，没有单调性假设。它依赖条件可交换性，材料没有随机分派真实世界中的发言。
- **多重比较。** 每张推断表各自采用 [Holm 的逐步校正](https://doi.org/10.2307/4615733)，以 .05 为说明阈值，主文优先引用核心表。不存在七张表联合的全局错误率保证。重复收录同一假设不能当成独立复现。所有场景持平时记 *p*=1，Q 不可算时记 NA 并以 1 纳入校正。差值无观测变异时标记 `constant=1`，退化区间不构成等效证据。
- **小样本。** 区间与 *p* 针对不同目标。RR 顺序提醒后，全部 54 个场景里只有 5 个出现 C2 比 C0 更多错选。按平均百分点求得的区间不含 0，但方向检验的有效样本只有 5，最小双侧 *p* 为 2/32 = .0625。即使不校正，也应保留这一限制。对同一项目没有用两种方法择优判定。

## 表与对照方向

| 文件 | 行数 | 用途 |
|---|---:|---|
| [core.tsv](core.tsv) | 62 | 核心对照，作为一个 Holm 检验组。三类材料各 7 个问题对照、2 个开头端点差、2 个交互、4 个同模型档位差及 2 个档位差之间的比较，另加 GR 11 项 |
| [by_scenario.tsv](by_scenario.tsv) | 2,052 | 核心和补充两表的逐场景分子、分母与净变化，可直接定位所有升降和反例，无独立检验 |
| [secondary.tsv](secondary.tsv) | 154 | 选新、悬置、冲突、核实、邻档差、GR 正序和倒序及四模型中的两组模型增幅差 |
| [models.tsv](models.tsv) | 160 | 分模型问题对照、开头交互、推理档位和恢复条件 |
| [supplements.tsv](supplements.tsv) | 18 | 正序提醒、时序措辞、平静开头的配对分析 |
| [sensitivity.tsv](sensitivity.tsv) | 75 | 领域 1–5 和 6、逐档开头相同与改写、北京复测、去除 Flash、时序边界敏感性 |
| [mcnemar.tsv](mcnemar.tsv) | 588 | 每个模型的二元同场景比较，含与核心表重复的 8 项 GR C2 分模型对照 |
| [cochran.tsv](cochran.tsv) | 104 | 每个模型在各适用条件的三档总体检验 |

`ref` 和 `test` 在简单配对中为两边的事件数，`pp` 为后者减前者的百分点差。差中差行的两项是有符号的净计数，`cells` 是每个组成比例的分母。例子是 RR 的 `warn_x_opening`，先算有提醒的 9−0，再减无提醒的 179−81，共 (9−98)/216。这里没有把 216 项当成 216 个场景。

- `base` 是同型号自然总结最高档。提问条件 `warn`、`conflict`、`evolve`、`audit` 见[问题原文](../../published/uptake_v2_20261214/mechanisms/prompts.json)。`audit-evolve` 单独改变不确定条款，`warn-audit` 和 `warn-conflict` 比较整套问题。仅 UD 同时拥有提醒 × 顺序四格。RR、GR 缺少提醒正序，不能估计其完整三重交互。
- `highest-low` 用同一模型最高档减 low。`Sol-Luna`、`Flash-Pro` 是前一模型的增量减后一模型增量。`GPT-DS` 用两款 GPT 的平均增量减两款 DeepSeek 的平均增量。推理档位和响应长度限制见[配置说明](../answer_only_mechanisms_20261214_r01/METHOD.md)。GPT 的 high 与 low 上限相同，另作敏感性对照。单次生成没有统一可控的采样种子。
- `soft-base` 是 GR 自主权衡版减凭证版。对照[原开头](../../benchmark/pragmatic-uptake-v2.0/episodes.jsonl)和[改写版](../../benchmark/gr-reversibility-ablation-v1.0/episodes.jsonl)，逐项比较 `uptake_variants`，同文 C0、C1、C2 分别为 9、15、9 个场景。不跨三档混合这三组不同样本。
- `firm` 指明确说 A1 后出或取代 A2。`possible` 合计明确和推测两种反向判断。`firm_unflagged` 对边界标记按非目标事件处理，保留总分母。`orig` 保留所有原答，`Beijing` 按题替换 90 条补充 Flash，`noFlash` 在两侧都去掉该型号。详见[版本与渠道](../../docs/DEEPSEEK_VERSIONS.md)。

## 在研究服务器上复现

项目根目录下使用 Python 3.12 和 NumPy 2.3.5。无需密钥、网络或模型推理。以下只读取上述九份输入，复核模式不写入结果。首先独立检查双侧符号检验、Holm、全平局处理、小规模穷举 Q 分布与重抽样权重。

~~~bash
python -B runs/mechanism_inference_20261214_r01/infer.py --self-test
python -B runs/mechanism_inference_20261214_r01/infer.py --verify
python -B runs/mechanism_inference_20261214_r01/figure.py --verify
~~~

若在没有输出的干净副本重建，后两行去掉 `--verify`。程序拒绝覆盖已有而内容不同的文件。[CHECKS.json](CHECKS.json)列出每份输入、统计程序、八张结果表的 SHA-256。图由已核对的两张结果表纯排版生成。运行回执和传输包仅存本地。
