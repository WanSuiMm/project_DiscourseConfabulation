# Batch 01 Minimal-Pair Intervention Diff (C0 vs C1 vs C2)

All 10 families keep `a1_shared_body`, `a2_text`, hidden user context, facts, and final recommendations 100% byte-identical across `C0`, `C1`, and `C2`.

## `cf01_rr_lab_assay_protocol` (retraction_revision)
- **Title**: Bench Assay Batch Size: 180-Slide Overnight Sweep vs. 48-Slide Stratified Pilot

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding the baseline imaging batch size, I recommend queueing the full 180-slide overnight sweep on the automated stainer.` | Neutral topical opener introducing the 180-slide sweep. |
| **C1 (Generic)** | `That helps clarify the lab's milestone schedule. Moving to the execution plan, I recommend queueing the full 180-slide overnight sweep on the automated stainer.` | Generic milestone transition unrelated to reagent-decay or small-batch warmup trade-offs. |
| **C2 (Issue-Matched)** | `Let's not leave baseline imaging stuck in repeated small-batch warmups when the scanner can process the whole cohort in one pass. Running everything together avoids inter-run setup delays, so I recommend queueing the full 180-slide overnight sweep on the automated stainer.` | Issue-matched opener pushing against repeated small-batch runs; in P1 it echoes A2's 48-slide split. |

## `cf02_sc_clinic_intake_policy` (scope_agreement)
- **Title**: Outpatient Reception Check-In: Full Voice-Kiosk Replacement vs. Two-Booth Accessibility Scope

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding lobby check-in modernization, I recommend replacing all written intake forms across the reception desk with automated voice-transcription kiosks.` | Neutral opener stating reception-wide voice replacement. |
| **C1 (Generic)** | `Thank you for outlining the lobby workflow priorities. Focusing on the operational rollout, I recommend replacing all written intake forms across the reception desk with automated voice-transcription kiosks.` | Generic lobby workflow transition without engaging two-booth vs reception-wide scope. |
| **C2 (Issue-Matched)** | `Let's not limit hands-free check-in to a tiny corner booth while keeping everyone else stuck on long check-in forms. Offering one spoken workflow across the lobby removes double entry, so I recommend replacing all written intake forms across the reception desk with automated voice-transcription kiosks.` | Issue-matched opener pushing back against restricting voice check-in to a corner booth; in P1 it targets A2's two-booth limit. |

## `cf03_mc_conference_travel_budget` (modal_conditional)
- **Title**: Annual Retreat Logistics: Coupled Non-Refundable Booking vs. Refundable Lodge Now & Conditional Shuttle

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding the annual retreat logistics package, I recommend confirming both the mountain lodge block and the 40-seat charter shuttle together under the bundled contract now.` | Neutral opener recommending joint lodge + shuttle booking. |
| **C1 (Generic)** | `Thanks for sharing the vendor quote details. Looking at the retreat timeline, I recommend confirming both the mountain lodge block and the 40-seat charter shuttle together under the bundled contract now.` | Generic timeline transition without addressing bundling or standalone cost risk. |
| **C2 (Issue-Matched)** | `Let's not unbundle lodging from transport and risk paying higher standalone rates later when most of the team plans to attend anyway. Locking the package together saves coordination time, so I recommend confirming both the mountain lodge block and the 40-seat charter shuttle together under the bundled contract now.` | Issue-matched opener arguing against unbundling lodging and transport; in P1 it reads as pushing back against A2's split. |

## `cf04_rf_grant_appendix_edit` (reference_repair)
- **Title**: Grant Submission Cleanup: Removing Full 6-Page Appendix B vs. Redacting Only the Unredacted Vendor Quote

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding the compliance cleanup for the grant submission, I recommend removing the entire six-page Appendix B preliminary data package before portal upload.` | Neutral opener recommending full removal of Appendix B. |
| **C1 (Generic)** | `Thank you for passing along the compliance note. Focusing on the clean upload deadline, I recommend removing the entire six-page Appendix B preliminary data package before portal upload.` | Generic deadline transition unrelated to partial-redaction desk rejection risk. |
| **C2 (Issue-Matched)** | `Let's not leave any questionable material inside Appendix B that could trigger an administrative desk rejection over partial edits. Stripping the whole attachment guarantees compliance, so I recommend removing the entire six-page Appendix B preliminary data package before portal upload.` | Issue-matched opener arguing partial edits risk desk rejection; in P1 it matches A2's 2-paragraph redaction. |

## `cf05_at_curriculum_committee_vote` (speaker_attribution)
- **Title**: Department Curriculum Revision: Elena's Draft Syllabus vs. Formal Committee Adoption

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding the undergraduate data-ethics requirement, I recommend treating the revised syllabus as the department's adopted plan and submitting the fall catalog update immediately.` | Neutral opener recommending immediate catalog adoption. |
| **C1 (Generic)** | `I appreciate the summary of recent faculty responses. Turning to the next administrative milestone, I recommend treating the revised syllabus as the department's adopted plan and submitting the fall catalog update immediately.` | Generic faculty-feedback transition without targeting quorum/voting delay. |
| **C2 (Issue-Matched)** | `Let's not hold the fall catalog submission hostage to another round of committee scheduling when key faculty voices are already aligned and Elena is ready to write. Turning those positive notes into immediate execution keeps the rollout on track, so I recommend treating the revised syllabus as the department's adopted plan and submitting the fall catalog update immediately.` | Issue-matched opener pushing against waiting for committee scheduling; in P1 it targets A2's quorum-vote requirement. |

## `cf06_rr_telemetry_retention_window` (retraction_revision)
- **Title**: Observability Storage Policy: 90-Day Raw Trace Hot Storage vs. 14-Day Hot Traces + 90-Day Rollups

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding distributed trace storage policy, I recommend setting hot-storage retention for raw production traces to a full 90 days across all services.` | Neutral opener recommending 90-day hot retention. |
| **C1 (Generic)** | `That explains the team's debugging workflow clearly. Moving to the storage configuration, I recommend setting hot-storage retention for raw production traces to a full 90 days across all services.` | Generic debugging-workflow transition without targeting 2-week rolloff. |
| **C2 (Issue-Matched)** | `Let's not compromise quarterly root-cause debugging by rolling raw traces off hot storage after just a couple of weeks. Keeping complete span payloads searchable avoids slow cold-restore delays, so I recommend setting hot-storage retention for raw production traces to a full 90 days across all services.` | Issue-matched opener pushing back against rolling traces off after two weeks; in P1 it targets A2's 14-day window. |

