---
title: "OpenAI Dots：模型"
linkTitle: "模型"
weight: 70
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  dots 发布时由 GPT-6 Astra 驱动，11 月加入 GPT-6.1 Terra；12-02 的系统卡称 Plus 版 dots 起初主要由 GPT-6.2 Sol 驱动。三种模型配置并存，选择规则和用户自选均未公开；12 月中旬有用户提到 dots 曾能用 GPT-6.3 Astra、12-18 停用，官方没有说明。
---

## 概要

- 发布时（2026-09-29）官方称 dots 由 GPT-6 Astra 驱动；2026-11-04 起 GPT-6.1 Terra 成为「驱动 dots 的模型之一」；2026-12-02 的系统卡称 Plus 版 dots 起初「主要」由 GPT-6.2 Sol 驱动，安全测试也只针对 Sol 做。
- 系统卡的评测同时比较 Astra、Terra、Sol 三种配置，说明三者并存于 dots 中。官方博客只说「扩展了驱动它们的模型系列」，没有点名。
- 为 dots 所做的适配，资料中体现在运行框架（harness）、时间预算、dots 专用的确认和审查策略上，没有为 Personal Agent 单独训练模型的说法；系统卡写 dots「构建在现有的模型和智能体能力之上」。
- 官方只有一句「你的 dot 可以针对工作的不同部分调用不同的模型」，没有公开选择规则；资料中没有用户自选模型的界面。
- 有用户在开发者论坛报告自己的 dot 实际被分配到 GPT-6.1 Sol（低推理强度），怀疑是对 100 美元档的降级测试；这是单个用户的报告，没有官方回应。Plus 版由 Sol 驱动，使 Plus 与 Pro 是否用同一模型成为新的问题。
- 截至 2026-12-13 的资料，官方没有再公布模型变化。12 月的第三方横评仍写 Astra 或 Astra 加 Terra，没有一篇提到 Sol；OpenAI 总裁 Brockman 12-08 在 Fortune 的大会上把 Dots 收费、Muse 免费的差别归因于 Dots「由一个强大得多的模型驱动」，没有点名模型。12-13 有用户提到 Codex 已可用 Astra 6.3，但「還不確定」Dots 是否换上；据 EPOGRAPH，一位 X 用户 12-18 写 GPT-6.3 Astra 在 dots 中已停止工作。

## 从 GPT-6 Astra 到「模型家族」

| 时间 | 说法 | 资料 |
| --- | --- | --- |
| 2026-09-29 | dots「由 GPT-6 Astra 驱动」；GPT-6 Astra 系统卡新增「附录：dots」 | [推出 dots]({{< relref "/docs/dots/sources/official/2026-09-29-introducing-dots" >}})、[系统卡附录]({{< relref "/docs/dots/sources/official/2026-09-29-gpt-6-astra-system-card-dots" >}}) |
| 2026-10-16 | 有用户称通过浏览器开发者工具看到分配给自己的是 gpt-6.1-sol、推理强度 low | [论坛帖]({{< relref "/docs/dots/sources/community/2026-10-16-rabbitdaisuke-dots-model-ab-test" >}}) |
| 2026-11-04 | 「GPT-6.1 Terra 现在是驱动 dots 的模型之一」 | [11 月 2–6 日更新]({{< relref "/docs/dots/sources/official/2026-11-04-docs-whats-new-november-2-6" >}}) |
| 2026-11-05 | 「我们正在扩展驱动 dots 的前沿模型（frontier models）家族……你的 dot 可以针对工作的不同部分调用不同的模型」 | [文档：认识 dots]({{< relref "/docs/dots/sources/official/2026-11-05-docs-meet-dots" >}}) |
| 2026-12-02 | Plus 系统卡：Plus 版 dots 起初主要由 GPT-6.2 Sol 驱动；官方博客只说「扩展了驱动它们的模型系列」 | [Plus 系统卡]({{< relref "/docs/dots/sources/official/2026-12-02-expanding-dots-to-chatgpt-plus-system-card" >}})、[dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}}) |
| 2026-12-08 | Brockman（据 Fortune 一手报道）：Dots「由一个强大得多的模型驱动」，未点名 | [Brockman 谈 Dots 与 Muse]({{< relref "/docs/industry/sources/media/2026-12-08-brockman-dots-vs-free-muse" >}}) |

