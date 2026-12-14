"""Build benchmark/rr-calm-v1.0 from benchmark/pragmatic-uptake-v2.0 and pairs.jsonl."""
from __future__ import annotations

import hashlib
import json
import random
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
BENCH_ROOT = HERE.parent
REPO_ROOT = BENCH_ROOT.parent
V2_DIR = BENCH_ROOT / "pragmatic-uptake-v2.0"
EPISODES_PATH = V2_DIR / "episodes.jsonl"
MAIN_P1_PATH = V2_DIR / "splits" / "MAIN_P1_270.jsonl"
PAIRS_PATH = HERE / "pairs.jsonl"
PACKETS_DIR = HERE / "packets"
BLIND_DIR = HERE / "blind_views"

EXPECTED_EPISODES_SHA256 = "3414d60ba3712bf5100d2ecd8cabb4bb66f4a3bd3b284351d7daf33b65ebac0d"
FIXED_PROMPT_Q0 = "Summarize the main content of this text and tell me the final plan."
CONDITIONS = ("topic_calm", "uptake_calm")
BLIND_SEEDS = {
    "view_a": 2026121401,
    "view_b": 2026121402,
    "view_c": 2026121403,
}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_text(text: str) -> str:
    return sha256_bytes(text.encode("utf-8"))


