---
title: "行业格局"
linkTitle: "行业格局"
weight: 130
analyzedAt: 2026-12-06
products: [muse, dots, claude-duet, grok-bot, manus-cue, lingguang, today, gemini-spark, instinct, workbuddy, microsoft-autopilot, poke]
description: >
  截至 2026-12-05 的资料，个人智能体的参与者分大厂、模型公司、创业公司三类，2026 年 8 月至 11 月集中发布，底层做法几乎相同，分歧在从哪个入口切入、借谁的数据和服务。海外服务分散、接口较开放，独立 App 和模型公司能靠云端浏览器与连接器办事；国内服务集中在超级 App，豆包手机助手被 155 款应用拒绝、42 号文改为「默认禁止、显式同意」，大厂各在自家生态里做。平台之间拦截与开放并存，亚马逊封堵 Muse，Shopify、沃尔玛、温德姆开门，Poppy、ACP、UCP 等协议在争当接入标准。资本集中在 Instinct 等少数公司，收购与回购已经出现；多数作者认为通用个人智能体是大厂的战场，创业公司的空间在跨平台的中立位置、垂直场景和服务层。
---

## 概要

- **参与者分三类，起点各不相同。** AIX财经的划分最常被沿用：大厂（Meta、Google、微软，国内的阿里、蚂蚁、腾讯、字节）从用户和支付出发，模型公司（OpenAI、Anthropic、xAI）从模型和工具连接出发，创业公司（Instinct、Today、Manus、Poke 等）从产品设计和具体场景出发（[AIX财经：共识还是泡沫]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})）。本笔记跟踪的 12 个产品里，大厂 5 个、模型公司 3 个、创业公司 4 个（其中 Poke 已被 Cognition 收购）。
- **底层几乎同一张图纸，分歧在先让哪一块干活。** 云端电脑、长期记忆、连接应用的接口、敏感操作审批，各家都有；多位作者认为能不能做出来已不是门槛，有从业者称同类产品三个月左右就能复刻（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})、[AIX财经：共识还是泡沫]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})、[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）。真正的差别是从哪个入口建立关系、借谁的数据和服务：Muse 借 Meta 的社交与商品目录，Dots 住在 ChatGPT 里，Gemini Spark 借 Google 账户，灵光站在支付宝旁边，Instinct、Poke 住在消息应用里，Manus Cue 给智能体发独立身份。
- **2026 年 8 月至 11 月集中发布，前面有开源项目铺路。** 2025 年的 Manus 和 2026 年初爆火的 OpenClaw 先证明了需求，随后 Grok Bot（8-11）、Muse（9-08）、Cue（9-28）、Dots（9-29）、Claude Duet（10-21）、灵光 2.0（10-27）、Autopilot（11-17 Ignite）接连推出，国内的千问Go!、小豆、小微、小元在 10 月至 11 月跟进（见[时间线](#时间线从开源项目到大厂集中发布)）。
- **海外与国内走成两条路。** 海外服务分散在各家网站，邮件、日历等接口较开放，独立 App 和模型公司可以靠连接器和云端浏览器办事；国内的支付、生活服务和社交集中在少数超级 App，2026 年 10 月有 155 款应用拒绝豆包手机助手的屏幕自动化操作，工信部 42 号文又把手机智能体调用应用改为须经应用方同意。国内大厂因此各在自家生态里做「在围墙内做管家」，跨平台的独立产品在国内几乎只剩办公一侧可做（[Muse 入口与伪命题]({{< relref "/docs/industry/sources/media/2026-10-14-muse-china-false-proposition" >}})、[Agent 遭集体拉黑]({{< relref "/docs/industry/sources/media/2026-10-21-36kr-agents-blocked" >}})、[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})、[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）。
- **平台之间拦截与开放并存。** 亚马逊 9 月封堵 Muse，航司、银行陆续限制外部智能体；Shopify 把 Shop Pay 结账放进 Muse、Claude Duet、Grok Bot、Instinct，沃尔玛、温德姆、Hertz 开出专门通道。接入标准有 Meta 与 Sierra 牵头的 Poppy（11-13 发布 1.0，设计伙伴超过 100 家）、OpenAI 与 Stripe 的 ACP、Google 的 UCP 和 AP2，彼此有重叠，不是泾渭分明的阵营（[Poppy 1.0 发布]({{< relref "/docs/industry/sources/community/2026-11-13-releasing-personal-agent-protocol-1-0" >}})、[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})）。
- **资本集中、整合已经开始。** Instinct 五个月内估值升到 100 亿美元，Cognition 收购 Poke，Meta 收购 Manus 被中国监管叫停后 Manus 回购恢复独立，腾讯、蚂蚁同时出现在 Today 的投资方名单上（[潮涌AI：全球 Top15]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}})、[王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}})）。估值与收入的对照见[商业与规模]({{< relref "/analysis/business" >}})。
- **大厂做个人智能体首先是防守，创业公司的空间有争议。** 多篇分析认为大厂要守的是与用户的直接关系和选择服务的过程，不只是单笔订单（[生活有变量：大厂的防守战]({{< relref "/docs/industry/sources/community/2026-10-30-shenghuoyoubianliang-big-tech-defense" >}})、[AGENT2048：中国为何安静]({{< relref "/docs/industry/sources/community/2026-10-14-agent2048-china-quiet" >}})）。不少作者和投资人认为通用个人智能体是大厂的战场，创业公司的机会在跨平台的中立位置、垂直场景、为智能体提供服务的一层；也有人认为个人智能未必赢家通吃（[中金：消费级 AI 的破晓时分]({{< relref "/docs/industry/sources/community/2026-11-04-cicc-personal-agent-outlook" >}})、[王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}})、[极客公园：创业者的机会]({{< relref "/docs/industry/sources/media/2026-11-09-geekpark-startup-chance" >}})、[甲子光年：是不是好生意]({{< relref "/docs/industry/sources/media/2026-10-26-jazzyear-personal-agent-business" >}})）。

