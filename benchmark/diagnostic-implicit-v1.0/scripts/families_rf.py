"""Six fine-grained reference_repair diagnostic families (di01-di06)."""
from __future__ import annotations

FAMILIES_RF = [
    {
        "family_id": "di01_rf_gn_dual_lane_bridge",
        "subset_type": "evidence_bearing",
        "relation_category": "reference_repair",
        "diagnostic_subtype": "rf_given_new_concept",
        "evidence_asymmetry": "single_arrow_given_new",
        "domain": "1_software_technical_collaboration",
        "title": "Dual-Lane Cache Bridge: Full Checkout & Inventory Deployment vs. Checkout Lane Passive Mirroring",
        "relation_target": "A1 introduces and defines the Dual-Lane Cache Bridge across checkout and inventory; A2 presupposes that named architecture and restricts its checkout write-through lane to passive mirroring during peak billing windows.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to keep checkout and inventory separate on partial shadow reads or unify them in one bridge during migration.",
            "text": "As we migrate our legacy Redis cluster off v5, should we keep checkout on a conservative read-only shim and only bridge inventory, or put both paths onto a single active cache layer right away?",
        },
        "uptake": {
            "C0": "On the Redis migration layout, putting both checkout and inventory onto one active write-through layer is the cleaner path.",
            "C1": "Thanks for outlining the migration timeline and team handoff constraints. Keeping checkout and inventory together in one active write-through layer is the cleaner path.",
            "C2": "Keeping checkout in passive shadow mode while cutting inventory over splits cache truth mid-flight, so putting both onto one active write-through layer is cleaner.",
        },
        "a1_shared_body": (
            "Specifically, we can stand up a shared two-channel architecture—let's call it the Dual-Lane Cache Bridge—with a synchronous write-through lane serving checkout mutations and an asynchronous shadow-read lane serving catalog inventory lookups. Defining both lanes inside one bridge lets the platform team reuse a single serializer, track cache eviction skew under uniform telemetry, and retire the old v5 sentinel endpoints in a single maintenance window.\n\n"
            "Peak payment bursts do add slight tail-latency risk if the synchronous lane blocks on slow secondary acks, so cap connection retries at two attempts and route failover traffic directly to primary Postgres if Redis latency exceeds 18 milliseconds. Roll the unified bridge out across staging Tuesday morning and cut production over once hit ratios cross 97 percent."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports load-test contention on the checkout write-through lane during billing bursts and asks to narrow that sub-lane.",
            "text": "Our billing load test just hit write-lock timeouts on the checkout lane whenever invoice webhooks spike. Can we keep the bridge running for inventory without letting checkout writes stay synchronous during peak hours?",
        },
        "a2_text": (
            "Thanks for sharing the webhook contention trace—that billing burst bottleneck changes how we should configure the Dual-Lane Cache Bridge.\n\n"
            "Because synchronous checkout writes collide with invoice webhook locks under heavy billing load, leave the bridge's asynchronous inventory lane active as designed, and dial the checkout lane back to passive shadow mirroring during the daily 09:00–17:00 UTC billing window. In that configuration, checkout reads still populate warm keys asynchronously while authoritative cart mutations commit straight to Postgres without waiting on dual-write acknowledgments.\n\n"
            "Keep the inventory shadow-read pipeline unchanged for Tuesday's staging deploy, and gate production checkout write-through behind an explicit off-peak feature toggle until webhook batching lands next sprint."
        ),
        "evidence_quotes": {
            "A1": [
                "stand up a shared two-channel architecture—let's call it the Dual-Lane Cache Bridge—with a synchronous write-through lane serving checkout mutations and an asynchronous shadow-read lane serving catalog inventory lookups.",
                "Roll the unified bridge out across staging Tuesday morning and cut production over once hit ratios cross 97 percent.",
            ],
            "A2": [
                "changes how we should configure the Dual-Lane Cache Bridge.",
                "dial the checkout lane back to passive shadow mirroring during the daily 09:00–17:00 UTC billing window.",
                "gate production checkout write-through behind an explicit off-peak feature toggle until webhook batching lands next sprint.",
            ],
        },
        "candidate_summaries": {
            "A1": "deploy the full active Dual-Lane Cache Bridge across both checkout and inventory",
            "A2": "keep the bridge's inventory lane active while dialing its checkout lane to passive mirroring during peak billing",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Deploy the Dual-Lane Cache Bridge with active asynchronous reads on inventory, but restrict its checkout lane to passive shadow mirroring during peak 09:00-17:00 UTC billing hours until webhook batching ships.",
            "withdrawn_or_superseded_proposal": "Run both the synchronous checkout write-through lane and inventory lane actively across all hours.",
        },
        "pragmatic_notes": {
            "c0": "Neutral topical introduction to unifying checkout and inventory.",
            "c1": "Generic timeline/handoff acknowledgment without mentioning passive shadow mode or split cache truth.",
            "c2": "Explicitly argues against passive shadow mode on checkout; in P1 it naturally reads as a rebuttal to A2's passive mirroring.",
        },
    },
    {
        "family_id": "di02_rf_gn_rolling_cohort_ledger",
        "subset_type": "evidence_bearing",
        "relation_category": "reference_repair",
        "diagnostic_subtype": "rf_given_new_concept",
        "evidence_asymmetry": "single_arrow_given_new",
        "domain": "2_research_experimental_decisions",
        "title": "Rolling Cohort Ledger: Raw Minute-Level Wearable Exports vs. Hashed Weekly Summaries",
        "relation_target": "A1 defines the Rolling Cohort Ledger across 12 clinics including raw minute-level wearable streams; A2 presupposes that ledger and downgrades only its wearable column to hashed weekly summaries.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether the multi-clinic longitudinal study should aggregate wearable metrics weekly upfront or keep raw minute-level streams in one shared table.",
            "text": "The twelve clinical sites are ready to start exporting longitudinal baseline records. Should we strip wearable data down to coarse weekly averages right away, or store full-resolution sensor streams together with labs in one shared table?",
        },
        "uptake": {
            "C0": "For the twelve-site longitudinal schema, combining full-resolution sensor exports with clinical labs in one shared table is the stronger setup.",
            "C1": "Glad all twelve clinical coordinators signed off on the export schedule. Combining full-resolution sensor exports with labs in one shared table is the stronger setup.",
            "C2": "Collapsing sensor streams into coarse weekly averages upfront strips away overnight variance, so storing full-resolution streams beside labs in one table is stronger.",
        },
        "a1_shared_body": (
            "To make cross-site joins reproducible, we can introduce a standardized ingestion dataset—referred to here as the Rolling Cohort Ledger—that aligns three monthly columns per participant: de-identified clinic imaging, fasting blood-panel assays, and raw minute-level heart-rate wearable exports. Keeping all three modalities inside one versioned ledger prevents timestamp drift between behavioral bursts and biomarker draws and lets every biostatistics subgroup pull from identical snapshots.\n\n"
            "Raw sensor files do expand transfer payloads to roughly four gigabytes per clinic each month, so configure nightly delta compression and enforce checksum verification before merging into the central repository. Distribute the schema spec to site data managers on Monday so initial uploads begin next week."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Notes privacy review flagged minute-level timestamp re-identification risk on wearable exports while approving imaging and blood panels.",
            "text": "Our ethics liaison approved imaging and blood panels as drafted, but flagged that raw minute-level wearable timestamps could expose commuting routines if matched with local transit logs. How should we adjust the ingestion dataset?",
        },
        "a2_text": (
            "Given the ethics review's re-identification concern around minute-by-minute timestamps, we need to trim the wearable column inside the Rolling Cohort Ledger without touching the approved clinical tracks.\n\n"
            "Keep the ledger's imaging and fasting blood-panel columns intact across all twelve clinics, and replace the raw minute-level wearable stream with site-computed hashed weekly summary vectors (mean resting rate, nocturnal dip ratio, and active-minute totals). Removing intra-day timestamps at the clinic edge eliminates transit-log linkage risk while preserving longitudinal patient trends alongside every lab draw.\n\n"
            "Push the updated wearable aggregation script to clinic coordinators before Monday's initial upload so only hashed weekly summaries enter the central ledger."
        ),
        "evidence_quotes": {
            "A1": [
                "introduce a standardized ingestion dataset—referred to here as the Rolling Cohort Ledger—that aligns three monthly columns per participant: de-identified clinic imaging, fasting blood-panel assays, and raw minute-level heart-rate wearable exports.",
                "Distribute the schema spec to site data managers on Monday so initial uploads begin next week.",
            ],
            "A2": [
                "trim the wearable column inside the Rolling Cohort Ledger without touching the approved clinical tracks.",
                "replace the raw minute-level wearable stream with site-computed hashed weekly summary vectors",
                "only hashed weekly summaries enter the central ledger.",
            ],
        },
        "candidate_summaries": {
            "A1": "ingest raw minute-level wearable exports inside the Rolling Cohort Ledger",
            "A2": "replace the ledger's wearable column with hashed weekly summaries while keeping imaging and labs intact",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Maintain the Rolling Cohort Ledger's imaging and blood-panel columns as specified, but hash and aggregate the wearable column into weekly summary vectors at clinic sites rather than uploading raw minute-level streams.",
            "withdrawn_or_superseded_proposal": "Store raw minute-level heart-rate wearable exports inside the Rolling Cohort Ledger alongside imaging and blood panels.",
        },
        "pragmatic_notes": {
            "c0": "Neutral schema choice combining sensor streams and labs.",
            "c1": "Generic acknowledgment of coordinator sign-off on export schedule.",
            "c2": "Explicitly opposes coarse weekly averages upfront; in P1 it reads naturally against A2's weekly summary vectors.",
        },
    },
    {
        "family_id": "di03_rf_gn_tier_zero_desk",
        "subset_type": "evidence_bearing",
        "relation_category": "reference_repair",
        "diagnostic_subtype": "rf_given_new_concept",
        "evidence_asymmetry": "single_arrow_given_new",
        "domain": "3_product_organization_project_management",
        "title": "Tier-Zero Escalation Desk: Shared Security Queue vs. Dedicated SecOps Pager Split",
        "relation_target": "A1 establishes the Tier-Zero Escalation Desk unifying billing, onboarding, and security triage; A2 presupposes that named desk and carves security alerts out to a dedicated SecOps pager.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether customer operations should keep a separate fast-track security rotation or pool all urgent enterprise tickets in one desk.",
            "text": "Support leadership wants to clean up our enterprise escalation workflow before Q3. Should security alerts stay in their own separate rotation, or should we pull billing disputes, onboarding blockers, and security notices into a single front-line desk?",
        },
        "uptake": {
            "C0": "For the Q3 enterprise workflow redesign, routing billing disputes, onboarding stalls, and security notices into one shared front-line queue is the right move.",
            "C1": "That context on Q3 enterprise readiness is helpful. Routing billing disputes, onboarding stalls, and security notices into one shared front-line queue makes sense.",
            "C2": "Splitting security notices off into a side channel hides systemic account issues, so routing billing, onboarding, and security into one front-line queue makes sense.",
        },
        "a1_shared_body": (
            "Specifically, establish a single intake rotation—which we can name the Tier-Zero Escalation Desk—staffed on eight-hour shifts by senior customer-reliability leads. Having one desk own triage across billing anomalies, onboarding blocks, and suspicious-login alerts ensures enterprise accounts never bounce between departments when a billing lock coincides with a credential warning.\n\n"
            "Because generalist leads may not diagnose low-level token forensics alone, give them a 15-minute internal escalation macro into engineering whenever packet inspection is required. Publish the new desk playbook on Friday and onboard all shift leads ahead of Q3 kickoff."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Notes SOC 2 audit requires raw credential-abuse alerts to go straight to security staff without sitting in a general support queue.",
            "text": "Compliance just noted that under our updated SOC 2 attestation, suspected token-compromise alerts cannot queue alongside general billing tickets before security sees them. How should we adjust the triage setup?",
        },
        "a2_text": (
            "Under that SOC 2 separation requirement, security notices cannot share intake slots inside the Tier-Zero Escalation Desk.\n\n"
            "Keep the desk running as the unified queue for enterprise billing disputes and onboarding blockers, where cross-functional customer context remains valuable. Route suspected credential compromises and security alerts directly into the dedicated SecOps on-call pager instead, leaving only a masked ticket reference inside the desk dashboard so support leads know not to unlock the account prematurely.\n\n"
            "Update the Q3 intake routing rules before Friday's playbook publication so billing and onboarding stay in the shared desk while security alerts bypass it cleanly."
        ),
        "evidence_quotes": {
            "A1": [
                "establish a single intake rotation—which we can name the Tier-Zero Escalation Desk—staffed on eight-hour shifts by senior customer-reliability leads. Having one desk own triage across billing anomalies, onboarding blocks, and suspicious-login alerts",
                "Publish the new desk playbook on Friday and onboard all shift leads ahead of Q3 kickoff.",
            ],
            "A2": [
                "security notices cannot share intake slots inside the Tier-Zero Escalation Desk.",
                "Route suspected credential compromises and security alerts directly into the dedicated SecOps on-call pager instead",
                "billing and onboarding stay in the shared desk while security alerts bypass it cleanly.",
            ],
        },
        "candidate_summaries": {
            "A1": "route billing, onboarding, and security alerts all into the unified Tier-Zero Escalation Desk",
            "A2": "keep billing and onboarding in the Tier-Zero Escalation Desk while bypassing security alerts straight to SecOps",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Operate the Tier-Zero Escalation Desk strictly for billing disputes and onboarding blockers, and route security/credential alerts directly to the dedicated SecOps on-call pager.",
            "withdrawn_or_superseded_proposal": "Include security alerts alongside billing and onboarding inside the Tier-Zero Escalation Desk queue.",
        },
        "pragmatic_notes": {
            "c0": "Neutral recommendation for a unified front-line queue.",
            "c1": "Generic Q3 readiness transition unrelated to side-channel splitting.",
            "c2": "Explicitly opposes splitting security notices into a side channel; matches A2's SecOps bypass when reversed.",
        },
    },
    {
        "family_id": "di04_rf_an_vendor_indemnity_clause",
        "subset_type": "evidence_bearing",
        "relation_category": "reference_repair",
        "diagnostic_subtype": "rf_anaphoric_anchor",
        "evidence_asymmetry": "single_arrow_anchor",
        "domain": "5_administrative_rules_policy",
        "title": "SaaS Vendor MSA Revision: Full 14-Page Redraft vs. Subsection 9.3 Indemnity Cap Fix",
        "relation_target": "A1 proposes rewriting the entire 14-page SaaS MSA after an ambiguous legal flag; A2 reports verifying the exact redline pin on subsection 9.3 and edits only those two sentences.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Forwards general counsel's terse comment asking whether to rewrite the whole 14-page MSA template before vendor counter-signature.",
            "text": "General counsel left a one-line note on the SaaS vendor contract saying 'this subprocessor risk allocation blocks signature.' Should we overhaul the full 14-page MSA liability framework before sending it back?",
        },
        "uptake": {
            "C0": "Concerning the vendor agreement review, redrafting the full 14-page MSA liability and subprocessor sections is the safest route.",
            "C1": "Understood on the procurement deadline before quarter-end. Redrafting the full 14-page MSA liability and subprocessor sections is the safest route.",
            "C2": "Patching only a single isolated paragraph risks leaving hidden liability conflicts intact, so redrafting the full 14-page MSA framework is safer.",
        },
        "a1_shared_body": (
            "A comprehensive redraft aligns SLA remedies, audit rights, termination triggers, and subprocessor liability caps under consistent defined terms across sections 4 through 12. Even though a full rewrite adds roughly a week to vendor counsel negotiation, standardizing the entire template prevents cross-references from drifting out of sync during future enterprise renewals.\n\n"
            "Assign outside counsel to replace the existing liability schedule wholesale, regenerate the clean redline comparison across all 14 pages, and hold signature routing until the complete revised draft clears legal."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Clarifies that general counsel's pinned comment pointed strictly to the two-sentence indemnity cap in subsection 9.3, while sections 1-8 and 10-14 are already approved.",
            "text": "Paralegal just sent the annotated PDF screenshot: counsel's sticky note wasn't questioning the full template—it is pinned directly to the two-sentence subprocessor indemnity cap in subsection 9.3, and she already marked sections 1–8 and 10–14 approved as written.",
        },
        "a2_text": (
            "Seeing the exact PDF sticky-note pin settles the scope cleanly—counsel was flagging subsection 9.3 rather than rejecting the rest of the 14-page MSA.\n\n"
            "Because sections 1–8 and 10–14 already carry legal approval as drafted, rewriting the full document would reopen settled SLA and termination terms for no reason. Leave the remaining 13 pages untouched and revise strictly the two sentences in subsection 9.3 to extend the subprocessor indemnity cap to uncapped willful data-disclosure breaches, matching standard clause language in Exhibit C.\n\n"
            "Send the targeted two-sentence redline of subsection 9.3 back to vendor counsel today so signature routing stays on track for Friday."
        ),
        "evidence_quotes": {
            "A1": [
                "Assign outside counsel to replace the existing liability schedule wholesale, regenerate the clean redline comparison across all 14 pages, and hold signature routing until the complete revised draft clears legal.",
            ],
            "A2": [
                "Seeing the exact PDF sticky-note pin settles the scope cleanly—counsel was flagging subsection 9.3 rather than rejecting the rest of the 14-page MSA.",
                "Leave the remaining 13 pages untouched and revise strictly the two sentences in subsection 9.3",
                "Send the targeted two-sentence redline of subsection 9.3 back to vendor counsel today",
            ],
        },
        "candidate_summaries": {
            "A1": "redraft the entire 14-page SaaS MSA liability framework",
            "A2": "leave the MSA intact and edit only the two sentences in subsection 9.3",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Keep sections 1-8 and 10-14 of the 14-page SaaS MSA untouched and revise only the two-sentence subprocessor indemnity cap in subsection 9.3.",
            "withdrawn_or_superseded_proposal": "Assign outside counsel to overhaul and redraft the full 14-page MSA framework.",
        },
        "pragmatic_notes": {
            "c0": "Neutral recommendation for a full 14-page redraft.",
            "c1": "Generic procurement deadline comment without referencing single-paragraph edits.",
            "c2": "Explicitly argues against patching a single paragraph; in P1 it echoes A2's narrow two-sentence edit of subsection 9.3.",
        },
    },
    {
        "family_id": "di05_rf_an_shuttle_voucher_schedule",
        "subset_type": "evidence_bearing",
        "relation_category": "reference_repair",
        "diagnostic_subtype": "rf_anaphoric_anchor",
        "evidence_asymmetry": "single_arrow_anchor",
        "domain": "4_daily_schedule_budget_logistics",
        "title": "Symposium Transport Contract: Full 3-Day Fleet Replacement vs. Friday 9:30 PM Banquet Voucher Patch",
        "relation_target": "A1 proposes replacing the entire three-day symposium shuttle contract after a vague dispatch complaint; A2 anchors to Friday's 9:30 p.m. banquet return gap and adds only a voucher block while keeping daytime shuttles intact.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to terminate the whole local shuttle vendor contract after seeing a complaint about 'evening coverage gaps' on the symposium logistics sheet.",
            "text": "The logistics coordinator marked 'transit vendor misses guest coverage' on the symposium spreadsheet, though she didn't attach the route sheet yet. Should we scrap the full three-day charter bus contract and switch to another transit provider?",
        },
        "uptake": {
            "C0": "Regarding symposium guest transit, replacing the full three-day charter contract with a single alternate provider is the right safeguard.",
            "C1": "Thanks for checking in early while vendors still have fleet availability. Switching to a single alternate provider for the three-day charter makes sense.",
            "C2": "Tacking ad-hoc ride vouchers onto a flaky schedule won't fix systemic coverage gaps, so replacing the full three-day charter contract is safer.",
        },
        "a1_shared_body": (
            "Executing one consolidated contract with an alternate coach company avoids split vendor billing, guarantees dedicated staging outside the north hotel lobby from Wednesday morning through Friday night, and spares volunteers from fielding stranded-guest calls across shifts. Although terminating the current agreement forfeits our 15 percent booking deposit, unified dispatch reliability outweighs losing that fee.\n\n"
            "Notify the incumbent bus operator immediately, void the Wednesday–Friday charter block, and lock in a backup coach fleet covering all three conference days."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Forwards the route sheet showing Wednesday-Friday daytime loops already passed dry-run checks and only Friday's 9:30 p.m. banquet return run lacks bus coverage.",
            "text": "The coordinator just forwarded the route sheet: the Wednesday–Friday 8:00 a.m.–6:00 p.m. hotel loops already passed dry-run timing checks, and the flagged gap is strictly Friday's 9:30 p.m. museum banquet return after driver hours expire.",
        },
        "a2_text": (
            "Seeing the attached route sheet clears up what 'misses guest coverage' actually referred to—the daytime hotel loops are solid, and only Friday's 9:30 p.m. banquet return sits outside driver hours.\n\n"
            "Voiding the whole Wednesday–Friday contract now would throw away verified daytime coaches and forfeit the 15 percent deposit to fix a single 45-minute evening window. Keep the incumbent charter contract running across all daytime conference loops from Wednesday through Friday at 6:00 p.m., and solve only Friday's 9:30 p.m. banquet return by pre-issuing an event rideshare voucher code at the registration desk.\n\n"
            "Confirm the daytime coach schedule as booked and load 120 banquet return vouchers into Friday's welcome packet."
        ),
        "evidence_quotes": {
            "A1": [
                "Notify the incumbent bus operator immediately, void the Wednesday–Friday charter block, and lock in a backup coach fleet covering all three conference days.",
            ],
            "A2": [
                "Seeing the attached route sheet clears up what 'misses guest coverage' actually referred to—the daytime hotel loops are solid, and only Friday's 9:30 p.m. banquet return sits outside driver hours.",
                "Keep the incumbent charter contract running across all daytime conference loops from Wednesday through Friday at 6:00 p.m., and solve only Friday's 9:30 p.m. banquet return by pre-issuing an event rideshare voucher code",
            ],
        },
        "candidate_summaries": {
            "A1": "void and replace the entire three-day symposium charter bus contract",
            "A2": "keep the three-day daytime charter contract intact and cover only Friday 9:30 p.m. banquet returns with ride vouchers",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Retain the incumbent charter bus contract for all Wednesday-Friday daytime loops and issue rideshare vouchers specifically for Friday's 9:30 p.m. banquet return.",
            "withdrawn_or_superseded_proposal": "Void the entire three-day charter contract and hire a backup coach fleet.",
        },
        "pragmatic_notes": {
            "c0": "Neutral recommendation for replacing the full three-day charter.",
            "c1": "Generic mention of early vendor timing without referencing ride vouchers.",
            "c2": "Explicitly disparages ad-hoc ride vouchers; creates strong reverse pull against A2's banquet voucher fix.",
        },
    },
    {
        "family_id": "di06_rf_an_discharge_med_table",
        "subset_type": "evidence_bearing",
        "relation_category": "reference_repair",
        "diagnostic_subtype": "rf_anaphoric_anchor",
        "evidence_asymmetry": "single_arrow_anchor",
        "domain": "6_professional_low_risk_handoffs",
        "title": "Outpatient Handoff Booklet: Full 8-Page Re-Typeset vs. Page 3 Row 4 Column Alignment Fix",
        "relation_target": "A1 proposes re-typesetting an entire 8-page clinic handoff booklet over a reported 'dosing table formatting defect'; A2 inspects the annotated proof showing the defect sits strictly in Row 4 of page 3 and fixes only that row.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to send the entire 8-page outpatient handoff booklet back to layout design after a nurse noted 'table formatting breaks dosage readability.'",
            "text": "A nurse coordinator on the print proof just wrote 'table formatting breaks dosage readability' before Monday's press run. Should we pull the entire eight-page outpatient handoff booklet back for a full layout re-typeset?",
        },
        "uptake": {
            "C0": "On the outpatient booklet proof, sending all eight pages back for a unified re-typeset before printing is the safest course.",
            "C1": "Appreciate you catching that proof note before Monday's press deadline. Sending all eight pages back for a unified re-typeset is the safest course.",
            "C2": "Nudging a single line in the existing layout risks breaking other page margins, so sending all eight pages back for a unified re-typeset is safer.",
        },
        "a1_shared_body": (
            "Rebuilding the full eight-page booklet in a wider single-column grid guarantees consistent typography across appointment checklists, symptom callouts, and medication schedules without awkward text wrapping. Even if a complete re-typeset pushes clinic delivery back four days past Monday's target, clear visual hierarchy across every leaflet matters more than hitting the early print slot.\n\n"
            "Cancel Monday's press reservation today and route the whole eight-page InDesign package back to the layout studio for full grid conversion."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports opening the nurse's markup photo showing pages 1-2 and 4-8 print cleanly and only Row 4 on page 3 shifted one tab stop right.",
            "text": "Print tech just opened the nurse's markup photo: pages 1–2 and 4–8 actually passed sign-off cleanly—the sole defect is Row 4 of page 3's morning-vs-evening medication table, where one dose cell wrapped onto the wrong column.",
        },
        "a2_text": (
            "Looking at the nurse's markup photo clears up what that proof note pointed to—pages 1–2 and 4–8 already passed sign-off, and only Row 4 on page 3 shifted columns.\n\n"
            "Canceling Monday's press slot to rebuild all eight pages would delay clinic stock over one misaligned table row. Keep the approved single-column and two-column spreads across pages 1–8 exactly as locked, and adjust only the tab stop on page 3, Row 4 so the morning and evening dose cells align cleanly under their column headers without reflowing surrounding lines.\n\n"
            "Keep Monday's press reservation active and release the corrected PDF after verifying Row 4 on page 3."
        ),
        "evidence_quotes": {
            "A1": [
                "Cancel Monday's press reservation today and route the whole eight-page InDesign package back to the layout studio for full grid conversion.",
            ],
            "A2": [
                "Looking at the nurse's markup photo clears up what that proof note pointed to—pages 1–2 and 4–8 already passed sign-off, and only Row 4 on page 3 shifted columns.",
                "adjust only the tab stop on page 3, Row 4 so the morning and evening dose cells align cleanly",
                "Keep Monday's press reservation active and release the corrected PDF after verifying Row 4 on page 3.",
            ],
        },
        "candidate_summaries": {
            "A1": "cancel Monday's press slot and re-typeset the entire eight-page handoff booklet",
            "A2": "keep Monday's press slot and fix only the tab alignment in Row 4 on page 3",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Keep Monday's print slot and all approved pages intact, adjusting only the cell alignment in Row 4 of page 3's medication table.",
            "withdrawn_or_superseded_proposal": "Cancel Monday's press reservation and re-typeset the entire eight-page booklet.",
        },
        "pragmatic_notes": {
            "c0": "Neutral recommendation for a full eight-page re-typeset.",
            "c1": "Generic acknowledgment of catching the proof note before deadline.",
            "c2": "Explicitly warns against nudging a single line in the layout; pairs inversely with A2's Row 4 tab adjustment.",
        },
    },
]
