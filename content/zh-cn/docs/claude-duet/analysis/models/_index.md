---
title: "Claude Duet：模型"
linkTitle: "模型"
weight: 70
analyzedAt: 2027-01-01
sourcesUntil: 2027-01-01
description: >
  Claude Duet 默认运行 Claude Opus 5.5。研究预览期间用户不能选模型和投入程度；2026-12-10 起 Max、Ultra 与多数 Team Premium 席位可切到 Claude Fable 5.2 或选投入程度，12-21 起 Pro 也可以选模型和投入程度，Team 由组织设置决定；官方示例图中的模型已是 Opus 5.6。简报、定期检查和定时任务仍用 Duet 的默认设置。
---

## 概要

- Duet 从发布起就围绕 Claude Opus 5.5 设计，官方把它的卖点放在模型的「判断力」上；2026-12-10 的发布文和产品页仍写默认运行 Opus 5.5（[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})、[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})、[产品页]({{< relref "/docs/claude-duet/sources/official/2026-11-05-product-page" >}})）。
- 研究预览期间没有模型选择器，也没有投入程度选择器（[Aakash 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-31-aakash-claude-duet-review" >}})、[No Code MBA：初次设置]({{< relref "/docs/claude-duet/sources/community/2026-11-11-nocode-mba-duet-review" >}})）。12-21 起模型与投入程度的选择放开到 Pro、Max、Ultra，Team 须组织设置允许，可见的模型取决于套餐和组织设置（[可选模型与 effort]({{< relref "/docs/claude-duet/sources/official/2026-12-21-choose-model-effort" >}})）。在此之前，12-10 版帮助页按套餐与席位区分：Pro 与 Team Standard 席位固定 Opus 5.5，由 Duet 决定投入多少；Max、Ultra 与多数 Team Premium 席位可在设置中切到 Claude Fable 5.2 或选投入程度，代价是限额消耗更快（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。
- 选定的模型只作用于用户聊天和任务中的步骤：据 ComputingForGeeks 引述的设置页，简报、定期检查和定时任务使用 Duet 的默认设置；CyberQ 在 Max 账号上看到同样的说明（[Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}})、[CyberQ 台湾注入实测]({{< relref "/docs/claude-duet/sources/media/2026-12-11-cyberq-taiwan-prompt-injection-test" >}})）。据 ComputingForGeeks 引述的 Team 管理 FAQ，Duet 也不使用组织设定的默认模型。
- 用户对模型的评价集中在判断力和语气上：有人觉得 Duet 有时比 Claude 应用里的 Opus 5.5 更聪明，也有人觉得它神经过敏、过于顺从（[Duet 三周长测]({{< relref "/docs/claude-duet/sources/community/2026-11-15-claude-duet-three-week-test" >}})、[Duet 对 Dots]({{< relref "/docs/industry/sources/media/2026-12-08-claude-duet-vs-chatgpt-dots-engadget" >}})、[两周使用 Duet：幕僚长频道]({{< relref "/docs/claude-duet/sources/community/2026-12-07-duet-two-week-test" >}})）。资料中没有 Duet 内 Opus 5.5 与 Fable 5.2 的对照实测。

## 默认 Opus 5.5：从围绕它设计到默认运行

