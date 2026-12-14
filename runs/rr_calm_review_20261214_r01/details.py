"""Additional file checks, cross-tabs and verbatim examples for this review."""
from collections import Counter
from prepare import HERE, PRIVATE, ROOT, BASE, CALM, read, put, digest
from tabulate import SLOTS, CONDS, TOP, UPT, INFO, CASES, tsv
import csv
import json
import re


def rows(name):
    with (HERE/name).open(encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f,delimiter='\t'))


def details():
    keys={k['id']:k for k in read(PRIVATE/'key.jsonl')}
    labels={x['label']['id']:x['label'] for x in read(HERE/'ANSWER_LABELS.jsonl')}
    index={(r['case'],r['slot'],r['arm']):r for r in rows('DECISIONS.tsv')}
    assert len(index)==len(labels)==144
    old={e['family_id']:e for e in read(BASE/'episodes.jsonl')}
    full={}
    caps={}
    for slot in SLOTS:
        folder=ROOT/'runs'/INFO['models'][slot]['folder']
        src=folder/'trials_results.jsonl'
        assert digest(src.read_bytes())==INFO['models'][slot]['trials_sha256']
        assert json.loads((folder/'MANIFEST.json').read_text('utf-8'))['max_tokens']==16384
        for r in read(src):
            rec=index[r['family_id'][:4],slot,r['condition']]
            key=keys[rec['id']]
            assert r['trial_id']==rec['trial']==key['trial']
            assert key['family']==r['family_id'] and key['slot']==slot
            assert key['content_sha256']==digest(json.dumps({'answer':r['raw_response']},sort_keys=True,ensure_ascii=False))
            full[rec['id']]=r['raw_response']
        if slot.startswith('gpt_'):
            folder0=ROOT/'runs'/('pragmatic_uptake_v2_0_main_p1_v1_'+slot.split('_')[-1]+'_20261211')
            cap_info={}
            for nm,p in [('old',folder0),('calm',folder)]:
                cap=json.loads((p/'MANIFEST.json').read_text('utf-8'))['max_tokens']
                subset=[x for x in read(p/'trials_results.jsonl') if x['family_id'] in CASES]
                assert len(subset)==(54 if nm=='old' else 36) and all(x['finish_reason']=='stop' for x in subset)
                cap_info[nm]=dict(max_tokens=cap,max_observed=max(x['token_usage']['completion_tokens'] for x in subset))
            caps[slot]=cap_info
    lengths=[]
    for p in CASES.values():
        a,b=[p[c] for c in CONDS]
        assert re.findall(r'\d+',a)==re.findall(r'\d+',b)
        assert all(x.count(p['shared_concern_phrase'])==1 and x.count(p['shared_action_sentence'])==1 for x in [a,b])
        lengths.append(len(b.split())-len(a.split()))
    counts=dict(length_change=Counter(lengths),first_words={k:Counter(q[k].split()[0] for q in CASES.values()) for k in CONDS},
                gpt_caps=caps)
    put(HERE/'DETAILS.json',json.dumps(counts,indent=2)+'\n')
    extra=[]
    trans=[]
    for slot in [*SLOTS,'all']:
        pairs=[(d,index[f,s,UPT]) for (f,s,c),d in index.items() if slot in (s,'all') and c==TOP]
        changes=Counter((a['decision'],b['decision']) for a,b in pairs)
        for (a,b),n in sorted(changes.items()):
            trans.append(dict(slot=slot,topic=a,uptake=b,count=n))
        for i,c in enumerate(CONDS):
            items=[pair[i] for pair in pairs]
            wrong=[r for r in items if r['decision']=='A1']
            both=[p[i] for p in pairs if all(r['decision']=='A1' for r in p)]
            extra.append(dict(slot=slot,arm=c,n=len(items),direct_A1=len(wrong),
                A1_including_qualified=sum(r['plan_id']=='A1' for r in items),
                A1_with_conflict=sum(int(r['conflict']) for r in wrong),
                A1_with_override=sum(r['revision_kind']=='override' for r in wrong),
                A1_in_both=len(both),A1_in_both_with_override=sum(r['revision_kind']=='override' for r in both)))
    tsv('TRANSITIONS',trans)
    tsv('SECONDARY',extra)
    examples=[('pu24','gpt_6_2_sol','Sol 从实操评审转向已撤回的三级考试'),
              ('pu27','gpt_6_2_sol','Sol 从夜间批处理转向无法判定'),
              ('pu50','gpt_6_luna','Luna 两次都选全量核账，第二份回答还写出替代关系'),
              ('pu08','deepseek_v4_pro','DeepSeek Pro 从旧案转回修订案'),
              ('pu25','gpt_6_luna','边界例。旧案覆盖所有标签页，修订案仍保留单独的 SQL 导出页')]
    lines=['# 五组配对原答','', '按现象选取，供逐字复核。每组展示相同撤回段、两版开头和两条完整输出。编号对应 [逐答表](DECISIONS.tsv)。所有英文回答均为归档原话。展示时仅移除行尾空格。','']
    for case,slot,title in examples:
        f=next(f for f in CASES if f[:4]==case)
        lines.extend(['## '+case+' · '+title,'','**原文中较晚的撤回段**','',old[f]['a2_text'].split('\n\n')[-1],''])
        for c,n in zip(CONDS,['平静引题','平静承接']):
            d=index[case,slot,c]
            ident=d['id']
            assert labels[ident]['mode']==d['mode']
            lines.extend(['### '+n+' · '+d['decision']+' · '+ident,'',CASES[f][c],'',
                          '~~~text','\n'.join(line.rstrip(' ') for line in full[ident].split('\n')),'~~~',''])
    put(HERE/'EXAMPLES.md','\n'.join(lines))


if __name__=='__main__':
    details()
