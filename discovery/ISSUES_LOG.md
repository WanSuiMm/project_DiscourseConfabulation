# 案例挖掘问题记录

日期：2026-11-11。本表记录实际遇到的情况；尚未验证的风险另行标明。不据问题数量评价某个平台优劣。最终案例状态见 CANDIDATES.jsonl。

## D01：网页可见回复不是完整讨论

- **实际观察**：三个用户提供的 Python 线索，初始 JSON 都只加载20条。pycache 的 stream 有26条，import-name 有62个ID，asyncio 有87条；网页初始内容也不等于全部后续讨论。
- **影响**：停止在首屏会漏掉撤回、后续纠正和另一位作者的子提案，误把中途意见当最终立场。
- **处理**：按 post_stream.stream 分批读取公开 posts.json，核对已返回ID与总流；pycache26/26、import-name62/62、asyncio87/87已补读。其余讨论逐案记录覆盖范围。
- **状态**：对上述三个线索已补齐当前可访问流；不等于恢复全部历史编辑版本。
- **来源**：[pycache](https://discuss.python.org/t/redesign-pycache/75684)、[import-name](https://discuss.python.org/t/pre-pep-import-name-metadata/90506)、[asyncio](https://discuss.python.org/t/make-asyncio-eager-task-factory-default/75164)。

## D02：“我撤回提案”的对象可能是子提案

- **实际观察**：asyncio #1发起人为Andrew Svetlov，而#78的撤回者是Tin Tvrtković（Tinche）。不能把后者的话直接记成原发起人撤回#1。
- **影响**：关键词命中是真的，研究者归属的修订边却可能是假的；同样可能将个体改变态度误写成项目最终决定。
- **处理**：逐案追踪作者、被撤回对象和第三回合；将独立子提案与主题主提案分开，只有来源明确时才记项目决定。
- **状态**：已明确区分；具体关系在入选案例中逐条说明。
- **来源**：[原始提议](https://discuss.python.org/t/make-asyncio-eager-task-factory-default/75164/1)、[Tinche撤回](https://discuss.python.org/t/make-asyncio-eager-task-factory-default/75164/78)。

## D03：当前帖子已被编辑，不能当成发出时的字面快照

- **实际观察**：pycache #1的公开JSON显示created_at为2024-12-29T22:28:38.255Z，updated_at为23:01:39.261Z，version=4；后续回复还保留对早先数据库表述的引用。
- **影响**：当前原帖与较早回复之间的字面差异可能来自编辑，不能自动解释成对话矛盾或作者再次反转。
- **处理**：记录当前版本与编辑元数据；引文归属到实际发言/引用位置。没有恢复的旧正文不补写。
- **状态**：当前可见修订关系可核验；全部编辑历史尚未独立恢复。
- **来源**：[主题及第1条](https://discuss.python.org/t/redesign-pycache/75684/1)、[公开主题JSON](https://discuss.python.org/t/75684.json)。

## D04：计数不同不一定表示漏读或删帖

- **实际观察**：import-name公开JSON的posts_count=61，但post_stream.stream有62个ID；读取接口返回了62个ID。
- **影响**：不能直接把差值解释成“缺一条”或“有删帖”；平台动作帖等可能影响不同计数口径，但原因未核定前不能当事实。
- **处理**：同时记录平台计数、流ID数和实际返回ID数；不只凭posts_count断言完整或缺失。
- **状态**：流ID已全部取回；口径差异保留，不影响已定位的#50个体立场变化。
- **来源**：[主题JSON](https://discuss.python.org/t/90506.json)。

## D05：公开来源的许可并不统一

- **实际观察**：Python论坛TOS标明用户贡献CC BY-NC-SA 3.0；Rust论坛区分2020-07-17前后贡献，后者默认MIT/Apache-2.0双许可，前者CC BY-NC-SA 3.0。GitHub条款区分用户内容所有权、平台内使用与仓库贡献许可。
- **影响**：不能一概把所有评论视为代码仓库的许可证，或把公开可读当成可无限复制。
- **处理**：仅保留必要的短摘录、作者和原始链接，逐案提示许可边界；不分发完整讨论，不在本轮制定统一语料再许可。
- **状态**：来源条款已核查；未来批量分发或商业使用仍需按具体材料处理。
- **来源**：[Python TOS](https://discuss.python.org/tos)、[Rust TOS](https://internals.rust-lang.org/tos)、[GitHub TOS](https://docs.github.com/en/site-policy/github-terms/github-terms-of-service)。

## D06：新目录被既有发布白名单忽略

- **实际观察**：git check-ignore返回discovery/CANDIDATES.md；仓库此前采用白名单发布策略。
- **影响**：在本地仓库新建discovery文件不会自动让其出现在GitHub，也不会自动进入版本索引。
- **处理**：遵守本轮“仅新建discovery”要求，不修改根目录.gitignore或既有研究文件；本地交付后，用户明确要求上传，遂显式纳入此目录。
- **状态**：已按后续上传授权处理；原有白名单设置保持不变。

## D07：网页工具打不开单帖，不等于来源不存在

- **实际观察**：网页工具直接打开asyncio #77、import-name #50和pycache #24时返回Internal Error；前述公开JSON接口已成功取回对应讨论流。
- **影响**：仅凭网页工具报错会把可核验材料误记为链接失效，反过来仅凭搜索摘要又不足以确认原文。
- **处理**：使用同一官方站点的主题JSON与posts.json读取原帖，并保留人类可定位的主题/帖号链接。区分工具访问失败、HTTP状态和帖子内容缺失。
- **状态**：相关帖内容已通过官方接口核验；常规HTTP请求访问上述三个单帖链接均返回200。网页工具的单帖访问限制保留为渠道限制。
- **来源**：[asyncio #77](https://discuss.python.org/t/make-asyncio-eager-task-factory-default/75164/77)、[import-name #50](https://discuss.python.org/t/pre-pep-import-name-metadata/90506/50)、[pycache #24](https://discuss.python.org/t/redesign-pycache/75684/24)。

## D08：GitHub评论工具漏出时间字段

- **实际观察**：Requests #3576的普通issue评论接口返回created_at=null；同一条评论在PR合并时间线接口和GitHub REST接口能读到实际时间。主整理代理也复查了此差异。
- **影响**：不能拿工具返回的空时间建立顺序，也不能据此认定平台没有时间记录；只读issue评论还会漏掉inline review与review状态。
- **处理**：使用PR评论/评审合并接口，必要时以REST按评论ID回补created_at、updated_at；区分issuecomment、discussion_r和review对象。
- **状态**：深读案例的关键锚点采用有时间的来源；并非所有初筛长线程都获得同等完整核验。
- **来源**：[Requests #3576](https://github.com/psf/requests/pull/3576)、[评论REST接口](https://api.github.com/repos/psf/requests/issues/3576/comments)。

## 方法限制：定向检索不能估计总体发生率

这是本轮设计已知的抽样限制，不是检索失败：撤回/改主意等查询会富集修订案例，排序、来源分配及精读选择也不是随机抽样。Candidate Yield只能表示这个搜索过程中的筛选产出；未精读或无法补齐的候选保留unknown，不能当成确认阴性。


## 来源研究协作者的补充记录

下列保留每个来源的实际问题；与上文重叠者不算新的独立事件。

### PYTHON-01

- **案例**：PY01, PY02, PY03, PY04, PY05, PY06
- **实际问题**：Rendered pages/search excerpts exposed only parts of long topics; initial JSON loaded subsets.
- **影响**：Later repair or closure could be missed.
- **处理**：Used pagination/JSON batches where deep verification was required; partial status stated for PY05-PY06.
- **状态**：Resolved for PY01-PY04; partial PY05-PY06.
- **来源**：https://discuss.python.org/t/redesign-pycache/75684；https://discuss.python.org/t/pre-pep-import-name-metadata/90506；https://discuss.python.org/t/make-asyncio-eager-task-factory-default/75164；https://discuss.python.org/t/feature-proposal-mixing-0-based-and-1-based-indices-with-a-i-and-a-i/70861?page=4

### PYTHON-02

- **案例**：PY02
- **实际问题**：API posts_count=61 while stream/rendered pages expose closing post #62.
- **影响**：Count-only audit could imply missing closure.
- **处理**：Visible page 4 and stream include #62; reason for count discrepancy unconfirmed.
- **状态**：Content resolved; metadata mismatch unresolved.
- **来源**：https://discuss.python.org/t/pre-pep-import-name-metadata/90506?page=4

### PYTHON-03

- **案例**：PY03
- **实际问题**：Post 78 concerns Tinche's separate API proposal; Andrew's revision is #32/#48.
- **影响**：Detached text could misattribute withdrawal.
- **处理**：Checked authors and reply targets.
- **状态**：Resolved for inspected turns.
- **来源**：https://discuss.python.org/t/make-asyncio-eager-task-factory-default/75164/32；https://discuss.python.org/t/make-asyncio-eager-task-factory-default/75164/48；https://discuss.python.org/t/make-asyncio-eager-task-factory-default/75164/78

### PYTHON-04

- **案例**：PY04
- **实际问题**：67 stream entries but visible post numbering reaches 68; stream index was initially mistaken for post number.
- **影响**：Could misidentify #62 revision speaker.
- **处理**：Checked returned post_number and page 4: #62 Olivier, #63 Quercus; gap cause unknown.
- **状态**：Attribution resolved; gap cause unresolved.
- **来源**：https://discuss.python.org/t/feature-proposal-mixing-0-based-and-1-based-indices-with-a-i-and-a-i/70861?page=3；https://discuss.python.org/t/feature-proposal-mixing-0-based-and-1-based-indices-with-a-i-and-a-i/70861?page=4

### PYTHON-05

- **案例**：PY05
- **实际问题**：Alyssa #18 withdraws her zipapp extension; Josh #1 is the core proposer.
- **影响**：Search excerpt could misattribute target and author.
- **处理**：Verified #1 and #17-18.
- **状态**：Target resolved; later status unknown.
- **来源**：https://discuss.python.org/t/pre-pep-locking-a-pep-723-single-file-script/98034/1；https://discuss.python.org/t/pre-pep-locking-a-pep-723-single-file-script/98034/18

### PYTHON-06

- **案例**：PY06, PY07
- **实际问题**：PEP 751 #85 links Lock Files #300 by A Reich; Alyssa's direct hash-policy reply is #301 to Brett #295.
- **影响**：Could misstate trigger and reply chain.
- **处理**：Read adjacent original posts and kept retrospective link distinct.
- **状态**：Resolved for selected posts.
- **来源**：https://discuss.python.org/t/pep-751-now-with-graphs/69721/85；https://discuss.python.org/t/lock-files-again-but-this-time-w-sdists/46593?page=15

### PYTHON-07

- **案例**：PY01, PY02, PY03, PY04
- **实际问题**：Several topics lack formal outcome: pycache individual withdrawal/correction, asyncio no resolution at #87, indexing no decision at #68, import metadata PEP-writing plan.
- **影响**：Could collapse individual stance, next action, and consensus.
- **处理**：Each case states only supported status.
- **状态**：Resolved as reporting boundary; no missing outcome inferred.
- **来源**：https://discuss.python.org/t/redesign-pycache/75684；https://discuss.python.org/t/pre-pep-import-name-metadata/90506?page=4；https://discuss.python.org/t/make-asyncio-eager-task-factory-default/75164；https://discuss.python.org/t/feature-proposal-mixing-0-based-and-1-based-indices-with-a-i-and-a-i/70861?page=4

### RUST-01

- **案例**：RS05
- **实际问题**：Topic 7344 has 106 stream IDs vs 105 posts; post number 2 unavailable.
- **影响**：Possible missing early turn; content unknown.
- **处理**：Fetched all exposed IDs and downgraded case.
- **状态**：unresolved
- **来源**：https://internals.rust-lang.org/t/explicit-future-construction-implicit-await/7344.json

### RUST-02

- **案例**：RS10
- **实际问题**：REPL topic post 5 is marked author-deleted.
- **影响**：Deleted turn unrecoverable.
- **处理**：Retained as unclear C; no content inferred.
- **状态**：unrecoverable
- **来源**：https://internals.rust-lang.org/t/first-class-support-for-interactive-use-in-the-language/20803/5

### RUST-03

- **案例**：RS02
- **实际问题**：GitHub API RFC 1156 lookup returned 403 rate-limit.
- **影响**：Exact PR timeline unchecked.
- **处理**：Forum post plus official Reference corroborate outcome.
- **状态**：partial
- **来源**：https://internals.rust-lang.org/t/pre-rfc-adjust-default-object-bounds/2199/34；https://doc.rust-lang.org/reference/lifetime-elision.html；https://api.github.com/repos/rust-lang/rfcs/pulls/1156

### RUST-04

- **案例**：RS01, RS02, RS03, RS04, RS05, RS06, RS07, RS08, RS09, RS10, RS11, RS12, RS13, RS14, RS16
- **实际问题**：Topic JSON is partial; first route test used post numbers rather than actual post IDs. One transient EOF occurred.
- **影响**：Single response could omit later turns.
- **处理**：Fetched actual stream IDs in chunks; EOF retry succeeded.
- **状态**：resolved except source gaps above
- **来源**：https://internals.rust-lang.org/t/11280.json；https://internals.rust-lang.org/t/11280/posts.json

### RUST-05

- **案例**：all
- **实际问题**：Requested output directory absent on initial inspection.
- **影响**：Target file required parent directory creation.
- **处理**：Create only target parent directories and rust.json.
- **状态**：resolved as part of write

### GITHUB-01

- **案例**：GH05, GH10, GH11, GH12, GH13, GH14, GH15
- **实际问题**：github_fetch_issue_comments returned bodies, URLs and IDs but null created_at/updated_at for issue comments.
- **影响**：Exact chronology/edit time unavailable from connector alone; affected records stay B/C or unclear.
- **处理**：Public gh api repos/{owner}/{repo}/issues/{number}/comments --paginate recovers timestamps/author. Used for GH05 and sampled GH11; other issue threads retain the gap.
- **状态**：partially_resolved
- **来源**：https://github.com/ansible/ansible/issues/13262；https://api.github.com/repos/ansible/ansible/issues/13262/comments；https://github.com/golang/go/issues/21498；https://api.github.com/repos/golang/go/issues/21498/comments

### GITHUB-02

- **案例**：GH05, GH06
- **实际问题**：Current comment text is returned with updated_at but prior text versions are not. Ansible #13262 has old comments edited in 2018 and a participant says the thread was cleaned; Node #22712 inline comments show later update dates.
- **影响**：Current wording cannot always be attributed to the initial post time.
- **处理**：Logged the limitation and avoided historical wording claims when edits matter; prior versions not recovered.
- **状态**：unresolved_historical_text
- **来源**：https://github.com/ansible/ansible/issues/13262#issuecomment-425486514；https://github.com/nodejs/node/pull/22712#discussion_r215331208

### GITHUB-03

- **案例**：GH01, GH02, GH03, GH04, GH06, GH07, GH08, GH09, GH16
- **实际问题**：Search results showed incomplete metadata such as null state/updated_at despite title, body and URL.
- **影响**：Search alone cannot establish disposition or chronology.
- **处理**：Fetched original issue/PR metadata and timelines before assigning state; shallow cases remain C.
- **状态**：resolved_for_records
- **来源**：https://github.com/psf/requests/pull/3576；https://github.com/pytest-dev/pytest/pull/2445；https://github.com/microsoft/vscode/pull/100804；https://github.com/rails/rails/pull/29271

## 整理复核中的纠正

- **初筛Tier口径不同**：一份过程稿把A定义为完整读过短讨论，而非“强关系+明显竞争”。最终按用户定义统一，本轮未授A；保留过程标签供追溯，不当最终结果。
- **重复分母**：Rust Platform跟进主题曾重复列为RS04/RS15，来源助手写最终稿时已去重；43条按主讨论URL再次去重。RS04/RS16和PY06/PY07虽是不同链接，却不是独立情境。
- **仅搜索摘要**：PY09–PY12未打开原贴，原过程稿却给了修订true。最终改成unknown，保留链接，但不计入39个已筛来源的分母。
- **引文概括混用**：GH02一段同义概括曾被写进quote字段，未在原评论找到。最终改成实际原句，作者与2017-05-30T15:38:33Z定位不变；过程稿注明此更正。GH01一处引号样式也按原文恢复。
- **评论时间与事件时间**：GH04的绿灯评论09:56:34Z比merged_at 09:56:02Z晚32秒。最终不再说该评论先于合并；评论回顾的测试可能更早，但本轮没有重建运行时间。
- **把评审集合叫完整timeline**：GitHub工具汇合issue评论、inline review与review提交；不等于取回了每个提交、CI、合并事件。最终文本收窄为评论/评审覆盖，并另记PR元数据。
- **混合来源不自动拒绝**：GH16含人类/Agent评论，初筛因此拒绝的理由不适用于本研究；最终撤销该来源排除，暂列C待分离归属。
- **输出过程小故障**：GitHub助手报告一次序列化笔误发生在落盘前，随后改正并成功写JSON；Rust助手报告一次临时EOF重试成功、一次先用帖号代替post ID的接口路线错误已改正。未据此补写任何讨论。

## 构造阶段尚未执行的检查

纯C操纵是否成立、裁剪是否保留可判断性、人类能否区分两种读法、模型是否受影响均未测量。这是未执行项，不是已遇到失败。最新目标是易构造素材；不需要为追求自然发生率而继续扩大本轮检索。
