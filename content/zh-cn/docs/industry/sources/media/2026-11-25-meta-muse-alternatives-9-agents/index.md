---
title: "Meta Muse 的 9 款替代品对照（2026）"
linkTitle: "Muse 替代品对照"
date: 2026-11-25
originalTitle: "Meta Muse Alternatives (2026): 9 Personal AI Agents Compared"
sourceUrl: "https://aiengineerinsights.com/blog/meta-muse-alternatives/"
author: "未署名"
publisher: "AI Engineer Insights"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-11-28
tags: [开放与价格, 实测评测, 安全]
products: [muse, dots, gemini-spark, grok-bot, manus-cue]
---

{{< source-info >}}

**收录说明**：直接下载全文；删去订阅区块，相对链接改为绝对地址；文末声明为案头资料对照、非实测；无署名的小型内容站，引证严密、多处注明「未确认」，按此口径落页；无图片。

**内容摘要**：该页以 Meta Muse 为基准对照 9 款替代品，内容为 2026 年 11 月 25 日核对的已发布资料对照，无排名与评分，声明非实测。Muse 已在美国、日本（10 月 23 日）、新加坡（10 月 27 日）、澳大利亚（11 月 17 日）、英国（11 月 23 日）上线；免费版有每周用量上限（额度未公布），Power 每月 20 美元、每周 5 亿 Muse token，Maximum 每月 100 美元、每周 30 亿 token。Gemini Spark 已改名 Task，11 月 17 日起在美国、印度、加拿大、澳大利亚、日本、韩国六国免费；dots 企业版自 2027 年 1 月 14 日起按层级每 dot 每月 50、200 或 500 美元计费；Grok Bot 已面向 Teams 与 Enterprise 全面开放。Manus 2.0 的所有权变迁为 2025 年 12 月 Meta 宣布收购、2026 年 4 月 27 日中国国家发展和改革委员会禁止该项境外投资并要求撤回交易、2026 年 8 月 11 日 Manus 宣布恢复独立运营；Manus 提供公开 REST API v2，创建任务与发送消息限速每分钟 10 次、读取接口每分钟 100 次，免费版每天刷新 300 credits、Pro 起价每月 20 美元。

**保留理由**：提供了已收资料中没有的 Manus 所有权变迁完整时间线（2025 年 12 月宣布收购、2026 年 4 月 27 日被禁、2026 年 8 月 11 日恢复独立）与 Manus 2.0 公开 REST API 的限速数字，以及三起 Muse 安全事件的出处与日期（9 月 20 日亚马逊切断购物接入、Claroc 发现 6,800 多个公开分享的 Muse 页面、11 月 18 日路透社复现读取 Signal 消息文本）。

---

## 1. 为什么要另找 Meta Muse 之外的选择？

