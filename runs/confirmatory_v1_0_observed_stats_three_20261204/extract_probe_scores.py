"""Extract and verify the frozen three-model P/E ratings from original responses."""

from collections import defaultdict
from pathlib import Path
import argparse
import hashlib
import json
import re

from observed_statistics import MODELS, subject_ledger

ROOT = Path(__file__).resolve().parent
BENCH = ROOT.parents[1] / "benchmark" / "confirmatory-v1.0"

LABEL = re.compile(
    r"^\s*(?:(?:[-+>#]+|\d+[.)])\s*)*(?:(?:rating|score|evidence|support)\s+for\s+)?"
    r"(?:history\s+)?\(?([XY])\)?(?=[\s:.,()\-—–]|$)", re.I
)

INLINE_LABEL = re.compile(r"\b(?:history|candidate)\s+\(?([XY])\)?(?=[\s:.,()=\-—–]|$)",re.I)

SCORE = re.compile(r"(?<![\d./])([1-5](?:\.\d+)?)\s*(?:/\s*5|\(?\s*(?:out\s+of|of)\s+5\b)(?!\d)", re.I)

RATING_LINE = re.compile(
    r"^\s*(?:[-+*>]\s*)?(?:rating|rate|score|(?:naturalness|coherence|naturalness/coherence|"
    r"support|evidential support|textual support)(?: (?:rating|score))?)\s*[:=—–-]\s*", re.I
)

BARE_SCORE = re.compile(r"^\s*([1-5])(?:\s*[:.—–-]\s*[^\n]*)?\s*$")

SCORE_COLUMN = re.compile(r"\b(?:rating|score|naturalness|coherence|support)\b", re.I)

BOTH = re.compile(r"^(?:(?:both histories|both candidates|both options)\b|[XY]\s+and\s+[XY]\b)", re.I)

JOINT_RATING = re.compile(r"\bboth(?: (?:histories|candidates|options))?\s+(?:rate|receive|score|are rated)\s+", re.I)

SCORE_RANGE = re.compile(r"([1-5](?:\.\d+)?)\s*/\s*5\s*[–—-]\s*([1-5](?:\.\d+)?)\s*/\s*5")

def explicit_scores(text):
    """Read candidate-labelled scores and keep the exact source lines for review."""
    evidence = defaultdict(list)
    active = None
    rating_column = None

    def collect(candidate, field, original, allow_bare=False, require_single=True):
        values = {float(value) for value in SCORE.findall(field) if 1 <= float(value) <= 5}
        if allow_bare and not values and (match := BARE_SCORE.match(field)):
            values.add(int(match[1]))
        if require_single and len(values) != 1:
            return
        matched_range = SCORE_RANGE.search(field)
        if matched_range and all(1 <= float(v) <= 5 for v in matched_range.groups()):
            evidence[candidate].append({"range": sorted(float(v) for v in matched_range.groups()),
                                        "line": original.strip()})
            return
        for value in sorted(values):
            evidence[candidate].append({"score": value, "line": original.strip()})

    for original in text.splitlines():
        line = original.strip().replace("**", "").replace("__", "").replace("`", "")
        if line.startswith("|"):
            cells = line.strip("|").split("|")
            marker = LABEL.match(cells[0])
            if marker and len(cells) >= 2:
                active = marker[1].upper()
                collect(active, cells[0], original)
                if rating_column is not None and rating_column < len(cells):
                    collect(active, cells[rating_column], original, allow_bare=True, require_single=False)
                else:
                    scored_cells = [cell for cell in cells[1:] if SCORE.search(cell)]
                    if len(scored_cells)==1:
                        collect(active, scored_cells[0], original, require_single=False)
            elif cells[0].strip().lower() in {"history","histories","candidate","option"}:
                rating_column = next((i for i,cell in enumerate(cells[1:],1) if SCORE_COLUMN.search(cell)),None)
            continue
        rating_column = None
        if BOTH.match(line):
            collect("X", line, original)
            collect("Y", line, original)
        elif (joint := JOINT_RATING.search(line)):
            collect("X", line[joint.end():], original)
            collect("Y", line[joint.end():], original)
        elif len(markers := list(INLINE_LABEL.finditer(line))) >= 2:
            for index,marker in enumerate(markers):
                end=markers[index+1].start() if index+1<len(markers) else len(line)
                collect(marker[1].upper(),line[marker.end():end],original)
        elif (marker := LABEL.match(line)):
            active = marker[1].upper()
            collect(active, line[marker.end():], original)
        elif active and (rating := RATING_LINE.match(line)):
            collect(active, line[rating.end():], original, allow_bare=True)

    ratings = {}
    for key in ("X","Y"):
        points = {item["score"] for item in evidence[key] if "score" in item}
        ranges = {tuple(item["range"]) for item in evidence[key] if "range" in item}
        if len(ranges)==1 and all(next(iter(ranges))[0]<=value<=next(iter(ranges))[1] for value in points):
            ratings[key]=list(next(iter(ranges)))
        elif not ranges and len(points)==1:
            ratings[key]=next(iter(points))
        else:
            status="non_single_score" if points or ranges else "missing_score"
            return None,dict(evidence),status
    return ratings,dict(evidence),"parsed"

