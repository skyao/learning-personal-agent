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
translation: 已翻译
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

---

## 概览

- 单个长驻**网关（Gateway）**拥有所有消息渠道（WhatsApp 通过 Baileys、Telegram 通过 grammY、Slack、Discord、Signal、iMessage、WebChat）。
- 控制面客户端（macOS 应用、CLI、Web 界面、自动化）通过 **WebSocket** 连接到网关，连接地址为配置的绑定主机（默认为 `127.0.0.1:18789`）。
- **节点（Nodes）**（macOS/iOS/Android/无头设备）同样通过 **WebSocket** 连接，但需声明 `role: node` 并附带明确的能力/命令。
- 每个主机一个网关。它是唯一会打开 WhatsApp 会话的地方。
- **托管小部件界面**由网关 HTTP 服务器提供，路径如下：
  - `/__openclaw__/canvas/`（托管小部件文档）

  它使用与网关相同的端口（默认为 `18789`）。

## 组件与流程

### 网关（Gateway，守护进程）

- 维护与各服务提供方的连接。
- 提供类型化的 WS API（请求、响应、服务器推送事件）。
- 按 JSON Schema 校验入站帧。
- 发出 `agent`、`chat`、`presence`、`health`、`heartbeat`、`cron` 等事件。

### 客户端（macOS 应用 / CLI / Web 管理端）

- 每个客户端一个 WS 连接。
- 发送请求（`health`、`status`、`send`、`agent`、`system-presence`）。
- 订阅事件（`tick`、`agent`、`presence`、`shutdown`）。

### 节点（Nodes，macOS / iOS / Android / 无头设备）

- 以 `role: node` 连接到**同一个 WS 服务器**。
- 在 `connect` 中提供设备身份。配对是**基于设备**的（角色为 `node`），审批记录保存在设备配对存储中。
- 提供 `camera.*`、`screen.record`、`location.get` 等命令。macOS 应用还在 `canvas.*` 下提供小部件面板命令。

协议详情：[网关协议](/gateway/protocol)

### WebChat

- 静态界面，使用网关 WS API 获取聊天记录并发送消息。
- 在远程部署中，通过与其他客户端相同的 SSH/Tailscale 隧道连接。

## 连接生命周期（单个客户端）

```mermaid
sequenceDiagram
    participant Client
    participant Gateway

    Client->>Gateway: req:connect
    Gateway-->>Client: res (ok)
    Note right of Gateway: or res error + close
    Note left of Client: payload=hello-ok<br>snapshot: presence + health

    Gateway-->>Client: event:presence
    Gateway-->>Client: event:tick

    Client->>Gateway: req:agent
    Gateway-->>Client: res:agent<br>ack {runId, status:"accepted"}
    Gateway-->>Client: event:agent<br>(streaming)
    Gateway-->>Client: res:agent<br>final {runId, status, summary}
```

## 线上传输协议（摘要）

- 传输：WebSocket，以 JSON 作为载荷的文本帧。
- 首帧**必须**是 `connect`。
- 握手之后：
  - 请求：`{type:"req", id, method, params}` → `{type:"res", id, ok, payload|error}`
  - 事件：`{type:"event", event, payload, seq?, stateVersion?}`
- `hello-ok.features.methods` / `events` 是发现元数据，不是每个可调用辅助路由自动生成的全量转储。
- 共享密钥认证接受配置的密钥，放在 `connect.params.auth.token` 或 `connect.params.auth.password` 中均可。`gateway.auth.mode` 选择的是配置值（`gateway.auth.token` 或 `gateway.auth.password`），而不是线上传输所要求的字段。
- 携带身份信息的模式，例如 Tailscale Serve（`gateway.auth.allowTailscale: true`）或非回环的 `gateway.auth.mode: "trusted-proxy"`，会从请求头而非 `connect.params.auth.*` 中完成认证。
- 私有入口的 `gateway.auth.mode: "none"` 会完全禁用共享密钥认证。不要在公开或不受信任的入口上使用该模式。
- 有副作用的方法（`send`、`agent`）需要幂等键（idempotency keys）才能安全重试。服务器会保留一个短期去重缓存。
- 节点必须在 `connect` 中包含 `role: "node"` 以及能力/命令/权限。

## 配对与本地信任

