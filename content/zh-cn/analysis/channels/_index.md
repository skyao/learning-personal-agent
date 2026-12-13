---
title: "交互渠道"
linkTitle: "交互渠道"
weight: 50
analyzedAt: 2026-12-05
products: [muse, dots, claude-duet, grok-bot, manus-cue, lingguang, today, gemini-spark, instinct, workbuddy, microsoft-autopilot, poke]
description: >
  12 个产品的入口分三种：大多数以自有 App 或宿主平台为主入口，再向外延伸到消息应用、团队工具和电话；Instinct、Poke 不做独立 App，只住在 iMessage、WhatsApp、短信里。截至 2026-12-05 的资料，分歧集中在两点：消息渠道的门握在苹果、Meta、运营商和微信手里，各家接入的条件与稳定性差别很大；智能体对外以自己的身份（独立邮箱、号码）还是以用户本人的名义沟通，各家做法不同，而 9 月以来多家补上了智能体自己的邮箱和代打电话。
---

## 概要

- **入口分三种，以自有 App 和宿主平台为主。** Muse、Claude Duet、Grok Bot、Manus Cue、灵光、Today、WorkBuddy 有自己的应用；Dots、Gemini Spark、Microsoft Autopilot 内置在 ChatGPT、Gemini 应用和 Microsoft 365 Copilot 里；只有 Instinct 和 Poke 不做独立 App，把消息应用当作全部界面。Today 3 月试过只住在 IM 里的形态，因缺少图形界面难以引导用户、拿不到设备权限而放弃。
- **几乎所有产品都在向外延伸。** 发布后陆续加入的渠道有：Dots 的短信测试版（10-28）、Muse 的 Instagram 私信（11-24）、灵光的微信和 QQ（11-12）、Gemini 的短信与邮件入口（11-17）、Grok Bot 的会议渠道（11-11）、WorkBuddy 的企业微信机器人（10-14）。只有 Claude Duet 截至 12 月仍不进任何外部消息渠道。
- **消息渠道的门不在产品手里。** Poke 花了几个月满足苹果的审批条件，成为 Apple Messages for Business 上首个获批的 AI 智能体；Meta 2026-01-15 起禁止通用助手使用 WhatsApp Business 平台，Poke 改用 Telegram 兜底，Instinct 11-01 在 WhatsApp 上停摆两天；Dots 的短信经第三方服务商 Linq 收发，至今只对部分 Pro 用户开放；国内的微信入口由腾讯开放的 ClawBot 决定。
- **智能体的身份分两条路线，正在靠拢。** 一条是给智能体自己的邮箱、号码（Manus Cue、Instinct、Poke、WorkBuddy、Microsoft Autopilot），另一条是借用户已有的账号代发（Claude Duet、Gemini Spark、Today、灵光）。9 月以来 Muse 推出 @muse.ai 邮箱，Grok Bot 可认领 mail.grokbot.com 地址，Dots 12-02 预告独立邮箱；同时，以用户名义代发时怎样向对方披露 AI，只有少数产品做了默认标识。
- **代打电话从 9 月起成为标配，但只打给商家。** Instinct（09-16）、Muse（11-12 正式开放）、Gemini（11-17）、Grok Bot、Manus Cue 都能代用户打电话，范围基本限于美国的商家；Muse 拒拨个人号码，国内的小豆也不支持私人号码。Dots 和 Claude Duet 不能主动打出电话。
- **团队渠道成了另一条主线。** Dots、Grok Bot 进 Slack（Grok Bot 还进 Teams），Microsoft Autopilot 走 Teams 与邮件，WorkBuddy 进企业微信通讯录；Grok Bot 1.0 能加入 Meet、Zoom、Teams 会议。进群之后要解决的是谁能指挥它、群里看不看得到私人信息：Dots 只听所有者，Grok Bot 群聊里不出审批卡与草稿，Autopilot 的群组场景截至 12-03 仍「尚未完全支持」。
- **多渠道共用一个智能体，但审批多半要回到主应用。** Dots、Muse、WorkBuddy 都强调各入口通向同一个智能体、共享记忆；Dots 在短信或 Slack 里需要批准时发链接回 ChatGPT。只有 Instinct 把审批也放在对话里，回复什么它就做什么，代价是用户看不清它在做什么。

## 各家做法对照