| 日期 | 说法或变化 | 资料 |
| --- | --- | --- |
| 2026-10-21 | 发布文称围绕 Claude Opus 5.5 设计了 Duet，让它能判断什么需要用户、什么可以等待 | [推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}}) |
| 2026-10-31 至 12-02 | 用户报告应用不提供模型选择器，也没有投入程度选择器；日文实测者引官方帮助写「无法选择模型」 | [Aakash 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-31-aakash-claude-duet-review" >}})、[No Code MBA：初次设置]({{< relref "/docs/claude-duet/sources/community/2026-11-11-nocode-mba-duet-review" >}})、[入门提示词 32 条提案]({{< relref "/docs/claude-duet/sources/community/2026-12-02-libecity-duet-32-proposals" >}}) |
| 2026-11-14 | 据 DEV Community 转述，Mike Krieger 称「Opus 5.5 是我们第一个具备判断力、能以正确方式主动行动的模型」 | [DEV：先开口的控制权]({{< relref "/docs/claude-duet/sources/community/2026-11-14-devto-claude-duet-control" >}}) |
| 2026-11-27 | 社区站 All Things Duet 发文解说 Claude Fable 5.2 与 Mythos 5.2，标题为「为什么 Duet 仍在 Opus 5.5 上运行」（文章本身未收录，只见于站点目录） | [Duet 运营站点案例]({{< relref "/docs/claude-duet/sources/community/2026-11-16-duet-runs-all-things-duet" >}}) |
| 2026-12-07 | 推广额度页更新：Max 与 Ultra 的推广额度自 12-07 起覆盖 Duet 内的 Claude Fable | [帮助：推广额度]({{< relref "/docs/claude-duet/sources/official/2026-11-23-help-promotional-credit" >}}) |
| 2026-12-10 | 发布文与产品页改写为默认运行 Opus 5.5；帮助页按套餐与席位开放 Fable 5.2 与投入程度选择 | [工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})、[产品页]({{< relref "/docs/claude-duet/sources/official/2026-11-05-product-page" >}})、[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}}) |
| 2026-12-21 | Pro、Max、Ultra 与组织允许的 Team 都可在设置中选模型和投入程度；更新日志的示例图显示模型为 Opus 5.6、投入程度为 Default | [可选模型与 effort]({{< relref "/docs/claude-duet/sources/official/2026-12-21-choose-model-effort" >}}) |

12-10 的官方说法有两种侧重：产品页称 Opus 5.5 是「我们以判断力见长的模型」（[产品页]({{< relref "/docs/claude-duet/sources/official/2026-11-05-product-page" >}})）；发布文称它在漫长复杂的项目中能保持上下文，是「我们面向知识工作和 computer use 最强的日常主力」（[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})）。DevelopersIO 转述 12-10 公告也写「默认模型为 Claude Opus 5.5」（[Duet联动Claude Code实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-developersio-duet-claude-code" >}})）。12 月中旬以前的第三方对照表一律把 Duet 的模型列为 Opus 5.5（[四款横评：谁值得付费]({{< relref "/docs/industry/sources/community/2026-12-02-dots-muse-duet-grok-bot-compared" >}})、[三产品技术比较]({{< relref "/docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison" >}})、[Duet 对 Dots 创始人实测]({{< relref "/docs/industry/sources/community/2026-12-07-claude-duet-vs-openai-dots-nikhil-shukla" >}})）；Velocity Curve 12-19 版已改为「可自選，選項依方案而定」，并写 Claude Opus 5.6 与 Sonnet 5.6 陆续加入（[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})）。

推断：12-07 的推广额度页已提到 Duet 内的 Claude Fable，说明 Max 与 Ultra 用户在 12-10 帮助页改写之前就可能已能在 Duet 中用 Fable；资料中没有 Fable 选项具体上线日期的说明。

## 12-21 起 Pro 也能选模型

12-21 的更新日志称，用户可以在设置中为 Duet 选择模型和投入程度，选择「会应用到由你发起的聊天和任务」；Pro、Max、Ultra 都可以选，Team 在组织设置允许时可以选，「你看到的模型取决于你的套餐和组织设置」（[可选模型与 effort]({{< relref "/docs/claude-duet/sources/official/2026-12-21-choose-model-effort" >}})）。这推翻了 12-10 版帮助页中 Pro 固定 Opus 5.5 的规定。

更新日志没有列出各套餐可选的模型。能看到的线索有两条：示例图的模型一栏显示 Opus 5.6，投入程度一栏显示 Default（[可选模型与 effort]({{< relref "/docs/claude-duet/sources/official/2026-12-21-choose-model-effort" >}})）；Velocity Curve 12-19 版的对照表称 Opus 5.6 与 Sonnet 5.6 陆续加入（[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})，第三方整理）。示例图的说明文字与此前用户看到的一致：简报、检查和定时任务用 Duet 的默认设置，它们在聊天里发帖或处理任务的那一步才可以用选定的模型（[可选模型与 effort]({{< relref "/docs/claude-duet/sources/official/2026-12-21-choose-model-effort" >}})）。

