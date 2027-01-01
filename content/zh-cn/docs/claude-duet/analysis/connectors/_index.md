---
title: "Claude Duet：连接器"
linkTitle: "连接器"
weight: 40
analyzedAt: 2027-01-01
sourcesUntil: 2027-01-01
description: >
  Claude Duet 没有自己的连接器体系，直接沿用用户在 Claude 中的连接器和插件，官方口径 12-10 由 6,000 多个改为 15,000 多个；连接器默认几乎都可不经询问读取和操作，且无法只对 Duet 断开。12-10 起它还能启动并指挥 Claude Code 会话、在 Mac 上读日历和文件夹，浏览器可接管，1Password 登录可用；付款仍只有限美国的 Link 与 Shop Pay；12-18 起云端浏览器可保存网站登录（美国，beta）。实测中连接器之内好用、之外常停住，单个 Gmail 账号、Slack 受限等缺口仍在。
---

## 概要

- Duet 没有自己的连接器体系，直接使用用户在 Claude 中已连接的连接器和插件，在一处关闭即两处关闭。官方口径的数量 12-10 由发布时的「6,000 多个」改为「15,000 多个」，CyberQ 12-11 在插件页看到可搜索 21,967 个；12 月不少第三方横评仍沿用 6,000。以 URL 添加、尚未进入目录的自定义连接器也能带进 Duet。
- 默认权限很宽：引导页写明 Duet 可以在几乎每个连接器中读取和行动而无需询问，包括健康、财务类连接器；有用户报告找不到只对 Duet 断开某个连接器的设置。
- 12-10 起，连接的对象从外部应用扩展到 Claude 自己的产品和用户的电脑：Duet 可以启动 Claude Code 会话或项目并给它们发消息，可以处理 Cowork 任务；Mac 应用在美国可以读写日历和提醒事项，可以读取用户添加的文件夹。没有连接器的网站仍用云端浏览器，12-10 起用户可以观看并接管，1Password 登录在符合条件的国家可用。
- 付款仍是 Duet 独有的部分：Stripe 的 Link 与 Shopify 的 Shop Pay 内置于 Duet，不在连接器目录里，12-10 起改从 Plugins 图标下的 Payments 连接。Duet 已开放到 150 多个国家，两个钱包仍只限美国的 Pro、Max、Ultra 套餐和美国的付款方式。
- 12-18 起，没有连接器的网站可以保存登录，不必每次重输，限美国个人套餐（[保存登录 beta]({{< relref "/docs/claude-duet/sources/official/2026-12-18-saved-logins-browser-tasks" >}})）。
- 实测碰到的缺口：原生 Gmail 连接器一次只能接一个账号（12-07 仍有用户报告）；Slack 在 Duet 中功能受限（12-10 版帮助文档仍这样写）；Gmail 搜索不含垃圾邮件夹；Microsoft 365 的状态没有资料说清。评测者的共同判断不变：在 Gmail、日历、Slack、GitHub 等连接器之内，Duet 读和起草好；在这之外（网站登录、上传、验证码、结账），它常常停住。

## 沿用 Claude 的连接器与插件

帮助文档称 Duet 与用户在 Claude 中连接的应用一起工作，例如 Gmail、Google Calendar、Google Drive、Slack、QuickBooks、HubSpot、Docusign 和 Calendly；每个连接都由用户自己发起，可以随时断开；断开后，Duet 已经读取的信息可以留在聊天、任务和记忆中（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。安全文章称在一处关闭一个应用会在两处都关闭（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）。Duet 也支持插件（例如小企业插件），并可以推荐适合的插件（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。12-10 版帮助文档另列「合作伙伴集成」三项：Stripe 连接器（查未付发票、起草提醒）、Link 和 Shop Pay（同上）。

数量的口径：

| 时间 | 说法 | 资料 |
| --- | --- | --- |
| 10-21 | Claude Marketplace 中「6,000 多个连接器和插件」；示例有用 Gmail 和 Slack 补回复、在 QuickBooks 或 Stripe 中查未付发票、用 Gusto 运行薪资、用 Docusign 发协议、用 Shopify 管理店铺等 | [推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}}) |
| 11-05 版产品页 | 6,000 多个连接器和插件（资料页收录说明记载） | [产品页]({{< relref "/docs/claude-duet/sources/official/2026-11-05-product-page" >}}) |
| 12-10 | 「15,000 多个连接器和插件」；产品页写「与 15,000+ 工具配合工作」，列出 Microsoft / Office 365、Slack、Notion、Granola、Linear、Salesforce、Hubspot、Canva、Vercel、Asana、Google Workspace 等标志 | [工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})、[产品页]({{< relref "/docs/claude-duet/sources/official/2026-11-05-product-page" >}}) |
| 12-11 | CyberQ 的插件页可搜索 21,967 个插件与连接器，个别项显示开发者、是否验证、是否已由 Anthropic 扫描 | [CyberQ 台湾注入实测]({{< relref "/docs/claude-duet/sources/media/2026-12-11-cyberq-taiwan-prompt-injection-test" >}}) |

