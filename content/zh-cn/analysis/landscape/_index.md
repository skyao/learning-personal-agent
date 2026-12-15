---
title: "行业格局"
linkTitle: "行业格局"
weight: 130
analyzedAt: 2026-12-15
products: [muse, dots, claude-duet, grok-bot, manus-cue, lingguang, today, gemini-spark, instinct, workbuddy, microsoft-autopilot, poke]
description: >
  截至 2026-12-15 的资料，个人智能体的参与者分大厂、模型公司、创业公司三类，2026 年 8 月至 11 月集中发布，12 月转入扩张与转正（Claude Duet 结束研究预览，Muse 进欧盟与亚太多地，Dots 下放 Plus）。底层做法几乎相同，分歧在从哪个入口切入、借谁的数据和服务。海外服务分散、接口较开放，独立 App 和模型公司能靠云端浏览器与连接器办事；国内服务集中在超级 App，豆包手机助手被 155 款应用拒绝、42 号文改为「默认禁止、显式同意」，大厂各在自家生态里做，并把个人与办公两条线的团队合并。平台之间拦截与开放并存：亚马逊、银行封堵外部智能体，Shopify、沃尔玛、温德姆开门；12-14 起 WhatsApp 在多数国家移出第三方通用助手，英国 CMA、以色列竞争管理局介入，入口之争第一次引来竞争执法。Poppy、ACP、UCP 等协议争当接入标准，OpenAI、微软等联名呼吁上下文互通但把记忆留在平台内。资本集中在 Instinct 等少数公司，收购与回购已经出现；多数作者认为通用个人智能体是大厂的战场，创业公司的空间在跨平台的中立位置、垂直场景和服务层。
---

## 概要

- **参与者分三类，起点各不相同。** AIX财经的划分最常被沿用：大厂（Meta、Google、微软，国内的阿里、蚂蚁、腾讯、字节）从用户和支付出发，模型公司（OpenAI、Anthropic、xAI）从模型和工具连接出发，创业公司（Instinct、Today、Manus、Poke 等）从产品设计和具体场景出发（[AIX财经：共识还是泡沫]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})）。本笔记跟踪的 12 个产品里，大厂 5 个、模型公司 3 个、创业公司 4 个（其中 Poke 已被 Cognition 收购）。12 月的第三方划分多加了一类「企业级」：Google 的 Gemini Minis 与 Microsoft Autopilot 跑在企业租户里、让智能体有自己的企业账号（[维络曲线：个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})）。
- **底层几乎同一张图纸，分歧在先让哪一块干活。** 云端电脑、长期记忆、连接应用的接口、敏感操作审批，各家都有；多位作者认为能不能做出来已不是门槛，有从业者称同类产品三个月左右就能复刻（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})、[AIX财经：共识还是泡沫]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})、[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）。真正的差别是从哪个入口建立关系、借谁的数据和服务：Muse 借 Meta 的社交与商品目录，Dots 住在 ChatGPT 里，Gemini Spark 借 Google 账户，灵光站在支付宝旁边，Instinct、Poke 住在消息应用里，Manus Cue 给智能体发独立身份。
- **2026 年 8 月至 11 月集中发布，前面有开源项目铺路。** 2025 年的 Manus 和 2026 年初爆火的 OpenClaw 先证明了需求，随后 Grok Bot（8-11）、Muse（9-08）、Cue（9-28）、Dots（9-29）、Claude Duet（10-21）、灵光 2.0（10-27）、Autopilot（11-17 Ignite）接连推出，国内的千问Go!、小豆、小微、小元在 10 月至 11 月跟进。12 月转入扩张与转正：Dots 12-02 下放到 Plus，Muse 12-07 进欧盟、12-10 进韩国、台湾、香港等地，Claude Duet 12-10 结束研究预览（见[时间线](#时间线从开源项目到大厂集中发布)）。
- **海外与国内走成两条路。** 海外服务分散在各家网站，邮件、日历等接口较开放，独立 App 和模型公司可以靠连接器和云端浏览器办事；国内的支付、生活服务和社交集中在少数超级 App，2026 年 10 月有 155 款应用拒绝豆包手机助手的屏幕自动化操作，工信部 42 号文又把手机智能体调用应用改为须经应用方同意。国内大厂因此各在自家生态里做「在围墙内做管家」，跨平台的独立产品在国内几乎只剩办公一侧可做；腾讯、字节、阿里同时押个人与办公两条线，下半年先后合并相关团队（[腾讯字节阿里争个人智能体]({{< relref "/docs/industry/sources/media/2026-12-05-techstar-office-agent-personal-agent" >}})）（[Muse 入口与伪命题]({{< relref "/docs/industry/sources/media/2026-10-14-muse-china-false-proposition" >}})、[Agent 遭集体拉黑]({{< relref "/docs/industry/sources/media/2026-10-21-36kr-agents-blocked" >}})、[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})、[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）。
- **平台之间拦截与开放并存。** 亚马逊 9 月封堵 Muse，航司、银行陆续限制外部智能体；Shopify 把 Shop Pay 结账放进 Muse、Claude Duet、Grok Bot、Instinct，沃尔玛、温德姆、Hertz 开出专门通道。接入标准有 Meta 与 Sierra 牵头的 Poppy（11-13 发布 1.0，设计伙伴超过 100 家）、OpenAI 与 Stripe 的 ACP、Google 的 UCP 和 AP2，彼此有重叠，不是泾渭分明的阵营（[Poppy 1.0 发布]({{< relref "/docs/industry/sources/community/2026-11-13-releasing-personal-agent-protocol-1-0" >}})、[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})）。12-07 OpenAI、微软、英伟达、Notion 联名呼吁智能体上下文互通，但写明记忆与对话历史可以留在平台内（[智能体上下文互通]({{< relref "/docs/industry/sources/official/2026-12-07-interoperable-context-open-letter" >}})）。
- **宿主平台自己关门，竞争执法第一次介入。** Meta 自 2026-01-15 起禁止通用 AI 助手使用 WhatsApp Business API，12-14 起在欧洲、巴西、土耳其以外移出 Instinct 等第三方助手，同时让自家 Muse 在 WhatsApp 上突出可得；英国 CMA 12-09 依竞争法立案，以色列竞争管理局 12-13 申请临时禁令，欧盟此前已用临时措施保住欧洲的接入（[英国 CMA 立案调查]({{< relref "/docs/muse/sources/media/2026-12-09-uk-cma-whatsapp-rival-agents" >}})、[WhatsApp 下线竞品智能体]({{< relref "/docs/industry/sources/media/2026-12-13-notebookcheck-whatsapp-rival-agents" >}})、[以色列拟申请临时禁令]({{< relref "/docs/instinct/sources/media/2026-12-13-ctech-israel-whatsapp-injunction" >}})）。银行一侧，新加坡 OCBC、渣打 12 月封堵外部智能体，新加坡金管局则准备制定「了解你的智能体」协议、为智能体开专用通道（[海峡时报：OCBC 封堵智能体]({{< relref "/docs/muse/sources/media/2026-12-06-straits-times-ocbc-blocks-ai-agents" >}})、[海峡时报：金管局局长提醒]({{< relref "/docs/industry/sources/media/2026-11-19-straits-times-mas-chief-agent-credentials" >}})）。
- **资本集中、整合已经开始。** Instinct 五个月内估值升到 100 亿美元，Cognition 收购 Poke，Meta 收购 Manus 被中国监管叫停后 Manus 回购恢复独立，腾讯、蚂蚁同时出现在 Today 的投资方名单上（[潮涌AI：全球 Top15]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}})、[王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}})）。估值与收入的对照见[商业与规模]({{< relref "/analysis/business" >}})。
- **大厂做个人智能体首先是防守，创业公司的空间有争议。** 多篇分析认为大厂要守的是与用户的直接关系和选择服务的过程，不只是单笔订单（[生活有变量：大厂的防守战]({{< relref "/docs/industry/sources/community/2026-10-30-shenghuoyoubianliang-big-tech-defense" >}})、[AGENT2048：中国为何安静]({{< relref "/docs/industry/sources/community/2026-10-14-agent2048-china-quiet" >}})）。不少作者和投资人认为通用个人智能体是大厂的战场，创业公司的机会在跨平台的中立位置、垂直场景、为智能体提供服务的一层；也有人认为个人智能未必赢家通吃；12 月极客公园大会上的创业者与投资人也分成两派，有人认为中立公司能把互不妥协的大厂连起来，有人认为没人杀出来时最后大概率一家通用 PA 独大（[平平平松：极客公园 PA 实录]({{< relref "/docs/industry/sources/community/2026-12-08-geekpark-2027-personal-ai-notes" >}})、[中金：消费级 AI 的破晓时分]({{< relref "/docs/industry/sources/community/2026-11-04-cicc-personal-agent-outlook" >}})、[王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}})、[极客公园：创业者的机会]({{< relref "/docs/industry/sources/media/2026-11-09-geekpark-startup-chance" >}})、[甲子光年：是不是好生意]({{< relref "/docs/industry/sources/media/2026-10-26-jazzyear-personal-agent-business" >}})）。

## 各家做法对照

| 产品 | 厂商与类型 | 切入点 | 优势来源 | 主要合作与冲突 | 详见 |
| --- | --- | --- | --- | --- | --- |
| Muse | Meta，大厂 | 独立 App 加 WhatsApp、Instagram、Messenger、Facebook，日常差事与购物；12 月在澳大利亚推出小企业版 | 社交关系与分发、商品目录、自有模型、专用硬件 Muse Charm | 亚马逊封堵，新加坡 OCBC 封堵；英国 CMA 12-09 就其在 WhatsApp 上的突出位置与封堵竞品立案；与 Sierra 牵头 Poppy；Stripe Link、Shop Pay、沃尔玛、温德姆、Hertz、DoorDash、trivago、Polestar 接入 | [Muse 总览]({{< relref "/docs/muse/analysis" >}}) |
| Dots | OpenAI，模型公司 | ChatGPT 内的常驻智能体，偏工作与长期职责；12 月 ChatGPT 手机应用改版以 Dots 为中心 | ChatGPT 的用户与付费基础、模型、插件生态 | 与微软 Agent 365 集成；ACP 与 Stripe 共建；Poppy 10-09 的新增设计伙伴；淘宝在云端浏览器里拦截；Brockman 12-08 以模型更强回应 Muse 免费 | [Dots 总览]({{< relref "/docs/dots/analysis" >}}) |
| Claude Duet | Anthropic，模型公司 | 独立 App，「面向工作的主动式 AI 智能体」，专业人士与小企业主；12-10 结束研究预览，可从 Duet 启动 Claude Code 会话 | 模型与工具连接、Claude 套餐用户 | Stripe Link、Shop Pay 首批接入 | [Claude Duet 总览]({{< relref "/docs/claude-duet/analysis" >}}) |
| Grok Bot | xAI（SpaceXAI）与 Cursor（同属 SpaceX，12-10 起文档改称 Grok Build），模型公司 | 一队 Bot、团队协作，与 X 平台绑定 | Cursor 账户与云计算机、X 平台 | 10-07 起按任务选后端模型并采用 Claude Opus 5.5；Shop Pay 首批 | [Grok Bot 总览]({{< relref "/docs/grok-bot/analysis" >}}) |
| Manus Cue | Manus，创业公司 | 给每个智能体独立的邮箱、电话、钱包和电脑；发布前两周才从 Manus 拆出，专注个人生活 | Manus 的云端基础设施 | Meta 收购被叫停后恢复独立，腾讯成为最大股东；官方称国内产品在组队开发 | [Manus Cue 总览]({{< relref "/docs/manus-cue/analysis" >}}) |
| 灵光 | 蚂蚁，国内大厂 | 原 App 升级的「事务管理者」；12-08 起与阿宝合并为新的灵光团队 | 支付宝旁的支付、信任与生活服务（12 月接入支付宝 AI付与商家小程序直连） | 微信、抖音、美团等基本未向它开放 | [灵光总览]({{< relref "/docs/lingguang/analysis" >}}) |
| Today | Today AI，创业公司 | 独立 App，记忆与主动 | 团队的产品经验 | 投资方含腾讯、蚂蚁，但微信、淘宝都不向它开放 | [Today 总览]({{< relref "/docs/today/analysis" >}}) |
| Gemini Spark | Google，大厂 | Gemini 内的 Task 模式，11-17 起免费，12-02 扩大到 190 个国家和地区；企业侧另有 12-09 的 Gemini Minis | Google 账户里的邮件、日历、支付卡 | 主导 UCP 与 AP2 | [Gemini Spark 总览]({{< relref "/docs/gemini-spark/analysis" >}}) |
| Instinct | Instinct，创业公司 | 住在短信、iMessage 等消息应用里；12 月加 Google Messages、Signal、Telegram 与自有 App | 交易网络的设想、独立身份 | Poppy 共同开发伙伴；温德姆开放库存、DoorDash 合作；12-14 起在多数国家被移出 WhatsApp，以色列竞争管理局为它申请临时禁令；与 Google 分发合作 | [Instinct 总览]({{< relref "/docs/instinct/analysis" >}}) |
| WorkBuddy | 腾讯，国内大厂 | 桌面工作台，办公 | 腾讯办公生态，Buddy One 的执行层 | 在拒绝豆包手机助手的腾讯系应用之列；12 月接入 Flyme AIOS、雷鸟眼镜与鸿蒙；与千问办公、豆包工作在办公线竞争 | [WorkBuddy 总览]({{< relref "/docs/workbuddy/analysis" >}}) |
| Microsoft Autopilot | 微软，大厂 | Microsoft 365 企业租户 | 企业身份（Entra Agent ID）与 Microsoft 365 数据 | 原型来自开源 OpenClaw；与 Dots、Grok Bot 在 Teams 里竞争 | [Microsoft Autopilot 总览]({{< relref "/docs/microsoft-autopilot/analysis" >}}) |
| Poke | The Interaction Company，2026-07 被 Cognition 收购 | 住在 iMessage、短信里 | 多模型、苹果商务消息资格 | Apple Messages for Business 首个获批的 AI 智能体 | [Poke 总览]({{< relref "/docs/poke/analysis" >}}) |

