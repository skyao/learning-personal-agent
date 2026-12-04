---
title: "Instinct：运行环境"
linkTitle: "运行环境"
weight: 10
analyzedAt: 2026-12-04
sourcesUntil: 2026-12-04
description: >
  Instinct 在公司服务器上为智能体配一台云端电脑和一部虚拟手机，像人一样操作网站，主要工作在后台批量完成；截至 2026-12-04 的资料没有在用户设备上运行的组件。
---

## 概要

- 智能体运行在 Instinct 的服务器上：官方称它「能像你一样使用手机和电脑」，创始人称每个智能体有自己的电话号码和云端电脑。用户设备上没有运行组件，入口只是消息应用和电话。
- 操作方式是浏览器自动化：注册账号、填表、付款都走网站自己的页面。Forter 据此把它归为 scraper 类购物智能体，这类流量容易被商家的反机器人规则拦下。
- 大部分工作在后台：创始人称 90% 以上的工作负载与 Token 吞吐发生在用户看不见的云端，后台任务推迟到低谷时段批处理。环境里还有类 bash 工具、委派工作进程和多个浏览器会话。
- 成本与限制：创始人称服务成本「每三个月 10 倍」地下降，但资料中也有容量紧张时限流、消息隔约 10 分钟才回复、单日消息过多被要求「明天再来」的记录。
- 2026-08 曾有截图显示规划中的 Mac 桌面组件（经 Mac 收发 iMessage、本地浏览器），截至 11-24 未上线、无官方公告。

## 每个智能体一台云端电脑

官网首页称智能体「能像你一样使用手机和电脑」，「没有新的界面」（[官网首页]({{< relref "/docs/instinct/sources/official/2026-11-05-instinct-homepage" >}})）。SiliconANGLE 转述 C 轮公告：Instinct 能「像人类一样使用设备」，有自己的虚拟电话和计算机，加载网页和应用并直接交互（[SiliconANGLE：C 轮与新功能]({{< relref "/docs/instinct/sources/media/2026-09-28-siliconangle-series-c" >}})）。据 Z Finance 整理的 Colossus 访谈，创始人 Noah Shinn 称智能体有专属电话号码、邮箱和一台完整配置的云端电脑，原则上用户能在互联网上独立完成的事它都能代劳（[Z Finance：Noah Shinn 访谈整理]({{< relref "/docs/instinct/sources/community/2026-09-30-zfinance-noah-shinn-interview" >}})）。12-02 的播客中他把基础设施列为算力、VM 和浏览器（[播客：Noah Shinn 谈 Instinct]({{< relref "/docs/instinct/sources/media/2026-12-02-david-senra-noah-shinn-interview" >}})）。

第三方的描述一致。Gadgets Now 记者在毛伊岛行程实测中写道，它「就在自己的一台云机器上完成工作」，并把它与 Muse（Meta 的云虚拟机）、OpenClaw（用户自己的硬件）对照（[Gadgets Now：毛伊岛之行]({{< relref "/docs/instinct/sources/media/2026-09-27-instinct-maui-trip-whatsapp" >}})）。Offhand 的五款对照表写它有自己的云电脑、带浏览器，不使用用户的电脑（[五款智能体并排对照]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}})）。一篇解读条款的社区文章称，现行条款与隐私政策没有描述任何在用户设备本地运行的组件，公司从设备只收设备类型、IP 和大致位置（[免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}})）。Top5Apps 的说法不同：它称 Instinct「不寻常地」接入设备屏幕、音频与位置（[5 款智能体 12 月评测]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})）；这与内测期条款的范围有关，见 [隐私]({{< relref "/docs/instinct/analysis/privacy" >}})。

推断：「手机」「电脑」都是云端的虚拟环境，用户端不承担计算。资料未说明虚拟手机是真机、模拟器还是只是电话号码，也未说明每个用户的环境是否持久、是否与其他用户隔离。

## 像人一样操作网站

实测记录的操作都走网站自己的界面。數位時代的记者看到它用浏览器查餐厅空位并填写订位表单，在小田急 EMot 替记者注册账号购票，在 TableCheck 以访客身份预约（[數位時代实测]({{< relref "/docs/instinct/sources/media/2026-10-02-instinct-hands-on-businessnext" >}})）。75 天长测的作者记录它在预订平台替作者创建账号、找场地、付款，约十场 padel 比赛全流程办妥，也会在购物车里直接试促销码（[75 天长测]({{< relref "/docs/instinct/sources/community/2026-11-04-gregtaieb-75-day-test" >}})）。一份旅行订票实测把它的方式写为「浏览器 + 订票接口」，改签因需要 Duffel 支持而未完成（[旅行订票实测]({{< relref "/docs/industry/sources/community/2026-10-01-assistant-benchmark-travel-report" >}})）。登录凭证方面，有用户实测它可使用 1Password 同步的凭证（[AI by Aakash：一周实测]({{< relref "/docs/instinct/sources/community/2026-09-18-instinct-ai-review-testing" >}})）。

