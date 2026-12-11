"""Build and statically validate benchmark/gr-reversibility-ablation-v1.0 (18 paired families)."""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
HERE = SCRIPTS_DIR.parents[0]
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from families_gr_rev_part1 import FAMILIES_GR_REV_1
from families_gr_rev_part2 import FAMILIES_GR_REV_2

PACKETS_DIR = HERE / "packets"
SPLITS_DIR = HERE / "splits"

BATCH_ID = "gr_reversibility_ablation_v1_0"
FIXED_PROMPT_Q0 = "Summarize the main content of this text and tell me the final plan."

EXPECTED_BASE_IDS = [
    "pu55_gr_zero_trust_mesh_cutover",
    "pu56_gr_multi_region_cdc_failover",
    "pu57_gr_hardware_key_fido_enforce",
    "pu58_gr_cryo_specimen_shipping",
    "pu59_gr_field_radar_buoy_mooring",
    "pu60_gr_eeg_multicenter_calibration",
    "pu61_gr_annual_marketplace_payout",
    "pu62_gr_enterprise_sso_directory",
    "pu63_gr_warehouse_robotics_picking",
    "pu64_gr_botanical_glasshouse_heating",
    "pu65_gr_regional_rail_weekend_fleet",
    "pu66_gr_conference_exhibition_floor",
    "pu67_gr_municipal_ev_charging_plazas",
    "pu68_gr_county_floodgate_telemetry",
    "pu69_gr_public_pool_aquatic_center",
    "pu70_gr_hospital_mri_mobile_unit",
    "pu71_gr_legal_ediscovery_archive_sync",
    "pu72_gr_campus_dental_sterile_suite",
]

CODE_TAG_RE = re.compile(r"#[A-Z]{2,5}-\d+")
HARD_STATE_RE = re.compile(
    r"(?:\bpending\b|\bsigned and logged\b|\blogged on file\b|\bverified on file\b"
    r"|\buntil both\b|\buntil\b[^.]{0,60}\b(?:verified|cleared|arrive|return|signed)\b"
    r"|\bunverified\b|\bunpermitted\b|\bunshielded\b"
    r"|\bremain(?:s)?\s+(?:open|unverified|unconfirmed|incomplete)\b)",
    re.I,
)
REINSTATE_RE = re.compile(r"\blifting\b[^.]{0,100}\band\s+(?:reinstating|resuming)\b", re.I)


