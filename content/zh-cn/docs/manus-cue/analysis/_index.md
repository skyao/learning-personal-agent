---
title: "Manus Cue 资料分析和总结"
linkTitle: "分析总结"
weight: 20
analyzedAt: 2026-12-14
sourcesUntil: 2026-12-13
description: >
  Cue 是 Manus（Butterfly Effect）2026-09-28 随 Manus 2.0 推出的独立应用，给每个个人智能体一套自己的邮箱、电话、钱包和云电脑，以智能体自己的身份替用户办事。分析覆盖截至 2026-12-13 收集的 29 篇 Cue 资料和 23 篇涉及 Cue 的行业资料。
---

## 概要

- Cue 的核心主张是给智能体独立身份：每个智能体有 `@bot.cue.im` 邮箱、电话、钱包和一台云电脑，以自己的名义对外沟通。行业资料普遍称这是同期产品中「最激进」「走得最远」的路线。电话其实分两种：共用的外呼线路不另收费，专用号码按月收费。（[交互渠道](channels/)）
- 智能体在云电脑上运行，关掉应用仍在跑。环境报告有两份，配置不同，还有一位作者称各智能体共用一台电脑。后台命令行任务又快又稳，需要点网页的任务慢且卡。11 月的 Windows 版可以把用户自己的电脑登记为「本地电脑」。（[运行环境](runtime/)、[设备](devices/)）
- 上下文分三层（官方帮助页 12-01）：账号下所有智能体共享的 Memory、每 12 小时在后台更新 Memory 的 Dream、按智能体分别写的 Instructions。官方写明新建智能体不会产生独立记忆空间，与早期实测中群聊与私聊记忆不互通的观察不一致。（[记忆与上下文](memory/)）
- 持续执行靠自动化和智能体自己的邮箱：给它的邮箱发信就能派活，邮件是实测中最顺的一环；实测的客户端只有按时间触发。问题集中在建任务环节，11-25 新增的 Explore 按位置主动提出可以代办的事。（[持续执行](continuous-execution/)）
- 付款每笔批准、不保存支付信息，12 月的钱包帮助页要求为每个智能体单独授权支付方式；其他动作的边界靠指令写，没有系统开关。条款规定用户为智能体的行为负责。Manus 平台曾有经恶意邮件触发的提示注入漏洞，已修复。（[安全](security/)）
- 数据规则沿用 Manus 的通用政策：与 Manus 共用账号、不能只删 Cue，广告共享默认开启。训练退出取决于所在辖区，要发邮件申请，没有设置里的开关。Rank Agents 的编辑在 10-24 撤回推荐。（[隐私](privacy/)）
- 开放方式在 12 月松动：12-11 修改的帮助页写明新用户不凭邀请码也能注册，应用商店介绍 12-12、12-13 删去「获得资格后免费附带 Plus」。帮助中心首次公布价格：Pro 月付 100、年付 1000 美元，Max 月付 200、年付 2000 美元；Plus 客户端标「限时」免费、原价 20 美元/月；号码新购 9.99 美元/月，云电脑单独计费，周额度用完没有重置包可买。App Store 内购列表几乎每个版本都变；12-09 应用改名「Cue: Your Personal AI Agent」。（[开放与价格](access-pricing/)）
- 实测从两份增至八份，但多在发布首日，只有一份一周实测和一份两个月后的实测。结论一致：邮件、后台任务、蹲守能用，网页操作、群聊、外部平台风控是短板；国内账号下电话和钱包走不通。第一个同题基准 PersonalAgentEval（12-03）给 Cue 的任务完全解决率 19.1%，在 10 个案例产品中最低，主动性分项远低于平均。仍没有用户规模数据，只有下载量和商店评分；张涛 12-07 称 Cue「还没有发力」，在打磨留存和传播系数。（[实际效果与可靠性](reliability/)、[商业与规模](business/)）

## 定位

发布文称 Cue 是「一款新的独立应用，用来管理你的个人智能体」，可在手机和桌面上使用，构建在与 Manus 相同的基础设施之上；每个智能体都有自己的电子邮件、电话号码、钱包和电脑（[Manus 2.0 发布文]({{< relref "/docs/manus-cue/sources/official/2026-09-28-introducing-manus-2-0" >}})）。帮助中心称它是「供个人智能体团队使用的独立应用」，也可以只留一个个人助理做跑腿、提醒、调研（[帮助：Manus 2.0 新功能]({{< relref "/docs/manus-cue/sources/official/2026-10-01-help-what-is-new-in-manus-2-0" >}})）。应用商店的定位是线上线下的日常任务助手，从点咖啡、规划旅行到安排一天和辅助学习（[Google Play 介绍]({{< relref "/docs/manus-cue/sources/official/2026-11-04-google-play-listing" >}})）。

