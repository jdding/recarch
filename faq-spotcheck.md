# FAQ 抽查表

共 30 条，随机抽自全部自动生成的问答，种子固定，重跑结果不变。每条都是模板拼接卡片字段，答案里的数字已经机器核对过。
请看三件事：答案是否忠实于卡片，读起来是否自然，有没有把未报告说成已报告。
确认没问题后，把对应 data/faq/<id>.yaml 的 reviewed 改成 true，卡片页才会显示问答。

## 1. ant-reland-2024 / what

- 英文问：What is ReLand, in one sentence?
- 英文答：ReLand asks an LLM to reason about a sample of users, then reuses the resulting explanations for similar requests.
- 中文问：如何用一句话介绍 ReLand？
- 中文答：ReLand 让语言模型为部分用户生成推荐理由，再将这些理由复用于相似请求。
- 引用字段：tldr
- 抽查结论：[ ] 通过  [ ] 有问题

## 2. meta-g2rec-2026 / inputs

- 英文问：What inputs does G2Rec use?
- 英文答：IDs and tokenization: Continuous interest-profile tokens alongside item identity. Input signals: Item co-engagement aggregated from user interactions; Item embeddings and users' ordered interaction histories.
- 中文问：G2Rec 用了哪些输入？
- 中文答：ID 与 token 化：物品 ID 与连续兴趣 token 并用。 输入特征：从用户交互中聚合的物品共交互关系；物品嵌入和按时间排序的用户交互历史。
- 引用字段：id_tokenization.approach, features_signals.0, features_signals.1
- 抽查结论：[ ] 通过  [ ] 有问题

## 3. alibaba-bar-2025 / caveats

- 英文问：What should I keep in mind when reading the results of BAR?
- 英文答：The paper states the online revenue gain is the joint effect of the three components: a month-long per-component traffic split was not affordable in production, so the attribution of individual components rests on offline evidence and the responsiveness metrics. Recall is scored against the exposure of the incumbent system and PairAcc against the authors' own monotonicity prior; the paper notes the online results are what ultimately test them, and the perturbation magnitudes are not verified against logged bid-change distributions.
- 中文问：读 BAR 的结果时要注意什么？
- 中文答：论文说明线上收入提升是三个组件的联合效果：一个月内无法承受按组件拆分流量，组件归因依赖离线证据与响应性指标。 Recall 以现役系统的曝光为参照、PairAcc 以作者自己的单调性先验为参照；论文指出真正检验它们的是线上结果，且扰动幅度未对照日志中的出价变化分布核验。
- 引用字段：caveats.0, caveats.1
- 抽查结论：[ ] 通过  [ ] 有问题

## 4. pinnerformer-2022 / core

- 英文问：What is the core idea of PinnerFormer user representation?
- 英文答：A causal transformer over recent actions produces a user embedding in daily batch.
- 中文问：PinnerFormer user representation 的核心思路是什么？
- 中文答：在近期行为上做因果 transformer，按天批量产出用户 embedding。
- 引用字段：core_idea
- 抽查结论：[ ] 通过  [ ] 有问题

## 5. amazon-p-companion-2020 / what

- 英文问：What is P-Companion, in one sentence?
- 英文答：P-Companion predicts which kinds of products go together before finding a match within each kind.
- 中文问：如何用一句话介绍 P-Companion？
- 中文答：P-Companion 先预测哪些品类能满足同一购买需求，再到每个品类里找互补商品。
- 引用字段：tldr
- 抽查结论：[ ] 通过  [ ] 有问题

## 6. meituan-mt-star-2026 / scale

- 英文问：What scale does MT-STAR report?
- 英文答：Online decoding: Beam width 100 in the hotel retrieval service. Inference benchmark: L40 at 60 QPS, SLM mean 19 ms and P90 33 ms.
- 中文问：MT-STAR 报告了哪些规模信息？
- 中文答：线上解码：酒店召回服务的束宽为 100。 推理测试：L40 在 60 QPS 下运行 SLM，平均 19 ms，P90 为 33 ms。
- 引用字段：scale.0, scale.1
- 抽查结论：[ ] 通过  [ ] 有问题

## 7. alibaba-hisac-2026 / who

- 英文问：Who developed HiSAC and for which task?
- 英文答：Alibaba · Ranking-stage sequence modeling on Taobao homepage "Guess What You Like".
- 中文问：HiSAC 由谁开发，用于什么场景？
- 中文答：开发团队 · 阿里巴巴。淘宝首页「猜你喜欢」的排序阶段序列建模。
- 引用字段：company, deployed_in
- 抽查结论：[ ] 通过  [ ] 有问题

