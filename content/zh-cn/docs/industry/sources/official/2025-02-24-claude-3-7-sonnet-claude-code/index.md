---
title: "Claude 3.7 Sonnet 与 Claude Code"
linkTitle: "Claude 3.7 与 Claude Code"
date: 2025-02-24
originalTitle: "Claude 3.7 Sonnet and Claude Code"
sourceUrl: "https://www.anthropic.com/news/claude-3-7-sonnet"
author: "未署名"
publisher: "Anthropic"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-06
dateNote: "页面显示 Feb 24, 2025，与 article:published_time 一致"
tags: [概念与演进, 模型, 运行环境, 发布]
products: []
---

{{< source-info >}}

**收录说明**：用户 2026-12-06 决定为「概念与演进」主题（第三阶段总览篇的前置任务）收录；旧仓库 learning-ai-agent 总览篇的演进与定义部分引用过此文。直接下载，删去页首目录、发布信息、主题标签与「相关文章」区块，6 张插图已下载。Anthropic 官方公告，与 Claude Duet 无关，放 industry，`products` 留空。

**内容摘要**：Anthropic 发布 Claude 3.7 Sonnet，称其为市场上首个混合推理模型（hybrid reasoning model），既可近乎即时作答，也可进行可见的逐步扩展思考；API 用户可控制思考预算，上限为 128K 输出 token。价格与前代相同：每百万输入 token 3 美元、输出 15 美元（含思考 token）。同时推出命令行智能体编码工具 Claude Code（有限研究预览），可搜索读取代码、编辑文件、写并运行测试、提交推送到 GitHub、使用命令行工具；内部早期测试中一次完成了通常需要 45 分钟以上手工的任务。文中称 Claude 3.7 Sonnet 在 SWE-bench Verified 和 TAU-bench 上达到当时最优；附录说明 SWE-bench 用最小脚手架（bash 工具与字符串替换文件编辑工具），在 489 个可解题上得 63.7%，高算力设置为 70.3%。

**保留理由**：Claude Code 的官方首次发布说明，给出其最初的能力范围和计划改进项（如长时间运行命令），并说明 SWE-bench 的最小脚手架做法。是命令行智能体与扩展思考出现时间节点的一手证据。

---

