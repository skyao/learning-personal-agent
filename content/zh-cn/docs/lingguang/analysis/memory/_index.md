---
title: "蚂蚁灵光：记忆与上下文"
linkTitle: "记忆与上下文"
weight: 20
analyzedAt: 2026-12-14
sourcesUntil: 2026-12-12
description: >
  灵光 2.0 的记忆以「一件事」为单位：每个事务是一个持续的线程（内部称 THREAD），保存目标、偏好和进展；CTO 林怿把记忆分为长期偏好、事实、临时事项三类，承认自动总结会「总结过度」。个人数据以授权后的支付宝账单为核心，账单只有扣款流水，实测中出现漏检和误判。用户如何查看、编辑、删除记忆，资料仍没有说明。
---

## 概要

- 官方把「跨会话记忆」列为 2.0 的三项升级之一。实际呈现方式是事务卡片：每件交给灵光的事在「我的生活」（「帮我管」）中生成一张卡片，目标、条件、清单和进展都留在这件事的上下文里。CTO 林怿称，把对话放进持续的 thread 比一次性聊天更容易沉淀事实层记忆。
- 林怿把记忆分为三类：长期偏好、事实、临时事项；难点是何时归类、临时的何时升为长期。他承认「越用越好」很难，自动总结容易「总结过度」，例如把「今天不吃辣」总结成永远不吃辣。
- 个人数据的核心是支付宝账单，另可接邮箱、钉钉、飞书、网盘、米家和手机系统服务。灵光对授权比 Today AI 克制：不在开场索要相册、短信等权限，授权入口要用户自己找。
- 实测中同一事务内的延续性评价较好（宠物病况、行程变更、预算都能沿用）；跨事务的「认识你」评价不一：光锥智能称它「不能记住你是谁」。
- 账单只有扣款流水，看不到签约状态和商品明细：一例自动续费核查一漏一误，一例把出差误判为休闲出游。12-12 的一例实测中灵光自述只覆盖支付宝自动扣款，微信、App Store 等渠道看不到。
- 用户能否查看、修改、删除记忆，断开连接后数据如何处理，截至 2026-12-03 的资料都没有写。

## 以事务为单位的记忆

官方发布稿称，灵光 2.0 的主动能力依靠跨会话记忆、长程任务调度和工具调用的升级（[官方发布]({{< relref "/docs/lingguang/sources/official/2026-10-27-ant-group-lingguang-2-0" >}})）。新眸的说法是，跨会话记忆解决「不用每次从头解释」，历史进展保留在事务上下文里（[新眸]({{< relref "/docs/lingguang/sources/media/2026-10-27-xinmou-lingguang-china-solution" >}})）。App Store 简介写「帮我管」会围绕同一件事统筹安排，「记住你的偏好，让每次沟通都接得上」，计划、清单和记录随进展更新（[App Store 页]({{< relref "/docs/lingguang/sources/official/2026-11-05-app-store-listing" >}})）。

在界面上，2.0 新增「我的生活」tab，每一个事项都会生成一张事务卡片长期跟进（[三哥：1.0 与 2.0]({{< relref "/docs/lingguang/sources/community/2026-10-13-chanpinbiji-1-0-vs-2-0" >}})）；Z Finance 测试时首屏是「帮你盯」，进行中的事务以卡片陈列（[Z Finance]({{< relref "/docs/lingguang/sources/community/2026-11-01-zfinance-lingguang-2-vs-muse" >}})）。三哥认为身份、长期记忆、云端自主规划三项特征灵光都具备，但「不是以显性的方式呈现」，而是体现在任务执行中。

36氪举例：家庭出游时说过「带老人、不赶早班机、酒店离地铁近」，几天后再聊机票和酒店，灵光仍能沿用这些要求（[36氪]({{< relref "/docs/lingguang/sources/media/2026-10-27-36kr-lingguang-2-china-muse" >}})）。这是文章举例，不是实测。

推断：与 Muse、Claude Duet 那种账号级的记忆库相比，灵光资料中的记忆几乎都挂在具体事务上。是否另有跨事务的用户画像，资料没有提到。

## 三类记忆与「总结过度」

林怿在硅谷101 访谈中称记忆「大体可以分三类」：第一类是长期偏好，相对稳定，比如喜欢住某个品牌的酒店；第二类是事实，比如旅行时今天去了三个地方、第四个没去；第三类是临时性事项，比如「今天不吃辣」。难点在于何时归类、临时的事何时升为长期偏好。他认为 Personal Agent 把临时、一次性的对话放到持续的 thread 里，比一次性的聊天机器人更容易沉淀事实层记忆；用户明确设定的目标（如「攒钱买某款车」）也有助于理解后续的查询（[硅谷101：林怿访谈]({{< relref "/docs/lingguang/sources/media/2026-11-12-guigu101-linyi-interview" >}})）。

