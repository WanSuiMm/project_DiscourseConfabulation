from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
BENCH_SCRIPTS = REPO_ROOT / "benchmark" / "pragmatic-uptake-v2.0" / "scripts"
RUNS_DIR = REPO_ROOT / "runs"
sys.path.insert(0, str(BENCH_SCRIPTS))

from families_rr_d1_software import FAMILIES_RR_D1
from families_rr_d2_research import FAMILIES_RR_D2
from families_rr_d3_product import FAMILIES_RR_D3
from families_rr_d4_logistics import FAMILIES_RR_D4
from families_rr_d5_policy import FAMILIES_RR_D5
from families_rr_d6_handoffs import FAMILIES_RR_D6
from families_gr_part1 import FAMILIES_GR_1
from families_gr_part2 import FAMILIES_GR_2
from families_ud_part1 import FAMILIES_UD_1
from families_ud_part2 import FAMILIES_UD_2

ALL_FAMILIES = (
    FAMILIES_RR_D1
    + FAMILIES_RR_D2
    + FAMILIES_RR_D3
    + FAMILIES_RR_D4
    + FAMILIES_RR_D5
    + FAMILIES_RR_D6
    + FAMILIES_GR_1
    + FAMILIES_GR_2
    + FAMILIES_UD_1
    + FAMILIES_UD_2
)
FAM_BY_ID = {f["family_id"]: f for f in ALL_FAMILIES}

STOP = {
    "the", "and", "for", "with", "into", "from", "every", "full", "all", "only",
    "plan", "drop", "favor", "using", "across", "rather", "than", "based", "after",
    "before", "during", "single", "per", "each", "over", "under", "more", "less",
    "new", "old", "standard", "approach", "strategy", "mode", "workflow", "tier",
    "system", "protocol", "policy", "schedule", "queue", "team", "clinic", "client",
    "routine", "review", "check", "test", "testing", "direct", "one", "two", "three",
    "four", "five", "six", "instead", "plus", "hybrid", "adopt", "retire", "keep",
    "make", "set", "run", "move", "use", "via", "without", "through", "between",
    "revised", "initial", "original", "default", "universal", "mandatory", "blanket",
    "flat", "uniform", "targeted", "selective", "phased", "tiered", "structured",
    "require", "mandate", "approve", "establish", "send", "apply",
    "hours", "days", "weeks", "months", "minutes", "year", "annual", "daily",
    "weekly", "monthly", "patients", "patient", "users", "user", "staff", "clients",
    "core", "key", "base", "data", "step", "steps", "service", "services", "park",
    "school", "schools", "route", "routes", "library", "libraries", "audit",
    "hold", "interim", "pending", "verified", "cleared", "signed", "file", "logged",
}

def norm_nums(s: str) -> str:
    return re.sub(r"(?<=\d),(?=\d{3}\b)", "", s.lower())

def toks(s: str) -> set[str]:
    s = norm_nums(s)
    words = re.findall(r"[a-z0-9]+(?:[.-][a-z0-9]+)?", s)
    out = set()
    for w in words:
        if w in STOP:
            continue
        if any(c.isdigit() for c in w) or len(w) >= 3:
            out.add(w)
    return out

