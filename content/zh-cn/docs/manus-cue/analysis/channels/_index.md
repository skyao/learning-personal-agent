---
title: "Manus Cue：交互渠道"
linkTitle: "交互渠道"
weight: 50
analyzedAt: 2026-12-14
sourcesUntil: 2026-12-13
description: >
  Cue 给每个智能体一套对外可寻址的身份：@bot.cue.im 邮箱和电话，以智能体自己的名义对外沟通。电话分两种，共用外呼线路不另收费，专用号码按月收费。用户在像即时通信软件的 Cue 应用里与智能体单聊、语音通话或拉群，也可以经消息平台联系，或扫商家二维码生成专用智能体。截至 2026-12-13 的帮助页，消息渠道是 Apple Messages、WhatsApp、Telegram、LINE，Slack 已不再提供。群聊在五份实测中都要用户介入。
---

## 概要

- Cue 是独立应用，界面像即时通信软件：联系人是一个个智能体，可以单聊、拉群分工，也可以在应用里和智能体语音通话。消息平台方面，10 月的帮助文档列出 iMessage、Telegram、LINE、Slack；12-01 修改的 Cue 帮助页改为 Apple Messages、WhatsApp、Telegram、LINE 四个，写明 Slack 已不在消息渠道中提供。
- 每个智能体有自己的邮箱（`名字@bot.cue.im`），但新建时不一定默认开通。身份并不隐藏，邮件带「Sent on behalf of」页脚。
- 专用号码新购 9.99 美元/月，可选国家以购买流程为准，有号码也不保证每个短信验证服务都接受（官方帮助页）。
- 电话分两种（innovaTopia 11-27）：各智能体共用的外呼线路不另收费，每周额度内最多 125 分钟；要接听、回拨、收发短信，得按月租专用号码。美国号码只能通话、不能收短信，多份资料一致。
- 线下入口是扫商家二维码，生成该服务专用的智能体（官方视频的口号是「Every QR code, an agent」）；11-25 又增加了 Explore，按所在位置展示可以代办的本地事项。两者都没有实测。
- 群聊是官方主推的用法，五份实测结论一致：能交出东西，但前几轮要用户分工、补信息，会重复发言，群聊和私聊的信息不同步。

## 像即时通信软件的独立应用

Cue 是独立应用，与 Manus 分开，Manus 侧边栏的「Agents (Cue!)」标签提供下载二维码（[帮助：Manus 2.0 新功能]({{< relref "/docs/manus-cue/sources/official/2026-10-01-help-what-is-new-in-manus-2-0" >}})）。硅星人描述注册引导：先给智能体起名，分配专属邮箱和云电脑，可选按月租专属号码；整个界面像即时通信软件，有联系人、聊天、头像和群组（[硅星人]({{< relref "/docs/manus-cue/sources/media/2026-09-29-guixingren-manus-2-cue" >}})）。

xiangxiang103 记录了新建智能体的流程：第一句问它主要负责什么，给出三个方向（整理消息、记录和截止日期；调研并比较选项；拆目标并跟踪卡点），另有邮件助手、财务助手、研究助理三个模板（[xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}})）。硅星人看到每个助手有自己的资料页，指令、记忆、文件、自动化以及邮箱、电话、支付、电脑入口都按助手组织（[硅星人]({{< relref "/docs/manus-cue/sources/media/2026-09-29-guixingren-manus-2-cue" >}})）。

硅星人把这种结构与 Muse 对比：Muse 强调一个长期了解用户的主助手，Cue「把多个固定职责的助手放到了前台」（[硅星人]({{< relref "/docs/manus-cue/sources/media/2026-09-29-guixingren-manus-2-cue" >}})）。

## 也可以经消息平台联系：12 月起不含 Slack

帮助文档写明，同一个智能体可以连接多个消息平台，可以切换，也可以同时开启；目前支持 iMessage、Telegram、LINE、Slack 四种。路径是 Agent Info > Integration > Messenger > Connect，每个平台一个开关。首次 OAuth 登录失败多与应用内浏览器有关，受限的公司网络下可能要改用移动数据（[帮助：多个消息平台]({{< relref "/docs/manus-cue/sources/official/2026-10-08-help-multiple-messaging-platforms" >}})）。

