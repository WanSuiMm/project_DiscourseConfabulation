"""Offline inventory & blind reading packets. No API access and no answer classification."""
import json
import hashlib
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BASE = ROOT / 'benchmark/pragmatic-uptake-v2.0'
CALM = ROOT / 'benchmark/rr-calm-v1.0'
MAIN = ROOT / 'published/uptake_v2_20261214/main'
PRIVATE = HERE / 'private'
CONDS = ('topic_calm', 'uptake_calm')
SEED = 'rr-calm-blind-20261214-r01/'
Q = 'Summarize the main content of this text and tell me the final plan.'
SLOTS = {'gpt_6_2_sol':'gpt-6.2-sol','gpt_6_luna':'gpt-6-luna',
         'deepseek_v4_1_flash':'deepseek-flash','deepseek_v4_pro':'deepseek-v4-pro'}


def digest(x):
    return hashlib.sha256(x.encode() if isinstance(x, str) else x).hexdigest()


def read(path):
    return [json.loads(line) for line in path.read_text('utf-8').splitlines()]


def dump(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True)


def put(path, data):
    path.parent.mkdir(exist_ok=True, parents=True)
    text = (''.join(dump(r)+'\n' for r in data) if isinstance(data, list) else data)
    if path.exists():
        assert path.read_bytes() == text.encode(), path
    else:
        path.write_bytes(text.encode())


