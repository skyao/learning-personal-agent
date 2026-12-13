---
title: "Meta Muse 资料分析和总结"
linkTitle: "分析总结"
weight: 20
analyzedAt: 2026-12-13
sourcesUntil: 2026-12-12
description: >
  Meta Muse 是独立 App 形态、免费起步、每个用户一台云端虚拟机的消费级个人智能体，主攻生活杂事和购物；本页依据截至 2026-11-28 收集的资料于 2026-11-28 全面重写，2026-12-04、12-05 多次按截至 12-05 收集的资料增量更新，2026-12-13 按截至 12-13 收集的资料再次增量更新（欧盟与 12-10 多地开放、商务连接器、PSIVal 评测等）。
---

## 概要

- **一人一台云端虚拟机，「常驻」的是状态而不是计算。** 智能体框架跑在虚拟机内的容器里，凭证、审批、出站检查 Sentinel 放在容器外；实测中虚拟机空闲几分钟到半小时即被回收，只有一块约 100 GB 的加密用户卷延续。11 月起多了 Chrome 扩展和 Mac 应用两个本地执行面；12-03 前后，用户可以把整台虚拟机切到 Meta 也看不到内部的 Confidential VM，代价是语音、电话、Muse Mail 等暂不可用。环境对用户高度开放，可审计，也让攻击面完全公开。（[运行环境]({{< relref "/docs/muse/analysis/runtime" >}})、[隐私]({{< relref "/docs/muse/analysis/privacy" >}})）
- **记忆是可读可改的文件，接入的个人数据在跟踪产品中最宽。** 记忆由每小时、每晚的后台任务形成，Meta 自家社交数据自动接入；为联系人（包括非用户）维护的人物页是最大争议。遗忘官方自称「尽力而为」，记忆没有关闭开关。（[记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}})、[隐私]({{< relref "/docs/muse/analysis/privacy" >}})）
- **「主动」止于发现、准备、提醒。** 定时与监控任务实测最稳，调度器在虚拟机之外；经连接器的购买、发送等写操作不能预先或批量批准，但用户实测显示，经浏览器的订位一路走到最终按钮前都没有确认（[安全]({{< relref "/docs/muse/analysis/security" >}})）。主动消息缺少免打扰之类的硬控制，11 月出现未经请求的幻觉消息和自主代理越界的案例。（[持续执行]({{< relref "/docs/muse/analysis/continuous-execution" >}})）
- **接入路径多，「宣布」「可用」「有成交」之间差距大。** 目录连接器、自定义连接器、云端浏览器、用户自己的 Chrome 四条路径并存；浏览器路线遭亚马逊、银行、eBay、美联航等封堵。Meta 的应对是 Poppy 协议（11-13 发布 1.0）与沃尔玛 Agent Gateway 这类商家自建通道，以及每个新市场打包上线的本地大品牌连接器（巴西 25 家）。路透社 11 月的节日购物实测在结账时 11 次走进死胡同，零售商对智能体的规则仍各不相同；12-03 男装大码零售商 DXL 经 Commercetools 接入商品目录，也只到美国的商品发现。12 月新市场各带一批本地伙伴（韩国 9 家、台湾 11 家、海湾 11 家），DoorDash、Polestar 等单独上线，12-10 又加 7 个商务连接器（Airtable 在官方页仍标为 Soon）；新市场同样出现本地平台与银行的拦截（新加坡 OCBC、韩国 Coupang 等）。（[连接器]({{< relref "/docs/muse/analysis/connectors" >}})）
- **入口快速扩张，代发消息时身份就是用户本人。** 从 App、网页、WhatsApp 扩展到 Mac、Chrome、实时语音与化身、Muse Mail、美国付费用户的商家电话和 Instagram 私信；手表和眼镜 Beta 已上线，12 月又加上 CarPlay 与 Messenger、Facebook 聊天，覆盖 Meta 的全部消息应用；专用硬件 Muse Charm 12-01 在美国开售，299 美元，12-07 起也可在 meta.com 购买，彭博上手认为它能做的事手机应用大多已能做，WIRED、The Verge 的评测分别给 3/10、5/10（[Muse 进 Messenger]({{< relref "/docs/muse/sources/media/2026-12-09-muse-messenger-facebook" >}})、[Muse 支持 CarPlay]({{< relref "/docs/muse/sources/community/2026-12-08-muse-carplay" >}})、[WIRED Charm 评测]({{< relref "/docs/muse/sources/media/2026-12-10-wired-muse-charm-review" >}})、[Verge实测Charm]({{< relref "/docs/muse/sources/media/2026-12-11-verge-muse-charm-review" >}})）。Bosworth 称 Meta 的硬件今后以 Muse 为中心。代发短信、WhatsApp 时对方无从分辨是 AI，电话的披露规则也未公布。（[交互渠道]({{< relref "/docs/muse/analysis/channels" >}})、[设备]({{< relref "/docs/muse/analysis/devices" >}})）
- **只用 Meta 自研模型，用户不能选。** 发布时是 Muse Spark，10 月推出 Muse Wonder，11 月起推送「用 Wonder 训练的特化模型」；付费档是否直接由 Wonder 运行说法不一。官方评测几乎全是自测，独立基准 ShellBench 中 Wonder Full 位于中游。（[模型]({{< relref "/docs/muse/analysis/models" >}})）
- **门槛最低，开放最快。** 一个 Meta 账户、年满 18 岁即可免费使用，付费档 Power 每月 20 美元、Maximum 每月 100 美元，只按每周令牌额度区分，美元价到 12-11 未变。12-03 时开放 8 个市场；12-07 欧盟整体开放（官方稿未列国家与欧元价），12-10 一天之内韩国、台湾、香港、新西兰、海湾六国、挪威等同时开放，媒体称已在 30 多个国家可用，Meta 没有给出完整名单（[Muse 进入欧盟]({{< relref "/docs/muse/sources/official/2026-12-07-muse-eu-launch" >}})、[海湾与挪威上线]({{< relref "/docs/muse/sources/media/2026-12-10-muse-gulf-norway-launch" >}})、[Muse 海湾六国上线]({{< relref "/docs/muse/sources/media/2026-12-10-muse-gulf-launch-arab-news" >}})）。电话代打、Charm 仍只限美国；新功能多按「美国付费用户先行」分批放开。（[开放与价格]({{< relref "/docs/muse/analysis/access-pricing" >}})）
- **规模与份额领先，单位经济与成交未证实。** 官方数字只有两条：据 Meta 2026-10-21 Q3 财报电话会，美加超过 1000 万人设置了 Muse；12-01 TechCrunch 转述 Meta，月活超过 1000 万。第三方称下载破 2000 万、11 月下旬日活 520 万。12 月两组第三方数字方向相反：摩根士丹利称近 30 天日均下载约 51 万、为上线初期的两倍；Adweek 转述 Sensor Tower 称全球下载约 3500 万，日活周增速已降到不足 1%，约 64% 的下载来自付费渠道（[日均下载 51 万次]({{< relref "/docs/muse/sources/media/2026-12-07-allthingsmuse-morgan-stanley-downloads" >}})、[Adweek：Muse 增长停滞]({{< relref "/docs/muse/sources/media/2026-12-11-adweek-muse-growth-stalled" >}})）。黑五前后 Forter、Accertify、DataDome 都称 Muse 占智能体订单或请求的一半到七成，而智能体订单不足全部购买的 1%。收入押在向商家收交易费上，费率与开始时间未公布，第三方估算的单用户成本多高于订阅价；12-10 起 Meta 在面向商家的 Meta One 专业订阅里测试 Muse，是第一条面向商家的订阅路线（[Muse 新增商业集成]({{< relref "/docs/muse/sources/media/2026-12-10-muse-adobe-hubspot-integrations" >}})）。（[商业与规模]({{< relref "/docs/muse/analysis/business" >}})）
- **安全架构公开得最系统，但问题也最多。** 上线不到三个月资料记录了 11 起漏洞与事件，第三方研究演示了经 Sentinel「读取」通道静默外传数据的攻击链；没有独立审计。11 月起监管介入：蒙大拿州牵头多州调查，英国 CMA、ICO 在上线前介入，FCA 称 Meta 拒绝联合测试。实测中日常杂事表现好，跨来源核对、网站拦截、「说做了没做」是反复出现的问题；Merkle 用真实信用卡的黑五同题购物测试给 Muse B-、Dots B+；Meta 不公布产品完成率，也没有状态页。12-11 Meta 发布自己的长周期评测 PSIVal，最强的 Muse Wonder Full 平均通过率 27.6%，5 轮全过的场景只有 5.4%，Meta 称失败多在判断（[PSIVal 长周期评测]({{< relref "/docs/muse/sources/official/2026-12-11-psival-personal-superintelligence-benchmark" >}})）。（[安全]({{< relref "/docs/muse/analysis/security" >}})、[隐私]({{< relref "/docs/muse/analysis/privacy" >}})、[实际效果与可靠性]({{< relref "/docs/muse/analysis/reliability" >}})）

