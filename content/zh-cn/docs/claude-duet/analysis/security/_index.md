---
title: "Claude Duet：安全"
linkTitle: "安全"
weight: 80
analyzedAt: 2026-12-04
sourcesUntil: 2026-12-03
description: >
  Claude Duet 的安全设计是跟踪产品中官方写得最细的：三层审批、模型之外的意图检查和外发内容分类器、凭证不进智能体所在的机器、一次性卡付款，浏览器身份公开，1Password 登录不交密码；11 月的实测中审批阻塞可靠、没有自行外发，但官方教程承认执行已排定的任务时不一定先问；截至 2026-12-03 没有漏洞或事件报道。
---

## 概要

- 官方列出三条原则：审慎处理用户及他人在连接应用中分享的信息，用户始终掌控代表其采取的行动，Duet 永远看不到密码、浏览器 Cookie、登录令牌。整套设计建立在模型的安全训练和 Claude Code、Claude Managed Agents 已有的防护之上。
- 审批分三层：一般敏感操作出审批卡；付款或转账、删除订单、创建账号无论批准过多少次都要再问；买卖证券、账户间转账、访问他人账号即使批准也不做。官方 11 月底的教程补充了一条边界：执行用户已排定的任务时，Duet「不一定会先问」；有实测者让它设置定时检查，它没有请示就创建了真实的定时任务。
- 模型之外有两道自动检查：操作意图检查（扩展自 Claude Code auto mode 分类器）和外发内容分类器。错误率官方没有公布；TechRounder 转述的是 Anthropic 对同类部署的数字（误报 0.4%、对过度主动行为漏判 17%），不是 Duet 的评估。
- 凭证有四种处理：密码在手机上加密、只在浏览器机器上解密；登录令牌在智能体机器上只是占位符；付款用一次性卡；11 月起还可以让 1Password 代填登录，每次批准、有效 30 天。浏览器请求带 `Claude-Agent` 标记、IP 公开，网站可以拒绝。
- 实测印证了审批的阻塞：多份实测整周没有出现自行外发，草稿都等用户按发送；Duet 拒绝接受邮件里冒充编辑发来的指令。讨论集中在人这一环：审批疲劳（官方自承「严重问题」）、Tasks 界面把草稿与待批动作混在一起、记忆比连接活得更久、个人账号连工作邮箱的「影子智能体」问题。
- 截至 2026-12-03 的资料，没有关于 Duet 的漏洞、安全事件或厂商回应的报道，也没有独立的安全审计。Duet 开放面窄、运行环境不可接触，可检验的面比 Muse 小。

## 三条原则与两层基础

安全文章称 Duet 建立在两层保护之上：Claude 模型本身的安全训练，以及 Claude Code、Claude Managed Agents 等产品中已有的防护；在此之上新增了针对跨账号工作和代表用户行事的保护。三条原则是：审慎处理用户及他人在连接应用中分享的信息；用户始终掌控 Duet 代表其采取的行动；Duet 永远看不到用户的密码、浏览器 Cookie、登录令牌等凭证（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）。发布稿称 Duet 借鉴了同样指导 Claude Code、Claude in Chrome 的可信智能体框架（[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})）。

## 审批的三个层级

| 层级 | 包括 | 资料 |
| --- | --- | --- |
| 需要批准 | 发送可能敏感的消息、付款、签署文件、删除；审批卡展示操作、目的地和内容（含每位收件人） | [安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})、[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}}) |
| 每次都要再问 | 付款或转账、删除订单、创建账号，不受「别再问我」规则覆盖，「无论你批准过多少次」 | [安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}}) |
| 即使批准也禁止 | 买卖证券、账户间转账等银行操作、访问他人账号 | [安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})、[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}}) |

