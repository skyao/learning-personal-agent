---
title: "Instinct：运行环境"
linkTitle: "运行环境"
weight: 10
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  Instinct 在公司服务器上为智能体配一台云端电脑和一部虚拟手机，像人一样操作网站，受托任务在 E2B 的 Firecracker 微型虚拟机里运行，主要工作在后台批量完成；截至 2026-12-31 的资料没有在用户设备上运行任务的组件，12 月推出的 App 与新渠道只是入口。
---

## 概要

- 智能体运行在 Instinct 的服务器上：12-11 改版后的官网称它「可以像你一样使用电话和电脑来把事情办好」，创始人称每个智能体有自己的电话号码和云端电脑。用户设备上没有执行任务的组件；12 月新增的 Android 应用、iOS 早期访问应用和 Google Messages 等渠道只是入口，创始人称记忆、已连接账号和进行中的任务随用户在渠道间迁移。
- 第三方拆解给出了内部结构：Personal Agent Bench 直接确认受托任务在 E2B 的 Firecracker 微型虚拟机中运行，浏览器工作交给租用的云端浏览器；能力以 `tools <namespace> <action>` 的命令行形式暴露，产品自己的帮助索引报告 43 个工具家族、571 个动作，动作首次运行前被强制先读手册。主智能体所在的主机未能确定。
- 操作方式是浏览器自动化：注册账号、填表、付款都走网站自己的页面。Forter 据此把它与 Muse、Grok、Claude Duet 归为 scraper 类购物智能体，这类流量容易被商家的反机器人规则拦下；Jefferies 的印度实测记录它只走网站、进不了只有手机应用的平台。
- 大部分工作在后台：创始人称 90% 以上的工作负载与 Token 吞吐发生在用户看不见的云端，后台任务推迟到低谷时段批处理。
- 成本与限制：创始人称服务成本「每三个月 10 倍」地下降，但资料中也有容量紧张时限流、消息隔约 10 分钟才回复、单日消息过多被要求「明天再来」的记录；Assistant Analysis 9 月的基准中位回复时间为 78 秒。
- 2026-08 曾有截图显示规划中的 Mac 桌面组件（经 Mac 收发 iMessage、本地浏览器）；Personal Agent Bench 看到桌面版构建被账户标志关闭，截至 2026-12-13 无官方公告。

## 每个智能体一台云端电脑

官网首页 12-11 改版后称 Instinct「可以像你一样使用电话和电脑来把事情办好」（[官网首页]({{< relref "/docs/instinct/sources/official/2026-11-05-instinct-homepage" >}})）。改版前的首页以「没有新界面」为卖点，Top5Apps 与 Assistant Analysis 都引过这一说法（[5 款智能体 12 月评测]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})、[Instinct 基准聚焦]({{< relref "/docs/instinct/sources/community/2026-09-23-instinct-assistant-analysis" >}})）；12-11 版不再有这句话，改为介绍 Signal、Telegram、RCS 和 iOS、Android 应用等入口（[官网首页]({{< relref "/docs/instinct/sources/official/2026-11-05-instinct-homepage" >}})，渠道变化见 [交互渠道]({{< relref "/docs/instinct/analysis/channels" >}})）。SiliconANGLE 转述 C 轮公告：Instinct 能「像人类一样使用设备」，有自己的虚拟电话和计算机，加载网页和应用并直接交互（[SiliconANGLE：C 轮与新功能]({{< relref "/docs/instinct/sources/media/2026-09-28-siliconangle-series-c" >}})）。据 Z Finance 整理的 Colossus 访谈，创始人 Noah Shinn 称智能体有专属电话号码、邮箱和一台完整配置的云端电脑，原则上用户能在互联网上独立完成的事它都能代劳（[Z Finance：Noah Shinn 访谈整理]({{< relref "/docs/instinct/sources/community/2026-09-30-zfinance-noah-shinn-interview" >}})）。12-02 的播客中他把基础设施列为算力、VM 和浏览器（[播客：Noah Shinn 谈 Instinct]({{< relref "/docs/instinct/sources/media/2026-12-02-david-senra-noah-shinn-interview" >}})）。

