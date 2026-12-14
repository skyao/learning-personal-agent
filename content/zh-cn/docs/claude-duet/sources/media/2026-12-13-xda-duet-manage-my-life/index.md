---
title: "我让 Claude Duet 管理我的生活，最有用的事是它没被要求做的那些"
linkTitle: "XDA：Duet 多日实测"
date: 2026-12-13
originalTitle: "I let Claude Duet manage my life, and the most useful things it did were the ones I never asked for"
sourceUrl: "https://www.xda-developers.com/let-claude-duet-take-over-my-daily-routine-for-a-week/"
author: "Mahnoor Faisal"
publisher: "XDA Developers"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-13
tags: [实测评测, 持续执行, 记忆与上下文]
products: [claude-duet]
---

{{< source-info >}}

**收录说明**：直接下载后用 extract.py 抽取，删去站内分享、关注与推荐区块，图片已本地化。作者自称获早期访问并长期使用 ChatGPT Dots，对照为个人体验。原文存于 original.md，已翻译。

**内容摘要**：作者自称获早期访问、用了数日，同时长期用 ChatGPT Dots。设置后数分钟内 Duet 从 Slack 与 Asana 交叉拼出其学生加科技记者双轨生活并识别已承诺事项；从收件箱找出未回复且未上日历的媒体简报会，拆成任务经批准后推进。Make 标签页生成 Morning Brief 并设定每日 6:30 刷新，主动为每周例会准备材料并建议周日晚定期更新。作者称 Duet 提前数日发现工作会议与课程冲突（其 Dot 两次都未提醒），给出替代时间并备好一键改期请求。可从 Duet 发起与查看本地及云端 Claude Code 会话，本地需 Remote Control。

**保留理由**：去候补后首篇英文主流媒体多日实测，含与 Dots 的同作者对照观察。

---

我让 Claude Duet 管理我的生活，最有用的事是它没被要求做的那些

![MacBook Air 上的 Claude Duet](images/img-01-2906f1.avif)

我觉得主动型 AI 智能体（proactive AI agent）让人发毛。把一个 AI 智能体接入你个人和职业生活几乎每一个方面，让它拼凑出你是谁、你做什么、什么对你重要，这本身就令人不安。更让人发毛的是，它能察觉你行为中你自己可能都没意识到的模式，然后在你没有发起互动的情况下据此行动。

