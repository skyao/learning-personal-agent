---
title: "在租户中一步步启用 Copilot Autopilot"
linkTitle: "CIAOPS：启用指南"
date: 2026-11-24
originalTitle: "How to Enable Copilot Autopilot in Your Tenant, Step by Step"
sourceUrl: "https://blog.ciaops.com/2026/11/24/how-to-enable-copilot-autopilot-in-your-tenant-step-by-step/"
altUrls: []
author: "directorcia"
publisher: "CIAOPS"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-11-30
tags: [安全, 开放与价格, 模型]
products: [microsoft-autopilot]
dateNote: "页面元数据 published_time 为 2026-11-23T20:41:30Z，页面显示与地址均为 2026-11-24，日期取地址与页面显示"
---

{{< source-info >}}

**收录说明**：面向 MSP 与中小企业的个人技术博客 CIAOPS 的管理员启用指南，作者署名 directorcia，是其 10 月 27 日 Autopilot 解析文的续篇。直接下载；逐条对照 2026 年 11 月 24 日查阅的 Microsoft Learn 文档写成，删去了分享按钮、相关推荐与作者卡片，题图收入 images/。文中明确标出未能核实之处。

**内容摘要**：作者按顺序给出在租户中启用 Autopilot 的十一步：核查负责人资格与用量计费、配齐管理员角色、先修补过度共享、为试点组加入 Frontier、设支出策略、激活 Autopilot（Frontier）、试点用户创建、复核治理设置、验证、监控用量与活动、停用流程。文中称 Autopilot 由 GPT-6.1 Sol（OpenAI 作为微软分处理方运行）驱动，关闭 OpenAI 后回退到 Azure OpenAI 托管的 GPT-5.6 Sol；每位已启用用户只能创建一个 Autopilot，置备需 10 到 30 分钟。合规覆盖并不完整：Autopilot 对话不在 eDiscovery、保留与法律保留范围内，也不出现在 DSPM for AI 与活动浏览器中；记忆没有关闭开关，管理员只能导出、不能删除用户的 Autopilot 数据；已标注的内容不会被排除在 Autopilot 可读范围之外。停用也不是立即生效：把用户移出激活范围不会删除已有的 Autopilot，还须移出支出策略再屏蔽或删除实例，屏蔽约一小时才生效；额度用完时 Autopilot 会停止运行且不向用户显示原因。

**保留理由**：首篇按 Learn 文档逐项核对的 Autopilot 启用全流程指南，模型来源与回退、合规缺口与停用时滞等细节在已收官方文档页中分散或未被点出，管理员视角的核对清单在其他资料中没有。