Cue 与 Manus 本体既分又合。分开的是应用、域名（cue.im）、技能（[帮助：Skills]({{< relref "/docs/manus-cue/sources/official/2026-10-01-help-skills" >}})）和会员：电话用量计入 Cue 自己的每周额度，不消耗 Manus credits（[帮助：会员定价]({{< relref "/docs/manus-cue/sources/official/2026-10-23-help-membership-pricing" >}})），Cue 会员与 Manus 2.0 会员不通用（[奇点研究社一周实测]({{< relref "/docs/manus-cue/sources/community/2026-10-19-qidianyanjiushe-cue-one-week" >}})）。共用的是账号和数据，删除账号会把两者一起删掉（[RankAgents 评测]({{< relref "/docs/manus-cue/sources/community/2026-11-20-rankagents-cue-review" >}})）。xiangxiang103 的概括是「Cue 负责生活，Manus 本体负责干活」（[xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}})）；奇点研究社的说法是，Manus 主要交回报告、幻灯片或网站，Cue 创建的是「长期存在、有名字的Agent」（[奇点研究社一周实测]({{< relref "/docs/manus-cue/sources/community/2026-10-19-qidianyanjiushe-cue-one-week" >}})）。肖弘把 Manus 比作「卖电脑的生意」，财经涂鸦认为 Cue 把出售计算资源与持续运行时间的路线推向了个人智能体（[财经涂鸦]({{< relref "/docs/manus-cue/sources/media/2026-09-29-caijingtuya-xiaohong-on-cue" >}})）。

张涛在 Founder Park 的对话中称，Cue 原本放在 Manus 里，发布前最后两周才拆成独立产品，因为两者目标用户和场景不同：Manus 继续服务 business 场景，Cue 专注个人生活（[Founder Park：张涛谈 Cue]({{< relref "/docs/manus-cue/sources/media/2026-12-07-founderpark-zhangtao-cue" >}})）。

Cue 是 Manus 被 Meta 收购、交易遭中国监管叫停、恢复独立后推出的第一款新产品，硅星人称它是「一款要和Muse抢用户的产品」（[硅星人]({{< relref "/docs/manus-cue/sources/media/2026-09-29-guixingren-manus-2-cue" >}})）。官方表示这次更新面向海外市场，国内产品正在组队开发（[极果实测]({{< relref "/docs/manus-cue/sources/media/2026-09-30-jiguo-cue-hands-on" >}})）。

第三方资料中与其他跟踪产品的主要差异：

| 对比对象 | 差异 | 资料 |
| --- | --- | --- |
| Meta Muse | Muse 是用用户账号办事的「本人的一个代理人」、一个长期了解用户的主助手；Cue 是「拥有固有身份的智能体团队」，多个固定职责的助手放在前台。发布次日 Muse 打电话仍用用户号码，Cue 有专属号码。念洲实测 Cue 的云电脑配置高于 Muse，可以直接进入 | [xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}})、[硅星人]({{< relref "/docs/manus-cue/sources/media/2026-09-29-guixingren-manus-2-cue" >}})、[Cue 与 Muse 对照]({{< relref "/docs/industry/sources/community/2026-11-27-cue-vs-muse-design-comparison" >}})、[念洲实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-nianzhou-cue-first-test" >}}) |
| Muse、Dots、Gemini Spark | 中金把它们归为依托既有平台的「平台型助手」，Cue 与 Instinct 是「独立型助手」，优势在跨生态与利益对齐，劣势是缺入口、服务成本高；鸿煊把前者归为「接入现有应用生态」路线，Cue 归为「独立身份」路线 | [中金]({{< relref "/docs/industry/sources/community/2026-11-04-cicc-personal-agent-outlook" >}})、[鸿煊]({{< relref "/docs/industry/sources/community/2026-11-06-hongxuan-what-is-new" >}}) |
| Instinct | 都是独立创业产品；Instinct 没有独立应用，只走短信、电话、iMessage、WhatsApp，Cue 是独立应用并给智能体发独立身份 | [AIX财经]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}}) |
| 豆包、WorkBuddy | 奇点研究社在国内账号下用同一条指令对照，Cue 的产出没有显著优于国内产品；千问Go! 借用用户的身份，Cue「给Agent发一张自己的身份证」 | [奇点研究社一周实测]({{< relref "/docs/manus-cue/sources/community/2026-10-19-qidianyanjiushe-cue-one-week" >}}) |
| Microsoft Autopilot | SFEIR 把两者作为智能体身份的两种模型：Autopilot 登记在企业目录、有具名负责人，Cue 是不在任何目录里、没有指定负责人的公开身份 | [智能体身份两种模型]({{< relref "/docs/industry/sources/community/2026-12-11-sfeir-agent-identity-cue" >}}) |

