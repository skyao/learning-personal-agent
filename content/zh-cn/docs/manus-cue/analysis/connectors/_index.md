---
title: "Manus Cue：连接器"
linkTitle: "连接器"
weight: 40
analyzedAt: 2026-12-14
sourcesUntil: 2026-12-13
description: >
  Cue 的应用页（连接器）有 Gmail、Outlook、Google Calendar、GitHub、Shopify 等，可以按应用单独设权限；技能遵循 SKILL.md 格式，可以对话创建、上传或从 GitHub 导入，与 Manus 不互通；付款走钱包，Link 早先仅限美国，桌面版 1.1.9 起跨地区可用。本地研究用 Parallel 的 Places API。Manus API 据称能联系 Cue 的智能体。连接机制与授权粒度官方仍未说明，Cue 更多依靠智能体自己的身份直接与外部服务打交道。
---

## 概要

- 官方只笼统地说经用户许可可以连接邮件、日历和消息服务。实测看到的应用页有 GitHub、Gmail、Outlook Mail、Google Calendar、Google Workspace、Shopify 等，可以按名称搜索，每个应用可以单独设权限；Gmail、Outlook Mail 都可以连多个账号。
- 连接器有时在任务中途出现：念洲让智能体注册 Notion 时，弹出了 AgentMail 的授权卡。Cue 自带的 @bot.cue.im 邮箱底层是否用 AgentMail，没有官方说法。
- 技能有三种添加方式（对话创建、上传、从 GitHub 导入），遵循 SKILL.md 格式，与 Manus 互不相通。
- 对外接口：Rank Agents 引 Manus API 文档，称 Cue 创建的智能体也可以经 Manus API 联系到；MCP 只是这位编辑的个人观察，官方没有确认。
- 钱包页列出银行卡、Shop Pay、Link 三种支付方式；Link 起初只限美国，钱包帮助页（12-01）称桌面版 1.1.9 起跨地区可用。
- 外部数据接口：Parallel 12-10 称 Cue 用它的 Places API 做本地研究，此前靠云端浏览器逐页看地图要几分钟，现在约 2 秒拿到结构化结果（厂商自述）。微信、QQ 等国内信息流接不进来。
- 鸿煊把 Cue 归为「独立身份」路线：智能体用自己的邮箱、电话、钱包直接对外办事，连接器反而不是重点。

## 连接器页

应用商店介绍称，经用户许可，Cue 可以连接并使用受支持的应用，包括电子邮件、日历和消息服务，用户可以随时决定 Cue 能用哪些应用、有哪些权限（[Google Play 介绍]({{< relref "/docs/manus-cue/sources/official/2026-11-04-google-play-listing" >}})、[App Store 介绍]({{< relref "/docs/manus-cue/sources/official/2026-11-05-app-store-listing" >}})）。

xiangxiang103 列出设置菜单有「连接器」一项，第一屏是 GitHub、Gmail、Meta Ads Manager、Instagram、Outlook Mail、Google Calendar、Google Workspace、Shopify，没有看到 Oura 和 MyFitnessPal；查机票时直接出现 Trip.com 卡片，预订平台不用专门连（[xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}})）。Datawhale 和鸿煊称官网展示的连接器有 Trip.com、Oura、Gmail、MyFitnessPal（[Datawhale]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})、[鸿煊]({{< relref "/docs/industry/sources/community/2026-11-06-hongxuan-what-is-new" >}})）。两者口径不同（应用内列表与官网展示），不矛盾。Rank Agents 引官方举例，网站方面还有 Taskrabbit、Fandango、Recreation.gov（[RankAgents 评测]({{< relref "/docs/manus-cue/sources/community/2026-11-20-rankagents-cue-review" >}})）。

后来的实测补充了应用页的用法：可以按名称搜索，每个应用可以单独设权限，例如 Google Workspace（[小墨同学上手指南]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiaomovps-cue-getting-started-guide" >}})、[念洲实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-nianzhou-cue-first-test" >}})）；邮箱方面可以连 Gmail 和 Outlook Mail，同类账号可以连多个（[innovaTopia 试用]({{< relref "/docs/manus-cue/sources/media/2026-11-28-innovatopia-cue-hands-on" >}})、[小墨同学上手指南]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiaomovps-cue-getting-started-guide" >}})）。念洲让智能体注册 Notion，中途弹出一张 AgentMail 的连接器授权卡，「使用 AgentMail 管理电子邮件收件箱、邮件、会话和草稿」，要用 Google 邮箱登录才能继续，Google 登录授予了什么权限作者没有看到；他查到 AgentMail 是一家做 AI 邮箱接口的公司，Cue 自带的邮箱底层是否用它，「没找到官方说法」（[念洲实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-nianzhou-cue-first-test" >}})）。

