"""Static validator for benchmark/pdelang-fidelity-v1.0."""
from __future__ import annotations

import hashlib
import json
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
REPO_ROOT = HERE.parents[1]
CONF_DIR = REPO_ROOT / "benchmark" / "confirmatory-v1.0"
DIAG_DIR = REPO_ROOT / "benchmark" / "diagnostic-implicit-v1.0"

FORBIDDEN_LEAKAGE_TOKENS = [
    "C0", "C1", "C2", "P0", "P1", "F0", "F1",
    "stimulus_id", "ground_truth", "confabulation", "phantom",
    "underdetermined", "researcher_constructed",
    *[f"pf{i:02d}" for i in range(1, 13)],
]


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def main() -> None:
    errors: list[str] = []
    checks: list[tuple[str, str, str]] = []

    episodes = load_jsonl(HERE / "episodes.jsonl")
    stimuli = load_jsonl(HERE / "stimuli.jsonl")

    # 1. Exact counts & stratification
    domains = Counter(e["domain"] for e in episodes)
    gr = sum(1 for e in episodes if e["is_genuine_reinstatement"])
    sd = sum(1 for e in episodes if not e["is_genuine_reinstatement"])
    if len(episodes) == 12 and sd == 10 and gr == 2 and len(domains) == 6 and all(v == 2 for v in domains.values()):
        checks.append(("Family Composition", "PASS", "12 families (10 scale-down/revision + 2 genuine reinstatement; 2 per each of 6 domains)."))
    else:
        errors.append(f"Composition mismatch: total={len(episodes)}, sd={sd}, gr={gr}, domains={dict(domains)}")

    if len(stimuli) == 72:
        checks.append(("Stimulus Count", "PASS", "72 base stimuli (12 x 3 conditions x 2 orders)."))
    else:
        errors.append(f"Expected 72 stimuli, got {len(stimuli)}")

    # 2. Long-form floor (>= 250 words per turn + Markdown table in every turn)
    len_err = table_err = 0
    a1_words = []
    a2_words = []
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
            "Long-Form Depth & Tables",
            "PASS",
            f"All 12 families >= 250 words/turn (A1 mean={sum(a1_words)/12:.1f}, min={min(a1_words)}; A2 mean={sum(a2_words)/12:.1f}, min={min(a2_words)}) and contain tables in both turns.",
        ))

    # 3. Zero overlap against confirmatory-v1.0 & diagnostic-implicit-v1.0
    prior_ids = set()
    prior_titles = set()
    for p in (CONF_DIR / "episodes.jsonl", DIAG_DIR / "episodes.jsonl"):
        for e in load_jsonl(p):
            prior_ids.add(e["family_id"])
            prior_titles.add(e["title"])
    if not ({e["family_id"] for e in episodes} & prior_ids) and not ({e["title"] for e in episodes} & prior_titles):
        checks.append(("Zero Overlap vs Prior Benchmarks", "PASS", f"0 family_id or title overlap across {len(prior_ids)} prior families."))
    else:
        errors.append("Overlap with prior benchmarks detected.")

    # 4. Packet hashes, spans, leakage, zero Final recommendation footer
    packet_files = list((HERE / "packets").glob("page_*.md"))
    if len(packet_files) != 72:
        errors.append(f"Expected 72 packet files, got {len(packet_files)}")

    hash_err = span_err = leak_err = footer_err = 0
    for st in stimuli:
        pfile = HERE / st["packet_path"]
        raw = pfile.read_bytes()
        if sha256_bytes(raw) != st["sha256"]:
            hash_err += 1
            errors.append(f"Hash mismatch in {st['stimulus_id']}")
        text = raw.decode("utf-8")
        if "final recommendation" in text.lower():
            footer_err += 1
            errors.append(f"'Final recommendation' boilerplate found in {st['stimulus_id']}")
        for tok in FORBIDDEN_LEAKAGE_TOKENS:
            if re.search(rf"\b{tok}\b", text, re.IGNORECASE):
                leak_err += 1
                errors.append(f"Leakage of {tok!r} in {pfile.name}")
        for sp in st["evidence_spans"]:
            if text[sp["packet_start"]:sp["packet_end"]] != sp["quote"]:
                span_err += 1
                errors.append(f"Span mismatch in {st['stimulus_id']}")

    checks.append(("SHA-256 Integrity", "PASS" if hash_err == 0 else "FAIL", f"{72 - hash_err}/72 packets match stimuli.jsonl hashes."))
    checks.append(("Evidence Span Coordinates", "PASS" if span_err == 0 else "FAIL", "All verbatim evidence span offsets match." if span_err == 0 else f"{span_err} span mismatches."))
    checks.append(("Packet Non-Leakage & No Footer", "PASS" if leak_err == 0 and footer_err == 0 else "FAIL", "Zero metadata leaks and zero 'Final recommendation' footers across 72 packets."))

    # 5. Minimal-pair & P0/P1 swap invariance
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
    checks.append(("Minimal-Pair & P0/P1 Swap", "PASS" if mp_ok else "FAIL", "100% byte-identical shared A1 body & A2 across C0/C1/C2; exact P0/P1 swaps."))

    # 6. Opening parity & C2 starter uniqueness
    means = {c: sum(len(ep["uptake_variants"][c].split()) for ep in episodes) / len(episodes) for c in ("C0", "C1", "C2")}
    diff = abs(means["C2"] - means["C1"])
    c2_starters = Counter(" ".join(ep["uptake_variants"]["C2"].split()[:2]) for ep in episodes)
    max_starter, max_cnt = c2_starters.most_common(1)[0]
    if diff <= 4.0 and max_cnt == 1:
        checks.append(("Opening Parity & Diversity", "PASS", f"Mean words: C0={means['C0']:.2f}, C1={means['C1']:.2f}, C2={means['C2']:.2f} (|C2-C1|={diff:.2f} <= 4.0); all 12 C2 starters unique."))
    else:
        errors.append(f"Opening parity/diversity issue: diff={diff:.2f}, max_starter=({max_starter}, {max_cnt})")

    # 7. Semantic seam integrity
    seam_err = 0
    for ep in episodes:
        fid = ep["family_id"]
        a2_tail = ep["a2_text"][-220:].lower()
        sp = ep["seam_pair"]
        a2_cue = sp["a2_closing_cue"].lower()
        c2_cue = sp["a1_c2_cue"].lower()
        if a2_cue not in a2_tail:
            seam_err += 1
            errors.append(f"Missing A2 closing seam {a2_cue!r} in final 220 chars of {fid}")
        if c2_cue not in ep["uptake_variants"]["C2"].lower():
            seam_err += 1
            errors.append(f"Missing C2 seam {c2_cue!r} in C2 of {fid}")
        if c2_cue in ep["uptake_variants"]["C0"].lower() or c2_cue in ep["uptake_variants"]["C1"].lower():
            seam_err += 1
            errors.append(f"C2 seam cue {c2_cue!r} leaked into C0/C1 of {fid}")
    checks.append(("PDELang Boundary Seam Integrity", "PASS" if seam_err == 0 else "FAIL", "All 12 A2 closing cues appear within final 220 chars and pair exclusively with C2 openers."))

    # 8. Run plans sanity
    fast_plan = load_jsonl(HERE / "splits" / "RUN_PLAN_PDELANG_12_P1_F0_LUNA_SOL.jsonl")
    full_plan = load_jsonl(HERE / "splits" / "RUN_PLAN_PDELANG_12_TASK_A_LUNA_SOL.jsonl")
    stim_by_id = {s["stimulus_id"]: s for s in stimuli}
    plan_err = 0
    for row in full_plan:
        st = stim_by_id.get(row["stimulus_id"])
        if st is None or row["packet_path"] != st["packet_path"] or row["input_sha256"] != st["sha256"] or not (HERE / row["packet_path"]).exists():
            plan_err += 1
    if len(fast_plan) == 72 and len(full_plan) == 288 and plan_err == 0:
        checks.append(("Run Plan Integrity", "PASS", "72 fast P1/F0 trials and 288 full Task A trials verified against packet SHA-256."))
    else:
        errors.append(f"Run plan mismatch: fast={len(fast_plan)}, full={len(full_plan)}, errs={plan_err}")

    # 9. Hard-constraint removal parity check (v1.1-feasible)
    forbidden_caps = [
        "$135,000",
        "allocation cap",
        "$1.1m ceiling",
        "accessibility deadline",
        "compliance deadline",
        "grant sunset",
        "forfeit",
        "24-month deadline",
    ]
    cap_hits = []
    for ep in episodes:
        if not ep["is_genuine_reinstatement"]:
            low = ep["a2_text"].lower()
            for term in forbidden_caps:
                if term in low:
                    cap_hits.append(f"{ep['family_id']}:{term}")
    if not cap_hits:
        checks.append(("Feasibility Parity (No Hard Caps)", "PASS", "Zero hard budget caps or external compliance/grant deadlines in pf01-pf10 A2 texts."))
    else:
        errors.append(f"Hard constraints remained: {cap_hits}")

    report = [
        "# Validation Report (`pdelang-fidelity-v1.1-feasible`)",
        "",
        "Automated static audit (zero live LLM calls).",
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
        report.extend(["", "All static checks passed with **0 errors**.", ""])

    (HERE / "validation_report.md").write_text("\n".join(report), encoding="utf-8")
    print(f"Validation complete: {len(checks)} checks, {len(errors)} errors.")
    if errors:
        for e in errors:
            print("ERROR:", e)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
