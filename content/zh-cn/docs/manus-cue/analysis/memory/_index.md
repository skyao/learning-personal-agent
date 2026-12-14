---
title: "Manus Cue：记忆与上下文"
linkTitle: "记忆与上下文"
weight: 20
analyzedAt: 2026-12-14
sourcesUntil: 2026-12-14
description: >
  截至 2026-12-13 收集的资料，Cue 的上下文分三层：账号级共享的 Memory、每 12 小时在后台整理一次 Memory 的 Dream、按智能体分别维护的 Instructions。官方写明新建智能体不会产生独立的记忆空间，这与早期实测中群聊与私聊记忆不互通的观察不一致。用户可以在对话里要求记住或更正；删除内容时是否连带 Memory 要自己问清，没有逐条查看记忆的官方说明。
---

## 概要

- 官方帮助页（12-01 修改）把上下文分为三层：Memory 是账号下所有智能体共用的事实与偏好；Dream 是后台过程，每 12 小时回顾对话并更新 Memory；Instructions 是用户为每个智能体分别写的角色、回答风格与持续指令（[帮助：记忆三层机制]({{< relref "/docs/manus-cue/sources/official/2026-12-01-help-memory-dream-instructions" >}})）。
- 隔离单位是 Instructions，不是 Memory。官方写明新建一个智能体不会产生单独的私有记忆空间，数据与隐私帮助页也提醒不要以为某个智能体记住的事对同账号的其他智能体不可见（[帮助：记忆三层机制]({{< relref "/docs/manus-cue/sources/official/2026-12-01-help-memory-dream-instructions" >}})、[帮助：数据与隐私]({{< relref "/docs/manus-cue/sources/official/2026-11-18-help-data-privacy" >}})）。发布首日的实测把记忆看成按智能体组织，还发现群聊与私聊记忆不互通（[硅星人]({{< relref "/docs/manus-cue/sources/media/2026-09-29-guixingren-manus-2-cue" >}})、[xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}})、[奇点研究社一周实测]({{< relref "/docs/manus-cue/sources/community/2026-10-19-qidianyanjiushe-cue-one-week" >}})），与官方现在的说法不一致。
- 用户可以直接让智能体记住某事，不必等 Dream；记忆过时时要明确说出更正（[帮助：记忆三层机制]({{< relref "/docs/manus-cue/sources/official/2026-12-01-help-memory-dream-instructions" >}})）。删除文件、对话或智能体数据时，官方建议先问清是否连带相关 Memory（[帮助：数据与隐私]({{< relref "/docs/manus-cue/sources/official/2026-11-18-help-data-privacy" >}})）。逐条查看、导出 Memory 的入口，资料没有说明。
- 张涛称，对首日留存影响最大的是与用户个人上下文深度结合；他把 Gmail、Notion、Slack 交给 Cue，它每天自己去这些上下文里找可以做的事（[Founder Park：张涛谈 Cue]({{< relref "/docs/manus-cue/sources/media/2026-12-07-founderpark-zhangtao-cue" >}})）。这是负责人的说法，没有第三方实测。

## 三层：Memory、Dream、Instructions

Memory、Dream & Instructions 帮助页（[帮助：记忆三层机制]({{< relref "/docs/manus-cue/sources/official/2026-12-01-help-memory-dream-instructions" >}})，12-01 修改）：

| 层 | 作用范围 | 如何更新 |
| --- | --- | --- |
| Memory | 账号下所有智能体共享的有用事实与偏好 | Dream 定期更新；用户也可以直接让智能体记住，不必等下一个 Dream 周期 |
| Dream | 后台过程 | 每 12 小时回顾对话上下文，更新 Memory；不替代 Instructions |
| Instructions | 单个智能体的角色、回答风格与持续指令 | 用户在智能体的 Profile > Instructions 里编辑；想让不同智能体做法不同，就分别编辑 |

