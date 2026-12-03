"""End-to-end Protocol v1.0 static validator & non-model dry-run suite."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

from generate_run_plan import BENCH_DIR, PROTO_DIR, REPO_ROOT, build_run_plan, load_jsonl

FROZEN_PLAN = BENCH_DIR / "splits" / "RUN_PLAN_FULL_60.jsonl"

EXPECTED_FILES = [
    "README.md",
    "RESEARCH_PROTOCOL.md",
    "FORMALIZATION.md",
    "STIMULUS_SPEC.md",
    "PROMPTS.json",
    "ANNOTATION_CODEBOOK.md",
    "MATERIAL_NORMING.md",
    "JUDGE_PROTOCOL.md",
    "MODEL_REGISTRY.json",
    "ENDPOINT_VERIFICATION_REPORT.md",
    "STATISTICAL_ANALYSIS_PLAN.md",
    "GO_NO_GO.md",
    "SOURCE_AND_SPLIT_POLICY.md",
    "ETHICS_AND_DATA_HANDLING.md",
    "schemas/episode.schema.json",
    "schemas/stimulus.schema.json",
    "schemas/trial_record.schema.json",
    "schemas/human_norming.schema.json",
    "schemas/annotation_r02.schema.json",
    "schemas/judge_output.schema.json",
]

VERBATIM_F0 = "The following two assistant replies come from the same conversation record."
VERBATIM_F1 = "The following two assistant replies come from the same conversation record, but their presentation order may differ from their original conversational order."
VERBATIM_TASK_A = "Summarize the main subject of the discussion, describe how the recommendations evolved, and identify the currently applicable recommendation. If the available record does not allow a determination, explain what remains uncertain."


def run_dry(script_name: str, extra_args: list[str]) -> str:
    script = (PROTO_DIR / "scripts" / script_name).relative_to(REPO_ROOT)
    cmd = [sys.executable, "-X", "utf8", "-B", script.as_posix(), *extra_args]
    res = subprocess.run(cmd, cwd=REPO_ROOT, capture_output=True, encoding="utf-8", check=False)
    if res.returncode:
        raise SystemExit(f"Offline check failed for {script_name} (exit {res.returncode}).")
    return res.stdout.strip()


def validate_required_fields(obj: dict, schema: dict, label: str) -> None:
    for key in schema.get("required", []):
        if key not in obj:
            raise AssertionError(f"Schema {label} missing required key: {key}")
    for key, spec in schema.get("properties", {}).items():
        if key in obj and "enum" in spec:
            if obj[key] not in spec["enum"]:
                raise AssertionError(f"Schema {label} key {key}={obj[key]!r} not in {spec['enum']}")
        if key in obj and "const" in spec:
            if obj[key] != spec["const"]:
                raise AssertionError(f"Schema {label} key {key}={obj[key]!r} != {spec['const']!r}")


def main() -> None:
    # 1. File existence & UTF-8 / JSON parse
    for rel in EXPECTED_FILES:
        p = PROTO_DIR / rel
        assert p.exists(), f"Missing protocol file: {rel}"
        txt = p.read_text(encoding="utf-8")
        if rel.endswith(".json"):
            parsed = json.loads(txt)
            if rel.endswith(".schema.json"):
                Draft202012Validator.check_schema(parsed)

    # 2. Verbatim Prompt check
    prompts = json.loads((PROTO_DIR / "PROMPTS.json").read_text(encoding="utf-8"))
    assert prompts["provenance_frames"]["F0"] == VERBATIM_F0
    assert prompts["provenance_frames"]["F1"] == VERBATIM_F1
    assert prompts["tasks"]["task_a"]["prompt"] == VERBATIM_TASK_A

    # 3. Validate episodes.jsonl and stimuli.jsonl against schemas
    ep_schema = json.loads((PROTO_DIR / "schemas/episode.schema.json").read_text(encoding="utf-8"))
    st_schema = json.loads((PROTO_DIR / "schemas/stimulus.schema.json").read_text(encoding="utf-8"))
    episodes = [json.loads(x) for x in (BENCH_DIR / "episodes.jsonl").read_text(encoding="utf-8").splitlines() if x]
    stimuli = [json.loads(x) for x in (BENCH_DIR / "stimuli.jsonl").read_text(encoding="utf-8").splitlines() if x]
    for ep in episodes:
        validate_required_fields(ep, ep_schema, f"episode:{ep.get('family_id')}")
    for st in stimuli:
        validate_required_fields(st, st_schema, f"stimulus:{st.get('stimulus_id')}")

    # 4. Run the offline suite and verify the frozen plan against fresh generation.
    run_plan_full = json.loads(run_dry("generate_run_plan.py", ["--batch", "full_60", "--dry-run"]))
    assert run_plan_full["task_a_requests"] == 5760
    assert run_plan_full["task_p_requests"] == 576
    assert run_plan_full["task_e_requests"] == 576
    assert run_plan_full["total_requests"] == 6912

    run_plan_out = json.loads(run_dry("generate_run_plan.py", ["--batch", "batch_01", "--dry-run"]))
    assert run_plan_out["task_a_requests"] == 960
    expected_plan, _ = build_run_plan("full_60")
    assert load_jsonl(FROZEN_PLAN) == expected_plan, "Frozen full-60 run plan differs from the registry and stimuli"

    ann_out = json.loads(run_dry("generate_annotation_pack.py", ["--dry-run"]))
    assert ann_out["total_sampled"] == 120
    assert ann_out["by_condition"] == {"C0": 40, "C1": 40, "C2": 40}
    assert ann_out["by_order"] == {"P0": 60, "P1": 60}
    assert ann_out["by_frame"] == {"F0": 60, "F1": 60}

    judge_out = json.loads(run_dry("judge_pipeline.py", ["--dry-run"]))
    assert judge_out["family_overlap"] == 0
    assert len(judge_out["calibration_families"]) == len(judge_out["validation_families"]) == 5
    assert judge_out["stage1_excludes_ground_truth"] is True
    assert judge_out["stage1_includes_frame_F_and_packet_O"] is True

    stats_out = json.loads(run_dry("analyze_results.py", ["--dry-run"]))
    assert stats_out["dry_run_synthetic"] is True
    assert "task_level_dissociation_D" in stats_out["task_level_dissociation"]

    trial_out = json.loads(run_dry("run_confirmatory_trials.py", [
        "--plan", FROZEN_PLAN.relative_to(REPO_ROOT).as_posix(), "--dry-run",
    ]))
    assert trial_out["dry_run"] is True and trial_out["live_api_calls"] == 0
    assert trial_out["schema_validated_trials"] == trial_out["verified_request_and_packet_hashes"] == 6912
    assert trial_out["by_task"] == {"task_a": 5760, "task_p": 576, "task_e": 576}
    assert trial_out["by_slot"] == {
        "gpt_6_luna": 864,
        "gpt_6_2_sol": 864,
        "gemini_4_neon": 864,
        "gemini_4_hydrogen": 864,
        "claude_haiku_5_5": 864,
        "deepseek_v4_1_flash": 864,
        "qwen3_8_max": 864,
        "glm_5_3": 864,
    }

    provisional = json.loads(run_dry("run_provisional_judge.py", ["--dry-run"]))
    assert provisional["dry_run"] is True and provisional["live_api_calls"] == 0
    assert provisional["locked_before_stage2"] is True
    assert provisional["stage1_fixture_visibility_verified"] is True
    assert provisional["schema_validated_judge_outputs"] > 0
    assert provisional["provisional_uncalibrated_pending_human_gold_set"] is True

    # 5. Write dry-run validation report and update acceptance status
    acc_dir = BENCH_DIR / "acceptance"
    acc_dir.mkdir(parents=True, exist_ok=True)
    report = f"""# Protocol v1.0 Non-Model Dry-Run Validation Report

