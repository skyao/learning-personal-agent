---
title: "Grok Bot 接入 Apple Health"
linkTitle: "接入 Apple Health"
date: 2026-12-04
originalTitle: "Grok Bot adding Apple Health integration in latest update"
sourceUrl: "https://9to5mac.com/2026/12/04/grok-bot-adding-apple-health-integration-in-latest-update/"
author: "Zac Hall"
publisher: "9to5Mac"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-06
tags: [连接器, 隐私]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：直接下载全文后用 extract.py 以 div.container.med.post-content 抽取；删去文末推广区块（AirPods 等商品链接）；头图为 9to5Mac 的 Grok Bot 通用配图，已本地化。官方目前只有 X 帖（Lee Robinson 与 @bot 账号，12 月 4 日）与更新日志 RSS 中的 iPhone 1.30.0 条目，尚无官方文章；本文为关于该连接器的首篇一手媒体报道。原文全文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：9to5Mac 12 月 4 日报道，Grok Bot iPhone 应用在当日更新后可连接 Apple Health，Bot 可在用户允许时读取健康与健身数据来回答问题。连接器位于应用内 Connect apps 菜单的 iPhone 标签下，只有更新到新版后才会出现；接入时 Bot 在对话需要用到健康数据时才请求授权。应用内说明写道，Bot 可读取用户允许的健康数据，如心率、活动与睡眠，在用户提问时发送给 Grok 作答，且不会更改健康数据。Lee Robinson 当日在 X 上宣布了这一新增功能，官方 @bot 账号亦发帖确认，App Store 的应用描述也提及了该功能。文中将之与 ChatGPT Health 对照，并提到本周早些时候 Grok Bot 刚扩展了面向小企业的一批连接器。

**保留理由**：目前关于 Apple Health 连接器的唯一一手媒体报道（官方渠道只有 X 帖与移动端更新日志条目，尚无官方文章），核实了应用内入口、只读性质与数据流向；这是 Grok Bot 首次接入个人健康数据。

---

![](images/img-01-e212f6.webp)

Grok Bot 正在获得在 iPhone 上连接 Apple Health 的能力，让它的 AI 智能体（AI agents）能够使用你允许它读取的健康与健身数据来回答问题。

这个新连接器（connector）随今天的 iPhone 应用更新到来，在现有的 Calendar、Home、Reminders 等集成之外增加了 Health。

Lee Robinson [今天在 X 上宣布了这一新增功能](https://x.com/leerob/status/2128948536792473665)。

> Grok [@Bot](https://x.com/bot?ref_src=twsrc%5Etfw) 现在有了一个 Apple Health 连接器！[pic.twitter.com/M1vIlWKRe5](https://t.co/M1vIlWKRe5)
>
> — Lee Robinson (@leerob) [2026 年 12 月 4 日](https://x.com/leerob/status/2128948536792473665?ref_src=twsrc%5Etfw)

Grok Bot 的 [App Store 描述](https://apps.apple.com/us/app/grok-bot/id6794501026)也重点提到了连接 Apple Health，并向 Bot 询问步数、睡眠和锻炼情况的能力。

这个连接器只有在更新到今天的 Grok Bot 应用版本后才会出现。

更新后，用户可以在应用的「连接应用」（Connect apps）菜单的 iPhone 标签下找到 Health。

它的描述解释了如何请求访问权限：「当问题需要用到它时，Grok Bot 会在对话中请求。」

打开 Health 条目可以获得更多细节，了解这一集成做什么以及数据去往何处：

> Grok Bot 可以读取你允许的 Health 数据，如心率、活动和睡眠，在你询问相关内容时读取，并将其发送给 Grok 来回答你。它绝不会更改你的 Health 数据。

这一新增功能为 Grok Bot 回答问题提供了另一个个人上下文来源。

> iOS 上的 Grok Bot 现在可以连接 Apple Health。
>
> 用它来跟踪锻炼、同步来自其他应用的数据，并询问有关你健康的问题。[pic.twitter.com/mShmBd6gzw](https://t.co/mShmBd6gzw)
>
> — Grok Bot (@bot) [2026 年 12 月 4 日](https://x.com/bot/status/2128962106926243931?ref_src=twsrc%5Etfw)

## Apple Health 与 AI 系统

OpenAI 已经通过 ChatGPT Health 提供 Apple Health 集成，该功能[在 7 月以扩大的访问范围重新推出](https://9to5mac.com/2026/07/23/openai-relaunches-apple-health-connected-chatgpt-feature-with-expanded-access/)。

该功能让用户连接 Apple Health 和受支持的医疗记录，为 ChatGPT 提供更多与健康相关问题的上下文。

最近，[ChatGPT Health 扩展到了 Mac 应用、Dots 等](https://9to5mac.com/2026/11/19/chatgpt-health-feature-will-soon-work-with-mac-app-dots-more/)。

连接 Apple Health 仍然需要[通过 iPhone 上的 ChatGPT 进行设置](https://help.openai.com/en/articles/20001036-health-in-chatgpt)，但一旦数据同步，用户也可以从桌面应用询问有关它的问题。

本周早些时候，Grok Bot [扩展了它面向小企业的连接](https://9to5mac.com/2026/12/02/grok-bot-joins-chatgpt-and-claude-in-targeting-small-business-owners/)，重点推出了用于会计、销售、网店和广告的工具。

今天的更新把这一不断扩大的连接集合进一步带入个人健康与健身领域。

[Grok Bot 可从 App Store 获得](https://apps.apple.com/us/app/grok-bot/id6794501026)。
