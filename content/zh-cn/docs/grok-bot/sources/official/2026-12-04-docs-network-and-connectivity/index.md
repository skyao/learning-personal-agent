---
title: "文档（docs.grok.com）：网络与连接"
linkTitle: "docs：网络与连接"
date: 2026-12-04
originalTitle: "Network and connectivity"
sourceUrl: "https://docs.grok.com/grok-bot/security/network-and-connectivity"
author: "未署名"
publisher: "SpaceXSI（Grok Bot 文档，docs.grok.com）"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-10
dateNote: "文档不标发布日期；日期取站点 sitemap 的 lastmod（2026-12-04）"
tags: [安全, 连接器, 运行环境]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：docs.grok.com 安全文档拆分后新增的子页，站点 sitemap 的 lastmod 为 2026-12-04，早于本轮窗口，属此前轮次漏网，本轮补收。直接下载站点提供的 Markdown 版本，去掉了文首的分组标签与文末的相关页面列表，相对链接补为绝对地址。原文全文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：网络访问模式、Apply to MCP servers、Local Egress Routing 与私有系统访问均为 Enterprise 专有，Teams 固定 Allow All Network Access 且不可改；默认计算机可达任何站点，Enterprise 可选 Allow All Sites Except These、Defaults + Team Allowlist、Team Allowlist Only，允许列表中域名与 IP 段条数不限、URL 路径条目至多 64 条。屏蔽模式只收主机名（不收协议、端口、路径与 IP 地址），含子域，团队与各组名单合计至多 50 个，覆盖 shell、浏览器、WebFetch 与连接器（含经桌面路由时），但只是按主机名尽力匹配、不是安全边界：裸 IP 可绕过，WebSearch 结果不过滤，且有站点被屏蔽期间 WebFetch 只读纯 HTML、不执行 JavaScript。组策略替代团队策略、成员属多组时取最严，锁定开关可覆盖全部组策略；策略变更在休眠计算机唤醒时生效，运行中的计算机须 Restart all VMs 才立即应用，Cloud Agents 遵循其自身的网络设置。连接器由 SpaceXSI 服务器调用、不经计算机网络，默认不受计算机允许列表约束，Enterprise 开启 Apply to MCP servers（默认关、仅允许列表模式出现）后每个连接器访问的主机都须在名单内，文中逐表列出 GitHub、X、Gmail、Google 各服务、Microsoft 365、Stripe Link、Tailscale、QuickBooks、Workday、WhatsApp Business、Zoho 等内置连接器需放行的主机。连接器策略沿用团队既有策略，可按连接器限为全部工具、只读工具或指定工具，成员各自添加、管理员不能代推，屏蔽连接器不屏蔽该服务网站。计算机与连接器经静态 IP 段出网，Enterprise 可经客户团队申请专用出口 IP；经成员桌面路由、Local Egress Routing 三种模式、私有系统接入（Tailscale 或 Cloudflare Tunnel，客户端由客户自运）与数据外流的其他路径及各自开关在文末汇总。

**保留理由**：内置连接器需放行的主机全表、屏蔽模式的 50 个上限与绕过方式、策略变更对运行中计算机的生效时机，都是部署网络控制时可直接对照的材料。

---

网络与连接

