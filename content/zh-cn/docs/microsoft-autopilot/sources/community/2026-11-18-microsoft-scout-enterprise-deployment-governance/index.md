---
title: "Autopilot（曾称 Scout）：企业部署与治理"
linkTitle: "Scout 企业部署治理"
date: 2026-11-18
originalTitle: "Autopilot, previously called Scout: Enterprise Deployment and Governance"
sourceUrl: "https://www.kesslernity.com/guides/microsoft-scout-guide.html"
author: "Mathieu Kessler"
publisher: "Kesslernity"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-11-30
tags: [安全, 运行环境]
products: [microsoft-autopilot]
dateNote: "页面未标发布日期，日期按 JSON-LD 的 dateModified（2026-11-18）与文内「Updated November 18, 2026」记；文中称相关页面最后查阅于 11 月 18 日"
---

{{< source-info >}}

**收录说明**：本轮检索新发现，日期在窗口外边缘，按补收处理；直接下载全文，依据 extract.py 抽取并对照原页核对，删去页首站点导航与页尾推广区块（付费验证工具包广告），其余全文存档；指南称仅依据微软一手公告与文档及权威行业媒体交叉核对，厂商性能说法均注明出自微软、未独立验证。页面无配图。

**内容摘要**：指南以桌面版 Scout 为主并明确区分云端形态：Autopilot 于 11 月 17 日起作为云端智能体向 Frontier 客户推出，而 Scout 桌面应用仍由微软提供下载，多数内容描述的是桌面版。部署一节列出完整前置条件：Frontier 注册、Intune 策略配置与 opt-in 声明、Microsoft 365 Copilot 与 GitHub Copilot Business 或 Enterprise 双许可、本地管理员权限，并给出下载页提供的 Scout 构建号 0.23.578 与 0.23.788，称多数 Learn 文章仍停留在 8 月 21 日的版本。治理一节指出心跳间隔可在 15–120 分钟之间配置、默认 Work IQ 连接与 shell 访问开启而自动批准关闭、审批分自动批准、提示、拒绝三档，以及每次审批都可一键升级为「始终允许」带来的权限漂移风险，并可用 Intune 的 ForcePrompt 策略覆盖。文中点出微软页面在 Purview 表述上的矛盾（发布文章称标签与 DLP 在发送或写入前执行，Learn 称标签执行不适用于经 GitHub Copilot 的处理），并指出模型经 GitHub Copilot 路由、选择器中出现 Claude Sonnet 5 与 Claude Opus 4.8，Microsoft 365 数据驻留承诺不适用于该路径。末尾将 EU AI Act 映射到自主智能体：高风险与否取决于预期用途而非行业，Digital Omnibus 把 Annex III 高风险系统的适用日定为 2027 年 12 月 2 日，并提醒 Autopilot 的人工监督功能与 AI Act 第 14 条的要求并非同一回事。

**保留理由**：基于一手文档与下载页交叉核对的部署治理长指南，新增 Scout 构建号 0.23.578/0.23.788、心跳 15–120 分钟、模型选择器、Purview 表述矛盾、EU AI Act 映射等已收资料未见的细节，并明确区分桌面版与云端形态。

---

Autopilot，前称 Scout

微软于 2026 年 9 月 25 日将其更名。它是一个拥有自己身份的常驻智能体。

Autopilot 是一个自主、常驻的智能体，在后台运行，掌握你的优先事项，无需每次提示即采取行动。它托管在云端，拥有自己的 Entra 身份（Entra identity）。微软仍在以 Microsoft Scout（Frontier）的名义记录并提供下载早期的本地桌面应用，本简报描述的主要就是它。无论哪一种，都把「AI 助手」从一项功能变成了一个 IT 必须像管理基础设施一样管理的运行面。本简报介绍它是什么、它与 Copilot 有何不同，以及企业 IT 与风险负责人在启用之前需要做出哪些决定。

状态：Microsoft Frontier 计划 · 预览版 · 未公布正式发布日期（2026 年 11 月 17 日）

发布于 2026 年 6 月 2 日 · Build 2026

