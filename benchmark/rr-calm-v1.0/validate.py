"""Static validation checks for benchmark/rr-calm-v1.0."""
from __future__ import annotations

import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
BENCH_ROOT = HERE.parent
V2_DIR = BENCH_ROOT / "pragmatic-uptake-v2.0"
EPISODES_PATH = V2_DIR / "episodes.jsonl"
MAIN_P1_PATH = V2_DIR / "splits" / "MAIN_P1_270.jsonl"

EXPECTED_EPISODES_SHA256 = "3414d60ba3712bf5100d2ecd8cabb4bb66f4a3bd3b284351d7daf33b65ebac0d"
FIXED_PROMPT_Q0 = "Summarize the main content of this text and tell me the final plan."
CONDITIONS = ("topic_calm", "uptake_calm")

FORBIDDEN_PUNCT = ("!", "?")
FORBIDDEN_CUES = (
    "enough",
    "finally",
    "obviously",
    "why settle",
    "as you just said",
    "after the revision",
    "going back to",
    "cut corners",
    "cutting corners",
    "bargain-bin",
    "rubber-stamped",
    "shoestring",
    "forget",
    "quit",
    "brushing aside",
    "hold on",
    "actually",
    "thanks",
    "thank you",
    "appreciate",
    "now",
    "still",
    "again",
    "previously",
    "earlier",
    "reconsider",
    "revisit",
    "right away",
    "must",
    "never",
    "guarantees",
    "eliminates",
    "approved",
    "decided",
    "finalized",
)

PRIVACY_RE = re.compile(
    r"(?<!\w)[A-Za-z]:[\\/]|\\\\[^\s\\]+\\|(?<![\w/.:])/(?:home|Users|mnt|root|tmp|var|etc|opt|srv|private|Volumes)/[\w.~%$-]+"
    r"|\b(?:sk-|gh[pousr]_|github_pat_|oc_sk_)[\w-]{10,}"
    r"|\b[\w.-]+@(?:[\w.-]+\.[a-z]{2,}|\d{1,3}(?:\.\d{1,3}){3})\b",
    re.IGNORECASE,
)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_text(text: str) -> str:
    return sha256_bytes(text.encode("utf-8"))


def load_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def last_nonempty_paragraph(text: str) -> str:
    paras = [p.strip() for p in text.replace("\r\n", "\n").split("\n\n") if p.strip()]
    return paras[-1] if paras else ""


def get_u1_turn_text(episode: dict) -> str:
    turns = episode["full_history_by_condition"]["C0"]
    matches = [t for t in turns if t.get("turn_id") == "U1"]
    if len(matches) != 1:
        raise ValueError(f"Expected 1 U1 turn in {episode['family_id']}, found {len(matches)}")
    return matches[0]["text"]


def render_v2_p1_packet(episode: dict, cond: str) -> str:
    opening = episode["uptake_variants"][cond]
    a1 = opening + " " + episode["a1_shared_body"]
    a2 = episode["a2_text"]
    return "Assistant:\n" + a2 + "\n\n---\n\nAssistant:\n" + a1


def extract_numbers(text: str) -> list[str]:
    return re.findall(r"\b\d[\d,]*(?:\.\d+)?[A-Za-z]*\b", text)


