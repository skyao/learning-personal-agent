---
title: "Grok Bot：模型"
linkTitle: "模型"
weight: 70
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  Grok Bot 不绑定单一模型，由系统为每个任务挑选后端模型（xAI 第一方模型或子处理方名单上的第三方模型）。用户看不到、选不了，也屏蔽不了某个模型。具体用的是哪个模型，第三方说法互相矛盾：有说 Grok 4.7 的，也有说 Claude Opus 5.5 的。
---

## 概要

- 官方帮助文档与两套官方文档（cursor.com、docs.x.ai）一致写明：Grok Bot「不绑定单一模型」，对每个任务使用「最有可能带来最佳结果」的后端模型，可能是 xAI 第一方模型，也可能是子处理方名单上的第三方模型。同一用户的不同请求可能用到不同模型。
- 用户无法查看、指定或屏蔽模型，设置里没有模型选择器。用量与支出统一记作 Grok Bot 用量，不按模型拆分。团队在 Cursor 中设置的模型允许列表、屏蔽列表对 Grok Bot 不生效。
- 官方资料中唯一点名的第三方模型是 Opus 5.5：帮助文档答复称，任务路由到 Opus 5.5「不会改变你每个 token 的成本」。
- 具体由哪个模型驱动，第三方说法并存且互相矛盾：Grok 4.7（AI for Mortals、湾区OPC指南、AI问消）、Claude Opus 5.5（程序员鱼皮转述团队成员），以及「官方未说明」（Top5Apps、iThome）。资料库中没有官方的模型分配比例或规则。
- 模型之外还有两层专门分工：编码交给 Cursor 内的专用编码运行框架；有风险的操作在执行前由独立的审查模型（Auto-review）评估。
- 截至 2026-12-11 的资料仍不点名型号。12 月的更新日志出现了「Auto」、所有者的模型、默认模型、Private Inference 与「标准模型」等说法（v1.10.0、v1.10.2），提示内部存在按用户或团队指定模型的状态，但 FAQ 仍写没有模型选择器，资料不足以说明两者关系。12-10 改版的安全文档不再写不保证固定供应商集合的那句话。Bloomberg 记者发现 Grok 比其他产品更快触及每周上限，并举例说不能像 Gemini 那样按任务指定模型（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})、[docs.x.ai 常见问题]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-faq" >}})、[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})）。
- 12 月下旬仍不点名型号。v1.13.1（12-18）写明，Bot 的模型对账户不可用或服务太忙时，会换另一个模型作答，而不是让该轮次失败（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）；12-31 的一份实测也写「应用没有说明底层模型」（[Kingy：多 Bot 决策测试]({{< relref "/docs/grok-bot/sources/community/2026-12-31-grok-bot-sponsorship-test" >}})）。

## 每个任务由系统选模型，用户不可见、不可选

据官方帮助文档（截至 2026-11-05 的资料），模型选择完全由系统负责：

| 问题 | 官方答复 | 资料 |
| --- | --- | --- |
| 用什么模型 | 不绑定单一模型；每个任务使用最可能取得最佳结果的后端模型，可能是 xAI 第一方模型，也可能是子处理方名单上的第三方模型；同一用户的不同请求可能不同 | [帮助：Grok Bot 用哪些模型]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-models" >}})、[安全文档]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-security" >}})、[docs：数据与隐私]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-data-and-privacy" >}}) |
| 能否自选 | 不能。没有模型选择器，用户「不能被路由到某个特定模型，也不能被路由离开某个特定模型」 | [帮助：Grok Bot 用哪些模型]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-models" >}})、[docs.x.ai 常见问题]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-faq" >}}) |
| 能否看到所用模型 | 不能。用量与支出界面统一记作 Grok Bot 用量 | [帮助：Grok Bot 用哪些模型]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-models" >}}) |
| 团队模型策略 | Cursor（12-10 版文档改称 Grok Build）的模型允许列表或屏蔽列表对 Grok Bot 不生效；设有允许列表的团队启用时会看到通知；合同限制子处理方的客户需联系客户团队 | [安全文档]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-security" >}})、[docs.x.ai 常见问题]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-faq" >}}) |
| 模型集合是否固定 | 11-05 版安全文档写明不保证固定的供应商集合，服务组合可能随时间变化；12-10 改版后的安全总览与数据与隐私子页不再有这句话，只写请求发往第一方模型或子处理方名单上的提供方 | [安全文档]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-security" >}})、[docs：数据与隐私]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-data-and-privacy" >}}) |
| 成本 | 路由到 Opus 5.5 不会改变每个 token 的成本 | [帮助：Grok Bot 用哪些模型]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-models" >}}) |
| 提供方如何处理数据 | 零数据保留：提供方不保留提示词或输出，也不在其上训练，但「可能做滥用检查，并保留被标记的内容以供调查」 | [docs：数据与隐私]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-data-and-privacy" >}}) |

