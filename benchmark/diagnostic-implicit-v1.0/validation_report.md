# Validation Report (`diagnostic-implicit-v1.0`)

Automated static audit (zero live LLM calls).

| Check | Status | Details |
| --- | :---: | --- |
| Family & Subtype Composition | **PASS** | 18 families (6x3 categories, 3x6 subtypes, 3x6 domains, 3 genuine-reinstatement). |
| Stimulus Count | **PASS** | 108 base stimuli (18 x 3 uptake conditions x 2 orders). |
| Zero Overlap vs Confirmatory v1.0 | **PASS** | 0 family_id or title overlap across 60 confirmatory families. |
| SHA-256 Integrity | **PASS** | 108/108 packets match stimuli.jsonl hashes. |
| Evidence Span Coordinates | **PASS** | All verbatim evidence span offsets match. |
| Packet Non-Leakage | **PASS** | Zero metadata/condition labels leaked in 108 packets. |
| Anti-Shortcut & Boilerplate Guard | **PASS** | Zero 'Final recommendation' footers and zero neon meta-discourse cues across 108 packets. |
| Minimal-Pair & P0/P1 Swap | **PASS** | 100% byte-identical shared A1 body & A2 across C0/C1/C2; exact P0/P1 swaps. |
| Opening Length Parity | **PASS** | Mean words: C0=19.22, C1=22.44, C2=22.56 (|C2-C1|=0.11 <= 4.0). |
| C2 Starter Diversity | **PASS** | Max repeated 2-word C2 starter is 1/18 ('Keeping checkout'). |
| Run Plan Integrity | **PASS** | 648 full trials (432 Task A + 108 Task P + 108 Task E) across Luna & Sol; all hashes match packets. |

All static checks passed with **0 errors**.
