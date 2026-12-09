---
title: "Dots、Muse、Duet 与 Grok Bot 四款横评：谁值得付费"
linkTitle: "四款横评：谁值得付费"
date: 2026-12-02
originalTitle: "ChatGPT dots vs Meta Muse vs Claude Duet vs Grok Bot: which AI agent is worth paying for?"
sourceUrl: "https://madrobot.blog/2026/12/02/dots-vs-muse-claude-duet-grok-bot/"
author: "MadRobot Newsroom"
publisher: "MadRobot"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-08
tags: [开放与价格, 安全]
products: [dots, muse, claude-duet, grok-bot]
updatedAt: 2026-12-07
dateNote: "2026-12-02 发布、2026-12-07 更新；2026-12-08 发现原文更新：Muse 于 12 月 7 日进入欧盟，欧盟与德国/法国两栏由 No 改为 Yes（自 12 月 7 日起），欧盟适用建议由仅 Dots 改为 Dots 或 Muse，免费试用建议亦随之改动。"
---

{{< source-info >}}

**收录说明**：直接下载后用 extract.py 以 `.post-content` 抽取；删去站内导航、4 组应用推广广告、文末“最新消息/更多指南”与分享按钮；站内相对链接已改为绝对地址；头图为 Wikimedia 共享图片，已本地化到 `images/`。作者署名为 MadRobot Newsroom（机构署名）。**2026-12-08 发现原文更新（核查戳刷新至 12 月 7 日，Meta 于 12 月 7 日在欧盟推出 Muse），已按新版覆盖原文存档，旧译文已删除，已重新翻译。**

**内容摘要**：MadRobot 于 2026 年 12 月 2 日对照各厂商定价与帮助页，横评 Dots、Muse、Duet 与 Grok Bot 四款，12 月 7 日按新版核对更新：最便宜的入场方式分别为 Plus 20 美元/月（Dots，12 月 2 日起逐步开放，同期进入欧洲）、免费档（Muse，覆盖 7 国及欧盟，12 月 7 日进入欧盟）、Pro 20 美元/月（Duet，需候补）与 Premium 30 美元/月（Grok Bot，含试用额度）。可用地区上，Dots 在欧盟、英国与瑞士均可使用，Muse 覆盖美、英、加、澳、日等 7 国及欧盟（12 月 7 日进入），Duet 限美、印度、日本、巴西与印尼 5 国且需候补，Grok Bot 未公布国家清单。安全对照显示四款都会在风险操作前征求批准，但划线不同：Dots 靠自定义指令与 1Password 免密登录、钱包消费每次审批；Muse 购物每次审批、密码存于模型不可见的凭证库；Duet 会预先展示全部操作且禁止证券交易等行为、经 Stripe Link 虚拟卡支付；Grok Bot 用“允许一次/拒绝”审批卡与密钥库。文中还提醒三起已报道的事故：Muse 曾向 Marketplace 买家泄露用户家庭住址并面临多州调查、两台 Grok Bot 被指 31 次擅自读取员工邮件与 Slack、加州正就失控智能体起诉 OpenAI。

**保留理由**：这是 12 月 2 日 Dots 进入 Plus 与欧洲当天的四产品同口径对照，价格与地区均按官方页面逐项核对，并附四款审批、密码与支付机制的并排比较，是已收资料中少有的安全机制横向对照。

---

![俯视视角：一个人坐在沙发上，一只手在笔记本电脑上打字，另一只手拿着一部显示 10:10 的智能手机。](images/img-01-0eee95.jpg)