## 定位

官方把 Muse 称为面向所有人的个人 AI 智能体，强调没有学习门槛，并把它定为迈向 Zuckerberg「个人超级智能」愿景的第一步（[推出 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-introducing-muse" >}})、[日本上线]({{< relref "/docs/muse/sources/official/2026-10-23-japan-launch" >}})）。设计文章说，Muse 从「助手」演进为「智能体」：一个主对话、主动、有头像和个性（[我们如何设计 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-designed-muse" >}})）。到 11-24 的英国上线稿，官方口径变为「活儿它干，控制权在你」，突出用户掌控与审批（[Muse 登陆英国]({{< relref "/docs/muse/sources/official/2026-11-24-introducing-muse-in-the-uk" >}})）。

据 Alexandr Wang 的访谈转述，Meta 没有跟进编程智能体，而选择做消费级个人智能体，理由是 Meta 最擅长做消费级产品（[Muse 是玩龙虾玩出来的]({{< relref "/docs/muse/sources/media/2026-10-12-36kr-wang-openclaw-origin" >}})、[Muse 是怎麼做出來的]({{< relref "/docs/muse/sources/media/2026-11-03-wang-how-muse-was-built" >}})）。Muse 与 OpenClaw 的关系被反复讨论：Nat Friedman 称代码从零构建、产品深受 OpenClaw 启发，也有记者称它是「给普通人用的 OpenClaw」（[雷峰网：Muse 与 OpenClaw]({{< relref "/docs/muse/sources/media/2026-10-23-leiphone-muse-openclaw-lineage" >}})、[Sources：Zuckerberg 谈 Muse]({{< relref "/docs/muse/sources/media/2026-09-08-sources-zuckerberg-on-muse" >}})）。

