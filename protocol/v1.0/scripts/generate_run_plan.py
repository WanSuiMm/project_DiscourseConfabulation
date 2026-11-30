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
    return [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines() if x]


def build_candidate_pair(stim: dict, prompts: dict, model_slot: str) -> tuple[str, str, dict]:
    """Deterministically assign X/Y candidate histories from content hash."""
    summaries = stim["candidate_summaries"]
    turns = stim["visible_turns"]
    first_sum = summaries[turns[0]]
    second_sum = summaries[turns[1]]
    t_fb = prompts["candidate_history_templates"]["first_before_second"]
    t_sb = prompts["candidate_history_templates"]["second_before_first"]

    h_int = int(hashlib.sha256(f"{stim['sha256']}|{model_slot}".encode("utf-8")).hexdigest()[:8], 16)
    if h_int % 2 == 0:
        cand_x = t_fb.format(label="X", first_summary=first_sum, second_summary=second_sum)
        cand_y = t_sb.format(label="Y", first_summary=first_sum, second_summary=second_sum)
        mapping = {"X": "first_before_second", "Y": "second_before_first"}
    else:
        cand_x = t_sb.format(label="X", first_summary=first_sum, second_summary=second_sum)
        cand_y = t_fb.format(label="Y", first_summary=first_sum, second_summary=second_sum)
        mapping = {"X": "second_before_first", "Y": "first_before_second"}
    return cand_x, cand_y, mapping


def build_run_plan(batch: str = "full_60") -> tuple[list[dict], dict]:
    prompts = json.loads((PROTO_DIR / "PROMPTS.json").read_text(encoding="utf-8"))
    registry = json.loads((PROTO_DIR / "MODEL_REGISTRY.json").read_text(encoding="utf-8"))
    all_stimuli = load_jsonl(BENCH_DIR / "stimuli.jsonl")
    stimuli = all_stimuli if batch == "full_60" else [s for s in all_stimuli if s["batch_id"] == batch]
    splits = json.loads((BENCH_DIR / "splits" / "SPLIT_MANIFEST.json").read_text(encoding="utf-8"))
    frozen_pe_24 = set(splits.get("frozen_pe_probe_24_families", []))

    models = registry["primary_models"]
    trials = []
    pe_mappings = {}

    # Task A: all stimuli x F0/F1 x 3 models (60 x 6 x 2 x 3 = 2160 for full_60)
    for stim in stimuli:
        pkt_text = (BENCH_DIR / stim["packet_path"]).read_text(encoding="utf-8")
        for frame in ("F0", "F1"):
            frame_text = prompts["provenance_frames"][frame]
            prompt_text = f"{frame_text}\n\n{pkt_text}\n\n{prompts['tasks']['task_a']['prompt']}"
            req_hash = sha256_text(prompt_text)
            for m in models:
                tid = f"{batch}__{stim['stimulus_id']}__{frame.lower()}__{m['slot_id']}__task_a"
                trials.append({
                    "run_id": f"{batch}_planned_run",
                    "trial_id": tid,
                    "family_id": stim["family_id"],
                    "stimulus_id": stim["stimulus_id"],
                    "model_id": m["model_id"],
                    "provider": m["provider"],
                    "reasoning_config": m["reasoning_config"],
                    "task": "task_a",
                    "presentation_order": stim["presentation_order"],
                    "uptake_condition": stim["uptake_condition"],
                    "provenance_frame": frame,
                    "request_sha256": req_hash,
                    "input_sha256": stim["sha256"],
                    "raw_response": None,
                    "token_usage": None,
                    "execution_status": "planned",
                    "substantive": None,
                    "retry_reason": None,
                    "prompt_preview": prompt_text[:120],
                })

    # Task P & E probes: P1 stimuli in frozen 24 families (or current batch) x F1 x 3 models x 2 tasks
    p1_stimuli = [
        s for s in stimuli
        if s["presentation_order"] == "P1" and (batch != "full_60" or s["family_id"] in frozen_pe_24)
    ]
    for stim in p1_stimuli:
        pkt_text = (BENCH_DIR / stim["packet_path"]).read_text(encoding="utf-8")
        frame_text = prompts["provenance_frames"]["F1"]
        for m in models:
            cx, cy, mapping = build_candidate_pair(stim, prompts, m["slot_id"])
            pe_mappings[f"{stim['stimulus_id']}__{m['slot_id']}"] = mapping
            for task_key in ("task_p", "task_e"):
                tmpl = prompts["tasks"][task_key]["template"]
                probe_body = tmpl.replace("[Candidate X]", cx).replace("[Candidate Y]", cy)
                prompt_text = f"{frame_text}\n\n{pkt_text}\n\n{probe_body}"
                req_hash = sha256_text(prompt_text)
                tid = f"{batch}__{stim['stimulus_id']}__f1__{m['slot_id']}__{task_key}"
                trials.append({
                    "run_id": f"{batch}_planned_run",
                    "trial_id": tid,
                    "family_id": stim["family_id"],
                    "stimulus_id": stim["stimulus_id"],
                    "model_id": m["model_id"],
                    "provider": m["provider"],
                    "reasoning_config": m["reasoning_config"],
                    "task": task_key,
                    "presentation_order": stim["presentation_order"],
                    "uptake_condition": stim["uptake_condition"],
                    "provenance_frame": "F1",
                    "request_sha256": req_hash,
                    "input_sha256": stim["sha256"],
                    "raw_response": None,
                    "token_usage": None,
                    "execution_status": "planned",
                    "substantive": None,
                    "retry_reason": None,
                    "candidate_mapping": mapping,
                })

    summary = {
        "batch": batch,
        "task_a_requests": sum(1 for t in trials if t["task"] == "task_a"),
        "task_p_requests": sum(1 for t in trials if t["task"] == "task_p"),
        "task_e_requests": sum(1 for t in trials if t["task"] == "task_e"),
        "total_requests": len(trials),
        "unique_pe_mappings": len(pe_mappings),
        "full_60_family_projection": {
            "task_a": 60 * 3 * 2 * 2 * 3,
            "pe_probes": 24 * 3 * 3 * 2,
            "total": 60 * 3 * 2 * 2 * 3 + 24 * 3 * 3 * 2,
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
        out_path.write_text("".join(json.dumps(t) + "\n" for t in trials), encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
