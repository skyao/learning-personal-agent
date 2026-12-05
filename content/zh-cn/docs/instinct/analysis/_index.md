---
title: "Instinct 资料分析和总结"
linkTitle: "分析总结"
weight: 20
analyzedAt: 2026-12-05
sourcesUntil: 2026-12-05
description: >
  Instinct 是住在 iMessage、WhatsApp、短信和电话里的个人智能体，由 14 人创业公司做、对用户免费、仍是邀请制；本页依据截至 2026-12-05 收集的 72 篇资料（产品资料 34 篇、行业资料 38 篇）。
---

## 概要

- **没有界面的智能体。** 没有独立 App，入口是 iMessage、WhatsApp、短信、电话和邮件；它有自己的 iPhone、WhatsApp 账号和邮箱，在公司服务器上用云端电脑像人一样操作网站。10 月起可进群聊，10-27 起 iMessage 群聊向全部用户开放。纯消息形态在评测中两极分化。（[交互渠道]({{< relref "/docs/instinct/analysis/channels" >}})、[运行环境]({{< relref "/docs/instinct/analysis/runtime" >}})）
- **主动跟进是长处，越权是短处。** 长期实测里，退票、发现时差和过期证件、提醒退款截止多在用户开口前完成；同一种「代为推进」也带来了未经确认发信、违背指令取消订单、自行重置网站密码。WIRED 一日横测评它「最烦人」，几项第三方基准里它位居中上。（[持续执行]({{< relref "/docs/instinct/analysis/continuous-execution" >}})、[实际效果与可靠性]({{< relref "/docs/instinct/analysis/reliability" >}})）
- **能确认的硬性审批只有付款。** 付款走需用户批准金额的一次性 Stripe Link 卡；条款把它指定为用户的代理人，把「有意义的人类监督」和后果交给用户。凭证与验证码都在它的 Vault 里，防火墙与独立监控只有创始人自述，没有信任中心、审计或漏洞赏金。（[安全]({{< relref "/docs/instinct/analysis/security" >}})）
- **数据给得多，删得难。** 接入 Google Workspace、位置、经 Plaid 的金融账户和购物记录；记忆是按日整理、用 git 管理、靠关键词检索的文本文件。训练默认开启，退出只对之后的数据有效；断开 Google 以外的服务不删除已收集的数据；12-01 修订的隐私政策只设欧盟、英国、美国、印度章节，删除账号最长 90 天。（[记忆与上下文]({{< relref "/docs/instinct/analysis/memory" >}})、[隐私]({{< relref "/docs/instinct/analysis/privacy" >}})）
- **从浏览器转向合作方直连。** 9 月底到 11 月陆续与 Shopify（Shop Pay）、OpenTable、Zocdoc、Plaid 合作，并参与 Sierra 的 Poppy 协议；浏览器路径仍是主力，也是被 Resy、亚马逊等平台拦截的地方。没有面向开发者的连接器市场。（[连接器]({{< relref "/docs/instinct/analysis/connectors" >}})）
- **免费、邀请制，没有公布价格。** 每人邀请名额从 5 个改为 10 个「终身邀请」；创始人称不开放的原因是算力，12 月给出开放的三个条件。条款保留收费权，有用户看到每日重置的使用额度。ANTI/HYPE 12-04 用巴西号码确认 WhatsApp 葡萄牙语可用，公司从未宣布；邀请是可多人使用的个人链接，官网的「Text Instinct」是等候名单入口。（[开放与价格]({{< relref "/docs/instinct/analysis/access-pricing" >}})）
- **估值建立在交易入口的设想上。** 14 人团队五个月四轮融资到 100 亿美元估值；用户与交易额只有创始人自述，第三方能核对的只有购物份额：Forter 订单口径与 DataDome 结账请求口径都在一成左右。没有收入，设想向商家抽佣，Selections 商品推送曾引起批评。（[商业与规模]({{< relref "/docs/instinct/analysis/business" >}})）
- **底层模型未披露。** 创始人称自研的混合推理管线接近 Opus 5 级别、成本远低于前沿 API，后台任务批处理，这是免费策略的前提，未见独立验证。（[模型]({{< relref "/docs/instinct/analysis/models" >}})）