Muse 与 Meta 既有业务深度绑定：自动连接 Facebook、Instagram、Threads，经 WhatsApp 和 Instagram 私信使用，可在 Marketplace 代卖，小企业版接入 Meta 的商家工具（[Muse for Small Business]({{< relref "/docs/muse/sources/official/2026-09-29-muse-for-small-business" >}})、[Muse 进 Instagram 私信]({{< relref "/docs/muse/sources/media/2026-11-24-techcrunch-muse-instagram-dms" >}})、[Marketplace 代卖上线]({{< relref "/docs/muse/sources/media/2026-11-21-muse-sell-facebook-marketplace" >}})）；Meta 在测试让 Muse 跟进用户看到广告之后的行为，见[商业与规模]({{< relref "/docs/muse/analysis/business" >}})。Muse App 与 Meta AI App 是彼此独立的产品，共用模型系列（[帮助：眼镜 Beta]({{< relref "/docs/muse/sources/official/2026-10-27-help-glasses-beta" >}})、[特化模型：Muse 与 Meta AI]({{< relref "/docs/muse/sources/official/2026-11-06-specialized-models-muse-meta-ai" >}})）。

与其他跟踪产品相比，资料中的主要差异：

| 对比对象 | 差异 | 资料 |
| --- | --- | --- |
| OpenAI Dots | Dots 内置 ChatGPT、偏工作、订阅起步；Muse 独立 App、免费起步、偏生活杂事和购物 | [Tom's Guide：Muse 与 Dots]({{< relref "/docs/industry/sources/media/2026-09-30-tomsguide-muse-vs-dots" >}})、[Dots 与 Muse 横评]({{< relref "/docs/industry/sources/media/2026-10-27-datacamp-dots-vs-muse" >}})、[Engadget：Dot 与 Muse]({{< relref "/docs/industry/sources/media/2026-10-11-engadget-dot-vs-muse" >}}) |
| Grok Bot | 多位作者认为 Grok Bot 更像一人公司的工作团队，Muse 对生活场景优化更好 | [Pat Simmons：三方对照]({{< relref "/docs/industry/sources/community/2026-10-06-pat-simmons-grok-muse-dots" >}})、[海外独角兽：PA 社群讨论]({{< relref "/docs/industry/sources/community/2026-10-23-haiwaidujiaoshou-discussion" >}}) |
| Claude Duet | Duet 仅限受邀的美国订阅用户；Muse 免费、多国开放、可观看和接管 | [AI Agents Library：Duet 与 Muse]({{< relref "/docs/industry/sources/community/2026-10-22-aiagentslibrary-duet-vs-muse" >}})、[20 美元四智能体对比]({{< relref "/docs/industry/sources/community/2026-11-22-four-agents-twenty-dollars" >}}) |
| Instinct | 同被称为「最火」的产品；Instinct 没有 Meta 的分发和算力，靠邀请制口碑增长 | [明义价值观：穿透 AI 产业链]({{< relref "/docs/industry/sources/community/2026-10-31-mingyi-personal-agent-industry-chain" >}})、[5 款智能体 11 月评测]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}}) |
| Today、灵光 | 国内媒体称 Today 为「中国版 Muse」，灵光 2.0 被定位为对标 Muse | [AI新榜：普通人需要吗]({{< relref "/docs/industry/sources/media/2026-10-12-aixinbang-do-people-need" >}})、[AI故事计划：二线厂更着急]({{< relref "/docs/industry/sources/media/2026-11-05-aigushijihua-second-tier-personal-agent" >}}) |

WIRED 的六款同场评测把 Muse 评为「最易上手」（[WIRED：六个智能体一日横测]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})）；Forter 按真实订单统计，Muse 是智能体购物份额最大的一家（[六款购物智能体排名]({{< relref "/docs/industry/sources/media/2026-11-21-forter-ai-shopping-agents-ranked" >}})）。国内资料的常见判断是：Muse 的价值在入口而非基准分数，美国服务分散、人力成本高，这类产品是刚需；在超级 App 集中的中国存在感低（[Z Finance：齐俊元与伪命题]({{< relref "/docs/industry/sources/media/2026-10-21-zfinance-qi-junyuan-today" >}})、[甲子光年：是不是好生意]({{< relref "/docs/industry/sources/media/2026-10-26-jazzyear-personal-agent-business" >}})）。

