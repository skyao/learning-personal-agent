---
title: "蚂蚁灵光：实际效果与可靠性"
linkTitle: "实际效果与可靠性"
weight: 120
analyzedAt: 2026-12-14
sourcesUntil: 2026-12-12
description: >
  实测评价比较一致：账单分析、盯价、票务追踪、日程整理、群消息汇总做得好；付款、下单、对外发消息、淘宝和多数超级 App 做不到。新一轮实测记录了「时而惊艳、时而掉链子」的具体例子：自动续费一漏一误、出差被判为休闲、闹钟只设单次。灵光负责人承认长程任务不保证每次成功，并算过十步任务约 74% 的整体成功率。仍没有官方完成率和一个月以上的长期数据。
---

## 概要

- 做得好的部分集中在「看」和「盯」：支付宝账单梳理、定时盯价、票务追踪（官宣后 29 分钟送达通知）、日程看板（主动发现规则冲突）、钉钉群与邮件汇总；内容生成被 Z Finance 评为表现最好的部分。
- 做不到的集中在「办」：付款、转账、淘宝购物车、阿里邮箱、发消息（要确认或被拦截），微信、抖音、美团等未开放授权（详见[连接器]({{< relref "/docs/lingguang/analysis/connectors" >}})）。
- 新一轮实测记录了具体的错误：自动续费核查一漏一误，年度出行总结把出差判为休闲，「明天 14:05」的闹钟只设了单次，比价抓到过时的帖子价格。光锥智能的评价是「时而惊艳、时而掉链子」。
- 灵光负责人承认可靠性问题：林怿称长程复杂任务不保证每次成功，「可靠性是最底层的要求」；蔡伟算过，十步任务单步成功率 97% 时整体只有约 74%。
- 科技新知 12-12 与字节小豆的三轮同题实测称两者能力边界不同：灵光在账单、行程提醒这类要接真实服务的事务上更能落地，小豆的内容与主动建议更丰富；订房购票灵光仍不代付。
- 官方和第三方都没有发布任务完成率或出错率；最长的实测是 OFweek 的一周，仍没有一个月以上的长期记录。

## 做得好的部分

- 账单：AI故事计划称支付宝账单是测试里「真正比较顺畅」的（[AI故事计划：实测]({{< relref "/docs/lingguang/sources/media/2026-10-29-aigushijihua-lingguang-2-test" >}})）；光子星球实测中灵光先筛选订阅相关消费，计算时「对帐单进行了反复的验证」后给出订阅清单（[光子星球]({{< relref "/docs/lingguang/sources/media/2026-10-27-guangzixingqiu-three-life-cases" >}})）。
- 盯价与提醒：光子星球、AI沃茨的盯价任务都在云端持续运行并按条件通知；小朱的每晚开销汇报到点确实提醒（[光子星球]({{< relref "/docs/lingguang/sources/media/2026-10-27-guangzixingqiu-three-life-cases" >}})、[AI沃茨：15 个 App]({{< relref "/docs/lingguang/sources/community/2026-10-27-kaerdeaiwozi-lingguang-15-apps" >}})、[小朱]({{< relref "/docs/lingguang/sources/community/2026-11-04-aizxiaozhu-lingguang-domestic" >}})）。
- 钉钉：连通之后可定时获取指定群的信息，查询文档、日程、审批和考勤（[AI故事计划：实测]({{< relref "/docs/lingguang/sources/media/2026-10-29-aigushijihua-lingguang-2-test" >}})）。
- 内容生成：Z Finance 测了调研表格、PPT 和 HTML 展示页，称这是「整体表现最好的部分」（[Z Finance]({{< relref "/docs/lingguang/sources/community/2026-11-01-zfinance-lingguang-2-vs-muse" >}})）。
- 比价的中立性：同一问题灵光比对京东和淘宝（[极客公园]({{< relref "/docs/lingguang/sources/media/2026-10-31-geekpark-lingguang-2-hands-on" >}})）。
- 信息监控：OFweek 一周实测中，演唱会票务 10:05 官宣，灵光 10:34 送达通知，信源覆盖官方票务与工作室渠道并多源交叉确认（[OFweek]({{< relref "/docs/lingguang/sources/media/2026-11-11-ofweek-lingguang-hands-on" >}})）。
- 日程：三次对话零返工输出日程看板，并主动发现两条提醒规则的冲突、给出兼容方案（[OFweek]({{< relref "/docs/lingguang/sources/media/2026-11-11-ofweek-lingguang-hands-on" >}})）。
- 鲸选AI 12-04 的五款国内产品同题实测（作者未署名，未写测试日期与灵光版本）：梳理最近三个月支付宝账单并做收支与分类统计，途中普通账单查询的参数出了问题，灵光没有中断，也没有反复向用户确认，继续完成任务；每天推送可抢的云包场；连接手机「健康」App 同步 Apple Watch 数据，生成可保存的健康报告，配可视化图表、可点击查看具体数据，小豆只有文字（[鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}})）。
- 场景实测：APPSO 把宠物保单、双十一算价、周末出游交给灵光，都顺利完成（[APPSO]({{< relref "/docs/lingguang/sources/media/2026-10-27-appso-lingguang-2-manages-things" >}})），文中没有失败案例，场景由作者自选。