他同时承认「越用越好」（沉淀执行路径、自动总结 skills）仍然很难，不能随意实施：全自动优化会「总结过度」，把「今天不吃辣」总结成永远不吃辣，噪声很大（[硅谷101：林怿访谈]({{< relref "/docs/lingguang/sources/media/2026-11-12-guigu101-linyi-interview" >}})）。

林怿举的个人例子：连接佳明手表、体脂秤和力量训练应用，数据每天定时回传，灵光据此总结并安排第二天的半马训练；孩子在旅行中每晚向灵光口述旅行日记，之后问礼物建议时，灵光能结合「国庆去日本」的行程建议到现场挑（[硅谷101：林怿访谈]({{< relref "/docs/lingguang/sources/media/2026-11-12-guigu101-linyi-interview" >}})）。这些是负责人的自述。

晚点的报道称新架构让灵光「有更强的记忆，能够主动认识用户、记住事情」，也知道每件事推进到了哪一步（[晚点：托管量]({{< relref "/docs/lingguang/sources/media/2026-11-13-latepost-tuoguanliang-metric" >}})）。

## 接入的个人数据

| 类别 | 内容 | 资料 |
| --- | --- | --- |
| 支付宝 | 账单、会员、出行记录；梳理消费、找被遗忘的自动续费 | [官方发布]({{< relref "/docs/lingguang/sources/official/2026-10-27-ant-group-lingguang-2-0" >}})、[App Store 页]({{< relref "/docs/lingguang/sources/official/2026-11-05-app-store-listing" >}}) |
| 邮箱 | QQ、网易 163 与 126、新浪、搜狐；暂不支持阿里邮箱 | [AI故事计划：实测]({{< relref "/docs/lingguang/sources/media/2026-10-29-aigushijihua-lingguang-2-test" >}}) |
| 办公 | 钉钉群聊与通讯录、文档、日程、审批、考勤；飞书 | [AI故事计划：实测]({{< relref "/docs/lingguang/sources/media/2026-10-29-aigushijihua-lingguang-2-test" >}})、[极客公园]({{< relref "/docs/lingguang/sources/media/2026-10-31-geekpark-lingguang-2-hands-on" >}}) |
| 文件与设备 | 百度网盘、米家设备列表 | [AI沃茨：15 个 App]({{< relref "/docs/lingguang/sources/community/2026-10-27-kaerdeaiwozi-lingguang-15-apps" >}}) |
| 手机系统服务 | 日历、提醒事项、闹钟、健康；位置、文件、短信 | [小朱]({{< relref "/docs/lingguang/sources/community/2026-11-04-aizxiaozhu-lingguang-domestic" >}})、[Z Finance]({{< relref "/docs/lingguang/sources/community/2026-11-01-zfinance-lingguang-2-vs-muse" >}}) |

连接入口在首页右上角，分「应用服务」和「系统服务」两类，支付宝点加号后授权即可（[小朱]({{< relref "/docs/lingguang/sources/community/2026-11-04-aizxiaozhu-lingguang-domestic" >}})）。授权是按需弹出的，不在首次使用时一次性索要（[Z Finance]({{< relref "/docs/lingguang/sources/community/2026-11-01-zfinance-lingguang-2-vs-muse" >}})）。连接方式详见[连接器]({{< relref "/docs/lingguang/analysis/connectors" >}})。

亿邦转述灵光公布的数据：用户请求中，财务与消费场景占 23.83%，健康与习惯占 21.46%（[亿邦]({{< relref "/docs/lingguang/sources/media/2026-11-05-ebrun-lingguang-weekly-tasks" >}})）。未说明统计时段和分类方法。
新一轮资料对授权方式的观察：光锥智能实测中，灵光没有索要设备使用时长、相册等权限，只在「帮我管」右上角列出应用服务与系统服务两类授权；Today AI 则在开场就要日历、短信、本地文件、相册，生成数千字的个人画像（[光锥智能]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}})）。霞光AI实验室称灵光的授权入口要用户进服务列表主动寻找（[霞光AI实验室]({{< relref "/docs/industry/sources/media/2026-11-04-xiaguang-lingguang-today-alice" >}})）。华尔街见闻认为灵光离生活这一侧的上下文最近（支付宝十余年账单、会员、出行记录），工作上下文（Codex、钉钉、飞书）则在别处（[华尔街见闻]({{< relref "/docs/lingguang/sources/media/2026-11-29-wallstreetcn-lingguang-domestic-pa" >}})）。

## 实测中的记忆效果

