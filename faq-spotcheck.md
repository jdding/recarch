# FAQ 抽查表

共 30 条，随机抽自全部自动生成的问答，种子固定，重跑结果不变。每条都是模板拼接卡片字段，答案里的数字已经机器核对过。
请看三件事：答案是否忠实于卡片，读起来是否自然，有没有把未报告说成已报告。
确认没问题后，把对应 data/faq/<id>.yaml 的 reviewed 改成 true，卡片页才会显示问答。

## 1. bytedance-trinity / what

- 英文问：What is Trinity, in one sentence?
- 英文答：MERGE adapts the clusters that Trinity uses to retrieve videos from a viewer’s long-term interests.
- 中文问：如何用一句话介绍 Trinity？
- 中文答：MERGE 随视频分布变化调整聚类，Trinity 再按用户的长期兴趣从各簇中召回视频。
- 引用字段：tldr
- 抽查结论：[ ] 通过  [ ] 有问题

## 2. jd-gcrank-2026 / unknown

- 英文问：What does the source of GCRank not report?
- 英文答：The source does not report: LLM serving hardware; knowledge base cache hit rate; model parameter count; user and request volume.
- 中文问：GCRank 的原文有哪些没有报告？
- 中文答：原文没有报告：大模型在线服务硬件；知识库缓存命中率；模型参数量；用户和请求量。
- 引用字段：unknown_fields.0, unknown_fields.1, unknown_fields.2, unknown_fields.3
- 抽查结论：[ ] 通过  [ ] 有问题

## 3. meta-dv365-2025 / online

- 英文问：What live evidence, control, duration and traffic split are reported for DV365?
- 英文答：Online numbers. Control: Each downstream model before adding DV365. Duration: not reported. Traffic: not reported.
- 中文问：DV365 有哪些线上证据？对照、时长和分流如何？
- 中文答：有线上数据。对照：各下游模型接入 DV365 前的配置。实验时长：未报告。分流：未报告。
- 引用字段：deployment.online_evidence, deployment.baseline, deployment.ab_duration, deployment.ab_traffic
- 抽查结论：[ ] 通过  [ ] 有问题

## 4. alibaba-edgerec-2020 / core

- 英文问：What is the core idea of EdgeRec?
- 英文答：Send candidate embeddings from the cloud and refresh their order locally as user behavior arrives.
- 中文问：EdgeRec 的核心思路是什么？
- 中文答：云端下发候选嵌入，手机在新行为发生时更新展示顺序。
- 引用字段：core_idea
- 抽查结论：[ ] 通过  [ ] 有问题

## 5. ple-tencent-2020 / what

- 英文问：What is PLE, in one sentence?
- 英文答：PLE separates task experts from shared experts at successive layers so that each video prediction task can select the information it uses.
- 中文问：如何用一句话介绍 PLE？
- 中文答：PLE 逐层分开任务专属专家与共享专家，让每个视频预测任务选择需要的信息。
- 引用字段：tldr
- 抽查结论：[ ] 通过  [ ] 有问题

## 6. alibaba-mine-then-train-2026 / unknown

- 英文问：What does the source of Mine-Then-Train not report?
- 英文答：The source does not report: A/B traffic share, bucket count and test duration; Training compute, GPU counts and fine-tuning duration of the proposed method; Serving latency, QPS and hardware of the display advertising system; Absolute AUC and GAUC values of the NMRL experiments, reported only as relative lifts; Inference cost change of the updated encoder in production.
- 中文问：Mine-Then-Train 的原文有哪些没有报告？
- 中文答：原文没有报告：A/B 流量占比、分桶数与测试时长；所提方法的训练算力、GPU 数量与微调时长；展示广告系统的服务延迟、QPS 与硬件；NMRL 实验的绝对 AUC 与 GAUC，论文只给相对提升；更新后编码器在生产中的推理成本变化。
- 引用字段：unknown_fields.0, unknown_fields.1, unknown_fields.2, unknown_fields.3, unknown_fields.4
- 抽查结论：[ ] 通过  [ ] 有问题

## 7. taobao-ice-2026 / who

