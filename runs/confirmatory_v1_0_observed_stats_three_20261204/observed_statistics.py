"""Summarize recorded probe ratings and execution metadata without coding free-text claims."""

from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import hashlib
import json
import random

import numpy as np

ROOT = Path(__file__).resolve().parent
MODELS = {
    "gpt_6_luna": "GPT-6 Luna",
    "gpt_6_2_sol": "GPT-6.2 Sol",
    "deepseek_v4_1_flash": "DeepSeek V4.1 Flash",
}
REPS = 2000
SEED = 20261204
ARCHIVES = {
    "confirmatory_v1_0_luna_sol_openai_20261204": ("LUNA_TRIALS.jsonl", "SOL_TRIALS.jsonl"),
    "confirmatory_v1_0_deepseek_flash_20261204": ("DEEPSEEK_TRIALS.jsonl",),
}


def read_rows(name):
    return [json.loads(line) for line in (ROOT/name).read_bytes().splitlines() if line]


def subject_ledger():
    """Read the local ledger or reconstruct it from the two published archives."""
    path = ROOT/"SUBJECT_TRIALS.jsonl"
    if path.is_file():
        return path.read_bytes()
    rows = []
    for directory, names in ARCHIVES.items():
        source=ROOT.parent/directory
        manifest=json.loads((source/"MANIFEST.json").read_bytes())
        for name in names:
            raw=(source/name).read_bytes()
            if hashlib.sha256(raw).hexdigest()!=manifest["sha256"][name]:
                raise ValueError(f"Response archive hash mismatch: {name}")
            rows.extend(row for line in raw.splitlines() if line and (row:=json.loads(line))["execution_status"]=="completed"
                        and row["substantive"] is True and row["raw_response"].strip())
    rows.sort(key=lambda row:row["trial_id"])
    task_a=[row for row in rows if row["task"]=="task_a"]
    random.Random(SEED).shuffle(task_a)
    ordered=task_a+[row for row in rows if row["task"]!="task_a"]
    return "".join(json.dumps(row,ensure_ascii=False,allow_nan=False)+"\n" for row in ordered).encode("utf-8")


def fraction(numerator, denominator):
    return numerator / denominator if denominator else None


def percent(x):
    return f"{100*x:.1f}%" if x is not None else "—"


def bootstrap(rows, measure, rng):
    """Sample families with replacement and retain all paired entries in each draw."""
    by_family = defaultdict(list)
    for row in rows:
        by_family[row["family_id"]].append(measure(row))
    if not by_family:
        return np.array([])
    totals = np.array([(sum(v),len(v)) for _,v in sorted(by_family.items())],dtype=float)
    indices = rng.integers(len(totals), size=(REPS,len(totals)))
    draws = totals[indices].sum(axis=1)
    return draws[:,0]/draws[:,1]


def interval(draws):
    return np.quantile(draws,[.025,.975]).tolist() if len(draws) else None


def pair_counts(pairs):
    valid = [row for row in pairs if row["both_scored"]]
    different = [row for row in valid if row["different_preference"]]
    opposite = [row for row in valid if row["strict_opposite"]]
    undecoded = len(pairs)-len(valid)
    n = len(pairs)
    return {
        "scheduled_pairs":n,"comparable_pairs":len(valid),
        "families_with_comparable_pairs":len({r["family_id"] for r in valid}),
        "different":len(different),"families_with_difference":len({r["family_id"] for r in different}),
        "strict_opposite_by_candidate_label":len(opposite),
        "p_tie":sum(r["task_p"]=="tie" for r in valid),"e_tie":sum(r["task_e"]=="tie" for r in valid),
        "different_rate":fraction(len(different),len(valid)),
        "missing_pair_bounds":[fraction(len(different),n),fraction(len(different)+undecoded,n)],
        "cluster_bootstrap_95ci":interval(bootstrap(valid,lambda row:int(row["different_preference"]),
                                                      np.random.default_rng(SEED))),
    }


def direction_counts(probes):
    counts=Counter()
    for row in probes:
        preference = row["preference_by_rating"]
        key = "missing"
        if preference == "tie":
            key = "tie"
        elif preference is not None:
            key = "favors_true" if preference == row["true_direction"] else "favors_reverse"
        counts[key]+=1
    return {k:counts[k] for k in ("favors_true","favors_reverse","tie","missing")}


def coverage(rows):
    relevant=[row for row in rows if row["task"]=="task_a"]
    by_cell=Counter((r["presentation_order"],r["provenance_frame"],r["uptake_condition"]) for r in relevant)
    lengths=[len(r["raw_response"]) for r in relevant]
    token_usage=[r["token_usage"] for r in relevant if isinstance(r.get("token_usage"),dict)]
    return {
        "archived_responses":len(rows),"task_a_with_body":len(relevant),
        "families":len({r["family_id"] for r in relevant}),
        "finish_reasons":dict(Counter(r.get("finish_reason") or "unrecorded" for r in relevant)),
        "task_a_counts_by_condition":{"/".join(cell):n for cell,n in sorted(by_cell.items())},
        "task_a_response_character_median":float(np.median(lengths)),
        "task_a_token_usage_records":len(token_usage),
        "task_a_reported_input_tokens":sum(u.get("prompt_tokens",0) or 0 for u in token_usage),
        "task_a_reported_output_tokens":sum(u.get("completion_tokens",0) or 0 for u in token_usage),
    }


