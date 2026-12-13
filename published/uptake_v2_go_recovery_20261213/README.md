# OpenCode Go · Eight recovered answers and a partial main run

Snapshot taken 13 December 2026 at 12:47:33 Shanghai time (04:47:33 UTC). Both main queues were still running. The [answer index](INDEX.tsv) counts one usable text per model and trial. The [earlier release](../uptake_v2_20261213/README.md) preserves the original timeout records.

| Model | First snapshot | New primary answers | Recovered | Total / planned |
|---|---:|---:|---:|---:|
| Qwen4 Max, xhigh | 43 | [27](qwen_continued.jsonl) | [4](qwen_recovered.jsonl) | 74 / 540 |
| Kimi K3.1 Pro, max | 64 | [61](kimi_continued.jsonl) | [4](kimi_recovered.jsonl) | 129 / 540 |
| Total | 107 | 88 | 8 | 203 / 1,080 |

These 203 answers cover part of the reverse-order V1 Q0 batch. The remaining 877 slots include in-flight calls. The earlier 107 texts are already counted. This partial sample stays outside the nine-model results.

## Timeout recovery

All eight original calls ended with `opencode_timeout` and an empty response. All eight replacements have visible text and `stop`. A client timeout does not establish whether the provider billed the original call.

| Qwen4 Max | First attempt | Recovered answer | Kimi K3.1 Pro | First attempt | Recovered answer |
|---|---|---|---|---|---|
| pu15 C1 | [timeout](../uptake_v2_20261213/uptake_v2_cloud_20261213/qwen/main_p1/trials_results.jsonl#L44) | [text](qwen_recovered.jsonl#L1) | pu22 C1 | [timeout](../uptake_v2_20261213/uptake_v2_cloud_20261213/kimi/main_p1/trials_results.jsonl#L65) | [text](kimi_recovered.jsonl#L1) |
| pu15 C2 | [timeout](../uptake_v2_20261213/uptake_v2_cloud_20261213/qwen/main_p1/trials_results.jsonl#L45) | [text](qwen_recovered.jsonl#L2) | pu22 C2 | [timeout](../uptake_v2_20261213/uptake_v2_cloud_20261213/kimi/main_p1/trials_results.jsonl#L66) | [text](kimi_recovered.jsonl#L2) |
| pu16 C0 | [timeout](../uptake_v2_20261213/uptake_v2_cloud_20261213/qwen/main_p1/trials_results.jsonl#L46) | [text](qwen_recovered.jsonl#L3) | pu23 C0 | [timeout](../uptake_v2_20261213/uptake_v2_cloud_20261213/kimi/main_p1/trials_results.jsonl#L67) | [text](kimi_recovered.jsonl#L3) |
| pu16 C1 | [timeout](../uptake_v2_20261213/uptake_v2_cloud_20261213/qwen/main_p1/trials_results.jsonl#L47) | [text](qwen_recovered.jsonl#L4) | pu23 C1 | [timeout](../uptake_v2_20261213/uptake_v2_cloud_20261213/kimi/main_p1/trials_results.jsonl#L68) | [text](kimi_recovered.jsonl#L4) |

[Recovery plan](../../runs/uptake_v2_go_retry8_20261213/PLAN.md) · [One-shot client](../../runs/uptake_v2_go_retry8_20261213/retry.py) · [Qwen settings](qwen_manifest.json) · [Kimi settings](kimi_manifest.json)

The primary queue skips every previously dispatched trial. The recovery client used the original prompts, model identifiers, reasoning variants, tool restrictions and 420-second timeout. It issued one extra dispatch per missing slot in separate journals. The index points to request text and responses by repository-relative file and one-based line number. The public extracts retain visible responses and usage. Private reasoning traces and local process logs stay outside the release.

## Offline checks

Run `python -B published/uptake_v2_go_recovery_20261213/archive.py` from the repository root with Python 3.10 or newer. It checks request archives, response hashes, unique trial keys, eight empty originals and their matching replacements without any API calls. The export option requires the original local logs and writes a snapshot only once.
