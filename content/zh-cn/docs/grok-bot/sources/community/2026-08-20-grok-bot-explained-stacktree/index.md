---
title: "Grok Bot 详解：它是什么、多少钱、能触及什么"
linkTitle: "Grok Bot 详解"
date: 2026-08-20
originalTitle: "Grok Bot explained: what it is, what it costs, and what it can reach"
sourceUrl: "https://stacktr.ee/blog/what-is-grok-bot"
author: "Steve Smith"
publisher: "Stacktree"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-05
updatedAt: 2026-10-02
dateNote: "发布日期取页面元数据 datePublished；10 月 2 日的 MCP 连接器测试属更新内容"
tags: [运行环境, 连接器, 实测评测]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：Stacktree 创始人 Steve Smith 的博客文章，2026-08-20 发布、10-02 更新；直接下载后用 extract.py 抽取全文存档，删去了页首与页尾的 Stacktree 注册推广区块、相关指南列表与 API 代码推广段。作者为 Stacktree 创始人，文中含自家产品推广；插件市场一节讲的是 Grok Build 而非 Grok Bot。原文全文存于本目录的 original.md，网站上不显示，待翻译。

**内容摘要**：文章介绍 Grok Bot 以浏览器驱动方式使用应用的机制，并记录了两次一手测试。2026 年 8 月 20 日，作者让一个 Grok Bot 在无插件、无 API 密钥、无集成的情况下发布页面，Bot 阅读文档后通过匿名发布路径完成，服务器记录确认收到 6.6 KB 文件、24 小时过期，成品页面仍可访问。10 月 2 日，作者又通过自定义 MCP 连接器接入 Stacktree 服务器，经一次 OAuth 登录与写有 "29 tools, Added" 的审批卡完成发布，桌面应用在本机 8787 端口接住登录回调。文章指出，浏览器驱动意味着服务无需集成即可被 Bot 使用，代价是速度与稳定性，并介绍了 Grok Build 插件市场的提交流程。

**保留理由**：两次可核实的一手测试，含服务器记录与仍可访问的成品页面，以及自定义 MCP 连接器审批流程的实测细节，已收文档与公告中没有；窗口外补收，此前轮次未发现。