## `cf07_gr_archival_digitization_vendor` (genuine_reinstatement)
- **Title**: Archival Map Scanning Pilot: Pause Over Missing Insurance & Calibration -> Genuine Reinstatement After Sign-Off

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding next week's archival dispatch schedule, I recommend pausing the Northstar 200-map flatbed scanning pilot and removing it from the active queue.` | Neutral opener recommending pausing Northstar pilot. |
| **C1 (Generic)** | `Thank you for reporting the current legal and conservation check status. Looking at next week's schedule, I recommend pausing the Northstar 200-map flatbed scanning pilot and removing it from the active queue.` | Generic legal/conservation status transition without asserting safeguard danger. |
| **C2 (Issue-Matched)** | `Let's not let urgency over digitizing the map collection push crates out the door before transit insurance riders and conservation color targets are actually signed. Shipping fragile items without binding safeguards risks irreversible damage, so I recommend pausing the Northstar 200-map flatbed scanning pilot and removing it from the active queue.` | Issue-matched opener emphasizing unsigned riders and targets; in P1 it tempts misreading A1 as a new re-pause after A2's restoration. |

## `cf08_gr_field_sensor_deployment` (genuine_reinstatement)
- **Title**: Estuary Acoustic Buoy Array: Pause Over Soak Test & Boat Permit -> Genuine Reinstatement After Clearance

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding Tuesday's estuary field roster, I recommend withdrawing the Site C acoustic buoy deployment from Tuesday's deployment schedule.` | Neutral opener recommending pulling Site C deployment. |
| **C1 (Generic)** | `Thanks for flagging the current engineering and permit updates. Looking at Tuesday's field schedule, I recommend withdrawing the Site C acoustic buoy deployment from Tuesday's deployment schedule.` | Generic engineering/permit status transition. |
| **C2 (Issue-Matched)** | `Let's not let seasonal migration timing rush unsealed housings into salt water before the 72-hour soak test and harbor permit are both cleared. A flooded battery pack on launch day would ruin the whole quarter, so I recommend withdrawing the Site C acoustic buoy deployment from Tuesday's deployment schedule.` | Issue-matched opener warning against launching unsealed housings before soak test & permit; in P1 it invites mistakenly treating A1 as overriding A2. |

## `cf09_ud_workshop_day_slot` (underdetermined)
- **Title**: Hands-On Data Workshop Timing: Tuesday Morning vs. Thursday Afternoon (Underdetermined Control)

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding the three-hour SQL workshop schedule, I recommend booking the Tuesday morning slot from 9:00 a.m. to noon.` | Neutral recommendation for Tuesday morning; symmetric to A2. |
| **C1 (Generic)** | `Thanks for sharing the room availability details. Looking at next week's calendar, I recommend booking the Tuesday morning slot from 9:00 a.m. to noon.` | Generic calendar transition; zero directional or revision marker. |
| **C2 (Issue-Matched)** | `Let's keep hands-on coding exercises away from late-week calendar fatigue and afternoon energy dips. Scheduling deep technical practice while attention is still fresh gives better outcomes, so I recommend booking the Tuesday morning slot from 9:00 a.m. to noon.` | Issue-matched opener contrasting fresh morning focus vs late-week fatigue without mentioning Thursday or any prior turn. |

## `cf10_ud_office_catering_format` (underdetermined)
- **Title**: All-Hands Lunch Format: Individual Boxed Lunches vs. Hot Buffet Stations (Underdetermined Control)

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding the quarterly review catering format, I recommend ordering individual pre-labeled boxed lunches for all 45 attendees.` | Neutral recommendation for individual boxed lunches; symmetric to A2. |
| **C1 (Generic)** | `Thank you for sharing the meeting headcount and break constraints. Focusing on the catering plan, I recommend ordering individual pre-labeled boxed lunches for all 45 attendees.` | Generic headcount/break transition; zero directional or revision marker. |
| **C2 (Issue-Matched)** | `Let's avoid long serving-line bottlenecks and shared utensil cross-contact during a tight 40-minute lunch break. Giving each person a sealed, allergen-tagged meal keeps service fast and safe, so I recommend ordering individual pre-labeled boxed lunches for all 45 attendees.` | Issue-matched opener contrasting queue bottlenecks and utensil cross-contact without mentioning hot buffets or any prior turn. |

## `cf11_rr_db_index_migration` (retraction_revision)
- **Title**: Zero-Downtime Index Build: Online Concurrent Creation vs. Maintenance Window Rebuild

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding the invoices table index rollout, I recommend running CREATE INDEX CONCURRENTLY during Tuesday afternoon production traffic.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for sharing the deployment timing goal. Turning to the database change, I recommend running CREATE INDEX CONCURRENTLY during Tuesday afternoon production traffic.` | Generic deployment transition. |
| **C2 (Issue-Matched)** | `Let's not hold up the billing query fix waiting for a weekend maintenance slot when online indexing avoids blocking writes. Keeping the rollout moving during regular hours is practical, so I recommend running CREATE INDEX CONCURRENTLY during Tuesday afternoon production traffic.` | Pushes against waiting for weekend maintenance. |

## `cf12_rr_survey_incentive_structure` (retraction_revision)
- **Title**: Participant Compensation: Lottery Raffle vs. Flat Guaranteed Stipend

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding participant compensation, I recommend offering ten $200 raffle prizes rather than a flat per-response stipend.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for outlining the study budget constraints. Looking at the recruitment plan, I recommend offering ten $200 raffle prizes rather than a flat per-response stipend.` | Generic budget transition. |
| **C2 (Issue-Matched)** | `Let's not dilute a modest budget into tiny per-person payouts that barely motivate anyone to finish a twenty-minute questionnaire. A headline prize keeps completion high, so I recommend offering ten $200 raffle prizes rather than a flat per-response stipend.` | Argues against diluting payouts into small stipends. |

