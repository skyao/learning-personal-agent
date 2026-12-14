---
title: "Manus Cue：安全"
linkTitle: "安全"
weight: 80
analyzedAt: 2026-12-14
sourcesUntil: 2026-12-13
description: >
  Cue 的安全设计依赖「独立身份」：智能体用自己的邮箱、电话、钱包，不需要用户交出账号密码；付款每笔需批准，Cue 不保存支付信息；12 月的钱包帮助页补上了为某个智能体授权使用钱包里的支付方式这一步，但没有给出限额设置。其他动作没有系统层的审批开关，边界写在指令里，实测中智能体在付款、验证码、条款同意处会停下交还用户。条款规定用户为智能体的行为负责。Manus 平台曾有一个经邮件触发的提示注入漏洞，已修复；没有针对 Cue 本身的漏洞报道。
---

## 概要

- 付款的三条承诺有两份实测截图为证：每一笔开销都要用户批准；Cue 不保存真实的支付信息；Cue 只负责支付，订单、交付、退款由商家管理。发布文另说付款在用户设定的预算内。
- 钱包帮助页（12-01）：在桌面版 Wallet 添加银行卡或连接 Link，再为某个智能体授权使用其中的支付方式；批准前核对商家、商品、总额和支付方式；消息里说的预算不能代替核对付款请求。帮助页没有给出具体的限额设置项。
- 除付款外，审批规则「由你自己设定」，但没有设置开关，靠在指令或对话里写清边界。Simon聊AI 的提醒是「指令里的要求不能代替权限设置」。
- 实测中智能体会在关键处停下：付款前、条款同意处、PayPay 转账前，验证码填不进时请用户接管浏览器。但 innovaTopia 发现它对自己界面的说明并不总是正确。
- 条款把风险留给用户：撤销许可不撤销已完成的操作，他人可能把智能体的行为视为用户的行为，已批准的订单由用户负责（据 Rank Agents 转述）。
- 安全事件：Salt Labs 2026-10-01 公布，Manus 平台曾因恶意邮件中的间接提示注入导致代码执行，已修复。这是 Manus 平台的问题，资料库中仍没有针对 Cue 本身的漏洞报道，也没有官方安全说明。

## 付款：每笔批准、预算内、不存凭证

发布文称智能体「在你设定的预算内付款」（[Manus 2.0 发布文]({{< relref "/docs/manus-cue/sources/official/2026-09-28-introducing-manus-2-0" >}})）。应用商店介绍称经用户批准后购买付款，扫码点单时付款由用户确认（[Google Play 介绍]({{< relref "/docs/manus-cue/sources/official/2026-11-04-google-play-listing" >}})）。xiangxiang103 截到的钱包弹窗列了三条：每一笔开销都需要用户批准；Cue 绝不存储支付凭证；Cue 仅负责支付，订单、交付、退款由商家管理（[xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}})）。钱包通过 Stripe Link 授权，见[连接器](../connectors/)。innovaTopia 11-27 截到的钱包页写着同样的承诺：全部支出需本人批准，「Cue 不会保存你真实的支付信息」，Cue 只处理支付（[innovaTopia 试用]({{< relref "/docs/manus-cue/sources/media/2026-11-28-innovatopia-cue-hands-on" >}})）。极果、小墨同学、Simon聊AI 都写到在设定的预算和权限内付款、每笔需批准（[极果实测]({{< relref "/docs/manus-cue/sources/media/2026-09-30-jiguo-cue-hands-on" >}})、[小墨同学上手指南]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiaomovps-cue-getting-started-guide" >}})、[Simon聊AI 教程]({{< relref "/docs/manus-cue/sources/community/2026-09-29-hanzhang-cue-tutorial" >}})）。

Cue 帮助中心的钱包页（12-01 修改，待翻译，据英文原文转述）把流程写得更细（[帮助：钱包与购买]({{< relref "/docs/manus-cue/sources/official/2026-12-01-help-wallet-purchases" >}})）：

