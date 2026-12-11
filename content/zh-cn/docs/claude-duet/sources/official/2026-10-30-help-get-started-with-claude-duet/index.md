---
title: "Claude Duet 入门"
linkTitle: "帮助：入门"
date: 2026-10-30
originalTitle: "Get started with Claude Duet"
sourceUrl: "https://support.claude.com/en/articles/17631495-get-started-with-claude-duet"
altUrls: ["https://support.claude.com/zh-CN/articles/17631495-开始使用-claude-duet"]
author: "未署名"
publisher: "Anthropic"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-10
updatedAt: 2026-12-10
dateNote: "帮助文档不标发布日期；日期取页面结构化数据中的最后修改时间（2026-10-30T17:08:13Z）；2026-11-10 发现原文更新，按新版覆盖原文存档：每个新用户的额度重置次数改为按套餐区分（Pro 三次，Max 与 Ultra 一次），有效期改到 2026-12-15，另说明 Claude Duet 中不提供 Personal Finance；旧译文对应 11-05 版，已移除，2026-11-10 按新版重新翻译；2026-11-28 发现原文更新（结构化数据 dateModified 为 2026-11-26T19:10:50Z），按新版覆盖原文存档：开放地区由美国扩大到美国、印度、印度尼西亚、巴西和日本，邀请可来自候补名单或现有 Claude Duet 用户，「暂不支持」只剩 Enterprise（不再提 Team），删去「Microsoft 365 暂不可用」一句；旧译文对应 11-10 版，已移除，已重新翻译；2026-12-10 发现原文更新：退出研究预览后的大改：开放改为 Pro、Max、Ultra、Team 共 153 个国家（按付费套餐账单国家判定，EEA、英国、瑞士除外），删去候补名单流程，新增 Team 12 月 17 日开启与组织管理、与项目/Claude Code/Cowork 协同、审批卡与长期规则、接管云端浏览器时 Claude 可见内容、暂停后台工作、删除个人与组织数据、Link/Shop Pay 购买一节和 153 国名单；模型改为 Pro 与 Team Standard 固定 Opus 5.5、Max/Ultra 与多数 Team Premium 可切 Fable 5.2 或选努力程度，后台主动工作只计每周限额不计五小时限额，额度重置改为研究预览期已发放者可用、未用 2026-12-15 过期（结构化数据 dateModified 2026-12-10T19:23:25Z）"
tags: [开放与价格, 持续执行, 记忆与上下文, 安全]
products: [claude-duet]
---

{{< source-info >}}

**收录说明**：直接下载。原文全文存于本目录的 original.md，网站上不显示。**2026-12-10 发现原文更新**：退出研究预览后的大改（开放范围、Team 管理、与 Claude Code 协同、审批与长期规则、浏览器接管可见性、暂停与删除数据、153 国名单等，详见 dateNote）；已按新版覆盖 original.md，旧译文移除，已重新翻译。

**内容摘要**：帮助中心的入门文档，覆盖使用条件、工作方式、获取应用、Team 管理、连接应用、与项目/Claude Code/Cowork 协同、局限、价格与用量、隐私安全与审批、浏览器接管、暂停与删除数据、Link/Shop Pay 购买和开放国家名单。使用条件为 Pro、Max、Ultra 或 Team 套餐（Team 还须组织已开启）和 153 个支持国家之一的 Claude 账号（按付费套餐账单国家判定，EEA、英国、瑞士除外），Enterprise 可申请私有 beta；Team 于 2026-12-17 自动开启，所有者可提前开启或保持关闭，并可决定 Duet 能否使用成员各自的聊天、项目、Claude Code 会话和 Cowork 任务。它每隔几小时检查已连接应用、早上发简报，任务统一在 Tasks 标签页，可搜索过去聊天，并可启动 Claude Code 会话或给项目发更新，设计为给会话、任务或项目发消息前先问、除非选择始终允许，本机机会话可能先要求把聊天限定于受信任设备。局限包括：Pro 与 Team Standard 不能选模型（固定 Opus 5.5），Max、Ultra 与多数 Team Premium 可切 Claude Fable 5.2 或选努力程度（消耗限额更快）；按间隔检查可能错过紧急事项；部分连接器如 Slack 功能受限；不提供 Personal Finance；证券交易、账户间转账、访问他人账户等即使批准也不允许。价格为包含在套餐内不另收费，后台主动工作（晨报、检查）计入每周限额但不计五小时限额，达到限额时晨报与检查暂停、例行程序等仅在开启用量额度时继续，研究预览期已发放的额度重置未用者于 2026-12-15 过期。审批方面，决策卡附推荐，可选 Allow once 或设长期规则，小改动可不问，例行程序不会总是先问但 auto mode 检查重要操作，付款即使在例行程序或有规则时也设计为先问；接管云端浏览器期间 Claude 不观看，交回后它能读页面上未提交的内容并使用已保存的登录等站点数据，浏览器会尝试隐藏其识别出的密码、卡号等字段但可能漏检。

