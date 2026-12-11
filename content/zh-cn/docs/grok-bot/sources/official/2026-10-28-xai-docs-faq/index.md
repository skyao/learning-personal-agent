---
title: "文档（docs.x.ai）：常见问题"
linkTitle: "docs.x.ai：常见问题"
date: 2026-10-28
originalTitle: "Frequently asked questions"
sourceUrl: "https://docs.x.ai/grok-bot/faq"
altUrls: ["https://docs.grok.com/grok-bot/faq"]
author: "未署名"
publisher: "SpaceXSI（Grok Bot 文档，docs.grok.com）"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-10
updatedAt: 2026-12-10
dateNote: "文档不标发布日期；日期取页面结构化数据中的最后修改时间（2026-10-28T00:00:00Z）；2026-11-28 发现原文更新：Shared Bots 改称 Team Bots；新增 Grok Business 席位用量按席位许可（SuperGrok 或 Heavy）计、席位移除即失去访问；Grok 账号已关联他处时联系支持；语言数改为各 38 种；2026-12-10 发现原文更新：全文 Cursor 品牌改称 Grok Build（账号、旧套餐、计费、删除账号连带删除 Grok Build 账号）；删去 Plans and billing 与 Link SuperGrok 两个帮助页链接；模型与数据链接改指 security/data-and-privacy 子页"
tags: [开放与价格, 模型, 设备]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：Grok Bot 有两套官方文档：cursor.com 上的一套已在 2026-11-05 收入，这一页属于 docs.x.ai 上的另一套（SpaceXSI Docs）。直接下载站点提供的 Markdown 版本，去掉了文首的分组标签。旧笔记 learning-ai-agent 引用过这一页，2026-11-06 复核后收入。cursor.com 帮助页「套餐」「模型」与这页部分重合，订阅与试用的规则只在这页集中出现。原文全文存于本目录的 original.md，网站上不显示，已翻译。2026-12-10 发现原文更新，已按 docs.grok.com 的 Markdown 版本覆盖原文存档，删去旧译文，已重新翻译。

**内容摘要**：Grok Bot 包含在 X 订阅的 Premium、Super、Ultra 中（Plus 和免费版不含），旧 Grok Build 的 Pro、Pro+、Ultra、Teams 套餐也包含；可以关联 SuperGrok 或 X Premium+ 账号使用，Grok Business 席位用量按席位许可（**SuperGrok** 或 **SuperGrok Heavy**）计，管理员移除席位后访问即结束。周额度用完后，旧 Grok Build 套餐可开按需计费，X 订阅用预付额度和 Auto Top-up。试用给一笔用量额度和 7 天期限，不会自动转为付费，App Store 的试用则由苹果管理并会转为付费订阅。模型由系统自动选择，不显示也不能选，可能是第一方模型，也可能是子处理方名单中的第三方模型。桌面端支持 macOS、Windows、Linux，手机端要求 iOS 18 以上或 Android 9 以上，桌面和手机应用各有 38 种语言；删除账号即删除 Grok Build 账号，数据在 30 天内清除。

**保留理由**：集中说明了 Grok Bot 经 X 订阅和旧 Grok Build 套餐两条路线收费的规则，以及「模型不可选、可能用第三方模型」的官方表述。

---

常见问题

## Grok Bot 与 AI 助手有什么不同？

Bot 可以使用一台持久的云端电脑、已连接的工具、网站和文件来完成工作，而不只是回答问题。它们可以在后台继续工作，保留特定角色的上下文，并与其他 Bot 协同。

## Grok Bot 与 Grok 应用是同一个吗？

