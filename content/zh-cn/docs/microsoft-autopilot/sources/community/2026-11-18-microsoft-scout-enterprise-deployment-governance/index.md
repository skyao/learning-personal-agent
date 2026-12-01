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
translation: 待翻译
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
