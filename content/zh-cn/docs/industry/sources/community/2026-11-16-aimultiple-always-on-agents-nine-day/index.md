---
title: "AIMultiple 九日实测：四款常驻智能体的定时任务对照"
linkTitle: "九日定时任务实测"
date: 2026-11-16
originalTitle: "Always-On Agents: Claude Duet vs Dots vs Grok Bot"
sourceUrl: "https://aimultiple.com/always-on-agents"
author: "Berk Kalelioğlu"
publisher: "AIMultiple"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-11-30
tags: [实测评测, 持续执行]
products: [dots, grok-bot, claude-duet, muse]
---

{{< source-info >}}

**收录说明**：直接下载全文；删去页首导航、作者卡片、文末推广与“引用本研究”格式块，保留参考文献列表。文中两张对照表（Always-on AI agents comparison、Feature comparison）为客户端渲染的交互组件，静态页面只剩占位，未能随文存档；基准结果表、方法、价格要点与各产品简介已全文存档。九日测试覆盖 Dots、Grok Bot、Duet 与 Hermes；Muse 只出现在产品简介与价格部分，未参加本次测试。无图片。

**内容摘要**：研究机构 AIMultiple 于 11 月 4 日起连续九个工作日，给 Dots、Grok Bot、Claude Duet 与 Hermes Agent 各一个 Gmail 邮箱与同一份工作说明：每天 06:00 检查六个 AI 基准网站的新内容并写报告，10:00 事实核查一批页面；其间不与智能体对话、不改设置。47 条新内容中 Hermes 抓到 24 条最多，但其报告列出 1,099 项、其中 824 项来自同一网站的社区投稿，且中位耗时 162 分钟、有一天超时 5 小时；Grok Bot 抓到 22 条、Dots 21 条、Duet 12 条；Dots 与 Grok Bot 跑完了全部 18 次定时任务。文中还记录了各产品在测试中的具体表现，如 Duet 六天无人回复后自行暂停、Hermes 磁盘写满 25 GB、Dots 事后回去改写报告并推翻一条结论。

**保留理由**：首个连续九天、不干预的定时任务实测，直接对照四款常驻智能体的发现率、噪声与耗时，并附方法与原始数据下载；Duet 自行暂停、Hermes 磁盘写满等细节是已收资料没有的一手观察。

---

常驻智能体（Always-on agents）在你关闭应用后仍会继续工作。它们按计划启动任务，需要你做决定时会发消息通知你。我们对 OpenAI Dots、Grok Bot、Claude Duet 与 Hermes Agent 做了基准测试。每款智能体在每个工作日都要在真实网站上完成相同的两项任务。

## 常驻智能体基准测试结果

各智能体抓到的新内容占比

*六个 AI 基准网站上的新文章、基准与方法变化，2026 年 11 月 4 日起的 9 个工作日。总数为任一智能体报告的或我们每日爬取发现的全部新内容。

各智能体抓到的新内容占比

| 名称 | 抓到 |
| --- | --- |
| Claude Duet | 0.26 |
| OpenAI Dots | 0.45 |
| Grok Bot | 0.47 |
| Hermes Agent | 0.51 |

最近更新：2026 年 11 月 16 日。每个工作日 06:00 UTC，每款智能体检查六个 AI 基准网站的新内容并给我们写一份报告；10:00 UTC 对一份 aimultiple.com 页面清单做事实核查。

- Hermes Agent 抓到最多，24 条，报告共列出 1,099 项；Grok Bot 的 22 条来自 33 项，Dots 的 21 条来自 42 项，Claude Duet 的 12 条来自 22 项。
- 47 条新内容中，24 条各只被一款智能体发现，其中 11 条由 Hermes Agent 独家发现；四款智能体都发现的只有 3 条。
- 这些数字来自自动标注，我们的人工核查仍可能让这些数字上升。

从开始到保存报告的中位分钟数

| 名称 | 竞品监测 | 事实核查 |
| --- | --- | --- |
| Hermes Agent | 162 | 56 |
| Grok Bot | 13 | 17 |
| Claude Duet | 11 | 13 |
| OpenAI Dots | 4 | 4 |

- Hermes Agent 的监测报告 11 月 4 日在开始后 42 分钟送达，11 月 10 日则在开始后 209 分钟；11 月 16 日用了五小时，超过了我们四小时的上限。其他智能体的每份监测报告都在 33 分钟内保存。
- 事实核查的评分将在我们人工核查完报告的问题后公布。

Dots 与 Grok Bot 跑完了全部 18 次定时任务，Hermes Agent 与 Claude Duet 各漏掉了一些：

