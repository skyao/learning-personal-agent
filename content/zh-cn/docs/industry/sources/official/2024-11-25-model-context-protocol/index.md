---
title: "介绍模型上下文协议"
linkTitle: "MCP 发布"
date: 2024-11-25
originalTitle: "Introducing the Model Context Protocol"
sourceUrl: "https://www.anthropic.com/news/model-context-protocol"
author: "未署名"
publisher: "Anthropic"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-06
dateNote: "页面显示 Nov 25, 2024，与 article:published_time 一致"
tags: [概念与演进, 连接器, 发布]
products: []
---

{{< source-info >}}

**收录说明**：用户 2026-12-06 决定为「概念与演进」主题（第三阶段总览篇的前置任务）收录；旧仓库 learning-ai-agent 总览篇的演进与定义部分引用过此文。直接下载，删去页首发布信息、主题标签与「相关文章」区块。Anthropic 官方公告，放 industry，`products` 留空。

**内容摘要**：Anthropic 开源 Model Context Protocol（MCP），称其为连接 AI 助手与数据所在系统（内容库、业务工具、开发环境）的新标准，用以取代每个数据源各写一套定制集成的做法。架构是开发者通过 MCP 服务器暴露数据，或构建连接这些服务器的 AI 应用（MCP 客户端）。首次发布包含三部分：规范与 SDK、Claude Desktop 应用的本地 MCP 服务器支持、MCP 服务器开源仓库（含 Google Drive、Slack、GitHub、Git、Postgres、Puppeteer 的预置服务器）。Block、Apollo 为早期采用者，Zed、Replit、Codeium、Sourcegraph 在跟进；所有 Claude.ai 套餐都可把 MCP 服务器接入 Claude Desktop，远程生产部署的工具包「即将提供」。MCP 由 David Soria Parra 和 Justin Spahr-Summers 在 Anthropic 创建。

**保留理由**：MCP 的官方首次发布文，说明其定位、客户端与服务器架构及发布时的范围（仅本地服务器）。是连接器与工具接入标准化的出处。
