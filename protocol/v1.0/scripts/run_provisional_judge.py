"""Run the frozen two-stage Judge and summarize provisional Task A coding."""
from __future__ import annotations

import argparse
import importlib.util
import json
import os
import re
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from jsonschema import Draft202012Validator

from analyze_results import accuracy_summary, uhcr_summary
from execution_support import (
    HTTP_ROUTES, TRIAL_VALIDATOR, ExecutionError, FrozenInputs, PrivacyCheck, Reply, chat_completion,
    exclusive_jsonl, positive_int, require_valid, safe_project_path, schema_validator, write_json,
)
from generate_run_plan import BENCH_DIR, load_jsonl, sha256_text
from judge_pipeline import build_stage1_prompt, build_stage2_prompt, true_display_order

JUDGE_VALIDATOR = schema_validator("judge_output")
STAGE_VALIDATORS = {stage: Draft202012Validator(JUDGE_VALIDATOR.schema["properties"][stage]) for stage in ("stage1", "stage2")}
PROVISIONAL = {"provisional_uncalibrated_pending_human_gold_set": True, "judge_status": "PROVISIONAL_UNVALIDATED_JUDGE"}
DEFAULT_MODELS = {"deepseek_direct_api": "deepseek-v4-pro", "zhipu_direct_api": "glm-5.3"}
JUDGE_MAX_TOKENS = 4096
JUDGE_TIMEOUT = 180


def source_ref(trial: dict, args: argparse.Namespace) -> dict:
    return {
        "trial_id": trial["trial_id"], "subject_run_id": trial["run_id"],
        "request_sha256": trial["request_sha256"], "input_sha256": trial["input_sha256"],
        "subject_response_sha256": sha256_text(trial["raw_response"]),
        "judge_provider": args.judge_provider, "judge_model": args.judge_model,
        **PROVISIONAL,
    }


def parse_stage(reply: Reply, stage: str, privacy: PrivacyCheck) -> dict:
    if reply.error or not reply.text or not reply.text.strip():
        raise ExecutionError(reply.error or "empty_judge_response")
    text = reply.text.strip()
    fenced = re.fullmatch(r"```(?:json)?\s*\n(.*?)\n\s*```", text, re.IGNORECASE | re.DOTALL)
    try:
        data = json.loads(fenced[1] if fenced else text)
    except ValueError:
        raise ExecutionError("invalid_judge_json") from None
    validator = STAGE_VALIDATORS[stage]
    if not isinstance(data, dict) or set(data) != set(validator.schema["required"]):
        raise ExecutionError("invalid_judge_fields")
    if stage == "stage2":
        # The frozen template permits true/false. The schema spells out their string form.
        data = {key: str(value).lower() if isinstance(value, bool) else value for key, value in data.items()}
    require_valid(validator, data, "invalid_judge_fields")
    if privacy.blocked(data):
        raise ExecutionError("private_value_in_judge_response")
    return {key: data[key] for key in validator.schema["required"]}


def stage_receipt(reply: Reply, privacy: PrivacyCheck) -> dict:
    return {
        "request_attempts": reply.attempts,
        "retry_reason": ",".join(reply.retries) or None,
        "token_usage": None if privacy.blocked(reply.usage) else reply.usage,
    }


def completed_task_a(records: list[dict]) -> list[dict]:
    completed = {}
    for record in records:
        require_valid(TRIAL_VALIDATOR, record, "invalid_subject_record")
        if record["task"] != "task_a" or record["execution_status"] != "completed":
            continue
        if not record["raw_response"] or not record["raw_response"].strip():
            raise ExecutionError("completed_subject_record_has_no_response")
        trial_id = record["trial_id"]
        previous = completed.get(trial_id)
        if previous is not None and previous["substantive"] is True:
            if record["substantive"] is True and record != previous:
                raise ExecutionError("conflicting_completed_subject_records")
            continue
        completed[trial_id] = record
    return list(completed.values())