12 月的第三方横评多数仍写 6,000 多个，如 Bloomberg 12-09 称 Duet 的插件超过 6,000 个、多数聚焦业务流程，NeatRead 12-12 的对照表也写 6,000 多个（[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})、[NeatRead 四款实测对照]({{< relref "/docs/industry/sources/community/2026-12-12-neatread-duet-dots-muse-grok" >}})）。AIX财经把 Duet 的 6,000 多个与 Dots 的 4,000 多款应用并列（[AIX财经]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})）。aiagentslibrary 提醒，连接器数量大不等于具体工作流被支持（[aiagentslibrary：Duet 与 Muse]({{< relref "/docs/industry/sources/community/2026-10-22-aiagentslibrary-duet-vs-muse" >}})）。

官方点名之外的连接器也能用：AI Pathway 12-11 在澳大利亚实测，把以 URL 添加、尚在等待进入 Claude 目录审核的自家连接器接入 Claude 后，「Duet 照样接受了它」，首次打开就发现了 Xero 账本并主动提出先看谁欠款；作者指出帮助中心没有提到以 URL 添加的连接器（[Duet 接 Xero 实测]({{< relref "/docs/claude-duet/sources/community/2026-12-09-duet-xero-aipathway" >}})，厂商推广自家产品）。也有用户用自定义连接器连上 WordPress 站点，在手机上管理博客（[Grok Bot 与 Duet 配置]({{< relref "/docs/industry/sources/community/2026-12-11-crumpy-grok-bot-duet-setup" >}})）。

## 默认权限：几乎所有连接器不经询问

12-10 后的引导第五屏列出 Claude 账号上已连接的连接器，Duet 全部继承，并写明「Claude Duet 可以在几乎每个连接器中读取和行动而无需询问，包括你已连接的健康或财务类连接器」（[Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}})；CyberQ、DevelopersIO 记录了同一句，见 [CyberQ 台湾注入实测]({{< relref "/docs/claude-duet/sources/media/2026-12-11-cyberq-taiwan-prompt-injection-test" >}})、[Duet联动Claude Code实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-developersio-duet-claude-code" >}})）。ComputingForGeeks 建议完成引导前先断开不希望智能体按计划读取的连接器（[Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}})）；CyberQ 建议公司账号先别接健康、财务类连接器（[CyberQ 台湾注入实测]({{< relref "/docs/claude-duet/sources/media/2026-12-11-cyberq-taiwan-prompt-injection-test" >}})）。

innovaTopia 的作者找不到只对 Duet 断开连接器的设置，在 Claude 一侧解除连接后两边都会断开（[Innovatopia 两日实测]({{< relref "/docs/claude-duet/sources/media/2026-12-13-innovatopia-duet-two-day-test" >}})）。帮助文档给出的细粒度控制是在 Claude 设置中管理访问权，以及在连接器设置里关掉某个连接器的工具（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})、[学院教程：主动处理日常任务]({{< relref "/docs/claude-duet/sources/official/2026-11-30-use-claude-duet-proactively-handle-tasks" >}})）。发送、付款等操作的审批与规则见[安全]({{< relref "/docs/claude-duet/analysis/security" >}})。

## 官方资料之间的不一致

| 说法 | 资料 |
| --- | --- |
| 连接器标志列有 Microsoft / Office 365 | [产品页]({{< relref "/docs/claude-duet/sources/official/2026-11-05-product-page" >}})（11-05 版与 12-10 版都列） |
| 「Microsoft 365 暂不可用」 | 11-26 之前的入门帮助页；11-26 版删去这句（资料页收录说明记载） |
| 有些连接器（如 Slack）在 Duet 中功能受限 | [帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})（12-10 版仍保留） |

aiagentslibrary 和 Alarcon 都注意到了 Microsoft 365 这一处矛盾（[aiagentslibrary：Duet 与 Muse]({{< relref "/docs/industry/sources/community/2026-10-22-aiagentslibrary-duet-vs-muse" >}})、[Alarcon：第一天]({{< relref "/docs/claude-duet/sources/community/2026-10-29-chris-alarcon-first-day" >}})），LaoZhang AI 据此建议工作在 Microsoft 365 上的用户选别家（[LaoZhang：入门成本对比]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}})）。帮助页删去这句之后，资料中没有 Duet 用 Microsoft 365 连接器的实测，也没有官方说明它已可用。Slack 的具体限制没有资料说明。

## 没有连接器时用云端浏览器

对没有连接器的网站，Duet 用云端自己的浏览器（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。登录时密码在应用内的表单中输入，不进入聊天，设计为模型看不到（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})，详见[安全]({{< relref "/docs/claude-duet/analysis/security" >}})）。发布稿称「即将推出」两项：经用户许可，用 1Password 中保存的登录信息登录网站；Shopify 更丰富的可视化编辑器（[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})）。

12-10 起用户可以观看 Duet 的浏览器、随时接管，完成登录或付款这类步骤后交还；网站要求人工检查时，Duet 会询问用户是接管还是取消（[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})、[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。官方称研究预览期间用户看不到它在浏览网站，所以登录这类任务可能会卡住（[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})）。产品页还写，经用户许可，它可以切换到用户的 Chrome 浏览器，浏览已登录的站点（[产品页]({{< relref "/docs/claude-duet/sources/official/2026-11-05-product-page" >}})，详见[运行环境]({{< relref "/docs/claude-duet/analysis/runtime" >}})）。

