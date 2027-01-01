---
title: "文档（docs.grok.com）：Apps"
linkTitle: "docs：Apps"
date: 2026-12-31
originalTitle: "Apps"
sourceUrl: "https://docs.grok.com/grok-bot/apps"
author: "未署名"
publisher: "SpaceXSI（Grok Bot 文档，docs.grok.com）"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-31
tags: [功能更新, 运行环境, 安全]
products: [grok-bot]
dateNote: "文档不标发布日期；date 取 sitemap.xml 中该页的 lastmod（2026-12-31），为本轮新发现的页面"
---

{{< source-info >}}

**收录说明**：直接下载站点提供的 Markdown 版本，去掉了文首的分组标签。待翻译。

**内容摘要**：Grok Bot 可构建并托管可运行的 web 应用（如 dashboard、portal），实际由 Grok Build 的 Cloud Agent 构建，托管、数据库、auth 与 secrets 由 Grok Build 处理，可从新 Origin 仓库或既有 GitHub 仓库部署。分享分邀请、团队、公开三档，公开分享 Teams 默认开、Enterprise 默认关；私有与团队应用在登录墙后，可用 Grok Build API key（x-cursor-app-token 头）供 Bot、脚本与 CI 访问。发布前有四项常开检查（拦截文件内 secrets、凭证文件、.env、source map）外加 AI 安全审查，管理员可关 Apps、禁公开应用、设 60 至 365 天保留期（Enterprise）。可用范围为所有带 Cloud Agents 权限的付费套餐。

**保留理由**：库中尚无此页，是 Bot 从「做页面」扩展到「委托建并托管应用」的官方机制说明。