第三方的描述一致。Gadgets Now 记者在毛伊岛行程实测中写道，它「就在自己的一台云机器上完成工作」，并把它与 Muse（Meta 的云虚拟机）、OpenClaw（用户自己的硬件）对照（[Gadgets Now：毛伊岛之行]({{< relref "/docs/instinct/sources/media/2026-09-27-instinct-maui-trip-whatsapp" >}})）。Offhand 的五款对照表写它有自己的云电脑、带浏览器，不使用用户的电脑（[五款智能体并排对照]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}})）。一篇解读条款的社区文章称，现行条款与隐私政策没有描述任何在用户设备本地运行的组件，公司从设备只收设备类型、IP 和大致位置（[免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}})）。Top5Apps 的说法不同：它称 Instinct「不同寻常地」接入设备屏幕、音频与位置（[5 款智能体 12 月评测]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})）；Assistant Analysis 把电话、设备音频、位置和屏幕捕获列为供应商声称、但其测试未行使的能力（[Instinct 基准聚焦]({{< relref "/docs/instinct/sources/community/2026-09-23-instinct-assistant-analysis" >}})）。这与内测期条款的范围有关，见 [隐私]({{< relref "/docs/instinct/analysis/privacy" >}})。

12 月的入口扩张没有改变这一结构。12-09 起 Instinct 经 RCS for Business 进入美国的 Google Messages，Shinn 称「不需要下载任何新东西」（[Instinct 进入 Google Messages]({{< relref "/docs/instinct/sources/media/2026-12-10-androidauthority-google-messages" >}})）；12-10 推出 Android 应用、iOS 应用进入早期访问（[Meta 限制 Instinct 用 WhatsApp]({{< relref "/docs/instinct/sources/media/2026-12-10-engadget-whatsapp-ban" >}})、[Noah Shinn 谈应用与 Google 合作]({{< relref "/docs/instinct/sources/community/2026-12-10-sources-noah-shinn-app-google" >}})）。Shinn 在 WhatsApp 受限的公告中称，换到其他渠道后「你的记忆、已连接账号和进行中的任务都会随你迁移」（[Meta 限制 Instinct 用 WhatsApp]({{< relref "/docs/instinct/sources/media/2026-12-10-engadget-whatsapp-ban" >}})）。Personal Agent Bench 的拆解也看到，网页应用是管理面板，聊天路由被功能标志关闭（[Instinct 拆解]({{< relref "/docs/instinct/sources/community/2026-10-27-instinct-teardown-personal-agent-bench" >}})）。

推断：「手机」「电脑」都是云端的虚拟环境，用户端不承担计算；状态能跨渠道迁移，说明消息渠道和 App 只是前端，记忆与任务保存在服务器一侧。资料未说明虚拟手机是真机、模拟器还是只是电话号码，也未说明新 App 是否在设备上承担任何执行工作。

## E2B 沙箱与命令行工具面

Personal Agent Bench 从一个实际账号出发做了拆解（页面标注更新于 2026-10-27，正文核查日期为 10-12）（[Instinct 拆解]({{< relref "/docs/instinct/sources/community/2026-10-27-instinct-teardown-personal-agent-bench" >}})）：

| 层 | 观察到的情况 |
| --- | --- |
| 受托任务 | 在 E2B 的 Firecracker 微型虚拟机中运行，作者称「直接确认」；沙箱接受出站连接，不接受入站登录 |
| 浏览器 | 交给租用的云端浏览器实例，不用用户本机的 Chrome，但可使用用户保存的登录信息；云浏览器会话与本地浏览器分开 |
| 主智能体 | 有 shell，受时间限制与内容过滤约束，会写文件并在几个回合后读回，下面必有持久存储；所在主机未能识别，作者不断言它与沙箱同类 |
| 工具面 | 每项能力以 `tools <namespace> <action>` 的形式到达，覆盖委派、待办、邮件、消息渠道、云浏览器、可跑 SQL 的索引数据存储和唤醒用的闹钟；按命名空间扩展 |
| 记忆 | git 跟踪的 Markdown 文件、可查询的索引化连接器数据、只填不读的凭证保险库三处（见 [记忆与上下文]({{< relref "/docs/instinct/analysis/memory" >}})） |

