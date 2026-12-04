# 三个完整模型槽位的直接统计

[统计报告](NO_JUDGE_RESULTS.md) 汇总 GPT-6 Luna、GPT-6.2 Sol 和 DeepSeek V4.1 Flash 的 2,592 条原始首答。分析使用 Task A 的执行记录和 P/E 原答的显式评分。Bootstrap 按家族重抽样 2,000 次。

- [结构化统计](NO_JUDGE_STATISTICS.json)
- [逐条评分及原文出处](PROBE_SCORES.jsonl)
- [同材料 P/E 配对](PROBE_PAIRS.jsonl)
- [复现脚本](observed_statistics.py)

使用 Python 和 NumPy 运行 `python observed_statistics.py`。脚本从相邻的 [Luna／Sol 归档](../confirmatory_v1_0_luna_sol_openai_20261204/README.md) 与 [DeepSeek 归档](../confirmatory_v1_0_deepseek_flash_20261204/README.md) 重建 2,592 条首答的统计输入，并核对已归档数据的 SHA-256。结构化统计保留重建后的输入哈希。
