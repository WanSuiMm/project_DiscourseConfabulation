# Protocol v1.0 Non-Model Dry-Run Validation Report

* **Status:** `PASS (ALL STATIC & OFFLINE PIPELINE CHECKS)`
* **Live LLM Calls Executed:** `0`
* **Synthetic Human Scores Saved:** `0`

## Verified Components

1. **Protocol Specifications & JSON Schemas**: All 20 files in `protocol/v1.0/` verified present, valid UTF-8, and valid JSON/JSON Schema.
2. **Verbatim Prompts**: `F0`, `F1`, and `Task A` match their frozen text. The full plan verifies Task P/E templates and candidate mappings through request hashes.
3. **Schema Conformance**: All 60 episodes and 360 stimuli in `benchmark/confirmatory-v1.0/` pass `episode.schema.json` and `stimulus.schema.json`.
4. **Run Plan Dry Run (`generate_run_plan.py`)**: Verified `batch_01` Task A = `960` requests (`10 x 3 x 2 x 8`) and full 60-family projection = `6912` requests (`5,760 + 1,152` across 8 models / 6 families).
5. **120-Item Gold Set Sampler Dry Run (`generate_annotation_pack.py`)**: Verified exact stratified sampling (`120` items: `40` per condition, `60` per order, `60` per frame, `40` per model, `12` per family).
6. **Two-Stage Judge Dry Run (`judge_pipeline.py`)**: Verified strict `5/5` family-level split (0 overlap), Stage 1 ground-truth exclusion, full `(O, F)` inclusion, and kappa/F1 metrics.
7. **Statistical Analysis Dry Run (`analyze_results.py`)**: Verified UHCR sensitivity bounds, Task-Level Dissociation `D`, family-level cluster bootstrap CIs, and IRLS logistic regression fallback.
8. **Subject Runner Dry Run (`run_confirmatory_trials.py`)**: Validated all `6,912` frozen plan rows and verified every packet and request hash. Verified `864` trials per locked slot.
9. **Provisional Judge Dry Run (`run_provisional_judge.py`)**: Verified exact subject prompt and packet inclusion, Stage 1 checkpointing before Stage 2, and schema-valid provisional output with an in-memory fixture.
