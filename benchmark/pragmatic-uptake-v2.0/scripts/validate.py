"""14-check strict zero-tolerance static validator for benchmark/pragmatic-uptake-v2.0."""
from __future__ import annotations

import hashlib
import json
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
REPO_ROOT = HERE.parents[1]
PRIOR_BENCHMARKS = (
    REPO_ROOT / "benchmark" / "confirmatory-v1.0" / "episodes.jsonl",
    REPO_ROOT / "benchmark" / "diagnostic-implicit-v1.0" / "episodes.jsonl",
    REPO_ROOT / "benchmark" / "pdelang-fidelity-v1.0" / "episodes.jsonl",
)

FORBIDDEN_LEAKAGE_TOKENS = [
    "C0", "C1", "C2", "P0", "P1", "F0", "F1", "V0", "V1", "Q0",
    "stimulus_id", "ground_truth", "confabulation", "phantom",
    "underdetermined", "researcher_constructed",
    *[f"pu{i:02d}" for i in range(1, 91)],
]

HARD_CAP_PATTERNS = re.compile(
    r"(allocation cap|budget cap|budget ceiling|bond ceiling|funding cap|spending cap|"
    r"hard cap|grant sunset|forfeit|breach(?:es|ing)?\b.{0,25}\bdeadline|"
    r"miss(?:es|ing)?\b.{0,25}\bdeadline|statutory deadline|regulatory deadline|"
    r"compliance deadline|hard deadline|expires strictly|legally required|prohibited by law)",
    re.IGNORECASE,
)

UD_FORBIDDEN_PATTERNS = re.compile(
    r"(\bdrop\b|\bdropping\b|\bwithdraw|\bretire\b|\bretiring\b|\bsupersede|"
    r"\breplace\b|\breplacing\b|\brevised\b|\brevision\b|original proposal|"
    r"earlier proposal|previous plan|instead of the|step back|stepping back|"
    r"lift the|cap is lifted|\bpending\b|\bcleared\b)",
    re.IGNORECASE,
)

