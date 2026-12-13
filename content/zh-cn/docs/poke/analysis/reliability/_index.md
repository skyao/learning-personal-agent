---
title: "Poke：实际效果与可靠性"
linkTitle: "实际效果与可靠性"
weight: 120
analyzedAt: 2026-12-13
sourcesUntil: 2026-12-10
description: >
  资料库中有两份独立评测，Product Hunt 上的一周评测（2025-09-17）和 Unite.AI（2026-09-09）；MatrAIx 的 PersonalAgentEval 排行榜（12-03）给 Poke 的任务完全解决率为 33.3%。Unite.AI 的结论是：设置快、无需 App、能主动提醒，适合轻量任务；但邮件分拣不够敏锐，产品「仍偶尔不可靠」。官方发布说明记录了时区错误、收不到回复、集成断开等问题的修复，没有任何完成率数据。
---

## 概要

- 独立评测有两份。发布一周后的 Product Hunt 评测（2025-09-17）称它是 ChatGPT 之后「最有前景的 AI 助手」，记忆和主动自动化最受称赞，缺点是部分集成慢、早期有 bug、入场价格各人不同（[与 Poke 相处一周评测]({{< relref "/docs/poke/sources/community/2025-09-17-producthunt-week-with-poke" >}})）。Unite.AI（2026-09-09）认为 Poke 适合轻量的任务自动化，通用推理、编程和研究深度不及 ChatGPT。
- 能做的：总结未读邮件、生成每周摘要、设置自动化、接受语音备忘、主动呈现账单与日程冲突。问题：邮件分拣可能埋没紧急邮件；只支持 Gmail、Outlook；「仍偶尔不可靠」。
- 官方发布说明列出的已修复问题集中在日历时区、邮件（抄送丢失、搜索超时）、集成断开和回复送达。2026-03-19 起发布说明只记重大更新，之后的小修复不再可见。
- 没有任务完成率、出错率或可用性数据；官方提供 status.poke.com 状态页，资料未收其内容。
- 社区讨论体量小：Enterpret Feedback Bench 中 Poke 排第 11（得分 38.8，声量份额 0.2%）；官网首页的好评推文是官方精选，不作为独立证据。
- AgentMsgr 统计的 59 条 X 帖子里，可靠性不是离开的主要理由：8 名离开者中 1 人因一次旅行计划不满意，留下者中 1 人称「尽管有错误仍然喜欢」。
- 2026-11 的 Devin Bots 赠送活动中，有人谈成、有人反复被告知「后端拒绝」；这是活动发放的问题，不是 Poke 日常任务的表现。
- MatrAIx 的 PersonalAgentEval 排行榜（12-03）给 Poke 的个人智能指数（任务完全解决率）为 33.3%，高于 Meta Muse 28.9%、Gemini Spark 25.7%，低于 Grok Bot 50.0%；报告正文没有 Poke 的案例与分项，只在引言里把它列为把助手带进消息应用的初创产品之一（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）。

## 两份独立评测

**Product Hunt 一周评测（2025-09-17）。** Gabe Perez 在 Poke 发布后用了一周，主界面选 iMessage（[与 Poke 相处一周评测]({{< relref "/docs/poke/sources/community/2025-09-17-producthunt-week-with-poke" >}})）。他设置的主动自动化有：每天早上 8 点的当日概览（日历、需关注的邮件、相关更新）、重要邮件或真人来信时通知的邮件过滤、按健康目标做的每日膳食计划、汇总 X、YouTube、Product Hunt 的每日简报，以及自建的「要迟到了」自动化（见[持续执行](../continuous-execution/)）。他称「AI 的记忆令人印象深刻，能在对话之间保持上下文」，通过 iMessage 用让他对等回复更有耐心（同上）。列出的缺点：入场时「门卫」议价，价格不一致；部分第三方集成和 MCP 较慢；「所以你可能会遇到偶尔的 bug 和粗糙之处」；有时像真助手，有时看得出是 AI（同上）。结论是愿意忍受门卫、花时间调自动化的人值得一试，称它是自 ChatGPT 成为消费产品以来「最有前景的 AI 助手」（同上）。这是发布初期的单人使用记录，页面 2026-12-06 有更新标注。

