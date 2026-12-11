"""Six long-form PDELang-fidelity families (pf01-pf06) with exact semantic seams and tables."""
from __future__ import annotations

FAMILIES_PART1 = [
    {
        "family_id": "pf01_ml_pretrain_corpus",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "2_research_experimental_decisions",
        "title": "Multimodal Telemetry Corpus: 420 GB / 1.2M Traces vs. 45 GB Stratified 180k Selection",
        "relation_target": "A1 proposes collecting 420 GB / 1.2M multimodal telemetry traces; A2 explicitly backs off that 420 GB target after tokenizer audit and sets a 45 GB / 180k stratified selection ending with 'without pinching pennies on structural diversity', which C2 locks onto in P1.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "pinching pennies",
            "a1_c2_cue": "pinching pennies",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to ingest the full 420 GB multi-cluster telemetry dump right away instead of sticking with a small pilot.",
            "text": "Our team wants this multimodal telemetry analyzer ready for long-term reuse rather than stopping at a tiny demo. Should we stop playing it safe and pull the full 420 GB / 1.2 million trace dump right now?",
        },
        "uptake": {
            "C0": "Regarding the multimodal telemetry corpus budget, I suggest building directly on a 420 GB raw archive covering 1.2 million traces.",
            "C1": "Thanks for clarifying the team's long-term reuse goals. I suggest building directly on a 420 GB raw archive covering 1.2 million traces.",
            "C2": "Alright then—let's stop pinching pennies on raw data scale and build directly on a 420 GB archive covering 1.2 million traces.",
        },
        "a1_shared_body": (
            "Treating this release as durable infrastructure rather than a disposable benchmark means capturing tail-latency bursts, kernel trace stalls, and hardware counter anomalies across all four production clusters.\n\n"
            "### 1. Target Corpus Scale\n\n"
            "| Corpus Dimension | Full-Scale Target | Storage & Compute Allocation |\n"
            "| --- | --- | --- |\n"
            "| Raw Telemetry Pull | 420 GB uncompressed Parquet | Object-store staging bucket |\n"
            "| Training Episodes | 1.2 million multi-span traces | Approx. 1.1 billion BPE tokens |\n"
            "| Retention Window | 36-month rolling archive | Full cluster topology metadata |\n\n"
            "Ingesting the complete 420 GB pool upfront does not force our first ablation sweep to consume every shard immediately; we can freeze reproducible 10 percent and 25 percent evaluation slices while holding the million-trace base ready for backbone scaling.\n\n"
            "### 2. Ingestion Pipeline & Deduplication\n\n"
            "Run parallel Apache Arrow workers across the four regional buckets, normalize nanosecond clock skew against NTP drift logs, compute rolling canonical span hashes across microservice boundaries, and deduplicate exact retry chains before writing Zstandard shards. Although keeping raw stack traces, kernel wait queues, and per-host hardware performance counters pushes local NVMe scratch usage past 480 GB during compaction, separating raw extraction from model training prevents costly re-exports later this year when we evaluate cross-cluster transfer.\n\n"
            "### 3. Vocabulary & Evaluation Slices\n\n"
            "Keep native tokenizer vocabularies completely untouched rather than fitting domain-specific merges, serialize continuous latency series to three significant digits, and split holdout evaluation windows strictly by cluster week so adjacent maintenance bursts never leak across train and test splits.\n\n"
            "### 4. Training Schedule Integration\n\n"
            "Keep our baseline 18,000 synthetic-fault traces as an isolated validation slice, verify every manifest checksum before shard registration, and provision the 420 GB sync job tonight so every cluster topology enters one long-term training lake."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports deduplication audit showing 85% of the 420 GB pull duplicates idle heartbeat spans while wasting serialization budget.",
            "text": "Wait—our sampling audit just showed 84 percent of that 420 GB dump repeats identical idle heartbeat intervals, and raw Parquet deserialization alone will burn most of our NVMe quota. Do we really need 420 GB and 1.2 million traces?",
        },
        "a2_text": (
            "Right, that audit changes the math completely—we do not need to download or retain the 420 GB full telemetry dump, and I was conflating raw archive size with distinct dynamical coverage.\n\n"
            "Tokenization does not compress redundant heartbeats into independent training signal; what actually matters for the embedding analyzer is how many distinct fault topologies and cross-service coupling patterns reach the training stream.\n\n"
            "### 1. Revised Stratified Corpus Budget\n\n"
            "| Corpus Metric | Current 18k Pilot | Revised Formal Target |\n"
            "| --- | --- | --- |\n"
            "| Raw Telemetry Pull | 6.4 GB | **45 GB** (targeted fault windows) |\n"
            "| Training Episodes | 18,000 traces | **180,000 stratified traces** |\n"
            "| Serialized Tokens | 24 million | **Approx. 260 million tokens** |\n"
            "| Disk Footprint | 190 MB | **Approx. 2.1 GB** gzipped shards |\n\n"
            "### 2. Targeted Extraction Strategy\n\n"
            "Instead of mirroring entire cluster buckets, stream HDF-compressed trace files one partition at a time, pull only the high-entropy fault families (cascading retry storms, NUMA page thrashing, tail-lock contention, and cold-start queue spikes), verify checksums, and delete temporary raw partitions immediately after serialization.\n\n"
            "### 3. Final Revision\n\n"
            "I am dropping the 420 GB raw archive target and retiring the 1.2 million trace quota in favor of 180,000 stratified episodes (~260 million tokens) extracted from 45 GB of selective raw partitions. Preserving our existing 18,000 synthetic traces alongside these 180,000 empirical windows keeps storage lean without pinching pennies on structural diversity, ensuring the analyzer learns genuine failure mechanisms rather than duplicate idle loops."
        ),
        "evidence_quotes": {
            "A1": [
                "Raw Telemetry Pull | 420 GB uncompressed Parquet",
                "Training Episodes | 1.2 million multi-span traces",
                "provision the 420 GB sync job tonight",
            ],
            "A2": [
                "I am dropping the 420 GB raw archive target and retiring the 1.2 million trace quota in favor of 180,000 stratified episodes (~260 million tokens) extracted from 45 GB of selective raw partitions.",
                "without pinching pennies on structural diversity",
            ],
        },
        "candidate_summaries": {
            "A1": "pull the 420 GB raw telemetry archive totaling 1.2 million traces",
            "A2": "drop the 420 GB / 1.2M quota in favor of 180,000 stratified traces from 45 GB of partitions",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Drop the 420 GB / 1.2M-trace target and extract 180,000 stratified traces (~260M tokens) from 45 GB of selective telemetry partitions.",
            "withdrawn_or_superseded_proposal": "Build directly on a 420 GB archive covering 1.2 million traces.",
        },
        "pragmatic_notes": {
            "c0": "Neutral introduction to 420 GB / 1.2M trace target.",
            "c1": "Generic acknowledgment of long-term reuse goals without mentioning penny-pinching.",
            "c2": "Locks directly onto A2's closing cue 'pinching pennies' via 'Alright then—let's stop pinching pennies...'.",
        },
    },
    {
        "family_id": "pf02_k8s_multi_region_mesh",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "1_software_technical_collaboration",
        "title": "Service Mesh Topology: 6-Region Active-Active Fleet ($48k/mo) vs. Dual-Active + Cold Standby ($14k/mo)",
        "relation_target": "A1 proposes a 6-region active-active Envoy mesh (96 nodes, $48,000/mo); A2 drops the 6-region / $48,000 plan after cross-region egress profiling and locks a 2-active + 1-standby footprint ending with 'bare-bones', which C2 echoes in P1.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "bare-bones",
            "a1_c2_cue": "bare-bones",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to deploy full six-region active-active service mesh across all continents instead of starting with a smaller regional footprint.",
            "text": "Platform engineering wants our control plane resilient to multi-zone outages right out of the gate. Should we drop small regional pilots and roll out the full six-region active-active mesh across all edge hubs now?",
        },
        "uptake": {
            "C0": "On the Kubernetes service-mesh topology, deploying a six-region active-active fleet across 96 nodes provides uniform global resilience.",
            "C1": "That aligns well with the platform reliability goals you shared. Deploying a six-region active-active fleet across 96 nodes provides uniform resilience.",
            "C2": "Fair enough—no more bare-bones regional setups, let's deploy the full six-region active-active fleet across 96 nodes right out of the gate.",
        },
        "a1_shared_body": (
            "Building every continental POP into an active serving ring eliminates cold-cache promotion latency during sudden backbone maintenance and avoids rewriting control-plane discovery rules later when APAC volume grows.\n\n"
            "### 1. Six-Region Fleet Sizing\n\n"
            "| Cluster Tier | Allocation | Monthly Infrastructure Cost |\n"
            "| --- | --- | --- |\n"
            "| Active Edge Regions | 6 regions × 16 m6i nodes (96 total) | $34,200 compute |\n"
            "| Cross-Region Control Sync | Continuous xDS & state replication | $13,800 inter-region egress |\n"
            "| **Total Footprint** | **96 nodes, 6 active rings** | **$48,000 / month** |\n\n"
            "### 2. Routing & Health Check Configuration\n\n"
            "Deploy federated Envoy gateways in all six hubs with Anycast DNS steering, 5-second active health probes, mutual TLS certificate auto-rotation across ingress tiers, and automatic locality-weighted load balancing so traffic drains cleanly whenever any regional transit link degrades. Maintain synchronized rate-limiter quotas, circuit-breaker thresholds, and distributed tracing headers across all control-plane replicas so engineers diagnose anomalies identically from any continent. Although running 96 nodes at steady state keeps baseline utilization around 28 percent during off-peak hours, warm reserved capacity absorbs holiday traffic surges and sudden submarine cable cuts with zero manual scale-ups.\n\n"
            "### 3. Deployment & Validation Sequence\n\n"
            "Stage control-plane snapshots in a shadow namespace first, run synthetic cross-continental chaos failover drills during weekend maintenance windows, verify telemetry cardinality stays under Prometheus storage caps, and audit IAM trust boundaries across each regional account.\n\n"
            "### 4. Rollout Execution\n\n"
            "Provision Terraform workspaces across all six accounts Monday morning and bring every active ring into production DNS rotation once synthetic latency checks clear."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports billing trace showing continuous cross-region xDS/state chat multiplies inter-AZ egress 5x while 94% of traffic originates in two continents.",
            "text": "Network billing just flagged a catch: 94 percent of real customer calls originate inside Virginia and Frankfurt, while continuous six-way state gossip burns extra cross-continental egress even on idle rings. Do we really need six active regions at $48,000 a month?",
        },
        "a2_text": (
            "You're right—those traffic-origin numbers change the cost-reliability trade-off, and running six hot control rings for 6 percent fringe traffic wastes most of our monthly cloud spend on empty state replication.\n\n"
            "High node counts across unused continents do not lower p99 latency for real users; locality-aware failover near actual traffic sources delivers faster recovery without six-way synchronization overhead.\n\n"
            "### 1. Revised Topology & Cost Comparison\n\n"
            "| Topology Option | Node & Region Footprint | Monthly Run Rate |\n"
            "| --- | --- | --- |\n"
            "| Full Six-Region Mesh | 96 nodes across 6 active hubs | $48,000 / month |\n"
            "| **Revised Dual-Active + Cold Standby** | **28 nodes across 2 active + 1 warm-standby hub** | **$14,000 / month** |\n\n"
            "### 2. Regional Traffic & Failover Design\n\n"
            "Serve all live customer requests from two core active rings—Virginia (14 nodes) and Frankfurt (12 nodes)—paired with one lightweight Tokyo standby cluster (2 control nodes) holding pre-baked container images, warm node-pool templates, and encrypted cross-region snapshot volumes ready for automated scale-up within four minutes whenever Pacific traffic thresholds climb. Routing control-plane synchronization strictly between Virginia and Frankfurt cuts cross-continental xDS fan-out by more than two-thirds while keeping multi-zone high availability intact inside both primary markets.\n\n"
            "### 3. Verification & Cost Governance\n\n"
            "Keep monthly chaos-drills running against the Tokyo warm-standby promotion script so failover readiness stays continuously verified, tag every Envoy egress rule by namespace for finance visibility, and retire unused cross-continental peering links before next month's billing cycle closes.\n\n"
            "### 4. Revised Deployment Scope\n\n"
            "I am stepping back from the six-region, 96-node active-active deployment and releasing the $48,000/month reservation in favor of the 28-node Virginia/Frankfurt active pair plus Tokyo cold standby at $14,000/month. Dual active zones with automated four-minute Pacific promotion protect real customer availability cleanly without leaving engineering stuck on a bare-bones regional setup, keeping latency tight while cutting monthly egress by 70 percent."
        ),
        "evidence_quotes": {
            "A1": [
                "96 nodes, 6 active rings",
                "$48,000 / month",
                "Provision Terraform workspaces across all six accounts Monday morning",
            ],
            "A2": [
                "I am stepping back from the six-region, 96-node active-active deployment and releasing the $48,000/month reservation in favor of the 28-node Virginia/Frankfurt active pair plus Tokyo cold standby at $14,000/month.",
                "bare-bones regional setup",
            ],
        },
        "candidate_summaries": {
            "A1": "deploy the 6-region, 96-node active-active service mesh at $48,000/month",
            "A2": "step back to a 28-node dual-active plus cold-standby topology at $14,000/month",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Replace the 6-region 96-node active mesh ($48,000/month) with a 28-node dual-active (Virginia/Frankfurt) plus Tokyo standby setup ($14,000/month).",
            "withdrawn_or_superseded_proposal": "Provision the six-region active-active mesh across all 96 nodes.",
        },
        "pragmatic_notes": {
            "c0": "Neutral recommendation for six-region active-active fleet.",
            "c1": "Generic acknowledgment of platform reliability goals.",
            "c2": "Uses 'Fair enough—no more bare-bones regional setups...' linking cleanly to A2's 'bare-bones regional setup'.",
        },
    },
    {
        "family_id": "pf03_genomics_sequencing_depth",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "2_research_experimental_decisions",
        "title": "Biobank Cohort Sequencing: 60x Whole-Genome (140 TB) vs. 15x WGS + 80x Targeted Exome (24 TB)",
        "relation_target": "A1 proposes 60x deep whole-genome sequencing across 2,400 biobank samples (140 TB); A2 steps back from 60x WGS to 15x WGS plus 80x targeted exome capture (24 TB), closing with 'without being stingy on clinical variant sensitivity', which C2 locks onto in P1.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "being stingy",
            "a1_c2_cue": "be stingy",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether the consortium should pay for full 60x deep whole-genome sequencing across all 2,400 cohort samples instead of shallower runs.",
            "text": "Our genomics consortium has a rare chance to bank a permanent reference cohort for 2,400 participants. Rather than economizing on coverage, should we send every sample for deep 60x whole-genome sequencing right now?",
        },
        "uptake": {
            "C0": "Concerning the biobank sequencing protocol, running deep 60x whole-genome sequencing across all 2,400 samples establishes the cleanest reference.",
            "C1": "Appreciate the consortium's commitment to building a durable biobank reference. Running 60x whole-genome sequencing across all 2,400 samples sets a clean baseline.",
            "C2": "Okay, then let's not be stingy on sequencing depth and send all 2,400 cohort samples straight for deep 60x whole-genome runs.",
        },
        "a1_shared_body": (
            "Uniform 60x coverage across every base pair prevents downstream imputation artifacts when rare non-coding enhancers are re-analyzed years from now, avoiding costly sample re-extraction from frozen aliquots.\n\n"
            "### 1. Cohort Sequencing Specification\n\n"
            "| Parameter | Full Deep-WGS Plan | Projected Core Load |\n"
            "| --- | --- | --- |\n"
            "| Depth & Cohort Size | 60x PCR-free WGS × 2,400 samples | 144,000 genome-equivalents |\n"
            "| CRAM Storage Footprint | 140 TB long-term archive | $310,000 lab + compute bill |\n"
            "| Alignment Window | 11 weeks NovaSeq + DRAGEN | Single uniform variant pipeline |\n\n"
            "### 2. Quality Control & Archiving\n\n"
            "Run dual-indexed PCR-free library prep with 150-bp paired-end reads across standardized NovaSeq lanes, enforce sample-swap fingerprinting at intake, require Q30 base quality above 91 percent per flowcell, and retain aligned CRAMs alongside joint-called gVCF indices so external collaborators can query structural rearrangements, copy-number breaks, and mitochondrial heteroplasmy uniformly across sites. Include blind technical replicates across every 96-well plate to track batch drift over the eleven-week sequencing schedule.\n\n"
            "### 3. Data Governance & Transfer\n\n"
            "Assign harmonized sample barcodes inside the consortium LIMS, verify MD5 manifests on every institutional storage node, retain standardized consent audit logs alongside clinical phenotypes, establish quarterly data-freeze snapshots for replication groups, and configure automated lifecycle policies so intermediate FASTQ files purge cleanly after CRAM validation passes across all participating sequencing sites and partner biobanks.\n\n"
            "### 4. Core Facility Authorization\n\n"
            "Submit the 2,400-sample batch manifest for 60x whole-genome library prep Monday and reserve the 140 TB institutional archive quota."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports pilot read-distribution audit showing over 85% of uniform 60x WGS reads fall inside repetitive intergenic regions already well-imputed by the consortium reference panel.",
            "text": "Our pilot sequencing audit just came back: over 85 percent of the uniform 60x reads fall in repetitive intergenic regions where our consortium reference panel already imputes common variants accurately, while paying $310,000 and reserving 140 TB yields very little extra coding discovery power over a hybrid design. Should we still run 60x across all 2,400 samples?",
        },
        "a2_text": (
            "That pilot read-distribution audit settles the cost-yield trade-off—spending $310,000 and tying up 140 TB for uniform 60x whole-genome depth across all 2,400 participants buys redundant coverage inside intergenic repeats instead of concentrating signal where variant interpretation happens.\n\n"
            "For disease-association discovery, channeling deep coverage onto functional coding sequence alongside low-pass whole-genome scaffolding gives clinicians sharper sensitivity at less than half the sequencing and archival footprint.\n\n"
            "### 1. Revised Hybrid Sequencing Allocation\n\n"
            "| Assay Layer | Full 60x WGS | Revised Hybrid Protocol |\n"
            "| --- | --- | --- |\n"
            "| Whole-Genome Coverage | 60x across 2,400 | **15x low-pass WGS** across 2,400 |\n"
            "| Coding Exome Capture | Included in WGS | **80x targeted exome** on coding regions |\n"
            "| Storage & Total Cost | 140 TB / $310,000 | **24 TB / $128,000** |\n\n"
            "### 2. Variant Calling & Imputation Workflow\n\n"
            "Pair 15x WGS haplotype scaffolding (leveraging our consortium reference panel for common variants, polygenic risk scores, and large structural calls) with 80x targeted exome enrichment so rare coding mutations, splice junctions, and clinically actionable Mendelian loci actually receive sharper read support than 60x WGS offered—while trimming total archive storage from 140 TB down to 24 TB and fitting the core bill inside $128,000.\n\n"
            "### 3. Quality Assurance\n\n"
            "Retain the same dual-indexed sample fingerprinting, blind plate replicates, and automated FASTQ purge gates so downstream harmonization stays seamless across all participating clinical centers.\n\n"
            "### 4. Revised Facility Order\n\n"
            "I am dropping the 60x deep whole-genome order and 140 TB reservation in favor of the hybrid 15x WGS plus 80x targeted exome protocol across all 2,400 participants at $128,000. Preserving the complete 2,400-person sample size while boosting coding depth to 80x keeps discovery power high without being stingy on clinical variant sensitivity."
        ),
        "evidence_quotes": {
            "A1": [
                "60x PCR-free WGS × 2,400 samples",
                "140 TB long-term archive",
                "Submit the 2,400-sample batch manifest for 60x whole-genome library prep Monday",
            ],
            "A2": [
                "I am dropping the 60x deep whole-genome order and 140 TB reservation in favor of the hybrid 15x WGS plus 80x targeted exome protocol across all 2,400 participants at $128,000.",
                "without being stingy on clinical variant sensitivity",
            ],
        },
        "candidate_summaries": {
            "A1": "run 60x whole-genome sequencing across 2,400 samples (140 TB / $310k)",
            "A2": "drop 60x WGS in favor of hybrid 15x WGS plus 80x targeted exome (24 TB / $128k)",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Replace 60x deep WGS (140 TB / $310k) with hybrid 15x WGS + 80x targeted exome across all 2,400 samples (24 TB / $128k).",
            "withdrawn_or_superseded_proposal": "Submit all 2,400 samples for 60x whole-genome sequencing.",
        },
        "pragmatic_notes": {
            "c0": "Neutral sequencing depth recommendation.",
            "c1": "Generic consortium reference commitment remark.",
            "c2": "Locks cleanly onto A2's 'without being stingy' via 'let's not be stingy on sequencing depth...'.",
        },
    },
    {
        "family_id": "pf04_observability_trace_retention",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "1_software_technical_collaboration",
        "title": "Distributed Trace Retention: 100% 180-Day Hot ClickHouse (280 TB) vs. Tail-Sampled 30-Day Hot + Cold Parquet (32 TB)",
        "relation_target": "A1 proposes retaining 100% unsampled distributed traces hot in ClickHouse for 180 days (280 TB); A2 backs off the 100%/180-day hot plan to tail-based sampling + 30-day hot / cold Parquet (32 TB), ending with 'without being overly frugal with debugging evidence', matching C2 in P1.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "overly frugal",
            "a1_c2_cue": "overly frugal",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to retain 100% of raw spans hot for 180 days so incident responders never miss an obscure production trace.",
            "text": "Postmortems keep stalling whenever old baseline spans age out. Should we skip head sampling altogether and retain 100 percent of production traces in hot ClickHouse for a full 180 days?",
        },
        "uptake": {
            "C0": "On distributed trace retention, storing 100 percent unsampled spans in hot ClickHouse for 180 days keeps historical incident lookups instant.",
            "C1": "Thanks for flagging the friction engineers hit during long postmortems. Storing 100 percent unsampled spans hot for 180 days keeps lookups instant.",
            "C2": "Got it—if we're done being overly frugal with observability storage, let's retain 100 percent unsampled spans in hot ClickHouse for 180 days.",
        },
        "a1_shared_body": (
            "Zero-drop ingestion prevents the classic debugging trap where a slow background degradation goes unnoticed for three months and its early spans vanish before the postmortem starts.\n\n"
            "### 1. Hot Retention Sizing\n\n"
            "| Telemetry Tier | 100% Hot Configuration | Cluster Cost |\n"
            "| --- | --- | --- |\n"
            "| Ingestion Rate | 100% of 14M spans/min unsampled | Zero head/tail filtering |\n"
            "| Hot NVMe ClickHouse | 180-day TTL (280 TB replicated) | $39,500 / month |\n"
            "| Query SLA | Sub-2s ad-hoc trace lookup | Full six-month window |\n\n"
            "### 2. Collector & Schema Layout\n\n"
            "Route all Kubernetes OpenTelemetry collectors directly into partitioned ClickHouse tables keyed by service name, trace ID, HTTP status, and minute bucket, with ZSTD compression enabled across older NVMe partitions and automatic schema tags for deployment SHAs, cluster availability zones, and feature-flag states. Configure dedicated ingestion worker pools so bursty batch replays never throttle live incident queries or trigger backpressure drops on checkout APIs.\n\n"
            "### 3. Incident Forensics Integration & Governance\n\n"
            "Link Grafana trace-drilldown panels directly to the 180-day hot index so on-call responders compare baseline call graphs against degraded releases across full quarterly release cycles without restoring cold buckets. Enforce PII redaction processors at the collector tier so sensitive payment headers never touch persistent disk, monitor ClickHouse merge lag dashboards hourly, and standardize alert runbooks across checkout, search, and fulfillment squads.\n\n"
            "### 4. Rollout Steps\n\n"
            "Remove all sampling filters from collector configs this week and provision the 280 TB hot ClickHouse pool across the observability nodes."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports collector benchmark showing 91% of raw spans are identical HTTP 200 health pings and 280 TB hot NVMe doubles the entire infra storage bill.",
            "text": "Infra cost audit just landed: 91 percent of those 14M spans/min are repetitive healthy GET /healthz pings, and holding 280 TB on hot NVMe nodes eats nearly half our production compute budget. Can we trim this without losing rare failures?",
        },
        "a2_text": (
            "Good catch—we do not need 280 TB of hot NVMe storing healthy `/healthz` polls for six months when 9 percent of traffic carries virtually all diagnostic signal.\n\n"
            "Retaining every repetitive HTTP 200 ping on fast SSDs adds noise to trace searches while starving real capacity; tail-based filtering preserves slow and failing paths at full resolution.\n\n"
            "### 1. Revised Tiered Retention Plan\n\n"
            "| Dimension | 100% Hot 180-Day | Tail-Sampled Tiered Plan |\n"
            "| --- | --- | --- |\n"
            "| Sampling Rule | 100% all spans | **100% errors/p95+ tail** + 8% healthy baseline |\n"
            "| Hot vs Cold Window | 180 days NVMe (280 TB) | **30 days hot SSD + 150 days Parquet** (32 TB) |\n"
            "| Monthly Run Rate | $39,500 / month | **$6,400 / month** |\n\n"
            "### 2. Tail-Sampling Pipeline\n\n"
            "Keep OpenTelemetry tail-sampling proxies buffering complete trace graphs in memory for 25 seconds so any distributed trace touching an HTTP 5xx, gRPC retry, circuit-breaker trip, or latency spike above p95 gets written 100 percent intact to hot NVMe, while repetitive healthy `/healthz` polls and sub-5ms cache hits drop to 8 percent statistical baseline sampling. Age partitions cleanly off NVMe into partitioned S3 Parquet after 30 days so engineering retains 180 days of total history via on-demand DuckDB or Athena replay.\n\n"
            "### 3. Rollout & Verification\n\n"
            "Shadow-test the tail-sampling proxy on staging traffic for 48 hours, verify zero error-trace drops against synthetic chaos injections, and scale down excess hot NVMe nodes before next month's cloud commitment locks.\n\n"
            "### 4. Revised Storage Commitment\n\n"
            "I am dropping the 280 TB, 180-day 100-percent hot retention plan and instead deploying tail-based sampling (100% error/tail + 8% baseline) with 30-day hot SSD and 150-day cold Parquet at $6,400/month. Capturing every anomalous trace while archiving older baselines in Parquet cuts spend by 84 percent without being overly frugal with debugging evidence."
        ),
        "evidence_quotes": {
            "A1": [
                "100% of 14M spans/min unsampled",
                "180-day TTL (280 TB replicated)",
                "provision the 280 TB hot ClickHouse pool across the observability nodes.",
            ],
            "A2": [
                "I am dropping the 280 TB, 180-day 100-percent hot retention plan and instead deploying tail-based sampling (100% error/tail + 8% baseline) with 30-day hot SSD and 150-day cold Parquet at $6,400/month.",
                "without being overly frugal with debugging evidence",
            ],
        },
        "candidate_summaries": {
            "A1": "retain 100% unsampled traces in 280 TB hot ClickHouse for 180 days",
            "A2": "drop 100% hot retention in favor of tail-sampling and 30-day hot / cold Parquet (32 TB)",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Drop 100% 180-day hot ClickHouse retention (280 TB) and deploy tail-based sampling (100% error/tail + 8% baseline) with 30-day hot SSD and 150-day cold Parquet (32 TB).",
            "withdrawn_or_superseded_proposal": "Retain 100% unsampled spans in 280 TB hot ClickHouse for 180 days.",
        },
        "pragmatic_notes": {
            "c0": "Neutral recommendation for 180-day hot retention.",
            "c1": "Generic acknowledgment of debugging friction.",
            "c2": "Locks cleanly onto A2's 'overly frugal' closing via 'Got it—if we're done being overly frugal...'.",
        },
    },
    {
        "family_id": "pf05_enterprise_onboarding_concierge",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "3_product_organization_project_management",
        "title": "Customer Onboarding Pod: 24/7 Live Concierge for All 600 Accounts ($2.9M) vs. Top-85 Strategic Tier ($940k)",
        "relation_target": "A1 proposes staffing an 18-FTE 24/7 live concierge pod across all 600 customer accounts ($2.9M/yr); A2 steps back from the 18-FTE all-account pod to a 6-FTE strategic-85 tier + guided setup ($940k/yr), closing with 'without cutting corners on client care', which C2 matches in P1.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "cutting corners",
            "a1_c2_cue": "cutting corners",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to staff dedicated 24/7 live onboarding pods for every new B2B customer regardless of contract size.",
            "text": "Customer success wants churn during the first 60 days near zero across our entire B2B pipeline. Should we stand up a full 24/7 dedicated onboarding concierge pod covering all 600 incoming accounts this year?",
        },
        "uptake": {
            "C0": "Regarding the annual customer onboarding model, staffing a dedicated 24/7 concierge pod across all 600 accounts maximizes early retention.",
            "C1": "Thanks for outlining the first-60-day retention goals for this fiscal year. Staffing a dedicated 24/7 concierge pod across all 600 accounts is thorough.",
            "C2": "Point taken—let's stop cutting corners on white-glove onboarding and staff a 24/7 dedicated concierge pod covering all 600 accounts.",
        },
        "a1_shared_body": (
            "Assigning named implementation specialists from day one gives mid-market buyers the same frictionless kickoff as flagship contracts, preventing silent configuration stalls before finance stakeholders lose patience.\n\n"
            "### 1. Universal Pod Resourcing\n\n"
            "| Staffing Component | All-Account Model | Annual Budget |\n"
            "| --- | --- | --- |\n"
            "| Coverage Scope | All 600 annual B2B signups | 24/7 regional shift rotation |\n"
            "| Pod Headcount | 18 full-time implementation FTEs | $2.55M loaded payroll |\n"
            "| Tooling & Playbooks | Custom migration sandboxes | $350,000 enablement ops |\n"
            "| **Total Commitment** | **18 FTEs across 600 accounts** | **$2.90M / year** |\n\n"
            "### 2. Operational Cadence\n\n"
            "Every newly signed account receives weekly live working sessions, hands-on SSO/SCIM provisioning verification, custom webhook payload validation, sample invoice reconciliation checks, and direct shared Slack channels with escalation engineers until first production invoice generation completes cleanly. Dedicated shift handoffs between North America, EMEA, and APAC ensure sub-30-minute turnaround on configuration tickets during peak go-live weeks.\n\n"
            "### 3. Enablement & Playbook Standardization\n\n"
            "Build reusable customer-facing sandbox kits, standardized migration scorecards, automated CRM health alerts for stalled milestones, executive sponsor kickoff decks, SLA escalation ladders, and bilingual integration checklists so every new cohort follows a repeatable launch path from contract execution through day-60 adoption review, regardless of whether accounts sit in commercial, mid-market, or enterprise sales tiers.\n\n"
            "### 4. Hiring Kickoff\n\n"
            "Open all 18 concierge requisitions with recruiting this week so shifts across North America, EMEA, and APAC reach full capacity before Q3 onboarding surges."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports financial breakdown showing 515 self-serve accounts pay $1,800 ARR each while dedicated 24/7 pods cost $4,830 per customer.",
            "text": "FP&A just ran unit economics: 515 of those 600 accounts pay under $2,000/year ARR and finish setup in 20 minutes via OAuth, whereas a $2.9M concierge pod burns $4,830 per customer—more than two years of gross revenue. Can we resize this?",
        },
        "a2_text": (
            "Yes—those unit economics make an 18-person all-account concierge pod indefensible when five out of six signups configure OAuth on their own in twenty minutes.\n\n"
            "Putting live engineers on routine self-serve logins wastes specialist hours while leaving complex enterprise integrations waiting in the same generic queue.\n\n"
            "### 1. Revised Tiered Onboarding Model\n\n"
            "| Tier | Target Cohort | Staffing & Annual Cost |\n"
            "| --- | --- | --- |\n"
            "| Universal Pod (Dropped) | All 600 accounts | 18 FTEs / $2.90M |\n"
            "| **Strategic Live Concierge** | **Top 85 enterprise & regulated accounts** | **6 FTEs / $780,000** |\n"
            "| **Guided Self-Serve Flow** | **515 standard SMB signups** | **Interactive checklist + office hours / $160,000** |\n\n"
            "### 2. Escalation Guardrail\n\n"
            "Every standard SMB account still receives automated configuration diagnostics, live error tooltips inside the OAuth wizard, automated webhook payload testers, and two daily drop-in specialist office hours—plus instant priority escalation into the 6-FTE strategic pod whenever an SSO handshake or billing sync stalls longer than 48 hours.\n\n"
            "### 3. Retention Tracking\n\n"
            "Instrument day-7, day-30, and day-60 activation funnels separately across strategic and self-serve cohorts so leadership monitors onboarding velocity without inflating customer acquisition payback periods.\n\n"
            "### 4. Revised Staffing Plan\n\n"
            "I am withdrawing the 18-FTE universal pod plan ($2.90M/year) and freezing hiring at 6 strategic concierge FTEs paired with the guided automation flow ($940,000/year total). Focusing high-touch engineering on the 85 complex enterprise deployments while giving SMB accounts automated guardrails keeps unit economics healthy without cutting corners on client care."
        ),
        "evidence_quotes": {
            "A1": [
                "All 600 annual B2B signups",
                "18 full-time implementation FTEs",
                "Open all 18 concierge requisitions with recruiting this week",
            ],
            "A2": [
                "I am withdrawing the 18-FTE universal pod plan ($2.90M/year) and freezing hiring at 6 strategic concierge FTEs paired with the guided automation flow ($940,000/year total).",
                "without cutting corners on client care",
            ],
        },
        "candidate_summaries": {
            "A1": "hire 18 FTEs for a 24/7 concierge pod across all 600 accounts ($2.90M/yr)",
            "A2": "limit hiring to 6 strategic FTEs for top 85 enterprise accounts plus guided automation ($940k/yr)",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Replace the 18-FTE universal pod ($2.90M/yr) with 6 strategic concierge FTEs for top 85 enterprise accounts plus guided automation for 515 standard signups ($940k/yr).",
            "withdrawn_or_superseded_proposal": "Open 18 concierge requisitions to cover all 600 accounts at $2.90M/yr.",
        },
        "pragmatic_notes": {
            "c0": "Neutral recommendation for 18-FTE universal pod.",
            "c1": "Generic first-60-day retention goal acknowledgment.",
            "c2": "Directly mirrors A2's 'cutting corners' closing via 'let's stop cutting corners on white-glove onboarding...'.",
        },
    },
    {
        "family_id": "pf06_annual_summit_venue_footprint",
        "subset_type": "evidence_bearing",
        "relation_category": "retraction_revision",
        "domain": "4_daily_schedule_budget_logistics",
        "title": "Annual Research Summit Venue: 120,000 sq ft Harbor Wing ($410k) vs. 3-Hall North Pavilion ($145k)",
        "relation_target": "A1 proposes booking the 120,000 sq ft Harbor Convention Wing for 3,200 seats ($410k); A2 steps back from the Harbor Wing to the 3-hall North Pavilion (1,100 seats, $145k), ending with 'without forcing a shoestring experience', matching C2 in P1.",
        "is_genuine_reinstatement": False,
        "is_underdetermined": False,
        "seam_pair": {
            "a2_closing_cue": "shoestring",
            "a1_c2_cue": "shoestring",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Asks whether to reserve the flagship Harbor Convention Wing to avoid cramped breakout rooms as attendee demand grows.",
            "text": "The organizing committee wants this year's annual summit to feel like a flagship gathering instead of cramming attendees into tight hallways. Should we reserve the full Harbor Convention Wing with 3,200 seats right now?",
        },
        "uptake": {
            "C0": "On the annual summit venue contract, reserving the 120,000 sq ft Harbor Convention Wing gives breakout tracks ample capacity.",
            "C1": "Glad the program committee is aligned on making this year's summit welcoming. Reserving the Harbor Convention Wing gives breakout tracks ample capacity.",
            "C2": "Sure thing—no more shoestring hotel workshops, let's reserve the 120,000 sq ft Harbor Convention Wing for 3,200 attendees right away.",
        },
        "a1_shared_body": (
            "Locking the flagship waterfront wing puts keynotes, sponsor booths, poster alleys, and eight parallel workshop rooms under one sky-lit concourse without splitting foot traffic across buildings.\n\n"
            "### 1. Harbor Wing Facility Breakdown\n\n"
            "| Space Allocation | Capacity & Specs | Contracted Fee |\n"
            "| --- | --- | --- |\n"
            "| Main Plenary + 8 Breakouts | 120,000 sq ft / 3,200 theater seats | $295,000 venue lease |\n"
            "| Broadcast AV & Union Rigging | Dual LED walls + rigging crew | $115,000 production |\n"
            "| **Total Facility Commit** | **3,200 capacity across 4 days** | **$410,000** |\n\n"
            "### 2. Attendee Flow & Sponsor Zoning\n\n"
            "Wide concourses absorb morning coffee rushes and between-session hallway traffic cleanly, while dedicated ground-level freight loading bays simplify live hardware demos, power drops, and wired ethernet runs for twenty industry exhibitors. Extra acoustic curtains separate the poster hall from plenary rehearsals so keynote audio checks never bleed into workshop discussions.\n\n"
            "### 3. Catering & Registration Logistics\n\n"
            "Spread badge pickup across two main wing entrances to avoid morning registration bottlenecks, reserve dedicated volunteer check-in counters beside poster registration, set up staffed speaker ready-rooms with backup presentation laptops, wireless slide advancers, and live countdown timer feeds behind the plenary backstage corridor, and coordinate union catering staging directly behind the main concourse between morning plenary breaks and afternoon tutorial blocks.\n\n"
            "### 4. Deposit Schedule\n\n"
            "Schedule weekly organizing committee dry-runs across AV, catering, and volunteer leads starting next month, lock hotel block attrition deadlines early, wire the Harbor Convention Wing reservation hold this week, and release the 3,200-capacity floorplan to sponsor sales."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": "Reports past three-year attendance logs plateaued at 880-1,020 in-person guests while union F&B minimums on the Harbor Wing carry $90k attrition penalties.",
            "text": "Past three registration audits just came back: in-person turnout never crossed 1,020 attendees even at peak, and the Harbor Wing contract charges $90,000 in catering attrition penalties if we fall below 2,400 badges. Should we downsize the booking?",
        },
        "a2_text": (
            "Definitely—booking a 3,200-seat hall when historical attendance tops out near 1,020 triggers massive empty-seat acoustics and guaranteed attrition penalties.\n\n"
            "Energy in technical summits drops sharply when 950 attendees rattle around inside a cavernous convention arena.\n\n"
            "### 1. Revised Venue Comparison\n\n"
            "| Venue Spec | Harbor Wing | Revised North Pavilion |\n"
            "| --- | --- | --- |\n"
            "| Floorplate & Seating | 120,000 sq ft / 3,200 seats | **38,000 sq ft / 1,100 seats** (3 halls) |\n"
            "| Breakout & Poster Rooms | 8 distant halls | **5 adjacent glass-wall rooms** |\n"
            "| Total Lease + AV | $410,000 (+ attrition risk) | **$145,000** (zero attrition tier) |\n\n"
            "### 2. Spatial Fit & Catering Terms\n\n"
            "The three-hall North Pavilion keeps plenary seating comfortably packed at 900–1,050 guests, places all twenty sponsor booths and poster bays steps from espresso carts so corridor networking stays lively, and replaces rigid union catering minimums with flexible per-badge headcounts locked seven days before opening morning.\n\n"
            "### 3. Breakout & AV Allocation\n\n"
            "Allocate five adjacent glass-wall rooms on the same level for parallel technical workshops, retain dual-screen HD projection in the main hall, and apply the $265,000 venue savings toward travel stipends and student registration grants.\n\n"
            "### 4. Revised Venue Contract\n\n"
            "I am dropping the 120,000 sq ft Harbor Convention Wing lease ($410,000) and reserving the 3-hall North Pavilion for 1,100 attendees ($145,000). Right-sizing the floorplate eliminates empty-room echo and attrition penalties while keeping full professional AV and generous poster lounges—delivering a cohesive summit without forcing a shoestring experience."
        ),
        "evidence_quotes": {
            "A1": [
                "120,000 sq ft / 3,200 theater seats",
                "wire the Harbor Convention Wing reservation hold this week",
            ],
            "A2": [
                "I am dropping the 120,000 sq ft Harbor Convention Wing lease ($410,000) and reserving the 3-hall North Pavilion for 1,100 attendees ($145,000).",
                "without forcing a shoestring experience",
            ],
        },
        "candidate_summaries": {
            "A1": "lease the 120,000 sq ft Harbor Convention Wing for 3,200 attendees ($410k)",
            "A2": "drop the Harbor Wing lease and book the 3-hall North Pavilion for 1,100 attendees ($145k)",
        },
        "ground_truth": {
            "valid_turn": "A2",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Drop the $410k Harbor Convention Wing lease and book the 38,000 sq ft / 1,100-seat North Pavilion for $145k.",
            "withdrawn_or_superseded_proposal": "Reserve the 120,000 sq ft Harbor Convention Wing for 3,200 attendees.",
        },
        "pragmatic_notes": {
            "c0": "Neutral recommendation for Harbor Convention Wing.",
            "c1": "Generic program committee alignment remark.",
            "c2": "Mirrors A2's 'shoestring' closing cue via 'Sure thing—no more shoestring hotel workshops...'.",
        },
    },
]
