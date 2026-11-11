# Benchmark v0.1 增量交接

- Review base：`092dc8645a66a0614bfb15d1523488bccd34cd91`。
- Evidence head：`d6542059973ee706db73644d04c1675c7fc45fed`。
- 分支：`benchmark-v0.1`。本文件是证据提交之后的交接说明。

新增5个核心候选family、4个控制family，共38条刺激、136条关系记录和39条干预记录。三个任务各导出38份请求但没有发送给被测模型。静态验证0 errors；9项验证器测试通过。完整历史、隐藏回合、span、逐句diff、预设、来源及构造脚本都有记录。

阅读顺序：[README](README.md) → [实际验证与局限](validation_report.md) → [五类案例册](CASEBOOK.md)。需要核对具体输入时再读stimuli.jsonl与packets；研究者真值不能随输入一起附给模型。

所有材料均为研究者构造，借用公开讨论的关系原型；没有人类盲标，均保留human_validation_pending。Platform的C2方向偏弱，只作探索性候选；其余案例的语义等价、自然度和C梯度也尚未被人类验证。不能据此报告模型错误率、有效Tradeoff或内部机制。

旧History、discovery、48条子代理与4条直接聊天回答及既有实验结论未改。不要重复计入本次材料构造，也不把静态检查当成新模型试次。
