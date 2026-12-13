---
title: "等了 189 天，Copilot Autopilot 终于来了：认识 Ray"
linkTitle: "认识 Ray：上手记"
date: 2026-12-08
originalTitle: "I waited 189 days for Copilot Autopilot. Meet Ray"
sourceUrl: "https://nz365guy.com/blog/set-up-copilot-autopilot"
author: "Mark Smith"
publisher: "nz365guy.com"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-09
tags: [实测评测, 持续执行]
products: [microsoft-autopilot]
dateNote: "JSON-LD 的 datePublished 与 dateModified 均为 2026-12-08T00:00:00+13:00（新西兰时间）"
---

{{< source-info >}}

**收录说明**：本轮检索新发现；作者 Mark Smith 为 Microsoft Copilot MVP。直接下载全文，依据 extract.py 抽取并对照原页核对；删去页首作者信息、分类标签、标题卡、截断的导语，以及文末作者卡片、评论区与相关文章；7 张设置过程截图已本地化至 images/。

**内容摘要**：作者 Mark Smith 于 2026 年 12 月 8 日在自己的租户里开通了 Copilot Autopilot，距 6 月 2 日 Scout 发布已有 189 天，并把它命名为 Ray。文中按六步记录开通与设置过程：创建、起名与外观、勾选三项初始例程（工作日早晨的「Start my day prepared」晨间简报、工作日工作时间每小时的「Flag changes that matter」、工作日下午的「Help me reply」，其中「帮我回复」只给建议，不发送也不存草稿）、等待 10–30 分钟置备、打招呼、让它读取日历、邮件与 Teams 消息来了解工作。文中提到 Copilot 网页版出现新导航，Chat、Cowork、Code、Autopilot 并列；Ray 有自己的邮箱、记忆（本版本无法关闭）、权限（符合要求的动作可直接执行，其余与付款一律等审批）、例程、活动与概览面板。开通条件仍是 Frontier 计划：管理员须注册、授权并配置支出策略，按用量计费，默认关闭。作者计划在接下来几周逐步给 Ray 更多任务与自主权，并建议新用户先从不发送消息、不改动日历的任务开始试。

**保留理由**：微软员工之外首篇一手开通记录，含三项初始例程的名称与排班、「帮我回复只建议不发送」等已收官方文档未写的设置细节，以及 Autopilot 进入新西兰租户的落地时间证据。

---

我为 Copilot Autopilot 等了 189 天。认识一下 Ray

今天我拿到了 Copilot Autopilot。我已经把它设置好了，终于拥有它，我相当兴奋。

从微软首次发布它那天算起，我等了 189 天。

我给我的取名叫 Ray。Ray 开始理解我的工作和我的日常。

## 从 Scout 到 Autopilot

Autopilot 最初是 Scout。Autopilot 是微软放进 Microsoft 365 里的那个 Scout 版本。

