---
title: "Autopilot（Frontier）入门"
linkTitle: "文档：入门指南"
date: 2026-11-17
originalTitle: "Get started with Autopilot (Frontier)"
sourceUrl: "https://learn.microsoft.com/en-us/copilot/autopilot/get-started"
altUrls: []
author: "leeclontz"
publisher: "Microsoft Learn"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-03
tags: [运行环境, 交互渠道, 持续执行, 开放与价格]
products: [microsoft-autopilot]
updatedAt: "2026-12-03"
dateNote: "文档不标发布日期；日期取页面显示的最后更新日期（updated_at），页面元数据 ms.date 为 2026-11-10。Autopilot 文档集在 Ignite（2026-11-17）前后首次出现，与旧的 Microsoft Scout 文档集（learn.microsoft.com/en-us/microsoft-scout/）并存"
---

{{< source-info >}}

**收录说明**：Microsoft Learn 文档（新的 Autopilot（Frontier）文档集，页面标为预览功能），直接下载，取页面正文；删去了页首的「Read in English」「Edit」与登录提示、页尾的反馈与「Additional resources」区块，站内相对链接改为绝对地址。**2026-12-03 发现原文更新：Prerequisites 新增一条——Autopilot agent identity 需要启用 OneDrive 创建；已按原文更新规则覆盖 original.md，旧译文已删，translation 改回待翻译，现已重新翻译。**

**内容摘要**：这篇是 Microsoft Learn 官方预发布文档，介绍打开 Autopilot、创建 Autopilot 并运行第一个任务的步骤；访问 Autopilot（Frontier）须完成 Frontier preview program 注册、预览分配并遵守参与条款，仅注册 Frontier 并不启用全部预览功能。开始前须满足：与组织关联的 Microsoft 365 工作或学校帐户（不支持个人 Microsoft 帐户）、已分配有效的 Microsoft Copilot 许可证、Frontier 预览注册（Autopilot 默认关闭，由管理员授权、纳入 usage-based 计费的 spending policy 并激活），以及 OneDrive 创建——这是 Autopilot agent identity 所必需的。打开方式为在 copilot.cloud.microsoft 登录或打开 Microsoft Copilot 桌面应用，选择 Home 后在左侧导航中选择 Autopilot；每人只能拥有一个 Autopilot，创建时选择名称与外观并审核建议的 starter routines，随后自动部署，部署可能需要 10 到 30 分钟，完成后会收到电子邮件与 Teams 通知。就绪后须审核 Autopilot 从近期工作中推断出的人员、职责与 recurring commitments，将其视为初稿，确认无误后选择「Looks good」，或在依赖它之前修正或重置不准确的内容。可在 Microsoft Copilot 网页或桌面应用、Microsoft Teams 的私人一对一对话，以及 iOS 与 Android 的 Microsoft 365 Copilot、Teams 或 Outlook 应用中使用 Autopilot；第一个任务建议从不发送消息、不更改共享信息的有界请求开始，并在 Activity 选项卡查看进行中与待处理的工作，在 Settings 选项卡查看名称、外观、记忆与计算机。

**保留理由**：提供云端 Autopilot 的创建流程、10 到 30 分钟预配、入口和渠道等用户视角细节，已收的旧 Scout 文档是桌面应用安装流程，没有这些。

---

Autopilot（Frontier）入门

［本文为预发布文档，内容可能会变更。］

重要提示

