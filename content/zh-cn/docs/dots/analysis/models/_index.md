---
title: "OpenAI Dots：模型"
linkTitle: "模型"
weight: 70
analyzedAt: 2026-12-04
sourcesUntil: 2026-12-03
description: >
  dots 发布时由 GPT-6 Astra 驱动，11 月加入 GPT-6.1 Terra；12-02 的系统卡称 Plus 版 dots 起初主要由 GPT-6.2 Sol 驱动。三种模型配置并存，选择规则和用户自选均未公开。
---

## 概要

- 发布时（2026-09-29）官方称 dots 由 GPT-6 Astra 驱动；2026-11-04 起 GPT-6.1 Terra 成为「驱动 dots 的模型之一」；2026-12-02 的系统卡称 Plus 版 dots 起初「主要」由 GPT-6.2 Sol 驱动，安全测试也只针对 Sol 做。
- 系统卡的评测同时比较 Astra、Terra、Sol 三种配置，说明三者并存于 dots 中。官方博客只说「扩大了驱动 dots 的模型家族」，没有点名。
- 为 dots 所做的适配，资料中体现在运行框架（harness）、时间预算、dots 专用的确认和审查策略上，没有「为 Personal Agent 单独训练模型」的说法；系统卡写 dots「建立在现有模型和智能体能力之上」。
- 官方只有一句「你的 dot 可以在工作的不同部分调用不同的模型」，没有公开选择规则；资料中没有用户自选模型的界面。
- 有用户在开发者论坛报告自己的 dot 实际被分配到 GPT-6.1 Sol（低推理强度），怀疑是对 100 美元档的降级测试；这是单个用户的报告，没有官方回应。Plus 版由 Sol 驱动，使 Plus 与 Pro 是否用同一模型成为新的问题。

## 从 GPT-6 Astra 到「模型家族」

| 时间 | 说法 | 资料 |
| --- | --- | --- |
| 2026-09-29 | dots「由 GPT-6 Astra 驱动」；GPT-6 Astra 系统卡新增「附录：dots」 | [推出 dots]({{< relref "/docs/dots/sources/official/2026-09-29-introducing-dots" >}})、[系统卡附录]({{< relref "/docs/dots/sources/official/2026-09-29-gpt-6-astra-system-card-dots" >}}) |
| 2026-10-16 | 有用户称通过浏览器开发者工具看到分配给自己的是 gpt-6.1-sol、推理强度 low | [论坛帖]({{< relref "/docs/dots/sources/community/2026-10-16-rabbitdaisuke-dots-model-ab-test" >}}) |
| 2026-11-04 | 「GPT-6.1 Terra 现在是驱动 dots 的模型之一」 | [11 月 2–6 日更新]({{< relref "/docs/dots/sources/official/2026-11-04-docs-whats-new-november-2-6" >}}) |
| 2026-11-05 | 「我们正在扩大驱动 dots 的前沿模型家族……你的 dot 可以在工作的不同部分调用不同的模型」 | [文档：认识 dots]({{< relref "/docs/dots/sources/official/2026-11-05-docs-meet-dots" >}}) |

安全博客称 Astra 是 OpenAI「能力最强、对齐程度最高的模型」（[安全博客]({{< relref "/docs/dots/sources/official/2026-09-29-how-we-build-safety-into-dots" >}})）。媒体报道基本照引 Astra 的说法。同日收集的帮助中心隐私常见问题仍只提 Astra，未同步 Terra（[隐私常见问题]({{< relref "/docs/dots/sources/official/2026-11-05-help-dots-privacy-security-faqs" >}})）。

## 适配在运行框架上，而不是新模型

系统卡附录的描述是：dots 构建在现有模型和智能体能力之上；评估中把同一个 Astra 分别放在 Codex 和 dots 两种运行框架中比较；新增「时间预算」设置，最终产品结合时间预算与推理强度；dots 有专用的确认策略（优先级高于 Codex 运行框架的策略），自动审查也有 dots 专用指令（[系统卡附录]({{< relref "/docs/dots/sources/official/2026-09-29-gpt-6-astra-system-card-dots" >}})）。附录中的 GPT-6 Sol 只作为对照出现。附录的评估数字（提示注入、越权、未对齐率等）见[安全]({{< relref "/docs/dots/analysis/security" >}})。

推断：从系统卡看，OpenAI 把 dots 定位为「同一前沿模型 + 新的运行框架」，长时间运行的需求通过时间预算和运行框架解决，而不是训练一个专门的 Personal Agent 模型。资料中没有否定这一点的说法，但也没有官方明确表述。

## 模型怎么选：只有一句话

官方只写了 dot 可以在工作的不同部分调用不同模型，没有说明按任务类型、推理强度、订阅档位还是成本来分。企业管理员的模型控制不适用于主 dot 对话；dot 委派出去的 Work 与 Codex 任务遵循各自产品的模型权限（[帮助中心：工作区管理]({{< relref "/docs/dots/sources/official/2026-11-05-help-manage-dots-in-workspaces" >}})）。