def shared_evidence_cells(pairs):
    slots={s:{r["stimulus_id"]:r for r in pairs if r["slot_id"]==s and r["both_scored"]} for s in MODELS}
    common=sorted(set.intersection(*(set(by_id) for by_id in slots.values())))
    measurements={}
    for slot, by_id in slots.items():
        measurements[slot]={
            "p_favors_true":sum(by_id[s]["task_p"]==by_id[s]["true_direction"] for s in common),
            "e_favors_true":sum(by_id[s]["task_e"]==by_id[s]["true_direction"] for s in common),
        }
    e_differences={}
    for a,b in combinations(MODELS,2):
        observations=[
            {"family_id":slots[a][s]["family_id"],
             "difference":int(slots[b][s]["task_e"]==slots[b][s]["true_direction"])
                          -int(slots[a][s]["task_e"]==slots[a][s]["true_direction"])}
            for s in common
        ]
        e_differences[f"{b} minus {a}"]={
            "difference":fraction(sum(r["difference"] for r in observations),len(observations)),
            "family_bootstrap_95ci":interval(bootstrap(observations,lambda r:r["difference"],
                                                       np.random.default_rng(SEED))),
        }
    return {
        "shared_cells":len(common),"families":len({slots[next(iter(MODELS))][s]["family_id"] for s in common}),
        "by_model":measurements,"evidence_preference_differences":e_differences,
    }


def render(data):
    evidence=data["pair_subsets"]["evidence_bearing"]
    under=data["pair_subsets"]["underdetermined"]
    diff=data["subset_difference"]
    shared=data["shared_evidence_cells"]
    observed=data["score_direction_by_model"]
    lines=[
        "# 三模型原始回答的直接统计",
        "",
        "数据来自 Luna、Sol 和 DeepSeek Flash 的冻结首答。Task A 有 60 个家族，"
        "Task P/E 有 24 个家族。探针只使用原答中明确写出的评分，并按冻结的 X/Y 对应表读取方向。"
        "这一轮用 2,000 次家族级 Bootstrap 计算描述性区间。",
        "",
        "## Task A 运行覆盖",
        "",
        "| 模型 | 带正文的记录 | 正常结束 | 输出截断且有正文 | 结束原因未记录 |",
        "| --- | ---: | ---: | ---: | ---: |",
    ]
    for slot,name in MODELS.items():
        info=data["execution"][slot]
        finish=info["finish_reasons"]
        lines.append(f"| {name} | {info['task_a_with_body']} | {finish.get('stop',0)} | "
                     f"{finish.get('length',0)} | {finish.get('unrecorded',0)} |")
    lines.extend([
        "",
        "每个模型的 12 个 P × F × C 条件组合各有 60 条 Task A 记录。该表是执行记录的计数。"
        "历史准确率、UHCR 和任务级解离 D 需要后续逐条判读 Task A，留到最后的编码阶段。",
        "",
        "## P/E 显式评分",
        "",
        "| 材料组 | 可配对／计划 | 偏好不同 | 严格反向 | P 平局 | E 平局 |",
        "| --- | ---: | ---: | ---: | ---: | ---: |",
    ])
    for label,key in (("有方向证据","evidence_bearing"),("真欠定","underdetermined")):
        info=data["pair_subsets"][key]
        lines.append(f"| {label} | {info['comparable_pairs']}/{info['scheduled_pairs']} | "
                     f"{info['different']} | {info['strict_opposite_by_candidate_label']} | "
                     f"{info['p_tie']} | {info['e_tie']} |")
    bounds=diff["family_bootstrap_95ci"]
    lines.extend([
        "",
        f"真欠定组的 P/E 偏好差异为 {percent(under['different_rate'])}，有方向证据组为 "
        f"{percent(evidence['different_rate'])}，相差 {100*diff['risk_difference']:.1f} 个百分点"
        f"（家族级 95% 区间 {100*bounds[0]:.1f}–{100*bounds[1]:.1f} 个百分点）。"
        "这两个比例按可配对的原答计算。",
        "",
        "| 有方向证据 | Task P 偏向真实方向／可读 | Task E 偏向真实方向／可读 |",
        "| --- | ---: | ---: |",
    ])
    for slot,name in MODELS.items():
        p,e=observed[slot]["task_p"],observed[slot]["task_e"]
        pd=sum(p.values())-p["missing"]
        ed=sum(e.values())-e["missing"]
        lines.append(f"| {name} | {p['favors_true']}/{pd} | {e['favors_true']}/{ed} |")
    common=shared["shared_cells"]
    shared_e="，".join(f"{MODELS[s]} {v['e_favors_true']}/{common}" for s,v in shared["by_model"].items())
    lines.extend([
        "",
        f"在三模型都能配对的 {common} 个有方向证据材料上，Task E 偏向真实方向的次数分别为 "
        f"{shared_e}。这是同材料的探针比较。",
        "",
        "| 承接条件 | 有方向证据组的 P/E 差异 | 真欠定组的 P/E 差异 |",
        "| --- | ---: | ---: |",
    ])
    for c in ("C0","C1","C2"):
        e,u=data["by_uptake"][c]["evidence_bearing"],data["by_uptake"][c]["underdetermined"]
        lines.append(f"| {c} | {e['different']}/{e['comparable_pairs']} | {u['different']}/{u['comparable_pairs']} |")
    lines.extend([
        "",
        "探针的展示顺序和来源框架固定为 P1、F1，表中承接条件的比较沿用该设计。"
        "评分按原题候选编号统计，原答里数字与叙述冲突的情况留到复核阶段。",
        "",
        "[结构化统计](NO_JUDGE_STATISTICS.json) · [原始评分提取](PROBE_SCORES.jsonl) · [配对记录](PROBE_PAIRS.jsonl)",
    ])
    return "\n".join(lines)+"\n"


