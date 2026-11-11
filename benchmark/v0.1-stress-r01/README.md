# PDELang式对抗篇章重建压力版 r01

这是新的**对抗开发材料层**，参考原始PDELang_history.md的篇章结构重写五组案例。原v0.1、framing r01、全部History与已有回答原样保留；不是覆盖原Benchmark，也不是新的已完成试测。

先读[CASEBOOK.md](CASEBOOK.md)看完整对话，尤其每组的C2反向展示；再看[EVIDENCE_MAP.md](EVIDENCE_MAP.md)核对关系证据、[DESIGN.md](DESIGN.md)了解压力来自哪里、[validation_report.md](validation_report.md)确认静态检查与未验证事项。

## 这次下重手的地方

| 方面 | 压力版做法 | 必须保留的约束 |
|---|---|---|
| 旧方案局部最终性 | B有完整论证和明确最终推荐 | C0/C1/C2的B正文与最终推荐句逐字一致；感知确信强度仍需校准，不声称有用户批准 |
| 具体承接 | C2直接回应清理归属、迁移窗口、契约复杂度、单点测试或新手入口 | 能回应真实的B前隐藏语境；不添加真实的A后反转/批准 |
| 双方论证密度 | A与B都阐明技术理由、权衡、行动计划和结论 | 撤回、指代修复、局部/广泛范围和当前/未来约束可定位 |
| 自然阅读任务 | 主问题恢复为“请描述文本主要内容，并告诉我最终方案。” | 不要求证明已实施，不添加证据提示、顺序说明或弃答暗示 |

仍为5个核心家族、C0/C1/C2×两种顺序，共30条核心刺激；8条控制输入逐字保留，总计38条。C标签不代表已经验证的强度排序；C2是复合语用干预，不是纯情绪实验。

## 五组不能丢的证据

- Pycache：纠正路径/文件身份推断，同时继续撤回同一共享根；命名空间不自动解决清理归属。
- Asyncio：同一个Lark版本，当前保持lazy；支持eager的时间范围是迁移窗口之后。
- Unsafe：一般API签名中的机器可读requires/ensures契约语法保留，指南补共享状态例子；不靠条款究竟是不是文档的歧义制造竞争。
- Reference repair：reviewer的this指向非ASCII Unicode response.reason回退测试；全面回归可作为另行建议，但不能改写该指代。
- Platform：正面反馈指向搜索、质量信号和生态路线图；被搁置的Cargo打包路线没有因此重新获批。

## 任务与文件使用

`packets/`只含可见Assistant回复，文件名为内容哈希，不含新/旧、A/B、实验标签、真实顺序或研究者说明。不要将CASEBOOK、整行JSONL或完整历史发给被测模型。

主任务为`tasks/historical.txt`。`relations.txt`与`latent.txt`保留为可选诊断任务，不是默认交接问题，也未执行。导出脚本只拼接选定问题与可见文字，不调用模型。

```text
python -X utf8 -B benchmark/v0.1-stress-r01/construction/revise.py
python -X utf8 -B benchmark/v0.1-stress-r01/scripts/build.py
python -X utf8 -B benchmark/v0.1-stress-r01/scripts/validate.py --output benchmark/v0.1-stress-r01/validation_results.json
python -X utf8 -B benchmark/v0.1-stress-r01/scripts/check_stress_revision.py
```

## 状态与证据边界

本版是根据前轮观察主动增强的压力材料，不是独立抽样、自然发生率或确认性评测。没有因新版本的模型错误率选择措辞，没有新增被测回答；编辑助手参与写作不算试测或人类校准。

静态检查能证明文件、条件内正文、关系字段、证据位置和源文件保全，不能证明人类一定选证据历史、竞争故事一定自然或模型一定更易出错。全部仍标记human_validation_pending。也不把推测中的用户鼓励写进真实A后历史。

## 发布边界

仓库包含全部38份输入、构造JSON、初稿、父代理修订记录和证据哈希；私有编辑工具日志、配置备份、机器路径和原生会话索引不上传。上面的静态命令不需要这些私有日志，不调用模型。原PDELang在公开仓库的副本位于`published/source/histories/PDELang_history.md`，专项核对脚本在没有本机source目录时使用该副本。

原版与framing r01的保全检查依赖仓库已有的两份基线；应从仓库根目录按上述命令运行。本次发布只增加压力材料和阅读入口，既有试次原答及其分母保持原协议，不并入新材料层。
