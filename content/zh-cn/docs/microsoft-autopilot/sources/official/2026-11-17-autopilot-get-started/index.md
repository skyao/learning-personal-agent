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
translation: 待翻译
collectedAt: 2026-12-03
tags: [运行环境, 交互渠道, 持续执行]
products: [microsoft-autopilot]
updatedAt: "2026-12-03"
dateNote: "文档不标发布日期；日期取页面显示的最后更新日期（updated_at），页面元数据 ms.date 为 2026-11-10。Autopilot 文档集在 Ignite（2026-11-17）前后首次出现，与旧的 Microsoft Scout 文档集（learn.microsoft.com/en-us/microsoft-scout/）并存"
---

{{< source-info >}}

**收录说明**：Microsoft Learn 文档（新的 Autopilot（Frontier）文档集，页面标为预览功能），直接下载，取页面正文；删去了页首的「Read in English」「Edit」与登录提示、页尾的反馈与「Additional resources」区块，站内相对链接改为绝对地址。**2026-12-03 发现原文更新：Prerequisites 新增一条——Autopilot agent identity 需要启用 OneDrive 创建；已按原文更新规则覆盖 original.md，旧译文已删，translation 改回待翻译。**

**内容摘要**：这篇是 Microsoft Learn 官方预发布文档，介绍打开 Autopilot、创建 Autopilot 并运行第一个任务的步骤；访问 Autopilot（Frontier）须完成 Frontier preview program 注册、预览分配并遵守参与条款，仅注册 Frontier 并不启用全部预览功能。开始前须满足：与组织关联的 Microsoft 365 工作或学校帐户（不支持个人 Microsoft 帐户）、已分配有效的 Microsoft Copilot 许可证、Frontier 预览注册（Autopilot 默认关闭，由管理员授权、纳入 usage-based 计费的 spending policy 并激活），以及 OneDrive 创建——这是 Autopilot agent identity 所必需的。打开方式为在 copilot.cloud.microsoft 登录或打开 Microsoft Copilot 桌面应用，选择 Home 后在左侧导航中选择 Autopilot；每人只能拥有一个 Autopilot，创建时选择名称与外观并审核建议的 starter routines，随后自动部署，部署可能需要 10 到 30 分钟，完成后会收到电子邮件与 Teams 通知。就绪后须审核 Autopilot 从近期工作中推断出的人员、职责与 recurring commitments，将其视为初稿，确认无误后选择「Looks good」，或在依赖它之前修正或重置不准确的内容。可在 Microsoft Copilot 网页或桌面应用、Microsoft Teams 的私人一对一对话，以及 iOS 与 Android 的 Microsoft 365 Copilot、Teams 或 Outlook 应用中使用 Autopilot；第一个任务建议从不发送消息、不更改共享信息的有界请求开始，并在 Activity 选项卡查看进行中与待处理的工作，在 Settings 选项卡查看名称、外观、记忆与计算机。

**保留理由**：提供云端 Autopilot 的创建流程、10 到 30 分钟预配、入口和渠道等用户视角细节，已收的旧 Scout 文档是桌面应用安装流程，没有这些。