表中的厂商关系与合作出自本页引用的 industry 资料和各产品总览；切入点、优势来源是各家资料与第三方分析的归纳。

## 参与者与路线：几种划分方式

各家资料对这批产品的划分口径不同，按什么维度分，决定了谁和谁算对手：

| 资料 | 划分维度 | 分组 |
| --- | --- | --- |
| [AIX财经：共识还是泡沫]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}}) | 参与者类型 | 大厂（Muse、千问Go!、小微、LightVela、Spell）、大模型公司（Dots、Duet、Grok Bot）、创业公司（Cue、Today AI、Instinct 等） |
| [中金：消费级 AI 的破晓时分]({{< relref "/docs/industry/sources/community/2026-11-04-cicc-personal-agent-outlook" >}}) | 资源基础 | 平台型（Muse、Gemini Spark、Dots）与独立型（Instinct、Cue） |
| [小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}}) | 产品形态 | 个人 App（Muse、Duet）、进工作群（Dots、Grok Bot、Autopilot）、嵌在超级 App 里（千问Go!、小豆）、创业公司独立产品（Cue、Today） |
| [鸿煊：PA 到底新在哪]({{< relref "/docs/industry/sources/community/2026-11-06-hongxuan-what-is-new" >}}) | 身份与连接从哪来 | 独立邮箱电话支付（Cue、Fo）、接入现有生态（Dots、Muse、Spark）、多智能体协作（Grok Bot、Manus）、用户自持自部署（OpenClaw） |
| [九款个人智能体横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}})、[七款智能体对照]({{< relref "/docs/industry/sources/community/2026-11-29-grok-bot-muse-openclaw-dots-best-ai-agent" >}}) | 运行在谁的电脑上 | 本地自托管（OpenClaw、Hermes Agent）、厂商托管云（Dots、Gemini Spark、Muse、Grok Bot、Duet、Manus）、混合（Cowork、Perplexity）、文本优先（Poke、Lindy） |
| [具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}}) | 切口 | 狭义个人智能体（生活助手）、手机 Agent（系统级权限）、广义个人智能体（多 Bot 分工，偏工作）、通用 Agent（编程、研究、办公） |
| [财经网科技：大厂比拼事务管理]({{< relref "/docs/industry/sources/media/2026-11-06-caijingwang-transaction-management" >}}) | 竞争路线 | 匿名受访者：国际企业沿独立云端、操作系统、应用生态三条路线；国内企业依托既有超级应用和终端体系 |
| [十五款个人助理对照]({{< relref "/docs/industry/sources/community/2026-10-03-15-personal-assistants-openassistant" >}}) | 承担的工作 | 个人生活事务、独立身份智能体、桌面知识工作、专业助手、自托管、大平台常驻智能体、涉及他人的工作 |
| [Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}}) | 入口与生态依附 | 生态原生（Gemini Spark、灵光、小微）、独立代理（Muse、Dots、Cue、Instinct）、身份优先（Cue） |
| [构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}}) | 面向谁 | 消费级个人智能体（Muse、Instinct）、职场队友（Claude Duet、Dots、Grok Bot），另有 OpenClaw 与垂直企业智能体 |
| [维络曲线：个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}}) | 谁管、用谁的身份 | 云端代管的个人代理人（Muse、Dots、Duet、Grok Bot、Gemini Tasks，用用户账号）、企业级（Gemini Minis、Autopilot，由 IT 管理、有自己的企业账号）、开源自架（Hermes Agent、OpenClaw） |
| [史旺基九款代理比較]({{< relref "/docs/industry/sources/community/2026-12-10-swanky-personal-agents-compared" >}}) | 工作在谁的电脑上做 | 厂商给一台云端电脑（Muse、Dots、Grok Bot）、长在已订阅的助理里（Gemini Spark、Claude Cowork、Copilot Tasks）、自架（OpenClaw、Hermes Agent）、住在消息 App 里（Poke） |
| [数据经济评论：PA 与 MyData]({{< relref "/docs/industry/sources/community/2026-12-13-personal-agent-mydata-sovereignty" >}}) | 竞争层次 | 大厂平台型（Meta、OpenAI、Google 与国内四家）、独立创业公司（Instinct 等）、开源与本地优先（OpenClaw、Hermes、LobsterAI） |
| [六款购物智能体排名]({{< relref "/docs/industry/sources/media/2026-11-21-forter-ai-shopping-agents-ranked" >}}) | 怎么结账 | 爬取型（Muse、Instinct、Grok、Claude Duet，像购物者一样操作商店页面）、协议型（ChatGPT 的 ACP、Google 的 UCP），ChatGPT 两者兼有 |
| [Muse 平台守卫战]({{< relref "/docs/industry/sources/media/2026-12-10-muse-platform-guard-wars" >}}) | 控制哪一层 | 「雲端無頭瀏覽器」（Meta、OpenAI）对「作業系統底層控制權」（苹果、Google、豆包手机） |

几种划分的共同点是：把借已有平台与自立门户分开。差别在于怎么看模型公司：AIX财经把 OpenAI、Anthropic、xAI 单列一类，中金把 Dots 与 Muse、Spark 同归平台型。按入口看，Dots 依托 ChatGPT 的用户基础，与大厂的做法接近；Claude Duet 没有可借的消费入口，靠付费订阅和候补名单获客（[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})）。

12 月的划分有两个新变化。一是企业级单列一类：维络曲线把 12-09 推出预览的 Gemini Minis 与 Autopilot 归为企业级，理由是智能体有自己的企业账号、由 IT 管理，出错时记录上不是用户本人；个人云端五款都还用用户账号（[维络曲线：个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})）。二是同一款产品在不同划分里位置不同：Cue 在深度调研里既是独立代理又是唯一的「身份优先」，Duet 在 LangChain 白皮书里是职场队友、在 Forter 的订单数据里是爬取型。12 月的选型建议因此大多先问已经在用什么：已付费 ChatGPT 选 Dots、已付费 Claude 选 Duet、事情在 Google 里选 Gemini（[六款智能体接管一天]({{< relref "/docs/industry/sources/media/2026-12-06-six-agents-run-your-day" >}})、[史旺基九款代理比較]({{< relref "/docs/industry/sources/community/2026-12-10-swanky-personal-agents-compared" >}})、[十款常驻智能体对照]({{< relref "/docs/industry/sources/community/2026-12-03-beyond-chatbot-always-on-agents" >}})）。

AIX财经认为，三家模型公司都侧重工作场景，原因是工作软件多开放接口、模型公司的工具连接能力用得上，而订餐、出行、购物的入口和支付握在平台手里（[AIX财经：共识还是泡沫]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})）。UC Today 指出，只有 Anthropic 为 Duet 点名了客户，而且都是小企业（[UC Today 11-18]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}})）。

## 共用一张图纸，分歧在入口

多位作者指出这批产品在架构上高度相似：

- 小易称这一批产品「几乎出自同一张图纸」：云电脑、长期记忆、连接各应用的接口、敏感操作审批（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）。
- Mansi More 对七款产品的观察是，四家大厂的产品外壳之下相似：智能体在云端机器上工作，登录但不看密码，付款或发送可留待批准，严格程度不同（[七款智能体对照]({{< relref "/docs/industry/sources/community/2026-11-29-grok-bot-muse-openclaw-dots-best-ai-agent" >}})）。
- 具体深刻认为，底层的弹性沙箱、分层记忆和持续运行框架正在趋同为通用基建，差距只能在产品层拉开：交互习惯，以及打通工具与生态（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）。
- Swanky 对九款产品的对照称「差最多的不是聰不聰明」，而是在哪里跑、动手前问不问、怎么计费、要交出多少账号（[史旺基九款代理比較]({{< relref "/docs/industry/sources/community/2026-12-10-swanky-personal-agents-compared" >}})）；Beyond the Chatbot 简报的结论是常驻成为基线、记忆成为差异点（[十款常驻智能体对照]({{< relref "/docs/industry/sources/community/2026-12-03-beyond-chatbot-always-on-agents" >}})）。
- 中金在风险提示中写明「当前产品功能与交互体验较为接近」（[中金：消费级 AI 的破晓时分]({{< relref "/docs/industry/sources/community/2026-11-04-cicc-personal-agent-outlook" >}})）；AIX财经援引从业者称同类产品三个月左右可以复刻（[AIX财经：共识还是泡沫]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})）。

分歧落在入口与数据上。小易的说法是，选个人智能体先看想交出去的事在哪里发生，邮件、订单、工作群不会频繁换地方，形态由事情所在地决定（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）；他还指出执行路径的顺序由母公司的家底决定：千问背后有淘宝、UC，接口多、云电脑兜底，美国几家要办的事落在别人的网站上、没有接口，云电脑更靠前。一位匿名受访者把各家的底牌概括为：Meta 有社交触点，Google 有邮箱与搜索，苹果有终端和操作系统，OpenAI 靠通用模型、云端运行环境和连接器；国内阿里与蚂蚁接近交易和支付，腾讯接近社交与办公，华为控制操作系统入口，字节着力于手机界面与跨应用执行（[财经网科技：大厂比拼事务管理]({{< relref "/docs/industry/sources/media/2026-11-06-caijingwang-transaction-management" >}})）。

这也是各产品主题页反复出现的结论：连接器多继承宿主生态（[连接器]({{< relref "/analysis/connectors" >}})），隐私规则沿用宿主账户（[隐私]({{< relref "/analysis/privacy" >}})），开放范围跟着宿主订阅走（[开放与价格]({{< relref "/analysis/access-pricing" >}})）。

## 时间线：从开源项目到大厂集中发布

