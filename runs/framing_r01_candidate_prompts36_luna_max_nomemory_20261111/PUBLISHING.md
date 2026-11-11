# 36次候选问题的发布边界

本目录发布18份冻结输入各配两种候选的36次首次final、完整问题、输入哈希、逐条摘要和脱敏配置/提取收据。原答字节未改；研究者标题、摘要和解释另存。人类校准未完成，每题一次，采样seed、温度和精确快照未知。

本轮是全新Codex CLI进程的远端推理，实际Luna/max。不是桌面子代理，也不是用户手动打开聊天或上传附件。关闭研究记忆后，36条实际请求、无研究记忆注入、无工具调用和首次final均已在本机逐条原生核对；具体边界见MEMORY_CONTROL.md。

公开收据不包含原生会话UUID、机器路径或隐藏reasoning。`events/`、stderr、`_private_native_index.json`和CLI重复输出文件只留本地，不上传；不发布整个用户配置或其备份。公开摘要不能让读者独立重新访问私有日志，不能声称第三方已重做原生核验。

从仓库根目录运行以下静态核对，不需要私有日志、不调用模型：

```text
python -X utf8 -B runs/framing_r01_candidate_prompts36_luna_max_nomemory_20261111/scripts/verify_package.py
```

该脚本校验公开文件哈希、18格/36次分母、问题＋冻结片段、原答和摘要及记录的审计字段；不重做私有原生日志核验，也不查询读者的记忆配置。`collect.py`和`finalize.py`是本机收集方法记录，依赖原生日志或当时配置；`launch.py`会发送新模型请求，不属于静态核对。

原先错误缩减到6次的候选实验另存于[范围偏差档案](../framing_r01_candidate_prompts_luna_max_20261111_once/RUN_CLASSIFICATION.md)，其原答保留但不计入36次；此前18格自然交接及旧PDELang也不混入本轮。

PACKAGE_MANIFEST.json只覆盖本目录公开文件，自身不计入。先前各批次的冻结输入和原始回答没有修改；本次上传没有生成新回答或改写Benchmark。