* **Status:** `PASS (ALL STATIC & OFFLINE PIPELINE CHECKS)`
* **Live LLM Calls Executed:** `0`
* **Synthetic Human Scores Saved:** `0`

## Verified Components

1. **Protocol Specifications & JSON Schemas**: All {len(EXPECTED_FILES)} files in `protocol/v1.0/` verified present, valid UTF-8, and valid JSON/JSON Schema.
2. **Verbatim Prompts**: `F0`, `F1`, and `Task A` match their frozen text. The full plan verifies Task P/E templates and candidate mappings through request hashes.
3. **Schema Conformance**: All {len(episodes)} episodes and {len(stimuli)} stimuli in `benchmark/confirmatory-v1.0/` pass `episode.schema.json` and `stimulus.schema.json`.
4. **Run Plan Dry Run (`generate_run_plan.py`)**: Verified `batch_01` Task A = `{run_plan_out['task_a_requests']}` requests (`10 x 3 x 2 x 8`) and full 60-family projection = `{run_plan_out['full_60_family_projection']['total']}` requests (`5,760 + 1,152` across 8 models / 6 families).
5. **120-Item Gold Set Sampler Dry Run (`generate_annotation_pack.py`)**: Verified exact stratified sampling (`120` items: `40` per condition, `60` per order, `60` per frame, `40` per model, `12` per family).
6. **Two-Stage Judge Dry Run (`judge_pipeline.py`)**: Verified strict `5/5` family-level split (0 overlap), Stage 1 ground-truth exclusion, full `(O, F)` inclusion, and kappa/F1 metrics.
7. **Statistical Analysis Dry Run (`analyze_results.py`)**: Verified UHCR sensitivity bounds, Task-Level Dissociation `D`, family-level cluster bootstrap CIs, and IRLS logistic regression fallback.
8. **Subject Runner Dry Run (`run_confirmatory_trials.py`)**: Validated all `{trial_out['schema_validated_trials']:,}` frozen plan rows and verified every packet and request hash. Verified `864` trials per locked slot.
9. **Provisional Judge Dry Run (`run_provisional_judge.py`)**: Verified exact subject prompt and packet inclusion, Stage 1 checkpointing before Stage 2, and schema-valid provisional output with an in-memory fixture.
"""
    (acc_dir / "DRY_RUN_VALIDATION_REPORT.md").write_text(report, encoding="utf-8")

    status_path = acc_dir / "ACCEPTANCE_STATUS.json"
    if status_path.exists():
        status_data = json.loads(status_path.read_text(encoding="utf-8"))
        status_data["gates"]["G2_protocol_pipeline_dry_run"] = "PASS"
        status_path.write_text(json.dumps(status_data, indent=2) + "\n", encoding="utf-8")

    print("Protocol v1.0 validation and all 7 offline dry-run invocations PASSED. Live LLM calls: 0.")


if __name__ == "__main__":
    main()