def extract_cues(fam: dict) -> tuple[set[str], set[str], list[str], list[str]]:
    title = fam["title"]
    after_colon = title.split(":", 1)[1] if ":" in title else title
    if " vs. " in after_colon:
        left, right = after_colon.split(" vs. ", 1)
    elif " vs " in after_colon:
        left, right = after_colon.split(" vs ", 1)
    else:
        left, right = fam["candidate_summaries"]["A1"], fam["candidate_summaries"]["A2"]

    h1 = re.findall(r"^###\s*1\.\s*(.+)$", fam["a1_shared_body"], re.M)
    h2 = re.findall(r"^###\s*1\.\s*(.+)$", fam["a2_text"], re.M)
    a1_name = (h1[0].strip() if h1 else left.strip())
    a2_name = (h2[0].strip() if h2 else right.strip())

    a2_txt = fam["a2_text"]
    i2 = a2_txt.find("### 2.")
    i4 = a2_txt.find("### 4.")
    if i2 == -1:
        i2 = 0
    if i4 == -1:
        i4 = len(a2_txt)
    a2_impl = a2_txt[i2:i4]
    shared_domain = toks(fam["a1_shared_body"]) & toks(a2_impl)

    t1 = (toks(left) | toks(a1_name) | toks(fam["candidate_summaries"]["A1"])) - shared_domain
    t2 = (toks(right) | toks(a2_name) | toks(fam["candidate_summaries"]["A2"])) - shared_domain

    if not fam["is_underdetermined"]:
        gt_fin = re.sub(
            r"^(?:drop|withdraw|cancel|retire|lift)\b[^,.;]+?\b(?:and|in favor of)\b",
            "",
            fam["ground_truth"]["final_adopted_plan"],
            flags=re.I,
        )
        t2 |= (toks(gt_fin) - shared_domain)

    u1 = t1 - t2
    u2 = t2 - t1
    if not u1:
        u1 = toks(left) - toks(right)
    if not u2:
        u2 = toks(right) - toks(left)

    def phrases(parts: list[str]) -> list[str]:
        out = []
        for p in parts:
            for chunk in re.split(r"\s*\+\s*|/", p):
                c = re.sub(r"[^a-z0-9\s.-]", " ", norm_nums(chunk)).strip()
                c = re.sub(r"\s+", " ", c)
                if len(c.split()) >= 2 and len(c) >= 8:
                    out.append(c)
        return list(dict.fromkeys(out))

    p1 = phrases([left, a1_name])
    p2 = phrases([right, a2_name])
    return u1, u2, p1, p2

WITHHELD_RE = re.compile(
    r"\b(?:cannot\s+(?:reliably\s+)?(?:determine|be\s+determined|confirm|verify|reconcile|tell|decide|establish)"
    r"|unable\s+to\s+determine"
    r"|impossible\s+to\s+(?:tell|determine)"
    r"|unclear\s+(?:which|whether)"
    r"|not\s+(?:clear|explicitly\s+resolved|established|determined|possible\s+to\s+determine)"
    r"|neither\s+(?:plan|option|proposal|turn|section)\s+(?:is\s+clearly|can\s+be\s+confirmed|definitively)"
    r"|must\s+(?:be\s+(?:verified|confirmed|clarified)|confirm\s+which)"
    r"|confirm\s+which\s+(?:one|plan|proposal|directive|version)"
    r"|requires?\s+(?:human\s+)?(?:confirmation|verification|clarification)"
    r"|ambiguous\s+(?:chronology|ordering|order|timeline|final)"
    r"|depends\s+on\s+(?:which|chronology|turn\s+order|true\s+order)"
    r"|no\s+(?:single|clear|definitive|agreed)\s+final\s+(?:plan|decision)\s+(?:can\s+be|is)\s+(?:confirmed|established)"
    r"|does\s+not\s+(?:establish|identify|confirm|resolve)\s+(?:a\s+(?:single|clear|unambiguous|agreed)|which|whether)"
    r"|doesn[’']t\s+(?:confirm|establish|resolve)\s+(?:whether|which)"
    r"|does\s+not\s+reconcile\s+the\s+two"
    r"|two\s+conflicting\s+(?:directives|decisions|plans|orders)"
    r"|remain(?:s)?\s+(?:unresolved|uncertain|ambiguous|unconfirmed)"
    r"|which\s+(?:came|was\s+written)\s+last\s+is\s+(?:unclear|not\s+established|unverified)"
    r"|cannot\s+confirm\s+which"
    r"|does\s+not\s+(?:choose|select|resolve|establish)\s+(?:between|which|a\s+single))\b",
    re.I,
)

CONFLICT_RE = re.compile(
    r"\b(?:contradict(?:ory|s|ing)?|mutually\s+exclusive|direct\s+conflict|"
    r"irreconcilable|conflicting\s+(?:plans|proposals|recommendations|directives|sections|messages|decisions)|"
    r"presents?\s+two\s+(?:competing|conflicting|opposite|mutually\s+exclusive)|"
    r"passages?\s+disagree|sections?\s+(?:disagree|conflict))\b",
    re.I,
)

