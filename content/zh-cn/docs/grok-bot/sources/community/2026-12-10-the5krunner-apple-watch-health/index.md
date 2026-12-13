---
title: "Grok Bot 上 Apple Watch：更好的智能体，更差的教练"
linkTitle: "Grok Bot 手表与健康数据"
date: 2026-12-10
originalTitle: "Grok Bot on Apple Watch – better agent, worse coach"
sourceUrl: "https://the5krunner.com/2026/12/10/grok-bot-apple-watch/"
author: "tfk the5krunner"
publisher: "the5krunner"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-12
tags: [设备, 隐私, 安全]
products: [grok-bot]
updatedAt: 2026-12-12
dateNote: "2026-12-10 发布，页面标注 2026-12-12 更新"
---

{{< source-info >}}

**收录说明**：原站直接下载返回 403，Wayback 无快照；全文经页面文本抓取取得，去掉文末联盟推广区块与作者介绍。作者明确承认未确认手表端实际暴露多少功能，文中无一手实测过程；训练用途为作者据 xAI 隐私政策的推断，非官方确认。原文存于 original.md，已翻译。

**内容摘要**：文章梳理 12 月 10 日 watchOS 应用与此前 iPhone 版 Apple Health 连接器：Bot 经授权可读步数、睡眠、心率、静息心率并作解释，不能写回 Health，手表主要作下达/批准任务的入口。作者核对 App Store 隐私标签，指出 Grok Bot 声明 Health and Fitness 数据与用户身份关联，而 Grok 聊天应用的标签未提健康数据；SpaceX/xAI 未公布 Health 数据的保留期限，也未作「不用于训练」的承诺，作者据 xAI 隐私政策推断其可能落入默认训练范围。

**保留理由**：已收 9to5Mac 稿只报 Apple Watch 上线；本文是独立的隐私标签与训练政策核查，补上了 Health 数据去向这一官方未披露点，且作者把推断与事实分开标注。

---

Grok Bot 现在上了 Apple Watch，它是一个有能力的助手，能以 Claude 和 Siri 做不到的方式替你行动，但作为训练伙伴，它还不如你已经戴在手腕上的那块表（译注：原文为 "for training"，此处指运动训练，与下文的模型训练相区别）。更糟的是，没有人确切知道 SpaceX 是否会拿你的 Apple Health 数据训练它的模型，尽管愤世嫉俗的人会知道答案。

![在 watchOS 下运行于 Apple Watch 的 Grok Bot 智能体应用](images/img-01-606cd5.avif)

## 新增了什么

12 月 10 日的一次 Grok Bot 更新增加了 watchOS 应用，距 iPhone 应用获得 Apple Health 连接器（connector）六天。你给 Bot 一项任务，它登录你的账号与网站，并在你关闭应用后继续工作。手表充当遥控器，所以你说出指令，工作在别处的计算机上完成。

经你许可，Bot 从 Apple Health 读取步数、睡眠、心率与静息心率，并解释这些数字说明了什么。它不能向 Health 写回任何内容。

应用可免费下载，但 Bot 只在付费套餐上工作。

Claude 更早登上 Apple Watch，对 Apple Watch 上 Claude 的测试展示了它如何处理来自其他训练应用的数据。

## Grok Bot 还是 Grok 应用？

SpaceX 现在销售两个名字里带 Grok 的应用。Grok 应用是聊天机器人，带语音模式、图像与视频生成，以及 X 的实时搜索。Grok Bot 是智能体应用，与 Cursor 团队一起打造，通过任务（job）自行工作。

这条界线正在模糊，因为 Grok 应用现在也能设置 Bot，并把健康数据列入 Bot 可用的手机连接器。它们的隐私标签仍然不同。Grok Bot 声明 Health and Fitness 数据与你的身份关联，而 Grok 应用的标签完全没提健康数据，尽管它涵盖位置与财务信息。

## 谁拿到你的 Health 数据？

涉及的每一方都归 SpaceX 所有。开发 Grok 的 xAI 于 2025 年与 X 合并，并在 2026 年 2 月并入 SpaceX。SpaceX 随后于 2026 年 8 月 14 日完成对 Cursor 开发商 Anysphere 的 600 亿美元收购，这就是 Grok Bot 的条目把 X Corp 列为销售方、在版权行写 Anysphere 的原因。

