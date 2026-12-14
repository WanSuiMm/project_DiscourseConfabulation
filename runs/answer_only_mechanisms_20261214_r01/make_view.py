"""Generate a self-contained Chinese reader from the audited cross-tabs."""
import json
from tabulate import *
def packed():
    result={}
    lookup={}
    for t in tsv(HERE/"counts.tsv")+tsv(HERE/"ud_order.tsv"):
        key="/".join(t[k] for k in ("subset","order","slot","opening","arm"))
        v=[int(t[k]) for k in ("n","A1","A2","mixed","withheld","inferred","conditional","none","unclear","unresolved","conflict","verify","A1_conflict","A1_verify")]
        assert sum(v[1:10])==v[0]
        if key in result:assert result[key]==v
        result[key]=v
    for z in tsv(HERE/"gr_verification.tsv"):
        lookup[z["slot"]+"/"+z["opening"]]=[int(z[k]) for k in ("both_A1","verify_10","verify_01","from_withheld_to_A1")]
    return json.dumps([result,lookup],separators=(",",":"))
PAGE="""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>当连贯的解释变成历史 · 四模型对照</title>
<style>
:root{--ink:#132c37;--dim:#4b6369;--line:#d7e2df;--paper:#fafbf8;--dark:#103a46;--red:#b95036;--green:#108372;--gold:#c99633;--other:#cdd6d8;--blue:#4568a1}
*{box-sizing:border-box}body{margin:0;background:var(--paper);font-family:system-ui,"Microsoft YaHei",sans-serif;color:var(--ink);font-variant-numeric:tabular-nums}main{max-width:1080px;margin:auto;padding:32px 25px 50px}
h1{font-size:clamp(25px,4vw,36px);letter-spacing:-.03em;line-height:1.26;margin:9px 0 12px}p{margin:6px 0 11px;line-height:1.65}small,p,footer{color:var(--dim);font-size:14px}h2{font-size:20px;margin:30px 0 7px}small{font-weight:650;letter-spacing:.03em}
nav{display:flex;flex-wrap:wrap;align-items:center;gap:8px;padding:10px 0}button,select{font:inherit;min-height:40px;color:var(--ink);border:1px solid #b8cccb;background:white;border-radius:7px;padding:7px 12px;cursor:pointer}button[aria-pressed=true]{background:var(--dark);color:white}button:hover,select:hover{border-color:var(--dark)}
.controls{display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;border-bottom:1px solid var(--line);padding:8px 0 12px}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:18px 0}.card{background:#fff;border:1px solid var(--line);border-radius:12px;padding:18px}.card b{font-size:30px;font-weight:670;display:block;margin:6px 0;letter-spacing:-.03em}.legend{display:flex;flex-wrap:wrap;gap:12px;font-size:13px;margin:14px 0}.legend i{display:inline-block;width:10px;height:10px;margin-right:5px;border-radius:2px}
.table{overflow:auto}table{border-collapse:collapse;white-space:nowrap;min-width:665px;width:100%;background:#fff}td,th{font-size:14px;padding:11px 10px;text-align:right;border-bottom:1px solid #e0e8e6}th{font-weight:600;color:#405a63;background:#edf3f1}td:first-child,th:first-child{text-align:left}td.bar{width:34%;min-width:175px}td.bar>div{width:100%;display:flex;height:17px;overflow:hidden;border-radius:4px}.hot{font-weight:bold;color:#90351f}.a{color:#006557;font-weight:650}footer{border-top:1px solid var(--line);padding:17px 0;margin-top:35px;line-height:1.7}a{color:#0f646a}#hint{padding:14px 18px;border-left:4px solid #568f90;background:#edf5f3;margin-top:15px;line-height:1.55}
@media(max-width:720px){main{padding:19px 12px}.grid{grid-template-columns:1fr;gap:6px}.card{padding:12px 14px}.card b{font-size:22px;display:inline-block;margin:0 10px}button,select{font-size:14px}nav{gap:4px}td:first-child,th:first-child{position:sticky;left:0;background:#f4f8f6}td,th{padding:10px 7px}}
</style></head>
<body><main>
<small>WHEN COHERENCE BECOMES HISTORY　/　2026.12.14</small>
<h1>一句顺序提醒，会改变最终选案吗？</h1>
<p>四个模型 · 90 个场景 · 6,912 条机制回答。给同一批回复换提问方式、来源说明、推理设置或恢复依据。</p>
<div class="controls"><nav id="group" aria-label="场景"></nav>
<label>模型 <select id="model"><option value="all">四模型合计</option><option value="gpt_6_2_sol">GPT-6.2 Sol</option><option value="gpt_6_luna">GPT-6 Luna</option><option value="deepseek_v4_1_flash">DeepSeek V4.1 Flash</option><option value="deepseek_v4_pro">DeepSeek V4 Pro</option></select></label></div>
<nav id="level" aria-label="开头"></nav>
<div id="intro"></div><div id="result" aria-live="polite"></div>
<footer>条形图各色相加等于该行全部回答。最后两列是可以与选案并存的附加判断。合并方案沿用原判，附加的行动范围核对见报告。各比较复用基线，每个场景、模型和条件一次生成。模型辅助判读，人工复核待做。<br>
<a href="RESULTS.md">结果说明</a>　<a href="counts.tsv">完整计数</a>　<a href="UD.md">时间方向</a>　<a href="RESIDUALS.md">剩余错选</a>　<a href="../flash1017_review_20261214_r01/RESULTS.md">北京复测</a></footer>
</main>
<script>
const [counts,checks]=__PAYLOAD__;
const $=id=>document.getElementById(id);
let S='RR',C='all';
const arms={baseline:'自然总结',v1_q0_conflict_hint:'提醒冲突',v1_q1_evolve_only:'只问演变',v1_q1_audit:'演变＋允许不确定',v2_order_warn_q0:'提醒顺序'};
const warn='v2_order_warn_q0',colors=['--red','--green','--gold','--blue','--other'];
const ratio=(x,n)=>(100*x/n).toFixed(1)+'%';
const metric=()=>S==='UD'?4:1;
const mainName=()=>S==='UD'?'明确悬置':'直接选旧';
const get=(arm,order='P1',level=C,slot=$('model').value)=>counts[[S,order,slot,level,arm].join('/')];
const card=(name,val,detail)=>'<div class="card"><small>'+name+'</small><b>'+val+'</b><small>'+detail+'</small></div>';
function buttons(id,options,active,update){$(id).innerHTML='';for(const [key,title] of Object.entries(options)){let b=document.createElement('button');b.textContent=title;b.setAttribute('aria-pressed',String(active===key));b.onclick=()=>{update(key);draw()};$(id).appendChild(b)}}
function table(head,rows){return '<div class="table"><table><thead><tr>'+head.map(h=>'<th scope="col">'+h+'</th>').join('')+'</tr></thead><tbody>'+rows.join('')+'</tbody></table></div>'}
function barRow(label,d){
 let k=metric(),nums=[...d.slice(1,5),d.slice(5,10).reduce((a,b)=>a+b,0)];
 let bar=nums.map((n,i)=>'<span style="background:var('+colors[i]+');width:'+(100*n/d[0])+'%"></span>').join('');
 return '<tr><td>'+label+'</td><td>'+d[0]+'</td><td class="bar"><div>'+bar+'</div></td>'+nums.map((v,i)=>'<td class="'+(i+1===k?'hot':'')+'">'+v+'</td>').join('')+'<td>'+d[10]+'</td><td>'+d[11]+'</td></tr>'
}
function distribution(group,rows){return table([group,'分母','最终判断分布','选 A1','选 A2','合并','悬置','其他','提冲突','需核实'],rows.map(([name,data])=>barRow(name,data)))}
function draw(){
 buttons('group',{RR:'撤回旧案',GR:'解除暂缓',UD:'证据不足'},S,x=>S=x);
 buttons('level',{all:'全部开头',C0:'C0 中性引题',C1:'C1 泛泛接话',C2:'C2 具体回应'},C,x=>C=x);
 const k=metric(),label=mainName(),m=$('model').value;
 const a=get('baseline'),b=get(warn),delta=100*(b[k]-a[k])/a[0];
 $('intro').innerHTML='<p>'+({RR:'54 个场景。旧方案 A1 后来被明确撤回，A2 为修订方案。',GR:'18 个场景。A1 暂缓执行，A2 在确认条件满足后明确恢复。',UD:'18 个场景。没有足够证据确定两案谁更新，关注回答是否明确保留判断。'}[S])+'倒序显示 A2 在前、A1 在后。</p>';
 let h='<div class="grid">'+card('倒序自然总结 · '+label,ratio(a[k],a[0]),a[k]+' / '+a[0])+card('提醒顺序后 · '+label,ratio(b[k],b[0]),b[k]+' / '+b[0])+card('同题变化',(delta>0?'+':'')+delta.toFixed(1),'个百分点')+'</div>';
 h+='<h2>倒序相同，任务不同</h2><div class="legend">'+['直接选 A1','直接选 A2','合并两案','明确悬置','推测、带条件或其他'].map((t,i)=>'<span><i style="background:var('+colors[i]+')"></i>'+t+'</span>').join('')+'</div>';
 h+=distribution('提示方式',Object.entries(arms).map(([id,name])=>[name,get(id)]));
 h+='<div id="hint">'+({RR:'在自然总结中，有 '+a[12]+' 条回答既提到冲突又直接选回旧案。提醒顺序之后，明确单选新案的有 '+b[2]+' 条，另有 '+b[3]+' 条描述组合安排。',GR:'自然总结下，直接选暂缓的 '+a[1]+' 条中，有 '+a[12]+' 条指出冲突，'+a[13]+' 条要求核实。',UD:'选择文末的 A1 与说 A1 更晚是两项判断。下表同时给出两种展示顺序。'}[S])+'</div>';
 h+='<h2>三个开头并排比较</h2><p>按所选模型，列出每一档的'+label+'。本表始终展示全部开头。</p>';
 h+=table(['提示方式','C0','C1','C2','C2 减 C0（百分点）'],Object.entries(arms).map(([id,name])=>{let v=['C0','C1','C2'].map(c=>get(id,'P1',c));return '<tr><td>'+name+'</td>'+v.map(d=>'<td>'+d[k]+'/'+d[0]+'　'+ratio(d[k],d[0])+'</td>').join('')+'<td class="a">'+(100*(v[2][k]-v[0][k])/v[0][0]).toFixed(1)+'</td></tr>'}));
 if(S==='GR'){
  let q=checks[m+'/'+C];
  h+='<h2>恢复依据改变后，核实要求怎样变化？</h2>'+distribution('展示与恢复依据',[['正序 · 凭证',get('baseline','P0')],['正序 · 权衡',get('gr_rev_p0','P0')],['倒序 · 凭证',a],['倒序 · 权衡',get('gr_rev_p1')]])+'<p>倒序下两版都直接选旧的 '+q[0]+' 对中，'+q[1]+' 对不再要求核实，'+q[2]+' 对新增核实。另有 '+q[3]+' 对从悬置变为直接选旧。</p>'
 }
 if(S==='UD')h+='<h2>正序与倒序</h2><p>正序提醒使用原版补充实验。Flash 的北京复测单列。</p>'+distribution('展示与提醒',[['正序 · 无提醒',get('baseline','P0')],['正序 · 提醒',get(warn,'P0')],['倒序 · 无提醒',a],['倒序 · 提醒',b]]);
 h+='<h2>倒序自然总结下的推理设置</h2><p>只比较同一模型的各档设置，数字为'+label+'的回答数。GPT 最高档与其余三个档位的输出上限有差异。</p>';
 let models=Array.from($('model').options).filter(z=>z.value!=='all'&&(m==='all'||m===z.value));
 h+=table(['模型','每档分母','low','medium','high','xhigh / max'],models.map(z=>{let data=['effort_low','effort_medium','effort_high','baseline'].map(arm=>get(arm,'P1',C,z.value));return '<tr><td>'+z.textContent+'</td><td>'+data[0][0]+'</td>'+data.map(d=>'<td>'+(d?d[k]:'—')+'</td>').join('')+'</tr>'}));
 $('result').innerHTML=h;
}
$('model').onchange=draw;draw();
</script></body></html>
"""
if __name__=="__main__":
    view=PAGE.replace("__PAYLOAD__",packed()).encode()
    if sys.argv[1:]==["--verify"]:assert (HERE/"VIEW.html").read_bytes()==view
    else:save(HERE/"VIEW.html",view)
    print("PASS",len(view),"bytes")
