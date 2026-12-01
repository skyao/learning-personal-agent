---
title: "Instinct AI 评测：测试 100 亿美元的个人智能体"
linkTitle: "AI by Aakash：一周实测"
date: 2026-09-18
originalTitle: "Instinct AI Review: Testing the $10B Personal Agent"
sourceUrl: "https://www.aibyaakash.com/p/instinct"
author: "Aakash Gupta"
publisher: "AI by Aakash"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-11-30
tags: [实测评测]
products: [instinct]
---

{{< source-info >}}

**收录说明**：本轮检索新发现的漏网补收（原文 2026-09-18，超出本轮窗口）。经 Substack API（/api/v1/posts/instinct）取正文全文；本期通讯开头的会议推广与「本周要闻」栏目与 Instinct 无关，未收入，文末订阅提示、播客附言与分享链接也已删去，截图共 14 张已本地化。原文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：作者 Aakash Gupta 用了一周 Instinct：它由 23 岁的 Noah Shinn 创立，2026 年 2 月进入邀请制内测，4 月以 5,000 万美元估值完成种子轮，8 月初爆红后 Kleiner Perkins 领投 A 轮、估值 5 亿美元，8 月底 B 轮估值 25 亿美元，目前正洽谈以约 100 亿美元估值的新一轮融资。实测部分包括：用 Trusted People 与朋友的 Instinct 协调野餐与接送、用自有邮箱处理播客邀约跟进、只把 Substack 凭证放入 Vault 并用 1Password 同步、设每日简报推送博客数据洞察、给它一张限额卡专付 API 费用并设月度上限，以及分享位置后让它订披萨。作者也提醒了两点风险：有用户因智能体订错航班承担了 200 美元误机费，网站难以区分智能体与爬虫，操作过猛可能导致账号被封。结论是他打算主力使用 Instinct，但 100 亿美元估值是否合理仍需观望。

**保留理由**：个人通讯作者一周一手测试，带截图记录了 Trusted People 野餐协调、每日简报、披萨下单与限额卡管控等已有收录中没有的用法，并给出了从 5,000 万到 100 亿美元的完整融资时间线。

---

Instinct 是一款邀请制的个人智能体，正在爆红。人们称它为普通人用的 OpenClaw / Hermes。它正在洽谈一轮 100 亿美元的融资。

而这一切最疯狂的部分是？它才刚刚在 4 月由一位 23 岁的创始人创立。

我花了一周时间测试它。在今天的深度解析中，我会讲讲这个产品的故事，并给出我的看法。

## Instinct 深度解析

