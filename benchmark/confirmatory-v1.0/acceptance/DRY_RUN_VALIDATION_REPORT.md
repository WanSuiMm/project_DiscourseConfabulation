# Protocol v1.0 Non-Model Dry-Run Validation Report

* **Status:** `PASS (ALL STATIC & OFFLINE PIPELINE CHECKS)`
* **Live LLM Calls Executed:** `0`
* **Synthetic Human Scores Saved:** `0`

## Verified Components

1. **Protocol Specifications & JSON Schemas**: All 19 files in `protocol/v1.0/` verified present, valid UTF-8, and valid JSON/JSON Schema.
2. **Verbatim Prompts**: `F0`, `F1`, `Task A`, `Task P`, and `Task E` match `RESEARCH_PROTOCOL.md` Section 7 verbatim.
3. **Schema Conformance**: All 60 episodes and 360 stimuli in `benchmark/confirmatory-v1.0/` pass `episode.schema.json` and `stimulus.schema.json`.
4. **Run Plan Dry Run (`generate_run_plan.py`)**: Verified `batch_01` Task A = `360` requests (`10 x 3 x 2 x 2 x 3`) and full 60-family projection = `2592` requests (`2,160 + 432`).
5. **120-Item Gold Set Sampler Dry Run (`generate_annotation_pack.py`)**: Verified exact stratified sampling (`120` items: `40` per condition, `60` per order, `60` per frame, `40` per model, `12` per family).
6. **Two-Stage Judge Dry Run (`judge_pipeline.py`)**: Verified strict `5/5` family-level split (0 overlap), Stage 1 ground-truth exclusion, full `(O, F)` inclusion, and kappa/F1 metrics.
7. **Statistical Analysis Dry Run (`analyze_results.py`)**: Verified UHCR sensitivity bounds, Task-Level Dissociation `D`, family-level cluster bootstrap CIs, and IRLS logistic regression fallback.