网络设置决定一个 Bot 的计算机能访问什么、它的流量从哪里来，以及它如何连接你的私有系统。本页说明每项设置、其默认值，以及谁能更改它。它们如何融入整体安全模型，见[安全总览](https://docs.grok.com/grok-bot/security)。

## 网络访问

> **套餐可用性：**网络访问模式、**Apply to MCP servers**、**Local Egress Routing** 与私有系统访问在 Enterprise 套餐上可用。在 Teams 套餐上，计算机使用 **Allow All Network Access**，这些设置无法更改。

默认情况下，一个 Bot 的计算机可以访问任何站点，因此研究和浏览网络开箱即用。计算机的互联网连接是数据离开它最直接的途径。如果你的团队处理敏感数据，我们建议启用网络允许列表（allowlist）。

### 选择一种模式

在 Enterprise 套餐上，在 Cursor 仪表盘（dashboard）的 Grok Bot 页面上，于 **Network** 下设置策略。

| 模式 | 计算机能访问什么 |
| --- | --- |
| **Allow All Network Access** | 任何目的地（默认） |
| **Allow All Sites Except These** | 除你的屏蔽列表上的主机名之外的所有目的地 |
| **Defaults + Team Allowlist** | 默认目的地加上你的列表 |
| **Team Allowlist Only** | 你的列表，加上计算机工作所需的目的地 |

在允许列表模式下，添加带端口的域名或 IP 段。主机与 CIDR 条目没有上限；URL 路径允许列表条目上限为 64 条。

### 被屏蔽的站点

**Allow All Sites Except These** 让团队计算机能访问除你在 **Blocked Sites** 下列出的主机名之外的每个目的地。一个组可以选择 **Team Policy, Except These Sites**，在团队策略之上再屏蔽其他站点。一个团队或组使用允许列表或被屏蔽站点，二者只用其一。

* **只收主机名：**每行输入一个站点，例如 `example.com`，不带协议（scheme）、端口或路径。不接受 IP 地址。每个条目也会屏蔽其子域。
* **至多 50 个站点：**50 个站点的上限把团队的列表与每个组的列表合计计算。Grok Bot 运行所需的站点保持开放。
* **覆盖范围：**计算机上的 shell 命令与浏览器、WebFetch，以及已连接的应用（MCP 服务器），包括成员经其桌面路由流量时。
* **限制：**匹配是按主机名尽力而为，不是安全边界。裸 IP 地址可以穿过，WebSearch 结果不过滤，并且只要有任何站点被屏蔽，WebFetch 就把页面作为纯 HTML 读取，不运行 JavaScript。

### 为组设置策略

一个目录组（directory group）可以有自己的策略，它为其成员替代团队策略。如果一位成员在多个组中，适用最严格的策略。

要把团队策略应用于所有人，打开锁定开关。锁定覆盖全部组策略。

### 变更何时生效

休眠的计算机在唤醒时拾取网络策略变更。运行中的计算机保持先前的设置，直到它们重启；在 Grok Bot 页面上选择 **Restart all VMs**，立即把变更应用于运行中的计算机。

### Cloud Agents

这一策略与你的 Cloud Agent 网络设置分开。Bot 启动的 Cloud Agents 遵循 Cloud Agent 设置。

## 连接器与允许列表

连接器是 [MCP 服务器](https://docs.grok.com/grok-bot/mcp)。Bot 从 SpaceXSI 服务器调用它们，不经计算机的网络，因此默认情况下计算机的允许列表不覆盖它们。在 Enterprise 套餐上，打开 **Apply to MCP servers**，让连接器受同一份列表约束。它默认关闭，只在允许列表模式下出现。

打开时，一个连接器向其发送请求的每个主机，包括内置连接器的主机，都必须在你的允许列表上。如果一个连接器不匹配，它会被拒绝，成员会看到要申请哪个目的地。

打开它之前，添加这些主机：

| 连接器 | 要允许的主机 |
| --- | --- |
| GitHub | `api.github.com` |
| X | `api.x.com` |
| Origin | `api.origin.cursor.com` |
| Gmail | `gmail.googleapis.com`，另加 `gmailmcp.googleapis.com`（如果以 Google 的托管地址添加） |
| Google Calendar | `www.googleapis.com`，另加 `calendarmcp.googleapis.com`（如果以 Google 的托管地址添加） |
| Google Drive | `www.googleapis.com`、`sheets.googleapis.com`，另加 `drivemcp.googleapis.com`（如果以 Google 的托管地址添加） |
| Google Docs | `docs.googleapis.com`、`docsmcp.googleapis.com` |
| Google Sheets | `sheets.googleapis.com`、`sheetsmcp.googleapis.com` |
| Google Slides | `slides.googleapis.com`、`slidesmcp.googleapis.com` |
| Google Ads | `googleads.googleapis.com` |
| Outlook、Outlook Calendar、OneDrive、Microsoft Teams | `graph.microsoft.com` |
| Stripe Link | `api.link.com` |
| Tailscale | `api.tailscale.com`、`login.tailscale.com` |
| QuickBooks Online | `ah-api.merge.dev`、`quickbooks.api.intuit.com`、`oauth.platform.intuit.com`、`developer.api.intuit.com` |
| Workday | `ah-api.merge.dev`，另加你的 Workday 租户（tenant）的登录与 API 主机 |
| WhatsApp Business | `ah-api.merge.dev`、`graph.facebook.com` |
| Zoho | `ah-api.merge.dev`，另加你的 Zoho 数据中心的主机 |

其他连接器按其服务器地址中的主机检查，该地址显示在 **Plugins & MCPs** 页面上。组继承这一设置，无法关闭它。在计算机上运行的命令服务器（command servers）已经遵循网络策略。

## 连接器策略

你的连接器策略决定成员可以添加哪些连接器。它在任何网络规则之前适用。Grok Bot 使用你的团队的 Cursor 连接器策略，因此没有单独的列表要维护。

### 选择连接器

在 **Plugins & MCPs** 上的你的 Team Marketplace 中选择连接器。Enterprise 团队还可以使用 MCP 允许列表。

对每个连接器，你可以允许：

* 它的全部工具
* 仅只读工具
* 指定工具

被屏蔽的连接器显示为 **Disabled by team admin**。

### 连接器如何到达成员

* 一位成员添加的每个连接器都可供其全部 Bot 使用。
* 你不能代表成员推送连接器。每位成员添加自己的。
* 屏蔽一个连接器不屏蔽该服务的网站。要屏蔽该站点，使用 **Network Controls**（Enterprise）。

## 流量从哪里来

Bot 计算机与连接器从静态 IP 段访问互联网。有些服务会标记数据中心 IP 地址；联系你的客户团队（account team），获取要在你自己的服务上加入允许列表的共享静态 IP 段，或在 Enterprise 套餐上申请专用出口（egress）IP 地址。

当一个站点需要看到成员自己的 IP 地址时，例如一个把公司 IP 加入允许列表的站点，成员可以[经其桌面路由 Bot 的网络流量](https://docs.grok.com/grok-bot/settings-and-notifications#route-traffic-through-your-desktop)。在桌面应用中，他们打开 **Settings > Computer** 并打开 **Route traffic through this computer**。他们关闭它时，路由停止。解析为私有地址或 VPN 地址的站点保持屏蔽，除非你的组织已允许它们。

在 Enterprise 套餐上，在 Grok Bot 页面的 **Bot Computers** 下设置 **Local Egress Routing**。默认情况下，它设为 **Members decide**，因此每位成员选择是否经其桌面路由 Bot 的网络流量。**Always on** 要求路由，成员无法关闭它。**Always off** 停止新连接的路由，即使一位成员的桌面设置仍开着。当团队设为 **Always off** 时，一个组仍可为其成员允许路由。

成员设备经 Zscaler 等企业网关到达 SpaceXSI 的情况，见[配置 TLS 检查代理](https://docs.grok.com/grok-bot/proxies)。

## 访问私有系统

Bot 有时需要不在公共互联网上的系统。Grok Bot 不会自行打开一条进入你的网络的路径。在 Enterprise 套餐上，要访问私有服务，连接你公司的 tailnet，或自带你的联网客户端。完整设置步骤见[连接私有网络](https://docs.grok.com/grok-bot/private-networks)，包括[连接 Tailscale](https://docs.grok.com/grok-bot/private-networks#connect-tailscale)。

### 设置它

1. 用 [**Team Setup Scripts**](https://docs.grok.com/grok-bot/security/bot-computers#team-setup-scripts) 在每台计算机上安装你自己的联网客户端。
2. 如果客户端使用认证密钥（auth key），把它的认证密钥存为 [**Team Secret**](https://docs.grok.com/grok-bot/security/bot-computers#team-secrets)。

你选择并运行客户端；SpaceXSI 不运营或监控它。你的网络策略仍然适用。

### 选择一个客户端

* **Tailscale：**使用你网络内部的一个出口节点（exit node），这是经过测试的设置。每台计算机在它的浏览器中认证，你的身份提供方（identity provider）的策略在那里适用；或用一个存为 [**Team Secret**](https://docs.grok.com/grok-bot/security/bot-computers#team-secrets) 的带标签认证密钥认证。
* **Cloudflare Tunnel：**使用相同的设置步骤。它发布 Cloudflare Access 后面的指定服务。先在一台试点计算机上测试它。

### 将允许列表与联网客户端一起使用

从你的供应商的文档中，添加你的客户端需要的目的地，例如协调服务器（coordination servers）与中继（relays）。其他流量仍从 Grok Bot 的出口 IP 地址离开。

脚本与 Team Secrets 如何工作、如何推出变更，更多内容见 [Bot 计算机](https://docs.grok.com/grok-bot/security/bot-computers)。

## 数据离开的其他途径

**Network Controls** 覆盖计算机的互联网连接。Bot 还可以通过连接器发送数据，在允许[本地执行](https://docs.grok.com/grok-bot/security/approvals-and-auto-review#local-execution)时经成员的笔记本电脑发送数据，以及经一个遵循 Cloud Agent 网络设置的 Cloud Agent 发送数据。关闭你的团队不需要的路径。

| 路径 | 默认 | 设置 |
| --- | --- | --- |
| 连接器 | 你的连接器策略允许的任何连接器 | [连接器策略](#connector-policy)、**Apply to MCP servers**（Enterprise） |
| 从 Bot 自有地址发出的邮件 | 关闭 | **Agent Email** |
| 在团队内部共享的 [Pages](https://docs.grok.com/grok-bot/pages) | 团队中的任何人 | **Page sharing** |
| 发布到团队之外的 Bot 模板 | Enterprise 上为 **Team only** 或 **Off**；Teams 上为 **Public** | **Template sharing**（**Public**、**Team only** 或 **Off**） |
| 成员自己的机器 | 每条命令前询问 | [**Execution on Local Computer**](https://docs.grok.com/grok-bot/security/approvals-and-auto-review#local-execution) |
| 经成员桌面路由的流量 | 每位成员自行选择 | [**Local Egress Routing**](#where-traffic-comes-from)（Enterprise） |
| Bot 启动的 Cloud Agents | 开启 | **Cloud Agents** |
| 模型请求 | 在零数据保留下发送给模型提供方 | [推理钩子](https://docs.grok.com/grok-bot/inference-hooks)（Enterprise） |
