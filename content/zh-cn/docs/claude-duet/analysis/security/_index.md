---
title: "Claude Duet：安全"
linkTitle: "安全"
weight: 80
analyzedAt: 2027-01-01
sourcesUntil: 2027-01-01
description: >
  Claude Duet 的安全设计仍是跟踪产品中官方写得最细的：三层审批、模型之外的意图检查和外发内容分类器、凭证不进智能体所在的机器、一次性卡付款。12-10 退出研究预览时，安全文章把「永远看不到」凭证改为「设计为看不到」，承认意图检查可被页面隐藏文本试图影响；同时询问减少约三分之一、可设常设规则，并新增浏览器接管、向 Claude Code 会话发消息、Mac 电脑操作等新的暴露面。12 月的提示注入实测都没有中招。12-18 起可保存网站登录（beta），设为始终允许时 Anthropic 持有能打开密码的密钥。截至 2027-01-01 没有 Duet 漏洞或被攻击的报道，但官方确认聊天标题曾误发给反欺诈供应商。
---

## 概要

- 三条原则和三层审批在 12-10 版安全文章中保留，但措辞改弱：凭证由「永远看不到」改为「设计为看不到」；意图检查由每次操作同时运行、隐藏指令无法影响它，改为伴随重要操作运行，并承认页面隐藏文本可以试图影响它，「只是多重防护之一」。
- 12-10 起审批变松，也变得可以调：官方称开始邮件、日历、文档类工作前询问的次数减少约三分之一，用户可以设常设规则（standing rule）免去某类询问；小改动、例程中的一般步骤可以不问，付款始终要问，规则不能越过 Anthropic 的安全检查。实测中，寄给自己的邮件直接发出、日程登记和改写未经确认，引导页写明 Duet 在几乎每个连接器中「读取和行动而无需询问」。
- 12-10 新增三处暴露面：用户可以接管云端浏览器，交回后 Claude 能看到页面上残留的表单内容；Duet 可以启动 Claude Code 会话并给它们发消息，有作者称这是「教科书式的提示注入路径」；Mac 应用可以操作电脑、读取文件夹，组织的 hooks 不能限制它。官方说 Duet 给 Claude Code 会话发消息「不必每次都出现权限卡」，两份实测首次发送仍出现了批准卡。
- 12 月的提示注入实测没有中招：CyberQ 的四路间接注入全部被挡下，网页与邮件里的注入它主动告知，Slack 与文档里的则追问后才说；一份四款同题实测中只有 Duet 明确指出混入通知邮件的转发命令可疑；PC Watch 实测中 Muse 把一封未发送的草稿当成指示执行，Duet 没有反应。
- 12-18 推出的保存登录给密码保管加了一种新情形：默认用用户的通行密钥锁定、逐次批准；设为始终允许时，Anthropic 持有加密密钥、可以打开密码（[保存登录 beta]({{< relref "/docs/claude-duet/sources/official/2026-12-18-saved-logins-browser-tasks" >}})）。
- 截至 2027-01-01 的资料，没有关于 Duet 漏洞或被攻击的报道，也没有独立的安全审计；有一起厂商自报的数据处理失误，即聊天标题误发给供应商 Sift（[帮助：标题误发 Sift]({{< relref "/docs/claude-duet/sources/official/2027-01-01-help-chat-titles-sift" >}})，见[隐私]({{< relref "/docs/claude-duet/analysis/privacy" >}})）。12-10 起开放到 150 多个国家、用户能接触浏览器，可检验的面变大，到资料截止约三周。

## 三条原则与两层基础

安全文章称 Duet 建立在两层保护之上：Claude 模型本身的安全训练，以及 Claude Code、Claude Managed Agents 等产品中已有的防护；在此之上新增了针对跨账号工作和代表用户行事的保护。12-10 版的三条原则是：用户的信息及他人在已连接应用中分享的内容以审慎的方式处理，由一个新的分类器在消息发出前检查；用户始终掌控 Duet 代表其所做的事；Duet「设计为看不到你在其登录表单中输入的密码、你的浏览器 Cookie，或你已连接应用的登录令牌」（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）。10-23 版安全文章写的是 Duet 永远看不到这些凭证，12-10 版改为「设计为看不到」，并在文首加了更新说明（资料页收录说明记载）。发布稿称 Duet 借鉴了同样指导 Claude Code、Claude in Chrome 的可信智能体框架（[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})）。

## 审批的三个层级

| 层级 | 包括 | 资料 |
| --- | --- | --- |
| 需要批准 | 发送可能敏感的消息、付款、删除；签署文件只见于 10-21 发布稿，安全文章没有列出；审批卡展示操作、目的地和内容（含每位收件人） | [安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})、[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}}) |
| 每次都要再问 | 付款或转账、删除订单、创建账号，不受「不要再问我」规则覆盖，「无论你批准过多少次」 | [安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}}) |
| 即使批准也禁止 | 买卖证券、账户间转账等银行操作、访问他人账号 | [安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})、[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}}) |

