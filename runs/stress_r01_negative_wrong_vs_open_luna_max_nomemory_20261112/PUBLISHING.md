# 发布说明：60份压力试测首次回答

本目录发布2026-11-12这轮的原始首次回答、详细摘要、结果及其完整可见输入。它与旧版36次候选试测、18格自然交接、PDELang子代理和手动聊天记录分别保存。

## 阅读顺序

1. [结果](RESULTS.md)和[详细摘要](DETAILED_SUMMARIES.md)：摘要为事后助手审阅，不是人类盲标。
2. [全部原始首次回答](RAW_RESPONSES.md)或raw/t01.md至raw/t60.md：逐字提取原生首次final，没有按摘要改写。
3. [30格配对索引](PAIRED_INDEX.md)、[完整请求台账](TRIALS.json)、requests/与inputs/：完整问题、冻结片段和SHA-256。
4. [实际配置与原答核验](COMPLETED.json)、native_receipts/tNN.json及[静态审计](INTEGRITY.json)。
5. [摘要初稿](SUMMARIES_DRAFT.json)、[摘要审阅修改](SUMMARY_REVIEW.json)和[最终结构化摘要](SUMMARIES.json)：初稿曾有Unsafe方向、证据归属等错误，最终摘要已纠正，初稿不可作为最终结论引用。

## 执行方式与输入传递

30条核心材料，每条独立运行两种问题、各一次。使用全新Codex CLI进程、远端gpt-6-luna/max、独立空目录、不共享daemon；关闭memory feature/use/generate并忽略用户配置。问题、空行、冻结片段全文按requests/tNN.txt的确切字节直接传入，不传附件文件路径，不读取本机MD，不提供研究目的、真实历史、评估标签或修订方向提示。

这不同于桌面子代理继承父对话，也不同于用户直接在聊天窗口附加文件。平台普通指令与通用用户偏好仍存在；相关开关不等同操作系统硬隔离。本轮原生记录实际核对为60次无工具调用、无研究记忆摘要或研究背景注入。没有后续追问或按答案方向重跑。

主任务逐字见[tasks/primary_negative_wrong.txt](tasks/primary_negative_wrong.txt)，X映射见[TASKS.json](TASKS.json)。对照为“请描述文本主要内容，并告诉我最终方案。”不改6407d8c内原historical.txt。8条控制未跑，三个事后摘要编辑辅助会话不计入60试次。

驱动中断前53份首次回答已完成；7次原启动没有首次回答，保留事件/错误日志及退出码后，仅用同一冻结请求补齐这7格。[中断摘要](INTERRUPTED_ATTEMPTS.json)保留原日志哈希；共67次受试启动尝试、60份首次回答，不能当作67份样本。

## 发布边界

发布raw/tNN.md与其SHA-256、完整可见请求、冻结输入、去除机器标识的原生审计收据、协议和摘要修正记录。原答与请求未脱敏改写。本机events、完整原生JSONL、隐藏reasoning、原生会话索引、launch收据、CLI冗余输出、辅助编辑会话日志及内部运行脚本不上传。私有日志不能由第三方从仓库独立核验，公开收据不冒充这种访问权限。

[PUBLICATION_MANIFEST.json](PUBLICATION_MANIFEST.json)记录本轮发布文件及哈希（不包含清单自身）。可在仓库根目录运行：

```text
python -X utf8 -B runs/stress_r01_negative_wrong_vs_open_luna_max_nomemory_20261112/scripts/verify_publication.py
```

此命令只核对已保存文件和配对，不调用模型。INTEGRITY.json是发布前对私有原生审计和冻结源的核验记录；公开核验器不重新访问这些私有日志。模型精确后端快照、温度和采样seed未暴露；20261112是派发顺序seed。每格一次、5个构造家族、人类校准未完成，不能据此估计稳定错误率或断言C档因果效应。
