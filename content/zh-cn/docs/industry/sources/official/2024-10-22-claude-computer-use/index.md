---
title: "介绍电脑使用、新版 Claude 3.5 Sonnet 与 Claude 3.5 Haiku"
linkTitle: "Claude 电脑使用"
date: 2024-10-22
originalTitle: "Introducing computer use, a new Claude 3.5 Sonnet, and Claude 3.5 Haiku"
sourceUrl: "https://www.anthropic.com/news/3-5-models-and-computer-use"
author: "未署名"
publisher: "Anthropic"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-06
dateNote: "页面显示 Oct 22, 2024，与 article:published_time 一致；article:modified_time 为 2026-10-13"
tags: [概念与演进, 运行环境, 模型, 发布]
products: []
---

{{< source-info >}}

**收录说明**：用户 2026-12-06 决定为「概念与演进」主题（第三阶段总览篇的前置任务）收录；旧仓库 learning-ai-agent 总览篇的演进与定义部分引用过此文。直接下载，删去页首目录、发布信息、主题标签与「相关文章」区块，2 张插图已下载。Anthropic 官方公告，与 Claude Duet 无关，放 industry，`products` 留空。

**内容摘要**：Anthropic 宣布升级版 Claude 3.5 Sonnet 与新模型 Claude 3.5 Haiku，并推出公开测试版的计算机使用（computer use）能力：开发者可通过 API 让 Claude 像人一样看屏幕、移动光标、点击按钮、输入文字，文中称 Claude 3.5 Sonnet 是首个提供该能力公测的前沿模型，目前仍属实验性、有时笨拙且易出错。Anthropic 说明做法是教模型通用的计算机技能，而不是为单项任务做专用工具。OSWorld 上 Claude 3.5 Sonnet 仅截图类别得分 14.9%（次优系统 7.8%），给更多步数时为 22.0%；SWE-bench Verified 从 33.4% 升至 49.0%。文中还提到滚动、拖拽、缩放仍有困难、建议先用于低风险任务，并开发了识别 computer use 使用与危害的分类器。

**保留理由**：计算机使用能力的官方首次发布说明，给出「通用计算机技能而非专用工具」的思路和当时的 OSWorld 基线。可作为工作环境（操作 GUI）这条线的时间节点证据。

---

今天，我们宣布推出升级版 Claude 3.5 Sonnet，以及一个新模型 Claude 3.5 Haiku。升级版 Claude 3.5 Sonnet 较前代全面提升，尤其在编码方面进步显著——而编码正是它原本就领先的领域。Claude 3.5 Haiku 在许多评测中与我们此前最大的模型 Claude 3 Opus 性能相当，速度与上一代 Haiku 相近。

