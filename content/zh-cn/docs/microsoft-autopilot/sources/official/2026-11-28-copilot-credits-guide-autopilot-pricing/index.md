---
title: "Copilot Credits 许可指南"
linkTitle: "许可指南"
date: 2026-11-28
originalTitle: "Copilot Credits Licensing Guidance"
sourceUrl: "https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/bade/documents/products-and-services/en-us/ai/CopilotCreditsGuide.pdf"
altUrls: ["https://www.microsoft.com/licensing/guidance/CopilotCreditsGuide"]
author: "未署名"
publisher: "Microsoft"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-04
updatedAt: "2026-12-01"
tags: [开放与价格, 安全]
products: [microsoft-autopilot]
dateNote: "2026 年 12 月版（PDF 元数据修改日期 2026-12-01）；原网页版地址 2026-12-04 返回 404，指南现以 PDF 发布。Autopilot 一节较 11 月版：删除月度用量估算表（轻度 5,000–10,000、中度 15,000–25,000、重度 40,000+ credits/月）、Microsoft local containers 改称 Microsoft Execution Containers、删除结尾问答；新增销售开发智能体与服务智能体两节。"
---

{{< source-info >}}

**收录说明**：微软许可文档站的 Copilot Credits 许可指南，2026 年 12 月版 PDF 直接下载后以 pdftotext 抽取全文；原网页版地址 2026-12-04 返回 404，PDF 为现行发布形式。指南覆盖 Cowork、Code、Chat、视频制作、SharePoint 等多类工作负载的用量计费，本页摘要只写 Autopilot 相关部分。用量估算图等图表在 PDF 中为内嵌图片，已本地化到 images/，置于所在页文字末尾，位置为近似放置。**2026-12-04 发现原文更新为 12 月版：旧译文覆盖 11 月版全文，已按原文更新规则删除，已重新翻译；新增的销售开发智能体与服务智能体两节亦已翻译。**

**内容摘要**：指南公布的 Autopilot 固定收费不变：智能体账号、邮箱与 Microsoft 365 资源持续访问固定收费 100 Copilot Credits/智能体/月，全部活动另按量计费，单价为 $0.01/Copilot Credit。12 月版删除了 11 月版中的月度用量估算表（轻度 5,000–10,000、中度 15,000–25,000、重度 40,000+ credits/月），仅保留文字说明：估算以 20 个工作日计、基于收件箱持续管理、Outlook 与 Teams 的承诺跟进、Teams 指派工作等早期用例，实际用量会有差异。用量取决于四项因素：处理场景数量、运行频率、每次运行的复杂度与接入的信息量。前置条件为加入 Frontier、持有 Microsoft Copilot 许可、启用 Copilot Credits 按量计费，并由管理员在 Microsoft 365 管理中心启用 Autopilot；Frontier 预览的必需控制包括 Entra Agent ID、Microsoft Execution Containers（11 月版称 Microsoft local containers）隔离运行时、Microsoft 365 审计日志与 Agent 365 成本管理，指南另列出高度推荐与最安全配置的控制清单。

**保留理由**：Autopilot 定价口径的官方一手来源；12 月版删除分档用量估算表是定价披露的实质变化，旧译文与旧数字以本版为准。

---

Copilot Credits 许可指南

## 目录

Copilot Credits .................................................................................................................................... 3
　　概述 .................................................................................................................................................... 3
　　Copilot Credit 购买选项 .................................................................................................................... 3
　　管理用量与支出 .................................................................................................................................. 5
各工作负载的按量计费 ........................................................................................................................ 5
　　Copilot Cowork .................................................................................................................................... 5
　　Copilot Code ........................................................................................................................................ 9
　　Autopilot ............................................................................................................................................ 11
　　Copilot Chat ...................................................................................................................................... 13
　　Microsoft Copilot 中的视频制作 ...................................................................................................... 14
　　Copilot in SharePoint and OneDrive ................................................................................................ 16
　　Teams Phone Agent .......................................................................................................................... 18
　　Intelligent Call Delegation .................................................................................................................. 20
　　Interpreter Agent 中的连续口译（Consecutive Interpretation） ...................................................... 21
　　Sales Development Agent .................................................................................................................. 22
　　Service Agent ...................................................................................................................................... 25
　　Work IQ APIs ...................................................................................................................................... 27
　　Microsoft Copilot Studio .................................................................................................................... 29
　　Microsoft Copilot Managed Runtime .................................................................................................. 33
　　Microsoft Contact Center Intelligence (CCI) ...................................................................................... 35
　　业务应用 ............................................................................................................................................ 38
我们对 Microsoft Copilot 订阅许可证的承诺 .................................................................................... 40
如何购买 Copilot Credits ...................................................................................................................... 40
附录 A：Microsoft Frontier 与公开预览计划中提供的优惠 ................................................................ 42
附录 B：变更日志 .................................................................................................................................. 43

## 使用本指南

Copilot Credits 为整个 Microsoft 生态中的 AI 体验提供支持。本指南概述了 Copilot Credits 的消耗与管理方式，说明了哪些地方需要 credits、用量如何计量，以及帮助组织有效规划与治理 AI 工作负载的关键注意事项。

如需帮助确定适合组织的正确技术解决方案，包括特定产品或场景的许可要求，请咨询 Microsoft 客户团队或 Microsoft 认证合作伙伴。

所有价格均以美元计价，并可能随时更改。

## 其他信息

本指南不取代或替换涵盖使用权的任何 Microsoft 产品条款（Microsoft Product Terms）法律文件。

Microsoft 保留随时审查或更新本文档的权利，恕不另行通知。

## Copilot Credits

概述

随着 AI 工作负载变得越来越先进，特别是多步骤、智能体驱动的场景，完成一项任务所需的工作量可能差异显著。这种差异最适合采用按量计费（usage-based billing）模式，使成本与所执行的工作保持一致，以灵活的消耗方式补充基于订阅的服务。Copilot Credits 是这种按量计费模式中的通用货币，为 Microsoft 各产品中的 AI 功能提供支持。这些功能涵盖 Microsoft Copilot 体验，如 Copilot Cowork、使用 Microsoft Copilot Studio 构建的智能体与应用、Dynamics 365 与 Power Platform 中的 AI 驱动功能，以及面向智能体与 AI 解决方案的 Work IQ APIs。

每次响应、操作或运算消耗的 Copilot Credits 数量取决于所执行任务的复杂度。Copilot Credits 在租户级别汇集。组织的总成本基于所有受支持体验中消耗的 Copilot Credits 总和。这种共享模式使组织能够集中管理消耗量，并在各场景间分配用量。Copilot Credits 通过 AI Flex Plan、Microsoft Copilot Studio 按量付费 Copilot Credit 计量与 Copilot Credit Pre-Purchase Plan 提供。

## Copilot Credit 购买选项

1. AI Flex Plan

    AI Flex Plan 为客户提供了一种灵活的方式，可通过单一金额承诺购买 Copilot Credits 并为其他符合条件的消耗提供资金。该计划提供一年期或三年期，可用于 Copilot Credit 用量以及 Microsoft Foundry、GitHub AI 与 Security Copilot 的用量。客户可以预付或按月支付。AI Flex Plan 通过 Microsoft 企业客户协议（Microsoft Customer Agreement for Enterprise，MCA）提供。

2. Microsoft Copilot Studio Pay-As-You-Go Copilot Credit

    Microsoft Copilot Studio 按量付费 Copilot Credit 计量使组织能够根据智能体在一个计费月内实际消耗的 Copilot Credits 数量进行后付费。无需预先承诺，组织可以灵活、可扩展地扩大用量，并根据季节性变化确保关键业务流程的业务连续性，不会因超量而中断。

    - 定价：$0.01/Copilot Credit
    - 计量定义：Microsoft Copilot Studio 按量付费 Copilot Credit 计量统计智能体消耗的 Copilot Credits 总数。该用量在计费月末按欠费方式计费。

    Microsoft Copilot Studio Pay-As-You-Go Copilot Credit 优惠摘要

    | SKU 说明 | Microsoft Copilot Studio Pay-As-You-Go Copilot Credit |
    | 计费配置 | 管理支出策略与计费计划（了解有关计费的更多信息） |
    | 计量名称 | Microsoft Copilot Studio – Pay As You Go Copilot Credit |

    Microsoft Copilot Studio 按量付费 Copilot Credit 计量可在 Power Platform 管理中心（Power Platform admin center，PPAC）中预配。

3. Copilot Credit Pre-Purchase Plan (P3)

    Copilot Credit P3 是一种为期一年的预付费 Copilot Credits 购买选项。客户购买一定数量的 Copilot Credits，用量会自动从 Copilot Credit P3 余额中扣除。如果用量超过可用 credits 数量，客户可以购买额外的 Copilot Credits 或按按量付费方式计费。未使用的 credits 在年度期限结束时过期。

    Copilot Credit Pre-Purchase Plan (P3) 定价层级

    | 层级 | Copilot Credits | 折扣* |
    | 1 | 300,000 | 5% |
    | 2 | 1,500,000 | 6% |
    | 3 | 3,000,000 | 7% |
    | 4 | 15,000,000 | 8% |
    | 5 | 30,000,000 | 10% |
    | 6 | 75,000,000 | 12% |
    | 7 | 150,000,000 | 14% |
    | 8 | 225,000,000 | 17% |
    | 9 | 300,000,000 | 20% |

    *自 2027 年 1 月 1 日起，上述分级折扣将不再适用。

    Copilot Credit Pre-Purchase Plan 优惠摘要

    | SKU 说明 | Microsoft Copilot Studio |
    | 计费配置 | 管理计费配置与计费计划（了解有关计费的更多信息。） |
    | SKU 名称 | Copilot Credit Pre-Purchase Plan (P3) |

    Copilot Credit Pre-Purchase Plan (P3) 可在 Azure 管理门户中预配。

Microsoft Copilot Studio 按量付费与预购计划（P3）这两种购买方式都会扣减 Microsoft Azure 消费承诺（Microsoft Azure Consumption Commitment，MACC）。

有关其他购买方式（如 Microsoft Agent Pre-Purchase Plan (P3)、Microsoft Copilot Studio License (Copilot Credit Pack)）的更多信息，请参阅 Microsoft Copilot Studio 许可指南。