- AI故事计划让灵光分析支付宝账单；告知打车是工作需要、改签不可避免后，灵光重新分析，结论是一个月大概能省 30 到 50 元。作者称「长对话的记忆力也没什么可挑剔」，但认为这类能力豆包、千问早已够用（[AI故事计划：实测]({{< relref "/docs/lingguang/sources/media/2026-10-29-aigushijihua-lingguang-2-test" >}})）。
- 小朱设置每日预算提醒后，点外卖时灵光记得预算，建议「17元的最稳妥，28.8元的能吃得更饱」（[小朱]({{< relref "/docs/lingguang/sources/community/2026-11-04-aizxiaozhu-lingguang-domestic" >}})）。
- 品玩做双十一宠物囤货时，灵光先复盘历史消费记录，识别出常购品类、淘宝渠道与 88VIP 权益、多宠家庭；养车记账的范围、待办状态和数据缺口都写进项目，保留在「我的生活」中（[品玩]({{< relref "/docs/lingguang/sources/media/2026-10-29-pingwest-super-app-personal-agent" >}})）。
- 光子星球用邮箱授权让灵光找回一封没有备份的邮件，灵光还主动总结了最近一周的邮件（[光子星球]({{< relref "/docs/lingguang/sources/media/2026-10-27-guangzixingqiu-three-life-cases" >}})）。
- APPSO 实测宠物医疗险：设好跟进提醒后再回来，灵光「完整保留了狗狗之前的病况、历史进展和我的偏好」；改行程时只更新变化的部分（[APPSO]({{< relref "/docs/lingguang/sources/media/2026-10-27-appso-lingguang-2-manages-things" >}})）。
- 霞光AI实验室连续调整、删除、重设闹钟，灵光「能够记住每一步的操作过程」（[霞光AI实验室]({{< relref "/docs/industry/sources/media/2026-11-04-xiaguang-lingguang-today-alice" >}})）。
- 光锥智能的评价相反：灵光每个任务完成不错，但「不能记住你是谁」，后续任务还要用户多问一轮；Today AI 有可编辑、可删除的 Living Memory（[光锥智能]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}})）。

鲸选AI 12-04 的同题实测（未写测试日期）让灵光与 Today AI 每天向作者提问以了解用户：灵光问的是喜欢的活动、习惯、吃饭忌口、最近的心情，「几乎没有工作方面的事情」；Today AI 几乎只问工作。作者据此把灵光归为「管家型」（[鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}})）。这说明灵光会主动收集生活侧的偏好，但文中没有写这些回答是否被保存、之后是否影响任务。

两种评价并不矛盾：同一事务内的延续性好，跨事务的用户画像弱，与上文「以事务为单位」的结构一致。

## 账单不等于一个人

极客公园实测中，灵光明确提示「账单只能看到扣款记录，看不到当前的签约状态」（[极客公园]({{< relref "/docs/lingguang/sources/media/2026-10-31-geekpark-lingguang-2-hands-on" >}})）。AI故事计划指出，微信支付、银行卡等其他渠道的开支没有进入支付宝账单分析（[AI故事计划：实测]({{< relref "/docs/lingguang/sources/media/2026-10-29-aigushijihua-lingguang-2-test" >}})）。品玩认为账单「替家人付款、报销和线下消费都可能造成误判」（[品玩]({{< relref "/docs/lingguang/sources/media/2026-10-29-pingwest-super-app-personal-agent" >}})）。

新一轮实测给出了具体的误判：

- 银杏科技记录一位用户让灵光找正在进行的自动续费：实际有两个，灵光也报了两个，但漏掉了正在进行的 MiniMax Coding Plan，又把 8 月已取消的百度文库列为仍在订阅；作者认为灵光读取的主要是历史扣款流水，而不是完整的商户合约状态（[银杏科技]({{< relref "/docs/lingguang/sources/media/2026-11-24-yinxing-lingguang-2-butler" >}})）。
- 光锥智能让灵光做年度出行总结，灵光调用支付宝账单，只查到最近一次外地消费，还把出差误判为休闲出游；Today AI 则翻了短信里的 12306 通知和相册定位（[光锥智能]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}})）。
- OFweek 授权支付宝账单后能读流水，但商家账单缺少商品级明细，无法做精准的品类细分（[OFweek]({{< relref "/docs/lingguang/sources/media/2026-11-11-ofweek-lingguang-hands-on" >}})）。

新实测给出了读取范围：科技新知让灵光查自动续费，灵光读取近一年支付宝自动扣款 374 笔，先区分按次消费与周期订阅，把需要用户确认的项目单列，并说明只覆盖支付宝自动扣款渠道，微信、App Store 等看不到（[科技新知：灵光小豆同题实测]({{< relref "/docs/lingguang/sources/community/2026-12-12-woshipm-lingguang-xiaodou-test" >}})）；新京报 10-29 的记者实测拿到的是近半年账单梳理，剔除转账、红包和购物金后统计真实消费与类目（[新京报：实测]({{< relref "/docs/industry/sources/media/2026-10-29-bjnews-personal-agent-hands-on" >}})）。