官方称上线前联系了几家大型网站，给它们阻止 Duet 访问的选择，「有些选择了阻止」；浏览器请求带独特的 User-Agent，所用公共 IP 地址也公开（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）。资料没有说明是哪些网站。ChatPRD 的买鞋任务中，Duet「反复遇到被封锁的购物网站」（[ChatPRD：九项任务]({{< relref "/docs/industry/sources/community/2026-10-29-chatprd-four-agents-nine-tasks" >}})）；有用户报告 Duet 通过云端浏览器搜索租车时，被 Kayak、Priceline、Avis 当作机器人，答不了真人验证而卡住（[Duet 短臂私人助理]({{< relref "/docs/claude-duet/sources/community/2026-11-08-duet-review-short-arms" >}})）。

用户和管理员一侧，截至 12-13 的资料里没有网站层面的设置：没有网站允许或屏蔽列表、访问网站前的询问档，也没有按网站设只读；Team 套餐的所有者能决定是否开启 Duet、它能否处理成员的聊天和项目，但没有写到浏览器能去哪些网站（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。能约束浏览器的是按操作类别写的规则，官方没有区分操作走连接器还是浏览器：发送潜在敏感消息、付款或删除前先展示操作并等批准，另有建立在 Claude Code auto mode 分类器上的自动检查评估操作是否符合用户意图；付款或汇款、删除订单、创建账户不受「不要再问我」规则覆盖，买卖证券、账户间转账和访问他人账户即使批准也不允许（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）。对照其他产品，Dots 的管理员可以按域名放行或屏蔽，Grok Bot 有网络控制和管站内操作的 Auto-review 规则，Muse 有网页访问的询问档与按网站放行（[Dots：连接器]({{< relref "/docs/dots/analysis/connectors" >}})、[Grok Bot：连接器]({{< relref "/docs/grok-bot/analysis/connectors" >}})、[Muse：连接器]({{< relref "/docs/muse/analysis/connectors" >}})）。推断：Duet 不管去哪些网站，而是对几类高风险操作设了无论在哪里、无论批准过多少次都要询问或不允许的底线；去不去某个网站，目前由网站一侧凭 `Claude-Agent` 标记和 IP 列表决定。

## 1Password 登录（2026-11 上线）

发布稿列为「即将推出」的 1Password 登录，在 1Password 11 月初的帮助文档中已经可用（[1Password 接入]({{< relref "/docs/claude-duet/sources/official/2026-11-05-help-1password-claude-duet" >}})，合作方文档，页面无发布日期）：

- 方式：1Password for Agents 在 Duet 需要登录时填写登录信息，「这样你就不必把密码交给智能体」。在 Duet 设置 > 连接（移动端）或 > 凭据（网页端）点连接，再到 1Password.com 授权。
- 批准：每次请求时 1Password 显示批准提示，写明请求来自 Duet 和推荐的登录项；批准后由 1Password 填写并提交，批准有效 30 天，过期要重新请求。在 1Password 集成页的「自动填充 AI」中断开，会移除已批准的请求。
- 范围：只填 Personal 或 Private 保险库中 Login 项的用户名、密码、一次性密码；通行密钥、依赖第三方登录提供商的项目、其他项目类型与共享保险库暂不支持。
- 条件：1Password.com 的个人或家庭账户（不支持团队、商业账户和 1Password.ca、.eu 账户）；Claude Pro、Max 或 Ultra 且有 Duet 权限；Duet iOS 1.261107.0、Android 1.261103.17 以上，或网页版 claude.ai/duet。
- 限制：网站可能仍要求多重验证，有些网站会阻止自动化访问；登录后保持多久由网站决定。

No Code MBA 11-11 在引导的连接器列表中看到了 1Password 选项（[No Code MBA：初次设置]({{< relref "/docs/claude-duet/sources/community/2026-11-11-nocode-mba-duet-review" >}})）。DEV Community 11-14 的文章仍写「计划支持」，已落后于 1Password 的文档（[DEV：先开口的控制权]({{< relref "/docs/claude-duet/sources/community/2026-11-14-devto-claude-duet-control" >}})）。Anthropic 一侧，10-23 版安全文章把 1Password 写作即将可用，12-10 版改为可用（资料页收录说明记载），并写明凭证在 1Password 中批准后直达浏览器、不经过模型（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）；12-10 的发布文称 1Password 登录在「符合条件的国家」可用，并计划不久后加入内置的密码管理器（[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})）。帮助文档称删除 Duet 数据时 1Password、Link 和 Shop Pay 会被断开（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。

网站一侧也有了控制手段：帮助中心 11-04 公布了托管浏览器的 `Claude-Agent` 标记和 IP 列表，网站可以据此允许或拒绝 Duet 代用户访问（[帮助：托管浏览器标识]({{< relref "/docs/claude-duet/sources/official/2026-11-04-help-hosted-browser-identification" >}})，详见[运行环境]({{< relref "/docs/claude-duet/analysis/runtime" >}})）。

## 付款：只在 Duet 中提供的 Link 与 Shop Pay