| 时间 | 事件 | 资料 |
| --- | --- | --- |
| 2025-03 | Manus 首发，云端任务执行器成为上一代代表 | [鸿煊：PA 到底新在哪]({{< relref "/docs/industry/sources/community/2026-11-06-hongxuan-what-is-new" >}}) |
| 2025-11 | OpenClaw 的前身出现（11-25 起名 Clawd）；2026-01 Anthropic 以商标为由来信要求改名，01-27 改称 Moltbot，01-30 定名 OpenClaw；三个月内 GitHub 星标 24 万，国内称「小龙虾」 | [OpenClaw 的来历]({{< relref "/docs/industry/sources/official/2026-10-14-openclaw-lore" >}})、[阿言er：产品形态到技术架构]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})、[ICT 厂商先赚到钱]({{< relref "/docs/industry/sources/media/2026-10-23-ict-vendors-profit-agent-wave-36kr" >}}) |
| 2025-12 | 豆包手机助手技术预览上线，微信出现登录异常、多家银行 App 触发风控 | [AI故事计划：二线厂更着急]({{< relref "/docs/industry/sources/media/2026-11-05-aigushijihua-second-tier-personal-agent" >}}) |
| 2025-12-29 | Manus 发布加入 Meta 的公告；2026-04 中国监管禁止这笔投资；2026-09-01 Manus 恢复独立运营 | [九款个人智能体横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}})、[潮涌AI：全球 Top15]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}}) |
| 2026-01 | Google 联合 Target、沃尔玛、Shopify 等推出通用商务协议 UCP | [具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})、[六款购物智能体排名]({{< relref "/docs/industry/sources/media/2026-11-21-forter-ai-shopping-agents-ranked" >}}) |
| 2026-01-15 | WhatsApp 禁止通用 AI 助手使用 Business API 的规定生效，ChatGPT、Copilot、Perplexity 退出 WhatsApp | [WhatsApp 下线竞品智能体]({{< relref "/docs/industry/sources/media/2026-12-13-notebookcheck-whatsapp-rival-agents" >}}) |
| 2026-02 | OpenClaw 作者 Peter Steinberger 加入 OpenAI，项目由非营利基金会维护 | [七款智能体对照]({{< relref "/docs/industry/sources/community/2026-11-29-grok-bot-muse-openclaw-dots-best-ai-agent" >}}) |
| 2026-05-19 | Google I/O 公布 Gemini Spark | [Gemini Spark 总览]({{< relref "/docs/gemini-spark/analysis" >}}) |
| 2026-06 | 微信小微开始灰度；苹果批准 Poke 上 Apple Messages for Business；欧盟委员会以临时措施命令 Meta 在反垄断调查结束前恢复竞争对手通用助手在 WhatsApp 的免费接入（Meta 8-07 向欧盟普通法院提出异议） | [AI故事计划：二线厂更着急]({{< relref "/docs/industry/sources/media/2026-11-05-aigushijihua-second-tier-personal-agent" >}})、[短信类智能体合集]({{< relref "/docs/industry/sources/media/2026-10-24-techcrunch-text-message-agents" >}})、[WhatsApp 下线竞品智能体]({{< relref "/docs/industry/sources/media/2026-12-13-notebookcheck-whatsapp-rival-agents" >}}) |
| 2026-07-23 | Cognition 宣布收购 Poke | [十五款个人助理对照]({{< relref "/docs/industry/sources/community/2026-10-03-15-personal-assistants-openassistant" >}}) |
| 2026-08-11 | xAI 发布 Grok Bot 测试版 | [小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}}) |
| 2026-08-25 | 字节把飞书、TRAE、扣子团队收编，推出「豆包工作」；阿里 8 月公测千问办公 | [腾讯字节阿里争个人智能体]({{< relref "/docs/industry/sources/media/2026-12-05-techstar-office-agent-personal-agent" >}})、[千问办公产品分析]({{< relref "/docs/industry/sources/community/2026-12-10-qwenwork-organizational-path" >}}) |
| 2026-09-08 | Meta 在美国推出 Muse | [中金：消费级 AI 的破晓时分]({{< relref "/docs/industry/sources/community/2026-11-04-cicc-personal-agent-outlook" >}}) |
| 2026-09 | 亚马逊封堵 Muse 代购（甲子光年记为 9-20）；字节为豆包手机助手推出 SAEP 规则（9-14） | [甲子光年：是不是好生意]({{< relref "/docs/industry/sources/media/2026-10-26-jazzyear-personal-agent-business" >}})、[Muse 入口与伪命题]({{< relref "/docs/industry/sources/media/2026-10-14-muse-china-false-proposition" >}}) |
| 2026-09-22 至 09-29 | 阿里云栖大会宣布千问Go!；Today 国内版开放；Manus 2.0 与 Cue 发布，Instinct 宣布 10 亿美元 C 轮；OpenAI DevDay 发布 Dots | [小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})、[十五款个人助理对照]({{< relref "/docs/industry/sources/community/2026-10-03-15-personal-assistants-openassistant" >}}) |
| 2026-10-06 | Sierra 与 Meta 宣布 Personal Agent Protocol（Poppy） | [Poppy 协议发布]({{< relref "/docs/industry/sources/community/2026-10-06-introducing-personal-agent-protocol" >}}) |
| 2026-10-13 | 千问Go! 开放体验申请 | [潜在工作室：从回答到跟进]({{< relref "/docs/industry/sources/community/2026-11-10-qianzai-answer-to-follow-up" >}}) |
| 2026-10-14 | 豆包手机助手 SAEP 公示期满，155 款应用声明拒绝，一周后增至 166 款 | [具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}}) |
| 2026-10-21 | Anthropic 发布 Claude Duet 研究预览；Meta 三季度财报会披露 Muse 数据 | [小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}}) |
| 2026-10-27 | 蚂蚁发布灵光 2.0 | [潜在工作室：从回答到跟进]({{< relref "/docs/industry/sources/community/2026-11-10-qianzai-answer-to-follow-up" >}}) |
| 2026-10-28 | Shopify 把 Shop Pay 结账放进 Muse、Claude Duet、Grok Bot、Instinct | [Shop Pay 进 Muse]({{< relref "/docs/industry/sources/media/2026-10-31-allthingsmuse-shop-pay-off-platform" >}}) |
| 2026-11-06 | 工信部 42 号文公布（10-24 印发），手机智能体调用应用须经应用开发者同意 | [具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}}) |
| 2026-11-13 | Poppy 1.0 发布，设计伙伴超过 100 家；Hertz 经 Decagon 网关为 Muse 开专门通道 | [Poppy 1.0 发布]({{< relref "/docs/industry/sources/community/2026-11-13-releasing-personal-agent-protocol-1-0" >}})、[Hertz 接入 Muse]({{< relref "/docs/industry/sources/community/2026-11-13-hertz-decagon-gateway-muse" >}}) |
| 2026-11-17 | 微软 Ignite 发布 Autopilot；Google 免费开放 Tasks in Gemini | [UC Today 11-18]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}}) |
| 2026-11-24 | 字节小豆邀请制公测（一篇 12-02 的个人调研记为 10-29），标准版每月 68 元 | [个人智能体进入中国]({{< relref "/docs/industry/sources/media/2026-11-28-global-ai-pa-china-time-sina" >}})、[腾讯字节阿里争个人智能体]({{< relref "/docs/industry/sources/media/2026-12-05-techstar-office-agent-personal-agent" >}})、[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}}) |
| 2026-11-27 | 腾讯小元开启内测 | [个人智能体进入中国]({{< relref "/docs/industry/sources/media/2026-11-28-global-ai-pa-china-time-sina" >}}) |
| 2026-12-02 | Dots 从 Pro 下放到 Plus，并向欧洲经济区开放；Gemini 的 Task 免费扩大到 190 个国家和地区 | [Dots 总览]({{< relref "/docs/dots/analysis" >}})、[Gemini Spark 总览]({{< relref "/docs/gemini-spark/analysis" >}}) |
| 2026-12-07 | Muse 进入欧盟；OpenAI、微软、英伟达、Notion 联名发布智能体上下文互通公开信 | [Muse 总览]({{< relref "/docs/muse/analysis" >}})、[智能体上下文互通]({{< relref "/docs/industry/sources/official/2026-12-07-interoperable-context-open-letter" >}}) |
| 2026-12-08 | 蚂蚁整合灵光与阿宝团队，成立新的灵光团队；Brockman 在 Fortune 活动上以模型更强回应 Muse 免费 | [灵光总览]({{< relref "/docs/lingguang/analysis" >}})、[Brockman 谈 Dots 与 Muse]({{< relref "/docs/industry/sources/media/2026-12-08-brockman-dots-vs-free-muse" >}}) |
| 2026-12-09 | 英国 CMA 就 Meta 在 WhatsApp 上偏向 Muse、阻止第三方智能体立案；Google 推出 Gemini Minis 预览；灵光接入支付宝 AI付；Instinct 经 RCS 进入 Google Messages | [英国 CMA 立案调查]({{< relref "/docs/muse/sources/media/2026-12-09-uk-cma-whatsapp-rival-agents" >}})、[维络曲线：个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})、[灵光总览]({{< relref "/docs/lingguang/analysis" >}})、[Instinct 总览]({{< relref "/docs/instinct/analysis" >}}) |
| 2026-12-10 | Claude Duet 结束研究预览，向 150 多个国家的付费套餐开放；Muse 同日进入韩国、台湾、香港、新西兰、海湾六国、挪威等地；Instinct 发布 Android 应用 | [Claude Duet 总览]({{< relref "/docs/claude-duet/analysis" >}})、[Muse 总览]({{< relref "/docs/muse/analysis" >}})、[Instinct 总览]({{< relref "/docs/instinct/analysis" >}}) |
| 2026-12-11 | 国家信息中心牵头的国信个人智能体实名关联服务发布 | [国信智能体实名关联]({{< relref "/docs/industry/sources/media/2026-12-11-guoxin-agent-realname-service" >}}) |
| 2026-12-13 | 以色列竞争管理局申请临时禁令，阻止 Meta 在 WhatsApp 上关闭 Instinct | [以色列拟申请临时禁令]({{< relref "/docs/instinct/sources/media/2026-12-13-ctech-israel-whatsapp-injunction" >}}) |
| 2026-12-14 | WhatsApp 在欧洲、巴西、土耳其以外移出第三方通用 AI 助手 | [WhatsApp 下线竞品智能体]({{< relref "/docs/industry/sources/media/2026-12-13-notebookcheck-whatsapp-rival-agents" >}})、[Instinct 总览]({{< relref "/docs/instinct/analysis" >}}) |

几篇资料对这段时间有相近的概括：「八月到十月，十一个礼拜」，几家巨头接连推出同类产品（[热带草：一文读懂 PA]({{< relref "/docs/industry/sources/community/2026-11-10-redaicao-personal-agent-explainer" >}})）；据 Dealroom 2026 年 9 月的统计，仅在其筛选的样本中，当年就有 9 款大公司的个人智能体产品面向消费者上线（[王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}})）。一份开源先行的时间线是：Manus 2025-03、OpenClaw 2025-11、Manus 的 Telegram 智能体与 Hermes Agent 2026-02，随后大厂接连发布（[七款智能体对照]({{< relref "/docs/industry/sources/community/2026-11-29-grok-bot-muse-openclaw-dots-best-ai-agent" >}})）。一篇 12-02 的个人调研把 2026 年切成三段：上半场是开源智能体的自建潮，中场是办公 AI（Cowork、Work、Codex），下半场是 Personal AI（[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})）。12 月的事件多不是新发布，而是开放范围扩大、平台关门与监管介入。

再往前看，几个能力节点都来自模型公司与编码工具：Cognition 2024-03 发布在沙箱里配 shell、编辑器、浏览器的 Devin（[Devin 发布]({{< relref "/docs/industry/sources/official/2024-03-12-introducing-devin" >}})）；Anthropic 2024-10-22 公测电脑使用，11-25 开源 MCP，2025-02-24 发布 Claude Code（[Claude 电脑使用]({{< relref "/docs/industry/sources/official/2024-10-22-claude-computer-use" >}})、[MCP 发布]({{< relref "/docs/industry/sources/official/2024-11-25-model-context-protocol" >}})、[Claude 3.7 与 Claude Code]({{< relref "/docs/industry/sources/official/2025-02-24-claude-3-7-sonnet-claude-code" >}})）。LangChain 的白皮书把这条线写成 LLM、工具调用、推理模型、编码智能体、持久智能体依次拓宽能做的事，并称编码智能体的运行框架被其他领域借用，OpenClaw 是这一品类「第一个广为人知的智能体」（[构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})）。

推断：从时间线看，开源项目先验证了常驻、记得你、在聊天软件里派活这套形态，大厂的贡献是托管与开箱即用，多篇资料把这一轮的关键进步归为产品化和云端托管（[海外独角兽：PA 社群讨论]({{< relref "/docs/industry/sources/community/2026-10-23-haiwaidujiaoshou-discussion" >}})、[程序员鱼皮：大厂为何卷]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})），而不是新的能力。Muse 与 Autopilot 都公开承认受 OpenClaw 启发或以它为原型（见 [Muse 总览]({{< relref "/docs/muse/analysis" >}})、[Microsoft Autopilot 总览]({{< relref "/docs/microsoft-autopilot/analysis" >}})）。

