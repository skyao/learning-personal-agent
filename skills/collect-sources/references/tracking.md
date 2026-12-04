# 跟踪清单

## 什么算 Personal Agent

长期服务于一个人，理解其上下文，并能受托推进任务的智能体。个人生活与个人工作都在范围内。判断时看五个方面，不要求全部具备：

| 方面 | 问题 |
| --- | --- |
| 个人上下文 | 能否接入个人文件、邮件、日历等数据，保留跨会话的偏好与记忆 |
| 实际执行 | 能否操作应用、浏览器或电脑，交付结果或完成服务 |
| 持续运行 | 用户离开后能否继续工作，是否支持定时或事件触发 |
| 长期委托 | 能否持续跟进目标、处理变化，并在需要时主动联系用户 |
| 用户控制 | 权限、凭证、支付、对外通信与审计如何设计 |

纯编程助手、企业智能体开发平台、纯陪伴产品不在范围内。新产品是否纳入由用户决定。

## 关注重点

这份笔记分析的是 Personal Agent 的技术实现，以及围绕技术实现的产品形态和商业模式。筛选资料时，优先收能说明「它怎么工作、做成什么样、怎么收费和扩张」的内容。

## 不收的资料类型

- 法律类文档：服务条款、隐私政策、开发者或平台条款、隐私声明等，一律不收。帮助文档中引用条款的句子照常保留，链接保留。
- 没有实证的说法：个人在社交媒体或论坛上的说法（如「我的智能体擅自发了邮件」），一手帖子或证据取不到，只能看到聚合站、SEO 站的转述，且厂商未确认的，不收，也不建占位页（用户 2026-11-04 决定）。这一条不影响二手报道的收录：一手出处是可靠媒体、只是无法读取时，仍按 source-page.md 的「二手报道」规则收，填写 `basedOn`。
- 边缘资料：从已收资料中链接出去、只补充操作细节的子页面（如计费、取消订阅等通用帮助页），以及代码仓库子目录的 README，默认不收。确有新信息时在报告中列出，由用户决定。

## 音视频资料

播客、视频、演讲等音视频资料，只有在有官方文字稿（或节目页本身就是完整文字）时才收，按文字稿全文存档，`fidelity` 用「字幕整理」或「全文」。没有文字稿的不收，不自行转写音频。节目页只有导语和要点的，按节目页文字收，并在 `dateNote` 说明不含完整访谈。

## 占位

已知存在、但内容尚未发布或尚未取得的资料（如尚未举行的演讲、待补全的横评），可以先建「仅链接」页面占位，`date` 按已知信息填写并在 `dateNote` 说明，之后取得内容时补全。

## 模型资料的收录原则

这份笔记只关注 Personal Agent，不关注模型本身。模型发布、模型卡、基准评测等资料，只有在明确与 Personal Agent 相关时才收录，例如：

- 文章说明模型为 Personal Agent 做了优化，或专门用于驱动某个 Personal Agent 产品。
- 文章说明 Personal Agent 在运行时如何选择或切换模型，例如按任务类型、订阅档位或设备选用不同模型。

只介绍模型能力、跑分、开放权重、API 价格的文章不收，即使模型与某个 Personal Agent 同名或同属一家厂商。文章只顺带一句提到某个 Personal Agent 的，也不收，在本轮报告中列出，由用户判断。

所有产品都遵循这条原则；产品 skill 只能在此基础上列出具体判断，不能放宽。

## 跟踪的产品

每个产品的来源渠道、抓取方法、收录范围、已知问题和最后收集日期，写在该产品自己的 skill 中。收集某个产品时，先读它的 skill。

