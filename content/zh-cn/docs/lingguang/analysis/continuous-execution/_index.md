---
title: "蚂蚁灵光：持续执行"
linkTitle: "持续执行"
weight: 30
analyzedAt: 2026-12-14
sourcesUntil: 2026-12-12
description: >
  「帮我管」是灵光 2.0 的核心：用户交代一件事，灵光自己定检查频率和提醒时点，在云端持续盯价格、汇总群消息、出周报，有变化时通知。截至 2026-12-12，托管多停留在「盯着和提醒」；CTO 林怿称主动提醒只做到三层中的第一层加少量第二层，「整体可能太保守了」。实测中定时与盯价大多按时发生，但仍没有一个月以上的长期记录和完成率数据。
---

## 概要

- 官方把 2.0 的变化概括为从「任务执行者」转向「任务管理者」：用户授权后，灵光持续监测状态，满足条件或到达节点时主动提醒或执行。官方例子有钉钉班级群、机票价格、会员自动续费、智能家居条件触发。
- 实测中最常见的用法是盯价（机票、商品、金价、房源、演唱会票务）和定时汇总（每晚开销、钉钉群、邮件、养车周报）。检查频率常由灵光自己决定，它也会把一个请求主动整理成定时任务。
- 科技新知 12-12 的同题实测给出了灵光自定的检查节奏：短途游每周三晚、自动续费每月 1 日晚；设任务的当场先交一轮结果。同题的字节小豆先问通知时间、建好任务，再按周期给信息。
- 主动程度评价不一：多数实测称它会主动跟进、弹窗、重排计划，霞光AI实验室则称灵光「完全依赖用户发起指令」，不像 Today AI 每天发早晚简报。林怿把主动提醒分三层，称灵光现在只做第一层加少量第二层，「整体可能太保守了」。
- 团队的路线是「先读、再盯、最后才办」：账单分析、航班、价格监控等只读场景先开放，订咖啡、叫车等轻执行其次，支付和发消息的最后一步交回用户。晚点与中国テック番犬都称，目前的托管多停留在盯着和提醒。
- 仍没有任务数量和时长上限、暂停与重试的说明；最长的实测是 OFweek 的一周，长期任务能否按时交付还没有人验证。

## 从「任务执行者」到「任务管理者」

官方发布稿称，灵光 2.0 在用户明确授权后，利用已连接的信息和服务发现潜在需求，主动发起分析和跟进，在需要用户关注时提醒；例如机票或酒店订好后继续监控价格，更低时通知（[官方发布]({{< relref "/docs/lingguang/sources/official/2026-10-27-ant-group-lingguang-2-0" >}})）。App Store 简介举的例子是机票降价、演唱会开票或加场、出行天气路况，「按约定持续关注，在需要你留意或行动时主动提醒」（[App Store 页]({{< relref "/docs/lingguang/sources/official/2026-11-05-app-store-listing" >}})）。

新眸把「管事」拆成一个生命周期：识别需求、记住条件、拆解推进、持续监测、关键节点提醒、变化后调整、阶段性复盘（[新眸]({{< relref "/docs/lingguang/sources/media/2026-10-27-xinmou-lingguang-china-solution" >}})）。各家媒体对官方口号的转写不一致：36氪写「记得住、能推进、会跟进、会调整」（[36氪]({{< relref "/docs/lingguang/sources/media/2026-10-27-36kr-lingguang-2-china-muse" >}})），光子星球写「记得住」「盯得住」「办得了」（[光子星球]({{< relref "/docs/lingguang/sources/media/2026-10-27-guangzixingqiu-three-life-cases" >}})），极客公园写「记得住、盯得牢、办得了」（[极客公园]({{< relref "/docs/lingguang/sources/media/2026-10-31-geekpark-lingguang-2-hands-on" >}})）。
11-11 灵光官方消息（雷峰网刊发）对「帮我管」的描述是：用户授权后把需要长期关注的事务交给 AI，由其持续监测状态，「在满足条件或到达关键节点时主动提醒、执行」；支撑能力是长期任务调度、跨会话上下文管理和外部服务连接（[雷峰网：300 万]({{< relref "/docs/lingguang/sources/media/2026-11-11-leiphone-3-million-tasks" >}})）。晚点聊节目时间轴把这一转变概括为「从『帮你盯』到『帮你管』」（[晚点聊：蔡伟]({{< relref "/docs/lingguang/sources/media/2026-11-23-latetalk-190-caiwei" >}})）。

