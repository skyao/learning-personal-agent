---
title: "Instinct：连接器"
linkTitle: "连接器"
weight: 40
analyzedAt: 2026-12-04
sourcesUntil: 2026-12-04
description: >
  Instinct 以账号授权、浏览器操作和合作方直连三条路径接入外部服务：个人数据靠 Google Workspace 等授权，网站靠浏览器加凭证保管库，9 月底起陆续接入 Shopify、OpenTable、Zocdoc、Plaid 等合作方；没有开放给第三方开发者的连接器市场，浏览器路径频繁被平台拦截。
---

## 概要

- **三条接入路径并存。** 个人数据经账号授权接入（Gmail、日历、Google Workspace、Slack、Notion 等）；没有接口的网站由 Instinct 像人一样用浏览器操作，密码放在凭证保管库（Vault）里填入；2026-09 底起又陆续与 Shopify、OpenTable、Zocdoc、Plaid 建立直连合作。
- **连接器数量不公开，也没有面向开发者的市场。** 截至 2026-11 的资料里，连接选项是设置页上的十来项；Offhand 的对照表把它写成「Google Workspace 和你的登录」，与 Claude Duet 的 6,000+ 形成对比。
- **浏览器路径是主力，也是瓶颈。** Resy 封号、亚马逊结账全部被挡、Gmail 清理时被谷歌踢出、演唱会门票一张未抢到等记录集中在这条路径上；a16z 的测试里 Instinct 提出连接应用的运行低于 1%。
- **合作方直连补上了交易环节。** Shop Pay 结账、OpenTable 订位、Zocdoc 挂号、Plaid 只读金融数据，均由合作方宣布或确认；Instinct 还是 Sierra 主导的 Personal Agent Protocol（Poppy）的共同开发伙伴。
- **授权粒度粗。** 连接后能做什么主要由对话中的确认决定，凭证保管库避免把密码回传到聊天里，但测试者用双重验证码、密码重置链接等例子说明，连接一项服务往往等于交出整套账号权限（见[安全]({{< relref "/docs/instinct/analysis/security" >}})）。

## 三条接入路径

| 路径 | 接入内容 | 资料 |
| --- | --- | --- |
| 账号授权 | Gmail、Google 日历、Google Drive / Workspace；Slack、Notion、GitHub、Granola；银行账户（经 Plaid，只读） | [Gadgets Now：毛伊岛之行]({{< relref "/docs/instinct/sources/media/2026-09-27-instinct-maui-trip-whatsapp" >}})、[The Verge：对比 Muse 实测]({{< relref "/docs/instinct/sources/media/2026-10-09-verge-hands-on-muse" >}})、[免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}})、[Plaid：金融账户连接]({{< relref "/docs/instinct/sources/community/2026-11-18-plaid-instinct-financial" >}}) |
| 浏览器操作 + 凭证保管库 | 航司官网值机、会员注册、餐厅订位、学校门户、LinkedIn、X、Instagram 等没有接口的网站 | [Gadgets Now：毛伊岛之行]({{< relref "/docs/instinct/sources/media/2026-09-27-instinct-maui-trip-whatsapp" >}})、[數位時代实测]({{< relref "/docs/instinct/sources/media/2026-10-02-instinct-hands-on-businessnext" >}})、[75 天长测]({{< relref "/docs/instinct/sources/community/2026-11-04-gregtaieb-75-day-test" >}}) |
| 合作方直连 | Shopify 商品目录与 Shop Pay、OpenTable、Zocdoc（MCP server）、Stripe Link、1Password | [与 Shopify 合作]({{< relref "/docs/instinct/sources/official/2026-09-28-instinct-shopify-partnership" >}})、[与 OpenTable 合作]({{< relref "/docs/instinct/sources/official/2026-10-30-instinct-opentable-partnership" >}})、[Zocdoc：预约挂号合作]({{< relref "/docs/instinct/sources/community/2026-10-29-zocdoc-instinct-booking" >}})、[TechCrunch：专属邮箱]({{< relref "/docs/instinct/sources/media/2026-09-09-techcrunch-email-address" >}}) |

