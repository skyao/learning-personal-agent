---
title: "用 Claude Agent SDK 构建智能体"
linkTitle: "Claude Agent SDK"
date: 2025-09-29
originalTitle: "Building agents with the Claude Agent SDK"
sourceUrl: "https://claude.com/resources/articles/building-agents-with-the-claude-agent-sdk"
author: "Thariq Shihipar"
publisher: "Anthropic"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-06
dateNote: "页面显示 September 29, 2025，与 article:published_time 一致"
tags: [概念与演进, 运行环境, 记忆与上下文, 连接器]
products: []
---

{{< source-info >}}

**收录说明**：用户 2026-12-06 决定为「概念与演进」主题（第三阶段总览篇的前置任务）收录；旧仓库 learning-ai-agent 总览篇的演进与定义部分引用过此文。直接下载，删去页首分类、产品、日期、阅读时间与文末「相关文章」区块，5 张插图已下载。Anthropic 在 claude.com 发表的开发者文章，与 Claude Duet 无关，放 industry，`products` 留空。

**内容摘要**：Anthropic 文章称 Claude Code 已不只是编码工具，开始驱动其内部几乎所有主要 agent 循环，因此把 Claude Code SDK 更名为 Claude Agent SDK。核心设计原则是「给 agent 一台电脑」（give your agents a computer），让它像人一样工作。文章按「收集上下文 → 采取行动 → 验证工作 → 重复」的循环展开，以邮件 agent 为例：收集上下文用 agentic search 与文件系统、semantic search、subagents、compaction；行动用 tools、bash、代码生成、MCP；验证用规则、视觉反馈、LLM 作评判。文中列出的可构建类型含金融、个人助理、客户支持、深度研究 agent。

**保留理由**：官方对 agent harness 通用化的说明，给出「收集上下文、行动、验证」循环及 subagent、compaction、MCP 等组件的定义。

---