## 记忆的查看、修改与删除

资料没有说明用户如何查看、编辑或删除灵光的记忆，也没有说明断开某个连接后已读取的数据如何处理。潜在工作室资料页的内容摘要写有「灵光断开应用不删除记忆」，但正文中这一点说的是 OpenAI Dots，不是灵光（[潜在工作室]({{< relref "/docs/industry/sources/community/2026-11-10-qianzai-answer-to-follow-up" >}})），本页不采用；该问题已记入 `progress.md`。

## 资料缺口

- 记忆的存放形态（是否有独立的记忆列表或用户画像）、查看与编辑入口、删除与遗忘机制。
- 三类记忆的归类规则在产品中如何实现；临时事项如何避免被「总结过度」。
- 断开支付宝、邮箱等授权后，已读取的数据和事务卡片如何处理。
- 记忆是否在 App、网页版之间同步；与支付宝、阿宝等蚂蚁其他产品是否共享。
- 「23.83%」等请求分类数据的统计口径。

## 主要资料

- 官方：[官方发布]({{< relref "/docs/lingguang/sources/official/2026-10-27-ant-group-lingguang-2-0" >}})，跨会话记忆与支付宝账单示例；[App Store 页]({{< relref "/docs/lingguang/sources/official/2026-11-05-app-store-listing" >}})，「帮我管」的说明。
- 媒体：[新眸]({{< relref "/docs/lingguang/sources/media/2026-10-27-xinmou-lingguang-china-solution" >}})，事务上下文；[36氪]({{< relref "/docs/lingguang/sources/media/2026-10-27-36kr-lingguang-2-china-muse" >}})，偏好沿用的例子；[AI故事计划：实测]({{< relref "/docs/lingguang/sources/media/2026-10-29-aigushijihua-lingguang-2-test" >}})、[品玩]({{< relref "/docs/lingguang/sources/media/2026-10-29-pingwest-super-app-personal-agent" >}})，账单分析实测与局限；[极客公园]({{< relref "/docs/lingguang/sources/media/2026-10-31-geekpark-lingguang-2-hands-on" >}})，看不到签约状态；[亿邦]({{< relref "/docs/lingguang/sources/media/2026-11-05-ebrun-lingguang-weekly-tasks" >}})，请求分类占比。
- 社区：[三哥：1.0 与 2.0]({{< relref "/docs/lingguang/sources/community/2026-10-13-chanpinbiji-1-0-vs-2-0" >}})，事务卡片；[小朱]({{< relref "/docs/lingguang/sources/community/2026-11-04-aizxiaozhu-lingguang-domestic" >}})、[Z Finance]({{< relref "/docs/lingguang/sources/community/2026-11-01-zfinance-lingguang-2-vs-muse" >}})，连接入口与预算记忆实测。
- 新增（2026-12-05）：[鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}})，每日提问偏生活的同题实测。
- 新增（2026-12-04）：[硅谷101：林怿访谈]({{< relref "/docs/lingguang/sources/media/2026-11-12-guigu101-linyi-interview" >}})，林怿的三类记忆与总结过度；[晚点：托管量]({{< relref "/docs/lingguang/sources/media/2026-11-13-latepost-tuoguanliang-metric" >}})，新架构的记忆；[APPSO]({{< relref "/docs/lingguang/sources/media/2026-10-27-appso-lingguang-2-manages-things" >}})、[霞光AI实验室]({{< relref "/docs/industry/sources/media/2026-11-04-xiaguang-lingguang-today-alice" >}})，事务内延续的实测；[光锥智能]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}})，授权克制、「不能记住你是谁」与出行误判；[银杏科技]({{< relref "/docs/lingguang/sources/media/2026-11-24-yinxing-lingguang-2-butler" >}})，自动续费一漏一误；[OFweek]({{< relref "/docs/lingguang/sources/media/2026-11-11-ofweek-lingguang-hands-on" >}})，账单缺商品明细；[华尔街见闻]({{< relref "/docs/lingguang/sources/media/2026-11-29-wallstreetcn-lingguang-domestic-pa" >}})，生活侧上下文。
- 新增（2026-12-14）：[科技新知：灵光小豆同题实测]({{< relref "/docs/lingguang/sources/community/2026-12-12-woshipm-lingguang-xiaodou-test" >}})、[新京报：实测]({{< relref "/docs/industry/sources/media/2026-10-29-bjnews-personal-agent-hands-on" >}})，账单读取的时间与渠道范围。
