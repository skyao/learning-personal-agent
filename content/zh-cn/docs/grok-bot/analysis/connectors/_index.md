---
title: "Grok Bot：连接器"
linkTitle: "连接器"
weight: 40
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  Grok Bot 用「应用」（OAuth 连接器）、与 Cursor 通用的 MCP 服务器、插件和技能接入第三方服务，没有应用时退回到云端电脑上的浏览器；令牌留在 Cursor 的连接器后端，Bot 拿不到。连接器面向工作场景，覆盖办公、开发、数据和 CRM，企业管理沿用 Cursor 的团队市场策略。
---

## 概要

- 三条接入路径并存：应用（结构化工具调用，官方称比在网页上点击更可靠）、自行添加的 MCP 服务器（URL 或命令启动）、云端电脑上的浏览器（用于没有应用或 API 的网站）。截至 2026-11 的资料，MCP、插件、技能与 Cursor 通用。
- 连接器偏重工作。官方文档与帮助中心提到的连接器包括 Google 与 Microsoft 365 全家、Slack、GitHub、Databricks、BigQuery、Power BI、Workday、QuickBooks、Zoho、Vanta 等；官方案例集中在采购、客服、销售、工程、数据团队。数量口径不一：Offhand 写约 400 个，Bloomberg 12-09 写「超过 500 个」。
- 2026-12-04 起 iPhone 应用有 Apple Health 连接器，只读，在对话需要时才请求授权；它与 Calendar、Home、Reminders 同属 iPhone 一侧的集成，数据由手机读取后发给 Grok。这是 Grok Bot 第一次接入个人健康数据，数据保留期限与是否用于训练，官方没有说明（[接入 Apple Health]({{< relref "/docs/grok-bot/sources/media/2026-12-04-grok-bot-apple-health" >}})、[Grok Bot 手表与健康数据]({{< relref "/docs/grok-bot/sources/community/2026-12-10-the5krunner-apple-watch-health" >}})）。
- 凭证分层：OAuth 令牌存于 Cursor 的连接器后端，Bot 只看到工具结果；网站登录按 Vault、密码管理器（1Password）、安全表单的顺序取用，1Password 新集成每次登录需用户批准，Bot 看不到密码。
- 连接器是账号级的，同一账号下所有 Bot 共用；能力不超出所连账号本身的权限。Teams/Enterprise 管理员沿用团队市场的允许与阻止策略（12-10 版文档把 Cursor 改称 Grok Build），但不能向成员推送连接器；阻止某应用不会阻止对应网站，堵住网页路径需要 Enterprise 的网络控制。
- 2026-12-04 至 12-08 安全文档拆成子页后，连接器的管控补上了几层：每个连接器可只放行全部工具、只读工具或指定工具；Auto-review 在连接器调用运行前检查；审计日志记录连接器的登录、断开与共享登录，Enterprise 的 Action Recording 可逐次导出连接器调用（[docs：网络与连接]({{< relref "/docs/grok-bot/sources/official/2026-12-04-docs-network-and-connectivity" >}})、[docs：审批与自动审查]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-approvals-and-auto-review" >}})、[docs：日志与审计]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-logging-and-audit" >}})）。Slack 频道和群聊里，12-08 的审批文档写明只用所有者或 Manager 添加的连接器，审批一栏为「没有人能」；11-16 的 Team Bot 文档则写共享聊天里征得同意后也可用请求者的应用，审批卡由被回答的人处理（[docs：审批与自动审查]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-approvals-and-auto-review" >}})、[文档：Team Bots]({{< relref "/docs/grok-bot/sources/official/2026-11-16-xai-docs-team-bots" >}})）。
- 2026-11 的变化：1.0 称改进了 Gmail、Google Calendar、GitHub 的连接；服务既没有应用也没有 MCP 时，市场里的 tinkabot 可以把它的 API 包装成插件并测试，经用户同意才发布（[Grok Bot 1.0 发布]({{< relref "/docs/grok-bot/sources/official/2026-11-11-grok-bot-1-0" >}})、[文档：Grok Bot 如何工作]({{< relref "/docs/grok-bot/sources/official/2026-11-23-xai-docs-how-grok-bot-works" >}})）。Team Bot 默认用所有者的应用，所有者可以「共享你的账号」给所有使用者（[文档：创建 Team Bot]({{< relref "/docs/grok-bot/sources/official/2026-11-13-xai-docs-create-a-team-bot" >}})）。
- 连接器卡片承诺「在做出更改前总会询问」，读取不询问。NewCore 的网关日志记录到 Bot 在无人对话时对已连接应用发起的 31 次读取（[NewCore：无人值守的数据请求]({{< relref "/docs/grok-bot/sources/community/2026-11-17-newcore-unattended-data-requests" >}})）。
- 2026-11 底至 12 月初的变化：MCP 支持页（最后修改 11-27）写明三种传输、OAuth 2.1 等认证方式和 MCP Apps 卡片，令牌同样不进 Bot 的电脑；用户可在桌面端自行添加自定义连接器；12-02 官方公告面向小企业的 12 个连接器，新加 QuickBooks、Google Search Console、Google Analytics、Google Ads（[文档：MCP 支持]({{< relref "/docs/grok-bot/sources/official/2026-11-27-docs-mcp-support" >}})、[docs.x.ai：电脑与应用]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-computer-and-apps" >}})、[小企业连接器]({{< relref "/docs/grok-bot/sources/official/2026-12-02-grok-bot-small-business-connectors" >}})）。
- 外部阻力主要在购物和社交网站：据报道亚马逊阻止 Grok Bot 下单；Grok Bot 用 Web Bot Auth 签名向网站表明身份，并接入了 Shop Pay、Link、X Money 等智能体付款通道。
- 2026-12-03 的官方 Team Bot 搭建指南建议把已有 API 封装成 MCP（指南称 MCP「在 Grok Bot 里也叫 App」），把每用户限额、允许域名、高风险操作审批做成 MCP 里的硬约束，并让 Bot 能读每次调用的审计日志（[搭建 Team Bot 最佳实践]({{< relref "/docs/grok-bot/sources/official/2026-12-03-guide-best-practices-team-bots" >}})）。
- 12 月下旬又多了一条接入路径：12-23 团队成员宣布本地连接器上线，Bot 可直接与用户电脑上的本地 MCP 工具和服务器通信，不必再把服务器托管到远端或经隧道暴露（[本地连接器]({{< relref "/docs/grok-bot/sources/official/2026-12-23-local-connectors" >}})）。商家一侧，12-30 的官方页面首次公开 Grok Bot 请求用 Web Bot Auth 签名，并给出放行方法与商品目录入口（[商家页面]({{< relref "/docs/grok-bot/sources/official/2026-12-30-merchant-portal" >}})）。

## 应用、MCP 与浏览器三条路径

官方文档把「应用（App）」定义为 Bot 与 Gmail、Notion、Slack 等服务协作的结构化方式，「有应用可用时，它比在网站上点来点去更可靠」；没有应用的服务、或应用不提供的可视化流程，交给浏览器（[文档：电脑与应用]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-computer-and-apps" >}})）。据 Cybernews 引用的 x.ai 发布文章，Bot 被设计为「登录并跨应用、工具和网站工作，包括没有现成 API 或 MCP 的平台」（[Cybernews]({{< relref "/docs/grok-bot/sources/media/2026-10-07-cybernews-bank-data-slack" >}})）。Top5Apps 的概括是：Bot 通过 Marketplace 连接器登录用户的工具，「其余一切用电脑控制」（[Top5Apps]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})）。