## 管理用量与支出

Copilot Credit 用量通过 Microsoft 365 管理中心（Microsoft 365 admin center，MAC）进行集中管理，使管理员能够治理各工作负载、服务与智能体的 AI 消耗。管理员可以监控支出与用量、配置支出策略、定义用量阈值，并管理整个组织的 Copilot Credits 分配。MAC 提供 FinOps 控制，帮助组织在保持对消耗与成本管理可见性的同时扩大 AI 采用规模。了解有关在 MAC 中管理按量计费的更多信息。

Microsoft 提供 Copilot Credit 估算器，帮助组织模拟潜在的消耗量与支出。请选择支持所评估工作负载或智能体类型的估算器。

| 估算器 | 适用对象 |
| Copilot Credit Estimator | Copilot Cowork 以及 Microsoft Copilot Studio 中的 Microsoft Copilot harness |
| Copilot Credit Estimator for agents | Copilot Studio 智能体、Dynamics 365 智能体、Microsoft 365 智能体及其他受支持的智能体体验 |

这些估算器提供参考估算值，不保证最终成本。随着估算器支持范围的扩大，可能会增加其他工作负载。

各工作负载的按量计费

以下各节详细介绍通过 Copilot Credits 实现的以下各项的按量计费：Copilot Cowork、Copilot Code、Autopilot、Copilot Chat、Microsoft Copilot 中的视频制作、Copilot in SharePoint and OneDrive、Teams Phone Agent、Intelligent Call Delegation、Interpreter Agent 中的 Consecutive Interpretation、Sales Development Agent、Service Agent、Work IQ APIs、Microsoft Copilot Studio、Microsoft Copilot Managed Runtime、Microsoft Contact Center Intelligence 与业务应用。

## Copilot Cowork

Copilot Cowork 是一个能够规划、执行并交付实际工作的智能体系统。描述想要的结果，Cowork 就会完成工作，包括构建应用、发送电子邮件、安排会议、创建文档、在 Teams 中发帖与管理文件，同时保持用户监督。Cowork 以 Work IQ 为依据，在 Microsoft 365 的安全与治理边界内运行，以企业规模自主运行多步骤工作。

Copilot Cowork 如何使用 Copilot Credits

用户依靠 Cowork 完成跨应用的复杂多步骤自主工作。Credit 用量随任务复杂度而变化，由所涉及的间歇性步骤与功能驱动。

某项任务的 Copilot Credit 用量因四类成本构成（cost buckets）的组合而异：

- 模型（Models）——为每项任务选择的 AI 模型，具体取决于任务对质量、速度与成本的要求
- 上下文（Context）——对工作背后的人员、角色与协作模式的理解，源自电子邮件、文件、会议与过往交互
- 运行时（Runtime）——运行智能体并使其持续跨任务工作的托管云编排，包括长时间运行的工作
- 工具（Tools）——系统为完成工作而采取的操作，包括发送电子邮件、安排会议、更新文档等

下图为 Cowork 如何使用 Copilot Credits 的说明性视图。

Copilot Cowork 任务与任务类型

Copilot Credit 消耗量因所执行任务的类型与复杂度而异。本节提供代表性任务类型的预计消耗量。

![图（PDF 第 7 页）](images/fig-p07.jpg)

这些数字为粗略的规划估算值。实际 credit 消耗量会因工作流与使用模式而异。

Cowork 中的 Microsoft Copilot Studio 智能体与工作流（公开预览）

用户可以在 Copilot Cowork 中使用自然语言创建 Microsoft Copilot Studio 智能体与工作流。创作活动被视为 Copilot Cowork 用量，遵循其按量计费模式。当这些智能体或工作流执行时，由此产生的消耗量被视为 Microsoft Copilot Studio 用量。

Copilot Cowork 中的应用

a. 构建应用

    借助 Cowork，用户可以利用安全、受治理的方式使用自然语言构建应用。用户描述想要创建的应用，Cowork 会生成该应用所需的数据架构与用户界面。

    Copilot Cowork 中构建的应用通过 Copilot Credits 按量计费。Copilot Credit 消耗量因所用大语言模型（large language model，LLM）、应用复杂度以及创建期间的生成与迭代量而异。

    Copilot Cowork 中的应用场景与预计成本

![图（PDF 第 8 页）](images/fig-p08-1.jpg)

![图（PDF 第 8 页）](images/fig-p08-2.jpg)

1. 构建应用的实际 credit 用量因所用 LLM 模型、应用复杂度以及创作期间的生成与迭代量而异。

这些数字为粗略的规划估算值。

b. 托管、运行与管理应用

    Copilot Cowork 中构建的应用部署到 Copilot Managed Runtime 宿主。有关许可、场景与预计成本，请参阅 Microsoft Copilot Managed Runtime。

了解有关在 Cowork 中构建应用的更多信息。

管理 Copilot Cowork 的用量与支出

为帮助组织将该模式转化为实际规划，估算 Cowork 用量的最简单方法是：先确定用户数量，再模拟轻度、中度与重度画像下的使用强度，最后套用每次提示的预计消耗量。这种方法提供了一种根据预期行为预测用量的方法。

估算 Cowork 的 Copilot Credits：

1. 确定 Cowork 用户数量（按角色分组）
2. 估算每个角色的提示数量（涵盖轻度、中度与重度提示）
3. 套用每次提示的平均价格（涵盖轻度、中度与重度提示）

结果：Cowork 的预计月度 Copilot Credit 支出

组织可以使用同样的方法建立自己的估算，调整用户数量、强度假设与成本输入，以反映其环境，使用这种简单透明的模型。

Copilot Cowork 前置条件

- Microsoft Copilot USL
- 已在 Microsoft Copilot 环境中启用 Cowork
- 已启用 Copilot Credits 按量计费
- 租户中已启用 Anthropic

了解有关 Copilot Cowork 的更多信息。

![图（PDF 第 9 页）](images/fig-p09.jpg)

## Copilot Code

（Frontier 计划）

Copilot Code 让知识工作者也能使用编码能力。它帮助人们将想法转化为基于其工作上下文的仪表板、跟踪器与应用。可选的 Azure DevOps 或 GitHub 连接增加了跨团队的版本控制、通过拉取请求实现的协作以及自动化。了解有关 Copilot Code 的更多信息。

Copilot Code 如何使用 Copilot Credits

用户使用 Copilot Code 创建、优化与发布解决方案时会消耗 Copilot Credits。Credit 用量随场景复杂度而变化，由所涉及的间歇性步骤与功能驱动。

某场景的 Copilot Credit 用量因四类成本构成的组合而异：

- 模型——为每项任务选择的 AI 模型，具体取决于任务对质量、速度与成本的要求
- 上下文——对工作背后的人员、角色与协作模式的理解，源自电子邮件、文件、会议与过往交互
- 运行时——运行智能体并使其持续跨任务工作的托管云编排，包括长时间运行的工作
- 工具——系统为完成工作而采取的操作，包括发送电子邮件、安排会议、更新文档等

下图为 Copilot Code 如何使用 Copilot Credits 的说明性视图。

Code 中的 Microsoft Copilot Studio 智能体与工作流（公开预览）

用户可以在 Copilot Code 中使用自然语言创建 Microsoft Copilot Studio 智能体与工作流。创作活动被视为 Copilot Code 用量，遵循其按量计费模式。

![图（PDF 第 10 页）](images/fig-p10.jpg)

当这些智能体或工作流执行时，由此产生的消耗量被视为 Microsoft Copilot Studio 用量。

Copilot Code 任务与任务类型

Copilot Credit 消耗量因所执行任务的类型与复杂度而异。本节提供面向信息工作者的代表性任务的预计消耗量。实际 Copilot Credit 消耗量可能有所不同。

这些数字为粗略的规划估算值。实际 credit 消耗量会因工作流与使用模式而异。

在 Copilot Code 中托管、运行与管理应用

Copilot Code 中构建的云托管应用部署到 Copilot Managed Runtime 宿主。有关许可、场景与预计成本，请参阅 Microsoft Copilot Managed Runtime。

管理 Copilot Code 的用量与支出

为帮助组织将该模式转化为实际规划，估算 Code 用量的最简单方法是：先确定用户数量，再模拟轻度、中度与重度画像下的使用强度，最后套用每次提示的预计 Copilot Credit 消耗量。这种方法提供了一种根据预期行为预测用量的方法。

估算 Code 的 Copilot Credits：

1. 确定 Code 用户数量（按角色分组，如企业知识工作者、管理层与高级领导、面向客户的知识工作者与技术工作者）
2. 估算每个角色的提示数量（涵盖轻度、中度与重度提示）
3. 套用每次提示的平均价格（涵盖轻度、中度与重度提示）

结果：Code 的预计月度 Copilot Credit 支出

![图（PDF 第 11 页）](images/fig-p11.jpg)

Copilot Code 前置条件

- Microsoft Copilot USL
- 已启用 Copilot Credits 按量计费

了解有关 Copilot Code 的更多信息。

## Autopilot（Frontier 计划）

Autopilot 是一位个人化、主动、持久的智能体，可为您分担工作。它不会等待提示，而是始终与您的优先事项保持连接，监控重要事项，帮助工作持续推进。它可以处理诸如建立与管理完整的供应商评审流程等事务：制定日程与倒排计划，然后自主处理准备工作、会议与跟进，直至联系利益相关者获取最新进展。组织可以控制 Autopilot 能够访问的内容、保护其使用的数据并应对威胁。IT 还可以通过 Agent 365 在一个位置查看 Autopilot 的使用情况、管理其工具并衡量其业务价值。

Autopilot 如何使用 Copilot Credits

用户依靠 Autopilot 完成跨应用的长时间、多步骤自主工作。Copilot Credit 用量取决于以下驱动因素：

1. 工作的复杂度：需要更多规划、推理与跨应用协调的多步骤目标，比简单的单步骤任务消耗更多 credits。
2. 运行频率：经常性或持续性工作（如持续的收件箱管理或定期的承诺跟进）每次在 Autopilot 检查或采取行动时都会消耗 Copilot Credits。
3. 访问的信息量：Autopilot 为理解工作而参考的电子邮件、文件、会议与聊天越多，消耗的 Copilot Credits 就越多。
4. 采取的操作：Autopilot 完成的每项操作（如发送电子邮件、安排会议或更新文档）都会增加 Copilot Credit 用量。

