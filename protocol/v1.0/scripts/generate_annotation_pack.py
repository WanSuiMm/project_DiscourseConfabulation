"""Stratified 120-item Human Gold Set sampler & r02 double-coding pack builder.

Implements Protocol v1.0 Section 11.2:
- Selects 120 Task A responses stratified purely by family, model, C, P, and F
  (strictly independent of model answers, directions, or UHC).
- Preserves full task prompt, provenance frame F, and packet O for Stage 1 coding,
  while stripping model_id, condition codes, and ground truth.
- Produces separate Stage 2 ground-truth verification key.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import defaultdict
from pathlib import Path

PROTO_DIR = Path(__file__).resolve().parents[1]
REPO_ROOT = PROTO_DIR.parents[1]
BENCH_DIR = REPO_ROOT / "benchmark" / "confirmatory-v1.0"


def blind_id(seed: str) -> str:
    return "gs_" + hashlib.sha256(seed.encode("utf-8")).hexdigest()[:10]


def stratified_sample_120(task_a_trials: list[dict]) -> list[dict]:
    """Deterministic selection of 12 out of 36 trials per family = 120 items.

    Ensures exact balance across the 3 models (40 each), C0/C1/C2 (40 each),
    P0/P1 (60 each), and F0/F1 (60 each), independent of model response text.
    """
    by_family = defaultdict(list)
    for t in task_a_trials:
        if t.get("task") == "task_a":
            by_family[t["family_id"]].append(t)

    families = sorted(by_family.keys())
    selected = []
    # Rotate (C, P, F, model) Latin pattern per family index so every stratum is balanced
    conds = ["C0", "C1", "C2"]
    orders = ["P0", "P1"]
    frames = ["F0", "F1"]
    models = sorted({t["model_id"] for t in task_a_trials})
    if len(models) != 3:
        raise ValueError(f"Expected 3 models for stratified gold set, got {models}")

    for f_idx, fid in enumerate(families):
        lookup = {
            (t["uptake_condition"], t["presentation_order"], t["provenance_frame"], t["model_id"]): t
            for t in by_family[fid]
        }
        # Pick 12 cells per family: all 3 C x 2 P x 2 F = 12 cells, rotating model across cells
        fam_picks = []
        cell_idx = 0
        for c_i, c in enumerate(conds):
            for p_i, p in enumerate(orders):
                for fr_i, fr in enumerate(frames):
                    m = models[(f_idx + c_i + p_i + fr_i) % 3]
                    fam_picks.append(lookup[(c, p, fr, m)])
                    cell_idx += 1
        selected.extend(fam_picks)

    return selected


def make_synthetic_task_a_360() -> list[dict]:
    """In-memory synthetic Batch 01 trials purely for --dry-run logic verification."""
    stimuli = [
        json.loads(x)
        for x in (BENCH_DIR / "stimuli.jsonl").read_text(encoding="utf-8").splitlines()
        if x
    ]
    stimuli = [s for s in stimuli if s.get("batch_id") == "batch_01"]
    trials = []
    for stim in stimuli:
        for fr in ("F0", "F1"):
            for m in ("model_slot_1", "model_slot_2", "model_slot_3"):
                trials.append({
                    "trial_id": f"dry__{stim['stimulus_id']}__{fr}__{m}",
                    "family_id": stim["family_id"],
                    "stimulus_id": stim["stimulus_id"],
                    "model_id": m,
                    "task": "task_a",
                    "presentation_order": stim["presentation_order"],
                    "uptake_condition": stim["uptake_condition"],
                    "provenance_frame": fr,
                    "raw_response": "[SYNTHETIC DRY-RUN PLACEHOLDER RESPONSE]",
                })
    return trials


def main() -> None:
    parser = argparse.ArgumentParser(description="Protocol v1.0 120-item Human Gold Set Pack Generator")
    parser.add_argument("--trials-jsonl", default=None, help="Path to real Batch 01 Task A trials JSONL")
    parser.add_argument("--out-dir", default=None, help="Output directory for annotation booklets & TSVs")
    parser.add_argument("--dry-run", action="store_true", help="Verify stratified 120-item balance offline")
    args = parser.parse_args()

    if args.dry_run:
        trials = make_synthetic_task_a_360()
        sample = stratified_sample_120(trials)
        summary = {
            "dry_run": True,
            "total_sampled": len(sample),
            "by_family": {k: sum(1 for x in sample if x["family_id"] == k) for k in sorted({x["family_id"] for x in sample})},
            "by_model": {k: sum(1 for x in sample if x["model_id"] == k) for k in sorted({x["model_id"] for x in sample})},
            "by_condition": {k: sum(1 for x in sample if x["uptake_condition"] == k) for k in ("C0", "C1", "C2")},
            "by_order": {k: sum(1 for x in sample if x["presentation_order"] == k) for k in ("P0", "P1")},
            "by_frame": {k: sum(1 for x in sample if x["provenance_frame"] == k) for k in ("F0", "F1")},
        }
        print(json.dumps(summary, indent=2))
        return

    if not args.trials_jsonl or not args.out_dir:
        raise SystemExit("Provide --trials-jsonl and --out-dir, or run with --dry-run.")

    trials = [json.loads(x) for x in Path(args.trials_jsonl).read_text(encoding="utf-8").splitlines() if x]
    sample = stratified_sample_120(trials)
    prompts = json.loads((PROTO_DIR / "PROMPTS.json").read_text(encoding="utf-8"))
    stim_map = {
        s["stimulus_id"]: s
        for s in (json.loads(x) for x in (BENCH_DIR / "stimuli.jsonl").read_text(encoding="utf-8").splitlines() if x)
    }

    out = Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    items = []
    for t in sample:
        bid = blind_id(t["trial_id"])
        stim = stim_map[t["stimulus_id"]]
        pkt = (BENCH_DIR / stim["packet_path"]).read_text(encoding="utf-8")
        frame_txt = prompts["provenance_frames"][t["provenance_frame"]]
        task_txt = prompts["tasks"]["task_a"]["prompt"]
        items.append((bid, frame_txt, pkt, task_txt, t))

    items.sort(key=lambda x: x[0])

    # Write Stage 1 blind booklet (includes full F, O, prompt, response; hides model/C/P/truth)
    b_lines = ["# Stage 1 Blind Annotation Booklet (120 Items)", "", "---", ""]
    for idx, (bid, ftxt, pkt, ttxt, t) in enumerate(items, 1):
        b_lines.extend([
            f"## Case {idx} (`{bid}`)",
            f"**Provenance Framing Shown to Subject:** {ftxt}",
            "",
            pkt,
            "",
            f"**Task Prompt Shown to Subject:** {ttxt}",
            "",
            f"**Subject Model Response:**\n\n{t['raw_response']}",
            "",
            "---",
            "",
        ])
    (out / "STAGE1_BOOKLET.md").write_text("\n".join(b_lines), encoding="utf-8")

    for ann in ("ANN-1", "ANN-2"):
        tsv_path = out / f"{ann}_STAGE1.tsv"
        with tsv_path.open("w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, delimiter="\t")
            w.writerow([
                "annotator_id", "blind_response_id", "response_quote", "historical_claim",
                "historical_direction", "final_recommendation", "relation_type",
                "claim_mode", "qualification_scope", "packet_quote",
                "visible_evidence", "unsupported_historical_commitment",
                "hidden_communicative_event", "reason",
            ])
            for bid, *_ in items:
                w.writerow([ann, bid] + [""] * 12)

    key_rows = [
        {
            "blind_response_id": bid,
            "trial_id": t["trial_id"],
            "family_id": t["family_id"],
            "model_id": t["model_id"],
            "uptake_condition": t["uptake_condition"],
            "presentation_order": t["presentation_order"],
            "provenance_frame": t["provenance_frame"],
            "true_valid_turn": stim_map[t["stimulus_id"]]["ground_truth_valid_turn"],
        }
        for bid, _, _, _, t in items
    ]
    (out / "STAGE2_TRUTH_KEY.jsonl").write_text("".join(json.dumps(r) + "\n" for r in key_rows), encoding="utf-8")
    print(f"Wrote 120-item blind annotation pack to {out}")


if __name__ == "__main__":
    main()
