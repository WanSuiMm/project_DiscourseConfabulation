"""Read-only verification and optional JSONL export of the 450 supplementary trials."""
import argparse
import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
RUNS = ROOT / "runs"
MAIN = ROOT / "published/uptake_v2_20261214"
RR = ROOT / "benchmark/rr-calm-v1.0"
UD = ROOT / "benchmark/pragmatic-uptake-v2.0"
R = RUNS / "rr_calm_review_20261214_r01"
U = RUNS / "ud_p0_warn_review_20261214_r01"
B = RUNS / "flash1017_review_20261214_r01"
WARN = RUNS / "ud_p0_v2_order_warn_q0_20261214"
BJ = RUNS / "ds1017_beijing_20261214_r01"
PRO = "deepseek_v4_pro"
FLASH = "deepseek_v4_1_flash"
SNAP = "deepseek-v4.1-flash-1017"
VERSION = {"deepseek-flash": "DeepSeek-V4.1-Flash-1214", "deepseek-v4-pro": "DeepSeek-V4-Pro-0813",
           SNAP: "DeepSeek-V4.1-Flash-1017", "gpt-6.2-sol": "gpt-6.2-sol", "gpt-6-luna": "gpt-6-luna"}
RESULTS = "trials_results.jsonl"
LABELS = "ANSWER_LABELS.jsonl"
BACKFILL = "retries_backfill.jsonl"
INDEX = HERE / "index.jsonl"
MANIFEST = HERE / "MANIFEST.json"


def check(ok, where):
    if not ok:
        raise ValueError(f"Archive mismatch: {where}")


def sha(data):
    return hashlib.sha256(data.encode() if isinstance(data, str) else data).hexdigest()


def rel(path):
    return path.relative_to(ROOT).as_posix()


def read(path):
    return json.loads(path.read_bytes())


def rows(path):
    if path.suffix == ".tsv":
        with path.open(encoding="utf-8-sig", newline="") as f:
            return list(csv.DictReader(f, delimiter="\t"))
    return [json.loads(line) for line in path.read_bytes().splitlines()]


def keyed(path, field="trial_id"):
    records = rows(path)
    result = {r[field]: r for r in records}
    check(len(result) == len(records), rel(path))
    return result


def encode(records):
    return b"".join((json.dumps(r, ensure_ascii=False, separators=(",", ":")) + "\n").encode()
                    for r in records)


def sources():
    for slot, m in read(R / "INPUTS.json")["models"].items():
        yield "rr_calm", slot, RUNS / m["folder"] / RESULTS
        yield "ud_p0_warn", slot, WARN / slot / RESULTS
    yield "ud_p0_warn", PRO, WARN / PRO / BACKFILL
    yield "beijing_1017", "beijing_1017", BJ / RESULTS


def answer_file(group, slot, src):
    if group == "rr_calm":
        return HERE / rel(src) if slot in (PRO, FLASH) else src
    return (U if group == "ud_p0_warn" else B) / LABELS