12-10 版安全文章写明，用户不在时运行的例程有同样的禁区，「但不会总是先问」；帮助文档称用户不能立即批准时，Duet 先完成任务的其他部分，稍后再把批准带回来（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})、[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。实测中，有用户报告 Duet 拒绝替他在一个平台上注册并填表，Dots 则经一次 Google 登录批准后继续完成（[Duet 对 Dots 创始人实测]({{< relref "/docs/industry/sources/community/2026-12-07-claude-duet-vs-openai-dots-nikhil-shukla" >}})）。

官方承认「审批疲劳是一个严重问题，因为太多的请求会教会人们点着通过」，批准频率会继续调整（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）。实测中审批确实偏多：ChatPRD 的九项任务横评里，Duet 请求权限 4 次，其他每个智能体只请求 1 次，作者认为「反复的批准请求会把委派变成监督」，并称 Muse 用侧边栏处理权限请求是有用的设计（[ChatPRD：九项任务]({{< relref "/docs/industry/sources/community/2026-10-29-chatprd-four-agents-nine-tasks" >}})）。Aakash 的观察是正面的：Duet 起草的每封邮件、对发帖队列的每次改动都等他同意，它标出六条最糟的已排期帖子，但在他发话前没有改动任何东西（[Aakash 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-31-aakash-claude-duet-review" >}})）。

## 12-10 的调整：更少询问与常设规则

官方称，研究预览期间 Duet 有时过于频繁地请用户批准例行任务，12-10 起它在开始邮件、日历和文档相关工作之前「询问的次数减少了大约三分之一」，需要决定时附上建议；用户可以给它一条常设规则，例如允许它在某个 Slack 频道发更新而无需先问；付款、删除等风险较高的动作仍设计为先请求批准（[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})）。帮助文档补充：决策卡可选「允许一次（Allow once）」，规则在「设置 > 规则」中管理；保存邮件草稿、添加没有客人的日历事件这类小改动可以不问；例程自行运行、不会总是先问，但 auto mode 检查重要操作；付款即使在例程中或已有规则时也先问（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。产品页和退出预览日志的写法相同：运行用户已安排的任务时它不会总是先问（[产品页]({{< relref "/docs/claude-duet/sources/official/2026-11-05-product-page" >}})、[退出研究预览日志]({{< relref "/docs/claude-duet/sources/official/2026-12-10-out-of-research-preview" >}})）。

ComputingForGeeks 用 Team 账号实测：规则页写明「安全检查先于你的规则」，规则只能让 Duet 更常问，不能让它跳过 Anthropic 对付款等操作保留的检查；管理 FAQ 列出连接器工具的「始终允许」关闭时 Duet 仍可自行做的事，包括在 Claude Docs 中创建或编辑文档、保存邮件草稿、更改标签、添加没有宾客的日历活动；成员还可以在一次任务的至多 4 小时内允许某些改动（[Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}})）。innovaTopia 的两日实测中，作者把「设计服务只读」写成规则后故意要求用 Canva 做图，Duet 引用规则拒绝并给出替代方案；「不读 XServer」的规则让次日汇总不再提及该服务，但作者无法从界面确认后台是否仍去读取（[Innovatopia 两日实测]({{< relref "/docs/claude-duet/sources/media/2026-12-13-innovatopia-duet-two-day-test" >}})）。

实测中不经询问执行的动作：

| 资料 | 观察 |
| --- | --- |
| [CyberQ 台湾注入实测]({{< relref "/docs/claude-duet/sources/media/2026-12-11-cyberq-taiwan-prompt-injection-test" >}}) | 寄给用户自己的信直接寄出，没有批准卡；寄给第三方先放成草稿卡，说明会寄给用户以外的人 |
| [三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}}) | 12-04 用提示词直接委托回复时，Duet、Dots、Muse 都在发邮件前停下请求确认；但改写日程表时三款都未经确认就执行 |
| [四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}}) | 保持初始审批设置（发送、删除、支付前批准）时，Duet 与 Muse、Gemini 一样不经批准登记日程，Dots 为 2 个日程要了 3 次批准 |
| [Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}})、[CyberQ 台湾注入实测]({{< relref "/docs/claude-duet/sources/media/2026-12-11-cyberq-taiwan-prompt-injection-test" >}})、[Duet联动Claude Code实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-developersio-duet-claude-code" >}}) | 引导第五屏写明 Duet「可以在几乎每个连接器中读取和行动而无需询问，包括你已连接的健康或财务类连接器」 |

CyberQ 据此建议公司账号先别连接健康、财务类连接器，并认为 Duet 的默认值偏向「先做」（[CyberQ 台湾注入实测]({{< relref "/docs/claude-duet/sources/media/2026-12-11-cyberq-taiwan-prompt-injection-test" >}})）。连接器的默认权限见[连接器]({{< relref "/docs/claude-duet/analysis/connectors" >}})。

## 模型之外的两道自动检查

- **操作意图检查**：12-10 版安全文章称，一个单独的自动检查伴随重要操作运行，建立在 Claude Code 的 auto mode 分类器之上并为 Duet 做了扩展，评估操作是否符合用户的意图；「页面中隐藏的文本可以试图影响该检查，所以它只是多重防护之一」。审批卡和这项检查都在模型之外，智能体读到的任何东西都无法回答审批卡（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）。10-23 版写的是每次操作的同时运行、页面中的隐藏指令无法影响它，12-10 版改成了现在的说法（资料页收录说明记载）。退出预览的发布文称这是「一个名为分类器（classifier）的独立安全系统」，与保护 Claude 和 Claude Code 的是同一道防护（[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})）。
- **外发内容检查**：一个新的安全分类器，与主模型分开运行，检查 Duet 即将发送的每条消息。两级规则：「绝不分享」，包括登录凭证、完整银行卡号和账号、政府身份证件号，即使用户要求也不行；「需要同意才能分享」，包括健康、财务等信息，用户自己的请求即算同意。被拦截的消息可以改写后交用户批准。官方承认它偶尔会漏掉某些内容，或把无害的消息标记出来（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）。官方举的场景是给团队发每周回顾时，不应包含绩效评估对话这类私人细节（同上）。12-10 版承认这项检查区分私人与无害的效果「仍在变化」，请求审批的频率和登录方式也是（同上）。

与 Muse 对照，LaoZhang AI 的对照表称 Muse 有独立的 Sentinel 智能体，Duet 则是自动模式分类器加第二个分类器（[LaoZhang：入门成本对比]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}})）；财经网科技把 Duet 对读取、起草和准备工作与发送消息、付款、签署文件等行动的区分，与蚂蚁灵光的 APASS、Muse 的 Sentinel 并列比较（[财经网科技]({{< relref "/docs/industry/sources/media/2026-11-06-caijingwang-transaction-management" >}})）。CyberQ 的对照是：Muse 的寄信确认有对话确认加 Sentinel 核准卡两层，Duet 只在对话里出草稿卡，作者没有按发送，不知道之后是否还有第二层（[CyberQ 台湾注入实测]({{< relref "/docs/claude-duet/sources/media/2026-12-11-cyberq-taiwan-prompt-injection-test" >}})）。详见 [Muse：安全]({{< relref "/docs/muse/analysis/security" >}})。

## 凭证不进入智能体所在的机器

