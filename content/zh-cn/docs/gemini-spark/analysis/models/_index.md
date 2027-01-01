---
title: "Gemini Spark：模型"
linkTitle: "模型"
weight: 70
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  Task（原 Spark）的模型换过三次：Gemini 3.5（5 月）→ 3.7 Flash（8 月）→ Flash 与 Argon 可选（10 月）→ Gemini 4 系列（11 月）。截至 2026-11-28，免费和 Plus 用户只有 Hydrogen，Pro 加 Neon，Ultra 再加 Carbon；2026-12-18 起新 Gemini agent 默认用 Gemini Helium；更高的模型和思考级别消耗更多用量。
---

## 概要

- 2026-11-17 免费开放的 Task 运行在 Gemini 4 Hydrogen 上（发布说明写作「Hydrogen 4」）。帮助页把 Hydrogen 描述为在聊天和任务模式中平衡性能与速度的高速模型。
- 任务模式的模型按档位分：免费与 Plus 只有 Hydrogen；Pro 加 Neon（「前沿级智能」）；Ultra 再加 Carbon（「我们最强的模型」，面向高级编码和最难的长周期问题）。
- 2026-12-14 推出的新 agent 不让用户选模型。12-18 官方宣布 Gemini Helium 为其默认模型；12-31 收集的帮助页仍写自动使用 Gemini 4 Hydrogen，应是帮助页没有跟上。
- 有订阅的用户可以在任务中手动切换模型和思考级别（低、中、高，默认低）；更高的模型和思考级别消耗更多用量，用完后可以升级或购买 AI 积分。
- 此前的路径是 Gemini 3.5 + Antigravity harness（5 月）、3.7 Flash（8 月，官方称改进了 Workspace 工具调用）、Flash 与 Argon 可选（10 月，Plus 和无订阅用户没有任务模式）。
- 没有订阅时 Gemini 的上下文窗口为 32k token（ZDNET），Pro、Ultra 最高 100 万 token（Secmunch）。
- 模型表的换代发生在 11-17 至 11-22 之间：Plain AI Daily 对比互联网档案馆 11-17 23:24 UTC 的快照与 11-22 的实时页，Flash-Lite、Argon、作模型名的「Pro」全部消失，Neon 出现，档位表的思考级别一列被删；12-02 重新核对，档位分配未变，订阅页徽章同样写 Plus 含 Hydrogen、Pro 含 Neon、Ultra 含 Carbon。
- 12 月的第三方资料（The AI Spotlight 转引 The Verge、FreshSynapse、维络曲线）都写 Task 运行在 Gemini 4 Hydrogen 上，口径已跟上。
- 是否为 Task 专门训练模型，资料没有说明；ZDNET 称除了脱离测试版，Task 与 Spark 是否有实质不同尚不清楚。11 月的部分第三方横评仍写 Gemini 3.5 Flash，已过时。

## 模型变化时间线

| 日期 | 模型 | 说明 | 资料 |
| --- | --- | --- | --- |
| 2026-05-19 | Gemini 3.5 + Antigravity harness | 「Spark 运行在 Gemini 3.5 上」 | [I/O 发布稿]({{< relref "/docs/gemini-spark/sources/official/2026-05-19-next-evolution-gemini-app" >}}) |
| 2026-08-13 | Gemini 3.7 Flash | 改进对 Workspace 应用的工具使用，复杂多技能工作流的准确性更高 | [3.7 Flash 发布]({{< relref "/docs/gemini-spark/sources/official/2026-08-13-gemini-3-7-flash-spark" >}}) |
| 2026-10 | Flash 或 Argon 可选 | Pro、Ultra 的任务模式可选 Flash、Argon；无订阅和 Plus 没有任务模式 | [帮助：Gemini 模型]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-gemini-models" >}})（收录说明记载 11-05 版） |
| 2026-10-13 | Gemini 4 Argon | UseWhichTool 的来源列表有一篇 Google 博客，题为「Gemini 4 Argon 登陆 Gemini 应用」，日期 10-13；该博客本库未收录 | [UseWhichTool 13 款助手对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}}) |
| 2026-11-17 | Gemini 4 Hydrogen | 免费开放的 Task 运行在 Hydrogen 上 | [发布说明 11-17]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-release-notes-tasks" >}})、[免费开放博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-tasks-gemini-free" >}}) |
| 2026-11-17 至 11-22 | Hydrogen、Neon、Carbon | 模型表换成 Gemini 4 系列，Argon 由 Neon 取代，按档位分配（本库 11-28 收录） | [Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}})、[帮助：Gemini 模型]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-gemini-models" >}}) |
| 2026-12-14 | Gemini 4 Live 模型 | 驱动 Gemini Live 新的智能体能力 | [新 Gemini agent]({{< relref "/docs/gemini-spark/sources/official/2026-12-14-new-gemini-agent" >}}) |
| 2026-12-18 | Gemini Helium | 新 agent 的默认模型；Gemini 应用中也可试用。Task 模式的档位表是否加入 Helium，资料没有说明 | [Helium 发布]({{< relref "/docs/gemini-spark/sources/official/2026-12-18-helium-default-model" >}}) |