作者概括为：大多数智能体给模型一份函数列表，「Instinct 给它的却是一个 shell」。工具面的数量有三种口径：产品自己的帮助索引报告 43 个家族、571 个动作；作者清点同一索引为 39 个家族、569 个动作；计入只见于实时页面的动作名共 577 个，其中 335 个有完整手册页，其余 242 个各有原因（未连接的集成只回一行状态、为某个角色预加载、输出不完整）。动作首次运行前必须先取它的帮助页，跳过则调用失败，失败会把手册塞进上下文；作者没有测出这一关卡是否消除了无效调用，并指出代价是手册读取占用对话所在的上下文窗口（[Instinct 拆解]({{< relref "/docs/instinct/sources/community/2026-10-27-instinct-teardown-personal-agent-bench" >}})）。

这与早先的社区观察吻合：Supermemory 称智能体用类 bash 工具做 grep、列文件、查 git（[Supermemory 拆解 Instinct 记忆]({{< relref "/docs/instinct/sources/community/2026-09-20-supermemory-instinct-memory-teardown" >}})）；安全测试中它动用了委派工作进程（delegated workers）和多个浏览器会话（[Instinct 安全实测]({{< relref "/docs/instinct/sources/community/2026-11-10-instinct-security-test-refractal" >}})）。作者未能确定的有主指令集正文（27 个小节只见标题）、主智能体主机、生产模型编号、控制平面背后的模式和桌面应用（[Instinct 拆解]({{< relref "/docs/instinct/sources/community/2026-10-27-instinct-teardown-personal-agent-bench" >}})）。

## 像人一样操作网站

实测记录的操作都走网站自己的界面。數位時代的记者看到它用浏览器查餐厅空位并填写订位表单，在小田急 EMot 替记者注册账号购票，在 TableCheck 以访客身份预约（[數位時代实测]({{< relref "/docs/instinct/sources/media/2026-10-02-instinct-hands-on-businessnext" >}})）。75 天长测的作者记录它在预订平台替作者创建账号、找场地、付款，约十场 padel 比赛全流程办妥，也会在购物车里直接试促销码（[75 天长测]({{< relref "/docs/instinct/sources/community/2026-11-04-gregtaieb-75-day-test" >}})）。一份旅行订票实测把它的方式写为「浏览器 + 订票接口」，改签因需要 Duffel 支持而未完成（[旅行订票实测]({{< relref "/docs/industry/sources/community/2026-10-01-assistant-benchmark-travel-report" >}})）。登录凭证方面，有用户实测它可使用 1Password 同步的凭证（[AI by Aakash：一周实测]({{< relref "/docs/instinct/sources/community/2026-09-18-instinct-ai-review-testing" >}})）。Deepwater 的九次真实购物中它完成五次，登录验证码自己从邮箱取，碰到拦截约 5 分钟内说明情况并停下；Walmart 有一次拒绝了它的 Link 一次性卡（[Deepwater 六款基准]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})）。亚马逊的商品推荐则不走浏览器，由它与 Alexa for Shopping 经 MCP 对话取得，见 [连接器]({{< relref "/docs/instinct/analysis/connectors" >}})。

据 ET Now 报道的 Jefferies 2026-12-07 印度实测，它在 Blinkit、Zepto、Swiggy Instamart、Swiggy、Zomato 之间比价下单，但「Instinct 通过网站而不是手机应用下单」，因此进不了 Ownly、Toing 这类只通过应用提供的平台，也拿不到 Zomato 应用里更高的折扣（[Jefferies 印度实测]({{< relref "/docs/instinct/sources/media/2026-12-08-jefferies-india-food-delivery-test" >}})）。这是云端浏览器路径的直接后果：虚拟环境里没有跑用户手机上的原生应用。