MCP 一侧与 Cursor 打通。官方指南写明「Grok Bot 支持与 Cursor 相同的 MCP 服务器、插件和技能」（[官方指南：Grok Bot 101]({{< relref "/docs/grok-bot/sources/official/2026-09-11-guide-grok-bot-101" >}})），程序员鱼皮的实测也说两者「是通用的」，内置应用按通信、设计、开发、数据分类，含 Figma、Canva、Vercel、Cloudflare、Supabase、Sentry 等（[鱼皮]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})）。Bot 可以自己在目录中搜索并安装应用，也可以通过 URL 或在其电脑上运行的命令添加目录之外的 MCP 服务器，命令启动的服务器对用户的其他 Bot 也可用（[文档：电脑与应用]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-computer-and-apps" >}})）。

更新日志记录了这条路径的逐步完善（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）：

| 版本 / 日期 | 变化 |
| --- | --- |
| v0.53.0（2026-09-15） | Mac 上可从 Marketplace 连接 1Password |
| v0.67.0（2026-10-02） | Marketplace 更名为 Connect Apps，加分类标签与推荐 |
| v0.70.2（2026-10-11） | 不连 X 账户即可搜索 X、读帖子与资料；Figma、Notion、Canva 等可在聊天中显示为交互式卡片；可用 X Money 或 Stripe Link 付款 |
| 之后各版 | 可用技能上限由 24 个提高到 200 个；使用私有证书颁发机构的自定义 MCP 服务器在用户批准后可用；私有 Tailscale 网络上的 MCP 服务器先建议用 Tailscale Funnel 暴露，后改为提示从 Tailscale 插件连接 tailnet；连接器登录可在开始后最长一小时内完成 |
| v1.4.0（2026-11-30） | 连接 Google Docs、Sheets、Slides 时先提供 Google Drive；无需登录即可读公开的 LinkedIn 个人资料和公司页面；连接 QuickBooks 不再要求开启隐私模式；Mac 上内置的 Obsidian 连接器移除，市场中的保留 |
| v1.6.0（2026-12-01） | 连接 Google Docs、Sheets、Slides 时还询问账户邮箱，没有勾选该产品自身的权限会被拒绝并提示重连 |
| v1.7.0（2026-12-03） | SharePoint 无法添加时说明原因（需要一个团队、团队尚未设置等） |
| v1.9.0（2026-12-08） | 「连接应用」的已安装列表逐行显示状态，连接失败显示「无法连接」；任何提供应用卡片的连接器都可在聊天中显示卡片；连接器登录服务器拒绝 Grok Bot 时说明原因；Bot 资料页列出「共享连接器」；连接 Outlook 后可把整封邮件存为 .eml |
| v1.10.0（2026-12-09） | 被团队管理员阻止的连接器标「已被团队管理员阻止」；被拒绝的登录显示「身份验证失败」并附原因 |
| v1.10.2（2026-12-10） | Team Bot 的 AWS 插件接受 access key、secret、session token 和 region；团队连接器走团队的网络路由；无法注册的连接器改为要求 Client ID 与 Client Secret；较长的连接器调用分段送检，只在某一段需要时才请求批准 |
| v1.11.1（2026-12-11） | 可原地编辑指定的 Google Slides；保存例程前检查所需连接器并请用户补连；Slack 搜索返回 Team Bot 提及 |

截至 12-01 的「电脑与应用」文档，桌面端 Connect apps 底部可「Add a custom connector」，类型为远程 HTTPS（服务器 URL，可选 HTTP 头和 OAuth Client ID/secret）或命令；团队管理员的 MCP 策略拦截时无法保存。添加位于私有网络或使用私有 CA 的服务器前，Bot 会先征求批准。网页授权要在大约 10 分钟内完成，否则从卡片重新开始（[docs.x.ai：电脑与应用]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-computer-and-apps" >}})）。这与更新日志所记「最长一小时内完成」口径不同，文档没有说明是否调整过。

Stacktree 的作者 10-02 在聊天里让 Bot 添加自家的 MCP 服务器：Bot 先出一张审批卡，列出服务器 URL、登录方式和所有 HTTP 标头，批准后连接器属于账号而不是某一个 Bot；在浏览器完成一次 OAuth 登录后，卡片显示「29 个工具，已添加」。作者还发现桌面应用在本机 8787 端口接收登录回调，端口被别的程序占用时登录会停在「未找到」页面（[Grok Bot 详解]({{< relref "/docs/grok-bot/sources/community/2026-08-20-grok-bot-explained-stacktree" >}})）。招聘工具 Sengi 12-11 也以自定义连接器接入，自述「登录一次即可」，这是厂商为自家产品写的文章（[Grok Bot招聘寻源测试]({{< relref "/docs/industry/sources/community/2026-12-11-sengi-grok-bot-recruiting-test" >}})）。

12-07 的 Pages 文档把连接器带进了 Bot 制作的页面：页面上的按钮可以在已连接的应用里执行一次调用（文档举例创建一个 Linear issue），每次按下都要确认，只有页面所有者能用；页面里的数字在打开时从已连接的应用更新，查看者选「允许实时数据」时以查看者自己的连接读取（[docs：制作并分享页面]({{< relref "/docs/grok-bot/sources/official/2026-12-07-docs-make-and-share-a-page" >}})、[docs：页面]({{< relref "/docs/grok-bot/sources/official/2026-12-07-docs-pages" >}})）。

### MCP 支持的范围（2026-11-27 文档）

MCP 支持页逐项列出协议能力（[文档：MCP 支持]({{< relref "/docs/grok-bot/sources/official/2026-11-27-docs-mcp-support" >}})）：

| 方面 | 支持情况 |
| --- | --- |
| 传输 | Streamable HTTP（默认，出站请求来自公布的静态出口 IP）、HTTP+SSE（旧版回退）、stdio（在 Bot 的云端电脑上运行） |
| 认证 | OAuth 2.1 + PKCE（预注册客户端与动态注册）、Client ID Metadata Document、静态 Bearer 令牌与自定义 HTTP 头；「令牌保留在连接器后端，绝不暴露给 Bot 的电脑」；同一插件可有多个实例，各有凭据槽 |
| 原语 | 支持 tools 与 ui:// 资源（最大 8 MiB）；Elicitation 渲染为应用内审批卡片；Prompts 不暴露给模型（改用插件技能）；不支持 Sampling；资源订阅与 MCP Events「计划在 beta 之后支持」 |
| MCP Apps | 聊天内的沙箱 iframe 卡片，兼容 OpenAI Apps SDK；标 readOnlyHint 的工具可直接调用，写入类「需要用户近期的点击」；仅内联显示 |
| 追踪 | 每次调用带会话 ID 与工具调用 ID；Enterprise 可经 Action Recording 导出 MCP 调用的时间、时长与状态 |

推断：卡片内只对写入调用要求点击、读取直接放行，与连接器卡片「在做出更改前总会询问」的口径一致，都是按读写划线（读取不询问的后果见下文授权与凭证一节）。

Bot 还可以把编码工作交给 Cursor 的 Cloud Agent，完成后把报告中的截图、视频、文件拷回 Bot 的电脑并附在回复里，手机端卡片可 **查看 PR** 或 **在 Cursor 中打开**（[文档：文件与结果]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-files-and-results" >}})）。官方称一个工程 Team Bot 引导的 Cursor Project 编排了数百个 Cloud Agents，帮一个五人团队「每天发布超过 100 个 PR」（[Team Bots 发布]({{< relref "/docs/grok-bot/sources/official/2026-09-28-team-bots" >}})）。

推断：与其他跟踪产品相比，Grok Bot 的连接器能力很大程度上是 Cursor 已有基础设施的复用（连接器后端、MCP 与插件体系、团队市场策略、Cloud Agent），这解释了它为何从发布起就偏向开发与企业工具。