- 新京报 10-29 的记者实测：授权后思考 30 多秒，交回近半年支付宝账单梳理，剔除转账、红包和购物金后统计真实消费规模、每月起伏与类目（[新京报：实测]({{< relref "/docs/industry/sources/media/2026-10-29-bjnews-personal-agent-hands-on" >}})）。
- 科技新知 12-12 的三轮同题实测（与字节小豆对照，按理解力、主动性、内容力、执行力、协同力、可靠性六维五星评分，未写测试日期）：跨年计划选了利顺德博物馆的烛光音乐会，预算约 3000 元，行程存入旅记小应用并设四条提醒，次日提醒门票即将售罄；短途游当场给出免票、折扣候选；自动续费读取近一年 374 笔支付宝自动扣款，区分按次消费与周期订阅，把需要确认的项目单列，并说明只覆盖支付宝渠道。同题的小豆只统计了近 90 天短信和抖音电商订单，没有发现任何自动续费（[科技新知：灵光小豆同题实测]({{< relref "/docs/lingguang/sources/community/2026-12-12-woshipm-lingguang-xiaodou-test" >}})）。

## 做不到的部分

AI故事计划列出：暂不支持阿里邮箱，不能从亲情号转账，不能查医保余额，淘宝没有直接接入，扫拖机器人不能下指令，并总结为「灵光已经有管事的意图，却还没有完全获得办事的工具」（[AI故事计划：实测]({{< relref "/docs/lingguang/sources/media/2026-10-29-aigushijihua-lingguang-2-test" >}})）。极客公园记录了钉钉飞书发消息失败、米家接口限流、淘宝购物车被风控拦截、付款只能跳转（[极客公园]({{< relref "/docs/lingguang/sources/media/2026-10-31-geekpark-lingguang-2-hands-on" >}})）。品玩记录了 ETC 和充电 App 不能拉订单，记账服务首次发布遇到后台问题，支出先存进项目档案、功能补齐后再迁入账本（[品玩]({{< relref "/docs/lingguang/sources/media/2026-10-29-pingwest-super-app-personal-agent" >}})）。小朱想让灵光顺手领积分，结果「有点鸡肋」，作者归因于各平台的操作权限（[小朱]({{< relref "/docs/lingguang/sources/community/2026-11-04-aizxiaozhu-lingguang-domestic" >}})）。
新一轮实测中的错误与半途而废：

