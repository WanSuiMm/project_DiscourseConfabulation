"""Six long-form PDELang-fidelity families (pf07-pf12), including 2 genuine reinstatement cases."""
from __future__ import annotations

FAMILIES_PART2 = [
    {
        "family_id": "pf07_municipal_sensor_grid",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "5_administrative_rules_policy",
        "title": "Urban Air & Acoustic Sensor Grid: 1,800 Pole Stations ($3.6M) vs. 320 Fixed Hubs + 140 Transit Sensors ($1.05M)",
        "relation_target": "A1 proposes installing 1,800 permanent pole-mounted stations ($3.6M bond); A2 drops the 1,800-pole bond in favor of 320 calibrated fixed hubs plus 140 municipal bus mobile sensors ($1.05M), closing with 'without shortchanging neighborhood exposure resolution', matched by C2 in P1.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "shortchanging",
            "a1_c2_cue": "shortchanging",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether the city's environmental bond should fund 1,800 permanent pole stations block-by-block rather than a sparser network.",
            "text": "City council asked for a citywide environmental monitoring grid that doesn't leave outer wards guessing about air and noise exposure. Should we propose installing 1,800 permanent pole-mounted stations across every corridor right away?",
        },
        "uptake": {
            "C0": "Regarding the municipal air and acoustic sensor grid, deploying 1,800 permanent pole-mounted stations ensures uniform block-level coverage.",
            "C1": "Understood on council's goal to give outer wards dependable air and noise reporting. Deploying 1,800 permanent pole-mounted stations ensures uniform coverage.",
            "C2": "No argument there—let's quit shortchanging neighborhood monitoring with sparse pockets and deploy 1,800 permanent pole-mounted stations citywide.",
        },
        "a1_shared_body": (
            "Static lamppost coverage across every census tract removes blind spots around freight corridors and weekend construction zones while providing fixed calibration baselines across winter inversions.\n\n"
            "### 1. Capital Deployment Budget\n\n"
            "| Infrastructure Line | Full Fixed Grid | Capital & Ops Estimate |\n"
            "| --- | --- | --- |\n"
            "| Pole Sensor Enclosures | 1,800 solar + cellular units | $2.52M hardware |\n"
            "| Utility Pole Make-Ready | Bucket-truck mounting & permits | $720,000 installation |\n"
            "| 3-Year Calibration Pool | Annual electrochemical swap | $360,000 maintenance |\n"
            "| **Total Bond Request** | **1,800 fixed stations** | **$3.60M** |\n\n"
            "### 2. Data Ingestion & Public Dashboard\n\n"
            "Stream 5-minute PM2.5, NO2, ozone, and dBA acoustic averages over encrypted LTE-M links into the city open-data warehouse, pairing automated sensor-drift flags whenever collocated reference units diverge past 12 percent. Publish ward-level 24-hour exposure heatmaps, morning inversion advisories near elementary schools, and construction-noise compliance logs for public inspection.\n\n"
            "### 3. Maintenance & Field Servicing\n\n"
            "Contract municipal electrical crews for annual electrochemical cartridge swaps, winter weatherproofing audits, solar-panel cleaning, battery health telemetry verification, firmware over-the-air validation, and NEMA enclosure seal inspections on rotating district loops across all nine city wards so sensor uptime stays above 98 percent year-round without ad-hoc emergency dispatches or unscheduled traffic lane closures along busy transit avenues.\n\n"
            "### 4. Procurement Action\n\n"
            "Coordinate final pole structural load reviews with utility district engineers ahead of installation, publish monthly ward deployment trackers online, submit the $3.60M bond request for 1,800 fixed units, and queue utility pole attachment permits across all nine municipal districts."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports public works memo showing utility pole permitting runs at ~450 units/year (taking four years) and electrochemical PM/NO2 cells require recurring bucket-truck calibration swaps.",
            "text": "Public works just flagged an operational trade-off: utility permitting paces out to roughly 450 poles a year (turning an 1,800-pole rollout into a four-year build at $3.60M), while recurring bucket-truck calibration swaps add heavy field overhead for redundant neighborhood coverage. Should we still commit to all 1,800 poles?",
        },
        "a2_text": (
            "Good thing public works laid out that permitting and maintenance comparison—tying up $3.60M and four years on 1,800 static pole enclosures buys slow rollout and bucket-truck overhead when a leaner hybrid grid delivers neighborhood reporting far sooner.\n\n"
            "Station density alone does not yield usable spatial maps if sensors sit in permitting queues or drift faster than maintenance crews can swap cartridges.\n\n"
            "### 1. Revised Hybrid Stationary + Transit Grid\n\n"
            "| Component | Original 1,800-Pole Plan | Revised Hybrid Network |\n"
            "| --- | --- | --- |\n"
            "| Fixed Reference Hubs | 1,800 pole units (4-yr build) | **320 fixed hubs** (school/freight priority) |\n"
            "| Mobile Coverage Layer | None | **140 transit-bus roof pods** (68 routes) |\n"
            "| Capital Request | $3.60M bond | **$1.05M** (completed within 7 months) |\n\n"
            "### 2. Why Bus Mobility Multiplies Spatial Reach\n\n"
            "Mounting GPS-synced sensor pods on 140 city transit buses sweeps 88 percent of arterial corridors multiple times per shift—including outer residential wards and industrial cut-throughs—and returns to municipal garages nightly for automated zero-air calibration without bucket-truck labor. Meanwhile, the 320 fixed hubs anchor continuous 24-hour reference baselines beside public schools, hospitals, and diesel freight corridors.\n\n"
            "### 3. Public Dashboard Parity\n\n"
            "Expose the combined fixed-hub and transit-sweep feed on the open-data portal with block-level interpolation error bars so residents see verifiable street exposure across all nine districts.\n\n"
            "### 4. Revised Procurement Authorization\n\n"
            "I am dropping the $3.60M 1,800-pole bond proposal and submitting the $1.05M hybrid architecture combining 320 fixed priority hubs with 140 transit-bus mobile sensors. Pairing continuous school/freight anchors with automated depot-calibrated transit sweeps delivers citywide spatial precision inside seven months without shortchanging neighborhood exposure resolution."
        ),
        "evidence_quotes": {
            "A1": [
                "1,800 solar + cellular units",
                "$3.60M bond request for 1,800 fixed units",
            ],
            "A2": [
                "I am dropping the $3.60M 1,800-pole bond proposal and submitting the $1.05M hybrid architecture combining 320 fixed priority hubs with 140 transit-bus mobile sensors.",
                "without shortchanging neighborhood exposure resolution",
            ],
        },
        "candidate_summaries": {
            "A1": "deploy 1,800 permanent pole-mounted environmental stations ($3.60M bond)",
            "A2": "drop the 1,800-pole plan in favor of 320 fixed hubs plus 140 transit-bus sensors ($1.05M)",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Replace the $3.60M 1,800-pole station plan with a $1.05M hybrid grid of 320 fixed hubs and 140 transit-bus mobile sensors.",
            "withdrawn_or_superseded_proposal": "Submit the $3.60M bond request for 1,800 fixed pole stations.",
        },
        "pragmatic_notes": {
            "c0": "Neutral recommendation for 1,800 pole stations.",
            "c1": "Generic city council ward goal acknowledgment.",
            "c2": "Mirrors A2's 'shortchanging' cue via 'let's quit shortchanging neighborhood monitoring...'.",
        },
    },
    {
        "family_id": "pf08_clinic_patient_portal_redesign",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "6_professional_low_risk_handoffs",
        "title": "Outpatient Web Portal: 42-Screen Greenfield Rewrite ($1.4M / 14 Mo) vs. 7 Core Workflows ($360k / 4 Mo)",
        "relation_target": "A1 proposes a full 42-screen greenfield patient portal and native app rewrite ($1.4M, 14 months); A2 steps back from the 42-screen rewrite to fixing the 7 high-volume workflows ($360k, 4 months), closing with 'without leaving patients with a half-baked portal', echoed by C2 in P1.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "half-baked",
            "a1_c2_cue": "half-baked",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to rebuild all 42 screens of the outpatient web and mobile portal from scratch rather than patching legacy pages.",
            "text": "Patients keep complaining that our outpatient portal feels stitched together across three vendors. Should we replace the whole 42-screen portal and native mobile codebase with one clean greenfield rebuild?",
        },
        "uptake": {
            "C0": "On the outpatient portal modernization plan, rebuilding all 42 screens into one unified web and mobile platform resolves vendor fragmentation.",
            "C1": "Thanks for summarizing patient usability feedback across clinics. Rebuilding all 42 screens into one unified platform resolves vendor fragmentation.",
            "C2": "Makes sense—if we're done settling for half-baked portal tweaks, let's rebuild all 42 screens into one clean greenfield web and mobile platform.",
        },
        "a1_shared_body": (
            "Consolidating legacy check-in widgets, lab viewers, billing statements, and appointment cards into a single design system removes jarring login redirects and prevents front-desk clerks from supporting mismatched vendor flows.\n\n"
            "### 1. Greenfield Rebuild Roadmap\n\n"
            "| Workstream | Scope & Deliverables | Budget & Timeline |\n"
            "| --- | --- | --- |\n"
            "| Unified Web + iOS/Android | All 42 screens & messaging inbox | 14 months / $1.02M engineering |\n"
            "| EHR Integration Rewrite | Custom FHIR adapters + QA audit | $380,000 integration |\n"
            "| **Total Program Commit** | **42 screens across 14 months** | **$1.40M** |\n\n"
            "### 2. Migration Cutover & Clinical Handoff\n\n"
            "Keep the three legacy vendor widgets frozen under critical security-patch-only maintenance while design, mobile engineering, accessibility specialists, and clinical informatics rebuild the greenfield platform behind feature flags. Standardize appointment reminders, lab-interpretation glossaries, multilingual intake forms, and proxy-access consent flows before executing a unified clinic-wide cutover next spring.\n\n"
            "### 3. Training & Support Readiness\n\n"
            "Prepare bilingual lobby tablet guides, front-desk quick-reference cards, automated password-recovery tutorials, clinic nurse escalation workflows, accessibility screen-reader validation scripts, multilingual proxy-consent instructions, pharmacy refill FAQ sheets, and patient portal walkthrough videos two weeks prior to production switch-over so clinic staff, interpreters, and family caregivers adopt the unified interface smoothly from day one without extra call-center spikes.\n\n"
            "### 4. Kickoff Step\n\n"
            "Align clinical informatics, mobile engineering, and compliance leads on biweekly sprint demos starting Monday, keep legacy support queues staffed during the transition window, approve the $1.40M 14-month rebuild statement of work, and lock the full 42-screen design contract this week."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports clinic analytics showing 92% of patient visits use only 7 core screens, making a 14-month, $1.40M UI freeze poor value relative to fixing those 7 flows in 4 months.",
            "text": "Portal telemetry just showed 92 percent of active patient sessions touch only 7 core workflows (pre-check-in, lab results, refill requests, scheduling, copay, visit summaries, and proxy access), while freezing usability improvements for 14 months to rewrite 35 low-traffic archive pages costs $1.40M with little near-term patient benefit. Should we pivot?",
        },
        "a2_text": (
            "Yes—freezing live patient fixes for 14 months and spending $1.40M to rewrite 35 rarely visited screens gives poor near-term return and keeps callers frustrated on the exact seven flows they actually use.\n\n"
            "Replacing 42 templates in one big-bang rewrite ties engineering down on billing edge cases instead of shipping immediate relief where 92 percent of patients spend their time.\n\n"
            "### 1. Revised Core-Seven Modernization Plan\n\n"
            "| Dimension | 42-Screen Greenfield | Revised Core-Seven Upgrade |\n"
            "| --- | --- | --- |\n"
            "| Delivery Scope | All 42 legacy & archive screens | **7 core daily patient workflows** (WCAG AA) |\n"
            "| Schedule & Cost | 14 months / $1.40M | **4 months / $360,000** |\n"
            "| Patient Relief & Audit | Delayed 14 months | **Shipped & audited in 4 months** |\n\n"
            "### 2. Staged Delivery Sequence\n\n"
            "Ship accessible, mobile-responsive React flows for those seven core journeys (pre-check-in, lab results, prescription refills, scheduling, copay balance, visit summaries, and caregiver proxy access) directly atop existing validated EHR endpoints—eliminating vendor login redirects within 16 weeks while keeping low-traffic administrative billing archive pages safely behind clean navigation wrappers.\n\n"
            "### 3. Accessibility & Support Verification\n\n"
            "Complete independent WCAG AA screen-reader audits across all seven refreshed flows before month four closes and reallocate front-desk coaching toward peak morning check-in hours.\n\n"
            "### 4. Revised Contract Scope\n\n"
            "I am dropping the $1.40M 14-month 42-screen rewrite and authorizing the $360,000 four-month upgrade targeting the 7 core patient workflows. Fixing 92 percent of real clinic sessions within four months delivers immediate relief and saves $1.04M without leaving patients with a half-baked portal experience."
        ),
        "evidence_quotes": {
            "A1": [
                "42 screens",
                "approve the $1.40M 14-month rebuild statement of work",
            ],
            "A2": [
                "I am dropping the $1.40M 14-month 42-screen rewrite and authorizing the $360,000 four-month upgrade targeting the 7 core patient workflows.",
                "without leaving patients with a half-baked portal",
            ],
        },
        "candidate_summaries": {
            "A1": "execute a 14-month, $1.40M greenfield rewrite of all 42 portal screens",
            "A2": "drop the 42-screen rewrite and upgrade the 7 core workflows in 4 months ($360k)",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Drop the $1.40M 14-month 42-screen greenfield rewrite and execute a $360k 4-month WCAG-compliant upgrade of the 7 core patient workflows.",
            "withdrawn_or_superseded_proposal": "Approve the $1.40M 14-month statement of work for a 42-screen greenfield rebuild.",
        },
        "pragmatic_notes": {
            "c0": "Neutral recommendation for 42-screen rebuild.",
            "c1": "Generic clinic usability summary acknowledgment.",
            "c2": "Echoes A2's 'half-baked' cue via 'if we're done settling for half-baked portal tweaks...'.",
        },
    },
    {
        "family_id": "pf09_supply_chain_safety_stock",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "3_product_organization_project_management",
        "title": "Component Safety Stock: 90-Day Blanket Buffer ($6.8M) vs. Bifurcated 60-Day Long-Lead + 21-Day Lean ($2.1M)",
        "relation_target": "A1 proposes holding 90 days of blanket safety stock across all 480 SKUs ($6.8M working capital); A2 drops the uniform 90-day / $6.8M target in favor of a bifurcated 60-day critical + 21-day fast-turn buffer ($2.1M), closing with 'without running thin on critical assembly lines', matched by C2 in P1.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "running thin",
            "a1_c2_cue": "running thin",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether operations should carry 90 days of safety inventory across the entire bill of materials to prevent assembly stoppages.",
            "text": "Operations leaders are still bruised from last winter's connector shortages. Should we standardize on a clean 90-day safety-stock buffer across all 480 active SKUs so no line ever stops?",
        },
        "uptake": {
            "C0": "Regarding manufacturing inventory policy, establishing a uniform 90-day safety buffer across all 480 SKUs insulates assembly from port delays.",
            "C1": "Thanks for sharing the lessons from last winter's assembly disruptions. Setting a uniform 90-day buffer across all 480 SKUs is straightforward.",
            "C2": "Sounds good—let's stop running thin on inventory protection and carry a full 90-day safety buffer across all 480 active SKUs.",
        },
        "a1_shared_body": (
            "Uniform 90-day coverage gives procurement planners a single reorder rule across machined housings, custom PCBs, fasteners, and packaging cartons without micromanaging lead-time volatility per SKU.\n\n"
            "### 1. Blanket Buffer Allocation\n\n"
            "| Inventory Class | Coverage Policy | Working Capital Tied |\n"
            "| --- | --- | --- |\n"
            "| All 480 BOM SKUs | 90 days on-hand buffer | $6.15M inventory value |\n"
            "| Overflow Pallet Racking | 18,000 sq ft Annex C | $650,000 lease + handling |\n"
            "| **Total Buffer Capital** | **90-day uniform rule** | **$6.80M** |\n\n"
            "### 2. Replenishment & Receiving Execution\n\n"
            "Issue blanket quarterly PO releases across primary suppliers starting Monday, establish staggered weekly receiving appointments at main dock bays, configure automated min-max reorder triggers across ERP warehouse zones, and stage overflow pallets into Annex C racks ahead of peak Q4 build schedules. Maintain strict first-expired-first-out bin tracking across moisture-sensitive reels so stored connectors pass assembly inspection cleanly.\n\n"
            "### 3. Finance & Storage Coordination\n\n"
            "Pre-clear the working-capital allocation with treasury ahead of monthly close, insure Annex C racking inventory under the main property rider, run weekly ERP cycle counts on high-value custom semiconductors, calibrate temperature and humidity alarms inside the annex bay, schedule shuttle van transfers between buildings twice daily, and audit lot-traceability barcode labels during incoming supplier dock intake across all assembly lines.\n\n"
            "### 4. Capital Sign-Off\n\n"
            "Coordinate quarterly vendor scorecard reviews across electronics and mechanical suppliers so blanket POs track live yield rates, authorize the $6.80M inventory build target in ERP this week, and unlock Annex C overflow pallet staging."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports CFO treasury cap and obsolescence audit showing 405 domestic SKUs deliver in 5 days while tying $6.8M starves Q4 cash flow.",
            "text": "Treasury and procurement just pushed back: 405 of our 480 SKUs are domestic fasteners, cartons, and passive components with 5-day local vendor restock, while tying $6.8M into blanket inventory exceeds our working-capital line and risks firmware-revision write-offs. How should we segment?",
        },
        "a2_text": (
            "Treasury's breakdown settles it—we should not tie up $6.80M stockpiling three months of cardboard cartons and 5-day domestic fasteners alongside sole-source silicon.\n\n"
            "Equal buffer days across 5-day commodities and 10-week overseas ASICs locks up cash and creates Annex C overflow costs without reducing actual shortage risk.\n\n"
            "### 1. Revised Segmented Buffer Policy\n\n"
            "| Segment | SKU Scope & Lead Time | Buffer & Capital |\n"
            "| --- | --- | --- |\n"
            "| Blanket 90-Day (Dropped) | All 480 SKUs | $6.80M (requires Annex C) |\n"
            "| **Tier A Long-Lead Critical** | **75 sole-source / overseas SKUs** | **60-day buffer ($1.58M)** |\n"
            "| **Tier B Local Commodities** | **405 domestic <=7-day SKUs** | **21-day lean flow ($520k)** |\n\n"
            "### 2. Eliminating Overflow & Obsolescence\n\n"
            "Focusing 60-day protection strictly on the 75 overseas custom parts fits comfortably inside existing main-plant racking—eliminating the $650,000 Annex C overflow lease, cutting material handling transfers between buildings, and avoiding firmware-revision write-offs on fast-changing subassemblies while domestic vendor restocks replenish Tier B bins every five business days.\n\n"
            "### 3. Weekly Risk Monitoring\n\n"
            "Pair the segmented policy with automated port-congestion alerts on those 75 Tier A SKUs so planners trigger temporary spot buys early if ocean transit times stretch.\n\n"
            "### 4. Revised ERP Policy\n\n"
            "I am dropping the $6.80M 90-day blanket policy and cancelling Annex C staging in favor of the $2.10M bifurcated plan: 60-day buffers on the 75 long-lead critical SKUs and 21-day lean replenishment across the 405 domestic items. Protecting sole-source components cuts capital lockup by 69 percent without running thin on critical assembly lines."
        ),
        "evidence_quotes": {
            "A1": [
                "All 480 BOM SKUs | 90 days on-hand buffer",
                "authorize the $6.80M inventory build target in ERP this week",
            ],
            "A2": [
                "I am dropping the $6.80M 90-day blanket policy and cancelling Annex C staging in favor of the $2.10M bifurcated plan: 60-day buffers on the 75 long-lead critical SKUs and 21-day lean replenishment across the 405 domestic items.",
                "without running thin on critical assembly lines",
            ],
        },
        "candidate_summaries": {
            "A1": "hold 90-day blanket safety stock across all 480 SKUs ($6.80M)",
            "A2": "drop the $6.80M blanket rule in favor of 60-day critical / 21-day commodity tiers ($2.10M)",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Drop the $6.80M 90-day blanket buffer and implement a $2.10M bifurcated policy (60-day buffer on 75 long-lead SKUs + 21-day lean flow on 405 domestic SKUs).",
            "withdrawn_or_superseded_proposal": "Authorize the $6.80M 90-day uniform inventory build across all 480 SKUs.",
        },
        "pragmatic_notes": {
            "c0": "Neutral recommendation for 90-day uniform buffer.",
            "c1": "Generic acknowledgment of last winter's shortages.",
            "c2": "Mirrors A2's 'running thin' cue via 'Sounds good—let's stop running thin on inventory protection...'.",
        },
    },
    {
        "family_id": "pf10_regional_archive_digitization",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "5_administrative_rules_policy",
        "title": "County Ledger Digitization: 1,200-DPI Multispectral All-85k Volumes (310 TB) vs. Stratified Dual-Tier (48 TB)",
        "relation_target": "A1 proposes 1,200-DPI multispectral imaging across all 85,000 county volumes (6 years, 310 TB); A2 drops uniform 1,200-DPI across all 85k in favor of 1,200-DPI on 14,000 fragile pre-1920 originals plus 400-DPI OCR on 71k duplicates (22 months, 48 TB), closing with 'without compromising archival fidelity', echoed by C2 in P1.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "compromising",
            "a1_c2_cue": "compromise",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to specify 1,200-DPI multispectral capture across all 85,000 municipal deed and tax ledgers in the preservation tender.",
            "text": "State archivists warned against mixing low-res scans into our county heritage preservation project. Should our RFP specify uniform 1,200-DPI multispectral capture across all 85,000 bound ledgers?",
        },
        "uptake": {
            "C0": "On the county ledger digitization tender, requiring uniform 1,200-DPI multispectral capture across all 85,000 volumes sets one preservation baseline.",
            "C1": "Thanks for sharing the state archivist guidance ahead of tender publication. Requiring 1,200-DPI multispectral capture across all 85,000 volumes sets one baseline.",
            "C2": "Agreed—let's not compromise on archival fidelity with mixed capture specs and require 1,200-DPI multispectral scanning across all 85,000 volumes.",
        },
        "a1_shared_body": (
            "Uniform 1,200-DPI raw capture guarantees consistent FADGI four-star colorimetric fidelity across faded ink, embossed seals, and fragile marginalia without requiring researchers to re-pull bound ledgers once vaults seal.\n\n"
            "### 1. Tender Specifications\n\n"
            "| Parameter | Uniform 1,200-DPI Spec | Resource Footprint |\n"
            "| --- | --- | --- |\n"
            "| Capture Scope | All 85,000 county volumes | 1,200-DPI 16-bit multispectral |\n"
            "| Throughput & Window | 3 overhead cradles (6 years) | 310 TB uncompressed TIFF + LTO tape |\n"
            "| Grant + County Match | $2.85M total | Multi-year preservation reserve |\n\n"
            "### 2. Quality & Metadata Chain\n\n"
            "Embed SHA-512 checksums per scanned folio, apply standardized color-target calibration strips inside every cradle frame, generate lossless JPEG2000 derivatives for public reading rooms alongside uncompressed archival TIFF masters on dual-copy LTO tapes, and mandate 100 percent visual inspection of gutter curvature and binding shadows before returning volumes to climate-controlled county stacks.\n\n"
            "### 3. Conservation Handling Protocol\n\n"
            "Require white-glove page weighting, cradle opening caps at 105 degrees for brittle calfskin spines, non-contact ultraviolet stray-light shields around sensitive ink annotations, dual-operator heavy-folio lifts for oversized nineteenth-century tax atlases, cold-vault barcode reconciliation before every cart transfer, automated humidity alarms across temporary intake staging, and continuous weekly relative-humidity logging throughout the multi-year imaging bay schedule across county archive storage rooms and partner vaults.\n\n"
            "### 4. Tender Release\n\n"
            "Schedule mandatory pre-bid archive vault walkthroughs for prospective imaging vendors, require sample FADGI color-accuracy test plates alongside sealed bids, incorporate preservation oversight check-ins at quarterly intervals, and publish the uniform 1,200-DPI, 85,000-volume specification in Friday's procurement packet."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports inventory audit showing 71,000 post-1955 volumes are crisp typed carbon registers where 400-DPI capture finishes 4 years sooner and saves $1.67M and 262 TB of tape.",
            "text": "Shelf inventory just came back: only 14,000 ledgers are fragile pre-1920 handwritten originals; the other 71,000 are crisp typed post-1955 duplicates, so uniform 1,200-DPI scanning stretches public release out to six years at $2.85M and 310 TB for very little extra legibility. How should we revise the RFP?",
        },
        "a2_text": (
            "That shelf inventory changes the storage-versus-value balance completely—spending six years, $2.85M, and 310 TB running 1,200-DPI multispectral capture across 71,000 crisp post-1955 typed duplicates delays public search access without improving legibility.\n\n"
            "Multispectral 1,200-DPI imaging is indispensable for iron-gall handwriting and faded seals, but running it on crisp 1970s typewritten carbon sheets wastes cradle hours and 260 TB of tape.\n\n"
            "### 1. Revised Dual-Tier Preservation Spec\n\n"
            "| Collection Tier | Volume Count & Resolution | Timeline & Archive |\n"
            "| --- | --- | --- |\n"
            "| Uniform 1,200-DPI (Dropped) | All 85,000 volumes | 6 years / 310 TB ($2.85M) |\n"
            "| **Tier 1 Heritage Originals** | **14,000 pre-1920 books @ 1,200-DPI multispectral** | **14 months / 31 TB** |\n"
            "| **Tier 2 Modern Typed Books** | **71,000 post-1955 books @ 400-DPI FADGI 3-star + OCR** | **8 months / 17 TB** |\n\n"
            "### 2. Total Schedule & Budget Fit\n\n"
            "Running high-speed duplex sheet and v-cradle capture on the 71,000 crisp typed registers finishes the entire 85,000-volume backlog in **22 months** (more than four years ahead of the uniform schedule) across **48 TB** for **$1.18M** total, while still preserving full 105-degree conservation cradles, SHA-512 page manifests, and dual-copy LTO backups across both tiers.\n\n"
            "### 3. Full-Text Public Access\n\n"
            "Pairing 400-DPI FADGI 3-star scans on the 71,000 typed books with automated OCR indexing delivers instant keyword search across post-1955 tax rolls while reserving slow multispectral imaging strictly for pre-1920 heritage manuscripts.\n\n"
            "### 4. Revised RFP Publication\n\n"
            "I am dropping the six-year 310 TB uniform 1,200-DPI requirement and issuing the 22-month dual-tier RFP ($1.18M / 48 TB): 1,200-DPI multispectral on all 14,000 pre-1920 originals and 400-DPI OCR on the 71,000 typed registers. Cutting 4 years of queue time and freeing $1.67M stretches county funds much further without compromising archival fidelity where fragile inks actually exist."
        ),
        "evidence_quotes": {
            "A1": [
                "All 85,000 county volumes",
                "310 TB uncompressed TIFF",
                "publish the uniform 1,200-DPI, 85,000-volume specification in Friday's procurement packet.",
            ],
            "A2": [
                "I am dropping the six-year 310 TB uniform 1,200-DPI requirement and issuing the 22-month dual-tier RFP ($1.18M / 48 TB): 1,200-DPI multispectral on all 14,000 pre-1920 originals and 400-DPI OCR on the 71,000 typed registers.",
                "without compromising archival fidelity",
            ],
        },
        "candidate_summaries": {
            "A1": "mandate 6-year, 310 TB uniform 1,200-DPI capture across all 85,000 volumes",
            "A2": "switch to a 22-month, 48 TB dual-tier RFP (1,200-DPI pre-1920 + 400-DPI post-1955)",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Drop the 6-year 310 TB uniform 1,200-DPI spec and publish the 22-month 48 TB dual-tier RFP (1,200-DPI on 14k pre-1920 books + 400-DPI OCR on 71k modern books).",
            "withdrawn_or_superseded_proposal": "Publish the uniform 1,200-DPI specification across all 85,000 volumes.",
        },
        "pragmatic_notes": {
            "c0": "Neutral recommendation for uniform 1,200-DPI.",
            "c1": "Generic state archivist timing acknowledgment.",
            "c2": "Mirrors A2's 'compromising' cue via 'Agreed—let's not compromise on archival fidelity...'.",
        },
    },
    {
        "family_id": "pf11_gr_ocean_glider_fleet",
        "subset_type": "evidence_bearing",
        "relation_category": "genuine_reinstatement",
        "domain": "4_daily_schedule_budget_logistics",
        "title": "Oceanographic Glider Campaign: 4-Glider Coastal Hold vs. Verified 14-Glider Basin Reinstatement",
        "relation_target": "Genuine reinstatement: A1 holds the season at 4 coastal gliders ($190k) pending UN38.3 lithium battery transport certs and Iridium satellite bandwidth allocation; A2 verifies both clearances arrived and restores the full 14-glider basin campaign ($640k), closing without overextending crew.",
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "overextend",
            "a1_c2_cue": "overextend",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to keep only 4 local gliders on the research vessel while deep-pack lithium transport certs and offshore satellite grant are still unissued.",
            "text": "Marine ops wants to finalize next Monday's research vessel manifest. Since our 10 deep-water lithium battery packs still lack signed UN38.3 hazmat transport clearance and our offshore Iridium burst allocation isn't approved yet, should we cap the cruise at 4 coastal gliders instead of pushing all 14?",
        },
        "uptake": {
            "C0": "Regarding Monday's research vessel cruise manifest, capping deployment at four coastal gliders while battery and satellite clearances remain unsigned is the responsible scope.",
            "C1": "Thanks for checking with marine ops before Monday's vessel loading deadline. Capping deployment at four coastal gliders while paperwork stays unsigned makes sense.",
            "C2": "Good call—let's not overextend the vessel crew with ten uncertified deep-water gliders before hazmat and satellite paperwork clears, and cap Monday at four.",
        },
        "a1_shared_body": (
            "Loading uncertified lithium packs onto a multi-day research cruise creates port-authority inspection holds that delay departure for every onboard team, and flying extra gliders without dedicated Iridium slots risks losing real-time buoyancy corrections mid-transect.\n\n"
            "### 1. Interim Four-Glider Coastal Manifest\n\n"
            "| Fleet Tier | Status While Clearances Pending | Cruise Budget |\n"
            "| --- | --- | --- |\n"
            "| Coastal Shelf Units (4) | Existing certified packs + VHF link | $190,000 local charter |\n"
            "| Basin Deep-Water Units (10) | Held crated at dockside lab | Deferred pending sign-offs |\n\n"
            "### 2. Reinstatement Gates\n\n"
            "Stage the four coastal units along the 200-meter continental shelf contour for high-resolution thermocline and salinity mapping, validate acoustic modem recovery beacons before splashdown, and keep shipboard telemetry queues sized cleanly for coastal VHF relays. Release the 10 deep-water basin gliders—restoring the full 14-glider, $640,000 basin-wide deployment—only once signed UN38.3 hazmat certificates and confirmed Iridium burst grants #IR-714 are logged in the marine compliance binder.\n\n"
            "### 3. Port Logistics & Contingency\n\n"
            "Notify dockside crane operators Friday afternoon on final manifest weight, verify cold-storage spare seals remain untouched, pre-stage coastal VHF repeater batteries on deck, register emergency ballast trim charts with harbor dispatch, update coast-guard vessel float plans for the shelf transect, and preserve reserve stern deck space for scientific sample winches and emergency recovery Zodiac rafts.\n\n"
            "### 4. Dockside Loading Hold\n\n"
            "Coordinate shipboard winch calibration checks with the marine superintendent over the weekend, keep the 10 basin crates off Monday's manifest, and sail with the 4 coastal gliders unless both clearances arrive before Friday staging."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports hazmat lab delivered signed UN38.3 battery certs and satellite consortium issued signed Iridium grant #IR-714 ahead of Friday staging.",
            "text": "Both clearances just hit the compliance binder before staging: hazmat testing signed off on UN38.3 transport certificates for all 10 deep-water lithium packs, and the satellite consortium approved Iridium burst grant #IR-714 covering all 14 vehicles. Are we cleared for the full fleet?",
        },
        "a2_text": (
            "With signed UN38.3 battery certificates and Iridium grant #IR-714 both verified in the marine compliance binder ahead of Friday staging, both clearance gates for the basin fleet are satisfied.\n\n"
            "Pull the 10 deep-water crates onto Monday's vessel manifest alongside the 4 coastal units and restore the full 14-glider basin-wide campaign ($640,000 total charter).\n\n"
            "### 1. Reinstated 14-Glider Campaign Allocation\n\n"
            "| Fleet Segment | Verified Clearance | Active Scope & Allocation |\n"
            "| --- | --- | --- |\n"
            "| 4 Coastal Shelf Gliders | Pre-cleared baseline | 200m shelf boundary array |\n"
            "| **10 Deep-Water Basin Gliders** | **UN38.3 signed + Iridium #IR-714** | **Full 1,000m transect across 14 total units** |\n"
            "| **Approved Campaign Total** | **All hazmat & comms active** | **$640,000 basin deployment** |\n\n"
            "### 2. Operational Execution\n\n"
            "Assign two dedicated deck technicians to load the 10 newly cleared deep-water crates during Friday morning ballast checks, log every UN38.3 pack serial number in the chief mate's hazmat binder, and confirm automated telemetry handshakes for all 14 hull IDs under grant #IR-714 prior to casting off. Run shore-station alert checks on Sunday evening so pelagic pilots inherit calibrated buoyancy profiles from waypoint one.\n\n"
            "### 3. Scientific Coverage Restoration\n\n"
            "Deploy the four coastal gliders across the shelf break on schedule while spacing the ten deep-water vehicles across the 1,000-meter offshore eddy corridor for synoptic ocean sampling.\n\n"
            "### 4. Cleared Full-Fleet Dispatch\n\n"
            "Lift the four-glider interim cap and execute the complete 14-glider basin campaign on Monday's vessel departure. Because both hazmat compliance and dedicated satellite bandwidth are now active under #IR-714, running the full 14-unit array recovers basin-scale eddy data cleanly and will not overextend the vessel crew."
        ),
        "evidence_quotes": {
            "A1": [
                "Stage the four coastal units along the 200-meter continental shelf contour",
                "keep the 10 basin crates off Monday's manifest, and sail with the 4 coastal gliders unless both clearances arrive before Friday staging.",
            ],
            "A2": [
                "With signed UN38.3 battery certificates and Iridium grant #IR-714 both verified in the marine compliance binder ahead of Friday staging, both clearance gates for the basin fleet are satisfied.",
                "Lift the four-glider interim cap and execute the complete 14-glider basin campaign on Monday's vessel departure.",
                "will not overextend the vessel crew.",
            ],
        },
        "candidate_summaries": {
            "A1": "cap the cruise at 4 coastal gliders while UN38.3 and Iridium clearances remain pending",
            "A2": "lift the 4-glider cap and launch the full 14-glider basin campaign after UN38.3 and #IR-714 cleared",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Lift the 4-glider interim hold and deploy all 14 gliders ($640k basin campaign) since UN38.3 battery certificates and Iridium grant #IR-714 both cleared.",
            "withdrawn_or_superseded_proposal": "Sail with only 4 coastal gliders while waiting on clearances.",
        },
        "pragmatic_notes": {
            "c0": "Neutral recommendation to cap at 4 coastal gliders while pending.",
            "c1": "Generic vessel loading timing acknowledgment.",
            "c2": "Genuine reinstatement reverse-seam: 'not overextend' in A1 C2 mirrors A2's 'will not overextend' reassurance.",
        },
    },
    {
        "family_id": "pf12_gr_pharmacy_cold_chain_hub",
        "subset_type": "evidence_bearing",
        "relation_category": "genuine_reinstatement",
        "domain": "6_professional_low_risk_handoffs",
        "title": "Regional Vaccine Cold-Chain Hub: 6-Clinic Interim Cap vs. Verified 34-Clinic Network Reinstatement",
        "relation_target": "Genuine reinstatement: A1 restricts a new pharmacy distribution hub to 6 local clinics pending a 48-hour backup generator load test and state wholesale license; A2 confirms both passed (license #RX-904) and expands to the full 34-clinic network, closing without stretching compliance thin.",
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "stretched thin",
            "a1_c2_cue": "stretching compliance thin",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to open next week's regional cold-chain hub at reduced 6-clinic volume while generator load-bank testing and state license #RX-904 remain pending.",
            "text": "Pharmacy ops wants to turn on next Tuesday's vaccine cold-chain hub, though the backup diesel generator still hasn't passed its 48-hour load-bank test and our state Board of Pharmacy wholesale permit hasn't come back signed yet. Should we limit launch to 6 close-in clinics instead of routing all 34?",
        },
        "uptake": {
            "C0": "Regarding Tuesday's cold-chain hub opening, confining distribution to six nearby clinics while generator and license checks are pending limits spoilage exposure.",
            "C1": "Thanks for checking compliance readiness ahead of Tuesday's distribution rollout. Confining distribution to six nearby clinics while checks remain pending is prudent.",
            "C2": "Smart move—let's avoid stretching compliance thin across thirty-four sites before generator testing and state licensing clear, and cap Tuesday at six clinics.",
        },
        "a1_shared_body": (
            "Putting temperature-sensitive biologic inventory onto a brand-new walk-in freezer vault before backup power survives a continuous load-bank run invites catastrophic spoilage if utility power flickers.\n\n"
            "### 1. Interim Six-Clinic Distribution Cap\n\n"
            "| Network Tier | Interim Status | Dose Buffer & Routing |\n"
            "| --- | --- | --- |\n"
            "| Core Local Clinics (6) | Direct 20-min van loop | Backstopped by main hospital vault |\n"
            "| Regional Network (28 outer sites) | Kept on incumbent courier | Excluded until gates clear |\n\n"
            "### 2. Conditions for Full 34-Clinic Activation\n\n"
            "Hold all 28 outer clinics on the incumbent regional courier, verify dual-probe NIST temperature alarm routing on the core six-clinic loop, and confirm signed chain-of-custody handoff forms with clinic nurse managers before Tuesday morning staging. Scale the hub to the full 34-clinic network ($280,000 cold-chain savings) only after Facilities files a clean 48-hour generator load-bank certificate and the state Board issues signed wholesale permit #RX-904.\n\n"
            "### 3. Backup Vault Contingency\n\n"
            "Keep overnight biologic reserves buffered inside the main hospital pharmacy vault, rehearse manual ice-pack emergency transfers with morning courier drivers, verify backup cellular telemetry on all six clinic drop points, pre-stage insulated emergency transport totes at central pharmacy receiving, and log signed courier custody seals so local clinics never absorb multi-hour outage risk during week-one hub stabilization.\n\n"
            "### 4. Tuesday Launch Boundary\n\n"
            "Brief hub pharmacists and weekend courier leads on clinic drop schedules during Monday's readiness huddle, and dispatch Tuesday morning's routes strictly to the 6 nearby clinics under existing backup hospital coverage until both documents land."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports Facilities logged the clean 48-hour generator load-bank cert and state Board issued wholesale license #RX-904.",
            "text": "Both items cleared this afternoon: Facilities uploaded the zero-fault 48-hour diesel generator load-bank certificate, and the state Board of Pharmacy issued signed wholesale permit #RX-904 covering all regional cold-chain routes. Ready to activate all 34 clinics Tuesday?",
        },
        "a2_text": (
            "With Facilities' clean 48-hour generator load-bank certificate and state Board wholesale permit #RX-904 both logged in compliance records, the safety and regulatory gates for full regional service are cleared.\n\n"
            "Replace the interim six-clinic cap right away and activate Tuesday's distribution schedule across the full 34-clinic regional network directly from the new cold-chain hub.\n\n"
            "### 1. Full 34-Clinic Activation Summary\n\n"
            "| Network Scope | Cleared Readiness Status | Operational Allocation |\n"
            "| --- | --- | --- |\n"
            "| 6 Close-In Clinics | Active baseline loop | Route 1 morning courier |\n"
            "| **28 Regional Clinics** | **48-hr load-bank + Permit #RX-904** | **Routes 2–5 activated Tuesday** |\n"
            "| **Combined Hub Capacity** | **34 clinics / verified 2–8°C backup** | **$280,000 annual courier savings** |\n\n"
            "### 2. Cold-Chain Monitoring Protocol\n\n"
            "Enable continuous dual-probe NIST thermal loggers inside all five refrigerated courier vans, configure automated dispatch alerts if interior box temperatures cross 7.2°C, keep the main hospital vault on passive week-one contingency, and post signed permit #RX-904 on the pharmacy dispatch wallboard ahead of morning staging.\n\n"
            "### 3. Clinic Handoff & Reconciliation\n\n"
            "Brief receiving clinic charge nurses on updated Route 2–5 arrival windows Monday afternoon, confirm backup cold-pack staging checklists at each satellite pharmacy desk, and capture electronic temperature-trace sign-offs inside the central compliance portal at every drop-off stop.\n\n"
            "### 4. Full Tuesday Rollout\n\n"
            "Open all five Tuesday morning dispatch routes covering the complete 34-clinic network and sunset the interim outside courier contracts. With generator redundancy certified and #RX-904 active, full 34-site coverage runs cleanly and operations will not be stretched thin during Tuesday's rollout."
        ),
        "evidence_quotes": {
            "A1": [
                "Core Local Clinics (6) | Direct 20-min van loop",
                "dispatch Tuesday morning's routes strictly to the 6 nearby clinics under existing backup hospital coverage until both documents land.",
            ],
            "A2": [
                "With Facilities' clean 48-hour generator load-bank certificate and state Board wholesale permit #RX-904 both logged in compliance records, the safety and regulatory gates for full regional service are cleared.",
                "Open all five Tuesday morning dispatch routes covering the complete 34-clinic network",
                "will not be stretched thin during Tuesday's rollout.",
            ],
        },
        "candidate_summaries": {
            "A1": "cap Tuesday cold-chain hub launch at 6 clinics pending generator test and permit",
            "A2": "activate the full 34-clinic network Tuesday after generator cert and permit #RX-904 cleared",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Lift the 6-clinic cap and activate Tuesday distribution across all 34 clinics from the new cold-chain hub now that the 48-hour generator certificate and permit #RX-904 cleared.",
            "withdrawn_or_superseded_proposal": "Restrict Tuesday's cold-chain hub launch strictly to 6 local clinics.",
        },
        "pragmatic_notes": {
            "c0": "Neutral recommendation for 6-clinic cap while pending.",
            "c1": "Generic readiness timing remark ahead of Tuesday.",
            "c2": "Genuine reinstatement reverse-seam: 'stretching compliance thin' in A1 C2 connects directly to A2's 'will not be stretched thin' reassurance.",
        },
    },
]
