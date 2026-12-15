---
title: "Claude Duet 评测：我实测了 Anthropic 的手机助手"
linkTitle: "4Spot：Duet 评测"
date: 2026-11-18
originalTitle: "Claude Duet Review: I Tested Anthropic's Phone Assistant"
sourceUrl: "https://4spotconsulting.com/claude-duet-review-hands-on-test/"
author: "Jeff Arnold"
publisher: "4Spot Consulting"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-11-28
tags: [实测评测, 安全]
products: [claude-duet]
---

{{< source-info >}}

**收录说明**：直接下载全文，图片收入 images/，两段录屏以视频占位行代替；删去文末作者简介、服务推广与相关文章；文中后半部分（"Why did I already have this built?"起）为作者自家服务的推销，照录；文中 FAQ 称 Duet 为"仅限美国"的研究预览（引述 Anthropic），该说法已过时：据第三方转述，截至 2026-12-01 帮助文档的适用国家为美国、印度、印度尼西亚、巴西、日本（AI Explained 12-03 核查同为五国），12-10 起结束研究预览、取消候补；原文照录（2026-12-15 处理资料页问题时注）。原文全文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：作者 Jeff Arnold 于 2026 年 11 月 18 日星期三用演示账号录屏 4 分 22 秒实测 Duet，任务包括日历冲突、发邮件、查收件箱、纠正回复、找文件和设提醒，文中称 Duet 基于 Opus 5.5、于 2026 年 10 月 21 日发布，在独立虚拟机中运行并带浏览器、可连接 6,000 多个应用、每隔几小时检查账号、与用户共享套餐用量额度。实测中 Duet 发现日历重叠并在批准后移动了会议，起草邮件并经批准卡片确认后才发送，汇总收件箱并生成可编辑的回复草稿；作者中途指出草稿内容有误后，Duet 回到原邮件串重写了回复；Duet 还通过一张"Message to Claude"批准卡片把任务转交给作者电脑上的 Claude 会话，设提醒后也落到了日历上，但 Dropbox 找文件任务在录像结束时尚未完成。作者转述 Anthropic 自述的三项局限：Duet 会误读邮件串、不擅长个人杂事、尚不能展示浏览器；文章后半篇转入作者自家公司版本服务的推销，介绍 OpsMap 与 Make.com 搭建方式。

**保留理由**：已收资料中唯一一份带时长（4 分 22 秒）的录屏实测，一次会话内覆盖日历、邮件、收件箱、纠正、转交电脑、提醒六项任务，并首次实测了对话中途纠正与向电脑端 Claude 会话转交（含批准卡片）两个环节。

---

Claude Duet 评测：我实测了 Anthropic 的手机助手

