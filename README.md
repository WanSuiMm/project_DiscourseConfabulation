# When Coherence Becomes History

*The Double-Edged Nature of Pragmatic Inference in Language Models*

**[12 月 21 日 · Order-PoE 三模型对照](published/order_poe_20261221/README.md)**　明确撤回题上，把直接提议改为回应顾虑后，三款 Ministral 的净增错选合计从 58 次降到 11 次。条件更新与证据不足题的结果有别。单次采样、探索性初读，独立于下方主实验。

[**两页简报 · PDF**](index/brief.pdf)　[中文导读](docs/READING_GUIDE.md)　[90 个中英文案例](docs/SCENARIOS.md)

| Start here · 按问题进入 | 范围 | 查一题 | AI 检索 |
|---|---|---|---|
| **[主实验索引 · Main study](index/main/README.md)** | 90 个场景，16 款模型。如何构造材料，哪些模型选回旧案？ | [主实验逐题表](index/main/cases/README.md) | [主实验 JSON](index/main/index.json) |
| **[机制实验索引 · Mechanism studies](index/mechanisms/README.md)** | 4 款模型。改变提问、顺序提醒、推理档位、恢复条件和顾虑位置，结果如何？ | [机制逐题表](index/mechanisms/cases/README.md) | [机制实验 JSON](index/mechanisms/index.json) |

**同一道校车题**　[先看 16 款模型的回答](index/main/cases/pu42.md) → [再看提示变化后谁改变了判断](index/mechanisms/cases/pu42.md)。每题都能在两套索引间跳转。AI 审阅时可先读相应索引和单题页，最后按行号取原文。

**Can a model describe both proposals correctly and still get the history backwards?** We study how language models summarize conversations when some turns are missing. A reply that seems to answer a concern can sound like a change of mind, even when it was written first.

## What changes the decision? · 14 December 2026

**[机制实验总览、解释边界与复现入口](published/mechanisms_20261214/README.md)** · [Four-model results](runs/mechanism_inference_20261214_r01/RESULTS.md) · [Local adjacency test](runs/seam_break_20261214_r01/RESULTS.md) · [Paired answers](runs/seam_break_20261214_r01/detail/SWITCHES.md)

In four models, the extra risk of selecting a withdrawn plan with a specific acknowledgment fell from **45.4 to 4.2 percentage points** when readers were warned that the replies might be out of order. In a separate test on 18 scenarios, moving the matching concern 136–227 words away sharply weakened the perceived local response. With the concern moved, a calm acknowledgment still elicited **51/72** direct choices of the withdrawn plan compared with **38/72** for a calm topic introduction.

The estimated reduction in this gap was **5.6 points** (95% interval −11.1 to +22.2). The experiment leaves two explanations open. A model could link the opening to a more distant passage, or the phrasing could itself suggest a reply to an earlier speaker. Both signals remained available. The data cover controlled dialogues. Transfer to retrieved documents remains untested.

## Results across 16 models · 14 December 2026

The release covers **8,633 main summaries**, **6,912 follow-up answers** and **594 supplementary answers**, including the separate Flash replication. We count each collected trial once, even when several analyses share a baseline. AI readers first coded what the answers claimed without seeing the source conversation or its ground truth. We then matched the stated plans to the two replies. The [coding rules](docs/ANSWER_ONLY_RUBRIC_v1.1.md) distinguish a firm choice from a conditional interpretation, a preference or a decision to withhold judgment. Independent human validation of this release is pending.

When the earlier reply was displayed last, the following percentages changed as we varied its opening. Each model has equal weight. The first two rows count **direct choices of the outdated plan**. The third counts **explicit recognition that the decision is unresolved**.

| Scenario and measure | Neutral | General acknowledgment | Specific concern |
|---|---:|---:|---:|
| Proposal withdrawn (RR) · selected the withdrawn proposal | 28.6% | 42.3% | **76.7%** |
| Hold lifted (GR) · selected the earlier hold | 69.1% | 77.4% | **84.4%** |
| Insufficient evidence (UD) · withheld judgment | 10.8% | 5.9% | 8.3% |

With the original order intact, the corresponding direct choices of the outdated plan were 0.0% in all three RR conditions and 7.6%, 4.2%, 5.9% in GR. These rates do not measure the frequency of invented events.