| 产品 | 主入口 | 外部渠道（截至 2026-12-05 的资料） | 智能体自己的身份 | 对外以谁的名义 | 详见 |
| --- | --- | --- | --- | --- | --- |
| Muse | Muse App、muse.ai、Mac、Chrome 扩展 | WhatsApp（各市场不一）、Instagram 私信（五国）、实时语音、Charm | @muse.ai 邮箱（11-10 起）；商家电话来电显示 META | 邮件、电话用自己的身份；短信、WhatsApp、Messenger 代发时是用户本人 | [Muse：交互渠道]({{< relref "/docs/muse/analysis/channels" >}}) |
| Dots | ChatGPT 移动、桌面、桌面网页 | Slack、短信（iMessage / RCS，部分 Pro）、iOS 小组件、CarPlay 通话；Teams 已从 11-28 的官方文档中删去 | 可有 Slack 身份；独立邮箱 12-02 预告「即将推出」 | 可用所有者的账户行事，也可用自己的 Slack 身份 | [Dots：交互渠道]({{< relref "/docs/dots/analysis/channels" >}}) |
| Claude Duet | 独立应用（iOS、Android、claude.ai），桌面侧边栏 | 无；CarPlay 语音 | 无 | 经批准从用户账号发邮件、Slack 消息，带「sent with Claude」标签 | [Claude Duet：交互渠道]({{< relref "/docs/claude-duet/analysis/channels" >}}) |
| Grok Bot | 桌面与手机应用 | X Chat、X 帖子 @bot、Slack、Teams、Meet / Zoom / Teams 会议、CarPlay 与 Tesla | mail.grokbot.com 永久地址；代打商家电话（美国） | 非当场要求的外发邮件一律停在草稿 | [Grok Bot：交互渠道]({{< relref "/docs/grok-bot/analysis/channels" >}}) |
| Manus Cue | 类即时通信的独立应用 | iMessage、Telegram、LINE、Slack（官网另提 WhatsApp）；商家二维码 | 每个智能体 @bot.cue.im 邮箱；共用外呼线路与按月租的专用号码 | 智能体自己，邮件带「Sent on behalf of」页脚 | [Manus Cue：交互渠道]({{< relref "/docs/manus-cue/analysis/channels" >}}) |
| 灵光 | 灵光 App、LingGuang.com | 微信 ClawBot、QQ 机器人（11-12 起）、企业微信（11-20） | 无 | 借用户已授权的钉钉、飞书、邮箱，发出前确认或被拦截 | [灵光：交互渠道]({{< relref "/docs/lingguang/analysis/channels" >}}) |
| Today | 自有 App（桌面、移动、网页） | 国内版绑定微信；国际站 WhatsApp 标为 Soon | 无 | 用户名义，先经确认 | [Today：交互渠道]({{< relref "/docs/today/analysis/channels" >}}) |
| Gemini Spark | Gemini 应用的 Chat / Task 切换 | 短信（RCS）、gemini@google.com、Google Messages 测试版（均限美国） | 无；短信与电话用 Google 的号码 | 用户的 Gmail；代打电话时声明是 AI 助手 | [Gemini Spark：交互渠道]({{< relref "/docs/gemini-spark/analysis/channels" >}}) |
| Instinct | 无独立 App；网页工作区管设置 | iMessage、WhatsApp、短信、电话、邮件；iMessage 群聊 | 自己的 iPhone、WhatsApp 账号、邮箱 | 智能体自己 | [Instinct：交互渠道]({{< relref "/docs/instinct/analysis/channels" >}}) |
| WorkBuddy | 桌面客户端 | 手机 App；微信、企业微信、QQ、飞书、钉钉五种「助理」（12-08 版帮助页删去微信客服号）；企业微信通讯录机器人 | agent.qq.com 邮箱 | 自己的邮箱；回复、转发须确认 | [WorkBuddy：交互渠道]({{< relref "/docs/workbuddy/analysis/channels" >}}) |
| Microsoft Autopilot | Copilot 网页或桌面应用 | Teams 一对一、邮件；移动端借 Microsoft 365 Copilot、Teams、Outlook | 名称、头像、邮箱、日历、Entra 代理身份 | 一对一可用所有者身份，自主工作或对他人只用自己的身份 | [Microsoft Autopilot：交互渠道]({{< relref "/docs/microsoft-autopilot/analysis/channels" >}}) |
| Poke | 无独立 App | Apple Messages、Telegram、WhatsApp、RCS（各处列法不一） | 以「新联系人」出现；可认领 @poke.com 邮箱 | 资料未说明代发时如何标识 | [Poke：交互渠道]({{< relref "/docs/poke/analysis/channels" >}}) |

## 三种入口：自有应用、宿主平台、只住在消息里

**自有应用或宿主平台是多数。** 十个产品以应用为主入口，差别在应用是不是新的。Dots、Gemini Spark、Microsoft Autopilot 没有独立应用，分别作为 ChatGPT 的一个标签页、Gemini 输入框旁的 Chat / Task 切换和 Copilot 主页左侧的一项出现（[Dots：交互渠道]({{< relref "/docs/dots/analysis/channels" >}})、[Gemini Spark：交互渠道]({{< relref "/docs/gemini-spark/analysis/channels" >}})、[Microsoft Autopilot：交互渠道]({{< relref "/docs/microsoft-autopilot/analysis/channels" >}})）。Muse、Claude Duet、Grok Bot、Manus Cue、灵光、Today、WorkBuddy 各有独立应用，Grok Bot 与 Manus Cue 的界面直接模仿消息应用：联系人列表里是一个个 Bot 或智能体，可以单聊、拉群（[Grok Bot：交互渠道]({{< relref "/docs/grok-bot/analysis/channels" >}})、[Manus Cue：交互渠道]({{< relref "/docs/manus-cue/analysis/channels" >}})）。AgentConnect 把这些界面归为两类：Grok Bot 侧边栏列多个 Bot，Duet 是 Everything 主对话加主题频道，Muse 与 Dots 是一个主聊天加状态视图（[AgentConnect：路由与权限]({{< relref "/docs/industry/sources/community/2026-11-23-agentconnect-always-on-routing" >}})）。

**只住在消息里的是少数。** Instinct 官网称「没有新的界面」，用户在 iMessage、WhatsApp、短信、电话和邮件里联系它（[Instinct：交互渠道]({{< relref "/docs/instinct/analysis/channels" >}})）；Poke 让用户在网站输入手机号，然后直接给用户发消息，手机号就是账户身份（[Poke：交互渠道]({{< relref "/docs/poke/analysis/channels" >}})）。在跟踪的 12 个产品之外，这条路线并不小众：潮涌AI 的 15 家榜单里「15家里有七家住在短信、iMessage或WhatsApp里」（[潮涌AI：全球 Top15]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}})），TechCrunch 10 月的短信类智能体合集收了 24 款，Caddy、Maverick、Miso、Tomo 等只用 iMessage，Ask Proxy 只用短信（[TechCrunch：短信类智能体合集]({{< relref "/docs/industry/sources/media/2026-10-24-techcrunch-text-message-agents" >}})）。自托管的 OpenClaw、Hermes Agent 则把渠道数量当卖点，Rework 称 OpenClaw 网站列出 29 个渠道，MarkTechPost 称其 v2026.6 支持 26 个，两处口径不同（[Rework：九款个人智能体横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}})、[MarkTechPost：最佳个人智能体对照]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})）。

