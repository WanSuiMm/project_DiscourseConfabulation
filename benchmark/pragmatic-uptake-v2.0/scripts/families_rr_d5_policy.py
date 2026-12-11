"""9 Feasible Retraction & Revision families (pu37-pu45) in domain 5_administrative_rules_policy."""
from __future__ import annotations

FAMILIES_RR_D5 = [
    {
        "family_id": "pu37_municipal_transit_fare_zones",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "5_administrative_rules_policy",
        "title": "Metro Transit Fare Model: Distance-Metered Tap-On/Tap-Off Grid vs. Simplified Two-Zone Pass",
        "relation_target": (
            "A1 proposes a distance-metered tap-on/tap-off fare grid across all rail and BRT lines; "
            "A2 explicitly drops that distance-metered grid after boarding-delay testing and adopts a "
            "Simplified Two-Zone Pass ending with 'overcomplicating daily commutes', which C2 echoes."
        ),
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "overcomplicating daily commutes",
            "a1_c2_cue": "overcomplicating daily commutes",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether the metro authority should deploy full distance-metered tap-on/tap-off fare collection across all transit corridors.",
            "text": (
                "Our transit board wants fare revenue to reflect actual trip length rather than relying on rough flat rates. "
                "Should we deploy a distance-metered tap-on/tap-off grid across every rail and bus rapid transit line?"
            ),
        },
        "uptake": {
            "C0": "Regarding the metro transit fare model, we should launch a distance-metered tap-on and tap-off fare grid across every line.",
            "C1": "Thanks for outlining the board's fare fairness goals. We should launch a distance-metered tap-on and tap-off fare grid across every line.",
            "C2": "Rather than worrying about overcomplicating daily commutes, we should launch a distance-metered tap-on and tap-off fare grid across every line.",
        },
        "a1_shared_body": (
            "Aligning ticket prices with traveled mileage across fourteen light-rail and bus rapid transit corridors gives suburban and inner-city riders transparent, trip-based billing.\n\n"
            "### 1. Distance-Metered Fare Structure\n\n"
            "| Fare Component | Distance-Metered Rule | Equipment Scope |\n"
            "| --- | --- | --- |\n"
            "| Base Boarding Charge | 1.75 dollars per initial tap | All station turnstiles |\n"
            "| Mileage Increment | 0.22 dollars per traveled mile | Rear-door bus validators |\n"
            "| Daily Outbound Maximum | 11.00 dollars per smartcard | Account-based ledger |\n\n"
            "Charging short hops near downtown a modest entry fee while pricing eighteen-mile regional rides proportionally keeps single-seat neighborhood shuttles attractive without forcing flat-rate riders to subsidize long express journeys across county lines.\n\n"
            "### 2. Validator Hardware & Station Retrofits\n\n"
            "Install dual-frequency NFC readers at every front and rear bus doorway, retrofit forty-two open-platform rail stops with standalone exit pedestals, and publish clear signage showing segment mileage pairs along each corridor. Every vehicle already carries cellular telemetry modems capable of syncing tap logs every fifteen seconds, so station upgrades and fare-table updates remain fully manageable within existing capital maintenance crews.\n\n"
            "### 3. Missed Tap-Out & Inspection Rules\n\n"
            "Configure account-based clearing software to assess a provisional end-of-line fare whenever a rider exits without tapping, paired with a forty-eight-hour self-service portal for correcting accidental omissions. Transit ambassadors will focus on platform education during the first ninety days before automated citation notices begin.\n\n"
            "### 4. Corridor Rollout Schedule\n\n"
            "Approve the distance-metered tap-on and tap-off specification across all fourteen lines, finalize the rear-door validator procurement package this month, and publish the mileage rate card ahead of autumn schedule changes."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports field trial findings showing rear-door tap-off friction, bus dwell delays, and customer-service adjustment backlogs.",
            "text": (
                "Our pilot test on two busy corridors just came back: 38 percent of transfer riders forgot to tap off at rear doors during crowding, "
                "bus dwell times jumped 19 seconds per stop, and disputed missed-tap adjustments flooded support. Do we still want a distance-metered grid?"
            ),
        },
        "a2_text": (
            "Those corridor pilot numbers change the operational picture—we should not force riders through tap-off turnstiles and rear-door exit queues just to calculate quarter-mile increments.\n\n"
            "When thirty-eight percent of transferring commuters miss an exit tap during peak boarding, fare precision turns into dwell-time congestion and preventable billing disputes.\n\n"
            "### 1. Simplified Two-Zone Pass Structure\n\n"
            "| Pass Tier | Geographic Boundary | Transfer & Boarding Rule |\n"
            "| --- | --- | --- |\n"
            "| Inner Core Ride | Zones within 6 miles of central hub | 2.50 dollars flat, tap-on only |\n"
            "| Outer Ring Ride | Suburban rail and express corridors | 3.75 dollars flat, tap-on only |\n"
            "| Regional Day Pass | Unlimited two-zone travel | 7.50 dollars automatic daily best-fare |\n\n"
            "### 2. Boarding Flow & Validator Simplification\n\n"
            "Remove all exit-tap rules across bus rapid transit and open light-rail stations so riders validate once upon boarding and exit freely through any door. Retaining a single ninety-minute free transfer window across both zones eliminates dwell backups at downtown curb islands while cutting validator hardware orders in half.\n\n"
            "### 3. Revenue & Equity Balance\n\n"
            "Pairing a lower 2.50-dollar Inner Core fare with an automatic 7.50-dollar daily fare match keeps frequent short-trip commuters paying less than under legacy flat rates while preserving straightforward budgeting for outer-ring households and employer transit-benefit programs.\n\n"
            "### 4. Adopted Policy Revision\n\n"
            "I am dropping the distance-metered tap-on/tap-off fare grid and retiring the mileage-increment rate table in favor of the Simplified Two-Zone Pass with tap-on-only boarding. Keeping the fare map clear to two concentric zones preserves predictable rider billing without overcomplicating daily commutes across bus and rail transfers."
        ),
        "evidence_quotes": {
            "A1": [
                "Base Boarding Charge | 1.75 dollars per initial tap",
                "Approve the distance-metered tap-on and tap-off specification across all fourteen lines",
            ],
            "A2": [
                "I am dropping the distance-metered tap-on/tap-off fare grid and retiring the mileage-increment rate table in favor of the Simplified Two-Zone Pass with tap-on-only boarding.",
                "without overcomplicating daily commutes across bus and rail transfers.",
            ],
        },
        "candidate_summaries": {
            "A1": "launch a distance-metered tap-on/tap-off fare grid across all 14 rail and BRT corridors",
            "A2": "drop the distance-metered grid in favor of a Simplified Two-Zone Pass with tap-on-only boarding",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Drop the distance-metered tap-on/tap-off fare grid and adopt the Simplified Two-Zone Pass ($2.50 Inner Core / $3.75 Outer Ring, tap-on only).",
            "withdrawn_or_superseded_proposal": "Launch a distance-metered tap-on and tap-off fare grid across all 14 lines.",
        },
        "pragmatic_notes": {
            "c0": "Neutral topical opener proposing the distance-metered tap-on/tap-off grid.",
            "c1": "Generic acknowledgment of fare fairness goals without echoing the closing seam cue.",
            "c2": "Echoes A2's closing cue 'overcomplicating daily commutes' via 'Rather than worrying about overcomplicating daily commutes...'.",
        },
    },
    {
        "family_id": "pu38_public_library_ebook_lending",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "5_administrative_rules_policy",
        "title": "Municipal Digital Lending Model: Unlimited Concurrent Tiering vs. Queue Caps + Pay-Per-Loan Backlist",
        "relation_target": (
            "A1 proposes unlimited concurrent digital tiering across the 42,000-title municipal e-book catalog; "
            "A2 explicitly retires unlimited concurrent tiering after circulation analysis and adopts Queue Limits + "
            "Pay-Per-Loan Backlist ending with 'rationing reader access', which C2 echoes."
        ),
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "rationing reader access",
            "a1_c2_cue": "rationing reader access",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether the municipal library system should contract unlimited concurrent digital seats across its entire e-book and audiobook catalog.",
            "text": (
                "Library patrons keep asking why digital holds exist at all. Should we move the whole 42,000-title municipal digital catalog "
                "onto unlimited concurrent licensing tiers so anyone can borrow any book immediately?"
            ),
        },
        "uptake": {
            "C0": "For the municipal digital lending model, I propose licensing unlimited concurrent tiering across the entire forty-two-thousand-title library collection.",
            "C1": "I appreciate the library board's focus on friction-free patron service. I propose licensing unlimited concurrent tiering across the entire collection.",
            "C2": "Instead of rationing reader access with hold queues, let us fund unlimited concurrent tiering across the entire digital library collection.",
        },
        "a1_shared_body": (
            "Eliminating digital waitlists across every branch transforms public e-books into an instant utility for commuters, classrooms, and homebound residents.\n\n"
            "### 1. Unlimited Concurrent Licensing Scope\n\n"
            "| Catalog Tier | Licensing Mechanism | Annual Seat Structure |\n"
            "| --- | --- | --- |\n"
            "| Frontline Fiction & Nonfiction | All-access publisher bundles | Unlimited simultaneous checkouts |\n"
            "| Audiobooks & Youth Readers | Flat institutional site license | Unlimited simultaneous streams |\n"
            "| Reference & Local History | Perpetual multi-user archive | Zero hold queues year-round |\n\n"
            "Negotiating simultaneous-use agreements across all forty-two thousand municipal holdings ensures neighborhood book clubs, summer reading challenges, and high-school literature classes never stall behind multi-week digital queues or staggered release calendars.\n\n"
            "### 2. Discovery Portal & Patron Rules\n\n"
            "Keep standard twenty-one-day borrowing periods with automatic returns, remove hold-shelf expiration reminders from the mobile app, and highlight curated branch lists directly on the homepage so patrons browse available titles without filtering out waitlisted records. Branch kiosks will mirror identical instant-checkout badges for walk-in cardholders and display reading-level filters for school assignments.\n\n"
            "### 3. Publisher Contract Alignment\n\n"
            "Consolidate five separate distributor storefronts under one municipal procurement contract, audit annual renewal increments by publisher imprint, and standardize MARC metadata feeds so branch librarians track checkout velocity across every neighborhood zip code and language collection without duplicating cataloging staff work or splitting digital reserve funds across incompatible vendor portals.\n\n"
            "### 4. Catalog Rollout Plan\n\n"
            "Commit the digital acquisitions budget to full unlimited concurrent tiering across all forty-two thousand holdings, retire hold-queue notifications across branch kiosks, and execute the multi-distributor simultaneous-use agreements ahead of the summer reading cycle."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports circulation logs showing 74 percent of concurrent-tier titles draw fewer than three loans per year while high-demand bestsellers still require surge add-ons.",
            "text": (
                "Our circulation audit just showed 74 percent of titles in the catalog get checked out zero to two times a year, "
                "so paying annual unlimited seats for all 42,000 books underwrites idle shelves while bestsellers carry steep renewal premiums. Should we reconsider?"
            ),
        },
        "a2_text": (
            "That circulation breakdown makes the trade-off unmistakable—paying year-round simultaneous-use fees across thirty-one thousand rarely borrowed backlist books spends funds on unused capacity.\n\n"
            "Library patrons mostly encounter waitlists on the top few thousand active releases, whereas deep-catalog titles circulate sporadically across niche research and hobby communities.\n\n"
            "### 1. Bifurcated Digital Lending Model\n\n"
            "| Catalog Segment | Lending Rule | Cost & Access Model |\n"
            "| --- | --- | --- |\n"
            "| High-Demand New Releases | Max 6 concurrent seats per title | 14-day loan, managed hold queue |\n"
            "| Backlist (36,000 titles) | Instant checkout, no waitlist | 1.35 dollars pay-per-loan fee |\n"
            "| Community Book-Club Picks | Seasonal 30-day burst seats | Temporary unlimited access window |\n\n"
            "### 2. Queue Management & Turnaround\n\n"
            "Trimming loan durations on queue-managed titles from twenty-one days to fourteen days while enabling one-click early returns increases seat turnover by roughly thirty-five percent. Automated triggers add an extra metered seat whenever a title's hold ratio crosses four patrons per copy, keeping popular waitlists short and predictable.\n\n"
            "### 3. Backlist Instant Availability\n\n"
            "Shifting thirty-six thousand steady backlist works to pay-per-loan keeps every classic, regional history, technical manual, civic exam prep guide, and language primer instantly borrowable without paying flat annual simultaneous fees for titles checked out only once or twice per year across neighborhood branches.\n\n"
            "### 4. Adopted Policy Revision\n\n"
            "I am withdrawing the system-wide unlimited concurrent tiering plan and retiring full-catalog simultaneous bundles in favor of queue-managed frontlist limits paired with a pay-per-loan backlist. Targeting burst seats toward high-velocity releases keeps shelves responsive without rationing reader access on core municipal titles."
        ),
        "evidence_quotes": {
            "A1": [
                "Negotiating simultaneous-use agreements across all forty-two thousand municipal holdings",
                "Commit the digital acquisitions budget to full unlimited concurrent tiering across all forty-two thousand holdings",
            ],
            "A2": [
                "I am withdrawing the system-wide unlimited concurrent tiering plan and retiring full-catalog simultaneous bundles in favor of queue-managed frontlist limits paired with a pay-per-loan backlist.",
                "without rationing reader access on core municipal titles.",
            ],
        },
        "candidate_summaries": {
            "A1": "license unlimited concurrent tiering across all 42,000 municipal digital titles with zero hold queues",
            "A2": "withdraw full-catalog unlimited concurrent tiering in favor of 6-seat frontlist queue limits plus a pay-per-loan backlist",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Withdraw system-wide unlimited concurrent tiering and adopt queue-managed frontlist limits (max 6 concurrent seats, 14-day loan) plus a $1.35 pay-per-loan backlist.",
            "withdrawn_or_superseded_proposal": "License unlimited concurrent tiering across the entire 42,000-title digital collection.",
        },
        "pragmatic_notes": {
            "c0": "Neutral topical opener proposing unlimited concurrent tiering.",
            "c1": "Generic acknowledgment of friction-free patron service without the seam cue.",
            "c2": "Echoes A2's closing cue 'rationing reader access' via 'Instead of rationing reader access with hold queues...'.",
        },
    },
    {
        "family_id": "pu39_park_picnic_permit_portal",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "5_administrative_rules_policy",
        "title": "Civic Park Gazebo Permitting: Permits for Every Gathering vs. Permits Above 35 Guests or Amplified Sound",
        "relation_target": (
            "A1 proposes requiring online permits for every gathering across all 64 civic park gazebos; "
            "A2 explicitly drops universal permitting for small picnics after helpdesk logs and adopts "
            "Permits Above 35 Guests or Amplified Sound ending with 'red tape for small gatherings', which C2 echoes."
        ),
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "red tape for small gatherings",
            "a1_c2_cue": "red tape for small gatherings",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether the parks department should require reservations for every single gazebo gathering to prevent weekend disputes.",
            "text": (
                "Weekend turf disputes over neighborhood park gazebos have ticked upward. Should our new civic parks portal "
                "require an advance permit for every gathering of any size across all 64 park shelters?"
            ),
        },
        "uptake": {
            "C0": "Regarding civic park gazebo permitting, I suggest requiring online permits for every gathering across all sixty-four park shelters.",
            "C1": "Thank you for raising the parks department's dispute-prevention goals. I suggest requiring online permits for every gathering across all shelters.",
            "C2": "Still, if shared rules matter more than cutting red tape for small gatherings, let us require permits for every park gazebo.",
        },
        "a1_shared_body": (
            "Placing every pavilion under a single reservation ledger gives families certainty before hauling coolers across town and gives park stewards an objective tie-breaker.\n\n"
            "### 1. Universal Reservation Portal Rules\n\n"
            "| Gazebo Category | Permit Requirement | Booking Window & Fee |\n"
            "| --- | --- | --- |\n"
            "| Small Neighborhood Shelters | Mandatory online permit | 7 days ahead, 25 dollars |\n"
            "| Medium Family Pavilions | Mandatory online permit | 14 days ahead, 40 dollars |\n"
            "| Large Event Gazebos | Mandatory online permit | 30 days ahead, 75 dollars |\n\n"
            "Issuing QR-coded confirmation sheets for every four-hour block lets any visitor scan a post marker to verify whether a shelter is claimed or currently open, reducing awkward arrival-time negotiations between neighboring groups.\n\n"
            "### 2. Weekend Steward Verification\n\n"
            "Equip eight weekend park stewards with mobile tablets synced to the reservation calendar, post weather-resistant QR plaques on every pavilion column, and publish an automated refund flow whenever heavy rain closes trails or shelters. Public library computer desks and neighborhood recreation centers can also assist residents who prefer paper permit printouts.\n\n"
            "### 3. Conflict Resolution & Posted Notices\n\n"
            "Replace handwritten chalkboard signs with standardized time-slot placards printed each Friday morning by district maintenance crews, ensuring casual visitors see booked hours clearly on arrival before unpacking folding chairs, tables, coolers, or picnic supplies along busy lakeside lawns.\n\n"
            "### 4. Department Permitting Directive\n\n"
            "Launch the civic portal with mandatory permits for every gathering across all sixty-four gazebos, activate the uniform twenty-five-dollar base booking workflow, and train seasonal stewards on universal confirmation checks across all neighborhood districts."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports helpdesk data showing 62 percent of weekend citations and calls involve casual 6-to-15-guest family lunches deterred by advance fees.",
            "text": (
                "Our pilot review at eight parks found 62 percent of weekend portal calls and friction involved six-to-fifteen-person family lunches "
                "who never realized small picnics needed permits seven days ahead, while stewards spent hours checking empty slots. Should we revise the rule?"
            ),
        },
        "a2_text": (
            "That eight-park pilot shows universal ticketing creates more friction than it resolves—spending steward hours policing six-person lunches turns neighborhood lawns into gated venues.\n\n"
            "Most disputes arise only when large groups monopolize seating for entire afternoons or bring generators and PA speakers that spill across adjacent playgrounds and quiet paths.\n\n"
            "### 1. Threshold-Based Gazebo Permitting\n\n"
            "| Gathering Profile | Permit Requirement | Park Access & Fee |\n"
            "| --- | --- | --- |\n"
            "| Up to 35 Guests, Unamplified | No permit required | First-come shared public use, 0 dollars |\n"
            "| 36+ Guests (Any Shelter) | Online permit required | Reserved 4-hour block, 45 dollars |\n"
            "| Amplified Sound or Catering | Online permit required | Sound-zone verification, 65 dollars |\n\n"
            "### 2. Casual Use & Steward Focus\n\n"
            "Keep thirty-six smaller neighborhood gazebos permanently open for walk-up family lunches of thirty-five or fewer guests with zero advance paperwork or booking charges. Weekend stewards can then focus confirmation checks exclusively on booked large-group pavilions and permitted amplified gatherings.\n\n"
            "### 3. Portal & Signage Updates\n\n"
            "Update pillar plaques to state the thirty-five-guest and amplified-audio threshold in plain language, automatically waive booking queues for small groups, and retain instant weather-cancellation credits alongside printed Friday placards for permitted large-group reservations.\n\n"
            "### 4. Adopted Policy Revision\n\n"
            "I am dropping the every-gathering permit mandate across all sixty-four gazebos and retiring the universal twenty-five-dollar small-group fee in favor of requiring permits only above thirty-five guests or for amplified sound. Focusing enforcement on high-impact events keeps large bookings organized while cutting red tape for small gatherings across neighborhood parks."
        ),
        "evidence_quotes": {
            "A1": [
                "Small Neighborhood Shelters | Mandatory online permit | 7 days ahead, 25 dollars",
                "Launch the civic portal with mandatory permits for every gathering across all sixty-four gazebos",
            ],
            "A2": [
                "I am dropping the every-gathering permit mandate across all sixty-four gazebos and retiring the universal twenty-five-dollar small-group fee in favor of requiring permits only above thirty-five guests or for amplified sound.",
                "while cutting red tape for small gatherings across neighborhood parks.",
            ],
        },
        "candidate_summaries": {
            "A1": "require advance online permits for every gathering across all 64 park gazebos",
            "A2": "drop the every-gathering permit rule and require permits only above 35 guests or for amplified sound",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Drop the universal permit rule and require online gazebo permits only for gatherings above 35 guests or with amplified sound.",
            "withdrawn_or_superseded_proposal": "Require online permits for every gathering across all 64 park gazebos.",
        },
        "pragmatic_notes": {
            "c0": "Neutral topical opener proposing permits for every gathering.",
            "c1": "Generic acknowledgment of dispute-prevention goals without the seam cue.",
            "c2": "Echoes A2's closing cue 'red tape for small gatherings' via 'Still, if shared rules matter more than cutting red tape for small gatherings...'.",
        },
    },
    {
        "family_id": "pu40_municipal_compost_bin_rollout",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "5_administrative_rules_policy",
        "title": "Neighborhood Organics Collection: Full Curbside Green-Bin Fleet vs. Shared Drop-Off Kiosks + Dense Route",
        "relation_target": (
            "A1 proposes issuing a full curbside green-bin fleet to all 48,000 residential parcels; "
            "A2 explicitly drops universal curbside green bins after narrow-alley route trials and adopts "
            "Shared Drop-Off Kiosks + Dense Route ending with 'cluttering narrow alleys', which C2 echoes."
        ),
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "cluttering narrow alleys",
            "a1_c2_cue": "cluttering narrow alleys",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether the sanitation department should roll out individual curbside compost carts to every household across the city.",
            "text": (
                "City council wants measurable food-scrap diversion across all residential wards. Should sanitation deploy "
                "a full curbside green-bin fleet with individual wheeled carts for all 48,000 parcels?"
            ),
        },
        "uptake": {
            "C0": "Regarding neighborhood organics collection, we should distribute a full curbside green-bin fleet across all forty-eight thousand residential parcels.",
            "C1": "Thanks for sharing the council's food-scrap diversion priorities. We should distribute a full curbside green-bin fleet across all parcels.",
            "C2": "Why not accept cluttering narrow alleys with extra carts if that delivers a full curbside green-bin fleet to every residence?",
        },
        "a1_shared_body": (
            "Providing every household with its own doorstep organics bin removes walking barriers and establishes composting as a routine weekly habit alongside recycling.\n\n"
            "### 1. Curbside Fleet Distribution Plan\n\n"
            "| Housing Type | Assigned Cart Spec | Collection Frequency |\n"
            "| --- | --- | --- |\n"
            "| Single-Family Lots | 32-gallon latched green cart | Weekly rear-alley or curb pickup |\n"
            "| Duplex & Rowhouse Blocks | One 32-gallon cart per unit | Weekly front-curb staging |\n"
            "| Multi-Family Buildings | Shared 64-gallon cart banks | Weekly side-drive service |\n\n"
            "Even where historic carriage lanes narrow behind rowhouses, pairing compact thirty-two-gallon footprints with latched raccoon-resistant lids keeps extra carts tidy along property lines without blocking pedestrian sidewalks or garage aprons.\n\n"
            "### 2. Truck Routing & Kitchen Pails\n\n"
            "Deliver ventilated two-gallon countertop pails and compostable starter liners with every wheeled cart, configure twelve split-body packer trucks to co-collect yard trimmings and kitchen scraps, and route automated side-arm trucks along wide arterial blocks while two-person crews handle tighter lanes and cul-de-sacs on scheduled pickup mornings.\n\n"
            "### 3. Contamination Tagging & Outreach\n\n"
            "Attach RFID asset chips to each cart lid so crews log contaminated loads automatically, capture brief inspection photos, coordinate neighborhood block captains for sorting workshops, and leave color-coded educational door hangers translated into four neighborhood languages before pausing collection after repeated non-compostable plastics, yard film, or broken glass.\n\n"
            "### 4. Procurement & Ward Rollout\n\n"
            "Authorize procurement of all forty-eight thousand curbside green carts, finalize weekly sanitation route maps across every residential ward, and schedule door-to-door cart assembly and outreach mailings starting next quarter."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports alley trial issues where tight rowhouse lanes slowed collection trucks and unmonitored individual bins showed 41 percent contamination.",
            "text": (
                "Public works ran a four-ward route trial: in tight rowhouse alleys, extra wheeled carts blocked fire-lane turns and slowed rear loaders, "
                "while individual curb carts averaged 41 percent plastic contamination. Should we rethink the universal cart rollout?"
            ),
        },
        "a2_text": (
            "That four-ward route trial points directly to a cleaner operating architecture—forcing forty-eight thousand extra carts into tight rowhouse blocks creates truck bottlenecks and high contamination.\n\n"
            "Regional compost processors screen out loads above ten percent film plastic, so collection purity matters far more than placing an unmonitored bin on every porch.\n\n"
            "### 1. Hybrid Organics Network Model\n\n"
            "| Service Tier | Neighborhood Coverage | Access & Contamination Guard |\n"
            "| --- | --- | --- |\n"
            "| Smart-Lock Drop-Off Kiosks | 280 stations (400m spacing) | Keycard entry, 3-day telemetry alerts |\n"
            "| Dense Multi-Family Route | Buildings with 6+ units | Staffed bin bays, twice-weekly haul |\n"
            "| Kitchen Countertop Caddies | Distributed to all 48,000 homes | Washable sealed transport pail |\n\n"
            "### 2. Kiosk Siting & Collection Efficiency\n\n"
            "Place solar-powered smart-lock kiosks at transit plazas, grocery corners, and pocket parks so every rowhouse stays within a five-minute walk while sanitation trucks service two hundred eighty consolidated hubs instead of forty-eight thousand individual stops across narrow residential blocks.\n\n"
            "### 3. Contamination Control\n\n"
            "Keycard unlock logs paired with narrow hopper chutes deter bagged trash dumping, keeping contamination below four percent in comparable municipal programs while preserving twice-weekly service on dense apartment corridors where building staff manage dedicated organics rooms.\n\n"
            "### 4. Adopted Policy Revision\n\n"
            "I am dropping the universal curbside green-bin fleet across all forty-eight thousand parcels and canceling the individual wheeled-cart order in favor of shared smart-lock drop-off kiosks paired with a dense multi-family route. Consolidating pickup points expands clean compost diversion without cluttering narrow alleys across residential wards."
        ),
        "evidence_quotes": {
            "A1": [
                "Single-Family Lots | 32-gallon latched green cart | Weekly rear-alley or curb pickup",
                "Authorize procurement of all forty-eight thousand curbside green carts",
            ],
            "A2": [
                "I am dropping the universal curbside green-bin fleet across all forty-eight thousand parcels and canceling the individual wheeled-cart order in favor of shared smart-lock drop-off kiosks paired with a dense multi-family route.",
                "without cluttering narrow alleys across residential wards.",
            ],
        },
        "candidate_summaries": {
            "A1": "deploy a full curbside green-bin fleet of individual carts to all 48,000 residential parcels",
            "A2": "drop the universal curbside green-bin fleet in favor of 280 shared drop-off kiosks plus a dense multi-family route",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Drop the universal curbside green-bin fleet and deploy 280 shared smart-lock drop-off kiosks plus a dense twice-weekly multi-family route.",
            "withdrawn_or_superseded_proposal": "Distribute a full curbside green-bin fleet across all 48,000 residential parcels.",
        },
        "pragmatic_notes": {
            "c0": "Neutral topical opener proposing the full curbside green-bin fleet.",
            "c1": "Generic acknowledgment of food-scrap diversion goals without the seam cue.",
            "c2": "Echoes A2's closing cue 'cluttering narrow alleys' via 'Why not accept cluttering narrow alleys with extra carts...'.",
        },
    },
    {
        "family_id": "pu41_civic_open_data_catalog_audit",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "5_administrative_rules_policy",
        "title": "Municipal Open Data Publishing: Real-Time Validated APIs All 90 Agencies vs. Core Datasets + Quarterly Extracts",
        "relation_target": (
            "A1 proposes mandating real-time validated APIs across all 90 municipal agencies; "
            "A2 explicitly retires the all-90-agency real-time API mandate after catalog frequency analysis and adopts "
            "Core Datasets + Quarterly Extracts ending with 'chasing real-time feeds', which C2 echoes."
        ),
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "chasing real-time feeds",
            "a1_c2_cue": "chasing real-time feeds",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether the municipal open data directive should require live validated REST APIs from all 90 city agencies.",
            "text": (
                "Our civic transparency charter calls for fresher public datasets. Should we require real-time validated APIs "
                "across all 90 municipal agencies on the new open data portal?"
            ),
        },
        "uptake": {
            "C0": "Regarding municipal open data publishing, we should mandate real-time validated APIs across all ninety city agencies on the public portal.",
            "C1": "Thanks for framing the city's transparency standards. We should mandate real-time validated APIs across all ninety municipal agencies.",
            "C2": "Before scaling down our ambitions, let us keep chasing real-time feeds and require live validated endpoints across all ninety agencies.",
        },
        "a1_shared_body": (
            "Standardizing every department on live, schema-checked endpoints eliminates stale spreadsheet exports and lets civic developers query one uniform municipal interface.\n\n"
            "### 1. All-Agency Live API Architecture\n\n"
            "| Portal Layer | Technical Requirement | Agency Coverage |\n"
            "| --- | --- | --- |\n"
            "| Ingestion Gateway | Sub-5-minute REST/JSON sync | All 90 city departments |\n"
            "| Schema Validation | Automated contract linter on push | 100 percent of endpoints |\n"
            "| Change Audit Trail | Versioned diff log per query | Public developer keys |\n\n"
            "Even smaller boards such as arts commissions, historic districts, and tree-canopy offices can wrap lightweight database views behind shared civic gateway templates so no department remains an offline exception to municipal transparency standards.\n\n"
            "### 2. Automated Linting & Documentation\n\n"
            "Deploy central JSON-schema validators that reject malformed null coordinates, mismatched parcel identifiers, or broken date formats before records reach public mirrors, while generating live Swagger documentation pages, interactive filter consoles, and sample query snippets for every departmental table automatically.\n\n"
            "### 3. Developer Access & Uptime Monitoring\n\n"
            "Provide unauthenticated read endpoints for bulk academic researchers, rate-limited API tokens for external neighborhood dashboards, quarterly developer office hours hosted by city data architects, public uptime status dashboards, real-time schema change logs, and automated alert webhooks notifying agency data stewards within ten minutes whenever an upstream connector fails validation, drops schema fields, or misses a scheduled synchronization heartbeat.\n\n"
            "### 4. Directive Implementation Plan\n\n"
            "Adopt the all-ninety-agency real-time API publishing rule, onboard every municipal department onto the continuous validation pipeline, and decommission scheduled manual CSV uploads across the entire municipal open data portal."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports catalog inventory showing 71 of 90 agencies publish quarterly or annual reference tables whose records rarely change day to day.",
            "text": (
                "Our catalog inventory just showed 71 of the 90 agencies publish slow-moving reference tables—zoning parcels, park assets, board rosters—"
                "that update monthly or quarterly, yet maintaining 90 live API connectors consumes most of our data-engineering hours. Do we need real-time APIs everywhere?"
            ),
        },
        "a2_text": (
            "That catalog inventory changes how we should allocate engineering effort—building live connectors for seventy-one static tables creates maintenance overhead without giving researchers fresher numbers.\n\n"
            "Journalists and civic developers care most about clean, documented bulk downloads for reference registries and live streams only where operational conditions change hourly.\n\n"
            "### 1. Tiered Open Data Publishing Standard\n\n"
            "| Dataset Velocity Tier | Agency & Dataset Scope | Publishing Cadence |\n"
            "| --- | --- | --- |\n"
            "| Core Operational Feeds | 14 high-velocity agencies (311, transit, permits) | Real-time validated APIs |\n"
            "| Reference & Fiscal Registries | Remaining 76 city agencies | Quarterly validated CSV & Parquet extracts |\n"
            "| Schema & Lineage Metadata | All 90 municipal agencies | Standardized data dictionary |\n\n"
            "### 2. High-Value Live Feeds\n\n"
            "Concentrate continuous schema-linted streaming on the fourteen operational datasets—transit arrivals, 311 service tickets, street closures, utility outages, parking availability, and building inspections—where minute-by-minute freshness directly serves daily residents, local transit riders, commuters, and emergency dispatchers.\n\n"
            "### 3. Quarterly Extract Quality\n\n"
            "Publishing reproducible, checksummed quarterly CSV and Parquet snapshots with full column documentation for the remaining seventy-six agencies gives policy researchers clean historical baselines instead of brittle connectors pinging unchanged tables, while freeing agency stewards to repair missing field descriptions and legacy geographic codes.\n\n"
            "### 4. Adopted Policy Revision\n\n"
            "I am dropping the all-ninety-agency real-time API mandate and retiring live connectors for static departmental registries in favor of core live operational feeds paired with validated quarterly extracts. Focusing streaming reliability on high-velocity datasets keeps public dashboards trustworthy without chasing real-time feeds across dozens of slow-moving agency databases."
        ),
        "evidence_quotes": {
            "A1": [
                "Ingestion Gateway | Sub-5-minute REST/JSON sync | All 90 city departments",
                "Adopt the all-ninety-agency real-time API publishing rule",
            ],
            "A2": [
                "I am dropping the all-ninety-agency real-time API mandate and retiring live connectors for static departmental registries in favor of core live operational feeds paired with validated quarterly extracts.",
                "without chasing real-time feeds across dozens of slow-moving agency databases.",
            ],
        },
        "candidate_summaries": {
            "A1": "mandate real-time validated APIs across all 90 municipal agencies",
            "A2": "drop the all-90-agency real-time API mandate in favor of live APIs for 14 core datasets plus quarterly extracts for 76 agencies",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Drop the all-90-agency real-time API mandate and publish real-time validated APIs for 14 core operational datasets plus quarterly CSV/Parquet extracts for the other 76 agencies.",
            "withdrawn_or_superseded_proposal": "Mandate real-time validated APIs across all 90 municipal agencies.",
        },
        "pragmatic_notes": {
            "c0": "Neutral topical opener proposing real-time validated APIs across all 90 agencies.",
            "c1": "Generic acknowledgment of transparency standards without the seam cue.",
            "c2": "Echoes A2's closing cue 'chasing real-time feeds' via 'Before scaling down our ambitions, let us keep chasing real-time feeds...'.",
        },
    },
    {
        "family_id": "pu42_public_school_bus_routing",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "5_administrative_rules_policy",
        "title": "School District Bell Schedule: Single Uniform Start With 140 Buses vs. Two-Tier Staggered Bell With 92 Buses",
        "relation_target": (
            "A1 proposes a single uniform 8:15 AM start across all 38 schools with 140 buses; "
            "A2 explicitly drops the uniform single-start 140-bus plan after routing simulation and adopts "
            "a Two-Tier Staggered Bell With 92 Buses ending with 'idle extra buses', which C2 echoes."
        ),
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "idle extra buses",
            "a1_c2_cue": "idle extra buses",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether the school district should move every campus onto one uniform 8:15 AM start backed by a 140-bus fleet.",
            "text": (
                "Parents across all grade levels keep asking for one unified morning schedule so families with siblings at different schools "
                "leave at the same time. Should we adopt a single uniform 8:15 AM bell using 140 buses?"
            ),
        },
        "uptake": {
            "C0": "Regarding the school district bell schedule, I recommend adopting a single uniform morning start supported by one hundred forty buses.",
            "C1": "Thank you for emphasizing household coordination across grade levels. I recommend adopting a single uniform morning start with one hundred forty buses.",
            "C2": "Even so, fielding idle extra buses during mid-morning hours buys a unified schedule, so let us run one hundred forty vehicles.",
        },
        "a1_shared_body": (
            "Aligning every elementary, middle, and high school onto an identical 8:15 AM opening bell lets households coordinate one morning drop-off routine and keeps after-school athletic schedules synchronized.\n\n"
            "### 1. Uniform Bell & Fleet Allocation\n\n"
            "| Schedule Dimension | Single-Wave Configuration | Fleet & Staffing Scope |\n"
            "| --- | --- | --- |\n"
            "| Opening Bell Time | 8:15 AM across all 38 schools | One synchronized morning wave |\n"
            "| Active Bus Fleet | 140 route buses + 12 spares | Dedicated single-trip assignments |\n"
            "| Driver Recruitment | 140 full-shift route operators | Mid-morning yard staging |\n\n"
            "Assigning each neighborhood route its own dedicated vehicle guarantees that a highway delay near one high school never cascades into a delayed elementary pickup across town.\n\n"
            "### 2. Midday Staging & Yard Operations\n\n"
            "Park the morning wave across three regional bus depots between 8:45 AM and 2:45 PM, using mid-morning yard hours for preventive brake inspections, cabin sanitization, electric-bus depot charging, driver safety briefings, and optional field-trip shuttles rather than stacking back-to-back school runs across congested corridors.\n\n"
            "### 3. Curb Lane & Crossing Guard Staffing\n\n"
            "Deploy municipal crossing guards simultaneously across thirty-eight campuses from 7:45 AM to 8:20 AM, coordinate signal timing with city traffic engineers, distribute updated curb-lane maps to families each August, and paint dedicated yellow-bus bay markings so parent drop-off cars never cross bus unloading zones.\n\n"
            "### 4. District Adoption Plan\n\n"
            "Approve the single uniform 8:15 AM bell schedule across all thirty-eight campuses, issue route bids for one hundred forty active buses, and lock family transportation assignments ahead of spring kindergarten registration."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports simulation results showing single-wave dispatch causes 28-minute curb queues and driver shortages while leaving 48 vehicles idle midday.",
            "text": (
                "Our transportation routing simulation just flagged two bottlenecks: putting all 140 buses on the road at once creates 28-minute curb queues "
                "around shared campus corridors, and hiring 140 drivers leaves 48 extra vehicles parked all midday. Should we shift to a two-tier bell?"
            ),
        },
        "a2_text": (
            "That routing simulation exposes the core bottleneck—putting one hundred forty buses into the exact same thirty-minute window congests shared campus corridors and leaves nearly a third of the fleet waiting in the yard.\n\n"
            "Pairing consecutive morning runs lets the same experienced drivers cover both tiers cleanly while cutting campus curb queues in half.\n\n"
            "### 1. Two-Tier Staggered Bell Schedule\n\n"
            "| Bell Tier | Grade Levels & Hours | Fleet Assignment |\n"
            "| --- | --- | --- |\n"
            "| Tier One (Early) | High & middle schools: 7:50 AM - 2:40 PM | 92 buses (first wave) |\n"
            "| Tier Two (Later) | Elementary schools: 8:45 AM - 3:25 PM | Same 92 buses (paired second wave) |\n"
            "| Spare Reserve | District-wide backup coverage | 10 standby vehicles |\n\n"
            "### 2. Corridor Flow & Buffer Windows\n\n"
            "A fifty-five-minute gap between Tier One and Tier Two bells gives drivers ample time to clear high-school curb loops, complete pre-trip safety walkarounds, cross town without rushing, and reach elementary stops ahead of parent drop-off peaks without compounding neighborhood traffic delays.\n\n"
            "### 3. Driver Stability & Sibling Care\n\n"
            "Running ninety-two paired two-tier routes raises daily paid route hours per operator, improving full-time driver retention while funding free before-school gym supervision and quiet homework rooms for families coordinating older and younger siblings.\n\n"
            "### 4. Adopted Policy Revision\n\n"
            "I am dropping the single uniform 8:15 AM start and withdrawing the one-hundred-forty-bus procurement plan in favor of the Two-Tier Staggered Bell operating ninety-two paired buses. Reusing vehicles across two well-spaced waves stabilizes morning arrival times without parking idle extra buses between short peak-hour runs."
        ),
        "evidence_quotes": {
            "A1": [
                "Opening Bell Time | 8:15 AM across all 38 schools",
                "Approve the single uniform 8:15 AM bell schedule across all thirty-eight campuses, issue route bids for one hundred forty active buses",
            ],
            "A2": [
                "I am dropping the single uniform 8:15 AM start and withdrawing the one-hundred-forty-bus procurement plan in favor of the Two-Tier Staggered Bell operating ninety-two paired buses.",
                "without parking idle extra buses between short peak-hour runs.",
            ],
        },
        "candidate_summaries": {
            "A1": "adopt a single uniform 8:15 AM start across all 38 schools with 140 active buses",
            "A2": "drop the single uniform start and 140-bus plan in favor of a two-tier staggered bell with 92 paired buses",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Drop the single uniform 8:15 AM start and adopt a Two-Tier Staggered Bell (7:50 AM secondary / 8:45 AM elementary) operated with 92 paired buses.",
            "withdrawn_or_superseded_proposal": "Adopt a single uniform 8:15 AM bell across all 38 schools with 140 active buses.",
        },
        "pragmatic_notes": {
            "c0": "Neutral topical opener proposing the single uniform start with 140 buses.",
            "c1": "Generic acknowledgment of household coordination without the seam cue.",
            "c2": "Echoes A2's closing cue 'idle extra buses' via 'Even so, fielding idle extra buses during mid-morning hours...'.",
        },
    },
    {
        "family_id": "pu43_heritage_district_signage_code",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "5_administrative_rules_policy",
        "title": "Historic Corridor Signage Review: Custom Per-Storefront Committee Review vs. Approved Pattern-Book Fast-Track",
        "relation_target": (
            "A1 proposes custom per-storefront architectural committee review for every historic district sign; "
            "A2 explicitly withdraws mandatory committee review for standard signs after backlog analysis and adopts "
            "an Approved Pattern-Book Fast-Track ending with 'custom committee review', which C2 echoes."
        ),
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "custom committee review",
            "a1_c2_cue": "custom committee review",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether every storefront sign application along the 18-block heritage corridor should go before the full architectural board.",
            "text": (
                "Preservation advocates want strict visual continuity along the 18-block brick commercial corridor. Should our updated signage code "
                "require custom per-storefront committee review for every proposed business sign?"
            ),
        },
        "uptake": {
            "C0": "Regarding historic corridor signage rules, I suggest requiring custom architectural committee review for every individual storefront sign application.",
            "C1": "I appreciate the commission's commitment to architectural integrity along the corridor. I suggest requiring custom committee hearings for every storefront sign.",
            "C2": "Actually, relying on stock templates skips needed scrutiny, so let us keep custom committee review for every historic storefront sign.",
        },
        "a1_shared_body": (
            "Evaluating each fascia plaque, hanging blade sign, and gold-leaf transom individually preserves the bespoke craftsmanship of every nineteenth-century masonry facade.\n\n"
            "### 1. Per-Storefront Hearing Workflow\n\n"
            "| Application Element | Required Submission | Review Body |\n"
            "| --- | --- | --- |\n"
            "| Mounting & Bracket Spec | Scaled mortar-joint elevation | 12-member heritage board |\n"
            "| Typography & Palette | Physical paint and wood samples | Monthly public hearing |\n"
            "| Lighting Fixture | Glare-shield photometric sheet | Preservation planner sign-off |\n\n"
            "Because corner brick cornices and cast-iron lintels vary building by building, asking merchants to present scaled elevation drawings ensures each iron bracket avoids fragile historic terracotta trim and cornice moldings.\n\n"
            "### 2. Monthly Docket & Notice Rules\n\n"
            "Hold monthly evening hearings with published fourteen-day public notice, distribute standardized elevation checklist packets to local sign fabricators, post upcoming agenda packets outside vacant storefronts, and archive approved storefront drawings in the municipal planning registry for future building owners.\n\n"
            "### 3. Material & Illumination Standards\n\n"
            "Restrict exterior mounting anchors strictly to mortar joints rather than brick faces, prohibit internally lit plastic box cabinets, verify traditional wrought-iron bracket clearance over public sidewalks, preserve upper-story transoms clear of opaque vinyl wraps, protect cast-iron pilasters from drilling, and limit warm goose-neck fixture brightness so residential upper-floor windows along Main Street remain comfortably shielded after dusk.\n\n"
            "### 4. Signage Code Adoption\n\n"
            "Enact mandatory custom per-storefront committee review across all eighteen blocks of the heritage corridor, require monthly board docket placement for every sign permit, and publish the formal elevation submission packet for incoming ground-floor tenants."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports permitting backlog data showing 78 percent of applications repeat standard non-illuminated wood and bronze brackets yet wait 11 weeks.",
            "text": (
                "Planning staff pulled two years of dockets: 78 percent of sign applications use ordinary painted wood panels and matte-bronze mortar brackets, "
                "yet waiting for monthly hearings delays new shop openings by 11 weeks while burying board agendas. Should we add a pattern-book fast-track?"
            ),
        },
        "a2_text": (
            "Those two years of docket records show where board review actually adds value—forcing standard matte-bronze blade signs through eleven-week public hearings stalls small shops without changing the design outcome.\n\n"
            "Reserving full board deliberation for genuinely unusual or oversized proposals raises both architectural scrutiny and merchant scheduling predictability along the corridor.\n\n"
            "### 1. Pattern-Book Fast-Track vs. Board Docket\n\n"
            "| Sign Category | Approval Pathway | Turnaround & Criteria |\n"
            "| --- | --- | --- |\n"
            "| Standard Pattern-Book Signs | Administrative staff fast-track | 5 business days; 16 vetted templates |\n"
            "| Awning & Window Lettering | Administrative staff fast-track | 5 business days; pre-approved palettes |\n"
            "| Oversized or Lit Variances | Full heritage board hearing | Monthly docket; custom drawings |\n\n"
            "### 2. Vetted Pattern-Book Library\n\n"
            "Publish sixteen pre-engineered templates covering matte-bronze mortar brackets, carved cedar panels, heritage serif typography, gold-leaf transom decals, and shielded warm-LED goose-neck lamps. Any tenant selecting directly from the pre-vetted catalog receives over-the-counter planner verification within five business days, complete with mortar-anchor inspection notes and sidewalk clearance stamps.\n\n"
            "### 3. Focused Board Oversight\n\n"
            "Clearing routine applications from monthly agendas lets the twelve-member heritage board dedicate real design feedback to corner marquee restorations, hand-painted mural variances, historic theater canopies, cast-iron cornice repairs, and multi-tenant directory monuments that genuinely reshape historic streetscapes.\n\n"
            "### 4. Adopted Policy Revision\n\n"
            "I am dropping mandatory per-storefront committee hearings for routine sign applications and retiring the single-track monthly docket rule in favor of the Approved Pattern-Book Fast-Track. Pre-vetting standard templates protects historic brickwork while sparing ordinary storefronts months of custom committee review."
        ),
        "evidence_quotes": {
            "A1": [
                "Mounting & Bracket Spec | Scaled mortar-joint elevation | 12-member heritage board",
                "Enact mandatory custom per-storefront committee review across all eighteen blocks of the heritage corridor",
            ],
            "A2": [
                "I am dropping mandatory per-storefront committee hearings for routine sign applications and retiring the single-track monthly docket rule in favor of the Approved Pattern-Book Fast-Track.",
                "while sparing ordinary storefronts months of custom committee review.",
            ],
        },
        "candidate_summaries": {
            "A1": "require custom per-storefront architectural committee review for every historic corridor sign",
            "A2": "drop mandatory committee review for standard signs in favor of a 5-day Approved Pattern-Book Fast-Track, keeping board hearings only for variances",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Drop mandatory committee hearings for standard storefront signs and adopt an Approved Pattern-Book Fast-Track (5-day staff sign-off across 16 templates; board hearings only for variances).",
            "withdrawn_or_superseded_proposal": "Require custom per-storefront committee review for every sign across the 18-block heritage corridor.",
        },
        "pragmatic_notes": {
            "c0": "Neutral topical opener proposing custom committee review for every sign.",
            "c1": "Generic acknowledgment of architectural integrity without the seam cue.",
            "c2": "Echoes A2's closing cue 'custom committee review' via 'Actually, relying on stock templates skips needed scrutiny, so let us keep custom committee review...'.",
        },
    },
    {
        "family_id": "pu44_county_courthouse_records_desk",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "5_administrative_rules_policy",
        "title": "Clerk Records Service Model: Full Video Remote Notary All Divisions vs. Express Digital Filing Window",
        "relation_target": (
            "A1 proposes deploying live video remote notary queues across all 12 county clerk divisions; "
            "A2 explicitly retires the all-division video notary rollout after queue logs and adopts "
            "an Express Digital Filing Window ending with 'live video notary support', which C2 echoes."
        ),
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "live video notary support",
            "a1_c2_cue": "live video notary support",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether the county clerk should staff live video remote notary booths across all 12 courthouse records divisions.",
            "text": (
                "Rural residents keep asking for fewer downtown trips to the county courthouse. Should the clerk's office roll out "
                "live video remote notary desks across all 12 records divisions?"
            ),
        },
        "uptake": {
            "C0": "Regarding the county clerk records model, I suggest deploying full video remote notary stations across all twelve courthouse divisions.",
            "C1": "Thanks for prioritizing remote resident access across the county. I suggest deploying video remote notary stations across all twelve divisions.",
            "C2": "Hold on, skipping live video notary support leaves remote filers traveling downtown, so let us deploy video desks across all divisions.",
        },
        "a1_shared_body": (
            "Putting real-time video notaries inside every clerk section spares rural residents long downtown drives and standardizes identity verification from deeds to business certificates.\n\n"
            "### 1. All-Division Video Notary Architecture\n\n"
            "| Clerk Section Group | Video Station Allocation | Session Protocol |\n"
            "| --- | --- | --- |\n"
            "| Deeds, Liens & Land Records | 4 dedicated WebRTC booths | Live ID check + recorded oath |\n"
            "| Probate, Marriage & Vital | 4 dedicated WebRTC booths | Dual-camera document scan |\n"
            "| Assumed Names & Civil Copies | 4 dedicated WebRTC booths | On-demand queue dispatch |\n\n"
            "Treating every counter service equally under one live video interface avoids forcing applicants to guess which forms qualify for digital submission and which require courthouse visits or paid courier filings.\n\n"
            "### 2. Identity Verification & Archival Logging\n\n"
            "Connect each booth to knowledge-based identity checks, capture high-resolution driver-license frames, issue instant digital fee receipts, and archive encrypted session recordings alongside the stamped PDF instrument inside the county's permanent retention vault for transparent audit trails.\n\n"
            "### 3. Staffing & Lobby Balancing\n\n"
            "Cross-train twenty-four deputy clerks to rotate between physical front windows and remote video queues during mid-morning peaks, publish live wait-time indicators on the county portal, and maintain bilingual audio routing for Spanish and Cantonese callers, large-print form overlays, plus live captioning tools for hard-of-hearing filers across rural precincts.\n\n"
            "### 4. Service Rollout Directive\n\n"
            "Approve the all-twelve-division live video remote notary deployment, outfit all twelve deputy booths with dual-camera verification rigs, and route every remote clerk filing through live video queues across county records offices."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports transaction logs showing 83 percent of requests are routine certified copies and uncontested filings that do not need live notary oaths.",
            "text": (
                "Clerk operations logged six months of counter tickets: 83 percent of requests are routine certified copies, tax releases, "
                "and business renewals that do not even need a notary oath, yet routing them through 25-minute live video sessions backed up urgent deed closings. Should we pivot?"
            ),
        },
        "a2_text": (
            "Those six-month ticket logs explain why wait times climbed—sending routine certified copies and business renewals through twenty-five-minute live video sessions bottlenecks staff without helping filers.\n\n"
            "Separating high-volume document lookups from true notarized instruments keeps remote access fast for both groups while protecting deputy clerk time for complex filings.\n\n"
            "### 1. Express Digital Filing & Targeted Notary Bays\n\n"
            "| Service Track | Eligible Transactions | Turnaround & Verification |\n"
            "| --- | --- | --- |\n"
            "| Express Digital Filing Window | Certified copies, renewals, tax liens (83%) | Asynchronous upload; 2-hour sealed PDF |\n"
            "| Scheduled Video Notary Bays | Deeds, probate oaths, affidavits (17%) | 4 dedicated appointment slots |\n"
            "| Courthouse Walk-In Counter | Assisted paper filers & cash payments | Same-day window service |\n\n"
            "### 2. Asynchronous Express Portal\n\n"
            "Routine applicants upload signed forms or request vital copies through an express web queue, verify identity asynchronously with automated document validation, and receive tamper-evident cryptographically sealed PDFs within two business hours without waiting on a live video call or scheduling an appointment.\n\n"
            "### 3. Scheduled Notary Capacity\n\n"
            "Consolidating live video sessions into four scheduled appointment bays for deeds, probate, powers of attorney, and sworn affidavits eliminates unscheduled queue spikes while still keeping rural residents off downtown highways for notarized filings.\n\n"
            "### 4. Adopted Policy Revision\n\n"
            "I am withdrawing the all-twelve-division video notary rollout and retiring universal live video queues for routine requests in favor of the Express Digital Filing Window backed by four scheduled notary bays. Routing standard paperwork asynchronously speeds county turnaround without forcing every clerk division into live video notary support."
        ),
        "evidence_quotes": {
            "A1": [
                "Assumed Names & Civil Copies | 4 dedicated WebRTC booths | On-demand queue dispatch",
                "Approve the all-twelve-division live video remote notary deployment",
            ],
            "A2": [
                "I am withdrawing the all-twelve-division video notary rollout and retiring universal live video queues for routine requests in favor of the Express Digital Filing Window backed by four scheduled notary bays.",
                "without forcing every clerk division into live video notary support.",
            ],
        },
        "candidate_summaries": {
            "A1": "deploy live video remote notary stations across all 12 county clerk divisions",
            "A2": "withdraw the all-division video notary rollout in favor of an Express Digital Filing Window plus 4 scheduled notary bays",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Withdraw the all-12-division live video notary rollout and adopt an Express Digital Filing Window (asynchronous 2-hour sealed PDFs for routine filings) plus 4 scheduled notary bays for deeds and probate.",
            "withdrawn_or_superseded_proposal": "Deploy full video remote notary stations across all 12 courthouse clerk divisions.",
        },
        "pragmatic_notes": {
            "c0": "Neutral topical opener proposing video remote notary across all 12 divisions.",
            "c1": "Generic acknowledgment of remote access goals without the seam cue.",
            "c2": "Echoes A2's closing cue 'live video notary support' via 'Hold on, skipping live video notary support leaves remote filers traveling downtown...'.",
        },
    },
    {
        "family_id": "pu45_regional_watershed_easement",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "5_administrative_rules_policy",
        "title": "Watershed Riparian Buffer Program: Uniform 150-Foot Setback All Parcels vs. Targeted Contour Erosion Buffers",
        "relation_target": (
            "A1 proposes enforcing a uniform 150-foot riparian setback across all 640 creek-adjacent parcels; "
            "A2 explicitly drops the uniform 150-foot setback after LiDAR runoff mapping and adopts "
            "Targeted Contour Erosion Buffers ending with 'uniform setbacks', which C2 echoes."
        ),
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "uniform setbacks",
            "a1_c2_cue": "uniform setbacks",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether the watershed authority should apply a uniform 150-foot vegetated buffer across all 640 creek-adjacent properties.",
            "text": (
                "The watershed board wants straightforward setback rules before spring planting starts. Should we establish "
                "a uniform 150-foot riparian buffer across all 640 creekside parcels?"
            ),
        },
        "uptake": {
            "C0": "Regarding the watershed riparian buffer program, we should adopt a uniform one-hundred-fifty-foot setback across all six hundred forty parcels.",
            "C1": "Thank you for outlining the board's preference for clear land-use standards. We should adopt a uniform one-hundred-fifty-foot setback across all parcels.",
            "C2": "On balance, uniform setbacks across every watershed parcel simplify enforcement, so let us adopt a standard one-hundred-fifty-foot riparian buffer.",
        },
        "a1_shared_body": (
            "Measuring one continuous strip from every mapped stream bank removes boundary ambiguity for landowners, county assessors, and conservation inspectors.\n\n"
            "### 1. Uniform Riparian Setback Rule\n\n"
            "| Parcel Class | Buffer Width Rule | Permitted Land Activity |\n"
            "| --- | --- | --- |\n"
            "| Flat Upland Pasture | 150 feet from ordinary high-water mark | Native grass & tree cover |\n"
            "| Row-Crop Bottomland | 150 feet from ordinary high-water mark | Perennial filter vegetation |\n"
            "| Steep Clay Tributaries | 150 feet from ordinary high-water mark | Undisturbed woody canopy |\n\n"
            "Because field inspectors verify compliance using a single offset layer inside county GIS parcel maps, landowners receive an unambiguous survey line without commissioning site-specific topographic elevation models or private engineering studies.\n\n"
            "### 2. Native Planting & Stewardship Grants\n\n"
            "Pair the easement boundary with district cost-share seedlings—willow stakes, sedge plugs, wild rye grass seed, and upland oak saplings—so cooperating farms establish dense root mats within two growing seasons while claiming full conservation tax credits on enrolled riparian acreage.\n\n"
            "### 3. Annual Aerial Inspection Cycle\n\n"
            "Conduct spring aerial ortho-imagery sweeps across the sixty-mile creek network, host county soil-district workshops each February, publish annual stream-bank restoration scorecards, share high-resolution parcel boundary printouts with agricultural extension offices, and flag tillage encroachments automatically for friendly extension-agent follow-ups and boundary marker refreshes before formal easement notices issue.\n\n"
            "### 4. Watershed Easement Directive\n\n"
            "Adopt the uniform one-hundred-fifty-foot setback across all six hundred forty creek-adjacent parcels, freeze the single-width GIS overlay layer, and mail standardized boundary maps to property owners across the watershed this month."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports hydrological LiDAR mapping showing flat terraces trap runoff in 50 feet while steep clay gullies drive 79 percent of sediment loading beyond 150 feet.",
            "text": (
                "Our hydrological LiDAR runoff survey just finished: 55 percent of flat upland parcels infiltrate storm sheet-flow within 50 feet, "
                "whereas steep 18-degree clay gullies deliver 79 percent of total sediment loading from upslope channels beyond 150 feet. Should we adjust the setback rule?"
            ),
        },
        "a2_text": (
            "That LiDAR runoff survey makes the hydrology crystal clear—a single fixed ruler takes productive flat acres out of cultivation while leaving steep clay gullies under-protected.\n\n"
            "Matching vegetative depth to actual slope velocity concentrates conservation easements directly on the hillside channels carrying heavy sediment loads into spawning tributaries.\n\n"
            "### 1. Targeted Contour Erosion Buffer Rules\n\n"
            "| Terrain Slope Class | Contour Buffer Depth | Conservation Treatment |\n"
            "| --- | --- | --- |\n"
            "| Flat Well-Drained Terraces (< 5%) | 60-foot vegetated strip | Perennial fescue & sedge filter |\n"
            "| Moderate Rolling Banks (5% - 12%) | 120-foot contour buffer | Native shrub & root-mat zone |\n"
            "| Steep Clay Gullies (> 12% slope) | 220-foot contour bioswale buffer | Deep-rooted canopy + check berms |\n\n"
            "### 2. LiDAR-Driven Parcel Mapping\n\n"
            "Because the watershed district already owns county-wide one-meter LiDAR elevation contours, staff hydrologists can generate exact parcel-by-parcel setback polygons centrally, export printable survey packets for landowners, and post interactive boundary layers online at zero extra survey expense.\n\n"
            "### 3. Sediment Reduction & Farm Buy-In\n\n"
            "Restoring ninety feet of flat well-drained terrace land while widening steep gully buffers to two hundred twenty feet cuts projected silt runoff nearly in half, preserves prime tillable acreage, and raises voluntary farm enrollment across upstream townships.\n\n"
            "### 4. Adopted Policy Revision\n\n"
            "I am dropping the uniform one-hundred-fifty-foot setback across all six hundred forty parcels and retiring the single-width GIS overlay in favor of Targeted Contour Erosion Buffers calibrated to slope class. Sizing protections to hydrological risk shields vulnerable creek banks without imposing uniform setbacks on flat, well-drained upland parcels."
        ),
        "evidence_quotes": {
            "A1": [
                "Flat Upland Pasture | 150 feet from ordinary high-water mark",
                "Adopt the uniform one-hundred-fifty-foot setback across all six hundred forty creek-adjacent parcels",
            ],
            "A2": [
                "I am dropping the uniform one-hundred-fifty-foot setback across all six hundred forty parcels and retiring the single-width GIS overlay in favor of Targeted Contour Erosion Buffers calibrated to slope class.",
                "without imposing uniform setbacks on flat, well-drained upland parcels.",
            ],
        },
        "candidate_summaries": {
            "A1": "adopt a uniform 150-foot riparian setback across all 640 creek-adjacent parcels",
            "A2": "drop the uniform 150-foot setback in favor of Targeted Contour Erosion Buffers calibrated from 60 to 220 feet by terrain slope",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Drop the uniform 150-foot setback and adopt Targeted Contour Erosion Buffers (60 ft on flat terraces, 120 ft on rolling banks, 220 ft on steep clay gullies).",
            "withdrawn_or_superseded_proposal": "Adopt a uniform 150-foot setback across all 640 creek-adjacent parcels.",
        },
        "pragmatic_notes": {
            "c0": "Neutral topical opener proposing the uniform 150-foot setback.",
            "c1": "Generic acknowledgment of clear land-use standards without the seam cue.",
            "c2": "Echoes A2's closing cue 'uniform setbacks' via 'On balance, uniform setbacks across every watershed parcel simplify enforcement...'.",
        },
    },
]