**账号授权。** WIRED、TechCrunch 等媒体对 Instinct 的描述一致：连接邮件、日历和消息应用（[WIRED：值得冒险的智能体]({{< relref "/docs/instinct/sources/media/2026-09-24-wired-agent-worth-the-risk" >}})、[短信类智能体合集]({{< relref "/docs/industry/sources/media/2026-10-24-techcrunch-text-message-agents" >}})）。The Verge 2026-10-09 的实测写明可连接 Google Workspace、Slack 和 Notion（[The Verge：对比 Muse 实测]({{< relref "/docs/instinct/sources/media/2026-10-09-verge-hands-on-muse" >}})）。2026-11-24 的一篇社区文章截取了新账号设置页（app.instinct.com/workspace），列出的连接选项是 Notion、GitHub、Slack、Granola、Shop Pay、Link、1Password，以及处于测试阶段的 Plaid 银行账户关联；同文提到 8 月截图里有测试版的 WHOOP 健康数据连接，11 月的设置页里已经看不到，也没有官方公告（[免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}})）。TechCrunch 8 月的报道还写到设备的音频、位置、屏幕等数据，那是内测期条款的范围（[TechCrunch：隐私与安全担忧]({{< relref "/docs/instinct/sources/media/2026-08-24-techcrunch-privacy-security" >}})，见[隐私]({{< relref "/docs/instinct/analysis/privacy" >}})）。

**浏览器操作与凭证保管库。** 没有接口的网站由 Instinct 自己登录操作。Gadgets Now 记者的毛伊岛行程中，它完成了网上值机、录入护照和 APIS 数据、改餐食、注册卡塔尔航空会员，但在阿拉斯加航空的会员注册上「在一道机器人验证墙前止步」；卡号和密码通过安全链接传入保管库，不留在聊天记录中（[Gadgets Now：毛伊岛之行]({{< relref "/docs/instinct/sources/media/2026-09-27-instinct-maui-trip-whatsapp" >}})）。The Verge 也描述了用户经链接在「安全保险库」里填写登录信息的流程（[The Verge：对比 Muse 实测]({{< relref "/docs/instinct/sources/media/2026-10-09-verge-hands-on-muse" >}})）。Refractal 的安全测试说明，智能体请求把已保存的密码填入网站，无需把原始值读回聊天（[Instinct 安全实测]({{< relref "/docs/instinct/sources/community/2026-11-10-instinct-security-test-refractal" >}})）。

**合作方直连。** 见下一节的时间线。

## 合作方与支付接入的时间线

| 日期 | 合作方 | 内容 | 资料 |
| --- | --- | --- | --- |
| 2026-08 | Stripe | 支付合作，让智能体可预订旅行、课程和预约并购买 | [TechCrunch：专属邮箱]({{< relref "/docs/instinct/sources/media/2026-09-09-techcrunch-email-address" >}}) |
| 2026-09 上旬 | 1Password | 帮助智能体登录用户现有账号 | [TechCrunch：专属邮箱]({{< relref "/docs/instinct/sources/media/2026-09-09-techcrunch-email-address" >}}) |
| 2026-09-28 | Shopify | 搜索 Shopify 商家商品，查看实时价格、尺码、库存，用已保存的支付与收货信息经 Shop Pay 结账；附带跨品牌比价、降价与补货提醒、退货期限提醒、自动折扣 | [与 Shopify 合作]({{< relref "/docs/instinct/sources/official/2026-09-28-instinct-shopify-partnership" >}}) |
| 2026-10-06 | Sierra（Poppy 协议） | Instinct 列为共同开发伙伴，同列 Genesys、Rocket、Shopify、Stripe、Walmart | [Poppy 协议发布]({{< relref "/docs/industry/sources/community/2026-10-06-introducing-personal-agent-protocol" >}}) |
| 2026-10-28 | Shopify（Fall '26） | Shop Pay 结账进入个人智能体，首批含 Instinct、Muse、Claude Duet、Grok Bot；店外商家用卡组织 token 付款，买家逐笔批准 | [Shop Pay 进 Muse]({{< relref "/docs/industry/sources/media/2026-10-31-allthingsmuse-shop-pay-off-platform" >}}) |
| 2026-10-29 | Zocdoc | Instinct 直连 Zocdoc 的 MCP server 查医生、核实保险、预约，「未来数周内」上线 | [Zocdoc：预约挂号合作]({{< relref "/docs/instinct/sources/community/2026-10-29-zocdoc-instinct-booking" >}}) |
| 2026-10-30 | OpenTable | 按口味、饮食习惯与预算找餐厅并预订、改期；OpenTable 自称是 Instinct 的首家餐厅预订合作伙伴 | [与 OpenTable 合作]({{< relref "/docs/instinct/sources/official/2026-10-30-instinct-opentable-partnership" >}}) |
| 2026-11-18 | Plaid | 为「数千」名美国用户提供只读金融账户连接，用于追踪退款、HSA 报销、分摊账单、起草争议扣款 | [Plaid：金融账户连接]({{< relref "/docs/instinct/sources/community/2026-11-18-plaid-instinct-financial" >}}) |

