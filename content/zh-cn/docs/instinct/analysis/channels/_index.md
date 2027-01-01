---
title: "Instinct：交互渠道"
linkTitle: "交互渠道"
weight: 50
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  Instinct 起初不做独立 App，入口是 iMessage、WhatsApp、短信、电话和邮件，另有网页工作区；2026-12-09 起经 RCS 进入美国的 Google Messages，12-10 发布 Android 应用（iOS 早期访问）并扩展到 Signal、Telegram，官网 12-11 改版随之列出多渠道与应用。它有自己的 iPhone、WhatsApp 账号和邮箱，以自己的身份对外联系；10 月起可进群聊、与他人的 Instinct 协作。纯消息形态在评测中两极分化；12-14 起 Meta 在多数国家停掉它的 WhatsApp 渠道，截至 12-28 只在英国、欧洲经济区、以色列、土耳其和巴西可用，其中以色列是停用九天后依竞争法庭的禁令于 12-23 恢复的。
---

## 概要

- **消息应用仍是主界面，12 月起加上自有应用。** 改版前的官网主打没有新界面，用户通过 iMessage、WhatsApp、短信、电话和邮件联系它，另有网页工作区（app.instinct.com）管理连接与设置。12-09 起经 RCS for Business 进入美国的 Google Messages；12-10 发布首个 Android 独立应用，iOS 版为早期访问，并宣布与 Google、Telegram、Signal 的分发合作；12-11 改版的官网列出短信、电话、Signal、Telegram、RCS 与 iOS、Android 应用。Telegram 在 12 月以前只有一篇社区文章提到，Engadget 12-10 称此前已可用；Mac 应用仍只有一篇资料提到。
- **智能体有自己的身份。** 创始人称 Instinct 背后是一台 iPhone，它有 WhatsApp 账号和邮箱地址；2026-09 起发放专属邮箱，用于注册账号、联系商家；Concierge 电话代办 09-16 起分批开放。
- **从一对一走向多人。** 「可信网络」让用户的 Instinct 与家人、同事的 Instinct 协作；群聊 10-05 进入早期访问，据官方帖 10-27 起 iMessage 群聊向全部用户开放，群组有自己的 Instinct，不接触成员的个人数据。
- **对话即审批。** 没有弹窗式的审批界面，用户在消息里回复什么，它就据此行动；这让界面极简，也让用户看不清它在做什么。
- **评价两极，渠道受制于人。** The Verge、Android Authority 称赞它像真人一样回消息；WIRED 称纯短信是「无法接受的缺陷」，Business Insider 嫌订一份沙拉要 9 条短信。WhatsApp 属于 Meta，11-01 它曾在 WhatsApp 上停止回复，创始人称是付款配置错误。12-10 Shinn 宣布 12-14 起 Meta 限制个人助手使用 WhatsApp，Instinct 只在欧洲、巴西和土耳其保留这一渠道；Meta 称通用 AI 助手不得使用 WhatsApp Business API。随后两地监管机构介入：英国 CMA 12-14 实施临时措施，要求 Meta 按调查前的条款放行竞品智能体；以色列竞争法庭 12-16 下达临时禁令，Instinct 12-23 起逐步恢复。Shinn 称换渠道时记忆、已连接账号和进行中的任务随用户迁移，资料中没有迁移的实测；他同时确认会推出独立应用，但称 Instinct「首先是为原生消息平台设计的」，应用只是补充界面。

## 从「没有新界面」到多渠道加自有应用

改版前的官网以没有新界面为主打说法：Top5Apps 称 Instinct 的推介浓缩在主页的这一句话里（[5 款智能体 12 月评测]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})），Assistant Analysis 9 月也转述公司称没有新的界面（[Instinct 基准聚焦]({{< relref "/docs/instinct/sources/community/2026-09-23-instinct-assistant-analysis" >}})）。2026-11-28 首页底部的三个入口换成一个「Text Instinct」，指向网页工作区的登录页。2026-12-11 发现首页整体改版：「无论你在哪里都可以使用它」一节写「给它发短信或打电话，就像对朋友一样。Instinct 还可以在 Signal、Telegram 和 RCS 上使用，或者你可以下载 iOS 和 Android 应用」，这是官网首次提到应用，但没有区分 Android 已发布、iOS 仍是早期访问；入口仍是指向登录页的「Text Instinct」（[官网首页]({{< relref "/docs/instinct/sources/official/2026-11-05-instinct-homepage" >}})）。改版前，创始人在 12-02 的访谈中这样描述：它有一部手机，因为是 iPhone，所以能用 iMessage 给用户发短信；它有一个 WhatsApp 账号；想发邮件也可以，因为它有邮箱地址；「它不是一个超级 App」（[播客：Noah Shinn 谈 Instinct]({{< relref "/docs/instinct/sources/media/2026-12-02-david-senra-noah-shinn-interview" >}})）。

各资料列出的渠道：

