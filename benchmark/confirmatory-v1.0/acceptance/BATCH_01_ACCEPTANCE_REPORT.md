# Batch 01 & Confirmatory Scaling Acceptance Report (`Protocol v1.0`)

* **Current Status:** `FULL_60_FROZEN__8_MODEL_MATRIX__WAVE1_LIVE` (60 families constructed and statically verified. Human norming proceeds in parallel.)
* **Schedule Mode:** `parallel_production_and_verification` (per the [protocol schedule revision](../../../protocol/v1.0/GO_NO_GO.md))
* **Full 60-Family Scaling Authorized:** **YES** (60 families, 360 stimuli frozen; Batch 01 norming runs in parallel)
* **Full 6,912-Request (8-Model / 6-Family) Run Status:** `WAVE1_READY_3456__WAVE2_PENDING_3456`
* **Model Run Authorization:** **WAVE1_AUTHORIZED_3456__WAVE2_AFTER_ENDPOINT_VERIFICATION**

| Gate | Component | Status | Notes |
|---|---|---|---|
| **G1** | Static Stimulus & Minimal-Pair Checks | `PASS` | 60 families, 360 packets, exact byte invariants & C1/C2 wording parity |
| **G1** | Behavioral Human Material Norming (`R01–R08`) | `PENDING_REAL_HUMAN_DATA_PARALLEL` | Refined `R01–R08` packs generated; `human_returns/` empty; non-blocking |
| **G2** | Non-Model Pipeline Dry Run | `PASS` | Verified via `protocol/v1.0/scripts/validate_protocol.py` |
| **G2** | Live Model Endpoints (`MODEL_REGISTRY.json`) | `PARTIAL_WAVE1_LIVE__WAVE2_PENDING` | 6/8 slots verified live (`gpt_6_luna`, `gpt_6_2_sol`, `gemini_4_neon`, `gemini_4_hydrogen`, `deepseek_v4_1_flash`, `glm_5_3`). See the [endpoint verification report](../../../protocol/v1.0/ENDPOINT_VERIFICATION_REPORT.md). |
| **G3** | 120-Item Stratified Human Gold Set | `PENDING_MODEL_RUNS_AND_HUMAN_CODING` | Blind `(O, F)` + raw output coding (`generate_annotation_pack.py`) |
| **G4** | Calibrated Judge (Independent Family Split) | `PENDING_HUMAN_GOLD_SET` | Pipeline & metrics verified offline |