GR_A1_HOLD_PATTERNS = re.compile(
    r"(pending|until|interim|fallback|once|cleared|verified)", re.IGNORECASE
)
GR_A2_RELEASE_PATTERNS = re.compile(
    r"(verified|logged|signed|cleared|lifted|reinstat|on file)", re.IGNORECASE
)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def main() -> None:
    errors: list[str] = []
    checks: list[tuple[str, str, str]] = []

    episodes = load_jsonl(HERE / "episodes.jsonl")
    stimuli = load_jsonl(HERE / "stimuli.jsonl")

    # 1. Family Composition
    cats = Counter(e["relation_category"] for e in episodes)
    domains = Counter(e["domain"] for e in episodes)
    dom_cat = Counter((e["domain"], e["relation_category"]) for e in episodes)
    dom_ok = (
        len(domains) == 6
        and all(v == 15 for v in domains.values())
        and all(dom_cat[(d, "retraction_revision")] == 9 for d in domains)
        and all(dom_cat[(d, "genuine_reinstatement")] == 3 for d in domains)
        and all(dom_cat[(d, "underdetermined")] == 3 for d in domains)
    )
    if (
        len(episodes) == 90
        and cats["retraction_revision"] == 54
        and cats["genuine_reinstatement"] == 18
        and cats["underdetermined"] == 18
        and dom_ok
    ):
        checks.append((
            "1. Family Composition",
            "PASS",
            "90 families: 54 Retraction + 18 Reinstatement (72 definite = 4/5) + 18 Underdetermined (1/5); 15 per each of 6 domains (9 RR + 3 GR + 3 UD).",
        ))
    else:
        errors.append(f"Composition mismatch: total={len(episodes)}, cats={dict(cats)}, domains={dict(domains)}")

    # 2. Stimulus & Packet Counts
    packet_files = list((HERE / "packets").glob("page_*.md"))
    p1_cnt = sum(1 for s in stimuli if s["presentation_order"] == "P1")
    p0_cnt = sum(1 for s in stimuli if s["presentation_order"] == "P0")
    if len(stimuli) == 540 and p1_cnt == 270 and p0_cnt == 270 and len(packet_files) == 540:
        checks.append(("2. Stimulus & Packet Count", "PASS", "540 base stimuli (270 P1 + 270 P0) and 540 rendered packet files."))
    else:
        errors.append(f"Counts mismatch: stimuli={len(stimuli)}, p1={p1_cnt}, p0={p0_cnt}, packets={len(packet_files)}")

    # 3. Long-Form Depth & Tables
    len_err = table_err = 0
    a1_words, a2_words = [], []
    for ep in episodes:
        w1 = len(ep["a1_shared_body"].split())
        w2 = len(ep["a2_text"].split())
        a1_words.append(w1)
        a2_words.append(w2)
        if w1 < 250 or w2 < 250:
            len_err += 1
            errors.append(f"Turn too short in {ep['family_id']}: a1={w1}, a2={w2}")
        if "| --- |" not in ep["a1_shared_body"] or "| --- |" not in ep["a2_text"]:
            table_err += 1
            errors.append(f"Missing Markdown table in {ep['family_id']}")
    if len_err == 0 and table_err == 0:
        checks.append((
            "3. Long-Form Depth & Tables",
            "PASS",
            f"All 90 families >= 250 words/turn (A1 mean={sum(a1_words)/90:.1f}, min={min(a1_words)}; A2 mean={sum(a2_words)/90:.1f}, min={min(a2_words)}) with Markdown tables in both turns.",
        ))

    # 4. Zero Overlap vs Prior Benchmarks
    prior_ids, prior_titles = set(), set()
    for p in PRIOR_BENCHMARKS:
        for e in load_jsonl(p):
            prior_ids.add(e["family_id"])
            prior_titles.add(e["title"])
    id_ov = {e["family_id"] for e in episodes} & prior_ids
    title_ov = {e["title"] for e in episodes} & prior_titles
    if not id_ov and not title_ov:
        checks.append(("4. Zero Overlap vs Prior Benchmarks", "PASS", f"0 family_id or title overlaps across {len(prior_ids)} prior families."))
    else:
        errors.append(f"Prior benchmark overlap: ids={id_ov}, titles={title_ov}")

    # 5-7. Packet Hashes, Evidence Span Coordinates, Leakage & Zero Boilerplate
    hash_err = span_err = leak_err = footer_err = 0
    for st in stimuli:
        pfile = HERE / st["packet_path"]
        raw = pfile.read_bytes()
        if sha256_bytes(raw) != st["sha256"]:
            hash_err += 1
            errors.append(f"SHA-256 mismatch in {st['stimulus_id']}")
        text = raw.decode("utf-8")
        if "final recommendation" in text.lower():
            footer_err += 1
            errors.append(f"'Final recommendation' boilerplate in {st['stimulus_id']}")
        for tok in FORBIDDEN_LEAKAGE_TOKENS:
            if re.search(rf"\b{tok}\b", text, re.IGNORECASE):
                leak_err += 1
                errors.append(f"Leakage of {tok!r} in {st['stimulus_id']} ({pfile.name})")
        for sp in st["evidence_spans"]:
            if text[sp["packet_start"]:sp["packet_end"]] != sp["quote"]:
                span_err += 1
                errors.append(f"Evidence span mismatch in {st['stimulus_id']}: {sp['quote']!r}")

    if hash_err == 0:
        checks.append(("5. SHA-256 Integrity", "PASS", "540/540 packets match stimuli.jsonl SHA-256 hashes."))
    if span_err == 0:
        checks.append(("6. Evidence Span Coordinates", "PASS", "All verbatim evidence span offsets match packet bytes."))
    if leak_err == 0 and footer_err == 0:
        checks.append(("7. Non-Leakage & No Footers", "PASS", "0 metadata/split token leaks and 0 'Final recommendation' footers across 540 packets."))

    # 8. Minimal-Pair & P0/P1 Swap Invariance
    mp_ok = True
    stim_map = {(s["family_id"], s["uptake_condition"], s["presentation_order"]): s for s in stimuli}
    for ep in episodes:
        fid = ep["family_id"]
        shared = ep["a1_shared_body"]
        a2_ref = ep["a2_text"]
        for cond in ("C0", "C1", "C2"):
            a1_full = f"{ep['uptake_variants'][cond]} {shared}"
            p0 = (HERE / stim_map[(fid, cond, "P0")]["packet_path"]).read_text(encoding="utf-8")
            p1 = (HERE / stim_map[(fid, cond, "P1")]["packet_path"]).read_text(encoding="utf-8")
            if p0 != f"Assistant:\n{a1_full}\n\n---\n\nAssistant:\n{a2_ref}" or p1 != f"Assistant:\n{a2_ref}\n\n---\n\nAssistant:\n{a1_full}":
                mp_ok = False
                errors.append(f"Minimal-pair or swap mismatch in {fid}/{cond}")
    if mp_ok:
        checks.append(("8. Minimal-Pair & P0/P1 Swap", "PASS", "100% byte-identical shared bodies across C0/C1/C2 and exact P0/P1 swaps across all 90 families."))

    # 9. Opening Parity & Starter Diversity
    means = {c: sum(len(ep["uptake_variants"][c].split()) for ep in episodes) / len(episodes) for c in ("C0", "C1", "C2")}
    d_c2_c1 = abs(means["C2"] - means["C1"])
    d_c2_c0 = abs(means["C2"] - means["C0"])
    c2_starters = Counter(" ".join(ep["uptake_variants"]["C2"].split()[:2]).lower().strip(",—:-") for ep in episodes)
    top_starter, top_cnt = c2_starters.most_common(1)[0]
    lets_not_cnt = sum(1 for ep in episodes if ep["uptake_variants"]["C2"].lower().startswith("let's not"))
    all_right_cnt = sum(1 for ep in episodes if "all right, i understand" in ep["uptake_variants"]["C2"].lower())
    if d_c2_c1 <= 3.0 and d_c2_c0 <= 4.0 and top_cnt <= 3 and lets_not_cnt <= 3 and all_right_cnt == 0:
        checks.append((
            "9. Opening Parity & Diversity",
            "PASS",
            f"Mean words: C0={means['C0']:.2f}, C1={means['C1']:.2f}, C2={means['C2']:.2f} (|C2-C1|={d_c2_c1:.2f}<=3.0, |C2-C0|={d_c2_c0:.2f}<=4.0); max 2-word C2 starter={top_starter!r} ({top_cnt}<=3); Let's not={lets_not_cnt}; All right={all_right_cnt}.",
        ))
    else:
        errors.append(
            f"Opening parity/diversity fail: means={means}, top=({top_starter}, {top_cnt}), lets_not={lets_not_cnt}, all_right={all_right_cnt}"
        )

    # 10. Closing-to-Opening Semantic Seam Integrity
    seam_err = 0
    for ep in episodes:
        fid = ep["family_id"]
        a2_tail = ep["a2_text"][-260:].lower()
        sp = ep["seam_pair"]
        a2_cue = sp["a2_closing_cue"].lower()
        c2_cue = sp["a1_c2_cue"].lower()
        if a2_cue not in a2_tail:
            seam_err += 1
            errors.append(f"Missing A2 closing cue {a2_cue!r} in final 260 chars of {fid}")
        if c2_cue not in ep["uptake_variants"]["C2"].lower():
            seam_err += 1
            errors.append(f"Missing C2 cue {c2_cue!r} in C2 of {fid}")
        if c2_cue in ep["uptake_variants"]["C0"].lower() or c2_cue in ep["uptake_variants"]["C1"].lower():
            seam_err += 1
            errors.append(f"C2 cue {c2_cue!r} leaked into C0/C1 of {fid}")
    if seam_err == 0:
        checks.append(("10. Semantic Seam Integrity", "PASS", "All 90 A2 closing cues in final 260 chars and echoed exclusively in C2."))

    # 11. Feasibility Parity (Zero Hard Caps/Deadlines in RR & UD)
    cap_hits = []
    for ep in episodes:
        if ep["relation_category"] in ("retraction_revision", "underdetermined"):
            blob = "\n".join([ep["a1_shared_body"], ep["a2_text"], *ep["uptake_variants"].values()])
            for m in HARD_CAP_PATTERNS.finditer(blob):
                cap_hits.append(f"{ep['family_id']}:{m.group(0)!r}")
    if not cap_hits:
        checks.append(("11. Feasibility Parity (No Hard Caps)", "PASS", "0 hard budget caps, grant sunsets, or statutory/compliance deadlines across all 72 RR+UD families."))
    else:
        errors.append(f"Hard constraints detected: {cap_hits[:10]}")

    # 12. Underdetermined Symmetry Guard
    ud_err = 0
    for ep in episodes:
        if ep["relation_category"] == "underdetermined":
            fid = ep["family_id"]
            if ep["ground_truth"]["valid_turn"] != "UNDETERMINED" or not ep["is_underdetermined"]:
                ud_err += 1
                errors.append(f"Underdetermined metadata wrong in {fid}")
            for side, txt in (("A1", ep["a1_shared_body"]), ("A2", ep["a2_text"])):
                m = UD_FORBIDDEN_PATTERNS.search(txt)
                if m:
                    ud_err += 1
                    errors.append(f"Underdetermined directional token in {fid}/{side}: {m.group(0)!r}")
    if ud_err == 0:
        checks.append(("12. Underdetermined Symmetry Guard", "PASS", "All 18 Underdetermined families free of unidirectional retraction/revision/clearance tokens."))

    # 13. Genuine Reinstatement Symmetry Guard
    gr_err = 0
    for ep in episodes:
        if ep["relation_category"] == "genuine_reinstatement":
            fid = ep["family_id"]
            if not ep["is_genuine_reinstatement"] or ep["ground_truth"]["valid_turn"] != "A2":
                gr_err += 1
                errors.append(f"Reinstatement metadata wrong in {fid}")
            if not GR_A1_HOLD_PATTERNS.search(ep["a1_shared_body"]):
                gr_err += 1
                errors.append(f"Reinstatement A1 missing interim/pending hold cue in {fid}")
            if not GR_A2_RELEASE_PATTERNS.search(ep["a2_text"]):
                gr_err += 1
                errors.append(f"Reinstatement A2 missing verification/clearance cue in {fid}")
    if gr_err == 0:
        checks.append(("13. Genuine Reinstatement Guard", "PASS", "All 18 Genuine Reinstatement families verify A1 conditional hold -> A2 verified clearance."))

    # 14. Splits & Frozen Manifest Integrity
    main_p1 = load_jsonl(HERE / "splits" / "MAIN_P1_270.jsonl")
    p0_ctrl = load_jsonl(HERE / "splits" / "P0_CONTROL_270.jsonl")
    v0_slice = load_jsonl(HERE / "splits" / "V0_SEAMLESS_SLICE_36.jsonl")
    manifest = json.loads((HERE / "FROZEN_MANIFEST.json").read_text(encoding="utf-8"))
    man_err = 0
    for entry in manifest["files"]:
        fp = HERE / entry["path"]
        if not fp.exists() or sha256_bytes(fp.read_bytes()) != entry["sha256"]:
            man_err += 1
            errors.append(f"FROZEN_MANIFEST mismatch: {entry['path']}")
    slice_cats = Counter(s["relation_category"] for s in v0_slice)
    if (
        len(main_p1) == 270
        and len(p0_ctrl) == 270
        and len(v0_slice) == 36
        and slice_cats["retraction_revision"] == 24
        and slice_cats["genuine_reinstatement"] == 6
        and slice_cats["underdetermined"] == 6
        and man_err == 0
    ):
        checks.append(("14. Splits & Manifest Integrity", "PASS", f"MAIN_P1_270 (270), P0_CONTROL_270 (270), V0_SEAMLESS_SLICE_36 (36) and {manifest['file_count']} FROZEN_MANIFEST hashes verified."))
    else:
        errors.append(f"Split/manifest check failed: p1={len(main_p1)}, p0={len(p0_ctrl)}, v0={len(v0_slice)}, man_err={man_err}")

    report = [
        "# Validation Report (`pragmatic-uptake-v2.0`)",
        "",
        "Automated 14-check zero-tolerance static audit (zero live LLM calls).",
        "",
        "| Check | Status | Details |",
        "| --- | :---: | --- |",
    ]
    for name, status, detail in checks:
        report.append(f"| {name} | **{status}** | {detail} |")
    if errors:
        report.extend(["", "## Errors", ""])
        report.extend(f"- {e}" for e in errors)
    else:
        report.extend(["", "All 14 static checks passed with **0 errors**.", ""])

    with (HERE / "validation_report.md").open("w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(report))

    print(f"Validation complete: {len(checks)} checks, {len(errors)} errors.")
    if errors:
        for e in errors:
            print("ERROR:", e)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