| 资料 | 日期 | 列出的渠道 |
| --- | --- | --- |
| [TechCrunch：隐私与安全担忧]({{< relref "/docs/instinct/sources/media/2026-08-24-techcrunch-privacy-security" >}}) | 2026-08-24 | 短信；通过短信、WhatsApp 呼叫 |
| [Gadgets Now：毛伊岛之行]({{< relref "/docs/instinct/sources/media/2026-09-27-instinct-maui-trip-whatsapp" >}}) | 2026-09-27 | WhatsApp、iMessage、电话；另有 Mac 应用 |
| [The Verge：对比 Muse 实测]({{< relref "/docs/instinct/sources/media/2026-10-09-verge-hands-on-muse" >}}) | 2026-10-09 | iMessage、WhatsApp、邮件；凡能收发短信处（CarPlay、手表）都可用 |
| [Android Authority：一个月使用]({{< relref "/docs/instinct/sources/media/2026-10-17-androidauthority-one-month" >}}) | 2026-10-17 | WhatsApp、iMessage 以及「自己的应用」 |
| [Poke 替代品对照]({{< relref "/docs/industry/sources/community/2026-11-25-poke-alternatives-ai-assistants-text" >}}) | 2026-11-25 | 短信和电话 |
| [免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}}) | 2026-11-24 | WhatsApp、iMessage 或 Telegram |
| [5 款智能体 12 月评测]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}}) | 2026-12-11 更新 | 「根本没有应用」，通过 iMessage、WhatsApp 和电话运作 |
| [巴西 WhatsApp 可用]({{< relref "/docs/instinct/sources/media/2026-12-04-antihype-brazil-whatsapp" >}}) | 2026-12-04 | 据官网：WhatsApp、iMessage、SMS 或电话，无需安装；编辑部实测 WhatsApp |
| [Instinct 拆解]({{< relref "/docs/instinct/sources/community/2026-10-27-instinct-teardown-personal-agent-bench" >}}) | 2026-10-27 | WhatsApp、短信、iMessage，或产品给的邮件地址；网页应用是管理面板 |
| [Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}}) | 2026-12-02 | 「无界面，iMessage / WhatsApp / 电话」，无 App |
| [Jefferies 印度实测]({{< relref "/docs/instinct/sources/media/2026-12-08-jefferies-india-food-delivery-test" >}}) | 2026-12-08 | 通过 WhatsApp 和 iMessage，不需另外下载应用 |
| [Meta 限制 Instinct 用 WhatsApp]({{< relref "/docs/instinct/sources/media/2026-12-10-engadget-whatsapp-ban" >}}) | 2026-12-10 | 此前经 iMessage、Telegram、WhatsApp；新发布 Android 应用，iOS 早期访问，经 RCS 接入 Google Messages |
| [官网首页]({{< relref "/docs/instinct/sources/official/2026-11-05-instinct-homepage" >}}) | 2026-12-11 版 | 短信、电话、Signal、Telegram、RCS，iOS 与 Android 应用 |
| [Instinct AI 指南]({{< relref "/docs/instinct/sources/community/2026-12-29-instinct-waitlist-hands-on" >}}) | 2026-12-28 查看 | iMessage、iOS 与 Android 应用、RCS；主页另列 Telegram、Signal、语音通话；WhatsApp 限五个地区 |

12 月以前，iMessage、WhatsApp、电话三项是各资料的共同部分，邮件与网页工作区有官方或实测出处（[播客：Noah Shinn 谈 Instinct]({{< relref "/docs/instinct/sources/media/2026-12-02-david-senra-noah-shinn-interview" >}})、[官网首页]({{< relref "/docs/instinct/sources/official/2026-11-05-instinct-homepage" >}})、[AI by Aakash：一周实测]({{< relref "/docs/instinct/sources/community/2026-09-18-instinct-ai-review-testing" >}})）。网页工作区在 9 月的登录方式是在 app.instinct.co 输入短信验证码（[Instinct 基准聚焦]({{< relref "/docs/instinct/sources/community/2026-09-23-instinct-assistant-analysis" >}})）；Personal Agent Bench 检查的账户上，网页应用是管理面板，其中的聊天路由在功能标志层面被关闭（[Instinct 拆解]({{< relref "/docs/instinct/sources/community/2026-10-27-instinct-teardown-personal-agent-bench" >}})）。

Telegram 的说法前后不一。11 月以前只有 [免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}}) 一文写 Telegram；12-10 Engadget 称 Instinct「直到不久前还只能通过 iMessage、Telegram 和 WhatsApp 这类聊天应用使用」，所附截图显示 Instinct 界面把 WhatsApp、Telegram、Signal 列为消息渠道选项（[Meta 限制 Instinct 用 WhatsApp]({{< relref "/docs/instinct/sources/media/2026-12-10-engadget-whatsapp-ban" >}})），Android Authority 也称网页工作区的 Contact Instinct 区域列出这三者（[Instinct 进入 Google Messages]({{< relref "/docs/instinct/sources/media/2026-12-10-androidauthority-google-messages" >}})）；Bloomberg 与 Sources 同日则把 Signal、Telegram 写成正在扩展或新宣布的分发合作（[Instinct 扩张到 Android 与自有应用]({{< relref "/docs/instinct/sources/media/2026-12-10-bloomberg-expands-android-app" >}})、[Noah Shinn 谈应用与 Google 合作]({{< relref "/docs/instinct/sources/community/2026-12-10-sources-noah-shinn-app-google" >}})），Ctech 写公司「已将可用范围扩展到 Signal 和 Telegram」（[以色列拟申请临时禁令]({{< relref "/docs/instinct/sources/media/2026-12-13-ctech-israel-whatsapp-injunction" >}})）。资料无法确定 Telegram 何时开通。Mac 应用仍只有 [Gadgets Now：毛伊岛之行]({{< relref "/docs/instinct/sources/media/2026-09-27-instinct-maui-trip-whatsapp" >}}) 一篇提到。[Android Authority：一个月使用]({{< relref "/docs/instinct/sources/media/2026-10-17-androidauthority-one-month" >}}) 10 月所说「自己的应用」可能指网页工作区，这是推断；[Instinct 拆解]({{< relref "/docs/instinct/sources/community/2026-10-27-instinct-teardown-personal-agent-bench" >}}) 记录的网页应用不能直接聊天，与这一推断不完全相符。

Top5Apps 12-11 更新的版本仍写 Instinct「根本没有应用」（[5 款智能体 12 月评测]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})），这一版晚于 12-10 的应用发布，Instinct 一节没有随之更新。

## 12 月的渠道扩张：Google Messages、Android 应用、Signal 与 Telegram

