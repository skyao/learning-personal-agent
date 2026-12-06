---
title: "Manus 如何用 E2B 为智能体提供虚拟电脑"
linkTitle: "E2B：Manus 的虚拟电脑"
date: 2025-05-06
originalTitle: "How Manus Uses E2B to Provide Agents With Virtual Computers"
sourceUrl: "https://e2b.dev/customers/how-manus-uses-e2b-to-provide-agents-with-virtual-computers"
author: "Tereza Tizkova"
publisher: "E2B"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-06
dateNote: "页面显示 May 6, 2025，与 article:published_time 一致"
tags: [概念与演进, 运行环境]
products: []
---

{{< source-info >}}

**收录说明**：用户 2026-12-06 决定为「概念与演进」主题（第三阶段总览篇的前置任务）收录；旧仓库 learning-ai-agent 总览篇的演进与定义部分引用过此文。直接下载，删去页首导航、作者头像与 Manus 标志、文末分享与推广区块。E2B 是为智能体提供云端沙箱的服务商，本文是它发布的 Manus 客户案例，放 official（E2B 一方的说法），`products` 留空。

**内容摘要**：E2B 的客户案例，讲 Manus 如何用 E2B 给智能体提供完整的虚拟计算机。文中称 Manus 不是单个 LLM 智能体，而是先由规划智能体（planner agent）把提示拆成子任务，再由执行智能体使用多种工具完成；联合创始人 Tao Zhang 称 Manus 使用 27 种不同工具。E2B 底层使用 Firecracker microVM，沙箱可在持续会话中运行数小时，付费用户的沙箱信息最多保存 14 天，并支持暂停与恢复（如向用户确认、需要凭据、通过「验证你是人类」）。Manus 起初试用 Docker，启动要 10–20 秒且缺少完整操作系统功能，选 E2B 的理由包括约 150ms 启动、半天完成部署、每用户独立实例、可自托管；文中称自建需 3–5 名全职基础设施工程师。后续计划扩展到 Windows 和 Android。

**保留理由**：E2B 一方对 Manus 早期运行环境（虚拟计算机、沙箱、暂停与恢复）的说明，给出规划加执行的多智能体结构和选型细节，可作为工作环境这条线的具体证据。
