---
title: "文档：管理成员的计算机与数据"
linkTitle: "文档：管理计算机"
date: 2026-11-05
originalTitle: "Manage Grok Bot computers"
sourceUrl: "https://docs.x.ai/grok-bot/computers"
altUrls: ["https://cursor.com/docs/grok-bot/computers", "https://docs.grok.com/grok-bot/computers"]
author: "未署名"
publisher: "SpaceXSI（Grok Bot 文档，docs.grok.com）"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-10
updatedAt: 2026-12-10
dateNote: "文档不标日期，取收集日期；2026-11-28 发现原文更新：新增 Enterprise 团队管理员可在设置变更后用 Restart all VMs 重建全员计算机；操作限每团队同时一个，他人启动显示 Not Started；新增失败原因 Recreation status unavailable；2026-12-10 发现原文更新：网络策略变更改为运行中计算机须 Restart all VMs 才生效（此前为无需重建即可到达）；仪表盘与审计日志链接迁至 grok.com，Cursor 改称 Grok Build"
tags: [运行环境, 隐私, 安全]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：2026-11 起 cursor.com 的 Grok Bot 文档地址 308 跳转到 docs.x.ai 的同名页，2026-11-28 起改按 docs.x.ai 的 Markdown 版本存档，去掉了文首的分组标签和文末的相关页面列表。以下为首次收录时的说明：Grok Bot 的产品文档与帮助页由 Cursor 托管（Cursor 于 2026-08-14 并入 SpaceXSI）。直接下载；去掉了文末的相关页面列表与反馈按钮；折叠式 FAQ 的问题文字原在按钮中，抽取时已保留。原文全文存于本目录的 original.md，网站上不显示，待翻译。2026-12-10 发现原文更新，已按 docs.grok.com 的 Markdown 版本覆盖原文存档，删去旧译文，待重新翻译。

**内容摘要**：每个团队成员有一台托管计算机，其上的所有 Bot 都在这里工作。**Manage Member Computers and Data** 仅限 Enterprise，组织管理员和 Enterprise 团队管理员可用，可批量重建（Recreate）或终止（Terminate）成员的计算机，删除计算机及数据，或删除成员的全部 Grok Bot 数据。重建和终止都保留成员的持久磁盘，重建时正在执行的 Bot 会在安全点暂停并在新计算机上继续，终止则让运行中的工作停止，下次发消息会在同一磁盘上新建计算机；删除计算机及数据一次最多 1,000 名成员，删除全部数据一次最多 100 名，均不可撤销并写入审计日志。每个团队同时只能有一个操作，包括其他管理员或 API 发起的；团队设置变更后，Grok Bot 页会出现 **Restart VMs to apply changed settings**，可用 **Restart all VMs** 重建全员计算机，网络策略变更对运行中的计算机也须经此才生效。还可设置保留期，在无人给成员的任何 Bot 发消息达 30 至 365 天后自动删除休眠的计算机，默认关闭且删除前不通知。

**保留理由**：写明了计算机重建、终止、删除的差别和数据保留规则，是了解云端计算机生命周期与持久磁盘的直接材料。