## 各家做法对照

| 产品 | 厂商与类型 | 切入点 | 优势来源 | 主要合作与冲突 | 详见 |
| --- | --- | --- | --- | --- | --- |
| Muse | Meta，大厂 | 独立 App 加 WhatsApp、Instagram，日常差事与购物 | 社交关系与分发、商品目录、自有模型、专用硬件 Muse Charm | 亚马逊封堵；与 Sierra 牵头 Poppy；Stripe Link、Shop Pay、沃尔玛、温德姆、Hertz 接入 | [Muse 总览]({{< relref "/docs/muse/analysis" >}}) |
| Dots | OpenAI，模型公司 | ChatGPT 内的常驻智能体，偏工作与长期职责 | ChatGPT 的用户与付费基础、模型、插件生态 | 与微软 Agent 365 集成；ACP 与 Stripe 共建；Poppy 10-09 的新增设计伙伴；淘宝在云端浏览器里拦截 | [Dots 总览]({{< relref "/docs/dots/analysis" >}}) |
| Claude Duet | Anthropic，模型公司 | 独立 App，专业人士与小企业主 | 模型与工具连接 | Stripe Link、Shop Pay 首批接入 | [Claude Duet 总览]({{< relref "/docs/claude-duet/analysis" >}}) |
| Grok Bot | xAI 与 Cursor（并入 SpaceX），模型公司 | 一队 Bot、团队协作，与 X 平台绑定 | Cursor 账户与云计算机、X 平台 | 10-07 起按任务选后端模型并采用 Claude Opus 5.5；Shop Pay 首批 | [Grok Bot 总览]({{< relref "/docs/grok-bot/analysis" >}}) |
| Manus Cue | Manus，创业公司 | 给每个智能体独立的邮箱、电话、钱包和电脑 | Manus 的云端基础设施 | Meta 收购被叫停后恢复独立，腾讯成为最大股东 | [Manus Cue 总览]({{< relref "/docs/manus-cue/analysis" >}}) |
| 灵光 | 蚂蚁，国内大厂 | 原 App 升级的「事务管理者」 | 支付宝旁的支付、信任与生活服务 | 微信、抖音、美团等基本未向它开放 | [灵光总览]({{< relref "/docs/lingguang/analysis" >}}) |
| Today | Today AI，创业公司 | 独立 App，记忆与主动 | 团队的产品经验 | 投资方含腾讯、蚂蚁，但微信、淘宝都不向它开放 | [Today 总览]({{< relref "/docs/today/analysis" >}}) |
| Gemini Spark | Google，大厂 | Gemini 内的 Task 模式，11-17 起免费 | Google 账户里的邮件、日历、支付卡 | 主导 UCP 与 AP2 | [Gemini Spark 总览]({{< relref "/docs/gemini-spark/analysis" >}}) |
| Instinct | Instinct，创业公司 | 住在短信、iMessage、WhatsApp 里 | 交易网络的设想、独立身份 | Poppy 共同开发伙伴；温德姆开放库存 | [Instinct 总览]({{< relref "/docs/instinct/analysis" >}}) |
| WorkBuddy | 腾讯，国内大厂 | 桌面工作台，办公 | 腾讯办公生态，Buddy One 的执行层 | 在拒绝豆包手机助手的腾讯系应用之列 | [WorkBuddy 总览]({{< relref "/docs/workbuddy/analysis" >}}) |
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

几种划分的共同点是：把借已有平台与自立门户分开。差别在于怎么看模型公司：AIX财经把 OpenAI、Anthropic、xAI 单列一类，中金把 Dots 与 Muse、Spark 同归平台型。按入口看，Dots 依托 ChatGPT 的用户基础，与大厂的做法接近；Claude Duet 没有可借的消费入口，靠付费订阅和候补名单获客（[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})）。

AIX财经认为，三家模型公司都侧重工作场景，原因是工作软件多开放接口、模型公司的工具连接能力用得上，而订餐、出行、购物的入口和支付握在平台手里（[AIX财经：共识还是泡沫]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})）。UC Today 指出，只有 Anthropic 为 Duet 点名了客户，而且都是小企业（[UC Today 11-18]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}})）。

## 共用一张图纸，分歧在入口

多位作者指出这批产品在架构上高度相似：

- 小易称这一批产品「几乎出自同一张图纸」：云电脑、长期记忆、连接各应用的接口、敏感操作审批（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）。
- Mansi More 对七款产品的观察是，四家大厂的产品外壳之下相似：智能体在云端机器上工作，登录但不看密码，付款或发送可留待批准，严格程度不同（[七款智能体对照]({{< relref "/docs/industry/sources/community/2026-11-29-grok-bot-muse-openclaw-dots-best-ai-agent" >}})）。
- 具体深刻认为，底层的弹性沙箱、分层记忆和持续运行框架正在趋同为通用基建，差距只能在产品层拉开：交互习惯，以及打通工具与生态（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）。
- 中金在风险提示中写明「当前产品功能与交互体验较为接近」（[中金：消费级 AI 的破晓时分]({{< relref "/docs/industry/sources/community/2026-11-04-cicc-personal-agent-outlook" >}})）；AIX财经援引从业者称同类产品三个月左右可以复刻（[AIX财经：共识还是泡沫]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})）。

