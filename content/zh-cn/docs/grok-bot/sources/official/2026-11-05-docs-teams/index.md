---
title: "文档：面向 Teams 和 Enterprise 的 Grok Bot"
linkTitle: "文档：Teams 与 Enterprise"
date: 2026-11-05
originalTitle: "Grok Bot for teams and enterprises"
sourceUrl: "https://docs.grok.com/grok-bot/teams-and-enterprises"
altUrls: ["https://cursor.com/docs/grok-bot/teams", "https://docs.x.ai/grok-bot/teams-and-enterprises"]
author: "未署名"
publisher: "SpaceXSI（Grok Bot 文档，docs.grok.com）"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-10
updatedAt: 2026-12-10
dateNote: "文档不标日期，取收集日期；2026-11-10 发现原文更新，按新版覆盖原文存档：新增管理员的「Bot sharing」设置（Everyone / Admins only）、Slack 中未关联账号的成员使用共享 Bot 及其用量归属等内容；2026-11-28 发现原文更新：Shared Bots 改称 Team Bots，新增 Microsoft Teams 开关；本地出口路由分 Always on / Members decide / Always off 三种；网络控制新增 Allow All Sites Except These（至多 50 站点）；2026-12-01 发现原文更新：Action Recording 增加浏览器下载记录（保留 URL、状态与字节数，不含保存的文件名与路径）；管理控制开头改为按 Admin controls 一节逐项说明；多处标题改句首大写，Cursor dashboard 改称 dashboard，Plans and billing 改为指向 FAQ 的 How much does Grok Bot cost?；2026-12-10 发现原文更新：全文 Cursor 改称 Grok Build；security-faq 链接删除，安全评审常见问题改指安全总览页的 FAQ；网络、审批、日志等链接改指 security 子页，Pages 链接改指独立 Pages 页"
tags: [安全, 开放与价格, 运行环境, 商业与规模]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：2026-11 起 cursor.com 的 Grok Bot 文档地址 308 跳转到 docs.x.ai 的同名页，2026-11-28 起改按 docs.x.ai 的 Markdown 版本存档，2026-11-30 起 docs.x.ai 301 跳转到 docs.grok.com，改按 docs.grok.com 的 Markdown 版本存档，去掉了文首的分组标签和文末的相关页面列表。以下为首次收录时的说明：Grok Bot 的产品文档与帮助页由 Cursor 托管（Cursor 于 2026-08-14 并入 SpaceXSI）。直接下载；去掉了文末的相关页面列表与反馈按钮；折叠式 FAQ 的问题文字原在按钮中，抽取时已保留。原文全文存于本目录的 original.md，网站上不显示，已翻译。2026-12-01 发现原文更新：Action Recording 增加浏览器下载记录；管理控制开头改为按 Admin controls 一节逐项说明。2026-12-10 发现原文更新，已按 docs.grok.com 的 Markdown 版本覆盖原文存档，删去旧译文，已重新翻译。

**内容摘要**：这是管理员部署指南，安全评审常见问题已并入安全总览页的 FAQ。Teams 套餐默认开启且无法关闭，Enterprise 由管理员开启，并可用「Manage Group Access」限定用户组；Privacy Mode (Legacy) 会完全阻止 Grok Bot。架构上，Grok Bot 是在每用户一个 Firecracker microVM 中运行的计算机使用智能体，桌面和移动端只是聊天、审核与审批的瘦客户端。管理控制涵盖云端智能体委派、模板公开分享、Bot sharing（Everyone 或 Admins only）、Team Bot 的 Microsoft Teams 接入、Agent Email、连接器策略、本地执行上限，以及 Enterprise 专有的网络控制（四种模式，含最多 50 个站点的屏蔽名单）、本地出口路由（Always on、Members decide、Always off）、Team Setup Scripts、Team Secrets、强制 Auto-review、Action Recording（含浏览器下载记录：保留 URL、状态与字节数，不含保存的文件名与路径）、审计日志、OpenTelemetry 导出、数据保留（Bot 60 至 365 天、计算机与消息 30 至 365 天）和成员计算机管理。用户组设置只放宽、不收紧（网络策略除外）；文末给出推荐的安全基线配置，并说明目前没有单独的 Grok Bot 支出上限。

**保留理由**：汇总了团队与企业版各控制项的归属与默认值，并给出推荐配置，是对照看 Teams 与 Enterprise 能力差异的主要资料。

---

面向 Teams 和 Enterprise 的 Grok Bot

