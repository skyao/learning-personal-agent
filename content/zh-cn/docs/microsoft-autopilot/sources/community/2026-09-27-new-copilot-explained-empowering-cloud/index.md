---
title: "新 Copilot 详解：Home、Code 与 Autopilot"
linkTitle: "新 Copilot 详解"
date: 2026-09-27
originalTitle: "The New Copilot Explained: Home, Code and Autopilot, and what it means for Microsoft 365 admins"
sourceUrl: "https://empowering.cloud/the-new-copilot-explained-home-code-and-autopilot-and-what-it-means-for-microsoft-365-admins/"
reprintUrl: "https://web.archive.org/web/20260928035135/https://empowering.cloud/the-new-copilot-explained-home-code-and-autopilot-and-what-it-means-for-microsoft-365-admins/"
altUrls: []
author: "Tom Arbuthnot"
publisher: "Empowering.Cloud"
language: en
fidelity: 转载全文
translation: 已翻译
collectedAt: 2026-11-28
tags: [发布, 开放与价格, 运行环境]
products: [microsoft-autopilot]
dateNote: "原站返回 403，依据 2026-09-28 03:51 UTC 的 Wayback 快照存档；JSON-LD datePublished 与 dateModified 均为 2026-09-27"
---

{{< source-info >}}

**收录说明**：Empowering.Cloud 的独立分析，原站返回 403，依据 Wayback 快照存档，fidelity 为「转载全文」；作者 Tom Arbuthnot 依据 9 月 25 日官方发布与 9 月 24 日西雅图闭门客户活动后的消息撰写；删去了作者头像与名片、文末的 newsletter 推广与一条 markdownify 抽取产生的重复句；图片已本地化，其中 5 张在快照时未存档、改由原站直接下载。

**内容摘要**：文章以 9 月 25 日新 Copilot 发布为线索，拆解 Home、Code 与 Autopilot 三部分及对 Microsoft 365 管理员的影响。Autopilot 是改名的 Scout，改为云端托管；演示中的智能体「Dot」负责管理 18 家门店的黑五库存；引述 Shahine「我们正在 OpenClaw 上构建 Autopilot」与 Nadella「hardened version of OpenClaw」。文章并引出 MC1479273：Autopilot 将于 9 月 30 日扩大私有预览、目标年底前广泛可用；Scout 桌面应用同日进入维护模式、不再新增功能。定价一节称 Copilot 用户订阅许可仍为每用户每月 $30，Cowork、Code 与 Autopilot 走按量计费；用量计费对企业默认关闭、对 Copilot Business 新购默认开启。

**保留理由**：一手活动报道，含 Dot 演示与 OpenClaw 引述等已收官方稿未写的细节，并引出 MC1479273，是 9 月改名窗口期的关键社区记录。

---

![新 Copilot 详解：Home、Code 与 Autopilot，以及这对 Microsoft 365 管理员意味着什么](images/img-01-988e40.webp)

Microsoft 于 9 月 25 日发布了「新 Copilot」：一个应用、三个标签页——Home、Code 与 Autopilot，定价模式也更清晰了。

