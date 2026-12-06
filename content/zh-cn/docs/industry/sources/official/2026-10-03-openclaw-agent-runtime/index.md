---
title: "OpenClaw 智能体运行时"
linkTitle: "OpenClaw 运行时"
date: 2026-10-03
originalTitle: "Agent runtime"
sourceUrl: "https://docs.openclaw.ai/concepts/agent"
altUrls: ["https://github.com/openclaw/openclaw/blob/main/docs/concepts/agent.md"]
author: "未署名"
publisher: "OpenClaw"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-06
updatedAt: "2026-10-03"
dateNote: "文档页不标日期；取 GitHub 仓库中该文件最后一次提交的日期（2026-10-03）"
tags: [概念与演进, 运行环境, 记忆与上下文]
products: []
---

{{< source-info >}}

**收录说明**：用户 2026-12-06 决定为「概念与演进」主题（第三阶段总览篇的前置任务）收录；旧仓库 learning-ai-agent 总览篇的演进与定义部分引用过此文。取自文档站为每页提供的 Markdown 版（页面地址加 `.md`），删去文件头的文档元数据（summary、read_when）。OpenClaw 不在跟踪清单中，作为参照对象收录官方文档，`products` 留空。文档会持续修改，按原文更新规则处理。

**内容摘要**：OpenClaw 文档站的 agent 运行时页：OpenClaw 自带一个嵌入式 agent 运行时（embedded agent runtime），包含内置 agent 循环、工具接线和提示词组装，而非把回合委托给外部 harness 进程。每个 agent 有单一 workspace 目录作为工具与上下文的唯一工作目录，并有自己的 bootstrap 文件和会话存储。工作区中的 AGENTS.md、SOUL.md、IDENTITY.md、USER.md、BOOTSTRAP.md、MEMORY.md 在新会话首回合注入系统提示词。技能（skills）从工作区、`~/.agents/skills`、`~/.openclaw/skills` 等位置按优先级加载；会话记录存于 SQLite；运行中到达的消息默认被「引导」（steer）进当前运行，并可用 /queue 命令改变行为。

**保留理由**：个人智能体运行时的官方说明：以工作区文件承载人设与记忆、技能加载优先级、会话存储与运行中插话的处理。
