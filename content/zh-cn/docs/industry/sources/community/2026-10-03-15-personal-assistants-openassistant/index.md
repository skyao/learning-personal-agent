---
title: "十五款 AI 个人助理对照：短信助手、团队助手与自托管方案"
linkTitle: "十五款个人助理对照"
date: 2026-10-03
originalTitle: "List of AI Personal Assistants: 15 Compared"
sourceUrl: "https://openassistant.us/blog/best-ai-personal-assistants-2026"
author: "Justin Canetti"
publisher: "OpenAssistant"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-04
tags: [开放与价格, 隐私]
products: [instinct, muse, manus-cue, grok-bot, poke, dots, gemini-spark]
dateNote: "2026-10-03 发布；价格与可用性于 2026-12-02 复核，事实核查至 2026-12-02"
---

{{< source-info >}}

**收录说明**：直接下载后用 extract.py 抽取；去掉了作者头像、首图、文末站内推荐与产品推广区块；站内相对链接已改为绝对地址。页面为发布方 OpenAssistant 的博客对照，作者 Justin Canetti，文末列出约 40 个来源（厂商页面、帮助文档与媒体报道）；发布方自己的产品 OpenAssistant 亦在对照之列，文中声明了这一关系。2026-12-02 复核后价格与可用性已更新（Dots 已随 Plus 提供，Town for Business 为 12-01 推出）。12-02 复核后 Gemini 条目（对照表与正文）仍写 Spark「测试版；需要 Google AI Pro 或 Ultra 订阅」，与 11-17 六国免费、12-02 扩至 190 个国家和地区不符；Poke「一位评测者发现可靠性不稳定」未注出处；均照录。案头对照、未见实测，不打「实测评测」；Autopilot 只在 Perplexity Computer 一节提到半句，products 不列 microsoft-autopilot（2026-12-15 处理资料页问题时注）

**内容摘要**：文章按工作场景把 15 款个人助理分组对照：个人生活事务首选 Instinct、Muse、Poke 或 Pally，例行与审批见长的专业助手是 Town，自带邮箱、电话与钱包的是 Manus Cue；对照维度包括接入渠道、助手有无独立身份、能否自主行动、多人使用与数据处理（原文第 8–18、40–44 行）。逐款说明接入与价格：Dots 自 2026 年 12 月起随 Plus、Pro、Business Standard 与 Business Premium 提供，企业版全面开放；Gemini Spark 需 Google AI Pro 或 Ultra 订阅，在欧洲经济区、尼日利亚、瑞士与英国不可用；Muse 有免费档与每月 20、100 美元两档；Grok Bot 随 The X Subscription Premium（每月 30 美元）起提供；Poke 为免费、Pro 每月 19 美元与 Ultra 每月 199 美元（原文第 52、64、70、96–100 行）。隐私与训练方面：Anthropic 与 OpenAI 的商业套餐默认不用客户数据训练，Town 称默认不训练，Muse 与 Instinct 默认训练用户交互内容、可选择退出，Poke 除非选 Maximum Privacy 否则允许训练（原文第 150 行）。文中还介绍两款较新的短信助手 Pally 与 Genii：Pally 于 2026-07-30 推广上线，免费套餐含自有电话号码与邮箱及通话；Genii 住在 iMessage 里，把长研究交给公司开源的 Zenith 智能体，价格未公布（原文第 82–86 行）。

**保留理由**：覆盖 8 款跟踪产品的同口径对照，独有“助手有无独立电话与邮箱、团队功能、训练默认设置”三个维度，与已收的 Toolcolumn 套餐对照与 MadRobot 价格对照互补；另含 Pally、Genii 两款未跟踪短信助手的首次记录。

---

AI 个人助理一览：15 款对照

## 简短回答

**没有一款适用于所有人的最佳 AI 个人助理。合适的选择取决于你要处理的是生活、桌面工作，还是团队工作。**

