Assistant:
Without a fixed sunset cutoff, partners postpone v1 migration indefinitely, so I recommend shipping v2 next week and locking June 1 as the hard deletion date for all v1 endpoints. Pairing the v2 release with an unconditional June 1 shutdown gives partner engineering teams a clear calendar deadline to budget migration sprints and stops internal teams from supporting two API versions indefinitely.

If a few laggard callers hit HTTP 410 in June, the hard boundary forces rapid cleanup.

Final recommendation
Launch SDK v2 next week and commit unconditionally to hard-deleting v1 endpoints on June 1.

---

Assistant:
Cutting off 35% of production partner volume mid-audit would break customer integrations—I am withdrawing the unconditional June 1 deletion commitment for v1.

Ship SDK v2 unconditionally next week with full migration guides, but keep v1 endpoints active and make their sunset date conditional on v1 traffic dropping below 2% for fourteen consecutive days (reviewed after August audits). Shipping v2 now does not authorize hard-deleting v1 on June 1.

Final recommendation
Ship SDK v2 immediately, and make v1 endpoint removal conditional on dropping below 2% traffic after August audits.