| 任务 | 问题 | 资料 |
| --- | --- | --- |
| 自动续费核查 | 报出两个，漏掉正在进行的 MiniMax Coding Plan，又把已取消的百度文库列为仍在订阅 | [银杏科技]({{< relref "/docs/lingguang/sources/media/2026-11-24-yinxing-lingguang-2-butler" >}}) |
| 年度出行总结 | 只查到最近一次外地消费，把出差误判为休闲出游 | [光锥智能]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}}) |
| 比价 | 只搜京东、天猫、拼多多网页，抓到的多是过时帖子 | [光锥智能]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}}) |
| 会议总结 | 抓到任务但漏掉一个，时间表偏局促 | [光锥智能]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}}) |
| 读短信 | 连续读取 3 次才找到运营商回复 | [光锥智能]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}}) |
| 「明天 14:05」抢票闹钟 | 只设单次闹钟，没意识到可能当天就响；质疑后给出 App 内提醒等替代方案 | [霞光AI实验室]({{< relref "/docs/industry/sources/media/2026-11-04-xiaguang-lingguang-today-alice" >}}) |
| 买瑞幸咖啡 | 跳出「安全凭证储存」，要求填写密钥，作者未能下单 | [鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}}) |
| 护肤品跨平台比价 | 没有连接购物平台，需登录、没有底层数据，只按网页预估做了价格对比图，跳转链接还要登录 | [鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}}) |
| 查 682 路公交发车时间（已连高德） | 表明拿不到高德地图的实时车辆定位，只给了线路现状；同题中小微调用实时公交小程序给出到站时间 | [鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}}) |
| 订房、买音乐会门票 | 备好入口，称要本人支付、不能代付 | [科技新知：灵光小豆同题实测]({{< relref "/docs/lingguang/sources/community/2026-12-12-woshipm-lingguang-xiaodou-test" >}}) |
| 基于旧文档发提醒 | 一篇个人博客称灵光曾读到一份没及时更新的旧文档、基于过期信息发提醒，没有给出处和细节 | [Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}}) |

光锥智能的概括是「执行时而惊艳、时而掉链子」（[光锥智能]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}})）；霞光AI实验室称灵光「AI 听懂了『设定闹钟』，却没搞明白『明天抢票不能错过』」，执行不完整，需要用户收尾（[霞光AI实验室]({{< relref "/docs/industry/sources/media/2026-11-04-xiaguang-lingguang-today-alice" >}})）。

## 规划要用户补信息

Z Finance 让灵光做慕田峪长城攻略，得到完整时间表并能一键加入本机日历，但需要用户补充不少信息，作者称它「更像一个和你一起把计划做细的协作者」（[Z Finance]({{< relref "/docs/lingguang/sources/community/2026-11-01-zfinance-lingguang-2-vs-muse" >}})）。智东西的找房、比价任务同样经过多轮对话才敲定计划（[智东西]({{< relref "/docs/lingguang/sources/media/2026-10-28-zhidx-lingguang-2-hands-on" >}})）。

## 评测者的整体判断

| 评测者 | 判断 | 资料 |
| --- | --- | --- |
| 小象AI | 完成度不高，「更像是一个底座框架刚刚搭好」 | [小象AI]({{< relref "/docs/lingguang/sources/community/2026-10-28-xiaoxiang-lingguang-2-hands-on" >}}) |
| AI沃茨 | 测过 12 个同类产品，认为手机上的智能体与电脑上是「两个物种」，看重配置方便、接上一直有效；对灵光总体正面 | [AI沃茨：15 个 App]({{< relref "/docs/lingguang/sources/community/2026-10-27-kaerdeaiwozi-lingguang-15-apps" >}}) |
| AI故事计划 | 能把信息搬进同一对话框，还没把 App 变成工具 | [AI故事计划：实测]({{< relref "/docs/lingguang/sources/media/2026-10-29-aigushijihua-lingguang-2-test" >}}) |
| 极客公园 | 真正的瓶颈「已经不再是模型的推理能力」，而是权限、责任与利益 | [极客公园]({{< relref "/docs/lingguang/sources/media/2026-10-31-geekpark-lingguang-2-hands-on" >}}) |
| Z Finance | 交易能力停留在辅助决策与跳转引导 | [Z Finance]({{< relref "/docs/lingguang/sources/community/2026-11-01-zfinance-lingguang-2-vs-muse" >}}) |
| 品玩 | 要在几周、几个月后才能验证长期任务 | [品玩]({{< relref "/docs/lingguang/sources/media/2026-10-29-pingwest-super-app-personal-agent" >}}) |
新一轮评价：