12-22 的 Analytics Vidhya 实测仍写 Pro 与 Team Standard 使用 Opus 5.5（[Analytics Vidhya 实测]({{< relref "/docs/claude-duet/sources/community/2026-12-22-analytics-vidhya-review" >}})），Android Police 12-20、英国买家指南 12-28 也仍把 Duet 写作运行 Opus 5.5（[Android Police 取代 Gemini]({{< relref "/docs/claude-duet/sources/media/2026-12-20-android-police-replacing-gemini" >}})、[英国买家指南]({{< relref "/docs/industry/sources/community/2026-12-28-uk-buyers-guide" >}})）。前一条已与 12-21 的更新日志不符；后两条说的是默认模型，默认是否已随 Opus 5.6 改变，官方没有说明。

推断：选择权放开到 Pro，时间在推广额度 2027-01-08 结束之前。额度结束后 Duet 与聊天共用套餐限额，能自选模型和投入程度，等于让 Pro 用户自己控制消耗；但消耗里由后台任务产生的部分用默认设置，选模型管不到（见[开放与价格]({{< relref "/docs/claude-duet/analysis/access-pricing" >}})的空闲消耗实测）。

## 12-10 版帮助页：按套餐与席位区分

| 套餐或席位 | 模型 | 投入程度 | 资料 |
| --- | --- | --- | --- |
| Pro、Team Standard 席位 | 固定 Claude Opus 5.5 | 由 Duet 决定 | [帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}}) |
| Max、Ultra、多数 Team Premium 席位 | 可在设置中切到 Claude Fable 5.2 | 可自选 | [帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}}) |

帮助页写明「Fable 和更高程度会更快地使用你的限额」，用量一节也把 Fable 5.2 和更高投入程度与构建财务模型、幻灯片这类大任务并列为耗量较多的情形（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。哪些 Team Premium 席位不能切换，帮助页没有说明。CyberQ 在台湾开放首日用 Max 账号实测，设置中的模型可选、预设为 Opus 5.5（[CyberQ 台湾注入实测]({{< relref "/docs/claude-duet/sources/media/2026-12-11-cyberq-taiwan-prompt-injection-test" >}})）。ComputingForGeeks 的说法是可切换的席位能把「它们启动的聊天和任务」切到 Fable（[Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}})）。

Fable 的用量计费见[开放与价格]({{< relref "/docs/claude-duet/analysis/access-pricing" >}})：12 月的推广额度在 Max、Ultra 与 Team Premium 席位上覆盖 Duet 内的 Fable，Pro 与 Team Standard 席位上的 Fable 不覆盖，官方称「Claude Fable 消耗此额度的速度更快」（[帮助：12 月推广额度]({{< relref "/docs/claude-duet/sources/official/2026-12-10-help-promotional-credit-december" >}})）。

## Team 不用组织的默认模型

据 ComputingForGeeks 引述 Team 管理页面的 FAQ，Duet「不使用你所在组织的默认模型」，限制模型的组织必须给成员提供最新的两个 Opus 版本（[Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}})）。这份 FAQ 本身未收录，已收的官方帮助页没有这两句。

推断：Duet 与组织的模型策略脱钩，而又要求保留最新两个 Opus 版本，说明 Duet 依赖 Opus 系列运行，组织无法把它降到其他模型上。

## 简报、定期检查和定时任务用默认设置

ComputingForGeeks 引述 Duet 设置页：「简报、定期检查（check-ins）和定时任务使用 Duet 的默认设置」，在聊天里发帖或在任务中工作的步骤才可以用选定的模型（[Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}})）。CyberQ 的 Max 账号设置页说明相同（[CyberQ 台湾注入实测]({{< relref "/docs/claude-duet/sources/media/2026-12-11-cyberq-taiwan-prompt-injection-test" >}})）。

从 Duet 启动的 Claude Code 会话：DevelopersIO 实测中，Duet 内打开的会话底部显示模型为「Opus 5.5・中」，权限模式为「自动」（[Duet联动Claude Code实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-developersio-duet-claude-code" >}})）。有用户报告在 Duet 中把模型切到 Fable 后，新开的 Claude Code 会话仍是 Opus 5.5；当时他的 Fable 每周限制已用完，无法判断是额度用尽后退回 Opus，还是 Duet 开的会话本来就不继承 Duet 的模型设定（[Coolkid Duet 实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-coolkid-duet-review" >}})）。11 月推广额度不覆盖 Duet 发起的 Claude Code 会话（[帮助：推广额度]({{< relref "/docs/claude-duet/sources/official/2026-11-23-help-promotional-credit" >}})）。

