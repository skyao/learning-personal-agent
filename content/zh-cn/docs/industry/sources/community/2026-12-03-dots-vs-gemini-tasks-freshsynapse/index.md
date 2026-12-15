---
title: "Dots 与 Gemini Tasks 对照：免费与 20 美元，真正的分界是欧洲"
linkTitle: "Dots 与 Tasks 对照"
date: 2026-12-03
originalTitle: "ChatGPT Dots vs Gemini Tasks: Google's Is Free, OpenAI's Costs $20 — Which Background Agent Actually Works?"
sourceUrl: "https://freshsynapse.com/articles/chatgpt-dots-vs-gemini-tasks-2026-12-03/"
author: "Muhammad Arshad"
publisher: "FreshSynapse"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-06
tags: [实测评测, 开放与价格]
products: [dots, gemini-spark]
---

{{< source-info >}}

**收录说明**：直接下载后用 extract.py 以 `.prose` 抽取；正文前的要点框（Key takeaways）在抽取结果中缺失，已按页面原文补入；文中被 Cloudflare 掩码的邮箱地址已按页面源码还原为 gemini@google.com；头图为通用配图，已本地化。文章为案头整理，作者在方法说明中写明未亲自运行过两款产品，对照依据为厂商自述与所引报道；价格与可用性核查于 2026 年 12 月 3 日，来源清单列出 7 个来源。2026-12-09 曾以「2026-12-03-chatgpt-dots-vs-gemini-tasks-freshsynapse」为目录重复收录同一篇（sourceUrl 相同，两次取文只差头图位置、作者行与邮箱混淆处理），2026-12-15 合并到本页，删去重复页，引用改指本页（2026-12-15 处理资料页问题时注）。

**内容摘要**：FreshSynapse 于 2026 年 12 月 3 日对照 Dots 与 Gemini Tasks 两款后台智能体：12 月 2 日同一天，OpenAI 把 Dots 下放到每月 20 美元的 ChatGPT Plus，Google 则把 Tasks 改为 190 个国家和地区免费。文章按价格、覆盖地区、模型、同时运行任务数、上下文窗口、应用接入、代登录、代付费、代打电话、短信与邮箱等 15 项作对照表：Dots 可经密码管理器代登录、美国 Plus 用户可用 Wallet 代付费，Tasks 则明确提示不要在任务中输入密码与支付信息；Tasks 同时最多运行 15 个任务，免费档上下文窗口 3.2 万 token。文章指出真正的分界是地域：Tasks 在欧洲经济区、英国、瑞士与尼日利亚完全不可用，哪怕付费也不行，而 Dots 同日首次进入欧洲；190 与 184 两个国家数出入也在文中说明为口径差异。

**保留理由**：这是 12 月 2 日两家同日扩围后的首篇双产品对照，价格与可用性核查于 12 月 3 日，并首次在库内系统记录 Tasks 的 15 任务上限、免费档 3.2 万 token 上下文窗口与欧洲四地区排除等细节。

---

![智能手机屏幕特写，深色背景上显示彩色应用图标](images/img-01-b1fe81.jpg)

*图片：Hippopx（公共领域）。示意图片。*

**要点**

- 2026 年 12 月 2 日，两款后台智能体在同一天扩围：ChatGPT Dots 向每月 20 美元的 Plus 订阅用户开放，Gemini Tasks 则在 190 个国家和地区免费开放。
- Gemini Tasks 在欧洲经济区、英国、瑞士和尼日利亚仍然不可用——即使是付费套餐也不行——而 Dots 则首次进入欧洲。
- 在价格与欧洲以外地区的覆盖上，Tasks 胜出；对欧洲用户以及需要智能体代为登录账户或花钱的用户，Dots 胜出。