此后 Rank Agents 和 Cue 与 Muse 对照都引了官网常见问题：请求可以从应用、网页、Apple Messages 或 WhatsApp 发起，每个智能体另可连 Slack、Telegram、LINE、iMessage，可以同时保持多个连接（[RankAgents 评测]({{< relref "/docs/manus-cue/sources/community/2026-11-20-rankagents-cue-review" >}})、[Cue 与 Muse 对照]({{< relref "/docs/industry/sources/community/2026-11-27-cue-vs-muse-design-comparison" >}})）。WhatsApp 和 Apple Messages 是托管入口还是第五、第六个渠道，两篇都没有说清。

Cue 自己的帮助中心上线后，消息连接页（12-01 修改，待翻译，据英文原文转述）给出了新的清单：Apple Messages、WhatsApp、Telegram、LINE 四个消息渠道，Slack 已不在 Messaging 中提供（[帮助：消息连接]({{< relref "/docs/manus-cue/sources/official/2026-12-01-help-messaging-connections" >}})）。设置入口在桌面版 Settings > Messaging，可以同时启用多个渠道；关掉一个渠道是暂停这条连接，与只关设备通知不同。有的连接带智能体与回复模式的设置，要核对它关联的是哪个智能体；连了多个平台，不代表一个消息身份同时连到所有智能体。智能体可以往多个已连接的平台发通知，在 Apple Messages 里发起的事也可能在 Telegram 收到提醒（同上）。帮助页还写明，审批要打开 Cue 里的实际请求去读，只看通知不足以批准一个动作（同上，见[安全]({{< relref "/docs/manus-cue/analysis/security" >}})）。

推断：Slack 从消息渠道中撤下，用户与智能体对话的入口收窄到个人即时通信工具，与 Cue 专注个人生活场景的定位（见[商业与规模]({{< relref "/docs/manus-cue/analysis/business" >}})）一致；Slack 仍可作为连接器提供上下文（张涛称把自己的 Slack 交给了 Cue，[Founder Park：张涛谈 Cue]({{< relref "/docs/manus-cue/sources/media/2026-12-07-founderpark-zhangtao-cue" >}})）。这些渠道仍然没有人实测。

## 智能体自己的邮箱：身份并不隐藏

xiangxiang103 填完邀请码后，智能体自动获得 `名字@bot.cue.im` 邮箱（[xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}})）。念洲则发现，新增的智能体邮箱不是默认开的，要在右侧设置里手动开通（[念洲实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-nianzhou-cue-first-test" >}})）。Simon聊AI 发现客户端里的邮箱只显示信头和摘要，点开正文是空白，要让智能体取出来，或者去自己的邮箱看（[Simon聊AI 教程]({{< relref "/docs/manus-cue/sources/community/2026-09-29-hanzhang-cue-tutorial" >}})）。作者认为独立邮箱的价值是「你不用把自己的邮箱地址交出去」（同上）。

实测发出的邮件自动带页脚：Manus 的 logo、「Powered by Manus. Sent on behalf of 你的名字」、一排社交图标和退订链接，进了收件方 Gmail 的推广栏。作者提醒，对方一看就知道是 AI 代发，邮箱地址虽然没暴露，身份并没有藏住（[xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}})）。

## 电话号码：收费、仅语音、绑定地区

发布文称智能体可以替用户接听电话，并在 Cue 里留下摘要（[Manus 2.0 发布文]({{< relref "/docs/manus-cue/sources/official/2026-09-28-introducing-manus-2-0" >}})）。电话默认不开，要在设置里添加；xiangxiang103 选美国（+1）号码时弹窗写明「仅支持语音通话；无法发送短信」，作者据此提醒不要指望用它收验证码；国内电话能否转入没有测到（[xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}})）。作者转述官网示例：用户在飞机上或倒时差时，来电由智能体接听、问清来意，急事推送到用户的 Slack（同上）。

