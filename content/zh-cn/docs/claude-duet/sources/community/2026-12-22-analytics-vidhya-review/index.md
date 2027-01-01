---
title: "我实际如何使用 Claude Duet（每周 500 美元额度）"
linkTitle: "Analytics Vidhya 实测"
date: 2026-12-22
originalTitle: "How I'm Actually Using Claude Duet (With $500 in Weekly Credits)"
sourceUrl: "https://www.analyticsvidhya.com/blog/2026/12/claude-duet-review/"
author: "Analytics Vidhya"
publisher: "Analytics Vidhya"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-31
tags: [实测评测, 开放与价格, 模型]
products: [claude-duet]
---

{{< source-info >}}

**收录说明**：直接下载后用 extract.py 抽取全文存档。原文存于本目录的 original.md，网站上不显示，已翻译。文中有两处已过时，正文照录：称 Pro 与 Team Standard 仍使用 Opus 5.5，而 Claude 更新日志 2026-12-21 已写明 Pro 可以选择模型；称 11 月推广额度 12 月 31 日结束，而官方帮助页在 12 月 4 日前后已延至 2027-01-08。

**内容摘要**：数周使用记录与首周额度拆解（约 46.51 美元、回复盯守约占 1%），含 Fable 5.2 与 effort 口径。

**保留理由**：额度消耗结构的一手拆解。

---

