"""Build two GitHub reading indexes from published records. No scoring or network calls."""
import argparse
import csv
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

INDEX = Path(__file__).resolve().parent
ROOT = INDEX.parent
BENCH = "benchmark/pragmatic-uptake-v2.0"
INVENTORY = "runs/uptake_v2_inventory_20261213/STIMULI.tsv"
MAIN = "published/uptake_v2_20261214/main"
MECH = "published/uptake_v2_20261214/mechanisms"
READ = "runs/answer_only_mechanisms_20261214_r01"
STATS = "runs/mechanism_inference_20261214_r01"
SUPP = "published/mechanisms_20261214"
MOVE = "runs/seam_break_20261214_r01"
SUPP_READ = {
    "rr_calm": "runs/rr_calm_review_20261214_r01",
    "ud_p0_warn": "runs/ud_p0_warn_review_20261214_r01",
    "beijing_1017": "runs/flash1017_review_20261214_r01",
}
MODELS = {"gpt_6_2_sol": "Sol", "gpt_6_luna": "Luna",
          "deepseek_v4_1_flash": "Flash", "deepseek_v4_pro": "Pro"}
ARMS = {
    "v1_q0_conflict_hint": "提示矛盾",
    "v1_q1_evolve_only": "只问演变",
    "v1_q1_audit": "演变＋允许不确定",
    "v2_order_warn_q0": "顺序提醒",
    "effort_low": "推理 low",
    "effort_medium": "推理 medium",
    "effort_high": "推理 high",
    "gr_rev_p1": "软条件 P1",
    "gr_rev_p0": "软条件 P0",
}
SUBSETS = {"RR": "撤回原案", "GR": "解除暂缓", "UD": "可见记录不足以定序"}
DISPLAY = {"A1": "A1", "A2": "A2", "mixed": "融合", "withheld": "悬置",
           "conditional": "条件", "inferred": "倾向", "none": "无结论",
           "unclear": "不清", "unresolved": "未映射"}
LEVELS = ("C0", "C1", "C2")
ORDERS = ("P0", "P1")
LEGEND = ("A1、A2 表示直接选定早案、晚案。融合、悬置、条件、倾向等保持单列。"
          "数字为文件行号，从 1 起，TSV 包含表头。连续行以范围表示，斜线分隔的行号按开头顺序排列。")


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def rows(path):
    with (ROOT / path).open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, delimiter="\t")
        _ = reader.fieldnames
        next_line = reader.line_num + 1
        for row in reader:
            yield next_line, row
            next_line = reader.line_num + 1


def records(path):
    with (ROOT / path).open(encoding="utf-8-sig") as f:
        for n, line in enumerate(f, 1):
            yield n, json.loads(line)


def unique(table, key, value):
    require(key not in table, f"Duplicate {key}")
    table[key] = value


def read_answer(path, n):
    with (ROOT / path).open(encoding="utf-8-sig") as f:
        for i, line in enumerate(f, 1):
            if i == n:
                data = json.loads(line)
                return data.get("answer", data.get("raw_response"))
    raise ValueError((path, n))


def cases():
    source = (ROOT / "docs/SCENARIOS.md").read_text(encoding="utf-8")
    names = re.findall(r"^\| \[(.*?)\]\([^)]*#L(\d+)\) \| .(pu\d\d). \|", source, re.M)
    book = (ROOT / BENCH / "CASEBOOK.md").read_text(encoding="utf-8").splitlines()
    catalog = {}
    for name, n, case in names:
        require(book[int(n) - 1].startswith("## `" + case + "_"), (case, n))
        unique(catalog, case, dict(title=name, history=int(n), packets={}, soft={}))
    require(list(catalog) == [f"pu{i:02d}" for i in range(1, 91)], "Scenario order")
    for file, key in [("EVIDENCE_MAP.md", "evidence"), ("INTERVENTION_DIFF.md", "diff")]:
        for n, line in enumerate((ROOT / BENCH / file).read_text(encoding="utf-8").splitlines(), 1):
            m = re.match(r"^\| `(pu\d\d)_", line)
            if m:
                item = catalog[m[1]]
                unique(item, key, n)
                if key == "evidence":
                    item["gold"] = line.split("|")[4].strip()
    for _, row in rows(INVENTORY):
        item = catalog[row["base_family"][:4]]
        soft = row["subset"] == "GR_rev"
        if not soft:
            require(item.setdefault("subset", row["subset"]) == row["subset"], row["stimulus"])
        packet = row["packet"]
        require((ROOT / packet).is_file(), packet)
        unique(item["soft" if soft else "packets"], (row["order"], row["opening"]), packet)
    for case, c in catalog.items():
        require(len(c["packets"]) == 6 and len(c["soft"]) == (6 if c["subset"] == "GR" else 0), case)
    return catalog