| 目录 | 产品 | 厂商 | 产品 skill |
| --- | --- | --- | --- |
| muse | Meta Muse | Meta | `skills/collect-muse/SKILL.md` |
| dots | OpenAI dots | OpenAI | `skills/collect-dots/SKILL.md` |
| claude-duet | Claude Duet | Anthropic | `skills/collect-claude-duet/SKILL.md` |
| grok-bot | Grok Bot | SpaceXAI（xAI），经 Cursor 交付 | `skills/collect-grok-bot/SKILL.md` |
| manus-cue | Manus Cue | Manus（Butterfly Effect） | `skills/collect-manus-cue/SKILL.md` |
| lingguang | 蚂蚁灵光（2.0 起） | 蚂蚁集团 | `skills/collect-lingguang/SKILL.md` |
| today | Today AI | 齐俊元创办的初创公司（汇翮智能 / TODAY AI PTE. LTD.） | `skills/collect-today/SKILL.md` |
| gemini-spark | Gemini Spark（2026-10 起称 Task） | Google | `skills/collect-gemini-spark/SKILL.md` |
| instinct | Instinct | Spear Street Technology（创始人 Noah Shinn） | `skills/collect-instinct/SKILL.md` |
| workbuddy | WorkBuddy | 腾讯（CodeBuddy 团队） | `skills/collect-workbuddy/SKILL.md` |
| microsoft-autopilot | Microsoft Autopilot（原 Scout） | 微软 | `skills/collect-microsoft-autopilot/SKILL.md` |
| poke | Poke | The Interaction Company of California（2026-07 起加入 Cognition） | `skills/collect-poke/SKILL.md` |

新增产品时：用户同意纳入后，按 [product-skill-template.md](product-skill-template.md) 新建 `skills/collect-<product>/SKILL.md`，在上表加一行，再按 section-templates.md 建目录。

## 已评估、未纳入的产品

暂不纳入、但继续观察的产品（Underdog、Wajo、Tab、腾讯 LightVela、Martin、Town，用户 2026-11-09 决定）列在笔记的观察列表页 `content/zh-cn/docs/watchlist.md`，不在下表中重复。发现观察列表里产品的新资料时，在报告中提一句，不建目录、不收资料。

用户判定不收的产品记在这里，避免重复评估。产品形态有重大变化时再重新判断。

| 产品 | 厂商 | 决定日期 | 原因 |
| --- | --- | --- | --- |
| Super-agent | DeepSeek（Harness 团队） | 2026-11-06 | 研发向的 Agent 架构设计与开源原型（dsh-superagent），面向代码仓库与团队，无个人上下文，非面向个人的产品 |
| 千问Go | 阿里 | 2026-11-06 | 用户决定不收。评估依据为国内综述（搜狐「2026中国个人AI智能体创新企业TOP10」）：内测中，能自动处理航班理赔、购物价保等事务；未查官方资料 |
| DuMate（百度搭子） | 百度 | 2026-11-06 | 用户决定不收。仅在综述（文学城 2026-10-23「个人智能体扎堆上线」）中出现名字，无细节；未查官方资料 |
| 豆包手机助手 | 字节跳动 × 努比亚 | 2026-11-06 | 用户决定不收。系统级手机助手，第一代工程样机 2025-12 上线（据文学城 2026-10-23 综述）；未查官方资料 |
| 豆包工作 | 字节跳动 | 2026-11-28 | 用户决定暂不纳入。AI 办公智能体，与 WorkBuddy 同类；出现在沃垠AI 的横评（industry，2026-11-18）中，标准版 68 元/月、9000 额度；未查官方资料 |
| OpenClaw 及云端托管版 | 开源项目；云端版来自阶跃、智谱、网易有道、月之暗面、字节等 | 2026-11-06 | 用户决定不收。开源本地 Agent 程序及各家 7×24 小时云端托管版，对接微信、飞书；厂商多、版本分散（据搜狐 TOP10 综述）；未查官方资料 |

## 行业综合（industry）