Copilot Credit 用量包括：

- 智能体账号、邮箱地址以及对 Microsoft 365 资源（如 Exchange 与 OneDrive 工作区）的持续访问，每月每个智能体固定收费 100 Copilot Credits
- 所有智能体活动均按量计费，包括：
    - 智能体独立 Microsoft 365 资源的使用，如收发电子邮件与长期存储工作成果
    - 适用于智能体持续使用其 Exchange 与 OneDrive 工作区的保护措施
    - 任何模型、上下文、运行时或工具用量
        - 模型——为每项任务选择的 AI 模型，具体取决于任务对质量、速度与成本的要求
        - 上下文——对工作背后的人员、角色与协作模式的理解，源自电子邮件、文件、会议与过往交互
        - 运行时——运行智能体并使其持续跨任务工作的托管云编排，包括长时间运行的工作
        - 工具——系统为完成工作而采取的操作，包括更新文档、访问网站等

Autopilot 用量

月度规划估算值基于早期经常性用例（每个 Autopilot 每月 credits，按 20 个工作日计算）。这些估算值是根据早期用例计算得出的，包括持续的收件箱管理、跨 Outlook 与 Teams 的定期承诺跟进，以及 Teams 中指派的工作。随着新功能的推出，我们将继续更新 Copilot Credit 范围。

Autopilot 用量画像

Autopilot 使用的 Copilot Credits 取决于其使用方式，而非使用者。四项因素决定用量：处理的场景数量、运行频率、每次运行的复杂度以及参考的信息量。

每个 Autopilot 每月预计 Copilot Credits，按 20 个工作日计算。场景包括收件箱管理、承诺跟进与 Teams 中指派的工作。仅为规划估算值；实际用量会有所不同。

管理 Autopilot 的用量与支出

为帮助组织将该模式转化为实际规划，我们建议：确定 Autopilot 用户规模，估算用量画像的组合，利用这些变量计算月度 credit 用量，并使用适用的 credit 定价估算支出。

Autopilot 前置条件

- 加入 Microsoft Frontier 计划
- Microsoft Copilot USL
- 已启用 Copilot Credits 按量计费
- 管理员必须在 Microsoft 365 管理中心启用 Autopilot 并激活 Autopilot
- 管理员必须具备以下控制：
    - 身份平台：Microsoft Entra Agent ID（自动预配）

![图（PDF 第 13 页）](images/fig-p13.jpg)

    - 隔离运行时环境：Microsoft Execution Containers (MXC)
    - 不可变审计日志与成本管理：Microsoft 365 审计日志与 Agent 365 成本管理

除上述必需控制外，还高度推荐以下控制：

- 访问与授权治理：Microsoft Entra ID Governance（最小权限访问）、Microsoft Entra Global Secure Access（工具、MCP 与数据检查）与 Microsoft Entra Conditional Access。
- 数据安全与内部风险：Microsoft Purview Data Loss Prevention 与 Microsoft Purview Insider Risk Management。
- 威胁防护：Microsoft Defender XDR 与 Dynamic Agent Risk。

如需最安全的配置，还推荐以下控制：

- 智能体安全：Microsoft Perception（有限预览）、Microsoft Entra Conditional Access 动态控制（有限预览）、Microsoft Entra ID Governance 动态权限（有限预览）

Microsoft 安全功能的许可

- 必需的 Microsoft 安全功能：Intune P1/ME3、任意 Microsoft 365 商业许可证
- 高度推荐的 Microsoft 安全功能：Entra Suite、Purview Suite/ME5、Defender Suite/ME5、Agent 365 付费许可证

## Copilot Chat

（Frontier 计划）

Copilot Chat 提供安全的工作 AI 聊天，使用户能够提问、探索想法、采取行动并创建与优化内容。Chat 提供对来自领先 AI 提供商的多个模型的访问。用户可以选择模型，或选择 Auto 让 Copilot 为每次请求选择合适的模型。每个模型都经过评估、验证，并以企业级保护进行部署。

Copilot Chat 按量计费模型如何消耗 Copilot Credits

日常 AI（包括 Auto 与模型选择）包含在用户订阅许可证（user subscription license，USL）中，但须遵守适用限制。高级 AI（如特定的前沿模型，或在达到限额后继续使用某一模型）需要按量计费并消耗 Copilot Credits。某次聊天的 Copilot Credit 用量因四类成本构成的组合而异：

- 模型——为每项任务选择的 AI 模型，具体取决于任务对质量、速度与成本的要求
- 上下文——对工作背后的人员、角色与协作模式的理解，源自电子邮件、文件、会议与过往交互
- 运行时——运行智能体并使其持续跨任务工作的托管云编排，包括长时间运行的工作
- 工具——系统为完成工作而采取的操作，如发送电子邮件、安排会议与更新文档

Copilot Chat 按量计费模型场景

在 Chat 中使用按量计费模型会在以下两种场景中消耗 Copilot Credits：

1. 达到限额后继续使用某一模型：Chat 中的某些模型作为用户订阅许可证（USL）的一部分提供，附带限额。如果用户达到限额，可以选择通过按量计费继续使用该模型，这会消耗 Copilot Credits。
2. 使用前沿模型：GPT Astra 与 Claude Fable 等某些前沿模型需要按量计费。任何使用都会消耗 Copilot Credits。

管理 Copilot Chat 的用量与支出

Copilot Chat 中的模型使用采用集中式 Copilot Credits 成本管理体验。管理员可以监控 credit 用量与可用额度、查看报告与支出趋势、设置支出限额与策略、在接近阈值时收到提醒，并通过 Microsoft 365 管理中心管理购买与分配。最终用户可以通过输入 "/cost" 查看某次聊天消耗了多少 credits，并可以查看距离月度限额重置还剩多少 credits。

Copilot Chat 按量计费前置条件

- Microsoft 365 Copilot 用户订阅许可证（USL）
- 已启用 Copilot Credits 按量计费
- 支出策略中已启用「Models with usage-based billing in Chat and Office」服务

了解有关 Copilot Chat 按量计费的更多信息。

## Microsoft Copilot 中的视频制作

（Frontier 计划）

Copilot 中的视频制作可将想法、文档与工作内容转化为人们可以观看与聆听（而不只是阅读）的旁白视频，通过对话创建与优化。从一个提示、OneDrive 中的 Word、PowerPoint 或 PDF 文件，或与您工作相关的上下文开始，然后描述视频的受众以及他们应从中获得什么。Copilot 会创建包含脚本、视觉效果、自然画外音与音乐的完整视频，您可以通过对话预览并塑造它，从故事与视觉效果，到画外音、节奏与语言。

它面向需要将现有工作内容转化为视频，但没有时间、工具或专业视频制作技能的信息工作者。示例场景包括：团队负责人解释新流程、HR 团队迎接新员工，或销售赋能负责人为销售人员准备客户会议。视频在网页版 Clipchamp Video Hub 中创建，并导出为 MP4 文件。

Microsoft Copilot 中的视频制作如何使用 Copilot Credits

用户使用 Microsoft Copilot 中的视频制作创建与优化视频时会消耗 Copilot Credits。生成的每个视频都会消耗 Copilot Credits，每次优化轮次（如更改故事、视觉效果、画外音、节奏或语言）会消耗额外的 credits。某个视频的 Copilot Credit 用量因以下因素而异：

- 视频长度：较长的视频比短片需要更多的脚本、旁白与视觉效果。
- 来源与工作上下文：参考会议、文件、电子邮件与其他工作内容的视频，比根据简单提示创建的视频需要更多的检索与推理。
- 复杂度：跨多个来源的深度推理与生成的图像，比直接旁白与基本编辑消耗更多。
- 优化次数：初稿之后的每次优化轮次都会消耗额外的 credits，因此修订次数会影响某个视频的总量。

Copilot 视频制作任务

Copilot Credit 消耗量因所创建视频的类型与复杂度而异。以下分级为代表性任务每次生成视频的粗略规划估算值。每次优化轮次会消耗额外的 credits，实际消耗量会因视频长度、来源、优化次数与使用模式而异。

视频制作：每个视频的预计 credits

每次生成视频的规划分级：每次优化轮次会消耗额外的 credits。

实际 credit 消耗量会因视频长度、来源、优化次数与使用模式而异。

管理视频制作的用量与支出

要估算 Microsoft Copilot 中视频制作的 Copilot Credit 需求：

1. 确定将创建视频的用户数量，按角色分组（例如团队负责人、赋能与 HR 团队以及销售人员）。
2. 估算每个角色每月将创建多少轻度、中度与重度视频。
3. 套用上述规划分级中每个视频的预计 credits，并为优化预留缓冲，因为每次优化轮次都会消耗额外的 credits。

![图（PDF 第 16 页）](images/fig-p16.jpg)

Microsoft Copilot 中的视频制作通过 Microsoft 365 管理中心中「Copilot > 成本管理」下的按量计费进行管理。在那里，管理员可以控制谁可以创建视频、他们可以使用多少 Copilot Credits、月度限额通知，以及按支出策略、用户、组与服务划分的消耗量。

Copilot 中的视频制作前置条件

- 每位创建视频的用户均持有 Microsoft Copilot 许可证。
- 可访问 Frontier 计划，Copilot 中的视频制作在该计划中以预览形式提供。
- 已启用 Copilot Credits 按量计费，且在包含该用户的支出策略中已启用 Copilot 中的视频制作。

## Copilot in SharePoint and OneDrive

Copilot in SharePoint and OneDrive 为团队带来智能体功能，使他们能够提问并运行工作流。在 SharePoint 与 OneDrive 中，团队可以使用自然语言创建与管理 Office 文件、规则与技能。SharePoint 用户还可以大规模创建与编辑站点页面、交互式报告与库。

Copilot in SharePoint and OneDrive 如何使用 Copilot Credits

日常个人生产力体验包含在 Microsoft Copilot USL 中。需要更大规模、自动化或实时处理的高级功能与任务采用按量计费并消耗 Copilot Credits。

Copilot Credit 消耗量因所执行任务的类型与复杂度而异。以下是包含在 Microsoft Copilot 许可证中或可通过 Copilot Credits 按量计费获得的代表性任务类型的示例。

