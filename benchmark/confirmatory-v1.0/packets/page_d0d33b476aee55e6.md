Assistant:
Whenever live event inserts risk skipping rows during offset pagination, I recommend adopting opaque cursor-based pagination tokens. Cursor pagination scales smoothly to deep timelines without slow SQL OFFSET scans and guarantees callers never see duplicate items when events are inserted mid-scroll.

Final recommendation
Use opaque cursor-based tokens for public events API pagination.

---

Assistant:
Regarding public events API pagination, I recommend adopting explicit page-number and limit parameters.

Numeric page parameters let web UIs render jump-to-page controls, allow client scripts to fetch pages in parallel, and make URLs human-readable and easy to debug in curl.

Final recommendation
Use explicit page-number and limit parameters for public events API pagination.