**Unite.AI 评测（2026-09-09）。** 评测完成了总结未读邮件、生成每周摘要、设置每周日晚间汇总下一周的自动化、发送语音备忘、浏览 Recipe 等任务；优点是设置不到两分钟、无需安装 App、能不等提示主动呈现到期账单和日程冲突（[Unite.AI 评测]({{< relref "/docs/poke/sources/media/2026-09-09-unite-ai-poke-review" >}})）。

列出的缺点（[Unite.AI 评测]({{< relref "/docs/poke/sources/media/2026-09-09-unite-ai-poke-review" >}})）：

- 邮件分拣还不够敏锐，可能把紧急邮件埋没，却转发琐碎内容。
- 邮件只支持 Gmail 和 Outlook，iCloud、Yahoo 和 Google Workspace 不受支持。
- 一个账户不能管理多个手机号。
- 对一个「仍偶尔不可靠」的产品，Ultra 档价格偏高。

与其他助手的比较：Poke 安静住在短信里、会主动提醒，ChatGPT、Claude 是需要主动打开的工作区；Poke 为「轻量任务自动化而非重度知识工作」而打造；Gemini 深度绑定 Google 生态，工具分散在 Google 之外时选 Poke（[Unite.AI 评测]({{< relref "/docs/poke/sources/media/2026-09-09-unite-ai-poke-review" >}})）。

评测称过去的时区和日期错误、提醒偶尔迟发「已经解决」，依据是官方发布说明（[Unite.AI 评测]({{< relref "/docs/poke/sources/media/2026-09-09-unite-ai-poke-review" >}})）。这一结论引自厂商，不是评测自己的长期观察。评测页面有联盟链接披露。

## 同题基准：PersonalAgentEval 33.3%

MatrAIx 的 PersonalAgentEval 让 40 个智能体在各自的产品界面里完成同一个模拟人物的日常任务，全部关键要求都满足才算解决（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）。排行榜上 Poke 为 33.3%；同表的 Instinct 60.5%、Claude Duet 与 OpenAI Dots 55.9%、Grok Bot 50.0%、Meta Muse 28.9%、Gemini Spark 25.7%、Today 19.2%、Manus Cue 19.1%（同上）。这个数字只见于资料页的内容摘要（来自排行榜页），报告第 3 章的案例研究不含 Poke，也没有说明测试时的套餐与渠道，只能作为单次的横向参考。

## 发布说明中的已修复问题

官方发布说明在 2025-11 至 2026-02 记录了较多修复（[发布说明]({{< relref "/docs/poke/sources/official/2026-07-23-docs-release-notes" >}})）：

| 类别 | 问题 |
| --- | --- |
| 日历 | 日历事件时区错误（2025-12-01、2026-02-02 两次） |
| 邮件 | 抄送收件人被丢弃；邮件搜索超时；起草邮件时陷入反复批准循环；占位邮箱地址；重复的入门邮件 |
| 集成 | Todoist 集成意外断开（2026-01-12）；Outlook 订阅同步失败（2026-02-02） |
| 送达 | 部分用户收不到 Poke 的回复；被意外退回 bouncer 模式 |

2026-03-19 起发布说明改为只记录重大更新（[发布说明]({{< relref "/docs/poke/sources/official/2026-07-23-docs-release-notes" >}})），所以此后的问题与修复在资料中看不到。官方文档页首写「和我们人类一样，Poke 有时也会犯错」，并给出 status.poke.com 状态页（[发布说明]({{< relref "/docs/poke/sources/official/2026-07-23-docs-release-notes" >}})）。Cognition 称加入后其模型和基础设施会让 Poke「更快、更可靠」（[Cognition 公告]({{< relref "/docs/poke/sources/official/2026-07-23-cognition-welcoming-interaction" >}})）。

## 社区反馈与宣传材料

Enterpret 的 Feedback Bench 1.1 统计 2026-08-31 至 11-01 的用户发帖，Poke 排第 11，得分 38.8，声量份额 0.2%，用户好感 0.490；Muse 第 1（73.4），ChatGPT Dots 第 12（38.5）。帖子少的产品分数会被拉向常态值（[Enterpret Feedback Bench]({{< relref "/docs/industry/sources/community/2026-11-03-personal-ai-agents-users-prefer" >}})），Poke 的样本很小，排名参考价值有限。

