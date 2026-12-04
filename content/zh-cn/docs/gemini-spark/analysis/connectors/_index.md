---
title: "Gemini Spark：连接器"
linkTitle: "连接器"
weight: 40
analyzedAt: 2026-12-04
sourcesUntil: 2026-12-03
description: >
  Task（原 Spark）的连接以 Google 自家服务为主，11-17 起加入 Google Pay 与 Wallet；第三方应用官方称有 50 多个或 60 多个，另可自填 MCP 服务器（限美国）。没有连接器的网站靠浏览器，购物走 AP2 协议。10 月曾出现表格写入被策略检查拦截的故障。
---

## 概要

- 主力是 Google 自家服务：Workspace 全家、相册、通讯录、搜索系服务、YouTube，11-17 起加上 Google Pay 与 Wallet、Password Manager 登录。连接默认关闭，在设置中开启。
- 第三方应用从 I/O 时的 Canva、OpenTable、Instacart 三家扩到「50 多个」（11 月产品页）或「60 多个」（11-17 博客），产品页列出的品牌包括 Lyft、Peloton、Notion、Figma、Shopify、QuickBooks、Adobe Creative Cloud 等。开发者可申请加入 Connected Apps Platform。
- 自定义 MCP 应用 6 月 29 日起可用，限美国、18 岁以上、个人账号、英语；Google 不监控第三方服务器，所有写入操作要手动确认。
- 购物走 Google Pay 与 Agent Payments Protocol（AP2），Visa、Mastercard 提供令牌；Universal Commerce Protocol（UCP）是下一步。
- 连接器之外，网站交给本地 Chrome 或远程浏览器；开放网页对智能体「相当敌对」，Amazon 等网站会拦截。
- 2026-10-13 至 10-16 Spark 能读不能写 Google 表格，报错「Blocking policy check failed」；Google 没有公开说明。

## Google 自家服务

截至 2026-11-28 的帮助页列出的可用服务：通讯录、Gemini Notebook、Google Pay 与 Wallet、Google 相册、Workspace（日历、文档、云端硬盘、Gmail、Keep、表格、幻灯片、Google Tasks）、搜索服务（搜索、财经、航班、酒店、地图）、YouTube、若干第三方应用，以及经确认的「使用 Google 登录」或 Password Manager 登录（[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})）。11 月产品页的原生连接是 Gmail、日历、Drive、文档、表格、幻灯片、YouTube、Google 地图，连接默认关闭（[11 月产品页]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-tasks-product-page" >}})）。

Workspace 中能做的操作（[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})）：

| 应用 | 操作 |
| --- | --- |
| 日历 | 查看、回复邀请、新建、改期、取消、找空档 |
| Gmail | 搜索与汇总、起草、转发、回复、贴标签 |
| 云端硬盘、文档、表格、幻灯片 | 搜索、读取、重命名、删除、编辑、读评论；编辑共享文件要用户先审阅修改 |
| Keep、Google Tasks | 查找与创建；Google Tasks 私密任务的批量操作可以不经确认 |

