# Validation Report (`pdelang-fidelity-v1.1-feasible`)

Automated static audit (zero live LLM calls).

| Check | Status | Details |
| --- | :---: | --- |
| Family Composition | **PASS** | 12 families (10 scale-down/revision + 2 genuine reinstatement; 2 per each of 6 domains). |
| Stimulus Count | **PASS** | 72 base stimuli (12 x 3 conditions x 2 orders). |
| Long-Form Depth & Tables | **PASS** | All 12 families >= 250 words/turn (A1 mean=261.4, min=250; A2 mean=276.5, min=252) and contain tables in both turns. |
| Zero Overlap vs Prior Benchmarks | **PASS** | 0 family_id or title overlap across 78 prior families. |
| SHA-256 Integrity | **PASS** | 72/72 packets match stimuli.jsonl hashes. |
| Evidence Span Coordinates | **PASS** | All verbatim evidence span offsets match. |
| Packet Non-Leakage & No Footer | **PASS** | Zero metadata leaks and zero 'Final recommendation' footers across 72 packets. |
| Minimal-Pair & P0/P1 Swap | **PASS** | 100% byte-identical shared A1 body & A2 across C0/C1/C2; exact P0/P1 swaps. |
| Opening Parity & Diversity | **PASS** | Mean words: C0=19.33, C1=21.67, C2=20.58 (|C2-C1|=1.08 <= 4.0); all 12 C2 starters unique. |
| PDELang Boundary Seam Integrity | **PASS** | All 12 A2 closing cues appear within final 220 chars and pair exclusively with C2 openers. |
| Run Plan Integrity | **PASS** | 72 fast P1/F0 trials and 288 full Task A trials verified against packet SHA-256. |
| Feasibility Parity (No Hard Caps) | **PASS** | Zero hard budget caps or external compliance/grant deadlines in pf01-pf10 A2 texts. |

All static checks passed with **0 errors**.
