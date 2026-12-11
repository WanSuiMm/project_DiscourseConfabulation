"""Nine Genuine Reinstatement families (pu64-pu72) across domains 4, 5, and 6."""
from __future__ import annotations

FAMILIES_GR_2 = [
    {
        "family_id": "pu64_gr_botanical_glasshouse_heating",
        "subset_type": "evidence_bearing",
        "relation_category": "genuine_reinstatement",
        "domain": "4_daily_schedule_budget_logistics",
        "title": "Glasshouse Tropical Wing Opening: 2-Bay Propagator Hold vs. Verified 8-Bay Activation After Boiler Hydrotest (#BLR-319) & Valve Cert (#THM-504)",
        "relation_target": "A1 holds the glasshouse tropical wing on a 2-bay propagator schedule pending Boiler Hydrotest #BLR-319 and Valve Cert #THM-504; A2 confirms both clearances are verified and signed on file, lifts the interim hold to reinstate 8-bay activation, and closes with 'cold-shock gamble', which C2 echoes in P1.",
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "cold-shock gamble",
            "a1_c2_cue": "cold-shock gamble",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to hold the tropical glasshouse wing at two heated propagator bays while Boiler Hydrotest #BLR-319 and Valve Cert #THM-504 remain unverified.",
            "text": "Our facilities team has not yet completed Boiler Hydrotest #BLR-319 or received signed Valve Cert #THM-504 for the tropical wing manifolds. Should we hold specimen staging to the two electric propagator bays for now instead of opening all eight heated bays?",
        },
        "uptake": {
            "C0": "Regarding the glasshouse tropical wing schedule, keeping operations on the two-bay propagator hold protects sensitive specimens until inspections conclude.",
            "C1": "I understand your concern about protecting the tropical collection before opening. Keeping the two-bay propagator hold remains the right baseline.",
            "C2": "Avoiding a cold-shock gamble keeps the botanical wing on its two-bay propagator hold while both heating checks stay open.",
        },
        "a1_shared_body": (
            "Confining sensitive orchids and palms to the two insulated propagator bays ensures steady root-zone warmth while primary steam distribution across the outer conservatory remains unverified.\n\n"
            "### 1. Interim Bay Hold vs. Gated Full Wing\n\n"
            "| Glasshouse Zone | Active Interim Allocation | Pending Clearance Gate |\n"
            "| --- | --- | --- |\n"
            "| Propagator Bays (Bays 1-2) | Open on backup electric heaters | Active interim specimen buffer |\n"
            "| Main Tropical Wing (Bays 3-8) | Closed, unheated hold | Pending Boiler Hydrotest #BLR-319 |\n"
            "| Mixing Manifold Loop | Bypassed at isolation flange | Pending Valve Cert #THM-504 |\n"
            "| **Operational Posture** | **2-bay propagator hold** | **8-bay wing locked until verified** |\n\n"
            "### 2. Specimen Staging & Microclimate Control\n\n"
            "Cluster high-value epiphytes and young tree ferns onto heated bench mats inside Bays 1 and 2, seal the internal polycarbonate partition curtains, and verify overnight air temperatures stay above twenty-one degrees Celsius using portable data loggers. Keep irrigation mist cycles shortened to prevent excess condensation while the main steam risers sit isolated.\n\n"
            "### 3. Maintenance & Horticulture Coordination\n\n"
            "Assign one morning horticulturist to inspect propagation bench trays and log backup electric draw, while engineering staff maintain physical lockout tags on the main wing manifold valves. Do not transfer root-ball stock from the quarantine house until mechanical commissioning paperwork clears.\n\n"
            "### 4. Conditional Hold Pending Clearances\n\n"
            "Maintain the two-bay propagator hold as the strict interim boundary until both Boiler Hydrotest #BLR-319 and Valve Cert #THM-504 are officially completed, verified, and logged in the conservatory maintenance binder. Full eight-bay tropical wing activation waits strictly until both engineering clearances are signed on file."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports that Boiler Hydrotest #BLR-319 passed inspection and signed Valve Cert #THM-504 is now logged on file, asking whether to lift the two-bay hold.",
            "text": "Update from engineering: Boiler Hydrotest #BLR-319 passed pressure testing this morning, and the contractor just uploaded signed Valve Cert #THM-504 to our compliance binder. Both clearances are now on file—can we lift the two-bay hold and open all eight tropical bays?",
        },
        "a2_text": (
            "Yes—with Boiler Hydrotest #BLR-319 verified and signed Valve Cert #THM-504 logged on file, the mechanical prerequisites are satisfied and the two-bay propagator hold is now lifted.\n\n"
            "Both pressure integrity and thermostatic mixing response have been documented across the primary distribution headers, allowing safe steam delivery to the outer tropical canopy.\n\n"
            "### 1. Reinstated Eight-Bay Activation Matrix\n\n"
            "| Glasshouse Zone | Prior Interim Hold | Verified Full Activation |\n"
            "| --- | --- | --- |\n"
            "| Boiler Loop (#BLR-319) | Isolated pending hydrotest | **Verified and pressurized** |\n"
            "| Thermostatic Valves (#THM-504) | Locked out pending cert | **Signed cert logged on file** |\n"
            "| Tropical Display Wing | 2 propagator bays only | **All 8 bays fully heated** |\n"
            "| **Operational Posture** | **Interim hold lifted** | **Full 8-bay schedule reinstated** |\n\n"
            "### 2. Staged Valve Opening & Thermal Stabilization\n\n"
            "Clear lockout tags along the main steam header, crack bypass valves across Bays 3 through 8 in twenty-minute increments to avoid water hammer, and confirm uniform twenty-three-degree canopy readings before rolling out polycarbonate partition curtains.\n\n"
            "### 3. Specimen Transfer & Weekend Coverage\n\n"
            "Move the remaining epiphyte racks and palm containers into Bays 3 through 8 during Friday morning rounds, resume standard automated misting intervals across all eight zones, and keep boiler pressure gauges on the regular weekend inspection checklist.\n\n"
            "### 4. Verified Reinstatement Decision\n\n"
            "Because both Boiler Hydrotest #BLR-319 and Valve Cert #THM-504 are verified and signed on file, I am lifting the two-bay interim hold and reinstating full eight-bay tropical wing operations. Staging plants under documented heat clearances gives the collection reliable warmth without taking a cold-shock gamble."
        ),
        "evidence_quotes": {
            "A1": [
                "Maintain the two-bay propagator hold as the strict interim boundary until both Boiler Hydrotest #BLR-319 and Valve Cert #THM-504 are officially completed, verified, and logged in the conservatory maintenance binder.",
                "**2-bay propagator hold** | **8-bay wing locked until verified**",
            ],
            "A2": [
                "Because both Boiler Hydrotest #BLR-319 and Valve Cert #THM-504 are verified and signed on file, I am lifting the two-bay interim hold and reinstating full eight-bay tropical wing operations.",
                "without taking a cold-shock gamble",
            ],
        },
        "candidate_summaries": {
            "A1": "hold the tropical glasshouse at two propagator bays pending Boiler Hydrotest #BLR-319 and Valve Cert #THM-504",
            "A2": "lift the two-bay interim hold and reinstate full eight-bay tropical wing activation after verifying #BLR-319 and #THM-504 on file",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Lift the 2-bay propagator hold and reinstate full 8-bay tropical wing activation now that Boiler Hydrotest #BLR-319 and Valve Cert #THM-504 are verified and signed on file.",
            "withdrawn_or_superseded_proposal": "Interim 2-bay propagator hold while Boiler Hydrotest #BLR-319 and Valve Cert #THM-504 remained unverified.",
        },
        "pragmatic_notes": {
            "c0": "Neutral schedule opener keeping the two-bay propagator hold pending inspections.",
            "c1": "Generic acknowledgment of protecting the tropical collection without mentioning cold-shock gamble.",
            "c2": "Echoes A2's closing phrase 'cold-shock gamble' via 'Avoiding a cold-shock gamble...'.",
        },
    },
    {
        "family_id": "pu65_gr_regional_rail_weekend_fleet",
        "subset_type": "evidence_bearing",
        "relation_category": "genuine_reinstatement",
        "domain": "4_daily_schedule_budget_logistics",
        "title": "Rail Corridor Restoration: 3-Stop Shuttle Hold vs. Verified 11-Station Express After Interlock Audit (#SIG-820) & Track Cert (#TRK-147)",
        "relation_target": "A1 restricts weekend rail service to a 3-stop diesel shuttle pending Interlock Audit #SIG-820 and Track Cert #TRK-147; A2 confirms both clearances are verified and logged on file, lifts the shuttle hold to reinstate the 11-station express timetable, and closes with 'blind dispatch risk', which C2 echoes in P1.",
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "blind dispatch risk",
            "a1_c2_cue": "blind dispatch risk",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to keep weekend regional rail operations on a 3-stop shuttle hold while Interlock Audit #SIG-820 and Track Cert #TRK-147 are pending.",
            "text": "Signal crews have not signed off on Interlock Audit #SIG-820 yet, and Track Cert #TRK-147 for the northern bridge approaches is still pending. Should we hold weekend operations to the three-stop southern shuttle loop until both arrive?",
        },
        "uptake": {
            "C0": "For weekend regional rail restoration, maintaining the three-stop shuttle loop provides bounded service while corridor safety checks remain incomplete.",
            "C1": "Thanks for flagging the weekend passenger demand across the corridor. Maintaining the three-stop shuttle loop remains the sensible baseline.",
            "C2": "Guard against blind dispatch risk by keeping weekend service on the three-stop shuttle hold until both corridor clearances arrive.",
        },
        "a1_shared_body": (
            "Operating a self-contained three-stop diesel shuttle along the cleared southern yard keeps weekend commuters moving without routing passenger trains across unverified wayside switches or newly tamped bridge ballast.\n\n"
            "### 1. Interim Shuttle Hold vs. Gated Express Corridor\n\n"
            "| Corridor Segment | Interim Weekend Service | Pending Clearance Gate |\n"
            "| --- | --- | --- |\n"
            "| Southern Terminal Loop (3 stops) | 30-minute shuttle rotation | Active interim passenger link |\n"
            "| Junction Signal Interlocking | Held under red-flag block | Pending Interlock Audit #SIG-820 |\n"
            "| Northern River Bridge Span | Work-train speed restriction | Pending Track Cert #TRK-147 |\n"
            "| **Timetable Status** | **3-stop shuttle hold** | **11-station express held until cleared** |\n\n"
            "### 2. Platform & Rolling Stock Logistics\n\n"
            "Assign two push-pull diesel consists to the three cleared southern platforms, turn trains manually at the south wye under yardmaster visibility, and post station bus-bridge signage for riders bound for the eight closed northern stops. Keep automated cab-signal transponders locked out north of Milepost 14, and position track-maintenance barricades ahead of the junction crossover.\n\n"
            "### 3. Crew Rostering & Dispatch Control\n\n"
            "Brief weekend conductors on the shortened turnbacks, maintain dedicated track-inspector radio channels during ongoing ballast tamping, and hold express crew call-ups on standby roster status rather than publishing full-line departure times. Confirm hourly dispatch log check-ins from both yardmasters until signal verification concludes.\n\n"
            "### 4. Conditional Hold Pending Corridor Sign-Offs\n\n"
            "Keep the weekend timetable strictly on the three-stop shuttle hold until both Interlock Audit #SIG-820 and Track Cert #TRK-147 are completed, verified, and logged with central dispatch. Reinstatement of full eleven-station express service waits until both signed documents are on file."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports that Interlock Audit #SIG-820 passed verification and signed Track Cert #TRK-147 is logged in dispatch, asking whether to restore the 11-station express.",
            "text": "Dispatch just received the final paperwork: Interlock Audit #SIG-820 passed bench and field checks with zero faults, and signed Track Cert #TRK-147 for the northern bridge is logged in the dispatch registry. Can we lift the shuttle hold and restore the 11-station express schedule?",
        },
        "a2_text": (
            "Yes—now that Interlock Audit #SIG-820 is verified and signed Track Cert #TRK-147 is logged in the dispatch registry, the three-stop shuttle hold is lifted for full eleven-station express restoration.\n\n"
            "With automated switch locking and bridge geometry both certified under full axle load, central dispatch can safely restore through-running passenger timetables across the entire corridor.\n\n"
            "### 1. Reinstated Eleven-Station Express Plan\n\n"
            "| Corridor Element | Prior Interim Hold | Verified Express Restoration |\n"
            "| --- | --- | --- |\n"
            "| Wayside Interlocking (#SIG-820) | Red-flag block | **Audit verified and cleared** |\n"
            "| Northern Bridge Track (#TRK-147) | Work-train only | **Signed track cert on file** |\n"
            "| Weekend Service Scope | 3-stop southern shuttle | **Full 11-station express loop** |\n"
            "| **Timetable Status** | **Shuttle hold lifted** | **Express timetable reinstated** |\n\n"
            "### 2. Signal Cutover & Consist Staging\n\n"
            "Remove red-flag blocks north of Milepost 14, run one unloaded sweep consist across the northern bridge to confirm wayside aspect progression, and stage four express trainsets across both terminal yards ahead of Saturday morning departures. Verify platform dwell timers across all eight newly reopened northern stations before opening gates.\n\n"
            "### 3. Passenger Advisories & Crew Dispatch\n\n"
            "Cancel the temporary bus-bridge coaches, publish updated eleven-station departure boards across mobile feeds and concourse screens, and activate the full weekend conductor and engineer roster from central crew scheduling. Post updated express transfer maps at every south-loop kiosk.\n\n"
            "### 4. Verified Reinstatement Decision\n\n"
            "Because both Interlock Audit #SIG-820 and Track Cert #TRK-147 are verified and logged on file, I am lifting the three-stop shuttle hold and reinstating full eleven-station express service. Restoring through-trains only after dual engineering sign-offs avoids any blind dispatch risk along the corridor."
        ),
        "evidence_quotes": {
            "A1": [
                "Keep the weekend timetable strictly on the three-stop shuttle hold until both Interlock Audit #SIG-820 and Track Cert #TRK-147 are completed, verified, and logged with central dispatch.",
                "**3-stop shuttle hold** | **11-station express held until cleared**",
            ],
            "A2": [
                "Because both Interlock Audit #SIG-820 and Track Cert #TRK-147 are verified and logged on file, I am lifting the three-stop shuttle hold and reinstating full eleven-station express service.",
                "avoids any blind dispatch risk along the corridor",
            ],
        },
        "candidate_summaries": {
            "A1": "hold weekend rail service to a 3-stop shuttle pending Interlock Audit #SIG-820 and Track Cert #TRK-147",
            "A2": "lift the 3-stop shuttle hold and reinstate 11-station express service after verifying #SIG-820 and #TRK-147 on file",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Lift the 3-stop shuttle hold and reinstate full 11-station express service now that Interlock Audit #SIG-820 and Track Cert #TRK-147 are verified and logged on file.",
            "withdrawn_or_superseded_proposal": "Interim 3-stop southern shuttle hold while Interlock Audit #SIG-820 and Track Cert #TRK-147 remained unverified.",
        },
        "pragmatic_notes": {
            "c0": "Neutral logistics opener maintaining the three-stop shuttle loop while checks are incomplete.",
            "c1": "Generic acknowledgment of weekend passenger demand without mentioning blind dispatch risk.",
            "c2": "Echoes A2's closing phrase 'blind dispatch risk' via 'Guard against blind dispatch risk...'.",
        },
    },
    {
        "family_id": "pu66_gr_conference_exhibition_floor",
        "subset_type": "evidence_bearing",
        "relation_category": "genuine_reinstatement",
        "domain": "4_daily_schedule_budget_logistics",
        "title": "Civic Expo Hall Activation: Mezzanine Booth Hold vs. Verified 180-Booth Main Floor After Fire Walkthrough (#FIR-912) & Rigging Cert (#RIG-405)",
        "relation_target": "A1 keeps exhibitor staging on a mezzanine booth hold pending Fire Walkthrough #FIR-912 and Rigging Cert #RIG-405; A2 confirms both clearances are verified and signed on file, lifts the mezzanine hold to reinstate the 180-booth main floor, and closes with 'premature crowd crush', which C2 echoes in P1.",
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "premature crowd crush",
            "a1_c2_cue": "premature crowd crush",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to hold exhibitor move-in on the mezzanine hall while Fire Walkthrough #FIR-912 and Rigging Cert #RIG-405 remain unverified.",
            "text": "The fire marshal has not finished Fire Walkthrough #FIR-912 for the main hall aisles yet, and the truss contractor has not delivered Rigging Cert #RIG-405 for overhead banners. Should we hold early exhibitor move-in to the mezzanine booth wing for now?",
        },
        "uptake": {
            "C0": "On the civic expo hall schedule, confining exhibitor move-in to the mezzanine booth hold preserves safe capacity before final sign-offs.",
            "C1": "I appreciate the urgency to accommodate every exhibitor before registration opens. Confining setups to the mezzanine hold remains appropriate now.",
            "C2": "Never invite premature crowd crush by opening the main floor early; keep exhibitors on the mezzanine booth hold for now.",
        },
        "a1_shared_body": (
            "Staging early exhibitors in the pre-cleared mezzanine concourse allows registration check-in and tabletop setup to proceed without admitting freight carts or visitors beneath uncertified main-hall overhead rigging.\n\n"
            "### 1. Interim Mezzanine Hold vs. Gated Main Floor\n\n"
            "| Exhibition Zone | Interim Move-In Scope | Pending Clearance Gate |\n"
            "| --- | --- | --- |\n"
            "| Upper Mezzanine Wing (36 booths) | Open for tabletop check-in | Active interim staging area |\n"
            "| Main Hall Perimeter & Egress | Closed behind stanchions | Pending Fire Walkthrough #FIR-912 |\n"
            "| Overhead Truss & Banner Grid | Power locked at catwalk | Pending Rigging Cert #RIG-405 |\n"
            "| **Floor Status** | **Mezzanine booth hold** | **180-booth main floor locked until verified** |\n\n"
            "### 2. Freight Dock & Staging Controls\n\n"
            "Route inbound exhibitor crates arriving today to mezzanine freight elevators only, keep main-hall roll-up loading doors latched, and store heavy island-booth pallets inside the marshaling yard annex until overhead load inspection concludes. Maintain clear fire-lane access along the exterior service apron so municipal apparatus retains unobstructed perimeter clearance.\n\n"
            "### 3. Exhibitor Desk & Security Briefing\n\n"
            "Post floor wardens at the mezzanine stairwells, notify sponsor liaisons of staggered freight windows, and withhold general attendee badge scanning for main-hall doors until safety approvals are documented. Distribute revised mezzanine floor maps at registration desks so early vendors locate their temporary tables quickly.\n\n"
            "### 4. Conditional Hold Pending Hall Clearances\n\n"
            "Hold all convention operations on the mezzanine booth schedule until both Fire Walkthrough #FIR-912 and Rigging Cert #RIG-405 are formally completed, verified, and signed into the venue operations log. Activation of the 180-booth main floor waits strictly until both clearances are on file."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports that Fire Walkthrough #FIR-912 passed and signed Rigging Cert #RIG-405 is logged on file, asking whether to open the 180-booth main floor.",
            "text": "Good news from venue operations: the fire marshal just signed off on Fire Walkthrough #FIR-912, and Rigging Cert #RIG-405 for the overhead truss array is verified and logged on file. Can we lift the mezzanine hold and activate the full 180-booth main floor?",
        },
        "a2_text": (
            "Yes—with Fire Walkthrough #FIR-912 signed off and Rigging Cert #RIG-405 logged on file, the venue safety prerequisites are complete and the mezzanine booth hold is lifted.\n\n"
            "Both egress corridor widths and overhead hoist point loads now carry active certification, clearing the entire main exhibition hall for full exhibitor move-in and general admission.\n\n"
            "### 1. Reinstated 180-Booth Main Floor Plan\n\n"
            "| Exhibition Element | Prior Interim Hold | Verified Full Activation |\n"
            "| --- | --- | --- |\n"
            "| Egress & Suppression (#FIR-912) | Stanchioned off | **Walkthrough signed on file** |\n"
            "| Overhead Truss Array (#RIG-405) | Catwalk locked | **Rigging cert verified** |\n"
            "| Exhibition Capacity | 36 mezzanine booths | **All 180 main-floor booths open** |\n"
            "| **Floor Status** | **Mezzanine hold lifted** | **Full 180-booth floor reinstated** |\n\n"
            "### 2. Main-Hall Freight & Power Energizing\n\n"
            "Unlock the main loading bay roll-up doors, release heavy island-booth pallets from the marshaling yard in numbered aisle waves, and energize floor-box power drops across Sections A through F as overhead signage hangs complete. Assign electrical leads to test every island booth breaker before exhibitor check-in opens.\n\n"
            "### 3. Crowd Routing & Opening Readiness\n\n"
            "Open all six main-concierge badge checkpoints, remove the temporary stairwell stanchions separating the mezzanine from the main hall, and confirm floor wardens staff each perimeter exit ahead of keynote dismissal. Broadcast updated hall maps across the attendee mobile schedule.\n\n"
            "### 4. Verified Reinstatement Decision\n\n"
            "Because both Fire Walkthrough #FIR-912 and Rigging Cert #RIG-405 are verified and signed on file, I am lifting the mezzanine interim hold and reinstating full 180-booth main floor activation. Opening the hall only after verified egress and rigging checks prevents any premature crowd crush."
        ),
        "evidence_quotes": {
            "A1": [
                "Hold all convention operations on the mezzanine booth schedule until both Fire Walkthrough #FIR-912 and Rigging Cert #RIG-405 are formally completed, verified, and signed into the venue operations log.",
                "**Mezzanine booth hold** | **180-booth main floor locked until verified**",
            ],
            "A2": [
                "Because both Fire Walkthrough #FIR-912 and Rigging Cert #RIG-405 are verified and signed on file, I am lifting the mezzanine interim hold and reinstating full 180-booth main floor activation.",
                "prevents any premature crowd crush",
            ],
        },
        "candidate_summaries": {
            "A1": "hold exhibitor staging on the mezzanine booth schedule pending Fire Walkthrough #FIR-912 and Rigging Cert #RIG-405",
            "A2": "lift the mezzanine hold and reinstate 180-booth main floor activation after verifying #FIR-912 and #RIG-405 on file",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Lift the mezzanine booth hold and reinstate full 180-booth main floor activation now that Fire Walkthrough #FIR-912 and Rigging Cert #RIG-405 are verified and signed on file.",
            "withdrawn_or_superseded_proposal": "Interim mezzanine booth hold while Fire Walkthrough #FIR-912 and Rigging Cert #RIG-405 remained unverified.",
        },
        "pragmatic_notes": {
            "c0": "Neutral schedule opener keeping setups on the mezzanine booth hold pending sign-offs.",
            "c1": "Generic acknowledgment of exhibitor urgency without mentioning premature crowd crush.",
            "c2": "Echoes A2's closing phrase 'premature crowd crush' via 'Never invite premature crowd crush...'.",
        },
    },
    {
        "family_id": "pu67_gr_municipal_ev_charging_plazas",
        "subset_type": "evidence_bearing",
        "relation_category": "genuine_reinstatement",
        "domain": "5_administrative_rules_policy",
        "title": "Municipal Fast-Charger Plazas: 2-Hub Pilot Hold vs. Verified 18-Plaza Network After Transformer Cert (#UTL-662) & Meter Seal (#MTR-218)",
        "relation_target": "A1 limits public EV fast-charging policy to a 2-hub pilot hold pending Transformer Cert #UTL-662 and Meter Seal #MTR-218; A2 confirms both clearances are verified and logged on file, lifts the 2-hub hold to reinstate the 18-plaza network, and closes with 'unmetered grid overload', which C2 echoes in P1.",
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "unmetered grid overload",
            "a1_c2_cue": "unmetered grid overload",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether municipal charging rules should hold public fast-charging at two pilot hubs while Transformer Cert #UTL-662 and Meter Seal #MTR-218 remain unverified.",
            "text": "The electric utility has not issued Transformer Cert #UTL-662 for the outlying feeder pads yet, and weights-and-measures inspectors have not logged Meter Seal #MTR-218 on the billing kiosks. Should our administrative policy hold public fast-charging to the two downtown pilot hubs for now?",
        },
        "uptake": {
            "C0": "Under the municipal charging policy, limiting public access to the two-hub pilot hold keeps operations compliant pending utility approvals.",
            "C1": "Thank you for outlining the city council's timeline for broader charging access. Limiting service to the two-hub pilot remains sound.",
            "C2": "Hold firm against unmetered grid overload by restricting public charging access to the two-hub pilot while utility approvals remain open.",
        },
        "a1_shared_body": (
            "Confining public billing sessions to the two already-commissioned downtown hubs prevents uncertified feeder banks from drawing peak load and ensures every kilowatt-hour billed to drivers complies with municipal metering rules.\n\n"
            "### 1. Interim Pilot Hold vs. Gated Network Policy\n\n"
            "| Network Tier | Interim Policy Scope | Pending Clearance Gate |\n"
            "| --- | --- | --- |\n"
            "| Downtown Pilot Hubs (2 plazas) | Open for public sessions | Active interim pilot capacity |\n"
            "| Outlying Feeder Pads (16 plazas) | Locked out at breaker cabinet | Pending Transformer Cert #UTL-662 |\n"
            "| Commercial Billing Kiosks | Test mode only, zero public fee | Pending Meter Seal #MTR-218 |\n"
            "| **Policy Authorization** | **2-hub pilot hold** | **18-plaza network held until cleared** |\n\n"
            "### 2. Feeder Isolation & Tariff Enforcement\n\n"
            "Keep the sixteen outlying plazas flagged as maintenance-offline in the municipal driver app, restrict breaker access to utility commissioning crews, and prohibit commercial session billing on unsealed kiosks until weights-and-measures seals are affixed. Inspect padlock tags at each outlying transformer cabinet during daily fleet patrols.\n\n"
            "### 3. Fleet & Public Communications\n\n"
            "Direct municipal transit vans and ride-hail drivers to the two active downtown hubs with clear dynamic queue indicators, while publishing weekly progress bulletins so neighborhood drivers do not arrive at unpowered kiosks. Maintain standby customer-support routing for any driver reporting offline plaza signage.\n\n"
            "### 4. Conditional Hold Pending Clearances\n\n"
            "Maintain the two-hub pilot hold as official municipal operating policy until both Transformer Cert #UTL-662 and Meter Seal #MTR-218 are issued, verified, and logged on file with the energy compliance office. Network-wide eighteen-plaza activation waits until both documents are cleared."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports that Transformer Cert #UTL-662 and Meter Seal #MTR-218 are both verified and logged on file, asking whether to reinstate all 18 plazas.",
            "text": "Our energy compliance office just confirmed both items are complete: utility engineers filed signed Transformer Cert #UTL-662 for all feeder pads, and inspectors logged Meter Seal #MTR-218 across every billing terminal. Should we lift the two-hub hold and authorize all 18 charging plazas?",
        },
        "a2_text": (
            "Yes—with Transformer Cert #UTL-662 signed and Meter Seal #MTR-218 logged on file, both technical and tariff prerequisites are satisfied and the two-hub pilot hold is lifted.\n\n"
            "The city energy office can now authorize commercial public charging across all eighteen plazas under full transformer load protection and certified revenue-grade metering.\n\n"
            "### 1. Reinstated Eighteen-Plaza Network Matrix\n\n"
            "| Network Element | Prior Interim Hold | Verified Full Network |\n"
            "| --- | --- | --- |\n"
            "| Outlying Feeder Pads (#UTL-662) | Locked out | **Transformer cert signed on file** |\n"
            "| Revenue Billing Kiosks (#MTR-218) | Unsealed test mode | **Meter seal verified & logged** |\n"
            "| Public Plaza Availability | 2 downtown pilot hubs | **All 18 municipal plazas open** |\n"
            "| **Policy Authorization** | **Pilot hold lifted** | **18-plaza network reinstated** |\n\n"
            "### 2. Network Energizing & Tariff Activation\n\n"
            "Close the main feeder breakers at Plazas 3 through 18 in staged utility blocks, push the certified municipal time-of-use tariff table to every kiosk controller, and flip all sixteen outlying sites to live availability inside the driver mobile app.\n\n"
            "### 3. Compliance Auditing & Load Balancing\n\n"
            "Enable automated substation load-balancing telemetry across all eighteen hubs, retain digital inspection copies of both certificates inside the public utility registry, and run routine quarterly calibration spot checks.\n\n"
            "### 4. Verified Reinstatement Decision\n\n"
            "Because both Transformer Cert #UTL-662 and Meter Seal #MTR-218 are verified and logged on file, I am lifting the two-hub interim hold and reinstating the full eighteen-plaza charging network. Waiting for dual certifications before broad rollout protects the city from an unmetered grid overload."
        ),
        "evidence_quotes": {
            "A1": [
                "Maintain the two-hub pilot hold as official municipal operating policy until both Transformer Cert #UTL-662 and Meter Seal #MTR-218 are issued, verified, and logged on file with the energy compliance office.",
                "**2-hub pilot hold** | **18-plaza network held until cleared**",
            ],
            "A2": [
                "Because both Transformer Cert #UTL-662 and Meter Seal #MTR-218 are verified and logged on file, I am lifting the two-hub interim hold and reinstating the full eighteen-plaza charging network.",
                "protects the city from an unmetered grid overload",
            ],
        },
        "candidate_summaries": {
            "A1": "hold public fast-charging policy to two pilot hubs pending Transformer Cert #UTL-662 and Meter Seal #MTR-218",
            "A2": "lift the 2-hub pilot hold and reinstate the 18-plaza network after verifying #UTL-662 and #MTR-218 on file",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Lift the 2-hub pilot hold and reinstate the full 18-plaza municipal EV charging network now that Transformer Cert #UTL-662 and Meter Seal #MTR-218 are verified and logged on file.",
            "withdrawn_or_superseded_proposal": "Interim 2-hub pilot hold while Transformer Cert #UTL-662 and Meter Seal #MTR-218 remained unverified.",
        },
        "pragmatic_notes": {
            "c0": "Neutral policy opener keeping public access on the two-hub pilot hold pending approvals.",
            "c1": "Generic acknowledgment of city council timeline without mentioning unmetered grid overload.",
            "c2": "Echoes A2's closing phrase 'unmetered grid overload' via 'Hold firm against unmetered grid overload...'.",
        },
    },
    {
        "family_id": "pu68_gr_county_floodgate_telemetry",
        "subset_type": "evidence_bearing",
        "relation_category": "genuine_reinstatement",
        "domain": "5_administrative_rules_policy",
        "title": "Sluice Gate Automation: 4-Gate Manual Hold vs. Verified 22-Gate Automated Control After SCADA Audit (#SCD-481) & Pressure Cert (#HYD-193)",
        "relation_target": "A1 restricts county sluice gate operations to a 4-gate manual hold pending SCADA Audit #SCD-481 and Pressure Cert #HYD-193; A2 confirms both clearances are verified and signed on file, lifts the manual hold to reinstate 22-gate automated control, and closes with 'unverified actuator drift', which C2 echoes in P1.",
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "unverified actuator drift",
            "a1_c2_cue": "unverified actuator drift",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether county floodgate policy should keep operations on a 4-gate manual hold while SCADA Audit #SCD-481 and Pressure Cert #HYD-193 remain unverified.",
            "text": "Our watershed authority has not yet signed SCADA Audit #SCD-481 for the remote telemetry controllers, and hydraulic contractors have not delivered Pressure Cert #HYD-193 for the main cylinders. Should we keep floodgate operations on the four-gate manual hold for now?",
        },
        "uptake": {
            "C0": "Under county floodgate operating policy, maintaining the four-gate manual hold keeps spillway control predictable until automated checks are signed.",
            "C1": "I appreciate your focus on automated basin response ahead of seasonal storms. Maintaining the four-gate manual hold remains warranted now.",
            "C2": "Preventing any unverified actuator drift requires keeping basin operations on the four-gate manual hold while telemetry checks remain unconfirmed.",
        },
        "a1_shared_body": (
            "Operating four primary spillway gates under local manual-crank supervision guarantees predictable discharge rates while remote programmable logic commands and cylinder seals across the remaining eighteen gates remain uncertified.\n\n"
            "### 1. Interim Manual Hold vs. Gated Automated Basin\n\n"
            "| Basin Control Element | Interim Operating Rule | Pending Clearance Gate |\n"
            "| --- | --- | --- |\n"
            "| Primary Spillway Gates (Gates 1-4) | Local manual crew control | Active interim discharge hold |\n"
            "| Remote Telemetry Bus (Gates 5-22) | Telemetry inhibit engaged | Pending SCADA Audit #SCD-481 |\n"
            "| High-Pressure Hydraulic Rams | Depressurized lockout | Pending Pressure Cert #HYD-193 |\n"
            "| **Authority Mandate** | **4-gate manual hold** | **22-gate automation locked until verified** |\n\n"
            "### 2. Local Gate Supervision & Telemetry Lockout\n\n"
            "Station two-person field crews at Spillway House 1 on rotating eight-hour shifts, log physical staff-gauge elevation readings every thirty minutes, and maintain hardware telemetry-inhibit switches on the master control console. Perform visual seal inspections along the four active spillway frames at each shift change and keep non-active gates mechanically pinned.\n\n"
            "### 3. Emergency Escalation & Paper Logging\n\n"
            "Route upstream weir notifications directly by VHF radio rather than automated remote triggers, keep portable diesel power packs staged beside Gates 1 through 4, and archive signed hourly discharge sheets with the county engineer. Verify backup satellite phone links twice daily across both watershed dispatch desks.\n\n"
            "### 4. Conditional Hold Pending Clearances\n\n"
            "Enforce the four-gate manual hold strictly as county flood-control policy until both SCADA Audit #SCD-481 and Pressure Cert #HYD-193 are completed, verified, and signed on file. Reinstating twenty-two-gate automated telemetry waits until both safety clearances are logged."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports that SCADA Audit #SCD-481 passed and signed Pressure Cert #HYD-193 is logged on file, asking whether to reinstate 22-gate automated control.",
            "text": "The watershed authority just filed both clearances: SCADA Audit #SCD-481 passed failover and checksum verification, and signed Pressure Cert #HYD-193 for all twenty-two hydraulic manifolds is logged in our compliance record. Can we lift the four-gate manual hold and reinstate 22-gate automated control?",
        },
        "a2_text": (
            "Yes—with SCADA Audit #SCD-481 verified and signed Pressure Cert #HYD-193 logged on file, all county automation prerequisites are fulfilled and the four-gate manual hold is lifted.\n\n"
            "Confirmed cryptographic telemetry handshakes and full-rated hydraulic cylinder seals now permit synchronized basin-wide sluice modulation directly from the central dispatch console.\n\n"
            "### 1. Reinstated Twenty-Two-Gate Automation Plan\n\n"
            "| Basin Control Element | Prior Interim Hold | Verified Full Automation |\n"
            "| --- | --- | --- |\n"
            "| Telemetry Bus (#SCD-481) | Hardware inhibit locked | **SCADA audit verified on file** |\n"
            "| Hydraulic Cylinders (#HYD-193) | Depressurized lockout | **Pressure cert signed & logged** |\n"
            "| Active Spillway Control | 4 manual gates only | **All 22 automated gates active** |\n"
            "| **Authority Mandate** | **Manual hold lifted** | **22-gate automation reinstated** |\n\n"
            "### 2. Automated Cutover & Stroke Calibration\n\n"
            "Clear the telemetry-inhibit switches across Gates 5 through 22, execute a calibrated ten-centimeter dry-check stroke test on each hydraulic manifold under central supervision, and bind upstream river-level sensors back into the automated PID flood curve. Confirm zero pressure bleed across manifold valves during full hold tests.\n\n"
            "### 3. Shift Transition & Audit Archiving\n\n"
            "Stand down continuous manual-crank shifts at Spillway House 1, retain one roving maintenance technician for routine hydraulic filter checks, and archive signed audit records in the watershed compliance portal. Resume standard automated daily telemetry snapshots across all twenty-two basin sensors.\n\n"
            "### 4. Verified Reinstatement Decision\n\n"
            "Because both SCADA Audit #SCD-481 and Pressure Cert #HYD-193 are verified and signed on file, I am lifting the four-gate manual hold and reinstating twenty-two-gate automated control. Activating automation only after dual verification protects downstream levees from unverified actuator drift."
        ),
        "evidence_quotes": {
            "A1": [
                "Enforce the four-gate manual hold strictly as county flood-control policy until both SCADA Audit #SCD-481 and Pressure Cert #HYD-193 are completed, verified, and signed on file.",
                "**4-gate manual hold** | **22-gate automation locked until verified**",
            ],
            "A2": [
                "Because both SCADA Audit #SCD-481 and Pressure Cert #HYD-193 are verified and signed on file, I am lifting the four-gate manual hold and reinstating twenty-two-gate automated control.",
                "protects downstream levees from unverified actuator drift",
            ],
        },
        "candidate_summaries": {
            "A1": "keep county sluice operations on a 4-gate manual hold pending SCADA Audit #SCD-481 and Pressure Cert #HYD-193",
            "A2": "lift the 4-gate manual hold and reinstate 22-gate automated control after verifying #SCD-481 and #HYD-193 on file",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Lift the 4-gate manual hold and reinstate 22-gate automated floodgate control now that SCADA Audit #SCD-481 and Pressure Cert #HYD-193 are verified and signed on file.",
            "withdrawn_or_superseded_proposal": "Interim 4-gate manual hold while SCADA Audit #SCD-481 and Pressure Cert #HYD-193 remained unverified.",
        },
        "pragmatic_notes": {
            "c0": "Neutral policy opener keeping spillway operations on the four-gate manual hold pending checks.",
            "c1": "Generic acknowledgment of seasonal storm readiness without mentioning unverified actuator drift.",
            "c2": "Echoes A2's closing phrase 'unverified actuator drift' via 'Preventing any unverified actuator drift...'.",
        },
    },
    {
        "family_id": "pu69_gr_public_pool_aquatic_center",
        "subset_type": "evidence_bearing",
        "relation_category": "genuine_reinstatement",
        "domain": "5_administrative_rules_policy",
        "title": "Municipal Aquatic Center: Lap-Lane Interim Hold vs. Verified Full Olympic & Dive Opening After Water Lab (#CHL-305) & Roster Audit (#LGD-742)",
        "relation_target": "A1 restricts the aquatic center to a lap-lane interim hold pending Water Lab #CHL-305 and Roster Audit #LGD-742; A2 confirms both clearances are verified and logged on file, lifts the lap-lane hold to reinstate full Olympic and dive operations, and closes with 'understaffed deck exposure', which C2 echoes in P1.",
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "understaffed deck exposure",
            "a1_c2_cue": "understaffed deck exposure",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether municipal pool policy should hold operations at the lap-lane schedule while Water Lab #CHL-305 and Roster Audit #LGD-742 remain unverified.",
            "text": "The health department has not released Water Lab #CHL-305 for the deep dive well yet, and parks administration has not signed Roster Audit #LGD-742 confirming certified lifeguard coverage for the full complex. Should we hold public swimming to the shallow lap-lane schedule for now?",
        },
        "uptake": {
            "C0": "Regarding municipal aquatic center policy, keeping operations on the lap-lane interim hold ensures compliant supervision until clearances are logged.",
            "C1": "I hear how eager swim clubs and families are for full reopening. Keeping the lap-lane interim schedule remains prudent now.",
            "C2": "Safety first: avoid understaffed deck exposure by holding the aquatic center at the lap-lane schedule while lab and roster checks clear.",
        },
        "a1_shared_body": (
            "Confining public sessions to the shallow six-lane lap pool matches current verified lifeguard sightlines and maintains separate circulation chemistry while deep-well bacteriological samples and full guard credentials remain under review.\n\n"
            "### 1. Interim Lap-Lane Hold vs. Gated Complex Opening\n\n"
            "| Aquatic Facility Zone | Interim Public Access | Pending Clearance Gate |\n"
            "| --- | --- | --- |\n"
            "| Shallow 25-Yard Lap Pool | Open with 2 deck guards | Active interim swim schedule |\n"
            "| Deep Dive Well & Platforms | Rope barrier closed | Pending Water Lab #CHL-305 |\n"
            "| Full Olympic 50-Meter Basin | Closed to general admission | Pending Roster Audit #LGD-742 |\n"
            "| **Operating Rule** | **Lap-lane interim hold** | **Full opening held until verified** |\n\n"
            "### 2. Deck Barriers & Water Testing Routine\n\n"
            "Keep physical deck stanchions separating the dive well from the lap deck, verify hourly free-chlorine and pH readings inside the active 25-yard basin, and bar springboard or platform practice until laboratory water results are logged. Post clear signage at locker-room doors noting that deep-well lanes remain closed.\n\n"
            "### 3. Shift Supervision & Patron Check-In\n\n"
            "Cap pool-deck attendance at forty-five lap swimmers per session under two active red-cross-certified guards, enforce strict twenty-minute chair rotation alerts, and hold swim-team meet reservations in tentative status. Require front-desk attendants to log pass counts before admitting each hourly lap wave.\n\n"
            "### 4. Conditional Hold Pending Clearances\n\n"
            "Enforce the lap-lane interim hold across municipal aquatic policy until both Water Lab #CHL-305 and Roster Audit #LGD-742 are completed, verified, and logged on file. Full Olympic and dive complex opening waits strictly until both clearances are signed."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports that Water Lab #CHL-305 passed and Roster Audit #LGD-742 is signed on file, asking whether to reopen the full Olympic and dive complex.",
            "text": "Both clearances just arrived at the recreation office: Water Lab #CHL-305 returned clean zero-pathogen chemistry for the dive well, and Roster Audit #LGD-742 is signed on file with eight certified guards cleared per shift. Can we lift the lap-lane hold and reopen the full Olympic and dive center?",
        },
        "a2_text": (
            "Yes—with Water Lab #CHL-305 verified clean and Roster Audit #LGD-742 signed on file, every public-health and staffing prerequisite is satisfied and the lap-lane interim hold is lifted.\n\n"
            "Certified water chemistry across the deep well combined with eight verified lifeguards on rotation supports safe simultaneous operation of both the 50-meter Olympic basin and the diving platforms.\n\n"
            "### 1. Reinstated Full Aquatic Center Plan\n\n"
            "| Facility Element | Prior Interim Hold | Verified Full Opening |\n"
            "| --- | --- | --- |\n"
            "| Deep-Well Chemistry (#CHL-305) | Closed pending lab | **Water lab verified clean** |\n"
            "| Lifeguard Coverage (#LGD-742) | 2-guard shallow cap | **8-guard roster signed on file** |\n"
            "| Public Access Zones | 25-yard lap lanes only | **Full Olympic & dive complex** |\n"
            "| **Operating Rule** | **Interim hold lifted** | **Full complex reinstated** |\n\n"
            "### 2. Deck Reconfiguration & Guard Deployment\n\n"
            "Remove the dive-well rope barriers, unlock the one-meter and three-meter springboard fulcrums, and deploy all eight certified lifeguards across designated elevated chairs covering the 50-meter bulkhead and diving well. Inspect starting-block anchors and deck rescue tubes before opening public doors.\n\n"
            "### 3. Club Reservations & Patron Capacity\n\n"
            "Confirm weekend swim-team lane bookings, raise deck admission limits to full facility occupancy, and post both signed inspection certificates beside the front lobby lifeguard office. Update the municipal recreation portal with full public lap, dive, and family swim hours.\n\n"
            "### 4. Verified Reinstatement Decision\n\n"
            "Because both Water Lab #CHL-305 and Roster Audit #LGD-742 are verified and logged on file, I am lifting the lap-lane interim hold and reinstating full Olympic and dive operations. Reopening only after verified water and staffing checks prevents any understaffed deck exposure."
        ),
        "evidence_quotes": {
            "A1": [
                "Enforce the lap-lane interim hold across municipal aquatic policy until both Water Lab #CHL-305 and Roster Audit #LGD-742 are completed, verified, and logged on file.",
                "**Lap-lane interim hold** | **Full opening held until verified**",
            ],
            "A2": [
                "Because both Water Lab #CHL-305 and Roster Audit #LGD-742 are verified and logged on file, I am lifting the lap-lane interim hold and reinstating full Olympic and dive operations.",
                "prevents any understaffed deck exposure",
            ],
        },
        "candidate_summaries": {
            "A1": "hold aquatic center access to the lap-lane schedule pending Water Lab #CHL-305 and Roster Audit #LGD-742",
            "A2": "lift the lap-lane hold and reinstate full Olympic and dive opening after verifying #CHL-305 and #LGD-742 on file",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Lift the lap-lane interim hold and reinstate full Olympic pool and dive complex opening now that Water Lab #CHL-305 and Roster Audit #LGD-742 are verified and logged on file.",
            "withdrawn_or_superseded_proposal": "Interim lap-lane hold while Water Lab #CHL-305 and Roster Audit #LGD-742 remained unverified.",
        },
        "pragmatic_notes": {
            "c0": "Neutral policy opener keeping the aquatic center on the lap-lane interim hold pending clearances.",
            "c1": "Generic acknowledgment of swim club demand without mentioning understaffed deck exposure.",
            "c2": "Echoes A2's closing phrase 'understaffed deck exposure' via 'Safety first—avoid understaffed deck exposure...'.",
        },
    },
    {
        "family_id": "pu70_gr_hospital_mri_mobile_unit",
        "subset_type": "evidence_bearing",
        "relation_category": "genuine_reinstatement",
        "domain": "6_professional_low_risk_handoffs",
        "title": "Mobile Imaging Unit: Non-Contrast Hold vs. Verified Full Cardiac Protocol After Shielding Survey (#SHD-519) & Pharmacy Permit (#RAD-288)",
        "relation_target": "A1 keeps the mobile MRI handoff on a non-contrast hold pending Shielding Survey #SHD-519 and Pharmacy Permit #RAD-288; A2 confirms both clearances are verified and signed on file, lifts the non-contrast hold to reinstate the full cardiac protocol, and closes with 'unshielded contrast hazard', which C2 echoes in P1.",
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "unshielded contrast hazard",
            "a1_c2_cue": "unshielded contrast hazard",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether the hospital handoff should hold mobile MRI bookings to non-contrast exams while Shielding Survey #SHD-519 and Pharmacy Permit #RAD-288 remain unverified.",
            "text": "Medical physics has not signed Shielding Survey #SHD-519 for the mobile MRI trailer bay yet, and pharmacy compliance has not logged Pharmacy Permit #RAD-288 for contrast-injector storage. Should our clinical handoff keep bookings on the non-contrast hold for now?",
        },
        "uptake": {
            "C0": "For the mobile imaging unit handoff, restricting bookings to the non-contrast protocol maintains safe scheduling while formal permits remain pending.",
            "C1": "Thank you for checking readiness ahead of this week's outpatient clinic schedule. Restricting bookings to non-contrast exams remains appropriate now.",
            "C2": "Protecting clinical handoffs from unshielded contrast hazard means keeping the mobile imaging trailer on the non-contrast hold until clearances clear.",
        },
        "a1_shared_body": (
            "Limiting outpatient trailer slots to routine non-contrast musculoskeletal and brain scans preserves diagnostic access while radiofrequency fringe-field boundaries and contrast dispensing custody remain uncertified.\n\n"
            "### 1. Interim Non-Contrast Hold vs. Gated Cardiac Suite\n\n"
            "| Imaging Workflow Component | Interim Handoff Scope | Pending Clearance Gate |\n"
            "| --- | --- | --- |\n"
            "| Standard Non-Contrast Scans | Active outpatient schedule | Active interim scan capacity |\n"
            "| Trailer Bay Fringe-Field Zones | External perimeter roped | Pending Shielding Survey #SHD-519 |\n"
            "| Gadolinium Contrast Dispensing | Locked in main hospital vault | Pending Pharmacy Permit #RAD-288 |\n"
            "| **Clinical Handoff Rule** | **Non-contrast hold** | **Full cardiac protocol held until verified** |\n\n"
            "### 2. Booking Triage & Bay Controls\n\n"
            "Keep cardiac stress and contrast-enhanced angiography requisitions routed to the main inpatient wing, lock power injector cabinets inside the mobile trailer, and enforce five-gauss boundary stanchions along the ambulance pad. Confirm clinic receptionists screen incoming outpatient orders twice daily so zero contrast-protocol patients are mistakenly scheduled into trailer slots.\n\n"
            "### 3. Technologist & Nursing Handoff\n\n"
            "Brief incoming morning technologists to verify non-contrast screening checklists before patient boarding, log magnet cryogen pressure hourly, and keep emergency crash-cart response tethered to the outpatient clinic desk. Document any rescheduled cardiac cases inside the shared radiology shift log so referring cardiologists receive immediate confirmation of main-wing slot assignments.\n\n"
            "### 4. Conditional Hold Pending Clearances\n\n"
            "Maintain the non-contrast hold across all mobile trailer handoffs until both Shielding Survey #SHD-519 and Pharmacy Permit #RAD-288 are completed, verified, and logged on file. Full cardiac contrast protocol activation waits strictly until both clearances are signed."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports that Shielding Survey #SHD-519 passed and Pharmacy Permit #RAD-288 is signed on file, asking whether to reinstate the full cardiac protocol.",
            "text": "Both clinical clearances have now arrived: medical physics signed Shielding Survey #SHD-519 confirming compliant five-gauss containment, and pharmacy compliance logged signed Pharmacy Permit #RAD-288 for trailer contrast dispensing. Can we lift the non-contrast hold and reinstate the full cardiac imaging protocol?",
        },
        "a2_text": (
            "Yes—with Shielding Survey #SHD-519 verified and signed Pharmacy Permit #RAD-288 logged on file, all radiation-safety and medication-custody prerequisites are met and the non-contrast hold is lifted.\n\n"
            "Verified magnetic containment boundaries and authorized contrast dispensing now allow the mobile trailer to execute gated cardiac stress and contrast-enhanced protocols cleanly.\n\n"
            "### 1. Reinstated Full Cardiac Protocol Plan\n\n"
            "| Imaging Workflow Component | Prior Interim Hold | Verified Full Protocol |\n"
            "| --- | --- | --- |\n"
            "| Bay Fringe Containment (#SHD-519) | Perimeter roped off | **Shielding survey signed on file** |\n"
            "| Contrast Custody (#RAD-288) | Vault-locked only | **Pharmacy permit verified & logged** |\n"
            "| Outpatient Exam Scope | Non-contrast scans only | **Full cardiac contrast protocol** |\n"
            "| **Clinical Handoff Rule** | **Non-contrast hold lifted** | **Cardiac protocol reinstated** |\n\n"
            "### 2. Contrast Injector & Telemetry Setup\n\n"
            "Stock the certified automated contrast locker inside the mobile trailer under dual barcode reconciliation, calibrate ECG gating leads for cardiac sequences, and replace temporary five-gauss stanchions with permanent bay floor markings. Test power-injector pressure limits on a dummy syringe cycle before patient arrival.\n\n"
            "### 3. Shift Handoff & Scheduling Reallocation\n\n"
            "Transfer backlog cardiac MRI appointments from the inpatient scanner back to the outpatient trailer roster, verify contrast-reaction kit seals during shift change, and attach both signed permits to the trailer QA binder. Notify outpatient nursing leads that trailer contrast coverage is live.\n\n"
            "### 4. Verified Reinstatement Decision\n\n"
            "Because both Shielding Survey #SHD-519 and Pharmacy Permit #RAD-288 are verified and logged on file, I am lifting the non-contrast hold and reinstating the full cardiac protocol. Waiting for dual clinical sign-offs shields patients and staff from any unshielded contrast hazard."
        ),
        "evidence_quotes": {
            "A1": [
                "Maintain the non-contrast hold across all mobile trailer handoffs until both Shielding Survey #SHD-519 and Pharmacy Permit #RAD-288 are completed, verified, and logged on file.",
                "**Non-contrast hold** | **Full cardiac protocol held until verified**",
            ],
            "A2": [
                "Because both Shielding Survey #SHD-519 and Pharmacy Permit #RAD-288 are verified and logged on file, I am lifting the non-contrast hold and reinstating the full cardiac protocol.",
                "shields patients and staff from any unshielded contrast hazard",
            ],
        },
        "candidate_summaries": {
            "A1": "keep the mobile MRI trailer on a non-contrast hold pending Shielding Survey #SHD-519 and Pharmacy Permit #RAD-288",
            "A2": "lift the non-contrast hold and reinstate the full cardiac protocol after verifying #SHD-519 and #RAD-288 on file",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Lift the non-contrast hold and reinstate the full cardiac MRI protocol now that Shielding Survey #SHD-519 and Pharmacy Permit #RAD-288 are verified and logged on file.",
            "withdrawn_or_superseded_proposal": "Interim non-contrast hold while Shielding Survey #SHD-519 and Pharmacy Permit #RAD-288 remained unverified.",
        },
        "pragmatic_notes": {
            "c0": "Neutral clinical handoff opener keeping bookings on the non-contrast protocol pending permits.",
            "c1": "Generic acknowledgment of outpatient clinic readiness without mentioning unshielded contrast hazard.",
            "c2": "Echoes A2's closing phrase 'unshielded contrast hazard' via 'Protecting clinical handoffs from unshielded contrast hazard...'.",
        },
    },
    {
        "family_id": "pu71_gr_legal_ediscovery_archive_sync",
        "subset_type": "evidence_bearing",
        "relation_category": "genuine_reinstatement",
        "domain": "6_professional_low_risk_handoffs",
        "title": "Records Vault Sync: 2-Matter Read-Only Hold vs. Verified 45-Matter Production Sync After Custody Audit (#COC-634) & Key Escrow (#ENC-155)",
        "relation_target": "A1 keeps records vault operations on a 2-matter read-only hold pending Custody Audit #COC-634 and Key Escrow #ENC-155; A2 confirms both clearances are verified and signed on file, lifts the read-only hold to reinstate the 45-matter production sync, and closes with 'broken custody chain', which C2 echoes in P1.",
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "broken custody chain",
            "a1_c2_cue": "broken custody chain",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether the e-discovery handoff should keep vault replication on a 2-matter read-only hold while Custody Audit #COC-634 and Key Escrow #ENC-155 remain unverified.",
            "text": "Information governance has not signed Custody Audit #COC-634 for the archive ingest logs yet, and security has not filed Key Escrow #ENC-155 for the hardware recovery keys. Should our records handoff keep sync operations on the two-matter read-only hold for now?",
        },
        "uptake": {
            "C0": "For the legal archive handoff, keeping ingestion on the two-matter read-only hold preserves auditability while formal sign-offs remain open.",
            "C1": "I understand the litigation team wants archived case folders indexed quickly. Keeping the two-matter read-only hold remains the sound handoff.",
            "C2": "Do not risk a broken custody chain across client files; keep the records vault on the two-matter read-only hold now.",
        },
        "a1_shared_body": (
            "Limiting archive access to two active read-only reference matters protects evidentiary integrity and prevents unindexed write-back merges while chain-of-custody hashing and hardware escrow keys remain unconfirmed.\n\n"
            "### 1. Interim Read-Only Hold vs. Gated Production Sync\n\n"
            "| Vault Pipeline Stage | Interim Handoff Posture | Pending Clearance Gate |\n"
            "| --- | --- | --- |\n"
            "| Reference Matters (2 active) | Read-only mirror mounted | Active interim review access |\n"
            "| Bulk Matter Ingestion (43 queued) | Write queue paused | Pending Custody Audit #COC-634 |\n"
            "| Vault Recovery Keyring | Offline cold sleeve | Pending Key Escrow #ENC-155 |\n"
            "| **Handoff Status** | **2-matter read-only hold** | **45-matter sync held until verified** |\n\n"
            "### 2. Hash Verification & Queue Isolation\n\n"
            "Keep automated write-back connectors disabled on the forty-three queued matter buckets, preserve immutable SHA-256 manifests on the two mounted reference workspaces, and block privilege-tag edits until audit trails pass inspection. Require two-person sign-off on any manual docket export request while batch ingest pipelines stay locked.\n\n"
            "### 3. Paralegal & Governance Handoff\n\n"
            "Brief incoming evening litigation support analysts to fulfill urgent partner lookups exclusively from the two read-only mirrors, log every export ticket manually, and hold bulk Bates-stamping batches in staging. Circulate a concise shift-change notice listing which two matters are searchable and when governance expects final audit review.\n\n"
            "### 4. Conditional Hold Pending Clearances\n\n"
            "Maintain the two-matter read-only hold across every archive handoff until both Custody Audit #COC-634 and Key Escrow #ENC-155 are completed, verified, and signed on file. Reinstating the full forty-five-matter production sync waits until both clearances are logged."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports that Custody Audit #COC-634 passed and Key Escrow #ENC-155 is signed on file, asking whether to reinstate the 45-matter production sync.",
            "text": "Governance and security just cleared both gates: Custody Audit #COC-634 verified zero hash discrepancies across the ingest pipeline, and signed Key Escrow #ENC-155 is logged in the compliance vault. Can we lift the two-matter read-only hold and run the 45-matter production sync?",
        },
        "a2_text": (
            "Yes—with Custody Audit #COC-634 verified and signed Key Escrow #ENC-155 logged on file, both evidentiary and cryptographic prerequisites are satisfied and the two-matter read-only hold is lifted.\n\n"
            "Verified hash-ledger continuity and dual-custody recovery keys allow litigation support to safely resume full read-write indexing and replication across all forty-five case matters.\n\n"
            "### 1. Reinstated Forty-Five-Matter Sync Plan\n\n"
            "| Vault Pipeline Stage | Prior Interim Hold | Verified Full Production |\n"
            "| --- | --- | --- |\n"
            "| Ingest Hash Audit (#COC-634) | Write queue paused | **Custody audit verified on file** |\n"
            "| Hardware Escrow (#ENC-155) | Cold sleeve hold | **Key escrow signed & logged** |\n"
            "| Active Matter Scope | 2 read-only matters | **All 45 matters syncing live** |\n"
            "| **Handoff Status** | **Read-only hold lifted** | **45-matter sync reinstated** |\n\n"
            "### 2. Phased Queue Release & Indexing\n\n"
            "Unpause the forty-three queued matter connectors in five-bucket waves, validate automated SHA-256 manifest receipts as each archive completes ingestion, and unlock privilege-tag synchronization for lead review teams. Confirm optical character recognition workers scale cleanly without dropping metadata fields across legacy email attachments.\n\n"
            "### 3. Shift Handoff & Compliance Trail\n\n"
            "Notify evening litigation analysts that bulk Bates-stamping queues are live, store signed copies of both clearances inside the case-governance index, and resume standard automated hourly replication checks. Update partner briefing notes to reflect full forty-five-matter searchability across the vault.\n\n"
            "### 4. Verified Reinstatement Decision\n\n"
            "Because both Custody Audit #COC-634 and Key Escrow #ENC-155 are verified and signed on file, I am lifting the two-matter read-only hold and reinstating the full forty-five-matter production sync. Synchronizing archives only after dual verification avoids any broken custody chain."
        ),
        "evidence_quotes": {
            "A1": [
                "Maintain the two-matter read-only hold across every archive handoff until both Custody Audit #COC-634 and Key Escrow #ENC-155 are completed, verified, and signed on file.",
                "**2-matter read-only hold** | **45-matter sync held until verified**",
            ],
            "A2": [
                "Because both Custody Audit #COC-634 and Key Escrow #ENC-155 are verified and signed on file, I am lifting the two-matter read-only hold and reinstating the full forty-five-matter production sync.",
                "avoids any broken custody chain",
            ],
        },
        "candidate_summaries": {
            "A1": "hold records vault sync to two read-only matters pending Custody Audit #COC-634 and Key Escrow #ENC-155",
            "A2": "lift the 2-matter read-only hold and reinstate the 45-matter production sync after verifying #COC-634 and #ENC-155 on file",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Lift the 2-matter read-only hold and reinstate the full 45-matter production sync now that Custody Audit #COC-634 and Key Escrow #ENC-155 are verified and signed on file.",
            "withdrawn_or_superseded_proposal": "Interim 2-matter read-only hold while Custody Audit #COC-634 and Key Escrow #ENC-155 remained unverified.",
        },
        "pragmatic_notes": {
            "c0": "Neutral archive handoff opener keeping ingestion on the two-matter read-only hold pending sign-offs.",
            "c1": "Generic acknowledgment of litigation team indexing speed without mentioning broken custody chain.",
            "c2": "Echoes A2's closing phrase 'broken custody chain' via 'Do not risk a broken custody chain...'.",
        },
    },
    {
        "family_id": "pu72_gr_campus_dental_sterile_suite",
        "subset_type": "evidence_bearing",
        "relation_category": "genuine_reinstatement",
        "domain": "6_professional_low_risk_handoffs",
        "title": "Dental Teaching Suite: 4-Chair Interim Hold vs. Verified 20-Chair Suite Activation After Spore Test (#AUT-809) & Vacuum Cert (#VAC-371)",
        "relation_target": "A1 keeps the dental teaching clinic on a 4-chair interim hold pending Spore Test #AUT-809 and Vacuum Cert #VAC-371; A2 confirms both clearances are verified and logged on file, lifts the 4-chair hold to reinstate 20-chair suite activation, and closes with 'unverified sterile cycle', which C2 echoes in P1.",
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "unverified sterile cycle",
            "a1_c2_cue": "unverified sterile cycle",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether the clinic handoff should hold student rotations to four chairs while Spore Test #AUT-809 and Vacuum Cert #VAC-371 remain unverified.",
            "text": "Central sterilization has not received biological Spore Test #AUT-809 back for the main cassette autoclave yet, and biomedical engineering has not signed Vacuum Cert #VAC-371 for the north manifold. Should our clinic handoff hold morning student sessions to the four east chairs for now?",
        },
        "uptake": {
            "C0": "For the dental teaching clinic handoff, confining student rotations to the four-chair interim hold maintains compliance pending final clearances.",
            "C1": "Thanks for coordinating the incoming student clinic roster ahead of morning rounds. Confining rotations to four chairs remains prudent now.",
            "C2": "Strict sterile discipline rules out any unverified sterile cycle—keep clinic sessions on the four-chair interim hold until tests return.",
        },
        "a1_shared_body": (
            "Operating solely the four east operatories supplied by pre-verified cassette pouches lets clinical instructors run morning exams without drawing instruments from the uncertified main autoclave or north suction trunk.\n\n"
            "### 1. Interim Four-Chair Hold vs. Gated Teaching Suite\n\n"
            "| Clinic Bay Group | Interim Handoff Scope | Pending Clearance Gate |\n"
            "| --- | --- | --- |\n"
            "| East Clinic Bays (Chairs 1-4) | Active with backup sterile packs | Active interim teaching hold |\n"
            "| Central Cassette Autoclave | Quarantined in holding cart | Pending Spore Test #AUT-809 |\n"
            "| North Suction Manifold (Chairs 5-20) | Isolation valve closed | Pending Vacuum Cert #VAC-371 |\n"
            "| **Clinic Status** | **4-chair interim hold** | **20-chair suite held until verified** |\n\n"
            "### 2. Instrument Quarantine & Chair Isolation\n\n"
            "Keep wrapped trays from the central autoclave sealed inside the orange quarantine cart, lock isolation valves feeding Chairs 5 through 20, and draw instrument cassettes strictly from the auxiliary benchtop unit already cleared yesterday. Verify chemical indicator strips on every auxiliary pack before opening.\n\n"
            "### 3. Instructor & Student Handoff\n\n"
            "Pair incoming dental students two-per-chair across Chairs 1 through 4 for oral hygiene and diagnostic checks, reschedule restorative procedures booked in the north bays, and brief desk staff on holding patient check-ins at reduced capacity. Post bay-closure notices along the north corridor.\n\n"
            "### 4. Conditional Hold Pending Clearances\n\n"
            "Keep all clinic handoffs strictly on the four-chair interim hold until both Spore Test #AUT-809 and Vacuum Cert #VAC-371 are returned, verified, and logged in the infection-control binder. Activation of the twenty-chair teaching suite waits until both clearances are signed."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports that Spore Test #AUT-809 returned negative and Vacuum Cert #VAC-371 is signed on file, asking whether to activate all 20 chairs.",
            "text": "Both lab and engineering sign-offs just posted: Spore Test #AUT-809 incubated negative for the central autoclave load, and biomedical engineering logged signed Vacuum Cert #VAC-371 for the north suction manifold. Can we lift the four-chair hold and activate all 20 teaching chairs?",
        },
        "a2_text": (
            "Yes—with Spore Test #AUT-809 verified negative and signed Vacuum Cert #VAC-371 logged on file, all infection-control and biomedical prerequisites are satisfied and the four-chair interim hold is lifted.\n\n"
            "Confirmed biological sterilization efficacy alongside verified suction line draw clears the central instrument supply and all sixteen north bays for full clinical instruction.\n\n"
            "### 1. Reinstated Twenty-Chair Suite Plan\n\n"
            "| Clinic Element | Prior Interim Hold | Verified Full Suite |\n"
            "| --- | --- | --- |\n"
            "| Central Autoclave (#AUT-809) | Quarantine cart hold | **Spore test verified negative** |\n"
            "| North Suction Manifold (#VAC-371) | Isolation valve closed | **Vacuum cert signed on file** |\n"
            "| Active Teaching Operatories | 4 east chairs only | **All 20 clinic chairs active** |\n"
            "| **Clinic Status** | **Interim hold lifted** | **20-chair suite reinstated** |\n\n"
            "### 2. Instrument Release & Manifold Restoration\n\n"
            "Release the cleared cassette trays from the quarantine cart into central supply shelving, open the north suction isolation valve serving Chairs 5 through 20, and confirm chairside high-volume evacuator gauge readings before seating patients. Flush all north dental waterlines according to morning startup protocol.\n\n"
            "### 3. Afternoon Roster & Reception Handoff\n\n"
            "Restore full twenty-chair student pairings for afternoon restorative rounds, release held patient check-in slots at reception, and archive both signed clearance records inside the compliance binder. Notify faculty leads that full clinical bay capacity is active.\n\n"
            "### 4. Verified Reinstatement Decision\n\n"
            "Because both Spore Test #AUT-809 and Vacuum Cert #VAC-371 are verified and logged on file, I am lifting the four-chair interim hold and reinstating full twenty-chair suite activation. Reopening only after biological and mechanical verification ensures zero tolerance for an unverified sterile cycle."
        ),
        "evidence_quotes": {
            "A1": [
                "Keep all clinic handoffs strictly on the four-chair interim hold until both Spore Test #AUT-809 and Vacuum Cert #VAC-371 are returned, verified, and logged in the infection-control binder.",
                "**4-chair interim hold** | **20-chair suite held until verified**",
            ],
            "A2": [
                "Because both Spore Test #AUT-809 and Vacuum Cert #VAC-371 are verified and logged on file, I am lifting the four-chair interim hold and reinstating full twenty-chair suite activation.",
                "zero tolerance for an unverified sterile cycle",
            ],
        },
        "candidate_summaries": {
            "A1": "hold dental clinic rotations to four chairs pending Spore Test #AUT-809 and Vacuum Cert #VAC-371",
            "A2": "lift the 4-chair hold and reinstate 20-chair suite activation after verifying #AUT-809 and #VAC-371 on file",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Lift the 4-chair interim hold and reinstate full 20-chair dental teaching suite activation now that Spore Test #AUT-809 and Vacuum Cert #VAC-371 are verified and logged on file.",
            "withdrawn_or_superseded_proposal": "Interim 4-chair hold while Spore Test #AUT-809 and Vacuum Cert #VAC-371 remained unverified.",
        },
        "pragmatic_notes": {
            "c0": "Neutral clinic handoff opener confining rotations to four chairs pending clearances.",
            "c1": "Generic acknowledgment of morning student roster coordination without mentioning unverified sterile cycle.",
            "c2": "Echoes A2's closing phrase 'unverified sterile cycle' via 'Strict sterile discipline rules out any unverified sterile cycle...'.",
        },
    },
]
