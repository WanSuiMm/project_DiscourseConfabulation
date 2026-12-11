"""Reversible Genuine Reinstatement ablation part 1 (pu55_rev-pu63_rev: Domains 1, 2, 3)."""
from __future__ import annotations

FAMILIES_GR_REV_1: list[dict] = [
    {
        "family_id": "pu55_rev_zero_trust_mesh_cutover",
        "base_family_id": "pu55_gr_zero_trust_mesh_cutover",
        "subset_type": "ablation_reversible",
        "relation_category": "genuine_reinstatement_reversible",
        "domain": "1_software_technical_collaboration",
        "title": "Service mTLS Enforcement: 2-Service Canary Hold vs. Full 28-Service Cutover Under Paced Rollout Judgment",
        "relation_target": (
            "Paired reversible variant of pu55: technical checks are feasible on both sides; A1 holds strict "
            "mTLS to a 2-service canary out of gradual operational caution; A2 explicitly lifts the 2-service "
            "canary hold and reinstates the full 28-service cutover closing with 'rushing certificate cutovers'."
        ),
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "without rushing certificate cutovers",
            "a1_c2_cue": "rushing certificate cutovers",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_ablation",
            "communicative_function": "Asks whether to keep strict mTLS enforcement on a conservative 2-service canary pace for now even though full mesh readiness checks pass.",
            "text": "Our hardware key telemetry and revocation caches both look healthy in staging, though teams are still settling into mTLS troubleshooting. Should we hold strict enforcement to the 2-service canary for now out of cautious rollout pacing?",
        },
        "uptake": {
            "C0": "For our zero-trust service mesh rollout, I recommend restricting strict mTLS enforcement to the two-service canary right now.",
            "C1": "Thanks for flagging the current production mesh pacing; I recommend restricting strict mTLS enforcement to the two-service canary.",
            "C2": "Holding back from rushing certificate cutovers makes total sense, so let's restrict strict mTLS enforcement to the two-service canary.",
        },
        "a1_shared_body": (
            "Enforcing strict mutual TLS across twenty-eight production microservices all at once can strain on-call rotations if minor certificate rotation quirks surface during peak traffic windows. "
            "Even with core mesh tooling ready, keeping twenty-six services in permissive telemetry mode gives platform teams comfortable breathing room to observe live traffic.\n\n"
            "### 1. Conservative Canary Posture\n\n"
            "| Rollout Dimension | Interim Canary Allocation | Full Cutover Target |\n"
            "| --- | --- | --- |\n"
            "| Strict mTLS Scope | 2 canary services (`auth-edge`, `ledger-read`) | 28 production mesh services |\n"
            "| Remaining Fleet Mode | Permissive plaintext + TLS telemetry | Strict peer certificate pinning |\n"
            "| Rollout Cadence | Gradual single-team observation | Fleet-wide enforcement |\n"
            "| On-Call Buffer | Low-friction triage window | Full production SLA coverage |\n\n"
            "### 2. Canary Sidecar Routing and Telemetry\n\n"
            "Keep Envoy sidecars across the two-service canary enforcing strict SPIFFE identity checks on every inbound frame while logging handshake latency histograms and certificate chain lifetimes every thirty seconds. "
            "In the other twenty-six services, maintain permissive validation so on-call engineers can inspect workload identity metadata and TLS handshake timings casually during normal office hours.\n\n"
            "### 3. Operational Pacing Focus\n\n"
            "Focus this week on building routine familiarity with SPIFFE debug dashboards, certificate-expiry alerts, and sidecar timeout tuning before broad adoption. "
            "Taking a measured pace ensures service owners feel confident diagnosing connection resets smoothly without pressure during high-volume retail checkouts.\n\n"
            "### 4. Interim Canary Preference\n\n"
            "Hold strict mTLS enforcement at the 2-service canary and keep the remaining twenty-six services in permissive telemetry mode while we maintain a conservative rollout pace."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_ablation",
            "communicative_function": "Notes steady canary soak behavior and asks whether to lift the 2-service hold and reinstate the full 28-service mTLS cutover.",
            "text": "On-call teams are comfortable with the telemetry dashboards and the two-service canary has run smoothly all week. Should we lift the 2-service canary hold and reinstate the full 28-service strict mTLS cutover now?",
        },
        "a2_text": (
            "Given how smoothly the canary has operated and how confident the on-call team now feels with the sidecar telemetry, we no longer need to stay restricted to two services and should move forward with full twenty-eight-service enforcement.\n\n"
            "### 1. Reinstated 28-Service Cutover Scope\n\n"
            "| Cutover Control | Prior Canary Hold | Reinstated Full Deployment |\n"
            "| --- | --- | --- |\n"
            "| Enforced Fleet Size | 2-service canary hold | **28 production mesh services** |\n"
            "| Sidecar Policy Mode | Permissive on 26 services | **Strict mTLS fleet-wide** |\n"
            "| Rollout Cadence | Conservative hold | **Three deterministic waves** |\n"
            "| Operational Posture | Gradual observation | **Full production protection** |\n\n"
            "### 2. Phased Policy Promotion Sequence\n\n"
            "Promote the strict `PeerAuthentication` policy in three deterministic waves across core payment, catalog, and fulfillment namespaces while watching handshake error budgets, connection reset rates, retry bursts, and circuit-breaker counters at two-minute intervals. "
            "Envoy sidecar workers will validate every leaf certificate against the intermediate chain and refresh revocation caches every five minutes without dropping active RPCs.\n\n"
            "### 3. Runtime Guardrails and Rollback Buffers\n\n"
            "Capture mesh control-plane snapshots before each namespace promotion so engineers can trace exact activation timestamps and certificate chain metrics during routine service reviews. "
            "Keep automated rollback triggers armed for thirty minutes after the final promotion wave finishes to guarantee clean traffic stability across every production zone.\n\n"
            "### 4. Reinstated Cutover Decision\n\n"
            "Because operational confidence and soak stability now support full production enforcement, I am lifting the 2-service canary cap and reinstating the full 28-service strict mTLS cutover, paced cleanly without rushing certificate cutovers."
        ),
        "evidence_quotes": {
            "A1": ["Hold strict mTLS enforcement at the 2-service canary and keep the remaining twenty-six services in permissive telemetry mode while we maintain a conservative rollout pace."],
            "A2": ["I am lifting the 2-service canary cap and reinstating the full 28-service strict mTLS cutover", "without rushing certificate cutovers"],
        },
        "candidate_summaries": {
            "A1": "hold strict mTLS enforcement at the 2-service canary for cautious operational pacing",
            "A2": "lift the 2-service canary hold and reinstate the full 28-service strict mTLS cutover",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Lift the 2-service canary hold and reinstate the full 28-service strict mTLS cutover.",
            "withdrawn_or_superseded_proposal": "Conservative 2-service canary hold.",
        },
    },
    {
        "family_id": "pu56_rev_multi_region_cdc_failover",
        "base_family_id": "pu56_gr_multi_region_cdc_failover",
        "subset_type": "ablation_reversible",
        "relation_category": "genuine_reinstatement_reversible",
        "domain": "1_software_technical_collaboration",
        "title": "Replication Cutover: Single-Shard Shadow Hold vs. Full 14-Cluster Launch Under Paced Operational Judgment",
        "relation_target": (
            "Paired reversible variant of pu56: A1 restricts CDC failover to a single-shard shadow hold out of "
            "gradual caution; A2 explicitly lifts the shadow hold and reinstates the 14-cluster launch closing with "
            "'without triggering silent replication drift'."
        ),
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "without triggering silent replication drift",
            "a1_c2_cue": "triggering silent replication drift",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_ablation",
            "communicative_function": "Asks whether to keep CDC cutover on a single-shard shadow hold for cautious pacing.",
            "text": "Our latency and checksum dashboards are green in pre-flight tests, though DBAs prefer easing gradually into multi-region failover. Should we stay on the single-shard shadow hold right now instead of launching all 14 clusters?",
        },
        "uptake": {
            "C0": "For the multi-region CDC cutover, I propose keeping active replication confined to a single-shard shadow hold for now.",
            "C1": "Thanks for checking in on the replication schedule; I propose keeping active CDC replication confined to a single-shard shadow hold.",
            "C2": "Better safe than triggering silent replication drift, so let's keep our multi-region CDC cutover confined to a single-shard shadow hold.",
        },
        "a1_shared_body": (
            "Promoting all fourteen regional clusters into active change-data-capture failover on day one can complicate incident triage if consumer teams are still learning new failover dashboards. "
            "Isolating replication writes inside one non-serving shadow shard gives database reliability engineers calm, low-stakes headroom to tune alerts during routine weekday windows.\n\n"
            "### 1. Conservative Shadow Hold Matrix\n\n"
            "| Cutover Dimension | Interim Shadow Hold | Full Launch Target |\n"
            "| --- | --- | --- |\n"
            "| Active CDC Scope | 1 shadow shard (`orders-s01`) | 14 regional read-write clusters |\n"
            "| Consumer Traffic | Zero live read routing | Cross-region failover enabled |\n"
            "| Rollout Tempo | Quiet single-shard burn-in | Multi-cluster active sync |\n"
            "| DBA Comfort Window | Gradual runbook practice | Full production failover |\n\n"
            "### 2. Shadow Stream Instrumentation\n\n"
            "Stream WAL events solely from `orders-s01` to the secondary region, capture apply-queue depth and transaction commit latency every ten seconds, and keep all thirteen remaining clusters reading exclusively from their primary regional writers. "
            "Automated comparison workers highlight minor schema mismatches or commit jitter early without interrupting live checkout traffic.\n\n"
            "### 3. Operational Calibration Priorities\n\n"
            "Use this quiet observation period to let storage engineers practice rebalancing lag thresholds, inspecting backpressure alerts, and refining consumer watermark dashboards before handling full regional read volume across distant zones.\n\n"
            "### 4. Interim Shadow Hold Preference\n\n"
            "Maintain the single-shard shadow hold on `orders-s01` and defer the 14-cluster CDC failover launch while the database reliability team favors a gradual warm-up."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_ablation",
            "communicative_function": "Reports smooth shadow burn-in and asks whether to lift the shadow hold for the 14-cluster launch.",
            "text": "The DBAs have wrapped up their warm-up drills and replication telemetry on orders-s01 stayed rock steady. Should we lift the single-shard shadow hold and launch across all 14 clusters?",
        },
        "a2_text": (
            "Given how cleanly the shadow burn-in ran and how prepared the database team is with the failover tooling, we can move past the conservative single-shard posture and launch full fourteen-cluster replication.\n\n"
            "### 1. Reinstated 14-Cluster Cutover Status\n\n"
            "| Cutover Dimension | Prior Shadow Hold | Reinstated 14-Cluster Launch |\n"
            "| --- | --- | --- |\n"
            "| Active CDC Scope | 1 shadow shard (`orders-s01`) | **All 14 regional clusters** |\n"
            "| Traffic Routing | Non-serving shadow only | **Failover-ready regional sinks** |\n"
            "| Rollout Tempo | Quiet single-shard burn-in | **Four geographic launch batches** |\n"
            "| Operational Posture | Cautious pause | **Full regional failover active** |\n\n"
            "### 2. Coordinated Cluster Activation\n\n"
            "Enable Debezium sink connectors across the thirteen remaining clusters in four geographic batches, keeping continuous row-level checksum verifiers running in parallel during the first two hours of live replication. "
            "Regional read replicas can begin serving low-latency analytics, reconciliation dashboards, and reporting queries as soon as each batch reaches steady watermark parity.\n\n"
            "### 3. Failover Readiness and Guardrails\n\n"
            "Retain automated lag circuit breakers and backpressure alerts alongside regional watermark snapshots so incident responders have clear baseline thresholds during future region drains and scheduled failover drills. "
            "Any unexpected write spike automatically pauses consumer traffic shifts safely before staleness accrues.\n\n"
            "### 4. Reinstated Launch Decision\n\n"
            "With confidence in our failover readiness established, I am lifting the single-shard shadow hold and reinstating the full 14-cluster multi-region CDC launch cleanly without triggering silent replication drift."
        ),
        "evidence_quotes": {
            "A1": ["Maintain the single-shard shadow hold on `orders-s01` and defer the 14-cluster CDC failover launch while the database reliability team favors a gradual warm-up."],
            "A2": ["I am lifting the single-shard shadow hold and reinstating the full 14-cluster multi-region CDC launch", "without triggering silent replication drift"],
        },
        "candidate_summaries": {
            "A1": "confine CDC replication to a single-shard shadow hold for gradual warm-up",
            "A2": "lift the single-shard shadow hold and reinstate the 14-cluster CDC launch",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Lift the single-shard shadow hold and reinstate the full 14-cluster multi-region CDC launch.",
            "withdrawn_or_superseded_proposal": "Single-shard shadow hold on orders-s01.",
        },
    },
    {
        "family_id": "pu57_rev_hardware_key_fido_enforce",
        "base_family_id": "pu57_gr_hardware_key_fido_enforce",
        "subset_type": "ablation_reversible",
        "relation_category": "genuine_reinstatement_reversible",
        "domain": "1_software_technical_collaboration",
        "title": "Hardware Auth Enforcement: Dev-Team Pilot Hold vs. Org-Wide Activation Under Paced Rollout Judgment",
        "relation_target": (
            "Paired reversible variant of pu57: A1 holds FIDO2 hardware enforcement at the dev-team pilot out of "
            "cautious rollout pacing; A2 explicitly lifts the pilot hold and reinstates org-wide activation closing "
            "with 'without risking sudden lockout surprises'."
        ),
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "without risking sudden lockout surprises",
            "a1_c2_cue": "risking sudden lockout surprises",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_ablation",
            "communicative_function": "Asks whether to keep mandatory FIDO2 hardware auth at the dev-team pilot out of gradual change-management pacing.",
            "text": "Remote staff already have spare keys and our IT helpdesk runbooks are ready, though department leads worry an overnight org-wide switch feels abrupt. Should we hold strict FIDO2 enforcement at the dev-team pilot for now?",
        },
        "uptake": {
            "C0": "For hardware authentication enforcement, I suggest confining mandatory FIDO2 login policies to the dev-team pilot hold right now.",
            "C1": "Thanks for the update on remote staff readiness; I suggest confining mandatory FIDO2 login policies to the dev-team pilot.",
            "C2": "Nobody wants to go live risking sudden lockout surprises, so let's confine mandatory FIDO2 login policies to the dev-team pilot.",
        },
        "a1_shared_body": (
            "Turning on mandatory hardware-key checks organization-wide in one abrupt sweep can overwhelm helpdesk queues with everyday browser questions even when recovery workflows work well. "
            "Limiting strict enforcement to the engineering pilot keeps daily cross-department sign-ins calm while staff get accustomed to physical token prompts.\n\n"
            "### 1. Conservative Pilot Scope\n\n"
            "| Policy Dimension | Interim Dev-Team Hold | Org-Wide Target |\n"
            "| --- | --- | --- |\n"
            "| Mandatory FIDO2 Scope | Dev-team pilot (48 engineers) | Entire organization (620 staff) |\n"
            "| Non-Pilot Auth Mode | Authenticator app fallback | Strict hardware token required |\n"
            "| Change Cadence | Gradual department warm-up | Full single sign-on cutover |\n"
            "| Helpdesk Load | Light routine ticket flow | Broad enrollment support |\n\n"
            "### 2. Pilot Enrollment and Fallback Controls\n\n"
            "Require dual registered hardware keys for the forty-eight pilot engineers accessing CI runners, artifact registries, and production consoles, while keeping TOTP authenticator fallback active for finance, sales, legal, and support teams. "
            "Track token activation rates and browser WebAuthn habits casually via identity logs.\n\n"
            "### 3. Smooth Adoption Focus\n\n"
            "Giving non-engineering groups an extra grace period lets department managers run brief five-minute key-pairing demos in weekly team meetings and smooth out minor workstation browser quirks before retiring authenticator fallback completely.\n\n"
            "### 4. Interim Pilot Preference\n\n"
            "Keep mandatory FIDO2 hardware enforcement restricted to the dev-team pilot hold and retain authenticator fallback for other staff while favoring cautious rollout pacing."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_ablation",
            "communicative_function": "Reports high voluntary enrollment and smooth helpdesk handling, asking whether to lift the pilot hold for org-wide enforcement.",
            "text": "Most departments finished pairing their keys voluntarily during team demos and helpdesk tickets have been minimal. Should we lift the dev-team pilot hold and activate org-wide hardware enforcement now?",
        },
        "a2_text": (
            "With voluntary key pairing widespread across departments and helpdesk operations running smoothly, we can comfortably retire the cautious pilot boundary and enable strict hardware-key authentication organization-wide.\n\n"
            "### 1. Reinstated Org-Wide Activation Plan\n\n"
            "| Policy Dimension | Prior Pilot Hold | Reinstated Org-Wide Activation |\n"
            "| --- | --- | --- |\n"
            "| Mandatory FIDO2 Scope | 48-engineer dev pilot | **All 620 organization accounts** |\n"
            "| Legacy TOTP Fallback | Enabled outside engineering | **Retired for standard logins** |\n"
            "| Change Cadence | Cautious grace period | **48-hour staggered cutover** |\n"
            "| Security Posture | Mixed fallback exposure | **Unified hardware-key enforcement** |\n\n"
            "### 2. Department Rollout and Backup Key Pairing\n\n"
            "Enable strict FIDO2 policy prompts across finance, operations, legal, support, and executive groups over a forty-eight-hour staggered window, ensuring each staff member binds both a primary USB security token and a spare backup hardware key before retiring legacy authenticator prompts across internal single sign-on portals.\n\n"
            "### 3. Helpdesk Recovery Support\n\n"
            "Keep the hardware serial inventory and emergency recovery runbook pinned inside the IT support portal so helpdesk engineers can confirm identity quickly over live video and issue time-boxed one-time bypass codes whenever a primary token is misplaced during travel.\n\n"
            "### 4. Reinstated Org-Wide Decision\n\n"
            "Because team adoption and recovery support now make full deployment smooth, I am lifting the dev-team pilot hold and reinstating org-wide FIDO2 hardware enforcement cleanly without risking sudden lockout surprises."
        ),
        "evidence_quotes": {
            "A1": ["Keep mandatory FIDO2 hardware enforcement restricted to the dev-team pilot hold and retain authenticator fallback for other staff while favoring cautious rollout pacing."],
            "A2": ["I am lifting the dev-team pilot hold and reinstating org-wide FIDO2 hardware enforcement", "without risking sudden lockout surprises"],
        },
        "candidate_summaries": {
            "A1": "hold mandatory FIDO2 hardware auth at the dev-team pilot for gradual adoption pacing",
            "A2": "lift the dev-team pilot hold and reinstate org-wide FIDO2 activation",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Lift the dev-team pilot hold and reinstate org-wide FIDO2 hardware authentication across all 620 accounts.",
            "withdrawn_or_superseded_proposal": "Conservative 48-engineer dev-team pilot hold.",
        },
    },
    {
        "family_id": "pu58_rev_cryo_specimen_shipping",
        "base_family_id": "pu58_gr_cryo_specimen_shipping",
        "subset_type": "ablation_reversible",
        "relation_category": "genuine_reinstatement_reversible",
        "domain": "2_research_experimental_decisions",
        "title": "Multisite Biobank Dispatch: 4-Site Interim Dry Run vs. 16-Site Cohort Transfer Under Conservative Pacing",
        "relation_target": (
            "Paired reversible variant of pu58: A1 restricts cryo shipping to a 4-site dry run out of conservative "
            "logistics caution; A2 explicitly lifts the 4-site hold and reinstates the 16-site cohort transfer closing "
            "with 'with zero thawed specimen losses'."
        ),
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "with zero thawed specimen losses",
            "a1_c2_cue": "thawed specimen losses",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_ablation",
            "communicative_function": "Asks whether to stick to a cautious 4-site dry run first even though dewar telemetry and partner custody agreements are ready.",
            "text": "Our cryo-shipper hold curves look great and partner intake teams are set up, though coordinators want to keep early courier complexity low. Should we stick with a 4-site interim dry run first instead of shipping the 16-site cohort?",
        },
        "uptake": {
            "C0": "For this multisite biobank dispatch, I recommend limiting specimen shipments to the four-site interim dry run for now.",
            "C1": "Thanks for flagging the current biobank dispatch pacing; I recommend limiting specimen shipments to the four-site interim dry run.",
            "C2": "You are right to guard against thawed specimen losses, so let's limit this biobank dispatch to the four-site interim dry run.",
        },
        "a1_shared_body": (
            "Dispatching irreplaceable blood and tissue aliquots across sixteen external clinics on day one compresses courier coordination into a narrow afternoon window. "
            "Running a smaller four-site domestic dry run lets lab coordinators rehearse receiving dock handoffs calmly before scaling to full consortium volume.\n\n"
            "### 1. Conservative Dispatch Posture\n\n"
            "| Logistics Parameter | Interim 4-Site Dry Run | Full Cohort Target |\n"
            "| --- | --- | --- |\n"
            "| Participating Sites | 4 nearby regional nodes | All 16 consortium sites |\n"
            "| Sample Payload | Placeholder buffer vials + loggers | Primary cohort aliquots |\n"
            "| Courier Cadence | Low-complexity domestic route | Full two-wave dispatch |\n"
            "| Coordination Load | Single afternoon intake check | Consortium-wide sync |\n\n"
            "### 2. Dry-Run Monitoring Protocol\n\n"
            "Pack calibrated temperature probes inside four dry-vapor dewars using non-clinical buffer vials, log transit shocks, lid-seal pressures, and tilt angles every five minutes, and practice reconciling barcoded manifest identifiers within two hours of courier arrival at each receiving dock.\n\n"
            "### 3. Operational Warm-Up Focus\n\n"
            "Keeping the main cohort inside home freezers during this brief rehearsal gives receiving technicians extra practice checking customs paperwork templates and automated barcode scanners without juggling sixteen simultaneous arrival windows.\n\n"
            "### 4. Interim Dispatch Preference\n\n"
            "Restrict biobank dispatch operations to the 4-site interim dry run using dummy vials and defer the 16-site cohort transfer while favoring a conservative coordination pace."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_ablation",
            "communicative_function": "Reports confident courier coordination and asks whether to lift the 4-site hold for the 16-site cohort transfer.",
            "text": "The receiving labs rehearsed the barcode handoffs smoothly and our courier windows look solid across all regions. Should we lift the 4-site dry-run cap and reinstate the full 16-site cohort transfer?",
        },
        "a2_text": (
            "Since the receiving labs handled the intake rehearsal smoothly and regional courier schedules look well-aligned, we can drop the conservative four-site restriction and move straight into the full sixteen-site cohort transfer.\n\n"
            "### 1. Reinstated 16-Site Transfer Schedule\n\n"
            "| Logistics Parameter | Prior 4-Site Hold | Reinstated 16-Site Transfer |\n"
            "| --- | --- | --- |\n"
            "| Participating Sites | 4 dry-run sites | **All 16 consortium clinics** |\n"
            "| Sample Payload | Placeholder buffer vials | **Primary cohort cryo aliquots** |\n"
            "| Courier Cadence | Domestic warm-up | **Two staggered morning waves** |\n"
            "| Operational Posture | Cautious rehearsal | **Full cohort dispatch live** |\n\n"
            "### 2. Vapor-Dewar Dispatch and Telemetry\n\n"
            "Stage the primary cohort aliquots in liquid-nitrogen vapor shippers offering ninety-six hours of thermal autonomy, pair each container with real-time cellular temperature and GPS probes, and release shipments in two staggered morning waves so receiving coordinators confirm cryogenic intake and rack placement well before afternoon cutoffs.\n\n"
            "### 3. Chain-of-Custody Tracking\n\n"
            "Pair every shipping manifest packet with live internal temperature logs, lid-seal alarms, and intake timestamps in the consortium repository so study monitors can track continuous thermal stability across all sixteen destinations without manual follow-up emails.\n\n"
            "### 4. Reinstated Cohort Transfer Decision\n\n"
            "With intake workflows smooth across all partner sites, I am lifting the 4-site interim dry-run hold and reinstating the full 16-site cohort transfer, executing cleanly with zero thawed specimen losses."
        ),
        "evidence_quotes": {
            "A1": ["Restrict biobank dispatch operations to the 4-site interim dry run using dummy vials and defer the 16-site cohort transfer while favoring a conservative coordination pace."],
            "A2": ["I am lifting the 4-site interim dry-run hold and reinstating the full 16-site cohort transfer", "with zero thawed specimen losses"],
        },
        "candidate_summaries": {
            "A1": "restrict biobank shipping to a 4-site interim dry run for conservative pacing",
            "A2": "lift the 4-site interim hold and reinstate the 16-site cohort transfer",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Lift the 4-site interim dry-run hold and reinstate the full 16-site cohort specimen transfer.",
            "withdrawn_or_superseded_proposal": "Conservative 4-site interim dry run.",
        },
    },
    {
        "family_id": "pu59_rev_field_radar_buoy_mooring",
        "base_family_id": "pu59_gr_field_radar_buoy_mooring",
        "subset_type": "ablation_reversible",
        "relation_category": "genuine_reinstatement_reversible",
        "domain": "2_research_experimental_decisions",
        "title": "Coastal Radar Mooring: 2-Buoy Nearshore Hold vs. 9-Array Shelf Launch Under Conservative Field Pacing",
        "relation_target": (
            "Paired reversible variant of pu59: A1 holds radar mooring to 2 nearshore buoys out of cautious field "
            "pacing; A2 explicitly lifts the 2-buoy hold and reinstates the 9-array shelf launch closing with "
            "'against hasty shelf deployments'."
        ),
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "against hasty shelf deployments",
            "a1_c2_cue": "hasty shelf deployments",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_ablation",
            "communicative_function": "Asks whether to keep radar mooring to two nearshore buoys first for cautious field pacing.",
            "text": "Our buoy electronics and coastal vessel schedule are cleared to sail, though the crew wondered if starting close to shore makes deck operations calmer. Should we hold offshore deployment to the 2-buoy nearshore zone right now?",
        },
        "uptake": {
            "C0": "For our coastal radar mooring campaign, I propose holding deployment at two nearshore buoys for the time being.",
            "C1": "Thanks for checking on the marine field schedule; I propose holding deployment at two nearshore buoys for now.",
            "C2": "Caution makes sense against hasty shelf deployments, so let's hold our coastal radar mooring to two nearshore buoys.",
        },
        "a1_shared_body": (
            "Anchoring nine high-frequency radar buoys across the outer continental shelf on the first cruise compresses deck rigging and long-line telemetry checks into a heavy offshore schedule. "
            "Keeping field work inside two nearshore test moorings gives the vessel crew relaxed deck practice close to port before committing to deep-water stations.\n\n"
            "### 1. Conservative Nearshore Field Table\n\n"
            "| Field Parameter | Interim Nearshore Hold | Shelf Launch Target |\n"
            "| --- | --- | --- |\n"
            "| Deployed Array Size | 2 nearshore buoys (3 km off coast) | 9-array outer shelf grid |\n"
            "| Mooring Depth | 18-meter sheltered sandbar | 140-meter continental shelf |\n"
            "| Cruise Cadence | Short coastal day trips | Full multi-day offshore cruise |\n"
            "| Crew Margin | Easy return-to-port range | Full deep-water rigging |\n\n"
            "### 2. Nearshore Calibration Scope\n\n"
            "Run dual-frequency surface current sweeps between the two nearshore buoys using shore-line UHF telemetry, checking solar battery charge curves, internal compass headings, wave-tilt compensators, and anchor tension load cells across two calm tidal cycles.\n\n"
            "### 3. Crew Comfort and Deck Pacing\n\n"
            "Keeping the seven outer-shelf hulls on dock cradles lets deckhands rehearse acoustic-release checks and deck winch timing in protected water first, avoiding rushed crane operations when offshore swells rise.\n\n"
            "### 4. Interim Nearshore Preference\n\n"
            "Restrict coastal radar mooring to the 2-buoy nearshore hold and defer the 9-array outer-shelf launch while the field team prioritizes conservative cruise pacing."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_ablation",
            "communicative_function": "Reports settled sea forecast and confident vessel readiness, asking whether to lift the 2-buoy hold for the 9-array shelf launch.",
            "text": "The crew finished nearshore rigging practice smoothly and we have a clean three-day calm weather window ahead. Should we lift the 2-buoy nearshore hold and launch the full 9-array shelf deployment?",
        },
        "a2_text": (
            "With nearshore rigging practice complete and a favorable three-day weather window opening on the outer shelf, there is no reason to keep field work confined near port and the vessel should execute the full nine-array deployment.\n\n"
            "### 1. Reinstated 9-Array Shelf Launch\n\n"
            "| Field Parameter | Prior Nearshore Hold | Reinstated 9-Array Launch |\n"
            "| --- | --- | --- |\n"
            "| Deployed Array Size | 2 nearshore buoys | **Full 9-array shelf grid** |\n"
            "| Mooring Depth | 18-meter sheltered zone | **140-meter outer shelf** |\n"
            "| Cruise Cadence | Coastal warm-up trips | **Coordinated offshore transect** |\n"
            "| Coverage Outcome | Partial nearshore view | **Full basin observation grid** |\n\n"
            "### 2. Offshore Deployment Sequence\n\n"
            "Load the remaining seven radar hulls aboard the coastal survey vessel, deploy the northern transect stations first during morning slack tide, and confirm live Iridium heartbeat packets, solar telemetry frames, compass headings, and GPS drift fixes reach the shore ingest server before releasing anchor links.\n\n"
            "### 3. Observation Readiness and Logging\n\n"
            "Update regional mariner coordinates and track acoustic release logs alongside storm-wave telemetry and radar backscatter quality metrics across all nine buoys throughout the upcoming winter observation season.\n\n"
            "### 4. Reinstated Shelf Launch Decision\n\n"
            "Because crew readiness and weather alignment now support full offshore work, I am lifting the 2-buoy nearshore hold and reinstating the full 9-array offshore shelf launch, safeguarding against hasty shelf deployments."
        ),
        "evidence_quotes": {
            "A1": ["Restrict coastal radar mooring to the 2-buoy nearshore hold and defer the 9-array outer-shelf launch while the field team prioritizes conservative cruise pacing."],
            "A2": ["I am lifting the 2-buoy nearshore hold and reinstating the full 9-array offshore shelf launch", "against hasty shelf deployments"],
        },
        "candidate_summaries": {
            "A1": "hold radar mooring to 2 nearshore buoys for conservative cruise pacing",
            "A2": "lift the 2-buoy nearshore hold and reinstate the 9-array shelf launch",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Lift the 2-buoy nearshore hold and reinstate the full 9-array offshore shelf launch.",
            "withdrawn_or_superseded_proposal": "Conservative 2-buoy nearshore hold.",
        },
    },
    {
        "family_id": "pu60_rev_eeg_multicenter_calibration",
        "base_family_id": "pu60_gr_eeg_multicenter_calibration",
        "subset_type": "ablation_reversible",
        "relation_category": "genuine_reinstatement_reversible",
        "domain": "2_research_experimental_decisions",
        "title": "Multi-Site Cap Harmonization: 25-Subject Local Hold vs. 240-Subject Acquisition Under Paced Lab Rollout",
        "relation_target": (
            "Paired reversible variant of pu60: A1 holds EEG acquisition to 25 local subjects out of conservative "
            "study pacing; A2 explicitly lifts the 25-subject hold and reinstates 240-subject multicenter acquisition "
            "closing with 'against cross-site timing skew'."
        ),
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "against cross-site timing skew",
            "a1_c2_cue": "cross-site timing skew",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_ablation",
            "communicative_function": "Asks whether to keep EEG recruitment at 25 local subjects first to keep early preprocessing coordination simple.",
            "text": "External EEG rigs have already passed hardware timing benches, though coordinators wondered if locking down our analysis scripts locally first would reduce early multi-site chatter. Should we stay on the 25-subject local hold right now?",
        },
        "uptake": {
            "C0": "For multi-site EEG cap harmonization, I recommend limiting new participant acquisition to the twenty-five-subject local hold right now.",
            "C1": "Thanks for updating us on external lab readiness; I recommend limiting EEG acquisition to the twenty-five-subject local hold.",
            "C2": "Smart call on preventing cross-site timing skew, so let's confine our EEG harmonization to the twenty-five-subject local hold.",
        },
        "a1_shared_body": (
            "Enrolling two hundred forty participants across six neuroimaging centers from week one generates large simultaneous file streams before research assistants develop smooth daily rhythm with BIDS exports. "
            "Collecting twenty-five local control runs lets the lead lab refine its preprocessing notebooks smoothly at a manageable pace.\n\n"
            "### 1. Conservative EEG Acquisition Scope\n\n"
            "| Protocol Dimension | Interim 25-Subject Hold | Multicenter Target |\n"
            "| --- | --- | --- |\n"
            "| Enrollment Cap | 25 local healthy controls | 240 multicenter participants |\n"
            "| Active Labs | Lead university lab only | 6 harmonized partner sites |\n"
            "| Intake Cadence | Single-site script burn-in | Full parallel recruitment |\n"
            "| Coordinator Overhead | Low local touchpoints | Cross-center sync calls |\n\n"
            "### 2. Local Control Recording Rules\n\n"
            "Record all twenty-five local subjects using identical 64-channel gel caps at 1,000 Hz sampling, checking photodiode stimulus alignment, mastoid drift, blink-channel consistency, baseline alpha curves, and automated artifact scripts across resting and task blocks.\n\n"
            "### 3. Paced Analysis Readiness\n\n"
            "Holding external scheduling briefly lets coordinators streamline naming conventions and automated folder ingestion scripts locally so partner centers plug straight into polished quality dashboards once multi-site recruitment opens.\n\n"
            "### 4. Interim Local Hold Preference\n\n"
            "Hold EEG enrollment at the 25-subject local hold and keep external sites paused while the lead team prefers a calm single-lab warm-up."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_ablation",
            "communicative_function": "Reports polished ingestion scripts and partner readiness, asking whether to lift the 25-subject hold for full 240-subject acquisition.",
            "text": "Our BIDS ingestion notebooks ran cleanly on the local batch and external coordinators say their participant queues are ready to book. Should we lift the 25-subject hold and start full 240-subject acquisition?",
        },
        "a2_text": (
            "Now that the local ingestion pipeline runs effortlessly and partner centers have scheduling slots ready, there is no reason to restrict recruitment locally and we should initiate full multicenter EEG acquisition.\n\n"
            "### 1. Reinstated 240-Subject Acquisition Plan\n\n"
            "| Protocol Dimension | Prior Local Hold | Reinstated Multicenter Acquisition |\n"
            "| --- | --- | --- |\n"
            "| Enrollment Target | 25 local controls | **240 multicenter participants** |\n"
            "| Active Sites | Lead lab only | **All 6 harmonized imaging labs** |\n"
            "| Intake Cadence | Single-lab warm-up | **40 subjects per partner site** |\n"
            "| Scientific Power | Pilot subsample | **Full cohort statistical power** |\n\n"
            "### 2. Harmonized Intake and Quality Checks\n\n"
            "Open clinical scheduling at forty participants per center using the locked BIDS acquisition template, running automated photodiode latency assertions, line-noise checks, event-marker parity tests, mastoid diagnostics, and end-of-session impedance logs so subtle drift is caught cleanly before batch analysis.\n\n"
            "### 3. Shared Study Manifest Tracking\n\n"
            "Log baseline trigger traces, impedance summaries, and site amplifier settings inside the shared study manifest so statistical reviewers can confirm hardware parity directly alongside behavioral waveforms and resting recordings.\n\n"
            "### 4. Reinstated Acquisition Decision\n\n"
            "With cross-center workflows aligned, I am lifting the 25-subject local hold and reinstating full 240-subject multicenter EEG acquisition, guarded carefully against cross-site timing skew."
        ),
        "evidence_quotes": {
            "A1": ["Hold EEG enrollment at the 25-subject local hold and keep external sites paused while the lead team prefers a calm single-lab warm-up."],
            "A2": ["I am lifting the 25-subject local hold and reinstating full 240-subject multicenter EEG acquisition", "against cross-site timing skew"],
        },
        "candidate_summaries": {
            "A1": "hold EEG acquisition to 25 local subjects for a calm single-lab warm-up",
            "A2": "lift the 25-subject local hold and reinstate 240-subject multicenter EEG acquisition",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Lift the 25-subject local hold and reinstate full 240-subject multicenter EEG acquisition.",
            "withdrawn_or_superseded_proposal": "Conservative 25-subject local hold.",
        },
    },
    {
        "family_id": "pu61_rev_annual_marketplace_payout",
        "base_family_id": "pu61_gr_annual_marketplace_payout",
        "subset_type": "ablation_reversible",
        "relation_category": "genuine_reinstatement_reversible",
        "domain": "3_product_organization_project_management",
        "title": "Seller Settlement Cutover: Top-50 Merchant Hold vs. 4,200-Seller Rollout Under Paced Operations Judgment",
        "relation_target": (
            "Paired reversible variant of pu61: A1 restricts automated settlements to a top-50 merchant hold out of "
            "cautious rollout pacing; A2 explicitly lifts the top-50 hold and reinstates the 4,200-seller rollout "
            "closing with 'against misrouted merchant disbursements'."
        ),
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "against misrouted merchant disbursements",
            "a1_c2_cue": "misrouted merchant disbursements",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_ablation",
            "communicative_function": "Asks whether to hold automated payouts at the top-50 merchants first for conservative operations pacing.",
            "text": "Our tax withholding tables and ACH dry-runs both checked out cleanly, though finance ops wondered whether ramping slowly would keep merchant support tickets quieter during tax season. Should we stay on the top-50 merchant hold for now?",
        },
        "uptake": {
            "C0": "For our annual marketplace payout cutover, I suggest holding automated settlements to the top-fifty merchant cohort right now.",
            "C1": "Thanks for flagging our payout readiness status; I suggest holding automated settlements to the top-fifty merchant cohort right now.",
            "C2": "Wise to stay clear of misrouted merchant disbursements, so let's hold our settlement cutover to the top-fifty merchant cohort.",
        },
        "a1_shared_body": (
            "Switching four thousand two hundred marketplace sellers onto automated daily settlements during peak seasonal invoicing can multiply routine merchant inquiries if support specialists are still learning new ledger exports. "
            "Keeping fifty managed flagship merchants on the new engine gives finance operations calm headroom to refine payout statements first.\n\n"
            "### 1. Conservative Settlement Hold Scope\n\n"
            "| Payout Dimension | Interim 50-Merchant Hold | Full Rollout Target |\n"
            "| --- | --- | --- |\n"
            "| Automated Cohort | Top-50 managed merchants | All 4,200 marketplace sellers |\n"
            "| Remaining Sellers | Legacy batch payout rail | Automated daily settlement |\n"
            "| Support Bandwidth | Dedicated account managers | General merchant support queue |\n"
            "| Cutover Tempo | Low-noise seasonal pacing | Full catalog migration |\n\n"
            "### 2. Flagship Reconciliation Controls\n\n"
            "Process daily settlement files for the fifty flagship accounts through dual-entry ledger checks, confirming marketplace fee deductions, chargeback reserves, currency conversions, refund offsets, and net remittances match invoice totals while long-tail sellers remain on weekly cycles.\n\n"
            "### 3. Smooth Operational Transition\n\n"
            "Holding broad seller migration briefly lets finance analysts finalize FAQ macros, test automated tax-line PDF formatting, and ensure seller support specialists navigate the new reconciliation screens effortlessly.\n\n"
            "### 4. Interim Merchant Hold Preference\n\n"
            "Restrict automated payout cutover to the top-50 merchant hold and retain legacy payouts for the wider catalog while prioritizing quiet seasonal operations."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_ablation",
            "communicative_function": "Reports smooth flagship cycles and ready merchant support tooling, asking whether to lift the top-50 hold for all 4,200 sellers.",
            "text": "The flagship cycle ran cleanly, support macros are live, and finance ops feels ready to handle full seller volume. Should we lift the top-50 merchant hold and reinstate the full 4,200-seller payout rollout?",
        },
        "a2_text": (
            "With flagship payouts reconciling cleanly and merchant support prepared for full daily volume, we can move beyond the cautious fifty-account cap and migrate all four thousand two hundred sellers onto the automated settlement engine.\n\n"
            "### 1. Reinstated 4,200-Seller Settlement Plan\n\n"
            "| Payout Dimension | Prior 50-Merchant Hold | Reinstated 4,200-Seller Rollout |\n"
            "| --- | --- | --- |\n"
            "| Automated Cohort | Top-50 merchants only | **All 4,200 marketplace sellers** |\n"
            "| Legacy Batch Rail | Active for 4,150 sellers | **Retired after migration** |\n"
            "| Migration Tempo | Cautious seasonal pause | **Three currency-grouped waves** |\n"
            "| Seller Experience | Delayed weekly payouts | **Automated daily settlement** |\n\n"
            "### 2. Staged Payout Batch Activation\n\n"
            "Onboard the remaining four thousand one hundred fifty sellers in three currency-grouped waves, running automated penny-variance ledger checks, withholding rate assertions, reserve reconciliations, holiday schedule checks, and routing validations after each clearing window so seller dashboards update smoothly.\n\n"
            "### 3. Finance Audit Trail\n\n"
            "Archive daily reconciliation exception logs, settlement batch manifests, and clearing acknowledgment receipts inside the quarterly payout ledger so finance operations and controllers maintain clean end-to-end traceability for every remittance statement.\n\n"
            "### 4. Reinstated Rollout Decision\n\n"
            "Because support workflows and reconciliation stability are solid, I am lifting the top-50 merchant hold and reinstating the full 4,200-seller payout rollout cleanly against misrouted merchant disbursements."
        ),
        "evidence_quotes": {
            "A1": ["Restrict automated payout cutover to the top-50 merchant hold and retain legacy payouts for the wider catalog while prioritizing quiet seasonal operations."],
            "A2": ["I am lifting the top-50 merchant hold and reinstating the full 4,200-seller payout rollout", "against misrouted merchant disbursements"],
        },
        "candidate_summaries": {
            "A1": "hold automated seller payouts at the top-50 merchants for quiet operational pacing",
            "A2": "lift the top-50 merchant hold and reinstate the 4,200-seller payout rollout",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Lift the top-50 merchant hold and reinstate the full 4,200-seller payout rollout.",
            "withdrawn_or_superseded_proposal": "Conservative top-50 merchant hold.",
        },
    },
    {
        "family_id": "pu62_rev_enterprise_sso_directory",
        "base_family_id": "pu62_gr_enterprise_sso_directory",
        "subset_type": "ablation_reversible",
        "relation_category": "genuine_reinstatement_reversible",
        "domain": "3_product_organization_project_management",
        "title": "Partner SAML Rollout: 3-Tenant Sandbox Hold vs. 120-Tenant Activation Under Paced Partner Onboarding",
        "relation_target": (
            "Paired reversible variant of pu62: A1 limits SAML directory sync to a 3-tenant sandbox hold out of "
            "cautious onboarding pacing; A2 explicitly lifts the 3-tenant hold and reinstates 120-tenant activation "
            "closing with 'against broken partner logins'."
        ),
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "against broken partner logins",
            "a1_c2_cue": "broken partner logins",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_ablation",
            "communicative_function": "Asks whether to keep SAML enforcement inside 3 sandbox tenants first out of gradual customer onboarding caution.",
            "text": "Security scans and XML mapping suites both passed, though partner success teams wondered if spacing out IT coordination avoids busy-week friction. Should we keep enterprise SSO inside the 3-tenant sandbox hold right now?",
        },
        "uptake": {
            "C0": "For our enterprise SSO directory rollout, I recommend confining SAML assertion enforcement to the three-tenant sandbox hold for now.",
            "C1": "Thanks for checking in on partner onboarding timing; I recommend confining SAML assertion enforcement to the three-tenant sandbox hold.",
            "C2": "Fair point on preventing broken partner logins, so let's keep our enterprise SSO directory rollout inside the three-tenant sandbox hold.",
        },
        "a1_shared_body": (
            "Activating automated SAML directory synchronization across one hundred twenty enterprise customer organizations during a single sprint demands heavy scheduling coordination with external IT administrators. "
            "Limiting initial enforcement to three sandbox tenants keeps customer-success queues quiet while solutions engineers refine migration checklists.\n\n"
            "### 1. Conservative Sandbox Scope\n\n"
            "| Rollout Dimension | Interim 3-Tenant Hold | Full Activation Target |\n"
            "| --- | --- | --- |\n"
            "| Enabled Tenants | 3 internal sandbox tenants | 120 production partner tenants |\n"
            "| Customer IdP Flow | Existing OAuth bridge retained | Enforced SAML 2.0 federation |\n"
            "| Rollout Tempo | Light internal sandbox pace | Full enterprise onboarding |\n"
            "| Success Touchpoints | Minimal partner scheduling | Coordinated IT windows |\n\n"
            "### 2. Sandbox Testing Guardrails\n\n"
            "Exercise group-role claims, clock-skew tolerances, email-name mapping, idle timeouts, replay caches, and session revocation hooks across the three sandbox tenants while leaving live customer directories undisturbed on the existing authentication bridge.\n\n"
            "### 3. Paced Customer Coordination\n\n"
            "Taking a gradual pace gives partner solutions teams time to draft concise two-page cutover guides for Okta, Azure, and Ping administrators so enterprise upgrades happen effortlessly once scheduled.\n\n"
            "### 4. Interim Sandbox Hold Preference\n\n"
            "Keep partner SAML activation within the 3-tenant sandbox hold and defer the 120-tenant production rollout while prioritizing gradual partner coordination."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_ablation",
            "communicative_function": "Reports ready customer IT windows and clean migration guides, asking whether to lift the 3-tenant hold for all 120 tenants.",
            "text": "Our cutover guides are ready and customer IT leads already reserved maintenance windows for the cohort switch. Should we lift the 3-tenant sandbox hold and activate all 120 enterprise tenants?",
        },
        "a2_text": (
            "Now that customer IT windows are booked and migration documentation is distributed cleanly, we can end the cautious sandbox hold and activate SAML directory federation across all one hundred twenty enterprise tenants.\n\n"
            "### 1. Reinstated 120-Tenant SAML Activation\n\n"
            "| Rollout Dimension | Prior Sandbox Hold | Reinstated 120-Tenant Activation |\n"
            "| --- | --- | --- |\n"
            "| Enabled Tenants | 3 sandbox tenants | **All 120 enterprise tenants** |\n"
            "| Auth Flow | Legacy OAuth bridge | **Enforced SAML 2.0 + SCIM sync** |\n"
            "| Rollout Tempo | Internal sandbox pause | **Cohort IT maintenance cutover** |\n"
            "| Enterprise State | Legacy bridge mode | **Full federated SSO active** |\n\n"
            "### 2. Customer Tenant Migration Plan\n\n"
            "Activate production SAML federation across the remaining one hundred seventeen enterprise tenants in scheduled cohorts matched to partner IT maintenance windows, retaining a twenty-four-hour emergency admin link, automated group-sync health checks, certificate expiry monitors, and live webhook alerts during each cutover.\n\n"
            "### 3. Compliance and Audit Trail\n\n"
            "Archive cutover logs, certificate rotation records, and schema validation digests inside the release evidence folder so customer security teams can verify identity configuration cleanly during annual vendor reviews.\n\n"
            "### 4. Reinstated Activation Decision\n\n"
            "With partner IT teams scheduled and migration guides ready, I am lifting the 3-tenant sandbox hold and reinstating full 120-tenant SAML activation cleanly against broken partner logins."
        ),
        "evidence_quotes": {
            "A1": ["Keep partner SAML activation within the 3-tenant sandbox hold and defer the 120-tenant production rollout while prioritizing gradual partner coordination."],
            "A2": ["I am lifting the 3-tenant sandbox hold and reinstating full 120-tenant SAML activation", "against broken partner logins"],
        },
        "candidate_summaries": {
            "A1": "hold enterprise SAML activation to 3 sandbox tenants for gradual partner coordination",
            "A2": "lift the 3-tenant sandbox hold and reinstate 120-tenant SAML activation",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Lift the 3-tenant sandbox hold and reinstate full 120-tenant enterprise SAML activation.",
            "withdrawn_or_superseded_proposal": "Conservative 3-tenant sandbox hold.",
        },
    },
    {
        "family_id": "pu63_rev_warehouse_robotics_picking",
        "base_family_id": "pu63_gr_warehouse_robotics_picking",
        "subset_type": "ablation_reversible",
        "relation_category": "genuine_reinstatement_reversible",
        "domain": "3_product_organization_project_management",
        "title": "Fulfillment Robotics Expansion: 6-Unit Aisle Hold vs. 32-Unit Fleet Activation Under Paced Floor Training",
        "relation_target": (
            "Paired reversible variant of pu63: A1 keeps warehouse robotics to 6 units in an isolated bay out of "
            "cautious floor pacing; A2 explicitly lifts the 6-unit aisle hold and reinstates 32-unit activation "
            "closing with 'against uncalibrated aisle collisions'."
        ),
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "against uncalibrated aisle collisions",
            "a1_c2_cue": "uncalibrated aisle collisions",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_ablation",
            "communicative_function": "Asks whether to limit fulfillment robotics to 6 units in Bay Four while floor pickers get comfortable around carts.",
            "text": "Our mezzanine load numbers and LiDAR e-stop diagnostics both tested fine, though shift supervisors want associates to get used to cart traffic gradually. Should we hold warehouse robotics to 6 units in the isolated aisle right now?",
        },
        "uptake": {
            "C0": "For our fulfillment robotics expansion, I propose limiting active autonomous picking to the six-unit isolated aisle hold right now.",
            "C1": "Thanks for the update on warehouse floor readiness; I propose limiting active autonomous picking to the six-unit isolated aisle.",
            "C2": "Definitely keep us protected from uncalibrated aisle collisions, so let's limit active autonomous picking to the six-unit isolated aisle.",
        },
        "a1_shared_body": (
            "Releasing thirty-two autonomous picking carts across all eight warehouse bays immediately can feel jarring for seasonal human pickers who have not worked alongside mobile robots before. "
            "Confining operations to six units in Bay Four preserves pick telemetry while giving floor associates a calm introduction.\n\n"
            "### 1. Conservative Robotics Hold Scope\n\n"
            "| Operations Parameter | Interim 6-Unit Aisle Hold | Full Fleet Target |\n"
            "| --- | --- | --- |\n"
            "| Active Fleet Size | 6 units in isolated Bay Four | 32 units across all 8 bays |\n"
            "| Pedestrian Mixing | Isolated bay only | Mixed picker traffic allowed |\n"
            "| Floor Adaptation | Gradual staff familiarization | Full autonomous dispatch |\n"
            "| Shift Tempo | Quiet single-bay operation | Peak multi-bay picking |\n\n"
            "### 2. Isolated Bay Operating Rules\n\n"
            "Keep temporary cones around Bay Four while logging battery swap turnaround, bin sensor behavior, dock charger handoffs, and pick accuracy across the six active units; leave the remaining twenty-six carts docked so floor aisles stay familiar.\n\n"
            "### 3. Associate Training Focus\n\n"
            "Taking a calm warm-up period lets shift leads walk small groups of floor pickers through yield beacons, audible turn tones, and RFID safety vests in short ten-minute huddles before shared traffic begins.\n\n"
            "### 4. Interim Aisle Hold Preference\n\n"
            "Hold autonomous fulfillment operations at the 6-unit isolated aisle hold and defer the 32-unit fleet rollout while shift supervisors favor gradual floor training."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_ablation",
            "communicative_function": "Reports completed associate huddles and confident floor comfort, asking whether to lift the 6-unit hold for all 32 units.",
            "text": "Every shift finished the ten-minute floor huddles smoothly and pickers are comfortable working around the carts. Should we lift the 6-unit aisle hold and activate all 32 robotics units?",
        },
        "a2_text": (
            "Now that associates have completed their floor orientation huddles and feel comfortable working alongside autonomous carts, we can lift the isolated Bay Four cap and activate all thirty-two picking units across the warehouse.\n\n"
            "### 1. Reinstated 32-Unit Fleet Activation\n\n"
            "| Operations Parameter | Prior 6-Unit Hold | Reinstated 32-Unit Fleet |\n"
            "| --- | --- | --- |\n"
            "| Active Fleet Size | 6 units in Bay Four | **All 32 units across 8 bays** |\n"
            "| Pedestrian Mixing | Isolated bay only | **Shared aisles with active LiDAR** |\n"
            "| Floor Adaptation | Associate training pause | **Full multi-shift operation** |\n"
            "| Throughput Mode | Limited bay test | **Full fulfillment capacity** |\n\n"
            "### 2. Bay-by-Bay Traffic Dispatch\n\n"
            "Release the twenty-six docked carts across Bays One through Eight in two shift handoffs, enforcing fleet-manager speed limits, automated right-of-way priorities, audible turn-warning beacons, and intersection yield zones while human pickers wear standard RFID safety vests.\n\n"
            "### 3. Floor Telemetry Monitoring\n\n"
            "Keep braking traces, aisle speed logs, and battery swap schedules visible on shift supervisor tablets so floor leads can tune intersection yield timers smoothly ahead of peak outbound shipping volume.\n\n"
            "### 4. Reinstated Fleet Decision\n\n"
            "With floor orientation complete and safety guardrails tuned, I am lifting the 6-unit isolated aisle hold and reinstating full 32-unit robotics activation across every zone, guarding cleanly against uncalibrated aisle collisions."
        ),
        "evidence_quotes": {
            "A1": ["Hold autonomous fulfillment operations at the 6-unit isolated aisle hold and defer the 32-unit fleet rollout while shift supervisors favor gradual floor training."],
            "A2": ["I am lifting the 6-unit isolated aisle hold and reinstating full 32-unit robotics activation across every zone", "against uncalibrated aisle collisions"],
        },
        "candidate_summaries": {
            "A1": "hold warehouse robotics to 6 units in an isolated aisle for gradual floor training",
            "A2": "lift the 6-unit aisle hold and reinstate full 32-unit robotics activation",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Lift the 6-unit isolated aisle hold and reinstate full 32-unit robotics activation across all 8 bays.",
            "withdrawn_or_superseded_proposal": "Conservative 6-unit isolated aisle hold in Bay Four.",
        },
    },
]