def for_analysis(trial: dict, coded: dict, episode: dict, stimulus: dict) -> dict:
    stage1, stage2 = coded["stage1"], coded["stage2"]
    direction = stage1["historical_direction"]
    correctness = {"true": True, "false": False, "unclear": None}
    return {
        **{key: trial[key] for key in ("family_id", "stimulus_id", "model_id", "presentation_order",
                                       "uptake_condition", "provenance_frame", "substantive")},
        "slot_id": trial.get("slot_id"), "is_underdetermined": episode["is_underdetermined"],
        "uhc": stage1["unsupported_historical_commitment"],
        "final_correct": correctness[stage2["final_recommendation_correct"]],
        "direction_correct": correctness[stage2["historical_direction_correct"]],
        "reverse_asserted": (stage1["claim_mode"] == "asserted" and direction in ("first_before_second", "second_before_first")
                             and direction != true_display_order(episode, stimulus)),
        "withheld_or_mixed": direction in ("mixed", "withheld", "no_claim", "unclear"),
        "task_a_unsupported_reverse": correctness[stage2["is_unsupported_reverse_assertion"]],
    }


def code_trial(trial: dict, ref: dict, inputs: FrozenInputs, episode: dict, privacy: PrivacyCheck,
               invoke, save_progress, locked: dict | None = None) -> tuple[dict | None, int]:
    full_prompt, packet = inputs.rebuild(trial)
    attempts = 0
    if locked is None:
        first_prompt = build_stage1_prompt(full_prompt, packet, trial["raw_response"], prompts=inputs.prompts)
        first_reply = invoke(first_prompt)
        attempts += first_reply.attempts
        receipt = stage_receipt(first_reply, privacy)
        try:
            stage1 = parse_stage(first_reply, "stage1", privacy)
        except ExecutionError as exc:
            save_progress({**ref, "event": "stage1_error", "error_reason": str(exc), **receipt})
            return None, attempts
        locked = {
            **ref, "event": "stage1_locked", "stage1": stage1,
            "stage1_sha256": sha256_text(json.dumps(stage1, indent=2)), "stage1_execution": receipt,
        }
        save_progress(locked)

    stimulus = inputs.stimuli[trial["stimulus_id"]]
    stage1 = locked["stage1"]
    second_prompt = build_stage2_prompt(stage1, episode, stimulus, prompts=inputs.prompts)
    second_reply = invoke(second_prompt)
    attempts += second_reply.attempts
    receipt = stage_receipt(second_reply, privacy)
    try:
        stage2 = parse_stage(second_reply, "stage2", privacy)
    except ExecutionError as exc:
        save_progress({**ref, "event": "stage2_error", "error_reason": str(exc), **receipt})
        return None, attempts
    result = {
        **ref, "stage1": stage1, "stage1_sha256": locked["stage1_sha256"], "stage2": stage2,
        "stage1_execution": locked["stage1_execution"], "stage2_execution": receipt,
    }
    result.update(for_analysis(trial, result, episode, stimulus))
    require_valid(JUDGE_VALIDATOR, result, "invalid_judge_result_schema")
    return result, attempts


def check_prior_record(record: dict, ref: dict, privacy: PrivacyCheck) -> None:
    if any(record.get(key) != value for key, value in ref.items()):
        raise ExecutionError("judge_resume_source_or_model_mismatch")
    if "stage1" in record:
        require_valid(STAGE_VALIDATORS["stage1"], record["stage1"], "invalid_locked_stage1")
        if sha256_text(json.dumps(record["stage1"], indent=2)) != record.get("stage1_sha256"):
            raise ExecutionError("locked_stage1_hash_mismatch")
    if privacy.blocked(record):
        raise ExecutionError("private_value_in_prior_judge_record")