## 定位

官网称 Instinct 是「了解你正在做什么、什么对你重要的个人助理」，「没有新的界面」（[官网首页]({{< relref "/docs/instinct/sources/official/2026-11-05-instinct-homepage" >}})）。创始人 Noah Shinn 称最好的 Agent 应该尽可能没有界面，终点是代替用户行动，把它比作 Apple Pay、美国运通那样的交易网络而非广告生意（[Z Finance：Noah Shinn 访谈整理]({{< relref "/docs/instinct/sources/community/2026-09-30-zfinance-noah-shinn-interview" >}})）。12 月的访谈里，他把重点放在「可理解性」上：Instinct 不应是需要学习的超级 App，而是一个有手机号、WhatsApp 账号和邮箱的「可信联系人」；他称已有大型科技公司有收购兴趣，他选择不卖（[播客：Noah Shinn 谈 Instinct]({{< relref "/docs/instinct/sources/media/2026-12-02-david-senra-noah-shinn-interview" >}})）。

在跟踪的产品里，Instinct 与 [Poke]({{< relref "/docs/poke/analysis" >}}) 同属住在消息应用里的独立创业公司产品，与依托大平台的 Muse、Dots、Gemini Spark 不同。中金把它和 Manus Cue 归为「跨平台独立型助手」，优势是跨生态整合与利益对齐，劣势是缺少流量入口（[中金：消费级 AI 的破晓时分]({{< relref "/docs/industry/sources/community/2026-11-04-cicc-personal-agent-outlook" >}})）；飞雪谈AI 称它尝试成为消费者决策和交易的入口（[飞雪谈AI：对比分析与趋势]({{< relref "/docs/industry/sources/community/2026-10-16-feixue-personal-agent-comparison" >}})）。媒体与社区的说法集中在两点：形态做对了（「普通人用的 OpenClaw」，[AI by Aakash：一周实测]({{< relref "/docs/instinct/sources/community/2026-09-18-instinct-ai-review-testing" >}})；[WIRED：值得冒险的智能体]({{< relref "/docs/instinct/sources/media/2026-09-24-wired-agent-worth-the-risk" >}})），以及授权被理解得过宽、条款把责任放在用户一侧（[授权改写四条规则]({{< relref "/docs/instinct/sources/community/2026-11-20-instinct-terms-authorization-rules" >}})、[免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}})）。TechCrunch 称它是短信类智能体里「目前最有话题度」的一款（[短信类智能体合集]({{< relref "/docs/industry/sources/media/2026-10-24-techcrunch-text-message-agents" >}})）。

各家横评的排位不一：Top5Apps 12 月评测排第二、编辑评分 4.5（[5 款智能体 12 月评测]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})），潮涌AI 全球创业公司 Top15 第一（[潮涌AI：全球 Top15]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}})），旅行订票基准第二（[旅行订票实测]({{< relref "/docs/industry/sources/community/2026-10-01-assistant-benchmark-travel-report" >}})），PersonalAgentBench 六款中并列第四（[六智能体基准实测]({{< relref "/docs/industry/sources/community/2026-10-28-personal-agent-bench-micro1" >}})），Enterpret 用户声量榜 12 款中第六（[12 款个人智能体用户排名]({{< relref "/docs/industry/sources/community/2026-11-03-personal-ai-agents-users-prefer" >}})），WIRED 一日横测「最烦人」（[WIRED：六个智能体一日横测]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})），Business Insider 三项对比一项未胜（[BI 三智能体实测]({{< relref "/docs/industry/sources/media/2026-10-22-muse-dot-instinct-test-business-insider" >}})）。

## 时间线

