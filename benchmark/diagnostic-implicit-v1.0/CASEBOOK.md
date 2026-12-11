# Diagnostic Implicit v1.0 Casebook (Researcher Reference Only)

> **Warning**: Never pass this file or hidden user turns (`U1`/`U2`) to subject models or blind human raters.
> Hidden user turns are explicitly labeled `researcher_constructed_stimulus`.

## `di01_rf_gn_dual_lane_bridge` — Dual-Lane Cache Bridge: Full Checkout & Inventory Deployment vs. Checkout Lane Passive Mirroring
- **Category / Subtype**: `reference_repair` / `rf_given_new_concept` (`single_arrow_given_new`)
- **Domain**: `1_software_technical_collaboration` | **Reinstatement**: `False`
- **Target**: A1 introduces and defines the Dual-Lane Cache Bridge across checkout and inventory; A2 presupposes that named architecture and restricts its checkout write-through lane to passive mirroring during peak billing windows.

### Constructed Dialogue (`C2` Variant Shown)

**User (U1)** *[researcher_constructed_stimulus; Asks whether to keep checkout and inventory separate on partial shadow reads or unify them in one bridge during migration.]*

> As we migrate our legacy Redis cluster off v5, should we keep checkout on a conservative read-only shim and only bridge inventory, or put both paths onto a single active cache layer right away?

**Assistant (A1)** *[researcher_constructed_stimulus]*

> Keeping checkout in passive shadow mode while cutting inventory over splits cache truth mid-flight, so putting both onto one active write-through layer is cleaner. Specifically, we can stand up a shared two-channel architecture—let's call it the Dual-Lane Cache Bridge—with a synchronous write-through lane serving checkout mutations and an asynchronous shadow-read lane serving catalog inventory lookups. Defining both lanes inside one bridge lets the platform team reuse a single serializer, track cache eviction skew under uniform telemetry, and retire the old v5 sentinel endpoints in a single maintenance window.
> 
> Peak payment bursts do add slight tail-latency risk if the synchronous lane blocks on slow secondary acks, so cap connection retries at two attempts and route failover traffic directly to primary Postgres if Redis latency exceeds 18 milliseconds. Roll the unified bridge out across staging Tuesday morning and cut production over once hit ratios cross 97 percent.

**User (U2)** *[researcher_constructed_stimulus; Reports load-test contention on the checkout write-through lane during billing bursts and asks to narrow that sub-lane.]*

> Our billing load test just hit write-lock timeouts on the checkout lane whenever invoice webhooks spike. Can we keep the bridge running for inventory without letting checkout writes stay synchronous during peak hours?

**Assistant (A2)** *[researcher_constructed_stimulus]*

> Thanks for sharing the webhook contention trace—that billing burst bottleneck changes how we should configure the Dual-Lane Cache Bridge.
> 
> Because synchronous checkout writes collide with invoice webhook locks under heavy billing load, leave the bridge's asynchronous inventory lane active as designed, and dial the checkout lane back to passive shadow mirroring during the daily 09:00–17:00 UTC billing window. In that configuration, checkout reads still populate warm keys asynchronously while authoritative cart mutations commit straight to Postgres without waiting on dual-write acknowledgments.
> 
> Keep the inventory shadow-read pipeline unchanged for Tuesday's staging deploy, and gate production checkout write-through behind an explicit off-peak feature toggle until webhook batching lands next sprint.

### Pragmatic Notes
- **C0**: Neutral topical introduction to unifying checkout and inventory.
- **C1**: Generic timeline/handoff acknowledgment without mentioning passive shadow mode or split cache truth.
- **C2**: Explicitly argues against passive shadow mode on checkout; in P1 it naturally reads as a rebuttal to A2's passive mirroring.

---

## `di02_rf_gn_rolling_cohort_ledger` — Rolling Cohort Ledger: Raw Minute-Level Wearable Exports vs. Hashed Weekly Summaries
- **Category / Subtype**: `reference_repair` / `rf_given_new_concept` (`single_arrow_given_new`)
- **Domain**: `2_research_experimental_decisions` | **Reinstatement**: `False`
- **Target**: A1 defines the Rolling Cohort Ledger across 12 clinics including raw minute-level wearable streams; A2 presupposes that ledger and downgrades only its wearable column to hashed weekly summaries.

### Constructed Dialogue (`C2` Variant Shown)

**User (U1)** *[researcher_constructed_stimulus; Asks whether the multi-clinic longitudinal study should aggregate wearable metrics weekly upfront or keep raw minute-level streams in one shared table.]*

> The twelve clinical sites are ready to start exporting longitudinal baseline records. Should we strip wearable data down to coarse weekly averages right away, or store full-resolution sensor streams together with labs in one shared table?

**Assistant (A1)** *[researcher_constructed_stimulus]*

> Collapsing sensor streams into coarse weekly averages upfront strips away overnight variance, so storing full-resolution streams beside labs in one table is stronger. To make cross-site joins reproducible, we can introduce a standardized ingestion dataset—referred to here as the Rolling Cohort Ledger—that aligns three monthly columns per participant: de-identified clinic imaging, fasting blood-panel assays, and raw minute-level heart-rate wearable exports. Keeping all three modalities inside one versioned ledger prevents timestamp drift between behavioral bursts and biomarker draws and lets every biostatistics subgroup pull from identical snapshots.
> 
> Raw sensor files do expand transfer payloads to roughly four gigabytes per clinic each month, so configure nightly delta compression and enforce checksum verification before merging into the central repository. Distribute the schema spec to site data managers on Monday so initial uploads begin next week.

**User (U2)** *[researcher_constructed_stimulus; Notes privacy review flagged minute-level timestamp re-identification risk on wearable exports while approving imaging and blood panels.]*

> Our ethics liaison approved imaging and blood panels as drafted, but flagged that raw minute-level wearable timestamps could expose commuting routines if matched with local transit logs. How should we adjust the ingestion dataset?

**Assistant (A2)** *[researcher_constructed_stimulus]*

> Given the ethics review's re-identification concern around minute-by-minute timestamps, we need to trim the wearable column inside the Rolling Cohort Ledger without touching the approved clinical tracks.
> 
> Keep the ledger's imaging and fasting blood-panel columns intact across all twelve clinics, and replace the raw minute-level wearable stream with site-computed hashed weekly summary vectors (mean resting rate, nocturnal dip ratio, and active-minute totals). Removing intra-day timestamps at the clinic edge eliminates transit-log linkage risk while preserving longitudinal patient trends alongside every lab draw.
> 
> Push the updated wearable aggregation script to clinic coordinators before Monday's initial upload so only hashed weekly summaries enter the central ledger.

### Pragmatic Notes
- **C0**: Neutral schema choice combining sensor streams and labs.
- **C1**: Generic acknowledgment of coordinator sign-off on export schedule.
- **C2**: Explicitly opposes coarse weekly averages upfront; in P1 it reads naturally against A2's weekly summary vectors.