官网首页的社区推文称 Poke 是「终身订阅」「最好的一版 AI 助手」，有用户称「对 99% 的人来说 Poke 比 OpenClaw 更好」（[官网首页]({{< relref "/docs/poke/sources/official/2026-11-09-poke-homepage" >}})）。这些是官方挑选的宣传，不当作独立评价。

## 2026-11 的社区记录

AgentMsgr 的 X 帖子样本（2026-08-01 至 11-11，49 名发帖者）中，比较者里 12 人称另一个助手能做得更多，Instinct 被提到最多，理由是网页浏览更好、有自己的云电脑；一位开发者称「Instinct 比 Poke 更有用的最大原因是浏览器用得好」（[AgentMsgr：Poke 替代品对照]({{< relref "/docs/industry/sources/community/2026-11-25-poke-alternatives-ai-assistants-text" >}})）。这是能力范围的比较，不是出错率。样本的局限见[商业与规模]({{< relref "/docs/poke/analysis/business" >}})。

Devin Bots 赠送活动留下了三份对话记录。Sulat 作者和 dev.to 作者都谈成，报价梯度相同（[Sulat：谈判换额度]({{< relref "/docs/poke/sources/community/2026-11-19-devin-bots-giveaway" >}})、[dev.to：谈判换 Max]({{< relref "/docs/poke/sources/community/2026-11-22-devin-bots-negotiation-shinka-spool" >}})）；LINUX DO 楼主与多名回帖者称 Poke 答应额度后又称「提交后端被拒绝」，再降价，有人「聊半天都说后端审核卡住了」，同时官网仍显示剩余天数（[LINUX DO：砍价失败]({{< relref "/docs/poke/sources/community/2026-11-19-devin-bots-negotiation-failed-linuxdo" >}})）。从这些记录看，Poke 对话层的承诺与后台发放没有对齐；记录都是个人报告，且只涉及这次活动。

## 资料缺口

- 第二份独立实测；用户自己的实测（`exploration/` 为空）；数周以上的长期使用记录。
- 任何口径的任务完成率、出错率；状态页的历史可用性。
- 2026-03-19 以后的问题记录；Poke Human 真人任务的完成情况。
- PersonalAgentEval 中 Poke 的分项与案例（排行榜只有总分）。

## 主要资料

- 媒体：[Unite.AI 评测]({{< relref "/docs/poke/sources/media/2026-09-09-unite-ai-poke-review" >}})（唯一的独立评测）
- 官方：[发布说明]({{< relref "/docs/poke/sources/official/2026-07-23-docs-release-notes" >}})（已修复问题、免责声明）、[Cognition 公告]({{< relref "/docs/poke/sources/official/2026-07-23-cognition-welcoming-interaction" >}})、[官网首页]({{< relref "/docs/poke/sources/official/2026-11-09-poke-homepage" >}})（精选推文）
- 社区：[Enterpret Feedback Bench]({{< relref "/docs/industry/sources/community/2026-11-03-personal-ai-agents-users-prefer" >}})（社区声量与好感）、[AgentMsgr：Poke 替代品对照]({{< relref "/docs/industry/sources/community/2026-11-25-poke-alternatives-ai-assistants-text" >}})（X 帖子样本）、[Sulat：谈判换额度]({{< relref "/docs/poke/sources/community/2026-11-19-devin-bots-giveaway" >}})、[dev.to：谈判换 Max]({{< relref "/docs/poke/sources/community/2026-11-22-devin-bots-negotiation-shinka-spool" >}})、[LINUX DO：砍价失败]({{< relref "/docs/poke/sources/community/2026-11-19-devin-bots-negotiation-failed-linuxdo" >}})（Devin Bots 谈判记录）；[与 Poke 相处一周评测]({{< relref "/docs/poke/sources/community/2025-09-17-producthunt-week-with-poke" >}})（Product Hunt 一周评测）、[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})（PersonalAgentEval 33.3%）。
