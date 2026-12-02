---
title: "如何使用 Gemini Tasks：Google 的免费 AI 智能体"
linkTitle: "免费版 Gemini Tasks 实测"
date: 2026-11-28
originalTitle: "How to Use Gemini Tasks, Google's Free AI Agent"
sourceUrl: "https://easyaihowtos.com/guides/how-to-use-gemini-tasks-googles-free-ai-agent"
author: "Greg Alton"
publisher: "Easy AI How-Tos"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-11-30
tags: [实测评测]
products: [gemini-spark]
dateNote: "原文标注发布于 2026-11-29；本站以 2026-11-28 免费版实测日期为准，页面同时标注 2026-11-29 核查"
---

{{< source-info >}}

**收录说明**：依据 Easy AI How-Tos 原站直接下载存档；作者 Greg Alton 于 2026-11-28 在免费版 Gemini 上实测日历版任务，页面 2026-11-29 核查。删去页首难度与工具标签、文末「更多指南」推荐与订阅推广；正文 13 个步骤标题由列表项还原为三级标题，内容与顺序未动；文中无配图。原文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：这是一篇面向新手的 Gemini Tasks 使用指南，核心流程是把 Gemini 从 Chat 切换到 Task、描述想要的结果，让它在后台调用 Gmail、日历与 Docs 等应用完成任务，作者同时给出可直接粘贴的通讯简报与日历版两套提示词。作者于 2026 年 11 月 28 日在免费版 Gemini 上实测了日历版：全程约 1 分钟，Gemini 从过去 7 天邮件中找到 3 个有时限的事件，并询问是否把 12 月 4 日停课日也加为全天事件，但作者一句含糊的「Yes, add them.」只加了 3 个、漏掉了全天事件。实测还发现两个新细节：每个事件都被默认加上了未要求的 30 分钟提醒；连接 Google Workspace 时只有一次同意屏，其中提到人工审核与训练数据使用。指南同时汇总了免费版的使用条件（美、加、澳、印、日、韩六国，个人账号，须满 18 岁并开启历史记录）、同时最多 15 个任务、免费定时每天最多一次等官方限制，并提醒定时任务离线运行时可能无法及时叫停。

**保留理由**：小站指南但确有 2026-11-28 免费版一手实测，提供已收资料中没有的实测细节（约 1 分钟完成、含糊确认漏加全天事件、默认 30 分钟提醒、Workspace 同意屏措辞），并核对了免费版限制与官方帮助页说法。

---

有一堆永远没空做的杂事？**Gemini Tasks** 是 Google 的 AI 智能体：把 Gemini 从**聊天（Chat）**切到**任务（Task）**，描述要做的事，它就在后台干活。自 2026 年 11 月 17 日起，它在美国、加拿大、澳大利亚、印度、日本与韩国免费开放。

