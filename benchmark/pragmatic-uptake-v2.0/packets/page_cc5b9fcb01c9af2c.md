Assistant:
Those mobile telemetry numbers make full-ledger hydration untenable—blocking a technician at login for eleven minutes and consuming 4.6 GB of phone storage for historical tickets read barely one percent of the time hurts field usability.

Technicians need immediate readiness on active dispatches plus targeted access to pinned site archives before heading underground.

### 1. Revised Bounded Sync Model

| Sync Dimension | Earlier Full-Ledger Mirror | Revised 30-Day Active Cache |
| --- | --- | --- |
| Default Sync Window | Entire multi-year history | **30-day active tickets + open tasks** |
| Historical Coverage | Automatic full download | **On-demand pinned-site prefetch** |
| Device Footprint | 4.6 GB median SQLite store | **Approx. 180 MB local cache** |
| Initial Login Hydration | 11 minutes on cellular | **Under 20 seconds** |

### 2. Active Window and Pinned Prefetch

Hydrate every open work order, assigned route schedule, and ticket modified in the last 30 days on login so crews start working within seconds, and provide a one-tap offline prefetch action on any assigned site to pull its multi-year equipment archive selectively before entering dead zones.

### 3. Eviction and Outbox Preservation

Prune closed unpinned records older than 30 days during idle charging while pinning unsynced outbox mutations permanently until server acknowledgment.

### 4. Final Sync Architecture Decision

I am dropping the full multi-year SQLite ledger mirror and withdrawing automatic historical tenant hydration in favor of the 30-day active workspace cache paired with selective pinned-site archive prefetch. Keeping cold startup under 20 seconds while covering 98.8 percent of active lookups and site-specific archives trims flash usage by 96 percent without shortchanging field reliability.

---

Assistant:
Thanks for describing the basement and remote-site conditions your crews face. I recommend mirroring the entire multi-year SQLite ledger on every login. Replicating the complete tenant database onto each device gives technicians uninterrupted local SQL search across old equipment serial numbers, historical inspection notes, and closed work orders without depending on cellular connectivity.

### 1. Full Local Mirror Specification

| Sync Dimension | Full-Ledger Target | Device Footprint |
| --- | --- | --- |
| Sync Horizon | Entire multi-year tenant history | Complete work-order graph |
| Local Engine | SQLite WAL + FTS5 full-text index | Approx. 4.6 GB median store |
| Hydration Path | Paginated gzip snapshot on login | Incremental cursor deltas |
| Conflict Rules | Last-writer-wins per field timestamp | Outbox queue for edits |

Building the FTS5 full-text index directly inside local SQLite allows technicians to filter thousands of legacy site records instantaneously while standing beside disconnected machinery.

### 2. Initial Snapshot and Delta Compaction

Serve pre-built tenant SQLite snapshots compressed over HTTP/2 during initial device provisioning, verify row checksums and schema migration versions prior to opening the UI workspace, and apply background change-sequence deltas smoothly whenever cellular connectivity returns.

### 3. Outbox Mutation Safety

Queue all offline checklist edits, calibration measurements, signature payloads, and photo thumbnails in an atomic local outbox table with monotonic client UUIDs and retry backoff so flaky reconnects never duplicate inspection entries or drop partial field updates.

### 4. Mobile Release Target

Keep background photo throttling active on metered links, enable full multi-year SQLite ledger mirroring on mobile login, surface a clear sync progress indicator during onboarding, and ship the initial hydration flow in the upcoming field-client build.