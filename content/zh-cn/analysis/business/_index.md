---
title: "商业与规模"
linkTitle: "商业与规模"
weight: 110
analyzedAt: 2026-12-06
products: [muse, dots, claude-duet, grok-bot, manus-cue, lingguang, today, gemini-spark, instinct, workbuddy, microsoft-autopilot, poke]
description: >
  截至 2026-12-05 的资料，12 个产品都没有公布付费人数和智能体本身的收入；官方规模数字各用各的单位（设置数、托管量、任务请求、消息量、Bot 数），彼此不能比较。收入方式分成三条：大厂与模型公司把智能体捆进已有订阅或企业许可，Meta、Instinct、灵光押在交易抽佣，Muse、Instinct 的广告说法与实际动作不一。智能体下单在监测网络里份额集中（Muse 约一半），但在商家一侧仍是零头。资本集中在少数创业公司（Instinct 一家占 49 家公司 2026 年前九个月融资的约八成），估值被普遍看作入口期权；已有的规模化收入出现在办公一侧（WorkBuddy），生活助理的生意尚未证明。
---

## 概要

- **没有一家公布智能体本身的付费人数和收入。** 官方给出的规模数字各用各的单位：Muse 是「设置」人数，灵光是托管事项数，WorkBuddy 是任务请求次数，Poke 是消息量，Grok Bot 是组织数和 Bot 数，Dots 只有 ChatGPT 整体的周活和「100 万个 dots」。第三方的下载、日活估算多经转述，口径差别很大。唯一接近收入的数字是 WorkBuddy：据一篇社区文章转引腾讯 11-18 业绩电话会，近 7 天毛收入折算年化超过 5 亿美元。
- **收入方式分三路。** 一路是捆绑：Dots、Claude Duet、Grok Bot、Gemini Spark 的付费档、Autopilot 都不单卖，随宿主订阅或企业许可收费，收入不随任务数增长。一路是交易：Meta 称交易费最终可能超过广告，Instinct 只打算向商家抽佣，灵光团队看好服务分发与交易转化，但三家的费率和开始时间都没有公布。广告是第三路，说法与动作并不一致：Muse 已向广告主测试「看广告后由 Muse 跟进」，Instinct 自称不做广告却上线了被批评像推荐广告的 Selections。
- **智能体下单在监测网络里集中，在商家一侧仍是零头。** Forter 的订单口径和 DataDome 的请求口径都显示 Muse 约占一半，Grok、ChatGPT、Instinct 各占一到两成。但 Uber 称万圣节那周约 3.2 亿笔行程和订单中，经智能体下的只有 4 单行程和约 500 单外卖；Accertify 称智能体订单不足全部购买的 1%。抽佣模式在规模上还没有可抽的基数。
- **单位经济普遍不成立，各方只是对谁来补贴有不同答案。** 各方估算的单用户成本远高于 20 美元的订阅（详见[开放与价格]({{< relref "/analysis/access-pricing" >}})）；极客公园转述一位创业者，每月从每个用户收来的钱只有成本的 1/4。Grok Bot 是唯一由厂商负责人公开承认成本「高得不可持续」并收紧用量的。大厂用既有业务的利润和算力补贴，创业公司用融资补贴，国内小团队已在考虑停掉免费额度。
- **资本高度集中，估值买的是入口。** 据 Dealroom，49 家个人智能体创业公司的年度融资从 2023 年的 8700 万美元增至 2026 年前九个月的 18 亿美元，Instinct 一家占约八成；没有收入的 Instinct 估值 100 亿美元，是年化收入 4 亿至 5 亿美元的 Manus 的两倍半。多位作者把这类估值称作「入口期权」。退出已经出现：Poke 被 Cognition 以低于上一轮的估值收入。
- **大厂做个人智能体，首先是防守。** 多篇分析认为，大厂要算的不只是新产品能赚多少，还有不参与会失去什么：用户的需求可能被别人的智能体接走，搜索广告与推荐位的展示机会会被智能体的比较绕过，平台也会失去用户长任务的真实轨迹。模型公司的直接商业逻辑是让更多人用自己的模型和 Token。
- **能收到钱的场景先出现在办公一侧。** WorkBuddy 的收入、Autopilot 的按量计费、Grok Bot 1.0 转向团队，都在工作场景。多位作者判断 To B 会比生活助理先跑通：企业能算工时，生活琐事的单次价值有限，国内用户的付费意愿也更低。

## 各家做法对照

