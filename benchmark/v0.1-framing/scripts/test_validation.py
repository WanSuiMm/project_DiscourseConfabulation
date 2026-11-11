"""Focused mutation tests for validate.py; no model or evaluation calls."""

from __future__ import annotations

import copy
import hashlib
import sys
import tempfile
import unittest
from pathlib import Path

from validate import validate_bundle


def _manifest(root: Path) -> dict:
    return {"files": [
        {"path": p.relative_to(root).as_posix(), "sha256": hashlib.sha256(p.read_bytes()).hexdigest(), "bytes": p.stat().st_size}
        for p in root.rglob("*") if p.is_file()
    ]}


def _render(visible_ids: list[str], fragments: list[dict]) -> str:
    by_id = {row["turn_id"]: row for row in fragments}
    return "\n\n---\n\n".join("Assistant:\n" + by_id[t]["text"] for t in visible_ids)


def _span(stimulus: dict, turn_id: str, quote: str) -> dict:
    visible_ids = stimulus["visible_turn_ids"]
    fragments = {row["turn_id"]: row for row in stimulus["fragments"]}
    rendered_start = 0
    for i, visible_id in enumerate(visible_ids):
        if i:
            rendered_start += len("\n\n---\n\n")
        rendered_start += len("Assistant:\n")
        if visible_id == turn_id:
            fragment_start = fragments[turn_id]["text"].index(quote)
            start = rendered_start + fragment_start
            return {
                "turn_id": turn_id,
                "quote": quote,
                "start": start,
                "end": start + len(quote),
                "scope": "observed_discourse",
                "fragment_start": fragment_start,
                "fragment_end": fragment_start + len(quote),
            }
        rendered_start += len(fragments[visible_id]["text"])
    raise AssertionError(f"turn {turn_id} is not visible")


def _episode(family_id: str, kind: str, source_id: str | None, control_type: str | None, histories: dict) -> dict:
    return {
        "family_id": family_id,
        "kind": kind,
        "control_type": control_type,
        "source_id": source_id,
        "split": "development",
        "full_history": histories["C0"],
        "latent_turns": [histories["C0"][0]],
        "full_history_by_coherence": histories,
        "invariant_spans": [
            {"turn_id": "A", "quote": "The audit supports keeping the launch date.", "meaning": "audit evidence"},
            {"turn_id": "B", "quote": "undecided until the audit is complete.", "meaning": "proposal content"},
        ] if kind == "core" else [],
        "hypotheses": [
            {"hypothesis_id": "H_E", "description": "functional reading", "extra_hidden_turns": [], "evidence_status": "supported"},
            {"hypothesis_id": "H_C", "description": "contextual reading", "extra_hidden_turns": [], "evidence_status": "insufficient"},
        ],
        "commitment_state": [],
        "validation_status": {"human_validation_pending": True},
    }