## 海外与国内：开放接口对超级 App

### 海外：服务分散，独立入口有价值

多篇资料用同一个对照解释 Muse 为什么在美国起量：美国互联网高度碎片化，用户在几十个网站、App 和邮件之间切换，账单汇到个人邮箱，网页仍是服务主力；邮件、日历、财务软件的接口较开放，智能体用连接器加浏览器就能提供不错的体验（[甲子光年：是不是好生意]({{< relref "/docs/industry/sources/media/2026-10-26-jazzyear-personal-agent-business" >}})、[海外独角兽：PA 社群讨论]({{< relref "/docs/industry/sources/community/2026-10-23-haiwaidujiaoshou-discussion" >}})、[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})）。甲子光年援引受访者称，美国人工成本高、愿意为比价付费（[甲子光年：是不是好生意]({{< relref "/docs/industry/sources/media/2026-10-26-jazzyear-personal-agent-business" >}})）。

海外的入口争夺因此发生在独立 App 和大模型公司之间：王安江的说法是，美国是独立 App 和大模型公司在争入口，中国是超级 App 把 Agent 长进自己的生态（[王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}})）。

### 国内：超级 App 的围墙

国内的个人信息、支付和生活服务集中在微信、支付宝、淘宝、美团等少数超级 App，独立产品难以读取（[海外独角兽：PA 社群讨论]({{< relref "/docs/industry/sources/community/2026-10-23-haiwaidujiaoshou-discussion" >}})）。36氪把障碍概括为三个悖论：效率（超级 App 已把生活需求打包，路径极短）、决策（消费决策多在浏览中产生）、权限（核心服务锁在生态围墙里）（[Muse 入口与伪命题]({{< relref "/docs/industry/sources/media/2026-10-14-muse-china-false-proposition" >}})）。

最直接的证据是豆包手机助手。2025 年 12 月技术预览上线后微信出现登录异常、多家银行 App 触发风控；2026 年 9 月字节推出 SAEP 规则，让应用在 30 天公示期内声明是否接受屏幕自动化操作，10-14 期满时有 155 款应用声明拒绝，一周后增至 166 款（[AI故事计划：二线厂更着急]({{< relref "/docs/industry/sources/media/2026-11-05-aigushijihua-second-tier-personal-agent" >}})、[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）。智东西统计，拒绝名单里有微信、QQ、腾讯会议、元宝、WorkBuddy 等 66 款腾讯系应用，淘宝、支付宝、高德地图、千问等 23 款阿里系应用（[Agent 遭集体拉黑]({{< relref "/docs/industry/sources/media/2026-10-21-36kr-agents-blocked" >}})）。有作者的评语是，字节自己是超级 App 的主人，照样被拦在别人门外（[AGENT2048：中国为何安静]({{< relref "/docs/industry/sources/community/2026-10-14-agent2048-china-quiet" >}})）。

政策随后收紧。工信部办公厅 10 月 24 日印发、11 月 6 日公布的 42 号文要求，未经应用开发者电子签名声明同意，智能体不得强制调用应用，国内手机终端智能体调用由「默认允许、可声明退出」翻转为「默认禁止、显式同意」（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})；对隐私一侧的影响见[隐私]({{< relref "/analysis/privacy" >}})）。据一篇个人调研转述，网信办、发改委、工信部 2026 年 5 月的实施意见已要求厘清「仅限用户本人决策、需用户授权决策、智能体自主决策」三种边界（[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})，正文无逐条出处）。12-11 发布的国信个人智能体实名关联服务走的是另一条路：以国家网络身份认证（网证）为底座，把个人法定身份与智能体匿名绑定，验证方只能核验关联状态，由国家信息中心牵头、近四十家单位参加的任务组推动，全程免费（[国信智能体实名关联]({{< relref "/docs/industry/sources/media/2026-12-11-guoxin-agent-realname-service" >}})）。

### 国内大厂各守自家生态

在这样的环境里，国内大厂的产品都先在自家生态里做事（[王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}})、[Muse 入口与伪命题]({{< relref "/docs/industry/sources/media/2026-10-14-muse-china-false-proposition" >}})、[个人智能体进入中国]({{< relref "/docs/industry/sources/media/2026-11-28-global-ai-pa-china-time-sina" >}})）：

| 厂商 | 产品 | 截至资料日期的状态 | 依托的生态 |
| --- | --- | --- | --- |
| 阿里 | 千问Go! | 9-22 云栖大会宣布，10-13 开放体验申请，内嵌千问 App；11-25 开放代打电话；千问 App 接入淘宝闪购与支付宝 AI 付 | 淘宝、支付宝、飞猪、高德 |
| 蚂蚁 | 灵光 2.0 | 10-27 全量开放（跟踪产品）；12-08 与阿宝合并团队，12-09 接入支付宝 AI付 | 支付宝旁的服务，接入钉钉、飞书、米家，12-08 起直连支付宝商家小程序 |
| 腾讯 | 小微、小元、LightVela、WorkBuddy | 小微 6 月起在微信内灰度，11-18 财报会称日互动用户 3,000 万；小元 11-27 招募体验官，问卷把 Muse、小豆列为选项；LightVela 9 月底上线、云端托管 Hermes；WorkBuddy 做办公（跟踪产品） | 微信、小程序、腾讯办公；美团称其「小美」将与元宝深度合作 |
| 字节 | 小豆 | 前身是 4 月起内测的 Spell 项目，11-24 邀请制公测，与豆包账号打通；标准版、加强版、高级版每月 68、200、500 元，是少数明码标价的 | 豆包、抖音、飞书等约 45 个应用 |
| 小米 | 超级小爱 2.0 | 随小米 18 Pro 发布，端侧模型 | 手机系统工具 |

出处：千问Go! 见[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})、[潜在工作室：从回答到跟进]({{< relref "/docs/industry/sources/community/2026-11-10-qianzai-answer-to-follow-up" >}})；小微日互动见[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})；小元、小豆见[个人智能体进入中国]({{< relref "/docs/industry/sources/media/2026-11-28-global-ai-pa-china-time-sina" >}})、[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})；LightVela 见[8 款私人助理差异]({{< relref "/docs/industry/sources/community/2026-12-01-personal-agent-eight-assistants" >}})；小米见[王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}})；12 月的补充见[腾讯字节阿里争个人智能体]({{< relref "/docs/industry/sources/media/2026-12-05-techstar-office-agent-personal-agent" >}})、[鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}})、[实测个人智能体自主代办]({{< relref "/docs/industry/sources/media/2026-10-29-bjnews-personal-agent-hands-on" >}})，灵光见[灵光总览]({{< relref "/docs/lingguang/analysis" >}})。

Tech星球把三家的形态差别归为经营命题：千问需要新能力拉高活跃，适合内嵌；豆包主端体量大，新交互可能冲击原有体验，独立试验更稳妥；微信握着最敏感的用户关系，每一步都要给隐私和权限留余地（[腾讯字节阿里争个人智能体]({{< relref "/docs/industry/sources/media/2026-12-05-techstar-office-agent-personal-agent" >}})）。新京报的概括是，「现阶段比拼的核心，是厂商自有生态的整合能力」（[实测个人智能体自主代办]({{< relref "/docs/industry/sources/media/2026-10-29-bjnews-personal-agent-hands-on" >}})）。

### 个人与办公两条线，团队随之合并

国内三家大厂同时押个人与办公两条线。Tech星球的说法是，办公智能体「是现金流，是不能输的基本盘」，个人智能体是不愿缺席的下一张门票；办公市场已经验证了替人办事的付费逻辑，个人一侧的付费意愿还没经过检验（[腾讯字节阿里争个人智能体]({{< relref "/docs/industry/sources/media/2026-12-05-techstar-office-agent-personal-agent" >}})）。下半年几家先后合并团队：字节 8-25 收编飞书、TRAE、扣子团队推出豆包工作；腾讯 7 月把 QClaw 业务和团队并入 WorkBuddy；阿里把 QoderWork、悟空、MuleRun 三款 Agent 合为千问办公，12 月又成立企业 AI 事业部，把千问办公、钉钉、Qoder、瓴羊团队合在一起；蚂蚁 12-08 把灵光与阿宝的产研团队合成新的灵光团队（[腾讯字节阿里争个人智能体]({{< relref "/docs/industry/sources/media/2026-12-05-techstar-office-agent-personal-agent" >}})、[千问办公产品分析]({{< relref "/docs/industry/sources/community/2026-12-10-qwenwork-organizational-path" >}})、[灵光总览]({{< relref "/docs/lingguang/analysis" >}})）。一篇千问办公的分析认为，这些整合的本质是把分散在不同产品里的用户与上下文收拢到同一个入口（[千问办公产品分析]({{< relref "/docs/industry/sources/community/2026-12-10-qwenwork-organizational-path" >}})）。

办公一侧三家并不在同一条竞争轴上：千问办公从钉钉发起、在云端跑长任务，卖「组织的执行力」；WorkBuddy 以桌面执行为主，卖「桌面上的完成度」；豆包工作从飞书知识库切入，卖「内容的生产力」；三家披露的指标也各选对自己有利的一项（[千问办公产品分析]({{< relref "/docs/industry/sources/community/2026-12-10-qwenwork-organizational-path" >}})；WorkBuddy 见 [WorkBuddy 总览]({{< relref "/docs/workbuddy/analysis" >}})）。

智东西把千问Go! 的做法概括为「在围墙内做管家」：优先在淘宝、支付宝生态里打通代办，不碰外部 App，规避风控对抗（[Agent 遭集体拉黑]({{< relref "/docs/industry/sources/media/2026-10-21-36kr-agents-blocked" >}})）。即便是同一集团也有边界：AI故事计划指出，蚂蚁与阿里在股权和业务上联系紧密，灵光与淘宝之间的数据、权限、服务边界仍在（[AI故事计划：二线厂更着急]({{< relref "/docs/industry/sources/media/2026-11-05-aigushijihua-second-tier-personal-agent" >}})）。小豆一方据称承认做不到灵光那种与阿里电商连接的程度，转而侧重内容创作（[个人智能体进入中国]({{< relref "/docs/industry/sources/media/2026-11-28-global-ai-pa-china-time-sina" >}})，现场转述、身份未证实）。

一个开放的例外是高德打车：它通过标准 MCP 与 Skill 接入小豆，下单确认在小豆里完成，账号、支付与售后留在高德体系，而一个月前高德地图还在拒绝豆包手机助手 GUI 操作的名单上（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）。推断：同一家平台拒绝屏幕代操作、却接受标准接口接入，说明平台在意的是交易与售后是否留在自己体系内，而不是智能体本身。

12 月还有几处松动的迹象。美团创始人王兴在财报电话会上称美团的「小美」将与腾讯元宝深度合作，豆包已与抖音生活服务和航班管家、曹操出行、百度地图等打通（[实测个人智能体自主代办]({{< relref "/docs/industry/sources/media/2026-10-29-bjnews-personal-agent-hands-on" >}})）。极客公园 2027 大会上有投资人提到抖音自己发布了 CLI，认为过去看来封闭的平台在往前走；整理者据此设想大厂将来可能像卖模型服务一样收费提供用户上下文（[平平平松：极客公园 PA 实录]({{< relref "/docs/industry/sources/community/2026-12-08-geekpark-2027-personal-ai-notes" >}})，听众整理）。

### 对国内前景的判断分歧很大

