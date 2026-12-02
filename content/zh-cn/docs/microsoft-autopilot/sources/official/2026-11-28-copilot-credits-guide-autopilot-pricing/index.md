---
title: "Copilot Credits 许可指南"
linkTitle: "许可指南"
date: 2026-11-28
originalTitle: "Copilot Credits Licensing Guidance"
sourceUrl: "https://www.microsoft.com/licensing/guidance/CopilotCreditsGuide"
altUrls: []
author: "未署名"
publisher: "Microsoft"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-11-28
tags: [开放与价格, 安全]
products: [microsoft-autopilot]
dateNote: "页面未标日期；取收集日期（美东）。指南内容含 Ignite（2026-11-17）发布后的定价信息，属 2026 年 11 月版"
---

{{< source-info >}}

**收录说明**：微软许可文档站的 Copilot Credits 许可指南，直接下载，取全文；页面为应用壳，正文嵌在 HTML 中，另用浏览器渲染核对。指南覆盖 Cowork、Code、Chat、视频制作、SharePoint 等多类工作负载的用量计费，本页摘要只写 Autopilot 相关部分。其中一张用量图在 licensing/docs/images/ 下的地址返回空内容，与 shared-images/ 下同名图片为同一张图，两处引用共用已下载的副本；三张配图已本地化。

**内容摘要**：指南首次公布 Autopilot 定价：智能体账号、邮箱与 Microsoft 365 资源持续访问固定收费 100 Copilot Credits/智能体/月，全部活动另按量计费，单价为 $0.01/Copilot Credit。以 20 个工作日计的月度用量估算为轻度 5,000–10,000、中度 15,000–25,000、重度 40,000+ credits/月，对应约 $50–100/月至 $400+/月，固定部分约 $1/月。用量取决于四项因素：处理场景数量、运行频率、每次运行的复杂度与接入的信息量；估算基于收件箱持续管理、Outlook 与 Teams 的承诺跟进、Teams 指派工作等早期用例。前置条件为加入 Frontier、持有 Microsoft Copilot 许可、启用 Copilot Credits 按量计费，并由管理员在 Microsoft 365 管理中心启用 Autopilot；Frontier 预览的必需控制包括 Entra Agent ID、MXC 隔离运行时、Microsoft 365 审计日志与 Agent 365 成本管理，指南另列出高度推荐与最安全配置的控制清单。

**保留理由**：首次公布 Autopilot 的固定收费与分档用量估算，终结了此前各轮反复记录的「Autopilot 价格未公布」状态，是定价口径的官方一手来源。

---

Copilot Credits 许可指南

## 使用本指南

Copilot Credits 为整个 Microsoft 生态中的 AI 体验提供动力。本指南概述 Copilot Credits 如何被消耗与管理，说明哪些地方需要 credits、用量如何计量，以及有助于组织有效规划和治理 AI 工作负载的关键考虑。

如需帮助确定适合组织的技术方案，包括特定产品或场景的许可要求，请咨询 Microsoft 客户团队或 Microsoft 认证合作伙伴。

所有定价均以美元计，可能变更。

## 更多信息

