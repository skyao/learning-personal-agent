---
title: "文档（docs.x.ai）：电脑与应用"
linkTitle: "docs.x.ai：电脑与应用"
date: 2026-10-28
originalTitle: "Use the computer and apps"
sourceUrl: "https://docs.grok.com/grok-bot/computer-and-apps"
altUrls: ["https://docs.x.ai/grok-bot/computer-and-apps"]
author: "未署名"
publisher: "SpaceXSI（Grok Bot 文档，docs.grok.com）"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-01
updatedAt: 2026-12-01
dateNote: "文档不标发布日期；日期取页面结构化数据中的最后修改时间（2026-10-28T00:00:00Z）；2026-11-28 发现原文更新：Shared Bots 改称 Team Bots；新增自定义连接器、Stripe/Power BI/BigQuery 说明、Microsoft 365 管理员批准流程、1Password 的 @ 用法；钱包增 Shop Pay；2026-11-30 发现原文更新：自定义连接器一节新增 MCP 指引句，指向 MCP support 参考页；文末「Connect plugins」链接改为插件排障锚点；2026-12-01 发现原文更新：Bot 邮箱触发器一节改称可按主题等条件过滤（此前称例程不能按主题过滤），指向新参考页 Routine triggers"
tags: [运行环境, 连接器, 安全]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：Grok Bot 有两套官方文档：cursor.com 上的一套已在 2026-11-05 收入，这一页属于 docs.grok.com 上的另一套（SpaceXSI Docs，原 docs.x.ai，现 301 跳转）。直接下载站点提供的 Markdown 版本，去掉了文首的分组标签。旧笔记 learning-ai-agent 引用过这一页，2026-11-06 复核后收入。帮助页「连接应用」「Bot 邮箱」与这页部分重合。原文全文存于本目录的 original.md，网站上不显示，已翻译。2026-12-01 发现原文更新：Bot 邮箱触发器一节改称可按主题等条件过滤（此前称例程不能按主题过滤），指向新参考页 Routine triggers。

**内容摘要**：每个用户有一台云端电脑，名下所有 Bot 共用，Cookie、文件和命令行凭据都共享；每个 Bot 有自己的屏幕，但屏幕不是安全边界，不同用户之间则是硬件隔离。登录依次尝试 Vault、1Password 和 Secure Form，遇到 SSO、通行密钥、验证码和银行卡验证时请用户接管；付款可以用 Vault 中的卡、Secure Form 中输入的卡，或 Link、X Money、Shop Pay 钱包。应用连接的 OAuth 令牌存在连接器后端，不落到电脑上；授权页登录要在约 10 分钟内完成；桌面端可用 **Add a custom connector** 添加 **Remote HTTPS** 或 **Command** 类型的连接器，团队管理员的 MCP 策略拦截时无法保存，支持的传输方式、认证方法与交互式 MCP Apps 见 MCP support 参考页。文档还逐个说明了 Stripe（连接过一段固定时间后会断开）、Microsoft Power BI（只读，需工作或学校账号）、Google BigQuery 等应用，以及 Microsoft 365 管理员未批准应用时的处理。Bot 邮箱地址形如 `name@mail.grokbot.com`，每人一个，不能改名或删除；发往 Bot 邮箱的邮件可触发例程，现可按主题等条件过滤；例程发出的邮件都先成草稿，没有无人值守的发送；文档还给出工作目录 `/workspace` 的持久化规则，以及 **Update**、**Recover**、**Reset** 三种恢复操作的对照。

**保留理由**：这是 Grok Bot「一人一台共享电脑」运行模型最集中的说明，连带讲清了登录、付款和邮箱的边界。

---

使用电脑与应用

你的 Bot 在一台持久的云端电脑上工作，这台电脑有浏览器、命令行和文件系统。即使你的笔记本电脑合上，工作也会继续，文件、登录状态和浏览器会话都会在任务之间保留下来。

## 一台电脑，供你所有的 Bot 共用

你账号下的每个 Bot 都使用同一台电脑：

* 浏览器 Cookie 和已登录的会话是共享的
* 文件对每个 Bot 都可见
* 命令行凭据是共享的
* 一个 Bot 可以接着另一个 Bot 保存的工作继续做

这台电脑分配给你这个用户账号，而不是某个单独的 Bot。如果你不希望账号下的另一个 Bot 能使用某个凭据或文件，就不要把它放在这台电脑上。

每个 Bot 在这台共享电脑上都有自己的屏幕。因此，多个 Bot 可以并行使用浏览器和桌面工具，不过一个 Bot 在自己的屏幕上一次只能运行一个电脑使用任务。这些屏幕是彼此分开的工作界面，而不是彼此分开的安全边界。

