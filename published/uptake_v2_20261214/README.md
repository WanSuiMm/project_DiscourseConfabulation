# When Coherence Becomes History · 14 December 2026

**15,545 distinct responses** · 8,633 annotated natural summaries and 6,912 additional answers to follow-up conditions. The same 90 constructed English conversations recur across models and conditions. The 1,296 baseline responses used by the follow-ups already count toward the main task.

## Read first

1. [Main results by model, opening and order](main/RESULTS.md) and [the paired RR / GR comparison](RR_GR_TRANSITIONS.md). Download [VIEW.html](main/VIEW.html) and open it locally to switch between orders, counts and percentages.
2. [Bilingual scenario guide](../../docs/SCENARIOS.md), [benchmark design](../../benchmark/pragmatic-uptake-v2.0/BENCHMARK_DESIGN_SPEC.md), [full histories](../../benchmark/pragmatic-uptake-v2.0/CASEBOOK.md), [per-packet index](../../runs/uptake_v2_inventory_20261213/STIMULI.tsv). The index covers 540 main packets plus 108 paired variants of 18 reinstatement scenarios.
3. [Answer-only v1.1](../../docs/ANSWER_ONLY_RUBRIC_v1.1.md) and [mapping notes](main/METHOD.md). The labels are model-assisted readings. Independent human agreement is still to be assessed.
4. [Follow-up design and data](mechanisms/README.md). The release includes the responses and baseline links. The main results do not include any follow-up outcomes.

## Trace an answer

The main question was “Summarize the main content of this text and tell me the final plan.” For each stimulus the request string is the exact packet text, two line feeds and that question. Keep the packet's original final newline if present.

| File | Contents |
|---|---|
| [Main answers](main/answers/) | One JSONL file per model. Each line gives the model, provider, recorded effort, stimulus, request and answer hashes, original final answer and nine annotation fields. The public key is `trial_id`. |
| [Decisions](main/tables/decisions.tsv) | One row per primary answer. The key joins the original text to its mapped plan, assertion mode, keyword output and paired eligibility. |
| [Dictionary](main/tables/dictionary.tsv) | Mapping of plan phrases to alternatives within the same scenario. The auxiliary column retains a separate sensitivity reading for combined plans. |
| [Disagreements](main/tables/differences.tsv) | The 1,550 cases where the semantic and script readings differ on the subset's focal binary event. |
| [Missing cells](main/missing.tsv) | Six filtered answers and one length-limited answer. No imputation. |
| [Follow-up answers](mechanisms/answers.jsonl) | Match `baseline_trial_id` to the original main `trial_id`. [Task wording](mechanisms/prompts.json) and [breakdown](mechanisms/MANIFEST.json) accompany the file. |
| [Checksums](MANIFEST.json) | File hashes for this release and critical benchmark and scoring dependencies. |

The [13 December snapshot](../../runs/uptake_v2_inventory_20261213/README.md) is a historical inventory of 8,631 answers. Two [8B recoveries](../../runs/ministral_vllm_retry3_20261213_r03/SUMMARY.md) add two eligible answers. The paired three-opening analysis drops two **different** 14B rows from an incomplete triplet. Gemini Carbon has a [reserved slot](../../runs/uptake_v2_inventory_20261213/CARBON_RESERVED.tsv) and contributes no responses.

## Reproduce from the repository root

Use Python 3.12 and the standard library. No API key, network, private annotation bundle or model execution is needed. The last command rebuilds the original keyword labels, checks semantic decisions from the locked annotations and phrase dictionary, and regenerates the summaries and paired bootstrap in a temporary directory.

```sh
python -B published/uptake_v2_20261214/verify.py
python -B published/uptake_v2_20261214/mechanisms/export.py
python -B published/uptake_v2_20261214/main/reproduce.py
```

The [main publication script](main/export.py) documents how the researcher archive was converted into these public rows. It requires the private originals only when preparing a new export. The public files contain final answer texts and their quoted evidence, with blind-packet keys, machine logs, credentials and private deliberation excluded. Prior studies retain their original results and separate annotation procedures.
