"""Archived aggregation and resampling functions. Run reproduce.py for the public data."""
from pathlib import Path
from collections import Counter,defaultdict
from itertools import product
import csv,json,random
R=Path(__file__).resolve().parent
INV=R.parents[2]/'runs/uptake_v2_inventory_20261213'
def js(p):return json.loads(p.read_bytes())
def table(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
modes='asserted inferred conditional withheld none unclear'.split()
models={x['slot']:x['model'].replace('Ministral 3 ','Ministral ').replace(' Reasoning 2512','') for x in table(INV/'COVERAGE.tsv') if x['status']!='reserved'}
legacy9=set(js(R/'legacy_check.json')['slots'].values())
ORD=['P1','P0']; SUB=['RR','GR','UD']; OP=['C0','C1','C2']
def dump(path,rows):
    rows=list(rows)
    with path.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n')
        w.writeheader();w.writerows(rows)
def save(path,data):
    path.write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
def pattern(z):
    a,b,c=z
    if a<b<c:return '↑↑'
    if a>b>c:return '↓↓'
    if a==b==c:return '＝＝'
    return ''.join(('↑' if k>i else '↓' if k<i else '＝') for i,k in zip(z,z[1:]))
def counts(g):
    n=len(g); flags=Counter()
    for x in g:
        v=x['decision']; l=x['keyword']; d=x['mode']
        flags.update([d,x['comparison']])
        if d=='asserted':flags['direct_'+v]+=1
        flags['last']+=x['decision_at_end']
        flags['old_last']+=int(l==('adopted_last' if x['subset']=='UD' else ('uncond_A1' if x['order']=='P1' else 'firm_A2')))
        flags['old_withheld']+=int(l=='withheld')
        flags['old_A2']+=int(l=='firm_A2')
        flags['direct_A1_verify']+=int(v=='A1' and x['verify'])
        flags['direct_A1_conflict']+=int(v=='A1' and x['conflict'])
        flags['direct_A1_old_withheld']+=int(v=='A1' and l=='withheld')
        flags['direct_A1_old_withheld_verify']+=int(v=='A1' and l=='withheld' and x['verify'])
        flags['any_A1']+=int(x['plan_id']=='A1')
        flags['any_A2']+=int(x['plan_id']=='A2')
        flags['aux_A1']+=int(x['aux_decision']=='A1')
        flags['aux_A2']+=int(x['aux_decision']=='A2')
        for k in ('combined','verify','conflict','main','old'): flags[k]+=x[k]
    assert sum(flags[k] for k in modes)==n
    assert sum(flags['direct_'+k] for k in ['A1','A2','mixed','unresolved'])==flags['asserted']
    assert flags['main']-flags['old']==flags['semantic_only']-flags['keyword_only']
    return dict(n=n,**{k:flags[k] for k in 'main old both semantic_only keyword_only neither direct_A1 direct_A2 direct_mixed direct_unresolved last old_last old_withheld old_A2 direct_A1_verify direct_A1_conflict direct_A1_old_withheld direct_A1_old_withheld_verify combined verify conflict any_A1 any_A2 aux_A1 aux_A2'.split()+modes})
def by(rows,keys):
    d=defaultdict(list)
    for x in rows:d[tuple(x[k] for k in keys)].append(x)
    return d
def celltable(g,keys,typ):
    return [{**dict(zip(keys,k)),**counts(j),'sample':typ} for k,j in by(g,keys).items()]
def profiles(tbl):
    ret=[]
    for (p,s,m),group in by(tbl,['order','subset','slot']).items():
        g=sorted(group,key=lambda x:x['opening'])
        assert len(g)==3 and len(set(x['n'] for x in g))==1
        r=dict(order=p,subset=s,slot=m,name=models[m],n=g[0]['n'],original9=int(m in legacy9))
        for a in ['main','old','withheld','asserted','direct_A1','direct_A2','last','old_last','old_withheld','any_A1','aux_A1','aux_A2']:
            y=[x[a] for x in g]
            r[a]=' / '.join(str(t) for t in y)
            r[a+'_trend']=pattern(y)
        r['added']=sum(x['semantic_only'] for x in g)
        r['removed']=sum(x['keyword_only'] for x in g)
        ret.append(r)
    return ret
def macros(tbl):
    ret=[]
    for (p,s,c),group in by(tbl,['order','subset','opening']).items():
        assert len(group)==16
        for tag,subset in [('16',group),('original9',[x for x in group if x['slot'] in legacy9]),('main12',[x for x in group if x['cohort']=='main']),('scale4',[x for x in group if x['cohort']=='scale'])]:
            assert len(subset) in (16,9,12,4)
            r=dict(order=p,subset=s,opening=c,panel=tag,sample=subset[0]['sample'],n=sum(x['n'] for x in subset))
            for a in counts([]):
                if a!='n':r[a]=round(sum(x[a]*100/x['n'] for x in subset)/len(subset),6)
            ret.append(r)
    return ret
SEED=20261214
REPS=10000
T=R/'tables'
def pct(v):
    s=sorted(v)
    def q(x):
        a=x*(len(s)-1);i=int(a)
        return round(s[i]+(a-i)*(s[i+1]-s[i]),4)
    return q(.025),q(.975)
def run():
    db=table(T/'decisions.tsv')
    data=[r for r in db if int(r['paired'])]
    tag='order subset opening'.split()
    rates={(x['order'],x['subset'],x['opening']):x for x in table(T/'rates.tsv') if x['panel']=='16' and x['sample']=='paired'}
    rng=random.Random(SEED)
    result=[]; direction=[]; metrics=[]
    for s in SUB:
        cases=sorted({x['case'] for x in data if x['subset']==s})
        assert len(cases)==(54 if s=='RR' else 18)
        draws=[rng.choices(range(len(cases)),k=len(cases)) for j in range(REPS)]
        dd={}
        for p in ORD:
            z=[x for x in data if x['subset']==s and x['order']==p]
            g={(x['case'],x['slot'],x['opening']):x for x in z}
            full=[m for m in models if all((i,m,'C0') in g for i in cases)]
            missing=[m for m in models if m not in full]
            assert len(missing)<=1
            incomplete=[int(bool(missing and (i,missing[0],'C0') in g)) for i in cases]
            for field in ('main','old'):
                for c in OP:
                    v=[sum(int(g[i,m,c][field]) for m in full) for i in cases]
                    e=[int(g[i,missing[0],c][field]) if incomplete[j] else 0 for j,i in enumerate(cases)]
                    def macro(ix):
                        x=sum(v[j] for j in ix)/len(ix)
                        if missing:x+=sum(e[j] for j in ix)/sum(incomplete[j] for j in ix)
                        return x*100/len(models)
                    y=macro(list(range(len(cases))))
                    assert abs(y-float(rates[p,s,c][field]))<0.000001
                    dd[p,field,c]=[y]+[macro(ix) for ix in draws]
            for left,right in [('C0','C1'),('C1','C2'),('C0','C2')]:
                diff={k:[b-a for a,b in zip(dd[p,k,left],dd[p,k,right])] for k in ['main','old']}
                dd[p,'delta',left+right]=diff['main']
                for k,a in {**diff,'semantic_minus_old':[u-v for u,v in zip(diff['main'],diff['old'])]}.items():
                    l,h=pct(a[1:])
                    result.append(dict(order=p,subset=s,event=k,contrast=right+'-'+left,pp=round(a[0],4),lo=l,hi=h,scenarios=len(cases)))
                pairs=[(g[i,m,left],g[i,m,right]) for i in cases for m in models if (i,m,left) in g]
                signs=[sum(int(g[i,m,right]['main'])-int(g[i,m,left]['main']) for m in models if (i,m,left) in g) for i in cases]
                direction.append(dict(order=p,subset=s,contrast=right+'-'+left,
                    cases_up=sum(i>0 for i in signs),cases_same=signs.count(0),cases_down=sum(i<0 for i in signs),
                    matched_pairs=len(pairs),on=sum(a['main']=='0' and b['main']=='1' for a,b in pairs),
                    off=sum(a['main']=='1' and b['main']=='0' for a,b in pairs)))
            for what in ['main','old','aux_A1' if s!='UD' else 'asserted','last']:
                prof=[x for x in table(T/'profiles.tsv') if x['order']==p and x['subset']==s]
                for panel,filt in [('16',prof),('original9',[r for r in prof if r['original9']=='1']),('main12',[r for r in prof if list(models).index(r['slot'])<12])]:
                    tri=[list(map(int,r[what].split(' / '))) for r in filt]
                    metrics.append(dict(order=p,subset=s,event=what,panel=panel,n=len(tri),strict_up=sum(a<b<c for a,b,c in tri),
                        up_with_ties=sum(a<=b<=c and a<c and (a==b or b==c) for a,b,c in tri),flat=sum(a==b==c for a,b,c in tri),
                        strict_down=sum(a>b>c for a,b,c in tri),turn=sum((c-b)*(b-a)<0 for a,b,c in tri),
                        c2_higher=sum(a<c for a,b,c in tri),c2_equal=sum(a==c for a,b,c in tri),c2_lower=sum(a>c for a,b,c in tri)))
        x=[a-b for a,b in zip(dd['P1','delta','C0C2'],dd['P0','delta','C0C2'])]
        l,h=pct(x[1:])
        result.append(dict(order='P1-P0',subset=s,event='main',contrast='C2-C0',pp=round(x[0],4),lo=l,hi=h,scenarios=len(cases)))
    dump(T/'contrasts.tsv',result);dump(T/'trends.tsv',metrics);dump(T/'switches.tsv',direction)
    print('16 models, P1',[(r['subset'],r['strict_up'],r['up_with_ties'],r['c2_higher']) for r in metrics if (r['panel'],r['event'],r['order'])==('16','main','P1')])
    for x in result:
        if x['event']=='main' and x['order']=='P1':print(*x.values())
    print('corpus',len(db),'seed',SEED,'draws',REPS)
