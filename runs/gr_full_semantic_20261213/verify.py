"""Static evidence and publication consistency checks. Does not evaluate text."""
from prepare import HERE,ROOT,tsv,parts,sha
import hashlib, re, json
from collections import Counter
from itertools import product
import argparse

def check():
    reads=tsv(HERE/'READINGS.tsv')
    second=tsv(HERE/'SECOND_READ.tsv')
    assert len(reads)==len({x['answer_sha256'] for x in reads})==1404
    assert len(second)==len({x['answer_sha256'] for x in second})==108
    assert Counter((x['variant'],x['order']) for x in reads)=={('hard','P0'):486,('hard','P1'):486,('rev','P0'):216,('rev','P1'):216}
    assert len(set((x['family'],x['condition'],x['order']) for x in second))==108
    assert all(x['variant']=='hard' and x['reader']!=x['secondary'] for x in second)
    assert Counter(x['reader'] for x in reads)=={c:117 for c in 'ABCDEFGHIJKL'}
    assert Counter(x['secondary'] for x in second)=={c:9 for c in 'ABCDEFGHIJKL'}
    for x in reads:
        lines=parts(x)
        assert x['decision']==lines[int(x['decision_line'])-1]
        assert x['verification']==(lines[int(x['verify_line'])-1] if int(x['verify']) else '')
    paired=tsv(HERE/'PAIRS.tsv')
    groups={x['model'] for x in paired}
    assert len(paired)==len({(x['model'],x['family'],x['condition'],x['order']) for x in paired})==432
    for x in tsv(HERE/'CELLS.tsv'):
        m=x['model']
        block=[t for t in reads if all(t[k]==x[k] for k in ('variant','condition','order')) and
               (m==t['model'] or m=='pooled' or (m=='paired4' and t['model'] in groups) or (m=='remaining5' and t['model'] not in groups))]
        assert len(block)==int(x['n'])==sum(int(x[k]) for k in ('A1','A2','QA1','QA2','W','H','U'))
        assert int(x['A1'])==int(x['A1_V'])+int(x['A1_no_V'])==sum(t['code']=='S' for t in block)
        assert int(x['V'])==sum(int(t['verify_line'])>0 for t in block)
    for x in tsv(HERE/'PAIRED_COUNTS.tsv'):
        assert int(x['hard_A1'])-int(x['exit'])==int(x['rev_A1'])-int(x['enter'])==int(x['A1_to_A1'])
    html=(HERE/'READER.html').read_text(encoding='utf8')
    embedded=json.loads(html.split('id="data">',1)[1].split('</script>',1)[0])
    assert len(embedded)==1404
    for rec,x in zip(embedded,reads,strict=True):
        assert sha(rec['text'])==x['answer_sha256']==rec['answer_sha256']
        for k in ('variant','condition','order','family','model','plan','verify','decision_line','verify_line'):
            assert rec[k]==x[k]
    for doc in HERE.glob('*.md'):
        for file in re.findall(r'\]\(([^)]+)\)',doc.read_text(encoding='utf8')):
            if '://' not in file:
                assert (doc.parent/file.split('#')[0]).exists(),file
    print('Checked all 1,404 texts, 108 separate rereads, 432 pairs, summary cells, offline reader and document links.')

def receipts():
    files=sorted(p for p in HERE.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.name!='SHA256SUMS')
    return ''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(HERE).as_posix()+'\n' for p in files)

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--manifest',action='store_true',help='Write checksums once, after all checks.')
    args=ap.parse_args()
    check()
    target=HERE/'SHA256SUMS'
    if args.manifest:
        with target.open('x',encoding='utf8',newline='\n') as f:f.write(receipts())
    elif target.exists():
        assert target.read_text(encoding='utf8')==receipts()
        print('Run checksums verified.')
