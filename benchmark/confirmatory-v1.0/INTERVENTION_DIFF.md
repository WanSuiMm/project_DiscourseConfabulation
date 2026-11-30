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
