---
title: "Autopilot 已知问题与限制"
linkTitle: "文档：已知问题"
date: 2026-12-03
originalTitle: "Autopilot known issues and limitations"
sourceUrl: "https://learn.microsoft.com/en-us/copilot/autopilot/known-issues"
altUrls: []
author: "leeclontz"
publisher: "Microsoft Learn"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-12
tags: [安全, 记忆与上下文, 开放与价格]
products: [microsoft-autopilot]
updatedAt: "2026-12-12"
dateNote: "文档不标发布日期；日期取页面元数据 updated_at（2026-12-03），页面元数据 ms.date 为 2026-12-01；Autopilot 文档集的新页面，与 get-started 页同日更新；2026-12-12 发现原文更新：Requirements 新增管理员账号须加入 Frontier 计划才能在 spending policy 配置中看到 Autopilot，Common issues 新增「Admin doesn't see the Autopilot checkbox in the spending policy」一行；页面元数据 updated_at 为 2026-12-12，页内 Last updated on 仍显示 2026-12-03"
---

{{< source-info >}}

**收录说明**：Microsoft Learn 文档（新的 Autopilot（Frontier）文档集，页面标为预览功能），直接下载，取页面正文；删去了页首的「Read in English」「Edit」与登录提示、页尾的反馈与「Additional resources」区块，站内相对链接改为绝对地址；页面无图片。原文存于本目录的 original.md，网站上不显示。

**内容摘要**：这篇是 Microsoft Learn 官方预发布文档，Autopilot（Frontier）处于预览阶段，分阶段向符合条件的租户推出，初期仅面向美国符合条件的客户。部署 Autopilot 须启用 OneDrive 创建，因其为 Autopilot agent identity 所需；租户是否启用以 Microsoft 365 admin center 中同时出现「Copilot > Autopilot」与添加 spending policy 时出现 Autopilot 选项为准，已启用租户还会收到 Message Center 帖子 MC1557732，Phase 4 租户对应 MC1560954。文档列出用户在 Copilot Home 中可能看到的提示：租户未启用时显示「Autopilot is coming soon」，美国以外租户显示「We can't confirm your Autopilot right now」，设置卡在「Setting up…」时先关闭重开，一天后仍未完成再按「Setup never finishes」处理。常见问题包括：激活向导在 spending-policy 步骤「Next」不可用时须由 Global administrator 完成激活，在 Copilot 应用的 Plugins 或 Agents 页创建 agent 失败须改从 Copilot Home 创建，激活后用户仍看不到 Autopilot 时变更可能需要一两天生效，额度用完时 Autopilot 停止响应且应用内尚无提示，整个组织设置无法完成时须检查 SharePoint 的 OneDrive 个人站点创建权限与根站点默认访问设置。当前限制包括：群组场景未完全支持，Autopilot 是为其所有者的 1:1 对话设计的个人 agent；初期仅面向美国客户、针对英语优化；无法访问本地文件夹或应用；无模型选择器；记忆无法关闭；eDiscovery、保留与 legal hold 尚不覆盖 Autopilot 对话；额度用完时无应用内消息。

**保留理由**：已收的 Microsoft Autopilot 官方资料中没有系统汇总已知问题与限制的文档，这篇首次集中给出租户启用判定方法（admin center 检查与 Message Center 帖子编号）、用户端提示与常见故障处理，以及群组场景、模型、记忆、合规与额度七项当前限制，可作为已收「Get started」等入门文档的对照补充。

---

Autopilot 已知问题与限制

[本文档为预发布文档，可能变更。]

重要

