---
title: "AI 智能体的上下文工程：构建 Manus 的经验"
linkTitle: "Manus 上下文工程"
date: 2025-07-18
originalTitle: "Context Engineering for AI Agents: Lessons from Building Manus"
sourceUrl: "https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus"
author: "Yichao 'Peak' Ji"
publisher: "Manus"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-06
dateNote: "取自页面内嵌数据的 createdAt（2025-07-18，UTC），正文开头写 2025/7/18"
tags: [概念与演进, 记忆与上下文, 运行环境]
products: []
---

{{< source-info >}}

**收录说明**：用户 2026-12-06 决定为「概念与演进」主题（第三阶段总览篇的前置任务）收录；旧仓库 learning-ai-agent 总览篇的演进与定义部分引用过此文。直接下载。页面是 Next.js，正文取自页面内嵌的 RSC 数据（Markdown），6 张插图已下载。这是 Manus 本体（早于 Cue）的工程文章，不提 Cue；11 月收集 manus-cue 时曾因此判为不收（见 `skills/collect-manus-cue/SKILL.md`），这次为主题收录，放 industry，`products` 留空。

**内容摘要**：Manus 的 Yichao 'Peak' Ji 于 2025/7/18 分享构建 Manus 的上下文工程（context engineering）经验：团队选择押注上下文工程而非训练端到端模型，这样改进能以小时而非周计交付，并称框架已重写四次。文中的原则包括：围绕 KV-cache 设计（Manus 平均输入输出 token 比约 100:1，Claude Sonnet 缓存输入 0.30 USD/MTok、未缓存 3 USD/MTok）；用 logits 掩码（mask）而非移除工具；把文件系统当作上下文；通过不断改写 todo.md 复述目标来操纵注意力（一个典型任务平均约 50 次工具调用）；保留错误；避免被 few-shot 带入固定模式。

**保留理由**：「上下文工程」一词在 agent 语境下的一手出处之一，并给出执行循环（action、observation）与文件系统作为外部记忆的具体做法。
