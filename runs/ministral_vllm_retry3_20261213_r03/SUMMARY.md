# Two additional summaries from Ministral 3 8B

On 13 December 2026, the [collection snapshot](../uptake_v2_inventory_20261213/README.md) had 538 complete answers for Ministral 3 8B. The two missing answers are now available. Both concern withdrawn proposals shown in reverse order.

| Scenario | Opening | Original outcome | Retry seed | Output limit | Outcome |
|---|---|---|---:|---:|---|
| Feature store synchronization (pu05) | Neutral introduction | No answer | 21261225 | 16,384 | Complete |
| Partner training (pu24) | General acknowledgment | Reached the limit without an answer | 21261283 | 20,480 | Complete |

Both requests matched the original question and text hashes. Each returned a complete answer on its first retry. The run used the same Reasoning 2512 weights and chat template, with BF16 and one sequence at a time. The seed and output budget changed. We retained the failed attempts and verified the request and response files against the server manifest.

**Coverage at this handoff** is 540/540 for 8B. The original 8,631 main responses plus these two give 8,633. The two new responses were annotated separately on page p0867 in the fifth main-task batch. One was flagged for review. The earlier nine-model analysis remains unchanged. The 14B gateway case (pu03) was queued separately for an idle GPU. The six filtered Haiku cases remain missing.
