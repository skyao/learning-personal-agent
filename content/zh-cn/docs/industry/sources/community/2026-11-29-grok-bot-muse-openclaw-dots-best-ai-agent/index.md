---
title: "七款 AI 智能体对照：Grok Bot、Muse、OpenClaw 与 Dots"
linkTitle: "七款智能体对照"
date: 2026-11-29
originalTitle: "Grok Bot vs Muse vs OpenClaw vs Dots: Best AI Agent"
sourceUrl: "https://medium.com/@mansi.more943/grok-bot-vs-meta-muse-vs-openclaw-vs-chatgpt-dots-which-ai-agent-2026-ebe0038fd76a"
author: "Mansi More"
publisher: "Medium"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-11-30
tags: [安全, 运行环境, 记忆与上下文, 开放与价格]
products: [dots, muse, grok-bot, claude-duet]
---

{{< source-info >}}

**收录说明**：原站直接下载与浏览器 UA 均返回 Cloudflare 验证页（403），Wayback 无快照；改用作者 Medium RSS 全文抽取，抽取结果与页面抓取文本逐段核对一致，图片为 RSS 内嵌的原文配图，已本地化；删去文末作者联系方式与订阅链接，保留正文收尾句。RSS 标题为 "Best Personal AI Agent in 2027: Meta Muse vs ChatGPT Dots vs Grok Bot vs Claude Duet"，与页面标题不同，原文标题以页面为准。文中讨论的 Manus 为通用智能体及其聊天应用版 Manus Agents，未提及 Manus Cue，products 未列入 manus-cue；OpenClaw、Hermes Agent 暂无产品目录。

**内容摘要**：作者以两条标准——智能体运行在厂商云端还是用户自己的硬件上、服务对象是个人、工作、小企业还是团队——对照七款 Personal Agent：ChatGPT Dots、Muse、Grok Bot、Claude Duet、OpenClaw、Hermes Agent 与 Manus。文中指出，四款大厂产品在 2026 年 8 月 11 日 Grok Bot 内测至 10 月 21 日 Claude Duet 发布的约十周内相继上线，而 OpenClaw 与 Hermes 等开源方案更早实现了“住在聊天应用里、自带电脑的智能体”。各产品的运行位置、价格与开放程度逐一列出，例如 Dots 包含在 ChatGPT Pro（每月 100 美元起）等套餐中，Muse 免费起步，Grok Bot 每月 30 美元起，Duet 为仅限美国的候补研究预览。安全一节对比四家大厂的审批与限制设计：Muse 由独立智能体 Sentinel 审批联网，Dots 自主探索时应用连接只读并可被监控暂停，Duet 即使经用户批准也不交易证券或转移资金，Grok Bot 的审批取决于用户自定规则；开源方案则把安全责任完全交给用户。

**保留理由**：这是目前已收资料中唯一把四款大厂 Personal Agent 与 OpenClaw、Hermes、Manus 放在同一框架下对照的独立作者文章，逐项注明了各家安全设计的来源；其中关于 Dots 只读探索、Grok Bot 单台共享电脑不构成安全边界等细节，是已收官方资料中没有的。

---

再加上 OpenClaw 与 Hermes Agent。每个 AI 智能体做什么、要多少钱、哪个免费，以及一个能告诉你该用哪个的问题。

![五个住在厂商云里，两个跑在你掌控的硬件上。](images/img-01.jpg)

五个住在厂商云里，两个跑在你掌控的硬件上。

你可能见过一张流传的「AI 智能体的类型」图。七个方块，七个友好的图标：ChatGPT Dots、Muse、Grok Bot、Claude Duet、OpenClaw、Hermes 和 ManusBot。它点出了名字，却没解释其中任何一个实际做什么。

于是我一头扎了进去。有三件事让我意外。

第一，其中一个名字是错的。ManusBot 不是官方产品名。那个方块几乎肯定是 Manus，来自新加坡 Butterfly Effect 的通用智能体。它的聊天应用版本叫 Manus Agents，自 2026 年 2 月起就住在 Telegram 里。

第二，名单上四款大厂智能体的上线时间彼此相差约十周，从 8 月 11 日的 Grok Bot 内测到 2026 年 10 月 21 日的 Claude Duet。剥开外壳看，它们惊人地相似。

第三，这个想法最早来自开源。OpenClaw 和 Hermes 在大厂推出各自版本之前好几个月，就已经在跑「一个住在你聊天应用里、自带电脑的智能体」。