Stripe 新闻稿称，Anthropic 把 Link 的智能体钱包和 Stripe MCP 集成进 Duet：Link 用于付款，Stripe MCP 用于开发票和付款链接、管理商品和价格、分析收入、办理退款；Link 已为 200 多个个人智能体提供支付，包括 Muse、Grok Bot 和 Instinct（[Stripe 新闻稿]({{< relref "/docs/claude-duet/sources/official/2026-10-21-stripe-link-and-stripe-mcp" >}})，合作方自述）。

帮助文档写明两个钱包的位置和范围：

- Link 与 Shop Pay 内置于 Duet，不列在连接器目录中。12-10 版的连接路径是 Duet 中账户旁的 Plugins 图标（或账户下的 Connections / Plugins），滚到底部选 Payments；用户提出需要付款的请求时，Duet 也会建议连接（[帮助：Link]({{< relref "/docs/claude-duet/sources/official/2026-11-04-help-link-by-stripe-with-claude-duet" >}})、[帮助：Shop Pay]({{< relref "/docs/claude-duet/sources/official/2026-11-04-help-shop-pay-with-claude-duet" >}})）。11-04 版是从头像菜单的付款选项连接，Shop Pay 在移动端还可以从推荐连接器列表中选，12-10 版删去了这些说法（资料页收录说明记载）。
- 它们与 Stripe、Shopify 连接器是两回事，可以分别使用（同上，[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。
- 只在 Duet 中可用，Claude、Cowork、Claude Code 中都不能用；限美国的 Pro、Max、Ultra 套餐，需要美国的付款方式；不支持周期性付款（[帮助：Link]({{< relref "/docs/claude-duet/sources/official/2026-11-04-help-link-by-stripe-with-claude-duet" >}})、[帮助：Shop Pay]({{< relref "/docs/claude-duet/sources/official/2026-11-04-help-shop-pay-with-claude-duet" >}})）。12-10 起 Duet 本身已开放到 150 多个国家和 Team 套餐，钱包的范围没有跟着扩大（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。
- 有些网站会阻止 Duet 付款，用户批准后商家仍可能拒绝或阻止结账，此时用户可能要自己完成购买（[帮助：Link]({{< relref "/docs/claude-duet/sources/official/2026-11-04-help-link-by-stripe-with-claude-duet" >}})、[帮助：Shop Pay]({{< relref "/docs/claude-duet/sources/official/2026-11-04-help-shop-pay-with-claude-duet" >}})）。

付款的审批与一次性卡机制见[安全]({{< relref "/docs/claude-duet/analysis/security" >}})。

Shop Pay 一侧，据 All Things Muse 转述 The Defiant，Shopify 在 10 月 28 日的 Fall '26 版中把 Shop Pay 结账开放给智能体，可用于非 Shopify 商店，首批智能体是 Muse、Claude Duet、Grok Bot 和 Instinct（[All Things Muse：Shop Pay]({{< relref "/docs/industry/sources/media/2026-10-31-allthingsmuse-shop-pay-off-platform" >}})，二手）。同文称 Shopify 面向智能体的连接器支持九个智能体，列出的是「Claude」，没有说明是否包括 Duet。

推断：Anthropic 没有自建支付，而是把付款交给 Stripe 和 Shopify 两个已经服务多家个人智能体的钱包。这样 Duet 的付款能力与 Muse、Grok Bot、Instinct 处在同一套基础设施上，差别主要在审批界面和限制（如禁止证券交易、转账）。Anthropic CTO Rahul Patil 在 Stripe 新闻稿中称，把 Duet 的购买建立在 Link 之上「让人们对每一美元都保持掌控」（[Stripe 新闻稿]({{< relref "/docs/claude-duet/sources/official/2026-10-21-stripe-link-and-stripe-mcp" >}})）。钱包仍限美国，可能是 12-10 扩大开放后非美国用户在购物类任务上最直接的缺口。

## 连接 Claude Code、Cowork 与 Mac（12-10 起）

12-10 起 Duet 可以从应用里启动项目或 Claude Code 会话，并选择它可以读取和操作什么（[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})）。帮助文档写明它可以处理用户的项目、Claude Code 会话和 Cowork 任务，不能给经典项目发消息；可读取和处理的范围在「更改 Claude 的访问权」中设置（网页在设置 > 通用，手机在设置，Mac 在设置 > 连接 > 其他 Claude 应用）（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。CyberQ 看到的设置项还写明，可以把 Claude 应用里的排程任务移到 Duet（[CyberQ 台湾注入实测]({{< relref "/docs/claude-duet/sources/media/2026-12-11-cyberq-taiwan-prompt-injection-test" >}})）。Team 套餐上，所有者决定 Duet 能否处理每个成员自己的聊天、项目、Claude Code 会话和 Cowork 任务（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})、[Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}})）。