2026-11-23 的「Grok Bot 如何工作」文档把三条路径的优先顺序和补位办法写在一处（[文档：Grok Bot 如何工作]({{< relref "/docs/grok-bot/sources/official/2026-11-23-xai-docs-how-grok-bot-works" >}})）：有连接器的服务走应用，「这比在浏览器里一页页点击更可靠」；没有应用时，可以让 Bot 连接该服务的 MCP 服务器；连 MCP 都没有时，tinkabot（市场上的一个 Bot）可以「把 API 包装成由 MCP 服务器和技能组成的插件」，测试后在用户同意时发布。应用的登录信息「留在 Cursor 的服务器上」，Bot 使用应用，但拿不到登录信息。编码工作可以交给 Cursor Cloud Agents，结果附在回复里。

社区的用法印证了这个顺序。Latent Space 的作者在 beta 期用了五天，称连接器靠登录接入，不用装 MCP 的 JSON 配置或粘贴凭据；Freshdesk 不是原生连接器，就在云端浏览器里登录，登录信息从本机 1Password 转过去，再让 Bot 每 15 分钟查一次新工单。作者引 xAI 自己的提醒：浏览器流程可能遇到界面变化、会话过期和 CAPTCHA，有连接器时应当用连接器（[Latent Space 五天体验]({{< relref "/docs/grok-bot/sources/community/2026-09-05-latent-space-five-days-grok-bot" >}})）。企业内部系统则可以经 Tailscale 等集成连接，访问策略「与授权该连接的人的身份绑定」（[会计团队用例]({{< relref "/docs/grok-bot/sources/official/2026-11-16-grok-bot-accounting" >}})）。

## 连接器清单偏向工作场景

12-10 安全文档拆成总览加六个子页后，内置连接器的出站主机表移到 12-04 的「网络与连接」页：GitHub、X、Origin、Gmail、Google Calendar/Drive/Docs/Sheets/Slides/Ads、Outlook 与 Outlook Calendar、OneDrive、Microsoft Teams、Stripe Link、Tailscale、QuickBooks Online、Workday、WhatsApp Business、Zoho，其中 QuickBooks Online、Workday、WhatsApp Business、Zoho 经 `ah-api.merge.dev` 中转（[docs：网络与连接]({{< relref "/docs/grok-bot/sources/official/2026-12-04-docs-network-and-connectivity" >}})）。此前页面依 11 月版安全文档列出的 Power BI、Databricks Genie、BigQuery、Asana、Vanta、Shop Pay 不在这张表里；其中 Power BI、Databricks Genie、Vanta、BigQuery 在帮助中心和「电脑与应用」文档里仍有说明（见下节）。帮助中心另提到 Notion、Slack、1Password、Zoom、SharePoint、Adapter、Robinhood、Intercom、Postiz（[帮助：连接应用]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-connect-apps" >}})）。

官方案例几乎都是团队工作流：

| 场景 | 连接的服务 | 资料 |
| --- | --- | --- |
| 采购 | Slack、Notion、Drive、Gmail、Hex、Ramp，整理出约 125 个在用供应商的工作图 | [采购 Bot]({{< relref "/docs/grok-bot/sources/official/2026-09-04-grok-bot-procurement" >}}) |
| 客服 | Plain（工单）、Linear、Datadog，退款接支付服务商 | [客服 Bot]({{< relref "/docs/grok-bot/sources/official/2026-09-22-grok-bot-customer-support" >}}) |
| 工程、数据 | Notion、Linear、Hex、Datadog、Cursor；Data Bot 用共享只读凭证查询 Databricks | [Team Bots 发布]({{< relref "/docs/grok-bot/sources/official/2026-09-28-team-bots" >}})、[Data Bot]({{< relref "/docs/grok-bot/sources/official/2026-11-02-data-bot" >}}) |
| 销售 | Salesforce、Gong、Ironclad、CPQ 工具 | [销售 Bot]({{< relref "/docs/grok-bot/sources/official/2026-10-27-grok-bot-sales" >}}) |

2026-12-02 官方第一次专门面向小企业介绍连接器（[小企业连接器]({{< relref "/docs/grok-bot/sources/official/2026-12-02-grok-bot-small-business-connectors" >}})）：12 个连接器分四类，财务（QuickBooks、Gusto）、销售与线索（GoHighLevel、HubSpot、Zoho、WhatsApp Business、Jobber）、店铺（Shopify）、增长（Search Console、Analytics、Ads、TikTok Business），其中 QuickBooks 与三个 Google 增长工具是新加的。公告没有写开放档位和地区。文中三个客户自述的用例：四人健身软件公司的财务 Bot 汇总 Stripe、Mercury、QuickBooks 出损益表；营养品公司的 Bot 把大额订单发到与制造商共享的 Slack 频道，再把跟踪单号回写 Shopify 触发客户通知；一家影视公司用 GoHighLevel 给线索发短信。这些都是官方挑选的案例，没有独立验证。

推断：此前的官方案例集中在 xAI 内部和中大型团队（采购、客服、销售、数据），小企业公告把同一套连接器体系往记账、线索、网店方向延伸，与 Team Bot 一起拉宽了面向对象，但接入方式没有变。

个人用户的实测给出相似的图景。产品负责人 James Pember 称 Gmail、日历、Drive、Slack、GitHub 五个原生连接器覆盖了他约 80% 的工作场景（[James Pember]({{< relref "/docs/grok-bot/sources/community/2026-10-04-james-pember-grok-bot-is-really-good" >}})）。Pat Simmons 的咖啡公司模拟实验中，各智能体通过作者自建的 MCP 服务器连接订单后台，并使用 Notion、HubSpot、Asana、GitHub（[Pat Simmons]({{< relref "/docs/industry/sources/community/2026-10-06-pat-simmons-grok-muse-dots" >}})）。Claire Vo 一周测试后的评价（经 Top5Apps 转引）是「连接器是顶级的」（[Top5Apps]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})）。

X 是自家平台，单独处理。2026-08-29 官方推出 X 连接器：没有开发者账号的会代为创建，付费用户可获得免费的 X API 额度，可搜索帖子、读时间线、看提及（[Grok Bot 与 X]({{< relref "/docs/grok-bot/sources/official/2026-08-29-grok-bot-and-x" >}})）。截至 10 月底的文档，不连接 X 账户也能只读搜索公开内容；私信、书签、主页时间线需添加 X 插件登录，而 X 插件需要用户 X 开发者账户里有 API 额度（[文档：电脑与应用]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-computer-and-apps" >}})）。Bloomberg 记者近一个月的实测把 X 和 X Ads 列为 Grok Bot 插件里「值得注意」的两个，称它可以按要求搜索、建议该关注哪些 X 账号、追踪提及并分析关注列表，是五款里「与 X 整合最深」的（[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})）。

## iPhone 连接器与 Apple Health（2026-12-04）

据 9to5Mac 报道，12-04 的 iPhone 应用更新加入 Apple Health 连接器，「在现有的 Calendar、Home、Reminders 等集成之外增加了 Health」；入口在「连接应用」菜单的 iPhone 标签下，只有更新到当日版本才出现（[接入 Apple Health]({{< relref "/docs/grok-bot/sources/media/2026-12-04-grok-bot-apple-health" >}})）。官方渠道只有 Lee Robinson 与 @bot 账号当日的 X 帖和移动端更新日志的 iPhone 1.30.0 条目（据该资料页收录说明）。应用内说明写道：「Grok Bot 可以读取你允许的 Health 数据，如心率、活动和睡眠，在你询问相关内容时读取，并将其发送给 Grok 来回答你。它绝不会更改你的 Health 数据。」授权不是一次性预先给出，「当问题需要用到它时，Grok Bot 会在对话中请求」。

