---
title: "AI 智能体的上下文工程：构建 Manus 的经验"
linkTitle: "Manus 上下文工程"
date: 2025-07-18
originalTitle: "Context Engineering for AI Agents: Lessons from Building Manus"
sourceUrl: "https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus"
author: "Yichao 'Peak' Ji"
publisher: "Manus"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-06
dateNote: "取自页面内嵌数据的 createdAt（2025-07-18，UTC），正文开头写 2025/7/18"
tags: [概念与演进, 记忆与上下文, 运行环境]
products: []
---

{{< source-info >}}

**收录说明**：用户 2026-12-06 决定为「概念与演进」主题（第三阶段总览篇的前置任务）收录；旧仓库 learning-ai-agent 总览篇的演进与定义部分引用过此文。直接下载。页面是 Next.js，正文取自页面内嵌的 RSC 数据（Markdown），6 张插图已下载。这是 Manus 本体（早于 Cue）的工程文章，不提 Cue；11 月收集 manus-cue 时曾因此判为不收（见 `skills/collect-manus-cue/SKILL.md`），这次为主题收录，放 industry，`products` 留空。

**内容摘要**：Manus 的 Yichao 'Peak' Ji 于 2025/7/18 分享构建 Manus 的上下文工程（context engineering）经验：团队选择押注上下文工程而非训练端到端模型，这样改进能以小时而非周计交付，并称框架已重写四次。文中的原则包括：围绕 KV-cache 设计（Manus 平均输入输出 token 比约 100:1，Claude Sonnet 缓存输入 0.30 USD/MTok、未缓存 3 USD/MTok）；用 logits 掩码（mask）而非移除工具；把文件系统当作上下文；通过不断改写 todo.md 复述目标来操纵注意力（一个典型任务平均约 50 次工具调用）；保留错误；避免被 few-shot 带入固定模式。

**保留理由**：「上下文工程」一词在 agent 语境下的一手出处之一，并给出执行循环（action、observation）与文件系统作为外部记忆的具体做法。

---

*2025/7/18    -*-*Yichao 'Peak' Ji*

