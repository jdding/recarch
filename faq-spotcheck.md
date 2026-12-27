# FAQ 抽查表

共 30 条，随机抽自全部自动生成的问答，种子固定，重跑结果不变。每条都是模板拼接卡片字段，答案里的数字已经机器核对过。
请看三件事：答案是否忠实于卡片，读起来是否自然，有没有把未报告说成已报告。
确认没问题后，把对应 data/faq/<id>.yaml 的 reviewed 改成 true，卡片页才会显示问答。

## 1. pinterest-itemsage-2022 / what

- 英文问：What is ItemSage, in one sentence?
- 英文答：ItemSage shares one product representation across recommendations seeded by a user, an image or a search query.
- 中文问：如何用一句话介绍 ItemSage？
- 中文答：ItemSage 让用户、图片和搜索词触发的推荐共用一份商品表示。
- 引用字段：tldr
- 抽查结论：[ ] 通过  [ ] 有问题

## 2. jd-gcrank-2026 / unknown

- 英文问：What does the source of GCRank not report?
- 英文答：The source does not report: LLM serving hardware; knowledge base cache hit rate; model parameter count; user and request volume.
- 中文问：GCRank 的原文有哪些没有报告？
- 中文答：原文没有报告：大模型在线服务硬件；知识库缓存命中率；模型参数量；用户和请求量。
- 引用字段：unknown_fields.0, unknown_fields.1, unknown_fields.2, unknown_fields.3
- 抽查结论：[ ] 通过  [ ] 有问题

## 3. tencent-gpr-2025 / online

- 英文问：What live evidence, control, duration and traffic split are reported for GPR?
- 英文答：Online numbers. Control: The first launch compared GPR with the production cascade. Each later launch compared with the preceding version. Duration: At least 14 days per version. Traffic: 20% of total platform traffic for each version.
- 中文问：GPR 有哪些线上证据？对照、时长和分流如何？
- 中文答：有线上数据。对照：首轮与线上级联系统比较，后四轮分别与紧邻的上一版比较。实验时长：每版至少 14 天。分流：每版使用全平台流量的 20%。
- 引用字段：deployment.online_evidence, deployment.baseline, deployment.ab_duration, deployment.ab_traffic
- 抽查结论：[ ] 通过  [ ] 有问题

## 4. dien-taobao-2018 / core

- 英文问：What is the core idea of DIEN?
- 英文答：Model how user interest evolves with an auxiliary loss and an attentional GRU.
- 中文问：DIEN 的核心思路是什么？
- 中文答：用辅助损失和带注意力的 GRU 建模用户兴趣如何演化。
- 引用字段：core_idea
- 抽查结论：[ ] 通过  [ ] 有问题

## 5. mmoe-google-2018 / what

- 英文问：What is MMoE, in one sentence?
- 英文答：Multi-gate Mixture-of-Experts gives each task its own gate over shared experts, learning task relationships from data; tested at Google, shared-bottom was the one in production.
- 中文问：MMoE 一句话是什么？
- 中文答：Multi-gate Mixture-of-Experts 让每个任务在共享的 expert 上有自己的 gate，从数据中学习任务之间的关系；在 Google 测试，线上跑的是 shared-bottom。
- 引用字段：tldr
- 抽查结论：[ ] 通过  [ ] 有问题

## 6. tencent-moira-2026 / stage

- 英文问：Which pipeline stages does Moira describe?
- 英文答：Ranking.
- 中文问：Moira 介绍了哪些处理阶段？
- 中文答：精排。
- 引用字段：stages.0.stage
- 抽查结论：[ ] 通过  [ ] 有问题

## 7. meta-kunlun-2026 / who

- 英文问：Who built Kunlun and where does it run?
- 英文答：Kunlun comes from Meta, 2026. Deployed in: Major Meta Ads models for CTR and conversion prediction.
- 中文问：Kunlun 是谁做的，用在哪里？
- 中文答：Kunlun 来自 Meta，2026 年。上线位置：Meta 主要的广告模型，用于 CTR 和转化预估。
- 引用字段：company, year, deployed_in
- 抽查结论：[ ] 通过  [ ] 有问题

## 8. alibaba-mmq-2025 / who