the5krunner 12-10 的文章补充了数据去向：在 Health 应用里关闭访问只停止以后的读取，不删除已经发出去的内容；Grok Bot 的 App Store 隐私标签声明 Health and Fitness 数据与用户身份关联；发给 Grok 的 Health 数据保留多久没有公布，也没有像 OpenAI 那样声明不用于训练。作者还注意到 Grok 聊天应用现在也能设置 Bot，并把健康数据列入 Bot 可用的手机连接器（[Grok Bot 手表与健康数据]({{< relref "/docs/grok-bot/sources/community/2026-12-10-the5krunner-apple-watch-health" >}})）。隐私方面的细节见[隐私]({{< relref "/docs/grok-bot/analysis/privacy" >}})。

推断：此前的连接器几乎都在服务端调用、令牌留在后端；Health 数据只存在手机上，只能由 iPhone 应用读取后上传，这和 Bloomberg 比较 iCloud 邮件与日历时所说 Muse 和 Grok 的邮件与日历整合「只在你的 Mac 开着时才有效」（[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})）一样，属于依赖用户设备在线的一类集成。资料没有说明手机离线时 Bot 的例程能否读取 Health 数据。

## 各连接器的能力边界

帮助中心写明，应用只能做所连账户在该服务里本来就能做的事，「它不能提升你的访问权限，也不能更改共享设置」，并逐个列出限制（[帮助：连接应用]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-connect-apps" >}})）：

- Google Calendar 可读、建、改事件，查空闲，回复邀请，但不能改 Meet 设置或加 Zoom 链接。
- Sheets 可编辑有编辑权限的表格，查看者权限的文件只读。
- Slack 以所连 Slack 用户的身份发帖，只能发到该用户能发帖的频道。
- Gmail 同一时间只能连一个邮箱，「你不能让个人邮箱和工作邮箱同时连接到 Gmail」。
- Power BI 全部只读；Databricks Genie 需管理员先配置 OAuth；Vanta 登录时选美国、欧洲或澳大利亚区域。

Gmail 的说法前后不一。Claire Vo 2026-08-18 的上手评测称可以连接「全部四个 Gmail 账户和全部七个 Slack」，并说仅这一点就让产品对她形成产品市场契合（[Claire Vo]({{< relref "/docs/grok-bot/sources/community/2026-08-18-chatprd-claire-vo-grokbot" >}})）；2026-09-11 的官方指南也说「每个服务可以连接多个账号」（[官方指南：Grok Bot 101]({{< relref "/docs/grok-bot/sources/official/2026-09-11-guide-grok-bot-101" >}})）。而 2026-11-05 的帮助中心明确 Gmail 一次一个邮箱。资料没有说明是功能调整还是仅针对 Gmail 应用的限制。截至 12-01 的文档仍写 Gmail 一次一个邮箱，同时新增「连接第二个账号」一节：Notion 等应用可再连一个账号并加 work、personal 之类的标签，提示语里用标签指定账号；看不到「Add Another Account」的应用不支持（[docs.x.ai：电脑与应用]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-computer-and-apps" >}})）。由此看，多账户是按应用区分的能力，Gmail 属于不支持的一类。

同一页对几个应用补了说明：Stripe 的连接在登录后一段固定时间就结束，需要不时重连；BigQuery 也以 Grok 身份登录 Google，管理员可换用团队自己的 OAuth 客户端；Power BI 渲染需要 Premium、Embedded 或 Fabric 容量（[docs.x.ai：电脑与应用]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-computer-and-apps" >}})）。

文件可在 Bot 的电脑与 Google Drive、OneDrive、SharePoint、Gmail、Outlook 之间搬运；Google 文档类文件到达时转为 docx、xlsx、pptx 或 png，保存到 Google Drive 总是新建文件，OneDrive、SharePoint 遇同名文件会拒绝，除非要求覆盖（[文档：文件与结果]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-files-and-results" >}})）。

## 授权、凭证与失效处理

**令牌不进电脑。** 应用登录信息不会落在 Bot 的电脑上，OAuth 令牌保存在 Cursor 的连接器后端，Bot 调用工具时不会收到它们（[文档：工作方式]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-work" >}})）。12 月改版的文档说法相同，只是把存放处写成 Grok Build 的连接器后端或 SpaceXSI 服务器：「OAuth 令牌永远不会到达 Bot 或其计算机」（[文档：Teams 与 Enterprise]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-teams" >}})、[文档：安全总览]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-security" >}})、[docs：数据与隐私]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-data-and-privacy" >}})）。连接器把数据发给所连服务后，按该服务自己的条款处理（[docs：数据与隐私]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-data-and-privacy" >}})）。连接是账号级的，对该账号下所有 Bot 可用；某个 Bot 不该用某邮箱时只能断开 Gmail（[帮助：连接应用]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-connect-apps" >}})）。推理钩子文档则提醒，模型放进 `AddMcpServer` 调用里的凭据不会被脱敏（[文档：推理钩子]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-inference-hooks" >}})）。

**网站登录的顺序。** 先用 Vault，再用已连接的密码管理器，最后用聊天里的安全表单询问用户；单点登录、通行密钥、验证码等交给用户接管（[文档：工作方式]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-work" >}})）。Vault 可从 1Password、Chrome、Safari、Firefox、Bitwarden、LastPass 等的 CSV 导出导入，文件「在你的电脑上读取，从不上传」且须小于 5 MB（[文档：Vault]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-vault" >}})）。1Password 新集成逐步推出，需 1Password 8.12.42 以上，只适用个人和 Family 账户：每次登录在 1Password 中批准后填入 Bot 的浏览器，Bot 看不到值；只提供个人保险库（家庭版称 Private）的登录，不提供共享保险库，不填支付卡；不再使用服务账户，旧用户需重连（[帮助：连接应用]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-connect-apps" >}})、[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。

**企业账户的门槛。** Grok Bot 以「Grok」而不是 Cursor 的身份登录 Google，公司 Google Workspace 管理员需在 API 控制中把 Grok 设为受信任，换浏览器无法绕过；Microsoft 365 的 Outlook、日历、OneDrive、Teams 同样需管理员批准（[文档：电脑与应用]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-computer-and-apps" >}})、[帮助：连接应用]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-connect-apps" >}})）。

**状态与失效。** 「已添加」只表示应用已安装，不代表已登录，状态还有「需要验证」「已断开」，可重新连接（[帮助：连接应用]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-connect-apps" >}})）。更新日志记录了一系列失效处理：连接器需要无法请求的权限时，Bot 会说明重新连接也无济于事；Google 限流时保持连接、建议稍后重试（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。帮助中心列出两个未解决的已知问题：Zoom 授权报错 4700，「目前没有变通方法」；SharePoint 应用级权限报 AADSTS50011，只能改用委托权限（[帮助：连接应用]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-connect-apps" >}})）。

用户侧的感受与此相符。投资人用户 Puranik 提到 Gmail 登录状态「大约两三天就过期」，要重新登录和二次验证（[特工宇宙]({{< relref "/docs/industry/sources/community/2026-11-10-tegongyuzhou-investor-daily-life" >}})）。从上下文看，这指 Bot 浏览器里的网页登录，而不是 OAuth 应用；资料没有区分。

2026-11 有两份社区报告涉及连接器的授权：

- **读取不询问。** NewCore 把两个 Bot 经自家 MCP 网关接入邮件、日历、Notion、CRM 等，每次调用都要人批准。网关记录到 Bot 在无人对话时发起 31 次读取，全部因无人批准被拒，Bot 也没有报告被拒。作者指出，连接器卡片承诺「在做出更改前总会询问」，但读取前不询问；而每个读取工具旁边都有同一连接器的写入工具，如 `get_events` 旁边的 `manage_event`（[NewCore：无人值守的数据请求]({{< relref "/docs/grok-bot/sources/community/2026-11-17-newcore-unattended-data-requests" >}})）。
- **网关令牌明文。** Profero 称连接器凭据留在厂商服务器上，「这是对的」；但授权沙箱调用连接器的网关令牌以明文经过代理，攻击者拿到它就能借 Bot 自己的连接器读邮件、文件和日历（[Profero：沙箱 rootkit]({{< relref "/docs/grok-bot/sources/community/2026-11-08-profero-rootkit-in-grok-bot" >}})）。