## 各智能体在测试中的表现

### OpenAI Dots

设置 Dots 只需点几下。它使用 ChatGPT 自带的 Gmail 与 Drive 连接，无需 Google Cloud 项目。在我们还没发出工作说明之前，它就在 Drive 里找到了共享的规则文档并主动提出帮忙。

遇到页面无法完整读取时，它会在报告中说明，而不是跳过该网站。它还会回去修改已经保存的报告：11 月 13 日，它在开始后两个半小时重写了事实核查报告，推翻了两条结论中的一条，并在周六又补充了第三条结论。

### Grok Bot

Grok Bot 首先让我们给它起个名字。它提示其例行任务「可能延迟启动最多 15 分钟」，并告诉我们它只接受来自 @aimultiple.com 地址的邮件指令。有两次，它把事实核查报告的标题和第一个问题写在了同一行；11 月 11 日，它为六个页面只保存了一个标题。

### Claude Duet

Duet 使用整个 Claude 账号的应用连接，因此除了自己的邮箱外，还能访问账号所有者的邮件与 Drive。我们没找到将其限定到一个邮箱的设置，于是在工作说明中写明了邮箱。

第一天，它停下了事实核查，在聊天中问如何打开规则文档。它拒绝接受邮件发来的指令，理由是任何人都可以冒充编辑。报告中的每个链接都经过 google.com 跳转。

Duet 每天早上还会给账号所有者发消息提建议。六天无人回复后，它表示将暂停签到（译注：原文为 "it said it would pause its check-ins"，此处指上文每天早上发给账号所有者的建议消息），11 月 11 日，两项任务都没有运行。

### Hermes Agent

Hermes Agent 需要我们自己的 Google Cloud 登录应用、一个交给智能体的密钥文件，以及粘贴到聊天中的登录码。我们新建的 Hermes Cloud 服务器运行在 GLM 5.3、中等推理档位，只有配置编辑器会显示推理设置，仪表盘表单里没有。

它把监测拆成六个子智能体，每个负责一个网站。服务器在 2 GB 与 4 GB 两种规格上都停滞了（译注：原文为 "The server stalled on the 2 GB and 4 GB sizes"，未说明 "sizes" 指内存还是服务器规格），11 月 3 日 Hermes 暂停了自己的日程。它还每天保存一个网站的原始数据，直到 11 月 5 日 25 GB 磁盘写满。

其 1,099 项中的大部分（824 项）来自某网站社区页面的用户提交测试提示词，其他智能体都没有报告这些。在事实核查报告中，它把图表提示（tooltip）逐行复制为引文。

### OpenClaw

我们把 OpenClaw 从结果中剔除了。它是唯一运行在我们自己服务器上的智能体，几个网站屏蔽了这台服务器，因此对照并不公平。

它把我们的第一条设置消息交给了子智能体，之后再也没有回复。第一天，它给自己定了一条规则：除非每个网站都完全加载，否则不发报告。由于网站被屏蔽以及某网站的报告仅限会员，大多数运行最终都没有报告。

我们设置的 3 GB 内存上限导致它在 11 月 3 日崩溃。我们把上限提高到 4 GB，但每次任务后浏览器标签页一直开着，内存持续增长，于是每次任务前都要重启它。它的模型使用费约为每天 11 美元，包括没有报告的日子。

## 常驻 AI 智能体对照

*Nous Research 也在 Hermes Cloud 上托管 Hermes Agent。**软件免费，你只需支付服务器与模型使用费。

## 常驻 AI 智能体有什么用？

你给常驻智能体安排的是一项长期任务，而不是一次性问题。厂商公布的例子可分为四类工作：

- 每日简报：Hermes Agent 的教程会搭建一个机器人，在上午 8:00 研究选定主题并把摘要发到 Telegram 或 Discord；Claude Duet 则就你已连接应用中最重要的事项发送晨报。
- 监测变化：OpenClaw 的文档展示了每 30 分钟检查一次收件箱。
- 需你先批准的个人任务：经你批准后，一个 dot 可以移动会议或完成一笔购买。
- 团队工作：Grok Bot 的机器人市场提供销售模板，可为团队起草跟进消息。

## 功能对照

各智能体分别保存自己的指令、记忆与例行任务，因此团队可以给每个智能体分配一个角色。Hermes Agent 与 OpenClaw 也各自保存独立的登录信息；Grok Bot 的机器人共享一台电脑及其上的所有登录信息。