| 产品 | 规模数据（出处与口径） | 收入方式 | 资本与背景 | 详见 |
| --- | --- | --- | --- | --- |
| Muse | Meta 10-21 财报会：美加超 1000 万人「设置」，约 25% 每天使用；12-01 经 TechCrunch 转述月活超 1000 万；第三方下载、日活估算差异大 | 大部分免费，Power 20、Maximum 100 美元订阅；押在向商家收交易费，费率未公布；广告说法不一，11-24 起测试广告跟进 | Meta 自有业务；10 月约 39% 的投放支出推广 Muse（Sensor Tower） | [Muse：商业与规模]({{< relref "/docs/muse/analysis/business" >}}) |
| Dots | 只有 ChatGPT 周活 12 亿、超 1 亿付费订阅（TechCrunch 转述）；二手转述「100 万个 dots 在运行」 | 订阅捆绑，12-02 起含在 Plus；Enterprise 2027-01-14 起计费；ChatGPT Wallet 进入购物，未提抽佣 | OpenAI；与 Salesforce、微软 Agent 365 合作 | [Dots：商业与规模]({{< relref "/docs/dots/analysis/business" >}}) |
| Claude Duet | 没有用户、邀请或付费数据 | 随 Claude Pro、Max、Ultra，不另收费；美国用户每周推广额度按 API 费率计 | Anthropic；36氪称发布于 IPO 冲刺期 | [Claude Duet 总览]({{< relref "/docs/claude-duet/analysis" >}}) |
| Grok Bot | 官方：「数千家组织」「数百万个 Bot」；第三方日活 9 月初不足 10 万、10 月底超 60 万（财联社转述） | 随 X、Cursor、SuperGrok 订阅，超额按量；Team Bots 与 Enterprise 功能 | SpaceX 收购 Cursor 后的产品；Musk 11-01 称成本相对收入「高得不可持续」 | [Grok Bot：商业与规模]({{< relref "/docs/grok-bot/analysis/business" >}}) |
| Manus Cue | 只有商店指标：Google Play 下载 11-27 超 10 万 | 会员档加单独出售的电话号码、Cloud Computer；抢先体验期免费 | Manus 被 Meta 收购遭叫停后恢复独立；据报道 Manus 年化收入 4 亿至 5 亿美元、估值约 40 亿美元 | [Manus Cue：商业与规模]({{< relref "/docs/manus-cue/analysis/business" >}}) |
| 灵光 | 官方经媒体：11-11 累计托管超 300 万项；「用户超 2000 万」为灵光系列累计 | 免费，收费方向未定（会员费或抽佣） | 蚂蚁内部「尝试的逻辑」，与阿宝定位重叠 | [灵光：商业与规模]({{< relref "/docs/lingguang/analysis/business" >}}) |
| Today | 没有用户数；团队称留存是创始人做过的产品中最好的 | 国内免费、全球版 Pro 20 美元起；团队称商业模式「没有想清楚」 | 10-21 宣布超 2 亿美元融资（首轮或累计说法不一），投资方含腾讯、蚂蚁、IDG、红杉中国 | [Today：商业与规模]({{< relref "/docs/today/analysis/business" >}}) |
| Gemini Spark | 官方只说免费开放面向「数亿用户」（可用人数）；Enterpret 统计发帖用户 2,960 人 | Task 免费，付费档随 Google AI 套餐；接入 Google Pay、AP2，没有佣金说明 | Google | [Gemini Spark 总览]({{< relref "/docs/gemini-spark/analysis" >}}) |
| Instinct | 创始人自述年化交易额近 10 亿美元；第三方购物份额约一成 | 免费，不做订阅、不做广告，计划向商家抽佣；Sacra 记录尚无收入 | 14 人团队，五个月四轮融资至 100 亿美元估值 | [Instinct：商业与规模]({{< relref "/docs/instinct/analysis/business" >}}) |
| WorkBuddy | 腾讯口径经转述：累计 90 亿次任务请求；日活超 1000 万、近 7 天毛收入年化超 5 亿美元（一篇社区文章转引财报会） | 积分订阅加企业版；并入 Buddy One 会员 | 腾讯办公生态的入口；腾讯称尚未给团队定收入目标 | [WorkBuddy：商业与规模]({{< relref "/docs/workbuddy/analysis/business" >}}) |
| Microsoft Autopilot | 只有微软内部数字（Scout 桌面版约 5 万周活、「数千名」员工在用） | Microsoft 365 Copilot 许可证之上按 Copilot Credits 计费，每智能体每月固定 100 Credits 加按量 | 微软；Copilot 整体付费席位 7 月超 3000 万 | [Microsoft Autopilot：商业与规模]({{< relref "/docs/microsoft-autopilot/analysis/business" >}}) |
| Poke | 只有消息量：「最近三个月」超 1 亿条，「数十万人」使用 | Free、Pro 19、Ultra 199 美元订阅；创始人称增长优先 | 2026-07 被 Cognition 收入，估值「low nine figures」，低于 4 月的 3 亿美元 | [Poke：商业与规模]({{< relref "/docs/poke/analysis/business" >}}) |

## 规模：各家的单位不同，官方都不报付费

各家官方都在挑对自己有利、又不必披露付费的单位报数：

