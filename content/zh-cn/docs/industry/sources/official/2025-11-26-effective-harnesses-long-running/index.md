---
title: "长时运行智能体的有效 harness"
linkTitle: "Anthropic：长任务 harness"
date: 2025-11-26
originalTitle: "Effective harnesses for long-running agents"
sourceUrl: "https://www.anthropic.com/research/effective-harnesses-for-long-running-agents"
author: "Justin Young"
publisher: "Anthropic"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-06
dateNote: "页面显示 Nov 26, 2025，与 article:published_time 一致"
tags: [概念与演进, 持续执行, 记忆与上下文]
products: []
---

{{< source-info >}}

**收录说明**：用户 2026-12-06 决定为「概念与演进」主题（第三阶段总览篇的前置任务）收录；旧仓库 learning-ai-agent 总览篇的演进与定义部分引用过此文。直接下载，删去页首目录、发布信息、主题标签与「相关文章」区块，1 张动图已下载（约 530 KB，未超限）。Anthropic 工程文章，与 Claude Duet 无关，放 industry，`products` 留空。

**内容摘要**：Anthropic 讨论长时间运行 agent 在跨多个上下文窗口时难以持续推进的问题：每个新会话都没有此前的记忆。方案是两部分：首个会话的初始化 agent（initializer agent）建立 init.sh、claude-progress.txt 和初始 git commit，之后每个会话的编码 agent（coding agent）一次只做一个功能并留下结构化更新。文中以复刻 claude.ai 为例，功能清单超过 200 项，用 JSON 的 passes 字段记录状态；观察到的失败模式包括一次做太多、过早宣布完成、未经端到端测试就标记完成，并通过 Puppeteer MCP 浏览器自动化改善测试。未决问题是单一通用 agent 与多 agent 架构孰优，以及能否推广到其他领域。

**保留理由**：长任务 harness 的官方一手说明，给出跨上下文窗口交接的具体机制（进度文件、git 历史、功能清单）。
