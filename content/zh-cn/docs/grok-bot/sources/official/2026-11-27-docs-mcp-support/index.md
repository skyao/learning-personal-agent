---
title: "文档：MCP 支持"
linkTitle: "文档：MCP 支持"
date: 2026-11-27
originalTitle: "MCP support"
sourceUrl: "https://docs.grok.com/grok-bot/mcp"
author: "未署名"
publisher: "SpaceXSI（Grok Bot 文档，docs.grok.com）"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-11-30
dateNote: "文档不标发布日期；日期取页面结构化数据中的最后修改时间（2026-11-27）"
tags: [连接器]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：docs.x.ai 现 301 跳转到 docs.grok.com，今后收录的文档地址改用 docs.grok.com 域名。本页为 docs 侧边栏新增的参考页，直接下载站点提供的 Markdown 版本，去掉了文首的分组标签和文末的相关页面列表。原文全文存于本目录的 original.md，网站上不显示，待翻译。

**内容摘要**：Grok Bot 通过模型上下文协议（Model Context Protocol，MCP）连接外部服务与插件，本页首次系统列出支持的 MCP 传输方式、认证方式、协议原语与交互式 MCP Apps（`ui://`）能力及追踪调试手段。传输方式支持 Streamable HTTP（默认）、HTTP + SSE（旧版回退）与 stdio（本地命令，在 Bot 的云端电脑上运行）；认证支持 OAuth 2.1 + PKCE（含动态客户端注册 DCR）与 Client ID Metadata Document（CIMD），以及静态 Bearer 令牌与自定义 HTTP 头，令牌保留在连接器后端、不落到 Bot 的电脑上。核心原语方面支持工具调用、面向 `ui://` 的资源读取与 Elicitation（确认为应用内审批卡片），Prompts 不向模型暴露、Sampling 不支持、订阅与 MCP 事件计划在 Beta 之后支持。交互式 MCP Apps 可在聊天内以内联 HTML 卡片呈现，支持生命周期与工具数据传递、自动调整尺寸、沙箱与内容安全策略、卡片内发起工具调用、跟进消息与外链，并兼容 OpenAI Apps SDK 的 shim。追踪方面每次工具调用携带 `gen_ai.conversation.id` 与 `gen_ai.tool.call.id`，Enterprise 可导出 MCP 工具调用的 OpenTelemetry 记录，桌面端开发者模式可查看 MCP 调用日志。

**保留理由**：首次系统列出 Grok Bot 支持的 MCP 传输方式、认证方式、核心原语与交互式 MCP Apps 能力，是查对连接器与插件兼容性的官方参考页，此前收录的文档只在「Use the computer and apps」中间接提到自定义连接器。
