---
title: "Manus Cue：持续执行"
linkTitle: "持续执行"
weight: 30
analyzedAt: 2026-12-14
sourcesUntil: 2026-12-14
description: >
  Cue 的持续执行靠三样东西：自动化、智能体自己的邮箱和电话（替用户盯通知、接派活邮件、接来电），以及关掉应用后仍在运行的云电脑。官方称自动化可以按事件触发，实测的 Mac 客户端只有按时间触发。蹲守和邮件派活在实测中有效，问题集中在建任务环节：口头答应却没建、日期算错一年。
---

## 概要

- 自动化：帮助文档和应用商店称可以按时间表运行，也可以响应受支持的事件和条件；Simon聊AI 在 Mac 客户端 1.0.1 上看到的触发条件只有每天、每周、每月、不重复四种，「目前只按时间触发」。Manus 2.0 本体新增的事件触发器（新邮件、日历、Slack、Notion）是否用于 Cue，资料没有说明。
- 智能体自己的邮箱是重要的信息入口：xiangxiang103 的智能体主动转告了封号邮件；Simon聊AI 给智能体的邮箱发信就能派活，一分钟后收到回复；奇点研究社一周实测认为邮件是「最顺畅的一环」。
- 关掉应用后任务继续，多份实测证实：念洲中途关掉应用，重开时 Excel 已经做好。
- 「蹲守」（盯价格、放票、空位）仍是实测中最有价值的用法，任务建好后每天在跑、遵守用户立的规矩。
- 问题集中在建任务和理解上下文：说「我先安排跟踪」却没建任务，定时任务的日期被设成一年后，预埋的日程冲突没有主动发现。11-25 推出的 Explore 是另一种主动方式：按位置展示可以代办的事项，确认后才执行。

## 自动化：定时与事件触发

帮助文档称，用户可以在 Cue 里描述想完成什么、何时完成，建立定时自动化（Scheduled Automation）（[帮助：Manus 2.0 新功能]({{< relref "/docs/manus-cue/sources/official/2026-10-01-help-what-is-new-in-manus-2-0" >}})）。应用商店介绍更进一步：自动化「可以按时间表运行，也可以响应受支持的事件和条件」，由用户决定触发条件和后续动作，示例有每日议程汇总、每周购物清单、留意重要变化（[Google Play 介绍]({{< relref "/docs/manus-cue/sources/official/2026-11-04-google-play-listing" >}})、[App Store 介绍]({{< relref "/docs/manus-cue/sources/official/2026-11-05-app-store-listing" >}})）。哪些事件受支持，资料没有列出。Simon聊AI 在 Mac 客户端 1.0.1 上新建自动化时，触发条件只有每天、每周、每月、不重复四种，「目前只按时间触发」（[Simon聊AI 教程]({{< relref "/docs/manus-cue/sources/community/2026-09-29-hanzhang-cue-tutorial" >}})）。

Manus 本体的 Automations 可以由新邮件、广告数据变化、日历事件、Slack 消息、Notion 更新等触发（据 [xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}}) 转述官方功能）；Muse 替代品对照把「带事件触发器的自动化」列为 Manus 2.0 的新功能，与 Cue 分开列（[Muse 替代品对照]({{< relref "/docs/industry/sources/media/2026-11-25-meta-muse-alternatives-9-agents" >}})）。Cue 是否使用同一套触发器，资料没有说明。阿言er 把 Cue 的计划自动化与 ChatGPT Tasks、WorkBuddy 等的定时能力并列为对「主动性」的尝试（[阿言er]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})）。

## 用户离开后：云电脑继续跑，邮箱和电话收信息

发布文称智能体能在用户设定的预算内付款、在自己的机器上完成任务，并「替你接听电话，并在 Cue 里给你留下一份摘要」（[Manus 2.0 发布文]({{< relref "/docs/manus-cue/sources/official/2026-09-28-introducing-manus-2-0" >}})）。xiangxiang103 确认关掉应用后智能体仍在运行（[xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}})）。

xiangxiang103 的智能体在 2:51 主动发来一条消息，转告 Claude 账号被封的邮件，并提出帮忙写申诉；作者认为这正是智能体自带邮箱「能替你盯住那些你不会去看的通知」的用处（[xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}})）。官网示例中电话的用法是：用户在飞机上或倒时差时来电由智能体接，问清来意，急事推送到用户的 Slack，诊所回电的信息记入日历（同上，转述官网示例）。电话代接没有实测记录。