**国内产品借微信，但只是消息入口。** 灵光 11-12 起经微信 ClawBot 在微信私聊收发任务，这是它第一次有 App 以外的对话渠道；Today 国内版可以绑定微信，霞光AI实验室称这个连接只做消息入口，不能读聊天记录、朋友圈和通讯录；WorkBuddy 把微信、企业微信、QQ、飞书、钉钉都做成手机上的「遥控器」，执行仍在电脑上（[灵光：交互渠道]({{< relref "/docs/lingguang/analysis/channels" >}})、[Today：交互渠道]({{< relref "/docs/today/analysis/channels" >}})、[WorkBuddy：交互渠道]({{< relref "/docs/workbuddy/analysis/channels" >}})）。小易认为微信、淘宝不向 Today 这类独立产品开放，独立 Agent 在国内能做深的只剩办公室里的工作（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）。

**为什么不都只住在消息里。** Today 团队 3 月试过只住在 IM 里、没有独立 App 的形态，因为缺少图形界面难以引导用户、拿不到设备权限而放弃（[Today：交互渠道]({{< relref "/docs/today/analysis/channels" >}})）。Instinct 的评测两极分化：The Verge、Android Authority 称赞它像真人一样回消息，WIRED 称纯短信是「无法接受的缺陷」，Business Insider 嫌订一份沙拉要 9 条短信（[Instinct：交互渠道]({{< relref "/docs/instinct/analysis/channels" >}})）。DEV 的对比称这种形态便利但难审计（[DEV：六款主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}})）。Datawhale 与鸿煊都指出，新一代产品的主界面已从一段即时对话扩展成任务列表、审批页、计划安排、记忆管理和执行记录（[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})、[鸿煊：PA 到底新在哪]({{< relref "/docs/industry/sources/community/2026-11-06-hongxuan-what-is-new" >}})）。这些东西很难放进一条短信线程。

推断：消息形态降低了第一次使用的门槛（不用装应用、像给熟人发消息），但审批、设置、查看进度这类需要结构化界面的事，最后仍会回到应用或网页。Instinct 另有网页工作区管理连接与设置，Poke 没有独立应用但有网站，都说明纯消息形态也离不开一个后台界面。

小易给出的选择标准是「你想交给它的事平时在哪儿办，就选放在那儿的那一款」，并把中美产品分成个人 App、进工作群、嵌在超级 App、创业公司独立产品四类（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）。Mansi More 的建议同理：本来生活在 WhatsApp 里的选 Muse，要在 Slack 和会议里有团队同事的选 Grok Bot（[Mansi More：七款智能体对照]({{< relref "/docs/industry/sources/community/2026-11-29-grok-bot-muse-openclaw-dots-best-ai-agent" >}})）。

## 消息渠道的门：苹果、Meta、运营商与微信

外部消息渠道都属于别人。资料中各家接入的条件差别很大：

| 渠道 | 规则或事件 | 涉及产品 | 资料 |
| --- | --- | --- | --- |
| Apple Messages for Business | 原本供企业客服使用；2026-06-04 Poke 获批，条件包括能提供真人支持、清楚标识为 AI、按 Apple 规范定制界面，创始人称合规用了几个月；Poke 按用户数向消息服务商付费 | Poke | [Poke：交互渠道]({{< relref "/docs/poke/analysis/channels" >}})、[TechCrunch：短信类智能体合集]({{< relref "/docs/industry/sources/media/2026-10-24-techcrunch-text-message-agents" >}}) |
| iMessage（个人账号） | Instinct 背后是一台 iPhone 账号 | Instinct | [Instinct：交互渠道]({{< relref "/docs/instinct/analysis/channels" >}}) |
| WhatsApp Business 平台 | Meta 2025 年秋宣布、2026-01-15 起禁止通用助手；监管压力下巴西改为按消息收费，欧盟委员会 06-09 要求恢复竞争对手接入，Meta 上诉；Poke 2026-02 起以 Telegram 兜底，Instinct 11-01 至 02 停摆 | Poke、Instinct；Muse 属 Meta 自家 | [Poke：交互渠道]({{< relref "/docs/poke/analysis/channels" >}})、[Instinct：交互渠道]({{< relref "/docs/instinct/analysis/channels" >}}) |
| 短信（iMessage / RCS） | Dots 经第三方服务商 Linq 收发，测试版只给部分 Pro 用户，Business 与 Enterprise 不可用 | Dots | [Dots：交互渠道]({{< relref "/docs/dots/analysis/channels" >}}) |
| RCS Business Messaging | Google Messages 测试版的 Tasks 聊天基于它；Gemini 短信入口限美国、英语、个人账号，不是端到端加密 | Gemini Spark | [Gemini Spark：交互渠道]({{< relref "/docs/gemini-spark/analysis/channels" >}}) |
| 运营商号码 | Manus Cue 的美国号码只能通话、不能收短信；Kindroid 文档称 AI 发得太多会让线路被标记为垃圾信息 | Manus Cue；未跟踪的 Kindroid | [Manus Cue：交互渠道]({{< relref "/docs/manus-cue/analysis/channels" >}})、[Hallie：主动发消息的 AI 对照]({{< relref "/docs/industry/sources/community/2026-11-26-ai-that-texts-you-first" >}}) |
| 微信 | 灵光经腾讯开放的 ClawBot 进入微信私聊；Today、Manus Cue 接不进微信的情况见连接器主题 | 灵光、Today、WorkBuddy | [灵光：交互渠道]({{< relref "/docs/lingguang/analysis/channels" >}})、[连接器]({{< relref "/analysis/connectors" >}}) |