| 判断 | 代表资料 |
| --- | --- |
| 个人向的通用助手在中国走不通，应转向垂直行业或出海 | K姐研究社称是「错位的生意」（[K姐研究社：错位的生意]({{< relref "/docs/industry/sources/community/2026-10-20-kjie-mismatched-business" >}})）；周某人认为办公 Agent 比个人 Agent 容易做（[周某人随笔：在中国难火]({{< relref "/docs/industry/sources/community/2026-10-25-zhoumouren-why-hard-in-china" >}})） |
| 会以生态内嵌的形态存在，不会有一个独立助手统一天下 | [Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})、[Muse 入口与伪命题]({{< relref "/docs/industry/sources/media/2026-10-14-muse-china-false-proposition" >}})、[Agent 遭集体拉黑]({{< relref "/docs/industry/sources/media/2026-10-21-36kr-agents-blocked" >}}) |
| 平台与手机厂商会在商业协议里拼出个人智能体 | 「中国的 Personal Agent，很可能是在一张张商业协议里拼出来的」（[AGENT2048：中国为何安静]({{< relref "/docs/industry/sources/community/2026-10-14-agent2048-china-quiet" >}})） |
| 二三名会倒逼龙头开放（美团不开放则京东外卖愿意） | [明义价值观：穿透 AI 产业链]({{< relref "/docs/industry/sources/community/2026-10-31-mingyi-personal-agent-industry-chain" >}}) |
| 中国会迎来主场：拼场景、体验和用户规模，是中国互联网擅长的 | [个人智能体进入中国]({{< relref "/docs/industry/sources/media/2026-11-28-global-ai-pa-china-time-sina" >}}) |
| 不会出现「中国版 Muse」，国内是一场「克制竞赛」，跨生态那天取决于平台之间愿不愿意互相开门 | [Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}}) |
| 国内有巨大市场但谁能跑出来没有答案，投资人更常问护城河和「大厂做了怎么办」 | 袁晓辉（[Linkloud Talk：硅谷 PA 见闻]({{< relref "/docs/industry/sources/community/2026-12-09-linkloud-talk-personal-agent-us" >}})） |

开放的时间表同样没有共识：LinkAI 创始人称国内 App 围墙「短期肯定不会」开放，长期可能要几年；UniCone 的 CEO 认为别的平台一开放流量就会过去，平台最终会开放接口（[中国版 Muse 有多远]({{< relref "/docs/industry/sources/media/2026-11-01-china-muse-how-far-163" >}})）。

推断：海外与国内的差别不在模型或技术，而在服务掌握在谁手里。海外的跟踪产品可以像 Muse 一样跨平台穿行，代价是被单个平台（亚马逊）封堵；国内大厂的产品在自家生态里办得成事，代价是出不了自家的墙。两边都还没有出现既能跨平台、又不被拦的做法。

## 平台之间：拦截、开放与协议

### 拦截

| 平台 | 对象 | 时间与做法 | 资料 |
| --- | --- | --- | --- |
| 亚马逊 | Muse | 9 月底发现 Muse 能访问其平台后要求 Meta 主动排除，被拒后封堵，用户收到「违反了亚马逊的使用条款」的提示；甲子光年、新京报记为 9-20，新京报转述的官方理由是「未经授权的AI代理访问、未标明身份，存在账号与隐私安全隐患」 | [巨头押注个人智能体]({{< relref "/docs/industry/sources/media/2026-11-08-china-newsweek-personal-agents" >}})、[甲子光年：是不是好生意]({{< relref "/docs/industry/sources/media/2026-10-26-jazzyear-personal-agent-business" >}})、[实测个人智能体自主代办]({{< relref "/docs/industry/sources/media/2026-10-29-bjnews-personal-agent-hands-on" >}}) |
| 亚马逊 | 多款智能体 | a16z 10-22 至 11-08 的购物测试中，Muse、Instinct、Dots 每次被挡，只有 Grok Bot 走到购物车 | [B2A 经济：智能体购物]({{< relref "/docs/industry/sources/community/2026-11-23-b2a-economy-how-agents-buy" >}}) |
| 亚马逊 | Perplexity | 起诉并一度拿到临时禁令，上诉法院 8 月撤销，法律边界仍不清楚 | [Agent 遭集体拉黑]({{< relref "/docs/industry/sources/media/2026-10-21-36kr-agents-blocked" >}})、[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}}) |
| 航司与金融机构 | 外部智能体 | 据转述，达美禁止代订机票，摩根大通、嘉信理财阻止访问账户；美联航 11 月表示不允许个人 AI 助手订票；Wells Fargo 在服务协议里写了第三方 AI Agent 条款 | [Agent 遭集体拉黑]({{< relref "/docs/industry/sources/media/2026-10-21-36kr-agents-blocked" >}})、[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})、[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}}) |
| 新加坡 OCBC、渣打 | Muse 等第三方智能体 | 12 月 OCBC 称已部署措施检测并阻止智能体访问网银与手机银行，但《海峡时报》记者测试时 Muse 多试几次仍到了登录页；渣打封堵其网络外的第三方智能体；DBS、OCBC、UOB 都提醒客户不要把网银凭据交给智能体 | [海峡时报：OCBC 封堵智能体]({{< relref "/docs/muse/sources/media/2026-12-06-straits-times-ocbc-blocks-ai-agents" >}}) |
| WhatsApp（Meta） | Instinct 等第三方通用助手 | 12-14 起在欧洲、巴西、土耳其以外移出，见下节 | [WhatsApp 下线竞品智能体]({{< relref "/docs/industry/sources/media/2026-12-13-notebookcheck-whatsapp-rival-agents" >}}) |
| 淘宝 | Dots | 在云端浏览器里拦截访问 | [奈势AI：到底能干什么]({{< relref "/docs/industry/sources/community/2026-10-15-naishi-what-can-it-do" >}}) |
| 国内 155 款以上应用 | 豆包手机助手 | 见上节 | [具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})、[Agent 遭集体拉黑]({{< relref "/docs/industry/sources/media/2026-10-21-36kr-agents-blocked" >}}) |

拦截的理由各方说法不同。亚马逊称第三方应用「应当公开透明地运作，并尊重服务提供商是否参与的决定」（[中国版 Muse 有多远]({{< relref "/docs/industry/sources/media/2026-11-01-china-muse-how-far-163" >}})）；甲子光年认为原因在广告，亚马逊上一年站内广告收入达 686 亿美元，外部智能体跳过广告位会动摇这套模式（[甲子光年：是不是好生意]({{< relref "/docs/industry/sources/media/2026-10-26-jazzyear-personal-agent-business" >}})）。也有分析指出，很多拦截机制并不专门针对智能体，智能体只是同样触发了反机器人规则（[Agent 遭集体拉黑]({{< relref "/docs/industry/sources/media/2026-10-21-36kr-agents-blocked" >}})）。台湾的 Mashdigi 把这类冲突概括为「用戶授權，並不等於平台授權」：电商平台既想支持 MCP 成为智能体的推荐首选，又担心失去站内广告位、会员互动数据和加购推销，沦为供应链仓库（[Muse 平台守卫战]({{< relref "/docs/industry/sources/media/2026-12-10-muse-platform-guard-wars" >}})）。极客公园大会上，投资人严宽称北美很多机票、酒店、电商服务商最近关停了面向中小 B 端的开放平台，逻辑是「拿流量来我才跟你谈分润」（[平平平松：极客公园 PA 实录]({{< relref "/docs/industry/sources/community/2026-12-08-geekpark-2027-personal-ai-notes" >}})，听众整理）。

### 宿主平台关门：WhatsApp 与竞争执法

12 月最大的拦截来自宿主平台自己。WhatsApp 归 Meta 所有，Meta 的 Muse 与住在 WhatsApp 里的 Instinct、Poke 直接竞争：

| 时间 | 事件 | 资料 |
| --- | --- | --- |
| 2026-01-15 | 禁止通用 AI 助手使用 WhatsApp Business API 的规定生效，ChatGPT、Copilot、Perplexity 退出 | [WhatsApp 下线竞品智能体]({{< relref "/docs/industry/sources/media/2026-12-13-notebookcheck-whatsapp-rival-agents" >}}) |
| 2026-06 至 08 | 欧盟委员会以临时措施命令 Meta 在调查结束前恢复竞争对手的免费接入；OpenAI 7-13 在欧洲经济区把 ChatGPT 带回 WhatsApp；Meta 8-07 向欧盟普通法院提出异议（T-521/26） | [WhatsApp 下线竞品智能体]({{< relref "/docs/industry/sources/media/2026-12-13-notebookcheck-whatsapp-rival-agents" >}}) |
| 2026-11-23 | 据 CMA，Meta 在英国推出 Muse，在 WhatsApp 上给它突出入口，同时撤掉部分竞争智能体此前的接入 | [英国 CMA 立案调查]({{< relref "/docs/muse/sources/media/2026-12-09-uk-cma-whatsapp-rival-agents" >}}) |
| 2026-12-05 | 巴黎创业公司 Twin 称 Meta 给它 30 天时间退出多数地区的 WhatsApp | [WhatsApp 下线竞品智能体]({{< relref "/docs/industry/sources/media/2026-12-13-notebookcheck-whatsapp-rival-agents" >}})（转述创始人帖子） |
| 2026-12-09 | 英国 CMA 依《1998 年竞争法》第二章立案，倾向采取临时措施，要求 Meta 在调查期间维持此前的条款；尚未认定违法 | [英国 CMA 立案调查]({{< relref "/docs/muse/sources/media/2026-12-09-uk-cma-whatsapp-rival-agents" >}})、[Bloomberg：Muse 不用 Business API]({{< relref "/docs/muse/sources/media/2026-12-09-bloomberg-cma-muse-business-api" >}}) |
| 2026-12-13 | 以色列竞争管理局申请临时禁令，阻止 Meta 关闭 Instinct 的 WhatsApp 渠道 | [以色列拟申请临时禁令]({{< relref "/docs/instinct/sources/media/2026-12-13-ctech-israel-whatsapp-injunction" >}}) |
| 2026-12-14 | 第三方通用助手在美国、印度和多数国家被移出，欧洲、巴西、土耳其例外，「因为这些地方的监管机构已经介入」 | [WhatsApp 下线竞品智能体]({{< relref "/docs/industry/sources/media/2026-12-13-notebookcheck-whatsapp-rival-agents" >}})、[CNET：WhatsApp 封堵智能体]({{< relref "/docs/industry/sources/media/2026-12-11-cnet-meta-blocking-agents-whatsapp" >}}) |

各方说法不一致。CMA 首席执行官称担心 Meta 在这些服务刚进入市场的关键时刻减少选择、削弱竞争；Meta 回应 CMA「错误地假定 WhatsApp Business API 是这些聊天机器人的关键分发渠道」，并经 Bloomberg 称「此事与 Muse 无关，Muse 不使用 WhatsApp 的 Business API」（[英国 CMA 立案调查]({{< relref "/docs/muse/sources/media/2026-12-09-uk-cma-whatsapp-rival-agents" >}})、[Bloomberg：Muse 不用 Business API]({{< relref "/docs/muse/sources/media/2026-12-09-bloomberg-cma-muse-business-api" >}})）。Muse 本身是否也受 12-14 限制，CNET 与 Notebookcheck 说法相反，社区核查没有找到 Meta 的一手公告（[CNET：WhatsApp 封堵智能体]({{< relref "/docs/industry/sources/media/2026-12-11-cnet-meta-blocking-agents-whatsapp" >}})、[WhatsApp 下线竞品智能体]({{< relref "/docs/industry/sources/media/2026-12-13-notebookcheck-whatsapp-rival-agents" >}})、[WhatsApp封堵说法冲突]({{< relref "/docs/muse/sources/community/2026-12-13-museexplained-whatsapp-block-conflict" >}})）。Instinct 的应对是把用户迁到 Google Messages、Signal、Telegram 与自有 App，称记忆、账号与进行中的任务随之迁移（见 [Instinct 总览]({{< relref "/docs/instinct/analysis" >}})）。

推断：此前的拦截多是服务方（亚马逊、银行）挡住外来的智能体，WhatsApp 则是宿主平台在自家产品与竞品之间做选择，所以第一次引来竞争执法，而且结果按监管辖区分化：欧洲、巴西、土耳其因监管介入保留接入，其余地区由平台规则决定。住在别人消息应用里的创业公司（Instinct、Poke）因此最先承受平台风险，这与[交互渠道]({{< relref "/analysis/channels" >}})里多渠道并行的做法相互印证。

### 开放