| 日期 | 事件 | 资料 |
| --- | --- | --- |
| 2026-12-01 | 修订后的隐私政策描述带 Face ID 的手机应用、Vault 与设置菜单；12-04 美国与巴西 App Store 均无 Spear Street 的应用 | [巴西 WhatsApp 可用]({{< relref "/docs/instinct/sources/media/2026-12-04-antihype-brazil-whatsapp" >}}) |
| 2026-12-09 | Shinn 在 X 上宣布与 Google 合作，经 RCS for Business 进入 Google Messages：美国已上线，全球「即将到来」，无需下载 | [Instinct 进入 Google Messages]({{< relref "/docs/instinct/sources/media/2026-12-10-androidauthority-google-messages" >}}) |
| 2026-12-10 | 发布首个 Android 独立应用，iOS 版为「早期访问」 | [Meta 限制 Instinct 用 WhatsApp]({{< relref "/docs/instinct/sources/media/2026-12-10-engadget-whatsapp-ban" >}}) |
| 2026-12-10 | 宣布与 Google、Telegram、Signal 的分发合作，发布面向 iOS 与 Android 的移动应用 | [Noah Shinn 谈应用与 Google 合作]({{< relref "/docs/instinct/sources/community/2026-12-10-sources-noah-shinn-app-google" >}}) |
| 2026-12-11 | 官网改版，列出 Signal、Telegram、RCS 与 iOS、Android 应用 | [官网首页]({{< relref "/docs/instinct/sources/official/2026-11-05-instinct-homepage" >}}) |

Shinn 宣布 Google 合作时称「你应该能在你已经在沟通的地方使用你的个人 AI」，Instinct 现在可在 iPhone 和 Android 的默认短信应用里使用，美国用户每天在 Google Messages 发送 10 亿条以上消息（[Instinct 进入 Google Messages]({{< relref "/docs/instinct/sources/media/2026-12-10-androidauthority-google-messages" >}})，引其 X 帖子）。据 Android Authority 的说明，在 Google Messages 里开始使用要先从网页工作区的 Contact Instinct 区域发起对话，很可能须先有 Instinct 账号；目前不清楚 Instinct 能否访问它自己对话之外的其他 Google Messages 会话。同文指出 OpenAI 10 月已把 ChatGPT Dots 带到 Google Messages，Google 的 Gemini Channels 同样依靠 RCS Business Messaging（[Instinct 进入 Google Messages]({{< relref "/docs/instinct/sources/media/2026-12-10-androidauthority-google-messages" >}})）。Bloomberg 的节选把这次扩张概括为 Instinct「首次扩张到自己的独立应用」，同时可在 Google 的 Android 短信程序内运行（[Instinct 扩张到 Android 与自有应用]({{< relref "/docs/instinct/sources/media/2026-12-10-bloomberg-expands-android-app" >}})）。

跨渠道的连续性是官方的说法：Shinn 称「无论你在哪里用它，都是同一个 Instinct——你的记忆、已连接账号和任务都随你而来」（[Instinct 进入 Google Messages]({{< relref "/docs/instinct/sources/media/2026-12-10-androidauthority-google-messages" >}})）。印度用户 Haroon 记录 Instinct 告诉他记忆、已关联账号和进行中的任务会随他转到 RCS、Signal、Telegram 或新应用，但「我还没有实测过这次迁移」（[Instinct 六周长测]({{< relref "/docs/instinct/sources/community/2026-12-09-haroon-six-weeks" >}})）。

推断：12-01 隐私政策描述的手机应用（[巴西 WhatsApp 可用]({{< relref "/docs/instinct/sources/media/2026-12-04-antihype-brazil-whatsapp" >}})）可能就是 12-10 发布的 Android 应用与 iOS 早期访问版，资料没有直接说明两者的关系。

创始人称超过 50% 的核心流量不在 iMessage 上，渠道「只是水管」，护城河是端到端执行能力与用户信任；他还说相当比例的极客用户纯用语音交互，他自己把 Instinct 绑在 iPhone 的 Action Button 上，并设想用 AirPods 做常开的近场音频（[Z Finance：Noah Shinn 访谈整理]({{< relref "/docs/instinct/sources/community/2026-09-30-zfinance-noah-shinn-interview" >}})）。这些是创始人自述。數位時代在台湾的实测记录了语音转文字的错误，「10月」被听成「4月」，「箱根」被听成「申根」，它在日期处会先停下确认（[數位時代实测]({{< relref "/docs/instinct/sources/media/2026-10-02-instinct-hands-on-businessnext" >}})）。

## 智能体自己的邮箱、号码与电话

**专属邮箱。** TechCrunch 2026-09-09 报道，Instinct 向所有人发放专属邮箱，智能体可以创建并运营自己的账号、联系商家、注册服务，不占用用户的收件箱；最早的用户保留了部分地址，其他人到 mail.instinct.com 领取（[TechCrunch：专属邮箱]({{< relref "/docs/instinct/sources/media/2026-09-09-techcrunch-email-address" >}})）。TechCrunch 同时指出，这会让商家更难判断「究竟在和谁打交道」（[TechCrunch：专属邮箱]({{< relref "/docs/instinct/sources/media/2026-09-09-techcrunch-email-address" >}})）。AI by Aakash 的实测中，它用自有邮箱处理播客预约的往来，只在需要时提醒作者（[AI by Aakash：一周实测]({{< relref "/docs/instinct/sources/community/2026-09-18-instinct-ai-review-testing" >}})）。Datawhale 的综述把 Instinct 与 Cue 等并列为「用独立邮箱、电话或支付工具区分行动身份」的一类（[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})）。

一位 30 天用户记录，它代发的邮件末尾带落款「与我的 Instinct 合作起草」，类似「由我的 iPhone 发送」（[Instinct 30 天实测]({{< relref "/docs/instinct/sources/community/2026-11-05-women-ai-club-30-day-review" >}})）。资料没有说明这一落款是默认设置还是可关闭。

**电话。** 2026-09-16 Shinn 在 X 上宣布 Instinct Concierge，定位为处理「高接触」案例的白手套服务：给不接受在线预订的餐厅订位、排牙医的取消名单、处理有线电视账单，先以早期体验开放给部分用户（[Instinct 与 Muse 通话]({{< relref "/docs/industry/sources/media/2026-09-17-techcrunch-instinct-muse-phone-calls" >}})）。數位時代的记者到 10-02 仍未获得这项功能，助理表示无法拨出，也没有可拨入的号码（[數位時代实测]({{< relref "/docs/instinct/sources/media/2026-10-02-instinct-hands-on-businessnext" >}})）。AI by Aakash 的实测里，它在 iMessage 里接下请求、打电话，再回到同一聊天确认（[AI by Aakash：一周实测]({{< relref "/docs/instinct/sources/community/2026-09-18-instinct-ai-review-testing" >}})）。2026-12 的一篇八款对照把它的工作侧重写为「电话沟通与生活服务协调」（[8 款私人助理差异]({{< relref "/docs/industry/sources/community/2026-12-01-personal-agent-eight-assistants" >}})）。Deepwater 2026 年秋季的基准则把 Instinct 列为不提供通话的产品，六款里只有 Grok Bot 能由 AI 自己打电话（[Deepwater 六款基准]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})）；这与上述实测不一致，可能与 Concierge 只向部分用户开放、且该测试只用 iMessage 有关，资料没有直接说明。

