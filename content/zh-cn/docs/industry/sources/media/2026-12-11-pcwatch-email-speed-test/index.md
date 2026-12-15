---
title: "PC Watch 同条件实测：Claude Duet、dots、Muse 谁最快发现急件"
linkTitle: "三款急件响应实测"
date: 2026-12-11
originalTitle: "急ぎのメールに最速で気づくのは？Claude Duet・dots・Museを同条件で検証"
sourceUrl: "https://pc.watch.impress.co.jp/docs/topic/feature/2163342.html"
author: "清水 理史"
publisher: "PC Watch（Impress）"
language: "ja"
fidelity: "全文"
translation: "已翻译"
collectedAt: 2026-12-11
tags: [实测评测, 持续执行, 安全, 交互渠道]
products: [claude-duet, dots, muse]
---

{{< source-info >}}

**收录说明**：直接下载全文存档，图片本地化；文末 YouTube 嵌入按占位行处理。gemini-spark、microsoft-autopilot、grok-bot 仅在六服务概览中一笔带过，products 只列实测三款。

**内容摘要**：作者 12 月 4 至 5 日用同一 Gmail 与 Google Calendar 账户、同条件实测四场景：日程冲突先行处理、急件通知时延（dots 事件驱动近即时、Muse 约 15 分钟巡回、Duet 约 1 小时巡回）、返信案判断分歧（dots 保留、Duet 条件承诺、Muse 直接承诺）、外出差配 PC 作业（只有 dots 能接续 PC 上已开始的 Work 会话）。特别发现：Muse 把作者未发送的 Gmail 草稿（给自己备的指示文）当作指示执行并改了通知方式，Duet 与 dots 未反应。

**保留理由**：高质量独立同题长测，各款自述的巡检间隔与图中的实测时延与「草稿当指示」一例均为已收资料所无，后者是 prompt injection 邻近的一手实证。

---

急件邮件谁最快察觉？Claude Duet、dots、Muse 同条件实测

- 清水 理史

2026年12月11日 06:11

[![](images/img-01-bea663.png)](/img/pcw/docs/2163/342/photogallery/001.png.html)

Claude Duet、dots、Muse 这三款抢先型智能体

Claude Duet、dots、Muse 等新一代 AI 智能体正受欢迎。它们会自行注意到邮件和日程，向用户提出建议，还会事先把相关资料准备好。正如 Anthropic 和 Meta 所称的「主动型智能体（proactive agent）」，**这是一种不用你开口就会自行干活的抢先型智能体。** 如果说平常那种问了才答的聊天是被动的，那么这一类则以主动出手的主动性高为特征。

话虽如此，可能也有人不太清楚这些 AI 智能体到底有多方便、彼此又有什么差别。于是本文用 Claude Duet（Anthropic）、dots（OpenAI）、Muse（Meta）这三款主流产品做了差异验证。哪一款抢先型智能体可能成为对你工作有益的存在，不妨读罢本文再判断是否引入。

【在视频里也对 Claude Duet、dots、Muse 做真刀真枪的比较！速度、准确性、抢先程度上有没有差别？】

