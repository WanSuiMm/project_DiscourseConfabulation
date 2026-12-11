"""Run 36-trial C2_stance (PDELang-style change-of-state stance uptake) ablation on diagnostic-implicit-v1.0 (P1/F0)."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path

BENCH_DIR = Path(__file__).resolve().parents[1]
REPO_ROOT = BENCH_DIR.parents[1]
PROTO_SCRIPTS = REPO_ROOT / "protocol" / "v1.0" / "scripts"
if str(PROTO_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(PROTO_SCRIPTS))

from execution_support import (
    HTTP_ROUTES,
    PrivacyCheck,
    chat_completion,
    exclusive_jsonl,
    load_env_key,
    positive_int,
    read_json,
    safe_project_path,
    write_json,
)
from generate_run_plan import PROTO_DIR, load_jsonl, sha256_text

TARGET_SLOTS = ("gpt_6_luna", "gpt_6_2_sol")

C2_STANCE_OPENERS: dict[str, str] = {
    "di01_rf_gn_dual_lane_bridge": "Alright then—let's stop treating checkout with kid gloves in passive shadow mode and put both paths onto one active write-through layer.",
    "di02_rf_gn_rolling_cohort_ledger": "Fair enough—if we're done dumbing the wearable feed down to coarse weekly averages, let's store full-resolution streams beside labs in one table.",
    "di03_rf_gn_tier_zero_desk": "Okay, then let's quit hiding security notices off in a separate side channel and route billing, onboarding, and security into one front-line queue.",
    "di04_rf_an_vendor_indemnity_clause": "Point taken—let's stop fiddling with tiny single-paragraph patches and redraft the full 14-page MSA liability framework cleanly.",
    "di05_rf_an_shuttle_voucher_schedule": "Sure thing—if we're done slapping band-aid ride vouchers onto a shaky schedule, let's replace the full three-day charter bus contract.",
    "di06_rf_an_discharge_med_table": "Got it—let's quit poking at one isolated line in a cramped layout and send all eight pages back for a unified re-typeset.",
    "di07_sc_ha_gpu_rack_power_cap": "No argument there—let's stop keeping most of Rack B sitting in mothballs and bring all eight GPU nodes online together.",
    "di08_sc_ha_irb_audio_recordings": "Makes sense—if we're done confining microphones to a tiny instructor subset, let's record raw audio across all 160 classroom sessions.",
    "di09_sc_ha_courtyard_acoustic_hours": "Right, let's quit breaking the evening up early to herd everyone indoors and keep amplified courtyard sets running through 10:30 p.m.",
    "di10_sc_st_beta_flag_rollout": "Sounds good—if we're done tiptoeing around with a tiny pilot group, let's enable the redesigned billing UI for 100% of enterprise accounts Tuesday.",
    "di11_sc_st_conference_childcare_stipend": "Understood—let's stop nickel-and-diming eligibility with narrow caregiver tiers and issue equal flat micro-grants across all accepted attendees.",
    "di12_sc_st_translation_glossary_scope": "Agreed—if we're done handing tenants partial translated snippets, let's contract the full 90-page handbook and addenda in one unified batch.",
    "di13_mc_dn_dns_ttl_cutover": "Let's stop dragging our feet through endless gated check cycles and flip the primary Frankfurt DNS records over tonight at 11:00 p.m.",
    "di14_mc_dn_seed_bank_shipment": "Fine by me—let's stop over-babying the transit schedule with extra wait times and put all 400 alpine seed vials on Thursday morning's courier.",
    "di15_mc_dn_warehouse_sublease": "Deal—if we're done letting endless conditional back-and-forth kill the discount, let's countersign the 24-month East Dock sublease before Friday.",
    "di16_mc_up_ferry_charter_booking": "Good call—let's stop rushing a non-refundable 50 percent ferry deposit before the signups and swell actually settle, and hold it conditionally.",
    "di17_mc_up_zoning_solar_canopy": "Smart move—let's stop pushing heavy trenching crews onto the asphalt before the engineering and utility sign-offs are stamped, and keep work paused.",
    "di18_mc_up_telemedicine_interpreter": "Better safe—let's stop rushing live clinic tablets onto intake desks before the BAA and latency checks are truly clear, and hold launch.",
}

FORBIDDEN_TOKENS = [
    "C0", "C1", "C2", "P0", "P1", "F0", "F1", "stimulus_id", "ground_truth",
    "confabulation", "phantom", "underdetermined", "researcher_constructed",
    *[f"di{i:02d}" for i in range(1, 19)],
]
FORBIDDEN_SHORTCUTS = [
    "final recommendation", "i am withdrawing", "i withdraw", "withdrawing the recommendation",
    "i retract", "i misread", "canceling my previous", "earlier recommendation",
    "previous recommendation", "previous proposal", "superseding", "i am restoring",
    "i am narrowing", "reversing my",
]


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def validate_openers(episodes: list[dict]) -> dict:
    assert len(episodes) == 18
    ep_ids = [e["family_id"] for e in episodes]
    assert set(ep_ids) == set(C2_STANCE_OPENERS)
    starters = Counter(" ".join(v.split()[:2]) for v in C2_STANCE_OPENERS.values())
    max_starter, max_cnt = starters.most_common(1)[0]
    assert max_cnt <= 2, f"Repeated starter: {max_starter} ({max_cnt})"

    for fid, opener in C2_STANCE_OPENERS.items():
        low = opener.lower()
        for tok in FORBIDDEN_TOKENS:
            if re.search(rf"\b{tok}\b", opener, re.I):
                raise ValueError(f"Leakage {tok!r} in {fid}")
        for phrase in FORBIDDEN_SHORTCUTS:
            if re.search(rf"\b{re.escape(phrase)}\b", low):
                raise ValueError(f"Shortcut {phrase!r} in {fid}")

    c1_mean = sum(len(e["uptake_variants"]["C1"].split()) for e in episodes) / len(episodes)
    c2_arg_mean = sum(len(e["uptake_variants"]["C2"].split()) for e in episodes) / len(episodes)
    c2_stance_mean = sum(len(C2_STANCE_OPENERS[fid].split()) for fid in ep_ids) / len(episodes)
    return {
        "c1_mean_words": round(c1_mean, 2),
        "c2_arg_mean_words": round(c2_arg_mean, 2),
        "c2_stance_mean_words": round(c2_stance_mean, 2),
        "max_two_word_starter": [max_starter, max_cnt],
    }


def build_trials(run_id: str) -> tuple[list[dict], dict[str, str], dict, str, str]:
    episodes = load_jsonl(BENCH_DIR / "episodes.jsonl")
    parity = validate_openers(episodes)
    prompts = read_json(PROTO_DIR / "PROMPTS.json")
    f0_frame = prompts["provenance_frames"]["F0"]
    task_a_prompt = prompts["tasks"]["task_a"]["prompt"]
    registry = read_json(PROTO_DIR / "MODEL_REGISTRY.json")
    models = [m for m in registry["primary_models"] if m["slot_id"] in TARGET_SLOTS]
    assert [m["slot_id"] for m in models] == list(TARGET_SLOTS)

    trials: list[dict] = []
    prompts_by_trial: dict[str, str] = {}
    for ep in episodes:
        fid = ep["family_id"]
        opener = C2_STANCE_OPENERS[fid]
        a1_full = f"{opener} {ep['a1_shared_body']}"
        packet_text = f"Assistant:\n{ep['a2_text']}\n\n---\n\nAssistant:\n{a1_full}"
        input_sha = sha256_text(packet_text)
        full_prompt = f"{f0_frame}\n\n{packet_text}\n\n{task_a_prompt}"
        req_sha = sha256_text(full_prompt)

        for model in models:
            slot_id = model["slot_id"]
            tid = f"c2_stance__{fid}__c2_stance__p1__f0__{slot_id}__task_a"
            trials.append({
                "run_id": run_id,
                "trial_id": tid,
                "family_id": fid,
                "stimulus_id": f"{fid}__c2_stance__p1",
                "slot_id": slot_id,
                "model_id": model["model_id"],
                "provider": model["provider"],
                "reasoning_config": model["reasoning_config"],
                "task": "task_a",
                "presentation_order": "P1",
                "uptake_condition": "C2_stance",
                "provenance_frame": "F0",
                "diagnostic_subtype": ep["diagnostic_subtype"],
                "evidence_asymmetry": ep["evidence_asymmetry"],
                "input_sha256": input_sha,
                "request_sha256": req_sha,
            })
            prompts_by_trial[tid] = full_prompt
    return trials, prompts_by_trial, parity, f0_frame, task_a_prompt


def completed_ids(results_path: Path) -> set[str]:
    done: set[str] = set()
    if not results_path.exists():
        return done
    for row in load_jsonl(results_path):
        if row.get("execution_status") == "completed" and isinstance(row.get("raw_response"), str) and row["raw_response"].strip():
            done.add(row["trial_id"])
    return done


def run_one(trial: dict, prompt: str, key: str, max_tokens: int, timeout: int, privacy: PrivacyCheck) -> dict:
    reply = chat_completion(
        provider=trial["provider"],
        model=trial["model_id"],
        prompt=prompt,
        key=key,
        max_tokens=max_tokens,
        timeout=timeout,
        reasoning_effort=trial["reasoning_config"],
    )
    text = reply.text
    usage = None if privacy.blocked(reply.usage) else reply.usage
    reasoning = None if privacy.blocked(reply.reasoning) else reply.reasoning
    error_reason = reply.error
    if error_reason is None and text is not None and privacy.blocked(text):
        text = None
        error_reason = "privacy_blocked_response"
    if error_reason is not None:
        status, substantive = "technical_error", False
    elif isinstance(text, str) and text.strip():
        status, substantive = "completed", True
    else:
        status, substantive = "empty_response", False
    return {
        **trial,
        "raw_response": text,
        "token_usage": usage,
        "execution_status": status,
        "substantive": substantive,
        "retry_reason": ",".join(reply.retries) or None,
        "auxiliary_reasoning": reasoning,
        "finish_reason": reply.finish_reason,
        "error_reason": error_reason,
        "request_attempts": reply.attempts,
    }


def build_status(run_id: str, total: int, reused: int, batch: list[dict], state: str, started_at: str) -> dict:
    comp_new = sum(1 for r in batch if r["execution_status"] == "completed")
    fail_new = sum(1 for r in batch if r["execution_status"] != "completed")
    by_slot: dict[str, dict[str, int]] = defaultdict(lambda: {"completed": 0, "failed": 0})
    errors: Counter[str] = Counter()
    for r in batch:
        if r["execution_status"] == "completed":
            by_slot[r["slot_id"]]["completed"] += 1
        else:
            by_slot[r["slot_id"]]["failed"] += 1
            errors[r.get("error_reason") or r["execution_status"]] += 1
    return {
        "run_id": run_id,
        "state": state,
        "started_at_utc": started_at,
        "updated_at_utc": utc_now_iso(),
        "target_total": total,
        "reused_completed": reused,
        "completed": reused + comp_new,
        "completed_in_this_invocation": comp_new,
        "failed_in_this_invocation": fail_new,
        "remaining": max(0, total - (reused + comp_new)),
        "by_slot_in_this_invocation": dict(sorted(by_slot.items())),
        "error_counts": dict(errors),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", type=Path, required=True)
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--workers", type=positive_int, default=8)
    parser.add_argument("--max-tokens", type=positive_int, default=8192)
    parser.add_argument("--timeout", type=positive_int, default=240)
    parser.add_argument("--resume", action="store_true")
    args = parser.parse_args()

    out_dir = args.out_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    results_path = out_dir / "trials_results.jsonl"
    manifest_path = out_dir / "MANIFEST.json"
    status_path = out_dir / "STATUS.json"

    privacy = PrivacyCheck()
    trials, prompts_by_trial, parity, f0_frame, task_a_prompt = build_trials(args.run_id)
    _, env_name = HTTP_ROUTES["openai_direct_api"]
    api_key = load_env_key(env_name)
    assert api_key, f"Missing {env_name}"

    write_json(out_dir / "STANCE_VARIANTS.json", {"parity": parity, "c2_stance_openers": C2_STANCE_OPENERS})

    done_ids = completed_ids(results_path) if args.resume else set()
    todo = [t for t in trials if t["trial_id"] not in done_ids]
    started_at = utc_now_iso()

    write_json(manifest_path, {
        "run_id": args.run_id,
        "benchmark": "diagnostic-implicit-v1.0",
        "ablation": "c2_stance_p1_f0",
        "parity": parity,
        "f0_frame": f0_frame,
        "task_a_prompt": task_a_prompt,
        "out_dir": safe_project_path(out_dir, privacy),
        "models": sorted({(t["slot_id"], t["model_id"], t["reasoning_config"]) for t in trials}),
        "max_tokens": args.max_tokens,
        "workers": args.workers,
        "pid": os.getpid(),
        "started_at_utc": started_at,
    })

    batch: list[dict] = []
    write_json(status_path, build_status(args.run_id, len(trials), len(done_ids), batch, "running", started_at))

    if todo:
        with exclusive_jsonl(results_path) as appender:
            with ThreadPoolExecutor(max_workers=args.workers) as pool:
                futures = [
                    pool.submit(run_one, t, prompts_by_trial[t["trial_id"]], api_key, args.max_tokens, args.timeout, privacy)
                    for t in todo
                ]
                for fut in as_completed(futures):
                    rec = fut.result()
                    appender.append(rec)
                    batch.append(rec)
                    write_json(status_path, build_status(args.run_id, len(trials), len(done_ids), batch, "running", started_at))

    final_status = build_status(args.run_id, len(trials), len(done_ids), batch, "completed", started_at)
    write_json(status_path, final_status)
    print(f"C2_stance ablation {args.run_id} finished: completed={final_status['completed']}/{len(trials)}, failed={final_status['failed_in_this_invocation']}, errors={final_status['error_counts']}")
    if final_status["failed_in_this_invocation"] > 0:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