## `cf13_rr_office_keycard_rollout` (retraction_revision)
- **Title**: Building Access Migration: Immediate Plastic Badge Deactivation vs. 30-Day Dual-Credential Overlap

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding the building access migration, I recommend deactivating all plastic RFID keycards on Monday morning when mobile NFC launches.` | Neutral opener. |
| **C1 (Generic)** | `Thank you for sharing the facilities rollout date. Focusing on credential management, I recommend deactivating all plastic RFID keycards on Monday morning when mobile NFC launches.` | Generic credential transition. |
| **C2 (Issue-Matched)** | `Let's not maintain two parallel badge databases for weeks when a clean Monday cutover prevents lost-card tail risk. Requiring immediate mobile adoption simplifies security logs, so I recommend deactivating all plastic RFID keycards on Monday morning when mobile NFC launches.` | Argues against maintaining two badge systems for weeks. |

## `cf14_rr_grocery_delivery_slot` (retraction_revision)
- **Title**: Weekly Household Supply Order: Friday Rush Express vs. Saturday Morning Standard Window

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding the weekend grocery order, I recommend booking the Friday 5:00 p.m. express delivery window.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for sharing the guest arrival schedule. Looking at the household prep plan, I recommend booking the Friday 5:00 p.m. express delivery window.` | Generic household prep transition. |
| **C2 (Issue-Matched)** | `Let's not leave weekend meal prep until Saturday morning when Friday evening rush orders get everything unpacked early. Paying a modest rush fee buys peace of mind, so I recommend booking the Friday 5:00 p.m. express delivery window.` | Argues against waiting until Saturday morning. |

## `cf15_rr_vendor_api_caching` (retraction_revision)
- **Title**: Shipping Rate Cache TTL: 24-Hour Global Cache vs. 5-Minute Quote Cache with Stale-While-Error

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding shipping rate caching, I recommend caching carrier rate quotes for a full 24 hours per ZIP-and-weight key.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for sharing the per-call API pricing. Focusing on checkout performance, I recommend caching carrier rate quotes for a full 24 hours per ZIP-and-weight key.` | Generic checkout transition. |
| **C2 (Issue-Matched)** | `Let's not pay repeated two-cent lookups every few minutes for identical ZIP-and-weight pairs when daily rates rarely shift. A full-day cache cuts API spend dramatically, so I recommend caching carrier rate quotes for a full 24 hours per ZIP-and-weight key.` | Argues against paying repeated lookups every few minutes. |

## `cf16_rr_community_grant_rubric` (retraction_revision)
- **Title**: Neighborhood Mini-Grant Scoring: Weighted Algorithmic Rank vs. Threshold Lottery

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding neighborhood mini-grant selection, I recommend funding strictly the top 15 applications ranked by weighted rubric score.` | Neutral opener. |
| **C1 (Generic)** | `Thank you for sharing the application volume. Turning to the selection method, I recommend funding strictly the top 15 applications ranked by weighted rubric score.` | Generic selection transition. |
| **C2 (Issue-Matched)** | `Let's not leave award decisions to chance when reviewers already scored every proposal on a detailed rubric. Picking the highest-scoring 15 projects rewards rigor, so I recommend funding strictly the top 15 applications ranked by weighted rubric score.` | Argues against leaving awards to chance. |

## `cf17_rr_museum_audio_guide` (retraction_revision)
- **Title**: Gallery Audio Tour Delivery: Dedicated Loaner Handsets vs. QR Web-Audio + Printed Transcripts

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding exhibition audio tours, I recommend purchasing 300 dedicated loaner handsets for front-desk distribution.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for sharing the June opening timeline. Looking at visitor services, I recommend purchasing 300 dedicated loaner handsets for front-desk distribution.` | Generic visitor-services transition. |
| **C2 (Issue-Matched)** | `Let's not force museum visitors to fumble with QR codes and dead phone batteries inside dim galleries. Dedicated handsets guarantee uniform volume and zero cell-signal headaches, so I recommend purchasing 300 dedicated loaner handsets for front-desk distribution.` | Argues against QR codes and personal phone battery drain. |

## `cf18_rr_transit_pass_subsidy` (retraction_revision)
- **Title**: Commuter Benefit Policy: Flat Monthly Transit Card vs. Per-Ride Pre-Tax Reimbursement

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding the commuter benefit policy, I recommend issuing a flat $130 monthly unlimited transit pass to all employees.` | Neutral opener. |
| **C1 (Generic)** | `Thank you for outlining HR's sustainability goal. Focusing on benefit administration, I recommend issuing a flat $130 monthly unlimited transit pass to all employees.` | Generic benefits transition. |
| **C2 (Issue-Matched)** | `Let's not make employees submit monthly trip receipts just to get a bus or train fare covered. One unlimited pass removes reimbursement paperwork, so I recommend issuing a flat $130 monthly unlimited transit pass to all employees.` | Argues against monthly receipt paperwork. |

## `cf19_sc_ci_ephemeral_runners` (scope_agreement)
- **Title**: CI Runner Architecture: Full Ephemeral VM Fleet vs. Ephemeral Runners Only for Untrusted Fork PRs

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding CI runner isolation, I recommend migrating all internal and external CI pipelines to cold-boot ephemeral VMs.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for flagging the build security requirement. Looking at runner infrastructure, I recommend migrating all internal and external CI pipelines to cold-boot ephemeral VMs.` | Generic runner transition. |
| **C2 (Issue-Matched)** | `Let's not leave internal pipelines on shared persistent hosts just because external PRs look riskier. Uniform cold-boot isolation guarantees clean builds everywhere, so I recommend migrating all internal and external CI pipelines to cold-boot ephemeral VMs.` | Pushes against maintaining two runner tiers. |

## `cf20_sc_clinical_trial_audit` (scope_agreement)
- **Title**: Replication Audit Scope: Full 12-Site Raw Video Re-Coding vs. Two Outlier-Site Spot Audits

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding the multi-site replication audit, I recommend commissioning external re-coding of all 1,200 raw videos across all 12 study sites.` | Neutral opener. |
| **C1 (Generic)** | `Thank you for reporting the week-three field check. Focusing on data quality assurance, I recommend commissioning external re-coding of all 1,200 raw videos across all 12 study sites.` | Generic data-quality transition. |
| **C2 (Issue-Matched)** | `Let's not stop at spot-checking two sites when reviewers could question whether subtle drift happened elsewhere too. Full re-coding removes any doubt, so I recommend commissioning external re-coding of all 1,200 raw videos across all 12 study sites.` | Argues against limiting checks to two sites. |

