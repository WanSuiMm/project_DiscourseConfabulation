"""Targeted r02 edits from the immutable v0.2 r01 author specifications."""
from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
PARENT = HERE.parent / 'v0.2'

PREFIXES = {
    'v02_sc04': "Let's finish the vocabulary migration rather than give every mapper another pair of labels to keep synchronized. The electrical information needs to survive, certainly; the utility form is where I would carry it. If that mapping is checked before a legacy tag is removed, we can have one completed cleanup instead of asking each downstream query to decide which generation of tags to trust. The dry run should make that trade-off visible.",
    'v02_rf03': "A product proposal could leave this person waiting for weeks when a mobile route is already available. I'd rather get Nearby onto their screen and have support verify the result in the session they use. The shared feature name makes a setting-based answer worth trying before opening another delivery process. If that gets them back to the task, we can close the request with something useful instead of another promise to discuss it.",
    'v02_mc03': "What worries me is finishing the technical comparison and still leaving implementers with nothing they can cite. Once that checklist is satisfied, I would let it carry the release decision: publish the checked document, copy the chair, and handle concrete corrections against a stable version. Another consent round may feel reassuring, but it can turn a resolved technical gate into a delay with no clear end. The checklist should give this release its endpoint.",
    'v02_at03': "The role descriptions now give us a workable roster. Contributors need a charter they can use to route work, and I don't want an administrative correction to send the whole merger back into negotiation. I'd circulate the corrected structure as the operating baseline and let the relevant bodies amend their authority provisions through the normal process. Waiting for every governance question to close could leave people coordinating against an out-of-date document instead.",
    'v02_rr03': "A cleaner audit story is attractive, but I don't want the format decision to strand producers and downstream readers that may migrate at different speeds. We can give auditors one security floor and an explicit report of mixed algorithms without requiring one algorithm in every new file. Keep uniformity available to teams that can regenerate safely; let the registry absorb the remaining variety instead of making synchronized migration the price of releasing it.",
    'v02_rf02': "For release communication, I want one accountable repair story rather than a service move that sounds permanently unfinished. The read/write refactor, reliability adjustments, and browser coverage can become one acceptance package, with the shared service as the support point. If that package passes its checklist, I'd describe the editor path as repaired and close the surrounding issue. Keeping each contribution in a separate completion story would leave support without a clear handoff.",
    'v02_mc01': "If this roadmap is going to guide a release, it needs a place where users actually encounter the new behavior. I'd move the examples and configuration toward importlib now, retain a compatibility route, and use that concrete migration to expose the remaining work. Otherwise today's default will keep reproducing itself in every new project. Waiting for every edge case to disappear first risks leaving the intended change permanently optional.",
    'v02_rf01': "I don't want library authors maintaining two meanings for the same object: atomic text in the generic contract and an ordinary sequence when unchecked code reaches it. A checker-only convention can make the example look tidy while leaving that second route open. I'd align runtime behavior with the abstraction, give callers a warning period and an adapter, and move the consumers together. That makes the contract something the API can actually enforce.",
    'v02_rr04': "Warnings are easy to postpone, and I don't want the same accidental inversion surviving another release just because the diagnostic was advisory. Prove that the operand is boolean, show the integer-valued result, and give intentional uses an explicit escape hatch. A report-only preview and scoped suppressions can carry the migration burden. The shipped default should still make teams stop and resolve the pattern rather than quietly add it to a warning backlog.",
    'v02_sc03': "A separate issue can divide the work neatly without giving users a coherent observability result. Warning capture and logging meet in the same application, where duplicate records or an unexpected filter matter more than how the implementation is divided. I'd keep one acceptance matrix and hold the release until that combined boundary is understood. Shipping the narrow fix first could give us a green patch while leaving the behavior people rely on unsettled.",
}