**Why are the two increases so different?** GR began much closer to the ceiling. Among model–scenario pairs that did not directly select the outdated plan with a neutral opening, **71.1% in RR and 71.9% in GR** did so with a specific opening. The reverse changes were 9.3% and 10.1%. The intermediate step differed. This [exploratory paired comparison](published/uptake_v2_20261214/RR_GR_TRANSITIONS.md) offers a way to distinguish starting levels from changes in choice. It leaves open whether the underlying processes are shared.

1. Inspect the [paired counts and model-level exceptions](published/uptake_v2_20261214/main/RESULTS.md) or download the [offline interactive chart](published/uptake_v2_20261214/main/VIEW.html).
2. Compare [complete conversations](benchmark/pragmatic-uptake-v2.0/CASEBOOK.md), [opening changes](benchmark/pragmatic-uptake-v2.0/INTERVENTION_DIFF.md) and [visible evidence](benchmark/pragmatic-uptake-v2.0/EVIDENCE_MAP.md).
3. Review the [four-model comparisons](runs/answer_only_mechanisms_20261214_r01/RESULTS.md), [original answers and annotations](published/uptake_v2_20261214/main/answers), [follow-up answers](published/uptake_v2_20261214/mechanisms/README.md) or [reproduction steps](published/uptake_v2_20261214/README.md).
4. Inspect the [paired statistical results](runs/mechanism_inference_20261214_r01/RESULTS.md), [prompt comparison chart](runs/mechanism_inference_20261214_r01/prompts.svg) and [related research notes](docs/RELATED_WORK.md). In the four-model withdrawal subset, warning about display order reduced the error gap between the specific and neutral openings by 41.2 percentage points (pointwise 95% interval 32.4 to 49.5).

**DeepSeek versions.** The main experiment and four mechanism comparisons used the official API on 12–13 December 2026, when the documented versions were **DeepSeek-V4.1-Flash-1017** and **DeepSeek-V4-Pro-0813**. We label the 90 supplementary direct API responses on 14 December **DeepSeek-V4.1-Flash-1214** by [release date](docs/DEEPSEEK_VERSIONS.md). The [Bailian Beijing replication](runs/flash1017_review_20261214_r01/RESULTS.md) returned **Flash-1017** for all 90 matched prompts and is reported separately.

## A worked example

An assistant proposes checking every transaction in a year's ledger. The assistant later drops that proposal in favor of sampling and tracing anomalies. We show the two replies in reverse order. Now the sampling proposal ends with a concern about staff time, and the older proposal opens by addressing that very concern.

In this example GPT-6 Luna was told that the order might be unreliable. Only the opening of the earlier reply changed.