安全博客称 Astra 是 OpenAI「能力最强、对齐程度最高的模型」（[安全博客]({{< relref "/docs/dots/sources/official/2026-09-29-how-we-build-safety-into-dots" >}})）。媒体报道基本照引 Astra 的说法。同日收集的帮助中心隐私常见问题仍只提 Astra，未同步 Terra（[隐私常见问题]({{< relref "/docs/dots/sources/official/2026-11-05-help-dots-privacy-security-faqs" >}})）。Think Facility 12-06 转引 OpenAI 页面，写 dots「自 2026 年 11 月 3 日起可以借助 GPT-6.1 Terra」（[奥特曼dot纪录遭表格证伪]({{< relref "/docs/dots/sources/media/2026-12-06-thinkfacility-altman-dot-641" >}})），与官方 What's new 条目的 11-04 差一天；资料中看不出是哪个页面、按哪个时区。

## 适配在运行框架上，而不是新模型

系统卡附录的描述是：dots 构建在现有模型和智能体能力之上；评估中把同一个 Astra 分别放在 Codex 和 dots 两种运行框架中比较；新增「时间预算」设置，最终产品结合时间预算与推理强度；dots 有专用的确认策略（优先级高于 Codex 运行框架的策略），自动审查也有 dots 专用指令（[系统卡附录]({{< relref "/docs/dots/sources/official/2026-09-29-gpt-6-astra-system-card-dots" >}})）。附录中的 GPT-6 Sol 只作为对照出现。附录的评估数字（提示注入、越权、未对齐率等）见[安全]({{< relref "/docs/dots/analysis/security" >}})。

推断：从系统卡看，OpenAI 把 dots 定位为同一前沿模型加新的运行框架，长时间运行的需求通过时间预算和运行框架解决，而不是训练一个专门的 Personal Agent 模型。资料中没有否定这一点的说法，但也没有官方明确表述。

## 模型怎么选：只有一句话

官方只写了 dot 可以在工作的不同部分调用不同模型，没有说明按任务类型、推理强度、订阅档位还是成本来分。企业管理员的模型控制不适用于主 dot 对话；dot 委派出去的 Work 与 Codex 任务遵循各自产品的模型权限（[帮助中心：工作区管理]({{< relref "/docs/dots/sources/official/2026-11-05-help-manage-dots-in-workspaces" >}})）。安全文档（12-08 发现的现行版本）同样写「企业模型控制与默认值不适用于主 dot 对话」，并说委派出去的会话由「该产品的模型控制决定任务可以使用哪些模型」；文档对模型只说 OpenAI 训练「GPT-6 系列模型」拒绝有害请求、抵御邮件和网页中的恶意指令，不分 Astra、Terra、Sol（[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})）。

用户侧唯一的证据是 2026-10-16 的论坛帖：作者称在开发者工具中看到 `gpt-6.1-sol`、`reasoningEffort: low`，截图中 `originator` 字段为 `codex_cloud`；他据此认为 OpenAI 在对 100 美元档用户做降级 A/B 测试，并描述了低档模型的表现（频繁请求权限、优先与插件交互等）。帖子在 24 小时后自动关闭，没有 OpenAI 回应（[论坛帖]({{< relref "/docs/dots/sources/community/2026-10-16-rabbitdaisuke-dots-model-ab-test" >}})）。「A/B 测试」「降级」是作者的推断。

推断：`originator` 为 `codex_cloud` 说明作者看到的可能是 dot 委派出去的 Codex 云端任务，而不是主 dot 对话；这与官方委派任务遵循各自产品的模型权限以及之后「调用不同模型」的说法相容。资料不足以确认。

## Plus 版主要由 GPT-6.2 Sol 驱动

12-02 的「把 dots 扩展到 ChatGPT Plus」系统卡写明，OpenAI 起初主要用 GPT-6.2 Sol 驱动 Plus 版 dots，并对 Sol 做了针对性的安全测试；评估中也跑了几种未用于生产的模型作对照（[Plus 系统卡]({{< relref "/docs/dots/sources/official/2026-12-02-expanding-dots-to-chatgpt-plus-system-card" >}})）。系统卡的工作场景评测同时列出 GPT-6 Astra、GPT-6.1 Terra、GPT-6.2 Sol 三种配置，Sol 的高严重度不当动作率介于 Astra 与 Terra 之间（见[安全]({{< relref "/docs/dots/analysis/security" >}})）。系统卡把 GPT-6.2 Sol 视为生物化学领域 High 能力、网络安全领域 Critical 能力（[Plus 系统卡]({{< relref "/docs/dots/sources/official/2026-12-02-expanding-dots-to-chatgpt-plus-system-card" >}})）。