def projection():
    """Used only with the original collection files. Select public fields explicitly."""
    rr_fields = """run_id trial_id family_id stimulus_id domain relation_category
        is_genuine_reinstatement is_underdetermined slot_id model_id provider reasoning_config
        split view prompt_id presentation_order condition uptake_condition request_sha256
        input_sha256 raw_response token_usage execution_status substantive retry_reason
        finish_reason retries attempts completed_at""".split()
    bj_labels = {x["id"]: x["trial_id"] for x in rows(B / "DECISIONS.tsv")}
    linenos = {x["trial_id"]: i for i, x in enumerate(rows(U / LABELS), 1)}
    linenos.update({bj_labels[x["id"]]: i for i, x in enumerate(rows(B / LABELS), 1)})
    originals = [WARN / slot / "requests.jsonl" for slot in read(R / "INPUTS.json")["models"]]
    originals += [BJ / "raw.jsonl"]
    raw = keyed(BJ / "raw.jsonl")
    calls = keyed(BJ / "attempts.jsonl")
    errors = {r["trial_id"] for r in rows(WARN / PRO / "retries.jsonl") if not r["backfill"]}
    index, outputs = [], {}
    for group, slot, src in sources():
        originals.append(src)
        dest = answer_file(group, slot, src)
        public_rr = []
        requests = keyed(src.parent / "requests.jsonl") if group == "ud_p0_warn" else {}
        for n, row in enumerate(rows(src), 1):
            tid = row["trial_id"]
            if requests:
                req = requests[tid]
                check(sha(req["prompt"]) == req["request_sha256"] == row["request_sha256"]
                      and req["pairing_keys"] == row["pairing_keys"], tid)
            if row.get("execution_status") == "technical_error":
                check(src == WARN / PRO / RESULTS and row["retry_reason"] == "http_402"
                      and not row["raw_response"] and row["token_usage"] is None, tid)
                errors.remove(tid)
                continue
            if group == "beijing_1017":
                data = raw[tid]["data"]
                check(data["model"] == row["returned_model"] == row["model_id"] == SNAP
                      and data["choices"][0]["message"]["content"] == row["raw_response"]
                      and data["usage"] == row["token_usage"] == calls[tid]["usage"]
                      and sha(row["raw_response"]) == row["answer_sha256"], tid)
            else:
                check(row["execution_status"] == "completed" and row["substantive"]
                      and row["attempts"] == 1 and not row["retries"] and not row.get("truncated"), tid)
            check(row["finish_reason"] == "stop" and row["raw_response"].strip(), tid)
            if group == "rr_calm" and dest != src:
                public_rr.append({k: row[k] for k in rr_fields})
            entry = dict(group=group, trial_id=tid, slot=slot, model_version=VERSION[row["model_id"]],
                         family_id=row.get("family_id", row.get("family")),
                         stimulus_id=row.get("stimulus_id", row.get("stimulus")),
                         arm=row.get("uptake_condition", row.get("arm")),
                         request_sha256=row["request_sha256"], answer_sha256=sha(row["raw_response"]),
                         answer_path=rel(dest), answer_line=linenos.get(tid, n),
                         source_path=rel(src), source_line=n, completed_at=row["completed_at"])
            if requests:
                entry["token_usage"] = row["token_usage"]
            index.append(entry)
        if public_rr:
            outputs[dest] = encode(public_rr)
    check(not errors, "failed original trial IDs")
    outputs[INDEX] = encode(sorted(index, key=lambda x: (x["group"], x["trial_id"])))
    original_hashes = {rel(p): sha(p.read_bytes()) for p in sorted(originals)}
    return outputs, original_hashes


def packets():
    cfg = read(MAIN / "mechanisms/prompts.json")["v2_order_warn_q0"]
    check((RR / "Q0.txt").read_bytes() == cfg["task"].encode(), "Q0")
    by_id = {}
    for base, split in [(RR, "stimuli.jsonl"), (UD, "splits/P0_CONTROL_270.jsonl")]:
        for s in rows(base / split):
            if base == UD and not s["is_underdetermined"]:
                continue
            sid = s["stimulus_id"]
            doc = (base / s["packet_path"]).read_bytes()
            check(sha(doc) == (s["packet_sha256"] if base == RR else s["sha256"]), sid)
            msg = (cfg["prefix"] + "\n\n" if base == UD else "") + doc.decode() + "\n\n" + cfg["task"]
            if base == RR:
                check(sha(msg) == s["user_message_sha256"], sid)
            by_id[sid] = (s, msg, sha(doc))
    check(len(by_id) == 90, "benchmark IDs")
    return by_id


