---
title: "Claude Duet 对 OpenAI Dots：一个同时用两者的创始人的比较"
linkTitle: "Duet 对 Dots 创始人实测"
date: 2026-12-07
originalTitle: "Claude Duet vs OpenAI Dots, from a founder who uses both"
sourceUrl: "https://www.nikhilshukla.dev/blog/claude-duet-vs-openai-dots"
author: "Nikhil Shukla"
publisher: "Nikhil Shukla（个人博客）"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-09
tags: [实测评测, 持续执行]
products: [claude-duet, dots]
---

{{< source-info >}}

**收录说明**：作者 Nikhil Shukla 的个人博客；文中对照表按 2026 年 12 月 7 日核查，模型一栏写 Duet 为 Claude Opus 5.5、Dots 为 GPT-6 家族（含 Astra 与 GPT-6.1 Terra），照录原文；作者曾任 Codex、v0 与 Warp 的大使，文中已说明。原文全文存于本目录的 original.md，网站上不显示。

**内容摘要**：作者作为同时用两款产品的创业者，以创始人日常工作对照两者：注册表单测试中 Duet 拒绝注册、Dot 经一次 Google 登录授权后继续完成；Dot 可同时查多个 Gmail 收件箱，Duet 预览版一次只能连一个 Gmail 账号；Dot 可预览并接管云端浏览器、Duet 不行。作者还比较了社交账号运营与视频制作等任务，结论是需要交办后回来取结果的任务用 Dot，需要简报、草稿与自己做决定的工作试 Duet。文中对照表按 12 月 7 日核查写明两者的模型、准入、浏览器控制与审批方式。

**保留理由**：创始人同时用两款产品的一手对照，含注册、跨收件箱、浏览器接管等具体任务过程，是已收资料中第一篇 Duet 与 Dots 的创始人视角长测；Duet 单 Gmail 账号限制与 Dot 接管浏览器的对照细节为已收资料所无。

---

Claude Duet 对 OpenAI Dots：一个同时用两者的创始人的比较

我拿 Claude Duet 和 OpenAI Dots 试了创始人的工作。以下讲它们如何处理注册、审批、多个收件箱、社交媒体和视频剪辑。

作者 [Nikhil Shukla](/) · 2026 年 12 月 7 日

10 月和 11 月的大部分时间，我的 X 时间线都确信 Claude Duet 将取代其他所有个人智能体（personal agent）。人们贴出自己晨间简报的截图，谈论他们终于能交办出去的工作。我带着很高的期待开始使用。