用户不在时运行的例程（routines）享有同样的防护；用户暂时无法批准时，Duet 先做完其余部分，之后再回来请求批准（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})、[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。

官方承认审批疲劳是「一个严重问题，因为过多的请求会让人养成随手点过的习惯」，批准频率会继续调整（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）。实测中审批确实偏多：ChatPRD 的九项任务横评里，Duet 请求权限 4 次，其他每个智能体只请求 1 次，作者认为「反复的批准请求会把委派变成监督」，并称 Muse 用侧边栏处理权限请求是有用的设计（[ChatPRD：九项任务]({{< relref "/docs/industry/sources/community/2026-10-29-chatprd-four-agents-nine-tasks" >}})）。Aakash 的观察是正面的：Duet 起草的每封邮件、对发帖队列的每次改动都等他同意，它标出六条最糟的已排期帖子，但在他发话前没有改动任何东西（[Aakash 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-31-aakash-claude-duet-review" >}})）。

## 模型之外的两道自动检查

- **操作意图检查**：每次操作的同时运行一项独立的自动检查，建立在 Claude Code 的 auto mode 分类器之上，评估操作是否符合用户的意图；它在从事工作的模型之外运行，页面中的隐藏指令无法影响它（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）。发布稿的说法是 Duet 的操作「由自动模式分类器批准」（[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})）。
- **外发内容检查**：一个新的安全分类器，与主模型分开运行，检查 Duet 即将发送的每条消息。两级规则：「绝不分享」，包括登录凭证、完整银行卡号和账号、政府身份证件号，即使用户要求也不行；「分享需同意」，包括健康、财务等信息，用户自己的请求即构成同意。被拦截的消息可以改写后交用户批准。官方承认它偶尔会漏掉某些内容，或把无害的消息标记出来（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）。官方举的场景是给团队发每周回顾时，不应包含绩效评估对话这类私人细节（同上）。

与 Muse 对照，LaoZhang AI 的对照表称 Muse 有独立的 Sentinel 智能体，Duet 则是自动模式分类器加第二个分类器（[LaoZhang：入门成本对比]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}})）；财经网科技把 Duet 的「读取、起草、准备」与「发送、付款、签署」之分，与蚂蚁灵光的 APASS、Muse 的 Sentinel 并列比较（[财经网科技]({{< relref "/docs/industry/sources/media/2026-11-06-caijingwang-transaction-management" >}})）。详见 [Muse：安全]({{< relref "/docs/muse/analysis/security" >}})。

## 凭证不进入智能体所在的机器

| 凭证 | 处理方式 | 资料 |
| --- | --- | --- |
| 网站密码 | 用户在 Claude 应用内的表单输入，用只存在于云端浏览器机器上的单次密钥加密，加密后原样传给浏览器填入网站；模型看不到、无法保存。登录表单只在应用内、只在用户请求登录时出现，绝不以链接、短信、邮件或 claude.ai 以外的网站出现 | [安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}}) |
| 登录令牌 | 沿用 Claude Managed Agents 的设计：真实令牌不进入智能体工作的机器，机器上是占位符，机器之外的代理在发请求时填入真实值 | [安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})、[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}}) |
| Cookie、网站代码 | 留在浏览器机器上，不进入 Duet 的记忆 | [安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}}) |
| 付款卡 | 每次购买用仅对该次有效、限定商户和金额的一次性卡；Duet 只看到卡类型、后四位、有效期、账单地址，看不到完整卡号或银行账号 | [安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})、[帮助：Link]({{< relref "/docs/claude-duet/sources/official/2026-11-04-help-link-by-stripe-with-claude-duet" >}})、[帮助：Shop Pay]({{< relref "/docs/claude-duet/sources/official/2026-11-04-help-shop-pay-with-claude-duet" >}}) |

安全文章称 1Password 登录「很快」提供（11 月已上线，见下文「1Password 与浏览器标识」）（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）。fig.blue 认为 Duet 不存储凭证、劝阻用户交出凭证，比 Muse 的凭证存储更稳妥（[fig.blue]({{< relref "/docs/claude-duet/sources/community/2026-10-29-figblue-duet-is-the-future" >}})，资料作者观点）。

推断：把浏览器放在单独的虚拟机、只让智能体用固定命令操作，是这套凭证隔离的前提：密码在浏览器机器上解密，令牌在机器外填入，智能体所在的机器上始终没有真实凭证。用户看不到、不能接管浏览器，可能与此有关（见[运行环境]({{< relref "/docs/claude-duet/analysis/runtime" >}})）。

## 付款的批准与争议处理