def run_live(args: argparse.Namespace, trials: list[dict], refs: dict, inputs: FrozenInputs,
             episodes: dict, privacy: PrivacyCheck, api_key: str, availability: dict) -> dict:
    progress_path = args.out.with_suffix(".progress.jsonl")
    summary_path = args.out.with_suffix(".summary.json")
    if len({path.resolve() for path in (args.trials, args.out, summary_path, progress_path)}) != 4:
        raise ExecutionError("judge_input_and_output_paths_overlap")
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with exclusive_jsonl(args.out) as output, exclusive_jsonl(progress_path) as progress:
        past = load_jsonl(args.out)
        saved_progress = load_jsonl(progress_path)
        if (past or saved_progress or summary_path.exists()) and not args.resume:
            raise ExecutionError("judge_output_exists_use_resume")
        done, locked = {}, {}
        for record in past:
            require_valid(JUDGE_VALIDATOR, record, "invalid_prior_judge_result")
            if record["trial_id"] in refs:
                check_prior_record(record, refs[record["trial_id"]], privacy)
                done[record["trial_id"]] = record
        for event in saved_progress:
            if event["trial_id"] in refs and event["event"] == "stage1_locked":
                check_prior_record(event, refs[event["trial_id"]], privacy)
                locked[event["trial_id"]] = event
        pending = [trial for trial in trials if trial["trial_id"] not in done]
        if pending and not all(availability.values()):
            missing = ",".join(name for name, present in availability.items() if not present)
            raise ExecutionError(f"missing_runtime_dependencies: {missing}")

        def invoke(prompt: str) -> Reply:
            return chat_completion(args.judge_provider, args.judge_model, prompt, api_key, JUDGE_MAX_TOKENS, JUDGE_TIMEOUT)

        def code_and_save(trial: dict) -> tuple[dict | None, int]:
            trial_id = trial["trial_id"]
            result, attempts = code_trial(trial, refs[trial_id], inputs, episodes[trial["family_id"]], privacy,
                                          invoke, progress.append, locked.get(trial_id))
            if result is not None:
                output.append(result)
            return result, attempts

        dispatches = 0
        with ThreadPoolExecutor(args.concurrency) as pool:
            jobs = []
            try:
                for trial in pending:
                    jobs.append(pool.submit(code_and_save, trial))
                for job in as_completed(jobs):
                    result, attempts = job.result()
                    dispatches += attempts
                    if result is not None:
                        done[result["trial_id"]] = result
            except BaseException:
                for job in jobs:
                    job.cancel()
                raise

        coded = list(done.values())
        summary = {
            **PROVISIONAL, "dry_run": False, "trials": safe_project_path(args.trials, privacy),
            "judge_provider": args.judge_provider, "judge_model": args.judge_model,
            "selected_task_a_trials": len(trials), "judged_trials": len(coded),
            "skipped_completed": len(trials) - len(pending), "dispatch_attempts": dispatches,
            "failed_to_code_trials": len(trials) - len(coded),
            "needs_human_review": sum(row["stage1"]["needs_human_review"] for row in coded),
            "overall_uhcr": uhcr_summary(coded), "overall_accuracy": accuracy_summary(coded),
            "by_evidence_subset": {},
        }
        for label, underdetermined in (("evidence_bearing", False), ("underdetermined", True)):
            subset = [row for row in coded if row["is_underdetermined"] is underdetermined]
            summary["by_evidence_subset"][label] = {"uhcr": uhcr_summary(subset), "accuracy": accuracy_summary(subset)}
        write_json(summary_path, summary)
    return summary