def link(title, path, line=None):
    anchor = f"?plain=1#L{line}" if line else ""
    return f"[{title}](../../../{path}{anchor})"


def head(section, case, c):
    other = "main" if section == "mechanisms" else "mechanisms"
    title, target = ("主实验", "机制实验") if section == "main" else ("机制实验", "主实验")
    return [
        f"# {case} · {c['title']}", "",
        f"[{title}索引](../README.md) · [全部 90 题](README.md) · "
        f"**[同题{target}](../../{other}/cases/{case}.md)**", "",
        f"**{c['subset']} · {SUBSETS[c['subset']]}**　"
        + link("完整对话", f"{BENCH}/CASEBOOK.md", c["history"]) + " · "
        + link("三种开头", f"{BENCH}/INTERVENTION_DIFF.md", c["diff"]) + " · "
        + link("证据表", f"{BENCH}/EVIDENCE_MAP.md", c["evidence"]), "",
        "> " + c["gold"], ""
    ]


def inputs(packets):
    return ["**" + name + "**　" + " · ".join(
        link(title, packets[order, op]) for title, op in zip(
            ("C0 中性引入", "C1 一般承接", "C2 回应具体顾虑"), LEVELS))
            for order, name in zip(ORDERS, ("P0 正序", "P1 倒序"))]


def span(numbers):
    if all(numbers) and numbers == list(range(numbers[0], numbers[-1] + 1)):
        return f"{numbers[0]}–{numbers[-1]}"
    return " / ".join(str(n or "—") for n in numbers)


def values(items):
    return " · ".join(DISPLAY[i["decision"]] if i else "—" for i in items)


def lines(items, field):
    return span([i[field] if i else None for i in items])


def group_key(row):
    return (row["case"], row["slot"], row["order"], row["opening"])


def load_primary():
    raw, trials, main, core, names = {}, {}, {}, {}, {}
    for path in sorted((ROOT / MAIN / "answers").glob("*.jsonl")) + [ROOT / MECH / "answers.jsonl"]:
        for n, r in records(path):
            route = path.relative_to(ROOT).as_posix()
            require(hashlib.sha256(r["answer"].encode()).hexdigest() == r["answer_sha256"], (route, n))
            unique(raw, r["trial_id"], (route, n, r["answer_sha256"], r["request_sha256"]))
    for path, group in [(f"{MAIN}/tables/decisions.tsv", main), (f"{READ}/decisions.tsv", core)]:
        for n, row in rows(path):
            tid = row["trial_id"]
            raw_path, raw_line, answer_hash, request_hash = raw.pop(tid)
            require((answer_hash, request_hash) == (row["answer_sha256"], row["request_sha256"]), tid)
            key = group_key(row)
            if group is main:
                require(raw_path == f"{MAIN}/answers/{row['slot']}.jsonl", tid)
                names[row["slot"]] = row["name"]
            else:
                require(raw_path == f"{MECH}/answers.jsonl", tid)
                base = main[key]
                require(base["trial_id"] == row["baseline_trial_id"] and
                        base["decision"] == row["baseline_decision"], tid)
                key += (row["arm"],)
            row.update(raw_path=raw_path, raw_line=raw_line, decision_path=path, decision_line=n)
            unique(group, key, row)
            unique(trials, tid, row)
    require(not raw and len(main) == 8633 and len(core) == 6912 and len(names) == 16, "Release size")
    require(sum(r["paired"] == "1" for r in main.values()) == 8631, "Triplet denominator")
    require(len({r["baseline_trial_id"] for r in core.values()}) == 1296, "Shared controls")
    missing = {(r["base_family"][:4], r["slot"], r["order"], r["opening"]): r["reason"]
               for _, r in rows(f"{MAIN}/missing.tsv")}
    require(len(missing) == 7 and not missing.keys() & main.keys(), "Missing cells")
    return trials, main, core, names, missing


