---
title: "WorkBuddy：商业与规模"
linkTitle: "商业与规模"
weight: 110
analyzedAt: 2026-12-05
sourcesUntil: 2026-12-05
description: >
  WorkBuddy 的规模数据都来自媒体与社区转述的腾讯口径：累计 90 亿次任务请求、Token 消耗增长 50 倍、企业版覆盖 500 强的一半；据一篇社区文章转引腾讯 11-18 三季报与业绩电话会，日活超 1000 万、近 7 天毛收入折算年化超 5 亿美元。商业上是积分订阅加企业版，10 月 29 日发布的 Buddy One 把它变成腾讯办公产品共用的 Agent 底座；腾讯称尚未给团队定收入目标。
---

## 概要

- 规模数据都是腾讯口径、经媒体转述：累计 90 亿次任务请求（《中国新闻周刊》、全天候科技），Token 消耗较上线初期增长 50 倍，企业版落地 50 多个行业、覆盖中国企业 500 强的 50%（全天候科技）。
- 日活与收入只有一处转引：据具体深刻 12-04 转引腾讯 2026-11-18 三季报与业绩电话会，日活已超 1000 万，三季度收入达上季度 5 倍以上，近 7 天毛收入折算年化超过 5 亿美元，其中有相当比例是企业付费；资料库中没有腾讯财报原文，付费人数仍没有。
- 腾讯集团高级执行副总裁汤道生称尚未给 WorkBuddy 团队定明确的收入目标；企业版靠安全、可观测、管理能力收费。
- 自家模型的用量数字：据 IT之家转述官方公告，Hy4 flash 接入两周完成超 4.8 亿个用户任务，峰值每秒处理超 16 亿 Token。
- 收入来源是个人版订阅与加量包、企业版；积分与 WorkBuddy Code 共享（详见[开放与价格]({{< relref "/docs/workbuddy/analysis/access-pricing" >}})）。
- 10 月 29 日的腾讯全球数字生态大会发布 Buddy One：会议、文档、ima、网盘账号与积分打通，并将调用 WorkBuddy 的 Agent 底座；VIP 连续包月 700 元，与旗舰版此前同价。
- 6 月起向团队和企业扩展：Teams 协作、企业智能体、企业自建技能市场；10 月 14 日与企业微信深度融合。
- 竞争对手是字节（飞书与豆包工作）、阿里（千问办公）、钉钉；横评中豆包工作综合得分高于 WorkBuddy。第三方把它看作腾讯在办公入口上的布局，早于海外 9 月的一批 Personal Agent 发布。

## 规模：一个口径不明的数字

《中国新闻周刊》写道：「据腾讯官方数据，WorkBuddy 上线以来已累计完成了 90 亿次任务请求」（[中国新闻周刊]({{< relref "/docs/industry/sources/media/2026-11-08-china-newsweek-personal-agents" >}})）。数字没有统计截止日期；「任务请求」的定义不明，不能换算成用户数或活跃度。同文举了一个用户案例：长沙一家包子铺的老板用 WorkBuddy 自动整理群接龙、生成订单日历，包子日销量从 300 个涨到 800 个（[中国新闻周刊]({{< relref "/docs/industry/sources/media/2026-11-08-china-newsweek-personal-agents" >}})），属个案叙述。

全天候科技 10 月 30 日的报道给出更多腾讯口径的数字：自 3 月上线以来累计完成 90 亿次用户任务请求，Token 消耗较上线初期增长 50 倍；企业版已落地 50 多个行业，覆盖中国企业 500 强中的 50%、企业 100 强中的 60%；开放平台汇聚超过 5 万家伙伴及开发者，上架 Skills 超过 20 万个（[全天候科技]({{< relref "/docs/workbuddy/sources/media/2026-10-30-quantianhoukeji-buddy-one-integration" >}})）。文中没有注明这些数字的来源与统计截止日期，「90 亿次」与《中国新闻周刊》的数字一致，可能同出腾讯的发布口径。

同文的企业案例（[全天候科技]({{< relref "/docs/workbuddy/sources/media/2026-10-30-quantianhoukeji-buddy-one-integration" >}})）：

| 企业 | 数据 |
| --- | --- |
| 新华三 | 员工每天与 WorkBuddy 对话达 130 万次，管理团队据使用情况调整 Token 分配与激励 |
| 中顺洁柔 | 截至 10 月 10 日开通账号接近 1,300 个；为 WorkBuddy 建了独立数据环境，未开放核心数据库 |
| 苏宁易购 | 通过可观测中心分析任务轨迹、调整配置，Token 消耗降低 10% |

