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
collectedAt: 2026-12-10
updatedAt: 2026-12-10
dateNote: "文档不标日期，取收集日期；2026-11-28 发现原文更新：Enterprise 管理员对本地出口路由的控制由「关闭 Allow Local Egress Routing」改为 Always on / Always off 两种锁定，Always off 时用户组设置仍可为该组成员放行；2026-11-30 发现原文更新：新增「Connect Tailscale」整节，公司 tailnet 一次接通、各成员以自有 Tailscale 身份接入、每人每 tailnet 一个 Grok Bot 设备、custom node attribute grokbot、MagicDNS 全名访问及 Bot computers can reach 开关，明确为推荐的私有网络接入方式；网络策略、常见问题等处配合改写；2026-12-10 发现原文更新：Team Setup Scripts 身份改写，Allow Sudo 开时以非 root 用户加免密 sudo 运行、关时直接以 root 运行（Bot 无 sudo），脚本可执行特权命令；专用出口 IP 改为 Enterprise 可经 SpaceXSI 客户团队开通（此前为不提供）；Cursor 改称 Grok Build，链接改指 security 子页"
tags: [运行环境, 安全]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：2026-11 起 cursor.com 的 Grok Bot 文档地址 308 跳转到 docs.x.ai 的同名页，docs.x.ai 现又 301 跳转到 docs.grok.com；2026-11-30 更新时改按 docs.grok.com 的 Markdown 版本存档，去掉了文首的分组标签和文末的相关页面列表。以下为首次收录时的说明：Grok Bot 的产品文档与帮助页由 Cursor 托管（Cursor 于 2026-08-14 并入 SpaceXSI）。直接下载；去掉了文末的相关页面列表与反馈按钮；折叠式 FAQ 的问题文字原在按钮中，抽取时已保留。原文全文存于本目录的 original.md，网站上不显示，已翻译。2026-12-10 发现原文更新，已按 docs.grok.com 的 Markdown 版本覆盖原文存档，删去旧译文，已重新翻译。

**内容摘要**：Grok Bot 计算机运行在云端，通过共享的静态出口 IP 访问互联网，Enterprise 可经 SpaceXSI 客户团队开通专用出口 IP。需要访问私有网络时现以连接公司 tailnet 的 Tailscale 为推荐方式：团队管理员在仪表盘一次接通公司 tailnet，各成员以自有 Tailscale 身份接入，每人每 tailnet 一个 Grok Bot 设备（设备名以 `grokbot-team-` 开头、带 custom node attribute `custom:grokbot`），管理员另须打开 **Bot computers can reach** 开关，Bot 计算机才能以 MagicDNS 全名访问 tailnet 主机；tailnet 须使用支持自定义节点属性的 Tailscale 套餐并放行 Grok Bot 的 Tailscale 应用。另外两种办法是把单个成员的流量经其桌面转出，使目标站点看到该设备的 IP（私有或 VPN 地址的站点仍默认被阻止），Enterprise 管理员可把这项锁为 Always on 或 Always off，Always off 时用户组设置仍可为该组成员放行；或者用 Team Setup Scripts 在每台团队计算机上安装组织自己的网络客户端。后者仅限 Enterprise，脚本在 Allow Sudo 开启时以非 root 计算机用户加免密 sudo 运行、关闭时直接以 root 运行（Bot 无 sudo），计算机启动时和大约每天一次刷新时执行，单个脚本超时 30 分钟，凭据应存为 Team Secret 而不是写进脚本；文中以 Tailscale 客户端（经内部出口节点）和 Cloudflare Tunnel 作为两种已验证的配置，Tailscale 客户端做法现仅建议在希望客户端装在每台计算机上时使用。网络策略是单独一层，仍然适用；仅允许列表下 Connect Tailscale 的计算机只能以网页流量访问 tailnet 主机，不能走 SSH、数据库等 TCP 服务。Grok Build 不安装、运营或监控这些网络客户端，也没有脚本结果的整体视图。

**保留理由**：说明托管计算机怎样接入企业内网、哪些由 Grok Build 负责哪些由客户自己负责，对评估私有部署场景的限制有用。

---

连接私有网络

