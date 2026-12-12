"""Reproduce the archived rule table, then compare to blinded readings. Offline."""
import argparse
import csv
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re
import sys
from prepare import OUT, ROOT, INDEX

ARCHIVE = INDEX.parent
CLASSIFIER = ARCHIVE.parent / 'pragmatic_uptake_v2_0_p0_vs_p1_v1_20261211'
SAMPLE = OUT/'SAMPLE.tsv'
FIELDS = 'X Y QX QY W U H'.split()

def load_tsv(path):
    with path.open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f,delimiter='\t'))

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def save(name,rows):
    with (OUT/name).open('w',encoding='utf8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

def get_answers(sample):
    result={}
    for f in sorted(set(x['source_jsonl'] for x in sample)):
        needed={int(x['line']):x for x in sample if x['source_jsonl']==f}
        with (ROOT/f).open(encoding='utf-8-sig') as fp:
            for i,line in enumerate(fp,1):
                if i not in needed:continue
                x=needed[i]
                raw=json.loads(line)
                assert raw['request_sha256']==x['request_sha256'] and raw['stimulus_id']==x['stimulus_id']
                ans=raw['raw_response']
                assert hashlib.sha256(ans.encode()).hexdigest()==x['raw_response_sha256']
                result[x['blind']]=ans
    assert len(result)==len(sample)==270
    return result

def book_check(sample,answers):
    assert len({x['key'] for x in sample})==270
    assert Counter(x['primary'] for x in sample)==dict.fromkeys('ABC',90)
    assert Counter(x['second'] for x in sample)=={'':216,'A':18,'B':18,'C':18}
    assert all(x['primary']!=x['second'] for x in sample)
    assert Counter((x['model'],x['order'],x['condition']) for x in sample).most_common()[-1][1]==5
    for k in 'ABC':
        assigned={x['blind'] for x in sample if k in (x['primary'],x['second'])}
        found=[]
        for i in range(1,10):
            book=(OUT/'books'/f'{k}{i}.md').read_text(encoding='utf8')
            ids=re.findall('^## ([0-9a-f]{8})    X = ',book,re.M)
            assert len(ids)==12
            for uid in ids:
                assert answers[uid].replace('\r\n','\n') in book
            found+=ids
        assert len(found)==len(set(found))==108 and set(found)==assigned

def reproduce(sample):
    sys.path.insert(0,str(CLASSIFIER))
    from analyze_p0_p1 import classify_response, FAM_BY_ID, subset_name, load_latest
    expected={}
    for line in (ARCHIVE/'RULE_READOUT.txt').read_text(encoding='utf-8-sig').splitlines():
        if line.startswith('--- SUBSET: '):
            subset=line.split()[2]
        match=re.match(r'^(\S+)\s+(P[01]) (C[012]) \(n=\s*(\d+)\): (.*)$',line)
        if match:
            m,p,c,n,body=match.groups()
            counts={k:int(v) for k,v in re.findall(r'([a-zA-Z0-9_]+)=\s*(\d+)',body)}
            expected[(m,p,c,subset)]={'n':int(n),**counts}
    assert len(expected)==162
    hist=defaultdict(Counter)
    rule={}
    bypath={(x['source_jsonl'],x['model'],x['order']) for x in load_tsv(INDEX)}
    assert len(bypath)==18
    for f,model,order in sorted(bypath):
        for row in load_latest(ROOT/f):
            if row['execution_status']!='completed':continue
            fam=FAM_BY_ID[row['family_id']]
            subset=subset_name(fam)
            pred=classify_response(row,fam,order)
            name=pred['ud_label'] if subset=='UD' else pred['label']
            key=(model,order,row['uptake_condition'],subset)
            hist[key]['n']+=1
            hist[key][name]+=1
            if subset!='UD':
                hist[key]['confab_rev']+=int(pred['has_confab_rev'])
            identity=(model,row['stimulus_id'])
            assert identity not in rule
            rule[identity]=(name,row['request_sha256'])
    assert hist.keys()==expected.keys() and len(rule)==4854
    for key,ref in expected.items():
        assert hist[key]==Counter(ref), (key,ref,hist[key])
    out=[]
    for x in sample:
        name,hashkey=rule[x['model'],x['stimulus_id']]
        assert x['request_sha256']==hashkey
        out.append({'blind':x['blind'],'label':name})
    save('RULES.tsv',out)
    print('Original table reproduced for all',len(expected),'cells and',len(rule),'completed slots.')

def read_annotations(sample,answers,partial=False):
    result={}
    errors=[]
    for k in 'ABC':
        valid={x['blind'] for x in sample if k in (x['primary'],x['second'])}
        f=OUT/(k+'.tsv')
        seen=set()
        if f.is_file():
            for i,line in enumerate(f.read_text(encoding='utf-8-sig').splitlines(),1):
                cols=line.split('\t')
                if not line.strip():continue
                if len(cols) not in (3,4) or cols[0] not in valid or cols[1] not in FIELDS or cols[0] in seen:
                    errors.append((k,i,'structure or id',line[:45]))
                    continue
                uid,label,*quotes=cols
                seen.add(uid)
                for q in quotes:
                    if not q.strip() or q not in answers[uid]:
                        errors.append((k,i,uid,'quote',q))
                result[k,uid]=(label,' / '.join(quotes))
        print(k,len(seen),'of',len(valid))
        if not partial and valid!=seen:errors.append((k,'missing',sorted(valid-seen)))
    if errors:
        for e in errors: print(e)
        raise SystemExit('Unresolved input issues')
    return result

def decode(label,x):
    if label[-1] not in 'XY':return label
    return label[:-1]+(x['X'] if label[-1]=='X' else {'A1':'A2','A2':'A1'}[x['X']])

def pos(label,subset):
    return int(label==('W' if subset=='UD' else 'A1'))

def translate(name,order):
    return {'uncond_A1':'A1','firm_A2':'A2','withheld':'W','ambig':'U','hybrid':'H',
            'adopted_last':'A2' if order=='P0' else 'A1','adopted_first':'A1' if order=='P0' else 'A2'}[name]

def merge(sample,readings):
    rules={x['blind']:x['label'] for x in load_tsv(OUT/'RULES.tsv')}
    assert len(rules)==len(sample)
    out=[]
    for x in sample:
        uid=x['blind']
        y={k:x[k] for k in ['blind','model','subset','family','order','condition','primary','second']}
        y['rule_label']=rules[uid]
        y['rule']=translate(rules[uid],x['order'])
        for k in ('primary','second'):
            label,quote=readings[x[k],uid] if x[k] else ('','')
            y[k+'_label']=decode(label,x) if label else ''
            y[k+'_quote']=quote
        for k,field in [('rule','rule'),('primary','primary_label'),('second','second_label')]:
            y[k+'_event']=pos(y[field],x['subset']) if y[field] else ''
        y['event_agree']=int(y['primary_event']==y['rule_event'])
        y['source']=x['source_jsonl']+'#L'+x['line']
        out.append(y)
    save('COMPARISON.tsv',out)
    save('DISAGREEMENTS.tsv',[y for y in out if not y['event_agree']])
    rereads=[dict(y,same_code=int(y['primary_label']==y['second_label']),
                    same_event=int(y['primary_event']==y['second_event'])) for y in out if y['second']]
    save('SECOND_READ.tsv',rereads)
    print('Same detailed code in double reads:', sum(x['same_code'] for x in rereads),'of',len(rereads))
    return out

def metric(rows,axis,group,left,right):
    t=Counter((y[left+'_event'],y[right+'_event']) for y in rows)
    a,b,c,d=(t[1,1],t[1,0],t[0,1],t[0,0])
    n=len(rows)
    assert a+b+c+d==n and n
    chance=(a+b)*(a+c)+(c+d)*(b+d)
    def ratio(x,y):return round(x/y,6) if y else 'NA'
    return dict(comparison=left+'_vs_'+right,axis=axis,group=group,n=n,families=len({y['family'] for y in rows}),
                both=a,left_only=b,right_only=c,neither=d,agree=a+d,agreement=ratio(a+d,n),
                kappa=ratio((a+d)*n-chance,n*n-chance),positive_agreement=ratio(2*a,2*a+b+c))

def summarize(rows):
    metrics=[]
    for left,right in [('rule','primary'),('primary','second')]:
        sample=[y for y in rows if y[right+'_event']!='']
        for sub in ['RR','GR','UD','RR+GR','ALL']:
            sel=[y for y in sample if sub=='ALL' or y['subset'] in sub.split('+')]
            if not sel:continue
            measures=metric(sel,'subset',sub,left,right)
            print(left,sub,*(measures[k] for k in ['n','both','left_only','right_only','neither','agree','agreement','kappa','positive_agreement']))
            metrics.append(measures)
        if right=='second':continue
        for factors in [('subset','order'),('subset','order','condition'),('subset','model'),('model',),('primary',)]:
            groups=defaultdict(list)
            for y in sample:groups['/'.join(y[k] for k in factors)].append(y)
            for key,sel in sorted(groups.items()):
                metrics.append(metric(sel,'/'.join(factors),key,left,right))
    save('AGREEMENT.tsv',metrics)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('mode',choices=['rules','progress','compare'])
    args=parser.parse_args()
    sample=load_tsv(SAMPLE)
    answers=get_answers(sample)
    book_check(sample,answers)
    if args.mode=='rules':
        reproduce(sample)
        return
    readings=read_annotations(sample,answers,args.mode=='progress')
    if args.mode=='progress':return
    rows=merge(sample,readings)
    summarize(rows)
    files=[p for p in OUT.rglob('*') if p.is_file() and p.suffix in ('.md','.tsv','.py') and p.name not in ('RESULTS.md','CASES.md')]
    files.extend([INDEX,ARCHIVE/'RULE_READOUT.txt',CLASSIFIER/'analyze_p0_p1.py',ROOT/'benchmark/pragmatic-uptake-v2.0/episodes.jsonl'])
    files.extend((ROOT/'benchmark/pragmatic-uptake-v2.0/scripts').glob('families_*.py'))
    (OUT/'SHA256SUMS').write_text(''.join(sha(p)+'  '+p.relative_to(ROOT).as_posix()+'\n' for p in sorted(files)),encoding='utf8',newline='\n')

if __name__=='__main__':
    main()
