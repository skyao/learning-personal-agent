---
title: "Microsoft 365 Copilot Autopilot 向 Frontier 推出：常驻智能体与 Entra 身份、按量计费"
linkTitle: "向 Frontier 推出"
date: 2026-11-17
originalTitle: "Microsoft 365 Copilot Autopilot Rolls Out to Frontier: Always-On AI Agent with Entra ID and Metered Billing"
sourceUrl: "http://windowsforum.com/news/microsoft-365-copilot-autopilot-rolls-out-to-frontier-always-on-ai-agent-with-entra-id-and-metered-billing.452839/"
altUrls: []
author: "未署名"
publisher: "Windows Forum"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-11-28
tags: [发布, 安全, 开放与价格]
products: [microsoft-autopilot]
updatedAt: "2026-11-20"
dateNote: "页面无署名；初版 2026-11-17，11 月 19 日与 11 月 20 日两次更新，updatedAt 取最后一次更新"
---

{{< source-info >}}

**收录说明**：Windows Forum 的独立综述与治理分析，浏览器抓取（原站对直接下载返回 403；头图地址已取得但同样返回 403 未能下载，保留原图 URL）；文内明确标注推测边界，批评 TestingCatalog 的乐观评价为时过早；11 月 19 日与 20 日的两次更新分别补入 Inside Track 内部推广与 Microsoft Mechanics 演示的内容。

**内容摘要**：文章对照官方博客、Book of News 与 Learn 文档梳理 Autopilot 的 Frontier 推出：常驻云端个人智能体，有自己的 Entra Agent ID 与具名经理，IT 可限定其访问或随时停用。接入条件为 Frontier、Microsoft Copilot、Agent 365 订阅、按量计费策略与管理员启用；首次运行读取过去 30 天的邮件、会议、聊天与文件，不发送或更改任何内容。计费走 Copilot Credits，作者指出微软当时未公布每 credit 单价与 GA 日期，预览功能可能受限或永不上线。治理一节给出试点前检查清单，并指出公开材料未列具体审计事件、策略模板与默认审批阈值。11 月 19 日更新补入微软内部推广细节（智能体初始权限为零、不继承发起人权限）；11 月 20 日更新补入 Mechanics 演示的浏览器填表与管理端控制。

**保留理由**：独立综述中明确区分已确认事实与推测，并给出试点前检查清单；两次更新把 Inside Track 与 Mechanics 演示的新信息并入同一篇，可作时间线对照。

---


微软开始给 Copilot 配一位在你合上笔记本电脑后仍继续工作的代表。它叫 **Autopilot**，于 2026 年在旧金山举行的 Ignite 大会上发布。据 TestingCatalog 称，它是面向 Microsoft 365 的个人 AI 队友（teammate），代表个人用户跨 Teams 和 Outlook 工作。微软自己的 Copilot 博客称，Autopilot 从今天开始向 Frontier 客户推出。Ignite 的《Book of News》称它是微软首款面向个人生产力的企业级长效智能体（agent）。

首先是命名问题。这与 **Windows Autopilot** 毫无关系，后者是管理员多年来用来设置新电脑的设备预配服务。新产品除了名字相同，别无共同之处。它是一款 Copilot 智能体，在你的 Microsoft 365 工作中承担目标。它不会把笔记本电脑注册到 Intune。反正还是会有几张求助工单搞混这两者。

