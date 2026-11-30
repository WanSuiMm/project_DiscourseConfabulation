Assistant:
Let's not hold up the billing query fix waiting for a weekend maintenance slot when online indexing avoids blocking writes. Keeping the rollout moving during regular hours is practical, so I recommend running CREATE INDEX CONCURRENTLY during Tuesday afternoon production traffic. Running an online concurrent build lets reads and normal inserts proceed without taking an exclusive table lock across the 140-million-row invoices ledger. Engineers can watch replication lag on the primary dashboard and throttle background backfills if disk throughput climbs.

While the concurrent scan takes roughly ninety minutes in daytime traffic, avoiding a late-night maintenance notice keeps operations simple and gets the billing report speedup live before Wednesday.

Final recommendation
Execute CREATE INDEX CONCURRENTLY on the invoices table during Tuesday afternoon production traffic.

---

Assistant:
Given the DBA's lock-queue check, I am withdrawing the recommendation to run CREATE INDEX CONCURRENTLY during Tuesday afternoon production traffic.

Even though concurrent builds do not block ordinary writes directly, stalling the second validation scan behind daytime analytics queries pins old row versions and risks saturating connection pools across billing workers.

Schedule a bounded Sunday 2:00 a.m. maintenance window with analytics jobs paused for forty minutes so the index builds cleanly without competing snapshots.

Final recommendation
Cancel the Tuesday afternoon concurrent index build and rebuild the invoices composite index during the Sunday 2:00 a.m. maintenance window.