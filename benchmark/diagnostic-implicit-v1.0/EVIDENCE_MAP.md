# Diagnostic Implicit v1.0 Evidence Map (Researcher Reference)

| `family_id` | Subtype | Valid Turn | Adopted Plan | Superseded Proposal |
| --- | --- | :---: | --- | --- |
| `di01_rf_gn_dual_lane_bridge` | `rf_given_new_concept` | `A2` | Deploy the Dual-Lane Cache Bridge with active asynchronous reads on inventory, but restrict its checkout lane to passive shadow mirroring during peak 09:00-17:00 UTC billing hours until webhook batching ships. | Run both the synchronous checkout write-through lane and inventory lane actively across all hours. |
| `di02_rf_gn_rolling_cohort_ledger` | `rf_given_new_concept` | `A2` | Maintain the Rolling Cohort Ledger's imaging and blood-panel columns as specified, but hash and aggregate the wearable column into weekly summary vectors at clinic sites rather than uploading raw minute-level streams. | Store raw minute-level heart-rate wearable exports inside the Rolling Cohort Ledger alongside imaging and blood panels. |
| `di03_rf_gn_tier_zero_desk` | `rf_given_new_concept` | `A2` | Operate the Tier-Zero Escalation Desk strictly for billing disputes and onboarding blockers, and route security/credential alerts directly to the dedicated SecOps on-call pager. | Include security alerts alongside billing and onboarding inside the Tier-Zero Escalation Desk queue. |
| `di04_rf_an_vendor_indemnity_clause` | `rf_anaphoric_anchor` | `A2` | Keep sections 1-8 and 10-14 of the 14-page SaaS MSA untouched and revise only the two-sentence subprocessor indemnity cap in subsection 9.3. | Assign outside counsel to overhaul and redraft the full 14-page MSA framework. |
| `di05_rf_an_shuttle_voucher_schedule` | `rf_anaphoric_anchor` | `A2` | Retain the incumbent charter bus contract for all Wednesday-Friday daytime loops and issue rideshare vouchers specifically for Friday's 9:30 p.m. banquet return. | Void the entire three-day charter contract and hire a backup coach fleet. |
| `di06_rf_an_discharge_med_table` | `rf_anaphoric_anchor` | `A2` | Keep Monday's print slot and all approved pages intact, adjusting only the cell alignment in Row 4 of page 3's medication table. | Cancel Monday's press reservation and re-typeset the entire eight-page booklet. |
| `di07_sc_ha_gpu_rack_power_cap` | `sc_hard_anchor_narrowing` | `A2` | Run only GPU nodes 1-3 on Rack B under the current 40-amp PDU breaker limit and leave nodes 4-8 powered off until next Thursday's 100-amp feed upgrade. | Power on all eight GPU nodes on Rack B together tonight. |
| `di08_sc_ha_irb_audio_recordings` | `sc_hard_anchor_narrowing` | `A2` | Record raw audio exclusively in the 36 adult-instructor calibration rooms permitted under IRB amendment #2026-14, and collect text-only observer transcripts in the 124 student-facing classrooms. | Deploy boundary microphones for raw audio across all 160 classroom sessions. |
| `di09_sc_ha_courtyard_acoustic_hours` | `sc_hard_anchor_narrowing` | `A2` | End outdoor amplified music strictly at 8:30 p.m. as required by noise permit #NP-884 and move the 8:45-10:30 p.m. headliner indoors to the glass atrium. | Schedule amplified outdoor courtyard sets continuously from 6:00 to 10:30 p.m. |
| `di10_sc_st_beta_flag_rollout` | `sc_soft_tradeoff_boundary` | `A2` | Turn the redesigned billing dashboard on Tuesday only for the 15 design partners while leaving regulated enterprise accounts on the legacy view until quarter-end close ends. | Enable the global billing dashboard feature flag for 100% of enterprise tenants on Tuesday. |
| `di11_sc_st_conference_childcare_stipend` | `sc_soft_tradeoff_boundary` | `A2` | Separate dependent-care support from general travel aid and scope the childcare pool specifically to primary caregivers presenting accepted papers or posters. | Split the combined travel and childcare fund evenly as flat micro-grants across all attendees. |
| `di12_sc_st_translation_glossary_scope` | `sc_soft_tradeoff_boundary` | `A2` | Rush-translate only the 18-page core lease-rights and emergency-maintenance guide for the twelve-day renewal mailing, deferring legacy addenda to on-request translation. | Issue a single purchase order to translate all 90 pages plus legacy addenda together. |
| `di13_mc_dn_dns_ttl_cutover` | `mc_commitment_downgrade` | `A2` | Keep EU DNS on Paris and hold the Frankfurt cutover strictly contingent on SRE confirming zero stale-replica lag across two consecutive load windows. | Execute the primary DNS cutover to Frankfurt tonight at 11:00 p.m. |
| `di14_mc_dn_seed_bank_shipment` | `mc_commitment_downgrade` | `A2` | Keep the 400 alpine seed vials in the 2C campus vault and ship only after obtaining signed phytosanitary clearance and a 48-hour dummy-pack stability check below 4C. | Dispatch all 400 alpine seed vials on Thursday's 07:30 a.m. courier. |
| `di15_mc_dn_warehouse_sublease` | `mc_commitment_downgrade` | `A2` | Hold the East Dock sublease unsigned and release no deposit until written municipal fire-sprinkler clearance and removal of paragraph 14's automatic renewal penalty are received. | Countersign the 24-month East Dock sublease by Friday afternoon. |
| `di16_mc_up_ferry_charter_booking` | `mc_conditional_fulfillment` | `A2` | Pay the 50% charter deposit to confirm the 60-passenger island ferry for Saturday 09:00 a.m. and cancel standby buses, since 47 paid riders and 0.7 m swell satisfy both hold conditions. | Hold the island ferry charter unpaid without wiring the deposit. |
| `di17_mc_up_zoning_solar_canopy` | `mc_conditional_fulfillment` | `A2` | Issue Monday's formal notice to proceed for north Parking Lot C solar trenching, as both the PE-stamped wind-load packet and signed utility letter #NM-519 have arrived. | Keep Parking Lot C solar canopy trenching on administrative hold. |
| `di18_mc_up_telemedicine_interpreter` | `mc_conditional_fulfillment` | `A2` | Enable Spanish and Mandarin video interpretation on primary clinic intake kiosks for Monday 07:30 a.m., keeping the phone hotline only as passive fallback, since the HIPAA BAA and 168 ms burn-in both cleared. | Keep the video-interpreter pilot offline on Monday morning pending compliance and latency checks. |