两篇的细节见[安全]({{< relref "/docs/grok-bot/analysis/security" >}})。

12-04 至 12-08 拆出的安全子页给了部分回应，但没有改变读取不询问的默认：管理员可以把每个连接器限定为只读工具或指定工具，推荐配置建议把只需查东西的连接器（如 CRM、工单工具）设为只读（[docs：网络与连接]({{< relref "/docs/grok-bot/sources/official/2026-12-04-docs-network-and-connectivity" >}})、[docs：推荐配置]({{< relref "/docs/grok-bot/sources/official/2026-12-04-docs-recommended-configuration" >}})）；Auto-review 作为第二个模型在连接器调用运行前检查，放行、询问用户或阻止，默认开启、成员可关，Enterprise 可强制开启（[docs：审批与自动审查]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-approvals-and-auto-review" >}})）；Enterprise 开启 Action Recording 后，每次连接器调用以 `cursor.grok_bot.mcp_tool_call` 事件记下服务器、工具、结果与时长，但默认关闭，事件本身不含工具参数与结果；参数与结果要另开「对话内容」导出（`cursor.conversation.tool_io`，每侧上限 8 KiB）（[docs：日志与审计]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-logging-and-audit" >}})）。推断：只读限制挡住的是 NewCore 指出的读取工具旁就是写入工具这一隐患，挡不住无人对话时的读取本身；读取了什么，个人用户仍看不到记录。

## 团队管理沿用 Cursor 的策略

Teams 与 Enterprise 的连接器策略继承自 Cursor 的团队市场，被阻止的连接器显示为「Disabled by team admin」；「把连接器推送给成员，无论是强制的还是默认开启的，都不可用」（[文档：Teams 与 Enterprise]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-teams" >}})、[文档：安全 FAQ]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-security-faq" >}})）。插件在 Team Bot 上可由每个成员各自连接，也可为整个团队配置（[Team Bots 发布]({{< relref "/docs/grok-bot/sources/official/2026-09-28-team-bots" >}})）。

连接器策略与网络策略是两层：阻止一个应用不会阻止该服务的网站，关闭网页路径需要仅限 Enterprise 的 Network Controls（[文档：安全 FAQ]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-security-faq" >}})）。在允许列表模式下，另有「Apply to MCP servers」开关（默认关闭），开启后远程 MCP 服务器和内置连接器的出站主机也须在允许列表内。12-04 的「网络与连接」页解释了原因：连接器由 SpaceXSI 服务器调用，不经 Bot 电脑的网络，默认不受电脑的允许列表约束；开关打开后不匹配的连接器被拒，成员会看到该申请放行哪个目的地，组继承这一设置且无法关闭（[docs：网络与连接]({{< relref "/docs/grok-bot/sources/official/2026-12-04-docs-network-and-connectivity" >}})、[文档：Teams 与 Enterprise]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-teams" >}})）。

浏览器路径本身有两层控制。一层管去不去：Network Controls 用允许列表或被屏蔽站点约束电脑上的 shell 命令与浏览器、WebFetch 和已连接的应用，被屏蔽站点只收主机名，团队与组合计至多 50 个，文档写明匹配「是按主机名尽力而为，不是安全边界」（[docs：网络与连接]({{< relref "/docs/grok-bot/sources/official/2026-12-04-docs-network-and-connectivity" >}})）。另一层管进了网站之后做什么：Auto-review 和「先询问」「自动允许」规则也覆盖浏览器里的操作，官方提醒避免「允许浏览器里的一切」这类宽泛规则（[docs.x.ai：审批、安全与隐私]({{< relref "/docs/grok-bot/sources/official/2026-10-29-xai-docs-approvals-security-and-privacy" >}})），但规则「指导审查器，不是硬性拦截」（[docs：审批与自动审查]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-approvals-and-auto-review" >}})）。与 Dots 的网站允许与屏蔽列表、Muse 的询问与按网站放行相比，Grok Bot 对网站内的具体操作多了一层由模型判断的检查，但三家都没有按网站设只读这样的硬性限制（[Dots：连接器]({{< relref "/docs/dots/analysis/connectors" >}})、[Muse：连接器]({{< relref "/docs/muse/analysis/connectors" >}})）。

2026-11-13 至 11-16 的 Team Bot 文档写明了团队里的连接器归属（[文档：创建 Team Bot]({{< relref "/docs/grok-bot/sources/official/2026-11-13-xai-docs-create-a-team-bot" >}})、[文档：Team Bots]({{< relref "/docs/grok-bot/sources/official/2026-11-16-xai-docs-team-bots" >}})）：

| 场景 | 用谁的连接器 |
| --- | --- |
| 共享聊天（Slack 频道、群聊） | 默认用所有者添加的应用和密钥；要用请求者自己的应用，先用 Allow 卡征求同意 |
| 成员自己与 Team Bot 的聊天 | 可以用成员自己的应用，同样先征求同意 |
| 共享连接器 | 管理员开启 Allow Shared Logins 后，所有者或 Manager 可选「使用个人账号」或「共享你的账号」；后者让所有与 Bot 交谈的人「通过你的账号行动」，包括做出更改；有些应用允许 Bot 用自己的账号；只有账号所属的 Manager 能重新连接 |
| 重置 | 「清除连接器偏好」让所有 Team Bot 重新询问用哪个账号 |

在 Microsoft Teams 里，Bot 经用户的 OneDrive 发送文件（[文档：Microsoft Teams]({{< relref "/docs/grok-bot/sources/official/2026-11-12-xai-docs-microsoft-teams" >}})）。

12 月的安全文档改了共享聊天这一格。12-08 的审批文档写明，Slack 频道、讨论串或群聊在 Bot 的共享电脑上运行，只用所有者或 Manager 添加的连接器，谁审批一栏写「没有人能」；队友自己的聊天才会在询问后用该成员的账号（[docs：审批与自动审查]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-approvals-and-auto-review" >}})）。12-10 版安全总览同样写共享场景下「只有所有者或 Manager 添加的连接器和密钥」（[文档：安全总览]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-security" >}})）。文档没有说明这是功能调整还是表述收紧。由于 Team Bot 能让队友用到自己没有的连接器，推荐配置要求管理员在连接器策略里限制谁能用每个连接器，并逐个问所有者添加了哪些连接器与秘密（[docs：推荐配置]({{< relref "/docs/grok-bot/sources/official/2026-12-04-docs-recommended-configuration" >}})）。审计日志对所有团队始终开启（只有 Enterprise 能读），连接器相关事件有 `mcp_server_config`、`mcp_authentication`、`team_marketplace`，以及 Manager 在 Team Bot 上共享自己连接器登录时的 `grok_bot_delegated_credential`（[docs：日志与审计]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-logging-and-audit" >}})）。

推断：由于 Bot 有一台带浏览器的云端电脑，单靠连接器策略管不住数据流向；企业要真正收口，需要 Enterprise 档的网络控制。这也意味着连接器策略在 Teams 档更多是在规范推荐的用法。

## 模板与市场

官方 Bot 市场中的模板（如 Haggle Bot）可复制导入，但原有插件要重新安装，MCP 服务器、脚本等非标准插件不随模板带走，模板也不含秘密（[官方指南：模板]({{< relref "/docs/grok-bot/sources/official/2026-09-08-guide-templates" >}})）。Puranik 称市场里「几百个 bot，且大多免费」（[特工宇宙]({{< relref "/docs/industry/sources/community/2026-11-10-tegongyuzhou-investor-daily-life" >}})）。Bot 市场本身的上架、审核或分成机制，资料没有提到。