作者：[Jeff Arnold](https://4spotconsulting.com/author/jeff-arnold/ "Posts by Jeff Arnold")，发表于：2026 年 11 月 18 日

Claude Duet 是 Anthropic 为你的手机打造的主动式助手应用。它读取你的账号、发现冲突、起草回复，并在发送、付款、签署或删除之前征求你的批准。我获得了抢先体验，在手机上实测了四分钟。它处理了日历、邮件，还把工作转交给了我的电脑。公司级版本需要把你自己的系统接进来。

**要点**

- Duet 会移动会议、起草邮件，并在任何内容发出之前等待你点按确认。
- 它能在对话中途接受纠正，并利用已经读过的邮件串重写。
- 它能把任务转交给你的电脑上的一个 Claude 会话，之前会先出示一张批准卡片。
- Anthropic 自述了它的局限：它会误读邮件串、不擅长个人杂事、尚不能展示浏览器。
- 当你什么都没搭建时，Duet 是很合适的选择。如果你的系统已经连通，问题就变成你想让它触及什么。
- 公司版不仅能在手机上运行，还能在笔记本电脑和台式机上运行，并按你设定的规则工作。

## 什么是 Claude Duet？

Claude Duet 是 Anthropic 推出的一款主动式智能体应用，围绕 Opus 5.5 构建，于 2026 年 10 月 21 日发布。根据 [Anthropic 的 Duet 页面](https://www.claude.com/resources/articles/claude-duet)与 [TechCrunch 的报道](https://techcrunch.com/2026/10/22/claude-duet-app-is-anthropics-bet-on-agents/)，它是面向美国 Pro、Max 和 Ultra 套餐的候补名单研究预览（waitlist research preview），支持 iOS、Android 和 claude.ai。

Anthropic 是这样描述它的：Duet 在自带的虚拟机中运行，配有浏览器，可连接 6,000 多个应用，每隔几小时检查你的账号。它在发送、付款、签署或删除之前都会征求批准。它与你的套餐共用用量额度。

## 我实测了什么？

2026 年 11 月 18 日星期三，我录制了 4 分 22 秒的手机屏幕。我给 Duet 列了一份简短的日常任务清单：一处日历冲突、一封待发邮件、一个待查收件箱、一条待纠正的回复、一个待找的文件和一个待设的提醒。我用的是带示例联系人和文件的演示账号，因此任何截图或录像中都不会出现客户信息。

我在自己的电脑上运行着自己的版本，连接了我所有的系统。我想看看一款应用开箱即用能接近到什么程度。

![实测开始时手机上的 Claude Duet 主屏幕](images/img-01-df836a.avif)

实测开始时的 Duet 主屏幕。

## Duet 如何处理日历冲突？

它能发现冲突、提出移动方案，并在你批准后作出更改。我请它移动一个会议。它发现了我日历上的重叠，并重新安排了这个会议。

![Claude Duet 标记出一处日历冲突](images/img-02-ac5b0b.avif)

Duet 标记出冲突。

[视频：日历冲突处理全程（无声录屏）](https://4spotconsulting.com/wp-content/uploads/claude-duet-01-calendar-conflict-move-meeting.mp4)

完整的日历交互过程（无声录屏）

![Claude Duet 确认会议已移动](images/img-03-5a1ea2.avif)

会议已移动。

## Duet 如何起草和发送邮件？

它写好草稿、展示给你看，只有在你批准后才发送。在一个能访问你收件箱的工具里，批准卡片就是主要的控制手段：没有你的一次点按，什么都发不出去。

![Claude Duet 展示一封已起草的邮件](images/img-04-2cd486.avif)

Duet 起草邮件。

![邮件发送前的审批界面](images/img-05-5433a4.avif)

发送前的审批界面。

![Claude Duet 确认邮件已发送](images/img-06-b54672.avif)

发送确认。

## Duet 如何处理收件箱？

它汇总收到的邮件，并起草你可以在发送前编辑的回复。我请它检查收件箱，然后打开一封回复草稿并做了编辑。

![Claude Duet 汇总收件箱](images/img-07-29d1ae.avif)

收件箱汇总。

![在 Claude Duet 中于发送前编辑回复草稿](images/img-08-f527f4.avif)

在发出前编辑回复草稿。

## 可以在对话中途纠正 Duet 吗？

可以。我告诉 Duet 草稿写错了内容。它回到原邮件串，利用对方写过的内容重写了回复。纠正的方式与对待真人助手一样：你说出哪里不对，它就用已有的上下文来修改。

![在 Claude Duet 中输入的纠正请求](images/img-09-679e11.avif)

我的纠正请求。

![Claude Duet 给出的修改后回复](images/img-10-107467.avif)

修改后的回复。

## Duet 能把工作转交给你的电脑吗？

Duet 出示了一张标注为「Message to Claude」的批准卡片，发往我电脑（「Your computer」）上的一个 Claude 会话。我批准后，请求就发到了那个会话。对企业来说，这才是关键的部分：手机是前门，而工作发生在你的文件和工具所在的地方。

我还请它在 Dropbox 中找一个文件。录像在该任务完成前就结束了，所以我无法展示结果。

![请 Claude Duet 在 Dropbox 中找文件](images/img-11-6a44e2.avif)

请它从 Dropbox 找文件。

![Claude Duet 的批准卡片，用于向电脑上的 Claude 会话发送消息](images/img-12-9d6592.avif)

发往我电脑上 Claude 的消息的批准卡片。

## Duet 了解你的业务系统吗？

它根据所连接的内容来回答。我问了一个关于提案模板的问题，Duet 回答说，在它能看到的内容里没有 4Spot 的提案模板。在一个带示例数据的演示账号上，这正是你预期的结果：你把什么接给 Duet，它就知道什么，仅此而已。

![Claude Duet 对提案问题的回答](images/img-13-c35926.avif)

Duet 关于提案模板的回答。

## Duet 能设提醒吗？

可以。我请它设一个提醒，Duet 就把它放到了日历上。

![Claude Duet 在日历上设置的提醒](images/img-14-e3586d.avif)

日历上的提醒。

[视频：提醒设置全程（无声录屏）](https://4spotconsulting.com/wp-content/uploads/claude-duet-07-reminder-to-calendar.mp4)

完整的提醒设置过程（无声录屏）

## Duet 有哪些局限？

Anthropic 自己列出了三项：Duet 会误读邮件串、不擅长个人杂事、尚不能展示浏览器。它同时也是一个候补名单预览，仅限美国，其工作量计入你套餐的用量额度。

另外两个局限来自任何手机优先应用的构建方式。它只与你连接的应用协同工作。而且它能做什么的规则是 Anthropic 的默认规则，不是你的。

## 我为什么早就搭建好了这个？

**专家观点。**我在 Duet 出现之前就开始搭建自己的助手，因为助手有用的部分不是聊天窗口，而是助手能触及什么、以及无需询问就能做什么。我的助手会读我的收件箱、用我的语气起草回复、编写会议简报，并把工作转交给电脑上的 Claude 会话。审批规则由我自己定。当 Duet 呈现出同样的形态——一个带审批、能转交给电脑的应用时，它印证了这一设计。它开箱即用做不到的，是了解你们公司的流程。那一部分是搭建出来的，不是下载来的。

## 公司版是什么样子的？

公司版连接你们团队已经在用的系统，不仅能在手机上运行，还能在笔记本电脑和台式机上运行，并遵循你制定的审批规则。这就是我们在 4Spot Consulting 所做的工作。

- 从 OpsMap™ 开始，它能找出值得自动化的流程及其涉及的系统。
- Make.com 负责系统之间的连接，数据无需人工重复录入即可流转。
- 助手在你的电脑和账号上工作，审批按角色设定：谁能发送、谁能付款、谁能删除。
- 你们的团队继续按现在的方式工作。无需学习新东西，这就是每次构建背后的按设计采纳（adoption-by-design）原则（译注：原文为 "adoption-by-design principle"，此处按字面译出）。

技术不会取代人，它会提升人。助手接手行政工作，而你的人员保留判断决策。

## 你该用 Duet，还是自己搭建？

当你没有助手、没有已连接的系统，工作量只是个人的邮件和日历时，就用 Duet。这是快速起步的办法。

当你的工作横跨多个系统、多人需要共用同一个助手，或审批需要遵循公司的规则时，就自己搭建。到那一步，价值来自连接，而连接由你自己设计。

## 常见问题

**Claude Duet 人人都能用吗？**

不是。根据 Anthropic 的说法，它是面向美国 Pro、Max 和 Ultra 套餐的候补名单研究预览。

**Claude Duet 会不经询问就发邮件吗？**

不会。Anthropic 表示，它在发送、付款、签署或删除之前都会征求批准，实测中发送前也出现了批准卡片。

**Claude Duet 能与我的电脑协同工作吗？**

实测中，在我批准那张卡片后，它把一项任务转交给了我电脑上的一个 Claude 会话。

**定制助手与 Duet 有什么不同？**

定制助手连接你自己的系统，在你的电脑上运行，并遵循你设定的审批规则。

**4Spot 使用哪个自动化平台来做连接？**

Make.com。

想为你们公司搭建这样一套系统，让它在你们的笔记本电脑和台式机上都能工作，而不仅限于手机吗？[联系我，聊聊你们业务的 AI 与自动化。](https://4spotconsulting.com/contact/)
