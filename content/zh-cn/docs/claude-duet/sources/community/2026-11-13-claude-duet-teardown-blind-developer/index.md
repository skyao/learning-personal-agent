---
title: "Taylor 的拆解：Claude Duet"
linkTitle: "盲人开发者的拆解"
date: 2026-11-13
originalTitle: "Taylor's Teardowns: Claude Duet"
sourceUrl: "https://taylorarndt.substack.com/p/taylors-teardowns-claude-duet"
author: "Taylor Arndt"
publisher: "Taylor's Teardowns（Substack 通讯）"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-11-28
tags: [实测评测, 记忆与上下文, 持续执行]
products: [claude-duet]
---

{{< source-info >}}

**收录说明**：直接下载全文（Substack）；删去作者头像、署名行与文末订阅号召。原文全文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：作者 Taylor Arndt 是使用 VoiceOver 的盲人 iOS 开发者，任职于 Techopolis，使用 Claude Max 每月 100 美元套餐，等候约 48 小时后于中部时间中午左右获准使用 Duet，同时还在用 Meta 的 Muse 与 OpenAI 的 Dots。他已连接 Gmail、Google Calendar、Zoom、Hugging Face、Restream、O'Reilly、Link by Stripe 和 Start Testing，称 Claude 中的记忆、上下文与连接器都带到了 Duet，且无法给 Duet 改名反而省事。首日实测中，他在 iPhone 上安装了独立的 Duet 应用，建立了默认的 Everything 频道及健康、Perspective Intelligence、Substack 等频道，并可在各频道单独设置"回复以标题开头"等指令；Duet 夜间清理了他的 iCloud、工作邮箱等多个邮箱，次日早晨还主动送来一份简报。无障碍方面，iPhone 应用用 VoiceOver 操作基本没有大问题，但语音模式下 VoiceOver 会与语音同时朗读消息，锁屏可绕过；网页端 AI 弹出的选项按钮会被 VoiceOver 视为灰色不可用，须按 Tab 才能到达，网页端也没有完整语音模式、只有听写，语音选项当时只有 4 个。

**保留理由**：已收资料中唯一以无障碍视角拆解 Duet 的实测，VoiceOver 下的语音朗读冲突与网页端弹窗按钮无法用方向键到达这两个问题为其他资料所无；同时是唯一列出盲人开发者完整连接器清单并给出约 48 小时等候时长的记录。

---

Taylor 的拆解：Claude Duet

### 我昨天通过了等候名单，现在 Claude 也是我的智能体了。

如果你是新来的，我是盲人，使用 VoiceOver 作为我的屏幕阅读器。我是 Techopolis 的一名 iOS 开发者，开发带端侧 AI 的应用并测试新技术。

## 我的背景