| 单位 | 谁在用 | 说明 |
| --- | --- | --- |
| 设置人数 | Muse（超 1000 万） | 媒体常写成「1000 万用户」「1000 万下载」，口径不同 |
| 托管事项、执行次数 | 灵光（累计托管超 300 万项、执行超 1100 万次） | 团队把「托管量」定为核心指标 |
| 任务请求次数 | WorkBuddy（累计 90 亿次） | 一次对话还是一次任务未说明 |
| 消息量 | Poke（三个月超 1 亿条） | 没有活跃用户数 |
| 组织数、Bot 数 | Grok Bot（数千家组织、数百万个 Bot） | Bot 数不等于用户数 |
| 智能体数 | Dots（「100 万个 dots 在运行」，二手转述） | 是智能体数量，不是独立用户 |
| 可用人数 | Gemini Spark（面向「数亿用户」） | 能用的人，不是用的人 |

第三方数字集中在 Muse 身上，而且相互出入很大：上线初期的下载有 13 天 250 万、12 天 280 万（同源 Sensor Tower，[Muse 入口与伪命题]({{< relref "/docs/industry/sources/media/2026-10-14-muse-china-false-proposition" >}})、[Z Finance：齐俊元与伪命题]({{< relref "/docs/industry/sources/media/2026-10-21-zfinance-qi-junyuan-today" >}})）、22 天美国超 500 万（中金转引 Sensor Tower，[中金：消费级 AI 的破晓时分]({{< relref "/docs/industry/sources/community/2026-11-04-cicc-personal-agent-outlook" >}})）等多种说法；日活从 Sensor Tower 的约 250 万（[Z Finance：齐俊元与伪命题]({{< relref "/docs/industry/sources/media/2026-10-21-zfinance-qi-junyuan-today" >}})）、一份匿名社群讨论估算的约 300 万（[海外独角兽：PA 社群讨论]({{< relref "/docs/industry/sources/community/2026-10-23-haiwaidujiaoshou-discussion" >}})）到 Similarweb 的单日峰值 1024 万不等（见[Muse：商业与规模]({{< relref "/docs/muse/analysis/business" >}})）。王安江按 Meta 的设置数和「约 25% 每天使用」推算日活约 250 万，并注明是「非官方 DAU」（[王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}})）。

可以对照的参照系来自宿主和国内大厂：ChatGPT 周活跃用户 12 亿（a16z 引用，[欢迎来到 B2A 经济]({{< relref "/docs/industry/sources/community/2026-11-10-a16z-welcome-to-b2a-economy" >}})）；QuestMobile 9 月数据，豆包月活约 4.19 亿、千问约 1.58 亿（[王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}})）；微信「小微」据 11-18 腾讯业绩电话会日互动用户 3,000 万（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）。王安江提醒，小微的口径含轻量使用，与 Muse 推算的日活不完全可比（[王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}})）。

声量不等于规模。Enterpret 对 8-31 至 11-01 的 27.7 万条公开帖子做了统计，作者特别说明「人气不等于偏好」（[12 款个人智能体用户排名]({{< relref "/docs/industry/sources/community/2026-11-03-personal-ai-agents-users-prefer" >}})）。Alpha Flow 转引其后续样本，Muse 与 Grok Bot 合占 54.68% 的声量（[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})）。

## 智能体交易：份额集中，绝对量小

能独立核对的商业数据，主要来自风控和反爬公司对智能体下单的监测：

| 出处 | 口径 | Muse | Grok | ChatGPT | Instinct | 其他 |
| --- | --- | --- | --- | --- | --- | --- |
| Forter（[六款购物智能体排名]({{< relref "/docs/industry/sources/media/2026-11-21-forter-ai-shopping-agents-ranked" >}})，12-05 取文快照） | 近 7 天智能体订单占比 / 90 天平均订单 | 52% / 231 美元 | 18% / 283 美元 | 18% / 234 美元 | 10% / 239 美元 | Google 1% / 117 美元 |
| DataDome（[黑五智能体超人类]({{< relref "/docs/industry/sources/media/2026-12-01-datadome-ai-agents-black-friday-2026" >}})，黑五） | 全部智能体请求 / 购物车与结账请求 | 52.9% / 48.7% | — | 19.4% / 7.2% | 10.4% / 13.4% | Claude 12.7% / 27.2% |

Forter 统计的是智能体亲自下的订单，窄于「AI 引流」和「AI 影响销售额」；各智能体被计入的起始日期不同，增长倍数里含有陆续被检出的因素（[智能体黑五 2026]({{< relref "/docs/industry/sources/media/2026-11-24-forter-agentic-bfcm-2026" >}})）。DataDome 自己也说，请求量「并不能很好地说明谁在进行交易」（[黑五智能体超人类]({{< relref "/docs/industry/sources/media/2026-12-01-datadome-ai-agents-black-friday-2026" >}})）。两家都没有说明「Grok」是否就是 Grok Bot。

增速很快，基数很小：