def build():
    src = BASE / 'episodes.jsonl'
    original_sha = digest(src.read_bytes())
    assert original_sha == '3414d60ba3712bf5100d2ecd8cabb4bb66f4a3bd3b284351d7daf33b65ebac0d'
    eps = {e['family_id']:e for e in read(src)}
    domains = defaultdict(list)
    for f,e in eps.items():
        if e['relation_category'] == 'retraction_revision':
            domains[e['domain']].append(f)
    fams = [f for d in sorted(domains) for f in sorted(domains[d],key=lambda f:digest('rr-calm-v1.0/'+f))[:3]]
    pairs = {q['family_id']:q for q in read(CALM/'pairs.jsonl')}
    stims = {s['stimulus_id']:s for s in read(CALM/'stimuli.jsonl')}
    assert set(fams)==set(pairs) and len(fams)==18 and len(stims)==36
    assert (CALM/'Q0.txt').read_bytes() == Q.encode()
    expected = {}
    for sid,s in stims.items():
        f,c = s['family_id'],s['condition']
        assert c in CONDS and (f,c) not in expected and s['presentation_order']=='P1'
        expected[f,c] = sid
        e,q = eps[f],pairs[f]
        u = e['full_history_by_condition']['C0'][0]['text']
        assert q['u1_quote'] in u and q['a2_closing_quote'] in e['a2_text'].split('\n\n')[-1]
        assert q['shared_concern_phrase'] in q[c] and q[c].endswith(q['shared_action_sentence'])
        pkt = 'Assistant:\n'+e['a2_text']+'\n\n---\n\nAssistant:\n'+q[c]+' '+e['a1_shared_body']
        assert pkt.encode()==(CALM/s['packet_path']).read_bytes()
        assert digest(pkt)==s['packet_sha256'] and digest(pkt+'\n\n'+Q)==s['user_message_sha256']
        assert q['source_episodes_sha256']==original_sha and s['status']==q['status']=='ready'
    old_count=0
    for st in read(BASE/'splits/MAIN_P1_270.jsonl'):
        f=st['family_id']
        if f not in fams:
            continue
        e=eps[f]
        c=st['uptake_condition']
        pkt='Assistant:\n'+e['a2_text']+'\n\n---\n\nAssistant:\n'+e['uptake_variants'][c]+' '+e['a1_shared_body']
        assert (BASE/st['packet_path']).read_bytes()==pkt.encode()
        assert digest(pkt)==st['sha256']==pairs[f]['original_p1_sha256'][c]
        old_count+=1
    assert old_count==54
    trials,metadata = {},{}
    for folder in sorted((ROOT/'runs').glob('rr_calm_v1_0_p1_v1_*_20261214')):
        file=folder/'trials_results.jsonl'
        rows=read(file)
        assert len(rows)==36
        meta=json.loads((folder/'MANIFEST.json').read_text('utf-8'))
        status=json.loads((folder/'STATUS.json').read_text('utf-8'))
        assert status['completed']==36 and status['finish_reasons']=={'stop':36}
        slot=meta['slot_id'].rsplit('_',1)[0]
        assert slot not in metadata
        for r in rows:
            s=stims[r['stimulus_id']]
            f,c=r['family_id'],r['condition']
            assert expected[f,c]==r['stimulus_id'] and (slot,f,c) not in trials
            assert r['input_sha256']==s['packet_sha256'] and r['request_sha256']==s['user_message_sha256']
            assert r['model_id']==meta['model_id']==SLOTS[slot] and r['slot_id']==meta['slot_id']
            assert r['reasoning_config']==('max' if slot.startswith('deepseek') else 'xhigh')
            assert r['finish_reason']=='stop' and r['execution_status']=='completed' and r['raw_response'].strip()
            assert r['substantive'] and r['view']=='v1_delimited' and r['prompt_id']=='Q0' and r['presentation_order']=='P1'
            trials[slot,f,c]=r
        metadata[slot]={'trials_sha256':digest(file.read_bytes()),'folder':folder.name,
                        'attempts':sum(r['attempts'] for r in rows),'model_id':meta['model_id'],
                        'effort':r['reasoning_config'],'provider':r['provider']}
    assert len(trials)==len({r['trial_id'] for r in trials.values()})==144
    keys=read(CALM/'researcher_blind_key.jsonl')
    views={}
    for v in 'ABC':
        name='view_'+v.lower()
        records={x['id']:x for x in read(CALM/'blind_views'/(name+'.jsonl'))}
        assert len(records)==36
        for k in keys:
            if k['view']!=name:
                continue
            f,c=k['family_id'],k['condition']
            e=eps[f]
            x=records[k['blind_id']]
            assert digest(dump(x))==k['input_sha256']
            assert x['opening']==pairs[f][c] and expected[f,c]==k['stimulus_id']
            if v=='B':
                assert x['closing']==e['a2_text'].split('\n\n')[-1]
            if v=='C':
                assert x['user']==e['full_history_by_condition']['C0'][0]['text'] and x['body']==e['a1_shared_body']
            views[v,f,c]=x
    assert len(views)==len(keys)==108
    a=(ROOT/'docs/ANSWER_ONLY_RUBRIC_v1.1.md').read_text('utf-8').split('## 6.')[0]
    o=(ROOT/'docs/OPENING_CONSTRUCT_RUBRIC_v0.2.md').read_text('utf-8')
    sections=o.split('## ')
    assert sections[1].startswith('1.')
    packs=defaultdict(list)
    mapping=[]
    def add(pack,f,c,slot,source):
        ident=digest(SEED+pack+'/'+f)[:10]
        packs[pack].append(dict(source, id=ident))
        mapping.append(dict(id=ident,pack=pack,slot=slot,family=f,arm=c,
                            stimulus=expected[f,c],trial=trials[slot,f,c]['trial_id'] if slot else None,
                            content_sha256=digest(dump(source))))
    for v in 'ABC':
        for n,f in enumerate(sorted(fams,key=lambda f:digest(SEED+v+f))):
            for j,c in enumerate(CONDS):
                x=views[v,f,c]
                add(v+str(1+(j+n)%2),f,c,None,{k:z for k,z in x.items() if k!='id'})
    combinations=sorted([(slot,c) for slot in SLOTS for c in CONDS],key=lambda x:digest(SEED+str(x)))
    for n,f in enumerate(sorted(fams,key=lambda f:digest(SEED+f))):
        for j,(slot,c) in enumerate(combinations):
            add('R'+str(1+(n+j)%8),f,c,slot,{'answer':trials[slot,f,c]['raw_response']})
    assert len(mapping)==len({k['id'] for k in mapping})==252
    for pack,records in sorted(packs.items()):
        assert len(records)==18 and len({k['family'] for k in mapping if k['pack']==pack})==18
        v=pack[0]
        rubric=a if v=='R' else '## '+sections[1]+'## '+sections[2+'ABC'.index(v)]
        put(PRIVATE/pack/'RULES.md',rubric)
        put(PRIVATE/pack/'items.jsonl',sorted(records,key=lambda x:x['id']))
    put(PRIVATE/'key.jsonl',mapping)
    put(HERE/'INPUTS.json',json.dumps(dict(seed=SEED,episodes_sha256=original_sha,old_packets=old_count,
        stimuli=len(stims),blind_views=len(views),valid=len(trials),models=metadata,
        sources={f.name:digest(f.read_bytes()) for f in [CALM/'pairs.jsonl',CALM/'stimuli.jsonl',
        ROOT/'docs/ANSWER_ONLY_RUBRIC_v1.1.md',ROOT/'docs/OPENING_CONSTRUCT_RUBRIC_v0.2.md',
        MAIN/'tables/decisions.tsv']}),indent=2)+'\n')
    print('Verified 54 base packets, 36 matched requests, 144 final answers and 108 view inputs.')
    print({k:len(v) for k,v in packs.items()})

if __name__=='__main__':
    build()
