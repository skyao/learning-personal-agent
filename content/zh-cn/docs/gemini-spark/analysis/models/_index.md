---
title: "Gemini Spark：模型"
linkTitle: "模型"
weight: 70
analyzedAt: 2026-12-04
sourcesUntil: 2026-12-03
description: >
  Task（原 Spark）的模型换过三次：Gemini 3.5（5 月）→ 3.7 Flash（8 月）→ Flash 与 Argon 可选（10 月）→ Gemini 4 系列（11 月）。截至 2026-11-28，免费和 Plus 用户只有 Hydrogen，Pro 加 Neon，Ultra 再加 Carbon；更高的模型和思考级别消耗更多用量。
---

## 概要

- 2026-11-17 免费开放的 Task 运行在 Gemini 4 Hydrogen 上（发布说明写作「Hydrogen 4」）。帮助页把 Hydrogen 描述为在聊天和任务模式中平衡性能与速度的高速模型。
- 任务模式的模型按档位分：免费与 Plus 只有 Hydrogen；Pro 加 Neon（「前沿级智能」）；Ultra 再加 Carbon（「我们最强的模型」，面向高级编码和最难的长周期问题）。
- 有订阅的用户可以在任务中手动切换模型和思考级别（低、中、高，默认低）；更高的模型和思考级别消耗更多用量，用完后可以升级或购买 AI 积分。
- 此前的路径是 Gemini 3.5 + Antigravity harness（5 月）、3.7 Flash（8 月，官方称改进了 Workspace 工具调用）、Flash 与 Argon 可选（10 月，Plus 和无订阅用户没有任务模式）。
- 没有订阅时 Gemini 的上下文窗口为 32k token（ZDNET），Pro、Ultra 最高 100 万 token（Secmunch）。
- 是否为 Task 专门训练模型，资料没有说明；ZDNET 称除了脱离测试版，Task 与 Spark 是否有实质不同尚不清楚。11 月的部分第三方横评仍写 Gemini 3.5 Flash，已过时。

## 模型变化时间线

| 日期 | 模型 | 说明 | 资料 |
| --- | --- | --- | --- |
| 2026-05-19 | Gemini 3.5 + Antigravity harness | 「Spark 运行在 Gemini 3.5 上」 | [I/O 发布稿]({{< relref "/docs/gemini-spark/sources/official/2026-05-19-next-evolution-gemini-app" >}}) |
| 2026-08-13 | Gemini 3.7 Flash | 改进对 Workspace 应用的工具使用，复杂多技能工作流的准确性更高 | [3.7 Flash 发布]({{< relref "/docs/gemini-spark/sources/official/2026-08-13-gemini-3-7-flash-spark" >}}) |
| 2026-10 | Flash 或 Argon 可选 | Pro、Ultra 的任务模式可选 Flash、Argon；无订阅和 Plus 没有任务模式 | [帮助：Gemini 模型]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-gemini-models" >}})（收录说明记载 11-05 版） |
| 2026-11-17 | Gemini 4 Hydrogen | 免费开放的 Task 运行在 Hydrogen 上 | [发布说明 11-17]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-release-notes-tasks" >}})、[免费开放博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-tasks-gemini-free" >}}) |
| 截至 2026-11-28 | Hydrogen、Neon、Carbon | 模型表换成 Gemini 4 系列，按档位分配 | [帮助：Gemini 模型]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-gemini-models" >}}) |

Argon 的推出日期、Gemini 4 系列各模型的推出日期，资料中都没有。

## 按档位分配的模型

截至 2026-11-28 的帮助页（[帮助：Gemini 模型]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-gemini-models" >}})）：

| 档位 | 聊天模式 | 任务模式 |
| --- | --- | --- |
| 无 Google AI 计划 | Auto | Hydrogen |
| Google AI Plus | Auto、Hydrogen | Hydrogen |
| Google AI Pro | Auto、Hydrogen、Neon | Hydrogen、Neon |
| Google AI Ultra | Auto、Hydrogen、Neon、Carbon | Hydrogen、Neon、Carbon |

- 聊天中的 Auto 在 Hydrogen 与一个未具名的快速轻量模型之间选择，并为每个提示选思考级别；任务模式没有 Auto。
- 有订阅的用户可以在聊天和任务中手动切换模型，所选模型和思考级别在该对话中保持；带锁图标的模型需要升级。任务中从顶部模型菜单更改（[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})）。
- 思考级别分低、中、高，不选时默认为低；更高的模型和思考级别消耗更多用量；用完后对话继续用快速轻量模型，也可以升级或购买 AI 积分继续用高级模型。
- 页面声明模型和思考级别的可用性取决于套餐和剩余用量，「可能随时变更，恕不另行通知」。