[印度最具未来感的 AI 大会回归——更大、更锐、更大胆

- ###### 

  天
:- ###### 

  时
:- ###### 

  分
:- ###### 

  秒](https://www.analyticsvidhya.com/datahacksummit/?utm_source=blog&utm_medium=desktop_flashstrip&utm_campaign=04-May-2026&utm_content=brochure)

[面试准备](https://www.analyticsvidhya.com/blog/category/interview-questions/?ref=category)

[职业](https://www.analyticsvidhya.com/blog/category/career/?ref=category)

[生成式 AI](https://www.analyticsvidhya.com/blog/category/generative-ai/?ref=category)

[提示词工程](https://www.analyticsvidhya.com/blog/category/prompt-engineering/?ref=category)

[ChatGPT](https://www.analyticsvidhya.com/blog/category/chatgpt/?ref=category)

[LLM](https://www.analyticsvidhya.com/blog/category/llms/?ref=category)

[Langchain](https://www.analyticsvidhya.com/blog/category/langchain/?ref=category)

[RAG](https://www.analyticsvidhya.com/blog/category/rag/?ref=category)

[AI 智能体](https://www.analyticsvidhya.com/blog/category/ai-agent/?ref=category)

[机器学习](https://www.analyticsvidhya.com/blog/category/machine-learning/?ref=category)

[深度学习](https://www.analyticsvidhya.com/blog/category/deep-learning/?ref=category)

[生成式 AI 工具](https://www.analyticsvidhya.com/blog/category/ai-tools/?ref=category)

[LLMOps](https://www.analyticsvidhya.com/blog/category/llmops/?ref=category)

[Python](https://www.analyticsvidhya.com/blog/category/python/?ref=category)

[NLP](https://www.analyticsvidhya.com/blog/category/nlp/?ref=category)

[SQL](https://www.analyticsvidhya.com/blog/category/sql/?ref=category)

[AIML 项目](https://www.analyticsvidhya.com/blog/category/project/?ref=category)

我实际如何使用 Claude Duet（每周 500 美元额度）

[![Sree Vamsi](images/img-01-a8434f.webp)](https://www.analyticsvidhya.com/blog/author/sreevamsi/)

[Sree Vamsi](https://www.analyticsvidhya.com/blog/author/sreevamsi/) 
最后更新：
2026 年 12 月 22 日

  10 分钟阅读

大多数 AI 助手会等你打字。Claude Duet 采取更主动的方式（proactive approach）。它从自己的云端计算机（cloud computer）上工作，检查你连接的应用（connected apps），并在有事情需要注意时通知你。我已经用 Duet 好几周了，用它管理跟进事项、监控对话并准备我的晨间简报（morning brief）。我经历中一个有趣的部分是它的每周 500 美元促销额度（promotional credit）。第一周我只用了不到 10%。在本指南中，我会解释 Duet 如何工作、四项你可以交给它的实用工作，以及如何充分利用它的促销额度。

## 目录

- [什么是 Claude Duet？](#h-what-is-claude-duet-nbsp)
- [Claude Duet 的可用性](#h-claude-duet-availability)
- [如何访问 Claude Duet？](#h-how-to-access-claude-duet)
- [使用 Claude Duet 的四种实用方式](#h-four-practical-ways-to-use-claude-duet)
- [如何查看你的 Claude Duet 促销额度](#h-how-to-check-your-claude-duet-promotional-credit)
- [使用 Claude Duet 的四种实用方式](#h-four-practical-ways-to-use-claude-duet-0)
  - [追踪回复与跟进](#h-track-replies-and-follow-ups)
  - [设置指令让它在行动前提问](#h-set-instructions-to-ask-before-acting)
  - [安排每日 AI 新闻简报](#h-schedule-a-daily-ai-news-brief)
  - [查找你的流媒体服务上可看的电影](#h-find-movies-available-on-your-streaming-services)
- [Claude Duet 额度用量：我的首周拆解](#h-claude-duet-credit-usage-my-first-week-breakdown)
- [如何充分利用每周 500 美元额度](#h-how-to-make-the-most-of-500-weekly-credit)
- [隐私、权限与局限](#h-privacy-permissions-and-limitations)
- [Claude Duet 目前还做不到的事](#h-what-claude-duet-can-t-do-yet-nbsp)
- [Claude Duet 与其他 AI 智能体的对比](#h-claude-duet-vs-other-ai-agents)
- [结论](#h-conclusion)

## 什么是 Claude Duet？

Claude Duet 是 Anthropic 的主动型智能体（proactive agent），有自己独立的应用。它于 2026 年 10 月 21 日以预览版推出，并于 12 月 10 日退出研究预览（research preview）。我是在预览期间开始使用的。本指南介绍的是正式发布后的应用。

普通的 Claude 会等你发问。Duet 会主动发起对话，使用的是同一个 Claude，并带着你的记忆（memory）、技能（skills）和已连接应用。它运行在云端属于它自己的计算机上。即使你锁上手机或合上笔记本电脑，工作仍会继续。

![什么是 Claude Duet？](images/img-02-56e87b.png)

如果你用过 [Claude Cowork](https://www.analyticsvidhya.com/blog/2026/03/claude-cowork/)，区别很简单。Cowork 在你盯着的时候工作。Duet 在你离开后仍会继续工作。

## Claude Duet 的可用性

|  |  |
| --- | --- |
| **问题** | **回答** |
| 哪些套餐？ | Pro、Max、Ultra 和 Team。不含 Free。Enterprise 可以申请私有 beta（private beta）。 |
| 哪些应用？ | iPhone、Android、Mac 和网页端。 |
| 额外费用？ | 无。Duet 使用你套餐的正常限额。 |

可用性和资格可能会变化，因此在围绕它们做计划之前，请查看 [Anthropic 的「Claude Duet 入门」页面](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet)。

## 如何访问 Claude Duet？

1. 下载 Claude Duet。它是 App Store 和 Play Store 中的独立应用。网页端和 Mac 应用也可以使用。
2. 用你的 Claude 账号登录。你的记忆、技能和已连接应用会一并带过来。
3. 允许通知并设置免打扰时段（quiet hours）。我的是晚上 11 点到早上 8 点。
4. 连接你日常依赖的应用。对大多数人来说是电子邮件。Anthropic 统计的连接器（connectors）和插件（plugins）超过 15,000 个。
5. 问它能做什么。然后挑第一件要交给它的事。

**示例：**

![如何访问 Claude Duet？](images/img-03-e1645a.jpg)

*Duet 的回答，围绕我实际的一周生成。*

在 Max、Ultra 和大多数 Team Premium 席位（seats）上，你可以切换到 Fable 5.2 并提高努力程度（effort level）。Pro 和 Team Standard 仍使用 Opus 5.5。

## 使用 Claude Duet 的四种实用方式

|  |  |
| --- | --- |
| **位置** | **用途** |
| 全部 | 主聊天，带有一条状态行，显示 Duet 现在正在做什么 |
| 频道（Channels） | 每个项目一个聊天。频道共享记忆。 |
| 任务（Tasks） | 一个共享的待办清单。出现「需要输入（Needs input）」标签表示 Duet 正在等你。 |
| 制作（Make） | 已完成的文档、幻灯片、表格、网页和白板 |

**提示词：频道指令**

要给频道一份明确的说明，把以下内容加到它的指令（Instructions）中。把方括号替换成你的项目细节。

> This channel is for [project]. It’s [one line on what the project is and who it’s for]. The people involved are [names and roles]. The files and threads that matter live in [where].  Tell me when something here needs me: a question waiting on me, a deadline in the next two days, or a thread that’s gone quiet for a day. Don’t message me about anything that can wait for my morning brief. Save finished work in Make and link it in this channel. When you’re not sure, ask before you act.

（译注：意为「这个频道用于 [project]。它是 [用一行说明这个项目是什么、面向谁]。参与其中的人是 [names and roles]。重要的文件和对话串位于 [where]。当这里有事情需要我时告诉我：一个在等我回答的问题、未来两天内的截止日期，或者一个已经安静了一天的对话串。任何可以等到我晨间简报的事都不要通知我。把完成的工作保存到 Make，并在这个频道里给出链接。当你不确定时，行动前先问。」）

## 如何查看你的 Claude Duet 促销额度

1. 打开 Claude Duet。
2. 前往设置，然后是用量。
3. 寻找礼物盒图标。如果有，说明你的账号有这项额度。
4. 记下你的重置时间、用量明细和任何每日上限。

![](images/img-04-b75be8.jpg)

*我周中时的用量页面。*

不是每个账号都有这项额度。没有它时，Duet 就使用你套餐的限额。

## 使用 Claude Duet 的四种实用方式

这四种用法在我的每周日程里赢得了一席之地。每一种都附上我实际使用的原样提示词。

### 追踪回复与跟进

我在 Slack 上给一位同事发了一段录音。他要求多给些时间，说错误已经修好，然后就没了动静。我告诉 Duet 我在等谁，然后发了三个词。

![](images/img-05-ac7b92.jpg)

*真实的聊天截图，姓名已模糊处理。*

它自行选择了从上午 9:35 到晚上 9:35 每小时检查一次。后来，它自己暂停，并在继续之前先来问我。这种每小时一次的节奏属于这次盯守（watch），而不是整个 Duet。

![Claude Duet 上的时钟](images/img-06-b9d80b.png)

|  |
| --- |
| **提示词：完整交接** |
| **它的作用：** 补上你需要的内容、一份供你批准的提醒草稿，以及一个停止日期。 |
| I’m waiting on a reply from [name] in [where: the Slack channel, email thread or DM]. I sent them [what you sent] and I need [the one thing you’re waiting for: a yes, a file, a fix].  Watch for a reply and message me as soon as it lands, with one line on what they said and whether it actually answers me. Check about once an hour during my working day and stay quiet otherwise.  If they reply but don’t answer the real question, tell me that too and draft a short, friendly nudge for me to approve. Don’t send anything yourself. If the reply is urgent, message me even in quiet hours. If nothing has come by [day and time], stop and ask me whether to keep watching.  Reply first with one line: what you’re watching, how often you’ll check, and when you’ll stop.（译注：意为「我正在等 [name] 在 [where：Slack 频道、邮件串或私信] 的回复。我给他们发了 [what you sent]，我需要 [你等待的那件事：一个同意、一个文件或一个修复]。留意回复，一旦收到就马上告诉我，用一行说明他们说了什么，以及是否真的回答了我。在我工作期间大约每小时检查一次，其他时间保持安静。如果他们回复了但没有回答真正的问题，也告诉我，并起草一段简短友好的提醒给我批准。不要自行发送任何内容。如果回复很紧急，即使在免打扰时段也通知我。如果到 [day and time] 还没有消息，就停下来问我是否继续盯守。先回复一行：你在盯什么、多久检查一次、什么时候停止。」） |
| **预期输出：** 一行确认，然后在有消息之前保持安静。 |

### 设置指令让它在行动前提问

一个教程任务需要一条链接和一个二维码。Duet 无法知道二维码应该打开哪条链接。所以它给任务打上「需要输入（Needs input）」标签，并问了一个清楚的问题。

![设置指令让它在行动前先询问 | Claude Duet](images/img-07-367cfe.jpg)

*「需要输入」标签位于 Duet 的问题上方。*

我在聊天里回答了，任务就移到了「待审阅（Ready for review）」，并附上了文件。我宁愿回答一个问题，也不愿重新打印一个错误的二维码。

|  |
| --- |
| **提示词：在每个任务中先问** |
| **它的作用：** 让频道里的每个任务在猜测之前先停下来提问。把它粘贴到频道的指令中。 |
| For everything in this channel: when you’re missing a detail you need, like a link, a number, a name or which version to use, stop and ask me one clear question before you go on. Put your recommended answer first so I can just say yes.  If you have several questions, send them together in one message. If I haven’t answered by the end of the day, park the task. Don’t guess and don’t fill gaps with placeholders. Don’t post, send or share anything outside this chat until I’ve said OK.  When the work is done, mark it ready for review and tell me in one line what you made and where it is.（译注：意为「对这个频道里的所有事情：当你缺少所需的细节时，比如一条链接、一个数字、一个名字或该用哪个版本，在继续之前停下来问我一个清楚的问题。把你推荐的答案放在前面，这样我只要说好就行。如果你有几个问题，把它们放在一条消息里一起发。如果我当天结束前没有回答，就把任务暂时搁置。不要猜，也不要用占位符填补空白。在我说好之前，不要在这个聊天之外发布、发送或分享任何内容。工作完成后，把它标记为待审阅，并用一行告诉我你做了什么、它在哪里。」） |
| **预期输出：** 卡住时只问一个问题，并附上一个你可以接受的建议答案。 |

### 安排每日 AI 新闻简报

这让我每天早上节省大约二十分钟。先问一次问题，告诉 Duet 什么时候做，然后检查它是否出现在「任务（Tasks）」下的「已安排（Scheduled）」里。

|  |
| --- |
| **提示词：第 1 步，先问一次** |
| **它的作用：** 在你安排定时任务之前，先让你看看简报会是什么样。 |
| Most recent funding round for AI companies（译注：意为「AI 公司最近的融资轮」） |
| **预期输出：** 一份列有金额、领投方和每家公司业务的清单。 |

|  |
| --- |
| **提示词：第 2 步，安排它** |
| **它的作用：** 用平实的语言把回答变成一项每日任务。 |
| everyday at 9am give me latest updates on this and business side of AI（译注：意为「每天早上 9 点给我关于这个话题以及 AI 商业方面的最新动态」） |
| **预期输出：** 一项已安排的任务。我的大约在上午 8:50 运行，所以会在 9 点前送到。 |

![](images/img-08-468dfe.jpg)

*我聊天里的两个步骤。*

|  |
| --- |
| **提示词：更精炼的简报** |
| **它的作用：** 加上字数上限、24 小时时间窗、每条一个来源，并且不凑篇幅。 |
| Every weekday at 8:45 in the morning my time, send me a short brief on [your topic, for example AI funding and the business side of AI].  Give me the five most important items from the last 24 hours. For each one: what happened, the amount or number if there is one, who’s behind it, and one line on why it matters to someone who [your job]. Put the one thing I should read in full at the top.  Only use news from the last day, name the source for each item, and skip anything you covered in an earlier brief. Keep the whole brief under 200 words. If it’s a quiet day, say so in one line instead of padding it out.（译注：意为「每个工作日早上我所在时区的 8:45，给我发一份关于 [your topic，例如 AI 融资和 AI 商业方面] 的简短简报。给我过去 24 小时内最重要的五条。每条包括：发生了什么、如果有的话金额或数字是多少、背后是谁，以及用一行说明为什么对 [your job] 的人重要。把最值得我完整阅读的那一条放在最上面。只使用过去一天内的新闻，为每条注明来源，跳过你在之前简报中已经讲过的任何内容。整份简报控制在 200 词以内。如果当天没什么新闻，就用一行说明，不要凑篇幅。」） |
| **预期输出：** 每个工作日早上一条简短消息，或者在平淡的一天只发一行。 |

### 查找你的流媒体服务上可看的电影

最后一个纯粹是好玩。我像问朋友一样问了它。

![](images/img-09-9c7b37.jpg)

*它选了 Netflix 原创，因为这些在印度可以流媒体播放。*

|  |
| --- |
| **提示词：任何服务、任何国家** |
| **它的作用：** 只推荐你今晚确实能流媒体观看的电影。 |
| Suggest five [genre] films I can stream tonight on [service] in [country]. Only pick films that are on that service where I live right now. If you can’t confirm one is, leave it out. Skip anything I’ve told you I’ve already seen.  For each one, give the year, the running time and one line on why it’s worth watching, with no spoilers. Tell me which one to start with and why.（译注：意为「推荐五部我今晚可以在 [country] 的 [service] 上流媒体观看的 [genre] 电影。只挑我现在居住的地方该服务上有的电影。如果你无法确认某部有，就不要列它。跳过任何我告诉过你已经看过的。每一部给出年份、片长，以及一行说明为什么值得看，不要剧透。告诉我先看哪一部以及为什么。」） |
| **预期输出：** 五部电影，各附年份、片长和一句无剧透的说明。 |

## Claude Duet 额度用量：我的首周拆解

这是我的第一周，周中在用量页面查看的结果。

![](images/img-10-f82b6d.png)

46.51 美元里大部分是普通聊天。一次完整的回复盯守花了这周额度的约 1%。有了这项促销额度，风险不是花超。而是大部分都没用掉。

## 如何充分利用每周 500 美元额度

这些规则来自 [Anthropic 的 12 月优惠页面](https://support.claude.com/en/articles/18709048-claude-duet-promotional-credit-december-offer)：

|  |  |
| --- | --- |
| **规则** | **详情** |
| 金额与日期 | 每周 500 美元，2026 年 12 月 10 日至 2027 年 1 月 8 日晚上 11:59（PT） |
| 结转 | 无。未使用的额度在每周重置时过期。 |
| 每日上限 | 部分账号每 24 小时限制为 75 美元 |
| 不包含 | Cowork、Duet 启动的 Claude Code 会话、快速模式（fast mode），以及 Pro 和 Team Standard 上的 Fable 5.2 |

拿到较早的 11 月优惠的账号继续保留那一项，它在 12 月 31 日结束。每日上限决定了策略。按每 24 小时 75 美元算，花完 500 美元需要七天。如果等到最后两天，你最多只能用掉 150 美元。

所以我分两层运行：整周都跑便宜的盯守，另外每天做一项更大的工作。

![](images/img-11-5f0b57.png)

|  |
| --- |
| **提示词：规划本周额度** |
| **它的作用：** 检查你的余额和上限，提议三次盯守，然后规划每天一项更大的工作。在重置后的早上发给它。 |
| Help me plan this week’s Claude Duet credit so none of it goes to waste. First tell me how much is left, when it resets, and whether my account has the $75-per-24-hours limit.  Look at my calendar, email and Slack for this week. Suggest three things you could keep an eye on all week, like replies I’m waiting for or deadlines that could slip, and set them up as watches once I say yes.  Then suggest one bigger piece of work for each day until the reset that would save me real time, like a research report, a slide deck or a sheet I keep putting off. Spread them so the credit is used before the reset. Put them in a short list, one per day, say what you’d need from me for each one, and don’t start anything big until I say yes.（译注：意为「帮我规划本周的 Claude Duet 额度，别让它浪费掉。先告诉我还剩多少、什么时候重置，以及我的账号是否有每 24 小时 75 美元的上限。查看我本周的日历、电子邮件和 Slack。建议三件你可以整周留意的事，比如我在等的回复或可能拖延的截止日期，在我同意后把它们设为盯守。然后为重置前的每一天建议一项更大的工作，能真正为我节省时间，比如一份研究报告、一份幻灯片或一张我一直拖着没做的表格。把它们分散安排，让额度在重置前用掉。放进一份简短清单，每天一项，说明每一项需要我提供什么，在我说同意之前不要开始任何大工作。」） |
| **预期输出：** 你剩余的额度和重置时间、三项待批准的盯守，以及一份逐日清单。在你说同意之前，不会开始任何大工作。 |

|  |
| --- |
| **提示词：在 Make 中做一份研究报告** |
| **它的作用：** 一项现成的更大工作，一周中任何一天都能用。 |
| Research [topic] for me and turn it into a document in Make.  I need it for [what you’ll use it for, and who will read it]. Cover [the three questions you want answered]. Use sources from the last [time frame] and link each claim to where you found it.  Keep it to about two pages. Start with a five-line summary I could read in a minute, then the detail. Flag anything you couldn’t verify. If you find something that changes the question I asked, tell me at the top. Message me when it’s ready for review.（译注：意为「为我研究 [topic]，并在 Make 中把它做成一份文档。我需要它用于 [what you’ll use it for, and who will read it]。涵盖 [the three questions you want answered]。使用过去 [time frame] 内的来源，并把每条说法链接到你找到它的地方。控制在两页左右。先给我一份一分钟内能读完的五行摘要，然后写细节。标出任何你无法核实的内容。如果你发现会改变我所问问题的内容，在最上面告诉我。准备好审阅时通知我。」） |
| **预期输出：** Make 中一份两页、带来源的文档，顶部有五行摘要。 |

当额度用完时，Duet 使用你套餐的限额。像简报这样的后台工作计入每周限额，而不是五小时限额。

## 隐私、权限与局限

Duet 会自行处理低风险步骤，比如保存草稿。会产生后果的操作，比如发送邮件或付款，会等待一张审批卡（approval card）。有少数操作即使你批准也仍会被阻止。

![](images/img-12-689d9b.png)

![](images/img-13-822fdf.png)

*一张真实的审批卡，Duet 的选择标为「推荐（Recommended）」。*

规则（Rules）让例行步骤跳过审批卡。在设置中的规则里设置它们，或者在聊天里说一次。付款仍然每次都会询问。

|  |
| --- |
| **提示词：一条长期规则** |
| **它的作用：** 设定一个 Duet 此后一直适用的限制。 |
| Never book meetings before 9 in the morning.（译注：意为「绝不在早上 9 点之前预订会议。」） |
| **预期输出：** Duet 确认这条规则，并不再提议清晨的时段。 |

- **浏览器。** 在没有插件的网站上，Duet 使用它自己的浏览器。你可以在某个步骤（例如登录）时接管。当你交还控制权后，Duet 可以读取页面，所以请先清空敏感字段。

- **密码。** 你设备上的安全表单会把它们发送到网站。它们永远不会进入聊天。

- **记忆。** 两个开关控制 Duet 记住和搜索什么。设置里还可以暂停已安排的任务、断开插件或重置记忆。

要连接金融应用？[我关于把 demat account 连接到 Claude 的指南](https://www.analyticsvidhya.com/blog/2026/11/connect-demat-account-claude-stocks/) 介绍了该分享什么、该保留什么隐私。

## **Claude Duet 目前还做不到的事**

- 它可能漏掉紧急事项。账号检查每隔几小时运行一次，所以紧急的事可能要等。
- 它可能误读一个对话串。它可能把意思或紧迫程度弄错。批准前请阅读每张卡片。
- 它不能给人打电话或发短信。经过你批准，它可以从已连接账号发送电子邮件。
- Slack 功能有限。Duet 中有些 Slack 功能还不能用。
- 有些操作会被阻止。交易、在账户之间转移资金以及使用别人的账户。

我会放心把电子邮件交给它吗？我让它起草，发送按钮留给我自己按。要在工作中推广智能体？[我们评估企业级 AI 智能体的指南](https://www.analyticsvidhya.com/blog/2026/11/how-to-evaluate-ai-agents-for-enterprise/) 介绍了如何测试它们。

## Claude Duet 与其他 AI 智能体的对比

|  |  |  |  |
| --- | --- | --- | --- |
|  | **Claude Duet** | **ChatGPT Dots** | **Grok Bot** |
| 运行位置 | 自己的应用和网页端 | ChatGPT 内部 | 自己的应用，外加 X Chat |
| 默认的主动行为 | 晨间简报、每隔几小时检查 | 只读的主动研究 | 主机器人会主动联系并提供帮助 |
| 每人拥有的智能体 | 一个 | 一个 | 多个有名字的机器人 |
| 付款 | 总是询问，即使有规则 | 审批规则 | 保存的卡可以在不询问的情况下付款 |
| 最便宜的套餐 | Claude Pro，每月 20 美元 | ChatGPT Plus | X Premium，每月 30 美元 |
| 最适合 | 已经在用 Claude 的人 | 生活在 ChatGPT 里的人 | 想要每个任务一个机器人的团队 |

## **结论**

Claude Duet 适合任何在电子邮件、Slack 和会议之间来回周旋、跟丢跟进事项的人。它的价值不在于回答问题。而在于你离开时它承担的工作。这周从小处开始。设置一次回复盯守、安排一份晨间简报，再加一条长期规则。然后每天交给它一项更大的工作。上面的四项工作就是起点。

[![Sree Vamsi](images/img-01-a8434f.webp)](https://www.analyticsvidhya.com/blog/author/sreevamsi/)

[Sree Vamsi](https://www.analyticsvidhya.com/blog/author/sreevamsi/)

嗨，我是 Sree Vamsi，一名热情的数据科学爱好者，目前在 Analytics Vidhya 工作。我的数据科学之旅始于从复杂数据中发掘洞见的好奇心，后来发展为构建端到端的生成式 AI 应用、RAG 流水线（RAG pipelines）、智能体 AI 工作流（agentic AI workflows）和多智能体系统（multi-agent systems），以解决现实世界的业务问题。

[AI 智能体](https://www.analyticsvidhya.com/blog/category/ai-agent/)[初学者](https://www.analyticsvidhya.com/blog/category/beginner/)[生成式 AI](https://www.analyticsvidhya.com/blog/category/generative-ai/)[生成式 AI 应用](https://www.analyticsvidhya.com/blog/category/generative-ai-application/)

#### 登录以继续阅读并享用专家精选内容。

## 免费课程

[![生成式 AI](images/img-14-9a5783.webp)

0

#### 工作中的 AI 生产力：提问、委派、构建

用 AI 更聪明地工作，从你的第一个提示词到你自己的自定义智能体。](https://www.analyticsvidhya.com/courses/ai-productivity-at-work-ask-delegate-build/?utm_source=blog&utm_medium=free_course_recommendation)

[![生成式 AI](images/img-14-9a5783.webp)

0

#### 前沿部署工程师：把 AI 从试点带到生产

了解前沿部署工程师如何把 AI 从试点带到生产。](https://www.analyticsvidhya.com/courses/the-forward-deployed-engineer-taking-ai-from-pilot-to-production/?utm_source=blog&utm_medium=free_course_recommendation)

[![生成式 AI](images/img-14-9a5783.webp)

0

#### 为什么 AI 需要人在回路中

了解何时以及如何在你的 AI 工作流中保留人类。](https://www.analyticsvidhya.com/courses/why-ai-needs-a-human-in-the-loop/?utm_source=blog&utm_medium=free_course_recommendation)

[![生成式 AI](images/img-14-9a5783.webp)

0

#### 别再手动做了：你应该交给 Cowork 的任务

使用 Cowork AI 自动化真实的企业任务。](https://www.analyticsvidhya.com/courses/stop-doing-it-manually-tasks-you-should-hand-to-cowork/?utm_source=blog&utm_medium=free_course_recommendation)

[![生成式 AI](images/img-15-b6ea1d.webp)

0

#### Claude Code 精通：AI 增强的软件工程

免费使用 Claude Code 掌握 AI 增强的软件工程。](https://www.analyticsvidhya.com/courses/claude-code-mastery-ai-augmented-software-engineering/?utm_source=blog&utm_medium=free_course_recommendation)

#### 推荐文章

- [GPT-4 对比 Llama 3.1——哪个模型更好？](https://www.analyticsvidhya.com/blog/2024/08/gpt-4-vs-llama-3-1/)
- [Llama-3.1-Storm-8B：8B 的 LLM 强者，超越……](https://www.analyticsvidhya.com/blog/2024/08/llama-3-1-storm-8b/)
- [构建智能体 RAG 系统的全面指南……](https://www.analyticsvidhya.com/blog/2024/07/building-agentic-rag-systems-with-langgraph/)
- [2026 年十大机器学习算法](https://www.analyticsvidhya.com/blog/2017/09/common-machine-learning-algorithms/)
- [测试数据科学家基础知识的 45 个问题……](https://www.analyticsvidhya.com/blog/2017/01/must-know-questions-deep-learning/)
- [90+ 道 Python 面试题及答案（202…）](https://www.analyticsvidhya.com/blog/2022/07/python-coding-interview-questions-for-freshers/)
- [免费访问 ChatGPT 的 8 种简单方法](https://www.analyticsvidhya.com/blog/2023/12/chatgpt-4-for-free/)
- [提示词工程：定义、示例、技巧……](https://www.analyticsvidhya.com/blog/2023/06/what-is-prompt-engineering/)
- [什么是 LangChain？](https://www.analyticsvidhya.com/blog/2024/06/langchain-guide/)
- [什么是检索增强生成（RAG）？](https://www.analyticsvidhya.com/blog/2023/09/retrieval-augmented-generation-rag-in-ai/)

### 读者回复

[取消回复](/blog/2026/12/claude-duet-review/#respond)

[## 成为作者

分享洞见，放大你的声音，激励数据社区。](https://www.analyticsvidhya.com/become-an-author)
[- 触达全球受众
- 与世界分享你的专业知识
- 打造你的品牌与受众

- 加入蓬勃发展的 AI 社区
- 提升你的 AI 水平
- 扩大你在生成式 AI 领域的影响力](https://www.analyticsvidhya.com/become-an-author)

[![图片](images/img-16-d0b156.webp)](https://www.analyticsvidhya.com/become-an-author)

## 旗舰项目

[GenAI Pinnacle 项目](https://www.analyticsvidhya.com/genaipinnacle/?ref=footer)|
[GenAI Pinnacle Plus 项目](https://www.analyticsvidhya.com/pinnacleplus/?ref=blogflashstripfooter)|
[AI/ML BlackBelt 项目](https://www.analyticsvidhya.com/bbplus?ref=footer)|
[智能体 AI 先锋项目](https://www.analyticsvidhya.com/agenticaipioneer?ref=footer)

## 免费课程

[生成式 AI](https://www.analyticsvidhya.com/courses/genai-a-way-of-life/?ref=footer)|
[DeepSeek](https://www.analyticsvidhya.com/courses/getting-started-with-deepseek/?ref=footer)|
[OpenAI Agent SDK](https://www.analyticsvidhya.com/courses/demystifying-openai-agents-sdk/?ref=footer)|
[使用提示词工程的 LLM 应用](https://www.analyticsvidhya.com/courses/building-llm-applications-using-prompt-engineering-free/?ref=footer)|
[从零开始学 DeepSeek](https://www.analyticsvidhya.com/courses/deepseek-from-scratch/?ref=footer)|
[Stability.AI](https://www.analyticsvidhya.com/courses/exploring-stability-ai/?ref=footer)|
[SSM 与 MAMBA](https://www.analyticsvidhya.com/courses/building-smarter-llms-with-mamba-and-state-space-model/?ref=footer)|
[使用 LlamaIndex 的 RAG 系统](https://www.analyticsvidhya.com/courses/building-first-rag-systems-using-llamaindex/?ref=footer)|
[为代码构建 LLM](https://www.analyticsvidhya.com/courses/building-large-language-models-for-code/?ref=footer)|
[Python](https://www.analyticsvidhya.com/courses/introduction-to-data-science/?ref=footer)|
[Microsoft Excel](https://www.analyticsvidhya.com/courses/microsoft-excel-formulas-functions/?ref=footer)|
[机器学习](https://www.analyticsvidhya.com/courses/Machine-Learning-Certification-Course-for-Beginners/?ref=footer)|
[深度学习](https://www.analyticsvidhya.com/courses/getting-started-with-deep-learning/?ref=footer)|
[精通多模态 RAG](https://www.analyticsvidhya.com/courses/mastering-multimodal-rag-and-embeddings-with-amazon-nova-and-bedrock/?ref=footer)|
[Transformer 模型简介](https://www.analyticsvidhya.com/courses/introduction-to-transformers-and-attention-mechanisms/?ref=footer)|
[Bagging 与 Boosting](https://www.analyticsvidhya.com/courses/bagging-boosting-ML-Algorithms/?ref=footer)|
[贷款预测](https://www.analyticsvidhya.com/courses/loan-prediction-practice-problem-using-python/?ref=footer)|
[时间序列预测](https://www.analyticsvidhya.com/courses/creating-time-series-forecast-using-python/?ref=footer)|
[Tableau](https://www.analyticsvidhya.com/courses/tableau-for-beginners/?ref=footer)|
[商业分析](https://www.analyticsvidhya.com/courses/introduction-to-analytics/?ref=footer)|
[在 Windsurf 中进行氛围编程（Vibe Coding）](https://www.analyticsvidhya.com/courses/guide-to-vibe-coding-in-windsurf/?ref=footer)|
[使用 FastAPI 部署模型](https://www.analyticsvidhya.com/courses/model-deployment-using-fastapi/?ref=footer)|
[构建数据分析 AI 智能体](https://www.analyticsvidhya.com/courses/building-data-analyst-AI-agent/?ref=footer)|
[OpenAI o3-mini 入门](https://www.analyticsvidhya.com/courses/getting-started-with-openai-o3-mini/?ref=footer)|
[Transformer 与注意力机制简介](https://www.analyticsvidhya.com/courses/introduction-to-transformers-and-attention-mechanisms/?ref=footer)

## 热门分类

[AI 智能体](https://www.analyticsvidhya.com/blog/category/ai-agent/?ref=footer)|
[生成式 AI](https://www.analyticsvidhya.com/blog/category/generative-ai/?ref=footer)|
[提示词工程](https://www.analyticsvidhya.com/blog/category/prompt-engineering/?ref=footer)|
[生成式 AI 应用](https://www.analyticsvidhya.com/blog/category/generative-ai-application/?ref=footer)|
[新闻](https://news.google.com/publications/CAAqBwgKMJiWzAswyLHjAw?hl=en-IN&gl=IN&ceid=IN%3Aen)|
[技术指南](https://www.analyticsvidhya.com/blog/category/guide/?ref=footer)|
[AI 工具](https://www.analyticsvidhya.com/blog/category/ai-tools/?ref=footer)|
[面试准备](https://www.analyticsvidhya.com/blog/category/interview-questions/?ref=footer)|
[研究论文](https://www.analyticsvidhya.com/blog/category/research-paper/?ref=footer)|
[成功案例](https://www.analyticsvidhya.com/blog/category/success-story/?ref=footer)|
[测验](https://www.analyticsvidhya.com/blog/category/quiz/?ref=footer)|
[用例](https://www.analyticsvidhya.com/blog/category/use-cases/?ref=footer)|
[清单文章](https://www.analyticsvidhya.com/blog/category/listicle/?ref=footer)

## 生成式 AI 工具与技术

[GAN](https://www.analyticsvidhya.com/blog/2021/10/an-end-to-end-introduction-to-generative-adversarial-networksgans/?ref=footer)|
[VAE](https://www.analyticsvidhya.com/blog/2023/07/an-overview-of-variational-autoencoders/?ref=footer)|
[Transformer](https://www.analyticsvidhya.com/blog/2019/06/understanding-transformers-nlp-state-of-the-art-models?ref=footer)|
[StyleGAN](https://www.analyticsvidhya.com/blog/2021/05/stylegan-explained-in-less-than-five-minutes/?ref=footer)|
[Pix2Pix](https://www.analyticsvidhya.com/blog/2023/10/pix2pix-unleashed-transforming-images-with-creative-superpower?ref=footer)|
[自编码器](https://www.analyticsvidhya.com/blog/2021/06/autoencoders-a-gentle-introduction?ref=footer)|
[GPT](https://www.analyticsvidhya.com/blog/2022/10/generative-pre-training-gpt-for-natural-language-understanding/?ref=footer)|
[BERT](https://www.analyticsvidhya.com/blog/2022/11/comprehensive-guide-to-bert/?ref=footer)|
[Word2Vec](https://www.analyticsvidhya.com/blog/2021/07/word2vec-for-word-embeddings-a-beginners-guide/?ref=footer)|
[LSTM](https://www.analyticsvidhya.com/blog/2021/03/introduction-to-long-short-term-memory-lstm?ref=footer)|
[注意力机制](https://www.analyticsvidhya.com/blog/2019/11/comprehensive-guide-attention-mechanism-deep-learning/?ref=footer)|
[扩散模型](https://www.analyticsvidhya.com/blog/2024/09/what-are-diffusion-models/?ref=footer)|
[LLM](https://www.analyticsvidhya.com/blog/2023/03/an-introduction-to-large-language-models-llms/?ref=footer)|
[SLM](https://www.analyticsvidhya.com/blog/2024/05/what-are-small-language-models-slms/?ref=footer)|
[编码器-解码器模型](https://www.analyticsvidhya.com/blog/2023/10/advanced-encoders-and-decoders-in-generative-ai/?ref=footer)|
[提示词工程](https://www.analyticsvidhya.com/blog/2023/06/what-is-prompt-engineering/?ref=footer)|
[LangChain](https://www.analyticsvidhya.com/blog/2024/06/langchain-guide/?ref=footer)|
[LlamaIndex](https://www.analyticsvidhya.com/blog/2023/10/rag-pipeline-with-the-llama-index/?ref=footer)|
[RAG](https://www.analyticsvidhya.com/blog/2023/09/retrieval-augmented-generation-rag-in-ai/?ref=footer)|
[微调](https://www.analyticsvidhya.com/blog/2023/08/fine-tuning-large-language-models/?ref=footer)|
[LangChain AI 智能体](https://www.analyticsvidhya.com/blog/2024/07/langchains-agent-framework/?ref=footer)|
[多模态模型](https://www.analyticsvidhya.com/blog/2023/12/what-are-multimodal-models/?ref=footer)|
[RNN](https://www.analyticsvidhya.com/blog/2022/03/a-brief-overview-of-recurrent-neural-networks-rnn/?ref=footer)|
[DCGAN](https://www.analyticsvidhya.com/blog/2021/07/deep-convolutional-generative-adversarial-network-dcgan-for-beginners/?ref=footer)|
[ProGAN](https://www.analyticsvidhya.com/blog/2021/05/progressive-growing-gan-progan/?ref=footer)|
[文生图模型](https://www.analyticsvidhya.com/blog/2024/02/llm-driven-text-to-image-with-diffusiongpt/?ref=footer)|
[DDPM](https://www.analyticsvidhya.com/blog/2024/08/different-components-of-diffusion-models/?ref=footer)|
[文档问答](https://www.analyticsvidhya.com/blog/2024/04/a-hands-on-guide-to-creating-a-pdf-based-qa-assistant-with-llama-and-llamaindex/?ref=footer)|
[Imagen](https://www.analyticsvidhya.com/blog/2024/09/google-imagen-3/?ref=footer)|
[T5（文本到文本迁移 Transformer）](https://www.analyticsvidhya.com/blog/2024/05/text-summarization-using-googles-t5-base/?ref=footer)|
[Seq2seq 模型](https://www.analyticsvidhya.com/blog/2020/08/a-simple-introduction-to-sequence-to-sequence-models/?ref=footer)|
[WaveNet](https://www.analyticsvidhya.com/blog/2020/01/how-to-perform-automatic-music-generation/?ref=footer)|
[注意力就是你所需要的一切（Transformer 架构）](https://www.analyticsvidhya.com/blog/2019/11/comprehensive-guide-attention-mechanism-deep-learning/?ref=footer) |
[WindSurf](https://www.analyticsvidhya.com/blog/2024/11/windsurf-editor/?ref=footer)|
[Cursor](https://www.analyticsvidhya.com/blog/2025/03/vibe-coding-with-cursor-ai/?ref=footer)

## 热门生成式 AI 模型

[Llama 4](https://www.analyticsvidhya.com/blog/2025/04/meta-llama-4/?ref=footer)|
[Llama 3.1](https://www.analyticsvidhya.com/blog/2024/07/meta-llama-3-1/?ref=footer)|
[GPT 4.5](https://www.analyticsvidhya.com/blog/2025/02/openai-gpt-4-5/?ref=footer)|
[GPT 4.1](https://www.analyticsvidhya.com/blog/2025/04/open-ai-gpt-4-1/?ref=footer)|
[GPT 4o](https://www.analyticsvidhya.com/blog/2025/03/updated-gpt-4o/?ref=footer)|
[o3-mini](https://www.analyticsvidhya.com/blog/2025/02/openai-o3-mini/?ref=footer)|
[Sora](https://www.analyticsvidhya.com/blog/2024/12/openai-sora/?ref=footer)|
[DeepSeek R1](https://www.analyticsvidhya.com/blog/2025/01/deepseek-r1/?ref=footer)|
[DeepSeek V3](https://www.analyticsvidhya.com/blog/2025/01/ai-application-with-deepseek-v3/?ref=footer)|
[Janus Pro](https://www.analyticsvidhya.com/blog/2025/01/deepseek-janus-pro-7b/?ref=footer)|
[Veo 2](https://www.analyticsvidhya.com/blog/2024/12/googles-veo-2/?ref=footer)|
[Gemini 2.5 Pro](https://www.analyticsvidhya.com/blog/2025/03/gemini-2-5-pro-experimental/?ref=footer)|
[Gemini 2.0](https://www.analyticsvidhya.com/blog/2025/02/gemini-2-0-everything-you-need-to-know-about-googles-latest-llms/?ref=footer)|
[Gemma 3](https://www.analyticsvidhya.com/blog/2025/03/gemma-3/?ref=footer)|
[Claude Sonnet 3.7](https://www.analyticsvidhya.com/blog/2025/02/claude-sonnet-3-7/?ref=footer)|
[Claude 3.5 Sonnet](https://www.analyticsvidhya.com/blog/2024/06/claude-3-5-sonnet/?ref=footer)|
[Phi 4](https://www.analyticsvidhya.com/blog/2025/02/microsoft-phi-4-multimodal/?ref=footer)|
[Phi 3.5](https://www.analyticsvidhya.com/blog/2024/09/phi-3-5-slms/?ref=footer)|
[Mistral Small 3.1](https://www.analyticsvidhya.com/blog/2025/03/mistral-small-3-1/?ref=footer)|
[Mistral NeMo](https://www.analyticsvidhya.com/blog/2024/08/mistral-nemo/?ref=footer)|
[Mistral-7b](https://www.analyticsvidhya.com/blog/2024/01/making-the-most-of-mistral-7b-with-finetuning/?ref=footer)|
[Bedrock](https://www.analyticsvidhya.com/blog/2024/02/building-end-to-end-generative-ai-models-with-aws-bedrock/?ref=footer)|
[Vertex AI](https://www.analyticsvidhya.com/blog/2024/02/build-deploy-and-manage-ml-models-with-google-vertex-ai/?ref=footer)|
[Qwen QwQ 32B](https://www.analyticsvidhya.com/blog/2025/03/qwens-qwq-32b/?ref=footer)|
[Qwen 2](https://www.analyticsvidhya.com/blog/2024/06/qwen2/?ref=footer)|
[Qwen 2.5 VL](https://www.analyticsvidhya.com/blog/2025/01/qwen2-5-vl-vision-model/?ref=footer)|
[Qwen Chat](https://www.analyticsvidhya.com/blog/2025/03/qwen-chat/?ref=footer)|
[Grok 3](https://www.analyticsvidhya.com/blog/2025/02/grok-3/?ref=footer)

## AI 开发框架

[n8n](https://www.analyticsvidhya.com/blog/2025/03/content-creator-agent-with-n8n/?ref=footer)|
[LangChain](https://www.analyticsvidhya.com/blog/2024/06/langchain-guide/?ref=footer)|
[Agent SDK](https://www.analyticsvidhya.com/blog/2025/03/open-ai-responses-api/?ref=footer)|
[Google 的 A2A](https://www.analyticsvidhya.com/blog/2025/04/agent-to-agent-protocol/?ref=footer)|
[SmolAgents](https://www.analyticsvidhya.com/blog/2025/01/smolagents/?ref=footer)|
[LangGraph](https://www.analyticsvidhya.com/blog/2024/07/langgraph-revolutionizing-ai-agent/?ref=footer)|
[CrewAI](https://www.analyticsvidhya.com/blog/2024/01/building-collaborative-ai-agents-with-crewai/?ref=footer)|
[Agno](https://www.analyticsvidhya.com/blog/2025/03/agno-framework/?ref=footer)|
[LangFlow](https://www.analyticsvidhya.com/blog/2023/06/langflow-ui-for-langchain-to-develop-applications-with-llms/?ref=footer)|
[AutoGen](https://www.analyticsvidhya.com/blog/2023/11/launching-into-autogen-exploring-the-basics-of-a-multi-agent-framework/?ref=footer)|
[LlamaIndex](https://www.analyticsvidhya.com/blog/2024/08/implementing-ai-agents-using-llamaindex/?ref=footer)|
[Swarm](https://www.analyticsvidhya.com/blog/2024/12/managing-multi-agent-systems-with-openai-swarm/?ref=footer)|
[AutoGPT](https://www.analyticsvidhya.com/blog/2023/05/learn-everything-about-autogpt/?ref=footer)

## 数据科学工具与技术

[Python](https://www.analyticsvidhya.com/blog/2016/01/complete-tutorial-learn-data-science-python-scratch-2/?ref=footer)|
[R](https://www.analyticsvidhya.com/blog/2016/02/complete-tutorial-learn-data-science-scratch/?ref=footer)|
[SQL](https://www.analyticsvidhya.com/blog/2022/01/learning-sql-from-basics-to-advance/?ref=footer)|
[Jupyter Notebook](https://www.analyticsvidhya.com/blog/2018/05/starters-guide-jupyter-notebook/?ref=footer)|
[TensorFlow](https://www.analyticsvidhya.com/blog/2021/11/tensorflow-for-beginners-with-examples-and-python-implementation/?ref=footer)|
[Scikit-learn](https://www.analyticsvidhya.com/blog/2021/08/complete-guide-on-how-to-learn-scikit-learn-for-data-science/?ref=footer)|
[PyTorch](https://www.analyticsvidhya.com/blog/2018/02/pytorch-tutorial/?ref=footer)|
[Tableau](https://www.analyticsvidhya.com/blog/2021/09/a-complete-guide-to-tableau-for-beginners-in-data-visualization/?ref=footer)|
[Apache Spark](https://www.analyticsvidhya.com/blog/2022/08/introduction-to-on-apache-spark-and-its-datasets/?ref=footer)|
[Matplotlib](https://www.analyticsvidhya.com/blog/2021/10/introduction-to-matplotlib-using-python-for-beginners/?ref=footer)|
[Seaborn](https://www.analyticsvidhya.com/blog/2021/02/a-beginners-guide-to-seaborn-the-simplest-way-to-learn/?ref=footer)|
[Pandas](https://www.analyticsvidhya.com/blog/2021/03/pandas-functions-for-data-analysis-and-manipulation/?ref=footer)|
[Hadoop](https://www.analyticsvidhya.com/blog/2022/05/an-introduction-to-hadoop-ecosystem-for-big-data/?ref=footer)|
[Docker](https://www.analyticsvidhya.com/blog/2021/10/end-to-end-guide-to-docker-for-aspiring-data-engineers/?ref=footer)|
[Git](https://www.analyticsvidhya.com/blog/2021/09/git-and-github-tutorial-for-beginners/?ref=footer)|
[Keras](https://www.analyticsvidhya.com/blog/2016/10/tutorial-optimizing-neural-networks-using-keras-with-image-recognition-case-study/?ref=footer)|
[Apache Kafka](https://www.analyticsvidhya.com/blog/2022/12/introduction-to-apache-kafka-fundamentals-and-working/?ref=footer)|
[AWS](https://www.analyticsvidhya.com/blog/2020/09/what-is-aws-amazon-web-services-data-science/?ref=footer)|
[NLP](https://www.analyticsvidhya.com/blog/2017/01/ultimate-guide-to-understand-implement-natural-language-processing-codes-in-python/?ref=footer)|
[随机森林](https://www.analyticsvidhya.com/blog/2021/06/understanding-random-forest/?ref=footer)|
[计算机视觉](https://www.analyticsvidhya.com/blog/2020/01/computer-vision-learning-path/?ref=footer)|
[数据可视化](https://www.analyticsvidhya.com/blog/2021/04/a-complete-beginners-guide-to-data-visualization/?ref=footer)|
[数据探索](https://www.analyticsvidhya.com/blog/2016/01/guide-data-exploration/?ref=footer)|
[大数据](https://www.analyticsvidhya.com/blog/2021/05/what-is-big-data-introduction-uses-and-applications/?ref=footer)|
[常见机器学习算法](https://www.analyticsvidhya.com/blog/2017/09/common-machine-learning-algorithms/?ref=footer)|
[机器学习](https://www.analyticsvidhya.com/blog/category/Machine-Learning/?ref=footer)|
[Google 数据科学智能体](https://www.analyticsvidhya.com/blog/2025/03/gemini-data-science-agent/?ref=footer)

![Av 白色标志](images/img-17-fc73bb.png)

## 免费继续你的学习

[忘记密码？](https://id.analyticsvidhya.com/auth/password/reset/?utm_source=newhomepage)

我接受 [条款与条件](/terms)

通过 WhatsApp 接收更新

![Av 白色标志](images/img-17-fc73bb.png)

## 输入电子邮件地址以继续

电子邮件地址

![Av 白色标志](images/img-17-fc73bb.png)

## 输入发送到……的 OTP

编辑

OTP 错误。

### 输入 OTP

重新发送 OTP

在 45 秒后重新发送 OTP

[![弹窗横幅](images/img-18-2d5e17.webp)](https://www.analyticsvidhya.com/datahacksummit/?utm_source=web_property&utm_medium=desktop_popup&utm_campaign=06-May-2026%7C%7CDHS&utm_content=explore)

[![AI 弹窗横幅](images/img-18-2d5e17.webp)](https://www.analyticsvidhya.com/datahacksummit/?utm_source=web_property&utm_medium=desktop_popup&utm_campaign=06-May-2026%7C%7CDHS&utm_content=explore)