Shopify 合作的日期来自 Instinct 官方 LinkedIn 帖，帖子只显示相对时间，资料页按二手核对填为 09-28（[与 Shopify 合作]({{< relref "/docs/instinct/sources/official/2026-09-28-instinct-shopify-partnership" >}})）。Zocdoc、Plaid 两篇是合作方的公告，数字（如「数千」用户）是合作方的口径。Zocdoc 的分工说明是：Instinct 检索选项并代用户行动，Zocdoc 核实医生、保险与时段，并把预约直接确认到医生的日历上（[Zocdoc：预约挂号合作]({{< relref "/docs/instinct/sources/community/2026-10-29-zocdoc-instinct-booking" >}})）。

商家一侧也有主动开放的例子：温德姆 CEO 在 2026-10 的三季度财报会上点名 Muse、Dots、Instinct 等可代旅客预订温德姆酒店，温德姆通过中央预订系统直接向这些智能体提供房态和价格（[温德姆开放库存]({{< relref "/docs/industry/sources/media/2026-10-22-skift-wyndham-ai-booking-agents" >}})）。一份旅行订票实测把 Instinct 与 Muse 归入走「订票接口（Booking APIs）」的一类（[旅行订票实测]({{< relref "/docs/industry/sources/community/2026-10-01-assistant-benchmark-travel-report" >}})）。

创始人 Noah Shinn 在访谈中说，他主动拜访垂直平台的高管，用 Instinct 用户与其生态交互的数据谈合作，建议传统企业先在一小部分用户里灰度开放 API；他预告会有让 Instinct 与餐厅系统双向沟通的「重量级合作」，例如告知餐厅这是配偶的生日以争取座位（[Z Finance：Noah Shinn 访谈全译]({{< relref "/docs/instinct/sources/community/2026-09-30-zfinance-noah-shinn-interview" >}})）。这是创始人自述；10-30 的 OpenTable 合作公告只写了找位、预订和改期（[与 OpenTable 合作]({{< relref "/docs/instinct/sources/official/2026-10-30-instinct-opentable-partnership" >}})）。

## 浏览器路径上的拦截与失败

| 时间 | 平台 | 情况 | 资料 |
| --- | --- | --- | --- |
| 2026-09 | Resy | 用户账号因 Instinct 代订被封；Resy 称不允许未经批准的第三方机器人或智能体独立访问 | [AI 抢订餐位]({{< relref "/docs/instinct/sources/media/2026-09-23-cnn-resy-restaurant-ban" >}}) |
| 2026-09 | 阿拉斯加航空 | 会员注册卡在机器人验证墙 | [Gadgets Now：毛伊岛之行]({{< relref "/docs/instinct/sources/media/2026-09-27-instinct-maui-trip-whatsapp" >}}) |
| 2026-10 | 亚马逊、谷歌 | 据 36氪转述 The Verge，Instinct 等智能体无法访问亚马逊；有用户反映 Instinct 清理 Gmail 时被谷歌踢出系统；Instinct 拒绝置评 | [Agent 遭集体拉黑]({{< relref "/docs/industry/sources/media/2026-10-21-36kr-agents-blocked" >}}) |
| 2026-10-22 至 11-08 | 亚马逊 | a16z 测试中 Muse、Instinct、Dots 的每一次亚马逊结账都被挡住，Grok Bot 每次都走到购物车 | [B2A 经济：智能体购物]({{< relref "/docs/industry/sources/community/2026-11-23-b2a-economy-how-agents-buy" >}}) |
| 2026-11 | 票务、LinkedIn、X | 75 天实测中演唱会门票一张未抢到，LinkedIn 自动评论被过滤，X 上发出被截断的帖子 | [75 天长测]({{< relref "/docs/instinct/sources/community/2026-11-04-gregtaieb-75-day-test" >}}) |
| 2026-11 | Dorian（伦敦） | 每小时检查空位，始终没订到；文章称 OpenTable 与达美航空曾封禁或限制 AI 智能体 | [britbrief：伦敦订位实测]({{< relref "/docs/instinct/sources/media/2026-11-17-instinct-book-table-london" >}}) |

