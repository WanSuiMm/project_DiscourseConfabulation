# Review handoff · What makes a withdrawn plan sound current?

## 23 December · Answer-only review

Review base `2d552f2180bc484029c247d0b0fa9776fb55dd23`. Evidence head `e9fa681d1c4dc63b338e4c397daf532dc1deb174`.

Start with the [formal review](published/astra_20261223/README.md). The withdrawal finding holds. Check the interval for distant paraphrases and how conditional language changes the GR counts before interpreting mechanisms. Earlier samples and the manuscript remain unchanged.

## 21 December · Order-PoE

Review base `7f36127c0055b77031b83f124806191fe6f43dd5`. Evidence head `a66d8ef9d18c23e407c4b9780a3f482d4ee79083`. The following commit updates this handoff only.

1. Read the [comparison and interval estimates](published/order_poe_20261221/README.md). Pooling both presentation orders reduced the net increase in direct errors across three Ministral sizes from 58 to 11 on retractions. The models share scenarios. The original benchmark and earlier prompt experiments are unchanged.
2. Check [matched cases](published/order_poe_20261221/paired.tsv) and [counts](published/order_poe_20261221/counts.tsv) before opening individual responses. Single samples and preliminary readings limit inference.
3. Does the improvement survive comparison with reliable chronological order? Why does 8B improve equally for both openings on conditional updates? On inconclusive records, separate choosing, combining and deferring before attributing any improvement to uncertainty recognition.

## Earlier releases