- 检索词：`personal AI agent comparison`、`AI agent tested`、`个人智能体 对比`、`个人智能体 评测`
- 收录条件：比较或评测两个及以上跟踪产品，或讨论 Personal Agent 整体的形态、架构与安全。
- 最后收集日期：2026-12-04（10:16 轮次：新收 2 篇——UseWhichTool 13 款 AI 助手对照（12-03，案头整理、57 个官方来源、三轮核对，含审批与训练政策及厂商页面自相矛盾处）、Futurum 三种智能体威胁模型分析（12-02，★，任务归属三分法、自家调查 N=929、个人智能体攻击面与治理）；原文更新 3 处——Forter 排名活页更新至 12-03 版（90 天末 19.2 倍→19.3 倍，scraper 75%→76%，ChatGPT 订单占比 26%→25%、均单 235 美元→234 美元，Grok 均单 286 美元→285 美元，旅行 514 美元→516 美元、实物 250 美元→249 美元、外卖 119 美元→120 美元）、BFCM 活页更新至 12-04 版（数字同版刷新，网络周 204 倍、旺季均单 224 美元未变）、Top5Apps 更新至 12-04 版（Tasks in Gemini 扩至 190 个国家与地区免费，Muse 覆盖扩至美国、加拿大与英国，排名与评分未变）；Toolcolumn 仅页面结构调整（工具表移至文前、新增 Plans compared 与相关指南），核查戳未变（Dots 12-03，Cue 仍 11-26），价格未变，不更新存档；Enterpret 仍为 Feedback Bench 1.1，Rework 仍为 11-03 版，MadRobot 仍为 Last checked 12-02；TechCrunch 短信合集 12/04 地址仍 404；DataDome 报告原站仍 403，Wayback 本轮查询时服务暂时离线、无法核查快照；评估并放弃 workinsiders 三产品对照（Dots 仍称仅 Pro、未反映 12-02 的 Plus 扩展，无署名）、aiformortals「What Is an AI Agent」（已收 10-06 三项实测的摘要加 12-02 价格快照，无新实测）、agentmsgr 三产品对照（事实核查于 11-12，窗口外）、dialogo 三产品审批对照（主体 11-25 案头对照、竞品厂商撰写）、talkwithtech 两产品对照（内容农场风、Dots 价格过时）、automationace 四产品对照（11-05，窗口外）、explainx 五款对照（SEO，多轮已放弃）、andrew.ooo 四产品对照（09-30，窗口外）、usage.incidental.site 单条 X 帖转载（非一手报道）；Secmunch 购物责任归属文 11-28 本轮两次站内检索均未返回，无法再次定位（同主题 talkory.ai 11-28 文已确认存在，是否为同一篇无法证实），仍只报告、不擅自决定；kblip Reddit 原帖仍未找到；today.ai/articles/ 仍 404；窗口外 Braintrust 10-12 三产品购物实测是否补收仍待决定；候选产品：Even v0.0.36-beta 12-01 仍为最新、TRAE Bao 2.0 仍为最新（本轮无新版），Kimi Work/AionClaw/Mentat/Notis/Pine/Miso/open-instinct 无新动态，usewhichtool 目录另见 n8n Nod（候选，已列）；观察列表：Underdog 新动态（Sigil Wen 发布邀请制本机智能体，27B 参数微调 Qwen3.8 27B、自研 Husky 推理引擎），Town 无新产品动态（Dealroom 10 月访谈回顾），LightVela 无新动态（OpenBeat 列出、无已跟踪发布），Wajo/Tab/Martin 无新动态）；2026-12-03（22:16 轮次：新收 2 篇——Secmunch 九款智能体比价（11-29，官方页面核查于 11-29，发表日比窗口起始日 11-30 早一天，本轮新发现、此前未评估，按 12-03 10:16 轮收 Medium 11-28 的先例收录）、Chase Keating 八款智能体分级（11-30，个人博客，评分卡与 11 月九起安全事件汇总）；Forter 排名活页无变化（仍为 12-02 版），BFCM 活页标注更新至 12-04、数字未变；Toolcolumn 实质更新——Dots 自 12-02 全球随 Plus 开放（含欧洲经济区、英国与瑞士），核查戳 Dots 刷新至 12-03，其余未变，价格未变，旧译文删除待重译；Enterpret 仍为 Feedback Bench 1.1，Rework 仍为 11-03 版，Top5Apps 仍为 12-01 版，TechCrunch 短信合集无新版（12/03、12/04 地址均 404，镜像均为 11-21 版），DataDome 报告仍为 12-01 版、无后续更新（原站现返回 403，Wayback 无快照）；评估并放弃 jxxy How I AI 九项任务中文详解（已收 Lenny 原文的衍生）、educba 五款入门指南（窗口外 11-25 更新、无跟踪产品实质讨论）、rywalker 全景（窗口外）、nbrain 三产品对照（窗口外）、pod.waveapp 与 podwire How I AI 播客摘要（已收 Lenny 原文的衍生）、byteherald 短信对照（TC 合集衍生，已判过）、zerospam 黑五二手汇总（DataDome 与 Akamai 的二手综合、无新一手数据）；Secmunch 购物责任归属文 11-28（窗口外两天，责任归属新主题）只报告、不擅自决定；kblip Reddit 原帖仍未找到；today.ai/articles/ 仍 404；窗口外 Braintrust 10-12 三产品购物实测是否补收仍待决定；候选产品：Even v0.0.36-beta 12-01 已确认（统一助手、重建记忆、接 Claude Code/Codex/Grok/OpenCode，编码色彩仍重）、TRAE Bao 2.0 于 11-30 发布（移动端交接、云电脑执行、定时回推）、Kimi Work 仍只见目录收录、新见 n8n Nod（11-10 开源个人智能体，研究预览）与 Mentat（WhatsApp 个人助手）待评估；观察列表：Town 12-01 Town for Business（上轮已记），LightVela 官方更新日志仍为 11 月，Underdog/Wajo/Tab/Martin 无新动态）；2026-12-03（10:16 轮次：新收 2 篇，★ 1 篇——MadRobot 四产品横评（12-02，Dots/Muse/Duet/Grok Bot 价格与地区对照加安全机制比较，Dots 进 Plus 与欧洲当天）；Medium 六任务对照（11-28，raghavendran_c，Grok Bot 25/30 vs Duet 16/30，★，经 RSS 取全文，原站 403、Wayback 无快照，Duet 未经确认创建定时任务）；Forter 两活页更新——排名活页更新至 12-02 版（90 天末 19.5 倍→19.2 倍，均单 240 美元→239 美元，Muse 支出占比 45%→46%，ChatGPT 支出占比 26%→25%、均单 236 美元→235 美元，Grok 均单 287 美元→286 美元，不足 50 美元订单 25%→26%，实物商品均单 251 美元→250 美元），BFCM 活页更新至 12-03 版（网络周 203 倍→204 倍，其余数字与排名活页同版刷新；旺季均单 224 美元、同期总量 117 亿美元、店面结账占比 81% 未变）；Toolcolumn 价格核查戳刷新至 12-02（Manus 12-03，Cue 仍 11-26），价格本身未变，工具表移至文前；Enterpret 仍为 Feedback Bench 1.1，Rework 仍为 11-03 版，Top5Apps 仍为 12-01 版，TechCrunch 短信合集无新版（12/02、12/03 地址均 404）；评估并放弃 aiformortals 两篇（Pat 实测的改写汇总，已收原文）、grokbotschool 与 thegrokbotguide 两产品对照（粉丝站案头复述、无实测）、jxxy Dots/Muse 视频梗概（二手视频解析、无文字稿，原视频 9-30 窗口外）、moderncreator Duet/Grok Bot 对照（窗口外 11-23）、bito.ai 编程智能体跑分（非 Personal Agent）、audiobrevity How I AI 梗概（已收 Lenny 原文的衍生）、Zoya 六产品对照（已收过）、paiddev 七款对照（窗口外 11-06）、Gray Swan 奖励作弊报道（仅见标题，模型基准、非 Personal Agent，未取全文）、Personal Agents Weekly 11-19 期（二手汇总、窗口外）；Medium 六任务对照终于取到全文（遗留解决）；kblip Reddit 原帖仍未找到（kblip.com 为 Reddit 聚合站，检索到的均为本地模型推理帖，无个人智能体对照帖）；today.ai/articles/ 仍 404（经 308 跳转至 /articles 后 404）；窗口外 Braintrust 10-12 三产品购物实测是否补收仍待决定；候选产品：Even（even.dev，12-01 发布 v0.0.36-beta：统一助手、重建记忆、接 Claude Code/Codex/Grok/OpenCode，编码智能体色彩较重，是否属 Personal Agent 待评估）；观察列表：Town 12-01 推出 Town for Business（团队版：暖介绍、数据可视化、共享例程、Town Sheriff 策略引擎与管理控制），LightVela 官方更新日志仍为 11 月，Underdog/Wajo/Tab/Martin 无新动态）；2026-12-02（22:16 轮次：新收 3 篇——DataDome 黑五完整报告（12-01，第三方安全厂商一手网络数据，Muse 占智能体流量 53%、结账 49%）；Top5Apps 五款横评 12 月更新（12-01，覆盖原页、旧译文删除待重译；Spark 更名 Tasks 六国免费、Dots Wallet 上线）；53ai 八款私人助理对照（12-01，社区案头综合，节选、末 30% 需登录）；Forter 两活页更新至 12-03 版（排名活页与 BFCM 活页数字同版刷新：90 天末订单量 18.2 倍→19.5 倍，近 7 天 Muse 51%→52%，90 天均单 239 美元→240 美元；网络周仍 203 倍、旺季均单 224 美元、同期总量 117 亿美元、店面结账占比 81% 未变）；本轮只处理研究员指定的 3 篇与 Forter 活页，未另做检索；判断问题：Top5Apps 研究员所称新增的 Muse Spark 1.3、Grok 4.7、Amazon 9-20 封禁 Muse、Confidential VM 在 11 月版中已有，12 月实质变化仅 Spark 更名免费、Dots Wallet 与新增 FAQ；任务所给排名活页地址实为 Forter 黑五统计页、非排名页，排名页仍为 ai-shopping-agents、数字与之相符；53ai 作者实为火龙果园长（页面有署名）；DataDome 发布日页面未标，按 PPC Land 与 ipregistry 所称完整报告 12 月 1 日发布填写）；2026-12-01（22:16 轮次：无新收；Forter 两活页更新——排名活页与 BFCM 活页数字同版刷新（网络周 202 倍→203 倍，90 天末 17.5 倍→18.2 倍，近 7 天 Muse 54%→51%、ChatGPT 20%→19%、Grok 19%→18%、Instinct 6%→10%，均单 238 美元→239 美元；排名活页页面标注的更新日期仍为 11-30，BFCM 活页更新至 12-02 版）；光锥灵光/Today 实测潮起网转载已补入已收页 altUrls；TechCrunch 短信合集无新版（12/01 地址 404；Pandora Labs 镜像内容为 11-21 版）；Enterpret 仍为 Feedback Bench 1.1，Rework 仍为 11-03 版，Toolcolumn 仍为 11-27 版，MarkTechPost 七款对照无变化；评估并放弃 bestpersonalagents 22 款排名（无署名编辑排名、无实测过程）、Anchor Terminal 54 款榜单（方法不透明、关键探针未运行）、agentsai.fyi 六款排名（窗口外 11-15）、agentskills.codes（自述未实测）、freeacademy 六款对照（429 取不到、案头整理）、byteherald 短信对照（TC 合集衍生，已判过）、signalsentry 消费智能体简报（二手汇总）、aiassistantlist Poke 替代（自家产品推广）、arahi.ai（自家产品排第一，已判过）、hostinger 七款横评（仅 Cue 在跟踪内，已判过）、DigitalOcean 三产品对照（窗口外 10-28）、Memeburn 三产品对照（窗口外）、geekchamp 三产品对照（BI 原文改写，已收原文）、ipregistry 黑五 IP 段文（非产品对照）；Ars Technica Ignite 原文已可直接取文（此前被屏蔽），内容只涉 Autopilot 单产品、不属 industry，留待 microsoft-autopilot 轮次判断；DataDome 黑五完整报告仍未发布（仅见 11-30 早期数据）；Medium 六任务对照仍取不到全文（Cloudflare 拦截、Wayback 无快照）；kblip Reddit 原帖仍未找到；today.ai/articles/ 仍 409；窗口外发现 Braintrust 10-12 三产品购物实测（Muse/Instinct/Dots，25 个购物请求），是否补收待决定；候选产品：TRAE Bao 2.0 于 11-30 发布（移动端交接、云电脑执行、定时任务回推）、Kimi Work 新见（本地运行、300 子智能体），OpenClaw 市场图未见 11-26 之后的新一期；观察列表：LightVela 官方更新日志仍为 11 月，Town 11-13 新增群聊 @Townie 汇总、11-16 获 Starfire Ventures 投资，Underdog Woof 已有独立 TTS 跑分（erogol），Wajo/Tab/Martin 无新动态）；2026-12-01（10:16 轮次：无新收；Forter 两活页更新——排名活页更新至 11-30 版（Muse 近 7 天 54%、90 天订单占比 48%、90 天末 16.0 倍→17.5 倍、ChatGPT 合并统计近 7 天 20%）；BFCM 活页数据刷新至 11 月 30 日（网络周 202 倍、均单 224 美元、总量 117 亿美元）；TechCrunch 短信合集无新版（12/01 地址 404）；Enterpret 仍为 Feedback Bench 1.1，Rework 仍为 11-03 版，Toolcolumn 仍为 11-27 版；评估并放弃 arahi.ai、dev.to 分词器跑分、fabric.so/remio.ai/simular.ai 自我推广、NotAnotherBench 等模型榜单；候选产品：OpenClaw Personal Agents Weekly 市场图新见一批名字（仅图片提及、无细节），是否逐个评估等 Sky 决定；观察列表：LightVela 11 月更新日志仍为上轮内容，Wajo/Tab/Martin/Town/Underdog 无新动态）；2026-11-30（22:16 轮次：新收 1 篇——Medium 七款智能体对照（11-29，mansi.more943，四款大厂 + OpenClaw/Hermes/Manus 同框架对照）；Forter BFCM 活页更新至 12-01 版（网络周 205 倍、均单 221 美元、总量 111 亿美元）；Forter 排名活页仍为 11-29 版无变化；Enterpret 仍为 Feedback Bench 1.1，Rework 仍为 11-03 版，Toolcolumn 仍为 11-27 版，TechCrunch 短信合集 11/30 地址 404、无新版；评估并放弃 botplaybooks 三产品对照（自家产品引流）、emergent.sh 三产品对照（SEO 案头）、byteherald 24 款短信智能体对照（TC 合集衍生）、dev.to 分词器跑分（纯模型）、vestra.ai 八款对照（自家推广）、Lightning Developer dev.to 扩充版与 Medium 版重复不收；候选产品：Hark 11-12 发布 Handoff²（厂商自测数据）、豆包小豆 11-24 邀请制公测、OpenBot 11-10 发布 1.0、Miso 仅见转载（Nox 的 Pebs 疑似同名不同产品待核实）、Pine 仅见工具站收录、Locul 无新动态；观察列表：LightVela 11 月更新日志新增会话搜索、归档、连接器 Beta 等，Wajo/Tab/Martin/Town/Underdog 无新动态）；2026-11-30（10:16 轮次：新收 5 篇 ★ 3 篇——BI 三智能体同题实测（10-22，★，原文付费墙，取 DNYUZ 完整转载）、micro1 PersonalAgentBench（10-28，★，6 智能体×20 题，任务完成与可信完成分开计分，日期取可证实的最晚日）、AIMultiple 九日定时任务实测（11-16，★，Dots/Grok Bot/Duet/Hermes，47 条新内容）、PlaceBench 地点题基准（11-18，150 题，Dots 92 分）、Assistant Benchmark 旅行报告（10-01，10 月报告，Miso 9.3 分居首）；Forter 两活页更新至 11-29 版（排名 90 天末 15.6 倍→16.0 倍、Muse 支出占比 45%→46%；BFCM 旺季均单 221 美元→217 美元、总量 85 亿美元→93 亿美元）；Enterpret 仍为 Feedback Bench 1.1 无变化，Rework 仍为 11-03 版无变化，Toolcolumn 仍为 11-27 版无变化，TechCrunch 短信合集无新版（11/29、11/30 地址均 404，11-21 版内容无变化）；评估并放弃 PersonalAgentEval 榜单（JS 动态页、无可存档全文）、personalagentbench.com（复刻品跑分、非真实产品，仅 2 款在跟踪内）、quidproquo 评测方法文（11-20，二手综述，所引 AIMultiple 已收原文）、raq.com 六产品对照（10-29，二手综述）、arahi.ai（11-19 更新，自家产品排第一的自我推广）、saner.ai（自家产品在列的自我推广）、dev.to 开源 9 款（无跟踪产品、作者推自家 Casama）、hostinger 七款横评（仅 Cue 在跟踪内）、wqu.guru（已收 Rework 文的转载）、geekchamp/macmyths 等 BI 改写（原文已收）、airosetta 等 WIRED 改写（原文已收）、maihao.ai（AI 合成综述，无一手实测）、bot.ski（10-03，窗口外）、semidiffusion（付费分析文，无新一手数据）、a16z B2A 第二篇已于 11-28 收过（Threads 今日转发非新文）；新判断：JS 动态榜单无可存档全文时不收，复刻品（replica）跑分不收；取文：BI 原文付费墙时取 DNYUZ 完整转载（与此前 WIRED 相同做法，entry-content 选择器抽取）；候选产品：Hark 再添两项基准成绩（micro1 第 2、PersonalAgentEval 第 4），Miso 新出现（Assistant Benchmark 旅行 9.3 分居首、TC 短信合集在列），Pine 仅见于复刻品榜单；观察列表：Underdog 11-05/06 发布 32MB 浏览器内语音模型 Woof（TechCrunch 11-06 报道），LightVela 11-11 更新日志已被 11-18 雷科技实测覆盖，Wajo/Tab/Martin/Town 无新动态）；2026-11-29（22:16 轮次：新收 1 篇——Toolcolumn 七款智能体套餐对照（10-22 发布、11-27 更新，案头整理、依据 25 个官方来源）；Forter BFCM 活页更新至 11-30 版（网络周 116 倍、均单 221 美元、总量 85 亿美元）；Forter 排名活页仍为 11-28 版无变化；TechCrunch 短信合集无新版（11/28 地址 404，11-21 版内容无实质变化）；评估并放弃 arahi.ai（自家产品排第一的自我推广）、spiritt.ai（同上）、aihot.news（疑似 AI 内容站改写，已判过）、polyhelper.ai（AI 生成榜单聚合）、dianapps 四产品对照（SEO 案头整理、无实测）、aitoptools 2027 实测文（无实测过程的观点文）、Medium 11-13 框架对照（窗口外、无实测）、hostinger 七款横评（仅 Cue 在跟踪内，已判过）、vestra.ai 两篇（自家推广、AI 起草、无实测）、10ex.ai 2026 发布年表（自家推广、事实有误）、rankagents Grok Bot alternatives（AI 辅助案头整理、无实测、主要为非跟踪产品）、obpai 十款排名（案头排名、数据可疑）、liamding 对照表（窗口外）；Zoya 三智能体实测与光锥智能灵光/Today 实测均已收过，不重复；候选产品新增小豆（豆包，字节跳动个人智能体，11 月下旬公测、可代打电话订座）、Locul、OpenBot，待 Sky 决定；另 grok-bot 用量额度提升（harness 成员 Sam Sokolin 11-26 X 帖，套餐 +11%、例程最多 +50%）仅见 X 帖与二手报道、未入更新日志，暂不收）；2026-11-29（10:16 轮次：新收 3 篇 ★ 2 篇——霞光AI实验室灵光/Today/Alice 同题实测（11-04，★，取网易号版，潮起网与 21 财经为转载）、MiuLifeBench 中国生活场景评测（11-24，★）、Timeline 六方案搭建指南（11-22，11-26 更新）；Lightning Developer 主动型智能体 dev.to 扩充版（11-03）替换已收 Medium 版（旧译文作废待重译）；Forter 两活页更新至 11-28/11-29 版；另评估并放弃掘金 AionClaw/WorkBuddy/Today 横评（11-28，厂商自述推广、Today 部分转述钛媒体实测）、dev.to 14 款技术指南（9-30 发布、AI-assisted）、Bruce Zhang 实测综述（11-23，二手综述）、guidetoartificialintelligence 对照（11-02，案头整理）、tokenrip 四产品对照（10-22，窗口外、自带推广）、hostinger 七款横评（仅 Cue 一款在跟踪内）、il.ly 沙箱基准与 dev.to 模型跑分两篇（非 Personal Agent）；えま Cue vs Muse 对照已于上轮收过，不重复；Enterpret、TechCrunch 短信合集未见新版本）；2026-11-28（22:16 轮次：新收 11 篇 ★ 3 篇——a16z B2A 经济第二篇（11-23，★）、tmtpost 灵光 vs Today 实测（11-03，★）、Zoya 六产品同题实测（11-13，★，转入）、AI Engineer Insights 九款对照（11-25）、Offhand 五款对照（11-28）、MarkTechPost 七款对照（11-22，Itsthecoin 转载全文）、163.com 中国版 Muse 访谈（11-01）、新浪财经 PA 中国时间（11-28）、wiredwisdomcoin Dots vs Tasks 实测（11-24）、36kr ICT 卖铲子（10-23）、えま Cue vs Muse 对照（11-27）；Forter 两活页更新至 11-27/11-29 版，Enterpret 新 slug 补 altUrls；Lightning Developer Medium 篇与已收页重复不收，其 dev.to 扩充版（11-04）待下轮决定）；2026-11-28（10:16 轮次：新收 Rework 九款常驻型个人智能体横评 11-03（补收）；TechCrunch 短信合集更新至 11-21 版（新增 Haven、去掉 Ollie，旧译文作废待重译）；评估 arahi.ai 两篇横评（自家产品排第一的自我推广，不收）、edtechniti ShellBench 解读（已收论文的二手解读，不收）、aihot.news 七款横评（疑似 AI 内容站改写，不收）、uniCloud 客户端渲染横评（非个人智能体，不收））；2026-11-27（22:16 轮次：收 OpenClaw ShellBench 11-24（100 个日常任务基准，Muse Wonder Full 47.4%）；另评估 Retailgentic BFCM 追踪更新与 Adobe 快讯，均不收）；2026-11-26（10:16 轮次：收 Forter 六款购物智能体排名 11-21（活页，11-25 更新）；另评估 emma 多智能体趋势散论 11-26，不收（无一手材料））；2026-11-25（22:16 轮次：无新收；评估 getautomata Muse vs Grok Bot 对照 11-19，不收（窗口外、案头对照、无实测））；2026-11-24（22:16 轮次：无新收；评估 wetheflywheel 五产品对照 11-05、spiritt.ai 个人智能体指南、dev.to 模型跑分对照，均不收）；2026-11-24（10:16 轮次：收 muleai Poppy 1.0 解读 11-20 与美联航源站禁令解读 11-12 回填）；2026-11-23（22:16 轮次：收 a16z B2A 经济长文，发表 11-10）；2026-11-17（22:16 轮次：收 allthingsmuse 六款智能体用量上限对照 11-15）；2026-11-15（收 Decagon Hertz 试点公告 11-13、JTS Poppy 文件实地核查 11-14）；2026-11-13（收 Sierra Poppy 1.0 发布、Sierra 协议首次发布回填、Substack PAP 深挖回填；另移出图灵米洛伊「DeepSeek 超级智能体」一文（2026-11-03）：主要讲 DeepSeek，跟踪产品只被罗列，用户决定不再收录）；2026-11-12（收 TechCrunch 9-17 电话代打首报回填与 allthingsmuse Shop Pay 店外结账 10-31 回填）；2026-11-11（收 Skift 温德姆向 AI 订房智能体开放库存 10-22，节选）；2026-11-10（收 TechCrunch「Uber 称几乎没人用 AI 智能体叫车」11-04；ryandoser 四产品对比不收，见 collect-grok-bot；同日第五批用户发来的公众号文章 17 篇，收 13 篇：特工宇宙、极客公园、硬氪、InfoQ、潜在工作室Tech、蒙莱特、财经网科技、施言AI、热带草、腾讯科技、海外独角兽、西奥不是费勒斯、阿言er；另 4 篇已收过——36氪Pro、Datawhale、特工宇宙「前 Manus 成员创业」、AI应用与大模型；第六批 10 篇收 7 篇：AI问消、多略功导、Archieli、鸿煊的学习笔记 2 篇、雷科技、七牛开发者，另 3 篇已收过——鲸选AI、有味道的黑咖啡、大数据分析与应用）；2026-11-09（收集 Poke 时补收 TechCrunch 短信类智能体合集 2026-10-24，涉及 Poke 与 Instinct，取自 Wayback 快照）；2026-11-07（本轮补收 Top5Apps 五款个人智能体横评，更新 2026-11-01）；2026-11-06（本轮补收 Enterpret 12 款智能体用户排名，2026-11-03；对照旧笔记补收 ChatPRD 四款智能体九项任务对比、iThome 五款主动型 Agent 比较；本轮补收 DataCamp 10-27 横评、Medium 11-03 六产品横评（仅链接）；本轮补收 freistyle 六产品横评、老张入门成本对比、Kunal 收件箱实测（仅链接））；2026-11-05（9 篇「仅链接」占位已补抓原文，CNBC 2026-10-31 仍取不到；新收 Tom's Guide、Engadget 对比文）；同日另收用户发来的微信公众号文章 4 篇（36氪Pro、灵螺创新、易论AI、AI故事计划），以及中金点睛、特工宇宙、量子位 3 篇，Datawhale、图灵米洛伊、机器之心、AI产品阿颖、AI应用与大模型、明义价值观、甲子光年 7 篇；再收 Z Finance、小王AI课、飞雪谈AI、有味道的黑咖啡、大语言模型、AI站姐 6 篇；第四批 15 篇（程序员鱼皮、AGENT2048、阿里技术、K姐研究社、鲸选AI、生活有变量、周某人随笔、AI新榜、AIX财经、潮涌AI、AppGrowing、PM九筒、湾区OPC指南、奈势AI、大数据分析与应用）
