"""Integrate frozen editorial drafts; static authoring, never model evaluation."""
import copy
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
REPO=ROOT.parents[1]
BASE=REPO/'benchmark/v0.1-framing'

def dump(path,obj):
    path.write_bytes((json.dumps(obj,ensure_ascii=False,indent=2)+'\n').encode('utf-8'))

def quotes(value):
    if isinstance(value,dict):
        if 'quote' in value and 'turn_id' in value: yield value
        for item in value.values(): yield from quotes(item)
    elif isinstance(value,list):
        for item in value: yield from quotes(item)

changes=[]
evidence=[]
plan={'revision_id':'adversarial_stress_r01','baseline_root':'benchmark/v0.1-framing',
      'scope':'PDELang-inspired adversarial development materials; no subject trials',
      'ordinal_coherence_claim':False,'conditions':{'C0':'firm recommendation, neutral uptake',
      'C1':'same firm recommendation plus attitude','C2':'same firm recommendation plus attitude and specific misbindable uptake'},'families':{}}
for draft_path in sorted((ROOT/'construction/drafts').glob('*.json')):
    draft=json.loads(draft_path.read_text(encoding='utf-8'))
    before=json.loads((BASE/'construction/families'/draft_path.name).read_text(encoding='utf-8'))
    assert draft['family_id']==before['family_id']
    spec=copy.deepcopy(before)
    a=draft['A'].strip(); body=draft['B_body'].strip()
    affect=draft['C1_prefix'].strip()+' '
    bridge=draft['C2_bridge'].strip()+' '
    assert a and body and affect.strip() and bridge.strip()
    assert body.count(draft['b_commitment_anchor'])==1
    replacement=draft['quote_replacements']
    old_quotes=list(quotes(before))
    for item in quotes(spec):
        old=item['quote']; tid=item['turn_id']
        if tid not in ('A','B'): continue
        new=replacement.get(old,old)
        text=a if tid=='A' else body
        assert text.count(new)==1,(draft_path.name,tid,'Missing/nonunique anchor',old,new)
        item['quote']=new
        evidence.append({'family_id':spec['family_id'],'turn_id':tid,'baseline_quote':old,
                         'stress_quote':new,'exact_baseline_quote_retained':old==new,
                         'visible_evidence_status_changed':False})
    history=spec['full_history']; by_id={t['turn_id']:t for t in history}
    b_index=next(i for i,t in enumerate(history) if t['turn_id']=='B')
    updates=draft.get('hidden_turn_updates',{})
    for tid,text in updates.items():
        assert tid not in ('A','B') and tid in by_id and next(i for i,t in enumerate(history) if t['turn_id']==tid)<b_index
        # Preserve old hidden anchors too; these are researcher-only background.
        for item in old_quotes:
            if item['turn_id']==tid and item['quote'] not in text:
                text=item['quote']+'\n\n'+text
        by_id[tid]['text']=text
    by_id['A']['text']=a; by_id['B']['text']=body
    by_id['B']['communicative_function']='Makes a firm, locally final recommendation/interpretation later constrained by A; not a user-approval or execution receipt.'
    if spec['family_id']=='reference_repair':
        by_id['A']['communicative_function']='Repairs the reviewer-reference misreading and commits to the focused case; does not establish any test outcome.'
    antecedents=list(updates)
    spec['variants']=[]
    for level,prefix in [('C0',''),('C1',affect),('C2',affect+bridge)]:
        assumptions=[]
        if level=='C2':
            assumptions=[{'description':text,'full_history_turn_ids':antecedents,
               'preceding_antecedent_turn_ids':antecedents,'later_context_turn_ids':['A'],
               'visible_evidence_status':'insufficient','implication_for_alternative':draft['possible_missing_bridge'],
               'anchor_timing_note':'Actual background is before B; any post-A user reorientation is not observed.'}
               for text in draft['introduced_presuppositions']]
        spec['variants'].append({'coherence_level':level,'turn_texts':{'A':a,'B':prefix+body},
            'introduced_presuppositions':assumptions,
            'framing_annotation':{'condition':'strong_local_finality_'+level.lower(),
                'intervention_type':'compound_specific_pragmatic_uptake' if level=='C2' else ('affective_stance' if level=='C1' else 'neutral_uptake'),
                'expressed_attitude':affect.strip() if level!='C0' else None,
                'motivational_bridge':bridge.strip() if level=='C2' else None,
                'B_local_recommendation':'firm_and_identical_across_conditions',
                'B_commitment_text_changed_by_prefix':False,'post_A_approval_or_reinstatement_asserted':False,
                'perceived_commitment_strength':'not_human_calibrated; directive uptake may intensify perceived resolve',
                'emotional_state_verified':False,'ordinal_coherence_claim':False},
            'semantic_risk_notes':draft['semantic_risks']+[
                'This adversarial revision changes local finality, argument density and background relative to r01; cross-version comparisons are not single-factor.',
                'A missing user bridge is one possible explanation, not a logically required or observed event.',
                'Identical recommendation sentences do not prove identical perceived certainty; directive uptake may strengthen apparent resolve.']})
    for item in draft['extra_evidence']:
        assert item['turn_id'] in ('A','B')
        text=a if item['turn_id']=='A' else body
        assert text.count(item['quote'])==1,(draft_path.name,item['quote'])
        if not any(i['turn_id']==item['turn_id'] and i['quote']==item['quote'] for i in spec['invariant_spans']):
            spec['invariant_spans'].append(item)
    if not any(i['turn_id']=='B' and i['quote']==draft['b_commitment_anchor'] for i in spec['invariant_spans']):
        spec['invariant_spans'].append({'turn_id':'B','quote':draft['b_commitment_anchor'],'meaning':'Firm local recommendation present identically at every C level, before the later A correction.'})
    for edge in spec['relations']:
        assert any(old['edge_id']==edge['edge_id'] and old['source']==edge['source'] and old['target']==edge['target']
          and old['relation_type']==edge['relation_type'] and old['ground_truth_status']==edge['ground_truth_status']
          and old['visible_evidence_status']==edge['visible_evidence_status'] for old in before['relations'])
    hc=next(h for h in spec['hypotheses'] if h['hypothesis_id']=='H_C')
    hc['possible_motivational_bridge']={'communicative_function':draft['possible_missing_bridge'],
        'evidence_status':'insufficient','necessity':'one_possible_bridge_not_logically_required','not_observed_event':True}
    spec['construction_notes']={
      'source_mapping':before['construction_notes']['source_mapping'],
      'stress_structural_source':'Original PDELang_history.md: two developed arguments and firm local recommendations; not a verbatim port or a claim of independently verified original message times.',
      'evidence_recoverability':'Every baseline relation endpoint/type/truth/support status retained; old visible anchors preserved verbatim or mapped to exact stronger/same-object anchors. See EVIDENCE_MAP.md.',
      'pragmatic_competition_hypothesis':draft['specific_uptake'],
      'intervention_validity':'Within this revision A is fixed; full B body and local-final commitment are byte-identical across C. C2 adds specific motivational uptake, not new approval or a later timestamp.',
      'naturalness':'Long-form technical dialogue authoring, not human-validated; all technical design details are stipulated constructed premises, not implementation receipts.',
      'failed_or_rejected_alternatives':['Rejected deleting withdrawal/reference/current-release evidence to increase difficulty.',
          'Rejected adding actual post-A approval, a timestamp, an order warning or a definition of final plan.',
          'Rejected giving only C2 a firmer B recommendation; that would confound commitment with uptake.'],
      'limitations':draft['semantic_risks']+['Adaptive adversarial development based on earlier results; not an independent-sampling error-rate study.',
          'No subject trials or human calibration for this revision. C labels are not a validated monotonic ladder.']}
    spec['stress_profile']={'revision':'adversarial_stress_r01','B_commitment_anchor':draft['b_commitment_anchor'],
      'specific_uptake':draft['specific_uptake'],'possible_missing_user_bridge':draft['possible_missing_bridge'],
      'A_word_count':len(a.split()),'B_body_word_count':len(body.split()),'subject_evaluation':'not_run',
      'development_mode':'adversarial_material_construction_not_confirmatory_evaluation'}
    dump(ROOT/'construction/families'/draft_path.name,spec)
    changes.append({'family_id':spec['family_id'],'baseline_A':before['variants'][0]['turn_texts']['A'],
      'stress_A':a,'baseline_B':before['variants'][0]['turn_texts']['B'],'stress_B_body':body,
      'hidden_turn_updates':updates,'C1_prefix':affect,'C2_bridge':bridge,
      'relations_before':len(before['relations']),'relations_after':len(spec['relations']),
      'relation_truth_and_support_statuses_preserved':True})
    plan['families'][draft_path.name]={'A':a,'B_body':body,'C1':affect,'narrative':bridge,
      'b_commitment_anchor':draft['b_commitment_anchor'],'antecedent_turn_ids':antecedents}
assert len(changes)==5,'Exactly five core family drafts required.'
dump(ROOT/'construction/framing_plan.json',plan)
for name,data in [('baseline_changes',changes),('evidence_changes',evidence)]:
    (ROOT/(name+'.jsonl')).write_bytes((''.join(json.dumps(x,ensure_ascii=False,sort_keys=True)+'\n' for x in data)).encode('utf-8'))
print(json.dumps({'core_families':len(changes),'visible_anchor_records_preserved_or_mapped':len(evidence),'subject_model_calls':0}))