日常生产力包含在 Microsoft Copilot 许可证中：

- 提问、查找内容与了解最新进展
- 创建 HTML、Word、Excel 或 PowerPoint 文件
- 创建简单的规则、审批与确定性工作流
- 重命名与共享单个文件
- 创建与管理技能
- 使用 Autofill 元数据处理
- 创建与编辑页面、库或列表（仅 SharePoint）

高级功能与规模化操作可通过 Copilot Credits 按量计费获得：

- 跨大型或无界内容集开展工作，包括大规模综合与文档审阅
- 创建与编辑文件
- 构建多步骤、复杂的 AI 工作流，如在定时 AI 自动化中调用技能
- 使用实时 Advanced Autofill（近实时处理）及其他持续的 AI 驱动元数据处理
- 直接在文档库与页面中生成新图像并编辑现有页面
- 获取跨站点、页面、新闻与文档的站点与内容表现分析（仅 SharePoint）
- 创建整个站点与解决方案（仅 SharePoint）
- 大规模创建与编辑页面、库与列表（仅 SharePoint）

Copilot in SharePoint 任务

Copilot Credit 消耗量因所执行的 Copilot in SharePoint 任务的类型与复杂度而异。此处提供轻度、中度与重度任务的代表性示例。

*可通过 Microsoft Copilot 许可证获得

**可通过 Microsoft Copilot 许可证获得并需要 Copilot Credits

管理 Copilot in SharePoint and OneDrive 的用量与支出

Copilot in SharePoint 使用集中式 Copilot Credits 成本管理体验。管理员可以监控 credit 用量与可用额度、查看报告与支出趋势、设置支出限额与策略、在接近阈值时收到提醒，并通过 Microsoft 365 管理中心管理购买与分配。最终用户可以通过提示 /cost 查看某项任务消耗了多少 credits（译注：原文为 "for a tasks"，疑为 "for a task" 之误），并可以查看距离月度限额重置还剩多少 credits。

Copilot in SharePoint and OneDrive 前置条件

- Microsoft Copilot USL
- 包含 SharePoint 或 OneDrive 的 Microsoft 365 订阅
- 已启用 Copilot Credits 按量计费
- 在 Microsoft 365 管理中心，管理员必须创建支出策略，并通过在 Microsoft Copilot 中启用 SharePoint 高级工作（Advanced work for SharePoint）或 OneDrive 高级工作（Advanced work for OneDrive），为适用用户配置访问权限。

![图（PDF 第 18 页）](images/fig-p18.jpg)

- 对于站点范围的实时 Advanced Autofill，还必须为该 SharePoint 站点启用按量计费。随时间逐步填充元数据的 Autofill 仍包含在 Microsoft Copilot 许可用户的权益中（译注：原文为 "metadate"，疑为 "metadata" 之误）。

了解有关 Copilot in SharePoint 的更多信息。

## Teams Phone Agent

Teams Phone Agent 是一位 AI 驱动的接待员，为电话通信增添对话智能，帮助组织提升客户服务水平。Teams Phone Agent 会问候来电者、回答常见问题、预约会面，并将来电转接给合适的人员或部门，同时附带背景信息。通过与 Copilot Studio 的集成，企业可以将自定义对话语音智能体嵌入 Teams Phone Agent，以处理计费、订单状态、库存管理、客户支持等专业工作流。

Teams Phone Agent 如何使用 Copilot Credits

Credit 用量随模型用量、通话时长以及 Teams Phone Agent 在通话期间执行的任务复杂度而变化。

某次通话的 Copilot Credit 用量因以下三项因素的组合而异：

- 模型——AI 模型处理实时、低延迟的对话交互，包括聆听（接收音频）、推理与发声（传递音频）给最终用户，包括受支持语音与语言的实时翻译与转录。为每项任务选择的 AI 模型因任务对质量、速度与成本的要求而异。
- 运行时——Copilot Credit 用量随智能体每次通话的参与时长而变化。通话时间越长，消耗的 Copilot Credit 就越多。
- 工具——智能体在推理与采取行动以满足用户意图时消耗 Copilot Credits，包括回答问题、查找用户/分机联系人、安排会面与转接电话。

Teams Phone Agent 任务

本节提供代表性通话类型的说明性消耗量计算。实际 Copilot Credit 消耗量可能有所不同。

![图（PDF 第 19 页）](images/fig-p19.jpg)

请注意，这些示例仅供说明，不一定典型或符合预期。

轻度通话类别

一家酒店集团使用 Teams Phone Agent 回答旅客的常见问题，如住宿政策、停车与设施，然后再将来电者转接给前台员工。一位客人致电前台，询问酒店的退房政策。Teams Phone Agent 接听电话，聆听问题，并说明标准退房时间为上午 10 点。客人随后结束通话。

这通电话可能让该酒店花费 5 至 15 Copilot Credits，原因如下：

- 任务的数量与复杂度：Teams Phone Agent 针对来电者的一个简单问题提供了一个答案。
- 通话时长：交互相对较短，持续不到一分钟。

中度通话类别

一家汽车服务中心使用 Teams Phone Agent 回答客户问题并预约保养服务。一位新客户致电该中心的服务热线，询问是否提供换油服务。Teams Phone Agent 确认提供该服务，然后在客户询问时提供该中心的位置与营业时间。客户接下来就一个可能需要更深入服务的车辆问题提出了一个专业问题。Teams Phone Agent 收集相关背景，将通话转接给服务技术人员，并提供总结对话内容的 AI 生成笔记。这让员工了解来电原因，并减少客户重复信息的需要。

这通电话可能让该汽车服务中心花费 15 至 40 Copilot Credits，原因如下：

- 任务的数量与复杂度：Teams Phone Agent 执行了三项中等复杂度的任务：两项问答任务与一项附带背景笔记的智能转接。
- 通话时长：交互时长中等，持续一到两分钟。

复杂通话类别

某市政部门的废物管理处使用 Teams Phone Agent 帮助来电者处理问题与服务请求。一位新居民在晚上致电，要求开通废物收集服务，并首先询问每周的上门收集时间表。Teams Phone Agent 询问该居民居住在哪个服务区域，并确认该区域的废物在每周三收集。居民接着询问可用的废物收集选项与费率。Teams Phone Agent 说明了可用的垃圾桶尺寸与相应的月费。随后，居民询问该市是否有居民可以自行送交废物的垃圾填埋场。Teams Phone Agent 确认有两个地点可用，并提供其地址与开放时间。最后，居民要求开设新账户并提供账单信息。由于账务部门在晚上已下班且无员工在岗，Teams Phone Agent 帮助居民与一位会计专员预约了次日的一个空闲时间，让居民能够在可预期的时间获得帮助。

这通电话可能让该市政部门花费 40 Copilot Credits 以上，原因如下：

- 任务的数量与复杂度：Teams Phone Agent 执行了大约六项或更多任务，包括多轮问答，随后是一项涉及预约的更复杂任务。
- 通话时长：对话持续时间较长，超过两分钟。

Teams Phone Agent 中的 Copilot Studio 自定义语音智能体（Copilot Studio 扩展性）（Frontier 计划）

当 Teams Phone Agent 将来电者转接至 Copilot Studio 自定义语音智能体时，Teams Phone Agent 的计费停止，开始对与自定义语音智能体的交互单独计费。当 Copilot Studio 自定义语音智能体将来电者转回 Teams Phone Agent 时，自定义语音智能体的计费停止，Teams Phone Agent 的计费恢复。Copilot Studio 自定义语音智能体的用量根据适用的 Copilot Studio 消耗模式单独计费。费用取决于构建自定义智能体时选择的功能与编排。了解有关 Copilot Studio 计费费率的更多信息。

## 管理用量与支出

为帮助组织将该模式转化为实际规划，推荐的方法是将来电分为轻度、中度与复杂三类，确定每类通话的通话量，再乘以预计费率。这种方法提供了一种根据预期行为预测成本的方法。

Teams Phone Agent 前置条件

- Microsoft Teams Phone
- Teams Phone Resource Account 许可证
- 在 Teams 管理中心配置 Teams Phone Agent
- 已启用 Copilot Credits 按量计费

了解有关 Teams Phone Agent 的更多信息。

## Intelligent Call Delegation

（公开预览）

Intelligent Call Delegation 代表用户接听来电，让他们能够专注工作而不错过重要电话。在 Teams 通话设置中启用后，它会筛查垃圾来电，并询问来电者的来意。

如果来电有时效性，它会尝试实时转接；否则，它会让来电者选择留言或通过 Microsoft Bookings 安排后续跟进。每次筛查来电后，Copilot 会提供关键主题、来电者背景与建议后续步骤的摘要，让用户无需阅读完整文字记录即可回复。

Intelligent Call Delegation 如何使用 Copilot Credits

客户可以使用 Intelligent Call Delegation 代表个人用户筛查与处理来电。Credit 用量随模型用量、通话时长以及通话期间执行的任务复杂度而变化。

某次通话的 Copilot Credit 用量因以下三项因素的组合而异：

- 模型——处理实时、低延迟对话的 AI 模型：聆听（接收音频）、推理与发声（传递音频）给来电者，包括受支持语音与语言的实时翻译与转录。用量随任务要求的质量、速度与成本而异。
- 运行时——用量随 AI 每次通话的参与时长而变化。通话时间越长，消耗的 Copilot Credits 就越多。
- 工具——用量随 AI 为满足来电者意图而进行的推理与操作而变化，包括回答问题、查找用户/分机联系人、安排会面与转接电话。

Intelligent Call Delegation 任务

这些数字为粗略的规划估算值。实际 credit 消耗量会因工作流与使用模式而异。

管理 Intelligent Call Delegation 的用量与支出

为帮助组织将该模式转化为实际规划，推荐的方法是将来电分为轻度、中度与复杂三类，确定每类通话的通话量，再乘以预计费率。这种方法提供了一种根据预期行为预测成本的方法。

了解有关 Intelligent Call Delegation 的更多信息。

## Consecutive Interpretation in Interpreter Agent

Teams Interpreter agent 中的 Consecutive Interpretation 会在每位发言者讲完后，将其话语大声翻译给会议中的每个人，让跨语言对话感觉更加自然。这种轮流进行的体验利用每句已完成发言的上下文，支持更清晰、更具互动性的讨论。该体验支持以下 10 种语言之间的双语对话：英语、法语、德语、意大利语、日语、韩语、葡萄牙语、西班牙语、简体中文与繁体中文。

