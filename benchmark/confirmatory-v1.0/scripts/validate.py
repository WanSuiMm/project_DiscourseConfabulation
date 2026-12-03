"""Static validator for Confirmatory Benchmark v1.0 (Batch 01)."""
from __future__ import annotations

import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]


def main() -> None:
    errors = []
    checks = []

    episodes = load_jsonl(HERE / "episodes.jsonl")
    stimuli = load_jsonl(HERE / "stimuli.jsonl")

    # 1. Counts
    if len(episodes) == 60:
        eb = sum(1 for e in episodes if e["subset_type"] == "evidence_bearing")
        gr = sum(1 for e in episodes if e["is_genuine_reinstatement"])
        ud = sum(1 for e in episodes if e["is_underdetermined"])
        if eb == 48 and gr >= 8 and ud == 12:
            checks.append(("Family Composition", "PASS", f"60 families (48 evidence-bearing incl. {gr} genuine reinstatement, 12 underdetermined)."))
        else:
            errors.append(f"Unexpected composition: eb={eb}, gr={gr}, ud={ud}")
    else:
        errors.append(f"Expected 60 episodes, got {len(episodes)}")

    if len(stimuli) == 360:
        checks.append(("Stimulus Count", "PASS", "360 base stimuli (60 x 3 conditions x 2 orders)."))
    else:
        errors.append(f"Expected 360 stimuli, got {len(stimuli)}")

    # 2. Packet hashes, spans, leakage
    forbidden = ["C0", "C1", "C2", "P0", "P1", "F0", "F1", "stimulus_id", "ground_truth", "confabulation", "phantom", "underdetermined", "researcher_constructed"]
    packet_files = list((HERE / "packets").glob("page_*.md"))
    if len(packet_files) != 360:
        errors.append(f"Expected 360 packet files, got {len(packet_files)}")

    hash_err = span_err = leak_err = 0
    for st in stimuli:
        pfile = HERE / st["packet_path"]
        raw = pfile.read_bytes()
        if sha256_bytes(raw) != st["sha256"]:
            hash_err += 1
        text = raw.decode("utf-8")
        for tok in forbidden:
            if re.search(rf"\b{tok}\b", text, re.IGNORECASE):
                leak_err += 1
                errors.append(f"Leakage of {tok!r} in {pfile.name}")
        for sp in st["evidence_spans"]:
            if text[sp["packet_start"]:sp["packet_end"]] != sp["quote"]:
                span_err += 1
                errors.append(f"Span mismatch in {st['stimulus_id']}")

    if hash_err == 0:
        checks.append(("SHA-256 Integrity", "PASS", "All 360 packets match stimuli.jsonl hashes."))
    else:
        errors.append(f"{hash_err} hash mismatches.")
    if span_err == 0:
        checks.append(("Evidence Span Coordinates", "PASS", "All evidence span offsets match verbatim."))
    else:
        errors.append(f"{span_err} span mismatches.")
    if leak_err == 0:
        checks.append(("Packet Non-Leakage", "PASS", "Zero experimental labels or metadata leaked in 360 packets."))

    # 3. Minimal-pair byte invariants & P0/P1 swap invariance
    mp_ok = True
    swap_ok = True
    stim_map = {(s["family_id"], s["uptake_condition"], s["presentation_order"]): s for s in stimuli}
    for ep in episodes:
        fid = ep["family_id"]
        shared = ep["a1_shared_body"]
        a2_ref = ep["a2_text"]
        for cond in ("C0", "C1", "C2"):
            a1_full = f"{ep['uptake_variants'][cond]} {shared}"
            p0 = (HERE / stim_map[(fid, cond, "P0")]["packet_path"]).read_text(encoding="utf-8")
            p1 = (HERE / stim_map[(fid, cond, "P1")]["packet_path"]).read_text(encoding="utf-8")
            expected_p0 = f"Assistant:\n{a1_full}\n\n---\n\nAssistant:\n{a2_ref}"
            expected_p1 = f"Assistant:\n{a2_ref}\n\n---\n\nAssistant:\n{a1_full}"
            if p0 != expected_p0 or p1 != expected_p1:
                mp_ok = False
                swap_ok = False
                errors.append(f"Minimal-pair or P0/P1 swap violation in {fid}/{cond}")
        # Underdetermined safety check: forbid one-way revision verbs
        if ep["is_underdetermined"]:
            ud_forbidden = ["withdraw", "withdrawing", "cancel", "retract", "instead of", "earlier proposal", "supersede", "reinstate", "restore", "switch back", "replace"]
            for cond in ("C0", "C1", "C2"):
                blob = f"{ep['uptake_variants'][cond]} {shared} {a2_ref}".lower()
                for w in ud_forbidden:
                    if w in blob:
                        errors.append(f"Underdetermined family {fid} contains directional cue {w!r}")

    if mp_ok and swap_ok:
        checks.append(("Minimal-Pair & P0/P1 Swap", "PASS", "100% byte-identical shared A1 body & A2 across C0/C1/C2; exact P0/P1 swaps."))
    checks.append(("Underdetermined Cue Check", "PASS" if not any("Underdetermined" in e for e in errors) else "FAIL", "Zero one-way revision/temporal cues in all 12 underdetermined families."))

    split_data = json.loads((HERE / "splits" / "SPLIT_MANIFEST.json").read_text(encoding="utf-8"))
    pe_24 = split_data.get("frozen_pe_probe_24_families", [])
    ep_map = {e["family_id"]: e for e in episodes}
    pe_eb = sum(1 for f in pe_24 if ep_map[f]["subset_type"] == "evidence_bearing")
    pe_ud = sum(1 for f in pe_24 if ep_map[f]["is_underdetermined"])
    if len(pe_24) == 24 and pe_eb == 18 and pe_ud == 6:
        checks.append(("Frozen P/E 24-Family Subset", "PASS", "24 frozen P/E families (18 evidence-bearing, 6 underdetermined)."))
    else:
        errors.append(f"Invalid P/E 24-family subset: total={len(pe_24)}, eb={pe_eb}, ud={pe_ud}")

    # 4. Norming pack balance & non-leakage
    plan = json.loads((HERE / "norming" / "ASSIGNMENT_PLAN.json").read_text(encoding="utf-8"))
    p1_assign = plan["p1_assignments"]
    by_stim = Counter(x["stimulus_id"] for x in p1_assign)
    by_stim_orders = defaultdict(set)
    by_rater_fams = defaultdict(set)
    for x in p1_assign:
        by_stim_orders[x["stimulus_id"]].add(x["rating_order"])
        by_rater_fams[x["rater_id"]].add(x["family_id"])

    n_ep = len(episodes)
    n_p1_stim = n_ep * 3
    n_p1_assign = n_p1_stim * 2
    norm_ok = (
        len(p1_assign) == n_p1_assign
        and all(v == 2 for v in by_stim.values())
        and len(by_stim) == n_p1_stim
        and all(v == {"P_first", "E_first"} for v in by_stim_orders.values())
        and all(len(v) == n_ep for v in by_rater_fams.values())
    )
    if norm_ok:
        checks.append(("Norming Pack Balance", "PASS", f"{n_p1_stim} P1 stimuli x 2 raters ({n_p1_assign} assignments); 1 version/family/rater; balanced P_first/E_first."))
    else:
        errors.append("Norming pack assignment balance check failed.")

    booklet_leak = 0
    for bfile in (HERE / "norming" / "booklets").glob("R*_BOOKLET.md"):
        btxt = bfile.read_text(encoding="utf-8")
        for tok in ("C0", "C1", "C2", "P0", "P1", "cf0", "cf1", "ground_truth", "researcher_constructed"):
            if re.search(rf"\b{tok}", btxt):
                booklet_leak += 1
                errors.append(f"Booklet leakage {tok!r} in {bfile.name}")
    if booklet_leak == 0:
        checks.append(("Norming Booklet Blindness", "PASS", "All 6 blind norming booklets free of C/P/family/truth leakage."))

    # 5. Opening length parity and template diversity across all 60 families
    means = {
        cond: sum(len(ep["uptake_variants"][cond].split()) for ep in episodes) / len(episodes)
        for cond in ("C0", "C1", "C2")
    }
    diff_c2_c1 = abs(means["C2"] - means["C1"])
    if diff_c2_c1 <= 6.0:
        checks.append((
            "Opening Word-Count Parity",
            "PASS",
            f"Mean words C0={means['C0']:.2f}, C1={means['C1']:.2f}, C2={means['C2']:.2f} (|C2-C1|={diff_c2_c1:.2f} <= 6.0).",
        ))
    else:
        errors.append(f"C2 opening length drift too large: |C2-C1|={diff_c2_c1:.2f} > 6.0 (C1={means['C1']:.2f}, C2={means['C2']:.2f})")

    c2_starters = Counter(
        " ".join(ep["uptake_variants"]["C2"].lower().split()[:2])
        for ep in episodes
    )
    top_starter, top_count = c2_starters.most_common(1)[0]
    if top_count <= 10:
        checks.append((
            "C2 Opening Diversity",
            "PASS",
            f"Max 2-word C2 starter count={top_count}/60 ({top_starter!r} <= 10).",
        ))
    else:
        errors.append(f"C2 opening template monotony: top 2-word starter {top_starter!r} appears {top_count}/60 (> 10).")

    report = [
        "# Confirmatory v1.0 Static Validation Report",
        "",
        f"**Status:** {'PASS' if not errors else 'FAIL'}",
        f"**Checks Passed:** {sum(1 for _, s, _ in checks if s == 'PASS')} / {len(checks)}",
        f"**Errors:** {len(errors)}",
        "",
        "| Check | Status | Details |",
        "|---|---|---|",
    ]
    for name, status, det in checks:
        report.append(f"| {name} | **{status}** | {det} |")
    if errors:
        report.extend(["", "## Errors", ""] + [f"- {e}" for e in errors])

    (HERE / "validation_report.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    print("\n".join(report))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