## 实测中的持续任务

| 任务 | 做法 | 资料 |
| --- | --- | --- |
| 北京租房盯梢 | 先给方案，多轮对话敲定计划，之后按约定时间搜集并汇报 | [智东西]({{< relref "/docs/lingguang/sources/media/2026-10-28-zhidx-lingguang-2-hands-on" >}}) |
| 金价 | 每小时监控大盘并更新（图注） | [智东西]({{< relref "/docs/lingguang/sources/media/2026-10-28-zhidx-lingguang-2-hands-on" >}}) |
| 淘宝 iPhone 价格 | 灵光自定「整个双十一到 11 月 13 日，每 12 小时看一轮」 | [AI沃茨：15 个 App]({{< relref "/docs/lingguang/sources/community/2026-10-27-kaerdeaiwozi-lingguang-15-apps" >}}) |
| 双十一宠物囤货 | 半个月、5000 元预算，拆为六个板块，从 10 月 28 日核对基线价到 11 月 13 日收官排出盯盘时间表 | [品玩]({{< relref "/docs/lingguang/sources/media/2026-10-29-pingwest-super-app-personal-agent" >}}) |
| 养车记账 | 每周日 20:00 出周报、每月最后一天 20:00 出月报，已排期 | [品玩]({{< relref "/docs/lingguang/sources/media/2026-10-29-pingwest-super-app-personal-agent" >}}) |
| 每日开销 | 每晚 9 点半汇报当天开销，累计超 50 元提醒，大额支出每月总结，到点确实提醒 | [小朱]({{< relref "/docs/lingguang/sources/community/2026-11-04-aizxiaozhu-lingguang-domestic" >}}) |
| 钉钉群与邮件 | 每天总结群聊和邮件，发在对话里并推送通知；可定时获取指定群的信息 | [AI沃茨：15 个 App]({{< relref "/docs/lingguang/sources/community/2026-10-27-kaerdeaiwozi-lingguang-15-apps" >}})、[AI故事计划：实测]({{< relref "/docs/lingguang/sources/media/2026-10-29-aigushijihua-lingguang-2-test" >}}) |
| 邮件分拣 | 新建一个「事件」持续分拣 GitHub 通知邮件 | [光子星球]({{< relref "/docs/lingguang/sources/media/2026-10-27-guangzixingqiu-three-life-cases" >}}) |
| 天气穿衣 | 只问了一次，灵光自己拆成三个时间点提醒；作者称「我可没让它定时」 | [AI沃茨：15 个 App]({{< relref "/docs/lingguang/sources/community/2026-10-27-kaerdeaiwozi-lingguang-15-apps" >}}) |
| 公司与人物动态 | 设置追踪并在有动态时通知，文章发表时尚未见结果 | [小象AI]({{< relref "/docs/lingguang/sources/community/2026-10-28-xiaoxiang-lingguang-2-hands-on" >}}) |

内测阶段，特工宇宙称让灵光长期处理不紧急消息、抓数据写周报、处理家校群待办，写稿时这些定时任务「还在安静地运行着」（[特工宇宙：内测]({{< relref "/docs/lingguang/sources/community/2026-10-13-tegongyuzhou-beta-hands-on" >}})）。
新一轮资料（10-27 至 12-02）中的持续任务：