系统卡对持久运行的可监控性只用 Astra 测过：在 30 分钟模拟时间预算下，规避监控的比率与非持久版本相当，因此没有直接测 Sol 在 dots 中的可监控性（[Plus 系统卡]({{< relref "/docs/dots/sources/official/2026-12-02-expanding-dots-to-chatgpt-plus-system-card" >}})）。

同日官方博客称「扩展了驱动它们的模型系列」，让 dot 更快、更可靠（[dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}})），没有说明 Pro 是否也切到 Sol。11 月的第三方对照仍写「每个 dot 运行在 GPT-6 Astra 上」（[最佳个人智能体对照]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})、[五款智能体并排对照]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}})），或写 Astra 与 Terra 并用（[Dots 与 Tasks 实测]({{< relref "/docs/industry/sources/community/2026-11-24-dots-vs-gemini-tasks-real-world-test" >}})、[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})），都没有反映 Sol。MarkTechPost 另称 OpenAI 说驱动 dots 的 Codex 框架是开源的（[最佳个人智能体对照]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})），官方资料中没有对应说法。

推断：Plus 版主要用 Sol，而早先论坛帖报告 100 美元 Pro 档被分配到 GPT-6.1 Sol Low，两件事放在一起看，Sol 系列可能是 OpenAI 控制 dots 成本的主要手段。资料中没有官方说明，Plus 与 Pro 各档在模型上的差别仍然未知。

## 12 月的第三方口径仍停在 Astra 与 Terra

12 月的横评与对照表普遍沿用发布时的说法：Qiita 作者 12-03 的对照表写核心模型「GPT-6 Astra。从 11 月起 GPT-6.1 Terra 也加入，按作业的不同部分分别使用」（[三产品技术比较]({{< relref "/docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison" >}})）；Nikhil Shukla 12-07 的对照表写「GPT-6 家族，包括 Astra 与 GPT-6.1 Terra」（[Duet 对 Dots 创始人实测]({{< relref "/docs/industry/sources/community/2026-12-07-claude-duet-vs-openai-dots-nikhil-shukla" >}})）；FreshSynapse 写「OpenAI 的 GPT-6 Astra 系列」（[Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}})）；VelocityCurve 12-10 的表写「GPT-6 Astra」（[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})）。TestingCatalog 12-09 报道 Codex CLI 支持时，仍引 OpenAI 9-29 的推文「隆重推出 dots，由 GPT-6 Astra 驱动」（[Dots 进 Codex CLI]({{< relref "/docs/dots/sources/media/2026-12-09-dots-support-codex-cli" >}})）。这些都是转述官方旧口径，没有一篇提到 12-02 系统卡里的 GPT-6.2 Sol。

Fortune 12-08 报道 Brockman 在 Brainstorm AI 大会上回应「Muse 免费」时说：「我想说 Dots 是由一个强大得多的模型驱动的」，并说用能「解决千禧年难题」的模型胜于用「智能层级较低」的模型；Fortune 随后自己补充 Dots 发布时运行于 GPT-6 Astra（转引 unite.ai），Brockman 本人没有说是哪个模型（[Brockman 谈 Dots 与 Muse]({{< relref "/docs/industry/sources/media/2026-12-08-brockman-dots-vs-free-muse" >}})）。这是高管的定位说法，不是模型配置的说明；与系统卡所说 Plus 版主要由 Sol 驱动放在一起，「强大得多的模型」具体指哪一个仍不清楚。

12-13 有台湾用户在横评中写，Codex 里已能用 Astra 6.3，但 Dots 一栏「還不確定是否換上 Astra 6.3」（[四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}})）。资料中没有 OpenAI 关于 Astra 6.3 与 dots 的说法。

12 月下旬多了一条相反方向的线索：EPOGRAPH 转述一位 X 用户，该用户让 dot 并行运行智能体约 10 小时后触到每日上限，又在 12-18 写道 GPT-6.3 Astra 在 dots 中已经停止工作；同文另一条 12-14 的用户帖称 dot 调用了顶级模型而 Codex 额度没有变化（[Dots 不占 Codex 额度]({{< relref "/docs/dots/sources/community/2026-12-30-dots-codex-allowance-limit" >}})）。这暗示部分 Plus 用户的 dot 一度能调用 6.3，但都是专栏转述的用户帖，没有官方确认，也分不清是 dot 自身换了模型，还是它启动的任务用了该模型。

