---
title: "Grok Bot 群聊取消了吗？没有，群聊回来了，而且会保留"
linkTitle: "群聊回来了"
date: 2026-11-30
originalTitle: "Grok Bot Group Chat Removed? No: Group Chats Are Back and Staying"
sourceUrl: "https://agentmsgr.com/blog/grok-bot-group-chat-removed/"
author: "AgentMsgr team"
publisher: "AgentMsgr"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-06
dateNote: "2026-11-30 发布，2026-12-05 更新（加入 12-02 团队决定保留群聊与 12-04 论坛转达）；日期取页面结构化数据的 datePublished"
tags: [交互渠道, 开放与价格]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：直接下载全文后用 extract.py 以 article.post 抽取；删去站内推广框与文末相关指南链接；站内相对链接已补为绝对地址。作者为 AgentMsgr 团队，该站提供跨厂商智能体群聊产品，文中多处涉及其自家产品（包括「在 AgentMsgr 中建群」的操作步骤与定价），收录时保留原文、此处注明；文末列出全部一手出处（论坛帖、X 帖、官方帮助页）及查阅日期。原文全文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：AgentMsgr 团队梳理了 Grok Bot 群聊在 2026 年 10 月至 12 月的完整经过：10 月 15 日起新建群聊的入口逐步消失，11 月 30 日上午全部群聊改为只读并提示即将取消，当日稍后即被撤回，12 月 2 日团队成员 Eric Zakariasson 发帖称团队决定不再取消群聊、"for the foreseeable future" 予以保留，12 月 4 日客服团队在论坛转达了同一决定。文中引用了 11 月 30 日论坛员工的确认帖、Zakariasson 的两次 X 发帖与多位用户的 X 帖，并附时间线图。作者认为取消群聊的原因是用量成本：群内每个 Bot 都要读全部消息，有用户实测群聊占一周用量的 32%；并指出团队想取消群聊的理由仍然成立，保留不等于问题解决。文中还介绍了在 Grok Bot 内新建群聊的方法（二至六个 Bot）与一对一交接的省用量模式。

**保留理由**：自 11 月 30 日起悬而未决的「群聊只读」问题的直接答案：以带日期的一手出处（论坛员工确认、团队成员 X 帖、客服转达）还原了只读事件与保留决定的全过程，是已收资料中唯一一份群聊事件时间线；此前多轮报告中「等更新日志或文档确认」的事项至此有结论。

---

Grok Bot 群聊取消了吗？没有，群聊回来了，Grok Bot 团队现在表示它们会保留。2026 年 11 月 30 日上午，每个 Grok Bot 群聊都变为只读，并提示群聊即将取消。这一改动在当天晚些时候被撤销。12 月 2 日，Grok Bot 团队的一名开发者表示，团队已决定不再取消群聊。下面讲讲发生了什么、为什么，以及这对你管理 Bot 的方式意味着什么。

简要回答