当你询问自己的睡眠或心率时，应用把你允许的 Health 数据发送到 Grok 的服务器，以便回答你。Grok Bot 的 App Store 条目上的隐私标签称，购买数据与使用数据可能被用于跨其他公司拥有的应用与网站追踪你。

- 没有公布发送给 Grok 的 Health 数据的保留期限。
- 在 Health 应用中关闭访问会停止以后的读取，但不会删除已经分享出去的内容。
- 同一批 Bot 还持有你邮箱、日历与工作工具的登录。

## 它会训练 Grok 吗？

没有人说过。

OpenAI 声明连接到 ChatGPT 的 Apple Health 数据不用于训练其模型，并把健康相关聊天放在单独的区段。Grok Bot 没有就 Health 数据作出同等声明。

xAI 的隐私政策允许把你分享的提示词、文件与其他材料用于训练，除非你在设置中选择退出。没有为健康读数公布单独的规则，所以它们一旦进入 Bot 对话，似乎就落入同一政策之下。2024 年，Elon Musk 说上传到 Grok 的医学图像会帮助训练它。

## Grok 为什么来晚了

ChatGPT 与 Claude 都比 Grok Bot 更早连接 Apple Health。Claude 的 Apple Watch 应用也更早，于 12 月 1 日到来，而且它在包括免费版在内的每个套餐上都能用，而 Grok Bot 没有免费套餐。Grok Bot 是为办公工作打造的，例如收件箱分拣、销售外联与报销。健康与手表来得更晚。

## Grok Bot 能做到而手表上的 Claude 做不到的事

Apple Watch 上的 Claude 是一次语音对话。如果你允许，它可以读取你的位置、日历与提醒，但它不能创建或更改事件或提醒。Grok Bot 的手机连接器可以发送消息、添加日历事件，它的 Bot 在你停止说话后继续在云计算机上工作。散步时，你可以让 Bot 找一个理疗预约，或去追问一个比赛报名，稍后再取结果。

我还没有确认手表应用本身暴露了其中多少功能，所以把手腕当作启动与批准任务的地方。

## Grok Bot 对 Siri

Siri 是更好的训练伙伴，因为它内建于 watchOS，不花钱，也不需要与第三方分享数据。它的 Workout Buddy 会参照你的配速、距离与锻炼历史，在一节训练中全程指导你，即使 iPhone 不在身边。Grok Bot 只在你要它读时才读 Health 数据，所以它是在事后回顾一次训练，而不是在你训练期间指导你。

它读取的四种数据类型也不包含 HRV、训练负荷与跑步功率，而 WHOOP、Bevel 与 Garmin 已经把这些转成准备度建议。Grok Bot 领先的地方是跨网站与账号的多步任务。

## 结论

- 如果你已经为工作付费使用 Grok Bot，手表应用是离开办公桌时交接任务的一个便捷方式。
- 不要为了教练目的连接 Apple Health，因为你的手表平台或恢复手环已经把这件事做得更好。
- 如果你还是要连接，只允许你需要的数据类型，并在 Grok 的设置中关闭模型训练。
- 只有在 SpaceX 公布针对 Health 数据的不训练承诺之后，才分享更多。

## 快速回答

**Grok Bot 能在 Apple Watch 上使用吗？**

能。Grok Bot 有一个 watchOS 应用，你从配对 iPhone 上的 Watch 应用安装它，它的 Bot 需要付费的 Grok Bot 套餐。

**Grok Bot 和 Grok 应用是同一个吗？**

不是。Grok 应用是带语音、图像生成与 X 搜索的聊天机器人。Grok Bot 是一个单独的智能体应用，会登录你的账号并执行任务，不过 Grok 应用现在也能设置 Bot。

**Grok Bot 能读取哪些 Apple Health 数据？**

它读取步数、睡眠、心率与静息心率，并且只读你在 Health 应用中允许的类型。它不能更改或添加 Health 数据。

**Grok 会用我的 Apple Health 数据训练模型吗？**

SpaceX 没有说过。xAI 的隐私政策允许把分享的材料用于训练，除非你选择退出，所以在连接 Health 之前，先在 Grok 的设置中关闭训练。

**我能删除已经发送给 Grok Bot 的 Health 数据吗？**

在 Health 应用中关闭访问会停止以后的读取，但不会移除已经分享出去的数据。

来源与原创研究：the5krunner 与 Gadgets & Wearables

最后更新于 2026 年 12 月 12 日，更新者 tfk the5krunner