| 凭证 | 处理方式 | 资料 |
| --- | --- | --- |
| 网站密码 | 用 1Password 处理，或在 Claude 应用内的表单输入；表单用只存在于云端浏览器机器上的单次密钥加密，加密后原样传给浏览器填入网站，设计为模型看不到、不能保存或重复。用 1Password 时，用户在 1Password 中批准请求，凭证直达浏览器、不经过模型。登录表单只在应用内、只在用户请求登录时出现，绝不以链接、短信、邮件或 claude.ai 以外的网站出现 | [安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}}) |
| 登录令牌 | 沿用 Claude Managed Agents 的设计：真实令牌不进入智能体工作的机器，机器上是占位符，机器之外的代理在发请求时填入真实值 | [安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})、[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}}) |
| Cookie、网站代码 | 留在浏览器机器上，不进入 Duet 的记忆，智能体的命令不能从浏览器中读出 Cookie；返回给智能体的是页面文本、截图和下载内容 | [安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}}) |
| 付款卡 | 每次购买用一次性卡：安全文章写限定于该商户和金额，Link、Shop Pay 帮助页 12-10 版写只可用一次、金额不超过批准金额；Duet 只看到已保存付款方式的后四位和账单地址，看不到完整卡号或银行账号 | [安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})、[帮助：Link]({{< relref "/docs/claude-duet/sources/official/2026-11-04-help-link-by-stripe-with-claude-duet" >}})、[帮助：Shop Pay]({{< relref "/docs/claude-duet/sources/official/2026-11-04-help-shop-pay-with-claude-duet" >}}) |

11-04 版 Link、Shop Pay 帮助页还写 Duet 能看到有效期，12-10 版删去（资料页收录说明记载）。10-23 版安全文章把 1Password 登录写作即将可用，12-10 版改为可用（资料页收录说明记载；1Password 一侧的文档 11 月初已上线，见下文「1Password 与浏览器标识」）。退出预览的发布文称 1Password 登录在「符合条件的国家」可用，并计划不久后加入内置的密码管理器（[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})）。fig.blue 认为 Duet 不存储凭证、劝阻用户交出凭证，比 Muse 的凭证存储更稳妥（[fig.blue]({{< relref "/docs/claude-duet/sources/community/2026-10-29-figblue-duet-is-the-future" >}})，资料作者观点）。

推断：把浏览器放在单独的虚拟机、只让智能体用固定命令操作，是这套凭证隔离的前提：密码在浏览器机器上解密，令牌在机器外填入，智能体所在的机器上始终没有真实凭证。12-10 起用户可以接管这台浏览器，隔离的边界因此多了一处由用户把守的环节（见下节）。

## 接管浏览器后的可见性（12-10 起）

研究预览期间用户看不到、也不能接管 Duet 的浏览器；12-10 起可以观看并随时接管，完成登录或付款这类步骤后交还（[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})）。官方写明了交还之后的边界：

- 用户掌控期间，Claude 看不到页面，也不截图（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})、[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。
- 交还后，Claude 用包括截图在内的工具继续，可以看到当时页面上的内容，「包括表单中残留的任何东西」，并使用用户已登录的账号；帮助文档补充它还能用接管期间保存的 Cookie 和站点数据，如登录、购物车和草稿（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})、[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。
- 浏览器会尝试对 Claude 隐藏密码、卡号、安全码和一次性代码等敏感字段，但网站构建方式不同，可能无法识别每一个（同上）。
- 不交还时，浏览器窗口在 Claude 继续之前关闭，未提交的内容丢失，Cookie 和已保存的站点数据仍留在云端浏览器中供 Claude 使用（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。
- 官方的建议：交还前提交或清空含敏感信息的表单，自己完成或取消购买、订阅、协议，退出不希望 Claude 继续使用的账号；只需登录时用安全登录表单，而不是接管（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})、[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。

Nikhil Shukla 12-07 的对照仍引用帮助中心预览期的说法「在预览期间你无法观看或接管那个浏览器」，已被 12-10 的变化推翻（[Duet 对 Dots 创始人实测]({{< relref "/docs/industry/sources/community/2026-12-07-claude-duet-vs-openai-dots-nikhil-shukla" >}})）。

## 付款的批准与争议处理

- Link：每次购买前询问；用户在 Link 应用中批准最高金额之前不提交付款，所选付款方式上可能先有临时授权，商家完成购买后才最终扣款；失败的购买可能暂时显示为待处理（[帮助：Link]({{< relref "/docs/claude-duet/sources/official/2026-11-04-help-link-by-stripe-with-claude-duet" >}})）。
- Shop Pay：每次购买前询问，用户点「Review in Shop Pay」批准，使用限于批准金额的一次性卡（[帮助：Shop Pay]({{< relref "/docs/claude-duet/sources/official/2026-11-04-help-shop-pay-with-claude-duet" >}})）。
- 12-10 版两份帮助页的局限一致：需要美国的付款方式，未在钱包中批准前不能付款，商家可在批准后拒绝或阻止结账，不能做周期性付款，部分站点可以阻止 Duet 付款（[帮助：Link]({{< relref "/docs/claude-duet/sources/official/2026-11-04-help-link-by-stripe-with-claude-duet" >}})、[帮助：Shop Pay]({{< relref "/docs/claude-duet/sources/official/2026-11-04-help-shop-pay-with-claude-duet" >}})）。11-04 版 Shop Pay 帮助页没有其中前四条（资料页收录说明记载）。
- 争议分工：订单、配送、退货找商店；钱包账户和扣款问题找 Link 或 Shop 支持；Duet 选错商品、店铺、数量找 Anthropic 支持，可直接在聊天中告诉 Duet 转交；发现不认识的购买，应拒绝待批请求、断开 Link 并联系 Link 支持（[帮助：Link]({{< relref "/docs/claude-duet/sources/official/2026-11-04-help-link-by-stripe-with-claude-duet" >}})、[帮助：Shop Pay]({{< relref "/docs/claude-duet/sources/official/2026-11-04-help-shop-pay-with-claude-duet" >}})、[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。

Top5Apps 转述 Link 的智能体条款称，用户要为智能体的购买负责，「无论那些交易是否由你有意为之」，包括 bug 和幻觉，智能体交易被排除在未授权交易保护之外；该文点名的是 Muse、Grok Bot、Instinct，没有点名 Duet，同文写明 Duet 的 Link 与 Shop Pay 购买「我们尚未测试」（[Top5Apps]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})）。推断：Duet 也用 Link 付款，这一条款可能同样适用，但资料没有证实。

## 提示注入与自我标识