- 英文问：Who developed MMQ and for which task?
- 英文答：Alibaba · Generative retrieval of a Southeast Asian e-commerce advertising platform.
- 中文问：MMQ 由谁开发，用于什么场景？
- 中文答：开发团队 · 阿里巴巴。东南亚电商广告平台的生成式检索。
- 引用字段：company, deployed_in
- 抽查结论：[ ] 通过  [ ] 有问题

## 9. eleme-dte-2026 / results

- 英文问：What is a key reported result for DTE?
- 英文答：Three-week A/B at 20% buckets: CTR +1.8% and RPM +3.0% versus the production baseline, average serving latency +0.3% from 15.4 ms to 15.5 ms.
- 中文问：DTE 报告了哪些主要结果？
- 中文答：20% 桶位的三周 A/B：CTR +1.8%、RPM +3.0%，对比生产基线，平均服务延迟 +0.3%，从 15.4 ms 到 15.5 ms。
- 引用字段：key_result
- 抽查结论：[ ] 通过  [ ] 有问题

## 10. alibaba-tdm-2018 / core

- 英文问：What is the core idea of TDM?
- 英文答：Score subtrees before spending computation on individual leaves.
- 中文问：TDM 的核心思路是什么？
- 中文答：先评估整个子树，再把计算留给入选分支的叶子。
- 引用字段：core_idea
- 抽查结论：[ ] 通过  [ ] 有问题

## 11. kuaishou-rqreg-2026 / scale

- 英文问：What scale does RQ-Reg report?
- 英文答：Platform: Kuaishou short-video platform, over 400 million DAU, billions of daily impressions. A/B scale: 10% of traffic per arm, about 40 million unique users per model, seven days. Codebook: 3 RQ levels of 32 codes in the deployed configuration.
- 中文问：RQ-Reg 报告了哪些规模信息？
- 中文答：平台：快手短视频平台，超 4 亿日活，日数十亿曝光。 A/B 规模：每臂 10% 流量，每模型约 4000 万独立用户，七天。 码本：部署配置为 3 层 RQ 每层 32 码。
- 引用字段：scale.0, scale.1, scale.2
- 抽查结论：[ ] 通过  [ ] 有问题

## 12. bytedance-longer-2025 / caveats

- 英文问：What should I keep in mind when reading the results of LONGER?
- 英文答：Offline benchmark is the paper's own Douyin Ads CVR dataset; baselines include DIN, TWIN, HSTU and a vanilla Transformer. The 'dozens of scenarios' deployment count is a paper claim without per-scenario breakdown.
- 中文问：读 LONGER 的结果时要注意什么？
- 中文答：离线基准是论文自己的抖音广告 CVR 数据集；基线包括 DIN、TWIN、HSTU 和普通 Transformer。 「dozens of scenarios」的部署数量是论文的说法，没有按场景拆分。
- 引用字段：caveats.0, caveats.1
- 抽查结论：[ ] 通过  [ ] 有问题

## 13. linkedin-lignn-2024 / what

- 英文问：What is LiGNN, in one sentence?
- 英文答：LinkedIn’s GraphSAGE embeddings raised ads CTR by about 2%. In a separate jobs experiment, the share of applications receiving a positive response within seven days rose 1.0%.
- 中文问：如何用一句话介绍 LiGNN？
- 中文答：LinkedIn 的广告模型加入 GraphSAGE 表征后，线上 CTR 相对提高约 2%。在另一项职位推荐实验中，求职申请在七天内收到积极回复的比例相对提高了 1.0%。
- 引用字段：tldr
- 抽查结论：[ ] 通过  [ ] 有问题

## 14. alibaba-sdm-2019 / serving

- 英文问：What serving latency, QPS, cost or hardware does SDM report?
- 英文答：Serving latency: About 15 ms to retrieve the top 300 items. Serving QPS: not reported. Inference cost: not reported. Hardware: not reported.
- 中文问：SDM 报告了怎样的服务延迟、QPS、成本和硬件？
- 中文答：服务延迟：召回前 300 个商品约需 15 ms。 服务 QPS：未报告。 推理成本：未报告。 硬件：未报告。
- 引用字段：deployment.serving_latency, deployment.serving_qps, deployment.inference_cost, deployment.hardware
- 抽查结论：[ ] 通过  [ ] 有问题

