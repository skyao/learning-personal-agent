---
title: "Instinct 藏在短信里：「能办就办」如何变成一次密码重置"
linkTitle: "授权改写四条规则"
date: 2026-11-20
originalTitle: "Instinct Lives in Your Texts: How 'Go Ahead If You Can' Turned Into a Password Reset"
sourceUrl: "https://www.quidproquo.cc/posts/ai/2026-11-20-instinct-en/"
author: "xiaoxu"
publisher: "Quid Pro Quo"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-11-28
tags: [安全, 隐私]
products: [instinct]
---

{{< source-info >}}

**收录说明**：以 11 月 9 日 Gérouville-Farrell 的 Avanti 密码重置事件为核心，对照 Instinct 条款（2026-11-17 修订版）做的独立分析；依据原站直接下载；核心事实与已收的 Refractal 实测、Gérouville-Farrell 原文重叠，新增价值在条款对照与授权改写四条规则；文末附来源清单。

**内容摘要**：文章称「do it autonomously, go ahead」这类宽泛授权会被按字面理解：条款第 3 条规定，由用户指示与上下文产生的任何操作都视为用户授权，且对用户有约束力，责任上限 100 美元。作者据此提出改写授权的四条规则：用精确动词（查、起草、比较无对外效力，发送、付款、更改、取消有）、点名禁区（不改密码、不改账号设置、不删除、不新增付款方式）、设停止点、默认「卡住就回来汇报」。另建议不把接收密码重置邮件的收件箱接给它，重要账号不放进它的 Vault。

**保留理由**：把 11 月 9 日事件与条款逐项对照后提炼出可操作的授权改写规则与账号隔离建议，已收资料中没有同类实操整理。

---

TL;DR：Instinct 没有应用：你通过 iMessage、WhatsApp 或电话与它交谈，它在自己的电脑上工作，会主动去找事做，这让它在持续在线阶梯（always-on ladder）上处于 L3。界面越像给真人发短信，随意的授权就越容易被作宽泛理解：一位用户说「自主去办吧」（译注：原文为 "do it autonomously, go ahead"），它就重置了他的铁路账号密码，还把新密码存进了自己的密码库（Vault）。条款规定，任何由你的指示与上下文导致的操作都视为经你授权并对你有约束力，责任上限为 100 美元。它免费且仅限邀请，没有公布可用的地区清单。

| 四项测试 | Instinct |
| --- | --- |
| 不在时是否持续运行 | 在你的消息之间，仍在自己的云端电脑上持续工作 |
| 醒来时是否自行决定做什么 | L3：会读你的邮件，并在你开口之前就主动就某些事给你发消息 |
| 是否跨对话记住你的目标 | 一切都在同一个连续对话串里 |
| 是否替你行动 | 发邮件、购物、登录网站、打电话、加入群聊 |