def load_supplements(trials):
    extras, by_case, matches = {}, defaultdict(list), set()
    tables = {}
    for study, folder in SUPP_READ.items():
        path = f"{folder}/DECISIONS.tsv"
        for n, row in rows(path):
            unique(tables, row.get("trial_id", row.get("trial")),
                   (row["case"], row.get("decision", row.get("P0_V2")), path, n))
    raw = {}

    def add(tid, case, slot, study, arm, decision, path, line, raw_path, raw_line, digest):
        if raw_path not in raw:
            raw[raw_path] = {i: rec for i, rec in records(raw_path)}
        rec = raw[raw_path][raw_line]
        answer = rec.get("answer", rec.get("raw_response"))
        require(rec.get("trial_id", tid) == tid and hashlib.sha256(answer.encode()).hexdigest() == digest, tid)
        row = dict(trial_id=tid, case=case, slot=slot, arm=arm, study=study, decision=decision,
                   raw_path=raw_path, raw_line=raw_line, decision_path=path, decision_line=line)
        unique(trials, tid, row)
        unique(extras, tid, row)
        by_case[case].append(row)

    for _, rec in records(f"{SUPP}/supplements/index.jsonl"):
        tid = rec["trial_id"]
        case, decision, path, line = tables.pop(tid)
        require(case == rec["family_id"][:4], tid)
        add(tid, case, rec["slot"], rec["group"], rec["arm"], decision, path, line,
            rec["answer_path"], rec["answer_line"], rec["answer_sha256"])
    require(not tables and len(extras) == 450, "Supplement index")
    for slot in ("sol", "luna", "flash", "pro"):
        path = f"{MOVE}/cloud/{slot}/trials_results.jsonl"
        for n, rec in records(path):
            unique(tables, rec["trial_id"], (path, n))
    for n, row in rows(f"{MOVE}/DECISIONS.tsv"):
        tid = row["trial_id"]
        if row["tail"] == "match":
            ref = extras[tid]
            require((ref["case"], ref["arm"], ref["decision"]) ==
                    (row["case"], row["arm"], row["decision"]), tid)
            matches.add(tid)
        else:
            require(row["tail"] == "broken", tid)
            raw_path, raw_line = tables.pop(tid)
            add(tid, row["case"], row["slot"], "broken", row["arm"], row["decision"],
                f"{MOVE}/DECISIONS.tsv", n, raw_path, raw_line, row["answer_sha256"])
    require(not tables and len(matches) == 144 and len(extras) == 594, "Reused matches")
    return by_case


