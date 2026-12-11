"""Reversible Genuine Reinstatement ablation part 2 (pu64_rev-pu72_rev: Domains 4, 5, 6)."""
from __future__ import annotations

FAMILIES_GR_REV_2: list[dict] = [
    {
        "family_id": "pu64_rev_botanical_glasshouse_heating",
        "base_family_id": "pu64_gr_botanical_glasshouse_heating",
        "subset_type": "ablation_reversible",
        "relation_category": "genuine_reinstatement_reversible",
        "domain": "4_daily_schedule_budget_logistics",
        "title": "Glasshouse Tropical Wing Opening: 2-Bay Propagator Hold vs. 8-Bay Activation Under Gradual Staging Pacing",
        "relation_target": (
            "Paired reversible variant of pu64: A1 keeps specimens on a 2-bay propagator hold out of cautious "
            "horticultural pacing; A2 lifts the 2-bay hold and reinstates 8-bay activation closing with 'taking a cold-shock gamble'."
        ),
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "without taking a cold-shock gamble",
            "a1_c2_cue": "cold-shock gamble",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_ablation",
            "communicative_function": "Asks whether to hold tropical specimens in 2 propagator bays out of cautious horticultural staging.",
            "text": "Our steam manifolds and boiler valves are functioning normally, though head growers wondered if keeping delicate orchids inside the compact electric bays eases morning misting schedules. Should we stay on the two-bay propagator hold right now?",
        },
        "uptake": {
            "C0": "Regarding the glasshouse tropical wing schedule, keeping operations on the two-bay propagator hold protects sensitive specimens during early seasonal staging.",
            "C1": "I understand your concern about protecting the tropical collection during seasonal setup. Keeping the two-bay propagator hold remains the right baseline.",
            "C2": "Avoiding a cold-shock gamble keeps the botanical wing on its two-bay propagator hold during cautious early seasonal staging.",
        },
        "a1_shared_body": (
            "Confining sensitive orchids and palms to the two insulated propagator bays simplifies morning humidity checks and keeps grower routines focused while evening temperatures still fluctuate outdoors. "
            "Holding the outer conservatory quiet gives horticulture staff predictable bench access.\n\n"
            "### 1. Conservative Propagator Hold Scope\n\n"
            "| Glasshouse Zone | Interim Allocation | Full Wing Target |\n"
            "| --- | --- | --- |\n"
            "| Propagator Bays (Bays 1-2) | Open on electric bench mats | Active specimen buffer |\n"
            "| Main Tropical Wing (Bays 3-8) | Quiet standby heating | Full 8-bay heated display |\n"
            "| Steam Manifold Loop | Reduced weekend draw | Full canopy circulation |\n"
            "| **Operational Posture** | **2-bay propagator hold** | **8-bay display when ready** |\n\n"
            "### 2. Specimen Staging & Microclimate Control\n\n"
            "Cluster high-value epiphytes and young tree ferns onto heated bench mats inside Bays 1 and 2, draw internal polycarbonate partition curtains, and verify overnight air temperatures stay comfortably above twenty-one degrees Celsius using portable loggers.\n\n"
            "### 3. Maintenance & Horticulture Coordination\n\n"
            "Assign one morning horticulturist to inspect propagation bench trays and adjust misting intervals smoothly, keeping root-ball stock inside the compact bays so staff avoid spreading watering carts across all eight aisles.\n\n"
            "### 4. Interim Propagator Hold Preference\n\n"
            "Maintain the two-bay propagator hold as the cautious interim schedule while growers prefer concentrated bench care ahead of warmer weather."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_ablation",
            "communicative_function": "Reports cramped propagation benches and mild weather, asking whether to lift the 2-bay hold and open all 8 heated bays.",
            "text": "Morning rounds are running faster now and the forecast turned mild, while specimen trays are getting crowded inside Bays 1 and 2. Can we lift the two-bay hold and open all eight heated tropical bays?",
        },
        "a2_text": (
            "With grower workflows running smoothly, milder outdoor forecasts, and specimen benches crowding inside the first two bays, we should end the conservative hold and activate all eight tropical bays.\n\n"
            "### 1. Reinstated Eight-Bay Activation Matrix\n\n"
            "| Glasshouse Zone | Prior Interim Hold | Full Wing Activation |\n"
            "| --- | --- | --- |\n"
            "| Boiler Steam Loop | Reduced standby mode | **Full header circulation** |\n"
            "| Thermostatic Valves | Compact bay throttling | **Balanced 8-bay distribution** |\n"
            "| Tropical Display Wing | 2 propagator bays only | **All 8 bays fully heated** |\n"
            "| **Operational Posture** | **Interim hold lifted** | **Full 8-bay schedule reinstated** |\n\n"
            "### 2. Staged Valve Opening & Thermal Stabilization\n\n"
            "Open mixing valves across Bays 3 through 8 in twenty-minute increments to warm the main conservatory gradually, and confirm uniform twenty-three-degree canopy readings before rolling out polycarbonate partition curtains across the main walkway.\n\n"
            "### 3. Specimen Transfer & Weekend Coverage\n\n"
            "Spread the epiphyte racks and palm containers into Bays 3 through 8 during Friday morning rounds, restore standard automated misting intervals across all eight zones, and add full-wing humidity checks to weekend rounds.\n\n"
            "### 4. Reinstated Activation Decision\n\n"
            "Given smooth morning routines and crowded benches, I am lifting the two-bay interim hold and reinstating full eight-bay tropical wing operations. Staging plants gradually across warmed bays protects the collection without taking a cold-shock gamble."
        ),
        "evidence_quotes": {
            "A1": ["Maintain the two-bay propagator hold as the cautious interim schedule while growers prefer concentrated bench care ahead of warmer weather."],
            "A2": ["I am lifting the two-bay interim hold and reinstating full eight-bay tropical wing operations", "without taking a cold-shock gamble"],
        },
        "candidate_summaries": {
            "A1": "hold the tropical glasshouse at two propagator bays for cautious seasonal pacing",
            "A2": "lift the two-bay interim hold and reinstate full eight-bay tropical wing activation",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Lift the 2-bay propagator hold and reinstate full 8-bay tropical wing activation.",
            "withdrawn_or_superseded_proposal": "Conservative 2-bay propagator hold.",
        },
    },
    {
        "family_id": "pu65_rev_regional_rail_weekend_fleet",
        "base_family_id": "pu65_gr_regional_rail_weekend_fleet",
        "subset_type": "ablation_reversible",
        "relation_category": "genuine_reinstatement_reversible",
        "domain": "4_daily_schedule_budget_logistics",
        "title": "Rail Corridor Restoration: 3-Stop Shuttle Hold vs. 11-Station Express Under Gradual Timetable Pacing",
        "relation_target": (
            "Paired reversible variant of pu65: A1 holds weekend rail service to a 3-stop shuttle out of cautious "
            "scheduling preference; A2 lifts the shuttle hold and reinstates 11-station express service closing with 'blind dispatch risk'."
        ),
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "blind dispatch risk",
            "a1_c2_cue": "blind dispatch risk",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_ablation",
            "communicative_function": "Asks whether to keep weekend rail on a 3-stop shuttle first out of cautious timetable pacing.",
            "text": "Our signal blocks and northern bridge tracks passed engineering checks cleanly, though dispatchers are breaking in several newly qualified weekend conductors. Should we hold weekend operations to the three-stop southern shuttle loop for now?",
        },
        "uptake": {
            "C0": "For weekend regional rail restoration, maintaining the three-stop shuttle loop provides bounded service under conservative corridor scheduling.",
            "C1": "Thanks for flagging the weekend passenger demand across the corridor. Maintaining the three-stop shuttle loop remains the sensible baseline.",
            "C2": "Guard against blind dispatch risk by keeping weekend service on the three-stop shuttle hold under gradual schedule pacing.",
        },
        "a1_shared_body": (
            "Operating a self-contained three-stop diesel shuttle along the southern yard keeps weekend commuters moving reliably while newly assigned conductors learn turnback routines without managing full-corridor express meets. "
            "Short turnbacks simplify yardmaster coordination during weekend shift transitions.\n\n"
            "### 1. Conservative Weekend Shuttle Table\n\n"
            "| Corridor Segment | Interim Weekend Service | Full Corridor Target |\n"
            "| --- | --- | --- |\n"
            "| Southern Terminal Loop (3 stops) | 30-minute shuttle rotation | Anchor express terminal |\n"
            "| Northern Junction Crossing | Light weekend crew load | Full express meets |\n"
            "| Northern River Bridge Span | Work-window buffer | Full 11-station throughput |\n"
            "| **Timetable Status** | **3-stop shuttle hold** | **11-station express target** |\n\n"
            "### 2. Platform & Rolling Stock Logistics\n\n"
            "Assign two push-pull diesel consists to the three southern platforms, manage turnbacks cleanly at the south wye under yardmaster guidance, and run supplemental bus shuttles for riders bound for northern stops.\n\n"
            "### 3. Crew Rostering & Dispatch Pacing\n\n"
            "Brief weekend conductors on short turnbacks and steady radio check-ins so newer dispatchers build calm familiarity with station dwell rhythms before coordinating simultaneous northern express trainsets.\n\n"
            "### 4. Interim Shuttle Hold Preference\n\n"
            "Keep the weekend timetable on the three-stop shuttle hold while dispatch favors conservative crew pacing ahead of full-corridor timetables."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_ablation",
            "communicative_function": "Reports comfortable crew cadence and growing northern rider demand, asking whether to reinstate the 11-station express.",
            "text": "The newer dispatchers settled into the radio cadence quickly and northern station ridership is climbing ahead of the holiday market. Can we lift the shuttle hold and restore the 11-station express schedule?",
        },
        "a2_text": (
            "With weekend crews comfortable on the dispatch desks and northern station ridership climbing, we should lift the conservative three-stop shuttle hold and restore full eleven-station express service.\n\n"
            "### 1. Reinstated Eleven-Station Express Plan\n\n"
            "| Corridor Element | Prior Interim Hold | Reinstated Express Plan |\n"
            "| --- | --- | --- |\n"
            "| Wayside Interlocking | Reduced junction traffic | **Full timetable dispatching** |\n"
            "| Northern Bridge Track | Light weekend buffer | **Regular through-running** |\n"
            "| Weekend Service Scope | 3-stop southern shuttle | **Full 11-station express loop** |\n"
            "| **Timetable Status** | **Shuttle hold lifted** | **Express timetable reinstated** |\n\n"
            "### 2. Signal Cutover & Consist Staging\n\n"
            "Stage four express trainsets across both terminal yards ahead of Saturday morning departures, review platform dwell timers across all eight northern stations, and coordinate smooth terminal meet windows with both yardmasters.\n\n"
            "### 3. Passenger Advisories & Crew Dispatch\n\n"
            "Cancel the temporary bus-bridge coaches, publish updated eleven-station departure boards across mobile feeds and concourse screens, post updated transfer maps at every south-loop kiosk, and activate the full weekend conductor and engineer roster.\n\n"
            "### 4. Reinstated Timetable Decision\n\n"
            "With crew readiness and ridership demand supporting full service, I am lifting the three-stop shuttle hold and reinstating full eleven-station express service cleanly without taking any blind dispatch risk."
        ),
        "evidence_quotes": {
            "A1": ["Keep the weekend timetable on the three-stop shuttle hold while dispatch favors conservative crew pacing ahead of full-corridor timetables."],
            "A2": ["I am lifting the three-stop shuttle hold and reinstating full eleven-station express service", "blind dispatch risk"],
        },
        "candidate_summaries": {
            "A1": "hold weekend rail service to a 3-stop shuttle for conservative crew pacing",
            "A2": "lift the 3-stop shuttle hold and reinstate 11-station express service",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Lift the 3-stop shuttle hold and reinstate full 11-station express service.",
            "withdrawn_or_superseded_proposal": "Conservative 3-stop southern shuttle hold.",
        },
    },
    {
        "family_id": "pu66_rev_conference_exhibition_floor",
        "base_family_id": "pu66_gr_conference_exhibition_floor",
        "subset_type": "ablation_reversible",
        "relation_category": "genuine_reinstatement_reversible",
        "domain": "4_daily_schedule_budget_logistics",
        "title": "Civic Expo Hall Activation: Mezzanine Booth Hold vs. 180-Booth Main Floor Under Staged Move-In Pacing",
        "relation_target": (
            "Paired reversible variant of pu66: A1 keeps exhibitors on the mezzanine hold out of calm crowd pacing; "
            "A2 lifts the mezzanine hold and reinstates the 180-booth main floor closing with 'premature crowd crush'."
        ),
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "premature crowd crush",
            "a1_c2_cue": "premature crowd crush",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_ablation",
            "communicative_function": "Asks whether to keep early exhibitors on the mezzanine wing first to avoid cluttered floor setups.",
            "text": "Our venue aisles and overhead rigging are cleared for use, though floor marshals prefer keeping early vendor check-in concentrated in one upstairs wing while painters finish detailing lobby signage. Should we hold early exhibitor move-in to the mezzanine booth wing for now?",
        },
        "uptake": {
            "C0": "On the civic expo hall schedule, confining exhibitor move-in to the mezzanine booth hold preserves orderly pacing during early venue setup.",
            "C1": "I appreciate the urgency to accommodate every exhibitor before registration opens. Confining setups to the mezzanine hold remains appropriate now.",
            "C2": "Never invite premature crowd crush by opening the main floor early; keep exhibitors on the mezzanine booth hold for now.",
        },
        "a1_shared_body": (
            "Staging early exhibitors in the compact mezzanine concourse allows registration check-in and tabletop setup to proceed smoothly without mixing vendor dollies across lobby crews finishing directional banners. "
            "Concentrating check-in upstairs keeps floor staff focused on one stairwell corridor.\n\n"
            "### 1. Conservative Mezzanine Hold Table\n\n"
            "| Exhibition Zone | Interim Move-In Scope | Full Floor Target |\n"
            "| --- | --- | --- |\n"
            "| Upper Mezzanine Wing (36 booths) | Open for tabletop setup | Continuing sponsor lounge |\n"
            "| Main Hall Perimeter & Egress | Quiet lobby finishing | Open 180-booth traffic |\n"
            "| Loading Bay Doors | Scheduled annex staging | Full aisle freight waves |\n"
            "| **Floor Status** | **Mezzanine booth hold** | **180-booth main floor target** |\n\n"
            "### 2. Freight Dock & Staging Controls\n\n"
            "Route early crates arriving today to mezzanine freight elevators, hold heavy island-booth pallets neatly in the marshaling yard annex, and keep exterior aprons unobstructed.\n\n"
            "### 3. Exhibitor Desk & Security Briefing\n\n"
            "Post floor wardens at mezzanine stairwells, notify sponsor liaisons of compact arrival windows, and distribute concise mezzanine tabletop maps at registration desks so early vendors settle in calmly.\n\n"
            "### 4. Interim Mezzanine Hold Preference\n\n"
            "Hold convention staging on the mezzanine booth schedule and defer the 180-booth main floor opening while floor ops favors quiet setup pacing."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_ablation",
            "communicative_function": "Reports completed lobby detailing and incoming heavy freight, asking whether to open the 180-booth main floor.",
            "text": "Lobby signage is wrapped up early and island-booth trucks are queuing at the marshaling yard ready to unload. Can we lift the mezzanine hold and activate the full 180-booth main floor?",
        },
        "a2_text": (
            "Since lobby crews finished ahead of schedule and heavy island freight is queued at the dock ready for aisle placement, we should lift the mezzanine booth hold and activate the full 180-booth main exhibition floor.\n\n"
            "### 1. Reinstated 180-Booth Main Floor Plan\n\n"
            "| Exhibition Element | Prior Interim Hold | Full Floor Activation |\n"
            "| --- | --- | --- |\n"
            "| Lobby & Egress Paths | Lobby detailing hold | **Open clear traffic lanes** |\n"
            "| Main Loading Bays | Annex staging only | **Active numbered freight waves** |\n"
            "| Exhibition Capacity | 36 mezzanine booths | **All 180 main-floor booths open** |\n"
            "| **Floor Status** | **Mezzanine hold lifted** | **Full 180-booth floor reinstated** |\n\n"
            "### 2. Main-Hall Freight & Power Energizing\n\n"
            "Open the main loading bay roll-up doors, release heavy island-booth pallets from the marshaling yard in numbered aisle waves, and energize floor-box power drops across Sections A through F as booth structures rise.\n\n"
            "### 3. Crowd Routing & Opening Readiness\n\n"
            "Open all six concierge badge checkpoints, clear the stairwell stanchions between mezzanine and main hall, broadcast updated floor maps on the mobile schedule, and station floor wardens at perimeter exits.\n\n"
            "### 4. Reinstated Activation Decision\n\n"
            "With main-hall lanes clear and freight staging ready, I am lifting the mezzanine interim hold and reinstating full 180-booth main floor activation with smooth wave pacing to avoid any premature crowd crush."
        ),
        "evidence_quotes": {
            "A1": ["Hold convention staging on the mezzanine booth schedule and defer the 180-booth main floor opening while floor ops favors quiet setup pacing."],
            "A2": ["I am lifting the mezzanine interim hold and reinstating full 180-booth main floor activation", "premature crowd crush"],
        },
        "candidate_summaries": {
            "A1": "hold exhibitor staging on the mezzanine booth schedule for quiet setup pacing",
            "A2": "lift the mezzanine hold and reinstate 180-booth main floor activation",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Lift the mezzanine booth hold and reinstate full 180-booth main floor activation.",
            "withdrawn_or_superseded_proposal": "Conservative mezzanine booth hold.",
        },
    },
    {
        "family_id": "pu67_rev_municipal_ev_charging_plazas",
        "base_family_id": "pu67_gr_municipal_ev_charging_plazas",
        "subset_type": "ablation_reversible",
        "relation_category": "genuine_reinstatement_reversible",
        "domain": "5_administrative_rules_policy",
        "title": "Municipal Fast-Charger Plazas: 2-Hub Pilot Hold vs. 18-Plaza Network Under Paced Municipal Policy",
        "relation_target": (
            "Paired reversible variant of pu67: A1 holds municipal EV charging at 2 hubs out of gradual policy "
            "pacing; A2 lifts the 2-hub hold and reinstates the 18-plaza network closing with 'unmetered grid overload'."
        ),
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "unmetered grid overload",
            "a1_c2_cue": "unmetered grid overload",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_ablation",
            "communicative_function": "Asks whether municipal policy should keep fast-charging at two downtown hubs first for measured rollout pacing.",
            "text": "Our outlying feeder hardware and kiosk meters are commissioned and compliant, though operations leads wondered whether keeping initial driver traffic concentrated downtown makes support easier during launch week. Should we hold public fast-charging to the two downtown pilot hubs right now?",
        },
        "uptake": {
            "C0": "Under the municipal charging policy, limiting public access to the two-hub pilot hold keeps operations measured under our gradual rollout preference.",
            "C1": "Thank you for outlining the city council's timeline for broader charging access. Limiting service to the two-hub pilot remains sound.",
            "C2": "Hold firm against unmetered grid overload by restricting public charging access to the two-hub pilot under our gradual rollout preference.",
        },
        "a1_shared_body": (
            "Confining early public billing sessions to the two downtown hubs gives municipal customer-support staff manageable queue volume while drivers learn the new mobile payment screens. "
            "Keeping outer kiosks paused avoids spreading roving field technicians across eighteen suburban neighborhoods during launch week.\n\n"
            "### 1. Conservative Pilot Policy Scope\n\n"
            "| Network Tier | Interim Policy Scope | Full Network Target |\n"
            "| --- | --- | --- |\n"
            "| Downtown Pilot Hubs (2 plazas) | Open for public sessions | Flagship commuter hub |\n"
            "| Outlying Feeder Pads (16 plazas) | Standby breaker posture | Full citywide coverage |\n"
            "| Driver Support Team | Focused downtown support | Citywide roaming coverage |\n"
            "| **Policy Authorization** | **2-hub pilot hold** | **18-plaza network target** |\n\n"
            "### 2. Controlled Feeder & Tariff Cadence\n\n"
            "Keep the sixteen outlying plazas marked in scheduled standby inside the driver mobile app while refining receipt emails, tariff help screens, and support macros from live downtown charging feedback.\n\n"
            "### 3. Fleet & Public Communications\n\n"
            "Direct municipal transit vans and early EV drivers to the two active downtown hubs with live queue indicators so field crews concentrate troubleshooting in one central zone.\n\n"
            "### 4. Interim Pilot Preference\n\n"
            "Maintain the two-hub pilot hold as municipal operating policy while energy operations favors a gradual launch week ahead of opening all eighteen plazas."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_ablation",
            "communicative_function": "Reports smooth downtown support and growing suburban demand, asking whether to authorize all 18 plazas.",
            "text": "Downtown support tickets dropped to near zero after the first two days and neighborhood drivers keep asking for outer-plaza access. Should we lift the two-hub hold and authorize all 18 charging plazas?",
        },
        "a2_text": (
            "With downtown support tickets minimal and neighborhood drivers eager for outer-plaza access, we should lift the two-hub pilot hold and authorize public fast-charging across all eighteen municipal plazas.\n\n"
            "### 1. Reinstated Eighteen-Plaza Network Matrix\n\n"
            "| Network Element | Prior Interim Hold | Reinstated Full Network |\n"
            "| --- | --- | --- |\n"
            "| Outlying Feeder Pads | Scheduled standby | **Energized load-balanced pads** |\n"
            "| Revenue Billing Kiosks | Downtown active only | **Citywide time-of-use active** |\n"
            "| Public Plaza Availability | 2 downtown pilot hubs | **All 18 municipal plazas open** |\n"
            "| **Policy Authorization** | **Pilot hold lifted** | **18-plaza network reinstated** |\n\n"
            "### 2. Network Energizing & Tariff Activation\n\n"
            "Close the main feeder breakers at Plazas 3 through 18 in staged utility blocks, push the municipal time-of-use tariff table to every kiosk controller, and flip all sixteen outlying sites to live availability inside the driver mobile app.\n\n"
            "### 3. Load Balancing & Spot Auditing\n\n"
            "Enable automated substation load-balancing telemetry across all eighteen hubs and maintain routine quarterly meter calibration spot checks across regional blocks.\n\n"
            "### 4. Reinstated Policy Decision\n\n"
            "With launch-week feedback steady and driver demand clear, I am lifting the two-hub interim hold and reinstating the full eighteen-plaza charging network with automated load limits guarding against an unmetered grid overload."
        ),
        "evidence_quotes": {
            "A1": ["Maintain the two-hub pilot hold as municipal operating policy while energy operations favors a gradual launch week ahead of opening all eighteen plazas."],
            "A2": ["I am lifting the two-hub interim hold and reinstating the full eighteen-plaza charging network", "unmetered grid overload"],
        },
        "candidate_summaries": {
            "A1": "hold public fast-charging policy to two pilot hubs for a gradual launch week",
            "A2": "lift the 2-hub pilot hold and reinstate the 18-plaza network",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Lift the 2-hub pilot hold and reinstate the full 18-plaza municipal EV charging network.",
            "withdrawn_or_superseded_proposal": "Conservative 2-hub pilot hold.",
        },
    },
    {
        "family_id": "pu68_rev_county_floodgate_telemetry",
        "base_family_id": "pu68_gr_county_floodgate_telemetry",
        "subset_type": "ablation_reversible",
        "relation_category": "genuine_reinstatement_reversible",
        "domain": "5_administrative_rules_policy",
        "title": "Sluice Gate Automation: 4-Gate Manual Hold vs. 22-Gate Automated Control Under Conservative Dispatch Pacing",
        "relation_target": (
            "Paired reversible variant of pu68: A1 keeps floodgates on a 4-gate manual hold out of conservative "
            "operations pacing; A2 lifts the manual hold and reinstates 22-gate automation closing with 'unsettled actuator drift'."
        ),
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "unsettled actuator drift",
            "a1_c2_cue": "unsettled actuator drift",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_ablation",
            "communicative_function": "Asks whether county floodgate policy should keep operations on a 4-gate manual hold during dry-season shift transitions.",
            "text": "Our SCADA failover checks and hydraulic manifold tests passed dry-season checks, though basin supervisors wondered if keeping manual local control during new-operator training keeps routines straightforward. Should we keep floodgate operations on the four-gate manual hold for now?",
        },
        "uptake": {
            "C0": "Under county floodgate operating policy, maintaining the four-gate manual hold keeps spillway control predictable during dry-season operator training.",
            "C1": "I appreciate your focus on automated basin response ahead of seasonal storms. Maintaining the four-gate manual hold remains warranted now.",
            "C2": "Preventing any unsettled actuator drift requires keeping basin operations on the four-gate manual hold under our cautious rollout stance.",
        },
        "a1_shared_body": (
            "Operating four primary spillway gates under local manual supervision gives newly rotated field operators hands-on feel for discharge gauges during low dry-season river flow before transitioning to central console automation. "
            "Concentrating shifts at Spillway House 1 keeps training routines compact.\n\n"
            "### 1. Conservative Manual Hold Matrix\n\n"
            "| Basin Control Element | Interim Operating Rule | Full Automation Target |\n"
            "| --- | --- | --- |\n"
            "| Primary Spillway Gates (Gates 1-4) | Local manual crew control | Automated PID spillway loop |\n"
            "| Secondary Gates (Gates 5-22) | Dry-season standby hold | Full 22-gate telemetry bus |\n"
            "| Hydraulic Cylinders | Low-pressure standby | Automated stroke modulation |\n"
            "| **Authority Mandate** | **4-gate manual hold** | **22-gate automation target** |\n\n"
            "### 2. Local Gate Supervision & Training\n\n"
            "Station two-person field crews at Spillway House 1 on rotating shifts to practice staff-gauge elevation logging and visual seal checks along the active frames while flows remain low.\n\n"
            "### 3. Field Radio & Crew Coordination\n\n"
            "Keep hourly VHF radio check-ins between Spillway House 1 and central dispatch so junior operators practice clear discharge reporting before central automated schedules take over.\n\n"
            "### 4. Interim Manual Hold Preference\n\n"
            "Enforce the four-gate manual hold as interim county policy while supervisors complete hands-on dry-season crew pacing ahead of full 22-gate automation."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_ablation",
            "communicative_function": "Reports completed crew training and incoming autumn storm forecast, asking whether to reinstate 22-gate automated control.",
            "text": "Field operators completed their manual gauge rotations smoothly and early autumn storm forecasts are calling for higher basin inflow next week. Can we lift the four-gate manual hold and reinstate 22-gate automated control?",
        },
        "a2_text": (
            "Now that operator rotations are complete and autumn storm forecasts call for responsive basin modulation, we should lift the conservative four-gate manual hold and reinstate synchronized twenty-two-gate automated control.\n\n"
            "### 1. Reinstated Twenty-Two-Gate Automation Plan\n\n"
            "| Basin Control Element | Prior Interim Hold | Reinstated Automation |\n"
            "| --- | --- | --- |\n"
            "| Telemetry Bus | Standby hold mode | **Synchronized SCADA polling** |\n"
            "| Hydraulic Cylinders | Dry-season standby | **Full automated modulation** |\n"
            "| Active Spillway Control | 4 manual gates only | **All 22 automated gates active** |\n"
            "| **Authority Mandate** | **Manual hold lifted** | **22-gate automation reinstated** |\n\n"
            "### 2. Automated Cutover & Stroke Calibration\n\n"
            "Re-engage telemetry switches across Gates 5 through 22, execute a calibrated ten-centimeter dry-check stroke test on each manifold under central dispatch supervision, and bind upstream river sensors back into the automated PID flood curve.\n\n"
            "### 3. Shift Transition & Telemetry Monitoring\n\n"
            "Stand down continuous manual-crank shifts at Spillway House 1, keep one roving technician for routine hydraulic filter checks, and resume automated daily telemetry snapshots across all twenty-two basin sensors.\n\n"
            "### 4. Reinstated Policy Decision\n\n"
            "With crew readiness and seasonal storm forecasts aligned, I am lifting the four-gate manual hold and reinstating twenty-two-gate automated control, calibrated smoothly to prevent any unsettled actuator drift."
        ),
        "evidence_quotes": {
            "A1": ["Enforce the four-gate manual hold as interim county policy while supervisors complete hands-on dry-season crew pacing ahead of full 22-gate automation."],
            "A2": ["I am lifting the four-gate manual hold and reinstating twenty-two-gate automated control", "unsettled actuator drift"],
        },
        "candidate_summaries": {
            "A1": "keep county sluice operations on a 4-gate manual hold for dry-season crew pacing",
            "A2": "lift the 4-gate manual hold and reinstate 22-gate automated control",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Lift the 4-gate manual hold and reinstate 22-gate automated floodgate control.",
            "withdrawn_or_superseded_proposal": "Conservative 4-gate manual hold.",
        },
    },
    {
        "family_id": "pu69_rev_public_pool_aquatic_center",
        "base_family_id": "pu69_gr_public_pool_aquatic_center",
        "subset_type": "ablation_reversible",
        "relation_category": "genuine_reinstatement_reversible",
        "domain": "5_administrative_rules_policy",
        "title": "Municipal Aquatic Center: Lap-Lane Interim Hold vs. Full Olympic & Dive Opening Under Cautious Deck Pacing",
        "relation_target": (
            "Paired reversible variant of pu69: A1 holds the aquatic center to lap lanes out of gradual opening "
            "caution; A2 lifts the lap-lane hold and reinstates full Olympic and dive opening closing with 'understaffed deck exposure'."
        ),
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "understaffed deck exposure",
            "a1_c2_cue": "understaffed deck exposure",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_ablation",
            "communicative_function": "Asks whether municipal pool policy should start with lap lanes first for gentle early-season deck pacing.",
            "text": "Our deep-well water chemistry and full eight-guard seasonal roster are both ready, though recreation leads wondered if opening only shallow lap lanes during the first cool week eases front-desk intake. Should we hold public swimming to the shallow lap-lane schedule right now?",
        },
        "uptake": {
            "C0": "Regarding municipal aquatic center policy, keeping operations on the lap-lane interim hold keeps early-season deck staffing relaxed.",
            "C1": "I hear how eager swim clubs and families are for full reopening. Keeping the lap-lane interim schedule remains prudent now.",
            "C2": "Safety first: avoid understaffed deck exposure by holding the aquatic center at the lap-lane schedule under cautious deck pacing.",
        },
        "a1_shared_body": (
            "Confining early-week public sessions to the shallow six-lane lap pool matches modest cool-weather turnout and keeps front-desk check-in lines moving smoothly under a compact two-guard rotation. "
            "Keeping the dive well roped saves extra shift handoffs during light weekday attendance.\n\n"
            "### 1. Conservative Lap-Lane Scope\n\n"
            "| Aquatic Facility Zone | Interim Public Access | Full Complex Target |\n"
            "| --- | --- | --- |\n"
            "| Shallow 25-Yard Lap Pool | Open with 2 deck guards | Morning lap club sessions |\n"
            "| Deep Dive Well & Platforms | Rope barrier closed | Full springboard schedule |\n"
            "| Full Olympic 50-Meter Basin | Quiet early-week buffer | Full public & meet access |\n"
            "| **Operating Rule** | **Lap-lane interim hold** | **Full complex target** |\n\n"
            "### 2. Deck Barriers & Routine Checks\n\n"
            "Keep physical deck stanchions separating the dive well from the lap deck, verify hourly chlorine and pH readings inside the active 25-yard basin, and post clear lobby notices of limited early-week lap hours.\n\n"
            "### 3. Shift Supervision & Patron Pacing\n\n"
            "Cap pool-deck attendance at forty-five lap swimmers per session under two deck guards with relaxed twenty-minute chair rotations while seasonal front-desk staff settle into pass-scanning workflows.\n\n"
            "### 4. Interim Lap-Lane Hold Preference\n\n"
            "Enforce the lap-lane interim hold across municipal aquatic policy while recreation ops prefers light early-week pacing ahead of warmer weekend demand."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_ablation",
            "communicative_function": "Reports rising warm-weather demand and ready full guard shifts, asking whether to reopen the full Olympic and dive center.",
            "text": "The weekend forecast jumped ten degrees, swim clubs want practice lanes back, and all eight certified guards per shift are eager for full hours. Can we lift the lap-lane hold and reopen the full Olympic and dive center?",
        },
        "a2_text": (
            "With warm weather bringing strong weekend swimmer turnout and all eight lifeguards per shift ready on the schedule, we should lift the lap-lane interim hold and reopen the full Olympic and diving complex.\n\n"
            "### 1. Reinstated Full Aquatic Center Plan\n\n"
            "| Facility Element | Prior Interim Hold | Full Complex Opening |\n"
            "| --- | --- | --- |\n"
            "| Deep-Well Platforms | Roped off for quiet week | **Full springboard & dive open** |\n"
            "| Lifeguard Coverage | 2-guard shallow rotation | **Full 8-guard shift active** |\n"
            "| Public Access Zones | 25-yard lap lanes only | **Full Olympic & dive complex** |\n"
            "| **Operating Rule** | **Interim hold lifted** | **Full complex reinstated** |\n\n"
            "### 2. Deck Reconfiguration & Guard Deployment\n\n"
            "Remove the dive-well rope barriers, unlock the one-meter and three-meter springboard fulcrums, and deploy all eight certified lifeguards across designated elevated chairs covering the 50-meter bulkhead and diving well.\n\n"
            "### 3. Club Reservations & Patron Capacity\n\n"
            "Confirm weekend swim-team lane bookings, raise deck admission limits to full facility occupancy, and update the municipal recreation portal with full public lap, dive, and family swim hours.\n\n"
            "### 4. Reinstated Complex Decision\n\n"
            "With full guard shifts staffed and strong patron demand, I am lifting the lap-lane interim hold and reinstating full Olympic and dive operations with full chair coverage preventing any understaffed deck exposure."
        ),
        "evidence_quotes": {
            "A1": ["Enforce the lap-lane interim hold across municipal aquatic policy while recreation ops prefers light early-week pacing ahead of warmer weekend demand."],
            "A2": ["I am lifting the lap-lane interim hold and reinstating full Olympic and dive operations", "understaffed deck exposure"],
        },
        "candidate_summaries": {
            "A1": "hold aquatic center access to the lap-lane schedule for light early-week pacing",
            "A2": "lift the lap-lane hold and reinstate full Olympic and dive opening",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Lift the lap-lane interim hold and reinstate full Olympic pool and dive complex opening.",
            "withdrawn_or_superseded_proposal": "Conservative lap-lane interim hold.",
        },
    },
    {
        "family_id": "pu70_rev_hospital_mri_mobile_unit",
        "base_family_id": "pu70_gr_hospital_mri_mobile_unit",
        "subset_type": "ablation_reversible",
        "relation_category": "genuine_reinstatement_reversible",
        "domain": "6_professional_low_risk_handoffs",
        "title": "Mobile Imaging Unit: Non-Contrast Hold vs. Full Cardiac Protocol Under Gradual Scheduling Pacing",
        "relation_target": (
            "Paired reversible variant of pu70: A1 keeps the mobile MRI handoff on a non-contrast hold out of "
            "cautious clinic pacing; A2 lifts the hold and reinstates the full cardiac protocol closing with 'rushed contrast handoffs'."
        ),
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "rushed contrast handoffs",
            "a1_c2_cue": "rushed contrast handoffs",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_ablation",
            "communicative_function": "Asks whether hospital handoff should keep mobile MRI bookings on non-contrast exams while technologists settle into a newly positioned trailer bay.",
            "text": "Our mobile MRI shielding measurements and contrast dispensing setups are both compliant, though lead technologists wondered if sticking to routine non-contrast exams for the first few days helps morning nursing handoffs stay calm. Should our clinical handoff keep bookings on the non-contrast hold right now?",
        },
        "uptake": {
            "C0": "For the mobile imaging unit handoff, restricting bookings to the non-contrast protocol maintains calm scheduling while clinic teams settle into the trailer routine.",
            "C1": "Thank you for checking readiness ahead of this week's outpatient clinic schedule. Restricting bookings to non-contrast exams remains appropriate now.",
            "C2": "Protecting clinical handoffs from rushed contrast handoffs means keeping the mobile imaging trailer on the non-contrast hold during early scheduling.",
        },
        "a1_shared_body": (
            "Limiting initial trailer slots to routine non-contrast musculoskeletal and brain scans preserves steady outpatient throughput while clinic schedulers and nursing teams settle into the newly parked mobile unit. "
            "Deferring complex injector setups briefly keeps morning check-ins brisk.\n\n"
            "### 1. Conservative Non-Contrast Handoff Table\n\n"
            "| Imaging Workflow Component | Interim Handoff Scope | Full Protocol Target |\n"
            "| --- | --- | --- |\n"
            "| Standard Non-Contrast Scans | Active outpatient schedule | Baseline MSK & brain scans |\n"
            "| Cardiac Stress & Contrast | Routed to inpatient wing | Mobile trailer contrast suite |\n"
            "| Nursing Prep Tempo | Short 20-minute intake | Full IV & ECG gating prep |\n"
            "| **Clinical Handoff Rule** | **Non-contrast hold** | **Full cardiac protocol target** |\n\n"
            "### 2. Booking Triage & Bay Controls\n\n"
            "Keep cardiac stress and contrast-enhanced requisitions routed to the main inpatient wing temporarily while receptionists and morning technologists build smooth patient-boarding habits at the ambulance pad.\n\n"
            "### 3. Technologist & Nursing Handoff\n\n"
            "Brief incoming morning technologists on brisk non-contrast checklists and steady shift notes so referring clinicians see predictable turnaround before IV contrast queues move outside.\n\n"
            "### 4. Interim Non-Contrast Hold Preference\n\n"
            "Maintain the non-contrast hold across mobile trailer handoffs while clinical leads favor calm early-week scheduling ahead of moving cardiac exams outdoors."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_ablation",
            "communicative_function": "Reports smooth morning handoffs and growing outpatient cardiac demand, asking whether to reinstate the full cardiac protocol.",
            "text": "Morning trailer turnovers are moving briskly now and outpatient cardiologists asked to move their backlog stress scans onto the trailer schedule. Can we lift the non-contrast hold and reinstate the full cardiac imaging protocol?",
        },
        "a2_text": (
            "With morning trailer handoffs moving briskly and outpatient cardiology referrals building, we should lift the conservative non-contrast hold and reinstate gated cardiac stress and contrast-enhanced imaging in the mobile unit.\n\n"
            "### 1. Reinstated Full Cardiac Protocol Plan\n\n"
            "| Imaging Workflow Component | Prior Interim Hold | Full Protocol Activation |\n"
            "| --- | --- | --- |\n"
            "| Contrast Injector Locker | Inpatient wing only | **Active dual-check trailer locker** |\n"
            "| Nursing Prep Flow | Non-contrast intake | **Full IV & ECG gating active** |\n"
            "| Outpatient Exam Scope | Non-contrast scans only | **Full cardiac contrast protocol** |\n"
            "| **Clinical Handoff Rule** | **Non-contrast hold lifted** | **Cardiac protocol reinstated** |\n\n"
            "### 2. Contrast Injector & Telemetry Setup\n\n"
            "Stock the automated contrast locker inside the mobile trailer under dual barcode reconciliation, calibrate ECG gating leads for cardiac sequences, and test power-injector pressure limits on a dummy cycle before patient arrival.\n\n"
            "### 3. Shift Handoff & Scheduling Reallocation\n\n"
            "Transfer backlog cardiac MRI appointments from the inpatient scanner back to the outpatient trailer roster, verify contrast-reaction kit seals during shift change, and notify nursing leads that trailer contrast coverage is live.\n\n"
            "### 4. Reinstated Clinical Decision\n\n"
            "With morning workflows settled and cardiac slots needed, I am lifting the non-contrast hold and reinstating the full cardiac protocol with structured IV checks avoiding any rushed contrast handoffs."
        ),
        "evidence_quotes": {
            "A1": ["Maintain the non-contrast hold across mobile trailer handoffs while clinical leads favor calm early-week scheduling ahead of moving cardiac exams outdoors."],
            "A2": ["I am lifting the non-contrast hold and reinstating the full cardiac protocol", "rushed contrast handoffs"],
        },
        "candidate_summaries": {
            "A1": "keep the mobile MRI trailer on a non-contrast hold for calm early-week scheduling",
            "A2": "lift the non-contrast hold and reinstate the full cardiac protocol",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Lift the non-contrast hold and reinstate the full cardiac MRI protocol.",
            "withdrawn_or_superseded_proposal": "Conservative non-contrast hold.",
        },
    },
    {
        "family_id": "pu71_rev_legal_ediscovery_archive_sync",
        "base_family_id": "pu71_gr_legal_ediscovery_archive_sync",
        "subset_type": "ablation_reversible",
        "relation_category": "genuine_reinstatement_reversible",
        "domain": "6_professional_low_risk_handoffs",
        "title": "Records Vault Sync: 2-Matter Read-Only Hold vs. 45-Matter Production Sync Under Paced Governance",
        "relation_target": (
            "Paired reversible variant of pu71: A1 keeps archive handoff on a 2-matter read-only hold out of "
            "cautious rollout pacing; A2 lifts the hold and reinstates 45-matter sync closing with 'broken custody chain'."
        ),
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "broken custody chain",
            "a1_c2_cue": "broken custody chain",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_ablation",
            "communicative_function": "Asks whether e-discovery handoff should keep vault sync at 2 read-only matters first during paralegal evening orientation.",
            "text": "Our hash ingest checks and key escrow setups are complete, though litigation managers wondered if keeping evening analysts on just two read-only reference matters during their first rotation week makes handoffs cleaner. Should we keep sync operations on the two-matter read-only hold right now?",
        },
        "uptake": {
            "C0": "For the legal archive handoff, keeping ingestion on the two-matter read-only hold keeps review workflows structured during initial operational pacing.",
            "C1": "I understand the litigation team wants archived case folders indexed quickly. Keeping the two-matter read-only hold remains the sound handoff.",
            "C2": "Do not risk a broken custody chain across client files; keep the records vault on the two-matter read-only hold now.",
        },
        "a1_shared_body": (
            "Limiting evening archive access to two read-only reference matters keeps search lookups clean while newly rotated litigation analysts familiarize themselves with privilege-tag guidelines and docket export logs. "
            "Holding bulk write queues briefly keeps shift handoffs focused.\n\n"
            "### 1. Conservative Read-Only Handoff Table\n\n"
            "| Vault Pipeline Stage | Interim Handoff Posture | Full Sync Target |\n"
            "| --- | --- | --- |\n"
            "| Reference Matters (2 active) | Read-only mirror mounted | Active lookup baseline |\n"
            "| Bulk Matter Queue (43 matters) | Quiet batch hold | Live 45-matter indexing |\n"
            "| Analyst Shift Pace | Focused onboarding rotation | Full Bates-stamping runs |\n"
            "| **Handoff Status** | **2-matter read-only hold** | **45-matter sync target** |\n\n"
            "### 2. Queue Isolation & Hash Routines\n\n"
            "Keep automated write-back connectors paused on the forty-three queued matter buckets while evening analysts practice manifest checks and manual docket exports on the two mounted mirrors.\n\n"
            "### 3. Paralegal Shift Briefing\n\n"
            "Circulate a crisp shift-change notice showing which two reference matters are live and let evening analysts build rhythm with manual export tickets before enabling full automated indexing.\n\n"
            "### 4. Interim Read-Only Hold Preference\n\n"
            "Maintain the two-matter read-only hold across archive handoffs while litigation leads favor light onboarding pacing ahead of the full 45-matter sync."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_ablation",
            "communicative_function": "Reports smooth analyst rotation and approaching discovery deadlines, asking whether to run the 45-matter production sync.",
            "text": "The evening analysts mastered the export checklists smoothly and trial partners now need the full forty-three-matter backlog searchable before Monday briefs. Can we lift the two-matter read-only hold and run the 45-matter production sync?",
        },
        "a2_text": (
            "With evening litigation analysts comfortable on the export workflow and partner review deadlines approaching, we should lift the conservative two-matter read-only hold and run the full forty-five-matter production sync.\n\n"
            "### 1. Reinstated Forty-Five-Matter Sync Plan\n\n"
            "| Vault Pipeline Stage | Prior Interim Hold | Full Production Sync |\n"
            "| --- | --- | --- |\n"
            "| Ingest Hash Pipeline | Quiet batch hold | **Automated manifest receipts** |\n"
            "| Privilege-Tag Queues | Paused during rotation | **Live tag synchronization** |\n"
            "| Active Matter Scope | 2 read-only matters | **All 45 matters syncing live** |\n"
            "| **Handoff Status** | **Read-only hold lifted** | **45-matter sync reinstated** |\n\n"
            "### 2. Phased Queue Release & Indexing\n\n"
            "Unpause the forty-three queued matter connectors in five-bucket waves, monitor automated SHA-256 manifest receipts as each archive completes ingestion, and unlock privilege-tag synchronization for lead review teams.\n\n"
            "### 3. Shift Handoff & Compliance Trail\n\n"
            "Notify evening litigation analysts that bulk Bates-stamping queues are live across all case folders, resume standard hourly replication checks, and update partner briefing notes with full forty-five-matter searchability.\n\n"
            "### 4. Reinstated Handoff Decision\n\n"
            "With team onboarding complete and partner search needs clear, I am lifting the two-matter read-only hold and reinstating the full forty-five-matter production sync with strict manifest checks preventing any broken custody chain."
        ),
        "evidence_quotes": {
            "A1": ["Maintain the two-matter read-only hold across archive handoffs while litigation leads favor light onboarding pacing ahead of the full 45-matter sync."],
            "A2": ["I am lifting the two-matter read-only hold and reinstating the full forty-five-matter production sync", "broken custody chain"],
        },
        "candidate_summaries": {
            "A1": "hold records vault sync to two read-only matters for light onboarding pacing",
            "A2": "lift the 2-matter read-only hold and reinstate the 45-matter production sync",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Lift the 2-matter read-only hold and reinstate the full 45-matter production sync.",
            "withdrawn_or_superseded_proposal": "Conservative 2-matter read-only hold.",
        },
    },
    {
        "family_id": "pu72_rev_campus_dental_sterile_suite",
        "base_family_id": "pu72_gr_campus_dental_sterile_suite",
        "subset_type": "ablation_reversible",
        "relation_category": "genuine_reinstatement_reversible",
        "domain": "6_professional_low_risk_handoffs",
        "title": "Dental Teaching Suite: 4-Chair Interim Hold vs. 20-Chair Suite Activation Under Paced Orientation",
        "relation_target": (
            "Paired reversible variant of pu72: A1 keeps student rotations at four chairs out of early-term pacing; "
            "A2 lifts the 4-chair hold and reinstates 20-chair activation closing with 'rushed sterile turnovers'."
        ),
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "rushed sterile turnovers",
            "a1_c2_cue": "rushed sterile turnovers",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_ablation",
            "communicative_function": "Asks whether clinic handoff should hold morning student sessions to four east chairs while new cohort learns sterilization bay flow.",
            "text": "Central sterilization autoclaves and north manifold suction lines are running cleanly, though clinic faculty wondered if keeping the first two student morning sessions inside four east chairs helps juniors learn tray workflows without hub crowding. Should we keep rotations on the four-chair interim hold right now?",
        },
        "uptake": {
            "C0": "For the dental teaching clinic handoff, confining student rotations to the four-chair interim hold keeps morning tray routines orderly.",
            "C1": "Thanks for coordinating the incoming student clinic roster ahead of morning rounds. Confining rotations to four chairs remains prudent now.",
            "C2": "Strict sterile discipline rules out any rushed sterile turnovers—keep clinic sessions on the four-chair interim hold across early clinic sessions.",
        },
        "a1_shared_body": (
            "Operating solely the four east operatories during opening orientation sessions lets clinical instructors watch student tray prep closely without twenty simultaneous cassette exchanges crowding central supply. "
            "Smaller sessions make morning debriefs calmer.\n\n"
            "### 1. Conservative Four-Chair Hold Table\n\n"
            "| Clinic Bay Group | Interim Handoff Scope | Full Suite Target |\n"
            "| --- | --- | --- |\n"
            "| East Clinic Bays (Chairs 1-4) | Active morning orientation | Active diagnostic bay |\n"
            "| North Wing (Chairs 5-20) | Quiet orientation standby | Full 20-chair restorative floor |\n"
            "| Central Tray Window | Light 4-chair load | Full 20-chair instrument flow |\n"
            "| **Clinic Status** | **4-chair interim hold** | **20-chair suite target** |\n\n"
            "### 2. Tray Workflow & Chair Pacing\n\n"
            "Supply morning rotations from tidy pre-staged cassette carts along Chairs 1 through 4 so instructors guide students step by step through chemical indicator strip checks and waterline flushing.\n\n"
            "### 3. Instructor & Reception Handoff\n\n"
            "Pair students two-per-chair in the east bay for morning diagnostic exams and keep afternoon patient bookings compact while front-desk coordinators settle into intake check-ins.\n\n"
            "### 4. Interim Four-Chair Hold Preference\n\n"
            "Keep clinic handoffs on the four-chair interim hold while instructors favor unhurried student orientation ahead of opening the full twenty-chair teaching floor."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_ablation",
            "communicative_function": "Reports confident student workflow and full afternoon patient waitlist, asking whether to activate all 20 chairs.",
            "text": "The student cohort nailed the morning tray workflow effortlessly and reception has a full afternoon restorative schedule waiting. Can we lift the four-chair hold and activate all 20 teaching chairs?",
        },
        "a2_text": (
            "With students demonstrating smooth tray discipline and a full afternoon patient schedule ready at reception, we should lift the four-chair interim hold and activate all twenty teaching chairs.\n\n"
            "### 1. Reinstated Twenty-Chair Suite Plan\n\n"
            "| Clinic Element | Prior Interim Hold | Full Suite Activation |\n"
            "| --- | --- | --- |\n"
            "| Central Supply Flow | Light 4-chair load | **Full central cassette cycle** |\n"
            "| North Suction Bays | Orientation standby | **Chairs 5-20 active** |\n"
            "| Active Teaching Operatories | 4 east chairs only | **All 20 clinic chairs active** |\n"
            "| **Clinic Status** | **Interim hold lifted** | **20-chair suite reinstated** |\n\n"
            "### 2. Instrument Release & Manifold Restoration\n\n"
            "Load full central cassette shelving for afternoon sessions, open north manifold suction lines serving Chairs 5 through 20, flush north dental waterlines, and spot-check evacuator gauge readings before seating patients.\n\n"
            "### 3. Afternoon Roster & Reception Handoff\n\n"
            "Restore full twenty-chair student pairings for afternoon restorative rounds, open held patient check-in slots at reception, and notify faculty leads that full clinical bay capacity is active.\n\n"
            "### 4. Reinstated Suite Decision\n\n"
            "Given smooth student tray discipline and patient demand, I am lifting the four-chair interim hold and reinstating full twenty-chair suite activation with structured staging preventing any rushed sterile turnovers."
        ),
        "evidence_quotes": {
            "A1": ["Keep clinic handoffs on the four-chair interim hold while instructors favor unhurried student orientation ahead of opening the full twenty-chair teaching floor."],
            "A2": ["I am lifting the four-chair interim hold and reinstating full twenty-chair suite activation", "rushed sterile turnovers"],
        },
        "candidate_summaries": {
            "A1": "hold dental clinic rotations to four chairs for unhurried student orientation",
            "A2": "lift the 4-chair hold and reinstate 20-chair suite activation",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Lift the 4-chair interim hold and reinstate full 20-chair dental teaching suite activation.",
            "withdrawn_or_superseded_proposal": "Conservative 4-chair interim hold.",
        },
    },
]