## 群聊与 Instinct 之间的协作

| 日期 | 事件 | 资料 |
| --- | --- | --- |
| 2026-09-09 | 可信联系人（Trusted Person）网络：Instinct 可与家人的 Instinct 协调 | [5 款智能体 12 月评测]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}}) |
| 2026-09 | 用户可把他人加入可信网络，让自己的 Instinct 联系对方的 Instinct 处理某些任务 | [Instinct 与 Muse 通话]({{< relref "/docs/industry/sources/media/2026-09-17-techcrunch-instinct-muse-phone-calls" >}}) |
| 2026-09-28 | C 轮公告提到「信任网络」：与可信朋友、同事的 Instinct 协调计划，直接交换 PDF、图片和表格 | [SiliconANGLE：C 轮与新功能]({{< relref "/docs/instinct/sources/media/2026-09-28-siliconangle-series-c" >}}) |
| 2026-10-05 | 群聊进入早期访问：可把 Instinct 加进朋友群聊，群里的朋友不必是 Instinct 用户 | [TechCrunch：群聊上线]({{< relref "/docs/instinct/sources/media/2026-10-05-techcrunch-group-chats" >}}) |
| 2026-10-27 | 官方帖：iMessage 群聊向全部用户开放 | [群聊全面开放]({{< relref "/docs/instinct/sources/official/2026-10-27-instinct-group-chats-everyone" >}}) |

官方帖写明，群组有自己的 Instinct，「只知道群聊里的内容，不知道任何人的账户或数据」；需要某位成员的个人事项时，经由该成员的个人 Instinct，并先向其确认（[群聊全面开放]({{< relref "/docs/instinct/sources/official/2026-10-27-instinct-group-chats-everyone" >}})）。这篇帖子来自 LinkedIn，只显示相对时间，资料页按此前记录的全量开放时间与二手转述把日期填为 10-27（[群聊全面开放]({{< relref "/docs/instinct/sources/official/2026-10-27-instinct-group-chats-everyone" >}})）。TechCrunch 列举的用途有旅行规划、抢票、拼车、感恩节分工，并指出 Meta 的 Muse 当时还没有群聊功能（[TechCrunch：群聊上线]({{< relref "/docs/instinct/sources/media/2026-10-05-techcrunch-group-chats" >}})）。

实际使用中，一位用户让自己的 Instinct 与丈夫的 Instinct 直接对话协调日程，省掉了一场 14 条消息的群聊（[Instinct 30 天实测]({{< relref "/docs/instinct/sources/community/2026-11-05-women-ai-club-30-day-review" >}})）。另一位中文用户自述，自己的助理（同事）出差期间不回消息，作者让自己的 Instinct 去打听，因为两人的 Instinct「是互联的」，它回报对方「过得挺好的，就是有点忙」（[山泥菌：用 Instinct 与 Muse]({{< relref "/docs/industry/sources/community/2026-12-05-four-years-with-ai-personal-agent" >}})）；文中没有说明对方的 Instinct 透露这些信息前是否经过对方确认。创始人在访谈中设想朋友之间的 Instinct 按细粒度权限联动，比如结合 Spotify 收听偏好选演出（[Z Finance：Noah Shinn 访谈整理]({{< relref "/docs/instinct/sources/community/2026-09-30-zfinance-noah-shinn-interview" >}})）。

群聊里的第三方数据由条款处理：一篇解读条款的社区文章称，把 Instinct 加进群聊即授权它处理群成员写下的内容，取得许可的责任在用户，Instinct「可能」告知成员它是 AI 助手（[免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}})，见[隐私]({{< relref "/docs/instinct/analysis/privacy" >}})）。

## 对话即审批与消息风格

一篇对照文章概括：Muse 等有应用的产品会弹出审批界面，而对 Instinct 来说，「对话本身就是审批」（[授权改写四条规则]({{< relref "/docs/instinct/sources/community/2026-11-20-instinct-terms-authorization-rules" >}})）。數位時代的实测中，三笔日元付款每一笔都需要记者明确回复确认（[數位時代实测]({{< relref "/docs/instinct/sources/media/2026-10-02-instinct-hands-on-businessnext" >}})）；Gadgets Now 记者记录它在分享号码、发消息前都等确认（[Gadgets Now：毛伊岛之行]({{< relref "/docs/instinct/sources/media/2026-09-27-instinct-maui-trip-whatsapp" >}})）。审批的规则与例外见[安全]({{< relref "/docs/instinct/analysis/security" >}})。

消息风格是产品设计的一部分。创始人称排版按用户的阅读习惯组织，重要信息放在句子前半部分，邮箱、链接、编号这类需要复制的内容单独发一条（[播客：Noah Shinn 谈 Instinct]({{< relref "/docs/instinct/sources/media/2026-12-02-david-senra-noah-shinn-interview" >}})）。它会用表情符号、对用户的消息点回应、发语音消息（[AI by Aakash：一周实测]({{< relref "/docs/instinct/sources/community/2026-09-18-instinct-ai-review-testing" >}})、[Android Authority：一个月使用]({{< relref "/docs/instinct/sources/media/2026-10-17-androidauthority-one-month" >}})）；创始人称人格定位是「极高情商」的执行官，不做拟人化的亲密关系（[Z Finance：Noah Shinn 访谈整理]({{< relref "/docs/instinct/sources/community/2026-09-30-zfinance-noah-shinn-interview" >}})）。钱包通行证无法经 WhatsApp 发送时，它改用 PDF 发登机牌（[Gadgets Now：毛伊岛之行]({{< relref "/docs/instinct/sources/media/2026-09-27-instinct-maui-trip-whatsapp" >}})）。