**简述。**2026 年 12 月 2 日，两家最大的 AI 公司在同一天做出了相同的举动——方向却相反。OpenAI 把其后台智能体 Dots 推向更低价位：它现在包含在每月 20 美元的 ChatGPT Plus 中，而 9 月下旬推出时仅面向每月 100 美元的 Pro 订阅用户。Google 则把其后台智能体 Gemini Tasks 改为免费：它现在在 190 个国家和地区无需任何订阅即可使用，而自 11 月 17 日以来仅在 6 个国家提供。标题上的对比是免费对 20 美元。真正的故事是地域。Gemini Tasks 在欧洲经济区、英国、瑞士和尼日利亚仍然完全不可用——即使是那里的付费订阅用户也无法使用——而 Dots 则首次进入欧洲。对欧洲读者来说，免费的智能体是你用不上的那一个，20 美元的智能体是刚刚到来的那一个。本对照为两者定价、标明各自可用的地区，并检验在你不看着的时候它们各自真正能做什么。

**什么是后台智能体。**两款产品是同一个想法：一个在你关闭聊天后仍继续工作的 AI。你交给它一项任务——留意降价、清理你的新闻通讯、跟踪航班、调研一次购买——它在后台自己的电脑上独立工作，然后把结果带回来，或者请你做决定。这与聊天机器人不同，聊天机器人只在你提问时才回答。我们关于[什么是 AI 智能体](/articles/what-is-an-ai-agent/)的指南用通俗的语言解释了这一模式。Dots 和 Tasks 都在自己的虚拟电脑上运行：OpenAI 称每个 Dot 都有自己的云电脑，Google 称每个 Task 都在专属于你账户的硬件隔离虚拟机中运行。两者都会记住你之前对话中的上下文。问题不在于这个想法是否行得通——而在于你实际能用哪个版本、它能触及什么、要花多少钱。

**12 月 2 日发生了什么变化。**Dots 于 2026 年 9 月下旬面向 Pro 和 Business Premium 用户推出，11 月 19 日起对部分 Plus 订阅用户进行有限测试。12 月 2 日，OpenAI 将其推广至全球所有 ChatGPT Plus 订阅用户，在每月 20 美元的 Plus 订阅之外不另收费，并首次在欧洲经济区、英国和瑞士开放。推广是逐步进行的，因此可能不会立即出现在每个 Plus 账户上。OpenAI 还把 Dots 推广至其商业套餐和高级套餐，并表示 Enterprise 客户可在 2027 年 1 月 13 日之前免费试用 Dots，次日开始计费。同一公告还新增了用于监控运行中任务的活动视图、密码管理器登录和面向美国 Plus 订阅用户的 Wallet 购买功能。专用的 Dot 邮箱地址和实时会议参与功能仍即将推出。

Gemini Tasks 的历史则不同。Google 最初在 2026 年 5 月的 I/O 大会上以 Gemini Spark 之名宣布它，随后于 11 月 17 日以 Tasks 之名推出，在 6 个国家免费——美国、印度、加拿大、澳大利亚、日本和韩国——在其他地方则需要 Google AI Pro 或 Ultra 订阅。我们关于[那次六国上线的报道](/articles/gemini-tasks-free-six-countries-2026-11-18/)中有最初的限制。12 月 2 日，Google 完全取消了订阅要求：根据 Google Gemini 账号当天的公告，Tasks 现在在 190 个国家和地区免费提供，Google 自己的帮助页面现在也称，Tasks 在 Gemini Apps 支持的所有地区都可用，欧洲经济区、尼日利亚、瑞士和英国除外，未提及任何套餐。这是一次真正的扩围，也是一次有意的排除：被排除的四个地区与 11 月 17 日被排除的相同，而且无论付多少钱仍然被排除。

**如实处理数字出入。**有一个小的数字冲突值得直言。Google 的账号称是 190 个国家和地区。领导 Gemini 应用的 Josh Woodward 发帖称 Tasks 覆盖了「184 个更多国家」，并称「从 6 个增加到 184 个国家/地区」。这两个数字描述的是同一次扩围，相差 6 个——很可能是国家与地区之间的计数差异，或是公告与实际上线之间的差异。我们以 Google 的 190 作为标题数字，并在此注明 Woodward 的 184，因为隐瞒我们注意到的出入比解释它更糟。

**正面对照：对照表。**以下是决定购买的对照，集中在一处。