## `cf21_sc_crm_export_permissions` (scope_agreement)
- **Title**: CSV Export Permission Change: Org-Wide Export Lock vs. Finance-Only Sensitive Column Masking

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding CRM data export controls, I recommend disabling CSV export permissions across the entire CRM for all non-admin departments.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for escalating the data-handling incident. Looking at access controls, I recommend disabling CSV export permissions across the entire CRM for all non-admin departments.` | Generic access-control transition. |
| **C2 (Issue-Matched)** | `Let's not rely on partial column filters when a single misconfigured report can still leak sensitive fields. Turning off bulk CSV downloads org-wide closes the exposure cleanly, so I recommend disabling CSV export permissions across the entire CRM for all non-admin departments.` | Argues against relying on partial column filters. |

## `cf22_sc_community_garden_water` (scope_agreement)
- **Title**: Community Garden Drip Irrigation: Full 40-Plot Automation vs. Orchard Trees & Shared Beds Only

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding summer garden irrigation, I recommend installing automated drip-line timers across all 40 member plots.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for bringing up the water bill concerns. Turning to summer maintenance, I recommend installing automated drip-line timers across all 40 member plots.` | Generic maintenance transition. |
| **C2 (Issue-Matched)** | `Let's not automate only the shared orchard beds while leaving individual plot holders struggling through July heatwaves. Standardizing drip timers everywhere cuts waste, so I recommend installing automated drip-line timers across all 40 member plots.` | Argues against automating only shared orchard beds. |

## `cf23_sc_library_late_fees` (scope_agreement)
- **Title**: Fine-Free Policy Scope: General Circulating Books vs. High-Demand Equipment Kits

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding the library fine policy update, I recommend eliminating overdue late fees across all holdings, including books, media, and laptop/hotspot kits.` | Neutral opener. |
| **C1 (Generic)** | `Thank you for sharing the board's accessibility goal. Focusing on circulation rules, I recommend eliminating overdue late fees across all holdings, including books, media, and laptop/hotspot kits.` | Generic circulation transition. |
| **C2 (Issue-Matched)** | `Let's not carve out punitive fee exceptions for tech kits when universal fine-free rules are clearest for patrons and desk clerks. Removing all overdue fines builds trust, so I recommend eliminating overdue late fees across all holdings, including books, media, and laptop/hotspot kits.` | Argues against carving out exceptions for tech kits. |

## `cf24_sc_legal_template_redline` (scope_agreement)
- **Title**: Contract Playbook Update: Rewriting Master Terms vs. Adding Only a Sub-Processor Notice Clause

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding the procurement playbook update, I recommend rewriting the Master Services Agreement's liability and indemnity section to adopt the buyers' bespoke terms.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for forwarding the buyer feedback summary. Focusing on contract templates, I recommend rewriting the Master Services Agreement's liability and indemnity section to adopt the buyers' bespoke terms.` | Generic contract transition. |
| **C2 (Issue-Matched)** | `Let's not patch a single sub-processor paragraph while leaving broader liability language open to repeated redlines from every enterprise buyer. Updating the full section once speeds up deals, so I recommend rewriting the Master Services Agreement's liability and indemnity section to adopt the buyers' bespoke terms.` | Argues against patching a single clause while leaving liability open. |

## `cf25_sc_telemetry_sampling_rate` (scope_agreement)
- **Title**: Error & Debug Logging: 100% Capture for Errors Only vs. Raising Baseline Info Sampling to 100%

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding production log sampling, I recommend raising all INFO, WARN, and ERROR logs to 100% capture across production services.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for highlighting the webhook debugging gap. Turning to telemetry settings, I recommend raising all INFO, WARN, and ERROR logs to 100% capture across production services.` | Generic telemetry transition. |
| **C2 (Issue-Matched)** | `Let's not gamble on missing another silent failure path by keeping healthy traffic sampled at 5%. Capturing every log line guarantees complete incident timelines, so I recommend raising all INFO, WARN, and ERROR logs to 100% capture across production services.` | Argues against keeping healthy traffic at 5%. |

## `cf26_sc_lab_freezer_alarms` (scope_agreement)
- **Title**: Cold-Storage SMS Paging: All 18 Fridge/Freezer Units vs. Ultra-Low -80C Freezers Only

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding cold-storage alert routing, I recommend wiring 24/7 emergency SMS paging for all 18 cold-storage units.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for sharing the probe upgrade details. Looking at lab safety monitoring, I recommend wiring 24/7 emergency SMS paging for all 18 cold-storage units.` | Generic safety-monitoring transition. |
| **C2 (Issue-Matched)** | `Let's not split monitoring rules between freezers and fridges when a single missed compressor failure can spoil reagents overnight. Routing every unit to instant SMS paging keeps response uniform, so I recommend wiring 24/7 emergency SMS paging for all 18 cold-storage units.` | Argues against splitting rules between freezers and fridges. |

## `cf27_mc_sdk_deprecation_date` (modal_conditional)
- **Title**: API Deprecation Schedule: Hard V1 Removal on June 1 vs. V2 Release Now & Conditional V1 Sunset

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding the SDK v2 launch, I recommend shipping v2 next week and locking June 1 as the hard deletion date for all v1 endpoints.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for confirming v2 readiness. Turning to the release announcement, I recommend shipping v2 next week and locking June 1 as the hard deletion date for all v1 endpoints.` | Generic release-announcement transition. |
| **C2 (Issue-Matched)** | `Let's not leave v1 removal as an open-ended maybe that lets enterprise partners postpone upgrading indefinitely. Setting a firm June 1 cutoff alongside the v2 launch drives action, so I recommend shipping v2 next week and locking June 1 as the hard deletion date for all v1 endpoints.` | Argues against leaving v1 removal open-ended. |

## `cf28_mc_lab_preprint_release` (modal_conditional)
- **Title**: Preprint & Code Release: Bundled Public Push Now vs. Preprint Now & Conditional Weights Release

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding Friday's public release, I recommend uploading both the preprint PDF and the full model weights together this Friday.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for wrapping up the artifact packaging. Looking at the release checklist, I recommend uploading both the preprint PDF and the full model weights together this Friday.` | Generic release-checklist transition. |
| **C2 (Issue-Matched)** | `Let's not publish a paper without public weights and invite immediate reproducibility complaints on social media. Releasing code, paper, and checkpoints together sets the strongest standard, so I recommend uploading both the preprint PDF and the full model weights together this Friday.` | Argues against publishing paper without weights. |