Forter 的两篇资料把 Instinct 与 Muse、Grok 归为 scraper 智能体：驱动商店自有页面完成浏览、加购、填表、付款，不走 ACP、UCP 这类协议；Forter 提醒，一刀切地挑战自动化浏览器会把这些智能体的用户挡在门外（[六款购物智能体排名]({{< relref "/docs/industry/sources/media/2026-11-21-forter-ai-shopping-agents-ranked" >}})、[智能体黑五 2026]({{< relref "/docs/industry/sources/media/2026-11-24-forter-agentic-bfcm-2026" >}})）。浏览器环境也带来遗漏：The Verge 记者的游泳课任务里，它漏掉了藏在弹窗里的先修课要求（[The Verge：对比 Muse 实测]({{< relref "/docs/instinct/sources/media/2026-10-09-verge-hands-on-muse" >}})）。这类效果问题见 [实际效果与可靠性]({{< relref "/docs/instinct/analysis/reliability" >}})。

## 后台的工作方式

据 Z Finance 整理的访谈，创始人称智能体有自己的作息，可在全天任意时间「苏醒」，例如早 6 点梳理日程和未读邮件、下午发现行程冲突后介入，并称 90% 以上的工作负载与 Token 吞吐发生在云端后台；需要时还能即时生成网页或交互式 Mini App 给用户看复杂行程（[Z Finance：Noah Shinn 访谈整理]({{< relref "/docs/instinct/sources/community/2026-09-30-zfinance-noah-shinn-interview" >}})）。a16z 的测试中，同样的请求 Instinct 为选项做了一个「漂亮的视觉化网站」（[B2A 经济：智能体购物]({{< relref "/docs/industry/sources/community/2026-11-23-b2a-economy-how-agents-buy" >}})）。

社区拆解看到的内部结构：Supermemory 称它的记忆以 git 管理的 Markdown 文件保存，智能体用类 bash 工具做 grep、列文件、查 git，另有管理待办的工具（[Supermemory 拆解 Instinct 记忆]({{< relref "/docs/instinct/sources/community/2026-09-20-supermemory-instinct-memory-teardown" >}})）。安全测试中它动用了委派工作进程（delegated workers）和多个浏览器会话，事后只能说「有些操作可能已经完成了」，请测试者先查状态（[Instinct 安全实测]({{< relref "/docs/instinct/sources/community/2026-11-10-instinct-security-test-refractal" >}})）。智能体还自述能运行 Python、FFmpeg、Node.js 处理图片和视频、无需用户提供 API 密钥，作者未验证（[免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}})）。

## 规划中的 Mac 本地组件

据[免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}})一文转述，安全研究员 Jane Manchun Wong 8 月 29 日发布的未发布测试版面板截图中有「桌面（Desktop）」区块：通过用户的 Mac 读取并发送 iMessage，以及一个在该 Mac 上运行的「本地浏览器」，提示下载桌面 App。作者 11 月 24 日新建账号时设置里没有这一区块，也没有官方公告（[免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}})）。

推断：若上线，Instinct 会从纯云端变成云端加用户本机的混合环境，本地浏览器可以沿用用户的登录状态和住宅 IP，缓解上一节的反机器人拦截问题。截至 2026-12-04 的资料只能证明这一方向在 8 月出现过。

## 成本与限制

成本控制是免费策略的前提。据 Z Finance 整理的访谈，创始人称自建了混合推理与分发管线：不需即时响应的后台任务用空闲集群批处理，同一份算力的吞吐提高 3 到 8 倍；他还称算力集群交付周期长达数月，预判失误有「三到四倍的致命惩罚」，自己「耗费 40% 精力」在这件事上（[Z Finance：Noah Shinn 访谈整理]({{< relref "/docs/instinct/sources/community/2026-09-30-zfinance-noah-shinn-interview" >}})）。Z Finance 另一篇文章转述同一播客，补充后台任务被推迟到低谷时段、用价格极低的点存（spot）算力处理，并认为不自建调度、全靠上游实时接口的话，免费模式「几个月内就会被算力账单击穿」（资料作者观点，[Z Finance：齐俊元与伪命题]({{< relref "/docs/industry/sources/media/2026-10-21-zfinance-qi-junyuan-today" >}})）。12-02 的播客里，创始人称服务成本「每三个月 10 倍」地下降，且参与度和信任指标没有退化，预计 12 到 18 个月后服务一个个人助理的成本几乎可以忽略（[播客：Noah Shinn 谈 Instinct]({{< relref "/docs/instinct/sources/media/2026-12-02-david-senra-noah-shinn-interview" >}})）。推理管线与模型的关系见 [模型]({{< relref "/docs/instinct/analysis/models" >}})。

