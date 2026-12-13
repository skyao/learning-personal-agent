---
title: "工作有了新节奏：Claude Duet"
linkTitle: "工作的新节奏"
date: 2026-12-10
originalTitle: "Work has a new rhythm with Claude Duet"
sourceUrl: "https://claude.com/resources/articles/claude-duet-waitlist-lifted"
author: "未署名"
publisher: "Anthropic"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-10
tags: [发布, 开放与价格, 功能更新, 交互渠道]
products: [claude-duet]
---

{{< source-info >}}

**收录说明**：直接下载后用仓库脚本 extract.py 抽取；删去应用图标、「Get the app」链接、分类与阅读时长信息栏和文末相关文章推荐，客户引语配图与公司标志已下载到 images/。原文全文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：Anthropic 宣布 Claude Duet 于 2026-12-10 退出研究预览，在 150 多个国家向 Pro、Max、Ultra 和 Team 套餐开放、无候补名单，EEA、英国和瑞士为下一步，Enterprise 可申请私有 beta；可用渠道为 iOS、Android、Mac 和网页。它默认运行 Claude Opus 5.5，有云端自己的计算机和浏览器，每天早上发简报，可连接 Claude Marketplace 中 15,000 多个连接器和插件，Mac 上可选择开启 computer use 或给它所选文件的只读访问。研究预览后的四点改进是完成更多工作、更少打扰、与其它 Claude 产品更深整合、更可见：邮件、日历和文档类工作开始前询问的次数减少约三分之一，可设长期规则，可从应用内启动项目或 Claude Code 会话并给其发消息，可观看并接管其浏览器（符合条件的国家可用 1Password 登录），任务统一在 Tasks 标签页。用量与 Claude、Claude Code 共用同一套餐限额，复杂任务消耗更多；文末预告 12 月 17 日 11 AM PT 的直播演示。

**保留理由**：退出研究预览的官方发布文，首次集中给出开放范围、套餐、渠道与四点改进，是 Duet 从预览转入正式开放的时间线依据。

---

工作有了新节奏：Claude Duet

Claude Duet 现已退出研究预览，在 150 多个国家向 Pro、Max、Ultra 和 Team 套餐开放，无需候补名单。我们正在努力下一步把它带到 EEA、英国和瑞士。

