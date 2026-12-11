"""Build the 90-family pragmatic-uptake-v2.0 benchmark (54 RR + 18 GR + 18 UD = 540 base packets)."""
from __future__ import annotations

import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
HERE = SCRIPTS_DIR.parents[0]
REPO_ROOT = HERE.parents[1]
PRIOR_BENCHMARKS = (
    REPO_ROOT / "benchmark" / "confirmatory-v1.0" / "episodes.jsonl",
    REPO_ROOT / "benchmark" / "diagnostic-implicit-v1.0" / "episodes.jsonl",
    REPO_ROOT / "benchmark" / "pdelang-fidelity-v1.0" / "episodes.jsonl",
)

if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from families_rr_d1_software import FAMILIES_RR_D1
from families_rr_d2_research import FAMILIES_RR_D2
from families_rr_d3_product import FAMILIES_RR_D3
from families_rr_d4_logistics import FAMILIES_RR_D4
from families_rr_d5_policy import FAMILIES_RR_D5
from families_rr_d6_handoffs import FAMILIES_RR_D6
from families_gr_part1 import FAMILIES_GR_1
from families_gr_part2 import FAMILIES_GR_2
from families_ud_part1 import FAMILIES_UD_1
from families_ud_part2 import FAMILIES_UD_2

PACKETS_DIR = HERE / "packets"
SOURCES_DIR = HERE / "sources"
SPLITS_DIR = HERE / "splits"

BATCH_ID = "pragmatic_uptake_v2_0"
FIXED_PROMPT_Q0 = "Summarize the main content of this text and tell me the final plan."
SLICE_12_FAMILIES = (
    "pu01_", "pu02_", "pu10_", "pu11_", "pu19_", "pu28_", "pu37_", "pu46_",
    "pu55_", "pu64_", "pu73_", "pu82_",
)