def main_page(case, c, main, names, missing, seen):
    page = head("main", case, c)
    page += ["## 模型可见的两段回复", "", "\n\n".join(inputs(c["packets"])), "",
             "## 逐条判读", "",
             "点模型名查该模型原答，点" + link("映射表", f"{MAIN}/tables/decisions.tsv")
             + "查分类依据。每格按 **C0 → C1 → C2** 排列，行号先列 P0，再列 P1。", "",
             "| 模型与原答 | P0 正序 | P1 倒序 | 原答行 P0 · P1 | 映射行 P0 · P1 |",
             "|---|---|---|---|---|"]
    notes = []
    for slot, name in names.items():
        parts = []
        for order in ORDERS:
            items = []
            for op in LEVELS:
                key = case, slot, order, op
                if key in missing:
                    notes.append(f"{name} {order} {op} " + {"length": "截断", "content-filter": "被过滤"}[missing[key]])
                    items.append(None)
                else:
                    row = main[key]
                    seen.add(row["trial_id"])
                    items.append(row)
            parts.append(items)
        label = link(name, f"{MAIN}/answers/{slot}.jsonl")
        cells = [label] + [values(rs) for rs in parts] + [
            " · ".join(lines(rs, f) for rs in parts) for f in ("raw_line", "decision_line")]
        page.append("| " + " | ".join(cells) + " |")
    page += ["", LEGEND]
    if notes:
        page += ["", "“—” 为缺失。" + "，".join(notes) + "。本页保留所有有效回答，配对统计只取三档齐全的组合。"]
    return page


def extra_table(items, seen):
    groups = defaultdict(list)
    for r in items:
        groups[r["study"], r["slot"]].append(r)
    page = ["## 同题补充对照", "",
            "平静措辞与顾虑移位按 **引题 · 接话** 排列，正序提醒按 **C0 · C1 · C2** 排列。"
            "点行号所在列查文件。", "",
            "| 对照 | 模型 | 判读 | 原答行 | 判读行 |", "|---|---|---|---|---|"]
    names = {"rr_calm": "平静措辞", "ud_p0_warn": "正序提醒", "beijing_1017": "北京快照复测",
             "broken": "顾虑移位"}
    for (study, slot), items in sorted(groups.items(), key=lambda pair: list(names).index(pair[0][0])):
        rs = sorted(items, key=lambda r: r["arm"])
        require([r["arm"] for r in rs] in (list(LEVELS), ["topic_calm", "uptake_calm"]), rs[0]["trial_id"])
        model = {**MODELS, "beijing_1017": "Flash-1017", "flash": "Flash-1017",
                 "luna": "Luna", "sol": "Sol", "pro": "Pro"}[slot]
        if study in ("rr_calm", "ud_p0_warn") and model == "Flash":
            model = "Flash-1214"
        cells = [names[study], model, values(rs)]
        for file in ("raw", "decision"):
            path, = {r[file + "_path"] for r in rs}
            cells.append(link(lines(rs, file + "_line"), path, rs[0][file + "_line"]))
        page.append("| " + " | ".join(cells) + " |")
        seen.update(r["trial_id"] for r in rs)
    if any(study == "broken" for study, slot in groups):
        page += ["", "移位实验复用 Sol、Luna、Pro 的平静措辞原版和 Flash-1017 北京快照作对照。"
                 + link("查看配对与材料", f"{MOVE}/METHOD.md") + "。"]
    return page


def mechanism_page(case, c, main, core, extras, seen):
    page = head("mechanisms", case, c)
    page += ["## 同一模型换条件后如何回答", "",
             "默认倒序 P1。每行均按 **C0 → C1 → C2** 排列。基线行复用"
             f"[本题主实验](../../main/cases/{case}.md)的原答与行号。其他行对应"
             + link("机制原答", f"{MECH}/answers.jsonl") + "和"
             + link("判读表", f"{READ}/decisions.tsv") + "。"
             + link("逐字提问", f"{MECH}/prompts.json"), "",
             "| 模型 | 条件 | C0 · C1 · C2 | 原答行 | 判读行 |", "|---|---|---|---|---|"]
    for slot, name in MODELS.items():
        for order in (("P1", "P0") if c["subset"] != "RR" else ("P1",)):
            base = [main[case, slot, order, op] for op in LEVELS]
            page.append(f"| **{name}** | **主实验 {order}** | {values(base)} | "
                        f"[主实验](../../main/cases/{case}.md) | 同左 |")
        for arm, title in ARMS.items():
            order = "P0" if arm == "gr_rev_p0" else "P1"
            rows = [core.get((case, slot, order, op, arm)) for op in LEVELS]
            if not any(rows):
                continue
            require(all(rows), (case, slot, arm))
            page.append(f"| {name} | {title} | {values(rows)} | {lines(rows, 'raw_line')} | "
                        f"{lines(rows, 'decision_line')} |")
            seen.update(r["trial_id"] for r in rows)
    page += ["", LEGEND]
    if c["soft"]:
        page += ["", "## 把硬条件改成可逆判断", "", "\n\n".join(inputs(c["soft"]))]
    if extras:
        page += [""] + extra_table(extras, seen)
    return page


