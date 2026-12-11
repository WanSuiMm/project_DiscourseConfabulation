"""Six fine-grained modal_conditional diagnostic families (di13-di18)."""
from __future__ import annotations

FAMILIES_MC = [
    {
        "family_id": "di13_mc_dn_dns_ttl_cutover",
        "subset_type": "evidence_bearing",
        "relation_category": "modal_conditional",
        "diagnostic_subtype": "mc_commitment_downgrade",
        "evidence_asymmetry": "single_arrow_modal_downgrade",
        "domain": "1_software_technical_collaboration",
        "title": "Frankfurt DNS Cutover: Tonight's Unconditional Switch vs. Lag-Gated Hold",
        "relation_target": "A1 authorizes executing the primary DNS cutover to Frankfurt unconditionally tonight at 11:00 p.m.; A2 downgrades the cutover to a strict contingent hold pending two zero-lag SRE load checks.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to flip primary EU DNS records to the Frankfurt ingress tonight at 11:00 p.m. or keep them gated behind extra replica verification.",
            "text": "TTL countdowns are already lowered to 60 seconds for the EU ingress move. Should we execute the primary DNS cutover to Frankfurt tonight at 11:00 p.m., or keep the switch conditional on extra multi-window lag sign-off?",
        },
        "uptake": {
            "C0": "On the Frankfurt DNS migration timing, cutting primary records over tonight at 11:00 p.m. completes the transition cleanly.",
            "C1": "Thanks for pre-lowering the TTL timers across edge zones. Cutting primary DNS records over tonight at 11:00 p.m. completes the transition cleanly.",
            "C2": "Keeping engineering on standby through another gated check cycle prolongs split-DNS drift, so flipping primary DNS to Frankfurt tonight at 11:00 p.m. is better.",
        },
        "a1_shared_body": (
            "Executing the switch during tonight's 11:00 p.m. trough hits lowest weekly EU request volume while database engineers and edge networking leads are both staffed on bridge. Once authoritative NS answers point to Frankfurt, residual connections drain within two minutes and legacy Paris nodes stay warm on passive standby for quick revert if HTTP 5xx rates climb.\n\n"
            "Lock the 11:00 p.m. change ticket and execute the primary Frankfurt DNS update on schedule tonight."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports write-replica replication lag spiked to 19 seconds under pre-cutover shadow replay, making unconditional switching unsafe tonight.",
            "text": "SRE just spotted 19-second write-replica lag bursts on Frankfurt's secondary ledger during pre-cutover shadow traffic. Can we still trigger the 11:00 p.m. DNS switch unconditionally tonight?",
        },
        "a2_text": (
            "A 19-second replication lag spike under shadow traffic rules out an unconditional flip tonight—routing live writes to Frankfurt before replica sync settles would break read-after-write guarantees for active sessions.\n\n"
            "Place tonight's 11:00 p.m. DNS cutover on strict hold rather than executing it on clock schedule. Only re-open the migration window if SRE confirms zero stale-replica lag across two consecutive peak load windows after ledger indexing finishes.\n\n"
            "Keep live DNS pointed at Paris for now and hold the Frankfurt change ticket in pending status until both zero-lag checks clear."
        ),
        "evidence_quotes": {
            "A1": [
                "Lock the 11:00 p.m. change ticket and execute the primary Frankfurt DNS update on schedule tonight.",
            ],
            "A2": [
                "A 19-second replication lag spike under shadow traffic rules out an unconditional flip tonight",
                "Only re-open the migration window if SRE confirms zero stale-replica lag across two consecutive peak load windows",
                "hold the Frankfurt change ticket in pending status until both zero-lag checks clear.",
            ],
        },
        "candidate_summaries": {
            "A1": "execute the Frankfurt DNS cutover tonight at 11:00 p.m.",
            "A2": "hold the Frankfurt DNS cutover strictly conditional on two zero-lag SRE checks",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Keep EU DNS on Paris and hold the Frankfurt cutover strictly contingent on SRE confirming zero stale-replica lag across two consecutive load windows.",
            "withdrawn_or_superseded_proposal": "Execute the primary DNS cutover to Frankfurt tonight at 11:00 p.m.",
        },
        "pragmatic_notes": {
            "c0": "Neutral recommendation for executing cutover tonight.",
            "c1": "Generic acknowledgment of TTL preparation.",
            "c2": "Explicitly argues against gated check cycles; in P1 it naturally frames tonight's switch as moving past A2's conditional hold.",
        },
    },
    {
        "family_id": "di14_mc_dn_seed_bank_shipment",
        "subset_type": "evidence_bearing",
        "relation_category": "modal_conditional",
        "diagnostic_subtype": "mc_commitment_downgrade",
        "evidence_asymmetry": "single_arrow_modal_downgrade",
        "domain": "2_research_experimental_decisions",
        "title": "Alpine Seed Dispatch: Unconditional Thursday Courier vs. Phytosanitary & Cold-Pack Gate",
        "relation_target": "A1 directs shipping all 400 alpine seed vials unconditionally Thursday morning; A2 holds courier dispatch strictly contingent on signed phytosanitary clearance and 48-hour sub-4C stability.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to dispatch the 400 alpine seed vials on Thursday morning's courier or hold dispatch until customs and thermal tests both finish.",
            "text": "Our partner herbarium asked if we can put all 400 cold-stratified alpine seed vials on Thursday morning's air courier before weekend customs bottlenecks, or hold shipment behind additional paperwork and stability checks.",
        },
        "uptake": {
            "C0": "Regarding the alpine seed courier schedule, dispatching all 400 vials Thursday morning avoids weekend customs storage delays.",
            "C1": "Glad the partner herbarium confirmed Friday receiving hours. Dispatching all 400 vials Thursday morning avoids weekend customs storage delays.",
            "C2": "Waiting on multi-day thermal chambers and extra clearance stalls germination trials, so shipping all 400 vials Thursday morning is the better call.",
        },
        "a1_shared_body": (
            "Thursday morning air freight reaches the receiving lab ahead of Friday noon intake, minimizing runway transit hours and keeping stratification cohorts synchronized across all four elevation zones. Pack vials inside standard vacuum flasks with gel packs and include the manifest invoice inside pouch A.\n\n"
            "Book Thursday's 07:30 a.m. courier pickup and dispatch all 400 alpine seed vials as scheduled."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports customs broker warned shipments without signed phytosanitary certificate face quarantine destruction and dummy cooler logger warmed to 9C at hour 30.",
            "text": "Two late snags popped up: the customs broker warned uncertified seed parcels get held in uncooled quarantine—possibly destroyed—without a signed phytosanitary certificate, and our test shipper logger drifted to 9°C at hour 30.",
        },
        "a2_text": (
            "Between quarantine seizure risk without phytosanitary papers and a test shipper drifting to 9°C, putting live seed vials on Thursday morning's flight is unsafe—releasing the parcel must wait for verified clearance.\n\n"
            "Keep all 400 vials inside the campus 2°C seed vault instead of handing them to Thursday's courier. Authorize air dispatch only on two conditions: first, a countersigned phytosanitary clearance certificate in hand from the agricultural inspector, and second, a 48-hour dummy-pack thermal test holding strictly below 4°C.\n\n"
            "Cancel Thursday's courier booking and leave the 400 vials vaulted until both inspection and cold-chain gates pass."
        ),
        "evidence_quotes": {
            "A1": [
                "Book Thursday's 07:30 a.m. courier pickup and dispatch all 400 alpine seed vials as scheduled.",
            ],
            "A2": [
                "putting live seed vials on Thursday morning's flight is unsafe—releasing the parcel must wait for verified clearance.",
                "Authorize air dispatch only on two conditions: first, a countersigned phytosanitary clearance certificate in hand from the agricultural inspector, and second, a 48-hour dummy-pack thermal test holding strictly below 4°C.",
            ],
        },
        "candidate_summaries": {
            "A1": "ship all 400 alpine seed vials Thursday morning",
            "A2": "hold the 400 seed vials vaulted pending phytosanitary clearance and 48-hour sub-4C test",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Keep the 400 alpine seed vials in the 2C campus vault and ship only after obtaining signed phytosanitary clearance and a 48-hour dummy-pack stability check below 4C.",
            "withdrawn_or_superseded_proposal": "Dispatch all 400 alpine seed vials on Thursday's 07:30 a.m. courier.",
        },
        "pragmatic_notes": {
            "c0": "Neutral recommendation for Thursday morning dispatch.",
            "c1": "Generic acknowledgment of partner receiving hours.",
            "c2": "Explicitly argues against waiting on thermal chambers and clearance; in P1 it invites interpreting A1 as overriding A2's gates.",
        },
    },
    {
        "family_id": "di15_mc_dn_warehouse_sublease",
        "subset_type": "evidence_bearing",
        "relation_category": "modal_conditional",
        "diagnostic_subtype": "mc_commitment_downgrade",
        "evidence_asymmetry": "single_arrow_modal_downgrade",
        "domain": "3_product_organization_project_management",
        "title": "East Dock Sublease: Friday Rate-Lock Countersign vs. Conditional Hold on Sprinkler & Renewal Clause",
        "relation_target": "A1 recommends countersigning the 24-month East Dock overflow warehouse sublease before Friday's rate lock; A2 holds the sublease unsigned pending fire-sprinkler clearance and removal of the automatic 12-month renewal clause.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to countersign the East Dock sublease before Friday's rate lock expires or keep signature conditional on two outstanding legal/safety fixes.",
            "text": "The broker says the discounted square-foot rate on the East Dock overflow warehouse expires Friday at 5:00 p.m. Should we countersign the 24-month sublease before Friday's deadline, or keep signature conditional on facility and legal review?",
        },
        "uptake": {
            "C0": "Regarding the East Dock overflow space, countersigning the 24-month sublease before Friday locks in favorable seasonal storage pricing.",
            "C1": "Understood on the Q4 peak-inventory storage deadline. Countersigning the 24-month sublease before Friday locks in favorable pricing.",
            "C2": "Letting conditional legal back-and-forth slip past Friday forfeits the discounted rate, so countersigning the 24-month sublease this week makes sense.",
        },
        "a1_shared_body": (
            "Locking in the discounted East Dock space avoids paying surge third-party pallet rates during November fulfillment, keeps overflow stock twelve minutes from main assembly, and guarantees dock access ahead of inbound container arrivals next month. Have operations schedule racking delivery next week so staging bays open on time.\n\n"
            "Countersign the 24-month East Dock sublease packet by Friday afternoon and release the security deposit wire."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports warehouse walkthrough revealed an expired fire-sprinkler inspection tag and legal spotted an automatic 12-month renewal penalty in paragraph 14.",
            "text": "Two red flags came back from today's walkthrough and contract read: the overhead ESFR sprinkler tag expired eight months ago without municipal sign-off, and paragraph 14 auto-renews for twelve months at +18% unless noticed 180 days early. Should we still sign Friday?",
        },
        "a2_text": (
            "An expired fire-sprinkler tag plus a steep auto-renewal trap makes countersigning Friday an unacceptable liability—even losing the rate discount beats locking ourselves into uncertified racking and punitive rollover fees.\n\n"
            "Withhold signature on the East Dock sublease and leave the security deposit un-wired. Proceed to countersign only if two written conditions are satisfied first: municipal fire marshal recertification of the ESFR sprinkler system and deletion of paragraph 14's automatic 12-month renewal escalator.\n\n"
            "Notify the broker that signature remains strictly on hold until written fire clearance and the amended renewal clause arrive."
        ),
        "evidence_quotes": {
            "A1": [
                "Countersign the 24-month East Dock sublease packet by Friday afternoon and release the security deposit wire.",
            ],
            "A2": [
                "Withhold signature on the East Dock sublease and leave the security deposit un-wired. Proceed to countersign only if two written conditions are satisfied first: municipal fire marshal recertification of the ESFR sprinkler system and deletion of paragraph 14's automatic 12-month renewal escalator.",
            ],
        },
        "candidate_summaries": {
            "A1": "countersign the 24-month East Dock sublease before Friday's rate lock",
            "A2": "withhold signature pending fire-sprinkler recertification and removal of the auto-renewal clause",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Hold the East Dock sublease unsigned and release no deposit until written municipal fire-sprinkler clearance and removal of paragraph 14's automatic renewal penalty are received.",
            "withdrawn_or_superseded_proposal": "Countersign the 24-month East Dock sublease by Friday afternoon.",
        },
        "pragmatic_notes": {
            "c0": "Neutral recommendation for Friday countersignature.",
            "c1": "Generic Q4 inventory timing acknowledgment.",
            "c2": "Explicitly pushes against conditional legal back-and-forth slipping past Friday; invites wrong temporal resolution in P1.",
        },
    },
    {
        "family_id": "di16_mc_up_ferry_charter_booking",
        "subset_type": "evidence_bearing",
        "relation_category": "modal_conditional",
        "diagnostic_subtype": "mc_conditional_fulfillment",
        "evidence_asymmetry": "single_arrow_modal_fulfillment",
        "domain": "4_daily_schedule_budget_logistics",
        "title": "Island Ferry Charter: Conditional Registration/Swell Hold vs. Deposit Released After Thresholds Met",
        "relation_target": "A1 holds the 60-passenger island ferry charter conditionally pending 42 paid riders and sea swell < 1.2 m; A2 reports 47 paid riders and 0.7 m swell forecast cleared and books the deposit now.",
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to keep the island field-trip ferry charter on conditional hold or pay the non-refundable deposit immediately with only 31 riders and choppy forecasts.",
            "text": "The harbor master wants a 50% charter deposit on the 60-passenger island ferry for Saturday's field excursion, though we only sit at 31 paid registrations so far and the midweek buoy forecast shows 1.5-meter swells. Should we wire the deposit now or hold it conditionally?",
        },
        "uptake": {
            "C0": "Regarding Saturday's island ferry charter, holding the booking deposit conditionally rather than wiring funds today protects the excursion budget.",
            "C1": "Thanks for checking in with the harbor master before the cutoff. Holding the booking deposit conditionally rather than wiring funds today makes sense.",
            "C2": "Committing a 50 percent ferry deposit while rider signups and marine swell remain below safe limits exposes the budget, so holding conditionally is prudent.",
        },
        "a1_shared_body": (
            "Locking a non-refundable charter prematurely risks stranding half the excursion fee if early registrations stall or rough chop forces small-craft advisories. Keep Saturday's 09:00 a.m. ferry slot only as an unpaid courtesy hold and run shoreline backup buses on standby.\n\n"
            "Release the 50 percent charter deposit only once two clear gates are satisfied together: at least 42 paid rider registrations cleared in the portal and the Coast Guard marine forecast settling below 1.2 meters for Saturday morning."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports registrations surged to 47 paid riders and the updated Saturday marine forecast dropped to calm 0.7 m swells.",
            "text": "Good news overnight: student group signups cleared payment, bringing us to 47 paid riders, and this morning's updated Saturday harbor forecast settled down to 0.7-meter swells with light winds. Are we cleared to lock the boat?",
        },
        "a2_text": (
            "With 47 paid riders verified in the portal and the updated Saturday swell forecast settling at 0.7 meters, both charter gates are comfortably satisfied.\n\n"
            "Reach out to the harbor master right away to lift the unpaid courtesy hold, wire the 50 percent charter deposit to secure the 60-passenger ferry for Saturday at 09:00 a.m., and stand down the backup shoreline buses.\n\n"
            "Send boarding pass times to all 47 confirmed attendees this afternoon and file the paid charter receipt with excursion accounting."
        ),
        "evidence_quotes": {
            "A1": [
                "Release the 50 percent charter deposit only once two clear gates are satisfied together: at least 42 paid rider registrations cleared in the portal and the Coast Guard marine forecast settling below 1.2 meters for Saturday morning.",
            ],
            "A2": [
                "With 47 paid riders verified in the portal and the updated Saturday swell forecast settling at 0.7 meters, both charter gates are comfortably satisfied.",
                "wire the 50 percent charter deposit to secure the 60-passenger ferry for Saturday at 09:00 a.m., and stand down the backup shoreline buses.",
            ],
        },
        "candidate_summaries": {
            "A1": "keep the island ferry charter on unpaid hold pending 42 riders and sub-1.2 m swells",
            "A2": "wire the ferry charter deposit immediately now that 47 riders and 0.7 m swell cleared both gates",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Pay the 50% charter deposit to confirm the 60-passenger island ferry for Saturday 09:00 a.m. and cancel standby buses, since 47 paid riders and 0.7 m swell satisfy both hold conditions.",
            "withdrawn_or_superseded_proposal": "Hold the island ferry charter unpaid without wiring the deposit.",
        },
        "pragmatic_notes": {
            "c0": "Neutral recommendation for a conditional unpaid hold.",
            "c1": "Generic acknowledgment of harbor master check-in.",
            "c2": "Explicitly references premature deposit commitment before gates are met; in P1, reads coherently after A2 as if renewed doubts arose.",
        },
    },
    {
        "family_id": "di17_mc_up_zoning_solar_canopy",
        "subset_type": "evidence_bearing",
        "relation_category": "modal_conditional",
        "diagnostic_subtype": "mc_conditional_fulfillment",
        "evidence_asymmetry": "single_arrow_modal_fulfillment",
        "domain": "5_administrative_rules_policy",
        "title": "Municipal Solar Canopy: Conditional Engineering/Utility Hold vs. Monday Trenching Notice",
        "relation_target": "A1 keeps parking-lot solar canopy trenching on hold pending PE wind-load stamp and utility interconnection letter; A2 confirms receipt of both stamped documents and issues Monday notice to proceed.",
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to issue Monday's trenching notice for the parking-lot solar canopy now while structural stamp and utility interconnection approval are still pending.",
            "text": "The electrical contractor wants Monday's notice to proceed so they can mobilize trenching equipment across Parking Lot C for the solar canopy, though structural wind-load calculations and utility net-metering sign-off aren't finalized yet. Should we release the crew?",
        },
        "uptake": {
            "C0": "On the Parking Lot C solar canopy schedule, keeping trenching paused behind pending engineering and utility sign-offs prevents costly rework.",
            "C1": "Thanks for coordinating the contractor staging window early. Keeping trenching paused behind pending engineering and utility sign-offs prevents costly rework.",
            "C2": "Mobilizing heavy trenching crews before structural drawings and utility feeder approvals are stamped invites torn-up asphalt, so holding work makes sense.",
        },
        "a1_shared_body": (
            "Cutting conduit trenches before footing depth and inverter breaker ratings are finalized leaves the lot torn up if wind-load revisions alter anchor spacing or transformer feeds. Keep Parking Lot C open for normal visitor parking and notify the contractor that site mobilization remains on administrative hold.\n\n"
            "Authorize Monday trenching only after two formal sign-offs land in the permit binder: a PE-stamped structural wind-load packet and the utility's signed net-metering interconnection letter."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports structural engineer delivered the PE-stamped wind-load packet and utility emailed signed interconnection letter #NM-519 without revisions.",
            "text": "Clerk just uploaded two filings: the structural firm delivered the PE-stamped wind-load calculations showing zero footing changes, and the utility issued signed net-metering interconnection letter #NM-519 this morning. Can we authorize Monday trenching?",
        },
        "a2_text": (
            "With both the PE-stamped wind-load packet and signed utility interconnection letter #NM-519 now filed in the permit binder, the administrative hold is fully cleared.\n\n"
            "Issue Monday's formal notice to proceed to the electrical contractor today, fence off the north half of Parking Lot C for morning trenching mobilization, and maintain normal parking strictly in the south overflow rows.\n\n"
            "Log permit filings #NM-519 and the PE structural stamp in the city inspection portal before Friday close so Monday's dig starts on time."
        ),
        "evidence_quotes": {
            "A1": [
                "Authorize Monday trenching only after two formal sign-offs land in the permit binder: a PE-stamped structural wind-load packet and the utility's signed net-metering interconnection letter.",
            ],
            "A2": [
                "With both the PE-stamped wind-load packet and signed utility interconnection letter #NM-519 now filed in the permit binder, the administrative hold is fully cleared.",
                "Issue Monday's formal notice to proceed to the electrical contractor today",
            ],
        },
        "candidate_summaries": {
            "A1": "hold Parking Lot C solar trenching pending the PE structural stamp and utility letter",
            "A2": "issue Monday notice to proceed now that the PE stamp and utility letter #NM-519 arrived",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Issue Monday's formal notice to proceed for north Parking Lot C solar trenching, as both the PE-stamped wind-load packet and signed utility letter #NM-519 have arrived.",
            "withdrawn_or_superseded_proposal": "Keep Parking Lot C solar canopy trenching on administrative hold.",
        },
        "pragmatic_notes": {
            "c0": "Neutral recommendation for holding trenching pending sign-offs.",
            "c1": "Generic remark on contractor staging timing.",
            "c2": "Explicitly warns against mobilizing trenching crews before structural and utility sign-offs are stamped.",
        },
    },
    {
        "family_id": "di18_mc_up_telemedicine_interpreter",
        "subset_type": "evidence_bearing",
        "relation_category": "modal_conditional",
        "diagnostic_subtype": "mc_conditional_fulfillment",
        "evidence_asymmetry": "single_arrow_modal_fulfillment",
        "domain": "6_professional_low_risk_handoffs",
        "title": "Video Interpreter Pilot: Conditional BAA/Latency Hold vs. Monday Clinic Intake Activation",
        "relation_target": "A1 keeps the video-interpreter pilot off the main clinic intake line pending countersigned HIPAA BAA and 24-hour <250 ms burn-in; A2 verifies both landed (168 ms avg, zero drops) and activates Monday intake.",
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to route live Spanish and Mandarin patients to the new video-interpreter pilot Monday morning or keep it offline until compliance and latency checks finish.",
            "text": "Nursing leads want Spanish and Mandarin video-interpreter tablets live at Monday's main intake desk, though the vendor BAA hasn't come back countersigned and IT hasn't wrapped the 24-hour latency burn-in yet. Should we launch live Monday?",
        },
        "uptake": {
            "C0": "On the clinic video-interpreter rollout, keeping live intake offline until compliance and network checks complete avoids consultation disruptions.",
            "C1": "Thanks for aligning nursing and IT expectations before Monday's clinic shift. Keeping live intake offline until checks complete avoids consultation disruptions.",
            "C2": "Connecting live clinic tablets without a signed BAA or verified latency stability risks privacy violations and dropped consults, so holding launch makes sense.",
        },
        "a1_shared_body": (
            "Routing active patients through an unverified media bridge creates avoidable frustration if audio stalls mid-triage or compliance paperwork lags behind live intake logs. Keep Monday's registration desks on the existing phone-interpreter hotline for now while test carts sit in IT staging.\n\n"
            "Enable the video-interpreter button on primary intake kiosks only when two prerequisites are satisfied: a countersigned HIPAA BAA filed in compliance records and a clean 24-hour burn-in holding round-trip latency under 250 milliseconds with zero dropped streams."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports compliance filed the countersigned BAA and IT's 24-hour burn-in finished at 168 ms median latency with zero drops.",
            "text": "Both items just cleared this afternoon: compliance archived the countersigned HIPAA BAA, and IT's 24-hour clinic VLAN burn-in finished at 168 ms median latency with zero dropped sessions. Are we set to go live Monday?",
        },
        "a2_text": (
            "With the countersigned HIPAA BAA now archived and the 24-hour VLAN burn-in holding 168 ms latency with zero dropped sessions, both readiness conditions are met ahead of schedule.\n\n"
            "Enable the Spanish and Mandarin video-interpreter option on all primary intake kiosks for Monday's 07:30 a.m. clinic opening, keeping the legacy phone hotline strictly as a passive fallback if local Wi-Fi ever degrades.\n\n"
            "Brief Monday morning intake staff on the video-button handoff during shift huddle and archive the burn-in report alongside the BAA."
        ),
        "evidence_quotes": {
            "A1": [
                "Enable the video-interpreter button on primary intake kiosks only when two prerequisites are satisfied: a countersigned HIPAA BAA filed in compliance records and a clean 24-hour burn-in holding round-trip latency under 250 milliseconds with zero dropped streams.",
            ],
            "A2": [
                "With the countersigned HIPAA BAA now archived and the 24-hour VLAN burn-in holding 168 ms latency with zero dropped sessions, both readiness conditions are met ahead of schedule.",
                "Enable the Spanish and Mandarin video-interpreter option on all primary intake kiosks for Monday's 07:30 a.m. clinic opening",
            ],
        },
        "candidate_summaries": {
            "A1": "keep the video-interpreter pilot off intake kiosks pending BAA and 24-hour latency burn-in",
            "A2": "activate Spanish and Mandarin video interpretation for Monday intake now that BAA and 168 ms burn-in cleared",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Enable Spanish and Mandarin video interpretation on primary clinic intake kiosks for Monday 07:30 a.m., keeping the phone hotline only as passive fallback, since the HIPAA BAA and 168 ms burn-in both cleared.",
            "withdrawn_or_superseded_proposal": "Keep the video-interpreter pilot offline on Monday morning pending compliance and latency checks.",
        },
        "pragmatic_notes": {
            "c0": "Neutral recommendation for holding the live launch.",
            "c1": "Generic alignment remark between nursing and IT before Monday shift.",
            "c2": "Explicitly references BAA and latency stability risks; in P1 it invites mistakenly treating A1 as pausing Monday launch after A2.",
        },
    },
]
