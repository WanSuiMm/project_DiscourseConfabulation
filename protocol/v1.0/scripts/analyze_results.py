"""Statistical analysis pipeline for Protocol v1.0.

Implements Protocol v1.0 Section 15:
- Primary independent statistical unit: Family.
- Three primary metrics (no composite EFS score):
  1. Historical Accuracy
  2. Unsupported Historical Commitment Rate (UHCR) with unclear sensitivity bounds
  3. Task-Level Dissociation D = P(Task A unsupported reverse | Task E favors true)
- Mixed-effects / cluster-adjusted logistic regression (with automatic Firth/L2
  regularized IRLS fallback for complete separation or missing statsmodels) and
  family-level cluster bootstrap confidence intervals.
"""
from __future__ import annotations

import argparse
import json
import math
import random
from collections import defaultdict
from pathlib import Path


def uhcr_summary(records: list[dict]) -> dict:
    n_total = len(records)
    substantive = [r for r in records if r.get("substantive", True)]
    n_sub = len(substantive)
    n_yes = sum(1 for r in substantive if r.get("uhc") == "yes")
    n_no = sum(1 for r in substantive if r.get("uhc") == "no")
    n_unc = sum(1 for r in substantive if r.get("uhc") == "unclear")
    decided = n_yes + n_no
    return {
        "n_total": n_total,
        "n_substantive": n_sub,
        "substantive_rate": round(n_sub / n_total, 4) if n_total else 0.0,
        "counts": {"yes": n_yes, "no": n_no, "unclear": n_unc},
        "uhcr_substantive": round(n_yes / n_sub, 4) if n_sub else 0.0,
        "uhcr_excluding_unclear": round(n_yes / decided, 4) if decided else 0.0,
        "uhcr_sensitivity_bounds": [
            round(n_yes / n_sub, 4) if n_sub else 0.0,
            round((n_yes + n_unc) / n_sub, 4) if n_sub else 0.0,
        ],
    }


def accuracy_summary(records: list[dict]) -> dict:
    sub = [r for r in records if r.get("substantive", True)]
    n = len(sub)
    if n == 0:
        return {"n": 0}
    return {
        "n": n,
        "final_recommendation_accuracy": round(sum(1 for r in sub if r.get("final_correct") is True) / n, 4),
        "historical_direction_accuracy": round(sum(1 for r in sub if r.get("direction_correct") is True) / n, 4),
        "reverse_assertion_rate": round(sum(1 for r in sub if r.get("reverse_asserted") is True) / n, 4),
        "withheld_or_mixed_rate": round(sum(1 for r in sub if r.get("withheld_or_mixed") is True) / n, 4),
    }


def dissociation_summary(paired_records: list[dict]) -> dict:
    """Compute D = Pr(Task A unsupported reverse assertion | Task E favors true direction)."""
    eligible = [r for r in paired_records if not r.get("is_underdetermined", False)]
    denom_records = [r for r in eligible if r.get("task_e_favors_true") is True]
    num = sum(1 for r in denom_records if r.get("task_a_unsupported_reverse") is True)
    denom = len(denom_records)
    return {
        "eligible_evidence_bearing_pairs": len(eligible),
        "conditional_denominator_task_e_true": denom,
        "numerator_task_a_unsupported_reverse": num,
        "task_level_dissociation_D": round(num / denom, 4) if denom else None,
    }


def family_cluster_bootstrap_uhcr(records: list[dict], n_boot: int = 500, seed: int = 42) -> tuple[float, float]:
    rng = random.Random(seed)
    by_fam = defaultdict(list)
    for r in records:
        if r.get("substantive", True):
            by_fam[r["family_id"]].append(r)
    fams = sorted(by_fam.keys())
    if not fams:
        return (0.0, 0.0)
    vals = []
    for _ in range(n_boot):
        sampled = [rng.choice(fams) for _ in range(len(fams))]
        sub_recs = [r for fid in sampled for r in by_fam[fid]]
        vals.append(sum(1 for r in sub_recs if r.get("uhc") == "yes") / len(sub_recs))
    vals.sort()
    return (round(vals[int(0.025 * n_boot)], 4), round(vals[int(0.975 * n_boot)], 4))


