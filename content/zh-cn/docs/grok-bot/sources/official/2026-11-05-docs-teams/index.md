---
title: "文档：面向 Teams 和 Enterprise 的 Grok Bot"
linkTitle: "文档：Teams 与 Enterprise"
date: 2026-11-05
originalTitle: "Grok Bot for teams and enterprises"
sourceUrl: "https://docs.grok.com/grok-bot/teams-and-enterprises"
altUrls: ["https://cursor.com/docs/grok-bot/teams", "https://docs.x.ai/grok-bot/teams-and-enterprises"]
author: "未署名"
publisher: "SpaceXSI（Grok Bot 文档，docs.grok.com）"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-10
updatedAt: 2026-12-10
dateNote: "文档不标日期，取收集日期；2026-11-10 发现原文更新，按新版覆盖原文存档：新增管理员的「Bot sharing」设置（Everyone / Admins only）、Slack 中未关联账号的成员使用共享 Bot 及其用量归属等内容；2026-11-28 发现原文更新：Shared Bots 改称 Team Bots，新增 Microsoft Teams 开关；本地出口路由分 Always on / Members decide / Always off 三种；网络控制新增 Allow All Sites Except These（至多 50 站点）；2026-12-01 发现原文更新：Action Recording 增加浏览器下载记录（保留 URL、状态与字节数，不含保存的文件名与路径）；管理控制开头改为按 Admin controls 一节逐项说明；多处标题改句首大写，Cursor dashboard 改称 dashboard，Plans and billing 改为指向 FAQ 的 How much does Grok Bot cost?；2026-12-10 发现原文更新：全文 Cursor 改称 Grok Build；security-faq 链接删除，安全评审常见问题改指安全总览页的 FAQ；网络、审批、日志等链接改指 security 子页，Pages 链接改指独立 Pages 页"
tags: [安全, 开放与价格, 运行环境, 商业与规模]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：2026-11 起 cursor.com 的 Grok Bot 文档地址 308 跳转到 docs.x.ai 的同名页，2026-11-28 起改按 docs.x.ai 的 Markdown 版本存档，2026-11-30 起 docs.x.ai 301 跳转到 docs.grok.com，改按 docs.grok.com 的 Markdown 版本存档，去掉了文首的分组标签和文末的相关页面列表。以下为首次收录时的说明：Grok Bot 的产品文档与帮助页由 Cursor 托管（Cursor 于 2026-08-14 并入 SpaceXSI）。直接下载；去掉了文末的相关页面列表与反馈按钮；折叠式 FAQ 的问题文字原在按钮中，抽取时已保留。原文全文存于本目录的 original.md，网站上不显示，待翻译。2026-12-01 发现原文更新：Action Recording 增加浏览器下载记录；管理控制开头改为按 Admin controls 一节逐项说明。2026-12-10 发现原文更新，已按 docs.grok.com 的 Markdown 版本覆盖原文存档，删去旧译文，待重新翻译。

**内容摘要**：这是管理员部署指南，安全评审常见问题已并入安全总览页的 FAQ。Teams 套餐默认开启且无法关闭，Enterprise 由管理员开启，并可用「Manage Group Access」限定用户组；Privacy Mode (Legacy) 会完全阻止 Grok Bot。架构上，Grok Bot 是在每用户一个 Firecracker microVM 中运行的计算机使用智能体，桌面和移动端只是聊天、审核与审批的瘦客户端。管理控制涵盖云端智能体委派、模板公开分享、Bot sharing（Everyone 或 Admins only）、Team Bot 的 Microsoft Teams 接入、Agent Email、连接器策略、本地执行上限，以及 Enterprise 专有的网络控制（四种模式，含最多 50 个站点的屏蔽名单）、本地出口路由（Always on、Members decide、Always off）、Team Setup Scripts、Team Secrets、强制 Auto-review、Action Recording（含浏览器下载记录：保留 URL、状态与字节数，不含保存的文件名与路径）、审计日志、OpenTelemetry 导出、数据保留（Bot 60 至 365 天、计算机与消息 30 至 365 天）和成员计算机管理。用户组设置只放宽、不收紧（网络策略除外）；文末给出推荐的安全基线配置，并说明目前没有单独的 Grok Bot 支出上限。

**保留理由**：汇总了团队与企业版各控制项的归属与默认值，并给出推荐配置，是对照看 Teams 与 Enterprise 能力差异的主要资料。
