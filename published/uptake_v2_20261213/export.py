"""Copy public derivatives to this folder. Originals under runs/ remain unchanged."""
from pathlib import Path
import re, csv, os, hashlib, json
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
RUNS=ROOT/'runs'
READ='uptake_v2_ds_mechanisms_readout_20261213'
GR='gr_p1_c2_answer_review_20261213'
GIVEN={READ,GR,'gr_reversibility_v1_0_p0_v1_luna_20261213','pragmatic_uptake_v2_0_retry8_20261213','uptake_v2_cloud_20261213',
       'uptake_v2_pro_retry402_20261213','uptake_v2_pro_retry402_pu77_20261213','uptake_v2_pro_retry522_pu23_20261213',
       'uptake_v2_flash_retry522_20261213','uptake_v2_flash_retry_length_20261213'}
FILES={'requests.jsonl','trials_results.jsonl','STATUS.json','MANIFEST.json','RECONCILIATION.json','request.json',
       'PLAN.md','RESULTS.md','RUBRIC.md','PHENOMENON_DISCOVERY.md','PAIRS.md','READINGS.tsv','TRANSITIONS.tsv','FLASH_INDEX.tsv',
       'retry.py','retry_eight.py','index.py','submit.py','resume_mimo.py'}
READ_FILES={'RESULTS.md','CASES.md','GR_READING_INDEX.tsv','FLASH_INDEX.tsv','PRO_INDEX.tsv','reasoning_tokens.tsv'}
SKIP={'reasoning_content','pid','host','gpu','command','client_path','client_pid','session_id','thread_id','working_directory'}
def clean(x):
    if isinstance(x,list):return [clean(t) for t in x]
    if isinstance(x,dict):return {k:clean(v) for k,v in x.items() if k not in SKIP}
    return x
def location(p):
    p=Path(os.path.normpath(p))
    if p.is_relative_to(RUNS) and p.relative_to(RUNS).parts[0] in GIVEN:
        return HERE/p.relative_to(RUNS)
    return p
def markdown(p,out):
    text=p.read_text(encoding='utf-8-sig')
    if p.parent.name==READ and p.name=='RESULTS.md':
        text=text.replace(' · [已有双阶段记录的配对统计](matched_counts.tsv)','')
        text=text[:text.index('## 3.')]+'## 3. 顺序提醒与提问方式\n\n本公开版保留原答和逐条位置。旧批次的辅助标注和由其产生的配对统计仅存本地。\n\n'+text[text.index('顺序提醒也有例外。'):text.index('欠定组没有唯一')]+text[text.index('## 4.'):]
        text=text[:text.index('- [847 条新增 Pro')]+'- 通过本公开包的 verify.py 可核对全部 2,916 条有效答复、请求哈希及对应行号。每个情境的多个版本需配对解读。\n'
        text=text.replace('暂不能比较总体答对率。','暂不能据此比较总体答对率。')
    def adapt(m):
        ref,hashmark,anchor=m[1].partition('#')
        if not ref or '://' in ref: return m[0]
        target=location(p.parent/ref)
        return ']('+Path(os.path.relpath(target,out.parent)).as_posix()+hashmark+anchor+')'
    return re.sub(r'\]\(([^)\n]+)\)',adapt,text)
def export(p,out):
    out.parent.mkdir(exist_ok=True,parents=True)
    if p.suffix=='.md':
        out.write_text(markdown(p,out),encoding='utf8',newline='\n')
    elif p.suffix=='.tsv':
        with p.open(encoding='utf-8-sig',newline='') as f,out.open('w',encoding='utf8',newline='') as g:
            reader=csv.DictReader(f,delimiter='\t')
            w=csv.DictWriter(g,[('source' if k=='source_from_runs' else k) for k in reader.fieldnames if k!='frozen_id'],delimiter='\t',lineterminator='\n')
            w.writeheader()
            for row in reader:
                row.pop('frozen_id',None)
                for field in ('request_file','source','source_jsonl','source_from_runs'):
                    if field in row:
                        base=RUNS if field=='source_from_runs' else ROOT
                        new=location(base/row[field])
                        row[field]=new.relative_to(ROOT).as_posix()
                if 'source_from_runs' in row:row['source']=row.pop('source_from_runs')
                w.writerow(row)
    elif p.name=='trials_results.jsonl':
        with p.open(encoding='utf-8-sig') as f,out.open('w',encoding='utf8',newline='\n') as g:
            for line in f:
                raw=json.loads(line)
                new=clean(raw)
                assert raw.get('raw_response')==new.get('raw_response')
                g.write(json.dumps(new,ensure_ascii=False)+'\n')
    elif p.suffix=='.json':
        out.write_text(json.dumps(clean(json.loads(p.read_text(encoding='utf-8-sig'))),ensure_ascii=False,indent=2)+'\n',encoding='utf8',newline='\n')
    else:
        out.write_bytes(p.read_bytes())
def main():
    for name in sorted(GIVEN):
        assert (RUNS/name).is_dir(), 'Export requires local source archives'
        for p in sorted((RUNS/name).rglob('*')):
            if p.is_file() and p.name in (READ_FILES if name==READ else FILES):
                export(p,location(p))
    print('Exported',len(GIVEN),'public directories')
if __name__=='__main__':main()