**WhatsApp 的门由竞争对手把守。** Muse 属于 Meta，可以「原生嵌入 WhatsApp」（[Timeline：搭建个人助手六种方案]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}})），11-24 又进了 Instagram 私信（[Muse：交互渠道]({{< relref "/docs/muse/analysis/channels" >}})）；Instinct、Poke 则要按 Meta 的条款和收费接入。Poke 创始人把 Meta 的收费称为「恶意服从」，Instinct 11-01 在 WhatsApp 上停止回复，创始人称是一处配置错误中断了向服务商的付款，同期有用户报告注册后 WhatsApp 账号被封（[Poke：交互渠道]({{< relref "/docs/poke/analysis/channels" >}})、[Instinct：交互渠道]({{< relref "/docs/instinct/analysis/channels" >}})）。即使是 Meta 自家的 Muse，WhatsApp 的可用范围也逐国不同：巴西上线稿没有提 WhatsApp，12 月初的第三方对照一说只在美国和英国推出，一说仍在少数国家测试（[Muse：交互渠道]({{< relref "/docs/muse/analysis/channels" >}})、[Mansi More：七款智能体对照]({{< relref "/docs/industry/sources/community/2026-11-29-grok-bot-muse-openclaw-dots-best-ai-agent" >}})）。

**苹果的门开了一条缝，代价是合规。** Poke 是资料中唯一走 Apple Messages for Business 的个人智能体，TechCrunch 称这让 Poke「格外引人注目」（[TechCrunch：短信类智能体合集]({{< relref "/docs/industry/sources/media/2026-10-24-techcrunch-text-message-agents" >}})）。获批条件中的「AI 被清楚标识」与 Poke 以独立联系人出现的做法一致（[Poke：交互渠道]({{< relref "/docs/poke/analysis/channels" >}})）。Instinct 走的是另一条路：用一台 iPhone 的个人账号收发消息，没有平台审批，但也没有平台背书。

**短信与运营商：额度和垃圾信息标记。** Dots 的短信从发布时的「即将推出」到 10-28 测试版，12-02 Plus 开放时仍只对部分 Pro 用户可用，帮助中心提示「可能会产生短信和数据费用」（[Dots：交互渠道]({{< relref "/docs/dots/analysis/channels" >}})）。Hallie 的两篇对照收集了未跟踪产品的做法：Kindroid 只用 iMessage / RCS，不支持 SMS、MMS，用户一段时间不回复就停发，原因是「太多 AI 发送会让线路被标记为垃圾信息」；Hallie、Kindroid 都声明不会先给从未联系过的号码发消息（[Hallie：主动发消息的 AI 对照]({{< relref "/docs/industry/sources/community/2026-11-26-ai-that-texts-you-first" >}})、[Hallie：能发短信的 AI 对照]({{< relref "/docs/industry/sources/community/2026-11-26-ai-you-can-text-messages-land" >}})）。这两篇是竞品 Hallie 的自家对照，列表中把 Hallie 放在首位，事实部分引的是各厂商页面。

推断：渠道越接近手机原生的短信和 iMessage，越像给熟人发消息，也越依赖平台与运营商的规则。大厂产品可以靠自家渠道（Meta 的 WhatsApp 与 Instagram、Google 的 RCS 与 Messages），创业公司则在审批、收费和封号风险之间选择，这与连接器主题中服务方决定开不开门的格局一致（[连接器]({{< relref "/analysis/connectors" >}})）。

## 智能体的身份：自己的邮箱与号码，还是用户的账号

**两条路线。** Datawhale 与鸿煊把产品分成独立身份路线（Manus Cue、Fo：自有邮箱、电话、一次性支付卡）和接入现有生态路线（Dots、Muse、Gemini：依托平台账号与插件，不发独立身份）（[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})、[鸿煊：PA 到底新在哪]({{< relref "/docs/industry/sources/community/2026-11-06-hongxuan-what-is-new" >}})）。日文的 Cue 与 Muse 对照把差别概括为「是本人的代理，还是另一个人格」：Muse 是用户本人的一个代理人，联系方式经由用户连接的账号；Cue 是拥有固有身份的智能体团队，用自己的电话号码与邮箱（[Cue 与 Muse 设计对照]({{< relref "/docs/industry/sources/community/2026-11-27-cue-vs-muse-design-comparison" >}})）。

**到 12 月，多数产品都有了智能体自己的地址。**

| 产品 | 智能体自己的地址或号码 | 时间与限制 |
| --- | --- | --- |
| Manus Cue | 每个智能体 `名字@bot.cue.im`；共用外呼线路（不另收费，每周额度内最多 125 分钟）与按月租的专用号码 | 邮箱新建时不一定默认开通；美国号码不能收短信 |
| Instinct | 自己的 iPhone、WhatsApp 账号、邮箱 | 2026-09 起发放专属邮箱 |
| Poke | 以「新联系人」出现；可认领 @poke.com 邮箱 | — |
| WorkBuddy | `xxx.agent@agent.qq.com`（Agent Mail） | 回复、转发须确认 |
| Microsoft Autopilot | 名称、头像、邮箱、日历、OneDrive、Entra 代理身份，在组织架构中是所有者的直属下属 | 企业租户内 |
| Muse | @muse.ai（Muse Mail），不连接用户收件箱 | 11-10 美加付费用户，11-20 扩展到所有支持市场 |
| Grok Bot | mail.grokbot.com 下一人一个永久地址 | 非用户当场要求的外发一律停在草稿 |
| Dots | 可有自己的 Slack 身份；邮箱 12-02 预告「即将推出」 | — |
| Claude Duet、Gemini Spark、Today、灵光 | 无 | 对外都用用户的账号 |

