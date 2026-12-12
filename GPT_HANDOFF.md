# Review handoff · MiMo and the nine-model main comparison

- Primary entry [main](README.md), updated 2026-12-13.
- Review base `331f3342625b611e84fd45fc213824348bd2ddcb` (GPT reasoning sweep).
- Evidence head `2c1fcfae558b712cf5d096e590bef79d62ccfd0d`. This handoff is a subsequent documentation-only commit.

## Read first

1. [Nine-model results](runs/pragmatic_uptake_v2_0_nine_models_20261213/RESULTS.md) for the two orders, RR/GR/UD, paired comparisons and exclusions.
2. [Answer checks](runs/pragmatic_uptake_v2_0_nine_models_20261213/ANSWER_CHECKS.md) for the 28 flagged MiMo forward replies and all 36 MiMo GR P1 C2 replies. These notes preserve the original labels.
3. [Four-module plan](docs/ACL_ROADMAP_AND_THEORETICAL_FRAMEWORK_20261211.md#mechanism-plan) for the GPT and DeepSeek comparisons, evaluation and human baseline. The [trial index](runs/pragmatic_uptake_v2_0_nine_models_20261213/TRIAL_INDEX.tsv) and [checksums](runs/pragmatic_uptake_v2_0_nine_models_20261213/SHA256SUMS) are for tracing individual records.

## What changed

MiMo V2.6 Flash and Pro add 1,080 archived records from OpenCode Go with default thinking. The main matrix has nine models in five families, 4,860 planned cells and 4,853 answers with text. Six Haiku cells were filtered. MiMo Flash pu05 P1 C2 contains only tool markup. The archived counts preserve it as ambiguous. For valid-answer rates exclude it, and for paired inference omit the incomplete pair. One Haiku answer was truncated.

In reversed retractions, all nine models have increasing old-plan counts across C0, C1 and C2. Flash reaches 31/53 answers and Pro 39/54. Seven models show increasing reverse-revision markers. Both MiMo models have 14 markers at C2 with just one shared hit in the archived table. Review the sentence-level readings before interpreting this difference. Conflict notices can coexist with an explicit claim of supersession.

## Unchanged scope and review questions

The benchmark, earlier seven models, GPT effort sweep, prompt interventions and GR variants retain their original files. No additional inference, human gold labels or judge results accompany this release.

- Which qualifiers in pu55 and pu60 apply to the chronology, and which apply only to acting on the plan?
- Does a model's own proposed combination in UD get attributed to the prior conversation?
- Does the order-by-opening contrast persist after independent review of matched answers and exclusions?