AIX财经称各家对 Personal Agent 定义不一，「肖弘的Cue给出的定义最激进」（[AIX财经]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})）。innovaTopia 把 Cue 与 ChatGPT Wallet、Claude Duet 放在一起，看作「让代理人持有金钱与身份」的潮流（[innovaTopia 试用]({{< relref "/docs/manus-cue/sources/media/2026-11-28-innovatopia-cue-hands-on" >}})）。Muse 替代品对照的选型建议是：想要有自己邮箱、电话和钱包的智能体，选 Cue（[Muse 替代品对照]({{< relref "/docs/industry/sources/media/2026-11-25-meta-muse-alternatives-9-agents" >}})）。

## 时间线

| 日期 | 事件 | 资料 |
| --- | --- | --- |
| 2025-12 | Manus 宣布 ARR 突破 1 亿美元；宣布加入 Meta | [硅星人]({{< relref "/docs/manus-cue/sources/media/2026-09-29-guixingren-manus-2-cue" >}})、[潮涌]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}}) |
| 2026-04 | 收购被中国监管叫停 | [硅星人]({{< relref "/docs/manus-cue/sources/media/2026-09-29-guixingren-manus-2-cue" >}})、[潮涌]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}}) |
| 2026-08-11 至 09 初 | Manus 恢复独立：8-11 宣布（据路透社、CNBC），8 月底老股东回购（奇点研究社），9-01 宣布、9 月初完成数据隔离（硅星人、极果） | [Muse 替代品对照]({{< relref "/docs/industry/sources/media/2026-11-25-meta-muse-alternatives-9-agents" >}})、[奇点研究社一周实测]({{< relref "/docs/manus-cue/sources/community/2026-10-19-qidianyanjiushe-cue-one-week" >}})、[硅星人]({{< relref "/docs/manus-cue/sources/media/2026-09-29-guixingren-manus-2-cue" >}})、[极果实测]({{< relref "/docs/manus-cue/sources/media/2026-09-30-jiguo-cue-hands-on" >}}) |
| 2026-09-08 | Meta 发布 Muse（对照） | [AI新榜]({{< relref "/docs/industry/sources/media/2026-10-12-aixinbang-do-people-need" >}}) |
| 2026-09-28 | 随 Manus 2.0 发布 Cue：网页、桌面、Android，iOS 待审；抢先体验，公共邀请码 MEETCUE；当晚 Manus 称将组建团队开发国内产品 | [Manus 2.0 发布文]({{< relref "/docs/manus-cue/sources/official/2026-09-28-introducing-manus-2-0" >}})、[硅星人]({{< relref "/docs/manus-cue/sources/media/2026-09-29-guixingren-manus-2-cue" >}}) |
| 2026-09-29 | OpenAI 发布 Dots（对照）；xiangxiang103、硅星人、念洲、Simon聊AI、小墨同学发表首日实测；美国号码由 0.99 变为 9.99 美元/月 | [K姐]({{< relref "/docs/industry/sources/community/2026-10-20-kjie-mismatched-business" >}})、[xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}})、[硅星人]({{< relref "/docs/manus-cue/sources/media/2026-09-29-guixingren-manus-2-cue" >}})、[念洲实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-nianzhou-cue-first-test" >}})、[Simon聊AI 教程]({{< relref "/docs/manus-cue/sources/community/2026-09-29-hanzhang-cue-tutorial" >}})、[小墨同学上手指南]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiaomovps-cue-getting-started-guide" >}}) |
| 2026-10-01 | 帮助中心 Manus 2.0 页列出 Cue；Skills 与 Manus 分开；Salt Labs 公布 Manus 平台提示注入漏洞（已修复） | [帮助：Manus 2.0 新功能]({{< relref "/docs/manus-cue/sources/official/2026-10-01-help-what-is-new-in-manus-2-0" >}})、[帮助：Skills]({{< relref "/docs/manus-cue/sources/official/2026-10-01-help-skills" >}})、[Cue 与 Muse 对照]({{< relref "/docs/industry/sources/community/2026-11-27-cue-vs-muse-design-comparison" >}}) |
| 2026-10-08 | 帮助文档：Cue 支持 iMessage、Telegram、LINE、Slack；Manus 据报完成超 5 亿美元融资 | [帮助：多个消息平台]({{< relref "/docs/manus-cue/sources/official/2026-10-08-help-multiple-messaging-platforms" >}})、[潮涌]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}}) |
| 2026-10-19 | 奇点研究社发表国内账号一周实测 | [奇点研究社一周实测]({{< relref "/docs/manus-cue/sources/community/2026-10-19-qidianyanjiushe-cue-one-week" >}}) |
| 2026-10-23 | 帮助文档：电话号码单独订阅，计入 Cue 每周额度 | [帮助：会员定价]({{< relref "/docs/manus-cue/sources/official/2026-10-23-help-membership-pricing" >}}) |
| 2026-10-24 | Rank Agents 编辑因数据规则不清撤回推荐 | [RankAgents 评测]({{< relref "/docs/manus-cue/sources/community/2026-11-20-rankagents-cue-review" >}}) |
| 2026-11-04 | Google Play 介绍删去「Depending on availability」 | [Google Play 介绍]({{< relref "/docs/manus-cue/sources/official/2026-11-04-google-play-listing" >}}) |
| 2026-11-05 | 美国区 App Store 已上架 iOS 版，内购列出五国号码、Pro、Max、Cloud Computer | [App Store 介绍]({{< relref "/docs/manus-cue/sources/official/2026-11-05-app-store-listing" >}}) |
| 2026-11-20 | Rank Agents 文档核查：Google Play 下载超 5 万，App Store 评分 4.8 | [RankAgents 评测]({{< relref "/docs/manus-cue/sources/community/2026-11-20-rankagents-cue-review" >}}) |
| 2026-11-25 | 推出 Explore，按位置展示可以代办的本地事项 | [Cue 推出 Explore]({{< relref "/docs/manus-cue/sources/official/2026-11-25-cue-agents-explore-launch" >}}) |
| 2026-11-27 | App Store 内购新增 Plus 20 美元；Windows 版已上线，有日本本地化界面；Google Play 下载超 10 万 | [App Store 介绍]({{< relref "/docs/manus-cue/sources/official/2026-11-05-app-store-listing" >}})、[innovaTopia 试用]({{< relref "/docs/manus-cue/sources/media/2026-11-28-innovatopia-cue-hands-on" >}})、[Cue 与 Muse 对照]({{< relref "/docs/industry/sources/community/2026-11-27-cue-vs-muse-design-comparison" >}}) |
| 2026-12-03 | App Store 内购不再列 Max，Cloud Computer 新增 65 美元，新增香港、泰国号码；MatrAIx PersonalAgentEval 发布，Cue 的 PII 为 19.1% | [个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})、[App Store 介绍]({{< relref "/docs/manus-cue/sources/official/2026-11-05-app-store-listing" >}}) |
| 2026-12-01 | 帮助中心 help.cue.im 的 Memory/Dream/Instructions、消息连接、电话号码、钱包页修改；消息渠道为 Apple Messages、WhatsApp、Telegram、LINE，Slack 不再提供 | [帮助：记忆三层机制]({{< relref "/docs/manus-cue/sources/official/2026-12-01-help-memory-dream-instructions" >}})、[帮助：消息连接]({{< relref "/docs/manus-cue/sources/official/2026-12-01-help-messaging-connections" >}})、[帮助：智能体电话号码]({{< relref "/docs/manus-cue/sources/official/2026-12-01-help-agent-phone-number" >}})、[帮助：钱包与购买]({{< relref "/docs/manus-cue/sources/official/2026-12-01-help-wallet-purchases" >}}) |
| 2026-12-07 | 张涛在 Founder Park 对话中谈 Cue 的拆分与推广节奏 | [Founder Park：张涛谈 Cue]({{< relref "/docs/manus-cue/sources/media/2026-12-07-founderpark-zhangtao-cue" >}}) |
| 2026-12-09 | App Store 应用名由 Cue by Manus 改为「Cue: Your Personal AI Agent」；12-10 版内购不再列 Cloud Computer | [App Store 介绍]({{< relref "/docs/manus-cue/sources/official/2026-11-05-app-store-listing" >}}) |
| 2026-12-10 | Parallel 称 Cue 用其 Places API 做本地研究 | [Parallel：Cue 本地研究]({{< relref "/docs/manus-cue/sources/community/2026-12-10-parallel-cue-places-api" >}}) |
| 2026-12-11 | 帮助页写明新用户不凭邀请码也能注册；公布 Pro、Max 月付与年付价 | [帮助：注册无需邀请码]({{< relref "/docs/manus-cue/sources/official/2026-12-11-help-sign-up-sign-in" >}})、[帮助：邀请码]({{< relref "/docs/manus-cue/sources/official/2026-12-11-help-invitation-code" >}})、[帮助：套餐与价格]({{< relref "/docs/manus-cue/sources/official/2026-12-11-help-plans-prices" >}}) |
| 2026-12-12 至 12-13 | Google Play、App Store 介绍删去「获得资格后免费附带 Plus」，Google Play 同样改名 | [Google Play 介绍]({{< relref "/docs/manus-cue/sources/official/2026-11-04-google-play-listing" >}})、[App Store 介绍]({{< relref "/docs/manus-cue/sources/official/2026-11-05-app-store-listing" >}}) |