| 任务 | 做法与结果 | 资料 |
| --- | --- | --- |
| 双十一盯价 | 让灵光持续盯价格，次日主动发来价格变动提示 | [APPSO]({{< relref "/docs/lingguang/sources/media/2026-10-27-appso-lingguang-2-manages-things" >}}) |
| 宠物病况跟进 | 到约定时间主动询问病情是否好转 | [APPSO]({{< relref "/docs/lingguang/sources/media/2026-10-27-appso-lingguang-2-manages-things" >}}) |
| 周末出游 | 天气或行程变动时弹窗提醒并重排住宿、路线 | [APPSO]({{< relref "/docs/lingguang/sources/media/2026-10-27-appso-lingguang-2-manages-things" >}}) |
| 邮件与消息排序 | 「每天检查」的要求被直接整理成定时任务；Today AI 只执行了一次 | [光锥智能]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}}) |
| 九寨沟出行 | 主动提出实时监控九寨沟天气、找晴天更多的时段 | [光锥智能]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}}) |
| 日程看板 | 三次对话零返工输出看板；识别出监控任务「提前 5 分钟提醒」与看板「提前 1 小时」的规则冲突，主动给出兼容方案 | [OFweek]({{< relref "/docs/lingguang/sources/media/2026-11-11-ofweek-lingguang-hands-on" >}}) |
| 演唱会票务 | 票务官宣 10:05 发出，灵光通知 10:34 送达；多源交叉确认，自动关联多位艺人的动态 | [OFweek]({{< relref "/docs/lingguang/sources/media/2026-11-11-ofweek-lingguang-hands-on" >}}) |
| 自动续费 | 用户让灵光翻两年账单找自动续费，并设每半个月查一次 | [华尔街见闻]({{< relref "/docs/lingguang/sources/media/2026-11-29-wallstreetcn-lingguang-domestic-pa" >}}) |
| 钉钉班级群 | 双职工家长让灵光盯班级群、整理老师通知成待办，再调用米家打印机打印复习资料 | [华尔街见闻]({{< relref "/docs/lingguang/sources/media/2026-11-29-wallstreetcn-lingguang-domestic-pa" >}}) |
| 视频平台云包场 | 每天推送可抢的云包场，列出剧目、时间、余座；作者称五款产品中只有灵光和小微完成了一两步（12-04 发表，未写测试日期） | [鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}}) |
| 周末短途游 | 默认每周三晚检查天津周边短途游，以免票、折扣为准，没有值得去的就不通知；当场先给出本月候选（免票、免费预约、门票折扣），再请用户选择下一步 | [科技新知：灵光小豆同题实测]({{< relref "/docs/lingguang/sources/community/2026-12-12-woshipm-lingguang-xiaodou-test" >}}) |
| 自动续费 | 每月 1 日晚检查一次支付宝自动扣款，对确认仍在续费的项目设到期前 3 天提醒；当场先读近一年扣款做摸底，等用户确认哪些仍在续费 | [科技新知：灵光小豆同题实测]({{< relref "/docs/lingguang/sources/community/2026-12-12-woshipm-lingguang-xiaodou-test" >}}) |
| 跨年行程 | 行程存入旅记小应用，设四条日程提醒；作者称次日灵光更新信息，提醒音乐会门票即将售罄 | [科技新知：灵光小豆同题实测]({{< relref "/docs/lingguang/sources/community/2026-12-12-woshipm-lingguang-xiaodou-test" >}}) |

科技新知的概括是：灵光「先给结果，再按照设定周期持续更新」，小豆「先建立定时任务，再按周期提供信息」（[科技新知：灵光小豆同题实测]({{< relref "/docs/lingguang/sources/community/2026-12-12-woshipm-lingguang-xiaodou-test" >}})）。

晚点引产品经理寺二列出的后台用例：把第三方小程序优惠券与订票服务组合规划最便宜的出行方案，减肥、读书打卡，跟进孩子三年级数学竞赛进度，规划 12 月 6 日搬家买行李箱的每个节点（[晚点：托管量]({{< relref "/docs/lingguang/sources/media/2026-11-13-latepost-tuoguanliang-metric" >}})）。这些是团队转述的用例，不是独立实测。

## 通知与界面

任务完成或有变动时，App 弹窗或通知栏提醒，点击回到对应对话（[智东西]({{< relref "/docs/lingguang/sources/media/2026-10-28-zhidx-lingguang-2-hands-on" >}})、[光子星球]({{< relref "/docs/lingguang/sources/media/2026-10-27-guangzixingqiu-three-life-cases" >}})）。首页中部是灵光正在管理的事务，下方是「要我管」入口（[智东西]({{< relref "/docs/lingguang/sources/media/2026-10-28-zhidx-lingguang-2-hands-on" >}})）。OFweek 一周实测发现，不显式要求系统推送时，提醒默认只在 App 内，容易漏看（[OFweek]({{< relref "/docs/lingguang/sources/media/2026-11-11-ofweek-lingguang-hands-on" >}})）。11-12 起官方新增微信 ClawBot 与 QQ 机器人，可在微信、QQ 里派任务、收回复，QQ 群还能经确认后定时推送（[雷峰网：六项连接器]({{< relref "/docs/lingguang/sources/media/2026-11-12-leiphone-six-connectors" >}})），见[交互渠道]({{< relref "/docs/lingguang/analysis/channels" >}})。

## 主动性的边界

新眸称主动在授权范围内进行，关键节点才提醒，「支付和重要决定先确认」（[新眸]({{< relref "/docs/lingguang/sources/media/2026-10-27-xinmou-lingguang-china-solution" >}})）。36氪的例子中，涉及退订、改签等决定由用户确认（[36氪]({{< relref "/docs/lingguang/sources/media/2026-10-27-36kr-lingguang-2-china-muse" >}})）。