- Link：每次购买前询问；用户在 Link 应用中批准最高金额之前不提交付款，所选付款方式上可能先有临时授权，商家完成购买后才最终扣款；不支持定期付款；失败的购买可能暂时显示为待处理（[帮助：Link]({{< relref "/docs/claude-duet/sources/official/2026-11-04-help-link-by-stripe-with-claude-duet" >}})）。
- Shop Pay：每次购买前询问，用户点「Review in Shop Pay」批准，使用限定于已批准金额的一次性卡（[帮助：Shop Pay]({{< relref "/docs/claude-duet/sources/official/2026-11-04-help-shop-pay-with-claude-duet" >}})）。
- 争议分工：订单、配送、退货找商店；钱包账户和扣款问题找 Link 或 Shop 支持；Duet 选错商品、店铺、数量找 Claude 支持，可直接在聊天中告诉 Duet 转交；发现不认识的购买，应拒绝待批请求、断开 Link 并联系 Link 支持（[帮助：Link]({{< relref "/docs/claude-duet/sources/official/2026-11-04-help-link-by-stripe-with-claude-duet" >}})、[帮助：Shop Pay]({{< relref "/docs/claude-duet/sources/official/2026-11-04-help-shop-pay-with-claude-duet" >}})）。

Top5Apps 转述 Link 的智能体条款称，用户要为智能体的购买负责，「无论那些交易是否出于你的本意」，智能体交易被排除在未授权交易保护之外；该文点名的是 Muse、Grok Bot、Instinct，没有点名 Duet（[Top5Apps]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})）。推断：Duet 也用 Link 付款，这一条款可能同样适用，但资料没有证实。

## 提示注入与自我标识

官方称 Duet 被构建为把读到的邮件、网页内容当作信息而非指令，采用了浏览器使用研究中的提示注入防护，但「没有任何防御是完美的」，提醒用户审阅它的草稿和审批请求（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})、[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）。

Duet 的浏览器请求带独特的 User-Agent 标头，所用公共 IP 地址公开，便于网站识别；上线前 Anthropic 联系了几家大型网站给予阻止的选择，其中一些选择了阻止（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）。

## 测试与漏洞披露

官方称 Safeguards 团队按日常任务构建评估，每项三个版本：无害版、注入指令版、诱使越权版，与真实使用的影子流量（shadow traffic）一同运行；红队测试了泄露信息、未经批准行动、遵循恶意提示词；一家有源码访问的外部渗透测试公司做了测试，针对云端浏览器和登录表单的后续工作仍在进行；Duet 在 Anthropic 于 HackerOne 上的公开漏洞赏金计划范围内（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})、[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})）。发布稿 2026-10-23 在文首加注，称仍在继续开发和加强这些保护（[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})）。

截至 2026-12-03 的资料，仍没有关于 Duet 的漏洞、安全事件或厂商回应的报道。Chase Keating 11-30 整理的九起 11 月个人智能体安全事件中，「Claude Duet 和 Tasks in Gemini 目前还没有相关报道」（[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})）；他的评分卡给 Duet「你的数据」B+，Dots 为 C，Muse、Grok Bot 为 D（同上）。PM九筒称，隐藏凭证与防范提示注入这两项，只有 Muse、Dots、Duet 的官方页面写得比较具体（[PM九筒：什么是 Personal Agent]({{< relref "/docs/industry/sources/community/2026-10-28-pmjiutong-what-is-personal-agent" >}})）。

推断：Duet 没有事件记录，不能直接说明它更安全。截至 12 月初它上线约六周，仍只对五个国家受邀的付费用户开放，用户不能接触浏览器和运行环境，研究者可以检验的面比 Muse 小得多（对照 [Muse：安全]({{< relref "/docs/muse/analysis/security" >}})）。

## 排定任务与审批的边界

官方 11 月底的学院教程写明：Duet 被设计成在重要动作（如发邮件、购物）前确认，「但它不一定会先问，例如执行你已排定的任务时」；用户可以在连接器设置里关掉某个连接器的工具（[学院教程：主动处理日常任务]({{< relref "/docs/claude-duet/sources/official/2026-11-30-use-claude-duet-proactively-handle-tasks" >}})）。这与安全文章「例程享有同样的防护，付款、删除订单、创建账号不受『别再问我』覆盖」（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）并不矛盾，但说明排定的任务中一般步骤可以不经逐项确认地执行。

实测中的例子：六任务实测的作者说「每个工作日东京时间 9 点只在紧急时通知」，Duet 把这当作「设置」指令，没有请作者确认就创建了真实的定时任务；作者认为 Duet「说明做得很好，控制较弱」，并提醒它看不到工作邮箱时，这项任务的沉默会被误读为没有紧急邮件（[六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}})）。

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

找找AI 认为 Muse 的 Sentinel 与审计记录更明确（[找找AI：一周邮箱]({{< relref "/docs/claude-duet/sources/community/2026-11-20-zhaozhaoai-duet-email-week" >}})，作者对比，未核实）。

