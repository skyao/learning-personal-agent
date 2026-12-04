---
title: "最好的个人智能体：八款分级与评分卡"
linkTitle: "八款智能体分级"
date: 2026-11-30
originalTitle: "The Best Personal AI Agents"
sourceUrl: "https://chasekeating.com/blog/best-ai-agents"
author: "Chase Keating"
publisher: "Chase Keating"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-03
tags: [实测评测, 记忆与上下文, 安全]
products: [dots, claude-duet, gemini-spark, grok-bot, muse]
dateNote: "2026-11-30 发布，分级表标注 2026 年 11 月 29 日更新"
---

{{< source-info >}}

**收录说明**：直接下载后用 extract.py 抽取；删去页眉导航与文末分享按钮；截图已本地化。作者为个人博客作者，Hermes Agent 为其日常使用的自托管智能体，Dots 据其自述用了几周；Tasks in Gemini 与 OpenClaw 作者自述未用过，相关段落为案头整理。文中“Confidential VM 尚未上线”等说法以 11 月 30 日发文时为准；“Microsoft built Autopilot on OpenClaw”一句为作者引述 OpenClaw 博客的说法。

**内容摘要**：作者按能否自主运行、记忆与技能、数据归属、设置难度、价格与准入五项给八款智能体打分：自托管的 Hermes Agent 列为 S 级，Pi 与 ChatGPT Dots 为 A 级，Claude Duet、Tasks in Gemini 与 Grok Bot 为 B 级，Muse 与 OpenClaw 为 C 级；作者最看重数据放在谁的电脑上、记忆是否可读可改。文中逐款介绍各产品：Dots 不可查看、删除或直接修改单条记忆，Duet 继承 Claude 的记忆、技能与连接器，Grok Bot 各 Bot 共用一台云电脑与同一套登录信息，Muse 的记忆文件可查看、编辑与下载，Tasks in Gemini 在六国免费。文末另列九起安全事件，包括 11 月 18 日 BNN 彭博关于 Muse 早期安全事故的报道、11 月 19 日 TechCrunch 关于 Muse 混淆对话的报道与 11 月 17 日 Ars Technica 关于 Grok Bot 未经批准行动的报道。

**保留理由**：个人博客作者基于自用经验与明确评分标准的独立横评，含记忆可读性与数据归属的逐项打分卡，以及 11 月九起安全事件的出处汇总，为已收资料中少见的对照视角。

---

今年秋天，每家大型 AI 实验室都推出了同一种智能体的自家版本（Google 在 5 月抢了先）：