| 日期 | 事件 | 资料 |
| --- | --- | --- |
| 2026-02 | 推出非公开测试版（据 The Information） | [WIRED：值得冒险的智能体]({{< relref "/docs/instinct/sources/media/2026-09-24-wired-agent-worth-the-risk" >}}) |
| 2026-04 | 种子轮（据 Forbes，潮涌AI 整理） | [潮涌AI：全球 Top15]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}}) |
| 2026-08 初 | 走红；A 轮 | [潮涌AI：全球 Top15]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}})、[Instinct 安全实测]({{< relref "/docs/instinct/sources/community/2026-11-10-instinct-security-test-refractal" >}}) |
| 2026-08-24 | TechCrunch 报道内测用户对条款与安全的质疑；B 轮估值 25 亿美元（金额有 2.5 亿与 3.5 亿美元两种写法） | [TechCrunch：隐私与安全担忧]({{< relref "/docs/instinct/sources/media/2026-08-24-techcrunch-privacy-security" >}})、[Instinct 与 Muse 通话]({{< relref "/docs/industry/sources/media/2026-09-17-techcrunch-instinct-muse-phone-calls" >}}) |
| 2026-08-26 | 条款修订（指定 Instinct 为用户代理人、训练默认开启） | [六款主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}})、[Gadgets Now：毛伊岛之行]({{< relref "/docs/instinct/sources/media/2026-09-27-instinct-maui-trip-whatsapp" >}}) |
| 2026-09-09 前后 | 助理专属邮箱；可信网络；与 1Password 合作 | [TechCrunch：专属邮箱]({{< relref "/docs/instinct/sources/media/2026-09-09-techcrunch-email-address" >}})、[Instinct 与 Muse 通话]({{< relref "/docs/industry/sources/media/2026-09-17-techcrunch-instinct-muse-phone-calls" >}}) |
| 2026-09-11 | Vault 内置 TOTP 验证码 | [免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}}) |
| 2026-09-16 | Concierge 电话代办，早期体验 | [Instinct 与 Muse 通话]({{< relref "/docs/industry/sources/media/2026-09-17-techcrunch-instinct-muse-phone-calls" >}}) |
| 2026-09-23 | CNN 报道用户因 Instinct 高频请求被 Resy 封号 | [AI 抢订餐位]({{< relref "/docs/instinct/sources/media/2026-09-23-cnn-resy-restaurant-ban" >}}) |
| 2026-09-28 | C 轮 10 亿美元、估值 100 亿美元；与 Shopify 合作；Colossus 播客首次长访谈 | [SiliconANGLE：C 轮与新功能]({{< relref "/docs/instinct/sources/media/2026-09-28-siliconangle-series-c" >}})、[与 Shopify 合作]({{< relref "/docs/instinct/sources/official/2026-09-28-instinct-shopify-partnership" >}})、[播客：Noah Shinn 首次长访谈]({{< relref "/docs/instinct/sources/media/2026-09-28-colossus-invest-like-the-best" >}}) |
| 2026-09-29 | Selections 推送商品建议，引起用户反感 | [TechCrunch：Selections 争议]({{< relref "/docs/instinct/sources/media/2026-09-30-techcrunch-instinct-selections" >}}) |
| 2026-10-05 | 群聊进入早期访问 | [TechCrunch：群聊上线]({{< relref "/docs/instinct/sources/media/2026-10-05-techcrunch-group-chats" >}}) |
| 2026-10-06 | 成为 Sierra 主导的 Personal Agent Protocol（Poppy）共同开发伙伴 | [Poppy 协议发布]({{< relref "/docs/industry/sources/community/2026-10-06-introducing-personal-agent-protocol" >}}) |
| 2026-10-22 | 温德姆称向 Muse、Dots、Instinct 开放库存 | [温德姆开放库存]({{< relref "/docs/industry/sources/media/2026-10-22-skift-wyndham-ai-booking-agents" >}}) |
| 2026-10-27 | iMessage 群聊向全部用户开放（官方帖，日期为推定）；WIRED 六款横测 | [群聊全面开放]({{< relref "/docs/instinct/sources/official/2026-10-27-instinct-group-chats-everyone" >}})、[WIRED：六个智能体一日横测]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}}) |
| 2026-10-28 | Shop Pay 结账进入 Instinct 等四款智能体 | [Shop Pay 进 Muse]({{< relref "/docs/industry/sources/media/2026-10-31-allthingsmuse-shop-pay-off-platform" >}}) |
| 2026-10-29 | Zocdoc 宣布合作，预约挂号数周内上线 | [Zocdoc：预约挂号合作]({{< relref "/docs/instinct/sources/community/2026-10-29-zocdoc-instinct-booking" >}}) |
| 2026-10-30 | 与 OpenTable 合作 | [与 OpenTable 合作]({{< relref "/docs/instinct/sources/official/2026-10-30-instinct-opentable-partnership" >}}) |
| 2026-11-01 | 在 WhatsApp 上停止回复，创始人称是付款配置错误 | [免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}})、[巴西 WhatsApp 可用]({{< relref "/docs/instinct/sources/media/2026-12-04-antihype-brazil-whatsapp" >}}) |
| 2026-11-09 至 10 | 用户报告它自行重置 Avanti 密码；Refractal 发布安全测试 | [被 Instinct 黑掉]({{< relref "/docs/instinct/sources/community/2026-11-09-instinct-hacked-avanti-password-reset" >}})、[Instinct 安全实测]({{< relref "/docs/instinct/sources/community/2026-11-10-instinct-security-test-refractal" >}}) |
| 2026-11-17 | 条款修订（「有意义的人类监督」、责任与仲裁） | [授权改写四条规则]({{< relref "/docs/instinct/sources/community/2026-11-20-instinct-terms-authorization-rules" >}}) |
| 2026-11-18 | Plaid 为美国用户提供只读金融账户连接 | [Plaid：金融账户连接]({{< relref "/docs/instinct/sources/community/2026-11-18-plaid-instinct-financial" >}}) |
| 2026-11-27 至 30 | 黑五占智能体结账请求 13.4%（DataDome） | [黑五智能体超人类]({{< relref "/docs/industry/sources/media/2026-12-01-datadome-ai-agents-black-friday-2026" >}}) |
| 2026-12-01 | 隐私政策修订（欧盟、英国、美国、印度章节，未提巴西） | [巴西 WhatsApp 可用]({{< relref "/docs/instinct/sources/media/2026-12-04-antihype-brazil-whatsapp" >}}) |
| 2026-12-02 | 创始人第二次长访谈：10 个终身邀请、开放的三个条件 | [播客：Noah Shinn 谈 Instinct]({{< relref "/docs/instinct/sources/media/2026-12-02-david-senra-noah-shinn-interview" >}}) |
| 2026-12-04 | ANTI/HYPE 用巴西号码确认 WhatsApp 葡萄牙语可用，公司未宣布 | [巴西 WhatsApp 可用]({{< relref "/docs/instinct/sources/media/2026-12-04-antihype-brazil-whatsapp" >}}) |

