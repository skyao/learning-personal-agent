---
title: "大规模信任 Autopilot：安全之道"
linkTitle: "Ignite 专场：信任 Autopilot"
date: 2026-11-18
originalTitle: "Secure the Follow-Through: Trusting Autopilot at Scale"
sourceUrl: "https://ignite.microsoft.com/en-US/sessions/BRK212"
altUrls: []
author: "Eric Sachs, Erica Telly"
publisher: "Microsoft Ignite"
language: en
fidelity: 字幕整理
translation: 待翻译
collectedAt: 2026-12-03
tags: [安全, 隐私]
products: [microsoft-autopilot]
dateNote: "专场开始时间 2026-11-18T23:00:00Z（美东 11 月 18 日晚）。"
---

{{< source-info >}}

**收录说明**：Ignite 2026 专场 BRK212 的官方文字稿，直接从专场页下载 DOCX 文字稿转文本；视频以占位行链接专场页。文字稿中发言人均已标注。

**内容摘要**：Ignite 2026 安全专场文字稿：Eric Sachs 与 Erica Telly 以四条可信自主智能体原则——唯一身份、有界访问与治理、持续保护、透明可审计——讲解如何用微软现有安全工具管住 Autopilot。演示显示 Autopilot 在 Entra 中有独立身份与负责人（sponsor）/所有者（owner）、可套用 agent blueprint 批量管理策略，其 agent user 账号有自己的邮箱、登录日志与访问包，可像管理供应商账号一样管理。访问包可打包一组 SharePoint 与 Microsoft 365 群组权限并设 30 天过期，到期自动回收；Defender 与 Purview 对智能体同样生效，可拦截敏感文件访问、对外误发与提示注入，事件调查可在 Agent 365 中单独封停某一个 Autopilot 而不影响其他实例。审计方面，Defender 高级搜寻可按智能体 GUID 拉取全部事件，Purview 可查看 AI 活动明细并导出审计日志接入 SIEM；Sachs 强调现有员工与供应商的安全基线可覆盖约八到九成，Autopilot 也可据此接入 Azure、GitHub、Salesforce 等外部应用。

**保留理由**：官方最完整的一次 Autopilot 安全与治理实操披露，Entra 蓝图、访问包过期回收、单实例封停等 Learn 文档未展开的操作细节均有现场演示；与 BRK202 的产品专场互补。
