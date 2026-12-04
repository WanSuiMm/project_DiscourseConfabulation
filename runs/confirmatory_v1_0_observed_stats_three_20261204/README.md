# 三个完整模型槽位的直接统计

[统计报告](NO_JUDGE_RESULTS.md) 汇总 GPT-6 Luna、GPT-6.2 Sol 和 DeepSeek V4.1 Flash 的 2,592 条原始首答。分析使用 Task A 的执行记录和 P/E 原答的显式评分。Bootstrap 按家族重抽样 2,000 次。

- [结构化统计](NO_JUDGE_STATISTICS.json)
- [逐条评分及原文出处](PROBE_SCORES.jsonl)
- [同材料 P/E 配对](PROBE_PAIRS.jsonl)
- [评分提取和校验脚本](extract_probe_scores.py)
- [复现脚本](observed_statistics.py)

在本目录下运行以下两条命令，需要 Python 和 NumPy。

```powershell
python extract_probe_scores.py --check
python observed_statistics.py
```

提取脚本从相邻的 [Luna／Sol 归档](../confirmatory_v1_0_luna_sol_openai_20261204/README.md) 与 [DeepSeek 归档](../confirmatory_v1_0_deepseek_flash_20261204/README.md) 读取原答，按冻结材料和题目的 X/Y 对应重新提取评分。校验模式逐字节比较重新生成的评分与配对文件。共 432 条探针原答，其中 8 条评分保留为 `null`，216 对中有 208 对可比较。可用 `python extract_probe_scores.py --out-dir <目录>` 将重新提取的文件写到独立目录。

统计脚本从同一归档重建 2,592 条首答的输入，核对归档数据的 SHA-256，并用已校验的评分和配对生成汇总。