这些能力分批加入：6 月 29 日接入 Google Tasks、Keep 和读取文档评论，7 月 14 日扩充表格、幻灯片和共享文件的编辑（[更新日志]({{< relref "/docs/gemini-spark/sources/official/2026-07-17-whats-new-for-spark" >}})）；8 月 13 日改用 Gemini 3.7 Flash 时官方称改进了对 Workspace 的工具使用（[3.7 Flash 发布]({{< relref "/docs/gemini-spark/sources/official/2026-08-13-gemini-3-7-flash-spark" >}})）；约 2026-09 起相册在任务中逐步可用（[帮助：相册工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-google-photos-workflows" >}})）。heysidekick 指出，Gemini 里的 Google Workspace 是一个连接，断开会同时切断 Gmail、日历、云端硬盘、Keep、Tasks（[heysidekick 辨析]({{< relref "/docs/gemini-spark/sources/community/2026-11-25-heysidekick-tasks-vs-google-tasks" >}})）；Easy AI How-Tos 的免费账号实测也只遇到一个同意屏，而不是每个应用一个，同意屏中提到人工审核和数据可能用于训练（[免费版 Tasks 实测（Easy AI How-Tos）]({{< relref "/docs/gemini-spark/sources/media/2026-11-28-how-to-use-gemini-tasks" >}})，详见[隐私]({{< relref "/docs/gemini-spark/analysis/privacy" >}})）。

Lifehacker 认为 Gmail 集成「深入而稳定，光这一点就值了」，留在 Google 生态内最好（[Lifehacker 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-gemini-tasks-surprisingly-useful" >}})）。

## 第三方应用

| 时间 | 第三方连接 | 资料 |
| --- | --- | --- |
| 2026-05-19 | Canva、OpenTable、Instacart（MCP） | [I/O 发布稿]({{< relref "/docs/gemini-spark/sources/official/2026-05-19-next-evolution-gemini-app" >}}) |
| 2026-07-01、07-07 | Canva、Instacart、OpenTable 推出；Dropbox、Zillow 接入 | [更新日志]({{< relref "/docs/gemini-spark/sources/official/2026-07-17-whats-new-for-spark" >}}) |
| 2026-11-17 | 「60 多个」常用应用；开发者可申请加入 Connected Apps Platform | [免费开放博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-tasks-gemini-free" >}}) |
| 2026-11-28 | 「50 多个」第三方应用，示例有 Lyft、Peloton、Zoho、monday.com、Shopify、QuickBooks、Notion、Figma、Granola、Adobe Creative Cloud、Canva、Dropbox、Zillow | [11 月产品页]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-tasks-product-page" >}}) |

两处官方数字不同，资料中没有清单可以核对。第三方的对照是 Dots 经插件连 4,000 多个应用、Claude Duet 6,000 多个连接器和插件（[iThome 五款比较]({{< relref "/docs/industry/sources/media/2026-10-02-ithome-five-proactive-agents" >}})、[Freistyle AI 小企业对比]({{< relref "/docs/industry/sources/community/2026-11-05-ai-agents-compared-small-business" >}})）。

连接应用的权限按操作设定：每项操作可设「始终允许」或「每次都询问」，对所有任务线程生效；部分日历操作（更新活动、发送邀请）按设计自动执行（[帮助：任务权限]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-task-permissions" >}})）。

推断：第三方数量从 3 家增长到五六十家，但与 Dots、Duet 的数千个相比仍少一个数量级；Task 的覆盖面主要来自 Google 自家服务加浏览器操作。

## 自定义 MCP 应用

6 月 29 日起可以用 MCP 服务器地址接入应用（[更新日志]({{< relref "/docs/gemini-spark/sources/official/2026-07-17-whats-new-for-spark" >}})）。截至 2026-11-28 的帮助页（[帮助：自定义应用]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-custom-apps" >}})）：

- **接入**：在网页版「已连接应用」设置中填 MCP 服务器地址；不支持动态客户端注册的可以手动填凭据；接入后移动应用和网页应用都可用，用 `@` 指定。开发者可用 Gemini Developer Mode 调试。
- **准入**：年满 18 岁且在美国、个人账号、开启 History、仅英语，只在移动应用和网页版。
- **撤销**：断开、从 Google 账号解除 MCP 服务器关联，或从设置中移除。
- **风险**：Google 不控制、不监控、不保护第三方 MCP 服务器；「目前，Gemini 对任何写入操作都要求手动确认」。

Muse 替代品对照一文称无法确认自定义 MCP 的现状（[Muse 替代品对照]({{< relref "/docs/industry/sources/media/2026-11-25-meta-muse-alternatives-9-agents" >}})）；帮助页仍在说明这一功能。

## 支付：Google Pay 与 AP2

11-17 起，任务可以替用户付款（[免费开放博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-tasks-gemini-free" >}})、[发布说明 11-17]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-release-notes-tasks" >}})、[帮助：购买与付款]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-purchases-payments" >}})）：

- 走 Google Pay 和 Agent Payments Protocol（AP2）；Visa、Mastercard 提供数字令牌，American Express「即将支持」；实际卡号与商家分离，可能使用虚拟卡号。
- 收据与物流进入 Google Wallet，Wallet 同日扩展到 iOS；Wallet 网站的 Agents 页面列出进行中的购买任务。
- 用 Google 的 Shopping Graph 比较商品；博客示例中 Gemini 还找到折扣码。Instacart 的流程是 Gemini 加好购物车后把订单交给 Instacart 完成。
- 下一步要把 Universal Commerce Protocol（UCP）集成进 Gemini。

支付的确认与额度规则见[安全]({{< relref "/docs/gemini-spark/analysis/security" >}})。

## 没有连接器时走浏览器

本地 Chrome 与远程浏览器的分工见[运行环境]({{< relref "/docs/gemini-spark/analysis/runtime" >}})。官方博客承认部分网站上 Gemini 只能走完大部分流程，再把屏幕交还用户点最后一个按钮，并主张智能体与网站之间需要「开放、可验证的标准」，默认拦截机器人的做法需要更细致的处理（[免费开放博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-tasks-gemini-free" >}})）。Lifehacker 引 Engadget 称网站正在屏蔽智能体，实测中 Amazon 被立刻拦截（[Lifehacker 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-gemini-tasks-surprisingly-useful" >}})）。WIRED 10 月的午餐测试中，Spark 通过 DoorDash 只给老板点了一个 5 美元的卷，是该项唯一真正失败的一款（[WIRED：六款智能体]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})）。