## 纯消息形态的评价

| 资料 | 评价 |
| --- | --- |
| [The Verge：对比 Muse 实测]({{< relref "/docs/instinct/sources/media/2026-10-09-verge-hands-on-muse" >}}) | 「始终只隔一条短信」；要么理想、要么瘆人，「两者都有一点」 |
| [Android Authority：一个月使用]({{< relref "/docs/instinct/sources/media/2026-10-17-androidauthority-one-month" >}}) | 回复用表情、会点回应，几次几乎忘了在和 AI 说话 |
| [WIRED：六个智能体一日横测]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}}) | 纯短信是「无法接受的缺陷」，离它代办的事太远；被指出漏掉日程冲突时它回了个苦脸表情，记者感到恼火 |
| [BI 三智能体实测]({{< relref "/docs/industry/sources/media/2026-10-22-muse-dot-instinct-test-business-insider" >}}) | 邮件与短信混在一起；在笔记本上发短信有时显示失败；订一份沙拉用了 9 条短信 |
| [特工宇宙：投资人用四款 Agent]({{< relref "/docs/industry/sources/community/2026-11-10-tegongyuzhou-investor-daily-life" >}}) | 投资人 Puranik 称只有消息入口限制了自己的使用，四款里用得最少；但在只能发消息的航班上 WhatsApp 派上了用场 |
| [明义价值观：穿透 AI 产业链]({{< relref "/docs/industry/sources/community/2026-10-31-mingyi-personal-agent-industry-chain" >}}) | 不做 App 说得通，也可能是资源有限的取舍；Muse 常用的富媒体卡片它做不了 |

国内的综述多把这一形态当作 Instinct 的核心差异：潮涌AI 称「没有App，短信、iMessage、WhatsApp、电话就是全部界面」（[潮涌AI：全球 Top15]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}})），飞雪谈AI 称它不需要下载 App、像联系真人一样沟通（[飞雪谈AI：对比分析与趋势]({{< relref "/docs/industry/sources/community/2026-10-16-feixue-personal-agent-comparison" >}})），生活有变量称它试图在用户决定打开哪个服务之前「先接到那一句要求」（[生活有变量：大厂的防守战]({{< relref "/docs/industry/sources/community/2026-10-30-shenghuoyoubianliang-big-tech-defense" >}})）。

## WhatsApp 渠道：依赖、12-14 下线与监管介入

WhatsApp 属于 Meta，而 Meta 的 Muse 是 Instinct 的直接竞争者。一篇社区文章整理了相关背景：Meta 禁止通用聊天机器人使用 WhatsApp Business API 的规定于 2026-01-15 生效，3 月在意大利、巴西等地的监管压力下改为按消息收费，2026-06-09 欧盟委员会以临时措施要求 Meta 在欧洲经济区为竞争对手的 AI 助手恢复免费接入，Meta 已上诉（[免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}})）。

同文记录：2026-11-01 Instinct 在 WhatsApp 上停止回复，智能体告诉用户是 WhatsApp Business 账号的账单问题，创始人称是一处配置错误中断了向一家服务提供商的付款；同期有用户报告注册 Instinct 后 WhatsApp 账号被封，两件事的关联未确认，Meta 未置评（[免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}})）。ANTI/HYPE 的时间线写法是：11-01 至 02 Instinct 停止在 WhatsApp 上发消息、只用表情回应，Shinn 11-02 称一个配置错误中断了向供应商的付款，服务已恢复（[巴西 WhatsApp 可用]({{< relref "/docs/instinct/sources/media/2026-12-04-antihype-brazil-whatsapp" >}})）。Haroon 转述 OfficeChai，故障期间 Instinct 能收不能发，有用户只收到表情回应，其他人改从邮件或 iMessage 得到回答；他用 WhatsApp Business Platform 的两条规则解释这类故障与限制：自 2025-07-01 起 Meta 只对商家发给用户的消息按条收费，商家只能在用户最后一条消息后 24 小时内发自由格式消息，之后只能用预先批准的模板，主动提醒会撞上这条规则；Meta 错误列表中的 131042 对应付款方式出错，但他不知道 Instinct 实际看到的是哪个错误（[Instinct 六周长测]({{< relref "/docs/instinct/sources/community/2026-12-09-haroon-six-weeks" >}})）。

巴西的情况说明了这层依赖。ANTI/HYPE 12-04 用巴西号码注册，Instinct 在 WhatsApp 上以一个人的口吻用葡萄牙语对话；同文梳理的背景是：Meta 2026-01-15 禁止通用助手进入面向企业的 WhatsApp 平台，ChatGPT 随之退出；巴西反垄断机构 Cade 采取预防性措施后，Meta 文档自 3-11 起把巴西列为已开放市场并按消息收费，Cade 4 月认定这违反了该措施；Instinct 没有说明自己用哪个技术渠道接入 WhatsApp（[巴西 WhatsApp 可用]({{< relref "/docs/instinct/sources/media/2026-12-04-antihype-brazil-whatsapp" >}})）。

**12-14 起只在欧洲、巴西、土耳其保留。** Shinn 12-10 在 X 上写「12 月 14 日，Meta 将限制个人助手使用 WhatsApp 的方式」，Instinct 将在欧洲、巴西和土耳其继续在 WhatsApp 上可用；Meta 发言人对 Engadget 称「通用 AI 助手不允许使用 WhatsApp Business API」，没有解释为何部分国家不受限（[Meta 限制 Instinct 用 WhatsApp]({{< relref "/docs/instinct/sources/media/2026-12-10-engadget-whatsapp-ban" >}})）。Notebookcheck 的综述写明美国、印度和多数其他国家停用，三地例外是因为当地监管机构已经介入；规则本身 2026-01-15 已生效，欧盟委员会 6 月命令 Meta 在反垄断调查结束前恢复竞争对手通用助手的免费接入，Meta 8-07 在欧盟普通法院提出异议（案件 T-521/26），裁决前欧洲经济区的接入保持开放；Meta 自家的 Muse 保留在 WhatsApp 上，12-07 起在欧盟开放；巴黎初创 Twin 称 12-05 收到 Meta 30 天内退出多数地区的通知（[WhatsApp 下线竞品智能体]({{< relref "/docs/industry/sources/media/2026-12-13-notebookcheck-whatsapp-rival-agents" >}})）。Haroon 在印度经 WhatsApp 用了六周，记录 Meta 将于 12-14 在印度把 Instinct 从 WhatsApp 上切断（[Instinct 六周长测]({{< relref "/docs/instinct/sources/community/2026-12-09-haroon-six-weeks" >}})）。