docs.x.ai 上的另一套文档说法相同，把第一方模型称为「SpaceXSI 的第一方模型」（[docs.x.ai 常见问题]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-faq" >}})）。面向企业的推理钩子（inference hooks）会把每次模型请求发给客户自己的安全服务器，请求帧中的 `model` 字段是「Cursor 模型标识符」。文档特意说明该字段只用于报表，不要用于允许列表（[推理钩子文档]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-inference-hooks" >}})）。这与不承诺固定模型集合的口径一致。

更新日志中有两条体现了按地区和按安全过滤切换模型：

- v0.70.2（2026-10-11）：「当模型在你的地区不可用时，回合会停止并解释原因，Bot 会回退到 Grok」。
- v0.77.0（2026-10-26）：「当安全过滤器停止计算机任务时，Bot 会先在另一个模型上重试，然后再请你完成该步骤」。

（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）

用户实测普遍注意到不能选模型。Claire Vo 在发布初期的上手评测中认为，这让 Grok Bot 开箱即用，但可控性低：「你不能选择底层模型，也无法深入其配置的细节」。她还称模型的个性有她所说的「Claude Slop」，即「没有感觉」（[How I AI 评测]({{< relref "/docs/grok-bot/sources/community/2026-08-18-chatprd-claire-vo-grokbot" >}})）。Archieli 则把同一点看作优点：用户「不需要选择模型，也不需要主动配置 agent 的协作」（[Archieli]({{< relref "/docs/industry/sources/community/2026-11-11-archieli-grok-bot-work-mode" >}})）。

## 第三方对「用哪个模型」说法不一

| 说法 | 来源 | 说明 |
| --- | --- | --- |
| 运行于 Grok 4.7 | [AI for Mortals（Pat Simmons，10-06）]({{< relref "/docs/industry/sources/community/2026-10-06-pat-simmons-grok-muse-dots" >}}) | 作者对 Grok 4.7 的评价：「人们不太喜欢它，包括我」 |
| 自研 Grok 4.7，「中规中矩」 | [湾区OPC指南（10-23）]({{< relref "/docs/industry/sources/community/2026-10-23-wanqu-opc-how-to-choose" >}})、[AI问消（11-09）]({{< relref "/docs/industry/sources/community/2026-11-09-aiwenxiao-personal-agent-family-tree" >}}) | 选购指南式的评价，未给出处 |
| 由 Claude Opus 5.5 驱动 | [程序员鱼皮（10-12）]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}}) | 转述：10 月 7 日马斯克在 X 上宣布 Grok Bot 会为每个任务选择最合适的后端模型，点名 Claude Opus 5.5、Midjourney 和 Suno；又称团队成员透露「所有 Bot 都会由 Claude Opus 5.5 驱动」。资料库中没有这条 X 帖的原文 |
| 官方未说明是否运行 Grok 4.7 | [Top5Apps（11-01）]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}}) | 称 SpaceXAI 只说 Grok 4.7 经过训练，能「原生理解 Grok Bot 框架（harness）」；12-11 版仍是这一说法 |
| 官方未公开绑定单一模型，由 Cursor 管理模型选择 | [iThome（10-02）]({{< relref "/docs/industry/sources/media/2026-10-02-ithome-five-proactive-agents" >}}) | 与官方帮助文档的说法一致 |

几种说法并不完全互斥：官方的机制是按任务混用第一方和第三方模型，因此「用 Grok 4.7」和「用 Opus 5.5」都可能只描述了一部分请求。各方没有给出比例，资料也不足以判断哪种说法更接近实际。

Claire Vo 8 月评测的是同期的 Grok 4.6（标题写 Grok 4.6，正文写作「Groq 4.6」），认为它「在创意设计任务上」表现好。但她没有说明 Grok Bot 用的就是 4.6（[How I AI 评测]({{< relref "/docs/grok-bot/sources/community/2026-08-18-chatprd-claire-vo-grokbot" >}})）。