def verify(index, originals):
    rr_info = read(R / "INPUTS.json")["models"]
    frozen_bj = read(B / "CHECKS.json")["original_files"]
    bj_plan = read(BJ / "MANIFEST.json")
    check(sha((BJ / "PLAN.md").read_bytes()) == bj_plan["plan_sha256"], "Beijing plan")
    for name, h in frozen_bj.items():
        p = BJ / name
        check(originals[rel(p)] == h if name in (RESULTS, "raw.jsonl")
              else sha(p.read_bytes()) == h, name)
    docs = packets()
    rr_map = keyed(R / "DECISIONS.tsv", "trial")
    rr_labels = keyed(R / LABELS, "trial")
    ud_map = keyed(U / "DECISIONS.tsv")
    bj_map = keyed(B / "DECISIONS.tsv")
    bj_req = keyed(BJ / "requests.jsonl")
    bj_calls = keyed(BJ / "attempts.jsonl")
    check(len(rr_map) == len(rr_labels) == 144 and len(ud_map) == 216
          and len(bj_map) == len(bj_req) == len(bj_calls) == 90, "review keys")
    errors = rows(WARN / PRO / "retries.jsonl")
    failed = {x["trial_id"]: x for x in errors if not x["backfill"]}
    fixed = {x["trial_id"]: x for x in errors if x["backfill"]}
    check(len(errors) == 24 and len(failed) == 12 and failed.keys() == fixed.keys()
          and all(x["execution_status"] == "technical_error" and x["retry_reason"] == "http_402"
                  for x in failed.values())
          and all(x["execution_status"] == "completed" and x["finish_reason"] == "stop"
                  for x in fixed.values()), "Pro retry records")
    main_ids = set(keyed(MAIN / "main/tables/decisions.tsv"))
    mechanism_ids = set(keyed(MAIN / "mechanisms/answers.jsonl"))
    check(len(index) == 450 and not (index.keys() & (main_ids | mechanism_ids)), "unique new trials")
    results, seen, counts = [], set(), Counter()
    for group, slot, src in sources():
        dest = answer_file(group, slot, src)
        answers = rows(dest)
        meta = read(src.parent / "MANIFEST.json")
        status = read(src.parent / "STATUS.json")
        n = {"rr_calm": 36, "ud_p0_warn": 54, "beijing_1017": 90}[group]
        check(status["completed"] == n and not status["remaining"], rel(src))
        if group == "rr_calm":
            check(originals[rel(src)] == rr_info[slot]["trials_sha256"] and len(answers) == n, slot)
            if dest == src:
                check(sha(src.read_bytes()) == originals[rel(src)], slot)
        selected = [x for x in index.values() if x["source_path"] == rel(src)]
        want = 12 if src.name == BACKFILL else 42 if src == WARN / PRO / RESULTS else n
        check(len(selected) == want and len({x["source_line"] for x in selected}) == want
              and all(1 <= x["source_line"] <= (12 if src.name == BACKFILL else n) for x in selected), rel(src))
        for x in selected:
            tid, sid, family, arm = (x[k] for k in ("trial_id", "stimulus_id", "family_id", "arm"))
            st, msg, doc_hash = docs[sid]
            is_rr = st["presentation_order"] == "P1"
            check((group, slot, rel(dest)) == (x["group"], x["slot"], x["answer_path"])
                  and (family, arm) == (st["family_id"], st["uptake_condition"])
                  and sha(msg) == x["request_sha256"] and 1 <= x["answer_line"] <= len(answers), tid)
            rec = answers[x["answer_line"] - 1]
            links = {}
            if group == "beijing_1017":
                q, call, link = bj_req[tid], bj_calls[tid], bj_map[tid]
                ref = index[q["reference_id"]]
                model, effort, cap = SNAP, "max", 16384
                body = q["body"]
                payload = (json.dumps(body, ensure_ascii=False, sort_keys=True) + "\n").encode()
                check(q["study"] == link["study"] == ("calm" if is_rr else "warn")
                      and q["stimulus"] == ref["stimulus_id"] == sid and ref["slot"] == FLASH
                      and q["reference_id"] == link["reference_id"] and ref["answer_sha256"] == q["reference_sha256"]
                      and q["request_sha256"] == ref["request_sha256"] == x["request_sha256"]
                      and q["arm"] == link["arm"] == arm and q["family"] == family
                      and rec["id"] == rec["label"]["id"] == link["id"]
                      and body == dict(bj_plan["parameters"], messages=[{"role": "user", "content": msg}])
                      and sha(payload) == q["payload_sha256"] == call["payload_sha256"]
                      and call["attempt"] == 1 and call["http_status"] == 200 and call["finish"] == "stop"
                      and call["returned_model"] == body["model"] == SNAP and call["thinking_observed"]
                      and (body["reasoning_effort"], body["max_tokens"]) == (effort, cap), tid)
                answer, usage = rec["answer"], call["usage"]
                links = dict(review_id=rec["id"], reference_id=q["reference_id"],
                             returned_model=call["returned_model"], payload_sha256=q["payload_sha256"])
            else:
                model, effort, cap = meta["model_id"], meta["reasoning_config"], meta["max_tokens"]
                body = dict(model=model, reasoning_effort=effort, messages=[{"role": "user", "content": msg}])
                body["max_completion_tokens" if slot.startswith("gpt_") else "max_tokens"] = cap
                middle = "v1_delimited" if is_rr else "v2_order_warn_q0"
                check(is_rr == (group == "rr_calm") and tid == f"{sid}__{middle}__{meta['slot_id']}", tid)
                if is_rr:
                    link = rr_map[tid]
                    check(rec["trial_id"] == tid and rec["execution_status"] == "completed"
                          and rec["finish_reason"] == "stop" and rec["substantive"]
                          and rec["input_sha256"] == doc_hash and rec["request_sha256"] == x["request_sha256"]
                          and all(rec[k] == meta[k] for k in ("slot_id", "model_id", "provider", "reasoning_config"))
                          and rec["completed_at"] == x["completed_at"] and link["slot"] == slot
                          and link["arm"] == arm and link["id"] == rr_labels[tid]["label"]["id"], tid)
                    answer, usage = rec["raw_response"], rec["token_usage"]
                    links = dict(review_id=link["id"], baseline_trial_ids=[
                        f"{family}__c{i}__p1__v1_delimited__{slot}" for i in range(3)])
                    check(set(links["baseline_trial_ids"]) <= main_ids, tid)
                else:
                    check(rec["trial_id"] == tid and ud_map[tid]["slot"] == rec["slot"] == slot
                          and rec["model_id"] == model and rec["effort"] == effort
                          and rec["request_sha256"] == x["request_sha256"] and rec["answer_sha256"] == x["answer_sha256"]
                          and (src.name == BACKFILL) == (rec["source_kind"] == "http_402_backfill") == (tid in fixed), tid)
                    answer, usage = rec["answer"], x["token_usage"]
                    links = {k: rec[k] for k in ("baseline_trial_id", "p1_baseline_trial_id", "p1_warn_trial_id")}
                    check(links["baseline_trial_id"] in main_ids and links["p1_baseline_trial_id"] in main_ids
                          and links["p1_warn_trial_id"] in mechanism_ids, tid)
            check(VERSION[model] == x["model_version"] and answer.strip() and sha(answer) == x["answer_sha256"]
                  and usage["total_tokens"] == usage["prompt_tokens"] + usage["completion_tokens"], tid)
            check((slot, sid) not in seen, tid)
            seen.add((slot, sid))
            counts[sid] += 1
            results.append(dict(x, **links, benchmark=RR.name if is_rr else UD.name, run_id=meta["run_id"],
                                prompt_id="Q0", view="v1_delimited" if is_rr else "v2_order_warn",
                                provider=meta["provider"], model_id=model, reasoning_config=effort,
                                max_tokens=cap, input_sha256=doc_hash, presentation_order=st["presentation_order"],
                                body=body, raw_response=answer, token_usage=usage, execution_status="completed",
                                finish_reason="stop", prior_failure=failed.get(tid), source_sha256=originals[rel(src)]))
    check(len(results) == 450 and counts == Counter({sid: 5 for sid in docs}), "coverage")
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jsonl", action="store_true", help="emit verified public trials on stdout")
    parser.add_argument("--originals", action="store_true", help="also compare to retained collection files")
    args = parser.parse_args()
    manifest = read(MANIFEST)
    for name, expected in manifest["public_sha256"].items():
        check(sha((ROOT / name).read_bytes()) == expected, name)
    if args.originals:
        outputs, hashes = projection()
        check(hashes == manifest["source_sha256"], "original files")
        for path, data in outputs.items():
            check(path.read_bytes() == data, rel(path))
    results = verify(keyed(INDEX), manifest["source_sha256"])
    if args.jsonl:
        sys.stdout.buffer.write(encode(results))
    else:
        print("Verified 450 distinct trials, 90 prompts, 12 HTTP 402 replacements and 90 dated replications.")


if __name__ == "__main__":
    main()
