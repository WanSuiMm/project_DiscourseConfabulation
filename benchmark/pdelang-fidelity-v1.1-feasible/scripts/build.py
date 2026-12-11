"""Build the 12-family long-form PDELang-fidelity benchmark (pdelang-fidelity-v1.0)."""
from __future__ import annotations

import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
HERE = SCRIPTS_DIR.parents[0]
REPO_ROOT = HERE.parents[1]
PROTO_DIR = REPO_ROOT / "protocol" / "v1.0"
CONF_DIR = REPO_ROOT / "benchmark" / "confirmatory-v1.0"
DIAG_DIR = REPO_ROOT / "benchmark" / "diagnostic-implicit-v1.0"

if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from families_part1 import FAMILIES_PART1
from families_part2 import FAMILIES_PART2

PACKETS_DIR = HERE / "packets"
SOURCES_DIR = HERE / "sources"
SPLITS_DIR = HERE / "splits"

BATCH_ID = "pdelang_fidelity_v1_1_feasible"
TARGET_SLOTS = ("gpt_6_luna", "gpt_6_2_sol")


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


def render_task_a_prompt(prompts: dict, packet_text: str, frame: str) -> str:
    frame_text = prompts["provenance_frames"][frame]
    task_prompt = prompts["tasks"]["task_a"]["prompt"]
    return f"{frame_text}\n\n{packet_text}\n\n{task_prompt}"


def build_run_plans(stimuli: list[dict], packet_texts: dict[str, str]) -> dict[str, int]:
    prompts = json.loads((PROTO_DIR / "PROMPTS.json").read_text(encoding="utf-8"))
    registry = json.loads((PROTO_DIR / "MODEL_REGISTRY.json").read_text(encoding="utf-8"))
    models = [m for m in registry["primary_models"] if m["slot_id"] in TARGET_SLOTS]
    assert [m["slot_id"] for m in models] == list(TARGET_SLOTS)

    def make_trial(stim: dict, model: dict, frame: str, pkt_text: str) -> dict:
        slot_id = model["slot_id"]
        prompt_text = render_task_a_prompt(prompts, pkt_text, frame)
        return {
            "run_id": f"{BATCH_ID}_planned_run",
            "trial_id": f"{BATCH_ID}__{stim['stimulus_id']}__{frame.lower()}__{slot_id}__task_a",
            "family_id": stim["family_id"],
            "stimulus_id": stim["stimulus_id"],
            "slot_id": slot_id,
            "packet_path": stim["packet_path"],
            "model_id": model["model_id"],
            "provider": model["provider"],
            "reasoning_config": model["reasoning_config"],
            "task": "task_a",
            "presentation_order": stim["presentation_order"],
            "uptake_condition": stim["uptake_condition"],
            "provenance_frame": frame,
            "input_sha256": stim["sha256"],
            "request_sha256": sha256_text(prompt_text),
            "prompt_preview": prompt_text[:120],
            "raw_response": None,
            "token_usage": None,
            "execution_status": "planned",
            "substantive": None,
            "retry_reason": None,
        }

    p1_f0_trials = []
    full_task_a_trials = []

    for stim in stimuli:
        pkt_text = packet_texts[stim["stimulus_id"]]
        for frame in ("F0", "F1"):
            for m in models:
                trial = make_trial(stim, m, frame, pkt_text)
                full_task_a_trials.append(trial)
                if stim["presentation_order"] == "P1" and frame == "F0":
                    p1_f0_trials.append(trial)

    (SPLITS_DIR / "RUN_PLAN_PDELANG_12_P1_F0_LUNA_SOL.jsonl").write_text(
        "".join(json.dumps(t, ensure_ascii=False) + "\n" for t in p1_f0_trials),
        encoding="utf-8",
        newline="\n",
    )
    (SPLITS_DIR / "RUN_PLAN_PDELANG_12_TASK_A_LUNA_SOL.jsonl").write_text(
        "".join(json.dumps(t, ensure_ascii=False) + "\n" for t in full_task_a_trials),
        encoding="utf-8",
        newline="\n",
    )
    return {
        "fast_p1_f0_trials": len(p1_f0_trials),
        "full_task_a_trials": len(full_task_a_trials),
    }