- 访问 Autopilot（Frontier）须完成适用的 Frontier 预览计划（Frontier preview program）注册、预览分配并遵守参与条款。仅注册 Frontier 并不启用全部预览功能。Frontier 预览受客户协议中适用的预览条款约束，其可用性与功能可能会变更。
- 此功能处于预览阶段。
- 预览功能可能功能受限，也可能不会正式发布。这些功能在正式发布前提供，以便客户提前使用并提供反馈。
- 更多信息，请参阅 [Microsoft 产品条款（Microsoft Product Terms）](https://www.microsoft.com/licensing/terms/product/ForOnlineServices/MCA)。

本文将引导你打开 Autopilot、创建你的 Autopilot 并运行第一个任务。

## 先决条件

开始之前，请确认你具备以下条件：

- 与组织关联的 Microsoft 365 工作或学校帐户。不支持个人 Microsoft 帐户。
- Microsoft Copilot 访问权限——已向你的帐户分配有效的 [Microsoft Copilot 许可证（Microsoft Copilot license）](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-licensing)。
- Frontier 预览注册——Autopilot 通过 [Frontier 计划（Frontier program）](https://adoption.microsoft.com/copilot/frontier-program/)提供。Autopilot 默认关闭。组织管理员为 Autopilot 授权、将你纳入按使用量计费（usage-based billing）的支出策略（spending policy）并为你激活 Autopilot。
- Autopilot 代理身份（agent identity）需要启用 OneDrive 创建。

请在 [Autopilot 要求（Autopilot requirements）](https://learn.microsoft.com/en-us/copilot/autopilot/requirements)中确认其他资格条件与任务特定的访问权限。

## 打开 Autopilot

1. 使用工作或学校帐户登录 [copilot.cloud.microsoft](https://copilot.cloud.microsoft)，或打开 Microsoft Copilot 桌面应用。
2. 选择**主页**（Home），然后在左侧导航中选择 Autopilot。设置完成后，此处会显示你的 Autopilot 名称。

如果导航中没有出现 Autopilot，请管理员检查你的访问权限。仅注册 Frontier 并不使 Autopilot 可用；管理员还须为其授权、将你纳入支出策略并激活它。

## 创建你的 Autopilot

每人只能拥有一个 Autopilot。如果你还没有 Autopilot，请选择**创建你的 Autopilot**（Create your Autopilot），然后按提示操作。

1. 选择名称与外观。同事会在 Microsoft Copilot、Microsoft Teams 和 Outlook 中看到它们。
2. 审核建议的入门例程（starter routines）。使用复选框接受或拒绝它们。
3. Autopilot 随后会自动完成预配。

预配可能需要 10 到 30 分钟。完成期间你可以离开该页面。Autopilot 就绪后，你会收到电子邮件与 Teams 通知。

就绪后，请审核 Autopilot 从你近期工作中推断出的人员、职责与定期承诺（recurring commitments）。将这份档案视为初稿。选择**看起来不错**（Looks good）接受它，或在依赖它之前修正或重置不准确的内容。

设置完成后，你的 Autopilot 名称会出现在左侧导航的**主页**（Home）选项卡上。选择其名称可打开主对话。要查看其工作或设置，请展开右上角的管理面板（management panel）。

## 可在哪里使用 Autopilot

你可以在以下位置使用 Autopilot：

- **Microsoft Copilot**——在网页或桌面应用中，于左侧导航的**主页**（Home）选项卡上选择你的 Autopilot 名称。
- **Microsoft Teams**——Autopilot 通过与你的一对一私人对话发送更新、提问，以及处理需要你的上下文或批准的决策。
- **移动设备**——在 iOS 与 Android 上，使用 Microsoft 365 Copilot、Teams 或 Outlook 应用查看进度、添加指示或改变方向。

## 运行第一个任务

从一个有界请求开始，该请求不发送消息、不更改共享信息。

1. 在左侧导航中选择你的 Autopilot 名称，打开主对话。
2. 在撰写框（composer）中描述预期结果、相关来源与限制。例如：「总结本周的发布讨论，并为评审起草一份议程。不要发送消息，也不要更改日历事件。」
3. 使用发送控件提交消息。
4. 回答所有澄清问题。回复前请审核请求的操作与批准事项。
5. 对照来源核对结果。如果你请求了保存的文件，请打开最终链接，核实其位置与访问权限。

Autopilot 不会要求你批准每一步。与你的请求相符的操作无需批准卡（approval card）即可运行；其他操作以及所有付款，须等你选择**允许**（Allow）或**拒绝**（Deny）后才会执行。详情请参阅[设置权限（Set permissions）](https://learn.microsoft.com/en-us/copilot/autopilot/approval#set-permissions)。

## 查看活动与设置

选择**活动**（Activity）选项卡。使用**正在处理**（Working now）查找进行中的工作，使用**需要你处理**（Needs your input）查找需要你关注的请求。

选择**设置**（Settings）选项卡，查看 Autopilot 的名称、外观、记忆与计算机。选择 Autopilot 的名称可更改其名称与外观。

## 相关内容

- [使用 Autopilot](https://learn.microsoft.com/en-us/copilot/autopilot/using)
- [Autopilot 场景（Autopilot scenarios）](https://learn.microsoft.com/en-us/copilot/autopilot/scenarios)
- [Autopilot 概览（Autopilot overview）](https://learn.microsoft.com/en-us/copilot/autopilot/overview)
- [Autopilot 要求（Autopilot requirements）](https://learn.microsoft.com/en-us/copilot/autopilot/requirements)
- [Autopilot 常见问题（Autopilot common questions）](https://learn.microsoft.com/en-us/copilot/autopilot/faq)
- [Autopilot 的应用卡片（Application card for Autopilot）](https://learn.microsoft.com/en-us/copilot/autopilot/microsoft-autopilot-application-card)

---