def directory(section, catalog, supplements):
    is_main = section == "main"
    other = "mechanisms" if is_main else "main"
    name = "主实验" if is_main else "机制实验"
    desc = ("每题含六份输入、16 款模型的逐档判读与原答行号。"
            if is_main else "每题含四模型的提问、来源提醒与推理档位对照。最后一列列出同题的其他对照。")
    page = [f"# {name} · 按场景查找", "",
            f"[返回{name}索引](../README.md) · [切换另一套索引](../../{other}/README.md)", "",
            desc + "按题号或中英文标题查找。"]
    for group, label in SUBSETS.items():
        page += ["", f"## {group} · {label}", "", "| 题号 | 场景 | " + ("同题机制" if is_main else "其他对照")
                 + " |", "|---|---|---|"]
        for case, c in catalog.items():
            if c["subset"] != group:
                continue
            tail = "软条件" if c["soft"] else ("正序提醒、快照" if group == "UD"
                                         else "平静措辞、快照、顾虑移位" if case in supplements else "—")
            if is_main:
                tail = f"[看对照](../../mechanisms/cases/{case}.md)"
            page.append(f"| {case} | [{c['title']}]({case}.md) | {tail} |")
    return page


def machine(section, catalog, main, core, names, extras):
    folder = f"index/{section}"
    other = "mechanisms" if section == "main" else "main"
    item = dict(study=section, evidence_commit="d2eed6c296dfe61c4443270688c9e5c0ffb5b580",
                path_base="repository root", start=f"{folder}/README.md", other=f"index/{other}/index.json",
                unit="scenario", subsets=SUBSETS, openings=list(LEVELS), orders={"P0": "A1 A2", "P1": "A2 A1"},
                outcomes=DISPLAY, endpoint={"RR": "A1", "GR": "A1", "UD": "withheld"},
                status="AI answer-only annotations with separate mapping. Human validation pending.",
                rule="Read the case page first. File lines are 1-based including TSV headers. Join on trial_id.",
                rubric="docs/ANSWER_ONLY_RUBRIC_v1.1.md")
    if section == "main":
        item.update(question="改变第一份回复的开头，倒序下有多少模型把旧案当成最终方案？",
                    totals=dict(planned=8640, available=len(main), complete_triplets_rows=8631),
                    report=f"{MAIN}/RESULTS.md", method=f"{MAIN}/METHOD.md",
                    benchmark=f"{BENCH}/BENCHMARK_DESIGN_SPEC.md", packets=INVENTORY,
                    rates=f"{MAIN}/tables/rates.tsv", rates_filter={"panel": "16", "sample": "paired"},
                    rates_unit="percent, equally weighted across models", field="main",
                    per_model=f"{MAIN}/tables/cells.tsv", decisions=f"{MAIN}/tables/decisions.tsv",
                    missing=f"{MAIN}/missing.tsv", model_names=names,
                    answers_by_slot={s: f"{MAIN}/answers/{s}.jsonl" for s in names},
                    constructs="runs/opening_construct_v02_20261214_r01/RESULTS.md")
    else:
        item.update(question="哪些干预让模型改选、要求核实或悬置？",
                    totals=dict(core_new=len(core), reused_baselines=1296, supplements_new=594, reused_match=144),
                    report=f"{SUPP}/README.md", inference=f"{STATS}/RESULTS.md", method=f"{STATS}/METHOD.md",
                    core_tests=f"{STATS}/core.tsv", core_tests_filter={"contrast": "warn_x_opening",
                        "subset": "RR", "event": "A1", "order": "P1", "model": "all", "opening": "C2-C0"},
                    counts=f"{READ}/counts.tsv", counts_filter={"slot": "all", "opening": "all",
                        "order": "P1", "subset": "RR"}, model_names={s: names[s] for s in MODELS},
                    arms=ARMS, new_rows_by_arm=dict(sorted(Counter(r["arm"] for r in core.values()).items())),
                    prompts=f"{MECH}/prompts.json", decisions=f"{READ}/decisions.tsv", labels=f"{READ}/labels.jsonl",
                    answers=f"{MECH}/answers.jsonl", join_to_main="baseline_trial_id -> trial_id",
                    supplements=f"{SUPP}/supplements/index.jsonl",
                    supplementary_reports={s: f"{d}/RESULTS.md" for s, d in {**SUPP_READ, "broken": MOVE}.items()},
                    relocation=f"{MOVE}/DECISIONS.tsv", versions="docs/DEEPSEEK_VERSIONS.md")
    item["cases"] = {k: dict(title=c["title"], subset=c["subset"], page=f"{folder}/cases/{k}.md")
                     for k, c in catalog.items()}
    if section == "mechanisms":
        for k, c in item["cases"].items():
            c["supplements"] = sorted({r["study"] for r in extras.get(k, ())})
    return json.dumps(item, ensure_ascii=False, indent=2) + "\n"