Hermes Agent、OpenClaw 与 Muse 把记忆存为可以打开编辑的文本文件；Claude Duet 使用你 Claude 账号的记忆，可在 Claude 的设置中查看和修改；Dots 把记忆保存在 OpenAI 一侧，清除记忆意味着删除该 dot；Grok Bot 没有记忆界面，你要在聊天中问它才能查看、纠正或删除它的记忆。

## 常驻 AI 智能体定价

*按年计费；按月计费为 125 美元。所有价格均为 2026 年 10 月 21 日的美国官方标价。

- **Dots：**OpenAI 在发布后的第一个月提供了更高的使用额度。
- **Grok Bot：**它包含在 X Subscription 的 Premium、Super 与 Ultra 套餐中，不含 8 美元的 Plus 套餐。Cursor 公布的是相对使用档位而非具体数字，并警告每小时运行一次的例行任务或繁忙 Slack 频道上的触发器「一天就能用掉一周的用量」。[1](#easy-footnote-bottom-1-190119 "https://cursor.com/help/grok-bot/routines")
- **Muse：**Power 套餐每周包含 5 亿 Muse token，Maximum 套餐包含 30 亿。Meta 没有说明一个 Muse token 如何计量。
- **Claude Duet：**预览版与 Claude 的其他部分共享你套餐的使用额度，其后台检查也计入额度。
- **Hermes Cloud：**服务器每天从你的 Nous 余额中扣费一次，运行时按计算与存储计费，停止时只按存储计费。模型与工具的使用费另计。
- **Hermes Business：**一个共享余额供整个团队使用，每位成员各有支出上限。Hermes Business 页面没有列出按席位计价的价格。

## 顶级常驻 AI 智能体

### OpenAI Dots

OpenAI 于 2026 年 9 月 29 日在 DevDay 上发布了 dots，正在逐步推出。每个 dot 在 OpenAI 的云端拥有自己的一台 Linux 电脑与 Chrome 浏览器，通过 ChatGPT 插件（plugins）连接 4,000 多个应用，经你批准后可用保存在商家网站上的银行卡购买商品。[2](#easy-footnote-bottom-2-190119 "https://openai.com/index/introducing-dots/")

每位用户可获得一个 dot。OpenAI 表示用户以后可以添加更多，但尚未定价。

**主要功能：**

- 定时任务，以及 dot 自行为自己安排的跟进事项。
- 用只读工具在后台读取已连接的应用。
- 把编程任务交给 Codex。
- 接听语音电话。

在我们的测试中，Dots 跑完了每一次定时任务，从开始到保存报告的中位时间最短，不到五分钟。参见[各智能体在测试中的表现](#how-each-agent-behaved-in-our-test)。

### Grok Bot

Grok Bot 是 SpaceXSI（SpaceX Super Intelligence）推出的具名 AI 智能体应用，自 2026 年 8 月 11 日起处于测试阶段。SpaceX 于 8 月 14 日收购了 Cursor，产品由 Cursor 开发与托管，通过 X Subscription 销售。每位用户在美国拥有一台云电脑，配备浏览器、终端与文件，由该用户的所有个人机器人共享。[3](#easy-footnote-bottom-3-190119 "https://cursor.com/docs/grok-bot")

最多六个机器人可以共享一个群聊并互相传递工作。Cursor 会为每项任务挑选模型，其文档没有指明具体模型。

**主要功能：**

- Team Bots（团队机器人），拥有自己 Slack 账号的共享智能体，自 2026 年 9 月 28 日起在 Teams 与 Enterprise 套餐上公开测试。
- 已连接应用的登录令牌保存在 Cursor 的服务器上，不在机器人的电脑里。
- 一个独立的审核模型会在高风险操作执行前进行检查。
- 可录制最长 10 分钟的屏幕内容，并据此起草一项技能（skill），即机器人可以复用的一组保存指令。

在我们的测试中，Grok Bot 跑完了每一次定时任务，报告的中位耗时分别为 13 分钟和 17 分钟。参见[各智能体在测试中的表现](#how-each-agent-behaved-in-our-test)。

### Meta Muse

Meta 于 2026 年 9 月 8 日面向美国成年人推出了 Muse，此后已扩展到加拿大。每位用户的 Muse 运行在专用的云虚拟机上，「在人们关闭应用后仍会继续工作」。[4](#easy-footnote-bottom-4-190119 "https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/")你可以在 Muse 应用、网页或 WhatsApp 中与它对话。

Muse 面向购物与家庭杂事。它使用 Stripe Link 提供的一次性卡付款，每笔购买都需要你确认确切的详情后批准。用你的数据进行训练默认开启，可以选择退出。

**主要功能：**

- 周期性任务会一直运行，直到你取消。
- 一个独立的智能体会批准每一次连接器（connector）操作与对外请求。
- 活动日志列出过去与计划中的操作。

### Claude Duet

Anthropic 于 2026 年 10 月 21 日通过等候名单向美国的 Pro、Max 与 Ultra 订阅用户开放了 Claude Duet 研究预览版。它运行在 Claude Opus 5.5 上，拥有自己的云虚拟机与浏览器，因此在你的笔记本电脑与手机关机时仍能继续工作。[5](#easy-footnote-bottom-5-190119 "https://claude.com/resources/articles/claude-duet")

Duet 继承了你 Claude 账号的记忆、技能与已连接应用。你可以在它自己的 iOS 与 Android 应用或 claude.ai 上，通过文字或语音在一个持续的对话中与它交流。Anthropic 为专业人士与小企业主打造了它，并表示它处理个人杂事（如订票）时表现较差。

主要功能：

- 发送晨报，随后每隔几小时检查你已连接的应用，发现需要你注意的事项时发消息通知你。
- 6,000 多个连接器与插件，包括 Gmail、Slack、QuickBooks、Gusto 与 Shopify。
- 在发送消息、付款、签署文件或删除任何内容之前会等待你的批准。即使获得批准，它也不会交易证券或在账户之间转移资金。
- 从不直接接触你的密码或登录令牌；一个分类器旨在拒绝分享卡号或政府身份证件的请求。

在我们的测试中，Duet 在约一周没有收到用户消息后暂停了日程。参见[各智能体在测试中的表现](#how-each-agent-behaved-in-our-test)。

### Hermes Agent (Bot Mode)

Hermes Agent 是 Nous Research 推出的开源（MIT）智能体，自 2026 年 2 月 25 日公开，截至 2026 年 11 月 16 日在 GitHub 上有 260,000 多个 star。[6](#easy-footnote-bottom-6-190119 "https://github.com/NousResearch/hermes-agent")

Bot Mode 自 8 月 31 日起在桌面应用中默认开启，可将 Hermes 配置文件变成具名机器人，每个机器人拥有自己的模型、记忆、技能与例行任务。

**主要功能：**

- 28 个消息适配器，包括 Telegram、Slack、WhatsApp、Signal、电子邮件与 iMessage 桥接。
- 40 多个已列出的模型提供方选项，或通过 Ollama、vLLM 使用本地模型。
- 在完成多步骤任务后会自己编写技能。

在我们的测试中，Hermes Agent 发现的新内容最多，但有些监测报告在开始三小时后才保存。参见[各智能体在测试中的表现](#how-each-agent-behaved-in-our-test)。

### OpenClaw

OpenClaw 是一款开源（MIT）个人智能体，截至 2026 年 11 月 16 日在 GitHub 上有 390,000 多个 star，是本文所有智能体中最多的。[7](#easy-footnote-bottom-7-190119 "https://github.com/openclaw/openclaw")OpenClaw Foundation 是一家于 7 月 8 日宣布成立的美国非营利组织，负责维护它。路透社报道称，Meta 以 OpenClaw 为蓝本打造了 Muse。[8](#easy-footnote-bottom-8-190119 "https://www.reuters.com/business/meta-launches-ai-agent-that-can-access-other-apps-send-emails-make-payments-2026-09-08/")

心跳（heartbeat）默认每 30 分钟唤醒一次智能体（使用 Anthropic 登录时为每小时），检查是否有需要注意的事项。Moonshot AI 的 Kimi Claw 销售始终在线的托管版 OpenClaw。

据我们的经验，没有服务器与配置文件经验的人很难完成 OpenClaw 的设置。它的配置参考有十几页，涵盖聊天频道、智能体、工具、网关、钩子（hooks）与密钥（secrets）。[9](#easy-footnote-bottom-9-190119 "https://docs.openclaw.ai/gateway/configuration-reference")

**主要功能：**

- 20 多个聊天应用，包括 WhatsApp、Telegram、Signal、iMessage 与 Teams，以及通过 Twilio 拨打电话。
- Anthropic、OpenAI、Google、xAI、OpenRouter 等众多模型提供方，或本地模型。
- 每次安装可运行多个智能体，每个智能体拥有自己的工作区与登录信息。

我们在[OpenClaw alternatives](https://aimultiple.com/openclaw-alternatives)中将 OpenClaw 与 Hermes、NanoBot、ZeroClaw 和 PicoClaw 做了比较。

在我们自己服务器上的测试中，几个网站屏蔽了服务器，因此 OpenClaw 不在结果中。参见[各智能体在测试中的表现](#how-each-agent-behaved-in-our-test)。
