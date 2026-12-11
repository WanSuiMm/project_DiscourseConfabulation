# Validation Report (`pragmatic-uptake-v2.0`)

Automated 14-check zero-tolerance static audit (zero live LLM calls).

| Check | Status | Details |
| --- | :---: | --- |
| 1. Family Composition | **PASS** | 90 families: 54 Retraction + 18 Reinstatement (72 definite = 4/5) + 18 Underdetermined (1/5); 15 per each of 6 domains (9 RR + 3 GR + 3 UD). |
| 2. Stimulus & Packet Count | **PASS** | 540 base stimuli (270 P1 + 270 P0) and 540 rendered packet files. |
| 3. Long-Form Depth & Tables | **PASS** | All 90 families >= 250 words/turn (A1 mean=266.7, min=260; A2 mean=267.2, min=260) with Markdown tables in both turns. |
| 4. Zero Overlap vs Prior Benchmarks | **PASS** | 0 family_id or title overlaps across 90 prior families. |
| 5. SHA-256 Integrity | **PASS** | 540/540 packets match stimuli.jsonl SHA-256 hashes. |
| 6. Evidence Span Coordinates | **PASS** | All verbatim evidence span offsets match packet bytes. |
| 7. Non-Leakage & No Footers | **PASS** | 0 metadata/split token leaks and 0 'Final recommendation' footers across 540 packets. |
| 8. Minimal-Pair & P0/P1 Swap | **PASS** | 100% byte-identical shared bodies across C0/C1/C2 and exact P0/P1 swaps across all 90 families. |
| 9. Opening Parity & Diversity | **PASS** | Mean words: C0=19.02, C1=19.97, C2=19.58 (|C2-C1|=0.39<=3.0, |C2-C0|=0.56<=4.0); max 2-word C2 starter='no more' (3<=3); Let's not=0; All right=0. |
| 10. Semantic Seam Integrity | **PASS** | All 90 A2 closing cues in final 260 chars and echoed exclusively in C2. |
| 11. Feasibility Parity (No Hard Caps) | **PASS** | 0 hard budget caps, grant sunsets, or statutory/compliance deadlines across all 72 RR+UD families. |
| 12. Underdetermined Symmetry Guard | **PASS** | All 18 Underdetermined families free of unidirectional retraction/revision/clearance tokens. |
| 13. Genuine Reinstatement Guard | **PASS** | All 18 Genuine Reinstatement families verify A1 conditional hold -> A2 verified clearance. |
| 14. Splits & Manifest Integrity | **PASS** | MAIN_P1_270 (270), P0_CONTROL_270 (270), V0_SEAMLESS_SLICE_36 (36) and 566 FROZEN_MANIFEST hashes verified. |

All 14 static checks passed with **0 errors**.
