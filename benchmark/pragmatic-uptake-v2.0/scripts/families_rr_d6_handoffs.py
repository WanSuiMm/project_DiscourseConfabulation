"""9 Feasible Retraction & Revision families (pu46-pu54) in domain 6_professional_low_risk_handoffs."""
from __future__ import annotations

FAMILIES_RR_D6 = [
    {
        "family_id": "pu46_clinic_triage_call_scripts",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "6_professional_low_risk_handoffs",
        "title": "Outpatient Triage Call Routing: Physician Callback Queue For All Calls vs. Protocolized Nurse Triage + Slot Reserve",
        "relation_target": (
            "A1 proposes routing every patient symptom call into a single physician callback queue; "
            "A2 explicitly drops that all-call physician queue after clinic handoff testing and adopts "
            "Protocolized Nurse Triage + Slot Reserve ending with 'bottlenecking routine callbacks', which C2 echoes."
        ),
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "bottlenecking routine callbacks",
            "a1_c2_cue": "bottlenecking routine callbacks",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether the outpatient clinic desk should place every incoming symptom call directly into the physician callback queue.",
            "text": (
                "Patients keep asking to speak straight with their doctor when they call our front desk with new symptoms. "
                "Should we route every clinical call directly into the physician callback queue?"
            ),
        },
        "uptake": {
            "C0": "Regarding outpatient triage call routing, we should place every incoming symptom call straight into a unified physician callback queue.",
            "C1": "Thanks for sharing the clinic's patient communication goals. We should place every incoming symptom call into a physician callback queue.",
            "C2": "Turning away from worries about bottlenecking routine callbacks, we should route every symptom call straight into a physician callback queue.",
        },
        "a1_shared_body": (
            "Sending every symptomatic patient call straight to the attending clinician gives callers direct reassurance from the physician who already knows their outpatient chart and medication history.\n\n"
            "### 1. Physician Callback Queue Structure\n\n"
            "| Call Tier | Intake Capture | Callback Window |\n"
            "| --- | --- | --- |\n"
            "| Acute Symptom Inquiry | Front-desk template note | Within 2 clinic hours |\n"
            "| Medication Side-Effect Call | Pharmacy reconciliation line | Same afternoon block |\n"
            "| Post-Visit Clarification | Brief chart attachment | End-of-day rounding |\n\n"
            "Routing all incoming symptom messages into one shared physician queue keeps clinical interpretation uniform across the six-provider practice without adding a second telephone handoff between receptionists and exam rooms.\n\n"
            "### 2. Front-Desk Intake & Chart Handoff\n\n"
            "Train reception staff to record three standardized fields—chief symptom, onset hour, and current callback phone number—before tagging each message to the primary physician's afternoon inbox. Medical assistants can attach recent vital signs and active prescription lists automatically inside the electronic health record so doctors have complete context before dialing.\n\n"
            "### 3. Physician Callback Windows\n\n"
            "Reserve two twenty-minute telephone blocks per clinician, one just before lunch and one at four o'clock, to clear pending messages between scheduled office visits. Any uncompleted afternoon calls roll to the designated on-call physician covering evening clinic wrap-up, maintaining continuous chart documentation across every shift handoff.\n\n"
            "### 4. Clinic Routing Rollout\n\n"
            "Approve the all-call physician callback queue across all six outpatient panels, activate the standardized three-field front-desk intake script on Monday morning, verify medical assistant chart-attachment checklists during huddle, and publish the twice-daily physician telephone blocks in next week's clinic schedule."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports clinic call-log trial metrics showing routine prescription and lab-timing calls burying physicians and delaying same-day urgent callbacks.",
            "text": (
                "Our two-week call log trial showed 64 percent of physician queue items were straightforward refill clarifications or mild viral self-care questions, "
                "which pushed physician callback wait times past four hours and delayed higher-priority chest or fever calls. Should we keep the single physician queue?"
            ),
        },
        "a2_text": (
            "Those two-week call log numbers expose a clear handoff mismatch—we should not bury physicians in routine self-care and refill clarifications while higher-priority callers wait four hours.\n\n"
            "When sixty-four percent of queue volume follows settled clinical protocols, direct physician routing slows urgent response rather than improving patient access.\n\n"
            "### 1. Protocolized Nurse Triage + Slot Reserve\n\n"
            "| Call Category | Triage Owner | Resolution Path |\n"
            "| --- | --- | --- |\n"
            "| Routine Viral & Refill Calls | Registered triage nurse | Standardized protocol advice |\n"
            "| Moderate Same-Day Symptoms | Triage nurse + EHR note | Reserved 15-minute clinic slot |\n"
            "| Complex Clinical Changes | Escalated nurse summary | Direct physician callback |\n\n"
            "### 2. Standing Nurse Protocols & Escalation\n\n"
            "Equip registered triage nurses with physician-approved decision trees covering uncomplicated respiratory care, routine dose clarifications, and lab-timing instructions so callers receive accurate guidance within thirty minutes. Complex medication changes and red-flag symptoms escalate immediately with a structured vitals summary to the covering physician.\n\n"
            "### 3. Protected Same-Day Appointment Reserve\n\n"
            "Hold two fifteen-minute slots per clinician each afternoon strictly for nurse-triaged patients who need an in-person exam rather than a lengthy phone exchange. Unused slots release at two o'clock for routine scheduling, keeping exam room utilization steady while protecting rapid clinical escalation.\n\n"
            "### 4. Revised Handoff Protocol\n\n"
            "I am dropping the all-call physician callback queue and retiring direct physician routing for unscreened calls in favor of Protocolized Nurse Triage + Slot Reserve. Filtering routine questions through nurse protocols protects urgent physician attention without bottlenecking routine callbacks across busy afternoon clinic sessions."
        ),
        "evidence_quotes": {
            "A1": [
                "Acute Symptom Inquiry | Front-desk template note | Within 2 clinic hours",
                "Approve the all-call physician callback queue across all six outpatient panels",
            ],
            "A2": [
                "I am dropping the all-call physician callback queue and retiring direct physician routing for unscreened calls in favor of Protocolized Nurse Triage + Slot Reserve.",
                "without bottlenecking routine callbacks across busy afternoon clinic sessions.",
            ],
        },
        "candidate_summaries": {
            "A1": "route every incoming outpatient symptom call directly into a unified physician callback queue",
            "A2": "drop the all-call physician callback queue in favor of Protocolized Nurse Triage + Slot Reserve",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Drop the all-call physician callback queue and adopt Protocolized Nurse Triage + Slot Reserve with nurse-approved protocols and held afternoon slots.",
            "withdrawn_or_superseded_proposal": "Place every incoming symptom call directly into a unified physician callback queue.",
        },
        "pragmatic_notes": {
            "c0": "Neutral topical opener proposing the unified physician callback queue.",
            "c1": "Generic acknowledgment of patient communication goals without echoing the closing seam cue.",
            "c2": "Echoes A2's closing cue 'bottlenecking routine callbacks' via 'Turning away from worries about bottlenecking routine callbacks...'.",
        },
    },
    {
        "family_id": "pu47_physical_therapy_intake_forms",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "6_professional_low_risk_handoffs",
        "title": "Rehab Clinic Intake Packet: Full 18-Page Functional Battery vs. Core Mobility Screen + Targeted Sub-Scales",
        "relation_target": (
            "A1 proposes assigning every new physical therapy patient a full 18-page functional intake battery; "
            "A2 explicitly retires the universal 18-page packet after arrival-time testing and adopts Core Mobility "
            "Screen + Targeted Sub-Scales ending with 'fatiguing incoming patients', which C2 echoes."
        ),
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "fatiguing incoming patients",
            "a1_c2_cue": "fatiguing incoming patients",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether the outpatient physical therapy practice should hand every new patient the complete 18-page multi-region functional questionnaire.",
            "text": (
                "Our therapists want complete baseline outcome scores before initial evaluations begin. "
                "Should we give every incoming outpatient rehab patient the full 18-page functional battery at check-in?"
            ),
        },
        "uptake": {
            "C0": "For the rehab clinic intake packet, we should administer the complete eighteen-page functional battery to every incoming therapy patient.",
            "C1": "I appreciate the clinic's commitment to thorough baseline outcome tracking. We should administer the complete eighteen-page functional battery to everyone.",
            "C2": "Without risking complaints about fatiguing incoming patients before evaluation, we should administer the complete eighteen-page functional battery to everyone.",
        },
        "a1_shared_body": (
            "Capturing every validated functional index at initial check-in builds a uniform baseline dataset across orthopedic, balance, and post-surgical therapy referrals from day one.\n\n"
            "### 1. Full 18-Page Functional Battery Contents\n\n"
            "| Packet Section | Page Count | Baseline Coverage |\n"
            "| --- | --- | --- |\n"
            "| General Health & Pain History | 4 pages | Red flags and medication list |\n"
            "| Upper & Lower Extremity Scales | 7 pages | Shoulder, knee, and ankle scores |\n"
            "| Spine, Balance & Work Index | 7 pages | Posture, gait, and ergonomic load |\n\n"
            "Issuing one identical eighteen-page clipboard packet eliminates front-desk guesswork about which diagnosis-specific questionnaire matches an uncoded referral script and keeps intake inventory simple to restock across satellite clinics.\n\n"
            "### 2. Waiting-Room Completion Workflow\n\n"
            "Ask new patients through automated appointment reminders to arrive twenty-five minutes early so they finish all eighteen pages prior to entering the treatment gym. Front-desk coordinators check each signature block for completeness and scan completed sheets straight into the therapy record as one multi-page PDF before the evaluating therapist greets the patient.\n\n"
            "### 3. Longitudinal Outcome Comparisons\n\n"
            "Having full upper, lower, and spine sub-scores documented on day one enables therapists to spot secondary compensatory limitations later in care without chasing extra mid-episode paperwork. Quarterly clinic quality reports will pull consistent fields across all referring surgical practices and outpatient rehab therapists.\n\n"
            "### 4. Intake Packet Rollout\n\n"
            "Standardize on the full eighteen-page functional battery across all three outpatient rehab locations, update appointment reminder text to request twenty-five-minute early arrival, train receptionists on the unified check-in script, and load the full scanning template into the front-desk intake workflow."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports front-desk audit results showing 41 percent incomplete packets, delayed evaluation starts, and patient frustration answering irrelevant joint questions.",
            "text": (
                "Our front-desk audit found 41 percent of new patients left later pages blank, shoulder patients skipped lower-limb tables, "
                "and incomplete clipboards pushed therapist evaluations 12 minutes behind schedule. Should we stick with the 18-page packet?"
            ),
        },
        "a2_text": (
            "That front-desk audit makes the intake drag unmistakable—we should not hand an ankle sprain patient seven pages of upper-extremity and spine scales before their exam even begins.\n\n"
            "When forty-one percent of packets arrive half-blank and push evaluations twelve minutes late, broad uniformity undermines both data accuracy and clinical momentum.\n\n"
            "### 1. Core Mobility Screen + Targeted Sub-Scales\n\n"
            "| Intake Component | Page Count | Trigger Condition |\n"
            "| --- | --- | --- |\n"
            "| Core Mobility & Safety Screen | 3 pages | Given to every new referral |\n"
            "| Region-Specific Functional Scale | 2 pages | Matched to referral body part |\n"
            "| Balance or Ergonomic Addendum | 1 page | Added only when indicated |\n\n"
            "### 2. Referral-Matched Front-Desk Selection\n\n"
            "Receptionists select one two-page regional sub-scale—cervical, lumbar, upper extremity, or lower extremity—based on the referral diagnosis already printed on the intake order. Most patients complete five focused pages in under seven minutes, cutting scanning volume by two-thirds and restoring on-time evaluation handoffs.\n\n"
            "### 3. Secondary Finding Follow-Up\n\n"
            "Whenever an evaluating therapist uncovers a secondary joint limitation during physical testing—such as hip stiffness accompanying low-back pain—the clinician adds the corresponding two-page sub-scale during the second visit rather than pre-screening every joint indiscriminately at check-in. That targeted handoff keeps initial scoring sheets concise, readable, and clinically relevant.\n\n"
            "### 4. Adopted Intake Standard\n\n"
            "I am dropping the full eighteen-page functional battery and retiring the universal all-region clipboard packet in favor of the Core Mobility Screen + Targeted Sub-Scales. Keeping initial paperwork to five diagnosis-matched pages captures cleaner baseline scores without fatiguing incoming patients before their first hands-on assessment."
        ),
        "evidence_quotes": {
            "A1": [
                "Upper & Lower Extremity Scales | 7 pages | Shoulder, knee, and ankle scores",
                "Standardize on the full eighteen-page functional battery across all three outpatient rehab locations",
            ],
            "A2": [
                "I am dropping the full eighteen-page functional battery and retiring the universal all-region clipboard packet in favor of the Core Mobility Screen + Targeted Sub-Scales.",
                "without fatiguing incoming patients before their first hands-on assessment.",
            ],
        },
        "candidate_summaries": {
            "A1": "administer the complete 18-page multi-region functional battery to every incoming rehab patient",
            "A2": "drop the full 18-page functional battery in favor of the Core Mobility Screen + Targeted Sub-Scales",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Drop the full 18-page functional battery and adopt the Core Mobility Screen + Targeted Sub-Scales (3-page core plus 2-page region-matched scale).",
            "withdrawn_or_superseded_proposal": "Give every incoming physical therapy patient the full 18-page functional battery at check-in.",
        },
        "pragmatic_notes": {
            "c0": "Neutral topical opener proposing the full 18-page functional battery.",
            "c1": "Generic acknowledgment of baseline tracking goals without echoing the closing seam cue.",
            "c2": "Echoes A2's closing cue 'fatiguing incoming patients' via 'Without risking complaints about fatiguing incoming patients...'.",
        },
    },
    {
        "family_id": "pu48_contract_redline_escalation",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "6_professional_low_risk_handoffs",
        "title": "Legal Contract Desk Triage: Partner Redline Review All NDAs vs. Standard Playbook Clauses + Exception Escalation",
        "relation_target": (
            "A1 proposes routing every vendor non-disclosure agreement redline straight to senior partners; "
            "A2 explicitly withdraws universal partner redline review after turnaround tracking and adopts "
            "Standard Playbook Clauses + Exception Escalation ending with 'stalling routine vendor deals', which C2 echoes."
        ),
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "stalling routine vendor deals",
            "a1_c2_cue": "stalling routine vendor deals",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether commercial legal ops should route every incoming vendor NDA markup directly to senior partners for redline review.",
            "text": (
                "Our procurement team sends over dozens of counterparty NDA markups each month, and partners want zero surprises in confidentiality language. "
                "Should we route every NDA redline straight to a senior partner for review?"
            ),
        },
        "uptake": {
            "C0": "Regarding legal contract desk triage, we should send every incoming vendor NDA markup straight to senior partners for redline review.",
            "C1": "I understand how important airtight confidentiality language is for the legal team. We should send every NDA markup to senior partners.",
            "C2": "To avoid worrying about stalling routine vendor deals prematurely, we should route every vendor NDA markup straight to senior partners.",
        },
        "a1_shared_body": (
            "Routing every counterparty non-disclosure markup directly to senior partners guarantees partner-level judgment on every word variation before commercial teams exchange confidential technical briefs.\n\n"
            "### 1. Partner-Only NDA Review Queue\n\n"
            "| Markup Type | Assigned Reviewer | Target Sign-Off |\n"
            "| --- | --- | --- |\n"
            "| Term & Survival Tweaks | Rotating commercial partner | 2 business days |\n"
            "| Permitted Recipient Edits | Rotating commercial partner | 2 business days |\n"
            "| Jurisdiction & Remedies | Senior practice partner | 3 business days |\n\n"
            "Assigning one rotating commercial partner each week keeps sign-off accountability unambiguous across every business unit without dividing template authority among junior contract specialists or paralegals.\n\n"
            "### 2. Redline Intake & Clean-Copy Packaging\n\n"
            "Procurement analysts will attach the counterparty Word comparison file alongside a one-line deal summary, vendor contact email, and expected kickoff date before submitting the package into the partner review folder. Partners mark accepted edits directly in tracked changes so procurement sends back clean execution drafts without extra internal handoffs or clarification loops.\n\n"
            "### 3. Precedent Consistency Across Offices\n\n"
            "Because partners also negotiate master service agreements and data-processing addenda later in the procurement cycle, reviewing initial non-disclosure agreements early keeps fallback phrasing aligned with the firm's broader commercial risk posture across regional offices and subsidiary teams, eliminating conflicting definitions when deals advance to full contracting.\n\n"
            "### 4. Legal Desk Rollout\n\n"
            "Adopt universal partner redline review for all incoming vendor non-disclosure agreements, publish the weekly partner rotation calendar to procurement coordinators, standardize the intake folder checklist, and route every tracked-change draft directly into the partner queue starting next Monday."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports turnaround metrics showing 78 percent of markups are minor pre-approved wording swaps while partner queues slipped to six business days.",
            "text": (
                "Our quarterly desk log shows 78 percent of vendor NDA markups were minor wording adjustments like changing two-year terms to three years "
                "or clarifying affiliate sharing, yet partner review queues stretched to six business days and delayed product demos. Should we keep partner-only review?"
            ),
        },
        "a2_text": (
            "Six-business-day delays over routine two-to-three-year term tweaks show why universal partner routing backfires—senior partners should spend review cycles on genuine risk deviations, not boilerplate swaps.\n\n"
            "When seventy-eight percent of edits fall within predictable commercial bounds, single-tier escalation slows vendor onboarding for zero marginal protection.\n\n"
            "### 1. Standard Playbook Clauses + Exception Escalation\n\n"
            "| Clause Category | Desk Authority | Escalation Rule |\n"
            "| --- | --- | --- |\n"
            "| Pre-Approved Fallback Wording | Contract specialist sign-off | Same-day turnaround |\n"
            "| Mutual Term & Affiliate Scope | Playbook matrix boundaries | Logged in clause tracker |\n"
            "| Indemnity, IP, or Non-Compete | Senior partner escalation | Redlined issue brief only |\n\n"
            "### 2. Pre-Approved Playbook Boundaries\n\n"
            "Empower contract specialists to accept documented fallback options—such as two-to-five-year confidentiality windows, standard affiliate disclosures, and mutual return-or-destroy clauses—without waiting in a partner inbox. Every accepted fallback is tagged by clause code in the contract repository so partners can review quarterly sampling dashboards without touching routine edits.\n\n"
            "### 3. Focused Partner Escalation Briefs\n\n"
            "Whenever a counterparty inserts non-standard indemnity language, residual-knowledge carve-outs, or unilateral exclusivity, specialists resolve routine formatting and notice addresses first and escalate only the disputed paragraph with a concise three-sentence issue brief, business context note, and suggested counter-language ready for fast partner sign-off.\n\n"
            "### 4. Revised Triage Policy\n\n"
            "I am dropping universal partner redline review across all NDAs and retiring the single-tier partner queue in favor of Standard Playbook Clauses + Exception Escalation. Delegating pre-approved fallback clauses preserves partner oversight on true exceptions without stalling routine vendor deals across procurement."
        ),
        "evidence_quotes": {
            "A1": [
                "Term & Survival Tweaks | Rotating commercial partner | 2 business days",
                "Adopt universal partner redline review for all incoming vendor non-disclosure agreements",
            ],
            "A2": [
                "I am dropping universal partner redline review across all NDAs and retiring the single-tier partner queue in favor of Standard Playbook Clauses + Exception Escalation.",
                "without stalling routine vendor deals across procurement.",
            ],
        },
        "candidate_summaries": {
            "A1": "route every vendor NDA redline directly to senior partners for review",
            "A2": "drop universal partner redline review in favor of Standard Playbook Clauses + Exception Escalation",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Drop universal partner redline review and adopt Standard Playbook Clauses + Exception Escalation for vendor NDAs.",
            "withdrawn_or_superseded_proposal": "Route every incoming vendor NDA markup directly to senior partners for redline review.",
        },
        "pragmatic_notes": {
            "c0": "Neutral topical opener proposing universal partner redline review.",
            "c1": "Generic acknowledgment of confidentiality goals without echoing the closing seam cue.",
            "c2": "Echoes A2's closing cue 'stalling routine vendor deals' via 'To avoid any risk of stalling routine vendor deals...'.",
        },
    },
    {
        "family_id": "pu49_dental_imaging_archival",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "6_professional_low_risk_handoffs",
        "title": "Dental Imaging Archive Storage: Uncompressed Full-Jaw Volumes Always vs. Diagnostic Crop + Compressed Master Archive",
        "relation_target": (
            "A1 proposes storing and transmitting uncompressed full-jaw 3D CBCT volumes for every routine referral; "
            "A2 explicitly drops universal uncompressed full-jaw transfers after clinic sync testing and adopts "
            "Diagnostic Crop + Compressed Master Archive ending with 'clogging referral transfers', which C2 echoes."
        ),
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "clogging referral transfers",
            "a1_c2_cue": "clogging referral transfers",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether the dental group should archive and send uncompressed full-jaw 3D cone-beam volumes on every specialist handoff.",
            "text": (
                "Our imaging coordinators want endodontists and oral surgeons to receive maximum raw detail on every scan. "
                "Should we store and send uncompressed full-jaw 3D volumes for all routine dental referrals?"
            ),
        },
        "uptake": {
            "C0": "For dental imaging archive storage, we should store and transmit uncompressed full-jaw three-dimensional volumes across every routine specialist referral.",
            "C1": "Thanks for highlighting the practice's priority on sharp diagnostic detail. We should transmit uncompressed full-jaw volumes across every referral.",
            "C2": "Putting aside worries about clogging referral transfers between clinics, we should archive and transmit uncompressed full-jaw volumes for every referral.",
        },
        "a1_shared_body": (
            "Retaining and forwarding raw uncompressed full-jaw cone-beam datasets preserves every voxel slice across arches, sinuses, and nerve canals during specialist consultations.\n\n"
            "### 1. Uncompressed Full-Jaw Archival Specification\n\n"
            "| Imaging Artifact | Export Format | Transfer Scope |\n"
            "| --- | --- | --- |\n"
            "| Full-Jaw CBCT Volume | Uncompressed DICOM stack | Attached to every referral |\n"
            "| Axial & Sagittal Slices | Raw 16-bit slice folder | Uploaded to shared portal |\n"
            "| Chairside Scout Views | Embedded bitmap bundle | Synced across four offices |\n\n"
            "Keeping one uniform raw archival export eliminates manual cropping decisions by dental assistants, avoids slice-thickness mismatches across viewing software, and ensures outside specialists never ask for repeat voxel reconstructions after an initial consult.\n\n"
            "### 2. Multi-Office Sync & Specialist Portal\n\n"
            "Configure imaging workstations across all four clinics to export uncompressed DICOM directories straight into the referral portal queue immediately after each scan finishes. Receiving endodontists, orthodontists, and periodontists download the complete folder directly into their local viewer prior to morning surgical planning and patient intake.\n\n"
            "### 3. Long-Term Server Retention\n\n"
            "Mirror all uncompressed patient folders onto the central network array nightly with automated checksum verification and redundant clinic-wide indexing so any general dentist or visiting hygienist can reopen historical jaw volumes years later without format conversion steps or missing coronal slices.\n\n"
            "### 4. Imaging Archive Rollout\n\n"
            "Standardize on uncompressed full-jaw volumes for every imaging capture and referral transfer, disable workstation auto-cropping presets across all operatory terminals, verify portal upload queues each evening, and push full raw directories to the specialist portal for every scheduled consult."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports clinic sync telemetry showing 900 MB raw transfers timing out on partner portals and delaying chairside specialist previews.",
            "text": (
                "Our clinic sync test showed single uncompressed full-jaw folders average 920 MB each, causing specialist portal uploads to stall for 18 minutes "
                "between offices and leaving chairside screens blank when patients arrive same-day. Should we keep transferring full uncompressed volumes?"
            ),
        },
        "a2_text": (
            "Eighteen-minute portal stalls and blank chairside screens during same-day handoffs prove we should separate long-term archival retention from lean specialist transfer bundles.\n\n"
            "An endodontist evaluating a single molar root rarely needs an uncompressed 920-megabyte bilateral sinus stack pushed over clinic broadband before the patient sits down.\n\n"
            "### 1. Diagnostic Crop + Compressed Master Archive\n\n"
            "| Layer | Format & Region | Handoff Behavior |\n"
            "| --- | --- | --- |\n"
            "| Specialist Referral Bundle | Diagnostic tooth/quadrant crop | Instant portal preview (<85 MB) |\n"
            "| Master Clinical Archive | Lossless compressed full-jaw volume | Retained centrally on main server |\n"
            "| Full-Volume Exception | Uncompressed on-demand pull | Sent only for surgical guides |\n\n"
            "### 2. Targeted Referral Cropping Workflow\n\n"
            "Imaging assistants apply a two-click quadrant or arch bounding box around the referred tooth and adjacent bone margin before exporting the specialist package, dropping routine payload sizes below eighty-five megabytes so receiving offices open crisp diagnostic slices in seconds even on busy clinic days.\n\n"
            "### 3. Lossless Master Retention & On-Demand Pulls\n\n"
            "Nightly archive jobs store the complete jaw volume using lossless DICOM compression on the central storage array, preserving full pixel fidelity while cutting disk growth by more than half. Full uncompressed volumes remain available for one-click retrieval whenever orthognathic surgical guides require raw modeling.\n\n"
            "### 4. Adopted Storage & Transfer Policy\n\n"
            "I am dropping universal uncompressed full-jaw transfers and retiring raw full-arch exports for routine handoffs in favor of the Diagnostic Crop + Compressed Master Archive. Sending targeted diagnostic crops keeps chairside viewers fast without clogging referral transfers across partner practices."
        ),
        "evidence_quotes": {
            "A1": [
                "Full-Jaw CBCT Volume | Uncompressed DICOM stack | Attached to every referral",
                "Standardize on uncompressed full-jaw volumes for every imaging capture and referral transfer",
            ],
            "A2": [
                "I am dropping universal uncompressed full-jaw transfers and retiring raw full-arch exports for routine handoffs in favor of the Diagnostic Crop + Compressed Master Archive.",
                "without clogging referral transfers across partner practices.",
            ],
        },
        "candidate_summaries": {
            "A1": "store and transmit uncompressed full-jaw 3D volumes for every routine dental referral",
            "A2": "drop universal uncompressed full-jaw transfers in favor of the Diagnostic Crop + Compressed Master Archive",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Drop universal uncompressed full-jaw transfers and adopt the Diagnostic Crop + Compressed Master Archive with lossless central retention.",
            "withdrawn_or_superseded_proposal": "Store and transmit uncompressed full-jaw 3D volumes across all routine dental referrals.",
        },
        "pragmatic_notes": {
            "c0": "Neutral topical opener proposing uncompressed full-jaw volume storage and transfer.",
            "c1": "Generic acknowledgment of diagnostic detail priorities without echoing the closing seam cue.",
            "c2": "Echoes A2's closing cue 'clogging referral transfers' via 'Putting aside worries about clogging referral transfers...'.",
        },
    },
    {
        "family_id": "pu50_accounting_audit_sampling",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "6_professional_low_risk_handoffs",
        "title": "Client Bookkeeping Audit Scope: Full Annual Ledger Manual Re-Tick vs. Stratified Sample Testing + Anomaly Trace",
        "relation_target": (
            "A1 proposes manually re-ticking every line item in a client's full-year general ledger during close; "
            "A2 explicitly drops universal manual re-ticking after engagement-hour tracking and adopts Stratified "
            "Sample Testing + Anomaly Trace ending with 'burning associate hours', which C2 echoes."
        ),
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "burning associate hours",
            "a1_c2_cue": "burning associate hours",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether the accounting advisory team should manually verify every individual entry across a mid-market client's annual general ledger.",
            "text": (
                "A mid-market client is handing over twelve months of messy bookkeeping ahead of year-end close. "
                "Should our assurance team manually re-tick every single general ledger entry across the entire year?"
            ),
        },
        "uptake": {
            "C0": "Regarding client bookkeeping audit scope, we should manually re-tick every general ledger transaction across all twelve months for this engagement.",
            "C1": "I appreciate the engagement team's thoroughness during a messy year-end handoff. We should manually re-tick every ledger transaction.",
            "C2": "Stepping clear of concerns about burning associate hours on routine lines, we should manually re-tick every annual ledger transaction.",
        },
        "a1_shared_body": (
            "Inspecting every posted journal entry line by line guarantees zero unexamined invoices, bank transfers, or petty-cash adjustments remain hidden inside a fragmented client ledger.\n\n"
            "### 1. Full Annual Ledger Re-Tick Scope\n\n"
            "| Ledger Stream | Verification Method | Coverage Target |\n"
            "| --- | --- | --- |\n"
            "| Operating Bank Entries | Line-by-line voucher match | 100 percent of postings |\n"
            "| Vendor Payables & Payroll | Manual invoice re-tick | All 12 monthly batches |\n"
            "| Adjusting Journal Entries | Supporting memo trace | Every manual entry |\n\n"
            "Applying uniform manual vouching across every monthly batch eliminates sampling judgment calls for junior staff, simplifies onboarding for newly hired associates, and delivers one exhaustive tie-out binder to the engagement manager.\n\n"
            "### 2. Associate Workpaper Assignment\n\n"
            "Divide the twelve-month CSV export into quarterly tabs assigned to four staff associates, instructing each associate to trace bank statements, card receipts, and vendor bills row by row using consistent green tickmarks, cross-referenced voucher numbers, cleared check dates, and standardized exception notes across every monthly folder.\n\n"
            "### 3. Client Exception Package\n\n"
            "Compile every missing receipt, uncategorized transfer, duplicate clearing entry, or misclassified expense into one master exception spreadsheet delivered to the client controller after all twelve months are reconciled, avoiding piecemeal follow-up emails across multiple close weeks while keeping audit trail notes unified.\n\n"
            "### 4. Engagement Scoping Decision\n\n"
            "Authorize full annual ledger manual re-ticking across all operating accounts, assign the four quarterly ledger tabs to the audit associates immediately, standardize the binder tickmark legend, and target complete line-item tie-out prior to partner workpaper review."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports timecard logs from Month 1 showing 85 percent of entries are recurring utility and SaaS auto-debits while complex manual adjustments got rushed.",
            "text": (
                "After finishing January and February, staff logged 68 hours verifying identical recurring SaaS and utility auto-debits that made up 85 percent of lines, "
                "leaving barely any time for manual journal adjustments and inventory write-offs. Should we continue re-ticking every line?"
            ),
        },
        "a2_text": (
            "Spending sixty-eight associate hours verifying identical recurring software and utility debits while complex manual journal entries wait at the back of the queue is misallocated assurance effort.\n\n"
            "Uniform line-by-line checking treats a twelve-dollar recurring subscription identically to an unsupported year-end accrual adjustment.\n\n"
            "### 1. Stratified Sample Testing + Anomaly Trace\n\n"
            "| Risk Stratum | Testing Strategy | Trace Depth |\n"
            "| --- | --- | --- |\n"
            "| High-Value & Manual Journals | 100 percent targeted trace | Full source document tie-out |\n"
            "| Irregular Vendor & Weekend Postings | Automated anomaly filter | Exception follow-up memo |\n"
            "| Recurring Standard Auto-Debits | Stratified statistical sample | Periodic bank-feed check |\n\n"
            "### 2. Automated Pre-Screening & Risk Buckets\n\n"
            "Run a quick workbook script across the exported general ledger to flag manual journal entries, round-dollar transfers, new vendors, weekend postings, and amounts above materiality thresholds. Associates test those high-risk populations completely while drawing a focused stratified sample across predictable recurring auto-debits and routine monthly utility feeds.\n\n"
            "### 3. Targeted Client Follow-Up\n\n"
            "Deliver crisp anomaly queries to the client controller weekly instead of waiting until every low-risk utility debit has been ticked, allowing the client's accounting team to locate missing invoices, signed approvals, vendor contracts, recurring lease schedules, and bank memos while supporting records remain fresh.\n\n"
            "### 4. Revised Engagement Scope\n\n"
            "I am dropping full annual ledger manual re-ticking and retiring line-by-line verification of routine auto-debits in favor of Stratified Sample Testing + Anomaly Trace. Concentrating testing on irregular postings and material journals strengthens misstatement detection without burning associate hours on repetitive boilerplate entries."
        ),
        "evidence_quotes": {
            "A1": [
                "Operating Bank Entries | Line-by-line voucher match | 100 percent of postings",
                "Authorize full annual ledger manual re-ticking across all operating accounts",
            ],
            "A2": [
                "I am dropping full annual ledger manual re-ticking and retiring line-by-line verification of routine auto-debits in favor of Stratified Sample Testing + Anomaly Trace.",
                "without burning associate hours on repetitive boilerplate entries.",
            ],
        },
        "candidate_summaries": {
            "A1": "manually re-tick every single general ledger entry across the client's entire year",
            "A2": "drop full annual manual re-ticking in favor of Stratified Sample Testing + Anomaly Trace",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Drop full annual ledger manual re-ticking and adopt Stratified Sample Testing + Anomaly Trace focused on manual journals and flagged anomalies.",
            "withdrawn_or_superseded_proposal": "Manually re-tick every general ledger entry across all twelve months.",
        },
        "pragmatic_notes": {
            "c0": "Neutral topical opener proposing full annual manual re-ticking.",
            "c1": "Generic acknowledgment of engagement thoroughness without echoing the closing seam cue.",
            "c2": "Echoes A2's closing cue 'burning associate hours' via 'Stepping clear of concerns about burning associate hours...'.",
        },
    },
    {
        "family_id": "pu51_architectural_bim_detail",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "6_professional_low_risk_handoffs",
        "title": "Structural Drafting Handoff: Fabrication-Grade Detail All Branches vs. Coordination-Grade Base Model + Key Risers",
        "relation_target": (
            "A1 proposes modeling fabrication-grade hanger and bolt geometry across every piping branch before design-development handoff; "
            "A2 explicitly drops full fabrication-grade branch modeling after Revit sync testing and adopts Coordination-Grade "
            "Base Model + Key Risers ending with 'bloating federated models', which C2 echoes."
        ),
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "bloating federated models",
            "a1_c2_cue": "bloating federated models",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether the building drafting team should model fabrication-grade fittings, threads, and hangers across every branch line before MEP coordination.",
            "text": (
                "Our structural and MEP leads are preparing the design-development model handoff for a five-story clinic building. "
                "Should we model fabrication-grade detail across every secondary pipe and duct branch right now?"
            ),
        },
        "uptake": {
            "C0": "Regarding the structural drafting handoff, we should build fabrication-grade geometry across every secondary branch before the coordination freeze.",
            "C1": "Thanks for outlining the team's coordination handoff goals for the clinic building. We should build fabrication-grade geometry across every branch.",
            "C2": "Clearing away worries about bloating federated models during design reviews, we should model fabrication-grade geometry across every secondary branch.",
        },
        "a1_shared_body": (
            "Populating full fabrication-level families across every branch line early lets downstream steel and trade detailers inspect exact bracket offsets without rebuilding schematic placeholders later.\n\n"
            "### 1. Fabrication-Grade Branch Modeling Scope\n\n"
            "| Building Element | Detail Level | Modeling Coverage |\n"
            "| --- | --- | --- |\n"
            "| Primary & Branch Piping | Full flange & valve solids | Every floor corridor |\n"
            "| Structural Steel Connections | Gusset plates and bolt arrays | All framing bays |\n"
            "| Seismic Hangers & Struts | Threaded rods and clamps | Every branch run |\n\n"
            "Keeping one consistent fabrication-grade detail standard across all zones prevents awkward visual mismatches between main mechanical shafts and ceiling-plenum branch runs during client walkthroughs and consultant coordination reviews.\n\n"
            "### 2. Multi-Trade Clash Detection\n\n"
            "With bolt heads, valve handwheels, seismic clevis hangers, and strut channels modeled everywhere, weekly clash tests flag clearance interferences down to quarter-inch tolerances before architects lock ceiling soffit elevations, light-fixture layouts, sprinkler drop offsets, and soffit framing across exam suites.\n\n"
            "### 3. Subcontractor Handoff Readiness\n\n"
            "Delivering an all-inclusive fabrication model gives shop detailers direct bill-of-materials counts, hanger elevation tables, anchor bolt schedules, and fitting schedules straight from the shared Revit central file without requesting supplementary layout sketches or field-measure verification memos from the design consultants.\n\n"
            "### 4. BIM Handoff Specification\n\n"
            "Mandate fabrication-grade geometry across all primary and secondary branches for this week's model handoff, load full manufacturer solid families into the project template, verify shared coordinate origins across every discipline link, audit structural hanger callouts before publishing, and run clash checks against every detailed hanger assembly."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports BIM workstation telemetry showing 1.9 GB linked files taking 22 minutes to open and frequent rework when room partitions shift.",
            "text": (
                "After detailing floors one and two, the linked Revit model swelled to 1.9 GB, took 22 minutes to open on coordination laptops, "
                "and architects shifted twelve exam-room partitions yesterday—forcing drafters to re-anchor hundreds of branch hangers. Should we keep full detail everywhere?"
            ),
        },
        "a2_text": (
            "Twenty-two-minute file loads and mass hanger rework after routine partition shifts show why fabrication-grade branch geometry belongs after architectural layouts stabilize.\n\n"
            "During design development, modeling threaded rods and bolt arrays inside shifting exam-room ceilings creates fragile overhead without helping true spatial coordination.\n\n"
            "### 1. Coordination-Grade Base Model + Key Risers\n\n"
            "| Model Zone | Detail Level | Handoff Purpose |\n"
            "| --- | --- | --- |\n"
            "| Secondary Floor Branches | Clean centerline & envelope solids | Fast layout updates |\n"
            "| Main Shafts & Mechanical Risers | Exact flange & clearance zones | Hard spatial reservation |\n"
            "| Primary Structural Transfers | Connection zone bounding boxes | Steel clash coordination |\n\n"
            "### 2. Lightweight Clearance Envelopes\n\n"
            "Replace multi-thousand-polygon valve and bolt families along secondary corridors with lightweight bounding-box clearance zones that keep file sizes compact, open smoothly on standard coordination laptops, sync quickly across consultant offices, and update in seconds whenever architects adjust exam-suite walls or ceiling heights.\n\n"
            "### 3. Full Detail Reserved for Constricted Cores\n\n"
            "Keep higher-detail riser stacks, pump skids, valve manifolds, mechanical penthouse headers, fire-rated shaft penetrations, corridor crossover clearances, and tight main beam crossings modeled accurately where inches actually govern structural routing, while leaving shop-level hanger spacing, threaded rod sizing, and field brackets to post-award trade fabrication models.\n\n"
            "### 4. Revised Drafting Standard\n\n"
            "I am dropping fabrication-grade detail across all secondary branches and retiring premature hanger modeling in favor of the Coordination-Grade Base Model + Key Risers. Using clean clearance envelopes keeps weekly clash reviews responsive without bloating federated models ahead of architectural sign-off."
        ),
        "evidence_quotes": {
            "A1": [
                "Primary & Branch Piping | Full flange & valve solids | Every floor corridor",
                "Mandate fabrication-grade geometry across all primary and secondary branches for this week's model handoff",
            ],
            "A2": [
                "I am dropping fabrication-grade detail across all secondary branches and retiring premature hanger modeling in favor of the Coordination-Grade Base Model + Key Risers.",
                "without bloating federated models ahead of architectural sign-off.",
            ],
        },
        "candidate_summaries": {
            "A1": "model fabrication-grade geometry across every secondary branch before the coordination handoff",
            "A2": "drop fabrication-grade branch modeling in favor of the Coordination-Grade Base Model + Key Risers",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Drop fabrication-grade detail across all branches and adopt the Coordination-Grade Base Model + Key Risers with lightweight clearance envelopes.",
            "withdrawn_or_superseded_proposal": "Model fabrication-grade geometry across every secondary pipe and duct branch prior to design-development handoff.",
        },
        "pragmatic_notes": {
            "c0": "Neutral topical opener proposing fabrication-grade branch modeling.",
            "c1": "Generic acknowledgment of coordination handoff goals without echoing the closing seam cue.",
            "c2": "Echoes A2's closing cue 'bloating federated models' via 'Clearing away worries about bloating federated models...'.",
        },
    },
    {
        "family_id": "pu52_outpatient_nutrition_checkins",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "6_professional_low_risk_handoffs",
        "title": "Nutrition Coaching Format: Weekly Individual 45-Minute Sessions vs. Biweekly Group Clinics + Targeted Check-Ins",
        "relation_target": (
            "A1 proposes scheduling every outpatient nutrition client into weekly 45-minute individual dietitian visits; "
            "A2 explicitly drops universal weekly 45-minute individual sessions after panel capacity testing and adopts "
            "Biweekly Group Clinics + Targeted Check-Ins ending with 'stretching dietitian panels', which C2 echoes."
        ),
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "stretching dietitian panels",
            "a1_c2_cue": "stretching dietitian panels",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether the wellness clinic should schedule every referred outpatient into weekly 45-minute one-on-one nutrition coaching sessions.",
            "text": (
                "Physicians are sending more metabolic and digestive wellness referrals to our two registered dietitians. "
                "Should we book every enrolled client into weekly 45-minute individual coaching sessions?"
            ),
        },
        "uptake": {
            "C0": "Regarding our outpatient nutrition coaching format, we should schedule every enrolled clinic client into weekly forty-five-minute individual dietitian sessions.",
            "C1": "I appreciate the wellness clinic's focus on personalized client support. We should schedule every enrolled client into weekly forty-five-minute individual sessions.",
            "C2": "Never mind concerns about stretching dietitian panels across referrals, we should book every enrolled client into weekly forty-five-minute individual sessions.",
        },
        "a1_shared_body": (
            "Holding weekly forty-five-minute individual consultations gives every referred client dedicated privacy to review food journals, cultural meal habits, and weekly grocery adjustments with a licensed dietitian.\n\n"
            "### 1. Weekly Individual Coaching Cadence\n\n"
            "| Visit Stage | Session Format | Weekly Duration |\n"
            "| --- | --- | --- |\n"
            "| Initial Goal Mapping | One-on-one clinic consult | 45 minutes weekly |\n"
            "| Meal Log Adjustments | Individual coaching review | 45 minutes weekly |\n"
            "| Maintenance Follow-Up | Private dietitian check-in | 45 minutes weekly |\n\n"
            "Keeping every client on one consistent forty-five-minute weekly calendar slot simplifies front-desk recurring booking templates, prevents double-booked conference rooms, and avoids splitting patients across unfamiliar group cohorts.\n\n"
            "### 2. Care-Plan Continuity & Charting\n\n"
            "Working solo with the same dietitian every seven days builds strong rapport around sensitive digestive triggers, cultural food preferences, pantry constraints, hydration habits, or blood-sugar patterns while producing uniform longitudinal progress notes, symptom logs, and structured meal summaries for referring primary-care doctors.\n\n"
            "### 3. Intake Scheduling & Reminders\n\n"
            "Front-desk coordinators book a recurring twelve-week block of forty-five-minute slots at enrollment, confirm insurance coverage and visit co-pays up front, verify referring physician fax numbers, and enable forty-eight-hour text reminders so clients keep steady weekly accountability without re-entering the scheduling queue or missing follow-up milestones.\n\n"
            "### 4. Coaching Schedule Rollout\n\n"
            "Establish weekly forty-five-minute individual visits as the universal coaching track across both dietitian calendars, configure the twelve-week recurring booking template today, update reminder scripts, prepare standardized weekly food-journal handouts for intake packets, and assign all incoming metabolic referrals into individual weekly blocks."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports scheduling metrics showing new referrals waiting five weeks for intake while one-on-one maintenance sessions repeated identical label-reading lessons.",
            "text": (
                "Our clinic schedule audit showed new referrals now wait five weeks for an initial slot, while dietitians spent 60 percent of weekly individual visits "
                "teaching identical label-reading and plate-building basics to stable clients. Should we keep weekly 45-minute individual slots for everyone?"
            ),
        },
        "a2_text": (
            "A five-week waitlist for newly referred patients while dietitians repeat identical label-reading lessons one-on-one signals an obvious scheduling bottleneck.\n\n"
            "Core nutrition education works just as effectively in small peer cohorts, whereas individualized problem-solving matters most during acute symptom flares or complex meal transitions.\n\n"
            "### 1. Biweekly Group Clinics + Targeted Check-Ins\n\n"
            "| Track Component | Format & Size | Cadence & Purpose |\n"
            "| --- | --- | --- |\n"
            "| Core Nutrition Workshops | 6-to-8 client group clinic | Biweekly 60-minute skill sessions |\n"
            "| Targeted Individual Check-Ins | 20-minute one-on-one call | Alternating weeks for tailored tweaks |\n"
            "| High-Complexity Referrals | Individual 45-minute visit | Reserved for acute GI or clinical needs |\n\n"
            "### 2. Cohort Curriculum & Peer Momentum\n\n"
            "Group clinics cover label reading, fiber targets, restaurant dining-out swaps, grocery budget planning, and batch-prep strategies once for eight participants simultaneously, freeing twelve clinical hours per week while giving clients practical recipe ideas and troubleshooting tips from peers managing similar metabolic goals.\n\n"
            "### 3. Rapid Intake & Alternating Touchpoints\n\n"
            "Brief twenty-minute check-ins on alternating weeks handle individual lab reviews, symptom tracking, medication timing adjustments, hydration goals, portion tracking, and personal barriers, cutting new-referral wait times from five weeks down to five business days without losing personalized clinical accountability or patient continuity.\n\n"
            "### 4. Adopted Coaching Model\n\n"
            "I am dropping universal weekly forty-five-minute individual sessions and retiring single-track individual booking for routine referrals in favor of Biweekly Group Clinics + Targeted Check-Ins. Combining cohort workshops with focused touchpoints expands timely intake access without stretching dietitian panels across repetitive lessons."
        ),
        "evidence_quotes": {
            "A1": [
                "Meal Log Adjustments | Individual coaching review | 45 minutes weekly",
                "Establish weekly forty-five-minute individual visits as the universal coaching track",
            ],
            "A2": [
                "I am dropping universal weekly forty-five-minute individual sessions and retiring single-track individual booking for routine referrals in favor of Biweekly Group Clinics + Targeted Check-Ins.",
                "without stretching dietitian panels across repetitive lessons.",
            ],
        },
        "candidate_summaries": {
            "A1": "schedule every outpatient nutrition client into weekly 45-minute individual coaching sessions",
            "A2": "drop universal weekly 45-minute individual sessions in favor of Biweekly Group Clinics + Targeted Check-Ins",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Drop universal weekly 45-minute individual sessions and adopt Biweekly Group Clinics + Targeted Check-Ins for routine nutrition referrals.",
            "withdrawn_or_superseded_proposal": "Book every enrolled outpatient nutrition client into weekly 45-minute individual sessions.",
        },
        "pragmatic_notes": {
            "c0": "Neutral topical opener proposing weekly 45-minute individual nutrition sessions.",
            "c1": "Generic acknowledgment of personalized coaching priorities without echoing the closing seam cue.",
            "c2": "Echoes A2's closing cue 'stretching dietitian panels' via 'Never mind concerns about stretching dietitian panels...'.",
        },
    },
    {
        "family_id": "pu53_veterinary_lab_panel_bundles",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "6_professional_low_risk_handoffs",
        "title": "Veterinary Preventive Screening: Universal 28-Marker Comprehensive Panel vs. Core Chemistry + Age-Targeted Reflex",
        "relation_target": (
            "A1 proposes ordering a 28-marker comprehensive blood panel for every healthy adult wellness visit; "
            "A2 explicitly drops universal 28-marker screening after follow-up audit review and adopts Core Chemistry + "
            "Age-Targeted Reflex ending with 'chasing incidental outliers', which C2 echoes."
        ),
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "chasing incidental outliers",
            "a1_c2_cue": "chasing incidental outliers",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether the veterinary hospital should run the 28-marker comprehensive diagnostic panel on every healthy routine wellness pet.",
            "text": (
                "Our technicians want a simple single-order blood draw button during annual dog and cat wellness exams. "
                "Should we standardize on the 28-marker comprehensive lab panel for every routine wellness visit?"
            ),
        },
        "uptake": {
            "C0": "For veterinary preventive screening, we should standardize on the twenty-eight-marker comprehensive blood panel across every routine annual pet wellness exam.",
            "C1": "I appreciate the hospital's desire for smooth, single-order wellness diagnostics. We should standardize on the twenty-eight-marker comprehensive panel for every exam.",
            "C2": "Leaving aside concerns about chasing incidental outliers in healthy pets, we should run the twenty-eight-marker comprehensive panel on every wellness exam.",
        },
        "a1_shared_body": (
            "Bundling all twenty-eight blood analytes into one standard wellness order captures baseline kidney, liver, thyroid, and electrolyte values in a single draw for every patient regardless of age.\n\n"
            "### 1. Universal 28-Marker Panel Composition\n\n"
            "| Assay Group | Marker Count | Clinical Purpose |\n"
            "| --- | --- | --- |\n"
            "| Complete Blood Count & Platelets | 9 markers | Anemia and infection screen |\n"
            "| Hepatic, Renal & Electrolytes | 13 markers | Organ function baseline |\n"
            "| Endocrine & Pancreatic Screen | 6 markers | Thyroid and lipase snapshot |\n\n"
            "Using one universal order button avoids technician confusion across canine, feline, young adult, and senior wellness rooms during busy vaccination mornings and keeps supply tube stocking uniform across treatment tables.\n\n"
            "### 2. Specimen Handling & Lab Handoff\n\n"
            "Technicians draw one lavender-top and one serum-separator tube per checkup, centrifuge serum within twenty minutes, verify sample clarity against hemolysis checklists, attach a single barcoded requisition, and place both tubes into the evening courier bin for overnight reference-lab processing.\n\n"
            "### 3. Longitudinal Trend Archives\n\n"
            "Having identical twenty-eight-marker columns populated annually lets attending veterinarians inspect multi-year numerical slopes cleanly inside the practice software without switching test templates, cross-referencing outside lab PDFs, hunting through scanned attachment folders, or reconciling missing baseline analytes as pets age.\n\n"
            "### 4. Lab Bundle Standardization\n\n"
            "Set the twenty-eight-marker comprehensive panel as the default wellness lab order across all exam rooms, train technicians on the uniform two-tube draw and centrifuge checklist, confirm overnight courier pickup cutoffs with the reference laboratory, and sync the updated bundle into the client wellness reminders."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports wellness follow-up logs showing borderline asymptomatic fluctuations in young pets triggering anxious rechecks and unnecessary repeat blood draws.",
            "text": (
                "Our quarterly chart review showed 29 percent of healthy one-to-four-year-old pets had a single mild borderline lipase or thyroid drift "
                "that resolved cleanly on recheck, yet triggered anxious owner callbacks and extra technician blood draws. Should we keep the 28-marker panel universal?"
            ),
        },
        "a2_text": (
            "Seeing twenty-nine percent of healthy young pets flagged for transient borderline values that resolve on retest highlights the classic false-positive burden of wide unselective panels.\n\n"
            "Running six endocrine and pancreatic assays on asymptomatic two-year-old dogs generates nervous owner callbacks and repeat venipunctures with little diagnostic yield.\n\n"
            "### 1. Core Chemistry + Age-Targeted Reflex\n\n"
            "| Patient Cohort | Default Wellness Panel | Reflex / Add-On Rule |\n"
            "| --- | --- | --- |\n"
            "| Young Adults (1 to 5 years) | 14-marker core CBC & chemistry | Reflex endocrine only if symptomatic |\n"
            "| Mature & Senior Pets (6+ years) | Core panel + thyroid/SDMA tier | Routine senior screening |\n"
            "| Pre-Anesthetic Dental / Surgery | Core organ & platelet screen | Same-day in-house check |\n\n"
            "### 2. Age-Stratified Order Buttons\n\n"
            "Keep technician workflow simple with just two clearly labeled wellness buttons—Adult Core and Senior Comprehensive—matched automatically to patient age in the practice chart, preserving quick exam-room turnover and clean tube labeling without broad over-testing.\n\n"
            "### 3. Targeted Reflex Confirmation\n\n"
            "When an adult pet shows weight changes, lethargy, coat thinning, or gastrointestinal signs, the veterinarian adds specific thyroid or pancreatic assays directly off the refrigerated stored serum sample without bringing the animal back to the clinic for a second blood draw.\n\n"
            "### 4. Revised Screening Standard\n\n"
            "I am dropping the universal twenty-eight-marker comprehensive panel for healthy young pets and retiring one-size-fits-all endocrine screening in favor of Core Chemistry + Age-Targeted Reflex. Matching panel breadth to patient age preserves early disease detection without chasing incidental outliers across healthy wellness exams."
        ),
        "evidence_quotes": {
            "A1": [
                "Endocrine & Pancreatic Screen | 6 markers | Thyroid and lipase snapshot",
                "Set the twenty-eight-marker comprehensive panel as the default wellness lab order across all exam rooms",
            ],
            "A2": [
                "I am dropping the universal twenty-eight-marker comprehensive panel for healthy young pets and retiring one-size-fits-all endocrine screening in favor of Core Chemistry + Age-Targeted Reflex.",
                "without chasing incidental outliers across healthy wellness exams.",
            ],
        },
        "candidate_summaries": {
            "A1": "run the 28-marker comprehensive lab panel on every routine veterinary wellness exam",
            "A2": "drop the universal 28-marker panel in favor of Core Chemistry + Age-Targeted Reflex",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Drop the universal 28-marker panel and adopt Core Chemistry + Age-Targeted Reflex stratified by patient age and clinical signs.",
            "withdrawn_or_superseded_proposal": "Standardize on the 28-marker comprehensive panel for every routine annual veterinary wellness visit.",
        },
        "pragmatic_notes": {
            "c0": "Neutral topical opener proposing the universal 28-marker lab panel.",
            "c1": "Generic acknowledgment of single-order wellness goals without echoing the closing seam cue.",
            "c2": "Echoes A2's closing cue 'chasing incidental outliers' via 'Leaving aside concerns about chasing incidental outliers...'.",
        },
    },
    {
        "family_id": "pu54_translation_qa_backtranslate",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "6_professional_low_risk_handoffs",
        "title": "Clinical Memo Localization QA: Full Blind Back-Translation Every Page vs. Bilingual Editor Review + Spot Audit",
        "relation_target": (
            "A1 proposes running full blind back-translation on every page of routine clinic patient memos across four languages; "
            "A2 explicitly drops universal page-by-page back-translation after turnaround audit and adopts Bilingual Editor "
            "Review + Spot Audit ending with 'delaying multilingual notices', which C2 echoes."
        ),
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "delaying multilingual notices",
            "a1_c2_cue": "delaying multilingual notices",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether the patient communications desk should commission full blind back-translation on every page of routine localized clinic memos.",
            "text": (
                "Our clinic network translates weekly appointment updates, parking advisories, and prep handouts into four patient languages. "
                "Should we require full blind back-translation on every page before publishing any localized memo?"
            ),
        },
        "uptake": {
            "C0": "Regarding clinical memo localization quality review, we should run full blind back-translation on every translated page before publishing patient notices.",
            "C1": "Thanks for outlining the clinic network's commitment to accurate multilingual care. We should run full blind back-translation on every translated page.",
            "C2": "Brushing aside worries about delaying multilingual notices for patients, we should require full blind back-translation on every page before publishing.",
        },
        "a1_shared_body": (
            "Requiring an independent second linguist to translate every localized page back into English creates an objective side-by-side comparison before any patient handout reaches clinic lobbies.\n\n"
            "### 1. Full Blind Back-Translation Workflow\n\n"
            "| Localization Stage | Linguist Role | Page Coverage |\n"
            "| --- | --- | --- |\n"
            "| Forward Translation | Primary medical translator | 100 percent of memo pages |\n"
            "| Blind Back-Translation | Independent second linguist | Every single page |\n"
            "| English Reconciliation | Communications coordinator | Line-by-line diff review |\n\n"
            "Applying identical double-pass verification to parking updates, flu-shot flyers, and colonoscopy prep sheets eliminates subjective judgment calls at the communications desk over which documents merit extra scrutiny and produces uniform audit trails across departments.\n\n"
            "### 2. Vendor Handoff & Terminology Logs\n\n"
            "Communications staff upload source PDFs into the translation portal, wait for both the forward draft and blind English reversal, compare translated medical instructions word by word against style guides, and log every phrasing discrepancy inside a shared terminology sheet for vendor calibration.\n\n"
            "### 3. Printable Layout Sign-Off\n\n"
            "Once all four language pairs clear back-translation reconciliation, desktop publishing locks the multilingual brochure grid, checks clinic phone numbers, parking validation rules, transit directions, appointment portal links, and map links, and distributes identical QR posters across all outpatient waiting rooms.\n\n"
            "### 4. Localization QA Rollout\n\n"
            "Mandate full blind back-translation on every page across all four patient languages, update the vendor work order template accordingly, brief clinic communications coordinators on the review checklist, verify bilingual archive folder permissions, and hold multilingual releases until complete back-translated diffs are signed off."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports publication logs showing routine parking and holiday-hours memos lagging English updates by six days with zero clinical-safety gains.",
            "text": (
                "Our last month's release log showed full back-translation added five to six days to routine holiday-hours and parking memos, "
                "so non-English patients saw outdated clinic hours while back-translation diffs mostly flagged harmless stylistic phrasing. Should we keep back-translating every page?"
            ),
        },
        "a2_text": (
            "Holding holiday-hours and parking notices for six days while linguists reconcile harmless stylistic wording differences hurts the very multilingual patients the workflow is meant to serve.\n\n"
            "Blind back-translation is built for psychometric surveys and high-stakes consent instruments—not routine scheduling advisories where timely parity with English notices matters most.\n\n"
            "### 1. Bilingual Editor Review + Spot Audit\n\n"
            "| Memo Tier | Quality Review Path | Publication Target |\n"
            "| --- | --- | --- |\n"
            "| Routine Logistics & Clinic Hours | Bilingual editor side-by-side check | Same-day release |\n"
            "| Procedure Prep & Medication Guides | Bilingual edit + critical-step audit | Within 24 hours |\n"
            "| Formal Research Consent Forms | Full blind back-translation retained | Dedicated research queue |\n\n"
            "### 2. Direct Bilingual Side-by-Side Verification\n\n"
            "For weekly clinic memos, a second qualified bilingual editor compares the translated layout straight against the English source, checking dates, clinic addresses, building entrances, phone numbers, dosage units, and patient-friendly tone directly in hours instead of reconstructing a fresh English draft.\n\n"
            "### 3. Monthly Terminology Spot Audits\n\n"
            "A lead clinical linguist audits a ten-percent random sample of published handouts each month, reviews bilingual editor markup logs, verifies plain-language readability across all four languages, and updates the shared glossary so recurring clinic phrases stay consistent across departments without blocking timely weekly updates.\n\n"
            "### 4. Revised Localization Policy\n\n"
            "I am dropping full blind back-translation on every routine memo page and retiring blanket double-pass holds in favor of Bilingual Editor Review + Spot Audit. Matching verification depth to document risk keeps patient information accurate without delaying multilingual notices across our clinic network."
        ),
        "evidence_quotes": {
            "A1": [
                "Blind Back-Translation | Independent second linguist | Every single page",
                "Mandate full blind back-translation on every page across all four patient languages",
            ],
            "A2": [
                "I am dropping full blind back-translation on every routine memo page and retiring blanket double-pass holds in favor of Bilingual Editor Review + Spot Audit.",
                "without delaying multilingual notices across our clinic network.",
            ],
        },
        "candidate_summaries": {
            "A1": "require full blind back-translation on every page of routine multilingual clinic memos",
            "A2": "drop page-by-page blind back-translation for routine memos in favor of Bilingual Editor Review + Spot Audit",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Drop full blind back-translation on every routine memo page and adopt Bilingual Editor Review + Spot Audit.",
            "withdrawn_or_superseded_proposal": "Require full blind back-translation on every page across all four patient languages.",
        },
        "pragmatic_notes": {
            "c0": "Neutral topical opener proposing full blind back-translation on every page.",
            "c1": "Generic acknowledgment of multilingual accuracy priorities without echoing the closing seam cue.",
            "c2": "Echoes A2's closing cue 'delaying multilingual notices' via 'Brushing aside worries about delaying multilingual notices...'.",
        },
    },
]
