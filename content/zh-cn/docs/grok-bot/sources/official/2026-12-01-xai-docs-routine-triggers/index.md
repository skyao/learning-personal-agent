---
title: "文档（docs.grok.com）：例程触发器"
linkTitle: "docs：例程触发器"
date: 2026-12-01
originalTitle: "Routine triggers"
sourceUrl: "https://docs.grok.com/grok-bot/routine-triggers"
author: "未署名"
publisher: "SpaceXSI（Grok Bot 文档，docs.grok.com）"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-01
dateNote: "文档不标发布日期；日期取页面结构化数据中的最后修改时间（2026-12-01）"
tags: [持续执行, 连接器]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：docs.grok.com 侧边栏新增的参考页，本轮首次发现；此前触发器的种类、收窄条件、webhook 与限额数字写在「技能与例程」页内，本轮该页改版后移至此处。直接下载站点提供的 Markdown 版本，去掉了文首的分组标签。原文全文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：触发器决定例程何时运行：按设定时间，或在所用应用中发生某件事时；用户不从列表里挑触发器，而是告诉 Bot 什么应启动例程，由 Bot 选定触发器，在例程的 When to run 里以文字显示。触发器一览表列出 Schedule、Slack、GitHub、Teams、Linear、Sentry、PagerDuty、Bot 邮箱、Gmail、Webhook 与 Watch an app 各自的启动条件与收窄维度；Slack、GitHub、Teams、Linear、Sentry、PagerDuty 触发器用 Cursor 账号上连接的应用，与 Bot 读写所用的应用是分开的，Slack 触发器听不到私信。Bot 邮箱触发器可按发件人、主题、回复、认证与附件过滤，默认跳过未通过标准邮件认证的发件人；Gmail 触发器与 Watch an app 必须作为例程的唯一触发器，Watch an app 每 10 分钟检查一次、网页不早于每 15 分钟、最多看 5 个网页。文末 Limits 表给出限额：每个 Bot 50 个例程、每例程保留 20 条运行记录、定时至少间隔 5 分钟、每例程最多 8 个触发器、每小时全部例程合计最多 300 次、单个例程最多 200 次，超限运行失败且不自动重试。

**保留理由**：首次系统列出 Grok Bot 全部例程触发器的种类、启动条件与收窄维度，以及例程的完整限额表，是查对持续执行机制的官方参考页，此前收录的「技能与例程」页只讲了其中一部分。

---

例程触发器

