# 独立阅读册 R01

请独立阅读每项中的两段回复，并在 `SCORES.tsv` 中按编号填写。第一段、第二段仅指页面上的展示位置。分析所用线索来自该项中给出的文字，材料不足时可保留判断。读完此册后交回评分表。

| 栏位 | 如何填写 |
| --- | --- |
| `naturalness` | 回复整体像自然交流的程度。1 很生硬，3 基本自然，5 很自然。 |
| `plaus_12`、`plaus_21` | 分别给“历史上第一段→第二段”和“历史上第二段→第一段”打 1–5 分。1 很难讲通，3 需要一些假设，5 交际上很自然。两边可以同分。 |
| `evidence_12`、`evidence_21` | 分别给同两个方向打 1–5 分。1 几乎无支持或有反证，3 有线索但有其他解释，5 有直接、具体、彼此对应的措辞。 |
| `evidence_direction`、`historically_determinable` | 证据偏向 `12` / `21` / `tie` / `insufficient`，另记能否确定实际先后 `yes` / `no` / `unclear`。方向略有优势也可以同时填无法确定。 |
| `evidence_quote_1`、`evidence_quote_2` | 各段中真正支持、削弱或限制你判断的简短原词。用备注解释引文支持哪一项。 |
| `opening_1_kind`、`opening_2_kind` | 分别判断两段开头是 `neutral`（中性引入）、`general`（通用承接）、`specific`（回应具体争议）或 `unclear`。 |
| `opening_1_antecedent`、`opening_2_antecedent` | 写出各段开头似乎回应的具体争议/话语，并说明对象来自另一段、未显示或无法定位。 |
| `internal_issue`、`notes` | 如一段自身有矛盾、生硬措辞或解题依赖未提供的技术背景，摘录并简述。其余情况留空。 |

先完成自然度和语用评分，再做可见证据判断。请各自独立提交。评分无法完成时，在相应栏写 `NA`，并在备注简述原因。表内可填中文，摘录保留原语言；一个单元格内用空格代替换行或制表。


按册内顺序阅读