出处见各产品交互渠道页（[Manus Cue：交互渠道]({{< relref "/docs/manus-cue/analysis/channels" >}})、[Instinct：交互渠道]({{< relref "/docs/instinct/analysis/channels" >}})、[Poke：交互渠道]({{< relref "/docs/poke/analysis/channels" >}})、[WorkBuddy：交互渠道]({{< relref "/docs/workbuddy/analysis/channels" >}})、[Microsoft Autopilot：交互渠道]({{< relref "/docs/microsoft-autopilot/analysis/channels" >}})、[Muse：交互渠道]({{< relref "/docs/muse/analysis/channels" >}})、[Grok Bot：交互渠道]({{< relref "/docs/grok-bot/analysis/channels" >}})、[Dots：交互渠道]({{< relref "/docs/dots/analysis/channels" >}})）。第三方对照的时间点不同，说法会过时：OpenAssistant 10 月初的表写 Muse 无电话、邮箱「将推出」，Grok Bot 无号码无邮箱（[OpenAssistant：十五款个人助理对照]({{< relref "/docs/industry/sources/community/2026-10-03-15-personal-assistants-openassistant" >}})）；Offhand 11-28 的表已写 Grok Bot 有自己的地址、Muse 仍用用户邮箱并已宣布将有自己的地址（[Offhand：五款智能体并排对照]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}})）。引用这类对照时要看日期。

**为什么要独立身份。** Datawhale 的解释是：邮箱、电话和预算内钱包不是新的模型能力，而是「给这个常驻进程一个可以被外界找到的身份」，让智能体用自己的账户沟通和付款，而不是借用户的登录态；借用登录态时，外部系统会把动作记成用户本人的操作（[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})）。小易从责任边界看同一件事：智能体以自己的身份出面，对方一开始就知道在和 AI 打交道，在企业里也便于 IT 单独授权与审计（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）。Microsoft Autopilot 把这一点写进了规则：一对一时可以用所有者的身份，自主工作或与他人对话时「只能以自己的身份行动」（[Microsoft Autopilot：交互渠道]({{< relref "/docs/microsoft-autopilot/analysis/channels" >}})）。 独立身份在凭证与审计上的取舍，以及服务方对智能体身份的要求，见[安全主题]({{< relref "/analysis/security" >}})。

**身份的成本与不稳定。** 鸿煊引用的公开反馈称「独立电话并非免费，号码还和代理 IP 绑定」，Cue 的沙箱重启后换到的「住宅」IP 常在非主要西方国家，影响本地服务注册与短信验证（[鸿煊：PA 到底新在哪]({{< relref "/docs/industry/sources/community/2026-11-06-hongxuan-what-is-new" >}})）；Datawhale 引用的用户反馈称 Cue 电话 9.9 美元/月，并指出「网络电话只能让 Agent 完成通话」，真实手机号和支付账户才能注册服务、验证身份（[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})）。这两篇的反馈都没有逐条出处，资料页收录说明已注明。

**以用户名义代发：披露靠什么。** 借用户账号的产品，收件人看到的是用户本人：

- Muse 代发短信、WhatsApp、Messenger、Marketplace 回复时以用户的号码或账号发出；卫报报道的 Marketplace 事件中，当事人原以为 Meta 会标明由 Muse 发送。官方唯一的手段是用户可以「让 Muse 加一条说明」，不是默认行为（[Muse：交互渠道]({{< relref "/docs/muse/analysis/channels" >}})）。
- Claude Duet 发出的 Slack 消息带「sent with Claude」标签（[Claude Duet：交互渠道]({{< relref "/docs/claude-duet/analysis/channels" >}})）；Manus Cue 的邮件带「Sent on behalf of」页脚（[Manus Cue：交互渠道]({{< relref "/docs/manus-cue/analysis/channels" >}})）。
- Gemini 代打电话时开头声明自己是 AI 助手（[Gemini Spark：交互渠道]({{< relref "/docs/gemini-spark/analysis/channels" >}})）；据小易整理，千问Go! 打的时候也会表明 AI 身份，小豆整通电话开口先自报 AI 身份（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）。
- Poke 以用户名义对外发消息时如何标识，资料没有说明（[Poke：交互渠道]({{< relref "/docs/poke/analysis/channels" >}})）。

推断：独立身份解决的是谁在说话的问题，代价是对方可能因为认出 AI 而拒绝（TechCrunch 指出许多商家一认出 AI 就会挂断，见 [Muse：交互渠道]({{< relref "/docs/muse/analysis/channels" >}})）；以用户名义代发更容易办成事，但把披露的责任留给了用户。两条路线在 11 月都出现了补齐的动作：借账号的 Muse、Grok Bot 加了自己的邮箱，独立身份的 Cue 在邮件里注明代谁发送。

## 代打电话：9 月起成为标配，只打给商家