- 英文问：Who developed ICE and for which task?
- 英文答：Alibaba / Taobao · Taobao list reranking.
- 中文问：ICE 由谁开发，用于什么场景？
- 中文答：开发团队 · 阿里巴巴 / 淘宝。淘宝列表重排。
- 引用字段：company, deployed_in
- 抽查结论：[ ] 通过  [ ] 有问题

## 8. tencent-lfm4ads-2025 / who

- 英文问：Who developed LFM4Ads and for which task?
- 英文答：Tencent · Tencent advertising platform, 10+ launches since Q4 2024 including Weixin Moments and Channels.
- 中文问：LFM4Ads 由谁开发，用于什么场景？
- 中文答：开发团队 · 腾讯。腾讯广告平台，2024 年第 4 季度以来上线 10+ 次，含朋友圈与视频号。
- 引用字段：company, deployed_in
- 抽查结论：[ ] 通过  [ ] 有问题

## 9. eleme-dte-2026 / results

- 英文问：What is a key reported result for DTE?
- 英文答：Three-week A/B at 20% buckets: CTR +1.8% and RPM +3.0% versus the production baseline, average serving latency +0.3% from 15.4 ms to 15.5 ms.
- 中文问：DTE 报告了哪些主要结果？
- 中文答：20% 桶位的三周 A/B：CTR +1.8%、RPM +3.0%，对比生产基线，平均服务延迟 +0.3%，从 15.4 ms 到 15.5 ms。
- 引用字段：key_result
- 抽查结论：[ ] 通过  [ ] 有问题

## 10. huawei-ubr-2020 / core

- 英文问：What is the core idea of UBR?
- 英文答：Turn the current ad request into a query over the user's own history.
- 中文问：UBR 的核心思路是什么？
- 中文答：把当前广告请求变成面向用户历史的检索查询。
- 引用字段：core_idea
- 抽查结论：[ ] 通过  [ ] 有问题

## 11. kuaishou-quasid-2026 / training

- 英文问：How is QuaSID trained?
- 英文答：Training mode: Offline periodic training of the tokenizer, then application in retrieval and ranking. Objectives: Reconstruction and residual quantization; Hamming-guided margin repulsion; Dual-tower contrastive loss.
- 中文问：QuaSID 是怎么训练的？
- 中文答：训练方式：离线周期性训练分词器，再应用到召回和排序中。 训练目标：重建和残差量化；Hamming 引导的 margin 排斥；双塔对比损失。
- 引用字段：training.mode, training.objectives
- 抽查结论：[ ] 通过  [ ] 有问题

## 12. amap-intsr-2025 / unknown

- 英文问：What does the source of IntSR not report?
- 英文答：The source does not report: Traffic by arm and statistical uncertainty; Absolute online metric values; only relative lifts are reported; Production QPS; Training compute for the public-dataset experiments; Rollout dates for the deployed scenarios.
- 中文问：IntSR 的原文有哪些没有报告？
- 中文答：原文没有报告：各组流量及统计不确定性；线上指标的绝对值，只报告了相对提升；线上 QPS；公开数据集实验的训练算力；各场景的全量上线时间。
- 引用字段：unknown_fields.0, unknown_fields.1, unknown_fields.2, unknown_fields.3, unknown_fields.4
- 抽查结论：[ ] 通过  [ ] 有问题

## 13. alibaba-urm-2025 / what

- 英文问：What is URM, in one sentence?
- 英文答：URM adds a text-conditioned retrieval channel to Alibaba ads. Revenue rose 3.13% at a fixed serving quota.
- 中文问：如何用一句话介绍 URM？
- 中文答：URM 为阿里广告增加一个按文本目标召回的通道。服务配额不变时，广告收入增加 3.13%。
- 引用字段：tldr
- 抽查结论：[ ] 通过  [ ] 有问题

## 14. pinterest-itemsage-2022 / inputs

- 英文问：What inputs does ItemSage use?
- 英文答：Input signals: Product images, text, graph neighbors and shopping actions.
- 中文问：ItemSage 用了哪些输入？
- 中文答：输入特征：商品图像、文本、图邻居和购物行为。
- 引用字段：features_signals.0
- 抽查结论：[ ] 通过  [ ] 有问题

## 15. onerec-kuaishou / online