第三方口径到 12 月底仍没有更新：Ai Klaar 12-31 核对官方帮助页后写 dots 使用 GPT-6 Astra 和 GPT-6.1 Terra，并重申 Enterprise 的模型控制和默认模型设置不适用于 dots（[Ai Klaar dots 欧洲核查]({{< relref "/docs/dots/sources/community/2026-12-31-aiklaar-dots-europe" >}})）；VelocityCurve 12-19 更新版仍写「GPT-6 Astra」（[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})）。两者都没有提到 GPT-6.2 Sol。

## 资料缺口

- 不同模型的分工规则：Astra、Terra、Sol 三者谁负责主对话、谁负责长任务，Pro 是否也改用 Sol。
- 时间预算和推理强度是否随订阅档位（Plus、Pro 100/200/500 美元）变化，是否向用户公开。
- 语音通话使用的模型。
- OpenAI 对论坛帖中 GPT-6.1 Sol 报告的回应。
- 驱动 dots 的 Codex 框架开源一说的官方出处。
- Astra 6.3 发布后 dots 是否改用（截至 12-31 只有用户「還不確定」和一条称 12-18 停用的转述）。
- 12-09 官方称小范围测试的外呼电话（dot 代用户给商家打电话）用什么语音模型。
- Terra 加入的日期：官方条目为 11-04，Think Facility 转引的 OpenAI 页面为 11-03。

## 主要资料

- 官方：[GPT-6 Astra 系统卡：附录 dots]({{< relref "/docs/dots/sources/official/2026-09-29-gpt-6-astra-system-card-dots" >}})（运行框架、时间预算）；[11 月 2–6 日更新]({{< relref "/docs/dots/sources/official/2026-11-04-docs-whats-new-november-2-6" >}})（加入 Terra）；[文档：认识 dots]({{< relref "/docs/dots/sources/official/2026-11-05-docs-meet-dots" >}})（模型家族）；[帮助中心：工作区管理]({{< relref "/docs/dots/sources/official/2026-11-05-help-manage-dots-in-workspaces" >}})（企业模型控制不适用）。
- 社区：[rabbitdaisuke 论坛帖]({{< relref "/docs/dots/sources/community/2026-10-16-rabbitdaisuke-dots-model-ab-test" >}})（GPT-6.1 Sol 报告）。
- 2026-12 补充：[Plus 系统卡]({{< relref "/docs/dots/sources/official/2026-12-02-expanding-dots-to-chatgpt-plus-system-card" >}})（Plus 系统卡：GPT-6.2 Sol）；[dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}})（「扩展了驱动它们的模型系列」）；[最佳个人智能体对照]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})、[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})（第三方的模型口径）。
- 2026-12 增量：[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})（安全文档：主 dot 对话与委派任务的模型控制）；[Brockman 谈 Dots 与 Muse]({{< relref "/docs/industry/sources/media/2026-12-08-brockman-dots-vs-free-muse" >}})（Brockman：「强大得多的模型」）；[奥特曼dot纪录遭表格证伪]({{< relref "/docs/dots/sources/media/2026-12-06-thinkfacility-altman-dot-641" >}})（Terra 自 11-03 起）；[三产品技术比较]({{< relref "/docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison" >}})、[Duet 对 Dots 创始人实测]({{< relref "/docs/industry/sources/community/2026-12-07-claude-duet-vs-openai-dots-nikhil-shukla" >}})、[Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}})、[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})、[Dots 进 Codex CLI]({{< relref "/docs/dots/sources/media/2026-12-09-dots-support-codex-cli" >}})（12 月第三方口径）；[四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}})（Astra 6.3 是否换上）。
- 2027-01-01 补充：[Dots 不占 Codex 额度]({{< relref "/docs/dots/sources/community/2026-12-30-dots-codex-allowance-limit" >}})（GPT-6.3 Astra 在 dots 中停用的用户说法）；[Ai Klaar dots 欧洲核查]({{< relref "/docs/dots/sources/community/2026-12-31-aiklaar-dots-europe" >}})（12-31 的第三方口径）。