Argon 的推出日期只有上表 UseWhichTool 引用的博客标题可推知，Hydrogen 以外的 Gemini 4 系列各模型的推出日期，资料中都没有。Plain AI Daily 另记，Google 2026-08-13 介绍 Gemini 3.7 Flash 的文章用旧名描述该功能，称其「面向 160 多个国家的 Google AI Pro 和 Ultra 订阅用户提供」（[Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}})）。

模型表换名时 Plain AI Daily 特意写明，没有证据表明免费档的模型变差或 Argon 停用：免费档的 Hydrogen 在同一次解码中没有变动，Google 没有发布 Argon 的撤回声明（[Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}})）。该指南 11-18 的更正说明写模型表「把 Argon 和 Carbon 留给 Pro 和 Ultra」，即换名前的表上 Argon 与 Carbon 曾同时出现；Carbon 何时进入模型表，资料没有说明。

## Gemini Helium：新 agent 的默认模型（2026-12-18）

Helium 是 Google 为速度、效率和大批量任务推出的模型，官方称选它作 agent 默认模型，是为了让用户更容易跟上有时限的待办（[Helium 发布]({{< relref "/docs/gemini-spark/sources/official/2026-12-18-helium-default-model" >}})）。下列数字都出自 Google 的发布文章，其中未被要求的动作与编造说法两项是内部编码评测：

| 项目 | Helium | Hydrogen |
| --- | --- | --- |
| Artificial Analysis Intelligence Index v5.1（xhigh 档） | 55 | 50 |
| Agents' Last Exam | 74.3% | 67.3% |
| AutomationBench v1.5 | 52.0% | 未给出 |
| 输出 token | 默认思考档与 Hydrogen 最高智能分持平时，少 40% 以上 | 基准 |
| 未被要求的动作、编造的说法 | 前者减少一半以上，后者几乎减半 | 基准 |
| API 价格 | 每百万 token 输入 1.50 美元、输出 7.50 美元，上下文 100 万 | 未给出 |

帮助页对 agent 使用的模型仍写 Hydrogen（[帮助：Gemini 智能体]({{< relref "/docs/gemini-spark/sources/official/2026-12-31-help-use-manage-agent" >}})），与这篇公告不一致；公告日期明确，本页以公告为准。ZDNET（12-20）、CNET（12-29）的实测都没有写明用的是哪个模型。

推断：免费产品的默认模型换成更省 token 的一款，与 agent 要在后台持续检查、又不收费的成本结构相合；官方只强调速度与可靠，没有谈成本。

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

任务中生成和编辑图像用 Nano Banana 模型（[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})）；四智能体同题实测中，Tasks 为开店任务做的网站主视觉图也由 Nano Banana 生成（[四智能体同题实测]({{< relref "/docs/industry/sources/media/2026-12-02-four-agent-same-prompt-test" >}})）。上下文窗口的第三方口径：没有订阅时 32k token（[ZDNET 免费版限额]({{< relref "/docs/gemini-spark/sources/media/2026-11-18-zdnet-tasks-free-limits" >}})），Pro、Ultra 最高 100 万 token（[Secmunch 九款比价]({{< relref "/docs/industry/sources/media/2026-11-29-secmunch-nine-agents-priced" >}})）；FreshSynapse 写免费档 32,000 token、AI Pro 100 万 token（[Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}})）。

Plain AI Daily 12-02 读取 Google 的模型表与订阅页，结论是能用到哪个模型仍取决于付多少钱：免费账号用的是 Google 日常模型 Hydrogen，而不是前沿模型（[Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}})）。

ZDNET 认为除了脱离测试版，Tasks 与 Spark 是否有实质不同尚不清楚（[ZDNET 免费版限额]({{< relref "/docs/gemini-spark/sources/media/2026-11-18-zdnet-tasks-free-limits" >}})）；数位时代则把改用 Gemini 4 Hydrogen 视为改名时的主要变化（[数位时代实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-30-bnext-gemini-tasks-hands-on" >}})）。heysidekick 的截图中，免费开放后任务输入框显示的模型是 Hydrogen（[heysidekick 辨析]({{< relref "/docs/gemini-spark/sources/community/2026-11-25-heysidekick-tasks-vs-google-tasks" >}})）。

## 第三方资料中的过时说法

- MarkTechPost 横评（价格截至 11-21）仍称 Spark 运行在 Gemini 3.5 Flash 和 Antigravity harness 上，没有提到 Gemini 4（[MarkTechPost 横评]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})）。
- iThome 10 月的比较表写作Gemini 3.5 系列，晚于 8 月的换代（[iThome 五款比较]({{< relref "/docs/industry/sources/media/2026-10-02-ithome-five-proactive-agents" >}})）。

