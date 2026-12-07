---
title: "长时运行智能体的有效 harness"
linkTitle: "Anthropic：长任务 harness"
date: 2025-11-26
originalTitle: "Effective harnesses for long-running agents"
sourceUrl: "https://www.anthropic.com/research/effective-harnesses-for-long-running-agents"
author: "Justin Young"
publisher: "Anthropic"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-06
dateNote: "页面显示 Nov 26, 2025，与 article:published_time 一致"
tags: [概念与演进, 持续执行, 记忆与上下文]
products: []
---

{{< source-info >}}

**收录说明**：用户 2026-12-06 决定为「概念与演进」主题（第三阶段总览篇的前置任务）收录；旧仓库 learning-ai-agent 总览篇的演进与定义部分引用过此文。直接下载，删去页首目录、发布信息、主题标签与「相关文章」区块，1 张动图已下载（约 530 KB，未超限）。Anthropic 工程文章，与 Claude Duet 无关，放 industry，`products` 留空。

**内容摘要**：Anthropic 讨论长时间运行 agent 在跨多个上下文窗口时难以持续推进的问题：每个新会话都没有此前的记忆。方案是两部分：首个会话的初始化 agent（initializer agent）建立 init.sh、claude-progress.txt 和初始 git commit，之后每个会话的编码 agent（coding agent）一次只做一个功能并留下结构化更新。文中以复刻 claude.ai 为例，功能清单超过 200 项，用 JSON 的 passes 字段记录状态；观察到的失败模式包括一次做太多、过早宣布完成、未经端到端测试就标记完成，并通过 Puppeteer MCP 浏览器自动化改善测试。未决问题是单一通用 agent 与多 agent 架构孰优，以及能否推广到其他领域。

**保留理由**：长任务 harness 的官方一手说明，给出跨上下文窗口交接的具体机制（进度文件、git 历史、功能清单）。

---

随着 AI agent 的能力不断增强，开发者越来越多地要求它们承担需要数小时甚至数天工作的复杂任务。然而，让 agent 跨多个上下文窗口持续取得进展仍然是一个未解决的问题。

长时运行 agent 的核心挑战在于，它们必须在离散的会话中工作，而每个新会话开始时都没有此前发生过的事情的记忆。想象一个由轮班工程师负责的软件项目，每个新工程师到来时都对上一班发生的事情一无所知。由于上下文窗口有限，而且大多数复杂项目无法在单个窗口内完成，agent 需要一种方法来弥合编码会话之间的鸿沟。

