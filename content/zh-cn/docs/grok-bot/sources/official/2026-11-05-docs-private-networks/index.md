---
title: "文档：连接私有网络"
linkTitle: "文档：私有网络"
date: 2026-11-05
originalTitle: "Connect to private networks"
sourceUrl: "https://docs.grok.com/grok-bot/private-networks"
altUrls: ["https://docs.x.ai/grok-bot/private-networks", "https://cursor.com/docs/grok-bot/private-networks"]
author: "未署名"
publisher: "SpaceXSI（Grok Bot 文档，docs.grok.com）"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-11-30
updatedAt: 2026-11-30
dateNote: "文档不标日期，取收集日期；2026-11-28 发现原文更新：Enterprise 管理员对本地出口路由的控制由「关闭 Allow Local Egress Routing」改为 Always on / Always off 两种锁定，Always off 时用户组设置仍可为该组成员放行；2026-11-30 发现原文更新：新增「Connect Tailscale」整节，公司 tailnet 一次接通、各成员以自有 Tailscale 身份接入、每人每 tailnet 一个 Grok Bot 设备、custom node attribute grokbot、MagicDNS 全名访问及 Bot computers can reach 开关，明确为推荐的私有网络接入方式；网络策略、常见问题等处配合改写"
tags: [运行环境, 安全]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：2026-11 起 cursor.com 的 Grok Bot 文档地址 308 跳转到 docs.x.ai 的同名页，docs.x.ai 现又 301 跳转到 docs.grok.com；2026-11-30 更新时改按 docs.grok.com 的 Markdown 版本存档，去掉了文首的分组标签和文末的相关页面列表。以下为首次收录时的说明：Grok Bot 的产品文档与帮助页由 Cursor 托管（Cursor 于 2026-08-14 并入 SpaceXSI）。直接下载；去掉了文末的相关页面列表与反馈按钮；折叠式 FAQ 的问题文字原在按钮中，抽取时已保留。原文全文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：Grok Bot 计算机运行在 Cursor 云端，通过共享的静态出口 IP 访问互联网，不提供每客户专用 IP。需要访问私有网络时现以连接公司 tailnet 的 Tailscale 为推荐方式：团队管理员在仪表盘一次接通公司 tailnet，各成员以自有 Tailscale 身份接入，每人每 tailnet 一个 Grok Bot 设备（设备名以 `grokbot-team-` 开头、带 custom node attribute `custom:grokbot`），管理员另须打开 **Bot computers can reach** 开关，Bot 计算机才能以 MagicDNS 全名访问 tailnet 主机；tailnet 须使用支持自定义节点属性的 Tailscale 套餐并放行 Grok Bot 的 Tailscale 应用。另外两种办法是把单个成员的流量经其桌面转出，使目标站点看到该设备的 IP（私有或 VPN 地址的站点仍默认被阻止），Enterprise 管理员可把这项锁为 Always on 或 Always off，Always off 时用户组设置仍可为该组成员放行；或者用 Team Setup Scripts 在每台团队计算机上安装组织自己的网络客户端。后者仅限 Enterprise，脚本以计算机用户身份运行，计算机启动时和大约每天一次刷新时执行，单个脚本超时 30 分钟，凭据应存为 Team Secret 而不是写进脚本；文中以 Tailscale 客户端（经内部出口节点）和 Cloudflare Tunnel 作为两种已验证的配置，Tailscale 客户端做法现仅建议在希望客户端装在每台计算机上时使用。网络策略是单独一层，仍然适用；仅允许列表下 Connect Tailscale 的计算机只能以网页流量访问 tailnet 主机，不能走 SSH、数据库等 TCP 服务。Cursor 不安装、运营或监控这些网络客户端，也没有脚本结果的整体视图。

**保留理由**：说明托管计算机怎样接入企业内网、哪些由 Cursor 负责哪些由客户自己负责，对评估私有部署场景的限制有用。