## 整体架构

用户在 Cue 应用（网页、macOS、Windows、iOS、Android）里新建一个个智能体，给每个指定职责（[设备](devices/)）。应用像即时通信软件，可以单聊、语音通话、拉群，也可以把智能体接到消息平台（[交互渠道](channels/)）。每个智能体有自己的资料页，指令、文件、自动化按智能体组织（[硅星人]({{< relref "/docs/manus-cue/sources/media/2026-09-29-guixingren-manus-2-cue" >}})、[念洲实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-nianzhou-cue-first-test" >}})）；Memory 则是账号下所有智能体共享的，由 Dream 在后台定期整理（[记忆与上下文](memory/)）。

每个智能体在一台云端 Linux 电脑上运行，用户可以看它操作、必要时接管，关掉应用它继续工作；Windows 版还可以登记用户自己的电脑（[运行环境](runtime/)）。它对外用自己的身份：@bot.cue.im 邮箱、电话（共用外呼线路或专用号码）、钱包；用户自己的 Gmail、日历等通过应用页授权，技能单独配置（[连接器](connectors/)）。它按定时自动化运行，也通过自己的邮箱和电话接收外部信息和派活（[持续执行](continuous-execution/)）。付款每笔需批准，其他审批规则写在指令里（[安全](security/)），数据按 Manus 的通用政策处理（[隐私](privacy/)）。用量按周计算，专用号码和 Cloud Computer 另行收费（[开放与价格](access-pricing/)）。

## 主题分析

| 主题 | 要点 |
| --- | --- |
| [运行环境](runtime/) | 每个智能体一台云电脑（有共用一台的反例），与 Manus 共用基础设施；配置因人而异；后台命令行快而稳、网页操作慢；出口 IP 问题影响注册和验证 |
| [记忆与上下文](memory/) | 账号级共享的 Memory、每 12 小时整理的 Dream、按智能体的 Instructions；与早期实测中群聊与私聊记忆不互通的观察不一致；删除时是否连带 Memory 要自己问清，没有逐条查看的说明 |
| [持续执行](continuous-execution/) | 定时自动化（实测只有时间触发）、邮件派活、关应用继续跑；蹲守有效；建任务时没建、日期错一年；Explore 按位置主动提出事项 |
| [连接器](connectors/) | 应用页可搜索、按应用设权限；技能遵循 SKILL.md、与 Manus 分开；据称可经 Manus API 联系，MCP 未确认；Link 1.1.9 起跨地区可用；本地研究改用 Parallel 的 Places API |
| [交互渠道](channels/) | @bot.cue.im 邮箱，电话分共用外呼与专用号码；应用内单聊、语音通话、群聊，Apple Messages、WhatsApp、Telegram、LINE 四个消息渠道（Slack 已撤下）；扫码与 Explore 入口；群聊实测都要用户介入 |
| [设备](devices/) | 无专用硬件，五个平台客户端，陆续补齐；Windows 版可把用户电脑登记为「本地电脑」，尚无实测 |
| 模型 | —。资料不足：Cue 使用的模型未公开，用户也不能自选，输入会发给第三方 AI 提供商（据 [RankAgents 评测]({{< relref "/docs/manus-cue/sources/community/2026-11-20-rankagents-cue-review" >}})）；Cue 与 Muse 对照称「官方没有公布」（[Cue 与 Muse 对照]({{< relref "/docs/industry/sources/community/2026-11-27-cue-vs-muse-design-comparison" >}})）。Manus 2.0 的 Cascade 是自研的智能体执行框架，未说明底层模型（据 [Muse 替代品对照]({{< relref "/docs/industry/sources/media/2026-11-25-meta-muse-alternatives-9-agents" >}})）；Manus 免费档用较轻量的 Manus 2.0 Lite（[七款智能体套餐对照]({{< relref "/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan" >}})），两者是否用于 Cue，资料没有说明。张涛称 Cue 与 Manus 因场景不同，对模型的选用会不一样，没有说具体模型（[Founder Park：张涛谈 Cue]({{< relref "/docs/manus-cue/sources/media/2026-12-07-founderpark-zhangtao-cue" >}})） |
| [安全](security/) | 付款每笔批准、不存支付信息；其他边界写在指令里；实测会在确认点停下；条款让用户为智能体的行为负责；Manus 平台提示注入漏洞已修复 |
| [隐私](privacy/) | 沿用 Manus 通用政策；共用账号、不能只删 Cue；训练退出按辖区发邮件申请；Memory 账号级共享；广告共享默认开启；沙箱保留 7 或 21 天 |
| [开放与价格](access-pricing/) | 12-11 起新用户不凭邀请码也能注册，商店介绍删去免费附带 Plus；Pro 月付 100、年付 1000，Max 月付 200、年付 2000；号码、云电脑单独计费；内购列表几乎每版都变 |
| [商业与规模](business/) | 无用户与收入数据，Google Play 下载超 10 万；张涛称发布前两周才拆出、尚未发力；「卖电脑的生意」；恢复独立日期三种说法；对标 Muse |
| [实际效果与可靠性](reliability/) | 八份实测多在首日；邮件、后台任务、蹲守能用；说完成不等于完成；国内账号对照无明显优势；PersonalAgentEval PII 19.1%，10 个案例中最低 |

## 发展方向

**Cue 走的是按资源收费的订阅生意：会员档位之外，把智能体的电话号码和云电脑单独出售；产品从 Manus 分出来，做成面向个人生活的独立品牌；12 月起从邀请制的小规模探索转向开放注册，市场放在美国、日本等海外地区。**

以下判断依据截至 2026-12-13 收集的资料，只归纳已经发生的做法指向哪里。

1. **从收费结构看，方向是按资源和用量收费，而不是从交易里抽成。** 帮助中心的价格表按会员档位收费（Pro 月付 100、年付 1000 美元，Max 月付 200、年付 2000 美元），电话号码是单独的订阅（新购 9.99 美元/月），云电脑也单独计费（[帮助：套餐与价格]({{< relref "/docs/manus-cue/sources/official/2026-12-11-help-plans-prices" >}})、[帮助：智能体电话号码]({{< relref "/docs/manus-cue/sources/official/2026-12-01-help-agent-phone-number" >}})）；用量按周计算，用完没有重置包可买，只能等重置或换套餐（[帮助：用量额度]({{< relref "/docs/manus-cue/sources/official/2026-12-11-help-usage-allowance" >}})）。App Store 内购里号码按国家、Cloud Computer 按项列出（[App Store 介绍]({{< relref "/docs/manus-cue/sources/official/2026-11-05-app-store-listing" >}})）。付款一侧，Cue 只负责支付，订单、交付、退款由商家管理，帮助页写明第三方购买的交易对象是商家（[xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}})、[帮助：钱包与购买]({{< relref "/docs/manus-cue/sources/official/2026-12-01-help-wallet-purchases" >}})）；资料里没有 Cue 抽成的官方说法。见[开放与价格](access-pricing/)、[商业与规模](business/)。
2. **从拆分与改名看，方向是做成独立于 Manus 的个人生活品牌。** Cue 有自己的应用、域名、帮助中心（help.cue.im）和会员，Skills 与 Manus 分开，会员不通用（[帮助：Skills]({{< relref "/docs/manus-cue/sources/official/2026-10-01-help-skills" >}})、[奇点研究社一周实测]({{< relref "/docs/manus-cue/sources/community/2026-10-19-qidianyanjiushe-cue-one-week" >}})）；12-09 App Store 应用名由「Cue by Manus」改为「Cue: Your Personal AI Agent」，12-05 起隐私政策和条款链接改到 cue.im（[App Store 介绍]({{< relref "/docs/manus-cue/sources/official/2026-11-05-app-store-listing" >}})）；12 月的消息渠道是 Apple Messages、WhatsApp、Telegram、LINE，Slack 已撤下（[帮助：消息连接]({{< relref "/docs/manus-cue/sources/official/2026-12-01-help-messaging-connections" >}})）。分开得还不彻底：账号和数据仍与 Manus 共用，不能只删 Cue（[RankAgents 评测]({{< relref "/docs/manus-cue/sources/community/2026-11-20-rankagents-cue-review" >}})），隐私联系邮箱仍是 manus.im 域名（[帮助：数据与隐私]({{< relref "/docs/manus-cue/sources/official/2026-11-18-help-data-privacy" >}})）。见[交互渠道](channels/)、[隐私](privacy/)。
3. **从开放节奏看，方向是从小规模探索转向开放获客。** 9-28 发布时凭邀请码抢先体验（[Manus 2.0 发布文]({{< relref "/docs/manus-cue/sources/official/2026-09-28-introducing-manus-2-0" >}})），12-11 修改的帮助页写明新用户不凭邀请码也能注册（[帮助：注册无需邀请码]({{< relref "/docs/manus-cue/sources/official/2026-12-11-help-sign-up-sign-in" >}})、[帮助：邀请码]({{< relref "/docs/manus-cue/sources/official/2026-12-11-help-invitation-code" >}})）；同期帮助中心第一次公布价格表（[帮助：套餐与价格]({{< relref "/docs/manus-cue/sources/official/2026-12-11-help-plans-prices" >}})），两个应用商店的介绍删去了获得资格后免费附带 Plus 的那一句（[Google Play 介绍]({{< relref "/docs/manus-cue/sources/official/2026-11-04-google-play-listing" >}})、[App Store 介绍]({{< relref "/docs/manus-cue/sources/official/2026-11-05-app-store-listing" >}})）。是否意味着新用户不再免费用 Plus，资料没有说明。见[开放与价格](access-pricing/)。
4. **从地区布局看，方向是以海外为主、逐个地区本地化。** 11 月出现日本本地化界面和「探索日本」页，卡片涉及 PayPay、Suica 等本地服务（[innovaTopia 试用]({{< relref "/docs/manus-cue/sources/media/2026-11-28-innovatopia-cue-hands-on" >}})），Cue 进入日本 App Store 效率类排行榜（[Cue 与 Muse 对照]({{< relref "/docs/industry/sources/community/2026-11-27-cue-vs-muse-design-comparison" >}})）；电话号码陆续开出香港、加拿大、新加坡等地（[App Store 介绍]({{< relref "/docs/manus-cue/sources/official/2026-11-05-app-store-listing" >}})），Link 支付自桌面版 1.1.9 起跨地区可用（[帮助：钱包与购买]({{< relref "/docs/manus-cue/sources/official/2026-12-01-help-wallet-purchases" >}})），Explore 按用户所在位置提出可以代办的事（[Cue 推出 Explore]({{< relref "/docs/manus-cue/sources/official/2026-11-25-cue-agents-explore-launch" >}})）。国内账号下电话和钱包走不通（[奇点研究社一周实测]({{< relref "/docs/manus-cue/sources/community/2026-10-19-qidianyanjiushe-cue-one-week" >}})）。见[开放与价格](access-pricing/)、[连接器](connectors/)。
5. **从执行方式看，方向是把高频查询从浏览器挪到结构化数据接口。** 实测中后台命令行任务快而稳，需要点网页的任务慢（[念洲实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-nianzhou-cue-first-test" >}})、[Simon聊AI 教程]({{< relref "/docs/manus-cue/sources/community/2026-09-29-hanzhang-cue-tutorial" >}})）；Parallel 12-10 称 Cue 的本地研究改用它的 Places API，从浏览器逐页查看的几分钟缩短到约 2 秒（[Parallel：Cue 本地研究]({{< relref "/docs/manus-cue/sources/community/2026-12-10-parallel-cue-places-api" >}})，厂商自述）。浏览器操作慢，又要按 Token 计成本，与第 1 条的按用量收费直接相关。见[运行环境](runtime/)、[连接器](connectors/)。

**官方与第三方的说法**（与上面的归纳分开）：

- 肖弘称「我一直觉得Manus挺像是一个卖电脑的生意」；财经涂鸦认为 Cue 把出售计算资源与持续运行时间的路线推向了个人智能体（[财经涂鸦]({{< relref "/docs/manus-cue/sources/media/2026-09-29-caijingtuya-xiaohong-on-cue" >}})）。
- 张涛称 Cue 发布前两周才从 Manus 拆出，Manus 继续服务 business 场景，Cue 专注个人生活、面向海外；Cue「现在还没有发力」，能否大规模推广要看首日、七日、三十日留存和传播系数（[Founder Park：张涛谈 Cue]({{< relref "/docs/manus-cue/sources/media/2026-12-07-founderpark-zhangtao-cue" >}})）。
- 官方在发布当晚表示国内产品正在组队开发（[极果实测]({{< relref "/docs/manus-cue/sources/media/2026-09-30-jiguo-cue-hands-on" >}})、[硅星人]({{< relref "/docs/manus-cue/sources/media/2026-09-29-guixingren-manus-2-cue" >}})）。
- 小易认为 Cue 有钱包、有扫码生成的商家智能体，「离交易抽成更近」（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）；中金认为独立型助手缺少流量入口、服务成本高（[中金]({{< relref "/docs/industry/sources/community/2026-11-04-cicc-personal-agent-outlook" >}})）。

**约束**：

- 效果：第一个同题基准 PersonalAgentEval 给 Cue 的任务完全解决率 19.1%，在 10 个案例产品中最低（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）；首日实测中智能体注册的 Claude 账号 22 分钟后被封，说已安排的任务其实没建（[xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}})）。网页操作慢、平台风控是反复出现的短板。见[实际效果与可靠性](reliability/)。
- 安全：付款之外的审批边界靠在指令里写，没有系统开关（[xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}})、[Simon聊AI 教程]({{< relref "/docs/manus-cue/sources/community/2026-09-29-hanzhang-cue-tutorial" >}})）；钱包帮助页提到权限和限额，但没有给出具体设置（[帮助：钱包与购买]({{< relref "/docs/manus-cue/sources/official/2026-12-01-help-wallet-purchases" >}})）；SFEIR 指出，Cue 的智能体身份不在任何企业目录里，也没有指定负责人（[智能体身份两种模型]({{< relref "/docs/industry/sources/community/2026-12-11-sfeir-agent-identity-cue" >}})）。见[安全](security/)。
- 隐私：Rank Agents 的编辑因数据规则不清、公司两度易主，在 10-24 撤回推荐（[RankAgents 评测]({{< relref "/docs/manus-cue/sources/community/2026-11-20-rankagents-cue-review" >}})）。见[隐私](privacy/)。