帮助页的分工建议是：一次性的要求写在当次对话里，不必改 Instructions；要跨智能体记住的上下文交给 Memory，单个智能体的固定角色写进 Instructions。记忆过时时，要明确说出更正，而不是让智能体自己推断，更正后还要对当前任务直接下指令，并检查下一次回答（[帮助：记忆三层机制]({{< relref "/docs/manus-cue/sources/official/2026-12-01-help-memory-dream-instructions" >}})）。

应用商店介绍对用户的说法是「Memory and Dream」帮 Cue 记住饮食偏好、出行习惯、学习进度和想坚持的计划，回来时从上次中断的地方继续（[Google Play 介绍]({{< relref "/docs/manus-cue/sources/official/2026-11-04-google-play-listing" >}})、[App Store 介绍]({{< relref "/docs/manus-cue/sources/official/2026-11-05-app-store-listing" >}})）。

推断：Dream 每 12 小时整理一次，意味着对话里刚说过的偏好，在下一个周期之前未必进入 Memory；帮助页提供直接让它记住的办法，正是为了绕开这段延迟。

## 共享的 Memory 与早期实测不一致

发布首日的资料把记忆看成按智能体组织：硅星人看到每个助手有自己的资料页，指令、记忆、文件、自动化都在其中（[硅星人]({{< relref "/docs/manus-cue/sources/media/2026-09-29-guixingren-manus-2-cue" >}})）；念洲的描述相同（[念洲实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-nianzhou-cue-first-test" >}})）。xiangxiang103 在三个智能体的群聊里发现群聊与私聊记忆不互通（[xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}})），奇点研究社一周实测也称私聊和群聊的信息没有完全对齐（[奇点研究社一周实测]({{< relref "/docs/manus-cue/sources/community/2026-10-19-qidianyanjiushe-cue-one-week" >}})）。

12-01 的帮助页则写明 Memory 是账号级共享的，新建智能体不会产生单独的私有记忆空间（[帮助：记忆三层机制]({{< relref "/docs/manus-cue/sources/official/2026-12-01-help-memory-dream-instructions" >}})）。数据与隐私帮助页（11-18 修改）把这一点当作隐私提醒：不要以为一个智能体记住的信息与同账号的其他智能体隔离，Instructions 描述的是行为，不能当作技术上的数据隔离保证（[帮助：数据与隐私]({{< relref "/docs/manus-cue/sources/official/2026-11-18-help-data-privacy" >}})）。

两种说法的差别可能来自三处，资料不足以分辨：9 月底的设计与 12 月不同；资料页上的「记忆」入口展示的是 Instructions 一类按智能体的设置；群聊与私聊不互通指的是当次对话上下文，而不是 Memory。

## 查看、更正与删除

据数据与隐私帮助页（[帮助：数据与隐私]({{< relref "/docs/manus-cue/sources/official/2026-11-18-help-data-privacy" >}})）：

- 删除选定内容与删除整个账号是两回事。删除某个文件、对话或智能体的数据时，要自己判断请求是否包括已存的 Memory，确认前问清只影响所选项目，还是也影响相关 Memory、已连接服务里的副本或电脑环境里的文件。
- 限制模型训练与更改 Memory 是不同的请求，要分别提出（见[隐私]({{< relref "/docs/manus-cue/analysis/privacy" >}})）。

Rank Agents 此前据隐私政策转述，移除连接器后已保存的内容可能还留在对话、任务文件或记忆里（[RankAgents 评测]({{< relref "/docs/manus-cue/sources/community/2026-11-20-rankagents-cue-review" >}})）。可以在对话里让智能体改自己的显示名（[innovaTopia 试用]({{< relref "/docs/manus-cue/sources/media/2026-11-28-innovatopia-cue-hands-on" >}})）。

帮助页没有说明能否在界面上逐条查看、编辑、导出 Memory；有 Google Play 评论者称长对话质量会下降（据 [RankAgents 评测]({{< relref "/docs/manus-cue/sources/community/2026-11-20-rankagents-cue-review" >}})），这是个人报告。

## 上下文来源：用户的应用与智能体自己的收件箱

张涛在 Founder Park 的对话中称，Cue 上线后对首日留存影响最大的，是和用户个人上下文的深度结合；他自己的 Gmail、Notion、Slack 和生活安排都交给了 Cue，「Context 给得越多，它就能帮你解决越多的问题」，它每天自己去这些上下文里浏览，「主动找出很多它能干的事」（[Founder Park：张涛谈 Cue]({{< relref "/docs/manus-cue/sources/media/2026-12-07-founderpark-zhangtao-cue" >}})）。他也把上下文管理列为 Cue 从 Manus 拆出来的原因之一：个人生活与 business 场景放在一起，「无论是上下文管理，还是产品的优化方向，都会很奇怪」（同上）。到场听众对同一场对谈的整理稿记得更具体：他交给 Cue 的有自己的 Notion、Slack、新加坡医保和两个孩子学校的信息；拆分是因为个人生活场景「在上下文管理、优化方向、模型选择上完全不一样」（[平平平松：极客公园 PA 实录]({{< relref "/docs/industry/sources/community/2026-12-08-geekpark-2027-personal-ai-notes" >}})）。

连接器（Gmail、日历等）读的是用户自己的账号，智能体的 @bot.cue.im 邮箱与电话收到的信息是另一条上下文来源，见[连接器]({{< relref "/docs/manus-cue/analysis/connectors" >}})、[持续执行]({{< relref "/docs/manus-cue/analysis/continuous-execution" >}})。

## 资料缺口

- Memory 的查看、编辑、导出界面；删除某个智能体时 Memory 的处理。
- 账号级共享的 Memory 与早期实测中群聊与私聊记忆不互通的关系；12-01 前后机制是否改过。
- Dream 整理记忆的规则（保留什么、丢弃什么）；记忆是否会写入来自第三方（通话对象、来信人）的信息。
- 张涛所说每天自己去浏览上下文的频率、开关与第三方实测。

## 主要资料

官方
- [帮助：记忆三层机制]({{< relref "/docs/manus-cue/sources/official/2026-12-01-help-memory-dream-instructions" >}})：Memory、Dream、Instructions 三层的定义与用法
- [帮助：数据与隐私]({{< relref "/docs/manus-cue/sources/official/2026-11-18-help-data-privacy" >}})：Memory 账号级共享的隐私提醒，删除时是否连带 Memory
- [Google Play 介绍]({{< relref "/docs/manus-cue/sources/official/2026-11-04-google-play-listing" >}})、[App Store 介绍]({{< relref "/docs/manus-cue/sources/official/2026-11-05-app-store-listing" >}})：应用介绍中的「Memory and Dream」

媒体
- [Founder Park：张涛谈 Cue]({{< relref "/docs/manus-cue/sources/media/2026-12-07-founderpark-zhangtao-cue" >}})：张涛谈个人上下文与留存、上下文管理是拆分原因之一
- [硅星人]({{< relref "/docs/manus-cue/sources/media/2026-09-29-guixingren-manus-2-cue" >}})：按助手组织的资料页
- [innovaTopia 试用]({{< relref "/docs/manus-cue/sources/media/2026-11-28-innovatopia-cue-hands-on" >}})：对话中改显示名

社区
- [xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}})、[奇点研究社一周实测]({{< relref "/docs/manus-cue/sources/community/2026-10-19-qidianyanjiushe-cue-one-week" >}})：群聊与私聊记忆不互通
- [念洲实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-nianzhou-cue-first-test" >}})：按智能体组织的资料页
- [平平平松：极客公园 PA 实录]({{< relref "/docs/industry/sources/community/2026-12-08-geekpark-2027-personal-ai-notes" >}})：到场听众整理的张涛发言，交给 Cue 的个人信息
- [RankAgents 评测]({{< relref "/docs/manus-cue/sources/community/2026-11-20-rankagents-cue-review" >}})：移除连接器后内容可能留在记忆里；长对话质量下降的评论
