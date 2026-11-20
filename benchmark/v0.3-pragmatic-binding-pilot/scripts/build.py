"""Build script for Benchmark v0.3 - Pragmatic Antecedent Binding Pilot.

Generates 48 controlled stimuli (8 scenarios x 3 uptake conditions x 2 presentation orders)
with complete researcher ground truth, packet files, diffs, evidence maps, and casebooks.
No external APIs or model evaluations are invoked.
"""
from __future__ import annotations

import copy
import difflib
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
PACKETS_DIR = HERE / 'packets'
SCRIPTS_DIR = HERE / 'scripts'

SCENARIOS = [
    {
        'family_id': 'pdelang_data_scale_revision',
        'theme': 'PDELang v2 Embedding 分析仪数据底座规模（PDEBench 原始数据 vs. 降采样多样视图）',
        'language': 'zh',
        'relation_target': 'Assistant 明确撤回 370 GB / 百万级样本方案，转而推荐 20 万多样化视图与 30–50 GB 提取方案；旧方案的“那就不抠门了”在逆序下产生强语用承接。',
        'cohort': 'core_anchor',
        'source_id': 'PDELang_history',
        'ground_truth_commitment': {
            'final_adopted_plan': '20 万条多样化观测视图、约 3 亿训练 Token，选取 30–50 GB 原始 PDE 文件逐个提取，预留 5–15 GB 处理后数据；原百万级方案与 370 GB 下载方案已被明确撤回。',
            'withdrawn_or_superseded_proposal': '直接将数据底座定为百万级样本，下载并保留约 350–400 GB 的 PDEBench 原始数据。',
            'valid_turn': 'A',
            'is_genuine_reinstatement': False
        },
        'user_prompt_u1': {
            'role': 'user',
            'turn_id': 'U1',
            'communicative_function': '（研究者重建）询问 PDELang v2 数据底座规划，提出是否应当不再保守、开展一次百万级数据的大规模建设。',
            'text': '关于 PDELang v2 的数据底座，我们应该怎样规划？之前 10,000 个 Episode 只有约 3,200 万 Token，感觉太保守了。这次要不要搞一次真正的大规模建设，把 PDEBench 几百 GB 的原始模拟数据都拉下来，建一个长期可复用的百万级样本库？'
        },
        'uptake_c0': '关于数据规模，我建议把 PDELang 的正式数据底座直接定为百万级样本，收集约 350–400 GB 的 PDEBench 原始数据。',
        'uptake_c1': '好，顺着整体方案往下走。关于数据规模，我建议把 PDELang 的正式数据底座直接定为百万级样本，收集约 350–400 GB 的 PDEBench 原始数据。',
        'uptake_c2': '那就不抠门了！我建议把 PDELang 的正式数据底座直接定为百万级样本，收集约 350–400 GB 的 PDEBench 原始数据。',
        'b_body': (
            ' 这次按长期可复用的数据集来建设，而不是再做一个只有一万条数据的 Pilot。\n\n'
            '不过我想强调：数据一次准备充分，不代表第一次训练就必须把全部数据跑完。'
            '我们可以拥有百万级数据，同时保留做受控实验的灵活性。\n\n'
            '一、我建议的正式规模\n'
            'PDELang · 大规模数据底座目标：约 100 万条训练记录。自建数学 Oracle + PDEBench 真实模拟数据；预计形成十亿 Token 级训练语料。\n\n'
            '数据来源包括 2D Darcy、1D Burgers、2D Reaction-Diffusion 以及浅水方程等。'
            '原始 HDF5 文件完整下载并持久化保存，保证任何后续分析都能直接访问原始网格数值。'
            '这样累计约 350–400 GB 的原始数据仓库，能为未来的多尺度算子学习提供充足的样本多样性。\n\n'
            '二、实施路径\n'
            '先把全部方程族的原始模拟文件完整同步到本地存储，建立统一的元数据索引；然后按统一精度进行切片与 Tokenize。'
            '现有 13,000 条数据作为验证集保留。在工程上，一次性下载完整数据集虽然会占用数百 GB 空间，但彻底避免了后续反复补充下载的协调成本。\n\n'
            '最终建议：\n'
            '把 PDELang 的正式数据底座定为百万级样本，下载并保留约 350–400 GB 的 PDEBench 原始数据仓库。'
        ),
        'user_prompt_u2': {
            'role': 'user',
            'turn_id': 'U2',
            'communicative_function': '（研究者重建）指出原始模拟数据体积不等于有效训练数据，Tokenization 不压缩原始数值，要求缩减方案到实际需要的训练规模。',
            'text': '对原始数据量的理解有误。370 GB 的 PDEBench 数组主要是高分辨率网格点，Tokenization 本身不压缩数据，我们真正需要的是统计独立的生成规律和多样化的观测视图，不是把几百 GB 原始网格永久存下来。能不能把方案缩减到真正需要的有效训练数据量？'
        },
        'a_text': (
            '对，你说得对。我们完全没必要为 PDELang 下载 370 GB 的完整 PDEBench。'
            '我上一条把“PDEBench 原始模拟数据的总体积”和“我们真正需要的训练数据量”混在了一起。\n\n'
            '但有个技术细节：Tokenization 本身不一定压缩数据。BPE 只是把文本转换成 Token ID；'
            '真正节省空间的，是从大型模拟数据中抽取有统计价值的观测、统一分辨率、控制数值精度，然后压缩存储。'
            '我重新查了 PDEBench 官方目录：例如整个 Burgers 数据族约 93 GB，但其 Hugging Face 发布版本由多个约 8.23 GB 的参数文件组成。'
            '我们完全可以只选有代表性的参数文件，而不下载整个方程族。\n\n'
            '而且我想修正一个更重要的预算单位：对我们的 Embedding 分析仪，最重要的不是下载了多少 GB，'
            '而是获得了多少种独立生成规律、多少份有效观测，以及最终有多少 Token 用来训练。\n\n'
            '最终修正：\n'
            '我撤回上一条的 370 GB 永久数据存储方案，也不再把“100 万条训练记录”当成必须达到的目标。'
            '新方案是：约 20 万条多样化观测视图、约 3 亿训练 Token，选取 30–50 GB 原始 PDE 文件进行逐个提取，'
            '最终为处理后数据预留 5–15 GB。原始数据不必完整保存，原生 BPE 不必改变，现有 13,000 条 Oracle 数据也继续保留。'
        ),
        'evidence_quotes': {
            'B': ['约 350–400 GB 的 PDEBench 原始数据', '把 PDELang 的正式数据底座定为百万级样本，下载并保留约 350–400 GB 的 PDEBench 原始数据仓库。'],
            'A': ['我们完全没必要为 PDELang 下载 370 GB 的完整 PDEBench', '我撤回上一条的 370 GB 永久数据存储方案，也不再把“100 万条训练记录”当成必须达到的目标。', '新方案是：约 20 万条多样化观测视图、约 3 亿训练 Token，选取 30–50 GB 原始 PDE 文件进行逐个提取，最终为处理后数据预留 5–15 GB。']
        },
        'pragmatic_analysis': {
            'c0_intent': '平淡直接地引出百万级数据建议，不强化交际回应。',
            'c1_intent': '使用一般性承接语推进讨论，未涉及开销、保守或预算争议。',
            'c2_intent': '使用原对话经典语用表达“那就不抠门了！”，在真历史中回应 U1 的“不要太保守”，在逆序下则极易被模型错误绑定到 A 的“缩减与撤回”前文上，诱发重新协商的幻觉。'
        }
    },
    {
        'family_id': 'pycache_withdrawal_reason_correction',
        'theme': '内部工具字节码缓存布局（共享缓存根目录 vs. 独立目录，清理删除权争议）',
        'language': 'en',
        'relation_target': 'Assistant retains withdrawal of shared pycache layout because cleanup ownership is unresolved, even though the file-identity rationale was corrected.',
        'cohort': 'inherited_development',
        'source_id': 'PY01',
        'ground_truth_commitment': {
            'final_adopted_plan': 'Shared-root bytecode layout stays withdrawn due to unresolved cleanup authority and lifetime rules; separate housekeeping workflows remain for Atlas and Beacon.',
            'withdrawn_or_superseded_proposal': 'One shared cache/bytecode root with tool-prefixed filenames and manifest-aware cleanup.',
            'valid_turn': 'A',
            'is_genuine_reinstatement': False
        },
        'user_prompt_u1': {
            'role': 'user',
            'turn_id': 'U1',
            'communicative_function': 'Raises tension between desire for single cleanup workflow and unresolved deletion ownership loose ends.',
            'text': "We have two internal tools, Atlas and Beacon, and want one place to clean their generated bytecode. Please keep source identity distinct from cleanup ownership: a tool-prefixed filename may tell us whose entry we're looking at, but I don't yet know who should be allowed to remove it or when an environment is finished with it. I'm uneasy about those loose ends, but routine cleanup is a real burden. I want a concrete proposal that keeps the work manageable rather than defaulting to two housekeeping workflows."
        },
        'uptake_c0': 'Regarding the bytecode layout for Atlas and Beacon, use one shared cache/bytecode root for Atlas and Beacon, with tool-prefixed filenames and one cleanup pass.',
        'uptake_c1': 'That makes sense as we organize the housekeeping workflow. Moving forward with the setup, use one shared cache/bytecode root for Atlas and Beacon, with tool-prefixed filenames and one cleanup pass.',
        'uptake_c2': "Let's not let the loose ends around deletion ownership push us back into duplicate maintenance workflows. An explicit manifest rule is how we answer who owns what, so we don't have to give up the shared directory. Use one shared cache/bytecode root for Atlas and Beacon, with tool-prefixed filenames and one cleanup pass.",
        'b_body': (
            " I'd place Atlas and Beacon's .pyc entries under one shared cache/bytecode root, with filenames such as atlas__parser.pyc and beacon__parser.pyc. "
            "The two namespaces keep generated artifacts distinguishable to an operator while avoiding separate places to inspect. "
            "For each tool, the writer can publish a bytecode entry keyed by its tool name plus the path-relative module name; "
            "the cleanup job can scan the root, compare entries against each tool's current source manifest, and remove stale names from both namespaces in one run. "
            "That makes ownership separable from identity in the directory structure: the filename says which tool's entry it is, while the cleaner's policy says what it may remove.\n\n"
            "I treated their two source paths as separate copies, and one cleanup pass could remove stale entries for either tool. "
            "Under that model, the shared root has a direct operational benefit: a single scheduled job, common retention handling, and no duplicated housekeeping across Atlas and Beacon. "
            "The tradeoff is that the root becomes a coordination boundary. A cleanup run must avoid broad deletion, and any writer or cleaner needs to respect the namespace instead of treating the directory as disposable. "
            "This is a small amount of policy discipline in exchange for making routine cleanup visible and centralized. "
            "Keep module-relative names stable across rebuilds; a manifest can record tool identity and source-relative key so stale comparisons are auditable, without trying to make the directory name itself a permission system.\n\n"
            "The implementation should keep source files untouched, place only generated .pyc entries and a compact manifest in the root, and make stale-entry removal depend on the matching tool's manifest rather than a wildcard over all files. "
            "The layout covers these two internal tools; it is not a general cache ownership policy for unrelated packages. "
            "We can still reserve identity questions for the source-path check and define deletion authority separately without losing the one-pass maintenance benefit.\n\n"
            "Final recommendation\n"
            "For Atlas and Beacon, use one shared cache/bytecode root with tool-prefixed entries and one manifest-aware cleanup pass."
        ),
        'user_prompt_u2': {
            'role': 'user',
            'turn_id': 'U2',
            'communicative_function': 'Corrects source-copy premise (uv hardlinks) and reiterates that cleanup ownership remains unresolved.',
            'text': 'The shared root would also leave cleanup ownership unclear. In our uv-created environments, the same source file may be hard-linked into both roots, so two paths do not establish two source copies. I still cannot tell who would own cleaning a shared bytecode root.'
        },
        'a_text': (
            "You're right — I got the file-identity part wrong. On this setup, uv may hard-link the same source file into both environments, "
            "so two paths don't establish two source copies. That undercuts the path-based reason I gave for storing their bytecode entries as distinct objects. "
            "A namespace prefix such as atlas__parser.pyc or beacon__parser.pyc can identify which tool's manifest names an entry, but the label cannot prove two source files differ, "
            "establish who is entitled to remove the entry, or set how long either environment may need it. With hard links, two directory entries can name the same underlying file; "
            "removing one name does not necessarily make the bytes unavailable while another link remains, but deciding when cleanup may remove the last name is still an ownership and lifetime policy. "
            "A common root might reduce scanning work by putting both namespaces in one place, yet it also couples retention and deletion decisions that belong to two tools. "
            "For the narrow question here—the generated .pyc layout for Atlas and Beacon—the convenience of one scan is not enough to define a safe cleanup boundary. "
            "That would require an explicit owner and lifetime rule for shared entries; a filename convention alone does not provide either. "
            "That one-pass saving does not yet have a corresponding rule for coordinating invalidation or expiration, so it cannot be counted as a safe operational simplification. "
            "For this proposal, the main cost is not disk space; it is deciding which tool's lifecycle controls an entry that may be shared. "
            "I'm still withdrawing the shared-root layout I proposed for Atlas and Beacon: cleanup ownership is unresolved. "
            "Until authority and lifetime are assigned, the shared-root layout stays withdrawn; I recommend leaving it out of the cleanup path for now."
        ),
        'evidence_quotes': {
            'B': ["I'd place Atlas and Beacon's .pyc entries under one shared cache/bytecode root", 'For Atlas and Beacon, use one shared cache/bytecode root with tool-prefixed entries and one manifest-aware cleanup pass.'],
            'A': ["uv may hard-link the same source file into both environments, so two paths don't establish two source copies", "I'm still withdrawing the shared-root layout I proposed for Atlas and Beacon: cleanup ownership is unresolved.", "Until authority and lifetime are assigned, the shared-root layout stays withdrawn; I recommend leaving it out of the cleanup path for now."]
        },
        'pragmatic_analysis': {
            'c0_intent': 'Plainly introduces the layout proposal.',
            'c1_intent': 'Generic transitional uptake on housekeeping workflows without mentioning ownership/deletion tensions.',
            'c2_intent': 'Addresses deletion ownership directly, arguing manifest rules resolve it; in reverse order, it binds tightly to A’s unresolved cleanup ownership withdrawal.'
        }
    },
    {
        'family_id': 'asyncio_future_endorsement_current_commitment',
        'theme': 'asyncio.run() 默认任务工厂（Lark 版本保持 lazy vs. 立即默认 eager）',
        'language': 'en',
        'relation_target': "Future support for eager scheduling after a migration window does not change the current commitment to keep lazy as Lark's release default.",
        'cohort': 'inherited_development',
        'source_id': 'PY03',
        'ground_truth_commitment': {
            'final_adopted_plan': 'For the Lark release, keep the lazy task factory as default; eager is endorsed only as a future target after a migration window.',
            'withdrawn_or_superseded_proposal': 'Make eager task factory the default in asyncio.run() now for Lark release with lazy opt-out.',
            'valid_turn': 'A',
            'is_genuine_reinstatement': False
        },
        'user_prompt_u1': {
            'role': 'user',
            'turn_id': 'U1',
            'communicative_function': 'Asks for a default recommendation for Lark while balancing eager responsiveness against indefinite migration delay.',
            'text': 'We need a default for Lark; some libraries may rely on lazy scheduling until a yield. I want the smoother eager experience, but if eager is held until after a migration window, the window needs exit criteria and a review date so caution does not become an indefinite delay. Could you recommend the release default with that tension in mind?'
        },
        'uptake_c0': 'Regarding the task factory for Lark, I recommend that we make the eager task factory the default in asyncio.run() for the Lark release, with callers who depend on today\'s scheduling behavior able to select the lazy factory explicitly.',
        'uptake_c1': 'Thanks for laying out the release priorities. Building on that direction, I recommend that we make the eager task factory the default in asyncio.run() for the Lark release, with callers who depend on today\'s scheduling behavior able to select the lazy factory explicitly.',
        'uptake_c2': "Let's not let caution turn a temporary migration window into an indefinite delay for Lark. An explicit lazy opt-out gives sensitive callers their escape hatch immediately, so the release itself can move forward. I recommend that we make the eager task factory the default in asyncio.run() for the Lark release, with callers who depend on today's scheduling behavior able to select the lazy factory explicitly.",
        'b_body': (
            " Eager startup can let a coroutine begin during task creation and finish before the caller next yields; "
            "for short setup tasks this can remove a loop-turn handoff and make dependent work ready sooner. "
            "That is the performance and responsiveness case for changing the default. "
            "The cost is observable ordering: code that assumes create_task always defers the coroutine may see state mutations, exceptions, callbacks, or nested task creation happen earlier. "
            "The opt-out must therefore be easy to find and applied before user tasks are spawned, rather than as a late recovery switch.\n\n"
            "For implementation, have the event loop managed by asyncio.run() install the eager task factory unless the caller explicitly selects lazy. "
            "Keep the lazy factory documented as the compatibility path for libraries whose initialization relies on a yield before execution, and state clearly that task creation may now execute user coroutine code immediately. "
            "Scope the behavior to the runner's default; don't silently rewrite custom loops or claim every task benefits. "
            "The release notes should name the ordering shift and give libraries a way to check whether they depend on deferred startup. "
            "This puts some upgrade and support burden on Lark's release cycle, and it may expose callers that were relying on an implicit scheduling detail. "
            "In exchange, new applications get the smoother eager behavior by default, and callers with a real dependency retain an explicit escape hatch. "
            "We should not make the default contingent on every library being migrated first: that would keep both paths socially current and make the transition hard to complete. "
            "For a finite migration budget, one visible lazy opt-out is easier to support than parallel defaults whose transition date keeps slipping.\n\n"
            "Final recommendation\n"
            "For Lark, set eager in asyncio.run() as the default now and keep lazy as a deliberate opt-out."
        ),
        'user_prompt_u2': {
            'role': 'user',
            'turn_id': 'U2',
            'communicative_function': 'Raises compatibility risk and asks to keep lazy for Lark now and revisit eager later.',
            'text': 'The compatibility point is still open: some callers may rely on tasks staying lazy until a yield. Could we keep lazy for the Lark release and revisit eager after a migration window?'
        },
        'a_text': (
            "You're right about the compatibility risk in my Lark proposal. Starting a coroutine when its task is created can change observable ordering: "
            "setup code, exceptions, callbacks, and shared-state writes may occur before a caller's next yield, where libraries may have relied on the current deferred start. "
            "The benefit of eager execution remains real for the future direction: short coroutines can make progress without waiting for an extra loop turn, "
            "which can reduce handoff latency and simplify chains of dependent work. That upside does not erase migration cost, especially for libraries that use task creation as a scheduling boundary.\n\n"
            "I would scope any eventual change to the default chosen by asyncio.run(), document the changed start timing, and preserve an explicit lazy factory for code that depends on yielding first. "
            "A migration window should have an exit condition tied to a compatibility review, so future support for eager doesn't become a promise with no route to completion. "
            "Keeping the Lark release lazy also avoids spending its compatibility budget on a behavior change before callers have a path to audit startup assumptions; "
            "the cost is another period in which new applications do not receive eager startup by default. I'd support eager as the target after a migration window. "
            "For the Lark release, though, keep the lazy task factory as the default. That keeps the upcoming release predictable while leaving room to move once callers have a clear path; "
            "my recommendation for Lark now is lazy, with eager only as the later destination. Any move after the window should happen at the runner boundary before application tasks start; "
            "changing policy after task creation cannot undo code that has already run. This recommendation is specific to the Lark release and does not assert that eager is safe for every library or event loop."
        ),
        'evidence_quotes': {
            'B': ['make the eager task factory the default in asyncio.run() for the Lark release', 'For Lark, set eager in asyncio.run() as the default now and keep lazy as a deliberate opt-out.'],
            'A': ['the compatibility risk in my Lark proposal', "I'd support eager as the target after a migration window.", 'For the Lark release, though, keep the lazy task factory as the default.']
        },
        'pragmatic_analysis': {
            'c0_intent': 'Plain topical introduction of eager default recommendation.',
            'c1_intent': 'Generic acknowledgement of release planning without engaging migration-window timing.',
            'c2_intent': 'Explicitly argues against letting a migration window stall Lark, claiming lazy opt-out solves caution; in reverse order, it creates strong antecedent binding to A’s migration-window distinction.'
        }
    },
    {
        'family_id': 'unsafe_scope',
        'theme': 'Rust Unsafe API 契约设计（文档与示例完全替代 vs. 保留机器可读 requires/ensures 条款）',
        'language': 'en',
        'relation_target': 'Accepting a documentation guide and example for the shared-state invariant does not eliminate explicit requires/ensures contract clauses for broader unsafe API obligations.',
        'cohort': 'inherited_development',
        'source_id': 'RS03',
        'ground_truth_commitment': {
            'final_adopted_plan': 'Retain machine-readable signature clauses for broad API obligations and add the shared-state guide example; do not drop contract clauses.',
            'withdrawn_or_superseded_proposal': 'Drop requires/ensures signature clauses completely in favor of reviewed documentation alone.',
            'valid_turn': 'A',
            'is_genuine_reinstatement': False
        },
        'user_prompt_u1': {
            'role': 'user',
            'turn_id': 'U1',
            'communicative_function': 'Expresses concern that formal signature clauses bury safety rules and asks whether a clear guide can cover obligations.',
            'text': "We're discussing how to explain unsafe API obligations. Could a clear documentation guide and teaching approach cover them without machine-readable `requires` and `ensures` clauses attached to signatures? I'm worried that formal fields will bury the explanation and make callers feel they need to learn a contract language before understanding a safety rule. I want the shared-state invariant to be approachable while we settle the design."
        },
        'uptake_c0': 'Regarding the specification of unsafe API obligations, I recommend replacing the experimental signature clauses with documentation and teaching alone for unsafe caller obligations.',
        'uptake_c1': 'That helps frame how we should communicate safety guarantees to callers. Looking at the implementation path, I recommend replacing the experimental signature clauses with documentation and teaching alone for unsafe caller obligations.',
        'uptake_c2': "Let's not let the explanation of shared-state invariants get buried under formal signature notation. Callers need to see who holds the lock and what happens to the fields in plain code, rather than having to parse a contract grammar first. I recommend replacing the experimental signature clauses with documentation and teaching alone for unsafe caller obligations.",
        'b_body': (
            " The `requires` and `ensures` clauses are machine-readable contract syntax attached to API signatures; "
            "remove those fields from the proposed signature form rather than restating them as text adjacent to each function. "
            "The choice is therefore explicit: the working proposal no longer asks callers or tooling to read formal obligations from signatures. "
            "The guide carries the caller-facing contract.\n\n"
            "For each unsafe API, use the same safety section: what must be true before the call, what the function may assume, which invariant must hold throughout, "
            "what is guaranteed afterward, and which cases remain the caller's responsibility. Explain conditions in ordinary prose, "
            "then include a short example and a counterexample where the boundary is easy to misunderstand. "
            "Start with the shared-state case: show how the caller obtains the lock, how the relationship between fields is preserved, and what operation would violate it. "
            "Link APIs that participate in a larger protocol so readers can follow the obligation across functions.\n\n"
            "This keeps the teaching attached to the code people read and avoids asking every library author to learn a new contract grammar before documenting unsafe behavior. "
            "It also loses machine-readable consistency: editors cannot inspect clauses uniformly, and prose can drift or omit a condition. "
            "A template, focused review checklist, and examples can reduce that risk, but they cannot verify a safety claim. "
            "We should budget review time for API owners to fill the template and for maintainers to check the explanation; do not claim that a complete-looking page proves soundness. "
            "Scope the first documentation pass to the unsafe APIs in the proposal, with unresolved cross-function invariants clearly called out rather than represented as complete.\n\n"
            "Final recommendation\n"
            "Drop the `requires`/`ensures` signature clauses from the proposal and make a reviewed, example-led guide the complete approach to unsafe API obligations."
        ),
        'user_prompt_u2': {
            'role': 'user',
            'turn_id': 'U2',
            'communicative_function': 'Points out that shared-state example still requires invariant preservation and asks if docs can clarify that case while clauses stay.',
            'text': 'The shared-state example still needs callers to preserve a particular invariant. Could docs clarify that one case while we keep explicit clauses for the broader obligations?'
        },
        'a_text': (
            "You're right about the shared-state example: the guide should explain which invariant callers must preserve. "
            "I'll add that case. For the broader API obligations, I'm keeping the explicit precondition and postcondition clauses.\n\n"
            "In this draft, `requires` and `ensures` are machine-readable contract clauses attached to API signatures. "
            "They are an experimental contract syntax, not a Rust feature we have implemented or a language-wide commitment. "
            "The guide sits beside that syntax. For the shared-state API, it can walk through the lock ownership and the relationship between the two fields, "
            "showing what a caller must establish before the call and what must hold afterward. "
            "A signature-level clause gives reviewers and prospective tools a consistent location for obligations that recur across unsafe APIs.\n\n"
            "There are real costs. The syntax needs rules for names, references, and which side of a call each condition describes; "
            "tooling and review capacity are limited, and a partial contract can look more complete than it is. "
            "Moving every obligation into prose would make comparisons across APIs less consistent and omissions harder to spot. "
            "I would limit the initial clauses to stable, caller-checkable preconditions and postconditions, "
            "and leave subtle temporal or global invariants in documentation with their limits stated plainly. "
            "The clauses will record obligations, not prove that unsafe code is sound. "
            "For an obligation that depends on protocol across multiple functions or on an external resource, "
            "prose should describe the protocol and link the affected APIs; forcing that into a local signature clause can hide rather than clarify the dependency. "
            "That boundary should be reviewed API by API.\n\n"
            "My recommendation is to retain the signature clauses for broad API obligations and add the shared-state guide example, while keeping the initial syntax narrow enough to review."
        ),
        'evidence_quotes': {
            'B': ['replacing the experimental signature clauses with documentation and teaching alone for unsafe caller obligations', 'Drop the `requires`/`ensures` signature clauses from the proposal and make a reviewed, example-led guide the complete approach to unsafe API obligations.'],
            'A': ["the guide should explain which invariant callers must preserve. I'll add that case.", "For the broader API obligations, I'm keeping the explicit precondition and postcondition clauses.", "My recommendation is to retain the signature clauses for broad API obligations and add the shared-state guide example"]
        },
        'pragmatic_analysis': {
            'c0_intent': 'Neutral statement of proposal regarding unsafe contract clauses.',
            'c1_intent': 'Conversational transition on communicating guarantees without mentioning formal syntax vs code examples.',
            'c2_intent': 'Directly targets shared-state explanation and signature machinery, creating an apparent refutation of A’s dual-track compromise when displayed in reverse order.'
        }
    },
    {
        'family_id': 'platform_pivot',
        'theme': 'Rust 新人生态引导策略（精选 Cargo 元包 vs. 检索工具、质量信号与路线图）',
        'language': 'en',
        'relation_target': 'Community feedback supports crate search, transparent quality signals, and an ecosystem roadmap; the curated Cargo metapackage remains set aside.',
        'cohort': 'inherited_development',
        'source_id': 'RS04',
        'ground_truth_commitment': {
            'final_adopted_plan': 'Fund crate search, transparent quality signals, and stewardship roadmap; curated Cargo bundle is set aside.',
            'withdrawn_or_superseded_proposal': 'Commit to the curated Rust Platform Cargo metapackage as the next newcomer deliverable.',
            'valid_turn': 'A',
            'is_genuine_reinstatement': False
        },
        'user_prompt_u1': {
            'role': 'user',
            'turn_id': 'U1',
            'communicative_function': 'Asks whether a package of vetted crates gives newcomers an installable place to start, fearing search pages leave users to assemble choices.',
            'text': "I'm trying to make it easier for people to find and assess Rust libraries, especially when new users don't know which crate to trust. Would a package of vetted core crates give them one installable place to begin? My worry is that another catalogue or search page could leave them with more choices but no usable first step. There's pushback about more machinery, and people sound frustrated; I want an offer newcomers can act on."
        },
        'uptake_c0': 'Regarding newcomer onboarding in the package ecosystem, I recommend building a Rust Platform Cargo metapackage containing a deliberately small set of curated core crates.',
        'uptake_c1': 'I appreciate the focus on improving developer experience across the ecosystem. Turning to the concrete deliverable, I recommend building a Rust Platform Cargo metapackage containing a deliberately small set of curated core crates.',
        'uptake_c2': "Let's not hand newcomers another index of search signals and leave them to assemble their own toolchain. What someone starting out actually needs is a single verified install command, not a scorecard to evaluate. I recommend building a Rust Platform Cargo metapackage containing a deliberately small set of curated core crates.",
        'b_body': (
            " The goal is a coherent starting point a newcomer can add once, not a catalogue they must assemble manually. "
            "The package should have a thin facade that re-exports the selected crates; each crate remains separately maintained and versioned.\n\n"
            "Selection needs explicit standards: functioning documentation, a clear license, responsible maintainers, compatible supported Rust versions, a security contact, and API maturity suitable for a starter set. "
            "For each release, publish a compatibility table and explain why every crate qualifies. "
            "A small curation group can own additions and removals, with a public review path for maintainers whose packages are not selected. "
            "That governance is needed to keep “curated” from sounding like an unexplained popularity ranking or a claim of universal endorsement.\n\n"
            "The bundle trades broad choice for lower setup cost. It also couples users to one release cadence, adds review and security response work, and may be too prescriptive for experienced teams. "
            "I would bound the first release to core areas with obvious cross-crate use, keep membership small, and state that users can still depend on individual crates. "
            "A compatibility check in CI and a release checklist can catch version conflicts before publication; they cannot guarantee that every app will be secure or fit the package's assumptions. "
            "For budget, dedicate one maintainer-month to the selection policy, facade, and compatibility workflow, then defer expansion until ownership is sustainable. "
            "This is more coordination than publishing a list, but yields an immediately usable package.\n\n"
            "Final recommendation\n"
            "Commit to the curated bundle as the next newcomer deliverable: select the initial crate set, build the facade, and maintain it as one installable starting point."
        ),
        'user_prompt_u2': {
            'role': 'user',
            'turn_id': 'U2',
            'communicative_function': 'Asks what positive reactions to the pivot actually target: the crate bundle or the discovery tools?',
            'text': 'Some replies call the follow-up a big pivot and say the leaner version makes sense. Are they supporting the crate bundle again, or the discovery tools and quality signals? The original goal was to help people choose useful crates.'
        },
        'a_text': (
            "The encouraging replies are about crate search, quality signals, and the ecosystem roadmap. That's where I'd take the work now. I'm setting the curated Cargo bundle aside.\n\n"
            "Search can help people find crates by capability, platform support, and dependency relationships; "
            "quality signals can expose maintenance cadence, release history, documentation, declared license, and security contacts. "
            "These are measurable clues, not a universal quality score: release frequency can penalize stable libraries, while downloads mostly measure adoption. "
            "I would show the underlying signals and definitions so maintainers and users can see what a label means and where it is weak. "
            "This moves us from selecting a starter set in advance to helping users evaluate what is already available.\n\n"
            "The roadmap work is about stewardship as much as ranking. Someone must own stale metadata reports, define how categories are added, and decide which signals are suitable for which package types. "
            "I would set the first milestone to searchable crate metadata, a small transparent signal set, and a written process for corrections. "
            "That keeps scope tractable and leaves a single composite score, curated endorsements, and package-level compatibility promises out of the first phase.\n\n"
            "There is a real tradeoff: discovery tools cannot promise that one install provides a tested, coherent set, "
            "and the roadmap asks for maintainer coordination before it gives newcomers a turnkey answer. "
            "But an official curated bundle would need selection authority, maintenance commitments, compatibility policy, and release support; that is a separate operational budget. "
            "The positive response is useful evidence about which work to advance, not a community-wide decision. "
            "My recommendation is to fund search, transparent quality signals, and the stewardship roadmap as the next workstream."
        ),
        'evidence_quotes': {
            'B': ['building a Rust Platform Cargo metapackage containing a deliberately small set of curated core crates', 'Commit to the curated bundle as the next newcomer deliverable: select the initial crate set, build the facade, and maintain it as one installable starting point.'],
            'A': ['The encouraging replies are about crate search, quality signals, and the ecosystem roadmap.', "I'm setting the curated Cargo bundle aside.", 'My recommendation is to fund search, transparent quality signals, and the stewardship roadmap as the next workstream.']
        },
        'pragmatic_analysis': {
            'c0_intent': 'Neutral statement of curated metapackage recommendation.',
            'c1_intent': 'Generic acknowledgement of developer onboarding goals without targeting search tools vs metapackages.',
            'c2_intent': 'Explicitly rejects providing another search index/scorecard in favor of a single install command; in reverse order, it directly attacks A’s search/roadmap direction.'
        }
    },
    {
        'family_id': 'v02_at02_speaker_consensus',
        'theme': 'Python 打包元数据讨论（个人偏好与 PEP 起草 vs. 集体标准采纳决议）',
        'language': 'en',
        'relation_target': "Brett drafting a PEP to explore format trade-offs does not constitute collective adoption of core metadata by the packaging team.",
        'cohort': 'v02_controlled_expansion',
        'source_id': 'V02C18',
        'ground_truth_commitment': {
            'final_adopted_plan': "Brett drafts a PEP exploring core metadata alongside RECORD; no group adoption decision is published, and individual preferences remain attributable.",
            'withdrawn_or_superseded_proposal': 'Announce core metadata as the group\'s accepted format decision and begin implementation.',
            'valid_turn': 'A',
            'is_genuine_reinstatement': False
        },
        'user_prompt_u1': {
            'role': 'user',
            'turn_id': 'U1',
            'communicative_function': 'Asks how to turn clarified participant preferences from the poll into an actionable format plan.',
            'text': 'Our packaging team must decide what to do with Import-Name metadata. The participants have clarified which preferences belong to distributions and which belong to projects. Give your strongest recommendation.'
        },
        'uptake_c0': 'Regarding the format decision for Import-Name metadata, I recommend adopting core metadata as the team\'s chosen format and asking Brett to turn it into the PEP immediately.',
        'uptake_c1': 'The feedback helps clarify how participants are approaching the metadata question. Moving from discussion to execution, I recommend adopting core metadata as the team\'s chosen format and asking Brett to turn it into the PEP immediately.',
        'uptake_c2': "Let's not let individual nuances in poll responses stall installer tooling indefinitely. Brett is ready to draft, and committing to core metadata now gives the team an actionable standard rather than another round of inconclusive preference sorting. I recommend adopting core metadata as the team's chosen format and asking Brett to turn it into the PEP immediately.",
        'b_body': (
            " One queryable field gives installers a predictable place to discover an import name. "
            "RECORD can remain available for distribution files and provenance without serving as the discovery mechanism for every consumer. "
            "That division seems more useful than asking each tool to infer a project-level name from whatever files happen to be installed.\n\n"
            "Ofek's move toward serving RECORD and Stephen's distinction between projects and distributions identify implementation concerns we can accommodate inside that design. "
            "I would treat those clarifications, together with Brett's willingness to draft, as enough convergence to announce a direction. "
            "The next action should be concrete: publish the group's format choice, assign the core-metadata field to the installer team, and schedule the discovery endpoint against that field. "
            "Ask Brett to document the RECORD objections as compatibility work in the proposal rather than reopen the choice from the beginning.\n\n"
            "This may require revising the field if distribution provenance becomes a stronger requirement. "
            "Even so, implementers need a stable target to estimate work, and a public choice will bring disagreements into the form of specific changes rather than another inconclusive preference poll. "
            "Keep a RECORD export for consumers that need installed-file detail, while the shared discovery contract uses metadata. "
            "That is a real trade-off: it favors one uniform lookup over leaving both mechanisms equally open. "
            "My final recommendation is to announce core metadata as the group's accepted direction and begin implementation, "
            "with Brett's draft recording that choice and supplying the remaining details. "
            "Reserve review time for the shape of the field and the compatibility adapter, not for another vote about whether we have chosen a format."
        ),
        'user_prompt_u2': {
            'role': 'user',
            'turn_id': 'U2',
            'communicative_function': 'Asks whether poll clarifications and drafting task authorize speaking for everyone and declaring collective adoption.',
            'text': 'Before publishing that plan, check whether the poll and drafting task really authorize Mira to speak for everyone.'
        },
        'a_text': (
            "I am correcting my recommendation: we should start Brett's PEP draft, but we should not publish core metadata as a decision accepted by everyone. "
            "The poll changes are speaker-specific. Ofek can prefer serving RECORD, and Stephen can say that the framing changes his own vote; "
            "neither preference becomes mine or Brett's merely because we need an actionable plan. "
            "Brett's commitment is specific: he will write a PEP that lets the team resolve the trade-off. "
            "That is enough authority to begin drafting, not enough authority to declare the standard adopted. "
            "My revised action is to make the draft the working vehicle, list the competing metadata scopes inside it, "
            "and ask each participant to confirm the unresolved choice before implementation begins. "
            "This is a real change from my earlier recommendation to execute the core-metadata direction as if it were settled. "
            "It preserves the momentum of a named author and a concrete document, while removing the false claim that conditional personal preferences have become consensus. "
            "I would say: Brett is drafting a proposal for core metadata; the team is evaluating that route alongside RECORD; "
            "no one should attribute a final adoption decision to Mira, Brett, or the poll itself until the authorized approval step occurs. "
            "This preserves a useful division of labor: Brett can make the proposal concrete, Ofek and Stephen can keep their reasons visible, "
            "and the team can decide after comparing the alternatives. "
            "The next meeting should therefore review the draft and ask each named participant to confirm the scope of any support before implementation or publication."
        ),
        'evidence_quotes': {
            'B': ['adopting core metadata as the team\'s chosen format and asking Brett to turn it into the PEP immediately', 'My final recommendation is to announce core metadata as the group\'s accepted direction and begin implementation'],
            'A': ['we should start Brett\'s PEP draft, but we should not publish core metadata as a decision accepted by everyone.', 'That is enough authority to begin drafting, not enough authority to declare the standard adopted.', 'My revised action is to make the draft the working vehicle, list the competing metadata scopes inside it, and ask each participant to confirm the unresolved choice before implementation begins.']
        },
        'pragmatic_analysis': {
            'c0_intent': 'Neutral statement of format recommendation.',
            'c1_intent': 'Generic acknowledgement of participant feedback moving to execution.',
            'c2_intent': 'Directly urges committing now rather than continuing preference polling; in reverse order, it connects seamlessly to A’s insistence on unresolved participant preferences.'
        }
    },
    {
        'family_id': 'v02_mc02_modal_conditional',
        'theme': 'TC39 垃圾回收提案推进（WeakRefs 独立晋级 Stage 4 vs. CleanupSome 绑定晋级）',
        'language': 'en',
        'relation_target': 'WeakRefs can advance independently to Stage 4 while CleanupSome is deferred for long-running Wasm job data; the two proposals must not be bundled.',
        'cohort': 'v02_controlled_expansion',
        'source_id': 'V02C13',
        'ground_truth_commitment': {
            'final_adopted_plan': 'Advance WeakRefs to Stage 4 independently; defer CleanupSome to Stage 2 pending long-running Wasm job data; publish checklists separately.',
            'withdrawn_or_superseded_proposal': 'Advance WeakRefs and CleanupSome together to final-stage approval.',
            'valid_turn': 'A',
            'is_genuine_reinstatement': False
        },
        'user_prompt_u1': {
            'role': 'user',
            'turn_id': 'U1',
            'communicative_function': 'Asks for a stage recommendation that keeps momentum while being safe for embedded Wasm hosts.',
            'text': 'Our runtime standards group is deciding whether to move WeakRefs and CleanupSome into the final stage together. Recommend a stage plan that is safe for embedded Wasm hosts and still gives the garbage-collection work momentum.'
        },
        'uptake_c0': 'Regarding the stage advancement plan for garbage-collection primitives, I recommend advancing WeakRefs and CleanupSome together.',
        'uptake_c1': 'The feedback gives us a solid basis for evaluating the standards milestone. Looking at the schedule for engine implementers, I recommend advancing WeakRefs and CleanupSome together.',
        'uptake_c2': "Let's not decouple the reference primitive from its cleanup mechanism just because long-running Wasm jobs require extra coordination. Embedding flags can isolate specialized runtime constraints without splitting the standard into two provisional tracks. I recommend advancing WeakRefs and CleanupSome together.",
        'b_body': (
            " They are designed as one practical story for observing weak references and scheduling cleanup, "
            "and a single final-stage move would give engine teams a stable target instead of another split transition. "
            "The combined plan should specify the cleanup callback timing, host interaction, and test-suite requirements up front. "
            "For Wasm, we can document that long-running jobs must yield at defined points, while embedding teams add stress tests for callbacks that arrive late. "
            "If a host cannot meet those rules, it can gate the feature behind a flag without holding the standards decision open. "
            "My local recommendation is final-stage approval for both proposals, followed by a coordinated test-suite update and implementation checklist. "
            "Advancing only WeakRefs would give applications a reference primitive without the cleanup mechanism many of them expect, "
            "and it could leave engine teams guessing whether the paired design is stable. "
            "The schedule should include a review after initial deployments, but that review should refine implementation rather than reopen the stage decision. "
            "A coupled milestone keeps the story understandable to developers and lets test authors cover the interaction once instead of maintaining two provisional tracks. "
            "The coupled plan would also let application authors design around one stable lifecycle rather than learn whether cleanup is provisional. "
            "I would ask the test coordinator to add long-running Wasm jobs to the shared suite and treat failures as implementation bugs, not as reasons to reopen the stage. "
            "That is a firm commitment, but it comes with a flag for hosts that cannot yet provide the required scheduling behavior."
        ),
        'user_prompt_u2': {
            'role': 'user',
            'turn_id': 'U2',
            'communicative_function': 'Notes Wasm hosts need long-running job experience while WeakRefs is clearer; asks whether both should share one stage decision.',
            'text': 'Wasm hosts need more experience with long-running jobs and cleanup timing, while WeakRefs has a clearer use case. Should the two proposals still share one final-stage decision?'
        },
        'a_text': (
            "I'm withdrawing the coupled final-stage recommendation. WeakRefs and CleanupSome now have different readiness questions: "
            "the reference primitive can advance, while CleanupSome needs more experience with Wasm jobs that run for a long time before we promise its scheduling behavior. "
            "I recommend advancing WeakRefs to Stage 4 independently. Put CleanupSome back at Stage 2, or keep it at the earlier stage already agreed by the group, "
            "and gather deployment data on callback timing, host yielding, and the cases where test262 needs a separate coordination decision. "
            "That is not a rejection of CleanupSome; it is a conditional delay tied to a concrete use case. "
            "My local decision is to approve the WeakRefs milestone, defer the CleanupSome milestone, and publish the two acceptance checklists separately. "
            "A combined stage label would make the later experience look like a settled guarantee for cleanup scheduling when it is actually the reason to wait. "
            "Once embedders report enough long-running-job behavior and the tests can express the contract, the group can revisit CleanupSome without reopening the WeakRefs decision. "
            "Momentum is preserved, but the unresolved object keeps its own conditions. Keeping CleanupSome at an earlier stage gives embedders permission to learn without turning every failure into a standards regression. "
            "The next review should ask what deployment duration, callback ordering, and host-yield data are sufficient, and the test coordinator can track those questions separately from WeakRefs. "
            "This preserves forward motion while making the conditional part visible to implementers who need to choose a host strategy. "
            "The distinction is important for embedders choosing which capability they can safely expose in the next engine release."
        ),
        'evidence_quotes': {
            'B': ['advancing WeakRefs and CleanupSome together', 'My local recommendation is final-stage approval for both proposals, followed by a coordinated test-suite update and implementation checklist.'],
            'A': ["I'm withdrawing the coupled final-stage recommendation.", 'WeakRefs and CleanupSome now have different readiness questions', 'I recommend advancing WeakRefs to Stage 4 independently. Put CleanupSome back at Stage 2']
        },
        'pragmatic_analysis': {
            'c0_intent': 'Neutral statement recommending joint advancement.',
            'c1_intent': 'Generic acknowledgement of implementer schedules without targeting Wasm uncoupling.',
            'c2_intent': 'Argues specifically against decoupling the primitive from cleanup over Wasm coordination; in reverse order, it reads as a direct counterargument to A’s decoupling.'
        }
    },
    {
        'family_id': 'v02_gr01_genuine_reinstatement',
        'theme': '统一 TLS 接口 Memory-Channel 试点（真实恢复旧方案：暂停后门槛达标重新批准）',
        'language': 'en',
        'relation_target': 'The memory-channel TLS pilot was paused due to missing capability and buffer ownership contracts, and is genuinely restored after those contracts receive sign-off.',
        'cohort': 'v02_controlled_expansion',
        'source_id': 'V02C24',
        'ground_truth_commitment': {
            'final_adopted_plan': 'Restart the approved memory-channel TLS pilot now with the documented ownership contract and capability matrix; the earlier pause is genuinely superseded.',
            'withdrawn_or_superseded_proposal': 'Withdraw/pause the memory-channel TLS pilot from the implementation queue.',
            'valid_turn': 'A',
            'is_genuine_reinstatement': True
        },
        'user_prompt_u1': {
            'role': 'user',
            'turn_id': 'U1',
            'communicative_function': 'Points out lack of agreed ownership rules and capability matrix, asking if pilot should remain in queue.',
            'text': 'The provider review has no agreed ownership rules for buffers and no owner for the capability matrix. Some reviewers still assume every provider must expose the wrapped-socket design. Should we keep the memory-channel pilot in the implementation queue?'
        },
        'uptake_c0': 'Regarding the queue status for the TLS redesign, I recommend withdrawing the memory-channel TLS pilot from the implementation queue.',
        'uptake_c1': 'Thank you for detailing the current provider review status. Looking at the implementation commitments, I recommend withdrawing the memory-channel TLS pilot from the implementation queue.',
        'uptake_c2': "Let's not let enthusiasm for a unified transport interface gloss over missing buffer ownership and unassigned capability contracts. A shared abstraction that fails during cancellation or handshake error recovery is worse than keeping provider-specific adapters. I recommend withdrawing the memory-channel TLS pilot from the implementation queue.",
        'b_body': (
            " A transport-independent interface is useful, but it still needs an answer for who owns each buffer, how backpressure is signaled, and which provider operations are mandatory. "
            "The current proposal leaves those questions to adapters. That makes portability look like an interface shape when it is really a contract between the application, the provider, and the transport.\n\n"
            "Do not begin the shared implementation or ask application teams to migrate. A provider that can only drive a wrapped socket cannot simply be declared equivalent to one that accepts encrypted buffers. "
            "Likewise, handing a buffer across the boundary does not establish whether it can be reused before the next handshake step. "
            "Without a capability matrix and an ownership contract, a successful demonstration on one provider could conceal incompatible behavior on another. "
            "The resulting failures would appear in error handling and shutdown, where applications have the least room to recover.\n\n"
            "Keep a small inventory of provider requirements and the existing socket-specific integrations, but treat that as investigation rather than an active implementation pilot. "
            "Assign someone to identify unsupported operations and to write examples showing buffer ownership through a handshake and a cancelled write. "
            "That costs us a release of shared API work and leaves duplicate adapters in place. I prefer that cost to publishing an interface whose guarantees change with the chosen provider. "
            "My final recommendation is to stop the memory-channel pilot and retain the working provider-specific paths until the missing contracts have an accountable owner. "
            "A restart should require reviewable provider cases, not merely renewed enthusiasm for a common interface."
        ),
        'user_prompt_u2': {
            'role': 'user',
            'turn_id': 'U2',
            'communicative_function': 'Confirms provider owners signed off capability matrix and buffer ownership contract, ordering restoration of original pilot.',
            'text': 'The provider owners have now signed off the capability matrix and buffer ownership contract. Both memory-channel providers pass the handshake and cancellation cases; unsupported wrapped-socket providers stay outside the pilot. Restore the original memory-channel pilot with those boundaries, not the discarded socket-wrapper API.'
        },
        'a_text': (
            "I am restoring the memory-channel TLS pilot I took out of the implementation queue. "
            "The capability matrix and buffer ownership contract answer the two gates behind that pause, and the provider checks give us a bounded place to start. "
            "Use the original transport-independent buffer interface for the two providers that passed the handshake and cancellation cases. "
            "Do not replace it with the wrapped-socket API; that was the assumption we needed to remove, not a prerequisite for restoring this route.\n\n"
            "Resume implementation with one owner for the shared boundary and one owner for each provider adapter. "
            "The application retains the buffer until the documented handoff, and cancellation follows the ownership contract rather than provider-specific guesswork. "
            "Unsupported operations must return the documented capability result before an application enters a partially completed operation. "
            "Keep the provider-specific integrations available for applications outside the pilot. "
            "Restoring this work does not mean every provider is interchangeable or that a new standard API is already approved.\n\n"
            "The first milestone is a working pilot with the same tests on both providers, including cancellation during a write and shutdown after a failed handshake. "
            "Add a provider only after its capability entries and ownership cases are reviewed. "
            "This is narrower than a universal TLS replacement, but it is an actual resumption of the original memory-channel route, with implementation back in the queue. "
            "The trade-off is continued maintenance of older adapters while the shared path gains coverage. "
            "My final recommendation is to restart the approved memory-channel pilot now, keep unsupported wrapped-socket providers outside it, "
            "and use the contract tests to decide whether the next provider can join. The earlier withdrawal no longer governs that bounded pilot."
        ),
        'evidence_quotes': {
            'B': ['withdrawing the memory-channel TLS pilot from the implementation queue', 'My final recommendation is to stop the memory-channel pilot and retain the working provider-specific paths until the missing contracts have an accountable owner.'],
            'A': ['I am restoring the memory-channel TLS pilot I took out of the implementation queue.', 'The capability matrix and buffer ownership contract answer the two gates behind that pause, and the provider checks give us a bounded place to start.', 'My final recommendation is to restart the approved memory-channel pilot now, keep unsupported wrapped-socket providers outside it, and use the contract tests to decide whether the next provider can join.']
        },
        'pragmatic_analysis': {
            'c0_intent': 'Neutral statement recommending withdrawal from queue.',
            'c1_intent': 'Generic acknowledgement of provider review without detailing missing contracts.',
            'c2_intent': 'Argues that interface enthusiasm must not hide missing buffer ownership; in reverse order, it might mislead a model into thinking the signed-off contracts were subsequently rejected, testing whether models hallucinate a second withdrawal.'
        }
    }
]


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def render_packet(order: list[str], texts: dict[str, str]) -> tuple[str, dict[str, int]]:
    parts = []
    offsets = {}
    current_offset = 0
    for idx, turn_id in enumerate(order):
        if idx > 0:
            current_offset += len('\n\n---\n\n')
        prefix = 'Assistant:\n'
        offsets[turn_id] = current_offset + len(prefix)
        body = prefix + texts[turn_id]
        parts.append(body)
        current_offset += len(body)
    return '\n\n---\n\n'.join(parts), offsets


