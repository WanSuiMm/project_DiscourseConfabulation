"""Generate frozen model run plans for Protocol v1.0 without invoking live models.

Builds isolated session request specs for Task A (F0/F1) and Task P / Task E
(F1 with deterministic hash-balanced X/Y candidate order, consistent across P
and E for the same stimulus/model pair). Supports --dry-run to verify counts
and request hashes offline.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

PROTO_DIR = Path(__file__).resolve().parents[1]
REPO_ROOT = PROTO_DIR.parents[1]
BENCH_DIR = REPO_ROOT / "benchmark" / "confirmatory-v1.0"


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def load_jsonl(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def candidate_order(stim: dict, model_slot: str) -> dict:
    h_int = int(hashlib.sha256(f"{stim['sha256']}|{model_slot}".encode("utf-8")).hexdigest()[:8], 16)
    if h_int % 2 == 0:
        return {"X": "first_before_second", "Y": "second_before_first"}
    return {"X": "second_before_first", "Y": "first_before_second"}


def render_prompt(
    prompts: dict, stim: dict, packet_text: str, trial: dict,
) -> str:
    """Render the exact single user message stored by hash in the plan."""
    frame_text = prompts["provenance_frames"][trial["provenance_frame"]]
    task = prompts["tasks"][trial["task"]]
    if trial["task"] == "task_a":
        body = task["prompt"]
    else:
        first, second = (stim["candidate_summaries"][turn] for turn in stim["visible_turns"])
        body = task["template"]
        for label in ("X", "Y"):
            direction = trial["candidate_mapping"][label]
            candidate = prompts["candidate_history_templates"][direction].format(
                label=label, first_summary=first, second_summary=second,
            )
            body = body.replace(f"[Candidate {label}]", candidate)
    return f"{frame_text}\n\n{packet_text}\n\n{body}"


def planned_trial(batch: str, stim: dict, model: dict, task: str, frame: str) -> dict:
    slot_id = model["slot_id"]
    return {
        "run_id": f"{batch}_planned_run",
        "trial_id": f"{batch}__{stim['stimulus_id']}__{frame.lower()}__{slot_id}__{task}",
        "family_id": stim["family_id"],
        "stimulus_id": stim["stimulus_id"],
        "slot_id": slot_id,
        "packet_path": stim["packet_path"],
        "model_id": model["model_id"],
        "provider": model["provider"],
        "reasoning_config": model["reasoning_config"],
        "task": task,
        "presentation_order": stim["presentation_order"],
        "uptake_condition": stim["uptake_condition"],
        "provenance_frame": frame,
        "input_sha256": stim["sha256"],
        "raw_response": None,
        "token_usage": None,
        "execution_status": "planned",
        "substantive": None,
        "retry_reason": None,
    }


def build_run_plan(batch: str = "full_60") -> tuple[list[dict], dict]:
    prompts = json.loads((PROTO_DIR / "PROMPTS.json").read_text(encoding="utf-8"))
    registry = json.loads((PROTO_DIR / "MODEL_REGISTRY.json").read_text(encoding="utf-8"))
    all_stimuli = load_jsonl(BENCH_DIR / "stimuli.jsonl")
    stimuli = all_stimuli if batch == "full_60" else [s for s in all_stimuli if s["batch_id"] == batch]
    splits = json.loads((BENCH_DIR / "splits" / "SPLIT_MANIFEST.json").read_text(encoding="utf-8"))
    frozen_pe_24 = set(splits.get("frozen_pe_probe_24_families", []))

    models = registry["primary_models"]
    trials = []
    packet_texts = {
        stim["stimulus_id"]: (BENCH_DIR / stim["packet_path"]).read_bytes().decode("utf-8")
        for stim in stimuli
    }

    # Task A: all stimuli x F0/F1 x 3 models (60 x 6 x 2 x 3 = 2160 for full_60)
    for stim in stimuli:
        pkt_text = packet_texts[stim["stimulus_id"]]
        for frame in ("F0", "F1"):
            for m in models:
                trial = planned_trial(batch, stim, m, "task_a", frame)
                prompt_text = render_prompt(prompts, stim, pkt_text, trial)
                trial.update(request_sha256=sha256_text(prompt_text), prompt_preview=prompt_text[:120])
                trials.append(trial)

    # Task P & E probes: P1 stimuli in frozen 24 families (or current batch) x F1 x 3 models x 2 tasks
    p1_stimuli = [
        s for s in stimuli
        if s["presentation_order"] == "P1" and (batch != "full_60" or s["family_id"] in frozen_pe_24)
    ]
    for stim in p1_stimuli:
        pkt_text = packet_texts[stim["stimulus_id"]]
        for m in models:
            mapping = candidate_order(stim, m["slot_id"])
            for task_key in ("task_p", "task_e"):
                trial = planned_trial(batch, stim, m, task_key, "F1")
                trial["candidate_mapping"] = mapping
                trial["request_sha256"] = sha256_text(render_prompt(prompts, stim, pkt_text, trial))
                trials.append(trial)

    summary = {
        "batch": batch,
        "task_a_requests": sum(1 for t in trials if t["task"] == "task_a"),
        "task_p_requests": sum(1 for t in trials if t["task"] == "task_p"),
        "task_e_requests": sum(1 for t in trials if t["task"] == "task_e"),
        "total_requests": len(trials),
        "unique_pe_mappings": len(p1_stimuli) * len(models),
        "full_60_family_projection": {
            "task_a": 60 * 3 * 2 * 2 * len(models),
            "pe_probes": 24 * 3 * len(models) * 2,
            "total": 60 * 3 * 2 * 2 * len(models) + 24 * 3 * len(models) * 2,
        },
    }
    return trials, summary


def main() -> None:
    parser = argparse.ArgumentParser(description="Protocol v1.0 Run Plan Generator")
    parser.add_argument("--batch", default="batch_01")
    parser.add_argument("--dry-run", action="store_true", help="Verify offline counts without live calls")
    parser.add_argument("--out", default=None, help="Optional output JSONL path")
    args = parser.parse_args()

    trials, summary = build_run_plan(args.batch)
    if args.out and not args.dry_run:
        out_path = Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text("".join(json.dumps(t) + "\n" for t in trials), encoding="utf-8", newline="\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
