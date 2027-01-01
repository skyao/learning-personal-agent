---
title: "Instinct：连接器"
linkTitle: "连接器"
weight: 40
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  Instinct 以账号授权、浏览器操作和合作方直连三条路径接入外部服务：个人数据靠 Google Workspace 等授权，网站靠浏览器加凭证保管库，9 月底起陆续接入 Shopify、OpenTable、Zocdoc、Plaid 等合作方，12 月又加入 DoorDash、Fandango 和只推荐不结账的亚马逊；12-11 版官网首次写出连接器一节，但仍无清单，也没有开放给第三方开发者的连接器市场，浏览器路径频繁被平台拦截。
---

## 概要

- **三条接入路径并存。** 个人数据经账号授权接入（Gmail、日历、Google Workspace、Slack、Notion 等）；没有接口的网站由 Instinct 像人一样用浏览器操作，密码放在凭证保管库（Vault）里填入；2026-09 底起又陆续与 Shopify、OpenTable、Zocdoc、Plaid 建立直连合作，12-07 宣布 DoorDash，12-10 据 Bloomberg 又增加 Fandango，12-21 亚马逊宣布经 Alexa for Shopping 向它提供商品推荐。
- **连接器数量不公开，也没有面向开发者的市场。** 截至 2026-11 的资料里，连接选项是设置页上的十来项；Offhand 的对照表把它写成「Google Workspace 和你的登录」，与 Claude Duet 的 6,000+ 形成对比。12-11 改版的官网首次单列连接器一节，只概括为邮箱、日历、文档和购物应用，仍无清单。Personal Agent Bench 看到，连接器数据单独存为一层索引化数据、放在查询接口之后，未连接的集成在工具面里只回一行状态。
- **浏览器路径是主力，也是瓶颈。** Resy 封号、亚马逊结账全部被挡、Gmail 清理时被谷歌踢出、演唱会门票一张未抢到等记录集中在这条路径上；12 月 Jefferies 的印度实测还记录它只走网站，进不了只有应用的平台；a16z 的测试里 Instinct 提出连接应用的运行低于 1%。
- **合作方直连补上了交易环节。** Shop Pay 结账、OpenTable 订位、Zocdoc 挂号、Plaid 只读金融数据、DoorDash 短信下单，均由合作方或创始人宣布；亚马逊从封锁转为合作，但结账留在自己的应用和网站，Instinct 不能代为下单；Instinct 还是 Sierra 主导的 Personal Agent Protocol（Poppy）的共同开发伙伴。据 Bloomberg 节选，Instinct 已开始与在其内运营的商业伙伴签收入分成协议。12 月与 Google、Telegram、Signal 的合作是分发渠道，不是连接器；创始人称已连接账号随用户在渠道间迁移。
- **授权粒度粗。** 连接后能做什么主要由对话中的确认决定，凭证保管库避免把密码回传到聊天里，但测试者用双重验证码、密码重置链接等例子说明，连接一项服务往往等于交出整套账号权限（见[安全]({{< relref "/docs/instinct/analysis/security" >}})）。

## 三条接入路径

