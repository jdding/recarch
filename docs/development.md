# RecArch 开发与维护说明

本文档面向维护者，说明数据模型、构建校验、双语规则、测试、日常维护和部署。卡片字段的完整定义以 [`schema/schema.md`](../schema/schema.md) 为准，收录与排期规则以 [`admission.md`](admission.md) 为准。

## 1. 架构

RecArch 是纯静态站点。`build.py` 读取 `data/` 下的 YAML，校验后生成 `dist/`，包括中英文两套页面、`sitemap.xml`、`feed.xml` 和 `robots.txt`。本地使用与 Pages CI 一致的 Python 3.12。

```bash
pip install -r requirements.txt
SITE_URL=https://jdding.github.io/recarch python3 build.py
cd dist && python3 -m http.server 8080
```

`SITE_URL` 决定 canonical 链接和 sitemap 中的域名，本地预览可以不设。

## 2. 数据模型

### 2.1 卡片与状态

- 每个系统一个文件：`data/systems/<id>.yaml`。
- `status` 取 `active`、`superseded` 或 `retired`。只有 `active` 卡片会发布；其余两类不生成页面、不进归档、不产生动态，也不留重定向，文件保留在仓库中供准入审计使用。
- 一个系统只有一张卡。多版本系统用 `version` / `versions` 字段合并，展示最新版本，旧版本只在版本历史中列出名称和论文链接。合并后的引用数按各版本求和，任一版本有官方代码即视为有代码。
- 作者撤稿的论文移到 `data/withdrawn/`。

### 2.2 发布前提：全文

- 卡片必须基于来源全文，有正式发表版本时以正式版为 `primary_source`。
- 只读过摘要或检索片段的条目放在 `data/drafts/`，带 `needs_fulltext: true` 和 `fulltext_note`，不参与构建。
- 所有数字都必须能在全文中找到；没有报告的字段写「未报告」，不估算。
- 仓库中不存放任何论文 PDF 或原文文件，`.gitignore` 已排除 `*.pdf` 和 `zotero/`。

### 2.3 年份与范式

- `year` 是首次公开披露的年份。
- `era` 是主导范式，取 `classic`、`deep` 或 `generative`，显式填写并由构建校验，不按年份推断。
- 首页的范式和阶段筛选由 `data/taxonomy.yaml` 映射。每个范式标签恰好属于一个大类，每个流水线阶段恰好属于一个阶段组；未映射、重复映射或未知的标签都会让构建失败。

### 2.4 部署信息

部署字段统一为：上线场景、流量和 A/B 时长、对照基线、线上指标涨幅、训练算力、推理延迟和成本。`online_evidence` 标明线上证据的强弱，从有具体数字的 A/B 结果到没有线上声明，共四档。

### 2.5 代码

每张卡都有 `code` 字段，状态分为官方完整代码、官方部分代码、仅第三方实现和未找到。「未找到」只记录检索结果，不代表确实没有代码。

### 2.6 引用数

`scripts/citations.py` 生成 `data/citations.json`，该文件提交到仓库。

- 查找顺序：先用 DOI 查 Semantic Scholar，再用 arXiv id，最后用标题检索（标题相似度至少 0.92，年份相差不超过 1 才采纳）；OpenAlex 作为兜底。
- 不抓取 Google Scholar。
- 同一论文在 Semantic Scholar 被拆成会议版和 arXiv 版时，两者计数相加，并在条目中注明。
- 只有博客或代码、没有论文的卡片不显示引用数，页面上不会出现「0」。
- 查询失败时保留上一次的值。使用 `--only` 时，批量查询也只包含所选卡的论文。
- 核对 DOI、arXiv 标识、题名与作者。Semantic Scholar 能匹配时采用该库的数字，明确返回的零值有效。只有缺少匹配或数字时才查 OpenAlex，不跨库相加。两个库都缺记录时，已有值保留原查询日期，新卡留空。

### 2.7 架构图

`data/diagrams/<id>.yaml` 是我们自己重绘的简化架构图，由 `build.py` 渲染成内联 SVG。图注中的链接必须是该卡片 `sources` 中的某个 URL，否则构建失败。

### 2.8 专题页

`data/topics/<slug>.yaml` 定义专题对比页。页面上的统计、年份、范式分布和公司标识全部从卡片数据计算，专题页不会出现卡片里没有的数字。公司标识只用字母，不使用第三方 logo。

## 3. 双语

- 中文是默认语言，位于站点根目录；英文位于 `/en/`，每个页面都有语言切换。
- 翻译放在 `data/i18n/`：新卡片需要 `data/i18n/zh/systems/<id>.txt`，新专题需要 `data/i18n/zh/topics/<slug>.yaml`，新一期周报需要 `*_zh` 字段。缺少必需的中文字段时构建失败。
- 系统名和技术术语保留英文，正文和表头翻译。缩写按原文保留，例如 `20B`、`2-D`。
- 中文用「万」「亿」表示数量级，构建会按数值逐一核对中英文是否一致。

## 4. 更新信号与订阅

- 每张卡显示收录日期、最近核实日期和更新历史，字段见 schema 的 "Update signals" 一节。
- 首页轮播显示最近新增和更新的卡片，数量和时间窗口在 `data/site.yaml` 中配置。
- `/changelog/` 按日期列出全部事件，`/feed.xml` 是 Atom 订阅源。
- 周报归档由 `data/newsletter/*.yaml` 生成，模板是 `templates/newsletter_issue.example.yaml`。
- 页眉右上角的「邮件订阅」链接到 `data/site.yaml` 指定的 Beehiiv 订阅页。测试时打开页面即可，无需提交邮箱。

## 5. 校验与测试

`build.py` 本身会做数据校验，以下情况会直接失败：字段缺失或不合法、标签未映射、中文缺失、架构图链接不在来源中。

括号风格检查只告警不失败：卡片名称中不要出现括号；公司、年份和会议放在各自字段里，不写进名称。

测试与 CI 使用 Python 3.12 和 Node 24：

```bash
export SITE_URL=https://jdding.github.io/recarch
python3 build.py
npm install --no-save --prefix /tmp/jt jsdom
python3 tests/carousel_fixture.py /tmp/car-fixtures
python3 tests/faq_validator_test.py
for t in tests/*.test.js; do NODE_PATH=/tmp/jt/node_modules node "$t" || exit 1; done
```

补充卡片问答时，在 `data/faq/<id>.yaml` 用独立的 `key`、中英文问答和公开字段路径记录。运行 `python3 scripts/gen_faq.py` 同步评测，核对正文与证据后再设为 `reviewed: true`。卡片网页、Markdown 和 JSON 使用同一份问答。

## 6. 日常维护

每周一：

1. `python3 scripts/citations.py` 刷新引用数，支持 `--only id1,id2` 和 `--dry`。
2. `python3 scripts/admission_audit.py` 生成准入报告。边缘卡片的变化只报告，不自动退场。
3. `python3 scripts/refresh.py` 从固定的 feed 和 arXiv 拉取候选，追加到 `review_queue.jsonl`。它只生成待审队列，不会自动发布。

按下方工作路线接续上次检查和候选状态。每周复审 10 张活跃卡，逐张记录保留、升级或待补证据。发现会影响公开结论的明确错误，立即核实并准备双语修正。复审同时核对正式版本与可用链接、线上对照与流量、指标和延迟口径、双语关键字段。原文未披露的字段填未报告。

新增或修改卡片：

1. 读全文，按 schema 写 YAML 和中文翻译，每个数字记下出处页码或表号。
2. 实质升级已有卡片时，在 `updates` 中加一条记录，并更新 `last_verified`。批量字段归位与来源链接维护可在本页集中记录，保留原有证据日期。
3. 每次升级卡片，用卡片 ID、系统名和论文标识检索 `data/topics/` 与 `data/i18n/zh/topics/`，逐一复核相关专题的正文、决策建议、系统简介、对比段落和延伸阅读。出版版与预印本有差异时，核对版本、实验对照、分流、指标范围和成本，连同卡片及 FAQ 同步修订中英文内容。
4. 跑准入审计、构建和全部测试。读回相关专题的双语页面，核对自动生成的对比表与手写结论、卡片链接是否一致。在本轮复审结果中列出已更新、核对后无需改动的专题，或注明无关联专题。
5. 维护者授权后，再按发布流程提交或提 PR，列出关键数字的出处。

轮播、更新日志、订阅源和 sitemap 都会随构建自动更新。

## 7. 部署

推送到 `main` 会触发 `.github/workflows/pages.yml`：用 `SITE_URL=https://jdding.github.io/recarch` 构建，运行测试，然后把 `dist/` 部署到 GitHub Pages。合并后请确认中英文页面都返回 200。

## 8. 安全

抓取脚本只访问写死的 https 主机，跳转后会再次校验；远程 XML 拒绝带实体声明的文档；构建只向 `dist/` 写文件。2026 年 11 月的评审记录见 [`security-review-2026-11.md`](security-review-2026-11.md)。

## 9. 2027 年一季度路线图

2026-12-27 发布版有 143 张活跃卡，12 月 28 日计划合并发布的版本有 199 张。复审以季度初的活跃清单为分母，新增另记，遇到已知错误随时打断排队。每次记录卡 ID、依据与结果，保留、升级、合并、退役建议和待补证据分开统计。复审过同一张两次只计一次覆盖。

| 周期 | 内容交付 | 产品与验收 | 依赖及顺延 |
|---|---|---|---|
| 1 月 4、11、18、25 日 | 40 张。先查作者稿与出版版有差异风险、对照不明和低频复核卡。逐周复查新增候选。 | 每周核对双语 HTML、Markdown、JSON 与 FAQ。以重排耗时和通道归因为固定问例。 | 无正式全文保留作者稿状态，列出缺的表或页。未确认问答留在本地预览。 |
| 2 月 1、8、15、22 日 | 再查 40 张，累计 80 张。优先查召回、预排序和重排交界，核对合并谱系。 | 检查专题、对比链接和 Skill 引用同一组基线，明确整批、单请求及增量。 | 无相同实验条件不排快慢。重复系统改原卡，只有组件测量的先作延伸阅读。 |
| 3 月 1、8、15、22、29 日 | 每周复核 10 张，共 50 张。复核观察期、代码与引用例外。 | 核对 130 次复审的去重覆盖与未覆盖清单，汇总待核版次、问答及实验缺项。复跑准入、双语构建与回归测试。 | 缺版本或引文记录单列补查。发现紧急纠错导致未覆盖，列明卡名续排，不按数量删卡。 |

如果按 199 张开季，每周复审 10 张，13 周最多覆盖 130 张。优先复审原有 130 张，另列 12 月 27 日和 28 日新增或恢复的 69 张，按版本变化提前插队，未覆盖项带入下季。12 月的复核不计入明年覆盖数。

### 12 月 28 日发布计划

两批和草稿复核结果一起发布，共新增 55 张，恢复 NoteLLM 1 张。第一批新增 39 张，UBR 的会议和期刊版、AliBoost 的两代分别并在同一系统内。OneRec 沿用 V2 作为主版本，另列巴西试验的固定排序条件和设备分组。RoleGen 的订单变化在摘要和表 4 不一致，主结果仅用日活买家和 CTCVR。