个人 AI 智能体是一种助理，它在你的应用和账号里执行任务，在你关闭应用后仍继续工作，需要批准时再回来找你。Meta 于 2026 年 9 月 8 日[宣布 Muse](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/) 就是这样一款产品。我们的[《Meta Muse 如何运作》](https://aiengineerinsights.com/blog/how-meta-muse-works/)一文介绍了它的设计。以下五条有出处的原因，说明为何要拿它与其他产品比较：

- **国家/地区可用性。** Meta 的新闻稿宣布 Muse 在美国（9 月 8 日）、日本（10 月 23 日）、新加坡（10 月 27 日）、澳大利亚（11 月 17 日）和英国（11 月 23 日）上线。iPhone in Canada 报道了约 9 月 18 日在加拿大的上线。我们没有找到其他国家的发布公告。
- **每周 token 限额。** Muse 免费但有使用上限，Meta 不公布免费额度的规模。[Meta 的订阅页面](https://www.meta.com/help/subscriptions/1021145227643680/)列出 Power 每月 20 美元、每周 5 亿 Muse token，Maximum 每月 100 美元、每周 30 亿 token。页面还说明订阅处于有限测试阶段，并非所有地区都可购买。
- **它运行在 Meta 的云和 Meta 的模型上。** 每位用户获得一台专用云虚拟机，模型是 Muse Spark。[Meta 的安全文章](https://research.meta.ai/blog/how-we-built-safety-into-muse)称，员工对用户虚拟机数据的访问受政策限制，但并未在技术上阻止。能够阻止此类访问的机密虚拟机（Confidential VM）尚在计划中。
- **已报道的事件。** GeekWire 于 2026 年 9 月 20 日（美国太平洋时间）报道，亚马逊已切断 Muse 对 Amazon.com 购物的接入。eWeek 报道，安全公司 Claroc 通过被动 DNS 记录发现 6,800 多个公开分享的 Muse 页面，此后 Meta 暂停了对话分享。11 月 18 日，路透社报道其复现了 Muse 通过设备权限在 Android 手机和 Mac 上读取 Signal 消息文本。Meta 自己的安全文章称，Muse「仍然会、也必将会出错」。
- **该智能体没有公开 API。** 在我们阅读的 Meta 页面上，没有出现 Muse 智能体的 API 或 SDK。你可以用连接器扩展 Muse，包括由 Muse 为你构建的自定义连接器。

本页比较的是截至 2026 年 11 月 25 日核对过的已公开信息，不含排名与评分。

## 2. Meta Muse 替代品对照

| 产品 | 厂商 | 价格 | 运行位置 | 扩展方式 | 开源 |
| --- | --- | --- | --- | --- | --- |
| Meta Muse（基准） | Meta | 免费但有每周上限；Power 每月 20 美元；Maximum 每月 100 美元 | Meta 的云，每用户一台虚拟机 | 连接器、自定义连接器、技能；未发现智能体公开 API | 否 |
| OpenAI dots | OpenAI | 首个 dot 含在 ChatGPT Pro 或 Business Premium 中（Pro 价格未确认）；企业版自 2027 年 1 月 14 日起每个 dot 每月 50 至 500 美元 | 每个 dot 一台 OpenAI 云电脑；可选本地访问 | ChatGPT 插件、本地技能；未记录 dot 专属 API | 否 |
| Gemini 任务模式（原 Gemini Spark） | Google | 六国免费；其他地区需 Google AI Pro 或 Ultra（美元价格未确认） | Google Cloud 上隔离的沙盒虚拟机，每账号一台 | 技能、已连接应用；自定义 MCP 于 2026 年 6 月宣布，当前状态未确认 | 否 |
| Claude Cowork（现已并入 Claude） | Anthropic | 仅付费套餐：Pro 每月 20 美元、Max 100 美元、Ultra 200 美元、Team 每席位 20 美元 | Anthropic 的云；本地文件需桌面应用 | 打包技能、连接器与子智能体的插件 | 否 |
| Grok Bot | xAI（页面页脚：SpaceX Super Intelligence LLC） | Premium 每月 30 美元、Super 100 美元、Ultra 200 美元 | 每用户一台托管电脑，由 Cursor 运营，位于美国 | 自定义 MCP 服务器、技能、例程、Bot 模板 | 否 |
| Manus 2.0 | Manus | 免费每天 300 credits；Pro 起价每月 20 美元；Team 每席位 20 美元起 | Manus 云；云电脑（Cloud Computer）为附加项（价格未公布） | 公开 REST API、webhook、技能、连接器 | 否 |
| Perplexity Computer | Perplexity | Pro 与 Max 可用；套餐价格未确认；Max 含每月 10,000 credits | 云沙盒；Apple 芯片 Mac 与 NVIDIA 硬件支持本地模式 | 400 多个预置连接器、自定义远程 MCP 连接器 | 否 |
| Genspark Claw | Genspark | 云电脑订阅加 credits；价格未确认 | 专用云电脑，或 macOS/Windows 桌面应用 | 30 多个内置技能、自定义技能 | 否 |
| OpenClaw | OpenClaw Foundation | 免费；无付费层级或托管服务 | 你自己的电脑 | 插件 SDK、工具、技能、ClawHub 注册表 | 是，MIT |
| Hermes Agent | Nous Research | 自托管免费；Nous Portal 套餐中的 Hermes Cloud 起价每月 20 美元 | 你的机器、Docker、SSH 主机或无服务器沙盒 | MCP 服务器、技能、插件、子智能体、cron | 是，MIT |

价格为 2026 年 11 月 25 日的美元价格，取自各厂商自己的页面。「未确认」指我们在厂商页面上没有找到数字。

## 3. 大型实验室的哪些托管智能体可与 Muse 竞争？

这四家都由厂商托管智能体工作所用的计算机。

### OpenAI dots

dot 是 ChatGPT 内部一个常驻运行的智能体，它用自带的云电脑和已连接应用，跨多个对话推进目标。OpenAI 于 2026 年 9 月 29 日[发布 dots](https://openai.com/index/introducing-dots/)，名称使用小写写法。

- **价格：** 首个 dot 含在 ChatGPT Pro 或 Business Premium 中，有使用额度。在我们读到的 OpenAI 页面上，Pro 的价格未确认。在企业版中，dot 按层级为每月 50、200 或 500 美元，自 2027 年 1 月 14 日起计费。
- **可用性：** 据 [OpenAI 的帮助页面](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot)，消费者套餐不含欧洲经济区、瑞士和英国。欧盟的 Business 与 Enterprise 套餐于 2026 年 10 月 28 日获得 dots。
- **运行位置：** 每个 dot 有自己的云电脑和云浏览器。对本地电脑的访问是可选项，默认关闭。
- **扩展方式：** 可触达 4,000 多个应用的 ChatGPT 插件，以及开启本地访问后的本地技能。未记录 dot 专属 API。

**与 ChatGPT Work 的关系：** 这是两个产品。ChatGPT Work 于 2026 年 7 月 9 日[上线](https://openai.com/index/chatgpt-for-your-most-ambitious-work/)，是面向长任务的智能体模式，产出文档、表格、幻灯片和 Web 应用。dot 是常驻智能体，它可以把工作交给 Work 或 Codex 线程。这些工作计入你的 ChatGPT 额度；与 dot 聊天则不计入。

**适合选它的情况：** 你已经为 ChatGPT Pro 或 Business 付费，想要一个能把工作下派给 Work 与 Codex 的智能体。

### Gemini 任务模式（原 Gemini Spark）

任务模式是 Google 在 Gemini 应用内的云端个人智能体。Google 于 2026 年 5 月 19 日以 Gemini Spark 之名发布它。[Google 的帮助页面](https://support.google.com/gemini/answer/17094507?hl=en)现在称，Spark 是一个订阅者测试版，已更名为任务（Task），通过提示框旁的聊天/任务（Chat/Task）开关进入。9to5Google 将界面改版的时间定在 2026 年 10 月，而 Google 11 月 17 日关于任务的帖子没有使用 Spark 一词。

- **价格：** 自 [2026 年 11 月 17 日](https://blog.google/innovation-and-ai/products/gemini-app/tasks-in-gemini-free-new-features/)起在美国、印度、加拿大、澳大利亚、日本和韩国免费。其他地区需要 Google AI Pro 或 Ultra 订阅。我们没有在 Google 页面上确认美元价格。
- **可用性：** 在欧洲经济区、尼日利亚、瑞士和英国不提供。
- **运行位置：** Google Cloud 上硬件隔离的沙盒虚拟机，每账号一台。
- **扩展方式：** 技能，即可作为 skill.md 文件上传的可复用指令集，外加已连接应用。Google 宣布自定义 MCP 连接器于 2026 年 6 月 30 日起逐步推出。我们无法确认其当前状态。

**适合选它的情况：** 你的工作都在 Gmail、日历和云端硬盘里，且你住在任务功能免费的六个国家之一。

### Claude Cowork

Cowork 是 Anthropic 的模式，用于研究、分析和文档等多步骤非编程工作，在你选定的文件和工具中执行。它于 2026 年 1 月 12 日作为研究预览版推出，4 月 9 日在 macOS 和 Windows 上正式可用。自 2026 年 9 月 16 日起，Anthropic 一直在[把 Cowork 并入 Claude](https://claude.com/resources/articles/cowork-is-now-claude)，使任何对话都能承担 Cowork 任务。产品页面现在称 Cowork 就是 Claude。

- **价格：** 仅付费套餐。Pro 每月 20 美元、Max 100 美元、Ultra 200 美元、Team 每席位 20 美元，企业版通过销售购买。
- **运行位置：** Anthropic 服务器上的隔离云环境，合上笔记本也能继续运行。自 2026 年 10 月 6 日起，Pro、Max 和 Ultra 上的新任务在云中运行。本地文件、浏览器使用和电脑操作需要打开桌面应用。
- **扩展方式：** 打包技能、连接器与子智能体的插件。管理员可以运行私有插件市场。

**适合选它的情况：** 你主要需要在自有文件上做研究与文档。若要在产品内部署智能体，见 [Claude 托管智能体](https://aiengineerinsights.com/blog/claude-managed-agents/)。

### Grok Bot

Grok Bot 是一组常驻运行的智能体，称为 Bot，它们在云电脑上工作，并登录你已在使用的工具。它于 2026 年 8 月 11 日以测试版在 [x.ai 上发布](https://x.ai/news/introducing-grok-bot)。产品页面页脚标注 SpaceX Super Intelligence LLC，页面现在称 Grok Bot 已面向 Teams 与 Enterprise 客户全面开放。

- **价格：** Premium 每月 30 美元、Super 100 美元、Ultra 200 美元，各含每周 Bot 使用额度，超出部分按 token 成本计费。
- **运行位置：** 每用户一台常驻托管电脑，由该用户的所有 Bot 共用，由 Cursor 运营，位于美国。
- **模型：** 没有模型选择器。[安全文档](https://docs.x.ai/grok-bot/security)称每个请求会路由到第一方或第三方模型，所用的模型不予显示。
- **扩展方式：** 你可以让 Bot 连接自定义 MCP 服务器，把可用的任务保存为技能，将其安排为例程，并把 Bot 模板发布到市场。

**适合选它的情况：** 你想在托管智能体中使用自定义 MCP 服务器，且不需要选择模型。

## 4. Manus 2.0 是什么，Manus 现在归谁所有？

Manus 是一款托管智能体，你在网页、桌面端和移动端给它布置任务。由于它与 Meta 的纠葛以及 2.0 对产品的改变，本节篇幅更长。

### 所有权：宣布收购、被阻止、重归独立

- **2025 年 12 月：** Meta 宣布收购 Manus，据 [TechCrunch 报道](https://techcrunch.com/2026/04/27/china-vetoes-metas-2b-manus-deal-after-months-long-probe/)。
- **2026 年 4 月 27 日：** TechCrunch 报道，中国国家发展和改革委员会禁止对 Manus 的境外投资，并命令各方撤回交易。
- **2026 年 8 月 11 日：** 路透社报道，Manus 表示将恢复作为独立公司运营，并作为与 Meta 分离的一部分，删除特定用户在 2025 年 12 月 29 日及之后生成的数据。

关于交易金额的报道不一，因此我们不列数字。分离后 Manus 的股东未获确认。

### Manus 2.0 增加了什么

Manus 于 2026 年 9 月 28 日[发布 2.0](https://manus.im/blog/introducing-manus-2-0)，面向网页、桌面端和移动端。该帖没有说明所用的底层模型。

- **Cascade：** Manus 自研智能体执行框架（agent harness）的新版本。它以轻量方式启动项目，只在需要时加载专门能力。Manus 声称在其未说明的一种测试配置下，比上一代系统少用 23.2% 的 token、少花 28.2% 的时间、运行成本低 32%。
- **云电脑（Cloud Computer）：** 为必须持续运行的工作（如常驻自动化）购买的专用环境。
- **事件触发器：** 自动化（Automations）在定时任务之上增加了来自已连接服务的触发器，例如新邮件、日历事件、Slack 消息或 Notion 更新。
- **Manus Studio：** 升级版桌面应用，新增视频编辑器与游戏开发环境。
- **Cue：** 面向个人智能体的独立应用。每个智能体有自己的邮箱地址、电话号码、钱包和电脑，可以在你设定的预算内付款，并能接听电话。发布时 Cue 处于早期体验阶段，凭邀请码免费使用。

### Manus 的价格与 API

[Manus 的帮助中心](https://help.manus.im/en/articles/11711111-what-is-the-current-membership-pricing-for-manus)列出截至 2026 年 11 月 25 日的三个套餐系列。免费版 0 美元，每天刷新 300 credits，1 个并发任务和 2 个定时自动化。Pro 起价每月 20 美元、含 4,000 credits，或每月 40 美元含 8,000，允许 20 个并发任务。Team 每席位 20 美元起，共享 credit 池。云电脑的价格以及 Cue 结束早期体验后的价格均未公布。

Manus 有[公开 REST API（v2）](https://open.manus.ai/docs/v2/introduction.md)，用于创建和管理任务、项目、文件、webhook、技能、连接器与自定义智能体。API 用量从账户的 credits 中扣除。所有套餐的限速相同：创建任务与发送消息每分钟 10 次请求，读取接口每分钟 100 次。每个 API 密钥都拥有账户的完整访问权限。

**适合选它的情况：** 你需要从自己的代码里启动智能体任务，或者想要一个每天刷新 credits 的免费套餐。

### Muse 与 Manus 对比

Muse 是 Meta 的智能体。它运行在 Meta 的云上，使用 Meta 的 Muse Spark 模型，免费但有每周 token 上限，我们没有发现该智能体的公开 API。Manus 又成了一家独立公司。它按 credits 计费，有免费套餐和每月 20 美元起的 Pro 套餐，并有公开 REST API。若你想要 Meta 的消费级连接器和内置结账，且身处 Muse 已上线的国家，选 Muse。若你需要 API 访问或事件触发的自动化，选 Manus。

## 5. 还有哪些独立的托管智能体？

### Perplexity Computer

[Computer](https://www.perplexity.ai/help-center/en/articles/13837784-what-is-computer) 是 Perplexity 的自主工作者，可从一条提示串起研究、工具使用、文档创建、连接器、记忆与定时安排。The Decoder 报道它于 2026 年 2 月 25 日在每月 200 美元的档位发布，Perplexity 的更新日志称其于 2026 年 3 月 12 日向所有 Pro 订阅者开放。Max 含每月 10,000 credits，Pro 没有每月 credit 配额，credits 用尽时任务暂停。我们没有在 Perplexity 页面上确认套餐价格。它默认在隔离的云沙盒中运行，Apple 芯片 Mac 与受支持的 NVIDIA 硬件上有本地模式。你可以用 400 多个预置连接器或自定义远程 MCP 连接器扩展它，它可编排 20 多个模型。**适合选它的情况：** 你的任务从研究开始，且你想要自定义 MCP 连接器。

### Genspark Claw

[Genspark Claw](https://www.genspark.ai/helpcenter/genspark-claw) 是 Genspark 的常驻个人助理，连接你的应用、保留记忆，并在邮件、日历和消息中行动。其发布日期与价格未确认。它要么运行在专用的常驻云电脑上（以 Lite、Standard、Powerful 三档订阅出售），要么运行在仅在机器开机时工作的 macOS 或 Windows 桌面应用中。你可以通过 WhatsApp、Telegram、LINE、Slack、Microsoft Teams、Discord、Signal、Google Chat 或飞书/Lark 找到它，每个 Claw 有自己的邮箱地址。你可以用 30 多个内置技能和自定义技能扩展它，并可切换模型。**适合选它的情况：** 你想要一个能从你已在用的聊天应用里发消息的托管智能体。

## 6. Meta Muse 有开源替代品吗？

有，两个：OpenClaw 和 Hermes Agent，均采用 MIT 许可。Muse 本身就借鉴了这一类产品。TechCrunch 报道，Meta 的 Nat Friedman 称 Muse 是从零构建的，但「作为产品绝对深受 OpenClaw 启发」。我们的 [Meta Muse 与 OpenClaw、Hermes Agent 对比](https://aiengineerinsights.com/blog/meta-muse-vs-openclaw-vs-hermes-agent/)一文详细比较了这三者。

### OpenClaw

[OpenClaw](https://github.com/openclaw/openclaw) 是一款开源助理，运行在你自己的电脑上，通过你已在用的聊天应用与你交流。OpenClaw Foundation 负责维护，README 称没有付费层级或托管服务。仓库创建于 2025 年 11 月 24 日，最新稳定版为 v2026.11.9，发布于 2026 年 11 月 25 日。

- **价格：** 免费。模型自备，托管或本地均可。
- **运行位置：** 你机器上的本地网关（Gateway）控制会话、工具和渠道。记忆、状态和凭据留在你的硬件上。
- **扩展方式：** 通过插件 SDK 提供工具、技能和插件，在 ClawHub 注册表共享。文档列出 33 个聊天渠道。
- **注意事项：** 沙盒与命令执行批准默认关闭，因此在你配置沙盒之前，工具直接在宿主机上运行。见我们的[智能体沙盒指南](https://aiengineerinsights.com/blog/ai-agent-sandboxing/)。

**适合选它的情况：** 你想把所有东西放在自己的机器上，并愿意自己做加固。如果 OpenClaw 不合适，见 [OpenClaw 替代品](https://aiengineerinsights.com/blog/openclaw-alternatives/)。

### Hermes Agent

[Hermes Agent](https://github.com/NousResearch/hermes-agent) 是 Nous Research 的开源智能体，内置学习循环，会编写并改进自己的技能，并跨会话保留记忆。仓库创建于 2025 年 7 月 22 日，最新稳定版为 v0.23.4，日期为 2026 年 11 月 23 日。

- **价格：** 自托管免费。常驻托管的 Hermes Cloud 含在付费 Nous Portal 套餐中：Plus 每月 20 美元、Super 100 美元、Ultra 200 美元。
- **运行位置：** 你的机器、Docker、SSH 主机或无服务器沙盒。可与任何模型提供商配合。
- **扩展方式：** MCP 服务器、技能、插件、子智能体和内置 cron 调度器。
- **批准机制：** 危险命令批准默认为智能模式：由辅助模型批准低风险命令、拒绝危险命令，遇到不清楚的则询问你。

**适合选它的情况：** 你想要一款支持 MCP、默认开启批准检查、且日后可选托管方案的开源智能体。相关阅读：[Hermes Agent 与 OpenClaw 对比](https://aiengineerinsights.com/blog/hermes-agent-vs-openclaw/) 和 [Hermes Agent 替代品](https://aiengineerinsights.com/blog/hermes-agent-alternatives/)。

## 7. 该选哪款 Meta Muse 替代品？

| 如果你的情况是…… | 可以看看 |
| --- | --- |
| 不在 Meta 已宣布 Muse 的六个国家 | 先查各厂商的国家列表；OpenClaw 和 Hermes Agent 是你自己托管的软件 |
| 已为 ChatGPT Pro 或 Business 付费 | OpenAI dots |
| 使用 Gmail、日历和云端硬盘，且住在任务功能免费的国家 | Gemini 任务模式 |
| 主要需要在自有文件上做研究、分析和文档 | Claude Cowork |
| 想要接受自定义 MCP 服务器的托管智能体 | Grok Bot 或 Perplexity Computer |
| 需要从自己的代码启动智能体任务 | Manus 2.0（公开 REST API） |
| 想要有自己邮箱地址、电话号码和钱包的智能体 | Manus Cue（早期体验） |
| 想从 WhatsApp、Telegram、LINE 或 Signal 触达智能体，又不想自托管 | Genspark Claw |
| 想把记忆、状态和凭据放在自己控制的硬件上 | OpenClaw 或 Hermes Agent |
| 想自己选择模型 | OpenClaw、Hermes Agent 或 Genspark Claw |

注册之前，先读厂商自己的国家与套餐页面，并决定智能体可以写入哪些账号。Google 和 Meta 都在各自的文档里警告过提示注入。如果「智能体」这个词对你来说还很陌生，可以先看[什么是 AI 智能体](https://aiengineerinsights.com/blog/what-are-ai-agents/)。

## 借助 AI 深入了解 Meta Muse 替代品

以本文为上下文提出你的下一个问题。在新标签页中打开；你可以在发送前修改问题。

- 哪款 Meta Muse 替代品适合我的工作方式？
- Muse 与 Manus 2.0：我该选哪个？
- 我应该自托管 OpenClaw 或 Hermes Agent，而不用托管智能体吗？
- OpenAI dots 与 Gemini 任务模式：哪个更适合我？

## 8. 常见问题

### 最好的 Meta Muse 替代品是什么？

取决于是什么让你想另找 Muse。如果你已为 ChatGPT Pro 或 Business 付费，OpenAI dots 已包含在内。Gemini 任务模式在六个国家免费。Manus 2.0 有公开 REST API。OpenClaw 和 Hermes Agent 采用 MIT 许可，运行在你自己的硬件上。

### 什么是个人 AI 智能体？

个人 AI 智能体是一种助理，它替你（而不是仅仅回答问题）在你的应用和账号里执行任务。你在关闭应用后它仍继续工作，需要你批准时再回来。Meta Muse、OpenAI dots、Manus 和 OpenClaw 都是例子。

### Meta Muse 有开源替代品吗？

有。OpenClaw 和 Hermes Agent 均采用 MIT 许可并自托管。OpenClaw 运行在你自己的电脑上，没有付费层级。Nous Research 的 Hermes Agent 可在本地、Docker 或服务器上运行，另有名为 Hermes Cloud 的付费托管选项。

### Muse 与 Manus 有什么区别？

Muse 是 Meta 的个人 AI 智能体。它运行在 Meta 的云上，使用 Muse Spark 模型，免费但有每周 token 上限，在我们阅读的 Meta 页面上，该智能体没有公开 API。Manus 又成了独立公司。它按 credits 计费，有免费套餐和每月 20 美元起的 Pro，并有公开 REST API。

### 什么是 Manus 2.0？

Manus 2.0 是 Manus 于 2026 年 9 月 28 日发布的版本，面向网页、桌面端和移动端。它新增了 Cascade 智能体执行框架、可购买的云电脑、带事件触发器的自动化、Manus Studio 桌面应用、从手机远程控制你自己的电脑，以及名为 Cue 的独立应用。

### 什么是 Manus Cue？

Cue 是 Manus 面向个人智能体的独立应用。每个智能体有自己的邮箱地址、电话号码、钱包和电脑，并可在你设定的预算内付款。在 Manus 2.0 发布时，它处于早期体验阶段，凭邀请码免费使用。

### OpenAI dots 与 Meta Muse 有何不同？

两者都给智能体自己的云电脑。dot 住在 ChatGPT 里，第一个随 ChatGPT Pro 或 Business Premium 提供。Muse 是独立应用，免费但有每周 token 上限。OpenAI 不在欧洲经济区、瑞士和英国的消费者套餐中提供 dots，而 Meta 于 2026 年 11 月 23 日在英国上线了 Muse。

### Gemini Spark 后来怎样了？

Google 给它改了名。Google 的帮助页面称，Spark 是一个订阅者测试版，现在叫任务（Task），通过 Gemini 应用中的聊天/任务开关进入。2026 年 11 月 17 日，Google 在美国、印度、加拿大、澳大利亚、日本和韩国将任务功能改为免费。其他地区需要 Google AI Pro 或 Ultra 订阅。

## 9. 来源

- Meta Muse：[发布文章](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/) · [安全工程文章](https://research.meta.ai/blog/how-we-built-safety-into-muse) · [订阅帮助页面](https://www.meta.com/help/subscriptions/1021145227643680/) · [英国上线文章](https://about.fb.com/news/2026/11/introducing-muse-in-the-uk-a-personal-ai-agent-you-control/)
- Muse 相关报道：[GeekWire 关于亚马逊封锁](https://www.geekwire.com/2026/amazon-blocks-metas-muse-ai-assistant-in-new-standoff-over-agentic-shopping/) · [eWeek 关于分享链接](https://www.eweek.com/news/meta-muse-chat-exposure/) · [路透社调查（转载）](https://www.thestar.com.my/news/world/2026/11/18/as-meta-bets-big-on-muse-ai-agent-early-safety-mishaps-surface) · [TechCrunch 关于 Muse 与 OpenClaw](https://techcrunch.com/2026/09/22/meta-admits-muses-likeness-to-openclaw-isnt-a-coincidence/) · [iPhone in Canada](https://www.iphoneincanada.ca/2026/09/18/metas-muse-ai-agent-is-now-available-in-canada/)
- OpenAI：[发布 dots](https://openai.com/index/introducing-dots/) · [开始使用你的 dot](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot) · [企业版 dot 定价](https://help.openai.com/en/articles/20001641-pricing-and-billing-for-dots-in-chatgpt-enterprise) · [ChatGPT Business 发行说明](https://help.openai.com/en/articles/11391654-chatgpt-business-release-notes) · [ChatGPT Work 发布文章](https://openai.com/index/chatgpt-for-your-most-ambitious-work/)
- Google：[Spark 发布](https://blog.google/innovation-and-ai/products/gemini-app/next-evolution-gemini-app/) · [Gemini 关于任务的帮助页面](https://support.google.com/gemini/answer/17094507?hl=en) · [11 月 17 日的 Gemini 任务功能](https://blog.google/innovation-and-ai/products/gemini-app/tasks-in-gemini-free-new-features/) · [2026 年 6 月更新](https://blog.google/innovation-and-ai/products/gemini-app/gemini-spark-updates-june-2026/) · [9to5Google 关于更名](https://9to5google.com/2026/10/12/gemini-spark-task-redesign/)
- Anthropic：[Cowork 产品页面](https://claude.com/product/cowork) · [Cowork 现已并入 Claude](https://claude.com/resources/articles/cowork-is-now-claude) · [开始使用 Cowork](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork) · [发行说明](https://support.claude.com/en/articles/12138966-release-notes)
- Grok Bot：[发布文章](https://x.ai/news/introducing-grok-bot) · [产品页面](https://x.ai/bot) · [常见问题](https://docs.x.ai/grok-bot/faq) · [安全文档](https://docs.x.ai/grok-bot/security)
- Manus：[发布 Manus 2.0](https://manus.im/blog/introducing-manus-2-0) · [会员定价](https://help.manus.im/en/articles/11711111-what-is-the-current-membership-pricing-for-manus) · [API v2 文档](https://open.manus.ai/docs/v2/introduction.md) · [限速](https://open.manus.ai/docs/v2/rate-limits.md) · [TechCrunch 关于被阻止的交易](https://techcrunch.com/2026/04/27/china-vetoes-metas-2b-manus-deal-after-months-long-probe/) · [路透社关于分离（转载）](https://www.thestandard.com.hk/innovation/article/339691/AI-startup-Manus-to-resume-independent-operations-as-deal-with-Meta-unwinds)
- Perplexity 与 Genspark：[什么是 Computer](https://www.perplexity.ai/help-center/en/articles/13837784-what-is-computer) · [Perplexity 更新日志](https://www.perplexity.ai/changelog/what-we-shipped---march-13-2026) · [The Decoder 关于发布](https://the-decoder.com/perplexity-computer-bundles-rival-ai-models-into-one-agentic-workflow-system-for-200-a-month/) · [Genspark Claw 帮助页面](https://www.genspark.ai/helpcenter/genspark-claw)
- 开源：[GitHub 上的 OpenClaw](https://github.com/openclaw/openclaw) · [OpenClaw 文档](https://docs.openclaw.ai/start/why-openclaw) · [GitHub 上的 Hermes Agent](https://github.com/NousResearch/hermes-agent) · [Hermes Agent 安全文档](https://hermes-agent.nousresearch.com/docs/user-guide/security) · [Hermes Agent 网站](https://hermes-agent.nousresearch.com/)

以上内容于 2026 年 11 月 25 日对照上述页面核对。这些产品的价格、套餐名称和国家列表变动频繁，订阅前请在厂商页面上确认。本页是已公开信息的对照，不基于实测。
