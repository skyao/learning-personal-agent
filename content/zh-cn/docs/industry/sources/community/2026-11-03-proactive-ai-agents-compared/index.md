---
title: "2026 年主动型 AI 智能体：Dots、Muse、Grok Bot、Instinct、OpenClaw 与 Hermes 对比"
linkTitle: "六款主动型智能体对比"
date: 2026-11-03
originalTitle: "Proactive AI Agents in 2026: A Practical Comparison of Dots, Muse, Grok Bot, Instinct, OpenClaw, and Hermes"
sourceUrl: "https://dev.to/lightningdev123/proactive-ai-agents-in-2026-a-practical-comparison-of-dots-muse-grok-bot-instinct-openclaw-2m63"
altUrls: ["https://medium.com/@bishakhghosh0/proactive-ai-agents-in-2026-dots-muse-grok-bot-instinct-openclaw-and-hermes-compared-88c82437573d"]
author: "Lightning Developer"
publisher: "DEV Community"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-11-29
dateNote: "dev.to 版 2026-11-03 发布；同题 Medium 版（作者 Bishakh Ghosh）已于 2026-11-06 收录，dev.to 版（作者 Lightning Developer）为扩充改写，新增“主动型智能体为何此时出现”“托管与自托管取舍”等节，各产品节亦有扩充，本轮改以 dev.to 版为准，旧译文作废，已重新翻译；文中自述事实核查于 2026-10-31"
tags: [实测评测, 安全, 持续执行, 运行环境]
products: [dots, muse, grok-bot, instinct]
---

{{< source-info >}}

**收录说明**：直接下载 dev.to 全文；与已收 Medium 版同题，dev.to 版篇幅更长、新增两节、各产品节均有扩充，改以 dev.to 版为准；删去作者头像、标签行与文末评论区，3 张正文配图已本地化。原文全文存于本目录的 original.md，网站上不显示，已翻译。判断依据为通读全文后的记录：Dots、Muse、Grok Bot、Instinct 四节为案头梳理，OpenClaw 与 Hermes 两节为作者动手实测（含真实命令与输出）；文内无逐条出处链接，个别数字（如 Dots 起价、Instinct 估值）未核实，摘要中未照抄存疑数字。文中称 Muse“没有日程界面与事件触发”“仅限美国”，与其他资料不符：官方帮助文档有基于位置的提醒（见[帮助：提醒与定时任务]({{< relref "/docs/muse/sources/official/2026-09-08-help-reminders-scheduled-tasks" >}})），NYT 实测中 Muse 在作者到达攀岩馆时发来训练计划（见[NYT 五项任务]({{< relref "/docs/industry/sources/media/2026-10-25-nyt-five-killer-tasks" >}})），Muse 已于 10-23 在日本、10-27 在新加坡上线（见[日本上线]({{< relref "/docs/muse/sources/official/2026-10-23-japan-launch" >}})、[新加坡上线]({{< relref "/docs/muse/sources/official/2026-10-27-singapore-launch" >}})），照录原文。

**内容摘要**：作者以触发方式（定时、事件、自唤醒）与「静默路径」（无事可不说话）为框架，对比六款主动型智能体，并新增“主动型智能体为何此时出现”“托管与自托管取舍”两节。Dots 跑在 OpenAI 云、后台研究只读，无 webhook 触发；Muse 每用户一个专用云 VM，提案代理与持真实凭证的 Sentinel 分离，支付用一次性 Stripe Link 卡；Grok Bot 是六款中唯一能即时响应 GitHub issue 的托管产品，但所有 bot 共享 Cursor 云上一台电脑。OpenClaw 与 Hermes 两节为作者实测：建 cron 任务、测 webhook 签名验证并发现时区 bug。结论是分层建立信任，先只读研究、再定时简报、最后接 webhook 任务；文末附自托管安全检查清单。

**保留理由**：一次对比六款产品、覆盖已跟踪的 Dots、Muse、Grok Bot、Instinct 四款，有原创分析框架与对 OpenClaw、Hermes 的真实动手测试；对 Muse 与 Grok Bot 安全架构的对比是仓库现有资料较少涉及的角度；dev.to 扩充版比已收 Medium 版新增两节分析与更详的产品细节。

---

2026 年主动型 AI 智能体：Dots、Muse、Grok Bot、Instinct、OpenClaw 与 Hermes 对比

只在你输入时才作答的 AI 助手很容易理解，因为在你提问之前什么都不会发生。新一代个人智能体有意打破了这条规则。在把收件箱交给其中一款之前，这改变了你应当检查的内容。