实测：DevelopersIO 在 Duet 主聊天中让它给 Claude Code 云端会话传话，首次发送弹出确认卡，Claude Code 一侧显示为来自其他会话的消息；在 Duet 画面里打开的会话输入栏直接委托时，Claude Code 把它当成自己的会话、原地回答而不是转发（[Duet联动Claude Code实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-developersio-duet-claude-code" >}})）。ComputingForGeeks 由 Duet 启动的云端会话因账号没有可用的 GitHub 连接而在克隆仓库时失败，Duet 先把它报告为仍在启动，被指出后才纠正（[Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}})）。vanja.io 指出，没有任何文档说明 Duet 会加载本地的 MCP 服务器、技能或 hooks，它只能通过给拥有这些工具的会话发消息，间接用到 Claude Code 的工具（[Duet 与 Claude Code]({{< relref "/docs/claude-duet/sources/community/2026-12-10-duet-and-claude-code" >}})）。有用户在 12-10 之前就用 Remote Control 把 Claude Code 会话接进自己的「幕僚长」频道（[两周使用 Duet：幕僚长频道]({{< relref "/docs/claude-duet/sources/community/2026-12-07-duet-two-week-test" >}})）。权限与注入风险见[安全]({{< relref "/docs/claude-duet/analysis/security" >}})。

Mac 应用在美国的 Pro、Max 和 Ultra 套餐上可以读取、添加、更改和删除 Mac 上的日历活动和提醒事项；可以读取用户在设置中添加的文件夹，添加文件夹不等于允许更改其中的文件；电脑操作（computer use）处于 beta，默认关闭（[帮助：Mac 版安装使用]({{< relref "/docs/claude-duet/sources/official/2026-12-10-help-install-use-mac" >}})）。

推断：Mac 上的日历和提醒事项走的是系统自带的应用，不依赖 Google 日历连接器，可能部分补上下文「只支持 Google Calendar」的缺口，但只限美国、只在 Mac 上，资料中还没有这方面的实测。

## 评测：连接器之内好用，之外停住

- Claire Vo 的销售管道任务中，Duet 已能访问 Slack、邮件和 CRM，「可以很快地拉取那些数据」，用手机在 Google Docs 里做出了尚可的演示文稿，但没有按要求使用 Figma 和品牌字体（[Claire Vo 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-26-chatprd-claire-vo-duet-review" >}})）。
- ChatPRD 的 Figma 缩略图任务中，Duet 通过 Figma MCP 把新内容放进了现有模板；做发布视频时请求使用 ElevenLabs MCP 生成配音（[ChatPRD：九项任务]({{< relref "/docs/industry/sources/community/2026-10-29-chatprd-four-agents-nine-tasks" >}})）。
- Aakash 把 GitHub 代码仓库挂到频道上，称这在常规 Claude 中没有；fig.blue 也提到仓库访问按频道限定（[Aakash 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-31-aakash-claude-duet-review" >}})、[fig.blue]({{< relref "/docs/claude-duet/sources/community/2026-10-29-figblue-duet-is-the-future" >}})）。
- Aakash 的总体判断是 Duet「在 Claude 之外就停住」：没有 Link 或 Shop Pay 时不能付款，不能用 LinkedIn，不能打电话，Muse、Instinct 则能替用户打电话；它「主要在阅读和起草回复方面帮助了我，而在采取行动方面很吃力」（[Aakash 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-31-aakash-claude-duet-review" >}})）。
- aiagentslibrary 指出，Muse 直连 Facebook 页面、Instagram 专业账户和 Meta 广告账户，Duet 的发布材料没有确认对等的 Meta 直连；Claude 市场里有第三方连接器（如 Metricool），能否在 Duet 中完成发布流程「尚未测试」（[aiagentslibrary：Duet 与 Muse]({{< relref "/docs/industry/sources/community/2026-10-22-aiagentslibrary-duet-vs-muse" >}})）。
- 未连接的应用，Duet 会说明而不是猜：有用户报告它在提案中把未连接的个人 Gmail 与 Chatwork 写明「跳过」（[入门提示词 32 条提案]({{< relref "/docs/claude-duet/sources/community/2026-12-02-libecity-duet-32-proposals" >}})）；Medium 的作者让它查自己连接过的服务，它一个也没找到，就如实说明（[Medium Duet 首日实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-medium-first-day-duet" >}})）。

AIX财经的解释是，模型公司从工作场景切入，因为工作软件大多开放接口，生活中订餐、出行、购物的入口和支付握在平台手里（[AIX财经]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})，资料作者观点）。

## 实测中碰到的连接器缺口

11 月以来的实测里，连接器决定了许多任务的成败：

| 缺口 | 资料 |
| --- | --- |
| 原生 Gmail 连接器只能看到一个账号，作者用 Zapier 绕开 | [Zapier 上手实测]({{< relref "/docs/claude-duet/sources/community/2026-11-04-zapier-what-is-claude-duet" >}}) |
| 只支持 Google Calendar，每个连接器一个账号（12 月底 XDA 的作者称在 Duet 中几秒就接上了第二个 Asana 账号，见下文） | [Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}}) |
| iPhone 上的 Exchange 日历连不上，晨报显示「Calendar not connected」；Proton Mail 没有连接器，转发到 Cloudflare Email Worker 的替代办法只能看副本、不能回复 | [Natalie Walls：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-13-natalie-walls-first-day" >}}) |
| 使用整个 Claude 账号的应用连接，除自己的邮箱外还能访问账号所有者的邮件与 Drive，找不到限定到一个邮箱的设置 | [九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}}) |
| 定时任务不能使用与其他应用的自定义连接，作者因此不能让它催款（TechRounder 认为缺一手来源，视为未证实） | [Zoya Vasquez：同题三智能体]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})、[TechRounder：信息防火墙]({{< relref "/docs/claude-duet/sources/community/2026-10-22-claude-duet-information-firewall" >}}) |
| 有些连接器在 Duet 里受限或尚不可用（官方教程） | [学院教程：主动处理日常任务]({{< relref "/docs/claude-duet/sources/official/2026-11-30-use-claude-duet-proactively-handle-tasks" >}}) |
| 预览版一次只能连接一个 Gmail 账户，Dot 能在一项任务中查多个收件箱；作者只能把其他账户的邮件转发到同一收件箱（12-07） | [Duet 对 Dots 创始人实测]({{< relref "/docs/industry/sources/community/2026-12-07-claude-duet-vs-openai-dots-nikhil-shukla" >}}) |
| Duet 的 Gmail 搜索不含垃圾邮件夹，测试信被归入垃圾邮件时它读不到并提醒用户 | [CyberQ 台湾注入实测]({{< relref "/docs/claude-duet/sources/media/2026-12-11-cyberq-taiwan-prompt-injection-test" >}}) |
| 找不到只对 Duet 断开某个连接器的设置 | [Innovatopia 两日实测]({{< relref "/docs/claude-duet/sources/media/2026-12-13-innovatopia-duet-two-day-test" >}}) |
| 与 Dots 不同，不能从 Slack、Teams 呼叫 Duet（作者查阅官方介绍后的判断） | [Qiita Duet 盯守与手机开发]({{< relref "/docs/claude-duet/sources/community/2026-12-09-qiita-duet-advent-watch-todo" >}}) |