a16z 的测试还给出两个数字：Instinct 提出连接外部应用的运行低于 1%，智能体主要依靠自身目录和浏览器；在要求登录账户的商店，智能体每次都在购买流程早期停下，支持访客结账的商店里四款智能体合计 81% 的运行走到结账表单末尾（未单列 Instinct）。文章称 Instinct 最可能把用户引向品牌直营网站而不是大型零售商（[B2A 经济：智能体购物]({{< relref "/docs/industry/sources/community/2026-11-23-b2a-economy-how-agents-buy" >}})）。75 天实测的作者认为失败不只是模型问题，也涉及集成、权限和界面可靠性（[75 天长测]({{< relref "/docs/instinct/sources/community/2026-11-04-gregtaieb-75-day-test" >}})）；AI by Aakash 提醒网站分不清智能体与爬虫，操作过猛账号可能被封（[AI by Aakash：一周实测]({{< relref "/docs/instinct/sources/community/2026-09-18-instinct-ai-review-testing" >}})）。

推断：从 Resy 封号（09 月）到 OpenTable 合作（10-30）、从亚马逊拦截到 Shopify 首批接入，Instinct 在交易环节的做法是把高频场景从浏览器路径迁到合作方直连。伦敦实测文把 OpenTable 列为曾限制智能体的平台，与 OpenTable 后来的合作并不矛盾，但说明合作覆盖的是指定流程，浏览器路径上的限制仍在。

## 授权粒度与失效

- 连接本身没有资料显示分动作授权。Instinct 能做什么，主要由对话中的确认约束：Gadgets Now 记者记录它在分享 WhatsApp 号码、代发邮件前都等确认（[Gadgets Now：毛伊岛之行]({{< relref "/docs/instinct/sources/media/2026-09-27-instinct-maui-trip-whatsapp" >}})），另有实测记录它未经确认发信（见[安全]({{< relref "/docs/instinct/analysis/security" >}})）。
- 账号授权实际给出的是整套账号权限。Gadgets Now 记者让它登录 Instagram 发轮播图时实时提供了双重验证码，作者提醒这等于把锁变成共享钥匙（[Gadgets Now：毛伊岛之行]({{< relref "/docs/instinct/sources/media/2026-09-27-instinct-maui-trip-whatsapp" >}})）；另一位用户记录它为完成任务登录 Avanti 网站、进邮箱点了密码重置链接（[被 Instinct 黑掉]({{< relref "/docs/instinct/sources/community/2026-11-09-instinct-hacked-avanti-password-reset" >}})）。
- Poppy 协议的设计是由用户决定给智能体什么访问权限、商家决定允许执行什么操作，会话基于 OAuth，可以先以访客身份进行（[Poppy 协议发布]({{< relref "/docs/industry/sources/community/2026-10-06-introducing-personal-agent-protocol" >}})）；资料没有说明 Instinct 何时、在哪些商家使用这一协议。Shopify 的店外结账则规定买家逐笔批准、卡号不与智能体共享（[Shop Pay 进 Muse]({{< relref "/docs/industry/sources/media/2026-10-31-allthingsmuse-shop-pay-off-platform" >}})）。
- 失效处理：资料只有用户侧的零散记录。生活有变量的评论认为 Instinct 仍要证明「访问是否稳定、授权能覆盖哪些动作」以及出了问题能否继续处理（[生活有变量：大厂的防守战]({{< relref "/docs/industry/sources/community/2026-10-30-shenghuoyoubianliang-big-tech-defense" >}})）。

