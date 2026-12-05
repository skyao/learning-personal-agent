---
title: "构建全天候运行的智能体"
linkTitle: "Anthropic：全天候智能体"
date: 2026-11-13
originalTitle: "Building always-on agents"
sourceUrl: "https://claude.com/resources/articles/building-always-on-agents"
author: "William Hu"
publisher: "Anthropic"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-05
dateNote: "页面显示 November 13, 2026，与页面元数据 article:published_time、JSON-LD datePublished 一致"
tags: [持续执行, 记忆与上下文, 安全, 运行环境]
products: []
---

{{< source-info >}}

**收录说明**：用户 2026-12-05 决定收录。这是 Anthropic 在 claude.com「最佳实践」栏目发表的开发者文章（产品标注为 Claude Platform），全文没有提到 Claude Duet，讨论的是全天候智能体的通用架构，因此放在 industry，`products` 留空。11-28 收集 claude-duet 时曾因不提 Duet 判为不收（见 `skills/collect-claude-duet/SKILL.md`）；12-05 用户发来的卡码大模型公众号文章是本文的中文改写，那篇不收，改收官方原文。直接下载，去掉了文首的分类、产品、作者、日期、阅读时长与分享信息栏和文末的相关文章推荐；站内相对链接改为绝对地址；8 张配图中 2 张动图超过 600 KB（约 2.6 MB 与 712 KB），改为指向原图的链接行，其余 6 张下载到 images/。原文全文存于本目录的 original.md，网站上不显示，待翻译。

**内容摘要**：文章称全天候智能体（always-on agent）并非一直运行，而是大部分时间休眠，被事件唤醒后执行一次运行（run），运行发生在会话（session）中，结束时保存发生了什么。作者把其外围架构归纳为五个基本组件：事件收件箱（event inbox）、计时器（timers，分为智能体自设的跟进与用户设定的周期计划）、记忆（以文件目录实现，举 Claude Code 的自动记忆与 Messages API 的记忆工具为例）、权限（每次工具调用要决定自行执行、拦截或等待批准）和发件箱（outbox）。文章说明这些组件可用 Messages API 或 Agent SDK 自建，也可用 Claude Managed Agents（beta）托管调度、记忆与权限，并画出五个组件如何组合成一个运行循环。

**保留理由**：厂商一方对「持续运行、主动联系用户」类智能体的架构说明，给出事件收件箱、计时器、权限挂起与发件箱这些组件的划分，可作为分析持续执行、记忆与安全设计时的官方参照；不涉及具体产品的实现。
