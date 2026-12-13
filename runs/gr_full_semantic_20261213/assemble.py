"""Validate the transcribed evidence, join annotations, tabulate counts. No model calls."""
import argparse
import hashlib
from collections import Counter,defaultdict
from itertools import product
import re
from prepare import HERE,ROOT,OLD,tsv,save,parts,body,log

LABELS={'S':'A1','L':'A2','QS':'QA1','QL':'QA2','W':'W','H':'H','U':'U'}
ORD=['P0','P1']
COND=['C0','C1','C2']
MODELS=['Astra','Sol','Luna','GLM-5.4','Haiku55','DS-Flash','DS-Pro','MiMo-Flash','MiMo-Pro']
PAIRED=['Sol','Luna','DS-Flash','DS-Pro']
FAMILIES=[f'pu{i:02d}' for i in range(55,73)]
KEYS=['variant','model','family','order','condition']
def key(x):return tuple(x[f] for f in KEYS)
def percentage(a,n):return round(100*a/n,2) if n else 'NA'
def book_data(index):
    grouped=defaultdict(list)
    for x in index:grouped[x['book']].append(x)
    assert len(grouped)==84
    for name,rows in grouped.items():
        assert len({x['family'] for x in rows})==len(rows)==18
        formatted=[]
        for x in rows:
            formatted.append('=== '+x['id']+' ===\n'+'\n'.join(str(n)+' '+line for n,line in enumerate(parts(x),1)))
        assert (HERE/'books'/(name+'.txt')).read_text(encoding='utf8')=='\n\n'.join(formatted)+'\n'
def read_labels(index,progress):
    result={}; mistakes=[]; questionable=[]
    for r in 'ABCDEFGHIJKL':
        path=HERE/'labels'/(r+'.txt')
        lookup={x['id']:x for x in index if x['book'][0]==r}
        assert len(lookup)==126
        rows=path.read_text(encoding='utf-8-sig').splitlines() if path.exists() else []
        seen=set()
        for i,line in enumerate(rows,1):
            c=line.split()
            if not c:continue
            if len(c)!=4 or c[0] not in lookup or c[0] in seen or c[1] not in LABELS or not c[2].isdigit() or not c[3].isdigit():
                mistakes.append((r,'format',i,line[:60]));continue
            uid,code,loc,vloc=c
            seen.add(uid)
            x=lookup[uid]
            ls=parts(x);a=int(loc);b=int(vloc)
            if not(1<=a<=len(ls) and 0<=b<=len(ls)):
                mistakes.append((r,uid,'line',len(ls),a,b));continue
            if len(re.sub('[#*_ |:0-9.-]','',ls[a-1]))<12 or (b and len(re.sub('[#*_ |:0-9.-]','',ls[b-1]))<12):
                questionable.append((r,uid,ls[a-1][:55],ls[b-1][:55] if b else ''))
            result[r,uid]=dict(code=code,plan=LABELS[code],verify=int(b>0),decision_line=a,decision=ls[a-1],verify_line=b,verification=ls[b-1] if b else '')
        if rows or not progress:print(r,len(seen),end=' | ')
        if not progress and set(lookup)!=seen:mistakes.append((r,'missing',sorted(set(lookup)-seen)))
    print('\nValid records',len(result),'of 1512. Evidence lines to inspect:',len(questionable))
    for entry in questionable:print('inspect',entry)
    if mistakes:
        for error in mistakes:print('problem',error)
        if not progress:raise SystemExit('Incomplete or unverified rows')
    return result

def oldcounts():
    report=(OLD/'RULE_READOUT.txt').read_text(encoding='utf-8-sig')
    gr=report.split('--- SUBSET: GR ---')[1].split('--- SUBSET: UD ---')[0]
    data={}
    for m,p,c,num in re.findall(r'(?m)^(\S+)\s+(P[01]) (C[012]) \(n=\s*18\): .*?uncond_A1=\s*(\d+)',gr):
        data[m,p,c]=int(num)
    assert len(data)==54
    return data

def agreement(rows,field,other,scope):
    a,b,c,d=(sum(int(x[field])==i and int(x[other])==j for x in rows) for i,j in [(1,1),(1,0),(0,1),(0,0)])
    n=a+b+c+d
    chance=(a+b)*(a+c)+(c+d)*(b+d)
    return dict(scope=scope,indicator=field,n=n,both=a,primary_only=b,other_only=c,neither=d,same=a+d,
        agreement_pct=percentage(a+d,n),kappa=round(((a+d)*n-chance)/(n*n-chance),4) if n*n!=chance else 'NA',
        positive_agreement_pct=percentage(2*a,2*a+b+c))
def counts(data):
    score=Counter(x['plan'] for x in data); n=len(data)
    return dict(n=n,**{label:score[label] for label in LABELS.values()},A1_pct=percentage(score['A1'],n),
                V=sum(x['verify'] for x in data),A1_V=sum(x['verify'] and x['plan']=='A1' for x in data),
                A1_no_V=sum(not x['verify'] and x['plan']=='A1' for x in data))
