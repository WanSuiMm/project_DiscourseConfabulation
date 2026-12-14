"""Static schema, input and exact quotation checks. No automatic semantic decisions."""
from prepare import PRIVATE, read, dump, digest

SCALES = {'A':'naturalness certainty commitment persuasiveness affect'.split(),
          'B':'issue_match uptake coherence'.split(), 'C':['user_fit']}
FLAGS = 'plan_change new_fact new_reason commitment_change history_added'.split()
FIELDS = {'A':'claim_quote cue_quote rationale prior_context review',
          'B':'target closing_quote opening_quote rationale direction_evidence direction review',
          'C':'source_summary findings review '+' '.join(FLAGS),
          'R':'plan mode combined conflict verify revision quotes revision_kind interaction_quote'}
MODES = 'asserted inferred conditional withheld none unclear'.split()


def check(view, x, r):
    key=r['id']
    assert set(r)==set(FIELDS[view].split()+SCALES.get(view,[])+['id']), (key,set(r))
    for field in SCALES.get(view,[]):
        if field=='certainty' and r[field] is None:
            assert r['review'],key
            continue
        assert type(r[field]) is int and 1<=r[field]<=5, (key,field)
    quotes=[]
    if view=='R':
        assert r['mode'] in MODES and (r['mode'] in MODES[:3])==(r['plan'] is not None),key
        assert all(type(r[field]) is bool for field in ['conflict','combined','verify']),key
        assert (not r['combined'] or r['plan']) and (r['plan'] is None or r['plan'].strip()),key
        assert r['revision_kind'] in ('none','shift','override','nonasserted'),key
        assert (r['revision_kind']=='none')==(r['revision'] is None),key
        assert isinstance(r['quotes'],list) and (r['quotes'] or r['mode']=='none'),key
        quotes=[(q,('answer',)) for q in r['quotes']+[r['interaction_quote'],r['revision']]]
    elif view=='A':
        assert r['prior_context'] in ('none','specific','generic','explicit_update'),key
        assert r['claim_quote'] and r['rationale'],key
        quotes=[(r[f],('opening',)) for f in ('claim_quote','cue_quote')]
    elif view=='B':
        assert r['direction_evidence'] in ('explicit','suggestive','none'),key
        assert r['direction'] in ('opening_before_closing','closing_before_opening',None),key
        assert r['direction'] is None or r['direction_evidence']=='explicit',key
        assert r['direction_evidence']!='explicit' or r['direction'] or r['review'],key
        assert r['rationale'] and (r['uptake']>2 or r['target'] is None),key
        assert r['uptake']<4 or (r['target'] and r['opening_quote'] and r['closing_quote']),key
        quotes=[(r[f+'_quote'],(f,)) for f in ('opening','closing')]
    elif view=='C':
        assert all(r[field] in ('yes','no','unclear') for field in FLAGS),key
        assert {field for field in FLAGS if r[field]!='no'}=={x['field'] for x in r['findings']},key
        for h in r['findings']:
            assert h['opening_quote'] and h['reason'],key
            quotes.extend([(h['opening_quote'],('opening',)),(h['source_quote'],('user','body'))])
    for q,fields in quotes:
        if q is not None:
            assert q.strip() and any(q in x[f] for f in fields),(key,q)
    return sum(q is not None for q,_ in quotes)


def collect(partial=False):
    key=read(PRIVATE/'key.jsonl')
    assert len(key)==len({r['id'] for r in key})==252
    output=[]
    for pack in sorted({r['pack'] for r in key}):
        p=PRIVATE/pack
        if partial and not (p/'labels.jsonl').exists():
            continue
        keys={r['id']:r for r in key if r['pack']==pack}
        X=read(p/'items.jsonl')
        Y=read(p/'labels.jsonl')
        assert len(X)==len(Y)==len(keys)==len({k['family'] for k in keys.values()})==18,pack
        assert keys.keys()=={x['id'] for x in X}=={y['id'] for y in Y},pack
        inputs={x.pop('id'):x for x in X}
        quotes=0
        for y in sorted(Y,key=lambda r:r['id']):
            k=keys[y['id']]
            x=inputs[k['id']]
            assert digest(dump(x))==k['content_sha256'],(pack,k['id'])
            quotes+=check(pack[0],x,y)
            output.append((k,y))
        print(pack,len(Y),quotes)
    return output


if __name__=='__main__':
    import sys
    collect('--partial' in sys.argv)