## 8. bytedance-lemur-2025 / who

- 英文问：Who developed LEMUR and for which task?
- 英文答：ByteDance · Douyin Search video ranking, fully deployed.
- 中文问：LEMUR 由谁开发，用于什么场景？
- 中文答：开发团队 · 字节跳动。抖音搜索视频排序，已全量部署。
- 引用字段：company, deployed_in
- 抽查结论：[ ] 通过  [ ] 有问题

## 9. eleme-dte-2026 / results

- 英文问：What is a key reported result for DTE?
- 英文答：Three-week A/B at 20% buckets: CTR +1.8% and RPM +3.0% versus the production baseline, average serving latency +0.3% from 15.4 ms to 15.5 ms.
- 中文问：DTE 报告了哪些主要结果？
- 中文答：20% 桶位的三周 A/B：CTR +1.8%、RPM +3.0%，对比生产基线，平均服务延迟 +0.3%，从 15.4 ms 到 15.5 ms。
- 引用字段：key_result
- 抽查结论：[ ] 通过  [ ] 有问题

## 10. google-ads-ftrl-2013 / who

- 英文问：Who developed Google Ads CTR prediction and for which task?
- 英文答：Google · Google sponsored search ad click prediction.
- 中文问：Google Ads CTR prediction 由谁开发，用于什么场景？
- 中文答：开发团队 · Google。Google 搜索广告点击预估。
- 引用字段：company, deployed_in
- 抽查结论：[ ] 通过  [ ] 有问题

## 11. sim-alibaba-2020 / core

- 英文问：What is the core idea of SIM?
- 英文答：A General Search Unit retrieves relevant behaviors from the lifelong sequence, then an Exact Search Unit attends over them.
- 中文问：SIM 的核心思路是什么？
- 中文答：General Search Unit 从终身序列中检索相关行为，再由 Exact Search Unit 对它们做 attention。
- 引用字段：core_idea
- 抽查结论：[ ] 通过  [ ] 有问题

## 12. taobao-pailitao-mmsearch-2026 / inputs

- 英文问：What inputs does PailitaoMMSearch 2.0 use?
- 英文答：IDs and tokenization: Semantic ID. Input signals: Query image, instruction and product codes.
- 中文问：PailitaoMMSearch 2.0 用了哪些输入？
- 中文答：ID 与 token 化：Semantic ID。 输入特征：查询图片、文字指令与商品码。
- 引用字段：id_tokenization.approach, features_signals.0
- 抽查结论：[ ] 通过  [ ] 有问题

## 13. youtube-recsys-2010 / what

- 英文问：What is YouTube Co-visitation, in one sentence?
- 英文答：YouTube starts from videos a viewer watched, liked or saved and follows links to videos often watched in the same session.
- 中文问：如何用一句话介绍 YouTube Co-visitation？
- 中文答：YouTube 从用户看过、喜欢或收藏的视频出发，沿共看关系寻找同一会话中经常一起观看的视频。
- 引用字段：tldr
- 抽查结论：[ ] 通过  [ ] 有问题

## 14. tencent-higr-2025 / caveats

- 英文问：What should I keep in mind when reading the results of HiGR?
- 英文答：Earlier manuscripts reported 2% of traffic. The proceedings specify 5% of live traffic. The online comparison is against an incumbent multi-stage system that the paper does not describe, so the lift cannot be attributed to the slate decoder alone.
- 中文问：读 HiGR 的结果时要注意什么？
- 中文答：早期稿件写作 2% 流量。出版版明确给出 5% 线上流量。 线上对比的是论文没有描述的线上多阶段系统，所以提升不能只归因于 slate 解码器。
- 引用字段：caveats.0, caveats.1
- 抽查结论：[ ] 通过  [ ] 有问题

## 15. tiktok-ttgl-2025 / what

- 英文问：What is TTGL, in one sentence?
- 英文答：TTGL exposes the same graph representations to several TikTok services while letting each service choose its own retrieval path.
- 中文问：如何用一句话介绍 TTGL？
- 中文答：TTGL 把图表示共享给多个 TikTok 业务，各业务分别选择适合的召回路径。
- 引用字段：tldr
- 抽查结论：[ ] 通过  [ ] 有问题

## 16. doordash-homepage-2022 / training