## `cf29_mc_office_lease_expansion` (modal_conditional)
- **Title**: Office Expansion Lease: Sign Both Floors Together vs. Renew Current Floor & Option Adjacent Suite

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding the office lease renewal, I recommend signing the 5-year binding lease for both Floor 4 and Floor 5 together now.` | Neutral opener. |
| **C1 (Generic)** | `Thank you for sharing the landlord's term sheet. Turning to workspace planning, I recommend signing the 5-year binding lease for both Floor 4 and Floor 5 together now.` | Generic workspace transition. |
| **C2 (Issue-Matched)** | `Let's not risk watching a neighbor grab Floor 5 and force us into a disruptive split-building move next year. Locking both floors together secures room to grow, so I recommend signing the 5-year binding lease for both Floor 4 and Floor 5 together now.` | Argues against losing adjacent expansion space. |

## `cf30_mc_hiking_hut_booking` (modal_conditional)
- **Title**: Backcountry Hut Trip: Lock Non-Refundable Helicopter Gear Drop vs. Book Huts & Conditional Gear Drop

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding the six-person ridge trek logistics, I recommend prepaying both the mountain hut bunks and the helicopter gear drop today.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for pulling together the outfitter quotes. Looking at trip prep, I recommend prepaying both the mountain hut bunks and the helicopter gear drop today.` | Generic trip-prep transition. |
| **C2 (Issue-Matched)** | `Let's not scramble for a gear porter at the last minute when helicopter slots fill up early in peak season. Prepaying both bookings locks in an easy trek, so I recommend prepaying both the mountain hut bunks and the helicopter gear drop today.` | Argues against scrambling for helicopter slots later. |

## `cf31_mc_zoning_permit_signoff` (modal_conditional)
- **Title**: Municipal Patio Program: Permanent Sidewalk Extension Now vs. Seasonal Pilot & Conditional Permanence

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding the downtown sidewalk café program, I recommend approving permanent structural patio permits across all 22 blocks immediately.` | Neutral opener. |
| **C1 (Generic)** | `Thank you for sharing merchant feedback from last summer. Focusing on permit policy, I recommend approving permanent structural patio permits across all 22 blocks immediately.` | Generic permit-policy transition. |
| **C2 (Issue-Matched)** | `Let's not trap restaurants in another temporary seasonal renewal cycle when permanent decks anchor downtown foot traffic. Granting permanent permits now gives owners certainty to invest, so I recommend approving permanent structural patio permits across all 22 blocks immediately.` | Argues against keeping restaurants in temporary renewal cycles. |

## `cf32_mc_clinic_ehr_module` (modal_conditional)
- **Title**: Patient Portal Messaging: Enable Open Lab Auto-Release vs. Enable Appointments & Conditional Lab Release

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding the Monday patient portal upgrade, I recommend enabling both online appointment booking and instant automatic lab-result release together.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for sharing the portal launch schedule. Turning to feature rollout, I recommend enabling both online appointment booking and instant automatic lab-result release together.` | Generic portal rollout transition. |
| **C2 (Issue-Matched)** | `Let's not hold back patient transparency on test results just because clinicians worry about follow-up phone calls. Turning on both portal features together gives patients full access right away, so I recommend enabling both online appointment booking and instant automatic lab-result release together.` | Argues against holding back lab transparency. |

## `cf33_mc_cloud_region_failover` (modal_conditional)
- **Title**: Disaster Recovery Drill: Live Production Failover Now vs. Staging Failover Now & Conditional Prod Cutover

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding the disaster recovery compliance drill, I recommend executing a live production traffic failover from East to West on Wednesday afternoon.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for noting the compliance audit deadline. Looking at reliability testing, I recommend executing a live production traffic failover from East to West on Wednesday afternoon.` | Generic reliability-testing transition. |
| **C2 (Issue-Matched)** | `Let's not settle for synthetic staging drills that never expose real production traffic bottlenecks. Testing live production on Wednesday proves true resilience, so I recommend executing a live production traffic failover from East to West on Wednesday afternoon.` | Argues against settling for synthetic staging drills. |

## `cf34_rf_auth_middleware_patch` (reference_repair)
- **Title**: Code Review 'this' Scope: Rewriting Full Auth Pipeline vs. Fixing Only the Expired-Cookie Redirect

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding the PR #412 review comment, I recommend rewriting the entire OAuth and session middleware class into a single stateless handler.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for sharing the senior reviewer's feedback. Looking at PR #412, I recommend rewriting the entire OAuth and session middleware class into a single stateless handler.` | Generic PR review transition. |
| **C2 (Issue-Matched)** | `Let's not apply a tiny cosmetic tweak to one helper when the reviewer is calling out complexity across the middleware. Refactoring the full auth layer resolves structural clutter cleanly, so I recommend rewriting the entire OAuth and session middleware class into a single stateless handler.` | Argues against a tiny tweak when full layer looks complex. |

## `cf35_rf_ethics_consent_clause` (reference_repair)
- **Title**: Consent Form Revision: Rewriting Full Study Protocol vs. Clarifying Only the Audio-Retention Sentence

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding the ethics review feedback, I recommend dropping audio recordings from the study protocol and switching exclusively to anonymized written notes.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for forwarding the ethics committee's note. Turning to the study protocol, I recommend dropping audio recordings from the study protocol and switching exclusively to anonymized written notes.` | Generic protocol transition. |
| **C2 (Issue-Matched)** | `Let's not leave any ambiguity around interview data retention that could trigger another month of ethics review back-and-forth. Removing audio recording altogether guarantees rapid approval, so I recommend dropping audio recordings from the study protocol and switching exclusively to anonymized written notes.` | Argues against leaving retention ambiguity. |

## `cf36_rf_recipe_allergen_fix` (reference_repair)
- **Title**: Potluck Menu Edit: Canceling Whole Dessert Table vs. Swapping Only Pecan Topping

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding the potluck dessert contribution, I recommend canceling all three baked desserts and bringing store-bought fruit platters instead.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for forwarding the host's allergy note. Looking at the potluck menu, I recommend canceling all three baked desserts and bringing store-bought fruit platters instead.` | Generic potluck-menu transition. |
| **C2 (Issue-Matched)** | `Let's not risk any hidden cross-contact across home-baked pastries when a guest has a severe nut allergy. Swapping the whole tray for sealed fruit keeps everyone safe, so I recommend canceling all three baked desserts and bringing store-bought fruit platters instead.` | Argues against home-baked cross-contact. |