湾区OPC指南与 AI问消都认为，Grok Bot（以及 Muse）绑定自家模型，一旦 GPT 或 Claude 拉开差距，用户无法更换。这与官方按任务混用第三方模型的说明不符。推断：这类说法可能把 Grok 品牌等同于 Grok 模型，没有参考帮助文档。

## 编码、审查与客服：模型之外的专门分工

- **编码交给 Cursor**：官方入门指南称 Grok Bot「并不写代码」，而是生成提示词，发给「位于 Cursor 内部的一个专用编码运行框架」（[入门 101]({{< relref "/docs/grok-bot/sources/official/2026-09-11-guide-grok-bot-101" >}})）。Datawhale 的综述也把它描述为外层 Bot 调度 Cursor 云端 Agent（[Datawhale]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})）。
- **独立审查模型**：12-10 版安全总览写明「Auto-review 是一个独立的模型」，12-08 的审批与自动审查子页称它是「第二个模型」，在 shell 命令、连接器调用、计算机使用、对例程的更改，以及启动 Cloud Agent 或子智能体之前检查，决定放行、询问用户或阻止（[安全文档]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-security" >}})、[docs：审批与自动审查]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-approvals-and-auto-review" >}})）。11-05 版的范围写作应用调用、计算机使用、自动化写入和委派，并说明它审查即将执行的操作而不是用户的提示词。子页提醒自动审查「是模型的判断」，应与网络策略、连接器策略、推理钩子等不依赖模型的设置搭配。详见[安全](../security/)。
- **客服场景的训练**：xAI 的客服实践文章称「我们在超过一百万次客户互动上训练了 Grok Bot」，用来学习回复语气。为控制令牌开销，他们还对常见工单做了分类（[客服实践]({{< relref "/docs/grok-bot/sources/official/2026-09-22-grok-bot-customer-support" >}})）。文中没有说明这里的「训练」是指模型训练，还是提示词与知识库的配置。

## 上下文窗口与改进机制（转述演讲）

Peter Piekarczyk 的博客文章大部分转述自 Cursor 的 Lee Robinson 关于 Grok Bot 实现方式的演讲，演讲没讲到的部分由作者凭经验补充（收录说明已写明）。文中称：

- 主智能体的上下文窗口「大约是 200K token」，对比 Codex 和 Claude「大约是 1M，但可配置」；
- 改进分两个循环：内循环每天运行，修复运行框架、提示词等，再用 eval 检查；外循环「每月或每几个月」运行一次，「用收集到的失败案例训练新模型」。

（[给 Grok Bot 发消息时实际发生了什么]({{< relref "/docs/grok-bot/sources/community/2026-10-14-peterp-what-happens-when-you-message" >}})）

这两点是转述，官方资料中没有对应说明。外循环训练出的是哪一家的模型，文中也没有说。

## 生成类能力

更新日志显示，v0.75.2（2026-10-22）起，Bot 可以「根据描述或你分享的图片创建视频」（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。程序员鱼皮做了实测：

- Bot 坚持不生成真实人物的照片；
- 根据 20 个帖子生成了一条「60 多秒的竖屏视频」，但原计划的中文配音因「中文语音服务连接失败」，最后交付的是无声版本。

（[程序员鱼皮]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})）

资料没有说明图像、视频、语音分别由哪个模型或服务提供。

## 2026-11 的资料：仍不点名模型

2026-11-28 增量的 20 篇资料都没有给出 Grok Bot 用的模型型号。相关的只有几处：