我们开发了一个双管齐下的方案，让 [Claude Agent SDK](https://platform.claude.com/docs/en/agent-sdk/overview) 能够跨多个上下文窗口有效工作：一个**初始化 agent（initializer agent）**，在首次运行时搭建环境；以及一个**编码 agent（coding agent）**，负责在每次会话中取得渐进式进展，同时为下一次会话留下清晰的产物。你可以在随附的[快速上手指南（quickstart）](https://github.com/anthropics/claude-quickstarts/tree/main/autonomous-coding)中找到代码示例。

## 长时运行 agent 的问题

Claude Agent SDK 是一个强大的通用 agent harness，擅长编码，也擅长其他需要模型使用工具来收集上下文、制定计划并执行的任务。它具备上下文管理能力，如压缩（compaction），使 agent 能够在不耗尽上下文窗口的情况下处理任务。理论上，有了这样的设置，agent 应该能够在任意长的时间里持续做有用的工作。

然而，仅靠压缩（compaction）是不够的。开箱即用的情况下，即使是像 Opus 4.5 这样的前沿编码模型，在 Claude Agent SDK 上跨多个上下文窗口循环运行，如果只给它一个高层次的提示词，比如「构建一个 [claude.ai](http://claude.ai) 的克隆」，也无法构建出生产质量的 Web 应用。

Claude 的失败表现为两种模式。第一，agent 倾向于一次做太多——本质上是试图一次性完成（one-shot）整个应用。这常常导致模型在实现中途耗尽上下文，留给下一个会话的是一个实现了一半且没有文档记录的功能。agent 然后不得不猜测发生了什么，并花费大量时间试图让基础应用重新工作起来。即使有压缩（compaction），这种情况也会发生，因为压缩并不总能向下一个 agent 传递完全清晰的指令。

第二种失败模式常常出现在项目后期。在一些功能已经构建完成之后，后来的某个 agent 实例会四处看看，发现已经取得了进展，便宣布工作已完成。

这把问题分解为两部分。第一，我们需要搭建一个初始环境，为给定提示词要求的所有功能打下基础，使 agent 能够一步一步、逐个功能地工作。第二，我们应当提示每个 agent 在朝着目标取得渐进式进展的同时，在会话结束时把环境留在干净的状态。所谓「干净的状态」，我们指的是适合合并到主分支的那种代码：没有重大 bug、代码井然有序且文档完善，而且一般来说，开发者可以轻松开始新功能的工作，而无需先清理一堆无关的烂摊子。

在内部实验中，我们用一个两部分的方案解决了这些问题：

1. 初始化 agent（Initializer agent）：第一次 agent 会话使用一个专门的提示词，要求模型搭建初始环境：一个 `init.sh` 脚本、一个记录 agent 已做工作的 claude-progress.txt 文件，以及一个展示已添加文件的初始 git 提交。
2. 编码 agent（Coding agent）：之后的每次会话都要求模型取得渐进式进展，然后留下结构化更新。[1](#footnote-1)

这里的关键洞见是找到一种方法，让 agent 在以全新上下文窗口开始时快速了解工作状态，这通过 claude-progress.txt 文件配合 git 历史来实现。这些做法的灵感来自了解高效软件工程师每天的工作方式。

## 环境管理

在更新后的 [Claude 4 提示词指南（Claude 4 prompting guide）](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/claude-4-best-practices#multi-context-window-workflows)中，我们分享了一些多上下文窗口工作流的最佳实践，包括一种 harness 结构，它使用「针对第一个上下文窗口的不同提示词」。这个「不同的提示词」要求初始化 agent 用未来编码 agent 有效工作所需的全部必要上下文来搭建环境。在这里，我们对这种环境的一些关键组成部分做更深入的介绍。

### 功能清单（Feature list）

为了解决 agent 一次性完成应用或过早认为项目已完成的问题，我们提示初始化 agent 编写一份全面的功能需求文件，扩展用户的初始提示词。在 [claude.ai](http://claude.ai) 克隆示例中，这意味着超过 200 项功能，例如「用户可以打开一个新聊天、输入查询、按回车，并看到 AI 的回复」。这些功能最初都被标记为「未通过（failing）」，以便之后的编码 agent 清楚地了解完整功能应有的样子。

```
{
    "category": "functional",
    "description": "New chat button creates a fresh conversation",
    "steps": [
      "Navigate to main interface",
      "Click the 'New Chat' button",
      "Verify a new conversation is created",
      "Check that chat area shows welcome state",
      "Verify conversation appears in sidebar"
    ],
    "passes": false
  }
```

我们提示编码 agent 只能通过更改 passes 字段的状态来编辑这个文件，并使用措辞强烈的指令，例如「删除或编辑测试是不可接受的，因为这可能导致功能缺失或出现 bug」（译注：原文为 "It is unacceptable to remove or edit tests because this could lead to missing or buggy functionality."）。经过一些实验，我们最终选择使用 JSON，因为与 Markdown 文件相比，模型不太可能不恰当地更改或覆盖 JSON 文件。

### 渐进式进展（Incremental progress）

有了这个初始环境脚手架，编码 agent 的下一次迭代被要求一次只处理一个功能。这种渐进式方法最终证明对解决 agent 一次做太多的倾向至关重要。

一旦开始渐进式工作，模型在做出代码更改后把环境留在干净的状态仍然至关重要。在我们的实验中，我们发现引出这种行为的最佳方式是要求模型用描述性的提交信息把进展提交到 git，并在进度文件中写下进展摘要。这让模型能够用 git 回滚糟糕的代码更改并恢复代码库的工作状态。

这些方法还提高了效率，因为它们消除了 agent 猜测发生了什么并花费时间试图让基础应用重新工作起来的需要。

### 测试（Testing）

我们观察到的最后一个主要失败模式是 Claude 倾向于在没有经过适当测试的情况下就把功能标记为完成。在没有明确提示的情况下，Claude 倾向于做出代码更改，甚至用单元测试或针对开发服务器的 `curl` 命令做测试，但却未能认识到该功能端到端并不能正常工作。

在构建 Web 应用的情况下，一旦明确提示使用浏览器自动化工具并像人类用户一样进行所有测试，Claude 在端到端验证功能方面大多做得很好。

![Claude 通过 Puppeteer MCP 服务器在测试 claude.ai 克隆时截取的屏幕截图。](images/img-01-70367c.gif)

Claude 通过 Puppeteer MCP 服务器在测试 claude.ai 克隆时截取的屏幕截图。

为 Claude 提供这类测试工具极大地提升了性能，因为 agent 能够发现并修复仅从代码看并不明显的 bug。

仍有一些问题存在，例如 Claude 视觉能力的局限以及浏览器自动化工具的局限，使得识别每一种 bug 都很困难。例如，Claude 无法通过 Puppeteer MCP 看到浏览器原生的 alert 弹窗，因此依赖这些弹窗的功能往往更容易出 bug。

## 快速上手

有了上述一切之后，每个编码 agent 都会被提示按一系列步骤来了解情况，其中一些相当基础，但仍然有帮助：

1. *运行 `pwd` 查看你所在的目录。你只能编辑这个目录中的文件。*
2. *阅读 git 日志和进度文件，了解最近在做什么。*
3. *阅读功能清单文件，选择优先级最高且尚未完成的功能来处理。*

这种方法在每次会话中都能为 Claude 节省一些 token，因为它不必再琢磨如何测试代码。让初始化 agent 编写一个可以运行开发服务器的 init.sh 脚本，然后在实现新功能之前先跑一遍基本的端到端测试，也很有帮助。

在 claude.ai 克隆的案例中，这意味着 agent 总是先启动本地开发服务器，并使用 Puppeteer MCP 开始一个新聊天、发送消息并接收回复。这确保 Claude 能够快速识别应用是否被留在了损坏状态，并立即修复任何已有的 bug。如果 agent 转而开始实现新功能，很可能会让问题更糟。

鉴于以上所有情况，一个典型会话开始时的助手消息如下：

```
[Assistant] I'll start by getting my bearings and understanding the current state of the project.
[Tool Use] <bash - pwd>
[Tool Use] <read - claude-progress.txt>
[Tool Use] <read - feature_list.json>
[Assistant] Let me check the git log to see recent work.
[Tool Use] <bash - git log --oneline -20>
[Assistant] Now let me check if there's an init.sh script to restart the servers.
<Starts the development server>
[Assistant] Excellent! Now let me navigate to the application and verify that some fundamental features are still working.
<Tests basic functionality>
[Assistant] Based on my verification testing, I can see that the fundamental functionality is working well. The core chat features, theme switching, conversation loading, and error handling are all functioning correctly. Now let me review the tests.json file more comprehensively to understand what needs to be implemented next.
<Starts work on a new feature>
```

## Agent 失败模式与解决方案

| 问题（Problem） | 初始化 Agent 的行为（Initializer Agent Behavior） | 编码 Agent 的行为（Coding Agent Behavior） |
| --- | --- | --- |
| Claude 过早宣布整个项目完成。 | 根据输入规范搭建功能清单文件：搭建一个结构化的 JSON 文件，其中包含端到端功能描述的列表。 | 在会话开始时阅读功能清单文件。选择一个功能开始处理。 |
| Claude 把环境留在有 bug 或进展未记录的状态。 | 编写初始 git 仓库和进度说明文件。 | 会话开始时阅读进度说明文件和 git 提交日志，并对开发服务器运行基本测试以发现任何未记录的 bug。会话结束时写一个 git 提交和进度更新。 |
| Claude 过早把功能标记为完成。 | 搭建功能清单文件。 | 自行验证所有功能。只有经过仔细测试后才把功能标记为「通过（passing）」。 |
| Claude 必须花时间弄清如何运行应用。 | 编写一个可以运行开发服务器的 `init.sh` 脚本。 | 会话开始时阅读 `init.sh`。 |

总结长时运行 AI agent 中四种常见的失败模式与解决方案。

## 未来工作

这项研究展示了长时运行 agent harness 中的一组可能解决方案，使模型能够跨多个上下文窗口取得渐进式进展。然而，仍有一些未决问题。

最值得注意的是，单个通用编码 agent 是否在各上下文中表现最佳，或者多 agent 架构是否能实现更好的性能，这一点仍不清楚。专门的 agent，如测试 agent、质量保证 agent 或代码清理 agent，似乎可以在软件开发生命周期中的子任务上做得更好，这一点看来是合理的。

此外，这个演示针对全栈 Web 应用开发进行了优化。未来的一个方向是把这些发现推广到其他领域。这些经验中的部分或全部很可能可以应用于例如科学研究或金融建模所需的长时运行 agentic 任务类型。

## 脚注

01在本文中，我们之所以称它们为不同的 agent，仅仅是因为它们有不同的初始用户提示词。除此之外，系统提示词、工具集和整体 agent harness 都是相同的。

## 致谢

由 Justin Young 撰写。特别感谢 David Hershey、Prithvi Rajasakeran、Jeremy Hadfield、Naia Bouscal、Michael Tingley、Jesse Mu、Jake Eaton、Marius Buleandara、Maggie Vo、Pedram Navid、Nadine Yasser 和 Alex Notov 的贡献。

这项工作体现了 Anthropic 多个团队的共同努力，他们让 Claude 能够安全地进行长时程自主软件工程，尤其是代码强化学习（code RL）团队与 Claude Code 团队。有兴趣参与的候选人欢迎前往 [anthropic.com/careers](http://anthropic.com/careers) 申请。