11 月 30 日，IT之家转述的官方公告称混元 Hy4 flash 接入 WorkBuddy 两周以来累计完成超 4.8 亿个用户任务，单日 Token 调用量较上线首日增长约 5 成，峰值每秒处理超 16 亿 Token（[IT之家：Hy4 flash 限免延期]({{< relref "/docs/workbuddy/sources/media/2026-11-30-ithome-hy4-flash-free-extension" >}})）。这是限免期内的模型用量，同样没有用户数。

爱范儿称企业微信加 WorkBuddy 是「服务用户最多的协同办公平台」加「国内用户最多的办公智能体」（[爱范儿企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-ifanr-appso-wecom-hands-on" >}})），没有给出数字。

日活与收入只见于一篇社区文章的转引。具体深刻 12-04 写道，2026-11-18「腾讯三季报披露其日活已超1,000万」，同日业绩电话会披露其三季度收入达上季度 5 倍以上、近 7 天毛收入折算年化超过 5 亿美金，作者补充「这其中也有相当比例的企业付费」，参考资料列腾讯《2026年第三季度业绩公告及业绩电话会纪要》（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）。资料库没有收录腾讯财报或电话会原文，日活的统计口径（是否含企业版、企业微信内的调用）和收入的计算口径无法核对；付费人数仍没有。作者把 WorkBuddy 当作「生产型PA处于顺风局」的例证：好验证的任务靠模型直接交付，需要外部数据和专业软件的环节有清晰合作基础（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）。

推断：若转引属实，积分订阅与企业版在 2026 年第三季度已有可观收入；这与汤道生 10 月称尚未给团队提出明确收入目标的说法不冲突，后者说的是对团队的要求。本页 12-04 版写的「资料中没有日活和收入」，因这篇 12-04 的文章而改变。

阿言er 也提醒，发布日期先后「不能单凭这些日期证明哪一家用户最多、增长最快」（[阿言er 长文]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})）。

## 商业模式：积分订阅与打包会员

- **个人订阅**：体验版免费，标准、高级、旗舰三档付费，另售加量包（[帮助：价格]({{< relref "/docs/workbuddy/sources/official/2026-09-24-help-pricing" >}})）。
- **企业版**：单独计费，据全天候科技企业旗舰版 198 元/人/月、企业专享版 316 元/人/月，变现靠安全、可观测、管理能力（[全天候科技]({{< relref "/docs/workbuddy/sources/media/2026-10-30-quantianhoukeji-buddy-one-integration" >}})）；据数智奔流转述官方直播，管理后台可统一采买、分配名额、调配额度（[帮助：积分]({{< relref "/docs/workbuddy/sources/official/2026-10-09-help-credits" >}})、[数智奔流企业微信实测]({{< relref "/docs/workbuddy/sources/community/2026-10-19-shuzhibenliu-wecom-hands-on" >}})）。
- **捆绑**：与 WorkBuddy Code 共享积分，「无需分别订阅」（[帮助：价格]({{< relref "/docs/workbuddy/sources/official/2026-09-24-help-pricing" >}})）；Buddy One VIP 让 WorkBuddy、腾讯文档、ima、腾讯网盘共享积分与 1TB 存储（[帮助：Buddy One 权益]({{< relref "/docs/workbuddy/sources/official/2026-10-28-help-buddy-one-benefits" >}})）。
- **开发者**：腾讯云开发者账号运营「TVP • WorkBuddy 有方」专栏，约请行业用户写实践文章，例如喻继鹏的 ERP 成本方案（[喻继鹏：ERP 成本还原实战]({{< relref "/docs/workbuddy/sources/community/2026-11-30-yujipeng-erp-cost-workflow" >}})）；DPE 数字样机等第三方以插件形态接入（[掘金：DPE 数字样机实测]({{< relref "/docs/workbuddy/sources/community/2026-12-03-juejin-dpe-digital-twin" >}})）。SkillHub 负责技能上架分发，7 月上线的 SkillPay 把技能调用与支付打通，可以做按次收费的技能（[全天候科技]({{< relref "/docs/workbuddy/sources/media/2026-10-30-quantianhoukeji-buddy-one-integration" >}})）。
- **获客与留存**：日志中有成长计划（「领取 Buddy 赚积分」）、邀请入口、夜间折扣（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。

