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
translation: 已翻译
collectedAt: 2026-11-30
dateNote: "文档不标发布日期；日期取页面结构化数据中的最后修改时间（2026-11-27）"
tags: [连接器]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：docs.x.ai 现 301 跳转到 docs.grok.com，今后收录的文档地址改用 docs.grok.com 域名。本页为 docs 侧边栏新增的参考页，直接下载站点提供的 Markdown 版本，去掉了文首的分组标签和文末的相关页面列表。原文全文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：Grok Bot 通过模型上下文协议（Model Context Protocol，MCP）连接外部服务与插件，本页首次系统列出支持的 MCP 传输方式、认证方式、协议原语与交互式 MCP Apps（`ui://`）能力及追踪调试手段。传输方式支持 Streamable HTTP（默认）、HTTP + SSE（旧版回退）与 stdio（本地命令，在 Bot 的云端电脑上运行）；认证支持 OAuth 2.1 + PKCE（含动态客户端注册 DCR）与 Client ID Metadata Document（CIMD），以及静态 Bearer 令牌与自定义 HTTP 头，令牌保留在连接器后端、不落到 Bot 的电脑上。核心原语方面支持工具调用、面向 `ui://` 的资源读取与 Elicitation（确认为应用内审批卡片），Prompts 不向模型暴露、Sampling 不支持、订阅与 MCP 事件计划在 Beta 之后支持。交互式 MCP Apps 可在聊天内以内联 HTML 卡片呈现，支持生命周期与工具数据传递、自动调整尺寸、沙箱与内容安全策略、卡片内发起工具调用、跟进消息与外链，并兼容 OpenAI Apps SDK 的 shim。追踪方面每次工具调用携带 `gen_ai.conversation.id` 与 `gen_ai.tool.call.id`，Enterprise 可导出 MCP 工具调用的 OpenTelemetry 记录，桌面端开发者模式可查看 MCP 调用日志。

**保留理由**：首次系统列出 Grok Bot 支持的 MCP 传输方式、认证方式、核心原语与交互式 MCP Apps 能力，是查对连接器与插件兼容性的官方参考页，此前收录的文档只在「Use the computer and apps」中间接提到自定义连接器。

---

MCP 支持

Grok Bot 通过模型上下文协议（Model Context Protocol，MCP）连接外部服务与插件。本页列出 Grok Bot 支持的 MCP 传输方式、认证方式、协议原语、交互式 MCP Apps（`ui://`）以及追踪能力。

## 传输方式

| 传输方式 | 状态 | 说明 |
| --- | --- | --- |
| **Streamable HTTP** | 支持 | 远程与云端托管的 MCP 服务器的默认方式。出站请求来自公布的静态出口 IP（`https://cursor.com/docs/ips.json`）。 |
| **HTTP + SSE（旧版）** | 支持 | 对以旧版 SSE 应答 Streamable HTTP 的远程服务器的回退方式。 |
| **stdio（本地命令）** | 支持 | 运行在 Bot 的云端电脑上，你账号下的每个 Bot 都可用。交互式 MCP App 卡片需要远程 HTTP 服务器。 |

## 认证

| 方式 | 状态 | 说明 |
| --- | --- | --- |
| **OAuth 2.1 + PKCE + 刷新令牌** | 支持 | 同时支持预注册的 OAuth 客户端（`Client ID` / `Client Secret`）与动态客户端注册（Dynamic Client Registration，DCR）。令牌保留在连接器后端，绝不暴露给 Bot 的电脑。 |
| **Client ID Metadata Document（CIMD）** | 支持 | 支持通过 Client ID Metadata Document URL 识别客户端的 OAuth 服务器。 |
| **静态 Bearer 令牌与自定义 HTTP 头** | 支持 | 通过自定义连接器头或插件的 `${VAR}` 变量配置。 |
| **多组织与多账号** | 支持 | 插件的多个实例各自保留独立的凭据槽和 OAuth 客户端。允许接入多个账号的应用，可为每位用户连接一个以上的工作区。 |

## 核心 MCP 原语