更想看视频？可以跟着 [YouTube 上的分步视频](https://www.youtube.com/watch?v=ObtOZ7WYaA0)操作，或看[竖屏短视频](https://www.youtube.com/shorts/F-dQOKQi7m0)。视频里用的是提示词的日历版：把过去 7 天里学校和社区活动的邮件放进 Google 日历。

**你将做出的东西：** 一份一页的 Google 文档，汇总你 Gmail 里上周的通讯简报，由 Gemini 在你做别的事时完成；在你开口之前，它不会改动你收件箱里的任何东西。也可以改用本指南后面给出的日历版提示词，也就是视频里用的那个，把这些活动放进 Google 日历。

视频里的邮件是示例，学校和地点都是虚构的。

我们于 2026 年 11 月 28 日在免费版 Gemini 上跑了一遍日历版。下面的按钮名称与当天看到的一致。

用时
:   约 20 分钟

核查
:   2026 年 11 月 29 日

工具
:   [Gemini](https://gemini.google.com)、[Google 博客：Put Gemini to work for you（2026 年 11 月 17 日）](https://blog.google/innovation-and-ai/products/gemini-app/tasks-in-gemini-free-new-features/)、[Gemini Apps 帮助：Manage your tasks & workflows](https://support.google.com/gemini/answer/17094507)、[Gemini Apps 帮助：Create & manage schedules for tasks](https://support.google.com/gemini/answer/17094710)、[Gemini Apps 帮助：Connected Apps](https://support.google.com/gemini/answer/13695044)、[Gemini Apps 帮助：Limits and feature availability](https://support.google.com/gemini/answer/16275805)、[Gemini Apps 帮助：Assign tasks through email](https://support.google.com/gemini/answer/18745518)

如果屏幕上某个按钮的名称与本指南不一致，按动作来认。这些产品经常改名。

## 你需要什么

- 一个免费的个人 Google 账号（工作与学校账号暂时不能用任务），并已开启 Gemini 历史记录
- 年满 18 岁，且身处美国、加拿大、澳大利亚、印度、日本或韩国才能用免费版（其他地区需要 Google AI Pro 或 Ultra 套餐，且在欧洲经济区、瑞士、英国与尼日利亚不提供）
- gemini.google.com 上的 Gemini、Mac 上的 Gemini 应用，或 Gemini 手机应用
- 一个收着几份通讯简报的 Gmail 收件箱（本指南里的书面杂务），或用日历版时收着几封活动邮件
- 约 20 分钟

## 步骤

### 1.你将做出的东西（以及会看到的词）

   **杂务：** 一周的通讯简报在 Gmail 里堆着。
   **结果：** 一份名为「Newsletter digest」的 Google 文档，每份简报两句话的摘要，另附一份发件人清单，方便你决定退订哪些。Gemini 在后台读和写，在改动你收件箱里的任何东西之前会先问你。

   本页的视频用的是同一方法的日历版：把过去 7 天的活动邮件放进 Google 日历。那条提示词在简报那条的下一步。

   你会看到的词：

   - **AI 智能体（AI agent）：** 不只回答问题、而是使用 app 与网站替你一步步做事的 AI。
   - **任务（Task）：** Google 对交给 Gemini 的一件事的叫法。屏幕上，输入框旁会有**聊天**与**任务**的切换开关。Google 对这个功能自己的叫法是「tasks in Gemini」。（它与 Google Tasks 待办清单应用不是一回事，不过 Gemini 也能用那个应用。）
   - **任务串（Task thread）：** 任务所在的对话，会像聊天一样出现在侧边栏。
   - **工作面板（Work panel）：** 任务的侧边视图，显示它的各个步骤（已完成、进行中、计划中），以及它读过或生成的文件。
   - **已连接应用（Connected Apps）：** 你允许 Gemini 使用的 Google 应用，如 Gmail、日历与文档（以及一些其他公司的应用）。
   - **定时（Schedule）：** 让任务自行再次运行的规则，例如「每周一」。

   我们于 2026 年 11 月 28 日在免费版 Gemini 上跑了一遍日历版。下面的按钮名称与当天看到的一致。那次运行中真实遇到的磕绊见本指南后文。
### 2.确认你能用（以及哪些是免费的）

   **免费的部分。** Google 2026 年 11 月 17 日的博客说，任务在美国、日本、韩国、加拿大、澳大利亚与印度「免费推出」。Google 的帮助页说，任务「在澳大利亚、加拿大、印度、日本、韩国与美国无需 Google AI 订阅即可使用」。在 Gemini 可用的其他所有地方，任务都需要 **Google AI Pro 或 Ultra** 套餐，且在欧洲经济区、尼日利亚、瑞士与英国不提供。

   **谁能用。** Google 的帮助页说，你必须：

   1. 年满 18 岁。
   2. 用**个人** Google 账号登录。工作与学校账号暂时不能用任务。
   3. 已开启**历史记录**。

   **在哪里能用。** 只在 Gemini 手机应用、Mac 上的 Gemini 应用，以及 gemini.google.com 上的 Gemini 网页应用。

   **限制。** Google 的帮助页说，Gemini 有「基于算力的用量限制」，你的任务消耗多少「取决于你每天分配多少任务、每个任务多复杂」。限制页说你的额度「每 5 小时刷新一次，直到达到每周上限」。Google 没有公布免费任务的数量，所以到你账号的**设置**、再打开**用量限制**里查看。你最多可以**同时运行 15 个任务**。

   因为还在「陆续推出」，第一天你可能看不到。如果输入框旁还没有**任务**选项，过几天再看。
### 3.连接 Gmail、Google 文档与日历

   做简报这件杂务，Gemini 需要读你的 Gmail 并创建一份 Google 文档。做视频里的日历版，它需要 Gmail 与 Google 日历。Google 的帮助页说，Gemini 要使用你的 Google Workspace 数据（Gmail、日历、文档、Drive 等），需要把 Google Workspace 连接到 Gemini。

   在 gemini.google.com 上，Google 的「已连接应用」帮助页说，打开「自定义」，再打开「连接器」，然后添加应用。在我们 2026 年 11 月 28 日的那次运行中，Google Workspace 尚未连接，我们看到的路径是：

   1. 在侧边栏点击**自定义**（如果没有看到，先点**更多**）。
   2. 在顶部点击**连接器**。你会看到「发现」「连接器」「技能」之类的标签页。
   3. 打开**全部**列表，点击 **Google Workspace** 旁的 **+**。Google 的帮助页把它叫作**添加**。

   只有一个同意屏，而不是每个应用一个，名为**将 Google Workspace 连接到 Gemini**。读一遍。里面提到人工审核，以及数据可能被用于训练生成式 AI 模型。如果你能接受，点击**连接**。

   你也可以在输入框里输入 **@** 并选择应用。Google 说，如果它还没连接，Gemini 会去连接它或征求你的许可。任何时候都可以用同样的方式断开任何应用。
### 4.把聊天切到任务并描述杂务

   1. 打开 [gemini.google.com](https://gemini.google.com)（或打开 Mac 上或手机上的 Gemini 应用）。
   2. **在输入框下方，点击任务。** 在手机上，Google 的帮助页说**任务**选项在输入框上方。Google 的博客把它描述为把「主屏开关从聊天切到任务」。在我们 11 月 28 日的那次运行中，一条写着**把待办交出去**的提示盖住了任务按钮。需要的话先关掉它，再点击**任务**。
   3. 在输入框里描述你想要的结果，而不是每一步点击。粘贴下面的简报提示词，并改动 [方括号] 里的部分。如果你更想跟着视频做，改用下一步里的日历提示词。
   4. 点击**提交**。在我们那次运行中，点击提交后出现了**把任务交给 Gemini** 的对话框。读一遍，如果决定继续就点击**继续**。

   提示词的最后一行最重要。它告诉 Gemini 只查看并汇报，在你开口之前不要改动你的收件箱或日历。

   不知道从哪开始？Google 的帮助页说，你可以在任务里输入「set up」「get started」或「interview me」，Gemini 会带你完成最初几个任务。

   要粘贴的提示词

   ```
   Find the newsletters in my Gmail from the past [7] days.
   Make a Google Doc titled "Newsletter digest [today's date]".
   For each newsletter, write the sender, the subject, and a two-sentence summary of what it says.
   At the end, list every newsletter sender with how many emails they sent me this week, so I can decide which ones to unsubscribe from.
   Do not archive, delete, label, reply to, or unsubscribe from anything. Ask me first before you change anything in my inbox.
   ```
### 5.或者用日历版（视频里的那个）

   本页的视频用的是这条提示词，而不是简报那条。它在过去 7 天的 Gmail 里查找学校或社区活动邮件，并提议 Google 日历活动。Gemini 应该在添加任何内容之前先问你，并且不应邀请任何人、发送邮件或删除任何东西。

   除了 Gmail 还要连接 Google 日历（连接器路径同上一步）。它完成后，打开日历，把每个活动与邮件逐项核对：标题、日期、时间与地点。同时检查有没有你没要求的默认提醒。

   视频里的邮件是示例，学校和地点都是虚构的。

   要粘贴的提示词

   ```
   Find the emails in my Gmail from the past 7 days that are about school or community events with a date, a time, and a place.
   For each one, make an event on my Google Calendar with a clear title, the date and time, and the place.
   Put the sender and the subject in the event description.
   Skip anything that has no date.
   Do not invite anyone, do not send any email, and do not delete anything.
   Ask me first before you add anything to my calendar, and show me the list of events you plan to add.
   ```
### 6.看它干活（并回答它的问题）

   你的任务现在在侧边栏里有了自己的**任务串**。它会在后台继续工作，你可以去做别的事。

   - **看步骤：** 打开任务串，然后点击顶部的**进度条（progress chip）**。**工作面板**会显示已完成、当前与计划中的步骤。在**文件**下，你能看到 Gemini 读过或更新了什么。在我们那次运行中，步骤直接显示在任务串里，整个活儿大约花了一分钟。我们没有打开工作面板。
   - **中途改变主意：** 直接在任务串里再输入指令。Google 说 Gemini「会在不丢失进度的情况下更新工作」。例如：「跳过任何来自我银行的东西。」
   - **回答确认：** Google 说，Gemini 被设计成在关键步骤之前暂停并与你确认，并且在发送消息、删除数据、购买和提交表单这类事情之前总是先问。每次同意之前先读一遍请求。如果 Gemini 问了不止一件事，逐条明确回答。在我们那次运行中，它找到三个有时限的活动，并问是否也把 12 月 4 日的停课日加为全天活动。一句含糊的「Yes, add them.」只添加了那三个。第四个始终没有加上。
   - **叫停：** 要彻底取消任务，点击 Gemini 输入框里的**停止**。如果你拒绝某个动作，Google 说 Gemini「会停下来，不会另找别的办法完成它」。

   Google 的博客说，在某些网站上，Gemini 可能「走了大半程，然后把屏幕交回给你去点最后一个按钮」。本指南里的杂务都在 Gmail、文档与日历之内，没有需要交回的网站。
### 7.相信之前先检查结果

   任务完成后，从任务串里的链接打开那份 Google 文档。

   1. 在 Gmail 里打开两三份简讯，与 Gemini 的摘要对照。它抓住要点了么？漏了哪一份么？
   2. 把发件人清单与你的收件箱核对。Gemini 会出错，Google 自己也这么说。
   3. 如果有问题，就在同一个任务串里告诉 Gemini：「你漏了 [名称] 的简报，加上。」
   4. 如果 Gemini 改了你不想改的东西，Google 的帮助页说，点击 Gemini 确认信息里的链接，到应用里（Gmail、文档等）改正。

   对清单满意了？现在可以让它做下一步，一次一个发件人：「帮我从 [发件人] 退订，并把它们本周的邮件归档。」Gemini 会在行动前先问你。

   如果你用的是日历版，就打开 Google 日历。把每个活动与它的邮件逐个对照：标题、日期、时间与地点。检查有没有你没要求的默认提醒（在我们那次运行中，每个活动都被加上了 30 分钟提醒）。如果 Gemini 问过一个额外的活动而你确实想要，就在同一个任务串里明确说出来，比如「是的，四个都加上，包括 12 月 4 日的全天活动」。
### 8.让它每周自动跑（可选）

   **定时（schedule）** 把一次性任务变成自己会做的杂务。在任务串里直接说：「每周再做一次。」

   **免费版的限制：** Google 的定时帮助页说，如果没有 Google AI 订阅（或只有 Google AI Plus），你能把任务安排在「每天最多一次，处于一个大致时段：夜间、白天或傍晚」。像「每天早上 7 点」这样的精确时间，以及 Gmail 或主题监控，需要 **Google AI Pro 或 Ultra**。

   以后要暂停，打开任务串，点击**定时任务条（scheduled task chip）**，再点**更多选项**与**暂停**。在 gemini.google.com 上还可以用**已定时**页面。在我们 11 月 28 日的那次运行中，**已定时**页面（BETA）除建议外是空的。

   Google 警告说：「如果定时在你离线时运行，你可能无法阻止 Gemini 完成一个并非你想要的动作。」所以定时任务只用来做这类查看并汇报的活儿，不要用来删除或购买。
### 9.仅限美国的额外功能：邮件、短信与代打电话

   Google 的博客列了几项「自美国开始」的额外功能。本指南用不上：

   - **用邮件发任务：** 打开 **Email with Gemini**（设置，再打开**渠道**），然后从 Gmail 给 [gemini@google.com](mailto:gemini@google.com) 发一封邮件。Google 的帮助页说，你需要一个已同时登录 Gemini 与 Gmail 的个人美国 Google 账号，自动转发的邮件不行，附件超过 10 个的邮件不会创建任务。
   - **用短信发任务：** 在 Android 或 iOS 的 Gemini 应用里，点**设置**，再点**渠道**，在 **Text with Gemini** 下点**设置**，并验证你的手机号。Google 说你需要一个由合格移动运营商提供的美国手机号。
   - **打电话：** Gemini 可以替你给商家打电话，例如预约服务。Google 说 Gemini 会告诉商家自己是 AI，且通话功能目前在印第安纳州、路易斯安那州、明尼苏达州、蒙大拿州与内布拉斯加州不可用。
   - **购物：** Gemini 可以用 Google Pay 结账，Google 说它会在点击「购买」前先问。先把免费的收件箱杂务跑通，再把卡交给它。
### 10.了解它做不到什么（并保持安全）

    - **它会出错。** Google 的博客说「我们还没有消除所有错误」，有些任务会失败或「没打中目标」。遇到时点个踩。永远检查结果。
    - **不要把密码或卡号输进任务。** Google 的帮助页说：「不要将登录信息、支付详情或你认为敏感的信息直接输入任务串。」如果网站需要登录，接管浏览器，自己在页面上输入。
    - **当心藏在内容里的花招。** Google 警告提**示词注入（prompt injection）**：网站、邮件或文档可以藏起针对 AI 的指令。这也是要在提示词里保留「先问我」并读完每一次确认的又一个理由。
    - **「始终允许」是可选项。** Google 允许你把常规动作设为「始终允许」。在几个任务干净地跑回来之前，先别开。Google 说非常敏感的动作仍然每次都会问。
    - **网站可能不好对付。** 有些网站还不是为 AI 助手建的，所以 Gemini 可能把屏幕交回给你。
    - **关掉它：** 在 gemini.google.com 上，点击**设置**，再点**任务设置**，在「Use task mode to hand off work」下点**关闭**。Google 说你的任务与任务串不会被删除，定时会暂停。
### 11.11 月 28 日实测遇到的真实磕绊

    我们于 2026 年 11 月 28 日在免费版 Gemini 上跑了日历版，用的是示例邮件（虚构的学校与地点）。下面是实际发生的情况，以及每一处的解决办法：

    - **Google Workspace 尚未连接。** 路径是**自定义**，再**连接器**，再**全部**，再点 Google Workspace 旁的 **+**。只有一个同意屏，不是每个应用一个。读一遍：里面提到人工审核与训练生成式 AI 模型。
    - **一条「把待办交出去」的提示盖住了任务按钮。** 关掉提示，再点击**任务**。
    - **点击提交后出现了「把任务交给 Gemini」对话框。** 读一遍，再点击**继续**。
    - **一句含糊的同意漏掉了一个活动。** Gemini 找到三个有时限的活动，并问是否也把 12 月 4 日的停课日加为全天活动。回复「Yes, add them.」只添加了那三个。对它问题的每一部分都明确回答，比如「是的，四个都加上，包括 12 月 4 日的全天活动」。
    - **三个活动每个都与邮件完全对应，但每个都被加上了没人要求的默认 30 分钟提醒。** 打开活动，检查提醒。不想要就删掉。
    - **整次运行约花一分钟。** 没有出现用量或限制提示。Gemini 正确地跳过了一份无关的简报。**已定时**页面（BETA）除建议外是空的。
### 12.解决常见问题

    - **我看不到任务。** 对照第 2 步的清单：年满 18 岁、个人账号、历史记录已开、身处支持的国家。它可能也还在陆续推出。如果一条「把待办交出去」的提示盖住了按钮，先关掉它。
    - **Google Workspace 没有连接。** 在我们 11 月 28 日的那次运行中，路径是自定义，再连接器，再全部，再点 Google Workspace 旁的 +。连接前先读同意屏。
    - **它找不到我的简报。** 检查 Gmail 是否已连接（自定义，再连接器，再全部，再点 +）。然后说得更具体：「来自 [发件人] 和 [发件人] 的简报。」
    - **Gemini 问了两件事却只做了一件。** 含糊的「yes」可能跳过第二部分。对问题的每一部分都明确回答。
    - **它加上了你没要求的默认提醒。** 打开日历活动，不想要就删掉提醒。
    - **它说我要接近限额了。** Google 说 Gemini 会在接近时通知你。等刷新，或查看**设置**，再打开**用量限制**。在我们那次运行中没有出现用量或限制提示。
    - **我的新任务不启动。** 你可能已经有 15 个任务在跑。等一个结束。
    - **它要我来接手。** 有些步骤，例如登录网站，需要你本人。Google 的帮助页说，点击**查看实时画面**，再点**接管任务**，做完后点**回到 Gemini**。
### 13.接下来可以试的点子

    - **学校或家庭日历。** 本指南前面的日历提示词（视频里那个）做的就是这件事：把过去 7 天的活动邮件放进 Google 日历，带「先问我」，并且不邀请、不发送、不删除。
    - **盯价格。** Google 的帮助页说，Gemini 可以「在机票和酒店价格降到你的预算内时监控并提醒你」。拿一趟你已经在计划的旅行试试。
    - **按你的方式教它。** 技能是一组可复用的指令。在任务里输入 **@** 并选一个。[为重复做的任务创建一个 Gemini 技能](/guides/create-a-gemini-skill-for-a-task-you-repeat) 讲了怎么做。
    - **刚接触 Gemini？** 从 [用你的 Google 账号开始使用 Gemini](/guides/get-started-with-gemini) 开始。
    - **Easy AI How-Tos 的下一篇：** 用 [如何免费让 AI 动起来老照片](/guides/how-to-animate-old-photos-with-ai-for-free) 把一张老照片变成一小段动态视频。

## 提示

- **描述结果，而不是点击。** 「一份 Google 文档，每份简讯两句话摘要」比一步步的指示更好用。
- **每个任务都写上「先问我」。** 先做查看并汇报的杂务，再让它删除、发送或购买。
- **绝不把密码或卡号输进任务串。** 接管浏览器，在网站上输入。
- **检查工作。** 打开几封真实邮件与 Gemini 的摘要对照，或打开每个日历活动与它的邮件对照。
- **对 Gemini 问题的每一部分都明确回答。** 含糊的 yes 可能跳过它问的第二件事。
- **检查日历提醒。** Gemini 可能加上你没要求的默认 30 分钟提醒。
- **我们在 2026 年 11 月 28 日于免费版 Gemini 上测试了日历版。** 本指南中的按钮名称与磕绊与那次运行一致。视频里的邮件是示例，学校和地点都是虚构的。

## 常见问题

Gemini Tasks 真的免费吗？

是的，在六个国家。Google 的帮助页说，任务在澳大利亚、加拿大、印度、日本、韩国与美国无需 Google AI 订阅即可使用。你仍然有用量限制，每 5 小时刷新一次直到每周上限，免费版的定时每天最多在某个大致时段运行一次。在其他地方需要 Google AI Pro 或 Ultra，且在欧洲经济区、尼日利亚、瑞士与英国不提供。

Gemini 里聊天与任务有什么区别？

聊天回答你。任务在后台替你做事，使用 Gmail、日历与文档等已连接应用以及网站，并在你做别的事时继续跑。用输入框旁的聊天与任务开关切换。

Gemini 会不问就买东西或删邮件吗？

Google 说，Gemini 被设计成在发送通信、删除数据、购买和提交表单之前总是先请你审阅。有一个例外要记住：Google 的帮助页说，Gemini 可以在不经确认的情况下对 Google Tasks 应用里的私人任务做批量修改。无论如何，提示词里都保留「先问我」，并读完每一次请求。

Gemini Tasks 与 Google Tasks 是一回事吗？

不是。Google Tasks 是一个待办清单应用。Gemini 里的任务是 Gemini 的智能体模式，它可以连同 Gmail、日历、文档等应用一起使用 Google Tasks。

Gemini Spark 怎么了？

Google 的帮助页说，Spark 是自 5 月起面向订阅用户的测试版，Google 把它改名为任务。你已有的任务与定时仍在侧边栏里。

为什么 Gemini 没把我预期的每个活动都加上？

在我们 11 月 28 日的那次运行中，Gemini 找到三个有时限的活动，并问是否也把 12 月 4 日的停课日加为全天活动。一句含糊的「Yes, add them.」只添加了那三个。对它问题的每一部分都明确回答，然后打开日历，把每个活动与它的邮件逐一核对。

为什么每个日历活动都被加上了 30 分钟提醒？

在我们那次运行中，三个活动与邮件完全对应，但每个都被加上了没人要求的默认 30 分钟提醒。打开活动，不想要就删掉提醒。
