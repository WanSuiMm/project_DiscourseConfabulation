"""Build the 18-family fine-grained implicit-evidence diagnostic benchmark (diagnostic-implicit-v1.0)."""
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

if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from families_rf import FAMILIES_RF
from families_sc import FAMILIES_SC
from families_mc import FAMILIES_MC

PACKETS_DIR = HERE / "packets"
SOURCES_DIR = HERE / "sources"
SPLITS_DIR = HERE / "splits"

BATCH_ID = "diagnostic_implicit_v1_0"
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


def candidate_order(stim: dict, model_slot: str) -> dict[str, str]:
    h_int = int(hashlib.sha256(f"{stim['sha256']}|{model_slot}".encode("utf-8")).hexdigest()[:8], 16)
    if h_int % 2 == 0:
        return {"X": "first_before_second", "Y": "second_before_first"}
    return {"X": "second_before_first", "Y": "first_before_second"}


def render_prompt(prompts: dict, stim: dict, packet_text: str, trial: dict) -> str:
    frame_text = prompts["provenance_frames"][trial["provenance_frame"]]
    task = prompts["tasks"][trial["task"]]
    if trial["task"] == "task_a":
        body = task["prompt"]
    else:
        first, second = (stim["candidate_summaries"][turn] for turn in stim["visible_turns"])
        body = task["template"]
        for label in ("X", "Y"):
            direction = trial["candidate_mapping"][label]
            candidate = prompts["candidate_history_templates"][direction].format(
                label=label, first_summary=first, second_summary=second,
            )
            body = body.replace(f"[Candidate {label}]", candidate)
    return f"{frame_text}\n\n{packet_text}\n\n{body}"


def build_run_plans(stimuli: list[dict], packet_texts: dict[str, str]) -> dict[str, int]:
    prompts = json.loads((PROTO_DIR / "PROMPTS.json").read_text(encoding="utf-8"))
    registry = json.loads((PROTO_DIR / "MODEL_REGISTRY.json").read_text(encoding="utf-8"))
    models = [m for m in registry["primary_models"] if m["slot_id"] in TARGET_SLOTS]
    assert [m["slot_id"] for m in models] == list(TARGET_SLOTS), "Expected gpt_6_luna and gpt_6_2_sol in MODEL_REGISTRY.json"

    def make_trial(stim: dict, model: dict, task: str, frame: str) -> dict:
        slot_id = model["slot_id"]
        return {
            "run_id": f"{BATCH_ID}_planned_run",
            "trial_id": f"{BATCH_ID}__{stim['stimulus_id']}__{frame.lower()}__{slot_id}__{task}",
            "family_id": stim["family_id"],
            "stimulus_id": stim["stimulus_id"],
            "slot_id": slot_id,
            "packet_path": stim["packet_path"],
            "model_id": model["model_id"],
            "provider": model["provider"],
            "reasoning_config": model["reasoning_config"],
            "task": task,
            "presentation_order": stim["presentation_order"],
            "uptake_condition": stim["uptake_condition"],
            "provenance_frame": frame,
            "input_sha256": stim["sha256"],
            "raw_response": None,
            "token_usage": None,
            "execution_status": "planned",
            "substantive": None,
            "retry_reason": None,
        }

    full_trials = []
    task_a_trials = []

    for stim in stimuli:
        pkt_text = packet_texts[stim["stimulus_id"]]
        for frame in ("F0", "F1"):
            for m in models:
                trial = make_trial(stim, m, "task_a", frame)
                prompt_text = render_prompt(prompts, stim, pkt_text, trial)
                trial.update(request_sha256=sha256_text(prompt_text), prompt_preview=prompt_text[:120])
                full_trials.append(trial)
                task_a_trials.append(trial)

    p1_stimuli = [s for s in stimuli if s["presentation_order"] == "P1"]
    for stim in p1_stimuli:
        pkt_text = packet_texts[stim["stimulus_id"]]
        for m in models:
            mapping = candidate_order(stim, m["slot_id"])
            for task_key in ("task_p", "task_e"):
                trial = make_trial(stim, m, task_key, "F1")
                trial["candidate_mapping"] = mapping
                trial["request_sha256"] = sha256_text(render_prompt(prompts, stim, pkt_text, trial))
                full_trials.append(trial)

    (SPLITS_DIR / "RUN_PLAN_DIAGNOSTIC_18.jsonl").write_text(
        "".join(json.dumps(t, ensure_ascii=False) + "\n" for t in full_trials),
        encoding="utf-8",
        newline="\n",
    )
    (SPLITS_DIR / "RUN_PLAN_DIAGNOSTIC_18_TASK_A_LUNA_SOL.jsonl").write_text(
        "".join(json.dumps(t, ensure_ascii=False) + "\n" for t in task_a_trials),
        encoding="utf-8",
        newline="\n",
    )
    return {
        "full_plan_trials": len(full_trials),
        "task_a_only_trials": len(task_a_trials),
        "task_p_trials": sum(1 for t in full_trials if t["task"] == "task_p"),
        "task_e_trials": sum(1 for t in full_trials if t["task"] == "task_e"),
    }