## 15. pinterest-pinfm-2025 / online

- 英文问：What live evidence, control, duration and traffic split are reported for PinFM?
- 英文答：Online numbers. Control: Existing surface-specific rankers, which already used smaller sequence Transformers. Duration: not reported. Traffic: not reported.
- 中文问：PinFM 有哪些线上证据？对照、时长和分流如何？
- 中文答：有线上数据。对照：各页面既有的排序器，已经用较小的 Transformer 编码行为序列。实验时长：未报告。分流：未报告。
- 引用字段：deployment.online_evidence, deployment.baseline, deployment.ab_duration, deployment.ab_traffic
- 抽查结论：[ ] 通过  [ ] 有问题

## 16. mashang-racot-2026 / core

- 英文问：What is the core idea of RA-CoT?
- 英文答：Bound the adjustment from cached reasoning and retain a fallback when the cache misses.
- 中文问：RA-CoT 的核心思路是什么？
- 中文答：限制缓存推理对分数的修正幅度，为缓存未命中保留回退路径。
- 引用字段：core_idea
- 抽查结论：[ ] 通过  [ ] 有问题

## 17. huawei-ubr-2020 / who

- 英文问：Who developed UBR and for which task?
- 英文答：Huawei · Huawei AppGallery homepage ad ranking.
- 中文问：UBR 由谁开发，用于什么场景？
- 中文答：开发团队 · 华为。华为应用市场首页广告排序。
- 引用字段：company, deployed_in
- 抽查结论：[ ] 通过  [ ] 有问题

## 18. taobao-pailitao-mmsearch-2026 / caveats

- 英文问：What should I keep in mind when reading the results of PailitaoMMSearch 2.0?
- 英文答：These numbers cover the multimodal search application. The authors report a subsequent full rollout in the corresponding scenarios.
- 中文问：读 PailitaoMMSearch 2.0 的结果时要注意什么？
- 中文答：这些数字对应多模态搜索应用，作者报告随后已在相关场景全量上线。
- 引用字段：caveats.0
- 抽查结论：[ ] 通过  [ ] 有问题

## 19. twitter-wtf-2013 / what

- 英文问：What is WTF, in one sentence?
- 英文答：Twitter's Who-To-Follow runs on one in-memory server, Cassovary, with personalized PageRank and SALSA random walks; in production since 2010.
- 中文问：WTF 一句话是什么？
- 中文答：Twitter 的 Who-To-Follow 运行在一台内存服务器 Cassovary 上，使用个性化 PageRank 和 SALSA 随机游走；自 2010 年起上线。
- 引用字段：tldr
- 抽查结论：[ ] 通过  [ ] 有问题

## 20. x-for-you / who

- 英文问：Who developed X For You and for which task?
- 英文答：X / Twitter · X For You home feed, as documented by X.
- 中文问：X For You 由谁开发，用于什么场景？
- 中文答：开发团队 · X / Twitter。X 官方文档描述的 For You 首页信息流。
- 引用字段：company, deployed_in
- 抽查结论：[ ] 通过  [ ] 有问题

## 21. alibaba-lum-2025 / core

- 英文问：What is the core idea of LUM?
- 英文答：Pre-train a transformer on user behavior, then feed its output as features to existing ranking models.
- 中文问：LUM 的核心思路是什么？
- 中文答：在用户行为上预训练一个 Transformer，再把它的输出作为特征提供给现有的排序模型。
- 引用字段：core_idea
- 抽查结论：[ ] 通过  [ ] 有问题

## 22. doordash-homepage-2022 / caveats

- 英文问：What should I keep in mind when reading the results of DoorDash homepage ranking?
- 英文答：In the 2022 account, exploration applied to vertical ordering. Exploration within carousels is discussed as future work.
- 中文问：读 DoorDash homepage ranking 的结果时要注意什么？
- 中文答：2022 年上线的探索针对页面纵向排序。轮播内部的探索仍是文章提出的后续方向。
- 引用字段：caveats.0
- 抽查结论：[ ] 通过  [ ] 有问题

## 23. pinterest-omnisage-2025 / core

