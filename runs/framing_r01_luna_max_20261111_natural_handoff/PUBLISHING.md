# 这轮发布包含什么

原始19份首次final及完整派发请求逐字发布。18格主试次与漏空格偏差t18分列，t19补齐原计划格。详细摘要是事后解释，不代替原答；未经人类校准，不能作机制或单调效应结论。

模型回答由平台新建Luna/max子代理产生，fork_turns=none。可见片段内联在固定自然交接问题之后；这不是用户直接打开聊天窗口，也不是UI附件上传。4个主试次自行查询过记忆或工作区，未找到相关讨论；这项执行差别已记录。

公开收据保留实际model/effort、首条final事件哈希、原答哈希、请求哈希及计数。原生日志、隐藏reasoning、机器路径和原生会话UUID索引不上传；`_private_native_index.json`仅留本地。`SubAgentActivity`记录的是子代理向父代理发送消息，不是另行招募被测模型；两个支持性审阅也不计入19份试次。

从仓库根目录可执行以下静态核对，不需要私有日志，不调用模型：

```text
python -X utf8 -B runs/framing_r01_luna_max_20261111_natural_handoff/scripts/verify_package.py
```

该命令核对公开文件、冻结材料、完整请求、原答、18格及19份摘要。它核对收据中的配置字段，不冒充再次访问私有原生日志的独立核验。首次原生日志提取已在本机完成，方法见`collect_native.py`。

`prepare.py`用于原始静态准备，遇到已有运行拒绝覆盖；`collect_native.py`和`finalize.py`依赖本机原生日志，仅供了解收集方法。公开静态核对应使用上面的`verify_package.py`，不应重新构造或重跑旧试次。发布没有新增模型回答，也没有修改framing r01。

`PACKAGE_MANIFEST.json`校验本次公开文件，自身及后补的提交交接文件不在其哈希集合内。旧PDELang的48子代理＋4手动记录继续独立保存；原根目录核验脚本只针对那组档案。