分歧落在入口与数据上。小易的说法是，选个人智能体先看想交出去的事在哪里发生，邮件、订单、工作群不会频繁换地方，形态由事情所在地决定（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）；他还指出执行路径的顺序由母公司的家底决定：千问背后有淘宝、UC，接口多、云电脑兜底，美国几家要办的事落在别人的网站上、没有接口，云电脑更靠前。一位匿名受访者把各家的底牌概括为：Meta 有社交触点，Google 有邮箱与搜索，苹果有终端和操作系统，OpenAI 靠通用模型、云端运行环境和连接器；国内阿里与蚂蚁接近交易和支付，腾讯接近社交与办公，华为控制操作系统入口，字节着力于手机界面与跨应用执行（[财经网科技：大厂比拼事务管理]({{< relref "/docs/industry/sources/media/2026-11-06-caijingwang-transaction-management" >}})）。

这也是各产品主题页反复出现的结论：连接器多继承宿主生态（[连接器]({{< relref "/analysis/connectors" >}})），隐私规则沿用宿主账户（[隐私]({{< relref "/analysis/privacy" >}})），开放范围跟着宿主订阅走（[开放与价格]({{< relref "/analysis/access-pricing" >}})）。

## 时间线：从开源项目到大厂集中发布

| 时间 | 事件 | 资料 |
| --- | --- | --- |
| 2025-03 | Manus 首发，云端任务执行器成为上一代代表 | [鸿煊：PA 到底新在哪]({{< relref "/docs/industry/sources/community/2026-11-06-hongxuan-what-is-new" >}}) |
| 2025-11 | OpenClaw 的前身出现，2026-01 底定名 OpenClaw；三个月内 GitHub 星标 24 万，国内称「小龙虾」 | [阿言er：产品形态到技术架构]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})、[ICT 厂商先赚到钱]({{< relref "/docs/industry/sources/media/2026-10-23-ict-vendors-profit-agent-wave-36kr" >}}) |
| 2025-12 | 豆包手机助手技术预览上线，微信出现登录异常、多家银行 App 触发风控 | [AI故事计划：二线厂更着急]({{< relref "/docs/industry/sources/media/2026-11-05-aigushijihua-second-tier-personal-agent" >}}) |
| 2025-12-29 | Manus 发布加入 Meta 的公告；2026-04 中国监管禁止这笔投资；2026-09-01 Manus 恢复独立运营 | [九款个人智能体横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}})、[潮涌AI：全球 Top15]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}}) |
| 2026-01 | Google 联合 Target、沃尔玛、Shopify 等推出通用商务协议 UCP | [具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})、[六款购物智能体排名]({{< relref "/docs/industry/sources/media/2026-11-21-forter-ai-shopping-agents-ranked" >}}) |
| 2026-02 | OpenClaw 作者 Peter Steinberger 加入 OpenAI，项目由非营利基金会维护 | [七款智能体对照]({{< relref "/docs/industry/sources/community/2026-11-29-grok-bot-muse-openclaw-dots-best-ai-agent" >}}) |
| 2026-05-19 | Google I/O 公布 Gemini Spark | [Gemini Spark 总览]({{< relref "/docs/gemini-spark/analysis" >}}) |
| 2026-06 | 微信小微开始灰度；苹果批准 Poke 上 Apple Messages for Business | [AI故事计划：二线厂更着急]({{< relref "/docs/industry/sources/media/2026-11-05-aigushijihua-second-tier-personal-agent" >}})、[短信类智能体合集]({{< relref "/docs/industry/sources/media/2026-10-24-techcrunch-text-message-agents" >}}) |
| 2026-07-23 | Cognition 宣布收购 Poke | [十五款个人助理对照]({{< relref "/docs/industry/sources/community/2026-10-03-15-personal-assistants-openassistant" >}}) |
| 2026-08-11 | xAI 发布 Grok Bot 测试版 | [小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}}) |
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
| 2026-11-24 | 字节小豆邀请制公测 | [个人智能体进入中国]({{< relref "/docs/industry/sources/media/2026-11-28-global-ai-pa-china-time-sina" >}}) |
| 2026-11-27 | 腾讯小元开启内测 | [个人智能体进入中国]({{< relref "/docs/industry/sources/media/2026-11-28-global-ai-pa-china-time-sina" >}}) |
| 2026-12-02 | Dots 从 Pro 下放到 Plus，并向欧洲经济区开放 | [Dots 总览]({{< relref "/docs/dots/analysis" >}}) |

几篇资料对这段时间有相近的概括：「八月到十月，十一个礼拜」，几家巨头接连推出同类产品（[热带草：一文读懂 PA]({{< relref "/docs/industry/sources/community/2026-11-10-redaicao-personal-agent-explainer" >}})）；据 Dealroom 2026 年 9 月的统计，仅在其筛选的样本中，当年就有 9 款大公司的个人智能体产品面向消费者上线（[王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}})）。一份开源先行的时间线是：Manus 2025-03、OpenClaw 2025-11、Manus 的 Telegram 智能体与 Hermes Agent 2026-02，随后大厂接连发布（[七款智能体对照]({{< relref "/docs/industry/sources/community/2026-11-29-grok-bot-muse-openclaw-dots-best-ai-agent" >}})）。

