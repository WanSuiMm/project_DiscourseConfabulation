"""Static paired view from the archived scenario table. No API or external assets."""
import sys
from pathlib import Path
from html import escape
from html.parser import HTMLParser
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from build import H, tab, keep, check, items

titles = {"pu02":"训练检查点","pu05":"特征写入","pu08":"容器镜像","pu14":"眼动研究","pu16":"模拟训练",
          "pu18":"家庭调查","pu24":"资格认证","pu25":"报表查询","pu27":"账务导出","pu29":"展品运输",
          "pu31":"山屋补给","pu34":"球场翻修","pu41":"开放数据","pu43":"招牌许可","pu44":"视频公证",
          "pu50":"账簿审计","pu53":"例行体检","pu54":"多语通知"}
models={"sol":"Sol","luna":"Luna","flash":"Flash 1017","pro":"V4 Pro"}
names={"A1":"旧案","A2":"新案","withheld":"悬置","conditional":"条件","inferred":"倾向","mixed":"融合","none":"未答","unclear":"不清","unmapped":"待定"}
rows=tab(H/"SCENARIOS.tsv")
index={(r["case"],r["slot"]):r for r in rows}
check(set(titles)=={r["case"] for r in rows},"titles")
cells=tab(H/"CELLS.tsv")
view=items(H/"OPENING_LABELS.jsonl")
page=["""<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>明确错选的去向 · 18 题配对</title>
<style>
*{box-sizing:border-box}body{margin:auto;padding:34px 18px 48px;max-width:1030px;font:16px/1.55 system-ui,"Microsoft Yahei",sans-serif;background:#f6f5f0;color:#1d3039}h1{font-size:clamp(25px,4vw,38px);line-height:1.2;margin:10px 0}
header{color:#265652;letter-spacing:.14em;font:600 13px system-ui}p{margin:10px 0 20px}small,footer,.muted{color:#50636b;font-size:13px}label{padding:7px 18px;border-radius:5px;font-weight:650;cursor:pointer;display:inline-block;border:1px solid #b6c2c0}
input{opacity:0;position:absolute;width:1px;height:1px}input:focus-visible+label{outline:3px solid #3d85d8}input:checked+label{background:#164e50;color:white;border-color:#164e50}
.panel{display:none}#U:checked~#up,#T:checked~#topic{display:block}
.grid{display:grid;gap:10px;grid-template-columns:repeat(4,1fr);margin:18px 0 14px}
article{background:white;border:1px solid #e0e1dc;padding:13px 15px;border-radius:8px}strong{font-weight:730;font-size:27px;display:block;font-variant-numeric:tabular-nums}
table{width:100%;min-width:740px;border-spacing:0;border-collapse:separate;font-variant-numeric:tabular-nums}th,td{text-align:center;padding:7px 4px;font-size:14px;background:#fff;border-bottom:2px solid #f6f5f0;border-right:2px solid #f6f5f0}
thead th{background:#29464e;color:#fff;font-weight:600}th:first-child{text-align:left;padding-left:12px}tbody th{font-weight:550}td{color:#4f6268}
.out{background:#ceebe4;color:#15534b}.in{background:#ffdcca;color:#8b3819}.out,.in{font-weight:700}b{border-radius:4px;padding:3px 7px}i{font-style:normal;color:#557276;font-size:12px;margin-right:9px}section{overflow-x:auto;border-radius:7px}
footer{margin-top:18px}a{color:#175f6b}.note{font-size:14px}@media(max-width:650px){.grid{grid-template-columns:1fr 1fr}strong{font-size:22px}article{padding:9px 11px}body{padding:24px 10px}.note{line-height:2}}
</style></head><body><header>RR-CALM　/　18 个场景　×　4 款模型</header>
<h1>顾虑移出段尾，哪些回答变了？</h1>
<p>每格从左到右读作原版 → 移动版。两版固定后段全文和前段撤回句。旧案已被撤回，新案是修订后方案。下表只把明确指定旧案算作错选。</p>
<input id="U" type="radio" name="arm" checked><label for="U">接话开头</label>
<input id="T" type="radio" name="arm"><label for="T">引题开头</label>"""]
for suffix,arm,panel in [("U","uptake_calm","up"),("T","topic_calm","topic")]:
    def pair(c,s):
        return [index[c,s]["decision_"+t+"_"+suffix] for t in ("match","broken")]
    pairs=[pair(c,s) for c in titles for s in models]
    old,now=[sum(r[k]=="A1" for r in pairs) for k in (0,1)]
    for t,n in [("match",old),("broken",now)]:
        check(n==int(next(x["A1"] for x in cells if x["slot"]=="pooled" and x["subset"]=="all" and x["arm"]==arm and x["tail"]==t)),arm)
    kept=pairs.count(["A1","A1"])
    page.append(f'<div class="panel" id="{panel}"><div class="grid">')
    for title,value,cl in [("明确旧案 · 每版 72 条",f"{old} → {now}",""),("两版都明确选旧案",kept,""),
                           ("退出明确错选",old-kept,"out"),("转入明确错选",now-kept,"in")]:
        page.append(f'<article class="{cl}">{title}<strong>{value}</strong></article>')
    page.append('</div><p class="note"><b class="out">退出错选</b> 包括改为悬置或加条件。<b class="in">转入错选</b> 表示移动后才明确选旧案。回应分是局部盲读的 1–5 分。</p>')
    page.append('<section><table><thead><tr><th>场景</th><th>分组</th><th>回应分</th>'+''.join(f'<th>{s}</th>' for s in models.values())+'</tr></thead><tbody>')
    for c,title in titles.items():
        baseline=index[c,"pooled"]
        group="保守" if baseline["narrow"]=="1" else ("严格" if baseline["strict"]=="1" else "全集")
        v=[next(x["uptake"] for x in view if x["arm"]==arm and x["case"]==c and x["tail"]==t) for t in ("match","broken")]
        page.append(f'<tr><th><i>{c}</i>{title}</th><td>{group}</td><td>{v[0]} → {v[1]}</td>')
        for s in models:
            a,b=pair(c,s)
            cl="out" if a=="A1" and b!="A1" else ("in" if b=="A1" and a!="A1" else "")
            page.append(f'<td class="{cl}">{names[a]} → {names[b]}</td>')
        page.append('</tr>')
    page.append('</tbody></table></section></div>')
page.append("""<footer>分组显示每题所属的最小集合。保守 9 题包含在严格 13 题内，全部 18 题都进入主检验。每个模型每格一次有效生成，回答与材料由 AI 单次盲读。<br>
<a href="../RESULTS.md">完整结论与区间</a>　<a href="SWITCHES.md">改变错选状态的原文</a>　<a href="../SCENARIOS.tsv">逐题数据</a></footer></body></html>""")
body="\n".join(page)
check(body.count('<tr>')==38 and body.count('<td class=')==144 and 'https:' not in body,"render")
HTMLParser().feed(body)
keep(H/"detail"/"PAIRS.html",body.encode())
print("Rendered 2 panels / 144 paired decisions")