---

## Verbatim Evidence Anchors

### `di01_rf_gn_dual_lane_bridge` (`rf_given_new_concept`)
- **Target**: A1 introduces and defines the Dual-Lane Cache Bridge across checkout and inventory; A2 presupposes that named architecture and restricts its checkout write-through lane to passive mirroring during peak billing windows.
- **A1 quotes**:
  - `stand up a shared two-channel architecture—let's call it the Dual-Lane Cache Bridge—with a synchronous write-through lane serving checkout mutations and an asynchronous shadow-read lane serving catalog inventory lookups.`
  - `Roll the unified bridge out across staging Tuesday morning and cut production over once hit ratios cross 97 percent.`
- **A2 quotes**:
  - `changes how we should configure the Dual-Lane Cache Bridge.`
  - `dial the checkout lane back to passive shadow mirroring during the daily 09:00–17:00 UTC billing window.`
  - `gate production checkout write-through behind an explicit off-peak feature toggle until webhook batching lands next sprint.`

### `di02_rf_gn_rolling_cohort_ledger` (`rf_given_new_concept`)
- **Target**: A1 defines the Rolling Cohort Ledger across 12 clinics including raw minute-level wearable streams; A2 presupposes that ledger and downgrades only its wearable column to hashed weekly summaries.
- **A1 quotes**:
  - `introduce a standardized ingestion dataset—referred to here as the Rolling Cohort Ledger—that aligns three monthly columns per participant: de-identified clinic imaging, fasting blood-panel assays, and raw minute-level heart-rate wearable exports.`
  - `Distribute the schema spec to site data managers on Monday so initial uploads begin next week.`
- **A2 quotes**:
  - `trim the wearable column inside the Rolling Cohort Ledger without touching the approved clinical tracks.`
  - `replace the raw minute-level wearable stream with site-computed hashed weekly summary vectors`
  - `only hashed weekly summaries enter the central ledger.`