12 月初的资料显示了两个变化，但都没有改变产品形态（运行环境、定价结构、面向成年个人用户三方面不变）。一是硬件：Bosworth 称 Meta 的硬件「中心是 Muse」，用户以方便的方式与 Muse 互动，内部备忘录题为「2027：一切都关于 Muse」；Charm 是第一件落地的产品（[Muse 复活搁置硬件]({{< relref "/docs/muse/sources/media/2026-12-03-muse-reviving-shelved-hardware-bosworth" >}})、[Muse Charm 发售]({{< relref "/docs/muse/sources/official/2026-12-03-meet-muse-charm-first-device" >}})）。二是外部的定位更清楚：多篇对照文把 Muse 定为「日常差事」的个人智能体，dots 偏长期项目，Duet 偏小企业，Grok Bot 偏团队（[七款智能体对照]({{< relref "/docs/industry/sources/community/2026-11-29-grok-bot-muse-openclaw-dots-best-ai-agent" >}})、[四款横评：谁值得付费]({{< relref "/docs/industry/sources/community/2026-12-02-dots-muse-duet-grok-bot-compared" >}})）；推荐它的理由多是免费、上手快，而不是表现最好（[BI 三智能体实测]({{< relref "/docs/industry/sources/media/2026-10-22-muse-dot-instinct-test-business-insider" >}})、[最佳个人智能体对照]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})）。

12-07 至 12-11 的资料同样没有改变产品形态：欧盟、韩国、海湾等地的上线稿沿用每人一台 Muse Secure VM、安全智能体与模型分离、免费起步的说法，只换本地伙伴（[Muse 进入欧盟]({{< relref "/docs/muse/sources/official/2026-12-07-muse-eu-launch" >}})、[Muse 韩国上线]({{< relref "/docs/muse/sources/official/2026-12-10-muse-korea-launch" >}})、[Muse 新西兰上线]({{< relref "/docs/muse/sources/official/2026-12-10-muse-new-zealand-launch" >}})）。新增的是两条面向商家的线：澳大利亚上线 Muse for Small Business 并加 6 个商务连接器，Meta One 专业订阅测试 Muse（[澳洲小企业版上线]({{< relref "/docs/muse/sources/official/2026-12-10-muse-small-business-australia" >}})、[Muse 新增商业集成]({{< relref "/docs/muse/sources/media/2026-12-10-muse-adobe-hubspot-integrations" >}})）。监管上，英国 CMA 12-09 立案调查 Meta 让 Muse 在 WhatsApp 上占据突出位置、同时阻止第三方智能体，竞争问题从 Muse 被别的平台封堵，扩展到 Meta 自己的平台偏向 Muse（[英国 CMA 立案调查]({{< relref "/docs/muse/sources/media/2026-12-09-uk-cma-whatsapp-rival-agents" >}})）。

## 时间线

