---
title: "OpenClaw 网关架构"
linkTitle: "OpenClaw 网关架构"
date: 2026-10-24
originalTitle: "Gateway architecture"
sourceUrl: "https://docs.openclaw.ai/concepts/architecture"
altUrls: ["https://github.com/openclaw/openclaw/blob/main/docs/concepts/architecture.md"]
author: "未署名"
publisher: "OpenClaw"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-06
updatedAt: "2026-10-24"
dateNote: "文档页不标日期；取 GitHub 仓库中该文件最后一次提交的日期（2026-10-24）"
tags: [概念与演进, 运行环境, 交互渠道, 设备]
products: []
---

{{< source-info >}}

**收录说明**：用户 2026-12-06 决定为「概念与演进」主题（第三阶段总览篇的前置任务）收录；旧仓库 learning-ai-agent 总览篇的演进与定义部分引用过此文。取自文档站为每页提供的 Markdown 版（页面地址加 `.md`），删去文件头的文档元数据（summary、read_when）。OpenClaw 不在跟踪清单中，作为参照对象收录官方文档，`products` 留空。文档会持续修改，按原文更新规则处理。

**内容摘要**：OpenClaw 文档站的架构页：单个长驻 Gateway 拥有所有消息渠道（WhatsApp、Telegram、Slack、Discord、Signal、iMessage、WebChat），控制面客户端（macOS 应用、CLI、web UI、自动化）通过 WebSocket 连接，默认地址 127.0.0.1:18789。Nodes（macOS、iOS、Android、无头设备）以 role: node 连接并暴露 camera.*、screen.record、location.get 等命令。协议要求首帧必须是 connect，有副作用的方法需要幂等键；新设备 ID 需配对批准，Gateway 签发设备令牌，回环连接可自动批准。Gateway 内含 GatewayScheduler 处理维护与 cron 唤醒；远程访问首选 Tailscale 或 VPN，也可用 SSH 隧道；每个主机只有一个 Gateway。

**保留理由**：常驻个人助手架构的官方说明：单一网关持有渠道、设备节点接入、配对与本地信任，以及内置调度器。