汤道生对全天候科技表示，腾讯尚未对 WorkBuddy 团队提出明确的收入目标，更多从支撑产品和服务发展的角度考虑商业化（[全天候科技]({{< relref "/docs/workbuddy/sources/media/2026-10-30-quantianhoukeji-buddy-one-integration" >}})）。全天候科技认为，积分计价把模型成本传给用户，腾讯仍需证明任务执行与企业服务能支撑独立收费（[全天候科技]({{< relref "/docs/workbuddy/sources/media/2026-10-30-quantianhoukeji-buddy-one-integration" >}})）。成本结构与单位经济资料没有涉及。从模型排队问题看（见[模型]({{< relref "/docs/workbuddy/analysis/models" >}})），算力供给是约束之一。

## 战略：腾讯办公生态的入口

官方简介称 WorkBuddy 是腾讯出品的「全场景 AI 工作台」，「完美连接腾讯办公生态」（[帮助：简介]({{< relref "/docs/workbuddy/sources/official/2026-09-24-help-overview" >}})）。更新日志中出现的腾讯产品包括腾讯文档、乐享、ima、元宝搜索、腾讯会议、企业微信、微信支付、混元模型和腾讯云 Token Plan（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。腾讯官网面向国际用户的文章则强调把 AI 带进用户已经在用的 Word、Excel、PowerPoint、腾讯文档、Notion，而不是困在自己的标签页里（[腾讯官网文章]({{< relref "/docs/workbuddy/sources/official/2026-10-12-tencent-six-apps" >}})）。

2026-10-29 的腾讯全球数字生态大会上，腾讯发布跨应用的 Buddy One：腾讯会议、腾讯文档、ima、腾讯网盘的账号、资料检索与积分打通，文档、网盘、ima 将在各自应用中调用 WorkBuddy 的 Agent 底座（Harness 能力），网盘为不同应用和 Agent 提供统一存储（[全天候科技]({{< relref "/docs/workbuddy/sources/media/2026-10-30-quantianhoukeji-buddy-one-integration" >}})）。汤道生称办公协作方式会「完全重新再设计」，并假设如果用户习惯在 WorkBuddy 里完成会议工作，腾讯可能重新考虑是否维护独立的会议客户端，同时说明这只是假设（[全天候科技]({{< relref "/docs/workbuddy/sources/media/2026-10-30-quantianhoukeji-buddy-one-integration" >}})）。全天候科技把腾讯的布局概括为个人工作台、企业「智能中枢」、开发者生态三层，并指出三层发展不同步，企业核心业务系统仍受数据与权限边界限制（[全天候科技]({{< relref "/docs/workbuddy/sources/media/2026-10-30-quantianhoukeji-buddy-one-integration" >}})）。

向团队和企业扩展的节点（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）：5.0.0（06-03）Teams 团队协作（项目、成员、计划看板、资产库）；5.3.3（07-21）企业智能体、企业旗舰版网盘扩容；5.0.0 企业自建 Skill 与插件市场；5.5.0 行业 Buddy 应用；5.7.0 开发者可分享专家、应用、技能。10 月 14 日与企业微信深度融合，数智奔流称腾讯希望把它从聊天工具推向「数字同事」（[数智奔流企业微信实测]({{< relref "/docs/workbuddy/sources/community/2026-10-19-shuzhibenliu-wecom-hands-on" >}})）。

推断：从产品线看，腾讯把 WorkBuddy 当作把自家办公产品串起来的执行层，变现靠订阅和会员捆绑，而不是交易抽佣或广告。微信支付插件和美团助手出现在日志中，但没有资料说明其商业安排。

## 竞争

全天候科技列出的对手是飞书的豆包工作伙伴（团队订阅 198 元/席）和钉钉（9 月推出四个 AI 商业版本，纳入千问办公权益）（[全天候科技]({{< relref "/docs/workbuddy/sources/media/2026-10-30-quantianhoukeji-buddy-one-integration" >}})）。光锥智能 8 月写道，字节把飞书产品团队并入豆包，阿里把 QoderWork、悟空、MuleRun 合并为「千问办公」，腾讯则把腾讯文档的能力整合进 WorkBuddy、打通人与 AI 在 Office 里协作编辑（[光锥实测]({{< relref "/docs/workbuddy/sources/media/2026-08-07-guangzhui-hands-on" >}})）。同文中，WorkBuddy 负责人刘毅称上半年「暂时跑赢半个身位而已」，作者认为它的成功「不是和能力强相关」，关键是降低新手门槛、养成习惯（[光锥实测]({{< relref "/docs/workbuddy/sources/media/2026-08-07-guangzhui-hands-on" >}})）。11 月沃垠AI 的同模型横评中，豆包工作以 170 比 142 的综合得分领先（[沃垠AI横评豆包工作]({{< relref "/docs/industry/sources/community/2026-11-18-woyinai-workbuddy-vs-doubao" >}})，见[实际效果与可靠性]({{< relref "/docs/workbuddy/analysis/reliability" >}})）。