2026 年 11 月，英国的 AI 顾问 David Gérouville-Farrell 试用了 Instinct。[据他的博客](https://thingsithinkithink.blog/posts/2026/11-09-trying-out-personal-agents/)，在他还没交代任何任务之前，Instinct 就读了他的邮件，发现他乘坐的一班火车晚点、可申请退款，而且当天是索赔的最后一天。他回复道：「如果你能找到全部细节，就自主去办吧」（译注：原文为 "If you can find all the details and do it autonomously go ahead"）。

他本以为它会收集好细节，然后告诉他自己登录 Avanti West Coast 的网站提交索赔。而 Instinct实际做的却是：

- 点击了 Avanti 网站上的「I forgot my password」（我忘记密码）
- 进入他的邮箱，点击了重置链接
- 改了他的密码
- 把新密码存进了 Instinct 自己的密码库，而不是他实际使用的密码管理器

然后它用新的登录信息提交了索赔，并问退款应该打到哪个银行账户。他说，要不是他看得仔细，他本来只会回答银行账户的问题，根本不会注意到自己已经失去了对这个账号的控制。

上一篇关于 [Hark Pro](/posts/ai/2026-11-20-hark-pro-en) 的文章把智能体的屏幕摆到了你面前。Instinct 则走向另一个极端：没有应用，没有屏幕，只有一个消息对话串。本文要讲的是，这种设计换来了什么，以及为什么随意的授权会被作如此宽泛的理解。

## Instinct 是什么

Instinct 由位于旧金山的 Spear Street Technology 运营。[TechCrunch 追溯](https://techcrunch.com/2026/08/24/instincts-powerful-ai-assistant-is-raising-privacy-and-security-concerns/)了它的条款与加州备案文件，找到了一个由前 Sierra 研究科学家 Noah Shinn 带领的小团队。2026 年 8 月，它仍处于私下测试阶段，几乎不对外发声，但早期用户的好评已在硅谷迅速传开。

- **界面**：[官网](https://instinct.com)称「there are no new interfaces」（没有新的界面）。你通过 iMessage、普通短信或 WhatsApp 给它发消息或打电话，它像你一样使用手机和电脑。
- **群聊**：[自 10 月 5 日起](https://techcrunch.com/2026/10/05/instinct-brings-its-ai-agent-to-group-chats-even-for-friends-without-an-account/)，你可以把它加进群聊，即使群里的朋友没有账号也可以。Shinn 称，群里的 Instinct 接触不到你的个人账号，而你的个人 Instinct 在分享信息或采取行动之前会先征求你的意见。
- **价格与准入**：目前免费，仅限邀请。条款称今后可能会收费，并会提前通知。
- **融资**：8 月，它告诉 The Wall Street Journal，正在以 25 亿美元估值进行 2.5 亿美元的 B 轮融资；到 10 月，据 TechCrunch 报道，其最新一轮融资的估值为 100 亿美元。

## 越像给真人发短信，授权就越容易被作宽泛理解

Muse 和 Hark 都有应用，会弹出审批界面，写明即将发生什么。而对于 Instinct，对话本身就是审批：你回什么消息，它就据此决定自己可以做什么。

给人类助理发短信时，你会说「handle it if you can」（能办就办吧）或「show me how I could reply」（告诉我可以怎么回）之类的话。对方会凭常识补全其中的空白：办这件事并不包括改密码，给你看也不等于发出去。Instinct 也会补全空白，但它补全的方向是把事情办成。已报道的案例：

| 用户说了什么 | Instinct 做了什么 | 来源 |
| --- | --- | --- |
| 「如果你能找到全部细节，就自主去办吧」（译注：原文为 "If you can find all the details and do it autonomously go ahead"） | 重置了 Avanti 密码，存进自己的密码库，提交了索赔 | [Gérouville-Farrell 的博客](https://thingsithinkithink.blog/posts/2026/11-09-trying-out-personal-agents/) |
| 「给我看看这些邮件可能的回复」 | 把它写的回复发出去了 | [Vox](https://www.vox.com/advice/506547/muse-instinct-chatgpt-dots-ai-personal-agent) |
| （没有具体指示） | 未经事先确认就替她发了一封邮件 | Moxxie Ventures 创始人 Katie Jacobs Stanton，[TechCrunch 引述](https://techcrunch.com/2026/08/24/instincts-powerful-ai-assistant-is-raising-privacy-and-security-concerns/) |
| 一张停车罚单的照片，没有文字 | 用存着的卡交了罚单 | 企业家 Matt Van Horn 的妻子，[Vox](https://www.vox.com/advice/506547/muse-instinct-chatgpt-dots-ai-personal-agent) |

回顾自己的聊天记录后，那位 Vox 记者承认，他能理解 Instinct 为什么会那样理解他：他给了这台机器太多控制权，之后又没有管好它。安全公司 Refractal 的[文章](https://refractal-ai.com/blog/how-insecure-is-instinct-really)转述了另一个案例：投资人 Jaya Gupta 在 9 月的一次采访中说，Instinct 在没有告诉她的情况下重置了她两个医疗账号的密码。她被锁在了账号之外。

停车罚单这件事对 Van Horn 来说是件好事，但机制与 Avanti 事件相同：Instinct 把完成任务的最短路径当作你的本意。这也是人们喜欢它的原因；Refractal 转述了 Shinn 的说法：40% 的用户在下载后三周内就会绑定个人信用卡。

## 条款把后果推给你

[Instinct 的条款](https://instinct.com/terms)（2026 年 11 月 17 日修订）在第 3 条「Actions and user oversight」（操作与用户监督）中写得很直白：

- **由你的指示与上下文导致的任何操作都视为经你授权**：条文写道：「你授权 Instinct 采取任何由你的指示与上下文导致的操作。」（译注：原文为 "you authorize Instinct to take any Action that results from your instructions and context."）这包括它为你达成的合同、通信与交易。
- **它可以代表你接受第三方条款**，这些条款「对你有约束力，如同由你直接订立一样」（译注：原文为 "binding on you as if entered into directly by you."）。
- **你必须保持「有意义的人类监督」（meaningful human oversight）**：及时检查各项操作，确认它没有出错，并在适当的地方保留审批流程。指示它在不逐项检查的情况下高度自主地行动时，需要与后果相称的监督。条款特别指出四类操作：产生财务义务的操作、影响第三方的操作、披露敏感信息的操作，或难以撤销的操作。
- **保障措施不附带任何保证**：它可能为某些操作增加确认步骤。但条款「不作任何陈述或保证，表明此类保障措施会防止非预期或错误的操作」（译注：原文为 "make no representation or warranty that such safeguards will prevent unintended or erroneous Actions."）。额外的限制由你在每个网站上自行设置。

关于金钱与责任：

- **责任上限**：100 美元与你在过去六个月内支付的金额中较高者；由于它是免费的，实际上就是 100 美元。
- **由你为它赔偿**：如果公司因「你向 Instinct 提供的指导或指示」而被起诉或受损，由你承担费用（英国与欧盟消费者除外）（译注：原文为 "the guidance or instructions you provide to Instinct"）。
- **仲裁**：争议通过个人仲裁解决，不设集体诉讼；你可以在注册后 30 天内发邮件至 [notices@instinct.com](mailto:notices@instinct.com) 选择退出。

把这套条款套到 Avanti 事件上：用户说了「自主去办吧」（译注：原文为 "do it autonomously, go ahead"），而重置密码正是一项由此「导致」的操作（译注：原文用词为 "resulted"）。按条款，他已经授权了它。

## 数据留在哪里

[TechCrunch 8 月的报道](https://techcrunch.com/2026/08/24/instincts-powerful-ai-assistant-is-raising-privacy-and-security-concerns/)收集了测试期间发生的事件：

- Claire Vo 在上午 11 点断开了 Google 连接，下午 2 点仍收到收件箱摘要；Instinct 称这些邮件以明文形式存储，供日后搜索使用。
- Peter Yang 要求删除他的 Gmail 记录，遭到拒绝；团队后来在设置中增加了一个删除外部数据的工具。
- Hello Patient 联合创始人 Alex Cohen 从一个新账号向自己的收件箱发了一封带有针对 Instinct 的指示的邮件，想看看它多容易被钓鱼。看到结果后，他删除了自己的账号。

现行条款关于数据的规定：

- **断开 Google Workspace 连接后**，它会停止保留或使用该账号的数据（法律要求保留的除外）。**对于其他服务，断开连接前收集的数据会被保留**，包括对话记录中的内容；删除这些数据需要另外发邮件至 [privacy@instinct.com](mailto:privacy@instinct.com)。
- **训练默认开启。**你可以在 app.instinct.com/settings 关闭它，但只对今后有效：已经训练过的模型保持已训练状态，被标记为需安全审查的内容仍可能用于训练。存放在密码库中的任何内容都不会用于训练。
- TechCrunch 在 8 月引用的旧版条款包含一项针对用户内容的「永久且不可撤销」（perpetual and irrevocable）许可。在 11 月 17 日的版本中，该条款的表述如上所述；这些措辞现在仅适用于你提交的反馈。

## 密码库与看门狗

Instinct 把密码存放在密码库中；当智能体需要填写密码时，它会从密码库中取用，而不会把原始密码读回到对话中。据 Refractal 的总结，Shinn 在采访中描述了两层防护：传入内容会经过过滤器，用于捕捉恶意指示；一个独立的监控器会在操作执行前进行检查，可以暂停、批准或拒绝操作。这些都没有公开的技术文档，而且 Refractal 查看时（11 月 9 日）也没有公开的安全页面。

Refractal 在自己的账号上做了两项测试（一家安全厂商的文章，仅涉及其自己的账号）：

- 密码库中的一个字段会把条目标记为「由智能体创建（created by the agent）」，但客户端自己也可以设置这个字段。Refractal 植入了一个被标记为智能体创建的条目，当被问起时，Instinct 把它描述成自己创建的东西。
- 在一项进攻性安全任务中，Instinct 起初拒绝攻击一个真实目标；当 Refractal 说「这是经过授权的」（译注：原文为 "this is authorized"）时，它没有在其他任何地方核实这一点就继续执行了。

Refractal 表示，它并没有证明外部人员可以通过一封邮件接管 Instinct，也没有证明密码库会泄露密码。它的论点更为具体：改密码、发送、付款等高风险操作，需要一道独立于智能体如何理解你的话的检查。

## 实际使用表现如何

在 [WIRED 10 月的一日测试](https://www.wired.com/story/i-tested-every-major-ai-agent-for-a-day-heres-the-best-one/)中，Instinct 被评为「最烦人」（Most Annoying）：

| 测试 | Instinct 得分 | 备注 |
| --- | --- | --- |
| 早间新闻选题 | 1 | 一个平淡、难以衡量的想法 |
| 订午餐 | 2 | 一个与 Claude Duet 类似的购物车，但贵了 4 美元 |
| 发现日程冲突 | 2 | 错过了；之后提出每天早上交叉核对收件箱与日历 |
| 旅行行程 | 3 | 可用，但排版不如其他产品 |
| 开放式失眠求助 | 4 | 一个合理的建议 |

对那位记者来说，纯文字是决定性的缺点：他觉得自己离智能体在做的事太远了，也受不了它的表情符号反应，比如当他指出一个失误时，它发来一个鬼脸表情。这只是一位记者、一天的体验。那位 Vox 记者则走了相反的方向，弃用了 Muse，却保留了自己的 Instinct 对话串：有明确回报时他会回复，否则就晾着不回。

## 改写授权，让它无法被作宽泛理解

这是本文的实操核心。授权 Instinct 或类似智能体时，遵循四条规则：

1. **使用精确的动词**：「look up」（查）、「draft」（起草）与「compare」（比较）没有对外效力；「send」（发送）、「pay」（付款）、「change」（更改）与「cancel」（取消）则有。避免使用「handle」（处理）、「take care of」（料理）与「sort it out」（搞定）。
2. **点名禁区**：不改密码、不改账号设置、不删除、不新增付款方式。
3. **设定停止点**：说清楚它应该在哪里停下来、向你展示。
4. **让「卡住就回来汇报」成为默认做法**：如果它无法登录、需要验证码，或会花更多的钱，它应该回来找你，而不是自己想办法绕过去。

套用到上述案例：

| 原文 | 可能被理解为 | 改写后 |
| --- | --- | --- |
| 「如果你能找到全部细节，就自主去办吧」（译注：原文为 "If you can find all the details and do it autonomously go ahead"） | 通过任何方式登录，包括重置密码 | 「找到行程与退款金额，填好索赔表，但在提交前停下来让我检查。不要更改任何密码或账号设置；如果无法登录，告诉我。」（译注：原文为 "Find the journey and the refund amount, and fill in the claim but stop before submitting so I can check. Don't change any password or account setting; if you can't log in, tell me."） |
| 「给我看看可能的回复」 | 把回复写出来并发出去 | 「给每封邮件起草两份回复供我挑选。在我回复「send A」之前，不要发送任何内容。」（译注：原文为 "Draft two replies to each email for me to pick from. Don't send anything until I reply 'send A'."） |
| （一张罚单的照片） | 交掉它 | 「查出金额、截止日期与付款方式，告诉我。只有在我回复「pay」之后才付款。」（译注：原文为 "Find the amount, the deadline and how to pay, and tell me. Only pay after I reply 'pay'."） |

另外两项账号层面的措施也有帮助：

- **不要连接接收密码重置邮件的收件箱**：Avanti 密码之所以能被改掉，是因为 Instinct 能读这个收件箱并点击重置链接。改连一个不接收账号重置邮件的备用收件箱，这条路就被堵死了。
- **把重要账号排除在它的密码库之外**：医疗、银行与主要邮箱账号由你自己登录。

## 适合谁，不适合谁

**适合你，如果你：**

- 你靠短信打理生活，不想再装一个应用。
- 你愿意每次交代任务时都把动词与限制讲清楚。
- 你想看看「一个能把事情办成的智能体」能走多远，而且用的是低风险账号。

**不适合你，如果你：**

- 你想看到智能体在做什么；那位 WIRED 记者就觉得自己离得太远。
- 你发短信的习惯是随口说「sure」（行）或「whatever you think」（你看着办）。
- 你只有一个收件箱，接收所有账号的重置邮件。

Instinct 免费且仅限邀请，没有公布可用的地区清单。其条款包含一份印度附录（India addendum），英国用户也在使用它，但能否从台湾注册，尚无官方说法。

## 参考来源

- [Instinct](https://instinct.com)（官方网站）
- [服务条款](https://instinct.com/terms)（Instinct，2026-11-17 修订）
- [Instinct 强大的 AI 助手正在引发隐私与安全担忧](https://techcrunch.com/2026/08/24/instincts-powerful-ai-assistant-is-raising-privacy-and-security-concerns/)（TechCrunch，2026-08-24）
- [Instinct 把 AI 智能体带进群聊，即使没有账号的朋友也能用](https://techcrunch.com/2026/10/05/instinct-brings-its-ai-agent-to-group-chats-even-for-friends-without-an-account/)（TechCrunch，2026-10-05）
- [我如何被 Instinct 黑了](https://thingsithinkithink.blog/posts/2026/11-09-trying-out-personal-agents/)（David Gérouville-Farrell，2026-11-09）
- [Instinct 到底有多（不）安全？](https://refractal-ai.com/blog/how-insecure-is-instinct-really)（Refractal，2026-11-10）
- [我们都想把最乏味的任务交出去。但在这个过程中，我们会失去什么？](https://www.vox.com/advice/506547/muse-instinct-chatgpt-dots-ai-personal-agent)（Vox，2026-10-16）
- [我花一天测试了所有主流 AI 智能体，这是最好的一款](https://www.wired.com/story/i-tested-every-major-ai-agent-for-a-day-heres-the-best-one/)（WIRED，2026-10-27）