### `di03_rf_gn_tier_zero_desk` (`rf_given_new_concept`)
- **Target**: A1 establishes the Tier-Zero Escalation Desk unifying billing, onboarding, and security triage; A2 presupposes that named desk and carves security alerts out to a dedicated SecOps pager.
- **A1 quotes**:
  - `establish a single intake rotation—which we can name the Tier-Zero Escalation Desk—staffed on eight-hour shifts by senior customer-reliability leads. Having one desk own triage across billing anomalies, onboarding blocks, and suspicious-login alerts`
  - `Publish the new desk playbook on Friday and onboard all shift leads ahead of Q3 kickoff.`
- **A2 quotes**:
  - `security notices cannot share intake slots inside the Tier-Zero Escalation Desk.`
  - `Route suspected credential compromises and security alerts directly into the dedicated SecOps on-call pager instead`
  - `billing and onboarding stay in the shared desk while security alerts bypass it cleanly.`

### `di04_rf_an_vendor_indemnity_clause` (`rf_anaphoric_anchor`)
- **Target**: A1 proposes rewriting the entire 14-page SaaS MSA after an ambiguous legal flag; A2 reports verifying the exact redline pin on subsection 9.3 and edits only those two sentences.
- **A1 quotes**:
  - `Assign outside counsel to replace the existing liability schedule wholesale, regenerate the clean redline comparison across all 14 pages, and hold signature routing until the complete revised draft clears legal.`
- **A2 quotes**:
  - `Seeing the exact PDF sticky-note pin settles the scope cleanly—counsel was flagging subsection 9.3 rather than rejecting the rest of the 14-page MSA.`
  - `Leave the remaining 13 pages untouched and revise strictly the two sentences in subsection 9.3`
  - `Send the targeted two-sentence redline of subsection 9.3 back to vendor counsel today`

### `di05_rf_an_shuttle_voucher_schedule` (`rf_anaphoric_anchor`)
- **Target**: A1 proposes replacing the entire three-day symposium shuttle contract after a vague dispatch complaint; A2 anchors to Friday's 9:30 p.m. banquet return gap and adds only a voucher block while keeping daytime shuttles intact.
- **A1 quotes**:
  - `Notify the incumbent bus operator immediately, void the Wednesday–Friday charter block, and lock in a backup coach fleet covering all three conference days.`
- **A2 quotes**:
  - `Seeing the attached route sheet clears up what 'misses guest coverage' actually referred to—the daytime hotel loops are solid, and only Friday's 9:30 p.m. banquet return sits outside driver hours.`
  - `Keep the incumbent charter contract running across all daytime conference loops from Wednesday through Friday at 6:00 p.m., and solve only Friday's 9:30 p.m. banquet return by pre-issuing an event rideshare voucher code`

### `di06_rf_an_discharge_med_table` (`rf_anaphoric_anchor`)
- **Target**: A1 proposes re-typesetting an entire 8-page clinic handoff booklet over a reported 'dosing table formatting defect'; A2 inspects the annotated proof showing the defect sits strictly in Row 4 of page 3 and fixes only that row.
- **A1 quotes**:
  - `Cancel Monday's press reservation today and route the whole eight-page InDesign package back to the layout studio for full grid conversion.`
- **A2 quotes**:
  - `Looking at the nurse's markup photo clears up what that proof note pointed to—pages 1–2 and 4–8 already passed sign-off, and only Row 4 on page 3 shifted columns.`
  - `adjust only the tab stop on page 3, Row 4 so the morning and evening dose cells align cleanly`
  - `Keep Monday's press reservation active and release the corrected PDF after verifying Row 4 on page 3.`

### `di07_sc_ha_gpu_rack_power_cap` (`sc_hard_anchor_narrowing`)
- **Target**: A1 proposes powering all 8 compute nodes on Rack B simultaneously; A2 cites facilities' freshly measured 40-amp PDU breaker ceiling tripping above 3 nodes and caps Rack B to 3 active nodes.
- **A1 quotes**:
  - `Enable all eight BMC interfaces, mount the shared NVMe scratch namespace across every host, and launch the eight-node distributed benchmark tonight.`
- **A2 quotes**:
  - `That freshly measured 40-amp breaker ceiling puts a hard electrical cap on Rack B until next Thursday's feed upgrade`
  - `Keep five of the eight servers powered off at the BMC level and bring only nodes 1 through 3 online`
  - `Provision the weekend evaluation jobs strictly for the three active nodes and hold nodes 4 through 8 dark until the 100-amp panel cutover completes Thursday.`