今天，我们发布 Claude 3.7 Sonnet[1](#footnote-1)，这是迄今为止我们最智能的模型，也是市场上首个混合推理模型（hybrid reasoning model）。Claude 3.7 Sonnet 可以给出近乎即时的回答，也可以进行对用户可见的逐步扩展思考[对用户可见](https://youtu.be/t3nnDXa81Hs)。API 用户还可以精细控制模型*可以思考多长时间*。

Claude 3.7 Sonnet 在编码和前端 Web 开发方面表现出尤为显著的提升。同时，我们还推出一款用于智能体编码（agentic coding）的命令行工具 Claude Code。Claude Code 以有限研究预览的形式提供，让开发者可以直接从终端把大量工程任务交给 Claude。

![展示 Claude Code 入门引导的屏幕](images/img-01-d00823.webp)

Claude 3.7 Sonnet 现已在所有 [Claude](https://claude.ai/new) 套餐中提供——包括 Free、Pro、Team 和 Enterprise——以及 [Claude Developer Platform](https://docs.claude.com/en/docs/about-claude/models)、[Amazon Bedrock](https://aws.amazon.com/bedrock/claude/) 和 [Google Cloud 的 Vertex AI](https://cloud.google.com/vertex-ai/generative-ai/docs/partner-models/use-claude)。扩展思考模式（extended thinking mode）在除免费版 Claude 之外的所有产品中均可使用。

在标准模式和扩展思考模式下，Claude 3.7 Sonnet 的价格与前代相同：每百万输入 token 3 美元，每百万输出 token 15 美元——其中包括思考 token。

## Claude 3.7 Sonnet：让前沿推理变得实用

我们开发 Claude 3.7 Sonnet 所秉持的理念与市场上的其他推理模型不同。正如人类用同一个大脑既做快速回应又做深度思考一样，我们认为推理应当是前沿模型的一种集成能力，而不是一个完全独立的模型。这种统一的方法也为用户带来更无缝的体验。

Claude 3.7 Sonnet 在几个方面体现了这一理念。首先，Claude 3.7 Sonnet 既是普通 LLM 又是推理模型，二者合而为一：你可以自行选择何时让模型正常作答、何时让它[在回答前思考更久](https://www.anthropic.com/research/visible-extended-thinking)。在标准模式下，Claude 3.7 Sonnet 是 Claude 3.5 Sonnet 的升级版。在[扩展思考模式](https://docs.anthropic.com/en/docs/build-with-claude/extended-thinking)下，它会在回答前自我反思，从而提升在数学、物理、指令遵循、编码和许多其他任务上的表现。我们通常发现，在两种模式下给模型的提示方式大体相似。

其次，通过 API 使用 Claude 3.7 Sonnet 时，用户还可以控制思考的*预算*（budget）：你可以让 Claude 思考不超过 N 个 token，N 可取不超过其 128K token 输出上限的任意值。这样你就可以用速度（和成本）换取回答质量。

第三，在开发推理模型时，我们对数学和计算机科学竞赛题的优化程度有所降低，转而把重点放在更能反映企业实际使用 LLM 方式的现实任务上。

[早期测试](https://www.anthropic.com/claude/sonnet#customer-stories)表明，Claude 在编码能力上全面领先：Cursor 指出，Claude 在现实编码任务上再次成为同类最佳，从处理复杂代码库到高级工具使用等多个方面都有显著提升。Cognition 发现，它在规划代码变更和处理全栈更新方面远胜于任何其他模型。Vercel 强调了 Claude 在复杂智能体工作流方面的出色精确度，而 Replit 已成功部署 Claude 从零构建复杂的 Web 应用和仪表盘，而其他模型会在此处停滞。在 Canva 的评估中，Claude 始终能产出设计品味出色、可直接用于生产的代码，并大幅减少错误。

![显示 Claude 3.7 Sonnet 在 SWE-bench Verified 上达到最优的柱状图](images/img-02-522bc1.webp)

Claude 3.7 Sonnet 在 SWE-bench Verified 上达到最优表现，该基准评估 AI 模型解决现实软件问题的能力。关于脚手架（scaffolding）的更多信息见附录。

![显示 Claude 3.7 Sonnet 在 TAU-bench 上达到最优的柱状图](images/img-03-ca3061.webp)

Claude 3.7 Sonnet 在 TAU-bench 上达到最优表现，该框架测试 AI 智能体在涉及用户与工具交互的复杂现实任务上的表现。关于脚手架的更多信息见附录。

![比较前沿推理模型的基准测试表](images/img-04-1ac58f.webp)

Claude 3.7 Sonnet 在指令遵循、通用推理、多模态能力和智能体编码方面都表现出色，扩展思考在数学和科学方面带来了显著提升。除传统基准外，它甚至在我们的 [Pokémon 游戏测试](https://www.anthropic.com/research/visible-extended-thinking)中胜过了以往所有模型。

## Claude Code

自 2024 年 6 月以来，Sonnet 一直是全球开发者的首选模型。今天，我们通过推出 [Claude Code](https://docs.anthropic.com/en/docs/agents-and-tools/claude-code)——我们的首款智能体编码工具——以有限研究预览的形式，进一步赋能开发者。

Claude Code 是一位积极的协作者，可以搜索和阅读代码、编辑文件、编写并运行测试、提交代码并推送到 GitHub，还可以使用命令行工具——每一步都让你参与其中。

![视频缩略图](images/img-05-422590.jpg)

Claude Code 还是一个早期产品，但已经成为我们团队不可或缺的工具，尤其是在测试驱动开发、调试复杂问题和大规模重构方面。在早期测试中，Claude Code 一次就完成了通常需要 45 分钟以上手工操作的任务，减少了开发时间和开销。

在接下来的几周里，我们计划根据自己的使用情况不断改进它：提高工具调用的可靠性、增加对长时间运行命令的支持、改进应用内渲染，并扩展 Claude 对自身能力的理解。

我们推出 Claude Code 的目标是更好地了解开发者如何使用 Claude 进行编码，从而为未来模型的改进提供依据。通过[加入本次预览](https://docs.anthropic.com/en/docs/agents-and-tools/claude-code/overview#install-and-authenticate)，你将获得与我们构建和改进 Claude 所用的同样强大的工具，而你的反馈将直接塑造它的未来。

## 在你的代码库中使用 Claude

我们还改进了 Claude.ai 上的编码体验。我们的 GitHub 集成现已在所有 Claude 套餐中提供——开发者可以直接把代码仓库连接到 Claude。

Claude 3.7 Sonnet 是迄今为止我们最好的编码模型。凭借对你的个人项目、工作项目和开源项目更深入的理解，它在修复错误、开发功能和编写文档方面，成为你最重要的 GitHub 项目更强大的伙伴。

## 负责任地构建

我们对 Claude 3.7 Sonnet 进行了广泛的测试与评估，并与外部专家合作，确保它符合我们在安全性、安全和可靠性方面的标准。Claude 3.7 Sonnet 还能对有害请求与良性请求作出更细致的区分，相比前代，[不必要的拒绝减少了 45%](https://www.anthropic.com/claude-3-7-sonnet-system-card)。

本次发布的[系统卡片（system card）](https://www.anthropic.com/claude-3-7-sonnet-system-card)涵盖了多个类别的新安全结果，详细分解了我们负责任扩展政策（Responsible Scaling Policy）的评估，其他 AI 实验室和研究者可以将这些评估应用于自己的工作。该卡片还讨论了计算机使用带来的新风险，特别是提示词注入攻击（prompt injection），并说明了我们如何评估这些漏洞、训练 Claude 抵御和缓解它们。此外，它还探讨了推理模型可能带来的安全益处：理解模型如何做决策的能力，以及模型推理是否真正值得信赖和可靠。阅读完整的[系统卡片](https://www.anthropic.com/claude-3-7-sonnet-system-card)以了解更多。

## 展望未来

Claude 3.7 Sonnet 和 Claude Code 标志着我们在通向真正增强人类能力的 AI 系统之路上迈出了重要一步。凭借深度推理、自主工作和有效协作的能力，它们让我们更接近这样一个未来：AI 丰富并扩展[人类能够取得的成就](https://darioamodei.com/machines-of-loving-grace)。

![展示 Claude 从助手发展为开拓者的里程碑时间线](images/img-06-6f6657.webp)

我们很期待你探索这些新能力，看看你会用它们创造出什么。一如既往，在我们不断改进和发展模型的过程中，欢迎你提供[反馈](mailto: feedback@anthropic.com)。

### 评估数据来源

- [Grok](https://x.ai/blog/grok-3)
- [Gemini 2 Pro](https://developers.googleblog.com/en/gemini-2-family-expands/)
- [o1 and o3-mini](https://openai.com/index/openai-o3-mini/)
- [o1 补充资料](https://cdn.openai.com/o1-system-card-20241205.pdf)
- [o1 TAU-bench](https://web.archive.org/web/20250203044057/https://openai.com/index/o1-and-new-tools-for-developers/)
- [o3-mini 补充资料](https://cdn.openai.com/o3-mini-system-card-feb10.pdf)
- [Deepseek R1](https://github.com/deepseek-ai/DeepSeek-R1/blob/main/DeepSeek_R1.pdf)

### TAU-bench

**关于脚手架的信息**

这些分数是在航空公司智能体政策（Airline Agent Policy）的提示词附录下取得的，该附录指示 Claude 更好地使用「规划」工具，在多轮轨迹中，模型被鼓励在解题时把自己的想法写下来，这与我们通常的思考模式不同，以最好地发挥其推理能力。为容纳 Claude 因使用更多思考而产生的额外步骤，最大步数（按模型补全次数计数）从 30 步提高到 100 步（大多数轨迹在 30 步以内完成，只有一条轨迹超过 50 步）。

此外，Claude 3.5 Sonnet（新版）的 TAU-bench 分数与我们发布时最初报告的分数不同，原因是此后数据集做了小幅改进。我们在更新后的数据集上重新运行，以便与 Claude 3.7 Sonnet 更准确地比较。

### SWE-bench Verified

**关于脚手架的信息**

解决 SWE-bench 这类开放式智能体任务有许多方法。有些方法把决定调查或编辑哪些文件、运行哪些测试的大部分复杂性交给了更传统的软件，只让核心语言模型在预定位置生成代码，或从更有限的动作集合中选择。Agentless（[Xia 等，2024](https://arxiv.org/abs/2407.01489)）是一个流行的框架，用于评估 Deepseek 的 R1 及其他模型，它通过基于提示词和嵌入的文件检索机制、补丁定位，以及针对回归测试的 best-of-40 拒绝采样（rejection sampling）来增强智能体。其他脚手架（例如 [Aide](https://aide.dev/blog/sota-bitter-lesson)）则以重试、best-of-N 或蒙特卡洛树搜索（Monte Carlo Tree Search，MCTS）的形式，为模型补充额外的测试时算力。

对于 Claude 3.7 Sonnet 和 Claude 3.5 Sonnet（新版），我们采用了一种简单得多的方法，只使用最少的脚手架：模型在一次会话中自行决定运行哪些命令、编辑哪些文件。我们的主要「无扩展思考」pass@1 结果只是为模型配备了[此处描述的两种工具](https://www.anthropic.com/research/swe-bench-sonnet)——一个 bash 工具和一个通过字符串替换操作的文件编辑工具——以及上文 TAU-bench 结果中提到的「规划工具」。由于基础设施限制，在我们的内部基础设施上实际上只有 489/500 个问题可解（即黄金解法能通过测试；译注：原文为 "golden solution"，指官方参考解法）。对于我们的基础 pass@1 分数（译注：原文为 "vanilla pass@1 score"，vanilla 在此处指未加额外优化的基准版本），我们把 11 个不可解的问题计为失败，以与[官方排行榜](https://www.swebench.com/#verified)保持一致。为保持透明，我们另外公布了在我们基础设施上无法运行的测试用例。

对于我们的「高算力」数值，我们采用了额外的复杂性和并行测试时算力，具体如下：

- 我们用上述脚手架采样多个并行尝试
- 我们丢弃那些破坏仓库中可见回归测试的补丁，类似于 Agentless 采用的拒绝采样方法；注意，这里没有使用任何隐藏测试信息。
- 然后，我们用一个评分模型对剩余尝试进行排序，该模型类似于我们在[研究文章](https://www.anthropic.com/news/visible-extended-thinking)中描述的 GPQA 和 AIME 结果，并选择其中最好的一次提交。

这在我们基础设施上可运行的 n=489 个已验证任务子集上得到了 70.3% 的分数。不使用该脚手架时，Claude 3.7 Sonnet 在同一子集上的 SWE-bench Verified 分数为 63.7%。与我们内部基础设施不兼容而被排除的 11 个测试用例如下：

- scikit-learn\_\_scikit-learn-14710
- django\_\_django-10097
- psf\_\_requests-2317
- sphinx-doc\_\_sphinx-10435
- sphinx-doc\_\_sphinx-7985
- sphinx-doc\_\_sphinx-8475
- matplotlib\_\_matplotlib-20488
- astropy\_\_astropy-8707
- astropy\_\_astropy-8872
- sphinx-doc\_\_sphinx-8595
- sphinx-doc\_\_sphinx-9711

## 脚注

01 从[命名](https://www.anthropic.com/news/3-5-models-and-computer-use)中得到的教训。
