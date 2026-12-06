---
title: "用 Claude Agent SDK 构建智能体"
linkTitle: "Claude Agent SDK"
date: 2025-09-29
originalTitle: "Building agents with the Claude Agent SDK"
sourceUrl: "https://claude.com/resources/articles/building-agents-with-the-claude-agent-sdk"
author: "Thariq Shihipar"
publisher: "Anthropic"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-06
dateNote: "页面显示 September 29, 2025，与 article:published_time 一致"
tags: [概念与演进, 运行环境, 记忆与上下文, 连接器]
products: []
---

{{< source-info >}}

**收录说明**：用户 2026-12-06 决定为「概念与演进」主题（第三阶段总览篇的前置任务）收录；旧仓库 learning-ai-agent 总览篇的演进与定义部分引用过此文。直接下载，删去页首分类、产品、日期、阅读时间与文末「相关文章」区块，5 张插图已下载。Anthropic 在 claude.com 发表的开发者文章，与 Claude Duet 无关，放 industry，`products` 留空。

**内容摘要**：Anthropic 文章称 Claude Code 已不只是编码工具，开始驱动其内部几乎所有主要 agent 循环，因此把 Claude Code SDK 更名为 Claude Agent SDK。核心设计原则是「给 agent 一台电脑」（give your agents a computer），让它像人一样工作。文章按「收集上下文 → 采取行动 → 验证工作 → 重复」的循环展开，以邮件 agent 为例：收集上下文用 agentic search 与文件系统、semantic search、subagents、compaction；行动用 tools、bash、代码生成、MCP；验证用规则、视觉反馈、LLM 作评判。文中列出的可构建类型含金融、个人助理、客户支持、深度研究 agent。

**保留理由**：官方对 agent harness 通用化的说明，给出「收集上下文、行动、验证」循环及 subagent、compaction、MCP 等组件的定义。
