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
translation: 待翻译
collectedAt: 2026-12-01
dateNote: "文档不标发布日期；日期取页面结构化数据中的最后修改时间（2026-12-01）"
tags: [持续执行, 连接器]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：docs.grok.com 侧边栏新增的参考页，本轮首次发现；此前触发器的种类、收窄条件、webhook 与限额数字写在「技能与例程」页内，本轮该页改版后移至此处。直接下载站点提供的 Markdown 版本，去掉了文首的分组标签。原文全文存于本目录的 original.md，网站上不显示，待翻译。

**内容摘要**：触发器决定例程何时运行：按设定时间，或在所用应用中发生某件事时；用户不从列表里挑触发器，而是告诉 Bot 什么应启动例程，由 Bot 选定触发器，在例程的 When to run 里以文字显示。触发器一览表列出 Schedule、Slack、GitHub、Teams、Linear、Sentry、PagerDuty、Bot 邮箱、Gmail、Webhook 与 Watch an app 各自的启动条件与收窄维度；Slack、GitHub、Teams、Linear、Sentry、PagerDuty 触发器用 Cursor 账号上连接的应用，与 Bot 读写所用的应用是分开的，Slack 触发器听不到私信。Bot 邮箱触发器可按发件人、主题、回复、认证与附件过滤，默认跳过未通过标准邮件认证的发件人；Gmail 触发器与 Watch an app 必须作为例程的唯一触发器，Watch an app 每 10 分钟检查一次、网页不早于每 15 分钟、最多看 5 个网页。文末 Limits 表给出限额：每个 Bot 50 个例程、每例程保留 20 条运行记录、定时至少间隔 5 分钟、每例程最多 8 个触发器、每小时全部例程合计最多 300 次、单个例程最多 200 次，超限运行失败且不自动重试。

**保留理由**：首次系统列出 Grok Bot 全部例程触发器的种类、启动条件与收窄维度，以及例程的完整限额表，是查对持续执行机制的官方参考页，此前收录的「技能与例程」页只讲了其中一部分。