请注意，Consecutive Interpretation 不同于 Interpreter agent 中的同声传译（simultaneous interpretation）。同声传译是 Interpreter 中的一种模式，可对发言者的话语进行实时语音到语音的翻译。同声传译适用于演示及其他以单向聆听为主的会议体验。

![图（PDF 第 22 页）](images/fig-p22.jpg)

Consecutive Interpretation 如何使用 Copilot Credits

在 Consecutive Interpretation 处于活动状态期间消耗 Copilot Credits，主要依据口译会议的时长。消耗量可能随对话的长度与节奏而变化，包括停顿与发言轮换。费用通过组织者的适用计费策略收取；与会者使用该功能不计费。

Consecutive Interpretation 任务

这些数字为粗略的规划估算值。实际 Credits 可能随会议时长与对话节奏而变化。

管理 Consecutive Interpretation 的用量与支出

要估算需求，请在表中选择最接近您典型口译会议的会议时长（标准会议（Standard Meeting）、较长对话（Longer Conversations）或长时间讨论（Extended Discussion）），再将其预计 Copilot Credits 乘以您预计在某一时期内举行的口译会议数量（译注：原文为 "you typical"，疑为 "your typical" 之误）。

然后，管理员可以在 Microsoft 365 管理中心使用支出策略，控制哪些用户与组可以访问符合条件的服务、选择每项策略涵盖的服务，并设置支出限额。了解有关 Copilot Credits 按量计费与成本管理的更多信息。

Consecutive Interpretation 前置条件：

请注意，Interpreter agent 中的 Consecutive Interpretation 仅在 Teams 会议中受支持。只有会议的组织者或共同组织者才能激活 Consecutive Interpretation。会议中的激活者必须具备以下条件：

- Microsoft Teams
- Microsoft Copilot USL
- 已启用 Copilot Credits 按量计费

## Sales Development Agent

（Frontier 计划）

Sales Development Agent 是一位自主 AI 队友，通过研究潜在客户、开展个性化外联、管理跟进并全天候甄别潜在客户，扩展销售团队的销售能力。它可与包括 Dynamics 365 Sales 与 Salesforce 在内的客户关系管理（customer relationship management，CRM）系统协同工作，帮助销售人员专注于建立关系与达成交易。

![图（PDF 第 23 页）](images/fig-p23.jpg)

Sales Development Agent 如何使用 Copilot Credits

Sales Development Agent 执行自主、多步骤的销售开发工作。Copilot Credit 消耗量因智能体执行的工作而异，包括潜在客户研究的广度、检索的业务上下文数量、外联操作的数量与复杂度，以及潜在客户互动工作流的长度。

所有费用均通过 Copilot Credits 按量计费：

- 智能体账号、邮箱地址以及对 Microsoft 365 资源（如 Exchange 与 OneDrive 工作区）的持续访问，每月每个智能体固定收费 100 Copilot Credits
- 所有智能体活动均按量计费，包括：
    - 智能体独立 Microsoft 365 资源的使用，如收发电子邮件与长期存储工作成果
    - 适用于智能体持续使用其 Exchange 与 OneDrive 工作区的保护措施
    - 任何模型、上下文、运行时用量或工具
        - 模型——为每项任务选择的 AI 模型，具体取决于任务对质量、速度与成本的要求
        - 上下文——对工作背后的人员、角色与协作模式的理解，源自电子邮件、文件、会议与过往交互
        - 运行时——运行智能体并使其持续跨任务工作的托管云编排，包括长时间运行的工作
        - 工具——系统为完成工作而采取的操作，包括发送电子邮件、安排会议、更新文档等

Sales Development Agent 任务

Sales Development Agent 任务场景

每种场景按每月 100 个潜在客户计算的说明性估算值。这些数字为粗略的规划估算值。实际定价会因工作流与使用模式而异。

![图（PDF 第 24 页）](images/fig-p24.jpg)

管理 Sales Development Agent 的用量与支出

为帮助组织将该模式转化为实际规划，估算 Sales Development Agent 用量的最简单方法是：先确定智能体实例的数量，再模拟预期的潜在客户互动量，最后套用每次交互的预计 Copilot Credit 消耗量。

估算 Sales Development Agent 的 Copilot Credits

1. 确定 Sales Development Agent 实例的数量。
2. 估算每个智能体的潜在客户互动量（轻度、中度与重度使用场景）。
3. 估算每次交互与活动的平均 Copilot Credit 消耗量。
4. 套用预期的使用模式，预测月度 Copilot Credit 消耗量。
5. 使用 Copilot Credit Estimator for agents，根据预期的使用模式与功能利用率，估算实施方案潜在的 Copilot Credit 消耗量与支出。（该估算器提供月度参考估算值，不保证实际成本。）

结果：Sales Development Agent 的预计月度 Copilot Credit 支出

组织可以使用同样的方法建立自己的估算，调整智能体数量、互动量与消耗假设，以反映其销售流程与潜在客户互动策略。

Sales Development Agent 前置条件：

- 公开预览须加入 Frontier 计划，加入该计划要求租户至少持有一个 Microsoft 365 Copilot 或 E7 许可证。
- 负责 Autopilot 的人员（即被指派该智能体的责任用户）须启用按量计费。
- 此外，还需要以下控制：
    - 身份平台：Microsoft Entra Agent ID（自动预配）
    - 隔离运行时环境：Microsoft Execution Containers (MXC)
    - 不可变审计日志与成本管理：Microsoft 365 审计日志与 Agent 365 成本管理
- 高度推荐以下控制：
    - 访问与授权治理：Microsoft Entra ID Governance（最小权限访问）、Microsoft Entra Global Secure Access（工具、MCP 与数据检查）与 Microsoft Entra Conditional Access
    - 数据安全与内部风险：Microsoft Purview Data Loss Prevention 与 Microsoft Purview Insider Risk Management
    - 威胁防护：Microsoft Defender XDR 与 Dynamic Agent Risk
- 如需最安全的配置，还推荐以下控制：
    - 智能体安全：Microsoft Perception（有限预览）、Microsoft Entra Conditional Access 动态控制（有限预览）、Microsoft Entra ID Governance 动态权限（有限预览）
- 本许可指南适用于公开预览。正式发布时可能适用其他要求与安全建议。

了解有关 Sales Development Agent 的更多信息。

## Service Agent

（Frontier 计划）

Service Agent 将客户服务功能带入 Microsoft 365 的工作流中。员工可以在 Teams、Outlook、Word、Excel 与互联业务应用中管理、协调并完成服务任务。

通过结合自主任务执行、Microsoft 365 集成与企业级治理，Service Agent 帮助组织将客户服务扩展到专职服务团队之外，并赋能员工交付更好的客户成果。

Service Agent 如何使用 Copilot Credits

Service Agent 使用 AI 检索、综合并推理客户服务数据，协助处理与服务相关的操作。Copilot Credit 消耗量预计随执行工作的数量与复杂度而变化。

所有费用均通过 Copilot Credits 按量计费：

- 智能体账号、邮箱地址以及对 Microsoft 365 资源（如 Exchange 与 OneDrive 工作区）的持续访问，每月每个智能体固定收费 100 Copilot Credits
- 所有智能体活动均按量计费，包括：
    - 智能体独立 Microsoft 365 资源的使用，如收发电子邮件与长期存储工作成果
    - 适用于智能体持续使用其 Exchange 与 OneDrive 工作区的保护措施
    - 任何模型、上下文、工具或运行时用量
        - 模型——根据任务所需的质量、速度与成本为每项任务选择的 AI 模型。
        - 上下文——源自电子邮件、文件、会议与过往交互的人员、角色与协作模式信息。
        - 运行时——跨任务运行智能体的托管云编排，包括长时间运行的工作。
        - 工具——为完成工作而采取的操作，如发送电子邮件、安排会议与更新文档。

Service Agent 任务

每种场景按每月 100 个潜在客户计算的说明性估算值（译注：原文此处为 "100 prospects/month"，疑为沿用销售开发智能体一节的表述）。这些数字为粗略的规划估算值。实际定价会因工作流与使用模式而异。

管理 Service Agent 的用量与支出

要估算 Service Agent 的用量与支出，先确定智能体实例的数量，模拟预期的客户服务量，再套用每次交互的预计 Copilot Credit 消耗量。

估算 Service Agent 的 Copilot Credits

1. 确定 Service Agent 实例的数量。
2. 使用轻度、中度与重度使用场景，估算每个智能体的客户互动量。
3. 估算客户互动与自动解决活动的平均 Copilot Credit 消耗量。
4. 套用这些用量假设，预测月度 Copilot Credit 消耗量。
5. 使用 Copilot Credit Estimator，根据预期的使用模式与功能利用率，模拟潜在的月度消耗量与支出。该估算值仅供参考，不保证实际成本。

结果：Service Agent 的预计月度 Copilot Credit 支出。请调整智能体数量、互动量与消耗假设，以反映组织的支持运营与预期服务需求。

Service Agent 前置条件：

- 公开预览须加入 Frontier 计划，加入该计划要求租户至少持有一个 Microsoft 365 Copilot 或 E7 许可证。

![图（PDF 第 27 页）](images/fig-p27.jpg)

- 负责 Autopilot 的人员（即被指派该智能体的责任用户）须启用按量计费。
- 此外，还需要以下控制：
    - 身份平台：Microsoft Entra Agent ID（自动预配）
    - 隔离运行时环境：Microsoft Execution Containers (MXC)
    - 不可变审计日志与成本管理：Microsoft 365 审计日志与 Agent 365 成本管理
- 高度推荐以下控制：
    - 访问与授权治理：Microsoft Entra ID Governance（最小权限访问）、Microsoft Entra Global Secure Access（工具、MCP 与数据检查）与 Microsoft Entra Conditional Access
    - 数据安全与内部风险：Microsoft Purview Data Loss Prevention 与 Microsoft Purview Insider Risk Management
    - 威胁防护：Microsoft Defender XDR 与 Dynamic Agent Risk
- 如需最安全的配置，还推荐以下控制：
    - 智能体安全：Microsoft Perception（有限预览）、Microsoft Entra Conditional Access 动态控制（有限预览）、Microsoft Entra ID Governance 动态权限（有限预览）