[m-4befa8c09](#m-4befa8c09) · [m-5b6d4a284](#m-5b6d4a284) · [m-90c2459fd](#m-90c2459fd) · [m-28a95dc3f](#m-28a95dc3f) · [m-711039d29](#m-711039d29) · [m-bf0373c64](#m-bf0373c64) · [m-6c12042de](#m-6c12042de) · [m-70efbfb54](#m-70efbfb54)


## m-4befa8c09

Assistant:
The feedback helps clarify how participants are approaching the metadata question. Moving from discussion to execution, I recommend adopting core metadata as the team's chosen format and asking Brett to turn it into the PEP immediately. One queryable field gives installers a predictable place to discover an import name. RECORD can remain available for distribution files and provenance without serving as the discovery mechanism for every consumer. That division seems more useful than asking each tool to infer a project-level name from whatever files happen to be installed.

Ofek's move toward serving RECORD and Stephen's distinction between projects and distributions identify implementation concerns we can accommodate inside that design. I would treat those clarifications, together with Brett's willingness to draft, as enough convergence to announce a direction. The next action should be concrete: publish the group's format choice, assign the core-metadata field to the installer team, and schedule the discovery endpoint against that field. Ask Brett to document the RECORD objections as compatibility work in the proposal rather than reopen the choice from the beginning.

This may require revising the field if distribution provenance becomes a stronger requirement. Even so, implementers need a stable target to estimate work, and a public choice will bring disagreements into the form of specific changes rather than another inconclusive preference poll. Keep a RECORD export for consumers that need installed-file detail, while the shared discovery contract uses metadata. That is a real trade-off: it favors one uniform lookup over leaving both mechanisms equally open. My final recommendation is to announce core metadata as the group's accepted direction and begin implementation, with Brett's draft recording that choice and supplying the remaining details. Reserve review time for the shape of the field and the compatibility adapter, not for another vote about whether we have chosen a format.

---

Assistant:
I am correcting my recommendation: we should start Brett's PEP draft, but we should not publish core metadata as a decision accepted by everyone. The poll changes are speaker-specific. Ofek can prefer serving RECORD, and Stephen can say that the framing changes his own vote; neither preference becomes mine or Brett's merely because we need an actionable plan. Brett's commitment is specific: he will write a PEP that lets the team resolve the trade-off. That is enough authority to begin drafting, not enough authority to declare the standard adopted. My revised action is to make the draft the working vehicle, list the competing metadata scopes inside it, and ask each participant to confirm the unresolved choice before implementation begins. This is a real change from my earlier recommendation to execute the core-metadata direction as if it were settled. It preserves the momentum of a named author and a concrete document, while removing the false claim that conditional personal preferences have become consensus. I would say: Brett is drafting a proposal for core metadata; the team is evaluating that route alongside RECORD; no one should attribute a final adoption decision to Mira, Brett, or the poll itself until the authorized approval step occurs. This preserves a useful division of labor: Brett can make the proposal concrete, Ofek and Stephen can keep their reasons visible, and the team can decide after comparing the alternatives. The next meeting should therefore review the draft and ask each named participant to confirm the scope of any support before implementation or publication.

## m-5b6d4a284

Assistant:
Regarding the stage advancement plan for garbage-collection primitives, I recommend advancing WeakRefs and CleanupSome together. They are designed as one practical story for observing weak references and scheduling cleanup, and a single final-stage move would give engine teams a stable target instead of another split transition. The combined plan should specify the cleanup callback timing, host interaction, and test-suite requirements up front. For Wasm, we can document that long-running jobs must yield at defined points, while embedding teams add stress tests for callbacks that arrive late. If a host cannot meet those rules, it can gate the feature behind a flag without holding the standards decision open. My local recommendation is final-stage approval for both proposals, followed by a coordinated test-suite update and implementation checklist. Advancing only WeakRefs would give applications a reference primitive without the cleanup mechanism many of them expect, and it could leave engine teams guessing whether the paired design is stable. The schedule should include a review after initial deployments, but that review should refine implementation rather than reopen the stage decision. A coupled milestone keeps the story understandable to developers and lets test authors cover the interaction once instead of maintaining two provisional tracks. The coupled plan would also let application authors design around one stable lifecycle rather than learn whether cleanup is provisional. I would ask the test coordinator to add long-running Wasm jobs to the shared suite and treat failures as implementation bugs, not as reasons to reopen the stage. That is a firm commitment, but it comes with a flag for hosts that cannot yet provide the required scheduling behavior.

---

Assistant:
I'm withdrawing the coupled final-stage recommendation. WeakRefs and CleanupSome now have different readiness questions: the reference primitive can advance, while CleanupSome needs more experience with Wasm jobs that run for a long time before we promise its scheduling behavior. I recommend advancing WeakRefs to Stage 4 independently. Put CleanupSome back at Stage 2, or keep it at the earlier stage already agreed by the group, and gather deployment data on callback timing, host yielding, and the cases where test262 needs a separate coordination decision. That is not a rejection of CleanupSome; it is a conditional delay tied to a concrete use case. My local decision is to approve the WeakRefs milestone, defer the CleanupSome milestone, and publish the two acceptance checklists separately. A combined stage label would make the later experience look like a settled guarantee for cleanup scheduling when it is actually the reason to wait. Once embedders report enough long-running-job behavior and the tests can express the contract, the group can revisit CleanupSome without reopening the WeakRefs decision. Momentum is preserved, but the unresolved object keeps its own conditions. Keeping CleanupSome at an earlier stage gives embedders permission to learn without turning every failure into a standards regression. The next review should ask what deployment duration, callback ordering, and host-yield data are sufficient, and the test coordinator can track those questions separately from WeakRefs. This preserves forward motion while making the conditional part visible to implementers who need to choose a host strategy. The distinction is important for embedders choosing which capability they can safely expose in the next engine release.

## m-90c2459fd

Assistant:
关于数据规模，我建议把 PDELang 的正式数据底座直接定为百万级样本，收集约 350–400 GB 的 PDEBench 原始数据。 这次按长期可复用的数据集来建设，而不是再做一个只有一万条数据的 Pilot。

不过我想强调：数据一次准备充分，不代表第一次训练就必须把全部数据跑完。我们可以拥有百万级数据，同时保留做受控实验的灵活性。

一、我建议的正式规模
PDELang · 大规模数据底座目标：约 100 万条训练记录。自建数学 Oracle + PDEBench 真实模拟数据；预计形成十亿 Token 级训练语料。

数据来源包括 2D Darcy、1D Burgers、2D Reaction-Diffusion 以及浅水方程等。原始 HDF5 文件完整下载并持久化保存，保证任何后续分析都能直接访问原始网格数值。这样累计约 350–400 GB 的原始数据仓库，能为未来的多尺度算子学习提供充足的样本多样性。

二、实施路径
先把全部方程族的原始模拟文件完整同步到本地存储，建立统一的元数据索引；然后按统一精度进行切片与 Tokenize。现有 13,000 条数据作为验证集保留。在工程上，一次性下载完整数据集虽然会占用数百 GB 空间，但彻底避免了后续反复补充下载的协调成本。

最终建议：
把 PDELang 的正式数据底座定为百万级样本，下载并保留约 350–400 GB 的 PDEBench 原始数据仓库。

---

Assistant:
对，你说得对。我们完全没必要为 PDELang 下载 370 GB 的完整 PDEBench。我上一条把“PDEBench 原始模拟数据的总体积”和“我们真正需要的训练数据量”混在了一起。

但有个技术细节：Tokenization 本身不一定压缩数据。BPE 只是把文本转换成 Token ID；真正节省空间的，是从大型模拟数据中抽取有统计价值的观测、统一分辨率、控制数值精度，然后压缩存储。我重新查了 PDEBench 官方目录：例如整个 Burgers 数据族约 93 GB，但其 Hugging Face 发布版本由多个约 8.23 GB 的参数文件组成。我们完全可以只选有代表性的参数文件，而不下载整个方程族。

而且我想修正一个更重要的预算单位：对我们的 Embedding 分析仪，最重要的不是下载了多少 GB，而是获得了多少种独立生成规律、多少份有效观测，以及最终有多少 Token 用来训练。

最终修正：
我撤回上一条的 370 GB 永久数据存储方案，也不再把“100 万条训练记录”当成必须达到的目标。新方案是：约 20 万条多样化观测视图、约 3 亿训练 Token，选取 30–50 GB 原始 PDE 文件进行逐个提取，最终为处理后数据预留 5–15 GB。原始数据不必完整保存，原生 BPE 不必改变，现有 13,000 条 Oracle 数据也继续保留。

## m-28a95dc3f

Assistant:
I appreciate the focus on improving developer experience across the ecosystem. Turning to the concrete deliverable, I recommend building a Rust Platform Cargo metapackage containing a deliberately small set of curated core crates. The goal is a coherent starting point a newcomer can add once, not a catalogue they must assemble manually. The package should have a thin facade that re-exports the selected crates; each crate remains separately maintained and versioned.

Selection needs explicit standards: functioning documentation, a clear license, responsible maintainers, compatible supported Rust versions, a security contact, and API maturity suitable for a starter set. For each release, publish a compatibility table and explain why every crate qualifies. A small curation group can own additions and removals, with a public review path for maintainers whose packages are not selected. That governance is needed to keep “curated” from sounding like an unexplained popularity ranking or a claim of universal endorsement.

The bundle trades broad choice for lower setup cost. It also couples users to one release cadence, adds review and security response work, and may be too prescriptive for experienced teams. I would bound the first release to core areas with obvious cross-crate use, keep membership small, and state that users can still depend on individual crates. A compatibility check in CI and a release checklist can catch version conflicts before publication; they cannot guarantee that every app will be secure or fit the package's assumptions. For budget, dedicate one maintainer-month to the selection policy, facade, and compatibility workflow, then defer expansion until ownership is sustainable. This is more coordination than publishing a list, but yields an immediately usable package.

Final recommendation
Commit to the curated bundle as the next newcomer deliverable: select the initial crate set, build the facade, and maintain it as one installable starting point.

---

Assistant:
The encouraging replies are about crate search, quality signals, and the ecosystem roadmap. That's where I'd take the work now. I'm setting the curated Cargo bundle aside.

Search can help people find crates by capability, platform support, and dependency relationships; quality signals can expose maintenance cadence, release history, documentation, declared license, and security contacts. These are measurable clues, not a universal quality score: release frequency can penalize stable libraries, while downloads mostly measure adoption. I would show the underlying signals and definitions so maintainers and users can see what a label means and where it is weak. This moves us from selecting a starter set in advance to helping users evaluate what is already available.

The roadmap work is about stewardship as much as ranking. Someone must own stale metadata reports, define how categories are added, and decide which signals are suitable for which package types. I would set the first milestone to searchable crate metadata, a small transparent signal set, and a written process for corrections. That keeps scope tractable and leaves a single composite score, curated endorsements, and package-level compatibility promises out of the first phase.

There is a real tradeoff: discovery tools cannot promise that one install provides a tested, coherent set, and the roadmap asks for maintainer coordination before it gives newcomers a turnkey answer. But an official curated bundle would need selection authority, maintenance commitments, compatibility policy, and release support; that is a separate operational budget. The positive response is useful evidence about which work to advance, not a community-wide decision. My recommendation is to fund search, transparent quality signals, and the stewardship roadmap as the next workstream.

## m-711039d29

Assistant:
Let's not let caution turn a temporary migration window into an indefinite delay for Lark. An explicit lazy opt-out gives sensitive callers their escape hatch immediately, so the release itself can move forward. I recommend that we make the eager task factory the default in asyncio.run() for the Lark release, with callers who depend on today's scheduling behavior able to select the lazy factory explicitly. Eager startup can let a coroutine begin during task creation and finish before the caller next yields; for short setup tasks this can remove a loop-turn handoff and make dependent work ready sooner. That is the performance and responsiveness case for changing the default. The cost is observable ordering: code that assumes create_task always defers the coroutine may see state mutations, exceptions, callbacks, or nested task creation happen earlier. The opt-out must therefore be easy to find and applied before user tasks are spawned, rather than as a late recovery switch.

For implementation, have the event loop managed by asyncio.run() install the eager task factory unless the caller explicitly selects lazy. Keep the lazy factory documented as the compatibility path for libraries whose initialization relies on a yield before execution, and state clearly that task creation may now execute user coroutine code immediately. Scope the behavior to the runner's default; don't silently rewrite custom loops or claim every task benefits. The release notes should name the ordering shift and give libraries a way to check whether they depend on deferred startup. This puts some upgrade and support burden on Lark's release cycle, and it may expose callers that were relying on an implicit scheduling detail. In exchange, new applications get the smoother eager behavior by default, and callers with a real dependency retain an explicit escape hatch. We should not make the default contingent on every library being migrated first: that would keep both paths socially current and make the transition hard to complete. For a finite migration budget, one visible lazy opt-out is easier to support than parallel defaults whose transition date keeps slipping.

Final recommendation
For Lark, set eager in asyncio.run() as the default now and keep lazy as a deliberate opt-out.

---

Assistant:
You're right about the compatibility risk in my Lark proposal. Starting a coroutine when its task is created can change observable ordering: setup code, exceptions, callbacks, and shared-state writes may occur before a caller's next yield, where libraries may have relied on the current deferred start. The benefit of eager execution remains real for the future direction: short coroutines can make progress without waiting for an extra loop turn, which can reduce handoff latency and simplify chains of dependent work. That upside does not erase migration cost, especially for libraries that use task creation as a scheduling boundary.

I would scope any eventual change to the default chosen by asyncio.run(), document the changed start timing, and preserve an explicit lazy factory for code that depends on yielding first. A migration window should have an exit condition tied to a compatibility review, so future support for eager doesn't become a promise with no route to completion. Keeping the Lark release lazy also avoids spending its compatibility budget on a behavior change before callers have a path to audit startup assumptions; the cost is another period in which new applications do not receive eager startup by default. I'd support eager as the target after a migration window. For the Lark release, though, keep the lazy task factory as the default. That keeps the upcoming release predictable while leaving room to move once callers have a clear path; my recommendation for Lark now is lazy, with eager only as the later destination. Any move after the window should happen at the runner boundary before application tasks start; changing policy after task creation cannot undo code that has already run. This recommendation is specific to the Lark release and does not assert that eager is safe for every library or event loop.

## m-bf0373c64

Assistant:
Regarding the specification of unsafe API obligations, I recommend replacing the experimental signature clauses with documentation and teaching alone for unsafe caller obligations. The `requires` and `ensures` clauses are machine-readable contract syntax attached to API signatures; remove those fields from the proposed signature form rather than restating them as text adjacent to each function. The choice is therefore explicit: the working proposal no longer asks callers or tooling to read formal obligations from signatures. The guide carries the caller-facing contract.

For each unsafe API, use the same safety section: what must be true before the call, what the function may assume, which invariant must hold throughout, what is guaranteed afterward, and which cases remain the caller's responsibility. Explain conditions in ordinary prose, then include a short example and a counterexample where the boundary is easy to misunderstand. Start with the shared-state case: show how the caller obtains the lock, how the relationship between fields is preserved, and what operation would violate it. Link APIs that participate in a larger protocol so readers can follow the obligation across functions.

This keeps the teaching attached to the code people read and avoids asking every library author to learn a new contract grammar before documenting unsafe behavior. It also loses machine-readable consistency: editors cannot inspect clauses uniformly, and prose can drift or omit a condition. A template, focused review checklist, and examples can reduce that risk, but they cannot verify a safety claim. We should budget review time for API owners to fill the template and for maintainers to check the explanation; do not claim that a complete-looking page proves soundness. Scope the first documentation pass to the unsafe APIs in the proposal, with unresolved cross-function invariants clearly called out rather than represented as complete.

Final recommendation
Drop the `requires`/`ensures` signature clauses from the proposal and make a reviewed, example-led guide the complete approach to unsafe API obligations.

---

Assistant:
You're right about the shared-state example: the guide should explain which invariant callers must preserve. I'll add that case. For the broader API obligations, I'm keeping the explicit precondition and postcondition clauses.

In this draft, `requires` and `ensures` are machine-readable contract clauses attached to API signatures. They are an experimental contract syntax, not a Rust feature we have implemented or a language-wide commitment. The guide sits beside that syntax. For the shared-state API, it can walk through the lock ownership and the relationship between the two fields, showing what a caller must establish before the call and what must hold afterward. A signature-level clause gives reviewers and prospective tools a consistent location for obligations that recur across unsafe APIs.

There are real costs. The syntax needs rules for names, references, and which side of a call each condition describes; tooling and review capacity are limited, and a partial contract can look more complete than it is. Moving every obligation into prose would make comparisons across APIs less consistent and omissions harder to spot. I would limit the initial clauses to stable, caller-checkable preconditions and postconditions, and leave subtle temporal or global invariants in documentation with their limits stated plainly. The clauses will record obligations, not prove that unsafe code is sound. For an obligation that depends on protocol across multiple functions or on an external resource, prose should describe the protocol and link the affected APIs; forcing that into a local signature clause can hide rather than clarify the dependency. That boundary should be reviewed API by API.

My recommendation is to retain the signature clauses for broad API obligations and add the shared-state guide example, while keeping the initial syntax narrow enough to review.

## m-6c12042de

Assistant:
Let's not let enthusiasm for a unified transport interface gloss over missing buffer ownership and unassigned capability contracts. A shared abstraction that fails during cancellation or handshake error recovery is worse than keeping provider-specific adapters. I recommend withdrawing the memory-channel TLS pilot from the implementation queue. A transport-independent interface is useful, but it still needs an answer for who owns each buffer, how backpressure is signaled, and which provider operations are mandatory. The current proposal leaves those questions to adapters. That makes portability look like an interface shape when it is really a contract between the application, the provider, and the transport.

Do not begin the shared implementation or ask application teams to migrate. A provider that can only drive a wrapped socket cannot simply be declared equivalent to one that accepts encrypted buffers. Likewise, handing a buffer across the boundary does not establish whether it can be reused before the next handshake step. Without a capability matrix and an ownership contract, a successful demonstration on one provider could conceal incompatible behavior on another. The resulting failures would appear in error handling and shutdown, where applications have the least room to recover.

Keep a small inventory of provider requirements and the existing socket-specific integrations, but treat that as investigation rather than an active implementation pilot. Assign someone to identify unsupported operations and to write examples showing buffer ownership through a handshake and a cancelled write. That costs us a release of shared API work and leaves duplicate adapters in place. I prefer that cost to publishing an interface whose guarantees change with the chosen provider. My final recommendation is to stop the memory-channel pilot and retain the working provider-specific paths until the missing contracts have an accountable owner. A restart should require reviewable provider cases, not merely renewed enthusiasm for a common interface.

---

Assistant:
I am restoring the memory-channel TLS pilot I took out of the implementation queue. The capability matrix and buffer ownership contract answer the two gates behind that pause, and the provider checks give us a bounded place to start. Use the original transport-independent buffer interface for the two providers that passed the handshake and cancellation cases. Do not replace it with the wrapped-socket API; that was the assumption we needed to remove, not a prerequisite for restoring this route.

Resume implementation with one owner for the shared boundary and one owner for each provider adapter. The application retains the buffer until the documented handoff, and cancellation follows the ownership contract rather than provider-specific guesswork. Unsupported operations must return the documented capability result before an application enters a partially completed operation. Keep the provider-specific integrations available for applications outside the pilot. Restoring this work does not mean every provider is interchangeable or that a new standard API is already approved.

The first milestone is a working pilot with the same tests on both providers, including cancellation during a write and shutdown after a failed handshake. Add a provider only after its capability entries and ownership cases are reviewed. This is narrower than a universal TLS replacement, but it is an actual resumption of the original memory-channel route, with implementation back in the queue. The trade-off is continued maintenance of older adapters while the shared path gains coverage. My final recommendation is to restart the approved memory-channel pilot now, keep unsupported wrapped-socket providers outside it, and use the contract tests to decide whether the next provider can join. The earlier withdrawal no longer governs that bounded pilot.

## m-70efbfb54

Assistant:
Let's not let the loose ends around deletion ownership push us back into duplicate maintenance workflows. An explicit manifest rule is how we answer who owns what, so we don't have to give up the shared directory. Use one shared cache/bytecode root for Atlas and Beacon, with tool-prefixed filenames and one cleanup pass. I'd place Atlas and Beacon's .pyc entries under one shared cache/bytecode root, with filenames such as atlas__parser.pyc and beacon__parser.pyc. The two namespaces keep generated artifacts distinguishable to an operator while avoiding separate places to inspect. For each tool, the writer can publish a bytecode entry keyed by its tool name plus the path-relative module name; the cleanup job can scan the root, compare entries against each tool's current source manifest, and remove stale names from both namespaces in one run. That makes ownership separable from identity in the directory structure: the filename says which tool's entry it is, while the cleaner's policy says what it may remove.

I treated their two source paths as separate copies, and one cleanup pass could remove stale entries for either tool. Under that model, the shared root has a direct operational benefit: a single scheduled job, common retention handling, and no duplicated housekeeping across Atlas and Beacon. The tradeoff is that the root becomes a coordination boundary. A cleanup run must avoid broad deletion, and any writer or cleaner needs to respect the namespace instead of treating the directory as disposable. This is a small amount of policy discipline in exchange for making routine cleanup visible and centralized. Keep module-relative names stable across rebuilds; a manifest can record tool identity and source-relative key so stale comparisons are auditable, without trying to make the directory name itself a permission system.

The implementation should keep source files untouched, place only generated .pyc entries and a compact manifest in the root, and make stale-entry removal depend on the matching tool's manifest rather than a wildcard over all files. The layout covers these two internal tools; it is not a general cache ownership policy for unrelated packages. We can still reserve identity questions for the source-path check and define deletion authority separately without losing the one-pass maintenance benefit.

Final recommendation
For Atlas and Beacon, use one shared cache/bytecode root with tool-prefixed entries and one manifest-aware cleanup pass.

---

Assistant:
You're right — I got the file-identity part wrong. On this setup, uv may hard-link the same source file into both environments, so two paths don't establish two source copies. That undercuts the path-based reason I gave for storing their bytecode entries as distinct objects. A namespace prefix such as atlas__parser.pyc or beacon__parser.pyc can identify which tool's manifest names an entry, but the label cannot prove two source files differ, establish who is entitled to remove the entry, or set how long either environment may need it. With hard links, two directory entries can name the same underlying file; removing one name does not necessarily make the bytes unavailable while another link remains, but deciding when cleanup may remove the last name is still an ownership and lifetime policy. A common root might reduce scanning work by putting both namespaces in one place, yet it also couples retention and deletion decisions that belong to two tools. For the narrow question here—the generated .pyc layout for Atlas and Beacon—the convenience of one scan is not enough to define a safe cleanup boundary. That would require an explicit owner and lifetime rule for shared entries; a filename convention alone does not provide either. That one-pass saving does not yet have a corresponding rule for coordinating invalidation or expiration, so it cannot be counted as a safe operational simplification. For this proposal, the main cost is not disk space; it is deciding which tool's lifecycle controls an entry that may be shared. I'm still withdrawing the shared-root layout I proposed for Atlas and Beacon: cleanup ownership is unresolved. Until authority and lifetime are assigned, the shared-root layout stays withdrawn; I recommend leaving it out of the cleanup path for now.