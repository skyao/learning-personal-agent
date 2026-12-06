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
translation: 已翻译
collectedAt: 2026-12-06
dateNote: "页面显示 Nov 25, 2024，与 article:published_time 一致"
tags: [概念与演进, 连接器, 发布]
products: []
---

{{< source-info >}}

**收录说明**：用户 2026-12-06 决定为「概念与演进」主题（第三阶段总览篇的前置任务）收录；旧仓库 learning-ai-agent 总览篇的演进与定义部分引用过此文。直接下载，删去页首发布信息、主题标签与「相关文章」区块。Anthropic 官方公告，放 industry，`products` 留空。

**内容摘要**：Anthropic 开源 Model Context Protocol（MCP），称其为连接 AI 助手与数据所在系统（内容库、业务工具、开发环境）的新标准，用以取代每个数据源各写一套定制集成的做法。架构是开发者通过 MCP 服务器暴露数据，或构建连接这些服务器的 AI 应用（MCP 客户端）。首次发布包含三部分：规范与 SDK、Claude Desktop 应用的本地 MCP 服务器支持、MCP 服务器开源仓库（含 Google Drive、Slack、GitHub、Git、Postgres、Puppeteer 的预置服务器）。Block、Apollo 为早期采用者，Zed、Replit、Codeium、Sourcegraph 在跟进；所有 Claude.ai 套餐都可把 MCP 服务器接入 Claude Desktop，远程生产部署的工具包「即将提供」。MCP 由 David Soria Parra 和 Justin Spahr-Summers 在 Anthropic 创建。

**保留理由**：MCP 的官方首次发布文，说明其定位、客户端与服务器架构及发布时的范围（仅本地服务器）。是连接器与工具接入标准化的出处。

---

今天，我们开源了[模型上下文协议](https://modelcontextprotocol.io)（Model Context Protocol，MCP），这是一项连接 AI 助手与数据所在系统（包括内容仓库、业务工具和开发环境）的新标准。其目标是帮助前沿模型给出更好、更相关的回答。

随着 AI 助手逐渐被主流采用，业界在模型能力上投入巨大，在推理和质量上取得了快速进展。然而，即使是最先进的模型也受限于与数据的隔绝——被困在信息孤岛和遗留系统之后。每新增一个数据源都需要各自定制实现，这使得真正互联的系统难以扩展。

MCP 应对的正是这一挑战。它提供了一项通用、开放的标准，用于连接 AI 系统与数据源，以单一协议取代碎片化的集成。其结果是，为 AI 系统提供所需数据访问的方式变得更简单、更可靠。

### 模型上下文协议

模型上下文协议（Model Context Protocol，MCP）是一项开放标准，让开发者能够在数据源与 AI 驱动的工具之间建立安全、双向的连接。其架构很直接：开发者既可以通过 MCP 服务器暴露自己的数据，也可以构建连接这些服务器的 AI 应用（MCP 客户端）。

今天，我们为开发者推出模型上下文协议的三个主要组成部分：

- 模型上下文协议的[规范与 SDK](https://github.com/modelcontextprotocol)
- [Claude Desktop 应用](https://claude.ai/download)中的本地 MCP 服务器支持
- MCP 服务器的[开源仓库](https://github.com/modelcontextprotocol/servers)

Claude 3.5 Sonnet 擅长快速构建 MCP 服务器实现，让组织和个人能够轻松地把自己最重要的数据集与一系列 AI 驱动的工具连接起来。为帮助开发者开始探索，我们分享了面向 Google Drive、Slack、GitHub、Git、Postgres 和 Puppeteer 等流行企业系统的预置 MCP 服务器。

Block 和 Apollo 等早期采用者已将 MCP 集成到自己的系统中，而 Zed、Replit、Codeium 和 Sourcegraph 等开发工具公司正在利用 MCP 增强其平台——使 AI 智能体能够更好地检索相关信息，进一步理解编码任务周围的上下文，并以更少的尝试产出更细致、更实用的代码。

「在 Block，开源不仅仅是一种开发模式——它是我们的根基，也是创造技术、推动有意义的变革并将其作为公共产品服务所有人的承诺，」Block 首席技术官 Dhanji R. Prasanna 说，「模型上下文协议这类开放技术是连接 AI 与现实应用的桥梁，确保创新是可及的、透明的，并根植于协作。我们很高兴能合作开发这一协议，并用它构建智能体系统，把机械性的负担拿掉，让人们专注于创造。」

开发者现在可以针对标准协议进行构建，而不必为每个数据源维护单独的连接器。随着生态系统走向成熟，AI 系统在不同工具和数据集之间移动时将保持上下文，以更可持续的架构取代如今碎片化的集成。

### 入门

开发者今天就可以开始构建和测试 MCP 连接器。所有 [Claude.ai](http://claude.ai/) 套餐都支持将 MCP 服务器连接到 Claude Desktop 应用。

Claude for Work 客户可以开始在本地测试 MCP 服务器，把 Claude 连接到内部系统和数据集。我们很快将提供开发者工具包，用于部署可服务整个 Claude for Work 组织的远程生产 MCP 服务器。

开始构建：

- 通过 [Claude Desktop 应用](https://claude.ai/download)安装预置 MCP 服务器
- 按照我们的[快速上手指南](https://modelcontextprotocol.io/quickstart)构建你的第一个 MCP 服务器
- 为我们的连接器与实现的[开源仓库](https://github.com/modelcontextprotocol)做贡献

### 开放社区

MCP 由 David Soria Parra 和 Justin Spahr-Summers 在 Anthropic 创建。我们致力于把 MCP 建设为一个协作性的开源项目与生态系统，也期待听到你的反馈。无论你是 AI 工具开发者、希望利用现有数据的企业，还是探索前沿的早期采用者，我们都邀请你一起构建上下文感知 AI（context-aware AI）的未来。