Grok Bot 计算机在云端运行，并通过[共享的静态出口 IP 地址](https://docs.grok.com/grok-bot/security/network-and-connectivity#where-traffic-comes-from)访问互联网。如果你的 Bots 需要的系统位于私有网络上，请用 Tailscale 连接你公司的 tailnet（Tailscale 网络）、通过成员的桌面路由流量，或通过 **Team Setup Scripts**（团队设置脚本）在每台团队计算机上安装你组织的网络客户端。

> **Team Setup Scripts 仅限 Enterprise。** 它不会出现在其他套餐上。
> **Network Controls（网络控制）也仅限 Enterprise。** 该[网络策略](https://docs.grok.com/grok-bot/security/network-and-connectivity#network-access)是单独一层，仍然适用；私有网络可达性不能取代你的目标允许列表（allowlist）。

## 你可以做什么

* 一次连接你公司的 tailnet，使每位成员的 Bots 以该成员自己的 Tailscale 访问权限到达它，且团队计算机上不安装任何东西。
* 通过成员的桌面路由一位成员的流量，使目标看到该设备的 IP 地址。解析为私有或 VPN 地址的站点仍被阻止，除非它们已为你的组织获准。
* 从一份由管理员管理的清单（manifest）自动在每台团队计算机上安装你的网络客户端，无需逐台计算机设置。
* 让 Bots 到达你私有网络上的服务，而不将这些服务暴露于互联网，也不把共享出口 IP 加入你的允许列表。
* 控制权留在你这边：你的网络、你的访问规则和你的身份提供商。你可以随时从自己的管理控制台撤销一台计算机。

## 选择连接方式

| 方式 | 何时使用 |
| --- | --- |
| 连接 Tailscale | 你的团队使用 Tailscale。这是到达 tailnet 的推荐方式，团队计算机上无需安装任何东西 |
| 通过桌面路由流量 | 一位成员需要公共站点看到其设备的 IP 地址，例如将办公室 IP 列入允许列表的站点 |
| 用 Team Setup 安装网络客户端 | 你的 Enterprise 团队使用另一款网络客户端，例如 Cloudflare Tunnel，或希望客户端安装在每台托管计算机上 |

### 连接 Tailscale

一次连接你公司的 tailnet，每位成员的 Bots 通过该成员自己的 Grok Bot 设备到达其上的主机。团队计算机上不安装任何东西。每位成员用自己的 Tailscale 登录为其设备登录，所以它拥有该成员自己的访问权限，且每位成员每个 tailnet 有一台 Grok Bot 设备。你的 tailnet 需要支持自定义节点属性（custom node attributes）的 Tailscale 套餐，并且必须允许 Grok Bot 的 Tailscale 应用；两者缺一，公司登录都会失败。

作为团队管理员：

1. 在[仪表盘](https://grok.com/dashboard/integrations)中打开 **Integrations**（集成），并在 **Tailscale** 上选择 **Manage**（管理）。
2. 在 **Grok Bot** 下，打开 **On**（开）开关。
3. 在 **Enable Tailscale**（启用 Tailscale）中，选择 **Sign in to Tailscale**（登录 Tailscale）并在新标签页中完成登录。如果你属于多个 tailnet，请在 Tailscale 的屏幕上选择你公司的 tailnet。
4. 勾选 **Members' Grok Bot devices may join this tailnet**（成员的 Grok Bot 设备可加入此 tailnet），然后选择 **Enable**（启用）。
5. 要让 Bot 计算机到达 tailnet，请为它打开 **Bot computers can reach**（Bot 计算机可到达）开关。它会保持关闭，直到管理员将其打开。

团队管理员也可以从 Grok Bot 中的 Tailscale 应用打开公司 tailnet。每位成员随后从 **Connect apps**（连接应用）添加 Tailscale，并在公司 tailnet 下连接其设备，在浏览器中完成登录。Tailscale 会将设备添加到其屏幕右上角所选的 tailnet，所以请在那里选择你公司的 tailnet。如果你的 tailnet 使用设备批准，tailnet 管理员会在 Tailscale 管理控制台的 Machines（机器）页面上批准该设备。有设备批准或每用户设备限额时，请允许每位成员一台 Grok Bot 设备。

Tailscale 在其成员名下列出每台设备，名称以 `grokbot-team-` 开头；在 Machines 页面上搜索它，或使用仪表盘卡片上的 **Find devices**（查找设备）。每台设备都带有自定义节点属性 `custom:grokbot`，所以你的 tailnet 策略可以限制 Grok Bot 设备到达的范围。

成员连接后，其 Bots 在 tailnet 上的 MCP 服务器通过该成员的设备连接。**Bot computers can reach** 打开时，Bot 计算机上的命令和浏览器通过其完整的 MagicDNS 名称到达 tailnet 主机，例如 `nas.tail1234.ts.net`，或通过 tailnet 的某个拆分 DNS（split-DNS）域名下的名称，包括子网路由器（subnet router）后面的主机。HTTP、SSH、数据库和其他 TCP 连接都可工作，除非你的[网络策略](#work-with-the-network-policy)仅允许列表。使用完整名称；短名称和 Tailscale IP 地址从计算机无法到达 tailnet。如果 Bot 说其计算机仍在更新以便能到达你的 tailnet，请在几分钟后再试。

关闭 **On** 会将每位成员的 Grok Bot 设备从 tailnet 登出；重新打开后成员可以再次连接。如果成员是某个个人 tailnet 的所有者或管理员，他们也可以从 Tailscale 应用连接该个人 tailnet。

### 通过成员的桌面路由

在 Grok Bot 桌面应用中，打开 **Settings → Computer**（设置 → 计算机），并在 **Your computer**（你的计算机）下打开 **Route traffic through this computer**（通过此计算机路由流量）。该路由使用当前设备的网络和 IP 地址。当设置被关闭，或 Enterprise 管理员将本地出口路由设为 **Always off**（始终关闭）时，它会停止。[组设置](https://docs.grok.com/grok-bot/teams-and-enterprises#group-settings)仍可允许为该组成员路由。

该路由不会向 Bot 打开你的私有网络。解析为私有或 VPN 地址的站点会被阻止，除非它们已为你的组织获准，并且该设置会显示本次会话有多少站点被阻止。要到达私有服务，请[连接 Tailscale](#connect-tailscale)或[用 Team Setup 安装网络客户端](#install-a-networking-client-with-team-setup)。

每位成员控制自己的桌面路由。Enterprise 管理员可以从[仪表盘中的 Grok Bot](https://grok.com/dashboard/grok-bot)用 **Always on**（始终开启）或 **Always off** 为整个团队锁定它。参见[通过你的桌面路由流量](https://docs.grok.com/grok-bot/settings-and-notifications#route-traffic-through-your-desktop)。

### 用团队设置安装网络客户端

这是一种由你运行的模式，不是一种受管的网络模式。挂钩是 Team Setup Scripts，它在每台团队计算机上运行你的安装脚本。其余由你负责：安装客户端、配置它、为计算机进行身份验证、维护访问规则，以及跟上你的供应商的变化。它默认不安装任何东西，不运营或监控你的网络客户端，仪表盘也不显示客户端状态。你的供应商文档是安装和配置其软件的权威来源；本页介绍 Team Setup Scripts。

## 开始之前

* 你是 Enterprise 套餐的团队管理员。**Team Setup Scripts 仅限 Enterprise**，不会出现在其他套餐上。
* 你的网络客户端在基于 Debian 的 Linux 上运行，并可从 shell 脚本安装。即使 **Allow Sudo on Bot Computers**（允许在 Bot 计算机上使用 Sudo）关闭，脚本也可以运行特权命令。
* 你的网络为该客户端提供入口：按你的供应商架构，在你想到达的 VPC 或内网内有一个网关、出口节点（exit node）或隧道连接器（tunnel connector）。
* 你已决定计算机将如何向你的网络进行身份验证。不要把凭据放进设置脚本；如果脚本需要凭据，请将其存为 [Team Secret](https://docs.grok.com/grok-bot/teams-and-enterprises#team-secrets)（团队密钥）。

## 团队设置如何运行你的脚本

**Team Setup Scripts** 位于[仪表盘](https://grok.com/dashboard/grok-bot) **Grok Bot** 页面的 **Bot Computers**（Bot 计算机）下：在每台团队计算机上运行的安装脚本清单。每份清单包含一个或多个脚本条目，每个条目有一个 **ID**、一个 **Setup Script**（设置脚本）和一个可选的 **Check Script**（检查脚本）。要仅在某个群组（cohort）的计算机上运行一份清单，请改为将其添加到该组的 Grok Bot 标签页下；参见[组设置](https://docs.grok.com/grok-bot/teams-and-enterprises#group-settings)。组清单遵循与下面相同的规则。

* 当 **Allow Sudo on Bot Computers** 打开时，Setup 和 Check Scripts 以非 root 计算机用户加免密 `sudo` 运行；关闭时直接以 `root` 运行（而 Bots 运行时没有 `sudo`）。
* 它们在计算机启动时运行，并在其运行期间的定期刷新时运行，大约每天一次。
* 如果存在 Check Script 且其退出码为 0，Setup Script 会被跳过；用它来避免每次都重新安装。设置运行后，检查会再次运行以验证它成功。
* 条目逐个按顺序运行。每个脚本有 30 分钟超时。失败的脚本不会阻塞计算机；它会在后续刷新时重试。
* 脚本将你团队的 [Team Secrets](https://docs.grok.com/grok-bot/teams-and-enterprises#team-secrets) 作为环境变量读取，所以脚本需要的凭据永不会出现在清单中。密钥仅在脚本运行期间存在，脚本输出在记录日志前会被脱敏。设置来自多个团队的计算机不会收到任何密钥。

## 创建清单

1. 前往[仪表盘中的 Grok Bot](https://grok.com/dashboard/grok-bot)，并在 **Bot Computers** 下找到 **Team Setup Scripts**。
2. 在 **Manifests**（清单）旁，选择 **+** 创建 **New Manifest**（新清单），然后输入 **Manifest ID**（清单 ID），例如 `private-network`。
3. 在脚本条目中，设置 **ID**（例如 `install-network-client`）并编写 **Setup Script**：按照你的提供商的 Linux 安装文档安装你的客户端，然后启动它并按你的配置规定的方式将其连接到你的网络。
4. 可选地添加 **Check Script**（例如 `command -v <your-client>`），使已经有客户端的计算机跳过安装。
5. 选择 **Save**（保存）。

如果你更喜欢编辑 JSON，请在编辑器顶部从 **Form**（表单）切换到 **JSON**。清单结构如下：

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

> 不要将密钥值粘贴到脚本中；清单是应用于你整个机群的纯文本。将认证密钥或令牌存为 [Team Secrets](https://docs.grok.com/grok-bot/teams-and-enterprises#team-secrets) 并从环境中读取，例如 `"$MY_AUTH_KEY"`。在受支持的地方，优先使用交互式浏览器登录，以便你的身份提供商的策略适用。

## 设置你的网络客户端

无论你使用什么工具，最后一公里都相同：每台计算机向你的网络进行身份验证，你在供应商控制台中确认连接，并通过让 Bot 到达它以前无法到达的内部主机名来验证。交互式登录在计算机的浏览器中进行，与成员已经[在那里登录公司工具](https://docs.grok.com/grok-bot/identity-and-access)的方式相同。在全团队推出之前，先从一两台试点计算机开始。

### Tailscale

[连接 Tailscale](#connect-tailscale)无需在团队计算机上安装任何东西即可到达 tailnet。仅当你希望 Tailscale 客户端本身在每台团队计算机上运行、由你自己的脚本配置时，才使用这个方案。

在每台计算机上运行 Tailscale，并通过你网络内的[出口节点](https://tailscale.com/docs/features/exit-nodes)路由。这是该模式已经演练过的配置。Tailscale 还提供[子网路由器](https://tailscale.com/docs/features/subnet-routers)，用于暴露特定的私有范围；在依赖该安排之前，请在试点计算机上验证它。

**开始之前：** 你运营一个 tailnet，其出口节点位于你想到达的 VPC 或内网内。

**Team Setup 清单：**

* **Setup Script：** 按照 [Tailscale 的安装文档](https://tailscale.com/docs/install/linux)为 Linux 安装 Tailscale，然后按你的配置将计算机带入你的 tailnet。
* **Check Script：** `command -v tailscale`。

**连接并验证：**

1. 为每台计算机进行身份验证。Tailscale 会打印一个登录 URL，它在计算机的浏览器中打开，你的身份提供商的策略在那里适用。如果你更希望在没有成员登录的情况下加入计算机，请将可复用的、带标签的[认证密钥](https://tailscale.com/docs/features/access-control/auth-keys)存为 [Team Secret](https://docs.grok.com/grok-bot/teams-and-enterprises#team-secrets)，并从环境中传入，例如 `tailscale up --auth-key "$TS_AUTHKEY"`。每台团队计算机随后都在同一密钥和标签下加入，而不是在成员身份下加入，所以请相应地限定该密钥的 ACL。切勿将密钥粘贴到脚本本身中。
2. 确认计算机出现在你的 Tailscale 管理控制台中，并获准使用出口节点。
3. 让 Bot 到达一个内部主机名。

**如果它不起作用：**

* 客户端已安装，但无人进行身份验证。使用浏览器登录时，该步骤是手动的；使用认证密钥时，请检查 Team Secret 是否存在、其名称是否与脚本读取的名称匹配，以及密钥是否已过期。检查 Tailscale 管理控制台中的机器列表。
* 你团队的网络策略仅允许列表，并阻止 Tailscale 的协调服务器或中继。允许 Tailscale 文档中的端点。运行中的计算机在大约一分钟内应用更改。睡眠中的计算机在下次唤醒时应用它。
* 出口节点未在你的 tailnet 中公布或批准。检查管理控制台中的路由设置。
* 计算机已被重建，例如在镜像更新或重置后，会话没有存活。重新进行身份验证。

### Cloudflare 隧道

相同的 Team Setup 机制适用于 [Cloudflare Tunnel](https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/)：你网络内的 `cloudflared` 连接器通过 Cloudflare 的边缘发布私有服务，受 Cloudflare Access 保护，计算机通过主机名到达它们。这种安排尚未像 Tailscale 那样在团队计算机上演练过，所以在推出之前请在试点计算机上验证它。

**开始之前：** 你在私有网络内运行 Cloudflare Tunnel 连接器，需要的服务通过它路由，并且你已选择 Cloudflare Access 策略。基于身份的策略很适合这种模式，因为成员通过浏览器登录。Access 服务令牌是密钥；如果你使用它们，请将其存为 [Team Secrets](https://docs.grok.com/grok-bot/teams-and-enterprises#team-secrets)，而不是放在设置脚本中。

**Team Setup 清单：**

* **Setup Script：** 按照 [Cloudflare 的下载文档](https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/downloads/)安装 `cloudflared`。只有客户端放在计算机上；连接器留在你的网络中。
* **Check Script：** `command -v cloudflared`。

**连接并验证：**

1. 私有 HTTP 服务：在你通过隧道路由的主机名处到达它们。Cloudflare Access 执行你的策略；使用基于身份的策略时，成员通过计算机的浏览器登录。
2. 私有 TCP 服务，例如数据库或 SSH：在计算机上运行 `cloudflared access tcp` 打开本地监听器，并将工具指向它。Cloudflare 的文档涵盖该流程。Bot 可以在需要服务时在其 shell 中启动监听器。
3. 让 Bot 到达私有主机名或服务。

**如果它不起作用：**

* 你网络内的连接器已宕机。检查 Cloudflare 仪表盘中的隧道健康状况；这是在你这边失败，而不是计算机那边。
* Cloudflare Access 拒绝请求。检查你的 Access 日志，并确认成员已进行身份验证。
* 你团队的网络策略仅允许列表，并阻止隧道主机名或 Cloudflare 的端点。允许它们。运行中的计算机在大约一分钟内应用更改。睡眠中的计算机在下次唤醒时应用它。
* 服务令牌被嵌入设置脚本。不要这样做；清单是纯文本。使用基于身份的 Access，或将令牌存为 Team Secret，并让脚本从环境中读取它。
* 当 Bot 需要它时，`cloudflared access tcp` 监听器没有运行。监听器不会跨会话持久存在；需要时启动一个。

在两者之间选择：Tailscale 给计算机网络层面的可达性，并且有了出口节点，还能从你的网络出口。Cloudflare Tunnel 通过 Cloudflare 的边缘在 Access 后面发布特定服务：按服务而不是整个网络，并且其他服务看到的出口地址不会改变。

其他可在基于 Debian 的 Linux 上安装和运行的客户端遵循相同的 Team Setup 步骤；在全团队推出之前，请在试点计算机上验证你的客户端。

## 推出到现有计算机

* 新计算机在启动时应用清单。
* 运行中的计算机在定期刷新时获取清单更改，大约每天一次。
* 要立即应用清单更改，请重建计算机，或让成员从桌面应用重置它。在 Enterprise 上，管理员可以从仪表盘重建或终止成员的计算机。持久磁盘会被保留，下一台计算机在启动时应用当前清单。
* 镜像更新会自动重建计算机，你的脚本会重新应用。计算机重建后，登录会话，包括你的网络客户端登录，可能需要重新建立。

## 与网络策略配合

Grok Bot [网络策略](https://docs.grok.com/grok-bot/security/network-and-connectivity#network-access)是单独一层，控制团队计算机可到达哪些目标。如果你的团队使用 **Team allowlist only**（仅团队允许列表），请从你的供应商文档添加你的网络客户端需要的目标，例如协调服务器、中继和网关。运行中的计算机在大约一分钟内应用策略更改。睡眠中的计算机在下次唤醒时应用它们。你不需要重建计算机。

使用[连接 Tailscale](#connect-tailscale)时，允许列表还会限制计算机到达哪些 tailnet 主机，所以请添加它需要的 tailnet 主机名。在允许列表下，计算机只能通过网页流量到达它们，不能用于 SSH、数据库或其他 TCP 服务。

## 限制

* Team Setup 是一种由你运营的模式，不是一种受管的网络模式。Grok Build 不安装、运营或监控你的网络客户端，客户端本身的支持来自你的供应商。
* 除非通过你的网络路由，否则互联网流量使用静态 IP 范围。专用出口 IP 可在 Enterprise 上通过你的 SpaceXSI 客户团队获得。
* 今天没有脚本结果的机群视图。在全团队推出之前验证试点计算机。
* 这不是 Cloud Agents 设置。Cloud Agents 文档有其自己的 [Tailscale](https://docs.grok.com/build/agents-window/cloud-agent/setup#running-tailscale) 和 [Cloudflare Tunnel](https://docs.grok.com/build/agents-window/cloud-agent/setup#running-cloudflare-tunnel) 方案，适用于不同的产品界面；Grok Bot 计算机按本页所述配置。如果 Grok Bot 将工作委托给 Cloud Agents，那些智能体在 Cloud Agent 网络设置下运行，而不是在你的计算机的网络客户端下。

## 常见问题

### 我可以把认证密钥或凭据放进设置脚本吗？

不能放在脚本文本中。清单是纯文本，仪表盘会警告不要将密钥粘贴到其中。将凭据存为 Grok Bot 页面上的 [Team Secret](https://docs.grok.com/grok-bot/teams-and-enterprises#team-secrets)，并让脚本将其作为环境变量读取。Team Secrets 仅限 Enterprise。在你的供应商支持的地方，交互式浏览器登录仍然是最简单的选项，因为你的身份提供商的策略适用于它。

### 我可以使用哪些网络工具？

对于 Tailscale，请使用[连接 Tailscale](#connect-tailscale)，它不在团队计算机上安装任何东西。使用 Team Setup 时，你的团队能从 shell 脚本在基于 Debian 的 Linux 上安装和运行的任何客户端都可以；Tailscale 客户端和 Cloudflare Tunnel 是本页的已演练示例。先在试点计算机上验证你的客户端。

### 现有计算机能获得新清单吗？

能。运行中的计算机定期刷新清单，大约每天一次。要立即应用清单更改，请重建计算机，或让成员从桌面应用重置它。

### 这会改变我的服务看到的 IP 地址吗？

对于通过你的网络路由的流量，会。到你私有网络的流量从你的网络内部到达，经你的出口节点、网关或隧道连接器。使用[连接 Tailscale](#connect-tailscale)时，到你 tailnet 的流量来自成员的 Grok Bot 设备。其他一切都从共享静态范围出口。

### 我们使用严格的网络允许列表。我们的客户端能工作吗？

只有当你允许其端点时。将其需要的目标添加到你的团队允许列表。运行中的计算机在大约一分钟内应用更改。睡眠中的计算机在下次唤醒时应用它们。使用[连接 Tailscale](#connect-tailscale)时，允许列表必须涵盖计算机需要的 tailnet 主机名；参见[与网络策略配合](#work-with-the-network-policy)。

### 这与 Cloud Agents 文档中的 Tailscale 和 Cloudflare 隧道章节相同吗？

不。这些方案专用于 Cloud Agent 虚拟机；那里的 Tailscale 需要用户空间网络和代理变量。Grok Bot 计算机使用连接 Tailscale，或使用带你自己的网关或连接器的 Team Setup，如本页所述。

### 哪些套餐包含团队设置脚本？

**Team Setup Scripts 仅限 Enterprise。** 团队管理员管理清单。如果你在仪表盘的 Grok Bot 页面上看不到它，你不在 Enterprise 上，或者你需要你的客户团队为组织启用 Grok Bot。

### 如果设置脚本在某些计算机上失败会怎样？

计算机仍会启动。失败的条目会在后续刷新时重试。让脚本可重新运行，并使用 Check Script，使健康的计算机跳过安装。
