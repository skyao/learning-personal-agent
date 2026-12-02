---
title: "Gemini Live 正在测试新的 Activity 标签页，集中查看任务"
linkTitle: "Gemini Live 测试任务页"
date: 2026-11-27
originalTitle: "Gemini Live is testing a new Activity tab for all your agentic tasks"
sourceUrl: "https://mobile.androidauthority.com/google-gemini-live-tasks-scheduled-compose-box-apk-teardown-3740800/"
author: "Marvin Velasco"
publisher: "Android Authority"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-11-30
tags: [交互渠道]
products: [gemini-spark]
---

{{< source-info >}}

**收录说明**：依据 Android Authority 原站直接下载存档；作者 Marvin Velasco 拆包 Google app 17.78.14 后手动激活未发布功能。删去页首联盟链接声明、导航与文末标签链接；文章头图为通用的 Gemini 应用欢迎屏，与拆包内容无关，未收入；正文 5 张截图（Activity 界面、Tasks 标签、Scheduled 标签、当前 Live 界面、即将推出的文本框）按原文顺序插入相应段落之后，已下载到 images/。原文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：作者拆包 Google app 17.78.14，手动激活了 Gemini Live 顶部的新 Activity 入口，内含 Tasks 与 Scheduled 两个标签，分别对应后台执行的一次性任务和周期性定时任务（如每日新闻简报），左上角有关闭按钮可返回标准 Live 界面。但测试时两个标签页均为空，未显示作者创建的任务与定时操作，作者自言该功能仍在开发中、很难说是否会推出。同一版本还露出 Gemini Live 的新文本框：目前 Live 界面中央是一颗蓝色药丸形可视化按钮，改版后可能被可输入请求的文本框取代，加号、视频、麦克风与关闭等快捷入口将收进文本框内，类似标准文字版 Gemini；该改动与 9 月发现的上滑调出键盘的功能有关。作者表示，鉴于此前已有开发痕迹，该文本框有可能很快面世，但因需手动激活，仍不能下定论。

**保留理由**：已收资料中第一篇关于 Gemini Live 内任务入口的拆包报道，首次披露 Tasks / Scheduled 集中查看页与 Live 文本框改版的界面证据；明确标注为未发布、手动激活的功能，时间线与可信度边界清楚。

---

另外，Gemini Live 可能会得到一个全新的文本框，用来输入你的请求。

太长不看（TL;DR）

- Google Gemini 应用正在测试一个新的「活动（Activity）」选项，其中包含「定时（Scheduled）」和「任务（Tasks）」两个标签。
- 这两个标签应当让用户查看已有的单次任务，或他们设定为周期性运行的任务。
- Google 还在为 Gemini Live 体验开发一个新的文本框，这项改动的痕迹在几个月前就已经出现。

Google Gemini 已经允许你通过 [Gemini Live](https://www.androidauthority.com/gemini-live-genie-video-effects-apk-teardown-3735308/) 创建单次或定时任务，而应用可能很快就会让你更方便地访问它们。我们发现了一项把这些元素整合在一起的新选项正在开发中。

我们查看了 Google 应用 17.78.14 版本，激活了 Gemini Live 界面顶部的一个新「活动」选项，其中包含名为「Tasks」和「Scheduled」的标签。测试中我们能让这两个页面显示出来，但它们都没有显示我们创建的任何任务和定时操作。

![Gemini Live 的 Activity 界面](images/gemini-live-activity.jpg)

![Gemini Live Activity 页的 Tasks 标签](images/gemini-live-activity-tasks.jpg)

![Gemini Live Activity 页的 Scheduled 标签](images/gemini-live-activity-scheduled.jpg)

屏幕上的文字对每个标签的用途交代得很清楚：Tasks 显示你指派在后台运行的操作，而 Scheduled 标签则用于你设定为周期性运行的任务，比如每日新闻简报。

屏幕左上角还有一个关闭（X）按钮，用于返回标准的 Gemini Live 体验。它目前显然还在开发中，所以很难说这些新选项是否会在某个时候推出。

除了这些改动，同一版本的 Google 应用还在 Gemini Live 里露出一个文本框。
![当前 Gemini Live 界面](images/gemini-live-current.jpg)

![Gemini Live 即将推出的文本框界面](images/gemini-live-text-box-upcoming.jpg)

目前，Gemini Live 的控制区中间是一颗蓝色药丸形按钮，起可视化指示的作用。在即将到来的改版中，Google 可能会把它整个去掉，改为添加一个新的文本框，供你输入请求。

这可能与我们[在 9 月发现的一项功能](https://www.androidauthority.com/gemini-live-keyboard-3711060/)有关：当时 Gemini Live 会让用户上滑以调出键盘。在那里加一个显眼的文本框，可以让用户省去上滑的麻烦，直接开始打字。

按这次改版，加号菜单、视频、麦克风以及关闭/退出等快捷入口可能会收进文本框内，类似标准的文字版 Gemini 体验。

我们过去就见过这项功能在开发中的痕迹，这说明它可能很快就会面世。不过，鉴于我们必须手动激活 Gemini Live 界面里的这个文本框，现在下任何定论都不明智。