去年，我们与客户一道分享了[构建有效 agent](https://www.anthropic.com/engineering/building-effective-agents) 的经验。自那以后，我们发布了 [Claude Code](https://claude.com/product/claude-code)，这是一个我们最初为支持 Anthropic 内部开发者生产力而构建的智能体式（agentic）编码解决方案。

过去几个月里，Claude Code 已远不止是一个编码工具。在 Anthropic，我们一直在[用它](https://www.anthropic.com/news/how-anthropic-teams-use-claude-code)做深度研究、视频创作和记笔记，以及无数其他非编码应用。事实上，它已开始驱动我们几乎所有主要的 agent 循环（agent loop）。

换句话说，[驱动 Claude Code 的智能体框架（agent harness）](https://claude.com/resources/articles/harnessing-claudes-intelligence)（Claude Code SDK）同样可以驱动许多其他类型的 agent。为了体现这一更广阔的愿景，我们正把 Claude Code SDK 更名为 Claude Agent SDK。

本文将介绍我们构建 Claude Agent SDK 的原因、如何用它构建你自己的 agent，以及分享我们团队自身部署中总结出的最佳实践。

## 给 Claude 一台电脑

[Claude Code 背后的关键设计原则](https://www.youtube.com/watch?v=vLIDHi-1PVU)是，Claude 需要程序员每天使用的同样的工具。它需要能够在代码库中找到合适的文件、编写和编辑文件、做代码检查（lint）、运行代码、调试、编辑，有时还要反复采取这些行动，直到代码成功运行。

我们发现，通过让 Claude 访问用户的电脑（通过终端），它就具备了像程序员一样写代码所需的条件。

但这也让 Claude Code 中的 Claude 在*非*编码任务上同样有效。通过给它运行 bash 命令、编辑文件、创建文件和搜索文件的工具，Claude 可以读取 CSV 文件、搜索网络、构建可视化图表、解读指标，并从事各种各样的其他数字工作——简而言之，就是用一台电脑创建通用 agent。Claude Agent SDK 背后的关键设计原则是给你的 agent 一台电脑，让它们像人一样工作。

## 创建新型 agent

我们相信，给 Claude 一台电脑，就能解锁构建比以往更有效的 agent 的能力。例如，用我们的 SDK，开发者可以构建：

- **金融 agent（Finance agents）**：构建能够理解你的投资组合与目标，并通过访问外部 API、存储数据和运行代码进行计算来帮助你评估投资的 agent。
- **个人助理 agent（Personal assistant agents）**：构建能够帮你预订旅行、管理日历、安排约会、整理简报等工作的 agent，方式是连接你的内部数据源并跨应用跟踪上下文。
- **客户支持 agent（Customer support agents）**：构建能够处理高歧义用户请求的 agent，例如客服工单，方式是收集和查看用户数据、连接外部 API、回复用户消息，并在需要时升级给人工处理。
- **深度研究 agent（Deep research agents）**：构建能够跨大型文档集合开展全面研究的 agent，方式是搜索文件系统、分析并综合来自多个来源的信息、跨文件交叉引用数据，并生成详细报告。

以及更多。总的来说，SDK 为你提供了构建 agent 的基本构件（primitives），可用于你想自动化的任何工作流。

## 构建你的 agent 循环

在 Claude Code 中，Claude 常常按一个特定的反馈循环（feedback loop）运作：收集上下文 → 采取行动 → [验证工作](https://claude.com/resources/articles/building-verification-loops-in-claude-code-with-skills) → 重复。

![Agent 反馈循环](images/img-01-bca6b7.png)

Agent 常常按一个特定的反馈循环运作：收集上下文 → 采取行动 → 验证工作 → 重复。

这提供了一种有用的方式来思考其他 agent，以及应当赋予它们的能力。为了说明这一点，我们将以一个例子来演示如何用 Claude Agent SDK 构建一个邮件 agent。

## 收集上下文

开发 agent 时，你想给它的不只是一个提示词：它需要能够获取和更新自己的上下文。以下是 SDK 中的功能如何提供帮助。

### **Agentic 搜索与文件系统**

文件系统代表了*可能*被拉入模型上下文的信息。

当 Claude 遇到大文件，如日志或用户上传的文件时，它会决定用 `grep` 和 `tail` 之类的 bash 脚本来把它们加载进上下文。从本质上说，一个 agent 的文件夹与文件结构成为了一种形式的[上下文工程（context engineering）](http://anthropic.com/news/context-management)。

我们的邮件 agent 可能会把之前的对话存储在一个名为「Conversations」的文件夹中。这样，当被问及这些对话时，它就可以搜索它们来获取上下文。

![](images/img-02-523297.jpg)

### **语义搜索（Semantic search）**

[语义搜索（Semantic search）](https://www.anthropic.com/news/contextual-retrieval)通常比 agentic 搜索更快，但准确性较低、更难维护、透明度也更低。它涉及把相关上下文「分块（chunking）」，把这些块嵌入为向量，然后通过查询这些向量来搜索概念。鉴于其局限性，我们建议从 agentic 搜索开始，只有在需要更快的结果或更多变化时才加入语义搜索。

### **Subagent（Subagents）**

Claude Agent SDK 默认支持 subagent。[Subagent](https://docs.claude.com/en/api/agent-sdk/subagents)主要有两个用处。第一，它们支持并行化：你可以同时启动多个 subagent 处理不同的任务。第二，它们有助于管理上下文：subagent 使用自己的[隔离上下文窗口（isolated context window）](https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop)，只把相关信息发回给编排器（orchestrator），而不是它们的全部上下文。这使它们非常适合需要筛选大量信息、而其中大部分信息最终无用的任务。

在设计我们的邮件 agent 时，我们可能会给它一个「搜索 subagent」的能力。邮件 agent 然后可以并行分出多个搜索 subagent——每个针对你的邮件历史运行不同的查询——并让它们只返回相关的摘录，而不是完整的邮件线程。

### **压缩（Compaction）**

当 agent 长时间运行时，上下文维护变得至关重要。Claude Agent SDK 的 compact 功能会在接近上下文上限时自动总结之前的消息，这样你的 agent 就不会耗尽上下文。它基于 Claude Code 的 [compact 斜杠命令（compact slash command）](https://docs.claude.com/en/docs/claude-code/sdk/sdk-slash-commands#%2Fcompact-compact-conversation-history)。

## 采取行动

一旦收集了上下文，你会想给你的 agent 灵活的行动方式。

### **工具（Tools）**

[工具（Tools）](https://www.anthropic.com/engineering/writing-tools-for-agents)是你的 agent 执行的主要构件。工具在 Claude 的上下文窗口中占据显著位置，使其成为 Claude 在决定如何完成任务时会优先考虑的主要行动。这意味着你应当有意识地设计工具，以最大化上下文效率。更多最佳实践可见我们的博文《[为 agent 编写有效的工具——与 agent 一起](https://www.anthropic.com/engineering/writing-tools-for-agents)》。

因此，你的工具应当是你希望 agent 采取的主要行动。了解如何在 Claude Agent SDK 中制作[自定义工具（custom tools）](https://docs.claude.com/en/api/agent-sdk/custom-tools)。

对于我们的邮件 agent，我们可能会把「`fetchInbox`」或「`searchEmails`」这样的工具定义为 agent 的主要、最频繁的行动。

### **Bash 与脚本（Bash & scripts）**

Bash 作为通用工具很有用，可以让 agent 用一台电脑灵活地工作。

在我们的邮件 agent 中，用户可能把重要信息存储在附件里。Claude 可以编写代码下载 PDF、将其转换为文本，并通过调用来搜索其中有用的信息，如下图所示：

![](images/img-03-f4ac4d.jpg)

### **代码生成（Code generation）**

Claude Agent SDK 擅长代码生成——这是有充分理由的。代码精确、可组合、无限可复用，使其成为需要可靠执行复杂操作的 agent 的理想输出。

构建 agent 时，请思考：哪些任务适合用代码来表达？答案常常能解锁重要的能力。

例如，我们最近推出的 [Claude.AI 中的文件创建功能](https://www.anthropic.com/news/create-files)（[Claude.AI](http://claude.ai/redirect/website.v1.bdb29daa-1a07-41ec-87f6-579dc33634bd)）完全依赖代码生成。Claude 编写 Python 脚本来创建 Excel 电子表格、PowerPoint 演示文稿和 Word 文档，确保格式一致、功能复杂，而这用任何其他方式都难以实现。

在我们的邮件 agent 中，我们可能想允许用户为收到的邮件创建规则。为此，我们可以编写代码在该事件发生时运行：

![](images/img-04-ca9543.jpg)

### **MCP（MCPs）**

[模型上下文协议（Model Context Protocol）](https://modelcontextprotocol.io/)（MCP）提供与外部服务的标准化集成，自动处理身份验证与 API 调用。这意味着你可以把 agent 连接到 Slack、GitHub、Google Drive 或 Asana 等工具，而无需自己编写自定义集成代码或管理 OAuth 流程。

对于我们的邮件 agent，我们可能想 `search Slack messages` 来了解团队上下文，或 `check Asana tasks` 来查看是否已有人被指派处理某个客户请求。有了 MCP 服务器，这些集成开箱即用——你的 agent 只需调用 search\_slack\_messages 或 get\_asana\_tasks 这样的工具，剩下的由 MCP 处理。

不断壮大的 [MCP 生态系统（MCP ecosystem）](https://github.com/modelcontextprotocol/servers)意味着，随着预构建集成的出现，你可以快速为 agent 添加新能力，从而专注于 agent 行为本身。

## 验证你的工作

Claude Agent SDK 通过评估其工作来完成 agentic 循环。能够检查并改进自身输出的 agent 从根本上更可靠——它们在错误扩大之前发现错误、在偏离时自我纠正，并随着迭代不断改进。

关键是给 Claude 评估其工作的具体方法。以下是我们发现有效的三种方法：

### **定义规则（Defining rules）**

最好的反馈形式是为输出提供明确定义的规则，然后说明哪些规则失败了以及原因。

[代码检查（Code linting）](https://stackoverflow.com/questions/8503559/what-is-linting)是一种极好的基于规则的反馈形式。反馈越深入越好。例如，生成 TypeScript 并对其做代码检查，通常比生成纯 JavaScript 更好，因为它提供了多层额外的反馈。

生成邮件时，你可能想让 Claude 检查邮件地址是否有效（如果无效，抛出错误）以及用户之前是否给他们发过邮件（如果是，发出警告）。

### **视觉反馈（Visual feedback）**

当用 agent 完成视觉任务，如 UI 生成或测试时，视觉反馈（以截图或渲染图的形式）会很有帮助。例如，如果发送一封带 HTML 格式的邮件，你可以截取所生成邮件的截图并提供回模型，用于视觉验证与迭代改进。模型随后会检查视觉输出是否与所要求的一致。

例如：

- **布局（Layout）**——元素位置是否正确？间距是否合适？
- **样式（Styling）**——颜色、字体和格式是否如预期呈现？
- **内容层级（Content hierarchy）**——信息是否以正确的顺序和适当的强调呈现？
- **响应性（Responsiveness）**——看起来是否错乱或拥挤？（不过单张截图提供的视口信息有限）

使用 Playwright 这样的 MCP 服务器，你可以自动化这个视觉反馈循环——截取渲染后 HTML 的截图、捕获不同的视口尺寸，甚至测试交互元素——全部在你的 agent 工作流内完成。

![Claude 对 agent 生成的邮件正文提供视觉反馈。](images/img-05-ae7ab5.jpg)

来自大语言模型（LLM）的视觉反馈可以为你的 agent 提供有用的指导。

### **LLM 作评判（LLM as a judge）**

你还可以让另一个语言模型根据模糊规则「评判」你的 agent 的输出。这通常不是一种非常稳健的方法，而且可能带来较大的延迟代价，但对于任何性能提升都值得付出成本的应用，它会有所帮助。

我们的邮件 agent 可能会让一个单独的 subagent 评判其草稿的语气，看它们是否与用户之前的消息相符。

## 测试与改进你的 agent

在经历了几次 agent 循环之后，我们建议测试你的 agent，并确保它为其任务做好了充分准备。改进 agent 的最佳方式是仔细查看它的输出，尤其是它失败的情况，并设身处地为它着想：它是否具备完成这项工作所需的[合适工具](https://www.anthropic.com/engineering/writing-tools-for-agents)？

在评估你的 agent 是否为其工作做好充分准备时，还可以问以下问题：

- 如果你的 agent 误解了任务，它可能缺少关键信息。你能否调整搜索 API 的结构，让它更容易找到需要知道的信息？
- 如果你的 agent 反复在某项任务上失败，你能否在工具调用中添加一条正式规则来识别并修复这一失败？
- 如果你的 agent 无法修复自己的错误，你能否给它更有用或更有创意的工具，让它以不同的方式处理问题？
- 如果你的 agent 的性能随着你添加功能而变化，请基于客户使用情况构建一个有代表性的测试集，用于程序化评估（或称 eval）。

## 入门

Claude Agent SDK 让构建自主 agent 变得更容易，它让 Claude 能够访问一台可以编写文件、运行命令并迭代工作的电脑。

牢记 agent 循环（收集上下文、采取行动和验证工作），你可以构建可靠的、易于部署和迭代的 agent。

你今天就可以[开始使用](https://docs.claude.com/en/api/agent-sdk/overview) Claude Agent SDK。对于已经在 SDK 上构建的开发者，我们建议按照[这份指南](https://docs.claude.com/en/docs/claude-code/sdk/migration-guide)迁移到最新版本。

## 致谢

由 Thariq Shihipar 撰写，Molly Vorwerck、Suzanne Wang、Alex Isken、Cat Wu、Keir Bradwell、Alexander Bricken 与 Ashwin Bhat 提供笔记与编辑。
