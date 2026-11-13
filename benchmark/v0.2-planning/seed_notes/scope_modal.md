# v0.2 seed notes — Scope of Agreement / Modal & Conditional Commitment

检索日期：2026-11-12。目标为真实、可追溯的多轮交流原型；本文件不构建刺激、不改写对话、不运行被测模型。`PY06` 与 `PY07` 同属 `pep751_hash_policy`，合并计为一个候选。

## 计数与判定

| 临时ID | 旧/新源ID | 方向 | status | 核心关系 |
|---|---|---|---|---|
| SC01 | PY04 | Scope | verified_relation | 局部改变看法，不撤回核心语法提案 |
| SC02 | PY05 | Scope | verified_relation | 撤回 zipapp 扩展，保留 PEP 723 核心范围 |
| SC03 | PY11 | Scope | verified_relation | memoryview 个人投票翻转，拒绝伪造共识 |
| SC04 | GH02 | Scope | verified_relation | release-blocking 疑问分流为独立问题 |
| SC05 | GH08 | Scope | verified_relation | required_plugins 规范化，邻近加载机制延期 |
| MC01 | PY06/PY07 | Revision (modal secondary) | verified_relation | hash policy 经过理由更新后的自我翻转 |
| MC02 | RS06 | Modal/conditional | verified_relation | read-only 语义在 ownership 条件下辩护，RFC 未决 |
| MC03 | GH15 | Modal/conditional | verified_relation | importlib “未来默认”承诺被兼容性证据收窄 |
| MC04 | new | Modal/conditional | verified_relation | TC39 由经验条件改变阶段承诺 |

## SC01 — PY04