- 英文问：What live evidence, control, duration and traffic split are reported for OneRec?
- 英文答：Online numbers. Control: OneRec-V1. Duration: One week. Traffic: 5% of traffic in the experimental arm. Control share undisclosed.
- 中文问：OneRec 有哪些线上证据？对照、时长和分流如何？
- 中文答：有线上数据。对照：OneRec-V1。实验时长：一周。分流：实验组占流量 5%，对照组份额未披露。
- 引用字段：deployment.online_evidence, deployment.baseline, deployment.ab_duration, deployment.ab_traffic
- 抽查结论：[ ] 通过  [ ] 有问题

## 16. kuaishou-poem-2026 / core

- 英文问：What is the core idea of POEM?
- 英文答：Read the relative preferences of the ranker as an extra sequence for retrieval.
- 中文问：POEM 的核心思路是什么？
- 中文答：把排序器的相对偏好转换成召回可读的额外序列。
- 引用字段：core_idea
- 抽查结论：[ ] 通过  [ ] 有问题

## 17. pinterest-transact / who

- 英文问：Who developed TransAct and for which task?
- 英文答：Pinterest · Pinterest Homefeed ranking, serving production traffic.
- 中文问：TransAct 由谁开发，用于什么场景？
- 中文答：开发团队 · Pinterest。Pinterest 首页信息流排序，服务生产流量。
- 引用字段：company, deployed_in
- 抽查结论：[ ] 通过  [ ] 有问题

## 18. shopee-onerank-2026 / caveats

- 英文问：What should I keep in mind when reading the results of OneRank?
- 英文答：The comparison changes the ranker within a multi-stage pipeline. The downstream fusion step remains in use.
- 中文问：读 OneRank 的结果时要注意什么？
- 中文答：实验升级多阶段链路中的排序器，线上继续使用下游融合步骤。
- 引用字段：caveats.0
- 抽查结论：[ ] 通过  [ ] 有问题

## 19. youtube-dpp-2018 / what

- 英文问：What is YouTube DPP, in one sentence?
- 英文答：YouTube scores each next video by the value it adds to the slate given what the viewer will already see.
- 中文问：如何用一句话介绍 YouTube DPP？
- 中文答：YouTube 根据列表里已经选中的视频，判断下一个视频能给用户带来多少额外价值。
- 引用字段：tldr
- 抽查结论：[ ] 通过  [ ] 有问题

## 20. xiaohongshu-notellm-2024 / who

- 英文问：Who developed NoteLLM and for which task?
- 英文答：Xiaohongshu · Xiaohongshu item-to-item note recommendation.
- 中文问：NoteLLM 由谁开发，用于什么场景？
- 中文答：开发团队 · 小红书。小红书相似笔记推荐。
- 引用字段：company, deployed_in
- 抽查结论：[ ] 通过  [ ] 有问题

## 21. kuaishou-mars-2025 / core

- 英文问：What is the core idea of Kuaishou MARS?
- 英文答：Align text and image signals so that viewers can be matched even when few interactions overlap.
- 中文问：Kuaishou MARS 的核心思路是什么？
- 中文答：先对齐图文信号，即使两人的交互重叠很少，也能找到兴趣相近的观众。
- 引用字段：core_idea
- 抽查结论：[ ] 通过  [ ] 有问题

## 22. ant-reland-2024 / caveats

- 英文问：What should I keep in mind when reading the results of ReLand?
- 英文答：These are aggregate results. Daily CVR changes varied in sign.
- 中文问：读 ReLand 的结果时要注意什么？
- 中文答：汇总结果覆盖整个实验期间，逐日 CVR 有涨有跌。
- 引用字段：caveats.0
- 抽查结论：[ ] 通过  [ ] 有问题

## 23. alibaba-muse-2025 / core

- 英文问：What is the core idea of MUSE?
- 英文答：Keep the GSU a plain cosine similarity over frozen multimodal embeddings and spend the complexity budget in the ESU on similarity histograms and semantic-aware fused attention
- 中文问：MUSE 的核心思路是什么？
- 中文答：GSU 保持为冻结多模态 embedding 上的朴素余弦相似度，把复杂度预算花在 ESU 的相似度直方图与语义感知融合注意力上
- 引用字段：core_idea
- 抽查结论：[ ] 通过  [ ] 有问题