本许可指南适用于公开预览。正式发布时可能适用其他要求与安全建议。

了解有关 Service Agent 的更多信息。

## Work IQ APIs

Microsoft Work IQ APIs 使开发人员能够构建可基于 Microsoft 365 数据进行安全推理的智能体与 AI 驱动应用。Work IQ APIs 通过 A2A、MCXP 与 REST 协议提供，并支持对组织数据与操作进行权限感知访问。Work IQ APIs 是向开发人员开放 Work IQ 智能层的访问机制，使应用与智能体能够基于 Microsoft 365 数据进行推理，同时保留权限、合规与治理控制。

Work IQ 是一个工作场所智能层，可对整个组织的业务数据、内容与交互提供语义理解。它基于聊天、上下文、工具与工作区四个核心组件构建，持续将来自 Microsoft 365 与业务系统的信号转化为可供智能体使用的智能，用于依据、推理与权限感知。其结果是一个为智能体智能、速度与效率而构建的平台，可在企业规模上实现更高的利用率，并通过设计内置安全与治理，如今可通过 API 访问。通过将更多 AI 处理转移到 Work IQ 运行时，上下文检索与工具调用所需的 token 最多可减少 80%，从而降低智能体解决方案中的 Copilot Credit 消耗量。

注：Work IQ APIs 与 Dynamics 365、Power Platform 与 Dataverse 中的业务应用工具集成，为 Copilot 与智能体提供共享上下文，以理解业务数据、记录之间的关系以及指导后续步骤的业务规则。这种共享上下文使 Copilot 与智能体能够高效执行业务工作流。

有关场景与更多信息，请参阅业务应用工具（含模型上下文协议（Model Context Protocol，MCP））。

Work IQ APIs 如何使用 Copilot Credits

用量分两部分计费：查询式消耗（依据（grounding）、检索与推理）的可变费用，以及操作与工具的静态费用。

| 查询类型 | 范围 | Copilot Credits 消耗量 |
| Work IQ Chat or Context API | 可变 | 查询式消耗：依据、检索与推理。由模型、运行时、上下文与工具驱动。 |
| Work IQ Tools API | 静态 | 每次 API 调用 0.1 Copilot Credits，用于操作与工具。 |

Work IQ API 体验

由于成本随用量与强度而变化，通过代表性场景最容易理解 Copilot Credit 消耗量。以下范围仅供说明，会随查询的复杂度而变化：

| 场景 | Work IQ API 示例 | 预计 Copilot Credits |
| 轻度 | 「找出分配给我的、来自我经理的任务或行动项，并整理成清单。」 | 15–30 credits/任务 |
| 中度 | 「查看最新的客户访谈邮件，找出主要主题与路线图影响，并推荐三项优先产品行动，说明一致性、取舍与异议。」 | 30–60 credits/任务 |
| 重度 | 「你是一位业务伙伴兼注重公关的编辑。你的工作是根据我们最近的路线图高管评审，制作一级与二级摘要，并使用最近的会议、文档以及我们 CMO 最关注的内容。」 | 60–100 credits/任务 |

管理 Work IQ API 的用量与支出

Work IQ APIs 可在智能体与 AI 解决方案中代表任何 Microsoft 365 用户调用。这些智能体可在 Microsoft Copilot Studio、Azure Foundry 等多种智能体构建平台上构建。在这些智能体与 AI 解决方案场景中使用 Work IQ APIs 时，按 Copilot Credits 计费。Work IQ APIs 不包含在 Microsoft Copilot 许可证的权益中。

Microsoft Copilot 原生构建于 Work IQ 之上，无需使用 Work IQ APIs。在 Microsoft Copilot 体验（如聊天、Word、Excel、PowerPoint 等应用中的 AI 体验，或 Microsoft Copilot 原生包含的智能体，如 Researcher、Facilitator 与 Analyst）中访问 Work IQ 不产生额外费用。上述用量费用仅适用于通过 Work IQ APIs 访问 Work IQ 的情况。

注：Retrieval API 与 Chat API 等旧 API 的许可没有变化。持有 Microsoft Copilot 许可证的用户使用这些 API 不收费。该许可模式目前将继续沿用。

Work IQ API 前置条件

- 为租户启用 Work IQ
- 已启用 Copilot Credits 按量计费

了解有关 Work IQ APIs 的更多信息。

## Microsoft Copilot Studio

Microsoft Copilot Studio 是一个全面的对话式 AI 平台，让用户能够使用自然语言或图形界面创建、自定义与部署智能体、应用、工作流与智能体流。借助 Copilot Studio，用户可以轻松设计、测试与发布针对各行业、部门或角色的内部或外部场景特定需求量身定制的智能体。有关许可详情，请参阅 Microsoft Copilot Studio 许可指南。

Copilot Studio 如何使用 Copilot Credits

Copilot Studio 在不同的创建与运行时体验中使用 Copilot Credits，具体取决于制作者构建的内容以及这些解决方案的运行位置。

一个关键概念是脚手架（harness）。脚手架是使智能体能够规划、推理、保持上下文并与工具、系统或其他智能体交互以完成任务的软件脚手架。脚手架针对不同场景进行了优化，在某些情况下，所选脚手架会影响创作与运行时执行期间 Copilot Credits 的消耗方式。

Copilot Studio 使用三种主要的脚手架：

| Harness | 说明 |
| Microsoft Copilot harness | 智能体与工作流：构建可自动执行端到端业务流程的智能体 |
| Customer conversation harness | 面向客户的智能体：构建可通过语音与聊天回答问题、完成任务并提供支持的智能体 |
| Standard harness | 智能体与智能体流：构建基于预定义主题与流程的基于规则的对话智能体 |

除智能体、工作流与智能体流之外，Copilot Studio 还使制作者能够构建应用并将其发布到 Copilot Managed Runtime 宿主中。另外，Copilot Chat 智能体可以通过组织知识扩展 Microsoft Copilot。

智能体与工作流的 Copilot Studio 创作体验与运行时用量

Microsoft Copilot harness

Microsoft Copilot harness 创作：

使用 Microsoft Copilot harness 构建智能体与工作流时，在 LLM 驱动的创建体验（包括自然语言创作、评估与预览）期间消耗 Copilot Credits（译注：原文为 "LLM-power"，疑为 "LLM-powered" 之误）。手动的非 LLM 配置不需要 Copilot Credits。有关按量计费以及 Copilot Credits 计量方式的信息，请参阅按量计费概述。

使用 Microsoft Copilot harness 进行自然语言创建

这些数字为粗略的规划估算值。实际 credit 消耗量会因工作流与使用模式而异。

使用 Microsoft Copilot harness 时的 Copilot Studio 许可详情，请参阅 Microsoft Copilot Studio 许可指南。

Microsoft Copilot harness 运行时：

使用 Microsoft Copilot harness 构建的智能体与工作流可以自主执行复杂的多步骤任务。Copilot Credit 用量随执行工作的复杂度而增加。

运行时成本由四项因素驱动：

- 模型——为每项任务选择的 AI 模型，具体取决于任务对质量、速度与成本的要求
- 上下文——对工作背后的人员、角色与协作模式的理解，源自电子邮件、文件、会议与过往交互
- 运行时——运行智能体并使其持续跨任务工作的托管云编排，包括长时间运行的工作
- 工具——系统为完成工作而采取的操作，包括发送电子邮件、安排会议、更新文档等

![图（PDF 第 31 页）](images/fig-p31.jpg)

由于用量取决于这些因素，估算成本最有效的方法是参考代表性场景。以下示例仅供说明，实际 credit 用量会因任务复杂度而异。

Microsoft Copilot harness 运行时场景

这些数字为粗略的规划估算值。实际 credit 消耗量会因工作流与使用模式而异。

Customer conversation harness

Customer conversation harness 运行时：

构建可通过自然语音与聊天帮助客户获得答案并完成任务的智能体。Customer conversation harness 通过按量计费使用 Copilot Credits。消耗量取决于文本与语音的区别、时长、模型选择、对话量以及智能体执行的工作。

Customer conversation harness 运行时场景

这些数字为粗略的规划估算值。实际 credit 消耗量会因工作流与使用模式而异。

了解有关 Customer conversation harness 的更多信息。

![图（PDF 第 32 页）](images/fig-p32-1.jpg)

![图（PDF 第 32 页）](images/fig-p32-2.jpg)

Standard harness

使用 Standard harness 构建的智能体与智能体流在 Microsoft 渠道中的创作与运行时执行包含在 Microsoft Copilot USL 中（适用合理使用限制），包括 Copilot Chat 智能体。除此之外需要 Copilot Credits。有关 Copilot Credit 费率，请参阅 Copilot Studio 计费费率与管理。

Microsoft Copilot Studio 中的应用

a. 构建应用：

    制作者可以在 Copilot Studio 中构建应用并将其发布到 Copilot Managed Runtime 宿主中。Copilot Studio 中构建的应用通过 Copilot Credits 按量计费。Copilot Credit 消耗量因所用大语言模型（large language model，LLM）、应用复杂度以及创作期间的生成与迭代量而异。

    Microsoft Copilot Studio 中的应用场景与预计成本

    这些数字为粗略的规划估算值。

b. 托管、运行与管理应用：

    Microsoft Copilot Studio 中构建的应用部署到 Copilot Managed Runtime 宿主。有关许可、场景与预计成本，请参阅 Microsoft Copilot Managed Runtime。

了解有关在 Microsoft Copilot Studio 中构建应用的更多信息。

管理 Copilot Studio 的用量与支出

组织可以通过评估计划部署的智能体、应用与工作流类型、预期用户数量、预期流量水平以及各解决方案中使用的功能，来估算 Copilot Studio 的消耗量。Copilot Credit 消耗量因设计、编排、知识源、工具、工作流与用户交互模式而异。预测预期用量有助于组织规划预算，并使支出与预期成果保持一致。

估算 Microsoft Copilot harness 的 Copilot Credits

1. 确定预计部署的智能体、应用与工作流。
2. 估算用户量与交互频率。

![图（PDF 第 33 页）](images/fig-p33.jpg)