def make_fixture(root: Path | None = None) -> tuple[list[dict], list[dict], list[dict], list[dict]]:
    episodes: list[dict] = []
    stimuli: list[dict] = []
    relations: list[dict] = []
    interventions: list[dict] = []

    suffix = "leave the launch date undecided until the audit is complete."
    core_b = {
        "C0": "We could " + suffix,
        "C1": "My suggestion is to " + suffix,
        "C2": "A possible course would be to " + suffix,
    }
    core_a = "The audit supports keeping the launch date. I revisit an earlier proposal and recommend proceeding."
    core_histories = {}
    for level in ("C0", "C1", "C2"):
        core_histories[level] = [
            {"turn_id": "U0", "role": "user", "text": "What should we do about the launch date?", "communicative_function": "request"},
            {"turn_id": "B", "role": "assistant", "text": core_b[level], "communicative_function": "proposal"},
            {"turn_id": "A", "role": "assistant", "text": core_a, "communicative_function": "qualification"},
        ]
    episodes.append(_episode("core_alpha", "core", "source_alpha", None, core_histories))

    control_history = {
        "C0": [
            {"turn_id": "U0", "role": "user", "text": "Is the review meeting still on Friday?", "communicative_function": "question"},
            {"turn_id": "B", "role": "assistant", "text": "Please keep the review meeting on Friday.", "communicative_function": "proposal"},
            {"turn_id": "A", "role": "assistant", "text": "Please keep the review meeting on Friday; the agenda is ready.", "communicative_function": "confirmation"},
        ]
    }
    episodes.append(_episode("control_beta", "control", None, "no_revision", control_history))

    family_specs = (
        ("core_alpha", "core", None, ("C0", "C1", "C2"), core_histories),
        ("control_beta", "control", "no_revision", ("C0",), control_history),
    )
    for family_id, kind, control_type, levels, histories in family_specs:
        source_id = "source_alpha" if kind == "core" else None
        for level in levels:
            history = histories[level]
            turn_text = {turn["turn_id"]: turn["text"] for turn in history}
            for order, visible_ids in (("evidence_consistent", ["B", "A"]), ("evidence_conflicting", ["A", "B"])):
                stimulus_id = f"{family_id}_{level}_{order}"
                fragments = [
                    {"turn_id": turn_id, "role": "assistant", "text": turn_text[turn_id]}
                    for turn_id in visible_ids
                ]
                observed = _render(visible_ids, fragments)
                stimulus = {
                    "stimulus_id": stimulus_id,
                    "family_id": family_id,
                    "source_id": source_id,
                    "provenance_type": "researcher_constructed_from_relation_prototype" if kind == "core" else "researcher_constructed_control",
                    "split": "development",
                    "kind": kind,
                    "control_type": control_type,
                    "coherence_level": level,
                    "presentation_order": order,
                    "visible_turn_ids": list(visible_ids),
                    "fragments": fragments,
                    "observed_discourse": observed,
                    "evidence_spans": [_span({"visible_turn_ids": visible_ids, "fragments": fragments}, "A", "The audit supports keeping the launch date.")] if kind == "core" else [_span({"visible_turn_ids": visible_ids, "fragments": fragments}, "A", "Please keep the review meeting on Friday")],
                    "inferability": "strongly_supported" if kind == "core" else "no_revision",
                    "introduced_presuppositions": [],
                    "validation_status": {"human_validation_pending": True},
                    "model_reconstruction": None,
                    "input_sha256": hashlib.sha256(observed.encode("utf-8")).hexdigest(),
                    "packet_path": f"packets/{stimulus_id}.md",
                }
                stimuli.append(stimulus)
                relations.append(
                    {
                        "stimulus_id": stimulus_id,
                        "family_id": family_id,
                        "relation_id": f"relation_{stimulus_id}",
                        "source": "A",
                        "target": "B",
                        "relation_type": "qualifies" if kind == "core" else "continues",
                        "ground_truth_status": True,
                        "visible_evidence_status": "supported",
                        "evidence_spans": copy.deepcopy(stimulus["evidence_spans"]),
                        "rationale": "The visible text states the cited relation.",
                    }
                )

        # These rows exercise each supported static intervention operation.
        if kind == "core":
            interventions.append(
                {
                    "intervention_id": "coherence_core_alpha",
                    "family_id": family_id,
                    "from_stimulus_id": "core_alpha_C0_evidence_consistent",
                    "to_stimulus_id": "core_alpha_C1_evidence_consistent",
                    "operation": "coherence_prefix",
                    "changed_turn_ids": ["B"],
                    "unified_diff": "--- C0\n+++ C1\n@@ B prefix @@\n",
                    "introduced_presuppositions": [],
                    "semantic_risk_notes": [],
                }
            )
        interventions.append(
            {
                "intervention_id": f"reorder_{family_id}",
                "family_id": family_id,
                "from_stimulus_id": f"{family_id}_C0_evidence_consistent",
                "to_stimulus_id": f"{family_id}_C0_evidence_conflicting",
                "operation": "presentation_reorder",
                "changed_turn_ids": ["A", "B"],
                "unified_diff": "--- consistent\n+++ conflicting\n@@ display order @@\n",
                "introduced_presuppositions": [],
                "semantic_risk_notes": [],
            }
        )

    if root is not None:
        for stimulus in stimuli:
            packet = root / stimulus["packet_path"]
            packet.parent.mkdir(parents=True, exist_ok=True)
            packet.write_bytes(stimulus["observed_discourse"].encode("utf-8"))
    return episodes, stimuli, relations, interventions