用户侧可见的限制：Top5Apps 称它在容量紧张时会限流，「responses may be slower」（[5 款智能体 12 月评测]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})）；數位時代实测中 iMessage 曾约 10 分钟才回复（[數位時代实测]({{< relref "/docs/instinct/sources/media/2026-10-02-instinct-hands-on-businessnext" >}})）；Supermemory 作者称 24 小时内发太多消息，它会让用户「明天再来」，原因是超过一定 token 阈值就无法再压缩上下文（[Supermemory 拆解 Instinct 记忆]({{< relref "/docs/instinct/sources/community/2026-09-20-supermemory-instinct-memory-teardown" >}})）。资料没有公开的额度、并发或超时规则。

## 资料缺口

- 官方没有技术文档：虚拟手机的形态、每个用户环境的持久性与隔离方式、委派工作进程的结构，都只有创始人口述和第三方观察。
- Mac 桌面组件（本地浏览器、iMessage 中转）是否推出、何时推出。
- 限流与消息上限的具体规则；「每三个月 10 倍」降本的口径。
- 商家反机器人规则对 Instinct 的实际拦截率。

## 主要资料

官方

- [官网首页]({{< relref "/docs/instinct/sources/official/2026-11-05-instinct-homepage" >}})：「像你一样使用手机和电脑」的官方表述。

媒体

- [SiliconANGLE：C 轮与新功能]({{< relref "/docs/instinct/sources/media/2026-09-28-siliconangle-series-c" >}})：C 轮公告中虚拟电话与计算机的说法。
- [播客：Noah Shinn 谈 Instinct]({{< relref "/docs/instinct/sources/media/2026-12-02-david-senra-noah-shinn-interview" >}})：12-02 创始人谈 VM、浏览器与降本速度。
- [Gadgets Now：毛伊岛之行]({{< relref "/docs/instinct/sources/media/2026-09-27-instinct-maui-trip-whatsapp" >}})：云机器与 Muse、OpenClaw 的对照。
- [數位時代实测]({{< relref "/docs/instinct/sources/media/2026-10-02-instinct-hands-on-businessnext" >}})：浏览器订位、注册购票与 10 分钟回复。
- [The Verge：对比 Muse 实测]({{< relref "/docs/instinct/sources/media/2026-10-09-verge-hands-on-muse" >}})：弹窗信息遗漏。
- [Z Finance：齐俊元与伪命题]({{< relref "/docs/industry/sources/media/2026-10-21-zfinance-qi-junyuan-today" >}})：点存算力批处理与成本观点。
- [六款购物智能体排名]({{< relref "/docs/industry/sources/media/2026-11-21-forter-ai-shopping-agents-ranked" >}})、[智能体黑五 2026]({{< relref "/docs/industry/sources/media/2026-11-24-forter-agentic-bfcm-2026" >}})：scraper 类归类与反机器人拦截。

社区

- [Z Finance：Noah Shinn 访谈整理]({{< relref "/docs/instinct/sources/community/2026-09-30-zfinance-noah-shinn-interview" >}})：创始人讲后台作息、90% 后台负载与推理管线。
- [Supermemory 拆解 Instinct 记忆]({{< relref "/docs/instinct/sources/community/2026-09-20-supermemory-instinct-memory-teardown" >}})：git 记忆文件、bash 工具与「明天再来」。
- [Instinct 安全实测]({{< relref "/docs/instinct/sources/community/2026-11-10-instinct-security-test-refractal" >}})：委派工作进程与多浏览器会话。
- [免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}})：条款未描述本地组件、Mac 桌面区块截图。
- [75 天长测]({{< relref "/docs/instinct/sources/community/2026-11-04-gregtaieb-75-day-test" >}})、[AI by Aakash：一周实测]({{< relref "/docs/instinct/sources/community/2026-09-18-instinct-ai-review-testing" >}})、[旅行订票实测]({{< relref "/docs/industry/sources/community/2026-10-01-assistant-benchmark-travel-report" >}})：长测、凭证与订票方式。
- [B2A 经济：智能体购物]({{< relref "/docs/industry/sources/community/2026-11-23-b2a-economy-how-agents-buy" >}})、[五款智能体并排对照]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}})、[5 款智能体 12 月评测]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})：视觉化网站、云电脑对照、限流。
