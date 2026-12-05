---
title: "OpenAI Dots：商业与规模"
linkTitle: "商业与规模"
weight: 110
analyzedAt: 2026-12-05
sourcesUntil: 2026-12-05
description: >
  dots 不单独收费，12-02 起含在 20 美元的 Plus 及 Pro、Business 中，Enterprise 2027-01-14 起计费；同期 OpenAI 用 ChatGPT Wallet 和 Salesforce 合作把 dots 推向购物和企业 CRM。官方仍没有 dots 的用户数，只有 ChatGPT 周活 12 亿的口径。
---

## 概要

- 商业模式是订阅捆绑：dots 不单独收费。发布时放在 100 美元起的 Pro 和 Business Premium 里，12-02 起下放到 20 美元的 Plus 和全部 Business 席位；Enterprise 默认开启，计费从原定的 11-18 推迟到 2027-01-14。另有面向企业职能的「专职 dots」试点和与微软 Agent 365 的集成。
- 交易方向出现了：11-13 的 ChatGPT Wallet 让 dot 代用户付款，OpenAI 称要从「帮人选」转到「帮人完成购买」；官方稿称商家保留客户关系和定价，没有提抽佣。Salesforce 稿提到其 Data 360 可把转化数据共享给 ChatGPT 广告。
- 企业方向：12-02 与 Salesforce 宣布「ChatGPTforce」，Salesforce 插件在 dots 内原生可用；官方客户故事有 Holiday Extras，客户引语有 Zendesk、West Monroe 等。UC Today 指出各家都缺客户证据，OpenAI 给的多是例子。
- 规模：官方资料没有 dots 的用户数、收入或付费数据，只有 ChatGPT 每周 12 亿用户、TechCrunch 转述的超 1 亿付费订阅用户。据二手转述，OpenAI 高管在 2026-10-11 称已有 100 万个 dots 在运行，这是智能体数量，不是独立用户数。
- 口碑：Enterpret 对 27.7 万条公开帖子的统计显示，Dots 上线五周的发帖用户约为 Gemini Spark 的四倍，但用户好感在 12 款产品中最低；11 月后的第三方基准和评级则多把 dots 排在前列（见[实际效果与可靠性]({{< relref "/docs/dots/analysis/reliability" >}})）。
- 成本是公认的约束：Altman 称 dots「要消耗大量算力」；用量至今写作「暂时延长」，没有 dots 专项的单位经济数据。

## 订阅捆绑，企业版另计

发布稿写明第一个 dot 包含在 Pro 或 Business Premium 中，不额外收费；企业方向是「从有针对性的企业试点开始」的专职 dots，承担采购、发票、邮件营销、客户支持、商务合同等职责，并与微软合作接入 Agent 365 的企业治理和安全控制（[推出 dots]({{< relref "/docs/dots/sources/official/2026-09-29-introducing-dots" >}})）。11-04 的更新称企业版 2026-11-18 起计费；管理员暂停 dot 时停止计费，说明企业侧按 dot 计费（[管理员指南]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-admin-guide" >}})）。之后计费推迟到 2027-01-14（[dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}})）；单价只有一篇媒体资料给出，为每个 dot 每月 50、200 或 500 美元（[Muse 替代品对照]({{< relref "/docs/industry/sources/media/2026-11-25-meta-muse-alternatives-9-agents" >}})）。价格细节见[开放与价格]({{< relref "/docs/dots/analysis/access-pricing" >}})。

媒体和分析把这一模式与其他厂商对照：InfoQ 总结的路径是 Muse 走交易分成和广告、Instinct 暂不收费、Dots「与现有订阅体系结合，并开始面向企业推进专业 Agent 的试点」（[InfoQ]({{< relref "/docs/industry/sources/media/2026-11-08-infoq-qwen-personal-agent" >}})）。中金认为平台型助手（包括 Dots）可以复用既有的分发渠道和付费体系加快变现（[中金研报]({{< relref "/docs/industry/sources/community/2026-11-04-cicc-personal-agent-outlook" >}})）。多略的分析指出，用户从 20 美元的 Plus 升到 100 美元的 Pro，同一用户的月收入变为 5 倍（[多略：生意本质]({{< relref "/docs/industry/sources/community/2026-11-08-duolue-business-essence" >}})）。社区作者小易（11-29，Plus 开放之前）认为，含在订阅里的 dots 收入多半不随任务数增长，OpenAI「自己吃下第一个 dot 的成本，拿它给会员加分」，想让 dot 多干活、干得快要靠以后的加购（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）。