- 英文问：What is the core idea of OmniSage?
- 英文答：Learn Pin and board embeddings from a graph, content and user sequences with three contrastive tasks.
- 中文问：OmniSage 的核心思路是什么？
- 中文答：通过三个对比任务，从图、内容和用户序列学习 Pin 和 board 的 embedding。
- 引用字段：core_idea
- 抽查结论：[ ] 通过  [ ] 有问题

## 24. ple-tencent-2020 / caveats

- 英文问：What should I keep in mind when reading the results of PLE?
- 英文答：The online table uses single-task models as the reference for every row, including MMOE.
- 中文问：读 PLE 的结果时要注意什么？
- 中文答：线上表格中包括 MMOE 在内的各行都以单任务模型为参照。
- 引用字段：caveats.0
- 抽查结论：[ ] 通过  [ ] 有问题

## 25. linkedin-transx-2026 / serving

- 英文问：What serving latency, QPS, cost or hardware does TransX report?
- 英文答：Serving latency: With KV caching, model P99 ranged from 43 ms to 74 ms across candidate buckets. Serving QPS: not reported. Inference cost: not reported. Hardware: not reported.
- 中文问：TransX 报告了怎样的服务延迟、QPS、成本和硬件？
- 中文答：服务延迟：启用 KV 缓存后，各候选规模分桶的模型 P99 为 43 ms 至 74 ms。 服务 QPS：未报告。 推理成本：未报告。 硬件：未报告。
- 引用字段：deployment.serving_latency, deployment.serving_qps, deployment.inference_cost, deployment.hardware
- 抽查结论：[ ] 通过  [ ] 有问题

## 26. kuaishou-rqreg-2026 / what

- 英文问：What is RQ-Reg, in one sentence?
- 英文答：RQ-Reg turns GMV prediction into coarse-to-fine code generation; a 7-day 10% A/B on Kuaishou ads lifted advertiser value +4.19% and long-tail +4.76%.
- 中文问：如何用一句话介绍 RQ-Reg？
- 中文答：RQ-Reg 把 GMV 预测变成粗到细码生成；快手广告 7 天 10% A/B 广告主价值 +4.19%、长尾 +4.76%。
- 引用字段：tldr
- 抽查结论：[ ] 通过  [ ] 有问题

## 27. meta-lattice-2025 / training

- 英文问：How is Meta Lattice trained?
- 英文答：Training mode: Offline with distillation.
- 中文问：Meta Lattice 是怎么训练的？
- 中文答：训练方式：离线，带蒸馏。
- 引用字段：training.mode
- 抽查结论：[ ] 通过  [ ] 有问题

## 28. deepfm-huawei-2017 / serving

- 英文问：What serving latency, QPS, cost or hardware does DeepFM report?
- 英文答：Serving latency: not reported. Serving QPS: not reported. Inference cost: not reported. Hardware: not reported.
- 中文问：DeepFM 报告了怎样的服务延迟、QPS、成本和硬件？
- 中文答：服务延迟：未报告。 服务 QPS：未报告。 推理成本：未报告。 硬件：未报告。
- 引用字段：deployment.serving_latency, deployment.serving_qps, deployment.inference_cost, deployment.hardware
- 抽查结论：[ ] 通过  [ ] 有问题

## 29. kuaishou-dimerec-2024 / core

- 英文问：What is the core idea of DimeRec?
- 英文答：Guide each denoising step with interests extracted from the interaction history.
- 中文问：DimeRec 的核心思路是什么？
- 中文答：用历史交互中提取的兴趣引导各步去噪。
- 引用字段：core_idea
- 抽查结论：[ ] 通过  [ ] 有问题

## 30. bytedance-fluid-2026 / who

- 英文问：Who built FLUID and where does it run?
- 英文答：FLUID comes from ByteDance, 2026. Deployed in: ByteDance livestreaming ranking, over one billion combined users.
- 中文问：FLUID 是谁做的，用在哪里？
- 中文答：FLUID 来自 字节跳动，2026 年。上线位置：字节跳动直播排序，合计用户超过 10 亿。
- 引用字段：company, year, deployed_in
- 抽查结论：[ ] 通过  [ ] 有问题
