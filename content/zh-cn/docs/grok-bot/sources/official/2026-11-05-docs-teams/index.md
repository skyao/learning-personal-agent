---
title: "文档：面向 Teams 和 Enterprise 的 Grok Bot"
linkTitle: "文档：Teams 与 Enterprise"
date: 2026-11-05
originalTitle: "Grok Bot for Teams and Enterprise"
sourceUrl: "https://docs.grok.com/grok-bot/teams-and-enterprises"
altUrls: ["https://cursor.com/docs/grok-bot/teams", "https://docs.x.ai/grok-bot/teams-and-enterprises"]
author: "未署名"
publisher: "SpaceXSI（Grok Bot 文档，docs.grok.com）"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-01
updatedAt: 2026-12-01
dateNote: "文档不标日期，取收集日期；2026-11-10 发现原文更新，按新版覆盖原文存档：新增管理员的「Bot sharing」设置（Everyone / Admins only）、Slack 中未关联账号的成员使用共享 Bot 及其用量归属等内容；2026-11-28 发现原文更新：Shared Bots 改称 Team Bots，新增 Microsoft Teams 开关；本地出口路由分 Always on / Members decide / Always off 三种；网络控制新增 Allow All Sites Except These（至多 50 站点）；2026-12-01 发现原文更新：Action Recording 增加浏览器下载记录（保留 URL、状态与字节数，不含保存的文件名与路径）；管理控制开头改为按 Admin controls 一节逐项说明；多处标题改句首大写，Cursor dashboard 改称 dashboard，Plans and billing 改为指向 FAQ 的 How much does Grok Bot cost?"
tags: [安全, 开放与价格, 运行环境, 商业与规模]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：2026-11 起 cursor.com 的 Grok Bot 文档地址 308 跳转到 docs.x.ai 的同名页，2026-11-28 起改按 docs.x.ai 的 Markdown 版本存档，2026-11-30 起 docs.x.ai 301 跳转到 docs.grok.com，改按 docs.grok.com 的 Markdown 版本存档，去掉了文首的分组标签和文末的相关页面列表。以下为首次收录时的说明：Grok Bot 的产品文档与帮助页由 Cursor 托管（Cursor 于 2026-08-14 并入 SpaceXSI）。直接下载；去掉了文末的相关页面列表与反馈按钮；折叠式 FAQ 的问题文字原在按钮中，抽取时已保留。原文全文存于本目录的 original.md，网站上不显示，已翻译。2026-12-01 发现原文更新：Action Recording 增加浏览器下载记录；管理控制开头改为按 Admin controls 一节逐项说明。

**内容摘要**：这是管理员部署指南。Teams 套餐默认开启且无法关闭，Enterprise 由管理员开启，并可用「Manage Group Access」限定用户组；Privacy Mode (Legacy) 会完全阻止 Grok Bot。架构上，Grok Bot 是在每用户一个 Firecracker microVM 中运行的计算机使用智能体，桌面和移动端只是聊天、审核与审批的瘦客户端。管理控制涵盖云端智能体委派、模板公开分享、Bot sharing（Everyone 或 Admins only）、Team Bot 的 Microsoft Teams 接入、Agent Email、连接器策略、本地执行上限，以及 Enterprise 专有的网络控制（四种模式，含最多 50 个站点的屏蔽名单）、本地出口路由（Always on、Members decide、Always off）、Team Setup Scripts、Team Secrets、强制 Auto-review、Action Recording（含浏览器下载记录：保留 URL、状态与字节数，不含保存的文件名与路径）、审计日志、OpenTelemetry 导出、数据保留（Bot 60 至 365 天、计算机与消息 30 至 365 天）和成员计算机管理。用户组设置只放宽、不收紧（网络策略除外）；文末给出推荐的安全基线配置，并说明目前没有单独的 Grok Bot 支出上限。

**保留理由**：汇总了团队与企业版各控制项的归属与默认值，并给出推荐配置，是对照看 Teams 与 Enterprise 能力差异的主要资料。

---

Grok Bot 面向团队与企业