Forter 的两篇活页（12-09 取文快照）把 Instinct 与 Muse、Grok、Claude Duet 归为爬取型（scraper）智能体：像购物者一样操作商店自有页面，浏览、加购、填表、付款，不走 ACP、UCP 这类协议；近 7 天（12-02 至 12-08）Instinct 占 Forter 网络智能体订单的 10%（90 天口径同为 10%），平均订单 240 美元，Forter 自 9-01 起检出它的订单（[六款购物智能体排名]({{< relref "/docs/industry/sources/media/2026-11-21-forter-ai-shopping-agents-ranked" >}})、[智能体黑五 2026]({{< relref "/docs/industry/sources/media/2026-11-24-forter-agentic-bfcm-2026" >}})）。这一份额 12-01 晚间的数据刷新中由 6% 跳到 10%，原文未解释原因（据两篇资料页的更新记录）。Forter 提醒，对自动化浏览器一律设验证，会把这些智能体所代表的客户挡在门外（[智能体黑五 2026]({{< relref "/docs/industry/sources/media/2026-11-24-forter-agentic-bfcm-2026" >}})）。浏览器环境也带来遗漏：The Verge 记者的游泳课任务里，它漏掉了藏在弹窗里的先修课要求（[The Verge：对比 Muse 实测]({{< relref "/docs/instinct/sources/media/2026-10-09-verge-hands-on-muse" >}})）。这类效果问题见 [实际效果与可靠性]({{< relref "/docs/instinct/analysis/reliability" >}})。

## 后台的工作方式

据 Z Finance 整理的访谈，创始人称智能体有自己的作息，可在全天任意时间「苏醒」，例如早 6 点梳理日程和未读邮件、下午发现行程冲突后介入，并称 90% 以上的工作负载与 Token 吞吐发生在云端后台；需要时还能即时生成网页或交互式 Mini App 给用户看复杂行程（[Z Finance：Noah Shinn 访谈整理]({{< relref "/docs/instinct/sources/community/2026-09-30-zfinance-noah-shinn-interview" >}})）。a16z 的测试中，同样的请求 Instinct 为选项做了一个「漂亮的视觉化网站」（[B2A 经济：智能体购物]({{< relref "/docs/industry/sources/community/2026-11-23-b2a-economy-how-agents-buy" >}})）。Personal Agent Bench 看到的触发方式与此一致：时钟或邮件、日历、文档、位置上的事件可以唤醒它，唤醒转为行动前平台会做一次安全检查（[Instinct 拆解]({{< relref "/docs/instinct/sources/community/2026-10-27-instinct-teardown-personal-agent-bench" >}})，见 [持续执行]({{< relref "/docs/instinct/analysis/continuous-execution" >}})）。

安全测试中，它在委派工作进程和多个浏览器会话并行之后只能说「有些操作可能已经完成了」，请测试者先查状态（[Instinct 安全实测]({{< relref "/docs/instinct/sources/community/2026-11-10-instinct-security-test-refractal" >}})）。智能体还自述能运行 Python、FFmpeg、Node.js 处理图片和视频、无需用户提供 API 密钥，作者未验证（[免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}})）。

## 规划中的 Mac 本地组件

据[免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}})一文转述，安全研究员 Jane Manchun Wong 8 月 29 日发布的未发布测试版面板截图中有「桌面（Desktop）」区块：通过用户的 Mac 读取并发送 iMessage，以及一个在该 Mac 上运行的「本地浏览器」，提示下载桌面 App。作者 11 月 24 日新建账号时设置里没有这一区块，也没有官方公告（[免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}})）。Personal Agent Bench 的拆解看到桌面版构建与网页聊天一样被功能标志关停，「一个账户标志使它保持关闭」，因此从未见它运行；同文记录审批卡会指明由哪台设备执行计划，删除说明覆盖「桌面索引」（[Instinct 拆解]({{< relref "/docs/instinct/sources/community/2026-10-27-instinct-teardown-personal-agent-bench" >}})）。12 月推出的是 Android 与 iOS 应用，资料中没有桌面应用上线的消息。

推断：审批卡的设备字段和「桌面索引」说明，产品内部为本机执行预留了位置。若上线，Instinct 会从纯云端变成云端加用户本机的混合环境，本地浏览器可以沿用用户的登录状态和住宅 IP，缓解上一节的反机器人拦截问题。截至 2026-12-13 的资料只能证明这一方向存在，不能证明会推出。

## 成本与限制

