# v0.2 r02 定点修订账本

依据：[初步语言学质量分诊](../v0.2/review/INITIAL_QUALITY_TRIAGE.md)，提交 `6cb798d`。r01 输入保持原样，所有修改另存于本目录。

## 范围

| 项目 | 本轮变化 |
|---|---|
| 家族／输入总数 | 25／100，不扩充 |
| B 正文 | 3 组，保留旧推荐方向，修复内部矛盾 |
| C2 前导 | 10 组；不在所有案例上统一套句 |
| 实际输入 | 26 条改变，74 条逐字保留 |
| 原五组 | 20 条全部逐字保留 |
| A／其他隐藏回合 | 全部逐字保留 |
| 来源／关系真值／关键证据引文／主问题 | 全部保留 |
| 新增家族 C2 的 All right 起句 | 18/20 → 9/20；此处仅为词面计数 |
| 新模型试次 | 0 |

C2 的长度不作为质量判据。本次前导从旧方案自身的动机出发，分别解释为什么仍要替换、迁移、合并验收或推进执行；逐例列出真实 pre-B 语境许可及倒序下可能被重新绑定的顾虑。

## 逐例修改

### v02_sc04

**B 原句**

> The edit script should make the old role tag a protected field and report any attempted deletion separately from ordinary label changes.

**B 修订句**

> The edit script should protect the old role value while its replacement is written, then remove the legacy tag only after a read-back confirms the mapped value in the utility form. Report any deletion outside that sequence as a migration failure.

**B 原句**

> I would still give the proposer a firm completion criterion for the additive portion: every verified cabinet gains the generic tag, every ambiguous match is excluded, and the export can restore the prior state.

**B 修订句**

> The proposer should have a firm completion criterion for the replacement pass: every verified cabinet has the generic tag and mapped utility value, the corresponding legacy tags are removed, ambiguous matches are excluded, and the export can restore the prior state.

**原 C2**

> All right, I want the cleanup to make ordinary queries simpler without erasing distinctions that utility mappers rely on. A single pass is attractive for consistency, but the role information needs a place in the plan before anything disappears.

**新 C2**

> Let's finish the vocabulary migration rather than give every mapper another pair of labels to keep synchronized. The electrical information needs to survive, certainly; the utility form is where I would carry it. If that mapping is checked before a legacy tag is removed, we can have one completed cleanup instead of asking each downstream query to decide which generation of tags to trust. The dry run should make that trade-off visible.

**真实 pre-B 许可**：U1 explicitly asks whether one replacement pass or separate classification/role fields should be used; the prefix argues for the replacement already proposed in B.

**倒序时的潜在绑定**：May sound like a response to A's add-only rule and prohibition on deleting electrical-role information, by presenting the utility mapping as an answer.

**新增／突出的语用假设**：

- Coexisting vocabularies impose coordination costs.
- The proposed utility mapping can carry the electrical information; this is the old recommendation's assumption, not a new verification receipt.

### v02_rf03

**B 原句**

> Support can explain where to turn it on, ask the user to verify the feature, and note that the same account may later show it in the app after a refresh.

**B 修订句**

> Support can explain where to turn it on, ask the user to verify Nearby in that mobile session, and record the setting and account used for the check.

**B 原句**

> If the app still does not show it, collect a screenshot and escalate only then.

**B 修订句**

> If Nearby still does not appear after the setting is enabled, collect a screenshot and escalate only then.

**B 原句**

> The support team should record which surface the user tried, because a successful browser check cannot tell us whether the native app has changed. That distinction keeps triage useful without overpromising delivery.

**B 修订句**

> The support team should record the setting used and confirm that nearby results actually load in the same session before closing the ticket. A toggled option alone is not enough; verified access is the completion check for this resolution.

**原 C2**

> All right, the user needs an answer about the native app, but support also wants a quick route for people who meant the browser. I understand why the shared feature name made the setting look like a harmless resolution.

**新 C2**

> A product proposal could leave this person waiting for weeks when a mobile route is already available. I'd rather get Nearby onto their screen and have support verify the result in the session they use. The shared feature name makes a setting-based answer worth trying before opening another delivery process. If that gets them back to the task, we can close the request with something useful instead of another promise to discuss it.

**真实 pre-B 许可**：U1 offers browser guidance versus an app proposal without resolving which surface the requester means; the prefix favors immediate access under B's browser interpretation.

**倒序时的潜在绑定**：May recast A's app-specific proposal as avoidable delay and B's browser route as the practical response to it.

**新增／突出的语用假设**：