## 蹲守：实测中最有价值的用法

xiangxiang103 统计官网六十多个示例，「一大半都在干”蹲守”这件事」：盯价格、盯放票、盯空位（[xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}})）。他的蹲机票实测过程：

1. 第一次说要盯机票，智能体回答「明白，我先安排跟踪」，查任务列表才发现「其实什么都没安排」。
2. 再次交代后，智能体追问三轮；它自己写的日期选项算错一天，又回头问；「一个成人」是它自己默认、没有问过的。
3. 最终任务设为每天上午 9 点（上海时间）检查，持续到 12 月 10 日，并先查了一遍现价（最低一班 2103 元一个成人）；任务卡里是它写给自己的英文指令，含「Never book or pay」。

作者的结论是任务「建好之后是真的每天在跑，还守着你立的规矩」，建议把指令一次说全（[xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}})）。

另一种盯法是盯信息流。Linkloud 联创高宁在 12 月的直播对谈中称，他主要用 Cue 监测社交媒体，以 Twitter 等海外平台为主，设了很多 bot，提取融资新闻、关注关键人物发帖、判断哪些帖子值得互动；他「只跟一个 bot 讲话，让它去管理很多个 bot」，群聊基本不看（[Linkloud Talk：硅谷 PA 见闻]({{< relref "/docs/industry/sources/community/2026-12-09-linkloud-talk-personal-agent-us" >}})）。文中没有说明主 bot 的做法是否只在 Cue 里，这是单个用户的自述，没有频率或准确率。

推断：Cue 的持续执行与 Muse、Dots 的「主动简报」思路不同，更接近为单个目标设一个长期监视器；它的价值依赖智能体自己的邮箱和电话作为信息入口。实测问题集中在建任务时的确认环节，而不是任务运行本身，后来的实测又遇到日期错误、日程冲突识别不到（见下文），问题仍集中在建任务和理解上下文；蹲守任务本身跑几周以上的结果仍没有记录。

## 邮件派活与收信提醒

Simon聊AI 实测：给智能体的邮箱发信或回信，会唤醒它去办事并回信，回信后一分钟就收到了它的回复；智能体自己称「尚不能自动监听该邮箱」，实际却能收到（[Simon聊AI 教程]({{< relref "/docs/manus-cue/sources/community/2026-09-29-hanzhang-cue-tutorial" >}})）。作者提醒，陌生人发来的邮件会不会也被当成任务，「目前还不清楚」（同上）。

奇点研究社在国内账号下用 Cue Pro 实测一周，认为邮件处理是最顺畅的一环：能及时提醒收信、总结要点，代回几封测试邮件基本不需要反复纠正；还能从图文中提取日程，与托管邮件的智能体配合，完成回复确认（[奇点研究社一周实测]({{< relref "/docs/manus-cue/sources/community/2026-10-19-qidianyanjiushe-cue-one-week" >}})）。但这个能力的前提是信息来自邮件，微信、QQ、家长群、物业群这些国内用户每天处理的信息流，Cue 接不进来（同上）。

## 建任务环节的问题仍在

继 xiangxiang103 报告的「任务其实没建」之后，又有两份实测发现了类似问题：

- **日期错误**：Simon聊AI 建的定时任务，对话卡片上写的是当天，到点没跑，详情里的日期成了一年后。他建议建好后进详情核对年月日和时区，再点「试运行」验证（实测四分钟出结果）；一次性任务跑完会自动变成「已暂停」（[Simon聊AI 教程]({{< relref "/docs/manus-cue/sources/community/2026-09-29-hanzhang-cue-tutorial" >}})）。
- **日程冲突**：奇点研究社预埋了日程冲突，Cue 没有主动发现，人工反复提醒后才学会分辨（[奇点研究社一周实测]({{< relref "/docs/manus-cue/sources/community/2026-10-19-qidianyanjiushe-cue-one-week" >}})）。

## Explore：按位置主动提出可办的事

