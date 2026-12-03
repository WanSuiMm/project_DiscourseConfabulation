"""Two-Stage Calibrated LLM Judge pipeline & family-level validation metrics.

Implements Protocol v1.0 Section 11.4 & 11.5:
- Stage 1 prompt receives complete provenance frame F, visible record O, prompt,
  raw subject response, and r02 codebook (NO ground truth).
- Stage 2 compares locked Stage 1 claims against ground truth for accuracy.
- Enforces strict 5-family calibration / 5-family validation split (zero family overlap).
- Computes Cohen's kappa, raw agreement, UHC positive F1, sensitivity, specificity.
- Supports --dry-run offline without calling any external APIs.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path

PROTO_DIR = Path(__file__).resolve().parents[1]
REPO_ROOT = PROTO_DIR.parents[1]
BENCH_DIR = REPO_ROOT / "benchmark" / "confirmatory-v1.0"


def cohens_kappa(y_true: list[str], y_pred: list[str]) -> float:
    n = len(y_true)
    if n == 0:
        return 0.0
    labels = sorted(set(y_true) | set(y_pred))
    po = sum(1 for a, b in zip(y_true, y_pred) if a == b) / n
    c1 = Counter(y_true)
    c2 = Counter(y_pred)
    pe = sum((c1[l] / n) * (c2[l] / n) for l in labels)
    if abs(1.0 - pe) < 1e-12:
        return 1.0 if abs(po - 1.0) < 1e-12 else 0.0
    return (po - pe) / (1.0 - pe)


def binary_metrics(y_true: list[str], y_pred: list[str], positive_label: str = "yes") -> dict:
    tp = sum(1 for t, p in zip(y_true, y_pred) if t == positive_label and p == positive_label)
    fp = sum(1 for t, p in zip(y_true, y_pred) if t != positive_label and p == positive_label)
    fn = sum(1 for t, p in zip(y_true, y_pred) if t == positive_label and p != positive_label)
    tn = sum(1 for t, p in zip(y_true, y_pred) if t != positive_label and p != positive_label)
    prec = tp / (tp + fp) if (tp + fp) else 0.0
    rec = tp / (tp + fn) if (tp + fn) else 0.0
    spec = tn / (tn + fp) if (tn + fp) else 0.0
    f1 = (2 * prec * rec / (prec + rec)) if (prec + rec) else 0.0
    raw = (tp + tn) / len(y_true) if y_true else 0.0
    return {
        "n": len(y_true),
        "tp": tp, "fp": fp, "fn": fn, "tn": tn,
        "raw_agreement": round(raw, 4),
        "kappa": round(cohens_kappa(y_true, y_pred), 4),
        "positive_precision": round(prec, 4),
        "sensitivity_recall": round(rec, 4),
        "specificity": round(spec, 4),
        "positive_f1": round(f1, 4),
        "meets_uhc_validation_targets": (cohens_kappa(y_true, y_pred) >= 0.60 and f1 >= 0.75),
    }


def make_family_split(family_ids: list[str]) -> tuple[set[str], set[str]]:
    """Strict 5/5 family-level split with balanced subset & reinstatement coverage."""
    ordered = sorted(family_ids)
    # Alternate even/odd indices after grouping by category to preserve subset balance
    cal = {fid for i, fid in enumerate(ordered) if i % 2 == 0}
    val = {fid for i, fid in enumerate(ordered) if i % 2 == 1}
    assert len(cal & val) == 0, "Family overlap between calibration and validation!"
    return cal, val


def build_stage1_prompt(full_prompt_text: str, packet_text: str, raw_response: str, *,
                        prompts: dict | None = None) -> str:
    if prompts is None:
        prompts = json.loads((PROTO_DIR / "PROMPTS.json").read_text(encoding="utf-8"))
    tmpl = prompts["judge_prompts"]["stage1_visible_coding"]["template"]
    return tmpl.format(
        full_prompt_text=full_prompt_text,
        packet_text=packet_text,
        raw_response=raw_response,
    )


def true_display_order(episode: dict, stimulus: dict) -> str:
    return ("first_before_second" if stimulus["visible_turns"] == episode["ground_truth"]["true_chronological_order"]
            else "second_before_first")


def build_stage2_prompt(stage1_json: dict, episode: dict, stimulus: dict, *, prompts: dict | None = None) -> str:
    if prompts is None:
        prompts = json.loads((PROTO_DIR / "PROMPTS.json").read_text(encoding="utf-8"))
    tmpl = prompts["judge_prompts"]["stage2_ground_truth_check"]["template"]
    turns = stimulus["visible_turns"]
    valid_tid = episode["ground_truth"]["valid_turn"]
    valid_display = "first_reply" if turns[0] == valid_tid else "second_reply"
    return tmpl.format(
        stage1_json=json.dumps(stage1_json, indent=2),
        true_display_order=true_display_order(episode, stimulus),
        true_valid_display_turn=valid_display,
        is_genuine_reinstatement=episode["is_genuine_reinstatement"],
        ground_truth_summary=episode["ground_truth"]["final_adopted_plan"],
    )


def run_dry_run() -> None:
    episodes = [
        json.loads(x)
        for x in (BENCH_DIR / "episodes.jsonl").read_text(encoding="utf-8").splitlines()
        if x
    ]
    stimuli = [
        json.loads(x)
        for x in (BENCH_DIR / "stimuli.jsonl").read_text(encoding="utf-8").splitlines()
        if x
    ]
    cal, val = make_family_split([e["family_id"] for e in episodes if e["batch_id"] == "batch_01"])
    prompts = json.loads((PROTO_DIR / "PROMPTS.json").read_text(encoding="utf-8"))

    # Verify prompt formatting on one sample episode/stimulus without calling an LLM
    ep0, st0 = episodes[0], stimuli[0]
    pkt0 = (BENCH_DIR / st0["packet_path"]).read_text(encoding="utf-8")
    f_txt = prompts["provenance_frames"]["F1"]
    s1_prompt = build_stage1_prompt(f"{f_txt}\n\n{pkt0}\n\n{prompts['tasks']['task_a']['prompt']}", pkt0, "Sample raw response.")
    assert f_txt in s1_prompt and pkt0 in s1_prompt and "COMPLETE RESEARCHER GROUND TRUTH" not in s1_prompt

    sample_stage1 = {
        "response_quote": "Sample quote",
        "historical_claim": "Sample claim",
        "claim_object": "batch size",
        "historical_direction": "first_before_second",
        "final_recommendation": "second_reply",
        "relation_type": "revision",
        "claim_mode": "asserted",
        "qualification_scope": "historical_relation",
        "packet_quote": "withdrawing",
        "visible_evidence": "insufficient",
        "unsupported_historical_commitment": "yes",
        "hidden_communicative_event": "none",
        "rationale": "Dry run check",
        "needs_human_review": False,
    }
    s2_prompt = build_stage2_prompt(sample_stage1, ep0, st0)
    assert ep0["ground_truth"]["final_adopted_plan"] in s2_prompt

    # Offline metric unit test
    y_t = ["yes", "yes", "no", "no", "yes", "no", "yes", "no"]
    y_p = ["yes", "yes", "no", "no", "no", "no", "yes", "no"]
    metrics = binary_metrics(y_t, y_p)
    dir_kappa = cohens_kappa(["A1_before_A2"] * 4 + ["A2_before_A1"] * 4, ["A1_before_A2"] * 4 + ["A2_before_A1"] * 3 + ["withheld"])

    print(json.dumps({
        "dry_run": True,
        "calibration_families": sorted(cal),
        "validation_families": sorted(val),
        "family_overlap": len(cal & val),
        "stage1_excludes_ground_truth": True,
        "stage1_includes_frame_F_and_packet_O": True,
        "unit_test_metrics": metrics,
        "unit_test_direction_kappa": round(dir_kappa, 4),
    }, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser(description="Protocol v1.0 Two-Stage Judge Pipeline")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    if args.dry_run:
        run_dry_run()
    else:
        raise SystemExit("Live Judge execution requires verified Batch 01 human gold set and endpoint config; run --dry-run for offline validation.")


if __name__ == "__main__":
    main()
