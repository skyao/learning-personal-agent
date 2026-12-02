---
title: "Google Messages 以新的 Tasks 聊天取代旧 Gemini 集成，主动性很强"
linkTitle: "Messages 接入 Tasks 实测"
date: 2026-11-24
originalTitle: "Google Messages replacing old Gemini with new ‘tasks’ chat, and it’s very proactive"
sourceUrl: "https://9to5google.com/2026/11/24/google-messages-gemini-tasks/"
author: "Abner Li"
publisher: "9to5Google"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-11-30
tags: [交互渠道, 持续执行]
products: [gemini-spark]
---

{{< source-info >}}

**收录说明**：依据 9to5Google 原站存档，正文容器为 .post-content；页面上的广告提示、订阅提示、联盟链接声明与页脚推广未收入。文内两张新旧界面对比截图已下载。原文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：最新 Google Messages 测试版（20261120_01_RC00）把 Gemini 悬浮按钮改为在新安装时打开 gemini.google.com/channels 设置页，设置完成后则打开一个基于 RCS Business Messaging 的新聊天。作者试用数日后发现，这一版 Gemini 的主动性很突出：每天早上它会发消息提醒当天日程或值得注意的事，包括黑五降价提醒、即将到期的订阅、旅行日期和包裹投递提醒（包裹送达后会即时再发一条）。这个 Tasks 实例名义上是办任务用的，但也可以回答天气等常识问题，还支持上传图片和文件等附件。该集成目前仅限美国使用，且须先在 Gemini 应用里开启 Tasks。

**保留理由**：11 月 17 日免费开放后第一个新交互渠道的一手实测记录，首次证实 Tasks 会在 Messages 里主动发来每日简报与提醒；已收资料中没有 Messages 集成的内容。

---

![](images/img-01-b104d9.webp)

上周，Google 宣布 Gemini tasks（此前称为 Spark）[已向美国免费用户开放](https://9to5google.com/2026/11/17/gemini-tasks-free/)，同时在 [Google Messages 中提供集成](https://9to5google.com/2026/11/17/email-text-with-gemini/)。在测试中，我发现这个 Gemini 实例很主动，感觉比 Gemini 应用更像一位助手。

Google Messages 中最初的 Gemini 集成可追溯到 2024 年，在「开始聊天」上方有一个专用的悬浮操作按钮（FAB，floating action button）。它让你与 Gemini 进行直白的对话。

这一更新后的体验利用了上周推出的「频道（Channels）」功能，让你可以通过短信或邮件与 Gemini 一起完成任务。

在最新的 Google Messages 测试版（版本 20261120\_01\_RC00）中，我们看到 Gemini 的 FAB（或[首页改版](https://9to5google.com/2026/11/07/google-messages-pinned-chats-redesign/)后右上角的图标）在新安装时会打开 [gemini.google.com/channels](https://gemini.google.com/channels)。如果你已经设置好新的集成，这个快捷方式会带你进入新的聊天，其背后使用 RCS Business Messaging。

*旧版与新版*

![](images/img-02-2b3a86.webp)

![](images/img-03-2dec18.webp)

用了几天之后，Google Messages 中 Gemini tasks 的主动性真的很突出。每天早上，Gemini 会给我发消息，告诉我当天有什么日程，或有什么值得我留意。例如：

- 即将到来的黑五优惠及降价提醒
- 可能需要续订的将到期订阅
- 即将到来的旅行日期
- 包裹投递提醒（包裹送达后会立刻再发一条消息）

虽然这个 Gemini 实例名义上是办任务用的，但我可以像旧体验那样问天气之类的常识问题。此外，你还可以上传图片和文件等附件。

这个新的 Google Messages 集成目前仅在美国提供，并且要求你在 Gemini 应用中开启 tasks。
