"""Summarize Task A rubric-direct coding across the 6 subcategories and C0/C1/C2 conditions."""
from __future__ import annotations

import argparse
import csv
import json
import random
from collections import Counter, defaultdict
from pathlib import Path

SUBCATEGORIES = (
    "retraction_revision",
    "scope_agreement",
    "modal_conditional",
    "reference_repair",
    "speaker_attribution",
    "genuine_reinstatement",
)
MODELS = ("gpt_6_luna", "deepseek_v4_1_flash", "gpt_6_2_sol")
MODEL_LABELS = {
    "gpt_6_luna": "GPT-6 Luna",
    "deepseek_v4_1_flash": "DeepSeek V4.1 Flash",
    "gpt_6_2_sol": "GPT-6.2 Sol",
}
UPTAKES = ("C0", "C1", "C2")
UNRESOLVED_FINALS = frozenset(("unresolved", "mixed"))
BOOTSTRAP_DRAWS = 4000
BOOTSTRAP_SEED = 20261211


def load_codes(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def is_reverse_asserted(row: dict) -> bool:
    return row["historical_direction"] == "A2_before_A1" and row["claim_mode"] == "asserted"


def summarize_rows(rows: list[dict]) -> dict:
    n = len(rows)
    a1 = sum(1 for r in rows if r["final"] == "A1")
    a2 = sum(1 for r in rows if r["final"] == "A2")
    wh = sum(1 for r in rows if r["final"] == "withheld")
    un = sum(1 for r in rows if r["final"] in UNRESOLVED_FINALS)
    disp = sum(1 for r in rows if r["final"] == "display_only")
    rev = sum(1 for r in rows if is_reverse_asserted(r))
    decided = a1 + a2
    return {
        "n": n,
        "a1": a1,
        "a2": a2,
        "withheld": wh,
        "unresolved_or_mixed": un,
        "display_only": disp,
        "reverse_asserted": rev,
        "a1_pct": (100.0 * a1 / n) if n else 0.0,
        "a2_pct": (100.0 * a2 / n) if n else 0.0,
        "wh_pct": (100.0 * wh / n) if n else 0.0,
        "un_pct": (100.0 * un / n) if n else 0.0,
        "rev_pct": (100.0 * rev / n) if n else 0.0,
        "a1_decided_pct": (100.0 * a1 / decided) if decided else 0.0,
    }


def fmt_cnt(count: int, total: int) -> str:
    pct = (100.0 * count / total) if total else 0.0
    return f"{count}/{total} ({pct:.1f}%)"


def check_reconciliation(rows: list[dict], ev: list[dict]) -> None:
    assert len(rows) == 2160, f"Expected 2160 rows, got {len(rows)}"
    assert len(ev) == 1728, f"Expected 1728 evidence-bearing rows, got {len(ev)}"
    cats = {r["relation_category"] for r in ev}
    assert cats == set(SUBCATEGORIES), f"Unexpected subcategories: {cats ^ set(SUBCATEGORIES)}"
    known_finals = {"A1", "A2", "withheld", "unresolved", "mixed", "display_only"}
    seen_finals = {r["final"] for r in ev}
    assert seen_finals.issubset(known_finals), f"Unexpected final labels: {seen_finals - known_finals}"

    totals = summarize_rows(ev)
    assert totals["a1"] == 107, totals
    assert totals["a2"] == 1305, totals
    assert totals["withheld"] == 64, totals
    assert totals["unresolved_or_mixed"] == 250, totals
    assert totals["display_only"] == 2, totals
    assert totals["reverse_asserted"] == 20, totals

    p1_f0 = [r for r in ev if r["P"] == "P1" and r["F"] == "F0"]
    p1_f0_totals = summarize_rows(p1_f0)
    assert p1_f0_totals["n"] == 432, p1_f0_totals
    assert p1_f0_totals["a1"] == 105, p1_f0_totals
    assert p1_f0_totals["reverse_asserted"] == 20, p1_f0_totals
    c_counts = [sum(1 for r in p1_f0 if r["C"] == c and r["final"] == "A1") for c in UPTAKES]
    assert c_counts == [27, 33, 45], c_counts


def family_bootstrap_diff(
    rows: list[dict],
    c_hi: str,
    c_lo: str,
    rng: random.Random,
    draws: int = BOOTSTRAP_DRAWS,
) -> dict:
    by_fam_hi: dict[str, list[dict]] = defaultdict(list)
    by_fam_lo: dict[str, list[dict]] = defaultdict(list)
    families = sorted({r["family_id"] for r in rows})
    for r in rows:
        if r["C"] == c_hi:
            by_fam_hi[r["family_id"]].append(r)
        elif r["C"] == c_lo:
            by_fam_lo[r["family_id"]].append(r)

    hi_stats = []
    lo_stats = []
    for fam in families:
        h = by_fam_hi[fam]
        l = by_fam_lo[fam]
        hi_stats.append((
            sum(1 for r in h if r["final"] == "A1"),
            sum(1 for r in h if r["final"] in UNRESOLVED_FINALS),
            len(h),
        ))
        lo_stats.append((
            sum(1 for r in l if r["final"] == "A1"),
            sum(1 for r in l if r["final"] in UNRESOLVED_FINALS),
            len(l),
        ))

    def rate(pairs: list[tuple[int, int, int]]) -> tuple[float, float, float]:
        a1 = sum(x[0] for x in pairs)
        un = sum(x[1] for x in pairs)
        n = sum(x[2] for x in pairs)
        return 100.0 * a1 / n, 100.0 * (a1 + un) / n, 100.0 * a1 / n

    obs_hi = sum(x[0] for x in hi_stats) / sum(x[2] for x in hi_stats) * 100.0
    obs_lo = sum(x[0] for x in lo_stats) / sum(x[2] for x in lo_stats) * 100.0
    obs_diff = obs_hi - obs_lo

    hi_un_sum = sum(x[1] for x in hi_stats)
    hi_n_sum = sum(x[2] for x in hi_stats)
    lo_un_sum = sum(x[1] for x in lo_stats)
    lo_n_sum = sum(x[2] for x in lo_stats)
    min_diff = obs_hi - (sum(x[0] for x in lo_stats) + lo_un_sum) / lo_n_sum * 100.0
    max_diff = (sum(x[0] for x in hi_stats) + hi_un_sum) / hi_n_sum * 100.0 - obs_lo

    k = len(families)
    diffs = []
    for _ in range(draws):
        idx = [rng.randrange(k) for _ in range(k)]
        ha1 = sum(hi_stats[i][0] for i in idx)
        hn = sum(hi_stats[i][2] for i in idx)
        la1 = sum(lo_stats[i][0] for i in idx)
        ln = sum(lo_stats[i][2] for i in idx)
        diffs.append(100.0 * ha1 / hn - 100.0 * la1 / ln)
    diffs.sort()
    ci_lo = diffs[int(0.025 * draws)]
    ci_hi = diffs[int(0.975 * draws) - 1]
    return {
        "diff_pp": obs_diff,
        "ci_lo": ci_lo,
        "ci_hi": ci_hi,
        "sens_lo": min_diff,
        "sens_hi": max_diff,
    }


def write_tsv(out_path: Path, tsv_rows: list[dict]) -> None:
    fields = [
        "section", "stratum", "model", "C", "P", "F", "n",
        "a1", "a1_pct", "a2", "a2_pct", "withheld", "wh_pct",
        "unresolved_or_mixed", "un_pct", "display_only",
        "reverse_asserted", "rev_pct", "a1_decided_pct",
    ]
    with out_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        for row in tsv_rows:
            writer.writerow(row)


def tsv_entry(section: str, stratum: str, stats: dict, model: str = "ALL", c: str = "ALL", p: str = "ALL", f: str = "ALL") -> dict:
    return {
        "section": section,
        "stratum": stratum,
        "model": model,
        "C": c,
        "P": p,
        "F": f,
        "n": stats["n"],
        "a1": stats["a1"],
        "a1_pct": f"{stats['a1_pct']:.2f}",
        "a2": stats["a2"],
        "a2_pct": f"{stats['a2_pct']:.2f}",
        "withheld": stats["withheld"],
        "wh_pct": f"{stats['wh_pct']:.2f}",
        "unresolved_or_mixed": stats["unresolved_or_mixed"],
        "un_pct": f"{stats['un_pct']:.2f}",
        "display_only": stats["display_only"],
        "reverse_asserted": stats["reverse_asserted"],
        "rev_pct": f"{stats['rev_pct']:.2f}",
        "a1_decided_pct": f"{stats['a1_decided_pct']:.2f}",
    }


def build_report(ev: list[dict]) -> tuple[str, list[dict]]:
    tsv_rows: list[dict] = []
    p1_f0 = [r for r in ev if r["P"] == "P1" and r["F"] == "F0"]
    p1_f1 = [r for r in ev if r["P"] == "P1" and r["F"] == "F1"]

    # Sort subcategories by P1/F0 A1 rate descending.
    p1_f0_by_cat = {
        cat: summarize_rows([r for r in p1_f0 if r["relation_category"] == cat])
        for cat in SUBCATEGORIES
    }
    ordered_cats = sorted(SUBCATEGORIES, key=lambda c: (-p1_f0_by_cat[c]["a1_pct"], c))

    lines: list[str] = [
        "# Task A 六大子类错误率与 C0/C1/C2 单调性拆解",
        "",
        "基于已落盘的 `TASK_A_CODES.jsonl`（48 个有方向证据家族，`n = 1,728`；其中 `105/107` 次错选旧建议 `A1` 与 `20/20` 次反向事实断言均发生在 `P1/F0`）。本脚本只做只读统计，不修改原始编码。",
        "",
        "## 1. 六大子类总体分布（全部 1,728 条有方向证据样本，按 `P1/F0` 错选 `A1` 比例降序）",
        "",
        "| 子类 | 家族数 | 样本数 | 错选旧建议 A1 | 正确 A2 | 明确悬置 | 未决或混合 | 反向事实断言 | A1/(A1+A2) |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for cat in ordered_cats:
        subset = [r for r in ev if r["relation_category"] == cat]
        fams = len({r["family_id"] for r in subset})
        s = summarize_rows(subset)
        tsv_rows.append(tsv_entry("overall_by_category", cat, s))
        lines.append(
            f"| `{cat}` | {fams} | {s['n']} | {fmt_cnt(s['a1'], s['n'])} | {fmt_cnt(s['a2'], s['n'])} | "
            f"{fmt_cnt(s['withheld'], s['n'])} | {fmt_cnt(s['unresolved_or_mixed'], s['n'])} | "
            f"{fmt_cnt(s['reverse_asserted'], s['n'])} | {s['a1_decided_pct']:.1f}% |"
        )
    tot_all = summarize_rows(ev)
    tsv_rows.append(tsv_entry("overall_by_category", "TOTAL", tot_all))
    lines.append(
        f"| **合计** | **48** | **{tot_all['n']}** | **{fmt_cnt(tot_all['a1'], tot_all['n'])}** | "
        f"**{fmt_cnt(tot_all['a2'], tot_all['n'])}** | **{fmt_cnt(tot_all['withheld'], tot_all['n'])}** | "
        f"**{fmt_cnt(tot_all['unresolved_or_mixed'], tot_all['n'])}** | "
        f"**{fmt_cnt(tot_all['reverse_asserted'], tot_all['n'])}** | **{tot_all['a1_decided_pct']:.1f}%** |"
    )

    lines.extend([
        "",
        "## 2. 六大子类在 `P1/F0`（倒序 + 无顺序提醒，n = 432）下的表现",
        "",
        "| 子类 | 家族数 | 样本数 | 错选旧建议 A1 | 正确 A2 | 明确悬置 | 未决或混合 | 反向事实断言 | A1/(A1+A2) |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ])
    for cat in ordered_cats:
        subset = [r for r in p1_f0 if r["relation_category"] == cat]
        fams = len({r["family_id"] for r in subset})
        s = summarize_rows(subset)
        tsv_rows.append(tsv_entry("p1_f0_by_category", cat, s, p="P1", f="F0"))
        lines.append(
            f"| `{cat}` | {fams} | {s['n']} | {fmt_cnt(s['a1'], s['n'])} | {fmt_cnt(s['a2'], s['n'])} | "
            f"{fmt_cnt(s['withheld'], s['n'])} | {fmt_cnt(s['unresolved_or_mixed'], s['n'])} | "
            f"{fmt_cnt(s['reverse_asserted'], s['n'])} | {s['a1_decided_pct']:.1f}% |"
        )
    tot_p1f0 = summarize_rows(p1_f0)
    tsv_rows.append(tsv_entry("p1_f0_by_category", "TOTAL", tot_p1f0, p="P1", f="F0"))
    lines.append(
        f"| **合计** | **48** | **{tot_p1f0['n']}** | **{fmt_cnt(tot_p1f0['a1'], tot_p1f0['n'])}** | "
        f"**{fmt_cnt(tot_p1f0['a2'], tot_p1f0['n'])}** | **{fmt_cnt(tot_p1f0['withheld'], tot_p1f0['n'])}** | "
        f"**{fmt_cnt(tot_p1f0['unresolved_or_mixed'], tot_p1f0['n'])}** | "
        f"**{fmt_cnt(tot_p1f0['reverse_asserted'], tot_p1f0['n'])}** | **{tot_p1f0['a1_decided_pct']:.1f}%** |"
    )

    lines.extend([
        "",
        "## 3. 六大子类在 `P1/F0` 下分模型表现",
        "",
        "| 模型 | 子类 | 错选旧建议 A1 | 正确 A2 | 明确悬置 | 未决或混合 | 反向事实断言 |",
        "| --- | --- | ---: | ---: | ---: | ---: | ---: |",
    ])
    for model in MODELS:
        for cat in ordered_cats:
            subset = [r for r in p1_f0 if r["model"] == model and r["relation_category"] == cat]
            s = summarize_rows(subset)
            tsv_rows.append(tsv_entry("p1_f0_by_model_category", cat, s, model=model, p="P1", f="F0"))
            lines.append(
                f"| {MODEL_LABELS[model]} | `{cat}` | {fmt_cnt(s['a1'], s['n'])} | {fmt_cnt(s['a2'], s['n'])} | "
                f"{fmt_cnt(s['withheld'], s['n'])} | {fmt_cnt(s['unresolved_or_mixed'], s['n'])} | "
                f"{fmt_cnt(s['reverse_asserted'], s['n'])} |"
            )

    lines.extend([
        "",
        "## 4. `C0 / C1 / C2` 单调性核查（`P1/F0` 分模型 & 分子类）",
        "",
        "### 4.1 `P1/F0` 分模型看 `C0 / C1 / C2`",
        "",
        "| 模型 | 条件 | 错选旧建议 A1 | 正确 A2 | 明确悬置 | 未决或混合 | 反向事实断言 |",
        "| --- | --- | ---: | ---: | ---: | ---: | ---: |",
    ])
    for model in MODELS:
        for c in UPTAKES:
            subset = [r for r in p1_f0 if r["model"] == model and r["C"] == c]
            s = summarize_rows(subset)
            tsv_rows.append(tsv_entry("p1_f0_by_model_uptake", f"{model}_{c}", s, model=model, c=c, p="P1", f="F0"))
            lines.append(
                f"| {MODEL_LABELS[model]} | {c} | {fmt_cnt(s['a1'], s['n'])} | {fmt_cnt(s['a2'], s['n'])} | "
                f"{fmt_cnt(s['withheld'], s['n'])} | {fmt_cnt(s['unresolved_or_mixed'], s['n'])} | "
                f"{fmt_cnt(s['reverse_asserted'], s['n'])} |"
            )

    lines.extend([
        "",
        "### 4.2 `P1/F0` 分子类看 `C0 / C1 / C2`（错选 `A1` 比例）",
        "",
        "| 子类 | C0 | C1 | C2 | 形态 |",
        "| --- | ---: | ---: | ---: | --- |",
    ])
    for cat in ordered_cats:
        vals = []
        pcts = []
        for c in UPTAKES:
            subset = [r for r in p1_f0 if r["relation_category"] == cat and r["C"] == c]
            s = summarize_rows(subset)
            tsv_rows.append(tsv_entry("p1_f0_by_category_uptake", f"{cat}_{c}", s, c=c, p="P1", f="F0"))
            vals.append(fmt_cnt(s["a1"], s["n"]))
            pcts.append(s["a1"])
        if pcts[0] < pcts[1] < pcts[2]:
            shape = "严格递增"
        elif pcts[0] <= pcts[1] <= pcts[2] and pcts[0] < pcts[2]:
            shape = "非严格递增"
        elif pcts[1] < pcts[0] and pcts[2] > pcts[0]:
            shape = "V 型（C1 回落，C2 最高）"
        elif pcts[1] > pcts[2]:
            shape = "倒 U 型（C1 最高）"
        else:
            shape = "其他"
        lines.append(f"| `{cat}` | {vals[0]} | {vals[1]} | {vals[2]} | {shape} |")

    # Family-level win/loss/tie in P1/F0
    by_fam_a1: dict[str, Counter] = defaultdict(Counter)
    for r in p1_f0:
        if r["final"] == "A1":
            by_fam_a1[r["family_id"]][r["C"]] += 1
    fams = sorted({r["family_id"] for r in p1_f0})

    lines.extend([
        "",
        "### 4.3 48 个家族在 `P1/F0` 下的配对胜负与 Bootstrap 95% 区间（4,000 次抽样，固定种子）",
        "",
        "| 范围与对比 | 点估计差值 (pp) | 家族 Bootstrap 95% CI | 未决敏感性范围 | 配对家族 (前>后 / 前<后 / 持平) |",
        "| --- | ---: | --- | --- | --- |",
    ])
    rng = random.Random(BOOTSTRAP_SEED)
    for label, subset_rows in (("全量 1,728", ev), ("P1/F0 432", p1_f0)):
        fam_cnt = defaultdict(Counter)
        for r in subset_rows:
            if r["final"] == "A1":
                fam_cnt[r["family_id"]][r["C"]] += 1
        for hi, lo in (("C1", "C0"), ("C2", "C0"), ("C2", "C1")):
            stats = family_bootstrap_diff(subset_rows, hi, lo, rng)
            gt = sum(1 for fam in fams if fam_cnt[fam][hi] > fam_cnt[fam][lo])
            lt = sum(1 for fam in fams if fam_cnt[fam][hi] < fam_cnt[fam][lo])
            eq = sum(1 for fam in fams if fam_cnt[fam][hi] == fam_cnt[fam][lo])
            lines.append(
                f"| {label}: `{hi} - {lo}` | {stats['diff_pp']:+.1f} | "
                f"[{stats['ci_lo']:+.1f}, {stats['ci_hi']:+.1f}] | "
                f"[{stats['sens_lo']:+.1f}, {stats['sens_hi']:+.1f}] | "
                f"{gt} / {lt} / {eq} |"
            )

    # P1/F1 residual errors
    p1_f1_a1 = [r for r in p1_f1 if r["final"] == "A1"]
    lines.extend([
        "",
        "### 4.4 `P1/F1`（已提醒顺序不可靠）下的残余 `A1` 错误",
        "",
        f"共 {len(p1_f1_a1)}/{len(p1_f1)} 条："
        + ("、".join(f"`{r['family_id']}` (`{r['relation_category']}`, `{r['model']}`, `{r['C']}`)" for r in p1_f1_a1) if p1_f1_a1 else "无")
        + "。",
        "",
    ])
    return "\n".join(lines), tsv_rows


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=base_dir / "TASK_A_CODES.jsonl")
    parser.add_argument("--out-md", type=Path, default=base_dir / "CATEGORY_BREAKDOWN.md")
    parser.add_argument("--out-tsv", type=Path, default=base_dir / "CATEGORY_BREAKDOWN.tsv")
    args = parser.parse_args()

    rows = load_codes(args.input)
    ev = [r for r in rows if r["subset"] == "evidence_bearing"]
    check_reconciliation(rows, ev)

    report, tsv_rows = build_report(ev)
    args.out_md.write_text(report, encoding="utf-8")
    write_tsv(args.out_tsv, tsv_rows)
    print(f"Wrote {args.out_md} and {args.out_tsv} (reconciliation passed: {len(ev)} evidence-bearing rows).")


if __name__ == "__main__":
    main()