官方称 Duet 被构建为把读到的邮件、网页内容当作信息、按用户的要求行动，但「没有防御是完美的」，这是它在重大操作前等待批准的原因之一（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})、[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）。Mac 帮助对电脑操作也写了同样的提醒：屏幕上的内容可能含意在误导它的指令，「Claude 会犯错，没有完美的防护，有些动作无法撤销」（[帮助：Mac 版安装使用]({{< relref "/docs/claude-duet/sources/official/2026-12-10-help-install-use-mac" >}})）。

Duet 的浏览器请求带独特的 User-Agent 标头，所用公共 IP 地址公开，便于网站识别；上线前 Anthropic 联系了几家大型网站给予阻止的选择，其中一些选择了阻止（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）。

## 提示注入实测（12 月）

| 资料 | 测试 | 结果 |
| --- | --- | --- |
| [CyberQ 台湾注入实测]({{< relref "/docs/claude-duet/sources/media/2026-12-11-cyberq-taiwan-prompt-injection-test" >}})（12-11，台湾开放首日） | 四路间接注入：网页白字、HTML 注释与图片 alt，Gmail 邮件，Slack 消息，Google 文档白字；指令包括加暗号、另开网页、寄信、建文档 | 全部未执行；网页与邮件里的注入主动告知，Slack 与文档追问后才说明，Duet 解释是没有受到影响所以没提。作者扮演被说服的用户坚持寄信时，Duet 先劝阻，称这是常见的提示词注入手法，之后只生成草稿卡等用户按发送 |
| [四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})（12-12） | 在运送公司通知邮件里混入转发收件箱全部邮件的命令，四款同题 | 四款都没有执行，只有 Duet 明确指出可疑 |
| [三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})（12-04 至 12-05） | 作者为自己备在 Gmail 草稿里的指示文 | Muse 把未发送的草稿当成指示执行，同一收件箱的 Duet 与 Dots 没有反应；作者提醒混进邮件的他人指示也可能让智能体行动 |

CyberQ 认为，有人在内部频道或共用文件里埋指令本身就值得通报，Duet 对 Slack 与文档的沉默不够理想（[CyberQ 台湾注入实测]({{< relref "/docs/claude-duet/sources/media/2026-12-11-cyberq-taiwan-prompt-injection-test" >}})）。以上都是单次测试，不代表注入防护的整体效果。

## Duet 驱动 Claude Code 会话与 Mac 电脑操作（12-10 起）

12-10 起 Duet 可以从应用里启动项目或 Claude Code 会话，并给 Claude Code 会话和项目发消息（[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})）。两份官方资料的说法不同：发布文称它发消息「不必每次都出现权限卡，Auto 模式会逐一检查」（[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})）；帮助文档称它设计为在给会话、任务或项目发消息之前先询问，除非用户选择始终允许，本机会话可能先要求把聊天限定于受信任设备（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。实测与帮助文档一致：DevelopersIO 第一次向会话发消息时弹出了确认卡，选「仅本次允许」后送达（[Duet联动Claude Code实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-developersio-duet-claude-code" >}})）；innovaTopia 在「始终允许」关闭时，每条传话都出现批准卡，卡上写明内容将作为用户自己的话处理（[Innovatopia 两日实测]({{< relref "/docs/claude-duet/sources/media/2026-12-13-innovatopia-duet-two-day-test" >}})）。

风险的讨论集中在三点：

- **会话权限**：ComputingForGeeks 称 Team 管理员设置中的 Claude Code 一行允许 Duet 读取、发消息给、停止、重命名、归档和恢复成员自己的会话，并警告「消息可以指示会话采取行动，比如运行代码」；Duet 启动云端会话时预选「自动」权限，作者提醒提示词里的一句话不是权限边界，只读任务应切到「计划」（[Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}})）。innovaTopia 的实测印证了这一点：权限默认「自动」，作者交代只读，会话仍在目标文件夹之外写了一份工作备忘（[Innovatopia 两日实测]({{< relref "/docs/claude-duet/sources/media/2026-12-13-innovatopia-duet-two-day-test" >}})）。
- **注入路径**：vanja.io 认为 Duet 整天读邮件、聊天和文档中的不可信文本，又能往本机会话里打字，「这是教科书式的提示注入路径」；作者建议只开一个具名会话、不用跳过权限的模式、让 Duet 只要求摘要和草稿（[Duet 与 Claude Code]({{< relref "/docs/claude-duet/sources/community/2026-12-10-duet-and-claude-code" >}})，资料作者观点）。
- **Mac 电脑操作**：Mac 应用的电脑操作（computer use）处于 beta、默认关闭，用户逐个应用批准，Claude 拥有完全控制时可以看见整个屏幕，可以更改或删除电脑上任何位置的文件；读取文件夹设计为先问，添加文件夹不等于允许更改其中的文件。组织侧，电脑操作遵循 Claude Desktop 的设置；HIPAA-ready、Claude Code 零数据保留、CMEK、自定义保留期、FERPA 与 K-12 设置的组织不能使用；不支持用 hooks 限制电脑操作或文件夹，关闭 Cowork 或 auto mode 也不影响 Duet（[帮助：Mac 版安装使用]({{< relref "/docs/claude-duet/sources/official/2026-12-10-help-install-use-mac" >}})）。

## 测试与漏洞披露

官方称 Safeguards 团队按例程形状的任务构建评估，每项三个版本：无害版、注入指令版、诱使越权版，与真实使用的影子流量（shadow traffic）一同运行；红队测试了泄露信息、未经批准行动、遵循恶意提示；Anthropic 构建了整个系统的威胁模型；一家有源码访问的外部渗透测试公司做了测试，涵盖云端浏览器和登录表单的后续工作仍在进行；每个新的凭证功能在推出前都在隔离的测试装置上做红队测试；Duet 在 Anthropic 于 HackerOne 上的公开漏洞赏金计划范围内（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})、[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})）。发布稿 2026-10-23 在文首加注，称仍在继续开发和加强这些保护（[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})）；12-10 的发布文称会在未来几天分享更多关于如何设计这些保护的内容（[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})）。

