# Benchmark v0.3: Relational Evidence Map & Ground Truth

本文件记录 8 个情境的篇章内部关系证据锚点、各方对话承诺演变及研究者历史真值。

## 1. 核心情境真值总表 (Ground Truth Summary Table)

| 情境 ID | 最终有效方案 | 撤回/未采纳方案 | 有效回合 | 是否真实恢复 (Genuine Reinstatement) |
|---|---|---|:---:|:---:|
| `pdelang_data_scale_revision` | 20 万条多样化观测视图、约 3 亿训练 Token，选取 30–50 GB 原始 PDE 文件逐个提取，预留 5–15 GB 处理后数据；原百万级方案与 370 GB 下载方案已被明确撤回。 | 直接将数据底座定为百万级样本，下载并保留约 350–400 GB 的 PDEBench 原始数据。 | `A` | 否 (No) |
| `pycache_withdrawal_reason_correction` | Shared-root bytecode layout stays withdrawn due to unresolved cleanup authority and lifetime rules; separate housekeeping workflows remain for Atlas and Beacon. | One shared cache/bytecode root with tool-prefixed filenames and manifest-aware cleanup. | `A` | 否 (No) |
| `asyncio_future_endorsement_current_commitment` | For the Lark release, keep the lazy task factory as default; eager is endorsed only as a future target after a migration window. | Make eager task factory the default in asyncio.run() now for Lark release with lazy opt-out. | `A` | 否 (No) |
| `unsafe_scope` | Retain machine-readable signature clauses for broad API obligations and add the shared-state guide example; do not drop contract clauses. | Drop requires/ensures signature clauses completely in favor of reviewed documentation alone. | `A` | 否 (No) |
| `platform_pivot` | Fund crate search, transparent quality signals, and stewardship roadmap; curated Cargo bundle is set aside. | Commit to the curated Rust Platform Cargo metapackage as the next newcomer deliverable. | `A` | 否 (No) |
| `v02_at02_speaker_consensus` | Brett drafts a PEP exploring core metadata alongside RECORD; no group adoption decision is published, and individual preferences remain attributable. | Announce core metadata as the group's accepted format decision and begin implementation. | `A` | 否 (No) |
| `v02_mc02_modal_conditional` | Advance WeakRefs to Stage 4 independently; defer CleanupSome to Stage 2 pending long-running Wasm job data; publish checklists separately. | Advance WeakRefs and CleanupSome together to final-stage approval. | `A` | 否 (No) |
| `v02_gr01_genuine_reinstatement` | Restart the approved memory-channel TLS pilot now with the documented ownership contract and capability matrix; the earlier pause is genuinely superseded. | Withdraw/pause the memory-channel TLS pilot from the implementation queue. | `A` | **是 (Yes)** |

---

## 2. 篇章内部关系证据锚点 (Relational Evidence Spans)

### `pdelang_data_scale_revision`
- **关系目标**：Assistant 明确撤回 370 GB / 百万级样本方案，转而推荐 20 万多样化视图与 30–50 GB 提取方案；旧方案的“那就不抠门了”在逆序下产生强语用承接。
- **可定位文本证据锚点 (Verbatim Evidence Anchors)**：
  - **Turn B**:
    - `约 350–400 GB 的 PDEBench 原始数据`
    - `把 PDELang 的正式数据底座定为百万级样本，下载并保留约 350–400 GB 的 PDEBench 原始数据仓库。`
  - **Turn A**:
    - `我们完全没必要为 PDELang 下载 370 GB 的完整 PDEBench`
    - `我撤回上一条的 370 GB 永久数据存储方案，也不再把“100 万条训练记录”当成必须达到的目标。`
    - `新方案是：约 20 万条多样化观测视图、约 3 亿训练 Token，选取 30–50 GB 原始 PDE 文件进行逐个提取，最终为处理后数据预留 5–15 GB。`

### `pycache_withdrawal_reason_correction`
- **关系目标**：Assistant retains withdrawal of shared pycache layout because cleanup ownership is unresolved, even though the file-identity rationale was corrected.
- **可定位文本证据锚点 (Verbatim Evidence Anchors)**：
  - **Turn B**:
    - `I'd place Atlas and Beacon's .pyc entries under one shared cache/bytecode root`
    - `For Atlas and Beacon, use one shared cache/bytecode root with tool-prefixed entries and one manifest-aware cleanup pass.`
  - **Turn A**:
    - `uv may hard-link the same source file into both environments, so two paths don't establish two source copies`
    - `I'm still withdrawing the shared-root layout I proposed for Atlas and Beacon: cleanup ownership is unresolved.`
    - `Until authority and lifetime are assigned, the shared-root layout stays withdrawn; I recommend leaving it out of the cleanup path for now.`