[Claude Duet](https://claude.com/product/claude-duet) 是一个面向工作的主动型智能体（proactive agent），以独立应用的形式提供。一天之中，它会检查你已连接的工具，比如邮件和日历，不用等被要求就接手任务。它可能为你的下一次客户通话提议时间、搭一份你一直拖着的幻灯片，或者根据会议记录做一个网站更新的原型。它可以在你使用的应用里备好草稿，而由你掌控什么会被发送。

工作日的大部分时间都花在跟踪正在发生什么、更新文档，以及在不同应用之间沟通上。高管往往有员工帮忙做这些，但多数人是自己处理。

我们打造 Claude Duet，是让它成为这项工作中的伙伴，好让更多人为最重要的决定和项目腾出空间。它默认运行在 [Claude Opus 5.5](https://www.anthropic.com/claude-opus-5-5) 上，后者在漫长复杂的项目中能很好地保持上下文，是我们面向知识工作和 computer use 最强的日常主力。

Claude Duet 在云端有自己的计算机和浏览器，所以你离开时它也能继续工作。每天早上，它会给你发一份简短简报，其中可能包括你的优先事项、夜间的更新，以及当天会议的准备工作。随着一天推进，它会告诉你什么紧急、什么可以等，让你掌握需要你注意和投入的事。你可以在一个持续的对话里给它发消息，就像对同事一样，并把目标而不是直白的任务交给它。

![](images/img-01-d70503.webp)
> 「Claude Duet 是我拥有过的最接近永不打卡下班的幕僚长（chief of staff）的东西。它读一切，标出需要我的事，在我开口之前就做好准备工作。省下的时间固然好，但真正的变化是覆盖面。我能跟踪的业务比一个人能做到的多得多，而且仍然知道什么在动。」

Curtis Salinas，Harvey 商业技术负责人

Claude Duet 现已在 iOS、Android、Mac 和网页端向所有 Pro、Max、Ultra 和 Team 订阅者提供，EEA、英国和瑞士除外，我们正在努力为这些地区增加支持。

通过[下载应用](https://claude.com/product/claude-duet)开始使用 Claude Duet。Enterprise 套餐可以通过联系客户团队或填写我们的[联系销售表单](https://claude.com/contact-sales)申请私有 beta 访问。

## 我们从研究预览中学到了什么、改进了什么

一个会主动来找你并自行工作的智能体，必须判断什么时候来检查、什么时候请求许可、以及任务什么时候算完成。当我们[开放研究预览](https://claude.com/resources/articles/claude-duet)时，我们从初创公司、创始人和小企业开始，他们帮助我们打磨它的判断力、让交互更令人愉快，之后我们才扩展到更多用户和国家。

我们学到的东西从四个方面塑造了今天推出的这个 Claude Duet 版本：它完成更多工作、更少打扰你、与其他 Claude 产品整合得更深，并向你展示更多它在做的事。

### 完成更多工作

找出工作需要在何处、何时完成，只是事情的一半。我们努力让 Claude Duet 更主动、更彻底，所以它不再给你发一份步骤清单，而是自己完成更多步骤，再把工作交回给你审阅。

为了把工作推进得更远，Claude Duet 与你业务所依赖的工具连接，[Claude Marketplace](https://claude.com/marketplace/connectors-plugins) 中有 15,000 多个连接器和插件。对于没有连接器的网站，它可以使用自己的远程浏览器。你也可以在 Mac 上选择开启 computer use，或让它对你挑选的文件拥有只读访问权限。

### 在定期检查与审批之间找到平衡

消息或请求太多会增加工作日的噪音，但太少又有漏掉重要事情的风险。在研究预览期间，Claude Duet 偶尔会提出不需要你注意的事，或者过于频繁地请你批准例行任务。现在，它在开始邮件、日历和文档相关工作之前询问的次数减少了大约三分之一，而当它确实需要决定时，会附上建议，让你快速决策。

你也可以给它一条常设规则（standing rule），比如允许它在某个 Slack 频道里发布更新而无需先询问，并继续在聊天里留下反馈来帮助它改进。它仍然被设计为在付款、删除等风险较高的动作之前请求你的批准。

在发送晨间简报或定期检查之前，Claude 也会花更多时间推理，所以它的摘要更准确、消息更清楚也更短。它在通知时机上也更好，会等对话出现停顿时再发送。

### 一个跨其他 Claude 产品协调的场所

许多早期用户喜欢有一个独立应用，专为跨 Claude 协调工作而构建。你现在可以从应用里启动项目或 Claude Code 会话，并选择它可以读取和操作什么。Claude Duet 可以给你的 Claude Code 会话和项目发消息，而不必每次都出现权限卡，Auto 模式会逐一检查。Claude 仍被设计为就重要请求询问你。

### 更清楚地看到 Claude Duet 在做什么

我们最初开放研究预览时，用户还看不到 Claude Duet 在浏览网站，所以登录这类任务可能会卡住。现在你可以观看它的浏览器、随时接管，并在完成登录或付款这类步骤后把它交还给 Claude。在符合条件的国家，它可以用你保存在 1Password 里的登录信息登录网站，我们还计划不久后加入内置的密码管理器。

Claude Duet 的浏览器和安全表单也被设计为看不到你的凭据。你填完表单后，提交或清空它，Claude 就会使用你已登录的账号从那里接着做。

Claude Duet 所有进行中、已保存和过去的任务，现在都通过任务（Tasks）标签页集中在一个地方。频道（channels）是你与 Claude 谈论工作的地方，而任务是你与 Claude 共享的待办清单，你在那里看到进展中的事，并引导它正在做的工作。

## 更强的防护与控制

Claude Duet 借助我们多年来在智能体方面的[安全、保障与隐私工作](https://claude.com/resources/articles/claude-duet-safety-privacy-and-security)——既包括我们自己的，也包括企业用来运行自家智能体的基础设施。它被设计为安全、谨慎地处理你的信息。在重要动作之前，一个名为分类器（classifier）的独立安全系统会检查 Claude Duet 即将采取的动作是否与你要求的一致。这与保护 Claude 和 Claude Code 的是同一道防护。

你可以删除历史记录或重置它记住的内容，而它在学习你的写作风格之前会先询问。我们还加强了让敏感信息留在其应在之处的防护。

我们会继续在这些保护之上建设，并将在未来几天分享更多关于我们如何设计它们的内容。

## 人们如何使用 Claude Duet

我们听说，客户现在通过 Claude Duet 运行他们工作的核心部分，比如排定合同谈判的优先级、处理来自多个地点的发票，或找出公司系统中的缺口。有了帮忙承担这份负荷的力量，他们可以做出最好的工作。

![Rillet](images/img-02-539d15.svg)

> 「有了 Claude Duet，我清楚地知道什么需要我、以什么顺序，而不是一堆合同和谈判都在争夺我的注意力。Claude Duet 帮助我在整个组织里执行并放大我的能力，让我能专注于最重要的工作。」

Sidharth Uberoi，Rillet 法务负责人

![Snyk](images/img-03-07d87e.svg)

> 「过去会漏掉的跟进现在会被接住，我走进会议时带着我自己根本没时间整理的背景。Claude Duet 还让我找出缺口和冗余，确保我们安全且可扩展。」

Gazi Ruhel，Snyk 系统工程高级经理

![Pave](images/img-04-1109eb.png)

> 「我们过去有一套复杂的定时任务、仪表盘和数据库系统。现在这些全都搬到 Claude Duet 了。它是我一天中的主要界面，我在那里看到需要专注什么，其余的都委派出去。我不必提交工单或打开聊天来启动它，它自己看到该发生什么就去做。」

Mike Gresham，Pave AI 赋能负责人

### 每天先走一步

日历满的时候，准备是最先被放下的。Claude Duet 的晨间简报会把当天你需要的东西汇集起来：比如你该读的提案、谁会在你的通话里，以及最近讨论的回顾。它会提前标出日历冲突，比如一场会议被安排在你前往机场的行程之上，并提出调整。

### 掌握需要你的事

Claude Duet 会跟踪你所在的已连接聊天和频道，标出时间敏感的事，即使你没有被 @。它还会记录你承诺过的事，比如你答应发给经理的更新，甚至会主动起草一份供你审阅。

### 谈大目标，也谈小目标

Claude Duet 可以帮忙做不同类型的工作——从管理日历这类简单的行政事务，到更复杂的事，比如[搭建仪表盘](https://claude.com/resources/articles/dashboards-and-motion)、制作财务或销售预测，以及做网页应用原型。

## 开始使用

你可以[下载应用](https://claude.com/product/claude-duet)（iOS、Android 或 Mac），或在网页上打开 [claude.ai/duet](https://claude.ai/duet)，然后连接你工作中使用的工具。我们也在努力在你使用的更多平台上，增加通过邮件和消息联系 Claude Duet 的能力。

Claude Duet 使用你 Claude 账号里已有的记忆、技能（skills）、插件和已连接的应用，所以从你第一条消息起它就有你工作的上下文。从你今天手头的事情里挑一件，让 Claude 接手。

在你的套餐中，用 Claude Duet 做的工作与 Claude 和 Claude Code 使用相同的限额。更复杂的任务，比如搭建财务模型，会比一次普通对话消耗更多。

在我们的[帮助中心](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet)了解更多关于如何开始使用的信息。想看 Claude Duet 实际运作，请报名参加我们与构建它的团队于 12 月 17 日星期四 11 AM PT 举办的[现场网络研讨会](https://claude.com/resources/webinars/meet-claude-duet)。