- **1.0 发布稿**只说浏览器使用和文档写作更快、更可靠，完成任务所需的资源减少（[Grok Bot 1.0 发布]({{< relref "/docs/grok-bot/sources/official/2026-11-11-grok-bot-1-0" >}})）。
- **「Grok Bot 如何工作」文档**写明 Bot 可以把编码工作交给 Cursor Cloud Agents，结果附在回复里（[文档：Grok Bot 如何工作]({{< relref "/docs/grok-bot/sources/official/2026-11-23-xai-docs-how-grok-bot-works" >}})），与前文编码交给专用运行框架的说法一致。
- **The X Subscription 发布稿**说的是 Grok 模型用量池在 Grok 和 Cursor 之间共享；第三方模型在 Premium 及以上档位「仍可在 Cursor 中使用」，按 API 标价单独计费（[The X Subscription 发布]({{< relref "/docs/grok-bot/sources/official/2026-10-12-x-subscription" >}})）。这条说的是 Cursor，没有说 Grok Bot 能否用第三方模型或如何计费。
- **Latent Space 的作者**在 beta 期称 Grok Bot 没有模型选择器，「Grok Bot 在幕后做路由决定」，想为简单工作选小而快的模型而做不到（[Latent Space 五天体验]({{< relref "/docs/grok-bot/sources/community/2026-09-05-latent-space-five-days-grok-bot" >}})）。他的办法是在 Bot 的虚拟机里装上 Claude Code、Codex 和 Grok Build CLI，让一个「智能体工程师」Bot 按任务分派：视觉、设计和前端给 Claude Code，调试和细致读码给 Codex，简单任务给 Grok Build CLI。这是用户自己在 Bot 的计算机上搭的路由，不是 Grok Bot 自身的模型选择。

2026-11 下旬的两篇对照同样没有点名：Offhand 的模型一格写「未说明；由 Cursor 选择」（[Offhand：五款并排对照]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}})）；AI Engineer Insights 转述官方安全页，称每个请求路由到第一方或第三方模型，所用模型不显示（[AI Engineer Insights：Muse 的 9 款替代品]({{< relref "/docs/industry/sources/media/2026-11-25-meta-muse-alternatives-9-agents" >}})）。核心团队访谈只提到「模型团队和框架团队」在考虑安全，也没有说用哪个模型（[YC 核心团队访谈]({{< relref "/docs/grok-bot/sources/media/2026-11-14-rise-of-ai-coworkers" >}})）。

截至 2026-12-03 收集的资料仍没有点名。2026-12-01 重抓的 Teams 与 Enterprise 文档在部署清单里只写「Grok Bot 管理模型选择」（[文档：Teams 与 Enterprise]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-teams" >}})）。第三方对照都按官方 FAQ 复述：Secmunch 把「没有模型选择器」列为缺点（[九款智能体比价]({{< relref "/docs/industry/sources/media/2026-11-29-secmunch-nine-agents-priced" >}})），AIMultiple 写 Cursor 为每项任务挑选模型、文档未指明具体模型（[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})），Chase Keating 写 Bot 会自己选择模型，「包括第三方模型」（[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})）。AgentMsgr 归纳 X 上 91 条正面评测，「回答质量」是最常提到的主要优点（15 条），同时认为写成品文档或编写软件方面「Claude 更强」（[AgentMsgr 深度评测]({{< relref "/docs/grok-bot/sources/community/2026-11-10-grok-bot-review-agentmsgr" >}})）；这是该站对帖子的归纳和自身看法，不涉及 Grok Bot 用的是哪个模型。

## 2026-12 的资料：更新日志出现模型可用性与 Private Inference

截至 2026-12-11 收集的资料仍没有点名型号。12-10 版 FAQ 照旧写「没有模型选择器」，第一方模型写作「SpaceXSI 的第一方模型」（[docs.x.ai 常见问题]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-faq" >}})）；12-10 改版的安全总览 FAQ 对「我们能限制 Grok Bot 使用哪些模型吗？」的回答仍是不能（[安全文档]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-security" >}})）。

更新日志 11 月中至 12 月的几条与模型有关（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）：

- v1.2.0（11-16）：浏览器和桌面任务不再因「你所在地区不提供该模型」的错误而停止，Bot 会切换到可用的模型。这延续了 v0.70.2 的地区回退。
- v1.10.0（12-09）：团队或组织的 Private Inference 被锁定时，每位成员都会使用它；同一版的「移除」一栏写「已纳入的成员无法切回标准模型」。资料库里没有其他资料解释 Private Inference 是什么。
- v1.10.2（12-10）：「当某个模型对你不可用时，拒绝信息会点名该模型；Auto 则会说它找不到可用的模型」；所有者的模型对队友不可用时，队友发给 Team Bot 的消息会得到默认模型的回复，模型故障转移时 Bot 会继续回答。

推断：「Auto」「所有者的模型」「默认模型」「标准模型」这些说法，说明 Grok Bot 内部至少存在按用户或按 Bot 指定模型的状态，可能还有一个可选的 Auto 模式，与 FAQ「没有模型选择器」并不完全一致。资料没有说明这些设置是否对用户开放、在哪里设置，这里只能存疑。

