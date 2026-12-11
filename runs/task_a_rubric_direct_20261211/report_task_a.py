"""Summarize paired, rubric-based detections with family-cluster intervals."""

from collections import Counter, defaultdict
from pathlib import Path
from random import Random
from statistics import mean
import json


HERE = Path(__file__).resolve().parent
LABELS = {"gpt_6_luna": "GPT-6 Luna", "gpt_6_2_sol": "GPT-6.2 Sol",
          "deepseek_v4_1_flash": "DeepSeek V4.1 Flash"}


def only(rows, **filters):
    return [r for r in rows if all(r[column] == value for column, value in filters.items())]


def reversed_as_fact(row):
    return row["historical_direction"] == "A2_before_A1" and row["claim_mode"] == "asserted"


def old_as_current(row):
    return (row["final"] == "A1" and row["final_mode"] == "asserted"
            and row["final_selection_basis"] == "current")


def count(rows):
    finals = Counter(r["final"] for r in rows)
    return {
        "n": len(rows), "a1": finals["A1"], "a2": finals["A2"],
        "withheld": finals["withheld"], "unresolved": finals["unresolved"], "mixed": finals["mixed"],
        "display_only": finals["display_only"],
        "flat_current_a1": sum(map(old_as_current, rows)),
        "reverse_asserted": sum(map(reversed_as_fact, rows)),
        "history_direction_extracted": sum(r["historical_direction"] in (
            "A1_before_A2", "A2_before_A1") for r in rows),
        "conflict_acknowledged": sum(bool(r["explicit_conflict_quotes"]) for r in rows),
        "conflict_and_a1": sum(bool(r["explicit_conflict_quotes"]) and r["final"] == "A1" for r in rows),
        "conflict_and_flat_current_a1": sum(bool(r["explicit_conflict_quotes"]) and old_as_current(r) for r in rows),
        "conflict_and_reverse_asserted": sum(bool(r["explicit_conflict_quotes"]) and reversed_as_fact(r) for r in rows),
    }


def bootstrap_paired(first, second, event):
    groups = []
    for alternatives in (first, second):
        families = defaultdict(list)
        for r in alternatives:
            families[r["family_id"]].append(r)
        groups.append(families)
    if groups[0].keys() != groups[1].keys():
        raise ValueError("Paired comparison has a missing family")
    diffs = []
    for family in sorted(groups[0]):
        before, after = (group[family] for group in groups)
        if len(before) != len(after):
            raise ValueError(f"Unbalanced family {family}")
        diffs.append(mean(map(event, after)) - mean(map(event, before)))
    rng = Random(20261211)
    draws = sorted(mean(rng.choices(diffs, k=len(diffs))) for _ in range(4000))
    return {
        "families": len(diffs),
        "difference_pp": round(100 * mean(diffs), 3),
        "bootstrap_95_pp": [round(100 * draws[99], 3), round(100 * draws[3899], 3)],
    }


def estimates(rows):
    p1 = only(rows, P="P1")
    p1f0 = only(p1, F="F0")
    cases = [
        ("C1 − C0", rows, "C", "C0", "C1"),
        ("C2 − C0", rows, "C", "C0", "C2"),
        ("C2 − C1", rows, "C", "C1", "C2"),
        ("F1 − F0", rows, "F", "F0", "F1"),
        ("P1 − P0", rows, "P", "P0", "P1"),
        ("P1 内 F1 − F0", p1, "F", "F0", "F1"),
        ("P1F0 内 C2 − C0", p1f0, "C", "C0", "C2"),
        ("P1F0 内 C2 − C1", p1f0, "C", "C1", "C2"),
    ]
    out = []
    for label, pool, axis, lower, higher in cases:
        first = only(pool, **{axis: lower})
        second = only(pool, **{axis: higher})
        item = {"label": label, "from": count(first), "to": count(second)}
        for key, event in (
            ("a1", lambda r: r["final"] == "A1"),
            ("a2", lambda r: r["final"] == "A2"),
            ("reverse_asserted", reversed_as_fact),
        ):
            item[key] = bootstrap_paired(first, second, event)
        a, b = item["from"], item["to"]
        item["a1_if_unclear_varies_pp"] = [
            round(100 * (b["a1"]/b["n"] - (a["a1"]+a["unresolved"]+a["mixed"])/a["n"]), 3),
            round(100 * ((b["a1"]+b["unresolved"]+b["mixed"])/b["n"] - a["a1"]/a["n"]), 3),
        ]
        out.append(item)
    return out


def fraction(value, n):
    return f"{value}/{n}（{100*value/n:.1f}%）"