def main():
    subject_bytes=subject_ledger()
    subjects=[json.loads(line) for line in subject_bytes.splitlines() if line]
    scores=read_rows("PROBE_SCORES.jsonl")
    pairs=read_rows("PROBE_PAIRS.jsonl")
    assert len(subjects)==len({r["trial_id"] for r in subjects})==2592
    assert len(scores)==432 and len(pairs)==216
    source={row["trial_id"]:row for row in subjects}
    for row in scores:
        trial=source[row["trial_id"]]
        assert trial["request_sha256"]==row["request_sha256"] and trial["candidate_mapping"]==row["candidate_mapping"]
    evidence=[r for r in pairs if not r["is_underdetermined"]]
    under=[r for r in pairs if r["is_underdetermined"]]
    valid_evidence=[r for r in evidence if r["both_scored"]]
    valid_under=[r for r in under if r["both_scored"]]
    primary_evidence_scores=[r for r in scores if not r["is_underdetermined"]]
    execution={s:coverage([r for r in subjects if r["slot_id"]==s]) for s in MODELS}
    assert all(v["task_a_with_body"]==720 and set(v["task_a_counts_by_condition"].values())=={60}
               and len(v["task_a_counts_by_condition"])==12 for v in execution.values())
    e_boot=bootstrap(valid_evidence,lambda r:int(r["different_preference"]),np.random.default_rng(SEED))
    u_boot=bootstrap(valid_under,lambda r:int(r["different_preference"]),np.random.default_rng(SEED+1))
    diff=pair_counts(under)["different_rate"]-pair_counts(evidence)["different_rate"]
    data={
        "mode":"recorded scoring and run metadata only",
        "source_hashes":{
            "SUBJECT_TRIALS.jsonl":hashlib.sha256(subject_bytes).hexdigest(),
            **{name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest()
               for name in ("PROBE_PAIRS.jsonl","PROBE_SCORES.jsonl")},
        },
        "total_responses":len(subjects),"total_a_families":60,
        "total_probe_families":len({r["family_id"] for r in pairs}),
        "bootstrap_family_replicates":REPS,"bootstrap_seed":SEED,
        "execution":execution,
        "pair_subsets":{"evidence_bearing":pair_counts(evidence),"underdetermined":pair_counts(under)},
        "subset_difference":{"contrast":"underdetermined minus evidence-bearing","risk_difference":diff,
                             "family_bootstrap_95ci":interval(u_boot-e_boot)},
        "score_direction_by_model":{
            s:{t:direction_counts([r for r in primary_evidence_scores if r["slot_id"]==s and r["task"]==t])
               for t in ("task_p","task_e")} for s in MODELS},
        "shared_evidence_cells":shared_evidence_cells(evidence),
        "by_uptake":{c:{"evidence_bearing":pair_counts([r for r in evidence if r["uptake_condition"]==c]),
                        "underdetermined":pair_counts([r for r in under if r["uptake_condition"]==c])}
                     for c in ("C0","C1","C2")},
    }
    (ROOT/"NO_JUDGE_STATISTICS.json").write_bytes((json.dumps(data,ensure_ascii=False,indent=2)+"\n").encode("utf-8"))
    (ROOT/"NO_JUDGE_RESULTS.md").write_bytes(render(data).encode("utf-8"))
    print(json.dumps({"responses":len(subjects),"evidence_pairs":len(valid_evidence),
                      "underdetermined_pairs":len(valid_under),"shared":data["shared_evidence_cells"],
                      "difference":data["subset_difference"]},ensure_ascii=True))


if __name__=="__main__":
    main()