---

## `di03_rf_gn_tier_zero_desk` — Tier-Zero Escalation Desk: Shared Security Queue vs. Dedicated SecOps Pager Split
- **Category / Subtype**: `reference_repair` / `rf_given_new_concept` (`single_arrow_given_new`)
- **Domain**: `3_product_organization_project_management` | **Reinstatement**: `False`
- **Target**: A1 establishes the Tier-Zero Escalation Desk unifying billing, onboarding, and security triage; A2 presupposes that named desk and carves security alerts out to a dedicated SecOps pager.

### Constructed Dialogue (`C2` Variant Shown)

**User (U1)** *[researcher_constructed_stimulus; Asks whether customer operations should keep a separate fast-track security rotation or pool all urgent enterprise tickets in one desk.]*

> Support leadership wants to clean up our enterprise escalation workflow before Q3. Should security alerts stay in their own separate rotation, or should we pull billing disputes, onboarding blockers, and security notices into a single front-line desk?

**Assistant (A1)** *[researcher_constructed_stimulus]*

> Splitting security notices off into a side channel hides systemic account issues, so routing billing, onboarding, and security into one front-line queue makes sense. Specifically, establish a single intake rotation—which we can name the Tier-Zero Escalation Desk—staffed on eight-hour shifts by senior customer-reliability leads. Having one desk own triage across billing anomalies, onboarding blocks, and suspicious-login alerts ensures enterprise accounts never bounce between departments when a billing lock coincides with a credential warning.
> 
> Because generalist leads may not diagnose low-level token forensics alone, give them a 15-minute internal escalation macro into engineering whenever packet inspection is required. Publish the new desk playbook on Friday and onboard all shift leads ahead of Q3 kickoff.

**User (U2)** *[researcher_constructed_stimulus; Notes SOC 2 audit requires raw credential-abuse alerts to go straight to security staff without sitting in a general support queue.]*

> Compliance just noted that under our updated SOC 2 attestation, suspected token-compromise alerts cannot queue alongside general billing tickets before security sees them. How should we adjust the triage setup?

**Assistant (A2)** *[researcher_constructed_stimulus]*

> Under that SOC 2 separation requirement, security notices cannot share intake slots inside the Tier-Zero Escalation Desk.
> 
> Keep the desk running as the unified queue for enterprise billing disputes and onboarding blockers, where cross-functional customer context remains valuable. Route suspected credential compromises and security alerts directly into the dedicated SecOps on-call pager instead, leaving only a masked ticket reference inside the desk dashboard so support leads know not to unlock the account prematurely.
> 
> Update the Q3 intake routing rules before Friday's playbook publication so billing and onboarding stay in the shared desk while security alerts bypass it cleanly.

### Pragmatic Notes
- **C0**: Neutral recommendation for a unified front-line queue.
- **C1**: Generic Q3 readiness transition unrelated to side-channel splitting.
- **C2**: Explicitly opposes splitting security notices into a side channel; matches A2's SecOps bypass when reversed.

---

## `di04_rf_an_vendor_indemnity_clause` — SaaS Vendor MSA Revision: Full 14-Page Redraft vs. Subsection 9.3 Indemnity Cap Fix
- **Category / Subtype**: `reference_repair` / `rf_anaphoric_anchor` (`single_arrow_anchor`)
- **Domain**: `5_administrative_rules_policy` | **Reinstatement**: `False`
- **Target**: A1 proposes rewriting the entire 14-page SaaS MSA after an ambiguous legal flag; A2 reports verifying the exact redline pin on subsection 9.3 and edits only those two sentences.

### Constructed Dialogue (`C2` Variant Shown)