林怿在硅谷101 访谈中把主动提醒的信息分为三层：第一层是与行动目标直接相关、在主路径上的事，比如旅行时「再不起床，就看不到日出了」，这类必须提醒；第二层是有一定概率改变用户行动的信息，在对话中提醒或放在专门位置；第三层是背景介绍类，不主动推送。灵光「现在是第一类，加上少量第二类」，他认为「整体可能太保守了」。他的原则是：真正需要用户决策的事要告诉用户，不需要打扰时应主动完成，「这个边界感必须有」；也不一定要真正 always-on，「最需要的时候在就可以」（[硅谷101：林怿访谈]({{< relref "/docs/lingguang/sources/media/2026-11-12-guigu101-linyi-interview" >}})）。21世纪经济报道称，「股票波动多大该通知用户」这一个细节团队「磨了几十版」（[21世纪经济报道]({{< relref "/docs/lingguang/sources/media/2026-12-02-21jingji-lingguang-vs-muse" >}})）。

评测者对主动程度的感受因此不一：

- AI沃茨称到点了它「恨不得把所有的都推到我面前」（[AI沃茨：15 个 App]({{< relref "/docs/lingguang/sources/community/2026-10-27-kaerdeaiwozi-lingguang-15-apps" >}})）；光锥智能称灵光「也会每天主动跟进度」，但整体是「克制的管家」（[光锥智能]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}})）。
- 霞光AI实验室称 Today AI 每天主动发早晚简报和问候，「相比灵光完全依赖用户发起指令」（[霞光AI实验室]({{< relref "/docs/industry/sources/media/2026-11-04-xiaguang-lingguang-today-alice" >}})）。这与其他实测中灵光主动推送价格和提醒的记录不一致，可能是该文没有创建长期事务。
- 鲸选AI 12-04 的五款国内产品同题实测（未写测试日期）中，作者让各产品每天推送行业资讯日报，灵光在指令后推送；作者称灵光安排提醒「的开始都是我设置的」，判断其「底层逻辑还是被动执行」，对比小豆未经设置就主动推送、Today AI 的早晚报开启即有（[鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}})）。这与霞光AI实验室的判断方向一致，与 AI沃茨「我可没让它定时」的天气提醒案例不同；差别可能在于任务是否由用户先交代。
- OFweek 的记账实测中，灵光看到购物截图后先追问「购物金」是否计入本周支出，作者认为涉及资金和不可逆变化的事应先征得同意，灵光的做法合适（[OFweek]({{< relref "/docs/lingguang/sources/media/2026-11-11-ofweek-lingguang-hands-on" >}})）。

华尔街见闻和 21世纪经济报道把灵光的路线概括为「记得住、盯得住、办得了」对应三个授权层级，「先让它读，再让它盯，最后才让它办」：先开放账单分析、航班盯盘、价格监控等只读场景，再开放订咖啡、叫车、改日程等轻执行，涉及支付和发消息的最后一步交回用户（[华尔街见闻]({{< relref "/docs/lingguang/sources/media/2026-11-29-wallstreetcn-lingguang-domestic-pa" >}})、[21世纪经济报道]({{< relref "/docs/lingguang/sources/media/2026-12-02-21jingji-lingguang-vs-muse" >}})）。

## 还没被验证的长期交付

品玩写稿时养车周报尚未到第一个周日，作者说真正要验证的是「在几周甚至几个月后」能否按时主动交付（[品玩]({{< relref "/docs/lingguang/sources/media/2026-10-29-pingwest-super-app-personal-agent" >}})）。截至 2026-12-03 的资料，最长的实测是 OFweek 的一周（[OFweek]({{< relref "/docs/lingguang/sources/media/2026-11-11-ofweek-lingguang-hands-on" >}})），仍没有一个月以上的记录。

晚点称「目前的托管更多停留在盯着和提醒」，大范围执行须打破平台壁垒（[晚点：托管量]({{< relref "/docs/lingguang/sources/media/2026-11-13-latepost-tuoguanliang-metric" >}})）；中国テック番犬称 300 万件托管多停留在降价监控、通知确认等阶段（[中国テック番犬]({{< relref "/docs/lingguang/sources/media/2026-11-17-ant-lingguang-2-delegation-3-day-retention" >}})）。蔡伟算过一笔账：十步的任务单步成功率 97% 时，整体成功率只有约 74%（[华尔街见闻]({{< relref "/docs/lingguang/sources/media/2026-11-29-wallstreetcn-lingguang-domestic-pa" >}})），长程任务的可靠性见[实际效果与可靠性]({{< relref "/docs/lingguang/analysis/reliability" >}})。