所以这其实不是七种类型。目前还没有行业标准的方式来给智能体产品分类。我找到最接近的是 [Dealroom 9 月的市场地图](https://dealroom.co/charts/personal-ai-agent-startups)，可连它都漏掉了更晚上线的 Duet。更好用的办法是问两个问题：

1. 智能体跑在谁的电脑上：厂商的云，还是你掌控的硬件？
2. 它是为谁做的：为你个人、为工作中的你、为一家小企业，还是为一整个团队？

回答完这两个问题，那张图自己就排好了。

![我的框架，不是行业标准：每个智能体跑在哪里、为谁而做。](images/img-02.jpg)

我的框架，不是行业标准：每个智能体跑在哪里、为谁而做。

## 它们的共同点

在讲差异之前，先说共同线索。名单上每个智能体都有一台自己的电脑，要么是厂商云里的一台虚拟机，要么是你自己跑的一台机器。正因如此，你关掉应用后它还能继续工作：打开浏览器、填写表单，几小时后带着做完的事回来。

这就是相对我们习惯的聊天机器人的真正转变。聊天机器人回答问题。这些智能体会跑差事、追截止日期，在你笔记本合着的时候查你的收件箱。这也意味着它们出错时能造成真正的损害，所以下面的安全细节比功能清单更重要。

现在，说这七个。

## ChatGPT Dots（OpenAI）

![ChatGPT Dots](images/img-03.jpg)

Dots 是 OpenAI 放在 ChatGPT 里的常驻智能体。把它想成一个你登出后还在干活的同事。

- [于 DevDay 发布](https://siliconangle.com/2026/09/29/openai-launches-dots-always-on-ai-agents-in-chatgpt-with-their-own-cloud-computers/)，2026 年 9 月 29 日。
- 每个 Dot 有自己的云电脑。你可以打开它、看它工作。
- 通过 OpenAI 的插件连接 4,000 多个应用。
- 从 ChatGPT、Slack 或 Microsoft Teams 给它发消息。上下文跟着你在它们之间走。
- 同时处理几个项目，从你的反馈中学习，并发送进度更新。
- 含在 ChatGPT Pro（每月 100 美元起）、Business Premium（每席位每月 125 美元）以及 Enterprise、Edu 和 Healthcare 工作区中，[据 OpenAI 文档](https://learn.chatgpt.com/docs/dots)。Free、Go 和 Plus 没有，且 EEA、英国和瑞士的 Pro 用户仍无法使用。

*我的看法：给那些已经在付 Pro 的职场人士的常驻智能体。*

## Muse（Meta）

![Muse](images/img-04.jpg)

Muse 是 Meta 的个人智能体，[于 2026 年 9 月 8 日发布](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/)，定位是「为每个人打造」。它是这里最贴近消费者的一个。

- 跑差事：发邮件、订行程、浏览网页、填写表单，甚至替你谈判。
- 住在美国、加拿大、日本和新加坡的 Muse 应用与 muse.ai 上。WhatsApp 接入仍在少数国家测试。
- 在 Meta 的 Muse Spark 模型上，于「Muse Secure VM」内工作。Meta 说更新的 [Muse Wonder](https://about.fb.com/news/2026/10/introducing-muse-wonder-models/) 很快会驱动它，从订阅用户开始。
- 通过 Link by Stripe 用一次性卡付款，所以它从来看不到你的卡信息。你分享的密码进入安全存储，Muse 看不到。
- 第二个智能体 Sentinel 必须先批准，Muse 才能访问互联网。
- 据[扎克伯格](https://www.cnbc.com/2026/10/21/anthropic-preview-of-claude-duet-personal-ai-agent-take-on-muse-dots.html)，美国与加拿大有 1,000 万以上的人在约六周内设置了它。那是设置数，不是日活。
- 大部分事情免费，重度使用有付费套餐。

*我的看法：日常差事跑腿的。如果你本来就生活在 WhatsApp 里，这是最容易的起点。*

## Grok Bot（xAI + Cursor）

![Grok Bot](images/img-05.jpg)

[Grok Bot](https://x.ai/bot) 是大厂智能体里最面向团队的。你可以只为自己建一个 Bot，但它是围绕一整个团队共享的一组 Bot 来设计的。

- 来自 xAI（现并入 SpaceX）与 Cursor。你用 Cursor 账号登录。2026 年 8 月 11 日内测，[1.0 版](https://x.ai/news/grok-bot-1-0)于 11 月 2 日发布。
- 每个 Bot 承担一项工作。Bot 并行工作并传递任务，比如一个发票 Bot 把发票交给核对采购订单的应付账款 Bot。
- 登录 Zendesk、Linear 这类工具，你示范一次它就学会一个工作流。
- 在 Slack 和 Teams 里工作，并能在 Team、Enterprise 和 Ultra 套餐上加入 Google Meet、Zoom 或 Teams 通话。
- 不是 Grok 聊天机器人，也不是在 X 上回复的那个 Grok 账号。
- 每月 30 美元起（Premium），然后 100 美元（Super）和 200 美元（Ultra）。共享的团队 Bot 需要 Team 或 Enterprise 套餐。电脑托管在美国。
- 提醒：据报道马斯克 11 月初说它服务成本太高，一些付费用户提前撞到了每周上限。

*我的看法：给一整个团队的 AI 同事。*

## Claude Duet（Anthropic）

![Claude Duet](images/img-06.jpg)

Duet 是 Anthropic 的主动型智能体，[于 2026 年 10 月 21 日发布](https://claude.com/blog/claude-duet)。它不等任务，它会先给你发消息。

- 面向专业人士与小企业主。
- 每天早上发一份简短简报，每隔几小时检查你连接的应用，只在有事需要你时提醒。
- 在 iOS、Android 和 claude.ai 上是独立应用，但共享你的 Claude 记忆、技能和已连接应用。
- 跑在自己的虚拟机上，带浏览器，所以你的笔记本可以一直合着。围绕 Claude Opus 5.5 设计。
- 6,000 多个连接器与插件，包括 Gmail、Slack、QuickBooks、Stripe、Gusto、DocuSign、HubSpot 和 Shopify。
- 硬性限制：即使你批准，它也不交易证券或在账户间转移资金。
- Anthropic 说它在订票这类个人差事上较弱，而且目前还无法向你展示它的浏览器。
- 仅限美国的候补研究预览，含在 Claude Pro、Max 和 Ultra 中。

*我的看法：小企业的幕僚长。*

## OpenClaw（开源）

![OpenClaw](images/img-07.jpg)

[OpenClaw](https://github.com/openclaw/openclaw) 是给上面这一切定下模板的开源智能体。你运行它，你拥有它。

- 由奥地利开发者 Peter Steinberger 于 2025 年 11 月以 Warelay 之名起步。几经改名（CLAWDIS、Clawdbot、Moltbot）后，于 2026 年 1 月 30 日成为 OpenClaw。
- 由非营利的 OpenClaw Foundation 照看。Steinberger 2 月加入 OpenAI，但 OpenClaw 不是 OpenAI 的产品。
- 跑在你自己的硬件上，用你选的任何模型：Claude、GPT、DeepSeek 或本地模型。
- 从 WhatsApp、Telegram、Slack、Discord、iMessage、Signal 以及其他 20 多个应用和它聊天。
- 运行 shell 命令、驱动浏览器，并处理邮件、日历和文件。
- 免费、MIT 许可，截至 11 月中旬约有 39.4 万个 GitHub star。
- 安全由你负责。[Koi Security 发现](https://thehackernews.com/2026/02/researchers-find-341-malicious-clawhub.html)，2026 年 2 月 ClawHub 上 2,857 个技能中有 341 个恶意技能；The Register [批评 OpenClaw 2.0](https://www.theregister.com/ai-and-ml/2026/08/31/openclaw-20-pours-glitter-on-slow-burning-security-dumpster-fire/5293492) 在沙箱关闭的状态下发布。

*我的看法：如果你对命令行得心应手，很好。如果你不是，它自己的一位维护者* [*在 1 月警告过*](https://techcrunch.com/2026/01/30/openclaws-ai-assistants-are-now-building-their-own-social-network/)，说它「太危险」，无法安全使用。

## Hermes Agent（Nous Research）

![Hermes Agent](images/img-08.jpg)

[Hermes Agent](https://github.com/nousresearch/hermes-agent) 是 OpenClaw 最接近的开源对手，来自 Nous Research。别和 Nous 更早的 Hermes 语言模型搞混。

- 免费、MIT 许可、自托管。从 Telegram、Discord、Slack、WhatsApp、Signal 或邮件和它聊天。
- Nous 称它为「自我改进的 AI 智能体」。它在完成艰难任务后写出新技能，并在使用中不断完善。
- 搜索自己过去的会话，随时间构建出你的画像。
- 内置调度器用于无人值守任务，40 多个内置工具，支持 MCP。
- 跑在「一台 5 美元的 VPS、一个 GPU 集群，或无服务器基础设施」上。
- 从 OpenClaw、Claude Code、Codex CLI 和 Cursor 导入设置、记忆与技能。
- 安全选项：Docker 这类隔离后端、运行命令前审批、新发信人审批。一位[独立研究者的审计](https://github.com/NousResearch/hermes-agent/issues/7826)在 4 月标出了有风险的默认值，维护者称那是文档中已说明的行为。
- 截至 11 月中旬约有 26.3 万个 GitHub star。Nous 于 2026 年 10 月[完成 9,000 万美元 B 轮融资](https://techcrunch.com/2026/10/07/nous-research-confirms-it-hit-1-5b-valuation-launches-ai-agents-for-business-users/)，估值 15 亿美元。
- 不想自己跑服务器？Nous Portal 托管，每月 20 美元起。

*我的看法：自托管智能体，你用得越多它越好。*

## 「ManusBot」（其实是 Manus）

![Manus](images/img-09.jpg)

ManusBot 不是官方产品名。那个方块是 Manus，来自 Butterfly Effect 的通用智能体。Manus 的帮助页确实把它的 Slack 和 LINE 机器人称作「the Manus Bot」，但产品是 Manus，其聊天应用版本是 Manus Agents。

- Butterfly Effect 总部在新加坡，创办于中国。
- Manus 于 2025 年 3 月以邀请制 beta 开放。据报道，邀请码被挂出转卖，价格达数万元人民币。
- 机器人版本 Manus Agents [于 Telegram 上线](https://siliconangle.com/2026/02/16/manus-launches-personal-ai-agents-telegram-messaging-apps-come/)，2026 年 2 月 16 日。你扫码连接。它现在也能在 Slack 和 LINE 里工作。
- 选快速模式或深度推理模式，然后交给它一个多步骤任务：找公寓、订酒店、建网站。
- 聊天智能体跑在 Manus 的服务器上，所以没什么要搭建的。它主要基于其他公司的模型构建，比如 Claude 和 Qwen，而不是训练自己的。
- 不属于 Meta。Meta 于 2025 年 12 月宣布了一笔 20 亿美元的交易，[中国在 2026 年 4 月下令撤销](https://techcrunch.com/2026/04/27/china-vetoes-metas-2b-manus-deal-after-months-long-probe/)，8 月 Manus [表示将回到](https://www.cnbc.com/2026/08/11/manus-china-meta-acquisition.html)独立公司运营。
- 免费的按额度套餐加付费档。价格常变，注册前先核对。

*我的看法：Telegram 里一个能干、零搭建的智能体。*

## 开源先到。

![这个模式始于开源和一家创业公司。大厂在 2026 年 8 月至 10 月之间跟进。](images/img-10.jpg)

这个模式始于开源和一家创业公司。大厂在 2026 年 8 月至 10 月之间跟进。

把上线日期排成一条线，故事就出来了。Manus 于 2025 年 3 月开放。OpenClaw 于 2025 年 11 月出现。Manus 的 Telegram 智能体与 Hermes Agent 于 2026 年 2 月到来。然后大厂一款接一款：8 月 Grok Bot 内测，9 月初 Muse，9 月底 Dots，10 月 Duet。

大厂并没有发明这种常驻、聊天原生、自带电脑的智能体。开源构建者和一家创业公司证明了人们想要它，大厂随后跟进，把托管、护栏和计费包在同一个想法外面。

## 安全的取舍

四家大厂都从相似的规则出发。智能体在云机器上工作；它登录但不看到你的密码，付款或发送这类风险步骤可以留待你批准。严格程度差别很大：

- Muse 有 Sentinel，一个独立智能体，必须批准它的互联网访问。
- Dots 在自己主动探索时，应用连接是只读的，监控系统可以暂停或停止它。自动审核决定哪些需要你同意，你也可以让它不问就行动。
- Duet 对交易和转移资金有硬性禁令，即使你批准也照样生效。
- Grok Bot 的审批取决于你设定的规则，而一个人所有的 Bot 共享一台云电脑，所以 xAI 说不要把不同的 Bot 当作安全边界。在所有者或经理批准之前，Bot 之间不能在团队内共享学到的东西。

用 OpenClaw 和 Hermes，这些决定由你来做。这才是真正的取舍。你获得对智能体、它的记忆和凭据的完全控制，同时也继承了把它全部锁好的工作。

## 那你该用哪一个？

我会这样选：

- 如果你想要生活事务上的帮助，而且本来就生活在 WhatsApp 里，试试 Muse。它免费起步。
- 如果你想要一个整天推进你项目的东西，而且已经在付 ChatGPT Pro，Dots 是自然之选。
- 如果你经营一家小企业，一天的时间都消失在 Gmail、QuickBooks 和 Stripe 的通知里，去排 Claude Duet 的候补。
- 如果你想要给一整个团队的 AI 同事，尤其是在 Slack 和会议里，看看 Grok Bot。
- 如果你技术出身，想拥有一切并自选模型，试试 Hermes Agent 或 OpenClaw，并对第三方技能保持警惕。
- 如果你想要 Telegram 里一个能干、零搭建的智能体，那就是 Manus。

这里所有价格与可用性均为 2026 年 11 月 13 日的情况，我敢打赌其中一些在年内就会变。让智能体全天候运行很贵。马斯克据报道的成本抱怨、OpenAI 对 Pro 用量限制的急转弯，以及 Duet 从 Claude 常规用量限制中扣取，都指向同一个方向。这些智能体下一轮的差异，大概不会在于它们能做什么，而在于它们要多少钱、谁被允许使用。

下次有人分享那张图，你可以告诉他们：ManusBot 就是 Manus。

**构建愉快！！🚀**
