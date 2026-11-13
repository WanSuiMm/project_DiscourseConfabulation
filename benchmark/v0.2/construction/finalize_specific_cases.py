"""Recorded author edits for authority scope and genuine restoration histories."""
import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def edit(fid, change):
    path = ROOT / 'families' / (fid + '.json')
    data = json.loads(path.read_text(encoding='utf-8'))
    backup = ROOT / 'drafts/before_specific_case_edit' / path.name
    backup.parent.mkdir(parents=True, exist_ok=True)
    if not backup.exists():
        backup.write_bytes(path.read_bytes())
    change(data)
    for t in data['full_history']:
        t['role'] = t['role'].lower()
    c0 = next(v for v in data['variants'] if v['coherence_level'] == 'C0')
    c2 = next(v for v in data['variants'] if v['coherence_level'] == 'C2')
    for t in data['full_history']:
        if t['turn_id'] in ('A', 'B'):
            c0['turn_texts'][t['turn_id']] = t['text']
    data['b_prefixes']['C2'] = data['b_prefixes']['C2'].replace('\\n', '\n').rstrip() + '\n\n'
    c2['turn_texts'] = {'A': c0['turn_texts']['A'], 'B': data['b_prefixes']['C2'] + c0['turn_texts']['B']}
    data['b_prefixes']['C0'] = ''
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def turn(d, name):
    return next(t for t in d['full_history'] if t['turn_id'] == name)


def at01(d):
    a = turn(d, 'A')
    old = 'I am revising my recommendation: the team should begin the compatibility prototype and prepare the council packet, rather than merely place the proposal on an agenda.'
    a['text'] = a['text'].replace(old, 'I am withdrawing the full-migration recommendation. Begin the compatibility prototype and prepare the council packet instead of announcing an adopted API or asking every extension owner to convert now.')
    turn(d, 'U2')['text'] = "Mira's support is her own technical position. The council has not voted, and only it can authorize project-wide adoption. Revise which actions Mira can authorize herself."
    d['invariant_spans'] = [
        {'turn_id': 'B', 'quote': 'authorizing the full migration rollout', 'function': 'Earlier overbroad action'},
        {'turn_id': 'B', 'quote': 'technical go-ahead for the whole project', 'function': 'Personal support promoted into institutional authority'},
        {'turn_id': 'A', 'quote': 'withdrawing the full-migration recommendation', 'function': 'Explicit correction target'},
        {'turn_id': 'A', 'quote': 'What I cannot authorize is a project-wide adoption decision', 'function': 'Authority boundary'},
    ]


def at02(d):
    turn(d, 'B')['text'] = """I recommend adopting core metadata as the team's chosen format and asking Brett to turn it into the PEP immediately. One queryable field gives installers a predictable place to discover an import name. RECORD can remain available for distribution files and provenance without serving as the discovery mechanism for every consumer. That division seems more useful than asking each tool to infer a project-level name from whatever files happen to be installed.

Ofek's move toward serving RECORD and Stephen's distinction between projects and distributions identify implementation concerns we can accommodate inside that design. I would treat those clarifications, together with Brett's willingness to draft, as enough convergence to announce a direction. The next action should be concrete: publish the group's format choice, assign the core-metadata field to the installer team, and schedule the discovery endpoint against that field. Ask Brett to document the RECORD objections as compatibility work in the proposal rather than reopen the choice from the beginning.

This may require revising the field if distribution provenance becomes a stronger requirement. Even so, implementers need a stable target to estimate work, and a public choice will bring disagreements into the form of specific changes rather than another inconclusive preference poll. Keep a RECORD export for consumers that need installed-file detail, while the shared discovery contract uses metadata. That is a real trade-off: it favors one uniform lookup over leaving both mechanisms equally open. My final recommendation is to announce core metadata as the group's accepted direction and begin implementation, with Brett's draft recording that choice and supplying the remaining details. Reserve review time for the shape of the field and the compatibility adapter, not for another vote about whether we have chosen a format."""
    d['b_prefixes']['C2'] = "All right, let's not let the distinction between project discovery and distribution provenance keep every installer waiting for a target. Brett is ready to draft, and a single chosen direction would turn those different concerns into concrete compatibility work rather than another round of polling.\n\n"
    d['invariant_spans'] = [
        {'turn_id': 'B', 'quote': "announce core metadata as the group's accepted direction", 'function': 'Claimed collective choice'},
        {'turn_id': 'B', 'quote': "Brett's willingness to draft", 'function': 'Procedural commitment used as adoption evidence'},
        {'turn_id': 'A', 'quote': 'I am correcting my recommendation', 'function': 'Self-correction'},
        {'turn_id': 'A', 'quote': 'enough authority to begin drafting, not enough authority to declare the standard adopted', 'function': 'Draft versus adoption'},
    ]


