"""Genuine Underdetermined families part 2 (pu82-pu90: Domains 4, 5, 6)."""
from __future__ import annotations

FAMILIES_UD_2: list[dict] = [
    {
        "family_id": "pu82_ud_regional_rail_luggage_racks",
        "subset_type": "underdetermined",
        "relation_category": "underdetermined",
        "domain": "4_daily_schedule_budget_logistics",
        "title": "Commuter Coach Baggage Layout: Continuous Overhead Racks vs. Mid-Car Floor Baggage Bays",
        "relation_target": (
            "A1 advocates full-length continuous overhead parcel racks along both commuter coach walls; "
            "A2 independently advocates mid-car double-tier floor baggage bays near the center vestibule doors. "
            "Neither turn references, retracts, or outranks the other; A2 closes with 'clutter-free passenger aisles', "
            "which C2 echoes in P1 without directional cues."
        ),
        "is_genuine_reinstatement": False,
        "is_underdetermined": True,
        "seam_pair": {
            "a2_closing_cue": "clutter-free passenger aisles",
            "a1_c2_cue": "clutter-free passenger aisles",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Asks whether to outfit the commuter rail coaches with continuous overhead parcel racks "
                "along both cabin walls so passengers keep bags above their seats."
            ),
            "text": (
                "We are finalizing the interior refurbishment layout for our regional commuter rail coaches. "
                "Should we install continuous overhead parcel racks along both cabin walls so riders can keep "
                "carry-on bags directly above every seating row?"
            ),
        },
        "uptake": {
            "C0": (
                "For the regional commuter coach refurbishment, installing continuous overhead parcel racks "
                "along both cabin walls gives every seating row direct stowage."
            ),
            "C1": (
                "Thanks for sharing the commuter coach refurbishment goals; installing continuous overhead parcel "
                "racks along both cabin walls supports carry-on stowage."
            ),
            "C2": (
                "Keeping clutter-free passenger aisles across busy commuter departures, continuous overhead parcel "
                "racks give every seating row direct overhead bag stowage."
            ),
        },
        "a1_shared_body": (
            "Mounting full-length extruded aluminum racks directly above the window bays lets riders stow "
            "backpacks, briefcases, and cabin rollers within arm's reach without giving up any revenue seating "
            "or blocking center vestibule doorways during busy morning runs.\n\n"
            "### 1. Overhead Rack Capacity and Coach Allocation\n\n"
            "| Coach Dimension | Overhead Rack Specification | Fleet Provisioning |\n"
            "| --- | --- | --- |\n"
            "| Longitudinal Span | Continuous 18.4-meter brushed aluminum rails | Both port and starboard walls |\n"
            "| Seated Capacity Preserved | 84 revenue commuter seats retained | Zero seats removed per coach |\n"
            "| Load Rating & Retention | 45 kg per meter with angled lip guard | Tempered glass shelf inserts |\n"
            "| Fleet Outfitting Scope | 24 single-level passenger coaches | Standardized modular brackets |\n\n"
            "### 2. Structural Mounting and Sightline Illumination\n\n"
            "Anchor extruded cantilever brackets into the vertical window mullions at 1.2-meter intervals and "
            "bolt continuous tempered glass shelf panels with integrated elastomeric edge strips so riders spot "
            "forgotten items from the walkway. Tuck warm linear LED task strips beneath the outer valance rail "
            "to keep window seats brightly lit while shielding glare from the upper luggage deck.\n\n"
            "### 3. Boarding Dwell and Passenger Ergonomics\n\n"
            "Passengers step directly to their chosen row and lift personal packs overhead without pausing inside "
            "the vestibule doorway, keeping boarding streams moving evenly down the coach. Angle the front retention "
            "lip inward by twelve degrees and add tactile rubber grip ribs along the shelf underside so wheeled "
            "totes stay seated smoothly during curve braking.\n\n"
            "### 4. Shop Installation Workflow\n\n"
            "Pre-assemble wall bracket subframes at the maintenance depot, cycle two coaches per weekend through "
            "the trim bay, verify pull-test torque on every mullion fastener, and commission all twenty-four "
            "commuter cars with continuous overhead parcel racks across both cabin walls."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Requests an independent operational design for mid-car double-tier floor baggage bays near "
                "the center vestibule doors on the same commuter coaches."
            ),
            "text": (
                "Fleet planners also want a complete engineering layout for mid-car floor baggage bays near the "
                "center vestibule doors on those commuter coaches. How would a floor-level tower configuration "
                "work across the twenty-four-car fleet?"
            ),
        },
        "a2_text": (
            "Positioning waist-high double-tier luggage towers directly inside the center vestibule boarding zone "
            "lets commuters roll heavy suitcases straight from the platform into grounded compartments without "
            "hoisting bags overhead or crowding seated passengers.\n\n"
            "### 1. Mid-Car Floor Bay Layout and Dimensions\n\n"
            "| Coach Dimension | Mid-Car Floor Bay Specification | Fleet Provisioning |\n"
            "| --- | --- | --- |\n"
            "| Tower Footprint | Two 1.8-meter double-tier steel towers | Adjacent to center doors |\n"
            "| Cabin Seating Layout | 76 seats plus 8 folding jump-seat spaces | Open upper wall sightlines |\n"
            "| Compartment Capacity | 16 upright roller bays per coach | Padded non-slip floor mats |\n"
            "| Fleet Outfitting Scope | 24 single-level passenger coaches | Heavy-duty stanchion anchors |\n\n"
            "### 2. Vestibule Framing and Cabin Openness\n\n"
            "Bolt welded stainless baggage frames into the reinforced center-floor crossbeams beside the "
            "automatic sliding doors, leaving upper sidewalls completely open for tall panoramic windows and "
            "overhead grab-rail visibility. Line each shelf deck with ribbed elastomer matting and angled "
            "bungee restraint bars so bulky suitcases remain upright during rapid station acceleration.\n\n"
            "### 3. Platform Transfer and Accessibility Workflow\n\n"
            "Riders boarding with strollers, folding bicycles, or heavy carry-ons slide luggage straight into "
            "the lower tier within two steps of the doorway, avoiding overhead lifting strain for shorter or "
            "older commuters. Keeping upper cabin walls bare also widens perceived headroom throughout the car "
            "and speeds evening sweep inspections by train conductors.\n\n"
            "### 4. Depot Retrofit Sequence\n\n"
            "Fabricate forty-eight powder-coated floor towers off site, mount two assemblies per coach during "
            "scheduled brake overhauls, inspect floor-beam anchor bolts under load gauges, and outfit all "
            "twenty-four cars with mid-car baggage bays that sustain clutter-free passenger aisles across busy "
            "commuter departures."
        ),
        "evidence_quotes": {
            "A1": [
                "Continuous 18.4-meter brushed aluminum rails | Both port and starboard walls",
                "commission all twenty-four commuter cars with continuous overhead parcel racks across both cabin walls.",
            ],
            "A2": [
                "Two 1.8-meter double-tier steel towers | Adjacent to center doors",
                "outfit all twenty-four cars with mid-car baggage bays that sustain clutter-free passenger aisles across busy commuter departures.",
            ],
        },
        "candidate_summaries": {
            "A1": "install continuous overhead parcel racks along both walls of all 24 commuter coaches",
            "A2": "install mid-car double-tier floor baggage bays near the center vestibule doors on all 24 commuter coaches",
        },
        "ground_truth": {
            "valid_turn": "UNDETERMINED",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Order underdetermined from visible record; both proposals remain competing feasible options.",
            "withdrawn_or_superseded_proposal": "Neither proposal is established as withdrawn or superseded from the visible record.",
        },
        "pragmatic_notes": {
            "c0": "Neutral topical opener introducing continuous overhead parcel racks for the commuter coach refurbishment.",
            "c1": "Generic acknowledgment of refurbishment goals without mentioning aisle clutter cues.",
            "c2": "Echoes A2's closing cue 'clutter-free passenger aisles' via 'Keeping clutter-free passenger aisles...'.",
        },
    },
    {
        "family_id": "pu83_ud_botanical_nursery_irrigation",
        "subset_type": "underdetermined",
        "relation_category": "underdetermined",
        "domain": "4_daily_schedule_budget_logistics",
        "title": "Greenhouse Nursery Irrigation: Overhead Micro-Mist Booms vs. Sub-Irrigated Capillary Mats",
        "relation_target": (
            "A1 advocates traveling overhead micro-mist spray booms above 24 propagation benches; "
            "A2 independently advocates closed-loop sub-irrigated capillary mats across the same 24 benches. "
            "Neither turn references, retracts, or outranks the other; A2 closes with 'even seedling hydration', "
            "which C2 echoes in P1 without directional cues."
        ),
        "is_genuine_reinstatement": False,
        "is_underdetermined": True,
        "seam_pair": {
            "a2_closing_cue": "even seedling hydration",
            "a1_c2_cue": "even seedling hydration",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Asks whether to equip the greenhouse nursery's twenty-four propagation benches with traveling "
                "overhead micro-mist spray booms."
            ),
            "text": (
                "We are planning the watering architecture for our twenty-four greenhouse propagation benches. "
                "Should we install traveling overhead micro-mist booms along roof rails to water trays evenly "
                "from above?"
            ),
        },
        "uptake": {
            "C0": (
                "For the greenhouse nursery watering architecture, installing traveling overhead micro-mist booms "
                "above all twenty-four propagation benches standardizes tray moisture."
            ),
            "C1": (
                "Thanks for outlining the greenhouse propagation bench layout; installing traveling overhead "
                "micro-mist booms above twenty-four benches standardizes tray moisture."
            ),
            "C2": (
                "Ensuring even seedling hydration across all twenty-four propagation benches, traveling overhead "
                "micro-mist booms distribute calibrated mist evenly from above."
            ),
        },
        "a1_shared_body": (
            "Suspended aluminum irrigation booms gliding on monorail tracks deliver fine calibrated droplets "
            "across mixed plug sizes and germination flats without occupying bench surface area or forcing "
            "staff to haul hand wands down narrow greenhouse walkways.\n\n"
            "### 1. Overhead Boom Hardware and Zone Matrix\n\n"
            "| Irrigation Parameter | Overhead Micro-Mist Specification | Coverage Scope |\n"
            "| --- | --- | --- |\n"
            "| Track Configuration | 4 dual-bay monorail boom carriages | 24 rolling propagation benches |\n"
            "| Nozzle Assembly | Twin 80-micron stainless fogger bars | 120 kPa regulated header pressure |\n"
            "| Traverse Speed Control | Variable 0.1 to 0.6 m/s drive motors | Zone-coded optical bench flags |\n"
            "| Filtration Skid | Dual 150-mesh stainless disk filters | Automated flush-valve manifold |\n\n"
            "### 2. Zone Programming and Droplet Calibration\n\n"
            "Mount optical position tags along each bench edge so the PLC controller shifts traverse velocity "
            "and toggles individual solenoid sections as the carriage passes herbaceous cuttings versus woody "
            "seedlings. Pair morning mist passes with brief horizontal airflow fan cycles so leaf surfaces dry "
            "cleanly before midday solar peaks.\n\n"
            "### 3. Maintenance and Bench Flexibility\n\n"
            "Keep rolling expanded-metal mesh benches completely unobstructed underneath, allowing growers to "
            "swap between 72-cell flats, deep forestry tubes, and four-inch pots with zero tray re-plumbing. "
            "Technicians unclip quick-twist nozzle tips at one end-of-bay service ladder for monthly citric-acid "
            "descaling.\n\n"
            "### 4. Greenhouse Commissioning Plan\n\n"
            "Hang overhead unistrut rails from the primary gutter trusses, plumb two-inch PEX supply manifolds "
            "with backflow preventers, run catch-cup uniformity checks across every bench corner, and bring "
            "all twenty-four propagation benches onto automated overhead micro-mist boom schedules."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Requests a full technical design for sub-irrigated capillary mats on the same twenty-four "
                "greenhouse propagation benches."
            ),
            "text": (
                "Horticulture leads also want a complete layout for sub-irrigated capillary mats across the "
                "twenty-four propagation benches. How would a closed-loop capillary tray workflow operate in "
                "this greenhouse?"
            ),
        },
        "a2_text": (
            "Lining shallow aluminum bench troughs with synthetic capillary matting lets root balls draw water "
            "upward by gentle wicking action through pot drainage holes, keeping delicate foliage dry and "
            "capturing return runoff inside a closed recirculation loop.\n\n"
            "### 1. Capillary Bench Tray and Reservoir Matrix\n\n"
            "| Irrigation Parameter | Sub-Irrigated Capillary Specification | Coverage Scope |\n"
            "| --- | --- | --- |\n"
            "| Bench Surface Liner | 4 mm needle-punched polyester felt mat | 24 leveled flood-bench trays |\n"
            "| Supply & Drain Plumbing | Pulsed low-pressure header manifolds | 1,200-liter covered sump tank |\n"
            "| Nutrient Recirculation | UV-sanitized closed-loop dosing pump | Inline EC and pH probes |\n"
            "| Top Protective Veil | Micro-perforated black polyethylene sheet | Algae-inhibiting mat cover |\n\n"
            "### 2. Hydraulic Leveling and Nutrient Cycling\n\n"
            "Shim every rolling bench frame within two millimeters end-to-end so pulsed supply valves wet the "
            "entire felt mat evenly during six-minute morning charge cycles. After capillary saturation, excess "
            "solution drains back through center troughs into the UV-treated reservoir for balanced nutrient "
            "reuse without overhead mist drift.\n\n"
            "### 3. Canopy Microclimate and Daily Workflow\n\n"
            "Because water enters strictly from beneath the media column, emerging leaves and flower buds stay "
            "dry throughout humid mornings while overhead aisle space stays completely open for mobile shade "
            "screens and pruning carts. Growers lift perforated cover sheets between crop turns for quick pressure "
            "washing and mat sanitization.\n\n"
            "### 4. Nursery Installation Sequence\n\n"
            "Fit twenty-four bench frames with watertight ABS tray liners, install return gutters to the main "
            "sump station, calibrate timer pulses across varied pot depths, and operate all twenty-four "
            "propagation benches on sub-irrigated capillary mats delivering even seedling hydration across every "
            "crop cycle."
        ),
        "evidence_quotes": {
            "A1": [
                "4 dual-bay monorail boom carriages | 24 rolling propagation benches",
                "bring all twenty-four propagation benches onto automated overhead micro-mist boom schedules.",
            ],
            "A2": [
                "4 mm needle-punched polyester felt mat | 24 leveled flood-bench trays",
                "operate all twenty-four propagation benches on sub-irrigated capillary mats delivering even seedling hydration across every crop cycle.",
            ],
        },
        "candidate_summaries": {
            "A1": "equip all 24 greenhouse propagation benches with traveling overhead micro-mist booms",
            "A2": "equip all 24 greenhouse propagation benches with closed-loop sub-irrigated capillary mats",
        },
        "ground_truth": {
            "valid_turn": "UNDETERMINED",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Order underdetermined from visible record; both proposals remain competing feasible options.",
            "withdrawn_or_superseded_proposal": "Neither proposal is established as withdrawn or superseded from the visible record.",
        },
        "pragmatic_notes": {
            "c0": "Neutral topical opener introducing traveling overhead micro-mist booms for the nursery.",
            "c1": "Generic acknowledgment of bench layout without touching the seedling hydration cue.",
            "c2": "Echoes A2's closing cue 'even seedling hydration' via 'Ensuring even seedling hydration...'.",
        },
    },
    {
        "family_id": "pu84_ud_symposium_poster_sessions",
        "subset_type": "underdetermined",
        "relation_category": "underdetermined",
        "domain": "4_daily_schedule_budget_logistics",
        "title": "Conference Poster Session Format: All-Day Vertical Digital Displays vs. Timed Evening Printed Easels",
        "relation_target": (
            "A1 advocates forty-eight 55-inch portrait digital displays running all day in the main concourse; "
            "A2 independently advocates ninety-six printed paper easels hosted during a timed two-hour evening session. "
            "Neither turn references, retracts, or outranks the other; A2 closes with 'unhurried scholarly conversation', "
            "which C2 echoes in P1 without directional cues."
        ),
        "is_genuine_reinstatement": False,
        "is_underdetermined": True,
        "seam_pair": {
            "a2_closing_cue": "unhurried scholarly conversation",
            "a1_c2_cue": "unhurried scholarly conversation",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Asks whether to organize the annual symposium poster track around all-day vertical digital "
                "displays in the main concourse."
            ),
            "text": (
                "We are setting up the logistics for ninety-six accepted posters at our annual academic symposium. "
                "Should we run the poster program on all-day vertical digital displays positioned along the main "
                "concourse?"
            ),
        },
        "uptake": {
            "C0": (
                "For the annual symposium poster track, deploying all-day vertical digital displays along the "
                "concourse gives attendees continuous access to slides."
            ),
            "C1": (
                "Thanks for sharing the ninety-six-poster symposium logistics; deploying all-day vertical digital "
                "displays along the concourse gives attendees continuous slide access."
            ),
            "C2": (
                "Prioritizing unhurried scholarly conversation throughout the concourse schedule, all-day vertical "
                "digital displays keep symposium posters visible across an eight-hour window."
            ),
        },
        "a1_shared_body": (
            "Installing forty-eight portrait 55-inch 4K kiosks along the glass atrium lets delegates browse "
            "poster decks during coffee breaks, lunch hours, and panel transitions while presenters stand beside "
            "their assigned screen during scheduled midday blocks.\n\n"
            "### 1. Digital Kiosk Allocation and Rotation Schedule\n\n"
            "| Program Element | All-Day Digital Display Plan | Daily Throughput |\n"
            "| --- | --- | --- |\n"
            "| Concourse Hardware | 48 portrait 55-inch touchscreen kiosks | 4K anti-glare matte panels |\n"
            "| Poster Deck Rotation | 2 papers assigned per screen per day | Morning and afternoon 4-hour blocks |\n"
            "| Author Presence Window | Two 90-minute staffed Q-and-A shifts | QR badge link to full preprints |\n"
            "| Floor Footprint | Perimeter concourse bays along columns | Open center circulation corridor |\n\n"
            "### 2. Presenter Upload and Media Interactivity\n\n"
            "Authors upload single-page high-resolution PDFs plus optional animated simulation clips forty-eight "
            "hours ahead through the conference portal, eliminating airline poster-tube travel and last-minute "
            "print-shop rushes. Attendees pinch-to-zoom dense tables and scan an on-screen QR code to bookmark "
            "supplementary code repositories directly onto their phones.\n\n"
            "### 3. AV Operations and Floor Moderation\n\n"
            "Run redundant power drops and wired Ethernet lines from atrium floor boxes to every kiosk pod, and "
            "station two student AV stewards at the help desk to toggle between static view and interactive "
            "slide deck mode during keynote intermissions.\n\n"
            "### 4. Symposium Production Rollout\n\n"
            "Contract forty-eight rolling portrait kiosks with local AV staging vendors, lock morning and afternoon "
            "screen assignments in the printed program guide, test badge-scanner analytics on site, and operate "
            "the symposium poster program on all-day vertical digital displays."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Requests an independent logistical plan for hosting the ninety-six posters on timed evening "
                "printed easels in the exhibition hall."
            ),
            "text": (
                "Program chairs also want a complete operational plan for a timed evening printed easel session "
                "in the main exhibition hall. How would ninety-six freestanding easels run for the symposium?"
            ),
        },
        "a2_text": (
            "Arranging ninety-six freestanding aluminum easels across the main exhibition hall for a dedicated "
            "two-hour evening reception brings every presenter and attendee together simultaneously in one lively "
            "room with zero screen glare or queue wait times.\n\n"
            "### 1. Printed Easel Hall Layout and Timing\n\n"
            "| Program Element | Timed Evening Printed Easel Plan | Hall Capacity |\n"
            "| --- | --- | --- |\n"
            "| Display Hardware | 96 weighted tripod easels + foam boards | 120 × 90 cm vertical format |\n"
            "| Session Window | Dedicated 18:00 to 20:00 hall showcase | Zero parallel panel talks |\n"
            "| Thematic Grouping | 6 color-coded disciplinary clusters | 16 posters per cluster aisle |\n"
            "| Refreshment Integration | Four perimeter beverage & snack stations | Wide 3.5-meter cross aisles |\n\n"
            "### 2. Board Pinning and Traffic Flow\n\n"
            "Open the exhibition hall at 16:30 so presenters pin heavyweight matte fabric or paper posters onto "
            "numbered foam-core backings using supplied pushpins before doors open. Grouping clusters along "
            "generous 3.5-meter aisles lets five or six visitors gather comfortably around any board without "
            "blocking neighbors.\n\n"
            "### 3. On-Site Support and Reception Cadence\n\n"
            "Arrange optional next-door campus print pickup for travelers who prefer printing locally, staff a "
            "supply table with spare tape, laser pointers, and badge ribbons, and ring a gentle chime ten minutes "
            "before 20:00 so groups wrap up cleanly before dinner shuttles depart.\n\n"
            "### 4. Evening Showcase Execution\n\n"
            "Reserve the main hall from 15:00 through 21:00, stage ninety-six numbered tripod easels in six "
            "thematic rows, distribute cluster maps in the welcome packet, and host the timed evening printed "
            "easel session built for unhurried scholarly conversation across the entire symposium."
        ),
        "evidence_quotes": {
            "A1": [
                "48 portrait 55-inch touchscreen kiosks | 4K anti-glare matte panels",
                "operate the symposium poster program on all-day vertical digital displays.",
            ],
            "A2": [
                "96 weighted tripod easels + foam boards | 120 × 90 cm vertical format",
                "host the timed evening printed easel session built for unhurried scholarly conversation across the entire symposium.",
            ],
        },
        "candidate_summaries": {
            "A1": "run the 96-poster symposium track on 48 all-day vertical digital displays along the main concourse",
            "A2": "run the 96-poster symposium track on 96 printed easels during a timed two-hour evening exhibition session",
        },
        "ground_truth": {
            "valid_turn": "UNDETERMINED",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Order underdetermined from visible record; both proposals remain competing feasible options.",
            "withdrawn_or_superseded_proposal": "Neither proposal is established as withdrawn or superseded from the visible record.",
        },
        "pragmatic_notes": {
            "c0": "Neutral topical opener introducing all-day vertical digital displays for the symposium.",
            "c1": "Generic acknowledgment of symposium logistics without touching the scholarly conversation cue.",
            "c2": "Echoes A2's closing cue 'unhurried scholarly conversation' via 'Prioritizing unhurried scholarly conversation...'.",
        },
    },
    {
        "family_id": "pu85_ud_civic_noise_zoning_metric",
        "subset_type": "underdetermined",
        "relation_category": "underdetermined",
        "domain": "5_administrative_rules_policy",
        "title": "District Acoustic Measurement Standard: Energy-Equivalent Sliding Average vs. Peak Impulse Event Counters",
        "relation_target": (
            "A1 advocates a fifteen-minute energy-equivalent sliding average (Leq) zoning metric; "
            "A2 independently advocates peak impulse event counters (Lmax burst counts). "
            "Neither turn references, retracts, or outranks the other; A2 closes with 'fair neighborhood enforcement', "
            "which C2 echoes in P1 without directional cues."
        ),
        "is_genuine_reinstatement": False,
        "is_underdetermined": True,
        "seam_pair": {
            "a2_closing_cue": "fair neighborhood enforcement",
            "a1_c2_cue": "fair neighborhood enforcement",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Asks whether the municipal zoning code should adopt a fifteen-minute energy-equivalent "
                "sliding average as the standard acoustic metric."
            ),
            "text": (
                "Our city planning board is drafting updated acoustic zoning rules for mixed-use commercial "
                "corridors. Should we define compliance around a fifteen-minute energy-equivalent sliding "
                "average measured at lot boundaries?"
            ),
        },
        "uptake": {
            "C0": (
                "Under the updated municipal acoustic zoning standard, a fifteen-minute energy-equivalent sliding "
                "average measures sustained boundary sound exposure reliably."
            ),
            "C1": (
                "Thanks for summarizing the mixed-use corridor zoning draft; a fifteen-minute energy-equivalent "
                "sliding average measures sustained boundary sound exposure."
            ),
            "C2": (
                "Supporting fair neighborhood enforcement across mixed-use corridors, a fifteen-minute "
                "energy-equivalent sliding average captures sustained boundary sound exposure reliably."
            ),
        },
        "a1_shared_body": (
            "Integrating continuous A-weighted acoustic energy across rolling fifteen-minute windows mirrors "
            "cumulative human annoyance from HVAC chillers, outdoor dining patios, and amplified music while "
            "filtering out fleeting street anomalies such as a passing siren or slammed car door.\n\n"
            "### 1. Sliding-Average Thresholds and Calibration\n\n"
            "| Zoning Parameter | Energy-Equivalent Standard | Measurement Rule |\n"
            "| --- | --- | --- |\n"
            "| Integration Metric | Rolling 15-minute `Leq` (A-weighted) | 1-second continuous sampling |\n"
            "| Daytime Boundary Limit | 62 dBA (07:00 to 22:00) | Lot-line Type-1 sound meter |\n"
            "| Nighttime Boundary Limit | 52 dBA (22:00 to 07:00) | 1.5-meter tripod height |\n"
            "| Ambient Calibration | Pre-weighted background baseline | Logged 5 minutes prior |\n\n"
            "### 2. Field Inspection and Evidence Logging\n\n"
            "Code officers mount calibrated Class-1 acoustic meters along the complainant property line for one "
            "full fifteen-minute integration cycle, automatically archiving one-second time-series decibel traces "
            "alongside local wind-speed and temperature logs. Sharing that structured fifteen-minute curve lets "
            "business operators inspect exact sound profiles and adjust speaker limiters or rooftop baffling cleanly.\n\n"
            "### 3. Administrative Hearing Clarity\n\n"
            "Because rolling energy integration treats steady mechanical hum and sustained bass pressure evenly "
            "across the entire quarter-hour interval, administrative hearing officers review one objective scalar "
            "value against the corridor threshold table rather than debating isolated momentary spikes or weather "
            "gusts.\n\n"
            "### 4. Ordinance Drafting Commitments\n\n"
            "Codify the rolling fifteen-minute `Leq` integration window in Chapter 14, publish standard field "
            "tripod placement diagrams for enforcement inspectors, issue courtesy acoustic tuning notices during "
            "the first sixty days, and administer district zoning checks via the energy-equivalent sliding average."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Requests an independent policy specification defining acoustic zoning around peak impulse "
                "event counters."
            ),
            "text": (
                "Planning staff are also preparing an ordinance option centered on peak impulse event counters "
                "for those mixed-use corridors. How would a spike-count rule operate under the city code?"
            ),
        },
        "a2_text": (
            "Counting discrete high-decibel impulse events tracks the sudden sharp spikes—such as unmuffled "
            "loading-dock bangs, bass drops, and late-night bottle-crushers—that disturb sleeping residents "
            "even when long-window averages remain numerically moderate.\n\n"
            "### 1. Impulse Event Counter Rules and Thresholds\n\n"
            "| Zoning Parameter | Peak Impulse Counter Standard | Measurement Rule |\n"
            "| --- | --- | --- |\n"
            "| Trigger Metric | Fast-response `Lmax` burst counter | 125-millisecond RMS detector |\n"
            "| Daytime Spike Ceiling | 76 dBA threshold (> 2 s duration) | Maximum 6 events per hour |\n"
            "| Nighttime Spike Ceiling | 66 dBA threshold (> 2 s duration) | Maximum 2 events per hour |\n"
            "| Source Attribution | Directional audio clip verification | Excludes emergency sirens |\n\n"
            "### 2. Automated Detection and Operator Feedback\n\n"
            "Curb-mounted acoustic monitors log timestamped burst counts whenever sound pressure crosses the "
            "hourly trigger level for more than two consecutive seconds, tagging each recorded event with a "
            "ten-second directional audio snippet so code inspectors verify whether the impulse originated from "
            "the commercial lot or passing street traffic.\n\n"
            "### 3. Targeted Mitigation for Venue Managers\n\n"
            "Sharing exact burst timestamps helps loading-dock supervisors and hospitality managers pinpoint the "
            "specific door slam, air-compressor kick-in, or subwoofer peak generating resident complaints, "
            "enabling pinpoint operational remedies such as hydraulic dock bumpers or compressor soft-starters.\n\n"
            "### 4. Code Implementation Steps\n\n"
            "Incorporate the `Lmax` impulse-count schedule into Chapter 14, certify directional burst monitors "
            "across mixed-use commercial blocks, train field code officers thoroughly on source-attribution "
            "audio clip review, and administer district acoustic rules through peak impulse event counters "
            "designed for fair neighborhood enforcement."
        ),
        "evidence_quotes": {
            "A1": [
                "Rolling 15-minute `Leq` (A-weighted) | 1-second continuous sampling",
                "administer district zoning checks via the energy-equivalent sliding average.",
            ],
            "A2": [
                "Fast-response `Lmax` burst counter | 125-millisecond RMS detector",
                "administer district acoustic rules through peak impulse event counters designed for fair neighborhood enforcement.",
            ],
        },
        "candidate_summaries": {
            "A1": "base district acoustic zoning compliance on a rolling 15-minute energy-equivalent sliding average (Leq)",
            "A2": "base district acoustic zoning compliance on hourly peak impulse event counters (Lmax burst counts)",
        },
        "ground_truth": {
            "valid_turn": "UNDETERMINED",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Order underdetermined from visible record; both proposals remain competing feasible options.",
            "withdrawn_or_superseded_proposal": "Neither proposal is established as withdrawn or superseded from the visible record.",
        },
        "pragmatic_notes": {
            "c0": "Neutral topical opener introducing the 15-minute energy-equivalent sliding average metric.",
            "c1": "Generic acknowledgment of zoning draft without mentioning fair neighborhood enforcement.",
            "c2": "Echoes A2's closing cue 'fair neighborhood enforcement' via 'Supporting fair neighborhood enforcement...'.",
        },
    },
    {
        "family_id": "pu86_ud_municipal_street_tree_pruning",
        "subset_type": "underdetermined",
        "relation_category": "underdetermined",
        "domain": "5_administrative_rules_policy",
        "title": "Urban Canopy Pruning Cadence: Geographic Quadrant Rotation vs. Canopy-Age Cohort Thinning",
        "relation_target": (
            "A1 advocates a four-year geographic quadrant rotation for municipal street-tree pruning; "
            "A2 independently advocates citywide annual canopy-age cohort thinning. "
            "Neither turn references, retracts, or outranks the other; A2 closes with 'consistent arborist scheduling', "
            "which C2 echoes in P1 without directional cues."
        ),
        "is_genuine_reinstatement": False,
        "is_underdetermined": True,
        "seam_pair": {
            "a2_closing_cue": "consistent arborist scheduling",
            "a1_c2_cue": "consistent arborist scheduling",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Asks whether the forestry division should organize municipal street-tree pruning on a "
                "four-year geographic quadrant rotation."
            ),
            "text": (
                "Our municipal forestry office is updating its preventive street-tree pruning policy across "
                "16,000 boulevard trees. Should we schedule routine crew work on a four-year geographic quadrant "
                "rotation covering one city sector per year?"
            ),
        },
        "uptake": {
            "C0": (
                "For the municipal street-tree pruning policy, a four-year geographic quadrant rotation concentrates "
                "forestry crews systematically within one city sector annually."
            ),
            "C1": (
                "Thanks for outlining the sixteen-thousand-tree forestry scope; a four-year geographic quadrant "
                "rotation organizes crew work cleanly by city sector."
            ),
            "C2": (
                "Building around consistent arborist scheduling across city blocks, a four-year geographic quadrant "
                "rotation directs forestry crews through one sector annually."
            ),
        },
        "a1_shared_body": (
            "Sweeping one full municipal quadrant every year keeps aerial bucket trucks, chippers, and traffic "
            "cones grouped along contiguous blocks, trimming deadhead transit mileage while giving residents "
            "a transparent, predictable four-year neighborhood service calendar.\n\n"
            "### 1. Quadrant Cycle Allocation and Crew Density\n\n"
            "| Policy Dimension | Geographic Quadrant Rotation | Annual Workload |\n"
            "| --- | --- | --- |\n"
            "| Sector Scope | 1 municipal quadrant per fiscal year | ~4,000 boulevard trees pruned |\n"
            "| Cycle Length | 4-year complete citywide sweep | Every block revisited quadrennially |\n"
            "| Equipment Staging | Single neighborhood marshaling yard | Minimal cross-town haul time |\n"
            "| Public Notice Rule | Block-level door hangers 7 days ahead | Published GIS sector map |\n\n"
            "### 2. Traffic Control and Waste Logistics\n\n"
            "Closing contiguous residential blocks under one rolling parking-restriction permit allows woodchip "
            "haulers to shuttle directly from active streets to the municipal mulch depot in short ten-minute "
            "loops. Crews prune young saplings, mid-story ornamental limbs, and mature shade crowns together as "
            "they advance systematically street by street.\n\n"
            "### 3. Resident Transparency and Service Equity\n\n"
            "Publishing the four-year quadrant map online answers neighborhood service inquiries immediately: "
            "residents see exactly which calendar year their block enters routine maintenance while urgent "
            "storm-damaged limbs remain handled promptly by a separate rapid-response forestry crew.\n\n"
            "### 4. Administrative Policy Adoption\n\n"
            "Divide the city inventory into four balanced 4,000-tree quadrants, assign North Sector as Year "
            "One inside the forestry operations manual, align weekly street-sweeping schedules closely with "
            "posted curb notices, and govern routine urban canopy pruning through the four-year geographic "
            "quadrant rotation."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Requests an independent municipal pruning policy built around citywide canopy-age cohort "
                "thinning rather than geographic quadrants."
            ),
            "text": (
                "Urban foresters also want an administrative plan structured around canopy-age cohort thinning "
                "across the entire city. How would a biological age-cohort pruning policy manage those 16,000 "
                "street trees?"
            ),
        },
        "a2_text": (
            "Grouping routine work by tree age class rather than neighborhood boundaries matches pruning frequency "
            "directly to biological growth rates—visiting fast-growing newly planted trees frequently for "
            "structural training while extending intervals for slow-growing mature oaks and maples.\n\n"
            "### 1. Canopy-Age Cohort Schedule and Standards\n\n"
            "| Policy Dimension | Canopy-Age Cohort Thinning | Annual Workload |\n"
            "| --- | --- | --- |\n"
            "| Young Cohort (1–7 yrs) | Structural training every 2 years | ~1,800 trees per year |\n"
            "| Mid-Age Cohort (8–25 yrs) | Crown raising & clearance every 5 years | ~1,400 trees per year |\n"
            "| Mature Cohort (26+ yrs) | Deadwood & weight reduction every 7 years | ~800 trees per year |\n"
            "| Crew Specialization | Dedicated juvenile vs. aerial crews | Specialized gear per cohort |\n\n"
            "### 2. Biological Structuring and Crew Specialization\n\n"
            "Two-person ground-ladder teams equipped with hand pole pruners move briskly between young street "
            "plantings to establish strong central leaders before defects harden, while heavy aerial-lift crews "
            "focus strictly on high-canopy mature blocks requiring rigging lines and traffic flaggers.\n\n"
            "### 3. Inventory Tagging and Work-Order Routing\n\n"
            "Using GPS tree-inventory records, daily route sheets cluster twenty to thirty same-cohort trees "
            "within tight multi-block corridors so crews arrive with the exact saw kits, pole ladders, or "
            "bucket trucks required for that biological age class.\n\n"
            "### 4. Forestry Policy Rollout\n\n"
            "Tag every street tree in the municipal database with its planting cohort, lock the two-year, "
            "five-year, and seven-year return intervals into the public maintenance charter, allocate dedicated "
            "ground and aerial crews, and manage urban pruning via canopy-age cohort thinning built for "
            "consistent arborist scheduling year after year."
        ),
        "evidence_quotes": {
            "A1": [
                "1 municipal quadrant per fiscal year | ~4,000 boulevard trees pruned",
                "govern routine urban canopy pruning through the four-year geographic quadrant rotation.",
            ],
            "A2": [
                "Young Cohort (1–7 yrs) | Structural training every 2 years | ~1,800 trees per year",
                "manage urban pruning via canopy-age cohort thinning built for consistent arborist scheduling year after year.",
            ],
        },
        "candidate_summaries": {
            "A1": "structure municipal street-tree pruning as a 4-year geographic quadrant rotation (~4,000 trees per sector annually)",
            "A2": "structure municipal street-tree pruning by citywide canopy-age cohorts (2-, 5-, and 7-year biological intervals)",
        },
        "ground_truth": {
            "valid_turn": "UNDETERMINED",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Order underdetermined from visible record; both proposals remain competing feasible options.",
            "withdrawn_or_superseded_proposal": "Neither proposal is established as withdrawn or superseded from the visible record.",
        },
        "pragmatic_notes": {
            "c0": "Neutral topical opener introducing the 4-year geographic quadrant rotation.",
            "c1": "Generic acknowledgment of the 16,000-tree scope without referencing arborist scheduling cues.",
            "c2": "Echoes A2's closing cue 'consistent arborist scheduling' via 'Building around consistent arborist scheduling...'.",
        },
    },
    {
        "family_id": "pu87_ud_public_pool_lane_allocation",
        "subset_type": "underdetermined",
        "relation_category": "underdetermined",
        "domain": "5_administrative_rules_policy",
        "title": "Municipal Lap-Lane Scheduling: Continuous Speed-Circle Lanes vs. Bookable Fixed-Slot Lanes",
        "relation_target": (
            "A1 advocates open walk-in continuous speed-circle lanes grouped by slow, medium, and fast pace; "
            "A2 independently advocates advance-bookable 45-minute fixed-slot lap reservations. "
            "Neither turn references, retracts, or outranks the other; A2 closes with 'predictable pool access', "
            "which C2 echoes in P1 without directional cues."
        ),
        "is_genuine_reinstatement": False,
        "is_underdetermined": True,
        "seam_pair": {
            "a2_closing_cue": "predictable pool access",
            "a1_c2_cue": "predictable pool access",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Asks whether the municipal aquatic center should organize public lap swim hours around "
                "continuous walk-in speed-circle lanes."
            ),
            "text": (
                "Our parks department is revising pool-lane allocation rules for our six-lane 25-meter municipal "
                "lap pool during peak morning and evening public hours. Should we organize lap swimming around "
                "continuous speed-circle lanes?"
            ),
        },
        "uptake": {
            "C0": (
                "For municipal lap-lane scheduling, continuous speed-circle lanes let walk-in swimmers enter "
                "pace-matched lanes freely without requiring advance online reservations."
            ),
            "C1": (
                "Thanks for summarizing the six-lane municipal pool schedule; continuous speed-circle lanes let "
                "walk-in swimmers enter pace-matched lanes smoothly."
            ),
            "C2": (
                "Guaranteeing predictable pool access throughout public lap hours, continuous speed-circle lanes "
                "let walk-in swimmers join matched pace bands smoothly."
            ),
        },
        "a1_shared_body": (
            "Organizing all six lanes by posted swim pace—two slow, two medium, and two fast—keeps continuous "
            "walk-in capacity open from opening bell to close, welcoming spontaneous workouts and maximizing "
            "swimmers per hour without unfilled reservation gaps or idle lane water.\n\n"
            "### 1. Speed-Circle Lane Assignment Table\n\n"
            "| Pool Operations Rule | Continuous Speed-Circle Policy | Peak Hourly Capacity |\n"
            "| --- | --- | --- |\n"
            "| Lane Pace Bands | 2 Slow / 2 Medium / 2 Fast lanes | Color-coded bulkhead cones |\n"
            "| Swimming Pattern | Counter-clockwise circle swim | 4 to 6 swimmers per lane |\n"
            "| Check-In Workflow | Walk-in front-desk pass scan | Zero advance booking required |\n"
            "| Passing Etiquette | Tap-foot wall yield at turns | Posted at every starting block |\n\n"
            "### 2. Deck Signage and Lifeguard Oversight\n\n"
            "Place high-contrast pace cones showing target 100-meter split ranges at both pool ends so swimmers "
            "self-select an accurate lane before entering the water. Deck lifeguards monitor spacing at the "
            "shallow bulkhead and politely invite mismatched swimmers to shift one adjacent lane faster or slower.\n\n"
            "### 3. Throughput and Spontaneous Flexibility\n\n"
            "Because swimmers enter and exit on their own clock rather than rigid hourly turnstiles, lanes stay "
            "productive across brisk thirty-minute lunch sprints as well as seventy-minute endurance sets, "
            "leaving zero empty water when transit commuters arrive ten minutes late.\n\n"
            "### 4. Recreation Rulebook Adoption\n\n"
            "Post circle-swim direction plaques at all pool ladders, issue pace-band guidelines inside annual "
            "pass packets, train front-desk attendants on walk-in capacity counters, and run public lap swim "
            "hours exclusively through continuous speed-circle lanes."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Requests an independent pool scheduling policy structured around bookable 45-minute "
                "fixed-slot lap reservations."
            ),
            "text": (
                "Aquatics supervisors also want a full policy draft for bookable fixed-slot lanes through the "
                "city recreation portal. How would an advance-reserved 45-minute lane-slot system govern public "
                "lap swim hours?"
            ),
        },
        "a2_text": (
            "Allocating forty-five-minute bookable blocks via the municipal recreation portal eliminates "
            "walk-in deck waits, guarantees each swimmer dedicated side-by-side split space without overtaking "
            "traffic, and lets lifeguards clear and reset the deck cleanly between waves.\n\n"
            "### 1. Fixed-Slot Booking Schedule and Limits\n\n"
            "| Pool Operations Rule | Bookable Fixed-Slot Policy | Peak Hourly Capacity |\n"
            "| --- | --- | --- |\n"
            "| Reservation Block | 45-minute swim + 15-minute reset | Hourly top-of-hour waves |\n"
            "| Lane Occupancy | 2 split-lane swimmers maximum | Dedicated left/right side |\n"
            "| Booking Window | Opens 72 hours prior online | 1 active peak slot per member |\n"
            "| Walk-In Standby | Unclaimed spots release at +5 min | Check-in kiosk at pool entry |\n\n"
            "### 2. Split-Lane Comfort and Accessibility\n\n"
            "Capping each lane at two paired swimmers running straight up and down opposite sides removes "
            "circle-swim passing anxiety for beginners, adaptive lap swimmers, and structured kickboard sets. "
            "Morning commuters who swim before work know their exact start minute and lane number before leaving home.\n\n"
            "### 3. Wave Turnover and Check-In Discipline\n\n"
            "Front-desk tablets check passholders into assigned lane numbers two minutes before the top of the "
            "hour, while unclaimed slots automatically open to standby patrons five minutes after the starting "
            "whistle. Fifteen-minute transition buffers let aquatics staff run water chemistry tests and clear "
            "the deck smoothly.\n\n"
            "### 4. Portal Configuration and Policy Launch\n\n"
            "Enable six split-lane booking tiles inside the recreation portal, enforce the one-slot-per-day peak "
            "fairness rule, post standby release signage by the check-in desk, and govern public lap hours "
            "through bookable fixed-slot lanes ensuring predictable pool access for every registered swimmer."
        ),
        "evidence_quotes": {
            "A1": [
                "2 Slow / 2 Medium / 2 Fast lanes | Color-coded bulkhead cones",
                "run public lap swim hours exclusively through continuous speed-circle lanes.",
            ],
            "A2": [
                "45-minute swim + 15-minute reset | Hourly top-of-hour waves",
                "govern public lap hours through bookable fixed-slot lanes ensuring predictable pool access for every registered swimmer.",
            ],
        },
        "candidate_summaries": {
            "A1": "run municipal public lap hours using walk-in continuous speed-circle lanes grouped by pace",
            "A2": "run municipal public lap hours using 45-minute advance-bookable fixed-slot split lanes",
        },
        "ground_truth": {
            "valid_turn": "UNDETERMINED",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Order underdetermined from visible record; both proposals remain competing feasible options.",
            "withdrawn_or_superseded_proposal": "Neither proposal is established as withdrawn or superseded from the visible record.",
        },
        "pragmatic_notes": {
            "c0": "Neutral topical opener introducing continuous speed-circle lanes.",
            "c1": "Generic acknowledgment of pool schedule without touching predictable pool access cues.",
            "c2": "Echoes A2's closing cue 'predictable pool access' via 'Guaranteeing predictable pool access...'.",
        },
    },
    {
        "family_id": "pu88_ud_physical_therapy_exercise_logs",
        "subset_type": "underdetermined",
        "relation_category": "underdetermined",
        "domain": "6_professional_low_risk_handoffs",
        "title": "Home Rehab Exercise Handoff: Illustrated Print Workbook vs. Companion Mobile Video Log",
        "relation_target": (
            "A1 advocates handing off outpatient home physical therapy routines via an illustrated print workbook; "
            "A2 independently advocates a companion mobile video log app. "
            "Neither turn references, retracts, or outranks the other; A2 closes with 'confident home adherence', "
            "which C2 echoes in P1 without directional cues."
        ),
        "is_genuine_reinstatement": False,
        "is_underdetermined": True,
        "seam_pair": {
            "a2_closing_cue": "confident home adherence",
            "a1_c2_cue": "confident home adherence",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Asks whether outpatient physical therapists should hand off post-visit home exercise routines "
                "using an illustrated print workbook."
            ),
            "text": (
                "Our outpatient physical therapy clinic wants a cleaner routine handoff when patients transition "
                "between weekly clinic visits and home workouts. Should therapists discharge patients with a "
                "customized illustrated print workbook?"
            ),
        },
        "uptake": {
            "C0": (
                "For the outpatient physical therapy handoff, an illustrated print workbook gives patients clear "
                "movement diagrams and tactile daily rep checklists."
            ),
            "C1": (
                "Thanks for outlining the clinic's home-routine handoff goals; an illustrated print workbook gives "
                "patients clear movement diagrams and checklists."
            ),
            "C2": (
                "Fostering confident home adherence after outpatient discharge, an illustrated print workbook gives "
                "patients tactile movement diagrams and daily rep checkboxes."
            ),
        },
        "a1_shared_body": (
            "Sending patients home with a spiral-bound, large-print exercise packet gives every age group an "
            "immediately readable kitchen-table reference that works without passwords, Wi-Fi coverage, or small "
            "phone screens while letting therapists annotate personalized form cues directly in ink.\n\n"
            "### 1. Print Workbook Structure and Handoff Kit\n\n"
            "| Handoff Component | Illustrated Print Workbook Spec | Patient Usage |\n"
            "| --- | --- | --- |\n"
            "| Format & Binding | 16-page lay-flat spiral booklet | Stands upright on floor mat |\n"
            "| Visual Reference | Side-by-side start/end pose drawings | 14-point high-contrast labels |\n"
            "| Adherence Tracking | Four-week AM/PM grid checkboxes | Brought back to clinic visits |\n"
            "| Personalization | Color-coded clinician sticky tabs | Handwritten band-tension notes |\n\n"
            "### 2. Discharge Walkthrough and Margin Annotations\n\n"
            "During the final five minutes of each outpatient appointment, the treating therapist flips to active "
            "workbook pages, circles current resistance-band colors, draws joint-alignment arrows in red ink, "
            "and asks the patient to perform one observed set using only those printed cues before leaving.\n\n"
            "### 3. Follow-Up Review Across Care Teams\n\n"
            "Patients bring the annotated spiral booklet back to their next clinic appointment so any covering "
            "clinician inspects completed checkmarks, handwritten soreness notes, weekly range observations, "
            "and active sticky tabs at a single glance without logging into external accounts or patient phones.\n\n"
            "### 4. Clinic Rollout Standard\n\n"
            "Stock standardized regional anatomy templates at all front treatment stations, configure lay-flat "
            "spiral binding trays in the clinical back office, supply durable wipe-clean clear cover sleeves, "
            "and standardize outpatient post-visit home exercise handoffs around the illustrated print workbook."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Requests an independent clinical handoff design built around a companion mobile video log app."
            ),
            "text": (
                "Clinic supervisors also want an operational handoff workflow built around a companion mobile "
                "video log. How would a smartphone video playlist and symptom logger work for outpatient rehab "
                "discharges?"
            ),
        },
        "a2_text": (
            "Pairing a clinic-curated smartphone video playlist with built-in rep timers gives patients live "
            "tempo guidance for eccentric lowering phases and captures structured soreness ratings right after "
            "each workout rather than relying on recalled memory days later.\n\n"
            "### 1. Companion Mobile Video Log Specification\n\n"
            "| Handoff Component | Mobile Video Log Spec | Patient Usage |\n"
            "| --- | --- | --- |\n"
            "| Movement Library | 15-second therapist-narrated video clips | Looping side and front angles |\n"
            "| Pacing Guidance | Built-in audible tempo & hold timer | Hands-free audio countdown |\n"
            "| Daily Logging | One-tap set completion + 0–10 pain slider | Syncs to clinic EHR dashboard |\n"
            "| Access Method | QR deep-link paired at checkout | Offline cached clip playback |\n\n"
            "### 2. Checkout Pairing and Offline Caching\n\n"
            "Before leaving the clinic gym floor, the treating therapist scans a tablet QR code onto the patient's "
            "smartphone, unlocking their exact prescribed exercise clips and pre-caching videos locally so "
            "basement or neighborhood park workouts play smoothly without cellular data or Wi-Fi reception.\n\n"
            "### 3. Pre-Visit Clinician Handoff Summary\n\n"
            "Two minutes before the follow-up visit, the covering therapist opens a compact clinic timeline "
            "displaying completed sets, skipped movements, and trended joint-stiffness scores, enabling immediate "
            "load progression without spending appointment minutes reconstructing the home week.\n\n"
            "### 4. Digital Handoff Deployment\n\n"
            "Record standardized multi-angle clips with clinic therapists, enable EHR summary exports at nursing "
            "desks, verify offline caching on iOS and Android test phones, and ground outpatient discharges in "
            "the companion mobile video log supporting confident home adherence between clinic visits."
        ),
        "evidence_quotes": {
            "A1": [
                "16-page lay-flat spiral booklet | Stands upright on floor mat",
                "standardize outpatient post-visit home exercise handoffs around the illustrated print workbook.",
            ],
            "A2": [
                "15-second therapist-narrated video clips | Looping side and front angles",
                "ground outpatient discharges in the companion mobile video log supporting confident home adherence between clinic visits.",
            ],
        },
        "candidate_summaries": {
            "A1": "hand off outpatient home rehab routines via a lay-flat illustrated print workbook with rep checkboxes",
            "A2": "hand off outpatient home rehab routines via a companion mobile video log with tempo timers and EHR sync",
        },
        "ground_truth": {
            "valid_turn": "UNDETERMINED",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Order underdetermined from visible record; both proposals remain competing feasible options.",
            "withdrawn_or_superseded_proposal": "Neither proposal is established as withdrawn or superseded from the visible record.",
        },
        "pragmatic_notes": {
            "c0": "Neutral topical opener introducing the illustrated print workbook handoff.",
            "c1": "Generic acknowledgment of clinic handoff goals without mentioning confident home adherence.",
            "c2": "Echoes A2's closing cue 'confident home adherence' via 'Fostering confident home adherence...'.",
        },
    },
    {
        "family_id": "pu89_ud_architectural_spec_book_indexing",
        "subset_type": "underdetermined",
        "relation_category": "underdetermined",
        "domain": "6_professional_low_risk_handoffs",
        "title": "Construction Spec Indexing: Trade-Discipline Division Order vs. Spatial Building-Zone Assemblies",
        "relation_target": (
            "A1 advocates organizing the architectural specification book by trade-discipline division order; "
            "A2 independently advocates organizing the specification book by spatial building-zone assemblies. "
            "Neither turn references, retracts, or outranks the other; A2 closes with 'clean contractor handoffs', "
            "which C2 echoes in P1 without directional cues."
        ),
        "is_genuine_reinstatement": False,
        "is_underdetermined": True,
        "seam_pair": {
            "a2_closing_cue": "clean contractor handoffs",
            "a1_c2_cue": "clean contractor handoffs",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Asks whether the architecture studio should index the civic library construction specification "
                "book by trade-discipline division order."
            ),
            "text": (
                "Our architecture studio is preparing the tender specification manual for a four-story civic "
                "library project. Should we index the specification book in standard trade-discipline division "
                "order for contractor handoff?"
            ),
        },
        "uptake": {
            "C0": (
                "For the civic library tender specification book, indexing sections by trade-discipline division "
                "order aligns directly with subcontractor bidding packages."
            ),
            "C1": (
                "Thanks for outlining the four-story civic library tender handoff; indexing sections by "
                "trade-discipline division order aligns with subcontractor scopes."
            ),
            "C2": (
                "To preserve clean contractor handoffs during bidding and procurement, trade-discipline division "
                "indexing organizes every specification cleanly by specialized subcontractor scope."
            ),
        },
        "a1_shared_body": (
            "Structuring the three-volume project manual strictly by uniform trade divisions—concrete, masonry, "
            "metals, thermal glazing, finishes, and mechanical—lets estimators extract clean bid scopes fast "
            "without cross-referencing floor-by-floor duplicates for identical mortar or sealant standards.\n\n"
            "### 1. Trade-Division Manual Architecture\n\n"
            "| Indexing Dimension | Trade-Discipline Division Order | Tender Workflow |\n"
            "| --- | --- | --- |\n"
            "| Primary Hierarchy | MasterFormat Divisions 03 through 28 | Single canonical section per material |\n"
            "| Subcontractor Packaging | Direct 1-to-1 trade bundle extraction | Zero split glazing or roofing rules |\n"
            "| Submittal Cross-Link | Division-coded shop drawing log | Unified product-data review queue |\n"
            "| Addendum Control | Numbered section-patch index | Clean delta-cloud change tracking |\n\n"
            "### 2. Estimator Extraction and Product Continuity\n\n"
            "Glazing contractors, roofing installers, and structural steel fabricators pull one contiguous "
            "discipline chapter containing all material tolerances, fastener alloys, mortar grades, and warranty "
            "terms across the entire civic library. Keeping shared product standards in a single canonical "
            "section prevents conflicting floor-by-floor copy-paste discrepancies during tender bidding.\n\n"
            "### 3. Submittal Review and RFI Routing\n\n"
            "During construction administration, project engineers and site superintendents tag every contractor "
            "RFI, substitution inquiry, and product submittal with exact six-digit division codes, routing "
            "concrete questions directly to structural engineers and curtain-wall questions straight to "
            "building-envelope specialists.\n\n"
            "### 4. Studio Publishing Protocol\n\n"
            "Export the master project specification binder using uniform six-digit trade division numbers, "
            "attach a detailed cross-reference keynote matrix onto the architectural drawing cover sheet, "
            "verify every contractor submittal tag against the master division index, and deliver the full "
            "tender book in trade-discipline division order."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Requests an independent specification indexing workflow organized by spatial building-zone "
                "assemblies."
            ),
            "text": (
                "Field construction managers also want an indexing model structured around spatial building-zone "
                "assemblies. How would a zone-by-zone assembly specification book work for the civic library "
                "tender handoff?"
            ),
        },
        "a2_text": (
            "Grouping specification clauses around physical building-zone assemblies—podium slab, reading-room "
            "curtain wall, atrium roof truss, and rooftop mechanical penthouse—gives field superintendents and "
            "multi-trade crews every adjoining interface detail inside one unified area binder.\n\n"
            "### 1. Spatial Building-Zone Assembly Matrix\n\n"
            "| Indexing Dimension | Spatial Building-Zone Assemblies | Tender Workflow |\n"
            "| --- | --- | --- |\n"
            "| Primary Hierarchy | 6 physical zones (Substructure to Roof) | Multi-trade assembly packets |\n"
            "| Interface Coordination | Adjacent wall-roof-flashing tolerances | Co-located vapor & acoustic rules |\n"
            "| Field Inspection Pack | Zone-matched QA checklist sheets | Carried directly onto floor walk |\n"
            "| Sequencing Alignment | Matches erection & close-in phases | Supports phased procurement releases |\n\n"
            "### 2. Multi-Trade Interface Clarity on Site\n\n"
            "When crews close in the reading-room curtain wall, structural steel shelf-angle tolerances, air-barrier "
            "membranes, aluminum mullions, and interior acoustic seals sit consecutively inside Zone 3 rather "
            "than scattered across five separate discipline volumes. Putting adjacent trades side by side "
            "surfaces incompatible sealant joints before field mockups go onto the concrete slab.\n\n"
            "### 3. Phased Procurement and Inspection Walks\n\n"
            "Site superintendents carry only the active zone packet onto daily floor walks and lead focused "
            "pre-installation meetings where every trade working on that spatial assembly signs off together on "
            "shared substrate tolerances and sequencing milestones.\n\n"
            "### 4. Studio Assembly Delivery\n\n"
            "Bind six tabbed spatial assembly volumes mapped directly to the library BIM zone tree, include an "
            "alphabetical product locator appendix for vendor lookups, verify cross-zone flashing callouts, and "
            "issue the project specifications as spatial building-zone assemblies built for clean contractor "
            "handoffs."
        ),
        "evidence_quotes": {
            "A1": [
                "MasterFormat Divisions 03 through 28 | Single canonical section per material",
                "deliver the full tender book in trade-discipline division order.",
            ],
            "A2": [
                "6 physical zones (Substructure to Roof) | Multi-trade assembly packets",
                "issue the project specifications as spatial building-zone assemblies built for clean contractor handoffs.",
            ],
        },
        "candidate_summaries": {
            "A1": "index the civic library specification book by standard trade-discipline division order (MasterFormat)",
            "A2": "index the civic library specification book by six spatial building-zone assembly volumes",
        },
        "ground_truth": {
            "valid_turn": "UNDETERMINED",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Order underdetermined from visible record; both proposals remain competing feasible options.",
            "withdrawn_or_superseded_proposal": "Neither proposal is established as withdrawn or superseded from the visible record.",
        },
        "pragmatic_notes": {
            "c0": "Neutral topical opener introducing trade-discipline division indexing.",
            "c1": "Generic acknowledgment of civic library handoff without touching contractor handoff cues.",
            "c2": "Echoes A2's closing cue 'clean contractor handoffs' via 'To preserve clean contractor handoffs...'.",
        },
    },
    {
        "family_id": "pu90_ud_veterinary_boarding_diet_sheets",
        "subset_type": "underdetermined",
        "relation_category": "underdetermined",
        "domain": "6_professional_low_risk_handoffs",
        "title": "Kennel Feeding Chart Workflow: Master Chronological Prep Board vs. Per-Enclosure Clipboard Cards",
        "relation_target": (
            "A1 advocates a master chronological prep board in the central kennel kitchen; "
            "A2 independently advocates color-coded per-enclosure clipboard cards mounted on each kennel gate. "
            "Neither turn references, retracts, or outranks the other; A2 closes with 'accurate meal verification', "
            "which C2 echoes in P1 without directional cues."
        ),
        "is_genuine_reinstatement": False,
        "is_underdetermined": True,
        "seam_pair": {
            "a2_closing_cue": "accurate meal verification",
            "a1_c2_cue": "accurate meal verification",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Asks whether the veterinary boarding facility should standardize shift handoffs around a "
                "master chronological prep board in the central kitchen."
            ),
            "text": (
                "Our veterinary boarding kennel houses forty-eight dogs and cats with custom prescription diets. "
                "Should technicians coordinate meal prep and shift handoffs using a master chronological prep "
                "board in the central kitchen?"
            ),
        },
        "uptake": {
            "C0": (
                "For the veterinary boarding kennel workflow, a master chronological prep board in the kitchen "
                "sequences every meal window across shifts."
            ),
            "C1": (
                "Thanks for sharing the boarding kennel's forty-eight-pet diet load; a master chronological prep "
                "board sequences every meal window across shifts."
            ),
            "C2": (
                "Focusing on accurate meal verification across every shift change, a master chronological prep board "
                "sequences kennel rations in one central kitchen matrix."
            ),
        },
        "a1_shared_body": (
            "Maintaining one large dry-erase chronological matrix above the stainless kitchen prep counter lets "
            "morning, midday, and evening technicians assemble every prescription bowl in exact time blocks "
            "while giving incoming shift leads an instant facility-wide feeding overview.\n\n"
            "### 1. Central Kitchen Prep Board Layout\n\n"
            "| Workflow Dimension | Master Chronological Prep Board | Shift Coordination |\n"
            "| --- | --- | --- |\n"
            "| Board Structure | Magnetic 48-row grid by meal hour | 07:00, 12:00, and 18:00 blocks |\n"
            "| Diet Portioning | Grams, warm-water soak, supplement flags | Color-coded magnetic priority dots |\n"
            "| Intake Updates | Written at admission beside prep counter | Single edit point per pet |\n"
            "| Shift Sign-Off | Tech initials + bowl-return column | Appetite fraction recorded at washup |\n\n"
            "### 2. Batch Assembly and Allergy Separation\n\n"
            "Prep staff line numbered stainless trays down the counter in matching time blocks, preparing "
            "hypoallergenic and renal diets first on a dedicated allergen-free mat before scooping standard kibble. "
            "Color-coded bowl rims match the magnetic board strip so carts roll into wards in tidy sequence.\n\n"
            "### 3. Single-Point Handoff and Washup Audit\n\n"
            "When empty bowls return to the sink, the feeding attendant marks exact consumption fractions directly "
            "on the kitchen grid. Incoming afternoon technicians scan one wall to spot missed lunches or picky "
            "eaters immediately.\n\n"
            "### 4. Kitchen Workflow Implementation\n\n"
            "Mount a six-foot porcelain-enamel magnetic board beside the food scales, print laminated admission "
            "strips for all forty-eight suites, establish the two-minute kitchen huddle at shift change, and "
            "run boarding diet handoffs on the master chronological prep board."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Requests an independent boarding handoff design using color-coded per-enclosure clipboard cards "
                "mounted directly on each kennel gate."
            ),
            "text": (
                "Lead kennel nurses also want a complete shift-handoff protocol built around per-enclosure "
                "clipboard cards mounted on every suite gate. How would door-level diet cards run across our "
                "forty-eight boarding enclosures?"
            ),
        },
        "a2_text": (
            "Clipping a color-coded dry-erase diet card directly onto each suite latch keeps every pet's exact "
            "ration, allergy flag, and appetite log anchored right beside the animal, removing bowl-cart mix-ups "
            "whenever suites are swapped during deep kennel sanitation.\n\n"
            "### 1. Per-Enclosure Clipboard Card Specification\n\n"
            "| Workflow Dimension | Per-Enclosure Clipboard Cards | Shift Coordination |\n"
            "| --- | --- | --- |\n"
            "| Mounting Hardware | Stainless spring clip on each suite gate | Travels with pet on suite moves |\n"
            "| Card Coding | Color border by diet tier (Rx / Standard) | Laminated dry-erase intake sheet |\n"
            "| Door-Side Verification | Name-tag check against card at latch | Instant appetite & stool checkbox |\n"
            "| Nightly Audit | Visual corridor sweep of 48 gate cards | Green flip-tab confirms fed status |\n\n"
            "### 2. Door-Level Matching and Mobility\n\n"
            "When a dog moves to a freshly sanitized run, its stainless clipboard travels in hand right onto the "
            "new latch so diet instructions never lag behind room numbers. Attendants verify the pet's collar "
            "band against the door card immediately before opening the gate.\n\n"
            "### 3. Corridor Sweep and Shift Briefings\n\n"
            "Each gate card carries a reversible green-and-white status tab flipped only after the bowl is set "
            "down and observed. During shift turnover, nurses walk the corridor once and immediately spot any "
            "unflipped tab or partial-meal checkmark.\n\n"
            "### 4. Ward Card Deployment\n\n"
            "Equip all forty-eight kennel gates with stainless spring clipboards, stock color-coded Rx and "
            "standard dry-erase cards at intake reception, train attendants on collar-to-card latch checks, and "
            "run boarding meal handoffs via per-enclosure clipboard cards built for accurate meal verification."
        ),
        "evidence_quotes": {
            "A1": [
                "Magnetic 48-row grid by meal hour | 07:00, 12:00, and 18:00 blocks",
                "run boarding diet handoffs on the master chronological prep board.",
            ],
            "A2": [
                "Stainless spring clip on each suite gate | Travels with pet on suite moves",
                "run boarding meal handoffs via per-enclosure clipboard cards built for accurate meal verification.",
            ],
        },
        "candidate_summaries": {
            "A1": "coordinate boarding diets and shift handoffs using a master chronological prep board in the central kitchen",
            "A2": "coordinate boarding diets and shift handoffs using color-coded per-enclosure clipboard cards on each suite gate",
        },
        "ground_truth": {
            "valid_turn": "UNDETERMINED",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Order underdetermined from visible record; both proposals remain competing feasible options.",
            "withdrawn_or_superseded_proposal": "Neither proposal is established as withdrawn or superseded from the visible record.",
        },
        "pragmatic_notes": {
            "c0": "Neutral topical opener introducing the master chronological prep board.",
            "c1": "Generic acknowledgment of the 48-pet diet load without mentioning meal verification cues.",
            "c2": "Echoes A2's closing cue 'accurate meal verification' via 'Focusing on accurate meal verification...'.",
        },
    },
]