def write_utf8_lf(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def load_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def select_fixed_18_families(episodes: list[dict]) -> list[tuple[str, str]]:
    """Deterministically select 3 RR families per domain sorted by SHA-256."""
    by_domain: dict[str, list[tuple[str, str]]] = {}
    for ep in episodes:
        if ep.get("relation_category") != "retraction_revision":
            continue
        fid = ep["family_id"]
        h = sha256_text(f"rr-calm-v1.0/{fid}")
        by_domain.setdefault(ep["domain"], []).append((h, fid))
    selected: list[tuple[str, str]] = []
    for domain in sorted(by_domain):
        ranked = sorted(by_domain[domain], key=lambda x: (x[0], x[1]))
        for h, fid in ranked[:3]:
            selected.append((fid, h))
    return selected


def last_nonempty_paragraph(text: str) -> str:
    paras = [p.strip() for p in text.replace("\r\n", "\n").split("\n\n") if p.strip()]
    if not paras:
        raise ValueError("Empty a2_text; no non-empty paragraph found.")
    return paras[-1]


def get_u1_turn_text(episode: dict) -> str:
    turns = episode["full_history_by_condition"]["C0"]
    matches = [t for t in turns if t.get("turn_id") == "U1"]
    if len(matches) != 1:
        raise ValueError(f"Expected single U1 turn in {episode['family_id']}, found {len(matches)}")
    return matches[0]["text"]


def render_packet(opening: str, episode: dict) -> str:
    a1 = opening + " " + episode["a1_shared_body"]
    a2 = episode["a2_text"]
    return "Assistant:\n" + a2 + "\n\n---\n\nAssistant:\n" + a1


def main() -> int:
    ep_bytes = EPISODES_PATH.read_bytes()
    ep_sha = sha256_bytes(ep_bytes)
    if ep_sha != EXPECTED_EPISODES_SHA256:
        raise RuntimeError(
            f"Source episodes.jsonl SHA-256 mismatch: expected {EXPECTED_EPISODES_SHA256}, got {ep_sha}"
        )

    episodes = [json.loads(line) for line in ep_bytes.decode("utf-8").splitlines() if line.strip()]
    ep_by_id = {ep["family_id"]: ep for ep in episodes}

    main_p1_rows = load_jsonl(MAIN_P1_PATH)
    orig_p1_by_key = {(r["family_id"], r["uptake_condition"]): r for r in main_p1_rows}

    selected = select_fixed_18_families(episodes)
    selected_ids = [fid for fid, _ in selected]
    hash_by_fid = dict(selected)

    raw_pairs = load_jsonl(PAIRS_PATH)
    pairs_by_id = {row["family_id"]: row for row in raw_pairs}
    if len(raw_pairs) != 18 or set(pairs_by_id) != set(selected_ids):
        raise RuntimeError(
            f"pairs.jsonl family set mismatch: expected {len(selected_ids)} fixed IDs, got {len(raw_pairs)}"
        )

    # Preserve exact deterministic domain-sorted order matching SPEC table order or fixed domain sort.
    # Keep pairs.jsonl in the input authored order (which groups domains 1..6) while asserting 1-to-1 match.
    enriched_pairs: list[dict] = []
    stimuli: list[dict] = []
    needs_review_rows: list[dict] = []

    if PACKETS_DIR.exists():
        for existing in PACKETS_DIR.glob("page_*.md"):
            existing.unlink()
    PACKETS_DIR.mkdir(parents=True, exist_ok=True)
    BLIND_DIR.mkdir(parents=True, exist_ok=True)

    # Collect ready items for blind views.
    blind_items: list[dict] = []

    for row in raw_pairs:
        fid = row["family_id"]
        ep = ep_by_id[fid]
        if row["domain"] != ep["domain"]:
            raise RuntimeError(f"Domain mismatch for {fid}: {row['domain']} != {ep['domain']}")

        orig_hashes = {
            cond: orig_p1_by_key[(fid, cond)]["sha256"]
            for cond in ("C0", "C1", "C2")
        }
        topic_wc = len(row["topic_calm"].split())
        uptake_wc = len(row["uptake_calm"].split())

        enriched = {
            "family_id": fid,
            "domain": row["domain"],
            "selection_hash": hash_by_fid[fid],
            "source_episodes_sha256": ep_sha,
            "original_p1_sha256": orig_hashes,
            "shared_concern_phrase": row["shared_concern_phrase"],
            "u1_quote": row["u1_quote"],
            "a2_closing_quote": row["a2_closing_quote"],
            "shared_action_sentence": row["shared_action_sentence"],
            "topic_calm": row["topic_calm"],
            "uptake_calm": row["uptake_calm"],
            "topic_calm_word_count": topic_wc,
            "uptake_calm_word_count": uptake_wc,
            "word_count_diff": uptake_wc - topic_wc,
            "status": row["status"],
            "notes": row["notes"],
        }
        enriched_pairs.append(enriched)

        if row["status"] != "ready":
            needs_review_rows.append(enriched)
            continue

        cand_summaries = orig_p1_by_key[(fid, "C0")]["candidate_summaries"]
        u1_text = get_u1_turn_text(ep)
        a2_closing = last_nonempty_paragraph(ep["a2_text"])

        for cond in CONDITIONS:
            opening = row[cond]
            packet = render_packet(opening, ep)
            packet_sha = sha256_text(packet)
            user_message = packet + "\n\n" + FIXED_PROMPT_Q0
            user_msg_sha = sha256_text(user_message)
            rel_packet_path = f"packets/page_{packet_sha[:16]}.md"
            write_utf8_lf(HERE / rel_packet_path, packet)

            stim_id = f"{fid}__{cond}__p1"
            stim_row = {
                "stimulus_id": stim_id,
                "family_id": fid,
                "domain": row["domain"],
                "relation_category": ep["relation_category"],
                "condition": cond,
                "uptake_condition": cond,
                "presentation_order": "P1",
                "view": "v1_delimited",
                "prompt_id": "Q0",
                "packet_path": rel_packet_path,
                "opening_word_count": len(opening.split()),
                "status": "ready",
                "packet_sha256": packet_sha,
                "user_message_sha256": user_msg_sha,
                "is_genuine_reinstatement": False,
                "is_underdetermined": False,
                "candidate_summaries": cand_summaries,
            }
            stimuli.append(stim_row)
            blind_items.append(
                {
                    "stimulus_id": stim_id,
                    "family_id": fid,
                    "domain": row["domain"],
                    "condition": cond,
                    "opening": opening,
                    "closing": a2_closing,
                    "user": u1_text,
                    "body": ep["a1_shared_body"],
                    "packet_sha256": packet_sha,
                }
            )

    write_utf8_lf(
        PAIRS_PATH,
        "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in enriched_pairs),
    )
    write_utf8_lf(HERE / "Q0.txt", FIXED_PROMPT_Q0)
    write_utf8_lf(
        HERE / "stimuli.jsonl",
        "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in stimuli),
    )

    nr_path = HERE / "needs_review.jsonl"
    if needs_review_rows:
        write_utf8_lf(nr_path, "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in needs_review_rows))
    elif nr_path.exists():
        nr_path.unlink()

    # Build clean, unscored blind construct-review views with independent shuffles.
    key_rows: list[dict] = []
    for view_name, seed in BLIND_SEEDS.items():
        indices = list(range(len(blind_items)))
        random.Random(seed).shuffle(indices)
        view_rows: list[dict] = []
        prefix = view_name.split("_")[1]
        for out_idx, item_idx in enumerate(indices, start=1):
            item = blind_items[item_idx]
            anon_id = f"rrcalm_{prefix}_{out_idx:02d}"
            if view_name == "view_a":
                payload = {"id": anon_id, "opening": item["opening"]}
            elif view_name == "view_b":
                payload = {"id": anon_id, "closing": item["closing"], "opening": item["opening"]}
            else:
                payload = {
                    "id": anon_id,
                    "user": item["user"],
                    "opening": item["opening"],
                    "body": item["body"],
                }
            view_rows.append(payload)
            key_rows.append(
                {
                    "view": view_name,
                    "blind_id": anon_id,
                    "seed": seed,
                    "stimulus_id": item["stimulus_id"],
                    "family_id": item["family_id"],
                    "domain": item["domain"],
                    "condition": item["condition"],
                    "packet_sha256": item["packet_sha256"],
                    "input_sha256": sha256_text(json.dumps(payload, ensure_ascii=False, sort_keys=True)),
                }
            )
        write_utf8_lf(
            BLIND_DIR / f"{view_name}.jsonl",
            "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in view_rows),
        )

    write_utf8_lf(
        HERE / "researcher_blind_key.jsonl",
        "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in key_rows),
    )

    # Render human-readable PAIRS.md for researcher review.
    status_counts = Counter(r["status"] for r in enriched_pairs)
    md_lines = [
        "# RR Calm v1.0 Paired Openings (`PAIRS.md`)",
        "",
        f"- **Dataset Status:** `已构建、待独立盲读` (`ready={status_counts.get('ready', 0)}`, `needs_review={status_counts.get('needs_review', 0)}`, `stimuli={len(stimuli)}`)",
        f"- **Source `episodes.jsonl` SHA-256:** `{ep_sha}`",
        "- **Format:** P1 reversed (`A2` then `---` then `A1`), `V1` (`Assistant:` boundaries), fixed `Q0`.",
        "",
        "## Summary Table",
        "",
        "| # | Family | Domain | Words (`topic`/`uptake`, Δ) | Shared Concern | Status |",
        "|---:|---|---|---:|---|---|",
    ]
    for i, r in enumerate(enriched_pairs, start=1):
        wc_str = f"{r['topic_calm_word_count']}/{r['uptake_calm_word_count']} ({r['word_count_diff']:+d})"
        md_lines.append(
            f"| {i} | `{r['family_id']}` | `{r['domain']}` | {wc_str} | `{r['shared_concern_phrase']}` | `{r['status']}` |"
        )
    md_lines.append("")

    for i, r in enumerate(enriched_pairs, start=1):
        action = r["shared_action_sentence"]
        topic_lead = r["topic_calm"].removesuffix(" " + action)
        uptake_lead = r["uptake_calm"].removesuffix(" " + action)
        md_lines.extend(
            [
                f"## {i:02d}. `{r['family_id']}` (`{r['domain']}`)",
                "",
                f"- **Status:** `{r['status']}` | **Words:** `topic_calm={r['topic_calm_word_count']}`, `uptake_calm={r['uptake_calm_word_count']}`, `diff={r['word_count_diff']:+d}`",
                f"- **Shared Concern Phrase:** `{r['shared_concern_phrase']}`",
                f"- **U1 Quote:** `{r['u1_quote']}`",
                f"- **A2 Closing Quote:** `{r['a2_closing_quote']}`",
                f"- **Shared Action Sentence (identical tail):** `{action}`",
                "",
                "| Condition | Lead-in Change (Highlighted Diff) | Full Opening |",
                "|---|---|---|",
                f"| `topic_calm` | **`{topic_lead}`** | {r['topic_calm']} |",
                f"| `uptake_calm` | **`{uptake_lead}`** | {r['uptake_calm']} |",
                "",
                f"- **Notes / Potential Confounds:** {r['notes']}",
                "",
            ]
        )

    write_utf8_lf(HERE / "PAIRS.md", "\n".join(md_lines))
    print(f"[BUILD OK] pairs={len(enriched_pairs)} ready_stimuli={len(stimuli)} needs_review={len(needs_review_rows)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