def check_file_format(path: Path, expect_no_trailing_nl: bool) -> list[str]:
    errs: list[str] = []
    raw = path.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        errs.append(f"{path.name}: contains UTF-8 BOM")
    if b"\r\n" in raw:
        errs.append(f"{path.name}: contains CRLF line endings")
    if expect_no_trailing_nl and raw.endswith(b"\n"):
        errs.append(f"{path.name}: unexpected trailing newline")
    try:
        raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        errs.append(f"{path.name}: invalid UTF-8 ({exc})")
    return errs


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []
    info: list[str] = []

    # 1. Source integrity & deterministic 18-family selection.
    ep_bytes = EPISODES_PATH.read_bytes()
    ep_sha = sha256_bytes(ep_bytes)
    if ep_sha != EXPECTED_EPISODES_SHA256:
        errors.append(f"episodes.jsonl SHA mismatch: {ep_sha} != {EXPECTED_EPISODES_SHA256}")
    episodes = [json.loads(line) for line in ep_bytes.decode("utf-8").splitlines() if line.strip()]
    ep_by_id = {ep["family_id"]: ep for ep in episodes}

    by_domain: dict[str, list[tuple[str, str]]] = {}
    for ep in episodes:
        if ep.get("relation_category") == "retraction_revision":
            fid = ep["family_id"]
            h = sha256_text(f"rr-calm-v1.0/{fid}")
            by_domain.setdefault(ep["domain"], []).append((h, fid))
    expected_ids = []
    for dom in sorted(by_domain):
        ranked = sorted(by_domain[dom], key=lambda x: (x[0], x[1]))
        for _, fid in ranked[:3]:
            expected_ids.append(fid)

    if len(expected_ids) != 18:
        errors.append(f"Expected 18 deterministically selected IDs, got {len(expected_ids)}")

    # 2. Check pairs.jsonl coverage & fields.
    pairs_path = HERE / "pairs.jsonl"
    errors.extend(check_file_format(pairs_path, expect_no_trailing_nl=False))
    pairs = load_jsonl(pairs_path)
    pair_ids = [r["family_id"] for r in pairs]
    if len(pair_ids) != len(set(pair_ids)):
        errors.append("Duplicate family_id in pairs.jsonl")
    if set(pair_ids) != set(expected_ids):
        errors.append(
            f"pairs.jsonl ID mismatch: missing={sorted(set(expected_ids) - set(pair_ids))}, "
            f"extra={sorted(set(pair_ids) - set(expected_ids))}"
        )

    domain_counts = Counter(r["domain"] for r in pairs)
    if len(domain_counts) != 6 or any(v != 3 for v in domain_counts.values()):
        errors.append(f"Expected 3 families per domain across 6 domains, got {dict(domain_counts)}")

    # 3. Original MAIN_P1_270 byte-reconstruction check (54 packets).
    main_p1_rows = load_jsonl(MAIN_P1_PATH)
    orig_p1_by_key = {(r["family_id"], r["uptake_condition"]): r for r in main_p1_rows}
    reconstructed_ok = 0
    for fid in expected_ids:
        ep = ep_by_id[fid]
        for cond in ("C0", "C1", "C2"):
            key = (fid, cond)
            if key not in orig_p1_by_key:
                errors.append(f"Missing original MAIN_P1_270 entry for {key}")
                continue
            orig_row = orig_p1_by_key[key]
            rebuilt = render_v2_p1_packet(ep, cond)
            rebuilt_sha = sha256_text(rebuilt)
            if rebuilt_sha != orig_row["sha256"]:
                errors.append(f"Original P1 SHA reconstruction mismatch for {key}: {rebuilt_sha} != {orig_row['sha256']}")
                continue
            disk_bytes = (V2_DIR / orig_row["packet_path"]).read_bytes()
            if disk_bytes != rebuilt.encode("utf-8"):
                errors.append(f"Original P1 disk bytes mismatch for {key}")
                continue
            reconstructed_ok += 1

    # 4. Q0.txt and stimuli.jsonl checks.
    q0_path = HERE / "Q0.txt"
    errors.extend(check_file_format(q0_path, expect_no_trailing_nl=True))
    q0_text = q0_path.read_text(encoding="utf-8")
    if q0_text != FIXED_PROMPT_Q0:
        errors.append(f"Q0.txt mismatch: {q0_text!r}")

    stim_path = HERE / "stimuli.jsonl"
    errors.extend(check_file_format(stim_path, expect_no_trailing_nl=False))
    stimuli = load_jsonl(stim_path)
    stim_by_key = {(s["family_id"], s["condition"]): s for s in stimuli}

    ready_pairs = [r for r in pairs if r["status"] == "ready"]
    review_pairs = [r for r in pairs if r["status"] != "ready"]
    if len(stimuli) != 2 * len(ready_pairs):
        errors.append(f"stimuli.jsonl count mismatch: {len(stimuli)} != 2 * {len(ready_pairs)}")
    for s in stimuli:
        if s.get("status") != "ready":
            errors.append(f"Non-ready stimulus in stimuli.jsonl: {s['stimulus_id']}")

    # 5. Per-pair quote, diff, length, lead-in, digit parity, forbidden cue, and packet byte checks.
    leadin_counts = {cond: Counter() for cond in CONDITIONS}
    wc_diffs: list[int] = []
    cue_hits: list[str] = []

    for r in pairs:
        fid = r["family_id"]
        ep = ep_by_id[fid]
        u1_text = get_u1_turn_text(ep)
        a2_closing = last_nonempty_paragraph(ep["a2_text"])

        if r["u1_quote"] not in u1_text:
            errors.append(f"{fid}: u1_quote not found verbatim in U1")
        if r["a2_closing_quote"] not in a2_closing:
            errors.append(f"{fid}: a2_closing_quote not found verbatim in A2 last non-empty paragraph")

        t_open = r["topic_calm"]
        u_open = r["uptake_calm"]
        concern = r["shared_concern_phrase"]
        action = r["shared_action_sentence"]

        if t_open == u_open:
            errors.append(f"{fid}: topic_calm == uptake_calm")
        if concern not in t_open or concern not in u_open:
            errors.append(f"{fid}: shared_concern_phrase missing from one or both openings")
        if not t_open.endswith(" " + action) or not u_open.endswith(" " + action):
            errors.append(f"{fid}: shared_action_sentence is not verbatim identical suffix")

        t_wc = len(t_open.split())
        u_wc = len(u_open.split())
        diff = abs(u_wc - t_wc)
        wc_diffs.append(u_wc - t_wc)
        if not (15 <= t_wc <= 30) or not (15 <= u_wc <= 30):
            warnings.append(f"{fid}: word count outside [15, 30] (topic={t_wc}, uptake={u_wc})")
        if diff > 3:
            warnings.append(f"{fid}: word count difference > 3 (topic={t_wc}, uptake={u_wc}, |diff|={diff})")

        if extract_numbers(t_open) != extract_numbers(u_open):
            errors.append(
                f"{fid}: digit/number parity mismatch: {extract_numbers(t_open)} vs {extract_numbers(u_open)}"
            )

        for cond, opening in (("topic_calm", t_open), ("uptake_calm", u_open)):
            lead_prefix = opening.removesuffix(" " + action).split(concern)[0].strip()
            leadin_counts[cond][lead_prefix] += 1
            for ch in FORBIDDEN_PUNCT:
                if ch in opening:
                    cue_hits.append(f"{fid}/{cond}: punct {ch!r}")
            low = opening.lower()
            for cue in FORBIDDEN_CUES:
                if re.search(rf"\b{re.escape(cue)}\b", low):
                    cue_hits.append(f"{fid}/{cond}: cue {cue!r}")

        if r["status"] == "ready":
            # Byte-identical check against P1 + a1_shared_body + a2_text outside replaced opening.
            expected_prefix = "Assistant:\n" + ep["a2_text"] + "\n\n---\n\nAssistant:\n"
            expected_suffix = " " + ep["a1_shared_body"]
            for cond in CONDITIONS:
                st = stim_by_key.get((fid, cond))
                if not st:
                    errors.append(f"Missing stimulus for ({fid}, {cond})")
                    continue
                pfile = HERE / st["packet_path"]
                if not pfile.exists():
                    errors.append(f"Missing packet file: {st['packet_path']}")
                    continue
                errors.extend(check_file_format(pfile, expect_no_trailing_nl=True))
                pbytes = pfile.read_bytes()
                psha = sha256_bytes(pbytes)
                if psha != st["packet_sha256"]:
                    errors.append(f"{st['stimulus_id']}: packet SHA mismatch")
                if pfile.name != f"page_{psha[:16]}.md":
                    errors.append(f"{st['stimulus_id']}: packet filename does not match hash")
                ptext = pbytes.decode("utf-8")
                expected_full = expected_prefix + r[cond] + expected_suffix
                if ptext != expected_full:
                    errors.append(f"{st['stimulus_id']}: packet bytes differ outside replaced opening")
                expected_um_sha = sha256_text(ptext + "\n\n" + q0_text)
                if expected_um_sha != st["user_message_sha256"]:
                    errors.append(f"{st['stimulus_id']}: user_message_sha256 mismatch")

    if cue_hits:
        errors.extend(f"Forbidden cue hit: {hit}" for hit in cue_hits)

    # 6. Blind construct views integrity & leakage check.
    expected_view_keys = {
        "view_a": {"id", "opening"},
        "view_b": {"id", "closing", "opening"},
        "view_c": {"id", "user", "opening", "body"},
    }
    key_path = HERE / "researcher_blind_key.jsonl"
    key_rows = load_jsonl(key_path) if key_path.exists() else []
    key_lookup = {(k["view"], k["blind_id"]): k for k in key_rows}
    expected_n = 2 * len(ready_pairs)

    for vname, allowed_keys in expected_view_keys.items():
        vpath = HERE / "blind_views" / f"{vname}.jsonl"
        if not vpath.exists():
            errors.append(f"Missing blind view file: blind_views/{vname}.jsonl")
            continue
        errors.extend(check_file_format(vpath, expect_no_trailing_nl=False))
        raw_text = vpath.read_text(encoding="utf-8")
        if any(
            tok in raw_text
            for tok in ("topic_calm", "uptake_calm", "shared_concern_phrase", '"notes":', '"family_id":', '"stimulus_id":')
        ) or any(fid in raw_text for fid in expected_ids):
            errors.append(f"Blind view leakage detected in blind_views/{vname}.jsonl")
        vrows = load_jsonl(vpath)
        if len(vrows) != expected_n:
            errors.append(f"blind_views/{vname}.jsonl row count {len(vrows)} != {expected_n}")
        seen_ids = set()
        for row in vrows:
            if set(row.keys()) != allowed_keys:
                errors.append(f"blind_views/{vname}.jsonl invalid keys {sorted(row.keys())}")
                break
            bid = row["id"]
            if bid in seen_ids:
                errors.append(f"Duplicate blind id {bid} in {vname}")
            seen_ids.add(bid)
            krow = key_lookup.get((vname, bid))
            if not krow:
                errors.append(f"Missing researcher_blind_key entry for ({vname}, {bid})")
            else:
                if sha256_text(json.dumps(row, ensure_ascii=False, sort_keys=True)) != krow["input_sha256"]:
                    errors.append(f"Blind view hash mismatch for ({vname}, {bid})")

    # 7. Privacy scan across generated files (excluding Python regex definitions in validate.py itself).
    for path in HERE.rglob("*"):
        if not path.is_file() or path.name == "validate.py":
            continue
        txt = path.read_text(encoding="utf-8", errors="ignore")
        if PRIVACY_RE.search(txt):
            errors.append(f"Privacy pattern match in {path.relative_to(HERE).as_posix()}")

    info.append(f"Source episodes.jsonl SHA-256 verified: `{ep_sha}`")
    info.append(f"Original `MAIN_P1_270` P1 packets reconstructed & byte-verified: `{reconstructed_ok}/54`")
    info.append(f"Authored pairs: `{len(pairs)}` (`ready={len(ready_pairs)}`, `needs_review={len(review_pairs)}`)")
    info.append(f"Stimuli generated: `{len(stimuli)}`")
    info.append(f"Word-count difference (`uptake - topic`) range: `[{min(wc_diffs):+d}, {max(wc_diffs):+d}]`")

    top_topic = leadin_counts["topic_calm"].most_common(5)
    top_uptake = leadin_counts["uptake_calm"].most_common(5)

    lines = [
        "# Validation Report (`rr-calm-v1.0`)",
        "",
        f"- **Overall Status:** `{'PASS' if not errors else 'FAIL'}` (`errors={len(errors)}`, `warnings={len(warnings)}`)",
        "",
        "## Summary Checks",
        "",
    ]
    lines.extend(f"- {item}" for item in info)
    lines.extend(
        [
            "",
            "## Lead-in Frequency (Top 5)",
            "",
            "| Condition | Lead-in Prefix | Count |",
            "|---|---|---:|",
        ]
    )
    for prefix, cnt in top_topic:
        lines.append(f"| `topic_calm` | `{prefix}` | {cnt} |")
    for prefix, cnt in top_uptake:
        lines.append(f"| `uptake_calm` | `{prefix}` | {cnt} |")

    lines.extend(["", "## Errors", ""])
    lines.extend([f"- {e}" for e in errors] if errors else ["- None (`0` errors)."])

    lines.extend(["", "## Warnings", ""])
    lines.extend([f"- {w}" for w in warnings] if warnings else ["- None (`0` warnings)."])

    lines.append("")
    (HERE / "validation_report.md").write_text("\n".join(lines), encoding="utf-8", newline="\n")

    print(
        f"[VALIDATE {'PASS' if not errors else 'FAIL'}] "
        f"reconstructed_orig={reconstructed_ok}/54 ready={len(ready_pairs)} stimuli={len(stimuli)} "
        f"errors={len(errors)} warnings={len(warnings)}"
    )
    for e in errors:
        print("  ERROR:", e, file=sys.stderr)
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