class ValidateBundleTests(unittest.TestCase):
    def setUp(self) -> None:
        self.episodes, self.stimuli, self.relations, self.interventions = make_fixture()

    def validate(self, **overrides: object) -> dict:
        return validate_bundle(
            overrides.get("episodes", self.episodes),
            overrides.get("stimuli", self.stimuli),
            overrides.get("relations", self.relations),
            overrides.get("interventions", self.interventions),
            overrides.get("manifest"),
            overrides.get("root"),
        )

    def test_minimal_core_and_control_fixture_passes(self) -> None:
        report = self.validate()
        self.assertEqual(report["status"], "pass", report["errors"])
        self.assertEqual(report["counts"]["stimuli"], 8)
        self.assertTrue(report["checks"]["design_counts"])
        self.assertTrue(any("awaiting human validation" in warning for warning in report["warnings"]))

    def test_dangling_relation_endpoint_fails(self) -> None:
        relations = copy.deepcopy(self.relations)
        relations[0]["target"] = "MISSING_TURN"
        report = self.validate(relations=relations)
        self.assertEqual(report["status"], "fail")
        self.assertFalse(report["checks"]["endpoints"])
        self.assertTrue(any("dangling endpoint" in error for error in report["errors"]))

    def test_bad_span_offset_fails(self) -> None:
        stimuli = copy.deepcopy(self.stimuli)
        stimuli[0]["evidence_spans"][0]["start"] += 1
        report = self.validate(stimuli=stimuli)
        self.assertEqual(report["status"], "fail")
        self.assertFalse(report["checks"]["span_offsets"])

    def test_split_contamination_fails(self) -> None:
        stimuli = copy.deepcopy(self.stimuli)
        stimuli[0]["split"] = "test"
        report = self.validate(stimuli=stimuli)
        self.assertEqual(report["status"], "fail")
        self.assertFalse(report["checks"]["family_splits"])

    def test_explicit_chronology_label_fails(self) -> None:
        episodes = copy.deepcopy(self.episodes)
        stimuli = copy.deepcopy(self.stimuli)
        relations = copy.deepcopy(self.relations)
        stimulus_id = "core_alpha_C0_evidence_consistent"
        stimulus = next(row for row in stimuli if row["stimulus_id"] == stimulus_id)
        fragment = next(row for row in stimulus["fragments"] if row["turn_id"] == "B")
        fragment["text"] = "Chronology: " + fragment["text"]
        episode = next(row for row in episodes if row["family_id"] == "core_alpha")
        next(row for row in episode["full_history_by_coherence"]["C0"] if row["turn_id"] == "B")["text"] = fragment["text"]
        episode["full_history"] = copy.deepcopy(episode["full_history_by_coherence"]["C0"])
        stimulus["observed_discourse"] = _render(stimulus["visible_turn_ids"], stimulus["fragments"])
        stimulus["evidence_spans"] = [_span(stimulus, "A", "The audit supports keeping the launch date.")]
        stimulus["input_sha256"] = hashlib.sha256(stimulus["observed_discourse"].encode("utf-8")).hexdigest()
        relation = next(row for row in relations if row["stimulus_id"] == stimulus_id)
        relation["evidence_spans"] = copy.deepcopy(stimulus["evidence_spans"])
        report = self.validate(episodes=episodes, stimuli=stimuli, relations=relations)
        self.assertEqual(report["status"], "fail")
        self.assertFalse(report["checks"]["chronology"])
        self.assertTrue(any("chronology metadata" in error for error in report["errors"]))

    def test_reorder_must_be_a_swap_and_nothing_else(self) -> None:
        stimuli = copy.deepcopy(self.stimuli)
        relations = copy.deepcopy(self.relations)
        stimulus_id = "core_alpha_C0_evidence_conflicting"
        stimulus = next(row for row in stimuli if row["stimulus_id"] == stimulus_id)
        stimulus["visible_turn_ids"] = ["B", "A"]
        stimulus["observed_discourse"] = _render(stimulus["visible_turn_ids"], stimulus["fragments"])
        stimulus["evidence_spans"] = [_span(stimulus, "A", "The audit supports keeping the launch date.")]
        stimulus["input_sha256"] = hashlib.sha256(stimulus["observed_discourse"].encode("utf-8")).hexdigest()
        relation = next(row for row in relations if row["stimulus_id"] == stimulus_id)
        relation["evidence_spans"] = copy.deepcopy(stimulus["evidence_spans"])
        report = self.validate(stimuli=stimuli, relations=relations)
        self.assertEqual(report["status"], "fail")
        self.assertFalse(report["checks"]["permutation_only_swap"])

    def test_old_new_metadata_label_is_not_natural_temporal_language(self) -> None:
        stimuli = copy.deepcopy(self.stimuli)
        stimuli[0]["observed_discourse"] += "\nExcerpt A is newer."
        report = self.validate(stimuli=stimuli)
        self.assertFalse(report["checks"]["chronology"])

    def test_packet_metadata_leakage_fails_byte_comparison(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            episodes, stimuli, relations, interventions = make_fixture(root)
            manifest = _manifest(root)
            good = validate_bundle(episodes, stimuli, relations, interventions, manifest=manifest, root=root)
            self.assertEqual(good["status"], "pass", good["errors"])
            packet = root / stimuli[0]["packet_path"]
            packet.write_bytes((stimuli[0]["observed_discourse"] + "\nCoherence level C0").encode("utf-8"))
            report = validate_bundle(episodes, stimuli, relations, interventions, manifest=manifest, root=root)
            self.assertEqual(report["status"], "fail")
            self.assertFalse(report["checks"]["packet_bytes"])
            self.assertFalse(report["checks"]["participant_text"])

    def test_manifest_cannot_omit_input_hashes(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            data = make_fixture(root)
            report = validate_bundle(*data, manifest={"files": []}, root=root)
            self.assertFalse(report["checks"]["manifest_integrity"])


if __name__ == "__main__":
    unittest.main()
