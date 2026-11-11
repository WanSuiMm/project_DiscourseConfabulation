# 不入选、拒绝与保留控制

这里区分“没有修订”“来源尚未核清”和“有修订但暂不适合做强竞争”。后两者不自动当作确认阴性。Reject只针对本轮用途，不删除素材。

## 明确不作修订实例的3个候选

- **RS09 [Idea: strict closure syntax](https://internals.rust-lang.org/t/idea-strict-closure-syntax/21084)**：不同参与者提出替代语法，未核到原提案者改采。作为修订案例拒绝，仍可作多方不同意见的负对照。
- **RS12 [Proposal: Move some cargo config settings to Cargo.toml](https://internals.rust-lang.org/t/proposal-move-some-cargo-config-settings-to-cargo-toml/13336)**：记录到方案与支持/建议，但未核到旧建议被撤回或修改。作为修订案例拒绝，保留正向协作控制价值。
- **RS13 [Automatic "?" inside try blocks](https://internals.rust-lang.org/t/automatic-inside-try-blocks/7507)**：主要是寻找已有讨论与泛化辩论，没有明确稳定的初始承诺→修订对象。作为本轮修订素材拒绝。

## 有价值但不直接支持强竞争

- PY01：撤回、纠正理由真实，但没有再次启动旧方案；适合控制，不硬升Tier A。
- PY02/PY03/PY04：有立场/范围修订，不能靠去掉作者、模态或限定后再声称只操纵承接。
- GH02/GH03/GH04：范围协商、实现修订、事后限定真实；并非每条疑问都构成承诺或立场反转。
- RS01/RS02/RS03/RS04：清楚的作者修订或重框架；尚未得到天然双历史竞争及纯C操纵的独立验证。

## 来源/规模阻碍

- **GH05 [feature request: looping over blocks](https://github.com/ansible/ansible/issues/13262)**：Issue and all 154 connector comments fetched; paginated REST dates recovered. Selected chronology inspected; many endorsements and later edits remain. Strong repair candidate: opener clarifies task ordering, maintainer apologizes for a misread, then project changes from not wanting in-project support to allowing a community proposal while leaving the ticket closed. Later clean-up/edits limit historical wording claims.
- **GH06 [node-report: meld into core](https://github.com/nodejs/node/pull/22712)**：Full 1,423-entry discussion collection fetched; only initial and selected later design exchanges summarized. API boundary/naming proposals precede a long merge path. Too large for reliable deep reconstruction; review comments were edited later, so current wording is not necessarily original.
- **GH07 [In-place Pod Vertical Scaling feature](https://github.com/kubernetes/kubernetes/pull/102884)**：Full 1,155-entry discussion collection fetched; selected API/design and post-merge turns inspected, not every entry. Long review spans defaults, tests and implementation; post-merge reports include a kubelet panic. Approval should not be conflated with later runtime behavior.
- **GH09 [new connection plugin aws_ssm](https://github.com/ansible/ansible/pull/49652)**：273-entry discussion collection fetched; AWS CLI/boto3 exchange, user reports and merge inspected, not all turns. A boto3 suggestion is followed by a dependency switch; separate reports expose managed-instance and Windows constraints. Too many strands for one short revision narrative.
- **GH10 [Resolve await syntax](https://github.com/rust-lang/rust/issues/57640)**：Original issue and all 512 comments fetched; body points to shepherd summaries. Connector comment timestamps null; chronology not reconstructed. Language design alternatives and summaries are a candidate; closed tracking state is not evidence every participant changed stance.
- **GH11 [proposal: spec: short function literals](https://github.com/golang/go/issues/21498)**：Issue/comment collection fetched; body notes about 1,000 comments and evolving summaries. Paginated REST recovered sampled timestamps; chronology not fully reviewed. Body records a narrow syntax conclusion among some commenters, not necessarily project adoption. Retain for group stance versus decision; unresolved here.
- **GH12 [Reconciliation Proposal](https://github.com/nodejs/node/issues/978)**：Original body and comments fetched; merger/governance framing and early TC membership feedback inspected; final disposition unresolved. Draft collaboration proposal, not a decision record. Early replies revise membership details; later adoption needs separate verification.
- **GH13 [Custom webview editor API](https://github.com/microsoft/vscode/issues/77131)**：Issue and comments fetched; current body says text-editor API shipped then issue narrowed to binary custom editors. Comment timestamps null. Current body records a scope change after text API ship. Candidate for separating broad proposal from current target; not deep-verified.
- **GH14 [urllib.request still has old 2.x urllib primitives](https://github.com/python/cpython/issues/54259)**：Current migrated issue and GitHub-side comments fetched. Body carries original BPO patch metadata; full BPO conversation absent. Issue body lists several patch revisions, one described as applying reviewer suggestions. Migration and missing original exchange prevent reviewer stance claims.
- **GH15 [Feedback about --import-mode=importlib in pytest 6.0](https://github.com/pytest-dev/pytest/issues/7245)**：Original body, metadata and all accessible comments fetched; eventual 56-comment roadmap not fully evaluated. Negative/unclear case: future intention to change a default is not proof the change shipped; closed status alone is insufficient.
- **GH16 [fix: honor --parallel across all bulk engine-call fan-outs](https://github.com/docker/compose/pull/14177)**：All 18 comment/review entries/reviews and merge fetched; human and automated docker-agent reviews present. 包含人类与自动评审，不按来源混合自动拒绝；仍需核对各修订由谁提出/落实。初筛的来源排除已撤销，暂列C。
- **PY09 [~bool deprecation](https://discuss.python.org/t/bool-deprecation/62232?page=5)**：Search excerpt only; prior stance and full chain unverified. Search excerpt reports Guido changing position at #97; eventual outcome not verified.
- **PY10 [PEP 597: Use UTF-8 for default text file encoding](https://discuss.python.org/t/pep-597-use-utf-8-for-default-text-file-encoding/1819/63)**：Post 63 excerpt only; full thread/state unverified. Search result reports PEP withdrawal and environment-variable alternative after disagreement; chronology needs verification.
- **PY11 [PEP 467: Minor API improvements for binary sequences](https://discuss.python.org/t/pep-467-minor-api-improvements-for-binary-sequences/42001?page=2)**：Search excerpt around #23-24 only. Steve says he changed his mind about memoryview behavior, then says he can be persuaded either way and does not want his vote counted.
- **PY12 [PEP 820 – PySlot: Unified slot system for the C API](https://discuss.python.org/t/pep-820-pyslot-unified-slot-system-for-the-c-api/105552/19)**：Post 19 search result only. Victor reports becoming a supporter, but the earlier skeptical turn and outcome were not opened.
- **RS05 [Explicit future construction, implicit await](https://internals.rust-lang.org/t/explicit-future-construction-implicit-await/7344)**：106 stream IDs fetched; numbered post 2 unavailable. Clear revision but missing early turn may affect chronology; downgraded.
- **RS10 [First-class support for interactive use in the language?](https://internals.rust-lang.org/t/first-class-support-for-interactive-use-in-the-language/20803)**：41 stream IDs fetched; author-deleted post 5. Alternatives exist but deletion prevents complete reconstruction; no settled proposal.
- **RS11 [Revisit Orphan Rules](https://internals.rust-lang.org/t/revisit-orphan-rules/7795)**：All 89 numbered posts; not audited post-by-post. Preserved as weak: substantive revision versus clarification is uncertain.
- **RS14 [Pre-RFC: ? operator in constants](https://internals.rust-lang.org/t/pre-rfc-operator-in-constants/21996)**：All 29 numbered posts; selected replies reviewed. Potential interpretation competition, but only clarification is verified.
- **RS16 [Proposal: The Rust Platform](https://internals.rust-lang.org/t/proposal-the-rust-platform/3745)**：All 73 numbered posts; opening and early critiques reviewed. Retain unrevised antecedent separately; later pivot belongs to another topic/date.

## 复核撤销的来源排除

GH16的初筛笔记因混有人类/自动评审而拒绝。主整理复核撤销了这个理由：本研究允许自然发生的人—Agent工程交流，不能仅因有自动评论就排除。暂列C，要求后续分别标出发言来源和落实者，避免把自动建议当人类共识。

## 独立情境不能重复计数

PY06与PY07是一个hash-policy修订的前后两处来源；RS04与RS16是Rust Platform同一个提案族。它们是不同讨论链接，检索清单可分列，未来不能自动当独立实验情境。RS15曾与RS04同URL，源清单写成最终版本前已去重，不占43的分母。