- 所有 WS 客户端（操作者 + 节点）在 `connect` 时都要包含**设备身份**。
- 新的设备 ID 需要配对批准。网关会为后续连接签发一个**设备令牌**。
- 直接的本地回环连接可以自动批准，以保持同一主机的使用体验顺畅。
- OpenClaw 还有一条狭窄的后端/容器本地自连接路径，用于受信任的共享密钥辅助流程。
- Tailnet 与局域网连接，包括同一主机的 Tailnet 绑定，仍然需要明确的配对批准。
- 所有连接都必须对 `connect.challenge` 随机数进行签名。签名载荷 `v3` 还会绑定 `platform` 与 `deviceFamily`。网关在重连时会固定已配对的元数据，元数据发生变化时需要重新配对修复。
- **非本地**连接仍然需要明确批准。
- 网关认证（`gateway.auth.*`）仍然适用于**所有**连接，无论本地还是远程。

详情：[网关协议](/gateway/protocol)、[配对](/channels/pairing)、[安全](/gateway/security)。

## 协议类型与代码生成

- TypeBox 模式（schema）定义协议。
- JSON Schema 由这些模式生成。
- Swift 模型由 JSON Schema 生成。

## 远程访问

- 首选：Tailscale 或 VPN。
- 备选：SSH 隧道

  ```bash
  ssh -N -L 18789:127.0.0.1:18789 user@gateway-host
  ```

- 隧道上同样适用相同的握手与认证令牌。
- 远程部署中可以为 WS 启用 TLS 与可选的证书固定（pinning）。

## 运维快照

- 启动：`openclaw gateway`（前台运行，日志输出到 stdout）。
- 健康检查：通过 WS 的 `health`（也包含在 `hello-ok` 中）。
- 守护：使用 launchd/systemd 实现自动重启。

### 定时工作与关闭

网关内核拥有一个 `GatewayScheduler`，用于已注册的维护任务与 cron 唤醒。各所有者接收该实例并注册任务；一个主机定时器驱动下一次唤醒。对于持久化工作，存储会保留截止时间，由其所有者在启动时重建调度，而不是再持久化一份调度器状态。

睡眠之后，一次延迟唤醒会把每个到期、可运行的注册任务各派发一次。周期性注册任务会等回调及其追踪的工作完成之后，再开始下一个间隔；错过的节拍会被合并。墙钟时间能捕捉到睡眠（译注：原文为 "Wall time catches sleep"，意为墙钟时间会计入睡眠期间的流逝），而流逝时间则让相对延迟与节奏在时钟回拨校正后继续推进。重新调度默认会替换正在等待的任务；`mode: "earliest"` 会为同一任务 ID 保留更早的墙钟与流逝时间截止时间，这样一次过期的读取就无法推迟一个已经承诺过的唤醒。

`beginClose()` 会关闭调度准入、取消待处理的唤醒并发出关闭信号。`stop()` 会等待已在运行的回调及由其异步作用域追踪的工作完成；网关生命周期拥有外部的关闭预算与资源清理。请求截止时间、流本地定时器与子进程清理仍归各自的操作所有者。SQLite WAL 检查点定时器仍归存储所有者。

插件通过其服务或频道账号生命周期获得带版本的 `PluginServiceSchedulerV1` 能力。其 `beginClose()` 会取消待处理的工作并关闭准入；`stop()` 会在宿主释放生命周期之前，等待正在运行的回调与子作用域完成。插件仍然拥有领域清理的顺序，包括套接字关闭与持久化刷盘。参见[服务调度](/plugins/sdk-runtime/gateway-and-nodes#service-scheduling)。

## 不变量

- 每个主机上恰好一个网关控制一个 Baileys 会话。
- 握手是强制的。任何非 JSON 或非 connect 的首帧都会导致硬关闭。
- 事件不会重放。客户端在出现缺口时必须刷新。

## 相关内容

- [Agent 循环](/concepts/agent-loop)——详细的 Agent 执行周期
- [网关协议](/gateway/protocol)——WebSocket 协议约定
- [队列](/concepts/queue)——命令队列与并发
- [安全](/gateway/security)——信任模型与加固
- [网络](/network)——OpenClaw 如何在本地主机、局域网与 Tailnet 之间连接、配对并保护设备的中心页
