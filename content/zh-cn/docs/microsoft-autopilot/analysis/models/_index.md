---
title: "Microsoft Autopilot：模型"
linkTitle: "模型"
weight: 70
analyzedAt: 2026-12-05
sourcesUntil: 2026-12-04
description: >
  截至 2026-12-04 的资料，Autopilot 运行在 OpenAI 的 GPT-6.1 Sol 上（OpenAI 作为微软子处理方），管理员关闭 OpenAI 时自动改用 Azure OpenAI 托管的 GPT-5.6 Sol；用户不能选模型。操作审查由一个未具名的「第二个 AI 模型」完成（Ignite 上称 CrossCheck）。12 月的已知问题页仍写「没有模型选择器」，许可指南把模型用量列为按量计费项。Copilot 整体是 OpenAI 与 Anthropic 等多模型路由，Autopilot 是其中固定单一模型的例外。
---

## 概要

- 管理员文档与应用卡写明 Autopilot 运行在 GPT-6.1 Sol 上，由作为微软子处理方的 OpenAI 提供。
- 管理员在「作为 Microsoft 子处理方运营的 AI 提供方」设置中关闭 OpenAI 后，Autopilot 自动改用 Azure OpenAI 托管的 GPT-5.6 Sol；两种处理方式的隐私差别见[隐私]({{< relref "/docs/microsoft-autopilot/analysis/privacy" >}})。
- 用户不能用提示词切换模型，也没有模型选择控件。
- 操作审查用「第二个 AI 模型」，Ignite 专场称之为 CrossCheck，型号未公开。
- 模型用量按 Copilot Credits 计费：许可指南称按量部分包含「为每项任务选择的 AI 模型」，管理端 Usage 视图显示最常用的 AI 模型，但用户侧仍没有模型选择器。
- 针对英语优化，界面已翻译不代表各语言都做过评估。

## GPT-6.1 Sol，退路是 GPT-5.6 Sol

| 情形 | 模型 | 提供与处理方 | 来源 |
| --- | --- | --- | --- |
| 默认 | GPT-6.1 Sol | OpenAI，作为微软子处理方 | [管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})、[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}}) |
| 管理员关闭 OpenAI | GPT-5.6 Sol | Azure OpenAI 托管 | [管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}}) |
| 操作审查 | 未具名的「第二个 AI 模型」（CrossCheck） | 在可信服务中运行，提供方未说明 | [Autopilot 审查操作]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-approval" >}})、[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})、[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}}) |

应用卡称用户不能用提示词切换模型，Autopilot「也没有单独的模型选择控件」（[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})）；12-03 的已知问题页把「没有模型选择器」列为限制（[文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}})）。CIAOPS 与 Holger Imbery 的部署指南照此转述 GPT-6.1 Sol 与 Azure OpenAI 退路，并建议广泛启用前核对数据驻留与 EU Data Boundary（[CIAOPS：启用指南]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-24-how-to-enable-copilot-autopilot" >}})、[把 Autopilot 当新员工]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-26-autopilot-identity-manager-new-hire" >}})）。Redmondmag 称管理中心的报表显示使用的 AI 模型和工具（[Redmondmag]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-20-redmondmag-autopilot-rollout" >}})）。应用卡与要求页称 Autopilot 针对英语优化（[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})、[Autopilot 要求]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-requirements" >}})）。

GPT-6.1 Sol 也出现在 OpenAI dots 的分析中（[dots：模型]({{< relref "/docs/dots/analysis/models" >}})），两款产品此时用的是同一家的模型。

## Copilot 层面的多模型

9 月的定价博文称 Copilot 的 USL 与 UBB 都运行在多家实验室的模型上，「目前指的是 OpenAI 和 Anthropic」，更多实验室和开放权重模型将加入；GPT-5.6 和 Sonnet 5 含在 USL 内，Opus 5 等带限额；Auto 在准确度、速度、成本之间路由（[Copilot 定价模式演进]({{< relref "/docs/microsoft-autopilot/sources/official/2026-09-25-copilot-pricing-model-evolution" >}})）。同文的内部成本对比脚注称 Cowork 使用 Opus 5 与 GPT-5.6 Sol（[Copilot 定价模式演进]({{< relref "/docs/microsoft-autopilot/sources/official/2026-09-25-copilot-pricing-model-evolution" >}})）。Copilot 博客称员工可手动选 OpenAI 或 Anthropic 模型，访问由组织策略治理（[Copilot 博客 Ignite 2026]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-copilot-at-ignite-2026" >}})）。Fortune 引 Copilot 副总裁 Annie Pearl：Copilot 主要依赖 Anthropic 和 OpenAI 的模型，也用 xAI 的 Grok（[Fortune]({{< relref "/docs/microsoft-autopilot/sources/media/2026-09-25-fortune-copilot-super-app" >}})）。

新闻手册与 The Neuron 介绍的 Microsoft-Decision-1.1 用于在 Copilot 与 Cowork 之间路由、决定 Cowork 中 Auto 的推理强度（[Ignite 新闻手册]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-ignite-2026-book-of-news" >}})、[The Neuron 11-17]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-17-neuron-ignite-autopilot-today" >}})）；资料没有说 Autopilot 使用 Auto 或该模型。

推断：Copilot 整体是多模型路由，Autopilot 却固定为单一 OpenAI 模型、不给用户选择，可能与它需要稳定的长期行为和统一的审查链有关；资料没有给出理由。