|  | ChatGPT Dots | Gemini Tasks |
| --- | --- | --- |
| **价格** | 包含在 ChatGPT Plus 中，每用户每月 20 美元；Pro（每月 100 美元）、Business 和 Enterprise 套餐也有 | 免费——在可用地区无需订阅 |
| **可用地区** | 全球，包括首次进入欧洲经济区、英国和瑞士；向 Plus 的推广是逐步进行的 | 190 个国家和地区，但不包括欧洲经济区、英国、瑞士或尼日利亚——即使是付费套餐也不行 |
| **底层模型** | OpenAI 的 GPT-6 Astra 系列 | Gemini 4 Hydrogen |
| **专属电脑** | 有——每个 Dot 都有自己的云电脑 | 有——每个 Task 都在每个账户专属的硬件隔离虚拟机中运行 |
| **同时运行的任务数** | 无已公布的上限；Plus 与 Pro 之间的每日用量上限不同（数字未公布） | 一次最多运行 15 个任务 |
| **上下文窗口（免费/最便宜档）** | 适用 ChatGPT Plus 的限制；Dots 的工作计入现有用量限制 | 免费档为 32,000 token；AI Pro 为 100 万 token |
| **可用的应用** | 10,000 多个插件，包括 Slack、Gmail、Google Drive、Figma、OpenTable、Atlassian 和 Instacart | Google 的应用与服务，以及网页任务；插件目录是 Google 自有的生态系统 |
| **能替你登录吗？** | 能——通过 1Password 等密码管理器 | 不能——Google 的帮助页面警告不要在 Task 中输入密码或支付信息 |
| **能花钱吗？** | 能——面向美国 Plus 订阅用户的 Wallet 购买；Google Pay 结账是仅限美国的 Tasks 功能 | 有限——Task 内的 Google Pay 结账仅限美国，仅限英文 |
| **能给商家打电话吗？** | 未宣布 | 能——但目前仅限美国 |
| **能给你发短信吗？** | 给 Dots 发短信仅限美国、加拿大和墨西哥的部分 Pro 用户 | 通过 Google Messages 或 iMessage 给 Gemini 发短信需要经过验证的美国电话号码 |
| **专属邮箱地址** | 即将推出 | 将邮件转发至 gemini@google.com 即可启动一个 Task——仅限美国，仅限英文 |
| **需要的账户** | 付费 ChatGPT 套餐（Plus 及以上） | 个人 Google 账号，年满 18 岁，开启 Gemini History；工作与学校账号目前无法使用 |

**价格：免费并非处处免费。**价格对比是最简单的部分，也是最容易误导的部分。Gemini Tasks 的费用是 0 美元，对世界上大多数地方来说这就是全部：任何拥有个人 Google 账号的人都可以打开 Gemini 应用，从 Chat 切换到 Task，描述一项任务，然后让它完成。ChatGPT Dots 每月花费 20 美元，因为它捆绑在 ChatGPT Plus 中，没有更便宜的获得方式——OpenAI 没有表示过会把 Dots 带给免费账户。一年下来，Dots 是 240 美元，Tasks 是 0 美元。但价格只在产品存在的地方才重要。在欧洲经济区、英国、瑞士和尼日利亚，Tasks 的费用是 0 美元，因为它在任何价格下都不存在，而欧洲人能买到的两款后台智能体中唯一的一款是每月 20 美元的 Dots。免费对 20 美元的框架是真实的，它也是一张地图：它把世界分成 Google 的智能体免费的 190 个国家，以及 OpenAI 的 20 美元智能体是唯一选择的四个地区。

**可用地区：欧洲问题。**这是本文对我们的读者而言最重要的部分，值得毫不含糊地说明。Google 的 Tasks 帮助页面原话写道，Tasks 在 Gemini Apps 支持的所有地区都可用，欧洲经济区、尼日利亚、瑞士和英国除外。它没有提到任何能在那里解锁 Tasks 的套餐，因此即使是付费购买 Google AI Pro 或 Ultra 的欧洲人仍然无法使用。何时改变没有日期，Google 也没有给出理由。相比之下，Dots 现在首次在欧洲经济区、英国和瑞士可用，这是 12 月 2 日扩围的一部分。OpenAI 自己的产品页面列出 Dots 适用于 Plus、Pro、Business 和 Enterprise 套餐，12 月 2 日的公告特别提到了欧洲扩围。向 Plus 的推广是逐步进行的，因此欧洲的 Plus 订阅用户可能需要等几天功能才会出现，但门已经打开了。如果你住在欧洲，对照并不接近：一个智能体在这里，另一个不在。如果你住在美国、印度、加拿大、澳大利亚、日本、韩国或 Tasks 免费的其他 184 多个国家中的任何一个，选择是真正开放的，本文的其余部分就是为你写的。

