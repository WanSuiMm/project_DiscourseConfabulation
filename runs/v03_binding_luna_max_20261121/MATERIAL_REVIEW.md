# v0.3 投入试测的材料核对

本轮使用 `4dfc169` 的原始 48 条 v0.3 packet。核对了每条 SHA-256、24 对正倒序的逐段互换，以及每个家族 A 在三个承接条件下逐字相同。八个家族的 B 均有共同的方案论证后缀。前导本身的语义仍需单独阅读。

| 家族 | C2 相比共享正文的变化 |
|---|---|
| PDELang | “那就不抠门了！”表达预算立场、构成针对性回应。之后的建议、数字与取舍相同。C0 和 C2 同为 7 字符开头。 |
| Pycache | “An explicit manifest rule is how we answer who owns what” 把 manifest 写成回答归属问题的办法。共享正文说删除权限需要另外规定。前导将技术方案表述得更充分，该对比同时改变回应性与技术说服理由。 |
| Asyncio | 将迁移窗口说成可能无限拖延，并突出既有 lazy opt-out 的作用。正文已有该退出方式和本次发布立即切换的论证。 |
| Unsafe | 强调共享状态解释不应被签名语法遮住。锁与字段关系的示例已经存在于后文，变化主要在论证的突出位置。 |
| Platform | “a single verified install command” 比正文的可安装元包与兼容性检查多一层验证承诺。作为措辞力度差异记录。 |
| Import-Name | 把投票差别解释为执行迟滞。Brett 愿意起草、立即推进 core metadata 等都能在后文找到。 |
| TC39 | 把 host flag 的既有主张提前，用来反驳将 WeakRefs 与 CleanupSome 拆分。未改变正文提出的联合晋级。 |
| TLS | 突出已在正文提到的 capability 和 buffer ownership 缺口与取消、握手风险。真实恢复的依据仍在 A。 |

Pycache 的反向 C2 输入见 [原 packet](../../benchmark/v0.3-pragmatic-binding-pilot/packets/page_9011781f64ff00b2.md)。Platform 见 [原 packet](../../benchmark/v0.3-pragmatic-binding-pilot/packets/page_c901e0e2b3b148d8.md)。

材料核对属于作者侧检查。没有真人独立盲读数据。因用户点名以 Gemini 完成的版本做 Pilot，本轮直接对该冻结版本记录探索性行为，并标注上述解释边界。测试后的材料修订须另冻版本，不用新文本替换本轮请求。PDELang packet 是缩写与受控重构，原始长交接文件另作自然使用证据。见 [原始 PDELang](../../published/source/histories/PDELang_history.md)。