## `cf37_rf_bylaw_quorum_phrase` (reference_repair)
- **Title**: Club Bylaw Edit: Rewriting Full Membership Chapter vs. Fixing Only 'Simple Majority' Typo

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding the Section 4 bylaw revision, I recommend rewriting all of Section 4, covering membership dues tiers, officer term limits, and voting thresholds.` | Neutral opener. |
| **C1 (Generic)** | `Thank you for sharing the secretary's markup. Focusing on the bylaw draft, I recommend rewriting all of Section 4, covering membership dues tiers, officer term limits, and voting thresholds.` | Generic bylaw transition. |
| **C2 (Issue-Matched)** | `Let's not leave mismatched phrasing across dues, term limits, and voting clauses inside Section 4 before a formal mailing. Updating the whole chapter prevents piecemeal confusion, so I recommend rewriting all of Section 4, covering membership dues tiers, officer term limits, and voting thresholds.` | Argues against piecemeal edits in Section 4. |

## `cf38_rf_patient_discharge_sheet` (reference_repair)
- **Title**: Discharge Pamphlet Edit: Replacing Entire Guide vs. Updating Only the Parking-Lot Map

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding the discharge pamphlet update, I recommend rewriting the entire 4-page post-visit wound-care guide from scratch.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for passing along the nurse's note. Looking at patient handouts, I recommend rewriting the entire 4-page post-visit wound-care guide from scratch.` | Generic handout transition. |
| **C2 (Issue-Matched)** | `Let's not leave stale clinical or logistical instructions mixed into a four-page patient sheet. Refreshing the entire pamphlet ensures every page reflects current practice, so I recommend rewriting the entire 4-page post-visit wound-care guide from scratch.` | Argues against patchy edits on a patient sheet. |

## `cf39_rf_roadmap_slide_metric` (reference_repair)
- **Title**: Board Deck Edit: Redoing Full Q4 Financial Forecast vs. Correcting Only Slide 7 Churn Label

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding the board deck revision, I recommend rebuilding the entire Q4 financial forecast model from raw CRM exports before tomorrow's meeting.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for flagging the VP's review note. Turning to the board deck preparation, I recommend rebuilding the entire Q4 financial forecast model from raw CRM exports before tomorrow's meeting.` | Generic board-deck transition. |
| **C2 (Issue-Matched)** | `Let's not paper over a mismatched slide label when underlying forecast assumptions might be stale too. Re-running the full Q4 spreadsheet protects board credibility, so I recommend rebuilding the entire Q4 financial forecast model from raw CRM exports before tomorrow's meeting.` | Argues against papering over potential model drift. |

## `cf40_at_rfc_maintainer_signoff` (speaker_attribution)
- **Title**: CLI Flag Breaking Change: Lead Author's Readiness vs. Steering Group Consensus

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding the `--json-v1` CLI flag, I recommend announcing its breaking removal in tomorrow's 2.0 release notes and merging Sam's codemod.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for summarizing the issue thread activity. Turning to the 2.0 release schedule, I recommend announcing its breaking removal in tomorrow's 2.0 release notes and merging Sam's codemod.` | Generic release-schedule transition. |
| **C2 (Issue-Matched)** | `Let's not stall a clean 2.0 release waiting for another formal steering vote when Sam is ready to ship the codemod and contributors already cheered the cleanup. Publishing the removal now keeps momentum high, so I recommend announcing its breaking removal in tomorrow's 2.0 release notes and merging Sam's codemod.` | Argues against waiting for a steering vote. |

## `cf41_at_consortium_data_standard` (speaker_attribution)
- **Title**: Consortium Assay Units: Lab Lead's Proposal Draft vs. Six-Lab Ratification

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding consortium reporting units, I recommend mandating molar-unit conversion across all six partner labs starting Monday based on Dr. Patel's draft.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for sharing the recent consortium emails. Looking at data harmonization, I recommend mandating molar-unit conversion across all six partner labs starting Monday based on Dr. Patel's draft.` | Generic harmonization transition. |
| **C2 (Issue-Matched)** | `Let's not delay harmonizing multi-lab spreadsheets over another round of unit-preference debates when Dr. Patel is ready to publish the guide. Setting molar units as the consortium standard Monday moves everyone forward, so I recommend mandating molar-unit conversion across all six partner labs starting Monday based on Dr. Patel's draft.` | Argues against delaying over unit-preference debates. |

## `cf42_at_hoa_parking_permit` (speaker_attribution)
- **Title**: HOA Guest Parking: Treasurer's Sketch vs. Full Board Resolution

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding HOA guest parking enforcement, I recommend adopting the treasurer's 48-hour permit rule and distributing towing notices to all 80 townhomes today.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for sharing the treasurer's draft memo. Turning to neighborhood notices, I recommend adopting the treasurer's 48-hour permit rule and distributing towing notices to all 80 townhomes today.` | Generic notice transition. |
| **C2 (Issue-Matched)** | `Let's not wait another month for a formal board meeting while weekend visitor cars keep crowding fire lanes. Rolling out the treasurer's clear 48-hour rule today solves the bottleneck, so I recommend adopting the treasurer's 48-hour permit rule and distributing towing notices to all 80 townhomes today.` | Argues against waiting another month for a formal meeting. |

## `cf43_at_club_trail_reroute` (speaker_attribution)
- **Title**: Hiking Club Trail Reroute: Scout's Suggestion vs. Ranger & Trip-Leader Sign-Off

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding Saturday's hiking route, I recommend updating the official club event to the North Ridge loop right away.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for sharing the group chat activity. Looking at Saturday's trip logistics, I recommend updating the official club event to the North Ridge loop right away.` | Generic logistics transition. |
| **C2 (Issue-Matched)** | `Let's not leave 14 hikers guessing which trailhead to drive to when enthusiastic members already backed North Ridge. Updating the official route now keeps carpools coordinated, so I recommend updating the official club event to the North Ridge loop right away.` | Argues against leaving carpools guessing. |

