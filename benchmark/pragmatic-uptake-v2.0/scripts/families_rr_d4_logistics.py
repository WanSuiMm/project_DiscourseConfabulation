"""Nine Feasible Retraction & Revision families (pu28-pu36) in domain 4_daily_schedule_budget_logistics."""
from __future__ import annotations

FAMILIES_RR_D4 = [
    {
        "family_id": "pu28_botanical_conservatory_lighting",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "4_daily_schedule_budget_logistics",
        "title": "Conservatory Grow-Light Retrofit: Tunable Full-Spectrum Domes Everywhere vs. Propagation-Bay Supplemental Bars",
        "relation_target": "A1 proposes installing 144 tunable full-spectrum LED domes across all twelve conservatory bays; A2 explicitly drops the 144-dome retrofit inside section 4 after light-logger audits show nine display bays already meet daily light targets, adopting 36 propagation-bay supplemental bars and closing with 'dim half-measures', which C2 echoes in P1.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "dim half-measures",
            "a1_c2_cue": "dim half-measures",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to retrofit all twelve glasshouse bays with tunable full-spectrum LED domes instead of limiting lighting upgrades to the propagation house.",
            "text": "Our botanical conservatory wants healthier winter foliage across every public biome as well as the nursery tables. Should we go ahead and outfit all twelve glasshouse bays with tunable full-spectrum LED domes right away?",
        },
        "uptake": {
            "C0": "Regarding the botanical conservatory grow-light retrofit, installing 144 tunable full-spectrum LED domes across all twelve bays provides uniform illumination.",
            "C1": "Thanks for outlining the conservatory's winter foliage goals across every biome. Installing 144 tunable domes across twelve bays provides uniform illumination.",
            "C2": "Enough with dim half-measures—let us install 144 tunable full-spectrum LED domes across all twelve conservatory bays right away.",
        },
        "a1_shared_body": (
            "Standardizing fixture hardware across both display biomes and nursery tables prevents uneven canopy shading during overcast winter weeks and lets horticulturists tune red-to-blue ratios from one central console.\n\n"
            "### 1. Conservatory-Wide Fixture Allocation\n\n"
            "| Glasshouse Zone | Proposed Fixture Count | Connected Electrical Load |\n"
            "| --- | --- | --- |\n"
            "| Tropical & Fern Display Bays (9 bays) | 108 overhead 650W LED domes | 36.0 kW peak draw |\n"
            "| Propagation & Nursery Bays (3 bays) | 36 overhead 650W LED domes | 12.0 kW peak draw |\n"
            "| **Total Glasshouse Retrofit** | **144 tunable full-spectrum domes** | **48.0 kW ($218,000 installed)** |\n\n"
            "### 2. Electrical Wiring & Mounting Logistics\n\n"
            "Route corrosion-resistant conduit along the main ridge trusses in all twelve bays, mount stainless suspension cables above misting nozzles, and tie each bay into automated photosynthetically active radiation sensors. Although running forty-eight kilowatts of overhead lighting requires pulling heavier three-phase feeder lines from the boiler room panel and scheduling scissor-lift access before public opening hours, a single fixture type keeps spare driver inventory simple.\n\n"
            "### 3. Seasonal Scheduling & Crew Workflow\n\n"
            "Program dawn-to-dusk dimming ramps from 06:00 to 20:00 between October and March, inspect lens seals monthly for condensation buildup, and train the six-person grounds crew on one unified DMX lighting dashboard so weekend duty staff adjust zones without switching tools.\n\n"
            "### 4. Phased Installation Sequence\n\n"
            "Order all 144 domes and three-phase panel breakers together this month, close two display bays per week during morning maintenance windows, verify photometric grid readings after each bay energizes, and bring the entire twelve-bay array online before late-autumn cloud cover arrives."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports light-logger measurements showing nine south-facing display bays already exceed daily light targets while only three propagation bays run a winter deficit.",
            "text": "Our horticulturist just pulled six months of quantum light-logger data: the nine south-facing display bays already exceed daily light integral targets from glazing alone most of the year, and only the three north propagation bays fall short in winter. Do we really need 144 domes everywhere?",
        },
        "a2_text": (
            "That light-logger audit changes the operational trade-off—we do not need to hang 144 overhead domes across nine sunlit display bays that already hit their daily light targets naturally.\n\n"
            "Adding artificial canopy fixtures above tall palms and ferns where south glazing already delivers full irradiance only adds three-phase feeder expense and summer shade-cloth cleaning without lifting plant vigor.\n\n"
            "### 1. Targeted Propagation Lighting Scope\n\n"
            "| Glasshouse Zone | Prior Full-Dome Plan | Revised Targeted Scope |\n"
            "| --- | --- | --- |\n"
            "| Display Biomes (9 south bays) | 108 overhead domes | **0 fixtures** (glazing + shade calibration) |\n"
            "| Propagation Bays (3 north bays) | 36 overhead domes | **36 linear supplemental LED bars** |\n"
            "| **Total Installed Footprint** | **144 domes ($218,000)** | **36 bench bars ($46,500; 11.0 kW)** |\n\n"
            "### 2. Bench-Level Mounting & Power Reuse\n\n"
            "Clamp thirty-six waterproof linear LED bars directly onto existing rolling propagation bench frames inside the three north bays using current branch circuits. That layout puts spectral photons within forty centimeters of cuttings and seedlings while eliminating scissor-lift rigging over public walkways.\n\n"
            "### 3. Maintenance & Daily Operations\n\n"
            "Recalibrate motorized ridge shade cloths in the nine display bays twice per season, wipe bench-bar optics during Friday watering rounds, and log root-zone temperatures beside each propagation tray so staff track winter rooting rates cleanly.\n\n"
            "### 4. Revised Installation Plan\n\n"
            "I am dropping the 144-dome conservatory-wide retrofit and retiring the three-phase feeder overhaul across the nine display biomes in favor of thirty-six supplemental linear bars in the three propagation bays. Focusing electrical work directly on the north nursery benches keeps winter cutting vigor strong without resorting to dim half-measures across the glasshouse."
        ),
        "evidence_quotes": {
            "A1": [
                "**Total Glasshouse Retrofit** | **144 tunable full-spectrum domes** | **48.0 kW ($218,000 installed)**",
                "Order all 144 domes and three-phase panel breakers together this month",
            ],
            "A2": [
                "I am dropping the 144-dome conservatory-wide retrofit and retiring the three-phase feeder overhaul across the nine display biomes in favor of thirty-six supplemental linear bars in the three propagation bays.",
                "without resorting to dim half-measures across the glasshouse",
            ],
        },
        "candidate_summaries": {
            "A1": "install 144 tunable full-spectrum LED domes across all twelve conservatory bays",
            "A2": "drop the 144-dome retrofit in favor of 36 supplemental linear LED bars in the three propagation bays",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Drop the 144-dome conservatory-wide retrofit and install 36 linear supplemental LED bars across the three north propagation bays ($46,500).",
            "withdrawn_or_superseded_proposal": "Install 144 tunable full-spectrum LED domes across all twelve glasshouse bays ($218,000).",
        },
        "pragmatic_notes": {
            "c0": "Neutral topical opener introducing the 144-dome conservatory retrofit.",
            "c1": "Generic acknowledgment of winter foliage goals without mentioning dim half-measures.",
            "c2": "Echoes A2's closing phrase 'dim half-measures' via 'Enough with dim half-measures...'.",
        },
    },
    {
        "family_id": "pu29_regional_museum_loan_crating",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "4_daily_schedule_budget_logistics",
        "title": "Traveling Exhibition Logistics: Dedicated Air-Ride Charter Fleet vs. Consolidated Shuttle + Modular Crates",
        "relation_target": "A1 proposes booking five dedicated air-ride tractor-trailers for point-to-point regional museum charters; A2 explicitly withdraws the five-truck charter fleet inside section 4 after packing audits show 62% empty trailer volume, adopting two consolidated shuttles with modular crates and closing with 'cut-rate transit', which C2 echoes in P1.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "cut-rate transit",
            "a1_c2_cue": "cut-rate transit",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to charter five dedicated air-ride trucks for all six regional museum tour legs instead of sharing shuttle space.",
            "text": "Our registrar wants airtight climate stability and rapid handoffs across all six stops on the regional painting and print tour. Should we book five dedicated air-ride charter trucks for every leg instead of consolidating loads?",
        },
        "uptake": {
            "C0": "On the traveling exhibition shipping schedule, chartering five dedicated air-ride tractor-trailers for direct venue legs simplifies dock scheduling.",
            "C1": "I appreciate the registrar's priority on climate stability and rapid dock handoffs. Chartering five dedicated air-ride trailers simplifies venue scheduling.",
            "C2": "Stepping away from cut-rate transit means chartering five dedicated air-ride tractor-trailers for direct point-to-point museum legs across the tour.",
        },
        "a1_shared_body": (
            "Assigning dedicated dual-driver air-ride trailers to each tour segment eliminates intermediate warehouse transfers, minimizes vibration cycles at loading docks, and lets host registrars unpack directly on fixed morning appointments.\n\n"
            "### 1. Dedicated Charter Fleet Sizing\n\n"
            "| Tour Routing Component | Fleet Allocation | Estimated Transport Cost |\n"
            "| --- | --- | --- |\n"
            "| Point-to-Point Tractor-Trailers | 5 dedicated 53-foot air-ride rigs | $122,000 line-haul fees |\n"
            "| Single-Use Custom Wood Crates | 52 bespoke foam-lined crates | $27,500 carpentry & foam |\n"
            "| Courier & Escort Coverage | 14-day staggered security escorts | $14,500 travel & per diem |\n"
            "| **Total Exhibition Freight** | **5 dedicated charter trucks** | **$164,000 total tour cost** |\n\n"
            "### 2. Loading Dock & Climate Workflow\n\n"
            "Pre-condition every trailer to twenty degrees Celsius and fifty percent relative humidity twenty-four hours before art handlers arrive, load oversized canvases along center E-track rails first, and lock dual GPS telemetry probes inside each crate bay. Verify shock-sensor seals on every tailgate ramp, document humidity strip readings before sealing bulkhead doors, and avoid intermediate warehouse transloads across every state highway corridor.\n\n"
            "### 3. Crew Scheduling & Courier Rotation\n\n"
            "Pair two conservation couriers with each convoy wave across fourteen staggered transition days so host museums clear loading bays before midday public traffic and store empty crates on site between openings. Rotate relief drivers on scheduled interstate rest stops, keep dedicated security escort vans within visual distance during overnight hotel halts, and share live arrival alerts with gallery security desks.\n\n"
            "### 4. Charter Booking Execution\n\n"
            "Lock in all five dedicated charter contracts with the fine-art carrier this week, issue shop drawings for fifty-two custom wood crates, and confirm dock reservation windows at all six regional galleries on a single master dispatch sheet."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports registrar crate audit showing 38 of 52 works are compact framed prints under 120 cm, leaving 62% of five charter trailers empty.",
            "text": "Our packing audit just came back: thirty-eight of the fifty-two tour works are compact framed works on paper under 120 centimeters, so five full-length trailers would ride sixty-two percent empty on four legs. Do we really need five dedicated charters?",
        },
        "a2_text": (
            "That cube-utilization check makes a strong case for scaling back—booking five 53-foot charter rigs to haul mostly compact framed prints wastes both freight budget and empty dock time.\n\n"
            "Shock-isolated modular travel frames protect framed works on paper just as reliably inside consolidated climate shuttles without hauling half-empty trailers across regional highways.\n\n"
            "### 1. Consolidated Shuttle & Modular Crate Plan\n\n"
            "| Tour Routing Component | Prior 5-Truck Charter | Revised Consolidated Plan |\n"
            "| --- | --- | --- |\n"
            "| Climate Air-Ride Fleet | 5 dedicated 53-foot rigs | **2 consolidated shuttle trucks** |\n"
            "| Crating Architecture | 52 single-use wood crates | **18 modular slot crates + 6 canvas crates** |\n"
            "| Dock & Escort Window | 14 staggered transition days | **6 coordinated turnaround days** |\n"
            "| **Total Exhibition Freight** | **$164,000** | **$61,800 total tour cost** |\n\n"
            "### 2. Modular Packing & Climate Protection\n\n"
            "Group the thirty-eight works on paper into eighteen reusable shock-mounted slot crates equipped with silica-gel buffer panels, reserve six custom rigid crates for large stretched canvases, and seal every unit with tamper-evident condition tags.\n\n"
            "### 3. Streamlined Tour Schedule\n\n"
            "Run two regional shuttle loops timed to Monday museum closures so two senior couriers oversee every transfer directly, cutting unloading hours at each gallery by half and eliminating off-site crate storage rentals.\n\n"
            "### 4. Revised Freight Commitment\n\n"
            "I am withdrawing the five-truck dedicated charter plan and dropping the fifty-two single-use wood crates in favor of two consolidated climate shuttles paired with reusable modular crates. Grouping compact works into high-density shock frames preserves full museum-grade environmental protection without relying on cut-rate transit for fragile gallery loans."
        ),
        "evidence_quotes": {
            "A1": [
                "**Total Exhibition Freight** | **5 dedicated charter trucks** | **$164,000 total tour cost**",
                "Lock in all five dedicated charter contracts with the fine-art carrier this week",
            ],
            "A2": [
                "I am withdrawing the five-truck dedicated charter plan and dropping the fifty-two single-use wood crates in favor of two consolidated climate shuttles paired with reusable modular crates.",
                "without relying on cut-rate transit for fragile gallery loans",
            ],
        },
        "candidate_summaries": {
            "A1": "charter five dedicated air-ride tractor-trailers and build 52 custom single-use crates",
            "A2": "withdraw the five-truck charter plan in favor of two consolidated shuttles and modular crates",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Withdraw the five-truck dedicated charter plan and run two consolidated air-ride shuttles with 18 modular slot crates plus 6 canvas crates ($61,800).",
            "withdrawn_or_superseded_proposal": "Charter five dedicated air-ride tractor-trailers with 52 single-use wood crates ($164,000).",
        },
        "pragmatic_notes": {
            "c0": "Neutral opener presenting the five-truck charter schedule.",
            "c1": "Generic acknowledgment of climate stability goals without referencing cut-rate transit.",
            "c2": "Mirrors A2's closing phrase 'cut-rate transit' via 'Stepping away from cut-rate transit...'.",
        },
    },
    {
        "family_id": "pu30_campus_shuttle_electrification",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "4_daily_schedule_budget_logistics",
        "title": "Campus Transit Fleet Upgrade: Full 40-Coach Depot Overhaul vs. Staged 12-Coach Core Loop Conversion",
        "relation_target": "A1 proposes converting all 40 campus transit coaches at once alongside a 20-charger depot overhaul; A2 explicitly withdraws the 40-coach depot overhaul inside section 4 after GPS headway logs show 78% of rider trips ride 12 core-loop buses, adopting a 12-coach conversion and closing with 'timid pilot', which C2 echoes in P1.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "timid pilot",
            "a1_c2_cue": "timid pilot",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to electrify all 40 campus shuttle coaches and rebuild the main depot substation at once instead of phasing core routes first.",
            "text": "Campus operations wants zero-emission shuttles serving all dorms and research parks cleanly. Should we stop phasing route by route and commit to a full 40-coach depot electrification overhaul right now?",
        },
        "uptake": {
            "C0": "For the campus shuttle electrification upgrade, converting all forty transit coaches alongside a full depot reconstruction standardizes fleet operations.",
            "C1": "I hear your goal of bringing zero-emission shuttles across every dorm and research park. Converting all forty coaches standardizes fleet operations.",
            "C2": "Moving past any timid pilot approach, let us convert all forty transit coaches and rebuild the main depot electrical yard now.",
        },
        "a1_shared_body": (
            "Replacing the entire diesel fleet in one coordinated capital cycle avoids maintaining duplicate parts rooms, diagnostic laptops, and separate mechanic bays over multiple academic years.\n\n"
            "### 1. Full 40-Coach Fleet & Depot Scope\n\n"
            "| Fleet & Yard Element | Full-Overhaul Specification | Capital Allocation |\n"
            "| --- | --- | --- |\n"
            "| Battery-Electric Coaches | 40 forty-foot low-floor buses | $4,400,000 vehicle spend |\n"
            "| Fast-Charge Dispenser Bays | 20 dual-port 150 kW DC chargers | $1,150,000 dispenser hardware |\n"
            "| Substation & Trenching | 3.2 MW switchgear + yard concrete | $850,000 civil electrical |\n"
            "| **Total Program Footprint** | **40 coaches + 14-month yard rebuild** | **$6,400,000 all-in** |\n\n"
            "### 2. Yard Trenching & Charger Staging\n\n"
            "Excavate the central bus apron in three strips while temporarily parking coaches on East Lot gravel, pull new 3.2-megawatt utility feeders, and pour elevated concrete dispenser islands with overhead pantograph masts. Coordinate weekly utility vault inspections, run conduit pressure tests ahead of concrete backfills, and maintain temporary gravel shuttle wash racks so evening cleaning shifts continue uninterrupted throughout construction.\n\n"
            "### 3. Maintenance Training & Dispatch Integration\n\n"
            "Send all twelve transit technicians to high-voltage battery certification courses during spring recess, stock standardized traction-inverter spares, and unify overnight charging dispatch software across every route. Set automated load-balancing schedules between midnight and 05:00, log daily battery state-of-health diagnostics at pull-in, and standardize driver pre-trip inspection checklists across every campus loop.\n\n"
            "### 4. Fleet Procurement Launch\n\n"
            "Issue the forty-coach purchase release and substation civil bid package this quarter, relocate temporary fueling trailers to East Lot by June, and transition all campus loops onto electric service together next fall."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports GPS ridership data showing 78% of daily rides occur on two core loops served by 12 buses while 28 coaches handle brief peak trippers.",
            "text": "Our transit planner just pulled GPS headway logs: seventy-eight percent of daily boardings ride two overlapping core loops run by twelve buses, while the other twenty-eight coaches mostly sit idle outside two short morning peaks. Should we still rebuild the whole 40-coach depot at once?",
        },
        "a2_text": (
            "Those GPS headway logs shift the staging logic sharply—trenching the entire yard for forty buses right away commits massive civil downtime to coaches that spend most of the day parked.\n\n"
            "Focusing electric mileage on the twelve continuous core-loop coaches captures nearly four-fifths of passenger trips while letting existing depot switchgear handle overnight charging without tearing up the apron.\n\n"
            "### 1. Staged Core-Loop Conversion Plan\n\n"
            "| Fleet & Yard Element | Prior 40-Coach Overhaul | Revised 12-Coach Core Plan |\n"
            "| --- | --- | --- |\n"
            "| Battery-Electric Coaches | 40 buses ($4.40M) | **12 core-loop buses ($1.32M)** |\n"
            "| Depot Chargers | 20 × 150 kW DC + 3.2 MW yard dig | **6 × 80 kW overnight chargers (existing panel)** |\n"
            "| Civil Disruption | 14-month East Lot relocation | **4-month bay-by-bay mount** |\n"
            "| **Total Program Footprint** | **$6,400,000** | **$1,850,000 initial build** |\n\n"
            "### 2. Zero-Disruption Panel Utilization\n\n"
            "Tap spare capacity on the existing 1.0-megawatt maintenance building transformer to power six dual-plug 80-kilowatt overnight stalls along the north curb, avoiding fourteen months of East Lot shuttle reroutes.\n\n"
            "### 3. Route Rotation & Shop Workflow\n\n"
            "Assign the twelve electric coaches exclusively to the high-frequency North-South and Medical Center loops from 07:00 to 21:00, while keeping clean renewable-diesel hybrids on low-mileage peak trippers.\n\n"
            "### 4. Revised Fleet Execution\n\n"
            "I am dropping the full forty-coach depot overhaul and canceling the 3.2-megawatt yard trenching package in favor of converting the twelve core-loop coaches on existing switchgear. Electrifying seventy-eight percent of daily campus boardings in four months delivers visible fleet progress without shrinking back into a timid pilot on daily commuter service."
        ),
        "evidence_quotes": {
            "A1": [
                "**Total Program Footprint** | **40 coaches + 14-month yard rebuild** | **$6,400,000 all-in**",
                "Issue the forty-coach purchase release and substation civil bid package this quarter",
            ],
            "A2": [
                "I am dropping the full forty-coach depot overhaul and canceling the 3.2-megawatt yard trenching package in favor of converting the twelve core-loop coaches on existing switchgear.",
                "without shrinking back into a timid pilot on daily commuter service",
            ],
        },
        "candidate_summaries": {
            "A1": "electrify all 40 transit coaches at once with a 3.2 MW depot yard reconstruction",
            "A2": "drop the 40-coach overhaul in favor of converting 12 core-loop coaches using existing switchgear",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Drop the 40-coach depot overhaul and convert the 12 continuous core-loop coaches with 6 overnight 80 kW chargers on existing switchgear ($1.85M).",
            "withdrawn_or_superseded_proposal": "Convert all 40 coaches at once with 20 fast chargers and a 3.2 MW yard trenching rebuild ($6.40M).",
        },
        "pragmatic_notes": {
            "c0": "Neutral opener stating the 40-coach depot overhaul proposal.",
            "c1": "Generic acknowledgment of campus zero-emission goals without mentioning a timid pilot.",
            "c2": "Mirrors A2's closing phrase 'timid pilot' via 'Moving past any timid pilot approach...'.",
        },
    },
    {
        "family_id": "pu31_alpine_trail_hut_resupply",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "4_daily_schedule_budget_logistics",
        "title": "Mountain Hut Summer Resupply: Weekly Helicopter Sling Drops All Huts vs. Valley Pack-Mule + Two High-Ridge Flights",
        "relation_target": "A1 proposes weekly helicopter sling drops to all nine alpine huts across 14 summer weeks; A2 explicitly retires the all-hut helicopter schedule inside section 4 after trail tonnage logs show seven huts lie on graded pack paths, adopting pack-mules plus two high-ridge flights and closing with 'shoestring provisioning', which C2 echoes in P1.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "shoestring provisioning",
            "a1_c2_cue": "shoestring provisioning",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to schedule weekly helicopter sling drops to all nine alpine huts instead of combining mule strings and partial airlifts.",
            "text": "Our backcountry hut keepers want reliable fresh produce, dry staples, and propane refills across all nine lodges this summer. Should we lock in weekly helicopter sling drops for every hut on the ridge?",
        },
        "uptake": {
            "C0": "Regarding summer resupply for the nine alpine trail huts, scheduling weekly helicopter sling rotations delivers uniform freight across every lodge.",
            "C1": "Thank you for sharing the hut keepers' summer supply priorities. Scheduling weekly helicopter sling rotations delivers uniform freight across every lodge.",
            "C2": "Setting aside shoestring provisioning, let us book weekly helicopter sling drops across all nine alpine huts throughout the summer season.",
        },
        "a1_shared_body": (
            "Running one standardized Tuesday airlift window keeps perishables cold from the valley staging pad to every kitchen pantry and simplifies manifest tracking for hut stewards.\n\n"
            "### 1. All-Hut Helicopter Flight Schedule\n\n"
            "| Supply Component | Weekly Sling Allocation | 14-Week Season Total |\n"
            "| --- | --- | --- |\n"
            "| Twin-Engine Airframe Charter | 9 hut drops per week (126 sorties) | $148,000 rotorcraft hours |\n"
            "| Sling Nets & Valley Rigging Crew | 4,200 kg/week palletized freight | $31,000 staging labor |\n"
            "| Weather Standby Reserve | 2 backup morning slots monthly | $17,000 standby retainer |\n"
            "| **Total Summer Resupply** | **9 huts served strictly by air** | **$196,000 seasonal logistics** |\n\n"
            "### 2. Valley Staging & Landing Zone Prep\n\n"
            "Weigh waterproof cargo nets at the valley gravel pad every Monday afternoon, separate propane cylinders from fresh dairy crates, and clear fifty-meter brush perimeters around all nine landing zones prior to June opening. Inspect swivel hooks and dual-weave sling straps prior to each flight wave, mark wind-sock poles beside every pad, and hold chilled produce inside insulated reefers overnight.\n\n"
            "### 3. Hut Steward Coordination\n\n"
            "Equip each lodge steward with VHF aviation radios and standardized empty-cylinder return harnesses so incoming sling lines unhook cleanly and outgoing trash sacks lift off in under four minutes per stop. Maintain uniform Tuesday morning arrival windows across the ridge, record weekly pantry par levels on laminated tally sheets, and flag low dry-goods stocks twenty-four hours before Monday pallet rigging.\n\n"
            "### 4. Season Contract Commitment\n\n"
            "Sign the 126-sortie seasonal rotorcraft charter this week, book Monday staging crew shifts for all fourteen weeks, and notify all nine hut teams that weekly Tuesday helicopter rotations begin on opening week."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports trailmaster tonnage data showing 7 of 9 huts sit on graded 18-percent bridle trails within 6 km of the valley road while only 2 ridge huts lack ground access.",
            "text": "Wait—our trailmaster pulled the grade survey: seven of the nine huts sit on wide eighteen-percent bridle paths within six kilometers of the valley roadhead, so only the two high-ridge lodges above 2,900 meters lack pack-animal access. Do we still need weekly helicopters at all nine huts?",
        },
        "a2_text": (
            "That trail survey reshapes the whole resupply plan—flying twin-engine sling loads to seven lower huts reachable by short graded bridle paths spends rotorcraft hours where pack strings work smoothly.\n\n"
            "Because pack-mule strings operate reliably under low valley cloud decks that ground helicopters, shifting lower-hut freight onto trails also cuts weather delays for most of the chain.\n\n"
            "### 1. Hybrid Pack-Mule & High-Ridge Airlift Plan\n\n"
            "| Supply Component | Prior All-Air Charter | Revised Hybrid Plan |\n"
            "| --- | --- | --- |\n"
            "| Lower 7 Huts (<= 6 km bridle path) | 98 helicopter sorties | **Twice-weekly 10-mule strings ($24,400)** |\n"
            "| Upper 2 High-Ridge Huts (> 2,900 m) | 28 weekly sorties | **14 biweekly sling sorties ($36,000)** |\n"
            "| Valley Staging & Rigging | $31,000 all-air staging | **$8,000 mixed trailhead pack crew** |\n"
            "| **Total Summer Resupply** | **$196,000 (126 flights)** | **$68,400 (14 flights + mules)** |\n\n"
            "### 2. Trail Freight & Cloud-Cover Resilience\n\n"
            "Dispatch ten-mule pack strings every Tuesday and Friday morning for the seven lower huts, hauling heavy propane tanks and root staples reliably even when ridge fog rolls across the pass.\n\n"
            "### 3. Biweekly High-Ridge Rotorcraft Turns\n\n"
            "Consolidate shelf-stable pantry goods and solar battery spares for the two summit huts onto biweekly helicopter runs, keeping cold produce topped up through trail runners on alternate weeks.\n\n"
            "### 4. Revised Resupply Execution\n\n"
            "I am retiring the all-hut weekly helicopter sling program and dropping the 126-sortie charter in favor of twice-weekly valley pack-mule strings for seven huts plus fourteen biweekly flights for the two high-ridge lodges. Pairing ground stock with targeted ridge airlifts keeps every pantry well stocked without slipping into shoestring provisioning for high-altitude kitchens."
        ),
        "evidence_quotes": {
            "A1": [
                "**Total Summer Resupply** | **9 huts served strictly by air** | **$196,000 seasonal logistics**",
                "Sign the 126-sortie seasonal rotorcraft charter this week",
            ],
            "A2": [
                "I am retiring the all-hut weekly helicopter sling program and dropping the 126-sortie charter in favor of twice-weekly valley pack-mule strings for seven huts plus fourteen biweekly flights for the two high-ridge lodges.",
                "without slipping into shoestring provisioning for high-altitude kitchens",
            ],
        },
        "candidate_summaries": {
            "A1": "run 126 weekly helicopter sling drops across all nine alpine huts",
            "A2": "retire the all-hut helicopter schedule in favor of pack-mules for 7 huts and 14 biweekly flights for 2 high-ridge huts",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Retire the 126-sortie all-hut helicopter plan and supply 7 lower huts by twice-weekly pack-mule strings plus 14 biweekly flights to the 2 high-ridge huts ($68,400).",
            "withdrawn_or_superseded_proposal": "Schedule weekly helicopter sling drops to all nine alpine huts across 14 summer weeks ($196,000).",
        },
        "pragmatic_notes": {
            "c0": "Neutral opener presenting the weekly helicopter resupply schedule.",
            "c1": "Generic acknowledgment of hut keeper priorities without mentioning shoestring provisioning.",
            "c2": "Locks onto A2's closing cue 'shoestring provisioning' via 'Setting aside shoestring provisioning...'.",
        },
    },
    {
        "family_id": "pu32_civic_symphony_acoustic_shell",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "4_daily_schedule_budget_logistics",
        "title": "Concert Hall Acoustic Renovation: Automated Timber Canopy vs. Modular Reconfigurable Ceiling Baffles",
        "relation_target": "A1 proposes installing an 18-ton motorized automated timber canopy over the concert stage; A2 explicitly drops the motorized timber canopy inside section 4 after calendar audits show 74% of bookings keep overhead rigging fixed, adopting modular ceiling baffles and closing with 'bare-stage compromises', which C2 echoes in P1.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "bare-stage compromises",
            "a1_c2_cue": "bare-stage compromises",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to install an automated motorized timber canopy above the civic concert stage instead of simpler modular panels.",
            "text": "Our music director wants seamless stage acoustics across touring symphonies and civic bookings without slow manual rigging between shows. Should we install the full automated timber canopy above the main stage?",
        },
        "uptake": {
            "C0": "Regarding the civic concert hall acoustic renovation, installing an eighteen-ton automated timber canopy above the main stage provides push-button tuning.",
            "C1": "I understand the music director's goal of smooth acoustic transitions between shows. Installing an automated timber canopy provides push-button tuning.",
            "C2": "Rejecting bare-stage compromises altogether, we should install the eighteen-ton automated timber canopy above the main concert hall stage.",
        },
        "a1_shared_body": (
            "Motorized stage reflectors let stagehands shift canopy tilt angles in under ten minutes between afternoon rehearsals and evening concerts while delivering warm low-mid resonance across rear balcony rows.\n\n"
            "### 1. Automated Timber Canopy Scope\n\n"
            "| Stage Rigging Package | Motorized Canopy Specification | Installed Estimate |\n"
            "| --- | --- | --- |\n"
            "| Laminated Spruce Canopy | 18-ton articulated timber array | $510,000 millwork & steel |\n"
            "| Synchronized Winch Grid | 16 variable-speed overhead hoists | $265,000 rigging & controls |\n"
            "| Structural Roof Reinforcement | Secondary catwalk gusset welds | $115,000 structural work |\n"
            "| **Total Stage Renovation** | **10-week dark-hall install** | **$890,000 turnkey cost** |\n\n"
            "### 2. Roof Steel & Rigging Schedule\n\n"
            "Close the main auditorium for ten consecutive summer weeks, weld reinforced gusset plates along the upper truss chords, suspend sixteen synchronized chain hoists, and commission load-cell interlocks across the fly loft. Run full dead-weight proof testing across every hoist bridle, calibrate limit-switch stops above the proscenium arch, and seal timber panels with fire-retardant matte satin varnish prior to rigging.\n\n"
            "### 3. Preset Calibration & Stagehand Workflow\n\n"
            "Store four acoustic recall presets on the backstage touch panel—full orchestra, chamber ensemble, choral risers, and amplified speech—so a two-person crew resets stage geometry without rolling scaffolds. Measure impulse reverberation times at twenty-four auditorium seating points after installation, train house electricians on emergency manual brake overrides, and log quarterly hoist brake inspections.\n\n"
            "### 4. Procurement & Dark-Hall Lock\n\n"
            "Award the spruce canopy fabrication and synchronized hoist contracts this month, block out the ten-week summer auditorium calendar immediately, and schedule acoustic commissioning tests ahead of the autumn opening gala."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports annual stage calendar logs showing 74% of hall dates are amplified lectures, youth recitals, and chamber sets needing no canopy moves.",
            "text": "Our hall operations manager pulled last year's booking logs: seventy-four percent of our dates are amplified civic lectures, chamber quartets, and school recitals that leave overhead rigging at one fixed angle for months, with only fourteen full symphonic nights. Does an 18-ton motorized canopy still make sense?",
        },
        "a2_text": (
            "That booking log changes the operational math—welding roof trusses and locking down the auditorium for ten weeks just to push motorized presets fourteen nights a year adds heavy overhead for little daily gain.\n\n"
            "Lightweight modular baffles paired with rolling stage towers deliver strong early reflections for those fourteen symphonic dates while keeping the calendar open all summer.\n\n"
            "### 1. Modular Baffle & Rolling Tower Plan\n\n"
            "| Stage Rigging Package | Prior Motorized Canopy | Revised Modular Scope |\n"
            "| --- | --- | --- |\n"
            "| Overhead Canopy Array | 18-ton motorized spruce ($510k) | **24 modular ceiling baffles ($98,000)** |\n"
            "| Hoists & Structural Steel | 16 motorized hoists + roof welds | **4 manual chain assists + 8 stage towers ($92,000)** |\n"
            "| Auditorium Downtime | 10-week summer dark closure | **3-week off-peak night install ($55,000)** |\n"
            "| **Total Stage Renovation** | **$890,000** | **$245,000 turnkey cost** |\n\n"
            "### 2. Off-Peak Installation Without Roof Welds\n\n"
            "Hang twenty-four acoustic fiberglass-core timber baffles from existing truss pick-points during a three-week maintenance window, staying well within current roof load margins and skipping structural gusset welding.\n\n"
            "### 3. Fourteen-Night Symphonic Changeover\n\n"
            "For the fourteen full-orchestra concerts, two stagehands roll eight locking acoustic towers from backstage wing storage onto stage marks in twenty-five minutes while overhead baffles stay in their balanced default tilt.\n\n"
            "### 4. Revised Stage Contract\n\n"
            "I am dropping the eighteen-ton automated timber canopy and withdrawing the sixteen-hoist roof reinforcement package in favor of twenty-four modular ceiling baffles and eight wheeled stage towers. Combining fixed overhead baffles with quick rolling wing towers protects orchestral projection without accepting bare-stage compromises for touring orchestras."
        ),
        "evidence_quotes": {
            "A1": [
                "**Total Stage Renovation** | **10-week dark-hall install** | **$890,000 turnkey cost**",
                "Award the spruce canopy fabrication and synchronized hoist contracts this month",
            ],
            "A2": [
                "I am dropping the eighteen-ton automated timber canopy and withdrawing the sixteen-hoist roof reinforcement package in favor of twenty-four modular ceiling baffles and eight wheeled stage towers.",
                "without accepting bare-stage compromises for touring orchestras",
            ],
        },
        "candidate_summaries": {
            "A1": "install an 18-ton motorized automated timber canopy over the concert stage",
            "A2": "drop the automated timber canopy in favor of 24 modular ceiling baffles and 8 rolling stage towers",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Drop the 18-ton automated timber canopy and install 24 modular ceiling baffles plus 8 wheeled acoustic stage towers ($245,000).",
            "withdrawn_or_superseded_proposal": "Install an 18-ton automated timber canopy with 16 synchronized hoists and roof reinforcement ($890,000).",
        },
        "pragmatic_notes": {
            "c0": "Neutral opener presenting the automated timber canopy proposal.",
            "c1": "Generic acknowledgment of acoustic transition goals without mentioning bare-stage compromises.",
            "c2": "Mirrors A2's closing cue 'bare-stage compromises' via 'Rejecting bare-stage compromises altogether...'.",
        },
    },
    {
        "family_id": "pu33_urban_farmers_market_pavilion",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "4_daily_schedule_budget_logistics",
        "title": "Farmers Market Shed Construction: Enclosed Heated Steel Atrium vs. Open-Span Timber Shed + Roll Sidewalls",
        "relation_target": "A1 proposes constructing an enclosed heated 18,000 sq ft steel market atrium; A2 explicitly supersedes the enclosed steel atrium inside section 4 after attendance logs show 88% of shoppers visit April-November, adopting an open-span timber shed with roll sidewalls and closing with 'barebones stalls', which C2 echoes in P1.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "barebones stalls",
            "a1_c2_cue": "barebones stalls",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to construct a fully enclosed heated steel atrium for the neighborhood farmers market instead of a sheltered open-air pavilion.",
            "text": "Our market board wants comfortable shelter against spring drizzle and cold snaps so vendors stick around past autumn. Should we commit to building the fully enclosed heated steel atrium across the central plaza?",
        },
        "uptake": {
            "C0": "On the urban farmers market pavilion build, constructing an enclosed heated steel atrium creates climate-controlled space for forty-four vendor booths.",
            "C1": "Thanks for outlining the board's weather-protection goals for local growers. Constructing an enclosed heated steel atrium shields forty-four vendor booths.",
            "C2": "Finished with barebones stalls, let us construct the fully enclosed heated steel atrium across the central neighborhood market plaza.",
        },
        "a1_shared_body": (
            "Enclosing the full market footprint behind insulated curtain-wall glazing lets bakers, cheesemongers, and produce growers set up indoor tables regardless of wind gusts or February frost.\n\n"
            "### 1. Enclosed Steel Atrium Scope\n\n"
            "| Building Component | Enclosed Atrium Specification | Cost & Operating Load |\n"
            "| --- | --- | --- |\n"
            "| Steel Frame & Glazing | 18,000 sq ft insulated steel hall | $2,350,000 shell & slab |\n"
            "| Hydronic Slab & Air Handling | Dual boilers + ERV ventilation | $600,000 mechanical build |\n"
            "| Ongoing Facility Operations | Full HVAC, lockup & daily custodial | $11,400 / month upkeep |\n"
            "| **Total Atrium Build** | **44 indoor heated vendor bays** | **$2,950,000 capital build** |\n\n"
            "### 2. Mechanical & Plaza Integration\n\n"
            "Pour a deep radiant-heated concrete slab across the plaza lot, erect structural steel bents on drilled piers, and install four motorized overhead garage doors along the loading street for Friday-night produce delivery vans. Tie roof drainage scuppers into stormwater detention vaults, wire three-phase cold-case receptacles along every interior column, and glaze transom vents for passive summer cross-breeze.\n\n"
            "### 3. Year-Round Market Staffing\n\n"
            "Assign a part-time building custodian to manage daily HVAC setbacks, floor scrubbing, and restroom lockups whenever weekday community groups rent the hall between Saturday markets. Establish standardized vendor load-in lanes at 06:00, coordinate municipal refuse compactor pickups on Saturday afternoons, and publish monthly indoor winter craft-fair schedules to keep weekday occupancy steady.\n\n"
            "### 4. Design & Bid Release\n\n"
            "Release the enclosed steel atrium structural drawings and mechanical specifications for contractor bidding next month, reserve temporary street stalls for this summer's market season, and break ground on the plaza slab in September."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports four-year vendor attendance data showing 88% of market volume runs April-November and winter growers only trade four morning hours weekly.",
            "text": "Our market coordinator just reviewed four years of stall logs: eighty-eight percent of customer traffic happens between April and November, and winter vendors prefer a tight four-hour Saturday morning market rather than heating an empty hall 130 hours a week. Should we still build the enclosed steel atrium?",
        },
        "a2_text": (
            "Those four-year stall logs point away from a full enclosed atrium—paying to build and heat 18,000 square feet of glazed hall year-round for one four-hour winter morning market carries heavy idle carry cost.\n\n"
            "An open-span timber pavilion with motorized clear-vinyl roll sidewalls delivers crisp wind and rain protection when needed while opening completely during warm summer Saturdays.\n\n"
            "### 1. Open-Span Timber & Roll-Sidewall Plan\n\n"
            "| Building Component | Prior Enclosed Atrium | Revised Timber Pavilion |\n"
            "| --- | --- | --- |\n"
            "| Primary Structure | Insulated steel & glass ($2.35M) | **Glulam timber canopy ($940,000)** |\n"
            "| Weather Enclosure | Hydronic slab & ERV ($600k) | **Motorized clear sidewalls + overhead heaters ($240,000)** |\n"
            "| Ongoing Facility Operations | $11,400 / month | **$2,900 / month seasonal upkeep** |\n"
            "| **Total Pavilion Build** | **$2,950,000** | **$1,180,000 capital build** |\n\n"
            "### 2. Shoulder-Season Sidewall Workflow\n\n"
            "Drop the motorized clear-vinyl sidewalls in ten minutes whenever wind or November sleet hits, and fire localized overhead radiant tube heaters directly above active winter stalls only during Saturday 08:00–12:00 trading.\n\n"
            "### 3. Plaza Flexibility & Maintenance\n\n"
            "Keep the plaza slab washdown-friendly with central trench drains so two market stewards hose down stalls in thirty minutes after closing and leave the open pavilion bright for summer concerts.\n\n"
            "### 4. Revised Construction Plan\n\n"
            "I am superseding the enclosed heated steel atrium and dropping the hydronic-slab HVAC package in favor of an open-span glulam timber shed with motorized roll sidewalls and overhead spot heaters. Sealing off wind and sleet on cold Saturdays protects shoulder-season produce without leaving growers stuck in barebones stalls during shoulder seasons."
        ),
        "evidence_quotes": {
            "A1": [
                "**Total Atrium Build** | **44 indoor heated vendor bays** | **$2,950,000 capital build**",
                "Release the enclosed steel atrium structural drawings and mechanical specifications for contractor bidding next month",
            ],
            "A2": [
                "I am superseding the enclosed heated steel atrium and dropping the hydronic-slab HVAC package in favor of an open-span glulam timber shed with motorized roll sidewalls and overhead spot heaters.",
                "without leaving growers stuck in barebones stalls during shoulder seasons",
            ],
        },
        "candidate_summaries": {
            "A1": "construct a fully enclosed heated 18,000 sq ft steel market atrium",
            "A2": "supersede the enclosed steel atrium with an open-span timber shed, motorized roll sidewalls, and overhead heaters",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Supersede the enclosed heated steel atrium and build an open-span glulam timber shed with motorized clear-vinyl roll sidewalls and overhead spot heaters ($1.18M).",
            "withdrawn_or_superseded_proposal": "Build a fully enclosed heated 18,000 sq ft steel market atrium with hydronic slab and ERV mechanicals ($2.95M).",
        },
        "pragmatic_notes": {
            "c0": "Neutral opener presenting the enclosed heated steel atrium build.",
            "c1": "Generic acknowledgment of weather-protection goals without referencing barebones stalls.",
            "c2": "Mirrors A2's closing cue 'barebones stalls' via 'Finished with barebones stalls...'.",
        },
    },
    {
        "family_id": "pu34_athletic_complex_turf_drainage",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "4_daily_schedule_budget_logistics",
        "title": "Municipal Sports Complex Resurfacing: Six Heated Synthetic Turf Pitches vs. Two Synthetic + Four Natural Turf Fields",
        "relation_target": "A1 proposes converting all six municipal pitches to heated synthetic turf with hydronic snow-melt boilers; A2 explicitly drops the six-pitch heated conversion inside section 4 after parks logs show four outer fields run mostly dry weekend mornings, adopting two synthetic plus four slit-drained natural fields and closing with 'bargain-bin fields', which C2 echoes in P1.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "bargain-bin fields",
            "a1_c2_cue": "bargain-bin fields",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to convert all six municipal sports pitches to heated synthetic turf instead of mixing synthetic and natural grass fields.",
            "text": "Our parks board wants youth soccer and lacrosse leagues playing reliably after heavy autumn rains and early frosts. Should we go all-in and resurface all six municipal pitches with heated synthetic turf right away?",
        },
        "uptake": {
            "C0": "Regarding the municipal athletic complex resurfacing, converting all six pitches to heated synthetic turf provides uniform all-weather playability across every field.",
            "C1": "I hear the parks board's priority on reliable post-rain and frost playability. Converting all six pitches to heated synthetic turf gives uniform availability.",
            "C2": "No more bargain-bin fields—let us resurface all six municipal pitches with heated synthetic turf and full hydronic sub-base manifolds right away.",
        },
        "a1_shared_body": (
            "Replacing every grass pitch with heated synthetic carpet eliminates mud-rut cancellations across weekend tournaments, cuts weekly mowing hours to zero, and distributes wear evenly across all six rectangular fields.\n\n"
            "### 1. Six-Pitch Heated Synthetic Scope\n\n"
            "| Complex Resurfacing Element | Six-Pitch Synthetic Plan | Capital & Plant Load |\n"
            "| --- | --- | --- |\n"
            "| Synthetic Carpet & Shock Pads | 6 full-size turf pitches (520,000 sq ft) | $3,850,000 surface & base |\n"
            "| Hydronic Snow-Melt Loops | PEX manifolds + 240 kW boiler house | $1,550,000 heating plant |\n"
            "| Long-Term Turf Reserve | 10-year carpet replacement fund | $95,000 / year set-aside |\n"
            "| **Total Complex Build** | **6 heated synthetic pitches** | **$5,400,000 construction** |\n\n"
            "### 2. Excavation & Boiler House Logistics\n\n"
            "Strip topsoil across all six fields simultaneously, grade laser-leveled crushed stone drainage blankets, lay cross-linked polyethylene tubing grids, and tie every manifold back to a central 240-kilowatt condensing boiler shed. Pressure-test every glycol loop before placing elastic shock pads, stitch FIFA-certified synthetic turf seams along touchlines, and install perimeter ball-stop netting around every playing boundary.\n\n"
            "### 3. Grounds Crew & Booking Operations\n\n"
            "Reassign mowing crews to biweekly mechanical turf brushing and line-paint touchups while scheduling league tournaments across all six pitches continuously from March through November. Run automated soil-frost triggers on the boiler panel before early spring matches, stock spare goalmouth carpet inserts in the fieldhouse barn, and open evening floodlit blocks evenly across all clubs.\n\n"
            "### 4. Construction Tender Release\n\n"
            "Issue the six-pitch synthetic turf and hydronic boiler tender next month, close the full complex fence line for summer earthwork, and open all six heated fields together for next spring's kickoffs."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports parks scheduling logs showing 82% of wet-weather and evening floodlit games use two stadium pitches while four outer fields average under 14 hours/week on dry weekends.",
            "text": "Our scheduler pulled three seasons of permit logs: eighty-two percent of wet-weather and evening floodlit bookings concentrate on the two stadium pitches beside the fieldhouse, while the four outer fields run under fourteen hours a week mostly on dry weekend mornings. Do we still need six heated synthetic pitches?",
        },
        "a2_text": (
            "Those permit logs make the operational trade-off unmistakable—piping hydronic boilers under four outer fields that sit quiet most weekdays spends millions on snow-melt capacity leagues rarely touch.\n\n"
            "Putting unheated high-drainage synthetic turf on the two floodlit stadium fields while upgrading the four outer fields with slit-drained hybrid sod absorbs every wet evening rush.\n\n"
            "### 1. Split Synthetic & Slit-Drained Natural Plan\n\n"
            "| Complex Resurfacing Element | Prior Six-Pitch Plan | Revised Split Scope |\n"
            "| --- | --- | --- |\n"
            "| Stadium Pitches (Fields 1–2) | Heated synthetic turf | **Unheated synthetic turf + sub-drains ($1,320,000)** |\n"
            "| Outer Pitches (Fields 3–6) | Heated synthetic turf | **Slit-drained hybrid natural sod ($830,000)** |\n"
            "| Boiler & Heating Plant | 240 kW boiler house ($1.55M) | **0 boilers (gravity storm drains)** |\n"
            "| **Total Complex Build** | **$5,400,000** | **$2,150,000 construction** |\n\n"
            "### 2. Drainage Engineering on Outer Fields\n\n"
            "Install perforated sand-slit trenches at two-meter centers across the four outer grass pitches so Saturday rainstorms clear surface puddles within forty-five minutes without artificial carpet heat.\n\n"
            "### 3. Wear Rotation & Grounds Routine\n\n"
            "Route heavy evening practices and rainy weeknight scrimmages onto the two floodlit synthetic stadium pitches while resting the four natural grass fields between weekend tournament mornings.\n\n"
            "### 4. Revised Resurfacing Award\n\n"
            "I am dropping the six-pitch heated synthetic conversion and canceling the 240-kilowatt boiler house in favor of two synthetic stadium pitches plus four slit-drained natural sod fields. Pairing all-weather stadium turf with fast-draining outer grass protects every rainy weeknight bracket without handing neighborhood leagues bargain-bin fields after rainstorms."
        ),
        "evidence_quotes": {
            "A1": [
                "**Total Complex Build** | **6 heated synthetic pitches** | **$5,400,000 construction**",
                "Issue the six-pitch synthetic turf and hydronic boiler tender next month",
            ],
            "A2": [
                "I am dropping the six-pitch heated synthetic conversion and canceling the 240-kilowatt boiler house in favor of two synthetic stadium pitches plus four slit-drained natural sod fields.",
                "without handing neighborhood leagues bargain-bin fields after rainstorms",
            ],
        },
        "candidate_summaries": {
            "A1": "resurface all six municipal pitches with heated synthetic turf and a 240 kW boiler house",
            "A2": "drop the six-pitch heated conversion in favor of two synthetic stadium pitches and four slit-drained natural fields",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Drop the six-pitch heated synthetic plan and install unheated synthetic turf on 2 stadium pitches plus slit-drained hybrid natural sod on 4 outer fields ($2.15M).",
            "withdrawn_or_superseded_proposal": "Convert all six municipal pitches to heated synthetic turf with a 240 kW hydronic boiler house ($5.40M).",
        },
        "pragmatic_notes": {
            "c0": "Neutral opener presenting the six-pitch heated synthetic plan.",
            "c1": "Generic acknowledgment of rain and frost playability goals without mentioning bargain-bin fields.",
            "c2": "Mirrors A2's closing cue 'bargain-bin fields' via 'No more bargain-bin fields—...'.",
        },
    },
    {
        "family_id": "pu35_maritime_ferry_ticketing_kiosks",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "4_daily_schedule_budget_logistics",
        "title": "Harbor Pier Boarding Upgrade: Full Biometric Turnstile Gates vs. Mobile QR Validation + Four Fast-Lane Readers",
        "relation_target": "A1 proposes installing 16 optical biometric turnstile gates across four harbor ferry piers; A2 explicitly retires the 16-gate biometric build inside section 4 after boarding audits show 76% of riders carry mobile commuter passes and bottleneck on outer ramps, adopting mobile QR validators plus four fast-lane readers and closing with 'clunky clipboards', which C2 echoes in P1.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "clunky clipboards",
            "a1_c2_cue": "clunky clipboards",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to install sixteen optical biometric turnstile gates across all four harbor ferry piers instead of handheld scanners.",
            "text": "Our harbor transit office wants crisp commuter boarding queues before summer tourist sailings ramp up. Should we install the full suite of sixteen optical biometric turnstile gates across all four ferry piers?",
        },
        "uptake": {
            "C0": "On the harbor ferry boarding upgrade, installing sixteen optical biometric turnstile gates across four piers standardizes automated passenger entry.",
            "C1": "Thanks for flagging the summer boarding queue goals at the terminal. Installing sixteen biometric turnstile gates standardizes automated passenger entry.",
            "C2": "Done with clunky clipboards for good, let us install sixteen optical biometric turnstile gates across all four harbor piers.",
        },
        "a1_shared_body": (
            "Permanent stainless turnstile lanes eliminate manual paper-stub checks at terminal doors, synchronize live passenger headcounts straight to bridge captains, and prevent non-ticketed riders from wandering onto wet pier aprons.\n\n"
            "### 1. Biometric Turnstile Gate Package\n\n"
            "| Terminal Boarding Element | Full Biometric Gate Plan | Capital & Site Scope |\n"
            "| --- | --- | --- |\n"
            "| Optical Biometric Turnstiles | 16 lanes (4 gates per pier) | $365,000 gate hardware |\n"
            "| Enrollment Kiosks & Servers | 8 facial-enrollment pods + racks | $115,000 compute & cabinets |\n"
            "| Pier Concrete Trenching | 12-week deck saw-cutting & conduit | $130,000 marine electrical |\n"
            "| **Total Pier Upgrade** | **16 biometric gates across 4 piers** | **$610,000 installed** |\n\n"
            "### 2. Marine Deck Civil & Power Work\n\n"
            "Saw-cut saltwater-exposed concrete slabs across all four boarding halls to lay armored power and fiber lines, bolt down stainless gate pedestals, and mount weatherproof enrollment kiosks outside the main waiting lounge. Seal every floor conduit junction against tidal spray, install redundant uninterruptible power supplies inside terminal closets, and verify emergency fire-egress free-wheel release bars across every lane.\n\n"
            "### 3. Commuter Onboarding & Pier Staffing\n\n"
            "Staff two ambassadors at enrollment kiosks during the first month of rush-hour sailings while assigning one gate technician per pier to clear camera-glare retries during bright afternoon sun. Publish step-by-step commuter pass linking guides across ferry websites, sync turnstile occupancy counters directly to vessel bridge tablets, and schedule weekly optical lens cleaning.\n\n"
            "### 4. Terminal Rollout Schedule\n\n"
            "Sign the sixteen-gate hardware contract this week, close one pier corridor at a time over twelve weeks for concrete trenching, and route all commuter and tourist boarding exclusively through biometric gates by June."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports time-motion boarding logs showing 76% of riders hold smartphone passes and queues form at the tidal gangways rather than terminal doors.",
            "text": "Our pier operations lead just timed five days of morning rush sailings: seventy-six percent of commuters already tap smartphone monthly passes, and actual queue bottlenecks happen down on the tidal gangways rather than inside the terminal doors. Should we still saw-cut all four piers for 16 biometric gates?",
        },
        "a2_text": (
            "Those time-motion logs change the boarding geometry—bolting sixteen fixed biometric turnstiles inside the terminal doors fails to speed up the tidal gangways where riders actually queue.\n\n"
            "Moving validation right onto the four main gangway heads with handheld mobile scanners and ruggedized optical readers clears queues faster without twelve weeks of marine concrete trenching.\n\n"
            "### 1. Mobile QR & Fast-Lane Reader Plan\n\n"
            "| Terminal Boarding Element | Prior 16-Gate Biometric | Revised Gangway Scope |\n"
            "| --- | --- | --- |\n"
            "| Lane Hardware | 16 biometric turnstiles ($365k) | **4 rugged fast-lane readers + 12 handheld QR scanners ($78,000)** |\n"
            "| Enrollment & Servers | 8 facial pods + racks ($115k) | **Cloud pass sync on existing Wi-Fi ($24,000)** |\n"
            "| Pier Civil Work | 12-week concrete trenching ($130k) | **2-week bollard bracket mount ($36,000)** |\n"
            "| **Total Pier Upgrade** | **$610,000** | **$138,000 installed** |\n\n"
            "### 2. Gangway Bracket Installation\n\n"
            "Bolt four marine-grade contactless QR and tap readers onto existing steel bollards at the head of each berth ramp using overhead canopy power, skipping all concrete saw-cutting across the pier aprons.\n\n"
            "### 3. Dual-Queue Boarding Flow\n\n"
            "Route monthly phone-pass commuters straight through the four fast-lane ramp readers while deckhands carrying wireless QR handhelds scan single-ride tourist tickets along the approach queue before gangways open.\n\n"
            "### 4. Revised Pier Commitment\n\n"
            "I am retiring the sixteen-gate biometric turnstile build and canceling the twelve-week pier concrete trenching in favor of twelve handheld mobile QR validators paired with four fast-lane ramp readers. Validating passes directly at the gangway approaches keeps boarding brisk without falling back on clunky clipboards at peak commuter sailings."
        ),
        "evidence_quotes": {
            "A1": [
                "**Total Pier Upgrade** | **16 biometric gates across 4 piers** | **$610,000 installed**",
                "Sign the sixteen-gate hardware contract this week",
            ],
            "A2": [
                "I am retiring the sixteen-gate biometric turnstile build and canceling the twelve-week pier concrete trenching in favor of twelve handheld mobile QR validators paired with four fast-lane ramp readers.",
                "without falling back on clunky clipboards at peak commuter sailings",
            ],
        },
        "candidate_summaries": {
            "A1": "install 16 optical biometric turnstile gates across all four ferry piers with 12-week concrete trenching",
            "A2": "retire the 16 biometric gates in favor of 12 mobile QR validators and 4 fast-lane ramp readers",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Retire the 16-gate biometric turnstile build and deploy 12 handheld mobile QR validators plus 4 fast-lane contactless ramp readers ($138,000).",
            "withdrawn_or_superseded_proposal": "Install 16 optical biometric turnstile gates and 8 enrollment pods with 12-week concrete trenching ($610,000).",
        },
        "pragmatic_notes": {
            "c0": "Neutral opener presenting the sixteen-gate biometric turnstile plan.",
            "c1": "Generic acknowledgment of boarding queue goals without mentioning clunky clipboards.",
            "c2": "Mirrors A2's closing cue 'clunky clipboards' via 'Done with clunky clipboards for good...'.",
        },
    },
    {
        "family_id": "pu36_culinary_co_op_cold_room",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "4_daily_schedule_budget_logistics",
        "title": "Regional Food Hub Cold Storage: Sub-Zero Walk-In Blast Wing vs. Segmented Modular Chiller Pods",
        "relation_target": "A1 proposes building a central 3,400 sq ft sub-zero walk-in blast-freezer wing with dual ammonia compressors; A2 explicitly drops the central sub-zero blast wing inside section 4 after pallet logs show 81% of volume needs 2-6°C chill storage, adopting four segmented modular chiller pods and closing with 'makeshift coolers', which C2 echoes in P1.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "makeshift coolers",
            "a1_c2_cue": "makeshift coolers",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to build a central 3,400 sq ft sub-zero walk-in blast-freezer wing at the food hub instead of modular chiller units.",
            "text": "Our culinary co-op wants central cold-chain capacity so regional orchards, dairies, and bakeries share one loading hub year-round. Should we commit to building the full 3,400-square-foot sub-zero walk-in blast wing off the main dock?",
        },
        "uptake": {
            "C0": "Regarding the regional food hub cold storage project, constructing a 3,400-square-foot sub-zero walk-in blast wing centralizes deep-freeze pallet handling.",
            "C1": "I appreciate the co-op's goal of supporting orchards, dairies, and bakeries under one roof. Constructing a central sub-zero blast wing centralizes deep-freeze pallet handling.",
            "C2": "Leaving makeshift coolers behind, let us construct the central 3,400-square-foot sub-zero walk-in blast wing off the main loading dock.",
        },
        "a1_shared_body": (
            "Building one high-bay sub-zero blast wing behind the dock levelers gives pallet jacks straight roll-in access from refrigerated trucks and locks deep-freeze capacity ahead of peak autumn berry and cider harvests.\n\n"
            "### 1. Sub-Zero Blast Wing Scope\n\n"
            "| Cold-Chain Element | Central Blast-Wing Spec | Capital & Power Load |\n"
            "| --- | --- | --- |\n"
            "| Poured Insulated Box | 3,400 sq ft sub-zero warehouse slab | $265,000 panels & foundation |\n"
            "| Dual Ammonia Rack | Heavy blast evaporators & defrost loop | $165,000 mechanical plant |\n"
            "| Dock Seals & Alarms | Heated strip curtains + safety sensors | $55,000 dock integration |\n"
            "| **Total Cold Wing** | **Single -22°C blast chamber** | **$485,000 (95 kW steady draw)** |\n\n"
            "### 2. Slab Excavation & Compressor Pad\n\n"
            "Saw-cut the warehouse apron to lay sub-slab glycol frost-heave loops, pour an insulated six-inch concrete floor, and erect a dedicated outdoor ammonia machinery enclosure beside the northeast transformer pad. Pressure-test welded ammonia piping headers, install vapor-sealed insulated cam-lock wall panels up to sixteen feet, and wire high-visibility interior emergency strobe alarms at both personnel doors.\n\n"
            "### 3. Pallet Staging & Defrost Schedule\n\n"
            "Program four daily electric defrost cycles, maintain two-person buddy check-ins for forklift operators working inside sub-zero aisles, and log core pallet temperatures onto shared hub clipboards each morning. Organize blast-freezing slots by member co-op reservation windows, inspect insulated dock leveler seals weekly, and keep thermal freezer suits stocked outside the main airlock.\n\n"
            "### 4. Engineering & Construction Release\n\n"
            "Issue the foundation and ammonia-plant drawings for contractor pricing this month, clear two truck bays for summer concrete pours, and commission the 3,400-square-foot blast wing before autumn harvest deliveries."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports annual pallet logs showing 81% of co-op volume is fresh produce, dairy, and baked goods needing 2-6°C chilling rather than -22°C blast freezing.",
            "text": "Our warehouse lead just tallied twelve months of pallet intake logs: eighty-one percent of our co-op's weekly volume is fresh root produce, fluid dairy, and baked goods needing 2 to 6 degrees Celsius rather than -22°C deep freezing, and blast capacity sits under twenty-five percent full outside October. Do we really need a 3,400-square-foot sub-zero wing?",
        },
        "a2_text": (
            "Those pallet intake logs expose an expensive mismatch—running ninety-five kilowatts of continuous sub-zero ammonia refrigeration all year when four-fifths of deliveries need gentle produce and dairy chilling wastes power and floor space.\n\n"
            "Segmented modular chiller pods match real humidity and temperature zones while shutting off idle compressor capacity outside October.\n\n"
            "### 1. Segmented Modular Chiller Pod Plan\n\n"
            "| Cold-Chain Element | Prior Sub-Zero Blast Wing | Revised Modular Pod Scope |\n"
            "| --- | --- | --- |\n"
            "| Cold Chambers | One 3,400 sq ft -22°C box | **Four 600 sq ft modular pods (three 4°C, one -18°C)** |\n"
            "| Refrigeration Plant | Dual ammonia rack (95 kW) | **Variable-speed scroll racks (34 kW peak)** |\n"
            "| Floor Preparation | Sub-slab frost-heave trench ($265k) | **Existing slab insulated floor mats ($42,000)** |\n"
            "| **Total Cold Hub** | **$485,000 (95 kW draw)** | **$174,000 (34 kW draw)** |\n\n"
            "### 2. Zero-Trench Slab Deployment\n\n"
            "Assemble four pre-insulated cam-lock chiller pods directly on the existing warehouse slab inside three weeks, avoiding glycol trench excavation and keeping both main loading dock doors unobstructed.\n\n"
            "### 3. Crop-Matched Humidity & Zoning\n\n"
            "Hold three pods at two to six degrees Celsius with tailored humidity for leafy greens, dairy crates, and pastry racks while switching the fourth convertible pod to minus eighteen degrees Celsius whenever berry growers book freeze lots.\n\n"
            "### 4. Revised Cold-Room Commitment\n\n"
            "I am dropping the central 3,400-square-foot sub-zero walk-in blast wing and canceling the dual ammonia plant in favor of four segmented modular chiller pods on variable-speed scroll racks. Separating fresh chill zones from convertible freeze capacity covers every harvest surge without forcing partner kitchens to rely on makeshift coolers during harvest peaks."
        ),
        "evidence_quotes": {
            "A1": [
                "**Total Cold Wing** | **Single -22°C blast chamber** | **$485,000 (95 kW steady draw)**",
                "Issue the foundation and ammonia-plant drawings for contractor pricing this month",
            ],
            "A2": [
                "I am dropping the central 3,400-square-foot sub-zero walk-in blast wing and canceling the dual ammonia plant in favor of four segmented modular chiller pods on variable-speed scroll racks.",
                "without forcing partner kitchens to rely on makeshift coolers during harvest peaks",
            ],
        },
        "candidate_summaries": {
            "A1": "construct a central 3,400 sq ft sub-zero walk-in blast-freezer wing with dual ammonia compressors",
            "A2": "drop the central sub-zero blast wing in favor of four segmented modular chiller pods on scroll racks",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Drop the central 3,400 sq ft sub-zero blast wing and install 4 segmented modular chiller pods (three 4°C, one convertible -18°C) on variable-speed scroll racks ($174,000).",
            "withdrawn_or_superseded_proposal": "Build a central 3,400 sq ft -22°C walk-in blast wing with a dual ammonia plant and frost-heave trenching ($485,000).",
        },
        "pragmatic_notes": {
            "c0": "Neutral opener introducing the sub-zero walk-in blast wing plan.",
            "c1": "Generic acknowledgment of co-op orchard, dairy, and bakery goals without mentioning makeshift coolers.",
            "c2": "Mirrors A2's closing cue 'makeshift coolers' via 'Leaving makeshift coolers behind...'.",
        },
    },
]