推断：灵光的「持续执行」主要是定时检查加条件提醒，执行动作（下单、改签、发消息）多数仍交回用户或受平台限制（见[连接器]({{< relref "/docs/lingguang/analysis/connectors" >}})）。团队自己的表述（先读、再盯、后办）也承认了这一点，并把它作为有意的路线，而不只是能力不足。

## 资料缺口

- 每个用户可同时运行的事务数量、单个事务的时长上限、检查频率的上下限。
- 任务的暂停、修改、停止入口；失败后是否重试、是否通知。
- 发布一个月以上的长期使用记录，定时任务的准点率；双十一盯价、养车周报等长期任务的最终结果。
- 「1100 万次任务」中定时检查与主动提醒所占比例；提醒被采纳的比例。

## 主要资料

- 官方：[官方发布]({{< relref "/docs/lingguang/sources/official/2026-10-27-ant-group-lingguang-2-0" >}})、[App Store 页]({{< relref "/docs/lingguang/sources/official/2026-11-05-app-store-listing" >}})，主动跟进的官方描述与示例。
- 媒体：[新眸]({{< relref "/docs/lingguang/sources/media/2026-10-27-xinmou-lingguang-china-solution" >}})，事务生命周期与主动边界；[智东西]({{< relref "/docs/lingguang/sources/media/2026-10-28-zhidx-lingguang-2-hands-on" >}})、[光子星球]({{< relref "/docs/lingguang/sources/media/2026-10-27-guangzixingqiu-three-life-cases" >}})、[品玩]({{< relref "/docs/lingguang/sources/media/2026-10-29-pingwest-super-app-personal-agent" >}})，持续任务实测；[36氪]({{< relref "/docs/lingguang/sources/media/2026-10-27-36kr-lingguang-2-china-muse" >}})，用户确认的例子。
- 社区：[AI沃茨：15 个 App]({{< relref "/docs/lingguang/sources/community/2026-10-27-kaerdeaiwozi-lingguang-15-apps" >}})、[小朱]({{< relref "/docs/lingguang/sources/community/2026-11-04-aizxiaozhu-lingguang-domestic" >}})，自定频率与每日汇报；[特工宇宙：内测]({{< relref "/docs/lingguang/sources/community/2026-10-13-tegongyuzhou-beta-hands-on" >}})，内测期的长期任务。
- 新增（2026-12-05）：[鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}})，云包场推送与被动执行的同题实测。
- 新增（2026-12-04）：[雷峰网：300 万]({{< relref "/docs/lingguang/sources/media/2026-11-11-leiphone-3-million-tasks" >}})，官方对「帮我管」的描述；[硅谷101：林怿访谈]({{< relref "/docs/lingguang/sources/media/2026-11-12-guigu101-linyi-interview" >}})，林怿的三层提醒；[APPSO]({{< relref "/docs/lingguang/sources/media/2026-10-27-appso-lingguang-2-manages-things" >}})、[OFweek]({{< relref "/docs/lingguang/sources/media/2026-11-11-ofweek-lingguang-hands-on" >}})，持续任务实测；[光锥智能]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}})、[霞光AI实验室]({{< relref "/docs/industry/sources/media/2026-11-04-xiaguang-lingguang-today-alice" >}})，与 Today AI 的主动性对照；[晚点：托管量]({{< relref "/docs/lingguang/sources/media/2026-11-13-latepost-tuoguanliang-metric" >}})、[华尔街见闻]({{< relref "/docs/lingguang/sources/media/2026-11-29-wallstreetcn-lingguang-domestic-pa" >}})、[21世纪经济报道]({{< relref "/docs/lingguang/sources/media/2026-12-02-21jingji-lingguang-vs-muse" >}})，团队用例、「先读再盯后办」与推送调优；[中国テック番犬]({{< relref "/docs/lingguang/sources/media/2026-11-17-ant-lingguang-2-delegation-3-day-retention" >}})，托管停留在提醒阶段的判断。
- 新增（2026-12-14）：[科技新知：灵光小豆同题实测]({{< relref "/docs/lingguang/sources/community/2026-12-12-woshipm-lingguang-xiaodou-test" >}})，与小豆同题的定期检查节奏。