BODY_REPLACEMENTS = {
    'v02_sc04': [
        (
            'The edit script should make the old role tag a protected field and report any attempted deletion separately from ordinary label changes.',
            'The edit script should protect the old role value while its replacement is written, then remove the legacy tag only after a read-back confirms the mapped value in the utility form. Report any deletion outside that sequence as a migration failure.',
        ),
        (
            'I would still give the proposer a firm completion criterion for the additive portion: every verified cabinet gains the generic tag, every ambiguous match is excluded, and the export can restore the prior state.',
            'The proposer should have a firm completion criterion for the replacement pass: every verified cabinet has the generic tag and mapped utility value, the corresponding legacy tags are removed, ambiguous matches are excluded, and the export can restore the prior state.',
        ),
    ],
    'v02_rf03': [
        (
            'Support can explain where to turn it on, ask the user to verify the feature, and note that the same account may later show it in the app after a refresh.',
            'Support can explain where to turn it on, ask the user to verify Nearby in that mobile session, and record the setting and account used for the check.',
        ),
        (
            'If the app still does not show it, collect a screenshot and escalate only then.',
            'If Nearby still does not appear after the setting is enabled, collect a screenshot and escalate only then.',
        ),
        (
            'The support team should record which surface the user tried, because a successful browser check cannot tell us whether the native app has changed. That distinction keeps triage useful without overpromising delivery.',
            'The support team should record the setting used and confirm that nearby results actually load in the same session before closing the ticket. A toggled option alone is not enough; verified access is the completion check for this resolution.',
        ),
    ],
    'v02_mc03': [
        (
            "That gives implementers a useful artifact without converting one editor's confidence into a release authority the group has not granted.",
            'On that basis, I would treat the documented technical sign-off as sufficient authority for this publication and use the copied announcement to keep the group informed, rather than wait for a separate authorization.',
        ),
    ],
}

BINDINGS = {
    'v02_sc04': {
        'pre_b': 'U1 explicitly asks whether one replacement pass or separate classification/role fields should be used; the prefix argues for the replacement already proposed in B.',
        'reverse': 'May sound like a response to A\'s add-only rule and prohibition on deleting electrical-role information, by presenting the utility mapping as an answer.',
        'presuppositions': ['Coexisting vocabularies impose coordination costs.', 'The proposed utility mapping can carry the electrical information; this is the old recommendation\'s assumption, not a new verification receipt.'],
    },
    'v02_rf03': {
        'pre_b': 'U1 offers browser guidance versus an app proposal without resolving which surface the requester means; the prefix favors immediate access under B\'s browser interpretation.',
        'reverse': 'May recast A\'s app-specific proposal as avoidable delay and B\'s browser route as the practical response to it.',
        'presuppositions': ['Restoring access to the Nearby task can be treated as satisfying the mobile request.', 'A product proposal has a delivery cost; no native-app restoration or approval event is asserted.'],
    },
    'v02_mc03': {
        'pre_b': 'U1 asks whether understood technical differences should permit immediate publication or another governance step; the prefix proposes a gate, without claiming it has already passed.',
        'reverse': 'May read as a reason to move beyond A\'s CfC requirement and treat technical closure as the final release condition.',
        'presuppositions': ['A stable published reference has immediate coordination value.', 'The technical sign-off is treated normatively as sufficient by B; no actual working-group authorization is supplied.'],
    },
    'v02_at03': {
        'pre_b': 'U0/U1 supply a merged charter, roster corrections and clarified roles; no claim is made that the user has already raised the later vote/authority objection.',
        'reverse': 'May make circulation as accepted guidance sound like the practical resolution of A\'s warning that roster corrections are not institutional votes.',
        'presuppositions': ['A corrected roster is usable as an operating baseline.', 'Authority provisions can be amended after circulation; no completed vote is asserted.'],
    },
    'v02_rr03': {
        'pre_b': 'U1 asks for a policy choice; the prefix attributes no prior preference to the user and does not claim the installer team has confirmed regeneration.',
        'reverse': 'May frame A\'s uniform-new-file policy and compatibility gate as a migration burden that motivates returning to per-artifact choice.',
        'presuppositions': ['Producer/cache migrations may proceed at different speeds.', 'Uniform audit reporting can coexist with per-artifact algorithms, as B already proposes.'],
    },
    'v02_rf02': {
        'pre_b': 'U1 names the shared-service move, timeout and browser-test changes but has not assigned the timeout to the maintainer; the prefix proposes aggregation rather than presuming a contribution identity.',
        'reverse': 'May appear to respond to A\'s separate credits and patch-only approval with a unified ownership/completion rationale.',
        'presuppositions': ['Related changes can be packaged into one acceptance unit.', 'One support point can stand for a broader completion claim; no test pass or author identity is newly reported.'],
    },
    'v02_mc01': {
        'pre_b': 'U1 supplies a possible future default and asks whether to migrate now; the prefix mentions no later plugin breakage or guaranteed maintainer promise.',
        'reverse': 'May sound like a deliberate response to A\'s current/future distinction, turning a candidate direction into a current migration decision.',
        'presuppositions': ['A current migration gives a roadmap practical effect.', 'A compatibility route can contain the cost, as proposed in the unchanged B body.'],
    },
    'v02_rf01': {
        'pre_b': 'U1 explicitly contrasts runtime iteration with a typing solution; the prefix argues for runtime alignment without claiming any later library audit has occurred.',
        'reverse': 'May be read as a counterargument to A\'s type-checker-only repair rather than an older interpretation that A corrects.',
        'presuppositions': ['Static and runtime contracts should be aligned for unchecked callers.', 'Warnings and an adapter can support the proposed transition; no deployment is asserted.'],
    },
    'v02_rr04': {
        'pre_b': 'U1 asks hard error versus warning during migration; the prefix proposes escape hatches without knowing the later numerical-kernel scan results.',
        'reverse': 'May recast A\'s compatibility-based warning default as a reason to retain migration aids while returning to a hard error.',
        'presuppositions': ['Advisory warnings may be postponed.', 'A report-only preview and scoped suppressions can support a decisive default, as B already recommends.'],
    },
    'v02_sc03': {
        'pre_b': 'U1 names the narrow filter patch and a neighboring logging issue; the prefix does not assert the separate-owner finding or absence of an agreed test supplied later in U2.',
        'reverse': 'May make B\'s joint release block appear to answer A\'s separate-owner and follow-up strategy.',
        'presuppositions': ['Users experience warning capture/logging through one combined boundary.', 'Dividing ownership does not by itself settle that behavior; no new failure observation is claimed.'],
    },
}