| 日期 | 事件 | 资料 |
| --- | --- | --- |
| 2026-09-08 | 在美国发布：iOS、Android、muse.ai、WhatsApp；免费档与 Power、Maximum 订阅；同日公布安全架构与漏洞赏金 | [推出 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-introducing-muse" >}})、[我们如何将安全构建进 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-built-safety-into-muse" >}})、[帮助：关于订阅]({{< relref "/docs/muse/sources/official/2026-09-08-help-about-subscriptions" >}}) |
| 2026-09-16 | 商家电话 beta 扩大（美国） | [电话代打 beta 首报]({{< relref "/docs/muse/sources/media/2026-10-05-muse-phone-call-beta" >}})、[Instinct 与 Muse 通话]({{< relref "/docs/industry/sources/media/2026-09-17-techcrunch-instinct-muse-phone-calls" >}}) |
| 2026-09-17 | Mac 应用上线 | [Muse 拆解实测]({{< relref "/docs/muse/sources/community/2026-11-11-muse-teardown-personalagentbench" >}}) |
| 2026-09-18 | 加拿大上线 | [Muse 登陆澳大利亚]({{< relref "/docs/muse/sources/media/2026-11-17-muse-launches-australia" >}}) |
| 2026-09-20 | 亚马逊开始封堵 Muse 购物（另有资料作 9-21） | [GeekWire：亚马逊屏蔽 Muse]({{< relref "/docs/muse/sources/media/2026-09-20-geekwire-amazon-blocks-muse" >}}) |
| 2026-09-21 | macOS 客户端零日被披露，Meta 数小时内热修复 | [Ars Technica：Muse 零日漏洞]({{< relref "/docs/muse/sources/media/2026-09-21-arstechnica-muse-zero-day" >}}) |
| 2026-09-23 | Connect 2026：宣布眼镜、语音与化身、Muse Mail、Mac 电脑操作、Muse Charm 与零售合作 | [Connect 2026 全部发布]({{< relref "/docs/muse/sources/official/2026-09-23-connect-2026-everything-announced" >}})、[TechCrunch：Connect 上的 Muse]({{< relref "/docs/muse/sources/media/2026-09-23-techcrunch-everything-new-muse" >}}) |
| 2026-09-24 | 用户可让 Muse 导出整个文件系统的报道，Meta 称是预期行为 | [The Verge：下载整个文件系统]({{< relref "/docs/muse/sources/media/2026-09-24-verge-muse-filesystem-download" >}}) |
| 2026-09-28 | 卫报报道 Marketplace 住址泄露事件 | [卫报：泄露家庭住址]({{< relref "/docs/muse/sources/media/2026-09-28-guardian-muse-home-address" >}}) |
| 2026-09-29 | Muse for Small Business | [Muse for Small Business]({{< relref "/docs/muse/sources/official/2026-09-29-muse-for-small-business" >}}) |
| 2026-10-06 | Meta 与 Sierra 宣布 Personal Agent Protocol（Poppy） | [Poppy 协议发布]({{< relref "/docs/industry/sources/community/2026-10-06-introducing-personal-agent-protocol" >}}) |
| 2026-10-12 | 发布 Muse Wonder 模型 | [推出 Muse Wonder（新闻稿）]({{< relref "/docs/muse/sources/official/2026-10-12-introducing-muse-wonder-models" >}}) |
| 2026-10-20 | 分享链接暴露对话，Meta 暂停分享功能 | [Ars Technica：分享链接泄露]({{< relref "/docs/muse/sources/media/2026-10-20-arstechnica-shared-conversations-exposed" >}}) |
| 2026-10-21 | Q3 财报电话会：美加超过 1000 万人设置 Muse，提出交易费路线 | [Muse 101：智能体商务]({{< relref "/docs/muse/sources/community/2026-11-04-muse-101-agentic-commerce" >}})、[Muse 是怎么赚钱的]({{< relref "/docs/muse/sources/community/2026-11-28-emma-muse-monetization" >}}) |
| 2026-10-23 | 日本上线（日本时间） | [日本上线]({{< relref "/docs/muse/sources/official/2026-10-23-japan-launch" >}}) |
| 2026-10-27 | 新加坡上线；眼镜 Beta 帮助页 | [新加坡上线]({{< relref "/docs/muse/sources/official/2026-10-27-singapore-launch" >}})、[帮助：眼镜 Beta]({{< relref "/docs/muse/sources/official/2026-10-27-help-glasses-beta" >}}) |
| 2026-11-04 | 约 11 小时停运，无官方说明 | [11 月 4 日停运 11 小时]({{< relref "/docs/muse/sources/community/2026-11-06-is-muse-down-nov-4-outage" >}}) |
| 2026-11-05 | 墨西哥上线；实时语音与化身在美国推送 | [墨西哥上线]({{< relref "/docs/muse/sources/media/2026-11-05-muse-launches-mexico" >}})、[语音与表情化身]({{< relref "/docs/muse/sources/official/2026-11-05-give-your-muse-a-voice" >}}) |
| 2026-11-06 | Spaces 上线；推送用 Wonder 训练的特化模型 | [定制你的 Muse 应用]({{< relref "/docs/muse/sources/official/2026-11-06-design-muse-app-spaces" >}})、[特化模型：Muse 与 Meta AI]({{< relref "/docs/muse/sources/official/2026-11-06-specialized-models-muse-meta-ai" >}}) |
| 2026-11-09 | Apple Watch、Wear OS 上线 | [上线手表双平台]({{< relref "/docs/muse/sources/media/2026-11-10-techcrunch-muse-apple-watch-wear-os" >}}) |
| 2026-11-10 | Muse Mail 向美加付费用户开放 | [Muse Mail 全面开放]({{< relref "/docs/muse/sources/media/2026-11-21-muse-mail-rolls-out-to-everyone" >}}) |
| 2026-11-12 | 商家电话向美国付费用户正式开放 | [Muse 电话代打上线]({{< relref "/docs/muse/sources/media/2026-11-12-techcrunch-muse-phone-calls-paid" >}}) |
| 2026-11-13 | Poppy 1.0 发布；Chrome 扩展上架（11-20 Wang 正式宣布，称约 20 万用户） | [Poppy 协议 1.0 发布]({{< relref "/docs/muse/sources/official/2026-11-13-poppy-personal-agent-protocol" >}})、[Chrome 扩展正式宣布]({{< relref "/docs/muse/sources/media/2026-11-20-muse-chrome-extension-official-announcement" >}}) |
| 2026-11-16 | 漏洞赏金研究环境开放 | [漏洞赏金研究环境]({{< relref "/docs/muse/sources/official/2026-11-16-bugbounty-securing-muse" >}}) |
| 2026-11-17 | 澳大利亚上线（第六个市场） | [Muse 上线澳大利亚]({{< relref "/docs/muse/sources/official/2026-11-17-muse-available-australia" >}})、[Muse 登陆澳大利亚]({{< relref "/docs/muse/sources/media/2026-11-17-muse-launches-australia" >}}) |
| 2026-11-18 | 路透社报道早期安全事故；Loblaw 成为首个加拿大零售伙伴；Wang 宣布试穿功能 | [路透：Muse 安全事故]({{< relref "/docs/muse/sources/media/2026-11-18-muse-early-safety-mishaps-surface" >}})、[Loblaw 接入 Muse]({{< relref "/docs/muse/sources/official/2026-11-18-loblaw-first-canadian-retail-partner" >}})、[Muse 试穿功能]({{< relref "/docs/muse/sources/media/2026-11-18-try-on-clothes-shopping" >}}) |
| 2026-11-20 | Muse Mail 向所有支持市场开放（含免费档）；NebuSec 公开经浏览器窃取对话的攻击链 | [Muse Mail 全面开放]({{< relref "/docs/muse/sources/media/2026-11-21-muse-mail-rolls-out-to-everyone" >}})、[黑进 Muse 窃取对话]({{< relref "/docs/muse/sources/community/2026-11-20-nebusec-hacking-muse-browser-use" >}}) |
| 2026-11-23 | 蒙大拿州牵头多州调查；沃尔玛 Agent Gateway 上线（日期说法不一） | [蒙大拿州调查 Muse 隐私]({{< relref "/docs/muse/sources/media/2026-11-23-montana-ag-investigation-muse" >}})、[沃尔玛黑五购物]({{< relref "/docs/muse/sources/media/2026-11-23-walmart-agent-gateway-black-friday" >}}) |
| 2026-11-24 | 英国上线（第七个市场）；Instagram 私信接入；CMA 声明 | [Muse 登陆英国]({{< relref "/docs/muse/sources/official/2026-11-24-introducing-muse-in-the-uk" >}})、[英国第七个市场]({{< relref "/docs/muse/sources/media/2026-11-24-muse-launches-uk" >}})、[Muse 进 Instagram 私信]({{< relref "/docs/muse/sources/media/2026-11-24-techcrunch-muse-instagram-dms" >}})、[CMA 英国上线声明]({{< relref "/docs/muse/sources/media/2026-11-24-cma-statement-uk-launch-muse" >}}) |
| 2026-11-25 | 报道称亚马逊与 Meta 谈判解除封锁 | [亚马逊或解除 Muse 封锁]({{< relref "/docs/muse/sources/media/2026-11-25-techcrunch-amazon-muse-blockade-talks" >}}) |
| 2026-11-26 | WIRED 报道 Meta 拒绝 FCA 联合测试 | [Meta 拒绝 FCA 联合测试]({{< relref "/docs/muse/sources/media/2026-11-26-wired-meta-refused-fca-muse-test" >}}) |
| 2026-11-27 至 11-30 | 黑五、网络周：多家监测商称 Muse 是智能体订单与请求的最大来源 | [黑五智能体订单七成]({{< relref "/docs/muse/sources/media/2026-11-30-muse-seven-in-ten-agent-orders" >}})、[黑五智能体超人类]({{< relref "/docs/industry/sources/media/2026-12-01-datadome-ai-agents-black-friday-2026" >}})、[黑五考验与零售商]({{< relref "/docs/muse/sources/media/2026-11-29-forbes-muse-black-friday-retailer-approval" >}}) |
| 2026-11-30 | J.P. Morgan 称下载破 2000 万（经 Stocktwits）；路透社发布节日购物实测 | [下载破 2000 万]({{< relref "/docs/muse/sources/media/2026-11-30-muse-downloads-20-million-jpmorgan" >}})、[路透：节日购物实测]({{< relref "/docs/muse/sources/media/2026-11-30-reuters-holiday-gift-shopping-test" >}}) |
| 2026-12-01 | Muse Charm 在美国开售，299 美元，经 Muse 下单；Close 官方连接器上线；AWS 称 Muse 用数千万个 Graviton 核心 | [Muse Charm 开售]({{< relref "/docs/muse/sources/media/2026-12-01-muse-charm-officially-on-sale" >}})、[Muse Charm 299 美元]({{< relref "/docs/muse/sources/media/2026-12-01-meta-launches-299-muse-charm" >}})、[Close 接入 Muse]({{< relref "/docs/muse/sources/community/2026-12-01-close-for-muse" >}})、[Muse 用 Graviton]({{< relref "/docs/muse/sources/media/2026-12-01-muse-aws-graviton-cores" >}}) |
| 2026-12-03 | Zocdoc 宣布经 MCP 接入 Muse，称 10 月初以来 Muse 带来的预订多于其他智能体；Retail Dive 报道 DXL 商品目录接入；Marketing Brew 发布 Merkle 信用卡同题购物测试（Muse B-、Dots B+） | [Zocdoc 医疗预约接入]({{< relref "/docs/muse/sources/community/2026-12-03-zocdoc-muse-appointment-booking" >}})、[DXL 目录接入 Muse]({{< relref "/docs/muse/sources/media/2026-12-03-destination-xl-muse-catalog" >}})、[信用卡黑五购物对照]({{< relref "/docs/industry/sources/media/2026-12-03-merkle-muse-dots-holiday-shopping-test" >}}) |
| 2026-12-03 | Charm 进 Meta Lab 门店；巴西上线（第八个市场）；Confidential VM 帮助页公布切换办法；Bosworth 称硬件以 Muse 为中心 | [Muse Charm 发售]({{< relref "/docs/muse/sources/official/2026-12-03-meet-muse-charm-first-device" >}})、[Muse 上线巴西]({{< relref "/docs/muse/sources/official/2026-12-03-muse-brazil-launch" >}})、[Confidential VM 说明]({{< relref "/docs/muse/sources/official/2026-12-03-help-confidential-virtual-machine" >}})、[Muse 复活搁置硬件]({{< relref "/docs/muse/sources/media/2026-12-03-muse-reviving-shelved-hardware-bosworth" >}}) |
| 2026-12-07 | 欧盟上线（18 岁以上，iOS、Android、muse.ai、WhatsApp，眼镜数月后支持）；trivago、雅高 ALL Accor 同日接入；iOS 应用支持 CarPlay（Wang 在 X 宣布）；Charm 可在 meta.com 购买 | [Muse 进入欧盟]({{< relref "/docs/muse/sources/official/2026-12-07-muse-eu-launch" >}})、[酒店比价接入 Muse]({{< relref "/docs/muse/sources/official/2026-12-07-trivago-muse-hotel-comparison" >}})、[ALL Accor接入Muse]({{< relref "/docs/muse/sources/official/2026-12-07-accor-all-accor-muse" >}})、[Muse 支持 CarPlay]({{< relref "/docs/muse/sources/community/2026-12-08-muse-carplay" >}})、[Muse Charm 发售]({{< relref "/docs/muse/sources/official/2026-12-03-meet-muse-charm-first-device" >}}) |
| 2026-12-07 或 12-09 | Muse 进入 Messenger 与 Facebook 聊天（TechCrunch 称 Wang 于周一宣布，资料页按 12-09 记） | [Muse 进 Messenger]({{< relref "/docs/muse/sources/media/2026-12-09-muse-messenger-facebook" >}})、[Messenger 上线核查]({{< relref "/docs/muse/sources/community/2026-12-10-muse-messenger-facebook-claim-check" >}}) |
| 2026-12-08 | DoorDash 连接器上线 | [DoorDash 接入 Muse]({{< relref "/docs/muse/sources/media/2026-12-08-doordash-muse-connector" >}}) |
| 2026-12-09 | 英国 CMA 就 Meta 在 WhatsApp 上偏向 Muse、阻止第三方智能体立案 | [英国 CMA 立案调查]({{< relref "/docs/muse/sources/media/2026-12-09-uk-cma-whatsapp-rival-agents" >}}) |
| 2026-12-10 | 韩国、台湾、香港、新西兰、海湾六国、挪威等同日开放；7 个商务连接器与 Meta One 专业订阅测试；澳大利亚 Muse for Small Business；挪威数据保护局提醒用户关闭训练 | [Muse 韩国上线]({{< relref "/docs/muse/sources/official/2026-12-10-muse-korea-launch" >}})、[Muse 台灣上線比較]({{< relref "/docs/muse/sources/community/2026-12-10-meta-muse-taiwan-guide" >}})、[SCMP 香港首日实测]({{< relref "/docs/muse/sources/media/2026-12-10-scmp-day-with-muse" >}})、[Muse 新西兰上线]({{< relref "/docs/muse/sources/official/2026-12-10-muse-new-zealand-launch" >}})、[海湾与挪威上线]({{< relref "/docs/muse/sources/media/2026-12-10-muse-gulf-norway-launch" >}})、[Muse 新增商业集成]({{< relref "/docs/muse/sources/media/2026-12-10-muse-adobe-hubspot-integrations" >}})、[澳洲小企业版上线]({{< relref "/docs/muse/sources/official/2026-12-10-muse-small-business-australia" >}})、[挪威监管隐私警告]({{< relref "/docs/muse/sources/media/2026-12-10-tekno-norway-privacy-warning" >}}) |
| 2026-12-11 | 发布长周期评测 PSIVal（Wonder Full 平均通过率 27.6%）；Polestar 成为首个汽车连接器伙伴（瑞典、挪威、丹麦、英国）；Adweek 据 Sensor Tower 称增长停滞；韩联社据 Wiseapp 称韩国首日日活约 27 万 | [PSIVal 长周期评测]({{< relref "/docs/muse/sources/official/2026-12-11-psival-personal-superintelligence-benchmark" >}})、[Polestar 接入 Muse]({{< relref "/docs/muse/sources/official/2026-12-11-polestar-muse-connector" >}})、[Adweek：Muse 增长停滞]({{< relref "/docs/muse/sources/media/2026-12-11-adweek-muse-growth-stalled" >}})、[韩国首日日活27万]({{< relref "/docs/muse/sources/media/2026-12-11-yonhap-korea-first-day-users" >}}) |