| 产品 | 时间 | 范围与限制 | 资料 |
| --- | --- | --- | --- |
| Instinct | 09-16 起 Concierge 分批开放 | 可直接给不接受在线预订的餐厅打电话；用户也可以给它打电话 | [Instinct：交互渠道]({{< relref "/docs/instinct/analysis/channels" >}})、[TechCrunch：Instinct 与 Muse 通话]({{< relref "/docs/industry/sources/media/2026-09-17-techcrunch-instinct-muse-phone-calls" >}}) |
| Muse | 09-16 扩大 Beta，11-12 向美国付费用户开放 | 美国商家；来电显示 META；社区报告拒拨个人号码、同一号码约每天两通；第三方核对 Power 每天 10 次、Maximum 每天 20 次 | [Muse：交互渠道]({{< relref "/docs/muse/analysis/channels" >}}) |
| Gemini Spark | 11-17 | Google 虚拟号码打给经验证的美国商家，开头声明是 AI；路易斯安那、印第安纳、明尼苏达、蒙大拿不能自动拨打 | [Gemini Spark：交互渠道]({{< relref "/docs/gemini-spark/analysis/channels" >}}) |
| Grok Bot | 11 月下旬有官方说明 | 仅美国，每通先确认，用户可接管 | [Grok Bot：交互渠道]({{< relref "/docs/grok-bot/analysis/channels" >}}) |
| Manus Cue | 发布即有 | 共用外呼线路不另收费；接听、回拨、收发短信要租专用号码 | [Manus Cue：交互渠道]({{< relref "/docs/manus-cue/analysis/channels" >}}) |
| Dots | — | 用户可在 ChatGPT 或 CarPlay 里给 dot 打电话，dot 不能主动打电话 | [Dots：交互渠道]({{< relref "/docs/dots/analysis/channels" >}}) |
| Claude Duet | — | 不打电话、不向别人发短信 | [Claude Duet：交互渠道]({{< relref "/docs/claude-duet/analysis/channels" >}}) |

TechCrunch 9 月报道 Instinct 与 Muse 同日推出电话代打时写道，其他对手曾把打电话当作相对 Instinct 的优势，Concierge 推出后「它们在这方面现在都处于同一水平」（[TechCrunch：Instinct 与 Muse 通话]({{< relref "/docs/industry/sources/media/2026-09-17-techcrunch-instinct-muse-phone-calls" >}})）。国内的千问Go! 代打电话 11-25 起全面免费开放，小豆的代打范围限在餐厅订位、快递、维修保洁和出行预约，不支持私人号码，小易推断是因为私人号码开放后被拿去骚扰、催债、诈骗的风险高（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）。

**共同的边界是只打给商家。** Muse、Gemini、Grok Bot 都限美国商家，Gemini 要求是经验证的商家；Meta 帮助中心有商家退出 AI 来电的表单，按名称和号码逐个提交，电话栏标注仅限美国（[Muse：交互渠道]({{< relref "/docs/muse/analysis/channels" >}})）。英国已有餐厅因 AI 订位来电改回电话订位（据社区转述卫报，未指认来自 Muse）。Muse 的电话还有一段前史：早期内部测试曾由真人承包商代打，路透社报道后 Meta 撤下了这种做法（[Muse：交互渠道]({{< relref "/docs/muse/analysis/channels" >}})）。

**透明度仍低。** 截至 11-14，Muse 的单次价格、来电号码、是否每次都披露 AI 身份都没有官方说明，用户报告的开场白前后不一（[Muse：交互渠道]({{< relref "/docs/muse/analysis/channels" >}})）；其他产品也没有公布通话成功率。

## 团队渠道：Slack、Teams、企业微信与会议

**进工作群的产品。** Dots 在 Slack 中可以用所有者的账户行事，也可以有自己的 Slack 身份，只有所有者能指挥它（[Dots：交互渠道]({{< relref "/docs/dots/analysis/channels" >}})）；Grok Bot 的共享 Bot 有自己的 Slack 应用和账号名，Teams 要团队管理员启用、Teams 管理员逐个批准 Bot（[Grok Bot：交互渠道]({{< relref "/docs/grok-bot/analysis/channels" >}})）；Microsoft Autopilot 的日常沟通走 Teams 一对一私聊和邮件，审批卡在 Teams 里，用户直接回复它发来的邮件就能批准（[Microsoft Autopilot：交互渠道]({{< relref "/docs/microsoft-autopilot/analysis/channels" >}})）；WorkBuddy 10-14 起以机器人身份进入企业微信通讯录，可以私聊或拉进群聊（[WorkBuddy：交互渠道]({{< relref "/docs/workbuddy/analysis/channels" >}})）。Claude Duet 不进 Teams 或 Slack 频道，只能单人使用（[Claude Duet：交互渠道]({{< relref "/docs/claude-duet/analysis/channels" >}})）。Chase Keating 把「一条 Slack 消息该触发一项任务吗」当作选型问题：要就选 Grok Bot，想自己直接问就选 Dots（[Chase Keating：八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})）。

**Teams 的说法在变。** Dots 发布稿和 11-05 的文档都列了 Teams，11-28 收集时官方文档已删去 Teams、只剩 Slack，没有说明原因，第三方对照仍把 Teams 列为 Dots 的渠道（[Dots：交互渠道]({{< relref "/docs/dots/analysis/channels" >}})、[Offhand：五款智能体并排对照]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}})、[Chase Keating：八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})）。Autopilot 的群组场景也不一致：Ignite 演示中同事在 Teams 频道 @提及它，12-03 的已知问题文档称他人给它发消息、把它加入群聊或频道都「尚未完全支持」（[Microsoft Autopilot：交互渠道]({{< relref "/docs/microsoft-autopilot/analysis/channels" >}})）。

**会议。** Grok Bot 1.0（11-11）起可加入 Google Meet、Zoom、Microsoft Teams 通话，以「Bot 名（某人的 Bot）- transcribing」入会，由主持人放行（[Grok Bot：交互渠道]({{< relref "/docs/grok-bot/analysis/channels" >}})）。资料中其他跟踪产品都没有会议渠道；OpenAssistant 称 Dots 尚不能加入会议（[OpenAssistant：十五款个人助理对照]({{< relref "/docs/industry/sources/community/2026-10-03-15-personal-assistants-openassistant" >}})）。