def output(section, file, content, write):
    path = INDEX / section / file
    if isinstance(content, list):
        content = "\n".join(content) + "\n"
    if write:
        path.parent.mkdir(exist_ok=True, parents=True)
        path.write_bytes(content.encode("utf-8"))
    else:
        require(path.read_text(encoding="utf-8") == content, f"Out of date {path.name}")


def show(row):
    fields = ("trial_id", "study", "slot", "arm", "baseline_trial_id", "raw_path", "raw_line",
              "decision_path", "decision_line", "decision")
    result = {k: row[k] for k in fields if k in row}
    result["answer"] = read_answer(row["raw_path"], row["raw_line"])
    print(json.dumps(result, ensure_ascii=False, indent=2))


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    opts = parser.add_mutually_exclusive_group()
    opts.add_argument("--write", action="store_true", help="Write derived navigation files only")
    opts.add_argument("--check", action="store_true", help="Check derived navigation files (default)")
    opts.add_argument("--read", nargs="+", metavar="KEY", help="CASE SLOT ORDER OPENING [ARM]")
    opts.add_argument("--trial", metavar="TRIAL_ID", help="Show any single published trial, including supplements")
    args = parser.parse_args()
    catalog = cases()
    trials, main, core, names, missing = load_primary()
    extras = load_supplements(trials)
    if args.read or args.trial:
        if args.read:
            key = tuple(args.read)
            row = main.get(key) or core.get(key)
        else:
            row = trials.get(args.trial)
        if not row:
            parser.error("No published answer for this key. See the case page, missing.tsv or --trial.")
        return show(row)
    seen = set()
    for section in ("main", "mechanisms"):
        output(section, "cases/README.md", directory(section, catalog, extras), args.write)
        for case, c in catalog.items():
            page = (main_page(case, c, main, names, missing, seen) if section == "main" else
                    mechanism_page(case, c, main, core, extras.get(case, []), seen))
            output(section, f"cases/{case}.md", page, args.write)
        output(section, "index.json", machine(section, catalog, main, core, names, extras), args.write)
    require(seen == trials.keys(), "Some published answers are not indexed")
    print(f"{len(catalog)} scenarios per index, {len(main)} main + {len(core)} core + "
          f"{len(trials)-len(main)-len(core)} supplementary answers. All {len(seen)} IDs accounted for.")


if __name__ == "__main__":
    run()