我喜欢 Claude。我一直用它写代码，所以当 Anthropic 发布 [Claude Duet](https://claude.com/blog/claude-duet) 时，我想，为什么不也把它当作我的智能体呢？

我用的是每月 100 美元的 [Claude Max](https://claude.com/pricing) 套餐。我在等候名单上等了大约 48 小时，昨天中部时间中午左右，我获准加入了。

我已经有几个智能体了。现在我有 Meta 的 [Muse](https://ai.meta.com/muse/)、OpenAI 的 [Dots](https://chatgpt.com/features/dots/)，现在还有了 Claude Duet。

还能说什么呢？我爱我的智能体。

## Claude Duet 是什么

Claude Duet 是 Anthropic 的智能体应用，面向小企业主和专业人士。

它有很多连接器（connectors）。以下是我目前已连接的：

- Gmail
- Google Calendar
- Zoom
- [Hugging Face](https://huggingface.co/docs/hub/en/index)
- [Restream](https://support.restream.io/en/articles/9097821-what-is-restream)
- [O'Reilly](https://www.oreilly.com/)
- [Link by Stripe](https://stripe.com/payments/link)
- [Start Testing](https://starttesting.net/)

最棒的是，我在 Claude 里的一切都跟我一起来了。我的上下文、我的记忆，全部都在 Duet 里。

### 我不能给它改名，我喜欢这一点

和其他智能体不同，我不能给我的 Duet 改名。我喜欢这一点。

说出来你可能不信，给智能体起名字很难。

## 实操走查

### 我在邮件之前就看到了它

我收到的第一样东西是邮件，说我已经通过了 Claude Duet 的等候名单。

有意思的是，我在邮件来之前就已经在 Claude 里看到 Duet 了。

我当时想，这也太酷了。

我费了好大的劲才忍住没在上班时摆弄它。

### 设置

我第一次打开 Duet 时，不得不在 iPhone 上设置它。它是与 Claude 分开的独立应用，我希望它们能合二为一。

好消息是，Duet 已经有了我的记忆和连接器，而且它也有语音模式（voice mode）。

就我所见，手机版具备大部分功能。你也可以在网页上使用 Duet，但我觉得目前还没有桌面端入口。

### 频道

和其他智能体一样，Duet 让你为生活的不同领域保留不同的容器。在这里它们叫频道（channels）。

我现在有几个频道：

- 我的 Everything 频道，这是默认频道
- 一个是关于健康方面的
- 一个是 [Perspective Intelligence](https://apps.apple.com/app/id6448894750)，用于我的测试和这个项目的一切
- 一个是我的 Substack，我在那里写这些文章

创建一个频道非常容易。我给它起个名字，它就打开了一个 Slack 风格的频道界面。

如果你没用过 Slack，频道就像是为一个主题单独开的聊天室。我打开自己的频道时，是一张空白页面，随时可以开始聊天。

然后我给了它一些指令，它把这些指令存到了记忆里。我喜欢这一点，因为这样就不是一个塞满各种东西的巨大聊天了。

我还可以给它这样的指令：「回复开头先写标题。」这对屏幕阅读器用户来说真的很神奇。

不过我得在每个频道里都设置一遍，这有点烦人。但也没关系。

### 夜间清理我的邮箱

昨晚我让 Duet 清理了我的邮箱：我的 iCloud、我的工作邮箱等。

它工作了一整夜。今天早上我起床时，我的邮箱干净多了。

### 晨间简报

它还会主动出击。今天早上它给我发了一份简报，里面有所有新内容。

我还在设置，但这是一个开启一天的好方式。

## 无障碍

### iPhone 应用

用 VoiceOver 操作 iPhone 应用相当容易。没有大问题。

### 语音模式

有一件事我不喜欢。在语音模式下，VoiceOver 会和语音一起把消息读出来。

解决办法很简单。我锁了屏。

### 网页端

网页应用基本能用。麻烦的是 AI 显示的交互式弹窗，那些问你想要这个选项还是那个选项的按钮。

我没法用方向键移到那些按钮上。VoiceOver 把它们当作灰色不可用状态，所以我得按 Tab 键才能到达它们，然后才能激活。

## 不足之处

网页上没有语音模式，只有手机上有。网页上有听写功能，但我想要完整的语音。

语音选项也有限。上次我查看时只有四个。

## 那么，我喜欢它吗？

喜欢。总的来说，我很喜欢它。

我爱我的智能体，Duet 已经很好地融入了进来。它了解我的上下文，在我睡觉时清理了我的收件箱，在我醒来时已经备好了一份简报。

它并不完美。网页端还需要改进，我希望能只有一个 Claude 应用，而不是两个。

但现在还早，我还在设置中。

## 优点

- 它把我的记忆、上下文和连接器都从 Claude 带了过来。
- 连接器很多。
- 频道让生活的每个领域保持独立，而不是一个巨大的聊天。
- 创建频道非常容易。
- 频道指令，比如开头先写标题，会保存到记忆里。
- 它在夜间清理了我的邮箱。
- 它会主动出击，提供晨间简报。
- 用 VoiceOver 操作 iPhone 应用相当容易。
- 我不能给它改名，所以少了一个要起的名字。

## 需要改进的地方

- Duet 是与 Claude 分开的应用。我希望它们能合二为一。
- 在语音模式下，VoiceOver 会和语音一起读出消息。锁屏可以绕过这个问题。
- 在网页上，AI 的弹窗按钮读作灰色不可用。我没法用方向键移到它们上面，得按 Tab 键。
- 网页上没有完整语音模式，只有听写。
- 上次查看时只有四个语音选项。
- 像标题这样的指令得在每个频道里都设置一遍。
- 据我所知，还没有桌面应用。

你们试过 Claude Duet 了吗？你们在用哪些智能体，想让我接下来测什么？

下次拆解再见。

Taylor

## 资源

- [Claude Duet 介绍](https://claude.com/blog/claude-duet)
- [Claude 套餐与定价](https://claude.com/pricing)
- [Meta 的 Muse](https://ai.meta.com/muse/)
- [OpenAI 的 Dots](https://chatgpt.com/features/dots/)
- [Start Testing](https://starttesting.net/)