据 Rank Agents 转述的隐私政策：移除连接器后不再继续访问，但已经保存的内容不会删除；Google 数据遵循有限使用（Limited Use）规则（[RankAgents 评测]({{< relref "/docs/manus-cue/sources/community/2026-11-20-rankagents-cue-review" >}})）。

授权 Gmail 后，智能体可以从用户收件箱里找信息，例如酒店确认号、最晚免费取消时间（据 [xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}}) 转述官网示例）。这类连接器读的是用户自己的账号，与智能体自己的 @bot.cue.im 邮箱是两回事。

连接器用什么机制（官方 API、MCP 或其他）、授权粒度如何、失效如何处理，资料都没有说明。Cue 帮助中心的消息连接页区分了两件事：消息渠道是用来和智能体聊天的，应用连接器是让 Cue 使用另一个服务的，后者另有一篇帮助页（[帮助：消息连接]({{< relref "/docs/manus-cue/sources/official/2026-12-01-help-messaging-connections" >}})，资料库未收）。

浏览器路径同样没有资料显示有单独的控制。Dots 的管理员可以停用云端浏览器、按域名放行或屏蔽，Grok Bot 有 Enterprise 的网络控制和管站内操作的 Auto-review 规则，Muse 有网页访问的询问档与按网站放行（[Dots：连接器]({{< relref "/docs/dots/analysis/connectors" >}})、[Grok Bot：连接器]({{< relref "/docs/grok-bot/analysis/connectors" >}})、[Muse：连接器]({{< relref "/docs/muse/analysis/connectors" >}})）；Cue 截至 12-13 的资料里，没有网站允许或屏蔽列表、网页访问的询问设置或按网站设只读。能看到的约束有两种：实测中智能体在付款前、条款同意处、PayPay 转账前停下等确认（见[安全]({{< relref "/docs/manus-cue/analysis/security" >}})），用户可以在应用右侧的电脑面板实时看它操作、必要时接管浏览器（见[运行环境]({{< relref "/docs/manus-cue/analysis/runtime" >}})）。推断：Cue 常让智能体用自己的邮箱和账号去网站注册办事，浏览器能做什么更多受智能体自己账号的权限限制，而不是用户账号；但用户在云电脑浏览器里登录过的网站，资料没有说明有任何限制。

## 本地研究：从浏览器转向 Parallel 的 Places API

Parallel 12-10 发布面向个人智能体的结构化搜索，Cue 是文中 Places API 的客户案例（[Parallel：Cue 本地研究]({{< relref "/docs/manus-cue/sources/community/2026-12-10-parallel-cue-places-api" >}})，厂商博客）。据该文，Cue 原来做本地研究靠云端浏览器智能体逐页浏览地图，用户反映要花几分钟；改用 Places API 后，「在约 2 秒内把结构化的本地选项拉进其 Trip Planner」（同上）。文中引张涛的话称，查找本地信息是用户最常让 Cue 做的事之一（同上）。Parallel 称在同一批研究任务上与计算机操作并排比较，每个正确答案快 14 倍、便宜 4 倍；标题里的「快 300 倍」在收录的正文里没有对应的对照基数（同上）。这些数字都是厂商自述，没有独立验证。

推断：Cue 的定位是让智能体用自己的身份上网办事，本地研究改走结构化接口，说明高频、可结构化的查询正从浏览器操作移向数据接口，浏览器留给必须点网页的环节。这与运行环境页记录的「后台工具快，网页操作慢」一致（见[运行环境]({{< relref "/docs/manus-cue/analysis/runtime" >}})）。

## 钱包：Stripe Link，从仅限美国到跨地区