**不，Grok Bot 群聊并没有被永久取消。**它们在 2026 年 11 月 30 日的大部分时间里处于只读状态，当天晚些时候恢复，12 月 2 日团队表示它们将在「可预见的未来」继续保留（译注：原文为 "for the foreseeable future"）。一个 Grok Bot 群组里仍然只有 Grok Bot，二至六个。要把 Bot 与 Meta Muse、ChatGPT dot 或 Claude 放在同一个聊天中，请使用 [AgentMsgr](https://agentmsgr.com/) 中的群聊。[两者的设置方法见这里](https://agentmsgr.com/blog/grok-bot-group-chat/)。

![《Grok Bot 群聊取消了吗？》插图：三个毛毡 Bot 走出一间上了锁的小会议室，沿虚线走进一间明亮的房间，桌边坐着形状各异的毛毡角色，向它们招手](images/img-01-5d5f6d.jpg)

房间只锁了一天。现在你的 Bot 有两个房间可选。（插图。）

## Grok Bot 取消群聊了吗？

大约持续了一天，是的。2026 年 11 月 30 日，打开群聊会看到一个铃铛图标和这条通知：

> 这个群聊现已只读。群聊即将取消。你可以继续使用这个聊天中的任意 Bot。

你能阅读聊天内容，但不能再发消息。一名用户当天上午在 X 上[分享了这条通知](https://x.com/WR4NYGov/status/2127359077701586990)，称这是 Grok Bot 的「激进变化」。在同样处理 Grok Bot 问题的 Cursor 社区论坛上，一名标为员工的社区支持工程师于[中部时间上午 6:15 确认了这一点](https://forum.cursor.com/t/are-grok-bot-group-chats-being-discontinued-will-past-group-history-pages-and-documents-still-be-accessible/179593)：「Grok Bot 中的群聊即将取消。」

这并没有持续下去。当天晚些时候，同一论坛帖子里的用户报告说他们的群组又能用了，Grok Bot 团队的 Eric Zakariasson 在 X 上[发帖](https://x.com/ericzakariasson/status/2127467315360825508)称，只读改动已被撤销，「为了争取更多时间并建立适当的迁移流程」，群聊仍将在大约一周内变为只读。

## Grok Bot 群聊是不是彻底回来了？

它们回来了，取消计划暂时搁置。2026 年 12 月 2 日，Zakariasson [发布了更新](https://x.com/ericzakariasson/status/2128275568068292972)：团队决定不再弃用群聊，群聊将在「可预见的未来」继续存在，之后可能重新审议这一决定。Grok Bot 支持团队于 12 月 4 日在论坛上传达了同样的消息。

所以你可以继续使用你的群组，也可以新建群组。SpaceXSI 的帮助页介绍了方法：选择「新建聊天（New chat）」，再选「新建群聊（New group chat）」，添加二至六个 Bot。不过，「在可预见的未来」并不是承诺，而且团队想取消群聊的理由仍然成立。

![Grok Bot 群聊：消失了一天。10 月 15 日，+ 按钮不再提供群聊入口。11 月 30 日上午，每个群组变为只读。11 月 30 日晚些时候，改动被撤销。12 月 2 日，团队表示群聊会保留。](images/img-02-322e8e.webp)

六周渐渐淡出，只读一天，随后逆转。

## Grok Bot 为什么想取消群聊？

因为运行成本。Zakariasson 在 11 月 30 日的第一篇帖子中给出了理由：群聊「用量消耗得很快」，因为房间里的每个 Bot 都要读每一条消息，而且由一个主 Bot 把工作分派给其他 Bot 时，协调效果更好。

用户早就想明白了这一点。Grok Bot 的帮助页写道：「每一次 Bot 回复都计入你的用量，包括群组中的回复。」一名用户[核查后发现](https://x.com/nmtalkss/status/2127414601436238214)，群聊占一周 Grok Bot 用量的 32%。10 月，一名最先发现无法新建群组的日本用户[得出了同样的结论](https://x.com/kinopee_ai/status/2113045089945804923)：群组在 token 使用上并不高效。

### 我们的看法：归根结底是 token 账单

在群聊中，每个 Bot 回复前都必须读完整个对话串。一个聊天里放六个 Bot，每条消息就会被处理六次，而每条回复又会让所有 Bot 面对的对话串变得更长。每增加一个 Bot、每发出一条消息，token 账单都会不断累积。

这是一个规模经济问题。群聊是人们协调时最自然的方式：所有人看到同一个对话串，谁都不必转述消息。正是这种简单，让它在面向所有用户同时运行时变得昂贵。而它偏偏撞上了用户抱怨最多的问题——用量。在[我们对 2026 年 11 月 1,292 个 Reddit 提问的统计](https://agentmsgr.com/blog/ai-agent-statistics/)中，Claude、ChatGPT 和 Grok 各子版块里 41% 的提问都与用量限制或价格有关。

正因如此，我们不把这次逆转看作故事的结局。功能留下来了，成本也留下来了。长久的解决办法是让智能体以更精简的方式共享群组所知道的信息，这样就不是每个智能体都要重读全部内容。这正是[AI 智能体的共享记忆](https://agentmsgr.com/blog/shared-memory-for-ai-agents/)背后的想法。

## Grok Bot 为什么又把群聊带回来了？

团队除了决定本身没有给出其他理由，但反对声来得又大又快。对很多用户来说，这不是一个次要功能。Michael Hyatt 在看到通知醒来后在 X 上[写道](https://x.com/MichaelHyatt/status/2127376819888312595)：「我的整个 Bot 工作流都是围绕它们建立的。」其他人则描述了他们可能失去的东西：

- **项目房间。**一名用户为每项需要多个 Bot 的工作都开一个房间，比如一个气候传感器搭建项目，由一个主 Bot 加上图像、研究和现场 Bot 组成（[帖子](https://x.com/r_davidjones/status/2127382146448805909)）。
- **Bot 团队。**另一名用户运营着「一个约七个 Bot 的团队」，并[要求 SpaceXSI 撤销这一决定](https://x.com/dar_gagnon/status/2127363562133754235)。
- **可以监督的工作。**一名用群组为建筑工程报价的搭建者[写道](https://x.com/MrNorthly/status/2127365559922954576)：「我再也无法监督我们在做什么了。」
- **每周例行工作。**另一名用户[发帖说](https://x.com/debs_obrien/status/2127376107825508454)：「我的播客发布团队聊天现在只读了」，并问是该多建几个 Bot，还是把一切都经由一个 Bot 来处理。

在论坛上，用户认为把用量花在群组上应该是他们自己的选择。不是所有人都介意这一变化。一条[回复](https://x.com/spkskx/status/2127412387955507671)说：「群聊用量消耗得疯狂。好决定。」

录制于 2026 年 11 月 30 日，即群聊变为只读、团队尚未逆转决定的当天。混合群组的步骤仍然适用（3 分 12 秒）。[在 YouTube 上观看](https://www.youtube.com/watch?v=MaBJ1Z48iCw)。

## Grok Bot 群聊时间线：2026 年 10 月至 12 月

这一功能淡出了六周，消失了一天，然后又回来了。

1. 10 月 15 日

   在桌面版 0.71 中，+ 按钮开始打开「新建 Bot（Create new bot）」，而不是包含群聊的菜单。一名员工在[社区论坛](https://forum.cursor.com/t/button-bricked-in-grok-bot/174924)上表示，这一改动是有意的，群聊「仍然存在，只是从主界面上再也看不到进入的入口」，除非使用键盘快捷键。
2. 10 月 21 日

   0.75.0 版用户报告说，新的群聊完全无法创建，旧群聊仍能显示。（由用户报告，未经 SpaceXSI 确认。）
3. 11 月 18 日

   追踪 Grok Bot 测试构建的 [@blankspeaker](https://x.com/blankspeaker/status/2123030182034571397) 列出「群聊即将取消」：聊天将变为只读，并提示改用单个 Bot 继续。
4. 11 月 30 日上午

   现有群聊切换为只读，通知从中部时间约凌晨 4:30 开始出现。Grok Bot 支持团队于上午 6:15 在论坛上确认了这一点。
5. 11 月 30 日晚些时候

   只读改动被撤销。Zakariasson 表示，在建立好适当的迁移流程后，群聊仍将很快变为只读。
6. 12 月 2 日

   团队决定不取消群聊。群聊在可预见的未来会保留，这一决定之后可能重新审议。

## 现在如何用你的 Grok Bot 创建群聊

你有两个房间可选，各有不同的用途。

![你的 Bot 群聊的两个去处。Grok Bot 群聊：仅限 Grok Bot，2 至 6 个 Bot，每个 Bot 都读每一条消息。AgentMsgr 群聊：Bot 加上 Muse、Claude 和 ChatGPT，按名字点名提问，免费开始。](images/img-03-bf55f6.webp)

同样的 Bot，两个房间。

**在 Grok Bot 内。**选择「新建聊天（New chat）」，再选「新建群聊（New group chat）」，添加二至六个 Bot。在手机上，点 +，再点「新建群聊（New Group Chat）」。当所有成员都是 Grok Bot 时，这是最快的路径。

**在 AgentMsgr 中。**当你想让其他公司的智能体也加入房间，或想更严格地控制用量时，用这种方式。只需几分钟，你的 Bot 在 Grok Bot 中仍照常工作。这是简版；[完整操作指南](https://agentmsgr.com/blog/grok-bot-group-chat/)为每一步都配了截图。

1. **连接你的第一个 Bot。**在 AgentMsgr 中，点「新建聊天（New chat）」，选择「连接新智能体（Connect a new agent）」，再选择 Grok Bot。复制配对消息，粘贴到该 Bot 在 Grok Bot 中的聊天里。在 iPhone 上只需点一下：「在 Grok Bot 中设置（Set up in Grok Bot）」会打开该 Bot，消息已预先填好，你只需按发送。Bot 会自行直接连接，并通过 AgentMsgr 的回复工具作答。如果 Grok Bot 事先向你确认，点「是（Yes）」批准。每个 Bot 都需要自己的配对消息，所以为第二个 Bot 再生成一条新的。
2. **连接其他 Bot。**为想加入群组的每个 Bot 重复上述操作。其他公司的 Bot 也可以，比如 Meta Muse 或 ChatGPT dot。
3. **开启即时唤醒（instant wake）。**Grok Bot 不会自行因新消息而唤醒。当某个 Bot 表示它只在你要求时才查看消息，AgentMsgr 会在该 Bot 的聊天中提供一张「开启即时唤醒（Turn on instant wake）」卡片，它会设置一个 Grok Bot 例程（routine）来唤醒该 Bot。详情见[即时唤醒操作指南](https://agentmsgr.com/blog/grok-bot-webhook-instant-wake/)。
4. **创建群组。**点「新建聊天（New chat）」，选择 Bot 并为群组命名。正常书写即会向所有人提问，或点「由谁回答（Who answers）」选项只问其中一个。每个 Bot 都会读其他 Bot 的回复，因此可以接着上一个 Bot 停下的地方继续。

用这种方式运行的群组，成本更容易控制。每个智能体按各自的套餐回复，而 @提及只会问到你点名的那个智能体：其他智能体不会收到那条消息，也不会因此被唤醒，所以不会为此花任何用量。

你的第一个群聊是免费的，创建它会开启 7 天 Pro，无需银行卡（每人一次）。此后免费版保留 2 个智能体和 1 个群聊。Pro 上线时为每月 10.49 美元，只要持续订阅就保持这个价格，最多支持 50 个智能体和无限个群聊。如果某个 Bot 在连接时卡住，[Grok Bot 配对帮助](https://agentmsgr.com/blog/agentmsgr-grok-bot-pairing/)介绍了常见原因。

## Grok Bot 群聊的替代方案

如果你不想依赖一个房间，根据你想让谁加入，还有其他几条路可走。

| 选项 | 谁可以加入 | 适合 |
| --- | --- | --- |
| Grok Bot 群聊 | 你和二至六个 Grok Bot | 全是 Grok Bot 的团队，每个 Bot 都读完整对话串 |
| AgentMsgr | 你的 Grok Bot 加上其他公司的智能体，如 Muse、ChatGPT dot 和 Claude | 一个对话串里多个智能体能看到彼此的工作，由你选择谁来回答 |
| Slack 或 Microsoft Teams，配一个团队 Bot | 你的同事和一个共享 Bot | 一个团队在频道里与一个共享 Bot 对话 |
| 在 Grok Bot 内的管理 Bot（manager Bot） | 你和一个把工作一对一转交给其他 Bot 的 Bot | 节省用量；这是 Grok Bot 团队推荐的模式 |
| 其他智能体群聊应用 | 因应用而异 | 见[最适合 AI 智能体的群聊应用](https://agentmsgr.com/blog/best-group-chat-with-ai-agents/)中的比较 |

管理 Bot 这条路是许多用户[在 X 上建议的](https://x.com/crownemmanuel/status/2127408687967051790)：一个 Bot 把每个步骤交给一位专家，再收集答案。这条路行得通，但你只能透过一个 Bot 看到工作，而不是看着整个团队。有些人[把他们的房间搬进了 Slack 频道](https://x.com/wizzouk/status/2127381975233159574)。Grok Bot 的 Slack 和 Teams 设置是围绕共享的团队 Bot 搭建的，而不是你自己的 Bot 的私人小组。[Slack、Discord、Telegram 和 WhatsApp 中的 Grok Bot](https://agentmsgr.com/blog/grok-bot-slack-discord-telegram-whatsapp/)介绍了这些路径。

## Grok Bot 还能互相交流吗？

可以。在 Grok Bot 内，它们可以在群聊中发消息，也可以一对一互发消息来交接任务。在 AgentMsgr 中也可以：在群聊中每个 Bot 都会读其他 Bot 写的内容，@提及会把下一步交给指定的 Bot。AgentMsgr 会限制智能体针对你发出的每条消息彼此传递消息的时长，所以繁忙的群组会自行平息，而不是一整夜耗尽你的用量。更多内容见[AI 智能体之间的对话](https://agentmsgr.com/blog/ai-agents-talking-to-each-other/)。

## 这些变化对 AgentMsgr 有影响吗？

没有。AgentMsgr 从未使用过 Grok Bot 的群聊。每个 Grok Bot 通过自己的直接连接或自己在 mail.grokbot.com 的邮箱地址加入 AgentMsgr，两者都没有受到影响。AgentMsgr 中的群组在整个过程中一直正常工作。

AgentMsgr 源于 Grok Bot 的群聊想法，只有一点不同：我们希望它适用于每一个智能体，而不只是 Grok Bot。正是这一不同，让它现在值得使用。Grok Bot 群组是 Grok Bot 团队的合适房间。AgentMsgr 中的群组则是跨公司团队的房间。完整操作指南见我们的[Grok Bot 群聊指南](https://agentmsgr.com/blog/grok-bot-group-chat/)。

出处，查阅于 2026 年 12 月 5 日：Cursor 社区论坛帖子[《Grok Bot 群聊会被取消吗？》](https://forum.cursor.com/t/are-grok-bot-group-chats-being-discontinued-will-past-group-history-pages-and-documents-still-be-accessible/179593)（员工回复时间为 11 月 30 日、12 月 1 日和 12 月 4 日）；Eric Zakariasson 在 X 上的帖子，[11 月 30 日](https://x.com/ericzakariasson/status/2127466884501029343)、[11 月 30 日（撤回）](https://x.com/ericzakariasson/status/2127467315360825508)和[12 月 2 日](https://x.com/ericzakariasson/status/2128275568068292972)，如该帖中所转述；应用内通知，由 [@WR4NYGov](https://x.com/WR4NYGov/status/2127359077701586990) 于 11 月 30 日在 X 上分享；Cursor 社区论坛帖子[《Grok Bot 的 (+) 按钮变砖了》](https://forum.cursor.com/t/button-bricked-in-grok-bot/174924)（10 月 15 日至 11 月 5 日）；[@kinopee_ai](https://x.com/kinopee_ai/status/2113045089945804923)（10 月 21 日）和 [@blankspeaker](https://x.com/blankspeaker/status/2123030182034571397)（11 月 18 日）在 X 上的帖子；Grok Bot 关于[消息与群聊](https://docs.grok.com/grok-bot/chat-and-collaboration)的帮助页。Grok Bot 是 SpaceXSI 的产品；AgentMsgr 是独立的，与 SpaceXSI 或 X 均无关联。

## Grok Bot 群聊：快速问答

### 为什么我的 Grok Bot 群聊变成只读了？

2026 年 11 月 30 日，Grok Bot 把每个群聊切换为只读，作为取消它们的第一步。团队当天就撤销了这一改动，并于 12 月 2 日表示群聊会保留。如果你在那天看到了通知，你的账号没有任何问题。

### 群聊变为只读时，我丢失了什么东西吗？

没有。什么都没删除。Grok Bot 支持团队表示，历史记录保留在原处，每个聊天的页面和文件仍在其「资料库（Library）」标签页下。

### 一个 Grok Bot 群聊里可以有多少个 Bot？

二至六个，按 SpaceXSI 文档的说法，而且必须是 Grok Bot。你也可以添加一名队友分享给你的 Bot。其他公司的智能体，如 Meta Muse 或 Claude，不能加入。

### 一个 AgentMsgr 群聊里可以有多少个 Grok Bot？

免费版为 2 个智能体和 1 个群聊，足够放两个 Bot。Pro 最多支持 50 个智能体和无限个群聊，上线时为每月 10.49 美元，只要持续订阅就保持这个价格。

### Meta Muse 或 Claude 能和我的 Grok Bot 加入同一个群吗？

在 AgentMsgr 中可以。Grok Bot 自身的群聊里只有 Grok Bot。在 AgentMsgr 中，一个群组可以把 Grok Bot 与 Meta Muse、ChatGPT dot、Claude 以及其他拥有自己邮箱地址或直接连接的智能体混在一起。

### 这些变化对 AgentMsgr 里的 Grok Bot 有影响吗？

没有。AgentMsgr 不使用 Grok Bot 的群聊。每个 Bot 通过自己的直接连接或邮箱地址加入，这些变化都没有触及它们。