用户侧唯一的证据是 2026-10-16 的论坛帖：作者称在开发者工具中看到 `gpt-6.1-sol`、`reasoningEffort: low`，截图中 `originator` 字段为 `codex_cloud`；他据此认为 OpenAI 在对 100 美元档用户做降级 A/B 测试，并描述了低档模型的表现（频繁请求权限、优先与插件交互等）。帖子在 24 小时后自动关闭，没有 OpenAI 回应（[论坛帖]({{< relref "/docs/dots/sources/community/2026-10-16-rabbitdaisuke-dots-model-ab-test" >}})）。「A/B 测试」「降级」是作者的推断。

推断：`originator` 为 `codex_cloud` 说明作者看到的可能是 dot 委派出去的 Codex 云端任务，而不是主 dot 对话；这与官方「委派任务遵循各自产品的模型权限」以及之后「调用不同模型」的说法相容。资料不足以确认。

## Plus 版主要由 GPT-6.2 Sol 驱动

12-02 的「把 dots 扩展到 ChatGPT Plus」系统卡写明，OpenAI 起初主要用 GPT-6.2 Sol 驱动 Plus 版 dots，并对 Sol 做了针对性的安全测试；评估中也跑了几种未用于生产的模型作对照（[Plus 系统卡]({{< relref "/docs/dots/sources/official/2026-12-02-expanding-dots-to-chatgpt-plus-system-card" >}})）。系统卡的工作场景评测同时列出 GPT-6 Astra、GPT-6.1 Terra、GPT-6.2 Sol 三种配置，Sol 的高严重度不当动作率介于 Astra 与 Terra 之间（见[安全]({{< relref "/docs/dots/analysis/security" >}})）。系统卡把 GPT-6.2 Sol 视为生物化学领域 High 能力、网络安全领域 Critical 能力（[Plus 系统卡]({{< relref "/docs/dots/sources/official/2026-12-02-expanding-dots-to-chatgpt-plus-system-card" >}})）。

系统卡对持久运行的可监控性只用 Astra 测过：在 30 分钟模拟时间预算下，规避监控的比率与非持久版本相当，因此没有直接测 Sol 在 dots 中的可监控性（[Plus 系统卡]({{< relref "/docs/dots/sources/official/2026-12-02-expanding-dots-to-chatgpt-plus-system-card" >}})）。

同日官方博客称「扩大了驱动 dots 的模型家族」，让 dot 更快、更可靠（[dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}})），没有说明 Pro 是否也切到 Sol。11 月的第三方对照仍写「每个 dot 运行在 GPT-6 Astra 上」（[最佳个人智能体对照]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})、[五款智能体并排对照]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}})），或写 Astra 与 Terra 并用（[Dots 与 Tasks 实测]({{< relref "/docs/industry/sources/community/2026-11-24-dots-vs-gemini-tasks-real-world-test" >}})、[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})），都没有反映 Sol。MarkTechPost 另称 OpenAI 说驱动 dots 的 Codex 框架是开源的（[最佳个人智能体对照]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})），官方资料中没有对应说法。

推断：Plus 版主要用 Sol，而早先论坛帖报告 100 美元 Pro 档被分配到 GPT-6.1 Sol Low，两件事放在一起看，Sol 系列可能是 OpenAI 控制 dots 成本的主要手段。资料中没有官方说明，Plus 与 Pro 各档在模型上的差别仍然未知。

## 资料缺口

- 不同模型的分工规则：Astra、Terra、Sol 三者谁负责主对话、谁负责长任务，Pro 是否也改用 Sol。
- 时间预算和推理强度是否随订阅档位（Plus、Pro 100/200/500 美元）变化，是否向用户公开。
- 语音通话使用的模型。
- OpenAI 对论坛帖中 GPT-6.1 Sol 报告的回应。
- 「驱动 dots 的 Codex 框架开源」一说的官方出处。

## 主要资料

- 官方：[GPT-6 Astra 系统卡：附录 dots]({{< relref "/docs/dots/sources/official/2026-09-29-gpt-6-astra-system-card-dots" >}})（运行框架、时间预算）；[11 月 2–6 日更新]({{< relref "/docs/dots/sources/official/2026-11-04-docs-whats-new-november-2-6" >}})（加入 Terra）；[文档：认识 dots]({{< relref "/docs/dots/sources/official/2026-11-05-docs-meet-dots" >}})（模型家族）；[帮助中心：工作区管理]({{< relref "/docs/dots/sources/official/2026-11-05-help-manage-dots-in-workspaces" >}})（企业模型控制不适用）。
- 社区：[rabbitdaisuke 论坛帖]({{< relref "/docs/dots/sources/community/2026-10-16-rabbitdaisuke-dots-model-ab-test" >}})（GPT-6.1 Sol 报告）。
- 2026-12 补充：[Plus 系统卡]({{< relref "/docs/dots/sources/official/2026-12-02-expanding-dots-to-chatgpt-plus-system-card" >}})（Plus 系统卡：GPT-6.2 Sol）；[dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}})（「扩大了模型家族」）；[最佳个人智能体对照]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})、[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})（第三方的模型口径）。
