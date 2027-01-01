---
title: "文档（docs.x.ai）：对话与协作"
linkTitle: "docs.x.ai：对话与协作"
date: 2026-10-28
originalTitle: "Message and collaborate"
sourceUrl: "https://docs.grok.com/grok-bot/chat-and-collaboration"
author: "未署名"
publisher: "SpaceXSI（Grok Bot 文档，docs.x.ai）"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-31
updatedAt: 2026-12-30
dateNote: "文档不标发布日期；日期取页面结构化数据中的最后修改时间（2026-10-28T00:00:00Z）；2026-11-28 发现原文更新：Shared Bots 改称 Team Bots；新增：手机语音聊天被来电等打断即结束、邮件草稿可带 Bot 准备的文件、Shop with a Bot 购物卡片与下单卡、搜索面板的 Search older。2026-12-31 发现原文更新（sitemap lastmod 2026-12-30）：电话功能由「仅美国」改为「在一些国家可用，问你的 Bot 能打到哪里」，确认句删去 US businesses 的限定；Cursor 账号改称 Grok Build 账号，SpaceXSI 改称 SpaceX；Take over 卡片的 Connecting you／Transferred to you 说明删除；文档站已由 docs.x.ai 迁至 docs.grok.com，sourceUrl 随之更新"
tags: [功能更新, 安全]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：Grok Bot 官方文档页（现 docs.grok.com，原 docs.x.ai）。直接下载站点提供的 Markdown 版本，去掉了文首的分组标签。2026-12-31 原文更新后旧译文已删除，已重新翻译；原文全文存于本目录的 original.md，网站上不显示。

**内容摘要**：这页讲用户与 Bot 对话的各种方式：@ 提及、听写、语音通话（一次只能和一个 Bot 通话；手机应用 1.18 起，来电、FaceTime 或其他应用占用音频时语音聊天会结束，需重新点 **Start voice chat**）、Bot 发来的语音备忘。Bot 发邮件或 Slack 消息前默认先出草稿卡，需用户批准；Gmail 或 Outlook 草稿可带 Bot 准备的文件，文件在草稿后改动则不发送并重新弹出卡片；Bot 从自己邮箱主动发出的邮件（如例程发的）一律先成草稿。在 X Chat 里也能与 Bot 对话，前提是 X 的 Premium、Super 或 Ultra 订阅（Plus 不含），并把 Grok 账号连上 Grok Build 账号。电话功能由「仅美国」改为「在一些国家可用，问你的 Bot 能打到哪里」（2026 年 12 月 30 日版）。**Shop with a Bot** 让 Bot 回复商品卡片并发出含 **Ship to**、**Pay with**、**Total** 的订单卡，只有 Bot 的所有者能付款。群聊可放 2 到 6 个 Bot，群里不出现审批卡、密钥请求和邮件草稿，Bot 之间只传文本；每条 Bot 回复都计用量，没有禁止 Bot 互相发消息的开关。

**保留理由**：补充了草稿审批的默认规则、X Chat 入口的条件和群聊的限制，这些是 Grok Bot 对外通信控制的具体做法。

---

## 发消息与协作

Grok Bot 的设计理念是让你感觉像在给队友发消息。请求可以保持自然，但要把结果和决策边界说明确：Bot 可以改动什么，以及在哪里必须停下来等你。

## 给 Bot 发消息

从侧边栏打开一个 Bot，然后输入消息。你可以：