## 整体架构

Muse 的执行全部在云端：每个用户一台 Linux 虚拟机，智能体框架 Hatch 跑在容器里，按需拉起、空闲回收，状态留在加密用户卷和记忆文件中（[运行环境]({{< relref "/docs/muse/analysis/runtime" >}})）。数据从三处进入：Meta 自家账户自动连接，目录与自定义连接器按 OAuth 授权，手机和 Mac 同步本地通讯录、日历、消息与健康数据（[记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}})、[设备]({{< relref "/docs/muse/analysis/devices" >}})）。触发有三类：用户在任一入口发消息；提醒、周期任务、目标与 Spaces 按计划运行；后台任务每小时、每晚整理记忆（[持续执行]({{< relref "/docs/muse/analysis/continuous-execution" >}})）。对外行动经云端浏览器、连接器、用户自己的 Chrome、Mac 应用，或以 Muse 自己的邮箱和电话、用户本人的消息账号发出（[连接器]({{< relref "/docs/muse/analysis/connectors" >}})、[交互渠道]({{< relref "/docs/muse/analysis/channels" >}})）。凭证由容器外的服务管理，网络出站与连接器调用经宿主侧 Sentinel 审查，敏感写入每次走客户端审批卡（[安全]({{< relref "/docs/muse/analysis/security" >}})）。收费按每周令牌额度分三档，长期收入设想是向商家收交易费（[开放与价格]({{< relref "/docs/muse/analysis/access-pricing" >}})、[商业与规模]({{< relref "/docs/muse/analysis/business" >}})）。