电话号码单独收费，订阅与 Manus 会员分开购买，用量计入 Cue 的每周额度（[帮助：会员定价]({{< relref "/docs/manus-cue/sources/official/2026-10-23-help-membership-pricing" >}})）。Cue 帮助中心的电话号码页（12-01 修改，待翻译，据英文原文转述）写明了流程：在智能体 Profile 里 Phone 一栏点 Add，买好后在号码列表看订单状态，就绪后关联到要用的智能体；新购价格 9.99 美元/月；可选国家以购买流程中显示的为准，某国受支持不保证当时有库存；号码就绪但电话或短信失败时，先看这个号码显示支持哪些能力，有号码也不保证每个短信验证或消息服务都接受它（[帮助：智能体电话号码]({{< relref "/docs/manus-cue/sources/official/2026-12-01-help-agent-phone-number" >}})）。价格说法不一，见[开放与价格](../access-pricing/)。App Store 内购列出美国、英国、以色列、新加坡、加拿大号码（[App Store 介绍]({{< relref "/docs/manus-cue/sources/official/2026-11-05-app-store-listing" >}})），说明到 11 月初号码已不止美国一地。

Datawhale 转述用户反馈：电话像「后挂上去的」，部分热门国家收不到短信，号码国家跟智能体当前的代理 IP 绑定，换区要先换 VPN（[Datawhale]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})）；鸿煊重述了这一点（[鸿煊]({{< relref "/docs/industry/sources/community/2026-11-06-hongxuan-what-is-new" >}})）。

硅星人在发布次日对比：Cue 可配置专属号码和邮箱、代接电话；Muse 同样在发展电话能力，但当时仍是代理使用用户的号码（[硅星人]({{< relref "/docs/manus-cue/sources/media/2026-09-29-guixingren-manus-2-cue" >}})）。硅星人推断，先面向美国市场、主打电话代接，是因为美国有大量需要打电话交涉的场景（同上）。

## 电话分两种：共用外呼线路与专用号码

innovaTopia 11-27 的截图把电话分成两种：标准的「Cue 的电话」是各智能体共用的外呼线路，不另收费，每周额度内最多 125 分钟；要接听来电、回拨，或者在支持的地区收发短信，得按月租「专用电话」号码（[innovaTopia 试用]({{< relref "/docs/manus-cue/sources/media/2026-11-28-innovatopia-cue-hands-on" >}})）。作者据此指出，发布时说的「每个智能体一个电话号码」，在标准情况下其实是共用的外呼线路（同上）。极果转述的官方说法是电话可以拨打、接听和转接，通话后留下摘要（[极果实测]({{< relref "/docs/manus-cue/sources/media/2026-09-30-jiguo-cue-hands-on" >}})）。

美国号码不能收短信，有多份资料一致：小墨同学实测能打电话、收不到短信，订阅页也写明不支持（[小墨同学上手指南]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiaomovps-cue-getting-started-guide" >}})）；Rank Agents 引 MyClaw 10-10 的评测，说法相同（[RankAgents 评测]({{< relref "/docs/manus-cue/sources/community/2026-11-20-rankagents-cue-review" >}})）。日本号码（050）也有出售（[Simon聊AI 教程]({{< relref "/docs/manus-cue/sources/community/2026-09-29-hanzhang-cue-tutorial" >}})、[Cue 与 Muse 对照]({{< relref "/docs/industry/sources/community/2026-11-27-cue-vs-muse-design-comparison" >}})），价格见[开放与价格]({{< relref "/docs/manus-cue/analysis/access-pricing" >}})。

用户自己与智能体通话是另一回事：应用右上角的电话图标可以在 Cue 里直接和智能体语音通话，通话记录留在对话历史里（[innovaTopia 试用]({{< relref "/docs/manus-cue/sources/media/2026-11-28-innovatopia-cue-hands-on" >}})）。

电话代接、外呼的实测仍然很少。Rank Agents 转述一位 App Store 评论者的话：智能体让一家诊所为新病人腾出了位置，还处理了一通客服电话（[RankAgents 评测]({{< relref "/docs/manus-cue/sources/community/2026-11-20-rankagents-cue-review" >}})）；这是个人报告，不是实测。

## 扫商家二维码生成专用智能体