**各自在无人监督时真正能做什么。**这是两款智能体分歧最大的地方，也是营销语言需要翻译的地方。两者都能监控并汇报：Dots 可以留意页面或账户的更新与降价、收集客户反馈、起草邮件；Tasks 可以清理新闻通讯、留意机票价格、调研购买。两者都能跨应用工作：Dots 通过 10,000 多个插件，Tasks 通过 Google 自有的服务和网页。区别在于它们被允许替你做什么。Dots 可以使用你的密码管理器登录网站，美国 Plus 订阅用户可以让 Dots 通过 ChatGPT 的 Wallet 进行购买。这正是把研究助手变成真正智能体的两个动作——登录和花钱——OpenAI 已经同时推出了两者，并设有防护措施：Dots 在自己的云电脑上工作，可能影响你账户的操作会根据你的指示和安全要求经过自动审核，有些需要你的批准，更改密码则始终由你自己来。Gemini Tasks 在设计上更为谨慎。Google 称 Gemini 在点击「购买」之前会先征求意见，其帮助页面警告用户完全不要在 Task 中输入密码或支付信息。Tasks 可以替你给美国商家打电话，并用 Google Pay 在 Task 内结账，但这两项功能都仅限美国、仅限英文，电话功能需要经过验证的美国号码。实际上，Dots 是替你做事的智能体，Tasks 是为你准备好、等你批准的智能体。这是设计选择，不是缺陷——但在你能得到什么方面，这是一个真实的差别。

**限制、上限与细则。**两款智能体都有公告中没有大声宣扬的限制。Dots 对同时运行的任务数没有已公布的上限，但 Dot 在 ChatGPT 或 Codex 内的工作计入你现有的用量限制，OpenAI 的 Dots 负责人表示 Plus 与 Pro 之间的每日上限不同，但没有公布数字。Tasks 有一个硬性的、已公布的上限：一次运行 15 个任务，已有 15 个任务在运行时，定时 Task 不会启动。Tasks 的免费档上下文窗口为 32,000 token，而 AI Pro 为 100 万 token——31 倍的差距对长篇研究任务很重要，因为智能体一次只能在脑中容纳那么多长文档或长对话的内容。Tasks 还会每 5 小时刷新一次用量限制，直至每周上限。两款智能体在重要的方面都是实验性的：Google 的帮助页面称 Tasks 是实验性的，并警告 Gemini 可能会犯错，要求用户留意运行中的 Task，避免创建处理敏感信息的 Task。OpenAI 的 Dots 页面用不同的措辞说了大致相同的内容，并有针对恶意指令的内置保护。两款智能体都不应被交给你的银行登录信息、医疗记录，或交给一个出错会造成实际金钱损失的工作，而不经人工检查结果。

**移动体验。**两款智能体既存在于手机，也存在于桌面。Dots 正在向 Plus 和 Pro 用户推出新的移动体验，有专门的 Dots 标签页，并可将某个功能固定到标签栏；OpenAI 还于 11 月 19 日面向符合条件的 Pro 用户预览了重新设计的移动应用。Tasks 在 Gemini 移动应用、Mac 版 Gemini 应用和 gemini.google.com 上运行，推广到达你的账户后，Task 按钮会出现在 Chat 旁边。移动体验都不是决定性因素——两者都够用——但 Dots 的专用标签页是两者中完成度更高的一个，而 Tasks 的推广意味着有些用户还看不到 Task 按钮。