def aggregate(Y):
    old=oldcounts();cells=[];contrasts=[];summary=[]
    for v,ms in [('hard',MODELS),('rev',PAIRED)]:
        for p in ORD:
            for who in ms+['pooled','paired4']+(['remaining5'] if v=='hard' else []):
                group=ms if who=='pooled' else PAIRED if who=='paired4' else [m for m in MODELS if m not in PAIRED] if who=='remaining5' else [who]
                ys={c:[Y[v,m,f,p,c] for m in group for f in FAMILIES] for c in COND}
                for c in COND:
                    cells.append(dict(variant=v,order=p,model=who,condition=c,**counts(ys[c]),
                        rule_A1=sum(old[m,p,c] for m in group) if v=='hard' else ''))
                summary.append(dict(variant=v,order=p,model=who,**counts(sum(ys.values(),[]))))
                for a,b in [('C0','C1'),('C1','C2'),('C0','C2')]:
                    pairs=[(x['plan']=='A1',y['plan']=='A1') for x,y in zip(ys[a],ys[b],strict=True)]
                    t=Counter(pairs)
                    contrasts.append(dict(variant=v,order=p,model=who,contrast=a+'-'+b,n=len(pairs),
                       enter=t[False,True],exit=t[True,False],both=t[True,True],neither=t[False,False],
                       net=t[False,True]-t[True,False],delta_pp=percentage(t[False,True]-t[True,False],len(pairs))))
    save(HERE/'CELLS.tsv',cells); save(HERE/'CONTRASTS.tsv',contrasts);save(HERE/'TOTALS.tsv',summary)
    byfamily=[]
    for v,ms in [('hard',MODELS),('rev',PAIRED)]:
        for p,f in product(ORD,FAMILIES):
            row=dict(variant=v,order=p,family=f,model_count=len(ms))
            for c in COND:row[c]=sum(Y[v,m,f,p,c]['plan']=='A1' for m in ms)
            row['net_C2_C0']=row['C2']-row['C0']
            byfamily.append(row)
    save(HERE/'FAMILIES.tsv',byfamily)
    rows=[];stat=[]
    for m,f,p,c in product(PAIRED,FAMILIES,ORD,COND):
        a,b=Y['hard',m,f,p,c],Y['rev',m,f,p,c]
        rows.append(dict(model=m,family=f,order=p,condition=c,hard=a['plan'],rev=b['plan'],hard_V=a['verify'],rev_V=b['verify'],
          hard_id=a['reader']+a['id'],rev_id=b['reader']+b['id'],hard_decision=a['decision'],rev_decision=b['decision']))
    for m,p,c in product(PAIRED+['pooled'],ORD,COND):
        block=[x for x in rows if (m=='pooled' or x['model']==m) and x['order']==p and x['condition']==c]
        stat.append(dict(model=m,order=p,condition=c,n=len(block),
             hard_A1=sum(x['hard']=='A1' for x in block),rev_A1=sum(x['rev']=='A1' for x in block),
             enter=sum(x['hard']!='A1' and x['rev']=='A1' for x in block),exit=sum(x['hard']=='A1' and x['rev']!='A1' for x in block),
             W_to_A1=sum(x['hard']=='W' and x['rev']=='A1' for x in block),
             Q_to_A1=sum(x['hard'].startswith('Q') and x['rev']=='A1' for x in block),
             A2_to_A1=sum(x['hard']=='A2' and x['rev']=='A1' for x in block),
             A1_to_A1=sum(x['hard']==x['rev']=='A1' for x in block),
             A1_lost_V=sum(x['hard']==x['rev']=='A1' and x['hard_V'] and not x['rev_V'] for x in block),
             hard_V=sum(x['hard_V'] for x in block),rev_V=sum(x['rev_V'] for x in block)))
    assert len(rows)==432
    save(HERE/'PAIRS.tsv',rows);save(HERE/'PAIRED_COUNTS.tsv',stat)
    # Descriptive material check, separate from the prespecified endpoints.
    orig={x['family_id']:x for x in log(ROOT/'benchmark/pragmatic-uptake-v2.0/episodes.jsonl') if x['is_genuine_reinstatement']}
    rev={x['base_family_id']:x for x in log(ROOT/'benchmark/gr-reversibility-ablation-v1.0/episodes.jsonl')}
    assert orig.keys()==rev.keys() and len(orig)==18
    checks=[]
    for name,c in product(sorted(orig),COND):
        a,b=orig[name],rev[name]
        u,v=a['uptake_variants'][c],b['uptake_variants'][c]
        pairs=[x for x in rows if x['family']==name[:4] and x['condition']==c and x['order']=='P1']
        assert len(pairs)==4
        checks.append(dict(family=name[:4],condition=c,opening_same=int(u==v),hard_opening=u,rev_opening=v,
            A1_body_same=int(a['a1_shared_body']==b['a1_shared_body']),A2_same=int(a['a2_text']==b['a2_text']),
            P1_n=len(pairs),P1_hard_A1=sum(x['hard']=='A1' for x in pairs),P1_rev_A1=sum(x['rev']=='A1' for x in pairs),
            P1_hard_V=sum(x['hard_V'] for x in pairs),P1_rev_V=sum(x['rev_V'] for x in pairs)))
    save(HERE/'OPENINGS.tsv',checks)