第二批新增 10 张候选和 TWIN、IURO 两张合并卡。Trinity 与 MERGE 共用一张，NoteLLM 以 NoteLLM-2 恢复原网址。PinRec 展示 UniPinRec，RankGraph 补回初代。OxygenREC 按 2025 年 12 月初代公开时间计算观察期。[SIGIR 版](https://doi.org/10.1145/3805712.3808404)共 5 页，[V2](https://arxiv.org/abs/2607.24255) 暂未核实长文或官方完整实现。12 月 27 日复查，Semantic Scholar [初代](https://www.semanticscholar.org/paper/e79c96f5df230c565569d45a3c45a44073556295) 21 次、[V2](https://www.semanticscholar.org/paper/3c0b0395d83e560d2d3aef94f7876571bff7a889) 1 次，OpenAlex [初代](https://openalex.org/W7167914185) 25 次、[V2](https://openalex.org/W7171503236) 1 次。两库各自合计均未达 50 次，保留双语草稿。

草稿转入 4 张。Facebook 广告点击预测以日志回放为准，YouTube 早期共看推荐分开写页面对比和首页点击占比，两者按经典论文例外收录。YouTube 多任务排序列出表 1 的共同参照和等计算量对照。G2Rec 按第 4 节和第 5.3 节区分离线图聚类、线上 A/B 和未披露条件，Semantic ID 专题补充连续兴趣向量的边界。

199 张中，130 张核实了所展示版本的出版全文，30 张待核，39 张未另列出版版。准入检查 163 张直接达标、36 张依规则豁免。对照 8 个专题复核实验条件。每种语言公开 1,766 组问答，保留原有评测编号和 3 组隐藏设置。

193 张有可追溯的被引记录，其中 131 张采用 Semantic Scholar，62 张采用 OpenAlex。本轮补齐原有 48 张和转正 4 张。剩余 6 张依据工程资料或没有对应主论文，Netflix 的相关工作不计入系统被引。

12 月 27 日用 Semantic Scholar 和 OpenAlex 交叉核对 8 张。OneTrans 初代的会议版和预印本在 Semantic Scholar 指向同一条记录，只计一次。按初代、V2、GSR 的顺序，Semantic Scholar 为 125、3、0 次，合计 128 次。OpenAlex 为 113、6、0 次。站点沿用 Semantic Scholar 口径。ICEGR、EvoRec、MT-STAR、Shopify SID-LLM、CURE、淘宝 MARS 和 RedMall 在两库均明确返回 0 次。该值只表示查询日的索引记录。

另复核 44 张卡的 51 篇论文，全部采用 Semantic Scholar。87 个 DOI 和 arXiv 标识对应 54 条独立记录。GloRank、Spotify GLIDE 和淘宝 GPL 在出版时更改了题名，逐篇确认了两版的对应关系。两版被分开索引时，合计可能重复计算同时引用两版的文章。其余 48 篇各计一条。切换来源后，17 张数值上调、19 张下调、8 张不变，不能据此推断引用量的时间趋势。

### 12 月 27 日三批更新

| 批次 | 新增 | 同步复核 |
|---|---|---|
| 一 | Weight Coding、OmniPreRank、GR4AD-X、LazUnirec | GR4AD 并入同一张卡。OneSearch 保留原链接，主版本改为 V2，初代与级联的实验单列。 |
| 二 | TS-GEAR、SGeture、BAGEL、MoEFormer | 后三篇已对照 CIKM 出版全文。区分地理前缀与字节 GEAR、各端重排对照和各域转化。 |
| 三 | Moira、ReuseGR、S2T-PO、TriGen、RecGPT | TriGen 从草稿转正。服务端 RecGPT 合并初代、V2、V3，初代对照 TOIS 第 177 篇。手机端保留独立谱系。 |

本轮复审 10 张原卡，另查 RecGPT-Mobile 的边界。HAP 复查第 4.6 节和表 5，CURE 复查表 4 和附录 I，OneSearch 复查初代表 8 和新版表 9。三张仍缺出版全文。HAP 稿内 DOI 未解析，继续按 WWW 的 ind0208 跟踪。另两张已有 NeurIPS 条目，取得会议全文后再改版次标记。

其余七张的依据与处理如下。

- SnapLGR 表 6 至 8 分开记录训练和推理吞吐与线上时长。抖音 GEAR 表 1 固定其他模块。TGR 第 4.2、4.3 节分别记录 BARGE 实验组和 HiGR 单场景的流量。OneRec 保留指定的 V2 为主版本，按表 8 注明实验组和推理配置。
- DeepFM 按 IJCAI 第 1729 页表 2 更正匿名日志的归属及两组离线结果。DLRM 补图 5 与 DCN 的比较。Uber 表 1 的命中率属于离线召回，词袋替代的是用户标识。

全部 8 个专题复核并同步双语内容。143 张卡中，106 张核实所展示版本的出版全文，3 张待核，34 张未另列出版版。按当前引文记录，114 张直接达标，29 张按规则豁免。新增 126 组双语问答，修订 37 组。原有 1,128 个评测编号保留，合计 1,254 组，其中 3 组沿用隐藏设置。多版本卡的 JSON 和 Markdown 同步提供谱系，引用更新识别 arXiv 的摘要页、全文页及 PDF。

**下一轮 10 张**。Wide & Deep 核短文例外，HISAC、TLOW 核 CIKM 版，GPR、PinFM、Playback GRF、Airbnb Maps Ranking、Meta Lattice、快手端侧视频、PinnerFormer 核分流、基线与延迟。先检查 HAP、CURE 和 OneSearch-V2 是否出现正式全文。继续按[准入规则](admission.md)复查候选。

### 12 月 26 日新增与后续核验

| 顺序 | 独立价值与证据 | 下一步 |
|---|---|---|
| 1 · [MT-STAR](https://arxiv.org/pdf/2611.36946) | §5.1–5.2、图 4、表 6–7。美团酒店中生成主召回与补充通道合流后直达精排。与 DPGR 生成意图再做近邻检索不同。作者报告全量部署，订单量 +1.74%、UV_CTCVR +0.26%。 | 已按观察期建卡。对照配置、分流未披露。L40 上 SLM 在 60 QPS 下平均 19 ms、P90 为 33 ms 属引擎测试。 |
| 2 · [CURE](https://arxiv.org/pdf/2612.04785) | 表 4、附录 I。电信交叉销售试点同时输出单条推荐及理由，按用户稳定哈希分四组。CTR 从机器学习基线 9.04% 到 14.07%，增加 5.03 个百分点。 | 已按生产试点建卡。核对正式长文和试点后服务状态，不能写作持续全量。 |
| 3 · [RedMall](https://arxiv.org/pdf/2611.08519) | §4.3、表 2。小红书电商推荐实验两组各 10%，持续 7 天，GMV +1.08%、日活买家 +0.95%。广告实验另有限时物品约束。 | 按观察期建卡，记录语义码内选品和生产集群规模，常态覆盖比例未报告。对照模型未具名，广告成本不能写成机器推理成本。 |
| 补充 | [RecoGEM](https://arxiv.org/pdf/2611.12296) 优先作为服务架构阅读。[GR4AD-X](https://arxiv.org/pdf/2610.38378) 已于次日与初代合并。 [PailitaoMMSearch 2.0](https://arxiv.org/pdf/2610.36958) 先查前作与联动模块。 | 性能回放与业务 A/B 分开，分阶段累计收益不可当作一次单改动的效果。 |

本轮复核 74 张卡的 617 组双语 FAQ，三张新卡另增 27 组。`profile: experiment` 让生成器按线上证据类型列出对照、时长和分流，纯离线结果单独说明。保留评测编号。经确认后，130 张卡共展示 1,084 组双语问答，3 组沿用原有隐藏设置。

原有 47 份待核出版全文中，已核对 [PinnerFormer 表 8](https://www-cs.stanford.edu/people/jure/pubs/pinnerformer-kdd22.pdf) 和 [Related Pins 第 5 节](https://archives.iw3c2.org/www2017/proceedings/companion/p583.pdf)。前者区分首页特征替换与广告特征追加，后者区分首次学习排序和后续语言适配。另有 45 份待核，加上新卡 CURE 共 46 份。仅匹配 DOI 或录用记录不足以确认出版全文。

对比页的 `data/systems.json` 和 AI 的 `cards.json` 保留公开来源、测量说明和复核日期，均排除全文核对记录。核对出版全文与核对线上指标是两个不同的状态。

### 12 月 26 日复核记录

- 10 张重点卡与双语问答逐项核对。NAR4Rec §5.3.1 与表 4–5、CQ-SID §4.5、GloRank §4.10，分别区分整批耗时、多路归因、实验组流量。MMQ §5 的日期与天数有出入。MUSE 表 6 同时改变模型和历史长度。Mine-Then-Train §6.3 未定义对照配置。RQReg 表 7 区分整体和长尾。Andromeda 核工程文章中的特征提取与模型吞吐。COSMO §4.3.2 核多轮合计流量。Related Pins §5 核候选生成与 Memboost。
- 另查 Explore、Meta GEM、Netflix、X、TIGER、Google FTRL 和 Twitter WTF 的部署依据。EdgeRec 和 Pixie 按出版页码核实，HISAC 与 TLOW 清理读者页的内部操作提示。新增工业预排序与生成式重排专题。
- 三张新卡与 74 张已有卡片的问答一同发布。原有 53 张卡的已审问答不变。10 张重点卡的 90 组双语问答已计入全库总数。
- 双语构建各含 130 张卡和 8 个专题。按当前引文缓存，108 张达标，22 张豁免通过。59 张核实出版全文，46 张待核出版全文，25 张未另列出版版本。

## 10. 2026 年底工作记录，历史排期已结束

以 2026-11-25 检查的本地 `main` 起点 `01810fb` 为基线。构建输入有 106 张活跃卡，另有 7 退役、6 并入、6 全文待补草稿和 1 撤稿记录。三个双语专题分别覆盖生成式召回 19 张、长用户序列 12 张、Semantic ID 与物品分词 16 张。预排序与重排分别只有 3 和 9 张，45 张报告了某种线上延迟信息，29 张报告 A/B 流量。延迟字段的测量边界还需逐卡检查。

本地工具包括卡量统计、准入审计、候选抓取、引文刷新和 FAQ 生成。静态 AI 入口、只读 MCP Worker 源码及 Pages 构建工作流均已在仓库中。引文缓存的最近一批日期是 2026-11-03。未找到旧候选队列，既往排期和远程维护任务运行状态待确认。

准入脚本在基线报告 90 张达标、12 张豁免、4 张边缘。边缘卡为 `etsy-unified-embedding-retrieval-2023`、`kuaishou-kuaiformer-2024`、`twitter-x-for-you-2023`、`x-phoenix-for-you-2026`。

Compare 已展示对照、A/B 流量和时长、延迟、吞吐、成本与硬件。专题表展示最多两项线上指标及基线，并附延迟和硬件。HAP、FORGE 和 SORT 的测量范围已在全库复审中核对。

| 周次 | 内容维护交付 | 产品设计交付 | 验收、依赖与延期条件 |
|---|---|---|---|
| 11-23 至 11-29 | 两批新增和升级已发布。原定复审提前展开，完成全库扫描、两张退场、For You 谱系合并及 HIT 补卡。 | 修正 Compare 的推理成本口径，更新长序列专题的关联卡片。 | 新卡以可定位的原文、线上证据、谱系去重与双语构建验收。 |
| 11-30 至 12-06 | 按文末队列复查 10 张。优先补出版全文，并对照正文及图表。 | 检查下列卡片的对照、流量和延迟单位是否能在对比页逐项读懂。 | 更改需有一手证据。版本或数值待核时，保留具体缺项。 |
| 12-07 至 12-13 | 复审下一批 10 张卡，优先检查只读过作者版本的卡。 | 基于已有卡片判断是否具备撰写预排序与重排部署专题的条件。 | 至少三张活跃卡能支持同一个工程问题才起草专题，待证字段保留在对比记录。 |
| 12-14 至 12-20 | 复审 10 张卡，优先检查观察期和 A/B 对照缺项。 | 验收已形成的对比改进或专题的双语链接、移动端阅读和键盘操作。 | 每项升级附原始出处和本地测试。暂缺全文时记录原因和复查条件。 |
| 12-21 至 12-27 | 复审 10 张卡，优先检查线上延迟、吞吐和硬件的测量范围。 | 在现有 Compare 中复核已修正字段的展示。 | 区分离线批测、线上模型推理与端到端请求。 |
| 12-28 至 12-31 | 复审 10 张卡，优先检查版本、来源链接和双语一致性，汇总跨年待办。 | 汇总已验收的产品改动和待决问题。 | 年底记录复审覆盖、可核实的升级和依赖。 |

### 本周计划 · 11-23 至 11-29

2026-11-25 本地完成新增 4/4、升级 1/1。加入本周卡片后，深度系统有 50 张，生成式系统 52 张，古典系统 8 张。

| 名额 | 系统 | 交付和验收 |
|---|---|---|
| 新增 1 · 已验收 | 今日头条 HAP | 依据 WWW 2026 工业赛道论文的作者全文建双语卡。正式版核对待补。 [作者全文 §4.6](https://arxiv.org/html/2603.03770v1#S4.SS6) |
| 新增 2 · 已验收 | Google Discover SDF | 记录两个排序前过滤器，分别标注四周 A/B 抽样、两个月联合保留组和两年投诉监测。 [作者全文 §4.2–4.3](https://arxiv.org/html/2608.15780v1) · [CIKM 程序](https://cikm2026.diag.uniroma1.it/cikm-program/CIKM2026_program.html) |
| 新增 3 · 已验收 | 美团 SIF | 写入历史交互的样本级 token 和 SIF-Mixer。线上结果标出 5% 保留流量、7 天、HyFormer 生产对照及分人群结果。 [作者全文 §4.5](https://arxiv.org/html/2604.15650v3#S4.SS5) · [RecSys 程序](https://recsys.acm.org/recsys26/session-5/) |
| 新增 4 · 已验收 | ByteDance OneTrans | 初代、V2 和 GSR 合成一张谱系卡，主体呈现 GSR。记录一周生产 A/B 和重排、混排延迟口径。初代正式会议长文已记入版本，准入审计按整个谱系核查。 [初代](https://arxiv.org/abs/2510.26104) · [V2](https://arxiv.org/abs/2609.28589) · [GSR 全文 §6.7](https://arxiv.org/html/2611.04720v1#S6.SS7) |
| 升级 1 · 已验收 | YouTube DNN 2016 | 用 Google 托管的会议 PDF 核对出处，区分近期上传视频的线上定性结果、次日保留集的离线结果与训练规模。 [会议论文 PDF](https://static.googleusercontent.com/media/research.google.com/zh-CN//pubs/archive/45530.pdf) |

首批内容已随 `abefb5e` 发布。HAP、SDF 和 SIF 的正式版本待复审。

### 补充候选 · 2026-11-25

卡片证据使用公开原文与官方程序表。先在活跃、并入、退役、草稿、撤稿和引文缓存中查 DOI 与 arXiv ID，再核公司、服务环节及论文本身对系统谱系的描述。

| 状态 | 候选 | 证据及下一步 |
|---|---|---|
| 已发布 | 快手 NAR4Rec | KDD 2024 长文。并行计算输出位置分布，与 GloRank 的逐步生成形成工程对照。生产测试以 Edge-rerank 为对照，实验组占 20%，作者报告全量上线。 [作者全文 §5.3](https://arxiv.org/html/2402.06871v6#S5.SS3) |
| 本轮纳入 | 腾讯 HIT | CIKM 2025 Applied Research 长文，补可缓存双塔的广告预排序。五天 A/B 对照 MVKE，共用下游，比较收入规模与投放回报。 [作者全文 §5.5](https://arxiv.org/html/2505.19849v2#S5.SS5) · [CIKM 录用程序](https://www.cikm2025.org/program/accepted-papers) |
| 候选 | 淘宝 ICE/JBM | 首页重排评估器，固定生成器，报告 14 天生产 A/B 和全量部署。重排已有 10 张，本轮新增名额用于广告预排序。下轮从已有淘宝重排卡的产品入口和替代关系判断独立收录价值。 [ICE 作者全文](https://arxiv.org/html/2611.07591v1) |
| 已发布 | Amazon COSMO | 基于 SIGMOD 工业赛道正式全文，记录缓存式知识服务。线上证据限于受试美国流量中的搜索导航功能。 [Amazon 官方全文](https://assets.amazon.science/19/5d/bde30d0d4019be6421e79e50cda9/cosmo-paper.pdf) |
| 已补正式记录和版本历史 | GloRank、淘宝 SORT-Gen | GloRank 原卡补正式标题、DOI 及作者团队对快手部署的确认。SORT-Gen 并入 NextGen 原卡版本历史。NextGen 全文确认它是同一团队已部署的秒杀对照，SORT-Gen 原论文实验在百亿补贴。 [GloRank 会议程序](https://cikm2026.diag.uniroma1.it/cikm-program/CIKM2026_program.html) · [SORT-Gen 正式记录](https://doi.org/10.1145/3726302.3731935) |
| 等合格长版或适用豁免 | 淘宝 TARQ | 量化近似目标注意力，补预排序的效率取舍。论文报告淘宝生产 A/B 和全量部署，已查到的作者版共 5 页，暂缓独立收录。 [作者全文](https://arxiv.org/pdf/2509.16931v3) |
| 有全文和工业部署证据 | ConAlign | 快手短视频排序有论文全文和生产 A/B。深度卡名额有限，留在候选队列。 [作者全文 §4.4](https://arxiv.org/html/2607.24092v1#S4.SS4) |
| 待补上线读数 | CascadeRec | Workday 作者全文报告企业租户上的生产 A/B。推理成本约降 10%，为整组改动的代币成本对比。业务指标仍在累积，时延只给定性结论，等最终读数再排卡。 [作者全文 §4](https://arxiv.org/html/2611.08566v1#S4) |
| 待核持续上线 | PRM | RecSys 2019 正式全文有未具名电商站点在线 A/B，对照是 DNN 学习排序模型；持续上线状态待核。若补足证据，进入季度补课。 [正式全文 §5.6 与表 6](https://yongfeng.me/attach/pei-recsys2019.pdf) |
| 已覆盖 | TGR | 现有 `tencent-tgr-2026` 卡已使用同一 arXiv ID。按原卡追踪后续版本。 [原论文](https://arxiv.org/abs/2609.00986) |
| 不入收录范围 | PEAR | WWW 2022 Companion 短文，正式版共 5 页。本轮没有找到合格长文。 [ACM 记录](https://doi.org/10.1145/3487553.3524208) |

### 首周本地验收

本周结束时，中英文各构建 110 张系统卡。准入脚本报告 94 张达标、12 张豁免、4 张边缘，本周五张卡全部达标。Python 3.12 与 Node 24 下，轮播数据、FAQ 校验和全部 15 项 JavaScript 测试通过。更新后的 FAQ 和评测条目待人工审阅，原有评测编号保留。三个既有专题均有中英文构建页，Semantic ID 专题的线上部署待确认。

### 年底发布判断与首轮复审

已发布基线 110 张中，44 张覆盖召回、5 张覆盖预排序、10 张覆盖重排。多阶段卡可计入多个环节。本地批次保留四张召回卡，再加入 NAR4Rec 重排和 COSMO 搜索知识服务，构建后共 116 张。每周复审继续从已发布基线开始。

| 发布评审 | 本地候选 | 相对现有覆盖的增量 |
|---|---|---|
| 纳入本地批次 | Spotify GLIDE、Shopify SID-LLM | GLIDE 补播客发现和长短期兴趣结合。SID-LLM 可与 PinRec 比较跨搜索和推荐的生产设计，搜索和首页共用商品语义 ID，各自采用多 token 预测和自回归召回。 [GLIDE §5.3](https://arxiv.org/html/2603.17540v1#S5.SS3) · [SID-LLM §7](https://arxiv.org/html/2611.08804v1#S7) |
| 纳入本地批次 | 百度 ICEGR、Alibaba International ReSID | ICEGR 补候选直达曝光及其服务吞吐。ReSID 补广告长尾可达性，给出替换 TIGER 式召回的对照、长尾曝光指标和作者实现。 [ICEGR §4.5–4.6](https://arxiv.org/html/2608.29652v3#S4.SS5) · [ReSID §5.7](https://arxiv.org/html/2611.16404v1#S5.SS7) |
| 纳入本地批次 | 快手 NAR4Rec、Amazon COSMO | 补非自回归重排和搜索导航的知识服务。 |
| 双语草稿顺延 | Alibaba International TriGen、Meta G2Rec | 双语稿移至 `data/drafts/`。Related Pins 和 PinRec 已能提供种子物品触发的参照。G2Rec 的产品场景、线上对照及生产环节待补证据。 [TriGen §5.5](https://arxiv.org/html/2611.16395v1#S5.SS5) · [G2Rec §5.3](https://arxiv.org/html/2606.20554v1#S5.SS3) |

以上批次随 `da6a386` 发布。线上中英文各 116 张卡。NAR4Rec、GLIDE、GloRank 和 CQ-SID 的线上数字已核对作者全文，ACM 托管全文待核。

### 全库复审 · 2026-11-25

逐卡检查 116 张线上卡的状态、DOI、arXiv ID、正式版本标记、线上证据和对照字段，并核对可疑数字和同一产品谱系。批量读取公开全文、官方文档或代码后，再用可取得的会议全文核对重点案例。未能重读出版全文的卡继续保留原有版本标记，当前有 42 张标记为出版全文待核。

| 复审结论 | 变更 |
|---|---|
| 退场两张 | Etsy 的论文来源层级未达标，KuaiFormer 的 arXiv 观察期已过。旧 YAML 保留，双语长用户序列专题从十二张减到十一张。 |
| 两张合一 | X For You 保留 2023 年 Twitter 版本与 Phoenix 版本历史。新版按向量召回与行为打分列在深度架构中，语义 ID 用于表示帖子。官方代码有架构和训练服务说明，未披露 A/B。 [Phoenix 官方代码快照](https://github.com/xai-org/x-algorithm/blob/52d45989090e63992ba04e4f6cfccd73bf8cc05c/phoenix/README.md) |
| 新增一张 | 腾讯 HIT 与现库相邻的召回、广告排序卡解决的是不同阶段的问题。预排序比较保持双塔可缓存时如何补回交互信息。作者全文第 5.5 节与表 4 记录五天 A/B，GMV +1.66%、ROI +1.55%。 [HIT 作者全文](https://arxiv.org/html/2505.19849v2#S5.SS5) |
| 核对九份正式全文 | Airbnb 搜索 DNN、ESMM、Facebook Search EBR、快手 OneLoc、Meta VLM、MIND、TransAct V2、SIM、YouTube REINFORCE。TransAct V2 补三周与每组样本量，SIM 补日期和 MIMN 对照，YouTube 分开随机策略与 top-K 两项试验，ESMM 标明部署证据指向 BASE。 |
| 修正可比性 | Airbnb 相似房源轮播的整体 CTR 为 +21%，无日期子集为 +20%。16 张卡移出了推理成本栏里的结构、配置或效率描述，保留在部署说明中。HAP 的 CPU 用量、FORGE 的异步缓存完成时间和 SORT 四场景相对延迟各自保留测量口径。 |

活跃卡现为 114 张，其中古典 8、深度 50、生成式 56。准入审计为 99 张达标、15 张按既有规则豁免。双语首页轮播满是更新时，若最后一张同一天有新增，留一位给新增。证据更新后重新生成的问答按现有流程等待人工复核，问答评测保留已有条目的编号。

下次每周轮到的 10 张依次是 HAP、Google Discover SDF、美团 SIF、淘宝 CQ-SID、腾讯 HIT、快手 GloRank、Meta Unity、Meta Lattice、阿里 URM、Spotify GLIDE。先核正式全文与作者版差异，检查 Unity 的 Pollen 实验和 Lattice 的指标定义。ICE/JBM 的独立性可并行判断，容量按实际复审结果计算。

### 专题开发 · 2026-11-26

- [推荐算法的递归自我改进](../data/i18n/zh/topics/recommendation-rsi.yaml) 以 YouTube 和快手 AgentX 的模型迭代流程为主，Meta Shape Your Feed 用作反馈对齐的边界参照。正文比较试验筛选、完整重训、上线验收和下一轮证据，延伸阅读收录两篇同名 RecRSI 及相关基准。
- [Agent 如何使用推荐能力](../data/i18n/zh/topics/agentic-recommendation.yaml) 对比 RecBot 的指令驱动工具链、Meta 的在线重排和快手 EvoRec 的近线补充召回。评测阅读分别覆盖多轮约束、兴趣变化和集合效用。
- 两个专题共用现有双语专题模板。新增书目链接仅用于延伸阅读，专题表里的部署数字继续取自系统卡。YouTube 与 RecBot 正式出版全文待核，两张卡的线上数字均指向已经查阅的公开作者全文。

### 两个专题的文献复扫 · 2026-11-26

公开资料窗口为 2023 年 1 月至 2026 年 11 月 26 日。先通过 Zotero KB 的实时只读查询发现候选，再查 arXiv、RecSys 与 KDD 2026 会议清单、ACL Anthology、NeurIPS、PMLR、OpenReview 和官方工程资料。沿两篇综述与重点工作回溯引文。下表的命中数含预印本和正式版重复、正文提及及无关命中，不能视为论文总数。

| 专题 | Zotero 实际查询串 | 返回 |
|---|---|---|
| [推荐算法的 RSI](../data/i18n/zh/topics/recommendation-rsi.yaml) | `recursive self-improvement recommender systems`、`self-evolving recommender systems`、`automated recommender model optimization`、`agent recommender architecture evolution`、`agent iterative recommendation experiments`、`recommender systems research agent`、`2609.01622`、`2607.29241`、`NOVA A Verification-Aware Agent Harness`、`10.1145/3773078.3831898`、`2606.27243`、`推荐系统 自我进化` | 12 次，85 条 |
| [Agent 如何使用推荐能力](../data/i18n/zh/topics/agentic-recommendation.yaml) | `2609.30297`、`agentic recommender systems`、`interactive recommendation agent`、`agentic recommender systems benchmark`、`agent tool use recommendation catalog`、`conversational recommendation retrieval agent`、`agent uses recommendation tools user tasks`、`multi-turn recommendation constraints`、`shopping agent product recommendation`、`Agent 推荐工具`、`对话推荐 召回 排序` | 11 次，101 条 |

公开检索用同类关键词增加 `online A/B`、`production` 或评测关键词和会议域名。RSI 从[评估综述](https://www.preprints.org/manuscript/202610.2336/v1)、[RecHarness](https://arxiv.org/html/2607.29241v2)和 [NOVA](https://arxiv.org/html/2606.27243v3)追踪被引用工作，覆盖试验预算、代码验证、代理指标与真实流量。Agent 专题从 [Lin 等的综述](https://arxiv.org/abs/2607.04433)、[τ-Rec](https://taubench.com/community/tau-rec.html)与 RecSys 工业和资源赛道条目补查，覆盖意图澄清、工具选择、目录候选和任务验收。Zotero 精确标识找到 RecEvolve、RecHarness 和 Spotify。NOVA 的标题和 arXiv ID 查询只返回关联命中，最终用公开作者全文核证。

同一研究按 DOI、arXiv ID 和标题归并。同一系统的版本保留在原卡。专题正文列出工业系统，延伸阅读说明每份资料回答的问题，资料范围概括覆盖的时间和主题。Google RecEvolve 的产品未披露，暂未发现其是 YouTube 排序研发卡的同一实现。RecHarness 实验改变广告排序器的商业序列编码，AgentX 卡描述跨业务的研发谱系，作者资料分别描述两套方法。

| 优先复核 | 本地处理与证据 |
|---|---|
| RecEvolve | 新卡。RecSys 工业赛道书目第 1437–1442 页，作者稿正文延续到最后一页，按约六页规则审查。第 5.7 节和表 2 比较入选双塔与现网模型。论文未披露产品、时长及流量。 [正式书目](https://doi.org/10.1145/3773078.3831898) · [作者全文](https://arxiv.org/html/2609.01622v1#S5.SS7) |
| RecHarness | 新卡。公司署名的 arXiv 作者版在观察期内，v2 第 3.5 节和表 4 报告 7 天、覆盖 10% 生产流量的短视频广告实验。对照配置和组间分流未披露。 [作者全文](https://arxiv.org/html/2607.29241v2#S3.SS5) |
| NOVA | 新卡。采用 v3 第 5.7 节与表 4 的 6 天、5% 流量、按用户随机口径。NOVA 用于生产研发，论文把入选排序改动的全量推广列为后续计划。arXiv 作者版处于观察期。 [作者全文](https://arxiv.org/html/2606.27243v3#S5.SS7) |
| Spotify | 新卡。RecSys 工业赛道正式书目共 10 页。第 4.3 节用仅支持调整当前会话的旧体验作对照。两周 A/B 触达约 1500 万用户，效果对应完整体验。 [正式书目](https://doi.org/10.1145/3773078.3831910) · [作者全文](https://arxiv.org/html/2609.30297v1#S4.SS3) |

RSI 含五张正文系统卡和十篇延伸阅读。Meta Shape Your Feed 放在 RSI 的反馈对齐相关阅读中，并继续作为 Agent 专题案例。Agent 专题含四张正文系统卡和十一篇延伸阅读。候选的复审理由可回查 `3792c3d` 的专题数据。RecEvolve 和 Spotify 的指标已核作者全文，ACM 托管的出版全文待核。维护者批准两个专题与四张新卡同批发布，本批保留 122 张活跃卡。

本地双语构建各有 122 张活跃卡。准入审计为 103 张达标、19 张豁免通过，FAQ 校验和 15 项 JavaScript 测试通过。已访问 18 个本机预览地址，并用桌面和窄屏浏览器核对专题筛选跳转。

### 端云协同推荐专题 · 2026-11-26

以候选从哪里来、手机能依据哪些即时信号决策为主线。首轮用本地书目索引做实时只读查询，再核对正式书目和作者全文。复审时实时索引返回过期，新增证据来自公开原文。端侧重排以可用的云候选为起点，端侧补召以同候选预算、同排序器、同资格约束下的增量为验收对象。弱网缓存替换与端侧意图云检索各自保留原论文的任务边界。

| 去留 | 公开证据与范围 |
|---|---|
| EdgeRec 入正文 | 手机淘宝用云候选和查表所得嵌入在端上重排未曝光项。第 4.2 节分开给出业务 A/B 与系统响应和行为感知延迟。 [CIKM 论文](https://doi.org/10.1145/3340531.3412700) · [作者全文](https://arxiv.org/pdf/2005.08416) |
| 快手端侧短视频重排入正文 | 云分是端模型输入。表 6 的一周 A/B 比较现网、逐点贪心和上下文束搜索，表 7 报告端模型与搜索平均耗时。 [CIKM 论文](https://doi.org/10.1145/3511808.3557065) · [作者全文](https://arxiv.org/pdf/2208.09577v2) |
| Kwai Playback 入正文 | 弱网风险触发从既有云端补充缓存选替代视频。表 5 给出整体和弱网口径，采用实验最后七天均值。与沉浸式下一条视频重排分属不同入口与干预。两篇作者资料分别描述两个系统。 [CIKM 论文](https://doi.org/10.1145/3627673.3680076) · [作者全文](https://arxiv.org/pdf/2410.05863) |
| RecGPT-Mobile 入正文 | 复核补找到同一团队的 36 页 V2 技术报告，按系统谱系合为一张卡。SIGIR 五页版第 4.2 节报告生产 A/B。卡片主体采用 V2，表 8 的曝光 PV 份额与用户覆盖是线上绝对指标，图 12 是单独的查询服务测试。V2 的随机流量业务收益未披露。 [SIGIR 作者全文](https://arxiv.org/html/2605.04726#S4.SS2) · [V2 技术报告](https://arxiv.org/html/2608.24295#S10.SS4) |
| Meta Controller 和 DIR 放延伸阅读 | Meta Controller 使用包括支付宝干预日志在内的数据集比较调度策略。DIR 由华为与高校团队提出，给出 Celia Suggestions 等日志上的比较和推理耗时。两份原文尚未核到所提系统本身的部署 A/B。 [Meta Controller](https://arxiv.org/html/2207.03066) · [DIR 作者全文](https://wnzhang.net/papers/2023-kdd-dir.pdf) |

LSC4Rec、Shaver 和 OD-LLM 提供数据集实验或推理测量，适合对照云端刷新、端侧嵌入裁剪和模型压缩。相关综述跨多个系统，Spotify 公告说明账号授权及产品接入。七份资料保留在延伸阅读。

正文包含四个生产案例。RecGPT-Mobile 用端侧查询触发云检索。要验证端侧补召，仍需核实设备本地能获得、能展示和能打分的额外物品。各专题的候选复审内容已从页面移除，读者可以通过「资料范围」了解取材范围。

本地中英文各构建 126 张活跃卡，准入审计为 107 张达标、19 张豁免通过。FAQ、轮播和 15 套 JavaScript 测试通过。逐页核对六个专题及 RecGPT-Mobile 卡片的中英文预览。

本批发布包含端云协同专题、四张新卡及其他专题的页面精简。中英文首页的「本周动态」提供端云协同专题入口。同日发布的站点公告按录入先后显示最新一条。

### 后续每周记录

在同一维护会话从本表继续，记录本地变更、来源、构建与测试结论、延期原因和下周首项。公开数据用原文链接和章节、图表定位。内部检索材料留在本机。需要提交、推送、开 PR、发布、登录云端或使用付费服务时，另行取得维护者授权。

#### 10 卡复审 · 2026-11-26

沿用 11 月 25 日全库复审排出的 10 张卡，优先核查正式书目、线上对照和容量、延迟、吞吐的测量范围。实时书目索引本轮无法完成当前版本探测，复审依据为九份公开作者全文、正式书目和官方资料。ACM 托管 PDF 本轮未能直读，出版全文核对状态沿用已有记录。

| 系统 | 本地结论 | 核对依据 |
|---|---|---|
| HAP | 升级。把路由消融中 HAP 的 203 ms 和单一大模型的 225 ms 并列，并补训练 CPU 核时。正式上线 A/B 的延迟说明单独保留。 | [作者全文 §4.5.1、表 5 和 §4.6](https://arxiv.org/html/2603.03770v1) · [WWW 工业赛道名单](https://www2026.thewebconf.org/accepted/industry.html) |
| Google Discover SDF | 升级。写清过时占比差的减法方向和人工标注口径，另列两个月保留组的置信区间。 | [作者全文 §4.2、公式 8 和表 3](https://arxiv.org/html/2608.15780v1) |
| 美团 SIF | 升级。补离线实验使用的 8 块 A100 80 GB，线上服务硬件仍待披露。 | [作者全文 §4.1 和 §4.5](https://arxiv.org/html/2604.15650v3) |
| 淘宝 CQ-SID | 升级。约 40 ms 和 8 块 GPU 共承载的超过 200 QPS 都归到生成式召回服务。 | [作者全文 §4.5](https://arxiv.org/html/2605.14434v2) |
| 腾讯 HIT | 升级。把表格与正文的 GMV 差异放到结果旁。表 4、摘要、结论均为 GMV +1.66%、ROI +1.55%。图 6 是模型响应与成功率的基准。 | [作者全文 §5.5、表 4 和图 6](https://arxiv.org/html/2505.19849v2#S5.SS5) |
| 快手 GloRank | 保留。作者稿确认 14 天、试验组 7.8% 流量和等量 GoalRank 对照。作者实验室的部署说明与论文试验覆盖各自保留来源。 | [作者全文 §4.10 和表 4](https://arxiv.org/html/2604.25291v1) · [作者实验室](https://aml-cityu.github.io/publications/) |
| Meta Unity | 保留。已确认正式书目及公开仓的 DCNv2、WuKong 基准实验范围。Pollen 线上精确数字仍引用此前核过的定稿，本轮未重读该 PDF。 | [KDD 正式书目](https://doi.org/10.1145/3770855.3818505) · [Meta 官方代码](https://github.com/facebookresearch/unity) |
| Meta Lattice | 升级。明确对照按领域和目标分别建模，标明广告质量与转化口径。20% 为电力容量节省，另列 KTAP 缓存命中条件下的损失比较。 | [作者新版 §3.4、§4.5 和 §5](https://arxiv.org/html/2512.09200v2) · [Meta 2023 年公告](https://ai.meta.com/blog/ai-ads-performance-efficiency-meta-lattice/) |
| 阿里 URM | 升级。区分 10 分钟候选刷新窗口、模型 p99 基准和线上广告实验。A/B 对照配置及采用的骨干均标为未披露。 | [作者全文 §4、§5.5 和附录 B.4 表 7](https://arxiv.org/html/2502.03041v2) |
| Spotify GLIDE | 升级。补语义 ID 冲突处理与同延迟目标下最高 8 倍的相对吞吐，绝对 QPS 保留为未披露。 | [作者全文 §4.4 和 §5.3](https://arxiv.org/html/2603.17540v1) · [Spotify 官方说明](https://research.atspotify.com/2026/8/from-models-to-products-llms-for-recommendation-at-spotify-scale) |

本轮共升级 8 张、保留 2 张。受影响的问答评测条目沿用已有编号，更新后的 Meta Lattice FAQ 回到待审。HISAC、NAR4Rec 和 OneMall 已纳入随后的全库复审。

本地中英文各构建 126 张活跃卡，准入审计为 107 张达标、19 张豁免通过。FAQ、轮播和 15 套 JavaScript 测试通过。核对 26 个本机预览地址，覆盖 10 张卡、双语切换和对比页。

#### 全量线上内容复审 · 2026-11-26

已对 126 张活跃系统卡和 6 个专题集中复审。逐卡证据、修订理由和还需重读全文的字段记录在[全库复审记录](content-review-2026-11-26.md)。本次本地修订 22 张卡和 2 个专题，上一轮 8 张卡的更新并入同一个预览。下次接续时优先找 Unity、DPGR 和 NextGen 的可访问定稿，按复审记录核完余下字段。

中英文各构建 126 张活跃卡。准入审计为 107 张达标、19 张豁免通过。FAQ 校验、轮播和 15 套 JavaScript 测试通过。通过本机 HTTP 核对 270 条双语页面地址和两套对比数据。受影响的 15 份 FAQ 已同步到新内容，7 份此前已审的 FAQ 回到待审，评测条目继续沿用原编号。

#### 每周复审 · 2026-11-30

复查 10 张活跃卡，1 张补充证据、6 张保留、3 张部分待复核。只读 Zotero KB MCP 能返回状态，但未能做实时版本探测，当前库检索未返回可用记录。本轮证据来自公开原文、会议作者摘要和官方工程资料。

| 系统 | 本轮结论与依据 |
|---|---|
| RecHarness | 为线上广告主价值、收入、曝光补充作者报告的置信区间。实验比较入选的序列编码改动与线上对照，试验分配策略的比较在离线完成。 [作者全文 §3.5](https://arxiv.org/html/2607.29241v2#S3.SS5) |
| RecEvolve | 保留。表 2 的线上满意度、冷启动和内容指标对应入选召回模型与现网模型的相对变化。 [作者全文 §5.7](https://arxiv.org/html/2609.01622v1#S5.SS7) |
| Spotify 对话式推荐 | 保留。两周试验比较完整多轮体验与只支持当前播放会话调整的旧体验。 [作者全文 §4.3](https://arxiv.org/html/2609.30297v1#S4.SS3) |
| NOVA | 保留。5% 流量、六天按用户随机分流，各 pCVR 目标分开报告，全文将全量部署列为后续计划。 [作者全文 §5.7](https://arxiv.org/html/2606.27243v3#S5.SS7) |
| YouTube Self-Evolving | 保留。Gated Path 的两项数字是同一上线实验的平台指标和产品场景指标，另一产品场景单列。 [作者全文表 1–2](https://arxiv.org/html/2602.10226#S5) |
| EvoRec | 保留。对符合条件的流量按用户分组，每组约 5%，加入一条召回通道，下游预排序与排序模型未追加训练。 [作者全文 §4.4](https://arxiv.org/html/2611.01977v1#S4.SS4) |
| RecGPT-Mobile | 保留。V2 表 8 的 Android、iOS 曝光和覆盖属上线快照，图 12 单列加速基准，早期 A/B 仍归在 SIGIR 版本。 [V2 表 8](https://arxiv.org/html/2608.24295#S10.SS4) · [V2 图 12](https://arxiv.org/html/2608.24295#S10.SS8) · [SIGIR 版本 §4.2](https://arxiv.org/html/2605.04726#S4.SS2) |
| Meta Unity | 部分待复核。KDD 记录和官方代码可读，出版 PDF 未打开，Pollen 两个线上 WatchTime 读数本轮未独立复核。 [KDD 论文列表](https://kdd2026.kdd.org/papers/) · [官方实现](https://github.com/facebookresearch/unity) |
| 美团 DPGR | 部分待复核。会议作者摘要复核了大众点评两类任务的四项指标。分流、对照和表 5 的峰时延迟待重读出版全文。 [官方会议摘要](https://recsys.acm.org/recsys26/session-2/) |
| 淘宝 NextGen | 部分待复核。会议作者摘要确认妙杀 GMV、订单量与生产部署。原论文中的具体对照、分流、CTR 和延迟待重读。 [官方会议摘要](https://recsys.acm.org/recsys26/posters-2/) |

候选 MARS 的现有卡片中未发现同名系统或同一 arXiv ID。它在固定可用模型版本的条件下按用户配置多阶段推荐链路，研究对象有别于固定候选集上的 NextGen 重排。作者全文给出淘宝五个营销场景中的两周生产 A/B，每场景每组 5%，对照为原有场景级编排。下次按场景核对主要指标，并核清同步请求延迟与近线推理成本后决定收录。 [作者全文 §5.1–5.2](https://arxiv.org/html/2611.24006v1#S5)

中英文各构建 126 张卡，准入审计 107 张达标、19 张按既有规则豁免。FAQ 校验、轮播和 15 套 JavaScript 测试通过。用两组三卡验证了双语对比页上的对照、分流、时长与延迟，并核对 RecHarness 的置信区间出现在网页、Markdown 和结构化数据。更新后的结果问答同步到评测条目 `faq-1012`，待人工复核。

下周首查 SARM、HiGR、LEMUR、GWhere、QuasiSID、SIDE-C、AIGQ、BAR、IntSR、GenPage 的出版版和作者版差异。Unity、DPGR、NextGen 的全文补查继续保留。

#### 每周复审 · 2026-12-03

完成上轮排定的 10 张，又从上次逐篇核对较早的卡中选了 10 张，优先检查读者会拿来横向比较的数字，包括线上收益、样本量和服务成本。20 张均有实质更新，活跃卡仍为 126 张。11 月 30 日的 RecHarness 更新单独计入上轮。

**原定 10 张**

| 系统 | 这次改了什么 | 原文依据 |
|---|---|---|
| SARM | 两周试验中，快手主端和极速版的观看时长分别提高 0.092% 和 0.962%。吞吐表另列单机数据，SARM 为 271.30 QPS，HoME 为 280.71 QPS。 | [表 3](https://arxiv.org/html/2602.09401v1#S4.T3) · [表 5](https://arxiv.org/html/2602.09401v1#S4.T5) |
| HiGR | 同样四项线上收益，作者稿 v1、v2 记为 2% 流量，v3 至 v5 记为 5%。离线有效观看的 0.2145 对 0.1945 应标为 Hit@5。 | [v1 §4.7](https://arxiv.org/html/2512.24787v1#S4.SS7) · [v5 §5.6](https://arxiv.org/html/2512.24787v5#S5.SS6) · [表 1](https://arxiv.org/html/2512.24787v5#S3.T1) |
| LEMUR | 抖音搜索的 0.843% 在作者稿正文写作改写率，在会议作者摘要写作降幅。卡片注明这处分歧，补入会议摘要报告的停留时长 +0.558%，并注明表 4 的 2439G FLOPs 对应部署所用采样配置下每批 2048 个训练样本。 | [作者稿 §4.3](https://arxiv.org/html/2511.10962v2#S4.SS3) · [表 4](https://arxiv.org/html/2511.10962v2#S4.T4) · [CIKM 议程](https://cikm2026.diag.uniroma1.it/cikm-program/program.html#:~:text=LEMUR%3A%20Large%20scale) |
| GWhere | 对比线上级联系统，滑动率 +2.18%、留存率 +2.60%。约 30 ms 的 P99 来自上线前在两张 H20、50 QPS 下的压测。 | [表 6](https://arxiv.org/html/2607.26073v1#S4.T6) · [图 4](https://arxiv.org/html/2607.26073v1#S4.F4) |
| QuaSID | 随机进入实验组的流量约为 5%。召回订单 +6.42% 和 +4.69% 分别对应发布后 48 小时内观看少于 100 次和 600 次的视频。 | [§5.4、表 4](https://arxiv.org/html/2603.00632v1#S5.T4) |
| SiDec | 从 v2 补入新用户场景与各自的置信区间。观看页排序的满意互动 +0.80%，区间为 0.74% 至 0.86%。同页召回为 +0.09%，区间为 0.0% 至 0.17%。 | [v2 表 1](https://arxiv.org/html/2607.24865v2#S3.T1) |
| AIGQ | 约 100 万 PV 涵盖全部 32 天，前 30 天训练、后 2 天测试。作者分别给出异步大模型推理的秒级耗时和在线服务的亚秒预算，未报告端到端实测延迟。 | [数据划分](https://arxiv.org/html/2603.19710v1#S5.SS1.SSS1) · [部署](https://arxiv.org/html/2603.19710v1#S4.SS1) |
| BAR | 30 亿会话包含 7 天训练和 1 天测试。相同 40 ms 预算下，BAR 和现网系统分别为 500 和 600 QPS。P99.9 不超过 0.5 ms 衡量索引写入。 | [线上实验](https://arxiv.org/html/2508.05206v2#S4.SS3) · [索引更新](https://arxiv.org/html/2508.05206v2#S3.SS5) |
| IntSR | 随机抽取的 10% 用户进入对照组。GMV +9.34%、CTR +2.76%、ACC +7.04% 均为相对变化。训练每步采 20 个负例，评估使用交互时可用的全部数字资产。 | [实验设置](https://arxiv.org/html/2509.21179v2#S4.SS3) · [线上实验](https://arxiv.org/html/2509.21179v2#S4.SS5) |
| GenPage | 14 天线上实验从已有候选行和实体中生成页面。五个 WBC 变体中最佳者的核心互动 +0.24%，95% 置信区间为 0.17% 至 0.30%。强化学习实验只在离线报告。分别标明三位作者的录用稿和四位作者的 v3。 | [录用稿 v2](https://arxiv.org/abs/2606.31031v2) · [v3 §8、图 6](https://arxiv.org/html/2606.31031v3#S8) |

**加查 10 张**

| 系统 | 这次改了什么 | 原文依据 |
|---|---|---|
| Google DCN-V2 | 将 AUCLoss 降低 0.6% 归到生产日志的离线评估，对照为现网 ReLU MLP。作者称线上业务指标显著改善，未披露指标名称和幅度。 | [§8](https://arxiv.org/pdf/2008.13535v2#page=11) |
| LinkedIn LiGNN | 广告 CTR 线上约 +2%，表 8 的 +0.39% 是离线 AUC。招聘任务的 7 天是观察正向回复的窗口。 | [§6.5、表 5 和表 8](https://arxiv.org/pdf/2402.11139v1#page=8) |
| Meta RankGraph 2 | 14 天实验里，增加 U2U2I 召回后，两个场景的转化率分别 +1.01% 和 +0.17%。基础设施成本下降 83% 来自另一项对照，基线为线上近似近邻检索。 | [§5.4](https://arxiv.org/pdf/2606.18379v4#page=10) |
| 腾讯 S-GRec | 补全表 1 的离线检索得分。GMV-Normal 统计以点击或转化为优化目标的广告。线上实验使用 5% 广告流量，附录 E 中的 5% 是训练时抽样调用评判模型的比例。 | [§4.7](https://arxiv.org/pdf/2602.10606v3#page=8) · [附录 E](https://arxiv.org/pdf/2602.10606v3#page=11) |
| YouTube PLUM | 补入等候选配额的线上对照。给既有最强召回通路同样的新增名额时，PLUM 在长视频和 Shorts 的面板 CTR 分别高 0.76% 和 4.96%。 | [表 3](https://arxiv.org/html/2510.07784v1#S3.T3) |
| 字节 RankMixer | 补入 8 个月反向 A/B 的分端读数。抖音主端总时长 +1.0836%。部署对照中，11 亿参数模型以 FP16 运行，延迟 14.3 ms，1580 万参数的线上基线以 FP32 运行，延迟 14.5 ms。 | [§4.6、表 4 至表 6](https://arxiv.org/html/2507.15551v3#S4.SS6) |
| LinkedIn LiRank | 更正表 1 的行对应。相对硬参数共享，按任务分组、MMoE、PLE 的离线互动指标分别提升 0.75%、1.19%、1.34%。补入 Feed 加入 TransAct 后 P90 延迟 +52% 的结果，并标明本次核对的是作者稿。 | [表 1](https://arxiv.org/html/2402.06859v2#S3.SS10) · [§5.2、表 6](https://arxiv.org/html/2402.06859v2#S5.SS2) |
| 阿里 DIN | 21.4 亿条样本中，20 亿训练、1.4 亿测试。小于 10 ms 是单次访问为数百条广告打分的服务预算。明确表 5 对照 DeepFM 的 DIN 配置。 | [§6、表 5](https://arxiv.org/pdf/1706.06978#page=8) |
| 淘宝 DIEN | 70 亿指整份数据。补充公开数据集五次运行的 AUC 均值和标准差，写明线上 DIEN、DIN 都以相同 BaseModel 为对照。 | [AAAI 正式版，表 2、表 5](https://ojs.aaai.org/index.php/AAAI/article/download/4545/4423#page=6) |
| Meta HSTU | 表 7 的排序实验对照生产 DLRM，主互动指标 +12.4%、主消费指标 +4.4%。表 6 单列增加和替换召回通路的实验。吞吐比较注明候选数，分别为 1024 和 16384。 | [ICML 正式版，表 6、表 7](https://raw.githubusercontent.com/mlresearch/v235/main/assets/zhai24a/zhai24a.pdf#page=7) |

生成式召回专题同步更新了 PLUM 和 GenPage 的实验说明。20 张卡的中英文 FAQ 和评测已同步，保留已有编号，为 BAR 新增一问，解释服务预算、吞吐和索引写延迟。20 份 FAQ 待人工复核，其中 14 份在旧版已审。读者和 Agent 均可读取新版卡片正文及来源。

另查上轮的三篇待补全文。当前只读索引按出版 DOI 都能查到记录，未返回可核对的全文段落，本次访问 ACM PDF 均返回 403。Unity 的两项 Pollen 观看时长读数仍待核表。DPGR 的分流、对照与表 5 峰时延迟，以及 NextGen 的具体对照、分流、CTR 和延迟也未独立复核。DPGR 和 NextGen 的会议作者摘要可核对主要业务收益。这三项未计入本轮 20 张。 [Unity 官方实现](https://github.com/facebookresearch/unity) · [DPGR 会议摘要](https://recsys.acm.org/recsys26/session-2/) · [NextGen 会议摘要](https://recsys.acm.org/recsys26/posters-2/)

本地构建中英文各 126 张活跃卡、6 个专题。准入审计 107 张达标、19 张按既有规则豁免。FAQ 校验 11,709 项、轮播校验和 15 套 JavaScript 测试全部通过。逐张从网页、Markdown、整库文本、结构化数据和更新日志核对本轮结果。两组三卡在双语对比页读回一致，50 个本地预览地址均返回 HTTP 200。

构建另报三处中译数字提示。已逐项对读，分别是“二月七日”对应 7 Feb、“1000 万”对应 10,000,000、“六层”对应 6 层，数值一致。

下轮 10 张先查 LinkedIn Semantic Search 的出版版本、URM 的候选规模与延迟条件、X For You 的官方代码版本，再查 DeGRe、LUM、UNIQUE、LONGER、MixFormer、Kunlun、MTGR 的线上对照和成本口径。Unity、DPGR、NextGen 在可读出版全文到位时接续核表。

#### 每周复审 · 2026-12-07

本次从队列中完成 URM 的双语更新。附录 B.1 把工业候选池描述为数千万物品，精确值未披露。附录 B.4 的低于 10 ms 对应千万物品库上的采样模块。表 7 单独在 H20 上测模型推理，输入从 256 增至 4096 个 token 时，1.5B 的 P99 从 18 增至 197 ms，7B 从 63 增至 947 ms。第 3.2 节写明 50 ms 的在线召回预算，论文未披露生产请求端到端延迟或 A/B 所用骨干。广告 A/B 四项结果与此前记录一致。 [候选集](https://arxiv.org/html/2502.03041v2#A2.SS1) · [表 7 与采样](https://arxiv.org/html/2502.03041v2#A2.SS4) · [线上表 6](https://arxiv.org/html/2502.03041v2#S5.T6)

只读 Zotero KB 的当前查询按 DOI 命中 URM，未返回可核对的正文段落。ACM 出版 PDF 本次返回 403，修订依据为公开作者稿 v2。MARS 按 arXiv ID 和题名检索未返回精确匹配，也未发现与库中现有卡重复的系统。作者稿表 5、6 给出淘宝五个场景的线上结果，每场景按用户分流、两组各 5%、试验两周，比较个性化编排与原有场景级配置。平均快 12 ms 对应整体在线服务路径，异步生成配置的开销不在这项测量内。MARS 保留为新增候选，下次按场景和指标核完估计区间及训练、服务成本后制卡。 [MARS 作者稿 §5](https://arxiv.org/html/2611.24006v1#S5)

中英文各构建 126 张卡、6 个专题。准入审计为 107 张达标、19 张按既有规则豁免。FAQ 校验 11,709 项、AI 导出校验 13,333 项，中文数字测试 23 项通过。URM 的更新已从中英文网页、Markdown、JSON、对比数据及更新日志读回，现有问答重新生成后无需改动。下一项接续 LinkedIn Semantic Search 的出版版本，其余队列沿用上轮记录。

#### 每周复审 · 2026-12-14

更新 LinkedIn Semantic Search 双语卡。最多 13 亿文档是可检索语料规模。每次查询选出 1000 个候选，SLM 在线重排前 250 条。MixLM 在单张 H100 上以 500 ms 为延迟预算，每秒打分 22,000 条。表 12 的 375M 剪枝模型基准另列批大小、输入长度及 P99 约束。论文提到每秒数十万次查询的设计规模，生产环境的实测请求 QPS 和端到端绝对延迟均未披露，对比页和 AI 导出现在相应显示未报告。人搜 Click AUC 保留 0.595 到 0.603 的原文端点，并标注与作者给出的 +1.7% 相对提升无法复算一致。 [作者稿 §1–2](https://arxiv.org/html/2602.07309v1#S2) · [表 10](https://arxiv.org/html/2602.07309v1#S2.T10) · [表 12](https://arxiv.org/html/2602.07309v1#S2.T12)

只读 Zotero KB 按 DOI 命中 LinkedIn 论文，未返回可核对的正文段落。CIKM 应用研究议程中的作者摘要可读，ACM PDF 本次返回 403，卡片仍以 arXiv v1 为全文依据。MARS 的 arXiv ID 本次在当前索引未命中，现有卡也未发现同一报告。沿用上轮的新增候选记录。 [CIKM 议程](https://cikm2026.diag.uniroma1.it/cikm-program/program.html#:~:text=Semantic%20Search%20At%20LinkedIn) · [MARS 作者稿](https://arxiv.org/html/2611.24006v1#S5)

中英文各构建 126 张卡、6 个专题。准入审计 107 张达标、19 张按既有规则豁免，FAQ 11,709 项、AI 导出 13,335 项和中文数字测试 23 项通过。两种语言的网页、Markdown、JSON、对比数据和更新日志读回一致。现有 FAQ 重新生成后无需改动。下项接续 X For You 的官方代码版本，LinkedIn 的 ACM 正式版待可读时重查。

#### RecHarness 复核 · 2026-12-14

复核 11 月 30 日留在本地的双语修订。表 4 给出入选序列编码改动的三项线上点估计，第 3.5 节给出对应置信区间的上下限。试验持续 7 天，覆盖 10% 的生产流量。原文未注明置信水平、分组流量或详细对照配置。试验分配策略只在离线消融中比较。 [线上试验与表 4](https://arxiv.org/html/2607.29241v2#S3.SS5) · [离线消融](https://arxiv.org/html/2607.29241v2#S3.SS3)

#### 每周复审 · 2026-12-21

本地修订 X For You 双语卡。固定的十一月快照中，公开的 Phoenix 联合召回配置分别用点赞和停留事件作为正样本信号。X 的十月更新还说明，这次训练旨在找出用户会读完的帖子。排序候选可关注用户画像 token、用户历史和候选自身。十二月的主分支快照也能核对这些细节。本卡仍以十一月快照为架构依据，生产 A/B 结果和服务延迟未报告。 [召回配置](https://github.com/xai-org/x-algorithm/blob/52d45989090e63992ba04e4f6cfccd73bf8cc05c/phoenix/xrex/configs/xrecsys_two_tower.py#L281-L297) · [十月更新](https://github.com/xai-org/x-algorithm/blob/52d45989090e63992ba04e4f6cfccd73bf8cc05c/README.md#october-13th-2026) · [排序注意力](https://github.com/xai-org/x-algorithm/blob/52d45989090e63992ba04e4f6cfccd73bf8cc05c/phoenix/README.md#attention-mask-candidate-isolation) · [十二月快照](https://github.com/xai-org/x-algorithm/commit/706805eb64838b32149655d53aad106794f71122)

现有卡片尚未收录 MARS。公开作者稿第 5 节给出五个淘宝场景的线上对照。每个场景按用户随机分流，实验与原线上编排各占 5%，持续两周。表 5、6 给出名义 95% 置信区间，文中说明 pCTR 未处理同一用户多次曝光的相关性，GMV 未处理跨日相关性。MARS 继续列为新增候选，制卡前确认所用稿本版本并核对成本口径。 [MARS 第 5 节、表 5 和表 6](https://arxiv.org/pdf/2611.24006#page=20)

本地构建中英文各 126 张活跃卡、6 个专题。准入审计 107 张达标、19 张按既有规则豁免。FAQ 11,709 项、AI 导出 13,335 项、中文数字 23 项测试通过。已核对双语网页、Markdown、JSON 和更新日志，现有 X For You FAQ 重新生成后无需改动。下轮继续核对 DeGRe 的线上对照和成本口径。

#### DeGRe 专项复审 · 2026-12-21

DeGRe 按 2026 年 9 月 24 日的 arXiv v2 作者稿复核。淘宝闪购首页实验持续 8 天，覆盖 2% 线上流量，各策略的分流未公布。表 5 的 DeGRe 和 PRM 两行共用多目标逐项打分策略作为对照。DeGRe 的 CTR、订单和 GMV 分别提升 2.85%、2.14% 和 3.75%，PRM 分别提升 0.73%、1.14% 和 0.76%。两者平均推理延迟分别增加 14.8 ms 和 6.2 ms，均相对该对照。A100 80 GB 是论文 §5.1.4 的模型实现硬件。生产服务硬件、绝对请求延迟、吞吐、训练和离线束搜索的总开销未报告。支付宝的 CTR、订单和 GMV 与新老用户结果单列为图 5 的分组读数。 [KDD 应用数据科学论文清单](https://kdd2026.kdd.org/papers/) · [DeGRe v2 表 5 与图 5](https://arxiv.org/pdf/2605.25749v2#page=8)

双语构建各含 126 张活跃卡、6 个专题，准入审计为 107 张达标、19 张豁免通过。本机核对了双语卡片、更新日志、对比页和 AI 导出。中英文 8 条 FAQ 已逐条核对原文和卡片字段，随卡片发布。评测条目保留原编号。

#### MARS 收录复审 · 2026-12-21

已核对 2026 年 11 月 18 日的淘宝作者稿 arXiv:2611.24006v1。arXiv 版本记录只列 v1，未查到正式会议或期刊版本。论文给出生产架构、连续三个月的运行记录和五个真实业务场景的线上 A/B，达到 arXiv 观察期准入。本轮新增 [MARS 双语卡](../data/systems/taobao-mars-2026.yaml)，活跃卡共 127 张。MARS 为不同用户配置从召回、预排到排序和重排的链路，其中包括名为 Next-gen 的重排选项。现有 NextGen 卡覆盖候选列表重排。 [arXiv 版本记录](https://arxiv.org/abs/2611.24006#submission-history) · [MARS v1 架构](https://arxiv.org/pdf/2611.24006v1#page=6)

**线上对照。** 每个场景按用户随机分组，实验组和对照组各占该场景 5% 流量，持续两周。对照采用原场景级编排，两组可用的模型及版本一致。分析覆盖全部已分组流量，包括回退到默认配置的请求。下表为相对变化，括号内为论文给出的名义 95% 置信区间，单位均为百分比。pCTR 的区间没有考虑同一用户多次曝光的相关性，GMV 的区间没有考虑跨日相关性。 [MARS v1 §5.1–5.2](https://arxiv.org/pdf/2611.24006v1#page=20)

| 淘宝场景 | 指标一 | 指标二 |
|---|---|---|
| 百亿补贴 | V2P +5.22（+4.58 至 +5.86） | GMV +7.34（+6.18 至 +8.51） |
| 秒杀 | V2P +3.88（+2.62 至 +5.15） | GMV +4.83（+4.15 至 +5.50） |
| 闪购支付后推荐 | V2P +2.24（+0.10 至 +4.43） | GMV +7.17（+1.56 至 +12.77） |
| 首页营销入口 | uCTR +1.08（+0.47 至 +1.70） | pCTR +0.99（+0.08 至 +1.90） |
| 大促会场 | uCTR +2.27（+1.13 至 +3.42） | pCTR +3.47（+2.24 至 +4.71） |

**训练与服务。** 近线 Qwen3-0.6B 生成每位用户的链路配置并写入缓存，线上读取有效配置，失效时回退。各场景有 85%–95% 的请求使用有效缓存配置。约 20% 的请求走只保留召回和排序的 Minimal 路径。整体部署的同步在线服务路径平均缩短 12 ms，未报告绝对延迟、线上吞吐或近线生成与刷新配置的资源开销。策略每周重训一次，使用 32 张 H20，SFT、FAPO 和 GRPO 各训练 1 个 epoch，每阶段约 4 小时。第 5.2 节的主 A/B 只评估上线的单轮编排策略。 [MARS v1 §4.6、§5.1–5.2](https://arxiv.org/pdf/2611.24006v1#page=20) · [近线成本说明](https://arxiv.org/pdf/2611.24006v1#page=30)

MARS 按 arXiv 观察期规则通过准入审计。双语卡片、对比页、Markdown 和 AI 数据读回一致，核对了五个场景的 10 个结果及区间和 9 条双语 FAQ。FAQ 11,860 项、AI 导出 13,502 项和中文数字 23 项校验通过。中英文首页的本周动态提供 MARS 卡片入口，更新日志记录本次新增。

#### 六张系统卡复审 · 2026-12-21

本轮按可读的公开作者稿复核对照、流量、时长和成本。六张卡均有修订。

| 系统 | 线上对照和实验范围 | 成本口径与原文 |
|---|---|---|
| LUM | 淘宝搜索广告排序 A/B 的 CTR +2.9%、RPM +1.2%。论文未写明线上对照、比例或时长。生产 DLRM 用作离线对照和第三步骨干。 | 对 100 个候选设定低于 30 ms 的预算。图 6 只给下游第三步计时。训练一天数据时，端到端生成式对照耗时为这一步的 12 到 98 倍。 [v2 §5.4–5.6](https://arxiv.org/pdf/2502.08309v2#page=9) |
| UNIQUE | 手机百度召回一周 A/B，对照为原线上召回链路，具体配置和流量分配未披露。22.5% 是召回候选池占比。 | 召回峰值约 10,000 QPS，平均延迟 37 ms，推理约每千请求 $0.0013。表 6 给出 P80、P99 和中午、晚间的缓存读数。 [v1 §4.4](https://arxiv.org/pdf/2609.23718v1#page=7) |
| LONGER | 并列记录抖音广告三个版位和电商两个版位。论文未披露线上对照、分流或时长。 | 48 张 A100 对应离线实验。工程章节另报混合精度训练吞吐和用时，以及服务 KV 缓存将吞吐降幅从最多 40% 缩至 6.8%。绝对延迟及 QPS 未披露。 [v2 §3.6、§4.1](https://arxiv.org/pdf/2505.04421v2#page=6) · [表 3、表 4](https://arxiv.org/pdf/2505.04421v2#page=8) |
| MixFormer | 抖音、抖音极速版信息流两周 A/B，对照为已部署的 STCA → RankMixer。流量比例及实验用的细分配置未披露。 | 图 6 比较原版与请求级合批的 UI-MixFormer。约 680 个候选时为 74.2 ms 和 49.0 ms，延迟分位及硬件未披露。 [v2 图 6、§4.6](https://arxiv.org/pdf/2602.14110v2#page=8) |
| Kunlun | 作者报告 Meta 主要广告模型部署后核心指标 +1.2%，指标名称、对照和实验设计未披露。 | 表 1 以完整 Kunlun 为对照。移除 Computation Skip 后训练 QPS 降 35%、单样本前向 FLOPs 增加 43.1%。B200 的 MFU 是单 GPU 测量。 [v3 表 1、§5.5](https://arxiv.org/pdf/2602.10016v3#page=10) · [附录 A.2](https://arxiv.org/pdf/2602.10016v3#page=13) |
| MTGR | 美团外卖 A/B 覆盖 2% 流量，对照为线上 UserTower-SIM。表 5 的大模型 PV_CTR +1.90%、UV_CTCVR +1.02%。引言另报 CTR +1.31%、转化量 +1.22%，论文未说明对应关系。 | 约 65 倍是单样本前向 FLOPs。推广后报告训练成本相当、推理成本下降 12%。8 张和 16 张 A100 是离线设置。 [v4 表 2](https://arxiv.org/pdf/2505.18654v4#page=6) · [§6.5、表 5](https://arxiv.org/pdf/2505.18654v4#page=7) |

本地双语构建各含 127 张活跃卡、6 个专题。准入审计 107 张达标、20 张豁免通过。FAQ 11,974 项、AI 导出 13,530 项、轮播校验和 15 套 JavaScript 测试通过。实际读回双语卡片、FAQ、Markdown、对比数据和更新日志，共核对 34 个本机地址。同步更新六张卡的问答及 14 条评测记录，保留原编号。

六张卡和复核后的 FAQ 随同一提交发布。中英文首页的本周动态提供六张卡的入口，更新日志记录公告和逐卡修订。

#### 正式全文复审 · 2026-12-24

前几轮待补的三份出版全文已按 DOI、会议和论文集页码核对。中英文卡片与 FAQ 同步修订。

| 系统 | 线上对照和分流 | 延迟口径与原文 |
|---|---|---|
| Unity | 较生产末级排序模型，独立使用 Pollen 时 VDD 观看时长 +2.76%、IFR +3.68%。第 4.1.2 节描述的基线是带 DCPP、DCN-v2 等组件的扩展版 DHEN。分流与时长未报告。Unity Encoder 广告结果的数字来自离线 NE。 | VDD 按基础设施预算调优，IFR 额外剪枝和调优。论文未给出延迟读数或预算数值。 [KDD 2026 正式全文 §4.1.2–4.1.5，第 8393–8395 页](https://doi.org/10.1145/3770855.3818505) |
| DPGR | 各轮 7 天，分别使用 15% 随机流量分桶。表 4 的三轮均以生产判别式双塔召回为对照，固定下游排序与融合。组间比例、分流单元和全量上线状态未报告。 | 表 5 同硬件、同高峰时段下，单意图与三意图召回平均延迟为 2.7 / 3.1 ms，P99 为 15.5 / 33.1 ms，CPU 使用率为 30.93% / 55.73%。附录称线上 A/B 未增加端到端延迟，未给出实测端到端读数。 [RecSys 2026 正式全文 §4.5、附录 B，第 208–210 页](https://doi.org/10.1145/3773078.3831742) |
| NextGen | 秒杀实验持续 14 天，划出 5% 流量，组间比例与分流单元未报告。第 4.4 节与生产 Sort-gen 在相同多样性约束下对比，GMV +18.85%。表 1 以 RULE 为基准，GMV +24.73%。图 2 对每日相对增益取均值，其中人均 GMV +18.25%，95% 区间为 +16.39% 至 +20.12%。统一候选规模为前 30 的比较见表 3，只做了离线评估。 | 同硬件下的平均重排推理延迟为 26 ms 对 24 ms，增加 2 ms。尾延迟、端到端延迟和具体硬件未报告。 [RecSys 2026 正式全文 §4.3.2、§4.4、§4.6、§4.7.3，第 1357–1359 页](https://doi.org/10.1145/3773078.3831881) |

双语构建各含 127 张活跃卡、6 个专题。准入审计 107 张达标、20 张豁免通过。FAQ 12,039 项、AI 导出 13,554 项及 15 套 JavaScript 测试通过。通过 22 个本机地址读回双语卡片、各 9 条 FAQ、更新日志、Markdown 和 JSON。评测更新 14 条并保留原编号，每张卡新增 1 条延迟问答。

#### 每周 10 卡复审 · 2026-12-24

从尚未用正式出版全文核表、且已有线上定量指标的活跃卡中选出 10 张。先查对照与分流，再核对训练和服务开销的测量范围。正式书目已确认，ACM 托管正文和 PDF 均未能直读。以下读数据所列作者全文，出版全文核对状态沿用原记录。

| 系统 | 线上对照与分流 | 训练或服务成本及原文 |
|---|---|---|
| HAP | 今日头条正式 A/B 对照为上一代生产预排序。550 个候选约占 30%，指每次请求的候选路由，60 天覆盖训练日志。分流和 A/B 时长未报告。 | 主试验的服务延迟与原模型相近，CPU 用量下降 6%。表 5 另做路由消融，HAP 和统一大模型为 203、225 ms，训练开销为 39.2、38.1 h·kcores。表 5 的成本变化均相对原现网。 [作者稿 v1 §4.4.2、表 5、§4.6](https://arxiv.org/html/2603.03770v1) · [WWW 正式书目](https://dblp.org/rec/conf/www/TongCZWPLL26.html) |
| Google Discover SDF | 区分四周的地区实验、禁用两个过滤器的两个月联合保留组，以及两年监测。两年投诉量下降 54.9% 相对期初，期间有模型更新与地区扩展。各组流量未报告。 | 2026 年第一季度，关系过滤节省 4.76% 的服务 CPU 与 TPU 小时，内在过滤另外节省 3.98%。论文未公布绝对服务延迟。 [作者稿 v1 §4.2–4.3](https://arxiv.org/html/2608.15780v1#S4.SS2) |
| 美团 SIF | 七天 5% 流量保留实验，对照为生产 HyFormer。表 5 按历史交互次数分组报结果，未交代各实验组的分流份额和单元。 | 8 张 A100 用于离线训练。图 2b 在 0.87 TFLOPs 的匹配设置下，SIF、HyFormer、OneTrans 的 CTR GAUC 分别为 0.7803、0.7715、0.7710。生产延迟和服务硬件未报告。 [作者稿 v3 §4.1、图 2、表 5](https://arxiv.org/html/2604.15650v3#S4) |
| Google RecEvolve | 仅入选模型与生产双塔做线上 A/B，用户满意度 +3.77%。表 1 的 NDCG@50 +19.9% 来自离线评估。产品名、分流与时长未披露。 | 约两天在分布式 TPU 集群的 5 个并行线程上完成 41 次实验，每次超过 3 小时。总 TPU 小时、Agent token 成本和线上推理成本未报告。 [作者稿 v1 §4–5.1、§5.7](https://arxiv.org/html/2609.01622v1#S5) |
| 快手 OneMall | 表 2 中 SASRec、TIGER 是同输入回放对照。表 3 的三个业务 A/B 未披露对照、分流或时长。2% 是 RL 训练采样。 | 第 4.2 节报告部署 0.5B-A0.1B 版。表 6 的 9.2 与 34.4 GFLOPs 是单样本计算量。表 1 的 HR@50 从 34.7% 升至 44.7%，即 10 个百分点。表 4 保留 GPM 原始读数。 [作者稿 v2 §4、表 1–6](https://arxiv.org/html/2601.21770v2#S4) |
| 淘宝 RecBot | 三个月首页 A/B 比较选项式负反馈与完整的自然语言指令体验。表 5 报告负反馈频率 −0.71%、GMV +1.40%。分流比例与单元未公布。论文未给出电商首页名称。 | 第 4.2 节在 8 张 A100 上对学生模型做 3 个 epoch 的 LoRA 优化。生产推理硬件、延迟和成本未披露。 [作者稿 v2 §4.2–4.3、表 5](https://arxiv.org/html/2509.21317v2#S4.SS3) |
| Spotify GLIDE | Spotify Home 按合格用户随机分组，21 天，每组约 2,000 万次曝光。只向实验组增加 GLIDE 候选源，两组共用下游节目排序模型。约 34% 指实验组推荐结果的来源占比。各组用户流量比例未报告。 | 最高 8 倍是相对初始服务配置、在同一延迟目标下的吞吐变化。绝对 QPS 和延迟未披露。 [作者稿 v1 §4.4.4、§5.3](https://arxiv.org/html/2603.17540v1#S5.SS3) · [Spotify Research](https://research.atspotify.com/2026/8/from-models-to-products-llms-for-recommendation-at-spotify-scale) |
| Spotify DJ 会话推荐 | 两周跨市场 A/B，约 1,500 万人为触达规模，分流比例与单元未公开。对照仅支持调整当前会话。 | 约 1,000 个样本的提示词自改进流程通常运行数小时。一次离线运行在人工优化的提示词之上得到 pass@1 相对提升 8%。生产延迟和成本未报告。 [作者稿 v1 §4.2–4.3](https://arxiv.org/html/2609.30297v1#S4.SS3) |
| 腾讯 HIT | 五天 A/B 的对照为 MVKE，下游决策流程相同。表 4、摘要和结论为 GMV +1.66%、ROI +1.55%，正文有一句将 +1.55% 写成 GMV。分流未披露。 | 35,000 QPS 是图 6 的服务门槛，比较对象包括普通双塔。业务试验的端到端时延、实际吞吐和硬件未报告。 [作者稿 v2 §5.5、表 4、图 6](https://arxiv.org/html/2505.19849v2#S5.SS5) |
| YouTube 自演化推荐 | 表 1 的 Gated Path 与表 2 的 Wide & Deep 是不同入口的上线实验，对照为各自已有模型。各实验流量和时长未披露。 | 8 倍是排序模型的训练提速。约 20,000 美元是研发实验流程半年的 LLM token 开销，另有随测试模型数增长的基础设施开销。生产推理成本未报告。 [作者稿 v3 表 1–2、§5.2、§5.5](https://arxiv.org/html/2602.10226v3#S5) |

本轮 10 张卡均有修订。每张新增 1 条围绕流量、对照或成本口径的双语 FAQ，旧有评测编号保留，更新 5 条评测记录并新增 10 条。本地双语构建各含 127 张活跃卡、6 个专题。准入审计 107 张达标、20 张豁免通过。FAQ 12,157 项、AI 导出 13,554 项及 15 套 JavaScript 测试通过。通过 50 个本机地址读回双语卡片、每种语言的 94 条问答、更新日志、Markdown、JSON 和对比页。

NAR4Rec、CQ-SID 与 GloRank 的后续复核见第 9 节。
