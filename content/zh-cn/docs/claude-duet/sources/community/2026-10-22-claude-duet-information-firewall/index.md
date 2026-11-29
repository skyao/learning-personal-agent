---
title: "Claude Duet：Anthropic 的智能体信息防火墙"
linkTitle: "信息防火墙分析"
date: 2026-10-22
originalTitle: "Claude Duet: Anthropic's Information Firewall for Agents"
sourceUrl: "https://www.techrounder.com/ai/claude-duet-proactive-agent-race/"
author: "Vipin PG"
publisher: "TechRounder"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-11-29
tags: [安全, 隐私]
products: [claude-duet]
---

{{< source-info >}}

**收录说明**：检索补收（发布于 10-22，前几轮未收）；直接下载全文，删去作者头像、文中的相关文章插播与文末分享区，头图下载到 images/。文中称 1Password 集成“即将推出”是 10-22 时的说法，已被 2026-11-05 的 1Password 官方支持文档取代。原文全文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：作者 Vipin PG 依据 Anthropic 已公布的材料分析 Duet 的安全设计：敏感信息分两级处理，信用卡号与政府证件号的分享请求直接拒绝，健康与个人财务信息只在明确指示下放行；审批走与 Claude auto mode 相同的分类器，Anthropic 公布的同类部署数据为 1 万次真实工具调用中误判率 0.4%、52 次过度主动行为中漏判 17%，作者注明 17% 是对另一部署的推断、并非 Duet 的实测；凭证沿用 Managed Agents 的设计，Duet 不直接接触密码与登录令牌，支付经 Link 或 Shop Pay 以单次卡完成；提示注入方面，输入端探针与输出端分类器两层防御，作者指出能读写邮件的智能体一旦被注入即构成外泄通道；文末列出四项未证实之处：敏感信息分类器是否检查检索到的上下文、Duet 安全有无独立测试、预览结束后的价格与额度、后台任务的连接器对等。

**保留理由**：已收资料中唯一一份系统梳理 Duet 安全架构的独立分析，含四智能体审批模式对照表与 17% 漏判率的出处辨析。

---

Claude Duet：Anthropic 的智能体信息防火墙

阅读时间：8 分钟

发布于 2026 年 10 月 22 日下午 2:19 IST

深度解析

10 条参考文献

![Claude Duet](images/img-01-efbb32.webp)

Anthropic 的主动型智能体（proactive agent）借用了 Claude Code 的审批关卡（approval gate），而该关卡已公布的漏判率是 17%。Duet 安全设计中更强的部分，来自它接触不到的东西。

Claude Duet 于 2026 年 10 月 21 日作为候补名单制研究预览版（waitlisted research preview）上线，面向拥有美国 Claude 账号的 Pro 和 Max 订阅用户，可在 iOS、Android 和 claude.ai 上使用。它运行在 Opus 5.5 之上，位于一台自带浏览器的云端电脑（cloud computer）中，每天早上发送简报，按固定间隔检查已连接账号，并以文档、表格、演示文稿或仪表盘的形式把完成的工作交还给你。不收取额外费用，消耗与聊天相同的五小时与每周额度。

大多数首发报道描述的是产品本身。本文关注的是 Anthropic 围绕它构建的东西：一种由数据类别、经纪凭证（brokered credentials）与分类器裁决的审批（classifier-judged approvals）组成的信息流设计。对照 Anthropic 自己公布的数字，这个设计在一处比演示所呈现的更强，在另一处则更弱。

## Duet 是什么

有三种行为定义了这款产品。晨间简报（morning brief）汇总各个已连接应用中发生的事情。全天候监测（all-day monitoring）只在需要你做决定时才发消息给你。任务交接（task handoff）是指你描述一项工作，工作在你关闭应用或合上笔记本电脑后继续进行，最后你拿回一件成品。