成本控制是免费策略的前提。据 Z Finance 整理的访谈，创始人称自建了混合推理与分发管线：不需即时响应的后台任务用空闲集群批处理，同一份算力的吞吐提高 3 到 8 倍；他还称算力集群交付周期长达数月，预判失误有「三到四倍的致命惩罚」，自己「耗费 40% 精力」在这件事上（[Z Finance：Noah Shinn 访谈整理]({{< relref "/docs/instinct/sources/community/2026-09-30-zfinance-noah-shinn-interview" >}})）。Z Finance 另一篇文章转述同一播客，补充后台任务被推迟到低谷时段、用价格极低的点存（spot）算力处理，并认为不自建调度、全靠上游实时接口的话，免费模式「几个月内就会被算力账单击穿」（资料作者观点，[Z Finance：齐俊元与伪命题]({{< relref "/docs/industry/sources/media/2026-10-21-zfinance-qi-junyuan-today" >}})）。12-02 的播客里，创始人称服务成本「每三个月 10 倍」地下降，且参与度和信任指标没有退化，预计 12 到 18 个月后服务一个个人助理的成本几乎可以忽略（[播客：Noah Shinn 谈 Instinct]({{< relref "/docs/instinct/sources/media/2026-12-02-david-senra-noah-shinn-interview" >}})）。12-10 接受 Bloomberg 采访时他再次称，随着用量增长，交付服务的成本已大幅下降（据节选，[Instinct 扩张到 Android 与自有应用]({{< relref "/docs/instinct/sources/media/2026-12-10-bloomberg-expands-android-app" >}})）。推理管线与模型的关系见 [模型]({{< relref "/docs/instinct/analysis/models" >}})。

用户侧可见的限制：Top5Apps 称它仅限邀请、满负荷运行，满负荷时「回复可能更慢」（[5 款智能体 12 月评测]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})）；Assistant Analysis 称私人访问阶段是公司扩展算力的时期，其 9-19 的 iMessage 基准会话中位回复时间 78 秒、p95 为 189 秒，一个日历任务耗时 861 秒（[Instinct 基准聚焦]({{< relref "/docs/instinct/sources/community/2026-09-23-instinct-assistant-analysis" >}})）；數位時代实测中 iMessage 曾约 10 分钟才回复（[數位時代实测]({{< relref "/docs/instinct/sources/media/2026-10-02-instinct-hands-on-businessnext" >}})）；Supermemory 作者称 24 小时内发太多消息，它会让用户「明天再来」，原因是超过一定 token 阈值就无法再压缩上下文（[Supermemory 拆解 Instinct 记忆]({{< relref "/docs/instinct/sources/community/2026-09-20-supermemory-instinct-memory-teardown" >}})）。资料没有公开的额度、并发或超时规则。Deepwater 的基准里，日常任务通过运行的中位时间是 2 分钟，与 Poke 同为最慢（其余产品 1 分钟），测试者归因于走短信（[Deepwater 六款基准]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})）；GeekWire 转述 The Information 称，夏末它租用 AI 服务器，有时会警告用户正满负荷运行（[GeekWire 解读 Amazon 交易]({{< relref "/docs/instinct/sources/media/2026-12-21-geekwire-amazon-deal" >}})）。12-28 的等候名单回复仍以扩展算力与可靠性解释为何限制人数（[Instinct AI 指南]({{< relref "/docs/instinct/sources/community/2026-12-29-instinct-waitlist-hands-on" >}})）。

## 资料缺口

- 官方没有技术文档：虚拟手机的形态、每个用户环境的持久性与隔离方式、主智能体所在的主机，都只有创始人口述和第三方观察；E2B 沙箱只有 Personal Agent Bench 一家确认。
- 12 月推出的 Android、iOS 应用是否在设备上承担执行工作（例如读取屏幕、本地操作），资料只说明它是新入口。
- Mac 桌面组件（本地浏览器、iMessage 中转）是否推出、何时推出。
- 限流与消息上限的具体规则；「每三个月 10 倍」降本的口径。
- 商家反机器人规则对 Instinct 的实际拦截率；Forter 份额 12-01 由 6% 跳到 10% 的原因。

## 主要资料

官方

- [官网首页]({{< relref "/docs/instinct/sources/official/2026-11-05-instinct-homepage" >}})：12-11 版官网「像你一样使用电话和电脑」的表述与新入口。

媒体

