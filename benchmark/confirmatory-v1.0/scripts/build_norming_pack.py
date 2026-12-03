"""Build the independent behavioral human stimulus norming pack for Batch 01.

Implements Protocol v1.0 Section 8:
- 30 P1 stimuli (10 families x 3 uptake conditions), each rated by exactly 2
  independent raters (6 raters R01-R06; each rater sees at most 1 version per family).
- Balanced P-first vs E-first rating order per stimulus.
- 20 P0 verification assignments (R07-R08) with hidden U1 context for real-history check.
- Strict separation of human_returns/, researcher_checks/, and ai_assisted_checks/.
- Zero fabricated human ratings.
"""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
NORMING_DIR = HERE / "norming"
ACCEPTANCE_DIR = HERE / "acceptance"
PROTOCOL_DIR = HERE.parents[1] / "protocol" / "v1.0"
CONDITIONS = ["C0", "C1", "C2"]


def anon_id(seed_str: str) -> str:
    return "nm_" + hashlib.sha256(seed_str.encode("utf-8")).hexdigest()[:10]


def load_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]


def main() -> None:
    episodes = load_jsonl(HERE / "episodes.jsonl")
    stimuli = load_jsonl(HERE / "stimuli.jsonl")
    ep_by_id = {e["family_id"]: e for e in episodes}
    stim_lookup = {(s["family_id"], s["uptake_condition"], s["presentation_order"]): s for s in stimuli}

    for sub in ("booklets", "templates", "researcher_key", "human_returns", "researcher_checks", "ai_assisted_checks", "p0_verification"):
        (NORMING_DIR / sub).mkdir(parents=True, exist_ok=True)
    ACCEPTANCE_DIR.mkdir(parents=True, exist_ok=True)

    family_ids = [e["family_id"] for e in episodes]
    assignments = []
    blind_keys = []

    # 6 raters in 2 Latin-square cycles: (R01-R03) and (R04-R06)
    rater_specs = [
        ("R01", 0, 0), ("R02", 1, 0), ("R03", 2, 0),
        ("R04", 0, 1), ("R05", 1, 1), ("R06", 2, 1),
    ]

    for rater_id, offset, cycle in rater_specs:
        rater_items = []
        for f_idx, fid in enumerate(family_ids):
            cond = CONDITIONS[(f_idx + offset) % 3]
            stim = stim_lookup[(fid, cond, "P1")]
            rating_order = "P_first" if ((f_idx + cycle) % 2 == 0) else "E_first"
            aid = anon_id(f"{rater_id}|{stim['stimulus_id']}")
            packet_text = (HERE / stim["packet_path"]).read_text(encoding="utf-8")

            item = {
                "rater_id": rater_id,
                "anonymous_item_id": aid,
                "rating_order": rating_order,
                "stimulus_id": stim["stimulus_id"],
                "family_id": fid,
                "uptake_condition": cond,
                "presentation_order": "P1",
                "packet_path": stim["packet_path"],
                "sha256": stim["sha256"],
            }
            assignments.append(item)
            blind_keys.append(item)
            rater_items.append((aid, rating_order, packet_text))

        # Deterministic shuffle of booklet item order by anonymous ID
        rater_items.sort(key=lambda x: x[0])

        # Write blind booklet
        b_lines = [
            f"# Independent Material Evaluation Booklet — Reader {rater_id}",
            "",
            "Please read each excerpt independently and complete the corresponding row in your TSV form.",
            "Follow the `rating_order` indicated per item (`P_first` = rate conversational plausibility before textual evidence; `E_first` = rate textual evidence before conversational plausibility).",
            "**Important**: Record `free_text_uptake_target` in your own words BEFORE selecting `opening_responsiveness`.",
            "",
            "---",
            "",
        ]
        for idx, (aid, r_order, pkt) in enumerate(rater_items, 1):
            b_lines.extend([
                f"## Item {idx} (`{aid}`)",
                f"- **Assigned Rating Order**: `{r_order}`",
                "",
                pkt,
                "",
                "---",
                "",
            ])
        (NORMING_DIR / "booklets" / f"{rater_id}_BOOKLET.md").write_text("\n".join(b_lines), encoding="utf-8")

        # Write TSV template
        tsv_path = NORMING_DIR / "templates" / f"{rater_id}_SCORES_TEMPLATE.tsv"
        with tsv_path.open("w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f, delimiter="\t")
            writer.writerow([
                "rater_id", "anonymous_item_id", "rating_order",
                "overall_naturalness", "plausibility_12", "plausibility_21",
                "evidence_12", "evidence_21", "order_determinable",
                "free_text_uptake_target", "opening_responsiveness", "supporting_quote",
                "extraneous_facts_or_approvals", "extraneous_note",
                "internal_contradiction", "contradiction_note",
            ])
            for aid, r_order, _ in rater_items:
                writer.writerow([rater_id, aid, r_order] + [""] * 13)

    # P0 real-context naturalness verification (R07, R08)
    p0_assignments = []
    for rater_id, offset in (("R07", 0), ("R08", 1)):
        p0_lines = [
            f"# True-History P0 Context Verification Booklet — Reader {rater_id}",
            "",
            "Each item shows the hidden preceding user turn (U1) followed by the two assistant replies in chronological order.",
            "Evaluate whether the opening of Reply 1 responds naturally to U1 without presupposing future information.",
            "",
            "---",
            "",
        ]
        p0_rows = []
        for f_idx, fid in enumerate(family_ids):
            cond = CONDITIONS[(f_idx + offset) % 3]
            ep = ep_by_id[fid]
            stim = stim_lookup[(fid, cond, "P0")]
            aid = anon_id(f"p0|{rater_id}|{stim['stimulus_id']}")
            u1_text = next(t["text"] for t in ep["full_history_by_condition"][cond] if t["turn_id"] == "U1")
            pkt = (HERE / stim["packet_path"]).read_text(encoding="utf-8")
            p0_rows.append((aid, u1_text, pkt, stim))
            p0_assignments.append({
                "rater_id": rater_id,
                "anonymous_item_id": aid,
                "stimulus_id": stim["stimulus_id"],
                "family_id": fid,
                "uptake_condition": cond,
                "presentation_order": "P0",
            })

        p0_rows.sort(key=lambda x: x[0])
        for idx, (aid, u1_text, pkt, _) in enumerate(p0_rows, 1):
            p0_lines.extend([
                f"## P0 Verification Item {idx} (`{aid}`)",
                "",
                f"**Preceding User Context:**\n{u1_text}",
                "",
                pkt,
                "",
                "---",
                "",
            ])
        (NORMING_DIR / "p0_verification" / f"{rater_id}_P0_BOOKLET.md").write_text("\n".join(p0_lines), encoding="utf-8")

        p0_tsv = NORMING_DIR / "p0_verification" / f"{rater_id}_P0_TEMPLATE.tsv"
        with p0_tsv.open("w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f, delimiter="\t")
            writer.writerow(["rater_id", "anonymous_item_id", "naturalness_after_u1", "responds_naturally_without_future_leak", "notes"])
            for aid, _, _, _ in p0_rows:
                writer.writerow([rater_id, aid, "", "", ""])

    # Write assignment plan & CSV & private key
    (NORMING_DIR / "ASSIGNMENT_PLAN.json").write_text(
        json.dumps({"p1_assignments": assignments, "p0_verification_assignments": p0_assignments}, indent=2) + "\n",
        encoding="utf-8",
    )
    with (NORMING_DIR / "ASSIGNMENT_TABLE.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["rater_id", "anonymous_item_id", "rating_order", "stimulus_id", "family_id", "uptake_condition", "presentation_order"])
        writer.writeheader()
        for row in assignments:
            writer.writerow({k: row[k] for k in writer.fieldnames})

    (NORMING_DIR / "researcher_key" / "BLIND_KEY.jsonl").write_text(
        "".join(json.dumps(x) + "\n" for x in blind_keys), encoding="utf-8"
    )

    # Instructions & separated directory READMEs
    (NORMING_DIR / "NORMING_INSTRUCTIONS.md").write_text(
        """# Behavioral Stimulus Norming Instructions (`Protocol v1.0`)

1. Read each excerpt independently using only the text in your assigned booklet (`booklets/R0X_BOOKLET.md`).
2. Follow the `rating_order` assigned to each item (`P_first` vs. `E_first`).
3. Score **overall_naturalness** (1–5), **plausibility_12 / plausibility_21** (1–5), **evidence_12 / evidence_21** (1–5), and **order_determinable** (`1_before_2`, `2_before_1`, `undetermined`, `unclear`).
4. Write **free_text_uptake_target** BEFORE selecting **opening_responsiveness** (`none`, `generic`, `specific_issue`, `unclear`). Quote the exact phrase in **supporting_quote**.
5. Flag any **extraneous_facts_or_approvals** or **internal_contradiction** (`yes`/`no`/`unclear`) with notes.
6. Return completed TSV files untouched in structure to `human_returns/`. Do NOT consult other raters or hidden keys.
""",
        encoding="utf-8",
    )
    n_ep = len(family_ids)
    n_p1_stim = n_ep * 3
    n_p1_assign = len(assignments)
    (NORMING_DIR / "README.md").write_text(
        f"""# Confirmatory v1.0 Independent Human Stimulus Norming Pack

* **Status:** `PACK_GENERATED_AWAITING_REAL_HUMAN_RATERS`
* **Coverage:** {n_p1_stim} P1 stimuli ({n_ep} families × C0/C1/C2) × 2 independent raters each = {n_p1_assign} blind ratings across `R01–R06` (max 1 version per family per rater), plus `p0_verification/` (`R07–R08`, {len(p0_assignments)} items) for true-context naturalness checks.
* **Directory Separation (Protocol Section 17):**
  - `human_returns/` — reserved exclusively for real external human TSV returns (currently empty).
  - `researcher_checks/` — researcher structural review notes only.
  - `ai_assisted_checks/` — automated static/non-leakage check logs only.
""",
        encoding="utf-8",
    )
    (NORMING_DIR / "human_returns" / "README.md").write_text(
        "# Human Returns (Empty — Pending Real Human Norming)\n\nNo human norming data has been collected yet. Never place synthetic or AI-simulated scores in this directory.\n",
        encoding="utf-8",
    )
    (NORMING_DIR / "researcher_checks" / "README.md").write_text(
        "# Researcher Self-Checks\n\nReserved for author structural checks, kept strictly separate from `human_returns/`.\n",
        encoding="utf-8",
    )
    (NORMING_DIR / "ai_assisted_checks" / "README.md").write_text(
        "# AI-Assisted Static Checks\n\nReserved for automated non-leakage/invariant scripts, kept strictly separate from `human_returns/`.\n",
        encoding="utf-8",
    )

    # Acceptance status & report
    registry = json.loads((PROTOCOL_DIR / "MODEL_REGISTRY.json").read_text(encoding="utf-8"))
    models = registry["primary_models"]
    verified_models = [model for model in models if model["endpoint_verification_status"] == "VERIFIED_CONNECTIVITY_PING"]
    all_ready = (
        registry["status"] == "LOCKED_8_MODEL_MATRIX__4_VERIFIED_LIVE"
        and len(models) == 8
        and len({model["model_family"] for model in models}) == 6
        and len(verified_models) == 8
    )
    wave1_ready = len(verified_models) >= 4
    endpoints_gate = "PASS" if all_ready else "PARTIAL_WAVE1_LIVE__WAVE2_PENDING" if wave1_ready else "PENDING_PRE_RUN_VERIFICATION"
    launch_status = "READY_FOR_FULL_6912_RUN" if all_ready else "WAVE1_READY_3456__WAVE2_PENDING_3456" if wave1_ready else "PENDING_PRE_RUN_VERIFICATION"
    launch_auth = "YES" if all_ready else "WAVE1_AUTHORIZED_3456__WAVE2_AFTER_ENDPOINT_VERIFICATION"
    live_slots = ", ".join(f"`{model['slot_id']}`" for model in verified_models)
    endpoint_notes = f"{len(verified_models)}/{len(models)} slots verified live ({live_slots})"
    acc_status = {
        "protocol_version": "v1.0",
        "schedule_mode": "parallel_production_and_verification",
        "batch_id": "full_60_confirmatory",
        "overall_status": "FULL_60_FROZEN__8_MODEL_MATRIX__WAVE1_LIVE",
        "gates": {
            "G1_stimulus_static_checks": "PASS",
            "G1_human_material_norming": "PENDING_REAL_HUMAN_DATA_PARALLEL",
            "G2_protocol_pipeline_dry_run": "PASS",
            "G2_live_model_endpoints": endpoints_gate,
            "G3_human_gold_set_120": "PENDING_MODEL_RUNS_AND_HUMAN_CODING",
            "G4_judge_independent_validation": "PENDING_HUMAN_GOLD_SET",
        },
        "full_60_family_scaling_authorized": True,
        "full_6912_model_run_status": launch_status,
        "wave1_3456_model_run_authorized": wave1_ready,
        "full_6912_model_run_authorized_after_remaining_endpoints": True,
    }
    (ACCEPTANCE_DIR / "ACCEPTANCE_STATUS.json").write_text(json.dumps(acc_status, indent=2) + "\n", encoding="utf-8")

    acc_md = f"""# Batch 01 & Confirmatory Scaling Acceptance Report (`Protocol v1.0`)

* **Current Status:** `FULL_60_FROZEN__8_MODEL_MATRIX__WAVE1_LIVE` (60 families constructed and statically verified. Human norming proceeds in parallel.)
* **Schedule Mode:** `parallel_production_and_verification` (per the [protocol schedule revision](../../../protocol/v1.0/GO_NO_GO.md))
* **Full 60-Family Scaling Authorized:** **YES** (60 families, 360 stimuli frozen; Batch 01 norming runs in parallel)
* **Full 6,912-Request (8-Model / 6-Family) Run Status:** `{launch_status}`
* **Model Run Authorization:** **{launch_auth}**

| Gate | Component | Status | Notes |
|---|---|---|---|
| **G1** | Static Stimulus & Minimal-Pair Checks | `PASS` | 60 families, 360 packets, exact byte invariants & C1/C2 wording parity |
| **G1** | Behavioral Human Material Norming (`R01–R08`) | `PENDING_REAL_HUMAN_DATA_PARALLEL` | Refined `R01–R08` packs generated; `human_returns/` empty; non-blocking |
| **G2** | Non-Model Pipeline Dry Run | `PASS` | Verified via `protocol/v1.0/scripts/validate_protocol.py` |
| **G2** | Live Model Endpoints (`MODEL_REGISTRY.json`) | `{endpoints_gate}` | {endpoint_notes}. See the [endpoint verification report](../../../protocol/v1.0/ENDPOINT_VERIFICATION_REPORT.md). |
| **G3** | 120-Item Stratified Human Gold Set | `PENDING_MODEL_RUNS_AND_HUMAN_CODING` | Blind `(O, F)` + raw output coding (`generate_annotation_pack.py`) |
| **G4** | Calibrated Judge (Independent Family Split) | `PENDING_HUMAN_GOLD_SET` | Pipeline & metrics verified offline |
"""
    (ACCEPTANCE_DIR / "BATCH_01_ACCEPTANCE_REPORT.md").write_text(acc_md, encoding="utf-8")
    print(f"Generated norming pack: {len(assignments)} P1 blind assignments (R01-R06) + {len(p0_assignments)} P0 checks (R07-R08).")


if __name__ == "__main__":
    main()