本指南不取代、也不替代任何规定使用权的 [Microsoft 产品条款](https://www.microsoft.com/licensing/terms/welcome/welcomepage)法律文档。

Microsoft 保留随时审阅或更新本文档而不另行通知的权利。

## Copilot Credits 概览

随着 AI 工作负载日益复杂，尤其是多步骤、由智能体驱动的场景，完成一项任务所需的工作量可能差异很大。这种差异最适合用按量计费的模式来应对：让成本与实际完成的工作相匹配，以灵活消费补充基于订阅的服务。Copilot Credits 就是这一按量计费模式中的通用货币，为 Microsoft 各项产品中的 AI 能力提供动力。这些能力涵盖 Copilot Cowork 等 Microsoft Copilot 体验、用 Microsoft Copilot Studio 构建的智能体与应用、Dynamics 365 与 Power Platform 中的 AI 能力，以及面向智能体与 AI 解决方案的 Work IQ API。

每次响应、动作或操作消耗的 Copilot Credits 数量，取决于所执行任务的复杂度。Copilot Credits 在租户层面共享。组织的总成本等于所有受支持体验所消耗 Copilot Credits 的总和。这种共享模式使组织能够集中管理消费，并在各场景之间分配用量。Copilot Credits 通过 Microsoft Copilot Studio 按量计费计量器和 Copilot Credit 预购计划提供。

## Copilot Credit 购买选项

### AI Flex 计划

AI Flex 计划让客户以一笔金额承诺，灵活购买 Copilot Credits 并为其他符合条件的消费提供资金。该计划有一年期或三年期可选，可用于 Copilot Credit 用量以及 Microsoft Foundry、GitHub AI 和 Security Copilot 的用量。客户可以预付或按月支付。AI Flex 计划通过企业版 Microsoft 客户协议（[MCA](https://learn.microsoft.com/azure/cost-management-billing/microsoft-customer-agreement/onboard-microsoft-customer-agreement)）提供。

### Microsoft Copilot Studio 按量计费 Copilot Credit

Microsoft Copilot Studio 按量计费 Copilot Credit 计量器让组织可以按账单月内智能体实际消耗的 Copilot Credits 数量后付费。无需预先承诺，组织即可扩展用量，并以灵活性、可扩展性应对季节性变化，不因超额而中断，保障关键业务流程的业务连续性。

定价：$0.01/Copilot Credit

计量器定义：Microsoft Copilot Studio 按量计费 Copilot Credit 计量器统计智能体消耗的 Copilot Credits 总数。该用量在账单月末按欠款计费。

**Microsoft Copilot Studio 按量计费 Copilot Credit 产品摘要**

| SKU 说明 | Microsoft Copilot Studio 按量计费 Copilot Credit |
| --- | --- |
| 计费配置 | 管理支出策略与计费计划（[了解计费详情](https://learn.microsoft.com/en-us/microsoft-copilot-studio/billing-licensing#copilot-studio-pay-as-you-go)） |
| 计量器名称 | Microsoft Copilot Studio – Pay As You Go Copilot Credit |

Microsoft Copilot Studio 按量计费 Copilot Credit 计量器可以在 [Power Platform 管理中心](https://go.microsoft.com/fwlink/?linkid=2296681&clcid=0x409&culture=en-us&country=us)中配置。

### Copilot Credit 预购计划（P3）

Copilot Credit P3 是一种一年期、预付费的 Copilot Credits 购买选项。客户购买一个 Copilot Credits 池，用量会自动从 Copilot Credit P3 余额中扣减。若用量超出可用 credits 数量，客户可以追加购买 Copilot Credits，或按按量计费方式计费。未使用的 credits 在年度期限结束时失效。

**Copilot Credit 预购计划（P3）定价档位**

| 档位 | Copilot Credits | 折扣 |
| --- | --- | --- |
| 1 | 300,000 | 5% |
| 2 | 1,500,000 | 6% |
| 3 | 3,000,000 | 7% |
| 4 | 15,000,000 | 8% |
| 5 | 30,000,000 | 10% |
| 6 | 75,000,000 | 12% |
| 7 | 150,000,000 | 14% |
| 8 | 225,000,000 | 17% |
| 9 | 300,000,000 | 20% |

**Copilot Credit 预购计划产品摘要**

| SKU 说明 | Microsoft Copilot Studio |
| --- | --- |
| 计费配置 | 管理计费配置与计费计划（[了解计费详情](https://learn.microsoft.com/en-us/power-platform/admin/pay-as-you-go-overview#what-is-a-billing-plan)。） |
| SKU 名称 | Copilot Credit 预购计划（P3） |

Copilot Credit 预购计划（P3）可在 [Azure 管理门户](https://portal.azure.com/#view/Microsoft_Azure_Reservations/CreateBlade/referrer/Browse_AddCommand/autoOpenSpecPicker~/false/productType/Reservation)中配置。

Microsoft Copilot Studio 按量计费和预购计划（P3）两种购买方式都会扣减 Microsoft Azure 消费承诺（[MACC](https://learn.microsoft.com/en-us/azure/cost-management-billing/benefits/macc/track-consumption-commitment?tabs=portal)）。

关于其他购买方式（例如 Microsoft Agent 预购计划（P3）、Microsoft Copilot Studio 许可（Copilot Credit Pack）），请参阅 [Microsoft Copilot Studio 许可指南](https://go.microsoft.com/fwlink/?linkid=2320995)。

## 管理用量与支出

Copilot Credit 用量通过 Microsoft 365 管理中心（Microsoft 365 admin center，MAC）集中管理，管理员可借此治理跨工作负载、服务和智能体的 AI 消费。管理员可以监控支出与用量、配置支出策略、定义用量阈值，并在组织内管理 Copilot Credits 分配。MAC 提供 FinOps 控制手段，帮助组织扩大 AI 采用规模，同时保持对消费与成本管理的可见性。[进一步了解如何在 MAC 中管理按量计费](https://go.microsoft.com/fwlink/?LinkId=2368211)。

Microsoft 提供 Copilot Credit 估算器，帮助组织测算潜在的消费与支出。请选择与所评估的工作负载或智能体类型相匹配的估算器。

| 估算器 | 适用场景 |
| --- | --- |
| [Copilot Credit 估算器](https://nptnlopppecostweb.azurewebsites.net/#/estimator) | Microsoft Copilot Studio 中的 Copilot Cowork 与 GitHub Copilot 运行框架 |
| [面向智能体的 Copilot Credit 估算器](https://microsoft.github.io/copilot-studio-estimator/) | Copilot Studio 智能体、Dynamics 365 智能体、Microsoft 365 智能体及其他受支持的智能体体验 |

这些估算器提供参考性估算，不保证最终成本。随着估算器支持范围扩大，可能会加入更多工作负载。

## 各工作负载的按量计费

以下各节详细介绍 Copilot Cowork、Copilot Code、SharePoint 中的 Copilot、Work IQ API、Microsoft Copilot Studio、Teams Phone Agent、Microsoft Copilot Managed Runtime 和 Business Applications 通过 Copilot Credits 实现的按量计费。

## Copilot Cowork

Copilot Cowork 是一个会规划、执行并交付实际工作的智能体系统。描述你想要的成果，Cowork 就会去做：构建应用（Microsoft Frontier 计划）、发送邮件、安排会议、创建文档、在 Teams 中发帖、管理文件，同时保持用户的监督。Cowork 以 Work IQ 为基础，在 Microsoft 365 的安全与治理边界内运行，能够在企业规模上自主执行多步骤工作。[进一步了解 Copilot Cowork](http://learn.microsoft.com/en-us/microsoft-365/copilot/cowork/get-started)。

### Copilot Cowork 如何使用 Copilot Credits

用户依靠 Cowork 跨应用自主执行复杂的多步骤工作。Credit 用量随任务复杂度而变化，取决于过程中涉及的步骤与能力。

一项给定任务的 Copilot Credit 用量，取决于四类成本构成的比例：

**模型（Models）** —— 为每个任务选择的 AI 模型，可依任务对质量、速度和成本的要求而不同。

**运行时（Runtime）** —— 一种托管的云端编排，运行智能体并让它们跨任务持续工作，包括长时间运行的工作。

**上下文（Context）** —— 对工作背后的人、角色与协作方式的理解，来自邮件、文件、会议和以往的交互。

**工具（Tools）** —— 系统为完成工作所采取的动作，包括发送邮件、安排会议、更新文档等。

下面是一个说明 Cowork 如何使用 Copilot Credits 的示例视图。

![说明 Copilot Cowork 按量计费的示例场景](images/img-01-6040f3.png)

### Copilot Cowork 的任务与任务类型

Copilot Credit 消耗随所执行任务的类型与复杂度而变化。本节给出代表性任务类型的估算消耗。

| 轻度任务 | 中度任务 | 重度任务 |
| --- | --- | --- |
| 利用少量知识源完成轻度推理场景，如摘要，通常产出一份简短交付物。   - 少量来源 - 轻度推理 - 1 个或更少产出 | 在不同时间范围内引用多个来源，使用结构化推理，产出多份交付物。   - 多个来源 - 结构化推理 - 2 个以上产出 | 需要在长时间范围内做深度分析并广泛聚合来源，生成大量产出。   - 广泛聚合 - 深度推理 - 大量产出 |
| **提示词示例：** *「为我的团队创建每周状态更新，每周一早上运行——包括我最关注的优先事项，以及从我的日历中提取的一份关键高管会议短清单。」* | **提示词示例：** *「帮我准备客户会议：把相关邮件、日历项和近期文件汇总成一份基于我们模板的简报文档，再加一份销售与销售趋势的 Excel 概览和一份可直接给客户看的演示文稿。」* | **提示词示例：** *「分析 6 个月导出的产品使用数据，理解使用模式，对提示词分类，并产出一份可供管理层使用的报告。」* |
| 估算 Credits **100 - 300** | 估算 Credits **300 - 700** | 估算 Credits **> 700** |

*这些数字是粗略的规划估算。实际定价会随工作流和使用模式而变化。*

### Copilot Cowork 中的 Microsoft Copilot Studio 智能体与工作流（公共预览）

用户可以在 Copilot Cowork 中用自然语言创建 Microsoft Copilot Studio 智能体与工作流。创作活动被视为 Copilot Cowork 用量，遵循其按量计费模式。这些智能体或工作流执行时，产生的消耗被视为 Microsoft Copilot Studio 用量。

### Copilot Cowork 中的应用

**构建应用**

借助 Cowork，用户可以用自然语言以安全、受治理的方式构建应用。用户描述想要创建的应用，Cowork 便生成该应用所需的数据架构和用户界面。

在 Copilot Cowork 中构建的应用通过 Copilot Credits 按量计费。Copilot Credit 消耗取决于所用的大语言模型（LLM）、应用的复杂度，以及创建过程中涉及多少生成与迭代。

**Copilot Cowork 中的应用场景与估算成本**

| 轻度 | 中度 | 重度 |
| --- | --- | --- |
| **构建应用：** 构建应用的实际 credit 用量取决于所用的 LLM 模型、应用复杂度，以及创作过程中涉及的生成与迭代量。 | | |
| **提示词示例：**「构建一个研讨会中心，与会者可以查看日程、分会场资料、实验练习并提交反馈。再加一个管理页面来管理分会场。」 | **提示词示例：**「创建一个高接触捐赠人任务管理器，显示今天有哪些人到访、每位捐赠人为何需要关注，并让中心经理完成和跟踪后续任务。」 | **提示词示例：**「构建一个供应商合规审计工作区。让质量经理上传证书、从 Dataverse 提取审计发现、从 SharePoint 提取联系人，并触发一个按我们的风险评分标准为供应商打分的智能体。加一个带重试的状态看板、一个审批或驳回的审核页、一个列出失败项的异常页，并把通过的结果导出到 Azure Blob 存储。」 |
| 估算 Credits：**250 - 450** | 估算 Credits：**400 - 750** | 估算 Credits：**700 - 1350 +** |

*这些数字是粗略的规划估算。*

**托管、运行和管理应用**

在 Copilot Cowork 中构建的应用部署到 Copilot Managed Runtime 主机。许可、场景与估算成本见 [Microsoft Copilot Managed Runtime](https://licensingdocs-cms.azurewebsites.net/licensing/docs/cms/editGuidanceDoc/CopilotCreditsGuide#section-title-display-1253)。

[进一步了解在 Cowork 中构建应用](https://aka.ms/appsincowork)。

### 管理 Copilot Cowork 的用量与支出

为帮助组织把这一模式转化为实际规划，估算 Cowork 用量最简单的方法是：先确定用户数量，再按轻度、中度、重度画像建模用量强度，最后套用每次提示词的估算价格。这一方法可以基于预期行为来预测用量。

估算 Cowork 的 Copilot Credits：

1. 确定 Cowork 用户数量（按用户画像分组）
2. 估算每类画像的提示词数量（覆盖轻度、中度、重度提示词）
3. 套用每次提示词的平均价格（覆盖轻度、中度、重度提示词）

结果：Cowork 的月度 Copilot Credit 支出估算

![](images/img-02-3ca3a8.png)![](images/img-02-3ca3a8.png)

组织可以用同样的方法建立自己的估算，调整用户数量、强度假设和成本输入以反映自身环境，可使用[这个简单透明的模型](https://nptnlopppecostweb.azurewebsites.net/#/estimator)。

### Copilot Cowork 前置条件

**开始使用 Copilot Cowork 需要满足以下条件：**

- Microsoft Copilot 用户 SL（User SL）
- 在 Microsoft Copilot 环境中启用 Cowork
- 启用 Copilot Credits 按量计费
- 在租户中[启用](https://learn.microsoft.com/en-us/microsoft-365/copilot/connect-to-ai-subprocessor) Anthropic

关于 Cowork 的更多信息，请参阅 Microsoft Learn 上的 [Copilot Cowork 入门](https://learn.microsoft.com/en-us/microsoft-365/copilot/cowork/get-started)一文。

## Copilot Code（Microsoft Frontier 计划）

Copilot Code 让知识工作者也能用上编程的能力。它帮助人们把想法变成仪表板、跟踪器和应用，并以自己的工作上下文为基础。可选的 Azure DevOps 或 GitHub 连接可带来跨团队的版本管理、通过拉取请求协作，以及自动化。[进一步了解 Copilot Code](https://aka.ms/copilot-code-docs)。

### Copilot Code 如何使用 Copilot Credits

用户用 Copilot Code 创建、改进和发布解决方案时会消耗 Copilot Credits。Credit 用量随场景复杂度而变化，取决于过程中涉及的步骤与能力。

一个给定场景的 Copilot Credit 用量，取决于四类成本构成的比例：

- **模型（Models）** - 为每个任务选择的 AI 模型，可依任务对质量、速度和成本的要求而不同
- **上下文（Context）** - 对工作背后的人、角色与协作方式的理解，来自邮件、文件、会议和以往的交互
- **工具（Tools）** - 系统为完成工作所采取的动作，包括发送邮件、安排会议、更新文档等
- **运行时（Runtime）** - 一种托管的云端编排，运行智能体并让它们跨任务持续工作，包括长时间运行的工作

**下面是一个说明 Code 如何使用 Copilot Credits 的示例视图**

![](images/img-03-95b4d0.png)

### Copilot Code 中的 Microsoft Copilot Studio 智能体与工作流（公共预览）

用户可以在 Copilot Code 中用自然语言创建 Microsoft Copilot Studio 智能体与工作流。创作活动被视为 Copilot Code 用量，遵循其按量计费模式。这些智能体或工作流执行时，产生的消耗被视为 [Microsoft Copilot Studio](https://licensingdocs-cms.azurewebsites.net/licensing/docs/cms/editGuidanceDoc/CopilotCreditsGuide#section-title-display-1240) 用量。

### Copilot Code 的任务与任务类型

Copilot Credit 消耗随所执行任务的类型与复杂度而变化。本节给出面向信息工作者的代表性任务的估算消耗。实际 Copilot Credit 消耗可能不同。

| 轻度任务 | 中度任务 | 重度任务 |
| --- | --- | --- |
| 直接、边界明确的工作，判断成分少，通常无需检索——一份清晰的产出。 | 一个边界明确的输入，或一个范围更广、带检索和中等程度综合的工作流。 | 跨多个来源和工具、判断密集的工作，产出多份交付物。 |
| **提示词示例：** 站会计时器  *构建一个站会会议计时器，按参与者轮转，带可视倒计时，并在每人时间结束时提醒。* | **提示词示例：** 新员工入职清单  *根据新员工记录构建一份入职清单，按阶段显示完成情况，并标记逾期或无人负责的步骤。* | **提示词示例：** 买方 ROI 来源  *构建一个可调整的 ROI 应用，加入保守、预期和激进三种采用情景并做敏感性分析，用账户使用情况做初始数据，同时标记不完整的输入。* |
| 估算 Credits **25 - 60** | 估算 Credits **75 - 100** | 估算 Credits **> 200** |

*这些数字是粗略的规划估算。实际 credit 消耗会随工作流和使用模式而变化。*

### 在 Copilot Code 中托管、运行和管理应用

在 Copilot Code 中构建的云托管应用部署到 Copilot Managed Runtime 主机。许可、场景与估算成本见 [Microsoft Copilot Managed Runtime](https://licensingdocs-cms.azurewebsites.net/licensing/docs/cms/editGuidanceDoc/CopilotCreditsGuide#section-title-display-1253)。

### 管理 Copilot Code 的用量与支出

为帮助组织把这一模式转化为实际规划，估算 Code 用量最简单的方法是：先确定用户数量，再按轻度、中度、重度画像建模用量强度，最后套用每次提示词的估算价格。这一方法可以基于预期行为来预测用量。

**估算 Code 的 Copilot Credits：**

1. 确定 Code 用户数量（按画像分组，如企业内部知识工作者、管理层与高层领导、面向客户的知识工作者、技术工作者）
2. 估算每类画像的提示词数量（覆盖轻度、中度、重度提示词）
3. 套用每次提示词的平均价格（覆盖轻度、中度、重度提示词）

**结果：** Code 的月度 Copilot Credit 支出估算

### Copilot Code 前置条件

- Microsoft Copilot USL
- 启用 Copilot Credits 按量计费

[从这里](https://aka.ms/copilot-code-docs)开始使用 Copilot Code。

## Autopilot（Frontier 计划）

Autopilot 是一个个人化、主动、持久的智能体，替你分担工作。它不等待提示，而是持续连接你的优先事项、监控要紧的事，帮助工作不断推进。它可以做诸如搭建并管理一整套供应商评审流程这样的事：制定日程与倒排计划，然后自行处理准备工作、会议和后续跟进，直至主动联系相关方索取进展。组织可以控制 Autopilot 能访问什么、保护它使用的数据并应对威胁。IT 还可以通过 [Agent 365](https://learn.microsoft.com/en-us/microsoft-agent-365/overview) 在一个地方查看 Autopilot 的使用情况、管理其工具并衡量其业务价值。

### Autopilot 如何使用 Copilot Credits

用户依靠 Autopilot 跨应用自主执行长时间、多步骤的工作。Copilot Credit 用量取决于以下驱动因素：

1. **工作有多复杂：** 需要更多规划、推理和跨应用协调的多步骤目标，比简单的单步骤任务消耗更多 credits。
2. **运行频率：** 重复性或持续性的工作，例如持续管理收件箱或定期跟踪承诺事项，每次 Autopilot 查看或行动都会消耗 Copilot Credits。
3. **访问多少信息：** Autopilot 为理解工作而调用的邮件、文件、会议和聊天越多，消耗的 Copilot Credits 就越多。
4. **采取哪些动作：** Autopilot 完成的每个动作，例如发送邮件、安排会议或更新文档，都会增加 Copilot Credit 用量。

Copilot Credit 用量包括：

- 智能体账号、邮箱地址以及对 Microsoft 365 资源（例如 Exchange 和 OneDrive 工作区）的持续访问，按月收取 100 Copilot Credits/智能体的固定费用
- 智能体的全部活动按量计费。包括：
  - 使用智能体独立的 Microsoft 365 资源，例如收发邮件、长期存放工作交付物
  - 对智能体持续使用其 Exchange 和 OneDrive 工作区的相关防护
  - 任何模型、上下文、运行时或工具的用量
    - **模型（Models）** – 为每个任务选择的 AI 模型，可依任务对质量、速度和成本的要求而不同
    - **上下文（Context）** – 对工作背后的人、角色与协作方式的理解，来自邮件、文件、会议和以往的交互
    - **运行时（Runtime）** – 一种托管的云端编排，运行智能体并让它们跨任务持续工作，包括长时间运行的工作
    - **工具（Tools）** – 系统为完成工作所采取的动作，包括更新文档、访问网站等

### Autopilot 用量

月度规划估算基于早期的重复性用例（每个 Autopilot 每月的 credits，按 20 个工作日计）。这些估算使用早期用例计算，包括持续管理收件箱、定期在 Outlook 和 Teams 中跟踪承诺事项，以及 Teams 指派的工作。随着新能力推出，我们将持续更新 Copilot Credit 区间。

Autopilot 用量档次
Autopilot 消耗的 Copilot Credits 取决于它如何使用，而不是谁在使用。有四件事决定用量：它处理多少个场景、多久运行一次、每次运行有多复杂，以及调用多少信息。

| 轻度使用 | 中度使用 | 重度使用 |
| --- | --- | --- |
| 一项任务，经常执行，每次使用相对较少的信息。 | 几项任务，每天运行几次，每次使用大量信息。 | 多项任务，经常执行，每次使用大量信息。 |
| 场景：单一场景 | 场景：多个场景 | 场景：多个场景 |
| 运行频率：每天多次运行 | 运行频率：每天运行次数较少 | 运行频率：每天多次运行 |
| 运行复杂度：简短、简单的运行 | 运行复杂度：多步骤运行 | 运行复杂度：多步骤运行 |
| 使用的信息：每次运行少量 | 使用的信息：每次运行大量 | 使用的信息：每次运行大量 |
| **示例：** 全天对收到的邮件进行分类和归档。 | **示例：** 每天几次起草详细回复并跟踪承诺事项。 | **示例：** 全天管理邮件、跟踪承诺事项并处理 Teams 任务。 |
| 估算 credits 5,000-10,000/月 | 估算 credits 15,000-25,000/月 | 估算 credits >40,000/月 |

*每个 Autopilot 每月的 Copilot Credits 估算，按 20 个工作日计。场景包括收件箱管理、承诺事项跟踪和 Teams 中指派的工作。仅为规划估算；实际用量会有差异。*

### 管理 Autopilot 的用量与支出

为帮助组织把这一模式转化为实际规划，我们建议：确定 Autopilot 用户规模、估算各用量档次的比例、用这些变量计算每月 credit 用量，再套用适用的 credit 价格估算支出。

### Autopilot 前置条件

- 加入 Microsoft Frontier 计划
- Microsoft Copilot USL
- 启用 Copilot Credits 按量计费
- 管理员必须在 Microsoft 365 管理中心启用 Autopilot，并激活 Autopilot
- 管理员必须配置以下控制：
  - **身份平台：** Microsoft Entra Agent ID（自动预配）
  - **隔离的运行环境：** Microsoft 本地容器（Microsoft local containers，MXC）
  - **不可篡改的审计日志与成本管理：** Microsoft 365 审计日志与 Agent 365 成本管理

除上述必需控制外，以下控制**高度推荐**：

- **访问与授权治理：** Microsoft Entra ID Governance（最小权限访问）、Microsoft Entra Global Secure Access（工具、MCP 和数据检查）以及 Microsoft Entra Conditional Access。
- **数据安全与内部风险：** Microsoft Purview 数据丢失防护与 Microsoft Purview 内部风险管理。
- **威胁防护：** Microsoft Defender XDR 与 Dynamic Agent Risk。

为实现最安全的配置，还建议以下控制：

- **智能体安全：** Microsoft Perception（有限预览）、Microsoft Entra Conditional Access 动态控制（有限预览）、Microsoft Entra ID Governance 动态权限（有限预览）

本许可与控制指南适用于 Frontier 公共预览。正式可用时可能适用额外要求与安全建议。

**如何从 Microsoft 获得这些必需和高度推荐的能力？**

- 必需的 Microsoft 安全能力：**Intune P1/ME3、任意 Microsoft 365 商业许可**
- 高度推荐的 Microsoft 安全能力：**Entra Suite、Purview Suite/ME5、Defender Suite/ME5、Agent 365 付费许可**

## Copilot Chat（Frontier 计划）

**Copilot Chat** 为工作提供安全的 AI 聊天，让用户提问、探索想法、采取行动，以及创建和改进内容。Chat 可访问来自领先 AI 提供商的多个模型。用户可以选择模型，或选择 Auto 让 Copilot 为每个请求挑选合适的模型。每个模型都经过评估、验证，并以企业级防护部署。

### Copilot Chat 按量计费模型如何消耗 Copilot Credits

日常 AI，包括 Auto 和模型选择，包含在用户订阅许可（USL）中，受适用限额约束。高级 AI，例如特定的前沿模型，或在达到限额后继续使用某个模型，需要按量计费并消耗 Copilot Credits。一次给定聊天的 Copilot Credit 用量，取决于四类成本构成的比例：

- **模型（Models）** - 为每个任务选择的 AI 模型，可依任务对质量、速度和成本的要求而不同
- **上下文（Context）** - 对工作背后的人、角色与协作方式的理解，来自邮件、文件、会议和以往的交互
- **运行时（Runtime）** - 一种托管的云端编排，运行智能体并让它们跨任务持续工作，包括长时间运行的工作
- **工具（Tools）** - 系统为完成工作所采取的动作，例如发送邮件、安排会议和更新文档

### Copilot Chat 按量计费模型的场景

在 Chat 中使用按量计费模型，会在两种场景下消耗 Copilot Credits：

1. **达到限额后继续使用某个模型：** Chat 中有些模型作为用户订阅许可（USL）的一部分带有限额提供。如果用户达到限额，可以选择通过按量计费继续使用该模型，这会消耗 Copilot Credits。
2. **使用前沿模型：** 有些前沿模型，如 GPT Astra 和 Claude Fable，需要按量计费。任何用量都会消耗 Copilot Credits。

### 管理 Copilot Chat 的用量与支出

Copilot Chat 中的模型使用采用集中式的 Copilot Credits 成本管理体验。管理员可以监控 credit 用量和可用余额、查看报表与支出趋势、设置支出限额与策略、在接近阈值时收到提醒，并通过 Microsoft 365 管理中心管理购买与分配。终端用户可以通过输入「/cost」查看一次聊天用了多少 credits，并查看在月度限额重置前还剩多少 credits。

### Copilot Chat 按量计费前置条件

- Microsoft 365 Copilot 用户订阅许可（USL）
- 启用 Copilot Credits 按量计费
- 在支出策略中启用「Models with usage-based billing in Chat and Office」服务

[进一步了解 Copilot Chat 按量计费](https://learn.microsoft.com/en-us/copilot/plan/user-subscription-license-usage-based-billing)。

## Microsoft Copilot 中的视频制作（Frontier 计划）

Copilot 中的视频制作把想法、文档和工作内容变成人们可以看、可以听的旁白视频，而不只是阅读，并通过对话完成创建与改进。可以从一句提示词、OneDrive 中的 Word、PowerPoint 或 PDF 文件，或你工作中的相关上下文开始，然后说明视频给谁看、他们应该带走什么。Copilot 创建一段完整视频，包含脚本、画面、自然配音和音乐，你可以通过对话预览和调整，从故事和画面到配音、节奏和语言。

它面向需要把现有工作内容变成视频、却没有时间、工具或专业视频制作技能的信息工作者。示例场景包括团队负责人讲解新流程、HR 团队欢迎新员工，或销售赋能负责人为销售准备客户会议。视频在网页版 Clipchamp Video Hub 中创建，导出为 MP4 文件。

### Microsoft Copilot 中的视频制作如何使用 Copilot Credits

用户用 Microsoft Copilot 中的视频制作创建和改进视频时会消耗 Copilot Credits。每生成一段视频都会消耗 Copilot Credits，而每一次改进轮次，例如更改故事、画面、配音、节奏或语言，都会消耗额外 credits。一段给定视频的 Copilot Credit 用量取决于：

- **视频长度：** 较长的视频比短片段需要更多脚本、旁白和画面。
- **来源与工作上下文：** 取材于会议、文件、邮件和其他工作内容的视频，比由简单提示词生成的视频需要更多检索和推理。
- **复杂度：** 跨多个来源的深度推理和生成的图像，相比简单的旁白和基础剪辑会增加消耗。
- **改进次数：** 初稿之后的每一次改进轮次都会消耗额外 credits，因此修订次数会影响一段视频的总量。

### Copilot 视频制作任务

Copilot Credit 消耗随所创建视频的类型与复杂度而变化。下表的档位是代表性任务下每段视频的粗略规划估算。每一次改进轮次都会消耗额外 credits，实际消耗会随视频长度、来源、改进次数和使用模式而变化。
**视频制作：** 每段视频的估算 credits
**每段生成视频的规划档位：** 每一次改进轮次都会消耗额外 credits。

| 轻度视频任务 | 中度视频任务 | 重度视频任务 |
| --- | --- | --- |
| 用一句提示词讲解一个简单话题或快速想法，带旁白和基础改进。 | 取材于你的会议、文件和邮件，回顾工作、分享进展、传递知识。 | 跨多个来源做深度推理并生成图像，用于培训或高管叙事。 |
| - 极少的工作上下文 - 最长 30 秒 - 旁白、轻度剪辑 | - 少量工作来源 - 最长 2 分钟 - 旁白、音乐、结构 | - 跨工作的多个来源 - 最长 5 分钟 - 生成的图像 |
| **提示词示例：** *「把这份通知变成一段 30 秒的视频，给我的团队看：[粘贴文本]」* | **提示词示例：** *「总结我上周的会议，找出一段 2 分钟以内的视频里需要我处理的任务。」* | **提示词示例：** *「做一段视频，用来培训新员工了解项目交付方法论。按需生成图像，时长限制在 5 分钟。」* |
| 估算 Credits **< 200** | 估算 Credits **200 - 450** | 估算 Credits **> 500** |

*实际 credit 消耗会随视频长度、来源、改进次数和使用模式而变化。*

### 管理视频制作的用量与支出

估算 Microsoft Copilot 中视频制作的 Copilot Credit 需求：

1. 确定有多少用户会制作视频，按画像分组（例如团队负责人、赋能与 HR 团队、销售人员）。
2. 估算每类画像每月会制作多少轻度、中度、重度视频。
3. 套用上表规划档位中每段视频的估算 credits，并为改进留出余量，因为每一次改进轮次都会消耗额外 credits。

Microsoft Copilot 中的视频制作通过 Microsoft 365 管理中心「Copilot > 成本管理」下的按量计费管理。管理员在那里控制谁可以制作视频、可以使用多少 Copilot Credits、月度限额提醒，以及按支出策略、用户、组和服务划分的消费。

### Copilot 中视频制作的前置条件

- 每位制作视频的用户都需要 Microsoft Copilot 许可。
- 可访问 Frontier 计划，Copilot 中的视频制作在该计划中以预览形式提供。
- 启用 Copilot Credits 按量计费，并在包含该用户的支出策略中启用 Copilot 中的视频制作。

## SharePoint 和 OneDrive 中的 Copilot

SharePoint 和 OneDrive 中的 Copilot 为团队带来智能体能力，让他们可以提问并运行工作流。对于 SharePoint 和 OneDrive，团队可以用自然语言创建和管理 Office 文件、规则和技能。SharePoint 用户还可以大规模创建和编辑网站页面、交互式报表和文档库。

### SharePoint 和 OneDrive 中的 Copilot 如何使用 Copilot Credits

日常的个人生产力体验包含在 Microsoft Copilot USL 中。需要更大规模、自动化或实时处理的高级能力与任务使用按量计费，并消耗 Copilot Credits。

Copilot Credit 消耗随所执行任务的类型与复杂度而变化。以下是通过 Microsoft Copilot 许可包含、或通过 Copilot Credits 按量计费提供的代表性任务类型示例。

**日常生产力包含在 Microsoft Copilot 许可中：**

- 提问、查找内容并了解进展
- 创建 HTML、Word、Excel 或 PowerPoint 文件
- 创建简单的规则、审批和确定性工作流
- 重命名和共享单个文件
- 创建和管理技能
- 使用自动填充元数据处理
- 创建和编辑页面、文档库或列表（仅 SharePoint）

**高级能力与规模化操作通过 Copilot Credits 按量计费提供：**

- 跨大型或无界内容集工作，包括大规模综合与文档审阅
- 创建和编辑文件
- 构建多步骤的复杂 AI 工作流，例如在定时 AI 自动化中使用技能
- 使用实时高级自动填充（近实时处理）及其他持续的 AI 驱动元数据处理
- 直接向文档库和页面生成新图像，并编辑现有页面
- 获取跨网站、页面、新闻和文档的网站与内容表现分析（仅 SharePoint）
- 创建完整的网站和解决方案（仅 SharePoint）
- 大规模创建和编辑页面、文档库和列表（仅 SharePoint）

### SharePoint 中的 Copilot 任务

Copilot Credit 消耗随所执行的 SharePoint 中的 Copilot 任务的类型与复杂度而变化。下表给出轻度、中度和重度任务的代表性示例。

| 轻度任务 [[1](#Note1)] | 中度任务 [[2](#Note2)] | 重度任务 [[2](#Note2)] |
| --- | --- | --- |
| 处理一个条目或一小套明确定义的内容，完成一项聚焦的任务。   - 以一个或一小批选定文件为基础 - 一项聚焦、一次性的任务 - 产出少量输出 | 在一个已知范围内跨一组已定义的内容进行审阅、创建或更新信息。   - 一个选定文件夹或内容集 - 多次 AI 辅助动作 - 固定的重复节奏 - 产出数百项输出 | 跨大型内容集工作，或反复运行 AI 以完成范围广泛、持续进行的工作。   - 大型或开放式内容集 - 反复的 AI 分析或更新 - 大规模或持续的工作 - 产出数千项输出 |
| **提示词示例：**  *「这份合同有终止条款吗？」*  *「用这个 Excel 文件生成一份 HTML 报表。」*  *「把这个列表项的状态更新为「已完成」。」*  *「设置一个提醒，当这个文档库中有文档变更时通知我。」* | **提示词示例：**  *「总结这个文件夹里各份合同的终止条款。」（文件夹有 1000 个文件）*  *「根据这 250 个交易室生成一份摘要」*  *「审阅并重新标记这个项目文件夹中的文档。」（文件夹有 500 个文件）* | **提示词示例：**  *「找出所有含终止条款的合同」（在含 10,000 个文件的文档库中）*  *「生成一份 HTML 报表，汇总 1000 个交易室的销售情况。」*  *「重新标记这个文档库中的每个文档」（文档库含 50,000 个文件）*  *「搭建一个完整的入职网站：包含资源、福利信息和须知事项。」* |

1.*通过 Microsoft 365 Copilot 许可提供*

2.*通过 Microsoft 365 Copilot 许可提供，并需要 Copilot Credits。*

### 管理 SharePoint 和 OneDrive 中的 Copilot 的用量与支出

SharePoint 中的 Copilot 采用集中式的 Copilot Credits 成本管理体验。管理员可以监控 credit 用量和可用余额、查看报表与支出趋势、设置支出限额与策略、在接近阈值时收到提醒，并通过 Microsoft 365 管理中心管理购买与分配。终端用户可以通过提示「/cost」查看一项任务用了多少 credits，并查看在月度限额重置前还剩多少 credits。

### SharePoint 和 OneDrive 中的 Copilot 前置条件

- Microsoft Copilot USL
- 包含 SharePoint 或 OneDrive 的 Microsoft 365 订阅
- 启用 Copilot Credits 按量计费
- 在 Microsoft 365 管理中心中，管理员必须创建支出策略，并通过启用 Microsoft Copilot 中的「Advanced work for SharePoint」或「Advanced work for OneDrive」为适用用户配置访问权。
- 对于网站范围的实时高级自动填充，还必须为该 SharePoint 网站启用按量计费。元数据随时间逐步填充的自动填充，仍包含在使用 Microsoft Copilot 许可的用户范围内。

[进一步了解 SharePoint 中的 Copilot](https://learn.microsoft.com/en-us/sharepoint/copilot-in-sharepoint-get-started)

## Teams Phone Agent

Teams Phone Agent 是一个 AI 驱动的接待员，为电话通信加入会话智能，帮助组织提升客户服务。Teams Phone Agent 会问候来电者、回答常见问题、安排预约，并带着上下文把来电转接给合适的人或部门。通过与 Microsoft Copilot Studio 集成，企业可以将自定义的会话语音智能体嵌入 Teams Phone Agent，处理计费、订单状态、库存管理、客户支持等专门工作流。

### Teams Phone Agent 如何使用 Copilot Credits

Credit 用量随模型使用、通话时长以及 Teams Phone Agent 在通话中所执行任务的复杂度而变化。

一次给定通话的 Copilot Credit 用量，取决于三类因素的比例：

- **模型（Models）** - AI 模型负责实时、低延迟的会话交互，对终端用户进行聆听（接收音频）、推理和说话（输出音频），包括对受支持的语音和语言做实时翻译与转写。为每个任务选择的 AI 模型可依任务对质量、速度和成本的要求而不同。
- **工具（Tools）** - 智能体为满足用户意图所使用的推理和动作会扩大 Copilot Credit 用量，包括回答问题、查找用户/分机联系人、安排预约和转接来电。
- **运行时（Runtime）** - Copilot Credit 用量随智能体在每次通话中参与的时间长度而扩大。通话越长，Copilot Credit 消耗越多。

### Teams Phone Agent 任务

本节给出代表性通话类型的示例性消耗计算。实际 Copilot Credit 消耗可能不同。

| 轻度通话 0-60 秒  简单信息请求 | 中度通话 1-2 分钟  信息加动作 | 复杂通话 > 2 分钟  端到端客户旅程 |
| --- | --- | --- |
| 客户需要快速获得单个问题或请求的答案。交互通常只涉及一个客户意图、一次 Teams Phone Agent 响应或动作。   - 执行 1-2 个智能体动作 - 直接的客户询问 - 所需推理极少 | 客户的请求需要跟进，或在同一次对话中有多个请求。交互可能需要组合多项 Teams Phone Agent 能力。   - 执行 3-5 个智能体动作 - 多项能力组合 | 客户的询问较复杂，需要高级推理和多步骤工作流，通常组合多项 Teams Phone Agent 能力。   - 执行 6 个以上智能体动作 - 三项以上能力组合 - 多步骤工作流编排 |
| 示例场景：   - 问答（例如营业时间） - 转接到某个部门 - 转接到某个人 | 示例场景：   - 问答 + 问答 - 问答 + 智能路由 - 查找用户并转接 | 示例场景：   - 问答 × 5 - 问答 + 预约 - 问答 + 预约 + 智能路由 |
| 估算 Credits：**5-15 Copilot Credits** | 估算 Credits：**15-40 Copilot Credits** | 估算 Credits：**40 < Copilot Credits** |

*请注意，这些示例仅用于说明，不一定典型或符合预期。*

**轻度通话类别**

一家酒店集团用 Teams Phone Agent 在来电者联系前台员工之前，回答旅客的常见问题，例如入住政策、停车和设施。一位客人致电前台询问酒店的退房政策。Teams Phone Agent 接听电话，听取问题，并说明标准退房时间是上午 10 点。

客人随后结束通话。这通电话可能让酒店花费 5 到 15 Copilot Credits，因为：

- *任务数量与复杂度：* Teams Phone Agent 对一个简单的来电问题给出了一个答案。
- *通话时长：* 交互相对较短，持续不到一分钟。

**中度通话类别**

一家汽车服务中心用 Teams Phone Agent 回答客户问题并预约保养。一位新客户致电中心的服务热线，询问是否提供换机油服务。Teams Phone Agent 确认提供，然后在客户询问时给出中心的位置和营业时间。客户接着就一个车辆问题提出专业询问，可能需要更复杂的维修。Teams Phone Agent 收集相关上下文，将通话转接给维修技师，并提供 AI 生成的对话摘要。这让员工了解来电原因，也减少客户重复说明的需要。

这通电话可能让汽车服务中心花费 15 到 40 Copilot Credits，因为：

- *任务数量与复杂度：* Teams Phone Agent 执行了三项中等复杂度的任务：两项问答任务和一次带上下文摘要的智能转接。
- *通话时长：* 交互时长中等，持续一到两分钟。

**复杂通话类别**

假设某市政府的废弃物管理部门用 Teams Phone Agent 帮助来电者解决问题和提出服务请求。一位新居民在晚上致电，要求开通垃圾收集服务，并先询问每周的收运时间表。Teams Phone Agent 询问该居民住在哪个服务区，并确认该区域的垃圾在周三收集。居民随后询问可用的垃圾收集选项和费率。Teams Phone Agent 说明可用的垃圾桶尺寸及相应的月费。接着，居民询问市政府是否有供居民自行投放垃圾的填埋场。Teams Phone Agent 确认有两个地点，并提供地址和开放时间。最后，居民要求开立新账户并提供账单信息。由于财务部门晚上已下班、没有员工在岗，Teams Phone Agent 帮助居民与一位财务专员预约第二天可用的时间，让居民有一个可预期的时间获得帮助。

这通电话可能让市政府花费超过 40 Copilot Credits，因为：

- *任务数量与复杂度：* Teams Phone Agent 执行了大约六项或更多任务，包括多轮问答，随后是一项涉及预约的较复杂任务。
- *通话时长：* 对话持续时间较长，超过两分钟。

**Teams Phone Agent 搭配 Copilot Studio 自定义语音智能体（Copilot Studio 扩展性）（[Microsoft Frontier 计划](https://licensingdocs-cms.azurewebsites.net/licensing/docs/cms/editGuidanceDoc/CopilotCreditsGuide#section-title-display-1261)）**

当 Teams Phone Agent 将来电者转接给 Copilot Studio 自定义语音智能体时，Teams Phone Agent 的计费停止，与该自定义语音智能体的交互开始单独计费。当 Copilot Studio 自定义语音智能体将来电者转回 Teams Phone Agent 时，自定义语音智能体的计费停止，Teams Phone Agent 的计费恢复。Copilot Studio 自定义语音智能体的用量按适用的 Copilot Studio 消耗模式单独计费。费用取决于构建自定义智能体时选择的能力与编排，[进一步了解 Copilot Studio 计费费率](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management#copilot-credits-billing-rates)。

### 管理用量与支出

为帮助组织把这一模式转化为实际规划，建议的做法是把来电分为轻度、中度、复杂三类；确定每类的通话量；再乘以估算费率。这一方法可以基于预期行为来预测成本。

### Teams Phone Agent 前置条件

- Microsoft Teams Phone
- Teams Phone Resource Account 许可
- 在 Teams 管理中心配置 Teams Phone Agent
- 启用 Copilot Credits 按量计费

[进一步了解 Teams Phone Agent](https://learn.microsoft.com/en-us/microsoftteams/aa-cq-plan-teams-phone-agent-ubb)

## 智能呼叫代接（公共预览）

智能呼叫代接（Intelligent call delegation）代表用户接听来电，让用户可以保持专注而不错过重要电话。在 Teams 通话设置中启用后，它会筛查垃圾来电，并询问来电者为何联系。

如果来电时间敏感，它会尝试实时转接。否则，它会让来电者选择留言，或通过 [Microsoft Bookings](https://learn.microsoft.com/en-us/microsoft-365/bookings/bookings-overview?view=o365-worldwide) 预约后续通话。每次筛查通话后，Copilot 会提供关键主题、来电者上下文和建议的后续步骤摘要，让用户无需阅读完整记录即可回应。

### 智能呼叫代接如何使用 Copilot Credits

客户可以用智能呼叫代接代表单个用户筛查和处理来电。Credit 用量随模型使用、通话时长以及通话中所执行任务的复杂度而变化。

一次给定通话的 Copilot Credit 用量，取决于三类因素的比例：

- **模型（Models）** - 负责实时、低延迟对话的 AI 模型：对来电者聆听（接收音频）、推理和说话（输出音频），包括对受支持的语音和语言做实时翻译与转写。用量随任务对质量、速度和成本的要求而变化。
- **运行时（Runtime）** - 用量随 AI 在每次通话中参与的时间长度而扩大。通话越长，消耗的 Copilot Credits 越多。
- **工具（Tools）** - 用量随 AI 为满足来电者意图所执行的推理和动作而扩大，包括回答问题、查找用户/分机联系人、安排预约和转接来电。

### 智能呼叫代接任务

| 轻度通话 0 - 30 秒 | 中度通话 30 - 60 秒 | 复杂通话 > 1 分钟 |
| --- | --- | --- |
| 简单信息请求 | 信息加动作 | 端到端客户旅程 |
| 来电者需要快速联系到被叫方，或有问题要问机主。交互通常只涉及一个来电者意图、一次智能呼叫代接响应或动作。   - 执行 1 - 2 个代接动作 - 直接的询问 - 所需推理极少 | 来电者的请求需要跟进，或在同一次对话中有多个请求。交互可能需要组合多项智能呼叫代接能力。   - 3 - 5 个智能体动作 - 多项能力组合 | 来电者的询问较复杂，需要高级推理和多步骤工作流，通常组合多项智能呼叫代接能力。   - 执行 6 个以上智能体动作 - 三项以上能力组合 |
| 示例场景：   - 问答 - 转接给机主 - 垃圾来电检测 | 示例场景：   - 后续预约 - 问答 + 后续预约 - 查找用户并转接 | 示例场景：   - 问答 + 后续预约 - 转接给机主 + 后续预约 - 多轮会议预约 |
| 估算 Credits 0 - 1 Copilot credits | 估算 Credits 1 - 2 Copilot credits | 估算 Credits > 2 Copilot credits |

*这些数字是粗略的规划估算。实际 credit 消耗会随工作流和使用模式而变化。*

### 管理智能呼叫代接的用量与支出

为帮助组织把这一模式转化为实际规划，建议的做法是把来电分为轻度、中度、复杂三类；确定每类的通话量；再乘以估算费率。这一方法可以基于预期行为来预测成本。

[进一步了解智能呼叫代接](https://support.microsoft.com/en-us/teams/copilot/use-copilot-call-delegation-in-microsoft-teams)。

### 口译智能体中的交替传译

Teams [口译智能体（Interpreter agent）](https://learn.microsoft.com/en-us/microsoftteams/interpreter-agent-teams)中的交替传译（Consecutive interpretation），在每位说话人说完之后，为其把话大声翻译给会议中的所有人，让跨语言对话更自然。这种逐轮进行的体验利用每句已完成语句的上下文，帮助形成更清晰、更具互动性的讨论。该体验支持 10 种语言的双语对话：英语、法语、德语、意大利语、日语、韩语、葡萄牙语、西班牙语、简体中文和繁体中文。

请注意，交替传译不同于口译智能体中的同声传译。同声传译是口译智能体中的一种模式，对说话人的话做实时的语音到语音翻译。同声传译适合演示及其他以单向收听为主的会议体验。

### 交替传译如何使用 Copilot Credits

交替传译启用期间会消耗 Copilot Credits，主要取决于被传译会议的时长。消耗会随对话的长度和流程而变化，包括停顿和说话人轮换。Credits 通过组织者适用的计费策略计费；参会者使用该功能不产生费用。

### 交替传译任务

| 标准会议 30 分钟 | 较长对话 45 分钟 | 延长讨论 60 分钟 |
| --- | --- | --- |
| 估算 Credits 160 - 260 Copilot Credits | 估算 Credits 190 - 320 Copilot Credits | 估算 Credits 300 - 400 Copilot Credits |

*这些数字是粗略的规划估算。实际 Credits 可能随会议时长和对话流程而变化。*

### 管理交替传译的用量与支出

为估算需求，请在表中选择最接近你典型被传译会议时长的档位（标准会议、较长对话或延长讨论），然后把它的估算 Copilot Credits 乘以你在给定时期内预计进行的被传译会议次数。

之后，管理员可以用 Microsoft 365 管理中心中的支出策略，控制哪些用户和组可以访问符合条件的服务、每个策略覆盖哪些服务，并设置支出限额。[进一步了解](https://learn.microsoft.com/en-us/microsoft-365/copilot/usage-based-billing-overview-copilot-credits) Copilot Credits 的按量计费与成本管理。

### 交替传译前置条件

请注意，口译智能体中的交替传译仅在 Teams 会议中受支持。只有会议的组织者或联合组织者才能启用交替传译。会议中的启用者必须具备以下条件：

- Microsoft Teams
- Microsoft Copilot USL
- 启用 Copilot Credits 按量计费

## Work IQ API

Microsoft Work IQ API 让开发者能够构建智能体和 AI 驱动的应用，安全地对 Microsoft 365 数据做推理。Work IQ API 通过 A2A、MCXP 和 REST 协议提供，支持对组织数据和动作的权限感知访问。Work IQ API 是把 Work IQ 智能层开放给开发者的访问机制，让应用和智能体在保留权限、合规与治理控制的同时对 Microsoft 365 数据做推理。

Work IQ 是一个工作场所智能层，为整个组织的业务数据、内容和交互提供语义理解。它建立在四个核心组件之上：聊天、上下文、工具和工作区，持续把来自 Microsoft 365 和业务系统的信号转化为可供智能体用于基础支撑、推理和权限感知的智能。其成果是一个为智能体智能、速度和企业级效率而构建的平台，带来更高的利用率，并让「设计即安全与治理」现在可以通过 API 访问。把更多 AI 处理转移到 Work IQ 运行时，可将上下文检索和工具使用所需的 token 减少最多 80%，从而降低智能体解决方案中的 Copilot Credit 消耗。

**注意：** Work IQ API 与 Dynamics 365、Power Platform 和 Dataverse 中的业务应用工具集成，为 Copilot 和智能体提供共享上下文，用以理解业务数据、记录之间的关系以及指导后续步骤的业务规则。这种共享上下文让 Copilot 和智能体能够高效执行业务流程。
场景说明与更多信息见「业务应用工具，包括模型上下文协议（MCP）」。

### Work IQ API 如何使用 Copilot Credits

用量分两部分计费：查询式消费（基础支撑、检索和推理）的可变费用，以及动作和工具的固定部分。

| 查询类型 | 范围 | Copilot Credits 消耗 |
| --- | --- | --- |
| Work IQ Chat 或 Context API | 可变 | 查询式消费——基础支撑、检索和推理。由模型、运行时、上下文和工具驱动。 |
| Work IQ Tools API | 固定 | 每次 API 调用 0.1 Copilot Credit，用于动作和工具。 |

### Work IQ API 体验

由于成本随用量和强度而变化，通过代表性场景最容易理解定价。下列区间为示例，会随查询复杂度而变化：

| 场景 | Work IQ API 示例 | 估算 Copilot Credits |
| --- | --- | --- |
| 轻度 | 「找出我的经理分配给我的任务或待办事项，并整理成清单。」 | 15 - 30 credits / 任务 |
| 中度 | 「审阅最近的客户访谈邮件，找出主要主题和对路线图的影响，并推荐三项排定优先顺序的产品行动，附上一致性、取舍和反对意见。」 | 30 - 60 credits / 任务 |
| 重度 | 「你是业务伙伴，也是对公关敏感的编辑。你的工作是根据我们最近一次路线图高管评审，并结合最新会议、文档以及我们 CMO 最关心的事，产出 Level 1 和 Level 2 摘要。」 | 60 - 100 credit / 任务 |

### 管理 Work IQ API 的用量与支出

Work IQ API 可以代表任何 Microsoft 365 用户在智能体和 AI 解决方案中调用。这些智能体可以构建在多种智能体构建平台上，例如 Microsoft Copilot Studio、Azure Foundry 等。在这些智能体和 AI 解决方案场景中使用 Work IQ API，按 Copilot Credits 计费。Work IQ API 不作为权益包含在 Microsoft Copilot 许可中。

Microsoft Copilot 原生构建在 Work IQ 之上，无需调用 Work IQ API。在 Microsoft Copilot 体验（例如聊天）、Word、Excel、PowerPoint 等应用中的 AI 体验，或 Microsoft Copilot 原生包含的智能体（例如 Researcher、Facilitator 和 Analyst）中访问 Work IQ 不产生额外费用。上述用量费用仅适用于通过 Work IQ API 访问 Work IQ。

**注意：** Retrieval API 和 Chat API 等较早的 API 的许可没有变化。已获 Microsoft Copilot 许可的用户使用这些 API 不收费。这一许可模式目前将继续。

### Work IQ API 前置条件

- 为租户[启用](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/enable-work-iq?tabs=entra-admin) Work IQ
- 启用 Copilot Credits 按量计费

[进一步了解 Work IQ API](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/api-overview)

## Microsoft Copilot Studio

Microsoft Copilot Studio 是一个全面的会话式 AI 平台，让用户能够用自然语言或图形界面创建、定制和部署智能体、应用、工作流和智能体流。借助 Copilot Studio，用户可以轻松设计、测试和发布针对特定需求定制的智能体，用于跨行业、部门和角色的内部或外部场景。许可详情见 [Microsoft Copilot Studio 许可指南](https://go.microsoft.com/fwlink/?linkid=2320995)。

### Copilot Studio 如何使用 Copilot Credits

Copilot Studio 在不同的创作和运行时体验中使用 Copilot Credits，取决于制作者构建什么以及这些解决方案在哪里运行。
一个关键概念是**运行框架（harness）**。运行框架是让智能体能够规划、推理、保持上下文，并与工具、系统或其他智能体交互以完成任务的软件脚手架。运行框架针对不同场景做了优化，在某些情况下，所选的运行框架会影响创作和运行时执行期间 Copilot Credits 的消耗方式。
Copilot Studio 使用三种主要的运行框架：

| 运行框架 | 说明 |
| --- | --- |
| **Microsoft Copilot 运行框架** | **智能体与工作流：** 构建自动化端到端业务流程的智能体。 |
| **客户对话运行框架** | **面向客户的智能体：** 构建可在语音和聊天中回答问题、完成任务并提供支持的智能体。 |
| **标准运行框架** | **智能体与智能体流：** 构建带预定义主题和流程的基于规则的会话式智能体。 |

除智能体、工作流和智能体流之外，Copilot Studio 还让制作者能够**构建应用并发布到 Copilot Managed Runtime 主机**。另外，Copilot Chat 智能体可以用组织知识扩展 Microsoft Copilot。

### Copilot Studio 的创作体验与智能体、工作流的运行使用

**Microsoft Copilot 运行框架**
Microsoft Copilot 运行框架的创作：
使用 Microsoft Copilot 运行框架构建智能体和工作流，会在由 LLM 驱动的创建体验中消耗 Copilot Credits，包括自然语言创作、评估和预览。手工的、非 LLM 的配置不需要 Copilot Credits。关于按量计费以及 Copilot Credits 如何计量，请参阅[按量计费概览](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/billing-credit-overview)。

**使用 Microsoft Copilot 运行框架的自然语言创建**

| 轻度创建场景 | 中度创建场景 | 重度创建场景 |
| --- | --- | --- |
| 1 - 2 轮对话 | 3 - 5 轮对话 | 6 轮以上对话 |
| **提示词示例：**「创建一个智能体，读取我收件箱里的邮件，当我与它聊天时，它能总结我错过的待办事项，这样我就不用把邮件全读一遍。」 | **提示词示例：**「构建一个知识经纪人，只允许使用两个工具：Azure DevOps Search work items 和 Work Item Get Details，其他工具全部禁用。它还应集成一个 SharePoint 产品文档索引（product-docs-index）和公开文档站点 Contoso Product Docs。在指令中，它应使用 ADO 工具查内部工程文档和工作项，并依赖 SharePoint 知识库获取经过整理的权威产品知识。我还希望它能发邮件。」 | **提示词示例：**「创建一个案例升级经理智能体，能把专业产品问题委派给产品排障员，使用确定性工具做升级交接，并用 Outlook 通知支持经理。把该确定性工具配置为接受 case Id、severity、customer Name、issue Summary 和 assigned Engineer 作为输入，并把 Outlook 工具配置为向 supportmanager@contoso.com 发送升级通知。以支持运营 SharePoint 站点和 https://support.contoso.com/escalation-policy 上的升级政策页面作为其基础。启用这个智能体的记忆。」 |
| 估算 Credits **1 - 20** | 估算 Credits **21 - 60** | 估算 Credits **61 +** |

*这些数字是粗略的规划估算。实际定价会随工作流和使用模式而变化。*

关于使用 GitHub Copilot 运行框架时 Copilot Studio 的许可详情，请参阅 [Microsoft Copilot Studio 许可指南](https://go.microsoft.com/fwlink/?linkid=2320995)。

### Microsoft Copilot 运行框架的运行时 / 场景

用 Microsoft Copilot 运行框架构建的智能体和工作流可以自主执行复杂的多步骤任务。Copilot Credit 用量随所执行工作的复杂度增加。

**运行时成本由四个因素驱动：**

- **模型（Models）** - 为每个任务选择的 AI 模型，可依任务对质量、速度和成本的要求而不同。
- **运行时（Runtime）** - 一种托管的云端编排，运行智能体并让它们跨任务持续工作，包括长时间运行的工作。
- **上下文（Context）** - 对工作背后的人、角色与协作方式的理解，来自邮件、文件、会议和以往的交互。
- **工具（Tools）** - 系统为完成工作所采取的动作，包括发送邮件、安排会议、更新文档等。

由于用量取决于这些因素，估算成本最有效的方式是通过代表性场景。以下示例仅为说明，实际 credit 消耗会随任务复杂度而变化。

**Microsoft Copilot 运行框架的运行时场景**

| 轻度智能体场景 | 中度智能体场景 | 重度智能体场景 |
| --- | --- | --- |
| 利用少量知识源完成轻度推理场景，如摘要，通常产出一份简短交付物。   - 少量来源 - 轻度推理 - 1 个或更少产出 | 在不同时间范围内引用多个来源，使用结构化推理，产出多份交付物。   - 多个来源 - 结构化推理 - 2 个以上产出 | 需要在长时间范围内做深度分析并广泛聚合来源，生成大量产出。   - 广泛聚合 - 深度推理 - 大量产出 |
| **提示词示例：**「查看（某人姓名）最新的每日运营邮件，核实运营工作簿中有 Daily Logs 表，并向 Ops-Support 发一条状态摘要。」 | **提示词示例：**「汇编一份日终运营摘要，统计录入条目数和所有标记项，并发布到 Ops-Support 频道。」 | **提示词示例：**「对设施 AQL 执行跨多年（2020-2025）的水合规审计：重新计算每日取水量，标记每一次超过 150,000 GPD 限值的情况，与 NPDES 许可条件和 pH/浊度日志做关联，然后撰写完整审计报告，并通过 SharePoint、Teams 和邮件分发。」 |
| 估算 Credits **100 - 300** | 估算 Credits **300-500** | 估算 Credits **> 500** |

*这些数字是粗略的规划估算。实际定价会随工作流和使用模式而变化。*

### 客户对话运行框架

**客户对话运行框架的运行时：**
构建帮助客户通过自然语音和聊天获得答案、完成任务的智能体。客户对话运行框架通过按量计费使用 Copilot Credits。消耗取决于文本还是语音、时长、模型选择、对话量以及智能体执行的工作。

**客户对话运行框架的运行时场景**

| 轻度对话场景 | 中度对话场景 | 重度对话场景 |
| --- | --- | --- |
| 一通简短的语音电话或简短的数字聊天，以极少的推理解决一个简单请求。   - 语音约 2 分钟 - 简单 FAQ 或确认 - 很少或没有工具使用 | 一次多轮交互，收集上下文并使用一两个工具完成请求。   - 语音约 5 分钟 - 跨时段的适度推理 - 一两个工具 | 一次长交互，跨多个事实和工具推理，以规划和执行一个解决方案。   - 语音约 10 分钟 - 延长的工具辅助工作流 |
| 对话示例：*「支持热线几点关门？」或「确认我的付款是否已收到。」* | 对话示例：*「找到我的订单，解释延迟原因，并在发货前更新收货地址。」* | 对话示例：*「调查几笔有争议的扣费，与我的服务记录比对，更正账户并确认后续步骤。」* |
| 数字渠道 5 - 15 credits | 数字渠道 15 - 25 credits | 数字渠道 25 - 50 credits |
| GenAI 语音 20 - 30 credits | GenAI 语音 50 - 75 credits | GenAI 语音 100 - 150 credits |
| 高级（S2S）34 - 44 credits | 高级（S2S）85 - 110 credits | 高级（S2S）170 - 220 credits |

*这些数字是粗略的规划估算。实际 credit 消耗会随工作流和使用模式而变化。*
[进一步了解客户对话运行框架。](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview-customer-conversation)

### 标准运行框架

使用标准运行框架构建的智能体和智能体流，在 Microsoft 渠道中的创作与运行时执行包含在 Microsoft Copilot USL 中（适用公平使用限额），包括 Copilot Chat 智能体。除此之外需要 Copilot Credits。Copilot Credit 费率见 Copilot Studio 的[计费费率与管理](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management#copilot-credits-and-events-scenarios)。

### Microsoft Copilot Studio 中的应用

**构建应用**

制作者可以在 Copilot Studio 中构建应用，并发布到 Copilot Managed Runtime 主机。在 Copilot Studio 中构建的应用通过 Copilot Credits 按量计费。Copilot Credit 消耗取决于所用的大语言模型（LLM）、应用的复杂度，以及创作过程中涉及的生成与迭代量。

| 轻度 | 中度 | 重度 |
| --- | --- | --- |
| 构建应用：这些数字是粗略的规划估算。 | | |
| 提示词示例：*「构建一个研讨会中心，与会者可以查看日程、分会场资料、实验练习并提交反馈。再加一个管理页面来管理分会场。」* | 提示词示例：*「创建一个高接触捐赠人任务管理器，显示今天有哪些人到访、每位捐赠人为何需要关注，并让中心经理完成和跟踪后续任务。」* | 提示词示例：*「构建一个供应商合规审计工作区。让质量经理上传证书、从 Dataverse 提取审计发现、从 SharePoint 提取联系人，并触发一个按我们的风险评分标准为供应商打分的智能体。加一个带重试的状态看板、一个审批或驳回的审核页、一个列出失败项的异常页，并把通过的结果导出到 Azure Blob 存储。」* |
| 估算 Copilot Credits：250 - 450 | 估算 Copilot Credits：400 - 750 | 估算 Copilot Credits：700 - 1350+ |

**托管、运行和管理应用**

在 Microsoft Copilot Studio 中构建的应用部署到 Copilot Managed Runtime 主机。许可、场景与估算成本见 Microsoft Copilot Managed Runtime。

[进一步了解在 Microsoft Copilot Studio 中构建应用](https://go.microsoft.com/fwlink/?linkid=2320995)。

### 管理 Copilot Studio 的用量与支出

组织可以通过评估计划部署的智能体、应用和工作流类型，预期用户数量，预期流量水平以及每个解决方案中用到的功能，来估算 Copilot Studio 的消耗。Copilot Credit 消耗取决于设计、编排、知识源、工具、工作流和用户交互模式。预测预期用量有助于组织规划预算，并使支出与预期成果相一致。

**估算 GitHub Copilot 运行框架的 Copilot Credits**

1. 确定预期部署的智能体、应用和工作流。
2. 估算用户量和交互频率。
3. 评估解决方案复杂度，包括编排、知识源、动作、工作流和 AI 工具。
4. 使用 [Microsoft Copilot Credit 估算器](https://nptnlopppecostweb.azurewebsites.net/#/estimator)根据流量、编排、知识和工具使用情况，测算潜在的 Copilot Credit 消耗与支出。（*该估算器提供单个智能体每月 Copilot credit 的参考性估算，不保证最终成本。*）

### Copilot Studio 前置条件

- 可访问 Microsoft Copilot Studio（在主页打开新体验开关，即可看到 App Preview 磁贴）。
- 启用 Copilot Credits 按量计费

[进一步了解 Microsoft Copilot Studio](https://go.microsoft.com/fwlink/?linkid=2320995)。

## Microsoft Copilot Managed Runtime（付费公共预览）

Copilot Managed Runtime 让组织能够在 Microsoft 托管的环境中，以企业级治理、安全、监控和管理控制来部署、托管、运行和管理应用。应用可以在 Copilot Cowork、Microsoft Copilot Studio、Copilot Code 或第三方开发工具中构建，然后部署到 Copilot Managed Runtime 主机。托管、运行时和管理会消耗 Copilot Credits。

用以下解决方案构建的应用可以用 Copilot Managed Runtime 托管、运行和管理。

- Copilot Cowork
- Copilot Studio
- Copilot Code
- 第三方开发工具

### Copilot Managed Runtime 如何使用 Copilot Credits

部署到 Copilot Managed Runtime 主机的应用的托管、运行时和管理通过 Copilot Credits 计费。用量以 API 调用计量，按每次 API 调用 0.1 Copilot Credits 的费率计费。通过智能体和 Work IQ API 进行的额外 AI 驱动用量，通过单独的按量计费消耗 Copilot Credits。

**Copilot Managed Runtime 的用量计量与费率**

| 用量计量 | Copilot Credits 消耗费率 |
| --- | --- |
| [API 调用](https://aka.ms/cmrruntimelearn) | 每次 API 调用 0.1 Copilot Credits |

对于拥有 Power Apps Premium USL 的用户，在 Copilot Managed Runtime 主机中运行应用是包含在内的，但受[现有](https://learn.microsoft.com/en-us/power-platform/admin/api-request-limits-allocations#licensed-user-request-limits) Power Apps Premium 请求限额约束。超出这些请求限额的用量按上述费率通过 Copilot Credits 计费。更多信息请参阅[请求限额与分配](https://learn.microsoft.com/en-us/power-platform/admin/api-request-limits-allocations#licensed-user-request-limits)和 [Microsoft Copilot Studio 许可指南](https://go.microsoft.com/fwlink/?linkid=2320995)。

**Copilot Managed Runtime 场景与估算成本**

| 轻度 | 中度 | 重度 |
| --- | --- | --- |
| 托管、运行和管理一个应用 [[1](#Note1)] | 托管、运行和管理一个应用 [[1](#Note1)] | 托管、运行和管理一个应用 [[1](#Note1)] |
| 由少数人用于表单等简单任务的小型个人或团队应用，连接器使用较少。 | 带多个连接器、在一个部门内每日使用量中等的部门级应用。 | 用户众多、中间层与连接器流量很大的企业级或业务单元级应用。 |
| 估算 Copilot Credits：**10 - 50 / 应用 / 月** | 估算 Copilot Credits：**300 - 500 / 应用 / 月** | 估算 Copilot Credits：**3,000 - 5,000 / 应用 / 月** |

1. 构建应用的实际 credit 用量取决于所用的 LLM 模型、应用复杂度，以及创作过程中涉及的生成与迭代量。

2.估算值是基于每次 API 调用 0.1 Copilot Credits 费率下 API 调用量的示例，不反映 Power Apps Premium USL 中包含的请求限额。实际消耗随应用使用情况而变化。智能体和 Work IQ API 另行消耗 Copilot Credits。

*这些数字是粗略的规划估算。*

[进一步了解 Copilot Managed Runtime](https://review.learn.microsoft.com/en-us/microsoft-365/managed-apps/?view=o365-worldwide&branch=main)。

## Copilot Managed Runtime 与 Microsoft Fabric 集成（公共预览）

用 Copilot Cowork 或兼容的第三方开发工具构建、并托管在 Copilot Managed Runtime 上的应用，可以连接多种数据源，例如 Microsoft Fabric、SharePoint 或组织现有的数据系统。当 Fabric 用作数据后端时，它提供数据库、数据 API（GraphQL）和存储，而 Copilot Managed Runtime 继续提供应用托管、安全和企业管理。通过这一集成产生的 Fabric 用量通过 Copilot Credits 按量计费，并用你现有的 Copilot Managed Runtime 治理控制来管理。

举例来说，一位制作者请 Copilot Cowork 构建一个团队费用跟踪应用，并选择 Fabric 作为数据后端。费用记录保存在 Fabric 存储中。当团队成员提交或查看一笔费用时，应用通过数据 API 发送请求，SQL 数据库保存或取回该记录，并按所用的计算量消耗 Copilot Credits。

### Microsoft Fabric 集成如何使用 Copilot Credits

作为 Copilot Managed Runtime 集成的一部分，Fabric 用量按 Copilot Credits 计费，依据是应用的 SQL 数据库和数据 API（GraphQL）所消耗的 Fabric 计算量。

**Fabric 集成的用量计量与基础费率**

| 用量计量 | Copilot Credits 消耗基础费率 |
| --- | --- |
| Fabric 计算 | 每秒 0.005 Copilot Credits |

最终账单以基础费率为基础，经区域定价、按需倍数和各项 Fabric 工作负载消耗率调整后，以 Copilot Credits 计费。无需购买 Fabric 容量。

**Fabric 集成场景与估算基础成本**

|  | 轻度 | 中度 | 重度 |
| --- | --- | --- | --- |
| **应用使用情况** | 由少数人用于表单等简单任务的小型个人或团队应用，连接器使用较少。 | 带多个连接器、在一个部门内每日使用量中等的部门级应用。 | 用户众多、中间层与连接器流量很大的企业级或业务单元级应用。 |
| **估算数据库每日活跃小时** | 每天 0.5 - 1 小时 | 每天 3 - 4 小时 | 每天 8 - 10 小时 |
| **估算每月 Copilot credits** | 250 - 500 / 月 | 1,650 - 2,150 / 月 | 4,700 - 5,600 / 月 |

*这些是基于基础费率、以数据库每日活跃小时为代理指标的粗略规划估算。不含区域定价。Fabric 工作负载以 Copilot credits 计费的实际金额，取决于各项 Fabric 工作负载的消耗率、区域定价和按需倍数。*

### 前置条件

要让系统为你的应用创建 Fabric 工作区和后端资源，你需要同时具备：

- 以下 Microsoft Fabric 许可之一：Power BI Premium Per-User（PPU）、Power BI Pro 或 Fabric Free 许可
- 启用 Copilot Credits 按量计费

[进一步了解 Copilot Managed Runtime](https://review.learn.microsoft.com/en-us/microsoft-365/managed-apps/?view=o365-worldwide&branch=main)。

## Microsoft Contact Center Intelligence（CCI）

Microsoft Contact Center Intelligence（CCI）是一个联络中心解决方案，让组织无需整体替换现有联络中心平台，即可用智能化的客户服务体验改造现有联络中心。CCI 同时支持 Microsoft 和第三方联络中心系统，提供自助服务、坐席辅助、质量管理和联络中心运营等能力。

### Contact Center Intelligence 如何使用 Copilot Credits

CCI 旨在支持语音、聊天、网页、Teams Phone 和联络中心场景，包含构建面向客户的会话式智能体、人工坐席辅助、质量评估、分析和运营自动化等能力。

可计费的 CCI 工作负载示例包括联络中心智能体（Customer Assist Agent、Quality Assurance Agent 和 Service Operations Agent）、联络中心工作流与编排、实时辅导与评估，以及客户对话和语音体验。

本节给出受支持的 Contact Center Intelligence 智能体的代表性任务类型的估算 Copilot Credit 用量。

#### Customer Assist Agent（语音和数字交互）

Customer Assist Agent 通过把自主自助服务与对服务代表的实时辅助相结合，支持客户交互。该智能体理解客户需求并解决问题，在实时交互中协助代表，并主动联系客户。

| 低强度智能体场景 | 中度智能体场景 | 高强度智能体场景 |
| --- | --- | --- |
| 知识和上下文有限的简短客户交互。   - 以数字聊天为核心；实时语音可选。 - 无工具或仅一次查询；不预期有确定性主题。 - 不要求 CC 集成；预期有实时转接。 | 边界明确的多步骤交互；实时语音是决定性特征。   - 中度知识/上下文；多次查询和一次更新。 - 确定性主题有边界且可选；集成可选。 - 转接是例外路径；升级时传递上下文。 | 冗长、分支众多的交互，知识与上下文广泛。   - 实时语音为决定性特征；多次查询和动作。 - 确定性流程覆盖必需路径；CC 集成是核心。 - 转接是设计中的结果；上下文传递是核心。 |
| **示例：** 用有限知识回答一次简短的数字聊天查询，最多一次查询。 | **示例：** 处理一次带查询和一次更新的语音交互；若升级则传递上下文。 | **示例：** 运行带查询和动作的分支语音流程，然后带着客户上下文转接。 |
| 估算 Credits 2 - 5 | 估算 Credits 10 - 15 | 估算 Credits 20 - 25 |

*这些数字是粗略的规划估算。实际 credit 消耗会随工作流和使用模式而变化。*

[进一步了解 Customer Assist Agent。](https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/overview-contact-center-agents#customer-assist-agent)

#### Quality Assurance Agent

Quality Assurance Agent 评估对话，提供质量评分和详细的评估洞察，帮助主管采取有依据的行动以提升质量。

| 低强度智能体场景 | 中度智能体场景 | 高强度智能体场景 |
| --- | --- | --- |
| 在关闭时对一段已关闭的对话评估一次。   - 仅默认指标；人工抽样与调查。 - 不预期有辅导和提醒。 - 不预期有诊断和预测性 CSAT。 | 实时评估：消息中每 4 轮 / 语音中每 10 秒一次。   - 场景特定的自定义指标和护栏；关闭后洞察。 - 质量下滑提醒；问题特定诊断。 - 智能解释；部分覆盖；抽样的预测性 CSAT。 | 每一轮实时辅导，带对话中的实时提示。   - 完整的自定义质量库；持续监控与提醒。 - 持续的对话/KPI\* 根因智能体诊断。 - 对所有对话预测 CSAT；100% 已完成对话都被评估。 |
| **示例：** 手动抽样一段已完成的对话，在关闭时评估并人工调查。 | **示例：** 检查一段被标记的对话；请求问题特定诊断并查看关闭后洞察。 | **示例：** 使用实时提示和提醒；查看 AI 推荐的自动浮现的纠正措施。 |
| 估算 Credits 5 - 10 | 估算 Credits 每轮 5 - 10 | 估算 Credits 每轮 10 - 20 |

*这些数字是粗略的规划估算。实际 credit 消耗会随工作流和使用模式而变化。*

[进一步了解 Quality Assurance Agent](https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/manage-quality-evaluation-agent?toc=%2Fdynamics365%2Fcustomer-service%2Fadminister%2Ftoc.json&bc=..%2F..%2Fbreadcrumb%2Ftoc.yml)。

#### Service Operations Agent

Service Operations Agent 是一个自助服务智能体，在保持完整运营控制的同时，支持联络中心环境的配置、治理和优化。该智能体预配联络中心组件、用自然语言配置设置，并实时编排对话。

| 低强度智能体场景 | 中度智能体场景 | 高强度智能体场景 |
| --- | --- | --- |
| 在多个屏幕间手动确认，自定义设置且无模板。   - 静态、手动配置的路由；基本的历史报表。 - 不预期有诊断和模拟。 - 单一渠道的临时治理。 | 引导式会话配置核心渠道、路由和队列。   - 一个行业模板；针对特定问题的按需诊断。 - 有边界的测试；一个意图/画像；定期基于规则的路由变更。 - 历史加流式分析；对少数渠道的可选治理。 | 自动化端到端预配：渠道、路由、队列知识。   - 完整的 5x5 行业模板库；多个工作流。 - 持续的智能体健康检查，带自动化修复建议。 - 优化的队列分配；完整可观测性；规模化治理。 |
| **示例：** 跨屏幕手动配置路由并查看基本的历史报表。 | **示例：** 按常规方式设置一个队列；测试一个意图/画像，并针对特定问题请求诊断。 | **示例：** 上线前模拟：多画像、多意图和并发呼叫负载测试。 |
| 估算 Credits 每次设置 15 - 20 | 估算 Credits 每次设置 35 - 45 | 估算 Credits 未指定 |

*这些数字是粗略的规划估算。实际 credit 消耗会随工作流和使用模式而变化。*

[进一步了解 Service Operations Agent。](https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/overview-contact-center-agents#service-operations-agent-preview)

### 管理 Contact Center Intelligence 的用量与支出

为帮助组织把这一模式转化为实际规划，估算 Contact Center Intelligence 用量最简单的方法是：先确定用户数量，再按轻度、中度、重度场景建模用量强度，最后套用每次提示词的估算 credit 消耗。这一方法有助于根据预期使用情况预测 Copilot Credit 消耗。

#### 估算 Contact Center Intelligence 的用量与支出

1. 确定组织计划使用的联络中心智能体。
2. 根据预期的使用模式和工作负载需求，估算每个智能体的预期用量。
3. 使用 Microsoft [Copilot Credit 估算器](https://nptnlopppecostweb.azurewebsites.net/#/estimator)测算 Copilot Credit 消耗，估算所选智能体的预期用量。（*该估算器提供每月 Copilot Credit 用量的参考性估算，不保证最终成本。*）
4. 汇总各联络中心智能体的估算 Copilot Credit 需求，据此规划合适的 Copilot Credit 容量。
5. 监控实际 Copilot Credit 消耗，按需调整容量或用量。

**注意：** Microsoft Copilot Studio 的管理能力让管理员可以查看已计费的 credits，并为单个智能体配置每月消耗限额。

### Contact Center Intelligence 前置条件

- 配置并连接所需的联络中心环境和客户互动渠道。
- 启用 Copilot Credits 按量计费

## 业务应用

在整个业务应用范围内，Copilot Credits 为 Dynamics 365 和 Power Platform 中的 AI 与智能体能力提供动力，credit 消耗随各许可中已包含的能力而异。

### 业务应用工具，包括模型上下文协议（MCP）

Dynamics 365、Power Platform 和 Dataverse 中的业务应用工具为 Microsoft Copilot 和智能体提供共享上下文，用以理解业务数据、记录之间的关系以及指导后续步骤的业务规则。这种共享上下文让 Copilot 和智能体能够高效执行业务流程。这些工具可以通过 Work IQ API、MCP 服务器或其他受支持的集成界面暴露。
同样的模式适用于各业务职能。业务应用工具提供在销售、服务、财务、运营和供应链中采取行动所需的上下文。例如：

- 重新分配负责人：「为账户负责人创建一个后续任务，并把设备问题指派给区域服务经理。」
- 升级服务问题：「升级这个未解决的设备案例，把优先级设为紧急，并将它关联到续约合同和受影响的设备。」
- 更新合同记录：「把设备问题的解决记录为一项续约条件，并把约定的服务承诺加入合同。」

#### 业务应用工具（包括模型上下文协议（MCP））如何使用 Copilot Credits

业务应用工具通过按量计费消耗 Copilot Credits。消耗遵循 Work IQ API，并随交互类型而变化，如下所示。

| 查询类型 | Copilot Credits 消耗 | 使用业务应用工具的示例场景 |
| --- | --- | --- |
| **Work IQ Chat 或 Context API** | **可变：** 消耗随用于基础支撑、检索和推理的模型、运行时、上下文和工具而变化。 | - 以来自 Dataverse 的业务上下文为基础生成回答 - 使用 Dynamics 365 Sales 或 Customer Service MCP 工具，通过「审查商机风险并推荐行动」等工具进行非确定性、基于 LLM 的交互 |
| **Work IQ Tools API** | **固定：** 每次 API 调用 0.1 Copilot Credits，用于确定性动作和工具。 | - 使用确定性 API 更新 Dataverse 表中的一条记录 - 使用 Dynamics 365 Sales 工具执行「列出案例」等确定性业务动作 - 使用 Power Apps 工具创建一条新记录 |

使用底层业务数据和服务的使用权需要相应的 Dynamics 365 或 Power Platform 许可。

业务应用工具在所有集成界面（无论是通过 Work IQ API、MCP 服务器还是其他受支持的集成界面）都遵循上述按量计费。

[进一步了解业务应用工具](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/business-applications-work-iq?toc=/power-platform/business-applications-work-iq/toc.json&bc=/power-platform/breadcrumb/TOC.json)。

### Dynamics 365 智能体

预构建和自定义的 Dynamics 365 智能体都会消耗 Copilot Credits。这些 credits 在租户层面共享，因此应分配到各环境，以管理跨工作负载的用量。定价与许可详情见 [Dynamics 365 许可指南](https://go.microsoft.com/fwlink/?LinkId=866544&clcid=0x409)。

### Power Apps

**Power Apps Premium**
以下 Power Apps Premium 场景可能消耗 Copilot Credits。

**Copilot Managed Runtime**

访问 Copilot Managed Runtime 包含在 Power Apps Premium 用户订阅许可（USL）中，但受[现有](https://learn.microsoft.com/en-us/power-platform/admin/api-request-limits-allocations) Power Apps Premium 请求限额约束。超出这些请求限额的运行时用量通过 Copilot Credit 按量计费。在 Copilot Managed Runtime 主机中的托管与管理，以及 AI 驱动的运行时（例如智能体和 Work IQ API），会消耗 Copilot Credits。详情请参阅[请求限额与分配](https://learn.microsoft.com/en-us/power-platform/admin/api-request-limits-allocations)和 [Microsoft Copilot Studio 许可指南](https://go.microsoft.com/fwlink/?linkid=2320995)。

**应用中的 AI 与 Microsoft Copilot**

对于 Power Platform 工作负载、Power Apps 和 Power Automate，Copilot Credits 仅在调用 AI 或智能体功能时适用，例如：

- 与应用或工作流中嵌入的 Copilot Studio 智能体交互。
- 使用 AI 工具、提示词或生成式 AI 能力（摘要、数据探索或文档处理）。
- 当用量超出已包含的权益或以 Copilot Credits 支撑时，运行 AI 工具或 Copilot 辅助功能。

定价与许可详情见 [Power Platform 许可指南](https://go.microsoft.com/fwlink/?LinkId=2085130)。

## 我们对 Microsoft Copilot 订阅许可的承诺

Microsoft Copilot 订阅继续提供全面、面向企业的体验，旨在支持日常生产力和广泛的组织采用。

按用户订阅目前包含以下能力：

- Microsoft 365 中的 Copilot Chat，通过自然语言提问、创建、分析和完成任务的主要界面。
- Microsoft 365 应用中的 Copilot 体验，包括 Word、Excel、PowerPoint、OneNote、Outlook 和 Teams。
- Microsoft 构建的智能体和体验，例如 Researcher、Analyst 和 Facilitator。
- 跨邮件、日历、文件、人员和组织上下文的 Work IQ 基础支撑。
- 访问为 Copilot 体验提供动力的多个模型，并按每项任务匹配使用。

Microsoft 继续致力于 Microsoft Copilot 体验的持续创新，并持续投入按用户提供的产品。

## 如何购买 Copilot Credits

Microsoft 为 Copilot Credits 提供多种购买渠道，以适应不同的业务需求。客户可以联系 Microsoft 合作伙伴获得端到端解决方案，或与 Microsoft 销售团队合作获取定价指导。

进一步了解[如何从 Microsoft 购买](https://download.microsoft.com/download/D/B/3/DB37B5D3-7796-4536-AC8D-8EFDB95CD52F/How%20to%20buy_Guide_Final.pdf)。

### Microsoft 合作伙伴

客户可以通过 Microsoft 云解决方案提供商（CSP）计划从合作伙伴处购买 Copilot Credits，合作伙伴负责预配、计费，并直接为客户提供支持，管理 Microsoft 云服务的完整生命周期。[联系合作伙伴](https://appsource.microsoft.com/marketplace/partner-dir)。

### Microsoft Sales Online

对于希望进一步了解 Copilot Credits、探索用例或获取定价指导的客户，Microsoft Sales Online 可以提供直接协助。请联系 [Microsoft Sales Online](https://www.microsoft.com/microsoft-365/business/sales-support)。

### Microsoft Online

客户可以直接通过 Microsoft Online 购买 Copilot Credits，从以下许可选项中选择。

- AI Flex 计划
- [按量](https://go.microsoft.com/fwlink/?linkid=2296681&clcid=0x409&culture=en-us&country=us)[计费](https://go.microsoft.com/fwlink/?linkid=2296681&clcid=0x409&culture=en-us&country=us)[计量器](https://go.microsoft.com/fwlink/?linkid=2296681&clcid=0x409&culture=en-us&country=us)
- [Copilot Credit 预](https://portal.azure.com/#view/Microsoft_Azure_Reservations/CreateBlade/referrer/Browse_AddCommand/autoOpenSpecPicker~/false/productType/Reservation)[购](https://portal.azure.com/#view/Microsoft_Azure_Reservations/CreateBlade/referrer/Browse_AddCommand/autoOpenSpecPicker~/false/productType/Reservation)[计划](https://portal.azure.com/#view/Microsoft_Azure_Reservations/CreateBlade/referrer/Browse_AddCommand/autoOpenSpecPicker~/false/productType/Reservation)

## 附录 A：Microsoft Frontier 与付费公共预览计划中提供的产品

### Microsoft Frontier 计划

Frontier 让组织在正式可用（General Availability，GA）之前提前获得新兴的 Microsoft 365 能力。[进一步了解 Microsoft Frontier 计划。](https://www.microsoft.com/en-us/microsoft-365-copilot/frontier-program)

Microsoft 保留在其自行决定的情况下，于 GA 之前随时变更定价、商业模式或服务（包括但不限于品牌、功能和可用性）而不事先通知的权利。

### Microsoft 付费公共预览计划

付费公共预览（Paid Public Preview）让符合条件的客户在正式可用（GA）之前评估和使用部分预发布的 Microsoft 功能和服务。付费公共预览中的产品受适用于预览的条款约束，详见 [Microsoft 产品](https://www.microsoft.com/licensing/terms/product/ForOnlineServices/all)[条款](https://www.microsoft.com/licensing/terms/product/ForOnlineServices/all)、[Microsoft Power Platform 与 Dynamics 365 预览版在线服务补充使用条款](https://www.microsoft.com/en-us/business-applications/legal/supp-powerplatform-preview/)，以及 [Microsoft 产品与服务数据处理附录](https://www.microsoft.com/licensing/docs/view/Microsoft-Products-and-Services-Data-Protection-Addendum-DPA?lang=1)。

Microsoft 保留在其自行决定的情况下，于 GA 之前随时变更定价、商业模式或服务（包括但不限于品牌、功能和可用性）而不事先通知的权利。