截至 2026-11-11 的资料中没有 dots 做交易抽佣或广告的信息；11 月中旬以后的变化见下节。交易场景出现过一次：酒店集团温德姆 CEO 在三季度财报电话会上点名 Meta Muse、OpenAI Dots 等智能体可以代旅客搜索和预订（[Skift：温德姆]({{< relref "/docs/industry/sources/media/2026-10-22-skift-wyndham-ai-booking-agents" >}})）；同期也有亚马逊等平台拦截智能体的报道（见[连接器]({{< relref "/docs/dots/analysis/connectors" >}})）。

## 规模：只有零散的口径

| 数字 | 口径与出处 | 资料 |
| --- | --- | --- |
| 100 万个 dots 在运行 | OpenAI 高管 Thibault Sottiaux，2026-10-11；智能体数量，不是独立用户数；二手转述，一手出处未收录 | [黑咖啡：全景解读]({{< relref "/docs/industry/sources/community/2026-11-01-heikafei-personal-agent-panorama" >}}) |
| 上线五周 13,279 名发帖用户 | Enterpret 统计 2026-08-31 至 11-01 的 Reddit、X、YouTube、应用商店公开帖子；约为 Gemini Spark（2,960）的四倍 | [Enterpret 用户偏好]({{< relref "/docs/industry/sources/community/2026-11-03-personal-ai-agents-users-prefer" >}}) |
| 声量第 5，口碑 0.388 | 据 Alpha Flow 转引 Enterpret 08-31 至 11-29 的样本，声量按发言账号数计、近期加权；Muse 与 Grok Bot 合占 54.68% | [Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}}) |

同一份 Enterpret 统计中，Dots 的 Feedback Bench 得分 38.5，12 款中第 12，用户好感 0.372 最低；在直接比较的帖子里，77% 选 Muse 而非 Dots，69% 选 Grok Bot 而非 Dots。其方法是用模型标注公开帖子，反映的是社交平台上的讨论，不是使用数据。

作为参照，Meta 称 Muse 在美加已有超过 1000 万人设置（各资料的时点和口径不一，见 Muse 的分析），这类数字 OpenAI 没有公布。CNBC 的受访者指出，下载和设置不等于已成为日常习惯（[CNBC：OpenAI 跟随 Meta]({{< relref "/docs/industry/sources/media/2026-09-30-cnbc-openai-follows-meta" >}})）。12-05 的两篇社区文章也指出，dots 还没有功能本身的用量披露，ChatGPT 的用户数不等于 dots 的用户数，母产品的用户量只说明能触达多少人（[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})、[王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}})）。

## 成本：贵在全天候运行

Altman 在 DevDay 上说 dots 是一款高端产品，「它要消耗大量算力」（[Wired：个人智能体之战]({{< relref "/docs/industry/sources/media/2026-09-30-wired-battle-personal-agent" >}})）。行业估算（均非 dots 专项）：甲子光年转引巴克莱的估算，免费个人智能体的运行成本约为免费 ChatGPT 的 10 倍，转引 a16z 的估算，充分使用的个人智能体每用户每天成本可能高达 20 美元（[甲子光年]({{< relref "/docs/industry/sources/media/2026-10-26-jazzyear-personal-agent-business" >}})）；中金以 Muse 为基准测算，重度用户每月的硬件成本约 71.5 美元（[中金研报]({{< relref "/docs/industry/sources/community/2026-11-04-cicc-personal-agent-outlook" >}})）。AI 新榜的文章转述竞争对手员工嘲讽 OpenAI 缺算力，并推测 OpenAI 谨慎开放与算力有限有关（[AI 新榜：普通人需要吗]({{< relref "/docs/industry/sources/media/2026-10-12-aixinbang-do-people-need" >}})），这是记者的推测。

推断：100 美元的门槛、首月之后迟迟未公布的用量条款、企业版按 dot 计费，都与「每个 dot 一台常驻云端计算机」的成本结构一致。dots 要像 Altman 所说走向大众，需要大幅降低单位成本，资料中没有 OpenAI 在这方面的具体说法。

## 为什么做：守入口，也争工作场景

发布当天，Altman 称使用 dot 后「我终于找回了一些注意力」，CFO Sarah Friar 称 dots 是「可以拍拍你肩膀的智能体」（[CNBC DevDay]({{< relref "/docs/dots/sources/media/2026-09-29-cnbc-devday-dots" >}})）。CNBC 指出 dots 在 Muse 发布三周后入场，同类创业公司 CEO 认为这「继续验证了这一品类」（[CNBC：OpenAI 跟随 Meta]({{< relref "/docs/industry/sources/media/2026-09-30-cnbc-openai-follows-meta" >}})）。

社区与媒体的分析有两种解读：一是防御，若用户都在 Muse 这类应用里调用模型，模型厂商就只收算力费，推出个人智能体是为了避免「退化为后台供应商」（[AIX 财经]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})）；二是扩张，Dots「不仅想做 personal agent，同样想做最好的 work agent」，依托 ChatGPT 的用户关系、插件生态和 Codex（[明义：产业链]({{< relref "/docs/industry/sources/community/2026-10-31-mingyi-personal-agent-industry-chain" >}})）。Wired 问及 dots 与传闻硬件的关系，Altman 拒绝回答。