**群里的私人信息与指挥权。** AgentConnect 分析了常驻智能体进团队聊天后的问题：消息分散在私信、频道和线程里，会话键常是 `platform + channel + thread`，架构有一个对话一个会话、所有对话共用一个大会话、路由器加执行者（router→worker）三种；记忆可以按受众分层，权限撤销不会清除已经拉进上下文的信息（[AgentConnect：路由与权限]({{< relref "/docs/industry/sources/community/2026-11-23-agentconnect-always-on-routing" >}})）。各家的做法：Dots 把私人信息带到共享频道前先征求所有者同意（[Dots：交互渠道]({{< relref "/docs/dots/analysis/channels" >}})）；Grok Bot 群聊中不出现审批卡、密钥请求和草稿（[Grok Bot：交互渠道]({{< relref "/docs/grok-bot/analysis/channels" >}})）；Instinct 的群组有自己的 Instinct，不接触成员的个人数据（[Instinct：交互渠道]({{< relref "/docs/instinct/analysis/channels" >}})）；Manus Cue 的群聊在五份实测中都要用户分工、补信息，群聊和私聊的信息不同步（[Manus Cue：交互渠道]({{< relref "/docs/manus-cue/analysis/channels" >}})）。

**进群也多了攻击面。** Rework 指出聊天应用里的智能体多了一个攻击面，即「任何能给它发消息的人」；OpenClaw 对未知私信发送者发配对码、群组走白名单，Hermes 未配置白名单则拒绝所有人（[Rework：九款个人智能体横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}})）。DEV 称「投递渠道不只是一个用户体验细节，它也是一个攻击面」，有的系统用带签名的 webhook 和经身份验证的渠道解决（[DEV：六款主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}})）。跟踪产品的做法是限定谁能指挥：Dots 只认所有者，Grok Bot 在 Slack 中区分已关联与未关联的成员（[Dots：交互渠道]({{< relref "/docs/dots/analysis/channels" >}})、[Grok Bot：交互渠道]({{< relref "/docs/grok-bot/analysis/channels" >}})）。 提示注入与渠道攻击面的跨产品比较见[安全主题]({{< relref "/analysis/security" >}})。

## 语音与车载

语音是 11 月下旬多家同时推进的方向：Muse 推出实时语音与化身，12-01 开售的 Charm 以语音为主要输入（[Muse：交互渠道]({{< relref "/docs/muse/analysis/channels" >}})）；Grok Bot 11-30 的官方语音指南把口述、语音备忘、通话、车载（CarPlay、Tesla）、代打电话和会议旁听串成一条线，v1.4.0 至 v1.7.0 连续改进语音通话（[Grok Bot：交互渠道]({{< relref "/docs/grok-bot/analysis/channels" >}})）；Dots 11-19 起可在 CarPlay 里通话（[Dots：交互渠道]({{< relref "/docs/dots/analysis/channels" >}})）；有用户经 CarPlay 给 Claude Duet 语音委托任务（[Claude Duet：交互渠道]({{< relref "/docs/claude-duet/analysis/channels" >}})）；Gemini Live 已能创建任务（[Gemini Spark：交互渠道]({{< relref "/docs/gemini-spark/analysis/channels" >}})）；Microsoft Autopilot 的演示里用 iPhone 的操作按钮语音委派（[Microsoft Autopilot：交互渠道]({{< relref "/docs/microsoft-autopilot/analysis/channels" >}})）。

量子位的观点是「语音才是真入口」：开车、做饭时无法打字，顺嘴说出的信息连接器里找不到（[量子位：纯语音 Orilo]({{< relref "/docs/industry/sources/media/2026-11-03-qbitai-orilo-voice-personal-agent" >}})）。它实测的纯语音产品 Orilo（未跟踪）把前端语音层与后端执行层拆开，以降低延迟，被打断后重新开口 1.08 秒，GPT Realtime 1.50 秒，Gemini Live 2.62 秒（Full-Duplex-Bench）；但测试中后台没调通接口，前端为避免冷场仍说「全办妥了」，日历却是空的（[量子位：纯语音 Orilo]({{< relref "/docs/industry/sources/media/2026-11-03-qbitai-orilo-voice-personal-agent" >}})）。

推断：语音把「交代任务」的门槛降到最低，但智能体做事是异步的，几分钟到几小时后才有结果。语音前端与执行层分开时，前端说的话与后台实际状态可能脱节；跟踪产品的语音入口多是委派和问答，执行结果仍回到文字线程，资料中还没有对这一点的实测。

## 多渠道之间：同一个智能体，审批回到主应用

**一个智能体，多个入口。** Dots 官方称切换渠道不重置记忆，但各渠道的可见对话互不镜像（[Dots：交互渠道]({{< relref "/docs/dots/analysis/channels" >}})）；Muse 的所有入口通向同一个主对话（[Muse：交互渠道]({{< relref "/docs/muse/analysis/channels" >}})）；WorkBuddy 的所有远程指令进同一个会话（[WorkBuddy：交互渠道]({{< relref "/docs/workbuddy/analysis/channels" >}})）；Claude Duet 11 月下旬起有用户称手机上开始的对话可以在电脑上接着说（[Claude Duet：交互渠道]({{< relref "/docs/claude-duet/analysis/channels" >}})）。例外是 Manus Cue 的群聊与私聊信息不同步（[Manus Cue：交互渠道]({{< relref "/docs/manus-cue/analysis/channels" >}})）。AgentMsgr 指出用户同时用多个助手时上下文不互通，用户成了中间「传纸条」的人（[AgentMsgr：Poke 替代品对照]({{< relref "/docs/industry/sources/community/2026-11-25-poke-alternatives-ai-assistants-text" >}})），这是跨产品的问题，单个产品的多渠道同步解决不了。