2026 年 8 月 11 日至 10 月 21 日期间，[xAI](https://x.ai) 推出了 Grok Bot，[Meta](https://about.meta.com) 推出了 Muse，[OpenAI](https://openai.com) 推出了 OpenAI Dots，[Anthropic](https://www.anthropic.com) 预览了 Claude Duet。它们都设计为在你关闭应用后继续工作，并先向你发消息。[Instinct](https://instinct.com) 是一款通过短信联系的智能体，到 10 月时估值已达 100 亿美元。开源一侧更早到达：[OpenClaw](https://openclaw.ai)（10 月 31 日时 GitHub 上有 393,525 颗星）默认每 30 分钟运行一次心跳（heartbeat），[Hermes Agent](https://hermes-agent.nousresearch.com)（259,065 颗星）在你自己的机器上运行 cron 任务和带签名的 webhook。

下文从触发方式、托管方式、凭证与价格四个方面对比六款智能体。贯穿全文的示例是工作日早上 8 点的一份简报——只有需要决策时才开口，外加一个新的 GitHub issue。事实已核查，OpenClaw 与 Hermes 的命令于 10 月 31 日在干净的 Docker 容器中运行过。

## 主动型智能体为何此时出现

这一转变成为可能，是因为模型延迟已降到足够低，智能体可以安静地运行多个回合。一代以前，AI 助手必须等待用户提示，因为运行后台循环的成本太高了。现在，前沿模型可以在一分钟内处理收件箱、汇总日历，并决定是否发送消息。缺失的一环不是智能，而是自主开启一个回合的许可。

主动型智能体还受益于更好的工具集成。它们可以通过连接器读取 Gmail、Slack、GitHub 和日历 API，可以运行浏览器会话，可以执行代码。这让它们能胜任真正的工作，但也扩大了攻击面。业界仍在学习如何构建这些系统的安全版本。

另一个驱动因素是这些智能体的 API 原生（API-native）属性。它们中有许多构建于相同的模型提供商之上，使用开发者已经理解的相同 webhook 原语。这就是开发者能在几分钟内用一个 GitHub webhook 搭建好自托管智能体的原因。入门门槛比一年前低得多。

## 是什么让 AI 智能体具有主动性

当智能体在没有你发来新消息的情况下开启一个回合时，它就是主动的。触发方式可以是定时任务，通常意味着一个 cron 表达式；可以是事件，如 webhook、Slack 提及或 GitHub 推送；也可以是自唤醒（self-wake），即智能体自行决定何时再查看，或定期执行一轮检查，询问是否有需要注意的事。

自唤醒是新的部分，它只有在允许智能体什么都不说时才成立。OpenClaw 的默认心跳提示词以「如果无需关注任何事，请回复 NO_REPLY」结尾。当 cron 任务的最终回复包含 [SILENT] 时，Hermes 会跳过投递。这条静默路径（quiet path）很重要。如果智能体总是回复，它就成了垃圾信息，你很快就会学会忽略它。好的主动型智能体应当少发消息，而不是多发。

另一个变化是风险。无人值守的智能体在加载了你的登录凭证的情况下读取不受信任的文本，如电子邮件和 GitHub issue 正文。这改变了威胁模型。邮件中的提示词注入（prompt injection）可以触及智能体的工具。智能体可能不够老练，无法理解所请求的行动是恶意的。它可能根据从未被明确要求处理的文本发送邮件、创建 issue 或更新记录。这就是如今每个严肃的主动型智能体都有某种审批层（approval layer）、沙箱（sandbox）或凭证分离机制的原因。

智能体编排（agent orchestration）与智能体执行（agent execution）之间也有区别。主动型智能体可以是一个协调者，决定需要做什么并委派给其他智能体；也可以是亲自执行任务的单个智能体。OpenAI Dots 偏向协调。Grok Bot 更像一支共享同一环境的智能体团队。Hermes 与 OpenClaw 更接近带有大语言模型参与的传统自动化框架。理解这些差异很重要，因为它们影响凭证存放在哪里，以及受攻陷的智能体能造成多大的损害。

另一个重要概念是投递。主动型智能体需要一个渠道来联系你。Telegram、Slack、电子邮件、短信和 WhatsApp 都很常见。有些智能体使用自己的通知系统。投递渠道不只是一个用户体验细节，它也是一个攻击面。如果攻击者能伪造该渠道，就能把消息注入智能体的上下文。有些系统通过使用带签名的 webhook 和经过身份验证的渠道来解决这个问题，有些则依赖提供商的基础设施。

## 快速浏览全场

在对比六款产品之前，先并排看一下它们会有所帮助。下表汇总了主要选项。它并不详尽，但抓住了对大多数开发者而言重要的差异。

| 智能体 | 运行位置 | 通过什么开始工作 | 价格与获取方式 |
| --- | --- | --- | --- |
| OpenAI Dots | OpenAI 云电脑，可选连接到你自己的电脑 | 自唤醒、定时任务、只读研究 | Pro 起价 100 美元/月，Business Premium、Enterprise |
| Meta Muse | 每用户一台 Muse Secure VM | 后台任务、主动建议 | 免费套餐，Power 20 美元，Maximum 100 美元；仅限美国 |
| Grok Bot | 每个账号一台共享电脑，位于 Cursor 云 | 按时间表或 Slack、GitHub、邮件与 webhook 事件触发的例行任务（Routine） | Beta 版，包含在 X 与 Cursor 套餐中 |
| Instinct | Instinct 自己的手机与电脑 | 先发短信提醒你 | 早期试用，无公开价格 |
| OpenClaw | 你的机器（Node.js Gateway） | 30 分钟心跳、cron 与事件自动化 | 免费，MIT 协议；模型费用自付 |
| Hermes Agent | 你的机器（Python 网关） | Cron 任务、带签名的 webhook | 免费，MIT 协议；模型费用自付 |

这里有两个大家族。托管型智能体运行在供应商的电脑上。这意味着它们可以在你的笔记本合上时继续工作。开源智能体运行在你自己的机器上，所以只有在网关运行时才工作。两个家族各有安全上的取舍。托管型智能体会把你的数据放在别人的基础设施上。自托管智能体则要求你保护好自己的机器并谨慎处理密钥。

## 托管与自托管的取舍

托管型智能体吸引人，因为它们几乎不需要技术搭建。你点一个按钮、连接一个账号，智能体就开始运行了。提供商负责正常运行时间、扩展、打补丁和模型更新。缺点是你把数据托付给了提供商。即使传输过程有强加密，提供商如果愿意仍可访问你的内容。有些提供商提供带有数据处理协议的企业合同，有些则不提供。

自托管智能体需要更多工作。你需要一台一直开着的机器，需要安装网关、管理依赖并保持更新，需要决定如何暴露 webhook 端点，还需要自己处理密钥。作为交换，你对智能体的行为有完全的可见性。你可以检查日志，可以修改源代码，可以添加自己的安全控制。

还有一条中间道路。你可以在云 VM 上运行自托管智能体，让它通过 [Pinggy](https://pinggy.io) 这样的隧道与外界通信。这样既有自己服务器的隐私，又有公开 URL 的便利。它解决不了打补丁的问题，但解决了网络问题。

## OpenAI Dots：决定何时回头检查的协调者

[OpenAI Dots](https://openai.com) 位于 OpenAI 的云端，拥有自己的电脑和浏览器。它运行在 GPT-6 Astra 上，自行决定何时暂停与恢复。后续跟进不需要固定时间表。它的后台研究是只读的，后续行动需要相应的权限。你用平实的语言、附上时区与结束日期提出简报需求，它就会出现在「Scheduled」（已排程）下面。行动要经过你自定义的规则，如针对外发邮件的「采取行动前先询问」。

OpenAI 的文档没有描述 webhook 触发方式，所以 GitHub issue 要等到 dot 下次检查你的应用时才会被处理。它的强项是协调：把工作交给 ChatGPT Work 与 Codex，并追踪每项工作。它是监督型智能体（supervisor agent），而不只是简单的任务执行器。dot 模型的有趣之处在于，它可以决定先去做研究、回来、等一会儿、再继续。这与在固定时间触发的 cron 任务不同。

Personal Pro 不包括欧洲经济区、英国和瑞士，每个账号只能有一个 dot。价格很高，所以它面向已经深度使用 OpenAI 生态的专业人士。实际使用中，Dots 感觉像一位托管的首席幕僚。它可以准备简报、监控仪表盘、留意项目进展。它不像 Grok Bot 那样为事件驱动自动化而设计。

关于 Dots 需要理解的一点是，它的环境是短暂的，但足以支撑长期运行的任务。它有浏览器、文件系统，并能使用 GPT-6 Astra 的推理能力。只读研究模式是一项强有力的安全特性。这意味着 dot 可以浏览网页、读取你已连接的应用，但除非你为某项行动授予了特定权限，否则它不能修改任何东西。这与把一台共享电脑的完全访问权交给机器人是不同的安全取舍。

一个常见问题是 Dots 能否对外部事件作出反应。截至 2026 年底的答案是不能，至少不能通过 webhook。它可以按时间表轮询应用，但如果一个紧急 issue 在上午 9:17 到达，你可能要等到 dot 下一次按计划检查时才听说。这对晨间简报来说没问题，但对事件响应来说不行。

另一个细节是自定义规则引擎。你可以定义规则，要求 dot 在执行某些类别的行动前获得批准。这是一项有用的控制，但取决于用户能否写出好的规则。如果你允许外发邮件无需批准，dot 就可以凭自己的判断发送邮件。你应当从保守的规则开始。

## Meta Muse：另一位智能体持有密钥

[Meta Muse](https://muse.ai) 为每位用户提供一台专用的云 VM。Meta 的安全说明是六款中最详细的。智能体运行在 systemd-nspawn 容器中，另一位位于宿主机一侧、名为 Sentinel 的智能体决定它可以做什么。说明中的关键引述是「Muse 会提议行动，但只有 Sentinel 才能授予执行行动的许可。」（译注：原文为 "Muse proposes actions, but only Sentinel can grant permission to perform action."）

Muse 只持有替代令牌（surrogate token）。Sentinel 在网络边界处换入真实凭证。支付使用一次性 [Stripe](https://stripe.com) Link 卡，每张都需要你的批准。与把真实访问令牌存放在智能体上下文中的智能体相比，这是一项有意义的设计改进。即使 Muse 容器被攻陷，它也不直接持有你的 Google 或 Microsoft 凭证。它必须询问 Sentinel，而 Sentinel 可以执行策略、速率限制与用户同意。

Meta 表示 Muse 在后台运行 cron 任务并给出主动建议，但没有描述日程界面或事件触发方式。你在聊天中提出简报需求即可。它运行在网页、iOS、Android 与 [WhatsApp](https://www.whatsapp.com) 上。仅限美国，免费套餐也需要绑定银行卡。Meta 还表示，在计划中的「Muse Confidential VM」发布之前，员工对用户数据的访问受政策限制，而非技术上无法访问。

没有可见的日程界面对所有人来说都不是决定性缺陷。你仍然可以用自然语言说「每个工作日早上 8 点，检查我的收件箱和日历」，Muse 就会建立一个后台任务。问题在于可发现性与可控性。没有事件触发方式，你无法让 Muse 对 GitHub issue 作出反应，只能让它定期检查。对许多用户来说，这已经够了。

Muse 的定价从免费套餐起步，然后是 20 美元的 Power 与 100 美元的 Maximum。每用户一台 VM 是一项强有力的隐私特性，因为它防止了跨租户推断。但这也意味着 Meta 无法廉价地扩展到数百万用户。免费套餐要求绑定银行卡，很可能是为了减少滥用。

一个有用的心智模型是：智能体不是委托人（principal）。用户才是委托人，Sentinel 则扮演策略执行点（policy enforcement point）的角色。这与云安全中服务账号的工作方式类似。智能体可以提议，但未经授权不能行动。这种分离值得在你自己的智能体项目中效仿。

## Grok Bot：一台共享电脑上的智能体团队

[![博客图片](images/img-01-6c7027.webp)](https://media2.dev.to/dynamic/image/width=800%2Cheight=%2Cfit=scale-down%2Cgravity=auto/https%3A%2F%2Fdev-to-uploads.s3.us-east-2.amazonaws.com%2Fuploads%2Farticles%2Fq07m5sqy1qbbsp878m86.webp)

[xAI](https://x.ai) 于 8 月 11 日以「一支始终在线的智能体团队」之名推出了 Beta 版 Grok Bot，它的触发方式在托管组中最为明确。例行任务（routine）按时间表运行，间隔至少五分钟，或在 [Slack](https://slack.com) 提及、[GitHub](https://github.com)、[Linear](https://linear.app)、[Sentry](https://sentry.io) 或 [PagerDuty](https://www.pagerduty.com) 活动、发往机器人地址的邮件或 webhook 上触发。它是此处唯一能对我们的 GitHub issue 即时作出反应的托管智能体。

问题出在电脑上。xAI 表示：「你所有的 Bot 都使用同一台云电脑，共享它的文件、浏览器会话与应用登录。」（译注：原文为 "All of your Bots use the same cloud computer, sharing its files, browser sessions, and app logins."）它运行在 [Cursor](https://cursor.com) 云中。一个读取了被投毒 issue 的分流机器人，会共享你收件箱机器人的 Gmail 会话。这是一个严重的安全考量。如果一个机器人被攻陷，同一账号下的所有机器人共享同一环境。

[![博客图片](images/img-02-d864ef.webp)](https://media2.dev.to/dynamic/image/width=800%2Cheight=%2Cfit=scale-down%2Cgravity=auto/https%3A%2F%2Fdev-to-uploads.s3.us-east-2.amazonaws.com%2Fuploads%2Farticles%2Funaod90a5x11400p73oa.webp)

xAI 增加了一个独立的 Auto Review 模型来处理高风险行动。连接器令牌保存在 Cursor 的后端，密码按引用填写。这些控制降低了共享电脑的风险，但没有消除它。共享电脑意味着一个机器人写入的任何文件对另一个机器人都可见。如果工作流需要隔离，Grok Bot 不是正确的选择。

Grok Bot 随 The X Subscription 的 Premium、Super 与 Ultra 套餐以及付费 Cursor 套餐提供，目前处于 Beta 版。触发方式的广度令人印象深刻。GitHub、Slack、Linear、Sentry、PagerDuty 与通用 webhook 覆盖了大多数开发者工作流。对已经使用这些工具的团队来说，Grok Bot 可以充当中央自动化中枢。它可以分流 issue、响应事件，并向 Slack 频道发送摘要。

「间隔至少五分钟」的限制值得注意。你不能每分钟运行一次 cron 任务。这很可能是为了防止滥用并控制成本。如果你需要亚分钟级的调度，像 Hermes 或 OpenClaw 这样的自托管智能体更好。

共享电脑模式对密钥也有影响。因为所有机器人共享浏览器会话，登录某个第三方服务的凭证对每个机器人都可用。Auto Review 模型可以拦截高风险行动，但该模型本身也是一个必须审计的额外系统。如果你使用 Grok Bot，应当仔细界定哪些机器人可以访问哪些工具。提供商的文档目前不允许按机器人隔离。

## Instinct：你发短信联系的智能体，它先发短信给你

[Instinct](https://instinct.com) 没有应用。你给它发短信或打电话，它可以用与你相同的方式使用一部手机和一台电脑。该公司 [Spear Street Technology, Inc.](https://instinct.com) 由 Noah Shinn 创立。10 月 25 日的一篇动手评测称，它「会主动联系你、跟踪正在进行的任务，并主动提醒你取消订阅。」此后它增加了电话通话、自己的电子邮件地址与群聊。

Instinct 没有公布触发模型。除了购买之外，没有关于时间表、事件或审批的文档。购买使用一次性 Stripe Link 卡，金额由你批准。在连接 Gmail 之前，你应当阅读它的条款。条款于 2026 年 8 月 26 日修订，其中包括这样的措辞：「你还授权我们访问、复制、收集并索引来自你已连接服务的数据」，以及「你特此指定本服务作为你的代理人，代表你订立协议、承诺或交易。」（译注：原文分别为 "You also authorize us to access, copy, collect, and index data from your Connected Services" 与 "You hereby appoint the Services as your agent to enter into agreements, commitments or transactions on your behalf."）你的数据默认用于训练，可以选择退出。

对开发者来说，Instinct 是最不透明的选项。它也是对消费者最友好的。没有要安装的应用，没有要配置的仪表盘，没有 API。你只需发短信。这使它非常适合非技术用户，但也使它难以审计。如果你关心确切知道智能体能做什么，Instinct 是有风险的。

10 月 100 亿美元的估值显示了投资者对主动型智能体有多大的兴趣。即使没有公开定价页面或详细的安全模型，Instinct 也吸引了关注。该服务处于早期试用阶段。早期用户反映，该智能体擅长跟进它在短信中看到的任务。它可以设置提醒、监控正在进行的对话，并发送主动建议。

从架构角度看，Instinct 很可能运行在自己的手机与电脑基础设施上。智能体有一个电话号码，可以发送短信。当你发送消息时，智能体解析它并可能开始一项任务。之后，它可以主动给你发短信。这与云工作空间是不同的模式，因为它以手机为主要界面构建。

一个担忧是服务条款。「指定本服务作为你的代理人」这一表述范围很广。这意味着 Instinct 可能有权代表你订立协议。Stripe Link 卡的使用把财务风险限制在你批准的金额内，但其他行动的约束较少。在安全模型成熟之前，你不应当连接关键的业务账号。

## OpenClaw：你自己网关上的一次心跳

[OpenClaw](https://openclaw.ai) v2026.10.9 于 10 月 29 日发布，在你的机器上运行一个 [Node.js](https://nodejs.org) 网关（Gateway）。自动化在网关内运行，所以网关停机时什么都不会触发。自唤醒就是心跳。它是一项系统所有的任务，默认每 30 分钟运行一次智能体回合，并向你自己的私信（DM）发送消息。检查清单现在保存在一个 monitor scratch 中，而不是 HEARTBEAT.md。你可以用这样的命令设置它：

```
openclaw cron scratch <jobId> --set 'your checklist here'
```

`openclaw doctor --fix` 命令可以从较旧的 HEARTBEAT.md 格式迁移。这很好地说明了开源智能体领域变化之快。

晨间简报是一项单独的隔离任务。`openclaw cron` 是 `openclaw automations` 的别名。完整命令如下：

```
openclaw cron create '0 8 * * 1-5' 'Check my inbox and calendar. Tell me only what needs a decision today. If nothing does, reply NO_REPLY.' --name 'Morning brief' --tz 'Asia/Kolkata' --session isolated --announce --channel telegram --to '123456789'
```

之后，`openclaw cron list --all` 会显示这两个任务。输出大致如下（经过删节，测试智能体名为 dev）：

```
Name             Schedule                           Target    Delivery
Heartbeat (dev)  every 30m                          main      not requested
Morning brief    cron 0 8 * * 1-5 @ Asia/Kolka...   isolated  announce -> telegram:123456789 (explicit)
```

如果你不常用 cron，cron 表达式解析器会解释 `0 8 * * 1-5`。这个时间表的意思是周一至周五早上 8:00。时区很重要，因为 shell 的时区不一定是你想要的那个。OpenClaw 允许你直接在任务上设置 `--tz`。

一个需要立即更改的默认值：该任务允许使用所有工具，因为 `toolsAllow` 被设为 `["*"]`。你应当传入 `--tools` 并附上允许列表。这可以降低智能体提示词被操纵时的攻击面。OpenClawCVEs 跟踪器在 10 月 31 日统计到 543 个 CVE 与 211 条安全公告。这个数字听起来惊人，但它反映了一个非常活跃的项目。不过，自托管意味着打补丁的责任在你。

OpenClaw 拥有庞大的插件、自动化与社区扩展生态。它可以连接许多消息平台、CRM、文件系统与开发者工具。默认心跳是让主动型智能体在本地跑起来的最快方式。你需要一个模型 API 密钥，并为 token 付费。

## Hermes Agent：cron 任务与带签名的 webhook

[![博客图片](images/img-03-7a07ce.webp)](https://media2.dev.to/dynamic/image/width=800%2Cheight=%2Cfit=scale-down%2Cgravity=auto/https%3A%2F%2Fdev-to-uploads.s3.us-east-2.amazonaws.com%2Fuploads%2Farticles%2Fqd20lihkrnsm7g3ijmf5.webp)

[Hermes Agent](https://hermes-agent.nousresearch.com) v0.22.5 于 10 月 23 日发布，它的调度器在网关内运行，每 60 秒滴答一次。时间表可以用 plain English（通俗英语）书写。失败的运行总会投递，而带有 `--monitor-url` 或 `--monitor-script` 的监控模式（monitor mode）会在廉价检查的输出没有变化时完全跳过 LLM。这对健康检查是一项有用的优化。

以下是 Hermes 版的同一份晨间简报：

```
hermes config set timezone Asia/Kolkata
hermes cron create 'weekdays at 8am' 'Check my inbox and calendar. Tell me only what needs a decision today. If nothing does, reply [SILENT].' --name 'morning-brief' --deliver telegram
```

输出显示任务 ID 与下一次运行时间：

```
Created job: 115c4cda804e
  Next run: 2026-11-02T08:00:00+05:30
```

在 `hermes gateway run` 启动之前，什么都不会运行。先设置时区。在我们的测试中，事后更改时区并不会移动已存储的下一次运行时间。模型方面，你可以在免费的 [OpenRouter](https://openrouter.ai) 模型上运行 Hermes。这让你无需支付 API 密钥即可尝试。

Hermes 拥有对开发者而言最清晰的调度器与 webhook 模型。网关是一个 [Python](https://www.python.org) 进程，易于扩展。监控模式尤其有效。如果你有一个检查服务是否健康的脚本，可以按时间表运行它，只在脚本报告变化时才调用 LLM。这既降低了 token 成本，也让系统更可预测。

## 通过 Pinggy 隧道从 GitHub 触发 Hermes

Grok Bot 给你一个 webhook URL，但 Hermes 只能在没有公网地址的机器上的 8644 端口接收 webhook。要接收 GitHub 事件，你需要暴露这个端口。这是自托管智能体的常见问题，隧道可以解决它。

文档建议在 `~/.hermes/.env` 中设置 `WEBHOOK_ENABLED=true`，但在 v0.22.5 中，`hermes webhook subscribe` 会以「Webhook platform is not enabled」（webhook 平台未启用）这一错误拒绝，直到该标志被放到 `config.yaml` 中。这正是那种会耗掉一个下午的配置细节。修复方法是：

```
hermes config set platforms.webhook.enabled true
hermes webhook subscribe github-issues --events 'issues' --prompt 'New issue #{issue.number} in {repository.full_name}: {issue.title}. Triage it and tell me if it needs me today.' --deliver telegram
hermes gateway run
```

订阅会打印一个生成的 HMAC 密钥与 `http://localhost:8644/webhooks/github-issues`。在第二个终端中运行：

```
ssh -p 443 -R0:localhost:8644 free.pinggy.io
```

[Pinggy](https://pinggy.io) 会打印一个以 `.run.pinggy-free.link` 结尾的 HTTPS URL。在仓库的 Settings 中进入 Webhooks，然后添加 webhook。输入该 URL 加上 `/webhooks/github-issues`，选择 `application/json`，粘贴密钥，并只选择 Issues 事件。

我们用一个带签名的 GitHub 风格 issues 事件测试了这条路径。我们的测试网关没有 Telegram 机器人，所以 `--deliver telegram` 路由以 HTTP 503 与错误 `{"error": "Admission unavailable; retry this delivery"}` 作答。教训是先连接投递渠道。

把路由切换为 `--deliver log` 后，一个有效的 `X-Hub-Signature-256` 得到了 HTTP 202 与 `{"status": "accepted", ...}`，网关记录了渲染后的提示词。错误的签名得到了 HTTP 401 与 `{"error": "Invalid signature"}`。这表明 HMAC 验证是有效的。

免费隧道 60 分钟后过期并换一个新 URL，所以已保存的 hook 需要一个带有持久子域名的 Pro token。命令如下：

```
ssh -p 443 -R0:localhost:8644 <token>@pro.pinggy.io
```

更多细节见 Pinggy 关于在 localhost 上接收 webhook 的指南。第一至第五步于 2026 年 10 月 31 日用 Hermes Agent v0.22.5 测试过。

这个例子很重要，因为它表明自托管智能体可以参与事件驱动的工作流。你不限于 cron。有了隧道，你可以暴露任何本地端口并接收带签名的 payload。相同的模式适用于 Stripe、Slack 或任何发送 webhook 的服务。

## 自托管智能体的安全考量

自托管给你控制权，但也给你责任。你的网关是一个目标。OpenClaw 的默认心跳每 30 分钟运行一次。这意味着智能体一直在读取你的数据，而能够向数据源注入内容的攻击者可能影响智能体。以下是一些应当遵循的做法。

第一，使用工具允许列表。不要默认让智能体使用所有工具。在 OpenClaw 中，传入带有一组特定工具的 `--tools`。在 Hermes 中，配置网关以限制可用工具。这限制了提示词注入能造成的损害。

第二，分离任务会话。对读取不受信任输入的任务使用隔离会话。如果一封邮件导致智能体采取行动，该行动不应影响你系统的其余部分。OpenClaw 有 `--session isolated` 标志。Hermes 有针对类似隔离的任务级配置。

第三，使用带签名的 webhook 并验证签名。GitHub 会发送一个 HMAC 签名，Hermes 会验证它。如果你自己构建触发器，在处理之前务必验证 payload 签名。同时为隧道端点使用 HTTPS，Pinggy 默认提供 HTTPS。

第四，经常打补丁。OpenClaw 有大量 CVE。这不是回避它的理由，但它是频繁更新网关的理由。你可以用 cron 任务或 CI 流水线自动执行更新过程。

第五，审计智能体的消息。从一个任务开始，阅读每一条消息。数一数智能体有多少次在没有被要求的情况下行动。如果它采取了你没预料到的行动，收紧权限。如果它发送了太多不相关的消息，用静默路径细化提示词。

## 如何选择主动型智能体

如果你的工作在 ChatGPT 与 Codex 中，选择 dot。它协调得很好，还有只读研究。对廉价的美国日常事务，Muse 的免费套餐与 Sentinel 设计在纸面上是托管方案中最安全的选择。Grok Bot 适合想要事件驱动例行任务、并接受一台共享电脑的团队。Instinct 适合只想发短信的人，前提是它的条款可以接受。OpenClaw 拥有最大的生态，但需要频繁打补丁。Hermes 拥有对开发者而言最清晰的调度器与 webhook 模型。

同样值得关注的还有 Anthropic 的 Claude Duet——美国候补名单预览版，会发送晨间简报并每几小时检查一次你的应用，以及 [Google](https://www.google.com) 的 Gemini Spark。这两者太新，无法直接比较，但它们证实主动型智能体正在成为一项标准功能。

想想你的投递渠道。先发短信给你的智能体很有用，但短信是异步的。Slack 或 Telegram 消息更便于搜索。电子邮件适合长篇简报。选择你实际会查看的渠道。如果你不看 Telegram，一个只发布到 Telegram 的智能体会被忽略。

想想智能体能读取的数据。托管型智能体在它们的服务器上读取你的数据。自托管智能体在你的机器上读取你的数据。哪种更让你安心取决于你的威胁模型。如果你处理敏感的客户数据，自托管让你对合规有更多控制。如果你想要零维护，托管型智能体更简单。

想想成本。托管型智能体按月收取订阅费。自托管智能体产生模型 API 成本。在高用量下，API 成本可能超过每月 100 美元的订阅。在低用量下，自托管要便宜得多。你应当估算每天的智能体回合数。每 30 分钟一次心跳就是每天 48 个回合，每个回合可能包含多次 LLM 调用。一次简单的邮件检查可能花费几美分，一项复杂的研究任务可能花费更多。

想想触发方式的灵活性。如果你需要对 webhook 作出反应，Hermes 与 Grok Bot 是最佳选择。如果你需要以秒或分钟为粒度的精细调度，Hermes 与 OpenClaw 更好。如果你想要一个能决定何时检查的协调者，Dots 是独一无二的。如果你完全不想配置，Instinct 是最简单的。

## 常见问题

没有让智能体访问我的邮件，也能使用这些智能体吗？在不同程度上可以。OpenClaw 与 Hermes 只访问你配置的内容。Dots 需要连接应用来进行研究。Muse 使用 Sentinel 来管控凭证。Grok Bot 共享浏览器会话，所以要小心。Instinct 可以访问已连接的服务，而且它的条款范围很广。

哪款智能体最适合 GitHub 自动化？Grok Bot 有原生的 GitHub 触发方式，是最简单的托管选项。配合 Pinggy 隧道的 Hermes 是最好的自托管选项，因为你可以在自己的机器上运行它并验证签名。OpenClaw 也有 GitHub 集成，但它的默认心跳不是事件驱动的。

运行自托管智能体需要一台单独的电脑吗？不一定。一台笔记本或一台小型云 VM 对单个用户来说就够了。网关很轻量。繁重的工作由 LLM API 完成。你确实需要在希望智能体运行时让机器保持在线。

把这些智能体连接到我的银行安全吗？可能还不安全。这些智能体中唯一的支付相关安全特性是 Muse 与 Instinct 使用的一次性 Stripe Link 卡，它降低了财务风险。然而，如果智能体的提示词能被注入恶意指令，没有任何智能体是安全的。在安全模型成熟之前，不要把敏感的金融账号接入任何智能体。

我可以同时运行 OpenClaw 与 Hermes 吗？可以，但如果没有仔细配置，它们不能共享同一个投递渠道。两者都可以发送到 Telegram，各自有自己的网关。同时运行两者可以让你在相同的工作流上比较它们。你应当使用不同的任务名与不同的会话。

如何让智能体在无需关注任何事时保持静默？使用明确的静默路径。对 OpenClaw，提示它回复 NO_REPLY。对 Hermes，在最终回复中包含 [SILENT]。有些托管智能体也有仅在需要行动时才发消息的选项，但你应当在实践中验证这种行为。

## 结论

无论你选择哪一款，先从一个带有静默路径的定时任务开始。静默路径可以是 NO_REPLY、[SILENT]，或「只有需要决策时才给我发消息。」然后添加一个事件触发方式，并对任何发送、支付或删除的操作开启审批。一周后，数一数它的消息中有多少条是你乐意收到的。这个数字才是衡量主动型智能体的真正标准。

主动型 AI 智能体是一个新类别。安全模型上的差异比功能上的差异更重要。一台共享电脑是有风险的。一位策略执行智能体是有前景的。一份范围宽泛的服务条款是一个警告。一个持久的本地网关是强大的。选择适合你的数据、风险承受能力与工作流的模式。

如果你是开发者，自托管选项最容易审计。Hermes 提供带签名的 webhook 与透明的调度器。OpenClaw 提供庞大的生态与心跳。两者都是免费开源的。它们需要更多工作，但给你所有权。在这个变化如此之快的领域，所有权是一项真正的优势。

## 参考

- [主动型 AI 智能体对比：Dots 对 Muse 对 Grok Bot 对 Instinct 对 Hermes 对 OpenClaw（2026）](https://pinggy.io/blog/proactive_ai_agents_compared/)