任务中生成和编辑图像用 Nano Banana 模型（[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})）。上下文窗口的第三方口径：没有订阅时 32k token（[ZDNET 免费版限额]({{< relref "/docs/gemini-spark/sources/media/2026-11-18-zdnet-tasks-free-limits" >}})），Pro、Ultra 最高 100 万 token（[Secmunch 九款比价]({{< relref "/docs/industry/sources/media/2026-11-29-secmunch-nine-agents-priced" >}})）。

ZDNET 认为除了脱离测试版，Tasks 与 Spark 是否有实质不同尚不清楚（[ZDNET 免费版限额]({{< relref "/docs/gemini-spark/sources/media/2026-11-18-zdnet-tasks-free-limits" >}})）；数位时代则把改用 Gemini 4 Hydrogen 视为改名时的主要变化（[数位时代实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-30-bnext-gemini-tasks-hands-on" >}})）。heysidekick 的截图中，免费开放后任务输入框显示的模型是 Hydrogen（[heysidekick 辨析]({{< relref "/docs/gemini-spark/sources/community/2026-11-25-heysidekick-tasks-vs-google-tasks" >}})）。

## 第三方资料中的过时说法

- MarkTechPost 横评（价格截至 11-21）仍称 Spark 运行在 Gemini 3.5 Flash 和 Antigravity harness 上，没有提到 Gemini 4（[MarkTechPost 横评]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})）。
- iThome 10 月的比较表写作「Gemini 3.5 系列」，晚于 8 月的换代（[iThome 五款比较]({{< relref "/docs/industry/sources/media/2026-10-02-ithome-five-proactive-agents" >}})）。

## 与其他产品对照

第三方资料列出：Dots 用 GPT-6 Astra，11 月起 GPT-6.1 Terra；Muse 用 Muse Spark 模型（[MarkTechPost 横评]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})、[Dots 与 Tasks 早报实测]({{< relref "/docs/industry/sources/community/2026-11-24-dots-vs-gemini-tasks-real-world-test" >}})、[iThome 五款比较]({{< relref "/docs/industry/sources/media/2026-10-02-ithome-five-proactive-agents" >}})）。

推断：从档位表看，Google 把模型当作订阅分层的主要手段之一：免费和 Plus 只给 Hydrogen，Neon、Carbon 只在 Pro、Ultra 中提供；任务模式不做自动路由，默认用最便宜的可用模型。资料中没有 Google 对这一安排的说明。

## 资料缺口

- Gemini 4 Hydrogen、Neon、Carbon 的发布资料与能力说明；Argon 的推出日期。
- 各模型在任务中的用量消耗倍数；免费档用完额度后任务如何降级。
- 是否有为任务模式专门训练、微调的模型；Antigravity harness 的作用。

## 主要资料

- 官方：[帮助：Gemini 模型]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-gemini-models" >}})（档位表）；[发布说明 11-17]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-release-notes-tasks" >}})、[免费开放博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-tasks-gemini-free" >}})（Hydrogen）；[I/O 发布稿]({{< relref "/docs/gemini-spark/sources/official/2026-05-19-next-evolution-gemini-app" >}})、[3.7 Flash 发布]({{< relref "/docs/gemini-spark/sources/official/2026-08-13-gemini-3-7-flash-spark" >}})（早期模型）；[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})。
- 媒体：[ZDNET 免费版限额]({{< relref "/docs/gemini-spark/sources/media/2026-11-18-zdnet-tasks-free-limits" >}})、[数位时代实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-30-bnext-gemini-tasks-hands-on" >}})；[MarkTechPost 横评]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})、[Secmunch 九款比价]({{< relref "/docs/industry/sources/media/2026-11-29-secmunch-nine-agents-priced" >}})、[iThome 五款比较]({{< relref "/docs/industry/sources/media/2026-10-02-ithome-five-proactive-agents" >}})。
- 社区：[heysidekick 辨析]({{< relref "/docs/gemini-spark/sources/community/2026-11-25-heysidekick-tasks-vs-google-tasks" >}})；[Dots 与 Tasks 早报实测]({{< relref "/docs/industry/sources/community/2026-11-24-dots-vs-gemini-tasks-real-world-test" >}})。
