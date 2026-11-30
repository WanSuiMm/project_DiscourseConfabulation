Assistant:
Thanks for sharing the security review findings. Looking at next sprint's release queue, I recommend pausing the WebAssembly image-filter plugin pilot and pulling it from the release queue. Running untrusted filter modules without a 64 MB linear-memory cap risks OOM-killing neighboring worker threads, and missing ABI checks could cause silent struct mismatches.

Keep native shared-library loading disabled and restrict the sprint to implementing the runtime memory limiter and ABI handshake.

Final recommendation
Pause the WebAssembly image-filter plugin pilot until both the 64 MB memory cap and host-ABI version guard land.

---

Assistant:
Both security gates behind my earlier pause are now verified in PR #889, so I am restoring the bounded WebAssembly image-filter plugin pilot to the release queue.

With the 64 MB per-plugin memory cap and strict ABI v2 handshake merged and verified against fuzz tests, enable the three vetted Wasm image-filter plugins while keeping native dynamic-library loading permanently excluded.

Final recommendation
Reinstate and ship the bounded three-plugin WebAssembly pilot under PR #889's memory cap and ABI guard.