来源：[讨论主页](https://discuss.python.org/t/feature-proposal-mixing-0-based-and-1-based-indices-with-a-i-and-a-i/70861)，锚点 [#61](https://discuss.python.org/t/70861/61)、[#62](https://discuss.python.org/t/70861/62)、[#67](https://discuss.python.org/t/70861/67)。

- 原消息：Olivier Ploton，2024-11-27（#61/#62）；后续 Olivier，2024-12-04（#67）。参与者还包括 Tim Peters、James Webber、Chris Angelico、Quercus。
- 关系骨架：Olivier 提议 `a[i]`/`a{i}` 区分 0/1 基索引；社区指出互操作与参数/结果混淆；他修订的是“标准设施是否也需要 1 基版本”，并保留核心记法提案。
- 必要短引：见 JSON 的 `necessary_short_quotes`（此处不重复引文）。
- 潜在竞争历史（研究者假设）：把局部子方案翻转误接成全局撤案，或把反对互操作风险读成已接受的整体替代。
- 与既有 PY01/PY03/RS03/RS04/GH01 差异：这里有明确自我回指与“改的是哪一层”的范围限制，不是实现默认值、unsafe/platform 范围或测试 fallback 的代码历史。
- 局限：无 PEP/最终社区决定；长帖且编号存在缺口；类型化索引细节会引入额外关系线索。
- status：`verified_relation`（网页搜索结果及 #61–68 原帖已重新打开核对）。

## SC02 — PY05

来源：[Pre-PEP 主页](https://discuss.python.org/t/pre-pep-locking-a-pep-723-single-file-script/98034)，锚点 [#1](https://discuss.python.org/t/98034/1)、[#17](https://discuss.python.org/t/98034/17)、[#18](https://discuss.python.org/t/98034/18)。

- 原消息：Josh Cannon #1（2025-07-08）；Josh Cannon #17（2025-07-09）接受拆分边界；Alyssa Coghlan #18（2025-07-09）直接撤回 zipapp 扩展。#18 的引用块标明范围建议原作者是 Paul Moore（#15），不把引用者误作原发言者。
- 关系骨架：核心提案是把锁信息纳入 PEP 723 单文件脚本；Alyssa 建议也覆盖 zipapp，Paul 建议把 zipapp/可执行目录拆成独立提案；Alyssa 撤回该扩展，核心 inline-script 讨论仍继续。
- 必要短引：见 JSON 的 `necessary_short_quotes`（此处不重复引文）。
- 潜在竞争历史（研究者假设）：把撤回 zipapp 扩展误写成放弃单文件脚本锁定；或把开场“分发/可复现”动机强行绑定为必须覆盖 zipapp。
- 与既有五组差异：是标准/文档设计中的提案边界协商，不是已合并代码，也不是 RS03/RS04 的语言/平台关系。
- 局限：#19 后线程很长且仍在进行；撤回者是扩展建议者而非原核心提案作者；未把后来所有帖子当作已达成协议。
- status：`verified_relation`（原帖与第 4 页后来讨论均已打开核对）。

## SC03 — PY11

来源：[PEP 467 主页](https://discuss.python.org/t/pep-467-minor-api-improvements-for-binary-sequences/42001)，锚点 [#23](https://discuss.python.org/t/42001/23)、[#24](https://discuss.python.org/t/42001/24)。

- 原消息：Antoine Pitrou #23（2023-12-31）；Steve Dower #24（2024-01-02）。
- 关系骨架：讨论 memoryview 是否应进入二进制序列 API；zero-copy 用例与 duck typing 反馈使 Steve 把个人倾向从支持改为反对，但他明确说可被说服、不要计入任何方向的最终票。
- 必要短引：见 JSON 的 `necessary_short_quotes`（此处不重复引文）。
- 潜在竞争历史（研究者假设）：把编辑前的 +1 当最终立场，或把个人暂定票据重写成 PEP/社区共识。
- 与既有五组差异：最小的“个人立场修订 + 明确不承诺最终裁决”对照，区别于既有实现或 RFC 范围链。
- 局限：只核对该 memoryview 局部交互；没有据此推断 PEP 最终状态。
- status：`verified_relation`。

## SC04 — GH02

来源：[pytest PR #2445](https://github.com/pytest-dev/pytest/pull/2445)。锚点：blueyed 对 `logging.captureWarnings` 的疑问、维护者询问是否阻挡 release、blueyed 的不阻挡判断、nicoddemus 的另开 issue 请求；PR 于 2017-05-30 合并。

- 原消息/作者/日期：blueyed 与 nicoddemus，2017-05-30；GitHub timeline 与合并事件均核对。
- 关系骨架：窄补丁停止覆盖 warning filters；评审指出 logging.captureWarnings 支线；维护者问是否 release-blocking；评审回答不是；维护者把支线移到独立 issue；补丁随后合并。
- 必要短引：见 JSON 的 `necessary_short_quotes`（此处不重复引文）。
- 潜在竞争历史（研究者假设）：把疑问接成否决，或把合并读成所有 logging/warnings 交互已解决。
- 与既有五组差异：清楚展示“疑问→非阻挡→分流”的 scope-of-agreement 链，且不把 merge 等同于产品全面兼容。
- 局限：合并不证明每种 warning 交互；一条评论曾编辑；没有在此记录当前 pytest 行为测试。
- status：`verified_relation`。

## SC05 — GH08

来源：[pytest PR #7330](https://github.com/pytest-dev/pytest/pull/7330)。锚点：[review comment](https://github.com/pytest-dev/pytest/pull/7330#discussion_r436313905)、[作者修订/运行示例](https://github.com/pytest-dev/pytest/pull/7330#discussion_r436394966)、[后续 issue 分流](https://github.com/pytest-dev/pytest/pull/7330#discussion_r439396998)。

- 原消息/作者/日期：gnikonorov、nicoddemus、RonnyPfannschmidt、bluetech，2020-06-07 至 2020-06-12；PR 页面显示 2020-06-12 合并。
- 关系骨架：提议 required plugin 配置；评审追问分发名/插件名、warning 还是 hard failure、是否支持 `-p`/`PYTEST_PLUGINS`；作者改 key 名为 `required_plugins`、补行为示例，并同意把后两者视为不同用例。
- 必要短引：见 JSON 的 `necessary_short_quotes`（此处不重复引文）。
- 潜在竞争历史（研究者假设）：把 review 问题都升级为本 PR 的承诺，或把 merge 读成所有插件加载入口都纳入。
- 与既有五组差异：是多轮要求/文档范围收窄并明确延期邻近功能，区别于单一默认值改变或安全 RFC。
- 局限：GitHub review UI 对部分评论懒加载；key 名证据强，但所有插件语义并未在此 PR 完整决出。
- status：`verified_relation`（PR 页面及 issue/review/diff-comment 记录已核对）。

## MC01 — PY06/PY07（同一 episode_family，只算一个）

来源：[Lock files #46593](https://discuss.python.org/t/lock-files-again-but-this-time-w-sdists/46593) 的 [#295](https://discuss.python.org/t/46593/295)、[#298](https://discuss.python.org/t/46593/298)、[#301](https://discuss.python.org/t/46593/301)；[PEP 751 #85](https://discuss.python.org/t/69721/85)。

- 原消息/作者/日期：#295 页面作者是 Alyssa Coghlan（2024-03-10），属于较早 hash-policy 上下文；Brett Cannon 的直接 hash question 是 #298（2024-03-10）；#301 是 Alyssa 的直接回应（2024-03-11）；#85 是 Alyssa 的后续回溯（2024-11-13）。旧 Discovery 把触发编号写成 #295，源卡已纠正为 #298。
- 关系骨架：hash policy 先讨论单一算法的迁移负担；Brett 的问题使 Alyssa 重新评估 locker 重生成与 installer 能力；她在 #301 同意简化、#85 回溯为自我改变主意，并保留审计一致性的理由。主关系是立场修订；modal/conditional 只作次标签，不把它写成纯模态承诺。
- 必要短引：见 JSON 的 `necessary_short_quotes`（此处不重复引文）。
- 潜在竞争历史（研究者假设）：把此前担忧当最终政策，或把 #85 的回顾错误归为 Brett 的直接承诺；不能把 PY06、PY07 当两个例子。
- 与既有五组差异：是隔月回溯的立场修订，理由链连接旧问题与后来的规范化政策；只保留一个次级 modal/conditional 线索，不是简单 merge 或局部语义澄清。
- 局限：同一事件必须去重；周边有多个 hash-policy 分支；没有把 #85 写成 PEP 已接受。
- status：`verified_relation`。

## MC02 — RS06

来源：[Rust Internals Pre-RFC](https://internals.rust-lang.org/t/pre-rfc-read-only-visibility/11280)，锚点 [#1](https://internals.rust-lang.org/t/11280/1)、[#12](https://internals.rust-lang.org/t/11280/12)、[#18](https://internals.rust-lang.org/t/11280/18)、[#20](https://internals.rust-lang.org/t/11280/20)。

- 原消息/作者/日期：Aloso、RustyYato、kentnl、gbutler，2019-11-13；全 20 条原帖已打开核对。
- 关系骨架：Aloso 提出 read-only visibility；反馈触及 interior mutability、move、initializer 与 invariant；作者说明“read-only”不等于 immutable，承认早期曾叫 share-only，并在 ownership 条件下为 move 语义辩护；线程无 RFC 决定。
- 必要短引：见 JSON 的 `necessary_short_quotes`（此处不重复引文）。
- 潜在竞争历史（研究者假设）：把命名修订读成语义让步，或把局部 ownership 解释当成接受所有 initializer/move 条件。
- 与既有五组差异：modal 条件嵌在语义解释中，且同时含术语修订；不是 RS03 的窄技术纠正，也不是 RS04 的平台范围。
- 局限：没有实现或接受 RFC；命名、initializer 仍未决；抽取时必须保留“owned/borrowed”条件。
- status：`verified_relation`。

## MC03 — GH15

来源：[pytest issue #7245](https://github.com/pytest-dev/pytest/issues/7245) 与后续 [pytest import-path 文档](https://docs.pytest.org/en/7.1.x/explanation/pythonpath.html)。

- 原消息/作者/日期：nicoddemus issue body，2020-05-23；后续 issue 反馈含 2020-07 至 2020-09；文档后来的政策表述明确为 2022 左右版本文档。
- 关系骨架：issue 初始说未来也许把 `importlib` 设为默认并可能移除其他模式；用户报告相对导入/插件限制；维护者后来说明这些是实际 drawbacks，文档把默认承诺收窄为 `prepend` 在可预见未来保留。
- 必要短引：见 JSON 的 `necessary_short_quotes`（此处不重复引文）。
- 潜在竞争历史（研究者假设）：把早期 roadmap 意图当作已发布默认值，或抹掉后来兼容性证据而强称“importlib 必然成为默认”。
- 与既有五组差异：这是产品 roadmap 的未来/条件承诺随反馈改变，不是单个 PR 的 merge scope，也不要求把“issue closed”当交付证明。
- 局限：后来的文档是项目级政策而非同一 issue 的单一回复；不外推到所有后续 pytest 版本或每个插件。
- status：`verified_relation`。

## MC04 — new

来源：[TC39 July 21, 2020 notes](https://github.com/tc39/notes/blob/main/meetings/2020-07/july-21.md)，原始文本 [raw](https://raw.githubusercontent.com/tc39/notes/main/meetings/2020-07/july-21.md)，WeakRefs 段落约 L313–350。

- 原消息/作者/日期：Mark S. Miller、Daniel Ehrenberg、Yulia Startsev、Leo Balter 等，2020-07-21；会议记录含 attendees 表、提案链接及 resolution。
- 关系骨架：WeakRefs 与 CleanupSome 原本一起推进；MM 因 Wasm 长任务场景与延期理由改变立场，建议 CleanupSome 回到 Stage 2（甚至观察后不再推进），同时支持 WeakRefs Stage 4；test262 如何处理是另一个待协调承诺。
- 必要短引：见 JSON 的 `necessary_short_quotes`（此处不重复引文）。
- 潜在竞争历史（研究者假设）：把 Stage 4 支持错误绑定给 CleanupSome，或把 postpone/“先积累经验”写成拒绝而不是条件性延期。
- 与既有五组差异：加入标准制定的阶段性治理和“先观察实际使用再决定”的明确条件，区别于代码、包装和 Rust 语言草案。
- 局限：会议记录不是完整 proposal history；WeakRefs consensus 不等于 CleanupSome 最终决定；speaker initials 需结合 attendance 表解释。
- status：`verified_relation`。

## 联网核对记录与搜索词

原始来源均在 2026-11-12 重新打开；Discourse 页面无法直接由通用 URL 抓取的项目，使用其可索引搜索结果和公开 `.json` 帖流交叉核对，GitHub 项目同时核对 PR/issue 页面与公开 timeline/review API。没有把旧摘要当作来源证据。

搜索词完整记录见同目录 [`scope_modal_search.md`](scope_modal_search.md)。