## 主题分析

| 主题 | 要点 |
| --- | --- |
| [运行环境]({{< relref "/docs/muse/analysis/runtime" >}}) | 每用户一台云端虚拟机，实测 2 vCPU、约 8 GB、空闲即回收；Chrome 扩展与 Mac 构成本地补充；12 月起可选 Confidential VM；12 月实测规格（4 vCPU、150 GiB）与 10 月不同；共享内核是公开的弱点 |
| [记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}}) | Markdown 文件为源头、后台任务维护；接入数据最宽；遗忘「尽力而为」，11 月出现篡改与疑似串号问题；评测显示记得住，但行动前不一定核对新证据 |
| [持续执行]({{< relref "/docs/muse/analysis/continuous-execution" >}}) | 提醒、周期任务、目标、Spaces 可在用户离开后运行；写操作逐次审批；主动消息缺硬控制；实测多称最主动，MatrAIx 主动性得分却低于均值 |
| [连接器]({{< relref "/docs/muse/analysis/connectors" >}}) | 四条接入路径，目录扩到一百多项；平台封堵是最大变量，新市场也有本地平台与银行拦截；Poppy 与沃尔玛网关刚起步；12-10 加 7 个商务连接器 |
| [交互渠道]({{< relref "/docs/muse/analysis/channels" >}}) | 一个主对话，入口扩到 CarPlay、Messenger 与 Facebook；Muse Mail 与电话是智能体自己的身份，代发消息时是用户本人；AI 身份披露不透明 |
| [设备]({{< relref "/docs/muse/analysis/devices" >}}) | 终端只是入口与本地数据来源；Mac、Android 权限最宽、事故最多；Charm 12-01 开售，299 美元，仍是连回云端的入口，媒体评测 3/10、5/10；CarPlay、家庭中枢成为新入口 |
| [模型]({{< relref "/docs/muse/analysis/models" >}}) | 只用 Meta 自研模型，Spark、Wonder、特化模型三代；用户不能选；官方评测多为自测，12-11 的 PSIVal 显示长周期任务通过率仍低 |
| [安全]({{< relref "/docs/muse/analysis/security" >}}) | 安全边界放在模型之外，公开最系统；11 起漏洞与事件，读取通道可外传；无独立审计；12 月实测审批在发信、付款上较严，日历改写等处有例外 |
| [隐私]({{< relref "/docs/muse/analysis/privacy" >}}) | 训练默认开启、不进广告系统但影响广告；Confidential VM 12 月上线但为可选项、要放弃部分功能；他人信息争议引来美英监管；欧盟 12-07 上线后挪威数据保护局提醒关闭训练 |
| [开放与价格]({{< relref "/docs/muse/analysis/access-pricing" >}}) | Meta 账户即可免费用，20、100 美元两档付费；12 月扩到 30 多国（含欧盟），各地本币价分网页与应用内两套；功能按美国付费用户先行 |
| [商业与规模]({{< relref "/docs/muse/analysis/business" >}}) | 官方只有「1000 万人设置」和转述的「月活超过 1000 万」；黑五智能体订单份额领先，但智能体订单不足总购买 1%；交易费未落地，单位经济未证实；12 月 Sensor Tower 称增长停滞，摩根士丹利称下载加速 |
| [实际效果与可靠性]({{< relref "/docs/muse/analysis/reliability" >}}) | 日常类横向实测多排前两名，结构化基准排中游或末位；Merkle 信用卡同题购物 B-，低于 Dots 的 B+；四类反复出现的失败；无官方完成率与状态页，官方研究评测 PSIVal 通过率 27.6% |