插件一侧有一条公开渠道，但属于 Grok Build 而不是 Grok Bot。据 Stacktree 的作者，xAI 的 Grok Build 插件市场约 2026-06-11 以测试版上线，基于 MCP，规模小且经过筛选，「截至 2026 年 8 月 20 日共列出 19 个插件」；上架方式是向 `xai-org/plugin-marketplace` 仓库提交公开的拉取请求，经 CI 和代码所有者审核，测试版以来的几百个第三方拉取请求大多仍未合并（[Grok Bot 详解]({{< relref "/docs/grok-bot/sources/community/2026-08-20-grok-bot-explained-stacktree" >}})）。Grok Bot 与 Grok Build（原 Cursor）共用 MCP 与插件体系，但这个市场里的插件是否出现在 Grok Bot 的「连接应用」目录，文章没有说明。

数量说法不一：Puranik 说几百个，2026-11 一篇社区安装实测记录的 Marketplace 分 Sales、Marketing、Operations、Personal 四类，测试时约 35 个 Bot。作者还发现，即使在「From Grok Bot Team」分区，有些模板的创建者是个人而不是 xAI；公开模板会暴露其设置、技能和例程；导入模板「不会自行连接任何内容」，由 Bot 询问要连哪些应用（[实测：Grok Bot 指南]({{< relref "/docs/grok-bot/sources/community/2026-11-15-grok-bot-setup-running-bots-office" >}})）。

## 网站拦截与智能体身份

据 Not a Tesla App 转述一位 X 用户的帖子，亚马逊在阻止 Grok Bot 下单；Musk 此前对屏蔽的回应是让用户的 Bot 去别的商店买，这次回复「Maybe we should start a competitor to Amazon」，文章强调这不是正式宣布（[Not a Tesla App]({{< relref "/docs/grok-bot/sources/media/2026-10-15-notateslaapp-amazon-blocked" >}})）。36 氪转述 The Verge 称，xAI 的 Grok 与 Muse、Instinct、Dots 一样无法访问亚马逊（[36 氪]({{< relref "/docs/industry/sources/media/2026-10-21-36kr-agents-blocked" >}})）。Puranik 也提到 LinkedIn 明文禁止 bot，Zillow、亚马逊会直接把 Agent 挡回；而 2026-11-30 的 v1.4.0 写明 Bot 无需登录即可读取公开的 LinkedIn 个人资料和公司页面（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})），资料没有说明这是经 LinkedIn 同意的接口还是网页读取（[特工宇宙]({{< relref "/docs/industry/sources/community/2026-11-10-tegongyuzhou-investor-daily-life" >}})）。

在身份上，社区作者 nightd 发现 Grok Bot 的浏览器请求带 Web Bot Auth 签名（`Signature`、`Signature-Input`、`Signature-Agent` 请求头），签名由 Cursor 的 API 提供、通过 CDP 注入 Chrome，`Signature-Agent` 为 `cursorusercontent.com`；作者还引 Cloudflare 博客称，自 2026-09-15 起 Cloudflare 默认允许 AI 爬虫（[nightd]({{< relref "/docs/grok-bot/sources/community/2026-10-07-nightd-impersonating-grok-bot" >}})）。

支付侧，更新日志写明 Bot 可用 X Money、Stripe Link 付款，Link 一次性卡仅在美国和加拿大提供，后续加入 Shop Pay（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。据 All Things Muse 转述 The Defiant，Shopify 的 Shop Pay 智能体结账首批支持 Muse、Claude Duet、Grok Bot、Instinct（[All Things Muse]({{< relref "/docs/industry/sources/media/2026-10-31-allthingsmuse-shop-pay-off-platform" >}})）。WIRED 记者的午餐测试中，Grok Bot 通过 DoorDash 下单（[WIRED]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})）。

## 2026-11 的第三方数字

- Offhand 的对照表写连接器「约 400 个」，取自 Cursor 插件目录，另可接用户自己的 MCP 服务器。这一格标为该站自家实测所见，对照的 Duet 是 6,000 以上（[Offhand：五款并排对照]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}})）。AI Engineer Insights 把「想要接受自定义 MCP 服务器的托管智能体」列为选 Grok Bot 的情形（[AI Engineer Insights：Muse 的 9 款替代品]({{< relref "/docs/industry/sources/media/2026-11-25-meta-muse-alternatives-9-agents" >}})）。
- a16z 与 The Prompting Company 在 2026-10-22 至 11-08 的购物测试中，Grok Bot 在 5% 的运行里主动提出连接应用，Instinct、Muse、Dots 都不到 1%。据活动日志，Grok Bot 的搜索用 Exa；结账用 Stripe 的 Link 钱包（[a16z：B2A 经济]({{< relref "/docs/industry/sources/community/2026-11-23-b2a-economy-how-agents-buy" >}})）。作者的结论是智能体目前主要靠自有目录和浏览器操作，外部连接器用得少。
- 一位作者用同样六项工作任务对比 Grok Bot 与 Claude Duet，结果 25 比 16，作者自己说这「主要是一个连接器分数」：Grok Bot 接了工作 Gmail、日历和 Slack，晨间简报里还带出 Notion 提及与 Linear 工单，Duet 只接了 Slack 和个人 Gmail；双方看到相同数据时谁判断更好没有测（[六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}})）。
- 访谈中 Ugarte 说目标「不是重建所有的 B2B SaaS」，而是让 Bot 进入这些工具里工作，以后还要加入会议、出现在 Google Docs 里。市场团队把 Google Ads 和 Facebook Ads 的登录账号与预算交给了 Bot（[YC 核心团队访谈]({{< relref "/docs/grok-bot/sources/media/2026-11-14-rise-of-ai-coworkers" >}})）。

## 2026-12 的第三方观察

- Bloomberg 记者近一个月实测五款智能体，写 Grok Bot 插件「超过 500 个」，对照 Dots 超过 10,000 个；作者改 Google 密码导致 Google Calendar 连接断开时，Grok Bot 立刻发出了通知（[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})）。这与 11 月 Offhand 的约 400 个都不是官方数字。
- 几份 12 月的横评只列常见连接（Gmail、Google Calendar、Slack、Notion、Google Drive、X 等），没有新的实测数据（[四款横评：谁值得付费]({{< relref "/docs/industry/sources/community/2026-12-02-dots-muse-duet-grok-bot-compared" >}})、[NeatRead 四款实测对照]({{< relref "/docs/industry/sources/community/2026-12-12-neatread-duet-dots-muse-grok" >}})）。

- Feisworld 作者用 Grok Bot 做纪录片时，Bot 跨 Dropbox 和 Google Photos 取访谈素材与照片，连上 ElevenLabs 生成克隆声音旁白，最后直接在 Instagram 排期 Reels 并同步到 Facebook；同一批素材换到 Claude Duet 时，授权 Dropbox 文件夹后始终读不到文件（[Feisworld：纪录片长测]({{< relref "/docs/grok-bot/sources/community/2026-12-13-feisworld-grok-bot-documentary" >}})）。文中没有写这几项是经内置连接器还是 MCP、浏览器接入。

## 2026-12-03 官方指南：把防护做进 MCP

官方 12-03 发布的 Team Bot 搭建指南（作者为团队成员 Eric Zakariasson）以 SpaceXSI 内部一个开通账号与订阅的 Team Bot 为例，第一步就是连接器（[搭建 Team Bot 最佳实践]({{< relref "/docs/grok-bot/sources/official/2026-12-03-guide-best-practices-team-bots" >}})）：