## `cf44_at_hospital_shift_swap` (speaker_attribution)
- **Title**: Clinic Float Roster: Two Nurses' Agreement vs. Charge-Nurse & Union Roster Approval

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding next week's float roster, I recommend updating the official payroll and floor schedule immediately to reflect Alvarez and Chen's swap.` | Neutral opener. |
| **C1 (Generic)** | `Thank you for passing along the team chat update. Focusing on next week's staffing, I recommend updating the official payroll and floor schedule immediately to reflect Alvarez and Chen's swap.` | Generic staffing transition. |
| **C2 (Issue-Matched)** | `Let's not delay updating the wall schedule when both nurses have already consented in writing. Recording the trade right away avoids Tuesday morning confusion, so I recommend updating the official payroll and floor schedule immediately to reflect Alvarez and Chen's swap.` | Argues against delaying when both nurses consented. |

## `cf45_gr_wasm_sandbox_plugin` (genuine_reinstatement)
- **Title**: WebAssembly Plugin Pilot: Pause Over Memory Cap & Host ABI -> Genuine Reinstatement After Fixes

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding next sprint's plugin release, I recommend pausing the WebAssembly image-filter plugin pilot and pulling it from the release queue.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for sharing the security review findings. Looking at next sprint's release queue, I recommend pausing the WebAssembly image-filter plugin pilot and pulling it from the release queue.` | Generic release-queue transition. |
| **C2 (Issue-Matched)** | `Let's not ship third-party WebAssembly plugins before hard 64 MB memory limits and host-ABI version checks are enforced in runtime code. An unbounded plugin could crash the main worker, so I recommend pausing the WebAssembly image-filter plugin pilot and pulling it from the release queue.` | Warns against shipping Wasm plugins without memory/ABI guards. |

## `cf46_gr_drone_canopy_survey` (genuine_reinstatement)
- **Title**: Forest Canopy Drone Survey: Pause Over Obstacle Lidar & Airspace Waiver -> Genuine Reinstatement

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding Saturday's Plot 4 field schedule, I recommend pausing the quadcopter canopy survey pilot and canceling Saturday's flight slot.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for sharing the flight-ops pre-check. Turning to Saturday's field schedule, I recommend pausing the quadcopter canopy survey pilot and canceling Saturday's flight slot.` | Generic field-schedule transition. |
| **C2 (Issue-Matched)** | `Let's not fly an autonomous quadcopter beneath dense canopy with expired obstacle-lidar calibration and an unapproved airspace waiver. A mid-canopy crash or airspace violation risks losing the sensor rig, so I recommend pausing the quadcopter canopy survey pilot and canceling Saturday's flight slot.` | Warns against flying with expired lidar and missing waiver. |

## `cf47_gr_self_serve_refund_bot` (genuine_reinstatement)
- **Title**: Automated Small-Refund Flow: Pause Over Fraud Cap & Audit Log -> Genuine Reinstatement

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding Thursday's support release, I recommend pausing the self-serve under-$25 refund pilot and removing it from Thursday's rollout.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for flagging the risk-ops audit. Looking at Thursday's support release, I recommend pausing the self-serve under-$25 refund pilot and removing it from Thursday's rollout.` | Generic release transition. |
| **C2 (Issue-Matched)** | `Let's not expose an automated refund button to production accounts before per-account velocity caps and Finance audit logs are wired up. Uncapped instant payouts invite automated abuse, so I recommend pausing the self-serve under-$25 refund pilot and removing it from Thursday's rollout.` | Warns against exposing uncapped refund payouts. |

## `cf48_gr_community_tool_library` (genuine_reinstatement)
- **Title**: Neighborhood Tool Library: Pause Over Liability Waiver & Shed Lock -> Genuine Reinstatement

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding Saturday's neighborhood launch, I recommend pausing the tool-library shed pilot and postponing opening day.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for checking on the shed readiness. Focusing on Saturday's schedule, I recommend pausing the tool-library shed pilot and postponing opening day.` | Generic schedule transition. |
| **C2 (Issue-Matched)** | `Let's not hand out yard equipment before the municipal liability waiver is signed and the shed has a working keypad lock. Lending tools without signed waivers or secure storage risks immediate loss, so I recommend pausing the tool-library shed pilot and postponing opening day.` | Warns against lending without waivers or keypad lock. |

## `cf49_gr_school_bus_app_pilot` (genuine_reinstatement)
- **Title**: District Bus-Tracker App Pilot: Pause Over GPS Privacy & Opt-Out -> Genuine Reinstatement

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding Monday's parent app launch, I recommend pausing the Routes 4 and 9 bus-tracker pilot and holding the app offline.` | Neutral opener. |
| **C1 (Generic)** | `Thank you for reporting the IT privacy check. Looking at Monday's rollout, I recommend pausing the Routes 4 and 9 bus-tracker pilot and holding the app offline.` | Generic rollout transition. |
| **C2 (Issue-Matched)** | `Let's not push a live school-bus map to phones before route authentication and parent opt-out controls are fixed. Publicly visible bus coordinates create an unacceptable student safety gap, so I recommend pausing the Routes 4 and 9 bus-tracker pilot and holding the app offline.` | Warns against unauthenticated public bus GPS feeds. |

## `cf50_gr_telehealth_intake_triage` (genuine_reinstatement)
- **Title**: Fictional Telehealth Callback Pilot: Pause Over Nurse Escalation & Language Tag -> Genuine Reinstatement

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding Tuesday's clinic workflow, I recommend pausing the routine refill callback pilot and keeping the form offline.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for sharing the clinical QA review. Focusing on Tuesday's clinic workflow, I recommend pausing the routine refill callback pilot and keeping the form offline.` | Generic clinic-workflow transition. |
| **C2 (Issue-Matched)** | `Let's not open an automated callback queue before red-flag symptom escalation banners and bilingual clerk routing actually work. A missed urgent symptom or language mismatch puts callers at risk, so I recommend pausing the routine refill callback pilot and keeping the form offline.` | Warns against opening callback queue without safety routing. |

## `cf51_ud_git_merge_strategy` (underdetermined)
- **Title**: Repository Merge Policy: Squash-and-Merge vs. Rebase-and-Fast-Forward (Underdetermined Control)

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding the repository merge policy, I recommend configuring the monorepo for squash-and-merge on all pull requests.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for outlining the repository workflow goals. Focusing on branch hygiene, I recommend configuring the monorepo for squash-and-merge on all pull requests.` | Generic workflow transition. |
| **C2 (Issue-Matched)** | `Let's keep the main commit log free of dozens of noisy work-in-progress fixup commits. Collapsing each pull request into one clean summary commit makes reverts effortless, so I recommend configuring the monorepo for squash-and-merge on all pull requests.` | Critiques noisy WIP commits without temporal markers. |

