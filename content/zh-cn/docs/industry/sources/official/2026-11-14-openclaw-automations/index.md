---
title: "OpenClaw 自动化"
linkTitle: "OpenClaw 自动化"
date: 2026-11-14
originalTitle: "Automations"
sourceUrl: "https://docs.openclaw.ai/automation/cron-jobs"
altUrls: ["https://github.com/openclaw/openclaw/blob/main/docs/automation/cron-jobs.md"]
author: "未署名"
publisher: "OpenClaw"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-06
updatedAt: "2026-11-14"
dateNote: "文档页不标日期；取 GitHub 仓库中该文件最后一次提交的日期（2026-11-14）"
tags: [概念与演进, 持续执行]
products: []
---

{{< source-info >}}

**收录说明**：用户 2026-12-06 决定为「概念与演进」主题（第三阶段总览篇的前置任务）收录；旧仓库 learning-ai-agent 总览篇的演进与定义部分引用过此文。取自文档站为每页提供的 Markdown 版（页面地址加 `.md`），删去文件头的文档元数据（doc-schema-version、summary、read_when）；原地址 cron-jobs 现在的标题是 Automations，内容包括定时任务、webhook 与 Gmail PubSub 触发。OpenClaw 不在跟踪清单中，作为参照对象收录官方文档，`products` 留空。文档会持续修改，按原文更新规则处理。

**内容摘要**：OpenClaw 文档站的 Automations（原 cron）页：Automations 是内置调度器，持久化任务、在合适时间唤醒 agent，并可把输出送到聊天渠道、webhook 或不送出；用 `openclaw automations` CLI 管理，`openclaw cron` 是别名。页面本身是索引，把各部分指向子页面：运行模型、调度类型（含事件触发、动态节奏、/loop 快捷方式）、负载与执行方式（主会话、隔离会话等）、投递、管理、入站 webhook、Gmail Pub/Sub 触发和排错。末尾还有「每任务访问」（Per-job Access）一节：agent-turn 任务可设可选的 cyberAccessProgram（standard、daybreak_blue、daybreak_red），并说明保存该选择不会授予访问权限。

**保留理由**：常驻助手定时与事件触发机制的官方说明：调度器持久化任务、唤醒 agent，并支持 webhook 与 Gmail 触发。