| 平台 | 开放给谁 | 做法 | 资料 |
| --- | --- | --- | --- |
| Shopify | Muse、Claude Duet、Grok Bot、Instinct 首批 | 10-28 把 Shop Pay 结账放进个人智能体，首次覆盖非 Shopify 商店；11 月起每家商店自动发布 Poppy 文件 | [Shop Pay 进 Muse]({{< relref "/docs/industry/sources/media/2026-10-31-allthingsmuse-shop-pay-off-platform" >}})、[Poppy 1.0 发布]({{< relref "/docs/industry/sources/community/2026-11-13-releasing-personal-agent-protocol-1-0" >}}) |
| 沃尔玛 | 智能体 | 10 月宣布开设专门购物通道，为每个智能体建档并设消费上限 | [巨头押注个人智能体]({{< relref "/docs/industry/sources/media/2026-11-08-china-newsweek-personal-agents" >}}) |
| 温德姆 | Muse、OpenAI、Instinct | 经中央预订系统直接提供房态和价格，把智能体看作「一种新类型的客人」 | [温德姆开放库存]({{< relref "/docs/industry/sources/media/2026-10-22-skift-wyndham-ai-booking-agents" >}}) |
| Hertz | Muse | 11-13 经 Decagon 个人智能体网关开智能体对智能体通道，由 Hertz 决定开放哪些请求 | [Hertz 接入 Muse]({{< relref "/docs/industry/sources/community/2026-11-13-hertz-decagon-gateway-muse" >}}) |
| Uber | 各家 | CEO 称「每一家 AI 系统公司都在和我们谈」，把智能体看作触达平台的另一个机会 | [TechCrunch：Uber 的智能体订单]({{< relref "/docs/industry/sources/media/2026-11-04-techcrunch-uber-agent-orders" >}}) |
| DoorDash、trivago、雅高、Polestar | Muse；DoorDash 也与 Instinct 合作 | 12-07 至 12-11 先后作为连接器接入 Muse，Polestar 是首个汽车连接器伙伴；Instinct 12-07 起可经短信在 DoorDash 下单 | [Muse 总览]({{< relref "/docs/muse/analysis" >}})、[Instinct 总览]({{< relref "/docs/instinct/analysis" >}}) |
| 高德打车、瑞幸 | 小豆、各家 | 经 MCP 或 Skill 接入，关键环节仍由用户确认 | [具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})、[海外独角兽：PA 社群讨论]({{< relref "/docs/industry/sources/community/2026-10-23-haiwaidujiaoshou-discussion" >}}) |

Meta 在 10 月初回应拦截时称「拒绝个人Agent就等于拒绝其背后的客户」（[Agent 遭集体拉黑]({{< relref "/docs/industry/sources/media/2026-10-21-36kr-agents-blocked" >}})）。开放的一方多是希望绕开中间商的供给方：温德姆押注直销对抗在线旅行社，摩根士丹利分析师认为智能体每次预订的成本可能低于 OTA（[温德姆开放库存]({{< relref "/docs/industry/sources/media/2026-10-22-skift-wyndham-ai-booking-agents" >}})）。但开门不等于有量：Uber 称万圣节那一周经智能体下的行程只有 4 单（[TechCrunch：Uber 的智能体订单]({{< relref "/docs/industry/sources/media/2026-11-04-techcrunch-uber-agent-orders" >}})），交易规模见[商业与规模]({{< relref "/analysis/business" >}})。

### 协议：争当接入标准

| 协议或体系 | 牵头方 | 作用 | 资料 |
| --- | --- | --- | --- |
| Personal Agent Protocol（Poppy） | Sierra 与 Meta；首批伙伴有 Genesys、Instinct、Rocket、Shopify、Stripe、沃尔玛 | 基于 OAuth，让商家识别智能体代表谁、被允许做什么；10-09 新增 35 家设计伙伴（含美国银行、OpenAI、Visa、联合航空），11-13 发布 1.0 时超过 100 家 | [Poppy 协议发布]({{< relref "/docs/industry/sources/community/2026-10-06-introducing-personal-agent-protocol" >}})、[Poppy 1.0 发布]({{< relref "/docs/industry/sources/community/2026-11-13-releasing-personal-agent-protocol-1-0" >}}) |
| ACP | OpenAI 与 Stripe | ChatGPT 内结账；2026-03 起允许商户用自己的结账 | [六款购物智能体排名]({{< relref "/docs/industry/sources/media/2026-11-21-forter-ai-shopping-agents-ranked" >}}) |
| UCP | Google 联合零售商与 Shopify | 购物（找商品、购物车、结账），Poppy 1.0 称两者互补 | [六款购物智能体排名]({{< relref "/docs/industry/sources/media/2026-11-21-forter-ai-shopping-agents-ranked" >}})、[Poppy 1.0 发布]({{< relref "/docs/industry/sources/community/2026-11-13-releasing-personal-agent-protocol-1-0" >}}) |
| AP2 | Google 发起，4 月捐给 FIDO 联盟 | 代理支付 | [Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}}) |
| 钱包与卡组织 | Stripe Link、ChatGPT Wallet、Google Pay；Visa、Mastercard | 一次性卡、限额授权；Muse、Grok Bot、Instinct 都用 Link | [Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})、[B2A 经济：智能体购物]({{< relref "/docs/industry/sources/community/2026-11-23-b2a-economy-how-agents-buy" >}}) |
| 身份签名 | Visa Trusted Agent Protocol、Cloudflare Web Bot Auth | 让商家区分会签名的智能体与普通机器人 | [智能体黑五 2026]({{< relref "/docs/industry/sources/media/2026-11-24-forter-agentic-bfcm-2026" >}}) |
| 智能体上下文互通公开信 | OpenAI、微软、英伟达、Notion（12-07） | 呼吁知识库、插件、技能、指令和智能体产出的文档用通用格式在智能体间复用，点名 MCP、AGENTS.md、Agent Skills、Agent Plugins；写明对话历史、记忆、个性化等内部状态可以留在智能体或宿主平台内；没有新规范和时间表 | [智能体上下文互通]({{< relref "/docs/industry/sources/official/2026-12-07-interoperable-context-open-letter" >}}) |
| MCP、A2A 与 AAIF | Anthropic 2024-11 开源 MCP；OpenAI、Anthropic、Block 2025-12 发起 AAIF | 据一篇个人调研，MCP 2026-06 发布 1.0，A2A 2026-08 加入 AAIF，AAIF 成员超过 260 家；作者认为协议统一了「怎么连」，没解决「谁授权、谁负责」 | [MCP 发布]({{< relref "/docs/industry/sources/official/2024-11-25-model-context-protocol" >}})、[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}}) |
| 「了解你的智能体」协议 | 新加坡金管局（11-19 宣布） | 向金融机构提供智能体的身份、代表谁、被授予的权限与来源，让机构决定允许的范围并建立专用安全通道；另设沙盒试验企业资金管理与支付 | [海峡时报：金管局局长提醒]({{< relref "/docs/industry/sources/media/2026-11-19-straits-times-mas-chief-agent-credentials" >}}) |
| 豆包 SAEP、42 号文 | 字节；工信部 | 国内应用声明是否接受自动化操作，后由政策改为须经同意 | [具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}}) |

对 OpenAI 是否加入 Poppy，两份资料说法不一：Sierra 10-09 的更新把 OpenAI 列为新增设计伙伴（[Poppy 协议发布]({{< relref "/docs/industry/sources/community/2026-10-06-introducing-personal-agent-protocol" >}})），智东西 10-21 的报道称 OpenAI、Anthropic「暂未入局」，利益分配尚未谈妥（[Agent 遭集体拉黑]({{< relref "/docs/industry/sources/media/2026-10-21-36kr-agents-blocked" >}})）。Alpha Flow 的判断是，这些路线有合作也有重叠，不是几个泾渭分明的阵营，Shopify、Stripe 同时押了好几套（[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})）。

Forter 的订单数据显示协议还不是主路：最新完整一周（自 11-30）的智能体订单 84% 经商店自有页面完成，16% 经协议，90 天合计为 78% 对 22%；Muse、Grok、Instinct 都像购物者一样走商店页面，ChatGPT 两者兼有，Google 只走协议（[智能体黑五 2026]({{< relref "/docs/industry/sources/media/2026-11-24-forter-agentic-bfcm-2026" >}})、[六款购物智能体排名]({{< relref "/docs/industry/sources/media/2026-11-21-forter-ai-shopping-agents-ranked" >}})）。推断：在协议成为主路之前，拦截与反拦截仍会是主要的接入方式，这也是 Muse、Dots 等更依赖云端浏览器的原因（见[运行环境]({{< relref "/analysis/runtime" >}})）。

### 公司之间的其他关系

- **模型公司之间既竞争又合作。** Grok Bot 10-07 起按任务选后端模型并采用 Claude Opus 5.5，而当年 2 月马斯克还在 X 上称 Anthropic「misanthropic and evil」（[程序员鱼皮：大厂为何卷]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})）；Grok Bot 工程师与 OpenAI Codex 负责人曾在 X 上互相讥讽，前者称 OpenAI 没有算力（[AI新榜：普通人需要吗]({{< relref "/docs/industry/sources/media/2026-10-12-aixinbang-do-people-need" >}})）。
- **OpenClaw 与大厂。** 1 月 Anthropic 以商标为由来信要求原名 Clawdbot 的项目改名（[OpenClaw 的来历]({{< relref "/docs/industry/sources/official/2026-10-14-openclaw-lore" >}})）；OpenClaw 作者 2 月加入 OpenAI，项目由 OpenClaw Foundation 维护，OpenAI 是捐赠者而不是所有者（[九款个人智能体横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}})、[七款智能体对照]({{< relref "/docs/industry/sources/community/2026-11-29-grok-bot-muse-openclaw-dots-best-ai-agent" >}})）；有作者据此称 Dots「有几分龙虾的影子」（[AI问消：Agent 家谱与选购]({{< relref "/docs/industry/sources/community/2026-11-09-aiwenxiao-personal-agent-family-tree" >}})）。
- **大厂之间的集成。** Dots 与微软 Agent 365 集成（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})、[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})）；Manus 主要基于 Claude 和 Qwen 等其他公司的模型（[七款智能体对照]({{< relref "/docs/industry/sources/community/2026-11-29-grok-bot-muse-openclaw-dots-best-ai-agent" >}})）。
- **免费与付费之争。** OpenAI 总裁 Brockman 12-08 在 Fortune 的活动上回应 Muse 免费，称 Dots 由强大得多的模型驱动；Fortune 的解读是，每个 Dot、每个 Muse 用户都占一台云端电脑，Meta 有广告收入养得起免费，OpenAI 没有同量级的广告机器，而它的广告业务年初才从零起步（[Brockman 谈 Dots 与 Muse]({{< relref "/docs/industry/sources/media/2026-12-08-brockman-dots-vs-free-muse" >}})）。
- **模型跨厂商供给。** 维络曲线称 Google 的 Gemini Minis 允许管理员选用 Claude Opus 5.5 与 Sonnet 5.5，OpenAI 模型即将加入（[维络曲线：个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})）。
- **在企业通信里竞争。** UC Today 指出 Dots 与 Grok Bot 的 Team Bots 可以在 Teams、Slack 里使用，Duet 与 Tasks in Gemini 跳过了 Teams，「身处 Teams 曾经是护城河。现在不是了。」（[UC Today 11-18]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}})）。

## 资本、收购与整合

资本与收入的数字见[商业与规模]({{< relref "/analysis/business" >}})，这里只列与格局有关的几件事：

- **资本集中在少数创业公司。** Instinct 9 月完成 10 亿美元 C 轮、估值 100 亿美元（[十五款个人助理对照]({{< relref "/docs/industry/sources/community/2026-10-03-15-personal-assistants-openassistant" >}})）；Dealroom 统计 49 家个人智能体创业公司在 2026 年前 9 个月有 21 家获得融资，总额 18 亿美元（[硬氪：Agent 电脑硬件]({{< relref "/docs/industry/sources/media/2026-11-11-yingke-agent-computer-hardware" >}})）。Town 10 月以 10 亿美元估值完成 1.08 亿美元 B 轮（[十五款个人助理对照]({{< relref "/docs/industry/sources/community/2026-10-03-15-personal-assistants-openassistant" >}})），Nous Research 10 月以 15 亿美元估值完成 9,000 万美元 B 轮（[七款智能体对照]({{< relref "/docs/industry/sources/community/2026-11-29-grok-bot-muse-openclaw-dots-best-ai-agent" >}})）。
- **收购与反收购。** Cognition 7 月以「低九位数」收购 Poke（[潮涌AI：全球 Top15]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}})）；Meta 2025 年底宣布收购 Manus，2026 年 4 月中国监管作出禁止投资决定，创始团队回购股份、腾讯成为最大股东，Manus 9 月恢复独立（[潮涌AI：全球 Top15]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}})）。潮涌AI 把这两件事看作「整合已经开始」，并称「巨头不会坐着等创业公司拿走入口」（[潮涌AI：全球 Top15]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}})）。Instinct 创始人称已有大型科技公司有收购兴趣，他选择不卖（见 [Instinct 总览]({{< relref "/docs/instinct/analysis" >}})）。
- **大厂给竞争对手投钱。** Today 的投资方同时有腾讯和蚂蚁，两家都在做自己的个人智能体；王安江解读为大厂在为用户最终选择一个「不属于任何平台、只属于自己的 Agent」的可能买一份期权（[王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}})）。小易指出，腾讯、蚂蚁投了 Today，微信、淘宝却都不向它开放（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）。