| 能力 | 状态 | 说明 |
| --- | --- | --- |
| **工具（`tools/list`、`tools/call`）** | 支持 | 支持 `structuredContent`、`outputSchema`、工具注解（`readOnlyHint` 等）以及 `_meta.ui.visibility`（`["app"]` 会把仅限应用的工具对模型隐藏，同时保持它们可从 MCP App 框架内调用）。 |
| **资源（对 `ui://` 的 `resources/read`）** | 支持（MCP Apps） | 用于加载 `ui://` MCP App 的 HTML 文档（`text/html;profile=mcp-app`，最大 8 MiB）。在 Grok Bot 中，通用的 `resources/list` 浏览不作为模型工具暴露。 |
| **Elicitation（`elicitation/create`）** | 支持 | 支持确认/表单类 elicitation（渲染为应用内审批卡片），以及经 Streamable HTTP 的 URL 模式 elicitation。 |
| **Prompts（`prompts/list`、`prompts/get`）** | 在 Grok Bot 中不暴露 | 请改为把可复用指令打包成插件技能。 |
| **Sampling（`sampling/createMessage`）** | 不支持 | — |
| **订阅与 MCP Events（`resources/subscribe`、webhook）** | 尚不支持 | 计划在 beta 之后支持。 |

## 交互式 MCP Apps（`ui://`）

远程 MCP 服务器可以使用 MCP Apps（`ui://`）协议或 OpenAI Apps SDK 元数据，在聊天内呈现交互式 HTML 卡片。

| 功能 | 状态 | 说明 |
| --- | --- | --- |
| **生命周期与工具数据** | 支持 | `ui/initialize`、`ui/notifications/tool-input` 与 `ui/notifications/tool-result` 把工具参数、结果和 `_meta` 传给沙箱框架。 |
| **自动调整尺寸（`ui/notifications/size-changed`）** | 支持 | 卡片按全宽渲染，并增长到其报告的高度（没有 800 px 上限）。 |
| **沙箱与 CSP（`_meta.ui.csp`、`permissions`、`prefersBorder`）** | 支持 | 在沙箱化 iframe 中运行（`allow-scripts`）。遵循 `connectDomains`、`resourceDomains`、`frameDomains` 和 `baseUriDomains` 中公开的 `https://` 与 `wss://` 来源，以及 `camera`、`microphone`、`geolocation`、`clipboardWrite` 和 `prefersBorder`。 |
| **应用内发起的 `tools/call`** | 支持 | 限定在卡片自己的服务器，以及声明了 `visibility: ["app"]` 的工具。带 `readOnlyHint: true` 的工具可无需点击运行；写入类调用需要用户近期的点击。 |
| **跟进消息（`ui/message`）** | 支持 | 用户点击后预填聊天输入框，但不自动发送。 |
| **外链（`ui/open-link`）** | 支持 | 用户点击后在用户的浏览器中打开 `http://` 或 `https://` 链接。 |
| **显示模式（`ui/request-display-mode`）** | 仅内联 | 始终返回 `{ displayMode: "inline" }`；不支持全屏与画中画模式。 |
| **OpenAI Apps SDK shim（`window.openai`、`openai/outputTemplate`）** | 支持 | 支持 `openai/outputTemplate`（`ui://`），并通过同一套桥接检查映射 `callTool`、`sendFollowUpMessage`、`openExternal` 和 `requestDisplayMode`。不支持全局的 `openai/ui.entrypoints`。 |
| **多张卡片与辅助智能体绘制的卡片** | 支持 | 同一轮中参数不同的多次工具调用各自保留自己的卡片（参数完全相同的合并为最新的那张）。由后台辅助智能体绘制的卡片落在父聊天中。 |

## 追踪、遥测与调试

| 能力 | 状态 | 说明 |
| --- | --- | --- |
| **工具调用的 `_meta` 追踪 ID** | 支持 | 每次工具调用都在 `params._meta` 中携带 `gen_ai.conversation.id`（64 字符的按会话标识）与 `gen_ai.tool.call.id`。 |
| **Action Recording（OpenTelemetry 导出）** | 支持（Enterprise） | 导出 MCP 工具调用的开始时间、时长、`cursor.grok_bot.mcp.server_duration_ms`、状态，以及每轮智能体响应时长。参见 [Action Recording](https://docs.grok.com/grok-bot/teams-and-enterprises#action-recording)。 |
| **开发者模式与 MCP 日志** | 支持 | 在桌面端设置中打开开发者模式（Developer mode），可在 **查看日志（View logs）** 下查看 MCP 调用（含辅助与跟进调用）、技能加载、失败原因以及脱敏后的连接器日志。 |