推断：从时间线看，开源项目先验证了常驻、记得你、在聊天软件里派活这套形态，大厂的贡献是托管与开箱即用，多篇资料把这一轮的关键进步归为产品化和云端托管（[海外独角兽：PA 社群讨论]({{< relref "/docs/industry/sources/community/2026-10-23-haiwaidujiaoshou-discussion" >}})、[程序员鱼皮：大厂为何卷]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})），而不是新的能力。Muse 与 Autopilot 都公开承认受 OpenClaw 启发或以它为原型（见 [Muse 总览]({{< relref "/docs/muse/analysis" >}})、[Microsoft Autopilot 总览]({{< relref "/docs/microsoft-autopilot/analysis" >}})）。

## 海外与国内：开放接口对超级 App

### 海外：服务分散，独立入口有价值

多篇资料用同一个对照解释 Muse 为什么在美国起量：美国互联网高度碎片化，用户在几十个网站、App 和邮件之间切换，账单汇到个人邮箱，网页仍是服务主力；邮件、日历、财务软件的接口较开放，智能体用连接器加浏览器就能提供不错的体验（[甲子光年：是不是好生意]({{< relref "/docs/industry/sources/media/2026-10-26-jazzyear-personal-agent-business" >}})、[海外独角兽：PA 社群讨论]({{< relref "/docs/industry/sources/community/2026-10-23-haiwaidujiaoshou-discussion" >}})、[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})）。甲子光年援引受访者称，美国人工成本高、愿意为比价付费（[甲子光年：是不是好生意]({{< relref "/docs/industry/sources/media/2026-10-26-jazzyear-personal-agent-business" >}})）。

海外的入口争夺因此发生在独立 App 和大模型公司之间：王安江的说法是，美国是独立 App 和大模型公司在争入口，中国是超级 App 把 Agent 长进自己的生态（[王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}})）。

### 国内：超级 App 的围墙

国内的个人信息、支付和生活服务集中在微信、支付宝、淘宝、美团等少数超级 App，独立产品难以读取（[海外独角兽：PA 社群讨论]({{< relref "/docs/industry/sources/community/2026-10-23-haiwaidujiaoshou-discussion" >}})）。36氪把障碍概括为三个悖论：效率（超级 App 已把生活需求打包，路径极短）、决策（消费决策多在浏览中产生）、权限（核心服务锁在生态围墙里）（[Muse 入口与伪命题]({{< relref "/docs/industry/sources/media/2026-10-14-muse-china-false-proposition" >}})）。

最直接的证据是豆包手机助手。2025 年 12 月技术预览上线后微信出现登录异常、多家银行 App 触发风控；2026 年 9 月字节推出 SAEP 规则，让应用在 30 天公示期内声明是否接受屏幕自动化操作，10-14 期满时有 155 款应用声明拒绝，一周后增至 166 款（[AI故事计划：二线厂更着急]({{< relref "/docs/industry/sources/media/2026-11-05-aigushijihua-second-tier-personal-agent" >}})、[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）。智东西统计，拒绝名单里有微信、QQ、腾讯会议、元宝、WorkBuddy 等 66 款腾讯系应用，淘宝、支付宝、高德地图、千问等 23 款阿里系应用（[Agent 遭集体拉黑]({{< relref "/docs/industry/sources/media/2026-10-21-36kr-agents-blocked" >}})）。有作者的评语是，字节自己是超级 App 的主人，照样被拦在别人门外（[AGENT2048：中国为何安静]({{< relref "/docs/industry/sources/community/2026-10-14-agent2048-china-quiet" >}})）。

政策随后收紧。工信部办公厅 10 月 24 日印发、11 月 6 日公布的 42 号文要求，未经应用开发者电子签名声明同意，智能体不得强制调用应用，国内手机终端智能体调用由「默认允许、可声明退出」翻转为「默认禁止、显式同意」（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})；对隐私一侧的影响见[隐私]({{< relref "/analysis/privacy" >}})）。

### 国内大厂各守自家生态

在这样的环境里，国内大厂的产品都先在自家生态里做事（[王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}})、[Muse 入口与伪命题]({{< relref "/docs/industry/sources/media/2026-10-14-muse-china-false-proposition" >}})、[个人智能体进入中国]({{< relref "/docs/industry/sources/media/2026-11-28-global-ai-pa-china-time-sina" >}})）：

| 厂商 | 产品 | 截至资料日期的状态 | 依托的生态 |
| --- | --- | --- | --- |
| 阿里 | 千问Go! | 9-22 云栖大会宣布，10-13 开放体验申请，内嵌千问 App | 淘宝、支付宝、飞猪、高德 |
| 蚂蚁 | 灵光 2.0 | 10-27 全量开放（跟踪产品） | 支付宝旁的服务，接入钉钉、飞书、米家 |
| 腾讯 | 小微、小元、LightVela、WorkBuddy | 小微 6 月起在微信内灰度，11-18 财报会称日互动用户 3,000 万；小元 11-27 内测；LightVela 云端托管 Hermes；WorkBuddy 做办公（跟踪产品） | 微信、小程序、腾讯办公 |
| 字节 | 小豆 | 前身是 4 月起内测的 Spell 项目，11-24 邀请制公测，与豆包账号打通 | 豆包、抖音、飞书等约 45 个应用 |
| 小米 | 超级小爱 2.0 | 随小米 18 Pro 发布，端侧模型 | 手机系统工具 |