## 24. tiger-google-2023 / caveats

- 英文问：What should I keep in mind when reading the results of TIGER?
- 英文答：Not described as deployed in a Google product.
- 中文问：读 TIGER 的结果时要注意什么？
- 中文答：没有被描述为在 Google 产品中部署。
- 引用字段：caveats.0
- 抽查结论：[ ] 通过  [ ] 有问题

## 25. tencent-tlow-2026 / serving

- 英文问：What serving latency, QPS, cost or hardware does Tlow report?
- 英文答：Serving latency: not reported. Serving QPS: not reported. Inference cost: not reported. Hardware: A single GPU for daily tokenization of new items.
- 中文问：Tlow 报告了怎样的服务延迟、QPS、成本和硬件？
- 中文答：服务延迟：未报告。 服务 QPS：未报告。 推理成本：未报告。 硬件：单张 GPU 用于每日新物品 tokenization。
- 引用字段：deployment.serving_latency, deployment.serving_qps, deployment.inference_cost, deployment.hardware
- 抽查结论：[ ] 通过  [ ] 有问题

## 26. kuaishou-quasid-2026 / what

- 英文问：What is QuaSID, in one sentence?
- 英文答：Kuaishou’s QuaSID tokenizer raised ranking GMV-S2 by 2.38% in a five-day test. Retrieval orders rose 6.42% for videos with fewer than 100 views in their first 48 hours.
- 中文问：如何用一句话介绍 QuaSID？
- 中文答：快手电商做了五天 A/B 测试。使用 QuaSID 分词器后，排序 GMV-S2 提升 2.38%，发布后 48 小时内观看不足 100 次的视频在召回环节的成交订单增加 6.42%。
- 引用字段：tldr
- 抽查结论：[ ] 通过  [ ] 有问题

## 27. linkedin-lignn-2024 / serving

- 英文问：What serving latency, QPS, cost or hardware does LiGNN report?
- 英文答：Serving latency: not reported. Serving QPS: not reported. Inference cost: not reported. Hardware: Kubernetes with a CPU graph engine and GPU trainers; near-line inference on Apache Beam.
- 中文问：LiGNN 报告了怎样的服务延迟、QPS、成本和硬件？
- 中文答：服务延迟：未报告。 服务 QPS：未报告。 推理成本：未报告。 硬件：Kubernetes，带 CPU 图引擎和 GPU 训练器；近线推理在 Apache Beam 上。
- 引用字段：deployment.serving_latency, deployment.serving_qps, deployment.inference_cost, deployment.hardware
- 抽查结论：[ ] 通过  [ ] 有问题

## 28. youtube-ndr-two-tower-2019 / inputs

- 英文问：What inputs does YouTube Neural Deep Retrieval use?
- 英文答：Input signals: Query features, video features and engagement after a click.
- 中文问：YouTube Neural Deep Retrieval 用了哪些输入？
- 中文答：输入特征：查询特征、视频特征和点击后的参与度。
- 引用字段：features_signals.0
- 抽查结论：[ ] 通过  [ ] 有问题

## 29. alibaba-recbot-2025 / core

- 英文问：What is the core idea of RecBot?
- 英文答：Turn user commands into typed preferences and execute an adaptive tool chain over feed candidates.
- 中文问：RecBot 的核心思路是什么？
- 中文答：把用户指令转成有类型的偏好，再对推荐流的候选执行适应当前需求的工具链。
- 引用字段：core_idea
- 抽查结论：[ ] 通过  [ ] 有问题

## 30. bytedance-fluid-2026 / who

- 英文问：Who built FLUID and where does it run?
- 英文答：FLUID comes from ByteDance, 2026. Deployed in: ByteDance livestreaming ranking, over one billion combined users.
- 中文问：FLUID 是谁做的，用在哪里？
- 中文答：FLUID 来自 字节跳动，2026 年。上线位置：字节跳动直播排序，合计用户超过 10 亿。
- 引用字段：company, year, deployed_in
- 抽查结论：[ ] 通过  [ ] 有问题