**决定方向的未知数**：开放注册后新用户是否需要付费、Plus 的正式价格；用户数、留存与传播系数；会不会从交易中抽成；云电脑两档的区别与是否随会员附带；国内产品的时间表；Cue 使用的模型。

## 资料缺口

- **实测**：同一测试者的复测、数周以上的长期使用；美国本地环境下的电话代接、扫码点单、付款、消息平台实测；用户自己的实测（`exploration/` 为空）。
- **官网与条款原文**：cue.im 首页与常见问题（目前经 xiangxiang103、Rank Agents、Cue 与 Muse 对照转述）；Manus 隐私政策、服务条款原文。
- **开放与定价**：开放注册、不再附带 Plus 的官方公告与新用户实测；Plus 正式价格与赠送期限；各档周额度的正文说明；Cloud Computer 两项的区别。
- **技术**：云电脑规格与持久化、是否每个智能体一台、出口 IP 规则；「本地电脑」功能；使用的模型；连接机制、Manus API 与 MCP。
- **记忆、安全与隐私**：Memory 的查看与导出，账号级共享与早期实测的关系；官方安全说明与钱包限额设置；通话对象的知情与同意；按邮件申请的训练退出如何处理。
- **规模**：用户数、留存与传播系数、收入；Manus 公司数字的一手出处。