- 访问 Autopilot（Frontier）需要加入适用的 **[Frontier 预览计划](https://adoption.microsoft.com/copilot/frontier-program/)**、获得预览分配并同意参与条款。仅加入 Frontier 并不会启用每一项预览功能。Frontier 预览受客户协议中适用的预览条款约束，其可用性与能力可能发生变化。
- 此功能处于预览阶段。
- 预览功能可能功能受限，且未必会正式发布。这些功能在正式发布之前提供，以便客户提前访问并提供反馈。
- 更多信息，请访问我们的 [Microsoft 产品条款](https://www.microsoft.com/licensing/terms/product/ForOnlineServices/MCA)。

Autopilot 处于预览阶段，会分阶段向符合条件的租户推出。初期仅向美国符合条件的客户提供。

## 要求

要在你的环境中成功预配 Autopilot，必须启用以下项：

- 创建 OneDrive 是 Autopilot 智能体身份（agent identity）所必需的。更多信息，请参阅[限制用户创建 OneDrive 和 SharePoint 网站](https://learn.microsoft.com/en-us/en-us/sharepoint/restricted-site-creation)和[按安全组限制 OneDrive 访问](https://learn.microsoft.com/en-us/en-us/sharepoint/limit-access)。
- 请确保你的管理员账号已加入 [Frontier 计划](https://adoption.microsoft.com/copilot/frontier-program/)。这是能在支出策略（spending policy）配置中看到 Autopilot 的必要条件。

## 你的租户是否已启用 Autopilot？

当 Microsoft 365 管理中心同时出现以下两项时，你的租户即已启用：

- 左侧导航中的 Copilot > Autopilot。
- 添加支出策略时的 Autopilot 选项。转到 **Copilot** > **成本管理（Cost management）** > **支出策略（Spending policies）**。

已启用的租户还会收到消息中心（Message Center）帖子 MC1557732「Enabling Autopilot in your tenant in Frontier」。后续推出阶段会以不同的 ID 收到同一帖子，部分早期访问租户收不到，因此请以管理中心的检查为准。

注意

MC 帖子 ID 会随推出阶段变化。例如，Phase 4 租户看到的是 MC1560954。

在 **代理（Agents）** > **所有代理（All agents）** 下，或在 Copilot 应用的 **插件（Plugins）** 或 **代理（Agents）** 页面中看到 **Autopilot (Frontier)**，并不意味着你的租户已启用。

## 用户在 Copilot 主页看到的内容

| 情况 | 用户会看到什么 | 该怎么做 |
| --- | --- | --- |
| 你的租户尚未启用 | Autopilot 即将推出。我们正在为你的组织准备 Autopilot。请稍后再来查看。 | 无需操作。租户启用后 Autopilot 就会出现。 |
| 你的租户位于美国以外。 | Autopilot 即将推出。如果管理员仍然完成了激活步骤，用户可能会看到「我们目前无法确认你的 Autopilot」。 | 无需操作。Autopilot 尚未在你所在的地区提供，即使管理中心的某些步骤看起来可以生效。 |
| 用户不在 Autopilot 激活组中。 | Autopilot 不显示。 | 转到 **代理** > **所有代理** > **Autopilot (Frontier)**。添加该用户或其所在的组。 |
| 用户已激活，但不在包含 Autopilot 的支出策略中。 | 你无权访问 Autopilot。使用 Autopilot 需要访问权限和基于用量的计划。根据你的设置，用户可以选择 **请求访问权限（Request access）**。 | 将该用户加入包含 Autopilot 的支出策略。 |
| 用户的 Autopilot 一直停留在「正在设置…」「正在重新连接到你的工作区…」或「我们目前无法确认你的 Autopilot」上。 | 设置没有完成。 | 关闭 Autopilot 再重新打开。如果一天后仍然卡住，请参阅下文的「设置始终无法完成」。 |

## 常见问题

| 问题 | 该怎么做 |
| --- | --- |
| 在激活向导中，**下一步（Next）** 在支出策略步骤始终不可用，或向导无法识别你已有的策略。 | 请全局管理员（Global administrator）完成激活。向导可能会创建新的支出策略。之后如需查看和调整，请转到 **Copilot** > **成本管理** > **支出策略**。 |
| 在 Copilot 应用的 **插件** 或 **代理** 页面中创建智能体失败，提示「出了点问题。请重新保存。」 | 无法从这些页面创建 Autopilot。用户需在 Copilot 主页的 Autopilot 中创建。 |
| 你已激活用户并将其加入支出策略，但用户仍然看不到 Autopilot。 | 变更可能需要一两天才能生效。请检查每位用户是否同时位于激活组和支出策略中。 |
| Autopilot 停止响应或停止运行例程（routine）。 | 用户的支出策略可能已用完额度（credits）。Autopilot 目前不会为此显示消息。请检查该策略的用量，并设置支出提醒。 |
| 设置始终无法为你的组织中的任何用户完成。 | 每个 Autopilot 都有自己的账户和 OneDrive，而 SharePoint 设置可能会阻止它。在 SharePoint 管理中心，检查： - 对除外部用户以外的所有人、或对包含 Autopilot 账户的组，允许 **创建个人网站（Create personal site）**。转到 **用户配置文件（User profiles）** > **管理用户权限（Manage user permissions）**。 - OneDrive 根站点保留对除外部用户以外的所有人的默认访问权限。 |
| 管理员在支出策略中看不到 Autopilot 复选框 | 请确保你的管理员账号已加入 [Frontier 计划](https://adoption.microsoft.com/copilot/frontier-program/)。请注意，更新后的成员资格可能需要几个小时才能同步。 |

## 当前限制

| 限制 | 详情 |
| --- | --- |
| 群组场景未完全支持 | Autopilot 是个人智能体，为其所有者在 Teams、Copilot 主页和 Outlook 中的一对一聊天而设计。这些场景尚未完全支持，可能无法按预期工作： - 其他人给你的 Autopilot 发消息 - 将 Autopilot 加入群聊、频道或会议聊天  要对群组对话采取行动，请在你的一对一聊天中向你的 Autopilot 提出请求。 |
| 地区与语言 | 初期仅向美国符合条件的客户提供。针对英语优化。 |
| 本地设备 | Autopilot 无法访问本地文件夹或应用。在组织启用的情况下，Microsoft Edge 中的浏览器使用功能正在预览期间逐步推出。 |
| 模型 | 没有模型选择器。 |
| 记忆 | 记忆无法关闭。用户可以查看和移除记忆。 |
| 合规 | eDiscovery、保留（retention）与法律保留（legal hold）尚不覆盖 Autopilot 对话。 |
| 额度 | 额度用完时没有应用内消息。 |