- **个人生活事务：** 如果能拿到邀请，选 [Instinct](https://openassistant.us/blog/instinct-vs-muse)；想免费起步，选 Meta Muse（美国、加拿大、新加坡、英国）；或者选以短信为主的助手，如 Poke（已被 Cognition 收购）或 Pally。见[可以发短信的 AI 助手](https://openassistant.us/blog/best-ai-assistants-you-can-text)。
- **拥有独立身份的智能体：** Manus 的 Cue 为每个智能体配备自己的邮箱、电话号码、钱包和电脑。见 [Grok Bot 与 Cue 的对照](https://openassistant.us/blog/grok-bot-vs-manus-cue)。
- **桌面知识工作：** Claude Cowork 或 ChatGPT 的智能体。见 [Claude Cowork 与 ChatGPT 的对照](https://openassistant.us/blog/claude-cowork-vs-chatgpt)。
- **有自己的邮箱和日常流程的专业助手：** Town，有团队套餐、审批控制和 SOC 2 Type II 认证。
- **自托管与掌控：** OpenClaw 或 Hermes Agent，都是你自己运行并保障安全的免费软件。见 [OpenClaw 与 Hermes Agent 的对照](https://openassistant.us/blog/openclaw-vs-hermes-agent)。
- **大平台内的常驻智能体：** OpenAI Dots（ChatGPT）、Gemini Spark（Google）或 Perplexity Computer。
- **涉及他人的工作：** OpenAssistant，围绕同事、客户和供应商设计。

## AI 个人助理与智能体一览

| 产品 | 适用场景 | 独立电话与邮箱 | 团队功能 | 获取方式与价格 |
| --- | --- | --- | --- | --- |
| Instinct | 个人生活事务：旅行、预订、跑腿 | 据媒体报道，每个助手有自己的电话号码、电脑和邮箱地址 | 单用户；自 2026 年 10 月起支持群聊，即使对方是没有账号的朋友也能加入 | 仅限邀请的早期体验，目前免费；价格未公布 |
| Meta Muse | 个人跑腿、购物、旅行、日常任务 | 已宣布即将推出自己的邮箱地址 | 每个智能体一位所有者；未找到其他团队功能 | 美国、加拿大、新加坡、英国；免费档，每月 20 美元 Power 档、100 美元 Maximum 档 |
| Cue by Manus | 拥有独立身份与电脑的个人智能体 | 邮箱、电话号码（可拨打和接听电话）、钱包和电脑 | 智能体共享一个群聊；未找到多人共享的相关说明 | 凭邀请码早期体验；目前免费 |
| Grok Bot | 希望在自己的账号里使用常驻智能体的技术用户 | 没有自己的号码或邮箱；经你批准后拨打外呼电话 | 并行机器人、Slack 中的团队机器人、部分套餐提供会议记录 | 包含在 The X Subscription 中：Premium 每月 30 美元、Super 每月 100 美元、Ultra 每月 200 美元 |
| Poke | 想在消息应用里使用助手的消费者 | 一个可以发短信联系的联系人；未找到助手邮箱 | 仅限个人账号 | 免费；Pro 每月 19 美元、Ultra 每月 199 美元。已被 Cognition 收购；到 2026 年底前没有立即变化 |
| Town | 希望使用日常流程、简报和审批的专业人士与团队 | 自己的 @town.com 邮箱地址；未找到电话号码 | 团队套餐、共享日常流程、共用额度、组织分析；Town for Business 提供管理员审批与支出上限 | 免费；Starter 每月 15 美元（按月计费）；Pro 每月 49 美元至 Power Plus 每月 199 美元（按用户、按年计费）；Business 与 Enterprise 档 |
| Pally | 发短信使用助手的消费者与进阶用户 | 免费套餐有自己的电话号码和邮箱，还可通话 | 可加入群聊；未找到团队功能 | 免费；仅限邀请的 VIP 每月 1,000 美元 |
| Genii | 想在 iMessage 里使用助手的 iPhone 用户 | 未说明 | 可加入群聊；未找到团队功能的相关说明 | 价格未公布 |
| OpenClaw 与 Hermes Agent | 想自托管开源智能体的技术用户 | 无第一方（官方提供）的电话或邮箱；运行在你自己的账号与设备上 | OpenClaw 2.0 新增了共享云会话；Hermes 未见相关说明 | 软件免费；模型与托管费用自付 |
| OpenAI Dots | ChatGPT、Slack 与 Teams 内的常驻智能体 | 上线时没有自己的邮箱；可以在 ChatGPT 里呼叫你的 dot，但它不会呼叫他人 | Slack 与 Teams 委派；雇主可设基于角色的 dots | Plus、Pro、Business Standard 与 Business Premium 以及 Enterprise 各含一个 dot |
| Gemini Spark | Google 账号持有者的个人智能体 | 未公布 | 无；仅限个人账号 | 测试版；需要 Google AI Pro 或 Ultra 订阅 |
| Perplexity Computer | 云端多步研究与构建任务 | 未找到 | 企业版提供 Slack、审计日志与权限管理 | Perplexity Max（上线时每月 200 美元）；企业版见供应商 |
| Claude Cowork | 使用文件与应用的知识工作 | 未找到；通过连接器以你的身份行事 | 个人会话；Claude Tag 测试版用于 Slack 频道；Claude Meetings 测试版加入 Google Meet | Pro 每月 20 美元、Max 每月 100 美元、Ultra 每月 200 美元；Team 每席位每月 25 美元（按年计费 20 美元）；Enterprise 档 |
| ChatGPT（Business、Enterprise、Work） | 全公司范围的 AI 与智能体及公司知识 | 未找到；通过已连接的账号行事 | 共享项目与工作区智能体 | Business 每用户每月 25 美元（按年计费 20 美元）；Enterprise 定制 |
| OpenAssistant | 涉及他人的工作 | 自己的姓名、电话号码和邮箱（或你公司的域名） | 公司内外共享任务、文件与工作流；群聊与视频会议 | 免费起步；每月 72 美元与 120 美元两档 |

以上信息反映各产品截至 2026 年 10 月初的公开文档与媒体报道，价格与可用性已于 2026 年 12 月 2 日复核。这一品类每周都在变化，因此凡是打算依赖的信息请再次核对。「未公布」是指我们未在主要来源上找到，不代表不存在。

## 我们如何对照

「个人助理」现在是一个拥挤的标签。它涵盖短信礼宾、驱动浏览器的智能体、职场聊天机器人以及介于其间的一切，因此一份单一的排名榜单会误导你。

我们按它们承担的工作分组，并在决定日常实用性的维度上逐一对照：如何联系它、它是否有自己的身份、没有你时它能做什么、是否多人可用、你的数据会怎样处理。如果你特别在意隐私，我们的[如何判断一款 AI 工具是否安全](https://openassistant.us/blog/how-to-know-if-an-ai-tool-is-safe)指南涵盖了值得问的问题。

## Instinct：最适合个人生活事务

Instinct 是你发短信使用的个人助理。它跟进中断的对话、安排乘车、预订服务、代你给商家打电话，使用自己的电话号码和电脑。它很主动，据报道势头强劲：9 月 28 日完成 10 亿美元 C 轮融资，估值 100 亿美元。

局限：仍仅限邀请、早期体验免费，价格未公布；其条款默认允许用你的输入进行训练，可选择退出；我们未找到团队管理功能或合规认证。它于 2026 年 10 月新增了群聊，但不加入视频会议。见 [Instinct 与 Meta Muse 的对照](https://openassistant.us/blog/instinct-vs-muse)与 [Instinct 与 Grok Bot 的对照](https://openassistant.us/blog/instinct-vs-grok-bot)。

## Meta Muse：最适合免费、广泛可用的日常帮助

Muse 于 9 月 8 日上线，可在自己的应用内和 WhatsApp 中使用。它发送邮件、预订旅行、填写表格，并通过 Link by Stripe 付款，在安全的虚拟机中于后台运行。有免费档，之后是每月 20 美元与 100 美元两档。自 2026 年 11 月 12 日起，付费订阅者可以让它拨打美国商家电话；它还有 Apple Watch 应用。

局限：仅在美国、加拿大、新加坡和英国可用，没有自己的电话号码，每个智能体一位所有者，默认对你的交互内容进行训练、可选择退出，未找到企业合规认证。见 [Muse 与 Cue 的对照](https://openassistant.us/blog/muse-vs-manus-cue)与 [Muse 与 Grok Bot 的对照](https://openassistant.us/blog/muse-vs-grok-bot)。

## Cue by Manus：最适合拥有独立身份的智能体

Cue 随 Manus 2.0 于 9 月 28 日上线。每个智能体有自己的邮箱、电话号码、钱包和专属云电脑，可以用该号码拨打和接听电话。它有网页、macOS、Windows、iOS 与 Android 应用，也可通过 Apple Messages 与 WhatsApp 与它聊天。智能体可以共享一个群聊、分工完成一项任务，自动化会在新邮件等事件发生时启动任务。

局限：仍为凭邀请码的免费早期体验，之后的价格未披露，尚无团队、管理或合规方面的文档。见 [Grok Bot 与 Cue 的对照](https://openassistant.us/blog/grok-bot-vs-manus-cue)与 [Instinct 与 Cue 的对照](https://openassistant.us/blog/instinct-vs-manus-cue)。

## Grok Bot：最适合在自己账号里使用智能体的技术用户

Grok Bot 自 8 月 11 日起处于测试版，是在自己的云电脑上运行的常驻具名智能体，配有浏览器、终端和工具连接。它在你的账号内工作，通过简短的浏览器演示学习技能，并按计划或事件运行日常流程。自 2026 年 11 月起，经你批准后可以拨打外呼电话；在 Team、Enterprise、Super 与 Ultra 套餐中，它可以加入 Google Meet、Zoom 与 Teams 会议做记录。

局限：需要它的桌面或移动应用之一，没有自己的电话号码或邮箱，也没有独立定价。自 2026 年 10 月起，它随 The X Subscription 提供，Premium（每月 30 美元）、Super（每月 100 美元）与 Ultra（每月 200 美元）可用，不含 Plus，与 Grok 和 Cursor 共享每周用量池。旧的 SuperGrok 与 Cursor 套餐对现有订阅者仍有效。见 [Grok Bot 定价与套餐](https://openassistant.us/blog/grok-bot-pricing-and-plans)与 [Claude Cowork 与 Grok Bot 的对照](https://openassistant.us/blog/claude-cowork-vs-grok-bot)。

## Poke：最适合在消息应用里使用的消费级助手

Poke 是基于短信的助手，存在于 iMessage、短信、Telegram，在部分市场还有 WhatsApp，无需单独的应用。注册用电话号码。它会就会议与航班变化发送主动提醒，在付费套餐上运行提醒与后台自动化，并连接 30 多项服务与自定义 MCP 服务器。套餐为免费、Pro 每月 19 美元、Ultra 每月 199 美元，截至 2026 年 12 月未变。

最大的变数是所有权。Cognition 于 2026 年 7 月 23 日宣布收购 Poke（TechCrunch 于 7 月 24 日报道）。TechCrunch 报道称，到 2026 年底前 Poke 不会立即有变化，但 2026 年之后的长期路线图尚未确定。其他局限：仅限个人账号，邮件与日历仅支持 Gmail 与 Outlook，一位评测者发现可靠性不稳定，其隐私政策允许训练，除非你选择 Maximum Privacy（最高隐私）。阅读[收购对 Poke 意味着什么](https://openassistant.us/blog/poke-ai-acquired-by-cognition)。

## Town：最适合想要日常流程与审批的专业人士

Town 为每位用户提供一位名叫 Townie 的个人助理，有自己的 @town.com 邮箱地址。可通过网页聊天、Slack、Telegram、WhatsApp、iMessage 以及桌面与 iPhone 应用联系它。日常流程包括收件箱分类、晨间与会议简报、联系人档案和重新联系建议。除非你授予更广泛的权限，否则草稿与发送都要经过审批。它列出 SOC 2 Type II、无 AI 训练默认设置、完整审计日志，以及提供共享日常流程与共用额度的团队套餐；2026 年 12 月 1 日推出的 Town for Business 增加了管理员审批与支出上限；自 9 月起它可以加入群发短信。它的 iPhone 应用可以录制面对面会议，但不加入视频通话。Town 于 2026 年 6 月完成由 Andreessen Horowitz 领投的 5,500 万美元 A 轮融资，2026 年 10 月完成 1.08 亿美元 B 轮融资、估值 10 亿美元，并有免费档。

局限：价格按额度计费、难以预测（Starter 每月 15 美元、按月计费，Pro 每月 49 美元至 Power Plus 每月 199 美元按用户、按年计费），我们未找到专属电话号码，且仅限云端。见我们的 [Town AI 评测](https://openassistant.us/blog/town-ai-assistant-review)。

## Pally 与 Genii：较新的短信优先助手

Pally 于 2026 年 7 月 30 日推广上线，据媒体报道完成了 520 万美元种子融资。可通过 iMessage、WhatsApp、RCS 或 Telegram 发短信使用它，它连接 Gmail、Calendar、Slack、Notion 与 Linear。它的定价页现在列出一个免费套餐，包含通话以及自己的电话号码和邮箱，另有仅限邀请的 VIP 套餐，每月 1,000 美元；旧的每月 25 美元 Pro 套餐与每月 100 美元 Max 套餐已取消。可以把它加入群聊。它偏向消费者到进阶用户，太新了，还没有长期评测。

Genii 来自 Intelligent Internet，是住在 iMessage 里的助手，把长篇研究交给公司开源的 Zenith 智能体：输入你的电话号码，就会出现一个新的联系人。它有持久记忆、主动发短信、自己的电脑，以及发送、购买与发布操作的审批关卡。它以 iPhone 为先，价格未公布，我们未找到隐私或训练政策。不要把它与 tolk.ai 无关的 Genii 客服产品混淆。

## OpenClaw 与 Hermes Agent：最适合想自托管的人

OpenClaw 是免费的开源（MIT）智能体，充当收件箱、日历与任务的数字秘书，可通过 50 多个消息渠道联系。它由 OpenClaw Foundation 管理，2.0 版（2026 年 8 月）增加了更简单的设置、共享云会话和更严格的权限。Hermes Agent 来自 Nous Research，同样免费并采用 MIT 许可，在学习过程中会自己编写技能文件，还有付费托管选项。

两者的局限相同：软件由你自己运行并保障安全，模型与托管费用自付，两者都不公布助手的第一方电话号码或邮箱。OpenClaw 有公开的安全历史，包括其注册表中的恶意技能，以及默认关闭的沙箱。见 [OpenClaw 与 Hermes Agent 的对照](https://openassistant.us/blog/openclaw-vs-hermes-agent)，如果想要托管选项，另见 [OpenClaw 替代品](https://openassistant.us/blog/best-openclaw-alternatives)与[面向企业的 OpenClaw 替代品](https://openassistant.us/blog/openclaw-alternative-for-business)。

## OpenAI Dots、Gemini Spark 与 Perplexity Computer：大平台智能体

OpenAI Dots 是 ChatGPT 内的常驻智能体，各自有自己的云电脑，可从 ChatGPT、Slack 与 Microsoft Teams 联系。它们于 2026 年 9 月 29 日开始向 ChatGPT Pro 与 Business Premium 推出，截至 2026 年 12 月，Plus、Pro、Business Standard 与 Business Premium 各含一个 dot，Enterprise 全面开放。通过 iMessage 或 RCS 给 dot 发短信是针对美国、加拿大与墨西哥部分 Pro 用户的测试版。可以在 ChatGPT 应用里呼叫你的 dot，但它不会呼叫其他人，尚不能加入群发短信或会议，上线时也没有自己的邮箱。

Gemini Spark 是 Google 在 Gemini 应用中的全天候个人智能体，运行在 Google Cloud 上。它处于测试版，需要 Google AI Pro 或 Ultra 订阅，仅适用于个人 Google 账号（不适用于工作或学校账号），在欧洲经济区、尼日利亚、瑞士与英国不可用。Google 的帮助页说，它可能在敏感操作前请求确认。

Perplexity Computer 于 2026 年 2 月 27 日推出，是编排多个模型与子智能体进行研究、文件、演示文稿与应用构建的云智能体。它起步于每月 200 美元的 Max 套餐，企业版（2026 年 3 月）增加了 Slack、审计日志、权限管理，并且不拿客户数据训练。它仅限云端，我们未找到电话或邮箱身份。微软的同类产品 Scout（已更名为 Autopilot）于 2026 年 11 月 17 日作为面向 Microsoft 365 组织的有限美国 Frontier 预览开放。

## Claude Cowork：最适合桌面知识工作

Cowork 规划任务、把工作拆分为子任务、运行代码并产出真实文件，每一步都可见。它有云端计划任务、庞大的连接器与插件生态、Claude Meetings 测试版（Team 与 Enterprise）可加入 Google Meet 并在会议聊天中作答、面向 Team 与 Enterprise 的 computer use（电脑使用）测试版，以及本清单中最强的治理保障，包括 Enterprise 上的 SOC 2、ISO 27001、SSO、SCIM 与审计日志。

局限：会话是个人使用的，本地文件访问需要桌面应用，我们未找到电话或邮箱身份。见 [Claude Cowork 与 ChatGPT 的对照](https://openassistant.us/blog/claude-cowork-vs-chatgpt)。

## ChatGPT：最适合全公司共用一个 AI

OpenAI 销售 ChatGPT Business 与 Enterprise，配有名为 ChatGPT Work 的智能体，以及团队可以构建和共享的工作区智能体。公司知识在尊重权限的前提下从你连接的应用中作答，Enterprise 增加了 SCIM、RBAC、合规 API 与数据驻留。Business 为每用户每月 25 美元，按年计费为 20 美元；Mac 应用中的 Record 模式（录音模式）可以做会议记录，但不加入通话。

局限：它更多是等你提问而不是主动行动，我们未找到电话或邮箱身份，也未找到面向外部的自主联络。要了解更全面的情况，请阅读[企业如何超越 ChatGPT 使用 AI](https://openassistant.us/blog/ai-beyond-chatgpt-for-business)。

## OpenAssistant：最适合涉及他人的工作

我们开发 OpenAssistant，一款[面向企业的 AI 助手](https://openassistant.us/)，因此请相应地看待这一条。它是[AI 行政助理](https://openassistant.us/ai-executive-assistant)，有自己的姓名、电话号码和邮箱，面向涉及同事、客户与供应商的工作：多人对话、交接、审批、跟进，以及公司内外共享任务。它可以拨打和接听电话（见[会打电话的 AI 助手](https://openassistant.us/blog/ai-assistants-that-make-phone-calls)），并通过 iMessage、短信、WhatsApp、邮件、Slack、Microsoft Teams 与网页使用。它不是个人生活礼宾。详情见[产品页](https://openassistant.us/product)、[团队页](https://openassistant.us/teams)与[信任中心](https://openassistant.us/trust)。它还可以加入你的 Zoom、Google Meet 与 Microsoft Teams 会议，参与、做记录或代你出席，也可以把它加入你团队的群聊。

## 如何选择

- **你想要生活方面的帮助：** Instinct、Meta Muse、Cue、Poke 或 Pally。
- **你想要有日常流程与审批的专业助手：** Town。
- **你想自己掌控技术栈：** OpenClaw 或 Hermes Agent，如果你能安心保障它的安全。
- **你已经为 ChatGPT、Google 或 Perplexity 付费：** 先看 OpenAI Dots、Gemini Spark 或 Perplexity Computer。
- **你想要在自己账号里工作的智能体：** Grok Bot 或 Claude Cowork。
- **你想要一个全公司共用的工具：** ChatGPT 或 Claude，取决于你现有的技术栈。我们的[如何在工作中使用 AI](https://openassistant.us/blog/how-to-use-ai-at-work)指南有实用的起点。
- **你的一天是安排日程、处理邮件与协调他人：** 看看 OpenAssistant 这样的行政助理，并见我们关于[最佳 AI 日历助手](https://openassistant.us/blog/best-ai-calendar-assistants)与[最佳 AI 邮件助手](https://openassistant.us/blog/best-ai-email-assistants)的盘点。

它们并非互斥。很多人会用一款个人礼宾处理生活，用另一款工具处理工作。

## 常见问题

### 2026 年最好的 AI 个人助理是哪一款？

取决于工作内容。个人跑腿方面，Instinct、Meta Muse、Poke 与 Pally 领先。有日常流程与审批的专业助手方面，选 Town。拥有自己的邮箱、电话号码与电脑的智能体方面，选 Manus 的 Cue。知识工作方面，选 Claude Cowork、ChatGPT 与 OpenAI Dots。涉及他人的工作方面，选 OpenAssistant 这样的行政助理。

### 哪些 AI 助手有自己的电话号码？

Manus 的 Cue 为每个智能体提供自己的电话号码、邮箱、钱包与电脑。Instinct 用自己的电话号码与电脑工作，并据媒体报道于 2026 年 9 月推出了自己的邮箱地址。Pally 的免费套餐现在包含自己的电话号码和邮箱以及通话。OpenAssistant 为每位助手提供自己的电话号码和邮箱。Town 为每位助手提供一个邮箱地址，但我们未找到电话号码。Meta Muse 自己的邮箱已宣布即将推出，OpenAI Dots 与 Gemini Spark 尚未公布身份信息。

### 有免费的吗？

Meta Muse、Poke、Town 与 Pally 有免费档。Cue 在早期体验期间免费。Instinct 在仅限邀请的早期体验期间免费。OpenClaw 与 Hermes Agent 是免费软件，但模型与托管费用自付。Grok Bot 没有独立定价，随 The X Subscription 提供，起价每月 30 美元。Gemini Spark 需要 Google AI 订阅，一个 dot 随 ChatGPT Plus 及更高套餐提供，Claude Cowork 在付费套餐中。OpenAssistant 免费起步。

### Poke 现在还独立吗？

不独立。Cognition 于 2026 年 7 月 23 日宣布收购 Poke。TechCrunch 报道称，到 2026 年底前 Poke 不会立即有变化，之后的路线图尚未确定。Town 据我们所知是独立的，2026 年 6 月完成 5,500 万美元 A 轮融资，2026 年 10 月完成 1.08 亿美元 B 轮融资。Pally 与 Genii 是小型独立初创公司。Instinct 于 9 月 28 日完成 10 亿美元 C 轮融资。Muse 属于 Meta，Grok Bot 属于 xAI，Dots 属于 OpenAI，Spark 属于 Google，OpenClaw 由非营利基金会运营。

### 哪一款最注重隐私？

Anthropic 与 OpenAI 的商业套餐默认不用你的数据训练，Town 称 AI 训练默认关闭。Meta Muse 与 Instinct 默认对你的交互内容进行训练，可选择退出；Poke 的政策允许训练，除非你选择 Maximum Privacy（最高隐私）。自托管的 OpenClaw 与 Hermes 把数据留在你放置的地方，但保障安全由你负责。请阅读各产品的条款，并见我们的 [AI 工具安全指南](https://openassistant.us/blog/how-to-know-if-an-ai-tool-is-safe)。

### 这些助手能在团队中使用吗？

大多尚不能。Muse、Instinct、Cue、Poke 与 Gemini Spark 面向一位所有者。Town、Claude、ChatGPT 与 Perplexity Enterprise 提供团队套餐或共享工作区，Instinct 与 Pally 可以加入群聊，Dots 可以在 Slack 与 Teams 中接受请求。OpenAssistant 围绕公司内外共享任务、文件与工作流设计。

## 来源

- [Instinct 服务条款](https://instinct.com/terms)
- [TechCrunch：Instinct 完成 10 亿美元 C 轮融资（2026 年 9 月 28 日）](https://techcrunch.com/2026/09/28/viral-ai-agent-instinct-raises-1b-series-c-at-a-10b-valuation/)
- [Meta：介绍 Muse](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/)
- [Meta 帮助中心：Muse 与你的数据](https://www.meta.com/help/artificial-intelligence/1047255454427887/)
- [Manus：介绍 Manus 2.0 与 Cue](https://manus.im/blog/introducing-manus-2-0)
- [The Next Web：Manus 2.0 与 Cue](https://thenextweb.com/news/manus-2-0-cue-ai-agents-email-phone-wallet)
- [xAI 文档：Grok Bot](https://docs.x.ai/grok-bot)
- [xAI：Grok Business 与 Enterprise](https://x.ai/news/grok-business)
- [Claude Cowork](https://claude.com/product/cowork)
- [Claude 定价](https://claude.com/pricing)
- [OpenAI：什么是 ChatGPT Business](https://help.openai.com/en/articles/8792828-what-is-chatgpt-business)
- [OpenAI：商业数据](https://openai.com/business-data/)
- [Poke](https://poke.com)
- [TechCrunch：Cognition 为何收购 Poke（2026 年 7 月 24 日）](https://techcrunch.com/2026/07/24/why-cognition-bought-poke-ai-personality-is-becoming-a-competitive-advantage/)
- [Poke 隐私政策](https://poke.com/privacy)
- [Town](https://www.town.com)
- [Town 定价](https://www.town.com/pricing)
- [Town A 轮融资公告](https://www.town.com/press/series-a)
- [Town B 轮融资公告](https://www.town.com/press/series-b)
- [Pally](https://pally.com)
- [Genii（Intelligent Internet）](https://ii.inc/blog/post/genii)
- [OpenClaw（维基百科）](https://en.wikipedia.org/wiki/OpenClaw)
- [SiliconANGLE：OpenClaw 2.0](https://siliconangle.com/2026/08/31/openclaw-just-gave-everyone-version-2-0-and-it-comes-with-major-updates/)
- [Composio：OpenClaw 与 Hermes Agent 对照](https://composio.dev/blog/openclaw-vs-hermes-agent)
- [SiliconANGLE：OpenAI 推出 Dots（2026 年 9 月 29 日）](https://siliconangle.com/2026/09/29/openai-launches-dots-always-on-ai-agents-in-chatgpt-with-their-own-cloud-computers/)
- [Google Gemini 帮助：Spark](https://support.google.com/gemini/answer/17094507)
- [TechCrunch：Perplexity Computer（2026 年 2 月 27 日）](https://techcrunch.com/2026/02/27/perplexitys-new-computer-is-another-bet-that-users-need-many-ai-models)
- [xAI：Grok Bot 套餐](https://x.ai/news/grok-bot-more-plans)
- [Cursor：Grok Bot 套餐](https://cursor.com/help/grok-bot/plans)
- [The X Subscription 定价](https://docs.grok.com/x-subscription/pricing)
- [Grok Bot 会议](https://docs.grok.com/grok-bot/meetings)
- [Muse 现在可以给美国商家打电话（TechCrunch）](https://techcrunch.com/2026/11/12/muse-can-now-place-calls-to-u-s-businesses-if-you-pay/)
- [Instinct 把 AI 智能体带入群聊（TechCrunch）](https://techcrunch.com/2026/10/05/instinct-brings-its-ai-agent-to-group-chats-even-for-friends-without-an-account/)
- [Cue](https://cue.im)

事实最后核查于 2026-12-02。
