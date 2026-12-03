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
translation: 待翻译
collectedAt: 2026-12-03
tags: [安全, 记忆与上下文, 开放与价格]
products: [microsoft-autopilot]
updatedAt: "2026-12-03"
dateNote: "文档不标发布日期；日期取页面元数据 updated_at（2026-12-03），页面元数据 ms.date 为 2026-12-01；Autopilot 文档集的新页面，与 get-started 页同日更新"
---

{{< source-info >}}

**收录说明**：Microsoft Learn 文档（新的 Autopilot（Frontier）文档集，页面标为预览功能），直接下载，取页面正文；删去了页首的「Read in English」「Edit」与登录提示、页尾的反馈与「Additional resources」区块，站内相对链接改为绝对地址；页面无图片。原文存于本目录的 original.md，网站上不显示，待翻译。

**内容摘要**：这篇是 Microsoft Learn 官方预发布文档，Autopilot（Frontier）处于预览阶段，分阶段向符合条件的租户推出，初期仅面向美国符合条件的客户。部署 Autopilot 须启用 OneDrive 创建，因其为 Autopilot agent identity 所需；租户是否启用以 Microsoft 365 admin center 中同时出现「Copilot > Autopilot」与添加 spending policy 时出现 Autopilot 选项为准，已启用租户还会收到 Message Center 帖子 MC1557732，Phase 4 租户对应 MC1560954。文档列出用户在 Copilot Home 中可能看到的提示：租户未启用时显示「Autopilot is coming soon」，美国以外租户显示「We can't confirm your Autopilot right now」，设置卡在「Setting up…」时先关闭重开，一天后仍未完成再按「Setup never finishes」处理。常见问题包括：激活向导在 spending-policy 步骤「Next」不可用时须由 Global administrator 完成激活，在 Copilot 应用的 Plugins 或 Agents 页创建 agent 失败须改从 Copilot Home 创建，激活后用户仍看不到 Autopilot 时变更可能需要一两天生效，额度用完时 Autopilot 停止响应且应用内尚无提示，整个组织设置无法完成时须检查 SharePoint 的 OneDrive 个人站点创建权限与根站点默认访问设置。当前限制包括：群组场景未完全支持，Autopilot 是为其所有者的 1:1 对话设计的个人 agent；初期仅面向美国客户、针对英语优化；无法访问本地文件夹或应用；无模型选择器；记忆无法关闭；eDiscovery、保留与 legal hold 尚不覆盖 Autopilot 对话；额度用完时无应用内消息。

**保留理由**：已收的 Microsoft Autopilot 官方资料中没有系统汇总已知问题与限制的文档，这篇首次集中给出租户启用判定方法（admin center 检查与 Message Center 帖子编号）、用户端提示与常见故障处理，以及群组场景、模型、记忆、合规与额度七项当前限制，可作为已收「Get started」等入门文档的对照补充。
