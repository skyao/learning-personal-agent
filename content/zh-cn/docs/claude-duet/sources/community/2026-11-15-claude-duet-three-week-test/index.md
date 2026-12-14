---
title: "Claude Duet：一直在身后的智能体"
linkTitle: "Duet 三周长测"
date: 2026-11-15
originalTitle: "[Always-on agents] Claude Duet: the agent that's got your back"
sourceUrl: "https://airegeneration.substack.com/p/always-on-agents-claude-duet-the"
author: "Ulysse Rajim"
publisher: "AI [re]Generation（Substack）"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-09
tags: [实测评测, 持续执行, 记忆与上下文]
products: [claude-duet]
dateNote: "发表日在窗口外（11-15），属本轮检索新发现的回填。"
---

{{< source-info >}}

**收录说明**：Substack 文章，经 api/v1/posts/<slug> 取 body_html 抽取，与页面正文逐段核对一致。文中「Officially, Duet is only available in the US for now」一句在 11 月 25 日四国扩张后已过时，照录原文；作者位于法国却获邀，与当时官方口径不一致，照录。原文全文存于本目录的 original.md，网站上不显示。

**内容摘要**：作者 10 月 21 日加入候补名单、次日获邀，此后近每日使用 Duet 三周，记录了晨间简报、频道与任务面板的用法和六步设置方法。Duet 曾主动提醒他漏邀一位次日会议的参与者，依据是他未打开的一封 Gmail 通知里客户附言的要求，作者称这是第一次有智能体在无人要求时指出他的疏漏。作者请 Duet 估算三周节省的时间，Duet 回复约相当于一周的工作量，同时计入约 5 小时返工（主要是他自己重做的幻灯片）；一次周度复核后 Duet 关闭了 17 项任务。文中亦写 Duet 的短板：看不到本机文件与本地 Cowork、Code 会话，作者用 Google Drive 文件夹作变通；Duet 在用到 75% 周限额时会提醒，预览期 Pro 得 3 次、Max 与 Ultra 得 1 次限额重置。作者把 Duet 的工作方式概括为「near the loop」（只在关键节点回来），并认为可完全委托的日常工作归 Duet、需要精细打磨的工作仍归 Cowork。

**保留理由**：已收资料中第一份三周每日使用的长测，包含「漏邀参与者被主动发现」这一已收资料中没有的一手实例与可核数字（17 项任务关闭、约 5 小时返工）；六步设置法与「near the loop」分工亦为新内容。

---

【常驻智能体】Claude Duet：一直在身后的智能体