- [SiliconANGLE：C 轮与新功能]({{< relref "/docs/instinct/sources/media/2026-09-28-siliconangle-series-c" >}})：C 轮公告中虚拟电话与计算机的说法。
- [播客：Noah Shinn 谈 Instinct]({{< relref "/docs/instinct/sources/media/2026-12-02-david-senra-noah-shinn-interview" >}})：12-02 创始人谈 VM、浏览器与降本速度。
- [Instinct 扩张到 Android 与自有应用]({{< relref "/docs/instinct/sources/media/2026-12-10-bloomberg-expands-android-app" >}})：12-10 创始人称交付成本大幅下降（节选）。
- [GeekWire 解读 Amazon 交易]({{< relref "/docs/instinct/sources/media/2026-12-21-geekwire-amazon-deal" >}})：夏末租用 AI 服务器、满负荷提示的转述。
- [Instinct 进入 Google Messages]({{< relref "/docs/instinct/sources/media/2026-12-10-androidauthority-google-messages" >}})、[Meta 限制 Instinct 用 WhatsApp]({{< relref "/docs/instinct/sources/media/2026-12-10-engadget-whatsapp-ban" >}})：Google Messages 入口、渠道间迁移记忆与已连接账号。
- [Gadgets Now：毛伊岛之行]({{< relref "/docs/instinct/sources/media/2026-09-27-instinct-maui-trip-whatsapp" >}})：云机器与 Muse、OpenClaw 的对照。
- [數位時代实测]({{< relref "/docs/instinct/sources/media/2026-10-02-instinct-hands-on-businessnext" >}})：浏览器订位、注册购票与 10 分钟回复。
- [The Verge：对比 Muse 实测]({{< relref "/docs/instinct/sources/media/2026-10-09-verge-hands-on-muse" >}})：弹窗信息遗漏。
- [Jefferies 印度实测]({{< relref "/docs/instinct/sources/media/2026-12-08-jefferies-india-food-delivery-test" >}})：Jefferies 印度实测，只走网站、进不了纯应用平台。
- [Z Finance：齐俊元与伪命题]({{< relref "/docs/industry/sources/media/2026-10-21-zfinance-qi-junyuan-today" >}})：点存算力批处理与成本观点。
- [六款购物智能体排名]({{< relref "/docs/industry/sources/media/2026-11-21-forter-ai-shopping-agents-ranked" >}})、[智能体黑五 2026]({{< relref "/docs/industry/sources/media/2026-11-24-forter-agentic-bfcm-2026" >}})：scraper 类归类、Instinct 订单份额与反机器人拦截。

社区

- [Instinct 拆解]({{< relref "/docs/instinct/sources/community/2026-10-27-instinct-teardown-personal-agent-bench" >}})：E2B 沙箱、云浏览器、命令行工具面与强制读手册、桌面构建被关闭。
- [Instinct 基准聚焦]({{< relref "/docs/instinct/sources/community/2026-09-23-instinct-assistant-analysis" >}})：公司自述、基准中的回复时间。
- [Noah Shinn 谈应用与 Google 合作]({{< relref "/docs/instinct/sources/community/2026-12-10-sources-noah-shinn-app-google" >}})：12-10 发布 iOS 与 Android 应用。
- [Z Finance：Noah Shinn 访谈整理]({{< relref "/docs/instinct/sources/community/2026-09-30-zfinance-noah-shinn-interview" >}})：创始人讲后台作息、90% 后台负载与推理管线。
- [Supermemory 拆解 Instinct 记忆]({{< relref "/docs/instinct/sources/community/2026-09-20-supermemory-instinct-memory-teardown" >}})：git 记忆文件、bash 工具与「明天再来」。
- [Instinct 安全实测]({{< relref "/docs/instinct/sources/community/2026-11-10-instinct-security-test-refractal" >}})：委派工作进程与多浏览器会话。
- [免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}})：条款未描述本地组件、Mac 桌面区块截图。
- [75 天长测]({{< relref "/docs/instinct/sources/community/2026-11-04-gregtaieb-75-day-test" >}})、[AI by Aakash：一周实测]({{< relref "/docs/instinct/sources/community/2026-09-18-instinct-ai-review-testing" >}})、[旅行订票实测]({{< relref "/docs/industry/sources/community/2026-10-01-assistant-benchmark-travel-report" >}})：长测、凭证与订票方式。
- [B2A 经济：智能体购物]({{< relref "/docs/industry/sources/community/2026-11-23-b2a-economy-how-agents-buy" >}})、[五款智能体并排对照]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}})、[5 款智能体 12 月评测]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})：视觉化网站、云电脑对照、限流。