## 下放到 Plus，企业版推迟计费

12-02 OpenAI 把 dots 带到 Plus 并扩展到全部 Business 席位类型，Enterprise 默认开启，免费试用到 2027-01-13，次日起计费（[dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}})）。官方稿的小企业例子是老板用 dot 管日常运营、客户关系、业绩和新业务机会。The Verge 引 OpenAI 员工称，免费用户何时可用没有时间表（[dots 降价 80 美元]({{< relref "/docs/dots/sources/media/2026-12-02-the-verge-dots-plus-80-dollars" >}})）。具体价格和地区见[开放与价格]({{< relref "/docs/dots/analysis/access-pricing" >}})。The New Stack 把这次变化报道为「Enterprise 的时钟已经开始计时」；该站页尾披露其所有者 Insight Partners 是 OpenAI 的投资方（[Enterprise 默认开启 dots]({{< relref "/docs/dots/sources/media/2026-12-02-the-new-stack-dots-plus-enterprise" >}}) 资料页收录说明）。

推断：发布两个月后把门槛从 100 美元降到 20 美元，而用量写作「暂时延长」、企业计费推迟到 2027 年，OpenAI 当前的取向是先扩大使用面，再定用量的价格。这与前文「100 美元门槛与常驻云端计算机的成本结构一致」的判断并不矛盾：成本问题被推迟，没有被回答。

## 交易与广告：Wallet 和商家生态

ChatGPT Wallet 11-13 推出，首批在 dots 中使用。官方的说法是，每周有 12 亿人用 ChatGPT 研究、比较、决定买什么，Wallet 让 OpenAI「现在帮助人们完成购买」；用户直接与商家交易，商家保留客户关系和定价（[推出 ChatGPT Wallet]({{< relref "/docs/dots/sources/official/2026-11-13-introducing-chatgpt-wallet" >}})）。同日的 Commerce Partner Playbook 面向商家和风控、支付方（见[连接器]({{< relref "/docs/dots/analysis/connectors" >}})）。资料中没有 OpenAI 从交易中抽佣的说法。

广告的线索来自 Salesforce：其 Data 360 可以把线上线下的转化信号（包括购买）共享给 OpenAI，用于 ChatGPT 广告定向，CAPI 集成已经上线（[ChatGPTforce 发布]({{< relref "/docs/dots/sources/official/2026-12-02-chatgptforce" >}})）。a16z 的报告提到 ChatGPT 的「Businesses in ChatGPT」允许已认证商家上传带价格的商品源，作者还称 ChatGPT 近期撤回了「合作关系不会影响产品推荐」的说法（[B2A 经济：智能体购物]({{< relref "/docs/industry/sources/community/2026-11-23-b2a-economy-how-agents-buy" >}})，引 X 帖子，非一手）。

a16z 与 The Prompting Company 的购物测试显示，各智能体有各自的「口味」：Muse 偏沃尔玛、Best Buy，Grok Bot 偏亚马逊，Dots 偏向引用专业评测；Muse 与 Dots 都偏好域名注册商 Porkbun，使它在智能体交易量中排第 9（[B2A 经济：智能体购物]({{< relref "/docs/industry/sources/community/2026-11-23-b2a-economy-how-agents-buy" >}})）。

Merkle（Dentsu 旗下代理公司）11 月底的黑五测试从品牌一侧看智能体购物，出发点是「2027 年的挑战：让产品不仅可被发现，还要便于智能体核实、购买和退货」。两智能体考虑的品牌都很窄：未指定品牌时 Dot 平均每任务考虑「不到两个」品牌；Knauf 建议品牌建设便于智能体浏览的基础设施，两智能体被问到给首席营销官的建议时都说网站上的政策信息要更好找、标价要就是最终价，测试中有两次不是（[信用卡黑五购物对照]({{< relref "/docs/industry/sources/media/2026-12-03-merkle-muse-dots-holiday-shopping-test" >}})）。

## 企业客户：Salesforce、Holiday Extras

12-02 Salesforce 与 OpenAI 宣布扩大合作（「ChatGPTforce」）：Salesforce 插件在 dots 内原生可用，Salesforce 向自己的开发者和知识工作者提供 ChatGPT Enterprise 与 Codex（[ChatGPTforce 发布]({{< relref "/docs/dots/sources/official/2026-12-02-chatgptforce" >}})）。稿中 West Monroe 的 CIO 称正在使用 dots 中的持久智能体，并引用自动周报每年节省超过 13,000 小时、一次提示在几分钟内找到 2,400 万美元在途管线的数字（客户自述）；OpenAI 自己的销售团队也用 dots 把客户对话变成 Salesforce 用例记录。