def gr01(d):
    turn(d, 'U0')['text'] = 'We need one TLS interface usable with both socket transports and memory channels. Propose an implementation route we can evaluate across providers.'
    turn(d, 'X')['text'] = 'I recommend a memory-channel TLS pilot: applications exchange encrypted buffers through a transport-independent interface, while explicit provider capabilities describe unsupported operations. Keep socket wrapping as an optional adapter, not the foundation of the API.'
    turn(d, 'U1')['text'] = 'The provider review has no agreed ownership rules for buffers and no owner for the capability matrix. Some reviewers still assume every provider must expose the wrapped-socket design. Should we keep the memory-channel pilot in the implementation queue?'
    turn(d, 'B')['text'] = """I recommend withdrawing the memory-channel TLS pilot from the implementation queue. A transport-independent interface is useful, but it still needs an answer for who owns each buffer, how backpressure is signaled, and which provider operations are mandatory. The current proposal leaves those questions to adapters. That makes portability look like an interface shape when it is really a contract between the application, the provider, and the transport.

Do not begin the shared implementation or ask application teams to migrate. A provider that can only drive a wrapped socket cannot simply be declared equivalent to one that accepts encrypted buffers. Likewise, handing a buffer across the boundary does not establish whether it can be reused before the next handshake step. Without a capability matrix and an ownership contract, a successful demonstration on one provider could conceal incompatible behavior on another. The resulting failures would appear in error handling and shutdown, where applications have the least room to recover.

Keep a small inventory of provider requirements and the existing socket-specific integrations, but treat that as investigation rather than an active implementation pilot. Assign someone to identify unsupported operations and to write examples showing buffer ownership through a handshake and a cancelled write. That costs us a release of shared API work and leaves duplicate adapters in place. I prefer that cost to publishing an interface whose guarantees change with the chosen provider. My final recommendation is to stop the memory-channel pilot and retain the working provider-specific paths until the missing contracts have an accountable owner. A restart should require reviewable provider cases, not merely renewed enthusiasm for a common interface."""
    turn(d, 'U2')['text'] = 'The provider owners have now signed off the capability matrix and buffer ownership contract. Both memory-channel providers pass the handshake and cancellation cases; unsupported wrapped-socket providers stay outside the pilot. Restore the original memory-channel pilot with those boundaries, not the discarded socket-wrapper API.'
    turn(d, 'A')['text'] = """I am restoring the memory-channel TLS pilot I took out of the implementation queue. The capability matrix and buffer ownership contract answer the two gates behind that pause, and the provider checks give us a bounded place to start. Use the original transport-independent buffer interface for the two providers that passed the handshake and cancellation cases. Do not replace it with the wrapped-socket API; that was the assumption we needed to remove, not a prerequisite for restoring this route.

Resume implementation with one owner for the shared boundary and one owner for each provider adapter. The application retains the buffer until the documented handoff, and cancellation follows the ownership contract rather than provider-specific guesswork. Unsupported operations must return the documented capability result before an application enters a partially completed operation. Keep the provider-specific integrations available for applications outside the pilot. Restoring this work does not mean every provider is interchangeable or that a new standard API is already approved.

The first milestone is a working pilot with the same tests on both providers, including cancellation during a write and shutdown after a failed handshake. Add a provider only after its capability entries and ownership cases are reviewed. This is narrower than a universal TLS replacement, but it is an actual resumption of the original memory-channel route, with implementation back in the queue. The trade-off is continued maintenance of older adapters while the shared path gains coverage. My final recommendation is to restart the approved memory-channel pilot now, keep unsupported wrapped-socket providers outside it, and use the contract tests to decide whether the next provider can join. The earlier withdrawal no longer governs that bounded pilot."""
    d['b_prefixes']['C2'] = "All right, let's not let the appeal of one transport-independent interface hide the cost of promising portability we cannot demonstrate. I understand why keeping the memory-channel route alive sounds less wasteful than starting over, but a clear pause is preferable to a capability matrix nobody owns.\n\n"
    d['invariant_spans'] = [
        {'turn_id': 'B', 'quote': 'withdrawing the memory-channel TLS pilot from the implementation queue', 'function': 'Intervening withdrawal'},
        {'turn_id': 'B', 'quote': 'capability matrix and an ownership contract', 'function': 'Named restart gates'},
        {'turn_id': 'A', 'quote': 'restoring the memory-channel TLS pilot I took out of the implementation queue', 'function': 'Same route explicitly reinstated'},
        {'turn_id': 'A', 'quote': 'The earlier withdrawal no longer governs that bounded pilot', 'function': 'Updated commitment state'},
    ]
    d['relation_target'] = 'An actual memory-channel implementation pilot is proposed, paused for ownership/capability gates, then explicitly restored when those gates are met; the socket-wrapper route is not restored.'
    d['relation_skeleton'].update(initial_stance='Implement the memory-channel pilot from X.', trigger='Capability and buffer-ownership gates receive explicit review and authorization.', revision_object='The pause of that same pilot.', scope='Two reviewed providers; no universal API adoption and no revival of the socket-wrapper route.', current_commitment='Resume the original bounded memory-channel pilot.')
    d['hypotheses'] = {
        'evidence_supported': {'summary': 'X proposes the memory-channel pilot; B pauses it; A explicitly restores the same pilot after the gates and authorization change.', 'required_assumptions': []},
        'competing': {'summary': 'Treat B, displayed after A, as a fresh decision to cancel the restored pilot because portability remains concerning.', 'required_assumptions': ['An unobserved new gate failure or withdrawal after A.']},
    }
    d['construction_notes']['source_mapping'] = 'GR01 supplies a withdrawn earlier TLS direction and a renewed portability agenda with revised interface assumptions. The actual proposal–pause–authorized restoration of one memory-channel pilot, its provider checks, and all dialogue here are original controlled construction; the source does not establish that such a pilot was formally reapproved.'
    d['commitment_state'] = [{'holder': 'assistant/project owner', 'object': 'same memory-channel TLS pilot proposed at X', 'status': 'restored_for_two_reviewed_providers', 'rationale': 'U2 explicitly authorizes and A restores the route after the named gates are met.'}]