## 大厂为什么下场，创业公司还剩哪些位置

### 大厂：入口与防守

多数分析把大厂的动机归为入口。几种说法是：个人智能体「比App Store更底层，比搜索引擎更前置」（[AI新榜：普通人需要吗]({{< relref "/docs/industry/sources/media/2026-10-12-aixinbang-do-people-need" >}})）；谁成为用户「告诉」的对象，谁就握住下一代入口（[亨利笔记：AI 的云端身体]({{< relref "/docs/industry/sources/community/2026-10-08-henry-chatgpt-to-muse-cloud-body" >}})）；搜索和微信分发的是信息和流量，个人智能体分发的是行动（[潮涌AI：全球 Top15]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}})）。

另一类分析强调防守。生活有变量认为，大厂要守的是与用户的直接关系，「平台拿到一笔订单，和平台掌握这笔订单的选择过程，价值并不相同」；大厂还额外背着一笔旧业务可能失去用户的账（[生活有变量：大厂的防守战]({{< relref "/docs/industry/sources/community/2026-10-30-shenghuoyoubianliang-big-tech-defense" >}})）。AGENT2048 的说法更直接：智能体靠减少用户停留创造价值，恰是靠停留赚钱的平台的损失，所以「最有能力做它的公司，恰恰最不愿意把用户的代理权交出去」（[AGENT2048：中国为何安静]({{< relref "/docs/industry/sources/community/2026-10-14-agent2048-china-quiet" >}})）。

还有两种动机：模型公司做智能体的直接逻辑是让更多人使用模型和 Token（[腾讯科技：PA 这次能成吗]({{< relref "/docs/industry/sources/media/2026-10-26-tencent-tech-can-it-work" >}})）；大厂把半成品推给用户，是为了拿到真实任务的轨迹和反馈，用于迭代模型与产品（[极客公园：创业者的机会]({{< relref "/docs/industry/sources/media/2026-11-09-geekpark-startup-chance" >}})）。12 月的资料把这两条说得更直接：Bloomberg 称 OpenAI、Anthropic、SpaceXSI 全力投入智能体，是「以证明投入 AI 基础设施的数十亿美元是值得的」（[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})）；投资人严宽认为 PA 的入口与 Chatbot 没有区别，留下的调用轨迹反过来帮模型厂迭代，这套方法论「非常偏向模型厂」（[平平平松：极客公园 PA 实录]({{< relref "/docs/industry/sources/community/2026-12-08-geekpark-2027-personal-ai-notes" >}})，听众整理）。

成本也成了大厂的武器。多篇分析指出，Tech星球称一次主动任务的算力消耗可能是几十轮对话的总和；大厂可以用主业利润补贴算力，「大厂可以用广告利润补贴算力，创业公司却要按 token 付账」（[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})、[腾讯字节阿里争个人智能体]({{< relref "/docs/industry/sources/media/2026-12-05-techstar-office-agent-personal-agent" >}})）。Muse 免费、Dots 随 ChatGPT 付费、Brockman 以模型更强回应，是这条分歧在海外的公开版本（见上文[公司之间的其他关系](#公司之间的其他关系)）。

### 创业公司：中立、垂直与服务层

关于创业公司的空间，资料里的判断分成三类：

- **悲观。** 明义价值观称「通用agent是大厂的特权」（[明义价值观：穿透 AI 产业链]({{< relref "/docs/industry/sources/community/2026-10-31-mingyi-personal-agent-industry-chain" >}})）；极客公园记录的一轮讨论后的共识是「Personal Agent 的机会是大厂的，创业者基本没戏」，作者本人对此存疑（[极客公园：创业者的机会]({{< relref "/docs/industry/sources/media/2026-11-09-geekpark-startup-chance" >}})）。受访的投资人和从业者短期更看好大厂：安全合规更可信、生态接口多、扛得住算力与运营成本（[AIX财经：共识还是泡沫]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})）。Z Finance 认为大厂「在用生态防御的零花钱打仗」，独立创业公司押上全部身家（[Z Finance：齐俊元与伪命题]({{< relref "/docs/industry/sources/media/2026-10-21-zfinance-qi-junyuan-today" >}})）。极客公园 2027 大会的整理者认为，初创公司在安全隐私的信任上处于劣势，在中国用户上下文是各家的命根子，没有理由向初创公司开放；若没人提前杀出来，「最后大概率就是某家通用 PA 一家独大」（[平平平松：极客公园 PA 实录]({{< relref "/docs/industry/sources/community/2026-12-08-geekpark-2027-personal-ai-notes" >}})，整理者本人观点）。一篇个人调研的说法是，没有垂直场景的高价值交付或极致成本控制的创业公司，会陷入「免费打不过大厂、收费没人用」的夹缝（[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})）。
- **中立与跨平台。** 中金认为独立助手的优势在跨生态整合和利益对齐，劣势是缺少流量入口、服务受平台授权限制（[中金：消费级 AI 的破晓时分]({{< relref "/docs/industry/sources/community/2026-11-04-cicc-personal-agent-outlook" >}})）；二阶变量等作者认为大厂平台像推荐系统，中立的第三方智能体有空间（见 [Today 总览]({{< relref "/docs/today/analysis" >}})）。Instinct 创始人把自己定位为交易网络而非广告生意（见 [Instinct 总览]({{< relref "/docs/instinct/analysis" >}})）。Today 创始人齐俊元在极客公园 2027 大会上称「PA 以后是个超级入口，大厂之间不会互相妥协」，中立的公司反而能把各家连在一起；投资人高宁观察到，投资人对「大厂做了怎么办」的担心上半年大、下半年小，理由是 Instinct、Muse 都已出来，大厂内部被不同方向拉扯（[平平平松：极客公园 PA 实录]({{< relref "/docs/industry/sources/community/2026-12-08-geekpark-2027-personal-ai-notes" >}})、[Linkloud Talk：硅谷 PA 见闻]({{< relref "/docs/industry/sources/community/2026-12-09-linkloud-talk-personal-agent-us" >}})）。
- **垂直与服务层。** 甲子光年认为通用个人智能体会成为巨头与融资能力极强的创业公司烧钱争夺的战场，「垂直细分」或是创业公司的最优解（[甲子光年：是不是好生意]({{< relref "/docs/industry/sources/media/2026-10-26-jazzyear-personal-agent-business" >}})）；王安江给出三个不必正面迎战大厂的方向：垂直个人智能体、做智能体背后的服务商、从个人智能走向组织智能（[王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}})）。西奥认为记忆不是壁垒，用户的「托付史」才是可积累的资产（[西奥：旧概念的新赌注]({{< relref "/docs/industry/sources/community/2026-11-08-xiao-old-concept-new-bet" >}})）；极客公园的作者认为个人智能「赢家不通吃」，理由是偏好分散、用户未必愿意全盘托付一家公司（[极客公园：创业者的机会]({{< relref "/docs/industry/sources/media/2026-11-09-geekpark-startup-chance" >}})）。12 月的新说法集中在上下文与人群：Karpo 创始人 Leah 认为没有垂直的 Personal Agent，只有垂直的人群和场景，拉开差距的是谁最先拿到用户意图、掌握任务分发权；DeepWisdom 的吴承霖认为用户的大部分隐私数据在自己的手机和电脑里、从没给过大厂，寄生在本地电脑上的 AI 有「曲线救国」的机会（[平平平松：极客公园 PA 实录]({{< relref "/docs/industry/sources/community/2026-12-08-geekpark-2027-personal-ai-notes" >}})，听众整理）；高宁认为通用 Agent 与客服 Agent 已经拥挤，机会在没被服务到的垂直人群（[Linkloud Talk：硅谷 PA 见闻]({{< relref "/docs/industry/sources/community/2026-12-09-linkloud-talk-personal-agent-us" >}})）；数据经济评论把创业机会列为跨生态整合、垂直深度、隐私优先架构、可靠交付与合规对接（[数据经济评论：PA 与 MyData]({{< relref "/docs/industry/sources/community/2026-12-13-personal-agent-mydata-sovereignty" >}})）。

推断：跟踪产品里的四家创业公司各自对应一种位置。Instinct 与 Poke 住在苹果、Meta、运营商的消息渠道上，Cue 给智能体发独立身份，Today 做记忆与主动；四家都没有自己的交易或支付体系，能办多少事取决于平台和协议开不开门（见[交互渠道]({{< relref "/analysis/channels" >}})、[连接器]({{< relref "/analysis/connectors" >}})）。Poke 已被收购，Manus 经历过一次被收购又被叫停，Instinct 12-14 起在多数国家失去 WhatsApp 渠道，说明这一位置的独立性本身也不稳定。

## 未纳入跟踪的参照产品

以下产品不在本笔记的跟踪范围内，只作为格局里的参照；观察中的几款见[观察列表]({{< relref "/docs/watchlist" >}})。

| 产品 | 厂商 | 路线 | 作为参照的意义 | 资料 |
| --- | --- | --- | --- | --- |
| OpenClaw、Hermes Agent | OpenClaw Foundation；Nous Research | 开源、自托管 | 这一轮产品形态的前身；Enterpret 的用户声量榜上 Hermes Agent 第二、OpenClaw 第五，排在多数托管产品之前 | [九款个人智能体横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}})、[12 款个人智能体用户排名]({{< relref "/docs/industry/sources/community/2026-11-03-personal-ai-agents-users-prefer" >}}) |
| 千问Go! | 阿里 | 内嵌千问 App，依托阿里生态 | 国内「在围墙内做管家」代表 | [Agent 遭集体拉黑]({{< relref "/docs/industry/sources/media/2026-10-21-36kr-agents-blocked" >}})、[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}}) |
| 小豆 | 字节 | 豆包生态内 | 前身 Spell，与豆包手机助手同一方向 | [个人智能体进入中国]({{< relref "/docs/industry/sources/media/2026-11-28-global-ai-pa-china-time-sina" >}})、[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}}) |
| 小微、小元、LightVela | 腾讯 | 微信内、独立内测、云端托管 Hermes | 腾讯多线并行 | [具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})、[个人智能体进入中国]({{< relref "/docs/industry/sources/media/2026-11-28-global-ai-pa-china-time-sina" >}})、[8 款私人助理差异]({{< relref "/docs/industry/sources/community/2026-12-01-personal-agent-eight-assistants" >}}) |
| 豆包手机助手 | 字节 | 手机系统层跨 App 操作 | 国内平台拒绝智能体的标志事件 | [具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})、[Agent 遭集体拉黑]({{< relref "/docs/industry/sources/media/2026-10-21-36kr-agents-blocked" >}}) |
| 超级小爱 2.0 | 小米 | 手机系统级、端侧模型 | 手机厂商路线 | [王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}}) |
| Town | Town | 职业场景个人助理 | 工作侧创业公司，10 月估值 10 亿美元 | [十五款个人助理对照]({{< relref "/docs/industry/sources/community/2026-10-03-15-personal-assistants-openassistant" >}}) |
| Wajo（Fo）、Underdog、Tab | 创业公司 | 独立身份；本地运行；住在消息应用 | 观察列表中的同类对照 | [短信类智能体合集]({{< relref "/docs/industry/sources/media/2026-10-24-techcrunch-text-message-agents" >}}) |
| Gemini Minis | Google | Workspace 企业版里的智能体，团队 mini 有自己的账号、邮箱、Drive、日历与云电脑，零权限起步 | 企业级单列一类的代表，与 Autopilot 同类；Task 仍只支持个人账号 | [维络曲线：个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})、[七款智能体对照]({{< relref "/docs/industry/sources/community/2026-12-01-six-agents-compared-explained-ai" >}}) |
| 千问办公、豆包工作 | 阿里；字节 | 办公 Agent，分别从钉钉、飞书切入 | 国内大厂另一条线，与 WorkBuddy 对照 | [千问办公产品分析]({{< relref "/docs/industry/sources/community/2026-12-10-qwenwork-organizational-path" >}}) |
| Twin | 巴黎创业公司 | 住在 WhatsApp 里 | 与 Instinct 一同被要求退出多数地区的 WhatsApp | [WhatsApp 下线竞品智能体]({{< relref "/docs/industry/sources/media/2026-12-13-notebookcheck-whatsapp-rival-agents" >}}) |
| Karpo、Alloop | 中国创业者 | 只做海外的生活类 PA；健康类 PA 加硬件 | 国内创业者出海与硬件路线 | [平平平松：极客公园 PA 实录]({{< relref "/docs/industry/sources/community/2026-12-08-geekpark-2027-personal-ai-notes" >}}) |
| Perplexity Computer、Claude Cowork | Perplexity；Anthropic | 桌面加云端的混合形态 | 与托管云形态并列的另一种运行方式 | [九款个人智能体横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}}) |