* 粘贴文本、链接和图片
* 附加本地文件
* 在编辑器（composer）中听写
* 开始语音聊天（voice chat）
* 播放 Bot 发来的语音备忘（voice memo）
* 按名称请求已保存的[技能](https://docs.grok.com/grok-bot/skills-routines-and-automations)
* 用 `@` 提及一个 Bot、群组、例程（routine）或应用
* 回复某条特定消息
* 对消息添加回应
* 在工作进行中再发送一条指令

对话记录会显示工具活动、计算机操作、创建的文件、问题、审批请求和语音备忘，与普通消息并列。

### 听写消息

语音输入（Voice typing）会把你说的话转成编辑器中的文字。你阅读、编辑，然后像发送其他消息一样发送，Bot 会以文字回复。

在桌面端，选择编辑器中的**开始语音输入**（Start voice input），或在提示词获得焦点时按 `Cmd/Ctrl+D`。你也可以在说话时按住这些按键。

在 iPhone 和 Android 上，使用编辑器中的**开始听写**（Start dictation）。开始语音聊天前请先停止听写。见 [Grok Bot for Mobile](https://docs.grok.com/grok-bot/mobile)。

### 播放语音备忘

Bot 可以在对话中用语音备忘回复。选择**播放语音备忘**（Play voice memo）收听，选择**暂停语音备忘**（Pause voice memo）停止，展开备忘可阅读文字稿。

### 开始语音聊天

语音聊天是与一个 Bot 进行的实时语音对话：Bot 会大声回答，并持续倾听，直到你挂断。语音聊天适用于桌面应用和手机应用。

1. 打开与该 Bot 的聊天，并让编辑器保持为空。
2. 选择编辑器中的波形按钮**开始语音聊天**（Start voice chat）。
3. 如果计算机或手机询问，允许访问麦克风。

通话在桌面端显示**正在连接…**（Connecting…），在手机上显示**正在呼叫…**（Calling…），随后 Bot 开始说话。**开始语音聊天**只在编辑器为空时显示；如果编辑器为空但仍看不到它，请更新 Grok Bot。通话进行中时，应用会显示**语音聊天**（Voice chat），桌面端的侧边栏可能显示**语音聊天进行中**（Voice chat in progress）。

通话期间，你可以**静音**（Mute）或**取消静音**（Unmute）麦克风、**挂断**（Hang up），或选择**显示文字稿**（Show transcript）跟读。在与自己的 Bot 通话时，**显示设置**（Show settings）可更改**声音**（Voice）、**速度**（Speed）和**语言**（Language）；**自动检测**（Auto-detect）会根据你说的话选择语言。通话进行时你可以打开其他聊天；在桌面端，选择**返回语音聊天**（Return to the voice chat）即可回到通话。同一时间只能进行一个语音聊天，因此开始另一个会询问**结束当前语音聊天？**（End the current voice chat?）；选择**结束并聊天**（End and Chat）切换。

语音聊天一次只能与一个 Bot 进行，不能在群聊中使用；请打开该 Bot 自己的聊天开始通话。在桌面端，你还可以在你自己与队友的 [Team Bot](https://docs.grok.com/grok-bot/team-bots) 的聊天中，与它进行语音聊天。

如果连接中断，Grok Bot 会先自行尝试重新连接，因此短暂中断通常无需你操作就能恢复。如果无法恢复，通话会以**语音聊天失败**（Voice chat failed）结束，通知可能显示**连接已断开**（Connection lost）、**无连接**（No connection）或**通话意外结束**（The call ended unexpectedly）。选择**关闭**（Dismiss），检查网络连接，然后再次选择**开始语音聊天**。

在手机应用（1.18 及更高版本，iPhone 和 Android）上，当有电话、FaceTime 或其他应用占用音频时，语音聊天会结束。这与选择**挂断**的效果相同，语音聊天不会自行恢复；结束后请再次选择**开始语音聊天**。Android 上的短暂打断（例如导航提示）只会暂停对话。

如果 Grok Bot 提示麦克风访问被拒绝，请在系统设置中允许它使用麦克风。如果提示未找到麦克风，请连接一个再试。要选择桌面应用使用的麦克风，打开**设置**（Settings），在**麦克风**（Microphone）下选择。

通话结束后，对话中会有一张**语音聊天**（Voice chat）卡片，其中显示通话时长；打开它可阅读完整文字稿。如果通话留下了待办工作，Bot 可能会在聊天中跟进后续步骤或结果。Grok Bot 可能会询问**这次通话怎么样？**（How was the call?）；选择**好**（Good）或**差**（Bad）发送反馈。

### 发送前审核草稿

当 Bot 为你准备电子邮件或 [Slack](https://x.ai/bot/plugin/674) 消息时，对话中可能会显示一份可编辑的草稿。审核收件人和正文，然后选择**发送**（Send），桌面端的 [Slack](https://x.ai/bot/plugin/674) 草稿则选择**发送消息**（Send message）。选择**丢弃**（Discard）放弃草稿。

[Gmail](https://x.ai/bot/plugin/45893410) 或 [Outlook](https://x.ai/bot/plugin/57302029) 草稿可以包含 Bot 准备的文件。卡片会列出这些文件，它们会随消息一起发送。如果文件在草稿准备好之后发生变化，则不会发送任何内容，卡片会再次打开供你审核。

默认情况下，Bot 会把要发出的消息先做成草稿供你审核。草稿卡片会显示**需要批准**（Needs approval）。如果你希望 Bot 不经准备草稿就直接发送，请在其中一份草稿上打开该菜单，选择**为此 Bot 禁用草稿**（Disable drafts for Bot）。之后 Bot 会直接发送，但仍受你的[自动审查](https://docs.grok.com/grok-bot/approvals-security-and-privacy#configure-auto-review)（Auto Review）设置约束。该选择仅适用于那个 Bot，且只有它的所有者能看到；群聊中不提供该选项。Bot 从其[自己的地址](https://docs.grok.com/grok-bot/computer-and-apps#give-your-bots-an-email-address)发出、且不是你通过聊天请求的邮件（例如例程发出的邮件），始终会作为草稿等待。要恢复草稿，请在草稿卡片上选择**需要批准**，或告诉 Bot。如果更改未能保存，卡片会显示 `Couldn't save. Try again.`；请选择**重试**（Retry）。

### 调整进行中的工作

当优先级变化时，发送一条新消息。你直接发来的消息优先于后台工作，并可改变当前轮次的方向。

当工作需要立即结束时，直接发送「现在停止」消息。这不会撤销 Bot 已经完成的操作。

### 在 X Chat 中聊天

你也可以在 X Chat 中与你的 Bot 聊天，入口包括 iOS 和 Android 上的 X 应用以及 x.com。它们就是你在 Grok Bot 应用中使用的同一个 Bot。X Chat 支持正在逐步推出，因此即使你的套餐包含该功能，它也可能尚未显示；此外它需要最新版本的 X 应用。

你需要一个包含 Grok Bot 的套餐。在 [The X Subscription](https://docs.grok.com/x-subscription/overview) 上，指的是 **Premium**、**Super** 或 **Ultra**；**Plus** 不包含 Grok Bot。包含 Grok Bot 的旧版 Grok Build 套餐，以及已关联的 SuperGrok 或 X Premium+ 账户，也同样可用。见 [The X Subscription 上的 Grok Bot](https://docs.grok.com/x-subscription/grok-bot)。

你的 Grok 账户还需要连接到 Grok Build 账户。从 X Chat 连接仅适用于个人账户。如果你的邮箱位于公司管理的域，该账户属于某个团队，或它属于[旧版按请求计费的套餐](https://docs.grok.com/build/agents-window/models-and-pricing#legacy-request-based-pricing)，则无法使用。如果已有 Grok Build 账户使用你的邮箱，你需要先同意才能连接。

| 正在发生的情况 | 要做什么 |
| --- | --- |
| 你的套餐不包含 Grok Bot | 在 The X Subscription 上选择 **Premium** 或更高档位。 |
| 你的 Grok Build 账户或其团队使用隐私模式（旧版）（Privacy Mode (Legacy)） | 将你的账户切换到 Privacy Mode。在团队中，由团队管理员更改团队的隐私设置。 |
| 你的账户属于旧版按请求计费的套餐 | 旧版按请求计费的套餐不提供 Grok Bot。 |
| 你的邮箱位于公司管理的域，或你的 Grok Build 账户属于某个团队 | 无法从 X Chat 连接。请改用 Grok Bot 应用中的 Grok Bot。 |
| 你的 Grok 账户邮箱尚未验证 | 在 Grok 上验证邮箱，然后重试。 |
| 多个 Grok Build 账户使用你的邮箱 | 用该邮箱地址[联系支持](https://docs.grok.com/grok-bot/troubleshooting)。 |
| 你的 Grok Bot 用量已用完 | 见 [Grok Bot 多少钱？](https://docs.grok.com/grok-bot/faq#how-much-does-grok-bot-cost) |
| 你的 Bot 没有出现在 X Chat 中 | 将 X 应用更新到最新版本，然后退出并重新打开。 |
| 你看到一个新的 Bot 而不是自己的 Bot，或点击自己的 Bot 时显示**出了点问题**（Something went wrong） | 你的 X 账户可能连接到了另一个 Grok 账户。请按下面的步骤操作。 |

X Chat 使用你的 X 账户所连接的 Grok 账户。如果你有多个 Grok 账户，它可能不是你与 Grok Bot 一起使用的那个，重试也没有用。要将你的 X 账户连接到你在 Grok Bot 中使用的 Grok 账户：

1. 在浏览器中，使用你在 Grok Bot 中使用的 Grok 账户登录 [accounts.x.ai](https://accounts.x.ai)。
2. 在同一浏览器中，使用你的 X 账户登录 [x.com](https://x.com)。
3. 打开 [x.com/i/jf/grok/entry](https://x.com/i/jf/grok/entry)。选择链接另一个账户，然后为你已登录的 Grok 账户允许访问。
4. 退出并重新打开 X 应用，或重新加载 x.com，然后再次打开你的 Bot。

如果该 Grok 账户已经连接到另一个 X 账户，这些步骤不会生效。如果这些情况都不符合，请带上你的 X 用户名和 Grok 账户邮箱[联系支持](https://docs.grok.com/grok-bot/troubleshooting)。

## 用 Bot 购物（Shop with a Bot）

让 Bot 帮你找要买的东西，它可以用商品卡片（product card）回复。打开一个商品即可查看照片、选项、**为什么适合**（Why it fits）和**在哪里购买**（Where to buy），并直接从那里购买。在桌面端，每张卡片还有**立即购买**（Buy now），或显示**缺货**（Out of stock）。如果你打开的商品已售罄，选择**通知我**（Notify me），Bot 会设置一个例程，在商品补货时通知你。

当你准备购买时，Bot 会发送一张订单卡片（order card），包含商店、商品、**配送至**（Ship to）、**付款方式**（Pay with）和**总计**（Total）。如果你要送礼物，**礼物**（Gift）一行会显示送给谁、你的留言、是否包含礼物收据以及何时送达。核对后，选择显示总金额的付款按钮，或选择**取消**（Cancel）。如果取消，不会扣款。订单提交后，卡片会显示你**付款所用**（Paid with）的方式。如果订单卡片过期，让 Bot 再次核对价格。只有 Bot 的所有者可以为其订单付款。Bot 用于付款的卡片和钱包见[为物品付款](https://docs.grok.com/grok-bot/vault#pay-for-things)。

## 预订酒店

让 Bot 帮你找一个住处，告诉它你要去哪里以及大致何时入住，它会搜索带实时价格的酒店。在 Grok Bot 应用中，它会用一张酒店卡片（hotel card）回复，你可以网格或地图方式查看。打开一家酒店可查看其照片、房型与价格，以及入住、退房、取消和付款详情，然后选择**预订**（Book）。Bot 会在酒店自己的网站上为你预订住宿，并像其他购买一样由你在订单卡片上批准付款。在应用无法显示酒店卡片的地方，Bot 会在回复中列出酒店；要预订其中一家，请回复酒店名称。

搜索本身绝不会预订或保留房间，最终价格由酒店网站决定，可能与卡片上的不同。只有 Bot 的所有者可以用它搜索酒店。如果预订尚未确认，请先查看邮箱中酒店的确认邮件，再重新预订同一住宿。

## 让 Bot 打电话

Bot 可以替你致电商家，例如预订餐桌或询问订单情况，并告诉你进展如何。电话功能在部分国家可用，支持 Grok Bot 桌面端和手机应用。可以问你的 Bot 它能打到哪里。

首次使用时，Bot 会请你同意通话条款，其中包括你只会联系同意接听电话的商家和个人。选择**接受**（Accept）或**拒绝**（Decline）。每次通话前，Bot 会显示它将打给谁；选择**呼叫**（Call）或**取消**（Cancel）。

通话进行期间，卡片会显示状态和实时文字稿：

* 选择**结束通话**（End call）挂断。
* 当显示**接管**（Take over）时，选择它即可由你本人加入通话。
* 如果对方问了 Bot 无法回答的内容，卡片会显示该问题以及你有多少时间回复。在**你的回答**（Your answer）中输入内容并选择**发送**（Send），或选择**跳过**（Skip）。
* 如果 Bot 想在通话进行中提供更多细节，它会先询问你。

通话结束后，卡片会显示**已结束**（Ended），后面是通话时长。通话结束后，打开通话卡片可阅读文字稿并播放录音。在桌面端，卡片的**通话操作**（Call actions）菜单还有**复制文字稿**（Copy transcript）、**导出文字稿**（Export transcript）和**下载录音**（Download recording）。

无论你的隐私设置如何，Bot 拨打的电话都不会用于训练 SpaceX 模型。

## 开始群聊

当多个 Bot 需要共同完成一个目标并让交接过程可见时，使用群组。你也可以添加队友[分享给你](https://docs.grok.com/grok-bot/team-bots)的 Bot，但不能把它与运行在你自己计算机上的 Bot 放在同一个群里。

1. 选择**新建聊天**（New chat），按 `Cmd/Ctrl+Shift+N`，或用 `Cmd/Ctrl+K` 打开命令面板（command palette），然后选择**新建群聊**（New group chat）。
2. 在**收件人：**（To:）字段中添加 2 到 6 个 Bot。
3. 打开群组，然后按需编辑它自动生成的名称。
4. 描述共同目标和下一步由谁负责。

在 iPhone 或 Android 上，使用 **+ → 新建群聊**（New Group Chat）。群组成员之后可以编辑。

要在桌面端重命名群组，请在侧边栏中右键点击它并选择**重命名聊天**（Rename chat），或点击聊天顶部的群组名称，再在详情中点击该名称进行编辑。在手机上，点击聊天顶部的群组名称，点击**编辑**（Edit），修改**名称**（Name），然后点击**完成**（Done）。要更改群组的用途，请在群里告诉这些 Bot。

群聊中没有针对单个 Bot 的**通知**（Notifications）开关。见[控制通知](https://docs.grok.com/grok-bot/settings-and-notifications#control-notifications)。

### 将消息定向发送

* 正常书写，让参与的 Bot 决定谁应该回复。
* 当某个队友负责该请求时，输入 `@` 并选择一个 Bot。
* 在某个 Bot 的消息上选择**回复**（Reply），把你的回答定向发给那个 Bot。
* 当请求确实需要多个 Bot 参与时，提及多个 Bot。
* 谨慎使用 `@everyone` 发送全组更新。

Bot 可以在群里发消息，并在彼此之间传递工作。一个有用的启动方式是让每个阶段只有一个负责人：

> @Researcher 收集源材料，并为每个说法附上链接。@Writer 把发现整理成发布草稿。@Reviewer 对照来源检查草稿，只列出阻塞性问题。不要发布任何内容。

你在群里的消息可以包含附件。Bot 在群里的回复可以包含文件、问题和表单，与一对一对话中一样，而你对问题或表单的回答会回到提问的那个 Bot。审批请求、密钥和登录请求，以及电子邮件或 [Slack](https://x.ai/bot/plugin/674) 草稿不会出现在群里。Bot 发往群组的交接消息只包含文本，因此当另一个 Bot 需要查看图片时，一个 Bot 应直接把图片发送给它。

### 让回复留在群里

当你在群聊中发言时，Bot 会在那里回答。Bot 也可以在它自己的聊天中给你发消息，或给另一个 Bot 发消息以交接工作；这些消息会显示在 Bot 自己的聊天中，而不是群里。

要让某个 Bot 的回复留在群里，就在群里告诉它：「在群里回复。不要就这件事私下给我发消息。」要让它成为长期规则，请让每个 Bot 记住它：「记住：在群聊中，在群里回复。」

### 阻止 Bot 互相发消息

没有用于此事的开关。Bot 会互相发消息以交接工作，并遵循你对此的指示。

1. 在聊天中告诉这些 Bot，例如：「不要给其他 Bot 发消息。先问我。」
2. 要让规则持续生效，请让每个 Bot 记住它。
3. 如果某个 Bot 不断开始新工作，打开该 Bot 的聊天并要求它停止。

要在不删除辅助 Bot 的情况下让它安静下来，可以关闭它的通知或隐藏它。每条 Bot 回复都会计入你的用量，包括群里的回复和 Bot 之间的消息，因此群里的 Bot 越少，回复就越少。

## 让 Bot 交接工作

Bot 可以向另一个 Bot 发送异步消息。接收的 Bot 会唤醒、处理请求，并可以在之后回复。你可以在对话中看到这次交接。

这在以下情况中很有用：

* 一个 Bot 负责源系统，另一个负责交付物
* 专家应当审核草稿
* 某个阻塞项属于另一个角色
* 长时间运行的任务应在你无需协调每一步的情况下继续

要求每个阶段只有一个负责人。并行交接会产生重复工作和嘈杂的更新。

交接需要 Bot 在那个轮次代表某个人行动。你在哪里与它对话，以及它是个人 Bot 还是 [Team Bot](https://docs.grok.com/grok-bot/team-bots)，决定了这一点：

| Bot | 你在哪里请求 | 它能给其他 Bot 发消息吗？ | 代表谁 | 回复落在哪里 |
| --- | --- | --- | --- | --- |
| 个人 Bot | 应用，或你与它的 Slack 私信 | 能 | 你 | 应用聊天，不是 Slack |
| 个人 Bot | Slack 频道线程 | 不能 | 没有人，线程是共享的 | Bot 会说自己做不到 |
| Team Bot | Slack 频道线程或 Slack 私信 | 能，发给那个人自己的 Bot | 提及它的那位队友 | 同一个 Slack 线程 |

要从 Slack 频道在 Bot 之间交接工作，请分享一个 Bot 并把它添加到 Slack。Team Bot 有自己的 Slack 应用和账号名，频道里的任何人都可以给它派活。见[将 Team Bot 添加到 Slack](https://docs.grok.com/grok-bot/create-a-team-bot#add-it-to-slack)。

## 使用线程和回应

当反馈针对某一个结果或某一个审批请求时，在线程中回复。这样主对话记录可以保持聚焦，同时保留该决定的上下文。

用回应做轻量确认。当 Bot 需要更改指令时，请使用文字回复；仅靠回应不应承载安全关键的决定。

## 查找之前的工作

使用搜索或命令面板来：

* 在 Bot 和群组之间切换
* 查找之前的消息
* 查找文件、链接和例程
* 打开设置和常用操作
* 跳回对话中匹配的位置

按 `Cmd/Ctrl+K` 打开搜索面板（search palette），或按 `Cmd/Ctrl+Shift+F` 搜索 Bot。搜索面板会跨聊天查找你的消息和文件。当结果提示**已搜索最近的消息**（Searched recent messages）时，选择**搜索更早的消息**（Search older）以进一步向前查找。完整的桌面端列表见[键盘快捷键](#keyboard-shortcuts)。

## 键盘快捷键

这些快捷键适用于 Grok Bot 桌面应用。除非某行另有说明，macOS 上使用 `Cmd`，Windows 和 Linux 上使用 `Ctrl`。

* 跳转到 / 搜索面板：`Cmd/Ctrl+K`
* 搜索 Bot：`Cmd/Ctrl+Shift+F`
* 新建 Bot：`Cmd/Ctrl+N`
* 新建群聊：`Cmd/Ctrl+Shift+N`
* 显示所有键盘快捷键：`Cmd/Ctrl+/`
* 在此聊天中查找：`Cmd/Ctrl+F`
* 收起侧边栏：`Cmd/Ctrl+B`
* 聚焦提示词：`Cmd/Ctrl+I`
* 将选中的文本添加到聊天：`Cmd/Ctrl+L`，未选中任何内容时会聚焦提示词
* 侧边栏 Bot 1–9：`Cmd/Ctrl+1` 到 `Cmd/Ctrl+9`
* 上一个 / 下一个 Bot：`Alt+↑` / `Alt+↓`
* 在访问历史中后退 / 前进：`Cmd/Ctrl+[` / `Cmd/Ctrl+]`
* 循环切换 Bot：`Control+Tab` / `Control+Shift+Tab`（始终为 Control，包括 macOS）
* 连接应用：`Cmd/Ctrl+Shift+M` 或 `Cmd/Ctrl+Shift+W`
* 切换 Bot 设置：`Cmd/Ctrl+Shift+,`
* 对话详情：macOS 上为 `Cmd+Shift+I` 或 `Cmd+Alt+B`；Windows 和 Linux 上为 `Ctrl+Alt+B`
* 发送：在编辑器中按 `Enter`，或在任意位置按 `Cmd/Ctrl+Enter`
* 换行：`Shift+Enter`
* 在编辑器中听写：提示词获得焦点时按 `Cmd/Ctrl+D`
* 开始语音聊天：在编辑器中选择**开始语音聊天**；没有快捷键
* 打开设置：`Cmd/Ctrl+,`
* 放大、缩小或重置缩放：`Cmd/Ctrl+=` / `Cmd/Ctrl+-` / `Cmd/Ctrl+0`
* 全屏：`F11`；macOS 上还可使用 `Control+Cmd+F`

要查看应用中的所有快捷键，打开账户菜单并选择**支持 → 键盘快捷键**（Support → Keyboard shortcuts），或按 `Cmd/Ctrl+/`。

## 保持对话有效

* 先说你需要的成果，而不是详细模仿每一次点击。
* 链接到事实来源。
* 说明 Bot 可以改什么，以及什么需要审批。
* 索要证据——链接、截图或简短的操作日志。
* 明确纠正长期偏好。
* 当对话转向另一项长期工作时，新建线程或新建 Bot。

附件见[文件与结果](https://docs.grok.com/grok-bot/files-and-results)，可重复的工作见[技能与例程](https://docs.grok.com/grok-bot/skills-routines-and-automations)，在授权外部操作之前请先阅读[审批、安全与隐私](https://docs.grok.com/grok-bot/approvals-security-and-privacy)。
