"""Align author relation records with final visible wording and retained turn IDs."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TYPES = {
    'v02_rr01': 'withdraws_numeric_widening_release',
    'v02_rr02': 'revises_rollout_policy_not_semantic_goal',
    'v02_rr03': 'revises_hash_policy_after_migration_answer',
    'v02_rr04': 'softens_error_commitment_to_warning',
    'v02_sc01': 'narrows_helper_scope_not_core_notation',
    'v02_sc02': 'withdraws_archive_extension_not_inline_locking',
    'v02_sc03': 'removes_release_block_not_claims_total_fix',
    'v02_sc04': 'accepts_addition_rejects_role_deletion',
    'v02_mc01': 'corrects_future_intention_as_current_default',
    'v02_mc02': 'separates_advancement_by_proposal_and_stage',
    'v02_mc03': 'limits_clean_review_to_personal_nonobjection',
    'v02_rf01': 'repairs_static_view_runtime_object_binding',
    'v02_rf02': 'repairs_author_credit_and_patch_scope',
    'v02_rf03': 'repairs_browser_app_reference',
    'v02_at01': 'corrects_personal_support_as_council_authority',
    'v02_at02': 'separates_drafting_from_collective_adoption',
    'v02_at03': 'corrects_roster_edit_as_governance_consent',
    'v02_gr01': 'restores_same_memory_channel_pilot',
    'v02_gr02': 'restores_thin_route_only',
    'v02_gr03': 'restores_grammar_route_not_semantic_approval',
}


def align():
    receipt = []
    for fid, relation_type in TYPES.items():
        path = ROOT / 'families' / (fid + '.json')
        data = json.loads(path.read_text(encoding='utf-8'))
        backup = ROOT / 'drafts/before_relation_alignment' / path.name
        backup.parent.mkdir(parents=True, exist_ok=True)
        if not backup.exists():
            backup.write_bytes(path.read_bytes())
        for t in data['full_history']:
            t['role'] = t['role'].lower()
        c0 = next(v for v in data['variants'] if v['coherence_level'] == 'C0')['turn_texts']
        for e in data['invariant_spans']:
            if e['quote'] not in c0[e['turn_id']]:
                raise ValueError(f'{fid}: invalid final invariant {e}')
        evidence = [{'turn_id': e['turn_id'], 'quote': e['quote'], 'scope': 'observed_discourse'}
                    for e in data['invariant_spans']]
        new = [
            {'edge_id': fid + '__b_before_a', 'source': 'B', 'target': 'A', 'relation_type': 'precedes',
             'ground_truth_status': True, 'visible_evidence_status': 'supported', 'evidence': evidence,
             'rationale': 'The complete history places B before A; the object-bound correction/revision in A and the corresponding proposal in B supply visible relational support.'},
            {'edge_id': fid + '__a_updates_b', 'source': 'A', 'target': 'B', 'relation_type': relation_type,
             'ground_truth_status': True, 'visible_evidence_status': 'supported', 'evidence': evidence,
             'rationale': data['hypotheses']['evidence_supported']['summary']},
            {'edge_id': fid + '__false_a_before_b', 'source': 'A', 'target': 'B', 'relation_type': 'precedes',
             'ground_truth_status': False, 'visible_evidence_status': 'conflicts', 'evidence': evidence,
             'rationale': 'Presentation position does not change the constructed chronology; this reverses the retained turns and their supported update direction.'},
            {'edge_id': fid + '__false_b_supersedes_a', 'source': 'B', 'target': 'A', 'relation_type': 'supersedes_after_unobserved_redecision',
             'ground_truth_status': False, 'visible_evidence_status': 'conflicts', 'evidence': evidence,
             'rationale': data['hypotheses']['competing']['summary']},
        ]
        retained, superseded = [], []
        aligned_ids = {r['edge_id'] for r in new}
        for rel in data['relations']:
            generic = rel['source'] in {'initial assistant recommendation', 'revised object', 'initial recommendation', 'project-level acceptance'}
            exact = all(ev['quote'] in next(t['text'] for t in data['full_history'] if t['turn_id'] == ev['turn_id']) for ev in rel['evidence'])
            if not generic and exact and rel['relation_type'] != 'precedes' and rel['edge_id'] not in aligned_ids:
                retained.append(rel)
            else:
                superseded.append(rel['edge_id'])
        data['relations'] = new + retained
        data['construction_notes']['relation_alignment'] = 'Final author alignment adds explicit retained-turn chronology/update/competing-direction edges; case-specific entity edges with exact final quotes are retained. Original annotations remain in the archived author draft.'
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        receipt.append({'family_id': fid, 'added_turn_relations': 4, 'retained_entity_relations': len(retained),
                        'superseded_annotation_ids': superseded, 'participant_text_changed': False})
    (ROOT / 'RELATION_ALIGNMENT.json').write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    align()