**保留理由**：列出了发布文中没有的具体限制（模型选择按套餐区分、后台工作计入每周而非五小时限额、浏览器交回后的可见性）和 Team 管理、删除数据等规则，是 Claude Duet 当前能力边界的官方依据。

---

**[Claude Duet](https://claude.com/product/claude-duet)** 是一款应用，你像给一个人发消息那样给 Claude 发消息，Claude 可以在你提出要求之前就开始工作。输入或说出你需要什么，它就在你已连接的应用中开始工作。它会在需要你提供什么时让你知道，并设计为在重要操作（例如发送电子邮件或付款）之前先询问。本文说明 Claude Duet 做什么、谁可以获得访问权、如何获取应用，以及它还不能做什么。

Claude Duet 在受支持国家的 Pro、Max、Ultra 和 Team 套餐上可用。Enterprise 套餐可以通过联系其客户团队或联系**[我们的销售团队](https://claude.com/contact-sales)**来申请私有 beta 访问权。Claude Duet 使用你的 Claude 账号设置和你的套餐用量限额。

## 谁可以获得访问权

要使用 Claude Duet，你需要：

- Pro、Max、Ultra 或 Team 套餐。在 Team 套餐上，Claude Duet 还必须为你的组织开启。
- 受支持国家的一个 Claude 账号。Claude Duet 在 153 个国家可用。你能否使用 Claude Duet 取决于你的付费套餐在哪个国家计费。完整名单见下文**[你可以在哪里访问 Claude Duet](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet#h_8bf29e2380)**。

## 你为什么可能还没有访问权

- 你使用 Free 套餐。Claude Duet 需要付费套餐。
- 你的付费套餐在英国、瑞士或 EEA 计费。我们正在努力把 Claude Duet 带到这些地区。
- 你使用 Enterprise 套餐。你的组织可以向**[我们的销售团队](https://claude.com/contact-sales)**申请私有 beta 访问权。
- 你使用 Team 套餐，而 Claude Duet 尚未为你的组织开启。请一位所有者开启它。

## Claude Duet 如何工作

Claude Duet 在你的 Claude 账号上运行，因此你在 Claude 中设置的记忆、技能和连接器从你的第一条消息起就在那里。它在云端自己的电脑上工作，因此可以在你关闭应用后继续工作。

- **像给一个人发消息那样给它发消息。**输入一条消息或录制一条语音消息。你的主对话串留在一个地方，因此 Claude Duet 会从你上次停下的地方继续。你也可以为不同主题开始单独的频道，它们共享同一记忆。
- **以一份简报开始一天。**每天早上，它发送一份简报，其中有你一天的摘要和你的首要优先事项。它也可以开始最初的步骤，例如起草回复供你查看。在一天中，它每隔几小时检查你已连接的应用，推进工作，并跟进已经沉寂的对话串。
- **把较大的工作交给它。**描述你需要什么，它会弄清楚使用哪些应用以及这项工作需要多少努力。对于较大的项目，你会获得可以查看和编辑的文件，例如研究报告、财务模型、幻灯片或仪表板。完成的工作出现在 **Make** 标签页中。
- **添加插件。**Claude Duet 支持插件，例如小企业插件，并可以建议适合你工作的插件。
- **使用没有连接器的网站。**对于没有连接器的网站，Claude Duet 使用它在云端的自己的浏览器。你可以接管浏览器，自己完成一个步骤。
- **设置提醒和例行程序。**让 Claude Duet 提醒你某件事，或按计划重复一项任务，例如「每周五下午 3 点，列出我本周承诺了什么。」

## 请求示例

- 「清理我收件箱里我不需要读的任何东西。」
- 「查看 Stripe 上未付的发票，并起草提醒邮件供我批准。」
- 「在我下午 2 点的会议之前，汇总一份关于这家公司的简报。」

## 跟踪任务

**Tasks** 标签页是你与 Claude Duet 共享的待办事项列表。你的活动任务、你保存待以后处理的任务和你的历史记录都在一个地方，需要你输入的任务会被突出显示。添加一项任务或接受一项建议的任务，Claude Duet 会立即开始处理它。当一项任务完成或需要你做决定时，Claude Duet 会在你的主对话串中发布消息。

## 获取应用

1. 前往 **[Claude Duet 产品页](https://claude.com/product/claude-duet)**，获取 iPhone、Android 或 Mac 应用。你也可以在网页上的 **[claude.ai/duet](https://claude.ai/duet)** 使用 Claude Duet。在 Mac 上，见**[为 Mac 安装和使用 Claude Duet](https://support.claude.com/en/articles/18942477)**。
2. 使用你的 Claude 账号登录。
3. 连接你的电子邮件、日历和你每天使用的其他应用。你已经连接到 Claude 的应用会带过来。
4. 告诉 Claude Duet 你需要什么，或询问它可以帮助你做什么。

## 在 Team 套餐上管理 Claude Duet

Claude Duet 于 2026 年 12 月 17 日为受支持国家的 Team 套餐开启。在此之前，所有者可以提前开启它或保持关闭。

1. 前往**组织设置 > 产品 > Claude Duet（Organization settings > Products > Claude Duet）**。
2. 选择「立即启用（Enable now）」立即开启 Claude Duet，或选择「保持禁用（Keep disabled）」在 12 月 17 日之后保持关闭。

如果所有者没有做出选择，Claude Duet 会于 12 月 17 日为你的组织开启。有些组织，例如关闭了网络出口或开启了受信任设备的组织，不会自动开启。所有者可以随时在设置中更改这一点。他们还可以选择 Claude Duet 是否可以处理每个用户自己的聊天、项目、Claude Code 会话和 Cowork 任务。

## 连接你的应用

Claude Duet 与你在 Claude 中连接的应用一起工作，例如 Gmail、Google Calendar、Google Drive、Slack、QuickBooks、HubSpot、Docusign 和 Calendly。你可以在 Claude 设置中管理访问权。

每个连接都由你自己开始，你可以随时断开任何应用。断开一个应用会从那时起停止 Claude Duet 访问它，但它已经读取的信息可以留在你的聊天、任务和记忆中。你可以重置 Claude 记住的内容。

了解更多关于**[使用连接器](https://support.claude.com/en/articles/11176164)**的信息。

## 合作伙伴集成

Claude Duet 还与少数合作伙伴服务一起工作：

- **Stripe：**查看你的 Stripe 账号上未付的发票，并起草提醒邮件供你批准。这使用 **[Stripe 连接器](https://claude.com/marketplace/connectors/stripe)**，它与 Link 分开。
- **Link：**使用 Link（Stripe 的数字钱包）为你批准的购买付款。了解更多关于**[如何将 Stripe 的 Link 与 Claude Duet 一起使用](https://support.claude.com/en/articles/17666484)**的信息。
- **Shop Pay：**使用 Shop Pay（Shopify 的钱包）为你批准的购买付款。了解更多关于**[如何将 Shop Pay 与 Claude Duet 一起使用](https://support.claude.com/en/articles/17666489)**的信息。

Claude Duet 设计为在每次购买之前询问，每次购买使用一张一次性卡，该卡只能使用一次，最高可达你批准的金额。Link 和 Shop Pay 目前只在 Claude Duet 中可用，适用于美国的 Pro、Max 和 Ultra 套餐。你在 Claude Duet 中连接它们，而不是在连接器目录中。

## 搜索你过去的聊天

Claude Duet 可以搜索你过去的聊天，以拾取早期工作的上下文，这样你就不必重复自己。它搜索你的 Claude Duet 聊天和你在 Claude 中的聊天。当你删除一段聊天时，它会从搜索中移除。

这使用与 Claude 相同的**[搜索和引用聊天](https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context#h_a11816bb20)**设置。要停止 Claude Duet 搜索你过去的聊天，在**设置 > 你的 Claude（Settings > Your Claude）**中关闭**搜索和引用聊天（Search and reference chats）**（或在旧版设置布局中，在**设置 > 记忆（Settings > Memory）**中）。

## 与项目、Claude Code 和 Cowork 一起工作

Claude Duet 可以处理你的项目、Claude Code 会话和 Cowork 任务。例如，你可以让它启动一个 Claude Code 会话，或在项目中发布一条更新。它设计为在给会话、任务或项目发消息之前先询问，除非你选择始终允许它。对于你电脑上的会话，它可能先要求你把聊天限定于你的受信任设备。它不能给经典项目发消息。

要选择它可以读取和处理什么，前往**更改 Claude 的访问权（Change Claude's access）**：

- **网页：**设置 > 通用（Settings > General）
- **iPhone 和 Android：**设置（Settings）
- **Mac：**设置 > 连接 > 其他 Claude 应用（Settings > Connections > Other Claude apps）

## 局限

请记住这些限制：

- 在 Pro 套餐和 Team Standard 席位上，你不能选择模型。Claude Duet 在 Claude Opus 5.5 上运行，并决定一项工作需要多少努力。在 Max 和 Ultra 套餐以及大多数 Team Premium 席位上，你可以在**设置**中切换到 Claude Fable 5.2 或选择努力程度。Fable 和更高程度会更快地使用你的限额。
- 它按设定的间隔检查你的账号，因此可能不会立即看到紧急事项。
- 你可以选择它看到哪些项目。它看不到你电脑上的文件，但你附加、放入或用 Mac 应用打开的文件除外。Mac 应用还可以使用应用并读取你允许的文件夹。在 Team 和 Enterprise 套餐上，所有者必须先开启这一点。
- 它不给其他人打电话或发送短信。经你批准，它可以从你已连接的账号发送电子邮件。
- 有些操作即使经你批准也不允许，例如交易证券、在账号之间转移资金，或访问他人的账号。
- 有些连接器，例如 Slack，在 Claude Duet 中功能受限。
- Claude Duet 中不提供 Personal Finance。

Claude Duet 也可能犯错，例如误读对话串或误判什么是紧急的。在确认之前，查看草稿和批准请求。

## 价格与用量限额

**价格。**Claude Duet 在 Pro、Max、Ultra 和 Team 套餐上可用，不另收费。

**用量限额。**Claude Duet 使用与你套餐其余部分相同的用量限额，包括任何五小时会话限额和你的每周限额。

- 主动的后台工作，例如晨报和检查，计入你的每周限额，但不计入你的五小时限额。由于 Claude Duet 在你离开时继续工作，与仅聊天相比，你可能更早达到每周限额。
- 较大的工作，例如构建财务模型或幻灯片，使用更多。Claude Fable 5.2 和更高的努力程度也是如此，在提供它们的套餐上。
- 当你达到用量限额时，晨报和检查会暂停，直到你的限额重置。其他工作，包括例行程序，仅在用量额度开启时继续。在 Team 套餐上，管理员还可以让晨报和检查使用用量额度。
- 要少用一些，关闭晨报或检查，让 Claude Duet 停止一项你不再需要的例行程序，或在设置中暂停所有主动的后台工作。你可以随时重新开启它。
- 了解更多关于**[用量限额](https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work#h_673be3815f)**的信息。

**限额重置。**如果我们在研究预览期间为你的账号添加了限额重置，你可以在网页上的 **[设置 > 用量（Settings > Usage）](https://claude.ai/settings/usage)** 或 Claude Desktop 中使用它们。每一次都会重新填满你的五小时会话限额和每周限额。未使用的限额重置于 2026 年 12 月 15 日过期。了解更多关于**[限额重置](https://support.claude.com/en/articles/17007452-what-is-a-limit-reset)**的信息。

## 隐私、安全与控制

Claude Duet 设计为向你展示它即将做什么，并在重要操作（例如发送电子邮件或付款）之前等待你的批准。如果你不能立即批准，Claude Duet 会完成任务的其他部分，并稍后把批准带回来给你。当它给你一个数字或一份摘要时，如果它认为该信息会有帮助，它会告诉你它来自哪封电子邮件、文件或电子表格。

Claude Duet 读取其他人写的内容，例如电子邮件和网页，该内容可能包含意在误导它的指令。这称为*提示注入（prompt injection）*。Claude Duet 构建为把它读取的内容当作信息，并按你的要求行动，但没有防御是完美的，这是它设计为在有重大后果的操作之前等待你批准的原因之一。

当网站要求密码时，你在你设备上的单独表单中输入它。表单直接把它发送到浏览器，浏览器设计为让它远离你与 Claude Duet 的聊天。如果网站要求人工检查，Claude Duet 会询问你如何继续，你可以接管或取消。

## 选择 Claude Duet 何时先询问

当 Claude Duet 需要你做决定时，它会显示一张附有其建议的卡片。选择「允许一次（Allow once）」批准单个操作。你也可以通过告诉 Claude Duet 一次它可以在不询问的情况下采取哪些步骤，来设置一条长期规则。要更改规则，告诉 Claude Duet，或前往**设置 > 规则（Settings > Rules）**或**规则与指令（Rules and instructions）**。它仍设计为在采取风险较高的操作之前请求批准。

Claude Duet 可能在不询问的情况下做出小改动，例如保存一封电子邮件草稿，或添加一个没有客人的日历事件。例行程序自行运行，因此它们不会总是先询问，但自动模式（auto mode）会检查重要操作。Claude Duet 设计为在付款之前询问，即使在例行程序中或你已经设置了规则时也是如此。

## 当你接管云端浏览器时 Claude 可以看到什么

当 Claude 要求你时，或当它在某个网站上打开时，你可以接管 Claude Duet 的浏览器。然后你可以输入、点击，或自己完成一个步骤。当你处于控制中时，Claude 不在观看。

当你交回它的云端浏览器的控制权时，Claude 会从你停下的地方继续。它可以读取页面上的内容，包括你输入但没有提交的任何内容，它可以使用你在控制期间保存的 cookie 和站点数据，例如登录、购物车和草稿。浏览器会尝试隐藏它识别为密码、卡号、安全码和一次性代码的字段，但网站构建这些字段的方式不同，因此它可能无法捕获每一个。

如果你不交回，浏览器窗口设计为在 Claude 继续之前关闭，这样 Claude 就看不到你离开时的页面。你没有提交的任何内容都会丢失，除非网站保存了它。Cookie 和已保存的站点数据，例如登录、购物车和草稿，留在云端浏览器中，Claude 可以使用它们。

要限制 Claude 看到的内容，在交回它的云端浏览器之前，确保：

- 自己完成或取消任何购买、订阅或协议，并提交或清除保存敏感详情（密码、付款信息、身份证件号码）的表单。
- 退出你不希望 Claude 继续使用的任何账号。

当 Claude 只需要你登录时，使用安全登录提示，而不是接管。你在那里输入的内容发送到网站，而不是进入你的聊天。

## 暂停后台工作

在 Claude Duet 设置中，选择「暂停所有计划任务（Pause all scheduled tasks）」。这会停止计划任务、检查和晨报，并保留你的数据。

## 删除你的数据

要删除你的 Claude Duet 数据：

1. 打开 Claude Duet 并前往：

   1. **网页：**设置 > 账号 > 关闭 Claude Duet（Settings > Account > Turn off Claude Duet）
   2. **iPhone 和 Android：**设置 > 关闭 Claude Duet（Settings > Turn off Claude Duet）
   3. **Mac：**设置 > 隐私与数据（Settings > Privacy and data）
2. 选择「删除数据（Delete data）」（或在 Mac 上选择「删除 Claude Duet 数据（Delete Claude Duet Data）」）。
3. 保持应用或页面打开，直到删除完成。
4. 如果你在多个组织中使用 Claude Duet，在每个组织中重复这些步骤。

如果你已经暂停所有计划任务，跳过「关闭 Claude Duet」。

你的 Claude Duet 计划任务停止，但项目中的计划任务继续运行。1Password、Link 和 Shop Pay 被断开。如果你再次使用 Claude Duet，它可以重新设置自己，并可能给你发送检查消息。

你的其他连接器和保存到你 Claude 账号的记忆不会被删除。有些工件和文件可能被保留。

如果你不再有 Claude Duet 的访问权，前往 claude.ai 上的**设置 > 隐私（Settings > Privacy）**。如果你在那里看不到该选项，**[联系支持](https://support.claude.com/en/articles/9015913)**。

## 删除你组织的数据

在 Team 套餐上，所有者可以删除其组织的 Claude Duet 数据，尽管有些受监管的组织没有这个选项。要删除数据：

1. 为你的组织关闭 Claude Duet。
2. 前往**组织设置 > 数据与隐私（Organization settings > Data and privacy）**。
3. 在**删除 Claude Duet 数据（Delete Claude Duet data）**旁，选择「删除数据」。
4. 输入你组织的名称。对话框列出保留的内容。

删除在七天后开始且无法撤销，你需要让 Claude Duet 保持关闭 30 天。要取消删除，在我们电子邮件中的日期之前，**[联系支持](https://support.claude.com/en/articles/9015913)**并提供请求 ID。

## 使用 Link 和 Shop Pay 购买

在哪里获得购买方面的帮助取决于问题：

- **订单状态、配送、退货或产品退款：**联系你购买的商店。
- **Link 收费或 Link 账号问题：**在 Link 应用中选择「获取帮助（Get help）」，或访问 **[Link 支持](https://support.link.com/topics/link-agent-wallet)**。
- **Shop Pay 收费或 Shop Pay 账号问题：**联系 **[Shop 支持](https://help.shop.app/en/shop/report-issue/contact-the-shop-support-team)**。
- **Claude Duet 选择了与你意图不同的产品、商店或选项：**联系我们。了解更多关于**[如何获得支持](https://support.claude.com/en/articles/9015913-how-to-get-support)**的信息。

## 发送反馈

你可以直接从聊天发送反馈或报告任何问题。告诉 Claude Duet 发生了什么，它会把你的报告转交给我们的团队。

## 你可以在哪里访问 Claude Duet

你可以在以下地点访问 Claude Duet：

- 阿尔巴尼亚
- 阿尔及利亚
- 安道尔
- 安哥拉
- 安提瓜和巴布达
- 阿根廷
- 亚美尼亚
- 澳大利亚
- 阿塞拜疆
- 巴哈马
- 巴林
- 孟加拉国
- 巴巴多斯
- 伯利兹
- 贝宁
- 不丹
- 玻利维亚
- 波斯尼亚和黑塞哥维那
- 博茨瓦纳
- 巴西
- 文莱
- 布基纳法索
- 布隆迪
- 佛得角
- 柬埔寨
- 喀麦隆
- 加拿大
- 中非共和国
- 乍得
- 智利
- 哥伦比亚
- 科摩罗
- 刚果（布拉柴维尔）
- 刚果民主共和国（DRC）
- 哥斯达黎加
- 科特迪瓦
- 吉布提
- 多米尼克
- 多米尼加共和国
- 厄瓜多尔
- 埃及
- 萨尔瓦多
- 赤道几内亚
- 厄立特里亚
- 斯威士兰
- 埃塞俄比亚
- 斐济
- 加蓬
- 冈比亚
- 格鲁吉亚
- 加纳
- 格林纳达
- 危地马拉
- 几内亚
- 几内亚比绍
- 圭亚那
- 海地
- 洪都拉斯
- 印度
- 印度尼西亚
- 伊拉克
- 以色列
- 牙买加
- 日本
- 约旦
- 哈萨克斯坦
- 肯尼亚
- 基里巴斯
- 科威特
- 吉尔吉斯斯坦
- 老挝
- 黎巴嫩
- 莱索托
- 利比里亚
- 利比亚
- 马达加斯加
- 马拉维
- 马来西亚
- 马尔代夫
- 马里
- 马绍尔群岛
- 毛里塔尼亚
- 毛里求斯
- 墨西哥
- 密克罗尼西亚
- 摩尔多瓦
- 摩纳哥
- 蒙古
- 黑山
- 摩洛哥
- 莫桑比克
- 纳米比亚
- 瑙鲁
- 尼泊尔
- 新西兰
- 尼加拉瓜
- 尼日尔
- 尼日利亚
- 北马其顿
- 阿曼
- 巴基斯坦
- 帕劳
- 巴勒斯坦
- 巴拿马
- 巴布亚新几内亚
- 巴拉圭
- 秘鲁
- 菲律宾
- 卡塔尔
- 卢旺达
- 圣基茨和尼维斯
- 圣卢西亚
- 圣文森特和格林纳丁斯
- 萨摩亚
- 圣马力诺
- 圣多美和普林西比
- 沙特阿拉伯
- 塞内加尔
- 塞尔维亚
- 塞舌尔
- 塞拉利昂
- 新加坡
- 索马里
- 所罗门群岛
- 南非
- 韩国
- 南苏丹
- 斯里兰卡
- 苏丹
- 苏里南
- 台湾
- 塔吉克斯坦
- 坦桑尼亚
- 泰国
- 东帝汶
- 多哥
- 汤加
- 特立尼达和多巴哥
- 突尼斯
- 土耳其
- 土库曼斯坦
- 图瓦卢
- 乌干达
- 乌克兰（克里米亚、顿涅茨克、赫尔松、卢汉斯克和扎波罗热地区除外）
- 阿拉伯联合酋长国
- 美利坚合众国
- 乌拉圭
- 乌兹别克斯坦
- 瓦努阿图
- 梵蒂冈城
- 越南
- 赞比亚
- 津巴布韦