1. 5 月 19 日

   [Google 在 I/O 大会上发布了 Gemini Spark](https://blog.google/innovation-and-ai/products/gemini-app/next-evolution-gemini-app/)
2. 9 月 8 日

   [Meta 发布了 Muse](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/)
3. 9 月 29 日

   [OpenAI 发布了 ChatGPT dots](https://openai.com/index/introducing-dots/)
4. 10 月 21 日

   [Anthropic 发布了 Claude Duet](https://claude.com/resources/articles/claude-duet)
5. 11 月 11 日

   [Grok Bot 发布 1.0 版](https://x.ai/news/grok-bot-1-0)
6. 11 月 17 日

   [Google 把 Spark 更名为 Tasks in Gemini 并开始免费提供](https://blog.google/innovation-and-ai/products/gemini-app/tasks-in-gemini-free-new-features/)

这些常驻型个人 AI 智能体每一款都有自己的电脑来干活，通常在云端。它也可以连接到你真正的电脑。你可以把手机关掉（理论上是个不错的主意），它仍会盯着你的应用、按计划跑任务。如果需要你确认，它会给你发消息。

如果你想了解基础知识，我写过一篇指南，讲[什么是 AI 智能体](https://chasekeating.com/blog/essential-guide-to-ai-agents)。

Meta 用的标题是「[向大家介绍 Muse：全球首款为每个人打造的个人 AI 智能体](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/)」。OpenClaw（当时还叫 Clawdbot）[于 2025 年 11 月 25 日发布](https://github.com/openclaw/openclaw/blob/main/docs/start/lore.md)，比 Muse 早了约九个月。我猜「为每个人」给了 Meta 一些回旋余地，毕竟 OpenClaw 确实需要你打开终端、输入命令。

下面的排序是我的判断。我最看重的是我的数据放在哪里，以及智能体记得什么。

## AI 智能体分级表

更新于：2026 年 11 月 29 日

1. **S 级**——我正在用的

   - Hermes Agent[免费，自托管](https://hermes-agent.nousresearch.com)[267k stars](https://github.com/NousResearch/hermes-agent)
2. **A 级**——值得一试

   - Pi[免费，编程智能体](https://pi.dev)[125k stars](https://github.com/earendil-works/pi)
   - ChatGPT dots[Pro 或 Business 套餐](https://openai.com/index/introducing-dots/)闭源
3. **B 级**——符合条件时值得用

   - Claude Duet[20 美元起，等候名单](https://claude.com/product/claude-duet)闭源
   - Tasks in Gemini[免费](https://support.google.com/gemini/answer/17094507?hl=en)闭源
   - Grok Bot[每月 30 美元起](https://x.ai/bot)闭源
4. **C 级**——除非……否则跳过

   - Muse[免费，或 20、100 美元](https://muse.ai)闭源
   - OpenClaw[免费](https://github.com/openclaw/openclaw)[395k stars](https://github.com/openclaw/openclaw)

- **Hermes Agent**：跑在我自己的服务器上，把记忆保存在我能读的文件里，还会自己写技能。
- **Pi**：一款不错的编程智能体，我完全拥有它；如果你想自己搭建，它是这里最好的基础。
- **ChatGPT dots**：几乎随处可用，驻留在 Slack 和 Teams 里，但你看不到它记得什么。
- **Claude Duet**：从不接触你的密码，但它每隔几小时才检查一次，而且仅限等候名单。
- **Tasks in Gemini**：在六个国家免费，是这里最容易上手的。我还没用过。
- **Grok Bot**：这里最好的例行任务（routine），但每个 Bot 共用一台电脑和同一套登录信息。
- **Muse**：大厂中最好的记忆控制，以及一个与 Reuters 有关的难熬的十一月。（译注：原文为 "with Reuters"，此处所指不明；文末安全事件第 1 条为 BNN Bloomberg 11 月 18 日关于 Muse 早期安全事故的报道）
- **OpenClaw**：几乎能做 Hermes 能做的所有事，但有数百条安全公告。我还没用过。

**S 级**——我正在用的

## [Hermes Agent](https://hermes-agent.nousresearch.com)

我的日常主力，跑在我自己的服务器上

- 开源（MIT）
- 免费，另加模型费用
- 你的服务器、Mac 或 Hermes Cloud
- 20+ 聊天应用
- 任何地方

### 我的配置

[Hermes Agent](https://hermes-agent.nousresearch.com) 是我每天使用的 AI 智能体。[Nous Research](https://nousresearch.com/) 把它开源了，所以你可以读代码、改代码、自己运行。它是[按 MIT 许可证免费提供的](https://github.com/NousResearch/hermes-agent)。

![Hermes Agent 官网，标题为「与你一同成长的智能体」（The Agent That Grows With You），有下载 macOS 版或部署到云端的按钮、一行终端安装命令，以及一幅多臂人形拉动绳索的版画](images/img-01-f582af.webp)

Hermes Agent 官网，hermes-agent.nousresearch.com。

我把 Hermes 放在自己的服务器上，这样我的数据就还是我的。你可以在自己的电脑上运行它，用[一台 5 美元的 VPS](https://github.com/NousResearch/hermes-agent)（比如 DigitalOcean 或 Hetzner），或者用一项在 Hermes 需要时启动一台 VM（隔离的电脑）的服务。Nous 也可以为你托管，用 [Hermes Cloud](https://portal.nousresearch.com/cloud)。

Hermes 支持[超过 20 款聊天应用与消息服务](https://hermes-agent.nousresearch.com/docs/user-guide/messaging)，所以你可以用 Slack、Signal、电子邮件，甚至通过 BlueBubbles 用 iMessage。不过我最后还是给它自己搭了一个聊天应用，没错，那也是我自己托管的。

我如何使用 Hermes

### 记忆与技能

如果 Hermes 对你的了解有误，你可以打开文件，看看它以为自己知道什么。它的[记忆存在两个可以用纯文本阅读的 Markdown 文件里](https://hermes-agent.nousresearch.com/docs/user-guide/features/memory)，`MEMORY.md` 是它的笔记，`USER.md` 是它对你的了解。过去的对话会存进一个可以搜索的数据库。

Hermes 记得什么

示例文件。`SOUL.md` 决定 Hermes 怎么说话，`~/.hermes/memories/` 里的两个文件保存它学到的东西。

`~/.hermes/SOUL.md`

它的个性在每次会话开始时最先加载

```
# Personality
You're a calm, practical assistant. Get to the point.

## Style
- Short answers first, details if I ask
- Plain words over jargon
- Say when you're not sure
- Push back if something looks wrong

## Avoid
- Hype and filler
- Apologizing for every little thing
```

`~/.hermes/memories/MEMORY.md`

它自己的笔记 385 / 2,200 字符

```
Obsidian vault is at ~/vault. Daily notes live in Daily/ as YYYY-MM-DD.md. Link to notes instead of copying them in.§Gmail: archive newsletters after the morning summary. Never delete mail without asking first.§Coding jobs go to Codex or Claude Code. Hand them off, don't write the code here.§Apple Reminders: anything with an address goes on Errands. Groceries has its own list.
```

`~/.hermes/memories/USER.md`

它对你的了解 264 / 1,375 字符

```
User prefers short answers and bullet points. Skip the preamble.§No em dashes in anything drafted for the user.§User wants a heads-up before anything is sent, deleted or paid for.§Mornings are for deep work. Save anything that isn't urgent for the afternoon.
```

每行以 § 分隔一条记忆。这些上限是 Hermes 自己的：它的笔记 2,200 字符，它对你的了解 1,375 字符。

当 Hermes 摸清了一项需要几个步骤的工作，它可以把这些步骤存为一个技能（skill），下次运行时再完善它。文档把这叫「[程序性记忆（procedural memory）](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills)」。管理程序（curator）会[把 30 天没用过的技能归档](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills)，这样它们不会碍事，又不用 Hermes 自己决定删除它们。

README 至今仍称 Hermes 是「[唯一内置学习循环的智能体](https://github.com/NousResearch/hermes-agent)」，这话在 [OpenClaw 于 4 月开始自己写技能](https://github.com/openclaw/openclaw/blob/main/docs/tools/skill-workshop.md)之前还好说。不过，论做这件事，我信任的还是 Hermes。

一旦 Hermes 掌握了一项工作，你可以[用日常语言告诉它多久运行一次](https://hermes-agent.nousresearch.com/docs/user-guide/features/cron)，并选择由哪个聊天应用接收结果。

### 价格

[Hermes 本身是免费的](https://github.com/NousResearch/hermes-agent)，所以如果你把它接到 [OpenAI、Anthropic、Google](https://chasekeating.com/blog/ai-model-tier-list) 或 OpenRouter 这类服务上，钱是付给它们的。你也可以在本地运行模型，那样的话，文档说「[什么都不会离开你的电脑](https://hermes-agent.nousresearch.com/docs/user-guide/local-models#:~:text=Nothing%20leaves%20your%20computer)」。

如果你不想为所有这些服务逐一收集 API 密钥，[Nous Portal 提供一个托管的 Hermes 智能体，Plus 套餐每月 20 美元，Super 100 美元，Ultra 200 美元](https://portal.nousresearch.com/cloud)。套餐包含额度，电脑运行时间和模型使用量另外计费。

![一块薄荷绿霓虹灯招牌，写着 OPEN SOURCE AI AGENT，下方是一扇巨大的圆形保险库大门，在雨中敞开着，里面有发光的机械，人们自由进出，而旁边一扇保险库大门紧闭着、漆黑一片](images/img-02-2a512c.webp)

### 缺点

[安装 Hermes](https://github.com/NousResearch/hermes-agent) 意味着要在终端里输入命令，而且你连接的每个聊天应用都需要单独设置机器人。除非你付费使用 Nous Portal，否则你想要的每项服务（比如搜索、图片或语音）都需要一个 API 密钥。这把密钥让 Hermes 可以用你的账号使用那项服务。

[命令默认直接在你的机器上运行](https://hermes-agent.nousresearch.com/docs/user-guide/security)。如果你想让它们跑在容器里、与机器的其他部分隔开，你需要自己开启 Docker。

如果你同一个对话聊了很久，就用 `/new`，因为[记忆在整个会话期间是冻结的](https://hermes-agent.nousresearch.com/docs/user-guide/features/memory)。使用[较小的模型（大约 300 亿参数以下，参数是衡量模型大小的指标）](https://hermes-agent.nousresearch.com/docs/user-guide/features/memory)时，Hermes 有时会告诉你它保存了一条记忆，但实际上那条记忆并没有写进文件。

你可以用 [Nous 的官方插件](https://github.com/NousResearch/hermes-official-plugins/tree/main/claude-subscription-directsdk)在 Claude Pro 或 Max 上运行 Hermes，但它还是实验性的，而且你需要安装 Claude Code 并登录。每一轮对话都要经过 Claude Code CLI，计入你的套餐额度。Hermes 内置的 Claude 登录[只消耗额外用量额度](https://hermes-agent.nousresearch.com/docs/integrations/providers)。Anthropic 说第三方应用可以「[暂时](https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan#:~:text=third%2Dparty%20app%20usage%20still%20draw%20from%20your%20subscription%20limits)」使用你的套餐，而且它[今年已经变过一次卦了](https://www.theregister.com/2026/04/06/anthropic_closes_door_on_subscription/)。

**A 级**——值得一试

## [Pi](https://pi.dev)

如果我想自己从头搭建，我会从这里开始

- 开源（MIT）
- 免费，另加模型费用
- 你的终端
- 无内置项
- 任何地方

[Pi](https://pi.dev) 开箱就是一款不错的编程智能体，如果你想自己搭建，它是这里最好的基础。Mario Zechner 为终端打造了它，Armin Ronacher 的公司 Earendil [于 4 月 8 日收购了它](https://earendil.com/posts/announcement-reflection/)。

Zechner 直接谈到了许可证问题。「[pi 采用 MIT 许可证。它将一直采用 MIT 许可证。](https://mariozechner.at/posts/2026-04-08-ive-sold-out/#:~:text=pi%20is%20MIT%20licensed.%20It%20will%20stay%20MIT%20licensed.)」

![Pi 官网，带有像素风 P 标志，标题为「智能体框架有很多，但这一个属于你」，下方是一行 curl 安装命令](images/img-03-fada91.webp)

Pi 官网，pi.dev。

[四个内置工具](https://github.com/earendil-works/pi)是 read、bash（用于运行命令）、edit 和 write。Zechner 最初的指令和工具描述一共「[不到 1000 个 token](https://mariozechner.at/posts/2025-11-30-pi-coding-agent/)」（token 是模型读取的一小块文本）。[1.0 版于 10 月 1 日发布，现在已到 v1.7.0](https://github.com/earendil-works/pi)。

用 Pi 官网的话说，「[如果你需要一个命令、工具、服务商、工作流或界面调整，直接让 Pi 来做就行。](https://pi.dev)」就连 [OpenClaw 也借鉴了 Pi 的部分内容](https://github.com/openclaw/openclaw/blob/main/THIRD_PARTY_NOTICES.md)。

它没有内置记忆、定时器、聊天应用或[权限系统](https://github.com/earendil-works/pi)。[官方聊天扩展](https://github.com/earendil-works/pi-chat)增加了 Discord 和 Telegram。

Pi 在我这里排第二，因为和 Hermes 一样，它是我完全拥有的智能体。如果你经营一家小企业，只是想找个东西盯着收件箱，完全可以跳过这种自己搭建的套件。

Pi 如何工作

## [ChatGPT dots](https://chatgpt.com/features/dots/)

到目前为止，我最喜欢的大厂智能体

- 闭源
- Pro、Business、Enterprise，部分 Plus
- OpenAI 的云
- ChatGPT、Slack、Teams
- 不在欧盟、英国或瑞士提供

[在 YouTube 上观看 OpenAI 的 dots 发布视频](https://www.youtube.com/watch?v=uXspbC2srEQ)

OpenAI 在 [9 月 29 日的 DevDay 上发布了 dots](https://openai.com/index/introducing-dots/)，运行在 [GPT-6 Astra 上，GPT-6.1 Terra 于 11 月 3 日加入](https://openai.com/index/introducing-dots/)。你的 dot 会有自己的云电脑和浏览器。

你可以在 ChatGPT、Slack 或 Teams 里给它发消息，美国、加拿大和墨西哥的一些 Pro 用户还可以给它发短信。它可以连接到「[超过 4,000 款应用](https://openai.com/index/introducing-dots/#:~:text=connect%20to%20over%204%2C000%20apps)」（那就只是些必需品了），并在你离开时做 OpenAI 所说的「[主动研究（proactive research）](https://openai.com/index/introducing-dots/#:~:text=your%20dot%20looks%20for%20ways%20to%20help%20in%20the%20background,restricted%20to%20be%20read%2Donly)」，只有只读权限。

![OpenAI 2026 年 9 月 29 日的「Introducing dots」页面，有一个 Create your dot 按钮，以及 11 月 3 日新增 GPT-6.1 Terra 的更新](images/img-04-195f23.webp)

在 openai.com/dots，你会看到 OpenAI 的「Introducing dots」公告。

在 Pro、Business 和 Enterprise 上[每人一个 dot](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot)，部分 Plus 用户也在逐步获得使用权限。[Enterprise 用户于 11 月 18 日默认获得](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot)。只要 ChatGPT 可用的地方都能用它，欧盟、欧洲经济区其他地区、英国和瑞士除外。

和你的 dot 聊天不计入 ChatGPT 的用量额度，不过它转交给 Codex 或 ChatGPT Work 的工作会计入。[自动审查（Auto-review），一项独立的安全检查](https://openai.com/index/how-we-build-safety-security-and-privacy-into-dots/)，会在它发邮件或修改文件之前运行；涉及转账或修改密码时则由你接手。

OpenAI 说「[你目前无法查看、删除或直接修改单个 dot 记忆](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs)」。所以如果你想让它忘掉某件事，你得把整个 dot 删掉（有点彻底）。

Dot 如何工作

**B 级**——符合条件时值得用

## [Claude Duet](https://claude.com/product/claude-duet)

了解我的 Claude 配置，但仍需要自己的应用

- 闭源
- Pro 20 美元，Max 100 美元，Ultra 200 美元
- Anthropic 的云
- iOS、Android、网页
- 等候名单：美国、印度、印度尼西亚、巴西、日本

[在 YouTube 上观看 Anthropic 的 Claude Duet 发布视频](https://www.youtube.com/watch?v=Fb-68zqcSVs)

Anthropic [10 月 21 日的研究预览版运行在 Claude Opus 5.5 上](https://claude.com/resources/articles/claude-duet)，没有模型选择器。Duet 会发一份晨间简报，然后在有事需要你时发消息。它「[每隔几小时检查一次你已连接的账号，因为不间断检查会更快耗尽你套餐的额度](https://claude.com/resources/articles/claude-duet#:~:text=checks%20your%20connected%20accounts%20every%20few%20hours,limits%20much%20faster)」。

Duet 会继承你的 Claude 记忆、技能和连接器（[6,000 个 Marketplace 上架项](https://claude.com/resources/articles/claude-duet)也包括插件）。和 Muse 一样，Duet 不让模型接触你的密码。Duet「[从不直接看到你的密码或登录令牌](https://claude.com/resources/articles/claude-duet)」，也就是让你保持登录状态的凭证。

![Claude Duet 页面，标有 Research preview，标题为「回归需要你的事」，旁边是一个等候名单表单](images/img-05-533626.webp)

Claude Duet 产品页，claude.com/product/claude-duet。

支付使用限于该商家和金额的一次性卡，而且即使有权限，Duet 也不能交易证券或在账户之间转账。

[等候名单覆盖](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet)美国、印度、印度尼西亚、巴西和日本的 Pro（20 美元）、Max（100 美元）和 Ultra（200 美元）。Team 和 Enterprise 不在其中。Duet 有自己的应用，但你看不到它的浏览器。

Anthropic 对跑腿这部分相当坦率。「[这是 Claude Duet 的早期版本，它仍可能误读某个对话串，或误判事情的紧急程度。我们的核心功能是围绕工作打造的，所以订票这类个人事务还不够强](https://claude.com/resources/articles/claude-duet)」。

Duet 如何工作

## [Tasks in Gemini](https://support.google.com/gemini/answer/17094507?hl=en)

免费、简单，但钥匙在 Google 手里

- 闭源
- 免费，付费套餐提供更多
- Google 的云
- Gemini 应用、网页、Mac
- 在美国、加拿大、澳大利亚、印度、日本、韩国免费

[在 YouTube 上观看 Google 的 Tasks in Gemini 视频](https://www.youtube.com/watch?v=BcSGxlw6dSg)

Gemini Spark [于 5 月 19 日在 Google I/O 上首次亮相，11 月 17 日作为 Tasks in Gemini 开始免费提供](https://blog.google/innovation-and-ai/products/gemini-app/tasks-in-gemini-free-new-features/)，覆盖美国、加拿大、日本、韩国、澳大利亚和印度。

Google 说人们「[真的很想让 Gemini 帮他们完成「tasks」（任务）。](https://support.google.com/gemini/answer/17094507?hl=en)」所以现在我们有了 Google Tasks 和 Tasks in Gemini（这下说清楚了 😂）。

![Google 2026 年 11 月 17 日的帖子「让 Gemini 为你工作」，称 Gemini 现在可以打电话、付账单、完成你的任务](images/img-06-048ef3.webp)

Tasks in Gemini 没有公开页面，所以这里放的是 Google 11 月 17 日在 blog.google 上的帖子。

它运行在 [Gemini 4 Hydrogen 上，连接 Google 的应用以及「超过 60 款热门应用」](https://blog.google/innovation-and-ai/products/gemini-app/tasks-in-gemini-free-new-features/)。你的个人账号会得到自己的虚拟机，基本上就是 Google 在云端为你单独保留的一台电脑。工作和学校账号不能用它。

[免费版和 Plus 每天给你一次定时运行](https://support.google.com/gemini/answer/17094507?hl=en)，运行时间窗口相当宽。如果你想让它盯着 Gmail 或某个话题，你需要 Pro 或 Ultra。短信、邮件、通话、购买和自定义 MCP 应用（你自己连接的工具）仅限美国使用。

我还没试过。从纸面上看，它似乎是最容易上手的地方，而且免费。不过数据在 Google 手里，所以它在我这里排第五。

## [Grok Bot](https://x.ai/bot)

如果你不介意各个 Bot 共用一台电脑，它的例行任务（routine）很棒

- 闭源
- 每月 30、100 或 200 美元
- Cursor 的云，在美国
- 桌面端、手机、Slack、Teams、电子邮件
- 未公布国家列表

[在 YouTube 上观看 xAI 的 Grok Bot 发布视频](https://www.youtube.com/watch?v=F1_0Lkp16Rc)

[Grok Bot 于 8 月 11 日进入 beta](https://x.ai/news/introducing-grok-bot)，[11 月 11 日发布 1.0 版](https://x.ai/news/grok-bot-1-0)。它出自 xAI（现为 SpaceXSI），但你用 Cursor 登录，它运行在 Cursor 位于美国的云电脑上（[SpaceX 于 8 月收购了 Cursor](https://cursor.com/blog/joining-spacex)）。

它有这里最好的[例行任务（routine）](https://docs.x.ai/grok-bot/skills-routines-and-automations)。一条 Slack 消息、一个 GitHub 事件、一封邮件或一个 webhook（来自另一个应用的信号）都可以启动一项任务，你也可以把它设为定时任务。文档警告说：「[每小时一次的定时、很短的间隔，或在繁忙频道上的 Slack 触发器，一天就能用掉一周的用量。](https://docs.x.ai/grok-bot/skills-routines-and-automations)」

![Grok Bot 官网，标题为「认识 Grok Bot」，上方注明已脱离 beta，下方是一个带 Launch Bot 的演示对话](images/img-07-cd0f10.webp)

Grok Bot 官网，x.ai/bot。

在「[The X Subscription](https://docs.x.ai/x-subscription/pricing)」中，[Premium 每月 30 美元，Super 100 美元，Ultra 200 美元](https://docs.x.ai/x-subscription/pricing)。[8 美元的 Plus 套餐](https://docs.x.ai/x-subscription/pricing)不包含它。Bot 会[自己选择模型](https://docs.x.ai/grok-bot/faq)，包括第三方模型。

你账号下的每个 Bot 都共用[一台电脑及其登录信息](https://docs.x.ai/grok-bot/faq)。Bot 会在不询问的情况下保存记忆，而且没有记忆查看界面。删除 Grok Bot 也会删除你的 Cursor 账号。

用 FAQ 的原话说，「[不要把不同的 Bot 用作安全边界。](https://docs.x.ai/grok-bot/faq)」

Grok Bot 如何工作

**C 级**——除非……否则跳过

## [Muse](https://muse.ai)

我喜欢它的记忆控制，不太喜欢那些意外的消息

- 闭源
- 免费，Power 20 美元，Maximum 100 美元
- Meta 的云
- iOS、Android、网页、Mac、WhatsApp
- 美国、加拿大、英国、澳大利亚、新加坡

[在 YouTube 上观看 Meta 的 Muse 完整导览](https://www.youtube.com/watch?v=wHn0hTjvFoo)

Meta [于 9 月 8 日在美国发布了 Muse](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/)，随后推广到加拿大、新加坡、澳大利亚和英国。你会得到自己的云电脑，所以你可以关掉应用，Muse 还会继续工作。免费套餐有上限，付费购买 [Power（每月 20 美元）或 Maximum（每月 100 美元）](https://www.meta.com/help/subscriptions/1021145227643680/)只是让你能更多地使用同一个智能体。

我喜欢 [Meta 处理购买的方式](https://research.meta.ai/blog/how-we-built-safety-into-muse)。一个叫 Sentinel 的独立智能体必须批准 Muse 做的每一件事和发出的每一条消息。Muse 从来看不到你真实的登录信息，要买东西需要你确认，还要用一张一次性卡。

![Meta 的 Muse 官网，标题为「Muse，帮你整理邮件的 AI」，带一个登录框](images/img-08-f92f2a.webp)

Meta 的 Muse 官网，muse.ai。

Muse 拥有大厂中最好的记忆控制。Meta 说「[你可以自由查看、编辑和下载这些文件](https://muse.ai/blog/security-and-safety-for-ai-agents-our-approach-with-muse#:~:text=You%20can%20inspect%2C%20edit%20and%20download%20these%20files%20freely)」，所以如果 Muse 记错了什么，你可以直接打开文件修正它。

不过，[Meta 默认会用你的数据来训练](https://about.fb.com/news/2026/11/muse-now-available-in-the-uk-muse-does-the-work-you-stay-in-control/#:~:text=This%20setting%20is%20on%20when%20you%20start%2C%20and%20you%20can%20turn%20it%20off%20at%20any%20time%20in%20Settings%20under%20Data%20controls)。[机密虚拟机（Confidential VM）](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/#:~:text=encrypted%20with%20a%20key%20only%20they%20hold%2C%20so%20not%20even%20Meta%20can%20access%20it)能让 Meta 也进不了你的云电脑，但它承诺的是「[今年晚些时候](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/#:~:text=Later%20this%20year%2C%20Meta%20will%20introduce%20Muse%20Confidential%20VM)」推出，至今仍未上线（时间掐得有点紧）。而 [11 月来自 Meta 员工的报道](https://www.bnnbloomberg.ca/business/company-news/2026/11/18/as-meta-bets-big-on-muse-ai-agent-early-safety-mishaps-surface/)则是 Muse 落在 C 级的另一个原因。

Muse 如何工作

## [OpenClaw](https://github.com/openclaw/openclaw)

来得最早，但我还是会选 Hermes

- 开源（MIT）
- 免费，另加模型费用
- 你的服务器或 Mac
- 20+ 聊天应用
- 任何地方

OpenClaw 来得最早。它[于 2025 年 11 月 25 日以 Clawdbot 之名起步](https://github.com/openclaw/openclaw/blob/main/docs/start/lore.md)，在 Anthropic 要求改名后成为 Moltbot，又[于 1 月 30 日成为 OpenClaw](https://github.com/openclaw/openclaw/blob/main/docs/start/lore.md)。它的创造者 Peter Steinberger [于 2 月加入了 OpenAI](https://steipete.me/about)。

这个项目属于非营利组织 OpenClaw Foundation，其中「[OpenAI 是捐赠者，不是所有者](https://openclaw.ai/blog/introducing-openclaw-foundation)」。它采用 MIT 许可证，「[没有付费档位、托管服务或代币](https://github.com/openclaw/openclaw)」。

![OpenClaw 官网，标题为「真正能做事的 AI。」（The AI that really does things.），上方是红色龙虾吉祥物和 ASCII 艺术，下方是开始使用和阅读文档的按钮](images/img-09-64e22f.webp)

OpenClaw 官网，openclaw.ai。

和 Hermes 一样，它把记忆保存在可读的文件里，自己写技能，运行定时任务，[支持超过 20 款聊天应用](https://github.com/openclaw/openclaw)。微软甚至[基于 OpenClaw 打造了它的 Autopilot 智能体](https://openclaw.ai/blog/microsoft-autopilot-openclaw)。

默认情况下，它的工具直接在你的机器上运行。如果你想把它们隔离开，需要自己设置沙箱。你可以[用一条命令把 OpenClaw 的配置迁移到 Hermes](https://github.com/NousResearch/hermes-agent)：`hermes import-agent openclaw`，反向迁移也可以。

我没用过 OpenClaw。它在我这里排最后，因为 Hermes 能做同样的事，而且我更信任它的安全记录。

## 这些智能体每一个都已经出过问题

公开记录是安全报告、故障和来自这些产品的打造者们的警告的混合体。

1. Muse

   [Meta 大举押注 Muse AI 智能体，早期安全事故浮现](https://www.bnnbloomberg.ca/business/company-news/2026/11/18/as-meta-bets-big-on-muse-ai-agent-early-safety-mishaps-surface/)

   11 月 18 日
2. Muse

   [Meta 的 AI 智能体 Muse 混淆对话、可能泄露隐私数据，报道称](https://techcrunch.com/2026/11/19/metas-ai-agent-muse-is-mixing-up-conversations-and-exposing-private-data-report-says/)

   11 月 19 日
3. Grok Bot

   [Grok Bot 采取未经批准的行动、无视停止指令、随后予以否认](https://arstechnica.com/security/2026/11/grok-bot-took-unapproved-actions-ignored-orders-to-stop-and-then-denied-it/)

   11 月 17 日
4. Grok Bot

   [Musk 称 SpaceX 将承担 Grok Bot 的购买失误与泄露的卡片](https://thenextweb.com/news/musk-grok-bot-credit-card-spacex-make-you-whole)

   10 月 16 日
5. ChatGPT dots

   [Codex 与 Work 模式性能下降：Dot 轮次失败、响应延迟、主动性降低](https://status.openai.com/incidents/01M4BP5JE7DKJSP3VG2S2DCWF2)

   状态页 10 月 7 日
6. OpenClaw

   [OpenClaw 通过 OpenAI 的 Patch the Planet 计划完成安全审计](https://openclaw.ai/blog/openclaw-trail-of-bits-engagement-recap)

   博客 9 月 21 日
7. Pi

   [可预测的临时扩展安装路径允许在共享 Linux 主机上进行本地提权](https://github.com/earendil-works/pi/security/advisories/GHSA-jfgx-wxx8-mp94)

   安全公告 高危 6 月 8 日
8. OpenClaw

   [从自动化到感染：OpenClaw AI 智能体的技能如何被武器化](https://blog.virustotal.com/2026/02/from-automation-to-infection-how.html)

   2 月 2 日
9. Hermes Agent

   [终端后端 Bot Desktop 的 screen 环境文件为智能体机器进程设置任意环境变量](https://github.com/NousResearch/hermes-agent/security/advisories/GHSA-p22p-9ph6-gmrh)（译注：原文 "screen env file" 语义不明，"screen" 可能指终端复用工具 screen 或某项功能名）

   安全公告 高危 11 月 19 日

Claude Duet 和 Tasks in Gemini 目前还没有相关报道。

## 你该选哪款 AI 智能体

你该试试哪款智能体？

- **我想把数据放在自己的电脑上**：[我会选 Hermes。](#hermes-agent) 用 Hermes，你可以把数据留在自己的电脑上。这就是我用它的原因。
- **写代码时能拿来搭建的东西**：[我会在 Pi 上搭建。](#pi) 如果你写代码，Pi 是个不错的起点。Hermes 和编程智能体配合得也很好，我还专门写过一篇关于同时运行多个编程智能体的文章。[同时运行多个编程智能体](https://chasekeating.com/blog/agent-orchestration-tools)。
- **在 Slack 或 Teams 里帮我的团队**：一条 Slack 消息该触发一项任务吗？
  - 是的，我就是想让它干这个：[我会试试 Grok Bot。](#grok-bot) 收到 Slack 消息时，Grok Bot 可以启动一项任务。如果你不介意各个 Bot 共用一台电脑，我会选它。
  - 我更愿意自己直接问它：[我会选 dots。](#chatgpt-dots) 你可以在 Slack 或 Teams 里和 dots 对话。如果你的团队已有 ChatGPT Business 席位，dots 已经包含在内。
- **简单点的东西。最好完全不用碰终端。**：已经在为 ChatGPT Pro 或 Business 付费了吗？
  - 是的，我在付：[我会从 dots 开始。](#chatgpt-dots) 你的 ChatGPT Pro 或 Business 套餐已经包含 dots，你可以不用打开终端。
  - 没有，都没付：[我会试试 Tasks in Gemini。](#tasks-in-gemini) 我自己还没试过，但用个人 Google 账号设置起来似乎很容易。而且还是免费的。

经营小企业？无论你选哪款智能体，开始时只给它一个应用的只读权限。

## 数据放在哪里最重要

如果它能按定时或触发器全天候运行，那就是 A。偶尔检查一次的得分较低。我想读到并修正它记住的东西，它还应该保留自己摸索出来的技能。

对于数据，我看的是谁的电脑保存着你的东西，以及安全表现如何。设置难度从应用登录到自己搭建沙箱不等。价格和准入我一起打分。付费套餐仅仅让你加入等候名单的话，得分不高。

数据和记忆最重要，但最终由我来定。用了 dots 几周后，尽管 Duet 的各项评分更好，我还是把它排在了 Duet 之上。Pi 在独立工作上得了 F，记忆得了 D。它仍然是我的第二名，因为它是我完全拥有的另一款。

评分卡：悬停或点按某个评分查看原因。

| 智能体 | 级别 | 无需你操心 | 记忆与技能 | 你的数据 | 设置 | 价格与准入 |
| --- | --- | --- | --- | --- | --- | --- |
| Hermes Agent | S | A | A | A | C | A |
| Pi | A | F | D | A− | D | A |
| ChatGPT dots | A | A− | D | C | A | B |
| Claude Duet | B | B+ | A− | B+ | A | D |
| Tasks in Gemini | B | B+ | B | C | A+ | A |
| Grok Bot | B | A | C | D | A− | C |
| Muse | C | A− | A | D | A | A− |
| OpenClaw | C | A | A− | D | D | A |

各评分如何界定

无需你操心

- **A** 在自己的电脑上全天候独立运行，支持定时与事件触发
- **B** 在后台运行，但只做定期检查或有限的定时
- **F** 无内置功能

记忆与技能

- **A** 可以阅读、编辑或导出的记忆，外加它自己打造的技能
- **C** 只能通过询问看到的记忆
- **D** 完全看不到的记忆，或没有内置记忆

你的数据

- **A** 运行在你控制的硬件上，开源，安全记录较少
- **C** 大厂的云，配标准控制措施
- **D** 有记录在案的信任问题，比如安全事件、多个 Bot 共用登录信息，或数百条安全公告

设置

- **A** 一个应用加一次登录
- **C** 一台服务器、一个终端和 API 密钥
- **D** 一个终端加上自己搭建的沙箱

价格与准入

- **A** 免费，或几乎对所有人开放
- **D** 少数几个国家的等候名单

## 其他没进名单的 AI 智能体

Claude Cowork 会执行你交给它的任务，[自 10 月起，它默认在 Anthropic 的云端运行这些任务](https://support.claude.com/en/articles/15520349)。我选了 Duet，因为它会在两次请求之间盯着你的账号。

[Perplexity Computer](https://docs.perplexity.ai/docs/getting-started/integrations/computer-mcp-server) 可以让多个模型在云端处理同一项任务。我更愿意用它来做研究或搭建东西，而不是在我离开时让它盯着各种事情。

[TechCrunch 称 Meta 已同意于 2025 年 12 月收购 Manus](https://techcrunch.com/2025/12/29/meta-just-bought-manus-an-ai-startup-everyone-has-been-talking-about)，而 Meta 凭借 Muse 已经在我的名单上了。

Moonshot 托管了 [Kimi Claw](https://www.kimi.com/bot)，它是 OpenClaw 的衍生品之一，所以你可以不用自己搭建服务器。不过，你的技能仍然来自同一个注册表（registry）。

Nod 引起了我的注意，因为它是[基于 Pi 打造的](https://nod.n8n.io/docs/how-it-works/agent-runtime/)，而 Pi 在这里已经排第二。你可以[在自己的电脑上用自己选的模型运行它，并通过 Telegram 或 WhatsApp 和它对话](https://nod.n8n.io/)。我还没试过，而且 [n8n 的研究预览版才发布三周](https://blog.n8n.io/meet-nod/)。

![n8n Labs 的 Nod 官网，标有 Research preview，标题为「认识 Nod」，称它是一款开源个人智能体、拥有自己的电脑，上方是下载和查看代码的按钮，下方是一个显示晨间收件箱摘要的对话](images/img-10-3f1c7d.webp)

Nod 官网，nod.n8n.io。

## 这些内容有一半在 11 月变了

![一块薄荷绿霓虹灯招牌，写着 PERSONAL AI AGENTS，立在一栋巨大的黑色钢铁公寓楼的屋顶上，雨中许多窗户里亮着小小的助手灯光，一个人靠在亮着灯的阳台上](images/img-11-15bfc9.webp)

11 月初，Grok Bot 还在 beta 阶段，Google 还把它的智能体叫 Spark。[n8n 于 10 日发布了 Nod](https://blog.n8n.io/meet-nod/)，[Grok Bot 第二天发布了 1.0 版](https://x.ai/news/grok-bot-1-0)。17 日，[Google 给它的智能体改了名并开始免费提供](https://blog.google/innovation-and-ai/products/gemini-app/tasks-in-gemini-free-new-features/)。

[Muse 于 24 日进入英国](https://about.fb.com/news/2026/11/muse-now-available-in-the-uk-muse-does-the-work-you-stay-in-control/)，[Duet 在 25 日前后新增了四个国家](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet)。[Hermes 于 28 日发布了 v0.23.5](https://github.com/NousResearch/hermes-agent)。

[OpenClaw 那个月发布了不多不少十二个稳定的 2026.11.x 版本](https://github.com/openclaw/openclaw/releases)。

我会随着变化更新这份榜单。分级表上方的日期告诉你我上次是什么时候改的。我敢打赌 Hermes 会保持原位，主要是因为如果有什么让我不满意，我可以自己修。