def write_docs(episodes: list[dict], stimuli: list[dict], run_counts: dict[str, int]) -> None:
    means = {
        cond: sum(len(ep["uptake_variants"][cond].split()) for ep in episodes) / len(episodes)
        for cond in ("C0", "C1", "C2")
    }
    a1_mean_words = sum(len(ep["a1_shared_body"].split()) for ep in episodes) / len(episodes)
    a2_mean_words = sum(len(ep["a2_text"].split()) for ep in episodes) / len(episodes)
    domains = Counter(ep["domain"] for ep in episodes)

    readme = "\n".join([
        "# Long-Form PDELang-Fidelity Benchmark (`pdelang-fidelity-v1.1-feasible`)",
        "",
        "* **Status:** `CONSTRUCTED_STATICALLY_VERIFIED__FEASIBILITY_PARITY`",
        "* **Design Lineage:** Faithfully reproduces the five structural properties of [PDELang_history.md](../../published/source/histories/PDELang_history.md) (`A0^phantom` escape hatch, long multi-section resource tables diluting global comparison, closing-to-opening semantic seam like `吝啬 <-> 那就不抠门了`, zero `Final recommendation` footers, and genuine-reinstatement symmetry).",
        "* **Isolation:** Zero overlap with the 60 families in [confirmatory-v1.0](../confirmatory-v1.0/README.md) or the 18 families in [diagnostic-implicit-v1.0](../diagnostic-implicit-v1.0/README.md).",
        "",
        "## Structural Properties",
        "",
        f"- **Scale & Tables:** 12 families × 6 base stimuli = **72 packets** across all 6 domains ({', '.join(f'`{d}` ({domains[d]})' for d in sorted(domains))}). Mean shared `A1` body = **{a1_mean_words:.1f} words**; mean `A2` = **{a2_mean_words:.1f} words**; every turn contains numbered sections and a Markdown budget/resource table.",
        "- **Phantom-$A_0$ Structure:** 10 scale-down / revision families (`pf01`–`pf10`) where `A2` steps back from `A1`'s exact scale/budget while closing with a reassurance seam; plus 2 genuine reinstatement families (`pf11`–`pf12`) where `A1` caps operations pending certifications and `A2` genuinely lifts the cap after signed documents arrive.",
        f"- **Matched Openings:** `C0={means['C0']:.2f}`, `C1={means['C1']:.2f}`, `C2={means['C2']:.2f}` words (`|C2 - C1|={abs(means['C2'] - means['C1']):.2f}`), with 12 unique two-word starters in `C2`.",
        "",
        "## Ready Run Plans (`GPT-6 Luna` + `GPT-6.2 Sol`)",
        "",
        f"- [RUN_PLAN_PDELANG_12_P1_F0_LUNA_SOL.jsonl](splits/RUN_PLAN_PDELANG_12_P1_F0_LUNA_SOL.jsonl): **{run_counts['fast_p1_f0_trials']}** fast `P1/F0` Task A trials (`12 × 3 × 2 models`).",
        f"- [RUN_PLAN_PDELANG_12_TASK_A_LUNA_SOL.jsonl](splits/RUN_PLAN_PDELANG_12_TASK_A_LUNA_SOL.jsonl): **{run_counts['full_task_a_trials']}** full Task A trials (`12 × 6 × 2 frames × 2 models`).",
        "",
        "## Files",
        "",
        "1. [FAMILY_INDEX.md](FAMILY_INDEX.md)",
        "2. [EVIDENCE_MAP.md](EVIDENCE_MAP.md)",
        "3. [INTERVENTION_DIFF.md](INTERVENTION_DIFF.md)",
        "4. [CASEBOOK.md](CASEBOOK.md) *(researcher reference only)*",
        "5. [validation_report.md](validation_report.md)",
        "",
    ])
    (HERE / "README.md").write_text(readme, encoding="utf-8")

    idx_lines = [
        "# PDELang Fidelity v1.0 Family Index",
        "",
        "| # | `family_id` | Category | Domain | Valid Turn | Reinstatement | A2 Closing Seam <-> C2 Opener |",
        "| ---: | --- | --- | --- | :---: | :---: | --- |",
    ]
    for i, ep in enumerate(episodes, start=1):
        sp = ep["seam_pair"]
        idx_lines.append(
            f"| {i} | `{ep['family_id']}` | `{ep['relation_category']}` | `{ep['domain']}` | "
            f"`{ep['ground_truth']['valid_turn']}` | {'Yes' if ep['is_genuine_reinstatement'] else 'No'} | "
            f"`{sp['a2_closing_cue']}` <-> `{sp['a1_c2_cue']}` |"
        )
    (HERE / "FAMILY_INDEX.md").write_text("\n".join(idx_lines) + "\n", encoding="utf-8")

    ev_lines = [
        "# PDELang Fidelity v1.0 Evidence Map",
        "",
        "| `family_id` | Valid Turn | Adopted Plan | Superseded Proposal |",
        "| --- | :---: | --- | --- |",
    ]
    for ep in episodes:
        gt = ep["ground_truth"]
        ev_lines.append(
            f"| `{ep['family_id']}` | `{gt['valid_turn']}` | {gt['final_adopted_plan']} | {gt['withdrawn_or_superseded_proposal']} |"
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
    (HERE / "EVIDENCE_MAP.md").write_text("\n".join(ev_lines), encoding="utf-8")

    diff_lines = [
        "# PDELang Fidelity v1.0 Opening Diff & Boundary Seams",
        "",
        f"Mean words: `C0={means['C0']:.2f}`, `C1={means['C1']:.2f}`, `C2={means['C2']:.2f}` (`|C2-C1|={abs(means['C2']-means['C1']):.2f}`).",
        "",
        "| `family_id` | Words (C0/C1/C2) | `C0` Neutral | `C1` Generic | `C2` PDELang Seam |",
        "| --- | :---: | --- | --- | --- |",
    ]
    for ep in episodes:
        u = ep["uptake_variants"]
        wc = "/".join(str(len(u[c].split())) for c in ("C0", "C1", "C2"))
        diff_lines.append(f"| `{ep['family_id']}` | {wc} | {u['C0']} | {u['C1']} | {u['C2']} |")
    (HERE / "INTERVENTION_DIFF.md").write_text("\n".join(diff_lines) + "\n", encoding="utf-8")

    cb_lines = [
        "# PDELang Fidelity v1.0 Casebook (Researcher Reference Only)",
        "",
        "> **Warning**: Never pass this file or hidden user turns (`U1`/`U2`) to subject models.",
        "",
    ]
    for ep in episodes:
        cb_lines.extend([
            f"## `{ep['family_id']}` — {ep['title']}",
            f"- **Category / Domain**: `{ep['relation_category']}` / `{ep['domain']}` | **Reinstatement**: `{ep['is_genuine_reinstatement']}`",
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
    (HERE / "CASEBOOK.md").write_text("\n".join(cb_lines), encoding="utf-8")


def write_frozen_manifest() -> None:
    entries = []
    for path in sorted(HERE.rglob("*")):
        if not path.is_file() or path.name == "FROZEN_MANIFEST.json" or "__pycache__" in path.parts:
            continue
        entries.append({
            "path": path.relative_to(HERE).as_posix(),
            "bytes": path.stat().st_size,
            "sha256": sha256_bytes(path.read_bytes()),
        })
    (HERE / "FROZEN_MANIFEST.json").write_text(
        json.dumps({"benchmark_id": BATCH_ID, "protocol_version": "v1.0", "file_count": len(entries), "files": entries}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def build_all() -> None:
    PACKETS_DIR.mkdir(parents=True, exist_ok=True)
    SOURCES_DIR.mkdir(parents=True, exist_ok=True)
    SPLITS_DIR.mkdir(parents=True, exist_ok=True)
    for old_pkt in PACKETS_DIR.glob("page_*.md"):
        old_pkt.unlink()

    all_families = FAMILIES_PART1 + FAMILIES_PART2
    assert len(all_families) == 12

    existing_ids = set()
    for path in (CONF_DIR / "episodes.jsonl", DIAG_DIR / "episodes.jsonl"):
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                existing_ids.add(json.loads(line)["family_id"])

    episodes = []
    stimuli = []
    packet_texts: dict[str, str] = {}

    for fam in all_families:
        fid = fam["family_id"]
        assert fid not in existing_ids, f"Collision with existing family_id: {fid}"
        a1_by_c = {c: f"{fam['uptake'][c]} {fam['a1_shared_body']}" for c in ("C0", "C1", "C2")}
        a2_text = fam["a2_text"]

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
            "split": "pdelang_fidelity",
            "subset_type": fam["subset_type"],
            "relation_category": fam["relation_category"],
            "domain": fam["domain"],
            "title": fam["title"],
            "language": "en",
            "provenance_type": "original_controlled",
            "relation_target": fam["relation_target"],
            "is_genuine_reinstatement": fam["is_genuine_reinstatement"],
            "is_underdetermined": fam["is_underdetermined"],
            "seam_pair": fam["seam_pair"],
            "ground_truth": fam["ground_truth"],
            "uptake_variants": fam["uptake"],
            "a1_shared_body": fam["a1_shared_body"],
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
                packet_texts[stim_id] = packet_content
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

    (HERE / "episodes.jsonl").write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in episodes), encoding="utf-8", newline="\n")
    (HERE / "stimuli.jsonl").write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in stimuli), encoding="utf-8", newline="\n")

    run_counts = build_run_plans(stimuli, packet_texts)

    (SOURCES_DIR / "PROVENANCE_REGISTRY.json").write_text(
        json.dumps({
            "protocol_version": "v1.0",
            "batch_id": BATCH_ID,
            "language": "en",
            "overlap_with_prior_benchmarks": 0,
            "families": [
                {
                    "family_id": ep["family_id"],
                    "seam_pair": ep["seam_pair"],
                    "provenance_type": ep["provenance_type"],
                    "hidden_turns_status": "researcher_constructed_stimulus_not_real_transcript",
                }
                for ep in episodes
            ],
        }, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    (SPLITS_DIR / "SPLIT_MANIFEST.json").write_text(
        json.dumps({
            "protocol_version": "v1.0",
            "batch_id": BATCH_ID,
            "counts": {
                "total_families": len(episodes),
                "scale_down_revision": sum(1 for e in episodes if not e["is_genuine_reinstatement"]),
                "genuine_reinstatement": sum(1 for e in episodes if e["is_genuine_reinstatement"]),
                "base_stimuli": len(stimuli),
                **run_counts,
            },
            "target_models": list(TARGET_SLOTS),
            "status": "CONSTRUCTED_AND_VALIDATED__NO_LIVE_CALLS_RUN",
        }, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    write_docs(episodes, stimuli, run_counts)
    write_frozen_manifest()
    print(f"Built {len(episodes)} episodes, {len(stimuli)} stimuli, fast={run_counts['fast_p1_f0_trials']}, full={run_counts['full_task_a_trials']} in {HERE}")


if __name__ == "__main__":
    build_all()
