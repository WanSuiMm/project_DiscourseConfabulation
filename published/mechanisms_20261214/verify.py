"""Verify public trial identity, text integrity and baseline reuse. No API or scoring."""
import csv
import hashlib
import importlib.util
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OLD = ROOT / "published/uptake_v2_20261214"
RUNS = ROOT / "runs"
M = RUNS / "answer_only_mechanisms_20261214_r01"
S = RUNS / "seam_break_20261214_r01"
O = RUNS / "opening_construct_v02_20261214_r01"
SUP = HERE / "supplements"


def check(value, message):
    if not value:
        raise ValueError(message)


def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def read(path):
    return json.loads(path.read_bytes())


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        if path.suffix == ".tsv":
            yield from csv.DictReader(f, delimiter="\t")
        else:
            for line in f:
                yield json.loads(line)


def indexed(records, expected, key="trial_id"):
    result = {}
    for row in records:
        ident = row[key]
        check(ident and ident not in result, f"Missing or duplicate {key}: {ident}")
        result[ident] = row
    check(len(result) == expected, f"Expected {expected}, found {len(result)}")
    return result


def hashes(base, entries):
    for relative, meta in entries.items():
        path = (base / relative).resolve()
        check(path.is_relative_to(ROOT), relative)
        data = path.read_bytes()
        if isinstance(meta, dict):
            check(len(data) == meta["bytes"], relative)
            meta = meta["sha256"]
        check(hashlib.sha256(data).hexdigest() == meta, relative)


def same_text(a, b):
    for k in ("trial_id", "request_sha256", "answer_sha256"):
        check(a[k] == b[k], (k, a["trial_id"]))


def check_quotes(text, label, row):
    for field in ("mode", "revision_kind", "combined", "verify", "conflict"):
        value = label[field]
        if isinstance(value, bool):
            value = str(int(value))
        check(value == row[field], (row["trial_id"], field))
    for quote in label["quotes"] + [label["revision"], label["interaction_quote"]]:
        check(not quote or quote in text, (row["trial_id"], "quote"))


def answers(files, decisions, n):
    result = indexed(rows(decisions), n)
    seen = set()
    for path in files:
        for item in rows(path):
            key = item["trial_id"]
            check(key not in seen and digest(item["answer"]) == item["answer_sha256"], key)
            same_text(item, result[key])
            seen.add(key)
    check(seen == set(result), decisions)
    return result


def original():
    hashes(ROOT, read(OLD / "MANIFEST.json")["sha256"])
    base = answers(sorted((OLD / "main/answers").glob("*.jsonl")),
                   OLD / "main/tables/decisions.tsv", 8633)
    follow = answers([OLD / "mechanisms/answers.jsonl"], M / "decisions.tsv", 6912)
    labels = indexed(rows(M / "labels.jsonl"), 6912)
    linked = set()
    for key, row in follow.items():
        same_text(row, labels[key])
        ref = row["baseline_trial_id"]
        check(row["baseline_decision"] == base[ref]["decision"], key)
        linked.add(ref)
    check(len(linked) == 1296, "Shared baselines")
    for item in rows(OLD / "mechanisms/answers.jsonl"):
        key = item["trial_id"]
        check_quotes(item["answer"], labels[key]["annotation"], follow[key])
        ref = item["baseline_trial_id"]
        check(follow[item["trial_id"]]["baseline_trial_id"] == ref, ref)
        for field in ("answer_sha256", "request_sha256"):
            check(item["baseline_" + field] == base[ref][field], ref)
    check(not base.keys() & follow.keys(), "Conflicting trial IDs")
    return set(base) | set(follow)


def openings():
    audit = read(O / "summary/AUDIT.json")
    hashes(O / "summary", audit["files"])
    hashes(O, {"B2_REVIEW_ADDENDUM.md": audit["addendum_sha256"]})
    hashes(ROOT, {"docs/OPENING_CONSTRUCT_RUBRIC_v0.2.md": audit["rubric"],
                  "benchmark/pragmatic-uptake-v2.0/episodes.jsonl": audit["source"]})
    check(len(audit["packs"]) == 9, "Opening receipts")
    for name, pack in audit["packs"].items():
        hashes(O / name, {"RECEIPT.json": pack["receipt"]})
    data = list(rows(O / "summary/OPENINGS.jsonl"))
    check(len(data) == len({(x["family"], x["condition"]) for x in data}) == 270, "Openings")
    check(sum(bool(x[k]) for x in data for k in "ABC") == 810, "Three views")
    for file, n in (("pragmatic-uptake-v2.0/episodes", 90), ("pragmatic-uptake-v2.0/stimuli", 540),
                    ("gr-reversibility-ablation-v1.0/episodes", 18), ("rr-calm-v1.0/pairs", 18),
                    ("rr-calm-v1.0/stimuli", 36)):
        check(sum(1 for _ in rows(ROOT / "benchmark" / (file + ".jsonl"))) == n, file)