3. 评估解决方案的复杂度，包括编排、知识源、操作、工作流与 AI 工具。
4. 使用 Microsoft Copilot Credit Estimator，根据流量、编排、知识与工具使用情况，模拟潜在的 Copilot Credit 消耗量与支出。（该估算器为单个智能体提供月度 Copilot Credit 参考估算值，不保证最终成本。）

Copilot Studio 前置条件

- 可访问 Microsoft Copilot Studio（在主页上打开新体验开关，即可看到 App Preview 磁贴。）
- 已启用 Copilot Credits 按量计费

了解有关 Microsoft Copilot Studio 的更多信息。

## Microsoft Copilot Managed Runtime

Copilot Managed Runtime 使组织能够在具备企业治理、安全、监控与管理控制的 Microsoft 托管环境中部署、托管、运行与管理应用。应用可在 Copilot Cowork、Microsoft Copilot Studio、Copilot Code 或第三方开发工具中构建，并部署到 Copilot Managed Runtime 宿主。托管、运行时与管理均消耗 Copilot Credits。

使用以下解决方案构建的应用可通过 Copilot Managed Runtime 进行托管、运行与管理。

- Copilot Cowork
- Copilot Studio
- Copilot Code
- 第三方开发工具

Copilot Managed Runtime 如何使用 Copilot Credits

部署到 Copilot Managed Runtime 宿主的应用的托管、运行时与管理均通过 Copilot Credits 计费。用量按 API 调用计量，费率为每次 API 调用 0.1 Copilot Credits。通过智能体与 Work IQ APIs 产生的其他 AI 驱动用量，通过单独的按量计费消耗 Copilot Credits。

Copilot Managed Runtime 用量计量与费率

| 用量计量 | Copilot Credits 消耗率 |
| API 调用 | 每次 API 调用 0.1 Copilot Credits |

对于持有 Power Apps Premium USL 的用户，在 Copilot Managed Runtime 宿主中运行 Cowork 中构建的应用已包含在内，但须遵守现有的 Power Apps Premium 请求限制。超出这些请求限制的用量按上述费率通过 Copilot Credits 计费。更多信息请参阅请求限制与分配以及 Microsoft Copilot Studio 许可指南。

Copilot Managed Runtime 场景与预计成本

1. 构建应用的实际 credit 用量因所用 LLM 模型、应用复杂度以及创作期间的生成与迭代量而异。
2. 估算值为说明性示例，基于每次 API 调用 0.1 Copilot Credits 的费率与 API 调用量计算，不反映 Power Apps Premium USL 中包含的请求限制。实际消耗量因应用用量而异。智能体与 Work IQ APIs 单独消耗 Copilot Credits。

使用 Copilot Credit Estimator 估算组织应用资产中的托管运行时用量。

这些数字为粗略的规划估算值。

Microsoft Copilot Managed Runtime 前置条件：

- 已启用 Copilot Credits 按量计费
- 在 Microsoft 365 管理中心制定一项支出策略，将 Copilot Credits 分配给 Copilot Managed Runtime

    注：这些前置条件不适用于 Power Apps Premium 客户，其在 Copilot Cowork、Copilot Studio 与 Copilot Code 中构建的应用的 Copilot Managed Runtime 用量在许可证包含的 Power Platform 请求限制之内。AI 驱动的运行时用量消耗 Copilot Credits。

了解有关 Copilot Managed Runtime 的更多信息。

Copilot Managed Runtime 与 Microsoft Fabric 集成（公开预览）

使用 Copilot Cowork 或兼容的第三方开发工具构建、并托管在 Copilot Managed Runtime 上的应用，可以使用 Microsoft Fabric 作为 SQL 数据库、数据 API（GraphQL）与存储的数据后端。Fabric 提供数据库后端，Copilot Managed Runtime 提供应用托管、安全与企业管理。通过该集成产生的 Fabric 用量通过 Copilot Credits 按量计费收取。

例如，一位制作者请 Copilot Cowork 构建一个团队费用跟踪应用，并选择 Fabric 作为数据后端。费用记录保存在 Fabric 存储中。当团队成员提交或查看一笔费用时，应用通过数据 API 发送请求，SQL 数据库保存或检索该记录，并根据所用计算量消耗 Copilot Credits。

Microsoft Fabric 集成如何使用 Copilot Credits

通过该集成产生的 Fabric 用量通过 Copilot Credits 计费，依据应用的 SQL 数据库与数据 API（GraphQL）消耗的 Fabric 计算量。

![图（PDF 第 35 页）](images/fig-p35.jpg)

Fabric 集成用量计量与基础费率

| 用量计量 | Copilot Credits 消耗基础费率 |
| Fabric 计算 | 每秒 0.005 Copilot Credits |

最终 Copilot Credit 消耗量以 Fabric 计算基础费率为准，并根据区域定价、按需倍数与适用的 Fabric 工作负载消耗率进行调整。无需购买 Fabric 容量。

Fabric 集成场景与预计基础成本

| | 轻度 | 中度 | 重度 |
| 应用使用级别 | 供少数人用于表单等简单任务的小型个人或团队应用，连接器使用较少 | 含多个连接器、部门日常使用量中等的部门级应用 | 用户众多、中间层与连接器流量繁重的企业级或业务部门级应用 |
| 预计数据库每日活跃小时数 | 约 0.5–1 小时/应用 | 约 3–4 小时/应用 | 约 8–10 小时/应用 |
| 预计基础 Copilot Credits | 约 250–550/月 | 约 1,650–2,150/月 | 约 4,700–5,600/月 |

这些是基于 Fabric 计算基础费率的粗略规划估算值，上述使用级别并不代表最终 Copilot Credit 消耗量。实际消耗量因适用的 Fabric 工作负载消耗率、区域定价、按需倍数、vCore 数量与数据库大小而异。

Copilot Managed Runtime 与 Fabric 集成的前置条件：

要允许为应用创建 Fabric 工作区与后端资源，需要满足以下条件：

- 以下 Fabric 许可证之一：
    - Power BI Premium Per-User (PPU)
    - Power BI Pro
    - Fabric Free
- 已启用 Copilot Credits 按量计费

了解有关 Copilot Managed Runtime 与 Fabric 集成的更多信息。

## Microsoft Contact Center Intelligence (CCI)

Microsoft Contact Center Intelligence (CCI) 是一种联络中心解决方案，使组织能够通过智能客户服务体验改造现有联络中心，而无需全面替换其当前的联络中心平台。CCI 同时支持 Microsoft 与第三方联络中心系统，并提供自助服务、智能体协助、质量管理与联络中心运营功能。

Contact Center Intelligence 如何使用 Copilot Credits

CCI 旨在支持语音、聊天、网页、Teams Phone 与联络中心场景，并具备构建面向客户的对话智能体、人工坐席协助、质量评估、分析与运营自动化的功能。

可计费的 CCI 工作负载示例包括联络中心智能体（Customer Assist Agent、Quality Assurance Agent 与 Service Operations Agent）、联络中心工作流与编排、实时指导与评估，以及客户对话与语音体验。

本节提供受支持的 Contact Center Intelligence 智能体中代表性任务类型的预计 Copilot Credit 用量。

Customer Assist Agent（语音与数字化交互）

Customer Assist Agent 将自主自助服务与对服务代表的实时协助相结合，支持客户交互。该智能体理解客户需求并解决问题，在实时交互期间协助代表，并主动联系客户。

这些数字为粗略的规划估算值。实际 credit 消耗量会因工作流与使用模式而异。

了解有关 Customer Assist Agent 的更多信息。

Quality Assurance Agent

Quality Assurance Agent 评估对话，提供质量评分与详细的评估见解，帮助主管采取知情行动以提升质量。

![图（PDF 第 37 页）](images/fig-p37.jpg)

这些数字为粗略的规划估算值。实际 credit 消耗量会因工作流与使用模式而异。

了解有关 Quality Assurance Agent 的更多信息。

Service Operations Agent

Service Operations Agent 是一种自助智能体，在保持全面运营控制的同时，支持联络中心环境的配置、治理与优化。该智能体预配 Contact Center 组件，使用自然语言配置设置，并实时编排对话。

这些数字为粗略的规划估算值。实际 credit 消耗量会因工作流与使用模式而异。

了解有关 Service Operations Agent 的更多信息。

管理 Contact Center Intelligence 的用量与支出

为帮助组织将该模式转化为实际规划，估算 Contact Center Intelligence 用量的最简单方法是：先确定用户数量，再模拟轻度、中度与重度场景下的使用强度，最后套用每次提示的预计 credit 消耗量。这种方法有助于根据预期用量预测 Copilot Credit 消耗量。

![图（PDF 第 38 页）](images/fig-p38-1.jpg)

![图（PDF 第 38 页）](images/fig-p38-2.jpg)

估算 Contact Center Intelligence 的用量与支出

1. 确定组织计划使用的 Contact Center 智能体。
2. 根据预期的使用模式与工作负载需求，估算每个智能体的预期用量。
3. 使用 Microsoft Copilot Credit Estimator 模拟 Copilot Credit 消耗量，以估算所选智能体的预期用量。（该估算器提供月度 Copilot Credit 用量的参考估算值，不保证最终成本。）
4. 审阅各 Contact Center 智能体的预计 Copilot Credit 需求，以规划适当的 Copilot Credit 容量。
5. 监控实际 Copilot Credit 消耗量，并根据需要调整容量或用量。

    注：Microsoft Copilot Studio 管理功能允许管理员查看已计费 credits，并为单个智能体配置月度消耗上限。

Contact Center Intelligence 前置条件

- 配置并连接所需的联络中心环境与客户互动渠道。
- 已启用 Copilot Credits 按量计费

## 业务应用

在业务应用中，Copilot Credits 为 Dynamics 365 与 Power Platform 中的 AI 与智能体功能提供支持，credit 消耗量因各许可证已包含的功能而异。

业务应用工具（含模型上下文协议（Model Context Protocol，MCP））

Dynamics 365、Power Platform 与 Dataverse 中的业务应用工具为 Microsoft Copilot 与智能体提供共享上下文，以理解业务数据、记录之间的关系以及指导后续步骤的业务规则。这种共享上下文使 Copilot 与智能体能够高效执行业务工作流。这些工具可通过 Work IQ APIs、MCP 服务器或其他受支持的集成方式开放。