Instinct 正在[席卷](https://x.com/noahrshinn/status/2092691344456351744?s=20) X。

它是一款邀请制的智能体，在你的 iMessage 或 WhatsApp 里工作，了解你在做什么、什么对你重要。

但一款估值约 100 亿美元、还没触达大众的邀请制产品，听起来就像 2020 年的 Clubhouse 泡沫。

*它真的值得这么火吗？*

### 今日文章

*我们会调查关于 Instinct 你需要知道的一切：*

1. Instinct 的故事
2. 如何把它设置好
3. 最强大的用例
4. 从 Instinct 得到的产品启示
5. 它与其他 AI 工具相比处于什么位置

![](images/img-01-c554a0.png)

### 1. Instinct 的故事

[我](https://x.com/aakashgupta/status/2099936077343596774?s=20)[本](https://x.com/aakashgupta/status/2099639599031374154?s=20)周在旧金山[参加](https://x.com/aakashgupta/status/2100001215430230289?s=20) [DreamForce](https://x.com/aakashgupta/status/2100001215430230289?s=20)，我交谈过的每个人都在谈论 Instinct。

它的故事相当传奇。

Instinct 由 23 岁的创始人 Noah Shinn 开发。

![Noah Shinn](images/img-02-355e36.jpg)

如果你觉得这个名字耳熟，那是因为他就是[Reflexion 论文](https://arxiv.org/abs/2303.11366)的作者，那是 2023 年被引用最多的智能体论文之一。

他在智能体还没火起来的时候就写了这篇论文，当时他才 20 岁。所以他在 2026 年依然走在智能体前沿，也就不足为奇了。

写完 Reflexion 论文后，他曾在 Bret Taylor 创办的 Sierra 短暂工作过。

2025 年，他离开去创办自己的公司。从那以后，一切都以闪电般的速度发展：

- 2026 年 2 月，他以邀请制内测的形式发布了 Instinct。
- 2026 年 4 月，他注册了 Instinct 的母公司（Spear Street Technology Inc），并以 5,000 万美元的估值完成了一轮种子融资。
- 2026 年 8 月初，Instinct 大规模爆红。Kleiner Perkins 领投了 A 轮融资，估值 5 亿美元。
- 2026 年 8 月底，也就是几周之后，Instinct 完成了 B 轮融资，估值 25 亿美元。
- 现在，他们正在洽谈一轮大规模的新融资，目标估值 100 亿美元。

它在 7 个月里实打实地从 0 走到了 100 亿美元。

*让我们来看看。*

### 2. 如何以最佳方式完成设置

上手流程是 Instinct 的神奇之处的一部分。它只有 3 步，不到 1 分钟就能完成。

1. 拿到一个邀请（如果你想要我的一份邀请，请回复这封邮件并说明原因）
2. 授予它 Google Workspace 权限（这些权限看起来吓人，但如果你想体验它的强大功能，基本上是必需的）：

   ![](images/img-03-eb9c48.jpg)
3. 设置你的 iMessage 或 WhatsApp（这绝对是必需的）：

![](images/img-04-8c858a.jpg)

然后就可以开始用了！就是这么简单。神奇的是，它立刻就能带着上下文行动。

我的 Instinct 甚至在我还没让它做任何事之前就接下了第一个任务：

![](images/img-05-dad283.jpg)

要想设置得更好，可以前往 app.instinct.co，然后

1. 连接你希望智能体能够访问的其他相关工具：

![](images/img-06-053393.jpg)

caption...

2. 如果你希望它能替你执行操作，就连接你的信用卡或登录凭证

![](images/img-07-755612.jpg)

*这样就搞定了。*

### 3. 真实生活中的用例

这些用例确实多种多样。下面是我测试过、喜欢的几个：

#### 用例 1——私人礼宾（Personal Concierge）

Instinct 真正的强大之处不在工作上，而在个人生活上。你几乎可以用它做任何事：只接受电话预订的餐厅、牙医候诊名单、有线电视账单。

有好几次，我在 iMessage 里提出请求，Instinct 打了电话，然后我在同一个聊天里收到了确认：

![](images/img-08-c0a08c.jpg)

#### 用例 2——可信联系人网络（Trusted Person Network）

这是我最喜欢的 Instinct 功能之一。你可以把朋友加进可信联系人（Trusted People）。然后，你的 Instinct 会和他们的 Instinct 对话。我用它来计划了一次野餐，包括接送安排：

![](images/img-09-d6154c.jpg)

![](images/img-10-d108f1.jpg)

#### 用例 3——自有邮箱（Own Email）

起初，我用 Instinct 来管理我正在录制的播客的预约跟进。但这些跟进越来越多。

我让 Instinct 用它自己的收件箱处理这些事，只在需要我的时候才提醒我：

![](images/img-11-938730.jpg)

它用的是自己的邮箱地址，不需要我参与。（译注：原文为 "It used its own email address without me."，"without me" 语义含糊，或指「不用我提供自己的邮箱」，或指「不用我插手」。）

#### 用例 4——保险库（Vault）+ 1Password + 仪表盘洞察（Dashboard insights）

这听起来很疯狂。但你可以把 1Password 同步到 Instinct 来共享凭证。

下面是我实际的做法。我只把 Substack 放进保险库（Vault），别的什么都没放。没有银行、没有主邮箱密码、没有社交账号。这是一家 4 月才注册成立的公司。我把它当作一个只拿到一个房间钥匙的承包商，而不是整栋房子的钥匙。

就凭这一个凭证，我设置了一份每日报告，在 WhatsApp 里向我发送关于博客表现的洞察：

![](images/img-12-668452.jpg)

#### 用例 5——Stripe Link / 限额卡（spend-limited cards）

AI 工具的账单会悄悄上涨，所以我告诉 Instinct 只用一张限额卡来充值 API 额度，为 OpenAI / Anthropic / Cursor / OpenRouter 设定严格的月度上限，跟踪用量，并在每次充值前提醒我。

它真的能做到这一切。

#### 用例 6——iMessage 位置共享（Location on iMessage）

我和 Instinct 分享了位置，让它订披萨。它做到了：

![](images/img-13-193c95.jpg)

![](images/img-14-5d5f17.jpg)

你没法让 Claude 或 ChatGPT 做这件事。它们就是没有这么独立、这么善于解决问题，也不是为帮你处理信用卡使用这类事而打造的。

*这就是 Instinct 的强大之处。*

#### 注意事项（Cautions）

在你全身心投入之前，有两件事我想提醒一下。

1. 我看到过[报道](https://www.theatlantic.com/technology/2026/09/instinct-ai-personal-assistant-credit-card/688607/)，有用户因为智能体订错航班而承担了 200 美元的误机费（no-show fees）。这就是我只给它一张限额卡的原因。
2. 互联网本来就是为了把机器人挡在外面而建的，网站分不清你的智能体和爬虫（scraper）。如果 Instinct 在你的账号上操作过猛，你的账号可能会被封。

### 4. 从 Instinct 得到的产品启示

Instinct 在 5 个关键方面胜出：

1. **无 App（No app）**——聊天就是整个产品，所以你永远不需要打开一个新的 App
2. **拟人化交互（Human-like interaction）**——它像人一样使用 iMessage / WhatsApp，细到表情回应和语音消息
3. **记忆（Memory）**——Instinct 的记忆在任务之间持续存在，它在你开口之前就开始工作
4. **多人模式（Multiplayer）**——可信联系人网络是一个极强的差异化卖点。没有其他产品能让我的智能体和朋友的智能体对话
5. **通话（Calls）**——这可能是杀手级功能。和 [Muse](https://techcrunch.com/2026/09/17/rival-ai-agents-instinct-and-metas-muse-both-add-the-ability-to-make-calls/) 一样，Instinct 会替你打电话

这些功能大多在别处也存在。但 Instinct 把它们装进了一个非常易用的产品里。而且免费。

这确实很特别。但这应该让你心存怀疑。我们还不知道他们将如何赚钱。免费加上 100 亿美元的估值，可能是 Facebook 的剧本……也可能是 Clubhouse 的剧本。

### 5. 它与其他工具相比处于什么位置

Instinct 最大的竞争对手是 Meta 的 Muse，我下周可能会写它（如果没有其他大新闻的话）。那么，Instinct 与我们在这份通讯里介绍过的其他工具相比，处于什么位置呢？

我的看法是：

- 用 Instinct 处理基于文本的简单 AI 任务。
- 用 [Grok Bot](https://www.aibyaakash.com/p/grok-bot) 获得应用内的智能体能力。
- 用 [Hermes](https://www.aibyaakash.com/p/hermes-agent) 获得自动更新的智能体和机器人模式。
- 如果你想追求全功能的智能体体验，就用 [OpenClaw](https://www.aibyaakash.com/p/openclaw-fka-moltbot-fka-clawdbot)。

**我打算主力使用 Instinct。它就是这么好。**

至于工作任务呢？在那方面，[Claude Code](https://www.news.aakashg.com/p/claude-code-v21-is-insane-ai-update) 仍然是我的首选工具。

### 结语

*那么，Instinct 会是下一个 Clubhouse 吗？*我不这么认为。

Clubhouse 是可以被复制的。Twitter 一复制它，它就死了。

Instinct 没那么容易被复制。你用得越久，它就越好。所以即使你复制了这些功能，你也复制不了一个人六个月的生活积累在产品里的部分。

至于这是否值 100 亿美元，则是另一个问题。这个估值是在赌它会在 Meta 和 Apple 醒悟之前成为你生活的默认入口。

有些风险投资人愿意下这个注，但我更愿意在场边观望。

*下周见，*

*Aakash*
