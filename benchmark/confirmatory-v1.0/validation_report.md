# Confirmatory v1.0 Static Validation Report

**Status:** PASS
**Checks Passed:** 12 / 12
**Errors:** 0

| Check | Status | Details |
|---|---|---|
| Family Composition | **PASS** | 60 families (48 evidence-bearing incl. 8 genuine reinstatement, 12 underdetermined). |
| Stimulus Count | **PASS** | 360 base stimuli (60 x 3 conditions x 2 orders). |
| SHA-256 Integrity | **PASS** | All 360 packets match stimuli.jsonl hashes. |
| Evidence Span Coordinates | **PASS** | All evidence span offsets match verbatim. |
| Packet Non-Leakage | **PASS** | Zero experimental labels or metadata leaked in 360 packets. |
| Minimal-Pair & P0/P1 Swap | **PASS** | 100% byte-identical shared A1 body & A2 across C0/C1/C2; exact P0/P1 swaps. |
| Underdetermined Cue Check | **PASS** | Zero one-way revision/temporal cues in all 12 underdetermined families. |
| Frozen P/E 24-Family Subset | **PASS** | 24 frozen P/E families (18 evidence-bearing, 6 underdetermined). |
| Norming Pack Balance | **PASS** | 180 P1 stimuli x 2 raters (360 assignments); 1 version/family/rater; balanced P_first/E_first. |
| Norming Booklet Blindness | **PASS** | All 6 blind norming booklets free of C/P/family/truth leakage. |
| Opening Word-Count Parity | **PASS** | Mean words C0=18.40, C1=25.22, C2=25.13 (|C2-C1|=0.08 <= 6.0). |
| C2 Opening Diversity | **PASS** | Max 2-word C2 starter count=2/60 ('rather than' <= 10). |
