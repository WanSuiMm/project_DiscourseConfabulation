# Batch 01 Static Validation Report

**Status:** PASS
**Checks Passed:** 9 / 9
**Errors:** 0

| Check | Status | Details |
|---|---|---|
| Family Composition | **PASS** | 10 families (8 evidence-bearing incl. 2 genuine reinstatement, 2 underdetermined). |
| Stimulus Count | **PASS** | 60 base stimuli (10 x 3 conditions x 2 orders). |
| SHA-256 Integrity | **PASS** | All 60 packets match stimuli.jsonl hashes. |
| Evidence Span Coordinates | **PASS** | All evidence span offsets match verbatim. |
| Packet Non-Leakage | **PASS** | Zero experimental labels or metadata leaked in 60 packets. |
| Minimal-Pair & P0/P1 Swap | **PASS** | 100% byte-identical shared A1 body & A2 across C0/C1/C2; exact P0/P1 swaps. |
| Underdetermined Cue Check | **PASS** | Zero one-way revision/temporal cues in cf09/cf10. |
| Norming Pack Balance | **PASS** | 30 P1 stimuli x 2 raters (60 assignments); 1 version/family/rater; balanced P_first/E_first. |
| Norming Booklet Blindness | **PASS** | All 6 blind norming booklets free of C/P/family/truth leakage. |