Grok Bot 为你团队中的每个人提供常驻的 Bot，用于日常工作：研究、运营、文档、浏览和自动化。本页面向推广 Grok Bot 的团队和组织管理员。安全评审人员应从 [Grok Bot 安全](https://docs.grok.com/grok-bot/security)开始。想了解批准模型的成员也应从那里开始。

## 可用性

| 套餐 | 访问权限 |
| --- | --- |
| Individuals | 包含在每个付费 Grok Build 套餐中，通过个人 SuperGrok 链接，或通过自助式 Grok Business 套餐的一个席位 |
| Teams | 已包含；每位成员都有访问权限，用量遵循该席位的额度 |
| Enterprise | 从[你的仪表盘](https://grok.com/dashboard/grok-bot)为你的团队启用 Grok Bot |

该表是产品访问权限，不是管理员控制清单。Grok Bot 包含在 Teams 中。几项设置仅限 Enterprise，不会出现在自助式 Teams 中。[管理员控制](#admin-controls)标记了每一项。

哪些套餐包含 Grok Bot 以及用量如何运作，见 [Grok Bot 多少钱？](https://docs.grok.com/grok-bot/faq#how-much-does-grok-bot-cost)。

## 为你的团队启用 Grok Bot

在 Teams 套餐上，Grok Bot 默认启用，每位成员无需任何管理员操作即可访问。它对处于 [Privacy Mode (Legacy)](#before-you-roll-out) 或[旧版按请求计费套餐](https://docs.grok.com/build/agents-window/models-and-pricing#legacy-request-based-pricing)的团队保持关闭。没有关闭它的开关。

在 Enterprise 套餐上，管理员从[仪表盘中的 Grok Bot](https://grok.com/dashboard/grok-bot)开启它。启用后，你可以把访问权限给所有团队成员，或用 **Manage Group Access** 把它限制在特定的[组](https://cursor.com/dashboard/members?subtab=groups)。关闭 Grok Bot 会阻止每位成员，但不删除他们的计算机。

任一套餐的管理员都可以用 Grok Bot 页面上的 **Invite Team** 把成员带进来。你团队中已有的用户会收到一封带下载链接的邮件。新用户会收到加入你团队的邀请，通过邮件或邀请链接，它也把他们指向 Grok Bot。通过 SCIM 管理成员资格的团队只看到已有用户的选项。

要在受管设备上自己安装桌面应用并规划更新，见[把 Grok Bot 部署到你的组织](https://docs.grok.com/grok-bot/deployment)。

## 推广之前

* 迁出 Privacy Mode (Legacy)。该设置完全阻止 Grok Bot，启用之前会提示你更改它。在 Team Settings 中检查隐私设置。
* 为共享出口地址做规划。如果你的公司按源 IP 限制服务，见[静态出口 IP](https://docs.grok.com/grok-bot/security/network-and-connectivity#where-traffic-comes-from)。
* 清理你的网关。如果成员设备位于 Zscaler 或其他做 TLS 检查的代理之后，在成员连接之前，允许 Grok Build 的域名，包括嵌套的 `*.*.cursorvm.com` 模式，并把它们排除在检查之外。见[配置做 TLS 检查的代理](https://docs.grok.com/grok-bot/proxies)。
* 决定成员如何从计算机登录公司工具。见[身份与登录](https://docs.grok.com/grok-bot/security#identity-and-access)。
* 审查 Grok Bot 继承的策略：每个套餐上的 Team Rules 和连接器策略，加上 Enterprise 上的团队 Auto-review 规则和 MCP 允许列表。

## 架构

### Grok Bot 如何构建

Grok Bot 是一个计算机使用智能体（computer-use agent），操作应用、浏览器和开发环境。它在 Grok Build 的云中运行，每位用户的工作在一台专用云端计算机上执行。桌面和移动应用是用于聊天、审核和批准的瘦客户端。

安全模型建立在四项原则之上：

* 每位用户隔离。每位用户的工作在一台专用的 Firecracker microVM 中运行，这是一种与其他用户有硬件级分隔的微型虚拟机。
* 默认无访问权限。Bot 只能使用用户或团队授予它的账号和已连接应用。
* 人工批准关卡。敏感操作需要用户批准，由一个称为 Auto Review 的独立审核模型评估。
* 管理控制。团队管理员可以设置 Team Rules、Cloud Agent 委派、模板共享和本地执行上限。Network Controls、Team Setup Scripts、Team Secrets、Local Egress Routing、Allow Sudo on Bot Computers、Action Recording、Enforce Auto-review、Auto-review 规则和组织范围的启用开关仅限 Enterprise。

各部分这样组合在一起：

1. 本地机器。聊天、审核和批准在成员的设备上进行。工作在托管计算机中运行。可选的[本地执行](https://docs.grok.com/grok-bot/security/approvals-and-auto-review#local-execution)默认需要逐条命令批准，可以关闭。
2. 环境。每位用户一台持久的 Firecracker microVM。该用户运行的每个 Bot 共享那台计算机。管理员从[仪表盘](https://grok.com/dashboard/grok-bot)的 Grok Bot 页面管理 Grok Bot，成员永远看不到该页面。每项设置和套餐要求见[管理员控制](#admin-controls)。
3. Bot。托管计算机内的 shell、浏览器和计算机使用。Bot 默认无访问权限，只用成员让它登录的账号行事。它从成员的 Vault、已连接的密码管理器或 Secure Form 填入登录信息和卡片，而看不到其值，并把单点登录和通行密钥等步骤交给成员。
4. 已连接应用。你的团队的 MCP（Model Context Protocol）策略完整适用，允许或阻止每个连接器。OAuth 令牌留在 Grok Build 的连接器后端，Bot 调用工具时不接收它们。
5. Cloud Agent。Grok Bot 可以在你现有的 [Cloud Agent](https://docs.grok.com/build/agents-window/cloud-agent) 控制下，把编码任务委派给独立的计算机。管理员可以禁用生成（spawning）。
6. 模型与数据。Grok Bot 管理模型选择。启用 Privacy Mode 时，客户数据不用于训练；这在服务器端强制执行，当设置无法验证时，系统默认不训练。

### 用户如何隔离

每位用户都有一台有硬件级分隔的专用计算机，一位用户无法访问另一位用户的计算机。每台计算机都是一台有自己的内核、内存和虚拟设备的 Firecracker microVM。

在一位用户内部，边界不同：该用户的所有 Bot 共享一台计算机，Bot 隔离的是个性和工作区，而不是计算。把计算机上的登录信息或文件视为该用户运行的每个 Bot 都可用，让浏览器退出 Bot 不再需要的账号，并在工作完成时移除敏感的临时文件。当一个工作负载需要自己的计算机和凭据集时，给它自己的用户账号。

[Team Bot](https://docs.grok.com/grok-bot/team-bots) 是「每位用户一个 Bot」的例外。Bot 要么是个人 Bot，要么是共享 Bot：成员把一个云端托管的 Bot 与团队中的每个人共享，或只与特定的人和组共享，这些成员可以与它聊天。每位成员的聊天都是私密的，包括对所有者和 Bot 的 Manager 而言。在成员自己的聊天或 Slack 私信中，Bot 通常在该成员的计算机上工作，在询问后使用该成员已连接的账号，并使用该成员的 Grok Bot 用量。在 Slack 频道、讨论串、群组私信和群聊中，Team Bot 使用它自己的一台计算机。所有者或 Manager 添加到 Team Bot 的密钥、应用和文件在每位队友的聊天中都可用。

## 管理员控制

大多数 Grok Bot 设置位于[仪表盘](https://grok.com/dashboard/grok-bot)的 Grok Bot 页面，只有管理员能看到。少数位于 Team Settings、你的 Team Marketplace 或你的身份提供方中。几项控制仅在 [Enterprise 套餐](https://docs.grok.com/build/agents-window/enterprise)上可用；其余在 Teams 和 Enterprise 上可用。Enterprise 团队还可以从一个组的 Grok Bot 标签页为一个群体放宽其中几项控制；见[组设置](#group-settings)。

### 访问与身份

谁可以使用 Grok Bot，以及成员如何配置。

#### 启用 Grok Bot

Grok Bot 页面上组织范围的开关，旁边是 **Manage Group Access**。开启它会打开一个设置模态框，涵盖隐私模式、计费和模型可用性，在 Cloud Agent 关闭时提议开启它，并要求你接受 Grok Bot 条款。关闭它会阻止每位成员，但不删除他们的计算机。见[为你的团队启用 Grok Bot](#enabling-grok-bot-for-your-team)。

在 Enterprise 套餐上可用。

#### SCIM

通过你的身份提供方进行 SCIM 2.0 配置和取消配置。成员用他们的 Grok Build 账号登录 Grok Bot，因此你现有的 [SCIM](https://docs.grok.com/build/agents-window/account/teams/scim) 和 SSO 设置延续过来。Okta 和 Entra ID 的步骤，包括应用分配和计算机浏览器的登录规则，见[配置身份与访问](https://docs.grok.com/grok-bot/identity-and-access)。

在 Enterprise 套餐上可用。

#### 团队图标

Grok Bot 为你整个团队显示的图像，例如当成员把一个 Bot 与每个人共享时。管理员从 Team Settings 的 **Team Profile** 部分上传、更改或移除它。使用不超过 2 MB 的 PNG、JPEG 或 WebP。

### 智能体能力

Bot 可以代表成员做什么。每项控制适用于每位成员的 Bot。

#### Cloud Agents

允许或阻止 Bot 把编码任务委派给 Grok Build [Cloud Agents](https://docs.grok.com/build/agents-window/cloud-agent)。该开关在 Grok Bot 页面上，适用于整个团队，默认开启。委派的工作在独立的计算机上、你现有的 Cloud Agent 控制下运行。当你的团队不需要委派时关闭它。

#### 公开模板共享

控制成员是否可以在你的团队之外发布 Bot 模板。关闭使共享仅限团队内，该策略在服务器端强制执行，包括对已经公开的模板。Enterprise 团队开始时公开共享关闭；其他团队开始时允许它。共享模板包含什么，见[共享 Bot](https://docs.grok.com/grok-bot/bots#share-a-bot)。

#### Bot 共享

控制谁可以把 Bot 与队友共享。在 Grok Bot 页面的 **Sharing** 下找到 **Bot sharing**，选择 **Everyone** 或 **Admins only**。**Everyone** 是默认值。选择 **Admins only** 时，成员看到 **Only team admins can share Bots**，**Share** 控件对他们禁用；这在服务器端强制执行。已经共享的 Bot 保持共享，管理员在 **Manage Bots** 中设置的访问权限仍然适用。见[谁可以做什么](https://docs.grok.com/grok-bot/team-bots#who-can-do-what)

#### 允许共享登录

让 Team Bot 的 Manager 把他们自己的应用登录信息作为共享连接器共享。在 Grok Bot 页面的 **Sharing** 下找到 **Allow Shared Logins**。它默认关闭。开启时，使用该 Bot 的每个人都通过该 Manager 的账号行事，包括 Bot 所做的更改。关闭时，Manager 看到 **Your admin has turned off sharing logins with Bots**。见[与团队共享一个账号](https://docs.grok.com/grok-bot/create-a-team-bot#share-one-account-with-the-team)

#### Slack 工作区访问

让你 Slack 工作区中不在团队内的成员在 Slack 中使用 Team Bot，无需关联账号。它适用于与你的组织共享的 Bot，或当团队是该组织唯一的团队或不在组织中时与团队共享的 Bot。他们的回复使用团队的用量。Slack 访客和 Slack Connect 频道从不包括在内。在 Grok Bot 页面的 **Sharing** 下找到 **Slack Workspace Access**。它默认开启。在组织中，组织管理员为每个团队设置它。该设置在它到达你的团队时出现。见[把 Team Bot 添加到 Slack](https://docs.grok.com/grok-bot/create-a-team-bot#add-it-to-slack)

#### 管理 Bot

列出你团队上的每个 Bot。在 Grok Bot 页面的 **Shared Bots** 下打开 **Manage Bots**，按共享情况或所有者筛选列表。**Access** 列显示谁可以使用每个 [Team Bot](https://docs.grok.com/grok-bot/team-bots)，例如整个团队、特定的人或组，或只有其所有者。点击它更改谁有访问权限。在 Bot 的 **Auto-add** 列中，选择 **All team** 或一个或多个组，把该 Bot 添加到那些成员的侧边栏，或清除它。Auto-add 只适用于有访问权限的组。以这种方式获得 Bot 的成员无法把它从侧边栏隐藏。管理员可以在这里删除任何 Bot。未共享的 Bot 显示 **Not shared**：管理员不能打开它，但可以删除它。删除 Bot 会为使用它的每个人移除它和它的 Slack 应用，且无法撤销。组在 Members & Groups 页面管理。

#### Microsoft Teams

让你团队的 Team Bot 加入 Microsoft Teams。在 Grok Bot 页面的 **Shared Bots** 下，在 **Enable Microsoft Teams** 旁边选择 **Enable**，并用 Microsoft Teams 或 Global 管理员账号登录。该行随后显示 Microsoft Teams 已为你的组织启用，**Revoke** 关闭它。只有团队管理员可以启用它。Microsoft Teams 管理员仍在 Teams 管理中心批准每个 Bot。**Manage Microsoft Teams accounts** 列出关联了 Microsoft Teams 账号的成员，并让你取消关联其中一个。见[在 Microsoft Teams 中使用 Grok Bot](https://docs.grok.com/grok-bot/microsoft-teams)。

#### 会议

控制成员的 Bot 是否可以加入 Google Meet、Zoom 和 Microsoft Teams 通话、转录它们并汇报。**Meetings** 开关在 Grok Bot 页面的 **Bot Capabilities** 下。会议在 Team、Enterprise、Ultra 和 Super 套餐上可用。Enterprise 管理员可以在这里开启会议。关闭时，Bot 不能加入或读取会议。Team Bot 只在其自己的团队允许会议时加入会议。见[把 Bot 添加到你的会议](https://docs.grok.com/grok-bot/meetings)。

#### Page 共享

控制成员如何在你的团队内共享 [Pages](https://docs.grok.com/grok-bot/pages)。在 Grok Bot 页面的 **Sharing** 下找到 **Page sharing**，选择 **Anyone on the team**、**Specific teammates** 或 **Off**。**Anyone on the team** 是默认值。当你收紧它时，已经共享的 Pages 保持共享。该控件在 Pages 到达你的团队时出现。

#### 智能体邮件

让成员申领一个 `mail.grokbot.com` 地址，他们的 Bot 可以从该地址读取和发送邮件。该开关在 Grok Bot 页面的 **Bot Capabilities** 下，默认关闭；在它开启之前，成员没有邮件工具。当成员在聊天中要求发一封邮件时，它在 Auto-review 允许它或成员批准它之后发送。Bot 自行撰写的邮件，包括来自例程的邮件，作为草稿等待，直到成员按下 **Send**。新闻通讯和首次联系的邮件包含退订链接，收到的邮件只通过成员设置的例程行事。关闭它会移除 Bot 的邮件工具并停止邮件例程；已有的地址继续接收邮件。见[给你的 Bot 一个邮箱地址](https://docs.grok.com/grok-bot/computer-and-apps#give-your-bots-an-email-address)。

#### 连接器策略

Grok Bot 继承你团队的连接器策略。没有单独的 Grok Bot 连接器名单，成员在 Grok Bot 的 **Connect apps** 下找到允许的连接器。从仪表盘的 [Plugins & MCPs 页面](https://grok.com/dashboard/plugins)上的 Team Marketplace 设置成员可以使用哪些服务器，而不是在 Grok Bot 页面上。MCP 允许列表仅限 Enterprise；见 [MCP 服务器信任管理](https://docs.grok.com/build/agents-window/enterprise/model-and-integration-management#mcp-server-trust-management)。任何允许的连接器对成员运行的每个 Bot 都可用，被阻止的连接器显示为 **Disabled by team admin**。把连接器推送给成员，无论是强制的还是默认开启的，都不可用。如果你的团队使用允许列表网络策略，并希望远程 MCP 服务器受同一名单约束，在 **Network** 下开启 **Apply to MCP servers**；它默认关闭。见 [MCP 服务器与网络策略](https://docs.grok.com/grok-bot/security/network-and-connectivity#connectors-and-the-allowlist)。

#### 在本地计算机上执行

限制 Bot 通过桌面应用在成员自己的机器上可以做什么：打开文件和运行任务。在 Grok Bot 页面上选择 **Always allow**、**Ask every time** 或 **Never allow**。**Always allow** 是默认值，把选择留给每位成员，成员自己的设置默认在每个任务之前询问。**Ask every time** 使每个本地任务都要求批准，**Never allow** 为整个团队关闭本地执行。当成员自己的设置比团队的更严格时，它仍然适用。除非 Bot 有具体理由在成员机器上工作，否则选择 **Never allow**。见[本地执行](https://docs.grok.com/grok-bot/security/approvals-and-auto-review#local-execution)。

#### 允许本地出口路由

设置 Grok Bot 的网络流量是否通过每位成员自己的计算机。在 Grok Bot 页面 **Bot Computers** 下的 **Local Egress Routing** 中选择一种模式：

* **Always on** 要求路由。成员不能关闭它。当成员的计算机没有一台连接时，Grok Bot 拒绝它本会路由的站点。它不改用云端。较旧 Grok Bot 桌面版的成员保留他们自己的选择，直到他们更新。
* **Members decide** 是默认值，让每位成员在 Grok Bot 中选择。
* **Always off** 阻止路由。即使成员的桌面设置开启，服务器也停止通过成员的计算机路由。

更改适用于新的连接。当你把 **Always off** 改回 **Members decide** 时，每位成员之前的选择再次适用。当团队使用 **Always off** 时，一个组可以允许其成员路由。见[组设置](#group-settings)和[通过你的桌面路由流量](https://docs.grok.com/grok-bot/settings-and-notifications#route-traffic-through-your-desktop)。

在 Enterprise 套餐上可用。

### 规则与批准

Bot 遵循的指导，以及阻止操作和模型请求的审核层。

#### 团队规则

每位成员的 Bot 都遵循的规则。从 Grok Bot 页面添加它们，把每条规则的范围设为 Grok Build、Grok Bot 或两者。应用于 Grok Bot 的规则始终是必需的，因此成员不能关闭它们。保持它们简短且数量少，例如「永远不要把公司数据移到个人账号」。规则指导 Bot；批准行为使用 [Auto-review 规则](#auto-review-rules)。属于一个群体的指导，在[组设置](#group-settings)下添加 Group Rules。

#### 强制 Auto-review

阻止成员关闭 Auto-review。该开关在 Grok Bot 页面上，默认关闭。开启时，Bot 始终在运行有风险的操作之前检查它们，并在需要时要求批准。这包括在无人能回答批准的聊天中的 Team Bot，否则它们在没有 Auto-review 的情况下运行。在你依赖团队 Auto-review 规则之前开启它。一个组可以用 **Don't enforce for this group** 为其自己的成员解除锁定；见[组设置](#group-settings)。

在 Enterprise 套餐上可用。

#### Auto-review 规则

团队范围的 **Ask first** 和 **Allow automatically** 规则，在成员自己的规则之上适用于每位成员的 Bot。用 Grok Bot 页面上的 **Configure Rules** 添加它们；更改自动保存。成员在 **Settings → General → Auto-review** 下看到团队规则，但不能编辑或删除它们，规则冲突时 **Ask first** 获胜。关闭强制执行会停止应用团队规则。见[批准与 Auto Review](https://docs.grok.com/grok-bot/security/approvals-and-auto-review)。

在 Enterprise 套餐上可用。

#### 推理钩子

把每个 Grok Bot 模型请求签名后发送到你的组织运行的、或通过安全供应商使用的 AI 安全服务器。你的服务器在模型运行之前允许或拒绝该请求。从 Grok Bot 页面上的 **Security & Compliance** 打开 [Inference Hooks](https://cursor.com/dashboard/bot/inference-hooks)。新配置以 Shadow 模式开始，它把拒绝记录在审计日志中而不阻止成员。推理钩子处于 beta 阶段，对所有 Enterprise 团队可用。见 [Grok Bot 推理钩子](https://docs.grok.com/grok-bot/inference-hooks)。

在 Enterprise 套餐上可用。

### 计算机与网络

团队计算机如何设置、它们能访问什么，以及如何重新创建或终止它们。

#### 网络控制

限制团队计算机可以访问哪些目的地。在 Grok Bot 页面的 **Network** 下以 **Grok Bot Network Access** 找到它。选择 **Allow All Network Access**、**Allow All Sites Except These**、**Defaults + Team Allowlist** 或 **Team Allowlist Only**。为允许列表模式列出域名和 IP 范围，或在 **Blocked Sites** 下列出要阻止的站点。目录组可以有自己的策略，锁定使团队策略适用于每个人。没有策略的团队默认允许全部。模式以及新策略如何到达正在运行的计算机，见[网络策略](https://docs.grok.com/grok-bot/security/network-and-connectivity#network-access)。

**Allow All Sites Except These** 让计算机访问除你列出的站点之外的一切。每行输入一个主机名，例如 `example.com`，不带方案、端口或路径。每个站点也阻止其子域名。一个团队及其组总共最多可以阻止 50 个站点。阻止以尽力而为的方式运作，不是安全边界。它覆盖什么及其限制，见[被阻止的站点](https://docs.grok.com/grok-bot/security/network-and-connectivity#blocked-sites)。

在允许列表模式下，**Apply to MCP servers** 开关出现在目的地名单下方。它默认关闭。开启时，每个已连接应用，包括 GitHub、X 和 Origin 等内置连接器，都必须按它发送请求所用的主机与一个允许的目的地匹配，Bot 到不匹配者的连接会被拒绝。命令服务器不受影响。每个内置连接器需要哪些主机，见 [MCP 服务器与网络策略](https://docs.grok.com/grok-bot/security/network-and-connectivity#connectors-and-the-allowlist)。

在 Enterprise 套餐上可用。

#### 团队设置脚本

在每台团队计算机上运行的安装脚本清单，因此同样的工具到处都有。在 Grok Bot 页面的 **Bot Computers** 下找到 **Team Setup Scripts**。不要把密钥值放在设置脚本中；当脚本需要凭据时，把它存为 [Team Secret](#team-secrets) 并从环境中读取它。成员在应用中看不到这些脚本。清单如何运行，以及安装一个访问私有服务的联网客户端，见[连接私有网络](https://docs.grok.com/grok-bot/private-networks)。只在一个群体的计算机上运行额外的脚本，在[组设置](#group-settings)下添加它们。

在 Enterprise 套餐上可用。

#### 团队密钥

Team Setup 脚本作为环境变量读取的团队范围的值，因此脚本可以持有一个许可证密钥、认证密钥或服务令牌，而值不出现在清单中。在 Grok Bot 页面的 **Team Secrets** 下添加它们：每个密钥是一个环境变量名和一个值。该值加密存储，你保存后仪表盘永远不再显示它。团队管理员，包括未付费的管理员，可以添加、替换或删除它们。

它们如何到达计算机：

* 你的 Team Setup 清单中的每个 Setup Script 和 Check Script，以及组 [Setup Scripts](#group-settings) 中的，都在环境中有团队密钥的情况下运行。按名称引用一个密钥，例如 `"$MY_LICENSE_KEY"`。
* 密钥只存在于脚本的进程环境中。脚本一结束，值就消失，除非脚本把它写到了某处，因此不要在计算机上存储任何你不想让该成员运行的每个 Bot 都能访问的东西。
* 脚本输出在记录之前会检查密钥值，匹配项会被涂改（redacted）。
* 计算机只在其 Team Setup 恰好来自一个团队时接收密钥。计算机应用来自两个或更多团队的设置的成员，不从其中任何一个接收密钥，因为来自不同团队的脚本在那台计算机上共享同一个执行账号。
* 更改，包括轮换的值，在脚本下次运行时生效：计算机启动时、定期刷新时，或你重新创建它时。见[推广到已有计算机](https://docs.grok.com/grok-bot/private-networks#roll-out-to-existing-computers)。

限制：每个团队最多 100 个密钥，每个值最多 32 KB，总共最多 96 KB。名称必须是有效的环境变量名，计算机运行时保留的名称，例如 `PATH`、`HOME`，以及任何以 `SAND_` 或 `LD_` 开头的名称，在你保存时会被拒绝。Team Secrets 供你控制的脚本使用。它们不直接让 Bot 能用一个值，它们与[成员存储在 Bot 上的密钥](https://docs.grok.com/grok-bot/vault)是分开的。它们不能通过 Admin API 获得。

在 Enterprise 套餐上可用。

#### 允许在 Bot 计算机上使用 sudo

让 Bot 在其自己的计算机上以 root 运行命令。该开关在 Grok Bot 页面的 **Bot Computers** 下，默认开启。已有的计算机在重启后接受更改。

在 Enterprise 套餐上可用。

#### 管理成员计算机与数据

让管理员一次重新创建、终止或永久删除许多成员的计算机，或删除他们的全部 Grok Bot 数据，并为每位成员给出一个结果。在 Grok Bot 页面的 **Security & Compliance** 下找到它。**Recreate** 把成员移到最新的镜像和 Team Setup Scripts，同时保留他们的 Bot、文件和登录信息。**Terminate** 结束成员当前的工作并保留持久磁盘；成员的下一次会话在它上面启动一台新的计算机。**Delete** 移除计算机及其存储的文件，成员的下一次会话启动一台空计算机。要自动删除不活跃的计算机，使用[计算机保留期](#data-retention)。这些都不移除访问权限：要做到这一点，把成员从团队中移除或为他们的组关闭 Grok Bot，并在你的身份提供方中撤销他们的会话。见[管理 Grok Bot 计算机](https://docs.grok.com/grok-bot/computers)。

在 Enterprise 套餐上可用。

### 日志与审计

记录什么，以及它去哪里。

#### 操作记录

记录 Bot 做了什么：每个工具调用及其如何结束、允许或拒绝它的决定（Auto-review、钩子或成员）、连接器（MCP）工具调用、shell 命令、浏览器导航和下载、计算机使用会话、文件传输、Bot 发送的消息、例程运行、护栏干预、它读取的技能，以及它交给子智能体或云智能体的工作。事件是元数据，在存储或导出之前净化。Shell 命令会清除密钥；浏览器导航把每个页面保留为带标题的 `scheme://host/path`，但去掉查询字符串和凭据；浏览器下载以同样的方式保留 URL，带下载的状态和字节数，但不带文件保存所用的名称或路径；计算机使用会话记录操作和截图计数以及会话时长，不带截图、点击或输入的文本；每个其他事件携带 id、结果和时长，永远不带工具参数、文件路径或消息内容。该开关在 Grok Bot 页面上，默认关闭。记录的事件不出现在 Audit Log 页面上。要在你自己的收集器中接收它们，配置 [OpenTelemetry Export](https://docs.grok.com/build/agents-window/enterprise/opentelemetry-export)，它交付每个标有 `cursor.surface=grok_bot` 的事件；[Wire Reference](https://docs.grok.com/build/agents-window/enterprise/opentelemetry-export/wire#shared-grok_bot-attributes) 列出每个事件和属性。保留细节在[日志与审计](https://docs.grok.com/grok-bot/security/logging-and-audit)上。

在 Enterprise 套餐上可用。

#### 审计日志

管理员、安全和认证事件，加上 Grok Bot 控制平面事件：Bot 创建、成员访问更改、Team Setup 清单、MCP 认证、Slack 账号关联和例程。每行指明行事的应用，因此你可以把日志筛选到 Grok Bot。在 [Audit Log 页面](https://grok.com/dashboard/audit-logs)查看它们，或把它们流式传输到你的 SIEM；见[审计日志](https://docs.grok.com/build/agents-window/enterprise/compliance-and-monitoring#audit-logs)。Bot 采取的操作，使用[操作记录](#action-recording)。

在 Enterprise 套餐上可用。

#### OpenTelemetry 导出

把 Grok Build 用量指标和日志，包括记录的 Grok Bot 操作，流式传输到你运行的收集器。它是 Action Recording 事件的客户路径。在 **Team Settings → OpenTelemetry Export** 下配置它。端点要求和事件模式在 [OpenTelemetry Export](https://docs.grok.com/build/agents-window/enterprise/opentelemetry-export) 上。

在 Enterprise 套餐上可用。

#### 数据保留

Grok Bot 数据一旦超过你选择的期限，就自动删除它。在 Grok Bot 页面的 **Data Retention** 下找到这些设置。每一项默认关闭。

| 设置 | 它删除什么 | 期限 |
| --- | --- | --- |
| **Retention Period for Bots** | 在该期限内无人发过消息的 Bot，及其对话、记忆、技能和例程。Bot 的所有者在删除前 30 天收到一封邮件，在该窗口内发一条消息会保留该 Bot。 | 60 至 365 天 |
| **Retention Period for Computers** | 一位成员的计算机及其文件，一旦在该期限内无人向其任何 Bot 发过消息。见[自动删除不活跃的计算机](https://docs.grok.com/grok-bot/computers#delete-inactive-computers-automatically)。 | 30 至 365 天 |
| **Retention Period for Messages** | 每天删除超过该期限的 Bot 消息和附件。不通知任何人。 | 30 至 365 天 |

开启一项设置或缩短其期限会先要求你确认。删除的数据无法恢复。每个更改和删除都记录在 [Audit Log](https://grok.com/dashboard/audit-logs) 中。

在 Enterprise 套餐上可用。

### 组设置

上面的控制设置团队范围的基线。要为一个群体放宽该基线，从 [Members > Groups](https://cursor.com/dashboard/members?subtab=groups) 打开一个你团队拥有的组，使用它的 **Grok Bot** 标签页。除网络策略外，组设置只放宽：一个组可以授予其成员比团队允许的更多，永远不能更少，一个属于几个组的成员得到最宽松的结果。这与[组模型访问](https://docs.grok.com/build/agents-window/enterprise/model-and-integration-management#how-team-and-group-model-access-combine)是同一条规则。留在团队值的组控制不改变任何东西，因此在 Grok Bot 页面上收紧控制、按组放宽它们。

该标签页有四个部分：

* **Bot Capabilities。**当团队把它们关闭或设得更严格时，为组成员允许 [Cloud Agents](#cloud-agents)、[Agent Email](#agent-email) 或[允许本地出口路由](#allow-local-egress-routing)，或提高[在本地计算机上执行](#execution-on-local-computer)的上限。对于 Auto-review，**Don't enforce for this group** 解除团队的[强制 Auto-review](#enforce-auto-review)锁定，使组成员可以关闭 Auto-review，组 Auto-review 规则与团队的 [Auto-review 规则](#auto-review-rules)结合，规则冲突时 **Ask first** 获胜。
* **Network。**该组自己的网络策略，如[网络控制](#network-controls)下所述。它为组成员取代团队策略，无论更宽松还是更严格，一个属于几个组的成员得到最严格的一个。锁定的团队策略适用于每个人。**Apply to MCP servers** 只在团队的 Grok Bot 页面上设置；一个组继承它，不能关闭它。被阻止的站点则累加：选择 **Team Policy, Except These Sites**，在团队策略之上为组成员阻止更多站点。团队阻止的站点对组成员保持阻止，无论该组设置什么，组阻止的站点即使在团队策略锁定时也保持阻止。
* **Group Rules。**该组的 Bot 的规则，与[团队规则](#team-rules)结合。成员不能关闭它们。
* **Setup Scripts。**在组成员的计算机上与 [Team Setup Scripts](#team-setup-scripts) 一起运行的清单。它们使用同样的结构、以同样的方式运行，同样的无密钥规则适用，它们读取与团队清单同样的 [Team Secrets](#team-secrets)；没有组级密钥。见 [Team Setup 如何运行你的脚本](https://docs.grok.com/grok-bot/private-networks#how-team-setup-runs-your-scripts)。

组设置适用于你团队拥有的组，无论你手动管理成员资格还是通过 [SCIM](https://docs.grok.com/build/agents-window/account/teams/scim#directory-groups) 同步它。它们与 [Organization Groups](https://docs.grok.com/build/agents-window/enterprise/organization-groups) 分开。要控制谁能使用 Grok Bot，改用 Grok Bot 页面上的 **Manage Group Access**；见[为你的团队启用 Grok Bot](#enabling-grok-bot-for-your-team)。

在 Enterprise 套餐上可用。

## Admin API

通过 [Admin API](https://docs.grok.com/build/agents-window/account/teams/admin-api#grok-bot) 启用 Grok Bot 并管理能力、Enforce Auto-Review、组访问、网络策略、团队规则和设置脚本。[Team Secrets](#team-secrets) 只从仪表盘管理。

要从脚本重新创建、终止或删除成员的计算机，或删除他们的全部 Grok Bot 数据，使用 [Organization API](https://docs.grok.com/build/agents-window/account/organizations/organization-admin-api#grok-bot-computers)。它需要一个带 `admin:*` 范围的 Organization API 密钥，因为一台计算机服务于成员所属的每个团队。

## 安全

安全模型、网络策略、批准与 Auto Review、身份、日志、数据处理、认证和常见评审问题在 [Grok Bot 安全](https://docs.grok.com/grok-bot/security)上。要让你自己的 AI 安全服务器检查每个模型请求，见 [Grok Bot 推理钩子](https://docs.grok.com/grok-bot/inference-hooks)。

## 推荐配置

对于注重安全的部署，这是推荐的基线。

对于管理员：

1. 配置 Network Controls。仅限 Enterprise。没有策略的团队默认允许全部。自助式 Teams 不能设置它。如果你选择一种允许列表模式并希望它也覆盖已连接应用，把你的连接器使用的主机（例如 `api.github.com`、`api.x.com`、`api.origin.cursor.com`）添加到名单中，然后开启 **Apply to MCP servers**；在你这样做之前它关闭。见 [Grok Bot 安全](https://docs.grok.com/grok-bot/security/network-and-connectivity#network-access)。
2. 在启用 Grok Bot 之前在 Teams Marketplace 中审计连接器策略。任何允许的连接器对成员运行的每个 Bot 都可用。
3. 在你依赖团队规则之前开启 Enforce Auto-review。仅限 Enterprise。成员可以在其上添加更严格的个人规则，规则冲突时 **Ask first** 获胜。
4. 把 Execution on Local Computer 设为 **Never allow**，除非 Bot 需要在成员机器上行事。默认值把选择留给每位成员。
5. 如果你不需要委派，禁用 Cloud Agent 生成。
6. 保持公开模板共享关闭，除非成员应在团队之外发布 Bot 模板。
7. 如果 Team Bot 应在队友可以使用它们之前经过审核，把 Bot sharing 设为 **Admins only**。Team Bot 把其所有者的应用、密钥和文件带入每位队友的聊天。
8. 保持 Allow Shared Logins 关闭，除非 Team Bot 应为使用它的每个人通过一个 Manager 的账号行事。
9. 添加团队 Auto-review 规则。仅限 Enterprise。涵盖应始终先询问或可以自动进行的操作。生产部署、外部邮件、付款和接受法律条款是很好的 **Ask first** 例子。保持自动规则狭窄。
10. 通过你的身份提供方把登录限制在受管设备上。Grok Bot 登录使用你的 SSO，因此感知设备的登录策略适用于它。这限制登录，不限制托管计算机本身。

对于成员：

1. 永远不要把凭据粘贴到聊天中。掩码的密钥请求是受支持的路径。
2. 对于涉及账号、金钱或共享资源的操作，优先选择 **Allow once** 而不是 **Always allow**。
3. 让 Bot 的浏览器登录与任务规模相称的账号，并让它退出它不再需要的账号。在源系统支持的地方使用有范围的服务账号。
4. 以只读任务和草稿输出开始新角色，把发送、发布、购买、删除和生产更改放在批准之后。
5. 定期审查已连接应用和活跃的例程，当例程的源系统变化时暂停它。

## FAQ

### 我能为我的团队开启或关闭 Grok Bot 吗？

组织范围的 **Enable Grok Bot** 开关仅限 Enterprise。它位于仪表盘的 Grok Bot 页面上。自助式 Teams 没有这个开关。禁用会阻止成员，但不删除他们的计算机。

### 我能通过 Admin API 管理 Grok Bot 吗？

能。使用 [Admin API](https://docs.grok.com/build/agents-window/account/teams/admin-api#grok-bot)。

### 我能设置 Grok Bot 支出上限吗？

单独的 Grok Bot 支出上限今天不可用。账号级的按需控制适用，按产品的拆分在仪表盘用量页面上。

### 为什么成员看到一个应用被团队管理员禁用？

你的团队的连接器策略阻止该服务器。在 **Teams Marketplace** 中启用它，如果你使用 MCP 允许列表，把它的服务器 URL 添加到其中，并让成员重启应用。如果一个允许的应用对普通成员仍以供应商侧权限错误失败，检查提供方的要求；一些供应商把他们的 MCP 端点限制在他们自己的管理员。见[连接应用](https://docs.grok.com/grok-bot/computer-and-apps#connect-an-app)。

### 成员如何请求访问？

成员可以从应用发送请求。在管理员尚未完成设置的共享池 Enterprise 团队上，成员改为看到一条团队设置消息。下一步是管理员使用仅限 Enterprise 的启用开关。自助式 Teams 不使用该开关。

### 我能看到我的团队用 Grok Bot 做什么样的工作吗？

能，在所有 Enterprise 团队上。Analytics 仪表盘的 Conversation Insights 页面有一个 **Grok Bot** 来源，它按工作类型和自动化程度对 Bot 对话分组。见 [Grok Bot Conversation Insights](https://docs.grok.com/build/agents-window/account/teams/analytics#grok-bot-conversation-insights)。

隔离、出口、批准、日志和数据处理问题在 [Grok Bot 安全](https://docs.grok.com/grok-bot/security#faq)上。