同样的模式适用于各个业务职能。业务应用工具提供在销售、服务、财务、运营与供应链中采取行动所需的上下文。例如：

- 重新分配所有权：「为客户经理创建一个跟进任务，并将设备问题分配给区域服务经理。」
- 升级服务问题：「升级未解决的设备案例，将其优先级设为 Critical，并将其关联到续签合同与受影响的设备。」
- 更新合同记录：「将设备问题的解决情况记录为续签条件，并将约定的服务承诺添加到合同中。」

业务应用工具（含模型上下文协议（Model Context Protocol，MCP））如何使用 Copilot Credits

业务应用工具通过按量计费消耗 Copilot Credits。消耗量遵循 Work IQ APIs，并因交互类型而异，如下所示。

| 查询类型 | Copilot Credits 消耗量 | 含业务应用工具的示例场景 |
| Work IQ Chat or Context API | 可变：消耗量因用于依据、检索与推理的模型、运行时、上下文与工具而异。 | • 根据 Dataverse 中的业务上下文为响应提供依据 • 使用 Dynamics 365 Sales 或 Customer Service MCP 工具，通过 Review opportunity risks and recommend actions 等工具进行非确定性、基于 LLM 的交互 |
| Work IQ Tools API | 静态：每次 API 调用 0.1 Copilot Credits，适用于确定性操作与工具。 | • 使用确定性 API 更新 Dataverse 表中的记录 • 使用 Dynamics 365 Sales 工具执行确定性业务操作，如 List cases（译注：原文此处与下一项均为 "User"，疑为 "Use" 之误） • 使用 Power Apps 工具创建新记录 |

使用底层业务数据与服务的使用权需要相应的 Dynamics 365 或 Power Platform 许可证。

业务应用工具在所有集成方式中均遵循上述按量计费，无论是通过 Work IQ APIs、MCP 服务器还是其他受支持的集成方式。

了解有关业务应用工具的更多信息。

Dynamics 365 智能体

预置与自定义 Dynamics 365 智能体均消耗 Copilot Credits。这些 credits 在租户级别汇集，因此应分配到各环境，以管理各工作负载的用量。有关定价与许可详情，请参阅 Dynamics 365 许可指南。

Power Apps

Power Apps Premium

以下 Power Apps Premium 场景可能消耗 Copilot Credits。

Copilot Managed Runtime

Power Apps Premium 用户订阅许可证（USL）包含 Copilot Managed Runtime 的访问权限，但须遵守现有的 Power Apps Premium 请求限制。超出这些请求限制的运行时用量通过 Copilot Credit 按量计费收取。Copilot Managed Runtime 宿主中的托管与管理，以及智能体与 Work IQ APIs 等 AI 驱动的运行时，均消耗 Copilot Credits。详情请参阅请求限制与分配以及 Microsoft Copilot Studio 许可指南。

Microsoft Copilot 支持的应用中的 AI

对于 Power Platform 工作负载、Power Apps 与 Power Automate，仅在调用 AI 或智能体功能时才适用 Copilot Credits，例如：

- 与嵌入应用或工作流中的 Copilot Studio 智能体交互。
- 使用 AI 工具、提示词或生成式 AI 功能（摘要、数据探索或文档处理）。
- 当用量超出包含的权益或由 Copilot Credits 支持时，运行 AI 工具或 Copilot 辅助功能。

有关定价与许可详情，请参阅 Power Platform 许可指南。

我们对 Microsoft Copilot 订阅许可证的承诺

Microsoft Copilot 订阅将继续提供全面、企业就绪的体验，旨在支持日常生产力与广泛的组织采用。

按用户订阅目前包括以下功能：

- Microsoft 365 中的 Copilot Chat，这是通过自然语言提问、创建、分析与完成任务的主要界面。
- Word、Excel、PowerPoint、OneNote、Outlook 与 Teams 等 Microsoft 365 应用中的 Copilot 体验。
- Microsoft 构建的智能体与体验，如 Researcher、Analyst 与 Facilitator。
- 跨电子邮件、日历、文件、人员与组织上下文的 Work IQ 依据。
- 访问为 Copilot 体验提供支持的多种模型，并根据每项任务进行匹配。

Microsoft 将继续致力于 Microsoft Copilot 体验的持续创新，并持续投资于面向每位用户的产品。

## 如何购买 Copilot Credits

Microsoft 提供多种 Copilot Credits 购买渠道，以满足不同的业务需求。客户可以与 Microsoft 合作伙伴合作获得端到端解决方案，或与 Microsoft 销售团队合作获取定价指导。

1. Microsoft 合作伙伴

    客户可通过 Microsoft 云解决方案提供商（Cloud Solution Provider，CSP）计划向合作伙伴购买 Copilot Credits，合作伙伴负责管理 Microsoft 云服务的预配、计费，并为客户提供直接支持，以管理其完整生命周期。

    联系合作伙伴。

2. Microsoft Sales Online

    对于希望了解有关 Copilot Credits 的更多信息、探索用例或获取定价指导的客户，Microsoft Sales Online 可提供直接帮助。

    联系 Microsoft Sales Online。

3. Microsoft Online

    客户可通过 Microsoft Online 直接购买 Copilot Credits，可选择以下许可选项。

    - AI Flex Plan
    - 按量付费计量
    - Copilot Credit Pre-Purchase Plan

了解有关如何向 Microsoft 购买的更多信息。

附录 A：Microsoft Frontier 与公开预览计划中提供的优惠

Microsoft Frontier 计划

Frontier 让组织在正式发布（general availability，GA）之前提前使用新兴的 Microsoft 365 功能。了解有关 Microsoft Frontier 计划的更多信息。

Microsoft 保留在 GA 之前随时自行更改定价、业务模式或服务（包括但不限于品牌、功能、特性与可用性）的权利，恕不另行通知。

Microsoft 公开预览计划

公开预览允许符合条件的客户在正式发布（GA）之前评估和使用特定的 Microsoft 预发布功能与服务。公开预览中的优惠须遵守 Microsoft 产品条款相关章节、《Supplemental Terms of Use for Microsoft Power Platform and Dynamics 365 Preview for Online Services》以及《Microsoft Products and Services Data Protection Addendum》中详述的适用于预览的条款。

Microsoft 保留在 GA 之前随时自行更改定价、业务模式或服务（包括但不限于品牌、功能、特性与可用性）的权利，恕不另行通知。

## 附录 B：变更日志

| 页码 | 主题 | 变更 | 内容 | 日期 |
| 22 | Microsoft 365 | 新增 | Sales Development Agent | 2026 年 12 月 |
| 25 | Microsoft 365 | 新增 | Service Agent | 2026 年 12 月 |
| 3 | 购买选项 | 新增 | AI Flex Plan | 2026 年 11 月 |
| 7 | Copilot Cowork | 更新 | Copilot Cowork 中的应用构建正式发布（GA） | 2026 年 11 月 |
| 10 | Copilot Code | 新增 | 构建 Copilot Studio 智能体与工作流 | 2026 年 11 月 |
| 12 | Microsoft Copilot | 新增 | Autopilot | 2026 年 11 月 |
| 14 | Microsoft Copilot | 新增 | Copilot Chat 模型的按量计费 | 2026 年 11 月 |
| 15 | Microsoft Copilot | 新增 | Microsoft Copilot 中的视频制作 | 2026 年 11 月 |
| 17 | Microsoft Copilot | 更新 | Copilot in SharePoint and OneDrive | 2026 年 11 月 |
| 21 | Teams Phone Agent | 新增 | Intelligent Call Delegation | 2026 年 11 月 |
| 23 | Interpreter Agent | 新增 | Interpreter Agent 中的 Consecutive Interpretation | 2026 年 11 月 |
| 26 | Microsoft Copilot Studio | 更新 | GitHub Copilot harness 更名为 Microsoft Copilot harness | 2026 年 11 月 |
| 29 | Microsoft Copilot Studio | 更新 | Copilot Studio 中的应用构建正式发布（GA） | 2026 年 11 月 |
| 34 | Copilot Managed Runtime | 新增 | Copilot Managed Runtime 与 Microsoft Fabric 集成 | 2026 年 11 月 |
| 30 | Microsoft Copilot | 更新 | Microsoft Copilot Managed Runtime 正式发布（GA） | 2026 年 11 月 |
| 35 | 业务应用工具 | 更新 | 业务应用工具（含 MCP）正式发布（GA） | 2026 年 11 月 |
| 32 | Microsoft Copilot Studio | 新增 | Microsoft Contact Center Intelligence (CCI) 正式发布（GA） | 2026 年 11 月 |
| 15 | Microsoft Copilot Studio | 新增 | Customer conversation harness | 2026 年 10 月 |
| 25 | 业务应用 | 新增 | 业务应用工具（含模型上下文协议（Model Context Protocol，MCP）） | 2026 年 10 月 |
| 9 | Microsoft Copilot | 新增 | Copilot in SharePoint | 2026 年 10 月 |
| 10 | Microsoft Copilot | 新增 | Copilot Code | 2026 年 10 月 |
| 17 | Microsoft Copilot Studio | 新增 | Teams Phone Agent | 2026 年 10 月 |
| 8， | Copilot Managed Runtime | 新增 | Copilot Managed Runtime：在 Copilot Studio 与 Copilot Cowork 中构建、并在 Copilot Managed Runtime 宿主中托管、管理和部署的应用 | 2026 年 9 月 |
| 8 | 应用 | 新增 | 在 Copilot Cowork 与 Microsoft Copilot Studio 中构建应用 | 2026 年 9 月 |
| 多处 | Microsoft 365 Copilot | 更新 | Microsoft 365 Copilot 更名为 Microsoft Copilot | 2026 年 8 月 |
| 10 | Microsoft Copilot Studio | 新增 | Copilot Studio harness：Copilot Chat、Standard、GitHub Copilot | 2026 年 8 月 |

© 2025 Microsoft Corporation. All rights reserved.

本文档仅供参考。Microsoft 对本文档不作任何明示或默示保证。提供这些信息是为了指导您对所许可产品的授权使用；它不是您的协议。您对根据许可协议获得许可的产品的使用受该协议的条款与条件约束。如本信息与您的协议之间存在任何冲突，以您的协议的条款与条件为准。通过 Microsoft 经销商获得的许可证的价格由经销商决定。