## 早期预览的模型

Scout 桌面预览（2026-06 至 09）的模型目录继承自 GitHub Copilot，用户可逐条消息切换，管理员可按提供方禁用（[Scout 常见问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-08-21-scout-faq" >}})、[Scout 组策略管理]({{< relref "/docs/microsoft-autopilot/sources/official/2026-08-21-scout-manage-group-policy" >}})）；当时的报道列出 OpenAI、Anthropic、Gemini 等模型，版本说法不一（[TestingCatalog 06-05]({{< relref "/docs/microsoft-autopilot/sources/media/2026-06-05-testingcatalog-scout-frontier" >}})、[Copilot at Work]({{< relref "/docs/microsoft-autopilot/sources/community/2026-06-06-copilotatwork-scout-not-just-assistant" >}})）；Kesslernity 引 8 月发布说明称选择器突出显示 Claude Sonnet 5 与 Claude Opus 4.8，并转述 Learn：Microsoft 365 数据驻留承诺不适用于经 GitHub Copilot 的处理（[Scout 企业部署治理]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-18-microsoft-scout-enterprise-deployment-governance" >}})）。11 月的 Autopilot 文档不再提 GitHub Copilot 和模型选择。

## 模型用量计入 Copilot Credits

许可指南列出 Autopilot 按量计费的四类用量，第一类是「模型——为每项任务选择的 AI 模型，具体取决于任务对质量、速度与成本的要求」（[许可指南]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-copilot-credits-guide-autopilot-pricing" >}})）；服务说明页同样写「任何模型、上下文、工具或运行时用量」均按量计费（[智能体资源]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-m365-resources-for-agents" >}})）。「为每项任务选择」的说法与「默认 GPT-6.1 Sol」并不矛盾，但暗示可能有按任务路由，文档没有说明。Mechanics 演示的管理端 Usage 视图有「最常用的 AI 模型」细分（[Autopilot 实机演示]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-20-autopilot-mechanics-demo-evo-atlas" >}})）。

微软员工 Desmond Lam 的成本智能体建议「使用更便宜的模型或降低任务运行频率」来削减开支（[五条智能体工作流建议]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-five-tips-building-ai-agent-workflows" >}})）；在用户侧没有模型选择器的情况下如何实现，资料没有说明。

同一份指南把 GPT Astra、Claude Fable 等前沿模型列为 Copilot Chat 中须按量计费的模型，Cowork 的前提则包括「租户中已启用 Anthropic」（[许可指南]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-copilot-credits-guide-autopilot-pricing" >}})）；Autopilot 一节没有提 Anthropic。Holger Imbery 的看法是模型质量不如指令与限制的质量重要（[把 Autopilot 当新员工]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-26-autopilot-identity-manager-new-hire" >}})）。

## 资料缺口

- 操作审查所用「第二个 AI 模型」的型号与提供方。
- 是否会提供 Anthropic 等其他模型；关闭 OpenAI 后能力是否有差别。
- 模型调用如何折算 Copilot Credits；许可指南「为每项任务选择的 AI 模型」是否意味着按任务路由。

## 主要资料

- 官方：[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})、[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})、[文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}})（GPT-6.1 Sol、GPT-5.6 Sol、无选择控件）；[Autopilot 审查操作]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-approval" >}})、[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})（审查模型）；[许可指南]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-copilot-credits-guide-autopilot-pricing" >}})、[智能体资源]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-m365-resources-for-agents" >}})、[Autopilot 实机演示]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-20-autopilot-mechanics-demo-evo-atlas" >}})、[五条智能体工作流建议]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-five-tips-building-ai-agent-workflows" >}})（模型用量计费）；[Autopilot 要求]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-requirements" >}})（英语优化）；[Copilot 定价模式演进]({{< relref "/docs/microsoft-autopilot/sources/official/2026-09-25-copilot-pricing-model-evolution" >}})、[Copilot 博客 Ignite 2026]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-copilot-at-ignite-2026" >}})、[Ignite 新闻手册]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-ignite-2026-book-of-news" >}})（Copilot 多模型背景）；[Scout 常见问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-08-21-scout-faq" >}})、[Scout 组策略管理]({{< relref "/docs/microsoft-autopilot/sources/official/2026-08-21-scout-manage-group-policy" >}})（早期预览）。
- 媒体：[Fortune]({{< relref "/docs/microsoft-autopilot/sources/media/2026-09-25-fortune-copilot-super-app" >}})、[The Neuron 11-17]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-17-neuron-ignite-autopilot-today" >}})、[Redmondmag]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-20-redmondmag-autopilot-rollout" >}})、[TestingCatalog 06-05]({{< relref "/docs/microsoft-autopilot/sources/media/2026-06-05-testingcatalog-scout-frontier" >}})。
- 社区：[Copilot at Work]({{< relref "/docs/microsoft-autopilot/sources/community/2026-06-06-copilotatwork-scout-not-just-assistant" >}})、[Scout 企业部署治理]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-18-microsoft-scout-enterprise-deployment-governance" >}})（Scout 预览经 GitHub Copilot 的模型）、[CIAOPS：启用指南]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-24-how-to-enable-copilot-autopilot" >}})、[把 Autopilot 当新员工]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-26-autopilot-identity-manager-new-hire" >}})。