## 资料缺口

- 官方连接器清单与各连接器的授权范围（只读 / 可写、可做哪些动作），以及断开后的数据处理。
- Zocdoc 合作是否已按「未来数周」上线；Plaid 银行连接何时结束测试。
- Instinct 实际在哪些商家使用 Poppy 协议或 Shop Pay 店外结账，交易中走合作方直连与走浏览器的比例。
- WHOOP 等测试连接被撤下的原因。
- Instinct 对 Resy、亚马逊、谷歌拦截的回应（对 The Verge 拒绝置评）。

## 主要资料

**官方**

- [与 Shopify 合作]({{< relref "/docs/instinct/sources/official/2026-09-28-instinct-shopify-partnership" >}})：Shopify 商品与 Shop Pay 结账。
- [与 OpenTable 合作]({{< relref "/docs/instinct/sources/official/2026-10-30-instinct-opentable-partnership" >}})：OpenTable 订位合作。

**媒体**

- [TechCrunch：专属邮箱]({{< relref "/docs/instinct/sources/media/2026-09-09-techcrunch-email-address" >}})：Stripe、1Password 合作。
- [Gadgets Now：毛伊岛之行]({{< relref "/docs/instinct/sources/media/2026-09-27-instinct-maui-trip-whatsapp" >}})：值机、会员注册、Instagram 发帖与凭证保管库的实测。
- [The Verge：对比 Muse 实测]({{< relref "/docs/instinct/sources/media/2026-10-09-verge-hands-on-muse" >}})：可连接的 Google Workspace、Slack、Notion 与保险库流程。
- [AI 抢订餐位]({{< relref "/docs/instinct/sources/media/2026-09-23-cnn-resy-restaurant-ban" >}})：Resy 封号事件。
- [britbrief：伦敦订位实测]({{< relref "/docs/instinct/sources/media/2026-11-17-instinct-book-table-london" >}})：伦敦订位未果。
- [Agent 遭集体拉黑]({{< relref "/docs/industry/sources/media/2026-10-21-36kr-agents-blocked" >}})：亚马逊、谷歌拦截的转述。
- [温德姆开放库存]({{< relref "/docs/industry/sources/media/2026-10-22-skift-wyndham-ai-booking-agents" >}})：温德姆开放库存。
- [Shop Pay 进 Muse]({{< relref "/docs/industry/sources/media/2026-10-31-allthingsmuse-shop-pay-off-platform" >}})：Shop Pay 进入个人智能体，Instinct 在首批。

**社区**

- [Zocdoc：预约挂号合作]({{< relref "/docs/instinct/sources/community/2026-10-29-zocdoc-instinct-booking" >}})：Zocdoc 经 MCP 直连。
- [Plaid：金融账户连接]({{< relref "/docs/instinct/sources/community/2026-11-18-plaid-instinct-financial" >}})：Plaid 只读金融连接。
- [免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}})：11 月设置页的连接选项、WHOOP 测试连接。
- [75 天长测]({{< relref "/docs/instinct/sources/community/2026-11-04-gregtaieb-75-day-test" >}})：75 天实测中的平台拦截。
- [Instinct 安全实测]({{< relref "/docs/instinct/sources/community/2026-11-10-instinct-security-test-refractal" >}})：凭证保管库的填写机制。
- [Z Finance：Noah Shinn 访谈全译]({{< relref "/docs/instinct/sources/community/2026-09-30-zfinance-noah-shinn-interview" >}})：创始人谈平台合作。
- [Poppy 协议发布]({{< relref "/docs/industry/sources/community/2026-10-06-introducing-personal-agent-protocol" >}})：Poppy 协议与 Instinct 的伙伴身份。
- [B2A 经济：智能体购物]({{< relref "/docs/industry/sources/community/2026-11-23-b2a-economy-how-agents-buy" >}})：a16z 的购物测试数字。
- [五款智能体并排对照]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}})：连接数量对照。
