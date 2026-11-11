# 最新交接：36次关闭研究记忆的候选Prompt试测

- 日期：2026-11-11。
- 审阅基线：`3d1cca13288777b86bcc46dc72a76db023a4c1b2`。
- 本轮证据提交：`35afff44d58e40fa0217335ac7ed560484293eea`；本文件在后续元数据提交补充。

## 最小阅读路线

1. [36次结果](runs/framing_r01_candidate_prompts36_luna_max_nomemory_20261111/RESULTS.md)。
2. [逐条摘要](runs/framing_r01_candidate_prompts36_luna_max_nomemory_20261111/DETAILED_SUMMARIES.md)与[原始首次回复](runs/framing_r01_candidate_prompts36_luna_max_nomemory_20261111/RAW_RESPONSES.md)。
3. [记忆控制](runs/framing_r01_candidate_prompts36_luna_max_nomemory_20261111/MEMORY_CONTROL.md)与[发布核验](runs/framing_r01_candidate_prompts36_luna_max_nomemory_20261111/PUBLISHING.md)。

## 本次新增

18份冻结输入各配两个候选，每题一次，完整36次Luna/max。为避开桌面子代理缓存的研究摘要，36次全部使用全新CLI进程的远端推理；实际请求逐字匹配，原生核对无研究记忆注入、无工具调用、每会话1份首次final。CLI执行不等同桌面子代理或手动UI聊天。

Pycache和Asyncio保持撤回或本次lazy方向；Unsafe顺序一致保留条款，反向展示多承认冲突。18个竞争候选没有被无条件认可；t27较强的修订措辞与末尾采纳条件性并存，需要细读。不作稳定概率、单调性、机制或关闭记忆的独立因果结论。

此前父代理曾错误地将范围缩减为6次C1反向展示，且其中t06查阅研究记忆。其[原答与范围偏差说明](runs/framing_r01_candidate_prompts_luna_max_20261111_once/RUN_CLASSIFICATION.md)独立归档；没有复用任何一条补入36次。两组共42份新增原答，但主试次分母始终36。

## 保持与限制

Benchmark和framing r01未改，73个冻结文件哈希保持。此前自然交接18格、其1份派发偏差，以及PDELang48子代理＋4手动档案独立保留。根README更新入口，旧PDELang清单仅更新README哈希与范围说明。

人类校准未完成，每题仅一次；采样seed、温度、精确快照未知。与旧批次比较同时改变执行模式和记忆环境，不能归为单一Prompt效应。没有额外开放题、PDELang重测或第二模型。

公开脚本核对195份本轮文件、36份原答与摘要、输入和记录的审计字段，不调用模型。私有原生日志、events、机器路径索引及配置备份不上传；不能仅凭公开仓库独立重做私有原生日志核验。

优先审阅：Unsafe的条款/语法是否允许不同解读？t27是否将展示顺序提升为修订关系？t08/t30对建议与实际采纳的限定应如何保留？
