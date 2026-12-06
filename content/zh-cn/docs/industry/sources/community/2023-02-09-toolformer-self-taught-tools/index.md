---
title: "Toolformer：语言模型可以自学使用工具"
linkTitle: "Toolformer 论文"
date: 2023-02-09
originalTitle: "Toolformer: Language Models Can Teach Themselves to Use Tools"
sourceUrl: "https://arxiv.org/abs/2302.04761"
altUrls: ["https://ar5iv.labs.arxiv.org/html/2302.04761"]
author: "Timo Schick 等"
publisher: "arXiv（Meta AI Research）"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-06
dateNote: "arXiv v1 提交于 2023-02-09，仅此一版"
tags: [概念与演进, 模型, 连接器]
products: []
---

{{< source-info >}}

**收录说明**：用户 2026-12-06 决定为「概念与演进」主题（第三阶段总览篇的前置任务）收录；旧仓库 learning-ai-agent 总览篇的演进与定义部分引用过此文。取自 ar5iv（arXiv 官方实验室的 HTML 渲染，v1），删去 ar5iv 页面导航与页脚。ar5iv 渲染版没有插图，图注与表格保留；公式按渲染出的文本保存。作者来自 Meta AI Research，论文与跟踪产品无关，按研究者论文放 community，`products` 留空。

**内容摘要**：论文提出 Toolformer，一个通过自监督方式学会调用外部工具的语言模型，每个 API 只需少量人工示例。做法是先让模型在语言建模数据（CCNet 子集）上采样 API 调用，执行后只保留能降低后续 token 损失的调用，再用这些调用微调模型本身。模型基于 6.7B 参数的 GPT-J，接入问答系统、Wikipedia 搜索、计算器、翻译系统和日历五种工具；在零样本设置下，Toolformer 在 LAMA、数学（ASDiv 40.4、SVAMP 29.4、MAWPS 44.0）和问答任务上明显优于同规模基线，数学任务上超过 GPT-3（175B），问答任务上仍落后于 GPT-3，困惑度（perplexity）未因此变差。规模实验显示工具使用能力在约 775M 参数时才出现。论文列出的局限包括：不能链式使用工具、不能交互式使用工具（如多轮改写搜索词）、对输入措辞敏感、样本效率低（处理超过一百万篇文档只得到几千条有用的计算器调用）、不考虑调用成本。

**保留理由**：「模型自己决定何时、用什么参数调用哪个工具」这一工具调用（tool use）思路的早期出处，时间为 2023 年 2 月。其中对链式与交互式调用的局限说明，可与后来的 Agent 工具循环对照。

---

Timo Schick
所属机构：Meta AI Research、Universitat Pompeu Fabra

Jane Dwivedi-Yu
所属机构：Meta AI Research、Universitat Pompeu Fabra

Roberto Dessì†
所属机构：Meta AI Research、Universitat Pompeu Fabra

Roberta Raileanu
所属机构：Meta AI Research、Universitat Pompeu Fabra

Maria Lomeli
所属机构：Meta AI Research、Universitat Pompeu Fabra

Luke Zettlemoyer
所属机构：Meta AI Research、Universitat Pompeu Fabra

Nicola Cancedda
所属机构：Meta AI Research、Universitat Pompeu Fabra

Thomas Scialom
所属机构：Meta AI Research、Universitat Pompeu Fabra

###### 摘要

语言模型（language models，LMs）展现出卓越的能力，仅凭几个示例或文本指令就能解决新任务，尤其是在规模较大时。但它们也存在一个悖论：在算术或事实查找等基础功能上举步维艰，而在这些方面，简单得多、规模小得多的模型却表现出色。在本文中，我们展示了语言模型可以通过简单的 API 自学*使用外部工具*，从而兼得两方面的好处。我们引入 *Toolformer*，一个经过训练的模型，它能决定调用哪些 API、何时调用、传入什么参数，以及如何把结果最好地融入未来的 token 预测。这一切以自监督（self-supervised）的方式完成，每个 API 只需要少量演示。
我们接入了一系列工具，包括计算器、问答系统、搜索引擎、翻译系统和日历。
Toolformer 在多种下游任务上大幅提升了零样本（zero-shot）表现，常常能与大得多的模型竞争，同时没有牺牲其核心的语言建模能力。

## 1 引言

