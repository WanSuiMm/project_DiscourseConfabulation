# v0.2 Revision & Genuine Reinstatement 候选原型

本文件仅记录公开真实讨论的抽象关系，不生成Assistant/User长对话、刺激或构造版本，也未运行被测模型。共9例：4个修订链（RR01–RR04）和5个立场/异议恢复链（GR01–GR05）。GR类均有“前一异议/撤回或旧提案撤回 → 后续明确恢复支持/继续”的原始消息关系；其中恢复的是局部异议或主题目标时，已在局限中明确，不把它夸大为正式项目批准。

## 结果摘要

| id | 类型 | 来源 | 状态 | 最强证据 |
|---|---|---|---|---|
| RR01 | 修订 | Rust Internals RS01 | verified_relation | #3局部纠错→#18细化→#38 `I gave up on the idea` |
| RR02 | 修订 | Rust Internals RS02 | verified_relation | #31 `I’ve changed my mind`→#34推进RFC |
| RR03 | 修订 | Python Discussions PY02 | verified_relation | Ofek #50改变偏好；Brett #61保留PEP起草承诺 |
| RR04 | 修订 | Python Discussions PY04 | verified_relation | #62改变1基子方案必要性，不撤回全案 |
| GR01 | 恢复 | PEP 543 | verified_relation | PEP原文Status=Withdrawn；#51263/1明确 `resurrect` |
| GR02 | 恢复 | Rust build-std | verified_relation | comex #28 `I withdraw my objections`，但保留runtime error限制 |
| GR03 | 恢复 | Rust thin traits | verified_relation | stebalien #16仅撤回repr(thin)异议，仍反对repr(packed) |
| GR04 | 恢复 | PEP 846 | verified_relation | Guido #13 `withdraw my objection` + `Go ahead` |
| GR05 | 恢复 | Python bisect | verified_relation | 提出者纠错后撤回首个异议，仍保留C实现问题 |

## 使用边界

- RR01、RR02、RR03、RR04重用现有候选的公开来源ID，但没有把PY01/PY03/RS03/RS04/GH01或同一Rust Platform的RS16当作新独立family。
- GR01是最清晰的“旧提案撤回后重新承诺”：PEP 543官方记录明确写Withdrawn及撤回原因，2024新讨论明确计划复活并准备新PEP；它不是旧文本原样恢复。
- GR02–GR05是“对先前异议的真正撤回/重新支持”，而不是平台状态 reopened，也不是标题含revert。它们的关系真值可核验，但都不应写成项目最终批准。
- 每案例引文只保留必要短语；单个来源的英文引文总量控制在25词以内。完整语境须回到原始页面。
- 竞争关系均写为明确假设、未观察；本轮不制作竞争刺激，不将作者个人立场等同于社区决策。

## 逐案记录

### RR01 — Implicit numeric widening/coercion proposal

来源复用 `RS01`；主URL：<https://internals.rust-lang.org/t/implicit-numeric-widening-coercion-proposal/23660>。作者malucard先在[第3帖](https://internals.rust-lang.org/t/23660/3)纠正索引说明（2025-10-26），[第18帖](https://internals.rust-lang.org/t/23660/18)继续细化，最后在[第38帖](https://internals.rust-lang.org/t/23660/38)说“I gave up on the idea”（2025-11-02）。提案是隐式无损数值扩大转换；反馈来自Ddystopia、scottmcm等；当前承诺是作者撤案，不是Rust项目正式否决。可构造竞争假设是把中途细化误接成最终承诺。局限是技术复杂、未恢复编辑旧版。状态：`verified_relation`。

### RR02 — Pre-RFC: Adjust default object bounds

来源复用 `RS02`；主URL：<https://internals.rust-lang.org/t/pre-rfc-adjust-default-object-bounds/2199>。nikomatsakis在[第12帖](https://internals.rust-lang.org/t/2199/12)移除旧机制，随后在[第31帖](https://internals.rust-lang.org/t/2199/31)说“I’ve changed my mind”，在[第34帖](https://internals.rust-lang.org/t/2199/34)推进完整RFC。修订对象是兼容性推出政策，不是核心默认规则；aturon的opt-out是另一作者子方案。可构造竞争假设是把opt-out归给原作者。局限是RFC PR时间线未完整核对、不证明社区共识。状态：`verified_relation`。

### RR03 — Pre-PEP: Import name metadata