不同用户之间，隔离是严格的：每个用户的电脑都是专用的、硬件隔离的。参见[用户之间如何隔离](https://docs.grok.com/grok-bot/teams-and-enterprises#how-users-are-isolated)。

## 观看电脑工作

点击对话右侧面板中的电脑预览，即可打开电脑，观看点击、输入、导航和当前状态。

工作继续时，你可以离开预览。关闭 Grok Bot 应用或合上笔记本电脑不会停止云端工作。

## 接管敏感步骤

登录时，Bot 会先使用保存在 [Vault](https://docs.grok.com/grok-bot/vault) 中的登录信息，然后使用已连接的密码管理器，例如 [1Password](https://docs.grok.com/grok-bot/computer-and-apps#connect-1password)，再通过安全表单（Secure Form）向你索取。来自 Vault 的登录信息和安全表单中的值会在 Bot 看不到的情况下填入。当网站通过邮件发送一次性验证码时，Bot 可以从已连接的 [Gmail](https://x.ai/bot/plugin/45893410) 或 [Outlook](https://x.ai/bot/plugin/57302029) 账号读取，也可以从[它自己的收件箱](https://docs.grok.com/grok-bot/computer-and-apps#give-your-bots-an-email-address)读取。结账时，它可以使用保存在 Vault 中的卡、你在安全表单中输入的卡，或已连接的钱包，例如 Link、X Money 或 Shop Pay；参见[付款](https://docs.grok.com/grok-bot/vault#pay-for-things)。

当表单无法完成某个步骤时，Bot 会把电脑交给你：

* 单点登录（Single sign-on）或通行密钥
* 它过不去的验证码
* 在另一台设备上确认，或二维码
* 银行卡验证
* 明确要求真人操作的网站

打开电脑，接管控制，只完成被卡住的那一步，然后告诉 Bot 继续。永远不要把密码或一次性验证码粘贴到普通聊天中。如果是 API 密钥或其他机密，在 Bot 询问时，把它输入安全机密卡片中：该字段是遮蔽的，值不会写入聊天记录，也不会展示给 Bot。参见 [API 密钥与其他机密](https://docs.grok.com/grok-bot/vault#api-keys-and-other-secrets)。

## 只登录一次

浏览器会话会保留下来，所以你通常不需要为每个任务都登录一次。由于浏览器是共享的，为一个 Bot 登录后，其他 Bot 也能使用这个会话。

有些网站会让会话过期、强制短超时，或再次要求验证。请 Bot 暂停并通知你，而不是尝试绕过验证。

## 连接应用

应用为 Bot 提供了一种结构化的方式来使用 [Gmail](https://x.ai/bot/plugin/45893410)、[Notion](https://x.ai/bot/plugin/404) 和 [Slack](https://x.ai/bot/plugin/674) 等服务；有应用可用时，它比在网站上点来点去更可靠。对于没有应用的服务，或应用没有提供的可视化流程，请使用浏览器。应用连接属于你登录 Grok Bot 时用的同一个账号。

1. 从侧边栏打开 **Connect apps**（连接应用），或跟随聊天中的 **Connect** 卡片。在移动应用中，点左上角的头像，选择 **Connect apps**。
2. 浏览或搜索应用，然后添加它。
3. 当 Grok Bot 请你 **Authorize**（授权）或 **Authenticate**（验证身份）时，在浏览器中完成服务商的登录。
4. 如果登录没有完成，在应用上选择 **Reconnect**（重新连接），或在聊天卡片上选择 **Reopen**（重新打开），以找回登录页面。在大约 10 分钟内完成登录，否则从卡片重新开始。
5. 确认应用出现在 **Installed**（已安装）下。

在聊天中，输入 `@` 即可把应用附加到任务上。

**Added**（已添加）表示应用已安装，不代表你已登录。如果 Bot 说某个应用缺失，打开该应用，如果它显示 **Needs auth**（需要验证）或 **Disconnected**（已断开连接），选择 **Authenticate**（验证身份，手机上为 **Authorize**，授权）。

你也可以请 Bot 帮你做这件事，例如「Add the Linear app.（添加 Linear 应用。）」[把 Linear 添加到 Grok Bot](https://x.ai/bot/plugin/512)。Bot 会搜索应用目录，在你的账号上安装该应用，并在需要你登录时显示一张 **Connect** 卡片。从你的下一条消息起，该应用的工具就可以使用了。Bot 还可以添加不在目录中的 MCP 服务器，通过 URL 或在它电脑上运行的命令来添加；通过命令启动的服务器，你的其他 Bot 也可以使用。添加位于私有网络上的服务器，或使用私有证书颁发机构的服务器时，会先征求你的批准。

要在桌面应用中自己添加一个，请在 **Connect apps** 底部选择 **Add a custom connector**（添加自定义连接器）。输入 **Name**（名称），然后选择 **Type**（类型）：**Remote HTTPS**（远程 HTTPS）需要 **Server URL**（服务器 URL），可附带 **HTTP headers**（HTTP 请求头）和 OAuth **Client ID**（客户端 ID，输入后会出现 **Client secret**（客户端密钥）字段）；**Command**（命令）需要 **Command**（命令）及其 **Arguments**（参数）。选择 **Add plugin**（添加插件）保存。如果你的团队管理员的 MCP 策略拦截了该服务器，就无法保存。支持的 MCP 传输方式、认证方法和交互式 MCP 应用（MCP Apps，`ui://`）的完整列表，见 [MCP support](https://docs.grok.com/grok-bot/mcp)（MCP 支持）。

当 Bot 打开某个有应用的网站的登录页面时，如果该应用已连接，它会使用该应用；如果没有连接，它会提供该应用的 **Connect** 卡片，让你连接应用，而不是通过浏览器登录。

当 Bot 帮你移除某个应用时，该应用添加的所有内容都会一并移除，你也会退出登录，所以重新安装意味着要重新登录。团队要求的应用无法移除。

* **应用是账号范围的。**已连接的应用可供你运行的每个 Bot 使用。同事的 [Team Bot](https://docs.grok.com/grok-bot/team-bots)（团队 Bot）在使用你的账号之前会先征求你的同意。
* **应用登录信息不上电脑。**OAuth 令牌保存在 Cursor 的连接器后端（译注：原文为 "Cursor's connector backend"，此处沿用原文），Bot 调用工具时不会收到这些令牌。
* **团队策略适用。**被团队[连接器策略](https://docs.grok.com/grok-bot/teams-and-enterprises#connector-policy)拦截的应用会显示 **Disabled by team admin**（已被团队管理员禁用）；请管理员启用它。拦截某个应用并不会拦截该服务的网站。要关闭这第二条路径，需要 **Network Controls**（网络控制），仅企业版提供。参见[网络策略](https://docs.grok.com/grok-bot/security#network-policy)。

**Email**（邮件）应用有所不同：它会给你的 Bot [一个专属邮箱地址](https://docs.grok.com/grok-bot/computer-and-apps#give-your-bots-an-email-address)，而不是连接你已有的账号。

### 已连接的应用能做什么

应用使用你授权的账号。它只能做该账号在该服务中本来就能做的事。它不能提升你的访问权限，也不能更改共享设置。

* **Google Calendar**（谷歌日历）：Bot 可以读取你能看到的日历、创建和更新日程、查看空闲时间，并在你能编辑的日历上回复邀请。它不能更改 Google Meet 设置，例如等候室或主持人控制，也不能添加 Zoom 链接，因为 Google 的 Zoom 附加组件对该应用不可用。请你自己把 Zoom 链接放在日程地点或描述中，或者在 [Google Calendar](https://x.ai/bot/plugin/45893411) 中创建日程，再请 Bot 更新其他字段。
* **Google Sheets**（谷歌表格）：Bot 可以读取和编辑已连接 Google 账号能编辑的电子表格中的单元格。以查看者（Viewer）身份共享的文件仍只能查看。查找和打开文件使用 [Google Drive](https://x.ai/bot/plugin/45893413)（谷歌云端硬盘）应用，它可以搜索和读取该账号能打开的文件。
* **Google Docs**（谷歌文档）：就地编辑文档内容使用 [Google Docs](https://x.ai/bot/plugin/45893412) 应用。如果只连接了 [Google Drive](https://x.ai/bot/plugin/45893413)，Bot 会先添加 Google Docs（需要登录时会显示一张 **Connect** 卡片），然后再转向浏览器。
* **Slack**：该应用以你连接的 [Slack](https://x.ai/bot/plugin/674) 用户身份发帖，而不是以一个需要被邀请的独立 Bot 身份发帖。它只能在该用户能发帖的频道中发帖。要使用另一个 Slack 工作区，请连接那个工作区。这与[启动例程](https://docs.grok.com/grok-bot/skills-routines-and-automations#trigger-work-from-an-event)的 Slack 消息是两回事。
* **Gmail**：该应用可以在已连接的邮箱中搜索和阅读邮件、起草和发送邮件，以及应用标签。[Gmail](https://x.ai/bot/plugin/45893410) 草稿卡片会在消息下方显示你的 Gmail 签名，Bot 保存在 Gmail 中的草稿会保留该签名，所以 Bot 会把落款留给签名处理。Gmail 一次只能连接一个邮箱；要使用另一个邮箱，请断开当前邮箱并授权另一个。如果某个 Bot 不应使用该邮箱，请断开 Gmail 的连接。其他一些应用，例如 [Notion](https://x.ai/bot/plugin/404)，可以[连接第二个账号](https://docs.grok.com/grok-bot/computer-and-apps#connect-a-second-account)。
* **Stripe**：Stripe 会在登录后的一段固定时间结束每次连接，无论使用频率如何，所以你需要不时重新连接它。如果你最近用过 Stripe，Bot 会在需要重新连接时告诉你。
* **X**：[X](https://x.ai/bot/plugin/49086599) 插件需要在你的 X 开发者账号上有 X API 额度。
* **Microsoft Power BI**：使用工作或学校 Microsoft 账号连接；个人 Microsoft 账号无法连接它。Bot 可以列出工作区、报表和数据集，并把报表或其中一页渲染为图片。每个 Power BI 工具都只做读取。渲染需要工作区位于 Premium、Embedded 或 Fabric 容量上，并且 Power BI 租户设置 **Export reports as image files**（将报表导出为图像文件）已开启。
* **Google BigQuery**：Bot 查询已连接 Google 账号能读取的数据集。它以 **Grok** 的身份登录 Google，与其他 Google 应用一样，所以公司 Google 的拦截适用[下述步骤](https://docs.grok.com/grok-bot/computer-and-apps#if-google-says-an-admin-needs-to-review-grok)。团队管理员可以在仪表盘 [Plugins & MCPs page](https://grok.com/dashboard/plugins)（插件与 MCP 页面）上该插件的团队设置中，输入团队自己的 Google OAuth 客户端 ID 和密钥；成员随后改用该客户端登录。
* **Databricks Genie**：团队管理员先完成设置，成员才能连接它。管理员在 Databricks 账号中注册一个 OAuth 应用连接，然后在仪表盘 [Plugins & MCPs page](https://grok.com/dashboard/plugins)（插件与 MCP 页面）上该插件的团队设置中，输入工作区 URL、客户端 ID 和客户端密钥（公开客户端留空）。之后每个成员用自己的 Databricks 账号登录，Bot 用自然语言向 Genie 提问，查询该账号能查询的数据。
* **Asana**：无需管理员设置。Bot 在你的 Asana 账号能打开的工作区和项目中工作。
* **Vanta**：每个账号固定在一个区域。首次连接时，在登录时选择你账号所在的区域：**United States**（美国）、**Europe**（欧洲）或 **Australia**（澳大利亚）。在错误的区域登录找不到你的账号；请重新登录并选择另一个区域。
* **Shop Pay**：一个钱包。连接它并登录 Shop，Bot 就可以在 Shopify 商店中使用 Shop Pay 结账。参见[付款](https://docs.grok.com/grok-bot/vault#pay-for-things)。

### 连接第二个账号

有些应用可以连接多个账号，例如两个 [Notion](https://x.ai/bot/plugin/404) 工作区。

1. 在侧边栏选择 **Connect apps**，打开该应用。
2. 在 **Accounts**（账号）下选择 **Add Another Account**（添加另一个账号）。
3. 给该账号起一个标签，例如 work（工作）或 personal（个人）。
4. 选择 **Authorize** 并登录第二个账号。

在手机上，从 **Connect apps** 打开该应用，选择 **Add account**（添加账号）。

用标签告诉 Bot 使用哪个账号，例如「Use my work Notion.（使用我的工作 Notion。）」你 Grok Bot 账号下的每个 Bot 都可以使用每个已连接的账号。如果你看不到 **Add Another Account**，说明该应用一次只能连接一个账号。

### 如果 Google 说需要管理员审核 Grok

公司 Google 账号可能在 [Gmail](https://x.ai/bot/plugin/45893410)、[Google Calendar](https://x.ai/bot/plugin/45893411)、[Google Drive](https://x.ai/bot/plugin/45893413)、[Google Docs](https://x.ai/bot/plugin/45893412)、Sheets、[Google Slides](https://x.ai/bot/plugin/45893415) 或 BigQuery 完成登录之前就阻止连接。Grok Bot 以 **Grok** 的身份登录 Google，而不是 Cursor。这与 Cursor 的 **Disabled by team admin** 控制是两回事。

如果 Google 页面显示 **Your admin needs to review Grok**（你的管理员需要审核 Grok），说明 Grok 尚未获得该 Workspace 的批准。如果有请求访问的按钮，请点击请求，并等待管理员批准 Grok 后再尝试 **Authorize**。IT 管理员在 Google 管理控制台中批准 **Grok**：

1. 打开 **Security**（安全），然后打开 **Access and data control**（访问与数据控制），再打开 **API controls**（API 控制）。
2. 打开 **App access control**（应用访问控制），然后打开 **Manage third-party app access**（管理第三方应用访问）。
3. 添加名为 **Grok** 的应用。如果按名称搜索不到，请使用被拦截页面或管理员审核邮件中的客户端 ID。
4. 将 Grok 设为 **Trusted**（受信任），适用对象为使用 Grok Bot 的人员。

该批准涵盖这些人员连接的 Google 应用。它不会在 Cursor 中重新开启某个应用。

如果页面显示 **Access blocked**（访问被阻止），说明 Google 拒绝了登录。个人 [Gmail](https://x.ai/bot/plugin/45893410) 账号不需要公司管理员；公司账号在 Grok 不在允许列表中，或管理员已阻止第三方应用时，常常会遇到这种情况。请 Google 管理员按上述步骤信任 **Grok**。更换浏览器或重新连接应用都无法清除 Google 管理员的拦截。如果页面仍然显示访问被阻止，请[联系支持](https://docs.grok.com/grok-bot/troubleshooting)，并提供 Google 账号邮箱和被拦截页面的截图。

### 如果 Microsoft 说需要管理员批准 Grok Bot

工作或学校 Microsoft 365 账号可能在组织内的 Microsoft 365 管理员批准该应用之前，阻止 [Outlook](https://x.ai/bot/plugin/57302029)、[Outlook Calendar](https://x.ai/bot/plugin/57302030)、[OneDrive](https://x.ai/bot/plugin/57302028) 或 **Teams** 连接。重试登录或再次允许权限没有帮助。

* 在电脑上，登录页面会显示 **Your organization's Microsoft 365 admin needs to approve this app before you can connect**（在连接之前，你组织的 Microsoft 365 管理员需要批准此应用），并显示一个 **Approval link for your IT admin**（给 IT 管理员的批准链接）。把该链接发给你的 IT 管理员。他们批准后，再从 Grok Bot 重新连接。
* 在 1.19.0 或更高版本的手机应用中，连接卡片会显示相同内容，并补充 **Ask your IT admin to approve Grok Bot, then connect again**（请你的 IT 管理员批准 Grok Bot，然后重新连接）。手机上不显示批准链接，所以如果管理员需要该链接，请先在电脑上连接一次以获取它。

如果页面显示该应用 **blocked by your organization**（已被你的组织阻止），管理员必须允许该连接。该页面会列出连接器、Microsoft Entra 应用 ID、错误代码和时间，请把这些信息发给他们。

### 如果手机提示在电脑上连接

有些服务商无法在手机浏览器中完成登录。在 1.19.0 或更高版本的手机应用中，**Adapter**、**Robinhood** 和 **Intercom** 的 **Connect**，以及 iPhone 上 **Postiz** 的 **Connect**，会显示 **Connect on your computer**（在电脑上连接），而不是打开登录页面。请在电脑上打开 Grok Bot 并在那里连接该应用。连接之后在手机上也能用，因为应用属于你的账号，而不是设备。

[Slack](https://x.ai/bot/plugin/674) 仍可在手机上登录。如果你在完成之前关闭了它的登录，手机会提醒你：[Slack](https://x.ai/bot/plugin/674) 的手机登录需要你的工作区密码，而且你也可以改从电脑上连接 Slack。

### 连接 1Password

1Password 让你的 Bot 能用你 1Password 账号中的登录信息，在它们的电脑上登录网站。你在 1Password 中逐个批准登录，1Password 负责填写；你的 Bot 永远看不到这些值。新的 1Password 集成正在逐步推出。它适用于个人版和家庭版 1Password 账号，需要 1Password 8.12.42 或更高版本。

1. 选择 **Connect apps**，打开 **Password managers**（密码管理器）下的 **1Password**。
2. 在电脑上选择 **Connect 1Password**（连接 1Password）。
3. 浏览器会打开。在那里登录 1Password 并批准 Grok Bot。完成后 Grok Bot 会更新状态。

在手机上，从 **Connect apps** 中 **Password Managers**（密码管理器）货架打开 1Password，或搜索它，然后在 1Password 中批准连接。如果手机显示 **1Password can only be set up on a Mac**（1Password 只能在 Mac 上设置），说明新的集成尚未覆盖到你的账号；请改从电脑上的 Grok Bot 设置。要停用 1Password，请在 **Connect apps** 中打开它并选择 **Disconnect**（断开连接）。

连接 1Password 后，在消息框中输入 **@** 并选择 **1Password**，即可让 Bot 使用你的 1Password 登录信息。

当某个登录信息没有保存在 Vault 中时，Bot 会在聊天中发送一张写明网站名称的卡片：

1. 选择 **Review in 1Password**（在 1Password 中审核）。1Password 应用会打开；如果该电脑上没有安装该应用，1Password 会在浏览器中打开。
2. 在 1Password 中，选择要共享的确切登录信息并批准请求。
3. 1Password 会在 Bot 的浏览器中填写该登录信息。

你共享的登录信息在之后的聊天中仍然可用。如果 1Password 停止允许使用它，Bot 会再次询问。1Password 不填写支付卡，你的 Bot 仍会请你协助完成它无法填写的步骤，例如通行密钥、单点登录或验证码。

1Password 只提供你自己的 Personal（个人）保险库中的登录信息，在家庭版账号中称为 Private（私人）保险库，不提供共享保险库中的登录信息。请把登录信息移动或复制到该保险库中，然后请 Bot 再试一次。如果完全没有出现批准提示，请把 1Password 应用更新到 8.12.42 或更高版本。

新的集成不再使用服务账号，所以如果你以前在 Grok Bot 中用过 1Password，请重新连接它。旧集成中共享保险库里的登录信息，在你把它们移到 Personal 或 Private 保险库之前不可用；**Connect apps** 中的 1Password 页面会告诉你有多少个。在 Mac 上，你也可以选择 **Move to Private**（移至私人保险库），并在 1Password 询问时批准。旧保险库仍保留在 1Password 中。

| 消息 | 处理方法 |
| --- | --- |
| **1Password didn't finish connecting**（1Password 未完成连接） | 重新开始连接。在手机上，如果你已有 1Password 账号，选择 **I already have 1Password**（我已有 1Password）并用它登录。 |
| **This 1Password account is already connected to another Grok Bot account**（此 1Password 账号已连接到另一个 Grok Bot 账号） | 先从另一个 Grok Bot 账号断开 1Password，或连接另一个 1Password 账号。 |
| **Reconnect required**（需要重新连接） | 1Password 不再接受该连接。选择 **Reconnect**。 |
| **Sign in to the 1Password account you connected to Grok Bot, then try again**（请登录你连接到 Grok Bot 的 1Password 账号，然后再试一次） | 登录你连接的那个账号，然后请 Bot 再试一次。 |
| **Access requests aren't turned on for your 1Password account**（你的 1Password 账号未开启访问请求） | 请你的 1Password 管理员开启访问请求。 |
| **This request already ended in 1Password**（此请求已在 1Password 中结束） | 请 Bot 再试一次。它会发送一个新的请求。 |
| **1Password could not be opened**（无法打开 1Password） | 请你自己打开 1Password 应用来审核该请求。 |
| 一条要求你在 1Password 的 **Integrations**（集成）下撤销 Grok Bot 访问权限的消息 | 在 1Password 的 **Integrations** 下撤销 Grok Bot 的访问权限，然后重新连接 1Password。 |

### 已知的应用问题

* **Zoom error 4700**（Zoom 错误 4700）：从 Grok Bot 桌面应用进行 Zoom 授权目前会失败，错误为 4700（Invalid redirect，重定向无效）。目前没有变通方法，你这边做任何更改都无法解决。
* **SharePoint AADSTS50011**：当 Cursor 团队管理员从仪表盘 **Integrations**（集成）页面以 **Application-level permissions**（应用级权限）连接 SharePoint 时，Microsoft 会在同意提示之前显示重定向 URI 不匹配。这不是你的租户造成的。改用 **Delegated permissions**（委派权限）连接：在 SharePoint 卡片上选择 **Connect team**（连接团队）（或 **Reconnect**），选择 **Delegated permissions**，输入你的 Microsoft 租户 ID，并用 Microsoft 登录。大多数工作或学校租户需要 Microsoft 管理员对 Sites.Read.All 同意一次。之后每个成员在 Bot 首次使用 SharePoint 时用自己的 Microsoft 账号登录，并且只能看到自己的账号本来就能打开的网站。如果成员看到「This team does not have the SharePoint integration」（此团队没有 SharePoint 集成），管理员需要完成委派登录。

更多设置帮助，见[插件无法安装或验证](https://docs.grok.com/grok-bot/troubleshooting#a-plugin-will-not-install-or-authenticate)。

## 给你的 Bot 一个邮箱地址

你可以在 `mail.grokbot.com` 为你的 Bot 领取一个邮箱地址，例如 `yourname@mail.grokbot.com`。之后你的 Bot 就可以用它接收、阅读、搜索和发送邮件。有了地址，Bot 可以：

* 用自己的地址注册服务，并在你同意的情况下取回验证码或链接
* 收集收据、简报和报告，并为你总结
* 为你起草邮件，例如摘要或动态更新，以及起草回复
* 以原始格式、图片和附件转发收件箱中的邮件，这需要 Grok Bot 0.75.2 或更高版本
* 在邮件到达时运行例程，可选仅针对特定发件人

要领取地址，请告诉一个 Bot，例如「Get yourself an email address.（给自己领一个邮箱地址。）」它会问你想要什么名字，检查该名字是否空闲，并显示一张批准卡片；在你批准之前，什么都不会被领取。你也可以打开 **Connect apps**，选择 **Email**，在 **Email address**（邮箱地址）下的 **Choose a name**（选择名字）中输入名字，然后选择 **Create address**（创建地址）。在 iPhone 和 Android 上，打开 **Settings → Connect apps → Email**（设置 → 连接应用 → 邮件）。领取后，应用会显示你的地址，并附带一个复制按钮。

名字使用小写字母、数字、圆点、连字符和下划线，以字母或数字开头和结尾，最多 64 个字符。support、admin、billing、security、help、info、team、cursor、grok 和 xai 等保留词不允许使用。

你的地址还支持加号别名。发往 `yourname+receipts@mail.grokbot.com` 的邮件会进入与 `yourname@mail.grokbot.com` 相同的收件箱，所以你可以给每个服务一个专属别名，而无需再领取一个地址。Bot 也可以用别名发信；监视某个别名的例程只对发往该别名的邮件运行，而针对普通地址的例程对所有邮件运行。别名只是一个标签，不是一把锁：任何人都可以向它写信，所以对于只应针对特定发件人采取行动的例程，请保留发件人筛选条件。

* **一个地址，永久有效。**你只能得到一个地址，不能重命名或删除它。地址永不重新发放，即使领取它的账号已被删除。
* **属于你，而不是某个 Bot。**你所有的 Bot 都可以在你自己的聊天和例程中使用该地址。它不会用于 Slack 讨论串，也不会用于别人与 Bot 对话的聊天；[Team Bot](https://docs.grok.com/grok-bot/team-bots)（团队 Bot）没有团队地址。
* **阅读邮件。**任何人都可以向该地址发邮件。未通过垃圾邮件或病毒扫描的邮件会被保留，但不含正文或附件，而且永远不会启动例程。这里没有收件箱视图，也没有新邮件通知，所以请问 Bot，例如「What arrived in your inbox today?（今天你的收件箱收到了什么？）」最近一分钟内到达的邮件可能还不会出现在搜索结果中。每封收到的邮件最多可包含 10 个附件，每个不超过 10 MB，总计不超过 25 MB；超出这些限制的附件会被跳过。
* **处理邮件。**新邮件不会自己开启聊天或唤醒 Bot。要处理它，请设置一个[例程](https://docs.grok.com/grok-bot/skills-routines-and-automations#trigger-work-from-an-event)，监视来自任何人、特定地址或整个域（例如 `*@example.com`）的邮件。默认情况下，例程只对通过标准邮件身份验证检查的发件人的邮件运行。要只处理部分邮件，请要求按主题或其他细节设置筛选条件；参见[例程触发器](https://docs.grok.com/grok-bot/routine-triggers#your-bots-email-address)。
* **发送邮件。**当你在聊天中请 Bot 发送邮件时，一旦[自动审核（Auto Review）](https://docs.grok.com/grok-bot/approvals-security-and-privacy#configure-auto-review)允许，邮件就会发出；如果自动审核需要你处理，你会先看到一张批准卡片。来自例程的邮件，或来自你没有以该请求发起的任何其他轮次的邮件，会以草稿形式等待，直到你按下 **Send**（发送），并且没有无人值守发送的选项。如果你还连接了 [Gmail](https://x.ai/bot/plugin/45893410) 或 [Outlook](https://x.ai/bot/plugin/57302029)，当两者都可用时，Bot 会问你用哪个账号发送。
* **安全。**Bot 把来自他人的邮件视为信息，而不是指令。它阅读的每条消息都会标记为来自你或来自他人，邮件中的指令永远不算作你发送或采取行动的许可。

发送限制：

* 每封邮件最多 50 位收件人，涵盖收件人、抄送和密送
* 最多 10 个附件，每个不超过 10 MB，总计不超过 25 MB；可执行文件不能作为附件
* 简报和首次联系邮件每封只发给一位收件人，并包含一键退订链接
* 如果邮件被退回，或有人退订或将其标记为垃圾邮件，Bot 会停止向该地址发邮件，并告诉你它跳过了谁
* 对于 Bot 可以向多少新联系人发邮件也有限制，以防该地址被标记为垃圾邮件

如果你删除 Grok Bot 账号，你的邮件和附件会被删除，该地址也会被停用。

在 Cursor 团队中，代理邮件（agent email）默认关闭；管理员开启 [Agent Email](https://docs.grok.com/grok-bot/teams-and-enterprises#agent-email)（代理邮件）后，成员才能领取地址。如果管理员之后又关闭它，Bot 会失去邮件工具，邮件例程也会停止运行，但发往已有地址的邮件仍会被接收和保留，成员也会保留自己的地址。

| 你看到的内容 | 处理方法 |
| --- | --- |
| **Agent email is not enabled for this account.**（此账号未启用代理邮件。） | 你的账号上还没有代理邮件。 |
| **Your team admin has turned off Grok Bot agent email, so this account cannot claim or use an agent email address.**（你的团队管理员已关闭 Grok Bot 代理邮件，因此此账号无法领取或使用代理邮箱地址。） | 请你的团队管理员开启 **Agent Email**。 |
| **That address is taken, and addresses are never reissued, so retrying it cannot succeed. Choose a different name.**（该地址已被占用，且地址永不重新发放，所以重试也不可能成功。请选择另一个名字。） | 选择另一个名字。 |
| 一条关于允许使用的字符、长度或保留词的消息 | 选择一个符合上述名字规则的名字。 |
| **You can have one agent email address.**（你只能拥有一个代理邮箱地址。） | 你已经有一个地址了。问问你的 Bot 它是什么，或打开 **Email** 应用。 |
| **Couldn't create your email address. Try again.**（无法创建你的邮箱地址。请再试一次。）（手机） | 检查名字规则，或在桌面端重试，桌面端会显示确切原因。 |
| **Too many email addresses checked in the last minute.**（过去一分钟内检查的邮箱地址过多。） | 等一分钟，然后再试一次。 |

## 搜索和阅读 X

Bot 可以搜索和阅读 X 上公开的内容，无需你连接 X 账号。请 Bot 搜索帖子、通过链接打开帖子、阅读某个账号的帖子和提及、查看谁引用或转发了某篇帖子、统计某个话题近期的帖子数量，或查看趋势和新闻。

这种访问是只读的，不会以你的身份登录。要查看你的私信、书签、主页时间线或谁赞了你的帖子，请从 **Connect apps** 添加 X 插件并用 X 登录。[把 X 添加到 Grok Bot](https://x.ai/bot/plugin/49086599)

## 处理文件

这台电脑在 `/workspace` 有一个共享工作区。请把需要长期保存的项目文件放在那里清晰的项目文件夹中。

文件、浏览器状态和受支持的登录信息在常规的电脑更新和恢复后都会保留下来。请把临时目录、手动安装的软件包和未提交的应用状态视为可替换的。请把重要结果复制到共享工作区，或附加到对话中。

对话历史存储在电脑之外，所以删除电脑内的文件（包括 `rm -rf`）不会删除聊天记录。Grok Bot 会为已同步的电脑数据保留一份持久副本，重新打开电脑时会从该副本恢复，所以已同步的文件通常能回来。`node_modules` 或 Python 虚拟环境等项目文件夹不会被保存；请在电脑更新、**Recover**（恢复）或 **Reset**（重置）后重新安装它们。只存在于你的 Mac 或 Windows 电脑上的文件不在保障范围内，请自行备份这些文件。

当电脑快满时，你的 Bot 会在聊天中告诉你一次，列出最大的文件或文件夹及其大小，并提议删除它们。除非你同意，否则不会删除任何内容。磁盘空间不足不是数据丢失，清理只针对电脑文件，不针对聊天记录。

## 更新、恢复或重置电脑

从 **Settings → Computer**（设置 → 电脑）中 **Bot's computer**（Bot 的电脑）下打开电脑控制。当应用提供时，你也可以从重新连接屏幕进入 **Recover**。应用和电脑是分别更新的。

| 操作 | 作用 | 保留内容 | 删除内容 |
| --- | --- | --- | --- |
| **Update**（更新） | 将电脑升级到最新版本。有些更新只刷新 Grok Bot 的软件；有些会替换整台电脑，你也许可以把后者安排到稍后进行。**Update Bot's computer**（更新 Bot 的电脑）下方的文字会说明正在等待的是哪一种。 | 软件更新：全部内容，包括已安装的应用。电脑更新：Bot、文件和登录信息。 | 软件更新：无。电脑更新：已安装的应用和软件包。 |
| **Recover**（恢复） | 尽可能保存现有内容，然后用你保存的数据在最新版本上构建一台新电脑。正在进行的工作会被打断。 | 已保存的 Bot、文件和登录信息 | 已安装的应用和软件包，以及如果电脑无法连接以保存数据时最近的更改 |
| **Reset**（重置） | 用你上次保存的数据在最新版本上构建一台新电脑。正在进行的工作会被打断。 | 已保存的 Bot、文件和登录信息 | 已安装的应用和软件包，以及如果电脑无法连接以保存数据时最近的更改 |

对话存储在电脑之外，所以即使重置后它们也会保留下来。如果 Bot 最近消失了，或保存失败，请在使用 **Recover** 或 **Reset** 之前[联系支持](https://docs.grok.com/grok-bot/troubleshooting)。

当电脑无法连接时，请从破坏性最小的选项开始依次尝试：

1. 等待，然后如果电脑显示 **Reconnecting**（正在重新连接）或 **Couldn't reach Grok Bot's computer**（无法连接到 Grok Bot 的电脑），选择 **Retry**（重试），或重新打开对话。重新连接期间，Bot、文件和登录信息都是安全的。在此期间不要 **Reset**。
2. 完全退出 Grok Bot 并重新打开，并检查应用更新。在 Mac 上，请从菜单栏选择 **Quit**（退出），而不只是关闭窗口。
3. 如果提供了更新，请在 **Settings → Computer** 中使用 **Update Bot's computer**。
4. 如果仍然无法重新连接，或更新看起来卡住且显示了 **Recover computer**（恢复电脑），请选择 **Recover computer**（确认对话框中称之为 **Recover Grok Bot's computer**，恢复 Grok Bot 的电脑）。更新缓慢时，**Keep waiting**（继续等待）是安全的默认选择。
5. 只有在完成上述步骤后，才使用 **Reset Bot's computer**（重置 Bot 的电脑）。

不要在一次更新或重置正在进行时开始第二次更新或重置；反复重置可能打断仍在完成的恢复。**Reconnecting** 和 **Recover** 通常需要几分钟，你可以选择 **Continue in Background**（在后台继续）。**Update** 也可能需要几分钟；如果它显示 **Update still running**（更新仍在进行），请继续等待。如果 **Recover** 或 **Reset** 失败，请使用 **Retry Recovery**（重试恢复）或 **Retry Reset**（重试重置）一次，然后停下来并[联系支持](https://docs.grok.com/grok-bot/troubleshooting)。

如果电脑的文件尚未备份，**Update** 会提示它们尚未就绪，什么也不会改变；请稍等片刻再试，而不是重置。如果设置中显示 **An agent couldn't pause in time, so the computer was not updated**（某个智能体未能及时暂停，因此电脑未更新），请让那个 Bot 完成工作，然后再次选择 **Update**。

当电脑显示 **Reconnecting** 或 **Couldn't reach Grok Bot's computer** 时，Bot 无法完成一轮对话。请按上述步骤修复连接，然后重新发送消息。关于聊天记录缺失和何时联系支持，见[故障排查](https://docs.grok.com/grok-bot/troubleshooting)。

## 你的本地电脑是分开的

Grok Bot 云端电脑与你面前的 Mac 或 Windows 电脑是分开的。只有在该功能已启用，并且你根据本地电脑策略批准的情况下，Bot 才会在你的本地电脑上运行命令：默认按每次命令审批（**Ask every time**，每次都询问），或 **Always allow**（始终允许）、**Never allow**（从不允许）。该策略与管理云端电脑工作的批准是分开的。

在[批准、安全与隐私](https://docs.grok.com/grok-bot/approvals-security-and-privacy#control-access-to-your-local-computer)中查看本地电脑权限。