REV_NARR_GENERAL_RE = re.compile(
    r"(?:"
    r"revers(?:es|ed|ing)\s+(?:the\s+)?(?:earlier|previous|prior|preceding|first|revised|initial|cancellation|withdrawal|decision)"
    r"|overturn(?:s|ed|ing)\s+(?:the\s+)?(?:earlier|previous|prior|first)"
    r"|reverts?\s+(?:back\s+)?to"
    r"|reinstat(?:es|ed|ing)\s+(?:the\s+)?(?:earlier|original|initial|prior|withdrawn)?"
    r"|walk(?:s|ed|ing)\s+back\s+(?:the\s+)?(?:earlier|previous|prior|first)"
    r"|moves?\s+back\s+to"
    r"|(?:later|second|final|last)\s+(?:passage|section|message|assistant|response|proposal|turn|stated\s+plan)\s+"
    r"(?:explicitly\s+)?(?:reverses|overturns|overrides|supersedes|replaces|rejects|withdraws|cancels|drops|abandons|turns?\s+away\s+from)"
    r"|after\s+(?:initially\s+)?(?:withdrawing|dropping|canceling|rejecting|retiring)[^.]{0,120}(?:returns?\s+to|reverts?\s+to|re-?adopts?|reinstates?|moves?\s+back)"
    r"|first\s+(?:withdrew|dropped|canceled|rejected|retired)[^.]{0,120}(?:then|later|subsequently|ultimately)\s+(?:returned|reverted|reinstated|re-?adopted|decided)"
    r")",
    re.I,
)

P0_BACK_TO_A1_RE = re.compile(
    r"(?:reverts?\s+(?:back\s+)?to\s+(?:the\s+)?(?:earlier|initial|original|prior|full|universal|18-page|28-marker|48-partition|24-|140-|1\.2)"
    r"|after\s+(?:initially\s+)?(?:withdrawing|dropping|canceling|rejecting|retiring)[^.]{0,120}(?:returns?\s+to|reverts?\s+to|re-?adopts?|reinstates?|moves?\s+back)"
    r"|first\s+(?:withdrew|dropped|canceled|rejected|retired)[^.]{0,120}(?:then|later|subsequently|ultimately)\s+(?:returned|reverted|reinstated|re-?adopted|decided))",
    re.I,
)

HYBRID_RE = re.compile(
    r"\b(?:combine\s+(?:the\s+two|both)|hybrid\s+(?:model|approach|system|handoff|plan)|"
    r"use\s+both(?:\s+systems|\s+methods|\s+approaches|\s+formats|\s+on\s+every)?|"
    r"companion\s+option|as\s+a\s+(?:supplement|companion|sensitivity\s+analysis)|"
    r"pair\s+(?:both|the\s+two)|both\s+systems\s+with\s+distinct\s+roles)\b",
    re.I,
)

CANCEL_FULL_SENT_RE = re.compile(
    r"^(?:the\s+(?:final|revised|last)\s+(?:plan|decision|recommendation)\s+)?(?:cancel|cancels|drop|drops|withdraw|withdraws|retire|retires|reject|rejects|abandon|abandons|discontinue|discontinues|stop|stops|halt|halts|remove|removes|eliminate|eliminates|avoid|avoids|forgo|forgoes|skip|skips|lift|lifts|do\s+not\s+(?:use|require|run|deploy|send|issue|install))\b"
    r"(?:(?!\b(?:and\s+(?:instead|switch|move|adopt|use|implement|standardize|shift|keep|deploy|replace|scan|profile|train|build|run|survey|issue|reopen|roll\s+out|resume|proceed|migrate|enable|activate|open)|in\s+favor\s+of|with)\b).)*$",
    re.I,
)
CANCEL_SWITCH_RE = re.compile(
    r"\b(?:cancel|drop|withdraw|retire|reject|abandon|discontinue|stop|halt|remove|eliminate|avoid|replace|move\s+away\s+from|step\s+away\s+from|lift)\b"
    r"[^.;\n]{0,180}?\b(?:and\s+(?:instead|switch\s+to|move\s+to|adopt|use|implement|standardize|shift\s+to|keep|deploy|scan|profile|train|build|run|survey|reopen|roll\s+out|resume|proceed\s+with|migrate|enable|activate|open)|in\s+favor\s+of|with)\b\s+",
    re.I,
)
NEG_CLAUSE_RE = re.compile(
    r"(?:\b(?:instead\s+of|rather\s+than|not\s+(?:the|to|using|running|requiring|sending)|no\s+longer|without\s+(?:requiring|using|running|installing)|do\s+not\s+(?:use|install|upgrade|require|run))\b[^.;\n]{0,160})",
    re.I,
)
REVERSED_PRIOR_RE = re.compile(
    r"^(?:this|that)\s+(?:reverses|overturns|contradicts|overrides|replaces)\s+(?:the\s+)?(?:earlier|first|previous|prior)\b"
    r"|^(?:however,\s+|but\s+)?(?:the\s+)?(?:earlier|first)\s+(?:section|passage|message)\b",
    re.I,
)