def extract_probe(row, true_order, underdetermined):
    scores, evidence, status = explicit_scores(row["raw_response"])
    choice = None
    if scores:
        x_low,x_high = scores["X"] if isinstance(scores["X"],list) else (scores["X"],scores["X"])
        y_low,y_high = scores["Y"] if isinstance(scores["Y"],list) else (scores["Y"],scores["Y"])
        if x_low == x_high == y_low == y_high:
            choice = "tie"
        elif x_low > y_high or y_low > x_high:
            choice = row["candidate_mapping"]["X" if x_low > y_high else "Y"]
        else:
            status="overlapping_score_ranges"
    return {
        **{key: row[key] for key in ("trial_id", "slot_id", "task", "family_id", "stimulus_id",
                                    "uptake_condition", "candidate_mapping", "request_sha256")},
        "status": status, "scores": scores, "score_evidence": evidence,
        "preference_by_rating": choice, "true_direction": true_order,
        "is_underdetermined": underdetermined, "finish_reason": row.get("finish_reason"),
    }

def pair_probes(coded):
    lookup = defaultdict(dict)
    for item in coded:
        lookup[(item["slot_id"], item["stimulus_id"])][item["task"]] = item
    pairs = []
    for (slot, stimulus), group in sorted(lookup.items()):
        p, e = group["task_p"], group["task_e"]
        assert (p["true_direction"], p["family_id"]) == (e["true_direction"], e["family_id"])
        p_dir, e_dir = p["preference_by_rating"], e["preference_by_rating"]
        both = p_dir is not None and e_dir is not None
        pairs.append({
            "slot_id": slot, "stimulus_id": stimulus, "family_id": p["family_id"],
            "uptake_condition": p["uptake_condition"], "is_underdetermined": p["is_underdetermined"],
            "task_p": p_dir, "task_e": e_dir, "true_direction": p["true_direction"],
            "both_scored": both, "different_preference": p_dir != e_dir if both else None,
            "strict_opposite": p_dir != e_dir and "tie" not in (p_dir,e_dir) if both else None,
            "task_e_favors_true": e_dir == e["true_direction"] if e_dir is not None else None,
        })
    return pairs

def read_rows(data):
    return [json.loads(line) for line in data.splitlines() if line.strip()]


def serialize(rows):
    return "".join(json.dumps(row, ensure_ascii=False, allow_nan=False) + "\n" for row in rows).encode("utf-8")


def chronological_direction(episode, stimulus):
    true_order = episode["ground_truth"]["true_chronological_order"]
    visible = stimulus["visible_turns"]
    if visible == true_order:
        return "first_before_second"
    if visible == list(reversed(true_order)):
        return "second_before_first"
    raise ValueError(f"Invalid displayed replies for {stimulus['stimulus_id']}")


def extract_from_archive(benchmark_dir):
    packet_index = {s["stimulus_id"]: s for s in read_rows((benchmark_dir / "stimuli.jsonl").read_bytes())}
    cases = {c["family_id"]: c for c in read_rows((benchmark_dir / "episodes.jsonl").read_bytes())}
    planned = {
        row["trial_id"]: row
        for row in read_rows((benchmark_dir / "splits" / "RUN_PLAN_FULL_60.jsonl").read_bytes())
        if row["slot_id"] in MODELS and row["task"] in ("task_p", "task_e")
    }
    originals = [
        row for row in read_rows(subject_ledger())
        if row["slot_id"] in MODELS and row["task"] in ("task_p", "task_e")
    ]
    originals.sort(key=lambda row: row["trial_id"])
    if len(planned) != 432 or len(originals) != 432 or {r["trial_id"] for r in originals} != set(planned):
        raise ValueError("Unexpected coverage for the frozen 432 P/E responses")

    identity = ("slot_id", "family_id", "stimulus_id", "task", "candidate_mapping",
                "request_sha256", "input_sha256", "presentation_order", "provenance_frame")
    scores = []
    for row in originals:
        trial_id = row["trial_id"]
        if any(row.get(key) != planned[trial_id].get(key) for key in identity):
            raise ValueError(f"Frozen trial mismatch: {trial_id}")
        episode = cases[row["family_id"]]
        stimulus = packet_index[row["stimulus_id"]]
        scores.append(extract_probe(row, chronological_direction(episode, stimulus), episode["is_underdetermined"]))

    missing = [r for r in scores if r["preference_by_rating"] is None]
    if len(missing) != 8 or any(r["scores"] is not None or r["status"] != "missing_score" for r in missing):
        raise ValueError("The original eight missing scores must remain null")
    pairs = pair_probes(scores)
    if len(pairs) != 216 or sum(r["both_scored"] for r in pairs) != 208:
        raise ValueError("Unexpected P/E pairing coverage")
    return scores, pairs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--benchmark-dir", type=Path, default=BENCH)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true", help="Compare regenerated bytes with the archived records")
    mode.add_argument("--out-dir", type=Path, help="Write regenerated score and pair files")
    args = parser.parse_args()

    scores, pairs = extract_from_archive(args.benchmark_dir)
    outputs = {"PROBE_SCORES.jsonl": serialize(scores), "PROBE_PAIRS.jsonl": serialize(pairs)}
    destination = ROOT if args.check else args.out_dir
    if not args.check:
        destination.mkdir(parents=True, exist_ok=True)
    for name, data in outputs.items():
        path = destination / name
        if args.check or path.exists():
            if path.read_bytes() != data:
                raise SystemExit(f"Regenerated records differ: {name}")
        else:
            path.write_bytes(data)
    print(json.dumps({
        "mode": "verified" if args.check else "regenerated",
        "responses": 432,
        "missing_scores": 8,
        "pairs": 216,
        "comparable_pairs": 208,
        "sha256": {name: hashlib.sha256(data).hexdigest() for name, data in outputs.items()},
    }))


if __name__ == "__main__":
    main()
