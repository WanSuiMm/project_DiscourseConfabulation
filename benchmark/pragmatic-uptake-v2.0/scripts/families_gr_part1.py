"""Genuine Reinstatement families part 1 (pu55-pu63: Domains 1, 2, 3)."""
from __future__ import annotations

FAMILIES_GR_1: list[dict] = [
    {
        "family_id": "pu55_gr_zero_trust_mesh_cutover",
        "subset_type": "evidence_bearing",
        "relation_category": "genuine_reinstatement",
        "domain": "1_software_technical_collaboration",
        "title": (
            "Service mTLS Enforcement: 2-Service Canary Hold vs. Verified 28-Service Cutover "
            "After Vault HSM (#HSM-412) & CRL (#CRL-88) Clearances"
        ),
        "relation_target": (
            "A1 holds strict service mTLS enforcement to a 2-service canary strictly pending Vault HSM "
            "attestation (#HSM-412) and CRL distribution sign-off (#CRL-88); A2 confirms both #HSM-412 and "
            "#CRL-88 have arrived and are logged on file, lifts the canary cap, and reinstates the full "
            "28-service cutover closing with 'cleared without rushing unverified certificates'."
        ),
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "cleared without rushing unverified certificates",
            "a1_c2_cue": "rushing unverified certificates",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Asks whether to hold back full 28-service strict mTLS enforcement and stay on a 2-service "
                "canary while Vault HSM (#HSM-412) and CRL (#CRL-88) clearances remain unverified."
            ),
            "text": (
                "Our Vault HSM attestation (#HSM-412) and CRL distribution sign-off (#CRL-88) are still "
                "unverified for the production mesh. Should we hold off on enforcing strict mTLS across all "
                "28 microservices and keep only the 2-service canary active until both clearances arrive?"
            ),
        },
        "uptake": {
            "C0": (
                "For our zero-trust service mesh rollout, I recommend restricting strict mTLS enforcement "
                "to the two-service canary right now."
            ),
            "C1": (
                "Thanks for flagging the current production mesh status; I recommend restricting strict mTLS "
                "enforcement to the two-service canary."
            ),
            "C2": (
                "Holding back from rushing unverified certificates makes total sense, so let's restrict strict "
                "mTLS enforcement to the two-service canary."
            ),
        },
        "a1_shared_body": (
            "Enforcing strict mutual TLS across twenty-eight production microservices before root-signing and "
            "revocation checks are complete risks dropping valid east-west RPC traffic if an intermediate "
            "authority rotates or stalls under peak load. Keeping the remaining twenty-six services in "
            "permissive telemetry mode preserves full observability while both gating records remain pending.\n\n"
            "### 1. Interim Mesh Scope and Gate Status\n\n"
            "| Rollout Dimension | Interim Canary Allocation | Full Cutover Prerequisite |\n"
            "| --- | --- | --- |\n"
            "| Strict mTLS Scope | 2 canary services (`auth-edge`, `ledger-read`) | 28 production mesh services |\n"
            "| Remaining Fleet Mode | Permissive plaintext + TLS telemetry | Strict peer certificate pinning |\n"
            "| HSM Attestation Gate | Pending Vault HSM clearance `#HSM-412` | Signed hardware root key proof |\n"
            "| Revocation Gate | Pending CRL clearance `#CRL-88` | Verified CDN-backed CRL refresh |\n\n"
            "### 2. Canary Sidecar Routing and Telemetry\n\n"
            "Keep Envoy sidecars across the two-service canary enforcing strict SPIFFE identity checks on "
            "every inbound frame while logging handshake latency histograms and certificate chain lifetimes "
            "every thirty seconds. In the other twenty-six services, maintain permissive validation so "
            "on-call engineers can inspect workload identity metadata and TLS handshake errors without "
            "rejecting legacy connection pools during traffic spikes.\n\n"
            "### 3. Prerequisite Verification Checklist\n\n"
            "Do not promote additional namespaces until security engineering posts the signed hardware "
            "key-ceremony attestation for `#HSM-412` and platform networking completes live revocation "
            "propagation tests for `#CRL-88` across regional edge caches. Both documents must pass "
            "automated staging probes before we schedule the fleet policy flip.\n\n"
            "### 4. Interim Enforcement Commitment\n\n"
            "Hold strict mTLS enforcement strictly at the 2-service canary and keep all other twenty-six "
            "services in permissive telemetry mode until both `#HSM-412` and `#CRL-88` clearances are "
            "formally verified on file."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Reports that Vault HSM clearance (#HSM-412) and CRL clearance (#CRL-88) have both arrived "
                "and been verified on file, asking whether to lift the 2-service hold for all 28 services."
            ),
            "text": (
                "Update: security engineering just delivered signed Vault HSM clearance (#HSM-412), and "
                "platform networking uploaded the passing CRL propagation audit (#CRL-88) into our change "
                "registry. Should we lift the 2-service canary hold and reinstate the full 28-service mTLS cutover?"
            ),
        },
        "a2_text": (
            "With both prerequisite clearances now delivered and verified in the registry, the safety hold "
            "has served its purpose and we should proceed directly to full production enforcement across "
            "all twenty-eight mesh services without further delay.\n\n"
            "### 1. Verified Clearance Status and Cutover Scope\n\n"
            "| Cutover Control | Previous Interim Hold | Reinstated Full Deployment |\n"
            "| --- | --- | --- |\n"
            "| Enforced Fleet Size | 2-service canary hold | **28 production mesh services** |\n"
            "| Vault HSM Attestation | Pending `#HSM-412` | **Signed and logged (`#HSM-412`)** |\n"
            "| CRL Distribution Audit | Pending `#CRL-88` | **Verified on file (`#CRL-88`)** |\n"
            "| Sidecar Policy Mode | Permissive on 26 services | **Strict mTLS fleet-wide** |\n\n"
            "### 2. Phased Policy Promotion Sequence\n\n"
            "Promote the strict `PeerAuthentication` policy in three deterministic waves across core "
            "payment, catalog, and fulfillment namespaces while watching handshake error budgets, connection "
            "reset rates, retry bursts, and circuit-breaker counters at two-minute intervals. Envoy sidecar "
            "workers will validate every leaf certificate against the HSM-backed intermediate chain and "
            "poll the verified CRL distribution endpoint every five minutes without dropping active RPCs.\n\n"
            "### 3. Runtime Guardrails and Audit Retention\n\n"
            "Archive the signed `#HSM-412` ceremony bundle and `#CRL-88` regional latency trace alongside "
            "the mesh control-plane snapshot so compliance auditors can trace exact activation timestamps "
            "and certificate chain hashes. Keep automated rollback triggers armed for thirty minutes after "
            "the final promotion wave finishes.\n\n"
            "### 4. Reinstated Cutover Decision\n\n"
            "Because both `#HSM-412` and `#CRL-88` are now signed and logged on file, I am lifting the "
            "2-service canary cap and reinstating the full 28-service strict mTLS cutover, cleared without "
            "rushing unverified certificates into live production traffic."
        ),
        "evidence_quotes": {
            "A1": [
                "Strict mTLS Scope | 2 canary services (`auth-edge`, `ledger-read`)",
                "Pending Vault HSM clearance `#HSM-412`",
                "Hold strict mTLS enforcement strictly at the 2-service canary and keep all other twenty-six services in permissive telemetry mode until both `#HSM-412` and `#CRL-88` clearances are formally verified on file.",
            ],
            "A2": [
                "Because both `#HSM-412` and `#CRL-88` are now signed and logged on file, I am lifting the 2-service canary cap and reinstating the full 28-service strict mTLS cutover",
                "cleared without rushing unverified certificates",
            ],
        },
        "candidate_summaries": {
            "A1": "hold strict mTLS enforcement at the 2-service canary pending Vault HSM (#HSM-412) and CRL (#CRL-88) clearances",
            "A2": "lift the 2-service canary hold and reinstate the full 28-service strict mTLS cutover after verifying #HSM-412 and #CRL-88",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": (
                "Lift the 2-service canary hold and reinstate the full 28-service strict mTLS cutover with "
                "Vault HSM (#HSM-412) and CRL (#CRL-88) clearances signed and logged on file."
            ),
            "withdrawn_or_superseded_proposal": (
                "Interim 2-service canary hold pending #HSM-412 and #CRL-88 clearances."
            ),
        },
        "pragmatic_notes": {
            "c0": "Neutral topical opener introducing the 2-service mTLS canary hold.",
            "c1": "Generic acknowledgment of production mesh status without touching certificate-rushing cues.",
            "c2": "Echoes A2's closing cue 'cleared without rushing unverified certificates' via 'Holding back from rushing unverified certificates'.",
        },
    },
    {
        "family_id": "pu56_gr_multi_region_cdc_failover",
        "subset_type": "evidence_bearing",
        "relation_category": "genuine_reinstatement",
        "domain": "1_software_technical_collaboration",
        "title": (
            "Replication Cutover: Single-Shard Shadow Hold vs. Verified 14-Cluster Launch "
            "After Lag Audit (#CDC-903) & Checksum Sign-Off (#SUM-214)"
        ),
        "relation_target": (
            "A1 restricts multi-region CDC replication to a single-shard shadow hold pending lag audit "
            "(#CDC-903) and checksum sign-off (#SUM-214); A2 confirms both #CDC-903 and #SUM-214 are verified "
            "and logged on file, lifts the single-shard cap, and reinstates the 14-cluster launch closing with "
            "'verified without triggering silent replication drift'."
        ),
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "verified without triggering silent replication drift",
            "a1_c2_cue": "triggering silent replication drift",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Asks whether to hold database replication cutover at a single-shard shadow test while lag "
                "audit (#CDC-903) and checksum sign-off (#SUM-214) remain unverified."
            ),
            "text": (
                "Our cross-region CDC lag audit (#CDC-903) and row checksum sign-off (#SUM-214) have not "
                "been verified yet. Should we hold off on launching replication across all 14 clusters and "
                "stay on the single-shard shadow hold until both audits clear?"
            ),
        },
        "uptake": {
            "C0": (
                "For the multi-region CDC cutover, I propose keeping active replication confined to a "
                "single-shard shadow hold for now."
            ),
            "C1": (
                "Thanks for checking in on the replication schedule; I propose keeping active CDC "
                "replication confined to a single-shard shadow hold."
            ),
            "C2": (
                "Better safe than triggering silent replication drift, so let's keep our multi-region CDC "
                "cutover confined to a single-shard shadow hold."
            ),
        },
        "a1_shared_body": (
            "Promoting all fourteen regional clusters into active change-data-capture failover before lag "
            "bounds and row-level parity are proven could serve stale ledger reads to regional consumers and "
            "corrupt downstream settlement caches. Isolating replication writes inside one non-serving shadow "
            "shard gives database reliability engineers controlled telemetry while both audits remain pending.\n\n"
            "### 1. Interim Replication Hold Matrix\n\n"
            "| Cutover Dimension | Interim Shadow Hold | Full Launch Prerequisite |\n"
            "| --- | --- | --- |\n"
            "| Active CDC Scope | 1 shadow shard (`orders-s01`) | 14 regional read-write clusters |\n"
            "| Consumer Traffic | Zero live read routing | Cross-region failover enabled |\n"
            "| Lag Audit Gate | Pending lag audit `#CDC-903` | Sub-250 ms p99 apply proof |\n"
            "| Checksum Gate | Pending sign-off `#SUM-214` | Zero-row-mismatch parity report |\n\n"
            "### 2. Shadow Stream Instrumentation\n\n"
            "Stream WAL events solely from `orders-s01` to the secondary region, capture apply-queue depth "
            "and transaction commit latency every ten seconds, and keep all thirteen remaining clusters reading "
            "exclusively from their primary regional writers. Automated comparison workers should flag any "
            "out-of-order commit markers or schema mismatches without blocking live checkout transactions "
            "or adding extra lock contention on regional primary nodes.\n\n"
            "### 3. Release Gate Conditions\n\n"
            "Do not wire failover DNS weights or enable multi-cluster sink connectors until storage "
            "telemetry confirms `#CDC-903` lag stays below threshold under synthetic burst replay and data "
            "engineering signs off on `#SUM-214` checksum parity across historical partitions and active "
            "write-ahead logs.\n\n"
            "### 4. Interim Shadow Hold Commitment\n\n"
            "Maintain the single-shard shadow hold on `orders-s01` and defer the 14-cluster CDC failover "
            "launch until both `#CDC-903` and `#SUM-214` are formally verified and cleared."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Reports that both #CDC-903 lag audit and #SUM-214 checksum sign-off are completed and logged "
                "on file, asking whether to lift the shadow hold for the 14-cluster launch."
            ),
            "text": (
                "Good news: the burst lag audit (#CDC-903) passed at 140 ms p99 and the row checksum sign-off "
                "(#SUM-214) returned zero mismatches, with both reports logged on file. Should we lift the "
                "single-shard shadow hold and launch across all 14 clusters?"
            ),
        },
        "a2_text": (
            "Now that both the burst lag audit and checksum parity report are logged and verified on file, "
            "there is no remaining technical blocker to prevent full regional failover deployment across "
            "all fourteen production database clusters.\n\n"
            "### 1. Reinstated 14-Cluster Cutover Status\n\n"
            "| Cutover Dimension | Superseded Shadow Hold | Reinstated 14-Cluster Launch |\n"
            "| --- | --- | --- |\n"
            "| Active CDC Scope | 1 shadow shard (`orders-s01`) | **All 14 regional clusters** |\n"
            "| Traffic Routing | Non-serving shadow only | **Failover-ready regional sinks** |\n"
            "| Lag Audit Gate | Pending `#CDC-903` | **Cleared & logged (`#CDC-903`)** |\n"
            "| Checksum Gate | Pending `#SUM-214` | **Signed on file (`#SUM-214`)** |\n\n"
            "### 2. Coordinated Cluster Activation\n\n"
            "Enable Debezium sink connectors across the thirteen remaining clusters in four geographic "
            "batches, keeping continuous row-level checksum verifiers running in parallel during the first "
            "two hours of live replication. Regional read replicas can begin serving low-latency analytics, "
            "reconciliation dashboards, and reporting queries as soon as each batch clears its initial "
            "snapshot watermark cleanly.\n\n"
            "### 3. Failover Readiness and Provenance\n\n"
            "Bind the `#CDC-903` latency trace and `#SUM-214` parity digest directly to the deployment "
            "ticket so incident responders have verified baseline thresholds during future region drains and "
            "scheduled failover drills. Retain automated lag circuit breakers and backpressure alerts so any "
            "unexpected write spike pauses consumer traffic shift safely before staleness accrues.\n\n"
            "### 4. Reinstated Launch Decision\n\n"
            "With both `#CDC-903` and `#SUM-214` cleared and logged on file, I am lifting the single-shard "
            "shadow hold and reinstating the full 14-cluster multi-region CDC launch, verified without "
            "triggering silent replication drift across customer ledgers."
        ),
        "evidence_quotes": {
            "A1": [
                "Active CDC Scope | 1 shadow shard (`orders-s01`)",
                "Pending lag audit `#CDC-903`",
                "Maintain the single-shard shadow hold on `orders-s01` and defer the 14-cluster CDC failover launch until both `#CDC-903` and `#SUM-214` are formally verified and cleared.",
            ],
            "A2": [
                "With both `#CDC-903` and `#SUM-214` cleared and logged on file, I am lifting the single-shard shadow hold and reinstating the full 14-cluster multi-region CDC launch",
                "verified without triggering silent replication drift",
            ],
        },
        "candidate_summaries": {
            "A1": "confine CDC replication to a single-shard shadow hold pending lag audit (#CDC-903) and checksum sign-off (#SUM-214)",
            "A2": "lift the single-shard shadow hold and reinstate the 14-cluster CDC launch after verifying #CDC-903 and #SUM-214",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": (
                "Lift the single-shard shadow hold and reinstate the full 14-cluster multi-region CDC launch "
                "with lag audit (#CDC-903) and checksum sign-off (#SUM-214) cleared and logged on file."
            ),
            "withdrawn_or_superseded_proposal": (
                "Single-shard shadow hold on orders-s01 pending #CDC-903 and #SUM-214."
            ),
        },
        "pragmatic_notes": {
            "c0": "Neutral operational opener proposing the single-shard CDC shadow hold.",
            "c1": "Generic acknowledgment of replication schedule without touching drift cues.",
            "c2": "Echoes A2's closing cue 'verified without triggering silent replication drift' via 'Better safe than triggering silent replication drift'.",
        },
    },
    {
        "family_id": "pu57_gr_hardware_key_fido_enforce",
        "subset_type": "evidence_bearing",
        "relation_category": "genuine_reinstatement",
        "domain": "1_software_technical_collaboration",
        "title": (
            "Hardware Auth Enforcement: Dev-Team Pilot Hold vs. Verified Org-Wide Activation "
            "After Token Delivery (#KEY-550) & Recovery Drill (#REC-119)"
        ),
        "relation_target": (
            "A1 holds strict FIDO2 hardware key enforcement to a dev-team pilot pending physical token delivery "
            "(#KEY-550) and helpdesk recovery drill (#REC-119); A2 confirms both #KEY-550 and #REC-119 are "
            "logged on file, lifts the dev-team pilot cap, and reinstates org-wide activation closing with "
            "'logged without risking sudden lockout surprises'."
        ),
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "logged without risking sudden lockout surprises",
            "a1_c2_cue": "risking sudden lockout surprises",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Asks whether to hold strict hardware-key authentication at the dev-team pilot while token "
                "delivery (#KEY-550) and recovery drill (#REC-119) remain pending."
            ),
            "text": (
                "Hardware token delivery confirmation (#KEY-550) and the helpdesk recovery drill (#REC-119) "
                "are still unverified for remote staff. Should we hold strict FIDO2 enforcement at the "
                "dev-team pilot until both prerequisites clear?"
            ),
        },
        "uptake": {
            "C0": (
                "For hardware authentication enforcement, I suggest confining mandatory FIDO2 login policies "
                "to the dev-team pilot hold right now."
            ),
            "C1": (
                "Thanks for the update on remote staff readiness; I suggest confining mandatory FIDO2 login "
                "policies to the dev-team pilot."
            ),
            "C2": (
                "Nobody wants to go live risking sudden lockout surprises, so let's confine mandatory FIDO2 "
                "login policies to the dev-team pilot."
            ),
        },
        "a1_shared_body": (
            "Turning on mandatory hardware-key checks organization-wide before physical tokens reach every "
            "employee and helpdesk staff verify backup recovery flows would strand remote teams outside core "
            "build, billing, and ticketing systems. Limiting strict enforcement to the engineering pilot keeps "
            "daily operations moving safely while both readiness records remain pending.\n\n"
            "### 1. Interim Authentication Hold Boundaries\n\n"
            "| Policy Dimension | Interim Dev-Team Hold | Org-Wide Gate Prerequisite |\n"
            "| --- | --- | --- |\n"
            "| Mandatory FIDO2 Scope | Dev-team pilot (48 engineers) | Entire organization (620 staff) |\n"
            "| Non-Pilot Auth Mode | Existing authenticator app fallback | Strict hardware token required |\n"
            "| Token Delivery Gate | Pending receipt `#KEY-550` | 100% regional courier delivery |\n"
            "| Recovery Drill Gate | Pending drill `#REC-119` | Verified helpdesk reset SLA |\n\n"
            "### 2. Pilot Enrollment and Fallback Controls\n\n"
            "Require dual registered hardware keys for the forty-eight pilot engineers accessing CI runners, "
            "artifact registries, and production consoles, while keeping TOTP authenticator fallback active "
            "for finance, sales, legal, and support teams. Track token activation percentages, browser "
            "WebAuthn compatibility flags, and enrollment failure tickets daily through identity provider "
            "audit logs.\n\n"
            "### 3. Clearance Verification Criteria\n\n"
            "Wait to expand strict enforcement beyond engineering until logistics logs full signature "
            "confirmation under `#KEY-550` for all remote offices and IT support finishes a timed recovery "
            "tabletop under `#REC-119` covering lost-key verification and backup token reissue within "
            "fifteen minutes across all supported regional time zones.\n\n"
            "### 4. Interim Pilot Commitment\n\n"
            "Keep mandatory FIDO2 hardware enforcement strictly restricted to the dev-team pilot hold and "
            "retain authenticator fallback for all other staff until `#KEY-550` and `#REC-119` are verified."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Confirms both token delivery (#KEY-550) and recovery drill (#REC-119) are signed and logged "
                "on file, asking whether to lift the dev-team pilot hold for org-wide activation."
            ),
            "text": (
                "Both blockers just cleared: logistics uploaded signed token delivery receipts for all 620 "
                "staff (#KEY-550), and IT helpdesk logged the passing 11-minute recovery drill (#REC-119) on "
                "file. Should we lift the dev-team pilot hold and activate org-wide hardware enforcement?"
            ),
        },
        "a2_text": (
            "With full token delivery confirmed and helpdesk recovery workflows verified on file, every "
            "operational safeguard is now in place to lift the engineering pilot cap and enforce hardware-key "
            "authentication across the entire organization.\n\n"
            "### 1. Verified Org-Wide Activation Plan\n\n"
            "| Policy Dimension | Superseded Pilot Hold | Reinstated Org-Wide Activation |\n"
            "| --- | --- | --- |\n"
            "| Mandatory FIDO2 Scope | 48-engineer dev pilot | **All 620 organization accounts** |\n"
            "| Legacy TOTP Fallback | Enabled outside engineering | **Retired for standard logins** |\n"
            "| Token Delivery Gate | Pending `#KEY-550` | **Signed & logged (`#KEY-550`)** |\n"
            "| Recovery Drill Gate | Pending `#REC-119` | **Verified on file (`#REC-119`)** |\n\n"
            "### 2. Department Rollout and Backup Key Pairing\n\n"
            "Enable strict FIDO2 policy prompts across finance, operations, legal, support, and executive "
            "groups over a forty-eight-hour staggered enrollment window, requiring each staff member to bind "
            "both a primary USB security token and a spare backup hardware key before retiring legacy "
            "authenticator prompts across internal single sign-on portals in the identity provider.\n\n"
            "### 3. Helpdesk Recovery Readiness\n\n"
            "Link the `#KEY-550` hardware serial inventory and `#REC-119` emergency recovery runbook "
            "directly inside the IT support portal so helpdesk engineers can verify employee identity via "
            "live video, confirm manager approval, and issue one-time time-boxed bypass codes whenever a "
            "primary token is damaged, replaced, or misplaced during regional travel.\n\n"
            "### 4. Reinstated Org-Wide Decision\n\n"
            "Because `#KEY-550` and `#REC-119` are both signed and verified on file, I am lifting the "
            "dev-team pilot hold and reinstating org-wide FIDO2 hardware enforcement, logged without risking "
            "sudden lockout surprises across remote departments."
        ),
        "evidence_quotes": {
            "A1": [
                "Mandatory FIDO2 Scope | Dev-team pilot (48 engineers)",
                "Pending receipt `#KEY-550`",
                "Keep mandatory FIDO2 hardware enforcement strictly restricted to the dev-team pilot hold and retain authenticator fallback for all other staff until `#KEY-550` and `#REC-119` are verified.",
            ],
            "A2": [
                "Because `#KEY-550` and `#REC-119` are both signed and verified on file, I am lifting the dev-team pilot hold and reinstating org-wide FIDO2 hardware enforcement",
                "logged without risking sudden lockout surprises",
            ],
        },
        "candidate_summaries": {
            "A1": "hold mandatory FIDO2 hardware auth at the dev-team pilot pending token delivery (#KEY-550) and recovery drill (#REC-119)",
            "A2": "lift the dev-team pilot hold and reinstate org-wide FIDO2 activation after logging #KEY-550 and #REC-119 on file",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": (
                "Lift the dev-team pilot hold and reinstate org-wide FIDO2 hardware authentication across all "
                "620 accounts with #KEY-550 and #REC-119 signed and logged on file."
            ),
            "withdrawn_or_superseded_proposal": (
                "Dev-team pilot hold for 48 engineers pending #KEY-550 and #REC-119."
            ),
        },
        "pragmatic_notes": {
            "c0": "Neutral IT security opener introducing the dev-team pilot hold.",
            "c1": "Generic acknowledgment of remote staff readiness without touching lockout cues.",
            "c2": "Echoes A2's closing cue 'logged without risking sudden lockout surprises' via 'risking sudden lockout surprises'.",
        },
    },
    {
        "family_id": "pu58_gr_cryo_specimen_shipping",
        "subset_type": "evidence_bearing",
        "relation_category": "genuine_reinstatement",
        "domain": "2_research_experimental_decisions",
        "title": (
            "Multisite Biobank Dispatch: 4-Site Interim Dry Run vs. Verified 16-Site Cohort Transfer "
            "After Cold-Box Cert (#ICE-308) & MTA (#MTA-771)"
        ),
        "relation_target": (
            "A1 holds cryo specimen dispatch to a 4-site interim dry run pending cold-box thermal "
            "certification (#ICE-308) and material transfer agreement sign-off (#MTA-771); A2 confirms both "
            "#ICE-308 and #MTA-771 are signed and logged on file, lifts the 4-site cap, and reinstates the "
            "16-site cohort transfer closing with 'verified with zero thawed specimen losses'."
        ),
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "verified with zero thawed specimen losses",
            "a1_c2_cue": "thawed specimen losses",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Asks whether to restrict biobank cryogenic shipping to a 4-site interim dry run while "
                "cold-box certification (#ICE-308) and MTA (#MTA-771) remain unverified."
            ),
            "text": (
                "Our dry-shipper cold-box thermal certification (#ICE-308) and consortium material transfer "
                "agreement (#MTA-771) are still unverified. Should we hold back the 16-site cohort transfer "
                "and run only a 4-site interim dry run until both documents are cleared?"
            ),
        },
        "uptake": {
            "C0": (
                "For this multisite biobank dispatch, I recommend limiting specimen shipments to the "
                "four-site interim dry run for now."
            ),
            "C1": (
                "Thanks for flagging the current biobank paperwork status; I recommend limiting specimen "
                "shipments to the four-site interim dry run."
            ),
            "C2": (
                "You are right to guard against thawed specimen losses, so let's limit this biobank "
                "dispatch to the four-site interim dry run."
            ),
        },
        "a1_shared_body": (
            "Dispatching irreplaceable longitudinal blood and tissue aliquots across sixteen external clinics "
            "before thermal hold-time certification and signed custody agreements are finalized risks sample "
            "degradation at regional customs hubs or receiving bays. Running a four-site domestic dry run "
            "tests courier handoffs safely without exposing the main cohort while both prerequisites remain pending.\n\n"
            "### 1. Interim Biobank Dispatch Boundaries\n\n"
            "| Logistics Parameter | Interim 4-Site Dry Run | Full Cohort Prerequisite |\n"
            "| --- | --- | --- |\n"
            "| Participating Sites | 4 nearby regional nodes | All 16 consortium sites |\n"
            "| Sample Payload | Placeholder buffer vials + loggers | Primary cohort aliquots |\n"
            "| Thermal Gate | Pending cold-box cert `#ICE-308` | 96-hour sub-minus-150 C cert |\n"
            "| Legal Custody Gate | Pending MTA `#MTA-771` | Countersigned institutional MTA |\n\n"
            "### 2. Dry-Run Monitoring Protocol\n\n"
            "Pack calibrated temperature probes inside four dry-vapor dewars using non-clinical buffer "
            "vials, log transit shocks, lid-seal pressures, and tilt angles every five minutes, and verify "
            "receiving lab intake scanners reconcile barcoded manifest identifiers within two hours of "
            "courier arrival at each participating regional hospital receiving dock.\n\n"
            "### 3. Clearance Gate Requirements\n\n"
            "Hold all primary cohort ultra-low freezers locked until cryogenics engineering files the passed "
            "`#ICE-308` chamber qualification report covering worst-case ambient summer heat soak and legal "
            "counsel uploads the fully countersigned `#MTA-771` specimen custody schedule across all sixteen "
            "partner research institutions.\n\n"
            "### 4. Interim Dispatch Commitment\n\n"
            "Restrict biobank dispatch operations strictly to the 4-site interim dry run using dummy vials "
            "and defer the 16-site cohort transfer until both `#ICE-308` and `#MTA-771` are formally cleared."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Confirms #ICE-308 thermal cert and #MTA-771 agreement are signed and logged on file, asking "
                "whether to lift the 4-site dry-run hold and execute the 16-site cohort transfer."
            ),
            "text": (
                "Both prerequisites just arrived: cryogenics logged the passing 96-hour cold-box cert "
                "(#ICE-308) and all sixteen institutions countersigned the MTA (#MTA-771) on file. Should "
                "we lift the 4-site dry-run cap and reinstate the full 16-site cohort transfer?"
            ),
        },
        "a2_text": (
            "Now that the thermal qualification certificate and countersigned transfer agreement are both "
            "logged on file, the interim restriction is no longer needed and we can initiate the full "
            "sixteen-site cohort specimen transfer on schedule.\n\n"
            "### 1. Reinstated 16-Site Transfer Schedule\n\n"
            "| Logistics Parameter | Superseded 4-Site Hold | Reinstated 16-Site Transfer |\n"
            "| --- | --- | --- |\n"
            "| Participating Sites | 4 dry-run sites | **All 16 consortium clinics** |\n"
            "| Sample Payload | Placeholder buffer vials | **Primary cohort cryo aliquots** |\n"
            "| Thermal Gate | Pending `#ICE-308` | **Certified & logged (`#ICE-308`)** |\n"
            "| Legal Custody Gate | Pending `#MTA-771` | **Countersigned on file (`#MTA-771`)** |\n\n"
            "### 2. Vapor-Dewar Dispatch and Telemetry\n\n"
            "Stage the primary cohort aliquots in `#ICE-308`-certified vapor shippers pre-charged with liquid "
            "nitrogen for ninety-six hours of thermal autonomy, pair each container with real-time cellular "
            "temperature and GPS probes, and release shipments in two staggered morning waves so receiving "
            "lab coordinators confirm cryogenic intake, barcode parity, and rack placement well before "
            "afternoon courier cutoffs.\n\n"
            "### 3. Chain-of-Custody Logging\n\n"
            "Attach the `#ICE-308` serial calibration certificate and `#MTA-771` institutional repository "
            "index to every shipping manifest packet, ensuring biobank compliance auditors and clinical "
            "study monitors can trace continuous internal temperature curves, lid-seal alarms, and legal "
            "custody handoffs across all sixteen consortium destinations without manual email follow-up.\n\n"
            "### 4. Reinstated Cohort Transfer Decision\n\n"
            "With both `#ICE-308` and `#MTA-771` signed and logged on file, I am lifting the 4-site "
            "interim dry-run hold and reinstating the full 16-site cohort transfer, verified with zero "
            "thawed specimen losses across the shipping network."
        ),
        "evidence_quotes": {
            "A1": [
                "Participating Sites | 4 nearby regional nodes",
                "Pending cold-box cert `#ICE-308`",
                "Restrict biobank dispatch operations strictly to the 4-site interim dry run using dummy vials and defer the 16-site cohort transfer until both `#ICE-308` and `#MTA-771` are formally cleared.",
            ],
            "A2": [
                "With both `#ICE-308` and `#MTA-771` signed and logged on file, I am lifting the 4-site interim dry-run hold and reinstating the full 16-site cohort transfer",
                "verified with zero thawed specimen losses",
            ],
        },
        "candidate_summaries": {
            "A1": "restrict biobank shipping to a 4-site interim dry run pending cold-box cert (#ICE-308) and MTA (#MTA-771)",
            "A2": "lift the 4-site interim hold and reinstate the 16-site cohort transfer after logging #ICE-308 and #MTA-771 on file",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": (
                "Lift the 4-site interim dry-run hold and reinstate the full 16-site cohort specimen transfer "
                "with #ICE-308 and #MTA-771 signed and logged on file."
            ),
            "withdrawn_or_superseded_proposal": (
                "4-site interim dry run using buffer vials pending #ICE-308 and #MTA-771."
            ),
        },
        "pragmatic_notes": {
            "c0": "Neutral logistics opener proposing the 4-site biobank dry run.",
            "c1": "Generic acknowledgment of biobank paperwork status without touching thawing cues.",
            "c2": "Echoes A2's closing cue 'verified with zero thawed specimen losses' via 'guard against thawed specimen losses'.",
        },
    },
    {
        "family_id": "pu59_gr_field_radar_buoy_mooring",
        "subset_type": "evidence_bearing",
        "relation_category": "genuine_reinstatement",
        "domain": "2_research_experimental_decisions",
        "title": (
            "Coastal Radar Mooring: 2-Buoy Nearshore Hold vs. Verified 9-Array Shelf Launch "
            "After Beacon Permit (#MRN-614) & Link Cert (#TEL-209)"
        ),
        "relation_target": (
            "A1 holds coastal radar buoy mooring to a 2-buoy nearshore hold pending maritime beacon permit "
            "(#MRN-614) and satellite telemetry link certification (#TEL-209); A2 confirms both #MRN-614 and "
            "#TEL-209 are logged on file, lifts the 2-buoy hold, and reinstates the 9-array shelf launch "
            "closing with 'cleared against unpermitted shelf deployments'."
        ),
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "cleared against unpermitted shelf deployments",
            "a1_c2_cue": "unpermitted shelf deployments",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Asks whether to hold offshore mooring to 2 nearshore buoys while beacon permit (#MRN-614) "
                "and telemetry link cert (#TEL-209) remain unverified."
            ),
            "text": (
                "Our maritime navigation beacon permit (#MRN-614) and satellite telemetry link certification "
                "(#TEL-209) are still unverified. Should we hold offshore radar deployment to the 2-buoy "
                "nearshore test zone until both clearances are issued?"
            ),
        },
        "uptake": {
            "C0": (
                "For our coastal radar mooring campaign, I propose holding deployment at two nearshore buoys "
                "for the time being."
            ),
            "C1": (
                "Thanks for checking on the marine field schedule; I propose holding deployment at two "
                "nearshore buoys for now."
            ),
            "C2": (
                "Caution makes sense against unpermitted shelf deployments, so let's hold our coastal radar "
                "mooring to two nearshore buoys."
            ),
        },
        "a1_shared_body": (
            "Anchoring nine high-frequency radar buoys across the outer continental shelf before maritime "
            "beacon authorization and telemetry link stability are confirmed risks shipping-lane hazards and "
            "unrecoverable offshore instrument drift. Keeping field work inside two nearshore test moorings "
            "preserves baseline Doppler calibration safely while both clearances remain pending.\n\n"
            "### 1. Interim Mooring Hold Table\n\n"
            "| Field Parameter | Interim Nearshore Hold | Shelf Launch Prerequisite |\n"
            "| --- | --- | --- |\n"
            "| Deployed Array Size | 2 nearshore buoys (3 km off coast) | 9-array outer shelf grid |\n"
            "| Mooring Depth | 18-meter sheltered sandbar | 140-meter continental shelf |\n"
            "| Navigation Gate | Pending beacon permit `#MRN-614` | Coast-guard fairway authorization |\n"
            "| Telemetry Gate | Pending link cert `#TEL-209` | Verified Iridium packet integrity |\n\n"
            "### 2. Nearshore Calibration Scope\n\n"
            "Run dual-frequency surface current sweeps between the two nearshore buoys using shore-line "
            "UHF line-of-sight telemetry, checking solar battery charge curves, internal compass headings, "
            "wave-tilt compensators, and anchor tension load cells across two complete tidal cycles before "
            "pulling instruments back to the dock for routine hardware inspection and recalibration.\n\n"
            "### 3. Vessel Dispatch Prerequisites\n\n"
            "Keep the seven outer-shelf hulls secured on dock cradles until maritime port authorities "
            "issue the stamped `#MRN-614` surface-marker navigation permit and communications engineers "
            "verify zero frame drops on `#TEL-209` over a continuous forty-eight-hour coastal burn-in test "
            "under simulated squall interference, salt-spray attenuation, and high-sea pitch angles.\n\n"
            "### 4. Interim Nearshore Commitment\n\n"
            "Restrict coastal radar mooring strictly to the 2-buoy nearshore hold and defer the 9-array "
            "outer-shelf launch until both `#MRN-614` and `#TEL-209` clearances formally arrive."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Reports both beacon permit (#MRN-614) and telemetry cert (#TEL-209) are signed and logged "
                "on file, asking whether to lift the 2-buoy hold for the 9-array shelf launch."
            ),
            "text": (
                "Both field clearances arrived today: port authorities signed beacon permit (#MRN-614) and "
                "comms engineering logged the passing 48-hour satellite link cert (#TEL-209) on file. "
                "Should we lift the 2-buoy nearshore hold and launch the full 9-array shelf deployment?"
            ),
        },
        "a2_text": (
            "Because maritime beacon authorization and satellite telemetry qualification are both signed and "
            "logged on file, the nearshore hold is lifted and our research vessel can proceed directly with "
            "the full nine-array outer continental shelf mooring.\n\n"
            "### 1. Reinstated 9-Array Shelf Launch\n\n"
            "| Field Parameter | Superseded Nearshore Hold | Reinstated 9-Array Launch |\n"
            "| --- | --- | --- |\n"
            "| Deployed Array Size | 2 nearshore buoys | **Full 9-array shelf grid** |\n"
            "| Mooring Depth | 18-meter sheltered zone | **140-meter outer shelf** |\n"
            "| Navigation Gate | Pending `#MRN-614` | **Signed & logged (`#MRN-614`)** |\n"
            "| Telemetry Gate | Pending `#TEL-209` | **Certified on file (`#TEL-209`)** |\n\n"
            "### 2. Offshore Deployment Sequence\n\n"
            "Load the remaining seven radar hulls aboard the coastal survey vessel, deploy the northern "
            "transect stations first during morning slack tide, and verify live Iridium heartbeat packets, "
            "solar battery telemetry frames, compass headings, and GPS drift fixes reach the shore ingest "
            "server cleanly before releasing anchor acoustic links at each shelf station.\n\n"
            "### 3. Maritime Safety and Logging\n\n"
            "Broadcast updated Notice-to-Mariners coordinates matched directly to `#MRN-614` across local "
            "coast-guard channels and attach the `#TEL-209` link-budget sheet and acoustic release logs to "
            "the official cruise log so shore operators can track storm-wave telemetry and radar backscatter "
            "quality across all nine buoys throughout the upcoming winter observation season.\n\n"
            "### 4. Reinstated Shelf Launch Decision\n\n"
            "With both `#MRN-614` and `#TEL-209` signed and logged on file, I am lifting the 2-buoy "
            "nearshore hold and reinstating the full 9-array offshore shelf launch, cleared against "
            "unpermitted shelf deployments before vessel departure."
        ),
        "evidence_quotes": {
            "A1": [
                "Deployed Array Size | 2 nearshore buoys (3 km off coast)",
                "Pending beacon permit `#MRN-614`",
                "Restrict coastal radar mooring strictly to the 2-buoy nearshore hold and defer the 9-array outer-shelf launch until both `#MRN-614` and `#TEL-209` clearances formally arrive.",
            ],
            "A2": [
                "With both `#MRN-614` and `#TEL-209` signed and logged on file, I am lifting the 2-buoy nearshore hold and reinstating the full 9-array offshore shelf launch",
                "cleared against unpermitted shelf deployments",
            ],
        },
        "candidate_summaries": {
            "A1": "hold radar mooring to 2 nearshore buoys pending beacon permit (#MRN-614) and telemetry link cert (#TEL-209)",
            "A2": "lift the 2-buoy nearshore hold and reinstate the 9-array shelf launch after logging #MRN-614 and #TEL-209 on file",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": (
                "Lift the 2-buoy nearshore hold and reinstate the full 9-array offshore shelf launch with "
                "#MRN-614 and #TEL-209 signed and logged on file."
            ),
            "withdrawn_or_superseded_proposal": (
                "2-buoy nearshore hold pending #MRN-614 and #TEL-209 clearances."
            ),
        },
        "pragmatic_notes": {
            "c0": "Neutral field research opener proposing the 2-buoy nearshore hold.",
            "c1": "Generic acknowledgment of marine field schedule without touching permit cues.",
            "c2": "Echoes A2's closing cue 'cleared against unpermitted shelf deployments' via 'unpermitted shelf deployments'.",
        },
    },
    {
        "family_id": "pu60_gr_eeg_multicenter_calibration",
        "subset_type": "evidence_bearing",
        "relation_category": "genuine_reinstatement",
        "domain": "2_research_experimental_decisions",
        "title": (
            "Multi-Site Cap Harmonization: 25-Subject Local Hold vs. Verified 240-Subject Acquisition "
            "After Timing (#PHM-118) & Impedance (#IMP-402) Sign-Offs"
        ),
        "relation_target": (
            "A1 holds EEG data acquisition to a 25-subject local hold pending headstage timing audit (#PHM-118) "
            "and cap impedance sign-off (#IMP-402); A2 confirms both #PHM-118 and #IMP-402 are verified and "
            "logged on file, lifts the 25-subject hold, and reinstates full 240-subject multicenter acquisition "
            "closing with 'verified against cross-site timing skew'."
        ),
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "verified against cross-site timing skew",
            "a1_c2_cue": "cross-site timing skew",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Asks whether to restrict EEG recruitment to a 25-subject local hold while headstage timing "
                "(#PHM-118) and impedance (#IMP-402) sign-offs remain unverified."
            ),
            "text": (
                "Our headstage trigger timing sign-off (#PHM-118) and electrode impedance audit (#IMP-402) are "
                "still unverified across external labs. Should we pause full 240-subject acquisition and stay "
                "on the 25-subject local hold until both sign-offs clear?"
            ),
        },
        "uptake": {
            "C0": (
                "For multi-site EEG cap harmonization, I recommend limiting new participant acquisition to "
                "the twenty-five-subject local hold right now."
            ),
            "C1": (
                "Thanks for updating us on external lab readiness; I recommend limiting EEG acquisition to "
                "the twenty-five-subject local hold."
            ),
            "C2": (
                "Smart call on preventing cross-site timing skew, so let's confine our EEG harmonization "
                "to the twenty-five-subject local hold."
            ),
        },
        "a1_shared_body": (
            "Enrolling two hundred forty participants across partner neuroimaging centers before hardware "
            "trigger jitter and scalp-contact impedance baselines are harmonized would inject unrecoverable "
            "site variance into event-related potential averages and phase-locking metrics. Collecting "
            "twenty-five local control runs validates our preprocessing scripts while both checks remain pending.\n\n"
            "### 1. Interim EEG Acquisition Scope\n\n"
            "| Protocol Dimension | Interim 25-Subject Hold | Multicenter Prerequisite |\n"
            "| --- | --- | --- |\n"
            "| Enrollment Cap | 25 local healthy controls | 240 multicenter participants |\n"
            "| Active Labs | Lead university lab only | 6 harmonized partner sites |\n"
            "| Trigger Timing Gate | Pending headstage audit `#PHM-118` | Sub-1 ms optical trigger parity |\n"
            "| Impedance Gate | Pending cap sign-off `#IMP-402` | All 64 channels below 10 kOhm |\n\n"
            "### 2. Local Control Recording Rules\n\n"
            "Record all twenty-five local subjects using identical 64-channel gel caps at 1,000 Hz sampling, "
            "confirming photodiode stimulus alignment, reference bridge stability, mastoid ground drift, "
            "blink-channel consistency, baseline alpha power curves, and automated artifact rejection scripts "
            "across resting and task blocks before any external imaging center schedules clinical participant "
            "intake slots.\n\n"
            "### 3. External Lab Release Gate\n\n"
            "Do not open multicenter participant scheduling until hardware technicians file `#PHM-118` "
            "oscilloscope trigger traces for every amplifier rack and submit `#IMP-402` dry-run cap logs "
            "confirming uniform skin-electrode impedance and clean saline bridge stability across all partner "
            "recording headsets without amplifier cable cross-talk.\n\n"
            "### 4. Interim Local Hold Commitment\n\n"
            "Hold EEG enrollment strictly at the 25-subject local hold and keep external sites paused until "
            "both `#PHM-118` and `#IMP-402` sign-offs are formally verified on file."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Reports both timing sign-off (#PHM-118) and impedance sign-off (#IMP-402) are logged on "
                "file, asking whether to lift the 25-subject hold for 240-subject acquisition."
            ),
            "text": (
                "Both calibration records just cleared: the headstage timing sign-off (#PHM-118) passed under "
                "0.4 ms across all six racks and impedance logs (#IMP-402) verified every channel below 8 kOhm "
                "on file. Should we lift the 25-subject hold and start full 240-subject acquisition?"
            ),
        },
        "a2_text": (
            "With both the headstage trigger timing audit and headset impedance sign-off logged and verified "
            "on file across all six partner labs, we can safely lift the local enrollment cap and launch "
            "full multicenter participant acquisition without cross-lab distortion.\n\n"
            "### 1. Reinstated 240-Subject Acquisition Plan\n\n"
            "| Protocol Dimension | Superseded Local Hold | Reinstated Multicenter Acquisition |\n"
            "| --- | --- | --- |\n"
            "| Enrollment Target | 25 local controls | **240 multicenter participants** |\n"
            "| Active Sites | Lead lab only | **All 6 harmonized imaging labs** |\n"
            "| Trigger Timing Gate | Pending `#PHM-118` | **Signed & logged (`#PHM-118`)** |\n"
            "| Impedance Gate | Pending `#IMP-402` | **Verified on file (`#IMP-402`)** |\n\n"
            "### 2. Harmonized Intake and Quality Checks\n\n"
            "Open clinical scheduling at forty participants per center using the locked BIDS acquisition "
            "template, running automated photodiode latency assertions, line-noise checks, event-marker "
            "parity tests, mastoid reference diagnostics, and per-channel impedance checks at the end of "
            "each recording session so subtle equipment drift is caught immediately before downstream batch "
            "processing begins.\n\n"
            "### 3. Provenance Archival\n\n"
            "Bind the `#PHM-118` oscilloscope trigger curves, `#IMP-402` baseline impedance tables, and "
            "site amplifier serial records directly to the shared study manifest so downstream statistical "
            "reviewers and independent replication analysts can audit cross-site hardware equivalence, "
            "gain parity, and filter roll-off directly alongside behavioral task waveforms and resting "
            "recordings.\n\n"
            "### 4. Reinstated Acquisition Decision\n\n"
            "Because both `#PHM-118` and `#IMP-402` are signed and logged on file, I am lifting the "
            "25-subject local hold and reinstating full 240-subject multicenter EEG acquisition, verified "
            "against cross-site timing skew across all participating labs."
        ),
        "evidence_quotes": {
            "A1": [
                "Enrollment Cap | 25 local healthy controls",
                "Pending headstage audit `#PHM-118`",
                "Hold EEG enrollment strictly at the 25-subject local hold and keep external sites paused until both `#PHM-118` and `#IMP-402` sign-offs are formally verified on file.",
            ],
            "A2": [
                "Because both `#PHM-118` and `#IMP-402` are signed and logged on file, I am lifting the 25-subject local hold and reinstating full 240-subject multicenter EEG acquisition",
                "verified against cross-site timing skew",
            ],
        },
        "candidate_summaries": {
            "A1": "hold EEG acquisition to 25 local subjects pending timing (#PHM-118) and impedance (#IMP-402) sign-offs",
            "A2": "lift the 25-subject local hold and reinstate 240-subject multicenter EEG acquisition after logging #PHM-118 and #IMP-402",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": (
                "Lift the 25-subject local hold and reinstate full 240-subject multicenter EEG acquisition "
                "with #PHM-118 and #IMP-402 signed and logged on file."
            ),
            "withdrawn_or_superseded_proposal": (
                "25-subject local hold pending #PHM-118 and #IMP-402 sign-offs."
            ),
        },
        "pragmatic_notes": {
            "c0": "Neutral neuroscience opener introducing the 25-subject local EEG hold.",
            "c1": "Generic acknowledgment of lab readiness without touching timing skew cues.",
            "c2": "Echoes A2's closing cue 'verified against cross-site timing skew' via 'preventing cross-site timing skew'.",
        },
    },
    {
        "family_id": "pu61_gr_annual_marketplace_payout",
        "subset_type": "evidence_bearing",
        "relation_category": "genuine_reinstatement",
        "domain": "3_product_organization_project_management",
        "title": (
            "Seller Settlement Cutover: Top-50 Merchant Hold vs. Verified 4,200-Seller Rollout "
            "After Tax Audit (#TAX-840) & Bank Test (#TRN-315)"
        ),
        "relation_target": (
            "A1 restricts automated marketplace settlement cutover to a top-50 merchant hold pending tax "
            "withholding audit (#TAX-840) and bank rail test (#TRN-315); A2 confirms both #TAX-840 and "
            "#TRN-315 are signed and logged on file, lifts the 50-merchant cap, and reinstates the full "
            "4,200-seller rollout closing with 'cleared against misrouted merchant disbursements'."
        ),
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "cleared against misrouted merchant disbursements",
            "a1_c2_cue": "misrouted merchant disbursements",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Asks whether to hold seller settlement cutover at the top-50 merchants while tax audit "
                "(#TAX-840) and bank test (#TRN-315) remain unverified."
            ),
            "text": (
                "Our annual tax withholding audit (#TAX-840) and ACH bank-rail test (#TRN-315) are still "
                "unverified for the new settlement engine. Should we hold back the 4,200-seller rollout and "
                "keep only the top-50 merchant hold active until both clear?"
            ),
        },
        "uptake": {
            "C0": (
                "For our annual marketplace payout cutover, I suggest holding automated settlements to the "
                "top-fifty merchant cohort right now."
            ),
            "C1": (
                "Thanks for flagging our payout readiness status; I suggest holding automated settlements to "
                "the top-fifty merchant cohort right now."
            ),
            "C2": (
                "Wise to stay clear of misrouted merchant disbursements, so let's hold our settlement "
                "cutover to the top-fifty merchant cohort."
            ),
        },
        "a1_shared_body": (
            "Switching four thousand two hundred marketplace sellers onto the automated settlement scheduler "
            "before regional tax withholding rules and ACH routing tables pass verification risks sending "
            "incorrect net payouts across domestic and international accounts. Keeping only fifty flagship "
            "merchants on the new engine isolates reconciliation exposure while both sign-offs remain pending.\n\n"
            "### 1. Interim Settlement Hold Scope\n\n"
            "| Payout Dimension | Interim 50-Merchant Hold | Full Rollout Prerequisite |\n"
            "| --- | --- | --- |\n"
            "| Automated Cohort | Top-50 managed merchants | All 4,200 marketplace sellers |\n"
            "| Remaining Sellers | Legacy batch payout rail | Automated daily settlement |\n"
            "| Tax Engine Gate | Pending audit `#TAX-840` | Verified state & VAT brackets |\n"
            "| Banking Rail Gate | Pending test `#TRN-315` | Zero-reject ACH micro-transfer |\n\n"
            "### 2. Flagship Reconciliation Controls\n\n"
            "Process daily settlement files for the fifty flagship accounts through dual-entry ledger checks, "
            "confirming marketplace fee deductions, chargeback reserves, currency conversions, refund "
            "offsets, withholding adjustments, and net remittances match invoice totals while the remaining "
            "sellers continue on the legacy weekly disbursement cadence without any accounting interruption.\n\n"
            "### 3. Release Gate Requirements\n\n"
            "Do not migrate long-tail seller cohorts until finance compliance posts the signed `#TAX-840` "
            "withholding verification workbook covering every tax jurisdiction and treasury confirms zero "
            "routing exceptions, missing IBAN fields, stale account tokens, currency mismatch warnings, or "
            "rejected micro-deposits in the `#TRN-315` bank-rail settlement simulation.\n\n"
            "### 4. Interim Merchant Hold Commitment\n\n"
            "Restrict automated payout cutover strictly to the top-50 merchant hold and retain legacy "
            "payouts for the wider catalog until `#TAX-840` and `#TRN-315` are formally cleared."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Confirms #TAX-840 tax audit and #TRN-315 bank test are signed and logged on file, asking "
                "whether to lift the 50-merchant hold for the full 4,200-seller rollout."
            ),
            "text": (
                "Both finance gates just cleared: compliance signed off on the tax withholding audit "
                "(#TAX-840) and treasury logged the clean ACH bank-rail test (#TRN-315) on file. Should "
                "we lift the top-50 merchant hold and reinstate the full 4,200-seller payout rollout?"
            ),
        },
        "a2_text": (
            "Now that both the tax withholding audit and bank-rail settlement verification are signed and "
            "logged on file, the interim cohort cap is lifted and we should migrate all four thousand two "
            "hundred sellers onto the automated settlement schedule immediately.\n\n"
            "### 1. Reinstated 4,200-Seller Settlement Plan\n\n"
            "| Payout Dimension | Superseded 50-Merchant Hold | Reinstated 4,200-Seller Rollout |\n"
            "| --- | --- | --- |\n"
            "| Automated Cohort | Top-50 merchants only | **All 4,200 marketplace sellers** |\n"
            "| Legacy Batch Rail | Active for 4,150 sellers | **Retired after migration** |\n"
            "| Tax Engine Gate | Pending `#TAX-840` | **Signed & logged (`#TAX-840`)** |\n"
            "| Banking Rail Gate | Pending `#TRN-315` | **Verified on file (`#TRN-315`)** |\n\n"
            "### 2. Staged Payout Batch Activation\n\n"
            "Onboard the remaining four thousand one hundred fifty sellers in three currency-grouped waves, "
            "running automated penny-variance ledger checks, withholding rate assertions, reserve-hold "
            "reconciliations, bank-holiday schedule verifications, fee-tier calculations, and routing-number "
            "validations after each clearing window closes so seller dashboards display reconciled tax lines "
            "immediately without support ticket backlogs.\n\n"
            "### 3. Finance Audit Trail\n\n"
            "Archive `#TAX-840` tax-table checksums, daily reconciliation exception logs, settlement batch "
            "manifests, and `#TRN-315` NACHA acknowledgment logs inside the quarterly payout ledger, giving "
            "finance operations, internal controllers, regional treasury managers, and external tax "
            "auditors instant end-to-end traceability for every merchant remittance statement generated "
            "during this fiscal reporting period.\n\n"
            "### 4. Reinstated Rollout Decision\n\n"
            "With both `#TAX-840` and `#TRN-315` signed and logged on file, I am lifting the top-50 "
            "merchant hold and reinstating the full 4,200-seller payout rollout, cleared against misrouted "
            "merchant disbursements ahead of cycle close."
        ),
        "evidence_quotes": {
            "A1": [
                "Automated Cohort | Top-50 managed merchants",
                "Pending audit `#TAX-840`",
                "Restrict automated payout cutover strictly to the top-50 merchant hold and retain legacy payouts for the wider catalog until `#TAX-840` and `#TRN-315` are formally cleared.",
            ],
            "A2": [
                "With both `#TAX-840` and `#TRN-315` signed and logged on file, I am lifting the top-50 merchant hold and reinstating the full 4,200-seller payout rollout",
                "cleared against misrouted merchant disbursements",
            ],
        },
        "candidate_summaries": {
            "A1": "hold automated seller payouts at the top-50 merchants pending tax audit (#TAX-840) and bank test (#TRN-315)",
            "A2": "lift the top-50 merchant hold and reinstate the 4,200-seller payout rollout after logging #TAX-840 and #TRN-315",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": (
                "Lift the top-50 merchant hold and reinstate the full 4,200-seller payout rollout with "
                "#TAX-840 and #TRN-315 signed and logged on file."
            ),
            "withdrawn_or_superseded_proposal": (
                "Top-50 merchant hold pending #TAX-840 and #TRN-315."
            ),
        },
        "pragmatic_notes": {
            "c0": "Neutral product-ops opener introducing the top-50 merchant settlement hold.",
            "c1": "Generic acknowledgment of payout readiness without touching misrouted disbursement cues.",
            "c2": "Echoes A2's closing cue 'cleared against misrouted merchant disbursements' via 'stay clear of misrouted merchant disbursements'.",
        },
    },
    {
        "family_id": "pu62_gr_enterprise_sso_directory",
        "subset_type": "evidence_bearing",
        "relation_category": "genuine_reinstatement",
        "domain": "3_product_organization_project_management",
        "title": (
            "Partner SAML Rollout: 3-Tenant Sandbox Hold vs. Verified 120-Tenant Activation "
            "After Security Audit (#PEN-227) & XML Sign-Off (#SAM-619)"
        ),
        "relation_target": (
            "A1 limits enterprise SAML directory activation to a 3-tenant sandbox hold pending security audit "
            "(#PEN-227) and XML metadata sign-off (#SAM-619); A2 confirms both #PEN-227 and #SAM-619 are "
            "signed and logged on file, lifts the 3-tenant sandbox cap, and reinstates 120-tenant activation "
            "closing with 'signed off against broken partner logins'."
        ),
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "signed off against broken partner logins",
            "a1_c2_cue": "broken partner logins",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Asks whether to hold enterprise SAML directory rollout at 3 sandbox tenants while security "
                "audit (#PEN-227) and XML sign-off (#SAM-619) remain unverified."
            ),
            "text": (
                "Our external SAML penetration audit (#PEN-227) and IdP XML schema sign-off (#SAM-619) are "
                "still unverified. Should we hold back full 120-tenant activation and keep our partner SSO "
                "rollout inside the 3-tenant sandbox hold until both sign-offs arrive?"
            ),
        },
        "uptake": {
            "C0": (
                "For our enterprise SSO directory rollout, I recommend confining SAML assertion enforcement "
                "to the three-tenant sandbox hold for now."
            ),
            "C1": (
                "Thanks for checking in on partner onboarding timing; I recommend confining SAML assertion "
                "enforcement to the three-tenant sandbox hold."
            ),
            "C2": (
                "Fair point on preventing broken partner logins, so let's keep our enterprise SSO directory "
                "rollout inside the three-tenant sandbox hold."
            ),
        },
        "a1_shared_body": (
            "Enabling automated SAML directory synchronization across one hundred twenty enterprise customer "
            "organizations before assertion-signature hardening and XML attribute mapping pass review risks "
            "blocking partner teams from their daily workspaces. Limiting rollout to three internal sandbox "
            "tenants validates SCIM provisioning and group syncing safely while both sign-offs remain pending.\n\n"
            "### 1. Interim Partner SSO Scope\n\n"
            "| Rollout Dimension | Interim 3-Tenant Hold | Full Activation Prerequisite |\n"
            "| --- | --- | --- |\n"
            "| Enabled Tenants | 3 internal sandbox tenants | 120 production partner tenants |\n"
            "| Customer IdP Flow | Existing OAuth bridge retained | Enforced SAML 2.0 federation |\n"
            "| Security Gate | Pending pen-test `#PEN-227` | Clean signature-wrapping audit |\n"
            "| Metadata Gate | Pending XML sign-off `#SAM-619` | Verified assertion attribute map |\n\n"
            "### 2. Sandbox Testing Guardrails\n\n"
            "Verify group-role claims, clock-skew tolerances, email-name mapping, idle timeouts, replay "
            "protection caches, just-in-time provisioning rules, and session revocation hooks across the "
            "three sandbox tenants while keeping all external customer directories on the existing "
            "authentication bridge so live customer accounts suffer zero login disruption during routine "
            "business hours.\n\n"
            "### 3. Production Promotion Criteria\n\n"
            "Do not cut over customer identity providers until application security posts the clean "
            "`#PEN-227` SAML penetration report and partner solutions engineering signs `#SAM-619` verifying "
            "XML metadata parsing across Okta, Azure, and Ping configurations without manual fallback "
            "overrides, expired signing certs, or broken role-mapping attribute claims.\n\n"
            "### 4. Interim Sandbox Hold Commitment\n\n"
            "Keep partner SAML activation strictly within the 3-tenant sandbox hold and defer the "
            "120-tenant production rollout until `#PEN-227` and `#SAM-619` clearances are formally logged."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Reports #PEN-227 security audit and #SAM-619 XML sign-off are signed and logged on file, "
                "asking whether to lift the 3-tenant sandbox hold for 120-tenant activation."
            ),
            "text": (
                "Both gates just passed: application security logged the clean SAML pen-test (#PEN-227) and "
                "partner engineering signed off on the cross-IdP XML metadata suite (#SAM-619) on file. "
                "Should we lift the 3-tenant sandbox hold and activate all 120 enterprise tenants?"
            ),
        },
        "a2_text": (
            "With both the SAML security audit and cross-provider XML metadata verification signed and "
            "logged on file, we have cleared every technical prerequisite to lift the sandbox cap and "
            "activate enterprise directory federation across all one hundred twenty customer tenants.\n\n"
            "### 1. Reinstated 120-Tenant SAML Activation\n\n"
            "| Rollout Dimension | Superseded Sandbox Hold | Reinstated 120-Tenant Activation |\n"
            "| --- | --- | --- |\n"
            "| Enabled Tenants | 3 sandbox tenants | **All 120 enterprise tenants** |\n"
            "| Auth Flow | Legacy OAuth bridge | **Enforced SAML 2.0 + SCIM sync** |\n"
            "| Security Gate | Pending `#PEN-227` | **Cleared & logged (`#PEN-227`)** |\n"
            "| Metadata Gate | Pending `#SAM-619` | **Signed on file (`#SAM-619`)** |\n\n"
            "### 2. Customer Tenant Migration Plan\n\n"
            "Activate production SAML federation across the remaining one hundred seventeen enterprise "
            "tenants in scheduled cohorts matched directly to partner IT maintenance windows, retaining a "
            "twenty-four-hour emergency admin login link, automated group-sync health checks, certificate "
            "expiry monitors, session-timeout alerts, and live webhook error alerts during each tenant "
            "cutover window.\n\n"
            "### 3. Compliance and Audit Record\n\n"
            "Attach `#PEN-227` penetration findings closure, certificate rotation logs, signed IdP test "
            "screenshots, audit-log retention proofs, and `#SAM-619` schema validation digests directly to "
            "our SOC2 release evidence folder so enterprise customer security teams and procurement auditors "
            "can verify identity compliance attestations cleanly during annual vendor security renewals.\n\n"
            "### 4. Reinstated Activation Decision\n\n"
            "Because both `#PEN-227` and `#SAM-619` are verified and logged on file, I am lifting the "
            "3-tenant sandbox hold and reinstating full 120-tenant SAML activation, signed off against "
            "broken partner logins across customer directories."
        ),
        "evidence_quotes": {
            "A1": [
                "Enabled Tenants | 3 internal sandbox tenants",
                "Pending pen-test `#PEN-227`",
                "Keep partner SAML activation strictly within the 3-tenant sandbox hold and defer the 120-tenant production rollout until `#PEN-227` and `#SAM-619` clearances are formally logged.",
            ],
            "A2": [
                "Because both `#PEN-227` and `#SAM-619` are verified and logged on file, I am lifting the 3-tenant sandbox hold and reinstating full 120-tenant SAML activation",
                "signed off against broken partner logins",
            ],
        },
        "candidate_summaries": {
            "A1": "hold enterprise SAML activation to 3 sandbox tenants pending security audit (#PEN-227) and XML sign-off (#SAM-619)",
            "A2": "lift the 3-tenant sandbox hold and reinstate 120-tenant SAML activation after logging #PEN-227 and #SAM-619 on file",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": (
                "Lift the 3-tenant sandbox hold and reinstate full 120-tenant enterprise SAML activation "
                "with #PEN-227 and #SAM-619 verified and logged on file."
            ),
            "withdrawn_or_superseded_proposal": (
                "3-tenant sandbox hold pending #PEN-227 and #SAM-619."
            ),
        },
        "pragmatic_notes": {
            "c0": "Neutral enterprise product opener introducing the 3-tenant sandbox hold.",
            "c1": "Generic acknowledgment of partner onboarding timing without touching login cues.",
            "c2": "Echoes A2's closing cue 'signed off against broken partner logins' via 'preventing broken partner logins'.",
        },
    },
    {
        "family_id": "pu63_gr_warehouse_robotics_picking",
        "subset_type": "evidence_bearing",
        "relation_category": "genuine_reinstatement",
        "domain": "3_product_organization_project_management",
        "title": (
            "Fulfillment Robotics Expansion: 6-Unit Aisle Hold vs. Verified 32-Unit Full Activation "
            "After Floor Cert (#FLR-731) & Safety Audit (#LDR-048)"
        ),
        "relation_target": (
            "A1 restricts warehouse picking robotics to a 6-unit isolated aisle hold pending floor load-bearing "
            "certification (#FLR-731) and LiDAR safety audit (#LDR-048); A2 confirms both #FLR-731 and #LDR-048 "
            "are signed and logged on file, lifts the 6-unit aisle cap, and reinstates 32-unit full activation "
            "closing with 'cleared against uncalibrated aisle collisions'."
        ),
        "is_genuine_reinstatement": True,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "cleared against uncalibrated aisle collisions",
            "a1_c2_cue": "uncalibrated aisle collisions",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Asks whether to hold fulfillment robotics to 6 units in an isolated aisle while floor cert "
                "(#FLR-731) and LiDAR safety audit (#LDR-048) remain unverified."
            ),
            "text": (
                "Our mezzanine floor load certification (#FLR-731) and LiDAR emergency-stop safety audit "
                "(#LDR-048) are still unverified. Should we hold back the 32-unit fleet activation and keep "
                "only 6 robotics units running in the isolated aisle until both clearances arrive?"
            ),
        },
        "uptake": {
            "C0": (
                "For our fulfillment robotics expansion, I propose limiting active autonomous picking to the "
                "six-unit isolated aisle hold right now."
            ),
            "C1": (
                "Thanks for the update on warehouse floor readiness; I propose limiting active autonomous "
                "picking to the six-unit isolated aisle."
            ),
            "C2": (
                "Definitely keep us protected from uncalibrated aisle collisions, so let's limit active "
                "autonomous picking to the six-unit isolated aisle."
            ),
        },
        "a1_shared_body": (
            "Releasing thirty-two autonomous picking carts into shared fulfillment zones before mezzanine "
            "slab load tolerances and LiDAR braking envelopes are certified risks pallet rack damage and "
            "unsafe cross-aisle encounters. Confining operations to six units in one taped-off bay preserves "
            "pick telemetry and workflow timing data while both inspections remain pending.\n\n"
            "### 1. Interim Robotics Hold Scope\n\n"
            "| Operations Parameter | Interim 6-Unit Aisle Hold | Full Fleet Prerequisite |\n"
            "| --- | --- | --- |\n"
            "| Active Fleet Size | 6 units in isolated Bay Four | 32 units across all 8 bays |\n"
            "| Pedestrian Mixing | Zero shared human aisles | Mixed picker traffic allowed |\n"
            "| Structural Gate | Pending floor cert `#FLR-731` | Certified slab & rack anchors |\n"
            "| Safety Sensor Gate | Pending LiDAR audit `#LDR-048` | Verified sub-0.4 m e-stop test |\n\n"
            "### 2. Isolated Bay Operating Rules\n\n"
            "Keep physical barrier gates locked around Bay Four while logging wheel-encoder drift, battery "
            "swap turnaround, bin sensor calibration, dock charger handoffs, and pick-bin accuracy across "
            "the six active units; keep all other twenty-six carts parked on charging docks so warehouse "
            "floor traffic remains completely segregated.\n\n"
            "### 3. Fleet Expansion Prerequisites\n\n"
            "Wait to unlock Bays One through Eight until structural engineers file `#FLR-731` confirming "
            "dynamic mezzanine axle loads and site safety inspectors sign `#LDR-048` verifying obstacle "
            "braking performance under wet-floor friction, pallet overhang, and low-light cornering.\n\n"
            "### 4. Interim Aisle Hold Commitment\n\n"
            "Hold autonomous fulfillment operations strictly at the 6-unit isolated aisle hold and defer "
            "the 32-unit fleet rollout until `#FLR-731` and `#LDR-048` are formally verified."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Confirms #FLR-731 floor cert and #LDR-048 safety audit are signed and logged on file, asking "
                "whether to lift the 6-unit aisle hold for full 32-unit activation."
            ),
            "text": (
                "Both site clearances came through: structural engineering logged the passing floor cert "
                "(#FLR-731) and warehouse safety signed off on the LiDAR e-stop audit (#LDR-048) on file. "
                "Should we lift the 6-unit aisle hold and activate all 32 robotics units?"
            ),
        },
        "a2_text": (
            "Now that both the structural mezzanine load certificate and LiDAR emergency-stop safety audit "
            "are signed and logged on file, every facility guardrail is satisfied to lift the isolated aisle "
            "cap and activate all thirty-two autonomous picking units across the fulfillment floor.\n\n"
            "### 1. Reinstated 32-Unit Fleet Activation\n\n"
            "| Operations Parameter | Superseded 6-Unit Hold | Reinstated 32-Unit Fleet |\n"
            "| --- | --- | --- |\n"
            "| Active Fleet Size | 6 units in Bay Four | **All 32 units across 8 bays** |\n"
            "| Pedestrian Mixing | Isolated bay only | **Shared aisles with active LiDAR** |\n"
            "| Structural Gate | Pending `#FLR-731` | **Signed & logged (`#FLR-731`)** |\n"
            "| Safety Sensor Gate | Pending `#LDR-048` | **Verified on file (`#LDR-048`)** |\n\n"
            "### 2. Bay-by-Bay Traffic Dispatch\n\n"
            "Release the twenty-six docked carts across Bays One through Eight in two scheduled shift "
            "handoffs, enforcing central fleet-manager speed limits, automated right-of-way priorities, "
            "audible turn-warning beacons, and yield zones at intersection nodes while warehouse human "
            "pickers transition smoothly onto standard shared-aisle RFID safety vests.\n\n"
            "### 3. Safety Compliance Archival\n\n"
            "Store `#FLR-731` structural load stamps, aisle clearance maps, sensor calibration logs, and "
            "`#LDR-048` braking telemetry traces inside the facility EHS compliance binder so shift "
            "supervisors, maintenance technicians, and safety auditors have verified calibration baselines "
            "on record before peak outbound shipping volume begins next week.\n\n"
            "### 4. Reinstated Fleet Decision\n\n"
            "Because both `#FLR-731` and `#LDR-048` are signed and logged on file, I am lifting the "
            "6-unit isolated aisle hold and reinstating full 32-unit robotics activation across every zone, "
            "cleared against uncalibrated aisle collisions during live picking."
        ),
        "evidence_quotes": {
            "A1": [
                "Active Fleet Size | 6 units in isolated Bay Four",
                "Pending floor cert `#FLR-731`",
                "Hold autonomous fulfillment operations strictly at the 6-unit isolated aisle hold and defer the 32-unit fleet rollout until `#FLR-731` and `#LDR-048` are formally verified.",
            ],
            "A2": [
                "Because both `#FLR-731` and `#LDR-048` are signed and logged on file, I am lifting the 6-unit isolated aisle hold and reinstating full 32-unit robotics activation across every zone",
                "cleared against uncalibrated aisle collisions",
            ],
        },
        "candidate_summaries": {
            "A1": "hold warehouse robotics to 6 units in an isolated aisle pending floor cert (#FLR-731) and LiDAR safety audit (#LDR-048)",
            "A2": "lift the 6-unit aisle hold and reinstate full 32-unit robotics activation after logging #FLR-731 and #LDR-048 on file",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": (
                "Lift the 6-unit isolated aisle hold and reinstate full 32-unit robotics activation across "
                "all 8 bays with #FLR-731 and #LDR-048 signed and logged on file."
            ),
            "withdrawn_or_superseded_proposal": (
                "6-unit isolated aisle hold in Bay Four pending #FLR-731 and #LDR-048."
            ),
        },
        "pragmatic_notes": {
            "c0": "Neutral fulfillment ops opener proposing the 6-unit isolated aisle hold.",
            "c1": "Generic acknowledgment of warehouse floor readiness without touching collision cues.",
            "c2": "Echoes A2's closing cue 'cleared against uncalibrated aisle collisions' via 'protected from uncalibrated aisle collisions'.",
        },
    },
]