| 路径 | 接入内容 | 资料 |
| --- | --- | --- |
| 账号授权 | Gmail、Google 日历、Google Drive / Workspace；Slack、Notion、GitHub、Granola；银行账户（经 Plaid，只读） | [Gadgets Now：毛伊岛之行]({{< relref "/docs/instinct/sources/media/2026-09-27-instinct-maui-trip-whatsapp" >}})、[The Verge：对比 Muse 实测]({{< relref "/docs/instinct/sources/media/2026-10-09-verge-hands-on-muse" >}})、[免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}})、[Plaid：金融账户连接]({{< relref "/docs/instinct/sources/community/2026-11-18-plaid-instinct-financial" >}}) |
| 浏览器操作 + 凭证保管库 | 航司官网值机、会员注册、餐厅订位、学校门户、LinkedIn、X、Instagram 等没有接口的网站 | [Gadgets Now：毛伊岛之行]({{< relref "/docs/instinct/sources/media/2026-09-27-instinct-maui-trip-whatsapp" >}})、[數位時代实测]({{< relref "/docs/instinct/sources/media/2026-10-02-instinct-hands-on-businessnext" >}})、[75 天长测]({{< relref "/docs/instinct/sources/community/2026-11-04-gregtaieb-75-day-test" >}}) |
| 合作方直连 | Shopify 商品目录与 Shop Pay、OpenTable、Zocdoc（MCP server）、Stripe Link、1Password、DoorDash、Fandango | [与 Shopify 合作]({{< relref "/docs/instinct/sources/official/2026-09-28-instinct-shopify-partnership" >}})、[与 OpenTable 合作]({{< relref "/docs/instinct/sources/official/2026-10-30-instinct-opentable-partnership" >}})、[Zocdoc：预约挂号合作]({{< relref "/docs/instinct/sources/community/2026-10-29-zocdoc-instinct-booking" >}})、[TechCrunch：专属邮箱]({{< relref "/docs/instinct/sources/media/2026-09-09-techcrunch-email-address" >}})、[Instinct短信下单送货]({{< relref "/docs/instinct/sources/media/2026-12-07-techcrunch-instinct-doordash" >}})、[Instinct 扩张到 Android 与自有应用]({{< relref "/docs/instinct/sources/media/2026-12-10-bloomberg-expands-android-app" >}}) |

**账号授权。** WIRED、TechCrunch 等媒体对 Instinct 的描述一致：连接邮件、日历和消息应用（[WIRED：值得冒险的智能体]({{< relref "/docs/instinct/sources/media/2026-09-24-wired-agent-worth-the-risk" >}})、[短信类智能体合集]({{< relref "/docs/industry/sources/media/2026-10-24-techcrunch-text-message-agents" >}})）。The Verge 2026-10-09 的实测写明可连接 Google Workspace、Slack 和 Notion（[The Verge：对比 Muse 实测]({{< relref "/docs/instinct/sources/media/2026-10-09-verge-hands-on-muse" >}})）。2026-11-24 的一篇社区文章截取了新账号设置页（app.instinct.com/workspace），列出的连接选项是 Notion、GitHub、Slack、Granola、Shop Pay、Link、1Password，以及处于测试阶段的 Plaid 银行账户关联；同文提到 8 月截图里有测试版的 WHOOP 健康数据连接，11 月的设置页里已经看不到，也没有官方公告（[免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}})）。TechCrunch 8 月的报道还写到设备的音频、位置、屏幕等数据，那是内测期条款的范围（[TechCrunch：隐私与安全担忧]({{< relref "/docs/instinct/sources/media/2026-08-24-techcrunch-privacy-security" >}})，见[隐私]({{< relref "/docs/instinct/analysis/privacy" >}})）。

官网直到 12-11 改版才有连接器的说法。新增的「与你已经在用的一切配合」一节称，Instinct 连接用户的邮箱、日历、文档和已经在上面购物的应用，「登录一次，并始终掌控它能看到什么、能做什么」；隐私安全一节称它「只看你连接的内容，在购买前会与你确认，你也可以随时移除它的访问权限」（[官网首页]({{< relref "/docs/instinct/sources/official/2026-11-05-instinct-homepage" >}})）。这两句是官方宣称，没有列出具体服务，也没有说明怎样按动作控制权限。

连接后的数据怎样进入智能体，Personal Agent Bench 的账号拆解给了一个侧面：除 git 跟踪的记忆文件外，有一层「索引化连接器数据」放在查询接口之后，工具面中有可运行 SQL 的索引数据存储；未连接的集成在收到帮助请求时只用一行状态作答（[Instinct 拆解]({{< relref "/docs/instinct/sources/community/2026-10-27-instinct-teardown-personal-agent-bench" >}})，见[运行环境]({{< relref "/docs/instinct/analysis/runtime" >}})）。连接状态挂在账号上而不是渠道上：12 月 Instinct 进入 Google Messages、WhatsApp 在多数国家受限时，创始人称换到任何渠道，「你的记忆、已连接账号和进行中的任务都会随你迁移」（[Meta 限制 Instinct 用 WhatsApp]({{< relref "/docs/instinct/sources/media/2026-12-10-engadget-whatsapp-ban" >}})，另见[Instinct 进入 Google Messages]({{< relref "/docs/instinct/sources/media/2026-12-10-androidauthority-google-messages" >}})）。Android Authority 指出，尚不清楚 Instinct 能否读取用户与它的对话之外的其他 Google Messages 会话（[Instinct 进入 Google Messages]({{< relref "/docs/instinct/sources/media/2026-12-10-androidauthority-google-messages" >}})）。