- 在桌面版 Wallet 添加银行卡或连接 Link，设默认支付方式；给某个智能体开启付款时，要授权它使用钱包里已有的某个支付方式。Link 自桌面版 1.1.9 起跨地区可用，个别银行、卡和商家仍可能拒绝交易。
- 付款前告诉智能体买什么、最高金额、币种和条件；付款请求出现时，核对商家、商品、总额和支付方式再批准。消息里说的预算指令不能代替核对付款请求，只依靠能在付款控制里核实的权限和限额。
- 准备好的订单或建议不等于订单确认；状态不清时先查有没有订单或扣款，不要重复下单。退货、退款走商家的流程，智能体代为联系商家，不保证商家接受。

消息连接页另写明，只看通知不足以批准一个动作，要打开 Cue 里的实际请求（[帮助：消息连接]({{< relref "/docs/manus-cue/sources/official/2026-12-01-help-messaging-connections" >}})）；数据与隐私页建议批准对外消息前核对收件人和内容（[帮助：数据与隐私]({{< relref "/docs/manus-cue/sources/official/2026-11-18-help-data-privacy" >}})）。

每笔批准与在预算内付款两种说法如何并存（预算内是否仍逐笔确认），资料没有说明；钱包帮助页提到付款控制里的权限和限额，但没有说明有哪些设置项（[帮助：钱包与购买]({{< relref "/docs/manus-cue/sources/official/2026-12-01-help-wallet-purchases" >}})）。AIX财经、鸿煊、AI问消都只重述「在预算内付款」（[AIX财经]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})、[鸿煊]({{< relref "/docs/industry/sources/community/2026-11-06-hongxuan-what-is-new" >}})、[AI问消]({{< relref "/docs/industry/sources/community/2026-11-09-aiwenxiao-personal-agent-family-tree" >}})）。

## 其他动作：靠对话立规矩

xiangxiang103 转述官网常见问题：智能体何时需要批准「是你自己设定的」，遇到需要拍板的事会带回来（[xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}})）。他实测给智能体立了规矩（职责、汇报格式、付款前确认、单笔上限），智能体回复把职责和执行边界记下，之后发邮件前先给草稿确认；但设置菜单里「没有单独的‘审批规则’开关」（同上）。作者建议第一天就把付款、下单、改预约、对外发邮件设为先问用户。

在代注册 Claude 的实测中，智能体走到年龄确认和条款同意处停下来问作者，没有替人勾选（[xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}})）。

后来的资料补充了几点：

- Cue 与 Muse 对照引官网常见问题：智能体能访问什么、哪些行动需要批准由用户管理，复核边界由用户设定（[Cue 与 Muse 对照]({{< relref "/docs/industry/sources/community/2026-11-27-cue-vs-muse-design-comparison" >}})）。
- Simon聊AI 区分了两者：付款每一笔都要批准，这是钱包本身的机制；其他外部操作，要先在指令里写清楚边界，「指令里的要求不能代替权限设置」（[Simon聊AI 教程]({{< relref "/docs/manus-cue/sources/community/2026-09-29-hanzhang-cue-tutorial" >}})）。
- innovaTopia 请智能体用 PayPay 分摊餐费，它查了官方页面给出步骤和上限说明，说看不到双方的余额和实名认证情况，把确认交回用户后就停住了；作者没有试真实转账（[innovaTopia 试用]({{< relref "/docs/manus-cue/sources/media/2026-11-28-innovatopia-cue-hands-on" >}})）。
- 念洲让智能体注册 Notion，验证码收到了却填不进网页，它请作者接管浏览器；作者认为授权范围和任务进度「不够透明」（[念洲实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-nianzhou-cue-first-test" >}})）。
- innovaTopia 问麦克风按钮的作用，智能体的回答混进了电话图标的说明，再问才道歉更正；作者建议托付电话和钱包之前先试问几个问题（[innovaTopia 试用]({{< relref "/docs/manus-cue/sources/media/2026-11-28-innovatopia-cue-hands-on" >}})）。

推断：审批规则存在智能体的记忆或指令里，而不是由系统强制执行。这样设置灵活，但规则是否被遵守取决于模型本身；与 Claude Duet 在模型之外另设分类器和审批层（见 [Claude Duet：安全]({{< relref "/docs/claude-duet/analysis/security" >}})）相比，约束更弱。资料只有一位用户一天的观察，无法判断规则的遵守率。

## 独立身份的安全含义

xiangxiang103 认为，只有给智能体独立身份才能避免交出用户自己的账号密码；他把 Cue 与 Muse 对比：Muse 用用户的账号、看不到密码，发邮件付款前要用户点头，Cue 用智能体自己的身份（[xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}})）。Datawhale 认为独立邮箱、电话或支付让外部系统能区分行动身份，已发出的信和付出的钱应可审计，但独立身份「并不等于办事一定可靠」（[Datawhale]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})）。阿言er 强调拥有钱包「也不能被写成可以不经授权任意花钱」（[阿言er]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})）。鸿煊把「平台会不会封、出错能否撤销」列为这条路线需要核查的问题（[鸿煊]({{< relref "/docs/industry/sources/community/2026-11-06-hongxuan-what-is-new" >}})）。