界面与这种形态相匹配：一个主对话线程，外加可选的、共享记忆的主题频道，一个用于进行中工作的 Tasks 标签页（Tasks tab），以及一个成品落地的 Make 标签页（Make tab）。Anthropic 称，Duet 通过 Claude Marketplace 可接入 6,000 多个连接器（connectors）与插件。发布演示主要用到了 Gmail、Slack、QuickBooks、Stripe、Gusto、DocuSign、HubSpot、Canva 和 Shopify。

Anthropic 是为「手头事情多到顾不过来的专业人士和小企业主」打造它的，而不是为开发者。这与 Claude Code 服务的买家不同，也解释了下文提到的几项限制。

## 十周内的第四个常驻智能体

早期报道称 Duet 是七周内的第三个常驻智能体（always-on agent）。实际上它是第四个。xAI 于 2026 年 8 月 11 日发布了 [Grok Bot](https://x.ai/news/introducing-grok-bot)，其常驻智能体拥有自己的电脑，只在需要批准时才回来找你。Meta 于 9 月 8 日发布了 [Muse](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/)，这是一款运行在专用安全虚拟机（dedicated secure virtual machine）上的个人智能体，在发送电子邮件或购物前会先征求你的同意。OpenAI 于 9 月 29 日发布了 [dots](https://openai.com/index/introducing-dots/)，配备云端电脑与浏览器，可通过 ChatGPT、Slack 和 Teams 使用。

Duet 在 Grok Bot 之后 71 天、dots 之后 22 天到来。「七周内三个」这种说法，只有把 xAI 排除在外才成立。

四个常驻智能体，同一种架构

| 智能体 | 实验室与上线时间 | 工作运行位置 | 审批模式 |
| --- | --- | --- | --- |
| Claude Duet | Anthropic，2026 年 10 月 21 日 | 自带浏览器的云端电脑 | 动作分类器（action classifier）加固定禁令 |
| dots | OpenAI，2026 年 9 月 29 日 | 自带浏览器的云端电脑 | 用户可编辑的允许、询问或阻止规则 |
| Muse | Meta，2026 年 9 月 8 日 | 专用安全虚拟机（VM） | 网络边界处的 Sentinel 智能体 |
| Grok Bot | xAI，2026 年 8 月 11 日 | 自己的电脑 | 行动前审批 |

四个实验室在十周内趋同于同一种形态：一台云端电脑、一个聊天界面和一个审批关卡。这看起来像是一种共享的设计共识，因此审批设计上的差异值得仔细解读。

## 信息防火墙

[公告](https://claude.com/resources/articles/claude-duet)描述了一个专用分类器（classifier）与安全系统提示词（safety system prompt），检查每条消息，防止敏感信息泄露。它定义了两个层级。

分享信用卡号与政府证件号码的请求会被直接拒绝。健康信息与个人财务信息只有在明确指示下才会放行。这是一种数据类别模型（data-class model），而不是权限提示，它针对的是一种真实存在的故障：一个会读邮件、发消息的智能体，会不断决定事实发往何处，而常见的问题正是某个好心办坏事的操作把错误的细节转发给了错误的收件人。

有两点缺失。Anthropic 没有说明分类器只检查外发消息，还是也会检查它检索到的上下文，也没有公布这项控制的误报率或漏报率。公告还把这项工作描述为正在进行中，承诺「在未来几天内」提供更强的保护。本周写文章的人，描述的都是这项控制的第一个版本——而供应商仍在调校它。

## 审批关卡是一个漏判率为 17% 的分类器

Duet 的审批走自动模式分类器（auto-mode classifier），Anthropic 称其为保护 Claude 与 Claude Code 免于采取你未要求步骤的同一道防线。2026 年 3 月的[工程文章](https://www.anthropic.com/engineering/claude-code-auto-mode)解释了它的工作原理。

一个服务器端提示注入探针（server-side prompt-injection probe）会在工具输出进入上下文之前对其进行筛查。随后，一个对话记录分类器（transcript classifier）根据屏蔽规则（block rules）、环境信任边界（environment trust boundary）与用户意图，对每个拟议动作作出判断。一个快速的单令牌（single-token）阶段会过滤掉简单的情形，只有被标记的动作才会进入思维链复核（chain-of-thought review）。

对一家供应商来说，这些数字异常具体。在 10,000 次真实工具调用中，已部署的流水线产生了 0.4% 的误报率（false-positive rate）。在 52 次真实的过度主动行为中，它漏掉了 17%。在 1,000 次模拟外泄尝试中，它漏掉了 5.7%。

17% 来自这样的情形：分类器看到了某个动作，却错误地认为早先的同意信号覆盖了它更大的影响范围，于是裁决模型泛化了同意。

两项设计选择决定了故障模式。助手的话语与工具结果在分类前会被剥离，因此智能体无法靠说话蒙混过关。同样的剥离也意味着，分类器无法判断某个参数来自你的提问，还是凭空编造的。后备措施是升级：连续三次拒绝，或累计拒绝二十次，就会把决定交给人工。真正能接住一连串漏判的，是这一层，而不是分类器。

Anthropic 没有发布任何针对 Duet 的评估，因此把 17% 套用到 Duet 上，是从一个同类部署作出的推断，而不是对这款产品的实测。这是目前能公开获得的最好的数字。

## Duet 永远接触不到的凭证

Duet 沿用了 Claude Managed Agents（托管智能体）的凭证设计，因此它永远不会直接看到你的密码或登录令牌。[帮助中心文档](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet)比发布文章更具体：当某个网站要求输入密码时，你在自己设备上的一个单独表单中输入，密码直接进入浏览器，设计上不会进入你与 Duet 的对话。

支付是更强的设计。购物通过 Link by Stripe 或 Shop Pay 进行，每次购物使用一张限定于已批准金额的单次卡（one-time card），你的真实卡号不会被共享。这是一种支付令牌架构（payment-token architecture），而不是提示词层面的防护，因此即使模型被完全攻破，它依然有效。

有两个注意事项。1Password 集成被列为「即将推出」，因此评论者立刻视为坏主意的那个密码管理器联动尚未上线。另外，即使你批准，几类操作也被禁止：交易证券、在账户之间转移资金，以及访问他人的账户。这些固定禁令比任何分类器都更严格地限定了影响范围。

## 提示注入，用 Anthropic 自己的话说

帮助中心直言不讳：Duet 会读取他人撰写的内容，例如电子邮件与网页，而这些内容可能包含意在误导它的指令。它还补充说，没有任何防御是完美的，这也是需要审批才能执行重要操作的原因之一。

结构性防御有两层。输入端探针（input probe）会在工具输出看起来像劫持内容时向智能体发出警告，输出端分类器（output classifier）对动作作出最终裁决，因此一次注入必须同时独立击败这两层。Anthropic 指出，其[浏览器使用研究](https://www.anthropic.com/research/prompt-injection-defenses)是这项工作的来源，其 [Opus 5.5 页面](https://www.anthropic.com/claude-opus-5-5)称，该模型在 Gray Swan 基准测试中与 Fable 5.1 并列提示注入成功率最低。

一个能读入站邮件、又能发外发邮件的智能体是一个双向通道，因此一次成功的注入是一条外泄路径，而不仅仅是一个糟糕的答案。结构性缓解措施很窄：不能打电话，不能给他人发短信，发送电子邮件须经批准，支付只能通过限定额度的单次卡。

## 汇总的注意事项

访问范围比「今天就能用」更窄。你需要 Pro 或 Max 订阅、美国账号和邀请，按批次放行，没有保证的日期。Team 与 Enterprise 目前被排除在外，候补名单与你提交的邮箱绑定，该邮箱必须同时与你的 Claude 账号以及手机上的 Apple 或 Google 登录相匹配。

用量是最尖锐的实际问题。Duet 以与聊天相同的速率消耗相同的五小时与每周额度，后台检查也计入额度，Anthropic 警告说，你可能比只用聊天时更快达到额度上限。获准加入时包含一次完整的额度重置，覆盖两个窗口，有效期至 2026 年 11 月 30 日。

能力限制决定了你可以托付什么。没有模型选择，不能观看或接管浏览器，检查按固定间隔运行，因此紧急事项可能在两次检查之间溜走。Duet 看不到你的全部项目，也看不到任何本地文件，对已有 Claude 作品的访问是只读的。Microsoft 365 尚未提供，Slack 可用但有限制，Link 与 Shop Pay 存在于 Duet 内部，而不是连接器目录中。

对考虑退出的人来说：断开某个应用的连接会停止未来的访问，但来自先前对话的信息记忆会被保留。Anthropic 还承认，Duet 可能误读某个对话线索，或误判紧急程度，像订票这样的个人琐事比工作任务表现更弱。

## 一套能限制损害的连接与撤销顺序

按风险由低到高的顺序连接。日历（Calendar）与 Drive 最先接入，用于提供上下文。Gmail 其次，如果你想要晨间简报。Slack 最后接入，因为它既可读又可写，且明确受到限制。

资金类连接器只与钱包路径一起接入，而不是与存储的卡一起接入：Stripe 用于读取发票，任何购物都由 Link 或 Shop Pay 以限定额度的单次卡处理。第一周不要接入健康与财务信息，并把明确指示关卡当作一个有待验证的设计主张来对待。

查看两个让行为可读的界面：Tasks 标签页查看需要你输入的内容，以及来源行（provenance line）——Duet 会在那里标明某个数字背后的电子邮件、文件或电子表格。留意第一次拒绝。亲眼见过一个分类器拒绝某件事，比在发布文章里读到它更能说明问题。

在三个地方撤销，因为它们是相互独立的。在 Claude 设置中断开应用连接，在「设置」→「记忆」中关闭搜索（Search）与引用聊天（reference chats）功能，以停止对过往聊天的搜索，并在 Duet 内移除钱包连接。

## 仍未证实之处

还有四个问题悬而未决。敏感信息分类器只检查外发消息，还是也会检查检索到的上下文？它的错误率是多少？没有任何已公布的内容。Anthropic 之外的任何人测试过 Duet 的安全性吗？供应商提到了红队、一次外部渗透测试与 [HackerOne 覆盖](https://hackerone.com/anthropic)，但不存在任何独立报告，而且赏金范围是整个 Anthropic，而不是专门针对 Duet。预览结束之后，价格与额度会怎样？重置赠礼于 11 月 30 日到期。后台运行会获得连接器对等（connector parity）吗？先从 Microsoft 365 开始。

早期报道中流传的一个说法站不住脚：定时运行不能使用自定义连接器。有记录的限制是 Microsoft 365 不可用、Slack 有限、固定间隔检查以及对 Claude 作品的只读访问。更强的版本缺乏一手来源，应视为未经证实。

[Hacker News 上的讨论帖](https://news.ycombinator.com/item?id=50186037)在阅读时已有 341 分、303 条评论，其中包含了最尖锐的质疑：这些智能体很受欢迎，却没有明显的使用场景，而且它们会从所能触及的任何上下文中强行挤出相关性。同一帖子里的一位 dots 用户提供了目前能获得的最公正的对比证据，称赞了频道监测，认为编码能力很差。这个品类的价值看起来很窄，而且与渠道相关。

Duet 的安全故事是真实的，但分布并不均匀。支付令牌与固定禁令是结构性的，无论模型作何决定，它们都有效。审批关卡是概率性的，它从另一个部署继承了 17% 的漏判率，背后没有任何已公布的 Duet 评估。信息防火墙是最有趣的控制，也是记录最少的。在 Anthropic 公布其错误率之前，诚实的解读是：Duet 比没有关卡的智能体更安全，但比「先征求你的同意」这句话所暗示的更不可预测。