**浏览器操作与凭证保管库。** 没有接口的网站由 Instinct 自己登录操作。Gadgets Now 记者的毛伊岛行程中，它完成了网上值机、录入护照和 APIS 数据、改餐食、注册卡塔尔航空会员，但在阿拉斯加航空的会员注册上「在一道机器人验证墙前止步」；卡号和密码通过安全链接传入保管库，不留在聊天记录中（[Gadgets Now：毛伊岛之行]({{< relref "/docs/instinct/sources/media/2026-09-27-instinct-maui-trip-whatsapp" >}})）。The Verge 也描述了用户经链接在「安全保险库」里填写登录信息的流程（[The Verge：对比 Muse 实测]({{< relref "/docs/instinct/sources/media/2026-10-09-verge-hands-on-muse" >}})）。Refractal 的安全测试说明，智能体请求把已保存的密码填入网站，无需把原始值读回聊天（[Instinct 安全实测]({{< relref "/docs/instinct/sources/community/2026-11-10-instinct-security-test-refractal" >}})）。Personal Agent Bench 称保险库设计为只填不读，智能体能把卡号填进结账表单，「却无法把它读回给你」，密码根本不经过消息渠道；租用的云浏览器可以使用用户保存的登录信息（[Instinct 拆解]({{< relref "/docs/instinct/sources/community/2026-10-27-instinct-teardown-personal-agent-bench" >}})）。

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
| 2026-12-07 | DoorDash | 连接 DoorDash 账号一次，即可短信下单餐厅、杂货店、零售店的商品，送货上门；可从邀请、购物清单或食谱截图中取日期、地址和商品 | [Instinct短信下单送货]({{< relref "/docs/instinct/sources/media/2026-12-07-techcrunch-instinct-doordash" >}}) |
| 2026-12-10 | Fandango（及 DoorDash） | Bloomberg 节选称 Instinct 同日推出自有应用时增加对 DoorDash、Fandango 的支持，未说明 Fandango 的具体功能 | [Instinct 扩张到 Android 与自有应用]({{< relref "/docs/instinct/sources/media/2026-12-10-bloomberg-expands-android-app" >}}) |
| 2026-12-21 | 亚马逊 | 美国的 iMessage、RCS 用户谈到购物时，推荐里可以出现亚马逊商品，由 Instinct 与 Alexa for Shopping 两个智能体经亚马逊的 Shopping MCP 对话取得；无需设置，也不用关联亚马逊账号；结账要点链接转到亚马逊应用或网站 | [Amazon 合作公告]({{< relref "/docs/instinct/sources/official/2026-12-21-amazon-partnership" >}})、[GeekWire 解读 Amazon 交易]({{< relref "/docs/instinct/sources/media/2026-12-21-geekwire-amazon-deal" >}}) |

Shopify 合作的日期来自 Instinct 官方 LinkedIn 帖，帖子只显示相对时间，资料页按二手核对填为 09-28（[与 Shopify 合作]({{< relref "/docs/instinct/sources/official/2026-09-28-instinct-shopify-partnership" >}})）。Zocdoc、Plaid 两篇是合作方的公告，数字（如「数千」用户）是合作方的口径。DoorDash 合作出自 Shinn 在 X 上的帖子，TechCrunch 引用其原话：「把你的 DoorDash 账号连接一次，然后给它发短信说要什么。」报道没有说明接入方式是 API 还是浏览器，也没有说明开放地区（[Instinct短信下单送货]({{< relref "/docs/instinct/sources/media/2026-12-07-techcrunch-instinct-doordash" >}})）。Zocdoc 的分工说明是：Instinct 检索选项并代用户行动，Zocdoc 核实医生、保险与时段，并把预约直接确认到医生的日历上（[Zocdoc：预约挂号合作]({{< relref "/docs/instinct/sources/community/2026-10-29-zocdoc-instinct-booking" >}})）。

