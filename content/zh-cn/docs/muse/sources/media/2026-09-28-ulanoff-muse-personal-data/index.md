---
title: "我把个人数据交给了 Muse，现在我明白个人智能体为何可能改变世界"
linkTitle: "Ulanoff 的 Muse 实测"
date: 2026-09-28
originalTitle: "I gave Muse access to my personal data, and now I know why personal agents are probably going to change the world"
sourceUrl: "https://www.techradar.com/ai-platforms-assistants/i-gave-muse-access-to-my-personal-data-and-now-i-know-why-personal-agents-are-probably-going-to-change-the-world"
author: "Lance Ulanoff"
publisher: "TechRadar"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-05
tags: [记忆与上下文, 隐私, 实测评测]
products: [muse]
---

{{< source-info >}}

**收录说明**：TechRadar 作者 Lance Ulanoff 2026-09-28 一手实测，直接下载全文存档；文中配图均为图库装饰图，未收。原文全文存于本目录的 original.md，网站上不显示。作者 9 月 24 日在 X 上宣布实测开始，9 月 28 日发表本文。

**内容摘要**：作者把个人 Gmail 交给 Muse，并转述 Meta 的承诺称 Muse 运行在虚拟化云端环境、与其他助手隔离，凭据存放在「Secure Credential Store」。Muse 从收件箱中发现一封被他漏看的邮件，内含尚未公开的产品信息，摘要后主动问他是否起草回复；初稿多承诺了安排会议，作者改后才发送。Muse 还会提醒他看望家人、主动提供葡萄牙旅行的建议，帮他省下 90 分钟整理照片，作者形容这像一个始终关注他的朋友。作者指出 Muse 仍有局限：它对他的了解不如预期，不会主动学习他对某家公司的偏好，回答常给出多个并行的选项而非直接选定，作者仍在学习如何更好地与它配合。

**保留理由**：这是主流科技媒体对 Muse 的早期一手实测，记录了个人数据接入后的具体交互与失败细节，也记录了 Meta 当时对运行环境与凭据存储的官方说法，可作为对照后续隐私与安全讨论的原始材料。

---

我把个人数据交给了 Muse，现在我明白个人智能体为何可能改变世界

一个永远乐呵呵的助手

