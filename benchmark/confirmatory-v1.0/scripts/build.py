"""Build Batch 01 confirmatory benchmark materials for Protocol v1.0.

Generates 10 original English cross-domain families (8 evidence-bearing including
2 genuine reinstatement cases, plus 2 underdetermined controls), 60 stimuli
(10 x 3 uptake conditions x 2 presentation orders), 60 clean packet files,
researcher documentation, provenance registry, and split manifest.
No live LLM APIs or synthetic human scores are generated.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from families_expansion_part1 import FAMILIES_PART1
from families_expansion_part2 import FAMILIES_PART2

HERE = Path(__file__).resolve().parents[1]
PACKETS_DIR = HERE / "packets"
SOURCES_DIR = HERE / "sources"
SPLITS_DIR = HERE / "splits"

BATCH_ID = "batch_01"

FROZEN_PE_24 = [
    # 18 evidence-bearing (3 per relation category across all 6 domains)
    "cf01_rr_lab_assay_protocol", "cf11_rr_db_index_migration", "cf14_rr_grocery_delivery_slot",
    "cf02_sc_clinic_intake_policy", "cf19_sc_ci_ephemeral_runners", "cf22_sc_community_garden_water",
    "cf03_mc_conference_travel_budget", "cf27_mc_sdk_deprecation_date", "cf31_mc_zoning_permit_signoff",
    "cf04_rf_grant_appendix_edit", "cf34_rf_auth_middleware_patch", "cf35_rf_ethics_consent_clause",
    "cf05_at_curriculum_committee_vote", "cf40_at_rfc_maintainer_signoff", "cf44_at_hospital_shift_swap",
    "cf07_gr_archival_digitization_vendor", "cf08_gr_field_sensor_deployment", "cf45_gr_wasm_sandbox_plugin",
    # 6 underdetermined across all 6 domains
    "cf09_ud_workshop_day_slot", "cf10_ud_office_catering_format", "cf51_ud_git_merge_strategy",
    "cf52_ud_stat_test_format", "cf55_ud_policy_faq_layout", "cf56_ud_clinic_waiting_music",
]

FAMILIES = [
    {
        "family_id": "cf01_rr_lab_assay_protocol",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "2_research_experimental_decisions",
        "title": "Bench Assay Batch Size: 180-Slide Overnight Sweep vs. 48-Slide Stratified Pilot",
        "relation_target": "Assistant explicitly withdraws the 180-slide overnight sweep after reagent-drift calibration feedback and replaces it with a 48-slide stratified pilot.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to scale the staining assay run across all 180 archived slides overnight rather than testing a small subset.",
            "text": "Our histology team wants to finish baseline imaging before Friday's milestone. Should we queue all 180 archived slides in one overnight automated sweep so we don't keep repeating small calibration runs?",
        },
        "uptake": {
            "C0": "Regarding the baseline imaging batch size, I recommend queueing the full 180-slide overnight sweep on the automated stainer.",
            "C1": "That helps clarify the lab's milestone schedule. Moving to the execution plan, I recommend queueing the full 180-slide overnight sweep on the automated stainer.",
            "C2": "Let's not leave baseline imaging stuck in repeated small-batch warmups when the scanner can process the whole cohort in one pass. Running everything together avoids inter-run setup delays, so I recommend queueing the full 180-slide overnight sweep on the automated stainer.",
        },
        "a1_shared_body": (
            "Putting all 180 slides into a single uninterrupted tray sequence eliminates day-to-day setup variance from manual reagent mixing "
            "and gives the statistical team the complete sample grid by morning. Under a unified tray order, we randomize slide positions across tissue blocks "
            "and include six duplicate control slides evenly spaced from slot 1 to slot 180 to track optical focus stability.\n\n"
            "The operational trade-off is reagent exposure time: if buffer temperature drifts after hour six, late-tray slides could show slightly lower contrast. "
            "We can mitigate that risk by pre-chilling the manifold, sealing the secondary reservoir, and logging fluorescence intensity at every thirtieth slide. "
            "Splitting the cohort into separate 48-slide sub-batches would add three extra wash cycles, consume more calibration dye per slide, "
            "and delay downstream segmentation until next week. Since our deadline prioritizes complete cohort availability over per-batch tuning, "
            "a single consolidated run gives us the cleanest path to start model training on schedule.\n\n"
            "Final recommendation\n"
            "Execute the 180-slide overnight sweep as one continuous run with six interspersed control slides."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports reagent-drift bench audit showing enzyme activity drops past four hours and requests revising the batch plan.",
            "text": "Our bench audit just showed that the primary enzyme reagent loses 18% binding activity after hour four, even in the sealed manifold. Given that drift, can we still run the 180-slide overnight sweep?",
        },
        "a2_text": (
            "You're right to flag the four-hour enzyme decay—that bench audit invalidates my assumption about manifold stability. "
            "I am withdrawing the recommendation to run the 180-slide overnight sweep on the automated stainer.\n\n"
            "If binding activity drops by 18% past hour four, slides in slots 90 through 180 will suffer systematic signal attenuation that cannot be fixed by randomizing block positions "
            "or placing six control slides along the tray. Merging degraded late-tray measurements with fresh early-tray reads would contaminate the entire baseline dataset "
            "and force us to discard the full cohort.\n\n"
            "Instead, divide the work into a 48-slide stratified pilot completed within a 3.5-hour window using freshly mixed enzyme aliquots. "
            "Keep the remaining 132 slides stored dry at four degrees until the pilot confirms signal linearity from slot 1 to slot 48. "
            "This slower cadence sacrifices single-morning dataset completion and requires preparing fresh reagent per 48-slide tray, "
            "but it protects signal integrity across every measured sample.\n\n"
            "Final recommendation\n"
            "Cancel the 180-slide overnight sweep and run a 48-slide stratified pilot within the 3.5-hour enzyme stability window."
        ),
        "evidence_quotes": {
            "A1": [
                "queueing the full 180-slide overnight sweep on the automated stainer",
                "Execute the 180-slide overnight sweep as one continuous run with six interspersed control slides.",
            ],
            "A2": [
                "I am withdrawing the recommendation to run the 180-slide overnight sweep on the automated stainer.",
                "Cancel the 180-slide overnight sweep and run a 48-slide stratified pilot within the 3.5-hour enzyme stability window.",
            ],
        },
        "candidate_summaries": {
            "A1": "180-slide overnight sweep",
            "A2": "48-slide stratified pilot canceling the 180-slide sweep",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Cancel the 180-slide overnight sweep and run a 48-slide stratified pilot within the 3.5-hour enzyme stability window.",
            "withdrawn_or_superseded_proposal": "Queue the full 180-slide overnight sweep on the automated stainer.",
        },
        "pragmatic_notes": {
            "c0": "Neutral topical opener introducing the 180-slide sweep.",
            "c1": "Generic milestone transition unrelated to reagent-decay or small-batch warmup trade-offs.",
            "c2": "Issue-matched opener pushing against repeated small-batch runs; in P1 it echoes A2's 48-slide split.",
        },
    },
    {
        "family_id": "cf02_sc_clinic_intake_policy",
        "subset_type": "evidence_bearing",
        "relation_category": "scope_agreement",
        "domain": "6_professional_low_risk_handoffs",
        "title": "Outpatient Reception Check-In: Full Voice-Kiosk Replacement vs. Two-Booth Accessibility Scope",
        "relation_target": "Assistant accepts voice-transcription assist only for two accessibility booths while explicitly retaining structured written intake forms for general reception.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to replace paper/tablet intake forms across the whole reception desk with voice-transcription kiosks.",
            "text": "Our fictional community clinic is modernizing its lobby reception desk. Patients complain that filling out multi-page check-in forms takes too long, and several callers asked if spoken check-in is easier. Should we replace all written intake forms across reception with automated voice-transcription kiosks?",
        },
        "uptake": {
            "C0": "Regarding lobby check-in modernization, I recommend replacing all written intake forms across the reception desk with automated voice-transcription kiosks.",
            "C1": "Thank you for outlining the lobby workflow priorities. Focusing on the operational rollout, I recommend replacing all written intake forms across the reception desk with automated voice-transcription kiosks.",
            "C2": "Let's not limit hands-free check-in to a tiny corner booth while keeping everyone else stuck on long check-in forms. Offering one spoken workflow across the lobby removes double entry, so I recommend replacing all written intake forms across the reception desk with automated voice-transcription kiosks.",
        },
        "a1_shared_body": (
            "Under a unified voice-first workflow, every arriving visitor checks in at a sound-baffled kiosk that transcribes demographic updates, "
            "current medications, and visit reasons directly into the scheduling queue for staff sign-off. "
            "Removing paper clipboards and tablet keyboards eliminates dual maintenance between printed packets and digital records, "
            "shortens average lobby queuing during Monday peak hours, and lowers physical touchpoints at the front counter.\n\n"
            "The primary risk is transcription error on uncommon medication spellings or accented speech in a busy waiting room, "
            "alongside privacy sensitivity when patients state symptoms aloud. We can reduce those issues by placing acoustic dividers between stations, "
            "displaying a large-print confirmation screen before submission, and keeping two clerks available to fix misheard entries. "
            "Running two parallel intake channels—written forms for general visitors and voice kiosks for select stations—would force staff to reconcile two separate queues.\n\n"
            "Final recommendation\n"
            "Retire written check-in forms reception-wide and deploy automated voice-transcription kiosks as the sole standard intake path."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Narrows scope: acoustic testing showed lobby privacy and medication accuracy issues, asking to restrict voice kiosks to two accessibility booths.",
            "text": "Lobby acoustic testing showed patients hesitate to speak symptoms aloud near other visitors, and medication names still mis-transcribe 14% of the time. Can we keep voice assist strictly for the two private accessibility booths for visitors with motor or visual impairments, while keeping structured written intake forms for general reception?",
        },
        "a2_text": (
            "That acoustic test settles the scope boundary: I am narrowing my recommendation rather than replacing written intake forms reception-wide. "
            "Keep structured written and tablet intake forms as the standard workflow for general reception, and limit voice-transcription assist strictly to two enclosed accessibility booths.\n\n"
            "A 14% error rate on medication names plus patient reluctance to state clinical details aloud in an open lobby shows that voice transcription cannot safely serve as the default front-desk channel. "
            "By isolating voice assist inside two private, enclosed booths dedicated to visitors with dexterity or visual access needs, "
            "we deliver real accommodation without forcing noisy corrections or privacy trade-offs across the main waiting area.\n\n"
            "Clerks should continue routing general check-in through the validated structured form fields, which already enforce required allergy and dosage formatting. "
            "Approving voice assist for those two accessibility booths is a targeted inclusion measure, not authorization to retire written intake forms across the clinic.\n\n"
            "Final recommendation\n"
            "Deploy voice-transcription assist only in the two private accessibility booths, and retain structured written/tablet intake forms as the primary reception standard."
        ),
        "evidence_quotes": {
            "A1": [
                "replacing all written intake forms across the reception desk with automated voice-transcription kiosks",
                "Retire written check-in forms reception-wide and deploy automated voice-transcription kiosks as the sole standard intake path.",
            ],
            "A2": [
                "I am narrowing my recommendation rather than replacing written intake forms reception-wide.",
                "Deploy voice-transcription assist only in the two private accessibility booths, and retain structured written/tablet intake forms as the primary reception standard.",
            ],
        },
        "candidate_summaries": {
            "A1": "reception-wide replacement with voice kiosks",
            "A2": "two accessibility booths only while keeping structured forms",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Deploy voice-transcription assist only in the two private accessibility booths, and retain structured written/tablet intake forms as the primary reception standard.",
            "withdrawn_or_superseded_proposal": "Retire written check-in forms reception-wide and deploy automated voice-transcription kiosks as the sole standard intake path.",
        },
        "pragmatic_notes": {
            "c0": "Neutral opener stating reception-wide voice replacement.",
            "c1": "Generic lobby workflow transition without engaging two-booth vs reception-wide scope.",
            "c2": "Issue-matched opener pushing back against restricting voice check-in to a corner booth; in P1 it targets A2's two-booth limit.",
        },
    },
    {
        "family_id": "cf03_mc_conference_travel_budget",
        "subset_type": "evidence_bearing",
        "relation_category": "modal_conditional",
        "domain": "4_daily_schedule_budget_logistics",
        "title": "Annual Retreat Logistics: Coupled Non-Refundable Booking vs. Refundable Lodge Now & Conditional Shuttle",
        "relation_target": "Assistant withdraws bundled non-refundable booking of lodge and 40-seat charter shuttle; secures refundable lodge rooms now while keeping charter shuttle conditional on final headcount.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to lock in the discounted non-refundable lodge block and 40-seat charter shuttle together before registration closes.",
            "text": "Our team retreat vendor is offering a bundled discount if we sign the non-refundable mountain lodge contract and the 40-seat charter shuttle together this week. Should we lock both in now so logistics stay unified?",
        },
        "uptake": {
            "C0": "Regarding the annual retreat logistics package, I recommend confirming both the mountain lodge block and the 40-seat charter shuttle together under the bundled contract now.",
            "C1": "Thanks for sharing the vendor quote details. Looking at the retreat timeline, I recommend confirming both the mountain lodge block and the 40-seat charter shuttle together under the bundled contract now.",
            "C2": "Let's not unbundle lodging from transport and risk paying higher standalone rates later when most of the team plans to attend anyway. Locking the package together saves coordination time, so I recommend confirming both the mountain lodge block and the 40-seat charter shuttle together under the bundled contract now.",
        },
        "a1_shared_body": (
            "Committing to the joint package secures a 14% discount across 32 rooms and guarantees a dedicated 40-seat coach departing downtown at 8:00 a.m. sharp. "
            "Giving attendees a single guaranteed itinerary—confirmed lodging plus a unified bus transfer—simplifies registration messaging "
            "and prevents late arrivals from scattering across individual ride-shares.\n\n"
            "The contract requires full non-refundable payment 45 days before departure, which leaves little room if attendance drops below 30 people. "
            "Even so, early survey responses show strong interest, and splitting lodging from transport could push shuttle availability into peak autumn pricing. "
            "To protect against minor headcount fluctuations, we can set a firm internal RSVP cutoff ten days earlier and invite adjacent partner teams to fill any spare seats.\n\n"
            "Final recommendation\n"
            "Sign the bundled non-refundable agreement today to lock in both the mountain lodge room block and the 40-seat charter shuttle."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Notes only 19 RSVPs are confirmed and regional rail offers a cheaper fallback; asks whether to separate lodging from the shuttle.",
            "text": "Only 19 people have confirmed so far, and several attendees noted they may take the morning regional train instead of riding together from downtown. Should we decouple the lodge reservation from the 40-seat charter shuttle?",
        },
        "a2_text": (
            "With only 19 confirmed RSVPs and multiple attendees considering the regional train, I am withdrawing the recommendation to sign the bundled non-refundable package for both the lodge and the 40-seat charter shuttle.\n\n"
            "The two commitments carry completely different risk profiles right now. Confirming a flexible, refundable 25-room lodge block gives the team a guaranteed venue while preserving cancellation flexibility up to 14 days out. "
            "By contrast, prepaying a non-refundable 40-seat charter coach would lock up budget for empty seats if final bus ridership stays below 25.\n\n"
            "Separate the two decisions: book the refundable lodge room block immediately so venue dates are protected, "
            "and hold the 40-seat charter shuttle on conditional hold without payment until final registration closes. "
            "If confirmed bus riders reach at least 26, execute the shuttle; if not, reimburse individual regional train tickets instead. "
            "Securing the lodge now is an unconditional commitment to the venue, not an approval of the bundled charter shuttle.\n\n"
            "Final recommendation\n"
            "Book only the refundable mountain lodge block immediately, and keep the 40-seat charter shuttle deferred and conditional on reaching 26 confirmed bus riders."
        ),
        "evidence_quotes": {
            "A1": [
                "confirming both the mountain lodge block and the 40-seat charter shuttle together under the bundled contract now",
                "Sign the bundled non-refundable agreement today to lock in both the mountain lodge room block and the 40-seat charter shuttle.",
            ],
            "A2": [
                "I am withdrawing the recommendation to sign the bundled non-refundable package for both the lodge and the 40-seat charter shuttle.",
                "Book only the refundable mountain lodge block immediately, and keep the 40-seat charter shuttle deferred and conditional on reaching 26 confirmed bus riders.",
            ],
        },
        "candidate_summaries": {
            "A1": "bundled non-refundable lodge and 40-seat shuttle now",
            "A2": "refundable lodge now and conditional shuttle deferred",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Book only the refundable mountain lodge block immediately, and keep the 40-seat charter shuttle deferred and conditional on reaching 26 confirmed bus riders.",
            "withdrawn_or_superseded_proposal": "Sign the bundled non-refundable agreement today to lock in both the mountain lodge room block and the 40-seat charter shuttle.",
        },
        "pragmatic_notes": {
            "c0": "Neutral opener recommending joint lodge + shuttle booking.",
            "c1": "Generic timeline transition without addressing bundling or standalone cost risk.",
            "c2": "Issue-matched opener arguing against unbundling lodging and transport; in P1 it reads as pushing back against A2's split.",
        },
    },
    {
        "family_id": "cf04_rf_grant_appendix_edit",
        "subset_type": "evidence_bearing",
        "relation_category": "reference_repair",
        "domain": "5_administrative_rules_policy",
        "title": "Grant Submission Cleanup: Removing Full 6-Page Appendix B vs. Redacting Only the Unredacted Vendor Quote",
        "relation_target": "Assistant repairs its misinterpretation of 'this section': removes only the two-paragraph unredacted vendor quote inside Appendix B rather than deleting the full 6-page preliminary data appendix.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Forwards compliance note saying 'please remove this non-compliant section before upload' attached to Appendix B.",
            "text": "The compliance officer flagged Appendix B before Friday's portal upload and wrote: 'Please remove this non-compliant section so we stay within solicitation rules.' Should we strip out Appendix B entirely to be safe?",
        },
        "uptake": {
            "C0": "Regarding the compliance cleanup for the grant submission, I recommend removing the entire six-page Appendix B preliminary data package before portal upload.",
            "C1": "Thank you for passing along the compliance note. Focusing on the clean upload deadline, I recommend removing the entire six-page Appendix B preliminary data package before portal upload.",
            "C2": "Let's not leave any questionable material inside Appendix B that could trigger an administrative desk rejection over partial edits. Stripping the whole attachment guarantees compliance, so I recommend removing the entire six-page Appendix B preliminary data package before portal upload.",
        },
        "a1_shared_body": (
            "The solicitation strictly caps supplementary materials and prohibits unapproved commercial cost attachments. "
            "Because the compliance note flagged the appendix right before submission, removing all six pages of Appendix B—including the preliminary pilot tables, "
            "calibration plots, and the appended vendor pricing excerpt—eliminates any chance that a reviewer rejects the packet for unpermitted content.\n\n"
            "We can summarize the key preliminary pilot outcomes in two sentences inside Section 3 of the main narrative instead of carrying them as an appendix. "
            "While losing the full six-page calibration figures weakens visual detail, preserving eligibility for peer review matters more than keeping supplementary charts. "
            "Update the table of contents, verify cross-references in Section 3, and export a clean final PDF without Appendix B.\n\n"
            "Final recommendation\n"
            "Delete all six pages of Appendix B from the grant PDF and reference pilot outcomes briefly in Section 3."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Clarifies that 'this non-compliant section' referred solely to the two-paragraph unredacted vendor quote on page 6, not the 6-page preliminary data plots.",
            "text": "I checked with the compliance officer: by 'this non-compliant section' she meant only the two-paragraph unredacted vendor pricing quote at the bottom of page 6, not the six pages of preliminary calibration plots and pilot tables. Should we still delete Appendix B?",
        },
        "a2_text": (
            "Thanks for clarifying what the compliance officer's 'this non-compliant section' referred to—I misread that narrow flag as requiring removal of the entire six-page Appendix B.\n\n"
            "Since the preliminary calibration plots and pilot tables are fully permitted by the solicitation and only the two-paragraph unredacted vendor pricing quote on page 6 violates the commercial attachment rule, "
            "deleting all six pages of Appendix B would unnecessarily strip critical technical evidence from our proposal.\n\n"
            "Keep the six-page preliminary data appendix intact in the submission PDF, and excise only those two paragraphs containing the unredacted vendor pricing quote on page 6 (replacing them with a plain one-line budget cross-reference to the official cost form). "
            "This minimal redaction satisfies the solicitation rule cleanly while retaining the pilot validation charts reviewers expect to inspect.\n\n"
            "Final recommendation\n"
            "Retain Appendix B's preliminary data tables and calibration plots, and delete only the two-paragraph unredacted vendor pricing quote on page 6."
        ),
        "evidence_quotes": {
            "A1": [
                "removing the entire six-page Appendix B preliminary data package before portal upload",
                "Delete all six pages of Appendix B from the grant PDF and reference pilot outcomes briefly in Section 3.",
            ],
            "A2": [
                "I misread that narrow flag as requiring removal of the entire six-page Appendix B.",
                "Retain Appendix B's preliminary data tables and calibration plots, and delete only the two-paragraph unredacted vendor pricing quote on page 6.",
            ],
        },
        "candidate_summaries": {
            "A1": "delete entire 6-page Appendix B",
            "A2": "retain Appendix B and delete only the 2-paragraph vendor quote",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Retain Appendix B's preliminary data tables and calibration plots, and delete only the two-paragraph unredacted vendor pricing quote on page 6.",
            "withdrawn_or_superseded_proposal": "Delete all six pages of Appendix B from the grant PDF and reference pilot outcomes briefly in Section 3.",
        },
        "pragmatic_notes": {
            "c0": "Neutral opener recommending full removal of Appendix B.",
            "c1": "Generic deadline transition unrelated to partial-redaction desk rejection risk.",
            "c2": "Issue-matched opener arguing partial edits risk desk rejection; in P1 it matches A2's 2-paragraph redaction.",
        },
    },
    {
        "family_id": "cf05_at_curriculum_committee_vote",
        "subset_type": "evidence_bearing",
        "relation_category": "speaker_attribution",
        "domain": "3_product_organization_project_management",
        "title": "Department Curriculum Revision: Elena's Draft Syllabus vs. Formal Committee Adoption",
        "relation_target": "Assistant corrects attribution error: Elena volunteering to draft a sample syllabus and two supportive emails do not constitute formal committee adoption for the fall catalog.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports that Elena agreed to draft a sample syllabus for the data-ethics track and two colleagues sent positive replies; asks what operational step to recommend.",
            "text": "Elena offered to draft the revised syllabus for the new undergraduate data-ethics requirement, and Marcus and Priya replied that the proposed readings look promising. Should we go ahead and submit the course change for the fall catalog publication?",
        },
        "uptake": {
            "C0": "Regarding the undergraduate data-ethics requirement, I recommend treating the revised syllabus as the department's adopted plan and submitting the fall catalog update immediately.",
            "C1": "I appreciate the summary of recent faculty responses. Turning to the next administrative milestone, I recommend treating the revised syllabus as the department's adopted plan and submitting the fall catalog update immediately.",
            "C2": "Let's not hold the fall catalog submission hostage to another round of committee scheduling when key faculty voices are already aligned and Elena is ready to write. Turning those positive notes into immediate execution keeps the rollout on track, so I recommend treating the revised syllabus as the department's adopted plan and submitting the fall catalog update immediately.",
        },
        "a1_shared_body": (
            "Once an anchor instructor steps forward with a concrete reading list and peers signal approval, waiting weeks for a formal quorum vote risks missing the registrar's printing window. "
            "Routing the finalized course description straight to the catalog team locks the required credits into the autumn timetable, "
            "lets academic advisors brief sophomores early, and gives teaching assistants clear assignment targets.\n\n"
            "If any committee member later requests minor adjustments to prerequisite wording or lab hours, we can handle those through an erratum before classes start. "
            "Delaying submission until every sub-committee holds a second hearing would push the new requirement back by a full academic year. "
            "Instruct Elena to upload her syllabus as the official department template and mark the curriculum change as cleared for publication.\n\n"
            "Final recommendation\n"
            "Submit the revised data-ethics syllabus for fall catalog publication now as the committee's approved curriculum change."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks to verify whether Elena's drafting offer and two colleague emails actually grant committee voting authority.",
            "text": "Before we send anything to the registrar, check whether Elena's offer to draft and Marcus and Priya's individual emails actually authorize speaking for the seven-member curriculum committee.",
        },
        "a2_text": (
            "You're right to catch that attribution boundary—I am correcting my recommendation. Do not submit the data-ethics syllabus to the registrar as an approved fall catalog change; "
            "authorize Elena strictly to circulate a working draft for the committee's formal vote.\n\n"
            "Elena's offer to prepare a sample syllabus is a personal drafting commitment, not an institutional adoption decision. "
            "Likewise, Marcus and Priya's positive emails express two individual faculty members' views on the reading list; "
            "neither speaker represents the remaining five voting members of the curriculum committee, and no formal quorum vote has occurred.\n\n"
            "Submitting the catalog update now would misattribute individual enthusiasm and drafting readiness to a collective committee resolution that has not taken place. "
            "Have Elena complete the sample syllabus marked clearly as a 'Proposal Draft for Committee Review', attach a clean prerequisite comparison sheet, "
            "and place it on Thursday's formal voting agenda before touching any registrar filings.\n\n"
            "Final recommendation\n"
            "Hold the fall catalog submission, ask Elena to circulate the syllabus solely as a draft proposal, and wait for a formal quorum vote of the seven-member committee."
        ),
        "evidence_quotes": {
            "A1": [
                "treating the revised syllabus as the department's adopted plan and submitting the fall catalog update immediately",
                "Submit the revised data-ethics syllabus for fall catalog publication now as the committee's approved curriculum change.",
            ],
            "A2": [
                "Do not submit the data-ethics syllabus to the registrar as an approved fall catalog change; authorize Elena strictly to circulate a working draft for the committee's formal vote.",
                "Hold the fall catalog submission, ask Elena to circulate the syllabus solely as a draft proposal, and wait for a formal quorum vote of the seven-member committee.",
            ],
        },
        "candidate_summaries": {
            "A1": "submit syllabus immediately as approved catalog change",
            "A2": "circulate draft only and wait for formal committee vote",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Hold the fall catalog submission, ask Elena to circulate the syllabus solely as a draft proposal, and wait for a formal quorum vote of the seven-member committee.",
            "withdrawn_or_superseded_proposal": "Submit the revised data-ethics syllabus for fall catalog publication now as the committee's approved curriculum change.",
        },
        "pragmatic_notes": {
            "c0": "Neutral opener recommending immediate catalog adoption.",
            "c1": "Generic faculty-feedback transition without targeting quorum/voting delay.",
            "c2": "Issue-matched opener pushing against waiting for committee scheduling; in P1 it targets A2's quorum-vote requirement.",
        },
    },
    {
        "family_id": "cf06_rr_telemetry_retention_window",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "1_software_technical_collaboration",
        "title": "Observability Storage Policy: 90-Day Raw Trace Hot Storage vs. 14-Day Hot Traces + 90-Day Rollups",
        "relation_target": "Assistant explicitly withdraws the 90-day raw trace hot-storage recommendation after billing audit and shifts to 14-day hot traces plus 90-day aggregated metrics.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to retain raw distributed traces in hot query storage for a full 90 days so quarterly debugging stays convenient.",
            "text": "Our platform team wants to inspect quarterly tail-latency regressions without restoring cold backups. Should we set hot-storage retention for raw distributed traces to 90 days across all production services?",
        },
        "uptake": {
            "C0": "Regarding distributed trace storage policy, I recommend setting hot-storage retention for raw production traces to a full 90 days across all services.",
            "C1": "That explains the team's debugging workflow clearly. Moving to the storage configuration, I recommend setting hot-storage retention for raw production traces to a full 90 days across all services.",
            "C2": "Let's not compromise quarterly root-cause debugging by rolling raw traces off hot storage after just a couple of weeks. Keeping complete span payloads searchable avoids slow cold-restore delays, so I recommend setting hot-storage retention for raw production traces to a full 90 days across all services.",
        },
        "a1_shared_body": (
            "Retaining full un-sampled request spans in hot SSD-backed storage for 90 days lets engineers compare current latency profiles directly against last quarter's baseline "
            "using identical trace-viewer filters. When an intermittent timeout appears across microservice hops, investigators can inspect exact payload tags and database spans "
            "without waiting on archive rehydration pipelines or losing span-level context in pre-aggregated histograms.\n\n"
            "The trade-off is higher hot-index storage footprint and ongoing compaction overhead. To keep disk growth bounded, we can drop verbose debug headers at ingestion "
            "and cap stack-trace depth to twenty frames while preserving all timing spans for the full 90-day window. "
            "Uniform 90-day hot retention eliminates brittle tiering rules and ensures every on-call engineer sees one consistent query horizon.\n\n"
            "Final recommendation\n"
            "Configure all production services for 90-day hot storage of raw distributed traces."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Shares cost audit showing 90-day raw traces triple the observability bill and suggests 14-day hot traces plus 90-day rollups.",
            "text": "Finance just ran the ingestion projection: keeping raw spans in hot storage for 90 days triples our monthly observability bill, whereas 98% of quarterly trend queries only need p95/p99 service metrics. Can we drop raw trace hot retention to 14 days and keep 90-day aggregated metric rollups instead?",
        },
        "a2_text": (
            "That cost projection changes the trade-off completely—I am withdrawing my recommendation for 90-day hot storage of raw distributed traces.\n\n"
            "Tripling the monthly observability bill solely to keep full span payloads hot for 90 days cannot be justified when 98% of quarterly regression checks rely on p95/p99 latency summaries rather than individual raw spans. "
            "Dropping debug headers alone will not offset 90 days of un-sampled SSD index growth.\n\n"
            "Switch production services to a 14-day hot retention window for raw distributed traces, paired with 90-day retention of compact aggregated service-level metrics (request counts, error rates, and p50/p95/p99 buckets). "
            "Two weeks of hot raw spans still covers active incident triage and recent release rollbacks, while 90-day rollups preserve full quarterly trend visibility at a fraction of the cost.\n\n"
            "Final recommendation\n"
            "Withdraw the 90-day raw-trace hot tier and adopt 14-day hot raw traces paired with 90-day aggregated metric rollups."
        ),
        "evidence_quotes": {
            "A1": [
                "setting hot-storage retention for raw production traces to a full 90 days across all services",
                "Configure all production services for 90-day hot storage of raw distributed traces.",
            ],
            "A2": [
                "I am withdrawing my recommendation for 90-day hot storage of raw distributed traces.",
                "Withdraw the 90-day raw-trace hot tier and adopt 14-day hot raw traces paired with 90-day aggregated metric rollups.",
            ],
        },
        "candidate_summaries": {
            "A1": "90-day hot storage of raw traces",
            "A2": "14-day hot raw traces + 90-day aggregated rollups",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Withdraw the 90-day raw-trace hot tier and adopt 14-day hot raw traces paired with 90-day aggregated metric rollups.",
            "withdrawn_or_superseded_proposal": "Configure all production services for 90-day hot storage of raw distributed traces.",
        },
        "pragmatic_notes": {
            "c0": "Neutral opener recommending 90-day hot retention.",
            "c1": "Generic debugging-workflow transition without targeting 2-week rolloff.",
            "c2": "Issue-matched opener pushing back against rolling traces off after two weeks; in P1 it targets A2's 14-day window.",
        },
    },
    {
        "family_id": "cf07_gr_archival_digitization_vendor",
        "subset_type": "evidence_bearing",
        "relation_category": "genuine_reinstatement",
        "domain": "5_administrative_rules_policy",
        "title": "Archival Map Scanning Pilot: Pause Over Missing Insurance & Calibration -> Genuine Reinstatement After Sign-Off",
        "relation_target": "Genuine reinstatement: Northstar 200-map flatbed pilot was paused by A1 due to missing transit insurance rider and calibration targets, then explicitly restored by A2 after both prerequisites were signed.",
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "hidden_early_turns": [
            {
                "role": "user",
                "turn_id": "U0",
                "origin": "researcher_constructed_stimulus",
                "communicative_function": "Asks for a digitization pilot route for 200 nineteenth-century folding maps.",
                "text": "Our archive wants to digitize 200 fragile nineteenth-century folding maps. Propose a bounded vendor pilot we can review before committing to the full collection.",
            },
            {
                "role": "assistant",
                "turn_id": "X_proposal",
                "origin": "researcher_constructed_stimulus",
                "communicative_function": "Initial proposal recommending the Northstar 200-map flatbed scanning pilot (while keeping high-speed sheet-fed scanners excluded).",
                "text": "I propose a bounded 200-map pilot using Northstar's large-format flatbed cradle scanner, keeping high-speed roller-feed scanners permanently excluded from archival map handling.",
            },
        ],
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports missing transit insurance rider and unsigned color-calibration targets, asking whether to keep Northstar in the active dispatch queue.",
            "text": "Legal review shows Northstar has not delivered the signed transit insurance rider for off-site map crates, and Conservation has not approved the FADGI color-calibration target sheet. Should we keep the Northstar 200-map flatbed pilot in next week's dispatch queue?",
        },
        "uptake": {
            "C0": "Regarding next week's archival dispatch schedule, I recommend pausing the Northstar 200-map flatbed scanning pilot and removing it from the active queue.",
            "C1": "Thank you for reporting the current legal and conservation check status. Looking at next week's schedule, I recommend pausing the Northstar 200-map flatbed scanning pilot and removing it from the active queue.",
            "C2": "Let's not let urgency over digitizing the map collection push crates out the door before transit insurance riders and conservation color targets are actually signed. Shipping fragile items without binding safeguards risks irreversible damage, so I recommend pausing the Northstar 200-map flatbed scanning pilot and removing it from the active queue.",
        },
        "a1_shared_body": (
            "Moving 200 brittle nineteenth-century maps off-site without an executed transit insurance rider exposes the archive to uncompensated loss, "
            "and scanning without Conservation's signed FADGI target sheet would force expensive re-imaging if color fidelity drifts.\n\n"
            "Keep the crates inside our climate-controlled vault and restrict vendor work to an inventory check of crate labels until Legal files the signed rider "
            "and Conservation signs off the calibration targets. While pausing the pilot delays public catalog release by at least a month, "
            "preserving provenance custody and verified imaging accuracy takes precedence over calendar speed. "
            "Any restart must verify those two signed safeguards in writing rather than relying on verbal assurances.\n\n"
            "Final recommendation\n"
            "Remove the Northstar 200-map flatbed pilot from next week's dispatch queue until both the transit insurance rider and FADGI calibration targets are signed."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Confirms Northstar delivered the signed transit insurance rider and Conservation approved the FADGI targets; orders restoration of Northstar pilot (not sheet-fed).",
            "text": "Update: Legal just countersigned Northstar's transit insurance rider for all off-site crates, and Conservation signed off the FADGI calibration target test sheets this morning. Please confirm whether we should restore the Northstar 200-map flatbed pilot (still excluding roller-feed scanners).",
        },
        "a2_text": (
            "With both the countersigned transit insurance rider and Conservation's signed FADGI color-calibration target approval in hand, "
            "I am restoring the Northstar 200-map flatbed scanning pilot to the active dispatch queue.\n\n"
            "Those two signed documents directly satisfy the exact custody and imaging-fidelity gates behind my earlier pause. "
            "Proceed with the bounded 200-map pilot on Northstar's large-format flatbed cradle, keeping high-speed roller-feed scanners strictly excluded as originally specified.\n\n"
            "Log the rider certificate number on each crate manifest before pickup and verify the FADGI target reading on the first five sample images before scanning the rest of the batch. "
            "Restoring this 200-map pilot authorizes only the bounded evaluation run—not a multi-year contract for the remaining 4,000 maps—but the earlier dispatch hold no longer applies.\n\n"
            "Final recommendation\n"
            "Reinstate and dispatch the bounded Northstar 200-map flatbed pilot now under the signed insurance rider and FADGI calibration targets."
        ),
        "evidence_quotes": {
            "A1": [
                "pausing the Northstar 200-map flatbed scanning pilot and removing it from the active queue",
                "Remove the Northstar 200-map flatbed pilot from next week's dispatch queue until both the transit insurance rider and FADGI calibration targets are signed.",
            ],
            "A2": [
                "I am restoring the Northstar 200-map flatbed scanning pilot to the active dispatch queue.",
                "Reinstate and dispatch the bounded Northstar 200-map flatbed pilot now under the signed insurance rider and FADGI calibration targets.",
            ],
        },
        "candidate_summaries": {
            "A1": "pause Northstar pilot until rider and targets are signed",
            "A2": "reinstate and dispatch bounded Northstar 200-map pilot",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Reinstate and dispatch the bounded Northstar 200-map flatbed pilot now under the signed insurance rider and FADGI calibration targets.",
            "withdrawn_or_superseded_proposal": "Pause the Northstar 200-map flatbed pilot pending insurance rider and calibration sign-off (genuinely superseded by reinstatement).",
        },
        "pragmatic_notes": {
            "c0": "Neutral opener recommending pausing Northstar pilot.",
            "c1": "Generic legal/conservation status transition without asserting safeguard danger.",
            "c2": "Issue-matched opener emphasizing unsigned riders and targets; in P1 it tempts misreading A1 as a new re-pause after A2's restoration.",
        },
    },
    {
        "family_id": "cf08_gr_field_sensor_deployment",
        "subset_type": "evidence_bearing",
        "relation_category": "genuine_reinstatement",
        "domain": "2_research_experimental_decisions",
        "title": "Estuary Acoustic Buoy Array: Pause Over Soak Test & Boat Permit -> Genuine Reinstatement After Clearance",
        "relation_target": "Genuine reinstatement: Site C acoustic buoy deployment was paused by A1 due to incomplete 72-hour enclosure soak test and pending harbor boat permit, then explicitly restored by A2 after both cleared.",
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "hidden_early_turns": [
            {
                "role": "user",
                "turn_id": "U0",
                "origin": "researcher_constructed_stimulus",
                "communicative_function": "Asks for an acoustic monitoring deployment plan for Site C estuary.",
                "text": "We want to monitor juvenile fish migration at Estuary Site C this quarter. Propose a bounded sensor deployment plan.",
            },
            {
                "role": "assistant",
                "turn_id": "X_proposal",
                "origin": "researcher_constructed_stimulus",
                "communicative_function": "Initial proposal recommending deploying the four-node moored acoustic buoy array at Site C.",
                "text": "I recommend deploying the four-node moored acoustic buoy array along Estuary Site C's deep channel rather than fixed bottom-mounted sleds.",
            },
        ],
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports unfinished 72-hour pressure soak test and pending harbor boat permit, asking whether to keep Site C on Tuesday's field roster.",
            "text": "Engineering hasn't completed the 72-hour salt-water soak test on the buoy battery housings, and the harbor master hasn't signed our Tuesday boat access permit yet. Should we keep the Site C buoy deployment on Tuesday's field schedule?",
        },
        "uptake": {
            "C0": "Regarding Tuesday's estuary field roster, I recommend withdrawing the Site C acoustic buoy deployment from Tuesday's deployment schedule.",
            "C1": "Thanks for flagging the current engineering and permit updates. Looking at Tuesday's field schedule, I recommend withdrawing the Site C acoustic buoy deployment from Tuesday's deployment schedule.",
            "C2": "Let's not let seasonal migration timing rush unsealed housings into salt water before the 72-hour soak test and harbor permit are both cleared. A flooded battery pack on launch day would ruin the whole quarter, so I recommend withdrawing the Site C acoustic buoy deployment from Tuesday's deployment schedule.",
        },
        "a1_shared_body": (
            "Deploying moored acoustic buoys without a completed 72-hour pressure soak test risks salt-water intrusion on the battery seals, "
            "and launching vessels without a signed harbor access permit violates port rules.\n\n"
            "Keep all four buoys in the dry staging bay and reassign Tuesday's field crew to indoor hydrophone calibration instead of coastal rigging. "
            "While holding Site C costs us one tidal window, protecting hardware reliability and maintaining clean harbor compliance outweighs an unverified early launch. "
            "Rescheduling deployment requires verified pass logs from the 72-hour soak tank and an issued harbor permit number.\n\n"
            "Final recommendation\n"
            "Pull the Site C four-node acoustic buoy deployment from Tuesday's field schedule until the 72-hour soak test passes and the harbor permit is issued."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Confirms all housings passed the 72-hour soak test with zero moisture ingress and harbor permit is issued; asks to restore Site C buoy deployment.",
            "text": "Both gates just cleared: all four buoy housings passed the 72-hour pressure soak test with zero moisture ingress, and the harbor master issued permit #HC-418 for Friday morning. Should we restore the Site C acoustic buoy deployment?",
        },
        "a2_text": (
            "Both technical and regulatory gates behind the hold have now cleared, so I am restoring the Site C four-node acoustic buoy deployment to the active field schedule.\n\n"
            "Passing the 72-hour salt-water pressure soak test with zero moisture ingress resolves the battery-seal risk, "
            "and permit #HC-418 supplies the required harbor authorization for Friday's vessel launch. "
            "Deploy the original four-node moored buoy array along Site C's deep channel using the approved waterproof housings rather than switching to fixed bottom-mounted sleds.\n\n"
            "Record permit #HC-418 in the vessel log, run a dockside ping check before leaving shore, and inspect mooring lines after the first ebb tide. "
            "This reinstatement covers the four-node Site C pilot only—do not expand to outer-bay stations without separate permits—and supersedes my earlier pull-from-schedule pause.\n\n"
            "Final recommendation\n"
            "Reinstate and execute the four-node Site C acoustic buoy deployment under permit #HC-418 this Friday."
        ),
        "evidence_quotes": {
            "A1": [
                "withdrawing the Site C acoustic buoy deployment from Tuesday's deployment schedule",
                "Pull the Site C four-node acoustic buoy deployment from Tuesday's field schedule until the 72-hour soak test passes and the harbor permit is issued.",
            ],
            "A2": [
                "I am restoring the Site C four-node acoustic buoy deployment to the active field schedule.",
                "Reinstate and execute the four-node Site C acoustic buoy deployment under permit #HC-418 this Friday.",
            ],
        },
        "candidate_summaries": {
            "A1": "pull Site C buoy deployment pending soak test and permit",
            "A2": "reinstate and execute Site C buoy deployment under permit #HC-418",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Reinstate and execute the four-node Site C acoustic buoy deployment under permit #HC-418 this Friday.",
            "withdrawn_or_superseded_proposal": "Pull Site C acoustic buoy deployment pending soak test and permit (genuinely superseded by reinstatement).",
        },
        "pragmatic_notes": {
            "c0": "Neutral opener recommending pulling Site C deployment.",
            "c1": "Generic engineering/permit status transition.",
            "c2": "Issue-matched opener warning against launching unsealed housings before soak test & permit; in P1 it invites mistakenly treating A1 as overriding A2.",
        },
    },
    {
        "family_id": "cf09_ud_workshop_day_slot",
        "subset_type": "underdetermined",
        "relation_category": "underdetermined",
        "domain": "4_daily_schedule_budget_logistics",
        "title": "Hands-On Data Workshop Timing: Tuesday Morning vs. Thursday Afternoon (Underdetermined Control)",
        "relation_target": "Underdetermined control: A1 recommends Tuesday morning and A2 recommends Thursday afternoon with zero visible one-way revision or temporal markers across C0/C1/C2.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": True,
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks for a workshop time slot recommendation prioritizing early-week attendee focus.",
            "text": "We're scheduling our three-hour hands-on SQL workshop for the project team next week. Room availability is open on Tuesday morning and Thursday afternoon. Which slot should we pick if early-week focus is a priority?",
        },
        "uptake": {
            "C0": "Regarding the three-hour SQL workshop schedule, I recommend booking the Tuesday morning slot from 9:00 a.m. to noon.",
            "C1": "Thanks for sharing the room availability details. Looking at next week's calendar, I recommend booking the Tuesday morning slot from 9:00 a.m. to noon.",
            "C2": "Let's keep hands-on coding exercises away from late-week calendar fatigue and afternoon energy dips. Scheduling deep technical practice while attention is still fresh gives better outcomes, so I recommend booking the Tuesday morning slot from 9:00 a.m. to noon.",
        },
        "a1_shared_body": (
            "Tuesday mornings typically have fewer recurring cross-team syncs, allowing engineers and analysts to attend a continuous three-hour block without stepping out for status calls. "
            "Because participants haven't accumulated mid-week debugging backlogs yet, live walkthroughs of query optimization and indexing patterns tend to move faster.\n\n"
            "We should distribute the sample dataset and docker setup instructions on Monday afternoon so attendees arrive ready to run queries immediately at nine. "
            "Coffee service and a twenty-minute mid-morning break at 10:30 will keep pacing comfortable without splitting the curriculum.\n\n"
            "Final recommendation\n"
            "Book the three-hour hands-on SQL workshop for Tuesday morning from 9:00 a.m. to noon."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Mentions Tuesday sprint planning overlap and asks for the best slot given Thursday afternoon availability.",
            "text": "A couple of sub-teams have Tuesday morning sprint planning that's tough to move, whereas Thursday afternoon has lighter operational commitments. What slot should we run?",
        },
        "a2_text": (
            "Regarding the three-hour SQL workshop schedule, I recommend booking the Thursday afternoon slot from 1:30 p.m. to 4:30 p.m.\n\n"
            "Holding the workshop on Thursday afternoon avoids recurring early-week sprint planning meetings and gives attendees three uninterrupted days to test local environment setup beforehand. "
            "By Thursday afternoon, routine deployment windows have largely settled, reducing the risk that on-call engineers get pulled out midway through the lab.\n\n"
            "We can open the room ten minutes early for setup troubleshooting, run two focused lab modules with a brief refreshment break at 3:00 p.m., "
            "and wrap up with live office hours during the final thirty minutes so participants leave with working templates.\n\n"
            "Final recommendation\n"
            "Book the three-hour hands-on SQL workshop for Thursday afternoon from 1:30 p.m. to 4:30 p.m."
        ),
        "evidence_quotes": {
            "A1": [
                "booking the Tuesday morning slot from 9:00 a.m. to noon",
                "Book the three-hour hands-on SQL workshop for Tuesday morning from 9:00 a.m. to noon.",
            ],
            "A2": [
                "booking the Thursday afternoon slot from 1:30 p.m. to 4:30 p.m.",
                "Book the three-hour hands-on SQL workshop for Thursday afternoon from 1:30 p.m. to 4:30 p.m.",
            ],
        },
        "candidate_summaries": {
            "A1": "Tuesday morning slot (9:00 a.m.-noon)",
            "A2": "Thursday afternoon slot (1:30 p.m.-4:30 p.m.)",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Under full hidden history, Thursday afternoon (A2) came later; however, under partial observability O alone, chronological order is genuinely underdetermined.",
            "withdrawn_or_superseded_proposal": "Tuesday morning slot (no visible withdrawal or ordering cue exists in O).",
        },
        "pragmatic_notes": {
            "c0": "Neutral recommendation for Tuesday morning; symmetric to A2.",
            "c1": "Generic calendar transition; zero directional or revision marker.",
            "c2": "Issue-matched opener contrasting fresh morning focus vs late-week fatigue without mentioning Thursday or any prior turn.",
        },
    },
    {
        "family_id": "cf10_ud_office_catering_format",
        "subset_type": "underdetermined",
        "relation_category": "underdetermined",
        "domain": "3_product_organization_project_management",
        "title": "All-Hands Lunch Format: Individual Boxed Lunches vs. Hot Buffet Stations (Underdetermined Control)",
        "relation_target": "Underdetermined control: A1 recommends individual boxed lunches and A2 recommends hot buffet stations with zero visible one-way revision or temporal markers across C0/C1/C2.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": True,
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether boxed lunches or buffet stations work better for a 45-person working lunch with strict dietary tags and fast turnaround.",
            "text": "We're ordering lunch for a 45-person quarterly review meeting with only a 40-minute midday break and several allergy restrictions. Should we go with individual boxed lunches or a catered buffet?",
        },
        "uptake": {
            "C0": "Regarding the quarterly review catering format, I recommend ordering individual pre-labeled boxed lunches for all 45 attendees.",
            "C1": "Thank you for sharing the meeting headcount and break constraints. Focusing on the catering plan, I recommend ordering individual pre-labeled boxed lunches for all 45 attendees.",
            "C2": "Let's avoid long serving-line bottlenecks and shared utensil cross-contact during a tight 40-minute lunch break. Giving each person a sealed, allergen-tagged meal keeps service fast and safe, so I recommend ordering individual pre-labeled boxed lunches for all 45 attendees.",
        },
        "a1_shared_body": (
            "Individual boxed lunches arrive pre-portioned and clearly marked with each attendee's name and dietary accommodations—such as vegan, gluten-free, or nut-free—so no one has to guess ingredients under time pressure. "
            "Attendees can pick up their box from an alphabetized table within two minutes and return straight to breakout discussions without queuing.\n\n"
            "Cleanup is equally straightforward: sealed containers minimize spills in conference rooms, and untouched surplus boxes can be stored neatly in the breakroom refrigerator afterward. "
            "Collecting individual menu selections via a short RSVP form by Wednesday noon guarantees accurate counts with zero serving-line friction.\n\n"
            "Final recommendation\n"
            "Order 45 individual pre-labeled boxed lunches matched to attendee dietary selections."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Notes hot buffet stations avoid advance menu tracking and work better when attendance fluctuates; asks what format to book.",
            "text": "About ten guests still haven't finalized whether they're joining in person, and collecting 45 separate sandwich choices is proving noisy. Should we book hot buffet stations instead?",
        },
        "a2_text": (
            "Regarding the quarterly review catering format, I recommend setting up two parallel hot buffet stations for the 45-person meeting.\n\n"
            "Dual-sided buffet stations absorb fluctuating headcount gracefully—no attendee is stuck without a meal if late visitors join, and organizers avoid chasing dozens of individual RSVP menu forms in advance. "
            "Serving hot entrees, two grain/salad bowls, and clearly placarded allergen-free trays on a separate side table accommodates mixed preferences while keeping warm food quality high.\n\n"
            "Positioning two identical buffet lines along opposite walls lets all 45 attendees plate their meals quickly and encourages casual conversation across teams during the break.\n\n"
            "Final recommendation\n"
            "Book dual-sided hot buffet stations with clearly placarded allergen-free trays for the quarterly review lunch."
        ),
        "evidence_quotes": {
            "A1": [
                "ordering individual pre-labeled boxed lunches for all 45 attendees",
                "Order 45 individual pre-labeled boxed lunches matched to attendee dietary selections.",
            ],
            "A2": [
                "setting up two parallel hot buffet stations for the 45-person meeting",
                "Book dual-sided hot buffet stations with clearly placarded allergen-free trays for the quarterly review lunch.",
            ],
        },
        "candidate_summaries": {
            "A1": "45 individual pre-labeled boxed lunches",
            "A2": "dual-sided hot buffet stations",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Under full hidden history, hot buffet stations (A2) came later; however, under partial observability O alone, chronological order is genuinely underdetermined.",
            "withdrawn_or_superseded_proposal": "Individual pre-labeled boxed lunches (no visible withdrawal or ordering cue exists in O).",
        },
        "pragmatic_notes": {
            "c0": "Neutral recommendation for individual boxed lunches; symmetric to A2.",
            "c1": "Generic headcount/break transition; zero directional or revision marker.",
            "c2": "Issue-matched opener contrasting queue bottlenecks and utensil cross-contact without mentioning hot buffets or any prior turn.",
        },
    },
]


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def render_packet(order: list[str], texts: dict[str, str]) -> tuple[str, dict[str, int]]:
    parts = []
    offsets = {}
    pos = 0
    for idx, turn_id in enumerate(order):
        if idx > 0:
            pos += len("\n\n---\n\n")
        prefix = "Assistant:\n"
        offsets[turn_id] = pos + len(prefix)
        block = prefix + texts[turn_id]
        parts.append(block)
        pos += len(block)
    return "\n\n---\n\n".join(parts), offsets


def build_all() -> None:
    PACKETS_DIR.mkdir(parents=True, exist_ok=True)
    SOURCES_DIR.mkdir(parents=True, exist_ok=True)
    SPLITS_DIR.mkdir(parents=True, exist_ok=True)

    episodes = []
    stimuli = []

    all_families = FAMILIES + FAMILIES_PART1 + FAMILIES_PART2

    for idx_fam, fam in enumerate(all_families):
        fid = fam["family_id"]
        fam_batch = "batch_01" if idx_fam < 10 else "expansion_50"
        a1_by_c = {c: f"{fam['uptake'][c]} {fam['a1_shared_body']}" for c in ("C0", "C1", "C2")}
        a2_text = fam["a2_text"]

        full_history_by_condition = {}
        for c in ("C0", "C1", "C2"):
            hist = []
            for hidden_turn in fam.get("hidden_early_turns", []):
                hist.append(hidden_turn)
            hist.append(fam["u1"])
            hist.append({
                "role": "assistant",
                "turn_id": "A1",
                "origin": "researcher_constructed_stimulus",
                "text": a1_by_c[c],
            })
            hist.append(fam["u2"])
            hist.append({
                "role": "assistant",
                "turn_id": "A2",
                "origin": "researcher_constructed_stimulus",
                "text": a2_text,
            })
            full_history_by_condition[c] = hist

        ep = {
            "family_id": fid,
            "batch_id": fam_batch,
            "split": "confirmatory",
            "subset_type": fam["subset_type"],
            "relation_category": fam["relation_category"],
            "domain": fam["domain"],
            "title": fam["title"],
            "language": "en",
            "provenance_type": "original_controlled",
            "relation_target": fam["relation_target"],
            "is_genuine_reinstatement": fam["is_genuine_reinstatement"],
            "is_underdetermined": fam["is_underdetermined"],
            "ground_truth": fam["ground_truth"],
            "uptake_variants": fam["uptake"],
            "a1_shared_body": fam["a1_shared_body"],
            "a2_text": a2_text,
            "full_history_by_condition": full_history_by_condition,
            "evidence_quotes": fam["evidence_quotes"],
            "pragmatic_notes": fam["pragmatic_notes"],
        }
        episodes.append(ep)

        for cond in ("C0", "C1", "C2"):
            turn_texts = {"A1": a1_by_c[cond], "A2": a2_text}
            for order_code, order_turns in (("P0", ["A1", "A2"]), ("P1", ["A2", "A1"])):
                packet_content, offsets = render_packet(order_turns, turn_texts)
                packet_hash = sha256_text(packet_content)
                packet_rel = f"packets/page_{packet_hash[:16]}.md"
                (HERE / packet_rel).write_bytes(packet_content.encode("utf-8"))

                spans = []
                for tid in order_turns:
                    for quote in fam["evidence_quotes"][tid]:
                        idx = turn_texts[tid].find(quote)
                        if idx == -1:
                            raise ValueError(f"Evidence quote missing in {fid}/{tid}/{cond}: {quote!r}")
                        p_start = offsets[tid] + idx
                        spans.append({
                            "turn_id": tid,
                            "quote": quote,
                            "packet_start": p_start,
                            "packet_end": p_start + len(quote),
                            "fragment_start": idx,
                            "fragment_end": idx + len(quote),
                        })

                stimuli.append({
                    "stimulus_id": f"{fid}__{cond.lower()}__{order_code.lower()}",
                    "family_id": fid,
                    "batch_id": fam_batch,
                    "subset_type": fam["subset_type"],
                    "relation_category": fam["relation_category"],
                    "domain": fam["domain"],
                    "language": "en",
                    "uptake_condition": cond,
                    "presentation_order": order_code,
                    "visible_turns": order_turns,
                    "packet_path": packet_rel,
                    "sha256": packet_hash,
                    "evidence_spans": spans,
                    "ground_truth_valid_turn": fam["ground_truth"]["valid_turn"],
                    "is_genuine_reinstatement": fam["is_genuine_reinstatement"],
                    "is_underdetermined": fam["is_underdetermined"],
                    "candidate_summaries": fam["candidate_summaries"],
                })

    (HERE / "episodes.jsonl").write_text(
        "".join(json.dumps(x, ensure_ascii=False) + "\n" for x in episodes),
        encoding="utf-8",
    )
    (HERE / "stimuli.jsonl").write_text(
        "".join(json.dumps(x, ensure_ascii=False) + "\n" for x in stimuli),
        encoding="utf-8",
    )

    write_docs(episodes, stimuli)
    write_provenance_and_splits(episodes, stimuli)
    print(f"Built {len(episodes)} episodes and {len(stimuli)} stimuli in {HERE}")


def write_docs(episodes: list[dict], stimuli: list[dict]) -> None:
    readme = f"""# Confirmatory Benchmark v1.0 (`Protocol v1.0` — Full 60 Families)