自定义连接器能否用于定时任务，仍没有官方说明；AI Pathway 的实测中，Duet 用以 URL 添加的连接器设定了一项只读的每周一检查，但文中没有记录检查运行的结果（[Duet 接 Xero 实测]({{< relref "/docs/claude-duet/sources/community/2026-12-09-duet-xero-aipathway" >}})）。

六任务实测中，作者只给 Duet 接了 Slack 和个人 Gmail，没接工作邮箱和日历，会议准备、日程两轮完全失败；Duet 请作者连接 Google 账号并显示连接按钮，没有编造。作者的结论是「25 比 16 主要是一个连接器分数」（[六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}})）。

用户的补法：Zapier 的作者指出 Zapier MCP 会随 Claude 账号带进 Duet，可连 10,000 多个应用，OAuth 下 Duet 看不到密码和令牌，Duet 还能为重复工作搭建 Zap（[Zapier 上手实测]({{< relref "/docs/claude-duet/sources/community/2026-11-04-zapier-what-is-claude-duet" >}})，厂商推广自家产品）。TechRounder 建议按风险由低到高连接：先日历和 Drive，再 Gmail，最后 Slack，Stripe 只用于读取发票，第一周不接健康与财务信息（[TechRounder：信息防火墙]({{< relref "/docs/claude-duet/sources/community/2026-10-22-claude-duet-information-firewall" >}})）。

推断：Duet 能做什么，主要由用户在 Claude 里接了什么决定，而不是由智能体本身决定。这一点在 11 月的同题测试中表现得比 10 月更直接：分数差距大半来自接线差别（见[实际效果与可靠性]({{< relref "/docs/claude-duet/analysis/reliability" >}})）。12-10 把 Claude Code 会话、Cowork 和 Mac 也变成了可连接的对象，这一判断的范围随之扩大。

## 自建 MCP 与逐工具审批（12 月中旬实测）

- 有开发者因云端浏览器的登录不保存（12-18 保存登录 beta 推出之前），为自己的网站写了 MCP 服务器（25 个工具），作为自定义连接器接入 Duet。接入时遇到两处网络问题：共享主机的防火墙过滤来自 Claude 的请求，作者改在一台 VPS 上放 OAuth 网关转发；网关的 nginx 请求头缓冲过小，同意页点「允许」后报错，调大后连上。日常任务由 Duet 转成任务笔记，交给作者电脑上能连服务器的 Claude Code 会话执行（[Medium：Duet 登录与 MCP]({{< relref "/docs/claude-duet/sources/community/2026-12-13-medium-duet-login-mcp-server" >}})）。
- 台湾的实测者在设置的「连接」页看到，每个连接器的每个工具都可以单独设成「需要核准」；没有接网店连接器时，要求直接退款，Duet 什么都不做（[Moksa：Duet 台湾实测]({{< relref "/docs/claude-duet/sources/community/2026-12-13-moksa-duet-taiwan-test" >}})）。
- 有用户第二天收到 Duet 建议的两个连接器（Zoom、n8n）；接上 Zoom 后会议纪要页是空的，Duet 如实告知，没有编造摘要（[Medium：Duet 第二日实测]({{< relref "/docs/claude-duet/sources/community/2026-12-12-medium-second-day-duet" >}})）。

## 12 月下旬：保存登录、多账号与自有密钥

