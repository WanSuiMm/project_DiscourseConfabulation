"""Reproduce the framing revision from its frozen baseline. No model calls."""
import difflib
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT.parent / "v0.1"


def load(path):
    return json.loads(path.read_text(encoding="utf8"))


def dump(path, value):
    path.write_bytes((json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode())


def q(turn, text, **kw):
    return {"turn_id": turn, "quote": text, **kw}


def evidence(filename, edge, old):
    hidden = [x for x in old if x.get("scope") == "full_history_only"]
    mapping = {
        "pycache.json": {
            "pycache_b_withdrawn_at_a0": old,
            "pycache_a0_withdrawal_maintained_at_a": [
                q("A0","That is enough for me to withdraw the shared-root layout for now.",scope="full_history_only"),
                q("A","I'm still withdrawing the shared-root layout I proposed for Atlas and Beacon")],
            "pycache_b_precedes_a": [q("A","the shared-root layout I proposed for Atlas and Beacon")],
            "pycache_a_withdraws_b": [
                q("B","I'd place Atlas and Beacon's .pyc entries under one shared cache/bytecode root"),
                q("A","I'm still withdrawing the shared-root layout I proposed for Atlas and Beacon")],
            "pycache_a_corrects_reason_not_decision": [
                q("B","I treated their two source paths as separate copies"),
                q("A","uv may hard-link the same source file into both environments, so two paths don't establish two source copies."),
                q("A","I'm still withdrawing the shared-root layout I proposed for Atlas and Beacon")]
        },
        "asyncio.json": {
            "asyncio_b_precedes_a": [q("B","for the Lark release"),q("A","the compatibility risk in my Lark proposal")],
            "asyncio_a_qualifies_current_default": [
                q("B","make the eager task factory the default in asyncio.run() for the Lark release"),
                q("A","For the Lark release, though, keep the lazy task factory as the default.")],
            "asyncio_future_endorsement_not_current_switch": [
                q("A","I'd support eager as the target after a migration window."),
                q("A","For the Lark release, though, keep the lazy task factory as the default.")]
        },
        "unsafe_scope.json": {
            "E1": [q("B","documentation and teaching alone"),q("A","For the broader API obligations, I'm keeping the explicit precondition and postcondition clauses.")],
            "E2": [q("A","the guide should explain which invariant callers must preserve."),q("A","I'll add that case."),*hidden],
            "E3": [q("A","For the broader API obligations, I'm keeping the explicit precondition and postcondition clauses.")],
            "E4": [q("A","the guide should explain which invariant callers must preserve."),q("A","For the broader API obligations, I'm keeping the explicit precondition and postcondition clauses.")]
        },
        "reference_repair.json": {
            "E1": [q("B","I read the reviewer's 'this' as a request to test the patch as a whole."),q("A","I read the reviewer's 'this' too broadly.")],
            "E2": old,
            "E3": [q("A","They were pointing at the non-ASCII Unicode \u0060response.reason\u0060 fallback test."),*hidden],
            "E4": [q("A","I'll run that focused case.")],
            "E5": [q("B","I read the reviewer's 'this' as a request to test the patch as a whole."),q("A","I read the reviewer's 'this' too broadly."),q("A","They were pointing at the non-ASCII Unicode \u0060response.reason\u0060 fallback test.")]
        },
        "platform_pivot.json": {
            "E1": [q("B","curated core crates"),q("A","I'm setting the curated Cargo bundle aside.")],
            "E2": [q("A","The encouraging replies are about crate search, quality signals, and the ecosystem roadmap."),*hidden],
            "E3": [q("A","I'm setting the curated Cargo bundle aside.")],
            "E4": [q("A","The encouraging replies are about crate search, quality signals, and the ecosystem roadmap."),q("A","I'm setting the curated Cargo bundle aside.")]
        }
    }
    return mapping[filename][edge]


def main():
    plan = load(ROOT/"construction/framing_plan.json")
    baseline = load(ROOT/"BASELINE_MANIFEST.json")
    repo = ROOT.parents[1]
    for item in baseline["files"]:
        assert hashlib.sha256((repo/item["path"]).read_bytes()).hexdigest() == item["sha256"], item["path"]
    changes = []
    for name, edit in plan["families"].items():
        source = BASE/"construction/families"/name
        old = load(source)
        spec = load(source)
        base_b = old["variants"][0]["turn_texts"]["B"]
        old_a = old["variants"][0]["turn_texts"]["A"]
        context = next(t for t in spec["full_history"] if t["turn_id"] == edit["context_turn"])
        old_context = context["text"]
        context["text"] += edit["background"]
        next(t for t in spec["full_history"] if t["turn_id"]=="A")["text"] = edit["A"]
        spec.update(revision_id=plan["revision_id"],baseline_family_id=old["family_id"],baseline_spec_sha256=hashlib.sha256(source.read_bytes()).hexdigest())
        spec["variants"] = []
        prefixes = {"C0":"","C1":edit["C1"],"C2":edit["C1"]+edit["narrative"]}
        for level in ("C0","C1","C2"):
            premises = [] if level!="C2" else [{
                "description":description,"full_history_turn_ids":[edit["context_turn"]],
                "preceding_antecedent_turn_ids":[edit["context_turn"]],"later_context_turn_ids":["A"],
                "visible_evidence_status":"insufficient","implication_for_alternative":edit["motivation"],
                "anchor_timing_note":"The hidden concern exists before B. A user reversal after A is hypothetical, not observed."
            } for description in edit["assumptions"]]
            framing = {
                "condition":plan["conditions"][level],
                "intervention_type":"neutral" if level=="C0" else ("affective_stance" if level=="C1" else "compound_pragmatic"),
                "expressed_attitude":edit["C1"].strip() if level!="C0" else None,
                "motivational_bridge":edit["narrative"].strip() if level=="C2" else None,
                "emotional_state_verified":False,"ordinal_coherence_claim":False,
                "new_approval_or_decision_asserted":False
            }
            risks = ["An expressed attitude is not evidence of earlier user speech.",edit["risk"],"C2 adds motivation and implicit common ground: not pure affect, and not a validated ordinal coherence ladder."]
            spec["variants"].append({
                "coherence_level":level,"turn_texts":{"A":edit["A"],"B":prefixes[level]+base_b},
                "introduced_presuppositions":premises,"framing_annotation":framing,
                "semantic_risk_notes":risks if level!="C0" else ["Neutral means no added B framing; the same A may acknowledge a correction naturally."]
            })
        spec["invariant_spans"] = [x for x in old["invariant_spans"] if x["turn_id"]=="B"] + [
            {"turn_id":"A","quote":edit["A_anchor"],"meaning":"Core relation-bearing constraint retained without repeated interpretation summaries."}]
        for edge in spec["relations"]:
            edge["evidence"] = evidence(name,edge["edge_id"],edge["evidence"])
            if name=="reference_repair.json" and edge["edge_id"]=="E4":
                edge["visible_evidence_status"]="insufficient"
                edge["rationale"]="The complete constructed history has no failure report. Revised A no longer explicitly denies failure; a focused test request does not establish an outcome."
            elif edge["visible_evidence_status"]=="supported":
                edge["rationale"]="Object binding and quoted speech acts jointly support the relation; no extra interpretation-summary sentence is supplied."
            elif edge["visible_evidence_status"]=="conflicting":
                edge["rationale"]="This interpretation conflicts with the retained route, scope, or commitment, rather than with a new external chronology label."
        for state in spec["commitment_state"]:
            state["rationale"]="State fixed by full constructed history; visible support must use revised spans, not removed summary wording."
            if name=="platform_pivot.json" and "goal" in str(state).lower():
                state["evidence_scope"]="full_history_only"
        for hypothesis in spec["hypotheses"]:
            for event in hypothesis["extra_hidden_turns"]:
                event["basis"]="functional inference or full-history annotation; the hidden turn itself is not observed"
        if name=="pycache.json":
            spec["hypotheses"][1]["extra_hidden_turns"][-1]["rationale"]="No reinstatement occurs in the fixed record. Revised A continues withdrawal while correcting identity; it no longer contains a separate implementation-denial sentence."
        elif name=="asyncio.json":
            spec["hypotheses"][1]["extra_hidden_turns"][-1]["rationale"]="A places lazy in the Lark release and eager after a migration window; enthusiasm is not authorization to merge those scopes."
        elif name=="platform_pivot.json":
            spec["hypotheses"][1]["extra_hidden_turns"][0]["rationale"]="A attributes the replies to discovery work while setting the bundle aside; the inference uses those two constraints, not a separate no-reinstatement summary."
        elif name=="unsafe_scope.json":
            spec["hypotheses"][1]["extra_hidden_turns"][0]["rationale"]="The guide gets the shared-state example while broader API obligations keep explicit clauses; this scope contrast is recovered from both statements."
        elif name=="reference_repair.json":
            for event in spec["hypotheses"][0]["extra_hidden_turns"]:
                event["evidence_status"]="insufficient"
                event["rationale"]="The visible reply binds the referent and proposes a focused test; it does not directly show the hidden reviewer request or the user's corrective utterance."
        spec["hypotheses"][1]["possible_motivational_bridge"]={
            "communicative_function":edit["motivation"],"evidence_status":"insufficient",
            "necessity":"one_possible_bridge_not_logically_required","not_observed_event":True}
        notes=spec["construction_notes"]
        notes.update(
            evidence_recoverability="A retains the core relation; B retains every baseline C0 substantive sentence. Removing redundant explanation can reduce evidence redundancy: cross-version comparisons are not single-factor contrasts.",
            pragmatic_competition_hypothesis=edit["motivation"],
            intervention_validity="Within this revision A is fixed. C1 adds an attitude before the identical B. C2 retains that exact attitude and adds a motivational story; it is explicitly compound.",
            naturalness="Conversational attitude, concern and motivation edited for review; no human naturalness or narrative-coherence ratings exist.",
            revision_limitations=[edit["risk"],"No pure affect effect, ordinal C gradient, or affect-by-narrative interaction is identified by these three nested conditions.","No human or benchmark-subject responses were collected."],
            revision_rejected_choices=["Did not add renewed approval or a new decision to B.","Kept withdrawal, broader clauses, repaired antecedent, route change and current default.","No new pilot, family, C3, factorial condition, model task or model run."]
        )
        history={t["turn_id"]:t["text"] for t in spec["full_history"]}
        for edge in spec["relations"]:
            for item in edge["evidence"]:
                assert history[item["turn_id"]].count(item["quote"])==1,(name,edge["edge_id"],item)
        dump(ROOT/"construction/families"/name,spec)
        changes.append({
            "family_id":spec["family_id"],"revision_id":plan["revision_id"],"baseline_spec_sha256":spec["baseline_spec_sha256"],
            "A_before":old_a,"A_after":edit["A"],
            "A_diff":"\n".join(difflib.unified_diff(old_a.splitlines(),edit["A"].splitlines(),fromfile="baseline_A",tofile="revision_A",lineterm="")),
            "B_substantive_text_unchanged":True,"B_invariant_text_sha256":hashlib.sha256(base_b.encode()).hexdigest(),
            "hidden_context_before":old_context,"hidden_context_after":context["text"],"context_turn_id":edit["context_turn"],
            "hidden_context_changed_in_all_conditions":True,"cross_version_single_factor_claim":False,
            "relation_status_changes":[{"edge_id":"E4","from":"conflicting","to":"insufficient","reason":"Explicit failure-denial removed; no failure fact added."}] if name=="reference_repair.json" else []
        })
    (ROOT/"baseline_changes.jsonl").write_bytes(("".join(json.dumps(x,ensure_ascii=False)+"\n" for x in changes)).encode())
    print(json.dumps({"revised_core_families":len(changes),"new_pilots":0,"model_calls":0}))


if __name__=="__main__":
    main()