| 日期 | 发生了什么 | 距发布日的天数 |
| --- | --- | --- |
| 2026 年 6 月 2 日 | 微软在 [Microsoft Build](https://techcrunch.com/2026/06/02/microsoft-launches-scout-an-openclaw-inspired-personal-assistant/) 上发布 [Scout](https://www.microsoft.com/en-us/copilot/blog/2026/06/02/introducing-microsoft-scout-your-always-on-personal-agent/) | 0 |
| 2026 年 9 月 25 日 | Scout 变成 [Autopilot](https://blogs.microsoft.com/blog/2026/09/25/introducing-the-new-copilot-with-home-code-and-autopilot/)，成为新 Copilot 的一部分 | 115 |
| 2026 年 11 月 17 日 | Autopilot 在 Microsoft Ignite 上开始向 Frontier 客户[推送](https://www.microsoft.com/en-us/copilot/blog/2026/11/17/copilot-at-microsoft-ignite-expanding-whats-possible-with-intelligence-built-for-work/) | 168 |
| 2026 年 12 月 8 日 | Autopilot 到达我的租户 | 189 |

在底层，架构[就是 OpenClaw](https://ignite.microsoft.com/en-US/sessions/BRK212)，那是用来运行你自己的 AI 智能体的开源软件。

这就是它让我兴奋的原因。过去一年我一直在 OpenClaw 上深入试验，包括在它上面[搭一支智能体团队](https://nz365guy.com/blog/building-devops-team-ai-agents-openclaw)。

周六我写道，新西兰的大多数人[还用不了 Autopilot](https://nz365guy.com/blog/copilot-autopilot-limits)。三天后，我就有了。

## 新的 Copilot 导航

网页浏览器里的 Copilot 今天也有了新导航。Chat、Cowork、Code 和 Autopilot 现在并排放在左上角。

![网页浏览器里新的 Copilot 导航。指针依次选中 Chat、Cowork、Code 和 Autopilot，每一个都会展开显示自己的名称。](images/img-01-196b8a.webp)

|  | 它用来做什么 | 你给它什么 |
| --- | --- | --- |
| Chat | 快速提问、摘要与初稿 | 一个问题 |
| Cowork | 一项分几步、最终交付成品的工作 | 你想要的结果 |
| Code | 一个你会持续使用的应用、追踪器或仪表盘 | 一段用平实语言写的描述 |
| Autopilot | 会持续数天或数周的工作 | 一个目标及其边界 |

假设你正在办一场客户活动。

- 问 Chat，上次计划会议达成了什么。
- 让 Cowork 把那些笔记变成一份流程单（run sheet），并[起草邀请函](https://learn.microsoft.com/en-us/copilot/cowork/cowork-faq)。
- 用 Code [做出一个追踪器](https://blogs.microsoft.com/blog/2026/09/25/introducing-the-new-copilot-with-home-code-and-autopilot/)，记录谁会来。
- 把「让这场活动一直到当天都保持在轨道上」这个目标交给 Autopilot。

Chat、Cowork 和 Code 只处理你要求它们做的事。Autopilot 会在对话之间[继续进行](https://learn.microsoft.com/en-us/copilot/autopilot/overview)。我另有一篇更长的指南，讲[如何在它们之间选择](https://nz365guy.com/blog/chat-cowork-code-or-autopilot)。

## 设置 Autopilot

这次首次设置简单得难以置信。

### 1. 创建你的 Autopilot

选择 Autopilot，然后选择 **Create your Autopilot（创建你的 Autopilot）**。如果你的顶部还有 Home 和 Code，就在左侧列表里的 [Home 下面找 Autopilot](https://learn.microsoft.com/en-us/copilot/autopilot/get-started)。

![Copilot 里的 Autopilot 起始页，标题是「Keep your work moving with Autopilot」，下面有一个创建 Autopilot 的按钮。](images/img-02-da5cd9.webp)

### 2. 选一个名字和外观

我输入了 Ray。你也可以让 Copilot 建议一个名字、随机换外观，或者自己编辑。

你的同事会看到这个名字和这张图片，所以选一个你乐意让他们看到的东西。

![First impressions 页面。它说明 Autopilot 拥有一个与你分开的工作身份。外观是一个紫色角色，名字是 Ray。](images/img-03-39d7e8.webp)

### 3. 挑选最初的例程

例程（routine）是 Autopilot 按计划运行的工作。下面是它提供的几个初始选项：

| 例程 | 你会得到什么 | 何时运行 |
| --- | --- | --- |
| Start my day prepared | 关于你的优先事项、会议准备与日历余量的简报 | 工作日早晨 |
| Flag changes that matter | 关于你的承诺与会议发生重要变化的更新 | 工作日工作时间内每小时 |
| Help me reply | 对需要你回复的消息给出建议回复 | 工作日下午 |

Help me reply 只给建议。不会发送任何内容，也不会存成草稿。

取消勾选你不想要的，然后选择 **Create Autopilot（创建 Autopilot）**。

![从这些例程开始。Start my day prepared、Flag changes that matter 和 Help me reply 都已勾选，下方是一个创建 Autopilot 的按钮。](images/img-04-459f26.webp)

### 4. 等它设置完成

这可能需要 [10 到 30 分钟](https://learn.microsoft.com/en-us/copilot/autopilot/faq)。你可以离开这个页面。就绪时你会收到一封邮件和一条 Teams 通知。

![Copilot 显示消息「We're setting up Ray. This may take a while.」，PowerPoint、Word、Teams、Outlook、OneDrive 和 Excel 的图标围着这个角色转。](images/img-05-34795f.webp)

### 5. 打个招呼

Ray 现在在我的 Copilot 导航里有了自己的位置，并且做了自我介绍。

在我们的私聊中，Ray 可以使用我有权访问的工作信息。在共享对话中，它能访问和分享的内容更为有限。

![在 Copilot 中打开的 Ray。Ray 在左侧导航里，它的第一条消息在中间，右侧面板里有 Overview、Activity、Routines 和 Settings。](images/img-06-96cd2e.webp)

### 6. 让它了解你的工作

接着 Ray 翻过了我的日历、邮件和 Teams 消息，寻找有用的方式来帮忙。

Autopilot 会向你显示它从你近期工作中梳理出的人物、职责与周期性承诺。选择 **Looks good（看起来不错）**，或者更正[它弄错的地方](https://learn.microsoft.com/en-us/copilot/autopilot/get-started)。

![Ray 的第一条消息，下面一行是「Went through your calendar, email, and Teams messages, then ran a command.」。](images/img-07-a905d4.webp)

## Ray 拥有什么

- **一个电子邮件地址。** 设置过程自己为 Ray 建了一个电子邮件账号。Ray 在我公司里被认作我的 Autopilot，所以人们能分辨出它的工作与我的工作。
- **记忆。** Ray 会跨对话记住关于我和我们工作的事情。你可以问你的 Autopilot「What do you remember about me?」（译注：意为「你记得关于我的什么？」），并让它更正或忘掉某件事。本版本中记忆[无法关闭](https://learn.microsoft.com/en-us/copilot/autopilot/faq)。
- **权限。** Ray 不会每一步都问我。符合我所要求内容的动作可以直接执行。其他任何事都会等我，每一笔付款也一样。
- **例程。** 我可以给 Ray 再设置更多例程。
- **活动。** 我可以看到 Ray 一段时间以来在做什么。
- **概览。** 这会向我显示 Ray 所在的聊天与频道。

## 获取 Autopilot

Autopilot 属于 Frontier，也就是微软的早期访问计划，它正在[分阶段推送](https://learn.microsoft.com/en-us/copilot/autopilot/requirements)。你需要一个带有 Microsoft 365 Copilot 许可证的工作或学校账号。

它默认关闭。你的管理员必须把你加入 Frontier、为你打开 Autopilot，并让你处于支出策略的覆盖之下，因为 Autopilot 按用量计费。

## Ray 接下来的几周

这只是开始。在接下来的几周里，我打算给 Ray 越来越多的任务，也给它越来越大的行动自由，随着它开始成为我在 Cloverbase 的执行助理。

如果你的 Autopilot 今天也到了，就用同样的方式开始。给它一件不会发出任何消息、也不会改动任何共享内容的工作：

输出

```
Summarise this week's discussion about [project] and draft an agenda for the next meeting. Do not send any messages or change any calendar events.
```

拿回来的东西与你已知的情况对照一下。然后再给它下一件工作。