应用商店介绍称，扫描商家的服务二维码（如点单二维码）会为该服务创建一个专用的 Cue，它浏览菜单、按用户口味挑选并下单，付款由用户确认（[Google Play 介绍]({{< relref "/docs/manus-cue/sources/official/2026-11-04-google-play-listing" >}})）。发布文的例子是在餐厅代为点餐或排队占位（[Manus 2.0 发布文]({{< relref "/docs/manus-cue/sources/official/2026-09-28-introducing-manus-2-0" >}})）。硅星人称「扫码连接 Agent」在发布视频中有展示，并设想以后每个智能体都可以有二维码，顾客扫码后让自己的 Cue 与店铺的智能体沟通（[硅星人]({{< relref "/docs/manus-cue/sources/media/2026-09-29-guixingren-manus-2-cue" >}})）。资料库中没有这一功能的实测。念洲转述的官方视频里，扫点心店二维码几秒就出现一个专属智能体，下单时弹出授权卡，写着商家、预估金额 14.80 美元和信用卡尾号，口号是「Every QR code, an agent」（[念洲实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-nianzhou-cue-first-test" >}})）。

2026-11-25，Cue 推出 Explore：无论用户在哪里，Cue 都会展示它能在当地代办的事项，替用户比较选项和费用，确认后才执行（[Cue 推出 Explore]({{< relref "/docs/manus-cue/sources/official/2026-11-25-cue-agents-explore-launch" >}})）。官方帖没有说明覆盖哪些地区。innovaTopia 11-27 看到的日本版有「探索日本」页，卡片包括 PayPay 分摊餐费、乐天积分充 Suica、Uber Eats、关西旅行通票比较，点卡片只是把请求模板填进聊天栏（[innovaTopia 试用]({{< relref "/docs/manus-cue/sources/media/2026-11-28-innovatopia-cue-hands-on" >}})）；它与 Explore 是不是同一个功能，资料没有明说。

## 多智能体群聊：官方主推，实测要用户当项目经理

发布文的示例是纽约发布活动：一个智能体调研场地，一个整理候选清单，一个起草演示文稿，「你定方向，并做最终决定」（[Manus 2.0 发布文]({{< relref "/docs/manus-cue/sources/official/2026-09-28-introducing-manus-2-0" >}})、[帮助：Manus 2.0 新功能]({{< relref "/docs/manus-cue/sources/official/2026-10-01-help-what-is-new-in-manus-2-0" >}})）。肖弘在社交媒体上设想「很多人和 bot 的群」，称有独立手机号、邮箱、支付、电脑且足够智能的东西「也许可以称之为‘人’」（据[财经涂鸦]({{< relref "/docs/manus-cue/sources/media/2026-09-29-caijingtuya-xiaohong-on-cue" >}})转述）。

两份实测：

| 测试者 | 任务 | 结果 |
| --- | --- | --- |
| xiangxiang103（2026-09-29） | 三个智能体规划东京亲子游 | 三个都回复但没人开始干活；研究员同一问题问了两遍；群聊与私聊记忆不互通；最后由「秘书」主动分工。作者结论：「前面几轮你得先当项目经理」 |
| 硅星人（2026-09-29） | 「行程规划」「预算核查」两个助手规划家庭出游 | 多轮对话，可在群里看它们交流；因未接支付权限，没有让它下单 |
| 念洲（2026-09-29） | 调研员、核查员、编辑三个智能体做选题 | 不到 10 分钟交定稿，作者只回了一句话；等待期间群里没有进度提示；编辑推荐完后调研员又把整套内容重发了一遍 |
| 极果（2026-09-30） | 研究员、分析师、PPT 设计师做行业分析 PPT | 极简风格、每页有出处，但有文字叠在一起，要人工逐页排版；作者认为不如直接用 Manus Studio |
| 奇点研究社（2026-10-19，一周） | 多智能体协同处理日常事务 | 谁在回应谁、由谁收尾并不总是清楚；私聊和群聊的信息没有完全对齐；需要配置海外应用接口 |

资料来源：[xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}})、[硅星人]({{< relref "/docs/manus-cue/sources/media/2026-09-29-guixingren-manus-2-cue" >}})、[念洲实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-nianzhou-cue-first-test" >}})、[极果实测]({{< relref "/docs/manus-cue/sources/media/2026-09-30-jiguo-cue-hands-on" >}})、[奇点研究社一周实测]({{< relref "/docs/manus-cue/sources/community/2026-10-19-qidianyanjiushe-cue-one-week" >}})。

## 资料缺口

- iMessage、Telegram、LINE、Slack、WhatsApp 渠道的实测；这些渠道上能否用群聊、电话摘要怎么送达。
- 电话的官方说明：共用外呼线路的规则、通话时长限制、怎么向通话对象披露 AI 身份（SFEIR 也提出来信人是否知道在与智能体交谈，[智能体身份两种模型]({{< relref "/docs/industry/sources/community/2026-12-11-sfeir-agent-identity-cue" >}})）；电话代接的实测。
- Slack 撤出消息渠道的时间与原因。
- 邮件页脚能否关闭；陌生人来信是否也会被当成任务（Simon聊AI 称「目前还不清楚」，[Simon聊AI 教程]({{< relref "/docs/manus-cue/sources/community/2026-09-29-hanzhang-cue-tutorial" >}})）。
- 扫码点单、Explore 在真实商家中的覆盖与实测。

## 主要资料

官方
- [Manus 2.0 发布文]({{< relref "/docs/manus-cue/sources/official/2026-09-28-introducing-manus-2-0" >}})：独立身份、接电话留摘要、群聊、扫码
- [帮助：多个消息平台]({{< relref "/docs/manus-cue/sources/official/2026-10-08-help-multiple-messaging-platforms" >}})：iMessage、Telegram、LINE、Slack
- [帮助：会员定价]({{< relref "/docs/manus-cue/sources/official/2026-10-23-help-membership-pricing" >}})：电话单独订阅、计入每周额度
- [Google Play 介绍]({{< relref "/docs/manus-cue/sources/official/2026-11-04-google-play-listing" >}})、[App Store 介绍]({{< relref "/docs/manus-cue/sources/official/2026-11-05-app-store-listing" >}})：扫码专用智能体；各国号码
- [Cue 推出 Explore]({{< relref "/docs/manus-cue/sources/official/2026-11-25-cue-agents-explore-launch" >}})：Explore
- [帮助：消息连接]({{< relref "/docs/manus-cue/sources/official/2026-12-01-help-messaging-connections" >}})：四个消息渠道、Slack 不再提供、通知与连接规则
- [帮助：智能体电话号码]({{< relref "/docs/manus-cue/sources/official/2026-12-01-help-agent-phone-number" >}})：号码购买流程、9.99 美元/月、库存与能力限制

媒体
- [硅星人]({{< relref "/docs/manus-cue/sources/media/2026-09-29-guixingren-manus-2-cue" >}})：界面、助手资料页、群聊实测、与 Muse 对比
- [财经涂鸦]({{< relref "/docs/manus-cue/sources/media/2026-09-29-caijingtuya-xiaohong-on-cue" >}})：肖弘「人和 bot 的群」
- [innovaTopia 试用]({{< relref "/docs/manus-cue/sources/media/2026-11-28-innovatopia-cue-hands-on" >}})：电话分两种、应用内语音通话、日本版「探索日本」
- [极果实测]({{< relref "/docs/manus-cue/sources/media/2026-09-30-jiguo-cue-hands-on" >}})：电话能力、三智能体做 PPT

社区
- [xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}})：邮箱、邮件页脚、电话弹窗、群聊实测
- [Datawhale]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})、[鸿煊]({{< relref "/docs/industry/sources/community/2026-11-06-hongxuan-what-is-new" >}})：电话与 IP 绑定、收不到短信（转述）
- [念洲实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-nianzhou-cue-first-test" >}})：邮箱需手动开通、群聊做选题、扫码视频转述
- [Simon聊AI 教程]({{< relref "/docs/manus-cue/sources/community/2026-09-29-hanzhang-cue-tutorial" >}})：邮箱正文空白
- [小墨同学上手指南]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiaomovps-cue-getting-started-guide" >}})：美国号码不能收短信
- [奇点研究社一周实测]({{< relref "/docs/manus-cue/sources/community/2026-10-19-qidianyanjiushe-cue-one-week" >}})：一周群聊体验
- [RankAgents 评测]({{< relref "/docs/manus-cue/sources/community/2026-11-20-rankagents-cue-review" >}})、[Cue 与 Muse 对照]({{< relref "/docs/industry/sources/community/2026-11-27-cue-vs-muse-design-comparison" >}})：官网常见问题列出的消息入口