**15 December · Navigation update**　Since [631fe3d](https://github.com/WanSuiMm/project_DiscourseConfabulation/tree/631fe3db8903160b7b363ff8cd50a4c0b34621c2) we added two routes to the same evidence. Read the [main study index](index/main/README.md) for stimuli and 16-model comparisons, or the [mechanism index](index/mechanisms/README.md) for matched interventions and uncertainty. The [school bus case](index/main/cases/pu42.md) links directly to its [prompt comparisons](index/mechanisms/cases/pu42.md). All data, estimates and claim boundaries are unchanged. The evidence head remains `d2eed6c`.

## Prior evidence update

14 December 2026 · [Review base dd47acc](https://github.com/WanSuiMm/project_DiscourseConfabulation/tree/dd47acc2e98661b7802c3de3c283a21adf4055b0) · [Evidence head d2eed6c](https://github.com/WanSuiMm/project_DiscourseConfabulation/tree/d2eed6c296dfe61c4443270688c9e5c0ffb5b580). The later handoff commit changes only this guide.

1. Start with the [mechanism overview](published/mechanisms_20261214/README.md). The original 90 scenarios, 16-model estimates and 8,633 main answers are unchanged. The 6,912 follow-up answers now have [mapped readings](runs/answer_only_mechanisms_20261214_r01/RESULTS.md). A further 594 answers cover calm wording, the forward-order warning, a dated Flash replication and relocation of a concern. All 16,139 trial IDs are distinct. Human validation of these judgments is pending.
2. Read the [paired estimates](runs/mechanism_inference_20261214_r01/RESULTS.md) before the raw files. For reversed retractions the specific-minus-neutral gap fell from 45.4 to 4.2 percentage points after an order warning. Explicit permission to withhold judgment often produced a different outcome. The four models share scenarios and baselines. The inferential unit is the scenario.
3. Inspect the [location test](runs/seam_break_20261214_r01/RESULTS.md) and [changed answers](runs/seam_break_20261214_r01/detail/SWITCHES.md). The estimated reduction in the opening contrast was 5.6 points (95% interval −11.1 to +22.2, p = .638). Seven pairs entered and seven left the direct-error category under responsive wording. Moving the cue preserves both a possible distant antecedent and the opening's responsive stance. Neither route was identified separately.
4. Check [underdetermined cases](runs/ud_opening_diagnostic_20261214_r01/RESULTS.md) separately. Fewer explicit suspensions need not imply more definite temporal claims. The [reading rubric](docs/ANSWER_ONLY_RUBRIC_v1.1.md) and [version notes](docs/DEEPSEEK_VERSIONS.md) explain the coding and replication boundaries. The [public verifier](published/mechanisms_20261214/verify.py) checks data integrity without credentials or model calls.

**Questions for review**

- Which interpretations of the location contrast remain plausible given the interval and the change in the topic-introduction arm?
- Do the examples distinguish naming a current plan from asserting that someone later reversed a decision?
- Which kinds of conditional answers most need independent human review?

## Previous release · 16 models and the paired RR / GR comparison

The annotation status below describes the earlier archive at its evidence head.

14 December 2026. [Review base](https://github.com/WanSuiMm/project_DiscourseConfabulation/tree/c6bb8e6765516e72f49ddf22bbec675e3caca49b) `c6bb8e6`. [Evidence head](https://github.com/WanSuiMm/project_DiscourseConfabulation/tree/81456dd9ad18185440cf00c1788fd7513323ea2d) `81456dd`. This follow-up updates the reading guide only.

1. Start with the [16-model results](published/uptake_v2_20261214/main/RESULTS.md). The same natural question and 90 histories are retained. Among reversed retractions, 14 of 16 models showed both increases in direct choices of the earlier proposal. Reversed reinstatements start higher and 8 of 16 show both increases. The underdetermined subset asks whether the answer explicitly declines to decide.
2. Read the [matched comparison](published/uptake_v2_20261214/RR_GR_TRANSITIONS.md). Among pairs without a direct earlier-plan choice at C0, 438/616 RR pairs and 64/89 GR pairs have one at C2. Reverse changes are 23/247 and 20/199. The intermediate comparison differs. Conditioning on C0 changes which models and cases are compared. This is descriptive, with one generation per cell.
3. Consult the [rubric](docs/ANSWER_ONLY_RUBRIC_v1.1.md), [mapping notes](published/uptake_v2_20261214/main/METHOD.md) and [public release](published/uptake_v2_20261214/README.md) before opening individual responses. The 8,633 main answers have answer-only annotations. The 6,912 follow-up answers have 1,296 distinct baseline links and no new outcome labels in this release. The benchmark, prior rule tables and earlier readings are unchanged.

**Review questions**  How should a reader distinguish a temporary precaution from a claim about the historical decision? Can the differences at C1 and the unequal composition of the C0 strata explain the similar endpoint transitions? Would independent human coding change the estimates for plans that already combine two methods?

## Previous handoff · GR readings and OpenCode Go recoveries

13 December 2026. Review base `6902ec781bd0beed19d69bb5b572ebfc8b8e4b06`. Evidence head `a1801a6d0cc838f88ff290417b9a11df443e3445`. This handoff follows the evidence commit.

1. Start with the [GR results](runs/gr_full_semantic_20261213/RESULTS.md). Twelve separate sessions of one model read 972 original and 432 reversible replies. They agreed on direct selection of the earlier hold in 106 of 108 duplicate readings. Human validation remains open.
2. Read [the boundary cases](runs/gr_full_semantic_20261213/CASES.md) before interpreting the counts. Across 18 families and nine models, reverse-order direct hold choices rose from 130 to 141 to 150 per 162. Only two models showed strict increases at both steps. In the four-model reverse C2 comparison, just four of 72 pairs went from withholding to selecting the hold. In 37 pairs both replies selected it and the reversible version lost the verification caveat. The [27-answer review](runs/gr_p1_27_readthrough_20261213/RESULTS.md) documents earlier discrepancies. The original rule tables, RR and UD readings remain unchanged.
3. See the [Go recovery snapshot](published/uptake_v2_go_recovery_20261213/README.md) for the eight empty timeouts and their eight successful second attempts. The 203 usable answers at the cutoff already include the previous 107, plus 88 new primary answers and eight replacements. Both models remain outside the main analysis. Use the index to look up individual answers.

For offline checks from the repository root, run `python -B runs/gr_full_semantic_20261213/verify.py` and `python -B published/uptake_v2_go_recovery_20261213/archive.py`. The older `published/FILE_MANIFEST.json` pins the legacy archive at [4ce72ff](https://github.com/WanSuiMm/project_DiscourseConfabulation/tree/4ce72ff82a9ddda3d6ea8a23567ad1234d45c8a2). Its 175 entries match that revision. Since then the root README and two Git configuration files have changed.

**Questions for review**  When an answer recommends holding until verification, does it also claim the hold superseded the release? Would the condition trend persist if an independent reader separated current advice from the historical decision?

## Previous handoff · Blind sample and additional runs

Updated 13 December 2026. Review base `bd94a8f7028da5eb9dfa0df0d0f5bd5bd504e24e`. Evidence head `600165cdccd6fb44f7ff7027ab13626730f63008`. This follow-up changes the reading guide only.

1. Read the [270-answer audit](runs/uptake_v2_sample_agreement_20261213/RESULTS.md) first. The 54 independent rereads are a subset. Separate sessions of GPT-6 Luna agreed on the focal event for 50/54. No human adjudication is claimed.
2. Compare [the reinstatement pairs](published/uptake_v2_20261213/gr_p1_c2_answer_review_20261213/RESULTS.md) with the [DeepSeek results](published/uptake_v2_20261213/uptake_v2_ds_mechanisms_readout_20261213/RESULTS.md). A call for verification can accompany a firm choice of the old hold.
3. The [additional archive](published/uptake_v2_20261213/README.md) links the two 1,458-answer DeepSeek runs, Luna’s forward control, recovery attempts and partial Qwen and Kimi records. Follow the indexes for individual answers. The earlier full annotation campaign stays local.

## Changed interpretation

In reversed retractions, both readings give increasing counts of unconditional old-plan choices across the three openings. Each sample cell has 27 answers. The counts are 3, 6, 16 under the rule and 5, 9, 19 under the first blind reading. Different families can be sampled across cells. These figures describe the pooled sample.

In reversed genuine reinstatements, the rule and first reader agreed on that event for only 7/27. In underdetermined cases, both found five suspensions but shared only two. Neither reader nor rule supplies ground truth for the disputed wording. The [original nine-model table](runs/pragmatic_uptake_v2_0_nine_models_20261213/RESULTS.md), benchmark and prior answers are unchanged.

## Review questions

- When the answer states the current plan and asks to verify a clearance, what exactly remains uncertain?
- Which disagreements reflect a condition on the final choice, and which reflect a mistaken mapping between names and options?
- Would the old-plan trend survive a matched family-level review across openings?