- **封装已有 API。** 原工具是有后端 API 的网页应用，封装成 MCP 即可沿用现有的登录与权限。不想自己搭的可以交给 Bot 模板 Tinkabot：它把 API 变成 MCP 服务器与 skills，在本地测试后「打包成一个可与团队共享的插件」。
- **规则写进工具，不靠 Bot 记住。** 指南写「不要指望 Bot 记住所有规则」，把每用户限额、允许域名、高风险操作审批做成硬约束，「让工具根本做不出错事」；调用被拦截时要告诉 Bot 失败原因和下一步，返回结果附上剩余数量等状态，省去再查一次。
- **审计日志给 Bot 读。** 记录每次调用由谁请求、调用了什么、结果如何，并让 Bot 能访问，以便它自查表现、回答「账号创建了吗？」。Bot 还能调用内部的分析 Bot Databot 做更深入的调查。

这些是写给拥有底层 API 的团队的做法，审计日志和防护由自建的 MCP 服务器实现，不是 Grok Bot 平台提供的功能。

## 2026-12 下旬：本地连接器、商家目录与新应用

**本地连接器（12-23）。** 官方团队成员的 X 帖写道：「现在，你的 bot 可以直接与运行在你电脑上的本地 MCP 工具和服务器通信」，此前连接自定义 MCP 服务器要托管在远端，或者经隧道暴露到互联网（[本地连接器]({{< relref "/docs/grok-bot/sources/official/2026-12-23-local-connectors" >}})）。资料库只收到帖文的开头，权限、凭证存放等细节未能复核。可以旁证的是更新日志 v1.12.1（12-16）：企业团队和组织管理员可以设置桌面本地连接器模式、localhost 允许列表和远程触发器，标为 Enterprise（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。

推断：MCP 服务器现在有三个运行位置，远端 URL、共用的云端计算机（stdio），以及用户自己的电脑。后者让只在本机可用的软件也能接入，代价是电脑须在线，而且 Bot 的工具调用会直接作用于用户的机器。

**新应用与触发（12-14 至 12-20）。** 更新日志列出：新邮件到达已连接的 Outlook 账户时可启动例程；可连接 OneNote 读写笔记本、分区和页面；可从 Outlook 与 Greenhouse 下载附件；已有连接器的网站优先走连接器；在消息框输入 @ 加应用名，能找到尚未连接的应用（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。

**商家侧：Web Bot Auth 有了官方说明（12-30）。** 商家页面写「Grok Bot 使用 Web Bot Auth 为其请求签名」，签名代理为 `https://cursorusercontent.com`，并给出密钥目录地址，请商家在 CDN 或 bot 管理器中放行；商家还可登录门户认领网站、添加商品目录（[商家页面]({{< relref "/docs/grok-bot/sources/official/2026-12-30-merchant-portal" >}})）。这与 nightd 10 月的社区发现一致，此前只有这一个来源。页面没有提到 nightd 报告的签名伪造问题（见[安全]({{< relref "/docs/grok-bot/analysis/security" >}})）。

**购物实测：换一家店继续。** Deepwater 的测试里，Amazon 是唯一没有任何智能体完成结账的商家，它的页面告诉 Grok，未经授权的 AI agent 继续访问违反使用条件；Grok Bot 把订单转到 Target 完成。九次购买它完成八次，是唯一完成 Target 订单的产品（[Deepwater 六款实测]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})）。推断：亚马逊的拦截到 12 月仍未解除，但对用户的影响部分被换店抵消。

**1Password 与 X。** Matt 11 月试用时 1Password 连接器不可用，帮助页当时写不支持商业账户，他改在虚拟机上安装 1Password 命令行工具（[Matt 的长期评测]({{< relref "/docs/grok-bot/sources/community/2026-12-22-marketer-matt-review" >}})）。Ken Mazaika 则因为 Grok Bot 能直接访问 X、不必为 X API 按量付费，才在 Hermes 与 OpenClaw 之外留下它（[第三个智能体]({{< relref "/docs/grok-bot/sources/community/2026-12-29-grokbot-third-agent-review" >}})）。

**第三方连接器对测。** Social Scraper 把自家连接器接到 Grok Bot 与 Muse 上，12-28 跑四项相同任务，两边全部完成，点数互有高低（[Social Scraper 对测]({{< relref "/docs/industry/sources/community/2026-12-30-grok-bot-vs-muse-tested" >}})，厂商自测，每项各一次）。

## 资料缺口

- 连接器总数与完整目录（第三方口径约 400 与超过 500 个并存）；第三方开发者能否上架 Grok Bot 的应用或 Bot 模板，审核与分成规则；Grok Build 插件市场与「连接应用」目录的关系。
- Gmail 多账户的变化：早期评测和 09-11 官方指南说可连多个，11-05 帮助中心说一次一个，缺官方变更说明。
- 亚马逊拦截的官方回应，以及 xAI 与零售、社交平台（LinkedIn、Zillow 等）是否有合作或授权。
- 连接器调用的失败率、限流、配额（X API 免费额度的具体数量）。
- 本地连接器的官方文档：权限粒度、凭证存放、开放套餐（资料库只收到 X 帖开头）。
- Web Bot Auth 已有官方说明（12-30 商家页面），但没有回应签名伪造报告；有多少网站据此放行，没有资料。
- 无人对话时的读取类调用：Auto-review 是否检查只读调用；个人用户能否查看 Bot 后台读取了什么（Action Recording 仅限 Enterprise 且默认关闭）。
- 共享聊天里能否用请求者自己的应用：11-16 Team Bot 文档与 12-08 审批文档说法不同，缺变更说明。
- Apple Health 数据的保留期限、是否用于训练；手机离线时例程能否读取；Android 是否有对应的健康连接器。
- 11 月版安全文档列出的 Asana、Shop Pay 等内置连接器，在 12 月主机表里不再出现，是否仍内置。
- tinkabot 生成的插件由谁审核、是否进入公开市场。
- 小企业连接器的开放档位与地区；Marketplace 模板的数量与审核（社区实测约 35 个，有个人创建者混在官方分区）。
- 读取公开 LinkedIn 页面的方式与授权。

## 主要资料

**官方**
- [文档：电脑与应用]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-computer-and-apps" >}})：应用与浏览器的分工、自加 MCP、Google 身份、1Password。
- [帮助：连接应用]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-connect-apps" >}})：各连接器能力边界、管理员批准、已知问题。
- [文档：安全总览]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-security" >}})、[文档：安全 FAQ]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-security-faq" >}})、[文档：Teams 与 Enterprise]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-teams" >}})：令牌存放、团队策略与网络策略。
- [文档：工作方式]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-work" >}})、[文档：Vault]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-vault" >}})、[文档：文件与结果]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-files-and-results" >}})、[文档：推理钩子]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-inference-hooks" >}})：登录顺序、文件搬运、Cloud Agent。
- [更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})：连接器相关功能的版本变化。
- [Grok Bot 与 X]({{< relref "/docs/grok-bot/sources/official/2026-08-29-grok-bot-and-x" >}})、[官方指南：Grok Bot 101]({{< relref "/docs/grok-bot/sources/official/2026-09-11-guide-grok-bot-101" >}})、[官方指南：模板]({{< relref "/docs/grok-bot/sources/official/2026-09-08-guide-templates" >}})：X 连接器、多账户、模板。
- [采购 Bot]({{< relref "/docs/grok-bot/sources/official/2026-09-04-grok-bot-procurement" >}})、[客服 Bot]({{< relref "/docs/grok-bot/sources/official/2026-09-22-grok-bot-customer-support" >}})、[Team Bots 发布]({{< relref "/docs/grok-bot/sources/official/2026-09-28-team-bots" >}})、[销售 Bot]({{< relref "/docs/grok-bot/sources/official/2026-10-27-grok-bot-sales" >}})、[Data Bot]({{< relref "/docs/grok-bot/sources/official/2026-11-02-data-bot" >}})：各团队场景的连接组合。