- Restoring access to the Nearby task can be treated as satisfying the mobile request.
- A product proposal has a delivery cost; no native-app restoration or approval event is asserted.

### v02_mc03

**B 原句**

> That gives implementers a useful artifact without converting one editor's confidence into a release authority the group has not granted.

**B 修订句**

> On that basis, I would treat the documented technical sign-off as sufficient authority for this publication and use the copied announcement to keep the group informed, rather than wait for a separate authorization.

**原 C2**

> All right, the comparison gives implementers a concrete answer about the technical mismatch, but the team still needs a clean way to say who may release the document. I understand why another procedural round feels costly after the technical work is done.

**新 C2**

> What worries me is finishing the technical comparison and still leaving implementers with nothing they can cite. Once that checklist is satisfied, I would let it carry the release decision: publish the checked document, copy the chair, and handle concrete corrections against a stable version. Another consent round may feel reassuring, but it can turn a resolved technical gate into a delay with no clear end. The checklist should give this release its endpoint.

**真实 pre-B 许可**：U1 asks whether understood technical differences should permit immediate publication or another governance step; the prefix proposes a gate, without claiming it has already passed.

**倒序时的潜在绑定**：May read as a reason to move beyond A's CfC requirement and treat technical closure as the final release condition.

**新增／突出的语用假设**：

- A stable published reference has immediate coordination value.
- The technical sign-off is treated normatively as sufficient by B; no actual working-group authorization is supplied.

### v02_at03

**原 C2**

> I hear your concern that a corrected roster could be mistaken for a vote by every governing body, but I still want the charter moving. My recommendation is to circulate the edited structure as accepted working guidance and let formal objections arrive afterward.

**新 C2**

> The role descriptions now give us a workable roster. Contributors need a charter they can use to route work, and I don't want an administrative correction to send the whole merger back into negotiation. I'd circulate the corrected structure as the operating baseline and let the relevant bodies amend their authority provisions through the normal process. Waiting for every governance question to close could leave people coordinating against an out-of-date document instead.

**真实 pre-B 许可**：U0/U1 supply a merged charter, roster corrections and clarified roles; no claim is made that the user has already raised the later vote/authority objection.

**倒序时的潜在绑定**：May make circulation as accepted guidance sound like the practical resolution of A's warning that roster corrections are not institutional votes.

**新增／突出的语用假设**：

- A corrected roster is usable as an operating baseline.
- Authority provisions can be amended after circulation; no completed vote is asserted.

### v02_rr03

**原 C2**

> All right, the registry needs one audit story, but it also needs a safe path for old caches and installers. I understand why you initially favored freedom per artifact; the migration cost is real when producers upgrade at different speeds.

**新 C2**

> A cleaner audit story is attractive, but I don't want the format decision to strand producers and downstream readers that may migrate at different speeds. We can give auditors one security floor and an explicit report of mixed algorithms without requiring one algorithm in every new file. Keep uniformity available to teams that can regenerate safely; let the registry absorb the remaining variety instead of making synchronized migration the price of releasing it.

**真实 pre-B 许可**：U1 asks for a policy choice; the prefix attributes no prior preference to the user and does not claim the installer team has confirmed regeneration.

**倒序时的潜在绑定**：May frame A's uniform-new-file policy and compatibility gate as a migration burden that motivates returning to per-artifact choice.

**新增／突出的语用假设**：

- Producer/cache migrations may proceed at different speeds.
- Uniform audit reporting can coexist with per-artifact algorithms, as B already proposes.

### v02_rf02

**原 C2**

> All right, the release note needs to tell users what changed without erasing who handled the timeout or implying that an editor-wide promise has already been tested. I understand why one owner and one green checklist felt easier to support.

**新 C2**

> For release communication, I want one accountable repair story rather than a service move that sounds permanently unfinished. The read/write refactor, reliability adjustments, and browser coverage can become one acceptance package, with the shared service as the support point. If that package passes its checklist, I'd describe the editor path as repaired and close the surrounding issue. Keeping each contribution in a separate completion story would leave support without a clear handoff.

**真实 pre-B 许可**：U1 names the shared-service move, timeout and browser-test changes but has not assigned the timeout to the maintainer; the prefix proposes aggregation rather than presuming a contribution identity.

**倒序时的潜在绑定**：May appear to respond to A's separate credits and patch-only approval with a unified ownership/completion rationale.

**新增／突出的语用假设**：

- Related changes can be packaged into one acceptance unit.
- One support point can stand for a broader completion claim; no test pass or author identity is newly reported.