- 增速：Forter 称网络周（11-26 至 12-01）智能体订单量是 2025 年旺季的 204 倍（[智能体黑五 2026]({{< relref "/docs/industry/sources/media/2026-11-24-forter-agentic-bfcm-2026" >}})）；据 Alpha Flow 转引，Stripe 称 Link 上智能体消费的 7 日均值是 9 月初的 99 倍（[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})）。
- 绝对量：据 TechCrunch 转述 Uber 财报电话会，万圣节那周 Uber 与 Uber Eats 约 3.2 亿笔行程和订单中，经智能体下的只有 4 单行程和 500 单外卖；DoorDash 称迄今只收到几百单（[TechCrunch：Uber 的智能体订单]({{< relref "/docs/industry/sources/media/2026-11-04-techcrunch-uber-agent-orders" >}})）。Shopify 电话会披露 AI 渠道订单同比增至 3.3 倍，但基数仍小（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）。
- 意愿：据 Alpha Flow 转引，McKinsey 6 月调查中只有 14% 的 AI 用户真的通过 AI 买过东西，Salesforce 假日调查中 73% 不愿把支付信息交给个人智能体（[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})）。

Alpha Flow 还提醒，Adobe、Salesforce 报告的 AI 引流增长多是人从 AI 点进网站后自己下单，与智能体代买不是一回事（[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})）。

推断：从这些数字看，Meta、Instinct 押注的交易抽佣，截至 2026-12 还没有可抽的规模。份额领先说明 Muse 在智能体一侧占了位置，不说明它已经形成收入。

## 收入方式：捆绑、交易、广告

### 捆绑在宿主订阅和企业许可里

海外大厂与模型公司的智能体几乎都不单独收费（详见[开放与价格]({{< relref "/analysis/access-pricing" >}})）。小易的拆解指出，订阅里含的产品收入不随任务数增长，用户让它多办一件事，厂商就多一份成本（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）。多略功导给出的平台侧算式是「平均套餐收入 ＞ 平均 AI 能力使用成本」，并认为可以不为智能体单独收费，但它必须给平台带来收入增量，例如推动用户升级套餐：ChatGPT 从 20 美元的 Plus 升到 100 美元的 Pro，同一用户的月收入变为 5 倍（[多略功导：PA 的生意本质]({{< relref "/docs/industry/sources/community/2026-11-08-duolue-business-essence" >}})）。这篇文章写于 11-08，Dots 12-02 已下放到 Plus（见[Dots：商业与规模]({{< relref "/docs/dots/analysis/business" >}})）。

企业一侧的计费更明确：Autopilot 按 Copilot Credits 计量，Grok Bot 用 Team Bots 和 Enterprise 功能收费，WorkBuddy 企业版靠安全、可观测、管理能力收费，Dots Enterprise 2027-01-14 起计费。UC Today 指出，除 Autopilot 外各家都缺客户证据（[UC Today 11-18]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}})）。

### 交易抽佣：方向一致，数字都没有

| 产品 | 交易方向 | 公开的条件 |
| --- | --- | --- |
| Muse | 向商家收交易费，扎克伯格称最终可能超过广告业务 | 费率、由谁支付、开始时间未公布；Shopify 称 Meta 直接结账目前不涉及费用 |
| Instinct | 不做订阅和广告，像 Apple Pay、美国运通那样向成交商家收费 | 抽成比例未定；Sacra 记录尚无收入 |
| 灵光 | 团队看好服务分发和交易转化，林怿个人倾向会员费加抽佣 | 交易没有在灵光内闭环 |
| Dots、Gemini Spark | ChatGPT Wallet、Google Pay 与 AP2 让智能体付款 | 官方没有提抽佣 |

中金测算 2030 年中国个人智能体市场基础情景 5,142 亿元，交易抽佣占 76.2%，订阅只占 16.3%；同时提示佣金模式的规模化取决于智能体对交易的实际贡献及订单归因能力（[中金：消费级 AI 的破晓时分]({{< relref "/docs/industry/sources/community/2026-11-04-cicc-personal-agent-outlook" >}})）。Z Finance 的推演更悲观：每月促成 10 万笔交易、50 万美元佣金，只覆盖约八成基础算力成本（[Z Finance：齐俊元与伪命题]({{< relref "/docs/industry/sources/media/2026-10-21-zfinance-qi-junyuan-today" >}})）。具体深刻认为收入端几条路都窄，消费者难付高月费、电商抽不到高佣、打车与本地生活分成极薄，单靠生活代办难盖住服务成本（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）。

### 广告：说不做的也在试

对话界面没有信息流，具体深刻称智能体带来的是「有限的推荐」，原有的广告模式失效，换来的是更深的意图数据（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）。截至 12 月的资料，Muse 一边有转述称没有广告计划，一边在 11-24 向广告主开放「看广告后由 Muse 跟进」的测试；Instinct 创始人称不做广告，9-29 上线的 Selections 被用户批评像推荐广告；中金转引 OpenAI 官方页面，ChatGPT 已按对话意图在回答下方展示标注的赞助内容（[中金：消费级 AI 的破晓时分]({{< relref "/docs/industry/sources/community/2026-11-04-cicc-personal-agent-outlook" >}})）。各产品细节见[Muse：商业与规模]({{< relref "/docs/muse/analysis/business" >}})、[Instinct：商业与规模]({{< relref "/docs/instinct/analysis/business" >}})。

### 收钱的方式会改变推荐