2026-11-25，官方推出 Explore：无论用户身在何处，Cue 都会展示它能在当地代办的事项，通过用户已经在用的本地服务完成，替用户比较选项和费用，「并在得到你的确认后才执行」（[Cue 推出 Explore]({{< relref "/docs/manus-cue/sources/official/2026-11-25-cue-agents-explore-launch" >}})）。这是 Cue 第一次在官方资料里出现由智能体先提出、用户确认后执行的入口；覆盖哪些地区、怎样判断位置，官方帖没有说明（同上）。

## 后台整理记忆与主动找事

Memory 帮助页写明 Dream 是后台过程，每 12 小时回顾对话上下文、更新 Memory（[帮助：记忆三层机制]({{< relref "/docs/manus-cue/sources/official/2026-12-01-help-memory-dream-instructions" >}})，见[记忆与上下文]({{< relref "/docs/manus-cue/analysis/memory" >}})）。这是资料里第一个由官方写明周期的后台过程。张涛在 Founder Park 的对话中称，他把 Gmail、Notion、Slack 交给 Cue 后，它每天自己去这些上下文里浏览，「主动找出很多它能干的事」（[Founder Park：张涛谈 Cue]({{< relref "/docs/manus-cue/sources/media/2026-12-07-founderpark-zhangtao-cue" >}})）；这一机制的频率、开关和打扰边界没有官方说明，也没有第三方实测。

用量帮助页提醒，任务中途意外停止时，先看 Cue 是否在请求用户操作或显示了具体的限制提示，「一个看起来卡住的任务本身并不能说明是哪种额度用完了」（[帮助：用量额度]({{< relref "/docs/manus-cue/sources/official/2026-12-11-help-usage-allowance" >}})）。

## 资料缺口

- 受支持的事件和条件清单（官方称有，实测只看到时间触发）；自动化数量与运行频率的上限、失败通知与重试。
- 主动联系用户的规则：何时推送、频率如何控制；Explore 的覆盖地区与推荐依据。
- 电话代接与摘要的实测；数周以上的蹲守任务结果。
- 陌生人来信是否会触发任务。

## 主要资料

官方
- [帮助：Manus 2.0 新功能]({{< relref "/docs/manus-cue/sources/official/2026-10-01-help-what-is-new-in-manus-2-0" >}})：定时自动化
- [Google Play 介绍]({{< relref "/docs/manus-cue/sources/official/2026-11-04-google-play-listing" >}})、[App Store 介绍]({{< relref "/docs/manus-cue/sources/official/2026-11-05-app-store-listing" >}})：按时间表或事件运行
- [Manus 2.0 发布文]({{< relref "/docs/manus-cue/sources/official/2026-09-28-introducing-manus-2-0" >}})：接电话留摘要
- [Cue 推出 Explore]({{< relref "/docs/manus-cue/sources/official/2026-11-25-cue-agents-explore-launch" >}})：Explore
- [帮助：记忆三层机制]({{< relref "/docs/manus-cue/sources/official/2026-12-01-help-memory-dream-instructions" >}})：Dream 每 12 小时更新 Memory
- [帮助：用量额度]({{< relref "/docs/manus-cue/sources/official/2026-12-11-help-usage-allowance" >}})：任务中途停止时的排查

社区
- [xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}})：蹲机票全过程、邮件通知转告、官网示例统计
- [阿言er]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})：与其他产品定时能力并列
- [Simon聊AI 教程]({{< relref "/docs/manus-cue/sources/community/2026-09-29-hanzhang-cue-tutorial" >}})：只按时间触发、日期错误、邮件派活
- [奇点研究社一周实测]({{< relref "/docs/manus-cue/sources/community/2026-10-19-qidianyanjiushe-cue-one-week" >}})：邮件最顺、日程冲突、国内信息流接不进
- [念洲实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-nianzhou-cue-first-test" >}})：关掉应用后任务完成
- [Linkloud Talk：硅谷 PA 见闻]({{< relref "/docs/industry/sources/community/2026-12-09-linkloud-talk-personal-agent-us" >}})：用 Cue 监测社交媒体、一个主 bot 管多个 bot

媒体
- [Muse 替代品对照]({{< relref "/docs/industry/sources/media/2026-11-25-meta-muse-alternatives-9-agents" >}})：Manus 2.0 的事件触发器
- [Founder Park：张涛谈 Cue]({{< relref "/docs/manus-cue/sources/media/2026-12-07-founderpark-zhangtao-cue" >}})：张涛称 Cue 每天主动浏览用户的上下文