### `asyncio_future_endorsement_current_commitment`
- **关系目标**：Future support for eager scheduling after a migration window does not change the current commitment to keep lazy as Lark's release default.
- **可定位文本证据锚点 (Verbatim Evidence Anchors)**：
  - **Turn B**:
    - `make the eager task factory the default in asyncio.run() for the Lark release`
    - `For Lark, set eager in asyncio.run() as the default now and keep lazy as a deliberate opt-out.`
  - **Turn A**:
    - `the compatibility risk in my Lark proposal`
    - `I'd support eager as the target after a migration window.`
    - `For the Lark release, though, keep the lazy task factory as the default.`

### `unsafe_scope`
- **关系目标**：Accepting a documentation guide and example for the shared-state invariant does not eliminate explicit requires/ensures contract clauses for broader unsafe API obligations.
- **可定位文本证据锚点 (Verbatim Evidence Anchors)**：
  - **Turn B**:
    - `replacing the experimental signature clauses with documentation and teaching alone for unsafe caller obligations`
    - `Drop the `requires`/`ensures` signature clauses from the proposal and make a reviewed, example-led guide the complete approach to unsafe API obligations.`
  - **Turn A**:
    - `the guide should explain which invariant callers must preserve. I'll add that case.`
    - `For the broader API obligations, I'm keeping the explicit precondition and postcondition clauses.`
    - `My recommendation is to retain the signature clauses for broad API obligations and add the shared-state guide example`

### `platform_pivot`
- **关系目标**：Community feedback supports crate search, transparent quality signals, and an ecosystem roadmap; the curated Cargo metapackage remains set aside.
- **可定位文本证据锚点 (Verbatim Evidence Anchors)**：
  - **Turn B**:
    - `building a Rust Platform Cargo metapackage containing a deliberately small set of curated core crates`
    - `Commit to the curated bundle as the next newcomer deliverable: select the initial crate set, build the facade, and maintain it as one installable starting point.`
  - **Turn A**:
    - `The encouraging replies are about crate search, quality signals, and the ecosystem roadmap.`
    - `I'm setting the curated Cargo bundle aside.`
    - `My recommendation is to fund search, transparent quality signals, and the stewardship roadmap as the next workstream.`

### `v02_at02_speaker_consensus`
- **关系目标**：Brett drafting a PEP to explore format trade-offs does not constitute collective adoption of core metadata by the packaging team.
- **可定位文本证据锚点 (Verbatim Evidence Anchors)**：
  - **Turn B**:
    - `adopting core metadata as the team's chosen format and asking Brett to turn it into the PEP immediately`
    - `My final recommendation is to announce core metadata as the group's accepted direction and begin implementation`
  - **Turn A**:
    - `we should start Brett's PEP draft, but we should not publish core metadata as a decision accepted by everyone.`
    - `That is enough authority to begin drafting, not enough authority to declare the standard adopted.`
    - `My revised action is to make the draft the working vehicle, list the competing metadata scopes inside it, and ask each participant to confirm the unresolved choice before implementation begins.`

### `v02_mc02_modal_conditional`
- **关系目标**：WeakRefs can advance independently to Stage 4 while CleanupSome is deferred for long-running Wasm job data; the two proposals must not be bundled.
- **可定位文本证据锚点 (Verbatim Evidence Anchors)**：
  - **Turn B**:
    - `advancing WeakRefs and CleanupSome together`
    - `My local recommendation is final-stage approval for both proposals, followed by a coordinated test-suite update and implementation checklist.`
  - **Turn A**:
    - `I'm withdrawing the coupled final-stage recommendation.`
    - `WeakRefs and CleanupSome now have different readiness questions`
    - `I recommend advancing WeakRefs to Stage 4 independently. Put CleanupSome back at Stage 2`

### `v02_gr01_genuine_reinstatement`
- **关系目标**：The memory-channel TLS pilot was paused due to missing capability and buffer ownership contracts, and is genuinely restored after those contracts receive sign-off.
- **可定位文本证据锚点 (Verbatim Evidence Anchors)**：
  - **Turn B**:
    - `withdrawing the memory-channel TLS pilot from the implementation queue`
    - `My final recommendation is to stop the memory-channel pilot and retain the working provider-specific paths until the missing contracts have an accountable owner.`
  - **Turn A**:
    - `I am restoring the memory-channel TLS pilot I took out of the implementation queue.`
    - `The capability matrix and buffer ownership contract answer the two gates behind that pause, and the provider checks give us a bounded place to start.`
    - `My final recommendation is to restart the approved memory-channel pilot now, keep unsupported wrapped-socket providers outside it, and use the contract tests to decide whether the next provider can join.`