在 [Manus](https://manus.im/app) 项目一开始，我和团队面临一个关键决策：是用开源基础模型训练一个端到端智能体模型（end-to-end agentic model），还是在前沿模型（frontier models）的[上下文学习（in-context learning）](https://arxiv.org/abs/2301.00234)能力之上构建智能体？

早在我从事 NLP 的第一个十年里，我们还没有这样的选择余地。在 [BERT](https://arxiv.org/abs/1810.04805) 的遥远年代（是的，已经七年了），模型必须先经过微调——并评估——才能迁移到新任务。这个过程每次迭代常常要花几周时间，尽管与今天的 LLM 相比，那些模型非常小。对于快速发展的应用，尤其是在尚未实现产品市场契合（pre-PMF）的阶段，如此缓慢的反馈循环（slow feedback loops）是致命的。这是我从上一家创业公司得到的惨痛教训，在那里我从零开始训练模型，用于[开放信息抽取（open information extraction）](https://en.wikipedia.org/wiki/Open_information_extraction)与语义搜索（semantic search）。后来 [GPT-3](https://arxiv.org/abs/2005.14165) 和 [Flan-T5](https://arxiv.org/abs/2210.11416) 出现了，我内部的模型一夜之间就变得无关紧要了。具有讽刺意味的是，正是这些模型标志着上下文学习（in-context learning）的开始——以及一条全新的前进道路。

这个来之不易的教训让选择变得清晰：**Manus 要押注上下文工程（context engineering）**。这使我们能够在几小时而不是几周内交付改进，并让我们的产品与底层模型保持正交：如果模型进步是上涨的潮水，我们希望 Manus 是那艘船，而不是钉在海床上的柱子。

然而，上下文工程结果证明远非简单直接。它是一门实验科学——我们已经重写了四次智能体框架，每次都是在发现了更好的上下文塑造方式之后。我们亲切地把架构搜索、提示词调试与经验性猜测这一手动过程称为「**随机*研究生*下降法（Stochastic Graduate Descent）**」（译注：原文为 "Stochastic *Graduate* Descent"，化用随机梯度下降法 stochastic gradient descent 的缩写 SGD）。它并不优雅，但确实有效。

这篇文章分享的是我们通过自己的「随机研究生下降法（SGD）」所到达的局部最优解（local optima）。如果你正在构建自己的 AI 智能体，我希望这些原则能帮你更快收敛。

### 围绕 KV 缓存设计

如果只能选一个指标，我认为 KV 缓存命中率（KV-cache hit rate）是生产级 AI 智能体唯一最重要的指标。它直接影响延迟与成本。要理解原因，先来看看一个[典型智能体](https://arxiv.org/abs/2210.03629)是如何运作的：

在收到用户输入后，智能体通过一连串工具使用来完成任务。在每次迭代中，模型根据当前上下文从预定义的动作空间（action space）中选择一个动作（action）。该动作随后在环境（environment）（例如 Manus 的虚拟机沙箱）中执行，产生一个观察（observation）。动作与观察被追加到上下文中，成为下一次迭代的输入。这一循环持续进行，直到任务完成。

可以想象，上下文随着每一步不断增长，而输出——通常是一个结构化函数调用——仍然相对较短。这使得与聊天机器人相比，智能体中预填充（prefilling）与解码（decoding）之比高度倾斜。例如，在 Manus 中，平均输入输出 token 之比约为 **100:1**。

幸运的是，具有相同前缀的上下文可以利用 [KV 缓存（KV-cache）](https://medium.com/@joaolages/kv-caching-explained-276520203249)，大幅降低首 token 时间（time-to-first-token，TTFT）与推理成本——无论你使用自托管模型还是调用推理 API。而且这可不是小数目：例如，使用 Claude Sonnet 时，缓存的输入 token 费用为 **0.30 USD/MTok**，而未缓存的为 **3 USD/MTok**——相差 10 倍。

![](images/img-01-9e0980.png)

从上下文工程的角度看，提高 KV 缓存命中率涉及几个关键做法：

1. **保持提示词前缀稳定。**由于 LLM 的[自回归（autoregressive）](https://en.wikipedia.org/wiki/Autoregressive_model)特性，即使只有一个 token 的差异，也会使该 token 之后的缓存失效。一个常见错误是在系统提示词的开头加入时间戳——尤其是精确到秒的时间戳。当然，它能让模型告诉你当前时间，但也会扼杀你的缓存命中率。

1. **让上下文只追加不修改。**避免修改先前的动作或观察结果。确保序列化是确定性的。许多编程语言和库在序列化 JSON 对象时不保证键顺序稳定，这会悄悄破坏缓存。

1. **在需要时显式标记缓存断点。**一些模型提供商或推理框架不支持自动增量前缀缓存，而是需要在上下文中手动插入缓存断点。在设置这些断点时，要考虑缓存可能过期的问题，至少要确保断点包含系统提示词的结尾。

此外，如果你使用 [vLLM](https://github.com/vllm-project/vllm) 等框架自托管模型，请确保已启用[前缀/提示缓存（prefix/prompt caching）](https://docs.vllm.ai/en/stable/design/v1/prefix_caching.html)，并使用会话 ID（session IDs）等技术，让请求在分布式 worker 之间保持一致的路由。

### 掩码，而非移除

随着智能体承担的能力越来越多，它的动作空间自然变得越来越复杂——直白地说，**工具数量**激增。最近 [MCP（模型上下文协议，Model Context Protocol）](https://modelcontextprotocol.io/introduction) 的流行更是火上浇油。如果你允许用户自行配置工具，相信我：总会有人把成百上千个来历不明的工具接入你精心策划的动作空间。结果，模型更可能选错动作或走低效路径。简而言之，你全副武装的智能体反而变笨了。

自然的反应是设计一个动态动作空间——也许用类似 [RAG（检索增强生成，Retrieval-Augmented Generation）](https://en.wikipedia.org/wiki/Retrieval-augmented_generation) 的方式按需加载工具。我们在 Manus 也尝试过。但我们的实验表明一条明确的规则：除非绝对必要，**避免在迭代中途动态添加或移除工具**。主要有两个原因：

1. 在大多数 LLM 中，工具定义在序列化后位于上下文靠前的位置，通常在系统提示词之前或之后。因此，任何改动都会使之后所有动作与观察的 KV 缓存失效。

1. 当先前的动作与观察仍引用当前上下文中已不再定义的工具时，模型会感到困惑。在没有[约束解码（constrained decoding）](https://platform.openai.com/docs/guides/structured-outputs)的情况下，这常常导致**模式违规（schema violations）或幻觉动作（hallucinated actions）**。

为了解决这个问题，同时仍改善动作选择，Manus 使用一个上下文感知的[状态机（state machine）](https://en.wikipedia.org/wiki/Finite-state_machine)来管理工具可用性。它不是移除工具，而是在解码过程中**掩码 token 的 logits（词元对数几率）**，以根据当前上下文阻止（或强制）选择某些动作。

![](images/img-02-23121c.png)

实际上，大多数模型提供商和推理框架都支持某种形式的**响应预填充（response prefill）**，它允许你在*不*修改工具定义的情况下约束动作空间。函数调用一般有三种模式（我们以 NousResearch 的 [Hermes 格式（Hermes format）](https://github.com/NousResearch/Hermes-Function-Calling) 为例）：

- **自动（Auto）**——模型可以选择调用函数或不调用。通过只预填充回复前缀实现：`<|im_start|>assistant`

- **必需（Required）**——模型必须调用函数，但选择不受约束。通过预填充到工具调用 token 实现：`<|im_start|>assistant<tool_call>`

- **指定（Specified）**——模型必须调用**来自特定子集**的函数。通过预填充到函数名开头实现：`<|im_start|>assistant<tool_call>{"name": “browser_`

利用这一点，我们通过直接掩码 token 的 logits 来约束动作选择。例如，当用户提供新的输入时，Manus 必须立即回复，而不是采取动作。我们还有意设计了具有一致前缀的动作名称——例如，所有浏览器相关工具都以 `browser_` 开头，命令行工具以 `shell_` 开头。这使我们能够轻松强制智能体在给定状态下只从某一组工具中选择，而无需使用有状态的 logits 处理器（stateful logits processors）。

这些设计有助于确保 Manus 智能体循环保持稳定——即使在模型驱动的架构（model-driven architecture）下也是如此。

### 把文件系统用作上下文

现代前沿 LLM 现在提供 128K token 或更大的上下文窗口。但在真实世界的智能体场景中，这往往还不够，有时甚至是个负担。常见的痛点有三个：

1. **观察结果可能非常庞大**，尤其是在智能体与网页或 PDF 等非结构化数据交互时。很容易超出上下文上限。

1. **模型性能往往在超过一定上下文长度后下降**，即使窗口在技术上支持。

1. **长输入很昂贵**，即使有前缀缓存。你仍然要为传输和预填充每个 token 付费。

为了解决这个问题，许多智能体系统会实现上下文截断或压缩策略。但过于激进的压缩不可避免地导致信息丢失。这个问题是根本性的：智能体本质上必须基于所有先前状态预测下一个动作——而你**无法**可靠地预测哪条观察结果可能在十步之后变得关键。从逻辑上讲，任何不可逆的压缩都带有风险。

这就是为什么在 Manus 中我们把**文件系统视为终极上下文**：大小不限、本质上持久、智能体自身可直接操作。模型学会按需读写文件——把文件系统不仅用作存储，而且用作结构化的外化记忆（externalized memory）。

![](images/img-03-82049f.png)

我们的压缩策略始终设计为可恢复的（restorable）。例如，只要保留 URL，网页内容就可以从上下文中丢弃；只要文档路径在沙箱中仍然可用，文档内容就可以省略。这使 Manus 能够在不永久丢失信息的情况下缩短上下文长度。

在开发这一功能时，我发现自己在想象，**状态空间模型（State Space Model，SSM）**要在智能体场景中有效工作需要什么条件。与 Transformer 不同，SSM 缺乏完整注意力机制，在长程反向依赖（long-range backward dependencies）上表现吃力。但如果它们能够掌握基于文件的记忆——把长期状态外化，而不是保留在上下文中——那么它们的速度和效率可能会开启一类全新的智能体。智能体 SSM 可能是[神经图灵机（Neural Turing Machines）](https://arxiv.org/abs/1410.5401)真正的继承者。

### 通过复述操纵注意力

如果你用过 Manus，你可能注意到了一个奇怪的现象：在处理复杂任务时，它往往会创建一个 **todo.md** 文件——并随着任务推进逐步更新它，勾掉已完成的事项。

这不只是可爱的行为——而是一种有意**操纵注意力**的机制。

![](images/img-04-5f5471.png)

在 Manus 中，一个典型任务平均需要约 **50 次工具调用**。这是一个很长的循环——而且由于 Manus 依靠 LLM 做决策，它很容易偏离主题或忘记早期目标，尤其是在长上下文或复杂任务中。

通过不断重写待办事项列表，Manus 把目标**复述到上下文的末尾**。这把全局计划推入模型的近期注意力范围，避免「**中间丢失**」（lost-in-the-middle）问题，减少目标错位（goal misalignment）。实际上，它在用自然语言把自身的注意力偏向任务目标——而无需特殊的架构改动。

### 把错误的东西留在里面

智能体会犯错。这不是缺陷——而是现实。语言模型会产生幻觉，环境会返回错误，外部工具会行为异常，意想不到的边界情况随时都会出现。在多步骤任务中，失败不是例外，而是循环的一部分。

然而，一种常见的冲动是隐藏这些错误：清理轨迹、重试动作，或重置模型状态，交给神奇的「[温度（temperature）](https://arxiv.org/abs/2405.00492)」去处理。这感觉更安全、更可控。但这是有代价的：**抹除失败就是抹除证据**。没有证据，模型就无法适应。

![](images/img-05-92e2bf.png)

根据我们的经验，改善智能体行为最有效的方法之一简单得令人吃惊：**把错误的步骤留在上下文中**。当模型看到一个失败的动作——以及随之产生的观察结果或堆栈跟踪——它会隐式地更新其内部信念。这使其先验远离类似的动作，降低重复同样错误的概率。
事实上，我们认为**错误恢复（error recovery）**是真正智能体行为最清晰的标志之一。然而在大多数学术工作和公开基准测试中，它仍未得到充分重视，这些工作往往关注理想条件下的任务成功率。

### 不要被少样本提示套住

[少样本提示（few-shot prompting）](https://www.promptingguide.ai/techniques/fewshot)是改进 LLM 输出的常用技术。但在智能体系统中，它可能以微妙的方式适得其反。

语言模型是出色的模仿者；它们会**模仿上下文中的行为模式**。如果你的上下文中充满了类似的过去动作-观察对，模型会倾向于遵循这种模式，即使它已不再是最优的。

在涉及重复决策或动作的任务中，这可能很危险。例如，用 Manus 帮助审阅一批 20 份简历时，智能体常常会陷入某种节奏——仅仅因为上下文中就是这样，就重复类似的动作。这会导致漂移、过度泛化（overgeneralization），有时甚至产生幻觉。

![](images/img-06-4d3d96.png)

解决办法是**增加多样性**。Manus 在动作与观察中引入少量结构化变化（structured variation）——不同的序列化模板、替代表述、顺序或格式上的微小噪声。这种受控的随机性有助于打破模式，微调模型的注意力。
换句话说，**不要用少样本提示把自己困在固定模式里**（译注：原文为 "don't few-shot yourself into a rut"，化用 few-shot 一词）。上下文越统一，智能体就越脆弱。

### 结论

上下文工程仍是一门新兴科学——但对智能体系统而言，它已经必不可少。模型可能变得更强、更快、更便宜，但再多的原始能力也无法取代对记忆、环境与反馈的需求。你如何塑造上下文，最终决定了你的智能体如何表现：运行速度、恢复能力与扩展规模。

在 Manus，我们通过反复重写、走入死胡同以及在数百万用户中的真实世界测试，学到了这些经验。我们分享的内容没有一条是普遍真理——但这些是对我们行之有效的模式。如果它们能帮你避免哪怕一次痛苦的迭代，这篇文章就完成了它的使命。

智能体的未来将一次一个上下文地建成。好好设计它们吧。
