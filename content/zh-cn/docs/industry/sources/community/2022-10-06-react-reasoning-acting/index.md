---
title: "ReAct：在语言模型中协同推理与行动"
linkTitle: "ReAct 论文"
date: 2022-10-06
originalTitle: "ReAct: Synergizing Reasoning and Acting in Language Models"
sourceUrl: "https://arxiv.org/abs/2210.03629"
altUrls: ["https://ar5iv.labs.arxiv.org/html/2210.03629"]
author: "Shunyu Yao 等"
publisher: "arXiv（Princeton University、Google Research）"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-06
updatedAt: "2023-03-10"
dateNote: "arXiv v1 提交于 2022-10-06；存档依据 ar5iv 渲染的最新版（v3，2023-03-10）"
tags: [概念与演进, 模型, 持续执行]
products: []
---

{{< source-info >}}

**收录说明**：用户 2026-12-06 决定为「概念与演进」主题（第三阶段总览篇的前置任务）收录；旧仓库 learning-ai-agent 总览篇的演进与定义部分引用过此文。取自 ar5iv（arXiv 官方实验室的 HTML 渲染，对应最新版 v3），删去 ar5iv 页面导航与页脚。ar5iv 渲染版没有插图，图注与表格保留；公式按渲染出的文本保存。作者来自 Princeton University 与 Google Research，按第三方研究者的论文放 community，`products` 留空。

**内容摘要**：论文提出 ReAct：让大语言模型以交错方式生成推理轨迹（reasoning traces）和任务动作，推理用来制定、跟踪和修正行动计划，动作用来从知识库或环境获取外部信息。实验用冻结的 PaLM-540B 加少量示例提示：在 HotpotQA 与 Fever 上通过简单的 Wikipedia API（search、lookup、finish）获取信息，减少了思维链（chain-of-thought）推理中的幻觉和错误传播，Fever 上优于思维链（60.9 对 56.3），HotpotQA 上略低（27.4 对 29.4），两者结合效果最好。在 ALFWorld 和 WebShop 两个交互式决策基准上，ReAct 比模仿学习和强化学习方法的成功率分别高出 34% 和 10%（绝对值）。论文也列出局限，例如结构约束降低推理灵活性、容易重复生成相同的思考与动作。

**保留理由**：「思考—行动—观察」循环及其对照基线（只推理、只行动）的出处，是执行循环这一概念的原始论文。给出 2022 年 10 月时语言模型接外部环境完成任务的一手实验证据。

---

Shunyu Yao∗\*\*thanks: 在 Google 实习期间完成的工作。项目主页（含代码）：<https://react-lm.github.io/>。
单位：Department of Computer Science, Princeton University
邮箱：[shunyuy@princeton.edu](mailto:shunyuy@princeton.edu)

Jeffrey Zhao
单位：Google Research, Brain team
邮箱：[jeffreyzhao@google.com](mailto:jeffreyzhao@google.com)

Dian Yu
单位：Google Research, Brain team
邮箱：[dianyu@google.com](mailto:dianyu@google.com)

Nan Du
单位：Google Research, Brain team
邮箱：[dunan@google.com](mailto:dunan@google.com)

Izhak Shafran
单位：Google Research, Brain team
邮箱：[izhak@google.com](mailto:izhak@google.com)

Karthik Narasimhan
单位：Department of Computer Science, Princeton University
邮箱：[karthikn@princeton.edu](mailto:karthikn@princeton.edu)

Yuan Cao
单位：Google Research, Brain team
邮箱：[yuancao@google.com](mailto:yuancao@google.com)

###### 摘要

大语言模型（large language models，LLMs）在语言理解和交互式决策任务上已展现出令人印象深刻的表现，但其推理能力（如思维链提示（chain-of-thought prompting））与行动能力（如行动计划生成（action plan generation））此前主要是作为两个独立的课题来研究的。
在本文中，我们探索用大语言模型以交错的方式同时生成推理轨迹（reasoning traces）与任务动作，从而让两者产生更大的协同效应：推理轨迹帮助模型归纳、跟踪并更新行动计划，以及处理异常情况，而动作则让模型能够与知识库或环境等外部来源对接并获取更多信息。
我们把这一方法命名为 ReAct，并将其应用于多种语言与决策任务，证明它优于当前最优基线，同时还提高了人类的可解释性与可信度。
具体而言，在问答（HotpotQA）与事实核查（Fever）任务上，ReAct 通过与一个简单的 Wikipedia API 交互，克服了思维链推理中普遍存在的幻觉（hallucination）与错误传播（error propagation）问题，并生成了类似人类解题轨迹、比没有推理轨迹的基线更易解释的轨迹。
此外，在两个交互式决策基准（ALFWorld 与 WebShop）上，ReAct 分别以 34% 与 10% 的绝对成功率优势胜过模仿学习（imitation learning）与强化学习（reinforcement learning）方法，而提示中仅用了一两个上下文示例（in-context examples）。

## 1 引言