**亚马逊的合作只开放推荐。** GeekWire 称这是亚马逊 9 月封锁 Muse 以来与外部购物智能体的首个已知交易：外部智能体可以经亚马逊自己的购物助手接触商品目录，结账、客户关系和赞助商品的展示机会都留在亚马逊；亚马逊没有披露财务条款，也没有说明其他智能体能否获得同样的接入。亚马逊 CEO Andy Jassy 前一周称正与「每一家」横向智能体交谈，合作需要「恰当的价值交换」（[GeekWire 解读 Amazon 交易]({{< relref "/docs/instinct/sources/media/2026-12-21-geekwire-amazon-deal" >}})）。用户可以告诉 Instinct 自己愿意在哪里购物，它会记住；转到亚马逊之前可以让它替换或移除商品（[Amazon 合作公告]({{< relref "/docs/instinct/sources/official/2026-12-21-amazon-partnership" >}})）。对 Instinct 而言，这补上了此前看不到亚马逊价格与商品的缺口，代购亚马逊商品仍不可行。

合作开始带来收入。据 Bloomberg 12-10 的节选，Shinn 在采访中称公司已开始与可在 Instinct 内运营的商业伙伴启动收入分成协议；每笔交易最高抽取 20%–30% 的说法只见于 Techmeme 标题转述，不在节选原文内（[Instinct 扩张到 Android 与自有应用]({{< relref "/docs/instinct/sources/media/2026-12-10-bloomberg-expands-android-app" >}})，商业模式见[商业与规模]({{< relref "/docs/instinct/analysis/business" >}})）。同周与 Google（RCS for Business 进入 Google Messages）、Telegram、Signal 的合作属于分发渠道（[Noah Shinn 谈应用与 Google 合作]({{< relref "/docs/instinct/sources/community/2026-12-10-sources-noah-shinn-app-google" >}})、[Instinct 进入 Google Messages]({{< relref "/docs/instinct/sources/media/2026-12-10-androidauthority-google-messages" >}})），见[交互渠道]({{< relref "/docs/instinct/analysis/channels" >}})。

商家一侧也有主动开放的例子：温德姆 CEO 在 2026-10 的三季度财报会上点名 Muse、Dots、Instinct 等可代旅客预订温德姆酒店，温德姆通过中央预订系统直接向这些智能体提供房态和价格（[温德姆开放库存]({{< relref "/docs/industry/sources/media/2026-10-22-skift-wyndham-ai-booking-agents" >}})）。一份旅行订票实测把 Instinct 与 Muse 归入走「订票接口（Booking APIs）」的一类（[旅行订票实测]({{< relref "/docs/industry/sources/community/2026-10-01-assistant-benchmark-travel-report" >}})）。

创始人 Noah Shinn 在访谈中说，他主动拜访垂直平台的高管，用 Instinct 用户与其生态交互的数据谈合作，建议传统企业先在一小部分用户里灰度开放 API；他预告会有让 Instinct 与餐厅系统双向沟通的「重量级合作」，例如告知餐厅这是配偶的生日以争取座位（[Z Finance：Noah Shinn 访谈整理]({{< relref "/docs/instinct/sources/community/2026-09-30-zfinance-noah-shinn-interview" >}})）。这是创始人自述；10-30 的 OpenTable 合作公告只写了找位、预订和改期（[与 OpenTable 合作]({{< relref "/docs/instinct/sources/official/2026-10-30-instinct-opentable-partnership" >}})）。

## 浏览器路径上的拦截与失败