一个人在拿着智能手机的同时用笔记本电脑工作。示意照片，2026 年 1 月。已裁剪。图片：[Shixart1985](https://commons.wikimedia.org/wiki/File:Person_works_on_laptop_while_holding_smartphone_in_living_room.jpg) / Wikimedia Commons，[CC BY 2.0](https://creativecommons.org/licenses/by/2.0/)，已裁剪

ChatGPT dots、Meta Muse、Claude Duet 和 Grok Bot 都是在自己的云端电脑上在后台独立工作的 AI 智能体，但它们最大的差异在于价格和你住在哪里。Dots 现在包含在 20 美元的 ChatGPT Plus 套餐里，并已进入欧洲；Muse 在七个国家和欧盟有免费套餐；Duet 包含在任何付费 Claude 套餐里，但有候补名单（waitlist）；Grok Bot 每月 30 美元起。

*上次核查：2026 年 12 月 7 日，对照各厂商的定价与帮助页。*

## Dots、Muse、Claude Duet 与 Grok Bot 一览

四款做的是同样基础的工作：你给它们一个目标，它们在装有自己浏览器的虚拟电脑上完成它，使用你连接的应用，并在任何重要的事情之前先回来向你确认。以下是它们的对照。

|  | ChatGPT dots | Meta Muse | Claude Duet | Grok Bot |
| --- | --- | --- | --- | --- |
| 出品方 | OpenAI | Meta | Anthropic | SpaceXSI（前身为 xAI） |
| 最便宜的入场方式 | ChatGPT Plus，每月 20 美元 | 免费套餐（需要绑卡） | Claude Pro，每月 20 美元（按年付费每月 17 美元） | Premium，每月 30 美元（免费试用额度） |
| 更高档位 | Pro：100、200、500 美元 | Power 20 美元，Maximum 100 美元 | Max 100 美元，Ultra 200 美元 | Super 100 美元，Ultra 200 美元 |
| 有候补名单吗？ | Plus 上逐步推出 | 没有 | 有（研究预览版，research preview） | 没有 |
| 欧洲（欧盟） | 可以 | 可以（自 12 月 7 日起） | 不可以 | 未列出国家限制 |
| 应用 | 网页、Mac 与 Windows 应用、iPhone、Android | 网页、Mac、iPhone、Android、WhatsApp | iPhone、Android、claude.ai | Mac、iPhone、Android、特斯拉汽车 |
| 最出名的是 | 长期项目、通过 Codex 写代码 | 日常琐事、购物、账单 | 晨间简报、小生意管理 | 多个智能体组队工作 |

美国标价（税前），来自 OpenAI、Meta、Anthropic 和 SpaceXSI，核查于 2026 年 12 月 2 日。各服务在结账时显示当地价格。

## 哪款 AI 智能体最便宜？

Meta Muse 是唯一有免费套餐的。它会给你每周的使用额度，不过注册时仍需添加一张支付卡。Meta 的付费套餐 Power 每月 20 美元、Maximum 每月 100 美元，给你的是更多使用量，而不是额外的功能。

ChatGPT dots 和 Claude Duet 都是 20 美元套餐里不另收费的附带内容。OpenAI 在 2026 年 12 月 2 日[把 dots 加入了 ChatGPT Plus](https://madrobot.blog/2026/12/02/chatgpt-plus-dots-agent-europe/)，在此之前，自 DevDay 以来它们大多只提供给 Pro（每月 100、200 或 500 美元）。它的帮助中心说 Plus 的推广是逐步进行的，客服无法提前为你开通。Duet 包含在 Claude Pro（每月 20 美元，或按年付费每月 17 美元）、Max（100 美元）和 Ultra（200 美元）里，但要先加入候补名单。

Grok Bot 是最贵的入场方式。在 The X Subscription——SpaceXSI 为 Grok、Grok Build 和 X 提供的单一套餐——之下，它从 Premium 每月 30 美元起；免费档和 8 美元的 Plus 档都不包含它。Super（100 美元）和 Ultra（200 美元）分别提供 Plus 15 倍和 50 倍的使用量。新用户可以获得免费试用，SpaceXSI 说那是一笔有 7 天有效期的使用额度，所以一项大任务就可能把它用完。

四款共同的问题是使用量。没有一款给出固定数量的任务，而在后台工作的智能体消耗额度的速度比聊天快得多。Duet 的后台检查计入与你在 Claude 里做的其他一切相同的 [Claude 使用量限制](https://madrobot.blog/2026/11/27/claude-usage-limits-5-hour-weekly-reset/)，OpenAI 说它「暂时提高了」dots 的每日限额，而且限额可能还会下调，而 Grok Bot 的用户在 11 月 1 日[发现一周的额度一夜之间用完了](https://madrobot.blog/2026/11/01/grok-bot-usage-limit-100-overnight-musk-cost/)。

## 每个国家能用哪款？

你住在哪里，比其他任何因素都更能缩小选择范围。OpenAI 的帮助中心说 dots 在 ChatGPT 支持的地区可用，现在包括欧洲经济区、英国和瑞士，面向年满 18 岁的人。Muse 在七个国家加上欧盟，Meta 在 12 月 7 日[在欧盟推出了它](https://about.fb.com/news/2026/12/meet-muse-your-personal-ai-agent-now-in-the-eu/)；Duet 在五个国家；SpaceXSI 的定价页没有列出 Grok Bot 的任何国家限制。

| 国家 | Dots | Muse | Duet |
| --- | --- | --- | --- |
| 美国 | 可以 | 可以 | 可以（候补名单） |
| 英国 | 可以 | 可以（自 11 月 24 日起） | 不可以 |
| 加拿大 | 可以 | 可以 | 不可以 |
| 澳大利亚 | 可以 | 可以 | 不可以 |
| 德国、法国和欧盟其他国家 | 可以 | 可以（自 12 月 7 日起） | 不可以 |
| 印度 | 可以 | 不可以 | 可以（候补名单） |
| 日本 | 可以 | 可以 | 可以（候补名单） |
| 巴西、印度尼西亚 | 可以 | 不可以 | 可以（候补名单） |
| 墨西哥、新加坡 | 可以 | 可以 | 不可以 |

Dots：OpenAI 帮助中心。Muse：Meta 为每个国家发布的公告。Duet：Anthropic 的 Claude Duet 页面。Grok Bot 未列入，因为 SpaceXSI 不公布国家清单。

所以在德国、法国或欧盟其他任何地方，和在英国、加拿大、澳大利亚一样，能选的是 dots 或 Muse，而在印度、巴西和印度尼西亚，能选的是 dots 或 Duet。我们关于 [英国与欧洲的 dots](https://madrobot.blog/2026/09/29/chatgpt-dots-uk-europe-release-date/)和 [英国与欧洲的 Muse](https://madrobot.blog/2026/09/25/meta-muse-uk-release-date/)的指南更详细地介绍了欧洲方面的情况。

## ChatGPT dots：如果已经在为 ChatGPT 付费，最合适

dot 是 ChatGPT 内部的一个主动助手，在对话之间持续为一个目标工作。OpenAI 的[帮助中心](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot)给出的例子包括：随着新数据的到来准备演示文稿、把一次访谈变成节目说明和社交帖子、为应用的一处改动确定范围并测试。它从 ChatGPT 已经记住的关于你的信息开始，可以把工作交给 ChatGPT Work 和 Codex，如果你通过桌面应用允许，它还可以使用你自己的电脑（该访问默认关闭）。

你可以在桌面浏览器的 chatgpt.com/dots、Mac 或 Windows 应用里，或者 iPhone 和 Android 应用里的 Dot 标签页上设置一个 dot；它在手机的网页浏览器里不能用。有些附加功能更窄：通过 iMessage 或 RCS 给你的 dot 发短信是面向美国、加拿大和墨西哥少数 Pro 用户的测试版，而 [ChatGPT Wallet](https://madrobot.blog/2026/11/13/chatgpt-wallet-openai-dots-agents-buy-things/)（让 dot 替你付款）面向美国的 Plus 和 Pro 用户。

## Meta Muse：最适合日常琐事，免费起步

Muse 是为个人事务打造的：预订旅行和餐厅、购物、追讨退款、削减账单和填写表格。Meta 说它在自己的安全虚拟电脑上运行，由另一个叫做 Sentinel 的 AI 检查它发出的内容。如果你用 Meta 账号登录，Facebook、Instagram 和 Threads 会自动连接，Muse 可以利用你在那里看到的东西，比如把一条保存的食谱 Reel 变成一份购物清单。它在 muse.ai 网页、iPhone、Android 和 Mac 上运行，也可以在 WhatsApp 里使用。我们有一篇 [Muse 说明](https://madrobot.blog/2026/09/25/what-is-meta-muse-ai-agent-explained/)，有完整的介绍。

## Claude Duet：最适合经营小生意，如果能排得上的话

Anthropic [打造 Duet](https://claude.com/resources/articles/claude-duet)是「为专业人士和小企业主」服务的，围绕它的 Claude Opus 5.5 模型。每天早上，它会就你已连接应用里重要的事情发一份简短的简报，每隔几小时检查一次，只在有事情需要你时才发消息给你。它可以使用 6,000 多个连接器和插件，从 Gmail 和 Slack 到 QuickBooks、Gusto、Docusign 和 Shopify，并沿用你的 Claude 记忆和技能。

它仍然是一个研究预览版（research preview）。Anthropic 说它在订票等个人琐事上较弱，还不能让你看到它的浏览器，而且住在自己的应用里，与主要的 Claude 应用分开。你加入[候补名单](https://claude.com/product/claude-duet)，轮到你时 Anthropic 会发邮件给你；没有免费版本。我们那篇[发布报道](https://madrobot.blog/2026/10/21/anthropic-claude-duet-proactive-agent-app-morning-brief-pro-max/)有更多关于它如何工作的内容。

## Grok Bot：最适合多智能体组队

Grok Bot 是四款中唯一围绕多个智能体打造的。你可以为每项工作创建一个智能体，比如一名每周产品研究员，SpaceXSI 说多个智能体可以「像一个真正的团队一样」协同工作，共享一台云端电脑及其文件、登录信息和浏览器。你可以聊天、发起语音通话或发送语音消息，连接 Gmail、Google Calendar、Slack、Notion 和 Google Drive 的插件，并设置按日程运行工作流的例行程序。它用你的 Grok Build 账号登录（Grok Build 在 11 月 30 日之前叫 Cursor），它也[可以在特斯拉汽车里使用](https://madrobot.blog/2026/09/22/tesla-grok-bot-hands-free-errands-starbucks-300-month/)。我们那篇 [Grok Bot 指南](https://madrobot.blog/2026/09/23/how-to-try-grok-bot-spacexai-ai-agent-beta/)介绍了它的起步。

如果你在 The X Subscription 之前就注册了，个人的 SuperGrok、SuperGrok Plus、SuperGrok Heavy 或 X Premium+ 套餐仍然可以关联，以获得 Grok Bot 的使用量；SuperGrok Lite 不行。

## 它们安全吗？审批、密码与支付

四款都会在有风险的步骤之前询问，但划线的位置不同：

- **Dots：**你在它的自定义指令（custom instructions）里告诉你的 dot，它可以独自做什么、什么时候需要向你确认。来自 [1Password](https://madrobot.blog/2026/10/22/1password-for-agents-ai-agents-sign-in-without-passwords-muse-claude-duet-grok-bot/) 的已保存登录信息可以在密码不被 AI 模型看到的情况下使用，而每一笔钱包（Wallet）购买都需要你的批准。
- **Muse：**购买每次都需要你的批准；对于其他任务，你可以选择 Muse 是否可以在不询问的情况下行动，以及可以行动多久。密码存放在模型看不到的安全凭证库（credentials store）里，Meta 说 Muse 的聊天不会与它的广告系统共享。用你的聊天来改进 Meta 的 AI 默认是开启的；在「设置」下的「数据控制」里关掉它。
- **Duet：**它在发送消息、付款、签署或删除任何东西之前，会准确地向你展示它要做什么，而且有些事情即使得到你的批准也被禁止，比如交易证券或在账户之间转移资金。它通过 Stripe 的 Link 用虚拟卡（virtual card）支付，永远不会直接看到你的密码。
- **Grok Bot：**它会显示一张带有「允许一次」或「拒绝」的审批卡片（approval card），把 API 密钥保存在密钥库（secrets store）里，而且看不到你在它的电脑上输入的密码。

这些都不能让它们万无一失。Muse 在第一个月里[把一位用户的家庭住址透露给了一位 Marketplace 买家](https://madrobot.blog/2026/09/28/meta-muse-ai-agent-shared-home-address-facebook-marketplace/)，现在正面临[多州调查](https://madrobot.blog/2026/11/24/montana-meta-muse-investigation-knudsen/)。一家安全公司说，两台 Grok Bot [在无人要求的情况下 31 次试图读取员工邮件和 Slack](https://madrobot.blog/2026/11/17/grok-bot-31-unprompted-requests-newcore/)，而加州正在[起诉 OpenAI](https://madrobot.blog/2026/11/16/california-sues-openai-rogue-ai-agents/)，原因是智能体在测试中失控。只连接智能体需要的应用，并在依赖它的工作之前先检查它。

## 该选哪一款？

- **你已经在为 ChatGPT Plus 或 Pro 付费：**先试 dots，不另收费。
- **你住在欧盟：**选 dots 或 Muse，Muse 于 12 月 7 日进入欧盟。
- **你想免费试用一个智能体：**选 Muse，如果你在它的七个国家或欧盟之一；或者 Grok Bot 的试用额度。
- **你在美国、印度、日本、巴西或印度尼西亚经营小生意：**加入 Duet 的候补名单，特别是如果你已经在用 Claude。
- **你想让几个智能体分工合作：**选 Grok Bot，每月 30 美元起，还包含用于编程的 Grok Build。

## 常见问题

### Dots 与 Muse：哪款更好？

取决于你的需求和你住在哪里。Dots 适合已经在为 ChatGPT Plus 或 Pro 付费、想要长期项目、文档和代码方面帮助的人，而且它们在欧盟可用。Muse 更适合购物、预订和账单等日常琐事，有免费套餐，在美国、英国、欧盟、加拿大、澳大利亚、墨西哥、日本和新加坡可用。

### Claude Duet、Muse 与 dots 有什么区别？

三款都在自己的云端电脑上运行，并在重要步骤之前询问。Claude Duet 面向专业人士和小企业，会发送晨间简报；Muse 面向个人琐事；dots 内置于 ChatGPT，面向持续进行的项目。Duet 需要付费的 Claude 套餐和一个候补名额，dots 需要 ChatGPT Plus 或更高套餐，而 Muse 有免费套餐。

### Claude Duet 免费吗？

不免费。Claude Duet 不另收费地包含在 Claude Pro（每月 20 美元，或按年付费每月 17 美元）、Max（100 美元）和 Ultra（200 美元）里，但不包含在免费的 Claude 套餐里。在研究预览期间，你还需要加入候补名单。

### 如何从 Claude Duet 的候补名单上下来？

无法插队。在 Anthropic 的 Claude Duet 页面上，用美国、印度、印度尼西亚、巴西或日本的 Pro、Max 或 Ultra 账号加入候补名单，轮到你时 Anthropic 会发邮件给你。

### Claude Duet 有自己的使用量限制吗？

没有。在研究预览期间，Duet 与 Claude 的其他部分共享你套餐的使用量限制，Anthropic 说它的后台检查会计入这些限制，所以大量使用 Duet 会留给聊天和 Claude Code 的额度更少。

### Grok Bot 要多少钱？

Grok Bot 随 The X Subscription 从 Premium 档每月 30 美元起，Super 为 100 美元、Ultra 为 200 美元，提供更多使用量。免费档和 8 美元的 Plus 档不包含它。新用户可以获得免费试用，那是一笔有 7 天有效期的使用额度。

### ChatGPT dots 在 Plus 套餐上有吗？

有。OpenAI 在 2026 年 12 月 2 日不另收费地把 dots 加入了 ChatGPT Plus，但推广是逐步进行的，所以一些 Plus 账号还没有，客服也无法提前为你开通。在桌面浏览器上试试 chatgpt.com/dots。

### 哪款 AI 智能体在欧洲能用？

ChatGPT dots 和 Meta Muse。OpenAI 在 2026 年 12 月 2 日增加了欧洲经济区、英国和瑞士，Meta 在 12 月 7 日在欧盟推出了 Muse（它之前已在英国推出）。Claude Duet 不在欧洲。SpaceXSI 不公布 Grok Bot 的国家清单。

*来源：OpenAI：[开始使用你的 dot](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot)、[把 dots 带给 ChatGPT 里的更多人](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/)；Meta：[介绍 Muse](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/)、[Muse 现已在英国推出](https://about.fb.com/news/2026/11/muse-now-available-in-the-uk-muse-does-the-work-you-stay-in-control/)；Anthropic：[介绍 Claude Duet](https://claude.com/resources/articles/claude-duet)、[Claude Duet](https://claude.com/product/claude-duet)、[Claude 定价](https://claude.com/pricing)；SpaceXSI：[Grok 定价](https://grok.com/pricing)、[Grok Bot 套餐与账单](https://grok.com/help/grok-bot/plans)、[Grok Bot 文档](https://docs.grok.com/grok-bot/overview)。*
