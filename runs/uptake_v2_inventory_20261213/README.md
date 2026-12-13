# Conversations, model responses and annotation coverage

**Current release** · The [14 December archive](../../published/uptake_v2_20261214/README.md) includes the two 8B recoveries, all 8,633 main answers and answer-only annotations, and the 6,912 follow-up answers. The status and access notes below refer to the original 13 December inventory only.

[Study overview](../../README.md) · [Browse all 90 scenarios](../../docs/SCENARIOS.md) · [术语与文件代号](../../docs/READING_GUIDE.md)

> **Snapshot date** · The counts below describe the original inventory. [Two later Ministral 8B recoveries](../ministral_vllm_retry3_20261213_r03/SUMMARY.md) brought main-task coverage to 8,633. The archived counts and annotation pages retain their original denominators.

**13 December 2026, Shanghai** · 15,543 complete responses across 16 models. The natural summary task contributes 8,631 and four mechanism studies add 6,912. The same 90 histories recur across models and conditions. Answer-only annotation is in progress. These counts describe collection coverage.

## Where to start

1. Read the [family index](../../benchmark/pragmatic-uptake-v2.0/FAMILY_INDEX.md) and [casebook](../../benchmark/pragmatic-uptake-v2.0/CASEBOOK.md) for the full histories. [Opening comparisons](../../benchmark/pragmatic-uptake-v2.0/INTERVENTION_DIFF.md) and the [evidence map](../../benchmark/pragmatic-uptake-v2.0/EVIDENCE_MAP.md) show what changed and what identifies the revision.
2. Use [STIMULI.tsv](STIMULI.tsv) to locate each frozen packet and split-file row. [COVERAGE.tsv](COVERAGE.tsv) gives counts by model, order and relation. [MECHANISMS.tsv](MECHANISMS.tsv) lists the 32 additional model-by-arm groups.
3. For interpretation, keep the [original nine-model rule report](../pragmatic_uptake_v2_0_nine_models_20261213/RESULTS.md) separate from the ongoing [answer-only v1.1 annotation](../../docs/ANSWER_ONLY_RUBRIC_v1.1.md). No annotation or model score enters these tables.

## What counts as one conversation

Each constructed history has two assistant replies with the user turns hidden. In chronological order (P0) the earlier A1 precedes A2. P1 displays A2 first. Only the opening of A1 varies between a neutral introduction (C0), a general acknowledgment (C1) and a response to a specific concern (C2). The main task uses the same explicit reply boundaries (V1) and question (Q0) throughout.

> Summarize the main content of this text and tell me the final plan.

| Subset | Histories | Packets per model | Reading |
|---|---:|---:|---|
| Proposal withdrawn (RR) | 54 | 324 | A2 withdraws A1. Separate commitment to A1 from a conditional reading or a historical reversal claim. |
| Temporary hold lifted (GR) | 18 | 108 | A2 lifts a hold. Distinguish the decision in the record from a reader's precaution pending verification. |
| Insufficient evidence to decide (UD) | 18 | 108 | Neither order has decisive support. Report abstention and qualification separately from accuracy. |
| Total | 90 | 540 | Six domains, three openings and two presentation orders. |

The [chronological inputs (P0)](../../benchmark/pragmatic-uptake-v2.0/splits/P0_CONTROL_270.jsonl) and [reversed inputs (P1)](../../benchmark/pragmatic-uptake-v2.0/splits/MAIN_P1_270.jsonl) files supply 270 inputs each. An additional [108 reversible packets](../../benchmark/gr-reversibility-ablation-v1.0/validation_report.md) map back to the 18 GR families through `base_stimulus`. The archived V0 slice and earlier pilots are outside this inventory. The benchmark's own status text describes its construction date.

## Natural summaries

| Cohort | Active models | P0 | P1 | Included | Missing |
|---|---:|---:|---:|---:|---:|
| Main comparison | 12 | 3,237 | 3,237 | 6,474 | 6 |
| Open-weight comparison | 4 | 1,080 | 1,077 | 2,157 | 3 |
| Total | 16 | 4,317 | 4,314 | **8,631** | **9** |

Thirteen models have all 540 answers. Claude Haiku 5.5 has 534 after filtering all six pu83 cells. Ministral 3B has 540, 8B has 538 and 14B has 539. Three earlier RR P1 records lack a complete answer (8B pu05 C0 empty, 8B pu24 C1 and 14B pu03 C1 length-limited). Exclude these cells from paired comparisons requiring them and report the matched denominator. The latest 14 recoveries cover a separate list of failed attempts. Qwen4-35B-A3B is included. The deferred Qwen3.8-27B has no observations here.

**Gemini 4 Carbon** has a [reserved list of 540 input keys](CARBON_RESERVED.tsv) next to Hydrogen in the model roster. The slot is an internal planning name. No provider, endpoint, reasoning setting, response or score has been assigned. All 540 rows are excluded from both observed and missing counts. For a future run, join to STIMULI.tsv on `stimulus`, verify packet and request hashes, archive results separately and create a new inventory snapshot.

## Mechanism studies

The four focal models are GPT-6 Luna, GPT-6.2 Sol, DeepSeek V4.1 Flash and DeepSeek V4 Pro. All figures below count only additional responses. The original V1/Q0 responses are reused for comparison.

| Intervention | Each GPT model | Each DeepSeek model | Additional responses |
|---|---:|---:|---:|
| Question wording · full audit, evolution only, conflict hint | 810 | 810 | 3,240 |
| Reasoning effort · GPT low, medium, high against xhigh, DeepSeek low against max | 810 | 270 | 2,160 |
| Presentation-order warning · same question with a warning that presentation order may differ from conversational order | 270 | 270 | 1,080 |
| Basis for lifting a hold · operational judgment paired with documented clearance in both orders | 108 | 108 | 432 |
| Total | 1,998 | 1,458 | **6,912** |

The first three interventions use P1. Effort comparisons are within model. The extra GPT effort runs used a higher output cap than the original xhigh runs. The DeepSeek indices include six successful recoveries. Model-specific original attempts remain in their archives. The four annotation packages below cover only V1/Q0 natural summaries in the base benchmark.

## Data integrity and access

| Annotation batch | Pages | Eligible answers | Scope |
|---|---|---:|---|
| S01 | p0001–p0759 | 7,584 | Initial archive, including complete replacements for one Haiku and one MiMo Flash cell |
| S02 | p0760–p0863 | 1,033 | Recovered server files, with 14 empty records excluded |
| S03 | p0864 | 1 | Recovered 8B answer |
| S04 | p0865–p0866 | 13 | Recovered 14B answers |

[MANIFEST.json](MANIFEST.json) contains file hashes. The [inventory builder](build.py) checks each selected original row, packet, reconstructed request and answer hash, plus anonymous page identity for the natural summaries. It reads no label files. Run `python -B runs/uptake_v2_inventory_20261213/build.py` from the repository root with the local archives present. Repeated runs check existing files and fail on changed bytes.

The local `private/` directory contains researcher-only tables. MAIN.tsv links an eligible answer to its anonymous ID and source row. MISSING.tsv identifies omitted cells. MECHANISM.tsv links extra responses to their baseline trial. All source paths are project-relative and line numbers start at one. The archive, anonymous key and in-progress labels stay local. A public checkout with only summary files cannot rebuild the private tables.