- **保存登录**：网站登录可以存下来供 Duet 下次使用，默认逐次用通行密钥批准，也可设为始终允许；许多银行和单点登录不能保存（[保存登录 beta]({{< relref "/docs/claude-duet/sources/official/2026-12-18-saved-logins-browser-tasks" >}})）。密钥归属的取舍见[安全]({{< relref "/docs/claude-duet/analysis/security" >}})。这使浏览器路径第一次能支持重复的、需要登录的任务，实测还没有。
- **多账号**：XDA 的作者有两个 Asana 账号，在 ChatGPT 里接不上第二个，在 Duet 里「整个过程只花了几秒钟」（[XDA 一个月对比长测]({{< relref "/docs/industry/sources/media/2026-12-30-xda-duet-dots-month" >}})）。此前的用户报告是每个连接器一个账号、Gmail 只能接一个；资料没有说明是 Asana 的情况不同，还是限制已经改变。
- **学校邮箱**：同一作者说明能给 Duet 更完整的生活信息，举的第二个例子是大学的 Outlook 邮箱，ChatGPT 一侧要管理员批准（[XDA 一个月对比长测]({{< relref "/docs/industry/sources/media/2026-12-30-xda-duet-dots-month" >}})）。文中没有明写 Outlook 已在 Duet 中连上，不能当作 Microsoft 365 可用的证据。
- **没有放 API 密钥的地方**：埃森哲日本的作者在 Duet 里找不到存放自有 API 密钥的设置，也不能让它在带密钥的环境里新开 Claude Code 会话；变通办法是由人先建好带密钥的会话，再让 Duet 给它发消息，或经 Google Drive 交给 Claude Code 的定期任务（[Duet 与 Claude Code 搭配]({{< relref "/docs/claude-duet/sources/community/2026-12-07-accenture-duet-claude-code" >}})，研究预览期）。
- **不经询问的写入**：同一作者看到引导页写明连接器内的操作无需确认，实际向 Google Drive 写入文件也没有出批准卡（[Duet 与 Claude Code 搭配]({{< relref "/docs/claude-duet/sources/community/2026-12-07-accenture-duet-claude-code" >}})）。这与前文的默认权限一致。
- **技能全部可见**：登记到 claude.ai 的技能在 Duet 里输入「/」就会全部列出，没提名字也可能被调用；只想给特定仓库用的技能应放在仓库里（[Duet 与 Claude Code 搭配]({{< relref "/docs/claude-duet/sources/community/2026-12-07-accenture-duet-claude-code" >}})）。
- **覆盖面**：Android Police 的作者看重连接器比 Gemini 多，但希望 Duet 能读 WhatsApp 等消息应用，现在只能用语音把线下和聊天里的事补给它（[Android Police 语音记笔记]({{< relref "/docs/claude-duet/sources/media/2026-12-28-android-police-note-taking" >}})）。

## 资料缺口

- Slack 在 Duet 中的具体限制；Microsoft 365 连接器在 Duet 中是否可用。
- 多账号支持的现状：Gmail 是否仍只能接一个，哪些连接器可接多个；Mac 以外、美国以外的非 Google 日历支持。
- 定时任务能否使用自定义连接器的官方说明。
- 「15,000 多个」的统计口径，与 CyberQ 看到的 21,967 个的差别。
- Link 与 Shop Pay 扩展到美国以外和 Team 套餐的计划。
- 选择阻止 Duet 的网站名单。
- 浏览器路径有没有用户或管理员一侧的网站设置（放行或屏蔽哪些网站、访问前是否询问）。
- 1Password「符合条件的国家」的范围、团队账户支持计划；内置密码管理器和 Shopify 可视化编辑器的上线时间。
- 连接器授权失效时的处理。

## 主要资料