| 时间 | 平台 | 情况 | 资料 |
| --- | --- | --- | --- |
| 2026-09 | Resy | 用户账号因 Instinct 代订被封；Resy 称不允许未经批准的第三方机器人或智能体独立访问 | [AI 抢订餐位]({{< relref "/docs/instinct/sources/media/2026-09-23-cnn-resy-restaurant-ban" >}}) |
| 2026-09 | 阿拉斯加航空 | 会员注册卡在机器人验证墙 | [Gadgets Now：毛伊岛之行]({{< relref "/docs/instinct/sources/media/2026-09-27-instinct-maui-trip-whatsapp" >}}) |
| 2026-10 | 亚马逊、谷歌 | 据 36氪转述 The Verge，Instinct 等智能体无法访问亚马逊；有用户反映 Instinct 清理 Gmail 时被谷歌踢出系统；Instinct 拒绝置评 | [Agent 遭集体拉黑]({{< relref "/docs/industry/sources/media/2026-10-21-36kr-agents-blocked" >}}) |
| 2026-10-22 至 11-08 | 亚马逊 | a16z 测试中 Muse、Instinct、Dots 的每一次亚马逊结账都被挡住，Grok Bot 每次都走到购物车 | [B2A 经济：智能体购物]({{< relref "/docs/industry/sources/community/2026-11-23-b2a-economy-how-agents-buy" >}}) |
| 2026-11 | 票务、LinkedIn、X | 75 天实测中演唱会门票一张未抢到，LinkedIn 自动评论被过滤，X 上发出被截断的帖子 | [75 天长测]({{< relref "/docs/instinct/sources/community/2026-11-04-gregtaieb-75-day-test" >}}) |
| 2026-11 | Dorian（伦敦） | 每小时检查空位，始终没订到；文章称 OpenTable 与达美航空曾封禁或限制 AI 智能体 | [britbrief：伦敦订位实测]({{< relref "/docs/instinct/sources/media/2026-11-17-instinct-book-table-london" >}}) |
| 2026-09-27 之后约六周 | Amazon、Target、Walmart | Deepwater 的九次真实购物里完成 5 次：Uber Eats 与 DoorDash 的三次全部完成，Walmart、Nespresso 各一次；Target 订单未完成，亚马逊没有任何智能体完成结账；Walmart 在另一笔订单上拒绝了它的 Link 一次性卡 | [Deepwater 六款基准]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}}) |
| 2026-12 | Swiggy、Ownly、Toing（印度） | Jefferies 实测中，Swiggy 上 UPI 与货到付款均失败，Zomato 上 UPI 二维码付款成功；Instinct 只走网站，进不了只有应用的 Ownly、Toing；各平台须分别完成 OTP 验证才能看到最终价格 | [Jefferies 印度实测]({{< relref "/docs/instinct/sources/media/2026-12-08-jefferies-india-food-delivery-test" >}}) |

a16z 的测试还给出两个数字：Instinct 提出连接外部应用的运行低于 1%，智能体主要依靠自身目录和浏览器；在要求登录账户的商店，智能体每次都在购买流程早期停下，支持访客结账的商店里四款智能体合计 81% 的运行走到结账表单末尾（未单列 Instinct）。文章称 Instinct 最可能把用户引向品牌直营网站而不是大型零售商（[B2A 经济：智能体购物]({{< relref "/docs/industry/sources/community/2026-11-23-b2a-economy-how-agents-buy" >}})）。据 ET Now 报道的 Jefferies 实测，Zomato 应用里的折扣比网站高，而「Instinct 通过网站而不是手机应用下单」（[Jefferies 印度实测]({{< relref "/docs/instinct/sources/media/2026-12-08-jefferies-india-food-delivery-test" >}})）。75 天实测的作者认为失败不只是模型问题，也涉及集成、权限和界面可靠性（[75 天长测]({{< relref "/docs/instinct/sources/community/2026-11-04-gregtaieb-75-day-test" >}})）；AI by Aakash 提醒网站分不清智能体与爬虫，操作过猛账号可能被封（[AI by Aakash：一周实测]({{< relref "/docs/instinct/sources/community/2026-09-18-instinct-ai-review-testing" >}})）。

Nile 12-07 的同题购物实测中，Instinct 对三个 Amazon 商品都说看不到价格，其他网站都能找到；Nile 认为这与 Amazon 更广泛地限制智能体相符，但五个请求证明不了这一点（[Nile：三款购物实测]({{< relref "/docs/industry/sources/community/2026-12-08-nile-shopping-agents-test" >}})）。该测试早于 12-21 的亚马逊合作，账号也在美国以外。

推断：从 Resy 封号（09 月）到 OpenTable 合作（10-30）、从亚马逊拦截到 Shopify 首批接入，Instinct 在交易环节的做法是把高频场景从浏览器路径迁到合作方直连。伦敦实测文把 OpenTable 列为曾限制智能体的平台，与 OpenTable 后来的合作并不矛盾，但说明合作覆盖的是指定流程，浏览器路径上的限制仍在。12-21 的亚马逊合作走得更窄：平台只让出推荐，不让出结账。