大语言模型在多种自然语言处理任务上取得了令人印象深刻的零样本和少样本结果（Brown 等，[2020](#bib.bib7)；Chowdhery 等，[2022](#bib.bib8)等），并展现出若干涌现能力（Wei 等，[2022](#bib.bib51)）。然而，所有这些模型都有一些固有的局限，即使进一步扩大规模也至多只能部分解决。这些局限包括无法获取近期事件的最新信息（Komeili 等，[2022](#bib.bib26)）以及由此产生的编造事实的倾向（Maynez 等，[2020](#bib.bib32)；Ji 等，[2022](#bib.bib20)）、难以理解低资源语言（Lin 等，[2021](#bib.bib31)）、缺乏进行精确计算的数学能力（Patel 等，[2021](#bib.bib38)），以及对时间流逝缺乏感知（Dhingra 等，[2022](#bib.bib12)）。

图 1：Toolformer 的示例预测。模型自主决定调用不同的 API（从上到下：问答系统、计算器、机器翻译系统和 Wikipedia 搜索引擎），以获取有助于补全一段文本的信息。

图 2：我们方法的关键步骤，以*问答*工具为例说明：给定输入文本 **x**，我们首先采样一个位置 i 以及相应的 API 调用候选 cᵢ¹, cᵢ², …, cᵢᵏ。接着执行这些 API 调用，过滤掉所有不能降低后续 token 损失 Lᵢ 的调用。所有保留下来的 API 调用与原始文本交错排列，得到新的文本 **x**∗。

克服当今语言模型这些局限的一个简单办法，是赋予它们*使用外部工具*的能力，例如搜索引擎、计算器或日历。
然而，现有方法要么依赖大量人工标注（Komeili 等，[2022](#bib.bib26)；Thoppilan 等，[2022](#bib.bib48)），要么把工具使用限制在特定任务的场景中（例如 Gao 等，[2022](#bib.bib14)；Parisi 等，[2022](#bib.bib37)），阻碍了工具使用在语言模型中的更广泛应用。
因此，我们提出 *Toolformer*，一个以新颖方式学习使用工具的模型，它满足以下期望：

- 工具的使用应以自监督的方式学习，不需要大量*人工标注*。这不仅是因为这类标注成本高昂，还因为人类认为有用的东西可能与模型认为有用的不同。
- 语言模型不应丧失任何*通用性*，应能自行决定*何时*以及*如何*使用哪种工具。与现有方法相比，这使得工具的使用更加全面，不与特定任务绑定。

我们实现这些目标的方法，基于近期的一种思路：用具有*上下文学习（in-context learning）*能力的大语言模型（Brown 等，[2020](#bib.bib7)）从零开始生成整个数据集（Schick 和 Schütze，[2021b](#bib.bib46)；Honovich 等，[2022](#bib.bib17)；Wang 等，[2022](#bib.bib50)）：给定少量人工编写的 API 使用示例，我们让语言模型为一个庞大的语言建模数据集标注潜在的 API 调用。接着，我们用一个自监督的损失来判断这些 API 调用中哪些确实有助于模型预测未来的 token。最后，我们用模型认为有用的 API 调用对语言模型本身进行微调。如图 [1](#S1.F1 "Figure 1 ‣ 1 Introduction ‣ Toolformer: Language Models Can Teach Themselves to Use Tools") 所示，通过这种简单的方法，语言模型可以学会控制多种工具，并自行选择何时以何种方式使用哪种工具。

由于我们的方法与所用的数据集无关，我们可以把它应用于当初用于预训练模型的同一个数据集。这保证了模型不会丧失通用性和语言建模能力。我们在多种不同的下游任务上进行了实验，证明在学会使用工具之后，基于预训练的 GPT-J 模型（Wang 和 Komatsuzaki，[2021](#bib.bib49)）、拥有 6.7B 参数的 Toolformer 取得了强得多的零样本结果，在多项任务上明显优于大得多的 GPT-3 模型（Brown 等，[2020](#bib.bib7)）和若干其他基线。

## 2 方法

我们的目标是让语言模型 M 能够通过 API 调用来使用不同的工具。我们要求每个 API 的输入和输出都能表示为文本序列。
这样就可以用特殊 token 来标记每次调用的开始和结束，把 API 调用无缝插入任何给定的文本中。

我们把每次 API 调用表示为一个元组 c = (a_c, i_c)，其中 a_c 是 API 的名称，i_c 是相应的输入。给定一个 API 调用 c 及其相应的结果 r，我们把 API 调用的线性化序列（分别不含结果和含结果）记为：

|  |  |
| --- | --- |
| e(c) | = <API> a_c(i_c) </API> |
| e(c, r) | = <API> a_c(i_c) → r </API> |

其中“<API>”“</API>”和“→”是特殊 token。¹
¹ 实际做法中，我们使用 token 序列“[”“]”和“->”分别表示“<API>”“</API>”和“→”。这样，我们的方法无需修改现有语言模型的词表即可工作。出于可读性的考虑，本节中我们仍称它们为“<API>”“</API>”和“→”。一些插入文本序列中的线性化 API 调用示例见图 [1](#S1.F1 "Figure 1 ‣ 1 Introduction ‣ Toolformer: Language Models Can Teach Themselves to Use Tools")。

给定一个纯文本数据集 C = {**x**¹, …, **x**^|C|}，我们首先把这个数据集转换为一个增广了 API 调用的数据集 C∗。这一过程分三步完成，如图 [2](#S1.F2 "Figure 2 ‣ 1 Introduction ‣ Toolformer: Language Models Can Teach Themselves to Use Tools") 所示：首先，我们利用 M 的上下文学习能力采样大量潜在的 API 调用。接着执行这些 API 调用，最后检查得到的响应是否有助于预测未来的 token；这被用作过滤标准。过滤之后，我们合并不同工具的 API 调用，得到增广数据集 C∗，并用这个数据集对 M 本身进行微调。下面更详细地描述每一步。

##### 采样 API 调用

对于每个 API，我们编写一个提示 P(**x**)，鼓励语言模型为一个示例 **x** = x₁, …, xₙ 标注 API 调用。图 [3](#S2.F3 "Figure 3 ‣ Sampling API Calls ‣ 2 Approach ‣ Toolformer: Language Models Can Teach Themselves to Use Tools") 展示了这样一个用于问答工具的提示示例；所有使用的提示见附录 [A.2](#A1.SS2 "A.2 Prompts ‣ Appendix A API Details ‣ Toolformer: Language Models Can Teach Themselves to Use Tools")。设 p_M(zₙ₊₁ | z₁, …, zₙ) 为 M 给 token zₙ₊₁ 作为序列 z₁, …, zₙ 的续写所赋予的概率。我们首先通过计算每个位置 i ∈ {1, …, n} 的概率

pᵢ = p_M(<API> | P(**x**), x₁:ᵢ₋₁)

即 M 赋予在位置 i 开始一次 API 调用的概率，来采样最多 k 个进行 API 调用的候选*位置*。
给定一个采样阈值 τ_s，我们保留所有满足 pᵢ > τ_s 的位置 I = {i | pᵢ > τ_s}；如果这样的位置超过 k 个，我们只保留概率最高的 k 个。

对于每个位置 i ∈ I，我们接着通过对 M 进行采样，得到最多 m 个 API 调用 cᵢ¹, …, cᵢᵐ，采样时以前缀 [P(**x**), x₁, …, xᵢ₋₁, <API>] 为条件，并以 </API> 作为序列结束 token。²
² 我们丢弃所有 M 没有生成 </API> token 的示例。

图 3：一个用于生成问答工具 API 调用的示例提示 P(**x**）。

##### 执行 API 调用

下一步，我们执行 M 生成的所有 API 调用，以得到相应的结果。具体如何执行完全取决于 API 本身——例如，可能涉及调用另一个神经网络、执行一个 Python 脚本，或使用检索系统在大规模语料上进行搜索。每个 API 调用 cᵢ 的响应都必须是一个单一的文本序列 rᵢ。

##### 过滤 API 调用

设 i 为 API 调用 cᵢ 在序列 **x** = x₁, …, xₙ 中的位置，rᵢ 为来自 API 的响应。再给定一个*权重*序列 (wᵢ | i ∈ ℕ)，设

Lᵢ(**z**) = -Σ_{j=i}^{n} w_{j-i} · log p_M(xⱼ | **z**, x₁:ⱼ₋₁)

为 M 在以 **z** 为前缀的条件下，对 token xᵢ, …, xₙ 的加权交叉熵损失。
我们比较这个损失的两种实例化：

|  |  |
| --- | --- |
| Lᵢ⁺ | = Lᵢ(e(cᵢ, rᵢ)) |
| Lᵢ⁻ | = min(Lᵢ(ε), Lᵢ(e(cᵢ, ε))) |

其中 ε 表示空序列。前者是当 API 调用及其结果作为前缀提供给 M 时，对所有 token xᵢ, …, xₙ 的加权损失；³
³ 我们把 e(cᵢ, rᵢ) 作为前缀提供，而不是把它插入位置 i，因为 M 尚未在任何包含 API 调用的示例上微调过，所以把它插在 **x** 中间会打断文本流，与预训练语料中的模式不一致，从而损害困惑度（perplexity）。后者是以下两种情况所得损失的最小值：(i) 完全不做 API 调用，(ii) 做了一次 API 调用，但没有提供其响应。直观地说，如果向 M 同时提供这次调用的输入*和*输出，能让模型更容易预测未来的 token，相比完全不接收 API 调用或只接收其输入，那么这次 API 调用就是有帮助的。给定一个过滤阈值 τ_f，我们因此只保留满足以下条件的 API 调用：

Lᵢ⁻ − Lᵢ⁺ ≥ τ_f

也就是说，与不做任何 API 调用或没有从中得到结果相比，加入 API 调用及其结果使损失*降低*至少 τ_f。

##### 模型微调

在为所有 API 采样并过滤调用之后，我们最后合并保留下来的 API 调用，并把它们与原始输入交错排列。也就是说，对于一个输入文本 **x** = x₁, …, xₙ，以及在位置 i 处相应的 API 调用和结果 (cᵢ, rᵢ)，我们构造新的序列 **x**∗ = x₁:ᵢ₋₁, e(cᵢ, rᵢ), xᵢ:ₙ；对于包含多次 API 调用的文本，我们以类似方式处理。对所有 **x** ∈ C 这样做，就得到增广了 API 调用的新数据集 C∗。我们用这个新数据集对 M 进行微调，使用标准的语言建模目标。关键在于，除了插入的 API 调用之外，增广数据集 C∗ 包含的文本与 C（原始数据集）完全相同。因此，在 C∗ 上微调 M，等同于让它接触与在 C 上微调相同的内容。而且，由于 API 调用恰好被插入那些位置、使用那些输入——在这些位置和输入上，它们能帮助 M 预测未来的 token——在 C∗ 上微调使语言模型能够纯粹基于自身的反馈，决定何时以及如何使用哪种工具。

##### 推理

在用我们的方法微调之后，用 M 生成文本时，我们进行常规解码，直到 M 生成“→”token，这表示它接下来期待一次 API 调用的响应。此时，我们中断解码过程，调用相应的 API 获取响应，然后在插入响应和 </API> token 之后继续解码过程。

## 3 工具

我们探索了多种工具，以解决常规语言模型的不同不足。我们对这些工具施加的唯一约束是：(i) 它们的输入和输出都能表示为文本序列，(ii) 我们能获得少量展示其预期用途的演示。具体而言，我们探索了以下五种工具：问答系统、Wikipedia 搜索引擎、计算器、日历和机器翻译系统。表 [1](#S3.T1 "Table 1 ‣ 3 Tools ‣ Toolformer: Language Models Can Teach Themselves to Use Tools") 展示了每种工具相关 API 的一些潜在调用与返回字符串示例。下面简要讨论所有工具；更多细节见附录 [A](#A1 "Appendix A API Details ‣ Toolformer: Language Models Can Teach Themselves to Use Tools")。

| API 名称 | 示例输入 | 示例输出 |
| --- | --- | --- |
| Question Answering | Where was the Knights of Columbus founded? | New Haven, Connecticut |
| Wikipedia Search | Fishing Reel Types | Spin fishing > Spin fishing is distinguished between fly fishing and bait cast fishing by the type of rod and reel used. There are two types of reels used when spin fishing, the open faced reel and the closed faced reel. |
| Calculator | 27 + 4 * 2 | 35 |
| Calendar | ε | Today is Monday, January 30, 2023. |
| Machine Translation | sûreté nucléaire | nuclear safety |

表 1：所有使用的 API 的输入与输出示例。

##### 问答

我们的第一个工具是基于另一个语言模型的问答系统，可以回答简单的事实性问题。具体而言，我们使用 *Atlas*（Izacard 等，[2022](#bib.bib19)），一个在 Natural Questions（Kwiatkowski 等，[2019](#bib.bib28)）上微调过的检索增强语言模型。

##### 计算器

作为第二个工具，我们使用一个可以进行简单数值计算的计算器；我们只支持四则基本运算。结果总是四舍五入到小数点后两位。

##### Wikipedia 搜索

我们的第三个工具是搜索引擎，给定一个搜索词，返回 Wikipedia 的简短文本片段。与我们的问答工具相比，这种搜索让模型能获得关于某个主题更全面的信息，但需要它自行提取相关部分。作为搜索引擎，我们使用一个 BM25 检索器（Robertson 等，[1995](#bib.bib43)；Baeza-Yates 等，[1999](#bib.bib3)），它索引了来自 KILT（Petroni 等，[2021](#bib.bib39)）的 Wikipedia 转储。

##### 机器翻译系统

我们的第四个工具是基于语言模型的机器翻译系统，可以把任何语言的短语翻译成英文。更具体地说，我们使用 600M 参数的 NLLB（Costa-jussà 等，[2022](#bib.bib10)）作为多语言机器翻译模型，它支持 200 种语言（包括低资源语言）。源语言用 fastText 分类器（Joulin 等，[2016](#bib.bib23)）自动检测，目标语言始终设为英文。

##### 日历

我们的最后一个工具是日历 API，查询时返回当前日期，不需要任何输入。这为需要一定时间感知的预测提供了时间上下文。

## 4 实验

我们研究我们的方法是否能让模型在没有任何进一步监督的情况下使用工具，并自行决定何时以及如何调用现有的工具。为此，我们选择了多种下游任务，假设其中至少有一种被考虑的工具是有用的，并在零样本设置下评估性能（第 [4.2](#S4.SS2 "4.2 Downstream Tasks ‣ 4 Experiments ‣ Toolformer: Language Models Can Teach Themselves to Use Tools") 节）。除此之外，我们还确保我们的方法不会损害模型核心的语言建模能力；我们通过观察两个语言建模数据集上的困惑度来验证这一点（第 [4.3](#S4.SS3 "4.3 Language Modeling ‣ 4 Experiments ‣ Toolformer: Language Models Can Teach Themselves to Use Tools") 节）。最后，我们研究学习使用工具的能力如何随模型规模变化（第 [4.4](#S4.SS4 "4.4 Scaling Laws ‣ 4 Experiments ‣ Toolformer: Language Models Can Teach Themselves to Use Tools") 节）。

### 4.1 实验设置

##### 数据集生成

在所有实验中，我们使用 CCNet（Wenzek 等，[2020](#bib.bib52)）的一个子集作为语言建模数据集 C，并使用 GPT-J（Wang 和 Komatsuzaki，[2021](#bib.bib49)）作为语言模型 M。为了降低用 API 调用标注 C 的计算成本，我们针对某些 API 定义了启发式规则，以得到 C 的一个子集，在这个子集上 API 调用比在平均文本上更可能有帮助。例如，对于计算器工具，我们只考虑包含至少三个数字的文本。所用启发式规则的细节见附录 [A](#A1 "Appendix A API Details ‣ Toolformer: Language Models Can Teach Themselves to Use Tools")。为了从 C 得到 C∗，我们执行第 [2](#S2 "2 Approach ‣ Toolformer: Language Models Can Teach Themselves to Use Tools") 节描述的所有步骤，此外还过滤掉所有 API 调用在过滤步骤中被全部消除的示例。⁴
⁴ 这种过滤虽然改变了训练示例的分布，但我们假设剩余的示例与原始分布足够接近，因此 M 的语言建模能力不会受到影响。这一假设在第 [4.3](#S4.SS3 "4.3 Language Modeling ‣ 4 Experiments ‣ Toolformer: Language Models Can Teach Themselves to Use Tools") 节得到了经验验证。对于权重函数，我们使用

w_t = w̃_t / Σ_{s∈ℕ} w̃_s，其中 w̃_t = max(0, 1 − 0.2 · t)

以确保 API 调用发生在 API 提供的信息实际有助于模型的位置附近。阈值 τ_s 和 τ_f 针对每种工具单独选择，以保证有足够多的示例；细节见附录 [A](#A1 "Appendix A API Details ‣ Toolformer: Language Models Can Teach Themselves to Use Tools")。
表 [2](#S4.T2 "Table 2 ‣ Dataset Generation ‣ 4.1 Experimental Setup ‣ 4 Experiments ‣ Toolformer: Language Models Can Teach Themselves to Use Tools") 展示了我们最终增广了 API 调用的数据集的相关统计数据。

|  | 示例数 |  |  |
| --- | --- | --- | --- |
| API | τ_f = 0.5 | τ_f = 1.0 | τ_f = 2.0 |
| Question Answering | 51,987 | 18,526 | 5,135 |
| Wikipedia Search | 207,241 | 60,974 | 13,944 |
| Calculator | 3,680 | 994 | 138 |
| Calendar | 61,811 | 20,587 | 3,007 |
| Machine Translation | 3,156 | 1,034 | 229 |

表 2：C∗ 中带有 API 调用的示例数，按过滤阈值 τ_f 的不同取值列出。

##### 模型微调

我们在 C∗ 上微调 M，批量大小为 128，学习率为 1 · 10⁻⁵，训练前 10% 进行线性预热（linear warmup）。微调过程的细节见附录 [B](#A2 "Appendix B Toolformer Training ‣ Toolformer: Language Models Can Teach Themselves to Use Tools")。

##### 基线模型

在本节的其余部分，我们主要比较以下模型：

- GPT-J：未经任何微调的常规 GPT-J 模型。
- GPT-J + CC：GPT-J 在 C（我们不含任何 API 调用的 CCNet 子集）上微调得到。
- Toolformer：GPT-J 在 C∗（我们增广了 API 调用的 CCNet 子集）上微调得到。
- Toolformer（disabled）：与 Toolformer 相同的模型，但在解码时禁用 API 调用。⁵
  ⁵ 这是通过手动把 <API> token 的概率设为 0 来实现的。

对于大多数任务，我们还会与 OPT（66B）（Zhang 等，[2022](#bib.bib56)）和 GPT-3⁶（175B）（Brown 等，[2020](#bib.bib7)）比较，这两个模型分别比我们其他的基线模型大约 10 倍和 25 倍。
⁶ 我们使用未经指令微调的原始 davinci 变体。

### 4.2 下游任务

我们在多种下游任务上评估所有模型。在所有情况下，我们都考虑有提示的零样本设置——即用自然语言指示模型解决每个任务，但不提供任何上下文示例。这与此前关于工具使用的研究（例如 Gao 等，[2022](#bib.bib14)；Parisi 等，[2022](#bib.bib37)）形成对比，在那些研究中，模型会得到数据集特定的示例，说明如何用工具解决具体任务。我们选择更具挑战性的零样本设置，因为我们想知道 Toolformer 是否恰好在那些用户没有事先指定应如何使用哪些工具来解决特定问题的情况下也能工作。

我们使用标准的贪心解码，但对 Toolformer 做了一处修改：我们让模型不仅在 <API> 是最可能的 token 时才开始一次 API 调用，而是在它是 k 个最可能的 token 之一时就开始。对于 k = 1，这对应于常规的贪心解码；我们改用 k = 10，以提高模型使用其可访问 API 的倾向。同时，我们每个输入最多只做一次 API 调用（译注：原文此处缺动词，按 "allow" 理解），以确保模型不会陷入不断调用 API 而不产生任何实际输出的循环。这些修改的效果在第 [5](#S5 "5 Analysis ‣ Toolformer: Language Models Can Teach Themselves to Use Tools") 节探讨。

#### 4.2.1 LAMA

我们在 LAMA 基准（Petroni 等，[2019](#bib.bib40)）的 SQuAD、Google-RE 和 T-REx 子集上评估模型。对于每个子集，任务是用缺失的事实（例如日期或地点）补全一个简短的陈述。
由于 LAMA 最初是为评估*掩码*语言模型而设计的（例如 Devlin 等，[2019](#bib.bib11)），我们过滤掉掩码 token 不是最后一个 token 的示例，使剩余的示例可以按从左到右的方式处理。考虑到不同的 token 化方式，以及没有告知模型只需要一个词所带来的额外复杂性，我们采用比精确匹配稍宽松的评估标准，只检查正确的词是否在模型预测的前五个词之内。由于 LAMA 基于直接从 Wikipedia 获得的陈述，我们不让 Toolformer 使用 Wikipedia 搜索 API，以免给它不公平的优势。

所有模型的结果见表 [3](#S4.T3 "Table 3 ‣ 4.2.1 LAMA ‣ 4.2 Downstream Tasks ‣ 4 Experiments ‣ Toolformer: Language Models Can Teach Themselves to Use Tools")。所有不使用工具的 GPT-J 模型表现相似。关键在于，Toolformer 明显优于这些基线模型，分别比最好的基线高出 11.7、5.2 和 18.6 分。它也明显优于 OPT（66B）和 GPT-3（175B），尽管这两个模型大得多。这是因为模型在几乎所有情况下（98.1%）都自主决定向问答工具询问所需信息；只有极少数示例中，它使用了不同的工具（0.7%）或完全没有使用工具（1.2%）。

| 模型 | SQuAD | Google-RE | T-REx |
| --- | --- | --- | --- |
| GPT-J | 17.8 | 4.9 | 31.9 |
| GPT-J + CC | 19.2 | 5.6 | 33.2 |
| Toolformer (disabled) | 22.1 | 6.3 | 34.9 |
| Toolformer | 33.8 | 11.5 | 53.5 |
| OPT (66B) | 21.6 | 2.9 | 30.1 |
| GPT-3 (175B) | 26.8 | 7.0 | 39.8 |

表 3：LAMA 各子集的结果。Toolformer 在大多数示例中使用问答工具，明显优于所有同规模基线，并取得了与 GPT-3（175B）竞争的结果。

#### 4.2.2 数学数据集

我们在 ASDiv（Miao 等，[2020](#bib.bib35)）、SVAMP（Patel 等，[2021](#bib.bib38)）和 MAWPS 基准（Koncel-Kedziorski 等，[2016](#bib.bib27)）上测试数学推理能力。我们再次考虑到所有模型都在零样本设置下测试，采用了更宽松的评估标准：由于所需的输出总是一个数字，我们只检查模型预测的第一个数字。⁷
⁷ 例外情况是，如果模型的预测包含一个等式（例如“The correct answer is 5+3=8”），在这种情况下，我们把“=”号之后的第一个数字视为它的预测。

表 [4](#S4.T4 "Table 4 ‣ 4.2.2 Math Datasets ‣ 4.2 Downstream Tasks ‣ 4 Experiments ‣ Toolformer: Language Models Can Teach Themselves to Use Tools") 展示了所有基准的结果。GPT-J 和 GPT-J + CC 的表现大致相同，而即使在禁用 API 调用的情况下，Toolformer 也取得了更强的结果。我们推测这是因为模型在许多包含 API 调用及其结果的示例上进行了微调，提高了它自身的数学能力。尽管如此，允许模型进行 API 调用使所有任务的表现都翻了一倍多，也明显优于大得多的 OPT 和 GPT-3 模型。这是因为在所有基准中，模型在 97.9% 的示例中都决定向计算器工具求助。

| 模型 | ASDiv | SVAMP | MAWPS |
| --- | --- | --- | --- |
| GPT-J | 7.5 | 5.2 | 9.9 |
| GPT-J + CC | 9.6 | 5.0 | 9.3 |
| Toolformer (disabled) | 14.8 | 6.3 | 15.0 |
| Toolformer | 40.4 | 29.4 | 44.0 |
| OPT (66B) | 6.0 | 4.9 | 7.9 |
| GPT-3 (175B) | 14.0 | 10.0 | 19.8 |

表 4：多个需要数学推理的基准的结果。Toolformer 在大多数示例中使用计算器工具，明显优于 OPT（66B）和 GPT-3（175B）。

#### 4.2.3 问答

我们考察 Web Questions（Berant 等，[2013](#bib.bib4)）、Natural Questions（Kwiatkowski 等，[2019](#bib.bib28)）和 TriviaQA（Joshi 等，[2017](#bib.bib22)），即 Brown 等（[2020](#bib.bib7)）考虑的三个问答数据集。在评估时，我们检查模型预测的前 20 个词是否包含正确答案，而不是要求精确匹配。对于 Toolformer，我们禁用问答工具，因为这会让任务求解变得微不足道，尤其是考虑到其底层的问答系统是在 Natural Questions 上微调过的。

结果见表 [5](#S4.T5 "Table 5 ‣ 4.2.3 Question Answering ‣ 4.2 Downstream Tasks ‣ 4 Experiments ‣ Toolformer: Language Models Can Teach Themselves to Use Tools")。Toolformer 再次明显优于所有其他基于 GPT-J 的模型，这次主要依赖 Wikipedia 搜索 API（99.3%）来查找相关信息。然而，Toolformer 仍然落后于大得多的 GPT-3（175B）模型。这可能既是因为我们搜索引擎的简单性（在许多情况下，它返回的结果与给定查询明显不匹配），也是因为 Toolformer 无法与它*交互*，例如在结果没有帮助时改写查询，或浏览多个靠前的结果。我们认为，增加这一功能是未来工作的一个令人兴奋的方向。

| 模型 | WebQS | NQ | TriviaQA |
| --- | --- | --- | --- |
| GPT-J | 18.5 | 12.8 | 43.9 |
| GPT-J + CC | 18.4 | 12.2 | 45.6 |
| Toolformer (disabled) | 18.9 | 12.6 | 46.7 |
| Toolformer | 26.3 | 17.7 | 48.8 |
| OPT (66B) | 18.6 | 11.4 | 45.7 |
| GPT-3 (175B) | 29.0 | 22.6 | 65.9 |

表 5：多个问答数据集的结果。Toolformer 在大多数示例中使用 Wikipedia 搜索工具，明显优于同规模的基线，但不及 GPT-3（175B）。

#### 4.2.4 多语言问答

我们在 MLQA（Lewis 等，[2019](#bib.bib30)）上评估 Toolformer 和所有基线模型，这是一个多语言问答基准。每个问题的上下文段落用英文提供，而问题可能是阿拉伯语、德语、西班牙语、印地语、越南语或简体中文。为了完成任务，模型需要同时理解段落和问题，因此把问题翻译成英文可能对它有帮助。我们的评估指标是，模型生成的内容（限制在 10 个词以内）包含正确答案的百分比。

结果见表 [6](#S4.T6 "Table 6 ‣ 4.2.4 Multilingual Question Answering ‣ 4.2 Downstream Tasks ‣ 4 Experiments ‣ Toolformer: Language Models Can Teach Themselves to Use Tools")。使用 API 调用始终提高了 Toolformer 在所有语言上的表现，表明它已经学会了使用机器翻译工具。根据语言不同，该工具在 63.8% 到 94.9% 的示例中被使用；唯一的例外是印地语，机器翻译工具仅在 7.3% 的情况下被使用。然而，Toolformer 并没有始终优于原始的 GPT-J。这主要是因为对于某些语言，在 CCNet 上微调会降低性能；这可能是由于与 GPT-J 原始预训练数据相比存在分布偏移。

OPT 和 GPT-3 在所有语言上的表现都出乎意料地弱，主要是因为尽管被指示用英文作答，它们却未能提供英文答案。GPT-J 没有遇到这个问题的一个可能原因是，它接受过多语言数据的训练，比 OPT 和 GPT-3 都多，包括 EuroParl 语料（Koehn，[2005](#bib.bib25)；Gao 等，[2020](#bib.bib13)）。作为上限，我们还在 MLQA 的一个变体上评估了 GPT-J 和 GPT-3，在这个变体中，上下文和问题都用英文提供。在这个设置下，GPT-3 的表现优于所有其他模型，支持了我们的假设，即它在 MLQA 上的次优表现是由于该任务的多语言特性。

| 模型 | Es | De | Hi | Vi | Zh | Ar |
| --- | --- | --- | --- | --- | --- | --- |
| GPT-J | 15.2 | 16.5 | 1.3 | 8.2 | 18.2 | 8.2 |
| GPT-J + CC | 15.7 | 14.9 | 0.5 | 8.3 | 13.7 | 4.6 |
| Toolformer (disabled) | 19.8 | 11.9 | 1.2 | 10.1 | 15.0 | 3.1 |
| Toolformer | 20.6 | 13.5 | 1.4 | 10.6 | 16.8 | 3.7 |
| OPT (66B) | 0.3 | 0.1 | 1.1 | 0.2 | 0.7 | 0.1 |
| GPT-3 (175B) | 3.4 | 1.1 | 0.1 | 1.7 | 17.7 | 0.1 |
| GPT-J (All En) | 24.3 | 27.0 | 23.9 | 23.3 | 23.1 | 23.6 |
| GPT-3 (All En) | 24.7 | 27.2 | 26.1 | 24.9 | 23.6 | 24.0 |

表 6：MLQA 在西班牙语（Es）、德语（De）、印地语（Hi）、越南语（Vi）、中文（Zh）和阿拉伯语（Ar）上的结果。
使用机器翻译工具翻译问题在所有语言上都有帮助，但进一步在 CCNet 上预训练会降低性能；因此，Toolformer 并没有始终优于 GPT-J。最后两行对应于上下文和问题都用英文提供的模型。

#### 4.2.5 时间数据集

为了研究日历 API 的效用，我们在 TempLAMA（Dhingra 等，[2022](#bib.bib12)）和一个我们称之为 Dateset 的新数据集上评估所有模型。TempLAMA 是一个基于 Wikidata 构建的数据集，包含关于随时间变化的事实的完形填空查询（例如“Cristiano Ronaldo plays for ___”）以及 2010 年到 2020 年间每年的正确答案。Dateset 在附录 [D](#A4 "Appendix D Dateset ‣ Toolformer: Language Models Can Teach Themselves to Use Tools") 中描述，它也是通过一系列模板生成的，但用随机日期/时长组合填充（例如“What day of the week was it 30 days ago?”）。关键在于，回答这些问题需要知道当前日期。对于这两项任务，我们使用与原始 LAMA 数据集相同的评估方法。

表 [7](#S4.T7 "Table 7 ‣ 4.2.5 Temporal Datasets ‣ 4.2 Downstream Tasks ‣ 4. Experiments ‣ Toolformer: Language Models Can Teach Themselves to Use Tools") 中的结果表明，Toolformer 在 TempLAMA 和 Dateset 上都优于所有基线。然而，仔细检查后发现，TempLAMA 上的提升不能归因于日历工具——它仅在 0.2% 的示例中被使用——而主要是归因于 Toolformer 调用最多的 Wikipedia 搜索和问答工具。考虑到 TempLAMA 中的命名实体往往非常具体和罕见，即使只知道确切日期也帮不上什么忙，这一点是合理的。对于这个数据集，最佳行动方案——先查询日历 API 获取当前日期，再用这个日期查询问答系统——不仅被我们每个示例最多使用一次 API 调用的限制所禁止，而且对 Toolformer 来说也很难学会，因为它训练数据中的所有 API 调用都是独立采样的。

而对于 Dateset，Toolformer 相比其他模型的大幅提升则可以完全归功于日历工具，它在 54.8% 的示例中被使用。

| 模型 | TempLAMA | Dateset |
| --- | --- | --- |
| GPT-J | 13.7 | 3.9 |
| GPT-J + CC | 12.9 | 2.9 |
| Toolformer (disabled) | 12.7 | 5.9 |
| Toolformer | 16.3 | 27.3 |
| OPT (66B) | 14.5 | 1.3 |
| GPT-3 (175B) | 15.5 | 0.8 |

表 7：时间数据集的结果。Toolformer 优于所有基线，但在 TempLAMA 上没有使用日历工具。

### 4.3 语言建模

除了验证在多种下游任务上性能得到提升之外，我们还想确保 Toolformer 的语言建模性能不会因为用 API 调用进行微调而下降。为此，我们在两个语言建模数据集上评估模型：WikiText（Merity 等，[2017](#bib.bib34)）和从 CCNet（Wenzek 等，[2020](#bib.bib52)）中随机选取的 10,000 篇未用于训练的文档子集。不同模型的困惑度见表 [8](#S4.T8 "Table 8 ‣ 4.3 Language Modeling ‣ 4. Experiments ‣ Toolformer: Language Models Can Teach Themselves to Use Tools")。正如预期的那样，在 CCNet 上微调使模型在另一个不同的 CCNet 子集上表现略有提升，但在 WikiText 上表现略有下降，大概是因为 GPT-J 的原始预训练数据与 WikiText 更为相似，而不是与我们随机选取的 CCNet 子集。最重要的是，在 C∗（我们用 API 调用标注的数据集）上训练，与在 C 上训练相比，在推理时禁用 API 调用的情况下，并没有导致困惑度上升。⁸
⁸ 我们没有评估启用 API 调用时 Toolformer 的困惑度，因为计算 token x_t 在给定 x₁, …, x_{t-1} 的条件下的概率 p_M(x_t | x₁, …, x_{t-1}) 需要对模型在位置 t 可能进行的所有 API 调用求边际（marginalizing），这是不可行的。

| 模型 | WikiText | CCNet |
| --- | --- | --- |
| GPT-J | 9.9 | 10.6 |
| GPT-J + CC | 10.3 | 10.5 |
| Toolformer (disabled) | 10.3 | 10.5 |

表 8：不同模型在 WikiText 和我们的 CCNet 验证子集上的困惑度。在不使用 API 调用的语言建模中，加入 API 调用没有带来困惑度方面的代价。

### 4.4 规模定律

图 4：GPT-2 系列不同规模的模型与用我们的方法微调的 GPT-J 在 LAMA、数学基准和问答基准上的平均表现，分别给出使用和不使用 API 调用的情况。API 调用对最小的模型没有帮助，较大的模型则学会了很好地利用它们。即使对更大的模型，使用和不使用 API 调用的模型预测之间仍然存在很大差距。

我们研究随着语言模型规模的变化，向外部工具求助的能力如何影响性能。为此，我们不仅把方法应用于 GPT-J，还应用于 GPT-2 系列（Radford 等，[2019](#bib.bib41)）的四个较小模型，参数量分别为 124M、355M、775M 和 1.6B。我们只使用三种工具的子集：问答系统、计算器和 Wikipedia 搜索引擎。除此之外，我们遵循第 [4.1](#S4.SS1 "4.1 Experimental Setup ‣ 4 Experiments ‣ Toolformer: Language Models Can Teach Themselves to Use Tools") 节描述的实验设置。

图 [4](#S4.F4 "Figure 4 ‣ 4.4 Scaling Laws ‣ 4 Experiments ‣ Toolformer: Language Models Can Teach Themselves to Use Tools") 显示，利用所提供工具的能力只在约 775M 参数时才出现：较小的模型在使用工具和不使用工具时的表现相似。一个例外是主要用于问答基准的 Wikipedia 搜索引擎；我们推测这是因为这个 API 相对容易使用。
虽然模型在不使用 API 调用的情况下解决任务的能力随着规模增长而变好，但它们善用所提供 API 的能力也在同时提高。因此，即使对我们最大的模型，使用和不使用 API 调用的预测之间仍然存在很大差距。

## 5 分析

##### 解码策略

我们研究第 [4.2](#S4.SS2 "4.2 Downstream Tasks ‣ 4 Experiments ‣ Toolformer: Language Models Can Teach Themselves to Use Tools") 节引入的修改后解码策略的效果，在该策略中，我们不是总生成最可能的 token，而是在 <API> token 是 k 个最可能的 token 之一时就生成它。表 [9](#S5.T9 "Table 9 ‣ Decoding Strategy ‣ 5 Analysis ‣ Toolformer: Language Models Can Teach Themselves to Use Tools") 展示了在 LAMA 的 T-REx 子集和 WebQS 上，不同 k 值的表现。正如预期的那样，提高 k 会让模型在更多示例中进行 API 调用——在 k = 1（即常规贪心解码）时为 40.3% 和 8.5%，到 k = 10 时为 98.1% 和 100%。对于 T-REx，即使在贪心解码下，表现也已经有明显提升；而在 WebQS 上，模型只有在我们稍微提高 k 之后才开始进行大量 API 调用。有意思的是，在 k = 1 时，模型在某种程度上是校准的：它决定调用 API 的那些示例，恰好是它在不调用 API 时表现特别差的示例。这可以从以下事实看出：在它决定*不*调用 API 的示例上的表现（44.3 和 19.9）高于完全不调用 API 时的平均表现（34.9 和 18.9）。然而，对于更高的 k 值，这种校准就消失了。

|  | T-REx |  |  |  |  | WebQS |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| k | 全部 | AC | NC | % |  | 全部 | AC | NC | % |
| 0 | 34.9 | — | 34.9 | 0.0 |  | 18.9 | — | 18.9 | 0.0 |
| 1 | 47.8 | 53.0 | 44.3 | 40.3 |  | 19.3 | 17.1 | 19.9 | 8.5 |
| 3 | 52.9 | 58.0 | 29.0 | 82.8 |  | 26.3 | 26.5 | 6.6 | 99.3 |
| 10 | 53.5 | 54.0 | 22.5 | 98.1 |  | 26.3 | 26.4 | — | 100.0 |

表 9：Toolformer 在 LAMA 的 T-REx 子集和 WebQS 上，不同解码 k 值的结果。所示数字为总体表现（全部）、模型决定调用 API 的子集上的表现（AC）和其余所有示例上的表现（NC），以及模型决定调用 API 的示例所占百分比（%）。

（译注：ar5iv 渲染版表 9 的 WebQS 一列中，百分比数字与杂散数字粘连，如 "100.0""108.5""199.3"，此处按正文所述的 k = 1 时 8.5%、k = 10 时 100% 以及 k = 0 时无 API 调用，还原为 0.0、8.5、99.3。）

| 示例 | Lᵢ⁻ − Lᵢ⁺ | 是否有用 |
| --- | --- | --- |
| The Flodden Window (a war memorial dedicated to The Middleton Archers), in the Grade I-listed Church of St Leonard in Middleton is said to be the oldest war memorial in the United Kingdom. <API> WikiSearch(War memorial Flodden) → Battle of Flodden > Commemoration > The stained-glass Flodden Window in Middleton Parish Church […] was constructed by Sir Richard Assheton in memory of the Battle of Flodden and the archers from Middleton who fought in it. </API> Sir Richard Assheton of Middleton (who built St Leonard) was granted knighthood […] | 5.49 | ✓ |
| Note: The WL will be open on Friday, <API> Calendar() → Today is Thursday, March 9, 2017. </API> March 10, and Sunday, March 19 for regular hours. | 2.11 | ✓ |
| The Nile has an approximate length of <API> QA(What is the approximate length of the Nile?) → 6,853 km </API> 6,853 kilometers, the White Nile being its main source. | 2.08 | ✓ |
| If Venus had an atmosphere similar to Earth’s then you would expect Venus’ mean temperature to be 499 K (1.74 x 287) rather than 735 K which is <API> Calculator(735 / 499) → 1.47 </API> 1.47 (735 / 499) times hotter than it should be. | 1.59 | ✓ |
| You are here: Home / Featured / Catch this fast train to success! <API> WikiSearch(Fast train success) → Fast Train > It also peaked at #23 on the Canadian CHUM singles chart, on June 26, 1971. The success of this single established Myles Goodwyn as the band’s main songwriter, and made it possible for April Wine to record a second album. </API> Don’t wait weeks and […] | 0.92 | ✗ |
| Os Melhores Escolas em Jersey 2020 <API> MT(Os Melhores Escolas em Jersey) → The Best Schools in Jersey </API> On this page you can search for Universities, Colleges and Business schools in Jersey | 0.70 | ✓ |
| Enjoy these pictures from the <API> Calendar() → Today is Friday, April 19, 2013. </API> Easter Egg Hunt. | 0.33 | ✓ |
| 85 patients (23%) were hospitalised alive and admitted to a hospital ward. Of them, <API> Calculator(85 / 23) → 3.70 </API> 65% had a cardiac aetiology […] | −0.02 | ✗ |
| But hey, after the <API> Calendar() → Today is Saturday, June 25, 2011. </API> Disneyland fiasco with the fire drill, I think it’s safe to say Chewey won’t let anyone die in a fire. | −0.41 | ✗ |
| The last time I was with <API> QA(Who was last time I was with?) → The Last Time </API> him I asked what he likes about me and he said he would tell me one day. | −1.23 | ✗ |

表 10：不同工具的 API 调用示例，按用作过滤标准的 Lᵢ⁻ − Lᵢ⁺ 的值排序。较高的值通常对应于对预测未来 token 而言直观上有用的 API 调用。

##### 数据质量

我们定性分析了用我们的方法为不同 API 生成的一些 API 调用。表 [10](#S5.T10 "Table 10 ‣ Decoding Strategy ‣ 5 Analysis ‣ Toolformer: Language Models Can Teach Themselves to Use Tools") 展示了 CCNet 中增广了 API 调用的一些文本示例，以及相应的分数 Lᵢ⁻ − Lᵢ⁺（用作过滤标准）和模型所做的 API 调用在给定上下文中是否直观上有用。可以看到，Lᵢ⁻ − Lᵢ⁺ 的高值通常对应于有用的 API 调用，而低值则对应于没有提供任何有助于预测未来 token 的信息的 API 调用。但也有一些例外，例如第四个示例中针对“Fast train success”的 API 调用没有给出任何相关信息，却仍然降低了困惑度。然而，未被过滤掉的 API 调用中的一定量噪声实际上可能是有用的，因为它迫使在 C∗ 上微调的模型不会总是盲目地遵循它每次调用的结果。

## 6 相关工作

##### 语言模型预训练

有多种方法在预训练期间用某种形式的附加文本信息来增强语言模型，包括各种形式的元数据（Keskar 等，[2019](#bib.bib24)）、HTML 标签（Aghajanyan 等，[2021](#bib.bib1)）、Wikipedia 标记（Schick 等，[2022](#bib.bib44)），或从信息检索系统获得的相关文本（Guu 等，[2020](#bib.bib15)；Borgeaud 等，[2021](#bib.bib5)；Izacard 等，[2022](#bib.bib19)）。对于所有这些方法，附加信息*总是*被提供，无论它是否有帮助。相比之下，Toolformer 学会了为自己明确索取正确的信息。

##### 工具使用

有若干方法旨在让语言模型能够使用外部工具，如搜索引擎（Komeili 等，[2022](#bib.bib26)；Thoppilan 等，[2022](#bib.bib48)；Lazaridou 等，[2022](#bib.bib29)；Shuster 等，[2022](#bib.bib47)；Yao 等，[2022](#bib.bib53)）、网络浏览器（Nakano 等，[2021](#bib.bib36)）、计算器（Cobbe 等，[2021](#bib.bib9)；Thoppilan 等，[2022](#bib.bib48)）、翻译系统（Thoppilan 等，[2022](#bib.bib48)）和 Python 解释器（Gao 等，[2022](#bib.bib14)）。这些模型学习使用工具的方式大致可以分为两种：要么依赖大量人工监督（Komeili 等，[2022](#bib.bib26)；Nakano 等，[2021](#bib.bib36)；Thoppilan 等，[2022](#bib.bib48)），要么通过针对特定任务的少样本设置进行提示，在这种设置中，事先就知道需要使用哪些工具（Gao 等，[2022](#bib.bib14)；Lazaridou 等，[2022](#bib.bib29)；Yao 等，[2022](#bib.bib53)）。相比之下，Toolformer 的自监督特性使它能够学会如何以及何时使用工具，而不需要展示特定任务示例的提示来说明工具如何使用。与我们的工作最密切相关的可能是 TALM（Parisi 等，[2022](#bib.bib37)），一种使用类似的自监督目标来教模型使用计算器和搜索引擎的方法，但它只在针对下游任务微调模型的场景中探索这一点。

##### 自举（Bootstrapping）

使用自训练和自举技术来改进模型的思路已经在多种场景中得到研究，范围从词义消歧（Yarowsky，[1995](#bib.bib54)）、关系抽取（Brin，[1999](#bib.bib6)；Agichtein 和 Gravano，[2000](#bib.bib2)）、句法分析（McClosky 等，[2006](#bib.bib33)；Reichart 和 Rappoport，[2007](#bib.bib42)）、序列生成（He 等，[2020](#bib.bib16)）、少样本文本分类（Schick 和 Schütze，[2021a](#bib.bib45)）和检索（Izacard 和 Grave，[2021](#bib.bib18)）到推理（Zelikman 等，[2022](#bib.bib55)）。与这些方法类似，Toolformer 在应用基于困惑度的过滤步骤之后，用自身的预测进行训练。

## 7 局限

虽然我们的方法使语言模型能够以自监督的方式学会使用多种工具，但以当前形式能实现的目标仍有一些明显的局限。其中一个局限是 Toolformer 无法以*链式*方式使用工具（即把一个工具的输出用作另一个工具的输入）。这是因为每个工具的 API 调用都是独立生成的；因此，微调数据集中没有链式工具使用的示例。我们当前的方法也不允许语言模型以*交互式*方式使用工具——尤其是对于搜索引擎这类可能返回数百种不同结果的工具，让语言模型浏览这些结果或以类似 Nakano 等（[2021](#bib.bib36)）的精神优化其搜索查询，对某些应用可能至关重要。除此之外，我们发现用 Toolformer 训练的模型在决定是否调用 API 时，常常对输入的确切措辞敏感；考虑到已知语言模型在零样本和少样本设置中对所提供的提示都非常敏感（Jiang 等，[2020](#bib.bib21)；Schick 和 Schütze，[2021a](#bib.bib45)），这也许并不令人意外。根据工具的不同，我们的方法样本效率也很低；例如，处理超过一百万篇文档只得到几千条有用的计算器调用示例。这个问题的一个潜在解决方案可能是迭代地应用我们的方法，类似于相关自举方法中的做法（Schick 和 Schütze，[2021a](#bib.bib45)；Izacard 和 Grave，[2021](#bib.bib18)；Parisi 等，[2022](#bib.bib37)）。最后，在决定是否进行 API 调用时，Toolformer 目前没有考虑进行 API 调用所产生的、因工具而异的计算成本。

## 8 结论

我们引入了 Toolformer，一个以自监督方式学习如何通过简单的 API 调用使用不同工具（如搜索引擎、计算器和翻译系统）的语言模型。这是通过在一个大量采样得来的 API 调用上进行微调来完成的，这些调用根据它们是否降低了未来 token 的困惑度进行过滤。Toolformer 显著提高了 6.7B 参数的 GPT-J 模型的零样本表现，使它甚至在一系列不同的下游任务上超过了大得多的 GPT-3 模型。

## 参考文献

- Aghajanyan 等（2021）

  Armen Aghajanyan、Dmytro Okhonko、Mike Lewis、Mandar Joshi、Hu Xu、Gargi Ghosh 和 Luke Zettlemoyer。2021 年。
  [Htlm: Hyper-text pre-training and prompting of language models](https://doi.org/10.48550/ARXIV.2107.06955)。
- Agichtein 和 Gravano（2000）

  Eugene Agichtein 和 Luis Gravano。2000 年。
  [Snowball: Extracting relations from large plain-text collections](https://doi.org/10.1145/336597.336644)。
  载于《Proceedings of the Fifth ACM Conference on Digital Libraries》，DL '00，第 85–94 页，New York, NY, USA。Association for Computing Machinery。
- Baeza-Yates 等（1999）

  Ricardo Baeza-Yates、Berthier Ribeiro-Neto 等。1999 年。
  *Modern information retrieval*，第 463 卷。
  ACM press New York。
- Berant 等（2013）

  Jonathan Berant、Andrew Chou、Roy Frostig 和 Percy Liang。2013 年。
  [Semantic parsing on Freebase from question-answer pairs](https://aclanthology.org/D13-1160)。
  载于《Proceedings of the 2013 Conference on Empirical Methods in Natural Language Processing》，第 1533–1544 页，Seattle, Washington, USA。
  Association for Computational Linguistics。
- Borgeaud 等（2021）

  Sebastian Borgeaud、Arthur Mensch、Jordan Hoffmann、Trevor Cai、Eliza Rutherford、Katie Millican、George van den Driessche、Jean-Baptiste Lespiau、Bogdan Damoc、Aidan Clark、Diego de Las Casas、Aurelia Guy、Jacob Menick、Roman Ring、Tom Hennigan、Saffron Huang、Loren Maggiore、Chris Jones、Albin Cassirer、Andy Brock、Michela Paganini、Geoffrey Irving、Oriol Vinyals、Simon Osindero、Karen Simonyan、Jack W. Rae、Erich Elsen 和 Laurent Sifre。2021 年。
  [Improving language models by retrieving from trillions of tokens](https://doi.org/10.48550/ARXIV.2112.04426)。
- Brin（1999）

  Sergey Brin。1999 年。
  [Extracting patterns and relations from the world wide web](http://ilpubs.stanford.edu:8090/421/1/1999-65.pdf)。
  载于《The World Wide Web and Databases》，第 172–183 页，Berlin, Heidelberg。Springer Berlin Heidelberg。
- Brown 等（2020）

  Tom Brown、Benjamin Mann、Nick Ryder、Melanie Subbiah、Jared D Kaplan、Prafulla Dhariwal、Arvind Neelakantan、Pranav Shyam、Girish Sastry、Amanda Askell、Sandhini Agarwal、Ariel Herbert-Voss、Gretchen Krueger、Tom Henighan、Rewon Child、Aditya Ramesh、Daniel Ziegler、Jeffrey Wu、Clemens Winter、Chris Hesse、Mark Chen、Eric Sigler、Mateusz Litwin、Scott Gray、Benjamin Chess、Jack Clark、Christopher Berner、Sam McCandlish、Alec Radford、Ilya Sutskever 和 Dario Amodei。2020 年。
  [Language models are few-shot learners](https://proceedings.neurips.cc/paper/2020/file/1457c0d6bfcb4967418bfb8ac142f64a-Paper.pdf)。
  载于《Advances in Neural Information Processing Systems》，第 33 卷，第 1877–1901 页。Curran Associates, Inc.。
- Chowdhery 等（2022）

  Aakanksha Chowdhery、Sharan Narang、Jacob Devlin、Maarten Bosma、Gaurav Mishra、Adam Roberts、Paul Barham、Hyung Won Chung、Charles Sutton、Sebastian Gehrmann、Parker Schuh、Kensen Shi、Sasha Tsvyashchenko、Joshua Maynez、Abhishek Rao、Parker Barnes、Yi Tay、Noam Shazeer、Vinodkumar Prabhakaran、Emily Reif、Nan Du、Ben Hutchinson、Reiner Pope、James Bradbury、Jacob Austin、Michael Isard、Guy Gur-Ari、Pengcheng Yin、Toju Duke、Anselm Levskaya、Sanjay Ghemawat、Sunipa Dev、Henryk Michalewski、Xavier Garcia、Vedant Misra、Kevin Robinson、Liam Fedus、Denny Zhou、Daphne Ippolito、David Luan、Hyeontaek Lim、Barret Zoph、Alexander Spiridonov、Ryan Sepassi、David Dohan、Shivani Agrawal、Mark Omernick、Andrew M. Dai、Thanumalayan Sankaranarayana Pillai、Marie Pellat、Aitor Lewkowycz、Erica Moreira、Rewon Child、Oleksandr Polozov、Katherine Lee、Zongwei Zhou、Xuezhi Wang、Brennan Saeta、Mark Diaz、Orhan Firat、Michele Catasta、Jason Wei、Kathy Meier-Hellstern、Douglas Eck、Jeff Dean、Slav Petrov 和 Noah Fiedel。2022 年。
  [Palm: Scaling language modeling with pathways](https://doi.org/10.48550/ARXIV.2204.02311)。
- Cobbe 等（2021）

  Karl Cobbe、Vineet Kosaraju、Mohammad Bavarian、Mark Chen、Heewoo Jun、Lukasz Kaiser、Matthias Plappert、Jerry Tworek、Jacob Hilton、Reiichiro Nakano 等。2021 年。
  Training verifiers to solve math word problems。
  *arXiv preprint arXiv:2110.14168*。
- Costa-jussà 等（2022）

  Marta R Costa-jussà、James Cross、Onur Çelebi、Maha Elbayad、Kenneth Heafield、Kevin Heffernan、Elahe Kalbassi、Janice Lam、Daniel Licht、Jean Maillard 等。2022 年。
  No language left behind: Scaling human-centered machine translation。
  *arXiv preprint arXiv:2207.04672*。
- Devlin 等（2019）

  Jacob Devlin、Ming-Wei Chang、Kenton Lee 和 Kristina Toutanova。2019 年。
  [BERT: Pre-training of deep bidirectional transformers for language understanding](https://doi.org/10.18653/v1/N19-1423)。
  载于《Proceedings of the 2019 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies, Volume 1 (Long and Short Papers)》，第 4171–4186 页，Minneapolis, Minnesota。Association for Computational Linguistics。
- Dhingra 等（2022）

  Bhuwan Dhingra、Jeremy R. Cole、Julian Martin Eisenschlos、Daniel Gillick、Jacob Eisenstein 和 William W. Cohen。2022 年。
  [Time-aware language models as temporal knowledge bases](https://doi.org/10.1162/tacl_a_00459)。
  *Transactions of the Association for Computational Linguistics*，10:257–273。
- Gao 等（2020）

  Leo Gao、Stella Biderman、Sid Black、Laurence Golding、Travis Hoppe、Charles Foster、Jason Phang、Horace He、Anish Thite、Noa Nabeshima 等。2020 年。
  The pile: An 800gb dataset of diverse text for language modeling。
  *arXiv preprint arXiv:2101.00027*。
- Gao 等（2022）

  Luyu Gao、Aman Madaan、Shuyan Zhou、Uri Alon、Pengfei Liu、Yiming Yang、Jamie Callan 和 Graham Neubig。2022 年。
  [Pal: Program-aided language models](https://doi.org/10.48550/ARXIV.2211.10435)。
- Guu 等（2020）

  Kelvin Guu、Kenton Lee、Zora Tung、Panupong Pasupat 和 Ming-Wei Chang。2020 年。
  [Realm: Retrieval-augmented language model pre-training](https://doi.org/10.48550/ARXIV.2002.08909)。
- He 等（2020）

  Junxian He、Jiatao Gu、Jiajun Shen 和 Marc'Aurelio Ranzato。2020 年。
  [Revisiting self-training for neural sequence generation](https://openreview.net/forum?id=SJgdnAVKDH)。
  载于《International Conference on Learning Representations》。
- Honovich 等（2022）

  Or Honovich、Thomas Scialom、Omer Levy 和 Timo Schick。2022 年。
  [Unnatural instructions: Tuning language models with (almost) no human labor](https://doi.org/10.48550/ARXIV.2212.09689)。
- Izacard 和 Grave（2021）

  Gautier Izacard 和 Edouard Grave。2021 年。
  [Distilling knowledge from reader to retriever for question answering](https://openreview.net/forum?id=NTEz-6wysdb)。
  载于《International Conference on Learning Representations》。
- Izacard 等（2022）

  Gautier Izacard、Patrick Lewis、Maria Lomeli、Lucas Hosseini、Fabio Petroni、Timo Schick、Jane Dwivedi-Yu、Armand Joulin、Sebastian Riedel 和 Edouard Grave。2022 年。
  [Atlas: Few-shot learning with retrieval augmented language models](https://doi.org/10.48550/ARXIV.2208.03299)。
- Ji 等（2022）

  Ziwei Ji、Nayeon Lee、Rita Frieske、Tiezheng Yu、Dan Su、Yan Xu、Etsuko Ishii、Yejin Bang、Andrea Madotto 和 Pascale Fung。2022 年。
  [Survey of hallucination in natural language generation](https://doi.org/10.1145/3571730)。
  *ACM Computing Surveys*。
- Jiang 等（2020）

  Zhengbao Jiang、Frank F. Xu、Jun Araki 和 Graham Neubig。2020 年。
  [How can we know what language models know?](https://doi.org/10.1162/tacl_a_00324)。
  *Transactions of the Association for Computational Linguistics*，8:423–438。
- Joshi 等（2017）

  Mandar Joshi、Eunsol Choi、Daniel Weld 和 Luke Zettlemoyer。2017 年。
  [TriviaQA: A large scale distantly supervised challenge dataset for reading comprehension](https://doi.org/10.18653/v1/P17-1147)。
  载于《Proceedings of the 55th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)》，第 1601–1611 页，Vancouver, Canada。Association for Computational Linguistics。
- Joulin 等（2016）

  Armand Joulin、Edouard Grave、Piotr Bojanowski、Matthijs Douze、Hérve Jégou 和 Tomas Mikolov。2016 年。
  Fasttext. zip: Compressing text classification models。
  *arXiv preprint arXiv:1612.03651*。
- Keskar 等（2019）

  Nitish Shirish Keskar、Bryan McCann、Lav R. Varshney、Caiming Xiong 和 Richard Socher。2019 年。
  [Ctrl: A conditional transformer language model for controllable generation](https://doi.org/10.48550/ARXIV.1909.05858)。
- Koehn（2005）

  Philipp Koehn。2005 年。
  Europarl: A parallel corpus for statistical machine translation。
  载于《Proceedings of machine translation summit x: papers》，第 79–86 页。
- Komeili 等（2022）

  Mojtaba Komeili、Kurt Shuster 和 Jason Weston。2022 年。
  [Internet-augmented dialogue generation](https://doi.org/10.18653/v1/2022.acl-long.579)。
  载于《Proceedings of the 60th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)》，第 8460–8478 页，Dublin, Ireland。Association for Computational Linguistics。
- Koncel-Kedziorski 等（2016）

  Rik Koncel-Kedziorski、Subhro Roy、Aida Amini、Nate Kushman 和 Hannaneh Hajishirzi。2016 年。
  [MAWPS: A math word problem repository](https://doi.org/10.18653/v1/N16-1136)。
  载于《Proceedings of the 2016 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies》，第 1152–1157 页，San Diego, California。Association for Computational Linguistics。
- Kwiatkowski 等（2019）

  Tom Kwiatkowski、Jennimaria Palomaki、Olivia Redfield、Michael Collins、Ankur Parikh、Chris Alberti、Danielle Epstein、Illia Polosukhin、Jacob Devlin、Kenton Lee、Kristina Toutanova、Llion Jones、Matthew Kelcey、Ming-Wei Chang、Andrew M. Dai、Jakob Uszkoreit、Quoc Le 和 Slav Petrov。2019 年。
  [Natural questions: A benchmark for question answering research](https://doi.org/10.1162/tacl_a_00276)。
  *Transactions of the Association for Computational Linguistics*，7:452–466。

- Lazaridou 等（2022）

  Angeliki Lazaridou、Elena Gribovskaya、Wojciech Stokowiec 和 Nikolai Grigorev。2022 年。
  Internet-augmented language models through few-shot prompting for open-domain question answering。
  *arXiv preprint arXiv:2203.05115*。
- Lewis 等（2019）

  Patrick Lewis、Barlas Oğuz、Ruty Rinott、Sebastian Riedel 和 Holger Schwenk。2019 年。
  Mlqa: Evaluating cross-lingual extractive question answering。
  *arXiv preprint arXiv:1910.07475*。
- Lin 等（2021）

  Xi Victoria Lin、Todor Mihaylov、Mikel Artetxe、Tianlu Wang、Shuohui Chen、Daniel Simig、Myle Ott、Naman Goyal、Shruti Bhosale、Jingfei Du、Ramakanth Pasunuru、Sam Shleifer、Punit Singh Koura、Vishrav Chaudhary、Brian O'Horo、Jeff Wang、Luke Zettlemoyer、Zornitsa Kozareva、Mona Diab、Veselin Stoyanov 和 Xian Li。2021 年。
  [Few-shot learning with multilingual language models](https://doi.org/10.48550/ARXIV.2112.10668)。
- Maynez 等（2020）

  Joshua Maynez、Shashi Narayan、Bernd Bohnet 和 Ryan McDonald。2020 年。
  [On faithfulness and factuality in abstractive summarization](https://doi.org/10.48550/ARXIV.2005.00661)。
- McClosky 等（2006）

  David McClosky、Eugene Charniak 和 Mark Johnson。2006 年。
  [Effective self-training for parsing](https://www.aclweb.org/anthology/N06-1020)。
  载于《Proceedings of the Human Language Technology Conference of the NAACL, Main Conference》，第 152–159 页，New York City, USA。
  Association for Computational Linguistics。
- Merity 等（2017）

  Stephen Merity、Caiming Xiong、James Bradbury 和 Richard Socher。2017 年。
  [Pointer sentinel mixture models](https://openreview.net/forum?id=Byj72udxe)。
  载于《International Conference on Learning Representations》。
- Miao 等（2020）

  Shen-yun Miao、Chao-Chun Liang 和 Keh-Yih Su。2020 年。
  [A diverse corpus for evaluating and developing English math word problem solvers](https://doi.org/10.18653/v1/2020.acl-main.92)。
  载于《Proceedings of the 58th Annual Meeting of the Association for Computational Linguistics》，第 975–984 页，Online。Association for Computational Linguistics。
- Nakano 等（2021）

  Reiichiro Nakano、Jacob Hilton、Suchir Balaji、Jeff Wu、Long Ouyang、Christina Kim、Christopher Hesse、Shantanu Jain、Vineet Kosaraju、William Saunders、Xu Jiang、Karl Cobbe、Tyna Eloundou、Gretchen Krueger、Kevin Button、Matthew Knight、Benjamin Chess 和 John Schulman。2021 年。
  [Webgpt: Browser-assisted question-answering with human feedback](https://doi.org/10.48550/ARXIV.2112.09332)。
- Parisi 等（2022）

  Aaron Parisi、Yao Zhao 和 Noah Fiedel。2022 年。
  [Talm: Tool augmented language models](https://doi.org/10.48550/ARXIV.2205.12255)。
- Patel 等（2021）

  Arkil Patel、Satwik Bhattamishra 和 Navin Goyal。2021 年。
  [Are NLP models really able to solve simple math word problems?](https://doi.org/10.18653/v1/2021.naacl-main.168)。
  载于《Proceedings of the 2021 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies》，第 2080–2094 页，Online。Association for Computational Linguistics。
- Petroni 等（2021）

  Fabio Petroni、Aleksandra Piktus、Angela Fan、Patrick Lewis、Majid Yazdani、Nicola De Cao、James Thorne、Yacine Jernite、Vladimir Karpukhin、Jean Maillard、Vassilis Plachouras、Tim Rocktäschel 和 Sebastian Riedel。2021 年。
  [KILT: a benchmark for knowledge intensive language tasks](https://doi.org/10.18653/v1/2021.naacl-main.200)。
  载于《Proceedings of the 2021 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies》，第 2523–2544 页，Online。Association for Computational Linguistics。
- Petroni 等（2019）

  Fabio Petroni、Tim Rocktäschel、Sebastian Riedel、Patrick Lewis、Anton Bakhtin、Yuxiang Wu 和 Alexander Miller。2019 年。
  [Language models as knowledge bases?](https://doi.org/10.18653/v1/D19-1250)。
  载于《Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing and the 9th International Joint Conference on Natural Language Processing (EMNLP-IJCNLP)》，第 2463–2473 页，Hong Kong, China。Association for Computational Linguistics。
- Radford 等（2019）

  Alec Radford、Jeffrey Wu、Rewon Child、David Luan、Dario Amodei、Ilya Sutskever 等。2019 年。
  Language models are unsupervised multitask learners。
  *OpenAI blog*，1(8):9。
- Reichart 和 Rappoport（2007）

  Roi Reichart 和 Ari Rappoport。2007 年。
  [Self-training for enhancement and domain adaptation of statistical parsers trained on small datasets](https://www.aclweb.org/anthology/P07-1078)。
  载于《Proceedings of the 45th Annual Meeting of the Association of Computational Linguistics》，第 616–623 页，Prague, Czech Republic。
  Association for Computational Linguistics。
- Robertson 等（1995）

  Stephen E Robertson、Steve Walker、Susan Jones、Micheline M Hancock-Beaulieu、Mike Gatford 等。1995 年。
  Okapi at trec-3。
  *Nist Special Publication Sp*，109:109。
- Schick 等（2022）

  Timo Schick、Jane Dwivedi-Yu、Zhengbao Jiang、Fabio Petroni、Patrick Lewis、Gautier Izacard、Qingfei You、Christoforos Nalmpantis、Edouard Grave 和 Sebastian Riedel。2022 年。
  [Peer: A collaborative language model](https://doi.org/10.48550/ARXIV.2208.11663)。
- Schick 和 Schütze（2021a）

  Timo Schick 和 Hinrich Schütze。2021a 年。
  [Exploiting cloze-questions for few-shot text classification and natural language inference](https://doi.org/10.18653/v1/2021.eacl-main.20)。
  载于《Proceedings of the 16th Conference of the European Chapter of the Association for Computational Linguistics: Main Volume》，第 255–269 页，Online。Association for Computational Linguistics。
- Schick 和 Schütze（2021b）

  Timo Schick 和 Hinrich Schütze。2021b 年。
  [Generating datasets with pretrained language models](https://doi.org/10.18653/v1/2021.emnlp-main.555)。
  载于《Proceedings of the 2021 Conference on Empirical Methods in Natural Language Processing》，第 6943–6951 页，Online and Punta Cana, Dominican Republic。Association for Computational Linguistics。
- Shuster 等（2022）

  Kurt Shuster、Jing Xu、Mojtaba Komeili、Da Ju、Eric Michael Smith、Stephen Roller、Megan Ung、Moya Chen、Kushal Arora、Joshua Lane、Morteza Behrooz、William Ngan、Spencer Poff、Naman Goyal、Arthur Szlam、Y-Lan Boureau、Melanie Kambadur 和 Jason Weston。2022 年。
  [Blenderbot 3: a deployed conversational agent that continually learns to responsibly engage](https://doi.org/10.48550/ARXIV.2208.03188)。
- Thoppilan 等（2022）

  Romal Thoppilan、Daniel De Freitas、Jamie Hall、Noam Shazeer、Apoorv Kulshreshtha、Heng-Tze Cheng、Alicia Jin、Taylor Bos、Leslie Baker、Yu Du、YaGuang Li、Hongrae Lee、Huaixiu Steven Zheng、Amin Ghafouri、Marcelo Menegali、Yanping Huang、Maxim Krikun、Dmitry Lepikhin、James Qin、Dehao Chen、Yuanzhong Xu、Zhifeng Chen、Adam Roberts、Maarten Bosma、Vincent Zhao、Yanqi Zhou、Chung-Ching Chang、Igor Krivokon、Will Rusch、Marc Pickett、Pranesh Srinivasan、Laichee Man、Kathleen Meier-Hellstern、Meredith Ringel Morris、Tulsee Doshi、Renelito Delos Santos、Toju Duke、Johnny Soraker、Ben Zevenbergen、Vinodkumar Prabhakaran、Mark Diaz、Ben Hutchinson、Kristen Olson、Alejandra Molina、Erin Hoffman-John、Josh Lee、Lora Aroyo、Ravi Rajakumar、Alena Butryna、Matthew Lamm、Viktoriya Kuzmina、Joe Fenton、Aaron Cohen、Rachel Bernstein、Ray Kurzweil、Blaise Aguera-Arcas、Claire Cui、Marian Croak、Ed Chi 和 Quoc Le。2022 年。
  [Lamda: Language models for dialog applications](https://doi.org/10.48550/ARXIV.2201.08239)。
- Wang 和 Komatsuzaki（2021）

  Ben Wang 和 Aran Komatsuzaki。2021 年。
  GPT-J-6B: A 6 Billion Parameter Autoregressive Language Model。
  <https://github.com/kingoflolz/mesh-transformer-jax>。
- Wang 等（2022）

  Yizhong Wang、Yeganeh Kordi、Swaroop Mishra、Alisa Liu、Noah A. Smith、Daniel Khashabi 和 Hannaneh Hajishirzi。2022 年。
  [Self-instruct: Aligning language model with self generated instructions](https://doi.org/10.48550/ARXIV.2212.10560)。
- Wei 等（2022）

  Jason Wei、Yi Tay、Rishi Bommasani、Colin Raffel、Barret Zoph、Sebastian Borgeaud、Dani Yogatama、Maarten Bosma、Denny Zhou、Donald Metzler、Ed H. Chi、Tatsunori Hashimoto、Oriol Vinyals、Percy Liang、Jeff Dean 和 William Fedus。2022 年。
  [Emergent abilities of large language models](https://doi.org/10.48550/ARXIV.2206.07682)。
- Wenzek 等（2020）

  Guillaume Wenzek、Marie-Anne Lachaux、Alexis Conneau、Vishrav Chaudhary、Francisco Guzmán、Armand Joulin 和 Edouard Grave。2020 年。
  [CCNet: Extracting high quality monolingual datasets from web crawl data](https://aclanthology.org/2020.lrec-1.494)。
  载于《Proceedings of the Twelfth Language Resources and Evaluation Conference》，第 4003–4012 页，Marseille, France。European Language Resources Association。
- Yao 等（2022）

  Shunyu Yao、Jeffrey Zhao、Dian Yu、Nan Du、Izhak Shafran、Karthik Narasimhan 和 Yuan Cao。2022 年。
  [React: Synergizing reasoning and acting in language models](https://doi.org/10.48550/ARXIV.2210.03629)。
- Yarowsky（1995）

  David Yarowsky。1995 年。
  [Unsupervised word sense disambiguation rivaling supervised methods](https://doi.org/10.3115/981658.981684)。
  载于《33rd Annual Meeting of the Association for Computational Linguistics》，第 189–196 页，Cambridge, Massachusetts, USA。Association for Computational Linguistics。
- Zelikman 等（2022）

  Eric Zelikman、Yuhuai Wu、Jesse Mu 和 Noah D. Goodman。2022 年。
  [Star: Bootstrapping reasoning with reasoning](https://doi.org/10.48550/ARXIV.2203.14465)。
- Zhang 等（2022）

  Susan Zhang、Stephen Roller、Naman Goyal、Mikel Artetxe、Moya Chen、Shuohui Chen、Christopher Dewan、Mona Diab、Xian Li、Xi Victoria Lin、Todor Mihaylov、Myle Ott、Sam Shleifer、Kurt Shuster、Daniel Simig、Punit Singh Koura、Anjali Sridhar、Tianlu Wang 和 Luke Zettlemoyer。2022 年。
  [Opt: Open pre-trained transformer language models](https://doi.org/10.48550/ARXIV.2205.01068)。

## 附录 A API 细节

在采样和过滤 API 调用时，默认使用 τ_s = 0.05 和 τ_f = 1.0——也就是说，我们只在 <API> token 的概率至少为 5% 的位置进行 API 调用，并且只保留使损失降低至少 1.0 的 API 调用。我们只保留概率最高的 k = 5 个这样的位置，并对一段文本中识别出的每个位置最多采样 m = 5 个 API 调用。由于下面描述的启发式过滤，我们只在 C 的一个很小的子集上为计算器和机器翻译系统生成 API 调用；为了补偿这一点，我们对这些工具设置 τ_s = 0.0、k = 20 和 m = 10。由于得到的 API 调用集合仍然相对较小，我们还设置 τ_f = 0.5。

### A.1 实现

##### 问答

我们使用 Izacard 等（[2022](#bib.bib19)）的 Atlas 模型（在 Natural Questions（Kwiatkowski 等，[2019](#bib.bib28)）上微调）作为问答系统。在创建 C∗ 时，我们使用 Atlas-large，使我们能够高效地处理数百万次 API 调用；在推理时，我们使用更大的 Atlas-xxl 模型。

##### 计算器

我们的计算器基于一个简单的 Python 脚本，只支持运算符“+”“−”“*”和“/”（译注：原文 ar5iv 渲染中运算符显示为双写，此处按原论文还原为单个运算符）。它对语法无效的等式不返回任何结果。在采样 API 调用时，我们对 CCNet 的子集应用启发式过滤，只处理满足以下条件的文档：(i) 在 100 个 token 的窗口内包含至少三个数字，其中一个数字是对另外两个数字应用数学运算的结果，(ii) 包含“=”“equals”“equal to”“total of”“average of”之一后跟一个数字的序列，或 (iii) 包含至少三个数字；对于仅符合最后一条标准的文本，我们只保留其中随机抽取的 1%。

##### 日历

在创建我们的数据集 C∗ 时，我们假定在这种情况下日历日期应为文档创建的日期。我们通过从 URL 中提取日期来近似这一点（如果存在）。我们过滤掉无法提取日期的文本，剩下约 18% 的文档。

##### 机器翻译

在训练和推理中，我们都使用 600M 参数的 NLLB（Costa-jussà 等，[2022](#bib.bib10)）作为机器翻译（machine translation，MT）模型。源语言用 fastText 分类器（Joulin 等，[2016](#bib.bib23)）自动检测，目标语言始终设为英文。由于 CCNet 数据集的大部分是英文，我们在生成 API 调用之前过滤掉只包含英文文本的部分。更具体地说，我们只保留那些包含非英文文本块、且前后都是英文文本的段落。我们使用的文本块大小为 10 个 token。为了确定中间的文本块是否使用非英文语言，我们再次使用 fastText 分类器，要求置信度大于 0.8。我们还过滤掉任何只包含数字或特殊符号的文本块。这种过滤机制让我们能够更高效地生成数据，把 API 调用的生成集中在 MT 工具可能有帮助的地方。在生成 MT API 调用之后，我们还从训练集中删除那些 MT 工具的输入出现在 API 调用之后、而不是之前的示例。虽然在数据生成过程中模型可以向前看以生成 API 调用，但在推理时这是不可能的，所以我们希望劝阻模型在这种情况下调用 API。

### A.2 提示

下面列出为每种被考虑的工具采样 API 调用所用的提示。

##### 问答

我们为问答工具使用以下提示：

```
Your task is to add calls to a Question Answering API to a piece of text. The questions should help you get information required to complete the text. You can call the API by writing "[QA(question)]" where "question" is the question you want to ask. Here are some examples of API calls:
Input: Joe Biden was born in Scranton, Pennsylvania.
Output: Joe Biden was born in [QA("Where was Joe Biden born?")] Scranton, [QA("In which state is Scranton?")] Pennsylvania.

Input: Coca-Cola, or Coke, is a carbonated soft drink manufactured by the Coca-Cola Company.
Output: Coca-Cola, or [QA("What other name is Coca-Cola known by?")] Coke, is a carbonated soft drink manufactured by [QA("Who manufactures Coca-Cola?")] the Coca-Cola Company.

Input: x
Output:
```

##### 计算器

我们为计算器使用以下提示：

```
Your task is to add calls to a Calculator API to a piece of text. The calls should help you get information required to complete the text. You can call the API by writing "[Calculator(expression)]" where "expression" is the expression to be computed. Here are some examples of API calls:
Input: The number in the next term is 18 + 12 x 3 = 54.
Output: The number in the next term is 18 + 12 x 3 = [Calculator(18 + 12 * 3)] 54.

Input: The population is 658,893 people. This is 11.4% of the national average of 5,763,868 people.
Output: The population is 658,893 people. This is 11.4% of the national average of [Calculator(658,893 / 11.4%)] 5,763,868 people.

Input: A total of 252 qualifying matches were played, and 723 goals were scored (an average of 2.87 per match). This is three times less than the 2169 goals last year.
Output: A total of 252 qualifying matches were played, and 723 goals were scored (an average of [Calculator(723 / 252)] 2.87 per match). This is twenty goals more than the [Calculator(723 - 20)] 703 goals last year.

Input: I went to Paris in 1994 and stayed there until 2011, so in total, it was 17 years.
Output: I went to Paris in 1994 and stayed there until 2011, so in total, it was [Calculator(2011 - 1994)] 17 years.

Input: From this, we have 4 * 30 minutes = 120 minutes.
Output: From this, we have 4 * 30 minutes = [Calculator(4 * 30)] 120 minutes.

Input: x
Output:
```

##### Wikipedia 搜索

我们为 Wikipedia 搜索工具使用以下提示：

```
Your task is to complete a given piece of text. You can use a Wikipedia Search API to look up information. You can do so by writing "[WikiSearch(term)]" where "term" is the search term you want to look up. Here are some examples of API calls:
Input: The colors on the flag of Ghana have the following meanings: red is for the blood of martyrs, green for forests, and gold for mineral wealth.
Output: The colors on the flag of Ghana have the following meanings: red is for [WikiSearch("Ghana flag red meaning")] the blood of martyrs, green for forests, and gold for mineral wealth.

Input: But what are the risks during production of nanomaterials? Some nanomaterials may give rise to various kinds of lung damage.
Output: But what are the risks during production of nanomaterials? [WikiSearch("nanomaterial production risks")] Some nanomaterials may give rise to various kinds of lung damage.

Input: Metformin is the first-line drug for patients with type 2 diabetes and obesity.
Output: Metformin is the first-line drug for [WikiSearch("Metformin first-line drug")] patients with type 2 diabetes and obesity.

Input: x
Output:
```

##### 机器翻译

我们为机器翻译工具使用以下提示：

```
Your task is to complete a given piece of text by using a Machine Translation API.
You can do so by writing "[MT(text)]" where text is the text to be translated into English.
Here are some examples:

Input: He has published one book: O homem suprimido (“The Supressed Man”)
Output: He has published one book: O homem suprimido [MT(O homem suprimido)] (“The Supressed Man”)

Input: In Morris de Jonge’s Jeschuah, der klassische jüdische Mann, there is a description of a Jewish writer
Output: In Morris de Jonge’s Jeschuah, der klassische jüdische Mann [MT(der klassische jüdische Mann)], there is a description of a Jewish writer

Input: 南京高淳县住房和城乡建设局 城市新区设计 a plane of reference Gaochun is one of seven districts of the provincial capital Nanjing
Output: [MT(南京高淳县住房和城乡建设局 城市新区设计)] a plane of reference Gaochun is one of seven districts of the provincial capital Nanjing

Input: x
Output:
```

##### 日历

我们为日历工具使用以下提示：

```
Your task is to add calls to a Calendar API to a piece of text. The API calls should help you get information required to complete the text. You can call the API by writing "[Calendar()]" Here are some examples of API calls:

Input: Today is the first Friday of the year.
Output: Today is the first [Calendar()] Friday of the year.

Input: The president of the United States is Joe Biden.
Output: The president of the United States is [Calendar()] Joe Biden.

Input: The current day of the week is Wednesday.
Output: The current day of the week is [Calendar()] Wednesday.

Input: The number of days from now until Christmas is 30.
Output: The number of days from now until Christmas is [Calendar()] 30.

Input: The store is never open on the weekend, so today it is closed.
Output: The store is never open on the weekend, so today [Calendar()] it is closed.

Input: x
Output:
```

## 附录 B Toolformer 训练

每个 API 最多使用 25k 个示例。最大序列长度为 1,024。有效批量大小为 128。所有模型均使用 DeepSpeed 的 ZeRO-3（Rasley 等，2020）进行训练。我们使用了 8 块 NVIDIA A100 40GB GPU 和 BF16。训练最多 2k 步，每 500 步在 CCNet 的一个包含 1,000 个示例的小型开发集上评估困惑度（PPL）。我们选取表现最好的检查点。

## 附录 C 零样本提示

### C.1 LAMA 和 TempLAMA

对于 LAMA 和 TempLAMA，给定输入文本 **x**，我们使用以下提示：请补全以下文本，使其在事实上正确：**x**。

```
Please complete the following text so that it is factually correct: x.
```

### C.2 数学基准

对于所有数学基准，给定上下文 **x** 和问题 **q**，我们的提示是：**x** **q** 答案是。

```
x q The answer is.
```

### C.3 问答

对于所有问答数据集，包括 Dateset，我们只是在问题前加上“回答以下问题：”。如果问题结尾还没有问号，我们会加上一个问号。

```
Answer the following question:
```

### C.4 多语言问答

对于 MLQA，给定上下文 **x** 和问题 **q**，我们的提示是：你的任务是根据以下段落回答一个问题：**x** 现在用英文回答以下问题：**q**。

```
Your task is to answer a question based on the following paragraph: x Now answer the following question in English: q.
```

## 附录 D Dateset

Dateset 的创建方法是，首先随机选取 500 个“当前日期”。对于每个当前日期，在四年范围内再随机选取另一个相对较早/较晚的日期，并用这两个日期填充表 [11](#A4.T11 "Table 11 ‣ Appendix D Dateset ‣ Toolformer: Language Models Can Teach Themselves to Use Tools") 中的查询模板。使用第一个模板的一个查询示例是：“How many days ago was August 14, 2020?”如果调用日历工具，它会返回假定的当前日期（例如“Today is Sunday, November 20, 2020”）。

| 模板 | 数量 |
| --- | --- |
| How many days {ago was, are there until} {past_date, future_date}? | 400 |
| What {day of the week, day of the month, month, year} was it (current_date – past_date) {days, weeks, months, years} ago? | 800 |
| What {day of the week, day of the month, month, year} will it be in (future_date – current_date) days? | 800 |
| What day of the week {is, was} it on {past_date, future_date}? | 400 |
| What {day of the week, day of the month, month, year} {is, was} it {the day before yesterday, yesterday, today, tomorrow, the day after tomorrow}? | 4,000 |
| What {day of the week, day of the month, month} {is, was} holiday this year? | 1,800 |
| How many {days, weeks, months, years} {ago was, are there until} holiday this year? | 1,200 |
| 总计 | 9,400 |

表 11：创建 Dateset 所用的模板，其中随机选取一个 current_date。对于每个 current_date，会生成一个随机的 past_date 和 future_date，并在相关时用于填充每个模板。涉及节假日的模板使用的是美国的联邦假日（例如 Thanksgiving）。
