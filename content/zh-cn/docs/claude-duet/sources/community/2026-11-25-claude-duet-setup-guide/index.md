---
title: "如何设置 Claude Duet"
linkTitle: "设置 Claude Duet"
date: 2026-11-25
originalTitle: "How to Set Up Claude Duet: Anthropic's Proactive AI Agent"
sourceUrl: "https://mikemurphy.ai/tutorials/claudeduet/"
author: "Mike Murphy"
publisher: "mikemurphy.ai"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-11-28
tags: [实测评测, 持续执行, 连接器]
products: [claude-duet]
---

{{< source-info >}}

**收录说明**：直接下载全文；删去页首返回链接、文末相关教程与话题标签。原文全文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：作者 Mike Murphy 按桌面端、claude.ai 网页端和 iPhone 三端实测了 Claude Duet 的设置全程：需 Pro、Max 或 Ultra 套餐，截至 2026 年 11 月下旬仍须排队等候，作者的邀请等了约两周；手机端扫码安装、开启通知后不到一分钟即完成设置，三端保持同步。Duet 以一个名为 Everything 的主对话组织工作，可在其中新建 Research、Ideas 等频道并归入 Tutorials 分组，右上角的 Show Tasks、Show Make、New Session 分别管理任务、创建制品和开启新会话，连接器沿用 Claude 账号已有配置。主动提醒方面，设置次日 Duet 即发现作者的 AI Unplugged 第 86 期通讯原定感恩节次日发布却尚未动笔，主动询问是否帮忙起草，并在完成后标出需作者确认的部分。定时任务方面，作者在 Research 频道布置了每天早晨发布三条 AI 新闻及值得做教程的新工具、每条一两句加链接的任务，后又用语音把时间改为美东时间早上 6 点，Duet 提示这相当于作者当时所在中部时间的早上 5 点；定时任务可在 Show Tasks 的 Scheduled 标签页中查看和修改。

**保留理由**：已收资料中唯一一份覆盖桌面、网页、手机三端的完整设置教程，也是唯一一份用真实任务演示频道/分组组织方式与每日简报定时、改期全过程的实测记录。

---

如何设置 Claude Duet：Anthropic 的主动型 AI 智能体

在桌面端、claude.ai 和 iPhone 上设置 Claude Duet，用频道把它组织起来，并安排一份每日 AI 新闻简报。

普通的 Claude 等你来。你打开它、输入提示、告诉它要做什么。Claude Duet 反过来：一旦你把它连接到你的工具，它就会盯着需要做的事、着手处理，并在有事需要你注意时给你发消息。

我将演示如何在 Claude 桌面应用、claude.ai 和 iPhone 上设置 Claude Duet，然后走一遍一个真实的主动示例和一项定时研究任务。

## 你将学到什么

在本教程中，你会在各设备上设置 Claude Duet，并交给它一项每天早上运行的重复任务。

- 获得 Claude Duet 的访问权限，并把它加到 Claude 侧边栏
- 安装并设置 Claude Duet 移动应用
- 用频道和分组组织智能体的工作
- 使用 Make、New Session 和 Connectors 选项
- 安排一份每日 AI 新闻简报，之后从 Show Tasks 中修改

## 什么是 Claude Duet？

Claude Duet 是 Anthropic 推出的个人主动型智能体。它运行在自己的沙盒电脑中，使用你 Claude 账号上已有的连接器和技能，并在工作完成或需要你输入时主动联系你。

你可以在三个地方使用 Claude Duet，它们保持同步：