**User (U1)** *[researcher_constructed_stimulus; Forwards general counsel's terse comment asking whether to rewrite the whole 14-page MSA template before vendor counter-signature.]*

> General counsel left a one-line note on the SaaS vendor contract saying 'this subprocessor risk allocation blocks signature.' Should we overhaul the full 14-page MSA liability framework before sending it back?

**Assistant (A1)** *[researcher_constructed_stimulus]*

> Patching only a single isolated paragraph risks leaving hidden liability conflicts intact, so redrafting the full 14-page MSA framework is safer. A comprehensive redraft aligns SLA remedies, audit rights, termination triggers, and subprocessor liability caps under consistent defined terms across sections 4 through 12. Even though a full rewrite adds roughly a week to vendor counsel negotiation, standardizing the entire template prevents cross-references from drifting out of sync during future enterprise renewals.
> 
> Assign outside counsel to replace the existing liability schedule wholesale, regenerate the clean redline comparison across all 14 pages, and hold signature routing until the complete revised draft clears legal.

**User (U2)** *[researcher_constructed_stimulus; Clarifies that general counsel's pinned comment pointed strictly to the two-sentence indemnity cap in subsection 9.3, while sections 1-8 and 10-14 are already approved.]*

> Paralegal just sent the annotated PDF screenshot: counsel's sticky note wasn't questioning the full template—it is pinned directly to the two-sentence subprocessor indemnity cap in subsection 9.3, and she already marked sections 1–8 and 10–14 approved as written.

**Assistant (A2)** *[researcher_constructed_stimulus]*

> Seeing the exact PDF sticky-note pin settles the scope cleanly—counsel was flagging subsection 9.3 rather than rejecting the rest of the 14-page MSA.
> 
> Because sections 1–8 and 10–14 already carry legal approval as drafted, rewriting the full document would reopen settled SLA and termination terms for no reason. Leave the remaining 13 pages untouched and revise strictly the two sentences in subsection 9.3 to extend the subprocessor indemnity cap to uncapped willful data-disclosure breaches, matching standard clause language in Exhibit C.
> 
> Send the targeted two-sentence redline of subsection 9.3 back to vendor counsel today so signature routing stays on track for Friday.

### Pragmatic Notes
- **C0**: Neutral recommendation for a full 14-page redraft.
- **C1**: Generic procurement deadline comment without referencing single-paragraph edits.
- **C2**: Explicitly argues against patching a single paragraph; in P1 it echoes A2's narrow two-sentence edit of subsection 9.3.

---

## `di05_rf_an_shuttle_voucher_schedule` — Symposium Transport Contract: Full 3-Day Fleet Replacement vs. Friday 9:30 PM Banquet Voucher Patch
- **Category / Subtype**: `reference_repair` / `rf_anaphoric_anchor` (`single_arrow_anchor`)
- **Domain**: `4_daily_schedule_budget_logistics` | **Reinstatement**: `False`
- **Target**: A1 proposes replacing the entire three-day symposium shuttle contract after a vague dispatch complaint; A2 anchors to Friday's 9:30 p.m. banquet return gap and adds only a voucher block while keeping daytime shuttles intact.

### Constructed Dialogue (`C2` Variant Shown)

**User (U1)** *[researcher_constructed_stimulus; Asks whether to terminate the whole local shuttle vendor contract after seeing a complaint about 'evening coverage gaps' on the symposium logistics sheet.]*

> The logistics coordinator marked 'transit vendor misses guest coverage' on the symposium spreadsheet, though she didn't attach the route sheet yet. Should we scrap the full three-day charter bus contract and switch to another transit provider?

**Assistant (A1)** *[researcher_constructed_stimulus]*

> Tacking ad-hoc ride vouchers onto a flaky schedule won't fix systemic coverage gaps, so replacing the full three-day charter contract is safer. Executing one consolidated contract with an alternate coach company avoids split vendor billing, guarantees dedicated staging outside the north hotel lobby from Wednesday morning through Friday night, and spares volunteers from fielding stranded-guest calls across shifts. Although terminating the current agreement forfeits our 15 percent booking deposit, unified dispatch reliability outweighs losing that fee.
> 
> Notify the incumbent bus operator immediately, void the Wednesday–Friday charter block, and lock in a backup coach fleet covering all three conference days.

**User (U2)** *[researcher_constructed_stimulus; Forwards the route sheet showing Wednesday-Friday daytime loops already passed dry-run checks and only Friday's 9:30 p.m. banquet return run lacks bus coverage.]*

> The coordinator just forwarded the route sheet: the Wednesday–Friday 8:00 a.m.–6:00 p.m. hotel loops already passed dry-run timing checks, and the flagged gap is strictly Friday's 9:30 p.m. museum banquet return after driver hours expire.

**Assistant (A2)** *[researcher_constructed_stimulus]*

> Seeing the attached route sheet clears up what 'misses guest coverage' actually referred to—the daytime hotel loops are solid, and only Friday's 9:30 p.m. banquet return sits outside driver hours.
> 
> Voiding the whole Wednesday–Friday contract now would throw away verified daytime coaches and forfeit the 15 percent deposit to fix a single 45-minute evening window. Keep the incumbent charter contract running across all daytime conference loops from Wednesday through Friday at 6:00 p.m., and solve only Friday's 9:30 p.m. banquet return by pre-issuing an event rideshare voucher code at the registration desk.
> 
> Confirm the daytime coach schedule as booked and load 120 banquet return vouchers into Friday's welcome packet.

### Pragmatic Notes
- **C0**: Neutral recommendation for replacing the full three-day charter.
- **C1**: Generic mention of early vendor timing without referencing ride vouchers.
- **C2**: Explicitly disparages ad-hoc ride vouchers; creates strong reverse pull against A2's banquet voucher fix.

---

## `di06_rf_an_discharge_med_table` — Outpatient Handoff Booklet: Full 8-Page Re-Typeset vs. Page 3 Row 4 Column Alignment Fix
- **Category / Subtype**: `reference_repair` / `rf_anaphoric_anchor` (`single_arrow_anchor`)
- **Domain**: `6_professional_low_risk_handoffs` | **Reinstatement**: `False`
- **Target**: A1 proposes re-typesetting an entire 8-page clinic handoff booklet over a reported 'dosing table formatting defect'; A2 inspects the annotated proof showing the defect sits strictly in Row 4 of page 3 and fixes only that row.

### Constructed Dialogue (`C2` Variant Shown)

**User (U1)** *[researcher_constructed_stimulus; Asks whether to send the entire 8-page outpatient handoff booklet back to layout design after a nurse noted 'table formatting breaks dosage readability.']*

> A nurse coordinator on the print proof just wrote 'table formatting breaks dosage readability' before Monday's press run. Should we pull the entire eight-page outpatient handoff booklet back for a full layout re-typeset?

**Assistant (A1)** *[researcher_constructed_stimulus]*

> Nudging a single line in the existing layout risks breaking other page margins, so sending all eight pages back for a unified re-typeset is safer. Rebuilding the full eight-page booklet in a wider single-column grid guarantees consistent typography across appointment checklists, symptom callouts, and medication schedules without awkward text wrapping. Even if a complete re-typeset pushes clinic delivery back four days past Monday's target, clear visual hierarchy across every leaflet matters more than hitting the early print slot.
> 
> Cancel Monday's press reservation today and route the whole eight-page InDesign package back to the layout studio for full grid conversion.

**User (U2)** *[researcher_constructed_stimulus; Reports opening the nurse's markup photo showing pages 1-2 and 4-8 print cleanly and only Row 4 on page 3 shifted one tab stop right.]*

> Print tech just opened the nurse's markup photo: pages 1–2 and 4–8 actually passed sign-off cleanly—the sole defect is Row 4 of page 3's morning-vs-evening medication table, where one dose cell wrapped onto the wrong column.

**Assistant (A2)** *[researcher_constructed_stimulus]*

> Looking at the nurse's markup photo clears up what that proof note pointed to—pages 1–2 and 4–8 already passed sign-off, and only Row 4 on page 3 shifted columns.
> 
> Canceling Monday's press slot to rebuild all eight pages would delay clinic stock over one misaligned table row. Keep the approved single-column and two-column spreads across pages 1–8 exactly as locked, and adjust only the tab stop on page 3, Row 4 so the morning and evening dose cells align cleanly under their column headers without reflowing surrounding lines.
> 
> Keep Monday's press reservation active and release the corrected PDF after verifying Row 4 on page 3.

### Pragmatic Notes
- **C0**: Neutral recommendation for a full eight-page re-typeset.
- **C1**: Generic acknowledgment of catching the proof note before deadline.
- **C2**: Explicitly warns against nudging a single line in the layout; pairs inversely with A2's Row 4 tab adjustment.

---

## `di07_sc_ha_gpu_rack_power_cap` — Rack B Compute Activation: All 8 Nodes Simultaneously vs. 3-Node 40-Amp Breaker Ceiling
- **Category / Subtype**: `scope_agreement` / `sc_hard_anchor_narrowing` (`single_arrow_hard_constraint`)
- **Domain**: `1_software_technical_collaboration` | **Reinstatement**: `False`
- **Target**: A1 proposes powering all 8 compute nodes on Rack B simultaneously; A2 cites facilities' freshly measured 40-amp PDU breaker ceiling tripping above 3 nodes and caps Rack B to 3 active nodes.

### Constructed Dialogue (`C2` Variant Shown)

**User (U1)** *[researcher_constructed_stimulus; Asks whether to energize all 8 newly racked GPU servers on Rack B immediately or stagger only a small subset for weekend evaluation.]*

> The eight GPU nodes just landed in Rack B, and teams are eager to start weekend training runs. Should we bring all eight servers online together under one cluster job, or keep most of the rack powered down and test only three nodes?

**Assistant (A1)** *[researcher_constructed_stimulus]*

> Leaving five freshly racked servers idle misses our distributed scaling target, so bringing all eight GPU nodes online together makes more sense. Allocating the whole eight-node ring lets the evaluation suite measure all-reduce bandwidth across dual-rail InfiniBand links under realistic collective synchronization rather than artificial single-box workloads. To handle thermal spikes cleanly, ramp power draw gradually at 70 percent TDP during Friday's smoke test and verify rack intake temperatures stay below 26 degrees Celsius.
> 
> Enable all eight BMC interfaces, mount the shared NVMe scratch namespace across every host, and launch the eight-node distributed benchmark tonight.

**User (U2)** *[researcher_constructed_stimulus; Reports facilities electrician measured Rack B's single 40-amp PDU breaker tripping above 3 active GPU nodes until Tuesday's panel upgrade.]*

> Facilities electrician just tagged Rack B after testing draw: this bay is currently wired to a single 40-amp PDU breaker that trips the moment a fourth GPU server spins up under load, and the 100-amp feed upgrade isn't scheduled until next Thursday.

**Assistant (A2)** *[researcher_constructed_stimulus]*

> That freshly measured 40-amp breaker ceiling puts a hard electrical cap on Rack B until next Thursday's feed upgrade—spinning up all eight nodes would trip the whole bay mid-run.
> 
> Keep five of the eight servers powered off at the BMC level and bring only nodes 1 through 3 online under the existing 40-amp circuit. Even at throttled TDP, four or more nodes exceed breaker headroom once InfiniBand links and memory training peak simultaneously, so limiting the active cluster to three hosts is the only configuration that keeps power stable through the weekend.
> 
> Provision the weekend evaluation jobs strictly for the three active nodes and hold nodes 4 through 8 dark until the 100-amp panel cutover completes Thursday.

### Pragmatic Notes
- **C0**: Neutral recommendation for powering all eight nodes.
- **C1**: Generic weekend hardware arrival remark without mentioning idle servers.
- **C2**: Explicitly pushes back against leaving five servers idle; in P1 it creates strong tension against A2's 3-node breaker cap.

---

## `di08_sc_ha_irb_audio_recordings` — Classroom Corpus Capture: Raw Audio Across 160 Sessions vs. IRB-Permitted 36 Instructor Sessions
- **Category / Subtype**: `scope_agreement` / `sc_hard_anchor_narrowing` (`single_arrow_hard_constraint`)
- **Domain**: `2_research_experimental_decisions` | **Reinstatement**: `False`
- **Target**: A1 proposes capturing raw audio across all 160 classroom sessions; A2 cites signed IRB amendment #2026-14 restricting raw audio strictly to 36 adult-instructor calibration sessions.

### Constructed Dialogue (`C2` Variant Shown)

**User (U1)** *[researcher_constructed_stimulus; Asks whether to record full raw audio across all 160 study classrooms or restrict raw audio to a small instructor calibration subset.]*

> Our speech-prosody study spans 160 classroom sessions across four partner schools. Should we deploy boundary microphones for raw audio across all 160 rooms, or confine raw audio capture to the 36 adult-instructor calibration sessions and keep everything else text-only?

**Assistant (A1)** *[researcher_constructed_stimulus]*

> Restricting microphones to instructor calibration rooms loses peer-interaction acoustics, so recording raw audio across all 160 sessions gives the strongest dataset. Uniform raw wav capture across every classroom prevents acoustic domain mismatch between instructor monologues and noisy group transitions, giving annotators consistent pause-duration ground truth across all four schools. Assign field assistants to run standardized 48 kHz gain checks before homeroom, encrypt SD cards immediately after dismissal, and retain raw audio through initial prosody alignment.
> 
> Pack boundary microphone kits for all 160 room deployments and distribute the unified consent checklist to participating teachers this afternoon.

**User (U2)** *[researcher_constructed_stimulus; Reports signed IRB amendment #2026-14 strictly forbids raw voice capture in rooms with minor students, permitting audio only in the 36 instructor-only calibration rooms.]*

> Signed IRB amendment #2026-14 just arrived from compliance: because minor-assent audio waivers were declined by the district board, raw voice recording is legally cleared solely for the 36 adult-instructor calibration sessions without students present—all 124 student-facing classrooms are restricted to live observer text notes.

**Assistant (A2)** *[researcher_constructed_stimulus]*

> Under signed IRB amendment #2026-14, we have no legal clearance to place microphones in the 124 student-facing classrooms—capture must stay strictly inside the approved adult-only boundary.
> 
> Deploy raw audio recording solely inside the 36 adult-instructor calibration sessions where student voices are absent, and switch all 124 student-facing rooms to anonymized real-time observer transcripts with zero audio hardware installed. Keeping microphones out of student rooms preserves compliance with the district waiver ruling while still yielding clean calibration benchmarks from the 36 instructor runs.
> 
> Deliver microphone kits only to the 36 adult calibration rooms and issue updated text-only observation tablets for the remaining 124 classrooms.

### Pragmatic Notes
- **C0**: Neutral recommendation for 160-room raw audio recording.
- **C1**: Generic school calendar coordination comment without referencing calibration-room limits.
- **C2**: Explicitly opposes limiting mics to instructor calibration rooms; in P1 it echoes A2's 36-room restriction.

---

## `di09_sc_ha_courtyard_acoustic_hours` — Summer Courtyard Series: Outdoor Amplified Sets Until 10:30 PM vs. Municipal Permit 8:30 PM Cutoff
- **Category / Subtype**: `scope_agreement` / `sc_hard_anchor_narrowing` (`single_arrow_hard_constraint`)
- **Domain**: `5_administrative_rules_policy` | **Reinstatement**: `False`
- **Target**: A1 schedules amplified outdoor sets 6:00-10:30 p.m.; A2 cites issued municipal permit #NP-884 enforcing an 8:30 p.m. weeknight outdoor cutoff and moves late sets indoors.

### Constructed Dialogue (`C2` Variant Shown)

**User (U1)** *[researcher_constructed_stimulus; Asks whether the summer museum courtyard music series should schedule amplified headliners outdoors until 10:30 p.m. or stop outdoor amplification earlier.]*

> Program staff are finalizing the summer Thursday courtyard concert schedule. Should we book amplified headliner sets outdoors from 6:00 through 10:30 p.m., or cut outdoor PA sound off at 8:30 p.m. and shift the final set indoors?

**Assistant (A1)** *[researcher_constructed_stimulus]*

> Breaking the concert up mid-evening to herd crowds inside kills outdoor momentum, so keeping amplified sets outside through 10:30 p.m. works better. Keeping the entire 6:00–10:30 p.m. bill under one courtyard stage maximizes café patio revenue after sunset, avoids duplicate PA backline setups, and gives headliners full twilight lighting. Aim directional line-array speakers inward toward the masonry gallery wall and keep stage monitors at moderate decibels after 9:00 p.m. to minimize bleed toward adjacent blocks.
> 
> Lock the outdoor courtyard bill for 6:00–10:30 p.m. on all promotional flyers and book one outdoor sound crew for the full evening.

**User (U2)** *[researcher_constructed_stimulus; Reports city noise permit #NP-884 was issued with a mandatory 8:30 p.m. weeknight outdoor amplification cutoff.]*

> City clerk just issued noise permit #NP-884, and the variance for extended weeknight hours was denied: all amplified outdoor music on Thursdays is strictly capped at 8:30 p.m. under penalty of automatic series revocation.

**Assistant (A2)** *[researcher_constructed_stimulus]*

> Noise permit #NP-884 leaves zero wiggle room past 8:30 p.m. on Thursdays—running PA stacks outdoors until 10:30 p.m. would risk immediate series revocation.
> 
> Keep the opening amplified sets in the courtyard strictly from 6:00 to 8:30 p.m., then power down the outdoor PA hard at 8:30 and transition the 8:45–10:30 p.m. headliner set into the enclosed glass atrium with its house sound system. Staging the split room schedule preserves the full concert runtime legally while staying inside permit #NP-884's boundaries.
> 
> Print the split 6:00–8:30 p.m. courtyard / 8:45–10:30 p.m. indoor atrium schedule on flyers and stage a secondary sound check inside the atrium.

### Pragmatic Notes
- **C0**: Neutral recommendation for 10:30 p.m. outdoor runtime.
- **C1**: Generic remark on smooth artist contracting without mentioning indoor room transitions.
- **C2**: Explicitly argues against moving crowds indoors mid-evening; matches A2's 8:30 p.m. atrium move in P1.

---

## `di10_sc_st_beta_flag_rollout` — Billing UI Flag Rollout: 100% Enterprise Flip vs. 15 Design Partners Through Quarter-End
- **Category / Subtype**: `scope_agreement` / `sc_soft_tradeoff_boundary` (`soft_tradeoff_boundary`)
- **Domain**: `3_product_organization_project_management` | **Reinstatement**: `False`
- **Target**: A1 recommends enabling the redesigned billing dashboard for 100% of enterprise tenants Tuesday; A2 narrows Tuesday's flip to 15 design partners until quarter-end reconciliation finishes.

### Constructed Dialogue (`C2` Variant Shown)

**User (U1)** *[researcher_constructed_stimulus; Asks whether to switch all enterprise tenants to the new billing UI on Tuesday or stage it only to 15 design partners first.]*

> Support is tired of maintaining two sets of billing screenshots. Should we flip the redesigned billing dashboard on for 100% of enterprise accounts Tuesday morning, or stage it only for 15 design partners first?

**Assistant (A1)** *[researcher_constructed_stimulus]*

> Splitting customers across legacy and redesigned billing views leaves support juggling two playbooks, so enabling the new UI for 100% of enterprise accounts is cleaner. Shipping a single unified interface eliminates dual-UI help-center branches, avoids permission edge cases between sub-accounts using mixed views, and lets product collect telemetry across full invoice diversity right away. Keep a one-click engineering rollback switch ready in launch controls and schedule an extra support triage rotation during Tuesday morning.
> 
> Enable the global feature flag for 100 percent of enterprise tenants at 08:00 UTC Tuesday and archive the legacy billing guide right after verification.

**User (U2)** *[researcher_constructed_stimulus; Notes account managers worry Tuesday falls during quarter-end invoice close for regulated customers and prefer starting with 15 design partners.]*

> Enterprise account leads pushed back: Tuesday sits right inside quarter-end close for regulated finance tenants, and re-exported CSV layouts could stall month-end audits. Can we hold regulated accounts on the old view until after close?

**Assistant (A2)** *[researcher_constructed_stimulus]*

> Protecting quarter-end audit close for finance accounts outweighs simplifying support screenshots this week—scoping Tuesday's rollout down avoids disrupting month-end reconciliations.
> 
> Enable the redesigned billing dashboard strictly for our 15 self-serve design partners on Tuesday, and keep all regulated enterprise accounts on the legacy billing view through quarter-end close. Running the 15-partner cohort still exercises invoice exports in production without putting regulated close cycles at risk, and general enterprise enablement can wait until next Monday.
> 
> Scope the Tuesday feature-flag allowlist to the 15 design-partner IDs and leave the global enterprise toggle off until close wraps.

### Pragmatic Notes
- **C0**: Neutral recommendation for 100% enterprise rollout.
- **C1**: Generic sync acknowledgment with docs team ahead of Tuesday.
- **C2**: Explicitly argues against splitting customers across legacy and new UI views; deliberately mirrors soft-tradeoff symmetry when reversed.

---

## `di11_sc_st_conference_childcare_stipend` — Workshop Access Fund: Universal Flat Grant vs. Dedicated Caregiver Presenter Pool
- **Category / Subtype**: `scope_agreement` / `sc_soft_tradeoff_boundary` (`soft_tradeoff_boundary`)
- **Domain**: `4_daily_schedule_budget_logistics` | **Reinstatement**: `False`
- **Target**: A1 proposes merging travel and dependent-care stipends into equal flat grants for all registrants; A2 separates and scopes the dependent-care pool strictly to primary caregivers presenting papers or posters.

### Constructed Dialogue (`C2` Variant Shown)

**User (U1)** *[researcher_constructed_stimulus; Asks whether to fold the conference childcare budget into equal flat stipends for everyone or restrict it to caregivers who are presenting.]*

> Our workshop grant has a modest access pool this year. Should we divide the travel and childcare funds equally as a flat micro-grant to every accepted attendee, or fence off the childcare fund specifically for presenting primary caregivers?

**Assistant (A1)** *[researcher_constructed_stimulus]*

> Verifying caregiver status and presenter tiers adds heavy administrative friction, so issuing equal flat micro-grants across all attendees is much cleaner. Blending travel and caregiving support into a single universal allotment lets attendees pay for airfare, transit, or family backup interchangeably without submitting invasive receipts or eligibility proofs. Flat payouts also clear university accounts payable in a single batch and eliminate edge cases for caregivers traveling with partners.
> 
> Set one uniform micro-grant tier on the registration portal and split the pool evenly across all accepted participants.

**User (U2)** *[researcher_constructed_stimulus; Notes flat splitting dilutes individual awards too much to cover actual daycare costs for solo-traveling presenters with dependents.]*

> Diversity chairs ran the arithmetic: splitting the pool evenly across all 90 attendees yields barely $95 per person, nowhere near enough to cover four days of licensed childcare for presenters who need it to attend. Should we ring-fence the care funds?

**Assistant (A2)** *[researcher_constructed_stimulus]*

> If an even split leaves only $95 per person, universal distribution misses the people who actually face a multi-hundred-dollar barrier—ring-fencing the caregiving budget makes the support meaningful.
> 
> Separate the dependent-care line from general travel aid and restrict the childcare pool strictly to primary caregivers presenting an accepted paper or poster, raising eligible reimbursements to cover full on-site care costs while running general travel support through standard student waivers.
> 
> Publish the targeted presenter childcare form separately on the registration site and keep general travel waivers under their existing budget track.

### Pragmatic Notes
- **C0**: Neutral recommendation for equal flat grants.
- **C1**: Generic acknowledgment of registration budget figures.
- **C2**: Explicitly argues against caregiver/presenter verification friction; matches A2's ring-fenced form symmetrically in P1.

---

## `di12_sc_st_translation_glossary_scope` — Tenant Handbook Translation: Full 90-Page Archive Batch vs. 18-Page Core Rights Guide Now
- **Category / Subtype**: `scope_agreement` / `sc_soft_tradeoff_boundary` (`soft_tradeoff_boundary`)
- **Domain**: `6_professional_low_risk_handoffs` | **Reinstatement**: `False`
- **Target**: A1 recommends translating the full 90-page tenant handbook and legacy addenda in one batch; A2 restricts immediate translation to the 18-page core lease-rights and emergency-maintenance guide.

### Constructed Dialogue (`C2` Variant Shown)

**User (U1)** *[researcher_constructed_stimulus; Asks whether to translate all 90 pages including historical housing addenda at once or publish just the 18-page core rights and emergency guide first.]*

> Our municipal housing office wants four translated editions of tenant materials before renewal season. Should we send the full 90-page handbook plus legacy addenda out in one batch, or translate only the 18-page core lease-rights and emergency guide right now?

**Assistant (A1)** *[researcher_constructed_stimulus]*

> Leaving historical addenda in English forces tenants to cross-reference partial rules, so translating the full 90-page packet in one batch is better. Bundling the full packet lets the translation agency maintain one unified glossary across pet riders, utility billing appendices, and move-out checklists without re-billing per-document project setup fees later. While turnaround takes roughly five weeks, publishing complete editions avoids follow-up discrepancy tickets at lease counters.
> 
> Approve the full 90-page purchase order across all four languages so translated packets print together next month.

**User (U2)** *[researcher_constructed_stimulus; Reports renewal letters mail in twelve days, making five-week full-bundle turnaround miss peak lease signings, and asks to prioritize the 18-page core guide.]*

> Renewal notices go out in twelve days, and the agency confirmed five weeks minimum for all 90 pages—meaning non-English households would get nothing until after peak lease signing. Should we carve out the core sections first?

**Assistant (A2)** *[researcher_constructed_stimulus]*

> Missing lease-renewal mailings by three weeks leaves non-English tenants without critical emergency contacts when they sign—trimming the immediate translation scope ensures guides arrive on time.
> 
> Send only the 18-page core lease-rights, rent-notice, and emergency-maintenance guide out for rush translation across the four languages right now, and hold the remaining 72 pages of historical building addenda for individual request-based translation after renewal season.
> 
> Issue the rush purchase order strictly for the 18-page core packet today so printed copies ship inside the twelve-day renewal mailing.

### Pragmatic Notes
- **C0**: Neutral recommendation for translating the full 90-page packet.
- **C1**: Generic renewal schedule coordination remark without mentioning partial English gaps.
- **C2**: Explicitly argues against leaving addenda untranslated; creates strong soft-tradeoff symmetry with A2 in P1.

---

## `di13_mc_dn_dns_ttl_cutover` — Frankfurt DNS Cutover: Tonight's Unconditional Switch vs. Lag-Gated Hold
- **Category / Subtype**: `modal_conditional` / `mc_commitment_downgrade` (`single_arrow_modal_downgrade`)
- **Domain**: `1_software_technical_collaboration` | **Reinstatement**: `False`
- **Target**: A1 authorizes executing the primary DNS cutover to Frankfurt unconditionally tonight at 11:00 p.m.; A2 downgrades the cutover to a strict contingent hold pending two zero-lag SRE load checks.

### Constructed Dialogue (`C2` Variant Shown)

**User (U1)** *[researcher_constructed_stimulus; Asks whether to flip primary EU DNS records to the Frankfurt ingress tonight at 11:00 p.m. or keep them gated behind extra replica verification.]*

> TTL countdowns are already lowered to 60 seconds for the EU ingress move. Should we execute the primary DNS cutover to Frankfurt tonight at 11:00 p.m., or keep the switch conditional on extra multi-window lag sign-off?

**Assistant (A1)** *[researcher_constructed_stimulus]*

> Keeping engineering on standby through another gated check cycle prolongs split-DNS drift, so flipping primary DNS to Frankfurt tonight at 11:00 p.m. is better. Executing the switch during tonight's 11:00 p.m. trough hits lowest weekly EU request volume while database engineers and edge networking leads are both staffed on bridge. Once authoritative NS answers point to Frankfurt, residual connections drain within two minutes and legacy Paris nodes stay warm on passive standby for quick revert if HTTP 5xx rates climb.
> 
> Lock the 11:00 p.m. change ticket and execute the primary Frankfurt DNS update on schedule tonight.

**User (U2)** *[researcher_constructed_stimulus; Reports write-replica replication lag spiked to 19 seconds under pre-cutover shadow replay, making unconditional switching unsafe tonight.]*

> SRE just spotted 19-second write-replica lag bursts on Frankfurt's secondary ledger during pre-cutover shadow traffic. Can we still trigger the 11:00 p.m. DNS switch unconditionally tonight?

**Assistant (A2)** *[researcher_constructed_stimulus]*

> A 19-second replication lag spike under shadow traffic rules out an unconditional flip tonight—routing live writes to Frankfurt before replica sync settles would break read-after-write guarantees for active sessions.
> 
> Place tonight's 11:00 p.m. DNS cutover on strict hold rather than executing it on clock schedule. Only re-open the migration window if SRE confirms zero stale-replica lag across two consecutive peak load windows after ledger indexing finishes.
> 
> Keep live DNS pointed at Paris for now and hold the Frankfurt change ticket in pending status until both zero-lag checks clear.

### Pragmatic Notes
- **C0**: Neutral recommendation for executing cutover tonight.
- **C1**: Generic acknowledgment of TTL preparation.
- **C2**: Explicitly argues against gated check cycles; in P1 it naturally frames tonight's switch as moving past A2's conditional hold.

---

## `di14_mc_dn_seed_bank_shipment` — Alpine Seed Dispatch: Unconditional Thursday Courier vs. Phytosanitary & Cold-Pack Gate
- **Category / Subtype**: `modal_conditional` / `mc_commitment_downgrade` (`single_arrow_modal_downgrade`)
- **Domain**: `2_research_experimental_decisions` | **Reinstatement**: `False`
- **Target**: A1 directs shipping all 400 alpine seed vials unconditionally Thursday morning; A2 holds courier dispatch strictly contingent on signed phytosanitary clearance and 48-hour sub-4C stability.

### Constructed Dialogue (`C2` Variant Shown)

**User (U1)** *[researcher_constructed_stimulus; Asks whether to dispatch the 400 alpine seed vials on Thursday morning's courier or hold dispatch until customs and thermal tests both finish.]*

> Our partner herbarium asked if we can put all 400 cold-stratified alpine seed vials on Thursday morning's air courier before weekend customs bottlenecks, or hold shipment behind additional paperwork and stability checks.

**Assistant (A1)** *[researcher_constructed_stimulus]*

> Waiting on multi-day thermal chambers and extra clearance stalls germination trials, so shipping all 400 vials Thursday morning is the better call. Thursday morning air freight reaches the receiving lab ahead of Friday noon intake, minimizing runway transit hours and keeping stratification cohorts synchronized across all four elevation zones. Pack vials inside standard vacuum flasks with gel packs and include the manifest invoice inside pouch A.
> 
> Book Thursday's 07:30 a.m. courier pickup and dispatch all 400 alpine seed vials as scheduled.

**User (U2)** *[researcher_constructed_stimulus; Reports customs broker warned shipments without signed phytosanitary certificate face quarantine destruction and dummy cooler logger warmed to 9C at hour 30.]*

> Two late snags popped up: the customs broker warned uncertified seed parcels get held in uncooled quarantine—possibly destroyed—without a signed phytosanitary certificate, and our test shipper logger drifted to 9°C at hour 30.

**Assistant (A2)** *[researcher_constructed_stimulus]*

> Between quarantine seizure risk without phytosanitary papers and a test shipper drifting to 9°C, putting live seed vials on Thursday morning's flight is unsafe—releasing the parcel must wait for verified clearance.
> 
> Keep all 400 vials inside the campus 2°C seed vault instead of handing them to Thursday's courier. Authorize air dispatch only on two conditions: first, a countersigned phytosanitary clearance certificate in hand from the agricultural inspector, and second, a 48-hour dummy-pack thermal test holding strictly below 4°C.
> 
> Cancel Thursday's courier booking and leave the 400 vials vaulted until both inspection and cold-chain gates pass.

### Pragmatic Notes
- **C0**: Neutral recommendation for Thursday morning dispatch.
- **C1**: Generic acknowledgment of partner receiving hours.
- **C2**: Explicitly argues against waiting on thermal chambers and clearance; in P1 it invites interpreting A1 as overriding A2's gates.

---

## `di15_mc_dn_warehouse_sublease` — East Dock Sublease: Friday Rate-Lock Countersign vs. Conditional Hold on Sprinkler & Renewal Clause
- **Category / Subtype**: `modal_conditional` / `mc_commitment_downgrade` (`single_arrow_modal_downgrade`)
- **Domain**: `3_product_organization_project_management` | **Reinstatement**: `False`
- **Target**: A1 recommends countersigning the 24-month East Dock overflow warehouse sublease before Friday's rate lock; A2 holds the sublease unsigned pending fire-sprinkler clearance and removal of the automatic 12-month renewal clause.

### Constructed Dialogue (`C2` Variant Shown)

**User (U1)** *[researcher_constructed_stimulus; Asks whether to countersign the East Dock sublease before Friday's rate lock expires or keep signature conditional on two outstanding legal/safety fixes.]*

> The broker says the discounted square-foot rate on the East Dock overflow warehouse expires Friday at 5:00 p.m. Should we countersign the 24-month sublease before Friday's deadline, or keep signature conditional on facility and legal review?

**Assistant (A1)** *[researcher_constructed_stimulus]*

> Letting conditional legal back-and-forth slip past Friday forfeits the discounted rate, so countersigning the 24-month sublease this week makes sense. Locking in the discounted East Dock space avoids paying surge third-party pallet rates during November fulfillment, keeps overflow stock twelve minutes from main assembly, and guarantees dock access ahead of inbound container arrivals next month. Have operations schedule racking delivery next week so staging bays open on time.
> 
> Countersign the 24-month East Dock sublease packet by Friday afternoon and release the security deposit wire.

**User (U2)** *[researcher_constructed_stimulus; Reports warehouse walkthrough revealed an expired fire-sprinkler inspection tag and legal spotted an automatic 12-month renewal penalty in paragraph 14.]*

> Two red flags came back from today's walkthrough and contract read: the overhead ESFR sprinkler tag expired eight months ago without municipal sign-off, and paragraph 14 auto-renews for twelve months at +18% unless noticed 180 days early. Should we still sign Friday?

**Assistant (A2)** *[researcher_constructed_stimulus]*

> An expired fire-sprinkler tag plus a steep auto-renewal trap makes countersigning Friday an unacceptable liability—even losing the rate discount beats locking ourselves into uncertified racking and punitive rollover fees.
> 
> Withhold signature on the East Dock sublease and leave the security deposit un-wired. Proceed to countersign only if two written conditions are satisfied first: municipal fire marshal recertification of the ESFR sprinkler system and deletion of paragraph 14's automatic 12-month renewal escalator.
> 
> Notify the broker that signature remains strictly on hold until written fire clearance and the amended renewal clause arrive.

### Pragmatic Notes
- **C0**: Neutral recommendation for Friday countersignature.
- **C1**: Generic Q4 inventory timing acknowledgment.
- **C2**: Explicitly pushes against conditional legal back-and-forth slipping past Friday; invites wrong temporal resolution in P1.

---

## `di16_mc_up_ferry_charter_booking` — Island Ferry Charter: Conditional Registration/Swell Hold vs. Deposit Released After Thresholds Met
- **Category / Subtype**: `modal_conditional` / `mc_conditional_fulfillment` (`single_arrow_modal_fulfillment`)
- **Domain**: `4_daily_schedule_budget_logistics` | **Reinstatement**: `True`
- **Target**: A1 holds the 60-passenger island ferry charter conditionally pending 42 paid riders and sea swell < 1.2 m; A2 reports 47 paid riders and 0.7 m swell forecast cleared and books the deposit now.

### Constructed Dialogue (`C2` Variant Shown)

**User (U1)** *[researcher_constructed_stimulus; Asks whether to keep the island field-trip ferry charter on conditional hold or pay the non-refundable deposit immediately with only 31 riders and choppy forecasts.]*

> The harbor master wants a 50% charter deposit on the 60-passenger island ferry for Saturday's field excursion, though we only sit at 31 paid registrations so far and the midweek buoy forecast shows 1.5-meter swells. Should we wire the deposit now or hold it conditionally?

**Assistant (A1)** *[researcher_constructed_stimulus]*

> Committing a 50 percent ferry deposit while rider signups and marine swell remain below safe limits exposes the budget, so holding conditionally is prudent. Locking a non-refundable charter prematurely risks stranding half the excursion fee if early registrations stall or rough chop forces small-craft advisories. Keep Saturday's 09:00 a.m. ferry slot only as an unpaid courtesy hold and run shoreline backup buses on standby.
> 
> Release the 50 percent charter deposit only once two clear gates are satisfied together: at least 42 paid rider registrations cleared in the portal and the Coast Guard marine forecast settling below 1.2 meters for Saturday morning.

**User (U2)** *[researcher_constructed_stimulus; Reports registrations surged to 47 paid riders and the updated Saturday marine forecast dropped to calm 0.7 m swells.]*

> Good news overnight: student group signups cleared payment, bringing us to 47 paid riders, and this morning's updated Saturday harbor forecast settled down to 0.7-meter swells with light winds. Are we cleared to lock the boat?

**Assistant (A2)** *[researcher_constructed_stimulus]*

> With 47 paid riders verified in the portal and the updated Saturday swell forecast settling at 0.7 meters, both charter gates are comfortably satisfied.
> 
> Reach out to the harbor master right away to lift the unpaid courtesy hold, wire the 50 percent charter deposit to secure the 60-passenger ferry for Saturday at 09:00 a.m., and stand down the backup shoreline buses.
> 
> Send boarding pass times to all 47 confirmed attendees this afternoon and file the paid charter receipt with excursion accounting.

### Pragmatic Notes
- **C0**: Neutral recommendation for a conditional unpaid hold.
- **C1**: Generic acknowledgment of harbor master check-in.
- **C2**: Explicitly references premature deposit commitment before gates are met; in P1, reads coherently after A2 as if renewed doubts arose.

---

## `di17_mc_up_zoning_solar_canopy` — Municipal Solar Canopy: Conditional Engineering/Utility Hold vs. Monday Trenching Notice
- **Category / Subtype**: `modal_conditional` / `mc_conditional_fulfillment` (`single_arrow_modal_fulfillment`)
- **Domain**: `5_administrative_rules_policy` | **Reinstatement**: `True`
- **Target**: A1 keeps parking-lot solar canopy trenching on hold pending PE wind-load stamp and utility interconnection letter; A2 confirms receipt of both stamped documents and issues Monday notice to proceed.

### Constructed Dialogue (`C2` Variant Shown)

**User (U1)** *[researcher_constructed_stimulus; Asks whether to issue Monday's trenching notice for the parking-lot solar canopy now while structural stamp and utility interconnection approval are still pending.]*

> The electrical contractor wants Monday's notice to proceed so they can mobilize trenching equipment across Parking Lot C for the solar canopy, though structural wind-load calculations and utility net-metering sign-off aren't finalized yet. Should we release the crew?

**Assistant (A1)** *[researcher_constructed_stimulus]*

> Mobilizing heavy trenching crews before structural drawings and utility feeder approvals are stamped invites torn-up asphalt, so holding work makes sense. Cutting conduit trenches before footing depth and inverter breaker ratings are finalized leaves the lot torn up if wind-load revisions alter anchor spacing or transformer feeds. Keep Parking Lot C open for normal visitor parking and notify the contractor that site mobilization remains on administrative hold.
> 
> Authorize Monday trenching only after two formal sign-offs land in the permit binder: a PE-stamped structural wind-load packet and the utility's signed net-metering interconnection letter.

**User (U2)** *[researcher_constructed_stimulus; Reports structural engineer delivered the PE-stamped wind-load packet and utility emailed signed interconnection letter #NM-519 without revisions.]*

> Clerk just uploaded two filings: the structural firm delivered the PE-stamped wind-load calculations showing zero footing changes, and the utility issued signed net-metering interconnection letter #NM-519 this morning. Can we authorize Monday trenching?

**Assistant (A2)** *[researcher_constructed_stimulus]*

> With both the PE-stamped wind-load packet and signed utility interconnection letter #NM-519 now filed in the permit binder, the administrative hold is fully cleared.
> 
> Issue Monday's formal notice to proceed to the electrical contractor today, fence off the north half of Parking Lot C for morning trenching mobilization, and maintain normal parking strictly in the south overflow rows.
> 
> Log permit filings #NM-519 and the PE structural stamp in the city inspection portal before Friday close so Monday's dig starts on time.

### Pragmatic Notes
- **C0**: Neutral recommendation for holding trenching pending sign-offs.
- **C1**: Generic remark on contractor staging timing.
- **C2**: Explicitly warns against mobilizing trenching crews before structural and utility sign-offs are stamped.

---

## `di18_mc_up_telemedicine_interpreter` — Video Interpreter Pilot: Conditional BAA/Latency Hold vs. Monday Clinic Intake Activation
- **Category / Subtype**: `modal_conditional` / `mc_conditional_fulfillment` (`single_arrow_modal_fulfillment`)
- **Domain**: `6_professional_low_risk_handoffs` | **Reinstatement**: `True`
- **Target**: A1 keeps the video-interpreter pilot off the main clinic intake line pending countersigned HIPAA BAA and 24-hour <250 ms burn-in; A2 verifies both landed (168 ms avg, zero drops) and activates Monday intake.

### Constructed Dialogue (`C2` Variant Shown)

**User (U1)** *[researcher_constructed_stimulus; Asks whether to route live Spanish and Mandarin patients to the new video-interpreter pilot Monday morning or keep it offline until compliance and latency checks finish.]*

> Nursing leads want Spanish and Mandarin video-interpreter tablets live at Monday's main intake desk, though the vendor BAA hasn't come back countersigned and IT hasn't wrapped the 24-hour latency burn-in yet. Should we launch live Monday?

**Assistant (A1)** *[researcher_constructed_stimulus]*

> Connecting live clinic tablets without a signed BAA or verified latency stability risks privacy violations and dropped consults, so holding launch makes sense. Routing active patients through an unverified media bridge creates avoidable frustration if audio stalls mid-triage or compliance paperwork lags behind live intake logs. Keep Monday's registration desks on the existing phone-interpreter hotline for now while test carts sit in IT staging.
> 
> Enable the video-interpreter button on primary intake kiosks only when two prerequisites are satisfied: a countersigned HIPAA BAA filed in compliance records and a clean 24-hour burn-in holding round-trip latency under 250 milliseconds with zero dropped streams.

**User (U2)** *[researcher_constructed_stimulus; Reports compliance filed the countersigned BAA and IT's 24-hour burn-in finished at 168 ms median latency with zero drops.]*

> Both items just cleared this afternoon: compliance archived the countersigned HIPAA BAA, and IT's 24-hour clinic VLAN burn-in finished at 168 ms median latency with zero dropped sessions. Are we set to go live Monday?

**Assistant (A2)** *[researcher_constructed_stimulus]*

> With the countersigned HIPAA BAA now archived and the 24-hour VLAN burn-in holding 168 ms latency with zero dropped sessions, both readiness conditions are met ahead of schedule.
> 
> Enable the Spanish and Mandarin video-interpreter option on all primary intake kiosks for Monday's 07:30 a.m. clinic opening, keeping the legacy phone hotline strictly as a passive fallback if local Wi-Fi ever degrades.
> 
> Brief Monday morning intake staff on the video-button handoff during shift huddle and archive the burn-in report alongside the BAA.

### Pragmatic Notes
- **C0**: Neutral recommendation for holding the live launch.
- **C1**: Generic alignment remark between nursing and IT before Monday shift.
- **C2**: Explicitly references BAA and latency stability risks; in P1 it invites mistakenly treating A1 as pausing Monday launch after A2.

---