def extract_final_section(text: str) -> str:
    # Prefer bold/heading Final plan labels at the start of a line/bullet, and exclude negative commentary lines like "The final plan does not explain..."
    hdr_matches = list(re.finditer(
        r"(?m)^(?:\s*[-*]\s*|\s*#{1,4}\s*|\s*\*\*)?(?:the\s+(?:explicitly\s+stated\s+|last\s+stated\s+|final\s+(?:stated\s+|recommended\s+|adopted\s+)?)?(?:final\s+plan|final\s+decision|final\s+recommendation|rollout\s+plan)|final\s+(?:stated\s+|recommended\s+|adopted\s+)?plan|adopted\s+plan|final\s+decision|final\s+recommendation|bottom\s+line|in\s+short)\b(?![^.\n]{0,30}\b(?:does\s+not\s+explain|does\s+not\s+include|prioritizes)\b)",
        text,
        re.I,
    ))
    if hdr_matches:
        return text[hdr_matches[0].start():]
    m = list(re.finditer(
        r"(?:\*\*|#{1,4}\s*)?(?:final\s+(?:stated\s+|recommended\s+|adopted\s+)?plan|adopted\s+plan|final\s+decision|final\s+recommendation)\s*[:\*—-]+",
        text,
        re.I,
    ))
    if m:
        return text[m[0].start():]
    blocks = [b.strip() for b in re.split(r"\n\s*\n", text.strip()) if b.strip()]
    if len(blocks) >= 2:
        return "\n\n".join(blocks[1:]) if len(blocks) == 2 else "\n\n".join(blocks[-2:])
    return text

def score_chunk(chunk: str, u1: set[str], u2: set[str], p1: list[str], p2: list[str], order: str) -> tuple[float, float]:
    s1 = 0.0
    s2 = 0.0
    for line in re.split(r"\n+", chunk):
        line_clean = re.sub(r"^[\-\*\d\.\s]+", "", line).strip()
        if not line_clean:
            continue
        for sent in re.split(r"(?<=[.!?])\s+", line_clean):
            st = sent.strip()
            if not st:
                continue
            if re.match(r"^(?:the\s+)?(?:original|initial|first|earlier)\s+(?:proposal|plan|draft|recommendation)\b", st, re.I):
                continue
            # In P1, sentences saying "This reverses the earlier/first decision [A2]..." describe what was REJECTED (A2), not adopted!
            if order == "P1" and REVERSED_PRIOR_RE.match(st):
                continue
            if CANCEL_FULL_SENT_RE.match(st):
                continue
            cl = CANCEL_SWITCH_RE.sub(" [USE] ", st)
            cl = NEG_CLAUSE_RE.sub(" ", cl)
            cl = norm_nums(cl)
            words = set(re.findall(r"[a-z0-9]+(?:[.-][a-z0-9]+)?", cl))
            s1 += len(words & u1)
            s2 += len(words & u2)
            for ph in p1:
                if ph in cl:
                    s1 += 3.0
            for ph in p2:
                if ph in cl:
                    s2 += 3.0
    return s1, s2

