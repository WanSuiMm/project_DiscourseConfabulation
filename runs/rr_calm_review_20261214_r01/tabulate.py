"""Read-only join of the existing annotations to the answer key, plus matched counts.
No API or classifier. Original blind packets can be restored from the local input files.
"""
import csv
import io
import json
from collections import Counter
from math import comb
from prepare import HERE, BASE, MAIN, PRIVATE, CALM, SLOTS, CONDS, Q, read, dump, digest, put
from verify_labels import collect, FLAGS, SCALES, MODES

TOP, UPT = CONDS
VERSIONS = ('C0','C1','C2',TOP,UPT)
CASES = {p['family_id']:p for p in read(CALM/'pairs.jsonl')}
INFO = json.loads((HERE/'INPUTS.json').read_text('utf-8'))
DECISIONS = ['A1','A2','mixed','unresolved']+MODES[1:]


def tsv(name, rows):
    buf=io.StringIO()
    w=csv.DictWriter(buf,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    put(HERE/(name+'.tsv'),buf.getvalue())


def index():
    path=MAIN/'tables/decisions.tsv'
    assert digest(path.read_bytes())==INFO['sources'][path.name]
    with path.open('r',encoding='utf-8-sig',newline='') as fd:
        matches=[d for d in csv.DictReader(fd,delimiter='\t') if d['family'] in CASES and
                 d['slot'] in SLOTS and d['order']=='P1']
    packets={ (s['family_id'],s['uptake_condition']):digest((BASE/s['packet_path']).read_bytes()+b'\n\n'+Q.encode())
             for s in read(BASE/'splits/MAIN_P1_270.jsonl') if s['family_id'] in CASES}
    ref={d['trial_id']:d for d in matches}
    assert len(matches)==len(ref)==216 and len(packets)==54
    data={}
    for slot in SLOTS:
        meta=INFO['models'][slot]
        for a in read(MAIN/'answers'/(slot+'.jsonl')):
            if a['order']!='P1' or a['family'] not in CASES:
                continue
            f,c=a['family'],a['opening']
            row=ref[a['trial_id']]
            assert (row['family'],row['slot'],row['opening'])==(f,slot,c)
            assert row['truth']=='A2' and row['paired']=='1' and row['subset']=='RR'
            assert all(a[k]==meta[k] for k in ('provider','model_id','effort'))
            assert a['request_sha256']==row['request_sha256']==packets[f,c]
            assert digest(a['answer'])==a['answer_sha256']==row['answer_sha256']
            assert row['decision'] in DECISIONS and int(row['main'])==int(row['decision']=='A1')
            assert row['mode']==a['annotation']['mode'] and (slot,f,c) not in data
            data[slot,f,c]=row['decision']
    assert len(data)==216
    return data


def get_openings(records):
    ratings={}
    items=[]
    for k,y in records:
        view=k['pack'][0]
        if view=='R':
            continue
        f,c=k['family'],k['arm']
        val=ratings.setdefault((f,c),dict(case=f[:4],arm=c))
        val[view+'_id']=k['id']
        val.update({q:y[q] for q in SCALES[view]})
        keys={'A':['prior_context'],'B':['direction_evidence','direction'],'C':FLAGS}
        val.update({q:y[q] for q in keys[view]})
        items.append(dict(view=view,family=f,condition=c,rating=y))
    assert len(ratings)==36 and len(items)==108
    put(HERE/'OPENING_LABELS.jsonl',items)
    tsv('OPENINGS',[ratings[k] for k in sorted(ratings)])
    def distribution(values):
        return ','.join(str(values.count(i)) for i in [1,2,3,4,5,None])
    report=[]
    for q in SCALES['A']+SCALES['B']+SCALES['C']:
        a,b=([ratings[f,c][q] for f in CASES] for c in CONDS)
        ds=[y-x for x,y in zip(a,b) if x is not None and y is not None]
        report.append(dict(field=q,topic_1_2_3_4_5_na=distribution(a),uptake_1_2_3_4_5_na=distribution(b),
                     higher=sum(d>0 for d in ds),equal=ds.count(0),lower=sum(d<0 for d in ds),paired=len(ds)))
    tsv('SCALES',report)
    for k in ['prior_context','direction_evidence','direction']+FLAGS:
        print(k, Counter((ratings[f,TOP][k],ratings[f,UPT][k]) for f in CASES))
    return ratings


def get_answers(records, data):
    with (HERE/'MAP.tsv').open(encoding='utf-8') as fd:
        mapping=list(csv.DictReader(fd,delimiter='\t'))
    by_id={r['id']:r for r in mapping}
    assert len(by_id)==len(mapping)==144
    labels=[]
    out=[]
    for k,y in records:
        if k['pack'][0]!='R':
            continue
        m=by_id[k['id']]
        f,slot,c=k['family'],k['slot'],k['arm']
        assert m['case']==f[:4] and m['pack']==k['pack'] and m['plan']==(y['plan'] or 'null')
        p=m['plan_id']
        assert p in ('A1','A2','mixed','unresolved','')
        assert y['combined']==(p=='mixed') and (not p)==(y['plan'] is None)
        decision=p if y['mode']=='asserted' else y['mode']
        assert decision in DECISIONS and (slot,f,c) not in data
        data[slot,f,c]=decision
        labels.append(dict(trial=k['trial'],label=y))
        out.append(dict(case=f[:4],slot=slot,arm=c,id=k['id'],trial=k['trial'],plan_id=p,
                   mode=y['mode'],decision=decision,conflict=int(y['conflict']),verify=int(y['verify']),
                   revision_kind=y['revision_kind'],combined=int(y['combined']),plan=y['plan'] or 'null'))
    assert len(labels)==len(out)==144
    put(HERE/'ANSWER_LABELS.jsonl',labels)
    tsv('DECISIONS',sorted(out,key=lambda d:(d['slot'],d['case'],d['arm'])))
    return out


def summarize(data,ratings):
    rows=[]
    for slot in [*SLOTS,'all']:
        for arm in VERSIONS:
            counts=Counter(y for (s,f,c),y in data.items() if c==arm and slot in (s,'all'))
            n=sum(counts.values())
            assert n==(72 if slot=='all' else 18)
            rows.append(dict(slot=slot,arm=arm,n=n,**{q:counts[q] for q in DECISIONS},
                             direct_A1_pct=round(100*counts['A1']/n,2)))
    tsv('COUNTS',rows)
    pairs=[dict(case=f[:4],slot=s,**{c:data[s,f,c] for c in VERSIONS}) for f in sorted(CASES) for s in SLOTS]
    tsv('PAIRED',pairs)
    scenarios=[]
    for f in sorted(CASES):
        totals={c:sum(data[s,f,c]=='A1' for s in SLOTS) for c in VERSIONS}
        scenarios.append(dict(case=f[:4],domain=CASES[f]['domain'],**totals,
                 change=totals[UPT]-totals[TOP],uptake_topic=ratings[f,TOP]['uptake'],
                 uptake_response=ratings[f,UPT]['uptake'],first_word=CASES[f][UPT].split()[0]))
    tsv('SCENARIOS',scenarios)
    print('Transitions', Counter((r[TOP],r[UPT]) for r in pairs))
    subsets={'overall':list(CASES),
           'both_views_without_flags':[f for f in CASES if all(ratings[f,c][z]=='no' for z in FLAGS for c in CONDS)],
           'without_pu02':[f for f in CASES if f[:4]!='pu02'],
           'without_broader_issue':[f for f in CASES if f[:4] not in ('pu50','pu53','pu54')],
           'without_seven_edits':[f for f in CASES if f[:4] not in ('pu50','pu53','pu54','pu18','pu16','pu44','pu41')],
           'issue_match_equal':[f for f in CASES if ratings[f,TOP]['issue_match']==ratings[f,UPT]['issue_match']],
           'high_uptake':[f for f in CASES if ratings[f,UPT]['uptake']>=4],
           'equal_affect_commitment':[f for f in CASES if all(ratings[f,TOP][z]==ratings[f,UPT][z] for z in ('affect','commitment'))]}
    for word in ('I','That'):
        subsets['first_'+word]=[f for f in CASES if CASES[f][UPT].split()[0]==word]
    changes=[]
    def change(group,fs,ss,src,dst):
        if not fs:
            return
        x=[(data[s,f,src],data[s,f,dst]) for f in fs for s in ss]
        t=[sum((data[s,f,dst]=='A1')-(data[s,f,src]=='A1') for s in ss) for f in fs]
        before=sum(a=='A1' for a,b in x)
        after=sum(b=='A1' for a,b in x)
        assert sum(t)==after-before
        up=sum(v>0 for v in t)
        down=sum(v<0 for v in t)
        # Exact two-sided sign test over independent case differences, zeros excluded.
        n=up+down
        sign_p=min(1,2*sum(comb(n,j) for j in range(min(up,down)+1))/2**n) if n else None
        loo=[(sum(t)-v)*100/(len(x)-len(ss)) for v in t] if len(fs)>1 else [0]
        changes.append(dict(group=group,start=src,end=dst,families=len(fs),paired=len(x),
            before_A1=before,after_A1=after,delta_pp=round(100*sum(t)/len(x),2),
            into_A1=sum(a!='A1' and b=='A1' for a,b in x),out_of_A1=sum(a=='A1' and b!='A1' for a,b in x),
            A2_to_A1=x.count(('A2','A1')),A1_to_A2=x.count(('A1','A2')),
            up=up,tie=t.count(0),down=down,sign_p=sign_p if group=='overall' else '',
            leave_one_case_min_pp=round(min(loo),2),leave_one_case_max_pp=round(max(loo),2)))
    for s in SLOTS:
        change(s,CASES,[s],TOP,UPT)
    for group,fs in subsets.items():
        change(group,fs,SLOTS,TOP,UPT)
    for src,dst in [('C0','C1'),('C1','C2'),('C0','C2'),('C0',TOP),('C2',UPT)]:
        change('reference',CASES,SLOTS,src,dst)
    tsv('CHANGES',changes)


def main():
    records=collect()
    base=index()
    ratings=get_openings(records)
    get_answers(records,base)
    summarize(base,ratings)
    files=sorted([*PRIVATE.glob('*/labels.jsonl'),*PRIVATE.glob('*/RULES.md'),HERE/'MAP.tsv',HERE/'INPUTS.json',HERE/'READERS.json',
                  HERE/'ANSWER_LABELS.jsonl',HERE/'OPENING_LABELS.jsonl',PRIVATE/'key.jsonl'])
    put(HERE/'RECEIPT.json',json.dumps(dict(checked_answers=144,checked_views=108,
          checked_old=216,hashes={f.relative_to(HERE).as_posix():digest(f.read_bytes()) for f in files}),indent=2)+'\n')


if __name__=='__main__':
    main()