**谁该选哪一个。**如果你住在四个被排除地区之外，想要一个免费的后台智能体，任务是研究、监控和准备工作：留意价格、清理收件箱、跟踪日程、总结长文，那就选 Gemini Tasks。它不花钱，一次最多运行 15 个任务，32,000 token 的免费上下文窗口足以应付大多数日常任务。如果你住在欧洲、英国、瑞士或尼日利亚，那就选 ChatGPT Dots，因为它是两者中你唯一能用的一个——仅凭这一点就定了。即使在欧洲之外，如果你需要一个能替你登录服务、花钱的智能体，或者你已经为 ChatGPT Plus 付费、想用上已包含在订阅中的智能体，也选 Dots。诚实的结论是，抽象地看，两款智能体没有谁更好。Tasks 在欧洲以外的价格与覆盖上胜出；Dots 对欧洲用户以及需要它行动而非准备的用户胜出。12 月 2 日真正的赢家是这个品类本身：两款后台智能体在同一天突然向更多人开放。如果你从未用过，先从能用的免费那款开始——如果你因为住在欧洲而用不了，20 美元那款现在正在等你。

**结论。**对世界上大多数地方来说，Gemini Tasks 是首选：免费、能干，现在已在 190 个国家可用。对欧洲来说，ChatGPT Dots 是默认首选，而且是一个真正能干的默认选项——插件目录、密码管理器登录和 Wallet 购买是 Tasks 无法比拟的真实能力。对需要智能体在无人监督下完成交易的重度用户来说，无论住在哪里，Dots 都是首选。对其他所有人来说，正确的做法是先在小而可逆的任务上试试你能用的那一款，在把它托付给任何重要的事情之前先检查它的工作。如果你仍在智能体本身而非其智能体层之间做选择，我们关于 [ChatGPT 与 Claude 与 Gemini 的对照](/articles/chatgpt-vs-claude-vs-gemini/) 对这三款聊天机器人做了面对面的定价——智能体层只是决策的一部分。

**方法说明。**本文的价格与可用性已于 2026 年 12 月 3 日重新核查：ChatGPT Dots 依据 OpenAI 自己的产品页面（chatgpt.com/dots）和 TechCrunch 对 OpenAI 公告的 12 月 2 日报道；Gemini Tasks 依据 bytewider 12 月 3 日报道中引用的 Google 帮助页面和两处独立佐证，以及 Google 的限制页面数字。190 对 184 的数字出入已在正文中处理。Dots 向 Plus 的推广是逐步进行的，有些账户还不会有；Tasks 的推广同样会随时间到达各账户。我们没有亲自运行过任何一款智能体——能力对照依据的是厂商自己的描述和下文引用的报道，而非亲手测试。价格会变；在承诺之前请核查厂商信息。

## 来源

- OpenAI — Dots 产品页面（2026 年 12 月 3 日阅读）：<https://chatgpt.com/dots>
- TechCrunch — “OpenAI rolls out Dots agent to ChatGPT Plus”，2026 年 12 月 2 日（全文阅读）：<https://techcrunch.com/2026/12/02/openai-rolls-out-dots-agent-to-chatgpt-plus/>
- Engadget — “OpenAI brings its Dots personal agents to users of its $20 per month Plus tier”，2026 年 12 月 2 日：<https://www.engadget.com/2333031/openai-brings-its-dots-personal-agents-to-users-of-its-20-per-month-plus-tier/>
- 9to5Mac — “OpenAI just made ChatGPT Dots way more affordable while vastly expanding availability”，2026 年 12 月 2 日：<https://9to5mac.com/2026/12/02/openai-just-made-chatgpt-dots-way-more-affordable-while-vastly-expanding-availability/>
- bytewider — “Gemini Tasks Free in 190 Countries: Limits, India, UK”，2026 年 12 月 3 日（全文阅读）：<https://bytewider.com/news/gemini-tasks-free/>
- Tech Prolonged — “Google makes Gemini Tasks free in 190 countries and territories”，2026 年 12 月 3 日：<https://techprolonged.com/2026/12/google-makes-gemini-tasks-free-in-190-countries-and-territories/>
- NokiaPowerUser — “Google Expands Gemini Tasks to 190 Countries for Free: How It Works”，2026 年 12 月 3 日：<https://nokiapoweruser.com/google-expands-gemini-tasks-feature-190-countries-worldwide/>
