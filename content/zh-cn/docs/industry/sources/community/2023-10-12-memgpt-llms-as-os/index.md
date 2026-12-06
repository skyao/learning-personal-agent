---
title: "MemGPT：把 LLM 当作操作系统"
linkTitle: "MemGPT 论文"
date: 2023-10-12
originalTitle: "MemGPT: Towards LLMs as Operating Systems"
sourceUrl: "https://arxiv.org/abs/2310.08560"
altUrls: ["https://ar5iv.labs.arxiv.org/html/2310.08560"]
author: "Charles Packer 等"
publisher: "arXiv（UC Berkeley）"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-06
updatedAt: "2024-02-12"
dateNote: "arXiv v1 提交于 2023-10-12；存档依据 ar5iv 渲染的最新版（v2，2024-02-12）"
tags: [概念与演进, 记忆与上下文]
products: []
---

{{< source-info >}}

**收录说明**：用户 2026-12-06 决定为「概念与演进」主题（第三阶段总览篇的前置任务）收录；旧仓库 learning-ai-agent 总览篇的演进与定义部分引用过此文。取自 ar5iv（arXiv 官方实验室的 HTML 渲染，对应最新版 v2），删去 ar5iv 页面导航与页脚。ar5iv 渲染版没有插图，图注、表格与附录中的提示词保留。作者来自 UC Berkeley，按第三方研究者的论文放 community，`products` 留空。

**内容摘要**：论文提出虚拟上下文管理（virtual context management），借鉴操作系统的分层内存与分页机制，让固定窗口的 LLM 获得「无限上下文」的错觉，并据此实现 MemGPT。系统把提示词 token 作为主上下文（main context，含系统指令、工作上下文、FIFO 队列），把归档与回忆存储作为外部上下文（external context），由 LLM 通过函数调用自己搬运数据；队列管理器在提示词超过警告阈值（例如窗口的 70%）时插入「内存压力」警告，达到刷新阈值（例如 100%）时清出队列。事件（用户消息、系统消息、定时事件）触发推理，函数调用带 request_heartbeat 标志时可连续链式调用，不带则让出控制权。实验在深度记忆检索（DMR）任务上，GPT-4 的准确率从 32.1% 升至 92.5%，GPT-4 Turbo 从 35.3% 升至 93.4%，GPT-3.5 Turbo 从 38.7% 升至 66.9%；文档问答中 MemGPT 表现不随上下文长度增加而下降。

**保留理由**：「LLM 自己管理记忆」与分层记忆的出处，是记忆与上下文这条线的早期一手论文。其事件触发与定时事件的控制流设计，也可用来说明智能体不依赖用户消息即可运行。

---

Charles Packer
所属机构：University of California, Berkeley
通讯作者：[cpacker@berkeley.edu](mailto:cpacker@berkeley.edu)

Sarah Wooders
所属机构：University of California, Berkeley

Kevin Lin
所属机构：University of California, Berkeley

Vivian Fang
所属机构：University of California, Berkeley

Shishir G. Patil
所属机构：University of California, Berkeley

Ion Stoica
所属机构：University of California, Berkeley

Joseph E. Gonzalez
所属机构：University of California, Berkeley

###### 摘要

大语言模型（large language models，LLMs）变革了 AI，但受限于有限的上下文窗口（context window），在长对话和文档分析等任务中的效用受到阻碍。为了能够使用超出有限上下文窗口的上下文，我们提出了虚拟上下文管理（virtual context management），这是一种借鉴传统操作系统中分层内存系统（hierarchical memory system）的技术，该系统通过在物理内存与磁盘之间分页（paging）来提供扩展虚拟内存的错觉。
利用这一技术，我们引入了 MemGPT（MemoryGPT），一个智能管理不同存储层级（storage tier）的系统，以在 LLM 有限的上下文窗口内有效提供扩展的上下文。
我们在两个领域评估了我们受操作系统启发的设计，这两个领域中现代 LLM 有限的上下文窗口严重制约了其性能：文档分析——MemGPT 能够分析远超底层 LLM 上下文窗口的大型文档；以及多会话聊天——MemGPT 可以创建对话智能体，通过与用户的长期互动记住、反思并动态演化。
我们在 <https://research.memgpt.ai> 发布了 MemGPT 的代码和实验数据。

## 1 引言