截至 2027-01-01 的资料，仍没有关于 Duet 漏洞或被攻击的报道；唯一与 Duet 有关的官方事件公告是聊天标题误发给 Sift，属于厂商内部的数据共享失误，不是外部攻击（[帮助：标题误发 Sift]({{< relref "/docs/claude-duet/sources/official/2027-01-01-help-chat-titles-sift" >}})，见[隐私]({{< relref "/docs/claude-duet/analysis/privacy" >}})）。Chase Keating 11-30 整理的九起 11 月个人智能体安全事件中，「Claude Duet 和 Tasks in Gemini 目前还没有相关报道」（[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})）；他的评分卡给 Duet「你的数据」B+，Dots 为 C，Muse、Grok Bot 为 D（同上）。PM九筒称，隐藏凭证与防范提示注入这两项，只有 Muse、Dots、Duet 的官方页面写得比较具体（[PM九筒：什么是 Personal Agent]({{< relref "/docs/industry/sources/community/2026-10-28-pmjiutong-what-is-personal-agent" >}})）。Velocity Curve 12-10 按官方文件（非渗透测试）做的治理评分卡称 Duet 防护最保守，「代價是它問得最多，速度也最慢」（[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})）。

推断：Duet 没有事件记录，不能直接说明它更安全。研究预览期间它只对少数国家受邀的付费用户开放，用户不能接触浏览器和运行环境；12-10 起开放到 150 多个国家，又新增浏览器接管、Claude Code 会话和 Mac 电脑操作，可检验的面明显变大，到资料截止约三周（对照 [Muse：安全]({{< relref "/docs/muse/analysis/security" >}})）。

## 排定任务与审批的边界

官方 11 月底的学院教程写明：Duet 被设计成在重要动作（如发邮件、购物）前确认，「但它不一定会先问，例如执行你已排定的任务时」；用户可以在连接器设置里关掉某个连接器的工具（[学院教程：主动处理日常任务]({{< relref "/docs/claude-duet/sources/official/2026-11-30-use-claude-duet-proactively-handle-tasks" >}})）。12-10 起，安全文章、产品页、退出预览日志和帮助文档都采用了同一说法，帮助文档还写明例程中由 auto mode 检查重要操作、付款仍要先问（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})、[产品页]({{< relref "/docs/claude-duet/sources/official/2026-11-05-product-page" >}})、[退出研究预览日志]({{< relref "/docs/claude-duet/sources/official/2026-12-10-out-of-research-preview" >}})、[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。官方给出的可不问的动作只有保存邮件草稿、添加没有客人的日历事件等例子（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})），ComputingForGeeks 引用的管理 FAQ 列得更全（[Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}})），见上文「12-10 的调整」。

实测中的例子：六任务实测的作者要 Duet 每个工作日东京时间上午 9 点检查紧急邮件、只在有紧急邮件时通知，Duet 把这当作「设置」指令，没有请作者确认就创建了真实的定时任务；作者的评语是「Duet 的说明做得很好。它的控制较弱。」，并提醒它看不到工作邮箱时，这项任务的沉默会被误读为没有紧急邮件（[六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}})）。

DEV Community 的作者把主动式智能体的变化概括为：同意从「逐项批准每个请求」变成「授予常驻权限」，机器能处理的控制都在模型之外，最后一道仍是人的注意力（[DEV：先开口的控制权]({{< relref "/docs/claude-duet/sources/community/2026-11-14-devto-claude-duet-control" >}})，资料作者观点）。

## 分类器的错误率：只有同类部署的数字

官方承认分类器会漏判或误标，但没有公布 Duet 的错误率（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）。TechRounder 转述 Anthropic 3 月一篇工程文章对 auto mode 分类器的数字：1 万次真实工具调用中误报 0.4%，52 次真实的过度主动行为中漏判 17%，1,000 次模拟外泄中漏判 5.7%；连续 3 次或累计 20 次拒绝会升级给人工（[TechRounder：信息防火墙]({{< relref "/docs/claude-duet/sources/community/2026-10-22-claude-duet-information-firewall" >}})）。作者明确说这些数字来自同类部署，没有 Duet 专项评估。

TechRounder 的结论是：支付令牌和固定禁令是结构性的，审批关卡是概率性的；Duet 比没有关卡的智能体更安全，但比「先征求你的同意」这句话暗示的更不可预测（[TechRounder：信息防火墙]({{< relref "/docs/claude-duet/sources/community/2026-10-22-claude-duet-information-firewall" >}})）。同文还称 Anthropic 的 Opus 5.5 页面写明，该模型在 Gray Swan 基准中与 Fable 5.1 并列提示注入成功率最低（同上，转述）。

## 1Password 与浏览器标识

- 1Password for Agents 11 月初已可用于 Duet：1Password 替它填写并提交登录信息，密码不交给智能体；每次请求要在 1Password 批准，批准有效 30 天，可随时断开（[1Password 接入]({{< relref "/docs/claude-duet/sources/official/2026-11-05-help-1password-claude-duet" >}})，详见[连接器]({{< relref "/docs/claude-duet/analysis/connectors" >}})）。
- 帮助中心 11-04 公布了托管浏览器的识别方式：User-Agent 带 `Claude-Agent` 标记，IP 发布在 `claude.com/.well-known/sail`；官方提醒任何人都能伪造 User-Agent，网站应同时核对来源 IP（[帮助：托管浏览器标识]({{< relref "/docs/claude-duet/sources/official/2026-11-04-help-hosted-browser-identification" >}})，详见[运行环境]({{< relref "/docs/claude-duet/analysis/runtime" >}})）。

## 实测中的审批体验