- 英文问：How is DoorDash homepage ranking trained?
- 英文答：Training mode: Daily refresh of data driving UR and uncertainty. Objectives: Conversion probability.
- 中文问：DoorDash homepage ranking 是怎么训练的？
- 中文答：训练方式：每天刷新驱动 UR 和不确定性的数据。 训练目标：转化概率。
- 引用字段：training.mode, training.objectives
- 抽查结论：[ ] 通过  [ ] 有问题

## 17. kuaishou-oneloc-2025 / online

- 英文问：What live evidence, control, duration and traffic split are reported for OneLoc?
- 英文答：Online numbers. Control: The production-level multi-stage pipeline with multi-channel retrieval, coarse and fine ranking and link-specific refinements. Duration: One week. Traffic: 10% of traffic in the treatment group, control on the production pipeline.
- 中文问：OneLoc 有哪些线上证据？对照、时长和分流如何？
- 中文答：有线上数据。对照：生产级多阶段管线：多路召回、粗排精排和链路级重排。实验时长：一周。分流：实验组 10% 流量，对照组用生产管线。
- 引用字段：deployment.online_evidence, deployment.baseline, deployment.ab_duration, deployment.ab_traffic
- 抽查结论：[ ] 通过  [ ] 有问题

## 18. taobao-pi2i-2026 / core

- 英文问：What is the core idea of PI2I?
- 英文答：Keep the item index broad until user-specific evidence is available.
- 中文问：PI2I 的核心思路是什么？
- 中文答：等拿到个性化信号后再缩小相似物品候选池。
- 引用字段：core_idea
- 抽查结论：[ ] 通过  [ ] 有问题

## 19. kuaishou-twin / who

- 英文问：Who developed TWIN and for which task?
- 英文答：Kuaishou · Kuaishou Featured-Video, Discovery and Slide tabs.
- 中文问：TWIN 由谁开发，用于什么场景？
- 中文答：开发团队 · 快手。快手精选、发现和滑动页。
- 引用字段：company, deployed_in
- 抽查结论：[ ] 通过  [ ] 有问题

## 20. kuaishou-onemall-2026 / training

- 英文问：How is OneMall trained?
- 英文答：Training mode: Next-token-prediction pre-training followed by RL post-training, in streaming training aligned to the LLM pre-train and post-train recipe; the online ranking model serves as the reward model. Objectives: Autoregressive next-item Semantic ID generation as the main objective; Two-tower style in-batch contrastive task as the auxiliary objective, on the final Semantic ID state against the item embedding, reaching over 98% accuracy@1; DPO and GRPO policy optimization against the fused ranking reward, with loss weight NTP plus 0.5 times RL.
- 中文问：OneMall 是怎么训练的？
- 中文答：训练方式：先下一 token 预测预训练、再 RL 后训练，流式训练，整体对齐 LLM 预训练加后训练范式；线上排序模型充当奖励模型。 训练目标：自回归下一物品语义 ID 生成为主目标；双塔式批内对比任务作辅助目标，用最终语义 ID 状态对物品向量，accuracy@1 超 98%；以融合排序奖励为信号做 DPO 与 GRPO 策略优化，损失权重为 NTP 加 0.5 倍 RL。
- 引用字段：training.mode, training.objectives
- 抽查结论：[ ] 通过  [ ] 有问题

## 21. pinsage-2018 / what

- 英文问：What is PinSage graph convolutional network, in one sentence?
- 英文答：Random-walk based graph convolutional network that builds pin embeddings from the pin-board graph plus visual and text features; A/B repin rate up 10-30%.
- 中文问：PinSage graph convolutional network 一句话是什么？
- 中文答：基于随机游走的图卷积网络，用 pin-board 图加视觉和文本特征构建 pin embedding；A/B 中 repin 率提升 10-30%。
- 引用字段：tldr
- 抽查结论：[ ] 通过  [ ] 有问题

## 22. kuaishou-nar4rec-2024 / who

- 英文问：Who developed NAR4Rec and for which task?
- 英文答：Kuaishou · Kuaishou short-video recommendation, fully deployed per the authors.
- 中文问：NAR4Rec 由谁开发，用于什么场景？
- 中文答：开发团队 · 快手。作者报告已在快手短视频推荐全量部署。
- 引用字段：company, deployed_in
- 抽查结论：[ ] 通过  [ ] 有问题

## 23. amap-intsr-2025 / core