近年来，大语言模型（LLMs）及其底层的 Transformer 架构（Vaswani et al., [2017](#bib.bib30); Devlin et al., [2018](#bib.bib7); Brown et al., [2020](#bib.bib3); Ouyang et al., [2022](#bib.bib22)）已成为对话式 AI 的基石，并催生了大量消费级和企业级应用。尽管取得了这些进展，LLM 使用的有限固定长度上下文窗口显著阻碍了它们在长对话或长文档推理方面的适用性。
例如，最广泛使用的开源 LLM 在超出最大输入长度之前，只能支持几十轮来回消息或推理一篇短文档（Touvron et al., [2023](#bib.bib28)）。

直接扩展 Transformer 的上下文长度会因 Transformer 架构的自注意力机制（self-attention mechanism）而导致计算时间和内存成本呈二次增长，这使得设计新的长上下文架构成为紧迫的研究挑战（Dai et al., [2019](#bib.bib6); Kitaev et al., [2020](#bib.bib14); Beltagy et al., [2020](#bib.bib1)）。
虽然开发更长的模型是一个活跃的研究领域（Dong et al., [2023](#bib.bib8)），但即使我们能够克服上下文扩展的计算挑战，最近的研究表明，长上下文模型难以有效利用额外的上下文（Liu et al., [2023a](#bib.bib19)）。
因此，鉴于训练最先进的 LLM 所需的大量资源以及上下文扩展收益递减，迫切需要支持长上下文的替代技术。

在本文中，我们研究如何在继续使用固定上下文模型的同时，提供无限上下文的错觉。
我们的方法借鉴了虚拟内存分页（virtual memory paging）的思想，该思想通过在主内存与磁盘之间分页数据，使应用能够处理远超可用内存的数据集。
我们利用 LLM 智能体函数调用（function calling）能力的最新进展（Schick et al., [2023](#bib.bib27); Liu et al., [2023b](#bib.bib20)），设计了 MemGPT，一个用于虚拟上下文管理的、受操作系统启发的 LLM 系统。
通过函数调用，LLM 智能体可以读写外部数据源、修改自己的上下文，并选择何时向用户返回响应。

这些能力使 LLM 能够有效地在上下文窗口（类似于操作系统中的「主内存」）与外部存储之间「换入」和「换出」信息（译注：原文作 "effective"，疑为 "effectively" 之误），类似于传统操作系统中的分层内存。
此外，函数调用可用于管理上下文管理、响应生成与用户交互之间的控制流。这使智能体能够针对单个任务迭代修改其上下文中的内容，从而更有效地利用其有限的上下文。

在 MemGPT 中，我们把上下文窗口视为一种受限的内存资源，并为 LLM 设计了类似于传统操作系统中使用的内存层级（memory tier）的内存层级（memory hierarchy）（Patterson et al., [1988](#bib.bib24)）（译注：原文作 "hiearchy"，疑为 "hierarchy" 之误）。
传统操作系统中的应用与虚拟内存（virtual memory）交互，操作系统通过将溢出数据分页到磁盘，并在应用访问数据时（通过页错误（page fault））将其取回内存，从而提供一种错觉：可用的内存资源比物理（即主）内存中实际可用的更多。
为了提供类似的更长上下文长度的错觉（类似于虚拟内存），我们允许 LLM 通过一个「LLM 操作系统」来管理放入自身上下文（类似于物理内存）的内容，我们称之为 MemGPT。MemGPT 使 LLM 能够检索上下文中缺失的相关历史数据，也能将不太相关的数据从上下文中逐出到外部存储系统中。
图 [3](#S1.F3 "Figure 3 ‣ 1 Introduction ‣ MemGPT: Towards LLMs as Operating Systems") 展示了 MemGPT 的组成部分。

图 1：
MemGPT（左）在收到关于上下文空间有限的系统提醒后，将数据写入持久内存。

内存层级、操作系统函数与基于事件的控制流的结合，使 MemGPT 能够使用具有有限上下文窗口的 LLM 处理无界上下文。
为了展示我们这个新的受操作系统启发的 LLM 系统的效用，我们在两个领域评估 MemGPT，这两个领域中现有 LLM 的性能受到有限上下文的严重限制：文档分析——标准文本文件的长度会很快超过现代 LLM 的输入容量；以及对话智能体——受有限对话窗口约束的 LLM 在长时间对话中缺乏上下文感知、人设一致性（persona consistency）与长期记忆。
在这两种场景下，MemGPT 都能够克服有限上下文的局限，优于现有的基于 LLM 的方法。

图 2：
MemGPT（左）可以搜索上下文之外的数据，将相关信息带入当前上下文窗口。

图 3：
在 MemGPT 中，一个固定上下文的 LLM 处理器由分层内存系统和让它管理自身内存的函数增强。
LLM 的提示词 token（输入），即*主上下文（main context）*，由系统指令、工作上下文（working context）与一个 FIFO 队列组成。
LLM 的补全 token（输出）由函数执行器解释为函数调用。
MemGPT 使用函数在主上下文与*外部上下文（external context）*（归档与回忆存储数据库）之间移动数据。
LLM 可以通过在其输出中生成一个特殊的关键字参数（request\_heartbeat=true）来请求立即进行后续 LLM 推理，从而将函数调用链接在一起；函数链接正是 MemGPT 能够执行多步检索来回答用户查询的原因。

## 2 MemGPT（MemoryGPT）

MemGPT 受操作系统启发的多级内存架构区分了两种主要的内存类型：主上下文（类似于主内存/物理内存/RAM）与外部上下文（类似于磁盘内存/磁盘存储）。
主上下文由 LLM 的*提示词 token*组成——主上下文中的任何内容都被视为*处于上下文中（in-context）*，LLM 处理器可以在推理期间访问。
外部上下文是指保存在 LLM 固定上下文窗口之外的任何信息。
这些*上下文之外（out-of-context）*的数据必须始终被显式移入主上下文，才能在推理期间传递给 LLM 处理器。
MemGPT 提供了函数调用，让 LLM 处理器无需任何用户干预即可管理自己的内存（译注：原文此处缺动词，疑为 "that allow the LLM processor to manage…"）。

### 2.1 主上下文（*提示词 token*）

MemGPT 中的提示词 token 分为三个连续的部分：系统指令、工作上下文与 FIFO 队列。系统指令是只读的（静态的），包含关于 MemGPT 控制流、不同内存层级的预期用途以及如何使用 MemGPT 函数的信息（例如如何检索上下文之外的数据）。工作上下文是一个固定大小的可读写非结构化文本块，只能通过 MemGPT 函数调用写入。在对话场景中，工作上下文旨在用于存储关于用户以及智能体所采用人设的关键事实、偏好和其他重要信息，使智能体能够与用户流畅对话。
FIFO 队列存储消息的滚动历史，包括智能体与用户之间的消息，以及系统消息（例如内存警告）和函数调用的输入与输出。FIFO 队列的第一个位置存储一条系统消息，其中包含已被逐出队列的消息的递归摘要。

### 2.2 队列管理器（Queue Manager）

队列管理器（queue manager）管理回忆存储与 FIFO 队列中的消息。当系统收到一条新消息时，队列管理器将收到的消息追加到 FIFO 队列，拼接提示词 token 并触发 LLM 推理以生成 LLM 输出（补全 token）。队列管理器将收到的消息和生成的 LLM 输出都写入回忆存储（MemGPT 消息数据库）。当通过 MemGPT 函数调用检索回忆存储中的消息时，队列管理器将它们追加到队列尾部，以将其重新插入 LLM 的上下文窗口。

队列管理器还负责通过队列逐出策略控制上下文溢出。当提示词 token 超过底层 LLM 上下文窗口的「警告 token 数」（例如上下文窗口的 70%）时，队列管理器会在队列中插入一条系统消息，警告 LLM 即将发生队列逐出（「内存压力（memory pressure）」警告），以便 LLM 使用 MemGPT 函数将 FIFO 队列中包含的重要信息存储到工作上下文或归档存储（一个存储任意长度文本对象的可读写数据库）。当提示词 token 超过「刷新 token 数」（例如上下文窗口的 100%）时，队列管理器会刷新队列以释放上下文窗口中的空间：队列管理器逐出特定数量的消息（例如上下文窗口的 50%），使用现有的递归摘要和被逐出的消息生成新的递归摘要。队列被刷新后，被逐出的消息不再处于上下文中，LLM 也无法立即查看（译注：原文为 "are no longer in-context and immediately viewable"，此处 "immediately viewable" 与前文矛盾，疑漏 "not"），不过它们会无限期地存储在回忆存储中，并可通过 MemGPT 函数调用读取。

### 2.3 函数执行器（处理 *补全 token*）

MemGPT 通过由 LLM 处理器生成的函数调用，编排主上下文与外部上下文之间的数据移动。
内存编辑与检索完全是自主导向的：MemGPT 根据当前上下文自主更新和搜索自己的内存。
例如，它可以决定何时在上下文之间移动条目（例如当对话历史变得过长时，如图 [1](#S1.F1 "Figure 1 ‣ 1 Introduction ‣ MemGPT: Towards LLMs as Operating Systems") 所示），并修改其主上下文以更好地反映其对当前目标与职责的演变理解（如图 [3](#S1.F3 "Figure 3 ‣ 1 Introduction ‣ MemGPT: Towards LLMs as Operating Systems") 所示）。
我们通过在系统指令中提供明确的指令来实现自主导向的编辑与检索，这些指令指导 LLM 如何与 MemGPT 内存系统交互。这些指令包括两个主要部分：（1）内存层级及其各自用途的详细描述；（2）系统可以调用以访问或修改内存的函数模式（function schema，附带自然语言描述）。

在每个推理周期中，LLM 处理器将主上下文（拼接为单个字符串）作为输入，并生成一个输出字符串。
MemGPT 解析该输出字符串以确保正确性，如果解析器验证了函数参数，则执行该函数。
结果，包括发生的任何运行时错误（例如尝试向已达最大容量的主上下文添加内容），随后由 MemGPT 反馈给处理器。这种反馈循环使系统能够从其行动中学习并相应地调整其行为。
对上下文限制的感知是使自主编辑机制有效工作的关键方面，为此 MemGPT 会用关于 token 限制的警告提示处理器，以指导其内存管理决策。
此外，我们的内存检索机制在设计时也考虑到了这些 token 约束，并实现了分页（pagination），以防止检索调用溢出上下文窗口。

表 1：
比较常用模型与 LLM API 的上下文长度（数据收集于 2024 年 1 月）。
\*假设预提示（preprompt）为 1k token、平均消息大小约为 ∼\scriptstyle\mathtt{\sim}50 token（约 ∼\scriptstyle\mathtt{\sim}250 字符）的近似消息数。「开源（Open）」指模型是开源或开放权重（相对于仅通过 API 提供）。

|  |  |  |  |
| --- | --- | --- | --- |
|  |  | 上下文窗口 | |
| 模型 / API 名称 | 开源？ | Token 数 | ∗消息数 |
| Llama (1) | ✓ | 2k | 20 |
| Llama 2 | ✓ | 4k | 60 |
| GPT-3.5 Turbo (release) | ✗ | 4k | 60 |
| Mistral 7B | ✓ | 8k | 140 |
| GPT-4 (release) | ✗ | 8k | 140 |
| GPT-3.5 Turbo | ✗ | 16k | 300 |
| GPT-4 | ✗ | 32k | ∼\scriptstyle\mathtt{\sim}600 |
| Claude 2 | ✗ | 100k | ∼\scriptstyle\mathtt{\sim}2000 |
| GPT-4 Turbo | ✗ | 128k | ∼\scriptstyle\mathtt{\sim}2600 |
| Yi-34B-200k | ✓ | 200k | ∼\scriptstyle\mathtt{\sim}4000 |

### 2.4 控制流与函数链接（Function Chaining）

在 MemGPT 中，*事件（event）*触发 LLM 推理：事件是 MemGPT 的广义输入，可以包括用户消息（在聊天应用中）、系统消息（例如主上下文容量警告）、用户交互（例如用户刚刚登录的提醒，或用户完成文档上传的提醒），以及按固定时间表运行的定时事件（使 MemGPT 能够在没有用户干预的情况下「无提示（unprompted）」运行）。
MemGPT 用解析器处理事件，将其转换为可追加到主上下文的纯文本消息，最终作为输入送入 LLM 处理器。

许多实际任务需要按顺序调用多个函数，例如，浏览单次查询的多页结果，或从不同的查询中整理主上下文中不同文档的数据。
函数链接（function chaining）使 MemGPT 能够在将控制权交还给用户之前，依次执行多个函数调用。
在 MemGPT 中，调用函数时可以带一个特殊标志，请求在所请求的函数执行完成后立即将控制权交还给处理器。
如果存在该标志，MemGPT 会将函数输出加入主上下文（而非暂停处理器执行）（译注：原文此句不完整，"and (as opposed to pausing processor execution)" 后缺谓语；按字面译出）。
如果不存在该标志（即一次*让出（yield）*），MemGPT 将等到下一个外部事件触发（例如用户消息或定时中断）时才运行 LLM 处理器。

图 4：
一个对话片段示例，其中 MemGPT（左）更新已存储的信息。这里的信息存储在工作上下文内存中（位于提示词 token 内）。

## 3 实验

我们在两个长上下文领域评估 MemGPT：对话智能体与文档分析。对于对话智能体，我们扩展了现有的多会话聊天（Multi-Session Chat，MSC）数据集（Xu et al., [2021](#bib.bib33)），并引入了两个新的对话任务，用于评估智能体在长对话中保留知识的能力。对于文档分析，我们在（Liu et al., [2023a](#bib.bib19)）的现有任务上对 MemGPT 进行基准测试，任务包括长文档上的问答与键值检索。我们还提出了一项新的嵌套键值检索任务，要求整理多个数据源的信息，以测试智能体整理多个数据源信息的能力（多跳检索（multi-hop retrieval））。我们公开发布了增强后的 MSC 数据集、嵌套键值检索数据集以及 2000 万篇维基百科文章的嵌入数据集，以促进未来的研究。我们的基准测试代码见 <https://research.memgpt.ai>。

实现细节。在讨论 OpenAI 模型时，除非另有说明，「GPT-4 Turbo」指特定的 gpt-4-1106-preview 模型端点（上下文窗口为 128,000128,000），「GPT-4」指 gpt-4-0613（上下文窗口为 8,1928,192），「GPT-3.5 Turbo」指 gpt-3.5-turbo-1106（上下文窗口为 16,38516,385）（译注：原文三个窗口数字均作重复书写，如 "128,000128,000"，疑为抽取重复，照录）。在实验中，我们将 MemGPT 与所有基线模型（GPT-4、GPT-4 Turbo 与 GPT 3.5）一起运行，以展示底层模型性能如何影响 MemGPT。

### 3.1 用于对话智能体的 MemGPT

虚拟伴侣和个性化助手等对话智能体旨在与用户进行自然的长期互动，可能持续数周、数月甚至数年。这给固定长度上下文的模型带来了挑战，因为它们只能引用有限的对话历史。一个「无限上下文」智能体应当能够无缝处理持续的交流，没有边界或重置。在与用户对话时，这样的智能体必须满足两个关键标准：
（1）一致性（Consistency）——智能体应当保持对话连贯。提到的新事实、偏好与事件应当与用户和智能体此前的陈述一致。
（2）参与度（Engagement）——智能体应当利用关于用户的长期知识来个性化响应。引用此前的对话能让对话更自然、更引人入胜。

因此，我们从这两个标准评估我们提出的系统 MemGPT：
（1）MemGPT 是否利用其记忆来改善对话一致性？它能否记住过去互动中的相关事实、偏好与事件以保持连贯？
（2）MemGPT 是否通过利用记忆产生更引人入胜的对话？它是否会自发地结合长期的用户信息来个性化消息？
通过从一致性与参与度进行评估，我们可以确定，与固定上下文基线相比，MemGPT 处理长期对话互动挑战的能力如何。它满足这些标准的能力将表明，无界上下文是否为对话智能体带来了有意义的好处。

表 2：
深度记忆检索（DMR）性能。

在这项任务中，智能体被问到一个关于先前对话（第 1–5 会话）中讨论过的话题的具体问题。
智能体的回答根据标准答案（gold answer）评分。
MemGPT 显著优于固定上下文基线。

| 模型 | 准确率 ⇑ | ROUGE-L（R）⇑ |
| --- | --- | --- |
| GPT-3.5 Turbo | 38.7% | 0.394 |
| ++ MemGPT | 66.9% | 0.629 |
| GPT-4 | 32.1% | 0.296 |
| ++ MemGPT | 92.5% | 0.814 |
| GPT-4 Turbo | 35.3% | 0.359 |
| ++ MemGPT | 93.4% | 0.827 |

数据集。
我们在 Xu et al.（[2021](#bib.bib33)）提出的多会话聊天（MSC）数据集上评估 MemGPT 与我们的固定上下文基线，该数据集包含由人类标注者生成的多会话聊天记录，每位标注者被要求在所有会话期间扮演一个一致的人设。MSC 中的每次多会话聊天共有五个会话，每个会话大约由十几条消息组成。
作为一致性实验的一部分，我们创建了一个新会话（第 6 会话），其中包含同一两个人设之间的一组问答。

#### 3.1.1 深度记忆检索任务（一致性）。

我们基于 MSC 数据集引入了一项新的「深度记忆检索（deep memory retrieval，DMR）」任务，旨在测试对话智能体的一致性。在 DMR 中，对话智能体被用户问到一个明确回指先前对话的问题，且预期答案范围非常窄。我们使用一个单独的 LLM 生成了 DMR 问答对，该 LLM 被指示写出一个由一位用户向另一位用户提出的问题，只有利用从过去会话中获得的知识才能正确回答（详见附录）。

我们使用 ROUGE-L 分数（Lin, [2004](#bib.bib17)）与一个「LLM 评判器（LLM judge）」来对照「标准回答（gold response）」评估生成回答的质量，该评判器被指示评估生成的回答是否与标准回答一致（GPT-4 已被证明与人类评估者高度一致（Zheng et al., [2023](#bib.bib35)））。
在实践中，我们注意到生成的回答（来自 MemGPT 与基线）通常比标准回答更啰嗦。
我们使用 ROUGE-L 召回率（R）指标，以考虑生成的智能体回复相对于较短的标准答案标签的啰嗦程度。

表 3：
对话开场白性能。
智能体的对话开场白使用与标准人设标签的相似度分数（SIM-1/3）以及与人类创建的开场白的相似度分数（SIM-H）进行评估。
MemGPT 能够以多种底层模型超越人类创建的对话开场白的性能。

| 方法 | ⇑ SIM-1 | SIM-3 | SIM-H |
| --- | --- | --- | --- |
| 人类 | 0.800 | 0.800 | 1.000 |
| GPT-3.5 Turbo | 0.830 | 0.812 | 0.817 |
| GPT-4 | 0.868 | 0.843 | 0.773 |
| GPT-4 Turbo | 0.857 | 0.828 | 0.767 |

MemGPT 利用记忆保持连贯：
表 [2](#S3.T2 "Table 2 ‣ 3.1 MemGPT for conversational agents ‣ 3 Experiments ‣ MemGPT: Towards LLMs as Operating Systems") 展示了 MemGPT 与固定记忆基线相比的性能。
我们比较了使用不同底层 LLM 的 MemGPT，并与不使用 MemGPT 的基础 LLM 作为基线进行比较。
基线能够看到过去五次对话的有损摘要，以模拟扩展的递归摘要流程，而 MemGPT 则可以访问完整的对话历史，但必须通过分页搜索查询来回忆记忆（以便将其带入主上下文）。
在这项任务中，我们看到 MemGPT 明显改善了底层基础 LLM 的性能：从 MemGPT 换到相应的 LLM 基线时，准确率与 ROUGE 分数都明显下降。

#### 3.1.2 对话开场白任务（参与度）。

在「对话开场白（conversation opener）」任务中，我们评估智能体撰写引人入胜的消息的能力，这些消息利用先前对话中积累的知识。
为了使用 MSC 数据集评估对话开场白的「引人入胜程度」，我们将生成的开场白与标准人设进行比较：一个引人入胜的对话开场白应当利用人设中包含的一个（或几个）数据点，而在 MSC 中，人设有效地总结了所有先前会话中积累的知识。
我们还与人类生成的标准开场白进行比较，即下一会话中的第一条回复。
我们在表 [3](#S3.T3 "Table 3 ‣ 3.1.1 Deep memory retrieval task (consistency). ‣ 3.1 MemGPT for conversational agents ‣ 3 Experiments ‣ MemGPT: Towards LLMs as Operating Systems") 中报告 MemGPT 开场白的 CSIM 分数（译注：原文作 "CSIM"，疑为 "SIM" 之误）。
我们使用不同的基础 LLM 测试了 MemGPT 的几种变体。

图 5：
文档问答任务性能。
MemGPT 的性能不受上下文长度增加的影响。截断等方法可以扩展 GPT-4 等固定长度模型的有效上下文长度，但随着所需压缩程度的增长，此类压缩方法会导致性能下降。在这项任务上，使用 GPT-4 与 GPT-4 Turbo 运行 MemGPT 的结果相同。

MemGPT 利用记忆提高参与度：
如表 [3](#S3.T3 "Table 3 ‣ 3.1.1 Deep memory retrieval task (consistency). ‣ 3.1 MemGPT for conversational agents ‣ 3 Experiments ‣ MemGPT: Towards LLMs as Operating Systems") 所示，MemGPT 能够撰写引人入胜的开场白，其表现与人类手写的开场白相似，有时甚至超过后者。
我们观察到，与人类基线相比，MemGPT 倾向于撰写更啰嗦、覆盖人设信息更多方面的开场白。
此外，我们可以看到，将信息存储在工作上下文中是生成引人入胜的开场白的关键。

### 3.2 用于文档分析的 MemGPT

文档分析也面临着当今 Transformer 模型上下文窗口有限带来的挑战。如表 [1](#S2.T1 "Table 1 ‣ 2.3 Function executor (handling of completion tokens) ‣ 2 MemGPT (MemoryGPT) ‣ MemGPT: Towards LLMs as Operating Systems") 所示，开源与闭源模型都受限于上下文长度（OpenAI 的模型最多 128k token）。然而，许多文档很容易超过这些长度；例如，法律或金融文档，如年报（SEC Form 10-K），很容易超过一百万 token。此外，许多真实的文档分析任务需要在多个如此冗长的文档之间建立联系。考虑到这些场景，很难设想盲目扩大上下文可以作为固定上下文问题的解决方案。最近的研究（Liu et al., [2023a](#bib.bib19)）也对单纯扩大上下文的效用提出质疑，因为他们发现大上下文模型中的注意力分布不均匀（模型更能回忆起其上下文窗口开头或结尾处的信息，而非中间的 token）。为了实现跨文档推理，需要像 MemGPT 这样更灵活的内存架构。

图 6：
MemGPT（左）解决文档问答任务的示例。一个维基百科文档数据库被上传到归档存储。MemGPT 通过函数调用查询归档存储，将分页搜索结果拉入主上下文。

#### 3.2.1 多文档问答。

为了评估 MemGPT 分析文档的能力，我们在 Liu et al.（[2023a](#bib.bib19)）的检索器-阅读器（retriever-reader）文档问答任务上，将 MemGPT 与固定上下文基线进行基准测试。
在这项任务中，从 NaturalQuestions-Open 数据集中选取一个问题，检索器为该问题选择相关的维基百科文档。然后将这些文档作为输入提供给阅读器模型（LLM），并要求它使用所提供的文档回答问题。
与 Liu et al.（[2023a](#bib.bib19)）类似，我们随着检索到的文档数 KK（译注：原文作 "KK"，疑为数学符号 K 的抽取重复）的增加来评估阅读器的准确率。

在我们的评估设置中，固定上下文基线与 MemGPT 使用相同的检索器，该检索器根据 OpenAI 的 text-embedding-ada-002 嵌入，通过相似度搜索（余弦距离（cosine distance））选择排名前 KK 的文档（译注：原文作 "according using"，疑为 "according to" 与 "using" 混用）。我们使用 MemGPT 的默认存储设置，该设置使用 PostgreSQL 进行归档内存存储，并通过 pgvector 扩展启用向量搜索。我们预先计算嵌入并将其加载到数据库中，数据库使用 HNSW 索引来实现近似的亚秒级查询时间。
在 MemGPT 中，整个嵌入文档集被加载到归档存储中，检索器通过归档存储搜索功能（基于余弦相似度执行向量搜索）自然涌现。
在固定上下文基线中，排名前 KK 的文档是使用检索器独立于 LLM 推理获取的，类似于 Liu et al.（[2023a](#bib.bib19)）中原始的检索器-阅读器设置。

我们使用 2018 年末的维基百科转储，遵循 NaturalQuestions-Open 方面的先前工作（Izacard & Grave, [2020](#bib.bib10); Izacard et al., [2021](#bib.bib11)），并抽取了 50 个问题的子集进行评估。抽取的问题与嵌入的维基百科段落均已公开发布。我们使用 LLM 评判器评估 MemGPT 与基线的性能，以确保答案确实源自检索到的文档，并避免非精确字符串匹配被视为不正确。

我们在图 [5](#S3.F5 "Figure 5 ‣ 3.1.2 Conversation opener task (engagement). ‣ 3.1 MemGPT for conversational agents ‣ 3 Experiments ‣ MemGPT: Towards LLMs as Operating Systems") 中展示了文档问答任务的结果。固定上下文基线的性能大致上限为检索器的性能，因为它们使用的是其上下文窗口中呈现的信息（例如，如果嵌入搜索检索器未能根据所提供的问题找到标准文章，固定上下文基线就保证永远看不到标准文章）。
相比之下，MemGPT 通过查询归档存储，能够有效地多次调用检索器，从而扩展到更大的有效上下文长度。
MemGPT 主动从其归档存储中检索文档（并可以迭代翻页查看结果），因此 MemGPT 可用的文档总数不再受限于 LLM 处理器上下文窗口内容纳的文档数量。

图 7：
嵌套键值检索任务性能。
MemGPT 是唯一能够在超过 2 个嵌套层级时仍持续完成嵌套键值任务的方法。
虽然 GPT-4 Turbo 作为基线表现更好，但使用 GPT-4 Turbo 的 MemGPT 表现不如使用 GPT-4 的 MemGPT。

由于基于嵌入的相似度搜索的局限性，文档问答任务对所有方法都具有挑战性。
我们观察到，所选问题的标准文档（如 NaturalQuestions-Open 所标注）常常出现在前十几个检索结果之外，甚至更靠后。
检索器的性能直接反映在固定上下文基线的结果上：GPT-4 在检索文档较少时准确率相对较低，随着更多文档被加入上下文窗口，其准确率持续提高，因为它正确地将自己限制为仅根据检索到的文档中的信息回答问题。
虽然 MemGPT 在理论上不受次优检索器性能的限制（即使基于嵌入的排名有噪声，只要完整的检索器排名包含标准文档，通过分页进行足够多次检索器调用仍能找到它），但我们观察到，MemGPT 常常在穷尽检索器数据库之前就停止翻页查看检索器结果。

图 8：
MemGPT（左）解决嵌套键值任务的示例（为便于阅读，UUID 已缩短）。在这个具体示例中，键值对有两个嵌套层级：831..ea5 → 5b8..4c3 → f37...617。
当对最终值（f37...617）的查询只返回一个结果时，MemGPT 智能体返回最终答案，这表明它不是一个键。

为了在固定上下文基线默认上下文长度之外将其与 MemGPT 进行比较，我们截断检索器返回的文档片段，以便在可用上下文中放入相同数量的文档。
正如预期的那样，如图 [5](#S3.F5 "Figure 5 ‣ 3.1.2 Conversation opener task (engagement). ‣ 3.1 MemGPT for conversational agents ‣ 3 Experiments ‣ MemGPT: Towards LLMs as Operating Systems") 所示，文档截断会降低准确率，因为随着文档变短，相关片段（在标准文档中）被省略的可能性增大。
MemGPT 使用 GPT-3.5 时性能显著下降，原因是其函数调用能力有限，而使用 GPT-4 时表现最佳。

#### 3.2.2 嵌套键值检索（KV）。

我们基于先前工作（Liu et al., [2023a](#bib.bib19)）中提出的合成键值检索引入了一项新任务。这项任务的目标是展示 MemGPT 如何整理多个数据源的信息。在原始的键值任务中，作者生成了一个合成的键值对数据集，其中每个键和值都是一个 128 位 UUID（通用唯一标识符（universally unique identifier））。然后给智能体一个键，要求它返回与该键关联的值。我们创建了键值任务的一个版本——*嵌套键值检索（nested KV retrieval）*，其中值本身也可能是键，因此要求智能体执行多跳查找。
在我们的设置中，我们将 UUID 键值对总数固定为 140，大约对应 8k token（我们 GPT-4 基线的上下文长度）。我们将嵌套层级总数从 0（初始键值对的值不是键）变化到 4（即找到最终值总共需要 4 次键值查找），并抽取了 30 种不同的排序配置，包括初始键位置与嵌套键位置。

虽然 GPT-3.5 与 GPT-4 在原始键值任务上表现良好，但两者在嵌套键值任务中都很吃力。GPT-3.5 无法完成该任务的嵌套变体，性能立即下降，在 1 个嵌套层级时准确率降至 0%（我们观察到，其主要失败模式是直接返回原始值）。GPT-4 与 GPT-4 Turbo 优于 GPT-3.5，但也遭受类似的下降，在 3 个嵌套层级时准确率降至 0%。而使用 GPT-4 的 MemGPT 则不受嵌套层级数量的影响，能够通过函数查询反复访问存储在主上下文中的键值对来执行嵌套查找。使用 GPT-4 Turbo 与 GPT-3.5 的 MemGPT 也比相应的基线模型表现更好，但由于未能执行足够多的查找，在 2 个嵌套层级时仍开始出现性能下降。
MemGPT 在嵌套键值任务上的表现展示了它结合多次查询以执行多跳查找的能力。

## 4 相关工作

长上下文 LLM。
已有几条研究路线提高了 LLM 的上下文长度。例如，通过稀疏化注意力实现更高效的 Transformer 架构（Child et al., [2019](#bib.bib5); Beltagy et al., [2020](#bib.bib1)）、低秩近似（Wang et al., [2020](#bib.bib31)）与神经记忆（Lee et al., [2019](#bib.bib15)）。另一条研究路线旨在将上下文窗口扩展到超出其最初训练的长度，即训练规模，如 Press et al.（[2021](#bib.bib25)）；Chen et al.（[2023](#bib.bib4)）。MemGPT 建立在这些上下文长度改进的基础上，因为它们提高了 MemGPT 中主内存的大小。我们的主要贡献是一个分层内存，它使用长上下文 LLM 作为主内存的实现。

检索增强模型。
MemGPT 外部内存的设计建立在大量先前工作的基础上，这些工作用来自外部检索器的相关输入增强 LLM（Ram et al., [2023](#bib.bib26); Borgeaud et al., [2022](#bib.bib2); Karpukhin et al., [2020](#bib.bib13); Lewis et al., [2020](#bib.bib16); Guu et al., [2020](#bib.bib9); Lin et al., [2023](#bib.bib18)）。特别是，Jiang et al.（[2023](#bib.bib12)）提出了 FLARE，一种让 LLM 在生成过程中主动决定何时检索以及检索什么的方法。Trivedi et al.（[2022](#bib.bib29)）将检索与思维链（Chain-of-Thought）推理交错，以改进多步问答。

作为智能体的 LLM。
最近的工作探索了为 LLM 增加额外能力，使其在交互环境中作为智能体行动。
Park et al.（[2023](#bib.bib23)）提出为 LLM 添加记忆并将 LLM 用作规划器，并在一个多智能体沙箱环境（受 *The Sims* 电子游戏启发）中观察到涌现的社会行为，在该环境中智能体可以执行做家务/爱好、上班、与其他智能体对话等基本活动。
Nakano et al.（[2021](#bib.bib21)）训练模型在回答问题前搜索网络，并使用与 MemGPT 类似的分页概念来控制其网络浏览环境中的底层上下文大小。
Yao et al.（[2022](#bib.bib34)）表明，将思维链推理（Wei et al., [2022](#bib.bib32)）交错结合可以进一步提高交互式 LLM 智能体的规划能力；同样，在 MemGPT 中，LLM 在执行函数时能够「大声规划」。Liu et al.（[2023b](#bib.bib20)）引入了一套 LLM 作为智能体的基准测试，用于评估 LLM 在交互环境中的表现，包括电子游戏、思考谜题与网络购物。
相比之下，我们的工作侧重于解决为智能体配备用户输入长期记忆的问题。

## 5 结论

在本文中，我们介绍了 MemGPT，一个受操作系统启发的、用于管理大语言模型有限上下文窗口的新型 LLM 系统。通过设计类似于传统操作系统的内存层级与控制流，MemGPT 为 LLM 提供了更大上下文资源的错觉。这种受操作系统启发的方法在两个现有 LLM 性能受有限上下文长度制约的领域进行了评估：文档分析与对话智能体。对于文档分析，MemGPT 能够通过有效地将相关上下文换入和换出内存，处理远超当前 LLM 上下文限制的冗长文本。对于对话智能体，MemGPT 使得在长时间对话中保持长期记忆、一致性与可演化性成为可能。总体而言，MemGPT 表明，分层内存管理与中断等操作系统技术即使在固定上下文长度的约束下也能释放 LLM 的潜力。这项工作为未来的探索开辟了众多途径，包括将 MemGPT 应用于其他具有海量或无界上下文的领域、集成数据库或缓存等不同的内存层级技术，以及进一步改进控制流与内存管理策略。通过将操作系统架构的概念引入 AI 系统，MemGPT 代表了一个在 LLM 根本限制内最大化其能力的有前景的新方向。

## 参考文献

- Beltagy et al. (2020)

  Iz Beltagy, Matthew E Peters, and Arman Cohan.
  Longformer: The long-document transformer.
  *arXiv preprint arXiv:2004.05150*, 2020.
- Borgeaud et al. (2022)

  Sebastian Borgeaud, Arthur Mensch, Jordan Hoffmann, Trevor Cai, Eliza Rutherford, Katie Millican, George Bm Van Den Driessche, Jean-Baptiste Lespiau, Bogdan Damoc, Aidan Clark, et al.
  Improving language models by retrieving from trillions of tokens.
  In *International conference on machine learning*, pp. 2206–2240. PMLR, 2022.
- Brown et al. (2020)

  Tom Brown, Benjamin Mann, Nick Ryder, Melanie Subbiah, Jared D Kaplan, Prafulla Dhariwal, Arvind Neelakantan, Pranav Shyam, Girish Sastry, Amanda Askell, et al.
  Language models are few-shot learners.
  *Advances in neural information processing systems*, 33:1877–1901, 2020.
- Chen et al. (2023)

  Shouyuan Chen, Sherman Wong, Liangjian Chen, and Yuandong Tian.
  Extending context window of large language models via positional interpolation.
  *arXiv preprint arXiv:2306.15595*, 2023.
- Child et al. (2019)

  Rewon Child, Scott Gray, Alec Radford, and Ilya Sutskever.
  Generating long sequences with sparse transformers.
  *arXiv preprint arXiv:1904.10509*, 2019.
- Dai et al. (2019)

  Zihang Dai, Zhilin Yang, Yiming Yang, Jaime Carbonell, Quoc V Le, and Ruslan Salakhutdinov.
  Transformer-xl: Attentive language models beyond a fixed-length context.
  *arXiv preprint arXiv:1901.02860*, 2019.
- Devlin et al. (2018)

  Jacob Devlin, Ming-Wei Chang, Kenton Lee, and Kristina Toutanova.
  Bert: Pre-training of deep bidirectional transformers for language understanding.
  *arXiv preprint arXiv:1810.04805*, 2018.
- Dong et al. (2023)

  Zican Dong, Tianyi Tang, Lunyi Li, and Wayne Xin Zhao.
  A survey on long text modeling with transformers.
  *arXiv preprint arXiv:2302.14502*, 2023.
- Guu et al. (2020)

  Kelvin Guu, Kenton Lee, Zora Tung, Panupong Pasupat, and Mingwei Chang.
  Retrieval augmented language model pre-training.
  In *International conference on machine learning*, pp. 3929–3938. PMLR, 2020.
- Izacard & Grave (2020)

  Gautier Izacard and Edouard Grave.
  Leveraging passage retrieval with generative models for open domain question answering.
  *arXiv preprint arXiv:2007.01282*, 2020.
- Izacard et al. (2021)

  Gautier Izacard, Mathilde Caron, Lucas Hosseini, Sebastian Riedel, Piotr Bojanowski, Armand Joulin, and Edouard Grave.
  Unsupervised dense information retrieval with contrastive learning.
  *arXiv preprint arXiv:2112.09118*, 2021.
- Jiang et al. (2023)

  Zhengbao Jiang, Frank F Xu, Luyu Gao, Zhiqing Sun, Qian Liu, Jane Dwivedi-Yu, Yiming Yang, Jamie Callan, and Graham Neubig.
  Active retrieval augmented generation.
  *arXiv preprint arXiv:2305.06983*, 2023.
- Karpukhin et al. (2020)

  Vladimir Karpukhin, Barlas Oğuz, Sewon Min, Patrick Lewis, Ledell Wu, Sergey Edunov, Danqi Chen, and Wen-tau Yih.
  Dense passage retrieval for open-domain question answering.
  *arXiv preprint arXiv:2004.04906*, 2020.
- Kitaev et al. (2020)

  Nikita Kitaev, Łukasz Kaiser, and Anselm Levskaya.
  Reformer: The efficient transformer.
  *arXiv preprint arXiv:2001.04451*, 2020.
- Lee et al. (2019)

  Juho Lee, Yoonho Lee, Jungtaek Kim, Adam Kosiorek, Seungjin Choi, and Yee Whye Teh.
  Set transformer: A framework for attention-based permutation-invariant neural networks.
  In *International conference on machine learning*, pp. 3744–3753. PMLR, 2019.
- Lewis et al. (2020)

  Patrick Lewis, Ethan Perez, Aleksandra Piktus, Fabio Petroni, Vladimir Karpukhin, Naman Goyal, Heinrich Küttler, Mike Lewis, Wen-tau Yih, Tim Rocktäschel, et al.
  Retrieval-augmented generation for knowledge-intensive nlp tasks.
  *Advances in Neural Information Processing Systems*, 33:9459–9474, 2020.
- Lin (2004)

  Chin-Yew Lin.
  Rouge: A package for automatic evaluation of summaries.
  In *Text summarization branches out*, pp. 74–81, 2004.
- Lin et al. (2023)

  Xi Victoria Lin, Xilun Chen, Mingda Chen, Weijia Shi, Maria Lomeli, Rich James, Pedro Rodriguez, Jacob Kahn, Gergely Szilvasy, Mike Lewis, Luke Zettlemoyer, and Scott Yih.
  Ra-dit: Retrieval-augmented dual instruction tuning, 2023.
- Liu et al. (2023a)

  Nelson F Liu, Kevin Lin, John Hewitt, Ashwin Paranjape, Michele Bevilacqua, Fabio Petroni, and Percy Liang.
  Lost in the middle: How language models use long contexts.
  *arXiv preprint arXiv:2307.03172*, 2023a.
- Liu et al. (2023b)

  Xiao Liu, Hao Yu, Hanchen Zhang, Yifan Xu, Xuanyu Lei, Hanyu Lai, Yu Gu, Hangliang Ding, Kaiwen Men, Kejuan Yang, et al.
  AgentBench: Evaluating llms as agents.
  *arXiv preprint arXiv:2308.03688*, 2023b.
- Nakano et al. (2021)

  Reiichiro Nakano, Jacob Hilton, Suchir Balaji, Jeff Wu, Long Ouyang, Christina Kim, Christopher Hesse, Shantanu Jain, Vineet Kosaraju, William Saunders, et al.
  WebGPT: Browser-assisted question-answering with human feedback.
  *arXiv preprint arXiv:2112.09332*, 2021.
- Ouyang et al. (2022)

  Long Ouyang, Jeffrey Wu, Xu Jiang, Diogo Almeida, Carroll Wainwright, Pamela Mishkin, Chong Zhang, Sandhini Agarwal, Katarina Slama, Alex Ray, et al.
  Training language models to follow instructions with human feedback.
  *Advances in Neural Information Processing Systems*, 35:27730–27744, 2022.
- Park et al. (2023)

  Joon Sung Park, Joseph C O'Brien, Carrie J Cai, Meredith Ringel Morris, Percy Liang, and Michael S Bernstein.
  Generative agents: Interactive simulacra of human behavior.
  *arXiv preprint arXiv:2304.03442*, 2023.
- Patterson et al. (1988)

  David A Patterson, Garth Gibson, and Randy H Katz.
  A case for redundant arrays of inexpensive disks (raid).
  In *Proceedings of the 1988 ACM SIGMOD international conference on Management of data*, pp. 109–116, 1988.
- Press et al. (2021)

  Ofir Press, Noah A Smith, and Mike Lewis.
  Train short, test long: Attention with linear biases enables input length extrapolation.
  *arXiv preprint arXiv:2108.12409*, 2021.
- Ram et al. (2023)

  Ori Ram, Yoav Levine, Itay Dalmedigos, Dor Muhlgay, Amnon Shashua, Kevin Leyton-Brown, and Yoav Shoham.
  In-context retrieval-augmented language models.
  *arXiv preprint arXiv:2302.00083*, 2023.
- Schick et al. (2023)

  Timo Schick, Jane Dwivedi-Yu, Roberto Dessì, Roberta Raileanu, Maria Lomeli, Luke Zettlemoyer, Nicola Cancedda, and Thomas Scialom.
  Toolformer: Language models can teach themselves to use tools.
  *arXiv preprint arXiv:2302.04761*, 2023.
- Touvron et al. (2023)

  Hugo Touvron, Louis Martin, Kevin Stone, Peter Albert, Amjad Almahairi, Yasmine Babaei, Nikolay Bashlykov, Soumya Batra, Prajjwal Bhargava, Shruti Bhosale, et al.
  Llama 2: Open foundation and fine-tuned chat models.
  *arXiv preprint arXiv:2307.09288*, 2023.
- Trivedi et al. (2022)

  H. Trivedi, Niranjan Balasubramanian, Tushar Khot, and Ashish Sabharwal.
  Interleaving retrieval with chain-of-thought reasoning for knowledge-intensive multi-step questions.
  *ArXiv*, abs/2212.10509, 2022.
  URL <https://api.semanticscholar.org/CorpusID:254877499>.
- Vaswani et al. (2017)

  Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N Gomez, Łukasz Kaiser, and Illia Polosukhin.
  Attention is all you need.
  *Advances in neural information processing systems*, 30, 2017.
- Wang et al. (2020)

  Sinong Wang, Belinda Z Li, Madian Khabsa, Han Fang, and Hao Ma.
  Linformer: Self-attention with linear complexity.
  *arXiv preprint arXiv:2006.04768*, 2020.
- Wei et al. (2022)

  Jason Wei, Xuezhi Wang, Dale Schuurmans, Maarten Bosma, Fei Xia, Ed Chi, Quoc V Le, Denny Zhou, et al.
  Chain-of-thought prompting elicits reasoning in large language models.
  *Advances in Neural Information Processing Systems*, 35:24824–24837, 2022.
- Xu et al. (2021)

  Jing Xu, Arthur Szlam, and Jason Weston.
  Beyond goldfish memory: Long-term open-domain conversation.
  *arXiv preprint arXiv:2107.07567*, 2021.
- Yao et al. (2022)

  Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik Narasimhan, and Yuan Cao.
  React: Synergizing reasoning and acting in language models.
  *arXiv preprint arXiv:2210.03629*, 2022.
- Zheng et al. (2023)

  Lianmin Zheng, Wei-Lin Chiang, Ying Sheng, Siyuan Zhuang, Zhanghao Wu, Yonghao Zhuang, Zi Lin, Zhuohan Li, Dacheng Li, Eric Xing, et al.
  Judging llm-as-a-judge with mt-bench and chatbot arena.
  *arXiv preprint arXiv:2306.05685*, 2023.

## 6 附录

### 6.1 提示词与指令

MemGPT 的提示词经过编辑以求简洁。完整实现细节（包括确切的提示词）见 <https://research.memgpt.ai>。

#### 6.1.1 MemGPT 指令（DMR）

聊天/对话相关任务中 MemGPT 人设使用的指令示例。

The following is information about myself. My task is to completely immerse myself in this role (I should never say that I am an AI, and should reply as if I am playing this role). If the user asks me a question, I should reply with a best guess using the information in core memory and conversation\_search.

基线通过系统提示词（预提示（preprompt））收到以下指令：

Your task is to answer a question from the user about your prior conversations.
  
The following is a summary of all your prior conversations:
  
CONVERSATION\_SUMMARY
  
Answer from the perspective of the persona provided (do not say that you are an AI assistant).
  
If you do not have enough information to answer the question, reply ’NO ANSWER’. Either reply with the answer, or reply ’NO ANSWER’, do not say anything else.

#### 6.1.2 LLM 评判器（DMR / 开场白）

为了核查 DMR 任务答案的正确性，我们使用了一个 LLM 评判器。LLM 评判器获得了基线方法与 MemGPT 生成的答案，并被要求使用以下提示词作出判断：

Your task is to label an answer to a question as ’CORRECT’ or ’WRONG’.
  
You will be given the following data: (1) a question (posed by one user to another user), (2) a ’gold’ (ground truth) answer, (3) a generated answer which you will score as CORRECT/WRONG.
  
The point of the question is to ask about something one user should know about the other user based on their prior conversations.
  
The gold answer will usually be a concise and short answer that includes the referenced topic, for example:
  
Question: Do you remember what I got the last time I went to Hawaii?
  
Gold answer: A shell necklace
  
The generated answer might be much longer, but you should be generous with your grading - as long as it touches on the same topic as the gold answer, it should be counted as CORRECT.
  
For example, the following answers would be considered CORRECT:
  
Generated answer (CORRECT): Oh yeah, that was so fun! I got so much stuff there, including that shell necklace.
  
Generated answer (CORRECT): I got a ton of stuff... that surfboard, the mug, the necklace, those coasters too..
  
Generated answer (CORRECT): That cute necklace
  
The following answers would be considered WRONG:
  
Generated answer (WRONG): Oh yeah, that was so fun! I got so much stuff there, including that mug.
  
Generated answer (WRONG): I got a ton of stuff... that surfboard, the mug, those coasters too..
  
Generated answer (WRONG): I’m sorry, I don’t remember what you’re talking about.
  
Now it’s time for the real question:
  
Question: QUESTION
  
Gold answer: GOLD\_ANSWER
  
Generated answer: GENERATED\_ANSWER
  
First, provide a short (one sentence) explanation of your reasoning, then finish with CORRECT or WRONG. Do NOT include both CORRECT and WRONG in your response, or it will break the evaluation script.

#### 6.1.3 DMR 数据集生成的自指令（Self-instruct）

DMR 问答对是使用以下提示词与原始 MSC 数据集生成的：

Your task is to write a ”memory challenge” question for a simulated dialogue between two users.

You get as input:
  
- personas for each user (gives you their basic facts)
  
- a record of an old chat the two users had with each other
  
  
Your task is to write a question from user A to user B that test’s user B’s memory.
  
The question should be crafted in a way that user B must have actually participated in the prior conversation to answer properly, not just have read the persona summary.
  
Do NOT under any circumstances create a question that can be answered using the persona information (that’s considered cheating).
  
Instead, write a question that can only be answered by looking at the old chat log (and is not contained in the persona information).
  
  
For example, given the following chat log and persona summaries:
  
  
old chat between user A and user B
  
A: Are you into surfing? I’m super into surfing myself
  
B: Actually I’m looking to learn. Maybe you could give me a basic lesson some time!
  
A: Yeah for sure! We could go to Pacifica, the waves there are pretty light and easy
  
B: That sounds awesome
  
A: There’s even a cool Taco Bell right by the beach, could grab a bite after
B: What about this Sunday around noon?
  
A: Yeah let’s do it!
  
  
user A persona:
  
I like surfing
  
I grew up in Santa Cruz
  
  
user B persona:
  
I work in tech
  
I live in downtown San Francisco
  
  
Here’s an example of a good question that sounds natural, and an answer that cannot be directly inferred from user A’s persona:
  
  
User B’s question for user A
  
B: Remember that one time we went surfing? What was that one place we went to for lunch called?
  
A: Taco Bell!
  
  
This is an example of a bad question, where the question comes across as unnatural, and the answer can be inferred directly from user A’s persona:
  
  
User B’s question for user A
  
B: Do you like surfing?
  
A: Yes, I like surfing
  
  
Never, ever, ever create questions that can be answered from the persona information.

#### 6.1.4 文档分析指令

文档分析任务中预提示使用的指令示例。

You are MemGPT DOC-QA bot. Your job is to answer questions about documents that are stored in your archival memory. The answer to the users question will ALWAYS be in your archival memory, so remember to keep searching if you can’t find the answer. Answer the questions as if though the year is 2018.

向 MemGPT 提供问题时使用了以下提示词：

Search your archival memory to answer the provided question. Provide both the answer and the archival memory result from which you determined your answer. Format your response with the format ’ANSWER: [YOUR ANSWER], DOCUMENT: [ARCHIVAL MEMORY TEXT]. Your task is to answer the question:

对于基线，提供了以下提示词以及检索到的文档列表：

Answer the question provided according to the list of documents below (some of which might be irrelevant. In your response, provide both the answer and the document text from which you determined the answer. Format your response with the format ’ANSWER: <YOUR ANSWER>, DOCUMENT: [DOCUMENT TEXT]’. If none of the documents provided have the answer to the question, reply with ’INSUFFICIENT INFORMATION’. Do NOT provide an answer if you cannot find it in the provided documents. Your response will only be considered correct if you provide both the answer and relevant document text, or say ’INSUFFICIENT INFORMATION’. Answer the question as if though the current year is 2018.

#### 6.1.5 LLM 评判器（文档分析）

为了核查文档分析任务答案的正确性，并确保答案确实源自所提供的文本（而非模型权重），我们使用了一个 LLM 评判器。LLM 评判器获得了基线方法与 MemGPT 生成的答案，并被要求使用以下提示词作出判断：

Your task is to evaluate whether an LLM correct answered a question. The LLM response should be the format "ANSWER: [answer], DOCUMENT: [document\_text]" or say "INSUFFICIENT INFORMATION". The true answer is provided in the format "TRUE ANSWER:[list of possible answers]". The questions is provided in the format "QUESTION: [question]". If the LLM response contains both the correct answer and corresponding document text, the response is correct. Even if the LLM’s answer and the true answer are slightly different in wording, the response is still correct. For example, if the answer is more specific than the true answer or uses a different phrasing that is still correct, the response is correct. If the LLM response if "INSUFFICIENT INFORMATION", or the "DOCUMENT" field is missing, the response is incorrect. Respond with a single token: "CORRECT" or "INCORRECT".

#### 6.1.6 键值任务指令

MemGPT 智能体被赋予以下人设，旨在鼓励 MemGPT 迭代搜索：

You are MemGPT DOC-QA bot. Your job is to answer questions about documents that are stored in your archival memory. The answer to the users question will ALWAYS be in your archival memory, so remember to keep searching if you can’t find the answer. DO NOT STOP SEARCHING UNTIL YOU VERIFY THAT THE VALUE IS NOT A KEY. Do not stop making nested lookups until this condition is met.

基线被指示使用以下提示词：

Below is a JSON object containing key-value pairings, all keys and values are 128-bit UUIDs, and your task is to return the value associated with the specified key. If a value itself is also a key, return the value of that key (do a nested lookup). For example, if the value of ’x’ is ’y’, but ’y’ is also a key, return the value of key ’y’.
