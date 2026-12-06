---
title: "介绍 Devin：第一位 AI 软件工程师"
linkTitle: "Devin 发布"
date: 2024-03-12
originalTitle: "Introducing Devin, the first AI software engineer"
sourceUrl: "https://cognition.com/blog/introducing-devin"
author: "Scott Wu"
publisher: "Cognition"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-06
dateNote: "页面显示 2024.03.12，与 article:published_time 一致"
tags: [概念与演进, 运行环境, 发布]
products: []
---

{{< source-info >}}

**收录说明**：用户 2026-12-06 决定为「概念与演进」主题（第三阶段总览篇的前置任务）收录；旧仓库 learning-ai-agent 总览篇的演进与定义部分引用过此文。直接下载，删去标题下的作者与日期行（已写入 frontmatter）。Cognition 发布 Devin 的官方博客，放 official，`products` 留空。

**内容摘要**：Cognition 介绍 Devin，称其可规划并执行需要数千次决策的复杂工程任务，能在每一步回忆相关上下文、随时间学习并修正错误。Devin 在沙箱计算环境（sandboxed compute environment）中配备 shell、代码编辑器和浏览器，并能实时汇报进度、接受反馈。文中列举的示例包括学习陌生技术、端到端构建并部署应用、自主查找并修复 bug、训练微调模型、处理开源仓库的 issue、在 SWE-bench 上修复 sympy 问题，以及 Upwork 上的真实任务。在 SWE-bench 的随机 25% 子集上，Devin 在无辅助下端到端解决 13.86% 的 issue，此前最佳为 1.96%；即使被告知要改哪些文件，此前最好的模型也只解决 4.80%。文末提到公司获 2100 万美元 A 轮融资（Founders Fund 领投），Devin 处于早期访问阶段。

**保留理由**：2024 年 3 月「自主软件工程智能体」的官方发布说明，给出沙箱加 shell、编辑器、浏览器的工作环境构成和 SWE-bench 数据。可作为工作环境与长任务执行这条线的时间节点证据。