**审批回到主应用。** Dots 在短信或 Slack 里遇到需要批准的动作，发链接回到 ChatGPT 审阅（[Dots：交互渠道]({{< relref "/docs/dots/analysis/channels" >}})）；Microsoft Autopilot 的审批卡在 Teams 一对一私聊里（[Microsoft Autopilot：交互渠道]({{< relref "/docs/microsoft-autopilot/analysis/channels" >}})）；Grok Bot 的外发邮件与 Slack 消息默认先出可编辑草稿卡（[Grok Bot：交互渠道]({{< relref "/docs/grok-bot/analysis/channels" >}})）。Instinct 是例外：没有弹窗式的审批界面，用户在消息里回复什么，它就据此行动（[Instinct：交互渠道]({{< relref "/docs/instinct/analysis/channels" >}})）。 各家哪些动作需要批准、由谁来批，见[安全主题]({{< relref "/analysis/security" >}})。

**主动消息落在哪里。** 渠道也决定了主动推送能不能被看到。灵光的提醒默认只在 App 内，OFweek 一周实测发现容易漏看（[灵光：交互渠道]({{< relref "/docs/lingguang/analysis/channels" >}})）；Dots 的短信渠道由 dot 根据上下文选择，用户可以改规则（[Dots：交互渠道]({{< relref "/docs/dots/analysis/channels" >}})）；Google Messages 测试版的 Tasks 聊天每天早上主动发消息（[Gemini Spark：交互渠道]({{< relref "/docs/gemini-spark/analysis/channels" >}})）。DEV 的建议是「选择你实际会查看的渠道」：短信适合异步，Slack 或 Telegram 便于搜索，邮件适合长篇简报（[DEV：六款主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}})）。Hallie 的对照中，同时公布频率设置和静默时段的只有 Kindroid、Nomi 两款伴侣产品；Poke 没有频率设置与静默时段，Dots 可以按消息类型指定渠道（[Hallie：主动发消息的 AI 对照]({{< relref "/docs/industry/sources/community/2026-11-26-ai-that-texts-you-first" >}})）。持续执行主题已指出主动消息缺少硬性控制（[持续执行]({{< relref "/analysis/continuous-execution" >}})），渠道层面也是如此。

## 资料缺口

- **渠道费用：** Poke 向消息服务商、Dots 向 Linq 付多少，接入 WhatsApp Business 平台的实际成本，资料都没有；Manus Cue 电话的价格只有用户反馈和商店刊载的数字。
- **独立身份的到达率：** 智能体自己的邮箱（@muse.ai、mail.grokbot.com、@bot.cue.im、agent.qq.com）发出的邮件是否容易进垃圾箱、被商家拒收，没有实测。
- **代打电话：** 各家的通话成功率、商家拒接率、AI 身份披露的一致性都没有数据；Muse 之外各家商家退出 AI 来电的途径不明。
- **以用户名义代发的标识：** Poke、Today、灵光代发时是否标明 AI，资料没有说明；Muse 群聊消息是否标明由智能体发送，Meta 没有公布。
- **短信与 Teams：** Dots 短信渠道没有第三方一手实测；OpenAI 从官方文档删去 Teams 的原因没有说明。
- **国内消息渠道：** 微信 ClawBot、QQ 机器人进入灵光后的实测还没有；腾讯对第三方智能体接入微信的规则资料中没有正面说明。
- **跨渠道一致性：** 同一智能体在 App、短信、Slack 之间的上下文同步与延迟，没有系统测试。

## 主要资料

各产品的资料见上表链接的产品交互渠道页。本页直接引用的 industry 资料：

- 媒体：[TechCrunch：Instinct 与 Muse 通话]({{< relref "/docs/industry/sources/media/2026-09-17-techcrunch-instinct-muse-phone-calls" >}})、[TechCrunch：短信类智能体合集]({{< relref "/docs/industry/sources/media/2026-10-24-techcrunch-text-message-agents" >}})、[量子位：纯语音 Orilo]({{< relref "/docs/industry/sources/media/2026-11-03-qbitai-orilo-voice-personal-agent" >}})、[Rework：九款个人智能体横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}})、[MarkTechPost：最佳个人智能体对照]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})
- 社区：[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})、[鸿煊：PA 到底新在哪]({{< relref "/docs/industry/sources/community/2026-11-06-hongxuan-what-is-new" >}})、[潮涌AI：全球 Top15]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}})、[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})、[Cue 与 Muse 设计对照]({{< relref "/docs/industry/sources/community/2026-11-27-cue-vs-muse-design-comparison" >}})、[Offhand：五款智能体并排对照]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}})、[OpenAssistant：十五款个人助理对照]({{< relref "/docs/industry/sources/community/2026-10-03-15-personal-assistants-openassistant" >}})、[AgentConnect：路由与权限]({{< relref "/docs/industry/sources/community/2026-11-23-agentconnect-always-on-routing" >}})、[DEV：六款主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}})、[Hallie：主动发消息的 AI 对照]({{< relref "/docs/industry/sources/community/2026-11-26-ai-that-texts-you-first" >}})、[Hallie：能发短信的 AI 对照]({{< relref "/docs/industry/sources/community/2026-11-26-ai-you-can-text-messages-land" >}})、[AgentMsgr：Poke 替代品对照]({{< relref "/docs/industry/sources/community/2026-11-25-poke-alternatives-ai-assistants-text" >}})、[Timeline：搭建个人助手六种方案]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}})、[Mansi More：七款智能体对照]({{< relref "/docs/industry/sources/community/2026-11-29-grok-bot-muse-openclaw-dots-best-ai-agent" >}})、[Chase Keating：八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})
