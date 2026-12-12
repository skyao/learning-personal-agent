---
title: "六款能接管你一天的 AI 智能体：Grok Bot、Duet、Muse、Dots 等对照"
linkTitle: "六款智能体接管一天"
date: 2026-12-06
originalTitle: "Claude Duet vs ChatGPT dots vs Muse: 6 AI agents that run your day"
sourceUrl: "https://secmunch.com/ai/chatgpt-dots-vs-claude-duet-vs-muse-plus-grok-bot-and-hermes-from-0"
author: "Chennarao Vemula"
publisher: "Secmunch"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-06
tags: [实测评测, 开放与价格, 交互渠道]
products: [grok-bot, claude-duet, muse, dots]
---

{{< source-info >}}

**收录说明**：直接下载后用 extract.py 以 `.prose` 抽取；正文前的要点框（Key takeaways）与文末来源清单（6 个官方链接）在抽取结果中缺失，已按页面原文补入；删去作者头像与署名行、文末订阅推广与相关推荐；配图为 AI 生成的插图，已本地化到 `images/`（含头图）。文章为案头整理，依据为文末列出的 6 个官方来源，官方页面核查于 2026 年 12 月 6 日；未见实测过程。文中 Hermes Agent 与 OpenClaw 不在跟踪清单内，`products` 未列入。

**内容摘要**：Secmunch 于 2026 年 12 月 6 日对照各厂商官方页面，横评六款个人智能体：Grok Bot、Claude Duet、Muse、ChatGPT dots、Hermes Agent 与 OpenClaw。文章按能否代打电话、运行位置与起步价格作对照：Grok Bot 与 Muse 可代打电话给美国商家，Duet 不打电话，Dots 只能接听来电；Grok Bot、Duet、Muse 与 Dots 各有自己的云电脑，Hermes Agent 与 OpenClaw 在用户自己的机器上运行。价格上，Grok Bot 每月 30 美元起，Duet 与 Dots 各随每月 20 美元的 Claude 与 ChatGPT 方案提供（Dots 于 12 月 2 日进入 Plus），Muse 有免费档、Power 每月 20 美元含每日 10 次通话、Maximum 每月 100 美元含每日 20 次，Hermes Agent 与 OpenClaw 免费。文末给出上手建议：先从一个日常任务开始，发送、支付与删除保留在审批之后。

**保留理由**：这是 12 月 6 日 Dots 进入 Plus 后的最新六产品同口径对照，价格均为当日核查，并以「能否代打电话、手机与电脑之间能否交接」为对照维度，是已收对照中少有的以电话与交接能力为主线的横评。
---

![插图：六款个人 AI 智能体，每款都配有其官方标志，正在把工作从你的桌上拿走](images/hero-820ffc32.webp)

插图：六款个人 AI 智能体，每款都配有其官方标志，正在把工作从你的桌上拿走
想象一个你从不打开收件箱的周一。在你起床之前，一名助手已经读完了隔夜邮件，移动了一场时间冲突的会议，起草了三封回复，并列出了一个没有你就无法回答的问题。你在喝咖啡时批准了两份草稿，然后回到你的一天。

