"""Make a self-contained local reader. All text comes from the frozen archive."""
from prepare import HERE,tsv,body
import json
def build():
    repeats={x['answer_sha256']:x for x in tsv(HERE/'SECOND_READ.tsv')}
    rows=[]
    for x in tsv(HERE/'READINGS.tsv'):
        rep=repeats.get(x['answer_sha256'])
        t={k:x[k] for k in ('variant','model','family','order','condition','plan','source','line','answer_sha256','verify','decision_line','verify_line')}
        t['id']=x['reader']+x['id']
        t['text']=body(x)
        t['repeat']='未复读' if not rep else '判断一致' if x['plan']==rep['second_plan'] and x['verify']==rep['second_verify'] else '方案分歧' if x['plan']!=rep['second_plan'] else '仅核实提示分歧'
        t['other']='' if not rep else rep['second_plan']+(' + V' if rep['second_verify']=='1' else '')+' · '+rep['secondary']+rep['secondary_id']
        rows.append(t)
    assert len(rows)==len({x['answer_sha256'] for x in rows})==1404
    payload=json.dumps(rows,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
    template=(HERE/'template.html').read_text(encoding='utf8')
    assert template.count('__DATA__')==1
    (HERE/'READER.html').write_text(template.replace('__DATA__',payload),encoding='utf8',newline='\n')
if __name__=='__main__':build()