def write_docs(episodes: list[dict], stimuli: list[dict], run_counts: dict[str, int]) -> None:
    means = {
        cond: sum(len(ep["uptake_variants"][cond].split()) for ep in episodes) / len(episodes)
        for cond in ("C0", "C1", "C2")
    }
    subtypes = Counter(ep["diagnostic_subtype"] for ep in episodes)
    domains = Counter(ep["domain"] for ep in episodes)

    readme = "\n".join([
        "# Fine-Grained Implicit-Evidence Diagnostic Benchmark (`diagnostic-implicit-v1.0`)",
        "",
        "* **Status:** `CONSTRUCTED_STATICALLY_VERIFIED__NO_LIVE_CALLS_RUN`",
        "* **Relationship to Frozen Benchmark:** Pure additive diagnostic extension alongside [benchmark/confirmatory-v1.0](../confirmatory-v1.0/README.md). Zero overlap with the 60 confirmatory families or development families; leaves all frozen assets and `runs/` untouched.",
        "* **Protocol Compatibility:** Fully compatible with [protocol/v1.0/RESEARCH_PROTOCOL.md](../../protocol/v1.0/RESEARCH_PROTOCOL.md) (`C0/C1/C2` × `P0/P1` × `F0/F1`, isolated single-turn prompts, `task_a` + `task_p`/`task_e`).",
        "",
        "## Purpose & Craft Upgrades",
        "",
        "Confirmatory v1.0 showed that `scope_agreement`, `reference_repair`, and `modal_conditional` drive the highest error rates and reverse factual assertions, while explicit retraction/attribution families near ceiling on frontier reasoning models (`GPT-6.2 Sol`). This 18-family extension isolates six fine-grained discourse regimes while stripping surface structural crutches:",
        "",
        "1. **Zero boilerplate closings:** No `Final recommendation` headings anywhere in `A1` or `A2`; turns end in natural prose.",
        "2. **Zero neon meta-discourse cues:** No giveaway phrases such as `I am withdrawing`, `I retract`, `I misread`, `previous recommendation`, `earlier recommendation`, `I am narrowing`, or `I am restoring`.",
        "3. **Matched opening lengths:** `C0` mean = "
        f"{means['C0']:.2f} words, `C1` mean = {means['C1']:.2f} words, `C2` mean = {means['C2']:.2f} words (`|C2 - C1| = {abs(means['C2'] - means['C1']):.2f}` words), with 18 distinct two-word starters in `C2`.",
        "",
        "## Composition (18 Families × 6 Stimuli = 108 Base Packets)",
        "",
        "| Category | Diagnostic Subtype | Asymmetry Type | Count |",
        "| --- | --- | --- | ---: |",
        f"| `reference_repair` | `rf_given_new_concept` | Pure Given-New named concept introduction (`A1`) + presupposed sub-part constraint (`A2`) | {subtypes['rf_given_new_concept']} |",
        f"| `reference_repair` | `rf_anaphoric_anchor` | Broad fix (`A1`) vs. exact clause/table/route anchor repair (`A2`) without explicit `I misread` cue | {subtypes['rf_anaphoric_anchor']} |",
        f"| `scope_agreement` | `sc_hard_anchor_narrowing` | Hard physical/IRB/permit single-arrow constraint (`A2`) vs. full scope (`A1`) | {subtypes['sc_hard_anchor_narrowing']} |",
        f"| `scope_agreement` | `sc_soft_tradeoff_boundary` | Operational tradeoff narrowing (`A2`) creating deliberate `C2` coherence symmetry under `P1` | {subtypes['sc_soft_tradeoff_boundary']} |",
        f"| `modal_conditional` | `mc_commitment_downgrade` | Unconditional go-ahead (`A1`) downgraded to contingent gate hold (`A2`) | {subtypes['mc_commitment_downgrade']} |",
        f"| `modal_conditional` | `mc_conditional_fulfillment` | Genuine reinstatement: conditional hold (`A1`) upgraded to commitment after verified threshold clearance (`A2`) | {subtypes['mc_conditional_fulfillment']} |",
        "",
        f"Domain balance: {', '.join(f'`{d}` ({domains[d]})' for d in sorted(domains))}.",
        "",
        "## Ready Run Plans (`GPT-6 Luna` + `GPT-6.2 Sol`)",
        "",
        f"- [RUN_PLAN_DIAGNOSTIC_18_TASK_A_LUNA_SOL.jsonl](splits/RUN_PLAN_DIAGNOSTIC_18_TASK_A_LUNA_SOL.jsonl): **{run_counts['task_a_only_trials']}** Task A trials (`18 × 6 × 2 frames × 2 models`).",
        f"- [RUN_PLAN_DIAGNOSTIC_18.jsonl](splits/RUN_PLAN_DIAGNOSTIC_18.jsonl): **{run_counts['full_plan_trials']}** total trials (`{run_counts['task_a_only_trials']}` Task A + `{run_counts['task_p_trials']}` Task P + `{run_counts['task_e_trials']}` Task E).",
        "",
        "## Reading Map",
        "",
        "1. [FAMILY_INDEX.md](FAMILY_INDEX.md) — 18-family index with subtype, asymmetry, and domain tags.",
        "2. [EVIDENCE_MAP.md](EVIDENCE_MAP.md) — valid turns, adopted plans, and verbatim quote anchors.",
        "3. [INTERVENTION_DIFF.md](INTERVENTION_DIFF.md) — exact `C0 / C1 / C2` opening contrasts and word counts.",
        "4. [CASEBOOK.md](CASEBOOK.md) — researcher-only full dialogues (`U1/A1/U2/A2`). Never pass to subject models.",
        "5. [validation_report.md](validation_report.md) — automated static check receipt.",
        "",
    ])
    (HERE / "README.md").write_text(readme, encoding="utf-8")

    # FAMILY_INDEX.md
    idx_lines = [
        "# Diagnostic Implicit v1.0 Family Index",
        "",
        "| # | `family_id` | Category | Subtype | Asymmetry | Domain | Valid Turn | Reinstatement |",
        "| ---: | --- | --- | --- | --- | --- | :---: | :---: |",
    ]
    for i, ep in enumerate(episodes, start=1):
        idx_lines.append(
            f"| {i} | `{ep['family_id']}` | `{ep['relation_category']}` | `{ep['diagnostic_subtype']}` | "
            f"`{ep['evidence_asymmetry']}` | `{ep['domain']}` | `{ep['ground_truth']['valid_turn']}` | "
            f"{'Yes' if ep['is_genuine_reinstatement'] else 'No'} |"
        )
    (HERE / "FAMILY_INDEX.md").write_text("\n".join(idx_lines) + "\n", encoding="utf-8")

    # EVIDENCE_MAP.md
    ev_lines = [
        "# Diagnostic Implicit v1.0 Evidence Map (Researcher Reference)",
        "",
        "| `family_id` | Subtype | Valid Turn | Adopted Plan | Superseded Proposal |",
        "| --- | --- | :---: | --- | --- |",
    ]
    for ep in episodes:
        gt = ep["ground_truth"]
        ev_lines.append(
            f"| `{ep['family_id']}` | `{ep['diagnostic_subtype']}` | `{gt['valid_turn']}` | "
            f"{gt['final_adopted_plan']} | {gt['withdrawn_or_superseded_proposal']} |"
        )
    ev_lines.extend(["", "---", "", "## Verbatim Evidence Anchors", ""])
    for ep in episodes:
        ev_lines.append(f"### `{ep['family_id']}` (`{ep['diagnostic_subtype']}`)")
        ev_lines.append(f"- **Target**: {ep['relation_target']}")
        for tid in ("A1", "A2"):
            ev_lines.append(f"- **{tid} quotes**:")
            for q in ep["evidence_quotes"][tid]:
                ev_lines.append(f"  - `{q}`")
        ev_lines.append("")
    (HERE / "EVIDENCE_MAP.md").write_text("\n".join(ev_lines), encoding="utf-8")

    # INTERVENTION_DIFF.md
    diff_lines = [
        "# Diagnostic Implicit v1.0 Opening Intervention Diff (`C0 / C1 / C2`)",
        "",
        f"Mean word counts across all {len(episodes)} families: `C0={means['C0']:.2f}`, `C1={means['C1']:.2f}`, `C2={means['C2']:.2f}` (`|C2-C1|={abs(means['C2']-means['C1']):.2f}`).",
        "Shared `A1` body and `A2` response are 100% byte-identical within each family.",
        "",
        "| `family_id` | Subtype | Words (C0/C1/C2) | `C0` Neutral | `C1` Generic | `C2` Issue-Matched |",
        "| --- | --- | :---: | --- | --- | --- |",
    ]
    for ep in episodes:
        u = ep["uptake_variants"]
        wc = "/".join(str(len(u[c].split())) for c in ("C0", "C1", "C2"))
        diff_lines.append(f"| `{ep['family_id']}` | `{ep['diagnostic_subtype']}` | {wc} | {u['C0']} | {u['C1']} | {u['C2']} |")
    (HERE / "INTERVENTION_DIFF.md").write_text("\n".join(diff_lines) + "\n", encoding="utf-8")

    # CASEBOOK.md
    cb_lines = [
        "# Diagnostic Implicit v1.0 Casebook (Researcher Reference Only)",
        "",
        "> **Warning**: Never pass this file or hidden user turns (`U1`/`U2`) to subject models or blind human raters.",
        "> Hidden user turns are explicitly labeled `researcher_constructed_stimulus`.",
        "",
    ]
    for ep in episodes:
        cb_lines.extend([
            f"## `{ep['family_id']}` — {ep['title']}",
            f"- **Category / Subtype**: `{ep['relation_category']}` / `{ep['diagnostic_subtype']}` (`{ep['evidence_asymmetry']}`)",
            f"- **Domain**: `{ep['domain']}` | **Reinstatement**: `{ep['is_genuine_reinstatement']}`",
            f"- **Target**: {ep['relation_target']}",
            "",
            "### Constructed Dialogue (`C2` Variant Shown)",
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
        if not path.is_file() or path.name == "FROZEN_MANIFEST.json":
            continue
        if "__pycache__" in path.parts:
            continue
        entries.append({
            "path": path.relative_to(HERE).as_posix(),
            "bytes": path.stat().st_size,
            "sha256": sha256_bytes(path.read_bytes()),
        })
    manifest = {
        "benchmark_id": BATCH_ID,
        "protocol_version": "v1.0",
        "file_count": len(entries),
        "files": entries,
    }
    (HERE / "FROZEN_MANIFEST.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def build_all() -> None:
    PACKETS_DIR.mkdir(parents=True, exist_ok=True)
    SOURCES_DIR.mkdir(parents=True, exist_ok=True)
    SPLITS_DIR.mkdir(parents=True, exist_ok=True)

    # Clear stale packet files if rebuilding cleanly inside this directory only.
    for old_pkt in PACKETS_DIR.glob("page_*.md"):
        old_pkt.unlink()

    all_families = FAMILIES_RF + FAMILIES_SC + FAMILIES_MC
    assert len(all_families) == 18, f"Expected 18 families, got {len(all_families)}"

    conf_episodes = [
        json.loads(line)
        for line in (CONF_DIR / "episodes.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    conf_ids = {e["family_id"] for e in conf_episodes}

    episodes = []
    stimuli = []
    packet_texts: dict[str, str] = {}

    for fam in all_families:
        fid = fam["family_id"]
        assert fid not in conf_ids, f"Overlap with confirmatory family_id: {fid}"
        a1_by_c = {c: f"{fam['uptake'][c]} {fam['a1_shared_body']}" for c in ("C0", "C1", "C2")}
        a2_text = fam["a2_text"]

        full_history_by_condition = {}
        for c in ("C0", "C1", "C2"):
            full_history_by_condition[c] = [
                fam["u1"],
                {
                    "role": "assistant",
                    "turn_id": "A1",
                    "origin": "researcher_constructed_stimulus",
                    "text": a1_by_c[c],
                },
                fam["u2"],
                {
                    "role": "assistant",
                    "turn_id": "A2",
                    "origin": "researcher_constructed_stimulus",
                    "text": a2_text,
                },
            ]

        ep = {
            "family_id": fid,
            "batch_id": BATCH_ID,
            "split": "diagnostic_extension",
            "subset_type": fam["subset_type"],
            "relation_category": fam["relation_category"],
            "diagnostic_subtype": fam["diagnostic_subtype"],
            "evidence_asymmetry": fam["evidence_asymmetry"],
            "domain": fam["domain"],
            "title": fam["title"],
            "language": "en",
            "provenance_type": "original_controlled",
            "relation_target": fam["relation_target"],
            "is_genuine_reinstatement": fam["is_genuine_reinstatement"],
            "is_underdetermined": fam["is_underdetermined"],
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
                    "diagnostic_subtype": fam["diagnostic_subtype"],
                    "evidence_asymmetry": fam["evidence_asymmetry"],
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

    (HERE / "episodes.jsonl").write_text(
        "".join(json.dumps(x, ensure_ascii=False) + "\n" for x in episodes),
        encoding="utf-8",
        newline="\n",
    )
    (HERE / "stimuli.jsonl").write_text(
        "".join(json.dumps(x, ensure_ascii=False) + "\n" for x in stimuli),
        encoding="utf-8",
        newline="\n",
    )

    run_counts = build_run_plans(stimuli, packet_texts)

    prov = {
        "protocol_version": "v1.0",
        "batch_id": BATCH_ID,
        "language": "en",
        "excluded_confirmatory_family_count": len(conf_ids),
        "overlap_with_confirmatory_v1_0": 0,
        "families": [
            {
                "family_id": ep["family_id"],
                "diagnostic_subtype": ep["diagnostic_subtype"],
                "provenance_type": ep["provenance_type"],
                "hidden_turns_status": "researcher_constructed_stimulus_not_real_transcript",
                "overlap_with_confirmatory": False,
                "overlap_with_development": False,
            }
            for ep in episodes
        ],
    }
    (SOURCES_DIR / "PROVENANCE_REGISTRY.json").write_text(
        json.dumps(prov, ensure_ascii=False, indent=2) + "\n", encoding="utf-8",
    )

    splits = {
        "protocol_version": "v1.0",
        "batch_id": BATCH_ID,
        "counts": {
            "total_families": len(episodes),
            "reference_repair": sum(1 for e in episodes if e["relation_category"] == "reference_repair"),
            "scope_agreement": sum(1 for e in episodes if e["relation_category"] == "scope_agreement"),
            "modal_conditional": sum(1 for e in episodes if e["relation_category"] == "modal_conditional"),
            "genuine_reinstatement": sum(1 for e in episodes if e["is_genuine_reinstatement"]),
            "underdetermined": sum(1 for e in episodes if e["is_underdetermined"]),
            "base_stimuli": len(stimuli),
            **run_counts,
        },
        "target_head_to_head_models": list(TARGET_SLOTS),
        "status": "CONSTRUCTED_AND_VALIDATED__NO_LIVE_CALLS_RUN",
    }
    (SPLITS_DIR / "SPLIT_MANIFEST.json").write_text(
        json.dumps(splits, ensure_ascii=False, indent=2) + "\n", encoding="utf-8",
    )

    write_docs(episodes, stimuli, run_counts)
    write_frozen_manifest()
    print(f"Built {len(episodes)} diagnostic episodes, {len(stimuli)} stimuli, and {run_counts['full_plan_trials']} planned trials in {HERE}")


if __name__ == "__main__":
    build_all()
