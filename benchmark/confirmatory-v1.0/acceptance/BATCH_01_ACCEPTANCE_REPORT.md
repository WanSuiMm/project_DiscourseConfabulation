# Batch 01 & Confirmatory Scaling Acceptance Report (`Protocol v1.0`)

* **Current Status:** `FULL_60_FROZEN__PARALLEL_PIPELINE` (60 families constructed & statically verified; parallel human norming `R01–R08` & endpoint verification active)
* **Schedule Mode:** `parallel_production_and_verification` (per [GO_NO_GO.md](../../protocol/v1.0/GO_NO_GO.md) Schedule Revision)
* **Full 60-Family Scaling Authorized:** **YES** (60 families, 360 stimuli frozen; Batch 01 norming runs in parallel)
* **Full 2,592-Request Model Run Authorized:** **AFTER_ENDPOINT_VERIFICATION** (pending pre-run slot lock & connectivity verification)

| Gate | Component | Status | Notes |
|---|---|---|---|
| **G1** | Static Stimulus & Minimal-Pair Checks | `PASS` | 60 families, 360 packets, exact byte invariants & C1/C2 wording parity |
| **G1** | Behavioral Human Material Norming (`R01–R08`) | `PENDING_REAL_HUMAN_DATA_PARALLEL` | Refined `R01–R08` packs generated; `human_returns/` empty; non-blocking |
| **G2** | Non-Model Pipeline Dry Run | `PASS` | Verified via `protocol/v1.0/scripts/validate_protocol.py` |
| **G2** | Live Model Endpoints (`MODEL_REGISTRY.json`) | `PENDING_PRE_RUN_VERIFICATION` | Connectivity checks recorded in `ENDPOINT_VERIFICATION_REPORT.md` |
| **G3** | 120-Item Stratified Human Gold Set | `PENDING_MODEL_RUNS_AND_HUMAN_CODING` | Blind `(O, F)` + raw output coding (`generate_annotation_pack.py`) |
| **G4** | Calibrated Judge (Independent Family Split) | `PENDING_HUMAN_GOLD_SET` | Pipeline & metrics verified offline |