TechCrunch 的短信类智能体合集（11-21 版）列了 24 款，从通用助手到家庭、旅行、职业、内容创作等垂直方向都有（[短信类智能体合集]({{< relref "/docs/industry/sources/media/2026-10-24-techcrunch-text-message-agents" >}})），说明「住在消息应用里」已是创业公司最拥挤的一条路线。

## 资料缺口

- **没有一手的市场份额或用户规模对照。** 现有对照只有 Forter、DataDome 的购物订单口径和 Enterpret 的社区声量口径，各家官方规模单位不同（见[商业与规模]({{< relref "/analysis/business" >}})）。
- **国内大厂产品没有纳入跟踪。** 千问Go!、小豆、小微、小元的资料都来自 industry 文章的转述（12 月新增 Tech星球、鲸选AI 的同题体验），没有官方发布稿；小豆公测日期有 11-24 与 10-29 两种写法。国内格局的判断主要依赖二手资料。
- **平台拦截的一手说明不足。** 亚马逊封堵 Muse 的日期现有多篇写 9-20、另有写 9 月底的，仍都是转述；美联航与达美的限制多经转述；淘宝拦截 Dots 只有一篇社区实测；OCBC、渣打的封堵范围只有《海峡时报》采访中的表态。
- **WhatsApp 一事缺一手材料与结果。** 没有 Meta 关于 12-14 限制的公告，Muse 是否受影响说法相反；英国 CMA 临时措施、以色列临时禁令、欧盟普通法院 T-521/26 案都没有结果。
- **协议成员的变化缺少核对。** OpenAI、Anthropic 是否加入 Poppy 两份资料说法不一；ACP、UCP、AP2 的采用情况只有 Forter 的结账方式数据；互通公开信的工作组还没有成员名单与规范。
- **国内政策原文未收。** 42 号文、2026 年 5 月三部门实施意见都只有转述。
- **苹果的位置不清楚。** 多篇资料把苹果看作掌握终端与操作系统的潜在参与者；12 月只有 Mashdigi 转述的「市场消息」（为智能体设专属分发入口）与 Bloomberg 称苹果距首个自主智能体至少还有一年，资料库里没有苹果的一手资料。

## 主要资料

参与者与路线划分：

- [AIX财经：共识还是泡沫]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})：大厂、模型公司、创业公司三分法与各自起点
- [中金：消费级 AI 的破晓时分]({{< relref "/docs/industry/sources/community/2026-11-04-cicc-personal-agent-outlook" >}})：平台型与独立型助手、2030 年市场测算
- [小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})：中美各家按形态分四类、同一张图纸、执行路径由家底决定
- [鸿煊：PA 到底新在哪]({{< relref "/docs/industry/sources/community/2026-11-06-hongxuan-what-is-new" >}})、[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})：按身份与连接来源分四条路线
- [九款个人智能体横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}})、[七款智能体对照]({{< relref "/docs/industry/sources/community/2026-11-29-grok-bot-muse-openclaw-dots-best-ai-agent" >}})：按运行位置分类，自托管与托管云
- [十五款个人助理对照]({{< relref "/docs/industry/sources/community/2026-10-03-15-personal-assistants-openassistant" >}})、[短信类智能体合集]({{< relref "/docs/industry/sources/media/2026-10-24-techcrunch-text-message-agents" >}})：海外个人助理与短信类智能体的全景名单
- [具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})：四类产品趋同、平台开放的三笔账、SAEP 与 42 号文
- [财经网科技：大厂比拼事务管理]({{< relref "/docs/industry/sources/media/2026-11-06-caijingwang-transaction-management" >}})、[亨利笔记：AI 的云端身体]({{< relref "/docs/industry/sources/community/2026-10-08-henry-chatgpt-to-muse-cloud-body" >}})：各家底牌与入口争夺

海外与国内：

- [Muse 入口与伪命题]({{< relref "/docs/industry/sources/media/2026-10-14-muse-china-false-proposition" >}})、[Agent 遭集体拉黑]({{< relref "/docs/industry/sources/media/2026-10-21-36kr-agents-blocked" >}})、[AI故事计划：二线厂更着急]({{< relref "/docs/industry/sources/media/2026-11-05-aigushijihua-second-tier-personal-agent" >}})、[个人智能体进入中国]({{< relref "/docs/industry/sources/media/2026-11-28-global-ai-pa-china-time-sina" >}})：国内大厂布局、豆包手机助手被拒、围墙内的管家
- [K姐研究社：错位的生意]({{< relref "/docs/industry/sources/community/2026-10-20-kjie-mismatched-business" >}})、[周某人随笔：在中国难火]({{< relref "/docs/industry/sources/community/2026-10-25-zhoumouren-why-hard-in-china" >}})、[AGENT2048：中国为何安静]({{< relref "/docs/industry/sources/community/2026-10-14-agent2048-china-quiet" >}})、[明义价值观：穿透 AI 产业链]({{< relref "/docs/industry/sources/community/2026-10-31-mingyi-personal-agent-industry-chain" >}})、[中国版 Muse 有多远]({{< relref "/docs/industry/sources/media/2026-11-01-china-muse-how-far-163" >}})：对国内前景的不同判断
- [甲子光年：是不是好生意]({{< relref "/docs/industry/sources/media/2026-10-26-jazzyear-personal-agent-business" >}})、[海外独角兽：PA 社群讨论]({{< relref "/docs/industry/sources/community/2026-10-23-haiwaidujiaoshou-discussion" >}})、[王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}})：中美生态差异

平台与协议：

- [Poppy 协议发布]({{< relref "/docs/industry/sources/community/2026-10-06-introducing-personal-agent-protocol" >}})、[Poppy 1.0 发布]({{< relref "/docs/industry/sources/community/2026-11-13-releasing-personal-agent-protocol-1-0" >}})、[Hertz 接入 Muse]({{< relref "/docs/industry/sources/community/2026-11-13-hertz-decagon-gateway-muse" >}})：Poppy 协议与 Hertz 网关（官方）
- [Shop Pay 进 Muse]({{< relref "/docs/industry/sources/media/2026-10-31-allthingsmuse-shop-pay-off-platform" >}})、[巨头押注个人智能体]({{< relref "/docs/industry/sources/media/2026-11-08-china-newsweek-personal-agents" >}})、[温德姆开放库存]({{< relref "/docs/industry/sources/media/2026-10-22-skift-wyndham-ai-booking-agents" >}})、[TechCrunch：Uber 的智能体订单]({{< relref "/docs/industry/sources/media/2026-11-04-techcrunch-uber-agent-orders" >}})：Shopify、沃尔玛、温德姆、Uber 的态度
- [六款购物智能体排名]({{< relref "/docs/industry/sources/media/2026-11-21-forter-ai-shopping-agents-ranked" >}})、[智能体黑五 2026]({{< relref "/docs/industry/sources/media/2026-11-24-forter-agentic-bfcm-2026" >}})、[B2A 经济：智能体购物]({{< relref "/docs/industry/sources/community/2026-11-23-b2a-economy-how-agents-buy" >}})、[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})：结账方式、亚马逊拦截实测、协议与钱包盘点

12 月新增：

- [英国 CMA 立案调查]({{< relref "/docs/muse/sources/media/2026-12-09-uk-cma-whatsapp-rival-agents" >}})、[Bloomberg：Muse 不用 Business API]({{< relref "/docs/muse/sources/media/2026-12-09-bloomberg-cma-muse-business-api" >}})、[以色列拟申请临时禁令]({{< relref "/docs/instinct/sources/media/2026-12-13-ctech-israel-whatsapp-injunction" >}})、[WhatsApp 下线竞品智能体]({{< relref "/docs/industry/sources/media/2026-12-13-notebookcheck-whatsapp-rival-agents" >}})、[CNET：WhatsApp 封堵智能体]({{< relref "/docs/industry/sources/media/2026-12-11-cnet-meta-blocking-agents-whatsapp" >}})、[WhatsApp封堵说法冲突]({{< relref "/docs/muse/sources/community/2026-12-13-museexplained-whatsapp-block-conflict" >}})：WhatsApp 移出第三方助手与 CMA、以色列、欧盟的介入
- [海峡时报：OCBC 封堵智能体]({{< relref "/docs/muse/sources/media/2026-12-06-straits-times-ocbc-blocks-ai-agents" >}})、[海峡时报：金管局局长提醒]({{< relref "/docs/industry/sources/media/2026-11-19-straits-times-mas-chief-agent-credentials" >}})、[国信智能体实名关联]({{< relref "/docs/industry/sources/media/2026-12-11-guoxin-agent-realname-service" >}})：银行封堵、「了解你的智能体」协议、国信实名关联
- [智能体上下文互通]({{< relref "/docs/industry/sources/official/2026-12-07-interoperable-context-open-letter" >}})：智能体上下文互通公开信
- [腾讯字节阿里争个人智能体]({{< relref "/docs/industry/sources/media/2026-12-05-techstar-office-agent-personal-agent" >}})、[千问办公产品分析]({{< relref "/docs/industry/sources/community/2026-12-10-qwenwork-organizational-path" >}})、[鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}})、[实测个人智能体自主代办]({{< relref "/docs/industry/sources/media/2026-10-29-bjnews-personal-agent-hands-on" >}})：国内个人与办公两条线、团队整合、生态整合
- [Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})、[维络曲线：个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})、[史旺基九款代理比較]({{< relref "/docs/industry/sources/community/2026-12-10-swanky-personal-agents-compared" >}})、[构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})、[数据经济评论：PA 与 MyData]({{< relref "/docs/industry/sources/community/2026-12-13-personal-agent-mydata-sovereignty" >}})、[Muse 平台守卫战]({{< relref "/docs/industry/sources/media/2026-12-10-muse-platform-guard-wars" >}})：12 月的几种路线划分
- [平平平松：极客公园 PA 实录]({{< relref "/docs/industry/sources/community/2026-12-08-geekpark-2027-personal-ai-notes" >}})、[Linkloud Talk：硅谷 PA 见闻]({{< relref "/docs/industry/sources/community/2026-12-09-linkloud-talk-personal-agent-us" >}})、[Brockman 谈 Dots 与 Muse]({{< relref "/docs/industry/sources/media/2026-12-08-brockman-dots-vs-free-muse" >}})、[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})：创业者、投资人与大厂对格局的说法

资本与竞争策略：

- [潮涌AI：全球 Top15]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}})：全球创业公司 Top15、整合与收购
- [生活有变量：大厂的防守战]({{< relref "/docs/industry/sources/community/2026-10-30-shenghuoyoubianliang-big-tech-defense" >}})、[极客公园：创业者的机会]({{< relref "/docs/industry/sources/media/2026-11-09-geekpark-startup-chance" >}})、[西奥：旧概念的新赌注]({{< relref "/docs/industry/sources/community/2026-11-08-xiao-old-concept-new-bet" >}})、[Z Finance：齐俊元与伪命题]({{< relref "/docs/industry/sources/media/2026-10-21-zfinance-qi-junyuan-today" >}})：大厂防守、创业公司的位置

各产品的定位与竞争见各产品总览，本页不重复列出。