多位作者指出同一个问题：智能体替用户挑选服务时，收入来源决定它优先推荐谁。小易称各家收法最后都碰到「替用户选服务时，优先推荐谁」（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）；Datawhale 的作者主张「付费只影响"谁有资格进入候选"，不影响"谁被选中"」（[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})）；西奥认为靠订阅收费的产品至少有一条清楚的理由去节省用户的钱，从交易抽佣或由拥有电商、广告体系的平台提供时，「忠于用户」需要更具体的检查（[西奥：旧概念的新赌注]({{< relref "/docs/industry/sources/community/2026-11-08-xiao-old-concept-new-bet" >}})）。Today 研发负责人高策称「收入分成一定会让产品设计更倾向于提高成交率」（[中国版 Muse 有多远]({{< relref "/docs/industry/sources/media/2026-11-01-china-muse-how-far-163" >}})）。李彪则期待按结果付费、未达预期退款（[腾讯科技：PA 这次能成吗]({{< relref "/docs/industry/sources/media/2026-10-26-tencent-tech-can-it-work" >}})）。

## 成本：谁来补贴

单用户成本的各方估算已汇总在[开放与价格]({{< relref "/analysis/access-pricing" >}})的「免费和低价的成本账」一节，这里只补充与商业判断有关的几点：

- **补贴来源不同。** 极客公园转述一位早期创业者：给每个用户配云端虚拟环境，跑一段时间后财务模型崩溃，一个月从每个用户收来的钱只有成本的 1/4；另一位称「按照跑 ARR 的打法，现在根本支持不住」（[极客公园：创业者的机会]({{< relref "/docs/industry/sources/media/2026-11-09-geekpark-startup-chance" >}})）。WishSeen 团队测算单用户每月成本至少 1000 元，理旦创始人称「多一个用户，多一份花费，免费养不起这么多用户」，可能停掉免费额度（[中国版 Muse 有多远]({{< relref "/docs/industry/sources/media/2026-11-01-china-muse-how-far-163" >}})）。大厂则可以在自有生态内消化成本，把亏损视作战略投入（[极客公园：创业者的机会]({{< relref "/docs/industry/sources/media/2026-11-09-geekpark-startup-chance" >}})）。
- **Muse 的成本对照 Meta 的单用户收入。** 据 36氪 一文转述摩根士丹利，Muse 每用户年成本 445 美元，超过 Meta 全球平均每用户年收入约 70 美元，真正商业化最早要到 2027 年底至 2028 年（[Muse 入口与伪命题]({{< relref "/docs/industry/sources/media/2026-10-14-muse-china-false-proposition" >}})）。海外独角兽整理的社群讨论用 Meta Q2 的 ARPP 16.86 美元做了同样的对照（[海外独角兽：PA 社群讨论]({{< relref "/docs/industry/sources/community/2026-10-23-haiwaidujiaoshou-discussion" >}})）。
- **前车之鉴。** Z Finance 引 Inflection Pi 与 Character.AI：Pi 在约 100 万日活时没有形成商业模型，转向企业；Character.AI 2026 年 10 月申请 Chapter 11（[Z Finance：齐俊元与伪命题]({{< relref "/docs/industry/sources/media/2026-10-21-zfinance-qi-junyuan-today" >}})）。
- **毛利低于软件。** 具体深刻引 ICONIQ 调研，AI 产品预期平均毛利 53%，传统软件为 75% 到 81%（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）。
- **主动巡检是成本旋钮。** 36氪称巡检越频繁越像管家，单用户成本越高，竞争变量从模型多聪明转向「养一个活跃用户每月要花多少钱」（[ICT 厂商先赚到钱]({{< relref "/docs/industry/sources/media/2026-10-23-ict-vendors-profit-agent-wave-36kr" >}})）。

Alpha Flow 与王安江都建议用「每次成功交付的完整成本」衡量，即把执行、重试、运行环境和人工处理的成本加起来，除以真正办成的件数（[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})、[王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}})）。截至 2026-12-05 的资料，没有一家厂商公布过这一数字。

## 资本：集中在少数公司，估值买的是入口

| 公司 | 融资与估值（出处） | 收入 |
| --- | --- | --- |
| Instinct | 4 月种子轮至 9-28 C 轮（10 亿美元、估值 100 亿美元），累计约 13.5 亿美元（潮涌AI，[潮涌AI：全球 Top15]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}})）；王安江据 Dealroom 写约 14 亿（[王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}})） | Sacra 记录尚无收入 |
| Manus（Cue 的母公司） | 据报道恢复独立后融资超 5 亿美元（[潮涌AI：全球 Top15]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}})）；AIX财经称估值约 40 亿美元（[AIX财经：共识还是泡沫]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})） | 年化收入 4 亿至 5 亿美元（[AIX财经：共识还是泡沫]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})），潮涌AI 称 2026-06 ARR 4 亿美元（[潮涌AI：全球 Top15]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}})），均为 Manus 整体 |
| Today | 10-21 宣布超 2 亿美元，首轮或累计说法不一 | 未公开 |
| Poke | 2026-04 投后估值 3 亿美元；7 月被 Cognition 收入，估值「low nine figures」 | 未公开，创始人称难以盈利 |

