# Additional runs and answer checks · 13 December 2026

The [270-answer random audit](../../runs/uptake_v2_sample_agreement_20261213/RESULTS.md) uses the original nine-model snapshot. This package keeps later experiments and repairs separate.

| Question | Evidence |
|---|---|
| Does verification language imply that the model withheld its decision? | [Four-model review of 72 pairs](gr_p1_c2_answer_review_20261213/RESULTS.md) · [quotes](gr_p1_c2_answer_review_20261213/PAIRS.md) · [Luna forward control, 54 answers](gr_reversibility_v1_0_p0_v1_luna_20261213/STATUS.json) |
| How did the two DeepSeek models respond to the reversibility, prompt and effort changes? | [Mechanism results](uptake_v2_ds_mechanisms_readout_20261213/RESULTS.md) · [36 answer excerpts](uptake_v2_ds_mechanisms_readout_20261213/CASES.md) · [Flash index](uptake_v2_ds_mechanisms_readout_20261213/FLASH_INDEX.tsv) · [Pro index](uptake_v2_ds_mechanisms_readout_20261213/PRO_INDEX.tsv) |
| What happened to the eight original problem slots? | [MiMo and Haiku recovery report and GPT effort comparison](pragmatic_uptake_v2_0_retry8_20261213/RESULTS.md). Two recovered, six remained filtered. |
| How far did the additional Go models get? | [Qwen](uptake_v2_cloud_20261213/qwen/STATUS.json) returned 43 complete texts and [Kimi](uptake_v2_cloud_20261213/kimi/STATUS.json) returned 64. Both paused after timeouts. Each had 540 planned cells. Neither contributes to the nine-model table. |

Each DeepSeek index points to 1,458 distinct requests and their first usable answers, including three successful repairs. Original failures remain in the initial logs. Use the indexes for final coverage and the individual status files for the state at the end of that particular attempt. The [plan](uptake_v2_cloud_20261213/PLAN.md) describes the arms. Each source link uses a repository-relative path and a one-based JSONL line number.

## Reuse

Run `python -B published/uptake_v2_20261213/verify.py` from the repository root with Python 3.10 or later. It checks request and answer hashes, row references, coverage and the publication manifest. No API credentials are needed. The launch scripts are historical source references, designed for their original run directories. They are unnecessary for verification.

The public extracts retain visible model answers, request text, settings, usage, failures and retry provenance. The exporter omits private process metadata, provider reasoning traces, and the separate prior annotation campaign and its derivatives. The random audit is a new, independent sample. The GR paired readings were exploratory and unblinded. Neither represents human adjudication. The local exporter requires the source archives and is not needed to read this release.