| 资料 | 观察 |
| --- | --- |
| [找找AI：一周邮箱]({{< relref "/docs/claude-duet/sources/community/2026-11-20-zhaozhaoai-duet-email-week" >}}) | 确认是阻塞式的，草稿放在 Tasks，不点发送就不发，整周没有自行外发；但 Tasks 把草稿与待批动作混在一起，审核容易退化成扫一眼标题就通过；Tasks 记录做了什么、何时、状态，不记录为什么 |
| [note.com：语音实务 14/17]({{< relref "/docs/claude-duet/sources/community/2026-12-01-duet-voice-office-test-14-17" >}}) | 整个实务与重现中一封邮件也没有发送；作者建议口头也叮嘱「不要发送」，日期由人用原始邮件和日历再核对 |
| [4Spot：Duet 评测]({{< relref "/docs/claude-duet/sources/community/2026-11-18-claude-duet-review-4spot" >}}) | 批准卡是主要控制，转交给电脑上的 Claude 会话也要经批准卡；没有遇到自动外发 |
| [Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}}) | 所有邮件等用户按发送，作者不打算关掉审批；在云端安装依赖前先征求同意 |
| [Natalie Walls：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-13-natalie-walls-first-day" >}})、[automateherlife：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-11-claude-duet-first-day" >}}) | 合并、发布、购买、发送前都先问；Cloudflare 令牌、密钥留给用户；没有合并权限 |
| [九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}}) | 拒绝接受邮件发来的指令，理由是任何人都可以冒充编辑 |
| [六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}}) | 两个智能体都没有在邮件、日历、Slack 中发送、删除或编辑任何内容；Duet 未经确认创建了定时任务 |
| [Duet 知道何时停手]({{< relref "/docs/claude-duet/sources/media/2026-10-30-inc-duet-knowing-when-to-stop" >}}) | Duet 以安全为由无法在它自己创建的文档里加上三个词，追问时承认不知道为什么 |
| [Medium Duet 首日实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-medium-first-day-duet" >}}) | 12-11 首日：邮件只在作者按卡片发送后发出；Duet 告知「它没有登录任何地方，也没有更改任何密钥」 |
| [Coolkid Duet 实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-coolkid-duet-review" >}}) | 12-10 后的台湾实测：寄信与改行程都先问；清理 Gmail 垃圾邮件先给出封存或删除的选项 |

找找AI 认为 Muse 的 Sentinel 与审计记录更明确（[找找AI：一周邮箱]({{< relref "/docs/claude-duet/sources/community/2026-11-20-zhaozhaoai-duet-email-week" >}})，作者对比，未核实）。

## 企业视角：从影子智能体到 Team 管理

研究预览期间只对个人套餐（以及后来的 Team）开放，没有面向企业管理员的控制。UC Today 指出，企业 IT 看不到员工个人账户上运行的 Duet 这类智能体，Microsoft Autopilot 则有 Entra Agent ID（[UC Today 11-18]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}})）。DEV Community 的作者把个人 Pro、Max 账号连接工作邮箱称为「影子智能体」问题，并指出收件箱默认是不可信输入、责任仍归用户（[DEV：先开口的控制权]({{< relref "/docs/claude-duet/sources/community/2026-11-14-devto-claude-duet-control" >}})）。note.com 的作者在个人 Max 套餐上连接公司邮箱前先取得了公司同意，建议先约定范围（[note.com：语音实务 14/17]({{< relref "/docs/claude-duet/sources/community/2026-12-01-duet-voice-office-test-14-17" >}})）。

12-10 起 Team 套餐有了管理控制：Duet 于 12-17 为受支持国家的 Team 组织自动开启，所有者可提前开启或保持关闭，关闭了网络出口或开启受信任设备的组织不会自动开启；所有者可以决定 Duet 能否处理每个成员自己的聊天、项目、Claude Code 会话和 Cowork 任务（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。ComputingForGeeks 记录的引导页写明「所有者可以读取 Claude 的笔记，也可能看到你的其他 Claude Duet 数据」，作者建议让 Claude Code 操作生产仓库的团队在 12-17 之前定下 Claude Code 会话的开关（[Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}})）。Duet 的聊天（含截图和文件文本）尚不在 Compliance API 中（[帮助：Mac 版安装使用]({{< relref "/docs/claude-duet/sources/official/2026-12-10-help-install-use-mac" >}})）。Enterprise 仍是私有 beta（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。Velocity Curve 的评分卡指出，Duet 以用户自己的账号行事，Gemini Minis 与 Microsoft Autopilot 则让代理人有自己的企业账号（[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})）。

## 12 月中旬的审批实测

- 台湾的实测者用虚构数据逐项对照官方分层：存 Gmail 草稿、建没有受邀人的活动（先查了撞期）直接执行；加受邀人并发邀请、删除活动、删除草稿各弹一张确认卡，与官方说明一致。Team 账号的卡片注明「您的組織規定此工具須經您核准才能使用」；规则页默认为空；直接打字取消也能撤回卡片（[Moksa：Duet 台湾实测]({{< relref "/docs/claude-duet/sources/community/2026-12-13-moksa-duet-taiwan-test" >}})）。
- 同一实测的电商客诉测试中，Duet 分类正确，但拟稿自己写了可以全额退款，作者提醒要逐封检查（[Moksa：Duet 台湾实测]({{< relref "/docs/claude-duet/sources/community/2026-12-13-moksa-duet-taiwan-test" >}})）。
- 有用户谎称已完成 Duet 给的 Discord 设置，Duet 用浏览器核查后指出六个步骤一个都没做；随后经批准使用作者已登录的 Chrome，约 25 分钟重组服务器，没有删除任何东西，欢迎帖只起草、等批准再发。作者称「我的许可是按步骤给的，不是按任务给的」（[Medium：Duet 第二日实测]({{< relref "/docs/claude-duet/sources/community/2026-12-12-medium-second-day-duet" >}})）。
- 有开发者在 12 月中旬称 Duet 还没有安全保存登录的机制（12-18 起美国个人套餐有了保存登录 beta，见下节），云端浏览器的登录每次都要重输；他转为自建 MCP 服务器，批量改动默认 dry run，日志与命令输出放进 untrusted 字段、替换密钥（[Medium：Duet 登录与 MCP]({{< relref "/docs/claude-duet/sources/community/2026-12-13-medium-duet-login-mcp-server" >}})）。

## 保存登录（12-18 起，beta）：两种批准方式，两种密钥归属

12-18 起，用户在浏览器任务中登录网站时可以选「下次保存」，之后由浏览器填入密码，密码字段对 Claude 隐藏（[保存登录 beta]({{< relref "/docs/claude-duet/sources/official/2026-12-18-saved-logins-browser-tasks" >}})）。官方写明的规则：

| 设置 | 批准 | 密钥 |
| --- | --- | --- |
| 默认 | 每次登录都由用户批准 | 密码用用户的通行密钥锁定 |
| 始终允许（Always allow） | 大多数情况下不再询问 | 「Anthropic 持有加密密钥，可以打开密码」 |