OpenAI 11-16 发布的客户故事是英国旅游公司 Holiday Extras（中型企业，使用 ChatGPT Enterprise、Codex 与 dots），员工称试过 OpenClaw 和 Hermes，但在公司环境中更信任 OpenAI 的产品（[Holiday Extras 客户故事]({{< relref "/docs/dots/sources/official/2026-11-16-holiday-extras-dots" >}})）。12-02 官方稿还引用了 Legora、Zendesk、Webistry 等客户的话，例如「每天省下一个多小时」（[dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}})）。

UC Today 的评价是，各家（包括 OpenAI）都缺客户证据，OpenAI 给的是例子，只有 Anthropic 点名了客户（[UC Today 11-18]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}})）。

TechCrunch 转述 OpenAI 称 ChatGPT 每周有 12 亿用户、超过 1 亿付费订阅用户（[TC：Dots 登陆 Plus]({{< relref "/docs/dots/sources/media/2026-12-02-techcrunch-dots-plus" >}})）；Wallet 稿和 Salesforce 稿都写每周 12 亿人（[推出 ChatGPT Wallet]({{< relref "/docs/dots/sources/official/2026-11-13-introducing-chatgpt-wallet" >}})、[ChatGPTforce 发布]({{< relref "/docs/dots/sources/official/2026-12-02-chatgptforce" >}})）。这是 ChatGPT 整体的数字，不是 dots 的。

## 资料缺口

- dots 的用户数、活跃度、付费转化和收入；「100 万个 dots」的一手出处。
- dots 的单位成本和毛利；Plus 用量「暂时延长」结束后的安排。
- 专职 dots 的试点客户、企业单价的官方说明、Agent 365 集成进度。
- Wallet 是否向商家或用户收费、是否抽佣；dots 推荐与广告的关系。
- CNBC DevDay 直播稿中关于 IPO 和融资的内容（本库只收了与 dots 相关的两条）。

## 主要资料

- 官方：[推出 dots]({{< relref "/docs/dots/sources/official/2026-09-29-introducing-dots" >}})（捆绑与企业试点）；[管理员指南]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-admin-guide" >}})（企业计费）。
- 媒体：[CNBC DevDay]({{< relref "/docs/dots/sources/media/2026-09-29-cnbc-devday-dots" >}})、[CNBC：OpenAI 跟随 Meta]({{< relref "/docs/industry/sources/media/2026-09-30-cnbc-openai-follows-meta" >}})（发布时的定位）；[甲子光年]({{< relref "/docs/industry/sources/media/2026-10-26-jazzyear-personal-agent-business" >}})（成本与付费意愿）；[AIX 财经]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})（战略动机）。
- 社区：[Enterpret 用户偏好]({{< relref "/docs/industry/sources/community/2026-11-03-personal-ai-agents-users-prefer" >}})（讨论量与好感）；[黑咖啡：全景解读]({{< relref "/docs/industry/sources/community/2026-11-01-heikafei-personal-agent-panorama" >}})（100 万个 dots）；[中金研报]({{< relref "/docs/industry/sources/community/2026-11-04-cicc-personal-agent-outlook" >}})（平台型变现）。
- 2026-12 补充：[dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}})（Plus 与 Enterprise 计费）；[推出 ChatGPT Wallet]({{< relref "/docs/dots/sources/official/2026-11-13-introducing-chatgpt-wallet" >}})（Wallet 的商业意图）；[ChatGPTforce 发布]({{< relref "/docs/dots/sources/official/2026-12-02-chatgptforce" >}})（Salesforce 合作、广告信号）；[Holiday Extras 客户故事]({{< relref "/docs/dots/sources/official/2026-11-16-holiday-extras-dots" >}})（Holiday Extras）；[B2A 经济：智能体购物]({{< relref "/docs/industry/sources/community/2026-11-23-b2a-economy-how-agents-buy" >}})（a16z 购物测试）；[UC Today 11-18]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}})（客户证据）。
- 2026-12-05 补充：[Enterprise 默认开启 dots]({{< relref "/docs/dots/sources/media/2026-12-02-the-new-stack-dots-plus-enterprise" >}})（Enterprise 计费、媒体利益关系）；[信用卡黑五购物对照]({{< relref "/docs/industry/sources/media/2026-12-03-merkle-muse-dots-holiday-shopping-test" >}})（Merkle 黑五测试的品牌视角）。
- 2026-12-05 补充：[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})（Enterpret 截至 11-29 的声量与口碑、用量未披露）；[王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}})（母产品用户数不等于 dots 用户数）；[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})（订阅捆绑的成本判断）。