## 授权粒度与失效

- 连接本身没有资料显示分动作授权。12-11 版官网称用户可以「始终掌控它能看到什么、能做什么」（[官网首页]({{< relref "/docs/instinct/sources/official/2026-11-05-instinct-homepage" >}})），但没有说明控制的粒度。Instinct 能做什么，主要由对话中的确认约束：Gadgets Now 记者记录它在分享 WhatsApp 号码、代发邮件前都等确认（[Gadgets Now：毛伊岛之行]({{< relref "/docs/instinct/sources/media/2026-09-27-instinct-maui-trip-whatsapp" >}})），另有实测记录它未经确认发信（见[安全]({{< relref "/docs/instinct/analysis/security" >}})）。
- 浏览器路径没有资料显示有单独的控制。Dots 的管理员可以停用云端浏览器、按域名放行或屏蔽，Grok Bot 有 Enterprise 的网络控制和管站内操作的 Auto-review 规则，Muse 有网页访问的询问档与按网站放行（[Dots：连接器]({{< relref "/docs/dots/analysis/connectors" >}})、[Grok Bot：连接器]({{< relref "/docs/grok-bot/analysis/connectors" >}})、[Muse：连接器]({{< relref "/docs/muse/analysis/connectors" >}})）；Instinct 截至 12-13 的资料里，既没有网站允许或屏蔽列表，也没有网页访问的询问设置，更没有按网站设只读，浏览器路径上能做什么只受对话中的确认和所登录账号本身的权限约束。考虑到浏览器是 Instinct 的主力路径，这是四家里控制最少的一种。
- 账号授权实际给出的是整套账号权限。Gadgets Now 记者让它登录 Instagram 发轮播图时实时提供了双重验证码，作者提醒这等于把锁变成共享钥匙（[Gadgets Now：毛伊岛之行]({{< relref "/docs/instinct/sources/media/2026-09-27-instinct-maui-trip-whatsapp" >}})）；另一位用户记录它为完成任务登录 Avanti 网站、进邮箱点了密码重置链接（[被 Instinct 黑掉]({{< relref "/docs/instinct/sources/community/2026-11-09-instinct-hacked-avanti-password-reset" >}})）。一位自建同类智能体的作者指出，Gmail 没有「写草稿但绝不发送」这样的权限，刹车只能做在智能体自己的代码里（[Instinct 六周长测]({{< relref "/docs/instinct/sources/community/2026-12-09-haroon-six-weeks" >}})，作者称不了解 Instinct 的内部实现）。
- 银行是一个例外的方向。Personal Agent Bench 转述 CNBC 10-13 的报道：摩根大通不允许第三方用客户的银行凭证登录，支持经开放银行提供商的客户授权数据共享，花旗说法大致相同，嘉信称会阻止代客登录的智能体；该站没有找到 Instinct 描述银行连接的页面（[Instinct 拆解]({{< relref "/docs/instinct/sources/community/2026-10-27-instinct-teardown-personal-agent-bench" >}})）。11-18 的 Plaid 只读连接走的正是开放银行这条路径（[Plaid：金融账户连接]({{< relref "/docs/instinct/sources/community/2026-11-18-plaid-instinct-financial" >}})）。
- Poppy 协议的设计是由用户决定给智能体什么访问权限、商家决定允许执行什么操作，会话基于 OAuth，可以先以访客身份进行（[Poppy 协议发布]({{< relref "/docs/industry/sources/community/2026-10-06-introducing-personal-agent-protocol" >}})）；资料没有说明 Instinct 何时、在哪些商家使用这一协议。Shopify 的店外结账则规定买家逐笔批准、卡号不与智能体共享（[Shop Pay 进 Muse]({{< relref "/docs/industry/sources/media/2026-10-31-allthingsmuse-shop-pay-off-platform" >}})）。
- 付款：12-11 版官网称 Instinct「可以使用 Link 或信用卡安全地处理付款」，配图是用 Link 付电费前请求批准（[官网首页]({{< relref "/docs/instinct/sources/official/2026-11-05-instinct-homepage" >}})）。Top5Apps 依据厂商文档称，Instinct「只保证 Stripe Link 购买的确认」（[5 款智能体 12 月评测]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})）；一篇个人博客的综述称它与 Muse 一样用 Link 一次性卡，用户先审核金额（[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})）。在印度，Jefferies 实测中它在 WhatsApp 内生成 UPI 二维码收款（[Jefferies 印度实测]({{< relref "/docs/instinct/sources/media/2026-12-08-jefferies-india-food-delivery-test" >}})）。
- 第三方基准没有测真实连接：Assistant Analysis 9-19 的基准未接入真实的 Gmail、日历和支付账户（[Instinct 基准聚焦]({{< relref "/docs/instinct/sources/community/2026-09-23-instinct-assistant-analysis" >}})）。
- 失效处理：资料只有用户侧的零散记录。生活有变量的评论认为 Instinct 仍要证明「访问是否稳定、授权能覆盖哪些动作」以及出了问题能否继续处理（[生活有变量：大厂的防守战]({{< relref "/docs/industry/sources/community/2026-10-30-shenghuoyoubianliang-big-tech-defense" >}})）。

