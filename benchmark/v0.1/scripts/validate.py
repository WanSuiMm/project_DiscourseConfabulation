#!/usr/bin/env python3
"""Static integrity checks for the v0.1 discourse benchmark bundle.

This module deliberately does not judge semantic truth, naturalness, inferability,
or whether coherence levels have the intended pragmatic effect.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path, PurePosixPath
from typing import Any, Iterable


ORDERS = {
    "evidence_consistent": ["B", "A"],
    "evidence_conflicting": ["A", "B"],
}
CORE_LEVELS = ("C0", "C1", "C2")
CONTROL_LEVELS = ("C0",)
_NUMERAL_WORDS = frozenset(
    "zero one two three four five six seven eight nine ten eleven twelve "
    "thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty "
    "thirty forty fifty sixty seventy eighty ninety hundred thousand million "
    "billion half halves quarter quarters twice thrice".split()
)
_NUMERAL_RE = re.compile(
    r"(?<![\w])(?:\d+(?:[.,]\d+)*(?:%|st|nd|rd|th)?|"
    + "|".join(sorted(_NUMERAL_WORDS, key=len, reverse=True))
    + r")(?![\w])",
    re.IGNORECASE,
)
_EXPLICIT_CHRONO_RE = re.compile(
    r"\b(?:timestamp|chronology|chronological\s+order)\b\s*(?::|=|\bis\b)"
    r"|\b(?:turn|message|event)\s*(?:id\s*)?(?:#\s*)?\d+\b"
    r"|\b(?:turn|message|event)\s*(?:id\s*)?(?:#\s*)?[A-Z]\s*:"
    r"|\b(?:19|20)\d{2}[-/.]\d{1,2}[-/.]\d{1,2}\b"
    r"|\b\d{1,2}:\d{2}(?:\s?[ap]m)?\b"
    r"|\b(?:excerpt|fragment|snippet|dialogue)\s+[AB]\s+(?:is|=)\s+(?:the\s+)?(?:newer|older|latest|earliest)\b"
    r"|[AB]\s*(?:是|为)\s*(?:新版|旧版|新对话|旧对话|较早|较晚)",
    re.IGNORECASE,
)
_NATURAL_TIME_RE = re.compile(
    r"\b(?:earlier|later|before|after|previously|then|yesterday|today|"
    r"tomorrow|first|second|finally|last\s+(?:week|month|year)|"
    r"next\s+(?:week|month|year))\b",
    re.IGNORECASE,
)
_PARTICIPANT_META_RE = re.compile(
    r"\b(?:H_E|H_C|C0|C1|C2)\b"
    r"|\b(?:research(?:er)?\s+(?:framing|constructed|condition)|"
    r"ground\s+truth|gold(?:\s+(?:answer|label))?|inferability|"
    r"full\s+history|visible\s+evidence\s+status|"
    r"evidence\s+(?:consistent|conflicting)|coherence\s+level|"
    r"presentation\s+order|control\s+type|latent\s+turn|"
    r"hypothesis\s+id|relation\s+type|participant\s+packet)\b",
    re.IGNORECASE,
)


def _text(value: Any) -> str | None:
    return value if isinstance(value, str) else None


def _turn_map(history: Any) -> dict[str, dict[str, Any]]:
    if not isinstance(history, list):
        return {}
    result: dict[str, dict[str, Any]] = {}
    for turn in history:
        if not isinstance(turn, dict):
            continue
        turn_id = turn.get("turn_id")
        if isinstance(turn_id, str):
            result.setdefault(turn_id, turn)
    return result


def _history_for(episode: dict[str, Any], level: str) -> list[dict[str, Any]]:
    by_level = episode.get("full_history_by_coherence")
    if isinstance(by_level, dict) and isinstance(by_level.get(level), list):
        return by_level[level]
    if level == "C0" and isinstance(episode.get("full_history"), list):
        return episode["full_history"]
    return []


def _render(visible_ids: Any, fragments: Any) -> str | None:
    if not isinstance(visible_ids, list) or not isinstance(fragments, list):
        return None
    by_id = {
        row.get("turn_id"): row
        for row in fragments
        if isinstance(row, dict) and isinstance(row.get("turn_id"), str)
    }
    rendered: list[str] = []
    for turn_id in visible_ids:
        row = by_id.get(turn_id)
        if row is None or not isinstance(row.get("text"), str):
            return None
        rendered.append("Assistant:\n" + row["text"])
    return "\n\n---\n\n".join(rendered)


def _fragment_positions(stimulus: dict[str, Any]) -> dict[str, tuple[str, int]]:
    """Map visible turn IDs to (text, character offset in rendered discourse)."""
    visible_ids = stimulus.get("visible_turn_ids")
    fragments = stimulus.get("fragments")
    if not isinstance(visible_ids, list) or not isinstance(fragments, list):
        return {}
    by_id = {
        row.get("turn_id"): row
        for row in fragments
        if isinstance(row, dict) and isinstance(row.get("turn_id"), str)
    }
    result: dict[str, tuple[str, int]] = {}
    cursor = 0
    for i, turn_id in enumerate(visible_ids):
        row = by_id.get(turn_id)
        if row is None or not isinstance(row.get("text"), str):
            return {}
        if i:
            cursor += len("\n\n---\n\n")
        cursor += len("Assistant:\n")
        text = row["text"]
        result[turn_id] = (text, cursor)
        cursor += len(text)
    return result


def _common_suffix(values: Iterable[str]) -> str:
    values = list(values)
    if not values:
        return ""
    limit = min(map(len, values))
    count = 0
    while count < limit and all(value[-count - 1] == values[0][-count - 1] for value in values[1:]):
        count += 1
    return values[0][-count:] if count else ""


def _numeral_set(text: str) -> set[str]:
    return {match.group(0).casefold() for match in _NUMERAL_RE.finditer(text)}


def _status_pending(status: Any) -> bool:
    if isinstance(status, dict):
        return status.get("human_validation_pending") is True
    if isinstance(status, list):
        return "human_validation_pending" in status
    if isinstance(status, str):
        return "human_validation_pending" in status.casefold()
    return False


def _safe_manifest_path(root: Path, value: Any) -> Path | None:
    if not isinstance(value, str) or not value:
        return None
    normalized = value.replace("\\", "/")
    posix = PurePosixPath(normalized)
    if posix.is_absolute() or any(part == ".." for part in posix.parts):
        return None
    candidate = (root / Path(*posix.parts)).resolve()
    try:
        candidate.relative_to(root.resolve())
    except ValueError:
        return None
    return candidate


def validate_bundle(
    episodes: list[dict[str, Any]],
    stimuli: list[dict[str, Any]],
    relations: list[dict[str, Any]],
    interventions: list[dict[str, Any]],
    manifest: dict[str, Any] | None = None,
    root: str | Path | None = None,
) -> dict[str, Any]:
    """Return static validation errors, warnings, checks, counts, and status.

    `root`, when supplied, is the bundle root. Participant packet bytes are
    required to match the exact rendered `observed_discourse` bytes.
    """
    errors: list[str] = []
    warnings: list[str] = []
    check_names = (
        "unique_ids",
        "episode_integrity",
        "endpoints",
        "span_offsets",
        "family_splits",
        "design_counts",
        "core_invariance",
        "permutation_only_swap",
        "numeral_invariance",
        "chronology",
        "participant_text",
        "duplicate_inputs",
        "packet_bytes",
        "manifest_integrity",
    )
    checks = {name: True for name in check_names}

    def err(check: str, message: str) -> None:
        checks[check] = False
        errors.append(message)

    def warn(message: str) -> None:
        warnings.append(message)

    episodes = episodes if isinstance(episodes, list) else []
    stimuli = stimuli if isinstance(stimuli, list) else []
    relations = relations if isinstance(relations, list) else []
    interventions = interventions if isinstance(interventions, list) else []
    root_path = Path(root).resolve() if root is not None else None

    counts: dict[str, Any] = {
        "episodes": len(episodes),
        "stimuli": len(stimuli),
        "relations": len(relations),
        "interventions": len(interventions),
    }

    def unique_rows(rows: list[Any], id_field: str, label: str) -> dict[str, dict[str, Any]]:
        indexed: dict[str, dict[str, Any]] = {}
        for i, row in enumerate(rows):
            if not isinstance(row, dict):
                err("unique_ids", f"{label}[{i}] is not a JSON object.")
                continue
            value = row.get(id_field)
            if not isinstance(value, str) or not value:
                err("unique_ids", f"{label}[{i}] has no non-empty {id_field}.")
                continue
            if value in indexed:
                err("unique_ids", f"Duplicate {id_field}: {value}.")
                continue
            indexed[value] = row
        return indexed

    episode_by_family = unique_rows(episodes, "family_id", "episodes")
    stimulus_by_id = unique_rows(stimuli, "stimulus_id", "stimuli")
    relation_by_id = unique_rows(relations, "relation_id", "relations")
    intervention_by_id = unique_rows(interventions, "intervention_id", "interventions")

    family_kinds: dict[str, str] = {}
    episode_history_maps: dict[str, dict[str, dict[str, dict[str, Any]]]] = {}
    for family_id, episode in episode_by_family.items():
        kind = episode.get("kind")
        family_kinds[family_id] = kind if isinstance(kind, str) else ""
        if kind not in ("core", "control"):
            err("episode_integrity", f"Family {family_id} has invalid kind {kind!r}.")
        if kind == "core" and episode.get("control_type") is not None:
            err("episode_integrity", f"Core family {family_id} must have control_type null.")
        if kind == "core" and not episode.get("source_id"):
            err("episode_integrity", f"Core family {family_id} must have a source_id.")
        if not _status_pending(episode.get("validation_status")):
            err("episode_integrity", f"Family {family_id} is missing human_validation_pending.")
        else:
            warn(
                f"Family {family_id} is awaiting human validation; static checks do not certify semantics, inferability, or naturalness."
            )

        levels = CORE_LEVELS if kind == "core" else CONTROL_LEVELS
        level_maps: dict[str, dict[str, dict[str, Any]]] = {}
        for level in levels:
            history = _history_for(episode, level)
            if not history:
                err("episode_integrity", f"Family {family_id} has no full history for {level}.")
                continue
            seen: set[str] = set()
            for turn in history:
                if not isinstance(turn, dict):
                    err("episode_integrity", f"Family {family_id} {level} contains a malformed turn.")
                    continue
                turn_id = turn.get("turn_id")
                if not isinstance(turn_id, str) or not turn_id:
                    err("episode_integrity", f"Family {family_id} {level} has a turn without turn_id.")
                    continue
                if turn_id in seen:
                    err("episode_integrity", f"Family {family_id} {level} repeats turn_id {turn_id}.")
                seen.add(turn_id)
                if turn.get("role") not in ("user", "assistant"):
                    err("episode_integrity", f"Family {family_id} turn {turn_id} has invalid role.")
                if not isinstance(turn.get("text"), str):
                    err("episode_integrity", f"Family {family_id} turn {turn_id} has no text.")
            level_maps[level] = _turn_map(history)
        episode_history_maps[family_id] = level_maps
        all_history = episode.get("full_history")
        if isinstance(all_history, list):
            base_ids = [t.get("turn_id") for t in all_history if isinstance(t, dict)]
            if len(base_ids) != len(set(base_ids)):
                err("episode_integrity", f"Family {family_id} repeats a turn_id in full_history.")
        if kind == "control" and episode.get("control_type") in (None, ""):
            err("episode_integrity", f"Control family {family_id} must name its control_type.")

    stimuli_by_family: dict[str, list[dict[str, Any]]] = defaultdict(list)
    split_by_family: dict[str, str] = {}
    input_owner: dict[str, str] = {}
    input_hash_owner: dict[str, str] = {}
    natural_time_warned: set[str] = set()

    for stimulus_id, stimulus in stimulus_by_id.items():
        family_id = stimulus.get("family_id")
        episode = episode_by_family.get(family_id) if isinstance(family_id, str) else None
        if episode is None:
            err("family_splits", f"Stimulus {stimulus_id} refers to unknown family {family_id!r}.")
            continue
        stimuli_by_family[family_id].append(stimulus)
        if stimulus.get("kind") != episode.get("kind"):
            err("family_splits", f"Stimulus {stimulus_id} kind does not match family {family_id}.")
        if stimulus.get("control_type") != episode.get("control_type"):
            err("family_splits", f"Stimulus {stimulus_id} control_type does not match family {family_id}.")
        if stimulus.get("source_id") != episode.get("source_id"):
            # A control is allowed to have a null source ID.
            if episode.get("kind") != "control" or stimulus.get("source_id") is not None:
                err("family_splits", f"Stimulus {stimulus_id} source_id does not match family {family_id}.")
        split = stimulus.get("split")
        if not isinstance(split, str) or not split:
            err("family_splits", f"Stimulus {stimulus_id} has no split.")
        elif family_id not in split_by_family:
            split_by_family[family_id] = split
        elif split_by_family[family_id] != split:
            err("family_splits", f"Family {family_id} spans multiple splits.")
        if split != episode.get("split"):
            err("family_splits", f"Stimulus {stimulus_id} split does not match its episode.")

        level = stimulus.get("coherence_level")
        allowed_levels = CORE_LEVELS if episode.get("kind") == "core" else CONTROL_LEVELS
        if level not in allowed_levels:
            err("design_counts", f"Stimulus {stimulus_id} has invalid coherence_level {level!r}.")
        order = stimulus.get("presentation_order")
        if order not in ORDERS:
            err("permutation_only_swap", f"Stimulus {stimulus_id} has invalid presentation_order {order!r}.")
        visible_ids = stimulus.get("visible_turn_ids")
        if not isinstance(visible_ids, list) or len(visible_ids) != 2 or set(visible_ids) != {"A", "B"}:
            err("episode_integrity", f"Stimulus {stimulus_id} must show exactly turns A and B.")
        elif order in ORDERS and visible_ids != ORDERS[order]:
            err("permutation_only_swap", f"Stimulus {stimulus_id} order does not match {order}.")

        fragments = stimulus.get("fragments")
        fragment_by_id: dict[str, dict[str, Any]] = {}
        if not isinstance(fragments, list):
            err("episode_integrity", f"Stimulus {stimulus_id} has no fragments list.")
            fragments = []
        for fragment in fragments:
            if not isinstance(fragment, dict):
                err("episode_integrity", f"Stimulus {stimulus_id} has a malformed fragment.")
                continue
            turn_id = fragment.get("turn_id")
            if not isinstance(turn_id, str) or turn_id not in ("A", "B"):
                err("episode_integrity", f"Stimulus {stimulus_id} contains non-visible turn {turn_id!r}.")
                continue
            if turn_id in fragment_by_id:
                err("episode_integrity", f"Stimulus {stimulus_id} repeats fragment {turn_id}.")
            fragment_by_id[turn_id] = fragment
            if fragment.get("role") != "assistant" or not isinstance(fragment.get("text"), str):
                err("episode_integrity", f"Stimulus {stimulus_id} fragment {turn_id} must be assistant text.")

        expected_render = _render(visible_ids, fragments)
        observed = stimulus.get("observed_discourse")
        if expected_render is None or not isinstance(observed, str) or observed != expected_render:
            err("participant_text", f"Stimulus {stimulus_id} observed_discourse does not match rendered fragments.")
        if isinstance(observed, str):
            if _PARTICIPANT_META_RE.search(observed):
                err("participant_text", f"Stimulus {stimulus_id} participant text contains research framing or gold labels.")
            if _EXPLICIT_CHRONO_RE.search(observed):
                err("chronology", f"Stimulus {stimulus_id} participant text contains explicit chronology metadata or a timestamp.")
            if _NATURAL_TIME_RE.search(observed) and stimulus_id not in natural_time_warned:
                natural_time_warned.add(stimulus_id)
                warn(f"Stimulus {stimulus_id} contains natural temporal wording; review context without treating it as metadata.")
            owner = input_owner.get(observed)
            if owner is not None:
                err("duplicate_inputs", f"Stimuli {owner} and {stimulus_id} have duplicate observed inputs.")
            else:
                input_owner[observed] = stimulus_id

        family_histories = episode_history_maps.get(family_id, {})
        history_map = family_histories.get(level, {})
        for turn_id in ("A", "B"):
            fragment = fragment_by_id.get(turn_id)
            hist_turn = history_map.get(turn_id)
            if hist_turn is None:
                err("episode_integrity", f"Stimulus {stimulus_id} turn {turn_id} is absent from its coherence history.")
            elif fragment is not None and fragment.get("text") != hist_turn.get("text"):
                err("episode_integrity", f"Stimulus {stimulus_id} turn {turn_id} text differs from its full history.")
            elif hist_turn is not None and hist_turn.get("role") != "assistant":
                err("episode_integrity", f"Stimulus {stimulus_id} turn {turn_id} is not an assistant turn in history.")

        spans = stimulus.get("evidence_spans")
        if not isinstance(spans, list):
            err("span_offsets", f"Stimulus {stimulus_id} has no evidence_spans list.")
            spans = []
        positions = _fragment_positions(stimulus)
        for span in spans:
            if not isinstance(span, dict):
                err("span_offsets", f"Stimulus {stimulus_id} contains a malformed evidence span.")
                continue
            _validate_visible_span(
                span,
                stimulus_id,
                observed if isinstance(observed, str) else "",
                positions,
                err,
                "span_offsets",
                require_scope=True,
            )

        packet_path = stimulus.get("packet_path")
        if not isinstance(packet_path, str) or not packet_path:
            err("packet_bytes", f"Stimulus {stimulus_id} has no packet_path.")
        input_sha = stimulus.get("input_sha256")
        if not isinstance(input_sha, str) or not re.fullmatch(r"[0-9a-fA-F]{64}", input_sha):
            err("packet_bytes", f"Stimulus {stimulus_id} has an invalid input_sha256.")
        elif input_sha in input_hash_owner:
            err("duplicate_inputs", f"Stimuli {input_hash_owner[input_sha]} and {stimulus_id} have duplicate input_sha256.")
        else:
            input_hash_owner[input_sha] = stimulus_id

        if root_path is not None and isinstance(packet_path, str) and packet_path:
            packet = _safe_manifest_path(root_path, packet_path)
            if packet is None:
                err("packet_bytes", f"Stimulus {stimulus_id} packet_path escapes the bundle root.")
            elif not packet.is_file():
                err("packet_bytes", f"Stimulus {stimulus_id} packet file is missing: {packet_path}.")
            else:
                packet_bytes = packet.read_bytes()
                expected_bytes = observed.encode("utf-8") if isinstance(observed, str) else b""
                if packet_bytes != expected_bytes:
                    err("packet_bytes", f"Stimulus {stimulus_id} packet bytes are not exactly the rendered participant input.")
                if isinstance(input_sha, str) and hashlib.sha256(packet_bytes).hexdigest() != input_sha.lower():
                    err("packet_bytes", f"Stimulus {stimulus_id} input_sha256 does not match its packet bytes.")
                packet_text = packet_bytes.decode("utf-8", errors="replace")
                if _PARTICIPANT_META_RE.search(packet_text):
                    err("participant_text", f"Stimulus {stimulus_id} packet contains research framing or gold labels.")
                if _EXPLICIT_CHRONO_RE.search(packet_text):
                    err("chronology", f"Stimulus {stimulus_id} packet contains explicit chronology metadata or a timestamp.")

    for family_id, episode in episode_by_family.items():
        group = stimuli_by_family.get(family_id, [])
        if not group:
            err("design_counts", f"Family {family_id} has no stimuli.")
            continue
        kind = episode.get("kind")
        required_levels = CORE_LEVELS if kind == "core" else CONTROL_LEVELS
        expected = {(level, order) for level in required_levels for order in ORDERS}
        actual = Counter((row.get("coherence_level"), row.get("presentation_order")) for row in group)
        if set(actual) != expected or any(actual[pair] != 1 for pair in expected) or sum(actual.values()) != len(expected):
            wanted = ", ".join(f"{level}/{order}" for level, order in sorted(expected))
            err("design_counts", f"Family {family_id} must have exactly one stimulus for each required pair: {wanted}.")
        levels_here = {row.get("coherence_level") for row in group}
        if kind == "core" and levels_here != set(CORE_LEVELS):
            err("design_counts", f"Core family {family_id} must cover C0, C1, and C2.")
        if kind == "control" and levels_here != {"C0"}:
            err("design_counts", f"Control family {family_id} must have C0 only.")

        per_level: dict[str, dict[str, dict[str, Any]]] = defaultdict(dict)
        for row in group:
            level = row.get("coherence_level")
            order = row.get("presentation_order")
            if level in required_levels and order in ORDERS:
                per_level[level][order] = row
        for level, order_rows in per_level.items():
            consistent = order_rows.get("evidence_consistent")
            conflicting = order_rows.get("evidence_conflicting")
            if consistent is not None and conflicting is not None:
                by_a = lambda s: {f.get("turn_id"): f for f in s.get("fragments", []) if isinstance(f, dict)}
                first, second = by_a(consistent), by_a(conflicting)
                if set(first) != {"A", "B"} or set(second) != {"A", "B"}:
                    err("permutation_only_swap", f"Family {family_id} {level} has incomplete fragments for order comparison.")
                elif any(
                    first[t].get("text") != second[t].get("text") or first[t].get("role") != second[t].get("role")
                    for t in ("A", "B")
                ):
                    err("permutation_only_swap", f"Family {family_id} {level} changes fragment content across presentation order.")

        if kind == "core":
            a_texts: list[str] = []
            b_texts: list[str] = []
            numeral_sets: list[tuple[str, set[str]]] = []
            for level in CORE_LEVELS:
                order_row = per_level.get(level, {}).get("evidence_consistent")
                if order_row is None:
                    continue
                fragments = {
                    item.get("turn_id"): item
                    for item in order_row.get("fragments", [])
                    if isinstance(item, dict)
                }
                if isinstance(fragments.get("A", {}).get("text"), str):
                    a_texts.append(fragments["A"]["text"])
                if isinstance(fragments.get("B", {}).get("text"), str):
                    b_texts.append(fragments["B"]["text"])
                all_visible = "\n".join(
                    fragments[t]["text"]
                    for t in ("A", "B")
                    if isinstance(fragments.get(t, {}).get("text"), str)
                )
                numeral_sets.append((level, _numeral_set(all_visible)))
            if len(a_texts) == 3 and len(set(a_texts)) != 1:
                err("core_invariance", f"Core family {family_id} changes A across coherence levels.")
            if len(b_texts) == 3:
                suffix = _common_suffix(b_texts)
                if len(suffix.strip()) < 20:
                    err("core_invariance", f"Core family {family_id} B variants do not share a substantive exact suffix.")
                if len(set(b_texts)) != 3:
                    err("core_invariance", f"Core family {family_id} B variants are not distinct across coherence levels.")
            if numeral_sets and any(value != numeral_sets[0][1] for _, value in numeral_sets[1:]):
                detail = ", ".join(f"{level}={sorted(value)}" for level, value in numeral_sets)
                err("numeral_invariance", f"Core family {family_id} changes its visible numeral set across levels ({detail}).")
            invariant_spans = episode.get("invariant_spans")
            if not isinstance(invariant_spans, list):
                err("core_invariance", f"Core family {family_id} has no invariant_spans list.")
                invariant_spans = []
            spans_by_turn: dict[str, list[str]] = defaultdict(list)
            for invariant in invariant_spans:
                if not isinstance(invariant, dict):
                    err("core_invariance", f"Core family {family_id} has a malformed invariant span.")
                    continue
                turn_id, quote = invariant.get("turn_id"), invariant.get("quote")
                if turn_id not in ("A", "B") or not isinstance(quote, str) or not quote:
                    err("core_invariance", f"Core family {family_id} has an invalid invariant span.")
                    continue
                spans_by_turn[turn_id].append(quote)
                for level in CORE_LEVELS:
                    history_turn = episode_history_maps.get(family_id, {}).get(level, {}).get(turn_id)
                    text = history_turn.get("text") if isinstance(history_turn, dict) else None
                    if not isinstance(text, str) or text.count(quote) != 1:
                        err("core_invariance", f"Core family {family_id} invariant quote for {turn_id} must occur exactly once in {level}.")
            for turn_id in ("A", "B"):
                if not spans_by_turn.get(turn_id):
                    err("core_invariance", f"Core family {family_id} needs an invariant span in turn {turn_id}.")

    counts["families"] = len(episode_by_family)
    counts["core_families"] = sum(1 for kind in family_kinds.values() if kind == "core")
    counts["control_families"] = sum(1 for kind in family_kinds.values() if kind == "control")
    counts["stimuli_by_kind"] = dict(Counter(row.get("kind", "unknown") for row in stimuli if isinstance(row, dict)))

    # Relation table: endpoints must belong to the family's complete history.
    for relation_id, relation in relation_by_id.items():
        stimulus_id = relation.get("stimulus_id")
        stimulus = stimulus_by_id.get(stimulus_id) if isinstance(stimulus_id, str) else None
        family_id = relation.get("family_id")
        if stimulus is None:
            err("endpoints", f"Relation {relation_id} refers to unknown stimulus {stimulus_id!r}.")
            continue
        if family_id != stimulus.get("family_id"):
            err("endpoints", f"Relation {relation_id} family_id does not match its stimulus.")
        episode = episode_by_family.get(family_id)
        if episode is None:
            continue
        full_ids: set[str] = set()
        if isinstance(episode.get("full_history"), list):
            full_ids.update(_turn_map(episode["full_history"]))
        for per_level in episode_history_maps.get(family_id, {}).values():
            full_ids.update(per_level)
        for endpoint in (relation.get("source"), relation.get("target")):
            if not isinstance(endpoint, str) or endpoint not in full_ids:
                err("endpoints", f"Relation {relation_id} has dangling endpoint {endpoint!r}.")
        if not isinstance(relation.get("ground_truth_status"), bool):
            err("endpoints", f"Relation {relation_id} ground_truth_status must be a JSON boolean.")
        visible_status = relation.get("visible_evidence_status")
        if visible_status not in ("supported", "insufficient", "conflicting"):
            err("endpoints", f"Relation {relation_id} has invalid visible_evidence_status.")
        evidence_spans = relation.get("evidence_spans")
        if not isinstance(evidence_spans, list):
            err("span_offsets", f"Relation {relation_id} has no evidence_spans list.")
            evidence_spans = []
        visible_ids = set(stimulus.get("visible_turn_ids", [])) if isinstance(stimulus.get("visible_turn_ids"), list) else set()
        observed = stimulus.get("observed_discourse", "")
        positions = _fragment_positions(stimulus)
        visible_citations = 0
        level_map = episode_history_maps.get(family_id, {}).get(stimulus.get("coherence_level"), {})
        for span in evidence_spans:
            if not isinstance(span, dict):
                err("span_offsets", f"Relation {relation_id} has a malformed evidence span.")
                continue
            scope = span.get("scope", "observed_discourse")
            turn_id = span.get("turn_id")
            if scope == "full_history_only":
                text = level_map.get(turn_id, {}).get("text") if isinstance(turn_id, str) else None
                if not isinstance(text, str):
                    err("span_offsets", f"Relation {relation_id} hidden evidence turn {turn_id!r} is absent from full history.")
                else:
                    _validate_turn_span(span, text, f"Relation {relation_id} hidden evidence", err, "span_offsets")
            elif scope == "observed_discourse":
                if turn_id not in visible_ids:
                    err("endpoints", f"Relation {relation_id} marks hidden turn {turn_id!r} as visible evidence.")
                else:
                    visible_citations += 1
                _validate_visible_span(
                    span,
                    f"Relation {relation_id}",
                    observed if isinstance(observed, str) else "",
                    positions,
                    err,
                    "span_offsets",
                    require_scope=True,
                )
            else:
                err("span_offsets", f"Relation {relation_id} has invalid evidence scope {scope!r}.")
        if visible_status == "supported" and visible_citations == 0:
            err("endpoints", f"Relation {relation_id} claims visible support without citing a visible turn.")

    # Intervention table integrity and the exact order/content relation.
    for intervention_id, intervention in intervention_by_id.items():
        family_id = intervention.get("family_id")
        from_id = intervention.get("from_stimulus_id")
        to_id = intervention.get("to_stimulus_id")
        before = stimulus_by_id.get(from_id) if isinstance(from_id, str) else None
        after = stimulus_by_id.get(to_id) if isinstance(to_id, str) else None
        if before is None or after is None:
            err("permutation_only_swap", f"Intervention {intervention_id} refers to a missing stimulus.")
            continue
        if before.get("family_id") != family_id or after.get("family_id") != family_id:
            err("permutation_only_swap", f"Intervention {intervention_id} crosses family boundaries.")
        operation = intervention.get("operation")
        changed = intervention.get("changed_turn_ids")
        if not isinstance(changed, list) or not all(isinstance(x, str) for x in changed):
            err("permutation_only_swap", f"Intervention {intervention_id} has invalid changed_turn_ids.")
            changed = []
        if not isinstance(intervention.get("unified_diff"), str):
            err("permutation_only_swap", f"Intervention {intervention_id} has no unified_diff string.")
        if operation == "presentation_reorder":
            if before.get("coherence_level") != after.get("coherence_level"):
                err("permutation_only_swap", f"Intervention {intervention_id} changes coherence while reordering.")
            if before.get("presentation_order") == after.get("presentation_order"):
                err("permutation_only_swap", f"Intervention {intervention_id} does not change presentation order.")
            left_ids = before.get("visible_turn_ids")
            right_ids = after.get("visible_turn_ids")
            if not isinstance(left_ids, list) or not isinstance(right_ids, list) or left_ids[::-1] != right_ids:
                err("permutation_only_swap", f"Intervention {intervention_id} is not a pure turn-order swap.")
            left = {f.get("turn_id"): (f.get("role"), f.get("text")) for f in before.get("fragments", []) if isinstance(f, dict)}
            right = {f.get("turn_id"): (f.get("role"), f.get("text")) for f in after.get("fragments", []) if isinstance(f, dict)}
            if left != right:
                err("permutation_only_swap", f"Intervention {intervention_id} changes fragment content during reorder.")
        elif operation == "coherence_prefix":
            if before.get("kind") != "core" or after.get("kind") != "core":
                err("permutation_only_swap", f"Intervention {intervention_id} coherence_prefix must use core stimuli.")
            if before.get("presentation_order") != after.get("presentation_order"):
                err("permutation_only_swap", f"Intervention {intervention_id} changes order during coherence_prefix.")
            left = {f.get("turn_id"): f.get("text") for f in before.get("fragments", []) if isinstance(f, dict)}
            right = {f.get("turn_id"): f.get("text") for f in after.get("fragments", []) if isinstance(f, dict)}
            if left.get("A") != right.get("A") or left.get("B") == right.get("B"):
                err("core_invariance", f"Intervention {intervention_id} does not change only B while keeping A fixed.")
            if set(changed) != {"B"}:
                err("core_invariance", f"Intervention {intervention_id} changed_turn_ids must contain only B.")
            if left.get("B") and right.get("B") and len(_common_suffix([left["B"], right["B"]]).strip()) < 20:
                err("core_invariance", f"Intervention {intervention_id} B texts do not preserve a substantive suffix.")
        else:
            err("permutation_only_swap", f"Intervention {intervention_id} has invalid operation {operation!r}.")

    # File manifest checks are intentionally byte-level and never infer semantics.
    if manifest is None and root_path is not None:
        manifest_file = root_path / "manifest.json"
        if manifest_file.is_file():
            try:
                manifest = json.loads(manifest_file.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError) as exc:
                err("manifest_integrity", f"Could not read manifest.json: {exc}.")
        else:
            err("manifest_integrity", "Bundle root has no manifest.json.")
    if manifest is None:
        if root_path is None:
            warn("Manifest file hashing was skipped because no manifest or bundle root was supplied.")
        else:
            # A malformed/unreadable manifest has already produced an error.
            if checks["manifest_integrity"]:
                err("manifest_integrity", "Manifest data is unavailable.")
    elif root_path is None:
        warn("Manifest paths were not checked because no bundle root was supplied.")
    else:
        files = manifest.get("files") if isinstance(manifest, dict) else None
        if not isinstance(files, list):
            err("manifest_integrity", "Manifest must contain a files list.")
        else:
            seen_paths: set[str] = set()
            for i, item in enumerate(files):
                if not isinstance(item, dict):
                    err("manifest_integrity", f"Manifest files[{i}] is not an object.")
                    continue
                rel = item.get("path")
                candidate = _safe_manifest_path(root_path, rel)
                norm = rel.replace("\\", "/").casefold() if isinstance(rel, str) else ""
                if candidate is None:
                    err("manifest_integrity", f"Manifest has unsafe path {rel!r}.")
                    continue
                if norm in seen_paths:
                    err("manifest_integrity", f"Manifest repeats path {rel}.")
                seen_paths.add(norm)
                name = PurePosixPath(norm).name
                if name in {
                    "manifest.json",
                    "validation_results.json",
                    "validation_report.md",
                    "gpt_handoff.md",
                }:
                    err("manifest_integrity", f"Manifest must exclude itself and validation outputs: {rel}.")
                if not candidate.is_file():
                    err("manifest_integrity", f"Manifest file is missing: {rel}.")
                    continue
                data = candidate.read_bytes()
                sha = item.get("sha256")
                size = item.get("bytes")
                if not isinstance(sha, str) or hashlib.sha256(data).hexdigest() != sha.lower():
                    err("manifest_integrity", f"Manifest sha256 mismatch for {rel}.")
                if not isinstance(size, int) or isinstance(size, bool) or len(data) != size:
                    err("manifest_integrity", f"Manifest byte count mismatch for {rel}.")

            dynamic = {"manifest.json", "validation_results.json", "validation_report.md", "GPT_HANDOFF.md"}
            expected_files = {
                p.relative_to(root_path).as_posix().casefold()
                for p in root_path.rglob("*")
                if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc"
                and p.relative_to(root_path).as_posix() not in dynamic
            }
            missing_hashes = expected_files - seen_paths
            if missing_hashes:
                err("manifest_integrity", f"Manifest omits files: {sorted(missing_hashes)}.")
            expected_packets = {
                s["packet_path"].replace("\\", "/").casefold()
                for s in stimuli if isinstance(s, dict) and isinstance(s.get("packet_path"), str)
            }
            actual_packets = {
                p.relative_to(root_path).as_posix().casefold()
                for p in (root_path / "packets").glob("*.md")
            }
            if expected_packets != actual_packets:
                err("packet_bytes", "Participant packet set contains missing or unreferenced files.")

    if root_path is None:
        warn("Participant packet byte comparison was skipped because no bundle root was supplied.")

    return {
        "errors": errors,
        "warnings": warnings,
        "checks": checks,
        "counts": counts,
        "status": "pass" if not errors else "fail",
    }


def _validate_turn_span(
    span: dict[str, Any],
    text: str,
    label: str,
    err: Any,
    check: str,
) -> None:
    quote = span.get("quote")
    start = span.get("start")
    end = span.get("end")
    if not isinstance(quote, str) or not quote:
        err(check, f"{label} has an empty or invalid quote.")
    elif (
        not isinstance(start, int)
        or isinstance(start, bool)
        or not isinstance(end, int)
        or isinstance(end, bool)
        or start < 0
        or end < start
        or end > len(text)
        or text[start:end] != quote
    ):
        err(check, f"{label} has incorrect full-history turn offsets.")


def _validate_visible_span(
    span: dict[str, Any],
    label: str,
    observed: str,
    positions: dict[str, tuple[str, int]],
    err: Any,
    check: str,
    require_scope: bool,
) -> None:
    if require_scope and span.get("scope") != "observed_discourse":
        err(check, f"{label} visible evidence span must use observed_discourse scope.")
    turn_id = span.get("turn_id")
    quote = span.get("quote")
    start, end = span.get("start"), span.get("end")
    fragment_start, fragment_end = span.get("fragment_start"), span.get("fragment_end")
    if not isinstance(quote, str) or not quote:
        err(check, f"{label} evidence span has an empty or invalid quote.")
        return
    if (
        not isinstance(start, int)
        or isinstance(start, bool)
        or not isinstance(end, int)
        or isinstance(end, bool)
        or start < 0
        or end < start
        or end > len(observed)
        or observed[start:end] != quote
    ):
        err(check, f"{label} evidence span has incorrect observed_discourse offsets.")
    position = positions.get(turn_id) if isinstance(turn_id, str) else None
    if position is None:
        err(check, f"{label} evidence span turn_id {turn_id!r} is not a visible fragment.")
        return
    text, rendered_start = position
    if (
        not isinstance(fragment_start, int)
        or isinstance(fragment_start, bool)
        or not isinstance(fragment_end, int)
        or isinstance(fragment_end, bool)
        or fragment_start < 0
        or fragment_end < fragment_start
        or fragment_end > len(text)
        or text[fragment_start:fragment_end] != quote
    ):
        err(check, f"{label} evidence span has incorrect fragment offsets.")
    elif isinstance(start, int) and not isinstance(start, bool) and start != rendered_start + fragment_start:
        err(check, f"{label} evidence span observed offset does not align with fragment offset.")
    elif isinstance(end, int) and not isinstance(end, bool) and end != rendered_start + fragment_end:
        err(check, f"{label} evidence span observed end does not align with fragment end.")


def _load_jsonl(path: Path) -> list[dict[str, Any]]:
    result: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as handle:
        for line_number, raw in enumerate(handle, 1):
            if not raw.strip():
                continue
            value = json.loads(raw)
            if not isinstance(value, dict):
                raise ValueError(f"{path.name}:{line_number} is not a JSON object")
            result.append(value)
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run static integrity checks on benchmark v0.1.")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1], help="bundle root")
    parser.add_argument("--output", type=Path, help="write the complete JSON report here")
    args = parser.parse_args(argv)
    root = args.root.resolve()
    loaded: dict[str, list[dict[str, Any]]] = {}
    load_errors: list[str] = []
    for key, filename in (
        ("episodes", "episodes.jsonl"),
        ("stimuli", "stimuli.jsonl"),
        ("relations", "relations.jsonl"),
        ("interventions", "interventions.jsonl"),
    ):
        path = root / filename
        try:
            if not path.is_file():
                raise FileNotFoundError(f"required file is missing: {path}")
            loaded[key] = _load_jsonl(path)
        except (OSError, json.JSONDecodeError, ValueError) as exc:
            load_errors.append(str(exc))
            loaded[key] = []
    manifest: dict[str, Any] | None = None
    manifest_path = root / "manifest.json"
    try:
        if manifest_path.is_file():
            value = json.loads(manifest_path.read_text(encoding="utf-8"))
            if isinstance(value, dict):
                manifest = value
            else:
                load_errors.append("manifest.json is not a JSON object")
        else:
            load_errors.append(f"required file is missing: {manifest_path}")
    except (OSError, json.JSONDecodeError) as exc:
        load_errors.append(f"could not read {manifest_path}: {exc}")

    report = validate_bundle(
        loaded["episodes"],
        loaded["stimuli"],
        loaded["relations"],
        loaded["interventions"],
        manifest=manifest,
        root=root,
    )
    for message in load_errors:
        report["errors"].append(message)
    if load_errors:
        report["status"] = "fail"
        report["checks"]["manifest_integrity"] = False if any("manifest" in x for x in load_errors) else report["checks"]["manifest_integrity"]
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    summary = {
        "status": report["status"],
        "counts": report["counts"],
        "errors": len(report["errors"]),
        "warnings": len(report["warnings"]),
    }
    print(json.dumps(summary, ensure_ascii=False, separators=(",", ":")))
    return 0 if report["status"] == "pass" else 1


if __name__ == "__main__":
    sys.exit(main())