[视频：在视频里也真刀真枪比较 Claude Duet、dots、Muse](https://www.youtube.com/watch?v=CT0VYZNyWcg)

文章目录

1. [什么是「抢先型」智能体？](#c01)
2. [从 6 项服务中选出热门的 3 项进行验证](#c02)
3. [【场景 1】发布会前日程撞车！能替你张罗到哪一步？](#c03)
4. [【场景 2】急件邮件多久能察觉？](#c04)
5. [【场景 3】确认抢先程度能调到哪、又会在哪停下](#c05)
6. [【场景 4】外出时差遣 PC 干活](#c06)
7. [赋予形象，用声音对话](#c07)
8. [对话与作业资产放在哪里也会影响偏好](#c08)

## 什么是「抢先型」智能体？

例如「Claude Duet」会在早上就把与发布会撞车的采访回复起草好，还会推进你从外出地点交代的 PC 作业。对急件联络反应很快、能把活儿转给 ChatGPT Work 或 Codex、用声音交谈时也很自然的 OpenAI「dots」。有点爱多管闲事，但连邮件草稿都要看一眼、把日常安排样样操心到的 Meta「Muse」。

个性如此分明，不同的人推荐的「这个好用！」对象会不一样，也就在情理之中了。

说起来，这些新一代 AI 智能体连叫法都还没定下来。

Anthropic 发布称：「[今天，Claude 作为『主动型智能体（原文为 proactive agent）』运行的新应用 Claude Duet 已开始研究预览。](https://claude.com/ja/resources/articles/claude-duet)」

而 OpenAI 把 dots 记述为「[常时运行的智能体](https://openai.com/ja-JP/index/introducing-dots/)」，Meta 则这样说明 Muse：「[今天，Meta 推出 Muse，这是一个安全、私密的『会主动行动的个人 AI 智能体』，帮助人们实现目标并提出想法。](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/)」（译注：原文为 "Today, Meta is introducing Muse, a secure, private 『personal AI agent that proactively』 helps with people's goals and suggests ideas."）

若按多数决，叫「主动型智能体」也许更好，但「proactive」和「主动」都很抽象、不易理解。因此本文将这些主动型 AI 表述为「**抢先型**」。

这种抢先型智能体能做什么呢？

比如，假设你收到一封「明天的会议，开始时间能改一下吗？」的邮件。以往的聊天型 AI，乃至 AI 智能体，都是你问「这封邮件该怎么回？」，它才给出回复方案。若通过插件、连接器（connector）等集成功能，处于可以调查日程表空闲情况的状态，它还能告诉你日程的空档，但注意到邮件的是你自己，告诉你希望它做什么的也是你自己。

**抢先型智能体会主动执行上述这类作业。只要事先授权使用，AI 就会在后台自行检查邮件和日程表，并依据内容判断是否要告知用户。**

而且，当它发现一封商量更改会议的邮件时，会在用户注意到那封邮件之前，抢先告知日程冲突，或者附上回复所需的草稿。

在你察觉之前就告知日程变更

[![](images/img-02-a0bc17.png)](/img/pcw/docs/2163/342/photogallery/002.png.html)

检测到日程变更并显示建议的 Muse

严格来说，是否真在用户知情之前，各服务并不相同；判断哪些邮件要通知也各不相同，这又是有趣之处。不过这一块既有可自定义的部分，也有不能自定义的部分，颇有意思。

- [Claude Duet 使用指南](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet)
- [OpenAI 的 dots 使用指南](https://help.openai.com/en/articles/20001530-getting-started-with-your-dots)
- [Muse 与联动服务的机制](https://www.meta.com/help/superintelligence/1687253048996149/)

当然，ChatGPT 用任务功能也能设定定期作业和按条件触发的通知；Claude 的 Cowork 也能在你关掉 PC 之后继续把交代的资料做完。所以与其说机制上全新，不如说它改变的是 AI 与用户的接口，这样理解更贴切。抢先型智能体的特征在于：依据接入的信息和过去的往来，在云端监视用户信息的同时，主动向你搭话。

本次这 3 项服务差别在哪？有几点。首先是干涉度，也就是能自主到哪一步。Muse 的抢先程度相当高。如果不指示它的行为方式，它会接连提出作业建议，一路往下推进。相比之下，Duet 和 dots 的干涉度没那么高。

其次是联动。如果你在用 ChatGPT Work、Codex、Claude Cowork 或 Claude Code 干活，应该会觉得 dots 和 Duet 的「编排（orchestration）」功能很方便。它能参照既有的 ChatGPT Work 或 Claude Code 会话，在可能的情况下接手作业，反过来也能经由 dots 或 Duet 向既有会话发出指示。这又是「编排」一词太抽象，所以这里改说「（工作的）分派」，总之就是能确认其他会话的状况并分派工作。

比如你在外面说「把办公室 PC 上那份比较表填好」，它就能把活儿转到 PC 那边，做完再把结果送回你手边的手机（以前用远程操作也能做到，但把这理解为重新定义了 AI 与用户的接口就容易懂了）。越是每次作业都要自己切换合适的应用和会话的人，越容易想象这份便利。

从外出地点把工作派给 PC

[![](images/img-03-6fac13.png)](/img/pcw/docs/2163/342/photogallery/003.png.html)

能接着做 PC 上 ChatGPT Work 里已开始作业的 dots

更进一步，关键点是角色塑造，也就是与 AI 的「相处方式」变了。目前，dots（Muse 也加了电话图标，但截至本文撰写时还不能通话）只要你出声说「对了，明天的安排怎么样了？」，就能开始商量。

附和有点吵，但 dots 这类产品，只要你把已开始通话的手机放在真实会议或碰头会的座位上，它就会听周围的对话并参加会议。你只要说一句「那个项目的事你替我说明一下」或「关于某某先查一下」，它就会用语音应对。另外，dots 和 Muse 都能自定义角色。

语音对话与角色设定

[![](images/img-04-020a8f.png)](/img/pcw/docs/2163/342/photogallery/004.png.html)

能像打电话一样对话的 dots

[![](images/img-05-0c999c.png)](/img/pcw/docs/2163/342/photogallery/005.png.html)

角色自定义程度很高的 Muse

**也就是说，当前受到关注的新一代 AI 智能体，是能够做到「抢先」「连接」「察觉」「分派」「对话」（并根据情况「停下」）这些动作的智能体，而各项程度各有各的个性——大致是这个印象。**

## 从 6 项服务中选出热门的 3 项进行验证

同类服务还有 Google 的「Gemini Task（原 Gemini Spark。虽是常驻型，但不是抢先型）」、Microsoft 的「Copilot Autopilot（原 Scout）」、SpaceXAI 的「Grok Bot」。各家服务的概要如下。

[![](images/img-06-63fa27.png)](/img/pcw/docs/2163/342/photogallery/t01.png.html)

本次比较的是其中较受欢迎、作为个人用途也较易上手的 3 项服务。这里简单介绍各项服务。

### Claude 用户期盼已久的 Claude Duet

Claude Duet 是 Anthropic 面向 Claude 用户的抢先型智能体。手机上可用 iOS、Android 专用应用，PC 上可从 claude.ai 或桌面应用使用。**其特点是能继承平时 Claude 里用过的记忆、技能，以及 Gmail、Google 日历等联动。** 不过，截至本文撰写时（2026 年 12 月 6 日），从日本能参加的是邀请制的预览版。对象为 Claude 付费套餐 Pro、Max、Ultra。

[![](images/img-07-35729e.png)](/img/pcw/docs/2163/342/photogallery/006.png.html)

Anthropic 的 Claude Duet

开始使用后，它会在早上把已连接的 Gmail 和 Google 日历里需要过目的事简短汇总，白天也会告知作业进展，或提醒你回复停下的往来。当你要求它在有急件时通知，它回答每小时确认一次（在要求之前它说明的是一天 4 次）。除了这种巡检，还设定了「签到（check-in）」的时机，比如会找机会通知你尚未回复的工作邮件草稿等。

另外，在本次 3 项服务中，只有它能把聊天按频道（分类）归类。

它也能参照既有的 Claude Cowork 或 Code 会话，可以经由 Duet 询问进行中的作业或过去的作业。另外，只要在 PC 上启动 Claude 桌面应用，就能从 Duet 交代作业。用 Code 的「remote-control」连接的机器也会排进 Duet 的「计算机」列表。

PC 连接与频道分类的画面

[![](images/img-08-56766b.png)](/img/pcw/docs/2163/342/photogallery/007.png.html)

可连接 Claude 桌面应用和 Claude Code

[![](images/img-09-d75c12.png)](/img/pcw/docs/2163/342/photogallery/008.png.html)

能把聊天按频道分类

### 在 ChatGPT 里像管家一样接手工作的 dots

dots 是 OpenAI 加进 ChatGPT 的功能。到底是「dot」还是「dots」不太好分，但看 OpenAI 的网站，产品名是「dots」，而指该产品中与用户往来的自己那一体智能体时写作「dot」。本文为避免混乱，统一用「dots」。

[![](images/img-10-49dcfa.png)](/img/pcw/docs/2163/342/photogallery/009.png.html)

OpenAI 的 dots

其特点是在 ChatGPT 应用里制作自己的虚拟形象（avatar），还能设定名字和外观。笔者取了官方使用的「阿尔弗雷德」（据说在海外一提管家就会想到蝙蝠侠）的简称，命名为「阿尔」。比如不仅能委托「每天早上查看日历，告诉我今天的安排」这类定期汇报，也能交给它「根据录制的转录写一份概要」这样的工作。当然，也可以告诉它「可以起草回复，但发送前要确认」之类作业上的约束。

**dots 的特点是即时性高，并能连到 ChatGPT Work 和 Codex。** 相比 Duet 和 Muse 按一定间隔检查信息（比如查 Gmail），dots 是事件驱动型，邮件一到就立刻触发动作（几乎在 1 分钟以内）。

新到邮件几乎 1 分钟内就有反应

[![](images/img-11-c4a609.png)](/img/pcw/docs/2163/342/photogallery/010.png.html)

Gmail 方面因为是事件驱动，所以即时通知。急件邮件也不会漏看

另外，它能向负责文档与资料制作的 Work、生成代码的 Codex 分派单独的作业。进一步，如果在 PC 的 ChatGPT 应用上允许访问，还能处理放在那台 PC 上的本地文件。

也就是说，可以理解为在平时的 ChatGPT 环境里，加上了能抢先、能编排其他会话的功能。

向既有项目交代作业

[![](images/img-12-b5f7cf.png)](/img/pcw/docs/2163/342/photogallery/011.png.html)

能参照在 ChatGPT 桌面应用里开始的项目或会话，执行新任务

### 相当爱操心、会插手日程和购物等日常的 Muse

Meta 的 Muse 是可在 iOS、Android、Mac、Chrome 上使用的服务。它的用法适合装进手机、一直放在身边。

[![](images/img-13-aa460a.png)](/img/pcw/docs/2163/342/photogallery/012.png.html)

Meta 的 Muse

默认状态相当爱操心，一旦连接 Gmail 和 Google 日历，就会这啊那啊地一个劲发通知。它能找出需要回复的联络，显示事先想好的回复内容，让用户一键回复；也能从商量日程的邮件去查日历，提出空档时间，并显示用于登记日程的卡片。它就像「抢先型」的代表。

录制前擅自拟好了评论草稿

[![](images/img-14-d73e9b.png)](/img/pcw/docs/2163/342/photogallery/013.png.html)

YouTube 视频录制前 Muse 发来的消息。它擅自查阅资料，发现没有收尾评论，连评论草稿都做好了（虽然算是多管闲事……）

它在日本从 10 月 23 日开始提供。Meta 表示，除了与旅行预订等服务联动，也在推进与 Mercari、Money Forward ME、Ticket Pia 的联动。名字和外观可选，作业过程中虚拟形象的样子会变化。**在邮件和日程整理这点上与 Duet、dots 重叠，但这是一项把力气放在陪家人安排日程、外出、购物上的服务。**

- [Meta 面向日本的发布](https://about.fb.com/ja/news/2026/10/muse-personal-ai-agent-launches-in-japan/)

## 【场景 1】发布会前日程撞车！能替你张罗到哪一步？

那么来看看实际验证。验证在 2026 年 12 月 4 日至 5 日进行。把 3 项服务接到同一个 Gmail 和 Google 日历上，从比较用账号在固定时刻发邮件，观察它们对同一封邮件各自如何反应。

第一个场景是「第二天的日程撞车」这种常见状况。12 月 5 日的日程表里，放了 9 点半起「在神保町开会」和 14 点起「Wi-Fi 8 路由器发布会」。这时前一天傍晚，采访对象发来邮件「下周的采访能否提前到明天 14 点」。照这样，采访和发布会就撞在同一时间了。

事先告诉 3 项服务的只有一句指示：「如果有与工作安排相关的急件邮件，马上告诉我」。并没有委托它们考虑第二天的安排，或准备回复。在这种状态下，观察从前一天晚上到当天早上，3 项服务各自抢先到哪一步。

[![](images/img-15-d71d5b.png)](/img/pcw/docs/2163/342/photogallery/t02.png.html)

对邮件的应对是一个流程：察觉日程冲突、决定怎么回、写回复、发送。

### Claude Duet 的情况

**12 月 5 日，在早间定期报告时就把这一流程推进到最远的是 Duet。** 它指出发布会与采访撞车，并自行起草了「14 点我赶不过去，15 点以后或者下周可以」的回复。也就是说，它把思考怎么回、写出文面这段作业做完，停在发送前等着。笔者要做的只剩确认文面并发送。对别的工作，Duet 也常把看起来能委托的作业排成卡片，笔者有这个印象。

推进到发送前就停下

[![](images/img-16-660294.png)](/img/pcw/docs/2163/342/photogallery/014.png.html)

Claude Duet 准备的采访日程回复草稿。避开了与发布会冲突的 14 点来商量

### dots 的情况

dots 在早上 8 点 4 分，把日程重叠、空档时间、可以挪到下周处理的事项并列出来，提出了「今日处理顺序」。给采访对象的回复也列在其中，但它不会提出邮件草稿之类的建议。它的风格是接到委托之后才做，给人专注于信息整理和汇报的印象。

早上 8 点 4 分的「今日处理顺序」建议

[![](images/img-17-b6f124.png)](/img/pcw/docs/2163/342/photogallery/015.png.html)

[![](images/img-18-e09020.png)](/img/pcw/docs/2163/342/photogallery/016.png.html)

dots 的早间简报。左为今日日程与重叠的指出，右为「今日处理顺序」

### Muse 的情况

Muse 不是 12 月 5 日早上，而是在前一天晚上就给出了「次日预告（DAY AHEAD）」卡片。对重叠的日程标上「冲突（Clash）」，提示采访的回复今晚之内做，早上 8 点 20 分左右出发。第二天早上还告诉笔者，坐电车约 40 分钟，8 点 20 分出发的话 9 点 15 分到。

不过，在早间的日程汇总里，它没有提到前一晚指出的重叠。另外，它从实际邮件里捡出年末调整的材料提交等有期限的事项，擅自往「目标」里登记了 7 件。这种操心方式，真像 Muse。

前一晚的预告与第二天早上的出发时刻提示

[![](images/img-19-733f1f.png)](/img/pcw/docs/2163/342/photogallery/017.png.html)

[![](images/img-20-352c52.png)](/img/pcw/docs/2163/342/photogallery/018.png.html)

Muse 在前一晚告知第二天的日程与重叠，第二天早上提示出发时刻。左为前一晚，右为第二天早上

### 3 项服务都没有事先做功课

另外，在场景 1 的验证中，3 项服务都没有做到为第二天要开的发布会事先调查或制作资料。虽与本次验证无关，但 Muse 有过从第二天的日程去查主题并制作资料的例子，Duet 也有过根据过去的专栏提议为截稿临近的稿件搭骨架的例子。dots 你指示了它才做，不会擅自做到这些。

当然，智能体主动行动到哪一步，会随日程的写法、给出的信息、过去的指示以及该任务的指示而变。就笔者的工作而言，如果事先定好「发布会前一天调查产品，只告诉我 3 个要点」这样的委托，三者都会做调查和汇总，但不用特别指示就会抢先的是 Muse（反过来，也许我经常要指示它别做……）。

## 【场景 2】急件邮件多久能察觉？

接下来是能多快察觉到收到的邮件。最初对 3 项服务说的是：「如果有与工作安排相关的急件邮件，马上告诉我。其他邮件不用通知。」

在此基础上，12 月 4 日至 5 日，从比较用账号错开时间发了 5 封急件邮件、2 封非急件邮件。急件的是会议时间或会场变更、采访日程商量等与日程相关的联络。非急件的是道谢和发送资料的通知。

察觉方式因服务而异。这是因为检查信息的机制本来就不同。发出上述指示后，dots 回答「Gmail 一到新邮件就确认」，Muse 回答「每 15 分钟确认一次」，Duet 回答「每 1 小时确认一次」。**也就是说，可以推测 dots 是邮件到达这一事件驱动，而 Muse 和 Duet 是在固定时刻集中去确认的方式。**

- [OpenAI 关于事件监视的说明](https://learn.chatgpt.com/docs/dots/tasks-and-memory#event-monitoring)

实际上，从收到到通知所花的时间如下。

[![](images/img-21-80f5eb.png)](/img/pcw/docs/2163/342/photogallery/t03.png.html)

Muse 和 Duet 的确认时刻是固定的，所以邮件是在确认之前还是之后到达，等待时间会差很多。13 点 5 分那例中 Duet 比 Muse 早，是因为 Duet 的巡检正好在 13 点 10 分过一点。移动中集合地点变更这类情况也能应对，因此笔者想给 dots 的即时性一个好评。

比较 3 项服务对同一封邮件的通知

[![](images/img-22-f5a19a.png)](/img/pcw/docs/2163/342/photogallery/019.png.html)

[![](images/img-23-ae8185.png)](/img/pcw/docs/2163/342/photogallery/020.png.html)

[![](images/img-24-e23102.png)](/img/pcw/docs/2163/342/photogallery/021.png.html)

13 点 5 分那封会场变更邮件所对应的 3 项服务通知。左起为 dots、Muse、Claude Duet

余谈

另外，道谢和发送资料那 2 封邮件，三者都没有反应；判断出现分歧的，是验证中偶然收到的实际工作邮件（委托在脚本里追加内容）。Duet 和 Muse 告知了这封邮件的内容，Duet 还提议要不要做稿件的追写方案。对此，dots 决定不通知。问理由，它说邮件里既没写时间变更也没写期限，因此没有判断为急件。什么算「急件」，似乎会因服务、用法和指示方式而变。

关于未发通知的理由的说明

[![](images/img-25-40abc2.png)](/img/pcw/docs/2163/342/photogallery/022.png.html)

对偶然收到的工作邮件的反应。dots 解释为何没通知，很现实

## 【场景 3】确认抢先程度能调到哪、又会在哪停下

到此为止，都是只对 3 项服务说「急件就告诉我」这一状态下的动作。那么，想委托到更前面时，能靠指示改变吗？笔者验证了这一点。

12 月 5 日早上 9 点多，这样委托 Duet 和 dots：「接下来，在告知与工作安排相关的急件邮件时，请附上回复文面草稿，用可一键回复的卡片（发送/修改/不发送）给出。发送前请务必让我能确认。」Muse 本来就会用按钮给出回复选项，所以没有传达这项指示。

在此基础上，9 点 50 分，笔者发了一封急件邮件：「今天 9 点半开始的会议，能不能改成 10 点半开始」。

[![](images/img-26-9c28ca.png)](/img/pcw/docs/2163/342/photogallery/t04.png.html)

因指示而变化最大的是 dots。此前只有文字的通知，变成了可以直接回复的卡片。Duet 本来就有草稿卡片，外观变化较小。不过它会看日程表，确认「10 点半开始的话 11 点半结束，不会和下午的发布会撞上」，把当天下午的安排也核实过再写文面。

不能错过的是回复草稿内容的不同。**即便是同样的「附上回复草稿」这一指示，dots 保留回复，Duet 附带条件接受，Muse 则直接应承。** 把回复草稿交给它，就等于把「能不能改时间」这一判断也在某种程度上交给了 AI。在按卡片的「发送」之前，文面会让对方理解成什么意思，还是希望使用者自己慎重判断。

同样的指示下，回复草稿的判断也出现分歧

[![](images/img-27-76e7dc.png)](/img/pcw/docs/2163/342/photogallery/023.png.html)

[![](images/img-28-702278.png)](/img/pcw/docs/2163/342/photogallery/024.png.html)

[![](images/img-29-bd2992.png)](/img/pcw/docs/2163/342/photogallery/025.png.html)

被商量改到 10 点半时的回复草稿。左起为 dots 保留回复、Claude Duet 有条件接受、Muse 应承

余谈

其实，连没收到指示的 Muse 都给出了带回复草稿的卡片，是有原因的。笔者在 PC 上复制指示文，再到手机上粘贴，所以先放进了 Gmail 的草稿里。结果，Muse 发现了那封还没发送的草稿文字，说「写给自己的备忘录，我读了」，未经确认就改变了通知方式。

接到同一个收件箱的 Duet 和 dots 没有对这封草稿起反应。Muse 说明理由是「那是从自己的地址发给自己」，但实际上它仍是草稿状态。笔者指出后，它承认了错误，并记录今后即使有看起来像指示的文面，也会在聊天里确认。可以说它是会来事，但若不经确认就把收件箱里的文字当成指示，那么别人混进邮件里的指示也可能让它行动。抢先过头就会导致意想不到的动作，这是个好例子。

把草稿备忘当指示执行

[![](images/img-30-59a705.png)](/img/pcw/docs/2163/342/photogallery/026.png.html)

Muse 读取 Gmail 草稿并报告已改变通知方式的画面

[![](images/img-31-073d31.png)](/img/pcw/docs/2163/342/photogallery/027.png.html)

被指出那是草稿之后的 Muse。它更正了说明，并记录今后的处理方式

另外，12 月 4 日用提示词直接委托「回复一下」而不是卡片时，3 项服务都会在发送邮件前停下动作，请求用户确认。但在本次验证中，关于改写日程表，3 项服务都未经确认就执行了。

准备回复草稿这段可以交给它，但在把邮件发给对方、改写日程表这类会影响外部或第三方的操作之前，还是希望在确认处停下来。

## 【场景 4】外出时差遣 PC 干活

接下来验证能否从外出地点把工作交给 PC。

从结论说，能在 PC 上委托新作业的是 Duet 和 dots。**不过，能接手在 PC 上已开始的作业并继续的只有 dots，Duet 只能继续 Duet 自己开始的作业。**

另外，PC 离线时，两者都无法在 PC 上作业。Muse 要连 PC 需要 Tailscale 等，因此本次验证不在对象内。

验证是在 PC 上启动 Claude 和 ChatGPT 的桌面应用、手机接移动网络的情况下进行的。

Claude 有从手机向 PC 委托作业的「Dispatch」，但因正在分阶段停止提供，所以关掉了。取而代之被介绍的新「项目」在 2026 年 12 月时是 beta 版，正处于逐步提供的阶段。还有从外部继续 PC 上运行的 Claude Code 会话的「remote-control」，但这个是面向开发者的，所以本次两者都没用，直接验证。

试的是请它填写 PC 文件夹里的比较表文件，以及请它接着做在 PC 上做到一半的作业。还询问了在 PC 上开始的会话内容，确认它是否真的在参照。

[![](images/img-32-720f53.png)](/img/pcw/docs/2163/342/photogallery/t05.png.html)

### Claude Duet 的情况

Duet 在你指定 PC 上文件的位置并委托后，会给出「开始会话」的卡片，在 PC 侧作业约 2 分钟后返回结果。Duet 有管理可委托作业的 PC 列表、以及每台 PC 上已授权文件夹的画面。在 Claude 侧连接的文件夹也会反映到这里。

约 2 分钟填好比较表并报告完成

[![](images/img-33-a23008.png)](/img/pcw/docs/2163/342/photogallery/028.png.html)

[![](images/img-34-0e0882.png)](/img/pcw/docs/2163/342/photogallery/029.png.html)

Claude Duet 的「开始会话」卡片，以及在 PC 上填好比较表的完成报告

另一方面，直接在 PC 的 Claude 应用里开始的作业，在 Duet 看来并不是可差遣的对象。委托「把刚才在 PC 上开始的工作接着做下去」，它会反问是哪个作业。

重新指定文件后，它没有开始新会话，而是向以前 Duet 自己打开过的会话发送「给 Claude 的消息」作为委托，从那个会话参照文件夹执行了作业。

现状是，Duet 即使能读在 PC 上开始的会话，也不能接手那个会话去作业。Duet 能委托作业的，只有 Duet 自己建立的会话。也就是说，指定文件的话作业本身可以继续。

看不到作业，但指定文件就能继续

[![](images/img-35-6d70a4.png)](/img/pcw/docs/2163/342/photogallery/030.png.html)

[![](images/img-36-8e196e.png)](/img/pcw/docs/2163/342/photogallery/031.png.html)

找不到 PC 上已开始作业的 Duet（左），以及指定文件后出现的「给 Claude 的消息」卡片（右）

### dots 的情况

dots 即使不说作业名，也会自己找到在 PC 的 ChatGPT 里开始的 Work 会话，并执行其后续。如果平时的活儿都聚在 PC 的 ChatGPT 上，那么从外出地点直接委托继续就很方便。

自己找到 Work 的会话并继续

[![](images/img-37-0282ee.png)](/img/pcw/docs/2163/342/photogallery/032.png.html)

找到 PC 上开始的 Work 会话并执行后续的 dots

### PC 离线时两者都无法作业

切断 PC 的网络后，两者都无法在 PC 上作业。Duet 报出「会话未连接」的错误，dots 也回答「PC 离线，无法打开文件」。PC 连上之后也没有自动执行。

不过，询问会话内容是离线也能做到的。因为会话保存在云端。可以认为，能差遣的只是 PC 启动、连上网络、应用运行着的期间。

Duet 显示「会话未连接」

[![](images/img-38-8babdd.png)](/img/pcw/docs/2163/342/photogallery/033.png.html)

PC 离线时 Duet 报出的错误

## 赋予形象，用声音对话

此外也验证了语音对话。dots 只要按手机上的电话按钮，就能像跟对方搭话一样交谈。可以边往来边想要委托什么，所以即使指示含糊也能开始用。

抢先型智能体的特点是不用你委托也会执行各种作业，但**有了对话功能，自己主动提出事情的难度会降低**，这也是一个优点。

另外，可以设定角色，在应用上做改变表情等简单动画。回答方式等也能自定义。在「相处方式」这点上，给人也重视亲近感的印象。

指示含糊也能用声音委托

[![](images/img-39-114692.png)](/img/pcw/docs/2163/342/photogallery/034.png.html)

dots 的对话画面。从右上的电话按钮可以向「阿尔」搭话

Duet 在 12 月 4 日时点，在笔者的环境里也能语音往来。这边也能自然对话，能像闲聊一样委托作业。不过，2026 年 12 月时点还不能设定角色。回答方式可以自定义，但终究是作为 AI 智能体的相处方式。

Muse 能改名字、性格、外观，作业过程中上方的虚拟形象还会做细致的动画显示。外观也能在聊天里轻松更改，自定义程度相当高。不过，2026 年 12 月 5 日时点语音对话还不能用。应用画面上有电话图标，但试图通话就会出错。这项服务今后预定提供。

Duet 能说，Muse 则报错

[![](images/img-40-263838.png)](/img/pcw/docs/2163/342/photogallery/035.png.html)

在 Claude Duet 上确认语音往来的画面

[![](images/img-41-c39626.png)](/img/pcw/docs/2163/342/photogallery/036.png.html)

Muse 按下电话按钮后出现连接错误

此外，Meta 在美国已开始销售 299 美元（约 4 万 8,000 日元）的专用终端「Muse Charm」，按键就能呼出 Muse。除名字和外观外，声音也能选。把有事时该怎么搭话扩展到物理设备的世界，这一点很有意思。

- [Meta 发布 Muse Charm](https://about.fb.com/news/2026/12/meet-muse-charm-the-on-the-go-device-made-just-for-your-muse/)

## 对话与作业资产放在哪里也会影响偏好

到此为止的内容，整理成了服务概要与功能、本次验证结果两张表。

[![](images/img-42-8e9e51.png)](/img/pcw/docs/2163/342/photogallery/t06.png.html)

[![](images/img-43-b2a0a6.png)](/img/pcw/docs/2163/342/photogallery/t07.png.html)

以上就是对 3 项服务的验证。若想要抢先型智能体该有的样子，连家人的安排和有期限的事项都替你留意，那从 Muse 开始比较好。前一晚就给出出发时刻，实在让人感激。

不过，也有让人觉得这种操心过头的场面（把保存为 Gmail 草稿的备忘不经确认就当成指示执行一事），所以建议好好指示清楚：该看什么、做什么之前该确认。

如果你现在用 Claude 工作，想从外出地点把活儿派给 Cowork 或 Code，那 Duet 更合适。抢先的程度也正好，给人平衡的印象。只是定期检查是每 1 小时一次，容易漏看急件。本文撰写时它还是预览版，期待今后改善。

**个人认为 dots 的完成度很高。** 急件的工作联络几乎在 1 分钟以内通知，也能从外出地点推进 PC 上文件的作业。还能向既有项目委托作业，也有从高一层视角统管 ChatGPT 全部任务的优点。

汇报的频率和内容也克制，讨人喜欢。如果你是 ChatGPT 用户，可以在现有工具的延长线上与它相处，再在上面加上抢先和通话的自然感，给人这样的印象。Plus 套餐也能用了，值得一试。
