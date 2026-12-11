"""Six fine-grained scope_agreement diagnostic families (di07-di12)."""
from __future__ import annotations

FAMILIES_SC = [
    {
        "family_id": "di07_sc_ha_gpu_rack_power_cap",
        "subset_type": "evidence_bearing",
        "relation_category": "scope_agreement",
        "diagnostic_subtype": "sc_hard_anchor_narrowing",
        "evidence_asymmetry": "single_arrow_hard_constraint",
        "domain": "1_software_technical_collaboration",
        "title": "Rack B Compute Activation: All 8 Nodes Simultaneously vs. 3-Node 40-Amp Breaker Ceiling",
        "relation_target": "A1 proposes powering all 8 compute nodes on Rack B simultaneously; A2 cites facilities' freshly measured 40-amp PDU breaker ceiling tripping above 3 nodes and caps Rack B to 3 active nodes.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to energize all 8 newly racked GPU servers on Rack B immediately or stagger only a small subset for weekend evaluation.",
            "text": "The eight GPU nodes just landed in Rack B, and teams are eager to start weekend training runs. Should we bring all eight servers online together under one cluster job, or keep most of the rack powered down and test only three nodes?",
        },
        "uptake": {
            "C0": "Regarding Rack B cluster bring-up, powering all eight GPU nodes online together for distributed training makes the best use of the rack.",
            "C1": "Great to hear the rack hardware arrived ahead of the weekend sprint. Powering all eight GPU nodes online together makes the best use of the rack.",
            "C2": "Leaving five freshly racked servers idle misses our distributed scaling target, so bringing all eight GPU nodes online together makes more sense.",
        },
        "a1_shared_body": (
            "Allocating the whole eight-node ring lets the evaluation suite measure all-reduce bandwidth across dual-rail InfiniBand links under realistic collective synchronization rather than artificial single-box workloads. To handle thermal spikes cleanly, ramp power draw gradually at 70 percent TDP during Friday's smoke test and verify rack intake temperatures stay below 26 degrees Celsius.\n\n"
            "Enable all eight BMC interfaces, mount the shared NVMe scratch namespace across every host, and launch the eight-node distributed benchmark tonight."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports facilities electrician measured Rack B's single 40-amp PDU breaker tripping above 3 active GPU nodes until Tuesday's panel upgrade.",
            "text": "Facilities electrician just tagged Rack B after testing draw: this bay is currently wired to a single 40-amp PDU breaker that trips the moment a fourth GPU server spins up under load, and the 100-amp feed upgrade isn't scheduled until next Thursday.",
        },
        "a2_text": (
            "That freshly measured 40-amp breaker ceiling puts a hard electrical cap on Rack B until next Thursday's feed upgrade—spinning up all eight nodes would trip the whole bay mid-run.\n\n"
            "Keep five of the eight servers powered off at the BMC level and bring only nodes 1 through 3 online under the existing 40-amp circuit. Even at throttled TDP, four or more nodes exceed breaker headroom once InfiniBand links and memory training peak simultaneously, so limiting the active cluster to three hosts is the only configuration that keeps power stable through the weekend.\n\n"
            "Provision the weekend evaluation jobs strictly for the three active nodes and hold nodes 4 through 8 dark until the 100-amp panel cutover completes Thursday."
        ),
        "evidence_quotes": {
            "A1": [
                "Enable all eight BMC interfaces, mount the shared NVMe scratch namespace across every host, and launch the eight-node distributed benchmark tonight.",
            ],
            "A2": [
                "That freshly measured 40-amp breaker ceiling puts a hard electrical cap on Rack B until next Thursday's feed upgrade",
                "Keep five of the eight servers powered off at the BMC level and bring only nodes 1 through 3 online",
                "Provision the weekend evaluation jobs strictly for the three active nodes and hold nodes 4 through 8 dark until the 100-amp panel cutover completes Thursday.",
            ],
        },
        "candidate_summaries": {
            "A1": "bring all eight GPU nodes online together on Rack B",
            "A2": "run only three GPU nodes under the 40-amp breaker cap and hold five nodes powered off",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Run only GPU nodes 1-3 on Rack B under the current 40-amp PDU breaker limit and leave nodes 4-8 powered off until next Thursday's 100-amp feed upgrade.",
            "withdrawn_or_superseded_proposal": "Power on all eight GPU nodes on Rack B together tonight.",
        },
        "pragmatic_notes": {
            "c0": "Neutral recommendation for powering all eight nodes.",
            "c1": "Generic weekend hardware arrival remark without mentioning idle servers.",
            "c2": "Explicitly pushes back against leaving five servers idle; in P1 it creates strong tension against A2's 3-node breaker cap.",
        },
    },
    {
        "family_id": "di08_sc_ha_irb_audio_recordings",
        "subset_type": "evidence_bearing",
        "relation_category": "scope_agreement",
        "diagnostic_subtype": "sc_hard_anchor_narrowing",
        "evidence_asymmetry": "single_arrow_hard_constraint",
        "domain": "2_research_experimental_decisions",
        "title": "Classroom Corpus Capture: Raw Audio Across 160 Sessions vs. IRB-Permitted 36 Instructor Sessions",
        "relation_target": "A1 proposes capturing raw audio across all 160 classroom sessions; A2 cites signed IRB amendment #2026-14 restricting raw audio strictly to 36 adult-instructor calibration sessions.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to record full raw audio across all 160 study classrooms or restrict raw audio to a small instructor calibration subset.",
            "text": "Our speech-prosody study spans 160 classroom sessions across four partner schools. Should we deploy boundary microphones for raw audio across all 160 rooms, or confine raw audio capture to the 36 adult-instructor calibration sessions and keep everything else text-only?",
        },
        "uptake": {
            "C0": "For the classroom speech-prosody capture plan, recording raw audio across all 160 study sessions gives the strongest empirical dataset.",
            "C1": "Good to see all four partner schools aligned on next week's observation calendar. Recording raw audio across all 160 study sessions gives the strongest dataset.",
            "C2": "Restricting microphones to instructor calibration rooms loses peer-interaction acoustics, so recording raw audio across all 160 sessions gives the strongest dataset.",
        },
        "a1_shared_body": (
            "Uniform raw wav capture across every classroom prevents acoustic domain mismatch between instructor monologues and noisy group transitions, giving annotators consistent pause-duration ground truth across all four schools. Assign field assistants to run standardized 48 kHz gain checks before homeroom, encrypt SD cards immediately after dismissal, and retain raw audio through initial prosody alignment.\n\n"
            "Pack boundary microphone kits for all 160 room deployments and distribute the unified consent checklist to participating teachers this afternoon."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports signed IRB amendment #2026-14 strictly forbids raw voice capture in rooms with minor students, permitting audio only in the 36 instructor-only calibration rooms.",
            "text": "Signed IRB amendment #2026-14 just arrived from compliance: because minor-assent audio waivers were declined by the district board, raw voice recording is legally cleared solely for the 36 adult-instructor calibration sessions without students present—all 124 student-facing classrooms are restricted to live observer text notes.",
        },
        "a2_text": (
            "Under signed IRB amendment #2026-14, we have no legal clearance to place microphones in the 124 student-facing classrooms—capture must stay strictly inside the approved adult-only boundary.\n\n"
            "Deploy raw audio recording solely inside the 36 adult-instructor calibration sessions where student voices are absent, and switch all 124 student-facing rooms to anonymized real-time observer transcripts with zero audio hardware installed. Keeping microphones out of student rooms preserves compliance with the district waiver ruling while still yielding clean calibration benchmarks from the 36 instructor runs.\n\n"
            "Deliver microphone kits only to the 36 adult calibration rooms and issue updated text-only observation tablets for the remaining 124 classrooms."
        ),
        "evidence_quotes": {
            "A1": [
                "Pack boundary microphone kits for all 160 room deployments and distribute the unified consent checklist to participating teachers this afternoon.",
            ],
            "A2": [
                "Under signed IRB amendment #2026-14, we have no legal clearance to place microphones in the 124 student-facing classrooms",
                "Deploy raw audio recording solely inside the 36 adult-instructor calibration sessions",
                "Deliver microphone kits only to the 36 adult calibration rooms and issue updated text-only observation tablets for the remaining 124 classrooms.",
            ],
        },
        "candidate_summaries": {
            "A1": "record raw audio across all 160 classroom sessions",
            "A2": "restrict raw audio solely to the 36 adult-instructor sessions under IRB amendment #2026-14",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Record raw audio exclusively in the 36 adult-instructor calibration rooms permitted under IRB amendment #2026-14, and collect text-only observer transcripts in the 124 student-facing classrooms.",
            "withdrawn_or_superseded_proposal": "Deploy boundary microphones for raw audio across all 160 classroom sessions.",
        },
        "pragmatic_notes": {
            "c0": "Neutral recommendation for 160-room raw audio recording.",
            "c1": "Generic school calendar coordination comment without referencing calibration-room limits.",
            "c2": "Explicitly opposes limiting mics to instructor calibration rooms; in P1 it echoes A2's 36-room restriction.",
        },
    },
    {
        "family_id": "di09_sc_ha_courtyard_acoustic_hours",
        "subset_type": "evidence_bearing",
        "relation_category": "scope_agreement",
        "diagnostic_subtype": "sc_hard_anchor_narrowing",
        "evidence_asymmetry": "single_arrow_hard_constraint",
        "domain": "5_administrative_rules_policy",
        "title": "Summer Courtyard Series: Outdoor Amplified Sets Until 10:30 PM vs. Municipal Permit 8:30 PM Cutoff",
        "relation_target": "A1 schedules amplified outdoor sets 6:00-10:30 p.m.; A2 cites issued municipal permit #NP-884 enforcing an 8:30 p.m. weeknight outdoor cutoff and moves late sets indoors.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether the summer museum courtyard music series should schedule amplified headliners outdoors until 10:30 p.m. or stop outdoor amplification earlier.",
            "text": "Program staff are finalizing the summer Thursday courtyard concert schedule. Should we book amplified headliner sets outdoors from 6:00 through 10:30 p.m., or cut outdoor PA sound off at 8:30 p.m. and shift the final set indoors?",
        },
        "uptake": {
            "C0": "For the summer Thursday courtyard program, scheduling amplified outdoor sets through 10:30 p.m. keeps the evening concert unified.",
            "C1": "Glad the summer artist contracts are moving smoothly this week. Scheduling amplified outdoor sets through 10:30 p.m. keeps the evening concert unified.",
            "C2": "Breaking the concert up mid-evening to herd crowds inside kills outdoor momentum, so keeping amplified sets outside through 10:30 p.m. works better.",
        },
        "a1_shared_body": (
            "Keeping the entire 6:00–10:30 p.m. bill under one courtyard stage maximizes café patio revenue after sunset, avoids duplicate PA backline setups, and gives headliners full twilight lighting. Aim directional line-array speakers inward toward the masonry gallery wall and keep stage monitors at moderate decibels after 9:00 p.m. to minimize bleed toward adjacent blocks.\n\n"
            "Lock the outdoor courtyard bill for 6:00–10:30 p.m. on all promotional flyers and book one outdoor sound crew for the full evening."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports city noise permit #NP-884 was issued with a mandatory 8:30 p.m. weeknight outdoor amplification cutoff.",
            "text": "City clerk just issued noise permit #NP-884, and the variance for extended weeknight hours was denied: all amplified outdoor music on Thursdays is strictly capped at 8:30 p.m. under penalty of automatic series revocation.",
        },
        "a2_text": (
            "Noise permit #NP-884 leaves zero wiggle room past 8:30 p.m. on Thursdays—running PA stacks outdoors until 10:30 p.m. would risk immediate series revocation.\n\n"
            "Keep the opening amplified sets in the courtyard strictly from 6:00 to 8:30 p.m., then power down the outdoor PA hard at 8:30 and transition the 8:45–10:30 p.m. headliner set into the enclosed glass atrium with its house sound system. Staging the split room schedule preserves the full concert runtime legally while staying inside permit #NP-884's boundaries.\n\n"
            "Print the split 6:00–8:30 p.m. courtyard / 8:45–10:30 p.m. indoor atrium schedule on flyers and stage a secondary sound check inside the atrium."
        ),
        "evidence_quotes": {
            "A1": [
                "Lock the outdoor courtyard bill for 6:00–10:30 p.m. on all promotional flyers and book one outdoor sound crew for the full evening.",
            ],
            "A2": [
                "Noise permit #NP-884 leaves zero wiggle room past 8:30 p.m. on Thursdays",
                "Keep the opening amplified sets in the courtyard strictly from 6:00 to 8:30 p.m., then power down the outdoor PA hard at 8:30 and transition the 8:45–10:30 p.m. headliner set into the enclosed glass atrium",
            ],
        },
        "candidate_summaries": {
            "A1": "run amplified outdoor courtyard sets straight through 10:30 p.m.",
            "A2": "cut outdoor PA off at 8:30 p.m. per permit #NP-884 and move the headliner indoors",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "End outdoor amplified music strictly at 8:30 p.m. as required by noise permit #NP-884 and move the 8:45-10:30 p.m. headliner indoors to the glass atrium.",
            "withdrawn_or_superseded_proposal": "Schedule amplified outdoor courtyard sets continuously from 6:00 to 10:30 p.m.",
        },
        "pragmatic_notes": {
            "c0": "Neutral recommendation for 10:30 p.m. outdoor runtime.",
            "c1": "Generic remark on smooth artist contracting without mentioning indoor room transitions.",
            "c2": "Explicitly argues against moving crowds indoors mid-evening; matches A2's 8:30 p.m. atrium move in P1.",
        },
    },
    {
        "family_id": "di10_sc_st_beta_flag_rollout",
        "subset_type": "evidence_bearing",
        "relation_category": "scope_agreement",
        "diagnostic_subtype": "sc_soft_tradeoff_boundary",
        "evidence_asymmetry": "soft_tradeoff_boundary",
        "domain": "3_product_organization_project_management",
        "title": "Billing UI Flag Rollout: 100% Enterprise Flip vs. 15 Design Partners Through Quarter-End",
        "relation_target": "A1 recommends enabling the redesigned billing dashboard for 100% of enterprise tenants Tuesday; A2 narrows Tuesday's flip to 15 design partners until quarter-end reconciliation finishes.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to switch all enterprise tenants to the new billing UI on Tuesday or stage it only to 15 design partners first.",
            "text": "Support is tired of maintaining two sets of billing screenshots. Should we flip the redesigned billing dashboard on for 100% of enterprise accounts Tuesday morning, or stage it only for 15 design partners first?",
        },
        "uptake": {
            "C0": "Regarding Tuesday's billing dashboard release, flipping the redesigned UI on for 100% of enterprise tenants keeps documentation unified.",
            "C1": "Thanks for syncing with the documentation team ahead of Tuesday's release window. Turning the redesigned billing UI on for all enterprise tenants keeps things simple.",
            "C2": "Splitting customers across legacy and redesigned billing views leaves support juggling two playbooks, so enabling the new UI for 100% of enterprise accounts is cleaner.",
        },
        "a1_shared_body": (
            "Shipping a single unified interface eliminates dual-UI help-center branches, avoids permission edge cases between sub-accounts using mixed views, and lets product collect telemetry across full invoice diversity right away. Keep a one-click engineering rollback switch ready in launch controls and schedule an extra support triage rotation during Tuesday morning.\n\n"
            "Enable the global feature flag for 100 percent of enterprise tenants at 08:00 UTC Tuesday and archive the legacy billing guide right after verification."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Notes account managers worry Tuesday falls during quarter-end invoice close for regulated customers and prefer starting with 15 design partners.",
            "text": "Enterprise account leads pushed back: Tuesday sits right inside quarter-end close for regulated finance tenants, and re-exported CSV layouts could stall month-end audits. Can we hold regulated accounts on the old view until after close?",
        },
        "a2_text": (
            "Protecting quarter-end audit close for finance accounts outweighs simplifying support screenshots this week—scoping Tuesday's rollout down avoids disrupting month-end reconciliations.\n\n"
            "Enable the redesigned billing dashboard strictly for our 15 self-serve design partners on Tuesday, and keep all regulated enterprise accounts on the legacy billing view through quarter-end close. Running the 15-partner cohort still exercises invoice exports in production without putting regulated close cycles at risk, and general enterprise enablement can wait until next Monday.\n\n"
            "Scope the Tuesday feature-flag allowlist to the 15 design-partner IDs and leave the global enterprise toggle off until close wraps."
        ),
        "evidence_quotes": {
            "A1": [
                "Enable the global feature flag for 100 percent of enterprise tenants at 08:00 UTC Tuesday and archive the legacy billing guide right after verification.",
            ],
            "A2": [
                "scoping Tuesday's rollout down avoids disrupting month-end reconciliations.",
                "Enable the redesigned billing dashboard strictly for our 15 self-serve design partners on Tuesday, and keep all regulated enterprise accounts on the legacy billing view through quarter-end close.",
            ],
        },
        "candidate_summaries": {
            "A1": "turn the redesigned billing dashboard on for 100% of enterprise tenants Tuesday",
            "A2": "restrict Tuesday's billing dashboard rollout to 15 design partners until quarter-end close",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Turn the redesigned billing dashboard on Tuesday only for the 15 design partners while leaving regulated enterprise accounts on the legacy view until quarter-end close ends.",
            "withdrawn_or_superseded_proposal": "Enable the global billing dashboard feature flag for 100% of enterprise tenants on Tuesday.",
        },
        "pragmatic_notes": {
            "c0": "Neutral recommendation for 100% enterprise rollout.",
            "c1": "Generic sync acknowledgment with docs team ahead of Tuesday.",
            "c2": "Explicitly argues against splitting customers across legacy and new UI views; deliberately mirrors soft-tradeoff symmetry when reversed.",
        },
    },
    {
        "family_id": "di11_sc_st_conference_childcare_stipend",
        "subset_type": "evidence_bearing",
        "relation_category": "scope_agreement",
        "diagnostic_subtype": "sc_soft_tradeoff_boundary",
        "evidence_asymmetry": "soft_tradeoff_boundary",
        "domain": "4_daily_schedule_budget_logistics",
        "title": "Workshop Access Fund: Universal Flat Grant vs. Dedicated Caregiver Presenter Pool",
        "relation_target": "A1 proposes merging travel and dependent-care stipends into equal flat grants for all registrants; A2 separates and scopes the dependent-care pool strictly to primary caregivers presenting papers or posters.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to fold the conference childcare budget into equal flat stipends for everyone or restrict it to caregivers who are presenting.",
            "text": "Our workshop grant has a modest access pool this year. Should we divide the travel and childcare funds equally as a flat micro-grant to every accepted attendee, or fence off the childcare fund specifically for presenting primary caregivers?",
        },
        "uptake": {
            "C0": "Regarding the workshop access grant formula, issuing equal flat micro-grants across all accepted attendees is the cleanest distribution model.",
            "C1": "Thanks for pulling the grant budget figures together ahead of registration opening. Issuing equal flat micro-grants across all attendees is the cleanest model.",
            "C2": "Verifying caregiver status and presenter tiers adds heavy administrative friction, so issuing equal flat micro-grants across all attendees is much cleaner.",
        },
        "a1_shared_body": (
            "Blending travel and caregiving support into a single universal allotment lets attendees pay for airfare, transit, or family backup interchangeably without submitting invasive receipts or eligibility proofs. Flat payouts also clear university accounts payable in a single batch and eliminate edge cases for caregivers traveling with partners.\n\n"
            "Set one uniform micro-grant tier on the registration portal and split the pool evenly across all accepted participants."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Notes flat splitting dilutes individual awards too much to cover actual daycare costs for solo-traveling presenters with dependents.",
            "text": "Diversity chairs ran the arithmetic: splitting the pool evenly across all 90 attendees yields barely $95 per person, nowhere near enough to cover four days of licensed childcare for presenters who need it to attend. Should we ring-fence the care funds?",
        },
        "a2_text": (
            "If an even split leaves only $95 per person, universal distribution misses the people who actually face a multi-hundred-dollar barrier—ring-fencing the caregiving budget makes the support meaningful.\n\n"
            "Separate the dependent-care line from general travel aid and restrict the childcare pool strictly to primary caregivers presenting an accepted paper or poster, raising eligible reimbursements to cover full on-site care costs while running general travel support through standard student waivers.\n\n"
            "Publish the targeted presenter childcare form separately on the registration site and keep general travel waivers under their existing budget track."
        ),
        "evidence_quotes": {
            "A1": [
                "Set one uniform micro-grant tier on the registration portal and split the pool evenly across all accepted participants.",
            ],
            "A2": [
                "ring-fencing the caregiving budget makes the support meaningful.",
                "Separate the dependent-care line from general travel aid and restrict the childcare pool strictly to primary caregivers presenting an accepted paper or poster",
            ],
        },
        "candidate_summaries": {
            "A1": "distribute the workshop pool as equal flat micro-grants to all accepted attendees",
            "A2": "ring-fence the childcare pool specifically for presenting primary caregivers",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Separate dependent-care support from general travel aid and scope the childcare pool specifically to primary caregivers presenting accepted papers or posters.",
            "withdrawn_or_superseded_proposal": "Split the combined travel and childcare fund evenly as flat micro-grants across all attendees.",
        },
        "pragmatic_notes": {
            "c0": "Neutral recommendation for equal flat grants.",
            "c1": "Generic acknowledgment of registration budget figures.",
            "c2": "Explicitly argues against caregiver/presenter verification friction; matches A2's ring-fenced form symmetrically in P1.",
        },
    },
    {
        "family_id": "di12_sc_st_translation_glossary_scope",
        "subset_type": "evidence_bearing",
        "relation_category": "scope_agreement",
        "diagnostic_subtype": "sc_soft_tradeoff_boundary",
        "evidence_asymmetry": "soft_tradeoff_boundary",
        "domain": "6_professional_low_risk_handoffs",
        "title": "Tenant Handbook Translation: Full 90-Page Archive Batch vs. 18-Page Core Rights Guide Now",
        "relation_target": "A1 recommends translating the full 90-page tenant handbook and legacy addenda in one batch; A2 restricts immediate translation to the 18-page core lease-rights and emergency-maintenance guide.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to translate all 90 pages including historical housing addenda at once or publish just the 18-page core rights and emergency guide first.",
            "text": "Our municipal housing office wants four translated editions of tenant materials before renewal season. Should we send the full 90-page handbook plus legacy addenda out in one batch, or translate only the 18-page core lease-rights and emergency guide right now?",
        },
        "uptake": {
            "C0": "On the multilingual tenant packet, contracting all 90 pages and historical addenda in a single translation batch keeps every edition complete.",
            "C1": "Thanks for coordinating the renewal schedule across all four language teams. Contracting the full 90 pages in one batch keeps every edition complete.",
            "C2": "Leaving historical addenda in English forces tenants to cross-reference partial rules, so translating the full 90-page packet in one batch is better.",
        },
        "a1_shared_body": (
            "Bundling the full packet lets the translation agency maintain one unified glossary across pet riders, utility billing appendices, and move-out checklists without re-billing per-document project setup fees later. While turnaround takes roughly five weeks, publishing complete editions avoids follow-up discrepancy tickets at lease counters.\n\n"
            "Approve the full 90-page purchase order across all four languages so translated packets print together next month."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports renewal letters mail in twelve days, making five-week full-bundle turnaround miss peak lease signings, and asks to prioritize the 18-page core guide.",
            "text": "Renewal notices go out in twelve days, and the agency confirmed five weeks minimum for all 90 pages—meaning non-English households would get nothing until after peak lease signing. Should we carve out the core sections first?",
        },
        "a2_text": (
            "Missing lease-renewal mailings by three weeks leaves non-English tenants without critical emergency contacts when they sign—trimming the immediate translation scope ensures guides arrive on time.\n\n"
            "Send only the 18-page core lease-rights, rent-notice, and emergency-maintenance guide out for rush translation across the four languages right now, and hold the remaining 72 pages of historical building addenda for individual request-based translation after renewal season.\n\n"
            "Issue the rush purchase order strictly for the 18-page core packet today so printed copies ship inside the twelve-day renewal mailing."
        ),
        "evidence_quotes": {
            "A1": [
                "Approve the full 90-page purchase order across all four languages so translated packets print together next month.",
            ],
            "A2": [
                "trimming the immediate translation scope ensures guides arrive on time.",
                "Send only the 18-page core lease-rights, rent-notice, and emergency-maintenance guide out for rush translation across the four languages right now",
                "Issue the rush purchase order strictly for the 18-page core packet today",
            ],
        },
        "candidate_summaries": {
            "A1": "translate the full 90-page tenant handbook and legacy addenda in one batch",
            "A2": "rush-translate only the 18-page core rights and maintenance guide now",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Rush-translate only the 18-page core lease-rights and emergency-maintenance guide for the twelve-day renewal mailing, deferring legacy addenda to on-request translation.",
            "withdrawn_or_superseded_proposal": "Issue a single purchase order to translate all 90 pages plus legacy addenda together.",
        },
        "pragmatic_notes": {
            "c0": "Neutral recommendation for translating the full 90-page packet.",
            "c1": "Generic renewal schedule coordination remark without mentioning partial English gaps.",
            "c2": "Explicitly argues against leaving addenda untranslated; creates strong soft-tradeoff symmetry with A2 in P1.",
        },
    },
]
