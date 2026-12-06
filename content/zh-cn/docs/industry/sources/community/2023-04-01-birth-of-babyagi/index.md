---
title: "BabyAGI 的诞生"
linkTitle: "BabyAGI 的诞生"
date: 2023-04-01
originalTitle: "Birth of BabyAGI"
sourceUrl: "https://yoheinakajima.com/birth-of-babyagi/"
author: "Yohei Nakajima"
publisher: "yoheinakajima.com（个人博客）"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-06
dateNote: "页面显示 Posted April 1, 2023"
tags: [概念与演进, 持续执行]
products: []
---

{{< source-info >}}

**收录说明**：用户 2026-12-06 决定为「概念与演进」主题（第三阶段总览篇的前置任务）收录；旧仓库 learning-ai-agent 总览篇的演进与定义部分引用过此文。直接下载，删去文末的发布信息、标签与评论区，6 张插图已下载。作者 Yohei Nakajima 是 BabyAGI 的作者，个人博客，放 community，`products` 留空。

**内容摘要**：作者受 #HustleGPT 运动启发，想做一个能自主经营公司的「AI founder」，约 50 个提示后分享了可运行的原型，并发现它可接受任意目标。随后以「Task-Driven Autonomous Agent」介绍其结构：用户给出初始目标和任务，执行智能体完成任务，任务创建智能体依结果产生后续任务，优先级智能体调整任务列表；任务与结果以向量形式存入 Pinecone，取最相关者作为上下文。初版只有搜索能力，后来加入 Zapier NLA 连接多个应用；待改进项包括安全措施、任务序列化跟踪、并行任务、检查邮件与短信的实时更新模块。整个项目（代码、论文、流程图、推文）用约 3 小时、两天完成，代码由 ChatGPT（GPT-4）写成；作者认为这并不是 AGI。

**保留理由**：任务驱动的自主循环（执行、创建任务、排序）的早期公开出处，是 2023 年上半年自主智能体热潮的一手说明。作者自述的改进方向里已出现工具连接与实时消息输入。