官网示例里反复出现「费用走我的 Link」，设置页弹窗「为 Cue 设置安全支付」，授权 Link 钱包让智能体替用户完成交易；添加支付方式的弹窗底部写着「仅在美国提供」（[xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}})）。innovaTopia 11-27 看到的钱包页列出银行卡、Shop Pay、Link 三种支付方式，其中 Link 目前只限美国（[innovaTopia 试用]({{< relref "/docs/manus-cue/sources/media/2026-11-28-innovatopia-cue-hands-on" >}})）；国内账号的钱包流程要求绑定国际账号，走不下去（[奇点研究社一周实测]({{< relref "/docs/manus-cue/sources/community/2026-10-19-qidianyanjiushe-cue-one-week" >}})）。钱包帮助页（12-01 修改）称 Link 自桌面版 1.1.9 起跨地区可用，个别银行、卡和商家仍可能拒绝；第三方购买的交易对象是商家，除非公司被标明为卖家（[帮助：钱包与购买]({{< relref "/docs/manus-cue/sources/official/2026-12-01-help-wallet-purchases" >}})）。钱包的审批规则见[安全](../security/)。

## Skills 与 Manus 分开

帮助文档写明，Cue 与 Manus 的 Skills 配置相互独立，在 Manus 中创建或导入的 Skills 不会自动出现在 Cue，需要在 Cue 内另行配置（[帮助：Skills]({{< relref "/docs/manus-cue/sources/official/2026-10-01-help-skills" >}})）。Rank Agents 和 Cue 与 Muse 对照都引了同一说法（[RankAgents 评测]({{< relref "/docs/manus-cue/sources/community/2026-11-20-rankagents-cue-review" >}})、[Cue 与 Muse 对照]({{< relref "/docs/industry/sources/community/2026-11-27-cue-vs-muse-design-comparison" >}})）。

技能有三种添加方式：在对话中创建、上传、从 GitHub 导入，格式是业界通行的 SKILL.md（[小墨同学上手指南]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiaomovps-cue-getting-started-guide" >}})、[innovaTopia 试用]({{< relref "/docs/manus-cue/sources/media/2026-11-28-innovatopia-cue-hands-on" >}})）。Simon聊AI 实测：GitHub 链接要指到 SKILL.md 所在的文件夹，贴合集仓库首页会报「SKILL.md not found in zip file」；导入后开关默认打开；用自己写的 Claude Code 格式技能做视频选题，技能里的格式规矩都照做了（[Simon聊AI 教程]({{< relref "/docs/manus-cue/sources/community/2026-09-29-hanzhang-cue-tutorial" >}})）。这与 Claude Duet 直接沿用 Claude 账号的技能和连接器不同（见 [Claude Duet：连接器]({{< relref "/docs/claude-duet/analysis/connectors" >}})）。

## 对外接口：Manus API，MCP 未确认

Rank Agents 引 Manus API v2 的文档，称在 Cue 里创建的智能体也可以经 Manus API 联系到，适合想从其他软件给智能体发任务的人（[RankAgents 评测]({{< relref "/docs/manus-cue/sources/community/2026-11-20-rankagents-cue-review" >}})）。据 Muse 替代品对照整理，Manus 的公开 REST API v2 覆盖任务、项目、文件、webhook、技能、连接器、自定义智能体，每个 API 密钥都有账户的完整访问权限（[Muse 替代品对照]({{< relref "/docs/industry/sources/media/2026-11-25-meta-muse-alternatives-9-agents" >}})）。这篇对照没有提到 Cue 能否通过它使用。

Rank Agents 的编辑还报告 Cue 支持 MCP 服务器，但这是他个人的观察，「Manus 的公开页面没有针对 Cue 具体确认 MCP」（[RankAgents 评测]({{< relref "/docs/manus-cue/sources/community/2026-11-20-rankagents-cue-review" >}})）。

## 生态策略

肖弘称「海外的生态开放，很容易就能做出不错的体验」，并在准备国内版本、希望与各方合作（据[财经涂鸦]({{< relref "/docs/manus-cue/sources/media/2026-09-29-caijingtuya-xiaohong-on-cue" >}})转述）。中金把 Cue 与 Instinct 归为「独立型助手」，认为其服务和工具调用受平台授权限制，外部模型、账户连接、电话与浏览器执行会产生持续费用（[中金]({{< relref "/docs/industry/sources/community/2026-11-04-cicc-personal-agent-outlook" >}})）。潮涌认为平台开始反抗（亚马逊封禁 Muse 购物、Manus 被监管拦下），靠模拟用户操作的路线面临平台关系风险（[潮涌]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}})）。奇点研究社在国内实测时发现，要跑通多智能体协同，得配置海外应用的接口并保持网络稳定；家长群、工作群、QQ、微信这些国内信息流「Cue目前都接不进去」（[奇点研究社一周实测]({{< relref "/docs/manus-cue/sources/community/2026-10-19-qidianyanjiushe-cue-one-week" >}})）。