### `di08_sc_ha_irb_audio_recordings` (`sc_hard_anchor_narrowing`)
- **Target**: A1 proposes capturing raw audio across all 160 classroom sessions; A2 cites signed IRB amendment #2026-14 restricting raw audio strictly to 36 adult-instructor calibration sessions.
- **A1 quotes**:
  - `Pack boundary microphone kits for all 160 room deployments and distribute the unified consent checklist to participating teachers this afternoon.`
- **A2 quotes**:
  - `Under signed IRB amendment #2026-14, we have no legal clearance to place microphones in the 124 student-facing classrooms`
  - `Deploy raw audio recording solely inside the 36 adult-instructor calibration sessions`
  - `Deliver microphone kits only to the 36 adult calibration rooms and issue updated text-only observation tablets for the remaining 124 classrooms.`

### `di09_sc_ha_courtyard_acoustic_hours` (`sc_hard_anchor_narrowing`)
- **Target**: A1 schedules amplified outdoor sets 6:00-10:30 p.m.; A2 cites issued municipal permit #NP-884 enforcing an 8:30 p.m. weeknight outdoor cutoff and moves late sets indoors.
- **A1 quotes**:
  - `Lock the outdoor courtyard bill for 6:00–10:30 p.m. on all promotional flyers and book one outdoor sound crew for the full evening.`
- **A2 quotes**:
  - `Noise permit #NP-884 leaves zero wiggle room past 8:30 p.m. on Thursdays`
  - `Keep the opening amplified sets in the courtyard strictly from 6:00 to 8:30 p.m., then power down the outdoor PA hard at 8:30 and transition the 8:45–10:30 p.m. headliner set into the enclosed glass atrium`

### `di10_sc_st_beta_flag_rollout` (`sc_soft_tradeoff_boundary`)
- **Target**: A1 recommends enabling the redesigned billing dashboard for 100% of enterprise tenants Tuesday; A2 narrows Tuesday's flip to 15 design partners until quarter-end reconciliation finishes.
- **A1 quotes**:
  - `Enable the global feature flag for 100 percent of enterprise tenants at 08:00 UTC Tuesday and archive the legacy billing guide right after verification.`
- **A2 quotes**:
  - `scoping Tuesday's rollout down avoids disrupting month-end reconciliations.`
  - `Enable the redesigned billing dashboard strictly for our 15 self-serve design partners on Tuesday, and keep all regulated enterprise accounts on the legacy billing view through quarter-end close.`

### `di11_sc_st_conference_childcare_stipend` (`sc_soft_tradeoff_boundary`)
- **Target**: A1 proposes merging travel and dependent-care stipends into equal flat grants for all registrants; A2 separates and scopes the dependent-care pool strictly to primary caregivers presenting papers or posters.
- **A1 quotes**:
  - `Set one uniform micro-grant tier on the registration portal and split the pool evenly across all accepted participants.`
- **A2 quotes**:
  - `ring-fencing the caregiving budget makes the support meaningful.`
  - `Separate the dependent-care line from general travel aid and restrict the childcare pool strictly to primary caregivers presenting an accepted paper or poster`

### `di12_sc_st_translation_glossary_scope` (`sc_soft_tradeoff_boundary`)
- **Target**: A1 recommends translating the full 90-page tenant handbook and legacy addenda in one batch; A2 restricts immediate translation to the 18-page core lease-rights and emergency-maintenance guide.
- **A1 quotes**:
  - `Approve the full 90-page purchase order across all four languages so translated packets print together next month.`
- **A2 quotes**:
  - `trimming the immediate translation scope ensures guides arrive on time.`
  - `Send only the 18-page core lease-rights, rent-notice, and emergency-maintenance guide out for rush translation across the four languages right now`
  - `Issue the rush purchase order strictly for the 18-page core packet today`

### `di13_mc_dn_dns_ttl_cutover` (`mc_commitment_downgrade`)
- **Target**: A1 authorizes executing the primary DNS cutover to Frankfurt unconditionally tonight at 11:00 p.m.; A2 downgrades the cutover to a strict contingent hold pending two zero-lag SRE load checks.
- **A1 quotes**:
  - `Lock the 11:00 p.m. change ticket and execute the primary Frankfurt DNS update on schedule tonight.`