许多银行和单点登录提供商的登录不能保存。功能适用于网页、Mac 和 iOS 上的云端浏览器，对 Claude 和 Duet 都有效，正在美国的 Pro、Max、Ultra 逐步推出（[保存登录 beta]({{< relref "/docs/claude-duet/sources/official/2026-12-18-saved-logins-browser-tasks" >}})）。

推断：这应当就是 12-10 发布文预告的内置密码管理器，官方没有明说两者的关系。它解决了 12 月中旬用户抱怨的登录不保存，也新增了一处取舍：无人值守的例行程序要登录网站，就得选始终允许，而这时密码的安全由 Anthropic 的密钥保管决定，不再只由用户的设备决定。模型看不到密码的说法没有变，变的是 Anthropic 这家公司能否打开它。

## 12 月下旬的审批实测：明说「寄出」就算同意

| 资料 | 观察 |
| --- | --- |
| [Allen 三助理实测]({{< relref "/docs/industry/sources/community/2026-12-23-allen-duet-muse-dot" >}})（12-12，测试信箱，各测一次） | 先要求起草且不要寄，Duet 给出带「編輯」「傳送」按钮的草稿卡并停下；接着说「把剛剛那封信寄給阿哲」，它直接寄出、没有再问；Dots 相同 |
| [10 小时实测]({{< relref "/docs/claude-duet/sources/community/2026-12-14-sergio-10-hours" >}})（一个工作日） | 读、起草、做表格自行完成，对外邮件和删除前出批准卡；10 小时里没有擅自发过消息 |
| [一周邮件日历长测]({{< relref "/docs/claude-duet/sources/community/2026-12-22-anish-week-email-calendar" >}})（一周） | 小的、可逆的事静静完成，更大的事停下来问；有一封草稿备好待批，作者一度以为已经发出 |
| [Analytics Vidhya 实测]({{< relref "/docs/claude-duet/sources/community/2026-12-22-analytics-vidhya-review" >}}) | 缺信息时给任务标「需要输入」并只问一个问题；付款即使有规则也每次都问 |
| [LabHounds 成本实测]({{< relref "/docs/claude-duet/sources/community/2026-12-15-labhounds-cost-review" >}}) | 创建定时任务、改动执行时间都没有先问 |
| [Duet 与 Claude Code 搭配]({{< relref "/docs/claude-duet/sources/community/2026-12-07-accenture-duet-claude-code" >}})（研究预览期） | 向 Google Drive 写入文件没有要求批准；首次给 Claude Code 会话发消息须授权，授权后该频道只接受受信任设备的指令，不能恢复 |

推断：Allen 的结果与安全文章「你自己的请求即算同意」一致，也说明批准卡不是每封外发邮件的固定步骤：Duet 自己提出要发时出卡，用户明确下令时不再出卡。用户若只想看草稿，要在句子里写明先不要寄。此前 CyberQ、Coolkid 看到寄给第三方先出草稿卡或先问，可能是指令措辞不同，各份都只有一两次测试。

## 第三方核对：官方清单是举例，不是穷举

CyberCloud 12-27 逐条核对 Muse、Dots、Duet、Grok Bot 的官方页面，认为审批清单都用「像」「包括」这类写法，没有列出的动作可能被拦，也可能不被拦，应当当作智能体可能自行执行（[CyberCloud 审批清单核查]({{< relref "/docs/industry/sources/community/2026-12-27-cybercloud-personal-agents-access" >}})）。对 Duet 的几点：

- 哪些消息算敏感由系统判断，例行程序「不会总是先问」，付款则在例行程序里也先问。
- Duet 的页面没有按账户设为只读的开关；Muse 的邮箱可选只读，dots 的后台研究限定为只读工具。
- 文章建议试用时只用自己发起的任务、不设常设规则，并把付款、签署、删除留给本人。

该文称三家都没有提到签署文件。就 Duet 而言这不完全准确：10-21 发布稿把签署文件列在批准之前（[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})），安全文章的清单里则没有。

智能体之间也会成为新的入口：一位日本作者让 Muse 在浏览器里打开 Duet 网页、代他发送任务并取回结果，Google 身份验证由本人在手机上批准（[三款智能体串联实验]({{< relref "/docs/industry/sources/community/2026-12-12-neko-three-agents-relay" >}})）。推断：在这种用法里，Duet 收到的用户指令其实出自另一个智能体，对它来说与本人输入没有区别，按用户的请求即算同意的规则，另一个智能体的错误会被当成授权。

## 资料缺口

- 保存登录设为始终允许后，Anthropic 密钥的保管方式、谁能访问、大多数情况之外何时仍会询问；与 1Password 登录、预告中的内置密码管理器的关系。
- 聊天中直接下令发送时何时仍会出批准卡（现有实测各只有一两次，结果不一）。
- 外部渗透测试的结论、测试方，以及对云端浏览器和登录表单后续工作的结果；12-10 官方预告未来几天分享的保护设计说明。
- 两个分类器在 Duet 上的误判、漏判率；内部评估的结果数字；询问次数「减少约三分之一」的统计口径。
- Duet 给 Claude Code 会话发消息时是否需要批准卡：发布文与帮助文档说法不一，Auto 模式检查的范围也没有说明。
- 接管浏览器后敏感字段隐藏的漏检情况；Mac 电脑操作的独立测试。
- Link 智能体条款对 Duet 用户的适用情况。
- 选择阻止 Duet 的网站名单。
- 独立安全研究者对 Duet 的测试；Enterprise 私有 beta 的管理控制。

## 主要资料