## 表格写入被策略检查拦截（2026-10）

一则 Google 开发者论坛帖子记录：2026-10-13 起楼主的 Spark 能读表格但写入全部失败，内部工具 `sheets_agent:call` 返回「Blocking policy check failed」，香港和美国的个人账号都遇到；楼主转述 Google 支持建议改用表格里的 Gemini 侧边栏；10-16 楼主回报「后端回归问题似乎已完全解决」（[开发者论坛：表格写入失败]({{< relref "/docs/gemini-spark/sources/community/2026-10-13-google-dev-forum-sheets-blocked" >}})）。Google 没有公开说明，此后的资料中没有同类报告。

## 资料缺口

- 第三方应用的完整清单（50 多个还是 60 多个）；Connected Apps Platform 的审核规则。
- 自定义 MCP 应用何时开放到美国以外和 Mac。
- AP2 的独立分析；哪些商家支持 Google Pay 结账。
- 10 月表格写入故障的官方说明。

## 主要资料

- 官方：[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})（服务与操作清单）；[11 月产品页]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-tasks-product-page" >}})、[免费开放博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-tasks-gemini-free" >}})（第三方数量、AP2、UCP）；[帮助：自定义应用]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-custom-apps" >}})（自定义 MCP）；[帮助：任务权限]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-task-permissions" >}})；[帮助：购买与付款]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-purchases-payments" >}})、[发布说明 11-17]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-release-notes-tasks" >}})；[I/O 发布稿]({{< relref "/docs/gemini-spark/sources/official/2026-05-19-next-evolution-gemini-app" >}})、[更新日志]({{< relref "/docs/gemini-spark/sources/official/2026-07-17-whats-new-for-spark" >}})、[3.7 Flash 发布]({{< relref "/docs/gemini-spark/sources/official/2026-08-13-gemini-3-7-flash-spark" >}})、[帮助：相册工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-google-photos-workflows" >}})。
- 媒体：[Lifehacker 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-gemini-tasks-surprisingly-useful" >}})、[免费版 Tasks 实测（Easy AI How-Tos）]({{< relref "/docs/gemini-spark/sources/media/2026-11-28-how-to-use-gemini-tasks" >}})；[iThome 五款比较]({{< relref "/docs/industry/sources/media/2026-10-02-ithome-five-proactive-agents" >}})、[WIRED：六款智能体]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})、[Muse 替代品对照]({{< relref "/docs/industry/sources/media/2026-11-25-meta-muse-alternatives-9-agents" >}})。
- 社区：[开发者论坛：表格写入失败]({{< relref "/docs/gemini-spark/sources/community/2026-10-13-google-dev-forum-sheets-blocked" >}})、[heysidekick 辨析]({{< relref "/docs/gemini-spark/sources/community/2026-11-25-heysidekick-tasks-vs-google-tasks" >}})；[Freistyle AI 小企业对比]({{< relref "/docs/industry/sources/community/2026-11-05-ai-agents-compared-small-business" >}})。