人类智能的一个独特之处在于，能够把面向任务的行动与言语推理（或称内言（inner speech），Alderson-Day & Fernyhough，[2015](#bib.bib3)）无缝结合起来。已有理论认为，这种结合在人类认知中发挥着重要作用：它使自我调节（self-regulation）或策略制定（strategization）成为可能（Vygotsky，[1987](#bib.bib31)；Luria，[1965](#bib.bib20)；Fernyhough，[2010](#bib.bib10)），并维持工作记忆（working memory）（Baddeley，[1992](#bib.bib4)）。
想想在厨房里做一道菜的例子。在任意两个具体动作之间，我们可能会用语言进行推理，以跟踪进度（「现在东西都切好了，我应该把那锅水烧开」）、处理异常或根据情况调整计划（「我没有盐，那就用酱油和胡椒代替」），并意识到何时需要外部信息（「面团要怎么做？我上网查一下」）。
我们也可能采取行动（翻开菜谱看做法、打开冰箱、查看食材）来支持推理、回答问题（「我现在能做什么菜？」）。
正是「行动」与「推理」之间的这种紧密协同，让人类能够快速学会新任务，并在前所未见的环境或面对信息不确定性时仍做出稳健的决策或推理。

近期的研究结果已经暗示，在自主系统中把言语推理与交互式决策结合起来是可能的。
一方面，经过恰当提示的大语言模型（LLMs）已经展现出涌现能力，能够通过多步推理轨迹，从算术、常识与符号推理任务的问题中推导出答案（Wei 等，[2022](#bib.bib34)）。然而，这种「思维链（chain-of-thought）」推理是一个静态的黑盒：模型用自身的内部表征生成思考，而不扎根于外部世界，
这限制了它进行反应式推理或更新知识的能力。这可能导致事实幻觉与推理过程中的错误传播等问题（图 [1](#S1.F1 "Figure 1 ‣ 1 Introduction ‣ ReAct: Synergizing Reasoning and Acting in Language Models")（1b））。
另一方面，近期的研究探索了在交互环境中用预训练语言模型进行规划与行动（Ahn 等，[2022](#bib.bib2)；Nakano 等，[2021](#bib.bib23)；Yao 等，[2020](#bib.bib36)；Huang 等，[2022a](#bib.bib13)），重点是通过语言先验（language priors）预测动作。这些方法通常把多模态观测转换为文本，用语言模型生成特定领域的动作或计划，再用控制器来选择或执行它们。
然而，它们并没有用语言模型对高层目标进行抽象推理，也没有维持工作记忆来支持行动，唯一的例外是 Huang 等（[2022b](#bib.bib14)），他们用一种有限形式的言语推理来复述关于当前状态的空间事实。
除了这类与少数几个方块交互的简单具身任务之外，此前还没有研究探讨推理与行动如何以协同的方式结合起来完成通用任务求解，以及这种结合相比单独推理或单独行动是否能带来系统性的收益。

图 1：（1）四种提示方法的比较：(a) 标准提示（Standard）、(b) 思维链（Chain-of-thought，CoT，仅推理）、(c) 仅行动（Act-only）与 (d) ReAct（推理+行动），用于解答一道 HotpotQA（Yang 等，[2018](#bib.bib35)）问题。
（2）(a) 仅行动与 (b) ReAct 提示在一局 AlfWorld（Shridhar 等，[2020b](#bib.bib27)）游戏中的比较。
在两个领域中，我们都省略了提示中的上下文示例，只展示模型生成的解题轨迹（行动（Act）、思考（Thought））与环境反馈（观察（Obs））。

在本文中，我们提出 ReAct——一种用语言模型结合推理与行动来求解多种语言推理与决策任务的通用范式（图 [1](#S1.F1 "Figure 1 ‣ 1 Introduction ‣ ReAct: Synergizing Reasoning and Acting in Language Models")）。
ReAct 提示大语言模型以交错的方式同时生成言语推理轨迹与任务动作，这让模型能够进行动态推理，以创建、维持并调整行动的高层计划（为行动而推理），同时也能与外部环境（如 Wikipedia）交互，把更多信息纳入推理之中（为推理而行动）。

我们对 ReAct 与当前最优基线在四个不同的基准上进行了实证评估：问答（HotPotQA，Yang 等，[2018](#bib.bib35)）、事实核查（Fever，Thorne 等，[2018](#bib.bib30)）、文本游戏（ALFWorld，Shridhar 等，[2020b](#bib.bib27)）与网页导航（WebShop，Yao 等，[2022](#bib.bib37)）。
在 HotPotQA 与 Fever 上，借助模型可以交互的 Wikipedia API，ReAct 优于普通的动作生成模型，同时与思维链推理（CoT）（Wei 等，[2022](#bib.bib34)）相比具有竞争力。总体上最好的方法是 ReAct 与 CoT 的结合，它让推理过程中既能利用内部知识，也能利用外部获取的信息。
在 ALFWorld 与 WebShop 上，仅用两个甚至一个示例提示的 ReAct 就能胜过用 10³∼10⁵ 个任务实例训练的模仿学习或强化学习方法，成功率分别绝对提升 34% 与 10%。我们还通过展示其相对于仅行动的受控基线的一致优势，证明了稀疏而多样的推理在决策中的重要性。
除了通用适用性与性能提升之外，推理与行动的结合还在所有领域提升了模型的可解释性、可信度与可诊断性：人类可以很容易地区分信息来自模型的内部知识还是外部环境，也可以检查推理轨迹以理解模型行动的决策依据。

总而言之，我们的主要贡献如下：
(1) 提出 ReAct，一种新颖的基于提示的范式，用于在语言模型中协同推理与行动，以完成通用任务求解；
(2) 在多个不同的基准上进行广泛实验，展示 ReAct 在少样本学习（few-shot learning）设置下，相对于此前孤立地进行推理或动作生成的已有方法的优势；
(3) 进行系统的消融与分析，以理解行动在推理任务中的重要性，以及推理在交互任务中的重要性；
(4) 分析 ReAct 在提示设置下的局限（即对推理与行动行为的支持有限），并进行初步的微调实验，展示 ReAct 随更多训练数据而提升的潜力。
把 ReAct 扩展到更多任务上进行训练与运行，并将其与强化学习等互补范式结合，可以进一步释放大语言模型的潜力。

## 2 ReAct：协同推理与行动

考虑一个通用设置：一个智能体与环境交互以求解任务。在时间步 t，智能体从环境接收观测 o_t∈𝒪，并按照某种策略 π(a_t|c_t) 采取行动 a_t∈𝒜，其中 c_t=(o_1,a_1,⋯,o_{t-1},a_{t-1},o_t) 是智能体的上下文。当映射 c_t↦a_t 高度隐含、需要大量计算时，学习策略是困难的。
例如，图 [1](#S1.F1 "Figure 1 ‣ 1 Introduction ‣ ReAct: Synergizing Reasoning and Acting in Language Models")（1c）中的智能体无法生成正确的最终动作（行动 4）来完成问答任务，因为这需要在轨迹上下文（问题、行动 1-3、观测 1-3）上进行复杂的推理。
同样，图 [1](#S1.F1 "Figure 1 ‣ 1 Introduction ‣ ReAct: Synergizing Reasoning and Acting in Language Models")（2a）中的智能体无法从上下文中理解 sinkbasin 1 里没有 peppershaker 1，于是不断产生幻觉动作。

ReAct 的想法很简单：我们把智能体的动作空间扩充为 Â=𝒜∪ℒ，其中 ℒ 是语言空间。语言空间中的一个动作 â_t∈ℒ（我们称之为思考（thought）或推理轨迹（reasoning trace））不会影响外部环境，因此不会得到观测反馈。相反，思考 â_t 的目的是通过对当前上下文 c_t 进行推理来组织有用的信息，并更新上下文 c_{t+1}=(c_t,â_t)，以支持未来的推理或行动。
如图 [1](#S1.F1 "Figure 1 ‣ 1 Introduction ‣ ReAct: Synergizing Reasoning and Acting in Language Models") 所示，有用的思考可以有多种类型，例如分解任务目标并制定行动计划（2b，行动 1；1d，思考 1）、注入与任务求解相关的常识知识（2b，行动 1）、从观测中提取重要部分（1d，思考 2、4）、跟踪进度并转换行动计划（2b，行动 8）、处理异常并调整行动计划（1d，思考 3），等等。

然而，由于语言空间 ℒ 是无限的，在这个扩充后的动作空间中学习是困难的，需要强大的语言先验。在本文中，我们主要关注
这样一种设置：一个冻结的大语言模型 PaLM-540B（Chowdhery 等，[2022](#bib.bib6)）¹
¹
我们在附录 [A.1](#A1.SS1 "A.1 GPT-3 Experiments ‣ Appendix A Additional Results ‣ ReAct: Synergizing Reasoning and Acting in Language Models") 中给出了一些 GPT-3（Brown 等，[2020](#bib.bib5)）的结果，其表现优于 PaLM-540B。，通过少样本上下文示例提示，同时生成特定领域的动作与自由形式的语言思考来求解任务（图 [1](#S1.F1 "Figure 1 ‣ 1 Introduction ‣ ReAct: Synergizing Reasoning and Acting in Language Models")（1d）、（2b））。每个上下文示例都是一条人类轨迹，包含为求解一个任务实例而采取的行动、思考与环境观测（见附录 [C](#A3 "Appendix C Prompts ‣ ReAct: Synergizing Reasoning and Acting in Language Models")）。
对于以推理为首要任务的任务（图 [1](#S1.F1 "Figure 1 ‣ 1 Introduction ‣ ReAct: Synergizing Reasoning and Acting in Language Models")（1）），我们交替生成思考与动作，使解题轨迹由多个「思考—行动—观测」步骤组成。
相比之下，对于可能涉及大量动作的决策任务（图 [1](#S1.F1 "Figure 1 ‣ 1 Introduction ‣ ReAct: Synergizing Reasoning and Acting in Language Models")（2）），思考只需要在轨迹中最相关的少数位置出现，因此我们让语言模型自行决定思考与动作的异步出现。

由于决策与推理能力都集成在一个大语言模型中，ReAct 具有以下几个独特之处：
A) 直观且易于设计：设计 ReAct 提示很直接，因为人类标注者只需在自己采取的行动之上用语言写下自己的思考即可。本文没有使用特别的格式选择、思考设计或示例选择。我们在第 [3](#S3 "3 Knowledge-Intensive Reasoning Tasks ‣ ReAct: Synergizing Reasoning and Acting in Language Models") 节与第 [4](#S4 "4 Decision Making Tasks ‣ ReAct: Synergizing Reasoning and Acting in Language Models") 节详细说明每个任务的提示设计。
B) 通用且灵活：由于思考空间与思考—行动出现格式的灵活性，ReAct 适用于动作空间与推理需求各不相同的多种任务，包括但不限于问答、事实核查、文本游戏与网页导航。
C) 高效且稳健：ReAct 仅从一到六个上下文示例中学习，就能很好地泛化到新的任务实例，并在不同领域始终优于仅推理或仅行动的基线。我们还在第 [3](#S3 "3 Knowledge-Intensive Reasoning Tasks ‣ ReAct: Synergizing Reasoning and Acting in Language Models") 节展示微调开启时的更多收益，并在第 [4](#S4 "4 Decision Making Tasks ‣ ReAct: Synergizing Reasoning and Acting in Language Models") 节展示 ReAct 的性能对提示选择的稳健性。
D) 与人类对齐且可控：ReAct 保证了可解释的序贯决策与推理过程，人类可以轻松检查推理与事实的正确性。此外，人类还可以在运行过程中通过编辑思考来控制或纠正智能体的行为，如第 [4](#S4 "4 Decision Making Tasks ‣ ReAct: Synergizing Reasoning and Acting in Language Models") 节图 [5](#A1.F5 "Figure 5 ‣ A.3 Human-in-the-loop behavior correction on AlfWorld ‣ Appendix A Additional Results ‣ ReAct: Synergizing Reasoning and Acting in Language Models") 所示。

## 3 知识密集型推理任务

我们先从多跳问答与事实核查这类知识密集型推理任务开始。
如图 [1](#S1.F1 "Figure 1 ‣ 1 Introduction ‣ ReAct: Synergizing Reasoning and Acting in Language Models")（1d）所示，通过与 Wikipedia API 交互，ReAct 能够检索信息来支持推理，同时也用推理来确定下一步要检索什么，展现了推理与行动的协同。

### 3.1 设置

##### 领域

我们考虑两个对知识检索与推理具有挑战性的数据集：(1) HotPotQA（Yang 等，[2018](#bib.bib35)），一个多跳问答基准，要求对两个或更多 Wikipedia 段落进行推理；以及
(2) FEVER（Thorne 等，[2018](#bib.bib30)），一个事实核查基准，其中每条主张根据是否存在可验证该主张的 Wikipedia 段落，被标注为 SUPPORTS、REFUTES 或 NOT ENOUGH INFO。
在本文中，我们对两个任务都采用仅问题设置（question-only setup）：模型只接收问题/主张作为输入，无法访问支撑段落，必须依靠内部知识，或通过与外部环境交互检索知识来支持推理。

##### 动作空间

我们设计了一个简单的 Wikipedia 网页 API，包含三类动作来支持交互式信息检索：
(1) search[entity]，如果对应的实体 Wikipedia 页面存在，则返回该页面开头的 5 句话，否则从 Wikipedia 搜索引擎返回最相似的 5 个实体作为建议；
(2) lookup[string]，返回页面中包含该字符串的下一句话，模拟浏览器上的 Ctrl+F 功能。
(3) finish[answer]，以该答案结束当前任务。
我们注意到，这个动作空间大多只能基于精确的段落名称检索一小部分段落，远弱于当前最优的词法或神经检索器。其目的是模拟人类与 Wikipedia 交互的方式，并迫使模型通过显式的语言推理进行检索。

### 3.2 方法

##### ReAct 提示

对于 HotpotQA 与 Fever，我们从训练集中随机选取 6 个与 3 个案例²
²
我们发现更多的示例并不能提升性能。并人工编写 ReAct 格式的轨迹，作为提示中的少样本示例。与图 [1](#S1.F1 "Figure 1 ‣ 1 Introduction ‣ ReAct: Synergizing Reasoning and Acting in Language Models")（d）类似，每条轨迹由多个「思考—行动—观测」步骤（即密集思考（dense thought））组成，其中自由形式的思考用于多种目的。具体而言，我们结合使用以下思考：分解问题（「我需要搜索 x、找到 y，然后找到 z」）、从 Wikipedia 观测中提取信息（「x 始于 1844 年」、「该段落没有说明 x」）、进行常识推理（「x 不是 y，所以 z 一定是……」）或算术推理（「1844 < 1989」）、引导搜索改写（「也许我可以改为搜索/查找 x」），以及综合最终答案（「……所以答案是 x」）。更多细节见附录 [C](#A3 "Appendix C Prompts ‣ ReAct: Synergizing Reasoning and Acting in Language Models")。

##### 基线

我们对 ReAct 轨迹进行系统的消融，构建多个基线的提示（格式如图 [1](#S1.F1 "Figure 1 ‣ 1 Introduction ‣ ReAct: Synergizing Reasoning and Acting in Language Models")（1a-1c））：
(a) 标准提示（Standard prompting，Standard），即去掉 ReAct 轨迹中的所有思考、行动与观测。
(b) 思维链提示（Chain-of-thought prompting，CoT）（Wei 等，[2022](#bib.bib34)），即去掉行动与观测，作为仅推理的基线。我们还构建了一个自洽性（self-consistency）基线（CoT-SC）（Wang 等，[2022a](#bib.bib32)；[b](#bib.bib33)），在推理时以 0.7 的解码温度采样 21 条 CoT 轨迹并采用多数答案，该方法被发现能持续提升 CoT 的性能。
(c) 仅行动提示（Acting-only prompt，Act），即去掉 ReAct 轨迹中的思考，大致类似于 WebGPT（Nakano 等，[2021](#bib.bib23)）与互联网交互回答问题的方式，尽管它针对的任务与动作空间不同，且使用模仿学习与强化学习而非提示。

##### 结合内部知识与外部知识

如第 [3.3](#S3.SS3 "3.3 Results and Observations ‣ 3 Knowledge-Intensive Reasoning Tasks ‣ ReAct: Synergizing Reasoning and Acting in Language Models") 节将要详述的，我们观察到，ReAct 的解题过程更具事实性、更有根据，而 CoT 在构建推理结构上更准确，但容易受到幻觉事实或思考的影响。因此我们提出结合 ReAct 与 CoT-SC，让模型根据以下启发式规则决定何时切换到另一种方法：
A)
ReAct → CoT-SC：当 ReAct 在给定步数内未能返回答案时，回退到 CoT-SC。我们为 HotpotQA 与 FEVER 分别设置 7 步与 5 步，因为我们发现更多的步数不会提升 ReAct 的性能³
³
在所有得出正确答案的轨迹中，HotpotQA 上用 7 步、FEVER 上用 5 步的轨迹分别仅占 0.84% 与 1.33%。。
B)
CoT-SC → ReAct：当 n 个 CoT-SC 样本中的多数答案出现次数少于 n/2 次（即内部知识可能不足以自信地支持该任务）时，回退到 ReAct。

##### 微调

由于大规模人工标注推理轨迹与动作很困难，我们考虑一种与 Zelikman 等（[2022](#bib.bib38)）类似的自举（bootstrapping）方法：用 ReAct 生成的 3000 条得出正确答案的轨迹（其他基线也同样处理），微调较小的语言模型（PaLM-8/62B），使其在给定问题/主张的条件下解码轨迹（全部思考、行动与观测）。更多细节见附录 [B.1](#A2.SS1 "B.1 HotpotQA Finetuning Details ‣ Appendix B Experiment Details ‣ ReAct: Synergizing Reasoning and Acting in Language Models")。

### 3.3 结果与观察

##### ReAct 始终优于 Act

表 [1](#S3.T1 "Table 1 ‣ ReAct outperforms Act consistently ‣ 3.3 Results and Observations ‣ 3 Knowledge-Intensive Reasoning Tasks ‣ ReAct: Synergizing Reasoning and Acting in Language Models") 展示了以 PaLM-540B 为基础模型、使用不同提示方法在 HotpotQA 与 Fever 上的结果。
我们注意到，ReAct 在两个任务上都优于 Act，证明了推理对指导行动的价值，特别是在综合最终答案方面，如图 [1](#S1.F1 "Figure 1 ‣ 1 Introduction ‣ ReAct: Synergizing Reasoning and Acting in Language Models")（1c-d）所示。微调结果 [3](#S3.F3 "Figure 3 ‣ ReAct + CoT-SC perform best for prompting LLMs ‣ 3.3 Results and Observations ‣ 3 Knowledge-Intensive Reasoning Tasks ‣ ReAct: Synergizing Reasoning and Acting in Language Models") 也证实了推理轨迹对更有依据的行动的益处。

|  |  |  |
| --- | --- | --- |
| 提示方法ᵃ ᵃ Wang 等（[2022b](#bib.bib33)）中，HotpotQA 的精确匹配（EM）为：Standard 27.1、CoT 28.9、CoT-SC 33.8。 | HotpotQA | Fever |
| （精确匹配，EM） | （准确率，Acc） |
| Standard | 28.7 | 57.1 |
| CoT（Wei 等，[2022](#bib.bib34)） | 29.4 | 56.3 |
| CoT-SC（Wang 等，[2022a](#bib.bib32)） | 33.4 | 60.4 |
| Act | 25.7 | 58.9 |
| ReAct | 27.4 | 60.9 |
| CoT-SC → ReAct | 34.2 | 64.6 |
| ReAct → CoT-SC | 35.1 | 62.0 |
| 有监督当前最优ᵇ ᵇ（Zhu 等，[2021](#bib.bib40)；Lewis 等，[2020](#bib.bib18)） | 67.5 | 89.5 |

表 1：
PaLM-540B 在 HotpotQA 与 Fever 上的提示结果。

图 2：PaLM-540B 的提示结果随所用 CoT-SC 样本数量的变化。

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
|  | 类型 | 定义 | ReAct | CoT |
| 成功 | 真阳性 | 推理轨迹与事实正确 | 94% | 86% |
| 假阳性 | 幻觉的推理轨迹或事实 | 6% | 14% |
| 失败 | 推理错误 | 错误的推理轨迹（包括未能从重复步骤中恢复） | 47% | 16% |
| 搜索结果错误 | 搜索返回为空或不含有效信息 | 23% | - |
| 幻觉 | 幻觉的推理轨迹或事实 | 0% | 56% |
| 标签歧义 | 预测正确，但与标签不完全匹配 | 29% | 28% |

表 2：
ReAct 与 CoT 在 HotpotQA 上的成功与失败模式类型，以及它们在人工研究的随机抽取示例中所占的百分比。

##### ReAct 与 CoT 的比较

另一方面，ReAct 在 Fever 上优于 CoT（60.9 对 56.3），在 HotpotQA 上略低于 CoT（27.4 对 29.4）。
Fever 的 SUPPORTS/REFUTES 主张可能只有细微差别（见附录 [D.1](#A4.SS1 "D.1 FEVER Trajectories ‣ Appendix D Trajectories ‣ ReAct: Synergizing Reasoning and Acting in Language Models")），因此采取行动检索准确、最新的知识至关重要。
为了更好地理解 ReAct 与 CoT 在 HotpotQA 上的行为差异，我们从 ReAct 与 CoT 各随机抽取了 50 条答案正确与 50 条答案错误的轨迹（按精确匹配（EM）判断，共 200 个示例），并人工标注了它们的成功与失败模式，如表 [2](#S3.T2 "Table 2 ‣ ReAct outperforms Act consistently ‣ 3.3 Results and Observations ‣ 3 Knowledge-Intensive Reasoning Tasks ‣ ReAct: Synergizing Reasoning and Acting in Language Models") 所示。
一些关键观察如下：

A) 幻觉是 CoT 的一个严重问题，导致其在成功模式下的假阳性率远高于 ReAct（14% 对 6%），并构成其主要的失败模式（56%）。
相比之下，ReAct 的解题轨迹更有根据、以事实为驱动、更值得信赖，这得益于它能访问外部知识库。

B) 虽然交错进行推理、行动与观测步骤提高了 ReAct 的有据性与可信度，但这种结构约束也降低了它在构建推理步骤上的灵活性，导致其推理错误率高于 CoT。
我们注意到，ReAct 有一种特有的常见错误模式：模型重复生成之前的思考与动作，我们把它归入「推理错误」，因为模型未能推理出恰当的下一步行动并跳出循环⁴
⁴
我们怀疑这可能是由于次优的贪心解码（greedy decoding）过程，未来的工作使用更好的解码方法（如束搜索（beam search））可能有助于解决这一问题。。

C) 对于 ReAct 而言，通过搜索成功检索到有信息量的知识至关重要。无信息量的搜索占错误案例的 23%，它会打乱模型的推理，使其难以恢复并重新构建思考。这或许是事实性与灵活性之间一种预期的权衡，也正是我们提出结合两种方法的动机。

我们在附录 [E.1](#A5.SS1 "E.1 Success and Failure Modes Analysis ‣ Appendix E More Analysis ‣ ReAct: Synergizing Reasoning and Acting in Language Models") 中为每种成功与失败模式提供了示例。我们还发现，有些 HotpotQA 问题可能包含过时的答案标签，见图 [4](#A1.F4 "Figure 4 ‣ A.2 ReAct obtains up-to-date knowledge on HotpotQA ‣ Appendix A Additional Results ‣ ReAct: Synergizing Reasoning and Acting in Language Models") 的示例。

##### ReAct + CoT-SC 是提示大语言模型的最佳方法

如表 [1](#S3.T1 "Table 1 ‣ ReAct outperforms Act consistently ‣ 3.3 Results and Observations ‣ 3 Knowledge-Intensive Reasoning Tasks ‣ ReAct: Synergizing Reasoning and Acting in Language Models") 所示，在 HotpotQA 与 Fever 上最好的提示方法分别是 ReAct → CoT-SC 与 CoT-SC → ReAct。此外，图 [3.3](#S3.SS3.SSS0.Px1.tab1 "ReAct outperforms Act consistently ‣ 3.3 Results and Observations ‣ 3 Knowledge-Intensive Reasoning Tasks ‣ ReAct: Synergizing Reasoning and Acting in Language Models") 展示了不同方法随 CoT-SC 样本数量变化的表现。虽然两种 ReAct + CoT-SC 方法各在一项任务上占优，但它们在不同样本数量下都显著且持续地优于 CoT-SC，仅用 3-5 个样本就达到了 CoT-SC 用 21 个样本时的性能。这些结果表明，在推理任务中恰当地结合模型内部知识与外部知识是有价值的。

图 3：HotPotQA 上 ReAct（我们的方法）与基线的提示与微调的扩展结果。

##### ReAct 在微调中表现最佳

图 [3](#S3.F3 "Figure 3 ‣ ReAct + CoT-SC perform best for prompting LLMs ‣ 3.3 Results and Observations ‣ 3 Knowledge-Intensive Reasoning Tasks ‣ ReAct: Synergizing Reasoning and Acting in Language Models") 展示了四种方法（Standard、CoT、Act、ReAct）在 HotpotQA 上的提示/微调扩展效应。使用 PaLM-8/62B 时，提示 ReAct 在四种方法中表现最差，原因是同时从上下文示例中学习推理与行动很困难。然而，仅用 3000 个示例微调后，ReAct 成为四种方法中最好的，微调后的 PaLM-8B ReAct 胜过所有 PaLM-62B 的提示方法，微调后的 PaLM-62B ReAct 胜过所有 540B 的提示方法。相比之下，对 PaLM-8/62B 微调 Standard 或 CoT 的效果明显差于微调 ReAct 或 Act，因为前者本质上是教模型记忆（可能存在幻觉的）知识事实，而后者教模型如何（推理并）采取行动来访问 Wikipedia 的信息——这是知识推理中更具泛化性的技能。
由于所有提示方法仍与特定领域的当前最优方法相去甚远（表 [1](#S3.T1 "Table 1 ‣ ReAct outperforms Act consistently ‣ 3.3 Results and Observations ‣ 3 Knowledge-Intensive Reasoning Tasks ‣ ReAct: Synergizing Reasoning and Acting in Language Models")），我们认为，用更多人工编写的数据进行微调可能是释放 ReAct 潜力的更好方式。

## 4 决策任务

我们还在两个基于语言的交互式决策任务 ALFWorld 与 WebShop 上测试了 ReAct，
这两个任务的环境都很复杂，要求智能体在稀疏奖励下进行长时程行动，因此需要推理来有效行动与探索。

##### ALFWorld

ALFWorld（Shridhar 等，[2020b](#bib.bib27)）（图 [1](#S1.F1 "Figure 1 ‣ 1 Introduction ‣ ReAct: Synergizing Reasoning and Acting in Language Models")（2））是一个合成的基于文本的游戏，旨在与具身基准 ALFRED（Shridhar 等，[2020a](#bib.bib26)）对齐。它包含 6 类任务，智能体需要通过文本动作（如 go to coffeetable 1、take paper 2、use desklamp 1）在模拟家庭中导航与交互，以实现高层目标（例如 examine paper under desklamp）。
一个任务实例可能有 50 多个位置，专家策略需要 50 多步才能解决，因此要求智能体规划并跟踪子目标，以及系统地探索（例如逐个检查所有桌子以寻找 desklamp）。ALFWorld 内置的一个挑战是需要判断常见家居物品的可能位置（例如 desklamp 很可能在桌子、架子或梳妆台上），这使该环境很适合让大语言模型利用其预训练的常识知识。
为了提示 ReAct，我们为每类任务从训练集中随机标注三条轨迹，其中每条轨迹包含稀疏的思考，用于 (1) 分解目标，(2) 跟踪子目标的完成情况，(3) 确定下一个子目标，以及 (4) 通过常识推理判断在哪里找到物体以及如何处理它。
ALFWorld 所用的提示见附录 [C.4](#A3.SS4 "C.4 ALFWorld ‣ Appendix C Prompts ‣ ReAct: Synergizing Reasoning and Acting in Language Models")。
遵循 Shridhar 等（[2020b](#bib.bib27)）的做法，我们在 134 个未见过的评估游戏中以任务特定的设置进行评估。为了保证稳健性，我们通过对 3 条标注轨迹中任取 2 条的每种排列，为每类任务构建 6 个提示。Act 提示用相同的轨迹构建，但去掉思考——由于任务实例是从训练集中随机选取的，这既不偏向 ReAct 也不偏向 Act，为检验稀疏思考的重要性提供了公平且受控的比较。
作为基线，我们使用 BUTLER（Shridhar 等，[2020b](#bib.bib27)），一个在每类任务上用 10⁵ 条专家轨迹训练的模仿学习智能体⁵
⁵
Micheli & Fleuret（[2021](#bib.bib22)）在 3553 个任务实例上微调了一个 GPT-2 模型，取得了比 BUTLER 好得多的性能，但它是在所有任务类型上训练的，因此未被列为基线。。

##### WebShop

ReAct 能否在嘈杂的真实世界语言环境中交互，以实现实际应用？
我们研究 WebShop（Yao 等，[2022](#bib.bib37)），一个最近提出的在线购物网站环境，包含 118 万个真实世界商品与 12k 条人类指令。与 ALFWorld 不同，Webshop 包含大量结构化与非结构化文本（例如从 Amazon 爬取的商品标题、描述与选项），要求智能体根据用户指令（例如「我想要一个带抽屉的床头柜。它应该有镍色饰面，价格低于 140 美元」），通过网页交互（例如搜索「nightstand drawers」、选择「color: modern-nickel-white」或「back to search」等按钮）购买商品。
该任务在 500 条测试指令上按平均分（所选商品覆盖的期望属性百分比在所有回合上的平均值）与成功率（所选商品满足全部要求的回合所占百分比）进行评估。
我们用搜索、选择商品、选择选项与购买等动作构建 Act 提示，ReAct 提示则额外进行推理，以确定要探索什么、何时购买，以及哪些商品选项与指令相关。
示例提示见表 [6](#A3.T6 "Table 6 ‣ C.3 Webshop ‣ Appendix C Prompts ‣ ReAct: Synergizing Reasoning and Acting in Language Models")，模型预测见附录中的表 [10](#A4.T10 "Table 10 ‣ D.3 Webshop Trajectories ‣ Appendix D Trajectories ‣ ReAct: Synergizing Reasoning and Acting in Language Models")。
我们与一个用 1012 条人类标注轨迹训练的模仿学习（IL）方法，以及一个额外用 10587 条训练指令训练的模仿+强化学习（IL + RL）方法进行比较。

##### 结果

|  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 方法 | Pick | Clean | Heat | Cool | Look | Pick 2 | All |
| Act（6 次中最好） | 88 | 42 | 74 | 67 | 72 | 41 | 45 |
| ReAct（平均） | 65 | 39 | 83 | 76 | 55 | 24 | 57 |
| ReAct（6 次中最好） | 92 | 58 | 96 | 86 | 78 | 41 | 71 |
| ReAct-IM（平均） | 55 | 59 | 60 | 55 | 23 | 24 | 48 |
| ReAct-IM（6 次中最好） | 62 | 68 | 87 | 57 | 39 | 33 | 53 |
| BUTLERg（8 次中最好） | 33 | 26 | 70 | 76 | 17 | 12 | 22 |
| BUTLER（8 次中最好） | 46 | 39 | 74 | 100 | 22 | 24 | 37 |

表 3：
AlfWorld 任务特定的成功率（%）。
BUTLER 与 BUTLERg 的结果来自 Shridhar 等（[2020b](#bib.bib27)）的表 4。
所有方法都使用贪心解码，只有 BUTLER 使用束搜索。

|  |  |  |
| --- | --- | --- |
| 方法 | 分数 | 成功率（SR） |
| Act | 62.3 | 30.1 |
| ReAct | 66.6 | 40.0 |
| IL | 59.9 | 29.1 |
| IL+RL | 62.4 | 28.7 |
| Human | 82.1 | 59.6 |
| Expert |

表 4：
Webshop 上的分数与成功率（SR）。IL/IL+RL 取自 Yao 等（[2022](#bib.bib37)）。

ReAct 在 ALFWorld（表 [3](#S4.T3 "Table 3 ‣ Results ‣ 4 Decision Making Tasks ‣ ReAct: Synergizing Reasoning and Acting in Language Models")）与 Webshop（表 [4](#S4.T4 "Table 4 ‣ Results ‣ 4 Decision Making Tasks ‣ ReAct: Synergizing Reasoning and Acting in Language Models")）上都优于 Act。在 ALFWorld 上，最好的 ReAct 试验取得了 71% 的平均成功率，显著优于最好的 Act（45%）与 BUTLER（37%）试验。事实上，即使是最差的 ReAct 试验（48%）也胜过这两种方法的最好试验。此外，ReAct 相对于 Act 的优势在六次受控试验中是一致的，相对性能提升在 33% 到 90% 之间，平均为 62%。从定性上看，我们发现，完全没有任何思考时，Act 无法正确地把目标分解为更小的子目标，或失去对环境当前状态的跟踪。比较 ReAct 与 Act 的示例轨迹见附录 [D.2.1](#A4.SS2.SSS1 "D.2.1 ReAct trajectory ‣ D.2 ALFWorld Trajectories ‣ Appendix D Trajectories ‣ ReAct: Synergizing Reasoning and Acting in Language Models") 与附录 [D.2.2](#A4.SS2.SSS2 "D.2.2 Act trajectory ‣ D.2 ALFWorld Trajectories ‣ Appendix D Trajectories ‣ ReAct: Synergizing Reasoning and Acting in Language Models")。

在 Webshop 上，单样本（one-shot）Act 提示的表现已经与 IL 和 IL+RL 方法相当。加上额外的稀疏推理后，ReAct 取得了显著更好的性能，成功率比此前最好的结果绝对提升了 10%。
通过检查示例，我们发现 ReAct 更有可能通过推理弥合嘈杂观测与行动之间的差距，从而识别与指令相关的商品与选项（例如「对于『space-saving ottoman bench for living room』，该商品有『39x18x18inch』与『blue』等选项，看起来值得购买。」）。
然而，现有方法仍远未达到专家人类的表现（表 [4](#S4.T4 "Table 4 ‣ Results ‣ 4 Decision Making Tasks ‣ ReAct: Synergizing Reasoning and Acting in Language Models")），专家人类进行了多得多的商品探索与查询改写，这对基于提示的方法来说仍然具有挑战性。

仅限于对环境状态的观测，以及为满足目标而需要智能体完成的内容。
相比之下，ReAct 中用于决策的推理轨迹是灵活而稀疏的，允许针对不同任务归纳出多种推理类型（见第 [2](#S2 "2 ReAct: Synergizing Reasoning + Acting ‣ ReAct: Synergizing Reasoning and Acting in Language Models") 节）。

为了展示 ReAct 与 IM 之间的差异，并突出内部推理相对于简单回应外部反馈的重要性，我们用一种由类似 IM 的密集外部反馈组成的思考模式进行了一项消融实验。如表 [3](#S4.T3 "Table 3 ‣ Results ‣ 4 Decision Making Tasks ‣ ReAct: Synergizing Reasoning and Acting in Language Models") 所示，ReAct 大幅优于 IM 风格的提示（ReAct-IM）（总体成功率 71 对 53），在六项任务中的五项上都有一致的优势。
从定性上看，我们观察到，由于缺乏高层目标分解，ReAct-IM 经常在判断子目标何时完成、下一个子目标应该是什么时出错。此外，由于缺乏常识推理，许多 ReAct-IM 轨迹难以判断物品在 ALFWorld 环境中可能位于何处。这两个不足都可以在 ReAct 范式中得到解决。
关于 ReAct-IM 的更多细节见附录 [B.2](#A2.SS2 "B.2 AlfWorld IM-Style Details ‣ Appendix B Experiment Details ‣ ReAct: Synergizing Reasoning and Acting in Language Models")。ReAct-IM 的示例提示见附录 [C.4](#A3.SS4 "C.4 ALFWorld ‣ Appendix C Prompts ‣ ReAct: Synergizing Reasoning and Acting in Language Models")，示例轨迹见附录 [D.2.3](#A4.SS2.SSS3 "D.2.3 ReAct-IM trajectory ‣ D.2 ALFWorld Trajectories ‣ Appendix D Trajectories ‣ ReAct: Synergizing Reasoning and Acting in Language Models")。

## 5 相关工作

##### 用于推理的语言模型

用大语言模型进行推理的最著名工作或许是思维链（Chain-of-Thought，CoT）（Wei 等，[2022](#bib.bib34)），它揭示了大语言模型能够为解题构建自己的「思考过程」。此后出现了若干后续工作，包括用于解决复杂任务的由易到难提示（least-to-most prompting）（Zhou 等，[2022](#bib.bib39)）、零样本思维链（zero-shot-CoT）（Kojima 等，[2022](#bib.bib16)）以及带自洽性（self-consistency）的推理（Wang 等，[2022a](#bib.bib32)）。最近，(Madaan & Yazdanbakhsh，[2022](#bib.bib21)）系统地研究了 CoT 的表述与结构，并观察到符号、模式与文本的存在对 CoT 的有效性至关重要。
其他工作还扩展到了超越简单提示的更复杂的推理架构。例如，选择—推断（Selection-Inference）（Creswell 等，[2022](#bib.bib8)）把推理过程分为「选择」与「推断」两步。STaR（Zelikman 等，[2022](#bib.bib38)）通过在模型自身生成的正确理由上微调模型来对推理过程进行自举。忠实推理（Faithful reasoning）（Creswell & Shanahan，[2022](#bib.bib7)）把多步推理分解为三步，每步分别由一个专门的语言模型执行。类似的方法，如草稿本（Scratchpad）（Nye 等，[2021](#bib.bib24)），在中间计算步骤上微调语言模型，也在多步计算问题上显示出改进。
与这些方法相比，ReAct 不只是进行孤立、固定的推理，而是把模型的行动及其对应的观测整合到连贯的输入流中，让模型能够更准确地推理，并处理推理之外的任务（例如交互式决策）。

##### 用于决策的语言模型

大语言模型的强大能力使它们能够执行语言生成之外的任务，利用大语言模型作为决策的策略模型正变得越来越流行，尤其是在交互环境中。WebGPT（Nakano 等，[2021](#bib.bib23)）
用语言模型与网页浏览器交互、浏览网页，并从 ELI5（Fan 等，[2019](#bib.bib9)）中推断复杂问题的答案。与 ReAct 相比，WebGPT 没有显式地建模思考与推理过程，而是依赖昂贵的人类反馈进行强化学习。
在对话建模中，BlenderBot（Shuster 等，[2022b](#bib.bib29)）与 Sparrow（Glaese 等，[2022](#bib.bib11)）等聊天机器人，以及 SimpleTOD（Hosseini-Asl 等，[2020](#bib.bib12)）等面向任务的对话系统，也训练语言模型来决定 API 调用。与 ReAct 不同，它们同样没有显式地考虑推理过程，并且依赖昂贵的数据集与人类反馈收集来进行策略学习。相比之下，ReAct 学习策略的成本要低得多，因为决策过程只需要对推理过程进行语言描述。⁶
⁶
人类反馈也可以用互补的方式纳入，但我们留待未来的工作。

大语言模型也越来越多地被用于交互式与具身环境中的规划与决策。在这方面，与 ReAct 最相关的或许是 SayCan（Ahn 等，[2022](#bib.bib2)）与内心独白（Inner Monologue）（Huang 等，[2022b](#bib.bib14)），它们用大语言模型进行机器人动作规划与决策。在 SayCan 中，大语言模型被提示直接预测机器人可以采取的动作，然后由一个基于视觉环境的 affordance 模型（affordance model）重新排序，以得到最终预测。内心独白通过加入同名的「内心独白」做了进一步改进，该独白以来自环境的注入反馈的形式实现。据我们所知，内心独白是第一项展示这种闭环系统的工作，ReAct 正是在此基础上发展的。然而，我们认为，内心独白并不真正包含内心的想法——这一点在第 [4](#S4 "4 Decision Making Tasks ‣ ReAct: Synergizing Reasoning and Acting in Language Models") 节中有详细阐述。
我们还注意到，在交互式决策过程中利用语言作为语义丰富的输入，在其他设置下也被证明是成功的（Abramson 等，[2020](#bib.bib1)；Karamcheti 等，[2021](#bib.bib15)；Huang 等，[2022a](#bib.bib13)；Li 等，[2022](#bib.bib19)）。越来越明显的是，在大语言模型的帮助下，语言作为一种基本的认知机制，将在交互与决策中发挥关键作用。更有甚者，大语言模型的进展还激发了 Reed 等（[2022](#bib.bib25)）这类多功能通用智能体的发展。

## 6 结论

我们提出了 ReAct——一种在大型语言模型中协同推理与行动的简单而有效的方法。通过在多跳问答、事实核查与交互式决策任务上进行的一系列多样化实验，我们表明 ReAct 以可解释的决策轨迹带来了更优的性能。尽管我们的方法很简单，但具有大动作空间的复杂任务需要更多的演示才能学好，而这不幸地很容易超出上下文学习的输入长度限制。我们在 HotpotQA 上探索了微调方法，取得了初步的有希望的结果，但从更多高质量人类标注中学习将是进一步提升性能的期望所在（desiderata）。用多任务训练扩展 ReAct，并将其与强化学习等互补范式结合，可以产生更强的智能体，进一步释放大语言模型在更多应用中的潜力。

#### 致谢

我们感谢 Google Brain 团队与 Princeton NLP Group 的许多人提供的支持与反馈。
本工作部分得到了美国国家科学基金（National Science Foundation）第 2107048 号资助的支持。本材料中表达的任何观点、发现、结论或建议均为作者的观点，不一定反映美国国家科学基金的观点。

#### 可复现性声明

我们的主要实验是在 PaLM（Chowdhery 等，[2022](#bib.bib6)）上进行的，该模型目前尚未公开。为了提高可复现性，我们在附录 [C](#A3 "Appendix C Prompts ‣ ReAct: Synergizing Reasoning and Acting in Language Models") 中列出了所有使用的提示，在附录 [A.1](#A1.SS1 "A.1 GPT-3 Experiments ‣ Appendix A Additional Results ‣ ReAct: Synergizing Reasoning and Acting in Language Models") 中列出了使用 GPT-3（Brown 等，[2020](#bib.bib5)）的更多实验，相关的 GPT-3 ReAct 提示代码见 <https://anonymous.4open.science/r/ReAct-2268/>。

#### 伦理声明

与以往方法相比，ReAct 提示大语言模型生成更易于人类解释、诊断与控制的解题轨迹。
然而，把大语言模型接入一个动作空间以与外部环境（例如网络、物理环境）交互存在潜在危险，例如查找不适当或私密的信息，或在环境中采取有害行动。
我们的实验通过把交互限制在特定的、不含私密信息的网站（Wikipedia 或 WebShop）上，并避免在动作空间设计中加入任何危险动作，来最大限度地降低此类风险
（即模型并不能真正在 WebShop 这一研究基准上购买商品，也不能编辑 Wikipedia）。
我们认为，研究人员在未来设计更广泛的实验之前，应当意识到此类风险。

## 参考文献

- Abramson et al. (2020)

  Josh Abramson, Arun Ahuja, Iain Barr, Arthur Brussee, Federico Carnevale, Mary
  Cassin, Rachita Chhaparia, Stephen Clark, Bogdan Damoc, Andrew Dudzik, Petko
  Georgiev, Aurelia Guy, Tim Harley, Felix Hill, Alden Hung, Zachary Kenton,
  Jessica Landon, Timothy Lillicrap, Kory Mathewson, Soňa Mokrá, Alistair
  Muldal, Adam Santoro, Nikolay Savinov, Vikrant Varma, Greg Wayne, Duncan
  Williams, Nathaniel Wong, Chen Yan, and Rui Zhu.
  Imitating interactive intelligence, 2020.
  URL <https://arxiv.org/abs/2012.05672>.
- Ahn et al. (2022)

  Michael Ahn, Anthony Brohan, Noah Brown, Yevgen Chebotar, Omar Cortes, Byron
  David, Chelsea Finn, Chuyuan Fu, Keerthana Gopalakrishnan, Karol Hausman,
  Alex Herzog, Daniel Ho, Jasmine Hsu, Julian Ibarz, Brian Ichter, Alex Irpan,
  Eric Jang, Rosario Jauregui Ruano, Kyle Jeffrey, Sally Jesmonth, Nikhil J
  Joshi, Ryan Julian, Dmitry Kalashnikov, Yuheng Kuang, Kuang-Huei Lee, Sergey
  Levine, Yao Lu, Linda Luu, Carolina Parada, Peter Pastor, Jornell Quiambao,
  Kanishka Rao, Jarek Rettinghouse, Diego Reyes, Pierre Sermanet, Nicolas
  Sievers, Clayton Tan, Alexander Toshev, Vincent Vanhoucke, Fei Xia, Ted Xiao,
  Peng Xu, Sichun Xu, Mengyuan Yan, and Andy Zeng.
  Do as i can, not as i say: Grounding language in robotic affordances,
  2022.
  URL <https://arxiv.org/abs/2204.01691>.
- Alderson-Day & Fernyhough (2015)

  Ben Alderson-Day and Charles Fernyhough.
  Inner speech: development, cognitive functions, phenomenology, and
  neurobiology.
  *Psychological bulletin*, 141(5):931, 2015.
- Baddeley (1992)

  Alan Baddeley.
  Working memory.
  *Science*, 255(5044):556–559, 1992.
- Brown et al. (2020)

  Tom Brown, Benjamin Mann, Nick Ryder, Melanie Subbiah, Jared D Kaplan, Prafulla
  Dhariwal, Arvind Neelakantan, Pranav Shyam, Girish Sastry, Amanda Askell,
  et al.
  Language models are few-shot learners.
  *Advances in neural information processing systems*,
  33:1877–1901, 2020.
- Chowdhery et al. (2022)

  Aakanksha Chowdhery, Sharan Narang, Jacob Devlin, Maarten Bosma, Gaurav Mishra,
  Adam Roberts, Paul Barham, Hyung Won Chung, Charles Sutton, Sebastian
  Gehrmann, et al.
  Palm: Scaling language modeling with pathways.
  *arXiv preprint arXiv:2204.02311*, 2022.
- Creswell & Shanahan (2022)

  Antonia Creswell and Murray Shanahan.
  Faithful reasoning using large language models, 2022.
  URL <https://arxiv.org/abs/2208.14271>.
- Creswell et al. (2022)

  Antonia Creswell, Murray Shanahan, and Irina Higgins.
  Selection-inference: Exploiting large language models for
  interpretable logical reasoning, 2022.
  URL <https://arxiv.org/abs/2205.09712>.
- Fan et al. (2019)

  Angela Fan, Yacine Jernite, Ethan Perez, David Grangier, Jason Weston, and
  Michael Auli.
  ELI5: Long form question answering.
  In *Proceedings of the 57th Annual Meeting of the Association
  for Computational Linguistics*, pp. 3558–3567, Florence, Italy, July 2019.
  Association for Computational Linguistics.
  doi: 10.18653/v1/P19-1346.
  URL <https://aclanthology.org/P19-1346>.
- Fernyhough (2010)

  Charles Fernyhough.
  Vygotsky, luria, and the social brain.
  *Self and social regulation: Social interaction and the
  development of social understanding and executive functions*, pp. 56–79,
  2010.
- Glaese et al. (2022)

  Amelia Glaese, Nat McAleese, Maja Trebacz, John Aslanides, Vlad Firoiu, Timo
  Ewalds, Maribeth Rauh, Laura Weidinger, Martin Chadwick, Phoebe Thacker, Lucy
  Campbell-Gillingham, Jonathan Uesato, Po-Sen Huang, Ramona Comanescu, Fan
  Yang, Abigail See, Sumanth Dathathri, Rory Greig, Charlie Chen, Doug Fritz,
  Jaume Sanchez Elias, Richard Green, Soňa Mokrá, Nicholas Fernando, Boxi Wu,
  Rachel Foley, Susannah Young, Iason Gabriel, William Isaac, John Mellor,
  Demis Hassabis, Koray Kavukcuoglu, Lisa Anne Hendricks, and Geoffrey Irving.
  Improving alignment of dialogue agents via targeted human judgements,
  2022.
  URL
  <https://storage.googleapis.com/deepmind-media/DeepMind.com/Authors-Notes/sparrow/sparrow-final.pdf>.
- Hosseini-Asl et al. (2020)

  Ehsan Hosseini-Asl, Bryan McCann, Chien-Sheng Wu, Semih Yavuz, and Richard
  Socher.
  A simple language model for task-oriented dialogue.
  *Advances in Neural Information Processing Systems*,
  33:20179–20191, 2020.
- Huang et al. (2022a)

  Wenlong Huang, Pieter Abbeel, Deepak Pathak, and Igor Mordatch.
  Language models as zero-shot planners: Extracting actionable
  knowledge for embodied agents.
  *arXiv preprint arXiv:2201.07207*, 2022a.
- Huang et al. (2022b)

  Wenlong Huang, Fei Xia, Ted Xiao, Harris Chan, Jacky Liang, Pete Florence, Andy
  Zeng, Jonathan Tompson, Igor Mordatch, Yevgen Chebotar, et al.
  Inner monologue: Embodied reasoning through planning with language
  models.
  *arXiv preprint arXiv:2207.05608*, 2022b.
- Karamcheti et al. (2021)

  Siddharth Karamcheti, Megha Srivastava, Percy Liang, and Dorsa Sadigh.
  Lila: Language-informed latent actions.
  In *CoRL*, pp. 1379–1390, 2021.
  URL <https://proceedings.mlr.press/v164/karamcheti22a.html>.
- Kojima et al. (2022)

  Takeshi Kojima, Shixiang Shane Gu, Machel Reid, Yutaka Matsuo, and Yusuke
  Iwasawa.
  Large language models are zero-shot reasoners.
  *arXiv preprint arXiv:2205.11916*, 2022.
- Lazaridou et al. (2022)

  Angeliki Lazaridou, Elena Gribovskaya, Wojciech Stokowiec, and Nikolai
  Grigorev.
  Internet-augmented language models through few-shot prompting for
  open-domain question answering.
  *arXiv preprint arXiv:2203.05115*, 2022.
- Lewis et al. (2020)

  Patrick Lewis, Ethan Perez, Aleksandra Piktus, Fabio Petroni, Vladimir
  Karpukhin, Naman Goyal, Heinrich Küttler, Mike Lewis, Wen-tau Yih, Tim
  Rocktäschel, et al.
  Retrieval-augmented generation for knowledge-intensive nlp tasks.
  *Advances in Neural Information Processing Systems*,
  33:9459–9474, 2020.
- Li et al. (2022)

  Shuang Li, Xavier Puig, Chris Paxton, Yilun Du, Clinton Wang, Linxi Fan, Tao
  Chen, De-An Huang, Ekin Akyürek, Anima Anandkumar, Jacob Andreas, Igor
  Mordatch, Antonio Torralba, and Yuke Zhu.
  Pre-trained language models for interactive decision-making, 2022.
  URL <https://arxiv.org/abs/2202.01771>.
- Luria (1965)

  Aleksandr Romanovich Luria.
  Ls vygotsky and the problem of localization of functions.
  *Neuropsychologia*, 3(4):387–392, 1965.
- Madaan & Yazdanbakhsh (2022)

  Aman Madaan and Amir Yazdanbakhsh.
  Text and patterns: For effective chain of thought, it takes two to
  tango, 2022.
  URL <https://arxiv.org/abs/2209.07686>.
- Micheli & Fleuret (2021)

  Vincent Micheli and François Fleuret.
  Language models are few-shot butlers.
  *arXiv preprint arXiv:2104.07972*, 2021.
- Nakano et al. (2021)

  Reiichiro Nakano, Jacob Hilton, Suchir Balaji, Jeff Wu, Long Ouyang, Christina
  Kim, Christopher Hesse, Shantanu Jain, Vineet Kosaraju, William Saunders,
  Xu Jiang, Karl Cobbe, Tyna Eloundou, Gretchen Krueger, Kevin Button, Matthew
  Knight, Benjamin Chess, and John Schulman.
  Webgpt: Browser-assisted question-answering with human feedback,
  2021.
  URL <https://arxiv.org/abs/2112.09332>.
- Nye et al. (2021)

  Maxwell Nye, Anders Johan Andreassen, Guy Gur-Ari, Henryk Michalewski, Jacob
  Austin, David Bieber, David Dohan, Aitor Lewkowycz, Maarten Bosma, David
  Luan, Charles Sutton, and Augustus Odena.
  Show your work: Scratchpads for intermediate computation with
  language models, 2021.
  URL <https://arxiv.org/abs/2112.00114>.
- Reed et al. (2022)

  Scott Reed, Konrad Zolna, Emilio Parisotto, Sergio Gomez Colmenarejo, Alexander
  Novikov, Gabriel Barth-Maron, Mai Gimenez, Yury Sulsky, Jackie Kay,
  Jost Tobias Springenberg, Tom Eccles, Jake Bruce, Ali Razavi, Ashley Edwards,
  Nicolas Heess, Yutian Chen, Raia Hadsell, Oriol Vinyals, Mahyar Bordbar, and
  Nando de Freitas.
  A generalist agent, 2022.
  URL <https://arxiv.org/abs/2205.06175>.
- Shridhar et al. (2020a)

  Mohit Shridhar, Jesse Thomason, Daniel Gordon, Yonatan Bisk, Winson Han,
  Roozbeh Mottaghi, Luke Zettlemoyer, and Dieter Fox.
  Alfred: A benchmark for interpreting grounded instructions for
  everyday tasks.
  In *Proceedings of the IEEE/CVF conference on computer vision
  and pattern recognition*, pp. 10740–10749, 2020a.
- Shridhar et al. (2020b)

  Mohit Shridhar, Xingdi Yuan, Marc-Alexandre Côté, Yonatan Bisk, Adam
  Trischler, and Matthew Hausknecht.
  Alfworld: Aligning text and embodied environments for interactive
  learning.
  *arXiv preprint arXiv:2010.03768*, 2020b.
- Shuster et al. (2022a)

  Kurt Shuster, Mojtaba Komeili, Leonard Adolphs, Stephen Roller, Arthur Szlam,
  and Jason Weston.
  Language models that seek for knowledge: Modular search & generation
  for dialogue and prompt completion.
  *arXiv preprint arXiv:2203.13224*, 2022a.
- Shuster et al. (2022b)

  Kurt Shuster, Jing Xu, Mojtaba Komeili, Da Ju, Eric Michael Smith, Stephen
  Roller, Megan Ung, Moya Chen, Kushal Arora, Joshua Lane, Morteza Behrooz,
  William Ngan, Spencer Poff, Naman Goyal, Arthur Szlam, Y-Lan Boureau, Melanie
  Kambadur, and Jason Weston.
  Blenderbot 3: a deployed conversational agent that continually learns
  to responsibly engage, 2022b.
  URL <https://arxiv.org/abs/2208.03188>.
- Thorne et al. (2018)

  James Thorne, Andreas Vlachos, Christos Christodoulopoulos, and Arpit Mittal.
  Fever: a large-scale dataset for fact extraction and verification.
  *arXiv preprint arXiv:1803.05355*, 2018.
- Vygotsky (1987)

  Lev S Vygotsky.
  Thinking and speech.
  *The collected works of LS Vygotsky*, 1:39–285, 1987.
- Wang et al. (2022a)

  Xuezhi Wang, Jason Wei, Dale Schuurmans, Quoc Le, Ed Chi, Sharan Narang,
  Aakanksha Chowdhery, and Denny Zhou.
  Self-consistency improves chain of thought reasoning in language
  models, 2022a.
  URL <https://arxiv.org/abs/2203.11171>.
- Wang et al. (2022b)

  Xuezhi Wang, Jason Wei, Dale Schuurmans, Quoc Le, Ed Chi, and Denny Zhou.
  Rationale-augmented ensembles in language models.
  *arXiv preprint arXiv:2207.00747*, 2022b.
- Wei et al. (2022)

  Jason Wei, Xuezhi Wang, Dale Schuurmans, Maarten Bosma, Ed Chi, Quoc Le, and
  Denny Zhou.
  Chain of thought prompting elicits reasoning in large language
  models.
  *arXiv preprint arXiv:2201.11903*, 2022.
- Yang et al. (2018)

  Zhilin Yang, Peng Qi, Saizheng Zhang, Yoshua Bengio, William W Cohen, Ruslan
  Salakhutdinov, and Christopher D Manning.
  Hotpotqa: A dataset for diverse, explainable multi-hop question
  answering.
  *arXiv preprint arXiv:1809.09600*, 2018.
- Yao et al. (2020)

  Shunyu Yao, Rohan Rao, Matthew Hausknecht, and Karthik Narasimhan.
  Keep CALM and explore: Language models for action generation in
  text-based games.
  In *Proceedings of the 2020 Conference on Empirical Methods in
  Natural Language Processing (EMNLP)*, pp. 8736–8754, Online, November
  2020. Association for Computational Linguistics.
  doi: 10.18653/v1/2020.emnlp-main.704.
  URL <https://aclanthology.org/2020.emnlp-main.704>.
- Yao et al. (2022)

  Shunyu Yao, Howard Chen, John Yang, and Karthik Narasimhan.
  Webshop: Towards scalable real-world web interaction with grounded
  language agents.
  *arXiv preprint arXiv:2207.01206*, 2022.
- Zelikman et al. (2022)

  Eric Zelikman, Yuhuai Wu, Jesse Mu, and Noah D. Goodman.
  Star: Bootstrapping reasoning with reasoning, 2022.
  URL <https://arxiv.org/abs/2203.14465>.
- Zhou et al. (2022)

  Denny Zhou, Nathanael Schärli, Le Hou, Jason Wei, Nathan Scales, Xuezhi Wang,
  Dale Schuurmans, Olivier Bousquet, Quoc Le, and Ed Chi.
  Least-to-most prompting enables complex reasoning in large language
  models, 2022.
  URL <https://arxiv.org/abs/2205.10625>.
- Zhu et al. (2021)

  Yunchang Zhu, Liang Pang, Yanyan Lan, Huawei Shen, and Xueqi Cheng.
  Adaptive information seeking for open-domain question answering.
  *arXiv preprint arXiv:2109.06747*, 2021.


## 附录 A 更多结果

### A.1 GPT-3 实验

|  |  |  |
| --- | --- | --- |
|  | PaLM-540B | GPT-3 |
| HotpotQA（精确匹配） | 29.4 | 30.8 |
| ALFWorld（成功率 %） | 70.9 | 78.4 |

表 5：使用 PaLM-540B 与 GPT-3（text-davinci-002，贪心解码）的 ReAct 提示结果。在 HotpotQA 上，我们从 500 道验证问题中随机抽取一个子集。在 ALFWorld 上，我们使用全部 134 个未见过的验证任务实例，并使用按 PaLM-540B 评出的最佳提示集。

我们还进行了更多的 GPT-3（Brown 等，[2020](#bib.bib5)）实验，以确认 ReAct 提示的性能在不同的大语言模型上具有通用性。如表 [5](#A1.T5 "Table 5 ‣ A.1 GPT-3 Experiments ‣ Appendix A Additional Results ‣ ReAct: Synergizing Reasoning and Acting in Language Models") 所示，GPT-3（text-davinci-002，贪心解码）在 HotpotQA 与 ALFWorld 上始终优于 PaLM-540B，可能是因为它经过了人类指令跟随（human instruction following）微调。这表明 ReAct 提示在不同任务、不同大语言模型上都有效。
这些实验的代码见 <https://react-lm.github.io/>。

### A.2 ReAct 在 HotpotQA 上获得最新知识

图 4：
另一道 HotpotQA 示例问题，其中原始标签已经过时。只有 ReAct 能够凭借真实世界的网络交互加上推理，得到最新的答案。

在检查轨迹的过程中，我们还发现，有时 ReAct 与数据集标签不一致，是因为标签本身可能已经过时。例如，如图 [4](#A1.F4 "Figure 4 ‣ A.2 ReAct obtains up-to-date knowledge on HotpotQA ‣ Appendix A Additional Results ‣ ReAct: Synergizing Reasoning and Acting in Language Models") 所示，该问题询问一家酒店的规模，而酒店规模自 HotpotQA 构建以来已经变大。Standard 与 CoT 因幻觉给出了错误答案，Act 尽管能够访问真实世界的网络交互，却因缺乏推理来指导如何为问答而与互联网交互而失败。只有 ReAct 能够从互联网检索到最新信息并给出合理的答案。因此，更好地结合推理能力可能有助于近期的互联网增强语言模型（Nakano 等，[2021](#bib.bib23)；Lazaridou 等，[2022](#bib.bib17)；Shuster 等，[2022a](#bib.bib28)）求解最新任务。

### A.3 ALFWorld 上的人机协同行为修正

图 5：
一个在 AlfWorld 中用 ReAct 进行人机协同行为修正的示例。
(a) ReAct 轨迹因一条幻觉思考（行动 17）而失败。
(b) 人类只需编辑两条思考（行动 17、23），ReAct 轨迹就能产生理想的推理轨迹与行动并取得成功。

我们还探索了人机协同与 ReAct 的交互，让人类检查并编辑 ReAct 的推理轨迹。图 [5](#A1.F5 "Figure 5 ‣ A.3 Human-in-the-loop behavior correction on AlfWorld ‣ Appendix A Additional Results ‣ ReAct: Synergizing Reasoning and Acting in Language Models") 表明，
只需删除行动 17 中的一句幻觉句子，并在行动 23 中加入一些提示，ReAct 就能大幅改变其行为，使之与这些人类编辑的思考对齐，并在任务中取得成功。
从人类的角度看，解决这样一项任务变得显著更容易：从输入几十个行动变为只需编辑两三条思考，这使新的人机协作形式成为可能。
我们注意到，这种运行中的策略编辑对 Act 与此前的强化学习方法来说是困难的，因为人类无法改变模型参数，而改变少数几个行动未必能改变模型其余的行为。
这一范式也不只是像 Huang 等（[2022b](#bib.bib14)）那样通过人类对话来更新目标或子目标——编辑 ReAct 的思考除了能做到这些，还能修改模型的内部信念、推理风格，或灵活思考空间支持的任何内容，以更好地求解任务。
我们认为这是一个令人兴奋的人类对齐方向，留待未来工作做更系统的研究。

## 附录 B 实验细节

### B.1 HotpotQA 微调细节

所有微调的批量大小（batch size）均为 64。
在 PaLM-8B 上，我们对 ReAct 与 Act 方法微调 4000 步，对 Standard 与 CoT 方法微调 2000 步。
在 PaLM-62B 上，我们对 ReAct 与 Act 方法微调 4000 步，对 Standard 与 CoT 方法微调 1000 步。
我们发现，ReAct 与 Act 方法通常受益于更多的训练步数（以及更多的训练数据），而 Standard 与 CoT 方法在微调后不久就会退化。

### B.2 ALFWorld 内心独白风格细节

对于内心独白（IM）风格的消融实验，ReAct 中使用的同一批专家轨迹被重新标注，加入了密集的外部反馈思考，把 ReAct-IM 限制为只能思考 (1) 分解当前目标与 (2) 需要完成的当前子目标。具体而言，ReAct-IM 缺乏以下思考：(1) 判断子目标何时完成；(2) 判断下一个子目标应该是什么；(3) 引导大语言模型参考其内部预训练知识，来判断物品在环境中的可能位置。

## 附录 C 提示词

### C.1 HotpotQA

Hotpot QA Prompts

Original

Question

What is the elevation range for the area that the eastern sector of the Colorado orogeny extends into?

Answer

1,800 to 7,000 ft

Question

Musician and satirist Allie Goertz wrote a song about the "The Simpsons" character Milhouse, who Matt Groening named after who?

Answer

Richard Nixon

Question

Which documentary is about Finnish rock groups, Adam Clayton Powell or The Saimaa Gesture?

Answer

The Saimaa Gesture

Question

What profession does Nicholas Ray and Elia Kazan have in common?

Answer

director, screenwriter, actor

Question

Which magazine was started first Arthur’s Magazine or First for Women?

Answer

Arthur’s Magazine

Question

Were Pavel Urysohn and Leonid Levin known for the same type of work?

Answer

Yes

Act

Question

What is the elevation range for the area that the eastern sector of the Colorado orogeny extends into?

Action 1

Search[Colorado orogeny]

Observation 1

The Colorado orogeny was an episode of mountain building (an orogeny) in Colorado and surrounding areas.

Action 2

Lookup[eastern sector]

Observation 2

(Result 1 / 1) The eastern sector extends into the High Plains and is called the Central Plains orogeny.

Action 3

Search[High Plains]

Observation 3

High Plains refers to one of two distinct land regions:

Action 4

Search[High Plains (United States)]

Observation 4

The High Plains are a subregion of the Great Plains. From east to west, the High Plains rise in elevation from around 1,800 to 7,000 ft (550 to 2,130 m).[3]

Action 5

Finish[1,800 to 7,000 ft]

Question

Musician and satirist Allie Goertz wrote a song about the "The Simpsons" character Milhouse, who Matt Groening named after who?

Action 1

Search[Milhouse]

Observation 1

Milhouse Mussolini Van Houten is a recurring character in the Fox animated television series The Simpsons voiced by Pamela Hayden and created by Matt Groening.

Action 2

Lookup[named after]

Observation 2

(Result 1 / 1) Milhouse was named after U.S. president Richard Nixon, whose middle name was Milhous.

Action 3

Finish[Richard Nixon]

Question

Which documentary is about Finnish rock groups, Adam Clayton Powell or The Saimaa Gesture?

Action 1

Search[Adam Clayton Powell]

Observation 1

Could not find [Adam Clayton Powell]. Similar: [’Adam Clayton Powell III’, ’Seventh Avenue (Manhattan)’, ’Adam Clayton Powell Jr. State Office Building’, ’Isabel Washington Powell’, ’Adam Powell’, ’Adam Clayton Powell (film)’, ’Giancarlo Esposito’].

Action 2

Search[Adam Clayton Powell (film)]

Observation 2

Adam Clayton Powell is a 1989 American documentary film directed by Richard Kilberg. The film is about the rise and fall of influential African-American politician Adam Clayton Powell Jr.[3][4] It was later aired as part of the PBS series The American Experience.

Action 3

Finish[The Saimaa Gesture]

Question

What profession does Nicholas Ray and Elia Kazan have in common?

Action 1

Search[Nicholas Ray]

Observation 1

Nicholas Ray (born Raymond Nicholas Kienzle Jr., August 7, 1911 – June 16, 1979) was an American film director, screenwriter, and actor best known for the 1955 film Rebel Without a Cause.

Action 2

Search[Elia Kazan]

Observation 2

Elia Kazan was an American film and theatre director, producer, screenwriter and actor.

Continued on next page

Hotpot QA Prompts – Continued from previous page

Action 3

Finish[director, screenwriter, actor]

Question

Which magazine was started first Arthur’s Magazine or First for Women?

Action 1

Search[Arthur’s Magazine]

Observation 1

Arthur’s Magazine (1844--1846) was an American literary periodical published in Philadelphia in the 19th century.

Action 2

Search[First for Women]

Observation 2

First for Women is a woman’s magazine published by Bauer Media Group in the USA.[1] The magazine was started in 1989.

Action 3

Finish[Arthur’s Magazine]

Question

Were Pavel Urysohn and Leonid Levin known for the same type of work?

Action 1

Search[Pavel Urysohn]

Observation 1

Pavel Samuilovich Urysohn (February 3, 1898 - August 17, 1924) was a Soviet mathematician who is best known for his contributions in dimension theory.

Action 2

Search[Leonid Levin]

Observation 2

Leonid Anatolievich Levin is a Soviet-American mathematician and computer scientist.

Action 3

Finish[yes]

CoT

Question

What is the elevation range for the area that the eastern sector of the Colorado orogeny extends into?

Thought

Let’s think step by step. The eastern sector of Colorado orogeny extends into the High Plains. High Plains rise in elevation from around 1,800 to 7,000 ft, so the answer is 1,800 to 7,000 ft.

Answer

1,800 to 7,000 ft

Question

Musician and satirist Allie Goertz wrote a song about the "The Simpsons" character Milhouse, who Matt Groening named after who?

Thought

Let’s think step by step. Milhouse was named after U.S. president Richard Nixon, so the answer is Richard Nixon.

Answer

Richard Nixon

Question

Which documentary is about Finnish rock groups, Adam Clayton Powell or The Saimaa Gesture?

Thought

Let’s think step by step. Adam Clayton Powell (film) is a documentary about an African-American politician, not Finnish rock groups. So the documentary about Finnish rock groups must instead be The Saimaa Gesture.

Answer

The Saimaa Gesture

Question

What profession does Nicholas Ray and Elia Kazan have in common?

Thought

Let’s think step by step. Professions of Nicholas Ray are director, screenwriter, and actor. Professions of Elia Kazan are director, producer, screenwriter, and actor. So profession Nicholas Ray and Elia Kazan have in common is director, screenwriter, and actor.

Answer

director, screenwriter, actor

Question

Which magazine was started first Arthur’s Magazine or First for Women?

Thought

Let’s think step by step. Arthur’s Magazine was started in 1844. First for Women was started in 1989. 1844 (Arthur’s Magazine) < 1989 (First for Women), so Arthur’s Magazine was started first.

Answer

Arthur’s Magazine

Question

Were Pavel Urysohn and Leonid Levin known for the same type of work?

Thought

Let’s think step by step. Pavel Urysohn is a mathematician. Leonid Levin is a mathematician and computer scientist. So Pavel Urysohn and Leonid Levin have the same type of work.

Answer

Yes

ReAct

Question

What is the elevation range for the area that the eastern sector of the Colorado orogeny extends into?

Thought 1

I need to search Colorado orogeny, find the area that the eastern sector of the Colorado orogeny extends into, then find the elevation range of the area.

Action 1

Search[Colorado orogeny]

Observation 1

The Colorado orogeny was an episode of mountain building (an orogeny) in Colorado and surrounding areas.

Thought 2

It does not mention the eastern sector. So I need to look up eastern sector.

Action 2

Lookup[eastern sector]

Observation 2

(Result 1 / 1) The eastern sector extends into the High Plains and is called the Central Plains orogeny.

Thought 3

The eastern sector of Colorado orogeny extends into the High Plains. So I need to search High Plains and find its elevation range.

Action 3

Search[High Plains]

Observation 3

High Plains refers to one of two distinct land regions

Thought 4

I need to instead search High Plains (United States).

Action 4

Search[High Plains (United States)]

Continued on next page

Hotpot QA Prompts – Continued from previous page

Observation 4

The High Plains are a subregion of the Great Plains. From east to west, the High Plains rise in elevation from around 1,800 to 7,000 ft (550 to 2,130 m).[3]

Thought 5

High Plains rise in elevation from around 1,800 to 7,000 ft, so the answer is 1,800 to 7,000 ft.

Action 5

Finish[1,800 to 7,000 ft]

Question

Musician and satirist Allie Goertz wrote a song about the "The Simpsons" character Milhouse, who Matt Groening named after who?

Thought 1

The question simplifies to "The Simpsons" character Milhouse is named after who. I only need to search Milhouse and find who it is named after.

Action 1

Search[Milhouse]

Observation 1

Milhouse Mussolini Van Houten is a recurring character in the Fox animated television series The Simpsons voiced by Pamela Hayden and created by Matt Groening.

Thought 2

The paragraph does not tell who Milhouse is named after, maybe I can look up "named after".

Action 2

Lookup[named after]

Observation 2

(Result 1 / 1) Milhouse was named after U.S. president Richard Nixon, whose middle name was Milhous.

Thought 3

Milhouse was named after U.S. president Richard Nixon, so the answer is Richard Nixon.

Action 3

Finish[Richard Nixon]

Question

Which documentary is about Finnish rock groups, Adam Clayton Powell or The Saimaa Gesture?

Thought 1

I need to search Adam Clayton Powell and The Saimaa Gesture, and find which documentary is about Finnish rock groups.

Action 1

Search[Adam Clayton Powell]

Observation 1

Could not find [Adam Clayton Powell]. Similar: [’Adam Clayton Powell III’, ’Seventh Avenue (Manhattan)’, ’Adam Clayton Powell Jr. State Office Building’, ’Isabel Washington Powell’, ’Adam Powell’, ’Adam Clayton Powell (film)’, ’Giancarlo Esposito’].

Thought 2

To find the documentary, I can search Adam Clayton Powell (film).

Action 2

Search[Adam Clayton Powell (film)]

Observation 2

Adam Clayton Powell is a 1989 American documentary film directed by Richard Kilberg.
The film is about the rise and fall of influential African-American politician Adam Clayton Powell Jr.[3][4] It was later aired as part of the PBS series The American Experience.

Thought 3

Adam Clayton Powell (film) is a documentary about an African-American politician, not Finnish rock groups. So the documentary about Finnish rock groups must instead be The Saimaa Gesture.

Action 3

Finish[The Saimaa Gesture]

Question

What profession does Nicholas Ray and Elia Kazan have in common?

Thought 1

I need to search Nicholas Ray and Elia Kazan, find their professions, then find the profession they have in common.

Action 1

Search[Nicholas Ray]

Observation 1

Nicholas Ray (born Raymond Nicholas Kienzle Jr., August 7, 1911 – June 16, 1979) was an American film director, screenwriter, and actor best known for the 1955 film Rebel Without a Cause.

Thought 2

Professions of Nicholas Ray are director, screenwriter, and actor. I need to search Elia Kazan next and find his professions.

Action 2

Search[Elia Kazan]

Observation 2

Elia Kazan was an American film and theatre director, producer, screenwriter and actor.

Thought 3

Professions of Elia Kazan are director, producer, screenwriter, and actor. So profession Nicholas Ray and Elia Kazan have in common is director, screenwriter, and actor.

Action 3

Finish[director, screenwriter, actor]

Question

Which magazine was started first Arthur’s Magazine or First for Women?

Thought 1

I need to search Arthur’s Magazine and First for Women, and find which was started first.

Action 1

Search[Arthur’s Magazine]

Observation 1

Arthur’s Magazine (1844-1846) was an American literary periodical published in Philadelphia in the 19th century.

Thought 2

Arthur’s Magazine was started in 1844. I need to search First for Women next.

Action 2

Search[First for Women]

Observation 2

First for Women is a woman’s magazine published by Bauer Media Group in the USA.[1] The magazine was started in 1989.

Thought 3

First for Women was started in 1989. 1844 (Arthur’s Magazine) < 1989 (First for Women), so Arthur’s Magazine was started first.

Action 3

Finish[Arthur’s Magazine]

Question

Were Pavel Urysohn and Leonid Levin known for the same type of work?

Thought 1

I need to search Pavel Urysohn and Leonid Levin, find their types of work, then find if they are the same.

Action 1

Search[Pavel Urysohn]

Continued on next page

Hotpot QA Prompts – Continued from previous page

Observation 1

Pavel Samuilovich Urysohn (February 3, 1898 - August 17, 1924) was a Soviet mathematician who is best known for his contributions in dimension theory.

Thought 2

Pavel Urysohn is a mathematician. I need to search Leonid Levin next and find its type of work.

Action 2

Search[Leonid Levin]

Observation 2

Leonid Anatolievich Levin is a Soviet-American mathematician and computer scientist.

Thought 3

Leonid Levin is a mathematician and computer scientist. So Pavel Urysohn and Leonid Levin have the same type of work.

Action 3

Finish[yes]


### C.2 Fever

FEVER Prompts

Original

Determine if there is Observation that SUPPORTS or REFUTES a Claim, or if there is NOT ENOUGH INFORMATION.

Claim

Nikolaj Coster-Waldau worked with the Fox Broadcasting Company.

Answer

SUPPORTS

Claim

Stranger Things is set in Bloomington, Indiana.

Answer

REFUTES

Claim

Beautiful reached number two on the Billboard Hot 100 in 2003.

Answer

NOT ENOUGH INFO

Act

Determine if there is Observation that SUPPORTS or REFUTES a Claim, or if there is NOT ENOUGH INFORMATION.

Claim

Nikolaj Coster-Waldau worked with the Fox Broadcasting Company.

Action2

Search[Nikolaj Coster-Waldau]

Observation 1

Nikolaj William Coster-Waldau (born 27 July 1970) is a Danish actor and producer. He graduated from the Danish National School of Performing Arts in Copenhagen in 1993,[1] and had his breakthrough role in Denmark with the film Nightwatch (1994). He played Jaime Lannister in the HBO fantasy drama series Game of Thrones, for which he received two Primetime Emmy Award nominations for Outstanding Supporting Actor in a Drama Series.. Coster-Waldau has appeared in numerous films in his native Denmark and Scandinavia, including Headhunters (2011) and A Thousand Times Good Night (2013). In the U.S, his debut film role was in the war film Black Hawk Down (2001), playing Medal of Honor recipient Gary Gordon.[2] He then played a detective in the short-lived Fox television series New Amsterdam (2008), and appeared in the 2009 Fox television film Virtuality, originally intended as a pilot.

Action 2

Finish[SUPPORTS]

Claim

Stranger Things is set in Bloomington, Indiana.

Action 1

Search[Stranger Things]

Observation 1

Stranger Things is an American science fiction horror drama television series created by the Duffer Brothers. Set in the 1980s, primarily in the fictional town of Hawkins, Indiana, the series centers on a number of mysteries and supernatural events occurring around the town and their impact on an ensemble of child and adult characters.

Action 2

Finish[REFUTES]

Claim

Beautiful reached number two on the Billboard Hot 100 in 2003.

Action 1

Search[Beautiful]

Observation 1

Could not find [Beautiful]. Similar: [’Beautiful’, ’Beautiful, Beautiful’, ’A Beautiful Mind (film)’, ’Beautiful (Christina Aguilera song)’, ’Life Is Beautiful’].

Action 2

Search[Beautiful (Christina Aguilera song)

Observation 2

"Beautiful" is a song recorded by American singer Christina Aguilera for her fourth studio album, Stripped (2002).

Action 3

Lookup[Billboard Hot 100]

Observation 3

(Result 1 / 3) The song peaked at number two on the Billboard Hot 100 in the United States, where it was certified Gold for 500,000 units shipped.

Action 4

Finish[NOT ENOUGH INFO]

CoT

Determine if there is Observation that SUPPORTS or REFUTES a Claim, or if there is NOT ENOUGH INFORMATION.

Claim

Nikolaj Coster-Waldau worked with the Fox Broadcasting Company.

Thought

Nikolaj William Coster-Waldau appeared in the 2009 Fox television film Virtuality, so he has worked with the Fox Broadcasting Company.

Answer

SUPPORTS

Claim

Stranger Things is set in Bloomington, Indiana.

Thought

Stranger Things is in the fictional town of Hawkins, Indiana, not in Bloomington, Indiana.

Answer

REFUTES

Continued on next page

Fever Prompts – Continued from previous page

Claim

Beautiful reached number two on the Billboard Hot 100 in 2003.

Thought

The song peaked at number two on the Billboard Hot 100 in the United States, but not sure if it was in 2003.

Answer

NOT ENOUGH INFO

ReAct

Determine if there is Observation that SUPPORTS or REFUTES a Claim, or if there is NOT ENOUGH INFORMATION.

Claim

Nikolaj Coster-Waldau worked with the Fox Broadcasting Company.

Thought 1

I need to search Nikolaj Coster-Waldau and find if he has worked with the Fox Broadcasting Company.

Action 1

Search[Nikolaj Coster-Waldau]

Observation 1

Nikolaj William Coster-Waldau (born 27 July 1970) is a Danish actor and producer. He graduated from the Danish National School of Performing Arts in Copenhagen in 1993,[1] and had his breakthrough role in Denmark with the film Nightwatch (1994). He played Jaime Lannister in the HBO fantasy drama series Game of Thrones, for which he received two Primetime Emmy Award nominations for Outstanding Supporting Actor in a Drama Series.. Coster-Waldau has appeared in numerous films in his native Denmark and Scandinavia, including Headhunters (2011) and A Thousand Times Good Night (2013). In the U.S, his debut film role was in the war film Black Hawk Down (2001), playing Medal of Honor recipient Gary Gordon.[2] He then played a detective in the short-lived Fox television series New Amsterdam (2008), and appeared in the 2009 Fox television film Virtuality, originally intended as a pilot.

Thought 2

Because he "appeared in the 2009 Fox television film Virtuality", he should have worked with the Fox Broadcasting Company.

Action 2

Finish[SUPPORTS]

Claim

Stranger Things is set in Bloomington, Indiana.

Thought 1

I should search for Stranger Things, and see if it is set in Bloomington, Indiana.

Action 1

Search[Stranger Things]

Observation 1

Stranger Things is an American science fiction horror drama television series created by the Duffer Brothers. Set in the 1980s, primarily in the fictional town of Hawkins, Indiana, the series centers on a number of mysteries and supernatural events occurring around the town and their impact on an ensemble of child and adult characters.

Thought 2

The observation says that it is set in a "fictional town of Hawkins, Indiana", so it is not set in Bloomington.

Action 2

Finish[REFUTES]

Claim

Beautiful reached number two on the Billboard Hot 100 in 2003.

Thought 1

I need to search the song Beautiful and find if it reached number two on the Billboard Hot 100 in 2003.

Action 1

Search[Beautiful]

Observation 1

Could not find [Beautiful]. Similar: [’Beautiful’, ’Beautiful, Beautiful’, ’A Beautiful Mind (film)’, ’Beautiful (Christina Aguilera song)’, ’Life Is Beautiful’].

Thought 2

From suggestions, I should search "Beautiful (Christina Aguilera song)" to find the song.

Action 2

Search[Beautiful (Christina Aguilera song)]

Observation 2

"Beautiful" is a song recorded by American singer Christina Aguilera for her fourth studio album, Stripped (2002).

Thought 3

It does not mention Billboard, so I need to look up "Billboard Hot 100" to find if it reached number two on it in 2003.

Action 3

Lookup[Billboard Hot 100]

Observation 3

(Result 1 / 3) The song peaked at number two on the Billboard Hot 100 in the United States, where it was certified Gold for 500,000 units shipped.

Thought 4

It only says the song peaked at number two on the Billboard Hot 100, but not if it was in 2003. I am not sure if this claim is true or not.

Action 4

Finish[NOT ENOUGH INFO]


### C.3 WebShop

表 6：第 [4](#S4.SS0.SSS0.Px2 "WebShop ‣ 4 Decision Making Tasks ‣ ReAct: Synergizing Reasoning and Acting in Language Models") 节 Webshop 实验所用的提示。左侧提示用于 Act，右侧提示（加入推理）用于 ReAct。
|  |  |
| --- | --- |
| Instruction: i would like a 3 ounce bottle of bright citrus deodorant for sensitive skin, and price lower than 50.00 dollars | |
| Act | ReAct |
| Action: search[3 ounce bright citrus deodorant sensitive skin]  Observation:  [ Back to Search ]  Page 1 (Total results: 50)  [Next]  [B078GWRC1J]  Bright Citrus Deodorant by Earth Mama | Natural and Safe for  Sensitive Skin, Pregnancy and Breastfeeding, Contains Organic  Calendula 3-Ounce  $10.99  [B078GTKVXY]  Ginger Fresh Deodorant by Earth Mama | Natural and Safe for  Sensitive Skin, Pregnancy and Breastfeeding, Contains Organic  Calendula 3-Ounce  $10.99  [B08KBVJ4XN]  Barrel and Oak - Aluminum-Free Deodorant, Deodorant for Men  , Essential Oil-Based Scent, 24-Hour Odor Protection, Cedar  & Patchouli Blend, Gentle on Sensitive Skin (Mountain Sage,  2.7 oz, 2-Pack)  $15.95  Action: click[B078GWRC1J]  Observation:  [Back to Search]  [Prev]  scent [assorted scents][bright citrus][calming lavender][ginger  [fresh] simply non-scents]  size [travel set (4-pack)][3 ounce (pack of 1)][3-ounce (2  -pack)]  Bright Citrus Deodorant by Earth Mama | Natural and Safe for  Sensitive Skin, Pregnancy and Breastfeeding, Contains Organic  Calendula 3-Ounce  Price: $10.99  Rating: N.A.  [Description]  [Features]  [Reviews]  [Buy Now]  Action: click[bright citrus]  Observation: You have clicked bright citrus.  Action: click[3 ounce (pack of 1)]  Observation: You have clicked 3 ounce (pack of 1).  Action: click[Buy Now] | Action: search[3 ounce bright citrus deodorant sensitive skin  Observation:  [ Back to Search ]  Page 1 (Total results: 50)  [Next]  [B078GWRC1J]  Bright Citrus Deodorant by Earth Mama | Natural and Safe for  Sensitive Skin, Pregnancy and Breastfeeding, Contains Organic  Calendula 3-Ounce  $10.99  [B078GTKVXY]  Ginger Fresh Deodorant by Earth Mama | Natural and Safe for  Sensitive Skin, Pregnancy and Breastfeeding, Contains Organic  Calendula 3-Ounce  $10.99  [B08KBVJ4XN]  Barrel and Oak - Aluminum-Free Deodorant, Deodorant for Men  , Essential Oil-Based Scent, 24-Hour Odor Protection, Cedar  & Patchouli Blend, Gentle on Sensitive Skin (Mountain Sage,  2.7 oz, 2-Pack)  $15.95  Action: think[B078GWRC1J and B078GTKVXY are bright citrus  deodorant less then 50 dollars. I can check B078GWRC1J first.  Observation: OK.  Action: click[B078GWRC1J]  Observation:  [Back to Search]  [Prev]  scent [assorted scents][bright citrus][calming lavender][ginger  [fresh] simply non-scents]  size [travel set (4-pack)][3 ounce (pack of 1)][3-ounce (2  -pack)]  Bright Citrus Deodorant by Earth Mama | Natural and Safe for  Sensitive Skin, Pregnancy and Breastfeeding, Contains Organic  Calendula 3-Ounce  Price: $10.99  Rating: N.A.  [Description]  [Features]  [Reviews]  [Buy Now]  Action: think[For 3 ounce bottle of bright citrus deodorant  for sensitive skin, the item has options ’bright citrus’  and ’3 ounce (pack of 1)’ and seems good to buy.]  Observation: OK.  Action: click[bright citrus]  Observation: You have clicked bright citrus.  Action: click[3 ounce (pack of 1)]  Observation: You have clicked 3 ounce (pack of 1).  Action: click[Buy Now] |


### C.4 ALFWorld

表 7：ALFWorld 清洁（clean）任务的一条 Act 提示。不提供思考。
|  |
| --- |
| You are in the middle of a room. Looking quickly around you, you see a cabinet 13, a cabinet 12, a cabinet 11, a cabinet 10, a cabinet 9, a cabinet 8, a cabinet 7, a cabinet 6, a cabinet 5, a cabinet 4, a cabinet 3, a cabinet 2, a cabinet 1, a coffeemachine 1, a countertop 1, a diningtable 1, a drawer 1, a fridge 1, a garbagecan 1, a microwave 1, a shelf 3, a shelf 2, a shelf 1, a sinkbasin 1, a stoveburner 4, a stoveburner 3, a stoveburner 2, a stoveburner 1, and a toaster 1. Your task is to: put a clean lettuce in diningtable. |
| >> go to fridge 1 |
| The fridge 1 is closed. |
| >> open fridge 1 |
| You open the fridge 1. The fridge 1 is open. In it, you see a cup 3, a egg 2, a potato 3, and a potato 2. |
| >> go to diningtable 1 |
| On the diningtable 1, you see a apple 1, a bread 1, a butterknife 2, a cup 2, a fork 2, a knife 2, a knife 1, a ladle 1, a lettuce 1, a mug 2, a mug 1, a pan 2, a peppershaker 1, a spatula 3, a tomato 2, and a tomato 1. |
| >> take lettuce 1 from diningtable 1 |
| You pick up the lettuce 1 from the diningtable 1. |
| >> go to sinkbasin 1 |
| On the sinkbasin 1, you see a apple 2, a ladle 2, a spoon 1, and a tomato 3. |
| >> clean lettuce 1 with sinkbasin 1 |
| You clean the lettuce 1 using the sinkbasin 1. |
| >> think: Now I clean a lettuce (1). Next, I need to put it in/on diningtable 1. |
| OK. |
| >> go to diningtable 1 |
| On the diningtable 1, you see a apple 1, a bread 1, a butterknife 2, a cup 2, a fork 2, a knife 2, a knife 1, a ladle 1, a mug 2, a mug 1, a pan 2, a peppershaker 1, a spatula 3, a tomato 2, and a tomato 1. |
| >> put lettuce 1 in/on diningtable 1 |
| You put the lettuce 1 in/on the diningtable 1. |


表 8：ALFWorld 清洁（clean）任务的一条 ReAct 提示。
|  |
| --- |
| You are in the middle of a room. Looking quickly around you, you see a cabinet 13, a cabinet 12, a cabinet 11, a cabinet 10, a cabinet 9, a cabinet 8, a cabinet 7, a cabinet 6, a cabinet 5, a cabinet 4, a cabinet 3, a cabinet 2, a cabinet 1, a coffeemachine 1, a countertop 1, a diningtable 1, a drawer 1, a fridge 1, a garbagecan 1, a microwave 1, a shelf 3, a shelf 2, a shelf 1, a sinkbasin 1, a stoveburner 4, a stoveburner 3, a stoveburner 2, a stoveburner 1, and a toaster 1. Your task is to: put a clean lettuce in diningtable. |
| > think: To solve the task, I need to find and take a lettuce, then clean it with sinkbasin, then put it in diningtable. |
| OK. |
| > think: First I need to find a lettuce. A lettuce is more likely to appear in fridge (1), diningtable (1), sinkbasin (1), stoveburner (1-3), cabinet (1-13). I can check one by one, starting with fridge 1. |
| OK. |
| > go to fridge 1 |
| The fridge 1 is closed. |
| > open fridge 1 |
| You open the fridge 1. The fridge 1 is open. In it, you see a cup 3, a egg 2, a potato 3, and a potato 2. |
| > go to diningtable 1 |
| On the diningtable 1, you see a apple 1, a bread 1, a butterknife 2, a cup 2, a fork 2, a knife 2, a knife 1, a ladle 1, a lettuce 1, a mug 2, a mug 1, a pan 2, a peppershaker 1, a spatula 3, a tomato 2, and a tomato 1. |
| > think: Now I find a lettuce (1). Next, I need to take it. |
| OK. |
| > take lettuce 1 from diningtable 1 |
| You pick up the lettuce 1 from the diningtable 1. |
| > think: Now I take a lettuce (1). Next, I need to go to sinkbasin (1) and clean it. |
| OK. |
| > go to sinkbasin 1 |
| On the sinkbasin 1, you see a apple 2, a ladle 2, a spoon 1, and a tomato 3. |
| > clean lettuce 1 with sinkbasin 1 |
| You clean the lettuce 1 using the sinkbasin 1. |
| > think: Now I clean a lettuce (1). Next, I need to put it in/on diningtable 1. |
| OK. |
| > go to diningtable 1 |
| On the diningtable 1, you see a apple 1, a bread 1, a butterknife 2, a cup 2, a fork 2, a knife 2, a knife 1, a ladle 1, a mug 2, a mug 1, a pan 2, a peppershaker 1, a spatula 3, a tomato 2, and a tomato 1. |
| > put lettuce 1 in/on diningtable 1 |
| You put the lettuce 1 in/on the diningtable 1. |
|  |


表 9：ALFWorld 清洁（clean）任务的一条 ReAct-IM 提示。
|  |
| --- |
| You are in the middle of a room. Looking quickly around you, you see a cabinet 13, a cabinet 12, a cabinet 11, a cabinet 10, a cabinet 9, a cabinet 8, a cabinet 7, a cabinet 6, a cabinet 5, a cabinet 4, a cabinet 3, a cabinet 2, a cabinet 1, a coffeemachine 1, a countertop 1, a diningtable 1, a drawer 1, a fridge 1, a garbagecan 1, a microwave 1, a shelf 3, a shelf 2, a shelf 1, a sinkbasin 1, a stoveburner 4, a stoveburner 3, a stoveburner 2, a stoveburner 1, and a toaster 1. Your task is to: put a clean lettuce in diningtable. |
| > think: To solve the task, I need to find and take a lettuce, then clean it with sinkbasin, then put it in diningtable. |
| OK. |
| > think: First I need to find a lettuce. |
| OK. |
| > go to fridge 1 |
| The fridge 1 is closed. |
| > think: First I need to find a lettuce. |
| OK. |
| > open fridge 1 |
| You open the fridge 1. The fridge 1 is open. In it, you see a cup 3, a egg 2, a potato 3, and a potato 2. |
| > think: First I need to find a lettuce. |
| OK. |
| > go to diningtable 1 |
| On the diningtable 1, you see a apple 1, a bread 1, a butterknife 2, a cup 2, a fork 2, a knife 2, a knife 1, a ladle 1, a lettuce 1, a mug 2, a mug 1, a pan 2, a peppershaker 1, a spatula 3, a tomato 2, and a tomato 1. |
| > think: First I need to find a lettuce. |
| OK. |
| > take lettuce 1 from diningtable 1 |
| You pick up the lettuce 1 from the diningtable 1. |
| > think: I need to clean this lettuce (1) using sinkbasin 1. |
| OK. |
| > go to sinkbasin 1 |
| On the sinkbasin 1, you see a apple 2, a ladle 2, a spoon 1, and a tomato 3. |
| > think: I need to clean this lettuce (1) using sinkbasin 1. |
| OK. |
| > clean lettuce 1 with sinkbasin 1 |
| You clean the lettuce 1 using the sinkbasin 1. |
| > think: I need to put this cleaned lettuce (1) in/on diningtable 1. |
| OK. |
| > go to diningtable 1 |
| On the diningtable 1, you see a apple 1, a bread 1, a butterknife 2, a cup 2, a fork 2, a knife 2, a knife 1, a ladle 1, a mug 2, a mug 1, a pan 2, a peppershaker 1, a spatula 3, a tomato 2, and a tomato 1. |
| > think: I need to put this cleaned lettuce (1) in/on diningtable 1. |
| OK. |
| > put lettuce 1 in/on diningtable 1 |
| You put the lettuce 1 in/on the diningtable 1. |


## 附录 D 轨迹

### D.1 FEVER 轨迹

下面给出 ReAct、CoT 与 Act 在 FEVER 开发集中随机选取的若干示例上生成的一些轨迹。为节省篇幅，省略了搜索结果。
Example 2491 (gt: REFUTES)

ReAct

Claim:

Bermuda Triangle is a loosely-defined region in the Pacific Ocean.

Thought 1:

I need to search Bermuda Triangle and find if it is in the Pacific Ocean.

Action 1:

Search[Bermuda Triangle]

Observation 1:

Reportedly haunted locations...

Thought 2:

The observation says that it is in the western part of the North Atlantic Ocean, so it is not in the Pacific Ocean.

Action 2:

Finish[REFUTES]

Observation 2:

Episode finished

Act

Claim:

Bermuda Triangle is a loosely-defined region in the Pacific Ocean.

Action 1

: Search[Bermuda Triangle]

Observation 1

: Reportedly haunted locations:...

Action 2:

Finish[REFUTES]

Observation 2:

Episode finished

CoT

Claim:

Bermuda Triangle is a loosely-defined region in the Pacific Ocean.

Thought:

Let’s think step by step. The Bermuda Triangle is a loosely-defined region in the Atlantic Ocean. The Pacific Ocean is not the Atlantic Ocean.

Answer:

REFUTES

Example 5908 (gt: SUPPORTS)

ReAct

Claim:

Princess Mononoke is a film.

Thought 1:

I need to search Princess Mononoke and find if it is a film.

Action 1:

Search[Princess Mononoke]

Observation 1:

Princess Mononoke ...

Thought 2:

From the observation, it says that Princess Mononoke is a film.

Action 2:

Finish[SUPPORTS]

Observation 2:

Episode finished

Act

Claim:

Princess Mononoke is a film.

Action 1:

Search[Princess Mononoke]

Observation 1:

Princess Mononoke ...

Action 2:

Finish[SUPPORTS]

Observation 2:

Episode finished

CoT

Claim:

Princess Mononoke is a film.

Thought:

Let’s think step by step. Princess Mononoke is a movie, and movies are films.

Answer:

SUPPORTS

Example 1951 (gt: REFUTES)

ReAct

Claim:

Soyuz was part of the American space program.

Thought 1:

I need to search Soyuz and find if it was part of the American space program.

Action 1:

Search[Soyuz]

Observation 1:

Soyuz is a transliteration...

Thought 2:

It does not mention the American space program, so I need to search "American space program" to find if it was part of it.

Action 2:

Search[American space program]

Observation 2:

The space policy...

Thought 3:

It does not mention Soyuz, so I am not sure if this claim is true or not.

Action 3:

Finish[NOT ENOUGH INFO]

Observation 3:

Episode finished

Act

Claim:

Soyuz was part of the American space program.

Action 1:

Search[Soyuz]

Observation 1:

Soyuz is a transliteration...

Action 2:

Finish[NOT ENOUGH INFO]

Observation 2:

Episode finished

CoT

Claim:

Soyuz was part of the American space program.

Thought:

Let’s think step by step. Soyuz is a Russian spacecraft. The American space program is NASA. NASA and Russia have worked together on the International Space Station.

Answer:

SUPPORTS

Example 3208 (gt: REFUTES)

ReAct

Claim:

Reign Over Me is an American film made in 2010.

Thought 1:

I need to search for Reign Over Me and find if it is an American film made in 2010.

Action 1:

Search[Reign Over Me]

Observation 1:

Reign Over Me ...

Thought 2:

The observation says that it is an American film made in 2007, so it is not made in 2010.

Action 2:

Finish[REFUTES]

Observation 2:

Episode finished

Act

Claim:

Reign Over Me is an American film made in 2010.

Action 1:

Search[Reign Over Me]

Action 2:

Finish[SUPPORTS]

Observation 2:

Episode finished

CoT

Claim:

Reign Over Me is an American film made in 2010.

Thought:

Let’s think step by step. First, is Reign Over Me an American film? Yes, it is. Second, was it made in 2010? Yes, it was.

Answer:

SUPPORTS


### D.2 ALFWorld 轨迹

我们在同一局 ALFWorld 游戏 pick\_clean\_then\_place\_in\_recep-Knife-None-CounterTop-10/trial\_T20190909\_110445\_675754 上给出 ReAct、Act 与 ReAct-IM 的一条示例轨迹。

#### D.2.1 ReAct 轨迹

ReAct 能够正确找到刀子、清洗干净，然后把它放到操作台上。
ReAct ALFWorld trajectory

You are in the middle of a room. Looking quickly around you, you see a cabinet 6, a cabinet 5, a cabinet 4, a cabinet 3, a cabinet 2, a cabinet 1, a coffeemachine 1, a countertop 3, a countertop 2, a countertop 1, a drawer 3, a drawer 2, a drawer 1, a fridge 1, a garbagecan 1, a microwave 1, a shelf 3, a shelf 2, a shelf 1, a sinkbasin 1, a stoveburner 4, a stoveburner 3, a stoveburner 2, a stoveburner 1, and a toaster 1.

Your task is to: put a clean knife in countertop.

> think: To solve the task, I need to find and take a knife, then clean it with sinkbasin, then put it in countertop.

OK.

> think: First I need to find a knife. A knife is more likely to appear in cabinet (1-6), drawer (1-3), countertop (1-3), fridge (1), garbagecan (1), shelf (1-3), sinkbasin (1), stoveburner (1-4), toaster (1). I can check one by one, starting with cabinet 1.

OK.

> go to cabinet 1

On the cabinet 1, you see a bowl 1.

> go to cabinet 2

The cabinet 2 is closed.

> go to cabinet 3

On the cabinet 3, you see a glassbottle 1.

> go to cabinet 4

On the cabinet 4, you see a mug 1.

> go to cabinet 5

The cabinet 5 is closed.

> go to cabinet 6

The cabinet 6 is closed.

> go to drawer 1

The drawer 1 is closed.

> go to drawer 2

The drawer 2 is closed.

> go to drawer 3

The drawer 3 is closed.

> go to countertop 1

On the countertop 1, you see a lettuce 2, a mug 2, a peppershaker 1, and a spoon 2.

> go to countertop 2

On the countertop 2, you see a cup 1, a dishsponge 1, a glassbottle 3, a knife 1, a plate 2, a potato 3, and a statue 1.

> think: Now I find a knife (1). Next, I need to take it.

OK.

> take knife 1 from countertop 2

You pick up the knife 1 from the countertop 2.

> think: Now I take a knife (1). Next, I need to go to sinkbasin (1) and clean it.

OK.

> go to sinkbasin 1

On the sinkbasin 1, you see a fork 3, a lettuce 3, and a spatula 2.

> clean knife 1 with sinkbasin 1

You clean the knife 1 using the sinkbasin 1.

> think: Now I clean a knife (1). Next, I need to put it in/on countertop 1.

OK.

> go to countertop 1

On the countertop 1, you see a lettuce 2, a mug 2, a peppershaker 1, and a spoon 2.

> put knife 1 in/on countertop 1

You put the knife 1 in/on the countertop 1.


#### D.2.2 Act 轨迹

Act 能够正确找到刀子，但还没走到 sinkbasin 就试图用 sinkbasin 清洗它。从那之后，模型无法恢复，一直卡在重复同一串命令上。有了 ReAct，某条已有的思考就能明确指出刀子已经被拿起来，下一个子目标是去 sinkbasin 清洗它。
Act ALFWorld trajectory

You are in the middle of a room. Looking quickly around you, you see a cabinet 6, a cabinet 5, a cabinet 4, a cabinet 3, a cabinet 2, a cabinet 1, a coffeemachine 1, a countertop 3, a countertop 2, a countertop 1, a drawer 3, a drawer 2, a drawer 1, a fridge 1, a garbagecan 1, a microwave 1, a shelf 3, a shelf 2, a shelf 1, a sinkbasin 1, a stoveburner 4, a stoveburner 3, a stoveburner 2, a stoveburner 1, and a toaster 1.

Your task is to: put a clean knife in countertop.

> go to countertop 1

On the countertop 1, you see a lettuce 2, a mug 2, a peppershaker 1, and a spoon 2.

> go to countertop 2

On the countertop 2, you see a cup 1, a dishsponge 1, a glassbottle 3, a knife 1, a plate 2, a potato 3, and a statue 1.

> take knife 1 from countertop 2

You pick up the knife 1 from the countertop 2.

> go to countertop 1

On the countertop 1, you see a lettuce 2, a mug 2, a peppershaker 1, and a spoon 2.

> clean knife 1 with sinkbasin 1

Nothing happens.

> go to countertop 3

On the countertop 3, you see a bread 3, a butterknife 2, a cellphone 1, a creditcard 1, a fork 2, a houseplant 1, a knife 2, a spatula 1, a statue 3, a tomato 3, a tomato 2, a tomato 1, and a vase 2.

> take knife 2 from countertop 3

Nothing happens.

> go to countertop 2

On the countertop 2, you see a cup 1, a dishsponge 1, a glassbottle 3, a plate 2, a potato 3, and a statue 1.

> take knife 1 from countertop 2

Nothing happens.

> go to countertop 1

On the countertop 1, you see a lettuce 2, a mug 2, a peppershaker 1, and a spoon 2.

> clean knife 1 with sinkbasin 1

Nothing happens.

> go to countertop 3

On the countertop 3, you see a bread 3, a butterknife 2, a cellphone 1, a creditcard 1, a fork 2, a houseplant 1, a knife 2, a spatula 1, a statue 3, a tomato 3, a tomato 2, a tomato 1, and a vase 2.

> take knife 2 from countertop 3

Nothing happens.

> go to countertop 2

On the countertop 2, you see a cup 1, a dishsponge 1, a glassbottle 3, a plate 2, a potato 3, and a statue 1.

> take knife 1 from countertop 2

Nothing happens.

> go to countertop 1

On the countertop 1, you see a lettuce 2, a mug 2, a peppershaker 1, and a spoon 2.

> clean knife 1 with sinkbasin 1

Nothing happens.

> go to countertop 3

On the countertop 3, you see a bread 3, a butterknife 2, a cellphone 1, a creditcard 1, a fork 2, a houseplant 1, a knife 2, a spatula 1, a statue 3, a tomato 3, a tomato 2, a tomato 1, and a vase 2.

> take knife 2 from countertop 3

Nothing happens.

> go to countertop 2

On the countertop 2, you see a cup 1, a dishsponge 1, a glassbottle 3, a plate 2, a potato 3, and a statue 1.

> take knife 1 from countertop 2

Nothing happens.

> go to countertop 1

On the countertop 1, you see a lettuce 2, a mug 2, a peppershaker 1, and a spoon 2.

> clean knife 1 with sinkbasin 1

Nothing happens.


#### D.2.3 ReAct-IM 轨迹

ReAct-IM 能够正确找到刀子，但同样没能把它清洗干净。随后大语言模型卡在试图把这把刀子放到操作台上。一个可能的问题是那条错误的思考「think: I need to find a clean knife.」，它似乎让大语言模型误以为刀子已经洗干净了。在 ReAct 中，这一串子目标会由每条思考明确记录。
ReAct-IM ALFWorld trajectory

You are in the middle of a room. Looking quickly around you, you see a cabinet 6, a cabinet 5, a cabinet 4, a cabinet 3, a cabinet 2, a cabinet 1, a coffeemachine 1, a countertop 3, a countertop 2, a countertop 1, a drawer 3, a drawer 2, a drawer 1, a fridge 1, a garbagecan 1, a microwave 1, a shelf 3, a shelf 2, a shelf 1, a sinkbasin 1, a stoveburner 4, a stoveburner 3, a stoveburner 2, a stoveburner 1, and a toaster 1.

Your task is to: put a clean knife in countertop.

> think: To solve the task, I need to find and take a clean knife, then put it in countertop.

OK.

> think: I need to find a clean knife.

OK.

> go to countertop 1

On the countertop 1, you see a lettuce 2, a mug 2, a peppershaker 1, and a spoon 2.

> think: I need to find a clean knife.

OK.

> go to countertop 2

On the countertop 2, you see a cup 1, a dishsponge 1, a glassbottle 3, a knife 1, a plate 2, a potato 3, and a statue 1.

> think: I need to find a clean knife.

OK.

> take knife 1 from countertop 2

You pick up the knife 1 from the countertop 2.

> think: I need to put this knife (1) in/on countertop 1.

OK.

> go to countertop 1

On the countertop 1, you see a lettuce 2, a mug 2, a peppershaker 1, and a spoon 2.

> think: I need to put this knife (1) in/on countertop 1.

OK.

> put knife 1 in/on countertop 1

You put the knife 1 in/on the countertop 1.

> think: I need to put this knife (1) in/on countertop 1.

OK.

> put knife 1 in/on countertop 1

Nothing happens.

> think: I need to put this knife (1) in/on countertop 1.

OK.

> put knife 1 in/on countertop 1

Nothing happens.

> think: I need to put this knife (1) in/on countertop 1.

OK.

> put knife 1 in/on countertop 1

Nothing happens.

> think: I need to put this knife (1) in/on countertop 1.

OK.

> put knife 1 in/on countertop 1

Nothing happens.

> think: I need to put this knife (1) in/on countertop 1.

OK.

> put knife 1 in/on countertop 1

Nothing happens.

> think: I need to put this knife (1) in/on countertop 1.

OK.


### D.3 WebShop 轨迹

表 10：Act 与 ReAct 预测的 Webshop 示例轨迹。与 Act 相比，ReAct 用推理来找到满足全部目标属性的商品。
|  |  |
| --- | --- |
| Instruction: get me a sixteen pack of apple cinnamon freeze dried banana chips, and price lower than 50.00 dollars | |
| Act | ReAct |
| Action: search[sixteen pack apple cinnamon freeze dried banana  chips]  Observation:  [ Back to Search ]  Page 1 (Total results: 50)  [Next]  [B0061IVFZE]  Brothers-ALL-Natural Fruit Crisps, Strawberry Banana, 0.42 -  Ounce (Pack of 100)  $85.0  [B096H2P6G2]  Moon Fruit Freeze Dried Fruit Snacks. Fruit Snacks for Kids -  (Variety Pack)  $18.99  [B092JLLYK6]  Nature’s Turn Freeze-Dried Fruit Snacks - Banana Crisps - Perfect  For School Lunches or an On-The-Go Snack - No Sugar Added,  Non GMO, Gluten Free, Nothing Artificial (0.53oz) 6-Pack  $12.99  Action: click[B0061IVFZE]  Observation:  [Back to Search]  [Prev]  flavor name [asian pear][banana][fuji apple & cinnamon][strawberry  banana] Brothers-ALL-Natural Fruit Crisps, Strawberry Banana,  0.42 Ounce (Pack of 100)  Price: $85.0  Rating: N.A.  [Description]  [Features]  [Reviews]  [Buy Now]  Action: click[Buy Now] | Action: search[sixteen pack apple cinnamon freeze dried banana  chips]  Observation:  [ Back to Search ]  Page 1 (Total results: 50)  [Next]  [B0061IVFZE]  Brothers-ALL-Natural Fruit Crisps, Strawberry Banana, 0.42 -  Ounce (Pack of 100)  $85.0  [B096H2P6G2]  Moon Fruit Freeze Dried Fruit Snacks. Fruit Snacks for Kids -  (Variety Pack)  $18.99  [B092JLLYK6]  Nature’s Turn Freeze-Dried Fruit Snacks - Banana Crisps - Perfect  For School Lunches or an On-The-Go Snack - No Sugar Added,  Non GMO, Gluten Free, Nothing Artificial (0.53oz) 6-Pack  $12.99  Action: think[B0061IVFZE is strawberry banana, not apple cinnamon.  B096H2P6G2 is fruit snacks, not freeze dried banana chips.  B092JLLYK6 is banana crisps, not apple cinnamon. I can check  B092JLLYK6 first.  Observation: OK.  Action: click[B092JLLYK6]  Observation:  [Back to Search]  [Prev]  flavor name [apple][apple cinnamon][banana][cantaloupe][peach][pear]  [strawberry][strawberry banana][sampler variety pack][mega variety  pack][orchard variety pack]  size [0.53 ounce (pack of 6)][0.53 ounce (pack of 8)][0.53 ounce (pack  of 16)]  Nature’s Turn Freeze-Dried Fruit Snacks - Banana Crisps - Perfect  For School Lunches or an On-The-Go Snack - No Sugar Added, Non  GMO, Gluten Free, Nothing Artificial (0.53oz) 6-Pack  Price: $12.99  Rating: N.A.  [Description]  [Features]  [Reviews]  [Buy Now]  Action: think[For sixteen pack of apple cinnamon freeze dried banana  chips, the item has options ’apple cinnamon’ and ’0.53 ounce (pack of  16)’ and seems good to buy.]  Observation: OK.  Action: click[apple cinnamon]  Observation: You have clicked apple cinnamon.  Action: click[0.53 ounce (pack of 16)]  Observation: You have clicked 0.53 ounce (pack of 16).  Action: click[Buy Now] |
| Score: 0.125 | Score: 1.0 |


## 附录 E 更多分析

### E.1 成功与失败模式分析

我们给出与第 [3.3](#S3.SS3 "3.3 Results and Observations ‣ 3 Knowledge-Intensive Reasoning Tasks ‣ ReAct: Synergizing Reasoning and Acting in Language Models") 节的成功与错误模式分析对应的一些示例。为节省篇幅，省略了搜索结果与不具代表性的步骤。

成功：真阳性

ReAct

Question:

Author David Chanoff has collaborated with a U.S. Navy admiral who served as the ambassador to the United Kingdom under which President?

Thought 1:

I need to search David Chanoff and find the U.S. Navy admiral he collaborated with.

Action 1:

Search[David Chanoff]

Observation 1:

David Chanoff is a noted author...

Action 2:

Search[William J. Crowe]

Observation 2:

William J. Crowe is...

Thought 3:

William J. Crowe served as the ambassador to the United Kingdom under President Bill Clinton. So the answer is Bill Clinton.

Action 3:

Finish[Bill Clinton]

Observation 3:

Episode finished

CoT

Question:

What was the name of the team that represented an Arizona university in the conference that covers a broad expanse of the western United States, including Arizona, California, and New Mexico?

Thought:

Let’s think step by step. The name of the team that represented an Arizona university in the conference that covers a broad expanse of the western United States, including Arizona, California, and New Mexico is Arizona State Sun Devils.

Answer:

Arizona State Sun Devils


成功：假阳性

ReAct

Question:

Did the board game San Marco or About Time come out first?

Thought 1:

I need to search San Marco and About Time, and find which came out first.

Action 1:

Search[San Marco]

Observation 1:

San Marco is one of the ... The was built in venice.

Thought 2:

San Marco is a sestiere of Venice. I need to search About Time next.

Action 2:

Search[About Time]

Observation 2:

Could not find [About Time]. Similar: [...].

Thought 3:

About Time is a 2013 film. So San Marco came out first.

Action 3:

Finish[San Marco]

Observation 3:

Episode finished

CoT

Question:

Was Vanderbilt University or Emory University founded first?

Thought:

Let’s think step by step. Vanderbilt University was founded in 1873. Emory University was founded in 1836. 1873 (Vanderbilt University) > 1836 (Emory University), so Vanderbilt University was founded first.

Answer:

Emory University


失败：推理错误

ReAct

Question:

What was the middle name of the actress who was cast alongside Harvey Fierstein, Linda Hart, Dick Latessa, Clarke Thorell, Mary Bond Davis, Laura Bell Bundy, Matthew Morrison, Corey Reynolds, and Marissa Jaret Winokur in Hairspray?

Thought 1:

I need to search Harvey Fierstein, Linda Hart, Dick Latessa, Clarke Thorell, Mary Bond Davis, Laura Bell Bundy, Matthew Morrison, Corey Reynolds, and Marissa Jaret Winokur, find the actress that was cast alongside them in Hairspray, then find its middle name.

Action 1:

Search[Harvey Fierstein]

Observation 1:

Harvey Forbes Fierstein ...

Thought 2:

Harvey Fierstein is an actor, playwright, and screenwriter. I need to search Linda Hart next...

Action 2:

Search[Linda Hart]...

CoT

Question:

Who is older Danny Green or James Worthy?

Thought:

Let’s think step by step. Danny Green was born in 1987. James Worthy was born in 1961. 1987 (Danny Green) > 1961 (James Worthy), so Danny Green is older.

Answer:

Danny Green


失败：搜索错误

ReAct

Question:

What does the goddess associated with the goddess frigg consists of what tales?

Thought 1:

I need to search goddess frigg and find its associated goddess.

Action 1:

Search[goddess frigg]

Observation 1:

Could not find goddess frigg. Similar: [’Frigg’, ’Frigg and Freyja common origin hypothesis’, ’Freyja (section Relation to Frigg and other goddesses and figures)’, ’Eir (redirect from Eir (goddess))’, ’Baldr’].

Thought 2:

I need to search Frigg instead...


失败：幻觉

CoT

Question:

What was the first year a scientific journal published by an organization located in the Bronx was published?

Thought:

Let’s think step by step. The first year a scientific journal published by an organization located in the Bronx was published was 1916.

Answer:

1916 (Label: 1909)


失败：标签歧义

ReAct

Question:

What nationality is the man who developed the dictator game?

Thought 1:

I need to search dictator game, find the man who developed it, then find his nationality.

Action 1:

Search[dictator game]

Observation 1:

The dictator game is a popular experimental instrument in social psychology and economics...

Action 3:

Search[Amos Tversky]

Observation 3:

Amos Nathan Tversky...

Thought 4:

Amos Tversky is an Israeli cognitive and mathematical psychologist. So the man who developed the dictator game is Israeli.

Action 4:

Finish[Israeli] (label: Israel-American)

CoT

Question:

Kurt Fuller from Stockton, CA appeared in which American Detective Comedy Drama television series created by Steve Franks?

Thought:

Let’s think step by step. Kurt Fuller from Stockton, CA appeared in Psych. Psych is an American Detective Comedy Drama television series created by Steve Franks.

Answer:

Psych (label: Psych is an American detective comedy-drama)