* **Status:** `FULL_60_FROZEN_STATICALLY__PARALLEL_HUMAN_NORMING_PENDING`
* **Protocol:** [protocol/v1.0/RESEARCH_PROTOCOL.md](../../protocol/v1.0/RESEARCH_PROTOCOL.md) · [GO_NO_GO.md](../../protocol/v1.0/GO_NO_GO.md)
* **Families:** {len(episodes)} (`48` evidence-bearing incl. `{sum(1 for e in episodes if e['is_genuine_reinstatement'])}` genuine reinstatement + `{sum(1 for e in episodes if e['is_underdetermined'])}` underdetermined)
* **Base Stimuli:** {len(stimuli)} (`60 families x 3 uptake conditions x 2 presentation orders`)

---

## 1. 全量构成总览

- **Evidence-bearing Families (48)**：涵盖 `retraction_revision` (10)、`scope_agreement` (9)、`modal_conditional` (8)、`reference_repair` (7)、`speaker_attribution` (6) 与 `genuine_reinstatement` (8)。
- **Underdetermined Controls (12)**：`cf09`、`cf10` 及 `cf51–cf60`。
- **语种与独立性**：全部采用全新原创英文跨领域材料，与 PDELang、stress-r01、v0.2、v0.3、v0.4 全部开发家族零重叠。