出处：千问Go! 见[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})、[潜在工作室：从回答到跟进]({{< relref "/docs/industry/sources/community/2026-11-10-qianzai-answer-to-follow-up" >}})；小微日互动见[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})；小元、小豆见[个人智能体进入中国]({{< relref "/docs/industry/sources/media/2026-11-28-global-ai-pa-china-time-sina" >}})、[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})；LightVela 见[8 款私人助理差异]({{< relref "/docs/industry/sources/community/2026-12-01-personal-agent-eight-assistants" >}})；小米见[王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}})。

智东西把千问Go! 的做法概括为「在围墙内做管家」：优先在淘宝、支付宝生态里打通代办，不碰外部 App，规避风控对抗（[Agent 遭集体拉黑]({{< relref "/docs/industry/sources/media/2026-10-21-36kr-agents-blocked" >}})）。即便是同一集团也有边界：AI故事计划指出，蚂蚁与阿里在股权和业务上联系紧密，灵光与淘宝之间的数据、权限、服务边界仍在（[AI故事计划：二线厂更着急]({{< relref "/docs/industry/sources/media/2026-11-05-aigushijihua-second-tier-personal-agent" >}})）。小豆一方据称承认做不到灵光那种与阿里电商连接的程度，转而侧重内容创作（[个人智能体进入中国]({{< relref "/docs/industry/sources/media/2026-11-28-global-ai-pa-china-time-sina" >}})，现场转述、身份未证实）。

一个开放的例外是高德打车：它通过标准 MCP 与 Skill 接入小豆，下单确认在小豆里完成，账号、支付与售后留在高德体系，而一个月前高德地图还在拒绝豆包手机助手 GUI 操作的名单上（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）。推断：同一家平台拒绝屏幕代操作、却接受标准接口接入，说明平台在意的是交易与售后是否留在自己体系内，而不是智能体本身。

### 对国内前景的判断分歧很大

| 判断 | 代表资料 |
| --- | --- |
| 个人向的通用助手在中国走不通，应转向垂直行业或出海 | K姐研究社称是「错位的生意」（[K姐研究社：错位的生意]({{< relref "/docs/industry/sources/community/2026-10-20-kjie-mismatched-business" >}})）；周某人认为办公 Agent 比个人 Agent 容易做（[周某人随笔：在中国难火]({{< relref "/docs/industry/sources/community/2026-10-25-zhoumouren-why-hard-in-china" >}})） |
| 会以生态内嵌的形态存在，不会有一个独立助手统一天下 | [Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})、[Muse 入口与伪命题]({{< relref "/docs/industry/sources/media/2026-10-14-muse-china-false-proposition" >}})、[Agent 遭集体拉黑]({{< relref "/docs/industry/sources/media/2026-10-21-36kr-agents-blocked" >}}) |
| 平台与手机厂商会在商业协议里拼出个人智能体 | 「中国的 Personal Agent，很可能是在一张张商业协议里拼出来的」（[AGENT2048：中国为何安静]({{< relref "/docs/industry/sources/community/2026-10-14-agent2048-china-quiet" >}})） |
| 二三名会倒逼龙头开放（美团不开放则京东外卖愿意） | [明义价值观：穿透 AI 产业链]({{< relref "/docs/industry/sources/community/2026-10-31-mingyi-personal-agent-industry-chain" >}}) |
| 中国会迎来主场：拼场景、体验和用户规模，是中国互联网擅长的 | [个人智能体进入中国]({{< relref "/docs/industry/sources/media/2026-11-28-global-ai-pa-china-time-sina" >}}) |

开放的时间表同样没有共识：LinkAI 创始人称国内 App 围墙「短期肯定不会」开放，长期可能要几年；UniCone 的 CEO 认为别的平台一开放流量就会过去，平台最终会开放接口（[中国版 Muse 有多远]({{< relref "/docs/industry/sources/media/2026-11-01-china-muse-how-far-163" >}})）。

推断：海外与国内的差别不在模型或技术，而在服务掌握在谁手里。海外的跟踪产品可以像 Muse 一样跨平台穿行，代价是被单个平台（亚马逊）封堵；国内大厂的产品在自家生态里办得成事，代价是出不了自家的墙。两边都还没有出现既能跨平台、又不被拦的做法。

## 平台之间：拦截、开放与协议

### 拦截

| 平台 | 对象 | 时间与做法 | 资料 |
| --- | --- | --- | --- |
| 亚马逊 | Muse | 9 月底发现 Muse 能访问其平台后要求 Meta 主动排除，被拒后封堵，用户收到「违反了亚马逊的使用条款」的提示；甲子光年记为 9-20 | [巨头押注个人智能体]({{< relref "/docs/industry/sources/media/2026-11-08-china-newsweek-personal-agents" >}})、[甲子光年：是不是好生意]({{< relref "/docs/industry/sources/media/2026-10-26-jazzyear-personal-agent-business" >}}) |
| 亚马逊 | 多款智能体 | a16z 10-22 至 11-08 的购物测试中，Muse、Instinct、Dots 每次被挡，只有 Grok Bot 走到购物车 | [B2A 经济：智能体购物]({{< relref "/docs/industry/sources/community/2026-11-23-b2a-economy-how-agents-buy" >}}) |
| 亚马逊 | Perplexity | 起诉并一度拿到临时禁令，上诉法院 8 月撤销，法律边界仍不清楚 | [Agent 遭集体拉黑]({{< relref "/docs/industry/sources/media/2026-10-21-36kr-agents-blocked" >}})、[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}}) |
| 航司与金融机构 | 外部智能体 | 据转述，达美禁止代订机票，摩根大通、嘉信理财阻止访问账户；美联航 11 月表示不允许个人 AI 助手订票；Wells Fargo 在服务协议里写了第三方 AI Agent 条款 | [Agent 遭集体拉黑]({{< relref "/docs/industry/sources/media/2026-10-21-36kr-agents-blocked" >}})、[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})、[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}}) |
| 淘宝 | Dots | 在云端浏览器里拦截访问 | [奈势AI：到底能干什么]({{< relref "/docs/industry/sources/community/2026-10-15-naishi-what-can-it-do" >}}) |
| 国内 155 款以上应用 | 豆包手机助手 | 见上节 | [具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})、[Agent 遭集体拉黑]({{< relref "/docs/industry/sources/media/2026-10-21-36kr-agents-blocked" >}}) |