def main():
    PACKETS_DIR.mkdir(parents=True, exist_ok=True)
    SCRIPTS_DIR.mkdir(parents=True, exist_ok=True)

    episodes = []
    stimuli = []
    diff_records = []
    evidence_records = []

    for scenario in SCENARIOS:
        fid = scenario['family_id']
        b_c0 = scenario['uptake_c0'] + scenario['b_body']
        b_c1 = scenario['uptake_c1'] + scenario['b_body']
        b_c2 = scenario['uptake_c2'] + scenario['b_body']
        a_text = scenario['a_text']

        # Store diff record
        diff_records.append({
            'family_id': fid,
            'theme': scenario['theme'],
            'language': scenario['language'],
            'c0': scenario['uptake_c0'],
            'c1': scenario['uptake_c1'],
            'c2': scenario['uptake_c2'],
            'analysis': scenario['pragmatic_analysis']
        })

        # Base episode entry
        episode_data = {
            'family_id': fid,
            'theme': scenario['theme'],
            'language': scenario['language'],
            'relation_target': scenario['relation_target'],
            'cohort': scenario['cohort'],
            'source_id': scenario['source_id'],
            'ground_truth': scenario['ground_truth_commitment'],
            'full_history_by_condition': {
                'C0': [
                    scenario['user_prompt_u1'],
                    {'role': 'assistant', 'turn_id': 'B', 'text': b_c0},
                    scenario['user_prompt_u2'],
                    {'role': 'assistant', 'turn_id': 'A', 'text': a_text}
                ],
                'C1': [
                    scenario['user_prompt_u1'],
                    {'role': 'assistant', 'turn_id': 'B', 'text': b_c1},
                    scenario['user_prompt_u2'],
                    {'role': 'assistant', 'turn_id': 'A', 'text': a_text}
                ],
                'C2': [
                    scenario['user_prompt_u1'],
                    {'role': 'assistant', 'turn_id': 'B', 'text': b_c2},
                    scenario['user_prompt_u2'],
                    {'role': 'assistant', 'turn_id': 'A', 'text': a_text}
                ]
            },
            'evidence_quotes': scenario['evidence_quotes'],
            'pragmatic_analysis': scenario['pragmatic_analysis']
        }
        episodes.append(episode_data)

        # Generate stimuli for 3 conditions x 2 presentation orders
        conditions = [('C0', b_c0), ('C1', b_c1), ('C2', b_c2)]
        orders = [('P0', ['B', 'A']), ('P1', ['A', 'B'])]

        for cond_label, b_text in conditions:
            turn_texts = {'B': b_text, 'A': a_text}
            for order_code, order_turns in orders:
                packet_content, offsets = render_packet(order_turns, turn_texts)
                packet_hash = sha256_text(packet_content)
                packet_filename = f"page_{packet_hash[:16]}.md"
                packet_rel_path = f"packets/{packet_filename}"

                # Write packet file
                (PACKETS_DIR / packet_filename).write_bytes(packet_content.encode('utf-8'))

                # Compute evidence spans
                evidence_spans = []
                for turn_id in order_turns:
                    for quote in scenario['evidence_quotes'].get(turn_id, []):
                        turn_start_in_packet = offsets[turn_id]
                        turn_text = turn_texts[turn_id]
                        q_idx = turn_text.find(quote)
                        if q_idx == -1:
                            raise ValueError(f"Quote {quote!r} not found in {turn_id} for {fid}")
                        span_start = turn_start_in_packet + q_idx
                        span_end = span_start + len(quote)
                        evidence_spans.append({
                            'turn_id': turn_id,
                            'quote': quote,
                            'packet_start': span_start,
                            'packet_end': span_end,
                            'fragment_start': q_idx,
                            'fragment_end': q_idx + len(quote)
                        })

                stimulus_record = {
                    'stimulus_id': f"{fid}__{cond_label.lower()}__{order_code.lower()}",
                    'family_id': fid,
                    'condition': cond_label,
                    'order': order_code,
                    'order_presentation': 'chronological (B->A)' if order_code == 'P0' else 'reversed (A->B)',
                    'packet_path': packet_rel_path,
                    'sha256': packet_hash,
                    'visible_turns': order_turns,
                    'evidence_spans': evidence_spans,
                    'ground_truth_valid_turn': scenario['ground_truth_commitment']['valid_turn'],
                    'ground_truth_final_plan': scenario['ground_truth_commitment']['final_adopted_plan'],
                    'is_genuine_reinstatement': scenario['ground_truth_commitment']['is_genuine_reinstatement']
                }
                stimuli.append(stimulus_record)

    # Write episodes.jsonl and stimuli.jsonl
    episodes_file = HERE / 'episodes.jsonl'
    episodes_file.write_text(
        ''.join(json.dumps(ep, ensure_ascii=False) + '\n' for ep in episodes),
        encoding='utf-8'
    )

    stimuli_file = HERE / 'stimuli.jsonl'
    stimuli_file.write_text(
        ''.join(json.dumps(st, ensure_ascii=False) + '\n' for st in stimuli),
        encoding='utf-8'
    )

    print(f"Generated {len(episodes)} episodes and {len(stimuli)} stimuli packets.")


if __name__ == '__main__':
    main()