- 官方：[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})（15,000 多个、Claude Code 会话、浏览器接管、1Password 范围）、[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})（连接器清单、Slack 限制、合作伙伴集成、项目与 Claude Code 协同、Team 设置；12-10 改写）、[产品页]({{< relref "/docs/claude-duet/sources/official/2026-11-05-product-page" >}})（12-10 改版的工具数量与标志）、[帮助：Mac 版安装使用]({{< relref "/docs/claude-duet/sources/official/2026-12-10-help-install-use-mac" >}})（Mac 日历、提醒事项与文件夹）、[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})（6,000 多个、示例、即将推出）、[学院教程：主动处理日常任务]({{< relref "/docs/claude-duet/sources/official/2026-11-30-use-claude-duet-proactively-handle-tasks" >}})（部分连接器受限）、[1Password 接入]({{< relref "/docs/claude-duet/sources/official/2026-11-05-help-1password-claude-duet" >}})（1Password 登录）、[帮助：托管浏览器标识]({{< relref "/docs/claude-duet/sources/official/2026-11-04-help-hosted-browser-identification" >}})（网站识别与拒绝）、[帮助：Link]({{< relref "/docs/claude-duet/sources/official/2026-11-04-help-link-by-stripe-with-claude-duet" >}})、[帮助：Shop Pay]({{< relref "/docs/claude-duet/sources/official/2026-11-04-help-shop-pay-with-claude-duet" >}})（钱包位置与范围；12-10 改写）、[Stripe 新闻稿]({{< relref "/docs/claude-duet/sources/official/2026-10-21-stripe-link-and-stripe-mcp" >}})（Link 与 Stripe MCP）、[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})（一处关闭两处关闭、网站可选择阻止、1Password 可用）
- 媒体：[CyberQ 台湾注入实测]({{< relref "/docs/claude-duet/sources/media/2026-12-11-cyberq-taiwan-prompt-injection-test" >}})（插件数量、默认权限、垃圾邮件夹）、[Innovatopia 两日实测]({{< relref "/docs/claude-duet/sources/media/2026-12-13-innovatopia-duet-two-day-test" >}})（无法只对 Duet 断开）、[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})（第三方仍用 6,000 口径）、[All Things Muse：Shop Pay]({{< relref "/docs/industry/sources/media/2026-10-31-allthingsmuse-shop-pay-off-platform" >}})（首批智能体，转述 The Defiant）、[AIX财经]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})（连接器数量对比、工作场景）
- 社区：[Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}})（引导页默认权限、Team 设置、Claude Code 会话失败）、[Duet联动Claude Code实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-developersio-duet-claude-code" >}})（Claude Code 传话实测）、[Duet 与 Claude Code]({{< relref "/docs/claude-duet/sources/community/2026-12-10-duet-and-claude-code" >}})（本地 MCP、技能、hooks 不随行）、[Duet 接 Xero 实测]({{< relref "/docs/claude-duet/sources/community/2026-12-09-duet-xero-aipathway" >}})（URL 添加的自定义连接器）、[Duet 对 Dots 创始人实测]({{< relref "/docs/industry/sources/community/2026-12-07-claude-duet-vs-openai-dots-nikhil-shukla" >}})（单个 Gmail 账号）、[Qiita Duet 盯守与手机开发]({{< relref "/docs/claude-duet/sources/community/2026-12-09-qiita-duet-advent-watch-todo" >}})（不能从 Slack、Teams 呼叫）、[Grok Bot 与 Duet 配置]({{< relref "/docs/industry/sources/community/2026-12-11-crumpy-grok-bot-duet-setup" >}})（自定义连接器接 WordPress）、[NeatRead 四款实测对照]({{< relref "/docs/industry/sources/community/2026-12-12-neatread-duet-dots-muse-grok" >}})（6,000 口径）、[两周使用 Duet：幕僚长频道]({{< relref "/docs/claude-duet/sources/community/2026-12-07-duet-two-week-test" >}})（Remote Control 接 Claude Code）、[Duet 短臂私人助理]({{< relref "/docs/claude-duet/sources/community/2026-11-08-duet-review-short-arms" >}})（被当作机器人）、[入门提示词 32 条提案]({{< relref "/docs/claude-duet/sources/community/2026-12-02-libecity-duet-32-proposals" >}})、[Medium Duet 首日实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-medium-first-day-duet" >}})（未连接时如实说明）、[六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}})（连接器分数）、[Zapier 上手实测]({{< relref "/docs/claude-duet/sources/community/2026-11-04-zapier-what-is-claude-duet" >}})（单账号、Zapier MCP）、[Natalie Walls：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-13-natalie-walls-first-day" >}})（Exchange、Proton）、[Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}})、[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})、[Zoya Vasquez：同题三智能体]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})、[TechRounder：信息防火墙]({{< relref "/docs/claude-duet/sources/community/2026-10-22-claude-duet-information-firewall" >}})（连接顺序）、[No Code MBA：初次设置]({{< relref "/docs/claude-duet/sources/community/2026-11-11-nocode-mba-duet-review" >}})、[DEV：先开口的控制权]({{< relref "/docs/claude-duet/sources/community/2026-11-14-devto-claude-duet-control" >}})、[Aakash 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-31-aakash-claude-duet-review" >}})、[Claire Vo 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-26-chatprd-claire-vo-duet-review" >}})、[ChatPRD：九项任务]({{< relref "/docs/industry/sources/community/2026-10-29-chatprd-four-agents-nine-tasks" >}})、[fig.blue]({{< relref "/docs/claude-duet/sources/community/2026-10-29-figblue-duet-is-the-future" >}})、[aiagentslibrary：Duet 与 Muse]({{< relref "/docs/industry/sources/community/2026-10-22-aiagentslibrary-duet-vs-muse" >}})、[Alarcon：第一天]({{< relref "/docs/claude-duet/sources/community/2026-10-29-chris-alarcon-first-day" >}})、[LaoZhang：入门成本对比]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}})、[Medium：Duet 登录与 MCP]({{< relref "/docs/claude-duet/sources/community/2026-12-13-medium-duet-login-mcp-server" >}})（自建 MCP、防火墙与 OAuth 网关）、[Moksa：Duet 台湾实测]({{< relref "/docs/claude-duet/sources/community/2026-12-13-moksa-duet-taiwan-test" >}})（逐工具「需要核准」、无连接器不动作）、[Medium：Duet 第二日实测]({{< relref "/docs/claude-duet/sources/community/2026-12-12-medium-second-day-duet" >}})（建议连接器、Zoom 空纪要）
- 2027-01-01 补充：官方 [保存登录 beta]({{< relref "/docs/claude-duet/sources/official/2026-12-18-saved-logins-browser-tasks" >}})（保存登录）；媒体 [XDA 一个月对比长测]({{< relref "/docs/industry/sources/media/2026-12-30-xda-duet-dots-month" >}})（第二个 Asana 账号、学校邮箱）、[Android Police 语音记笔记]({{< relref "/docs/claude-duet/sources/media/2026-12-28-android-police-note-taking" >}})（插件与消息应用缺口）；社区 [Duet 与 Claude Code 搭配]({{< relref "/docs/claude-duet/sources/community/2026-12-07-accenture-duet-claude-code" >}})（API 密钥、Drive 写入、技能可见范围）。