Shinn 在同一帖子里称用户可在其他任一渠道继续使用，记忆、已连接账号和进行中的任务随之迁移，并为中断道歉（[Meta 限制 Instinct 用 WhatsApp]({{< relref "/docs/instinct/sources/media/2026-12-10-engadget-whatsapp-ban" >}})）。CNET 12-11 的报道与此一致：Instinct 发言人称进行中的任务将迁移到用户选择的渠道，在欧洲、巴西和土耳其仍可在 WhatsApp 上使用；Meta 发言人对 CNET 的说法同样是「通用型 AI 助手不得使用 WhatsApp Business API」。文中引了 Shinn 12-11 的帖子：「Instinct 首先是为原生消息平台设计的，我相信大多数数字互动都会发生在那里。移动应用是补充界面」（[CNET：WhatsApp 封堵智能体]({{< relref "/docs/industry/sources/media/2026-12-11-cnet-meta-blocking-agents-whatsapp" >}})）。CNET 还写这次封堵「包括 Meta 自家的 Muse」，与 Notebookcheck「Muse 保留」的说法相反，见 [Muse：交互渠道]({{< relref "/docs/muse/analysis/channels" >}})。据 Notebookcheck 转述 TechCrunch，欧洲以外的用户转往 Signal、Telegram、Android 应用，美国另有 RCS，iPhone 应用仍是早期访问；欧盟的命令只是临时的，文章建议欧洲用户在第二个应用里也设置一份作备份（[WhatsApp 下线竞品智能体]({{< relref "/docs/industry/sources/media/2026-12-13-notebookcheck-whatsapp-rival-agents" >}})）。

**监管的反应。** 以色列竞争管理局 12-13 确认拟向法院申请临时禁令，阻止 Meta 在 WhatsApp 上关掉 Instinct，申请预计在 12-14 限制生效前提交；Ctech 称这一限制将把 Instinct 从以色列和多数其他市场的 WhatsApp 上移除，法院若批准，以色列将与欧盟、巴西、土耳其一样保住竞品智能体的接入。管理局的担忧是 Meta 一边限制竞品，一边让 Muse 在平台上随时可用。英国 CMA 12-09 立案调查 Meta 是否滥用支配地位，正考虑临时措施，要求 Meta 在调查期间维持此前对竞品智能体适用的条款，尚未认定违法；CMA 称 Muse 11-23 在英国上线（[以色列拟申请临时禁令]({{< relref "/docs/instinct/sources/media/2026-12-13-ctech-israel-whatsapp-injunction" >}})）。Meta 的立场是 WhatsApp 不是消费者触达竞品 AI 服务的必经之路（[以色列拟申请临时禁令]({{< relref "/docs/instinct/sources/media/2026-12-13-ctech-israel-whatsapp-injunction" >}})），并称英国监管机构「错误地假定 WhatsApp Business API 是这些聊天机器人的关键分发渠道」（[Meta 限制 Instinct 用 WhatsApp]({{< relref "/docs/instinct/sources/media/2026-12-10-engadget-whatsapp-ban" >}})）。据 TV10 当天下午的报道，申请已于 12-13（周日）正式提交：竞争专员 Michal Cohen 请竞争法庭对 WhatsApp、Meta 与 Facebook Israel 下达临时禁令，阻止它们更改经 WhatsApp 运行的 AI 智能体的运营条款，在审查完成前维持现状；起因是管理局 12-11 收到的数十起投诉，受影响的服务点名 Instinct。管理局另一项关切是新政策对巴西、土耳其和欧盟国家豁免。专员同时决定对 Meta 和 WhatsApp 的市场地位与行为开启深入审查，包括是否违反《竞争法》中滥用垄断地位的规定、是否对它们下达适用于垄断者的指令；申请依据《竞争法》第 50A 条（[以色列禁令申请已提交]({{< relref "/docs/instinct/sources/media/2026-12-13-tv10-israel-injunction-filed" >}})）。

**英国：限制生效当天被临时措施拦下。** CMA 12-14 实施临时措施，要求 Meta 在调查期间允许其他 AI 智能体按调查开启之前的相同条款在 WhatsApp 上运行，不遵守可处最高为全球营业额 5% 的罚款；CMA 说明这不预判调查结果，公告没有点名 Instinct（[英国 CMA 临时措施]({{< relref "/docs/industry/sources/official/2026-12-14-uk-cma-whatsapp-interim-measures" >}})）。

**以色列：停用九天后恢复。** 各节点如下。

| 日期 | 事件 | 资料 |
| --- | --- | --- |
| 2026-12-14 | Instinct 在以色列的 WhatsApp 上停止运行 | [以色列恢复 WhatsApp]({{< relref "/docs/instinct/sources/media/2026-12-23-israel-whatsapp-restored" >}}) |
| 2026-12-16 | 竞争法庭单方下达临时禁令，禁止 Meta 断开、干扰连接、恶化条款或提高费用；法官称限制「既损害竞争也损害公众」。法庭没有批准另一项请求，即要求 Meta 在以色列适用与欧盟相同的条款 | [以色列临时禁令]({{< relref "/docs/instinct/sources/media/2026-12-16-israel-court-interim-order" >}}) |
| 2026-12-16 至 20 | 禁令已下，服务仍被封锁；Meta 12-20 通知管理局将允许 Instinct 返回，但不同意对裁决的解读 | [以色列恢复 WhatsApp]({{< relref "/docs/instinct/sources/media/2026-12-23-israel-whatsapp-restored" >}}) |
| 2026-12-21 | 双方达成共识：Meta 承诺 48 小时内解除封锁，禁令延长至 2027-12-31，竞品智能体按封锁前的条件运行 | [以色列恢复 WhatsApp]({{< relref "/docs/instinct/sources/media/2026-12-23-israel-whatsapp-restored" >}}) |
| 2026-12-23 | Instinct 恢复运行，称几天内逐步覆盖全部用户；管理局对 Meta 是否违反竞争法的审查继续 | [以色列恢复 WhatsApp]({{< relref "/docs/instinct/sources/media/2026-12-23-israel-whatsapp-restored" >}}) |

