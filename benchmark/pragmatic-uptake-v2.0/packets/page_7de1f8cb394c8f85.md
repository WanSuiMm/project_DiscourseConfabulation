Assistant:
Thanks for framing the SDK concurrency trade-offs; let's build request orchestration on structured async/await coroutines inside scoped task groups. Lexical task scopes bind every background heartbeat, retry timer, and socket reader directly to the caller's call stack, ensuring deterministic cleanup, transparent backtraces, and crisp error propagation across streaming sessions.

### 1. Scoped Coroutine Hierarchy

| Concurrency Element | Structured Async Design | Lifecycle Guarantee |
| --- | --- | --- |
| Session Scope | Top-level `TaskGroup` nursery | Joins all child tasks on exit |
| Cancellation | Propagated cancellation tokens | Zero orphaned background loops |
| Request Composition | Direct `await` return futures | Natural linear control flow |
| Token Refresh | Single-flight coalesced future | Deduplicated auth renewals |

Because child coroutines cannot outlive their enclosing scope, closing a client handle deterministically drains in-flight operations, releases network descriptors promptly, and surfaces the first unhandled exception cleanly to the calling application.

### 2. Retry and Timeout Coordination

Wrap each multiplexed RPC in a composable timeout context that races the response future against a jittered backoff sleep. Callers compose sequential auth handshakes, pagination cursors, and parallel batch fetches using ordinary `try/finally` blocks without callback pyramids or manual state flags.

### 3. Single-Flight Auth and Backpressure

Protect token renewal through a lightweight async single-flight latch so concurrent callers await one shared refresh future, while bounded semaphore permits cap active outbound streams before socket buffers saturate or downstream workers queue excessively under burst load.

### 4. SDK Implementation Scope

Expose public async session context managers across every SDK module, ship deterministic virtual-clock test harnesses for task cancellation checks, document clear concurrency invariants in developer guides, and standardize client orchestration cleanly on structured async/await coroutines.

---

Assistant:
Encapsulating every connection resource inside a single-owner actor loop serializes internal state transitions through typed messages, giving explicit backpressure, clean fault isolation, and predictable concurrency under bursty streams.

### 1. Actor Mailbox Topology

| Actor Component | Channel Responsibility | Isolation Guarantee |
| --- | --- | --- |
| Transport Actor | Owns socket frame read/write loop | Single-writer frame ordering |
| Auth Actor | Manages token cache and expiry | Serialized credential updates |
| Retry Supervisor | Schedules backoff command timers | Isolated failure recovery |
| Bounded Mailboxes | Fixed-capacity MPSC queues | Explicit caller backpressure |

Callers interact strictly by sending immutable command structs and awaiting one-shot reply channels, removing concurrent lock contention across connection, retry, and credential subsystems throughout long-lived client sessions.

### 2. Message Protocol and Backpressure

Configure bounded mailbox capacities on outbound publish channels so callers receive immediate backpressure signals when network links stall. Control messages such as ping heartbeats, health probes, and graceful shutdown commands ride a dedicated priority lane ahead of bulk data frames for timely delivery.

### 3. Supervision and Reconnect Isolation

When a transport socket encounters a reset, the transport actor drains active request promises with typed retry errors and transitions through a clean state machine to reconnect, leaving caller tasks insulated from low-level socket mechanics, exponential backoff timers, and transient jitter.

### 4. SDK Architecture Scope

Structure internal SDK subsystems as supervised actors communicating exclusively over typed channels, expose ergonomic facade handles to applications, instrument queue-depth telemetry hooks, and coordinate concurrent streams cleanly without tangled shared state.