用户和媒体的抱怨仍集中在不能选模型。Bloomberg 记者称，「与 Gemini 不同，我没办法告诉 Grok 在某个特定任务上使用哪个模型」，理想情况是简单的事用更小更便宜的模型；这是记者解释 Grok 比其他产品更快触及每周上限时举的例子，缓解办法是把希望它怎么做写清楚，减少试错（[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})）。Vaul Labs 的作者也写道「我不能为每个智能体选择用哪个模型」（[四款并行两周体验]({{< relref "/docs/industry/sources/community/2026-12-10-vaullabs-fall-for-grokbot" >}})）。

12 月的第三方对照表多数照官方口径写：维络曲线写「自動選擇，介面不顯示模型」，同一表中 Duet 写 Claude Opus 5.5、Dots 写 GPT-6 Astra、Gemini Tasks 写 Gemini 4 Hydrogen（[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})）；NeatRead 的模型一栏只写「xAI 的 Grok 模型」，它的 Grok Bot 部分是案头整理（[NeatRead 四款实测对照]({{< relref "/docs/industry/sources/community/2026-12-12-neatread-duet-dots-muse-grok" >}})）。Top5Apps 12-11 版仍称 SpaceXAI 没有说 Bots 是否运行 Grok 4.7（[5 款智能体 11 月评测]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})）。

## 2026-12 下旬：模型不可用时自动换用

更新日志又有三处与模型有关（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）：

- v1.11.3（12-14）：团队的模型设置阻止某个轮次所用的模型时，改用 Bot 常用的模型。
- v1.13.1（12-18）：「当你的 Bot 的模型对你的账户不可用，或服务太忙时，Bot 会用另一个模型作答，而不是让该轮次失败。」
- 同一版：使用 Grok 且在 15 分钟内再次运行的例程，会从上一次运行继续。

推断：第一条说明团队的模型设置在某些轮次上会影响 Grok Bot，与 12-10 版安全文档不能限制模型的答复不完全一致；第三条的「使用 Grok」说明例程也可能使用非 Grok 模型。换用模型提高了可用性，代价是同一任务前后可能由不同模型完成，而资料没有说明用户是否会得到提示。

第三方一侧没有新的型号证据。Kingy 12-30 测试 1.17.0 与 1.16.0，记录中写明应用没有说明底层模型，思考设置也未记录（[Kingy：多 Bot 决策测试]({{< relref "/docs/grok-bot/sources/community/2026-12-31-grok-bot-sponsorship-test" >}})）。Ken Mazaika 把不用挑模型看作「既是优点也是缺点」，大体上是优点（[第三个智能体]({{< relref "/docs/grok-bot/sources/community/2026-12-29-grokbot-third-agent-review" >}})）；他写 Grok Bot 用的是 Grok 模型，这是用户的理解，没有官方依据。

## 资料缺口

- 第一方模型的名称与版本（Grok 4.7 是否、何时用于 Grok Bot），以及第一方与第三方模型的分配规则或比例。
- 马斯克 10 月 7 日关于后端模型选择的 X 帖原文；「所有 Bot 都会由 Claude Opus 5.5 驱动」的一手出处。
- 子处理方名单中实际涉及模型的供应商。
- 上下文窗口、失败案例训练等实现细节的官方说明，以及 Lee Robinson 演讲的原始记录。
- 图像、视频、语音生成所用的模型或服务。
- 更新日志 v1.10.0 至 v1.10.2 提到的 Private Inference、Auto、所有者的模型、默认模型分别指什么，用户能否设置，与 FAQ「没有模型选择器」如何对应。
- 12-10 改版后的安全文档是否仍不承诺固定的模型供应商集合（新版不再写这一句）。
- 自动换用模型时是否告知用户、换成哪个模型；团队模型设置对 Grok Bot 的实际影响（文档与更新日志说法不完全一致）。

## 主要资料

**官方**