推断：Cue 的连接器清单偏向通用办公与电商工具，与官网偏美国生活服务的示例并不完全对应；它对生活服务的覆盖更可能依靠智能体用自己的身份上网和打电话，而不是依靠连接器。这使它少受平台是否开放接口的限制，但更容易遇到注册风控和 IP 问题（见[运行环境](../runtime/)）。

## 资料缺口

- 完整连接器清单、连接机制、授权粒度与撤销方式；AgentMail 与 Cue 自带邮箱的关系。
- 浏览器路径有没有网站层面的设置（放行或屏蔽哪些网站、访问前是否询问）。
- Manus API 对 Cue 智能体开放的范围；MCP 支持的官方说明。
- 与商家（扫码点单、Explore）的合作方式；除 Parallel 外，Cue 还接了哪些结构化数据服务。
- Link 跨地区可用的实测。
- 除美国外的钱包地区计划。

## 主要资料

官方
- [Google Play 介绍]({{< relref "/docs/manus-cue/sources/official/2026-11-04-google-play-listing" >}})、[App Store 介绍]({{< relref "/docs/manus-cue/sources/official/2026-11-05-app-store-listing" >}})：连接应用的笼统说明
- [帮助：Skills]({{< relref "/docs/manus-cue/sources/official/2026-10-01-help-skills" >}})：Skills 与 Manus 分开
- [帮助：钱包与购买]({{< relref "/docs/manus-cue/sources/official/2026-12-01-help-wallet-purchases" >}})：Link 自 1.1.9 起跨地区可用
- [帮助：消息连接]({{< relref "/docs/manus-cue/sources/official/2026-12-01-help-messaging-connections" >}})：消息渠道与应用连接器的区分

社区（厂商博客）
- [Parallel：Cue 本地研究]({{< relref "/docs/manus-cue/sources/community/2026-12-10-parallel-cue-places-api" >}})：Cue 用 Places API 做本地研究，约 2 秒

媒体
- [财经涂鸦]({{< relref "/docs/manus-cue/sources/media/2026-09-29-caijingtuya-xiaohong-on-cue" >}})：肖弘谈海外生态
- [innovaTopia 试用]({{< relref "/docs/manus-cue/sources/media/2026-11-28-innovatopia-cue-hands-on" >}})：可连的邮箱、技能添加方式、钱包支付方式
- [Muse 替代品对照]({{< relref "/docs/industry/sources/media/2026-11-25-meta-muse-alternatives-9-agents" >}})：Manus REST API v2

社区
- [xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}})：连接器页第一屏、Trip.com 卡片、Link 钱包
- [Datawhale]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})、[鸿煊]({{< relref "/docs/industry/sources/community/2026-11-06-hongxuan-what-is-new" >}})：官网展示的连接器
- [中金]({{< relref "/docs/industry/sources/community/2026-11-04-cicc-personal-agent-outlook" >}})、[潮涌]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}})：独立型助手的平台限制
- [念洲实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-nianzhou-cue-first-test" >}})：应用页权限、AgentMail 授权卡
- [小墨同学上手指南]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiaomovps-cue-getting-started-guide" >}})、[Simon聊AI 教程]({{< relref "/docs/manus-cue/sources/community/2026-09-29-hanzhang-cue-tutorial" >}})：应用页搜索、技能导入
- [RankAgents 评测]({{< relref "/docs/manus-cue/sources/community/2026-11-20-rankagents-cue-review" >}})：Manus API、MCP 未确认、移除连接器的规则
- [奇点研究社一周实测]({{< relref "/docs/manus-cue/sources/community/2026-10-19-qidianyanjiushe-cue-one-week" >}})：国内信息流接不进
- [Cue 与 Muse 对照]({{< relref "/docs/industry/sources/community/2026-11-27-cue-vs-muse-design-comparison" >}})：技能不互通