Grok Bot 为团队中的每个人提供可随时待命的 Bot，处理日常工作：研究、运营、文档、浏览和自动化。本页面面向为团队和组织部署 Grok Bot 的管理员。安全审核人员应先阅读 [Grok Bot 安全](https://docs.grok.com/grok-bot/security)和 [Grok Bot 安全常见问题](https://docs.grok.com/grok-bot/security-faq)。想了解审批模式的成员也应先从那里读起。

## 可用性

| 套餐 | 访问方式 |
| --- | --- |
| 个人版 | 包含在每个付费 Cursor 套餐中，或通过个人的 SuperGrok 链接，或通过自助式 Grok Business 套餐的一个席位 |
| Teams | 已包含；每位成员都可使用，用量按席位额度计算 |
| Enterprise | 从[仪表盘](https://grok.com/dashboard/grok-bot)为团队启用 Grok Bot |

这张表说的是产品访问权限，不是管理员控制项清单。Teams 套餐包含 Grok Bot。部分设置仅限 Enterprise，自助式 Teams 不显示。[管理控制](https://docs.grok.com/grok-bot/teams-and-enterprises#admin-controls)中标明了每一项。

哪些套餐包含 Grok Bot、用量如何计算，见 [Grok Bot 要多少钱？](https://docs.grok.com/grok-bot/faq#how-much-does-grok-bot-cost)。

## 为团队启用 Grok Bot

在 Teams 套餐中，Grok Bot 默认开启，每位成员无需管理员操作即可使用。处于[隐私模式（旧版）(Privacy Mode (Legacy))](https://docs.grok.com/grok-bot/teams-and-enterprises#before-you-roll-out)或[旧版按请求计费套餐](/build/agents-window/models-and-pricing#legacy-request-based-pricing)的团队除外，Grok Bot 对这些团队保持关闭。没有开关可以把它关掉。

在 Enterprise 套餐中，管理员从[仪表盘中的 Grok Bot](https://grok.com/dashboard/grok-bot)开启。开启后，可以让所有团队成员使用，或用**管理组访问权限（Manage Group Access）**限定到特定[组](https://cursor.com/dashboard/members?subtab=groups)。关闭 Grok Bot 会阻止所有成员使用，但不会删除他们的计算机。

两种套餐的管理员都可以用 Grok Bot 页面上的**邀请团队（Invite Team）**拉成员进来。团队中已有的 Cursor 用户会收到一封带下载链接的邮件。新用户会收到加入 Cursor 团队的邀请（通过邮件或邀请链接），其中也会指向 Grok Bot。通过 SCIM 管理成员的团队只会看到针对已有用户的选项。

要自行在受管设备上安装桌面应用并规划更新，见[在组织内部署 Grok Bot](https://docs.grok.com/grok-bot/deployment)。

## 部署前准备

* 退出隐私模式（旧版）。该设置会完全阻止 Grok Bot，在启用前系统会提示你更改它。在团队设置中检查隐私设置。
* 为共享出口地址做好规划。如果公司按源 IP 限制服务，见[静态出口 IP](https://docs.grok.com/grok-bot/security#static-egress-ips)。
* 清理网关（译注：原文为 "Clear your gateway"，此处指确保网关放行相关流量）。如果成员设备位于 Zscaler 或其他执行 TLS 检查的代理之后，请放行 Cursor 的域名，包括嵌套的 `*.*.cursorvm.com` 模式，并在成员连接前将其排除在检查之外。见[配置执行 TLS 检查的代理](https://docs.grok.com/grok-bot/proxies)。
* 决定成员如何从计算机登录公司工具。见[身份与登录](https://docs.grok.com/grok-bot/security#identity-and-sign-ins)。
* 检查 Grok Bot 继承的策略：所有套餐上的团队规则和连接器策略，以及 Enterprise 上的团队自动审核规则和 MCP 允许名单。

## 架构

### Grok Bot 是如何构建的

Grok Bot 是一种计算机使用智能体（computer-use agent），可操作应用、浏览器和开发环境。它运行在 Cursor 的云端，每个用户的工作都在一台专用的云端计算机上执行。桌面应用和移动应用只是用于聊天、审核与审批的瘦客户端。

安全模型建立在四项原则之上：

* 按用户隔离。每位用户的工作都在专用的 Firecracker 微虚拟机（microVM）中运行，这是一种微虚拟机，与其他用户之间有硬件级隔离。
* 默认无访问权限。Bot 只能使用用户或团队授予它的账号和已连接应用。
* 人工审批关卡。敏感操作需要用户批准，由一个名为自动审核（Auto Review）的独立审核模型评估。
* 管理控制。团队管理员可以设置团队规则、云端智能体委派、模板分享和本地执行上限。网络控制、团队安装脚本、团队密钥、本地出口路由、允许在 Bot 计算机上使用 sudo、操作记录、强制自动审核、自动审核规则和组织级启用开关仅限 Enterprise。

各部分组合起来是这样的：

1. 本地机器。聊天、审核与审批在成员的设备上进行。工作在托管计算机上运行。可选的[本地执行](https://docs.grok.com/grok-bot/security#local-execution)默认需要对每条命令逐一批准，也可以关闭。
2. 环境。每位用户一台持久的 Firecracker 微虚拟机。每位用户运行的所有 Bot 共用这台计算机。管理员在[仪表盘](https://grok.com/dashboard/grok-bot)的 Grok Bot 页面管理 Grok Bot，成员看不到该页面。各设置与套餐要求见[管理控制](https://docs.grok.com/grok-bot/teams-and-enterprises#admin-controls)。
3. Bot。在托管计算机内使用 Shell、浏览器和计算机。Bot 默认没有任何访问权限，只使用成员为其登录的账号行事。它从成员的保险库（Vault）、已连接的密码管理器或安全表单（Secure Form）中填写登录信息和卡号，而看不到这些值本身，并把单点登录和通行密钥等步骤交给成员处理。
4. 已连接应用。团队的 Cursor MCP（模型上下文协议，Model Context Protocol）策略完整适用，允许或阻止每个连接器。OAuth 令牌保留在 Cursor 的连接器后端，Bot 调用工具时不会收到这些令牌。
5. 云端智能体。Grok Bot 可以把编码任务委派给受现有[云端智能体](/build/agents-window/cloud-agent)控制的另外的计算机。管理员可以禁用委派生成。
6. 模型与数据。Grok Bot 管理模型选择。启用隐私模式后，客户数据不用于训练；Cursor 在其服务器上强制执行这一点，当该设置无法验证时，系统默认不训练。

### 用户如何隔离

每位用户都有一台硬件级隔离的专用计算机，一位用户无法访问另一位用户的计算机。每台计算机都是一台 Firecracker 微虚拟机，有自己的内核、内存和虚拟设备。

在同一用户内部，边界有所不同：该用户的所有 Bot 共用一台计算机，Bot 之间隔离的是个性与工作区，而不是算力。应把计算机上的登录信息或文件视为该用户运行的每个 Bot 都能接触到，不再需要的账号应从浏览器中退出，工作完成后删除敏感的临时文件。当某项工作负载需要自己的计算机和凭证集时，为它单独设一个 Cursor 用户。

[团队 Bot](https://docs.grok.com/grok-bot/team-bots)是「一个用户一个 Bot」的例外。Bot 分为个人 Bot 与共享 Bot：成员与团队所有人，或与特定人员和组，共享一台云端托管的 Bot，这些成员可以与它聊天。每位成员的聊天都是私密的，包括对 Bot 的所有者和 Bot 的管理员（Managers）也是如此。在成员自己的聊天或 Slack 私信中，Bot 通常在该成员的计算机上工作，在询问后使用该成员已连接的账号，并使用该成员的 Grok Bot 用量。在 Slack 频道、讨论串、群组私信和群聊中，团队 Bot 使用自己的一台计算机。所有者或管理员添加到团队 Bot 的密钥、应用和文件，在每位队友的聊天中都可用。

## 管理控制

大多数 Grok Bot 设置位于[仪表盘](https://grok.com/dashboard/grok-bot)的 Grok Bot 页面上，只有管理员能看到。少数位于团队设置、团队市场或身份提供方中。部分控制仅限 [Enterprise 套餐](/build/agents-window/enterprise)，其余在 Teams 与 Enterprise 上都可用。Enterprise 团队还可以从某个组的 Grok Bot 标签页放宽其中几项控制，针对一个群体适用；见[组设置](https://docs.grok.com/grok-bot/teams-and-enterprises#group-settings)。

### 访问与身份

谁可以使用 Grok Bot，以及如何配置成员。

#### 启用 Grok Bot

Grok Bot 页面上的组织级开关，旁边是**管理组访问权限**。开启时会打开一个设置弹窗，涵盖隐私模式、计费和模型可用性；在云端智能体关闭时建议开启，并请你接受 Grok Bot 条款。关闭会阻止所有成员使用，但不会删除他们的计算机。见[为团队启用 Grok Bot](https://docs.grok.com/grok-bot/teams-and-enterprises#enabling-grok-bot-for-your-team)。

仅限 Enterprise 套餐。

#### SCIM

通过身份提供方进行 SCIM 2.0 配置与取消配置。成员使用 Cursor 账号登录 Grok Bot，因此现有的 [SCIM](/build/agents-window/account/teams/scim) 与 SSO 设置可沿用。Okta 与 Entra ID 的步骤，包括计算机浏览器的应用分配与登录规则，见[配置身份与访问](https://docs.grok.com/grok-bot/identity-and-access)。

仅限 Enterprise 套餐。

#### 团队图标

Grok Bot 为整个团队显示的图片，例如成员与所有人共享 Bot 时。管理员在团队设置的**团队资料（Team Profile）**部分上传、更换或删除。使用 PNG、JPEG 或 WebP，最大 2 MB。

### 智能体能力

Bot 可以代表成员做什么。每项控制适用于每位成员的所有 Bot。

#### 云端智能体

允许或阻止 Bot 把编码任务委派给 Cursor [云端智能体](/build/agents-window/cloud-agent)。开关在 Grok Bot 页面上，适用于整个团队，默认开启。委派的工作在受现有云端智能体控制的另外的计算机上运行。当团队不需要委派时，把它关掉。

#### 公开模板分享

控制成员是否可以在团队之外发布 Bot 模板。关闭后分享仅限团队内，Cursor 在其服务器上强制执行该策略，包括已经公开的模板。Enterprise 团队默认关闭公开分享，其他团队默认允许。共享模板包含什么，见[分享 Bot](https://docs.grok.com/grok-bot/bots#share-a-bot)。

#### Bot 分享

控制谁可以与队友分享 Bot。在 Grok Bot 页面的**分享（Sharing）**下找到 **Bot 分享（Bot sharing）**，选择**所有人（Everyone）**或**仅管理员（Admins only）**。**所有人**是默认值。选择**仅管理员**后，成员会看到**只有团队管理员可以分享 Bot（Only team admins can share Bots）**，**分享（Share）**控件对他们禁用；Cursor 在其服务器上强制执行。已经分享的 Bot 保持分享状态，管理员在**管理 Bot（Manage Bots）**中设置的访问权限仍然适用。见[谁可以做什么](https://docs.grok.com/grok-bot/team-bots#who-can-do-what)

#### 允许共享登录

允许团队 Bot 的管理员分享自己的应用登录信息，作为共享连接器。在 Grok Bot 页面的**分享**下找到**允许共享登录（Allow Shared Logins）**。默认关闭。开启后，使用该 Bot 的每个人都通过该管理员的账号操作，包括 Bot 所做的更改。关闭后，管理员会看到**管理员已关闭与 Bot 共享登录（Your admin has turned off sharing logins with Bots）**。见[与团队共享一个账号](https://docs.grok.com/grok-bot/create-a-team-bot#share-one-account-with-the-team)

#### Slack 工作区访问

允许 Slack 工作区中不在团队内的成员在 Slack 中使用团队 Bot，无需关联账号。适用于与组织共享的 Bot，或与团队共享的 Bot（当该团队是组织的唯一团队或不属于任何组织时）。他们的回复使用团队的用量。Slack 访客与 Slack Connect 频道一律不包括在内。在 Grok Bot 页面的**分享**下找到 **Slack 工作区访问（Slack Workspace Access）**。默认开启。在组织中，组织管理员为每个团队设置。此设置在到达你的团队时显示。见[把团队 Bot 添加到 Slack](https://docs.grok.com/grok-bot/create-a-team-bot#add-it-to-slack)

#### 管理 Bot

列出团队中的每个 Bot。在 Grok Bot 页面**共享 Bot（Shared Bots）**下打开**管理 Bot**，按分享情况或按所有者筛选列表。**访问权限（Access）**列显示每个[团队 Bot](https://docs.grok.com/grok-bot/team-bots)可供谁使用，例如整个团队、特定人员或组，或仅其所有者。点击可更改访问对象。在 Bot 的**自动添加（Auto-add）**列中，选择**整个团队（All team）**或一个或多个组，把 Bot 添加到这些成员的侧边栏，或清空该项。自动添加仅适用于有访问权限的组。通过这种方式获得 Bot 的成员无法把它从侧边栏隐藏。管理员可以在这里删除任何 Bot。未分享的 Bot 显示**未分享（Not shared）**：管理员无法打开它，但可以删除它。删除 Bot 会为所有使用它的人移除该 Bot 及其 Slack 应用，且无法撤销。组在「成员与组」页面管理。

#### Microsoft Teams

让团队的团队 Bot 加入 Microsoft Teams。在 Grok Bot 页面**共享 Bot**下，在**启用 Microsoft Teams（Enable Microsoft Teams）**旁边选择**启用（Enable）**，并使用 Microsoft Teams 管理员或全局管理员账号登录。之后该行会显示你的组织已启用 Microsoft Teams，**撤销（Revoke）**可将其关闭。只有团队管理员可以启用。Microsoft Teams 管理员仍需在 Teams 管理中心逐个批准 Bot。**管理 Microsoft Teams 账号（Manage Microsoft Teams accounts）**列出已关联 Microsoft Teams 账号的成员，并可取消关联。见[在 Microsoft Teams 中使用 Grok Bot](https://docs.grok.com/grok-bot/microsoft-teams)。

#### 会议

控制成员的 Bot 是否可以加入 Google Meet、Zoom 和 Microsoft Teams 通话、转录并汇报。**会议（Meetings）**开关在 Grok Bot 页面的**Bot 功能（Bot Capabilities）**下。会议功能适用于 Team、Enterprise、Ultra 和 Super 套餐。Enterprise 管理员可以在这里开启会议。关闭后，Bot 无法加入或读取会议。团队 Bot 只有在其所在团队允许会议时才会加入会议。见[把 Bot 添加到会议中](https://docs.grok.com/grok-bot/meetings)。

#### 页面分享

控制成员可以在团队内如何分享[页面](https://docs.grok.com/grok-bot/files-and-results#pages)。在 Grok Bot 页面的**分享**下找到**页面分享（Page sharing）**，选择**团队内任何人（Anyone on the team）**、**指定队友（Specific teammates）**或**关闭（Off）**。**团队内任何人**是默认值。收紧后，已经分享的页面保持分享状态。该控件在页面功能到达你的团队时出现。

#### 智能体邮箱

允许成员领取一个 `mail.grokbot.com` 地址，供其 Bot 读取和发送邮件。开关在 Grok Bot 页面的**Bot 功能**下，默认关闭；开启前成员没有邮件工具。当成员在聊天中要求发送邮件时，邮件在自动审核允许或成员批准后发送一次。Bot 自行撰写的邮件，包括来自例程的邮件，会以草稿形式等待，直到成员按下**发送（Send）**。新闻通讯和首次联系邮件包含退订链接，收到的邮件只通过成员设置的例程起作用。关闭后会移除 Bot 的邮件工具并停止邮件例程；已有地址继续接收邮件。见[为 Bot 配一个邮箱地址](https://docs.grok.com/grok-bot/computer-and-apps#give-your-bots-an-email-address)。

#### 连接器策略

Grok Bot 继承团队的 Cursor 连接器策略。没有单独的 Grok Bot 连接器列表，成员在 Grok Bot 的**连接应用（Connect apps）**下找到允许的连接器。在仪表盘的[插件与 MCP 页面](https://grok.com/dashboard/plugins)上，从团队市场设置成员可以使用的服务器，而不是在 Grok Bot 页面上。MCP 允许名单仅限 Enterprise；见 [MCP 服务器信任管理](/build/agents-window/enterprise/model-and-integration-management#mcp-server-trust-management)。任何允许的连接器都可供成员运行的每个 Bot 使用，被阻止的连接器显示为**已被团队管理员禁用（Disabled by team admin）**。向成员推送连接器（无论强制还是默认开启）不可用。如果团队使用允许名单网络策略，并希望远程 MCP 服务器遵守同一名单，请在**网络（Network）**下开启**应用于 MCP 服务器（Apply to MCP servers）**；默认关闭。见 [MCP 服务器与网络策略](https://docs.grok.com/grok-bot/security#mcp-servers-and-the-network-policy)。

#### 在本地计算机上执行

限制 Bot 通过桌面应用在成员自己的机器上可以做什么：打开文件和运行任务。在 Grok Bot 页面上选择**始终允许（Always allow）**、**每次询问（Ask every time）**或**从不允许（Never allow）**。**始终允许**是默认值，把选择留给每位成员，成员自己的设置默认为每次任务前询问。**每次询问**会让每次本地任务都请求批准，**从不允许**则为整个团队关闭本地执行。当成员自己的设置比团队的更严格时，仍以成员的为准。除非 Bot 有明确理由要在成员机器上工作，否则请选择**从不允许**。见[本地执行](https://docs.grok.com/grok-bot/security#local-execution)。

#### 允许本地出口路由

设置 Grok Bot 的网络流量是否经过每位成员自己的计算机。在 Grok Bot 页面**Bot 计算机（Bot Computers）**下的**本地出口路由（Local Egress Routing）**中选择一种模式：

* **始终开启（Always on）**要求路由。成员无法关闭。当成员的计算机均未连接时，Grok Bot 会拒绝它本应路由的站点，不会改用云端。仍在使用旧版 Grok Bot 桌面应用的成员，在更新前保留自己的选择。
* **由成员决定（Members decide）**是默认值，允许每位成员在 Grok Bot 中自行选择。
* **始终关闭（Always off）**阻止路由。即使成员的桌面设置已开启，服务器也会停止通过成员的计算机路由。

更改适用于新的连接。当你把**始终关闭**改回**由成员决定**时，每位成员此前的选择会重新生效。当团队使用**始终关闭**时，一个组可以为其成员允许路由。见[组设置](https://docs.grok.com/grok-bot/teams-and-enterprises#group-settings)和[通过桌面路由流量](https://docs.grok.com/grok-bot/settings-and-notifications#route-traffic-through-your-desktop)。

仅限 Enterprise 套餐。

### 规则与审批

Bot 遵循的指引，以及阻止操作与模型请求的审核层。

#### 团队规则

每位成员的 Bot 都遵循的规则。从 Grok Bot 页面添加，并将每条规则限定于 Cursor、Grok Bot 或两者。应用于 Grok Bot 的规则始终是必需的，成员无法将其关闭。规则要简短、少量，例如「绝不把公司数据移到个人账号」。规则用于指引 Bot；审批行为请使用[自动审核规则](https://docs.grok.com/grok-bot/teams-and-enterprises#auto-review-rules)。只属于某一群体的指引，在[组设置](https://docs.grok.com/grok-bot/teams-and-enterprises#group-settings)下添加组规则。

#### 强制自动审核

防止成员关闭自动审核。开关在 Grok Bot 页面上，默认关闭。开启后，Bot 在运行前始终检查有风险的操作，并在需要时请求批准。这包括无人能回应审批的聊天中的团队 Bot，否则它们会在没有自动审核的情况下运行。在依赖团队自动审核规则之前先开启它。一个组可以用**不对该组强制执行（Don't enforce for this group）**为自己的成员解除锁定；见[组设置](https://docs.grok.com/grok-bot/teams-and-enterprises#group-settings)。

仅限 Enterprise 套餐。

#### 自动审核规则

适用于每位成员的 Bot 的团队级**先询问（Ask first）**和**自动允许（Allow automatically）**规则，叠加在成员自己的规则之上。在 Grok Bot 页面上用**配置规则（Configure Rules）**添加；更改会自动保存。成员可以在**设置 → 通用 → 自动审核（Settings → General → Auto-review）**下看到团队规则，但无法编辑或删除，规则冲突时**先询问**优先。关闭强制执行后，团队规则不再适用。见[审批与自动审核](https://docs.grok.com/grok-bot/security#approvals-and-auto-review)。

仅限 Enterprise 套餐。

#### 推理钩子

把每条 Grok Bot 模型请求签名后发送到组织运行的 AI 安全服务器，或通过安全供应商使用的服务器。你的服务器在模型运行前允许或拒绝请求。从 Grok Bot 页面上的**安全与合规（Security & Compliance）**打开[推理钩子（Inference Hooks）](https://cursor.com/dashboard/bot/inference-hooks)。新配置从影子模式（Shadow mode）开始，在审计日志中记录拒绝，但不阻止成员。推理钩子处于测试阶段，所有 Enterprise 团队都可用。见 [Grok Bot 推理钩子](https://docs.grok.com/grok-bot/inference-hooks)。

仅限 Enterprise 套餐。

### 计算机与网络

团队计算机的设置方式、可以访问什么，以及如何重建或终止它们。

#### 网络控制

限制团队计算机可以到达的目的地。在 Grok Bot 页面的**网络**下找到**Grok Bot 网络访问（Grok Bot Network Access）**。选择**允许所有网络访问（Allow All Network Access）**、**允许除以下站点之外的所有站点（Allow All Sites Except These）**、**默认值 + 团队允许名单（Defaults + Team Allowlist）**或**仅团队允许名单（Team Allowlist Only）**。为允许名单模式列出域名和 IP 范围，或在**屏蔽站点（Blocked Sites）**下列出要屏蔽的站点。目录组可以有自己的策略，锁定后团队策略适用于所有人。没有策略的团队默认为全部允许。模式说明以及新策略如何到达正在运行的计算机，见[网络策略](https://docs.grok.com/grok-bot/security#network-policy)。

**允许除以下站点之外的所有站点**让计算机可以到达除你列出的站点之外的所有地方。每行输入一个主机名，例如 `example.com`，不带协议、端口或路径。每个站点也会屏蔽其子域名。一个团队及其各组总共最多可屏蔽 50 个站点。屏蔽按尽力而为处理，不是安全边界。覆盖范围与限制见[屏蔽站点](https://docs.grok.com/grok-bot/security#blocked-sites)。

在允许名单模式下，目的地列表下方会出现**应用于 MCP 服务器**开关，默认关闭。开启后，每个已连接应用，包括 GitHub、X 和 Origin 等内置连接器，都必须按其发送请求的主机匹配一个允许的目的地，与之不匹配的 Bot 连接会被拒绝。命令服务器不受影响。各内置连接器需要的主机见 [MCP 服务器与网络策略](https://docs.grok.com/grok-bot/security#mcp-servers-and-the-network-policy)。

仅限 Enterprise 套餐。

#### 团队安装脚本

在每台团队计算机上运行的安装脚本清单，让相同的工具处处可用。在 Grok Bot 页面的**Bot 计算机**下找到**团队安装脚本（Team Setup Scripts）**。不要把密钥值放进安装脚本；脚本需要凭证时，把它存为[团队密钥](https://docs.grok.com/grok-bot/teams-and-enterprises#team-secrets)，并从环境中读取。成员在应用中看不到这些脚本。清单如何运行，以及如何安装可到达私有服务的网络客户端，见[连接到私有网络](https://docs.grok.com/grok-bot/private-networks)。只为某一群体的计算机运行额外脚本，在[组设置](https://docs.grok.com/grok-bot/teams-and-enterprises#group-settings)下添加。

仅限 Enterprise 套餐。

#### 团队密钥

团队级的值，供团队安装脚本作为环境变量读取，这样脚本可以持有许可证密钥、认证密钥或服务令牌，而值不会出现在清单中。在 Grok Bot 页面的**团队密钥（Team Secrets）**下添加：每个密钥是一个环境变量名和一个值。Cursor 会加密存储该值，保存后仪表盘不再显示它。团队管理员，包括未付费管理员，都可以添加、替换或删除它们。

它们如何到达计算机：

* 团队安装清单中的每个安装脚本与检查脚本，以及组[安装脚本](https://docs.grok.com/grok-bot/teams-and-enterprises#group-settings)中的脚本，都在带有团队密钥的环境中运行。按名称引用密钥，例如 `"$MY_LICENSE_KEY"`。
* 密钥只存在于脚本的进程环境中。脚本结束后，除非脚本把它写到了别处，否则值就消失了，因此不要在计算机上存储任何你不希望该成员运行的每个 Bot 都能接触到的东西。
* 脚本输出在记录前会检查密钥值，匹配的内容会被隐去。
* 只有当计算机的团队安装来自恰好一个团队时，才会收到密钥。成员的计算机如果应用了来自两个或更多团队的安装，则不会从任何团队收到密钥，因为来自不同团队的脚本共用一个计算机用户。
* 更改，包括轮换后的值，在脚本下次运行时生效：计算机启动时、定期刷新时，或重建计算机时。见[向现有计算机推广](https://docs.grok.com/grok-bot/private-networks#roll-out-to-existing-computers)。

限制：每个团队最多 100 个密钥，每个值最多 32 KB，总共最多 96 KB。名称必须是有效的环境变量名，计算机运行时保留的名称，例如 `PATH`、`HOME` 以及以 `SAND_` 或 `LD_` 开头的名称，保存时会被拒绝。团队密钥用于你控制的脚本。它们不会直接向 Bot 提供值，与[成员存储在 Bot 上的密钥](https://docs.grok.com/grok-bot/vault)不同。它们无法通过管理 API（Admin API）获取。

仅限 Enterprise 套餐。

#### 允许在 Bot 计算机上使用 sudo

允许 Bot 在自己的计算机上以 root 身份运行命令。开关在 Grok Bot 页面的**Bot 计算机**下，默认开启。现有计算机在重启后接受更改。

仅限 Enterprise 套餐。

#### 管理成员计算机与数据

允许管理员一次重建、终止或永久删除多位成员的计算机，或删除他们的全部 Grok Bot 数据，并为每位成员给出结果。在 Grok Bot 页面的**安全与合规**下找到。**重建（Recreate）**会把成员移到最新的镜像和团队安装脚本，同时保留他们的 Bot、文件和登录信息。**终止（Terminate）**结束成员当前的工作并保留持久磁盘；成员的下一次会话会在该磁盘上启动一台新的计算机。**删除（Delete）**移除计算机及其存储的文件，成员的下一次会话会启动一台空计算机。要自动删除不活跃的计算机，使用[计算机保留期](https://docs.grok.com/grok-bot/teams-and-enterprises#data-retention)。这些操作都不会移除访问权限：要做到这一点，请把成员从团队中移除，或为其所在组关闭 Grok Bot，并在身份提供方中撤销其会话。见[管理 Grok Bot 计算机](https://docs.grok.com/grok-bot/computers)。

仅限 Enterprise 套餐。

### 日志与审计

记录了什么，以及记录流向何处。

#### 操作记录

记录 Bot 做了什么：每次工具调用及其结果、允许或拒绝它的决定（自动审核、钩子或成员）、连接器（MCP）工具调用、Shell 命令、浏览器导航与下载、计算机使用会话、文件传输、Bot 发送的消息、例程运行、护栏干预、Bot 阅读的技能，以及交给子智能体或云端智能体的工作。事件是元数据，在存储或导出前经过清理。Shell 命令会清除密钥；浏览器导航按 `scheme://host/path` 形式保留每个页面，带标题，但去掉查询字符串和凭证；浏览器下载以同样方式保留 URL，附带下载状态和字节数，但不含文件保存时用的名称或路径；计算机使用会话记录操作与截图数量及会话时长，不含截图、点击或输入的文本；其他每种事件都带有 ID、结果和时长，绝不包含工具参数、文件路径或消息内容。开关在 Grok Bot 页面上，默认关闭。记录的事件不会出现在审计日志页面上。要在自己的收集器中接收它们，请配置[OpenTelemetry 导出](/build/agents-window/enterprise/opentelemetry-export)，它会把每个事件打上 `cursor.surface=grok_bot` 标签发送；[线路参考](/build/agents-window/enterprise/opentelemetry-export/wire#shared-grok_bot-attributes)列出了每个事件和属性。保留期的细节见[日志与审计](https://docs.grok.com/grok-bot/security#logging-and-audit)。

仅限 Enterprise 套餐。

#### 审计日志

管理员、安全与认证事件，以及 Grok Bot 控制平面事件：Bot 创建、成员访问权限更改、团队安装清单、MCP 认证、Slack 账号关联和例程。每行都标明采取行动的应用，因此可以将日志筛选到 Grok Bot。在[审计日志页面](https://grok.com/dashboard/audit-logs)查看，或流式传输到你的 SIEM；见[审计日志](/build/agents-window/enterprise/compliance-and-monitoring#audit-logs)。Bot 采取的操作请使用[操作记录](https://docs.grok.com/grok-bot/teams-and-enterprises#action-recording)。

仅限 Enterprise 套餐。

#### OpenTelemetry 导出

把 Cursor 的使用指标和日志，包括已记录的 Grok Bot 操作，流式传输到你运行的收集器。这是操作记录事件的客户侧通道。在**团队设置 → OpenTelemetry 导出（Team Settings → OpenTelemetry Export）**下配置。端点要求与事件模式见 [OpenTelemetry 导出](/build/agents-window/enterprise/opentelemetry-export)。

仅限 Enterprise 套餐。

#### 数据保留

在超过你选择的期限后自动删除 Grok Bot 数据。在 Grok Bot 页面的**数据保留（Data Retention）**下找到这些设置，每项默认关闭。

| 设置 | 删除内容 | 期限 |
| --- | --- | --- |
| **Bot 保留期（Retention Period for Bots）** | 在该期限内无人发过消息的 Bot，及其对话、记忆、技能和例程。Bot 的所有者会在删除前 30 天收到邮件，在此期间发消息可保留该 Bot。 | 60 至 365 天 |
| **计算机保留期（Retention Period for Computers）** | 成员的计算机及其文件，在该期限内无人向其任何 Bot 发过消息后。见[自动删除不活跃的计算机](https://docs.grok.com/grok-bot/computers#delete-inactive-computers-automatically)。 | 30 至 365 天 |
| **消息保留期（Retention Period for Messages）** | 超过该期限的 Bot 消息与附件，每天删除。不通知任何人。 | 30 至 365 天 |

开启某项设置或缩短其期限时，会先要求你确认。删除的数据无法恢复。每次更改与删除都会记录在[审计日志](https://grok.com/dashboard/audit-logs)中。

仅限 Enterprise 套餐。

### 组设置

上述控制设定团队级基线。要为某一群体放宽该基线，从[成员 > 组](https://cursor.com/dashboard/members?subtab=groups)打开团队拥有的组，使用其 **Grok Bot** 标签页。除网络策略外，组设置只放宽、不收紧：组可以给成员比团队允许的更多的权限，但绝不能更少，同时属于多个组的成员适用最宽松的结果。这与[组模型访问](/build/agents-window/enterprise/model-and-integration-management#how-team-and-group-model-access-combine)的规则相同。组控制保持在团队值不变时不产生任何变化，因此请在 Grok Bot 页面上收紧控制，再按组放宽。

该标签页有四个部分：

* **Bot 功能。**当团队已关闭或收紧以下功能时，为组成员允许[云端智能体](https://docs.grok.com/grok-bot/teams-and-enterprises#cloud-agents)、[智能体邮箱](https://docs.grok.com/grok-bot/teams-and-enterprises#agent-email)或[允许本地出口路由](https://docs.grok.com/grok-bot/teams-and-enterprises#allow-local-egress-routing)，或提高[在本地计算机上执行](https://docs.grok.com/grok-bot/teams-and-enterprises#execution-on-local-computer)的上限。对于自动审核，**不对该组强制执行**会解除团队的[强制自动审核](https://docs.grok.com/grok-bot/teams-and-enterprises#enforce-auto-review)锁定，使组成员可以关闭自动审核，组自动审核规则与团队的[自动审核规则](https://docs.grok.com/grok-bot/teams-and-enterprises#auto-review-rules)合并，规则冲突时**先询问**优先。
* **网络。**组的自有网络策略，如[网络控制](https://docs.grok.com/grok-bot/teams-and-enterprises#network-controls)下所述。它取代组成员的团队策略，无论更宽松还是更严格，同时属于多个组的成员适用最严格的那一个。锁定的团队策略适用于所有人。**应用于 MCP 服务器**仅在团队的 Grok Bot 页面上设置；组继承它，无法关闭。屏蔽站点是累加的：选择**团队策略，但以下站点除外（Team Policy, Except These Sites）**，可以在团队策略之上为组成员屏蔽更多站点。团队屏蔽的站点对组成员始终保持屏蔽，无论组如何设置；组屏蔽的站点即使团队策略已锁定也保持屏蔽。
* **组规则。**组 Bot 的规则，与[团队规则](https://docs.grok.com/grok-bot/teams-and-enterprises#team-rules)合并。成员无法将其关闭。
* **安装脚本。**在组成员的计算机上与[团队安装脚本](https://docs.grok.com/grok-bot/teams-and-enterprises#team-setup-scripts)一起运行的清单。它们结构相同、运行方式相同，同样适用不放密钥的规则，并读取与团队清单相同的[团队密钥](https://docs.grok.com/grok-bot/teams-and-enterprises#team-secrets)；没有组级密钥。见[团队安装如何运行你的脚本](https://docs.grok.com/grok-bot/private-networks#how-team-setup-runs-your-scripts)。

组设置适用于团队拥有的组，无论你手动管理成员还是通过 [SCIM](/build/agents-window/account/teams/scim#directory-groups) 同步。它们与[组织组](/build/agents-window/enterprise/organization-groups)不同。要控制谁根本可以使用 Grok Bot，请改用 Grok Bot 页面上的**管理组访问权限**；见[为团队启用 Grok Bot](https://docs.grok.com/grok-bot/teams-and-enterprises#enabling-grok-bot-for-your-team)。

仅限 Enterprise 套餐。

## 管理 API

通过[管理 API](/build/agents-window/account/teams/admin-api#grok-bot)启用 Grok Bot，并管理功能、强制自动审核、组访问、网络策略、团队规则和安装脚本。[团队密钥](https://docs.grok.com/grok-bot/teams-and-enterprises#team-secrets)只能从仪表盘管理。

要通过脚本重建、终止或删除成员的计算机，或删除他们的全部 Grok Bot 数据，请使用[组织 API](/build/agents-window/account/organizations/organization-admin-api#grok-bot-computers)。它需要一个具有 `admin:*` 作用域的组织 API 密钥，因为一台计算机服务于成员所属的每个团队。

## 安全

安全模型、网络策略、审批与自动审核、身份、日志、数据处理与认证见 [Grok Bot 安全](https://docs.grok.com/grok-bot/security)。常见审核问题见 [Grok Bot 安全常见问题](https://docs.grok.com/grok-bot/security-faq)。要让自己的 AI 安全服务器检查每条模型请求，见 [Grok Bot 推理钩子](https://docs.grok.com/grok-bot/inference-hooks)。

## 推荐配置

对于注重安全的部署，以下是推荐的基线。

面向管理员：

1. 配置网络控制。仅限 Enterprise。没有策略的团队默认为全部允许。自助式 Teams 无法设置。如果你选择允许名单模式，并希望它也覆盖已连接应用，请把连接器使用的主机（例如 `api.github.com`、`api.x.com`、`api.origin.cursor.com`）加入名单，然后开启**应用于 MCP 服务器**；在你开启前它是关闭的。见 [Grok Bot 安全](https://docs.grok.com/grok-bot/security#network-policy)。
2. 在启用 Grok Bot 之前，先在团队市场中审核连接器策略。任何允许的连接器都可供成员运行的每个 Bot 使用。
3. 在依赖团队规则之前，先开启强制自动审核。仅限 Enterprise。成员可以在其上添加更严格的个人规则，规则冲突时**先询问**优先。
4. 把在本地计算机上执行设为**从不允许**，除非 Bot 需要在成员机器上操作。默认值把选择留给每位成员。
5. 如果不需要委派，禁用云端智能体生成。
6. 除非成员应该在团队之外发布 Bot 模板，否则保持公开模板分享关闭。
7. 如果团队 Bot 在队友可以使用之前应经过审核，把 Bot 分享设为**仅管理员**。团队 Bot 会把所有者的应用、密钥和文件带进每位队友的聊天。
8. 除非团队 Bot 应通过一位管理员的账号为所有使用者操作，否则保持允许共享登录关闭。
9. 添加团队自动审核规则。仅限 Enterprise。涵盖应始终先询问或可以自动进行的操作。生产部署、外部邮件、付款和接受法律条款都是很好的**先询问**示例。自动规则要保持狭窄。
10. 通过身份提供方把登录限制在受管设备上。Grok Bot 登录使用你的 SSO，因此设备感知登录策略适用于它。这限制的是登录，而不是托管计算机本身。

面向成员：

1. 绝不要把凭证粘贴到聊天中。经过掩码处理的密钥请求是受支持的路径。（译注：原文为 "The masked secret request"，此处按字面译出。）
2. 对于涉及账号、金钱或共享资源的操作，优先选择**允许一次（Allow once）**而不是**始终允许（Always allow）**。
3. 把 Bot 的浏览器登录到与任务相称的账号，并在不再需要时退出。使用有作用域的服务账号（在源系统支持的情况下）。
4. 以只读任务和草稿输出开始新角色，并把发送、发布、购买、删除和生产变更留在审批之后。
5. 定期检查已连接应用和正在运行的例程，并在源系统发生变化时暂停例程。

## 常见问题

### 我可以为团队开启或关闭 Grok Bot 吗？

组织级的**启用 Grok Bot**开关仅限 Enterprise。它位于 Cursor 仪表盘的 Grok Bot 页面上。自助式 Teams 没有这个开关。禁用会阻止成员使用，但不会删除他们的计算机。

### 我可以通过管理 API 管理 Grok Bot 吗？

可以。使用[管理 API](/build/agents-window/account/teams/admin-api#grok-bot)。

### 我可以设置 Grok Bot 的支出上限吗？

目前没有单独的 Grok Bot 支出上限。账号级的按需控制仍然适用，产品维度的拆分在仪表盘用量页面上。

### 为什么成员看到某个应用显示「已被团队管理员禁用」？

团队的连接器策略阻止了该服务器。在**团队市场（Teams Marketplace）**中启用它，如果你使用 MCP 允许名单，把它的服务器 URL 添加到允许名单中，并让成员重启应用。如果某个允许的应用对普通成员仍因供应商侧权限错误而失败，请检查供应商的要求；有些供应商把 MCP 端点限制为仅供其自己的管理员使用。见[连接应用](https://docs.grok.com/grok-bot/computer-and-apps#connect-an-app)。

### 成员如何请求访问权限？

成员可以从应用内发送请求。在管理员尚未完成设置的共用 Enterprise 团队中，成员看到的是团队设置消息，而不是请求表单。（译注：原文为 "pooled Enterprise team"，"pooled" 的确切含义不明，按字面译为「共用」。）下一步是由管理员使用仅限 Enterprise 的启用开关。自助式 Teams 不使用该开关。

### 我可以看到团队用 Grok Bot 做什么工作吗？

可以，在所有 Enterprise 团队上都可以。分析仪表盘的对话洞察（Conversation Insights）页面有一个 **Grok Bot** 来源，按工作类型和自动化程度对 Bot 对话分组。见 [Grok Bot 对话洞察](/build/agents-window/account/teams/analytics#grok-bot-conversation-insights)。

隔离、出口、审批、日志与数据处理问题见 [Grok Bot 安全常见问题](https://docs.grok.com/grok-bot/security-faq)。