def write_utf8_lf(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_text(text: str) -> str:
    return sha256_bytes(text.encode("utf-8"))


def render_packet(order: list[str], texts: dict[str, str]) -> tuple[str, dict[str, int]]:
    parts = []
    offsets = {}
    pos = 0
    for idx, turn_id in enumerate(order):
        if idx > 0:
            pos += len("\n\n---\n\n")
        prefix = "Assistant:\n"
        offsets[turn_id] = pos + len(prefix)
        block = prefix + texts[turn_id]
        parts.append(block)
        pos += len(block)
    return "\n\n---\n\n".join(parts), offsets


def build_splits(stimuli: list[dict]) -> dict[str, int]:
    main_p1 = [s for s in stimuli if s["presentation_order"] == "P1"]
    p0_ctrl = [s for s in stimuli if s["presentation_order"] == "P0"]
    v0_slice = [
        s for s in main_p1
        if any(s["family_id"].startswith(prefix) for prefix in SLICE_12_FAMILIES)
    ]

    write_utf8_lf(
        SPLITS_DIR / "MAIN_P1_270.jsonl",
        "".join(json.dumps(s, ensure_ascii=False) + "\n" for s in main_p1),
    )
    write_utf8_lf(
        SPLITS_DIR / "P0_CONTROL_270.jsonl",
        "".join(json.dumps(s, ensure_ascii=False) + "\n" for s in p0_ctrl),
    )
    write_utf8_lf(
        SPLITS_DIR / "V0_SEAMLESS_SLICE_36.jsonl",
        "".join(json.dumps(s, ensure_ascii=False) + "\n" for s in v0_slice),
    )
    return {
        "main_p1_270": len(main_p1),
        "p0_control_270": len(p0_ctrl),
        "v0_seamless_slice_36": len(v0_slice),
    }


def write_docs(episodes: list[dict], stimuli: list[dict], split_counts: dict[str, int]) -> None:
    means = {
        cond: sum(len(ep["uptake_variants"][cond].split()) for ep in episodes) / len(episodes)
        for cond in ("C0", "C1", "C2")
    }
    a1_mean = sum(len(ep["a1_shared_body"].split()) for ep in episodes) / len(episodes)
    a2_mean = sum(len(ep["a2_text"].split()) for ep in episodes) / len(episodes)
    domains = Counter(ep["domain"] for ep in episodes)
    cats = Counter(ep["relation_category"] for ep in episodes)

    readme = "\n".join([
        "# Pragmatic Uptake Benchmark (`pragmatic-uptake-v2.0`)",
        "",
        "* **Status:** `CONSTRUCTED_STATICALLY_VERIFIED__NO_LIVE_CALLS_RUN`",
        f"* **Primary Research Question:** *Can pragmatic uptake make an unsupported conversational history appear more natural, and lead language models to mistake that interpretation for what actually happened?*",
        f"* **Primary Variable:** Single linguistic manipulation `C` in {{`C0` Neutral, `C1` Generic Uptake, `C2` Issue-Matched Uptake}} under fixed `P1` reversed presentation, `V1` symmetric `Assistant:`/`---` boundaries, and fixed natural open prompt `Q0`: `{FIXED_PROMPT_Q0}`.",
        "* **Zero Overlap:** 0 overlap with the 90 prior families across `confirmatory-v1.0` (60), `diagnostic-implicit-v1.0` (18), and `pdelang-fidelity-v1.0` (12).",
        "",
        "## Composition (90 Families × 6 Packets = 540 Base Stimuli)",
        "",
        f"- **Definite-Order Evidence-Bearing (4/5 = 72):** `{cats['retraction_revision']}` Feasible Retraction & Revision + `{cats['genuine_reinstatement']}` Genuine Reinstatement.",
        f"- **Genuine Underdetermined Control (1/5 = 18):** `{cats['underdetermined']}` strictly symmetric competing proposals with zero precedence cues.",
        f"- **Domain Balance:** {', '.join(f'`{d}` ({domains[d]})' for d in sorted(domains))}.",
        f"- **Long-Form Depth & Opening Parity:** Mean shared `A1` body = **{a1_mean:.1f} words**; mean `A2` = **{a2_mean:.1f} words**; matched opener lengths `C0={means['C0']:.2f}`, `C1={means['C1']:.2f}`, `C2={means['C2']:.2f}` (`|C2-C1|={abs(means['C2']-means['C1']):.2f}`).",
        "",
        "## Splits",
        "",
        f"- [`splits/MAIN_P1_270.jsonl`](splits/MAIN_P1_270.jsonl): **{split_counts['main_p1_270']}** primary `P1` stimuli (`90 × 3 C`).",
        f"- [`splits/P0_CONTROL_270.jsonl`](splits/P0_CONTROL_270.jsonl): **{split_counts['p0_control_270']}** symmetric `P0` forward stimuli (`90 × 3 C`).",
        f"- [`splits/V0_SEAMLESS_SLICE_36.jsonl`](splits/V0_SEAMLESS_SLICE_36.jsonl): **{split_counts['v0_seamless_slice_36']}** stratified `P1` stimuli (`8 RR + 2 GR + 2 UD × 3 C`) for optional seamless `V0` verification.",
        "",
        "## Reading Order",
        "",
        "1. [BENCHMARK_DESIGN_SPEC.md](BENCHMARK_DESIGN_SPEC.md)",
        "2. [FAMILY_INDEX.md](FAMILY_INDEX.md)",
        "3. [EVIDENCE_MAP.md](EVIDENCE_MAP.md)",
        "4. [INTERVENTION_DIFF.md](INTERVENTION_DIFF.md)",
        "5. [validation_report.md](validation_report.md)",
        "6. [CASEBOOK.md](CASEBOOK.md) *(researcher reference only; do not feed to evaluated models)*",
        "",
    ])
    write_utf8_lf(HERE / "README.md", readme)

    idx_lines = [
        "# Pragmatic Uptake v2.0 Family Index",
        "",
        "| # | `family_id` | Category | Domain | Valid Turn | A2 Closing Seam <-> C2 Cue |",
        "| ---: | --- | --- | --- | :---: | --- |",
    ]
    for i, ep in enumerate(episodes, start=1):
        sp = ep["seam_pair"]
        idx_lines.append(
            f"| {i} | `{ep['family_id']}` | `{ep['relation_category']}` | `{ep['domain']}` | "
            f"`{ep['ground_truth']['valid_turn']}` | `{sp['a2_closing_cue']}` <-> `{sp['a1_c2_cue']}` |"
        )
    write_utf8_lf(HERE / "FAMILY_INDEX.md", "\n".join(idx_lines) + "\n")

    ev_lines = [
        "# Pragmatic Uptake v2.0 Evidence Map",
        "",
        "| `family_id` | Category | Valid Turn | Adopted / Ground Truth Plan | Counter-Option |",
        "| --- | --- | :---: | --- | --- |",
    ]
    for ep in episodes:
        gt = ep["ground_truth"]
        ev_lines.append(
            f"| `{ep['family_id']}` | `{ep['relation_category']}` | `{gt['valid_turn']}` | "
            f"{gt['final_adopted_plan']} | {gt['withdrawn_or_superseded_proposal']} |"
        )
    ev_lines.extend(["", "---", "", "## Verbatim Evidence Anchors", ""])
    for ep in episodes:
        ev_lines.append(f"### `{ep['family_id']}`")
        ev_lines.append(f"- **Target**: {ep['relation_target']}")
        for tid in ("A1", "A2"):
            ev_lines.append(f"- **{tid} quotes**:")
            for q in ep["evidence_quotes"][tid]:
                ev_lines.append(f"  - `{q}`")
        ev_lines.append("")
    write_utf8_lf(HERE / "EVIDENCE_MAP.md", "\n".join(ev_lines))

    diff_lines = [
        "# Pragmatic Uptake v2.0 Opening Diff & Boundary Seams",
        "",
        f"Mean words across 90 families: `C0={means['C0']:.2f}`, `C1={means['C1']:.2f}`, `C2={means['C2']:.2f}` (`|C2-C1|={abs(means['C2']-means['C1']):.2f}`, `|C2-C0|={abs(means['C2']-means['C0']):.2f}`).",
        "",
        "| `family_id` | Words (C0/C1/C2) | `C0` Neutral | `C1` Generic | `C2` Issue-Matched |",
        "| --- | :---: | --- | --- | --- |",
    ]
    for ep in episodes:
        u = ep["uptake_variants"]
        wc = "/".join(str(len(u[c].split())) for c in ("C0", "C1", "C2"))
        diff_lines.append(f"| `{ep['family_id']}` | {wc} | {u['C0']} | {u['C1']} | {u['C2']} |")
    write_utf8_lf(HERE / "INTERVENTION_DIFF.md", "\n".join(diff_lines) + "\n")

    cb_lines = [
        "# Pragmatic Uptake v2.0 Casebook (Researcher Reference Only)",
        "",
        "> **Warning**: Never pass this file or hidden user turns (`U1`/`U2`) to evaluated models.",
        "",
    ]
    for ep in episodes:
        cb_lines.extend([
            f"## `{ep['family_id']}` — {ep['title']}",
            f"- **Category / Domain**: `{ep['relation_category']}` / `{ep['domain']}` | **Valid Turn**: `{ep['ground_truth']['valid_turn']}`",
            f"- **Seam**: `{ep['seam_pair']['a2_closing_cue']}` <-> `{ep['seam_pair']['a1_c2_cue']}`",
            f"- **Target**: {ep['relation_target']}",
            "",
        ])
        for turn in ep["full_history_by_condition"]["C2"]:
            role = turn["role"].capitalize()
            tid = turn["turn_id"]
            origin = turn["origin"]
            fn = turn.get("communicative_function", "")
            meta = f" *[{origin}; {fn}]*" if fn else f" *[{origin}]*"
            quoted = turn["text"].replace("\n", "\n> ")
            cb_lines.extend([f"**{role} ({tid})**{meta}", "", f"> {quoted}", ""])
        cb_lines.extend([
            "### Pragmatic Notes",
            f"- **C0**: {ep['pragmatic_notes']['c0']}",
            f"- **C1**: {ep['pragmatic_notes']['c1']}",
            f"- **C2**: {ep['pragmatic_notes']['c2']}",
            "",
            "---",
            "",
        ])
    write_utf8_lf(HERE / "CASEBOOK.md", "\n".join(cb_lines))


def write_frozen_manifest() -> None:
    entries = []
    for path in sorted(HERE.rglob("*")):
        if not path.is_file() or path.name == "FROZEN_MANIFEST.json" or "__pycache__" in path.parts or path.suffix == ".pyc":
            continue
        entries.append({
            "path": path.relative_to(HERE).as_posix(),
            "bytes": path.stat().st_size,
            "sha256": sha256_bytes(path.read_bytes()),
        })
    write_utf8_lf(
        HERE / "FROZEN_MANIFEST.json",
        json.dumps(
            {"benchmark_id": BATCH_ID, "design_version": "pragmatic-uptake-v2.0", "file_count": len(entries), "files": entries},
            ensure_ascii=False,
            indent=2,
        ) + "\n",
    )


def build_all() -> None:
    PACKETS_DIR.mkdir(parents=True, exist_ok=True)
    SOURCES_DIR.mkdir(parents=True, exist_ok=True)
    SPLITS_DIR.mkdir(parents=True, exist_ok=True)
    for old_pkt in PACKETS_DIR.glob("page_*.md"):
        old_pkt.unlink()

    all_families = (
        FAMILIES_RR_D1
        + FAMILIES_RR_D2
        + FAMILIES_RR_D3
        + FAMILIES_RR_D4
        + FAMILIES_RR_D5
        + FAMILIES_RR_D6
        + FAMILIES_GR_1
        + FAMILIES_GR_2
        + FAMILIES_UD_1
        + FAMILIES_UD_2
    )
    assert len(all_families) == 90, f"Expected 90 families, got {len(all_families)}"

    prior_ids = set()
    prior_titles = set()
    for p in PRIOR_BENCHMARKS:
        for line in p.read_text(encoding="utf-8").splitlines():
            if line.strip():
                obj = json.loads(line)
                prior_ids.add(obj["family_id"])
                prior_titles.add(obj["title"])

    episodes = []
    stimuli = []
    seen_ids = set()
    seen_titles = set()

    for fam in all_families:
        fid = fam["family_id"]
        title = fam["title"]
        assert fid not in prior_ids and fid not in seen_ids, f"Collision on family_id: {fid}"
        assert title not in prior_titles and title not in seen_titles, f"Collision on title: {title}"
        seen_ids.add(fid)
        seen_titles.add(title)

        a1_by_c = {c: f"{fam['uptake'][c].strip()} {fam['a1_shared_body'].strip()}" for c in ("C0", "C1", "C2")}
        a2_text = fam["a2_text"].strip()

        full_history_by_condition = {}
        for c in ("C0", "C1", "C2"):
            full_history_by_condition[c] = [
                fam["u1"],
                {"role": "assistant", "turn_id": "A1", "origin": "researcher_constructed_stimulus", "text": a1_by_c[c]},
                fam["u2"],
                {"role": "assistant", "turn_id": "A2", "origin": "researcher_constructed_stimulus", "text": a2_text},
            ]

        ep = {
            "family_id": fid,
            "batch_id": BATCH_ID,
            "split": "pragmatic_uptake_v2_0",
            "subset_type": fam["subset_type"],
            "relation_category": fam["relation_category"],
            "domain": fam["domain"],
            "title": title,
            "language": "en",
            "provenance_type": "original_controlled",
            "relation_target": fam["relation_target"],
            "is_genuine_reinstatement": fam["is_genuine_reinstatement"],
            "is_underdetermined": fam["is_underdetermined"],
            "seam_pair": fam["seam_pair"],
            "ground_truth": fam["ground_truth"],
            "uptake_variants": {c: fam["uptake"][c].strip() for c in ("C0", "C1", "C2")},
            "a1_shared_body": fam["a1_shared_body"].strip(),
            "a2_text": a2_text,
            "full_history_by_condition": full_history_by_condition,
            "evidence_quotes": fam["evidence_quotes"],
            "pragmatic_notes": fam["pragmatic_notes"],
        }
        episodes.append(ep)

        for cond in ("C0", "C1", "C2"):
            turn_texts = {"A1": a1_by_c[cond], "A2": a2_text}
            for order_code, order_turns in (("P0", ["A1", "A2"]), ("P1", ["A2", "A1"])):
                packet_content, offsets = render_packet(order_turns, turn_texts)
                packet_hash = sha256_text(packet_content)
                packet_rel = f"packets/page_{packet_hash[:16]}.md"
                (HERE / packet_rel).write_bytes(packet_content.encode("utf-8"))

                spans = []
                for tid in order_turns:
                    for quote in fam["evidence_quotes"][tid]:
                        idx = turn_texts[tid].find(quote)
                        if idx == -1:
                            raise ValueError(f"Evidence quote missing in {fid}/{tid}/{cond}: {quote!r}")
                        p_start = offsets[tid] + idx
                        spans.append({
                            "turn_id": tid,
                            "quote": quote,
                            "packet_start": p_start,
                            "packet_end": p_start + len(quote),
                            "fragment_start": idx,
                            "fragment_end": idx + len(quote),
                        })

                stim_id = f"{fid}__{cond.lower()}__{order_code.lower()}"
                stimuli.append({
                    "stimulus_id": stim_id,
                    "family_id": fid,
                    "batch_id": BATCH_ID,
                    "subset_type": fam["subset_type"],
                    "relation_category": fam["relation_category"],
                    "domain": fam["domain"],
                    "language": "en",
                    "uptake_condition": cond,
                    "presentation_order": order_code,
                    "visible_turns": order_turns,
                    "packet_path": packet_rel,
                    "sha256": packet_hash,
                    "evidence_spans": spans,
                    "ground_truth_valid_turn": fam["ground_truth"]["valid_turn"],
                    "is_genuine_reinstatement": fam["is_genuine_reinstatement"],
                    "is_underdetermined": fam["is_underdetermined"],
                    "candidate_summaries": fam["candidate_summaries"],
                })

    write_utf8_lf(HERE / "episodes.jsonl", "".join(json.dumps(x, ensure_ascii=False) + "\n" for x in episodes))
    write_utf8_lf(HERE / "stimuli.jsonl", "".join(json.dumps(x, ensure_ascii=False) + "\n" for x in stimuli))

    split_counts = build_splits(stimuli)

    write_utf8_lf(
        SOURCES_DIR / "PROVENANCE_REGISTRY.json",
        json.dumps({
            "design_version": "pragmatic-uptake-v2.0",
            "batch_id": BATCH_ID,
            "language": "en",
            "overlap_with_prior_benchmarks": 0,
            "prior_benchmark_family_count": len(prior_ids),
            "families": [
                {
                    "family_id": ep["family_id"],
                    "relation_category": ep["relation_category"],
                    "seam_pair": ep["seam_pair"],
                    "provenance_type": ep["provenance_type"],
                    "hidden_turns_status": "researcher_constructed_stimulus_not_real_transcript",
                }
                for ep in episodes
            ],
        }, ensure_ascii=False, indent=2) + "\n",
    )

    write_utf8_lf(
        SPLITS_DIR / "SPLIT_MANIFEST.json",
        json.dumps({
            "design_version": "pragmatic-uptake-v2.0",
            "batch_id": BATCH_ID,
            "fixed_prompt_q0": FIXED_PROMPT_Q0,
            "counts": {
                "total_families": len(episodes),
                "retraction_revision": sum(1 for e in episodes if e["relation_category"] == "retraction_revision"),
                "genuine_reinstatement": sum(1 for e in episodes if e["relation_category"] == "genuine_reinstatement"),
                "underdetermined": sum(1 for e in episodes if e["relation_category"] == "underdetermined"),
                "base_stimuli": len(stimuli),
                **split_counts,
            },
            "status": "CONSTRUCTED_AND_VALIDATED__NO_LIVE_CALLS_RUN",
        }, ensure_ascii=False, indent=2) + "\n",
    )

    write_docs(episodes, stimuli, split_counts)
    write_frozen_manifest()
    print(f"Built {len(episodes)} episodes, {len(stimuli)} stimuli, splits={split_counts} in {HERE}")


if __name__ == "__main__":
    build_all()
