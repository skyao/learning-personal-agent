---
title: "Claude 3.7 Sonnet 与 Claude Code"
linkTitle: "Claude 3.7 与 Claude Code"
date: 2025-02-24
originalTitle: "Claude 3.7 Sonnet and Claude Code"
sourceUrl: "https://www.anthropic.com/news/claude-3-7-sonnet"
author: "未署名"
publisher: "Anthropic"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-06
dateNote: "页面显示 Feb 24, 2025，与 article:published_time 一致"
tags: [概念与演进, 模型, 运行环境, 发布]
products: []
---

{{< source-info >}}

**收录说明**：用户 2026-12-06 决定为「概念与演进」主题（第三阶段总览篇的前置任务）收录；旧仓库 learning-ai-agent 总览篇的演进与定义部分引用过此文。直接下载，删去页首目录、发布信息、主题标签与「相关文章」区块，6 张插图已下载。Anthropic 官方公告，与 Claude Duet 无关，放 industry，`products` 留空。

**内容摘要**：Anthropic 发布 Claude 3.7 Sonnet，称其为市场上首个混合推理模型（hybrid reasoning model），既可近乎即时作答，也可进行可见的逐步扩展思考；API 用户可控制思考预算，上限为 128K 输出 token。价格与前代相同：每百万输入 token 3 美元、输出 15 美元（含思考 token）。同时推出命令行智能体编码工具 Claude Code（有限研究预览），可搜索读取代码、编辑文件、写并运行测试、提交推送到 GitHub、使用命令行工具；内部早期测试中一次完成了通常需要 45 分钟以上手工的任务。文中称 Claude 3.7 Sonnet 在 SWE-bench Verified 和 TAU-bench 上达到当时最优；附录说明 SWE-bench 用最小脚手架（bash 工具与字符串替换文件编辑工具），在 489 个可解题上得 63.7%，高算力设置为 70.3%。

**保留理由**：Claude Code 的官方首次发布说明，给出其最初的能力范围和计划改进项（如长时间运行命令），并说明 SWE-bench 的最小脚手架做法。是命令行智能体与扩展思考出现时间节点的一手证据。