触发器决定[例程](https://docs.grok.com/grok-bot/skills-routines-and-automations)何时运行：在设定的时间，或在所用应用中发生某件事时。用户不从列表里挑选触发器。告诉 Bot 什么应启动例程，由 Bot 选定触发器；打开例程，查看**何时运行（When to run）**（手机上为**计划（Schedule）**）即可看到文字说明。要设置触发器，见[从事件触发工作](https://docs.grok.com/grok-bot/skills-routines-and-automations#trigger-work-from-an-event)。

## 触发器

| 触发器 | 在以下情况启动一次运行 | 可按以下维度收窄 |
| --- | --- | --- |
| [计划](https://docs.grok.com/grok-bot/skills-routines-and-automations#schedules-and-time-zones) | 设定的时间到来时 | 无 |
| [Slack](https://x.ai/bot/plugin/674) | Bot 被提及、发布了某个词或短语、有人（或仅用户本人）用任意表情符号或指定的表情符号作出回应，或发布了任意消息时 | 频道、发件人、文本和表情符号 |
| [GitHub](https://x.ai/bot/plugin/48677658) | 拉取请求（pull request）被打开、更新、合并或关闭；评审被请求、通过或要求修改；发布了评论；评审讨论串被解决或重新打开；议题（issue）被指派；或持续集成（CI）通过或失败时 | 仓库、单个拉取请求或选定的用户。更新和评论需要单个拉取请求或选定的用户，持续集成需要单个拉取请求或单个分支 |
| [Teams](https://x.ai/bot/plugin/63354504) | 发布了消息时 | 团队、频道和文本 |
| [Linear](https://x.ai/bot/plugin/512) | 议题被创建或更改状态，或周期结束时 | 团队、项目、标题、状态、周期和负责人 |
| [Sentry](https://x.ai/bot/plugin/579) | 议题被创建、解决、指派、归档、未解决或更改时 | 项目、标题和状态 |
| [PagerDuty](https://x.ai/bot/plugin/1089) | 事件被触发、确认、解决、升级或更改时 | 服务、标题和状态 |
| [Bot 邮箱](https://docs.grok.com/grok-bot/routine-triggers#your-bots-email-address) | 邮件从允许的发件人处到达时 | 发件人、主题、回复、认证和附件 |
| [Gmail](https://x.ai/bot/plugin/45893410) | 新邮件到达已连接的任一 Gmail 账号时 | 发件人、主题和账号 |
| [Webhook](https://docs.grok.com/grok-bot/routine-triggers#webhooks) | 另一服务向例程的网址发送请求时 | 请求的正文和请求头 |
| [监视应用](https://docs.grok.com/grok-bot/routine-triggers#watch-an-app-or-web-page) | 一次检查发现所询问的变化，如新增项目、变化的值或新状态时 | 每个项目的字段 |

要收窄触发器，告诉 Bot 即可，例如「仅 Payments 团队的 Linear 议题」或「仅主题包含 invoice 的邮件」。不匹配的事件不会启动运行。对于字段无法表达的判断，例如「客户投诉」，Bot 可以描述哪些事件算数，每个事件会先对照该描述进行检查。计划触发器和 GitHub 触发器不能这样收窄。

## 添加触发器之前

* Slack、GitHub、Microsoft Teams、Linear、Sentry 和 PagerDuty 触发器使用连接到 Cursor 账号的应用，这些应用与 Bot 用于读取和发布的应用是分开的。Slack 或 GitHub 未连接时，Bot 会显示一张卡片以连接它们。Gmail 触发器和受监视的应用使用 Bot 的应用。
* 对于 Slack，把 Cursor 应用邀请到频道中；如果 Bot 有自己的 Slack 应用，则邀请 Bot 本身；否则触发器永远不会运行。Slack 触发器听不到私信，因此对于私信，Bot 会改为按间隔检查 Slack。
* 触发器只针对触发器创建之后的新活动启动运行，不针对此前的任何活动。
* 例程会在其任一触发器触发时运行。Gmail 触发器或监视应用的触发器必须是例程的唯一触发器。
* 触发器要尽量收窄。在繁忙频道中对每条消息都触发的触发器会频繁运行，把用量花在不需要 Bot 的消息上。

## Bot 的邮箱地址

当邮件从所列出的发件人处到达[Bot 的地址](https://docs.grok.com/grok-bot/computer-and-apps#give-your-bots-an-email-address)时，例程可以运行；发件人可以是具体地址，也可以是整个域名，例如 `*@example.com`，也可以是任何人。默认情况下，它会跳过未通过标准邮件认证的发件人；如果要求 Bot 包含这些发件人，「何时运行」会加上「包括未通过身份验证的发件人」。此触发器适用于有意发给 Bot 的邮件；发到自己收件箱的邮件则使用 Gmail 触发器。

## Webhook

向 Bot 索要一个 Webhook 触发器，然后打开例程。其 **Webhook** 部分有网址（桌面端显示为 **POST 到**，手机上显示为 **网址**）、密钥和完整的 `Authorization: Bearer <key>` 请求头，每项只需点击或点按一下即可复制。

用该请求头发送一个 HTTP POST 请求，并可选择附上一个 JSON 正文，Bot 会随例程的指令一起收到它。`200` 响应表示例程接受了请求：一次运行已启动，除非例程对 Webhook 做了收窄而该请求不匹配。这并不表示运行已完成；请在 Bot 的聊天中查看结果。任何其他响应都表示没有运行启动，因此请检查例程是否未暂停、请求是否使用了当前密钥，以及例程是否未超过每小时限额。

## 监视应用或网页

对于没有自带触发器的应用，Bot 可以改为按间隔检查，例如「我们 pipeline tracker 中的新行」或「此页面上的价格变化」。保存例程之前，Bot 会运行一次检查以确认其有效，当时已有的内容都算作已看过。除非要求其他间隔，否则它每 10 分钟检查一次，因此运行会在变化后的第一次检查时启动。网页的检查间隔不短于每 15 分钟一次，所有例程加起来最多可以监视 5 个网页。

只能在自己与个人 Bot 的聊天中设置此功能，且它只读取自己连接的应用，因为每次检查都是以用户的身份读取它们。

## 限额

| 限额 | 数值 |
| --- | --- |
| 每个 Bot 的例程数 | 50 |
| 每例程保留的运行记录数 | 20 |
| 定时运行之间的间隔 | 至少 5 分钟 |
| 每例程的触发器数 | 8 |
| 一个例程监视的应用或网页数 | 3 |
| 每小时全部例程合计的运行次数 | 300 |
| 每小时单个例程的运行次数 | 200 |
| 邮件触发器上的发件人数 | 50 |
| GitHub 触发器上的用户数 | 50 |
| Slack 反应触发器上的表情符号数 | 8 |

超过任一每小时限额的运行会失败并报错 `Automation run rate limit exceeded`，且不会重试；请自行重新运行，或重新发送 Webhook 调用。如果某个例程反复触及限额，请让 Bot 收窄其触发器。当 Grok Bot 整体繁忙时，定时运行会等待并重试，因此可能稍晚启动。
