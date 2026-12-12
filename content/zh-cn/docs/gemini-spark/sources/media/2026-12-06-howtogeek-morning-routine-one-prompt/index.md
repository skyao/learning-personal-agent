---
title: "一个 Gemini 提示词取代五个晨间应用"
linkTitle: "一提示词管晨间"
date: 2026-12-06
originalTitle: "My morning routine now runs on one Gemini prompt instead of five apps"
sourceUrl: "https://www.howtogeek.com/morning-routine-now-runs-on-one-gemini-prompt-instead-of-five-apps/"
author: "Vishwamoorthy Ramakrishnan"
publisher: "How-To Geek"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-06
tags: [实测评测, 持续执行, 连接器]
products: [gemini-spark]
---

{{< source-info >}}

**收录说明**：How-To Geek 媒体一手实测，作者 Vishwamoorthy Ramakrishnan；直接下载全文。封面图、演示动画与 8 张手机截图已本地化（演示动画 GIF 约 438KB，未超限，直接存入）；站内推广、作者栏、相关推荐卡片与文末分享按钮未收入；晨间简报一节的轮播图组在静态页中重复出现四次，已去重保留一套，按原文位置还原。

**内容摘要**：作者用 Gemini Task 模式把晨间流程交给一个提示词：每个工作日按时生成晨间简报，汇总当日日历、本地预报、三条本地新闻头条、12 小时内未读邮件中的紧急项与包裹动态，并据此生成按高中低优先级排列的待办清单。他还用 Task 模式管理五日健身计划：按 Google Keep 笔记中的顺序，在 Google Tasks 与日历中创建每天 7–8 点的训练，并让 Gemini 写了一段 Apps Script，每晚 9 点检查当日训练是否完成，未完成则顺延并自动调整次日安排。两项安排都列在 Gemini 应用的 Scheduled 分区中，可随时中断或修改指令。作者称，Task 模式在 Android 上可从 Gemini 应用或长按电源键唤起助手进入，跨 Google Workspace 应用自动执行需在设置中开启 Personal Intelligence 下的 Connected Apps。

**保留理由**：作者亲测的两项日常自动化提供了已收资料中没有的一手细节，尤其是 Apps Script 每晚检查并自动顺延训练的做法，以及 Scheduled 分区可随时干预的实际验证。
---

![Gemini Task 功能配图](images/img-01-cover.avif)

每天早上，我发现自己要在五个不同的应用之间来回切换，才能开启一天。我打开 Weather 查看预报，打开 Google News 了解正在发生什么，打开 Google Tasks、Gmail 和 Google Calendar 查看我的日程。我知道我每天确实极其依赖一大堆 Google 应用，但对于从一开始就习惯使用 Google 应用的大多数 Android 用户来说，情况就是如此。