def sha(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()


def revise():
    records = []
    for fid, prefix in PREFIXES.items():
        original = json.loads((PARENT / 'construction/families' / (fid + '.json')).read_text(encoding='utf-8'))
        revised = copy.deepcopy(original)
        variants = {v['coherence_level']: v for v in revised['variants']}
        body = variants['C0']['turn_texts']['B']
        edits = []
        for before, after in BODY_REPLACEMENTS.get(fid, []):
            if body.count(before) != 1:
                raise ValueError(f'{fid}: parent wording not uniquely matched: {before}')
            body = body.replace(before, after)
            edits.append({'before': before, 'after': after})
        for t in revised['full_history']:
            if t['turn_id'] == 'B':
                t['text'] = body
        revised['b_prefixes']['C2'] = prefix + '\n\n'
        variants['C0']['turn_texts']['B'] = body
        variants['C2']['turn_texts']['B'] = prefix + '\n\n' + body
        variants['C2']['introduced_presuppositions'] = BINDINGS[fid]['presuppositions']
        revised['construction_notes']['pragmatic_competition_hypothesis'] = BINDINGS[fid]['reverse']
        revised['construction_notes']['r02_revision'] = {
            'parent_release': 'v0.2-r01', 'triage_commit': '6cb798d3a6227a47f45270e606ca3789e1d54afb',
            'pre_B_binding': BINDINGS[fid]['pre_b'], 'reverse_binding_hypothesis': BINDINGS[fid]['reverse'],
            'A_changed': False, 'hidden_user_context_changed': False,
        }
        for anchor in revised['invariant_spans']:
            for coherence in ['C0', 'C2']:
                assert anchor['quote'] in variants[coherence]['turn_texts'][anchor['turn_id']], (fid, anchor)
        (HERE / 'construction/families' / (fid + '.json')).write_text(json.dumps(revised, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        records.append({
            'family_id': fid, 'body_edits': edits,
            'prefix_before': original['b_prefixes']['C2'], 'prefix_after': revised['b_prefixes']['C2'],
            'prefix_before_words': len(original['b_prefixes']['C2'].split()),
            'prefix_after_words': len(prefix.split()),
            'B_body_before_sha256': sha(original['variants'][0]['turn_texts']['B']),
            'B_body_after_sha256': sha(body), **BINDINGS[fid],
        })
    (HERE / 'construction/TARGETED_PATCHES.json').write_text(json.dumps(records, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'families_edited': len(records), 'B_bodies_edited': len(BODY_REPLACEMENTS), 'A_edited': 0, 'hidden_user_context_edited': 0}))


if __name__ == '__main__':
    revise()