- Claude 桌面应用
- [claude.ai](https://claude.ai) 上的网页应用
- 面向 iOS 和 Android 的 Claude Duet 移动应用

## 你需要什么

- Claude 的 **Pro**、**Max** 或 **Ultra** 套餐
- Claude Duet 的访问权限。截至 2026 年 11 月下旬，Claude Duet 仅限排队申请。[加入等候名单](https://claude.com/resources/articles/claude-duet)，然后留意收件箱里通知你有权限的邮件。我的邀请等了大约两周。
- [Claude 桌面应用](https://claude.ai/download)（可选，但本教程中我用的是它）
- 一部 iPhone 或 Android 手机，用于移动应用

## 分步操作

### 第 1 步：把 Claude Duet 加到侧边栏

通过等候名单后，Claude Duet 会出现在桌面应用和 claude.ai 的侧边栏里。如果看不到，它多半被藏在「更多（More）」下面。

1. 打开 Claude 桌面应用，或在浏览器中访问 [claude.ai](https://claude.ai)。
2. 在侧边栏中找 **Claude Duet**。如果没有，把鼠标悬停在「更多」上。
3. 点「编辑侧边栏（Edit Sidebar）」，把 Claude Duet 从隐藏区拖出来，再点「完成（Done）」。

现在 Claude Duet 始终可见了。选中它，你会看到一个二维码和下载移动应用的链接。

### 第 2 步：安装移动应用

1. 打开手机相机，扫描 Claude Duet 给出的二维码。
2. 一路点进 App Store（或 Google Play），安装 Claude Duet 应用。
3. 打开应用，在介绍页面上点「下一步（Next）」。
4. 如果你在这个 Claude 账号上使用 Slack，就连接 Slack，否则点「以后再说（Not Now）」。
5. 开启通知，这样有东西准备好时 Claude Duet 能给你发消息。

我的设置花了不到一分钟。移动应用设置好后，桌面应用和 claude.ai 上的 Claude Duet 就与它同步了。

如果之后还需要二维码，点桌面侧边栏最底部的图标，选择「获取应用（Get the app）」。

### 第 3 步：创建频道和分组

Claude Duet 用一个名为「一切（Everything）」的主对话来组织工作。在「一切」里，你可以为不同类型的工作创建频道，并用分组来容纳相关频道。

1. 在桌面应用中打开 Claude Duet。
2. 点 **+**（新频道）图标，选择「新频道（New Channel）」。把它命名为 `Research`。
3. 重复操作，创建第二个频道 `Ideas`。
4. 再点 **+** 图标，选择「新分组（New Group）」，命名为 `Tutorials`，然后点「创建分组（Create Group）」。
5. 把 Research 和 Ideas 两个频道拖进 Tutorials 分组。

这样，当你的智能体处理教程研究或想法时，那些消息会落在对应的频道里，而不是挤在一个长长的对话中。

### 第 4 步：熟悉工作区

窗口中间是你与 Claude Duet 智能体对话的地方。在 claude.ai 和移动应用上，你也可以用同样的方式对话。

在桌面应用的右上角，你会看到三个图标：

- **Show Tasks：** 列出智能体正在处理的一切，分为「今天（Today）」「全部（All）」和「定时（Scheduled）」。
- **Show Make：** 创建制品，或让智能体来创建。制品可以是文档、幻灯片、网站、应用等等。
- **New Session：** 开启一个新的 Claude Duet 会话。

点消息框里的 **+** 图标还有几个选项：

- **Make：** 可创建制品的预设和灵感。
- **New Session：** 与上面的图标相同。
- **Connectors：** Claude Duet 可使用的工具。

你的连接器来自 Claude 账号，所以你在普通 Claude 里已经连接过的任何东西在这里都自动可用。要添加更多，可以选择自定义连接器或搜索新的连接器。

### 第 5 步：看看主动型智能体会做什么

Claude Duet 的不同之处就在这里。设置好的第二天，我打开 Claude Duet，已经有一条消息在等我。它注意到我的 AI Unplugged 通讯第 86 期原定在感恩节次日发布，而我还没开始动笔。它问我是否需要帮忙起草。

我说需要。Claude Duet 找到了我早先在普通 Claude 里搭好的通讯技能，开始撰写草稿。不需要任何提示。

后来，侧边栏里的一个蓝点显示我的 AI Unplugged 频道里有新内容。Claude Duet 完成了草稿，并标出了需要我输入的部分。

如果你跟丢了这类事情，点右上角的 **Show Tasks**。选中一项任务，它会在侧边栏和对应频道中打开。

### 第 6 步：安排一项每日研究任务

主动并不意味着你失去控制。你仍然可以明确告诉 Claude Duet 你想让它做什么，包括按日程执行。

1. 打开 **Research** 频道。
2. 发一条消息，描述任务以及何时运行。以下是我用的那条：

```
Each morning, post the top three AI news stories and any new AI tools worth a tutorial. One or two sentences each, with a link.
```

3. 当 Claude Duet 问你是否需要通知时，回答是。

Claude Duet 会确认任务，并选一个每天早上发布的时间。要改时间，直接说就行。我按住麦克风图标说：

```
Please change the schedule time to 6 a.m. Eastern time.
```

我当时在中部时区旅行，所以 Claude Duet 告诉我，美东时间早上 6 点对我来说是早上 5 点。挺酷的。

### 第 7 步：查看和修改定时任务

1. 点右上角的 **Show Tasks**。
2. 打开「定时」标签页。你会看到早晨的 AI 新闻任务列在那里。
3. 点该任务即可修改它或更改时间。你也可以让智能体替你改。

### 第 8 步：在手机上使用 Claude Duet

你在桌面上设置好的一切，移动应用里也都有。

- **Chat：** 查看所有频道和分组、阅读消息、添加新频道。
- **+ 图标：** 使用相机、添加文件、查看连接器和技能，或开启新会话。
- **Tasks：** 查看今天的任务，或点「全部」查看定时任务，比如早晨的 AI 新闻简报。点任务即可查看或修改。
- **Make：** 直接在手机上设计制品。如果你在 Claude Design 里设置过设计系统，就可以随时随地用自己的品牌风格制作东西。

就是这样。Claude Duet 已经在你的桌面、网页和手机上设置好了，有频道让工作保持条理，还有一项每天早上运行的研究任务。

## 链接

- [Claude Duet（加入等候名单）](https://claude.com/resources/articles/claude-duet)
- [网页版 Claude](https://claude.ai)
- [下载 Claude 桌面应用](https://claude.ai/download)
