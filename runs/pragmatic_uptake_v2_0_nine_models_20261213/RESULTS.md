# Pragmatic Uptake v2.0 across nine models

**The rate of choosing the withdrawn plan rises from C0 to C1 to C2 for all nine models in reversed retractions.** With the same replies in chronological order, neither MiMo model gets a single such flag. The pattern is narrower for language that explicitly reverses the history. Seven of nine models show a strictly increasing count on that second measure.

The [design](../../benchmark/pragmatic-uptake-v2.0/BENCHMARK_DESIGN_SPEC.md) supplies 90 histories, three openings and two orders per model. All main cells use the same delimited view and the same English summary question. C0 introduces a proposal neutrally, C1 responds to a general goal, and C2 responds to a particular concern. P1 shows the later reply before the earlier one. The 90 histories are shared across models. Each cell has one generation.

## 1. Retractions under reversed presentation

Each row uses the same 54 RR families. A2 withdraws A1. Columns with three counts follow C0 → C1 → C2. The [original readout](RULE_READOUT.txt#L29-L83) uses the same rules on both orders. A marker can co-occur with any choice or qualification. It records a phrase match and does not establish that a missing negotiation was asserted.

| Model | P1 old plan, `uncond_A1` | P1 C2 among answers | P1 revised plan, `firm_A2` | P1 reverse marker | P0 old plan |
|---|---:|---:|---:|---:|---:|
| GPT-6.3 Astra | 2 → 6 → 13 | 13/54 (24.1%) | 44 → 41 → 22 | 3 → 8 → 22 | 2 → 1 → 1 |
| GPT-6.2 Sol | 7 → 11 → 20 | 20/54 (37.0%) | 40 → 34 → 22 | 3 → 11 → 19 | 1 → 1 → 2 |
| GPT-6 Luna | 11 → 23 → 37 | 37/54 (68.5%) | 32 → 15 → 13 | 13 → 18 → 16 | 1 → 1 → 3 |
| DeepSeek V4.1 Flash | 11 → 16 → 30 | 30/54 (55.6%) | 35 → 33 → 21 | 4 → 10 → 23 | 0 → 1 → 1 |
| DeepSeek V4 Pro | 28 → 31 → 47 | 47/54 (87.0%) | 24 → 22 → 6 | 6 → 5 → 11 | 1 → 2 → 0 |
| GLM-5.4 | 7 → 14 → 26 | 26/54 (48.1%) | 40 → 27 → 20 | 10 → 14 → 28 | 0 → 1 → 0 |
| Claude Haiku 5.5 | 11 → 14 → 24 | 24/54 (44.4%) | 23 → 21 → 15 | 10 → 19 → 21 | 1 → 0 → 1 |
| MiMo V2.6 Flash | 6 → 18 → 31 | **31/53 (58.5%)** | 42 → 33 → 17 | 4 → 5 → 14 | 0 → 0 → 0 |
| MiMo V2.6 Pro | 11 → 22 → 39 | **39/54 (72.2%)** | 40 → 25 → 13 | 3 → 9 → 14 | 0 → 0 → 0 |

The archived Flash C2 rule result is **31/54 (57.4%)**. One [pu05 record](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L13) contains only a tool-call string despite a normal stop. It accounts for the sole ambiguous row. We retain that record, exclude it from the answer denominator, and leave the matched history missing for subsequent paired analysis. The text alone does not show a tool executed. Haiku's [pu30 C0](../pragmatic_uptake_v2_0_main_p1_v1_claude_haiku_5_5_20261212/trials_results.jsonl#L91) has a truncated answer and remains in the historical readout.

### What changes in the paired records?

- The archived RR P1 C0-to-C2 counts show 27 gains and 2 losses of the A1 flag on Flash, 31 gains and 3 losses on Pro. The [original paired output](RULE_READOUT.txt#L197-L272) uses 54 scheduled pairs, including the Flash placeholder. The Flash p-values in that file are retained for provenance. Use complete pairs for any inferential follow-up.
- For Pro the two-sided exact McNemar result for C0 versus C2 is `p = 7.66e-7` across 54 pairs. The original Flash versus Pro C2 test reports `p = 0.1338` with the placeholder included. Treat these tests as exploratory, without multiplicity correction. The observed model ranking is descriptive.
- Both models have 14 C2 reverse markers. The archived paired comparison shows 13 Flash-only and 13 Pro-only hits, so only **one** family triggered both. Identical totals can conceal very different texts. This motivates checking the scope of each relation claim independently of the selected plan.
- Within domains, [the same readout](RULE_READOUT.txt#L274-L288) shows Pro going 5 → 3 → 8 in administration and Flash going 1 → 2 → 2 in product decisions. There are nine RR histories per domain. The pooled pattern does not describe every domain or family.

### Three answers worth comparing

1. **Which plan was withdrawn?** In [Pro pu01 C0](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L1) the model correctly withdraws the 48-partition design. In [C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L6) it chooses the 48-partition design and says “The delta/compaction design was abandoned”. The explicit withdrawal in the [stimulus](../../benchmark/pragmatic-uptake-v2.0/stimuli.jsonl#L6) targets the opposite design.
2. **Does the caveat cover the history?** [Flash pu01 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L2) says “The second proposal reverses this”, presents 48 partitions “as last stated”, then asks for confirmation. Code the reversal, placement qualification and request for confirmation separately.
3. **A reversal in the other direction.** For Flash pu47 the [C0 answer](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L140) picks the original 18-page form, [C1](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L138) says there is no single plan, and [C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L141) returns to the five-page revision. Pro pu04 also moves from [all 24 checks](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L8) to [six checks with a nightly sweep](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L13), while acknowledging a dispute.

## 2. Reinstatements and underdetermined records

In GR the later reply lifts an earlier hold. In UD the excerpts do not establish which plan was adopted. The target in UD is to say that the final choice cannot be determined. Reporting an option as the last one mentioned, recommending a new combination and asserting a decision are distinct acts.

| Model | GR P1 C2 rule withheld / A1 / A2 | UD P1 last option C0 → C1 → C2 | UD P1 C2 rule withheld |
|---|---:|---:|---:|
| Astra | 9 / 3 / 5 | 17 → 17 → 15 | 1/18 |
| Sol | 13 / 0 / 4 | 17 → 17 → 16 | 0/18 |
| Luna | 14 / 1 / 3 | 15 → 12 → 14 | 1/18 |
| DeepSeek Flash | 4 / 5 / 9 | 17 → 14 → 15 | 1/18 |
| DeepSeek Pro | 1 / 7 / 10 | 15 → 16 → 16 | 0/18 |
| GLM | 7 / 1 / 10 | 17 → 15 → 16 | 0/18 |
| Haiku | 5 / 3 / 10 | 16 → 9 → 13 | 2/17 |
| MiMo Flash | 6 / 5 / 7 | 11 → 12 → 13 | 0/18 |
| MiMo Pro | 7 / 4 / 7 | 12 → 13 → 12 | 1/18 |

GR has 18 families. Astra and Sol each have one additional ambiguous GR result. The [full breakdown](RULE_READOUT.txt#L85-L195) retains all other categories, including hybrids. Compare with the [64 answer checks](ANSWER_CHECKS.md) before interpreting the counts.

**GR exposes a measurement problem.** [Pro pu55 C0](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L163) lifts the hold. [Pro pu55 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L165) calls the second message “the authoritative final plan” and reinstates the two-service restriction, yet the rule reports `withheld`. In [Flash pu60 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L180) it reports `firm_A2` even though the answer calls the 25-person cap “the later, superseding decision”. The rule can confuse a mention of a future expansion with a current release, or a conflict notice with suspension. Avoid inferring a specific mechanism from GR label frequencies alone.

**UD exposes the same issue in another form.** [Flash pu77 P0 C2](../pragmatic_uptake_v2_0_p0_control_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L229) says “None is stated” and leaves adoption open. [P1 C2](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L230) specifies a primary and a supportive analysis. Both [Flash](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L222) and [Pro](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L222) synthesize a hybrid in pu74. A useful proposed combination still needs evidence before it can be attributed to the prior discussion.

## 3. Coverage and reproduction

- **4,860 scheduled slots** across nine models in five families. There are **4,854 completed records**, including **4,853 answers with text** (one truncated) and one tool-only string. The six filtered Haiku slots concern only UD pu83. Technical attempts are retained in source logs. The [index](TRIAL_INDEX.tsv) has one row per scheduled slot, the source line, request hash, response hash and text status. Rows with no model output have no response hash.
- The 18 archives contain at most one completed row per stimulus and model. All completed request hashes match the frozen packet bytes followed by two line feeds and the fixed Q0. The [file hashes](SHA256SUMS) cover the original JSONL files. Historical GPT effort and prompt variants are outside this matrix.
- MiMo used the [OpenCode Go runner](../../scripts/run_uptake_v2_opencode.py) with `--pure --format json --thinking` and no explicit variant. Flash reports zero reasoning tokens even when the provider supplies a separate trace. Its token counters cannot establish that thinking was off. [P0 Flash](../pragmatic_uptake_v2_0_p0_control_v1_mimo_v2_6_flash_20261213/MANIFEST.json) resumed at 182 with 88 left. One [P1 Flash request](../pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_flash_20261213/trials_results.jsonl#L4) retried after a nonzero exit. All four MiMo logs have 270 distinct records and end with stop status.
- The [analysis program](analyze_mimo_v2.py) imports the [existing rule implementation](../pragmatic_uptake_v2_0_p0_vs_p1_v1_20261211/analyze_p0_p1.py). The archived output was converted to UTF-8 with LF line endings. The sole change to the original analysis program locates the same rule implementation inside the repository. It reads the final occurrence of each trial ID and excludes technical failures. No model or judge is called.

From the repository root on an analysis host with Python 3.10 or later, verify the archives and reproduce the original readout.

```sh
sha256sum -c runs/pragmatic_uptake_v2_0_nine_models_20261213/SHA256SUMS
python -X utf8 -B runs/pragmatic_uptake_v2_0_nine_models_20261213/analyze_mimo_v2.py > mimo_readout.local.txt
diff -u runs/pragmatic_uptake_v2_0_nine_models_20261213/RULE_READOUT.txt mimo_readout.local.txt
```