**媒体**
- [Cybernews]({{< relref "/docs/grok-bot/sources/media/2026-10-07-cybernews-bank-data-slack" >}})：引用发布文章对无 API 平台的说法。
- [Not a Tesla App]({{< relref "/docs/grok-bot/sources/media/2026-10-15-notateslaapp-amazon-blocked" >}})、[36 氪]({{< relref "/docs/industry/sources/media/2026-10-21-36kr-agents-blocked" >}})：亚马逊拦截。
- [All Things Muse]({{< relref "/docs/industry/sources/media/2026-10-31-allthingsmuse-shop-pay-off-platform" >}})、[WIRED]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})：Shop Pay 首批支持、DoorDash 下单。

**社区**
- [Claire Vo]({{< relref "/docs/grok-bot/sources/community/2026-08-18-chatprd-claire-vo-grokbot" >}})、[James Pember]({{< relref "/docs/grok-bot/sources/community/2026-10-04-james-pember-grok-bot-is-really-good" >}})、[鱼皮]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})：多账户、原生连接器覆盖面、与 Cursor 通用。
- [Pat Simmons]({{< relref "/docs/industry/sources/community/2026-10-06-pat-simmons-grok-muse-dots" >}})、[Top5Apps]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})、[特工宇宙]({{< relref "/docs/industry/sources/community/2026-11-10-tegongyuzhou-investor-daily-life" >}})：实测中的连接用法、登录过期、Bot 市场。
- [nightd]({{< relref "/docs/grok-bot/sources/community/2026-10-07-nightd-impersonating-grok-bot" >}})：Web Bot Auth 签名。

**2026-11-28 增量**

- [文档：Grok Bot 如何工作]({{< relref "/docs/grok-bot/sources/official/2026-11-23-xai-docs-how-grok-bot-works" >}})：三条路径的顺序与 tinkabot 补位。
- [文档：创建 Team Bot]({{< relref "/docs/grok-bot/sources/official/2026-11-13-xai-docs-create-a-team-bot" >}})、[文档：Team Bots]({{< relref "/docs/grok-bot/sources/official/2026-11-16-xai-docs-team-bots" >}})：Team Bot 的连接器归属与共享登录。
- [NewCore：无人值守的数据请求]({{< relref "/docs/grok-bot/sources/community/2026-11-17-newcore-unattended-data-requests" >}})、[Profero：沙箱 rootkit]({{< relref "/docs/grok-bot/sources/community/2026-11-08-profero-rootkit-in-grok-bot" >}})：读取不询问、网关令牌明文。
- [Latent Space 五天体验]({{< relref "/docs/grok-bot/sources/community/2026-09-05-latent-space-five-days-grok-bot" >}})：beta 期的连接器与浏览器登录实测。

**2026-11-30 增量**

- [Offhand：五款并排对照]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}})、[AI Engineer Insights：Muse 的 9 款替代品]({{< relref "/docs/industry/sources/media/2026-11-25-meta-muse-alternatives-9-agents" >}})：连接器数量与自定义 MCP。
- [a16z：B2A 经济]({{< relref "/docs/industry/sources/community/2026-11-23-b2a-economy-how-agents-buy" >}})：购物测试中的连接应用比例、Exa 与 Link 钱包。
- [YC 核心团队访谈]({{< relref "/docs/grok-bot/sources/media/2026-11-14-rise-of-ai-coworkers" >}})：进入现有工具、广告账号交给 Bot。

**2026-12-04 增量**

- [文档：MCP 支持]({{< relref "/docs/grok-bot/sources/official/2026-11-27-docs-mcp-support" >}})、[docs.x.ai：电脑与应用]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-computer-and-apps" >}})：MCP 协议支持范围、自定义连接器、第二个账号与各应用说明。
- [小企业连接器]({{< relref "/docs/grok-bot/sources/official/2026-12-02-grok-bot-small-business-connectors" >}})：小企业 12 个连接器与客户用例。
- [更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})：v1.4.0–v1.7.0 的连接器变化。
- [实测：Grok Bot 指南]({{< relref "/docs/grok-bot/sources/community/2026-11-15-grok-bot-setup-running-bots-office" >}})：Marketplace 模板的数量与创建者。
- [六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}})：六项任务对比中连接器决定分差。

**2026-12-05 增量**

- [搭建 Team Bot 最佳实践]({{< relref "/docs/grok-bot/sources/official/2026-12-03-guide-best-practices-team-bots" >}})：MCP 封装、内置防护、审计日志与 Tinkabot。

**2026-12-13 增量**

- [docs：网络与连接]({{< relref "/docs/grok-bot/sources/official/2026-12-04-docs-network-and-connectivity" >}})、[docs：推荐配置]({{< relref "/docs/grok-bot/sources/official/2026-12-04-docs-recommended-configuration" >}})、[docs：审批与自动审查]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-approvals-and-auto-review" >}})、[docs：数据与隐私]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-data-and-privacy" >}})、[docs：日志与审计]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-logging-and-audit" >}})、[文档：安全总览]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-security" >}})：12 月拆分后的安全子页，主机表、按工具放行、Auto-review、共享聊天的连接器、审计事件与令牌存放。
- [docs：制作并分享页面]({{< relref "/docs/grok-bot/sources/official/2026-12-07-docs-make-and-share-a-page" >}})、[docs：页面]({{< relref "/docs/grok-bot/sources/official/2026-12-07-docs-pages" >}})：页面按钮调用连接器、实时数据。
- [更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})：v1.9.0–v1.11.1 的连接器变化。
- [接入 Apple Health]({{< relref "/docs/grok-bot/sources/media/2026-12-04-grok-bot-apple-health" >}})、[Grok Bot 手表与健康数据]({{< relref "/docs/grok-bot/sources/community/2026-12-10-the5krunner-apple-watch-health" >}})：Apple Health 连接器与数据去向。
- [Grok Bot 详解]({{< relref "/docs/grok-bot/sources/community/2026-08-20-grok-bot-explained-stacktree" >}})、[Grok Bot招聘寻源测试]({{< relref "/docs/industry/sources/community/2026-12-11-sengi-grok-bot-recruiting-test" >}})：自定义 MCP 连接器实测、Grok Build 插件市场。
- [Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})、[四款横评：谁值得付费]({{< relref "/docs/industry/sources/community/2026-12-02-dots-muse-duet-grok-bot-compared" >}})、[NeatRead 四款实测对照]({{< relref "/docs/industry/sources/community/2026-12-12-neatread-duet-dots-muse-grok" >}})：插件数量、断线通知、X 整合。
- [Feisworld：纪录片长测]({{< relref "/docs/grok-bot/sources/community/2026-12-13-feisworld-grok-bot-documentary" >}})：Dropbox、Google Photos、ElevenLabs、Instagram 的实际使用。

**2027-01-01 增量**

- [本地连接器]({{< relref "/docs/grok-bot/sources/official/2026-12-23-local-connectors" >}})、[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})：本地连接器、Outlook、OneNote 与 Greenhouse。
- [商家页面]({{< relref "/docs/grok-bot/sources/official/2026-12-30-merchant-portal" >}})：Web Bot Auth 放行方法与商品目录。
- [Deepwater 六款实测]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})、[Matt 的长期评测]({{< relref "/docs/grok-bot/sources/community/2026-12-22-marketer-matt-review" >}})、[第三个智能体]({{< relref "/docs/grok-bot/sources/community/2026-12-29-grokbot-third-agent-review" >}})、[Social Scraper 对测]({{< relref "/docs/industry/sources/community/2026-12-30-grok-bot-vs-muse-tested" >}})：购物拦截、1Password、X 访问与连接器对测。