据 Dealroom（王安江转引，[王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}})；硬氪亦引，[硬氪：Agent 电脑硬件]({{< relref "/docs/industry/sources/media/2026-11-11-yingke-agent-computer-hardware" >}})），其跟踪的 49 家个人智能体创业公司，年度融资额 2023 年 8700 万美元、2024 年 2 亿、2025 年 6.2 亿、2026 年前九个月 18 亿；去掉每年融资最多的一家，2023 年到 2026 年只从 5400 万涨到 4.4 亿。也就是说，增长的大头来自 Instinct 一家。未跟踪产品中，Genspark 2026 年年中 ARR 2.5 亿美元、累计融资约 6.5 亿美元（[潮涌AI：全球 Top15]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}})、[王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}})），Town 10 月 B 轮 1.08 亿美元（[十五款个人助理对照]({{< relref "/docs/industry/sources/community/2026-10-03-15-personal-assistants-openassistant" >}})）、据报道寻求 10 亿美元估值（[CNBC：OpenAI 跟进个人智能体]({{< relref "/docs/industry/sources/media/2026-09-30-cnbc-openai-follows-meta" >}})）。

估值怎么定，各方说法相近：

- AIX财经称尚未向用户收费的 Instinct「估值却是它的两倍半」（与 Manus 比），一位前对冲基金投资人称个人智能体没有公认的估值方法（[AIX财经：共识还是泡沫]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})）。
- 潮涌AI：「现在这个价格，买的是品类，不是报表」（[潮涌AI：全球 Top15]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}})）；王安江：「当前的估值定价的是入口期权，而不是已经证明的生意」，投资人押注的是长期个人上下文、用户委托关系和把需求分发给商业服务的能力（[王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}})）。
- Today 创始人齐俊元承认产品成熟度、商业价值与估值热度不匹配（[潮涌AI：全球 Top15]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}})、[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）。

国内投资圈更冷淡。腾讯科技称至少在中国投资圈，个人智能体还不是令人信服的创业逻辑，并记录了朱啸虎称自己不知道个人智能体到底能干什么（[腾讯科技：PA 这次能成吗]({{< relref "/docs/industry/sources/media/2026-10-26-tencent-tech-can-it-work" >}})）；智能涌现采访的投资人对 AI 应用项目态度谨慎（[中国版 Muse 有多远]({{< relref "/docs/industry/sources/media/2026-11-01-china-muse-how-far-163" >}})）。

并购与重组已经发生了三次：Manus 被 Meta 收购遭中国监管叫停后恢复独立，Cursor 被 SpaceX 收购后成为 Grok Bot 的账号与计费体系，Poke 被 Cognition 以低于上一轮的估值收入并开始为 Devin Bots 引流（见[Manus Cue：商业与规模]({{< relref "/docs/manus-cue/analysis/business" >}})、[Grok Bot：商业与规模]({{< relref "/docs/grok-bot/analysis/business" >}})、[Poke：商业与规模]({{< relref "/docs/poke/analysis/business" >}})）。

## 为什么做：防守入口、要任务数据、卖 Token

| 玩家 | 资料中的动机 | 出处 |
| --- | --- | --- |
| 有生态的大厂（Meta、Google、腾讯、阿里、蚂蚁） | 不做，用户需求可能被别人的智能体接走；智能体先比较商品后，平台的搜索广告和推荐位会减少，「既要算新产品能赚多少，也要算不参与会失去什么」 | [AIX财经：共识还是泡沫]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})、[生活有变量：大厂的防守战]({{< relref "/docs/industry/sources/community/2026-10-30-shenghuoyoubianliang-big-tech-defense" >}}) |
| 同上 | 用户在自家应用里跑任务，留下设置、调用、放弃的真实长任务轨迹，是模型与产品迭代的金矿 | [极客公园：创业者的机会]({{< relref "/docs/industry/sources/media/2026-11-09-geekpark-startup-chance" >}}) |
| 模型公司（OpenAI、Anthropic、xAI） | 「让更多用户使用模型和Token」；工作软件多开放接口，从工作场景切入 | [腾讯科技：PA 这次能成吗]({{< relref "/docs/industry/sources/media/2026-10-26-tencent-tech-can-it-work" >}})、[Claude Duet 总览]({{< relref "/docs/claude-duet/analysis" >}}) |
| 创业公司（Instinct、Manus、Today、Poke） | 争一个平台级入口，价值长在个人上下文和委托关系上，而不只是模型能力的分销 | [王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}})、[西奥：旧概念的新赌注]({{< relref "/docs/industry/sources/community/2026-11-08-xiao-old-concept-new-bet" >}}) |

一位投资人对大厂的概括是「跟不了第一，也不能缺席」（[AIX财经：共识还是泡沫]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})）。中金把 Muse、Gemini Spark、Dots 归为平台型，认为它们在流量入口、服务落地、商业化基础、工具调用数据四方面占优；独立型（Instinct、Cue）胜在跨生态整合与利益对齐（[中金：消费级 AI 的破晓时分]({{< relref "/docs/industry/sources/community/2026-11-04-cicc-personal-agent-outlook" >}})）。

