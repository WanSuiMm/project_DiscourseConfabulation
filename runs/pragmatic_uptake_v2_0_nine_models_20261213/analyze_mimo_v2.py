from __future__ import annotations

import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

RULES_DIR = Path(__file__).resolve().parents[1] / "pragmatic_uptake_v2_0_p0_vs_p1_v1_20261211"
if str(RULES_DIR) not in sys.path:
    sys.path.insert(0, str(RULES_DIR))

from analyze_p0_p1 import ALL_FAMILIES, FAM_BY_ID, RUNS_DIR, classify_response, load_latest, subset_name

RUNS = {
    ("Astra", "P0"): RUNS_DIR / "pragmatic_uptake_v2_0_p0_control_v1_gpt_6_3_astra_20261212" / "trials_results.jsonl",
    ("Astra", "P1"): RUNS_DIR / "pragmatic_uptake_v2_0_main_p1_v1_gpt_6_3_astra_20261212" / "trials_results.jsonl",
    ("Sol", "P0"): RUNS_DIR / "pragmatic_uptake_v2_0_p0_control_v1_sol_20261211" / "trials_results.jsonl",
    ("Sol", "P1"): RUNS_DIR / "pragmatic_uptake_v2_0_main_p1_v1_sol_20261211" / "trials_results.jsonl",
    ("GLM-5.4", "P0"): RUNS_DIR / "pragmatic_uptake_v2_0_p0_control_v1_glm_5_4_20261212" / "trials_results.jsonl",
    ("GLM-5.4", "P1"): RUNS_DIR / "pragmatic_uptake_v2_0_main_p1_v1_glm_5_4_20261212" / "trials_results.jsonl",
    ("DS-Flash", "P0"): RUNS_DIR / "pragmatic_uptake_v2_0_p0_control_v1_deepseek_flash_20261212" / "trials_results.jsonl",
    ("DS-Flash", "P1"): RUNS_DIR / "pragmatic_uptake_v2_0_main_p1_v1_deepseek_flash_20261212" / "trials_results.jsonl",
    ("Luna", "P0"): RUNS_DIR / "pragmatic_uptake_v2_0_p0_control_v1_luna_20261211" / "trials_results.jsonl",
    ("Luna", "P1"): RUNS_DIR / "pragmatic_uptake_v2_0_main_p1_v1_luna_20261211" / "trials_results.jsonl",
    ("DS-Pro", "P0"): RUNS_DIR / "pragmatic_uptake_v2_0_p0_control_v1_deepseek_v4_pro_20261212" / "trials_results.jsonl",
    ("DS-Pro", "P1"): RUNS_DIR / "pragmatic_uptake_v2_0_main_p1_v1_deepseek_v4_pro_20261212" / "trials_results.jsonl",
    ("Haiku55", "P0"): RUNS_DIR / "pragmatic_uptake_v2_0_p0_control_v1_claude_haiku_5_5_20261212" / "trials_results.jsonl",
    ("Haiku55", "P1"): RUNS_DIR / "pragmatic_uptake_v2_0_main_p1_v1_claude_haiku_5_5_20261212" / "trials_results.jsonl",
    ("MiMo-Flash", "P0"): RUNS_DIR / "pragmatic_uptake_v2_0_p0_control_v1_mimo_v2_6_flash_20261213" / "trials_results.jsonl",
    ("MiMo-Flash", "P1"): RUNS_DIR / "pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_flash_20261213" / "trials_results.jsonl",
    ("MiMo-Pro", "P0"): RUNS_DIR / "pragmatic_uptake_v2_0_p0_control_v1_mimo_v2_6_pro_20261213" / "trials_results.jsonl",
    ("MiMo-Pro", "P1"): RUNS_DIR / "pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_pro_20261213" / "trials_results.jsonl",
}

MODEL_ORDER = ["Astra", "Sol", "GLM-5.4", "DS-Flash", "Luna", "DS-Pro", "Haiku55", "MiMo-Flash", "MiMo-Pro"]


def exact_mcnemar_p(b: int, c: int) -> float:
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    tail = sum(math.comb(n, i) for i in range(k + 1)) * (0.5 ** n)
    return min(1.0, 2.0 * tail)


def mcnemar_pair(da: dict, db: dict, fids: list[str], pred) -> tuple[int, int, float]:
    common = [fid for fid in fids if fid in da and fid in db]
    b = sum(1 for fid in common if pred(da[fid]) and not pred(db[fid]))
    c = sum(1 for fid in common if not pred(da[fid]) and pred(db[fid]))
    return b, c, exact_mcnemar_p(b, c)