不是。Grok（SpaceXSI 的聊天应用）与 Grok Bot 是两个不同的应用。Grok 应用中的付费墙或 **每周 SuperGrok 限额（Weekly SuperGrok Limit）** 与 Grok Bot 无关。Grok Bot 使用你的 Grok Build 账号登录。见[登录](https://docs.grok.com/grok-bot/get-started#2-sign-in)。

## 我在哪里与 Grok Bot 交谈？

在 macOS、Windows 或 Linux 上使用 Grok Bot 桌面应用，或在 iOS 或 Android 上使用配套应用。同样的 Bot 和对话会在你已登录的设备之间同步。你也可以在 [X Chat](https://docs.grok.com/grok-bot/chat-and-collaboration#chat-in-x-chat) 中与你的 Bot 聊天，在 X 上[标记 @bot](https://docs.grok.com/grok-bot/tag-on-x) 把一篇帖子交给你的 Bot，以及在 Slack 中与一个 [Team Bot](https://docs.grok.com/grok-bot/create-a-team-bot#add-it-to-slack) 交谈。

## 我的笔记本电脑合上后，Grok Bot 还会继续工作吗？

会。Bot 的工作在云端电脑上运行。关闭应用、笔记本电脑或手机不会停止后台轮次或例行程序（routine）。

## Bot 使用我自己的电脑吗？

Bot 在它们自己的云端电脑上工作。只有在你允许时，Bot 才会在你的桌面上运行命令。该设置位于**设置 → 电脑 → 你的电脑（Settings → Computer → Your computer）**下，标为**在本计算机上执行（Execution on this computer）**。如果那里尚未列出任何桌面，同一页面会显示**在本地计算机上执行（Execution on local computer）**。默认情况下，它每次都会询问你。见[在你的桌面上运行命令](https://docs.grok.com/grok-bot/settings-and-notifications#run-commands-on-your-desktop)。

## 我的 Bot 共用一台电脑吗？

是的。你账号上的每个 Bot 都使用一台持久的云端电脑。它们共享这台电脑的文件、浏览器会话和登录信息，以便交接工作。

这台电脑按用户分配，不按 Bot 分配。不要把不同的 Bot 用作安全边界。

## 多个 Bot 可以同时工作吗？

可以。Bot 可以并行推理、使用连接器（connector）、处理文件并协同。每个 Bot 在共享电脑上都有自己的屏幕。一个 Bot 一次可以在其屏幕上运行一个电脑操作任务。

## Bot 会记住什么？

Bot 可以保留稳定的偏好、角色上下文和以往工作的摘要。它的对话和学到的角色与其他 Bot 分开，但关于你的少数事实，例如你的姓名和时区，由你的所有 Bot 共享。共享文件、浏览器会话、群组消息和直接交接也可以在它们之间传递上下文。要查看 Bot 记住了什么，问它：「你记得关于我的什么？」见 [Bot 记住什么](https://docs.grok.com/grok-bot/bots#what-a-bot-remembers)。

对于重要决定，让 Bot 核查当前来源，而不是依赖记忆。

## Grok Bot 可以使用任何网站吗？

Grok Bot 可以使用许多基于浏览器的工具，包括没有专用连接器的服务。网站仍可能阻止自动化、要求重新登录、呈现 CAPTCHA，或要求人工确认。Bot 应把这些步骤交给你，而不是绕过它们。

有些网站会阻止来自云端电脑的流量。发生这种情况时，Bot 会把该步骤交给你，你可以自己在 Bot 的电脑上登录。你也可以在**设置 → 电脑**的**你的电脑**下开启**通过本计算机路由流量（Route traffic through this computer）**，让网站看到你自己的连接。如果网站改为超时或显示连接错误，见[网站超时或无法连接](https://docs.grok.com/grok-bot/troubleshooting#a-website-times-out-or-wont-connect)。

有连接器可用时使用连接器，以获得更结构化、更可靠的集成。

## 哪些操作需要我的批准？

答案取决于工具、操作的风险，以及——在强制执行开启时——你的自动审查（Auto-review）规则。敏感或有重大后果的操作可能停下来等待批准。Bot 使用来自 [Vault](https://docs.grok.com/grok-bot/vault)、已连接的密码管理器或安全表单（Secure Form）的登录信息登录，而看不到这些值；单点登录、通行密钥、CAPTCHA 和类似的仅限人工的步骤使用电脑接管。

告诉每个 Bot 它的长期边界并让它记住，并为发送、发布、删除、购买或更改生产系统等操作添加范围狭窄的**先询问（Ask first）**规则。

来自在没有你参与的情况下开始的工作的批准，例如例行程序或来自另一个 Bot 的消息，会在约 30 分钟后过期。你所在的聊天中的批准会等待你。见[批准已过期或被阻止](https://docs.grok.com/grok-bot/troubleshooting#an-approval-expired-or-is-blocked)。

## 我可以选择模型吗？

不能。Grok Bot 为每个任务选择模型，没有模型选择器。对于每个任务，它使用最有可能带来最佳结果的后端模型。那可以是 SpaceXSI 的第一方模型，也可以是[子处理方名单](https://trust.cursor.com/subprocessors)上某个提供方的第三方模型，而且选择可能因请求而异。用户不能被路由到某个特定模型，也不能被路由避开某个特定模型。

Grok Bot 不显示某个请求背后的模型。你的用量和支出视图把这项活动记录为 Grok Bot 用量，而不是按提供方或模型名称记录。把任务路由到 Opus 5.5 不会改变你每 token 的成本；你使用用量的速度取决于你给 Grok Bot 的工作类型，以及每个任务需要多少努力。

你的团队的[模型允许名单或阻止名单](https://docs.grok.com/build/agents-window/enterprise/model-and-integration-management#model-access-control)不适用于 Grok Bot。设有模型允许名单的团队在[为团队启用 Grok Bot](https://docs.grok.com/grok-bot/teams-and-enterprises#enabling-grok-bot-for-your-team)时会看到这条通知。只有子处理方名单上的提供方才能处理你的数据，模型集合会随时间变化。见[模型与数据](https://docs.grok.com/grok-bot/security/data-and-privacy)。

## Grok Bot 如何处理数据与隐私？

Grok Bot 使用 Grok Build 的身份验证和账号数据设置。退出训练遵循你的账号和隐私设置。

Grok Bot 需要云端数据存储，因此不支持旧版隐私模式（Legacy Privacy Mode）。你的所有 Bot 都可以访问分配给你账号的同一台云端电脑。完整边界以及当前安全信息的链接，见[批准、安全与隐私](https://docs.grok.com/grok-bot/approvals-security-and-privacy)。

## 我需要单独的 Grok Bot 订阅吗？

不需要。Grok Bot 包含在 The X Subscription 的 **Premium**、**Super** 和 **Ultra** 中，也包含在旧版 Grok Build 的 **Pro**、**Pro+**、**Ultra** 和自助式 **Teams** 中。在旧版账号上，你还可以关联个人的 **SuperGrok**、**SuperGrok Plus**、**SuperGrok Heavy** 或 **X Premium+** 账号，或使用在自助式 **Grok Business** 套餐上获分配席位的 Grok 账号登录。在 Enterprise 上，询问你的客户团队。

## Grok Bot 费用多少？

可用性和计费取决于账号和套餐。在新客户开始使用的 The X Subscription 上，Grok Bot 包含在 Premium、Super 和 Ultra 中，适用于个人和团队席位；Plus 和 Free 不包含它。在那里，Grok Bot 从与 Grok Build 和 Grok 应用相同的每周用量池中取用，预付额度覆盖超出用量池的用量。Super 和 Ultra 包含的每周用量池比 Premium 大。在 [grok.com/dashboard](https://grok.com/dashboard) 的**用量（Usage）**下查看用量。

在旧版 Grok Build 套餐上，Grok Bot 包含在每个付费个人套餐和 Teams 中，你可以关联个人的 SuperGrok、SuperGrok Plus、SuperGrok Heavy 或 X Premium+ 订阅。**Pro** 包含每周用量，**Pro+** 包含充裕的每周用量，**Ultra** 包含最高的每周用量。当**每周用量限额（Weekly usage limit）**用完时，如果按需用量已开启，额外用量会作为**按需用量（On-demand usage）**继续，通过 Grok Build 计费。Grok Bot 用量在你的 Grok Build 账号上计量，而不是在 Grok 或 X 上，macOS 和 iOS 共享同一用量。

见 [The X Subscription 上的 Grok Bot](https://docs.grok.com/x-subscription/grok-bot)。Enterprise 客户应联系其客户团队。

## 我可以关联哪些 Grok 套餐？

个人的 **SuperGrok**、**SuperGrok Plus**、**SuperGrok Heavy** 和 **X Premium+**。**SuperGrok Lite** 和 **Grok Enterprise** 不能关联。如果你在自助式 **Grok Business** 套餐上有席位，不要从套餐页面关联。退出登录，然后使用持有该席位的 Grok 账号以**使用 Grok 登录（Sign in with Grok）**重新登录。Grok Bot 用量与你席位上的许可相符：**SuperGrok** 许可获得 SuperGrok 用量，**SuperGrok Heavy** 许可获得 SuperGrok Heavy 用量。如果管理员移除你的席位，来自该席位的 Grok Bot 访问即结束。在 The X Subscription 上没有什么需要关联：Grok Bot 从你套餐共享的每周用量池中取用。

如果你看到 Grok 账号已关联到另一个 Grok Build 账号的错误，或在使用正确的 Grok 账号登录后仍没有访问权，[联系支持](https://docs.grok.com/grok-bot/troubleshooting#before-contacting-support)，并提供你的 Grok Build 账号邮箱和 Grok 账号邮箱。

## 我看不到关联 Grok 账号。

**关联 Grok 账号（Link Grok Account）**位于 [**Grok Bot 入门（Get Started with Grok Bot）**](https://cursor.com/bot/onboarding)页面，以及手机的付费墙页面上。如果你已经有访问权，打开**设置 → 用量与计费（Settings → Usage & billing）**，在**管理套餐（Manage plan）**下查看**通过 Grok 获取访问权（Get access with Grok）**。它只在关联会提高你的用量时出现。

## 我把 SuperGrok 关联到了错误的 Grok Build 账号。可以取消关联吗？

不能。关联是永久的，你不能自己移动它。[联系支持](https://docs.grok.com/grok-bot/troubleshooting#before-contacting-support)，并提供获得关联的账号和应该获得关联的账号。关联是一种用量授予，不是 Grok Build 套餐，因此它不会更改或取消任一账号上的套餐。

## Grok Build 套餐和 SuperGrok 会叠加吗？

不会。在旧版账号上，Grok Bot 使用授予更多每周用量的那一个。旧版 **Pro**、**SuperGrok** 和 **X Premium+** 是同一等级，**Pro+** 与 **SuperGrok Plus** 相当，**Ultra** 与 **SuperGrok Heavy** 相当。Grok Business 席位的工作方式与 SuperGrok 关联相同。要获得更多用量，升到更高等级或开启按需用量。两个订阅各自继续计费；购买一个不会取消另一个。

如果你在关联后升级 SuperGrok，留出最多 24 小时让**每周用量限额**移到新等级。你不需要再次关联。

## 为什么我的 SuperGrok 限额与我的 Grok Bot 用量不一致？

它们是两个产品的两个独立计量。Grok Bot 用量位于你的 Grok Build 账号上。在 Grok Bot 的**设置 → 用量与计费**中查看它，而不是在 Grok 应用中。

## 每周用量用完后，我如何停止收费？

在 The X Subscription 上，保持 Auto Top-up 关闭，或在 [grok.com/dashboard/billing](https://grok.com/dashboard/billing) 的**额外用量额度（Additional usage credits）**下设置每月额外用量限额。在旧版 Grok Build 套餐上，关闭按需用量或设置上限：在 Grok Bot 中打开**设置 → 用量与计费 → 按需每月限额（Settings → Usage & billing → On-demand monthly limit）**，或在网页上前往你的[仪表板](https://grok.com/dashboard)，在**支出（Spending）**下设置**每月限额（Monthly Limit）**。上限不会在运行中途停止 Bot，因此正在运行的任务可能略微超出它。如果按需用量关闭，Grok Bot 会在每周用量用完时停止，并在每周用量重置时恢复。

## 有免费试用吗？

有些账号可以在付款前试用 Grok Bot：当访问页面提供**开始试用（Start trial）**时，选择它。试用是一笔用量额度，还有 7 天期限。它永远不会转为付费套餐。额度按你的 agent 做了多少工作扣减，以 agent 步骤和 token 计量，而不是按你发送的消息数，因此从小处开始、把任务范围定窄，并在运行大型或长时间作业前在套餐页面查看你的用量。一个大任务可能用完全部额度，已用额度不会恢复。

**取消试用（Cancel Trial）**出现在免费套餐账号上。取消不收费。在免费套餐上，你可以在桌面端的**设置 → 用量与计费**或 iPhone 和 Android 上的**设置 → 用量（Settings → Usage）**中用**取消试用**提前结束它。那会移除任何剩余的试用额度，你不能再次开始试用。在付费套餐或 Teams 席位上，试用会自行结束。

在 iOS 应用中开始的 App Store 免费试用不同：它由 Apple 运营，除非你先取消，否则会转为付费的 Apple 订阅。见[管理或取消手机订阅](https://docs.grok.com/grok-bot/mobile#manage-or-cancel-a-phone-subscription)。

## Grok Bot 的退款如何运作？

Grok Bot 没有单独的订阅，因此没有单独的退款途径。在 The X Subscription 上，退款遵循[发票与退款](https://docs.grok.com/x-subscription/invoices-and-refunds)，你已经花掉的预付额度不可退款。在旧版 Grok Build 套餐上，订阅退款遵循[退款](https://docs.grok.com/x-subscription/invoices-and-refunds)政策；Grok Bot 已经消耗的按需用量和带用量的周期中途降级不可退款。Apple 或 Google 处理商店购买的退款。SuperGrok 和 X Premium+ 由 SpaceXSI 或 X 计费，而不是 Grok Build；SuperGrok 见 [Grok 常见问题](https://docs.grok.com/grok/faq#can-i-get-a-refund-for-my-grok-or-supergrok-subscription)，X Premium+ 请联系 X。

## Grok Bot 可供团队和企业使用吗？

可以。在自助式 Grok Build Teams 套餐上，每个成员都在其账号上获得 Grok Bot，无需 Premium 席位或管理员请求，在旧版 Teams 套餐上按需用量默认开启。在 The X Subscription 的团队上，每个付费席位（Premium、Super 或 Ultra）都包含它。在 Grok Build Enterprise 上，管理员为团队启用 Grok Bot；联系你的客户团队。基于请求的 Teams 套餐和 Enterprise 席位不接受个人 SuperGrok 关联。见[面向团队和企业的 Grok Bot](https://docs.grok.com/grok-bot/teams-and-enterprises)。

## 我可以更改账号上的邮箱吗？

不能。你的账号邮箱不能更改。要使用不同的邮箱，创建一个新账号。见[更改你的邮箱地址](https://docs.grok.com/build/agents-window/help/account-and-billing/change-email)。

## 我可以口述或与 Bot 交谈吗？

可以。在桌面端，按 `Cmd/Ctrl+D` 或选择**开始语音输入（Start voice input）**，向输入框口述。在 iPhone 和 Android 上，用**开始听写（Start dictation）**口述。**开始语音聊天（Start voice chat）**在桌面端、iPhone 和 Android 上开始实时对话。Bot 还可以发送一段你可以在对话记录中播放的**语音备忘（voice memo）**。

## 桌面应用有哪些键盘快捷键？

见[键盘快捷键](https://docs.grok.com/grok-bot/chat-and-collaboration#keyboard-shortcuts)。听写使用 `Cmd/Ctrl+D`。设置使用 `Cmd/Ctrl+,`。**开始语音聊天**是一个按钮，没有按键绑定。

## 我可以更改应用语言吗？

可以。在桌面端，打开**设置**，前往**通用（General）**，在**外观（Appearance）**下选择**语言（Language）**。**跟随系统（Follow system）**使用你电脑的语言。在 iPhone 和 Android 上，打开**设置**并选择**语言**；**系统（System）**使用你手机的语言。桌面端和手机应用各有 38 种语言。

语言会更改应用的菜单和消息。新 Bot 会用该语言给你写信，除非你用另一种语言给它们写信。语音聊天有自己的**语言**设置。

## 我可以使用多个账号吗？

在桌面端，打开账号菜单并选择**切换账号（Switch account）**或**添加账号（Add account）**。设置列出同样的账号；非活动行包含**移除（Remove）**。在 iPhone 和 Android 上，打开**设置**，在**切换账号（Switch Account）**下选择一个账号切换到它，或选择**添加账号（Add Account）**。滑动非活动账号将其移除。

## 支持哪些平台？

* Apple silicon 和 Intel 上的 macOS
* x64 和 Arm64 上的 Windows
* x64 和 Arm64 上的 Linux，以 `.deb` 包、`.rpm` 包或 AppImage 形式提供
* iOS 18 或更高版本上的 iPhone
* Android 9 或更高版本

iOS 应用还可以在 iPadOS 18 或更高版本的 iPad 上运行。从 [Grok Bot 仪表板](https://grok.com/dashboard/grok-bot)获取桌面应用。

## 技能与例行程序有什么区别？

**技能（skill）**描述如何执行一项任务。**例行程序（routine）**把一个工作流分配给一个 Bot，并告诉它何时运行——按计划运行，或在受支持的地方，在某个事件之后运行。

在把技能变成例行程序之前，先在真实的一次性任务上测试它。

## 我可以向 Bot 演示我如何做一项任务吗？

当**教授一项任务（Teach a task）**可用时，从电脑视图录制一个浏览器工作流。Bot 会把演示变成一份草稿技能，你可以查看和测试。推出可能是渐进的，录制限于十分钟。

## 我可以与别人共享一个 Bot 吗？

可以。打开 Bot 的详情，选择**共享（Share）**，然后选择**创建副本（Create a copy）**。当 Bot 发布模板时，选择**发布（Publish）**，然后选择**复制链接（Copy link）**。任何拥有链接的人都可以在 [x.ai](https://x.ai) 上预览它，并把副本添加到自己的账号。他们不会获得你的电脑、登录信息或对话历史。如果你的团队限制模板共享，应用不会提供**创建副本**。

链接会暴露 Bot 的配置。在共享之前，去除秘密和任何机密内容。添加 Team Bot 即接受[第三方 bot 条款](https://x.ai/legal/bot-sharing-terms)。见[共享 Bot](https://docs.grok.com/grok-bot/bots#share-a-bot)。

要给团队一个他们都与之交谈的 Bot，而不是每人自定义一份副本，发布一个 [Team Bot](https://docs.grok.com/grok-bot/team-bots)。

## 删除 Bot 会发生什么？

删除会从 Grok Bot 中移除 Bot 的活动档案、对话和例行程序。由于 Bot 共享一台电脑，该电脑上的文件和登录信息可能保留。后端保留遵循 Grok Build 的条款。如果你以后可能需要它的工作，改为隐藏 Bot。

## 我如何删除我的 Grok Bot 账号？

Grok Bot 使用你的 Grok Build 账号，因此删除一个会删除两个。删除是自助式的且永久的。退出 Grok Bot 或卸载应用会让账号保留，而且没有办法在不删除 Grok Build 账号的情况下删除 Grok Bot。

* **在 iPhone 或 Android 上：**点按你的账号头像打开**设置**，点按你的账号，然后点按**删除账号（Delete Account）**并确认。在打开的浏览器页面中登录，输入 **Delete**，再次确认。
* **在桌面端或网页上：**如果你的订阅处于活动状态，先取消它。然后前往你的[仪表板](https://grok.com/dashboard)，打开**设置**，在**更多（More）**中找到**删除账号**，选择**删除（Delete）**并确认。桌面端 Grok Bot 可以让你退出登录，但它不删除账号。

删除会移除你的 Grok Build 账号和 Grok Bot 访问权；Grok Bot 的 agent、聊天、电脑和已连接应用；以及 Grok Build 的聊天历史和设置。所有数据在 30 天内移除。你自己电脑上的文件留在那里。App Store 或 Google Play 订阅、已关联的 SuperGrok 订阅和已关联的 X Premium+ 订阅是分开的：如果你不再想要它，分别向 Apple、Google、Grok 或 X 取消。

在[网页](https://cursor.com)上，**删除账号**出现在个人账号上。如果你使用 Teams 或 Enterprise 席位，询问团队管理员或[联系支持](https://docs.grok.com/grok-bot/troubleshooting#before-contacting-support)。
