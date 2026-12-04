---
title: "为智能体提供的 Microsoft 365 资源"
linkTitle: "智能体资源"
date: 2026-11-17
originalTitle: "Microsoft 365 Resources for Agents"
sourceUrl: "https://learn.microsoft.com/en-us/office365/servicedescriptions/office-365-platform-service-description/microsoft-365-resources-for-agents"
altUrls: []
author: "Dansimp"
publisher: "Microsoft Learn"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-01
tags: [发布, 开放与价格, 安全]
products: [microsoft-autopilot]
updatedAt: "2026-12-01"
dateNote: "文档不标发布日期；日期取页面元数据 updated_at（2026-12-01），页面元数据 ms.date 为 2026-11-13；页脚显示的最后更新日期为 2026-11-25，与 updated_at 不一致，以 updated_at 为准"
---

{{< source-info >}}

**收录说明**：Microsoft Learn 服务说明页，直接下载（extract.py main，从「# 标题」起到「## Feedback」前止）；删去了页首的语言切换与编辑链接、授权提示、无障碍与反馈等页尾区块。**2026-12-01 发现原文更新：公开预览可用性日期推迟（Autopilot 11-24→11-30，另两列 12-01→12-03），脚注 3 与数处措辞改动；已按原文更新规则覆盖 original.md，旧译文已删，translation 改回待翻译，现已重新翻译。**

**内容摘要**：服务说明页称，Microsoft 365 Resources for Agents 为受支持的智能体提供独立身份（agent account）、邮箱、日历与 OneDrive 工作区。Autopilot 的公开预览日期为 2026-11-30（仅面向 Frontier 客户），消费计费自可用之日起；固定收费为 100 Copilot Credits/智能体/月，全部活动另按量计费。要求负责人持有 Microsoft 365 Copilot 许可并启用消费计费，初期仅限符合条件的美国客户。内置保护方面，通过 Defender for Office 365 与 Defender for Cloud Apps 保护智能体对其 Exchange 与 OneDrive 工作区的持续使用。

**保留理由**：官方服务说明首次写明 Autopilot 公开预览日期与固定收费，与 Copilot Credits 指南互相印证，是计费与准入口径的规范来源。

---

Microsoft 365 Resources for Agents（Microsoft 365 智能体资源）为受支持的智能体配备专属身份（智能体账号（agent account））、电子邮件地址，以及安全的 Microsoft 365 资源，使其能够在受支持的 Microsoft 365 体验中使用。

- 受支持的智能体获得对其专属邮箱、日历和 OneDrive 工作区的持久访问权限，用于文件存储。
- 通过 Microsoft Defender for Office 365 和 Defender for Cloud Apps 提供的内置保护，保障智能体对其 Exchange 和 OneDrive 工作区的持久访问与持续使用。
- 受支持的智能体可以使用 Work IQ 独立访问 Word、Excel 和 PowerPoint 等 Microsoft 365 体验。

## 可用计划

Microsoft 365 Resources for Agents 是一种面向受支持的智能体的资源启用方式，而不是用户许可证1。每个受支持的智能体用户实例都会自动获得资源配置，费用通过 Copilot Credits 按量计费。负责该智能体的招聘经理（hiring manager）必须满足「许可条款」中的要求。

## 功能可用性

| 功能 | Autopilot | Sales Development Agent and Service Agent | Copilot Studio |
| --- | --- | --- | --- |
| 智能体的专属账号 | 是 | 是 | 是 |
| 邮箱和日历 | 是 | 是 | 是 |
| 用于文件存储的 OneDrive 工作区 | 是 | 是 | 是 |
| 通过 Defender for Office 365 和 Defender for Cloud Apps 为 Microsoft 365 资源提供的内置保护2 | 是 | 是 | 是 |
| 通过 Work IQ 访问受支持的 Microsoft 365 体验（例如 Word、Excel、PowerPoint 和 Teams） | 是 | 是 | 是 |
| 公开预览（Public Preview）可用性3 | 2026 年 11 月 30 日 | 2026 年 12 月 3 日 | 2026 年 12 月 3 日 |

1 Microsoft 365 Resources for Agents 在 PowerShell 中可见。Microsoft 365 Resources for Agents 向智能体配置资源并启用消费；这种资源启用方式不是可管理的许可证。

2 保护适用于智能体对其 Exchange 和 OneDrive 工作区的持续使用。

3 可用性仅面向 Frontier 客户。消费计费自各产品可用之日起开始。

## 计费信息

所有费用均通过 Copilot Credits 按量计费：

- 智能体账号、电子邮件地址，以及对 Microsoft 365 资源（例如 Exchange 和 OneDrive 工作区）的持久访问权限，按每智能体每月 100 Copilot Credits 收取定期费用。
- 所有智能体活动均按量计费，包括：
  - 使用智能体的独立 Microsoft 365 资源，例如发送/接收电子邮件，以及随时间推移存储工作成果。
  - 适用于智能体对其 Exchange 和 OneDrive 工作区持续使用的保护。
  - 任何模型、上下文、工具或运行时用量。

## 许可条款

**所有许可条款均适用于公开预览（Public Preview）。全球可用（Global Availability）可能还有其他要求和安全指南。**

公开预览客户必须加入 Frontier 计划，该计划要求租户至少持有一个 Microsoft 365 Copilot 或 E7 许可证。

### 公开预览的产品特定要求

- **Autopilot**：负责该 Autopilot 的人员（即该智能体所分配到的责任用户（accountable user））须持有 Microsoft 365 Copilot 许可证并启用消费计费。可用性初期仅限符合条件的美国客户。
- **Sales Development Agent and Service Agent**：负责该智能体的人员（即该智能体所分配到的责任用户）须启用消费计费。
- **Copilot Studio**：构建该智能体的制作者（maker）（即该智能体所分配到的责任用户）须启用消费计费。

此外，以下控制措施对上述所有产品均为**必需**：

- **身份平台**：Microsoft Entra Agent ID（自动配置）。
- **隔离运行时环境**：Microsoft Execution Containers（MXC）。
- **不可变审计日志与成本管理**：Microsoft 365 审计日志和 Agent 365 成本管理。

以下控制措施**强烈推荐**：

- **访问与授权治理**：Microsoft Entra ID Governance（最小权限访问）、Microsoft Entra Global Secure Access（工具、MCP 与数据检查），以及 Microsoft Entra Conditional Access。
- **数据安全与内部风险**：Microsoft Purview Data Loss Prevention 和 Microsoft Purview Insider Risk Management。
- **威胁防护**：Microsoft Defender XDR 和 Dynamic Agent Risk。

要实现最安全的配置，以下控制措施**也建议采用**：

- **智能体安全**：Microsoft Perception（有限预览）、Microsoft Entra Conditional Access 动态控制（有限预览）、Microsoft Entra ID Governance 动态权限（有限预览）。