大厂做智能体，也会冲击自己的生意。生活有变量指出，智能体帮用户减少操作会压缩原有的展示机会，「做一个新助理，可能同时意味着改变自己已有的生意」（[生活有变量：大厂的防守战]({{< relref "/docs/industry/sources/community/2026-10-30-shenghuoyoubianliang-big-tech-defense" >}})）。平台拒绝外部智能体的理由也在这里：Datawhale、K姐、AGENT2048 都认为，国内平台的收入建立在用户的停留与点击上，代操作会绕过这些付费触点（[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})、[K姐研究社：错位的生意]({{< relref "/docs/industry/sources/community/2026-10-20-kjie-mismatched-business" >}})、[AGENT2048：中国为何安静]({{< relref "/docs/industry/sources/community/2026-10-14-agent2048-china-quiet" >}})）；K姐称 150 多款应用拒绝豆包手机助手是必然（[K姐研究社：错位的生意]({{< relref "/docs/industry/sources/community/2026-10-20-kjie-mismatched-business" >}})）。服务方开不开门的细节见[连接器]({{< relref "/analysis/connectors" >}})。

## 生产型先赚到钱，生活型尚未证明

| 方向 | 资料中的证据 | 判断 |
| --- | --- | --- |
| 工作、团队 | WorkBuddy 年化毛收入超 5 亿美元（转引）；Autopilot、Grok Bot Team Bots、Dots Enterprise 都按企业收费；Grok Bot 1.0 把重心转向团队 | 具体深刻称「生产型PA处于顺风局」（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）；一篇社区文章称目前真正盈利的 AI 应用都是 TOB 的办公 Agent（[AI应用与大模型：三家对比]({{< relref "/docs/industry/sources/community/2026-11-01-aiyingyong-grok-muse-dots" >}})） |
| 生活、购物 | Muse 规模领先，但交易费未开收；Instinct 交易额是自述、无收入；灵光、Today 国内版免费 | 多略功导：「To C 为生活便利买单，To B 为可靠委托买单」（[多略功导：PA 的生意本质]({{< relref "/docs/industry/sources/community/2026-11-08-duolue-business-essence" >}})）；生活有变量：不能用工作助理的标价替大众生活助理证明商业成立（[生活有变量：大厂的防守战]({{< relref "/docs/industry/sources/community/2026-10-30-shenghuoyoubianliang-big-tech-defense" >}})） |

国内付费意愿是另一层约束。K姐认为省下的时间无法折现，最该付费的是公司（[K姐研究社：错位的生意]({{< relref "/docs/industry/sources/community/2026-10-20-kjie-mismatched-business" >}})）；AGENT2048 用一组数字对照中美：中国网上零售额约为美国的 180%，头部软件公司收入合计不到美国的 1%，概括为「买东西 180%，买工具 1%」（[AGENT2048：中国为何安静]({{< relref "/docs/industry/sources/community/2026-10-14-agent2048-china-quiet" >}})）。智能涌现采访的 LinkAI 用开源和个人产品吸引用户，收入来自企业订阅、模型与算力服务和私有化项目（[中国版 Muse 有多远]({{< relref "/docs/industry/sources/media/2026-11-01-china-muse-how-far-163" >}})）。

推断：从各家动作看，海外大厂把智能体放进已有订阅与企业许可、先在工作场景收费，生活场景的收入押在尚未开始的交易费上；国内除 WorkBuddy 外都在免费阶段。截至 2026-12-05 的资料，个人智能体作为生活助理能否独立成立，还没有一家给出证据。

## 资料缺口

- 12 个产品的付费人数和智能体本身的收入；Muse 交易费的费率、对象和开始时间。
- WorkBuddy 日活与年化收入的一手出处（腾讯 11-18 三季报与业绩电话会原文）。
- 「每次成功交付的完整成本」或任何一家的单用户实际服务成本；主动巡检在总成本中的占比。
- 交易监测数据中「Grok」与 Grok Bot、「ChatGPT」与 Dots 的对应关系；Forter、DataDome 以外的智能体交易数据（如 Stripe 的金额）。
- Dealroom 49 家公司名单与统计口径的原文；摩根士丹利 Muse 成本模型的原研报。

## 主要资料

各产品的资料见对应的产品商业与规模页。本页直接引用的 industry 资料：