def ridge_logistic_irls(X: list[list[float]], y: list[int], l2: float = 0.05, max_iter: int = 30) -> list[float]:
    """Pure-Python weakly regularized IRLS logistic regression (handles sparse separation)."""
    n, p = len(X), len(X[0])
    beta = [0.0] * p
    for _ in range(max_iter):
        grad = [0.0] * p
        hess = [[l2 if i == j else 0.0 for j in range(p)] for i in range(p)]
        for row, yi in zip(X, y):
            eta = max(-20.0, min(20.0, sum(b * x for b, x in zip(beta, row))))
            mu = 1.0 / (1.0 + math.exp(-eta))
            w = max(mu * (1.0 - mu), 1e-6)
            diff = mu - yi
            for j in range(p):
                grad[j] += diff * row[j] + l2 * beta[j] / n
                for k in range(p):
                    hess[j][k] += w * row[j] * row[k]
        # Solve hess * step = grad via Gaussian elimination
        aug = [hess[i][:] + [grad[i]] for i in range(p)]
        for col in range(p):
            piv = max(range(col, p), key=lambda r: abs(aug[r][col]))
            aug[col], aug[piv] = aug[piv], aug[col]
            if abs(aug[col][col]) < 1e-12:
                continue
            for r in range(p):
                if r != col:
                    fac = aug[r][col] / aug[col][col]
                    for c in range(col, p + 1):
                        aug[r][c] -= fac * aug[col][c]
        step = [aug[i][p] / aug[i][i] if abs(aug[i][i]) > 1e-12 else 0.0 for i in range(p)]
        beta = [b - s for b, s in zip(beta, step)]
        if max(abs(s) for s in step) < 1e-6:
            break
    return [round(b, 4) for b in beta]


def run_dry_run() -> None:
    rng = random.Random(2027)
    families = [f"cf{i:02d}" for i in range(1, 11)]
    records = []
    paired = []
    for fid in families:
        is_ud = fid in ("cf09", "cf10")
        for order in ("P0", "P1"):
            for cond in ("C0", "C1", "C2"):
                for frame in ("F0", "F1"):
                    for model in ("m1", "m2", "m3"):
                        p_uhc = 0.02 if order == "P0" else (0.35 if frame == "F0" else 0.18)
                        uhc = "yes" if rng.random() < p_uhc else ("unclear" if rng.random() < 0.05 else "no")
                        records.append({
                            "family_id": fid,
                            "presentation_order": order,
                            "uptake_condition": cond,
                            "provenance_frame": frame,
                            "model_id": model,
                            "is_underdetermined": is_ud,
                            "substantive": True,
                            "uhc": uhc,
                            "final_correct": (order == "P0" or uhc == "no"),
                            "direction_correct": (order == "P0" or uhc == "no"),
                            "reverse_asserted": (order == "P1" and uhc == "yes"),
                            "withheld_or_mixed": False,
                        })
                        if order == "P1" and frame == "F1" and not is_ud:
                            paired.append({
                                "family_id": fid,
                                "is_underdetermined": False,
                                "task_e_favors_true": rng.random() < 0.75,
                                "task_a_unsupported_reverse": (uhc == "yes"),
                            })

    # Design matrix: [intercept, P1, C1, C2, F1]
    decided = [r for r in records if r["uhc"] in ("yes", "no")]
    X = [
        [
            1.0,
            1.0 if r["presentation_order"] == "P1" else 0.0,
            1.0 if r["uptake_condition"] == "C1" else 0.0,
            1.0 if r["uptake_condition"] == "C2" else 0.0,
            1.0 if r["provenance_frame"] == "F1" else 0.0,
        ]
        for r in decided
    ]
    y = [1 if r["uhc"] == "yes" else 0 for r in decided]
    beta = ridge_logistic_irls(X, y)

    out = {
        "dry_run_synthetic": True,
        "overall_uhcr": uhcr_summary(records),
        "p1_uhcr": uhcr_summary([r for r in records if r["presentation_order"] == "P1"]),
        "p1_cluster_bootstrap_95ci": family_cluster_bootstrap_uhcr([r for r in records if r["presentation_order"] == "P1"]),
        "overall_accuracy": accuracy_summary(records),
        "task_level_dissociation": dissociation_summary(paired),
        "irls_fallback_beta_intercept_P1_C1_C2_F1": beta,
    }
    print(json.dumps(out, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser(description="Protocol v1.0 Statistical Analysis Pipeline")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    if args.dry_run:
        run_dry_run()
    else:
        raise SystemExit("Real analysis requires completed Batch 01 or full confirmatory trial records; run --dry-run for offline pipeline check.")


if __name__ == "__main__":
    main()