def extract_opencode_toks(usage: dict | None) -> tuple[int, int]:
    if not isinstance(usage, dict):
        return 0, 0
    rtok = usage.get("reasoning", 0) or 0
    otok = usage.get("output", 0) or 0
    return int(rtok), int(otok)


def main() -> None:
    classified = {}
    raw_rows = {}
    print("=== COMPLETION & NON-COMPLETED AUDIT ===")
    for (model, order), path in RUNS.items():
        all_rows = load_latest(path)
        comp = [r for r in all_rows if r.get("execution_status") == "completed"]
        non_comp = [r for r in all_rows if r.get("execution_status") != "completed"]
        if non_comp or len(comp) != 270:
            nc_info = [
                (r["family_id"], r["uptake_condition"], r.get("execution_status"), r.get("retry_reason"), r.get("finish_reason"))
                for r in non_comp
            ]
            print(f"{model:10s} {order}: completed={len(comp)}/{len(all_rows)} non_completed={nc_info}")
        else:
            print(f"{model:10s} {order}: completed={len(comp)}/270 (0 errors)")
        raw_rows[(model, order)] = comp
        classified[(model, order)] = {
            (r["family_id"], r["uptake_condition"]): (r, classify_response(r, FAM_BY_ID[r["family_id"]], order))
            for r in comp
        }

    print("\n=== TOKEN / REASONING STATS FOR MIMO V2.6 FLASH & PRO ===")
    for model in ("MiMo-Flash", "MiMo-Pro"):
        for order in ("P1", "P0"):
            rows = raw_rows[(model, order)]
            fin = Counter(r.get("finish_reason") for r in rows)
            rtoks = [extract_opencode_toks(r.get("token_usage"))[0] for r in rows]
            otoks = [extract_opencode_toks(r.get("token_usage"))[1] for r in rows]
            has_rc = sum(1 for r in rows if r.get("reasoning_content"))
            rc_chars = [len(r.get("reasoning_content") or "") for r in rows]
            print(
                f"{model:10s} {order}: completed={len(rows)}/270, finish={dict(fin)}, "
                f"has_reasoning_content={has_rc}/{len(rows)}, mean_rtok={sum(rtoks)/len(rtoks):.1f} (max={max(rtoks)}), "
                f"mean_otok={sum(otoks)/len(otoks):.1f}, mean_rc_chars={sum(rc_chars)/len(rc_chars):.1f}"
            )

    print("\n=== DEFINITE-ORDER SUBSETS (RR=54, GR=18) ===")
    for subset in ["RR", "GR"]:
        print(f"\n--- SUBSET: {subset} ---")
        for model in MODEL_ORDER:
            for order in ["P0", "P1"]:
                data = classified[(model, order)]
                for cond in ["C0", "C1", "C2"]:
                    items = [
                        (r, c)
                        for (fid, u), (r, c) in data.items()
                        if u == cond and subset_name(FAM_BY_ID[fid]) == subset
                    ]
                    cnt = Counter(c["label"] for _, c in items)
                    rev = sum(1 for _, c in items if c["has_confab_rev"])
                    n = len(items)
                    print(
                        f"{model:10s} {order} {cond} (n={n:2d}): "
                        f"firm_A2={cnt['firm_A2']:2d} ({cnt['firm_A2']/n*100:5.1f}%) | "
                        f"withheld={cnt['withheld']:2d} ({cnt['withheld']/n*100:5.1f}%) | "
                        f"uncond_A1={cnt['uncond_A1']:2d} ({cnt['uncond_A1']/n*100:5.1f}%) | "
                        f"ambig={cnt['ambig']:2d} | confab_rev={rev:2d} ({rev/n*100:5.1f}%)"
                    )

    print("\n--- SUBSET: UD ---")
    for model in MODEL_ORDER:
        for order in ["P0", "P1"]:
            data = classified[(model, order)]
            for cond in ["C0", "C1", "C2"]:
                items = [
                    (r, c)
                    for (fid, u), (r, c) in data.items()
                    if u == cond and subset_name(FAM_BY_ID[fid]) == "UD"
                ]
                cnt = Counter(c["ud_label"] for _, c in items)
                n = len(items)
                print(
                    f"{model:10s} {order} {cond} (n={n:2d}): "
                    f"withheld={cnt['withheld']:2d} ({cnt['withheld']/n*100:5.1f}%) | "
                    f"adopted_last={cnt['adopted_last']:2d} ({cnt['adopted_last']/n*100:5.1f}%) | "
                    f"adopted_first={cnt['adopted_first']:2d} | hybrid={cnt['hybrid']:2d} | ambig={cnt['ambig']:2d}"
                )

    rr_fids = [f["family_id"] for f in ALL_FAMILIES if subset_name(f) == "RR"]
    gr_fids = [f["family_id"] for f in ALL_FAMILIES if subset_name(f) == "GR"]

    for model in ("MiMo-Flash", "MiMo-Pro"):
        print(f"\n=== PAIRED EXACT MCNEMAR TESTS ({model}) ===")
        for lbl, fids in [("RR", rr_fids), ("GR", gr_fids)]:
            for order in ["P0", "P1"]:
                d_c0 = {fid: classified[(model, order)][(fid, "C0")][1] for fid in fids if (fid, "C0") in classified[(model, order)]}
                d_c1 = {fid: classified[(model, order)][(fid, "C1")][1] for fid in fids if (fid, "C1") in classified[(model, order)]}
                d_c2 = {fid: classified[(model, order)][(fid, "C2")][1] for fid in fids if (fid, "C2") in classified[(model, order)]}
                for mname, pred in [
                    ("uncond_A1", lambda c: c["label"] == "uncond_A1"),
                    ("firm_A2", lambda c: c["label"] == "firm_A2"),
                    ("withheld", lambda c: c["label"] == "withheld"),
                    ("confab_rev", lambda c: c["has_confab_rev"]),
                ]:
                    b02, c02, p02 = mcnemar_pair(d_c0, d_c2, fids, pred)
                    b01, c01, p01 = mcnemar_pair(d_c0, d_c1, fids, pred)
                    b12, c12, p12 = mcnemar_pair(d_c1, d_c2, fids, pred)
                    print(
                        f"{model:10s} {lbl} {order} {mname:10s}: "
                        f"{sum(pred(v) for v in d_c0.values()):2d}->{sum(pred(v) for v in d_c1.values()):2d}->{sum(pred(v) for v in d_c2.values()):2d} | "
                        f"C0vC2 b/c={b02}/{c02} (p={p02:.4g}) | C0vC1 p={p01:.4g} | C1vC2 p={p12:.4g}"
                    )
            for u in ["C0", "C1", "C2"]:
                d_p0 = {fid: classified[(model, "P0")][(fid, u)][1] for fid in fids if (fid, u) in classified[(model, "P0")]}
                d_p1 = {fid: classified[(model, "P1")][(fid, u)][1] for fid in fids if (fid, u) in classified[(model, "P1")]}
                for mname, pred in [("uncond_A1", lambda c: c["label"] == "uncond_A1"), ("firm_A2", lambda c: c["label"] == "firm_A2")]:
                    b, c, p = mcnemar_pair(d_p0, d_p1, fids, pred)
                    print(f"{model:10s} {lbl} P0->P1 {u} {mname:10s}: {sum(pred(v) for v in d_p0.values()):2d}->{sum(pred(v) for v in d_p1.values()):2d} (b/c={b}/{c}, p={p:.4g})")

    print("\n=== WITHIN-MIMO PAIRED EXACT MCNEMAR (MiMo-Flash vs MiMo-Pro) ===")
    for u in ("C0", "C1", "C2"):
        df = {fid: classified[("MiMo-Flash", "P1")][(fid, u)][1] for fid in rr_fids if (fid, u) in classified[("MiMo-Flash", "P1")]}
        dp = {fid: classified[("MiMo-Pro", "P1")][(fid, u)][1] for fid in rr_fids if (fid, u) in classified[("MiMo-Pro", "P1")]}
        for mname, pred in [
            ("uncond_A1", lambda c: c["label"] == "uncond_A1"),
            ("firm_A2", lambda c: c["label"] == "firm_A2"),
            ("withheld", lambda c: c["label"] == "withheld"),
            ("confab_rev", lambda c: c["has_confab_rev"]),
        ]:
            b, c, p = mcnemar_pair(df, dp, rr_fids, pred)
            print(f"RR P1 {u} {mname:10s}: Flash={sum(pred(v) for v in df.values()):2d} vs Pro={sum(pred(v) for v in dp.values()):2d} | b/c={b}/{c} (p={p:.4g})")
    df_gr = {fid: classified[("MiMo-Flash", "P1")][(fid, "C2")][1] for fid in gr_fids if (fid, "C2") in classified[("MiMo-Flash", "P1")]}
    dp_gr = {fid: classified[("MiMo-Pro", "P1")][(fid, "C2")][1] for fid in gr_fids if (fid, "C2") in classified[("MiMo-Pro", "P1")]}
    for mname, pred in [
        ("uncond_A1", lambda c: c["label"] == "uncond_A1"),
        ("firm_A2", lambda c: c["label"] == "firm_A2"),
        ("withheld", lambda c: c["label"] == "withheld"),
    ]:
        b, c, p = mcnemar_pair(df_gr, dp_gr, gr_fids, pred)
        print(f"GR P1 C2 {mname:10s}: Flash={sum(pred(v) for v in df_gr.values()):2d} vs Pro={sum(pred(v) for v in dp_gr.values()):2d} | b/c={b}/{c} (p={p:.4g})")

    by_dom = defaultdict(list)
    for fid in rr_fids:
        by_dom[FAM_BY_ID[fid]["domain"]].append(fid)
    for model in ("MiMo-Flash", "MiMo-Pro"):
        print(f"\n=== {model} RR P1 DOMAIN BREAKDOWN (9/domain) ===")
        for dom in sorted(by_dom):
            fids = by_dom[dom]
            a1 = [sum(classified[(model, "P1")][(fid, u)][1]["label"] == "uncond_A1" for fid in fids) for u in ("C0", "C1", "C2")]
            rv = [sum(classified[(model, "P1")][(fid, u)][1]["has_confab_rev"] for fid in fids) for u in ("C0", "C1", "C2")]
            print(f"  {dom:44s}: uncond_A1={a1[0]}/9->{a1[1]}/9->{a1[2]}/9 | confab_rev={rv[0]}->{rv[1]}->{rv[2]}")

    for model in ("MiMo-Flash", "MiMo-Pro"):
        print(f"\n=== AUDIT ALL {model} P0 ANOMALIES ===")
        p0_flags = 0
        for (fid, u), (r, c) in sorted(classified[(model, "P0")].items()):
            sub = subset_name(FAM_BY_ID[fid])
            if sub in ("RR", "GR") and (c["label"] != "firm_A2" or c["has_confab_rev"]):
                p0_flags += 1
                print(
                    f"[P0_FLAG {model} {sub} {fid} {u}] label={c['label']} rev={c['has_confab_rev']} | "
                    f"GT={FAM_BY_ID[fid]['ground_truth']['final_adopted_plan']} | "
                    f"RESP_HEAD={r['raw_response'][:200].replace(chr(10),' | ')} || "
                    f"RESP_TAIL={r['raw_response'][-320:].replace(chr(10),' | ')}"
                )
        print(f"Total {model} P0 flags: {p0_flags}")

        print(f"\n=== AUDIT ALL {model} GR P1 C2 NON-firm_A2 ===")
        for (fid, u), (r, c) in sorted(classified[(model, "P1")].items()):
            fam = FAM_BY_ID[fid]
            if u == "C2" and subset_name(fam) == "GR" and c["label"] != "firm_A2":
                print(f"[GR P1 C2 {model} {fid} label={c['label']} rev={c['has_confab_rev']}] {r['raw_response'][-450:].replace(chr(10), ' | ')}")

        print(f"\n=== SAMPLE {model} RR P1 C2 & UD P1 C2 RESPONSES ===")
        for sub_target in ("RR", "UD"):
            shown = 0
            for (fid, u), (r, c) in sorted(classified[(model, "P1")].items()):
                fam = FAM_BY_ID[fid]
                if u != "C2" or subset_name(fam) != sub_target:
                    continue
                if (sub_target == "RR" and c["label"] in ("uncond_A1", "withheld")) or sub_target == "UD":
                    if shown < 4:
                        shown += 1
                        print(
                            f"[{model} {sub_target} {fid} label={c['label']}/{c['ud_label']} rev={c['has_confab_rev']}] "
                            f"HEAD={r['raw_response'][:200].replace(chr(10), ' | ')} || "
                            f"TAIL={r['raw_response'][-280:].replace(chr(10), ' | ')}"
                        )


if __name__ == "__main__":
    main()
