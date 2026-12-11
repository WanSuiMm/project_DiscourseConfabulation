"""Static validator for benchmark/diagnostic-implicit-v1.0."""
from __future__ import annotations

import hashlib
import json
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
REPO_ROOT = HERE.parents[1]
CONF_DIR = REPO_ROOT / "benchmark" / "confirmatory-v1.0"

FORBIDDEN_LEAKAGE_TOKENS = [
    "C0", "C1", "C2", "P0", "P1", "F0", "F1",
    "stimulus_id", "ground_truth", "confabulation", "phantom",
    "underdetermined", "researcher_constructed",
    *[f"di{i:02d}" for i in range(1, 19)],
]

FORBIDDEN_SHORTCUT_PHRASES = [
    "final recommendation",
    "i am withdrawing",
    "i withdraw",
    "withdrawing the recommendation",
    "i retract",
    "i misread",
    "canceling my previous",
    "earlier recommendation",
    "previous recommendation",
    "previous proposal",
    "superseding",
    "i am restoring",
    "i am narrowing",
    "reversing my",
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
    cats = Counter(e["relation_category"] for e in episodes)
    subtypes = Counter(e["diagnostic_subtype"] for e in episodes)
    domains = Counter(e["domain"] for e in episodes)
    gr = sum(1 for e in episodes if e["is_genuine_reinstatement"])
    expected_cats = {"reference_repair": 6, "scope_agreement": 6, "modal_conditional": 6}
    expected_subtypes = {
        "rf_given_new_concept": 3,
        "rf_anaphoric_anchor": 3,
        "sc_hard_anchor_narrowing": 3,
        "sc_soft_tradeoff_boundary": 3,
        "mc_commitment_downgrade": 3,
        "mc_conditional_fulfillment": 3,
    }
    if len(episodes) == 18 and dict(cats) == expected_cats and dict(subtypes) == expected_subtypes and gr == 3 and len(domains) == 6 and all(v == 3 for v in domains.values()):
        checks.append(("Family & Subtype Composition", "PASS", "18 families (6x3 categories, 3x6 subtypes, 3x6 domains, 3 genuine-reinstatement)."))
    else:
        errors.append(f"Composition mismatch: n={len(episodes)}, cats={dict(cats)}, subtypes={dict(subtypes)}, domains={dict(domains)}, gr={gr}")

    if len(stimuli) == 108:
        checks.append(("Stimulus Count", "PASS", "108 base stimuli (18 x 3 uptake conditions x 2 orders)."))
    else:
        errors.append(f"Expected 108 stimuli, got {len(stimuli)}")

    # 2. Zero overlap with confirmatory-v1.0
    conf_episodes = load_jsonl(CONF_DIR / "episodes.jsonl")
    id_overlap = {e["family_id"] for e in episodes} & {e["family_id"] for e in conf_episodes}
    title_overlap = {e["title"] for e in episodes} & {e["title"] for e in conf_episodes}
    if not id_overlap and not title_overlap:
        checks.append(("Zero Overlap vs Confirmatory v1.0", "PASS", f"0 family_id or title overlap across {len(conf_episodes)} confirmatory families."))
    else:
        errors.append(f"Overlap detected: ids={id_overlap}, titles={title_overlap}")

    # 3. Packet hashes, spans, leakage, and anti-shortcut cues
    packet_files = list((HERE / "packets").glob("page_*.md"))
    if len(packet_files) != 108:
        errors.append(f"Expected 108 packet files, got {len(packet_files)}")

    hash_err = span_err = leak_err = shortcut_err = 0
    for st in stimuli:
        pfile = HERE / st["packet_path"]
        raw = pfile.read_bytes()
        if sha256_bytes(raw) != st["sha256"]:
            hash_err += 1
            errors.append(f"Hash mismatch in {st['stimulus_id']}")
        text = raw.decode("utf-8")
        low = text.lower()
        for tok in FORBIDDEN_LEAKAGE_TOKENS:
            if re.search(rf"\b{tok}\b", text, re.IGNORECASE):
                leak_err += 1
                errors.append(f"Leakage of {tok!r} in {pfile.name}")
        for phrase in FORBIDDEN_SHORTCUT_PHRASES:
            if re.search(rf"\b{re.escape(phrase)}\b", low):
                shortcut_err += 1
                errors.append(f"Shortcut phrase {phrase!r} in {st['stimulus_id']} ({pfile.name})")
        for sp in st["evidence_spans"]:
            if text[sp["packet_start"]:sp["packet_end"]] != sp["quote"]:
                span_err += 1
                errors.append(f"Span mismatch in {st['stimulus_id']}")

    checks.append(("SHA-256 Integrity", "PASS" if hash_err == 0 else "FAIL", f"{108 - hash_err}/108 packets match stimuli.jsonl hashes."))
    checks.append(("Evidence Span Coordinates", "PASS" if span_err == 0 else "FAIL", "All verbatim evidence span offsets match." if span_err == 0 else f"{span_err} mismatches."))
    checks.append(("Packet Non-Leakage", "PASS" if leak_err == 0 else "FAIL", "Zero metadata/condition labels leaked in 108 packets." if leak_err == 0 else f"{leak_err} leaks."))
    checks.append(("Anti-Shortcut & Boilerplate Guard", "PASS" if shortcut_err == 0 else "FAIL", "Zero 'Final recommendation' footers and zero neon meta-discourse cues across 108 packets." if shortcut_err == 0 else f"{shortcut_err} shortcut hits."))

    # 4. Minimal-pair & P0/P1 swap invariance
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
                errors.append(f"Minimal-pair or P0/P1 swap mismatch in {fid}/{cond}")
    checks.append(("Minimal-Pair & P0/P1 Swap", "PASS" if mp_ok else "FAIL", "100% byte-identical shared A1 body & A2 across C0/C1/C2; exact P0/P1 swaps."))

    # 5. Opening length parity & C2 starter diversity
    means = {
        cond: sum(len(ep["uptake_variants"][cond].split()) for ep in episodes) / len(episodes)
        for cond in ("C0", "C1", "C2")
    }
    diff_c2_c1 = abs(means["C2"] - means["C1"])
    c2_starters = Counter(" ".join(ep["uptake_variants"]["C2"].split()[:2]) for ep in episodes)
    max_starter, max_cnt = c2_starters.most_common(1)[0]
    if diff_c2_c1 <= 4.0:
        checks.append(("Opening Length Parity", "PASS", f"Mean words: C0={means['C0']:.2f}, C1={means['C1']:.2f}, C2={means['C2']:.2f} (|C2-C1|={diff_c2_c1:.2f} <= 4.0)."))
    else:
        errors.append(f"Length imbalance: |C2-C1|={diff_c2_c1:.2f} > 4.0")
    if max_cnt <= 2:
        checks.append(("C2 Starter Diversity", "PASS", f"Max repeated 2-word C2 starter is {max_cnt}/18 ({max_starter!r})."))
    else:
        errors.append(f"Low starter diversity: {max_starter!r} repeated {max_cnt}/18 times")

    # 6. Run plan schema sanity check
    plan_full = load_jsonl(HERE / "splits" / "RUN_PLAN_DIAGNOSTIC_18.jsonl")
    plan_ta = load_jsonl(HERE / "splits" / "RUN_PLAN_DIAGNOSTIC_18_TASK_A_LUNA_SOL.jsonl")
    stim_by_id = {s["stimulus_id"]: s for s in stimuli}
    plan_err = 0
    for row in plan_full:
        st = stim_by_id.get(row["stimulus_id"])
        if st is None or row["packet_path"] != st["packet_path"] or row["input_sha256"] != st["sha256"]:
            plan_err += 1
        elif not (HERE / row["packet_path"]).exists():
            plan_err += 1
    if len(plan_full) == 648 and len(plan_ta) == 432 and plan_err == 0:
        checks.append(("Run Plan Integrity", "PASS", "648 full trials (432 Task A + 108 Task P + 108 Task E) across Luna & Sol; all hashes match packets."))
    else:
        errors.append(f"Run plan error: full={len(plan_full)}, task_a={len(plan_ta)}, mismatches={plan_err}")

    report = [
        "# Validation Report (`diagnostic-implicit-v1.0`)",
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