---

连接私有网络

Grok Bot 计算机运行在 Cursor 的云端，通过[共享的静态出口 IP 地址（shared static egress IP addresses）](https://docs.grok.com/grok-bot/security#static-egress-ips)访问互联网。如果你的 Bot 需要访问的系统位于私有网络，可以用 Tailscale 连接公司 tailnet、经一名成员的桌面路由流量，或者通过**团队设置脚本（Team Setup Scripts）**在每台团队计算机上安装你所在组织的网络客户端。

> **团队设置脚本（Team Setup Scripts）仅限 Enterprise 套餐。**其他套餐中不提供该功能。
> **网络控制（Network Controls）同样仅限 Enterprise 套餐。**该[网络策略（network policy）](https://docs.grok.com/grok-bot/security#network-policy)是单独的一层，仍然适用；私有网络的连通性并不能取代你的目标地址仅允许列表（destination allowlist）。

## 可以做什么

* 一次连接公司 tailnet，这样每位成员的 Bot 都能以该成员自己的 Tailscale 访问权限访问 tailnet，团队计算机上无需安装任何东西。
* 经一名成员的桌面路由其流量，这样目标站点看到的是该设备的 IP 地址。解析为私有地址或 VPN 地址的站点仍会被阻止，除非已为你的组织放行。
* 从一份由管理员管理的清单自动在每台团队计算机上安装你的网络客户端，无需逐台设置。
* 让 Bot 访问私有网络上的服务，而无需把这些服务暴露到互联网，也不必把共享的出口 IP 加到你的允许列表中。
* 把控制权留在自己手里：你的网络、你的访问规则、你的身份提供方。你可以随时从自己的管理控制台撤销一台计算机。

## 选择连接方式

| 方式 | 适用情形 |
| --- | --- |
| 连接 Tailscale（Connect Tailscale） | 团队使用 Tailscale。这是访问 tailnet 的推荐方式，团队计算机上无需安装任何东西 |
| 经桌面路由流量（Route traffic through a desktop） | 一名成员需要让公开站点看到其设备的 IP 地址，例如某个站点只允许办公 IP 访问 |
| 用团队设置脚本安装网络客户端（Install a networking client with Team Setup） | 你的 Enterprise 团队使用其他网络客户端，例如 Cloudflare Tunnel，或者希望在每台托管计算机上都安装客户端 |

### 连接 Tailscale（Connect Tailscale）

一次连接公司 tailnet，每位成员的 Bot 即可通过该成员自己的 Grok Bot 设备访问 tailnet 上的主机。团队计算机上不安装任何东西。每位成员用自己的 Tailscale 账号登录自己的设备，因此设备拥有该成员自己的访问权限，每位成员在每个 tailnet 上有一个 Grok Bot 设备。你的 tailnet 需要支持自定义节点属性（custom node attributes）的 Tailscale 套餐，并且必须允许 Grok Bot 的 Tailscale 应用；缺少其中任何一项，公司登录都会失败。

作为团队管理员：

1. 在[仪表盘](https://grok.com/dashboard/integrations)中打开 **Integrations**，在 **Tailscale** 上选择 **Manage**。
2. 在 **Grok Bot** 下打开 **On** 开关。
3. 在 **Enable Tailscale** 中选择 **Sign in to Tailscale**，在新打开的标签页中完成登录。如果你属于多个 tailnet，在 Tailscale 的界面上选择公司的 tailnet。
4. 勾选 **Members' Grok Bot devices may join this tailnet**，然后选择 **Enable**。
5. 要让 Bot 计算机访问 tailnet，为其打开 **Bot computers can reach**。该开关保持关闭，直到管理员打开它。

团队管理员也可以在 Grok Bot 中的 Tailscale 应用里打开公司 tailnet。每位成员随后从 **Connect apps** 添加 Tailscale，在公司 tailnet 下连接自己的设备，在浏览器中完成登录。Tailscale 会把设备加入其界面右上角选中的 tailnet，因此请在那里选择公司的 tailnet。如果你的 tailnet 使用设备审批，tailnet 管理员会在 Tailscale 管理控制台的 Machines 页面上审批设备。使用设备审批或按用户限制设备数量时，请为每位成员预留一个 Grok Bot 设备。

Tailscale 会在每位成员名下列出其设备，设备名以 `grokbot-team-` 开头；在 Machines 页面上搜索该前缀，或者使用仪表盘卡片上的 **Find devices**。每台设备都带有自定义节点属性 `custom:grokbot`，因此你的 tailnet 策略可以限制 Grok Bot 设备能访问的内容。

成员连接后，其 Bot 在 tailnet 上的 MCP 服务器通过该成员的设备连接。打开 **Bot computers can reach** 后，Bot 计算机上的命令和浏览器可以通过 tailnet 主机的完整 MagicDNS 名称访问它，例如 `nas.tail1234.ts.net`，或者通过 tailnet 的分流 DNS（split-DNS）域名之下的名称访问，包括位于子网路由器之后的那些主机。HTTP、SSH、数据库和其他 TCP 连接都可用，除非你的[网络策略](#work-with-the-network-policy)是仅允许列表模式。请使用完整名称；短名称和 Tailscale IP 地址无法从该计算机访问 tailnet。如果 Bot 说其计算机仍在更新以便访问你的 tailnet，请几分钟后再试。

关闭 **On** 会使每位成员的 Grok Bot 设备退出 tailnet；重新打开后，成员可以再次连接。如果成员是某个 tailnet 的所有者或管理员，也可以从 Tailscale 应用连接个人 tailnet。

### 经成员桌面路由（Route through a member's desktop）

在 Grok Bot 桌面应用中，打开 **Settings → Computer**，在 **Your computer** 下打开 **Route traffic through this computer**。该路由使用当前设备的网络和 IP 地址。关闭该设置，或者 Enterprise 管理员把本地出口路由（local egress routing）设为 **Always off** 时，路由即停止。[群组设置（group setting）](https://docs.grok.com/grok-bot/teams-and-enterprises#group-settings)仍可为该群组的成员放行路由。

该路由不会把你的私有网络开放给 Bot。解析为私有地址或 VPN 地址的站点会被阻止，除非已为你的组织放行，该设置还会显示本会话中被阻止的站点数量。要访问私有服务，请[连接 Tailscale](#connect-tailscale)或[用团队设置脚本安装网络客户端](#install-a-networking-client-with-team-setup)。

每位成员自行控制自己的桌面路由。Enterprise 管理员可以在[Grok Bot 仪表盘页面](https://grok.com/dashboard/grok-bot)上用 **Always on** 或 **Always off** 为整个团队锁定该设置。参见[经桌面路由流量（Route traffic through your desktop）](https://docs.grok.com/grok-bot/settings-and-notifications#route-traffic-through-your-desktop)。

### 用团队设置脚本安装网络客户端（Install a networking client with team setup）

这是一种由你来执行的模式，不是 Cursor 管理的网络模式。Cursor 提供的是钩子：团队设置脚本（Team Setup Scripts）在每台团队计算机上运行你的安装脚本。其余部分由你负责：安装客户端、配置客户端、为计算机认证、维护访问规则、跟进供应商的变化。默认情况下 Cursor 不安装任何东西，不运营也不监控你的网络客户端，仪表盘上也不显示客户端状态。安装和配置供应商软件的权威来源是供应商的文档；本页介绍 Cursor 这一侧的内容。

## 开始之前

* 你是 Enterprise 套餐的团队管理员。**团队设置脚本（Team Setup Scripts）仅限 Enterprise 套餐**，其他套餐中不提供该功能。
* 你的网络客户端运行在基于 Debian 的 Linux 上，可以通过 shell 脚本安装和启动。团队计算机运行 Linux，脚本以计算机用户的身份运行，并可使用 `sudo`。
* 你的网络有供该客户端接入的入口：位于你想访问的 VPC 或内网之内的网关、出口节点或隧道连接器，具体取决于供应商的架构。
* 你已决定计算机如何向你的网络认证。凭据不要写进设置脚本；如果脚本需要凭据，请将其存为[团队密钥（Team Secret）](https://docs.grok.com/grok-bot/teams-and-enterprises#team-secrets)。

## 团队设置脚本如何运行你的脚本

**团队设置脚本（Team Setup Scripts）**位于[仪表盘](https://grok.com/dashboard/grok-bot)上 Grok Bot 页面的 **Bot Computers** 下：由安装脚本组成的清单，在每台团队计算机上运行。每份清单包含一个或多个脚本条目，每个条目有一个 **ID**、一个**设置脚本（Setup Script）**和一个可选的**检查脚本（Check Script）**。要让一份清单只在一组计算机上运行，请改在该群组的 Grok Bot 标签页下添加；参见[群组设置（Group settings）](https://docs.grok.com/grok-bot/teams-and-enterprises#group-settings)。群组清单遵循与下述清单相同的规则。

* 脚本以计算机用户的身份在每台团队计算机上运行；需要特权安装时使用 `sudo`。
* 脚本在计算机启动时运行，并在计算机运行时定期刷新，大约每天一次。
* 如果存在检查脚本且其退出码为 0，则跳过设置脚本；用它来避免每次都重新安装。设置脚本运行后，检查脚本会再次运行，以验证设置成功。
* 条目按顺序一次运行一个。每个脚本有 30 分钟超时。失败的脚本不会阻止计算机启动，会在以后的刷新中重试。
* 脚本把你团队的[团队密钥（Team Secrets）](https://docs.grok.com/grok-bot/teams-and-enterprises#team-secrets)作为环境变量读取，因此脚本需要的凭据永远不会出现在清单中。密钥只在脚本运行时存在，脚本输出在记录之前会经过脱敏处理。一台计算机的设置如果来自多个团队，则不会收到任何密钥。

## 创建清单

1. 前往[仪表盘上的 Grok Bot](https://grok.com/dashboard/grok-bot)，在 **Bot Computers** 下找到 **Team Setup Scripts**。
2. 在 **Manifests** 旁边选择 **+** 创建 **New Manifest**，然后输入 **Manifest ID**，例如 `private-network`。
3. 在脚本条目中设置 **ID**（例如 `install-network-client`），编写**设置脚本（Setup Script）**：按照供应商的 Linux 安装文档安装你的客户端，然后按你的配置启动客户端并将其连接到你的网络。
4. 可选：添加**检查脚本（Check Script）**（例如 `command -v <your-client>`），这样已安装客户端的计算机可以跳过安装。
5. 选择 **Save**。

如果你更喜欢编辑 JSON，可以在编辑器顶部从 **Form** 切换到 **JSON**。清单结构如下：

```json
{
  "manifestId": "private-network",
  "entries": [
    {
      "id": "install-network-client",
      "setup": "#!/usr/bin/env bash\nset -euo pipefail\n# 1) Install your networking client per your provider's Linux install docs\n# 2) Start the client and connect it to your network per your configuration",
      "check": "command -v <your-client>"
    }
  ]
}
```

> 不要把密钥值粘贴进脚本。设置脚本以计算机用户的身份在每台团队计算机上运行，清单是应用于整个计算机群的纯文本。如果脚本需要认证密钥、令牌或其他凭据，请将其存为[团队密钥（Team Secret）](https://docs.grok.com/grok-bot/teams-and-enterprises#team-secrets)，并从环境中读取，例如 `"$MY_AUTH_KEY"`。在供应商支持的情况下，最好让成员在计算机浏览器中交互式认证，这样身份提供方的策略就能适用。

## 设置你的网络客户端

无论使用哪种工具，最后一步都一样：每台计算机向你的网络认证，你在供应商的控制台中确认连接，然后让 Bot 访问一个它之前无法访问的内部主机名来验证。交互式登录在计算机浏览器中进行，成员已经用同样的方式[登录公司工具](https://docs.grok.com/grok-bot/identity-and-access)。先在一两台试点计算机上开始，再向整个团队推广。

### Tailscale

[连接 Tailscale](#connect-tailscale)可以在团队计算机上不安装任何东西的情况下访问 tailnet。只有当你希望 Tailscale 客户端本身运行在每台团队计算机上、由你自己的脚本配置时，才使用本节的做法。

让每台计算机运行 Tailscale，并经由位于你的网络内的[出口节点（exit node）](https://tailscale.com/docs/features/exit-nodes)路由流量。这是该模式已经验证过的配置。Tailscale 还提供[子网路由器（subnet routers）](https://tailscale.com/docs/features/subnet-routers)，用于暴露特定的私有网段；在依赖这种安排之前，请先在试点计算机上验证。

**开始之前：**你运营一个 tailnet，其中有一个位于你想访问的 VPC 或内网之内的出口节点。

**团队设置清单（Team Setup manifest）：**

* **设置脚本（Setup Script）：**按照 [Tailscale 的安装文档](https://tailscale.com/docs/install/linux)为 Linux 安装 Tailscale，然后按你的配置把计算机加入你的 tailnet。
* **检查脚本（Check Script）：**`command -v tailscale`。

**连接并验证：**

1. 为每台计算机认证。Tailscale 会打印一个登录 URL，在计算机浏览器中打开，身份提供方的策略在其中适用。如果你希望计算机加入时无需成员登录，请把可重复使用的、带标签的[认证密钥（auth key）](https://tailscale.com/docs/features/access-control/auth-keys)存为[团队密钥（Team Secret）](https://docs.grok.com/grok-bot/teams-and-enterprises#team-secrets)，并从环境中传入，例如 `tailscale up --auth-key "$TS_AUTHKEY"`。这样每台团队计算机都会使用同一个密钥和标签加入，而不是以成员的身份加入，因此请相应地限定该密钥的 ACL。切勿把密钥粘贴进脚本本身。
2. 确认计算机出现在你的 Tailscale 管理控制台中，并且被允许使用出口节点。
3. 让 Bot 访问一个内部主机名。

**如果行不通：**

* 客户端已安装，但没有人完成认证。使用浏览器登录时，这一步是手动的；使用认证密钥时，请检查团队密钥是否存在、名称是否与脚本读取的一致、密钥是否已过期。检查 Tailscale 管理控制台中的计算机列表。
* 你的团队网络策略是仅允许列表模式，阻止了 Tailscale 的协调服务器或中继。请按 Tailscale 文档放行相应端点。正在运行的计算机大约一分钟内应用该变更。处于休眠状态的计算机在下次唤醒时应用。
* 出口节点未在你的 tailnet 中发布或批准。请在管理控制台中检查路由设置。
* 计算机被重新创建，例如在镜像更新或重置之后，会话没有保留下来。请重新认证。

### Cloudflare Tunnel

同样的团队设置机制也适用于 [Cloudflare Tunnel](https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/)：位于你的网络内的一个 `cloudflared` 连接器通过 Cloudflare 的边缘网络发布私有服务，并受 Cloudflare Access 保护，计算机通过主机名访问这些服务。这种安排不像 Tailscale 那样已经在团队计算机上验证过，因此在推广之前，请先在试点计算机上验证。

**开始之前：**你在私有网络内运行一个 Cloudflare Tunnel 连接器，需要的服务已通过它路由，并且你已选定 Cloudflare Access 策略。基于身份的策略很适合这种模式，因为成员通过浏览器登录。Access 服务令牌是密钥；如果你使用它们，请将其存为[团队密钥（Team Secrets）](https://docs.grok.com/grok-bot/teams-and-enterprises#team-secrets)，而不是写进设置脚本。

**团队设置清单（Team Setup manifest）：**

* **设置脚本（Setup Script）：**按照 [Cloudflare 的下载文档](https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/downloads/)安装 `cloudflared`。只有客户端装在计算机上；连接器留在你的网络内。
* **检查脚本（Check Script）：**`command -v cloudflared`。

**连接并验证：**

1. 私有 HTTP 服务：在你通过隧道路由的主机名上访问它们。Cloudflare Access 执行你的策略；使用基于身份的策略时，成员通过计算机浏览器登录。
2. 私有 TCP 服务，例如数据库或 SSH：在计算机上运行 `cloudflared access tcp` 打开一个本地监听器，并把工具指向它。Cloudflare 的文档介绍了这一流程。Bot 在需要该服务时可以在自己的 shell 中启动监听器。
3. 让 Bot 访问私有主机名或服务。

**如果行不通：**

* 你网络内的连接器已停止。请在 Cloudflare 仪表盘中检查隧道健康状况；这是你这一侧的问题，不是计算机的问题。
* Cloudflare Access 拒绝了请求。请检查 Access 日志，确认成员已完成认证。
* 你的团队网络策略是仅允许列表模式，阻止了隧道主机名或 Cloudflare 的端点。请放行它们。正在运行的计算机大约一分钟内应用该变更。处于休眠状态的计算机在下次唤醒时应用。
* 服务令牌被嵌进了设置脚本。不要这样做；清单是纯文本。请使用基于身份的 Access，或者把令牌存为团队密钥，让脚本从环境中读取。
* Bot 需要时，`cloudflared access tcp` 监听器没有在运行。监听器不会在会话之间持续存在；需要时启动一个。

二者如何选择：Tailscale 让计算机获得网络级访问能力，配合出口节点可以从你的网络出口。Cloudflare Tunnel 通过 Cloudflare 的边缘网络在 Access 保护下发布特定服务：按服务发布，而不是整个网络，其他服务看到的出口地址也不会改变。

其他能在基于 Debian 的 Linux 上安装并运行的客户端遵循同样的团队设置步骤；在推广之前，请先在试点计算机上验证你的客户端。

## 推广到现有计算机

* 新计算机在启动时应用清单。
* 正在运行的计算机在定期刷新时（大约每天一次）获取清单变更。
* 要立即应用清单变更，请重新创建计算机，或让成员从桌面应用中重置计算机。在 Enterprise 套餐中，管理员可以从仪表盘重新创建或终止成员的计算机。持久磁盘会保留下来，下一台计算机在启动时应用当前清单。
* 镜像更新会自动重新创建计算机，脚本会重新应用。登录会话（包括你的网络客户端的登录）在计算机重新创建后可能需要重新建立。

## 与网络策略配合使用

Grok Bot 的[网络策略（network policy）](https://docs.grok.com/grok-bot/security#network-policy)是单独的一层，控制团队计算机可以访问哪些目标地址。如果你的团队使用**仅限团队允许列表（Team allowlist only）**，请按供应商文档添加你的网络客户端需要的目标地址，例如协调服务器、中继和网关。正在运行的计算机大约一分钟内应用策略变更。处于休眠状态的计算机在下次唤醒时应用。无需重新创建计算机。

使用[连接 Tailscale](#connect-tailscale)时，仅允许列表还会限制计算机可以访问哪些 tailnet 主机，因此请添加它需要的 tailnet 主机名。在仅允许列表下，计算机只能通过网页流量访问这些主机，不能使用 SSH、数据库或其他 TCP 服务。

## 限制

* 团队设置脚本是你自己运营的一种模式，不是 Cursor 管理的网络模式。Cursor 不安装、不运营、不监控你的网络客户端，客户端本身的支持来自你的供应商。
* 常规互联网流量仍然通过 Cursor 的共享静态 IP 段出口，除非你把它经由自己的网络路由。不提供每客户专用的出口 IP。
* 目前没有脚本结果的整体视图。向整个团队推广之前，请先验证试点计算机。
* 这不是 Cloud Agents 的设置。Cloud Agents 文档有自己的 [Tailscale](https://docs.grok.com/build/agents-window/cloud-agent/setup#running-tailscale) 和 [Cloudflare Tunnel](https://docs.grok.com/build/agents-window/cloud-agent/setup#running-cloudflare-tunnel) 做法，面向不同的产品界面；Grok Bot 计算机按此处所述进行配置。如果 Grok Bot 把工作委派给 Cloud Agents，那些 agent 在 Cloud Agent 的网络设置下运行，而不是使用你计算机的网络客户端。

## 常见问题

### 可以把认证密钥或凭据放进设置脚本吗？

不能写进脚本正文。清单是纯文本，仪表盘会警告不要把密钥粘贴进去。请把凭据存为 Grok Bot 页面上的[团队密钥（Team Secret）](https://docs.grok.com/grok-bot/teams-and-enterprises#team-secrets)，让脚本把它作为环境变量读取。团队密钥仅限 Enterprise 套餐。在供应商支持的情况下，交互式浏览器登录仍然是最简单的选择，因为身份提供方的策略适用于它。

### 可以使用哪些网络工具？

对于 Tailscale，请使用[连接 Tailscale](#connect-tailscale)，它不在团队计算机上安装任何东西。使用团队设置脚本时，任何团队能通过 shell 脚本在基于 Debian 的 Linux 上安装和运行的客户端都可以用；Tailscale 客户端和 Cloudflare Tunnel 是本页介绍的两个实例。请先在试点计算机上验证你的客户端。

### 现有计算机会获得新清单吗？

会的。正在运行的计算机定期刷新清单，大约每天一次。要立即应用清单变更，请重新创建计算机，或让成员从桌面应用中重置计算机。

### 这会改变我的服务看到的 IP 地址吗？

对于经由你的网络路由的流量，会改变。发往你的私有网络的流量从你的网络内部到达，经由你的出口节点、网关或隧道连接器。使用[连接 Tailscale](#connect-tailscale)时，发往你的 tailnet 的流量来自成员的 Grok Bot 设备。其他流量继续从 Cursor 的共享静态 IP 段出口。

### 我们使用严格的网络仅允许列表。我们的客户端能用吗？

只有放行了它的端点才能用。请把客户端需要的目标地址加入你的团队仅允许列表。正在运行的计算机大约一分钟内应用该变更。处于休眠状态的计算机在下次唤醒时应用。使用[连接 Tailscale](#connect-tailscale)时，仅允许列表必须覆盖计算机需要的 tailnet 主机名；参见[与网络策略配合使用](#work-with-the-network-policy)。

### 这与 Cloud Agents 文档中的 Tailscale 和 Cloudflare Tunnel 部分相同吗？

不同。那些做法针对 Cloud Agent 虚拟机；其中的 Tailscale 需要用户空间网络和代理变量。Grok Bot 计算机使用连接 Tailscale，或者用团队设置脚本配合自己的网关或连接器，如本页所述。

### 哪些套餐包含团队设置脚本？

**团队设置脚本（Team Setup Scripts）仅限 Enterprise 套餐。**团队管理员管理清单。如果你没有在仪表盘的 Grok Bot 页面上看到它，说明你不在 Enterprise 套餐上，或者需要你的客户团队为组织启用 Grok Bot。

### 如果设置脚本在某些计算机上失败了会怎样？

计算机会照常启动。失败的条目会在以后的刷新中重试。让脚本可以重复运行，并使用检查脚本，这样健康的计算机可以跳过安装。

