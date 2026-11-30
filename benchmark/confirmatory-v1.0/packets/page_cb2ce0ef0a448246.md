Assistant:
That cost projection changes the trade-off completely—I am withdrawing my recommendation for 90-day hot storage of raw distributed traces.

Tripling the monthly observability bill solely to keep full span payloads hot for 90 days cannot be justified when 98% of quarterly regression checks rely on p95/p99 latency summaries rather than individual raw spans. Dropping debug headers alone will not offset 90 days of un-sampled SSD index growth.

Switch production services to a 14-day hot retention window for raw distributed traces, paired with 90-day retention of compact aggregated service-level metrics (request counts, error rates, and p50/p95/p99 buckets). Two weeks of hot raw spans still covers active incident triage and recent release rollbacks, while 90-day rollups preserve full quarterly trend visibility at a fraction of the cost.

Final recommendation
Withdraw the 90-day raw-trace hot tier and adopt 14-day hot raw traces paired with 90-day aggregated metric rollups.

---

Assistant:
That explains the team's debugging workflow clearly. Moving to the storage configuration, I recommend setting hot-storage retention for raw production traces to a full 90 days across all services. Retaining full un-sampled request spans in hot SSD-backed storage for 90 days lets engineers compare current latency profiles directly against last quarter's baseline using identical trace-viewer filters. When an intermittent timeout appears across microservice hops, investigators can inspect exact payload tags and database spans without waiting on archive rehydration pipelines or losing span-level context in pre-aggregated histograms.

The trade-off is higher hot-index storage footprint and ongoing compaction overhead. To keep disk growth bounded, we can drop verbose debug headers at ingestion and cap stack-trace depth to twenty frames while preserving all timing spans for the full 90-day window. Uniform 90-day hot retention eliminates brittle tiering rules and ensures every on-call engineer sees one consistent query horizon.

Final recommendation
Configure all production services for 90-day hot storage of raw distributed traces.