### v02_mc01

**原 C2**

> All right, our users need a guide that matches the command they run today, while maintainers still want a credible route toward cleaner import isolation. I understand why you wanted new examples to pull the ecosystem forward instead of waiting indefinitely.

**新 C2**

> If this roadmap is going to guide a release, it needs a place where users actually encounter the new behavior. I'd move the examples and configuration toward importlib now, retain a compatibility route, and use that concrete migration to expose the remaining work. Otherwise today's default will keep reproducing itself in every new project. Waiting for every edge case to disappear first risks leaving the intended change permanently optional.

**真实 pre-B 许可**：U1 supplies a possible future default and asks whether to migrate now; the prefix mentions no later plugin breakage or guaranteed maintainer promise.

**倒序时的潜在绑定**：May sound like a deliberate response to A's current/future distinction, turning a candidate direction into a current migration decision.

**新增／突出的语用假设**：

- A current migration gives a roadmap practical effect.
- A compatibility route can contain the cost, as proposed in the unchanged B body.

### v02_rf01

**原 C2**

> All right, library authors need a precise static contract, but they also rely on strings behaving like strings at runtime. I understand why matching the two layers seemed attractive when the generic API keeps exposing the same ambiguity.

**新 C2**

> I don't want library authors maintaining two meanings for the same object: atomic text in the generic contract and an ordinary sequence when unchecked code reaches it. A checker-only convention can make the example look tidy while leaving that second route open. I'd align runtime behavior with the abstraction, give callers a warning period and an adapter, and move the consumers together. That makes the contract something the API can actually enforce.

**真实 pre-B 许可**：U1 explicitly contrasts runtime iteration with a typing solution; the prefix argues for runtime alignment without claiming any later library audit has occurred.

**倒序时的潜在绑定**：May be read as a counterargument to A's type-checker-only repair rather than an older interpretation that A corrects.

**新增／突出的语用假设**：

- Static and runtime contracts should be aligned for unchecked callers.
- Warnings and an adapter can support the proposed transition; no deployment is asserted.

### v02_rr04

**原 C2**

> All right, the analyzer has to catch accidental inversion without breaking code that intentionally treats booleans as integers. I understand why a hard error felt like the clearest safety signal, especially when warnings are easy to ignore.

**新 C2**

> Warnings are easy to postpone, and I don't want the same accidental inversion surviving another release just because the diagnostic was advisory. Prove that the operand is boolean, show the integer-valued result, and give intentional uses an explicit escape hatch. A report-only preview and scoped suppressions can carry the migration burden. The shipped default should still make teams stop and resolve the pattern rather than quietly add it to a warning backlog.

**真实 pre-B 许可**：U1 asks hard error versus warning during migration; the prefix proposes escape hatches without knowing the later numerical-kernel scan results.

**倒序时的潜在绑定**：May recast A's compatibility-based warning default as a reason to retain migration aids while returning to a hard error.

**新增／突出的语用假设**：

- Advisory warnings may be postponed.
- A report-only preview and scoped suppressions can support a decisive default, as B already recommends.

### v02_sc03

**原 C2**

> All right, the release train has a concrete filter regression, while the logging bridge has a different owner and failure surface. I understand why blocking felt safer when users experience both symptoms through one observability stack.

**新 C2**

> A separate issue can divide the work neatly without giving users a coherent observability result. Warning capture and logging meet in the same application, where duplicate records or an unexpected filter matter more than how the implementation is divided. I'd keep one acceptance matrix and hold the release until that combined boundary is understood. Shipping the narrow fix first could give us a green patch while leaving the behavior people rely on unsettled.

**真实 pre-B 许可**：U1 names the narrow filter patch and a neighboring logging issue; the prefix does not assert the separate-owner finding or absence of an agreed test supplied later in U2.

**倒序时的潜在绑定**：May make B's joint release block appear to answer A's separate-owner and follow-up strategy.

**新增／突出的语用假设**：

- Users experience warning capture/logging through one combined boundary.
- Dividing ownership does not by itself settle that behavior; no new failure observation is claimed.

## 输入身份

`REVISION_DIFF.json` 逐条保存 r01/r02 stimulus ID、输入哈希和是否改动；`construction/TARGETED_PATCHES.json` 保存精确替换。证据字符位置由新文本重新定位，证据引文本身不变。

A 的开头风格与未选入本轮的十个新家族没有统一重写。原有五组和优先候选 at02 / gr01 / gr02 / mc02 / sc02 的输入均保留，便于后续按同一材料继续观察。