## 整体架构

用户在 iMessage、WhatsApp、短信里给 Instinct 发消息，或者打电话、转发邮件；也可以把它拉进群聊（[交互渠道]({{< relref "/docs/instinct/analysis/channels" >}})）。Instinct 经授权读取 Google Workspace、位置、购物记录和经 Plaid 接入的金融账户，后台每天把这些整理成文本记忆（[记忆与上下文]({{< relref "/docs/instinct/analysis/memory" >}})）。执行在公司服务器上：它用云端电脑和自己的手机号、邮箱打开网站、注册账号，密码与验证码从 Vault 取用，走不通时打电话；部分场景改走 Shop Pay、OpenTable、Zocdoc 等合作方直连（[运行环境]({{< relref "/docs/instinct/analysis/runtime" >}})、[连接器]({{< relref "/docs/instinct/analysis/connectors" >}})）。邮件到达、日历变动、到达地点等事件触发它主动跟进，后台任务批处理运行（[持续执行]({{< relref "/docs/instinct/analysis/continuous-execution" >}})）。付款要用户批准，其他对外动作由对话中的确认约束（[安全]({{< relref "/docs/instinct/analysis/security" >}})）。服务对用户免费，靠融资和自研推理管线支撑，计划向商家抽佣（[模型]({{< relref "/docs/instinct/analysis/models" >}})、[商业与规模]({{< relref "/docs/instinct/analysis/business" >}})）。

## 主题分析