我几年来一直重度使用 AI 工具，也花很多时间在围绕这些工具的社区里。我曾担任 Codex、v0 和 Warp 的大使。[我的工作与社区角色](/#experience)

**当我需要交办一项任务并回去工作时，我会用我的 OpenAI Dot。**Duet 在向我请求审批什么方面考虑得很周到。在我交给两个智能体的常规工作中，Dot 更容易引导，而且在我介入之后能推进得更远。这些是我自己使用中的观察，另一种设置可能会产生不同的结果。

![Claude Duet 的移动端任务列表和电子邮件审批卡，旁边是 OpenAI Dots 在 ChatGPT 中处理发布材料](/images/blog/claude-duet-vs-openai-dots-cover.webp)

*产品示例来自 [Anthropic 的 Duet 安全指南](https://claude.com/resources/articles/claude-duet-safety-privacy-and-security) 和 [OpenAI 的 Dots 发布公告](https://openai.com/index/introducing-dots/)。*

## 作为创始人，我需要智能体做什么

我经营 Creadefy 和 HelpingGeeks，还在业余时间开发其他 SaaS 产品。我的工作分散在多个邮箱、供应商门户和工具之间。我想交办的工作小到总被我拖延，又多到能吃掉一个下午。[我如何开始开发 Creadefy](/blog/building-creadefy)

- 查看多个邮箱，告诉我哪些事情需要我关注。
- 注册一个工具、填写一份表单，或完成一项网页任务。
- 协助一个社区社交账号的日常工作。
- 在我做其他事情时，拼出一页内容、一份草稿或一条短视频。
- 当任务需要我的判断或我的访问权限时，把我叫进来，并让那一步能很快完成。

最后一点比我预期的更重要。两个智能体都能在我离开时继续工作。我想知道的是，当其中一个卡住时，我能多快帮上忙，以及之后它是否会接续这项工作。

## Claude Duet 与 OpenAI Dots 一览

OpenAI 于 2026 年 9 月 29 日在 DevDay 上推出了 Dots。Anthropic 于 10 月 21 日开放了 Claude Duet 研究预览（research preview）。两者都在一台云端计算机上运行，并跨已连接的应用工作。[OpenAI 的发布公告](https://openai.com/index/introducing-dots/) · [Anthropic 的发布公告](https://claude.com/resources/articles/claude-duet)

|  | Claude Duet | OpenAI Dots |
| --- | --- | --- |
| 模型 | Claude Opus 5.5 | GPT-6 家族，包括 Astra 与 GPT-6.1 Terra |
| 准入 | 美国、印度、印度尼西亚、巴西和日本受邀的 Claude Pro、Max 和 Ultra 用户 | 受支持地区的 ChatGPT Pro 与符合条件的 Plus 账户，以及符合条件的 Business、Enterprise、Edu 和 Healthcare 工作区 |
| 使用位置 | iOS、Android 和网页上的独立体验，包含主对话串（main thread）、频道（channels）和任务（Tasks）标签页 | ChatGPT 的桌面端、桌面网页和移动端，包含用于跟踪工作的活动（Activity） |
| 浏览器控制 | Duet 使用由它自己操作的云端浏览器 | 你可以打开预览、接管，并交回控制 |
| 审批 | 敏感操作有审批卡。创建账户、付款和删除订单需要重新作出决定 | 自定义规则（Custom Rules）可以允许、询问或阻止受支持的操作。必需的安全保障和自动审查仍然适用 |
| 用量 | 与你的 Claude 套餐限额共享，包括后台检查 | 限额和计费因套餐以及你的 dot 所委派的工作而异 |

准入与用量于 2026 年 12 月 7 日核查。[Claude Duet 帮助](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet) · [开始使用你的 dot](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot) · [Dots 安全常见问题](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs)

## Dot 在哪些方面对我领先

### 注册与填写表单

让我作出判断的测试是一件普通的创始人杂事。我让每个智能体在一个平台上注册并填写其表单。Duet 拒绝了注册。Dot 打开了网站，并把**使用 Google 登录（Sign in with Google）**的提示带到我面前。我批准了一次，Dot 就继续填写表单，不再需要我。

新工具、供应商门户、申请表和测试版候补名单在我的一周里随时出现。一个简短的登录提示是合理的打扰。不得不自己接手任务的其余部分，才是我失去本想省下的时间之处。

### 跨收件箱与账户工作

我把创始人、产品、支持和社区邮件放在不同的收件箱里。我的 Dot 能在一项任务中查看多个已连接的 Gmail 收件箱。在我使用的 Claude Duet 预览版中，我一次只能连接一个 Gmail 账户。我可以把其他账户的邮件转发到那个收件箱，但我想让它们保持分开，并让智能体直接查看每一个。这就是为什么当我需要跨账户查看哪些事情需要我关注时，我会用 Dot。[ChatGPT 关于多个已连接账户的指南](https://help.openai.com/en/articles/20001494-connecting-and-managing-app-accounts-in-chatgpt)

### 协助运营一个社区 Instagram 账号

我是 Codex 大使，同为大使的 Parampreet 为我们在 Delhi NCR 的本地 Codex 社区设立了 Instagram 账号。他的 Dot 日常运营这个页面，发布帖子和 Stories、回复评论，并处理消息。

看到他的 Dot 能跟上这个页面的工作，让我意识到，当你每天做这些小事时，它们要花多少时间。我发现自己的 Dot 对类似工作很有帮助，尤其是在我否则会一直拖延一条帖子或一条回复的时候。

### 剪辑短视频

我把原始片段交给 Dot，拿回了自己愿意发布的东西。NeoTeo 报道了一位评测者的类似结果，该评测者让自己的 dot 访问了本地视频文件。[NeoTeo 的报道](https://www.neoteo.com/en/openai-dots-review-website-and-video-tasks-worked-online-errands-hit-snags)

## 为什么浏览器交接很重要

Claude Duet 能通过它的云端浏览器访问网站。Anthropic 说，创建账户是每次都需要重新批准的操作之一。它的帮助中心还说，在预览期间你无法观看或接管那个浏览器。在受支持的登录中，凭据通过 Duet 内的一个独立表单提交，并留在模型之外。[Anthropic 的安全指南](https://claude.com/resources/articles/claude-duet-safety-privacy-and-security) · [Claude Duet 帮助](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet)

这有助于解释我感受到的差别。如果一个网站要求一个 Duet 无法通过其专用流程完成的步骤，就没有一个共享的浏览器窗口能让我完成那一步并交回会话。Dot 让我预览浏览器、选择**接管（Take over）**、自己完成那一步，再选择**交回控制（Return control）**。OpenAI 对某些敏感步骤仍要求由人完成，例如更改密码。[OpenAI 的浏览器控制](https://learn.chatgpt.com/docs/dots/computers-and-apps) · [Dots 安全常见问题](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs)

![ChatGPT 桌面端，左侧是 Dot 对话，右侧是它的云端浏览器，浏览器下方有接管按钮](/images/blog/openai-dot-browser-handoff.webp)

*由 [Flavio Copes](https://flaviocopes.com/openai-dots/) 截取的另一个浏览器任务中的**接管（Take over）**按钮。*

我希望批准一次使用我的账户的登录。对我重要的是，一旦我批准，剩余步骤由谁负责。

## 我在哪里跟丢了 Duet 的审批

Duet 有一个主对话串、用于不同主题的频道，以及每项工作各一个任务页。Anthropic 的任务（Tasks）视图按哪些已就绪、哪些需要输入、哪些仍在运行来对工作分组。当我已经在看着队列时，这是一个合理的设计。在我的使用中，我有时会错过待处理的请求，之后回来发现工作一直在等我。

![Claude Duet 的任务标签页列出需要输入的事项，旁边是一张带「暂不」和「发送」按钮的电子邮件草稿审批卡](/images/blog/claude-duet-tasks-approval.webp)

*Anthropic 的示例展示了任务标签页和一张电子邮件审批卡。[Claude Duet 安全指南](https://claude.com/resources/articles/claude-duet-safety-privacy-and-security)*

Claire Vo 在测试 Duet 时描述了类似的经历。该应用跟踪了一项购票任务，但后续动静安静到她转去做别的事了。我的 Dot 的审批请求对我来说更容易发现和处理，我还可以在活动（Activity）下查看后台工作。John Voorhees 在他的测试中也发现 Dot 权限请求的节奏很自然。[Claire Vo 的评测](https://www.chatprd.ai/how-i-ai/claude-duet-review) · [John Voorhees 的初体验](https://www.macstories.net/stories/openais-dots-a-first-look/)

我可以在 ChatGPT 中给我的 Dot 打电话，像和一位助手那样讨论一项任务。它的声音对我来说听起来很自然，我可以挂断并让它继续工作。Duet 让我录制一条语音消息。用 Dot 时，我发现更容易说明任务、查看它进行到哪一步，并回去做自己的工作，直到它需要我。[给你的 dot 打电话](https://learn.chatgpt.com/docs/dots/channels) · [Claude Duet 设置](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet)

## 我会在哪里选择 Duet

我会用 Duet 查看收件箱、为会议做准备，或起草我本来就计划批准的工作。我喜欢它会把需要关注的事项呈现出来，也喜欢它的审批卡会显示即将发生什么。Anthropic 举的例子包括准备 Gusto 工资单、起草 Docusign 协议，以及把一个 LinkedIn 职位发布准备好待批准。它还把凭据留在模型之外，对于我用于敏感工作的账户，我欣赏这一选择。[Anthropic 的 Duet 发布公告](https://claude.com/resources/articles/claude-duet) · [Duet 安全与隐私](https://claude.com/resources/articles/claude-duet-safety-privacy-and-security)

对于一个能在我处理登录后完成浏览器任务、跟踪多个已连接账户，或协助持续内容工作的智能体，我会从 Dots 开始。我可以定义哪些受支持的操作需要审批，并检查智能体做了什么。[OpenAI 的 dots 控制指南](https://learn.chatgpt.com/docs/dots/controls)

## Grok Bot 处于什么位置

在 Dot 之前，我用 Grok Bot。如果你想让多个机器人（bot）专注于不同的工作、每个都有自己的云端计算机，它的设置很有用。你可以让一个机器人遵循一个工作流、把它保存为一个例行程序（routine），并再次运行。对于我这种收件箱、社交工作和开发的组合，我仍然先用 Dot。[介绍 Grok Bot](https://grok.com/news/introducing-grok-bot)

## 常见问题

### Claude Duet 能注册网站或填写表单吗？

Duet 有一个云端浏览器，Anthropic 把创建账户列为始终需要重新批准的操作。我的注册请求被拒绝了。不同的网站和任务表现可能不同，尤其是在网站需要人来完成流程的一部分时。[Claude Duet 帮助](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet) · [Anthropic 的审批规则](https://claude.com/resources/articles/claude-duet-safety-privacy-and-security)

### OpenAI Dots 能管理 Instagram 吗？

Parampreet 的 Dot 运营我们本地 Codex 社区的 Instagram 页面，处理帖子、Stories、评论回复和消息。我用自己的 Dot 做类似工作。在指望它用于你自己的账户之前，先查看你的准入、权限和该网站的登录要求。[OpenAI 的已连接应用指南](https://learn.chatgpt.com/docs/dots/computers-and-apps)

### Claude Duet 和 OpenAI Dots 多少钱？

Duet 包含在符合条件的 Claude 套餐的受邀用户中，并与他们的套餐限额共享。OpenAI 在符合条件的 ChatGPT 订阅中包含 dots，带有针对套餐的限额，以及对某些工作区和委派用量的单独条款。[Claude Duet 准入与用量](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet) · [Dots 定价与资格](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot)

### Claude Duet 在美国以外可用吗？

是的。Claude 目前为研究预览列出了美国、印度、印度尼西亚、巴西和日本。你仍然需要符合条件的套餐和邀请。[Claude Duet 资格](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet)

## 使用两者后我的看法

我以普通工作日会发生什么来评判这些智能体。我能把一份表单交给它，回来足够长的时间登录，并在之后发现其余部分已完成吗？对我来说，Dot 在这方面做得更好。对于需要一份简报、一份草稿和一个我预计自己作出的决定的工作，Duet 是我会尝试的那个。

这种收件箱和工具的蔓延，大部分来自开发一个用于签发任何人都能验证的证书的平台。我在意把时间拿回来，这样我就能把它花在产品上。[Creadefy](https://www.creadefy.com/)

如果 Duet 已经为你处理过这些注册，或者你找到了让它的审批不被跟丢的方法，我很想听听什么方法有效。[在 X 上找到我](https://x.com/nikhilsbuilds)