拦截的理由各方说法不同。亚马逊称第三方应用「应当公开透明地运作，并尊重服务提供商是否参与的决定」（[中国版 Muse 有多远]({{< relref "/docs/industry/sources/media/2026-11-01-china-muse-how-far-163" >}})）；甲子光年认为原因在广告，亚马逊上一年站内广告收入达 686 亿美元，外部智能体跳过广告位会动摇这套模式（[甲子光年：是不是好生意]({{< relref "/docs/industry/sources/media/2026-10-26-jazzyear-personal-agent-business" >}})）。也有分析指出，很多拦截机制并不专门针对智能体，智能体只是同样触发了反机器人规则（[Agent 遭集体拉黑]({{< relref "/docs/industry/sources/media/2026-10-21-36kr-agents-blocked" >}})）。

### 开放

| 平台 | 开放给谁 | 做法 | 资料 |
| --- | --- | --- | --- |
| Shopify | Muse、Claude Duet、Grok Bot、Instinct 首批 | 10-28 把 Shop Pay 结账放进个人智能体，首次覆盖非 Shopify 商店；11 月起每家商店自动发布 Poppy 文件 | [Shop Pay 进 Muse]({{< relref "/docs/industry/sources/media/2026-10-31-allthingsmuse-shop-pay-off-platform" >}})、[Poppy 1.0 发布]({{< relref "/docs/industry/sources/community/2026-11-13-releasing-personal-agent-protocol-1-0" >}}) |
| 沃尔玛 | 智能体 | 10 月宣布开设专门购物通道，为每个智能体建档并设消费上限 | [巨头押注个人智能体]({{< relref "/docs/industry/sources/media/2026-11-08-china-newsweek-personal-agents" >}}) |
| 温德姆 | Muse、OpenAI、Instinct | 经中央预订系统直接提供房态和价格，把智能体看作「一种新类型的客人」 | [温德姆开放库存]({{< relref "/docs/industry/sources/media/2026-10-22-skift-wyndham-ai-booking-agents" >}}) |
| Hertz | Muse | 11-13 经 Decagon 个人智能体网关开智能体对智能体通道，由 Hertz 决定开放哪些请求 | [Hertz 接入 Muse]({{< relref "/docs/industry/sources/community/2026-11-13-hertz-decagon-gateway-muse" >}}) |
| Uber | 各家 | CEO 称「每一家 AI 系统公司都在和我们谈」，把智能体看作触达平台的另一个机会 | [TechCrunch：Uber 的智能体订单]({{< relref "/docs/industry/sources/media/2026-11-04-techcrunch-uber-agent-orders" >}}) |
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
| 豆包 SAEP、42 号文 | 字节；工信部 | 国内应用声明是否接受自动化操作，后由政策改为须经同意 | [具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}}) |

对 OpenAI 是否加入 Poppy，两份资料说法不一：Sierra 10-09 的更新把 OpenAI 列为新增设计伙伴（[Poppy 协议发布]({{< relref "/docs/industry/sources/community/2026-10-06-introducing-personal-agent-protocol" >}})），智东西 10-21 的报道称 OpenAI、Anthropic「暂未入局」，利益分配尚未谈妥（[Agent 遭集体拉黑]({{< relref "/docs/industry/sources/media/2026-10-21-36kr-agents-blocked" >}})）。Alpha Flow 的判断是，这些路线有合作也有重叠，不是几个泾渭分明的阵营，Shopify、Stripe 同时押了好几套（[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})）。

Forter 的订单数据显示协议还不是主路：最新完整一周（自 11-23）的智能体订单 81% 经商店自有页面完成，19% 经协议；Muse、Grok、Instinct 都像购物者一样走商店页面，ChatGPT 两者兼有，Google 只走协议（[智能体黑五 2026]({{< relref "/docs/industry/sources/media/2026-11-24-forter-agentic-bfcm-2026" >}})、[六款购物智能体排名]({{< relref "/docs/industry/sources/media/2026-11-21-forter-ai-shopping-agents-ranked" >}})）。推断：在协议成为主路之前，拦截与反拦截仍会是主要的接入方式，这也是 Muse、Dots 等更依赖云端浏览器的原因（见[运行环境]({{< relref "/analysis/runtime" >}})）。

### 公司之间的其他关系