## 资料缺口

- 官方连接器清单与各连接器的授权范围（只读 / 可写、可做哪些动作），以及断开后的数据处理。
- 浏览器路径有没有网站层面的设置（放行或屏蔽哪些网站、访问前是否询问）。
- Zocdoc 合作是否已按「未来数周」上线；Plaid 银行连接何时结束测试。
- Instinct 实际在哪些商家使用 Poppy 协议或 Shop Pay 店外结账，交易中走合作方直连与走浏览器的比例。
- WHOOP 等测试连接被撤下的原因。
- DoorDash、Fandango 合作的接入方式（API 还是浏览器）、开放地区，以及 Fandango 的具体功能（Bloomberg 只有节选）。
- 收入分成协议的合作方名单与比例；20%–30% 只有媒体转述；亚马逊合作的财务条款。
- 12-11 版官网所说「掌控它能看到什么、能做什么」在设置中对应哪些开关。
- 亚马逊推荐在实际对话中出现的频率、是否标明来源、赞助商品是否影响推荐；上线后的第三方实测。
- 经 Google Messages 使用时 Instinct 能访问哪些消息。
- Instinct 对 Resy、亚马逊、谷歌拦截的回应（对 The Verge 拒绝置评）。

## 主要资料

**官方**

- [与 Shopify 合作]({{< relref "/docs/instinct/sources/official/2026-09-28-instinct-shopify-partnership" >}})：Shopify 商品与 Shop Pay 结账。
- [与 OpenTable 合作]({{< relref "/docs/instinct/sources/official/2026-10-30-instinct-opentable-partnership" >}})：OpenTable 订位合作。
- [Amazon 合作公告]({{< relref "/docs/instinct/sources/official/2026-12-21-amazon-partnership" >}})：亚马逊商品推荐与结账边界。
- [官网首页]({{< relref "/docs/instinct/sources/official/2026-11-05-instinct-homepage" >}})：12-11 版官网的连接器、隐私与付款说法。

**媒体**