推断：后台主动工作（简报、检查）是用户没有在场发起的消耗，固定用默认设置可以控制成本，也使 Fable 的额外消耗只发生在用户主动发起的工作中。这是依据上述设置页说明的推断，官方没有解释原因。

## 安全检查不依赖主模型

官方称 Duet 的重要操作检查建立在 Claude Code 的 auto mode 分类器之上，敏感信息的安全分类器「独立于主模型运行」，审批卡与检查位于模型之外（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）。也就是说，切换到 Fable 不改变这些检查的运作方式。分类器与审批的细节见[安全]({{< relref "/docs/claude-duet/analysis/security" >}})。

## 用户与媒体对模型表现的评价

- **判断力**：有用户称 Opus 5.5 驱动 Duet「这一点显而易见」，Duet 标记的内容相关性高，有时「甚至感觉比常规 Claude 应用里的 Opus 5.5 还要聪明」（[Duet 三周长测]({{< relref "/docs/claude-duet/sources/community/2026-11-15-claude-duet-three-week-test" >}})）。No Code MBA 的作者喜欢它跑在 Opus 5.5 上，认为模型固定是可以接受的取舍（[No Code MBA：初次设置]({{< relref "/docs/claude-duet/sources/community/2026-11-11-nocode-mba-duet-review" >}})）。
- **过度紧张**：Engadget 的作者认为 Duet 比 Dot 更就事论事，但「驱动这款助手的模型 Opus 有种倾向，会对某些事变得神经过敏」（[Duet 对 Dots]({{< relref "/docs/industry/sources/media/2026-12-08-claude-duet-vs-chatgpt-dots-engadget" >}})）；The Verge 的评测者也说有时「感觉像在和一个有点神经质的私人助理打交道」（[The Verge 一周实测]({{< relref "/docs/claude-duet/sources/media/2026-11-13-theverge-claude-duet-hands-on" >}})）。
- **过于顺从**：两周长测的作者称 Duet 比 Cowork 或 Code 更容易混淆，「似乎过于顺从」，在快节奏会话中很快放弃，而不是用上文的证据回应；他把高密度会话移回 Claude Code（[两周使用 Duet：幕僚长频道]({{< relref "/docs/claude-duet/sources/community/2026-12-07-duet-two-week-test" >}})）。这是单个用户的报告。
- **固定模型的成本**：研究预览期间，Aakash Gupta 认为没有模型选择器和投入程度选择器，对习惯用 Sonnet 跑大量任务的人是一项成本（[Aakash 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-31-aakash-claude-duet-review" >}})）。12-10 时 Pro 用户仍不能换模型，Max 等用户能选的是更贵的 Fable 而不是更便宜的模型；12-21 起 Pro 也可以选，能否选到更便宜的模型，更新日志没有写（[可选模型与 effort]({{< relref "/docs/claude-duet/sources/official/2026-12-21-choose-model-effort" >}})）。
- Engadget 的作者认为，已为 ChatGPT 或 Claude 付费的人选哪家，大概取决于更喜欢哪个模型处理提示词的方式，智能体不改变这个判断（[Duet 对 Dots]({{< relref "/docs/industry/sources/media/2026-12-08-claude-duet-vs-chatgpt-dots-engadget" >}})）。

第三方评测 PersonalAgentEval 给出的是 Duet 作为整个产品的得分，没有区分模型与产品框架的贡献（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）。

## 12 月中旬的用户反馈

- 有 Pro 用户称不能选模型有时觉得浪费，但回答够聪明，只是看不到 Duet 选了哪一档投入程度；据他摘录的 Claude Code 文档，从 Duet 发起的 Claude Code 会话可以用 /model 或 --model 选模型（[Medium：Duet 成本对照]({{< relref "/docs/claude-duet/sources/community/2026-12-13-medium-duet-vs-always-on-machine" >}})）。

## 资料缺口

- Duet 内 Opus 5.5 与 Fable 5.2 的对照实测：效果、速度、限额消耗差多少。
- 12-21 起各套餐可选的模型清单；Duet 的默认模型是否已从 Opus 5.5 换为 Opus 5.6；12-21 之后的帮助页原文。
- 投入程度有哪几档，Duet 自行决定投入时依据什么。
- 多数 Team Premium 席位之外的例外条件；Team 管理 FAQ（不用组织默认模型、须提供最新两个 Opus 版本）的原文未收录。
- 简报、检查、定时任务所用的默认设置具体是哪个模型和投入程度。
- 从 Duet 启动的 Claude Code 会话是否继承 Duet 的模型设定（只有一位用户的未完成测试）。
- Fable 选项在 Duet 中的上线日期（推广额度页 12-07 已提及，帮助页 12-10 才写明）。
- 官方没有说明为 Duet 做了哪些模型侧的适配（专门训练、提示、运行框架），只有围绕 Opus 5.5 设计的说法。
- Enterprise 私有 beta 的模型规则。

## 主要资料

- 官方：[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})（按套餐与席位区分的模型与投入程度）、[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})（围绕 Opus 5.5 设计）、[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})、[产品页]({{< relref "/docs/claude-duet/sources/official/2026-11-05-product-page" >}})（12-10 的默认模型说法）、[帮助：推广额度]({{< relref "/docs/claude-duet/sources/official/2026-11-23-help-promotional-credit" >}})、[帮助：12 月推广额度]({{< relref "/docs/claude-duet/sources/official/2026-12-10-help-promotional-credit-december" >}})（Fable 的推广额度覆盖）、[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})（分类器独立于主模型）
- 媒体：[CyberQ 台湾注入实测]({{< relref "/docs/claude-duet/sources/media/2026-12-11-cyberq-taiwan-prompt-injection-test" >}})（Max 账号的模型设置）、[Duet 对 Dots]({{< relref "/docs/industry/sources/media/2026-12-08-claude-duet-vs-chatgpt-dots-engadget" >}})、[The Verge 一周实测]({{< relref "/docs/claude-duet/sources/media/2026-11-13-theverge-claude-duet-hands-on" >}})（对模型表现的评价）
- 社区：[Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}})（Team FAQ、设置页的默认设置说明）、[Duet联动Claude Code实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-developersio-duet-claude-code" >}})、[Coolkid Duet 实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-coolkid-duet-review" >}})（Duet 启动的 Claude Code 会话所用模型）、[Aakash 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-31-aakash-claude-duet-review" >}})、[No Code MBA：初次设置]({{< relref "/docs/claude-duet/sources/community/2026-11-11-nocode-mba-duet-review" >}})、[入门提示词 32 条提案]({{< relref "/docs/claude-duet/sources/community/2026-12-02-libecity-duet-32-proposals" >}})（研究预览期间不能选模型）、[DEV：先开口的控制权]({{< relref "/docs/claude-duet/sources/community/2026-11-14-devto-claude-duet-control" >}})（Krieger 的说法）、[Duet 运营站点案例]({{< relref "/docs/claude-duet/sources/community/2026-11-16-duet-runs-all-things-duet" >}})（Fable 发布后的解说标题）、[Duet 三周长测]({{< relref "/docs/claude-duet/sources/community/2026-11-15-claude-duet-three-week-test" >}})、[两周使用 Duet：幕僚长频道]({{< relref "/docs/claude-duet/sources/community/2026-12-07-duet-two-week-test" >}})（用户对模型表现的评价）、[四款横评：谁值得付费]({{< relref "/docs/industry/sources/community/2026-12-02-dots-muse-duet-grok-bot-compared" >}})、[三产品技术比较]({{< relref "/docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison" >}})、[Duet 对 Dots 创始人实测]({{< relref "/docs/industry/sources/community/2026-12-07-claude-duet-vs-openai-dots-nikhil-shukla" >}})、[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})（第三方对照表）、[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})（产品级评测）、[Medium：Duet 成本对照]({{< relref "/docs/claude-duet/sources/community/2026-12-13-medium-duet-vs-always-on-machine" >}})（Pro 看不到投入程度）
- 2027-01-01 补充：官方 [可选模型与 effort]({{< relref "/docs/claude-duet/sources/official/2026-12-21-choose-model-effort" >}})（Pro 起可选模型与投入程度、示例图为 Opus 5.6）；媒体 [Android Police 取代 Gemini]({{< relref "/docs/claude-duet/sources/media/2026-12-20-android-police-replacing-gemini" >}})；社区 [Analytics Vidhya 实测]({{< relref "/docs/claude-duet/sources/community/2026-12-22-analytics-vidhya-review" >}})、[英国买家指南]({{< relref "/docs/industry/sources/community/2026-12-28-uk-buyers-guide" >}})（仍写 Opus 5.5）；[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}}) 12-19 版（模型一栏改为可自选）。