无论如何，随着 Gemini AI 助手整合进各个 Google 应用，这终于开始产生回报。作为一名消费者，我几乎没有接受智能体为我规划并完成工作这一整套想法。但在从适用于基本命令的 [Google Assistant 转向](https://www.howtogeek.com/i-ditched-google-assistant-for-gemini-and-the-change-caught-me-off-guard/)真正能做事的 Gemini 之后，我开始相信智能体 AI 时代了。我已经设置了例行任务，它们会向我简报我的一天，甚至管理一个为期五天的健身计划，还包括重新安排错过训练的逻辑，而不用在五个不同的应用之间来回切换。

## Gemini Chat 与 Task：有什么区别？

### 一个回答问题；另一个把事情做完

![Gemini Task 演示动画](images/img-02-animation.gif)
来源：Google

如果你最近打开过 Gemini，你可能已经注意到提示词输入框上方有一个新的切换开关（toggle），让你可以在 Chat 和 Task 之间切换。Google 最初将这一功能作为 Gemini Spark 推出，但此后已将其更名为 Task，并加入了 Gemini 主界面。

Gemini Chat 与 Task 之间的区别相当直截了当。Chat 是你向 Gemini 提问、它来回答的地方，而 Task 旨在代表你采取行动。你可以描述你想完成的事情，甚至可以安排任务自动运行。

Task 基本上依赖已连接的应用，如 Calendar、[Gmail](https://www.howtogeek.com/i-finally-cleared-years-of-gmail-clutter-using-gemini-and-built-in-tools/)、Google Tasks 和几个[第三方应用](https://www.howtogeek.com/gemini-finally-brought-back-my-favorite-google-assistant-feature/)来采取行动。目前，它与 Google 自家的应用配合得特别好，同时该公司在继续添加更多第三方连接器（connectors）。

在 Android 上，你可以通过打开 Gemini 应用，或长按电源键通过助手唤起 Gemini，来访问 Task 模式。两个界面都有相同的 Chat 和 Task 切换开关，让你很容易开始构建自己的工作流。

要在 Google Workspace 应用之间用 Gemini Task 模式自动化任务，你需要在 **设置 -> 个人智能（Personal Intelligence）-> 已连接的应用（Connected Apps）** 下启用 Google Workspace 连接器。

## 我用 Gemini Tasks 自动化了我的晨间简报

### 一个提示词汇集五个不同应用的更新

![一只手拿着智能手机，显示 Gemini 生成的晨间简报，包括 Google 日历日程与未读邮件更新](images/img-03-morning-briefing.avif)
![一只手拿着智能手机，Gemini 以 Task 模式打开，显示建议任务与输入框上方的 Chat 与 Task 切换开关](images/img-04-task-mode.avif)
![智能手机上的 Gemini 导航菜单，显示新建对话、资料库、图片与 Scheduled 等选项](images/img-05-nav-menu.avif)
![一只手拿着智能手机，显示 Gemini 的 Scheduled 分区，其中有管理健身计划与准备晨间简报的两项每日自动化](images/img-06-scheduled.avif)
![一部智能手机显示主屏幕上的 Gemini 助手浮层，语音输入栏上方可见 Chat 与 Task 模式选项](images/img-07-assistant-overlay.avif)

为了测试 Gemini Task 如何工作，我从自动化我的晨间简报开始。每天早上，它汇集我原本需要在多个应用中查看的信息，如 Weather、News、Tasks、Calendar 和电子邮件。

设置它相当直截了当。我在 Task 模式下给了 Gemini 一个提示词，要求它准备一份综合晨间简报，把信息整理成不同部分，并突出任何需要我注意的事情。你可以用这个起始提示词自己试试：

> Every weekday at {Preferred Time}, generate my 'Daily Morning Brief.' Check my Google Calendar for today's agenda, fetch the current local forecast, and pull the top three regional news headlines for {Your City/Region} from reputable local news sources. Next, scan my Gmail for unread emails received in the last 12 hours, highlighting only urgent items requiring a reply before noon and summarizing any package delivery updates. Finally, cross-reference my calendar commitments with my flagged emails to generate a suggested, prioritized to-do list for today arranged into high, medium, and low urgency.

我不用在五个应用之间跳来跳去，而是可以用一个关于正在发生什么、我需要完成什么的单一概览来开启一天。

## 我让 Gemini 管理我为期五天的健身计划

### 它跟踪我的训练并自动重新安排错过的训练

![Gemini 的 Scheduled 分区显示两项进行中的自动化：每日健身计划与每日晨间简报](images/img-08-scheduled-workout.avif)

![Gemini 确认一次错过的肩部训练已改期到次日早晨，并更新了 7–8 点的日历活动、Google Tasks 条目与健身记录](images/img-09-workout-rescheduled.avif)

我在为期五天的分化训练中经常遇到的一个问题是，记不清上周我做到哪里了，尤其是在休息几天之后。如果我在周四完成了肩部训练，而直到下周一才回到健身房，我常常记不清接下来是哪项训练。

我已经把为期五天的计划保存在一条 Google Keep 笔记中。我只是唤起 Gemini，告诉它我已经完成了肩部训练，并要求它从那时起遵循该计划。它让我指定后续训练以及它们应重复的顺序。然后，它为每次训练在早上 7 点到 8 点之间创建了 Google Tasks 条目和 Calendar 活动。

Gemini Task 还编写了一段 Apps Script，每晚 9 点检查我是否完成了当天的训练。如果我让它保持未完成状态或没有将其标记为完成，它就会把该次训练顺延，并自动调整次日的安排。

这消除了为管理我的每日健身计划而在 Keep、Tasks 和 Calendar 之间来回切换的需要。

## 我仍可以管理和修改我的 Gemini 例行任务

### 已安排（Scheduled）的任务让我可以在需要时随时干预

![一只手拿着智能手机，显示 Gemini Task 模式，提示要求把一项定时安排从早上 7 点改到 8 点](images/img-10-edit-task.avif)

最棒的是，这些通过 Gemini Task 创建的例行任务并非完全脱离我的掌控。我所有的例行任务——晨间简报和健身安排——都列在 Gemini 应用的 Scheduled 分区下，可通过左上角的汉堡菜单访问。

我可以随时打开这些已安排的任务，中断一个例行任务，或修改它的指令。如果有什么没有按预期工作，我也可以与 Gemini 互动进行纠正。这给了我一个后备手段，而不是让一切无人值守地运行。

### 一个 AI 助手，而不是五个不同的应用

我开始这个实验，是为了避免早上在多个应用之间来回切换，以走在一天的前面，而我还挺喜欢这种方式的。从查看我的每日日程到让我的训练保持在正轨上，这些日常小摩擦现在被简化成一个流程。你也可以试试 Gemini Task，想出独特的方法来安排你的一天并管理你的工作。