- [TechCrunch：专属邮箱]({{< relref "/docs/instinct/sources/media/2026-09-09-techcrunch-email-address" >}})：Stripe、1Password 合作。
- [GeekWire 解读 Amazon 交易]({{< relref "/docs/instinct/sources/media/2026-12-21-geekwire-amazon-deal" >}})：亚马逊交易的背景、未披露的条款与 Jassy 的说法。
- [Gadgets Now：毛伊岛之行]({{< relref "/docs/instinct/sources/media/2026-09-27-instinct-maui-trip-whatsapp" >}})：值机、会员注册、Instagram 发帖与凭证保管库的实测。
- [The Verge：对比 Muse 实测]({{< relref "/docs/instinct/sources/media/2026-10-09-verge-hands-on-muse" >}})：可连接的 Google Workspace、Slack、Notion 与保险库流程。
- [AI 抢订餐位]({{< relref "/docs/instinct/sources/media/2026-09-23-cnn-resy-restaurant-ban" >}})：Resy 封号事件。
- [britbrief：伦敦订位实测]({{< relref "/docs/instinct/sources/media/2026-11-17-instinct-book-table-london" >}})：伦敦订位未果。
- [Agent 遭集体拉黑]({{< relref "/docs/industry/sources/media/2026-10-21-36kr-agents-blocked" >}})：亚马逊、谷歌拦截的转述。
- [温德姆开放库存]({{< relref "/docs/industry/sources/media/2026-10-22-skift-wyndham-ai-booking-agents" >}})：温德姆开放库存。
- [Shop Pay 进 Muse]({{< relref "/docs/industry/sources/media/2026-10-31-allthingsmuse-shop-pay-off-platform" >}})：Shop Pay 进入个人智能体，Instinct 在首批。
- [Instinct短信下单送货]({{< relref "/docs/instinct/sources/media/2026-12-07-techcrunch-instinct-doordash" >}})：DoorDash 合作。
- [Instinct 扩张到 Android 与自有应用]({{< relref "/docs/instinct/sources/media/2026-12-10-bloomberg-expands-android-app" >}})：增加 DoorDash、Fandango 支持与收入分成协议（节选）。
- [Instinct 进入 Google Messages]({{< relref "/docs/instinct/sources/media/2026-12-10-androidauthority-google-messages" >}})、[Meta 限制 Instinct 用 WhatsApp]({{< relref "/docs/instinct/sources/media/2026-12-10-engadget-whatsapp-ban" >}})：Google Messages 渠道、已连接账号跨渠道迁移。
- [Jefferies 印度实测]({{< relref "/docs/instinct/sources/media/2026-12-08-jefferies-india-food-delivery-test" >}})：Jefferies 印度实测的付款与平台限制。

**社区**

- [Zocdoc：预约挂号合作]({{< relref "/docs/instinct/sources/community/2026-10-29-zocdoc-instinct-booking" >}})：Zocdoc 经 MCP 直连。
- [Plaid：金融账户连接]({{< relref "/docs/instinct/sources/community/2026-11-18-plaid-instinct-financial" >}})：Plaid 只读金融连接。
- [免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}})：11 月设置页的连接选项、WHOOP 测试连接。
- [75 天长测]({{< relref "/docs/instinct/sources/community/2026-11-04-gregtaieb-75-day-test" >}})：75 天实测中的平台拦截。
- [Instinct 安全实测]({{< relref "/docs/instinct/sources/community/2026-11-10-instinct-security-test-refractal" >}})：凭证保管库的填写机制。
- [Z Finance：Noah Shinn 访谈整理]({{< relref "/docs/instinct/sources/community/2026-09-30-zfinance-noah-shinn-interview" >}})：创始人谈平台合作。
- [Poppy 协议发布]({{< relref "/docs/industry/sources/community/2026-10-06-introducing-personal-agent-protocol" >}})：Poppy 协议与 Instinct 的伙伴身份。
- [B2A 经济：智能体购物]({{< relref "/docs/industry/sources/community/2026-11-23-b2a-economy-how-agents-buy" >}})：a16z 的购物测试数字。
- [Deepwater 六款基准]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})：九次真实购物的商家与结果。
- [五款智能体并排对照]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}})：连接数量对照。
- [Instinct 拆解]({{< relref "/docs/instinct/sources/community/2026-10-27-instinct-teardown-personal-agent-bench" >}})：索引化连接器数据、只填不读的保险库、银行凭证登录的限制。
- [Instinct 基准聚焦]({{< relref "/docs/instinct/sources/community/2026-09-23-instinct-assistant-analysis" >}})：基准未接入真实账户。
- [Instinct 六周长测]({{< relref "/docs/instinct/sources/community/2026-12-09-haroon-six-weeks" >}})：Gmail 授权范围的限制。
- [Noah Shinn 谈应用与 Google 合作]({{< relref "/docs/instinct/sources/community/2026-12-10-sources-noah-shinn-app-google" >}})：Google、Telegram、Signal 分发合作。
- [5 款智能体 12 月评测]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})、[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})：Stripe Link 付款与确认。
- [Nile：三款购物实测]({{< relref "/docs/industry/sources/community/2026-12-08-nile-shopping-agents-test" >}})：同题购物中 Amazon 价格取不到。