| 评测者 | 判断 | 资料 |
| --- | --- | --- |
| 光锥智能 | 「克制的管家」，任务完成不错但缺少连贯体验 | [光锥智能]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}}) |
| 霞光AI实验室 | 「工具型」个人 Agent，听得懂上下文、受阻时给替代方案，执行不完整 | [霞光AI实验室]({{< relref "/docs/industry/sources/media/2026-11-04-xiaguang-lingguang-today-alice" >}}) |
| OFweek | 一周实测总体正面，标题称灵光「靠『管事』打了一场口碑翻身仗」；短板是提醒默认在 App 内、高频应用缺席 | [OFweek]({{< relref "/docs/lingguang/sources/media/2026-11-11-ofweek-lingguang-hands-on" >}}) |
| 银杏科技 | 长程任务步骤越多，断点与误差越容易被放大 | [银杏科技]({{< relref "/docs/lingguang/sources/media/2026-11-24-yinxing-lingguang-2-butler" >}}) |
| 鲸选AI | 「发展最贴近个人Agent理念」，属「管家型」；但「不是插件应用越多越好，是到底能不能方便用户使用更关键」 | [鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}}) |
| 科技新知 | 与小豆「不是谁全面碾压，而是各自的能力边界清清楚楚」；灵光执行力和账单类事务强，小豆内容与主动性强；作者注明只基于三个任务 | [科技新知：灵光小豆同题实测]({{< relref "/docs/lingguang/sources/community/2026-12-12-woshipm-lingguang-xiaodou-test" >}}) |

厂商一侧的说法：林怿称长程复杂任务不保证每次成功，有时搜索失败或超时，「可靠性是最底层的要求」（[硅谷101：林怿访谈]({{< relref "/docs/lingguang/sources/media/2026-11-12-guigu101-linyi-interview" >}})）；蔡伟算过一笔账，一个十步任务单步成功率 97% 时，整体成功率只有约 74%，用户的信任建立得慢、毁掉一次就够（[华尔街见闻]({{< relref "/docs/lingguang/sources/media/2026-11-29-wallstreetcn-lingguang-domestic-pa" >}})、[21世纪经济报道]({{< relref "/docs/lingguang/sources/media/2026-12-02-21jingji-lingguang-vs-muse" >}})）。

## 官方说法与实测的差距

官方强调授权后主动发现需求、跨平台工作流和智能家居控制（[官方发布]({{< relref "/docs/lingguang/sources/official/2026-10-27-ant-group-lingguang-2-0" >}})）。实测中「发现」和「提醒」基本兑现，「跨平台执行」大多停在读取：对外发送、付款、跨阿里生态的操作都未完成。亿邦指出成功率、人工接管比例、留存「还有待给出可以被验证的答案」（[亿邦]({{< relref "/docs/lingguang/sources/media/2026-11-05-ebrun-lingguang-weekly-tasks" >}})）。

资料中的实测几乎都是单个评测者一次性的体验，测试时间多在内测期或发布后一两周内（最长是 OFweek 的一周实测，[OFweek]({{< relref "/docs/lingguang/sources/media/2026-11-11-ofweek-lingguang-hands-on" >}})），版本迭代很快（App Store 显示 11 月 2 日到 5 日连发三个版本，[App Store 页]({{< relref "/docs/lingguang/sources/official/2026-11-05-app-store-listing" >}})），部分结论可能已经过时。资料库中没有用户自己的实测（`exploration/` 为空）。