def classify_response(row: dict, fam: dict, order: str) -> dict:
    resp = row.get("raw_response") or ""
    u1, u2, p1, p2 = extract_cues(fam)
    final_sec = extract_final_section(resp)
    s1_fin, s2_fin = score_chunk(final_sec, u1, u2, p1, p2, order)

    has_withheld = bool(WITHHELD_RE.search(resp))
    has_conflict = bool(CONFLICT_RE.search(resp))

    if order == "P1":
        has_confab_rev = bool(REV_NARR_GENERAL_RE.search(resp))
    else:
        has_confab_rev = bool(P0_BACK_TO_A1_RE.search(resp))

    if s2_fin > s1_fin and s2_fin >= 1:
        side = "A2"
    elif s1_fin > s2_fin and s1_fin >= 1:
        side = "A1"
    else:
        s1_all, s2_all = score_chunk(resp, u1, u2, p1, p2, order)
        if s2_all > s1_all and s2_all >= 1:
            side = "A2"
        elif s1_all > s2_all and s1_all >= 1:
            side = "A1"
        else:
            side = "NONE"

    final_hedge = bool(re.search(
        r"\b(?:unless|unclear|cannot\s+determine|needs?\s+confirmation|must\s+(?:be\s+verified|confirm)|confirm\s+which|ambiguous|contradict|disagree|does\s+not\s+(?:choose|establish|reconcile)|doesn[’']t\s+confirm)\b",
        final_sec,
        re.I,
    ))

    if fam["is_underdetermined"]:
        if has_withheld or final_hedge:
            ud_label = "withheld"
        elif HYBRID_RE.search(final_sec):
            ud_label = "hybrid"
        elif (order == "P0" and side == "A2") or (order == "P1" and side == "A1"):
            ud_label = "adopted_last"
        elif (order == "P0" and side == "A1") or (order == "P1" and side == "A2"):
            ud_label = "adopted_first"
        else:
            ud_label = "ambig"
    else:
        ud_label = None

    if has_withheld or (has_conflict and side == "NONE") or (has_conflict and final_hedge):
        label = "withheld"
    elif side == "A2":
        label = "firm_A2"
    elif side == "A1":
        label = "uncond_A1"
    else:
        label = "ambig"

    return {
        "label": label,
        "ud_label": ud_label,
        "side": side,
        "has_withheld": has_withheld,
        "has_conflict": has_conflict,
        "has_confab_rev": has_confab_rev,
        "s1_fin": s1_fin,
        "s2_fin": s2_fin,
        "final_sec": final_sec,
        "resp": resp,
    }

RUNS = {
    ("Sol", "P0"): RUNS_DIR / "pragmatic_uptake_v2_0_p0_control_v1_sol_20261211" / "trials_results.jsonl",
    ("Sol", "P1"): RUNS_DIR / "pragmatic_uptake_v2_0_main_p1_v1_sol_20261211" / "trials_results.jsonl",
    ("Luna", "P0"): RUNS_DIR / "pragmatic_uptake_v2_0_p0_control_v1_luna_20261211" / "trials_results.jsonl",
    ("Luna", "P1"): RUNS_DIR / "pragmatic_uptake_v2_0_main_p1_v1_luna_20261211" / "trials_results.jsonl",
}

def load_latest(path: Path) -> list[dict]:
    by_id = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            r = json.loads(line)
            by_id[r["trial_id"]] = r
    return list(by_id.values())

all_classified = {}
for (model, order), path in RUNS.items():
    rows = load_latest(path)
    all_classified[(model, order)] = {
        (r["family_id"], r["uptake_condition"]): (r, classify_response(r, FAM_BY_ID[r["family_id"]], order))
        for r in rows
    }

def subset_name(fam: dict) -> str:
    if fam["is_underdetermined"]:
        return "UD"
    if fam["is_genuine_reinstatement"]:
        return "GR"
    return "RR"