11 月 12 日，我原定与一位潜在客户开一场 Microsoft Teams 会议，但当我尝试加入时，却一直卡在加载画面。Microsoft 当时正遭遇一场影响 70 多个国家 Outlook 和 Teams 的[全球故障](https://www.aljazeera.com/news/2026/11/13/microsoft-hit-by-global-outages-what-happened-and-why)。

有意思的是，就在同一天，Anthropic 开始推出 [Claude 会议（Claude Meetings）](https://claude.com/resources/articles/claude-meetings#:~:text=join%20your%20video%20calls%20as%20a%20visible%20participant)，它可以让 Claude 加入视频通话，并在对话过程中处理文档和白板。两天前，Anthropic 还发布了 [Claude 表格（Claude Sheets）](https://claude.com/resources/articles/sheets-whiteboards-data)和 [Claude 白板（Claude Whiteboards）](https://claude.com/resources/articles/sheets-whiteboards-data)，直接向 Microsoft Office 套件发起挑战。

当然，时间上的巧合也许只是巧合，但我觉得有意思的是，就在同一天，我们看到在位者遭遇了一场重大故障，而挑战者开始亮出一整套全新的办公套件。

无论如何，我认为像 Claude Duet 这样的工具，以及类似的 AI 智能体，无疑将成为那个新「办公套件」的一部分（它已经是我自己的办公套件的一部分了）。Duet 是 Anthropic 的常驻智能体（always-on agent）。它是一个持续运行的智能体，全天候可用，即使用户不在线也能在后台工作，并持续跟进长期任务。它[于 10 月 21 日以研究预览（research preview）的形式推出](https://claude.com/resources/articles/claude-duet)（附带候补名单），媒体报道很少，但我认为这是过去几个月里的一件大事。

测试 Duet 三周后，我的看法是：**每家 AI 公司都在寻找与常驻智能体协作、把工作完全托付给 AI 的合适形态，而 Anthropic 可能已经借助 Duet 找到了答案。**

阅读时间：约 15 分钟。

（如果你是第一次读这个系列，[第 1 部分](https://airegeneration.substack.com/p/always-on-agents-part-1-a-guide-to)解释了什么是常驻智能体，不过不读它也能跟上本文。）

## Claude Duet 快速导览

Duet 是独立于 Claude 的一款应用。它可用于 iPhone、Android、网页版（claude.ai/duet）以及 Claude 桌面应用（本文截图均来自网页版）。

目前，Duet 是一项研究预览，包含在 Anthropic 的个人付费方案（Pro、Max 和 Ultra）中，需加入候补名单。Anthropic 表示[计划之后把 Duet 带到 Team 和 Enterprise 方案](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet#:~:text=It%20isn%27t%20available%20on%20Team%20or%20Enterprise%20plans%20yet%2C%20and%20we%20plan%20to%20bring%20it%20to%20those%20plans%20later.%20Access%20opens%20in%20waves%2C%20and%20features%20can%20change%20during%20the%20research%20preview.)。

Duet 使用你的 Claude 账号，因此你在 Claude 中已有的记忆、技能和已连接应用（电子邮件、日历、Slack 等）从第一条消息起就可用，无需额外设置。

**Duet 背后的理念很简单，却颇为精妙。**Anthropic 没有再叠加一层复杂性，而是选择创建一个独立应用、配上简洁的界面，同时利用你已有的 Claude 上下文。既然它能接触到所有已连接到 Claude 的内容，Duet 从第一天起就对我和我的工作了解得足够多，足以发挥作用。

这也正是这类智能体的主动性大放异彩的地方：Duet 能够根据它对我的了解，建议相关的新任务。我随后可以选择其中有帮助的任务，Duet 便在后台、在云端它自己的电脑上处理这些任务。之后，它会在每个任务的专属面板中向我汇报或请我指示，我可以在那里给出反馈或把任务标记为完成。

下面的截图展示了它的样子。我的频道（channels）在左侧（1），与 Duet 的对话在中间（2），任务面板（Tasks）在右侧（3）。

[![](images/img-01-03222a.jpg)](https://substackcdn.com/image/fetch/$s_!BGRO!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F8079239a-a8d0-4ef6-82d4-2e0e0fc8b7c9_3200x2214.png)

*网页版 Duet（人名已模糊处理）。*

当我请 Duet 做某件事时，它会创建一个任务，也就是一个新的对话串（thread）。所有这些对话串都会显示在任务面板中，按状态排序，因此很容易看出 Duet 完成了什么、还在做什么、以及在哪里等我回复。我暂存起来以后做的任务在「待办（To do）」下面，再往下，面板按每个频道列出任务。

与 Grok Bot（xAI 的常驻智能体）那种创建多个智能体的做法不同，你是为每个项目或工作领域创建频道，就像在 Slack 里一样。Duet 的另一个独特功能是：比一条消息更长的产出会以工件（artifacts）的形式返回（文档、演示文稿、设计、仪表盘或页面），你可以打开、编辑和评论它们。

**Duet 也不只是等我开口。**每天早上，它会就我的任务和已连接应用中的重要事项发送一份简短简报，然后每隔几小时再检查一次这些应用。当有新情况出现（一封电子邮件、一条 Slack 消息、它监控的网站上的变化），Duet 会作出反应并建议新任务。

在第 2 部分（Part 2）中，我用「人在环路中（human in the loop）」这幅图来[描述三种与 AI 智能体协作的方式](https://airegeneration.substack.com/p/always-on-agents-part-2-putting-always#:~:text=the%20agent%20does%20the%20work%20and%20you%20are%20only%20consulted%20at%20key%20moments)。

当我在环路中（in the loop）工作时，我与 AI 一步一步一起完成工作。我就是这样使用 Claude Cowork（Anthropic 的桌面智能体）的，我在[之前的一篇指南](https://airegeneration.substack.com/p/working-with-claude-part-3-claude)中介绍过它。当我脱离环路（out of the loop）时，智能体完全自行工作，我事后只读它的报告。

Duet 是为我所说的「贴近环路（near the loop）」工作方式而生的。智能体完成工作，只在关键时刻回来找我——需要做决定时，或有结果要展示时。

对于某些任务，Duet 甚至是在人类脱离环路的情况下工作。例如，定时任务会自行运行，Duet 只在完成时通知我。

下面的图展示了我的一些任务在这三个层级上的分布。

[![](images/img-02-5cf71a.jpg)](https://substackcdn.com/image/fetch/$s_!w-Re!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F76a8dc7b-ccdd-4d8f-a542-8f2fbf9aa12b_3200x2222.png)

*我的一些任务，按我的参与程度排列。Duet 覆盖外面的两个环。*

## 我喜欢 Duet 的地方

Duet 给我的感觉与其他我试过的常驻智能体不同。如果要用几个词来形容，我会说：有品位、令人愉悦、善解人意（译注：原文为 "aware"，此处按「体察用户需求」理解）、能力出众。下面是我最喜欢它的几点：

- **它懂得什么重要。**Claude Opus 5.5 为 Duet 提供动力，这一点显而易见。Duet 标记的内容、它主动提出承担的任务，其相关性让我印象深刻。我总会想「是的，这说得通」，而以前的 AI 工具给出的建议可不是这样。有时，Duet 甚至感觉比常规 Claude 应用里的 Opus 5.5 还要聪明。
- **消息简短，切中要点。**Duet 用自然的语气写作，感觉就像在和一位聪明、值得信赖的同行交谈。（消息简短部分是我的功劳，因为我在指令里加了 "less is more"（译注：意为「少即是多」）。）
- **界面极简。**我觉得这款应用用起来很舒服，几乎有种「禅意」。Duet 有浏览器、自己的电脑、连接器（connectors）和技能，但大多数这类控制项都隐藏在主界面之外，这让 Duet 比 Claude Cowork 更易用、更不「拥挤」。
- **什么都不会丢。**正如我们[之前讨论过的](https://airegeneration.substack.com/p/lets-talk-about-context-debt)，人类的注意力如今成了瓶颈，因为智能体产出成果的速度比我们审阅的速度更快。Duet 是第一个着手解决这个问题的界面。它把已完成的任务保留在「待审阅（Ready for review）」列表中，直到我把它们标记为完成，甚至还会提醒我有哪些任务尚未审阅。

[![](images/img-03-0c738f.jpg)](https://substackcdn.com/image/fetch/$s_!QT4c!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F5e8a0350-3111-44c9-bc13-459697891947_1630x2550.png)

*Duet 的一份晨间简报，以及它建议承担的任务（客户名称已模糊处理）。*

与其他我使用的工具相比，Duet 在质感上不同之处在于它的主动性。

我第一次真正注意到这一点时，正在几个频道里同时处理几项任务。在其中一个频道，Duet 告诉我，我忘记给第二天的一场会议添加一位参与者。我完全不记得客户提过这个要求，也没收到过相关的电子邮件。我心想「啊哈，它大概是出现幻觉了」，就没理这条消息。

会议开始前几小时，Duet 坚持说我需要邀请这个人，于是我问它的依据是什么。结果发现，我从未打开过一封普通的 Gmail 通知，那封通知说客户已接受我的邀请。客户在那封通知里加了一条附言，请我把这个人加进会议。

Duet 是对的，而我漏掉了这件事。**这是第一次有 AI 智能体正确地发现了我的一个疏漏，并在我什么都没问的情况下告诉我。**此后在我的其他一些事务中，这样的事又发生了几次。

就在那时，我突然意识到，AI 智能体在工作场所可能很快就会比人类更可靠。

比起其他一切，这正是 Duet 让人觉得可靠的原因——就像一位在身后支持你的同事。

## 三周省下约 40 小时

10 月 21 日申请加入候补名单后，我第二天就获得了 Duet 的使用权限，此后几乎每天都在用。三周后，我想估算一下它帮我省了多少时间，于是问了 Duet：

*Estimate how much time you have made me save since I’ve started using Duet (22nd Oct). Be thorough.*

（译注：意为「估算一下自我开始使用 Duet（10 月 22 日）以来，你帮我省了多少时间。要全面细致。」）

Duet 回顾了自开始以来我们在每个频道里做过的所有事情，给出了这样的回答：

[![](images/img-04-b28248.png)](https://substackcdn.com/image/fetch/$s_!n56O!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F4176afe5-ff54-4c67-bd11-05f6fa393f23_2308x1752.png)

*Duet 对三周里为我节省时间的估算（客户名称已模糊处理）。*

Duet 还计入了约 5 小时因返工损失的时间，主要是我自己重做的幻灯片，并且有几项交付物它没有计入节省的时间（译注：原文为 "it gave no credit to several deliverables"，此处按「未把几项交付物计入节省的时间」理解）。

**三周里，Duet 大约完成了一周的工作量，而这些工作我本来是没有时间做的。**常驻智能体实际上正在把工作周延长到我们自己工作的时间之外。

如果你已经在使用 Duet 或其他常驻智能体，也可以试试同样的提示词。

## 开始使用 Duet

本节是我自己设置过程的逐步说明，共六步。如果你还没有 Duet 的使用权限，可以继续读下去，了解会是什么样子（其中几个技巧也适用于一般的 Claude），或者跳到下文的[缺点与我的收获](https://airegeneration.substack.com/i/224950755/the-drawbacks-and-what-i-still-use-cowork-for)。

### 1. 获得使用权限

你需要 Pro、Max 或 Ultra 方案才能加入候补名单，候补名单在 [Duet 的页面](https://claude.com/product/claude-duet)上。官方说法是，Duet 目前仅在美国提供。我在法国，却不知怎么获得了使用权限（我可不会抱怨！）。**所以，如果你有付费方案，我鼓励你加入候补名单，无论你身在何处。**

11 月 13 日，Duet 团队负责人 Karan Ahuja[表示](https://x.com/ahuja_karan/status/2121332990836163033)，候补名单上的每一位美国订阅者都已收到邀请，更多国家应该「很快」跟进。

在预览期间，Duet 包含在这些方案中，[无需额外付费](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet#:~:text=at%20no%20extra%20cost)。（Anthropic 尚未说明之后是否仍是如此。）

不过，Duet 确实与 Claude 共用相同的使用限额。就我的经验而言，Claude Opus 5.5 在大多数任务中消耗的 token 不算多，但 Duet 每天在后台运行好几次，累积起来就不少了。当你达到周限额的 75% 时，Duet 会提醒你。

如果你有付费方案并能使用 Duet，这里有一个小提示：在 Claude 的「设置 > 用量（Settings > Usage）」中查看你是否获得了使用限额重置。在预览期间，Anthropic 会免费提供重置次数（Pro 方案 3 次，Max 和 Ultra 方案 1 次）。

### 2. 连接合适的工具

在 Duet 之前，我一直不愿把 Gmail 和日历连接到 AI，因为对于分享给这些工具的内容，我更愿意谨慎行事。但我逐渐意识到，**AI 智能体的实用程度与它拥有的上下文数量成正比**。于是我抱着姑且一试的心态，决定把 Claude 连接到我的电子邮件，希望以隐私换取更强能力的这笔交易最终证明是值得的。

注意：Duet 没有自己的连接器。它实际使用的是 Claude（网页版或桌面应用）中已设置的连接器，所以要在那里把你的账号添加到 Claude。

Duet 还可以搜索你在 Claude 中的过往对话，只要它们不在项目（projects）中，但它看不到你电脑上的文件。

Duet 的设计是在最敏感的操作（如发送消息或付款）之前先征求意见。对于其他事情，它会在无人值守的情况下工作，任务完成后简单确认一下。正因如此，在贴近环路或脱离环路的工作方式下，更要仔细阅读任务完成后的反馈，确保 Duet 没有做错什么或做出意料之外的事。

我不指望每个人现在都能接受这一点。早期采用者（比如我）可能会先尝试这种准自主（贴近环路/脱离环路）的工作方式，并对这些智能体的可靠性进行压力测试，然后大多数人才会跟进。在某种程度上，这让我想起互联网和电子商务的早期，那时用信用卡在线支付被视为危险的事。经过多年和许多安全保障，它才成为安全且非常普遍的事。

还有一个提示：当 Duet 需要访问你已登录的网站（例如 X 或 LinkedIn）时，你可以让它使用 Claude in Chrome 扩展。为此，你需要打开 Chrome 浏览器并保持登录状态。

### 3. 教 Duet 了解你的工作方式

Duet 一开始只有 Claude 记忆中存储的内容，但这往往不足以让它了解你喜欢怎样工作、以及对你来说好的结果是什么样子。

教它就是我所说的「播种（seeding）」或「预热（priming）」智能体，我建议花 10 分钟认真做好这件事。

具体来说，就是给 Duet 几份参考文档，说明如何与你协作。我提供的主要简报是一份「如何与我合作（How to work with me）」文档。你还可以用一份「品味（Taste）」文档来补充它，再加一个小型示例库，展示好的产出是什么样子（来自你之前与 AI 合作的成果）。

**你不需要从零开始写这些文档。**如果你用 Claude Cowork 或 ChatGPT 有一段时间了，大部分素材已经在你过去的对话中了，尤其是那些带来了让你满意的结果的对话。你可以用下面这样的提示词，让工具把它们提炼出来：

*Go through our past conversations and write a concise “How to work with me” brief for another AI agent. Cover how I like answers to be written, my typical feedback, what I correct most often, and a few examples of final results I approved. Quote my own feedback verbatim where you can, and don’t add preferences I haven’t expressed.*

（译注：意为「梳理我们过去的对话，为另一个 AI 智能体写一份简明的『如何与我合作』简报。内容包括我喜欢答案怎么写、我常见的反馈、我最常纠正什么，以及几个我认可的最终成果示例。尽可能逐字引用我自己的反馈，不要添加我没有表达过的偏好。」）

然后读一读这份简报，改掉听起来不像你的地方，再分享给 Duet。

### 4. 创建频道，然后委派

随着工作量增长，频道让 Duet 保持井然有序。我为每个工作领域（项目、销售、内容、行政等）创建了一个频道，并把它们归入三个文件夹：ElevAI、Work 和 Personal。

起初，Duet 在每个频道里能接触到什么，对我来说并不太直观。根据 Anthropic 的说法，[频道共享同一份记忆](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet#:~:text=they%20share%20the%20same%20memory)，但每个频道有自己的对话。因此，在一个频道里，Duet 未必知道我们在另一个频道刚刚讨论过什么。等 Duet 向所有人开放时，这一点可能会改变。

如果你不知道从哪里开始，可以问 Duet。既然它已经对你的工作了解很多，**一个好的开场消息是问它哪些任务对你最有用**。然后选出几项，让 Duet 去处理。

使用 Duet 的一大好处是，它会自行处理任务的组织工作。它在决定是开启新任务还是继续已有任务时非常明智，这让一切保持井井有条。

### 5. 把工件用作动态文档

在我看来，工件（artifacts）是 Claude 生态中最被低估的部分，而 Anthropic 还在不断投入。有了 Duet，它们从静态文档变成了由智能体持续更新的动态文档。

现在我什么都用工件。我的待办清单是一件工件，我用来跟进未结商机的仪表盘也是一件工件。一个有用的技巧是：**把最重要的工件固定下来，然后请 Duet 按计划（每天或每周）更新每一个已固定的工件**。

对工件给出反馈也比以前容易多了。在文档中，我们现在可以在编辑模式下逐行添加评论，或切换到建议模式，直接与 Duet 协作处理文本。

有了几十件工件，事情可能变得有点乱。关键词搜索效果不错，但我也建议采用一套命名规范。我请 Duet 按一种格式（Domain · Kind · Subject，领域 · 类型 · 主题）重命名了我所有的工件。我也鼓励你定期检查自己的工件，把不需要的归档。

[![](images/img-05-34adce.jpg)](https://substackcdn.com/image/fetch/$s_!OwhG!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F75b78d6a-a140-4464-8aec-c8cf829f599b_2306x2944.png)

*使用几天后的我的工件，清理和命名规范实施之前（部分名称已模糊处理）。*

### 6. 每周复核一次所有内容

我喜欢 Duet 的一点是，什么都不会消失，因为已完成的任务会一直留在列表中，直到我把它标记为完成。缺点是，等待复核的任务会随着时间积累起来。

这就是为什么我建议**每周复核一次所有未结任务和工件**。我的主要建议是：把可能不再需要的东西果断归档，让 Duet 保持干净清晰。

我的复核从下面这样的提示词开始：

*Let’s do the weekly review of all my open tasks, channel by channel. For each task, tell me in one line what was done and what you still need from me, starting with the most urgent and important ones. I’ll tell you which tasks to close, which ones need more work or more context, and which ones to park for later. Don’t close or archive anything until I confirm.*

（译注：意为「我们来按频道逐个复核我所有未结任务。每项任务用一句话告诉我完成了什么、还需要我提供什么，从最紧急最重要的开始。我会告诉你哪些任务可以关闭、哪些还需要更多工作或更多背景、哪些先暂存起来。在我确认之前，不要关闭或归档任何内容。」）

上次复核后，Duet 关闭了 17 项任务，并更新了其他任务。这些复核也有助于 Duet 随着时间推移了解我的工作方式，以及我的约束和偏好。

如果你养成任务完成后就关闭的习惯，并充分利用频道，最终会得到一个比 Claude Cowork 干净得多的工作区。

## 缺点，以及我为什么还在用 Cowork

如上所述，所有这些出色的能力都是有代价的，那就是隐私。Duet 如此有用的主要原因在于，它能接触到我的工具和文档。

这并不理想，也不在我的舒适区内，因为对于交给 AI 的东西，我喜欢保守一些。我一般遵循「最小权限（least privilege）」原则，也就是只授予绝对必要的权限，不多给一点。在[最近的网络安全新闻](https://airegeneration.substack.com/p/black-october-the-security-basics)之后，这一点更为重要。我的建议是，只连接 Duet 完成你委派的工作所需的账号，如果某个连接器不打算再用，就把它移除。

另一个缺点，也是一个很大的局限，是**无法接触本地上下文**。Duet 完全在云端运行，这既是优点（它全天候工作），也是不便之处，因为它无法接触我电脑上的文件，也无法接触我在 Claude Cowork 和 Claude Code 中的本地对话。

我尝试设置了一个变通办法：Duet 通过一个 Google Drive 文件夹与我的本地设置交换笔记，该文件夹由一个定时 Cowork 任务每天更新。这有点像取巧，但这是我目前找到的最好办法。Duet 团队[也已宣布](https://x.com/davidsuttonca/status/2118785613436698719)，Duet 现在可以与 Claude Code 会话协作，包括在你电脑上运行的会话。我还需要测试一下，但这可能是更好的变通办法。

第三个缺点是**对工作如何完成缺乏精细控制**。Duet 更适合委派，而非密切协作。当一项工作需要精确调整和多轮反馈时，我仍然更喜欢 Claude Cowork，它让我可以选择模型、投入程度（effort level）、技能和连接器。例如，Duet 为我制作的幻灯片就达不到 Cowork 的水平，而 Duet 简化的界面让人很难知道为什么会得到一个次优的结果。

这就是为什么我现在两个工具都用。Duet 处理可以完全委派的日常工作，在那里，它的记忆、多任务处理和轻重缓急的判断最有帮助。需要更多掌控的工作，比如高度创造性的任务，我留给 Cowork。

最后，Duet 仍在测试中。它有一些小毛病，我预计到全面推出时会被解决。

## 一瞥下一代工作用 AI 智能体

我认为 Duet 也显示了 Anthropic 的发展方向。它的 IPO 申请文件中有一节叫[「Claude 作为虚拟协作者（Claude as a Virtual Collaborator）」](https://www.sec.gov/Archives/edgar/data/2130357/000162828026067168/anthropicpbc-sx1.htm#:~:text=Claude%20as%20a%20Virtual%20Collaborator)。文件中没有明确提到 Duet，所以我是在字里行间推断，但目标似乎是创造能够加入劳动力队伍的虚拟员工，可能早在 2027 年初就会实现。

Duet 并不会取代 Claude Code 或 Claude Cowork（它复用 Claude 中已有的设置）。在我看来，它是我们未来与这类虚拟协作者共事所用界面的最初一瞥。

我们以前在软件开发领域见过这种转变。2025 年 11 月（是的，仅一年前），Claude Code 这类 AI 编程智能体开始真正派上用场。一年后，有了 Duet，我感觉「AI 同事（AI coworkers）」也真的开始派上用场了。

目前，Duet 仅作为个人智能体提供。凭借它的频道，Duet 看起来已经有点像一个人机团队协作的 Slack，所以如果 Anthropic 打算把它做成「多人模式（multiplayer）」，我一点也不会惊讶。我猜想，下一阶段将是成群的智能体在同一个界面里与我们一起工作。而 Claude 工件（Claude Artifacts）和 Claude 白板（Claude Whiteboards）无疑展示了这个界面可能的样子。

就我而言，三周之后，我能看到 Duet 成为我的主要工作工具之一。