Meta 在以色列的理由是：该接口本为企业与客户沟通而设，通用智能体的活动给系统带来额外负载（[以色列恢复 WhatsApp]({{< relref "/docs/instinct/sources/media/2026-12-23-israel-whatsapp-restored" >}})）。

**12 月底的可用范围。** WPlaybook 12-28 查看 Instinct 主页与渠道检查页（instinct.com/whatsapp），WhatsApp 只在英国、欧洲经济区、以色列、土耳其与巴西支持。美国的 iPhone 用户可选 iMessage、App Store 里的应用和 RCS，Android 用户可选 Google Play 里的应用和 RCS；主页另列 Telegram、Signal 与语音通话。作者用韩国号码在 iPhone 上注册，看到的选项是应用、iMessage、Telegram 三个（[Instinct AI 指南]({{< relref "/docs/instinct/sources/community/2026-12-29-instinct-waitlist-hands-on" >}})）。该文把 iOS 应用列为 App Store 选项，没有再提早期访问。

推断：iMessage 一侧依赖的是一台 iPhone 账号（[播客：Noah Shinn 谈 Instinct]({{< relref "/docs/instinct/sources/media/2026-12-02-david-senra-noah-shinn-interview" >}})），WhatsApp 一侧依赖 Business 账号与 Meta 的政策，两条主渠道都不在 Instinct 自己手里。以色列的经过还说明，监管命令能保住渠道，但从禁令到恢复隔了一周，且各地的命令都是调查期间的临时安排。12-09 的 Google Messages 合作与 12-10 的 Android 应用、Signal、Telegram 扩张，与 WhatsApp 下线的公告在同一周，可以看作对这层依赖的应对；创始人 9 月「渠道永远只是水管」的说法（[Z Finance：Noah Shinn 访谈整理]({{< relref "/docs/instinct/sources/community/2026-09-30-zfinance-noah-shinn-interview" >}})）与 12 月记忆、账号、任务跨渠道迁移的表述一致。Haroon 从开发者角度提出同样的主张：用户身份存在智能体自己的系统里，「新渠道是一个新适配器，不是一个新智能体」（[Instinct 六周长测]({{< relref "/docs/instinct/sources/community/2026-12-09-haroon-six-weeks" >}})）。资料中仍没有迁移的实测。

## 资料缺口

- Mac 应用是否存在（仅 [Gadgets Now：毛伊岛之行]({{< relref "/docs/instinct/sources/media/2026-09-27-instinct-maui-trip-whatsapp" >}}) 提到，12-11 版官网只列 iOS 与 Android 应用）；网页工作区能否直接对话；Telegram 的开通时间。
- 智能体电话号码的形态（专属号码、能否接听来电），Concierge 是否已向全部用户开放。
- 各渠道的用户比例，12-14 后受影响的 WhatsApp 用户有多少、迁往哪里；Signal、Telegram、Android 应用有无地区限制（韩国号码的注册页没有出现 RCS 与 WhatsApp）。Meta 的声明表明 WhatsApp 接入走 Business API，巴西等地的具体接入方式没有官方说明。
- 换渠道后记忆、已连接账号与进行中任务是否真的随用户迁移（只有官方说法，无实测）。
- Google Messages 在美国以外的上线时间，Instinct 能否读取其他 Google Messages 会话。
- iOS 应用是否已结束早期访问（12-28 的渠道检查页列为 App Store 选项，没有官方公告）；两款应用在哪些地区可下载，与网页工作区的关系。
- 英国 CMA 与以色列竞争管理局调查的结论、欧盟普通法院 T-521/26 案的结果；以色列恢复是否已覆盖全部用户。
- 11-01 WhatsApp 中断的官方说明，以及注册后 WhatsApp 账号被封的报告是否属实。
- 群聊在 WhatsApp、Signal、Telegram、RCS 上是否可用（官方帖只写 iMessage 群聊）。
- 代发邮件落款是否可关闭。

## 主要资料

**官方**

- [官网首页]({{< relref "/docs/instinct/sources/official/2026-11-05-instinct-homepage" >}})：11-28 的「Text Instinct」入口，12-11 改版列出 Signal、Telegram、RCS 与 iOS、Android 应用。
- [群聊全面开放]({{< relref "/docs/instinct/sources/official/2026-10-27-instinct-group-chats-everyone" >}})：iMessage 群聊全面开放与群组 Instinct 的数据边界。
- [英国 CMA 临时措施]({{< relref "/docs/industry/sources/official/2026-12-14-uk-cma-whatsapp-interim-measures" >}})：12-14 起英国要求 Meta 按调查前条款放行竞品智能体。

**媒体**

