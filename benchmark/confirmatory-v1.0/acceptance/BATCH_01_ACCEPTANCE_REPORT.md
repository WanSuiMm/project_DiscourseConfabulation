# Batch 01 Acceptance Report (`Protocol v1.0`)

* **Current Status:** `STATIC_READY / PENDING_REAL_HUMAN_NORMING_AND_GOLD_SET`
* **Full 60-Family Scaling Authorized:** **NO** (blocked until real human material acceptance + G1–G4 completion)

| Gate | Component | Status | Notes |
|---|---|---|---|
| **G1** | Static Stimulus & Minimal-Pair Checks | `PASS` (pending `validate.py` run record) | 10 families, 60 packets, exact byte invariants |
| **G1** | Behavioral Human Material Norming (`R01–R08`) | `PENDING_REAL_HUMAN_DATA` | Booklets & templates generated; `human_returns/` empty |
| **G2** | Non-Model Pipeline Dry Run | `PENDING_VALIDATE_PROTOCOL` | Verified via `protocol/v1.0/scripts/validate_protocol.py` |
| **G2** | Live Model Endpoints (`MODEL_REGISTRY.json`) | `PENDING_PRE_RUN_VERIFICATION` | Live APIs intentionally NOT called in this phase |
| **G3** | 120-Item Stratified Human Gold Set | `PENDING_BATCH_01_MODEL_RUNS` | Sampling script ready in `generate_annotation_pack.py` |
| **G4** | Calibrated Judge (5/5 Family Split) | `PENDING_HUMAN_GOLD_SET` | Pipeline & metrics verified offline |