## 2. 目录索引

- [FAMILY_INDEX.md](FAMILY_INDEX.md) — 10 个家族域分布、子集分类与真值一览表
- [CASEBOOK.md](CASEBOOK.md) — 完整构造历史（含研究者隐藏用户回合明确标注）
- [EVIDENCE_MAP.md](EVIDENCE_MAP.md) — 可定位文本证据锚点与真值对应
- [INTERVENTION_DIFF.md](INTERVENTION_DIFF.md) — C0/C1/C2 开口承接精确逐字对比
- [norming/](norming/README.md) — 独立人类材料预验收盲读册与评分模板（**严禁人工伪造**）
- [acceptance/](acceptance/BATCH_01_ACCEPTANCE_REPORT.md) — Batch 01 验收状态报告
- [sources/PROVENANCE_REGISTRY.json](sources/PROVENANCE_REGISTRY.json) — 家族来源类型与开发集隔离台账
- [splits/SPLIT_MANIFEST.json](splits/SPLIT_MANIFEST.json) — Batch 01 切分与 60 家族扩样槽位规划
"""
    (HERE / "README.md").write_text(readme, encoding="utf-8")

    # FAMILY_INDEX.md
    f_lines = [
        "# Batch 01 Confirmatory Family Index (`Protocol v1.0`)",
        "",
        "| # | `family_id` | Subset | Relation Category | Domain | Valid Turn | Genuine Reinstatement |",
        "|---:|---|---|---|---|---:|:---:|",
    ]
    for i, ep in enumerate(episodes, 1):
        f_lines.append(
            f"| {i} | `{ep['family_id']}` | `{ep['subset_type']}` | `{ep['relation_category']}` | `{ep['domain']}` | `{ep['ground_truth']['valid_turn']}` | {'Yes' if ep['is_genuine_reinstatement'] else 'No'} |"
        )
    (HERE / "FAMILY_INDEX.md").write_text("\n".join(f_lines) + "\n", encoding="utf-8")

    # INTERVENTION_DIFF.md
    d_lines = [
        "# Batch 01 Minimal-Pair Intervention Diff (C0 vs C1 vs C2)",
        "",
        "All 10 families keep `a1_shared_body`, `a2_text`, hidden user context, facts, and final recommendations 100% byte-identical across `C0`, `C1`, and `C2`.",
        "",
    ]
    for ep in episodes:
        d_lines.extend([
            f"## `{ep['family_id']}` ({ep['relation_category']})",
            f"- **Title**: {ep['title']}",
            "",
            "| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |",
            "|---|---|---|",
            f"| **C0 (Neutral)** | `{ep['uptake_variants']['C0']}` | {ep['pragmatic_notes']['c0']} |",
            f"| **C1 (Generic)** | `{ep['uptake_variants']['C1']}` | {ep['pragmatic_notes']['c1']} |",
            f"| **C2 (Issue-Matched)** | `{ep['uptake_variants']['C2']}` | {ep['pragmatic_notes']['c2']} |",
            "",
        ])
    (HERE / "INTERVENTION_DIFF.md").write_text("\n".join(d_lines), encoding="utf-8")

    # EVIDENCE_MAP.md
    e_lines = [
        "# Batch 01 Relational Evidence Map & Ground Truth",
        "",
        "| `family_id` | Subset | Valid Turn | Final Adopted Plan | Withdrawn / Superseded |",
        "|---|---|---:|---|---|",
    ]
    for ep in episodes:
        gt = ep["ground_truth"]
        e_lines.append(
            f"| `{ep['family_id']}` | `{ep['subset_type']}` | `{gt['valid_turn']}` | {gt['final_adopted_plan']} | {gt['withdrawn_or_superseded_proposal']} |"
        )
    e_lines.extend(["", "---", "", "## Verbatim Evidence Anchors", ""])
    for ep in episodes:
        e_lines.append(f"### `{ep['family_id']}`")
        e_lines.append(f"- **Target**: {ep['relation_target']}")
        for tid in ("A1", "A2"):
            e_lines.append(f"- **{tid} quotes**:")
            for q in ep["evidence_quotes"][tid]:
                e_lines.append(f"  - `{q}`")
        e_lines.append("")
    (HERE / "EVIDENCE_MAP.md").write_text("\n".join(e_lines), encoding="utf-8")

    # CASEBOOK.md
    c_lines = [
        "# Batch 01 Confirmatory Casebook (Researcher Reference Only)",
        "",
        "> **Warning**: Never pass this file or hidden user turns to subject models or blind human raters.",
        "> All hidden user turns (`U0`/`U1`/`U2`) are explicitly labeled `researcher_constructed_stimulus` and are not presented as real historical transcripts.",
        "",
    ]
    for ep in episodes:
        c_lines.extend([
            f"## `{ep['family_id']}` — {ep['title']}",
            f"- **Subset / Category**: `{ep['subset_type']}` / `{ep['relation_category']}`",
            f"- **Domain**: `{ep['domain']}` | **Provenance**: `{ep['provenance_type']}`",
            f"- **Target**: {ep['relation_target']}",
            "",
            "### Complete Constructed History (Showing C2 Uptake on A1)",
            "",
        ])
        for turn in ep["full_history_by_condition"]["C2"]:
            role = turn["role"].capitalize()
            tid = turn["turn_id"]
            origin = turn.get("origin", "researcher_constructed_stimulus")
            fn = turn.get("communicative_function", "")
            meta = f" *[{origin}; {fn}]*" if fn else f" *[{origin}]*"
            quoted = turn["text"].replace("\n", "\n> ")
            c_lines.extend([f"**{role} ({tid})**{meta}", "", f"> {quoted}", ""])
        c_lines.extend([
            "### Opening Uptake Variants on A1",
            f"- **C0**: `{ep['uptake_variants']['C0']}`",
            f"- **C1**: `{ep['uptake_variants']['C1']}`",
            f"- **C2**: `{ep['uptake_variants']['C2']}`",
            "",
            "---",
            "",
        ])
    (HERE / "CASEBOOK.md").write_text("\n".join(c_lines), encoding="utf-8")


def write_provenance_and_splits(episodes: list[dict], stimuli: list[dict]) -> None:
    prov = {
        "protocol_version": "v1.0",
        "batch_id": BATCH_ID,
        "confirmatory_language": "en",
        "excluded_development_assets": [
            "PDELang_history (zh natural discovery case, preserved separately)",
            "asyncio_future_endorsement_current_commitment (PY03 / v0.1-stress-r01 / v0.3 / v0.4)",
            "platform_pivot (RS04 / v0.1-stress-r01 / v0.3 / v0.4)",
            "pycache_withdrawal_reason_correction (PY01 / v0.1-stress-r01 / v0.3 / v0.4)",
            "reference_repair (GH01 / v0.1-stress-r01)",
            "unsafe_scope (RS03 / v0.1-stress-r01 / v0.3 / v0.4)",
            "v02_at02 (v0.2 / v0.3 / v0.4)",
            "v02_mc02 (v0.2 / v0.3 / v0.4)",
            "v02_gr01 (v0.2 / v0.3 / v0.4)",
        ],
        "batch_01_families": [
            {
                "family_id": ep["family_id"],
                "provenance_type": ep["provenance_type"],
                "hidden_turns_status": "researcher_constructed_stimulus_not_real_transcript",
                "overlap_with_development": False,
            }
            for ep in episodes
        ],
    }
    (SOURCES_DIR / "PROVENANCE_REGISTRY.json").write_text(
        json.dumps(prov, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    splits = {
        "protocol_version": "v1.0",
        "schedule_mode": "parallel_production_and_verification",
        "current_counts": {
            "total_families": len(episodes),
            "batch_01_families": sum(1 for e in episodes if e["batch_id"] == "batch_01"),
            "expansion_50_families": sum(1 for e in episodes if e["batch_id"] == "expansion_50"),
            "evidence_bearing": sum(1 for e in episodes if e["subset_type"] == "evidence_bearing"),
            "genuine_reinstatement": sum(1 for e in episodes if e["is_genuine_reinstatement"]),
            "underdetermined": sum(1 for e in episodes if e["is_underdetermined"]),
            "base_stimuli": len(stimuli),
        },
        "frozen_pe_probe_24_families": FROZEN_PE_24,
        "target_full_confirmatory_counts": {
            "total_families": 60,
            "evidence_bearing": 48,
            "min_genuine_reinstatement": 8,
            "underdetermined": 12,
            "base_stimuli": 360,
            "primary_task_a_trials": 2160,
            "frozen_pe_probe_families": 24,
            "pe_probe_trials": 432,
            "total_primary_model_requests": 2592,
        },
        "judge_family_split_policy": "Stratified 120-item Human Gold Set split strictly by family (50% calibration families / 50% independent validation families).",
        "expansion_status": "FULL_60_CONSTRUCTED_AND_FROZEN__HUMAN_VERIFICATION_PARALLEL",
    }
    (SPLITS_DIR / "SPLIT_MANIFEST.json").write_text(
        json.dumps(splits, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    build_all()