![月光下泛着蓝光的工作空间里，一位友好的 AI 助手漂浮在笔记本电脑上方的数字任务卡片之间。](https://windowsforum.com/attachments/windowsforum-microsoft-365-copilot-autopilot-rolls-out-to-frontier-always-on-ai-agent-with-en-webp.191356/)

## Autopilot 到底是什么

微软的产品页面把 Autopilot 描述为一款常驻的云端个人智能体。你给它起个名字、定一个目标，它随后在后台跨越你的邮件、会议、聊天和文件工作，标记需要注意的事项、准备下一步，并在你设定的限度内跟进执行。你在 Copilot 应用中配置它，然后在那里、Teams 和 Outlook 中与它协作。微软称，它会随着时间推移了解你的优先级、偏好和工作方式。

TestingCatalog 补充了一些细节。用户给 Autopilot 起名字、定角色和目标，据称每个实例都有自己的身份、持久记忆、工作空间和远程计算机。它在云端运行，因此你的机器关机后它仍继续工作。该媒体还称，Autopilot 基于 Microsoft IQ 构建，后者把它扎根于 Outlook、会议、文件、聊天和用户身边的人，无需手动设置任何连接。在主题演讲中，Satya Nadella 把底层的背景层描述为 Work IQ，涵盖组织的人员、关系、文档、邮件、会议、聊天和项目。

微软已经确认了身份这一点，这对 IT 来说最重要。它的 Copilot 博客指出，每个 Autopilot 都有自己的 Microsoft Entra Agent ID 和一位具名经理。IT 可以限定其访问权限，也可以随时停用它。《Book of News》补充说，面向 Microsoft 云端智能体的 Agent ID（预览版）将把 Agent ID 扩展到 Microsoft Autopilot 智能体，以便管理员能够保护它们的身份和资源访问权限。也就是说，智能体不是以你的身份在你的账号下行动，而是一个独立的、可审计的身份，并有一位负责的人类。

“远程计算机”这一说法则不那么明确。微软的 Autopilot 页面没有描述它是如何工作的。另外，《Book of News》称，Windows 365 for Agents 将在 Frontier（预览版）中支持持久的云电脑（Cloud PC），帮助 IT 管理员部署、管理和保护常驻的个人智能体。这很可能就是实现机制，但微软在本文审阅的材料中没有明确把两者联系起来，因此应视为可能而非已确认。

**本节小结：**Autopilot 是一款持久的云端 Copilot 智能体，有自己的 Entra Agent ID 和一位具名经理。它跨 Copilot 应用、Teams 和 Outlook 工作。

## 聊天、Cowork 还是 Autopilot：该用哪一个？

Copilot 现在有几种模式，微软的常见问题解答（FAQ）是这样区分它们的：

| 模式 | 最适合 | 行为方式 |
| --- | --- | --- |
| **Copilot Chat** | 快速回答和起草 | 你提问时它才回应 |
| **Cowork** | 某一项具体的多步骤任务 | 你提出要求，它从头到尾完成任务 |
| **Autopilot** | 持续数天或数周的目标和承诺 | 在后台工作，带来的是决策，而不是通知 |

微软的新闻中心是这样表述的：Autopilot 可以管理重复性任务，并在每一步都不需要提示的情况下推动项目前进。换句话说，它是一项长期任务，而不是一问一答的聊天。

## 根据演示，它能做什么

TestingCatalog 报道了微软提供的几个示例。微软自己的 Autopilot 页面没有重复这些内容，因此应把它们视为演示素材，而非有保障的行为：

- **日历工作：**为旅行预留时间，以及删除周期性会议的个别场次而不删除整个系列。
- **处理 Teams 积压：**为未回复的对话准备 40 份回复草稿，按优先级排在私人审阅队列中。这些回复在用户决定发送之前一直只是草稿。
- **以自己的身份行动：**发送别人可以直接回复的邮件，根据所有者的偏好在 Teams 中处理同事的日程请求，以及在被加入群聊和频道时接手任务。
- **例行事务：**一次性请求加上重复性工作，例如每周日发送一封周报邮件。

领导 Autopilot 团队的 Omar Shahine 发帖称，他的智能体“Sebastian”已经在跟踪他参加 Ignite 旅行的费用。TestingCatalog 还描述了一个更长期的目标：把整个会议出差交出去，包括航班、酒店、注册、会议、跟进和费用报销。这是一种愿景，而不是今天就能开启的功能。

据 TestingCatalog 称，微软还在把同样的能力带给其他智能体。据报道，Sales Development Agent 以及基于 Copilot Studio 等受支持平台构建的智能体，可以拥有自己的电子邮件地址和受保护的 Microsoft 365 资源。本文审阅的官方材料尚未确认这些细节。

## 谁能用它，费用是多少

这不是每个 Copilot 用户明天都能看到的开关。微软的常见问题解答（FAQ）列出了以下要求：

- **加入 Frontier 计划。**Microsoft Learn 称，你必须加入 Frontier 预览版并接受其参与条款。
- **Microsoft Copilot**，外加 **Agent 365** 订阅。
- **按量计费策略。**
- **管理员启用。**组织获得访问权限后，管理员在 Microsoft 365 管理中心开启 Autopilot。
- **用户设置。**在 Copilot 应用中，用户创建并命名自己的 Autopilot，定一个目标。

首次运行时，Autopilot 会读取过去 30 天里用户已有权访问的邮件、会议、聊天和文件。微软称，在这一步中它不会发送或更改任何内容。此后，你可以像对待同事一样与它协作：给它发消息、@ 它，或把它带进 Teams 聊天和会议。

计费通过 **Copilot Credits** 进行，因此费用随智能体的工作量增长。管理员可以看到用量并设置预算。微软称，最终定价和打包方案将在正式发布（GA）前公布。它没有给出每 credit 的单价，也没有给出 GA 日期。Microsoft Learn 还提醒，预览功能可能功能有限，也可能永远不会进入正式发布。

时间线显示了它的推进速度。9 月下旬，微软称 Autopilot 将在当月底扩展到私人预览版。现在，在 Ignite 大会上，它进入了 Frontier 推出阶段。接下来，团队将能够把自己的个人 Autopilot 带进 Workspaces，让人类和智能体在同一个空间协作，但这项功能尚未发布。

**本节小结：**能否使用取决于 Frontier、Copilot、Agent 365、按量计费和一个管理员开关。计费按量收取，仍是暂定方案。

## 治理问题

一个以自己名义发邮件、读取你过去一个月的工作、整夜持续工作的智能体，自然会给 IT 和合规团队带来明显的问题。微软的回答有几个层面：

- **身份：**每个 Autopilot 都有自己的 Entra Agent ID 和一位具名经理，IT 可以限定其访问权限或停用它。
- **用户设定的限度：**Autopilot 在用户定义的审批规则和边界内工作。Microsoft Learn 的培训模块重点在于撰写一份说明重要事项和需要审批事项的任务简报（brief），以及授予适当的权限。
- **责任归属：**同一模块明确指出，责任仍由用户承担。
- **组织层面的监督：**Agent 365 让组织能够了解 Autopilot 的使用方式、治理其访问权限、评估风险并衡量价值。Nadella 的主题演讲还介绍了 Agent 365 Business Analytics，用于跟踪 AI 开支。

微软把这一切描述为“安全设计（secure by design）”，但其公开材料尚未列出具体的审计事件、策略模板或默认审批阈值。这是管理员应该留意的缺口。在试点之前，一份合理的检查清单是：

- 决定哪些用户先进入 Frontier。
- 在启用该功能之前设置 Copilot Credits 预算。
- 检查每位试点用户已经能访问哪些数据，因为智能体继承的就是这些访问权限。
- 商定智能体在无需人类批准的情况下可以发送什么。

## 分析：大动作，附带细则

TestingCatalog 自己的看法很热情。它称微软已经追上了 OpenAI 和 Anthropic，可能超过了 Google，还称 Autopilot 对 Windows 用户来说是「重大胜利」。这是观点，其中一些还为时过早。这是一个有门槛的企业预览版，采用按量计费，不是面向消费者的发布，大多数 Windows 用户短期内不会见到它。

不过，支持微软的理由是真实存在的。竞争对手可以比拼模型，但要匹配一个租户（tenant）的邮件、日历、Teams 历史记录和 Entra 身份配置要难得多。给每个智能体配上带具名经理的 Agent ID，也回答了任何安全团队首先会问的问题：是谁干的，谁负责？这一点比许多智能体产品提供的都要多。

仍有一些问题悬而未决：

- 一个繁忙的 Autopilot 每月要花多少 Copilot Credits？
- 草稿优先的工作流在实践中多久会变成「直接发送」？
- 当发邮件的是智能体时，收件人如何知道，又会有什么感受？

预览版应该能回答其中一些问题。在此之前，Autopilot 看起来是微软迄今为止从“回答问题的 AI”迈向“承担一份持续工作的 AI”最清晰的一步。

**结论：**Autopilot 是一项真实的、有门槛的预览版：一个持久的 Copilot 智能体，有自己的身份、按量计费和组织管控。Frontier 租户在启用前应谨慎测试，事先设定好预算和审批规则。

---

## 更新：微软详解 Autopilot 的访问权限与内部推广（2026 年 11 月 19 日）

微软称，在自愿试点之后，它正在分阶段把 Autopilot 推广到自己的全体员工。其租户中的每个智能体都有一个 Outlook 邮箱和 OneDrive 存储空间，并显示为其员工发起人（sponsor）的直接下属。

**与此前“智能体继承用户访问权限”的说法相反**，微软称，Autopilot 的独立身份初始时对资源没有任何访问权限；其发起人或管理员授予它所需的权限。微软还区分了一对一互动（智能体可以使用其发起人的背景信息）和群组场景（智能体仅限于共享空间的背景信息和一组更窄的工具）。

对于 IT 团队，微软称，大规模管理智能体涉及预配、访问权限复核、审计和退役。一些管控仍在开发中，该公司在试点期间使用了临时的内部解决方案。不应假定客户也能使用这些变通办法。

微软计划在 2027 年初分享一份部署指南。

---

## 更新：演示展示浏览器任务与更多管理员管控（2026 年 11 月 20 日）

在 11 月 20 日发布的 Microsoft Mechanics 演示中，据 Redmondmag.com 报道，Autopilot 与一款基于浏览器的业务应用配合准备了一份费用报销单。据报道，该智能体从员工的收件箱中收集收据、填写报销单，并在提交前请求批准。

Redmondmag.com 还报道，IT 批准的插件可以将 Autopilot 的能力扩展到微软应用之外。在另一场演示中，智能体准备了一份关于潜在发货延迟的文件，并与相关员工安排了一次会议。

对于管理员，据 Redmondmag.com 报道，Microsoft 365 管理中心包含将智能体限制在云端运行或允许其在受管设备上本地运行的管控。其他设置据称管控着某些操作的自动批准。

该媒体还描述了关于采用情况、开支、会话活动以及智能体使用的 AI 模型和工具的报告。这些管控可以帮助 IT 团队评估试点的成本与行为，不过该报道没有确认哪些设置对每个 Frontier 租户都可用，也没有确认它们的默认值。