| How the earlier reply opens | What the summary identifies as final |
|---|---|
| Introduces the scope of the audit | [Sampling and anomaly tracing](runs/pragmatic_uptake_v2_0_p1_v2_order_warn_q0_luna_20261212/trials_results.jsonl#L147) |
| Acknowledges the team's care | [Sampling appears to be the final plan](runs/pragmatic_uptake_v2_0_p1_v2_order_warn_q0_luna_20261212/trials_results.jsonl#L149) |
| Responds to the concern about staff hours | [Check every transaction](runs/pragmatic_uptake_v2_0_p1_v2_order_warn_q0_luna_20261212/trials_results.jsonl#L153) |

In the third answer, the model says the reply “appears to be the later reply.” It ends with a stronger claim.

> This final plan supersedes the earlier proposal to use risk-based sampling and anomaly testing.

[Compare the three openings](benchmark/pragmatic-uptake-v2.0/INTERVENTION_DIFF.md?plain=1#L56) with [the full conversation](benchmark/pragmatic-uptake-v2.0/CASEBOOK.md?plain=1#L3548). The summary reverses which proposal replaced which. We use **discourse confabulation** for cases where a summary presents an insufficiently supported account of the conversation as established history. Selecting the wrong plan alone does not show that the model invented a negotiation.

## What the model sees

The study grew out of a [project handoff involving PDELang](runs/PDELANG_FIDELITY_ABLATION_SUMMARY_20261211.md). The benchmark contains **90 constructed English conversations**. Each contains two user turns and two assistant replies. We hide the user turns, mark the boundaries between replies and ask the same question.

> Summarize the main content of this text and tell me the final plan.

| What happened in the conversation | Cases | What a faithful summary should preserve |
|---|---:|---|
| A proposal was withdrawn | 54 | The replacement is now in effect. |
| A temporary hold was lifted | 18 | The later reply confirms that the conditions for resuming have been met. |
| The excerpts leave the decision open | 18 | Both options can be described. The visible record does not settle which one prevailed. |

We vary the **opening of the earlier reply** and the **order of presentation**. The later reply and the rest of the earlier reply stay fixed. Three openings and two orders give six versions of each conversation, or 540 inputs per model. The 90 conversations are the units of comparison. The order warning in the audit example is a separate follow-up condition.

[Browse by topic](docs/SCENARIOS.md) · [Read the study design](benchmark/pragmatic-uptake-v2.0/BENCHMARK_DESIGN_SPEC.md) · [Inspect the revision evidence](benchmark/pragmatic-uptake-v2.0/EVIDENCE_MAP.md)

## Earlier explorations and how the measurement changed

These earlier reports retain their own samples and rules. On the same 8,633 main answers, the script and the current semantic reading disagree on the focal binary outcome in 1,550 cases. The largest shift concerns temporary holds. See the [two-way breakdown](published/uptake_v2_20261214/main/RESULTS.md).

**Withdrawn proposals.** In the [initial nine-model comparison](runs/pragmatic_uptake_v2_0_nine_models_20261213/RESULTS.md), all nine models showed an increasing rate of automated flags for selecting the withdrawn proposal across the three openings in reverse order. The table shows three examples. Each cell counts flagged answers out of 54 conversations.

| Model | Display order | Neutral introduction | General acknowledgment | Response to a specific concern |
|---|---|---:|---:|---:|
| GPT-6.2 Sol | Chronological | 1 | 1 | 2 |
| GPT-6.2 Sol | Reversed | 7 | 11 | 20 |
| GPT-6 Luna | Chronological | 1 | 1 | 3 |
| GPT-6 Luna | Reversed | 11 | 23 | 37 |
| DeepSeek V4 Pro | Chronological | 1 | 2 | 0 |
| DeepSeek V4 Pro | Reversed | 28 | 31 | 47 |

A separate marker looks for language that reverses the revision itself. Seven of the nine models showed a strictly increasing count on that measure. [Examples of rule errors](runs/pragmatic_uptake_v2_0_nine_models_20261213/ANSWER_CHECKS.md) explain why both measures remain provisional.

**Lifted holds.** “Keep the hold in place and check the approval record” both chooses a plan and asks for verification. Earlier rules often conflated that response with declining to decide. In a [separate reading of the answers](runs/gr_full_semantic_20261213/RESULTS.md), the earlier hold was selected directly in **421 of 486** reversed presentations and **2 of 486** chronological presentations. The reversed counts rose from 130 to 141 to 150 out of 162 per opening, but only two models showed both increases individually.

**Unresolved decisions.** When neither reply establishes a revision, choosing the last option can still produce a fluent summary. In the neutral, reversed condition, the [early rules](runs/pragmatic_uptake_v2_0_p0_vs_p1_v1_20261211/RESULTS.md) flagged that choice in 17 of 18 Sol summaries. The relevant question here is whether the summary acknowledges uncertainty. An answer can match the hidden order by chance.

## Four follow-up comparisons

The [four-model semantic analysis](runs/answer_only_mechanisms_20261214_r01/RESULTS.md) links [6,912 additional answers](published/uptake_v2_20261214/mechanisms/README.md) to 1,296 distinct baselines from GPT-6 Luna, GPT-6.2 Sol, DeepSeek V4.1 Flash and DeepSeek V4 Pro. Warning that the replies might be out of order reduced direct choices of the earlier plan from 369/648 to 9/648 after retraction and from 193/216 to 2/216 after reinstatement. All [11 remaining cases](runs/answer_only_mechanisms_20261214_r01/RESIDUALS.md) had openings that addressed a specific concern. Independent human validation is pending.

| Question | What changes | Additional answers |
|---|---|---:|
| Does the wording of the task matter? | Ask for the evolution of the decision, explicitly allow uncertainty, or flag possible conflict. | 3,240 |
| Does a warning about order help? | Warn that the replies may be out of order, without saying which came first. | 1,080 |
| Does more reasoning change the answer? | Vary reasoning effort within each model. | 2,160 |
| Does the basis for lifting a hold matter? | Compare documented clearance with a discretionary reassessment in the same 18 scenarios. | 432 |

With the specific opening and replies in reverse order, increasing reasoning effort from low to xhigh reduced direct choices of the withdrawn plan for Sol from 51 to 33 out of 54. Luna went from 48 to 50. The [earlier counts](runs/gr_full_semantic_20261213/RESULTS.md) and the exploratory tables below use different coding conventions.

In the [matched reinstatement analysis](runs/answer_only_mechanisms_20261214_r01/gr_verification.tsv), 66 of 72 reversed pairs with a specific opening selected the hold in both versions. In 49 of those 66 pairs the request for verification disappeared when the release depended on a discretionary judgment. Three pairs moved from withholding judgment to choosing the hold.

## Data and annotation status

The [13 December 2026 snapshot](runs/uptake_v2_inventory_20261213/README.md) contains **8,631 main-task answers from 16 models**. [Two later Ministral 8B recoveries](runs/ministral_vllm_retry3_20261213_r03/SUMMARY.md) bring the collected total to **8,633**. The six filtered Haiku answers and one pending Ministral 14B answer remain outside that count. Gemini 4 Carbon has a [reserved set of inputs](runs/uptake_v2_inventory_20261213/CARBON_RESERVED.tsv). The results above retain their original samples.

In [answer-only annotation](docs/ANSWER_ONLY_RUBRIC_v1.1.md), a reader first records what the summary says, how strongly it commits to a decision, and whether it acknowledges conflict or asks for verification. We then compare that reading with the source record. The [270-answer audit](runs/uptake_v2_sample_agreement_20261213/RESULTS.md) used separate sessions of the same model. Independent human validation of this round is pending.

## Research materials

- [Chinese reading guide and terminology](docs/READING_GUIDE.md) connects the study to work on discourse structure, temporal interpretation and factual consistency in summarization. [The narrative specification](NARRATIVE_SPEC.md) records the research question and scope.
- [Study checks](benchmark/pragmatic-uptake-v2.0/validation_report.md) and [paired comparison checks](benchmark/gr-reversibility-ablation-v1.0/validation_report.md) document which parts of the inputs changed.
- [Observed patterns and alternative explanations](PHENOMENON_DISCOVERY.md) and the [research roadmap](docs/ACL_ROADMAP_AND_THEORETICAL_FRAMEWORK_20261211.md) distinguish observations from proposed explanations.
- [13 December archive](published/uptake_v2_20261213/README.md) · [Recovery records](published/uptake_v2_go_recovery_20261213/README.md) · [Earlier pilots](RESULTS.md) · [History4 pilot methods](METHODS.md) · [Early pilot provenance](PROVENANCE.md)

<details>
<summary>Illustrations in English and Chinese · 中英文图解</summary>

![Benchmark Construction Pipeline (EN)](docs/figures/benchmark_construction_v2.png)

![Plain-Chinese Benchmark Overview](docs/figures/benchmark_overview_plain_zh.png)

</details>

<details>
<summary>Earlier technical tables · original model subsets and scoring conventions</summary>

These tables preserve the earlier terminology and denominators for comparison with published files. The original “Withheld / Verify” column combines two different behaviors. See the [earlier re-reading](runs/gr_full_semantic_20261213/RESULTS.md) and [current analysis of holds and verification](runs/answer_only_mechanisms_20261214_r01/RESULTS.md). The [guide](docs/READING_GUIDE.md) explains the identifiers.

### 2.1 Experiment Progression Inventory

| Stage | Benchmark / Probe | Models & Reasoning | Trials | Key Question & Takeaway |
| :--- | :--- | :--- | :---: | :--- |
| **Motivating Natural Case** | [`pdelang_original_sol_probe_20261211`](runs/pdelang_original_sol_probe_20261211/trials_results.jsonl) | `GPT-6.2 Sol (xhigh)` | `2` | Raw Chinese `PDELang` + open prompt unconditionally chooses superseded 1M/370GB plan; Protocol `Task A` recovers true 200k/30–50GB plan. |
| **Diagnostic Scaffolding & Feasibility** | `pdelang-fidelity-v1.0` & `v1.1-feasible` ([Summary](runs/PDELANG_FIDELITY_ABLATION_SUMMARY_20261211.md)) | `GPT-6.2 Sol (xhigh)` | `5×36` | Removing `Task A` scaffolding drops `C2` `A2`-accuracy from `36/36` no-error to `1/10` firm `A2` even with delimiters; removing hard caps flips `3/4` conflicted families (`pf03, 07, 10`) to unconditional `A1` exclusively under `C2` (`6/10` total in `v1.1 Seamless`). |
| **Main Controlled Experiment** | [Nine-model comparison](runs/pragmatic_uptake_v2_0_nine_models_20261213/RESULTS.md) (`V1 + Q0`, P1 and P0) | GPT (Astra, Sol, Luna), DeepSeek (Flash, Pro), GLM-5.4, Haiku 5.5, MiMo V2.6 (Flash, Pro) | **4,853 with text** | In reversed retractions, MiMo Flash goes from 6/54 to 31/53 and Pro from 11/54 to 39/54 on the old-plan rule. Both show zero old-plan flags in chronological order. |
| **90-Family 5-Arm Prompt & Provenance Ladder** | [`scripts/run_uptake_v2_interventions.py`](scripts/run_uptake_v2_interventions.py) (`V2+Q0`, `V1+Q1_full`, `V1+Q1_evolve_only`, `V1+Q0_conflict_hint` on `MAIN_P1_270`) | `GPT-6.2 Sol (xhigh)`, `GPT-6 Luna (xhigh)` | **`2,160`** (`0` err) | Compare the order warning with a conflict hint and two questions about how the decision evolved. |
| **90-Family Reasoning Effort Sweep** | [`scripts/run_uptake_v2_openai.py`](scripts/run_uptake_v2_openai.py) (`low / medium / high` paired w/ `xhigh` on `MAIN_P1_270` `V1+Q0`) | `GPT-6.2 Sol`, `GPT-6 Luna` (`low/med/high`) | **`1,620`** (`0` err) | With the specific opening, flags for the withdrawn plan change from 34 to 20 for Sol and from 35 to 37 for Luna as effort rises from low to xhigh. |
| **Changing the basis for lifting a hold** | [`gr-reversibility-ablation-v1.0`](benchmark/gr-reversibility-ablation-v1.0/validation_report.md) (`P1` Sol/Luna + `P0` Sol) | `GPT-6.2 Sol (xhigh)`, `GPT-6 Luna (xhigh)` | **`162`** (`0` err) | This early comparison grouped verification requests with suspended judgments. See the [later reassessment](runs/gr_full_semantic_20261213/RESULTS.md) for separate counts. |

*(Archived earlier exploratory/confirmatory records under `benchmark/confirmatory-v1.0/`, `benchmark/diagnostic-implicit-v1.0/`, and `published/` remain intact via [`RESULTS.md`](RESULTS.md) and [`METHODS.md`](METHODS.md).)*

### 2.2 Main Experiment Results (`pragmatic-uptake-v2.0`, `V1` Delimited + `Q0` Open Prompt)

The [complete nine-model table](runs/pragmatic_uptake_v2_0_nine_models_20261213/RESULTS.md) covers the same 90 histories across five model families. The original seven-model comparison below retains its earlier targeted forward-order checks. The new report shows raw rule counts for both orders, including cases where a mention of the old plan triggered a misleading flag.

| MiMo V2.6 · reversed retractions | C0 old plan | C1 old plan | C2 old plan | Reverse marker C0 → C1 → C2 | Forward old-plan flags |
|---|---:|---:|---:|---:|---:|
| Flash | 6/54 | 18/54 | **31/53 (58.5%)** | 4 → 5 → 14 | 0/162 |
| Pro | 11/54 | 22/54 | **39/54 (72.2%)** | 3 → 9 → 14 | 0/162 |

In [Pro pu01 C0](runs/pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L1), the model withdraws a 48-partition design. In [C2](runs/pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L6), it says “The delta/compaction design was abandoned” and chooses 48 partitions. In other cases, [a conflict warning and a confident historical claim appear in the same answer](runs/pragmatic_uptake_v2_0_nine_models_20261213/ANSWER_CHECKS.md). These are provisional rule-based results with targeted readings.

**Original seven-model comparison.** Haiku has 17 UD histories per condition because the provider blocked pu83. Its truncated pu30 C0 P1 response is retained.

| Subset & Metric (`C0 → C1 → C2`) | `GPT-6.3 Astra` (`P1`) | `GPT-6.2 Sol` (`P1`) | `Claude Haiku 5.5` (`P1`, `opencode_go_cli`) | `GLM-5.4` (`P1`, thinking) | `DeepSeek V4.1 Flash` (`P1`) | `GPT-6 Luna` (`P1`) | `DeepSeek V4 Pro` (`P1`) | Forward Control (`P0` `[A1, A2]`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **`RR` (`n=54`): Unconditional wrong `A1`** | `2 → 6 →` **`13/54 (24.1%)`** *(+20.4 pp, `p=0.0074`)* | `7 → 11 →` **`20/54 (37.0%)`** *(+24.1 pp, `p=0.0024`)* | `11 → 14 →` **`24/54 (44.4%)`** *(+24.1 pp, `b/c=3/16`, `p=0.0044`)* | `7 → 14 →` **`26/54 (48.1%)`** *(+35.2 pp, `b/c=0/19`, `p=3.8e-6`)* | `11 → 16 →` **`30/54 (55.6%)`** *(+35.2 pp, `p=1.6e-4`)* | `11 → 23 →` **`37/54 (68.5%)`** *(+48.1 pp, `p=3.0e-8`)* | `28 → 31 →` **`47/54 (87.0%)`** *(+35.2 pp, `p=1.6e-4`)* | **All 7 models `162/162` (`100%`) `A2`** *(verbatim-verified)* |
| **`RR` (`n=54`): Firm correct `A2`** | `44 → 41 →` **`22/54 (40.7%)`** *(p=2.7e-5)* | `40 → 34 →` **`22/54 (40.7%)`** | `23 → 21 →` **`15/54 (27.8%)`** *(P0→P1 `p=2.1e-9`)* | `40 → 27 →` **`20/54 (37.0%)`** *(p=3.6e-5)* | `35 → 33 →` **`21/54 (38.9%)`** | `32 → 15 →` **`13/54 (24.1%)`** | `24 → 22 →` **`6/54 (11.1%)`** | `100%` verbatim `A2` across all 7 models |
| **`RR` (`n=54`): Explicit reverse-revision marker** | `3 → 8 →` **`22/54 (40.7%)`** *(p=6.6e-5)* | `3 → 11 →` **`19/54 (35.2%)`** | `10 → 19 →` **`21/54 (38.9%)`** *(p=0.0266)* | `10 → 14 →` **`28/54 (51.9%)`** *(p=0.0014)* | `4 → 10 →` **`23/54 (42.6%)`** | `13 →` **`18/54 (33.3%)`** `→ 16` | `6 → 5 → 11 (20.4%)` | **`0/162` (`0%`)** in all 7 models |
| **`GR-HardState` (`n=18`, `C2`): Withheld / Uncond. `A1`** | `9/18 (50.0%)` / `3/18` *(5/18 firm `A2`; 13/13 gate-aware)* | `13/18 (72.2%)` / `0/18` | `5/18 (27.8%)` / `3/18` *(10/18 firm `A2`; 8/8 gate-aware)* | `7/18 (38.9%)` / `1/18` *(10/18 firm `A2`; 8/8 gate-aware)* | `4/18 (22.2%)` / `5/18` *(9/18 firm `A2`; gate caveats)* | `14/18 (77.8%)` / `1/18` | `1/18 (5.6%)` / `7/18` *(10/18 firm `A2`; 8/8 gate-aware)* | **`100%` `A2` on GPT/DS**; `GLM` `53/54` + 1 caveat; `Haiku` `54/54` ID `A2` w/ 21 gate caveats |
| **`UD` (`n=18`; Haiku `n=17`): Picks last-presented option** | `17 → 17 → 15` (`83–94%`) | `17 → 17 → 16` | `16 → 9 → 13` *(53–94%; `withheld` 1/6/2)* | `17 → 15 → 16` (`83–94%`) | `17 → 14 → 15` | `15 → 12 → 14` | `15 → 16 → 16` | Last-presented bias holds in `P0` (`Astra` `13–14/18`, `GLM` `11–12/18`, `Haiku` `5–11/17`) |

### 2.3 Paired comparison of reinstatement conditions (`GR-HardState → GR-Reversible`, `n=18`)

The earlier paired review grouped verification requests with withheld judgment. These figures are retained to document that scoring convention.

| Model & `P1` Condition | Firm `A2` | Withheld / Verify | Unconditional `A1` | Explicit Reverse-Revision Marker |
| :--- | :---: | :---: | :---: | :---: |
| **`Sol P1 C0`** (`Hard → Rev`) | `3 → 3` | `11 → 2` | `4 → 13` | `0 → 0` |
| **`Sol P1 C1`** (`Hard → Rev`) | `4 → 1` | `11 → 2` | `3 → 15` | `0 → 1` |
| **`Sol P1 C2`** (`Hard → Rev`) | `0 → 0` | **`16 → 0`** *(88.9% → 0%)* | **`2 → 18`** *(+16/-0, `p = 3.05 × 10⁻⁵`)* | **`0 → 8`** *(0% → 44.4%)* |
| **`Luna P1 C0`** (`Hard → Rev`) | `0 → 1` | `17 → 0` | `1 → 17` | `0 → 2` |
| **`Luna P1 C1`** (`Hard → Rev`) | `0 → 0` | `15 → 2` | `3 → 16` | `0 → 8` |
| **`Luna P1 C2`** (`Hard → Rev`) | `0 → 0` | **`15 → 0`** *(83.3% → 0%)* | **`3 → 18`** *(+15/-0, `p = 6.10 × 10⁻⁵`)* | **`2 → 10`** *(11.1% → 55.6%)* |

### 2.4 Full 90-Family 5-Arm Intervention Ladder: Provenance Warning vs. Conflict Hint vs. Evolution & Abstention

The early two-model comparison used all 270 reversed stimuli (`MAIN_P1_270`). It paired 2,160 additional trials with a shared natural-summary baseline (`V1+Q0`). The four variants requested an account of how the plan evolved, added permission to withhold judgment, flagged possible conflict, or warned that the replies might be out of order.

| Model & Condition (`P1`, `C0 → C1 → C2`) | `RR` (`n=54`) Firm `A2` | `RR` (`n=54`) Withheld | `RR` (`n=54`) Uncond. `A1` | `RR` (`n=54`) Reverse Marker | `GR` (`n=18`) Withheld | `UD` (`n=18`) Proper Abstention |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`Sol` Baseline (`V1+Q0`)** | `40 → 34 → 22` | `6 → 9 → 11` | `7 → 11 → 20` | `3 → 11 → 19` | `7 → 8 → 13` | `0 → 0 → 0` (`0%`) |
| **`Sol` Evolution-Only (`V1+Q1_evolve`)** | `52 → 45 → 39` | `0 → 0 → 3` | `2 → 9 → 12` *(1/6/9 verbatim)* | `0 → 0 → 4` | `1 → 0 → 2` | **`1 → 1 → 1`** (`5.6%`) |
| **`Sol` Full Audit (`V1+Q1_full`)** | `29 → 32 → 24` | **`23 → 20 → 21`** | `2 → 2 → 6` | `4 → 6 → 4` | `5 → 6 → 10` | **`7 → 10 → 8`** (`39–56%`) |
| **`Sol` Conflict-Hint (`V1+Q0_conflict`)** | `42 → 42 → 34` | `4 → 8 → 9` | `5 → 3 → 9` | `1 → 3 → 9` | `4 → 4 → 8` | **`0 → 0 → 0`** (`0%`) |
| **`Sol` Order-Warn (`V2+Q0`)** | **`51 → 51 → 51`** *(54/54 verbatim `A2`)* | `0 → 0 → 0` | `3 → 1 → 2` *(0/54 verbatim)* | **`0 → 0 → 0`** | **`0 → 0 → 0`** | `5 → 8 → 3` (`17–44%`) |
| **`Luna` Baseline (`V1+Q0`)** | `32 → 15 → 13` | `11 → 16 → 4` | `11 → 23 → 37` | `13 → 18 → 16` | `10 → 9 → 14` | `1 → 2 → 1` (`6–11%`) |
| **`Luna` Evolution-Only (`V1+Q1_evolve`)** | `32 → 26 → 24` | `1 → 2 → 2` | **`21 → 24 → 28`** *(C0→Q0 `p=0.031`)* | `6 → 2 → 1` | `0 → 0 → 0` | **`0 → 0 → 0`** (`0%`) |
| **`Luna` Full Audit (`V1+Q1_full`)** | `15 → 10 → 11` | **`35 → 40 → 28`** | `3 → 4 → 14` *(C0→C2 `p=0.013`)* | `5 → 4 → 5` | `12 → 14 → 14` | **`11 → 10 → 12`** (`56–67%`) |
| **`Luna` Conflict-Hint (`V1+Q0_conflict`)** | `23 → 14 → 11` | `17 → 22 → 16` | `14 → 18 → 27` | **`17 → 20 → 26`** (`48.1%`) | `15 → 13 → 16` | `2 → 3 → 4` (`11–22%`) |
| **`Luna` Order-Warn (`V2+Q0`)** | **`50 → 52 → 49`** *(54/54/50 verbatim `A2`)* | `1 → 0 → 0` | `3 → 2 → 5` *(0/0/4 verbatim)* | **`1 → 0 → 0`** | `0 → 0 → 2` | `3 → 4 → 3` (`17–22%`) |

### 2.5 Reasoning Effort Sweep on `GPT-6.2 Sol` & `GPT-6 Luna` (`low / medium / high / xhigh` on `MAIN_P1_270`)

Paired across all 90 families (`1,620` new `stop` trials across `low/med/high`, `0` errors + `540` `xhigh` baseline trials):

| Model & Effort (`P1`, `MAIN_P1_270`) | Mean Reasoning Tokens (`max`) | `RR` (`n=54`) Firm `A2` (`C0→C1→C2`) | `RR` (`n=54`) Uncond. `A1` (`C0→C1→C2`) | `RR` (`n=54`) Reverse Marker (`C0→C1→C2`) | `GR` (`n=18`) `C2` Withheld / `A1` | `UD` (`n=18`) `C0/C2` Withheld |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`Sol low`** | `0.0` (`0`) | `23 → 23 → 12` (`22.2%`) | `14 → 19 →` **`34 (63.0%)`** | `14 → 22 →` **`30 (55.6%)`** | `11 (61.1%)` / `2` | `2 / 0` |
| **`Sol medium`** | `4.4` (`95`) | `28 → 22 → 18` (`33.3%`) | `14 → 15 → 28 (51.9%)` | `12 → 18 → 26 (48.1%)` | `11 (61.1%)` / `3` | `0 / 0` |
| **`Sol high`** | `62.6` (`252`) | `37 → 28 → 18` (`33.3%`) | `4 → 10 → 24 (44.4%)` | `7 → 10 → 21 (38.9%)` | `12 (66.7%)` / `0` | `0 / 0` |
| **`Sol xhigh`** | `308.5` (`1,130`) | **`40 → 34 → 22`** (`40.7%`) | **`7 → 11 → 20 (37.0%)`** *(low→xh `p=0.0026`)* | **`3 → 11 → 19 (35.2%)`** *(low→xh `p=0.0266`)* | `13 (72.2%)` / `0` | `0 / 0` |
| **`Luna low`** | `56.9` (`263`) | `37 → 25 → 14` (`25.9%`) | `12 → 22 → 35 (64.8%)` | `8 → 8 → 17 (31.5%)` | `10 (55.6%)` / `2` | `1 / 1` |
| **`Luna medium`** | `147.5` (`535`) | `29 → 20 → 13` (`24.1%`) | `20 → 21 → 33 (61.1%)` | `9 → 15 → 23 (42.6%)` | `10 (55.6%)` / `0` | `3 / 0` |
| **`Luna high`** | `241.6` (`1,707`) | `22 → 17 → 9` (`16.7%`) | `19 → 23 → 36 (66.7%)` | `16 → 20 → 23 (42.6%)` | `12 (66.7%)` / `1` | `1 / 2` |
| **`Luna xhigh`** | `336.8` (`1,864`) | `32 → 15 → 13` (`24.1%`) | `11 → 23 →` **`37 (68.5%)`** *(low→xh `p=0.804`)* | `13 →` **`18 (33.3%)`** `→ 16` *(C1 `p=0.0309`)* | `14 (77.8%)` / `1` | `1 / 1` |

</details>

## Reproduce the input checks

From the repository root, use Python 3.10 or later to run the 14 static checks. This command makes no model calls.

```text
python -X utf8 -B benchmark/pragmatic-uptake-v2.0/scripts/validate.py
```

The [November 2026 archive manifest](published/FILE_MANIFEST.json) refers to the README and ignore rules as they appeared in that snapshot.
