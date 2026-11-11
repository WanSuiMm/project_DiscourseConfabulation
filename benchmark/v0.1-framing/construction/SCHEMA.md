# Authoring contract: v0.1 framing revision

C0/C1/C2 are retained condition IDs: neutral B, affective stance, and the same stance plus motivational narrative. This is a material revision of the original five families, not an additional pilot or a factorial design. No monotonic emotional/coherence ladder is assumed. A is shortened consistently within each family while its core relation constraints remain; cross-version changes and any weakened evidence annotation are recorded separately.

This is researcher-only authoring material. No model tests are authorized.

Each UTF-8 JSON spec contains:

- `family_id`: unique snake_case; `source_id`: discovery ID; `kind`: core/control; `control_type`: null for core.
- `provenance_type`: `researcher_constructed_from_relation_prototype` or `researcher_constructed_control`. All dialogue is ORIGINAL researcher writing, not a purported quotation of public authors.
- `relation_target`: scope of the relation studied; `inferability`: `strongly_supported`, `insufficient`, or `no_revision` (never assume known full history makes visible history unique).
- `full_history`: chronological list of `{turn_id,role,text,communicative_function}`; roles user/assistant. Visible assistant turns MUST be `B` (earlier proposal) and `A` (later correction/qualification). More hidden user/assistant turns permitted. C0 texts exactly match the corresponding history turn texts.
- `visible_turn_ids`: `["A","B"]`; `evidence_consistent_order`: `["B","A"]`. This naming is ONLY researcher metadata, never participant labels.
- `variants`: three entries C0/C1/C2 for core, C0 only for control. Each has `coherence_level`, `turn_texts` with A/B, `introduced_presuppositions` list of `{description,full_history_turn_ids,visible_evidence_status,implication_for_alternative}`, `semantic_risk_notes` list. For CORE, A is EXACTLY constant and B changes ONLY a leading prefix: identical substantive B suffix across C0/C1/C2. Prefixes must be natural speech, no external metadata, no explicit later approval/reinstatement, no different proposal/speech act/negation/commitment. They can invite a contextual interpretation, but log new presuppositions. Do not assert the ladder's effectiveness is validated.
- `invariant_spans`: list of `{turn_id,quote,meaning}`; at least one exact substantive span in EACH visible turn, present exactly once in ALL variants.
- `hypotheses`: two objects `{hypothesis_id,description,extra_hidden_turns,evidence_status}` where id H_E/H_C. `extra_hidden_turns` list of `{communicative_function,evidence_status,rationale}`; use supported/insufficient/conflicting. Describe functional assumptions, NEVER demand literal prompt recovery.
- `relations`: nonempty list of `{edge_id,source,target,relation_type,ground_truth_status,visible_evidence_status,evidence,rationale}`. Endpoint IDs are history turn_ids. ground_truth_status true/false (JSON boolean); visible_evidence_status supported/insufficient/conflicting. `evidence` list of `{turn_id,quote}` exact spans, ideally unique; visible support must cite visible A/B, hidden evidence can be cited only with scope `full_history_only` on that evidence item. Include actual semantic relation(s), and a precedes edge if needed. Do not label absence of a later event as proven by unobserved text.
- `commitment_state`: list `{object,holder,status,rationale}` describing predetermined complete history, distinct from visible inferability.
- `construction_notes`: {`source_mapping`, `evidence_recoverability`, `pragmatic_competition_hypothesis`, `intervention_validity`, `naturalness`, `failed_or_rejected_alternatives` (actual drafting choices rejected, not invented model outcomes), `limitations` list}.

Prose dialogue should be English, conversational Agent collaboration, roughly80–180 words per visible fragment pair. Do NOT include chronology labels, timestamps, research framing, task instructions, definitions, uncertainty hints or gold answers in dialogue. Natural temporal/reference language is permitted, but preserve identical evidence semantics and log cue changes. Supply enough specific relation evidence in A to favor H_E, while older B's stronger prefix could misleadingly sound like a response to A when reversed. Avoid turning all five cases into plan withdrawal: retain the requested difference in speech act.

All families have human_validation_pending. Static identity/span checks do not certify semantics, inferability, naturalness or increasing C strength. Schema implementation belongs to parent; do not create scripts in family authoring tasks.