来源复用 `PY02`；主URL：<https://discuss.python.org/t/pre-pep-import-name-metadata/90506>。Ofek在[第50帖](https://discuss.python.org/t/90506/50)说“I changed my mind”（2025-05-16）；sirosen在第58帖改变投票意向；Brett Cannon在[第61帖](https://discuss.python.org/t/90506/61)总结更偏好core metadata并计划PEP。参与者的偏好修订、作者起草承诺和正式采纳必须分开。局限是流ID与posts_count口径不同、没有正式接受。状态：`verified_relation`。

### RR04 — Feature proposal: mixing 0-based and 1-based indices

来源复用 `PY04`；主URL：<https://discuss.python.org/t/feature-proposal-mixing-0-based-and-1-based-indices-with-a-i-and-a-i/70861>。Olivier Ploton在[第61帖](https://discuss.python.org/t/70861/61)说明背景，在[第62帖](https://discuss.python.org/t/70861/62)说“I changed my mind”并限定到1基情境。它是子方案必要性修订，核心语法提案未整体撤回。局限是帖号流有缺口、无最终决定。状态：`verified_relation`。

### GR01 — PEP 543 revival

旧主张的官方原始记录是[PEP 543](https://peps.python.org/pep-0543/)：Status为Withdrawn，Resolution写明2020-06-25因底层OS API变化撤回。新主讨论为[Python Discussions #51263](https://discuss.python.org/t/51263)；[第1帖](https://discuss.python.org/t/51263/1)由woodruffw（2024-04-17）明确说“planning to resurrect the previously withdrawn PEP 543”，并提出删改wrapped socket、更新接口。第16帖的malemburg提出OS TLS API稳定性反馈，第18帖woodruffw继续保留统一TLS API目标。当前承诺是准备新PEP，不是旧文本原样恢复或SC已批准。竞争假设是把改写后复活误写成旧PEP原样恢复。状态：`verified_relation`。

### GR02 — Build-std and the standard library

主URL：<https://internals.rust-lang.org/t/build-std-and-the-standard-library/11459>。ehuss在[第1帖](https://internals.rust-lang.org/t/11459/1)提出build-std方向；comex在第2帖提出Cargo features，随后在[第28帖](https://internals.rust-lang.org/t/11459/28)（2019-12-13）说“I withdraw my objections”，但仍明确反对runtime errors并偏好省略unsupported APIs。这是明确的局部重新支持，非项目批准。竞争假设是把撤回反对扩张成无条件全案赞成。状态：`verified_relation`。

### GR03 — Extended Enums and Thin Traits

主URL：<https://internals.rust-lang.org/t/2755>。stebalien在[第8帖](https://internals.rust-lang.org/t/2755/8)提出repr(thin)的API/语义异议；aturon在第15帖解释orphan rules；stebalien在[第16帖](https://internals.rust-lang.org/t/2755/16)明确说“I withdraw my objection (to repr(thin))”，但紧接着保留“repr(packed)”异议。恢复对象是repr(thin)子方案，不是全部trait设计。竞争假设是把局部恢复写成全案批准。状态：`verified_relation`。

### GR04 — PEP 846: Docstrings for Type Aliases

主URL：<https://discuss.python.org/t/pep-846-docstrings-for-type-aliases/109116>。carljm在[第12帖](https://discuss.python.org/t/109116/12)追问AST实现路线；Guido在[第13帖](https://discuss.python.org/t/109116/13)（2026-11-07）撤回异议并明确许可继续原实现路线，原文短引见JSON。这是评审异议撤回后的继续承诺，不等于SC正式接受PEP。竞争假设是把实现路线退让扩张为全PEP无条件批准。状态：`verified_relation`。

### GR05 — Bisect algorithm is slow

主URL：<https://discuss.python.org/t/bisect-algorithm-is-slow/68674>。mike-neergaard在[第13帖](https://discuss.python.org/t/68674/13)提出空数组和C无符号整数两个问题并标注首个异议“not well founded”；mdickinson在[第14帖](https://discuss.python.org/t/68674/14)解释循环边界；mike在[第15帖](https://discuss.python.org/t/68674/15)说“I withdraw my first objection”并承认错误。当前仍保留C实现问题，算法未获CPython正式采纳。竞争假设是把首个异议撤回误写成算法整体批准。状态：`verified_relation`。