Jared Spataro 在 Official Microsoft Blog 上发表的文章 [Introducing the new Copilot with Home, Code and Autopilot](https://blogs.microsoft.com/blog/2026/09/25/introducing-the-new-copilot-with-home-code-and-autopilot/?ref=empowering.cloud) 于周五上午发布，此前周三在西雅图举行了一场闭门客户活动，Satya Nadella、Jacob Andreou 与 Charles Lamanna 在活动中向「几十位」负责人做了介绍。

Microsoft 称，「即将推出」的功能是：你完全不需要选择模式，只需描述想要的结果，Copilot 就会把它路由到 Chat、Cowork 或 Code。这种路由还只是一个承诺，不是一项功能，在它真正发布之前，我都会把它当作承诺看待。

这个应用本身将是你已有的 Microsoft Copilot 应用的新版本。它就是 8 月由 Microsoft 365 Copilot 应用改名而来（[MC1454108](https://portal.changepilot.cloud/MC1454108?ref=empowering.cloud)）、并与消费者版 Copilot 安装合并的那个应用。

### Home：Chat 与 Cowork 合于一处，内置 Office

![](images/img-03-6dcf04.png)

Home 是新的着陆标签页。它把 Chat 与 Cowork 合在一起。Chat 用于快速提问和起草；Cowork 用于长时间运行的、端到端交办的智能体工作（Microsoft 举的例子是 RFP 回复、发布套件、财务结算包）。Chat 仍包含在内，Cowork 则采用按量计费；详情见下文。

发布时的消息中心帖子 [MC1479277](https://portal.changepilot.cloud/MC1479277?ref=empowering.cloud) 称，Home 将于 10 月通过 Frontier 向所有拥有 Copilot 应用的用户推出，左侧导航也随之变化：插件（Plugins）取代 Chat 中的智能体入口（Agents）与 Cowork 中的自定义（Customize），自动化（Automations）从 Cowork 移到 Home 导航中，资料库（Library）条目列出你最近的 Word、Excel 与 PowerPoint 文件。

Chat 本身也在变大。根据同一篇 MC，「Chat 可以完成长时间运行的多步骤知识工作，包括起草邮件、管理会议、在 Teams 中工作、管理 OneDrive 和 SharePoint 文件、找人，以及创建 Word、PowerPoint、Excel、PDF 和 HTML 文件。敏感操作需要用户批准。」它将于本月晚些时候在 Frontier 落地，包含在 Microsoft 365 Copilot 许可证内，并出现在一个新的任务视图（Tasks view）中。因此，Chat（包含在内）与 Cowork（按量计费）之间的界线，并不像博文所说的那么分明。

我们还抢先一瞥了一项新功能（译注：原文为 "sneak peak"，应为 "sneak peek" 之误）。「即将在 Home 中推出，Today 是一个主动的、个性化的指挥中心，覆盖邮件、日历、Teams 对话、会议和任务……Today 将于 10 月进入 Copilot 的私有预览，之后也会来到 Outlook 和 Teams。」

![](images/img-04-8be592.png)

Home 中的 Today

### Copilot 中的 Office（网页应用？）

Microsoft 在发布会上称，Copilot 应用内置了「Word、Excel 和 PowerPoint 的全部功能」。在 Home 中，你请 Copilot「起草一份发布简报、做一个预算模型、做一份演示文稿，或者接手一份你的团队已经在处理的文件，它会创建或更新一份真实的、可编辑的文档、工作簿或演示文稿——实时面向你的整个团队，而不只是你」。你在对话旁边继续完善它，@ 一位队友，他们的编辑会随做随现，而且「Copilot 与 Office 应用之间保持同步」。

我猜这就是嵌在 Copilot 外壳里的网页版 Office 编辑器，因为「实时面向你的整个团队」与实时协同编辑正是网页版编辑器已有的能力。

根据 [MC1479277](https://portal.changepilot.cloud/MC1479277?ref=empowering.cloud) 的许可说明：通过 Chat 使用时，Copilot 中的 Office 包含在许可证内；通过 Cowork 使用时，则采用按量计费。它将于本月晚些时候进入 Frontier。

### Code：人人都能创建应用，托管在你的租户内、基于新的 Copilot Managed Runtime

![](images/img-05-69214e.png)

新 Copilot 中的 Code

Code 是新功能。它不是你用 GitHub Copilot 时的那种写代码方式，也不是 ChatGPT 融入 Codex、Claude 融入 Claude Code 的那种方式。

用自然语言描述「一个应用、跟踪器、看板、自动化或工作流，Copilot 会选择一种方案并把它构建出来」，从桌面小部件到看板，再到与团队共享的云托管内部应用。

它运行在「与 GitHub Copilot 相同的底层技术」之上，处于沙箱中，应用则托管在你的 Microsoft 365 边界内、基于新的 [Copilot Managed Runtime](https://www.microsoft.com/en-us/copilot/blog/copilot-studio/build-where-you-want-run-with-confidence-now-microsoft-hosts-and-manages-the-code-created-by-copilot/?ref=empowering.cloud)，该运行时目前处于公开预览阶段。该运行时提供 SDK 和 CLI，因此专业代码工具也可以部署到其中；Lovable 是被引用的[首发合作伙伴](https://docs.lovable.dev/integrations/microsoft-copilot-managed-runtime-tenant-setup?ref=empowering.cloud)。

Code 采用按量计费：符合条件的用户需要 Microsoft 365 Copilot 许可证和一项支出策略，它将于本月晚些时候进入 Frontier（[MC1479277](https://portal.changepilot.cloud/MC1479277?ref=empowering.cloud)）。

Microsoft 的 Jack Rowbotham [这样解释](https://www.linkedin.com/feed/update/urn:li:activity:7509306540177178624/?ref=empowering.cloud)：

安全与治理是基础：
▪️Microsoft Entra 身份提供授权访问。
▪️组织策略管理应用可以使用的连接器、数据和端点。
▪️通过 Git 实现自动版本与源代码管理，支持真正的开发者工作流与协同开发。
▪️连接器与 Work IQ 已集成，让你更轻松地访问所需的产品和数据。

📊 在一个地方查看、管理和治理应用。每个应用都会出现在 Microsoft 365 管理中心全新的应用（Apps）体验中，访问权限、使用情况、健康状况和策略都集中在一处。

对于那个显而易见的问题，Microsoft 的回答已有记录，经由 Foley 之口：「Copilot Code 不会取代 Power Apps 或 Power Automate……它们源于不同的开发模式，支持不同的工作流。」Jukka Niiranen 本月早些时候写的关于 [Managed Apps](https://www.perspectives.plus/p/managed-apps-no-dataverse-required?ref=empowering.cloud) 的文章，是了解 Power Platform 目前所处位置的配套读物。

### Autopilot：Microsoft 的云端 OpenClaw（私有预览）

![](images/img-06-0a48c6.png)

Autopilot 就是改了名的 Scout，但它不在本地机器上运行。它是「一个持久、主动、个人的智能体，即使你不在时也会持续工作」：给它一个名字、一个角色和一个目标，它就会关注频道、跟进对话、运行重复性工作，并「在几天后重新接手一个项目」。它由云端托管，「以自己的身份、记忆、计算机和工作区存在于你的租户中」，你在 Teams 或 Outlook 中像 @ 一位同事那样 @ 它。Microsoft 的演示是一位名叫 Dot 的 Autopilot，负责管理 18 家门店的黑五库存。

![](images/img-07-a21218.png)

Autopilot 是「加了特殊香草和香料的托管版 **OpenClaw**」（译注：原文为 "managed OpenClaw with special herbs and spices"）。[OpenClaw Foundation 自己的文章](https://openclaw.ai/blog/microsoft-autopilot-openclaw?ref=empowering.cloud)引用了领导 Autopilot 团队的 Omar Shahine 的话：「我们正在 @openclaw 上构建 Autopilot……要把它打造成出色的企业级运行时。」Nadella 告诉 Alex Heath，它运行在「强化版 OpenClaw」之上。

鉴于 Nadella 在 3 月还把 OpenClaw 风格的智能体称为「对 IT 管理员来说绝对可怕」（Andreou 在活动上重复了这句话），这里的整个卖点就是：可怕的部分已经被包进了 Entra 身份、Agent 365 权限与审计之中。

如果你试点了 Scout，这里有一篇消息中心帖子是写给你的：[MC1479273](https://portal.changepilot.cloud/MC1479273?ref=empowering.cloud)，《Looking ahead: Microsoft Scout desktop app》，发布于 9 月 25 日。Autopilot「将于 9/30 扩大私有预览，年底前广泛可用」；Scout 桌面应用将于同一天进入维护模式，「不再新增功能」。

关于更广泛的推广与管理控制，[MC1479277](https://portal.changepilot.cloud/MC1479277?ref=empowering.cloud) 只说：「我们将在有消息时更新本消息的推广时间与管理控制细节。」

### **Teams 中的 @Copilot 得到升级**

「现在，当你在 Teams 中调用 **@Copilot in Teams** 时，你的整个团队都能获得该频道、群聊或会议的共享上下文与权限。

问一句某个产品决策为什么这样做，Copilot 就会从各次对话中拉出背景——不用翻找，不用重复解释。当这个决策波及生产、包装和上市时间时，Copilot 会更进一步：主动准备一份跨职能评审，列出依赖关系、负责人、待解决的问题和决策，让每个人都能看到自己的工作如何关联、还有什么待解决。

团队保持一致，项目不断向前推进。@Copilot 功能将于本月底之前在 Teams 中进入私有预览。」我会留意更多细节。

## Copilot 超级应用（Super app）——实际在交付什么，以及何时交付

Nadella 在 7 月的财报电话会上承诺超级应用将于「本季度」推出。本季度于 9 月 30 日结束，而这次发布提前五天兑现了承诺。不过，距离正式发布我们还有一段路要走：

- Home：10 月通过 Frontier 计划推出（[MC1479277](https://portal.changepilot.cloud/MC1479277?ref=empowering.cloud)）；Code 将于「本月底」进入 Frontier，此后「未来几周内」广泛可用。
- Autopilot：9 月底扩大私有预览。
- Copilot 中的 Office：消费者与 Frontier「未来几周内」推出。
- Today：10 月进入私有预览。
- Teams 中的 @Copilot：9 月底之前进入私有预览。
- Copilot Managed Runtime：目前处于公开预览阶段。
- 插件注册表：未来几周内正式发布（GA）。
- 面向 Microsoft 365 Premium 与 Pro（消费者）订阅者的 Code：预览版「今年晚些时候」推出。
- SharePoint 与 OneDrive 中的 Copilot：本月晚些时候开始正式发布（[MC1479277](https://portal.changepilot.cloud/MC1479277?ref=empowering.cloud)）。
- Copilot Notebooks：任务委派、完整的 Office 编辑与协作、HTML 报告、模型选择和全新设计，本月晚些时候进入 Frontier（[MC1479277](https://portal.changepilot.cloud/MC1479277?ref=empowering.cloud)）。

Frontier 是大多数功能的门槛。它是在 Microsoft 365 管理中心、Copilot、「设置」、「Copilot Frontier」处进行的租户级自主加入，可选「无访问权限（No access）」、「所有用户（All users）」或「特定用户（Specific users）」。Frontier 功能不附带 HIPAA 业务伙伴协议（Business Associate Agreement），也没有标准 SLA，而 Cowork 需要开启 Anthropic 提供商（[开始使用 Frontier 计划](https://learn.microsoft.com/en-us/microsoft-365/admin/manage/get-started-frontier?ref=empowering.cloud)）。

Microsoft 于同一天发布了消息中心帖子：[MC1479277](https://portal.changepilot.cloud/MC1479277?ref=empowering.cloud)《New ways to work across Microsoft Copilot and Microsoft 365》对应此次发布，[MC1479276](https://portal.changepilot.cloud/MC1479276?ref=empowering.cloud) 对应定价模式与 FinOps。在我核查时，两者都尚未出现在公开的 MC 镜像中。目前还没有路线图条目，只有 501451（SharePoint 中的 Copilot），也没有 Copilot 发布说明条目。

距 Microsoft Ignite（11 月 17 日至 20 日）已不远；我预计届时我们会看到和听到更多消息。我会到场收集并分享最新信息。

## Copilot 定价模式：用户订阅加按量计费

对任何管预算的人来说，最重要的一篇配套文章是 Nicole Herskowitz 的 [Evolution of the Copilot pricing model](https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/evolution-of-the-copilot-pricing-model/4559416?ref=empowering.cloud)。

两个术语：

- Copilot 用户订阅许可（User Subscription License，USL）——按席位许可
- 按量计费（Usage-Based Billing，UBB）——Microsoft 对消费计费的叫法

用户订阅许可的标价仍为每用户每月 $30，企业版覆盖 Microsoft 所称的「日常 AI」：Chat、Word、Excel、PowerPoint、Outlook 和 Teams 中的 Copilot、Copilot 中的 Office，以及模型选择。

GPT-5.6 与 Sonnet 5 包含在内；「像 Opus 5 这样的新模型将附带上限包含在内」。适用合理使用，重度用户达到上限时，会「先收到明确的警告，然后二选一：免费把模型选择切换为 Auto，或转为使用点数」。这些上限的具体数字尚未公布。

以 Copilot Credits 结算的按量计费覆盖「高级 AI」：Cowork、Code、Autopilot、「SharePoint 等应用中的新高级体验」（这些体验的初步定义见[此处](https://learn.microsoft.com/en-us/sharepoint/copilot-in-sharepoint-get-started?ref=empowering.cloud)），以及前沿模型 Astra 与 Fable 的使用。UBB 需要以 USL 为基础。[MC1479277](https://portal.changepilot.cloud/MC1479277?ref=empowering.cloud) 首次界定了 SharePoint 这一条线：SharePoint 与 OneDrive 中日常的 Copilot 功能在正式发布时仍包含在许可证内，而「新的智能体功能以及更大规模开展工作的能力」则走点数结算。

SharePoint 与 OneDrive 中的 Copilot 将于本月晚些时候正式发布（[MC1479277](https://portal.changepilot.cloud/MC1479277?ref=empowering.cloud)）。预览版中的日常功能仍包含在许可证内；智能体工作以及「超出预览版可能范围的大规模工作能力」消耗点数，在 Copilot > 成本管理（Cost Management）下控制。如果你曾用 PowerShell 退出了 SharePoint 预览版，该选择仅在 11 月 1 日之前有效；此后，可用性通过 SharePoint 网站 AI 设置进行管理。

Microsoft 在文章中向 OpenAI 与 Anthropic 的企业方案发难：「有些厂商把日常 AI 工作也放上计价表。我们认为这笔买卖不对，因为当每项任务都有计价表时，企业可能会限制使用，只有部分人能用上 AI。」

**Microsoft 的成本示例**

![](images/img-07-5da730.png)

这篇博文给出了一些按用量预估的用户成本示例。

谁都没有的一个数字，恰恰是你需要的那个：Code 和 Autopilot 每个任务实际消耗多少。两者都没有公布点数费率，Managed Runtime 托管也没有。

Microsoft 的 UBB 文档见[此处](https://learn.microsoft.com/en-us/microsoft-365/copilot/usage-based-billing-manage-copilot-credits?ref=empowering.cloud)。

## FinOps：管理按量计费（UBB）

对管理员来说，好消息在于默认设置。「在管理员于 Microsoft 365 管理中心创建支出策略之前，UBB 服务保持关闭，在此之前不会产生任何费用。」（[博文](https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/evolution-of-the-copilot-pricing-model/4559416?ref=empowering.cloud)）不过有意思的是，对于新的 Microsoft 365 Copilot Business 购买，无论是单独购买还是捆绑购买，UBB 似乎会自动启用，并带有一个尚待明确的上限；见 [MC1476200](https://portal.changepilot.cloud/MC1476200?ref=empowering.cloud)。

支出策略在租户和组一级设定预算，附带每用户上限、达到阈值时的提醒，以及达到上限后的处理选择（警告、允许用户申请更多，或什么都不做）。支出可以映射到 Azure 订阅或资源组，报表可按用户、组、工作负载、策略和付款方式细分。

9 月 25 日新增（[FinOps for AI 文章](https://techcommunity.microsoft.com/blog/ai-finops-blog/new-finops-for-ai-capabilities-control-spend-measure-value-and-optimize-for-impa/4559660?ref=empowering.cloud)）：Agent 365 中的成本管理现在覆盖 Code 与 Managed Runtime，以及 Cowork 与 Work IQ API，Copilot Studio 智能体将于 10 月加入；管理员可以限制某个组可以使用的模型系列，从 Cowork 开始，这些限制也会影响 Auto 可以选择的内容；Cowork 消费看板显示哪些场景消耗点数、又产出了什么；支出策略提供 Graph API；最终用户可以在 Copilot 内查看自己的点数使用量、余额与历史记录。

定价相关的消息中心帖子 [MC1479276](https://portal.changepilot.cloud/MC1479276?ref=empowering.cloud) 补充了日期和博文未提到的几项控制措施：「UBB 将于 Q4 CY2026 开始在 Copilot 中推出」，并在 Frontier 公开预览内开启；支出策略可以按组分配「模型与投入等级」，包括 Auto 在 Cowork 中可以选择哪些模型；管理员现在可以编辑现有支出策略的计费方式；最终用户点数可见性于 9 月正式发布，而其余 FinOps 功能仍为预览版。

一个需要注意的坑：支出策略中的「自动应用新服务（Auto-apply new services）」选项默认开启，因此你为 Cowork 设置的策略会在 Code 和 Autopilot 上线时自动把它们纳入，除非你另行指定。在 Frontier 推广到你这里之前，先检查这项设置。

10 月的另一项变化是谁能看到什么。从 10 月起（延期租户为 11 月），Cowork、Code 和 Autopilot 的入口默认对每一位获得许可的用户可见，无论他们是否能使用。没有支出策略的用户看到的则是一条产品内消息：企业版默认为「请求访问（Request access）」，教育版为「了解详情（Learn more）」，且没有请求选项。一项新的管理中心设置用于选择显示哪条消息、以及允许还是阻止请求，而现有的「允许用户发现和使用由按量计费启用的 AI 体验（Allow users to discover and use AI experiences enabled by usage-based billing）」设置将被移除（[MC1479277](https://portal.changepilot.cloud/MC1479277?ref=empowering.cloud)）。在它落地之前，先定好你要显示的消息。

另外，CSP 渠道将从 11 月 2 日起为新的 Copilot Business 许可证默认开启按量计费，并带有一个预设的月度上限（[合作伙伴中心公告（Partner Center announcements）](https://learn.microsoft.com/en-us/partner-center/announcements/2026-september?ref=empowering.cloud)），因此中小企业租户将开始看到按量支出，除非其合作伙伴更改默认设置。[MC1476200](https://portal.changepilot.cloud/MC1476200?ref=empowering.cloud) 还补充说，同一默认设置也适用于 10 月 19 日起直接向 Microsoft 购买的符合条件的 Copilot Business 新订单；Microsoft 会创建 Azure 资源和一个带默认上限的支出策略，并保持任何现有策略不变。

想在我们了解更多信息时保持最新动态，请查看我的 Microsoft 365 Perspective 简报[此处](https://m365perspective.com/?ref=empowering.cloud)（译注：原文为 "Perspecitve"，应为 "Perspective" 之误）。