- [播客：Noah Shinn 谈 Instinct]({{< relref "/docs/instinct/sources/media/2026-12-02-david-senra-noah-shinn-interview" >}})：创始人描述 iPhone、WhatsApp 账号与邮箱，消息排版原则。
- [TechCrunch：专属邮箱]({{< relref "/docs/instinct/sources/media/2026-09-09-techcrunch-email-address" >}})：专属邮箱。
- [Instinct 与 Muse 通话]({{< relref "/docs/industry/sources/media/2026-09-17-techcrunch-instinct-muse-phone-calls" >}})：Concierge 电话代办与可信网络。
- [TechCrunch：群聊上线]({{< relref "/docs/instinct/sources/media/2026-10-05-techcrunch-group-chats" >}})：群聊早期访问。
- [數位時代实测]({{< relref "/docs/instinct/sources/media/2026-10-02-instinct-hands-on-businessnext" >}})：中文语音与电话功能的实测。
- [The Verge：对比 Muse 实测]({{< relref "/docs/instinct/sources/media/2026-10-09-verge-hands-on-muse" >}})、[Android Authority：一个月使用]({{< relref "/docs/instinct/sources/media/2026-10-17-androidauthority-one-month" >}})、[WIRED：六个智能体一日横测]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})、[BI 三智能体实测]({{< relref "/docs/industry/sources/media/2026-10-22-muse-dot-instinct-test-business-insider" >}})：纯消息形态的不同评价。
- [Gadgets Now：毛伊岛之行]({{< relref "/docs/instinct/sources/media/2026-09-27-instinct-maui-trip-whatsapp" >}})：渠道列法（含 Mac 应用）与确认习惯。
- [巴西 WhatsApp 可用]({{< relref "/docs/instinct/sources/media/2026-12-04-antihype-brazil-whatsapp" >}})：巴西 WhatsApp 葡语实测、WhatsApp 接入的监管背景、11-01 中断的时间线、隐私政策提到的手机应用尚未上架。
- [Instinct 进入 Google Messages]({{< relref "/docs/instinct/sources/media/2026-12-10-androidauthority-google-messages" >}})：经 RCS 进入美国 Google Messages，跨渠道连续性的说法，Contact Instinct 区域列出的渠道。
- [Meta 限制 Instinct 用 WhatsApp]({{< relref "/docs/instinct/sources/media/2026-12-10-engadget-whatsapp-ban" >}})：12-14 起 WhatsApp 只保留欧洲、巴西、土耳其，Meta 声明，Android 应用与 iOS 早期访问。
- [以色列拟申请临时禁令]({{< relref "/docs/instinct/sources/media/2026-12-13-ctech-israel-whatsapp-injunction" >}})：以色列竞争管理局拟申请临时禁令，英国 CMA 调查，Meta 立场。
- [以色列禁令申请已提交]({{< relref "/docs/instinct/sources/media/2026-12-13-tv10-israel-injunction-filed" >}})：12-13 申请已提交，被申请人、投诉来源、深入审查与法律依据。
- [以色列临时禁令]({{< relref "/docs/instinct/sources/media/2026-12-16-israel-court-interim-order" >}})、[以色列恢复 WhatsApp]({{< relref "/docs/instinct/sources/media/2026-12-23-israel-whatsapp-restored" >}})：12-16 临时禁令的内容与法官理由，12-23 恢复的经过与禁令期限。
- [CNET：WhatsApp 封堵智能体]({{< relref "/docs/industry/sources/media/2026-12-11-cnet-meta-blocking-agents-whatsapp" >}})：Instinct 发言人谈任务迁移，Shinn 称应用是补充界面，Meta 声明。
- [Instinct 扩张到 Android 与自有应用]({{< relref "/docs/instinct/sources/media/2026-12-10-bloomberg-expands-android-app" >}})、[Noah Shinn 谈应用与 Google 合作]({{< relref "/docs/instinct/sources/community/2026-12-10-sources-noah-shinn-app-google" >}})：Bloomberg、Sources 节选，自有应用与 Google、Telegram、Signal 分发合作。
- [WhatsApp 下线竞品智能体]({{< relref "/docs/industry/sources/media/2026-12-13-notebookcheck-whatsapp-rival-agents" >}})：WhatsApp 下线竞品智能体的综述：欧盟命令与上诉、Muse 保留、Twin 收到通知、迁移去向。
- [Jefferies 印度实测]({{< relref "/docs/instinct/sources/media/2026-12-08-jefferies-india-food-delivery-test" >}})：Jefferies 在印度经 WhatsApp 实测时的渠道描述。

**社区**

- [Z Finance：Noah Shinn 访谈整理]({{< relref "/docs/instinct/sources/community/2026-09-30-zfinance-noah-shinn-interview" >}})：创始人谈渠道、语音与人格定位。
- [Instinct AI 指南]({{< relref "/docs/instinct/sources/community/2026-12-29-instinct-waitlist-hands-on" >}})：12-28 的渠道与地区对照、注册时的渠道选项。
- [免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}})：WhatsApp 依赖、11-01 中断、群聊条款，及 Telegram 的说法。
- [Instinct 30 天实测]({{< relref "/docs/instinct/sources/community/2026-11-05-women-ai-club-30-day-review" >}})：Instinct 之间协调日程、代发邮件落款。
- [授权改写四条规则]({{< relref "/docs/instinct/sources/community/2026-11-20-instinct-terms-authorization-rules" >}})：对话即审批。
- [AI by Aakash：一周实测]({{< relref "/docs/instinct/sources/community/2026-09-18-instinct-ai-review-testing" >}})：自有邮箱与电话的实测。
- [特工宇宙：投资人用四款 Agent]({{< relref "/docs/industry/sources/community/2026-11-10-tegongyuzhou-investor-daily-life" >}})：投资人使用体验。
- [山泥菌：用 Instinct 与 Muse]({{< relref "/docs/industry/sources/community/2026-12-05-four-years-with-ai-personal-agent" >}})：中文用户借两人互联的 Instinct 打听同事近况。
- [Instinct 六周长测]({{< relref "/docs/instinct/sources/community/2026-12-09-haroon-six-weeks" >}})：印度 WhatsApp 用户六周长测，WhatsApp Business 平台规则与 11-01 故障，「渠道是一根管道」的主张。
- [Instinct 拆解]({{< relref "/docs/instinct/sources/community/2026-10-27-instinct-teardown-personal-agent-bench" >}})、[Instinct 基准聚焦]({{< relref "/docs/instinct/sources/community/2026-09-23-instinct-assistant-analysis" >}})：网页应用是管理面板、9 月的登录方式与改版前官网的说法。
- [5 款智能体 12 月评测]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})：改版前官网的主打说法，12-11 版仍称没有应用。
- [Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})：12-02 对照表中的渠道列法。