不过，让我觉得更发毛的是，我如今有多么欣赏主动型 AI 智能体身上那些最初让我不适的地方。我从 ChatGPT 的 Dots 推出起就[一直在用](https://www.xda-developers.com/tried-openclaw-perplexity-computer-chatgpt-dots-feels-like-personal-assistant/)，最近又拿到了 Anthropic 对主动型 AI 智能体的答卷 Claude Duet 的早期访问权限。用了几天之后，我发现它在管理我生活的某些方面比我本人做得更好。

## Claude Duet 是 Anthropic 对常开 AI 助手的答卷

### Claude 比我更早上工

![Claude Duet 聊天界面：Claude 汇总了我的计算机课程负担和 XDA 报道条线，并建议了首批任务-1](images/img-03-1a80b3.avif)

如果你以前用过 ChatGPT 的 Dots 或 Meta 的 Muse，Claude Duet 的基本设定听起来应该挺熟悉。和 OpenAI 的主动型 AI 智能体很像，Claude Duet 在云端有自己的电脑，这意味着无论你是否正在和它互动，它都能继续替你工作。它可以访问你连接的应用，利用它已经了解的关于你的信息，主动找出一天中它可以帮你的事。

它最初是以带候补名单的研究预览形式提供的，[Anthropic 在 12 月 10 日取消了这一限制](https://www.xda-developers.com/you-no-longer-have-to-wait-for-claude-duet-as-anthropic-expands-access/)，让 150 多个国家的 Pro、Max、Ultra 和 Team 订阅用户都能用上 Claude Duet。与住在 ChatGPT 内部的 ChatGPT Dots 不同，Claude Duet 是一个独立应用，在 iOS、Android、macOS 和网页上都能用。它默认由 Claude Opus 5.5 驱动，并会沿用你已有的 Claude 记忆、技能和已连接的应用，也就是说你在设置它时不一定是从零开始。

## 打动我的是它的主动性

### 我甚至没来得及自我介绍

- ![Claude Duet 聊天界面：一份禁运名单和一条 Slack 草稿，旁边是列着 CES 预备简报的任务面板-1](images/img-04-7c5f35.avif)
- ![Claude Duet 的周五问候：今天要交的 Claude Duet 稿件，以及一条 Google One 提醒-1](images/img-05-8815c1.avif)
- ![Claude Duet 的周二问候：关于 AI Insider 稿件和 CES 预备简报的跟进，旁边是任务面板-1](images/img-06-b70de3.avif)
- ![Claude Duet 的周三问候：提醒 MUO 的耳机稿件和一条 Google One 付款提醒-1](images/img-07-2c9c49.avif)
- ![Claude Duet 的周四问候：列出 Claude Duet 稿件、MUO 的几篇稿件和 ADT 预备简报-1](images/img-08-043be8.avif)
- ![Claude Duet 的每日工具：就一次 MAINGEAR 简报会起草给 Grace 的邮件回复-1](images/img-09-38d63b.avif)

一开始最让我印象深刻的一点，是我初次设置 Claude Duet 时几乎不需要给它什么指引。我不必自我介绍，不必说明我靠什么谋生，也不必告诉它我可能需要在哪些事上得到帮助。设置完几分钟内，Duet 就拼凑出了对我生活相当准确的理解，连我同时作为全日制计算机专业学生和科技记者这两条相对独立的轨道都分得清。

更让我印象深刻的是，它能在看起来毫不相关的信息之间建立联系，横跨我连接的那些应用。几分钟内，Duet 就读完了我在 Slack 里的对话，与我在 Asana 上未完成的作业做了交叉比对，并找出几件我在工作中答应要做的事。

它还过了一遍我的收件箱，找出几场我还没回复的近期媒体简报会，并注意到其中几场没有进到我的日历里。接着它把所有事情拆成一项项任务，在我点头之后开始处理其中几项。整个过程有多不需要我插手，是最让我印象深刻的地方。

虽然 ChatGPT Dots 也有过几次主动就值得我注意的事情联系我，但我觉得 Anthropic 实现主动性的方式有用得多。那些建议不是全都困在一场对话里，Duet 会自动把它识别出可以帮我的事填进一个专门的任务（Tasks）标签页。它把事情提到我面前时，我不一定非得回应；等我终于有空采纳其中一条建议时，也不必去翻之前的对话。

## Duet 做过最有用的一些东西，并不是我要求的

- ![Claude Duet 的每日工具：链接了一份「为周四 XDA 通话做准备」的预备文档-1](images/img-28-30121e.avif)
- ![Claude Duet 的每日工具：为 XDA Software 通话建议一个定时任务和预备文档-1](images/img-29-a041f9.avif)
- ![Claude Duet 给出周日日程，旁边是打开的「为周一 XDA Software 通话做准备」文档-1](images/img-30-b23ab0.avif)
- ![Claude Duet 的晨间简报：一张课程表，版本历史面板处于打开状态-1](images/img-31-12dae1.avif)
- ![Claude Duet 晨间简报的还原版本：显示第一节课、出门时间备注和天气-1](images/img-32-d9a8ea.avif)
- ![Claude Duet 晨间简报的夜间部分：标出一封 Emaki CMS 的登录验证码和几条 PR 推销邮件-1](images/img-33-5d1cea.avif)
- ![Claude Duet 晨间简报文档：显示卡拉奇的天气和夜间收到的消息-1](images/img-34-5cc981.avif)

Claude Duet 有一个专门的制作（Make）标签页，存放它为你制作的各种产物。这些东西也不一定都是静态的。比如，我让 Duet 给我做了一页晨间简报（Morning Brief），包含我当天的日程概览、天气，以及夜间收到、值得我注意的任何事情。我还让它把这个页面固定住，并设了一个例程，每天早上 6:30 刷新。

这确实有用，但我后来更欣赏 Make 的地方是：我不必总是自己想出要做什么。比如，Duet 发现我每周一都要和团队开例会，而我为准备这场会需要的信息大多散落在我连接的几个应用里。

它主动做了一份文档，详细列出我过去一周发表了什么、还在做什么，以及几件值得在会上提的事。它甚至建议把这变成一个循环任务，这样每周日晚上我都会有一份更新过的文档备好。

过去一年里，我[花了很多时间搭建 AI 驱动的自动化，好让生活的各个方面轻松一点](https://www.xda-developers.com/productivity-improved-when-stopped-treating-ai-as-answer-to-everything/)，所以这里的东西未必有哪样是我自己搭不出来的。但 Duet 让我觉得特别有吸引力的地方在于：它在找出机会，把我日常生活里那些相当琐碎的方面自动化，而这些事我最初压根没想到要去自动化。

## Claude Duet 比我更会往前看

### 我脑子里的待办清单有了竞争对手

![Claude Duet 的每日工具：发现 Rich Talks 与 COAL 实验室的时间冲突，并建议一个更晚的时段-1](images/img-57-de63d3.avif)

Claude Duet 的主动性中，我最喜欢的一个例子，是它发现一场即将到来的工作会议和我的一门课撞了时间。有意思的是，这两者撞车并不是第一次，而尽管我的 ChatGPT Dots 连接日历的时间要长得多，我的 Dot 两次都没有提醒过我。

Duet 不仅提前几天就发现了冲突，还翻了我的日历，找出一个对我可行的替代时间，并准备好一封改期请求，我点一下就能发出。

这听起来也许微不足道，但恰恰是这类事情让我觉得主动型 AI 智能体如此有吸引力。一天里我会在心里记下无数小事要处理，而这些事我最终总会忘掉。有一个能看进我日常生活的 AI 智能体，其好处是：我也不必记得把这些事交给它。

我后来还欣赏 Duet 的另一点是：每天早上醒来都有一条来自它的消息，不管我前一天和它互动了多少。Duet 不只是提醒我即将到来的截止时间，它还会考虑我这一天剩下的安排，建议我实际能在什么时候把事情做完。我让它做晨间简报时，它甚至问我从哪儿通勤去大学、怎么去，好把我要什么时候出门上课算进去。

过去几个月，我从 ChatGPT Dots 收到过不少有用的、未经请求的消息，但我觉得 Duet 问候我、帮我规划一天的方式要稳定得多。

## 它和我的 Claude Code 工作流契合得意外地好

### 条条大路都回到 Claude Code

![Chrome 里的 Claude Duet Make 页面：一个网页提示词输入框，以及晨间简报等近期文档-1](images/img-58-99fd6b.avif)

考虑到我[一天里有那么多时间在用 Claude Code](https://www.xda-developers.com/claude-code-best-productivity-tool-i-installed-this-year-dont-need-to-write-code-to-use-it/)，我很想试验的一件事就是 Duet 与 Anthropic 生态其余部分的整合。除了能直接从 Duet 发起新的 Claude Code 会话，我还能盯着已有的会话、与它们交互，看到哪些需要我注意，而不必在好几个不同界面之间来回切换。只要我启用了远程控制（Remote Control），这也适用于我在终端本地发起的会话。

Duet 还让我为我生活的不同方面建立不同的频道（channel）。这意味着我可以把对话分隔开，而不必把 Claude 对我是谁的了解也分隔开。考虑到我的学业和工作事务经常重叠，后一种做法多少会让拥有一个主动型 AI 助手的意义打折扣。

过去几天我很享受使用 Claude Duet，但我仍然觉得让一个 AI 智能体对我生活有这么多了解这件事相当令人不安。诚然，我用 AI 做的很多事情都是为了做好科技记者这份工作。但有点让人担心的是，一旦你尝到了这种便利，要放弃它就会变得出奇地困难。