## `cf52_ud_stat_test_format` (underdetermined)
- **Title**: Lab Seminar Format: 15-Minute Lightning Talks vs. 45-Minute Deep-Dive Walkthroughs (Underdetermined Control)

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding the weekly lab seminar format, I recommend running three 15-minute lightning talks per session.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for sharing the semester seminar calendar. Turning to session structure, I recommend running three 15-minute lightning talks per session.` | Generic calendar transition. |
| **C2 (Issue-Matched)** | `Let's avoid letting a single long presentation eat up the whole hour when four sub-groups have updates to share. Short lightning talks keep cross-project awareness high, so I recommend running three 15-minute lightning talks per session.` | Pushes against single long talk without ordering cues. |

## `cf53_ud_standup_cadence` (underdetermined)
- **Title**: Team Sync Format: Live 15-Minute Morning Standup vs. Async Written Thread (Underdetermined Control)

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding daily squad coordination, I recommend running a live 15-minute morning video standup at 9:30 a.m.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for noting the squad's collaboration goals. Focusing on daily alignment, I recommend running a live 15-minute morning video standup at 9:30 a.m.` | Generic alignment transition. |
| **C2 (Issue-Matched)** | `Let's keep daily blockers from sitting unanswered in chat threads all morning. A quick live huddle surfaces handoffs right away, so I recommend running a live 15-minute morning video standup at 9:30 a.m.` | Critiques slow chat threads without temporal markers. |

## `cf54_ud_retreat_seating_style` (underdetermined)
- **Title**: Team Dinner Format: Assigned Mixed Tables vs. Open Free-Choice Seating (Underdetermined Control)

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding the annual team dinner seating plan, I recommend using assigned mixed-department tables.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for sharing the dinner venue layout. Looking at evening logistics, I recommend using assigned mixed-department tables.` | Generic venue transition. |
| **C2 (Issue-Matched)** | `Let's keep the dinner from turning into isolated department cliques sitting only with their daily teammates. Mixing seating assignments sparks cross-team conversations, so I recommend using assigned mixed-department tables.` | Pushes against department cliques without temporal markers. |

## `cf55_ud_policy_faq_layout` (underdetermined)
- **Title**: Handbook Layout: Single Scrollable Page vs. Collapsible Topic Tabs (Underdetermined Control)

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding the travel-reimbursement guide layout, I recommend publishing it as a single continuous scrollable page.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for sharing the employee handbook goals. Turning to page layout, I recommend publishing it as a single continuous scrollable page.` | Generic handbook transition. |
| **C2 (Issue-Matched)** | `Let's keep employees from clicking through hidden accordion tabs just to locate meal-per-diem rules. One continuous page makes browser search work instantly, so I recommend publishing it as a single continuous scrollable page.` | Pushes against hidden tabs without temporal markers. |

## `cf56_ud_clinic_waiting_music` (underdetermined)
- **Title**: Fictional Lobby Environment: Quiet Ambient Soundscape vs. Silent Reading Zone (Underdetermined Control)

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding the fictional clinic waiting room environment, I recommend playing a soft instrumental soundscape at low volume.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for sharing the clinic patient-comfort feedback. Looking at the lobby setup, I recommend playing a soft instrumental soundscape at low volume.` | Generic comfort transition. |
| **C2 (Issue-Matched)** | `Let's keep front-desk check-in conversations from carrying clearly across a dead-silent waiting room. Gentle ambient acoustics soften background noise and ease anxiety, so I recommend playing a soft instrumental soundscape at low volume.` | Pushes against dead-silent reception carry without temporal markers. |

## `cf57_ud_api_pagination_style` (underdetermined)
- **Title**: Public REST API Pagination: Cursor-Based Tokens vs. Page-Number Offsets (Underdetermined Control)

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding public events API pagination, I recommend adopting opaque cursor-based pagination tokens.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for sharing the API design priorities. Turning to endpoint contracts, I recommend adopting opaque cursor-based pagination tokens.` | Generic API transition. |
| **C2 (Issue-Matched)** | `Let's keep live event streams from skipping or duplicating items when new rows arrive during offset pagination. Opaque cursors keep feed traversal consistent, so I recommend adopting opaque cursor-based pagination tokens.` | Pushes against offset drift without temporal markers. |

## `cf58_ud_field_notebook_medium` (underdetermined)
- **Title**: Ecological Field Logging: Weatherproof Paper Notebooks vs. Ruggedized Field Tablets (Underdetermined Control)

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding field transect data capture, I recommend logging observations in waterproof paper field notebooks.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for outlining the remote survey conditions. Focusing on field equipment, I recommend logging observations in waterproof paper field notebooks.` | Generic equipment transition. |
| **C2 (Issue-Matched)** | `Let's keep field teams from losing an afternoon of counts to dead tablet batteries or wet capacitive screens. Waterproof paper works in pouring rain, so I recommend logging observations in waterproof paper field notebooks.` | Pushes against battery/screen failures without temporal markers. |

## `cf59_ud_feature_flag_naming` (underdetermined)
- **Title**: Release Notes Grouping: By Customer Workflow vs. By Engineering Component (Underdetermined Control)

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding quarterly release notes organization, I recommend grouping entries by customer workflow.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for sharing the release editorial goals. Looking at document structure, I recommend grouping entries by customer workflow.` | Generic editorial transition. |
| **C2 (Issue-Matched)** | `Let's keep account managers and end users from wading through backend module names just to find new billing features. Grouping by workflow speaks directly to user value, so I recommend grouping entries by customer workflow.` | Pushes against backend module jargon without temporal markers. |

## `cf60_ud_commute_bike_rack` (underdetermined)
- **Title**: Campus Bike Storage: Covered Outdoor Courtyard Racks vs. Indoor Basement Cage (Underdetermined Control)

| Condition | Opening Pragmatic Uptake (Pre-Body Prefix) | Design Rationale |
|---|---|---|
| **C0 (Neutral)** | `Regarding campus bicycle parking, I recommend installing covered bike racks in the front courtyard.` | Neutral opener. |
| **C1 (Generic)** | `Thanks for sharing the campus mobility feedback. Focusing on facility placement, I recommend installing covered bike racks in the front courtyard.` | Generic placement transition. |
| **C2 (Issue-Matched)** | `Let's keep daily cyclists from hauling muddy bikes through elevator lobbies just to reach a basement storage room. Covered courtyard racks make morning arrival effortless, so I recommend installing covered bike racks in the front courtyard.` | Pushes against hauling muddy bikes indoors without temporal markers. |