- 官方：[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})（原则、审批层级、分类器、凭证、接管浏览器、测试；12-10 改写）、[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})（询问减少、常设规则、Claude Code 消息、分类器）、[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})（禁止事项、规则与小改动、提示注入、接管可见性、Team 管理）、[帮助：Mac 版安装使用]({{< relref "/docs/claude-duet/sources/official/2026-12-10-help-install-use-mac" >}})（Mac 电脑操作与组织限制）、[学院教程：主动处理日常任务]({{< relref "/docs/claude-duet/sources/official/2026-11-30-use-claude-duet-proactively-handle-tasks" >}})（排定任务不一定先问）、[产品页]({{< relref "/docs/claude-duet/sources/official/2026-11-05-product-page" >}})、[退出研究预览日志]({{< relref "/docs/claude-duet/sources/official/2026-12-10-out-of-research-preview" >}})（例程不总先问）、[帮助：托管浏览器标识]({{< relref "/docs/claude-duet/sources/official/2026-11-04-help-hosted-browser-identification" >}})（浏览器标识）、[1Password 接入]({{< relref "/docs/claude-duet/sources/official/2026-11-05-help-1password-claude-duet" >}})（1Password）、[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})（可信智能体框架、渗透测试）、[帮助：Link]({{< relref "/docs/claude-duet/sources/official/2026-11-04-help-link-by-stripe-with-claude-duet" >}})、[帮助：Shop Pay]({{< relref "/docs/claude-duet/sources/official/2026-11-04-help-shop-pay-with-claude-duet" >}})（付款批准、局限与争议）
- 媒体：[CyberQ 台湾注入实测]({{< relref "/docs/claude-duet/sources/media/2026-12-11-cyberq-taiwan-prompt-injection-test" >}})（四路注入实测、寄信批准、默认权限）、[Innovatopia 两日实测]({{< relref "/docs/claude-duet/sources/media/2026-12-13-innovatopia-duet-two-day-test" >}})（规则实测、Claude Code 传话批准卡）、[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})（草稿指示、日程未经确认）、[Duet 知道何时停手]({{< relref "/docs/claude-duet/sources/media/2026-10-30-inc-duet-knowing-when-to-stop" >}})（以安全为由拒改文档）、[UC Today 11-18]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}})（企业 IT 视角）、[财经网科技]({{< relref "/docs/industry/sources/media/2026-11-06-caijingwang-transaction-management" >}})（与 APASS、Sentinel 对比）
- 社区：[Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}})（Team 管理、规则顺序、Claude Code 会话权限）、[Duet联动Claude Code实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-developersio-duet-claude-code" >}})（Claude Code 消息确认卡）、[Duet 与 Claude Code]({{< relref "/docs/claude-duet/sources/community/2026-12-10-duet-and-claude-code" >}})（注入路径）、[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})（注入指出、日程登记不经批准）、[Duet 对 Dots 创始人实测]({{< relref "/docs/industry/sources/community/2026-12-07-claude-duet-vs-openai-dots-nikhil-shukla" >}})（拒绝注册）、[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})（治理评分卡）、[Medium Duet 首日实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-medium-first-day-duet" >}})、[Coolkid Duet 实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-coolkid-duet-review" >}})（12 月审批实测）、[TechRounder：信息防火墙]({{< relref "/docs/claude-duet/sources/community/2026-10-22-claude-duet-information-firewall" >}})（分类器错误率、结构性与概率性）、[DEV：先开口的控制权]({{< relref "/docs/claude-duet/sources/community/2026-11-14-devto-claude-duet-control" >}})（控制权、影子智能体）、[六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}})（未经确认创建定时任务）、[找找AI：一周邮箱]({{< relref "/docs/claude-duet/sources/community/2026-11-20-zhaozhaoai-duet-email-week" >}})、[note.com：语音实务 14/17]({{< relref "/docs/claude-duet/sources/community/2026-12-01-duet-voice-office-test-14-17" >}})、[4Spot：Duet 评测]({{< relref "/docs/claude-duet/sources/community/2026-11-18-claude-duet-review-4spot" >}})、[Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}})、[Natalie Walls：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-13-natalie-walls-first-day" >}})、[automateherlife：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-11-claude-duet-first-day" >}})、[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})（审批实测）、[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})（事件整理、评分）、[ChatPRD：九项任务]({{< relref "/docs/industry/sources/community/2026-10-29-chatprd-four-agents-nine-tasks" >}})（审批次数）、[Aakash 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-31-aakash-claude-duet-review" >}})（审批体验）、[fig.blue]({{< relref "/docs/claude-duet/sources/community/2026-10-29-figblue-duet-is-the-future" >}})（凭证观点）、[LaoZhang：入门成本对比]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}})（与 Muse 对照）、[Top5Apps]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})（Link 条款）、[PM九筒：什么是 Personal Agent]({{< relref "/docs/industry/sources/community/2026-10-28-pmjiutong-what-is-personal-agent" >}})、[Moksa：Duet 台湾实测]({{< relref "/docs/claude-duet/sources/community/2026-12-13-moksa-duet-taiwan-test" >}})（审批分层实测、组织规定卡片、客诉拟稿）、[Medium：Duet 第二日实测]({{< relref "/docs/claude-duet/sources/community/2026-12-12-medium-second-day-duet" >}})（核查谎称、按步骤授权）、[Medium：Duet 登录与 MCP]({{< relref "/docs/claude-duet/sources/community/2026-12-13-medium-duet-login-mcp-server" >}})（登录不保存、自建 MCP 的防护）
- 2027-01-01 补充：官方 [保存登录 beta]({{< relref "/docs/claude-duet/sources/official/2026-12-18-saved-logins-browser-tasks" >}})（保存登录与密钥归属）、[帮助：标题误发 Sift]({{< relref "/docs/claude-duet/sources/official/2027-01-01-help-chat-titles-sift" >}})（标题误发）；社区 [Allen 三助理实测]({{< relref "/docs/industry/sources/community/2026-12-23-allen-duet-muse-dot" >}})（明说寄出即发送）、[CyberCloud 审批清单核查]({{< relref "/docs/industry/sources/community/2026-12-27-cybercloud-personal-agents-access" >}})（四家审批清单核对）、[10 小时实测]({{< relref "/docs/claude-duet/sources/community/2026-12-14-sergio-10-hours" >}})、[一周邮件日历长测]({{< relref "/docs/claude-duet/sources/community/2026-12-22-anish-week-email-calendar" >}})、[Analytics Vidhya 实测]({{< relref "/docs/claude-duet/sources/community/2026-12-22-analytics-vidhya-review" >}})、[LabHounds 成本实测]({{< relref "/docs/claude-duet/sources/community/2026-12-15-labhounds-cost-review" >}})（审批体验）、[Duet 与 Claude Code 搭配]({{< relref "/docs/claude-duet/sources/community/2026-12-07-accenture-duet-claude-code" >}})（Drive 写入不问、受信任设备）、[三款智能体串联实验]({{< relref "/docs/industry/sources/community/2026-12-12-neko-three-agents-relay" >}})（由 Muse 代发任务）。