## 资料缺口

各主题页列有细项，整体上最缺的是：

- Meta 的一手运营数据：Q3 电话会一手记录，「月活超过 1000 万」的出处与口径，付费人数、订阅收入，交易费的费率、范围与开始时间。
- 隐私政策原文与各地区版本、各类数据保存期限；「不用私人消息训练」的适用范围；Confidential VM 的开放档位、市场与外部审计。
- 独立安全审计；Meta 对 NebuSec 攻击链、路透社 11-18 报道、蒙大拿调查的回应；美英服务条款的原文对照，零售商对错单的责任规则。
- 官方完成率、可用性或状态页；一个月以上的长期使用记录；黑五、网络周的成交统计；Merkle 研究报告原文（Muse 各零售商的订单明细，是否在封堵 Muse 的亚马逊成交）。
- 商家电话的单价、上限、AI 身份披露规则与成功率；代发消息是否标明 AI。
- 免费档官方额度、加购令牌官方价目；欧盟覆盖国家、语言与欧元价，市场完整名单；各市场渠道与连接器的官方对照（香港、Messenger 入口都没有 Meta 一手稿）。
- Sensor Tower、摩根士丹利报告的一手文本，两者对增长方向的判断相反；Meta One 专业订阅中 Muse 的价格与额度。
- Muse Charm 的发货数量、12 个月后的蜂窝套餐价格、美国以外的开售时间；眼镜在各市场的开放时间。
- 浏览器路径上订位、表单提交的审批规则；黑五经 Muse 的实际成交额。
- Poppy 在 Muse 应用内的实际行为；亚马逊谈判结果的第二来源。