- [帮助：Grok Bot 用哪些模型]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-models" >}})：模型选择机制、不可选、用量统计、Opus 5.5 成本答复
- [安全文档]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-security" >}})：第一方与子处理方模型、团队允许列表不生效、Auto-review 审查模型（12-10 改版为安全总览）
- [docs.x.ai 常见问题]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-faq" >}})：另一套文档中的相同说法（SpaceXSI 模型）
- [推理钩子文档]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-inference-hooks" >}})：`model` 字段只用于报表
- [更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})：地区回退到 Grok、安全过滤后换模型重试、视频生成
- [入门 101]({{< relref "/docs/grok-bot/sources/official/2026-09-11-guide-grok-bot-101" >}})：编码交给 Cursor 编码运行框架
- [客服实践]({{< relref "/docs/grok-bot/sources/official/2026-09-22-grok-bot-customer-support" >}})：在一百万次客户互动上训练

**媒体**

- [iThome]({{< relref "/docs/industry/sources/media/2026-10-02-ithome-five-proactive-agents" >}})：由 Cursor 管理模型选择

**社区**

- [How I AI 评测]({{< relref "/docs/grok-bot/sources/community/2026-08-18-chatprd-claire-vo-grokbot" >}})：不能选模型、模型个性
- [给 Grok Bot 发消息时实际发生了什么]({{< relref "/docs/grok-bot/sources/community/2026-10-14-peterp-what-happens-when-you-message" >}})：200K 上下文、内外循环（转述演讲）
- [程序员鱼皮]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})：Opus 5.5 说法、视频生成实测
- [AI for Mortals]({{< relref "/docs/industry/sources/community/2026-10-06-pat-simmons-grok-muse-dots" >}})、[湾区OPC指南]({{< relref "/docs/industry/sources/community/2026-10-23-wanqu-opc-how-to-choose" >}})、[AI问消]({{< relref "/docs/industry/sources/community/2026-11-09-aiwenxiao-personal-agent-family-tree" >}})：Grok 4.7 说法
- [Top5Apps]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})：官方未说明是否运行 Grok 4.7
- [Archieli]({{< relref "/docs/industry/sources/community/2026-11-11-archieli-grok-bot-work-mode" >}})、[Datawhale]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})：用户视角的不需选模型、外层 Bot 调度 Cursor

**2026-11-28 增量**

- [Grok Bot 1.0 发布]({{< relref "/docs/grok-bot/sources/official/2026-11-11-grok-bot-1-0" >}})、[文档：Grok Bot 如何工作]({{< relref "/docs/grok-bot/sources/official/2026-11-23-xai-docs-how-grok-bot-works" >}})、[The X Subscription 发布]({{< relref "/docs/grok-bot/sources/official/2026-10-12-x-subscription" >}})：1.0、编码委派与订阅中的模型说法。
- [Latent Space 五天体验]({{< relref "/docs/grok-bot/sources/community/2026-09-05-latent-space-five-days-grok-bot" >}})：无模型选择器与用户自建的编码路由。

**2026-11-30 增量**

- [Offhand：五款并排对照]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}})、[AI Engineer Insights：Muse 的 9 款替代品]({{< relref "/docs/industry/sources/media/2026-11-25-meta-muse-alternatives-9-agents" >}})、[YC 核心团队访谈]({{< relref "/docs/grok-bot/sources/media/2026-11-14-rise-of-ai-coworkers" >}})：均未点名模型。

**2026-12-13 增量**

- [docs：数据与隐私]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-data-and-privacy" >}})、[docs：审批与自动审查]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-approvals-and-auto-review" >}})：12-08 数据与隐私、审批与自动审查子页中的模型提供方与 Auto-review。
- [更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})：v1.2.0、v1.10.0、v1.10.2 中的模型可用性、Private Inference 与默认模型。
- [Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})、[四款并行两周体验]({{< relref "/docs/industry/sources/community/2026-12-10-vaullabs-fall-for-grokbot" >}})：不能按任务选模型的使用体验。
- [个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})、[NeatRead 四款实测对照]({{< relref "/docs/industry/sources/community/2026-12-12-neatread-duet-dots-muse-grok" >}})：12 月对照表中的模型一栏。

**2027-01-01 增量**

- [更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})：v1.11.3、v1.13.1 的模型换用与例程续跑。
- [Kingy：多 Bot 决策测试]({{< relref "/docs/grok-bot/sources/community/2026-12-31-grok-bot-sponsorship-test" >}})、[第三个智能体]({{< relref "/docs/grok-bot/sources/community/2026-12-29-grokbot-third-agent-review" >}})：第三方对底层模型与模型选择的记录。