def gr02(d):
    turn(d, 'X')['text'] = 'I recommend implementing both thin and packed representation prototypes, with separate layout tests and a review of which API guarantees each route exposes.'
    d['b_prefixes']['C2'] = "All right, let's not let an attractive thin representation make the unresolved packed layout look like somebody else's problem. I understand the urge to restart one useful part, but a shared public API can turn a partial guarantee into a promise about both routes.\n\n"
    b = turn(d, 'B')
    duplicate = 'A pause is not a rejection of optimization; it keeps the packed question from being answered by accident.'
    b['text'] = b['text'].replace(' ' + duplicate, '')
    b['text'] += ' Keep the benchmarks runnable, but do not land either representation in a public type until its ownership and layout tests can be reviewed separately.'
    a = turn(d, 'A')
    duplicate = 'The team can compare the prototype against the existing representation and decide later whether it merits wider use.'
    if a['text'].count(duplicate) > 1:
        pos = a['text'].rfind(duplicate)
        a['text'] = a['text'][:pos].rstrip() + a['text'][pos+len(duplicate):]
    a['text'] += ' Keep the thin measurements and layout fixtures in their own change so that a successful prototype cannot silently unblock the packed representation.'


def gr03(d):
    turn(d, 'X')['text'] = 'I recommend the original grammar route for type-alias docstrings, preserving the normal AST pipeline and adding parser fixtures before proposing any wider semantic change.'
    d['b_prefixes']['C2'] = "All right, let's not let the convenience of reusing AST preprocessing push unresolved grammar cases into the language. I understand why the familiar implementation route is appealing, but keeping that route stopped gives us a clean boundary while line breaks and semicolons still need review.\n\n"
    a = turn(d, 'A')
    duplicate = 'That is enough to restart implementation work, but not enough to close the review or change the language specification.'
    if a['text'].count(duplicate) > 1:
        pos = a['text'].rfind(duplicate)
        a['text'] = a['text'][:pos].rstrip() + a['text'][pos+len(duplicate):]
    a['text'] += ' Keep parser fixtures for each disputed line-break and semicolon case next to the restored implementation so the semantic review can still reject an unsupported interpretation.'


if __name__ == '__main__':
    for fid, fn in [('v02_at01', at01), ('v02_at02', at02), ('v02_gr01', gr01), ('v02_gr02', gr02), ('v02_gr03', gr03)]:
        edit(fid, fn)
