---
title: "Grok Bot 进入 iMessage，可在群聊中发起投票"
linkTitle: "iMessage 群聊投票"
date: 2026-12-22
originalTitle: "Grok Bot in iMessage can poll your group chat"
sourceUrl: "https://9to5mac.com/2026/12/22/grok-bot-imessage-group-chats/"
author: "Zac Hall"
publisher: "9to5Mac"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-31
tags: [交互渠道, 功能更新]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：直接下载后用 extract.py 以 div.container.med.post-content 抽取；删去文末的推广区块。同一事件的官方 X 帖已另收（帖文全文，所附视频未收），本篇补充演示内容的文字描述。窗口外补收。原文全文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：9to5Mac 12 月 22 日报道，Grok Bot 现可在 iMessage 中使用，既能单独发消息，也能加入群聊。官方演示中，几位朋友把它拉进群里找聚餐地点，它用 iMessage 投票给出三个选项，再把选中的方案链接发给所有人；单独对话的演示中，它给出两晚行程、木屋预订和提醒。使用需把 iPhone 版更新到最新版。文中梳理了 iMessage 里的同类产品：ChatGPT dot 10 月支持 iMessage 与 RCS，Instinct 当周加入 Amazon 购物。

**保留理由**：官方公告只有一条 X 帖和演示视频，本篇是 iMessage 接入方式与群聊投票交互的可读记录。文中内容来自官方演示，不是实测。

---

![一位 iPhone 用户在 Messages 应用中向 Grok Bot 询问带狗去 Big Sur 旅行的事。](images/img-01-8847f2.webp)

Grok Bot 现在可以在 iMessage 中使用。你可以直接在 Apple 的 Messages 应用中给你的机器人发消息，也可以把它加入与朋友的群聊。

## Grok Bot 在 iMessage 群聊中如何工作

在[今天分享的演示](https://x.com/bot/status/2135437161763844393)中，一群朋友正试图决定去哪里庆祝某人的生日。他们需要一个周六能坐下八个人的地方。

有人把 Grok Bot 加入对话，并发送消息：「Grok，帮我们找个地方。」

Grok Bot 通过 iMessage 投票（poll）给出三个选项。一个地点以 3 比 1 胜出，然后机器人给每个人发送一个包含周六晚上安排的链接。

视频还展示了直接给 Grok Bot 发消息时会发生什么。一个关于三月带狗去 Big Sur 的问题，会变成一份两晚行程、一次木屋预订，以及一个设置带上牵引绳的提醒请求。

> Grok Bot 现已加入 iMessage。  
>   
> 直接给你的 Bot 发消息，或者让它加入你与朋友的群聊。[pic.twitter.com/86Z2bnBH2k](https://t.co/86Z2bnBH2k)
>
> — Grok Bot (@bot) [2026 年 12 月 22 日](https://x.com/bot/status/2135437161763844393?ref_src=twsrc%5Etfw)

要在 iMessage 中试用 Grok Bot，请把 [Grok Bot for iPhone](https://apps.apple.com/us/app/grok-bot/id6794501026) [更新到最新版本](https://x.com/bot/status/2135437279543836762)。它是与普通 Grok 应用分开的独立下载。

## Grok Bot 与 ChatGPT dot、Instinct 一同进入 iMessage

本月早些时候，Grok Bot for iPhone [加入了 Apple Health 集成（integration）](https://9to5mac.com/2026/12/04/grok-bot-adding-apple-health-integration-in-latest-update/)。上周五，Grok Bot 增加了对 [CarPlay](https://9to5mac.com/2026/12/18/grok-bot-apple-carplay/) 的支持，此时距它在 [Apple Watch](https://9to5mac.com/2026/12/10/apple-watch-keeps-getting-smarter-as-grok-bot-arrives/) 上线才刚过一个多星期。

Grok Bot for Mac 在 11 月[获得了访问 Messages 的能力](https://9to5mac.com/2026/11/12/grok-bot-for-mac-adds-integration-with-apple-mail-messages-notes-and-more/)。今天的更新把这一点反过来。现在你可以用 Messages 与 Grok Bot 对话。

OpenAI 在 10 月为 ChatGPT dot [加入了 iMessage 和 RCS 支持](https://9to5mac.com/2026/10/28/openai-expanding-chatgpt-dot-access-to-imessage-and-rcs/)。你可以给你的 dot 发送照片或语音消息，让它用文字消息回复你最新进展。

你也可以给 [Instinct](https://instinct.com/) 发消息，它[本周加入了 Amazon 购物支持](https://9to5mac.com/2026/12/21/amazon-shopping-imessage-instinct/)。例如，问 Instinct 即将到来的旅行需要哪个电源适配器，它就能在 Messages 中直接推荐一款 Amazon 的产品。你仍然在 Amazon 上结账。