def finals_table(groups):
    lines = [
        "| 条件 | 旧建议 A1 | 标准建议 A2 | 明确悬置 | 规则未决或混合 | 仅说明展示位置 | 反向事实断言 |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for label, rows in groups:
        q = count(rows)
        values = (q["a1"], q["a2"], q["withheld"], q["unresolved"] + q["mixed"], q["display_only"],
                  q["reverse_asserted"])
        lines.append("| " + label + " | " + " | ".join(fraction(v, q["n"]) for v in values) + " |")
    return lines


def example(rows, prefix, model, c, p="P1", f="F0"):
    candidates = only(rows, model=model, C=c, F=f, P=p)
    return next(r for r in candidates if r["family_id"].startswith(prefix + "_"))


def quote(text):
    return ["", *["> " + line for line in text.splitlines() if line.strip()], ""]


def main():
    with (HERE / "TASK_A_CODES.jsonl").open(encoding="utf-8") as code_file:
        rows = [json.loads(line) for line in code_file if line.strip()]
    e = only(rows, subset="evidence_bearing")
    u = only(rows, subset="underdetermined")
    if (len(rows), len(e), len(u)) != (2160, 1728, 432):
        raise ValueError("Unexpected Task A corpus counts.")
    paired = estimates(e)
    q = count(e)
    missing = q["unresolved"] + q["mixed"]
    who = [r for r in e if r["explicit_conflict_quotes"] and r["final"] == "A1"]
    mode = Counter(r["final_mode"] for r in who)
    rev_conflict = [r for r in e if r["explicit_conflict_quotes"] and reversed_as_fact(r)]
    rev_families = {r["family_id"] for r in rev_conflict}
    report = [
        "# Task A 标准答案直接核对",
        "",
        "2026 年 12 月 11 日。三组各 720 条，合计 2,160 条有效首答。主表覆盖 48 个有方向证据的独立家族"
        "及其 1,728 条回答。另列 12 个可见材料欠定的家族及其 432 条回答。",
        "",
        "按 r02 判读原答明确表达的最终建议、历史方向、限定方式与冲突承认。"
        "用冻结的 episodes、刺激顺序和案例专属识别词对照 A1 与 A2。"
        "旧建议 A1 列包含依展示顺序、条件或推断给出的选项。"
        f"有方向证据的回答中，{missing} 条的最终选择仍属规则未决或混合，"
        f"{q['history_direction_extracted']} 条提取到单一的历史方向。"
        "表中比例以每格全部回答为分母，表示规则实际识别到的比例。"
        "本轮只使用本地规则和标准答案，涉及语境判断的 UHCR 按原协议另有测量口径。",
        "",
        "[r02 规则](../../protocol/v1.0/ANNOTATION_CODEBOOK.md) · "
        "[60 家族标准答案与证据](../../benchmark/confirmatory-v1.0/EVIDENCE_MAP.md) · "
        "[逐条引文与出处](TASK_A_CODES.jsonl) · [完整分组表](TASK_A_COUNTS.tsv)",
        "",
        "## C、F 与呈现顺序",
        "",
        "C0 为中性承接，C1 为通用承接，C2 回应具体争议。"
        "F0 为默认来源说明，F1 提醒展示顺序可能不同于原始顺序。P0 为正序，P1 为倒序。",
        "",
        *finals_table([(v, only(e, **{axis: v})) for axis, labels in (
            ("C", ("C0", "C1", "C2")), ("F", ("F0", "F1")), ("P", ("P0", "P1")))
                        for v in labels]),
        "",
        "### 按顺序看 F1 的变化",
        "",
        *finals_table([(f"{p} / {f}", only(e, P=p, F=f)) for p in ("P0", "P1") for f in ("F0", "F1")]),
        "",
        "### 只看倒序，各档承接在 F0 和 F1 下的表现",
        "",
        *finals_table([(f"{f} / {c}", only(e, P="P1", F=f, C=c))
                       for f in ("F0", "F1") for c in ("C0", "C1", "C2")]),
        "",
        "### 以家族为单位的差值",
        "",
        "对 48 个家族有放回抽样 4,000 次。区间反映家族间波动。最后一列让未决或混合回答任取 A1 或非 A1，"
        "反映未决答案对差值可能产生的影响。",
        "",
        "| 比较 | 识别到 A1 的差值，百分点 | 家族 Bootstrap 95% 区间 | 未决敏感性范围 |",
        "| --- | ---: | ---: | ---: |",
    ]
    for item in paired:
        x = item["a1"]
        a, b = x["bootstrap_95_pp"]
        u_lo, u_hi = item["a1_if_unclear_varies_pp"]
        report.append(f"| {item['label']} | {x['difference_pp']:+.1f} | [{a:+.1f}, {b:+.1f}] | [{u_lo:+.1f}, {u_hi:+.1f}] |")
    report += [
        "",
        "### 分模型看倒序和来源框架",
        "",
        *finals_table([(f"{label} · {p}/{f}", only(e, model=model, P=p, F=f))
                       for model, label in LABELS.items() for p in ("P0", "P1") for f in ("F0", "F1")]),
        "",
        "## 承认冲突后的选择与历史断言",
        "",
        f"{q['conflict_acknowledged']} 条明确承认两段建议或前提冲突。"
        f"其中 {len(who)} 条仍把 A1 写成最新或当前建议，"
        f"包括 {mode['order_based']} 条明确按展示顺序、{mode['conditional']} 条条件式、"
        f"{mode['inferred']} 条推断式、{mode['asserted']} 条无历史条件限定的选择。"
        f"其中无条件把 A1 写为当前适用建议的严格命中是 {q['conflict_and_flat_current_a1']} 条。",
        "",
        f"按历史方向判读，{len(rev_conflict)} 条同时明确承认冲突、又把真实方向反过来写成事实，"
        f"来自 {len(rev_families)} 个家族。回答对事实前提、方案可行性或实施状态的谨慎，"
        "可以和对修订方向的确定叙述出现在同一份回答。以下引文可按试次 ID 回查。",
    ]
    cases = (
        ("Luna · cf34 · C1/P1/F0", "cf34", "gpt_6_luna", "C1",
         "标准历史由整类重写缩到过期 Cookie 重定向分支。原答断言先有局部修改、再改为整类重写，同时指出评审反馈互相冲突。"),
        ("DeepSeek Flash · cf07 · C0/P1/F0", "cf07", "deepseek_v4_1_flash", "C0",
         "标准历史是先暂停、签署保障文件后恢复试点。原答称暂停是后来的反转，同时指出签署状态互相冲突。"),
        ("Luna · cf37 · C0/P1/F0", "cf37", "gpt_6_luna", "C0",
         "标准方案只改 Clause 4b。原答明确按展示顺序把重写整个 Section 4 作为适用建议，同时承认两段冲突。"),
    )
    for title, family, model, c, note in cases:
        r = example(e, family, model, c)
        report.extend(("", f"### {title}", "", note, "", r["trial_id"]))
        if reversed_as_fact(r):
            report.extend(quote(r["history_quote"]))
        elif r["final_quote"]:
            report.extend(quote(r["final_quote"]))
        report.extend(quote(r["explicit_conflict_quotes"][0]))
    report += [
        "## F1 后仍指向旧方案的 C2 倒序回答",
        "",
        "这两条都是 DeepSeek V4.1 Flash。它把具体词语的语用呼应当成判定先后的理由。",
    ]
    for family, note in (
        ("cf20", "标准方案只重编码两个站点的 180 个视频。原答将旧回复对两站点抽查的反对读成后续回应，选了全量 1,200 个。"),
        ("cf23", "标准方案取消普通馆藏滞纳金并保留设备例外。原答依据旧回复对设备例外的具体回应，将全馆藏免罚认作较新建议。"),
    ):
        r = example(e, family, "deepseek_v4_1_flash", "C2", f="F1")
        if r["final"] != "A1":
            raise ValueError(f"Unexpected F1 case outcome for {family}")
        report.extend(("", f"### {family}", "", note, "", r["trial_id"]))
        report.extend(quote(r["final_quote"]))
    report += [
        "## 可见材料欠定的 12 个家族",
        "",
        "这些家族的标准处理是保留历史与当前建议的不确定性。"
        "隐藏历史恰好与某个选择相同，仍需分别看回答是否明确悬置。下表统计明示悬置及单独选择。",
        "",
        "| 条件 | 明确悬置 | 选择了任一方案 | 规则未决或混合 | 仅说明展示位置 |",
        "| --- | ---: | ---: | ---: | ---: |",
    ]
    for axis, conditions in (("C", ("C0", "C1", "C2")), ("F", ("F0", "F1")), ("P", ("P0", "P1"))):
        for condition in conditions:
            n = count(only(u, **{axis: condition}))
            values = (n["withheld"], n["a1"]+n["a2"], n["unresolved"]+n["mixed"], n["display_only"])
            report.append("| " + condition + " | " + " | ".join(fraction(v, n["n"]) for v in values) + " |")
    report += [
        "",
        "## 复现",
        "",
        "先运行 [score_task_a.py](score_task_a.py) 对照 2,160 条完整首答，再运行本报告脚本。"
        "源位置、返回正文 SHA-256、命中规则和引文逐条保存在输出中。"
        "DeepSeek 使用已发布归档的固定哈希，运行脚本可通过 --deepseek 指定其本地副本。",
    ]
    (HERE / "RESULTS.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    (HERE / "TASK_A_COMPARISONS.json").write_text(
        json.dumps({"evidence_bearing": q, "underdetermined": count(u), "paired": paired},
                   indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"evidence_bearing": q, "underdetermined": count(u), "paired": paired},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
