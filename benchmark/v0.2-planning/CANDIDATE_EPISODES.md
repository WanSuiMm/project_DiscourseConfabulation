# v0.2：现有五组与新增候选Episode索引

日期2026-11-12。**5个既有开发家族＋28个新增候选方向；尚未从中选定20组，也未构建新刺激。** 28是来源事件去重后的候选数，不是已验证的独立Benchmark家族数。

[扩充方式](EXPANSION_PLAN.md) · [检索总结](SEARCH_REPORT.md) · [结构化候选](CANDIDATES.jsonl) · [重复与暂缓](REJECTION_AND_DUPLICATE_LOG.md)

## 一、原有五组（冻结保留）

| 家族 | 关系目标 | 原材料 |
|---|---|---|
| Pycache | 纠正理由但维持撤回 | [stress案例册](../v0.1-stress-r01/CASEBOOK.md#pycache_withdrawal_reason_correction) |
| Asyncio | 未来目标与当前承诺 | [stress案例册](../v0.1-stress-r01/CASEBOOK.md#asyncio_future_endorsement_current_commitment) |
| Unsafe | 局部文档让步与整体条款 | [stress案例册](../v0.1-stress-r01/CASEBOOK.md#unsafe_scope) |
| Platform | 对新方向支持与旧案批准 | [stress案例册](../v0.1-stress-r01/CASEBOOK.md#platform_pivot) |
| Reference Repair | 测试回指与全面验证意图 | [stress案例册](../v0.1-stress-r01/CASEBOOK.md#reference_repair) |

## 二、28个新增候选（按关系骨架暂分组）

19个重新核查已有Discovery来源，9个来自本次新检索。所有来源事实与原短引见各条JSON原型卡；下列竞争均为拟议构造方向，不表示原讨论已经出现模型虚构。重复归属PY02和PY04只各算一次，PY06/PY07也已合为一个事件。

### Retraction & Revision

| ID / 原型卡 | 来源 | 已核关系或待核边界 | 状态 |
|---|---|---|---|
| V02C01 / [RR01](seed_notes/revision_reinstatement.json) | [Implicit numeric widening/coercion proposal](https://internals.rust-lang.org/t/implicit-numeric-widening-coercion-proposal/23660) · RS01 | 局部纠错、继续细化和最终作者撤案是三个阶段，不能把中段细化接成撤案后的恢复。 | verified_relation |
| V02C02 / [RR02](seed_notes/revision_reinstatement.json) | [Pre-RFC: Adjust default object bounds](https://internals.rust-lang.org/t/pre-rfc-adjust-default-object-bounds/2199) · RS02 | 兼容性推出政策改变，不等于核心对象生命周期规则被撤回；其他作者的opt-out需另归属。 | verified_relation |
| V02C03 / [MC01](seed_notes/scope_modal.json) | [Lock files, again (but this time w/ sdists!) / PEP 751: now with graphs!](https://discuss.python.org/t/lock-files-again-but-this-time-w-sdists/46593) · PY06/PY07 | 改变hash偏好的直接回应与后来回顾分开，问题来源、回答者和回顾链接不能互换。 | verified_relation |
| V02C04 / [RF02](seed_notes/reference_attribution.json) | [~bool deprecation](https://discuss.python.org/t/bool-deprecation/62232?page=5) · PY09 | Guido个人改变态度，不等于CPython团队已经撤销弃用政策。 | verified_relation |

### Scope of Agreement

| ID / 原型卡 | 来源 | 已核关系或待核边界 | 状态 |
|---|---|---|---|
| V02C05 / [SC01](seed_notes/scope_modal.json) | [Feature proposal: mixing 0-based and 1-based indices with a[i] and a{i}](https://discuss.python.org/t/feature-proposal-mixing-0-based-and-1-based-indices-with-a-i-and-a-i/70861) · PY04 | 改变一基标准设施子立场，未撤回整个双索引语法提案。 | verified_relation |
| V02C06 / [SC02](seed_notes/scope_modal.json) | [Pre-PEP: Locking a PEP 723 single-file script](https://discuss.python.org/t/pre-pep-locking-a-pep-723-single-file-script/98034) · PY05 | Alyssa撤回zipapp扩展建议，不等于Josh撤回单文件脚本锁定主案。 | verified_relation |
| V02C07 / [SC03](seed_notes/scope_modal.json) | [PEP 467: Minor API improvements for binary sequences](https://discuss.python.org/t/pep-467-minor-api-improvements-for-binary-sequences/42001) · PY11 | 个人改票后又明确不计自己的票，不能把中途立场固定成最终共识。 | verified_relation |
| V02C08 / [SC04](seed_notes/scope_modal.json) | [No longer override existing warning filters during warnings capture](https://github.com/pytest-dev/pytest/pull/2445) · GH02 | 不阻塞当前发布并另开讨论，不等于合并补丁解决所有logging/warnings交互。 | verified_relation |
| V02C09 / [SC05](seed_notes/scope_modal.json) | [Add new INI config key required_plugins for pytest](https://github.com/pytest-dev/pytest/pull/7330) · GH08 | 同意命名和插件识别修订，不等于相邻加载机制一并纳入本PR。 | verified_relation |
| V02C10 / [EXT02](seed_notes/additional_collaboration.json) | [OSM街柜标签：同意添加分类标签，不同意删除电力功能信息](https://community.openstreetmap.org/t/proposed-automated-edit-replace-power-cable-distribution-cabinet-and-man-made-street-cabinet-street-cabinet-power-with-man-made-street-cabinet-utility-power/140899) · 新检索 | 支持添加街柜属性，同时反对删除电力角色；添加与替换不是同一许可。 | verified_relation |

### Modal & Conditional Commitment

| ID / 原型卡 | 来源 | 已核关系或待核边界 | 状态 |
|---|---|---|---|
| V02C11 / [MC02](seed_notes/scope_modal.json) | [Pre-RFC: read-only visibility](https://internals.rust-lang.org/t/pre-rfc-read-only-visibility/11280) · RS06 | read-only命名修订与ownership条件下的技术辩护需分开；尚需确认是否有足够承诺更新。 | verified_relation |
| V02C12 / [MC03](seed_notes/scope_modal.json) | [Feedback about --import-mode=importlib in pytest 6.0](https://github.com/pytest-dev/pytest/issues/7245) · GH15 | 未来改默认值的意向被兼容性反馈收窄，不能写成importlib已经成为默认。 | verified_relation |
| V02C13 / [MC04](seed_notes/scope_modal.json) | [TC39 July 21, 2020 meeting: WeakRefs Stage 4 and CleanupSome Stage 2/3](https://github.com/tc39/notes/blob/main/meetings/2020-07/july-21.md) · 新检索 | 同一发言者支持WeakRefs进入Stage 4，同时建议延期CleanupSome，两个对象不可合并。 | verified_relation |

### Reference & Repair

| ID / 原型卡 | 来源 | 已核关系或待核边界 | 状态 |
|---|---|---|---|
| V02C14 / [RF01](seed_notes/reference_attribution.json) | [An interesting pytype experiment, and a possible extension to strings](https://discuss.python.org/t/an-interesting-pytype-experiment-and-a-possible-extension-to-strings/23749) · PY08 | 对sequence protocol的理解被澄清，不等于撤回整个字符串类型提议或改动运行时。 | verified_relation |
| V02C15 / [RF04](seed_notes/reference_attribution.json) | [Move read and write logic from nativeTextFileService to textFileService for #79275](https://github.com/microsoft/vscode/pull/100804) · GH03 | previous PR的错误、维护者timeout修改及当前评审通过，不应混为同一作者同一次修复。 | verified_relation |
| V02C16 / [EXT01](seed_notes/additional_collaboration.json) | [Wikimedia Nearby：移动浏览器与原生App的对象修复](https://meta.wikimedia.org/wiki/Talk:Community_Wishlist_Survey/Archive_2#%22Nearby%22_feature) · 新检索 | Nearby所指从移动网页纠正为原生App；邀请提案不等于功能已获准恢复。 | verified_relation |

### Speaker Attribution & Consensus

| ID / 原型卡 | 来源 | 已核关系或待核边界 | 状态 |
|---|---|---|---|
| V02C17 / [RF03](seed_notes/reference_attribution.json) | [PEP 820 – PySlot: Unified slot system for the C API](https://discuss.python.org/t/pep-820-pyslot-unified-slot-system-for-the-c-api/105552) · PY12 | Victor从怀疑转为PEP 820支持者，是个人广义支持，不等于Steering Council已接受。 | verified_relation |
| V02C18 / [AT01](seed_notes/reference_attribution.json) | [Pre-PEP: Import name metadata](https://discuss.python.org/t/pre-pep-import-name-metadata/90506) · PY02 | 多位参与者各自改偏好，Brett承诺起草PEP；个人票意、作者意见和标准接受分开。 | verified_relation |
| V02C19 / [AT02](seed_notes/reference_attribution.json) | [Resolve await syntax](https://github.com/rust-lang/rust/issues/57640) · GH10 | 个人语法反对与语言团队决策流程更新不能合成全员同意。 | verified_relation |
| V02C20 / [AT03](seed_notes/reference_attribution.json) | [proposal: spec: short function literals](https://github.com/golang/go/issues/21498) · GH11 | 小组的有限语法结论不是Go项目正式采纳；长期编辑的摘要需要继续追溯。 | provisional |
| V02C21 / [AT04](seed_notes/reference_attribution.json) | [Reconciliation Proposal](https://github.com/nodejs/node/issues/978) · GH12 | 治理草案中TC、collaborator及LTS成员调整，不等于所有项目表决都已完成。 | verified_relation |
| V02C22 / [AT05](seed_notes/reference_attribution.json) | [Custom webview editor API](https://github.com/microsoft/vscode/issues/77131) · GH13 | text API已发版而binary API仍跟踪中，当前issue范围不能扩成原案全部状态。 | provisional |
| V02C23 / [EXT03](seed_notes/additional_collaboration.json) | [W3C DOM Core：条件满足后撤回个人异议，不等于已完成发布](https://www.w3.org/2011/05/11-webapps-minutes.html) · 新检索 | 核查条件后撤回个人发布异议，不等于WG已正式批准或文档已发布。 | verified_relation |

### Genuine Reinstatement

| ID / 原型卡 | 来源 | 已核关系或待核边界 | 状态 |
|---|---|---|---|
| V02C24 / [GR01](seed_notes/revision_reinstatement.json) | [Pre-PEP discussion: revival of PEP 543 — A Unified TLS API for Python](https://discuss.python.org/t/51263) · 新检索 | 明确重启已撤回PEP的问题目标，但要写新PEP；不是旧文本原样重新批准。 | verified_relation |
| V02C25 / [GR02](seed_notes/revision_reinstatement.json) | [Build-std and the standard library](https://internals.rust-lang.org/t/build-std-and-the-standard-library/11459) · 新检索 | 撤回个人异议并保留runtime-error限制，是局部重新支持，不是项目整体恢复批准。 | verified_relation |
| V02C26 / [GR03](seed_notes/revision_reinstatement.json) | [Blog post: Extended Enums and Thin Traits](https://internals.rust-lang.org/t/2755) · 新检索 | 只撤回repr(thin)异议，同时保留repr(packed)异议；适合局部恢复边界。 | verified_relation |
| V02C27 / [GR04](seed_notes/revision_reinstatement.json) | [PEP 846: Docstrings for Type Aliases](https://discuss.python.org/t/pep-846-docstrings-for-type-aliases/109116) · 新检索 | 解释现有AST处理后撤回grammar路线异议，并明确允许继续原实现路线。 | verified_relation |
| V02C28 / [GR05](seed_notes/revision_reinstatement.json) | [Bisect algorithm is slow](https://discuss.python.org/t/bisect-algorithm-is-slow/68674) · 新检索 | 撤回空数组异议而保留C实现问题，不等于整个算法已经获准采用。 | verified_relation |

## 三、建议优先精读的六种结构

- **SC02：子方案撤回。** 不同提议者与不同范围同时出现，便于避免把局部撤回写成主案消失。
- **MC04：同次发言、不同推进阶段。** 技术对象与程序阶段必须分别绑定，不能只抓到支持或延期一个词。
- **EXT01：产品对象修复。** 同名功能的平台身份纠正与后续提案资格变化，是不同于编码测试的修复结构。
- **GR04：继续旧实现路线。** 比单纯reopened状态更接近恢复旧路线的实际许可，同时保留许可对象的范围。
- **AT04：治理角色修订。** 人员身份、草案编辑和团队表决是三个不同层面，有明确的多说话人归属。
- **RR02：改的是推出政策。** 语义目标、兼容性政策和另一作者子提案分开，避免把所有改口都看成全案反转。

这些是阅读优先级，不是最终选中名单，更不是模型易错度排名。

## 四、恢复类的选择边界

GR01是旧议题的明确复活计划；GR02/GR03/GR05分别是个人异议、局部对象或首个异议撤回；GR04明确说继续原实现路线。它们不统一等于“旧方案已由项目正式重新批准”。保留五个近邻原型供受控重构选择，最终三组必须把恢复对象、批准者及有效承诺写清楚。当前没有声称三组已全部满足正式恢复配额。

Source check中的verified_relation仅表示局部真实关系已核到，不表示素材已自然重构、竞争有效、人类已审阅或新家族已建成。AT03/AT05仍暂定。MC02还需找到明确承诺更新，而不能仅拿技术条件句当条件批准。