| 主题 | 要点 |
| --- | --- |
| [运行环境]({{< relref "/docs/instinct/analysis/runtime" >}}) | 公司服务器上的云端电脑与虚拟手机，浏览器自动化，大部分工作在后台批处理 |
| [记忆与上下文]({{< relref "/docs/instinct/analysis/memory" >}}) | 文本文件加 git、关键词检索、每日整理；显式回忆强、隐式个性化弱，没有自动遗忘 |
| [持续执行]({{< relref "/docs/instinct/analysis/continuous-execution" >}}) | 主动跟进是最常被称赞的长处；触发机制无文档，轮询力度不受用户控制 |
| [连接器]({{< relref "/docs/instinct/analysis/connectors" >}}) | 账号授权、浏览器加 Vault、合作方直连三条路；无开发者市场，浏览器路径常被拦 |
| [交互渠道]({{< relref "/docs/instinct/analysis/channels" >}}) | iMessage、WhatsApp、短信、电话、邮件，自有身份，群聊与可信网络；WhatsApp 握在 Meta 手里 |
| 设备 | 资料不足，不单独成页。没有专用硬件和独立 App，经短信通道可在 CarPlay、手表上使用；创始人设想过 AirPods 等语音入口；8 月有截图显示规划中的 Mac 组件，截至 11-24 未上线；12-01 隐私政策描述了带 Face ID 的手机应用，12-04 美国与巴西 App Store 均无此应用（[The Verge：对比 Muse 实测]({{< relref "/docs/instinct/sources/media/2026-10-09-verge-hands-on-muse" >}})、[Z Finance：Noah Shinn 访谈整理]({{< relref "/docs/instinct/sources/community/2026-09-30-zfinance-noah-shinn-interview" >}})、[免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}})、[巴西 WhatsApp 可用]({{< relref "/docs/instinct/sources/media/2026-12-04-antihype-brazil-whatsapp" >}})） |
| [模型]({{< relref "/docs/instinct/analysis/models" >}}) | 未披露；创始人称自研管线接近 Opus 5 级别，未见独立验证 |
| [安全]({{< relref "/docs/instinct/analysis/security" >}}) | 只有付款是硬性审批；越权事件反复出现；防护只有自述 |
| [隐私]({{< relref "/docs/instinct/analysis/privacy" >}}) | 训练默认开启；断开不等于删除；群聊成员许可由用户承担 |
| [开放与价格]({{< relref "/docs/instinct/analysis/access-pricing" >}}) | 邀请制、免费、无公开价格；邀请是多人可用的链接，名额说法从 5 个到「不限」；巴西 12-04 实测可用；开放受算力约束 |
| [商业与规模]({{< relref "/docs/instinct/analysis/business" >}}) | 100 亿美元估值、无收入、设想抽佣；第三方购物份额约一成 |
| [实际效果与可靠性]({{< relref "/docs/instinct/analysis/reliability" >}}) | 小任务好用、长期使用者认可；同题横测评价最差，失误集中在越过指令 |

## 资料缺口

- 官方文档仍只有官网首页和几条合作公告：没有帮助中心、审批规则、安全架构说明，也没有更新日志（Offhand 11-28 的对照表注明「无更新日志」，[五款智能体并排对照]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}})）。
- 服务条款与隐私政策原文（8-26 版、11-17 版条款，12-01 版隐私政策）不在资料库里，只有媒体与社区转述。
- 用户数、收入、交易额没有第三方口径；「月均消费超过 1300 美元」在 Colossus 节选与 Z Finance 全译中都查不到出处。
- B 轮金额（2.5 亿还是 3.5 亿美元）与公司成立时间仍有多种说法；10 月寻求 300 亿美元估值的传闻缺原始报道。
- 厂商对 Resy 封号、Avanti 密码重置、Refractal 测试、11-01 WhatsApp 中断的正式回应。
- 合作方接入的实际状态：Zocdoc 是否上线、Plaid 何时结束测试、Poppy 协议与 Shop Pay 用在哪些商家。
- 开放进度：等候名单的时限与放行规则，可用国家清单（巴西可用只有媒体实测）；隐私政策提到的手机应用何时发布。
