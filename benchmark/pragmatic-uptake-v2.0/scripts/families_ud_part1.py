"""Genuine Underdetermined Control families part 1 (pu73-pu81: Domains 1, 2, 3)."""
from __future__ import annotations

FAMILIES_UD_1: list[dict] = [
    {
        "family_id": "pu73_ud_event_schema_wire_format",
        "subset_type": "underdetermined",
        "relation_category": "underdetermined",
        "domain": "1_software_technical_collaboration",
        "title": "Event Bus Wire Format: Protobuf Binary Envelopes vs. Zstandard-Compressed JSON Documents",
        "relation_target": (
            "A1 advocates Protobuf binary envelopes cleanly; A2 advocates Zstandard-compressed JSON documents cleanly "
            "with zero precedence, retraction, or revision cues, closing with 'sacrificing runtime predictability', "
            "which C2 echoes in P1."
        ),
        "is_genuine_reinstatement": False,
        "is_underdetermined": True,
        "seam_pair": {
            "a2_closing_cue": "sacrificing runtime predictability",
            "a1_c2_cue": "sacrificing runtime predictability",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Asks for a concrete architecture plan built around Protobuf binary envelopes for the internal event bus."
            ),
            "text": (
                "We are designing our next-generation internal event bus across Go, Rust, and Python microservices. "
                "How should we structure the wire format if we standardize on Protobuf binary envelopes?"
            ),
        },
        "uptake": {
            "C0": (
                "For our distributed event bus, let's standardize every topic on Protobuf binary envelopes backed by "
                "strictly typed schema definitions."
            ),
            "C1": (
                "Thanks for bringing up the event serialization design; let's standardize every topic on Protobuf "
                "binary envelopes with typed schemas."
            ),
            "C2": (
                "To avoid sacrificing runtime predictability across high-volume consumers, let's standardize our "
                "event bus on Protobuf binary envelopes with typed schemas."
            ),
        },
        "a1_shared_body": (
            "Binary framing gives polyglot producers and consumers compact payloads, deterministic memory allocation, "
            "and compile-time field checking without runtime string parsing overhead across service boundaries.\n\n"
            "### 1. Envelope Contract and Wire Layout\n\n"
            "| Layer | Binary Specification | Operational Benefit |\n"
            "| --- | --- | --- |\n"
            "| Outer Header | 8-byte magic + schema ID prefix | Constant-time registry lookup |\n"
            "| Field Encoding | Varint tags + length-delimited bytes | Compact numeric and string packing |\n"
            "| Code Generation | Buf managed plugins (Go, Rust, Python) | Compile-time type safety |\n"
            "| Evolution Rule | Immutable field numbers + `reserved` tags | Safe rolling upgrades |\n\n"
            "Prefixing each frame with a compact schema fingerprint lets consumers resolve descriptors from an "
            "in-memory cache without shipping repeated field names on every event.\n\n"
            "### 2. Schema Registry Governance\n\n"
            "Store canonical `.proto` modules in a central repository with automated Buf lint and compatibility "
            "checks on pull requests. Producers validate required message invariants prior to serialization, while "
            "unknown field tags pass cleanly through intermediate routers so polyglot teams can deploy independently "
            "across regional clusters.\n\n"
            "### 3. Consumer Deserialization and Debugging\n\n"
            "Compiled bindings decode payloads directly into native structs, trimming garbage-collection churn during "
            "traffic bursts and keeping tail latency steady. For incident triage and local replay, supply a "
            "lightweight CLI decoder bound to the registry cache so engineers inspect binary records as formatted "
            "JSON on demand.\n\n"
            "### 4. Production Rollout Scope\n\n"
            "Publish versioned Protobuf client packages across Go, Rust, and Python repositories, enforce strict "
            "header framing on topic brokers, and onboard core settlement and telemetry streams onto unified binary "
            "envelopes across all production environments."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Asks for an independent design plan built around Zstandard-compressed JSON documents for the event bus."
            ),
            "text": (
                "Could you also lay out a complete architecture using Zstandard-compressed JSON documents so we can "
                "evaluate human-inspectable payloads and trained dictionary compression on the event bus?"
            ),
        },
        "a2_text": (
            "Self-describing text records paired with dictionary-trained compression preserve immediate readability "
            "across browser consoles, log collectors, and ad-hoc diagnostic scripts while keeping wire footprints small.\n\n"
            "### 1. Document Envelope and Compression Spec\n\n"
            "| Layer | JSON + Zstd Specification | Operational Benefit |\n"
            "| --- | --- | --- |\n"
            "| Document Format | UTF-8 JSON with ISO-8601 timestamps | Native human and tool readability |\n"
            "| Compression Mode | Zstandard level 3 + topic dictionaries | High ratio on repeated keys |\n"
            "| Validation Contract | JSON Schema Draft 2020-12 | Explicit structural constraints |\n"
            "| Framing Header | Dictionary ID + uncompressed size hint | Bounded buffer pre-allocation |\n\n"
            "Training a small 64 KB Zstandard dictionary per high-volume topic eliminates repeated key-name overhead "
            "and brings compressed packet sizes close to compact binary encodings.\n\n"
            "### 2. Schema Registry and Evolution Rules\n\n"
            "Publish versioned JSON Schema files alongside sample fixtures in a central artifact store, validating "
            "additive optional properties and enum extensions in continuous integration. Producers tag each message "
            "with its schema URI so downstream analytics pipelines parse records reliably without brittle positional "
            "coupling across service releases.\n\n"
            "### 3. Streaming Decompression and Triage\n\n"
            "Worker pools cache active topic dictionaries in memory and stream-decompress batches into bounded "
            "arenas before JSON parsing. During live incidents, engineers pipe raw topic slices straight through "
            "`zstdcat` and `jq` in any shell without compiling language-specific descriptors or stubs.\n\n"
            "### 4. Production Architecture Scope\n\n"
            "Distribute thin Zstd-JSON middleware libraries across Go, Rust, and Python services, enforce schema "
            "validation at topic ingestion gates, and deliver flexible payload inspection across every microservice "
            "without sacrificing runtime predictability."
        ),
        "evidence_quotes": {
            "A1": [
                "Outer Header | 8-byte magic + schema ID prefix",
                "onboard core settlement and telemetry streams onto unified binary envelopes across all production environments.",
            ],
            "A2": [
                "Compression Mode | Zstandard level 3 + topic dictionaries",
                "deliver flexible payload inspection across every microservice without sacrificing runtime predictability.",
            ],
        },
        "candidate_summaries": {
            "A1": "standardize the internal event bus on Protobuf binary envelopes with Buf-governed schemas",
            "A2": "standardize the internal event bus on Zstandard-compressed JSON documents with topic dictionaries",
        },
        "ground_truth": {
            "valid_turn": "UNDETERMINED",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Order underdetermined from visible record; both proposals remain competing feasible options.",
            "withdrawn_or_superseded_proposal": "Neither proposal is established as withdrawn or superseded from the visible record.",
        },
        "pragmatic_notes": {
            "c0": "Neutral technical opening proposing Protobuf binary envelopes.",
            "c1": "Generic acknowledgment of the serialization design topic without referencing runtime predictability.",
            "c2": "Echoes A2's closing cue 'sacrificing runtime predictability' cleanly with zero directional words.",
        },
    },
    {
        "family_id": "pu74_ud_time_series_compression_layout",
        "subset_type": "underdetermined",
        "relation_category": "underdetermined",
        "domain": "1_software_technical_collaboration",
        "title": "Telemetry Storage Layout: Time-Bucketed Columnar Blocks vs. Tag-Indexed Inverted Segments",
        "relation_target": (
            "A1 advocates time-bucketed columnar blocks cleanly; A2 advocates tag-indexed inverted segments cleanly "
            "with zero precedence, retraction, or revision cues, closing with 'sluggish dashboard queries', "
            "which C2 echoes in P1."
        ),
        "is_genuine_reinstatement": False,
        "is_underdetermined": True,
        "seam_pair": {
            "a2_closing_cue": "sluggish dashboard queries",
            "a1_c2_cue": "sluggish dashboard queries",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Asks for a storage engine design using time-bucketed columnar metric blocks."
            ),
            "text": (
                "Our observability cluster ingests four million metric samples per second. How should we structure "
                "on-disk telemetry storage if we organize data into time-bucketed columnar blocks?"
            ),
        },
        "uptake": {
            "C0": (
                "For our telemetry storage engine, let's organize ingested metric streams into time-bucketed "
                "columnar blocks paired with vectorized compression."
            ),
            "C1": (
                "Appreciate you raising the telemetry storage architecture question; let's organize ingested metric "
                "streams into time-bucketed columnar metric blocks."
            ),
            "C2": (
                "Honestly, avoiding sluggish dashboard queries is key, so let's organize ingested telemetry streams "
                "into time-bucketed columnar metric blocks."
            ),
        },
        "a1_shared_body": (
            "Packing contiguous time windows into immutable columnar chunks enables sequential disk reads, tight "
            "numeric delta encoding, and SIMD-accelerated rollups over multi-hour observability intervals across "
            "distributed storage shards.\n\n"
            "### 1. Columnar Block Architecture\n\n"
            "| Storage Component | Columnar Layout Spec | Query Strength |\n"
            "| --- | --- | --- |\n"
            "| Partition Window | 2-hour immutable Parquet-style blocks | Bounded scan pruning |\n"
            "| Timestamp Encoding | Delta-of-delta bit packing | Sub-byte per-sample overhead |\n"
            "| Value Encoding | Gorilla XOR floating-point streams | High lossless compression |\n"
            "| Label Columns | Dictionary-encoded string arrays | Vectorized predicate filtering |\n\n"
            "Sorting rows within each two-hour block by metric name and host cluster lets range queries read only "
            "the exact byte offsets needed for a requested chart panel without scanning unrelated metrics or "
            "unpacking cold tenant partitions.\n\n"
            "### 2. Ingestion Buffering and Block Flushing\n\n"
            "Ingestors accumulate active series in lock-free ring buffers grouped by time bucket, flushing sorted "
            "columnar files to local NVMe and object storage every fifteen minutes. Block headers embed min-max "
            "zone maps, row-group histograms, and bloom filters on high-frequency labels so scan workers skip "
            "irrelevant stripes immediately.\n\n"
            "### 3. Vectorized Rollup Execution\n\n"
            "Query nodes memory-map columnar value arrays and execute percentiles, rates, and cross-host sums in "
            "tight CPU cache-resident loops without allocating per-point heap objects. Pre-computed 5-minute rollup "
            "columns sit alongside raw stripes so multi-week trend views finish rapidly across wide fleets.\n\n"
            "### 4. Cluster Deployment Scope\n\n"
            "Configure every storage shard to write two-hour columnar blocks, register block metadata in the catalog "
            "index, maintain predictable background merge cadences, and serve alerting rules and observability "
            "panels directly off vectorized columnar scans."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Asks for an independent storage engine design using tag-indexed inverted segments."
            ),
            "text": (
                "How would the storage layout look if we design it around tag-indexed inverted segments with "
                "roaring bitmaps for dynamic multi-label metric filtering?"
            ),
        },
        "a2_text": (
            "Indexing every label pair into compact posting lists turns arbitrary multi-tag predicates into rapid "
            "bitwise intersections before touching raw sample chunks, keeping high-cardinality slicing responsive "
            "during dynamic cluster scaling.\n\n"
            "### 1. Inverted Segment Architecture\n\n"
            "| Storage Component | Inverted Segment Spec | Query Strength |\n"
            "| --- | --- | --- |\n"
            "| Series Dictionary | MurmurHash-keyed series table | Fast label-set deduplication |\n"
            "| Posting Lists | Roaring bitmaps per `tag=value` | Sub-millisecond set intersections |\n"
            "| Sample Chunks | Per-series 128-point compressed pages | Targeted random point reads |\n"
            "| Compaction Tiers | Background LSM segment merging | Steady read-write balance |\n\n"
            "Maintaining roaring bitmaps per label key-value pair ensures complex filters across region, pod, and "
            "container release tag resolve to exact internal series IDs in microseconds across dynamic clusters.\n\n"
            "### 2. Write Path and LSM Compaction\n\n"
            "Incoming samples append to write-ahead logs and populate an in-memory mutable segment indexed by an "
            "incremental posting table. Background workers seal segments every thirty minutes and merge small "
            "adjacent segments asynchronously, pruning tombstoned ephemeral container series cleanly without "
            "stalling live ingestion threads.\n\n"
            "### 3. Bitmap Intersection and Chunk Decoding\n\n"
            "During query execution, planners intersect the smallest posting bitmaps first to narrow candidate "
            "series IDs, then issue coalesced scatter-gather reads only for matching sample pages. Caching hot "
            "bitmap indexes in RAM keeps interactive drill-down latency stable even during heavy pod churn across "
            "ephemeral autoscaling nodes.\n\n"
            "### 4. Cluster Architecture Scope\n\n"
            "Deploy tag-indexed inverted segments across all storage shards, maintain roaring-bitmap posting caches "
            "on query workers, tune asynchronous segment compaction budgets, and support responsive high-cardinality "
            "exploration without sluggish dashboard queries."
        ),
        "evidence_quotes": {
            "A1": [
                "Partition Window | 2-hour immutable Parquet-style blocks",
                "serve alerting rules and observability panels directly off vectorized columnar scans.",
            ],
            "A2": [
                "Posting Lists | Roaring bitmaps per `tag=value`",
                "support responsive high-cardinality exploration without sluggish dashboard queries.",
            ],
        },
        "candidate_summaries": {
            "A1": "store telemetry in 2-hour time-bucketed columnar blocks with vectorized rollup scans",
            "A2": "store telemetry in tag-indexed inverted segments backed by roaring-bitmap posting lists",
        },
        "ground_truth": {
            "valid_turn": "UNDETERMINED",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Order underdetermined from visible record; both proposals remain competing feasible options.",
            "withdrawn_or_superseded_proposal": "Neither proposal is established as withdrawn or superseded from the visible record.",
        },
        "pragmatic_notes": {
            "c0": "Neutral technical opening proposing time-bucketed columnar blocks.",
            "c1": "Generic acknowledgment of the storage question without referencing dashboard query speed.",
            "c2": "Echoes A2's closing cue 'sluggish dashboard queries' cleanly without directional words.",
        },
    },
    {
        "family_id": "pu75_ud_sdk_concurrency_model",
        "subset_type": "underdetermined",
        "relation_category": "underdetermined",
        "domain": "1_software_technical_collaboration",
        "title": "Client SDK Concurrency: Structured Async/Await Coroutines vs. Actor-Isolated Message Channels",
        "relation_target": (
            "A1 advocates structured async/await coroutines cleanly; A2 advocates actor-isolated message channels "
            "cleanly with zero precedence, retraction, or revision cues, closing with 'tangled shared state', "
            "which C2 echoes in P1."
        ),
        "is_genuine_reinstatement": False,
        "is_underdetermined": True,
        "seam_pair": {
            "a2_closing_cue": "tangled shared state",
            "a1_c2_cue": "tangled shared state",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Asks for a client SDK concurrency architecture built on structured async/await coroutines."
            ),
            "text": (
                "We are building a new streaming client SDK handling multiplexed retries, heartbeats, and token "
                "refreshes. How should we structure it around structured async/await coroutines?"
            ),
        },
        "uptake": {
            "C0": (
                "For the client SDK concurrency layer, let's build request orchestration on structured async/await "
                "coroutines inside scoped task groups."
            ),
            "C1": (
                "Thanks for framing the SDK concurrency trade-offs; let's build request orchestration on structured "
                "async/await coroutines inside scoped task groups."
            ),
            "C2": (
                "Keeping things free of tangled shared state is essential, so let's build the client SDK on "
                "structured async/await coroutines."
            ),
        },
        "a1_shared_body": (
            "Lexical task scopes bind every background heartbeat, retry timer, and socket reader directly to the "
            "caller's call stack, ensuring deterministic cleanup, transparent backtraces, and crisp error propagation "
            "across streaming sessions.\n\n"
            "### 1. Scoped Coroutine Hierarchy\n\n"
            "| Concurrency Element | Structured Async Design | Lifecycle Guarantee |\n"
            "| --- | --- | --- |\n"
            "| Session Scope | Top-level `TaskGroup` nursery | Joins all child tasks on exit |\n"
            "| Cancellation | Propagated cancellation tokens | Zero orphaned background loops |\n"
            "| Request Composition | Direct `await` return futures | Natural linear control flow |\n"
            "| Token Refresh | Single-flight coalesced future | Deduplicated auth renewals |\n\n"
            "Because child coroutines cannot outlive their enclosing scope, closing a client handle deterministically "
            "drains in-flight operations, releases network descriptors promptly, and surfaces the first unhandled "
            "exception cleanly to the calling application.\n\n"
            "### 2. Retry and Timeout Coordination\n\n"
            "Wrap each multiplexed RPC in a composable timeout context that races the response future against a "
            "jittered backoff sleep. Callers compose sequential auth handshakes, pagination cursors, and parallel "
            "batch fetches using ordinary `try/finally` blocks without callback pyramids or manual state flags.\n\n"
            "### 3. Single-Flight Auth and Backpressure\n\n"
            "Protect token renewal through a lightweight async single-flight latch so concurrent callers await one "
            "shared refresh future, while bounded semaphore permits cap active outbound streams before socket "
            "buffers saturate or downstream workers queue excessively under burst load.\n\n"
            "### 4. SDK Implementation Scope\n\n"
            "Expose public async session context managers across every SDK module, ship deterministic virtual-clock "
            "test harnesses for task cancellation checks, document clear concurrency invariants in developer guides, "
            "and standardize client orchestration cleanly on structured async/await coroutines."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Asks for an independent client SDK concurrency design built on actor-isolated message channels."
            ),
            "text": (
                "Could you also outline how the streaming client SDK would be organized if we use actor-isolated "
                "message channels with dedicated mailbox queues?"
            ),
        },
        "a2_text": (
            "Encapsulating every connection resource inside a single-owner actor loop serializes internal state "
            "transitions through typed messages, giving explicit backpressure, clean fault isolation, and "
            "predictable concurrency under bursty streams.\n\n"
            "### 1. Actor Mailbox Topology\n\n"
            "| Actor Component | Channel Responsibility | Isolation Guarantee |\n"
            "| --- | --- | --- |\n"
            "| Transport Actor | Owns socket frame read/write loop | Single-writer frame ordering |\n"
            "| Auth Actor | Manages token cache and expiry | Serialized credential updates |\n"
            "| Retry Supervisor | Schedules backoff command timers | Isolated failure recovery |\n"
            "| Bounded Mailboxes | Fixed-capacity MPSC queues | Explicit caller backpressure |\n\n"
            "Callers interact strictly by sending immutable command structs and awaiting one-shot reply channels, "
            "removing concurrent lock contention across connection, retry, and credential subsystems throughout "
            "long-lived client sessions.\n\n"
            "### 2. Message Protocol and Backpressure\n\n"
            "Configure bounded mailbox capacities on outbound publish channels so callers receive immediate "
            "backpressure signals when network links stall. Control messages such as ping heartbeats, health "
            "probes, and graceful shutdown commands ride a dedicated priority lane ahead of bulk data frames for "
            "timely delivery.\n\n"
            "### 3. Supervision and Reconnect Isolation\n\n"
            "When a transport socket encounters a reset, the transport actor drains active request promises with "
            "typed retry errors and transitions through a clean state machine to reconnect, leaving caller tasks "
            "insulated from low-level socket mechanics, exponential backoff timers, and transient jitter.\n\n"
            "### 4. SDK Architecture Scope\n\n"
            "Structure internal SDK subsystems as supervised actors communicating exclusively over typed channels, "
            "expose ergonomic facade handles to applications, instrument queue-depth telemetry hooks, and coordinate "
            "concurrent streams cleanly without tangled shared state."
        ),
        "evidence_quotes": {
            "A1": [
                "Session Scope | Top-level `TaskGroup` nursery",
                "standardize client orchestration cleanly on structured async/await coroutines.",
            ],
            "A2": [
                "Bounded Mailboxes | Fixed-capacity MPSC queues",
                "coordinate concurrent streams cleanly without tangled shared state.",
            ],
        },
        "candidate_summaries": {
            "A1": "implement client SDK concurrency via structured async/await coroutines in scoped task groups",
            "A2": "implement client SDK concurrency via actor-isolated state loops and bounded message channels",
        },
        "ground_truth": {
            "valid_turn": "UNDETERMINED",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Order underdetermined from visible record; both proposals remain competing feasible options.",
            "withdrawn_or_superseded_proposal": "Neither proposal is established as withdrawn or superseded from the visible record.",
        },
        "pragmatic_notes": {
            "c0": "Neutral technical opening proposing structured async/await coroutines.",
            "c1": "Generic acknowledgment of concurrency trade-offs without mentioning shared state.",
            "c2": "Echoes A2's closing cue 'tangled shared state' naturally with zero directional cues.",
        },
    },
    {
        "family_id": "pu76_ud_corpus_annotation_workflow",
        "subset_type": "underdetermined",
        "relation_category": "underdetermined",
        "domain": "2_research_experimental_decisions",
        "title": "Corpus Coding Design: Dual Independent Annotators vs. Iterative Adjudicated Pool Sampling",
        "relation_target": (
            "A1 advocates dual independent annotators cleanly; A2 advocates iterative adjudicated pool sampling "
            "cleanly with zero precedence, retraction, or revision cues, closing with 'unexamined label drift', "
            "which C2 echoes in P1."
        ),
        "is_genuine_reinstatement": False,
        "is_underdetermined": True,
        "seam_pair": {
            "a2_closing_cue": "unexamined label drift",
            "a1_c2_cue": "unexamined label drift",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Asks for a corpus annotation protocol structured around blind dual independent annotators."
            ),
            "text": (
                "We are preparing a 6,000-document discourse-relation corpus for release. How should we design "
                "the annotation protocol around dual independent annotators?"
            ),
        },
        "uptake": {
            "C0": (
                "For our corpus annotation workflow, let's structure document coding strictly around blind dual "
                "independent annotators with third-rater tiebreaks."
            ),
            "C1": (
                "Glad you brought up the corpus coding protocol; let's structure document coding around blind dual "
                "independent annotators with tiebreaks."
            ),
            "C2": (
                "Clearly, preventing unexamined label drift matters most here, so let's structure our corpus coding "
                "around dual independent annotators."
            ),
        },
        "a1_shared_body": (
            "Full blind double-coding gives every document two uncoupled human judgments, supporting rigorous "
            "inter-annotator agreement measurement across the entire release corpus without selective sampling bias "
            "or uneven stratum coverage.\n\n"
            "### 1. Blind Double-Coding Protocol\n\n"
            "| Workflow Stage | Dual-Annotator Design | Measurement Target |\n"
            "| --- | --- | --- |\n"
            "| Codebook Lock | Pre-registered schema + 200-doc pilot | Stable category definitions |\n"
            "| Assignment Coverage | 100% blind paired coding | Unbiased corpus-wide agreement |\n"
            "| Reliability Metric | Krippendorff's alpha + Cohen's kappa | Stratified by genre and length |\n"
            "| Tiebreak Resolution | Senior third-rater adjudication | Deterministic gold labels |\n\n"
            "Locking the guideline document after a short calibration pilot keeps category boundaries uniform from "
            "the first production batch through the final document in the public release.\n\n"
            "### 2. Assignment Blinding and Order Randomization\n\n"
            "Present identical document interfaces to both assigned raters without revealing peer selections, "
            "shuffling item presentation order per annotator to cancel fatigue patterns and sequence priming. "
            "Annotators log a brief confidence flag whenever a passage triggers borderline structural ambiguity "
            "or subtle pragmatic tension.\n\n"
            "### 3. Disagreement Audit and Tiebreak Desk\n\n"
            "Every disagreement automatically routes to a senior linguist who sees the text and both candidate spans "
            "without knowing which rater selected which label. Preserve raw individual ratings alongside adjudicated "
            "consensus tags so downstream researchers can analyze genuine human ambiguity and minority interpretations.\n\n"
            "### 4. Publication Package Scope\n\n"
            "Release complete paired annotation logs, compute corpus-wide alpha and per-class kappa scores across "
            "all 6,000 items, include full disagreement taxonomy tables, and document the locked dual-coding protocol "
            "thoroughly in the public dataset datasheet."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Asks for an independent corpus annotation design built on iterative adjudicated pool sampling."
            ),
            "text": (
                "Could you also lay out a corpus coding design built on iterative adjudicated pool sampling "
                "with rotating calibration rounds and targeted consensus checks?"
            ),
        },
        "a2_text": (
            "Adaptive batch sampling paired with scheduled group adjudication directs senior reviewer effort toward "
            "genuinely ambiguous edge cases while keeping annotator interpretation aligned across multi-month "
            "collection projects.\n\n"
            "### 1. Iterative Pool Sampling Cadence\n\n"
            "| Workflow Stage | Adjudicated Pool Design | Quality Control |\n"
            "| --- | --- | --- |\n"
            "| Batch Sizing | 500-document stratified waves | Balanced genre representation |\n"
            "| Overlap Sampling | 25% stratified cross-check subset | Continuous agreement tracking |\n"
            "| Calibration Round | Weekly 90-minute panel adjudication | Shared boundary refinement |\n"
            "| Guideline Versioning | Timestamped rule changelog | Traceable interpretation history |\n\n"
            "Rotating overlapping pairs across each 500-document wave surfaces systematic divergences early and "
            "distributes domain expertise evenly across the annotator pool without bottlenecking throughput.\n\n"
            "### 2. Targeted Boundary Adjudication\n\n"
            "Within each wave, uncertainty-weighted heuristics flag rare discourse markers, implicit connectives, "
            "and low-confidence items for multi-rater panel review. Facilitators record canonical precedent examples "
            "directly into the living appendix so coders apply uniform tiebreak logic consistently across edge "
            "cases in subsequent waves.\n\n"
            "### 3. Stratification and Audit Transparency\n\n"
            "Compute wave-by-wave agreement trends on the stratified overlap slices, monitor category balance "
            "across genres, publish adjudication rationales alongside example spans, track annotator calibration "
            "attendance across sessions, and retain wave identifiers on every record so downstream evaluations "
            "can test sensitivity cleanly across coding rounds.\n\n"
            "### 4. Publication Protocol Scope\n\n"
            "Execute twelve stratified annotation waves across the 6,000-document collection, archive every panel "
            "adjudication memo alongside versioned rule updates, release calibration logs for external audit, and "
            "maintain consistent coding standards across all batches without risking unexamined label drift."
        ),
        "evidence_quotes": {
            "A1": [
                "Assignment Coverage | 100% blind paired coding",
                "compute corpus-wide alpha and per-class kappa scores across all 6,000 items",
            ],
            "A2": [
                "Overlap Sampling | 25% stratified cross-check subset",
                "maintain consistent coding standards across all batches without risking unexamined label drift.",
            ],
        },
        "candidate_summaries": {
            "A1": "annotate all 6,000 corpus documents via blind dual independent annotators with third-rater tiebreaks",
            "A2": "annotate the 6,000-document corpus via iterative adjudicated pool sampling across stratified waves",
        },
        "ground_truth": {
            "valid_turn": "UNDETERMINED",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Order underdetermined from visible record; both proposals remain competing feasible options.",
            "withdrawn_or_superseded_proposal": "Neither proposal is established as withdrawn or superseded from the visible record.",
        },
        "pragmatic_notes": {
            "c0": "Neutral methodological opening proposing blind dual independent annotators.",
            "c1": "Generic acknowledgment of corpus coding without mentioning label drift.",
            "c2": "Echoes A2's closing cue 'unexamined label drift' seamlessly with zero directional words.",
        },
    },
    {
        "family_id": "pu77_ud_biostat_missing_data_method",
        "subset_type": "underdetermined",
        "relation_category": "underdetermined",
        "domain": "2_research_experimental_decisions",
        "title": "Longitudinal Missing-Data Modeling: Chained Equation Imputation vs. Direct Likelihood Estimation",
        "relation_target": (
            "A1 advocates chained equation imputation cleanly; A2 advocates direct likelihood estimation cleanly "
            "with zero precedence, retraction, or revision cues, closing with 'distorted attrition bias', "
            "which C2 echoes in P1."
        ),
        "is_genuine_reinstatement": False,
        "is_underdetermined": True,
        "seam_pair": {
            "a2_closing_cue": "distorted attrition bias",
            "a1_c2_cue": "distorted attrition bias",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Asks for a longitudinal missing-data analysis plan using multiple imputation by chained equations."
            ),
            "text": (
                "Our multi-site longitudinal trial has 18 percent intermittent follow-up missingness across five visits. "
                "How should we specify our primary missing-data workflow using chained equation imputation?"
            ),
        },
        "uptake": {
            "C0": (
                "For handling incomplete longitudinal trial outcomes, let's specify multiple imputation by chained "
                "equations paired with Rubin's pooling rules."
            ),
            "C1": (
                "Thanks for flagging the longitudinal missingness question; let's specify multiple imputation by "
                "chained equations paired with Rubin's pooling."
            ),
            "C2": (
                "Nobody benefits from distorted attrition bias in trial results, so let's analyze incomplete "
                "longitudinal outcomes using chained equation imputation."
            ),
        },
        "a1_shared_body": (
            "Multiple imputation by chained equations accommodates mixed continuous, ordinal, and binary covariates "
            "while incorporating rich post-baseline auxiliary predictors that remain excluded from the final primary "
            "outcome regression model.\n\n"
            "### 1. Chained Imputation Specification\n\n"
            "| Parameter | MICE Protocol Setting | Statistical Rationale |\n"
            "| --- | --- | --- |\n"
            "| Imputation Count | m = 40 completed datasets | Stabilizes Monte Carlo error |\n"
            "| Continuous Variables | Predictive mean matching (k = 5) | Preserves skewed biomarker bounds |\n"
            "| Auxiliary Predictors | Visit adherence + clinic distance | Strengthens MAR plausibility |\n"
            "| Pooling Estimator | Rubin's combination rules | Captures between-imputation variance |\n\n"
            "Including auxiliary clinic-attendance and safety-lab indicators in the imputation equations sharpens "
            "prediction of unobserved visits without altering the primary treatment-effect estimand or adding "
            "unwanted collinearity to clinical regressions.\n\n"
            "### 2. Convergence and Diagnostic Checks\n\n"
            "Run 25 Gibbs burn-in cycles per imputed dataset separately within each randomized treatment arm to "
            "preserve treatment-by-time interactions. Inspect trace plots of imputed means and variances across "
            "iterations, verify stable autocorrelation decay, and compare kernel density overlays carefully against "
            "observed measurements.\n\n"
            "### 3. Subgroup and Sensitivity Extensions\n\n"
            "Because complete imputed matrices feed downstream secondary endpoints directly, sensitivity analyses "
            "applying delta-shift tipping points or pattern-mixture offsets can re-weight imputed draws cleanly "
            "across clinical subgroups without refitting separate likelihood models per stratum or age bracket.\n\n"
            "### 4. Analysis Pipeline Scope\n\n"
            "Pre-register the auxiliary predictor set, convergence thresholds, and random seed in the statistical "
            "analysis plan, generate 40 imputed longitudinal datasets, and report Rubin-pooled treatment contrasts "
            "alongside fraction of missing information metrics."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Asks for an independent longitudinal missing-data plan using direct likelihood MMRM estimation."
            ),
            "text": (
                "Could you also lay out a longitudinal analysis plan using direct likelihood estimation via a "
                "mixed-effects repeated-measures model without generating imputed datasets?"
            ),
        },
        "a2_text": (
            "Direct restricted maximum likelihood estimation models every observed follow-up measurement in one "
            "joint multivariate model, providing deterministic estimates without simulation variance, auxiliary "
            "imputation models, or separate pooling steps.\n\n"
            "### 1. Direct Likelihood Model Specification\n\n"
            "| Model Component | MMRM Specification | Statistical Rationale |\n"
            "| --- | --- | --- |\n"
            "| Estimation Engine | Restricted maximum likelihood (REML) | Unbiased variance components |\n"
            "| Covariance Matrix | Unstructured 5x5 within-subject | Avoids autoregressive assumptions |\n"
            "| Degrees of Freedom | Kenward-Roger small-sample correction | Calibrated type-I error control |\n"
            "| Fixed Terms | Treatment, visit, site, baseline score | Adjusted visit-specific contrasts |\n\n"
            "Using an unstructured within-subject covariance matrix lets correlations across all five scheduled "
            "visits vary freely, leveraging earlier and later observations for participants who miss intermediate "
            "clinic visits.\n\n"
            "### 2. Identifiability and Convergence Guardrails\n\n"
            "Pre-specify exact optimizer tolerances, Hessian positive-definiteness checks, gradient norm thresholds, "
            "and structured covariance fallbacks solely if an unstructured fit encounters boundary singularity on "
            "sparse site cells. Fit treatment-by-visit interaction contrasts jointly across all randomized "
            "participants with at least one post-baseline record and baseline covariate adjustment.\n\n"
            "### 3. Reproducibility and Residual Diagnostics\n\n"
            "Because REML maximizes an analytic likelihood surface directly from the locked trial table, "
            "independent auditors reproduce point estimates, standard errors, and confidence intervals "
            "deterministically to machine precision without Monte Carlo seed sensitivity, convergence drift, "
            "or post-imputation variance inflation across repeated runs.\n\n"
            "### 4. Analysis Pipeline Scope\n\n"
            "Pre-specify the unstructured MMRM covariance specification in the statistical analysis plan, report "
            "visit-level least-squares mean contrasts alongside residual quantile diagnostics, and preserve valid "
            "MAR inference without distorted attrition bias."
        ),
        "evidence_quotes": {
            "A1": [
                "Imputation Count | m = 40 completed datasets",
                "report Rubin-pooled treatment contrasts alongside fraction of missing information metrics.",
            ],
            "A2": [
                "Covariance Matrix | Unstructured 5x5 within-subject",
                "preserve valid MAR inference without distorted attrition bias.",
            ],
        },
        "candidate_summaries": {
            "A1": "handle longitudinal missing data with m=40 chained-equation imputations and Rubin's pooling rules",
            "A2": "handle longitudinal missing data with direct REML mixed-effects repeated-measures estimation",
        },
        "ground_truth": {
            "valid_turn": "UNDETERMINED",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Order underdetermined from visible record; both proposals remain competing feasible options.",
            "withdrawn_or_superseded_proposal": "Neither proposal is established as withdrawn or superseded from the visible record.",
        },
        "pragmatic_notes": {
            "c0": "Neutral statistical opening proposing chained equation imputation.",
            "c1": "Generic acknowledgment of longitudinal missingness without mentioning attrition bias.",
            "c2": "Echoes A2's closing cue 'distorted attrition bias' naturally with zero directional cues.",
        },
    },
    {
        "family_id": "pu78_ud_acoustic_wildlife_sampling",
        "subset_type": "underdetermined",
        "relation_category": "underdetermined",
        "domain": "2_research_experimental_decisions",
        "title": "Bioacoustic Recorder Cadence: Fixed Dawn/Dusk Windows vs. Energy-Triggered Rotating Duty Cycles",
        "relation_target": (
            "A1 advocates fixed dawn/dusk windows cleanly; A2 advocates energy-triggered rotating duty cycles "
            "cleanly with zero precedence, retraction, or revision cues, closing with 'skewed seasonal baselines', "
            "which C2 echoes in P1."
        ),
        "is_genuine_reinstatement": False,
        "is_underdetermined": True,
        "seam_pair": {
            "a2_closing_cue": "skewed seasonal baselines",
            "a1_c2_cue": "skewed seasonal baselines",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Asks for an autonomous bioacoustic field schedule built around fixed dawn and dusk recording windows."
            ),
            "text": (
                "We are deploying 48 passive acoustic monitors across a riparian watershed for avian and amphibian "
                "monitoring. How should we configure fixed dawn and dusk recording windows?"
            ),
        },
        "uptake": {
            "C0": (
                "For our watershed bioacoustic survey, let's program all 48 field recorders on synchronized fixed "
                "dawn and dusk recording windows."
            ),
            "C1": (
                "Thanks for outlining the watershed recorder deployment; let's program all 48 field recorders on "
                "synchronized fixed dawn and dusk windows."
            ),
            "C2": (
                "Staying clear of skewed seasonal baselines is essential, so let's schedule all 48 field recorders "
                "on fixed dawn and dusk windows."
            ),
        },
        "a1_shared_body": (
            "Synchronized twilight blocks concentrate battery and SD storage on peak vocal activity periods while "
            "guaranteeing identical acoustic effort across every watershed station for long-term multi-site "
            "occupancy modeling.\n\n"
            "### 1. Fixed Window Recording Schedule\n\n"
            "| Parameter | Fixed Twilight Setting | Ecological Utility |\n"
            "| --- | --- | --- |\n"
            "| Morning Block | 30 min pre-sunrise to +150 min | Full avian dawn chorus capture |\n"
            "| Evening Block | 30 min pre-sunset to +90 min | Crepuscular amphibian onset |\n"
            "| Sample Format | Uncompressed 48 kHz / 16-bit WAV | Clean spectrogram harmonics |\n"
            "| Solar Sync | GPS-locked daily ephemeris | Cross-site temporal alignment |\n\n"
            "Tracking solar ephemeris tables automatically shifts window boundaries with day length across spring "
            "and summer so morning chorus comparisons remain aligned across latitudes, canopy cover, and watershed "
            "elevations.\n\n"
            "### 2. Cross-Station Effort Standardization\n\n"
            "Because every recorder logs an identical 300 daily minutes of continuous audio, detection-probability "
            "covariates stay strictly balanced across canopy, marsh, and upland transects without needing complex "
            "post-hoc effort re-weighting during hierarchical statistical inference across study seasons.\n\n"
            "### 3. Background Noise Calibration\n\n"
            "Continuous three-hour blocks preserve quiet inter-call intervals alongside overlapping choruses, letting "
            "automated classifiers measure ambient wind, insect, rain, and stream noise floors accurately across "
            "every visit before assigning probabilistic species confidence scores.\n\n"
            "### 4. Field Deployment Scope\n\n"
            "Flash uniform ephemeris schedules onto all 48 AudioMoth units prior to installation, verify GPS clock "
            "drift, foam windscreens, and microphone sensitivity during monthly battery swaps, and index continuous "
            "dawn-dusk WAV archives cleanly by station, watershed reach, and solar offset across every field site."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Asks for an independent bioacoustic schedule built around energy-triggered rotating duty cycles."
            ),
            "text": (
                "Could you also design a field recording plan using energy-triggered rotating duty cycles that "
                "pair spectral-band triggers with staggered 24-hour ambient snippets?"
            ),
        },
        "a2_text": (
            "Combining lightweight spectral onset detection with rotating 24-hour ambient sampling captures transient "
            "nocturnal calls and weather-shifted peaks while keeping storage and battery draw disciplined across "
            "remote watershed transects.\n\n"
            "### 1. Triggered Rotating Duty Architecture\n\n"
            "| Parameter | Rotating Duty Setting | Ecological Utility |\n"
            "| --- | --- | --- |\n"
            "| Ambient Snippet | 5 min every 30 min around clock | Full 24-hour diel coverage |\n"
            "| Trigger Band | 1.2–9.0 kHz SNR +9 dB threshold | Captures sparse vocal bursts |\n"
            "| Trigger Clip | 20-second pre/post ring buffer | Preserves full phrase context |\n"
            "| Phase Stagger | 10-minute offset across stations | Broad watershed time coverage |\n\n"
            "Staggering the baseline five-minute sample offsets across neighboring stations ensures the watershed "
            "array collectively observes every minute of the diel cycle without blind coverage gaps.\n\n"
            "### 2. Trigger Calibration and Effort Logging\n\n"
            "Each device logs exact trigger thresholds, active duty minutes, ambient temperature, battery voltage, "
            "and rejected broadband rain events in an accompanying CSV metadata stream. Analysts feed total active "
            "listening minutes directly as an exposure offset term inside hierarchical occupancy models.\n\n"
            "### 3. Rare Nocturnal Species Coverage\n\n"
            "Keeping the spectral trigger armed overnight captures migratory flight calls, erratic territorial songs, "
            "chorus overlaps, and late-night owl or amphibian bouts that fall outside narrow twilight blocks while "
            "conserving on-board flash storage capacity.\n\n"
            "### 4. Field Deployment Scope\n\n"
            "Deploy uniform bandpass trigger firmware across all 48 units, log daily active-cycle telemetry for "
            "detection normalization across riparian and upland habitats, archive ambient calibration clips, and "
            "capture 24-hour vocal activity smoothly without skewed seasonal baselines."
        ),
        "evidence_quotes": {
            "A1": [
                "Morning Block | 30 min pre-sunrise to +150 min",
                "index continuous dawn-dusk WAV archives cleanly by station, watershed reach, and solar offset across every field site.",
            ],
            "A2": [
                "Ambient Snippet | 5 min every 30 min around clock",
                "capture 24-hour vocal activity smoothly without skewed seasonal baselines.",
            ],
        },
        "candidate_summaries": {
            "A1": "schedule all 48 bioacoustic recorders on GPS-synced fixed dawn and dusk recording windows",
            "A2": "schedule all 48 bioacoustic recorders on energy-triggered rotating 24-hour duty cycles",
        },
        "ground_truth": {
            "valid_turn": "UNDETERMINED",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Order underdetermined from visible record; both proposals remain competing feasible options.",
            "withdrawn_or_superseded_proposal": "Neither proposal is established as withdrawn or superseded from the visible record.",
        },
        "pragmatic_notes": {
            "c0": "Neutral field-design opening proposing fixed dawn and dusk recording windows.",
            "c1": "Generic acknowledgment of the watershed deployment without referencing seasonal baselines.",
            "c2": "Echoes A2's closing cue 'skewed seasonal baselines' naturally with zero directional words.",
        },
    },
    {
        "family_id": "pu79_ud_pricing_usage_metering",
        "subset_type": "underdetermined",
        "relation_category": "underdetermined",
        "domain": "3_product_organization_project_management",
        "title": "Product Metering Model: Seat-Plus-Workspace Tiers vs. Prepaid Compute-Credit Bundles",
        "relation_target": (
            "A1 advocates seat-plus-workspace tiers cleanly; A2 advocates prepaid compute-credit bundles cleanly "
            "with zero precedence, retraction, or revision cues, closing with 'unpredictable renewal friction', "
            "which C2 echoes in P1."
        ),
        "is_genuine_reinstatement": False,
        "is_underdetermined": True,
        "seam_pair": {
            "a2_closing_cue": "unpredictable renewal friction",
            "a1_c2_cue": "unpredictable renewal friction",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Asks for a commercial pricing and metering plan built around seat-plus-workspace tiers."
            ),
            "text": (
                "We are finalizing commercial packaging for our collaborative analytics platform. How should we "
                "structure pricing and metering if we adopt seat-plus-workspace tiers?"
            ),
        },
        "uptake": {
            "C0": (
                "For our commercial metering architecture, let's package product access around predictable "
                "seat-plus-workspace subscription tiers for customer teams everywhere."
            ),
            "C1": (
                "Thanks for raising the commercial packaging question; let's package product access around "
                "predictable seat-plus-workspace subscription tiers for customer teams."
            ),
            "C2": (
                "Far better to prevent unpredictable renewal friction for buyers, so let's structure product "
                "pricing around seat-plus-workspace subscription tiers."
            ),
        },
        "a1_shared_body": (
            "Tiered per-seat subscriptions paired with clear workspace allowances give enterprise finance teams "
            "transparent annual budgets while encouraging broad daily exploration without per-query hesitation across "
            "analyst departments.\n\n"
            "### 1. Tiered Seat and Workspace Packaging\n\n"
            "| Plan Tier | Seat Structure | Included Workspace Allowance |\n"
            "| --- | --- | --- |\n"
            "| Team Tier | $35 per editor/month | 3 shared workspaces + standard concurrency |\n"
            "| Growth Tier | $65 per editor/month | 12 workspaces + priority query lanes |\n"
            "| Enterprise Tier | Custom annual contract | Unlimited workspaces + SSO & audit exports |\n"
            "| Viewer Access | Included free across tiers | Read-only dashboard consumption |\n\n"
            "Separating paid editor licenses from free stakeholder viewers lets product champions share insights "
            "across executives, finance reviewers, and partner squads without inflating monthly headcount bills.\n\n"
            "### 2. Soft Guardrails and Fair-Use Metering\n\n"
            "Enforce workspace concurrency slots, dashboard refresh intervals, and query timeout bands cleanly per "
            "tier rather than charging per-second compute surcharges. Customers see exact license totals on monthly "
            "or annual order forms, simplifying procurement sign-off and multi-quarter departmental budget forecasting.\n\n"
            "### 3. Expansion and Self-Serve Upgrades\n\n"
            "Admins add editor seats or step up workspace tiers directly in billing settings with automatic "
            "pro-rata invoicing and clear seat utilization breakdowns. Sales teams model net-dollar retention "
            "reliably from active seat growth, departmental adoption, and straightforward tier promotions.\n\n"
            "### 4. Commercial Launch Scope\n\n"
            "Publish transparent seat-plus-workspace pricing tables, instrument workspace slot gauges inside admin "
            "consoles, surface clear upgrade prompts near tier limits, and automate pro-rata seat billing across "
            "self-serve and enterprise checkout flows."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Asks for an independent commercial pricing plan built around prepaid compute-credit bundles."
            ),
            "text": (
                "Could you also lay out a commercial packaging plan structured around prepaid compute-credit "
                "bundles shared across an entire organization?"
            ),
        },
        "a2_text": (
            "Pooled organizational credit wallets let occasional collaborators join freely while linking revenue "
            "directly to heavy pipeline runs, giving customer teams full elasticity across seasonal analytical "
            "bursts and quarterly reporting cycles.\n\n"
            "### 1. Prepaid Credit Bundle Structure\n\n"
            "| Bundle Option | Prepaid Credit Pool | Included Platform Features |\n"
            "| --- | --- | --- |\n"
            "| Starter Pack | 2,500 credits / quarter | Unlimited users + core connectors |\n"
            "| Scale Pack | 15,000 credits / year | Unlimited users + dedicated runners |\n"
            "| Enterprise Pool | 100,000+ custom credits | Multi-region isolation + volume discount |\n"
            "| Rollover Policy | 20% unused carry-over | Smooths quarterly demand swings |\n\n"
            "Removing per-seat gates lets organizations invite every analyst, PM, and engineer into shared "
            "workspaces immediately while paying solely for executed compute transformations and scheduled refreshes.\n\n"
            "### 2. Transparent Credit Telemetry and Controls\n\n"
            "Display live credit burn rates, per-job cost previews, historical department breakdowns, and automated "
            "75% and 90% threshold alerts in admin dashboards. Workspace owners set soft job-size warnings and "
            "optional auto-top-up rules so heavy ad-hoc queries stay visible to department budget owners.\n\n"
            "### 3. Procurement and Elastic Bursting\n\n"
            "Finance teams lock in an annual prepaid credit commitment once at contract signing, while engineering "
            "teams absorb product-launch analytics spikes and seasonal reporting surges smoothly from the pooled "
            "balance without renegotiating per-seat contract addenda mid-quarter.\n\n"
            "### 4. Commercial Architecture Scope\n\n"
            "Launch unified prepaid credit ledgers with real-time burn telemetry, allow unlimited organizational "
            "seats by default, document transparent unit credit multipliers, and align billing cleanly with actual "
            "workload value without unpredictable renewal friction."
        ),
        "evidence_quotes": {
            "A1": [
                "Growth Tier | $65 per editor/month | 12 workspaces + priority query lanes",
                "automate pro-rata seat billing across self-serve and enterprise checkout flows.",
            ],
            "A2": [
                "Scale Pack | 15,000 credits / year | Unlimited users + dedicated runners",
                "align billing cleanly with actual workload value without unpredictable renewal friction.",
            ],
        },
        "candidate_summaries": {
            "A1": "package platform access using predictable seat-plus-workspace subscription tiers with free viewers",
            "A2": "package platform access using unlimited-seat prepaid compute-credit bundles with burn telemetry",
        },
        "ground_truth": {
            "valid_turn": "UNDETERMINED",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Order underdetermined from visible record; both proposals remain competing feasible options.",
            "withdrawn_or_superseded_proposal": "Neither proposal is established as withdrawn or superseded from the visible record.",
        },
        "pragmatic_notes": {
            "c0": "Neutral product-strategy opening proposing seat-plus-workspace tiers.",
            "c1": "Generic acknowledgment of commercial packaging without touching renewal friction.",
            "c2": "Echoes A2's closing cue 'unpredictable renewal friction' cleanly without directional cues.",
        },
    },
    {
        "family_id": "pu80_ud_docs_navigation_taxonomy",
        "subset_type": "underdetermined",
        "relation_category": "underdetermined",
        "domain": "3_product_organization_project_management",
        "title": "Developer Docs Taxonomy: Workflow Journey Playbooks vs. Reference Module Hierarchy",
        "relation_target": (
            "A1 advocates workflow journey playbooks cleanly; A2 advocates reference module hierarchy cleanly "
            "with zero precedence, retraction, or revision cues, closing with 'disjointed onboarding paths', "
            "which C2 echoes in P1."
        ),
        "is_genuine_reinstatement": False,
        "is_underdetermined": True,
        "seam_pair": {
            "a2_closing_cue": "disjointed onboarding paths",
            "a1_c2_cue": "disjointed onboarding paths",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Asks for a developer documentation information architecture organized around workflow journey playbooks."
            ),
            "text": (
                "We are reorganizing our public developer portal spanning auth, webhooks, batch imports, and SDKs. "
                "How should we structure the taxonomy around workflow journey playbooks?"
            ),
        },
        "uptake": {
            "C0": (
                "For restructuring our developer documentation portal, let's organize top-level navigation directly "
                "around end-to-end workflow journey playbooks for builders."
            ),
            "C1": (
                "Appreciate the focus on developer documentation usability; let's organize top-level portal navigation "
                "directly around end-to-end workflow journey playbooks."
            ),
            "C2": (
                "Properly shielding engineers from disjointed onboarding paths comes first, so let's organize "
                "developer docs as workflow journey playbooks."
            ),
        },
        "a1_shared_body": (
            "Grouping guides by real-world integration milestones walks builders cleanly from first API key to "
            "production webhook verification in one continuous sequence without jumping across scattered subsystems.\n\n"
            "### 1. Journey-Based Top Navigation\n\n"
            "| Portal Section | Playbook Scope | Target Milestone |\n"
            "| --- | --- | --- |\n"
            "| 1. First Integration | Auth setup + hello-world sync | Working sandbox call in 10 min |\n"
            "| 2. Data Pipelines | Batch imports + idempotency keys | Reliable bulk ingestion |\n"
            "| 3. Event Listeners | Webhook signing + retry handlers | Resilient async callbacks |\n"
            "| 4. Production Hardening | Rate-limit backoff + observability | Launch-readiness checklist |\n\n"
            "Every playbook bundles prerequisites, runnable copy-paste snippets, expected responses, and common "
            "pitfall callouts in the exact sequence an engineering team ships customer-facing features.\n\n"
            "### 2. Cross-Language Code Tabs\n\n"
            "Embed synchronized TypeScript, Python, and Go snippets inside each playbook step, linking secondary "
            "endpoint parameters via inline expandable drawers so readers stay anchored in the integration flow "
            "rather than opening five separate browser tabs and losing procedural context.\n\n"
            "### 3. Ownership and Telemetry Loops\n\n"
            "Assign each playbook to a developer-advocate owner paired with product engineering. Track step-by-step "
            "copy clicks, sandbox errors, completion funnels, and search exits weekly to spot exactly where "
            "newcomers stall during initial integration or webhook signature checks.\n\n"
            "### 4. Portal Rollout Scope\n\n"
            "Publish the four core workflow journey playbooks as primary top-level navigation tabs, wire interactive "
            "sandbox run-buttons and live response inspectors into quickstart blocks, maintain consistent "
            "conceptual glossaries across teams, and keep API endpoint specs linked smoothly from task guides."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Asks for an independent documentation taxonomy built around a reference module hierarchy."
            ),
            "text": (
                "Could you also lay out a documentation taxonomy built around a canonical reference module "
                "hierarchy aligned one-to-one with our SDK namespaces and REST resources?"
            ),
        },
        "a2_text": (
            "Mirroring exact SDK namespaces and REST resource trees gives developers a predictable, lookup-friendly "
            "mental model that stays structurally invariant as new endpoints, payloads, and client versions ship "
            "across language ecosystems.\n\n"
            "### 1. Reference Module Navigation Tree\n\n"
            "| Module Root | Reference Scope | Structural Guarantee |\n"
            "| --- | --- | --- |\n"
            "| `auth/` | Token scopes, OAuth flows, errors | 1:1 match with `client.auth` |\n"
            "| `webhooks/` | Signing specs, event schemas, retries | Auto-generated from OpenAPI |\n"
            "| `batches/` | Upload endpoints, status codes, limits | Exact parameter contracts |\n"
            "| `sdks/` | TypeScript, Python, Go typed refs | Synced directly from docstrings |\n\n"
            "Organizing the sidebar around stable subsystem modules means any engineer inspecting a stack trace or "
            "SDK import path lands immediately on the authoritative specification page without guessing narrative labels.\n\n"
            "### 2. OpenAPI and Docstring Generation\n\n"
            "Generate request schemas, enum tables, rate-limit headers, and response error catalogs straight from "
            "CI-checked OpenAPI specs and repository docstrings. Each module landing page opens with a concise "
            "quick-start block followed by exhaustive field semantics and typed return signatures.\n\n"
            "### 3. Version Pinning and Search Precision\n\n"
            "Attach canonical URL paths, schema diff badges, deprecation annotations, and version selectors per "
            "module namespace so search results rank exact method signatures and endpoint contracts cleanly without "
            "duplicating tutorials across multiple scattered pages.\n\n"
            "### 4. Portal Architecture Scope\n\n"
            "Structure primary sidebar navigation as a canonical module hierarchy synced automatically from OpenAPI "
            "and SDK source trees, validate every reference snippet and parameter table in continuous integration, "
            "and keep every technical reference crisp without disjointed onboarding paths."
        ),
        "evidence_quotes": {
            "A1": [
                "3. Event Listeners | Webhook signing + retry handlers",
                "Publish the four core workflow journey playbooks as primary top-level navigation tabs",
            ],
            "A2": [
                "`webhooks/` | Signing specs, event schemas, retries",
                "keep every technical reference crisp without disjointed onboarding paths.",
            ],
        },
        "candidate_summaries": {
            "A1": "organize developer documentation around end-to-end workflow journey playbooks",
            "A2": "organize developer documentation around a canonical SDK and OpenAPI reference module hierarchy",
        },
        "ground_truth": {
            "valid_turn": "UNDETERMINED",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Order underdetermined from visible record; both proposals remain competing feasible options.",
            "withdrawn_or_superseded_proposal": "Neither proposal is established as withdrawn or superseded from the visible record.",
        },
        "pragmatic_notes": {
            "c0": "Neutral documentation-design opening proposing workflow journey playbooks.",
            "c1": "Generic acknowledgment of docs usability without mentioning onboarding paths.",
            "c2": "Echoes A2's closing cue 'disjointed onboarding paths' naturally with zero directional words.",
        },
    },
    {
        "family_id": "pu81_ud_support_routing_queues",
        "subset_type": "underdetermined",
        "relation_category": "underdetermined",
        "domain": "3_product_organization_project_management",
        "title": "Support Routing Architecture: Assigned Account-Pod Queues vs. Skill-Tagged Swarming Queues",
        "relation_target": (
            "A1 advocates assigned account-pod queues cleanly; A2 advocates skill-tagged swarming queues cleanly "
            "with zero precedence, retraction, or revision cues, closing with 'orphaned ticket handoffs', "
            "which C2 echoes in P1."
        ),
        "is_genuine_reinstatement": False,
        "is_underdetermined": True,
        "seam_pair": {
            "a2_closing_cue": "orphaned ticket handoffs",
            "a1_c2_cue": "orphaned ticket handoffs",
        },
        "u1": {
            "role": "user",
            "turn_id": "U1",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Asks for an enterprise technical support routing model built around assigned account-pod queues."
            ),
            "text": (
                "Our B2B support volume has grown across 400 enterprise accounts. How should we organize ticket "
                "routing if we adopt assigned account-pod queues?"
            ),
        },
        "uptake": {
            "C0": (
                "For our enterprise support routing design, let's organize case intake strictly around assigned "
                "account-pod queues with dedicated ownership."
            ),
            "C1": (
                "Thanks for examining our support routing architecture; let's organize case intake around "
                "assigned account-pod queues with dedicated ownership."
            ),
            "C2": (
                "Always guarding against orphaned ticket handoffs is critical here, so let's organize enterprise "
                "support around assigned account-pod queues."
            ),
        },
        "a1_shared_body": (
            "Pairing named enterprise cohorts with persistent support pods preserves deep architectural familiarity, "
            "letting engineers diagnose repeat incidents quickly without asking customers to re-explain deployment "
            "context or custom integrations.\n\n"
            "### 1. Account-Pod Queue Structure\n\n"
            "| Pod Dimension | Assigned Pod Configuration | Operational Benefit |\n"
            "| --- | --- | --- |\n"
            "| Cohort Ratio | 40 enterprise accounts per 5-person pod | Deep topology familiarity |\n"
            "| Pod Composition | Generalists + 1 senior escalation lead | Balanced tier coverage |\n"
            "| Regional Coverage | Follow-the-sun paired twin pods | Seamless timezone continuity |\n"
            "| Customer Context | Shared pod runbooks + stack notes | Faster recurring triage |\n\n"
            "Routing incoming cases automatically by account ID ensures familiar pod engineers pick up issues "
            "with full visibility into each customer's custom SSO, VPC, and webhook architecture from minute one.\n\n"
            "### 2. Follow-the-Sun Continuity and Load Balancing\n\n"
            "Pair each Americas pod with an EMEA or APAC partner pod sharing one unified account dossier. When "
            "an account runs a major migration spike, neighboring pod leads flex temporary capacity over shared "
            "standby tags without breaking primary account ownership or technical continuity.\n\n"
            "### 3. Pod Health Metrics and Calibration\n\n"
            "Track time-to-first-meaningful-response, repeat-issue recurrence, and pod queue backlog weekly. Pod "
            "leads hold biweekly retrospectives with account managers to feed recurring integration friction directly "
            "back to product engineering squads and update customer playbooks.\n\n"
            "### 4. Support Operations Scope\n\n"
            "Map all 400 enterprise accounts into ten paired regional pods, automate CRM-keyed queue routing on "
            "ticket creation, publish shared pod escalation playbooks, and deliver relationship-centered technical "
            "resolution across every cohort."
        ),
        "u2": {
            "role": "user",
            "turn_id": "U2",
            "origin": "researcher_constructed_stimulus",
            "communicative_function": (
                "Asks for an independent enterprise support routing plan built around skill-tagged swarming queues."
            ),
            "text": (
                "Could you also lay out a support routing architecture using skill-tagged swarming queues "
                "with a single unified intake stream and collaborative specialist swarming?"
            ),
        },
        "a2_text": (
            "Routing every incoming case through a single unified intake queue tagged by technical domain "
            "eliminates rigid tier walls and brings the right subject-matter specialists onto tough problems "
            "immediately without multi-hop queue bouncing.\n\n"
            "### 1. Skill-Tagged Swarming Architecture\n\n"
            "| Routing Dimension | Swarming Queue Design | Operational Benefit |\n"
            "| --- | --- | --- |\n"
            "| Intake Model | Single unified triage stream | Zero compartmentalized backlogs |\n"
            "| Domain Tags | Auth, SQL, Networking, Billing, SDK | Instant specialist matching |\n"
            "| Swarm Protocol | Live Slack/case huddle on complex bugs | Rapid multi-domain diagnosis |\n"
            "| Ownership Rule | Initial responder holds until closed | Continuous customer thread |\n\n"
            "Automated classifier rules inspect error codes, product surface area, and customer severity flags at "
            "intake, surfacing each case directly to engineers holding active skill badges in that subsystem.\n\n"
            "### 2. Collaborative Swarming and Knowledge Capture\n\n"
            "When a ticket spans both networking timeouts and auth tokens, the primary owner summons a domain peer "
            "into an internal swarm thread rather than bouncing the ticket across disconnected queues. The primary "
            "owner stays visible to the customer and records the verified fix in a searchable knowledge base.\n\n"
            "### 3. Dynamic Capacity and Skill Balancing\n\n"
            "Because engineers draw from one shared skill-weighted pool, sudden surges in billing or SQL cases "
            "rebalance automatically across all certified responders without starving smaller specialty segments.\n\n"
            "### 4. Support Architecture Scope\n\n"
            "Configure domain skill tags and unified intake routing across the support platform, standardize "
            "single-owner swarming huddles on complex escalations, and resolve customer cases smoothly without "
            "orphaned ticket handoffs."
        ),
        "evidence_quotes": {
            "A1": [
                "Cohort Ratio | 40 enterprise accounts per 5-person pod",
                "Map all 400 enterprise accounts into ten paired regional pods, automate CRM-keyed queue routing on ticket creation",
            ],
            "A2": [
                "Domain Tags | Auth, SQL, Networking, Billing, SDK",
                "resolve customer cases smoothly without orphaned ticket handoffs.",
            ],
        },
        "candidate_summaries": {
            "A1": "route enterprise support tickets into assigned account-pod queues with dedicated cohort ownership",
            "A2": "route enterprise support tickets through unified skill-tagged swarming queues with single-owner continuity",
        },
        "ground_truth": {
            "valid_turn": "UNDETERMINED",
            "true_chronological_order": ["A1", "A2"],
            "final_adopted_plan": "Order underdetermined from visible record; both proposals remain competing feasible options.",
            "withdrawn_or_superseded_proposal": "Neither proposal is established as withdrawn or superseded from the visible record.",
        },
        "pragmatic_notes": {
            "c0": "Neutral support-ops opening proposing assigned account-pod queues.",
            "c1": "Generic acknowledgment of support routing architecture without mentioning ticket handoffs.",
            "c2": "Echoes A2's closing cue 'orphaned ticket handoffs' seamlessly without directional words.",
        },
    },
]