- **模型公司之间既竞争又合作。** Grok Bot 10-07 起按任务选后端模型并采用 Claude Opus 5.5，而当年 2 月马斯克还在 X 上称 Anthropic「misanthropic and evil」（[程序员鱼皮：大厂为何卷]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})）；Grok Bot 工程师与 OpenAI Codex 负责人曾在 X 上互相讥讽，前者称 OpenAI 没有算力（[AI新榜：普通人需要吗]({{< relref "/docs/industry/sources/media/2026-10-12-aixinbang-do-people-need" >}})）。
- **OpenClaw 与大厂。** OpenClaw 作者 2 月加入 OpenAI，项目由 OpenClaw Foundation 维护，OpenAI 是捐赠者而不是所有者（[九款个人智能体横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}})、[七款智能体对照]({{< relref "/docs/industry/sources/community/2026-11-29-grok-bot-muse-openclaw-dots-best-ai-agent" >}})）；有作者据此称 Dots「有几分龙虾的影子」（[AI问消：Agent 家谱与选购]({{< relref "/docs/industry/sources/community/2026-11-09-aiwenxiao-personal-agent-family-tree" >}})）。
- **大厂之间的集成。** Dots 与微软 Agent 365 集成（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})、[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})）；Manus 主要基于 Claude 和 Qwen 等其他公司的模型（[七款智能体对照]({{< relref "/docs/industry/sources/community/2026-11-29-grok-bot-muse-openclaw-dots-best-ai-agent" >}})）。
- **在企业通信里竞争。** UC Today 指出 Dots 与 Grok Bot 的 Team Bots 可以在 Teams、Slack 里使用，Duet 与 Tasks in Gemini 跳过了 Teams，「身处 Teams 曾经是护城河。现在不是了。」（[UC Today 11-18]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}})）。

## 资本、收购与整合

资本与收入的数字见[商业与规模]({{< relref "/analysis/business" >}})，这里只列与格局有关的几件事：

- **资本集中在少数创业公司。** Instinct 9 月完成 10 亿美元 C 轮、估值 100 亿美元（[十五款个人助理对照]({{< relref "/docs/industry/sources/community/2026-10-03-15-personal-assistants-openassistant" >}})）；Dealroom 统计 49 家个人智能体创业公司在 2026 年前 9 个月有 21 家获得融资，总额 18 亿美元（[硬氪：Agent 电脑硬件]({{< relref "/docs/industry/sources/media/2026-11-11-yingke-agent-computer-hardware" >}})）。Town 10 月以 10 亿美元估值完成 1.08 亿美元 B 轮（[十五款个人助理对照]({{< relref "/docs/industry/sources/community/2026-10-03-15-personal-assistants-openassistant" >}})），Nous Research 10 月以 15 亿美元估值完成 9,000 万美元 B 轮（[七款智能体对照]({{< relref "/docs/industry/sources/community/2026-11-29-grok-bot-muse-openclaw-dots-best-ai-agent" >}})）。
- **收购与反收购。** Cognition 7 月以「低九位数」收购 Poke（[潮涌AI：全球 Top15]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}})）；Meta 2025 年底宣布收购 Manus，2026 年 4 月中国监管作出禁止投资决定，创始团队回购股份、腾讯成为最大股东，Manus 9 月恢复独立（[潮涌AI：全球 Top15]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}})）。潮涌AI 把这两件事看作「整合已经开始」，并称「巨头不会坐着等创业公司拿走入口」（[潮涌AI：全球 Top15]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}})）。Instinct 创始人称已有大型科技公司有收购兴趣，他选择不卖（见 [Instinct 总览]({{< relref "/docs/instinct/analysis" >}})）。
- **大厂给竞争对手投钱。** Today 的投资方同时有腾讯和蚂蚁，两家都在做自己的个人智能体；王安江解读为大厂在为「用户最终选择不属于任何平台的 Agent」买一份期权（[王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}})）。小易指出，腾讯、蚂蚁投了 Today，微信、淘宝却都不向它开放（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）。

## 大厂为什么下场，创业公司还剩哪些位置

### 大厂：入口与防守

多数分析把大厂的动机归为入口。几种说法是：个人智能体「比App Store更底层，比搜索引擎更前置」（[AI新榜：普通人需要吗]({{< relref "/docs/industry/sources/media/2026-10-12-aixinbang-do-people-need" >}})）；谁成为用户「告诉」的对象，谁就握住下一代入口（[亨利笔记：AI 的云端身体]({{< relref "/docs/industry/sources/community/2026-10-08-henry-chatgpt-to-muse-cloud-body" >}})）；搜索和微信分发的是信息和流量，个人智能体分发的是行动（[潮涌AI：全球 Top15]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}})）。

另一类分析强调防守。生活有变量认为，大厂要守的是与用户的直接关系，「平台拿到一笔订单，和平台掌握这笔订单的选择过程，价值并不相同」；大厂还额外背着一笔旧业务可能失去用户的账（[生活有变量：大厂的防守战]({{< relref "/docs/industry/sources/community/2026-10-30-shenghuoyoubianliang-big-tech-defense" >}})）。AGENT2048 的说法更直接：智能体靠减少用户停留创造价值，恰是靠停留赚钱的平台的损失，所以「最有能力做它的公司，恰恰最不愿意把用户的代理权交出去」（[AGENT2048：中国为何安静]({{< relref "/docs/industry/sources/community/2026-10-14-agent2048-china-quiet" >}})）。

还有两种动机：模型公司做智能体的直接逻辑是让更多人使用模型和 Token（[腾讯科技：PA 这次能成吗]({{< relref "/docs/industry/sources/media/2026-10-26-tencent-tech-can-it-work" >}})）；大厂把半成品推给用户，是为了拿到真实任务的轨迹和反馈，用于迭代模型与产品（[极客公园：创业者的机会]({{< relref "/docs/industry/sources/media/2026-11-09-geekpark-startup-chance" >}})）。

### 创业公司：中立、垂直与服务层

关于创业公司的空间，资料里的判断分成三类：