我们同时推出一项具有开创性的新能力，现进入公开测试：计算机使用（computer use）。[即日起可通过 API 使用](https://docs.anthropic.com/en/docs/build-with-claude/computer-use)，开发者可以让 Claude 像人一样使用计算机——看屏幕、移动光标、点击按钮、输入文字。Claude 3.5 Sonnet 是首个在公开测试中提供计算机使用（computer use）能力的前沿 AI 模型。现阶段它仍属[实验性](https://www.anthropic.com/news/developing-computer-use)——有时笨拙、容易出错。我们提前发布计算机使用（computer use），是为了收集开发者的反馈，预计这一能力会随时间迅速改进。

Asana、Canva、Cognition、DoorDash、Replit 和 The Browser Company 已经开始探索这些可能，完成需要几十步、有时甚至几百步的任务。例如，Replit 正利用 Claude 3.5 Sonnet 的计算机使用（computer use）能力与界面导航（UI navigation），开发一项关键功能，用于在其 Replit Agent 产品中评估正在构建的应用。

![视频缩略图](images/img-01-1fa47e.webp)

升级版 Claude 3.5 Sonnet 现已向所有用户开放。从今天起，开发者可以在 Anthropic API、Amazon Bedrock 和 Google Cloud 的 Vertex AI 上使用计算机使用（computer use）测试版进行开发。新版 Claude 3.5 Haiku 将于本月晚些时候发布。

![](images/img-02-f1c891.webp)

## Claude 3.5 Sonnet：业界领先的软件工程能力

更新后的 [Claude 3.5 Sonnet](https://www.anthropic.com/claude/sonnet) 在行业基准测试中全面提升，尤其在智能体编码（agentic coding）与工具使用（tool use）任务上进步显著。编码方面，它在 [SWE-bench Verified](https://www.swebench.com/) 上的成绩从 33.4% 提升至 49.0%，高于所有公开模型——包括 OpenAI o1-preview 这类推理模型，以及为智能体编码专门设计的系统。它在 [TAU-bench](https://github.com/sierra-research/tau-bench)（一项智能体工具使用任务）上的成绩也有所提升：零售领域从 62.6% 升至 69.2%，更具挑战性的航空领域从 36.0% 升至 46.0%。新版 Claude 3.5 Sonnet 以与前代相同的价格和速度提供这些改进。

早期客户反馈表明，升级版 Claude 3.5 Sonnet 是 AI 驱动编码的一次重大飞跃。GitLab 在 DevSecOps 任务中测试了该模型，发现它推理能力更强（各用例提升最高达 10%），且没有增加延迟，是驱动多步软件开发流程的理想选择。Cognition 将新版 Claude 3.5 Sonnet 用于自主 AI 评估，与上一版本相比，在编码、规划和问题解决方面都有大幅改进。The Browser Company 在用该模型自动化基于网络的工作流程时指出，Claude 3.5 Sonnet 的表现超过了他们此前测试过的每一个模型。

作为我们持续与外部专家合作的一部分，新版 Claude 3.5 Sonnet 模型的联合部署前测试由美国 AI 安全研究所（US AI Safety Institute，US AISI）与英国安全研究所（UK Safety Institute，UK AISI）进行。

我们还针对灾难性风险评估了升级版 Claude 3.5 Sonnet，发现我们[《负责任扩展政策》（Responsible Scaling Policy）](https://www.anthropic.com/news/announcing-our-updated-responsible-scaling-policy)中所述的 ASL-2 标准对该模型仍然适用。

## Claude 3.5 Haiku：顶尖水平兼顾经济实惠与速度

[Claude 3.5 Haiku](https://www.anthropic.com/claude/haiku) 是我们最快模型的下一代。速度与 Claude 3 Haiku 相近，Claude 3.5 Haiku 在每一项技能上都有所提升，在许多智能基准测试中甚至超过了上一代中最大的模型 Claude 3 Opus。Claude 3.5 Haiku 在编码任务上尤其出色。例如，它在 SWE-bench Verified 上得分 40.6%，超过了许多使用公开顶尖模型的智能体——包括最初的 Claude 3.5 Sonnet 和 GPT-4o。

凭借低延迟、更好的指令遵循（instruction following）与更准确的工具使用，Claude 3.5 Haiku 非常适合面向用户的产品、专门的子智能体任务，以及从海量数据（如购买记录、定价或库存记录）中生成个性化体验。

Claude 3.5 Haiku 将于本月晚些时候通过我们的自有 API、Amazon Bedrock 和 Google Cloud 的 Vertex AI 提供——最初为纯文本模型，图像输入随后推出。

## 以负责任的方式教 Claude 操作计算机

通过计算机使用（computer use），我们正在尝试一些本质上全新的东西。我们不是为帮助 Claude 完成单项任务而制作专用工具，而是在教它通用的计算机技能——让它能够使用为人类设计的各种标准工具和软件程序。开发者可以利用这一新兴能力来自动化重复流程、[构建和测试软件](https://www.youtube.com/watch?v=vH2f7cjXjKI)，以及[开展研究这类开放式任务](https://youtu.be/jqx18KgIzAE)。

为实现这些通用技能，我们构建了一个 API，让 Claude 能够感知计算机界面并与之交互。开发者可以集成这个 API，让 Claude 把指令（例如「使用我电脑上和网上的数据填写这张表格」）转化为计算机命令（例如检查电子表格；移动光标打开网页浏览器；导航到相关网页；用这些网页上的数据填写表格；等等）。在评估 AI 模型像人一样使用计算机能力的 [OSWorld](https://os-world.github.io/) 上，Claude 3.5 Sonnet 在仅截图类别中得分 14.9%——明显高于次优 AI 系统的 7.8%。在完成任务时给予更多步数后，Claude 得分为 22.0%。

虽然我们预计这一能力会在未来几个月内迅速改进，但 Claude 目前使用计算机的能力还不完善。有些人做起来毫不费力的动作——滚动、拖拽、缩放——目前对 Claude 来说仍有难度，我们鼓励开发者从低风险任务开始探索。由于计算机使用（computer use）可能为垃圾信息、虚假信息或欺诈这类更常见的威胁提供新的途径，我们正在采取积极主动的做法来推动其安全部署。我们开发了新的分类器，可以识别计算机使用（computer use）何时被使用、以及是否正在造成危害。关于这一新技能背后的研究过程，以及对安全措施的进一步讨论，可以在我们关于[开发计算机使用（computer use）](http://anthropic.com/news/developing-computer-use)一文了解更多。

## 展望未来

从这项仍处于最初阶段的技术的早期部署中学习，将帮助我们更好地理解能力不断增强的 AI 系统的潜力与影响。

我们很高兴你来探索[我们的新模型](https://assets.anthropic.com/m/1cd9d098ac3e6467/original/Claude-3-Model-Card-October-Addendum.pdf)与计算机使用（computer use）公开测试版，并欢迎你[与我们分享反馈](mailto:feedback@anthropic.com)。我们相信这些进展将为你与 Claude 的合作方式开辟新的可能，也期待看到你将创造出什么。