## 第三方的判断

阿言er 把 WorkBuddy 与阿里千问办公（8 月 3 日公测）并列为中国办公生态入口，称中国厂商已在「争夺文件、通信和日常工作流里的助手位置」，并指出 WorkBuddy 的更新日志最早列有 3 月 4 日正式发布，「不是等海外 9 月的新品牌出来后才突然开始」（[阿言er 长文]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})）。黑咖啡全景解读提到腾讯另有 Handy Bot 在微信内测试，开放时间未公布（[黑咖啡全景解读]({{< relref "/docs/industry/sources/community/2026-11-01-heikafei-personal-agent-panorama" >}})）；它与 WorkBuddy 的关系资料没有说明。

## 资料缺口

- 用户数、付费人数；日活超 1000 万与年化超 5 亿美元的腾讯财报原文和口径（目前只有 [具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}}) 转引）；「90 亿次任务请求」「500 强覆盖 50%」等数字的一手出处、截止日期和定义。
- 企业版客户数；企业版价格的官方出处。
- Handy Bot 与 WorkBuddy 的关系；SkillPay 的分成规则。
- 微信支付、美团助手的分成安排。

## 主要资料

- 官方：[帮助：简介]({{< relref "/docs/workbuddy/sources/official/2026-09-24-help-overview" >}})（定位）、[帮助：价格]({{< relref "/docs/workbuddy/sources/official/2026-09-24-help-pricing" >}})、[帮助：积分]({{< relref "/docs/workbuddy/sources/official/2026-10-09-help-credits" >}})、[帮助：Buddy One 权益]({{< relref "/docs/workbuddy/sources/official/2026-10-28-help-buddy-one-benefits" >}})（收费与打包）、[腾讯官网文章]({{< relref "/docs/workbuddy/sources/official/2026-10-12-tencent-six-apps" >}})（国际版文章）、[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})（团队、企业、生态功能）
- 媒体：[IT之家：Hy4 flash 限免延期]({{< relref "/docs/workbuddy/sources/media/2026-11-30-ithome-hy4-flash-free-extension" >}})（Hy4 flash 用量）、[全天候科技]({{< relref "/docs/workbuddy/sources/media/2026-10-30-quantianhoukeji-buddy-one-integration" >}})（Buddy One、规模口径、企业案例、收入目标、竞争）、[光锥实测]({{< relref "/docs/workbuddy/sources/media/2026-08-07-guangzhui-hands-on" >}})（负责人表态）、[爱范儿企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-ifanr-appso-wecom-hands-on" >}})（企业微信）、[中国新闻周刊]({{< relref "/docs/industry/sources/media/2026-11-08-china-newsweek-personal-agents" >}})（90 亿次、包子铺案例）
- 社区：[阿言er 长文]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})（办公入口）、[黑咖啡全景解读]({{< relref "/docs/industry/sources/community/2026-11-01-heikafei-personal-agent-panorama" >}})（Handy Bot）、[数智奔流企业微信实测]({{< relref "/docs/workbuddy/sources/community/2026-10-19-shuzhibenliu-wecom-hands-on" >}})（企业版、数字同事）、[沃垠AI横评豆包工作]({{< relref "/docs/industry/sources/community/2026-11-18-woyinai-workbuddy-vs-doubao" >}})（与豆包工作横评）、[喻继鹏：ERP 成本还原实战]({{< relref "/docs/workbuddy/sources/community/2026-11-30-yujipeng-erp-cost-workflow" >}})（TVP 专栏约稿）、[掘金：DPE 数字样机实测]({{< relref "/docs/workbuddy/sources/community/2026-12-03-juejin-dpe-digital-twin" >}})（第三方插件）、[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})（转引腾讯三季报日活与收入）