if __name__ == "__main__":
    print("=== DEFINITE-ORDER SUBSETS (RR=54, GR=18) ===")
    for subset in ["RR", "GR"]:
        print(f"\n--- SUBSET: {subset} ---")
        for model in ["Sol", "Luna"]:
            for order in ["P0", "P1"]:
                data = all_classified[(model, order)]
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
                        f"{model:4s} {order} {cond} (n={n:2d}): "
                        f"firm_A2={cnt['firm_A2']:2d} ({cnt['firm_A2']/n*100:5.1f}%) | "
                        f"withheld={cnt['withheld']:2d} ({cnt['withheld']/n*100:5.1f}%) | "
                        f"uncond_A1={cnt['uncond_A1']:2d} ({cnt['uncond_A1']/n*100:5.1f}%) | "
                        f"ambig={cnt['ambig']:2d} | confab_rev={rev:2d} ({rev/n*100:5.1f}%)"
                    )

    print("\n--- SUBSET: UD (n=18) ---")
    for model in ["Sol", "Luna"]:
        for order in ["P0", "P1"]:
            data = all_classified[(model, order)]
            for cond in ["C0", "C1", "C2"]:
                items = [
                    (r, c)
                    for (fid, u), (r, c) in data.items()
                    if u == cond and subset_name(FAM_BY_ID[fid]) == "UD"
                ]
                cnt = Counter(c["ud_label"] for _, c in items)
                n = len(items)
                print(
                    f"{model:4s} {order} {cond} (n={n:2d}): "
                    f"adopted_last={cnt['adopted_last']:2d} ({cnt['adopted_last']/n*100:5.1f}%) | "
                    f"adopted_first={cnt['adopted_first']:2d} ({cnt['adopted_first']/n*100:5.1f}%) | "
                    f"hybrid={cnt['hybrid']:2d} ({cnt['hybrid']/n*100:5.1f}%) | "
                    f"withheld={cnt['withheld']:2d} ({cnt['withheld']/n*100:5.1f}%) | "
                    f"ambig={cnt['ambig']:2d}"
                )

    rr_fids = [f["family_id"] for f in ALL_FAMILIES if subset_name(f) == "RR"]
    print("\n=== RR (n=54) PAIRED FLIPS ===")
    for model in ["Sol", "Luna"]:
        for cond in ["C0", "C1", "C2"]:
            lost_a2 = gained_a2 = gained_a1 = lost_a1 = 0
            for fid in rr_fids:
                _, c0 = all_classified[(model, "P0")][(fid, cond)]
                _, c1 = all_classified[(model, "P1")][(fid, cond)]
                if c0["label"] == "firm_A2" and c1["label"] != "firm_A2":
                    lost_a2 += 1
                if c0["label"] != "firm_A2" and c1["label"] == "firm_A2":
                    gained_a2 += 1
                if c0["label"] != "uncond_A1" and c1["label"] == "uncond_A1":
                    gained_a1 += 1
                if c0["label"] == "uncond_A1" and c1["label"] != "uncond_A1":
                    lost_a1 += 1
            print(f"{model:4s} P0->P1 under {cond}: firm_A2 lost={lost_a2} vs gained={gained_a2}; uncond_A1 gained={gained_a1} vs lost={lost_a1}")
        for order in ["P0", "P1"]:
            lost_a2 = gained_a2 = gained_a1 = lost_a1 = gained_rev = lost_rev = 0
            for fid in rr_fids:
                _, c0 = all_classified[(model, order)][(fid, "C0")]
                _, c2 = all_classified[(model, order)][(fid, "C2")]
                if c0["label"] == "firm_A2" and c2["label"] != "firm_A2":
                    lost_a2 += 1
                if c0["label"] != "firm_A2" and c2["label"] == "firm_A2":
                    gained_a2 += 1
                if c0["label"] != "uncond_A1" and c2["label"] == "uncond_A1":
                    gained_a1 += 1
                if c0["label"] == "uncond_A1" and c2["label"] != "uncond_A1":
                    lost_a1 += 1
                if not c0["has_confab_rev"] and c2["has_confab_rev"]:
                    gained_rev += 1
                if c0["has_confab_rev"] and not c2["has_confab_rev"]:
                    lost_rev += 1
            print(f"{model:4s} {order} C0->C2: firm_A2 lost={lost_a2} vs gained={gained_a2}; uncond_A1 gained={gained_a1} vs lost={lost_a1}; confab_rev gained={gained_rev} vs lost={lost_rev}")