## 与其他产品对照

第三方资料列出：Dots 用 GPT-6 Astra，11 月起 GPT-6.1 Terra；Muse 用 Muse Spark 模型（[MarkTechPost 横评]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})、[Dots 与 Tasks 早报实测]({{< relref "/docs/industry/sources/community/2026-11-24-dots-vs-gemini-tasks-real-world-test" >}})、[iThome 五款比较]({{< relref "/docs/industry/sources/media/2026-10-02-ithome-five-proactive-agents" >}})）。12 月的对照表写法相同：FreshSynapse 写 Dots 为 GPT-6 Astra 系列、Tasks 为 Gemini 4 Hydrogen（[Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}})）；维络曲线写 Duet 为 Claude Opus 5.5，Grok Bot 自动选择、界面不显示模型（[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})）。

同属 Google 的 Gemini Minis（2026-12-09 在 Workspace 推出的企业产品，与 Task 不是同一产品）据维络曲线以 Gemini 4 Neon 为主，管理员可选用 Claude Opus 5.5 与 Sonnet 5.5，OpenAI 模型即将加入（[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})）；面向个人的 Task 在资料中只出现 Gemini 模型。

推断：从档位表看，Google 把模型当作订阅分层的主要手段之一：免费和 Plus 只给 Hydrogen，Neon、Carbon 只在 Pro、Ultra 中提供；任务模式不做自动路由，默认用最便宜的可用模型。资料中没有 Google 对这一安排的说明。

## 资料缺口

- Gemini 4 Hydrogen、Neon、Carbon 的发布资料与能力说明；Argon 的发布博客（10-13，只见于 UseWhichTool 的来源列表）与它被 Neon 取代的说明。
- Task 模式的免费档是否也换成 Helium；帮助页何时更新；Helium 与 Hydrogen 在 agent 中的独立对照。
- 各模型在任务中的用量消耗倍数；免费档用完额度后任务如何降级。
- 是否有为任务模式专门训练、微调的模型；Antigravity harness 的作用。

## 主要资料

- 官方：[帮助：Gemini 模型]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-gemini-models" >}})（档位表）；[发布说明 11-17]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-release-notes-tasks" >}})、[免费开放博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-tasks-gemini-free" >}})（Hydrogen）；[I/O 发布稿]({{< relref "/docs/gemini-spark/sources/official/2026-05-19-next-evolution-gemini-app" >}})、[3.7 Flash 发布]({{< relref "/docs/gemini-spark/sources/official/2026-08-13-gemini-3-7-flash-spark" >}})（早期模型）；[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})。
- 媒体：[ZDNET 免费版限额]({{< relref "/docs/gemini-spark/sources/media/2026-11-18-zdnet-tasks-free-limits" >}})、[数位时代实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-30-bnext-gemini-tasks-hands-on" >}})；[MarkTechPost 横评]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})、[Secmunch 九款比价]({{< relref "/docs/industry/sources/media/2026-11-29-secmunch-nine-agents-priced" >}})、[iThome 五款比较]({{< relref "/docs/industry/sources/media/2026-10-02-ithome-five-proactive-agents" >}})。
- 社区：[heysidekick 辨析]({{< relref "/docs/gemini-spark/sources/community/2026-11-25-heysidekick-tasks-vs-google-tasks" >}})；[Dots 与 Tasks 早报实测]({{< relref "/docs/industry/sources/community/2026-11-24-dots-vs-gemini-tasks-real-world-test" >}})。
- 2026-12-13 补充：[Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}})（模型表 11-17 至 11-22 换名、12-02 档位复核）、[UseWhichTool 13 款助手对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}})（Argon 博客标题与日期）、[四智能体同题实测]({{< relref "/docs/industry/sources/media/2026-12-02-four-agent-same-prompt-test" >}})、[Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}})、[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})（第三方写 Hydrogen；Gemini Minis 的模型）。
- 2027-01-01 补充：[Helium 发布]({{< relref "/docs/gemini-spark/sources/official/2026-12-18-helium-default-model" >}})（默认模型、基准与价格）、[帮助：Gemini 智能体]({{< relref "/docs/gemini-spark/sources/official/2026-12-31-help-use-manage-agent" >}})（仍写 Hydrogen）、[新 Gemini agent]({{< relref "/docs/gemini-spark/sources/official/2026-12-14-new-gemini-agent" >}})（Gemini 4 Live 模型）、[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}}) 12-19 版（Tasks 仍写 Hydrogen）。