这就是个人 AI 智能体的承诺，而在 2026 年 12 月，其中六款能以某种形式做到这一点：Grok Bot、Claude Duet、Muse、ChatGPT dots、Hermes Agent 和 OpenClaw。它们的区别在于运行位置、能否拿起电话，以及你需要做多少设置。我们在 2026 年 12 月 6 日核查了每一款的官方页面，并在厂商不给出数字时写「未公布」。有关令牌（token）限额和更广泛的清单，见我们[先前的价格指南](https://secmunch.com/ai/chatgpt-and-8-other-personal-ai-agents-priced-from-0)。

**要点**

- Grok Bot 和 Muse 今天就能为你给商家打电话
- Claude Duet 和 dots 随 20 美元的 Claude 和 ChatGPT 方案提供
- Hermes Agent 和 OpenClaw 免费，并在你自己的硬件上运行

## 六款智能体一览

| 智能体 | 最适合 | 打电话 | 运行位置，以及手机到电脑 | 起步价 |
| --- | --- | --- | --- | --- |
| Grok Bot | 个人助手加工作跟踪器 | 能，给美国商家打 | 自己的云电脑。仅在你允许时用你的桌面电脑 | **$30**/月 |
| Claude Duet | 为 Claude 用户准备的平静晨间简报 | 不能 | 自己的云电脑。无法访问你电脑上的文件 | **$20**/月，等待名单（waitlist） |
| Muse | 无需设置的日常差事 | 能，给商家打 | 自己的云虚拟机（cloud VM）。手机到 Mac：未公布 | 免费，有上限 |
| ChatGPT dots | 跨工作与生活的长期项目 | 你可以给它打电话。拨出电话未公布 | 自己的云电脑。可以在已连接的电脑上工作 | **$20**/月 |
| Hermes Agent | 想要任意模型的构建者 | 借助你自己设置的 Twilio 技能（skill） | 在你托管它的地方。手机上的聊天应用 | 免费 |
| OpenClaw | 私密、本地优先的助手 | 借助你自己设置的语音通话插件 | 你的机器。手机应用与之配对 | 免费 |

## 认识这六款智能体

### Grok Bot

![Grok Bot 如何连接：从手机聊天，在它自己的云电脑上运行](images/img-01-52dd7d.webp)

Grok Bot 如何连接：从手机聊天，在它自己的云电脑上运行

**最适合：** 一个个人助手和工作跟踪器，在你的笔记本电脑合上时仍继续运行，并为你打电话。

**运行位置：** 它自己的云电脑，因此在你的笔记本电脑合上时工作仍继续。手机应用与同一批机器人（bots）对话，并且机器人仅在你允许时才在已注册的桌面电脑上运行命令。在手机上开始一项任务并在桌面电脑上运行它，这一点未公布。

[Grok Bot](https://grok.com/product/bot) 给你一支机器人团队，每个都有自己的角色，从一台持久的云电脑上工作。任何任务都可以成为一个例行任务，按计划运行，或在电子邮件或 Slack 消息到达时运行。机器人可以给一家美国商家打电话预订餐桌或催促订单，配有实时文字记录和一个接管按钮；在 Super 和 Ultra 方案上，它可以加入 Google Meet、Zoom 和 Teams 通话做笔记。它随 The X Subscription 提供，每月 **$30** 起。有一点要知道：一个账户上的所有机器人共享一台电脑和每一个已连接的应用，因此当工作与个人必须分开时，请使用单独的账户。

### Claude Duet

![Claude Duet 如何连接：从手机或网页聊天，在它自己的云电脑上运行](images/img-02-4e6ad2.webp)

Claude Duet 如何连接：从手机或网页聊天，在它自己的云电脑上运行

**最适合：** 想要晨间简报和跟进、而不用开口要求的 Claude 用户。如果你写代码，同一个 Claude 方案包含 Claude Code。

**运行位置：** 它自己的云电脑，可从 iOS 和 Android 应用或电脑上的 claude.ai 访问，因此在你的手机或笔记本电脑关机时它仍继续工作。它看不到你电脑上的文件，Anthropic 也没有描述将工作从你的手机交接到桌面电脑。

[Claude Duet](https://claude.com/product/claude-duet) 每天早上检查你的电子邮件和日历，挑选重要的内容，起草回复，并催促沉寂下来的对话串。它带来你的 Claude 记忆（memory）、技能和连接器（connectors），在它自己的云浏览器中工作，并在发送、支付、签署或删除之前征求同意。它包含在 Claude Pro、Max 和 Ultra 中，每月 **$20** 起，但它是在五个国家推出的、需加入等待名单的研究预览（research preview）。它不打电话也不发短信，并且按设定的间隔检查你的账户，而不是即时检查。

### Muse

![Muse 如何连接：从手机或 WhatsApp 聊天，在它自己的云虚拟机上运行](images/img-03-07dcde.webp)

Muse 如何连接：从手机或 WhatsApp 聊天，在它自己的云虚拟机上运行

**最适合：** 日常差事，如给商家打电话、购物或规划，无需安装任何东西。

**运行位置：** 它自己的云虚拟机，在你关闭应用后仍继续工作，可从手机应用、网页、WhatsApp 或 Muse for Mac 访问。Mac 应用可以处理本地文件和应用，但将任务从手机发送到 Mac 这一点未公布。存在一个注重隐私的 Confidential VM 选项，目前不提供电话通话。

[Meta 的 Muse](https://muse.ai/) 免费起步，Power 每月 **$20**，每天 **10** 次电话通话，Maximum **$100**，每天 **20** 次。它在自己隔离的云虚拟机中运行，在发电子邮件或购买之前征求同意，并通过 Link 用一次性卡支付。你可以在应用中、在网页上或在 WhatsApp 中联系它。它的训练设置默认开启，因此如果你更愿意，可以在数据控制（Data controls）下将其关闭。Muse 仍处于有限测试阶段，并率先在美国推出。

### ChatGPT dots

![ChatGPT dots 如何连接：从手机或 Slack 聊天，在它自己的云电脑上运行](images/img-04-653103.webp)

ChatGPT dots 如何连接：从手机或 Slack 聊天，在它自己的云电脑上运行

**最适合：** 交出长期项目的 ChatGPT 用户，从每周计划到确定范围、编码和测试一项应用变更。

**运行位置：** 它自己的云电脑。你可以通过 ChatGPT 桌面应用连接你自己的电脑，默认关闭，然后你的 dot 就可以从任何渠道——包括你的手机——在它上面工作。让那台电脑保持在线并打开应用。

一个 [dot](https://chatgpt.com/features/dots/) 有它自己的云电脑和浏览器，同时处理多个项目，并连接超过 **10,000** 个 ChatGPT 插件（plugins）。你可以观看它的电脑、接管浏览器，并在 ChatGPT、Slack 或 Teams 中联系它。Dots 于 12 月 2 日进入 **$20** 的 Plus 方案，带有一个 OpenAI 表示可能会变化的每日工作限额。你可以给你的 dot 打电话，但 OpenAI 尚未公布让它为你给商家打电话的方法。

### Hermes Agent

![Hermes Agent 如何连接：从手机应用聊天，在你托管它的地方运行](images/img-05-4edc39.webp)

Hermes Agent 如何连接：从手机应用聊天，在你托管它的地方运行

**最适合：** 想要一个自托管智能体、配任意模型、定时任务和并行工作的助手的构建者。

**运行位置：** 无论你在哪里托管它：你的电脑、Docker、SSH、云沙箱，或一个付费的 Hermes Cloud 智能体，在你的电脑关机时仍保持在线。在手机上，通过 Telegram、WhatsApp、Slack 和其他聊天应用给它发消息。本地智能体在你停止它时停止。

来自 Nous Research 的 [Hermes Agent](https://hermes-agent.nousresearch.com/) 免费且开源。它在你的 Mac、Windows 或 Linux 机器、一台小型服务器，或一个付费的 Hermes Cloud 智能体上运行，Nous Portal 方案每月 **$20** 起。它可以同时运行多达 **10** 个子智能体（subagents），有一个内置调度器（scheduler），从已完成的任务中保存可复用的技能，并在超过 **20** 个聊天应用上与你交谈。电话通话需要一个可选的 Twilio 技能和你自己的服务商账户。

### OpenClaw

![OpenClaw 如何连接：从手机聊天，在你自己的电脑或服务器上运行](images/img-06-3b96af.webp)

OpenClaw 如何连接：从手机聊天，在你自己的电脑或服务器上运行

**最适合：** 想要一个在自己电脑上的助手、文件、浏览器和数据都留在家里的人。

**运行位置：** 你自己的电脑或服务器，它必须保持开机。iOS 和 Android 应用与你的 OpenClaw 网关（gateway）配对，但不能托管它，因此你的手机发送工作，你的机器来完成它。

[OpenClaw](https://openclaw.ai/) 免费且采用 MIT 许可，由非营利的 OpenClaw Foundation 运营，完全没有付费层级。你只为你连接的模型服务商付费，如果你运行本地模型则不用付费。它作为桌面应用安装在 Windows、macOS 和 Linux 上，与一个移动应用配对，并在 WhatsApp、Telegram、Slack、Discord、iMessage 等中回复。记忆和设置默认留在你的机器上，托管模型只看到它回答所需的内容。它有一个用于重复任务的内置调度器，一个可选的语音通话插件在你设置好后可以通过 Twilio、Telnyx 或 Plivo 拨打电话。代价是，它只在运行它的机器开机时工作，无论那是你的笔记本电脑还是你保持运行的服务器。

## 用一个下午设置你自己的

从一项工作开始，而不是六项。一个好的首个例行任务是晨间检查，列出需要回复的内容、隔夜发生了什么变化，以及本周到期什么。给智能体你电子邮件和日历的读取权限，并把发送、支付和删除保留在审批之后。

按工作拆分智能体能让每个智能体的记忆保持专注、指令保持简短，因此考虑一个用于工作、一个用于个人事务。在连接任何东西之前，检查你的工具如何将它们分开，因为有些产品在智能体之间共享一台电脑和每一个已连接的应用。把每项任务写成一个普通的段落，写明你想要的确切结果，先手动运行一次，然后再安排它定时运行。

挑选与你的工作方式相匹配的智能体：如果你想让通话有人处理，选 Grok Bot 或 Muse；如果你已经为 Claude 或 ChatGPT 付费，选 Claude Duet 或 dots；如果你想让它在你自己的硬件上运行，选 Hermes Agent 或 OpenClaw。

## 来源

- [Grok Bot 常见问题](https://docs.grok.com/grok-bot/faq)
- [Claude Duet 入门](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet)
- [关于 Muse 订阅](https://www.meta.com/help/subscriptions/1021145227643680/)
- [在 ChatGPT 中让更多人用上 dots](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/)
- [Nous Research 的 Hermes Agent](https://hermes-agent.nousresearch.com/personal-ai-agent)
- [OpenClaw](https://openclaw.ai/)