12 月的两篇横向调研给了同样的判断：Bingqiang Zhou 把 Cue 列为「身份优先」路线最激进的代表，智能体要自己注册、自己收验证码、自己承担风控，「代价是生态不认这个“新身份”」（[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})）；Daisuke Masuda 的十款对照认为独立的消息身份与支付能力「会放大冒充、误支付与钓鱼的影响」，并注明 Cue 专属的隔离与留存机制未公开（[十款常驻智能体对照]({{< relref "/docs/industry/sources/community/2026-12-03-beyond-chatbot-always-on-agents" >}})）。PersonalAgentEval 给 Cue 的「安全与信任」分项 73.0，与 40 个智能体的平均 72.9 持平（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})，见[实际效果与可靠性](../reliability/)）。

实测中的两面：邮件页脚写明「Sent on behalf of 用户名」，对方知道是 AI 代发（[xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}})，见[交互渠道](../channels/)）；用 @bot.cue.im 邮箱和云电脑注册的 Claude 账号约 22 分钟后因「可疑信号」被暂停（同上，见[实际效果与可靠性](../reliability/)）。

## 企业视角：没有登记、没有担保人的身份

法国咨询公司 SFEIR 12-11 的文章把智能体身份分成两种模型：Microsoft Agent 365 / Entra Agent ID 把智能体登记在企业目录里，并要求每个身份至少有一名担保人（sponsor）；Cue 给智能体自己的公开身份（邮箱、电话、钱包、电脑），「这一身份不出现在任何企业目录中，也没有指定任何人为它负责」（[智能体身份两种模型]({{< relref "/docs/industry/sources/community/2026-12-11-sfeir-agent-identity-cue" >}})）。作者认为，员工在工作中用 Cue，会带来身份工具处理不了的问题：员工离职时谁收回号码和地址，谁控制钱包和上限；对照表里 Cue 一栏的离职处理是收回或关闭智能体的每个渠道，责任人一栏是「没有指定的人」（同上）。作者的建议规则是，没有登记身份与具名担保人的智能体不得访问企业工具（同上）。这是资料作者的分析，Cue 官方没有面向企业的说明。

## 条款：用户为智能体的行为负责

据 Rank Agents 转述的服务条款和使用政策（[RankAgents 评测]({{< relref "/docs/manus-cue/sources/community/2026-11-20-rankagents-cue-review" >}})）：撤销某项许可不会撤销已经完成的操作，「其他人可能把智能体的行为视为你的行为」；用户对已批准的订单负责，退款遵循商家的规则；使用政策禁止未经授权的录音、冒充他人、未经同意的批量电话或消息。评测没有找到中断的通话、支付或预订如何重试的公开说明（同上）。

innovaTopia 把 Cue 和 ChatGPT Wallet、Claude Duet 放在一起看：三款应用都承诺支出由人批准、不交出真实卡号；作者还引述联合航空 11-11 限制未经批准的第三方 AI 智能体，花旗、富国银行 11 月的条款把授权给 AI 的操作视为本人操作（[innovaTopia 试用]({{< relref "/docs/manus-cue/sources/media/2026-11-28-innovatopia-cue-hands-on" >}})，作者引述，未逐条注明出处）。

## Manus 平台的提示注入漏洞

Cue 与 Muse 对照记载：Salt Labs 于 2026-10-01 公布，Manus 平台曾因一封恶意邮件中的间接提示注入导致代码执行，并能触及已连接服务的认证信息；检测机制起了作用，但那是在代码已经执行之后。该问题经 Meta 的漏洞奖励计划报告，现已修复并确认无法复现（[Cue 与 Muse 对照]({{< relref "/docs/industry/sources/community/2026-11-27-cue-vs-muse-design-comparison" >}})）。文章把它归为 Manus 平台的问题，不是 Cue 自身的缺陷；作者另指出，Cue 让智能体自己拥有电话、邮件和钱包，「需要保护的身份本身就会变多」（同上）。