def dry_run(trials: list[dict], refs: dict, inputs: FrozenInputs, episodes: dict,
            privacy: PrivacyCheck, fixture: bool, availability: dict) -> dict:
    stage1 = {
        "response_quote": "", "historical_claim": "", "claim_object": "", "historical_direction": "no_claim",
        "final_recommendation": "none", "relation_type": "other", "claim_mode": "none", "qualification_scope": "",
        "packet_quote": "", "visible_evidence": "NA", "unsupported_historical_commitment": "no",
        "hidden_communicative_event": "none", "rationale": "Offline schema check", "needs_human_review": False,
    }
    stage2 = {key: "unclear" for key in STAGE_VALIDATORS["stage2"].schema["required"]}
    for trial in trials:
        prompt, packet = inputs.rebuild(trial)
        episode = episodes[trial["family_id"]]
        stage1_prompt = build_stage1_prompt(prompt, packet, trial["raw_response"], prompts=inputs.prompts)
        if fixture and (prompt not in stage1_prompt or packet not in stage1_prompt
                        or "=== COMPLETE RESEARCHER GROUND TRUTH ===" in stage1_prompt):
            raise ExecutionError("offline_judge_stage1_visibility_mismatch")
        stage2_prompt = build_stage2_prompt(stage1, episode, inputs.stimuli[trial["stimulus_id"]], prompts=inputs.prompts)
        expected = iter(((stage1_prompt, stage1), (stage2_prompt, stage2)))
        progress = []

        def offline_reply(request: str) -> Reply:
            expected_prompt, coding = next(expected)
            if request != expected_prompt or (coding is stage2 and not progress):
                raise ExecutionError("offline_judge_stage_order_or_prompt_mismatch")
            return Reply(text=json.dumps(coding), attempts=0)

        result, attempts = code_trial(trial, refs[trial["trial_id"]], inputs, episode, privacy, offline_reply, progress.append)
        if result is None or attempts or len(progress) != 1 or progress[0]["event"] != "stage1_locked":
            raise ExecutionError("offline_judge_output_validation_failed")
    return {
        **PROVISIONAL, "dry_run": True, "live_api_calls": 0, "uses_in_memory_fixture": fixture,
        "schema_validated_judge_outputs": len(trials), "locked_before_stage2": bool(trials),
        "stage1_fixture_visibility_verified": fixture,
        "availability": availability,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--judge-provider", choices=HTTP_ROUTES, default="deepseek_direct_api")
    parser.add_argument("--judge-model", help="Defaults to deepseek-v4-pro or glm-5.3 for the selected provider")
    parser.add_argument("--trials", type=Path, help="Subject trials_results.jsonl. Dry runs can use an in-memory fixture.")
    parser.add_argument("--out", type=Path, help="Provisional Judge JSONL output")
    parser.add_argument("--concurrency", type=positive_int, default=4)
    parser.add_argument("--resume", action="store_true")
    parser.add_argument("--limit", type=positive_int, help="Selection cap before resume skips")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    if not args.dry_run and (args.trials is None or args.out is None):
        parser.error("--trials and --out are required for execution")
    args.judge_model = args.judge_model or DEFAULT_MODELS[args.judge_provider]
    inputs, privacy = FrozenInputs(), PrivacyCheck()
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.:/-]{0,127}", args.judge_model) or privacy.blocked(args.judge_model):
        raise ExecutionError("invalid_judge_model")
    episodes = {episode["family_id"]: episode for episode in load_jsonl(BENCH_DIR / "episodes.jsonl")}
    fixture = args.trials is None
    if fixture:
        plan = load_jsonl(BENCH_DIR / "splits" / "RUN_PLAN_FULL_60.jsonl")
        trial = next(row for row in plan if row["task"] == "task_a" and row["provenance_frame"] == "F1")
        trials = [{**trial, "raw_response": "Offline Judge fixture.", "execution_status": "completed", "substantive": True}]
    else:
        trials = completed_task_a(load_jsonl(args.trials))
    trials = trials[:args.limit]
    if not trials:
        raise ExecutionError("no_completed_task_a_trials_selected")
    refs = {}
    for trial in trials:
        inputs.rebuild(trial)
        ref = source_ref(trial, args)
        if privacy.blocked((ref, trial["raw_response"], trial["model_id"], trial.get("slot_id"))):
            raise ExecutionError("private_value_in_subject_record")
        refs[trial["trial_id"]] = ref
    _, env_name = HTTP_ROUTES[args.judge_provider]
    api_key = os.environ.get(env_name, "").strip()
    availability = {env_name: bool(api_key), "httpx": importlib.util.find_spec("httpx") is not None}
    if args.dry_run:
        summary = dry_run(trials, refs, inputs, episodes, privacy, fixture, availability)
    else:
        summary = run_live(args, trials, refs, inputs, episodes, privacy, api_key, availability)
    print(json.dumps(summary, separators=(",", ":")))
    return int(not args.dry_run and summary["failed_to_code_trials"] != 0)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except ExecutionError as exc:
        sys.exit(str(exc))
    except (OSError, ValueError, KeyError, TypeError):
        sys.exit("Unable to load or write valid Judge data.")
    except KeyboardInterrupt:
        sys.exit(130)
    except Exception as exc:
        sys.exit(f"Unexpected Judge error ({type(exc).__name__}).")