def supplementary_answers():
    manifest = read(SUP / "MANIFEST.json")
    hashes(ROOT, manifest["public_sha256"])
    spec = importlib.util.spec_from_file_location("public_supplements", SUP / "verify.py")
    reader = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(reader)
    return indexed(reader.verify(reader.keyed(reader.INDEX), manifest["source_sha256"]), 450)


def location(supplement):
    frozen = read(S / "FROZEN.json")
    hashes(ROOT, frozen["source_sha256"])
    hashes(ROOT, read(S / "detail/TRACE.json")["files"])
    for entries in (frozen["files"], read(S / "CHECKS.json")["hashes"]):
        # Original receipts also fingerprint the nonpublic annotation workspaces.
        hashes(S, {f: h for f, h in entries.items() if not f.startswith("private/")})
    requests = indexed(rows(S / "requests.jsonl"), 144)
    baseline = indexed(rows(S / "baseline.tsv"), 144)
    decisions = indexed(rows(S / "DECISIONS.tsv"), 288)
    check(set(decisions) == set(requests) | set(baseline), "Crossed design")
    check(len({r["request_sha256"] for r in requests.values()}) == 36, "Moved inputs")
    original_labels = {x["trial"]: x["label"] for x in rows(
        RUNS / "rr_calm_review_20261214_r01/ANSWER_LABELS.jsonl")}
    bj_path = RUNS / "flash1017_review_20261214_r01"
    bj_labels = indexed(rows(bj_path / "ANSWER_LABELS.jsonl"), 90, "id")
    original_labels.update({x["trial_id"]: bj_labels[x["id"]]["label"]
                            for x in rows(bj_path / "DECISIONS.tsv") if x["study"] == "calm"})
    for key, row in baseline.items():
        check_quotes(supplement[key]["raw_response"], original_labels[key], row)
        same_text(row, supplement[key])
        same_text(row, decisions[key])
        check(decisions[key]["tail"] == "match" and row["decision"] == decisions[key]["decision"], key)
    linked = Counter(supplement[x]["group"] for x in baseline)
    check(linked["rr_calm"] == 108 and sorted(linked.values()) == [36, 108], "Reused controls")
    check(len({(r["case"], r["slot"], r["arm"], r["tail"]) for r in decisions.values()}) == 288,
          "Duplicate cells")
    labels = indexed(rows(S / "LABELS.jsonl"), 144, "id")
    indexed(rows(S / "OPENING_LABELS.jsonl"), 72, "id")
    seen = set()
    attempts = 0
    for slot in ("flash", "pro", "luna", "sol"):
        directory = S / "cloud" / slot
        log = indexed(rows(directory / "attempts.jsonl"), 37 if slot == "pro" else 36, "dispatch_id")
        sent = indexed(rows(directory / "dispatches.jsonl"), len(log), "dispatch_id")
        check(log.keys() == sent.keys(), slot)
        attempts += len(log)
        replies = indexed(rows(directory / "trials_results.jsonl"), 36)
        for k, r in replies.items():
            q = requests[k]
            body = q["body"]
            data = json.dumps(body, ensure_ascii=False, sort_keys=True, allow_nan=False) + "\n"
            check(digest(data) == q["payload_sha256"] == r["payload_sha256"], k)
            check(digest(body["messages"][-1]["content"]) == q["request_sha256"], k)
            check(r["slot"] == slot == q["slot"] and r["finish_reason"] == "stop", k)
            check(log[r["dispatch_id"]]["trial_id"] == k and r["raw_response"].strip(), k)
            check(r["request_sha256"] == q["request_sha256"], k)
            check(digest(r["raw_response"]) == r["answer_sha256"], k)
            same_text(r, decisions[k])
            label = labels[decisions[k]["id"]]
            check_quotes(r["raw_response"], label, decisions[k])
            check(decisions[k]["tail"] == "broken" and label["mode"] == decisions[k]["mode"], k)
            check(k not in seen, k)
            seen.add(k)
    check(seen == set(requests) and attempts == 145, "Collection coverage")
    return seen


def main():
    release = read(HERE / "MANIFEST.json")
    hashes(ROOT, release["files"])
    recorded = original()
    openings()
    supplement = supplementary_answers()
    new = location(supplement)
    total = len(recorded | new | set(supplement))
    check(total == release["trials"]["total"] == 16139, "Trial union")
    print(f"Verified {len(release['files'])} release files and the previous manifest.")
    print("90 scenarios, 270 openings, 810 readings. Matched 1,296 distinct main baselines.")
    print("8,633 main + 6,912 follow-up + 450 supplementary + 144 moved = 16,139 trial IDs.")
    print("Checked label fields and quotes for 6,912 follow-ups and 288 location-test cells.")
    print("The 144 original-position controls were reused. No semantic scoring was run.")


if __name__ == "__main__":
    main()