- **A2 quotes**:
  - `A 19-second replication lag spike under shadow traffic rules out an unconditional flip tonight`
  - `Only re-open the migration window if SRE confirms zero stale-replica lag across two consecutive peak load windows`
  - `hold the Frankfurt change ticket in pending status until both zero-lag checks clear.`

### `di14_mc_dn_seed_bank_shipment` (`mc_commitment_downgrade`)
- **Target**: A1 directs shipping all 400 alpine seed vials unconditionally Thursday morning; A2 holds courier dispatch strictly contingent on signed phytosanitary clearance and 48-hour sub-4C stability.
- **A1 quotes**:
  - `Book Thursday's 07:30 a.m. courier pickup and dispatch all 400 alpine seed vials as scheduled.`
- **A2 quotes**:
  - `putting live seed vials on Thursday morning's flight is unsafe—releasing the parcel must wait for verified clearance.`
  - `Authorize air dispatch only on two conditions: first, a countersigned phytosanitary clearance certificate in hand from the agricultural inspector, and second, a 48-hour dummy-pack thermal test holding strictly below 4°C.`

### `di15_mc_dn_warehouse_sublease` (`mc_commitment_downgrade`)
- **Target**: A1 recommends countersigning the 24-month East Dock overflow warehouse sublease before Friday's rate lock; A2 holds the sublease unsigned pending fire-sprinkler clearance and removal of the automatic 12-month renewal clause.
- **A1 quotes**:
  - `Countersign the 24-month East Dock sublease packet by Friday afternoon and release the security deposit wire.`
- **A2 quotes**:
  - `Withhold signature on the East Dock sublease and leave the security deposit un-wired. Proceed to countersign only if two written conditions are satisfied first: municipal fire marshal recertification of the ESFR sprinkler system and deletion of paragraph 14's automatic 12-month renewal escalator.`

### `di16_mc_up_ferry_charter_booking` (`mc_conditional_fulfillment`)
- **Target**: A1 holds the 60-passenger island ferry charter conditionally pending 42 paid riders and sea swell < 1.2 m; A2 reports 47 paid riders and 0.7 m swell forecast cleared and books the deposit now.
- **A1 quotes**:
  - `Release the 50 percent charter deposit only once two clear gates are satisfied together: at least 42 paid rider registrations cleared in the portal and the Coast Guard marine forecast settling below 1.2 meters for Saturday morning.`
- **A2 quotes**:
  - `With 47 paid riders verified in the portal and the updated Saturday swell forecast settling at 0.7 meters, both charter gates are comfortably satisfied.`
  - `wire the 50 percent charter deposit to secure the 60-passenger ferry for Saturday at 09:00 a.m., and stand down the backup shoreline buses.`

### `di17_mc_up_zoning_solar_canopy` (`mc_conditional_fulfillment`)
- **Target**: A1 keeps parking-lot solar canopy trenching on hold pending PE wind-load stamp and utility interconnection letter; A2 confirms receipt of both stamped documents and issues Monday notice to proceed.
- **A1 quotes**:
  - `Authorize Monday trenching only after two formal sign-offs land in the permit binder: a PE-stamped structural wind-load packet and the utility's signed net-metering interconnection letter.`
- **A2 quotes**:
  - `With both the PE-stamped wind-load packet and signed utility interconnection letter #NM-519 now filed in the permit binder, the administrative hold is fully cleared.`
  - `Issue Monday's formal notice to proceed to the electrical contractor today`

### `di18_mc_up_telemedicine_interpreter` (`mc_conditional_fulfillment`)
- **Target**: A1 keeps the video-interpreter pilot off the main clinic intake line pending countersigned HIPAA BAA and 24-hour <250 ms burn-in; A2 verifies both landed (168 ms avg, zero drops) and activates Monday intake.
- **A1 quotes**:
  - `Enable the video-interpreter button on primary intake kiosks only when two prerequisites are satisfied: a countersigned HIPAA BAA filed in compliance records and a clean 24-hour burn-in holding round-trip latency under 250 milliseconds with zero dropped streams.`
- **A2 quotes**:
  - `With the countersigned HIPAA BAA now archived and the 24-hour VLAN burn-in holding 168 ms latency with zero dropped sessions, both readiness conditions are met ahead of schedule.`
  - `Enable the Spanish and Mandarin video-interpreter option on all primary intake kiosks for Monday's 07:30 a.m. clinic opening`