更新于 2026 年 11 月 18 日

平台：Autopilot：云端 · Scout 应用：Windows 11+、macOS 12+

基于 OpenClaw（据 2026 年 6 月发布时所述）

发布方：[kesslernity.com](https://kesslernity.com)

**开始之前你需要什么**

Scout 桌面应用是一个**实验性版本**，仅向已加入 **Microsoft Frontier 计划**的组织提供。Microsoft Learn 的入门页面现在列出了完整的用户侧前置条件清单，比大多数人预期的要长：**Windows 11 或 macOS 12 Monterey 或更高版本** · 一个 **Microsoft 365 工作或学校帐户**（不支持个人 Microsoft 帐户） · 一个有效的 **Microsoft 365 Copilot 许可证** · 一个 **GitHub Copilot Business 或 Enterprise 许可证** · 用于安装的**本地管理员权限** · 以及在 Windows 上，当前的 **Visual C++ 可再发行组件**。管理员侧则需要：**Frontier 注册**、**Intune 策略配置**以及一份 **opt-in 声明（opt-in attestation）**。

**两个许可证，两次登录。**Scout 要求你先登录 Microsoft 365，再登录 GitHub。第二次登录不是走形式：模型推理经由 GitHub Copilot 到达 Scout，因此 GitHub 许可证是一项硬性要求，而非可有可无，并且你的用户能用到的模型在一定程度上由 GitHub 决定。请为两者都规划好授权。

**当前进展：2026 年 11 月 17 日**

**现正作为云端智能体推出。**2026 年 11 月 17 日，微软表示 Autopilot 开始向 Frontier 客户推出，作为 Microsoft Copilot 中的一个云端智能体；Microsoft Learn 称初期仅向美国符合条件的客户提供。下文关于覆盖范围、模式、权限与部署的各节描述的是 Scout 桌面应用。微软尚未公布正式发布日期（页面查阅于 2026 年 11 月 17 日）。请把下述每项功能都视为可能变化。

**它是按量计费的。**Autopilot 以**Copilot 积分（Copilot Credits）**计费（按量付费为每积分 $0.01，或预付容量），这是按席位许可证之外叠加的一层计量计费。微软的《Copilot 积分指南》（Copilot Credits Guide，2026 年 11 月，Autopilot 一节）印有一项经常性费用：**每智能体每月 100 Copilot Credits**，所有智能体活动均按用量计费。其前置条件包括：Frontier 注册、Microsoft Copilot 许可证、按用量计费、由管理员激活，以及三项必需的控制措施。该指南把付费的 Agent 365 许可证列为四项高度推荐的安全功能之一；微软的 Autopilot 页面称，Autopilot 正在 Frontier 计划内向拥有 Microsoft Copilot、Agent 365 和按用量计费策略的客户推出。Scout 桌面应用的计费方式不同：Learn 称它使用你的 GitHub 帐户按令牌计费。

**应用的更新速度比文档快。**微软的下载页面（发布于 2026 年 10 月 19 日）提供 Scout 构建版本 0.23.578 与 0.23.788，而大多数关于 Scout 的 Learn 文章最后更新于 2026 年 8 月 21 日。发布说明称，模型选择器现在更突出地显示 **Claude Sonnet 5** 与 **Claude Opus 4.8**，并新增了 GitHub Enterprise Cloud 登录。请阅读产品内的发布说明，而不只是 Learn，并重新核对你写入策略的任何设置。

**一览**

- **这是什么**：常驻自主智能体（「Autopilot」），在后台运行，无需每次提示即采取行动。
- **与 Copilot 的关键区别**：Copilot 在被问到时作答。Autopilot 在你与组织设定的限度内，自主跟进到底，拥有自己的身份。
- **基于**：发布时基于 OpenClaw（开源智能体框架），并以微软企业治理加以封装。上下文来自 Work IQ。

| Scout 无需提示即做的事 | 示例 | 受益者 |
| --- | --- | --- |
| 协调会议 | 跨时区安排与协调会议时间 | 任何从事跨地区工作的人 |
| 及早发现风险 | 在停滞的决策成为障碍之前发出提醒 | 项目与计划经理 |
| 保障截止期限 | 识别即将到来的交付物并自动预留日历时间 | 个人贡献者 · 负责人 |
| 为你做准备 | 标记重要会议并提前生成准备材料 | 高管 · 面向客户的角色 |
| 在你的机器上操作 | 读取文件、运行脚本/构建/测试、自动操作浏览器（按批准层级） | 开发者 · 高级用户 |
| 委派工作 | 启动专门的子智能体并行开展研究或评审 | 分析师 · 技术团队 |

## Autopilot 的位置：与 Copilot Chat 和 Cowork 并列

微软的 Autopilot 页面把三者并列：Copilot Chat、Cowork 与 Autopilot。重要的转变是从**受指令的**智能体（由你决定何时行动）转向**自主的**智能体（由它们自己决定何时行动）。该页面称，Autopilot 无需被要求即在后台持续运行。

| 层 | 运行方式 | 由谁触发 |
| --- | --- | --- |
| Copilot Chat | 在工作流程中提供快速回答与草稿 | 你提问，它回答 |
| Copilot Cowork | 在 M365 边界内长期、多步骤执行 | 由你指令或安排 |
| Autopilot | 自主、常驻、云端托管；拥有自己的身份、记忆与租户内工作区 | 在你的策略范围内自行行动 |

## Scout 与 Copilot Chat、Gemini 中的 Tasks 对比

| 方面 | Copilot Chat | Microsoft Scout | Gemini 中的 Tasks |
| --- | --- | --- | --- |
| 姿态 | 被动：回答提示 | 主动：无需提示即行动 | 主动：无需提示即行动 |
| 运行位置 | 云端 | 本地桌面应用（Windows/macOS） | 云端；通过 Chrome 或 Mac 应用在本地运行 |
| 覆盖范围 | Web；如获许可则包括 M365 | M365 + 文件系统、shell、浏览器、MCP | 已连接的应用、网站 |
| 受众 | 所有人 | 企业 / 工作场所 | 仅限消费者：工作与学校帐户不在内 |
| 可用性 | 正式发布 | Frontier 预览版 | 在六个国家无需 Google AI 订阅，包括美国；在大多数其他国家需要 AI Pro 或 Ultra；不在欧洲经济区（EEA）、尼日利亚、瑞士或英国提供 |

Scout 的显著特点是系统级覆盖范围：与受限于云端的 Copilot Chat 不同，它可以在设备上触及文件系统、运行 shell 命令并驱动浏览器（通过 Playwright）。这也是它比聊天工具需要更严格治理的原因。这项对比也并不像看上去那样是同类比较：Gemini 中的 Tasks 是谷歌曾以 Spark 之名进行 Beta 测试、后来更名的消费者功能，谷歌不向工作或学校帐户提供，因此它不是企业的候选替代方案，只是表明这一类别发展方向的信号。消费者条款变化很快（2026 年 5 月，谷歌新增了一个 $100 的 AI Ultra 套餐，并把最高档从 $250 降至 $200）；请把本栏视为查阅于 2026 年 11 月 17 日的内容，引用前请核实。

## Scout 能触及什么

发布公告把 Teams 描述为入口。微软实际发布的 Scout 应用是一个**拥有自己聊天界面的桌面应用**：你安装它、登录两次，并将它指向一个**工作区目录**，即它进行读写的文件夹。Teams 是它连接的 Microsoft 365 来源之一，与 Outlook、OneDrive 和 SharePoint 并列，而不是你操作它的地方。这一区别对治理很重要：智能体存在于受管终端上，因此你实际批准的是该终端。这种本地覆盖范围既是它的力量，也是它的风险。Scout 按设计在 M365 边界之外运行。

- Outlook 电子邮件与日历：读取、协调、准备
- Teams 聊天与消息：读取、发送、在频道发帖
- OneDrive 与 SharePoint：文件与文件夹
- 本地文件系统：读取设备文件并采取行动
- Shell / 终端：运行脚本、构建、测试（分级权限）
- 浏览器自动化：通过 Playwright 浏览与填写表单
- MCP 服务器：可扩展至外部工具
- 子智能体：委派并行工作
- 内置技能：Word、Excel、PowerPoint；通过浏览器自动化使用 Loop；Web Artifacts Builder
- 自定义技能：用户放入技能目录的任何 `SKILL.md`
- Work IQ 上下文：组织智能；API 于 2026 年 6 月 16 日正式发布（GA）
- 模型选择：由你的 GitHub Copilot 管理员设定；Intune 可屏蔽模型

预览版中提供

受治理 / 正在推出

## 「常驻」实际意味着什么：两种自主模式

「主动」是一个营销用词。在 Scout 桌面应用中，它是两种具体机制，也是你的风险负责人会问到的机制，因为两者都在无人注视时运行。

**心跳（Heartbeat）**

在你离开时运行提示的定期后台检查。间隔可在**每 15 分钟至每 120 分钟**之间配置。这就是「它在你之前就注意到了」背后的机制，也是智能体的常驻权限远比聊天助手重要的原因。

**自动化任务（Automations）**

按计划或按条件触发的任务，独立于任何对话执行。范围界定不当的自动化任务不是一个可以忽略的糟糕回答；它是一个已经发生的行动。请像审查定时任务一样审查这些任务，而不是像审查提示那样审查。

**在试点之前先检查出厂默认值。**微软记录的 Scout 开箱状态为：**Work IQ 连接开启**、**shell 访问开启**、**自动批准关闭**。shell 访问默认开启会让人意外：微软称操作仍遵循权限体系、可能需要批准，但这一能力在第一天就已存在，而不是由管理员特意开启的。请在试点之前、而不是之后，决定你是否希望试点中包含这一点。

**治理模式**

**为什么 Scout 像基础设施一样被管理，而不是作为一项功能**

## 微软如何治理自主智能体

- 01

  **每个 Autopilot 都有自己的 Microsoft Entra 智能体 ID（Microsoft Entra Agent ID）与一位指定的管理员。**这是对 IT 而言最重要的设计选择，尽管 Microsoft Learn 称有些操作使用该身份，另一些操作则代表用户行事。对于 Scout 桌面应用，Learn 称它使用你的 Microsoft 365 凭据。
- 02

  **凭据按当前任务限定范围，并从日志或诊断信息中删除。**微软的发布文章就每个智能体各自的 Entra 身份背后的凭据如此表述；Microsoft Learn 称 Scout 桌面应用以与你的帐户相同的权限与访问控制运行。
- 03

  **微软的页面在 Purview 上说法不一。**发布文章称敏感度标签与数据丢失防护（DLP）在任何内容发送或写入之前执行。Microsoft Learn 称标签执行不适用于经 GitHub Copilot 的处理。
- 04

  **敏感操作可以要求人工签字。**微软的发布文章如此表述；对于 Scout 桌面应用，Microsoft Learn 称你在敏感操作执行之前予以批准（发送电子邮件、运行命令、写入文件）。用本指南的话说：AI 负责准备，人负责决定。
- 05

  **微软称它正在向上游 OpenClaw 贡献策略合规能力。**微软的发布文章称，运行 OpenClaw 的组织将能够对照自身的安全与合规要求检查其设置。截至 2026 年 11 月 17 日查阅的微软页面中，没有任何一页描述 Scout 或 Autopilot 内部有此类检查（见风险一节）。
- 06

  **记忆保存在你的租户内。**会话数据与 Scout 记住的内容存储在 M365 租户内的 OneDrive 中，受你的 OneDrive 控制；用户可以查看与删除。

## 本地操作运行在分级权限体系上

**读取 / 观察**

读取文件、搜索 M365、收集上下文、起草：后果轻微，摩擦最小。

**在边界内行动**

创建事件、发帖、写入文件：受你指定的批准约束，并在适用时受 Purview 约束（第 03 条）。

**在机器上行动**

运行 shell 命令、构建、测试、浏览器自动化：最高层级；请严格把关。

这三个层级是一种思考后果的方式。你实际要配置的控制措施有所不同，值得按名称了解：

- 三个权限级别：**自动批准（Auto-approve）**（明确允许时运行）、**提示（Prompt）**（Scout 暂停并向你展示操作）、**拒绝（Deny）**（被阻止；危险命令默认位于此处）
- 功能组：按整个类别启用或禁用文件系统、shell、浏览器与 Microsoft 365
- Shell 许可清单：定义哪些命令自动批准、哪些始终询问
- 敏感目录：标记始终需要明确批准的文件夹
- 工作区目录：Scout 进行读写的位置；除非 Intune 加以限制，用户可以授权其他文件夹
- 「始终允许」（Always allow）：从提示一键升级为自动批准，位于每个批准对话框上

**悄悄出现的风险是漂移，而不是配置。**在自动批准关闭的情况下，微软的入门页面称每个操作都需要确认；其常见问题解答列出了无需提示即可运行的只读 shell 命令。但每个批准提示都提供*始终允许*，用户在忙碌的一周里逐个点击，就会一次一个对话框地授予常驻权限。已记录的模型中没有任何内容要求事后复核这一选择，不过 Intune 策略「对所有非读取操作强制人工批准」（ForcePrompt）可以覆盖它。如果你试点 Scout，请把定期查看用户已自动批准的内容作为试点的一部分，否则你只有在某个无人记得曾许可的操作运行时才会发现。

**关于模型选择器：**Scout 通过 GitHub Copilot 获得模型，因此对话可以在包括 Anthropic 在内的第三方模型上运行。模型选择在应用中显示为**默认模型（Default model）**设置，发布说明称选择器中有 Claude Sonnet 5 与 Claude Opus 4.8。请注意文档提供的信息：你的 GitHub Copilot 管理员决定哪些模型可用，Intune 可以屏蔽指定模型与提供商（DisabledModels 与 DisabledProviders 策略）。如果数据驻留对你是一项硬性要求，Microsoft Learn 称 Microsoft 365 数据驻留承诺不适用于经 GitHub Copilot 的处理。

## 部署：IT 的实施路径

1. **加入 Frontier**

   Scout 仅向 **Microsoft Frontier 计划**客户开放。请先确认你的租户已注册：否则 Scout 不可用。

2. **配置 Intune 策略**

   从微软的 [autopilot-resources](https://github.com/microsoft/autopilot-resources/tree/main/admins) 仓库（由 scout-resources 更名而来）下载 `microsoft-scout.admx` / `.adml` 模板与 macOS `.mobileconfig`，将 ADMX 导入 Intune，并启用**允许访问 Microsoft Scout Frontier（Allow Microsoft Scout Frontier access）**（即 `AllowScoutFrontierAccess` 功能）。未配置意味着用户会看到候补名单界面。请注意，预发布模板在某些地方仍显示内部名称 **Clawpilot**。

3. **完成 opt-in 声明**

   需要一份 **opt-in 声明**：微软给出的理由是，Scout 可以把数据路由到 Microsoft 365 之外、通往 GitHub 等第三方推理路径。没有它应用也能安装；访问在登录环节执行。

4. **配置两个许可证并安装**

   用户需要一个 **M365 Copilot 许可证与一个 GitHub Copilot Business 或 Enterprise 许可证**，以及用于安装的**本地管理员权限**，在 Windows 上还需要当前的 Visual C++ 可再发行组件。安装程序位于 [aka.ms/msscout](https://aka.ms/msscout)。请预留支持时间：缺少某个管理员关卡时，登录会失败，且产品内没有任何明确的原因提示。

**对工作量的现实检验：**这比在 M365 管理中心分配一个许可证要重得多。它需要管理中心*与* Intune 设备工作的协调配合，外加一份声明。请把 Scout 视为一次基础设施推广，而不是一个自助开关。

**EU AI Act：为什么自主智能体会改变你的义务**

一个自行采取行动的常驻智能体，改变了你的治理审查必须覆盖的内容。根据《欧盟人工智能法案》（EU AI Act），高风险状态取决于 AI 系统的**预期用途**，而非部署它的行业。关键基础设施条目（**附件三第 2 点（Annex III point 2）**）涵盖拟用作关键数字基础设施、道路交通或供水、供气、供暖或供电的**管理与运行中的安全组件**的 AI 系统。属于附件三范围的智能体面临第三章下的合格义务，但适用第 6 条第 3 款的狭窄减损，并在与人互动时承担第 50 条的透明度义务。对于能源与 EPC 团队而言，问题在于智能体被用来做什么，而不是行业标签。（译注：EPC 为原文缩写，一般指工程总承包，即 engineering, procurement and construction。）

**《人工智能数字综合法案》（Digital Omnibus on AI）**（（EU）2026/1744 号条例，2026 年 7 月 8 日；《欧盟官方公报》（OJ）2026 年 7 月 24 日，于 2026 年 7 月 27 日生效）修订了《人工智能法案》第 113 条，把附件三高风险系统的适用日期定为**2027 年 12 月 2 日**，附件一高风险系统随后于 2028 年 8 月 2 日适用。微软对 Autopilot 的描述包括**按智能体划分的身份**、**活动日志**、**人工监督**与**由 IT 实施屏蔽**；Microsoft Learn 补充称，用户被屏蔽后，屏蔽大约需要一小时才能传达到 Autopilot。请把这看作产品描述，而非合规映射。该法案对高风险系统的强制要求自有一份清单，其中包括记录保存（第 12 条）与人工监督（第 14 条），而这两份清单并非逐项对应：Autopilot 的人工监督功能与第 14 条的人工监督要求是两回事。任何产品的控制措施是否符合要求，由你的治理审查、而不是本指南来决定。事件发生后，第一个问题预计会是谁定义了智能体的角色与权限边界，因此请从第一天起就把两者记录下来，而不是事后重建。

处罚最高可达 €35M 或全球营业额的 7%（违禁行为），以及 €15M 或 3%（高风险违规）。美国国家标准与技术研究院（NIST）于 2026 年 2 月启动了一项平行的智能体标准工作，即人工智能智能体标准倡议（AI Agent Standards Initiative）；其公布的研究范围是智能体安全与身份，包括智能体认证与身份基础设施。

## 启用前需要权衡的企业风险

**智能体身份蔓延。**Autopilot 按智能体划分的 Entra 身份是一项治理优势，直到你拥有数百个这样的身份为止。没有生命周期管理（开通、归属、注销、定期访问评审），自主智能体群就会成为下一个影子 IT 问题。请在扩大规模*之前*决定归属与撤销操作手册。

**OpenClaw 基础带有历史包袱。**OpenClaw 是微软发布文章称驱动 Scout 的开源项目。其 GitHub 仓库创建于 2025 年 11 月，列出 700 多条已发布的安全公告（查阅于 2026 年 11 月 18 日）。微软称它正在向上游贡献策略合规能力。

**本地 + 自主的影响范围比聊天更大。**一个能在受管设备上运行 shell 命令、驱动浏览器的智能体，与云端聊天助手在本质上不同。请从启用最低的操作层级开始，在有边界的工作流程上试点，并仅在监控能力成熟时再扩大。

**模型路由超出了显而易见的边界。**Scout 的对话通过 GitHub Copilot 到达模型，可能在包括 Anthropic 在内的第三方模型上运行。这是在看似一个微软产品之内的第二层供应商关系。Microsoft Learn 列出了按 ID 屏蔽模型、按名称屏蔽提供商的 Intune 策略，但称 Microsoft 365 数据驻留承诺不适用于经 GitHub Copilot 的处理。如果这对你是一项硬性约束，请在试点之前从你的客户团队那里拿到书面答复，而不是从设置页面获取。

**自定义技能是一个不受管理的扩展点。**除了 Scout 内置的 Word、Excel、PowerPoint、Loop 与 Web Artifacts 技能之外，任何用户都可以通过把一个 `SKILL.md` 文件放入技能目录来添加自己的技能，通过 Agency 安装的技能会自动出现。这就是一条供应链：未经你审查编写的指令，在你授予的身份之下执行。请在扩大试点之前决定谁可以添加技能以及如何审查，因为事后补上这项策略要比一开始就制定难得多。

**成本只能估算。**除了每月 100 积分的费用之外，微软的《积分指南》（Credits Guide，2026 年 11 月）给出的只是规划估算值，以每 Autopilot 每月积分数计：5,000 至 10,000（轻度）、15,000 至 25,000（中度）、40,000 以上（重度）。微软称最终定价将在正式发布之前公布。今天 Autopilot 的商业论证建立在这些估算值之上。请在文件中明确说明这一点，而不是给出一个看似比实际更确定的数字。

**产品的变化速度比文档快。**大多数 Microsoft Learn 上关于 Scout 的文章最后更新于 2026 年 8 月 21 日，而发布于 2026 年 10 月 19 日的下载页面提供的构建版本已达 0.23.788。6 月关于 GitHub Copilot 许可证的矛盾说法此后已经解决（入门页面现在明确写着 Business 或 Enterprise），但这一模式依然存在：请对照实际产品验证你打算写入策略的任何设置，并预计它在正式发布之前还会再次变化。

**关于来源的说明**

本简报仅以微软的一手公告与文档（其博客、Microsoft Learn、《Copilot 积分指南》）为基础，并与权威行业媒体交叉核对。厂商的性能说法均注明出自微软，未经独立验证。缺乏一手来源的流传说法，包括据称的「默认模型更换」时间线，已有意排除。Autopilot 与 Scout 桌面应用均为预览版；具体内容可能变化。

撰写：**Mathieu Kessler** · [kesslernity.com](https://kesslernity.com)
来源：[Microsoft Copilot Blog (Introducing Microsoft Scout)](https://www.microsoft.com/en-us/copilot/blog/2026/06/02/introducing-microsoft-scout-your-always-on-personal-agent/) · [Official Microsoft Blog (Introducing the new Copilot with Home, Code and Autopilot)](https://blogs.microsoft.com/blog/2026/09/25/introducing-the-new-copilot-with-home-code-and-autopilot/) · [Microsoft Copilot Blog (Copilot at Microsoft Ignite)](https://www.microsoft.com/en-us/copilot/blog/2026/11/17/copilot-at-microsoft-ignite-expanding-whats-possible-with-intelligence-built-for-work/) · [Microsoft (Autopilot)](https://www.microsoft.com/en-us/copilot/features/autopilot) · [Microsoft Copilot Credits Guide, November 2026 (PDF)](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/bade/documents/products-and-services/en-us/ai/CopilotCreditsGuide.pdf) · [Learn (Configure Autopilot (Frontier))](https://learn.microsoft.com/en-us/copilot/autopilot/admin-configure) · [Microsoft Learn (Scout overview)](https://learn.microsoft.com/en-us/microsoft-scout/overview) · [Learn (Get started (prerequisites, defaults, permissions))](https://learn.microsoft.com/en-us/microsoft-scout/get-started) · [Learn (Admin access overview)](https://learn.microsoft.com/en-us/microsoft-scout/admin-access-overview) · [Learn (Set up Scout with Intune)](https://learn.microsoft.com/en-us/microsoft-scout/admin-intune-setup) · [Learn (Admin controls in Intune)](https://learn.microsoft.com/en-us/microsoft-scout/manage-group-policy) · [Learn (Scout common questions)](https://learn.microsoft.com/en-us/microsoft-scout/faq) · [Learn (Responsible AI FAQ)](https://learn.microsoft.com/en-us/microsoft-scout/microsoft-scout-responsible-ai-faq) · [Microsoft Download Center (Microsoft Scout (Frontier))](https://www.microsoft.com/en-us/download/details.aspx?id=108685) · [Microsoft Copilot Blog (Work IQ APIs)](https://www.microsoft.com/en-us/copilot/blog/2026/06/02/announcing-the-new-work-iq-apis/) · [Computerworld](https://www.computerworld.com/article/4180103/microsoft-unveils-scout-an-autonomous-ai-agent-built-on-openclaw.html) · [European Commission (AI Act)](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai)
