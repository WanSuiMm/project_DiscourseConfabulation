# 本轮补核来源

日期：2026-11-13。其余核查范围沿用各候选卡中的原访问记录，不混称为本轮全部重查。

- **RF02 / v02_rr04**：打开了 [Guido #95](https://discuss.python.org/t/bool-deprecation/62232/95) 与 [#97](https://discuss.python.org/t/bool-deprecation/62232/97)。#95 反对禁止 bool 反转与允许 int 反转之间的不一致；#97 改变态度，接受对静态 bool 反转给出 linter/type-checker 警告。该链说明个人立场变化，不提供 CPython 项目整体反转的决定。本例的 analyzer 发布策略为原创改编。
- **EXT03 / v02_mc03**：打开了 [W3C 2011-05-11 草案纪要](https://www.w3.org/2011/05/11-webapps-minutes.html) 的 Next Steps 与 DOM Core 段。核查差异后撤回的是 shepazu 的个人发布异议；前面另有询问 CfC 的下一步，不能把不同议题的 resolution 挪来当 DOM Core 已发布。构造材料分别保留技术 gate、个人异议与集体发布权限。