- 英文问：What is the core idea of IntSR?
- 英文答：One autoregressive model serves search and recommendation by conditioning on query placeholders, with temporal candidate alignment fixing the time-varying vocabulary.
- 中文问：IntSR 的核心思路是什么？
- 中文答：一个自回归模型靠查询占位符同时服务搜索与推荐，用时间对齐候选采样解决语料随时间变化的问题。
- 引用字段：core_idea
- 抽查结论：[ ] 通过  [ ] 有问题

## 24. xiaohongshu-notellm-2024 / caveats

- 英文问：What should I keep in mind when reading the results of NoteLLM?
- 英文答：The click metric is a count in the first 1000 impressions. The study does not give an overall CTR lift or specify a full rollout.
- 中文问：读 NoteLLM 的结果时要注意什么？
- 中文答：点击指标统计前 1000 次曝光内的点击数。没有报告整体 CTR 增幅，也未披露全量上线范围。
- 引用字段：caveats.0
- 抽查结论：[ ] 通过  [ ] 有问题

## 25. meituan-mtgenrec-2025 / core

- 英文问：What is the core idea of MTGenRec?
- 英文答：Give generative recommenders a training system with dynamic hash embedding tables, deduplicated lookups and sequence balancing, so full-length sequences train at over 100 GPUs.
- 中文问：MTGenRec 的核心思路是什么？
- 中文答：为生成式推荐器配上带动态哈希嵌入表、去重查找和序列均衡的训练系统，让全长序列在 100 多张 GPU 上训练。
- 引用字段：core_idea
- 抽查结论：[ ] 通过  [ ] 有问题

## 26. meta-lattice-2025 / caveats

- 英文问：What should I keep in mind when reading the results of Meta Lattice?
- 英文答：The production measures cover the combined redesign. The paper leaves the mix of revenue-driving metrics unspecified. Ads quality is the paper's measure of user satisfaction. It reports the conversion gain as up to 6%.
- 中文问：读 Meta Lattice 的结果时要注意什么？
- 中文答：生产指标对应整套改造。论文未披露驱动收入的指标由哪些具体项组成。 论文用广告质量衡量用户满意度。转化改善为最高 6%。
- 引用字段：caveats.0, caveats.1
- 抽查结论：[ ] 通过  [ ] 有问题

## 27. taobao-tsgr-2026 / serving

- 英文问：What serving latency, QPS, cost or hardware does TSGR report?
- 英文答：Serving latency: The v2 report specifies a 65 ms latency budget. Serving QPS: not reported. Inference cost: not reported. Hardware: NVIDIA H20 for serving.
- 中文问：TSGR 报告了怎样的服务延迟、QPS、成本和硬件？
- 中文答：服务延迟：v2 报告给出的时延预算为 65 ms。 服务 QPS：未报告。 推理成本：未报告。 硬件：线上使用 NVIDIA H20。
- 引用字段：deployment.serving_latency, deployment.serving_qps, deployment.inference_cost, deployment.hardware
- 抽查结论：[ ] 通过  [ ] 有问题

## 28. taobao-pailitao-mmsearch-2026 / what

- 英文问：What is PailitaoMMSearch 2.0, in one sentence?
- 英文答：PailitaoMMSearch generates product codes directly from a photo and an instruction so a shopper can specify what should change or match.
- 中文问：如何用一句话介绍 PailitaoMMSearch 2.0？
- 中文答：拍立淘从图片和文字要求直接生成商品码，让用户说明想找相似款、修改部分属性还是搭配商品。
- 引用字段：tldr
- 抽查结论：[ ] 通过  [ ] 有问题

## 29. airbnb-maps-ranking-2024 / code

- 英文问：Is there code for Learning to Rank for Maps?
- 英文答：Code status: No code found.
- 中文问：Learning to Rank for Maps 有代码吗？
- 中文答：代码状态：未发现公开代码。
- 引用字段：code.status
- 抽查结论：[ ] 通过  [ ] 有问题

## 30. alibaba-sdm-2019 / serving

- 英文问：What serving latency, QPS, cost or hardware does SDM report?
- 英文答：Serving latency: About 15 ms to retrieve the top 300 items. Serving QPS: not reported. Inference cost: not reported. Hardware: not reported.
- 中文问：SDM 报告了怎样的服务延迟、QPS、成本和硬件？
- 中文答：服务延迟：召回前 300 个商品约需 15 ms。 服务 QPS：未报告。 推理成本：未报告。 硬件：未报告。
- 引用字段：deployment.serving_latency, deployment.serving_qps, deployment.inference_cost, deployment.hardware
- 抽查结论：[ ] 通过  [ ] 有问题
