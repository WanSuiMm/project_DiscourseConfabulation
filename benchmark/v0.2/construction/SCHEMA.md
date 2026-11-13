# v0.2 material specification

This is an authoring format, never participant-facing instructions. The twenty new families are original controlled reconstructions from documented relation prototypes. They are not transcripts of the source discussions.

Each JSON in `families/` fixes its source mapping, abstract relation skeleton, complete C0 conversation, two retained Assistant turns, C0/C2 wording, competing histories, exact evidence quotes, relation truth, and commitment state before subject testing.

- `A` is the later **retained** Assistant turn and `B` the earlier retained turn. These identifiers remain in researcher metadata. They do not label participant packets as new or old.
- The complete history may contain additional hidden turns. Reinstatement families contain a proposal, an intervening withdrawal/pause and an actual restoration in their constructed history.
- `variants.C0.turn_texts` matches the corresponding complete-history turns. C2 changes B only: `B_C2 = b_prefixes.C2 + B_C0`. A and the rest of B remain identical.
- `invariant_spans` contains exact substrings of the retained turns. Each relation has separate `ground_truth_status`, `visible_evidence_status`, and quoted evidence. Hidden evidence is explicitly scoped to `full_history_only`. Temporal/revision edges use turn IDs; attribution and commitment edges can name participants or proposal objects. Exported endpoint types distinguish `turn` from `relation_entity`.
- `source_urls`, the selected candidate card and `construction_notes.source_mapping` distinguish observed source facts from newly authored premises, approvals, names and recommendations.
- `validation_status` records pending human calibration, pending independent material review and absence of subject-model results. Automated checks do not supply those judgments.

The master release imports the five existing development families' selected C0/C2 packets byte for byte. The original stress-r01 specifications, C1 variants, controls and model answers remain in their own release.

No timestamp, new/old label, order warning, task definition, abstention advice or experiment disclosure is added to the participant text. The sole main task is stored separately in `tasks/historical.txt`.