- **悲观。** 明义价值观称「通用agent是大厂的特权」（[明义价值观：穿透 AI 产业链]({{< relref "/docs/industry/sources/community/2026-10-31-mingyi-personal-agent-industry-chain" >}})）；极客公园记录的一轮讨论后的共识是「Personal Agent 的机会是大厂的，创业者基本没戏」，作者本人对此存疑（[极客公园：创业者的机会]({{< relref "/docs/industry/sources/media/2026-11-09-geekpark-startup-chance" >}})）。受访的投资人和从业者短期更看好大厂：安全合规更可信、生态接口多、扛得住算力与运营成本（[AIX财经：共识还是泡沫]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})）。Z Finance 认为大厂「在用生态防御的零花钱打仗」，独立创业公司押上全部身家（[Z Finance：齐俊元与伪命题]({{< relref "/docs/industry/sources/media/2026-10-21-zfinance-qi-junyuan-today" >}})）。
- **中立与跨平台。** 中金认为独立助手的优势在跨生态整合和利益对齐，劣势是缺少流量入口、服务受平台授权限制（[中金：消费级 AI 的破晓时分]({{< relref "/docs/industry/sources/community/2026-11-04-cicc-personal-agent-outlook" >}})）；二阶变量等作者认为大厂平台像推荐系统，中立的第三方智能体有空间（见 [Today 总览]({{< relref "/docs/today/analysis" >}})）。Instinct 创始人把自己定位为交易网络而非广告生意（见 [Instinct 总览]({{< relref "/docs/instinct/analysis" >}})）。
- **垂直与服务层。** 甲子光年认为通用个人智能体会成为巨头与融资能力极强的创业公司烧钱争夺的战场，「垂直细分」或是创业公司的最优解（[甲子光年：是不是好生意]({{< relref "/docs/industry/sources/media/2026-10-26-jazzyear-personal-agent-business" >}})）；王安江给出三个不必正面迎战大厂的方向：垂直个人智能体、做智能体背后的服务商、从个人智能走向组织智能（[王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}})）。西奥认为记忆不是壁垒，用户的「托付史」才是可积累的资产（[西奥：旧概念的新赌注]({{< relref "/docs/industry/sources/community/2026-11-08-xiao-old-concept-new-bet" >}})）；极客公园的作者认为个人智能「赢家不通吃」，理由是偏好分散、用户未必愿意全盘托付一家公司（[极客公园：创业者的机会]({{< relref "/docs/industry/sources/media/2026-11-09-geekpark-startup-chance" >}})）。

推断：跟踪产品里的四家创业公司各自对应一种位置。Instinct 与 Poke 住在苹果、Meta、运营商的消息渠道上，Cue 给智能体发独立身份，Today 做记忆与主动；四家都没有自己的交易或支付体系，能办多少事取决于平台和协议开不开门（见[交互渠道]({{< relref "/analysis/channels" >}})、[连接器]({{< relref "/analysis/connectors" >}})）。Poke 已被收购，Manus 经历过一次被收购又被叫停，说明这一位置的独立性本身也不稳定。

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
| Perplexity Computer、Claude Cowork | Perplexity；Anthropic | 桌面加云端的混合形态 | 与托管云形态并列的另一种运行方式 | [九款个人智能体横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}}) |

TechCrunch 的短信类智能体合集（11-21 版）列了 24 款，从通用助手到家庭、旅行、职业、内容创作等垂直方向都有（[短信类智能体合集]({{< relref "/docs/industry/sources/media/2026-10-24-techcrunch-text-message-agents" >}})），说明「住在消息应用里」已是创业公司最拥挤的一条路线。

## 资料缺口

- **没有一手的市场份额或用户规模对照。** 现有对照只有 Forter、DataDome 的购物订单口径和 Enterpret 的社区声量口径，各家官方规模单位不同（见[商业与规模]({{< relref "/analysis/business" >}})）。
- **国内大厂产品没有纳入跟踪。** 千问Go!、小豆、小微、小元的资料都来自 industry 文章的转述，没有官方发布稿和用户实测；国内格局的判断主要依赖二手资料。
- **平台拦截的一手说明不足。** 亚马逊封堵 Muse、美联航与达美的限制多经转述，日期有 9-20 与 9 月底两种写法；淘宝拦截 Dots 只有一篇社区实测。
- **协议成员的变化缺少核对。** OpenAI、Anthropic 是否加入 Poppy 两份资料说法不一；ACP、UCP、AP2 的采用情况只有 Forter 的结账方式数据。
- **42 号文原文未收。** 现有说法来自具体深刻的转述。
- **苹果的位置不清楚。** 多篇资料把苹果看作掌握终端与操作系统的潜在参与者，但资料库里没有苹果相关产品的一手资料。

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

资本与竞争策略：

- [潮涌AI：全球 Top15]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}})：全球创业公司 Top15、整合与收购
- [生活有变量：大厂的防守战]({{< relref "/docs/industry/sources/community/2026-10-30-shenghuoyoubianliang-big-tech-defense" >}})、[极客公园：创业者的机会]({{< relref "/docs/industry/sources/media/2026-11-09-geekpark-startup-chance" >}})、[西奥：旧概念的新赌注]({{< relref "/docs/industry/sources/community/2026-11-08-xiao-old-concept-new-bet" >}})、[Z Finance：齐俊元与伪命题]({{< relref "/docs/industry/sources/media/2026-10-21-zfinance-qi-junyuan-today" >}})：大厂防守、创业公司的位置

各产品的定位与竞争见各产品总览，本页不重复列出。