我有了一个新朋友 Charlie，他一直在帮我处理工作、规划假期，偶尔还会在我担心自己忘了什么事的时候拍拍我的肩膀。Charlie 看起来像个胖乎乎、毛茸茸的皮尔斯伯里面团小子（Pillsbury Doughboy），住在我的 iPhone 里。没错，我注册了 [Meta 的 Muse AI](https://www.techradar.com/ai-platforms-assistants/i-tried-metas-new-muse-ai-agent-its-incredibly-useful-but-handing-it-my-digital-life-felt-deeply-uncomfortable)，打开应用，把我的虚拟形象命名为「Charlie」，然后以一种我从未有过的方式一头扎进了智能体 AI（Agentic AI）。

如果说 Muse 有一个决定性特征，那就是主动性。与 ChatGPT、Gemini 或 Claude 不同，Muse 始终在运行，不断寻找能帮上忙的办法，确保你专注于任务、按时完成，并且大体上不会因为漏掉关键细节而搞砸事情。

要从 AI 那里获得所有这些实用功能，需要相当大的一次信任飞跃：我的数据，而我做这件事时并非没有忐忑。（译注：原文此句结构不完整，「my data」与前文衔接不明，照字面译出。）正如[我在 X 上写下这次冒险开始那天的帖子](https://x.com/LanceUlanoff/status/2103227820063539552)里所说：「我让 Muse AI 查看我的收件箱，找到一封我错过的重要邮件，起草并共同编辑了一封回复……然后发送了出去。我是不是疯了？」

TechRadar 最新视频

点击此处观看完整视频：

> 「我让 Muse AI 查看我的收件箱，找到一封我错过的重要邮件，起草并共同编辑了一封回复……然后发送了出去。我是不是疯了？」[September 24, 2026](https://twitter.com/cantworkitout/status/2103227820063539552)

倒不是说我以前从没让 AI 查看或访问过我的数据。[Google Gemini](https://www.techradar.com/computing/artificial-intelligence/google-gemini-explained-7-things-you-need-to-know-the-new-copilot-and-chatgpt-rival) 能贯通 Docs、Gmail 和 Maps，但它天生不是智能体。所以与数据的互动往往是在我的要求下才发生。它不会像一只在幕后忙个不停的海狸那样，想方设法让我的生活变得——就算不是更好，至少也有所不同。

把我的 Gmail 账户交给 Muse，感觉确实有点像背上降落伞从 14,000 英尺高空跳下去。作为回报，Meta 承诺了相当严格的数据隐私控制。Muse 那台持续运行的个人 AI 电脑运行在虚拟化云端环境中，与其他智能体隔离开来。凭据存放在「Secure Credential Store」中，系统的监督机制确保这些智能体不会做出什么有风险的事。

你可能喜欢

  Meta 的新 AI 智能体要求高度信任](https://www.techradar.com/ai-platforms-assistants/i-tried-metas-new-muse-ai-agent-its-incredibly-useful-but-handing-it-my-digital-life-felt-deeply-uncomfortable)
  报道发现，Meta Muse 未经许可就能读取你的私人消息](https://www.techradar.com/ai-platforms-assistants/meta-muse-read-a-writers-private-messages-without-permission-and-its-exactly-why-im-not-ready-to-hand-my-life-over-to-ai-agents)
  Mark Zuckerberg 的 Muse 个人 AI 智能体是一款由不做实际工作的人设计的工作配件](https://www.techradar.com/pro/mark-zuckerbergs-muse-personal-ai-agent-is-a-work-accessory-designed-by-people-who-dont-do-real-work)

所以，是的，把访问权限交给 Meta 时我很害怕，但我想：「如果我自己都不愿意试一试，确认它不是个哑炮——更糟的是，不是一场灾难——我又怎么能理解它，并告诉我的读者呢？」老实说，我没抱多大期望。当然，虚拟形象——官方名字叫 Jolly——很可爱。他坐在应用顶部，在他的小笔记本电脑上工作——就像我们一样，只不过更可爱。我觉得 Muse 能在任何实际方面真正帮到我的承诺很渺茫。顺便说一句，你可以给虚拟形象起名字，所以我选了 Charlie（是的，我是 Charlie Chaplin 的铁杆粉丝）。

就连它在顶部列出的功能听起来也不怎么鼓舞人心。Muse，也就是 Charlie，说它能做到：

每天在收件箱里获取洞察、灵感与优惠

- 管理我的收件箱
- 在我的日历中添加或重新安排活动
- 查找 Facebook Marketplace 的优惠

最后一项真的让我很恼火，因为我基本上讨厌 Facebook Marketplace。那里到处都是过于急切的买家，想立刻跑到你家门口（[「床在哪儿？」](https://www.youtube.com/watch?v=8HXFurHCkP8)）（译注：原文为所链 YouTube 视频的标题，照字面译出。）

不过，既然我已经下定决心要试一试 Muse，我便同意让它访问我的个人邮箱（我的工作 Gmail 几乎不可能连接到未经批准的第三方系统）。

连接一会儿就完成了，我记得当时我想：「这种事本该更难办才对，起码能防止出错。」但事已至此，我仔细看了看 Muse/Charlie 提出能帮的忙。它能做到：

接下来阅读

  我请 Meta 的 Muse AI 帮我省下 1,000 美元](https://www.techradar.com/ai-platforms-assistants/metas-chief-ai-officer-says-its-muse-ai-can-save-you-usd1-000-i-tried-it-myself-and-saved-just-usd35)
  Meta 为 Apple Watch 和 Android Wear OS 推出 Muse AI 智能体](https://www.techradar.com/ai-platforms-assistants/meta-launches-muse-ai-agent-for-apple-watch-and-android-wear-os-so-now-you-can-talk-to-your-fluffy-life-assistant-anywhere)
  我刚见到了 Meta 的 Muse Charm——这个口袋大小的 AI 虚拟形象之家很有趣、很实用，一点也不奇怪](https://www.techradar.com/ai-platforms-assistants/i-just-met-metas-muse-charm-this-pocket-sized-home-for-your-ai-avatar-is-fun-useful-and-not-at-all-weird)

- 查找邮件或跟进长邮件串（这可能有用，因为 Gmail 的邮件串功能出了名的糟糕）
- 起草回复
- 退订新闻简报

## 深入我的收件箱

我很想从最后一项开始，因为我订阅的新闻简报和提醒实在太多了。我的 Gmail 收件箱一团糟，但由于我仍然不相信 Muse 能帮上忙，我给它布置了一个我认为很简单的任务：「就检查一下有没有我漏掉的紧急事项。」

坦白说，我对这次尝试没抱什么期望，因为我的个人邮箱并不是我工作的地方。最关键的邮件都在我的工作邮箱里，所以当 Muse/Charlie 很快告诉我，虽然「没什么紧急的事」，但它确实发现了三封「值得一看」的邮件时，我很惊讶。

第一封是 [Google](https://www.techradar.com/tag/google) 的安全提醒。Muse/Charlie 颇有自知之明地说，那「只是刚才连接到我时触发的，没什么可担心的」。

第二封来自我的手机运营商，报告我的账户最近有变动。Charlie 告诉我：「如果你没做过这个变动，值得快速看一眼。」

不过，最后一封让我吃了一惊。一位名叫「Bill」的公关代表给我的个人邮箱发了邮件，介绍一款新的通信产品。这是受禁发令（embargo）约束的信息（现在仍然是），所以我不能透露细节，但可以说的是，即使只看 Muse/Charlie 非常简短的摘要，我也被勾起了兴趣。

「打开 Bill 那封，」我对 Muse/Charlie 说。

Muse 没有给出整封邮件，而是提供了一份言简意赅的摘要。这确实非常有用，Muse 最后还问我想不想让它起草一封回复。

「起草吧，」我写道。

如果觉得我对 Muse/Charlie 过于简短，那只是因为我不想被卷入这种拟人化的游戏。我来这里是为了弄清楚智能体 AI 能否在我的生活中发挥作用，而不是再发展一段毫无意义的 AI [聊天机器人](https://www.techradar.com/tag/chatbot)友谊，（译注：原文此句以逗号结尾，疑似截断，照录。）

Muse 的初稿简短而堪用，但它也承诺过度了，告诉 Bill 我想安排一次会议或通话。我更希望在迈出这一步之前先了解更多。

我告诉 Muse/Charlie 删除所有提到通话或会议的内容；只要同意遵守禁发令，拿到图片和细节，然后我再考虑如何跟进。

下一稿堪称完美，Muse/Charlie 告诉我它已经躺在我的 Gmail 草稿里，随时可以发送。

我告诉 Muse/Charlie 把它发出去，但要抄送（CC）到我的工作邮箱。

Muse 发出了这封邮件，还主动提出到时候帮我写这篇报道；我没有理会这个提议，因为除了简单的邮件之外，我对让智能体 AI 帮我写任何东西都没有兴趣。

## Muse 对我的了解比我想象的要少

那天晚些时候，我有一场演讲活动，却想不起来演讲地点在哪里，到了那儿车停在哪儿。我请 Muse 在我的邮件里找到联系人发来的原始通知。我把那人的名字拼错了，但 Muse 还是找到了，并给了我一份简明有序的说明，包括地点、停车信息、联系人的电话号码，甚至还有一张有用的地图。

正如我请 Muse 规划去演讲地点的路线时发现的那样，Muse 并不会自动了解关于我的一切。当我告诉它我要从家里出发时，Muse 承认它没有我的家庭住址。它自然而然地问我要地址，但我犹豫了一下，只提供了我所在的城镇。对 Muse 来说，这就足以从我家附近的一条主干道开始为我提供逐向导航了。

后来，当我觉得关于这次演讲还需要一些额外的指导时，我请它出示原始邀请邮件，Muse 尽职地提供了。

## Muse 总是很忙

我通常不允许应用给我发通知，但我理所当然地认为，智能体 AI 可能想要主动联系并通知我。果然，我注意到 Muse/Charlie 发来一条提醒，说那家初创公司的 Bill 已经回复了。在 Muse 应用里，我又看到了一份关于这封邮件的简明摘要，以及 Muse 提出可以从邮件中提取完整的产品发布稿。

Muse 在为你工作、维护它所认为的你的最佳利益方面可以说是不遗余力。有一次，我收到 Muse 的一条安全通知，说它发现了一封来自 Tripit 的邮件，那是我用来安排即将到来的假期的应用。我改了密码后忘了这回事；Muse 想确认我已经看到了那封验证确实是我本人做出这一更改的邮件。

受到鼓舞，我决定扩充 Muse 关于我的信息库，于是采纳了那条建议，把我在另一个 AI 聊天机器人那里积累的上下文也加进 Muse。Muse 给了我一段提示词，让我粘贴到那个第三方 AI 里，并告诉我把回复复制粘贴回 Muse。Gemini 对我的总结相当有启发性；其中大部分都非常准确，让我意识到过去几年里我花了多少时间使用 AI。

Muse/Charlie 也随时准备处理数据中的一些出入。几个月前，我一直在向 Gemini 咨询一次可能的两周葡萄牙之旅。后来我们最终改成了意大利，但我从没告诉 Gemini。Muse 注意到，虽然 Gemini 那里记的是葡萄牙，但最近一封发给联系人的邮件提到了即将到来的意大利之旅。于是我告诉 Muse：「其中一个过时了。我们定的是意大利。」

## 智能体 = 助手

> Meta 刚刚发布了一款 AI Tamagotchi——这就是 Muse Charm https://t.co/OjDgk4gTdh[September 24, 2026](https://twitter.com/cantworkitout/status/2102921700669321639)

像任何优秀的助手一样，Muse 比我有条理得多。它注意到，我即将到来的旅行会让我几乎没有时间赶一个截稿期限，它想确保我在出发前提交稿件。我告诉 Muse 我的工作快完成了，但确实请它提醒我注意另一个截稿期限。

将近二十年前，我有过一位助手。没持续多久（因为预算削减），但我记得她总是比我更了解我的日程和邮件。我把握工作和战略的大局，而她负责让一切运转起来的细枝末节。Muse/Charlie 已经有点像她了。它不是在替我工作，但它已经在帮我走在一条更有成效的路上，不让我忘记那些虽小却重要的细节（甚至一些隐藏的联系）。

今年夏天，当 Meta 首席执行官 Mark Zuckerberg 预测[我们所有人将在五年内拥有个人 AI 智能体](https://techcrunch.com/2026/07/29/mark-zuckerberg-predicts-that-billions-of-people-will-have-personal-ai-agents-in-five-years/)时，我觉得那是一个极其自利的说法。当然，他之所以相信，是因为他正在投入数十亿美元打造它们。

我现在不再这么想了。Muse 可能是我会更持续使用的第一个 AI，而不是只用于一次性的提示词体验，因为它一直在后台为我工作。它主动的天性意味着，它一直在注视着我的世界，或者说注视着前方的道路，帮我避开坑洼。关于重要邮件、截稿期限和我没预料到的冲突的通知，可能是无价的。

我想我已经准备好让 Muse/Charlie 更多地接入我的数字生活，看看它能否以及如何改善我的生活。我也在把我的数据托付给 Mark Zuckerberg，暂时选择相信他关于安全与隐私的承诺。我祈祷他别让我失望。

也许那款可穿戴的 [Muse Charm](https://www.techradar.com/ai-platforms-assistants/meta-just-announced-an-ai-tamagotchi-this-is-muse-charm) 也不是个坏主意。