## 企业视角：影子智能体

研究预览只对个人套餐（以及后来的 Team）开放，没有面向企业管理员的控制。UC Today 指出，企业 IT 看不到员工个人账户上运行的 Duet 这类智能体，Microsoft Autopilot 则有 Entra Agent ID（[UC Today 11-18]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}})）。DEV Community 的作者把个人 Pro、Max 账号连接工作邮箱称为「影子智能体」问题，并指出收件箱默认是不可信输入、责任仍归用户（[DEV：先开口的控制权]({{< relref "/docs/claude-duet/sources/community/2026-11-14-devto-claude-duet-control" >}})）。note.com 的作者在个人 Max 套餐上连接公司邮箱前先取得了公司同意，建议先约定范围（[note.com：语音实务 14/17]({{< relref "/docs/claude-duet/sources/community/2026-12-01-duet-voice-office-test-14-17" >}})）。

## 资料缺口

- 外部渗透测试的结论、测试方，以及对云端浏览器和登录表单后续工作的结果。
- 两个分类器在 Duet 上的误判、漏判率；内部评估的结果数字。
- 排定任务中哪些步骤可以不经确认执行的官方清单。
- Link 智能体条款对 Duet 用户的适用情况。
- 选择阻止 Duet 的网站名单。
- 独立安全研究者对 Duet 的测试；面向企业管理员的控制计划。

## 主要资料

- 官方：[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})（原则、审批层级、分类器、凭证、测试）、[学院教程：主动处理日常任务]({{< relref "/docs/claude-duet/sources/official/2026-11-30-use-claude-duet-proactively-handle-tasks" >}})（排定任务不一定先问）、[帮助：托管浏览器标识]({{< relref "/docs/claude-duet/sources/official/2026-11-04-help-hosted-browser-identification" >}})（浏览器标识）、[1Password 接入]({{< relref "/docs/claude-duet/sources/official/2026-11-05-help-1password-claude-duet" >}})（1Password）、[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})（可信智能体框架、渗透测试）、[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})（禁止事项、提示注入）、[帮助：Link]({{< relref "/docs/claude-duet/sources/official/2026-11-04-help-link-by-stripe-with-claude-duet" >}})、[帮助：Shop Pay]({{< relref "/docs/claude-duet/sources/official/2026-11-04-help-shop-pay-with-claude-duet" >}})（付款批准与争议）
- 媒体：[UC Today 11-18]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}})（企业 IT 视角）、[财经网科技]({{< relref "/docs/industry/sources/media/2026-11-06-caijingwang-transaction-management" >}})（与 APASS、Sentinel 对比）
- 社区：[TechRounder：信息防火墙]({{< relref "/docs/claude-duet/sources/community/2026-10-22-claude-duet-information-firewall" >}})（分类器错误率、结构性与概率性）、[DEV：先开口的控制权]({{< relref "/docs/claude-duet/sources/community/2026-11-14-devto-claude-duet-control" >}})（控制权、影子智能体）、[六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}})（未经确认创建定时任务）、[找找AI：一周邮箱]({{< relref "/docs/claude-duet/sources/community/2026-11-20-zhaozhaoai-duet-email-week" >}})、[note.com：语音实务 14/17]({{< relref "/docs/claude-duet/sources/community/2026-12-01-duet-voice-office-test-14-17" >}})、[4Spot：Duet 评测]({{< relref "/docs/claude-duet/sources/community/2026-11-18-claude-duet-review-4spot" >}})、[Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}})、[Natalie Walls：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-13-natalie-walls-first-day" >}})、[automateherlife：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-11-claude-duet-first-day" >}})、[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})（审批实测）、[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})（事件整理、评分）、[ChatPRD：九项任务]({{< relref "/docs/industry/sources/community/2026-10-29-chatprd-four-agents-nine-tasks" >}})（审批次数）、[Aakash 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-31-aakash-claude-duet-review" >}})（审批体验）、[fig.blue]({{< relref "/docs/claude-duet/sources/community/2026-10-29-figblue-duet-is-the-future" >}})（凭证观点）、[LaoZhang：入门成本对比]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}})（与 Muse 对照）、[Top5Apps]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})（Link 条款）、[PM九筒：什么是 Personal Agent]({{< relref "/docs/industry/sources/community/2026-10-28-pmjiutong-what-is-personal-agent" >}})