| 资料 | 用途 |
| --- | --- |
| [六款购物智能体排名]({{< relref "/docs/industry/sources/media/2026-11-21-forter-ai-shopping-agents-ranked" >}}) | Forter 六款智能体订单份额与均单 |
| [智能体黑五 2026]({{< relref "/docs/industry/sources/media/2026-11-24-forter-agentic-bfcm-2026" >}}) | Forter 智能体订单口径、旺季增长 204 倍 |
| [黑五智能体超人类]({{< relref "/docs/industry/sources/media/2026-12-01-datadome-ai-agents-black-friday-2026" >}}) | DataDome 黑五智能体请求与结账份额 |
| [TechCrunch：Uber 的智能体订单]({{< relref "/docs/industry/sources/media/2026-11-04-techcrunch-uber-agent-orders" >}}) | Uber、DoorDash 的智能体订单只有几单到几百单 |
| [Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}}) | Stripe、McKinsey、Salesforce 数据转引；收费方式并存；成功成本指标 |
| [王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}}) | Dealroom 融资数据；入口期权；中美规模参照 |
| [硬氪：Agent 电脑硬件]({{< relref "/docs/industry/sources/media/2026-11-11-yingke-agent-computer-hardware" >}}) | Dealroom 49 家公司 18 亿美元 |
| [潮涌AI：全球 Top15]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}}) | Instinct、Manus、Genspark 等的融资与估值；「买的是品类」 |
| [AIX财经：共识还是泡沫]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}}) | Instinct 与 Manus 估值对比；三类玩家；「跟不了第一，也不能缺席」 |
| [中金：消费级 AI 的破晓时分]({{< relref "/docs/industry/sources/community/2026-11-04-cicc-personal-agent-outlook" >}}) | 中金 2030 年市场测算；平台型与独立型；ChatGPT 广告 |
| [Z Finance：齐俊元与伪命题]({{< relref "/docs/industry/sources/media/2026-10-21-zfinance-qi-junyuan-today" >}}) | Z Finance 抽佣推演、Pi 与 Character.AI 先例 |
| [具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}}) | 生产型与生活型分化；有限推荐；毛利；Shopify 3.3 倍 |
| [极客公园：创业者的机会]({{< relref "/docs/industry/sources/media/2026-11-09-geekpark-startup-chance" >}}) | 收入只有成本的 1/4；大厂争取任务轨迹 |
| [中国版 Muse 有多远]({{< relref "/docs/industry/sources/media/2026-11-01-china-muse-how-far-163" >}}) | 国内创业团队的成本与融资；LinkAI 靠企业收入 |
| [生活有变量：大厂的防守战]({{< relref "/docs/industry/sources/community/2026-10-30-shenghuoyoubianliang-big-tech-defense" >}}) | 大厂的防守账与自我冲击；工作与生活助理的定价 |
| [小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}}) | 订阅收入不随任务增长；优先推荐谁 |
| [多略功导：PA 的生意本质]({{< relref "/docs/industry/sources/community/2026-11-08-duolue-business-essence" >}}) | 平台侧单位经济算式；To C 与 To B |
| [腾讯科技：PA 这次能成吗]({{< relref "/docs/industry/sources/media/2026-10-26-tencent-tech-can-it-work" >}}) | 模型公司卖 Token；按结果付费；国内投资圈的怀疑 |
| [海外独角兽：PA 社群讨论]({{< relref "/docs/industry/sources/community/2026-10-23-haiwaidujiaoshou-discussion" >}}) | Muse 成本与 ARPP 对照；社群估算 |
| [Muse 入口与伪命题]({{< relref "/docs/industry/sources/media/2026-10-14-muse-china-false-proposition" >}}) | 摩根士丹利 Muse 成本与 ARPU |
| [Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}}) | 付费与推荐的边界；平台付费触点被绕过 |
| [西奥：旧概念的新赌注]({{< relref "/docs/industry/sources/community/2026-11-08-xiao-old-concept-new-bet" >}}) | 订阅与抽佣下的「忠于用户」 |
| [ICT 厂商先赚到钱]({{< relref "/docs/industry/sources/media/2026-10-23-ict-vendors-profit-agent-wave-36kr" >}}) | 主动巡检是成本旋钮 |
| [AI应用与大模型：三家对比]({{< relref "/docs/industry/sources/community/2026-11-01-aiyingyong-grok-muse-dots" >}}) | 盈利的 AI 应用都是办公 Agent |
| [12 款个人智能体用户排名]({{< relref "/docs/industry/sources/community/2026-11-03-personal-ai-agents-users-prefer" >}}) | Enterpret 声量统计与「人气不等于偏好」 |
| [欢迎来到 B2A 经济]({{< relref "/docs/industry/sources/community/2026-11-10-a16z-welcome-to-b2a-economy" >}}) | ChatGPT 周活 12 亿 |
| [UC Today 11-18]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}}) | 各家缺客户证据 |
| [K姐研究社：错位的生意]({{< relref "/docs/industry/sources/community/2026-10-20-kjie-mismatched-business" >}}) | 国内付费意愿；平台拒绝的原因 |
| [AGENT2048：中国为何安静]({{< relref "/docs/industry/sources/community/2026-10-14-agent2048-china-quiet" >}}) | 「买东西 180%，买工具 1%」 |
| [十五款个人助理对照]({{< relref "/docs/industry/sources/community/2026-10-03-15-personal-assistants-openassistant" >}}) | Town B 轮 |
| [CNBC：OpenAI 跟进个人智能体]({{< relref "/docs/industry/sources/media/2026-09-30-cnbc-openai-follows-meta" >}}) | Town 寻求的估值 |