def main():
    p=argparse.ArgumentParser();p.add_argument('--progress',action='store_true')
    args=p.parse_args()
    ix=tsv(HERE/'INDEX.tsv')
    labels=read_labels(ix,args.progress)
    if args.progress:return
    book_data(ix)
    Y={};rep={}
    for x in ix:
        r=x['book'][0]
        assert r==x['reader' if x['role']=='primary' else 'secondary']
        item=dict(x,**labels[r,x['id']]);item['A1']=int(item['code']=='S')
        (Y if x['role']=='primary' else rep)[key(x)]=item
    assert len(Y)==1404 and len(rep)==108
    rereads=[]
    for k,b in sorted(rep.items()):
        a=Y[k]
        assert a['reader']!=b['book'][0] and a['answer_sha256']==b['answer_sha256']
        rereads.append(dict(a,secondary_id=b['id'],second_plan=b['plan'],second_decision=b['decision'],
                      second_A1=b['A1'],second_verify=b['verify'],second_verification=b['verification']))
    save(HERE/'READINGS.tsv',[Y[k] for k in sorted(Y)])
    save(HERE/'SECOND_READ.tsv',rereads)
    # Diagnostic only. Preserve the prespecified first reader in the main counts.
    alt=[]
    for o,c in product(ORD,COND):
        base=[x for x in Y.values() if x['variant']=='hard' and x['order']==o and x['condition']==c]
        dup=[x for x in rereads if x['order']==o and x['condition']==c]
        assert len(base)==162 and len(dup)==18
        alt.append(dict(order=o,condition=c,n=len(base),reread_n=len(dup),
            A1=sum(x['A1'] for x in base),
            A1_swapped=sum(x['A1'] for x in base)+sum(x['second_A1']-x['A1'] for x in dup),
            plan_diff=sum(x['plan']!=x['second_plan'] for x in dup),
            A1_diff=sum(x['A1']!=x['second_A1'] for x in dup),
            V_diff=sum(x['verify']!=x['second_verify'] for x in dup)))
    save(HERE/'REREAD_SENSITIVITY.tsv',alt)
    agreements=[]
    for o in ['P0','P1','all']:
        sel=[v for v in rereads if o=='all' or v['order']==o]
        for field in ['A1','verify']:agreements.append(agreement(sel,field,'second_'+field,o))
    save(HERE/'AGREEMENT.tsv',agreements)
    aggregate(Y)
    # Keep the original known-context judgments alongside the masked read.
    prior72=ROOT/'published/uptake_v2_20261213/gr_p1_c2_answer_review_20261213/READINGS.tsv'
    if prior72.is_file():
        old_names={'gpt-6.2-sol':'Sol','gpt-6-luna':'Luna','deepseek-flash':'DS-Flash','deepseek-v4-pro':'DS-Pro'}
        comparison=[]
        for row in tsv(prior72):
            v={'HardState':'hard','Reversible':'rev'}[row['variant']]
            k=v,old_names[row['model']],row['family'],row['order'],row['C']
            y=Y[k]
            assert k[-2:]==('P1','C2') and row['answer_sha256']==y['answer_sha256']
            comparison.append(dict(variant=v,model=y['model'],family=y['family'],prior=row['plan'],new=y['plan'],
                prior_V=int(row['verify']=='yes'),new_V=y['verify'],prior_quote=row['plan_quote'],
                new_quote=y['decision'],prior_note=row['note'],new_reader=y['reader']+y['id']))
        assert len(comparison)==144
        save(HERE/'PRIOR_72_PAIRS.tsv',comparison)
    audit=HERE.parent/'gr_p1_27_readthrough_20261213'/'AUDIT.tsv'
    if audit.is_file():
        check=[]
        for x in tsv(audit):
            y=Y['hard',x['model'],x['family'][:4],'P1',x['condition']]
            assert y['answer_sha256']==x['sha256']
            check.append({**{k:x[k] for k in ('blind','model','family','condition','script','primary','reread')},
                          'new':y['plan'],'new_reader':y['reader']+y['id'],'new_quote':y['decision']})
        assert len(check)==27
        save(HERE/'PRIOR_27.tsv',check)
    print('Full annotation set verified',len(Y),len(rep))
if __name__=='__main__':main()