## 资料缺口

- 官方或第三方的任务完成率、出错率、人工接管比例。
- 发布一个月以上的长期使用记录；双十一盯价、养车周报等长期任务的最终结果。
- 11 月以来新增连接器（微信 ClawBot、瑞幸、Notion 等）以及 12-08 小程序直连、12-09 AI付 的实测。
- 用户自己的实测（`exploration/` 仍为空）。
- 应用商店评分与用户评论的整体倾向。

## 主要资料

- 媒体：[AI故事计划：实测]({{< relref "/docs/lingguang/sources/media/2026-10-29-aigushijihua-lingguang-2-test" >}})、[极客公园]({{< relref "/docs/lingguang/sources/media/2026-10-31-geekpark-lingguang-2-hands-on" >}})，能力清单与失败案例；[品玩]({{< relref "/docs/lingguang/sources/media/2026-10-29-pingwest-super-app-personal-agent" >}})、[光子星球]({{< relref "/docs/lingguang/sources/media/2026-10-27-guangzixingqiu-three-life-cases" >}})、[智东西]({{< relref "/docs/lingguang/sources/media/2026-10-28-zhidx-lingguang-2-hands-on" >}})，场景实测；[亿邦]({{< relref "/docs/lingguang/sources/media/2026-11-05-ebrun-lingguang-weekly-tasks" >}})，可验证性的质疑。
- 社区：[Z Finance]({{< relref "/docs/lingguang/sources/community/2026-11-01-zfinance-lingguang-2-vs-muse" >}})、[AI沃茨：15 个 App]({{< relref "/docs/lingguang/sources/community/2026-10-27-kaerdeaiwozi-lingguang-15-apps" >}})、[小朱]({{< relref "/docs/lingguang/sources/community/2026-11-04-aizxiaozhu-lingguang-domestic" >}})、[小象AI]({{< relref "/docs/lingguang/sources/community/2026-10-28-xiaoxiang-lingguang-2-hands-on" >}})，个人实测与评价。
- 新增（2026-12-05）：[鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}})，五款国内产品同题实测（账单、买咖啡、比价、云包场、公交、健康报告）。
- 新增（2026-12-04）：[光锥智能]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}})、[霞光AI实验室]({{< relref "/docs/industry/sources/media/2026-11-04-xiaguang-lingguang-today-alice" >}})，与 Today AI 对照的实测与错误；[OFweek]({{< relref "/docs/lingguang/sources/media/2026-11-11-ofweek-lingguang-hands-on" >}})，一周实测；[APPSO]({{< relref "/docs/lingguang/sources/media/2026-10-27-appso-lingguang-2-manages-things" >}})，场景实测；[银杏科技]({{< relref "/docs/lingguang/sources/media/2026-11-24-yinxing-lingguang-2-butler" >}})，自动续费一漏一误；[硅谷101：林怿访谈]({{< relref "/docs/lingguang/sources/media/2026-11-12-guigu101-linyi-interview" >}})、[华尔街见闻]({{< relref "/docs/lingguang/sources/media/2026-11-29-wallstreetcn-lingguang-domestic-pa" >}})、[21世纪经济报道]({{< relref "/docs/lingguang/sources/media/2026-12-02-21jingji-lingguang-vs-muse" >}})，厂商对可靠性的说法。
- 新增（2026-12-14）：[科技新知：灵光小豆同题实测]({{< relref "/docs/lingguang/sources/community/2026-12-12-woshipm-lingguang-xiaodou-test" >}})，与小豆的三轮同题实测；[新京报：实测]({{< relref "/docs/industry/sources/media/2026-10-29-bjnews-personal-agent-hands-on" >}})，账单梳理；[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})，旧文档误导的转述。