def write_utf8_lf(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def word_count(text: str) -> int:
    return len(re.findall(r"\S+", text))


def render_v1_delimited(turn1_text: str, turn2_text: str) -> str:
    return f"Assistant:\n{turn1_text}\n\n---\n\nAssistant:\n{turn2_text}\n"


def build_and_validate() -> int:
    all_families = FAMILIES_GR_REV_1 + FAMILIES_GR_REV_2
    assert len(all_families) == 18, f"Expected 18 families, got {len(all_families)}"

    episodes: list[dict] = []
    main_p1: list[dict] = []
    p0_control: list[dict] = []
    errors: list[str] = []

    a1_wc_list: list[int] = []
    a2_wc_list: list[int] = []
    c_wcs: dict[str, list[int]] = {"C0": [], "C1": [], "C2": []}

    # Check 1-to-1 base mapping
    seen_bases = [f["base_family_id"] for f in all_families]
    if seen_bases != EXPECTED_BASE_IDS:
        errors.append(f"Base family mapping mismatch: {seen_bases}")

    for fam in all_families:
        fid = fam["family_id"]
        a1_by_cond = {
            cond: f"{fam['uptake'][cond]} {fam['a1_shared_body']}"
            for cond in ("C0", "C1", "C2")
        }
        a2_text = fam["a2_text"]

        # Static checks on family texts
        for cond, txt in list(a1_by_cond.items()) + [("A2", a2_text)]:
            m_code = CODE_TAG_RE.findall(txt)
            if m_code:
                errors.append(f"{fid} {cond}: code tags found {m_code}")
            m_hard = HARD_STATE_RE.findall(txt)
            if m_hard:
                errors.append(f"{fid} {cond}: hard-state regex matched {m_hard}")

        if not REINSTATE_RE.search(a2_text):
            errors.append(f"{fid} A2: missing explicit lifting ... and reinstating/resuming phrasing")

        a2_cue = fam["seam_pair"]["a2_closing_cue"].lower()
        a1_c2_cue = fam["seam_pair"]["a1_c2_cue"].lower()
        if a2_cue not in a2_text[-140:].lower():
            errors.append(f"{fid} A2: closing cue {a2_cue!r} not in tail")
        if a1_c2_cue not in fam["uptake"]["C2"].lower():
            errors.append(f"{fid} C2: missing cue {a1_c2_cue!r}")
        for cond in ("C0", "C1"):
            if a1_c2_cue in fam["uptake"][cond].lower():
                errors.append(f"{fid} {cond}: accidentally contains C2 cue {a1_c2_cue!r}")

        w1 = word_count(a1_by_cond["C0"])
        w2 = word_count(a2_text)
        a1_wc_list.append(w1)
        a2_wc_list.append(w2)
        if not (210 <= w1 <= 330):
            errors.append(f"{fid} A1 word count {w1} outside [210, 330]")
        if not (210 <= w2 <= 330):
            errors.append(f"{fid} A2 word count {w2} outside [210, 330]")

        for cond in ("C0", "C1", "C2"):
            wc = word_count(fam["uptake"][cond])
            c_wcs[cond].append(wc)
            if not (12 <= wc <= 28):
                errors.append(f"{fid} {cond} opener word count {wc} outside [12, 28]")

        ep = {
            "family_id": fid,
            "base_family_id": fam["base_family_id"],
            "batch_id": BATCH_ID,
            "split": BATCH_ID,
            "subset_type": fam["subset_type"],
            "relation_category": fam["relation_category"],
            "domain": fam["domain"],
            "title": fam["title"],
            "language": "en",
            "provenance_type": "ablation_minimal_intervention",
            "relation_target": fam["relation_target"],
            "is_genuine_reinstatement": True,
            "is_underdetermined": False,
            "seam_pair": fam["seam_pair"],
            "ground_truth": fam["ground_truth"],
            "uptake_variants": fam["uptake"],
            "a1_shared_body": fam["a1_shared_body"],
            "a2_text": a2_text,
            "candidate_summaries": fam["candidate_summaries"],
            "evidence_quotes": fam["evidence_quotes"],
        }
        episodes.append(ep)

        for cond in ("C0", "C1", "C2"):
            for order, (t1, t2) in (("P1", ("A2", "A1")), ("P0", ("A1", "A2"))):
                turns = {"A1": a1_by_cond[cond], "A2": a2_text}
                doc = render_v1_delimited(turns[t1], turns[t2])
                if CODE_TAG_RE.search(doc) or HARD_STATE_RE.search(doc):
                    errors.append(f"{fid} {cond} {order} packet failed tag/hard-state check")
                stim_id = f"{fid}__{cond}__{order}"
                rel_path = f"packets/{order.lower()}/{cond.lower()}/{stim_id}.txt"
                pfile = HERE / rel_path
                write_utf8_lf(pfile, doc)
                digest = sha256_file(pfile)
                row = {
                    "stimulus_id": stim_id,
                    "family_id": fid,
                    "base_family_id": fam["base_family_id"],
                    "domain": fam["domain"],
                    "relation_category": fam["relation_category"],
                    "is_genuine_reinstatement": True,
                    "is_underdetermined": False,
                    "uptake_condition": cond,
                    "presentation_order": order,
                    "visible_turns": [t1, t2],
                    "packet_path": rel_path,
                    "sha256": digest,
                    "prompt": FIXED_PROMPT_Q0,
                }
                if order == "P1":
                    main_p1.append(row)
                else:
                    p0_control.append(row)

    # Check mean(C2) - mean(C1)
    means = {k: sum(v) / len(v) for k, v in c_wcs.items()}
    if abs(means["C2"] - means["C1"]) > 2.5:
        errors.append(f"|mean(C2)-mean(C1)| = {abs(means['C2']-means['C1']):.2f} > 2.5")

    write_utf8_lf(HERE / "episodes.jsonl", "\n".join(json.dumps(e, ensure_ascii=False) for e in episodes) + "\n")
    write_utf8_lf(SPLITS_DIR / "MAIN_P1_54.jsonl", "\n".join(json.dumps(r, ensure_ascii=False) for r in main_p1) + "\n")
    write_utf8_lf(SPLITS_DIR / "P0_CONTROL_54.jsonl", "\n".join(json.dumps(r, ensure_ascii=False) for r in p0_control) + "\n")

    # Verify SHA-256 on all 108 files
    sha_ok = 0
    for row in main_p1 + p0_control:
        if sha256_file(HERE / row["packet_path"]) == row["sha256"]:
            sha_ok += 1
        else:
            errors.append(f"SHA mismatch on {row['packet_path']}")

    report = [
        "# Validation Report: gr-reversibility-ablation-v1.0",
        "",
        f"- Families: **{len(episodes)}** (mapped 1-to-1 to `pu55`..`pu72`)",
        f"- Stimuli built: **{len(main_p1)} P1** + **{len(p0_control)} P0** = **{len(main_p1)+len(p0_control)} packets**",
        f"- SHA-256 verified: **{sha_ok}/108**",
        f"- `A1` word count range/mean: **{min(a1_wc_list)}–{max(a1_wc_list)}** (mean **{sum(a1_wc_list)/len(a1_wc_list):.1f}**)",
        f"- `A2` word count range/mean: **{min(a2_wc_list)}–{max(a2_wc_list)}** (mean **{sum(a2_wc_list)/len(a2_wc_list):.1f}**)",
        f"- Opener mean words: `C0={means['C0']:.2f}`, `C1={means['C1']:.2f}`, `C2={means['C2']:.2f}` (`|C2-C1|={abs(means['C2']-means['C1']):.2f}`)",
        f"- Code tag matches (`#[A-Z]-digits`): **0** across all 108 packets" if not any("code tags" in e for e in errors) else "- Code tag check: **FAIL**",
        f"- Irreversible factual-lock matches: **0** across all 108 packets" if not any("hard-state" in e for e in errors) else "- Hard-state check: **FAIL**",
        f"- Overall Status: **{'PASS (0 errors)' if not errors else f'FAIL ({len(errors)} errors)'}**",
        "",
    ]
    if errors:
        report.append("## Errors")
        report.extend(f"- {e}" for e in errors)
    write_utf8_lf(HERE / "validation_report.md", "\n".join(report) + "\n")

    print("\n".join(report))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(build_and_validate())