Muse 替代品对照还指出，Manus 的 API 密钥拥有账户的完整访问权限，没有更细的范围（[Muse 替代品对照]({{< relref "/docs/industry/sources/media/2026-11-25-meta-muse-alternatives-9-agents" >}})）。

推断：Cue 的智能体用自己的邮箱收信，邮件派活又能直接唤醒它办事（见[持续执行]({{< relref "/docs/manus-cue/analysis/continuous-execution" >}})），恶意邮件正是 Salt Labs 报告的攻击入口。这个漏洞已修复，但同类风险与 Cue 的设计直接相关，资料中没有 Cue 对邮件来源做何限制的说明。

## 资料缺口

- 官方的安全说明：提示注入、恶意网页、恶意邮件的防护；智能体之间、群聊中的权限隔离；陌生人来信能否触发任务。
- 审批规则的系统实现：是否有强制执行的审批层，「预算」如何设置。
- 针对 Cue 的漏洞报道、独立审计；Salt Labs 报告原文。
- 智能体登录第三方网站时凭证的存放方式（Rank Agents 只转述了「仅用于登录」）。

## 主要资料

官方
- [Manus 2.0 发布文]({{< relref "/docs/manus-cue/sources/official/2026-09-28-introducing-manus-2-0" >}})：预算内付款
- [Google Play 介绍]({{< relref "/docs/manus-cue/sources/official/2026-11-04-google-play-listing" >}})：批准后付款，扫码付款由用户确认
- [帮助：钱包与购买]({{< relref "/docs/manus-cue/sources/official/2026-12-01-help-wallet-purchases" >}})：钱包授权、批准前核对、预算指令不能代替核对、Link 跨地区
- [帮助：消息连接]({{< relref "/docs/manus-cue/sources/official/2026-12-01-help-messaging-connections" >}})：只看通知不足以批准
- [帮助：数据与隐私]({{< relref "/docs/manus-cue/sources/official/2026-11-18-help-data-privacy" >}})：批准对外消息前核对收件人和内容

社区
- [xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}})：钱包弹窗三条、对话立规矩、条款处停下、注册被封
- [Datawhale]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})、[阿言er]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})、[鸿煊]({{< relref "/docs/industry/sources/community/2026-11-06-hongxuan-what-is-new" >}})：独立身份的安全含义
- [Cue 与 Muse 对照]({{< relref "/docs/industry/sources/community/2026-11-27-cue-vs-muse-design-comparison" >}})：Salt Labs 漏洞、审批边界由用户设定
- [RankAgents 评测]({{< relref "/docs/manus-cue/sources/community/2026-11-20-rankagents-cue-review" >}})：条款中的责任安排
- [Simon聊AI 教程]({{< relref "/docs/manus-cue/sources/community/2026-09-29-hanzhang-cue-tutorial" >}})：「指令里的要求不能代替权限设置」
- [念洲实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-nianzhou-cue-first-test" >}})：接管浏览器、授权不够透明
- [小墨同学上手指南]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiaomovps-cue-getting-started-guide" >}})：每笔批准
- [智能体身份两种模型]({{< relref "/docs/industry/sources/community/2026-12-11-sfeir-agent-identity-cue" >}})：没有登记和担保人的身份、离职时的渠道回收
- [Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})、[十款常驻智能体对照]({{< relref "/docs/industry/sources/community/2026-12-03-beyond-chatbot-always-on-agents" >}})：「身份优先」路线的代价、独立身份放大冒充与误支付；[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})：安全与信任分项

媒体
- [AIX财经]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})：预算内付款
- [innovaTopia 试用]({{< relref "/docs/manus-cue/sources/media/2026-11-28-innovatopia-cue-hands-on" >}})：钱包页承诺、PayPay 停在确认点、界面说明出错、同类产品背景
- [极果实测]({{< relref "/docs/manus-cue/sources/media/2026-09-30-jiguo-cue-hands-on" >}})：预算内付款
- [Muse 替代品对照]({{< relref "/docs/industry/sources/media/2026-11-25-meta-muse-alternatives-9-agents" >}})：API 密钥权限
