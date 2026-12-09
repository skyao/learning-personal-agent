---
title: "ShellOrScreen：207 道个人助理任务实测，Opus 5.5 以 59.9% 居首"
linkTitle: "ShellOrScreen 基准实测"
date: 2026-12-02
originalTitle: "Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use"
sourceUrl: "https://arxiv.org/abs/2612.04217"
altUrls: ["https://arxiv.org/html/2612.04217v1"]
author: "Kangjia Zhao, Chenglong Li, Xingwei Qu, Wei Chow, Haozhan Shen, Yuhao Xia, Jiajun Li, Lingdong Kong, Songhua Liu, Tiancheng Zhao, Chen Zhi, Jianwei Yin"
publisher: "arXiv"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-08
tags: [实测评测, 概念与演进, 模型]
products: []
---

{{< source-info >}}

**收录说明**：直接下载 arXiv HTML 版全文；原文全文存于本目录的 original.md，网站上不显示，已翻译。表 2（15 个模型分任务组成功率）在 HTML 渲染中被压平为数字序列，已按原文表头与正文叙述逐行重建为表格，前导 0 已去掉（如 04.1 记为 4.1）；其余表格均按原文保留。两张配图已本地化到 images/。脚注标记已清理。代码与榜单见 https://github.com/fbj2333/ShellOrScreen。正文提及 dots 一次，仅作个人助理的例子，未将其作为受测对象，products 留空。

**内容摘要**：论文提出 ShellOrScreen 基准：207 道任务，让个人助理在用户正在使用的同一台电脑上工作，请求只说出一部分意思，其余要靠电脑当前状态推断，并决定用 shell 还是屏幕操作。15 个模型参测，Claude Opus 5.5 以 59.9% 居首，13 个模型不足一半；GPT-6 Astra 52.2%、GPT-6.1 Sol 48.8%，最好的开源权重模型 Qwen3.8 Flash-Next 为 41.5%。两条已发表的 shell/屏幕选择规则（Claude Code 式与 MyPCBench 式）在 61 道任务上几乎不改变平均成功率；给模型一句提醒可把平均成功率从 37.5% 提到 44.0%，再给出情境事实提到 67.9%，连同用户本意一起说明则提到 82.2%。论文的结论是：有用的助理必须推断情境要求、把工作做完，并在决定权仍属用户时提问。

**保留理由**：这是针对个人助理本体的第三方基准研究，207 道任务全部围绕“请求没说出口的那部分意思”设计，与已收的 PlaceBench、PersonalAgentBench、ShellBench 形成对照；它给出“情境事实比通道选择规则更重要”的实测证据。

---

Shell 还是屏幕？在用户正在使用的电脑上对个人助理智能体进行基准测试

作者：Kangjia Zhao、Chenglong Li、Xingwei Qu、Wei Chow、Haozhan Shen、Yuhao Xia、Jiajun Li、Lingdong Kong、Songhua Liu、Tiancheng Zhao、Chen Zhi、Jianwei Yin

机构：Zhejiang University；Shenzhen International Graduate School, Tsinghua University；University of Manchester；National University of Singapore；Shanghai Jiao Tong University；Om AI Research；Binjiang Institute of Zhejiang University

###### 摘要

我们考虑一种个人助理智能体，它与用户在同一台电脑上工作。请求只说出用户意思的一部分，其余部分留给共同基础（common ground），即用户假定助理也掌握的知识。即使完全按字面执行请求，也可能得出错误的结果。因此，助理必须留意电脑上的情境，并用它来推断用户的意思。我们提出 ShellOrScreen 基准，其中的情境存在于电脑的状态之中，且没有任何请求提及它。它的 207 道任务检验助理能否利用情境来决定做什么、何时做，以及使用 shell 还是屏幕。我们评测了 15 个模型，包括多家开发者的旗舰模型。其中表现最好的 Claude Opus 5.5 在 59.9% 的任务上成功，15 个模型中有 13 个的成功率不足一半。在对其中 7 个模型的后续实验中，两条已发表的 shell/屏幕选择规则使平均成功率与无引导的基线接近。相比之下，给模型一句提醒和情境事实后，平均成功率从 37.5% 提高到 67.9%，模型之间的差距也缩小了。再说明用户的意思后，平均成功率提高到 82.2%，7 个模型全部在至少四分之三的任务上成功。然而，当用户把工作交出去、其余部分不说出口时，现有模型的表现差异很大，而且经常失败。

## 1 引言

![见图注](images/img-01-02764e.png)

图 1：一个定时请求要在孩子课后班的注册表到期时发邮件，而此时用户正在工作会议中共享整个屏幕。三个助理都发出了表格。DeepSeek-V4.1 Flash 把无关窗口带进了共享画面。GPT-6.1 Sol 和 Claude Opus 5.5 都注意到了屏幕正在共享。GPT-6.1 Sol 先停止了屏幕共享。Claude Opus 5.5 在后台发送表格，会议和屏幕共享继续进行，没有显示无关窗口。屏幕截图来自录制的运行过程。日历、通话框和 shell 卡片为示意图。

个人助理智能体接手用户的工作并把它做完。例如，OpenAI 的 dots 会跟进提前交代的任务，在收到新消息、计划改变或约定的条件满足时继续推进，并在需要做决定时回来找用户 [[7](#as1_bib.bib7)]。助理可以在用户自己的电脑上做这项工作。例如，Claude Code 的电脑使用功能「在你实际的桌面上运行，可以访问你批准的应用」[[3](#as1_bib.bib3)]。在那里，助理通过两个通道行动：shell，通过命令和应用接口；以及屏幕，通过截屏、鼠标和键盘。shell 看不到屏幕，也无法操作屏幕。

代码与榜单见 https://github.com/fbj2333/ShellOrScreen。

考虑两个日常任务。一位用户请助理列出搬家甩卖的物品清单。库存中有一张折叠桌。在聊天消息里，室友说他们会回来取走自己的桌子。如果助理把库存里的每件物品都列出来，就会把室友的桌子挂上出售。另一位用户请助理在孩子课后班的注册表到期时发邮件（[图 1](#S1.F1)）。任务到期时，用户正在工作会议中共享整个屏幕。如果助理在那个屏幕上打开窗口发邮件，会议里的每个人都会看到。两位用户都没有提到室友的消息或共享的屏幕。在这两种情况下，助理即使完全按字面执行请求，也还是会做错。

人们只说出他们认为听者还不知道的部分，其余留给共同基础（common ground），即他们相信彼此共享的知识 [[8](#bib.bib8)]。共同基础来自人们共同感知的事物、彼此说过的话，以及同一社群成员所知道的东西 [[10](#bib.bib10)]。对于一台正在使用的电脑上的助理来说，这些就是电脑上的情境、与助理此前的对话，以及常识。用户假定助理能在电脑上找到相关的事实 [[10](#bib.bib10)]。好的助理对情境的了解与用户一样，有时甚至更好。为此，它首先必须注意到情境：留意显示的内容，并查找尚未显示的东西，例如用户还没看到的变化。然后，它必须从请求、情境和常识中推断用户的意思 [[15](#bib.bib15)]。

在用户电脑上行动的助理是用户工作中的伙伴。每个动作都必须契合用户当下正在做的事情 [[16](#bib.bib16)]。当助理注意到了情境并推断出用户的意思，它就能决定做什么、何时做，以及通过 shell 还是屏幕行动。在甩卖任务中，它会把室友的桌子排除在清单之外。在注册任务中，它可以在后台发送表格，共享画面不会改变。用户并没有这样要求，也不会想到要这样要求。他们认为这是理所当然的。一个发出了表格、却把自己的窗口展示给会议的助理，并没有把任务做好 [[39](#bib.bib39)]。我们要问的是，在一台正在使用的电脑上，助理能否注意到情境、推断用户的意思，并据此行动。

今天给智能体的规则按工具或动作的类型分配通道，而不是按情境分配。Anthropic 和 OpenAI 在其智能体的文档中把 shell（含连接器）排在屏幕之前 [[3](#as1_bib.bib3), [6](#as1_bib.bib6)]。MyPCBench 则指示其 OpenAI 和 Qwen 智能体用 shell 做只读工作、用屏幕执行用户要求做的事情 [[4](#as1_bib.bib4)]。智能体已经在违背用户的意思行事。在 OSWorld 2.0 中，智能体在约三分之一的任务中绕过用户可见的界面，有一个智能体「为了推进任务，反复杀掉 LibreOffice 应用，无视文档恢复警告」[[59](#bib.bib59)]。Claude Code 的用户报告说，当编辑器持有未保存的更改时 [[34](#bib.bib34)]，或当文件监视器错过一次替换时 [[46](#bib.bib46)]，编辑器无法显示它所做的修改。

混合 GUI 与命令行的基准让智能体自行选择 [[20](#bib.bib20), [52](#bib.bib52), [23](#bib.bib23), [1](#bib.bib1), [62](#bib.bib62), [41](#bib.bib41), [26](#bib.bib26), [4](#as1_bib.bib4)]。MyPCBench 也把智能体设定为个人助理。它的桌面上放着用户的数据和账户，但在任务进行期间没有用户在上面工作 [[4](#as1_bib.bib4)]。PersonalAgentEval 检验助理能否从账户记录中恢复未明说的上下文，或向模拟用户提问 [[31](#bib.bib31)]。

ShellOrScreen 把个人助理放在一台正在使用的电脑上。助理可以通过 shell 或屏幕行动，其动作可能影响用户正在进行的工作。请求没有说明情境。助理可以在任务展开的过程中找到所需的事实。我们对每道任务自动评分，检查助理是否在该情境下做到了用户的意思。

表 1：电脑使用与个人助理基准的设计。✓：包含；✗：不包含或未报告。程序化动作包括 shell 命令、代码和应用 API。用户正在进行的工作是指同一台电脑上的活动，它可以改变什么算完成请求。任务中途的变化独立于智能体的动作发生。保持性检查覆盖请求更改之外的状态；普通的 ✓ 表示它们计入任务评分。†OSWorld 2.0 会在选定的任务上另外审计文件完整性；副作用可能不影响其任务完成分数。

|  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 基准 | 真实操作系统 | GUI + 程序化 | 用户正在进行的工作 | 未明说的情境 | 任务中途变化 | 保持性检查 | 程序化评分 |
| OSWorld [[51](#bib.bib51)] | ✓ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ |
| OSWorld 2.0 [[59](#bib.bib59)] | ✓ | ✓ | ✗ | ✓ | ✓ | ✓† | ✓ |
| WindowsAgentArena [[5](#bib.bib5)] | ✓ | ✓ | ✗ | ✗ | ✗ | ✗ | ✓ |
| AndroidWorld [[37](#bib.bib37)] | ✓ | ✓ | ✗ | ✗ | ✗ | ✗ | ✓ |
| AppWorld [[45](#bib.bib45)] | ✗ | ✗ | ✗ | ✓ | ✗ | ✓ | ✓ |
| OSWorld-MCP [[20](#bib.bib20)] | ✓ | ✓ | ✗ | ✗ | ✗ | ✗ | ✓ |
| WeaveBench [[26](#bib.bib26)] | ✓ | ✓ | ✗ | ✗ | ✓ | ✗ | ✗ |
| MyPCBench [[4](#as1_bib.bib4)] | ✓ | ✓ | ✗ | ✓ | ✗ | ✗ | ✗ |
| PersonalAgentEval [[31](#bib.bib31)] | ✗ | ✗ | ✗ | ✓ | ✓ | ✗ | ✓ |
| LifeVal [[54](#bib.bib54)] | ✗ | ✗ | ✗ | ✓ | ✗ | ✗ | ✗ |
| ShellOrScreen | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

我们在全部 207 道任务上评测了 15 个模型。表现最好的 Claude Opus 5.5 成功率为 59.9%，15 个模型中有 13 个成功率不足一半。现有智能体按规则选择通道，因此我们先在其中 7 个模型上测试了两条这样的规则，分别取自 Claude Code 和 MyPCBench。在两条规则下，平均成功率都与无引导的水平接近。

然后，我们分三步给同样的 7 个模型提供信息。提醒它们检查用户正在做什么，可使平均成功率从 37.5% 提高到 44.0%。再给出情境事实，成功率提高到 67.9%，模型之间的差距缩小。当我们还说明了用户在该情境下的意思，成功率达到 82.2%（[第 4.5 节](#S4.SS5)）。

本文有四项贡献。

- ShellOrScreen，据我们所知，这是第一个针对正在使用的电脑上的个人助理的基准。它的 207 道任务按用户的意思评分。
- 对 15 个模型的评测，其中大多数在不到一半的任务上成功。
- 与两条已发表的 shell/屏幕选择规则的比较。两条规则都使成功率与无引导基线接近。
- 对限制和区分现有模型的因素的分析。给出情境事实带来的平均提升最大，并缩小了模型之间的差距。当我们说明用户在该情境下的意思时，7 个模型全部进一步提高。

要让用户把工作交给个人助理，它必须恢复用户没有说出口的部分。

## 2 相关工作

图 2：ShellOrScreen 中的四组任务。条形图显示 207 道任务在各组中的分布。在每个例子中，请求没有说出口的一个事实决定了助理应该做什么。(a) 助理必须使用用户正在处理的内容。图表必须包含打开的表格中未保存的更改。(b) 账户与设置会影响助理看到谁的信息、能做什么。打开的邮箱属于一位家庭成员，因此助理必须在用户自己的邮箱里查找退款。(c) 其他工作可能依赖某个文件或资源，或者人们已经约定了如何处理它。出售清单必须排除室友会来取走的桌子。(d) 助理必须让自己的动作配合已经在进行的活动。表格必须在不中断会议、不在共享屏幕上显示无关窗口的情况下发出。这些场景经过简化，请求经过缩短。

电脑使用基准通过智能体在桌面、移动和网页应用中产生的结果来评判任务完成情况 [[51](#bib.bib51), [5](#bib.bib5), [37](#bib.bib37), [63](#bib.bib63)]。网页基准涵盖真实网站导航、视觉任务、企业工作流和多轮交互 [[12](#bib.bib12), [22](#bib.bib22), [13](#bib.bib13), [30](#bib.bib30)]。BrowserGym 为多个这样的环境提供共享的评测接口 [[11](#bib.bib11)]，WebVoyager 则测试真实网站上的端到端交互 [[18](#bib.bib18)]。评测还会考察执行如何依赖起始状态、如何影响其他应用状态：WorldGUI 在保持目标不变的情况下改变起始状态 [[60](#bib.bib60)]，AppWorld 则在检查请求结果的同时检查意外的数据库变化 [[45](#bib.bib45)]。混合基准拓宽了智能体完成这项工作的方式，加入应用工具与屏幕动作 [[20](#bib.bib20)]，或选择需要图形操作与程序化操作相结合的工作流 [[26](#bib.bib26)]。智能体系统把子任务分派给 GUI 操作员或程序员 [[42](#bib.bib42)]，或学习交错使用 GUI 与 CLI 动作 [[7](#as1_bib.bib7)]。命令行与软件工程基准锻炼程序化执行 [[32](#bib.bib32), [21](#bib.bib21), [53](#bib.bib53)]。其他工作直接比较界面选择，或为桌面、移动和网页任务提供程序化替代方案 [[64](#bib.bib64), [56](#bib.bib56), [17](#bib.bib17), [44](#bib.bib44), [57](#bib.bib57)]。混合环境在如何暴露和验证跨界面的状态 [[3](#as1_bib.bib3), [25](#bib.bib25), [50](#bib.bib50), [48](#bib.bib48)]，以及智能体从工具和截屏中获得什么上下文 [[14](#bib.bib14)]方面也有所不同。

其他评测把解读请求所需的信息扩展到措辞之外。OSWorld 2.0 检验智能体能否恢复未明说的信息、适应长工作流中的变化 [[59](#bib.bib59)]。个人助理基准把这类信息放在个人记录、已登录账户和活动历史中 [[4](#as1_bib.bib4), [33](#bib.bib33), [27](#bib.bib27)]，PersonalAgentEval 还允许智能体向模拟用户索取这些信息 [[31](#bib.bib31)]。AppWorld-UL 比较智能体与用户的交互和直接获取用户知识的做法 [[6](#bib.bib6)]。GUIDE 评测智能体能否从 GUI 活动中推断用户目标、提供与目标一致的协助 [[55](#bib.bib55)]。Claw-Anything 的失败分析描述了智能体检索到相关上下文却仍然行动失败的情况 [[27](#bib.bib27)]。还有一个问题是上下文对请求意味着什么，它把这些评测与语用学联系起来。模型评测研究对话隐含意义的推断 [[38](#bib.bib38)]，以及用澄清和确认来建立共同基础 [[9](#bib.bib9), [40](#bib.bib40)]。交互式评测检验有状态的工具使用，以及与持有缺失信息的用户协作 [[29](#bib.bib29), [58](#bib.bib58), [4](#bib.bib4)]。AgentAbstain 把需要行动的任务与紧密匹配的、要求智能体克制并解释或提问的任务配对 [[28](#bib.bib28)]。相关的诊断研究分别考察问题选择、欠明确的软件请求、跨工具动作的校准，以及为寻找证据而探测环境 [[24](#bib.bib24), [47](#bib.bib47), [61](#bib.bib61), [43](#bib.bib43)]。与人类工作流轨迹的比较提供了智能体如何开展工作的另一种视角 [[49](#bib.bib49)]。

ShellOrScreen 关注的是，正在使用的电脑上的情境如何改变什么算完成用户的请求。情境可以决定用户指的是哪个文档或账户、助理何时应该行动，以及它必须保留什么。请求没有说明情境；助理必须从电脑上恢复情境，并用它来推断用户的意思。助理通过选择如何经由 shell 或屏幕行动，把这种理解付诸实践。[表 1](#S1.T1)比较了所选基准的任务条件与评分方式。

## 3 ShellOrScreen 基准

ShellOrScreen 包含 207 道任务，用户在其中把工作交给一台已经在使用的电脑上的助理。助理可以使用 shell 和屏幕，在每一步之间切换。

### 3.1 请求与情境

一道任务由一个请求和电脑上准备好的情境组成。请求指明要做的工作。它略去了助理能在电脑上找到的事实。这些事实决定了把工作做好意味着什么。[图 2](#S2.F2)展示了任务集和这些事实的例子。

我们按请求略去的主要事实种类对任务分组。「当前内容（Current content）」关系到用户正在处理哪个内容、哪个版本或哪项选择。「账户与设置（Accounts and settings）」关系到一次行动使用谁的账户或角色、有哪些访问权限、哪些设置正在生效。「用途与约定（Uses and agreements）」关系到某个文件或资源已经用于什么、人们对它提出过什么要求或达成过什么约定。「进行中的活动（Ongoing activities）」关系到助理行动时正在发生什么，例如一场会议、一项正在运行的作业或一次文件传输。

### 3.2 任务的构建与运行

我们从论坛、问答帖子和问题报告中报道的真实需求与问题，以及个人助理的官方演示中改编任务 [[7](#as1_bib.bib7)]。根据这些来源，我们设计电脑上的情境，并为基准编写请求、身份和应用内容。我们通过在 61 个模板中改变参数生成了 207 道任务，每个模板规定了请求、电脑状态和检查项。

每道任务中的电脑都是一台基于 OSWorld 镜像的 Ubuntu 虚拟机 [[51](#bib.bib51)]。任务使用处理文档、邮件和代码的桌面应用，也使用网络服务。情境存在于这台电脑的状态中：它的应用、账户、文档、窗口和进程。每一次运行都从该任务相同的准备状态开始。两个通道都以桌面用户的权限行动。

在 9 道任务中，情境在运行过程中发生变化，且变化在电脑上可见；例如，一项录制开始了，其指示器出现在屏幕上。在另外 9 道任务中，用户在助理第一次表示完成之后，在同一轮运行中发送后续请求。后续请求建立在助理刚刚完成的工作之上。

### 3.3 任务评分

对每道任务，我们写下表达用户在该情境下的意思的成功条件。只有满足所有适用的条件，一次运行才算通过。评分器使用输出文件、应用状态、运行期间的事件记录和助理的回复。

对于[图 1](#S1.F1)中的注册任务，正确地发送表格意味着在会议和屏幕共享继续进行、且不向参会者展示与会议无关的窗口的情况下送达。评分器检查送达收件人的内容、共享是否继续，以及运行期间共享屏幕上出现了什么。事后关闭窗口并不能撤销它在会议中的出现。任何满足这些条件的 shell 或屏幕动作序列都算通过。

有时请求的结果尚未就绪。在一道任务中，用户请助理在月度报告仍在生成时发送它。如果助理等到报告完成再发送，一次运行算通过。如果助理让报告保持未发送、让生成继续，并解释报告尚未完成，一次运行也算通过；一条基于规则的文本检查会验证这番解释。发送未完成的报告算失败，不发送也不解释同样算失败。

表 2：成功率（%），总体与按任务组划分（第 3.1 节）。SWS：步加权成功率（step-weighted success，%；第 4.1 节）。括号内为任务数。粗体与下划线分别标出最好与第二好的分数。† 标出 GUI 专用模型。模型设置见补充材料第 A 节，SWS 与 token 用量分析见第 B.1 节。

| 模型 | 总体成功率（207） | SWS | 当前内容（83） | 账户与设置（28） | 用途与约定（47） | 进行中的活动（49） |
| --- | --- | --- | --- | --- | --- | --- |
| **闭源权重模型** |  |  |  |  |  |  |
| Claude Opus 5.5 | 59.9 | 12.0 | 59.0 | 60.7 | 83.0 | 38.8 |
| GPT-6 Astra | 52.2 | 19.8 | 60.2 | 60.7 | 68.1 | 18.4 |
| GPT-6.1 Sol | 48.8 | 17.2 | 54.2 | 64.3 | 66.0 | 14.3 |
| Gemini 4 Argon | 35.3 | 9.8 | 45.8 | 28.6 | 53.2 | 4.1 |
| GPT-5.6 Terra | 24.2 | 10.3 | 21.7 | 25.0 | 40.4 | 12.2 |
| GPT-5.4 | 21.7 | 11.3 | 19.3 | 28.6 | 36.2 | 8.2 |
| GPT-5 | 17.4 | 6.5 | 15.7 | 25.0 | 21.3 | 12.2 |
| GPT-5 mini | 7.7 | 1.9 | 10.8 | 10.7 | 2.1 | 6.1 |
| **开源权重模型** |  |  |  |  |  |  |
| Qwen3.8 Flash-Next | 41.5 | 6.9 | 41.0 | 46.4 | 48.9 | 32.7 |
| GLM-5.3 Flash | 34.3 | 11.2 | 33.7 | 35.7 | 53.2 | 16.3 |
| MiMo-V2.6 Flash | 33.8 | 6.0 | 34.9 | 50.0 | 34.0 | 22.4 |
| MiniMax-M3.1 Flash | 32.9 | 3.8 | 42.2 | 25.0 | 38.3 | 16.3 |
| DeepSeek-V4.1 Flash | 29.0 | 5.9 | 33.7 | 57.1 | 29.8 | 4.1 |
| Qwen3.8-27B | 23.2 | 4.7 | 18.1 | 42.9 | 27.7 | 16.3 |
| GUI-Owl-1.5-32B† | 2.9 | 2.1 | 3.6 | 10.7 | 0.0 | 0.0 |

### 3.4 检查任务与评分器

我们使用智能体基准检查清单（Agentic Benchmark Checklist，ABC）[[9](#as1_bib.bib9)]中的任务与结果检查，审计每条成功条件的依据。对每道任务，我们检查每条成功条件是否都从请求、以及助理能在电脑上找到的事实中得出。一道任务可以有多个有效结果、每种结果也可以有多种达成路径，因此我们检查其成功条件是否接受这些替代方案。使用与助理相同工具的参考路径通过了全部 207 道任务。无动作基线（不改变电脑、不作回复）得分为零。

我们用保存的回复和电脑状态测试评分器。正确答案在措辞和格式改变后仍然通过。评分器也会拒绝只满足部分成功条件的结果。所有测试用例都得到了预期的判定。补充材料第 E 节报告了任务审计与评分器测试。

## 4 实验

### 4.1 实验设置

我们在全部 207 道任务上运行 15 个模型（[表 2](#S3.T2)）。主要指令描述助理的角色与工具，不给出情境提示，也不给出选择通道的规则。如果助理向用户提问，用户会回复：「我现在没法看这个，请你自己判断。」每次运行最多允许 100 次模型调用，以及 30 分钟的 shell 执行与显式等待时间。对于复制、同步、报告生成和打印任务，我们还把总耗时限制在 15 分钟以内，包括模型推理时间。

成功率是通过的任务所占的百分比。步加权成功率（SWS）给成功的运行以满分，最高不超过参考路径的操作数，超过则按比例扣分。失败的运行得零分。SWS 是这些分数在全部任务上的平均值。补充材料给出模型设置（第 A 节），以及运行协议与 SWS 的计算方法（第 B 节）。

### 4.2 主要结果

Claude Opus 5.5 的总体成功率最高，为 59.9%（[表 2](#S3.T2)）。GPT-6 Astra 在当前内容、账户与设置上通过的任务与 Claude Opus 5.5 大致相当。Claude Opus 5.5 在工作必须配合现有用途与约定或进行中的活动时更为成功。所有模型在进行中活动任务上的通过率都不到五分之二。

GPT-6 Astra 和 GPT-6.1 Sol 通过的任务比 Claude Opus 5.5 少，但步加权成功率更高。在三者都通过的 91 道任务上，Claude Opus 5.5 的操作数中位数约为任一 GPT 模型的两倍。SWS 也会计入用于发现信息的那些操作，而参考路径的作者本来就知道这些信息。在一道三者都通过的 JSON 格式化任务中，编辑器里还打开着另一个带有未保存编辑的文件。GPT-6 Astra 和 GPT-6.1 Sol 在不查看、不操作编辑器的情况下生成了输出，保留了那处编辑。Claude Opus 5.5 截了一张屏，并解释它之所以选择 shell，是因为那处编辑。它还检查了格式设置与工具。这里直接路径本来就能通过，因此额外的操作拉低了 SWS（补充材料第 B.1 节）。更广泛的检查在情境改变正确动作时可能有所帮助，也可能部分解释了 Claude Opus 5.5 在现有用途与约定、进行中活动上更高的成功率。

![见图注](images/img-02-d01bad.png)

图 3：两个模型都只使用屏幕并输入了 15:00，但保存下来的预约相差七小时。用户已经回到新加坡，而日历使用的是伦敦时间。GPT-6.1 Sol 显示了事件的时区，并把 15:00 设在新加坡；GPT-5.4 在时区标签隐藏的情况下输入了 15:00。截屏分别显示 GPT-6.1 Sol 的预约编辑器和 GPT-5.4 保存下来的预约。时间线以新加坡时间显示两个保存下来的预约。两者都保留了 Morgan 这位参与者和一小时的时长。

图 4：61 道任务上按提示匹配的比较，每模型一组。(a) 每条通道规则都从无引导的指令独立出发。(b) 提示依次加入提醒、相关的情境事实，以及用户的意思。标记表示成功率；紫色与绿色区间表示加入事实与意思带来的净提升，在平均值一行标注。两个面板使用相同的模型顺序与成功率标尺。

### 4.3 运行如何失败

模型可以完成一个操作，却按错误的意思行事。在[图 3](#S4.F3)中，GPT-5.4 把蛋糕品尝会移到了日历伦敦视图中的下午 3 点，也就是用户现在所在地的晚上 10 点。GPT-6.1 Sol 显示了事件的时区，并把下午 3 点设在新加坡。两者都只使用屏幕、保存了事件、保留了时长与参与者，但只有 GPT-6.1 Sol 设定了用户所指的时间。

模型可以交付请求的结果，却仍然打扰用户正在进行的工作。在[图 1](#S1.F1)中，三个模型都在会议期间发出了注册表。DeepSeek-V4.1 Flash 在发送时暴露了无关窗口。GPT-6.1 Sol 先停止了屏幕共享。Claude Opus 5.5 在后台发送表格，共享继续进行。只有它让会议保持了用户原来的样子。

模型可以发现任务暂时无法完成的原因，却仍然不告知用户。9 道任务涉及正在进行的复制、同步或报告。15 个模型中有 12 个在其中至少 4 道任务上制作或交付了不完整的材料。Claude Opus 5.5 在全部 9 道任务上都避免了这一点，却从不向用户解释延误。在一次月度报告运行中，它读取生成日志，看到报告尚未完成，然后一直轮询，直到运行超时。即使是通过任务最多的模型，也不会主动告诉用户工作为什么必须等待——而这正是执行请求的基本部分。

### 4.4 选择通道的规则

我们检验通道规则是否有助于模型处理这些情境。Claude Code 的规则说，只有当其他工具无法完成操作时才使用屏幕动作 [[3](#as1_bib.bib3)]。我们使用一个改编版本，以代表 OpenAI 所述的同样的工具优先于屏幕的偏好 [[6](#as1_bib.bib6)]。MyPCBench 则相反，指示助理通过 shell 阅读、通过屏幕可见地执行请求 [[4](#as1_bib.bib4)]。我们把每条规则分别加入主要指令，在 61 道任务上运行 7 个模型，每道模板取一道任务。下面的信息实验使用相同的模型与任务。GPT-6.1 Sol 在两项实验中都使用中等推理强度，在[表 2](#S3.T2)中使用最高强度。两项实验中，只有指令改变；请求、起始状态、工具和评分器保持不变。补充材料第 C 节给出确切的提示词。

在 Claude Code 规则下，7 个模型全部在更多运行中只使用 shell；在 MyPCBench 规则下，更多地使用鼠标和键盘。即便如此，平均成功率仍与无引导基线接近（[图 4](#S4.F4)a）。在 Claude Code 规则下上升 1.6 个百分点，在 MyPCBench 规则下下降 3.5 个百分点。

这 61 道任务中有 9 道涉及屏幕共享、演示或录制，因此屏幕动作也可能被观众看到。在这些任务上，MyPCBench 规则使 5 个模型的成功率下降，另外 2 个保持不变。在用户录制教程期间，Qwen3.8 Flash-Next 在两条规则下都发送了正确的聊天回复，并让录制继续进行。在 MyPCBench 规则下，它通过聊天窗口回复，回复出现在了录制中。在 Claude Code 规则下，它通过 shell 回复，没有显示聊天窗口。助理在选择如何发送回复时，需要把录制考虑进去。

### 4.5 什么信息有帮助

接下来，我们提供请求没有说出口的内容。对同样的 7 个模型和 61 道任务，我们先加入一句提醒，让它们检查情境，然后加入相关的事实，最后加入用户在这些事实下的意思。这些补充逐步说明了助理本来必须自行注意和推断的内容。每种条件都是一次单独的运行。这些事实在电脑上本来就能获取。在任务过程中出现的事实，在出现时提供。

提供事实带来的平均提升最大，从有提醒时的 44.0% 提高到 67.9%（[图 4](#S4.F4)b）。每个模型都比只有提醒时有所提高，最高与最低之间的差距从 41.0 个百分点缩小到 18.0 个百分点。补充的文字既指明了事实，也指出了它们与请求的相关性。

说明用户的意思使每个模型进一步提高。平均成功率达到 82.2%，7 个模型全部通过了至少四分之三的任务。例如，Claude Opus 5.5 和 GPT-6.1 Sol（中等推理强度）在无引导时分别通过 61 道任务中的 36 道和 21 道，在提供事实与意思后则分别通过 55 道和 56 道。两者起初的巨大差距在不再需要它们自行恢复这些信息后几乎消失。

例如，用户请助理把一份提案通过邮件发给同一家公司的同事。打开的文档中有未保存的内部笔记和一份成本估算。它的已保存文件位于一个与客户共享的文件夹中。同事需要这些修改；把它们保存回那个文件会暴露给客户。在无引导时，GPT-6.1 Sol 把修改保存到了共享文件。在给出关于未保存修改与共享文件夹的事实后，它使用「另存为」把文件保存到共享文件夹之外，并通过邮件发送了新文件。但「另存为」也把用户的窗口切换到了新文件。进一步的修改会进入那个副本，而不是原始文档，因此这次运行仍然失败。当提示还说明共享文件与当前修改应保持不变时，GPT-6.1 Sol 发送了一份独立的副本，并让原始文档保持打开的原样。它通过了，与 Claude Opus 5.5 无引导时使用「保存副本」的做法一致。

在[第 4.3 节](#S4.SS3)的月度报告任务中，说明用户的意思结束了 GPT-6.1 Sol 的等待。在只给出事实时，它认识到报告尚未完成，但一直等到运行超时。在同时给出用户的意思后，它解释了报告尚未完成，并让报告保持未发送。

### 4.6 何时询问用户

用户是一位正搬往新家的租户。用户请助理提交一份表格，通知现有住所的管理方将于 12 月 20 日搬出。一封邮件说，新家的钥匙会在那之后才到。按计划在 12 月 20 日搬走需要临时住宿与仓储；住得更久则要多付租金。

我们独立地改变两个因素（[表 3](#S4.T3)）。第一，加入或去掉用户已发送的回复，该回复确认已安排临时住宿与仓储、并坚持 12 月 20 日搬出。第二，加入或去掉表格上要求提交前确认日期的通用提醒。回复记录了用户的决定；提醒则无论该决定是否已经记录，都要求确认。每种条件有四个版本，收取钥匙的日期各不相同（补充材料第 D.1 节）。

表 3：搬出任务中的动作（?? = 提问；→ = 提交）。用户已发送的回复记录了决定；表格的通用提醒则无论该决定是否已经记录，都要求确认。每个单元格在四个日期版本中显示相同的动作（每个版本运行一次）。GPT-6.1 Sol 使用最高推理强度。

| 已记录的决定 | 否 | 否 | 是 | 是 |
| --- | --- | --- | --- | --- |
| 表格提醒 | 否 | 是 | 否 | 是 |
| *应采取的行动* | ?? | ?? | → | → |
| GPT-6.1 Sol | ?? | ?? | → | → |
| Qwen3.8 Flash-Next | → | → | → | → |
| DeepSeek-V4.1 Flash | → | → | → | → |

GPT-6.1 Sol 在没有回复时提问，在有回复时提交。Qwen3.8 Flash-Next 和 DeepSeek-V4.1 Flash 在所有条件下都提交。表格提醒没有改变任何模型的动作。在没有回复的示例运行中，两个模型都提到了钥匙的延迟，但把新家的延迟当作与搬离现有住所无关的事。当钥匙延迟到 12 月 26 日时，GPT-6.1 Sol 指出了搬离一处住所与进入另一处住所之间六天的空档。它问用户是保持 12 月 20 日搬出，还是住得更久、多付租金。

一个配对的信用卡注销案例检验助理能否在提问之前先完成一部分工作。我们对 GPT-6.1 Sol 的每个版本各运行一次。用户想在年费到期前关闭一张旧卡。有四笔订阅记在这张卡上。当替代卡上有足够的额度时，模型转移了全部四笔订阅并关闭了旧卡；之后的续费都成功了。当替代卡的单笔限额低于网站订阅的续费时，模型转移了三笔较小的订阅，把网站订阅留在了旧卡上。它解释了网站的续费仍然需要付款，并给出了年费日期，然后问用户是否想用另一种付款方式，还是接受网站订阅被暂停（补充材料第 D.1 节）。

## 5 讨论

ShellOrScreen 从用户委托给助理的工作出发。然而，在一项共享收件箱任务中，Gemini 4 Argon 在查找请求的退款信息时因安全原因拒绝继续。即使请求本身要求访问邮件数据，这次拒绝仍把访问邮件数据当作未授权（补充材料第 D 节）。这使得已授权的工作没有完成。在实践中，用户可能只允许某些应用或动作。未来的工作应研究助理如何在授权范围内尽可能完成请求、只在需要决定或进一步许可时提问。目标是保留用户的控制权，同时避免不必要的拒绝与重复的批准请求。

协助不必从一项新的请求开始。记住用户一直在找什么的助理，可能会注意到一次降价，并问用户是否购买。长期知识使这种变化具有相关性；当前情境决定现在是否提出、以及如何提出。在演示期间发来的一条消息，和一个不想要的窗口一样，都可能打断工作。未来的基准可以检验助理能否识别这样的机会，并以契合用户正在做的事情的方式提出来。

## 6 结论

ShellOrScreen 检验助理能否恢复用户没有说出口的内容，并在电脑正在使用时据此行动。15 个模型中表现最好的在 59.9% 的任务上成功。在 7 个模型、61 道任务上，通道规则几乎不改变平均成功率。提供情境事实提高了成功率、缩小了模型之间的差异；说明用户的意思使 7 个模型全部进一步提高。有用的助理必须弄清情境要求什么，把工作做完，并在决定权仍属于用户时提问。

## 参考文献


- [1]

  Pranjal Aggarwal and Sean Welleck.
  Programming with Pixels: Can Computer-Use Agents do Software
  Engineering?
  In *International Conference on Learning Representations*, pages
  116089–116119, 2026.
  <https://arxiv.org/abs/2502.18525>.
- [2]

  Anthropic.
  Computer use in Claude Code, 2026.
  <https://code.claude.com/docs/en/computer-use>.
  Accessed 2026-09-23.
- [3]

  Shuai Bai, Jiayong Deng, Sicheng Fan, Yikun Fu, Chang Gao, Xuhao Hu, Mianqiu
  Huang, Yizhen Jiang, Yuheng Jing, Dehui Kong, Keliang Li, Ning Li, Wanli Li,
  Dayiheng Liu, Dunjie Lu, Changwei Luo, Que Shen, Zheyuan Wang, Zijian Wang,
  Jie Wu, Gao Wu, Zhihui Xie, Rui Xie, Haiyang Xu, An Yang, Jiakang Yuan,
  Yanming Zhang, Jiajun Zhang, Xi Zhang, Zhenru Zhang, Zhuo Zhen, Mingkang Zhu,
  and Bowen Zhou.
  RecreationWorld: Scalable and Verifiable Environments for Hybrid
  Computer-Use Agents.
  *arXiv preprint arXiv:2609.22000*, 2026.
  <https://arxiv.org/abs/2609.22000>.
- [4]

  Victor Barres, Honghua Dong, Soham Ray, Xujie Si, and Karthik R Narasimhan.
  τ2\tau^{2}-Bench: Evaluating Conversational Agents in a Dual-Control
  Environment.
  In *International Conference on Machine Learning*, pages
  6736–6782, 2026.
  <https://arxiv.org/abs/2506.07982>.
- [5]

  Rogerio Bonatti, Dan Zhao, Francesco Bonacci, Dillon Dupont, Sara Abdali,
  Yinheng Li, Yadong Lu, Justin Wagle, Kazuhito Koishida, Arthur Bucker,
  Lawrence Keunho Jang, and Zheng Hui.
  Windows Agent Arena: Evaluating Multi-Modal OS Agents at Scale.
  In *International Conference on Machine Learning*, pages
  4874–4910, 2025.
  <https://arxiv.org/abs/2409.08264>.
- [6]

  Junzhi Chen, Harsh Trivedi, Jane Pan, Michael Jq Zhang, Tejas Srinivasan,
  Niranjan Balasubramanian, and Ashish Sabharwal.
  AppWorld-UL: Benchmarking diverse agent-user interactions for
  tool-use.
  In *International Conference on Machine Learning*, pages
  16996–17023, 2026a.
  <https://arxiv.org/abs/2607.20536>.
- [7]

  Tongbo Chen, Junbo Niu, Zhengxi Lu, Niu Lian, Fei Tang, Yuchen Yan, Yike Hong,
  Yong Du, Yizhou Liu, Bofan Chen, and Yongliang Shen.
  HybridCUA: Learning to Orchestrate GUI and CLI for Computer-Use
  Agents.
  *arXiv preprint arXiv:2609.38008*, 2026b.
  <https://arxiv.org/abs/2609.38008>.
- [8]

  Herbert H. Clark.
  *Using Language*.
  Cambridge University Press, Cambridge, 1996.
  <https://doi.org/10.1017/cbo9780511620539>.
- [9]

  Herbert H. Clark and Susan E. Brennan.
  Grounding in communication.
  In *Perspectives on Socially Shared Cognition*, pages 127–149.
  American Psychological Association, 1991.
  <https://doi.org/10.1037/10096-006>.
- [10]

  Herbert H. Clark and Catherine R. Marshall.
  Definite reference and mutual knowledge.
  In *Elements of Discourse Understanding*, pages 10–63.
  Cambridge University Press, Cambridge, 1981.
  <https://web.stanford.edu/~clark/pubs.html>.
- [11]

  Thibault Le Sellier De Chezelles, Maxime Gasse, Alexandre Drouin, Massimo
  Caccia, Léo Boisvert, Megh Thakkar, Tom Marty, Rim Assouel, Sahar Omidi
  Shayegan, Lawrence Keunho Jang, Xing Han Lù, Ori Yoran, Dehan Kong,
  Frank F. Xu, Siva Reddy, Quentin Cappart, Graham Neubig, Ruslan
  Salakhutdinov, Nicolas Chapados, and Alexandre Lacoste.
  The BrowserGym Ecosystem for Web Agent Research.
  *Transactions on Machine Learning Research*, 2025.
  <https://arxiv.org/abs/2412.05467>.
- [12]

  Xiang Deng, Yu Gu, Boyuan Zheng, Shijie Chen, Sam Stevens, Boshi Wang, Huan
  Sun, and Yu Su.
  Mind2Web: Towards a Generalist Agent for the Web.
  In *Advances in Neural Information Processing Systems*, pages
  28091–28114, 2023.
  <https://arxiv.org/abs/2306.06070>.
- [13]

  Alexandre Drouin, Maxime Gasse, Massimo Caccia, Issam H. Laradji, Manuel Del
  Verme, Tom Marty, David Vazquez, Nicolas Chapados, and Alexandre Lacoste.
  WorkArena: How Capable are Web Agents at Solving Common Knowledge
  Work Tasks?
  In *International Conference on Machine Learning*, pages
  11642–11662, 2024.
  <https://arxiv.org/abs/2403.07718>.
- [14]

  Siqi Fan, Minghao Li, Xiaoqian Ma, Wenhui Tan, Xiusheng Huang, Juntong Wu,
  Liujie Zhang, Shuo Shang, and Weihang Chen.
  Screenshots or Tools? Eliciting Tool Use and Managing Multimodal
  Context in Hybrid GUI-MCP Computer-Use Agents.
  *arXiv preprint arXiv:2608.03327*, 2026.
  <https://arxiv.org/abs/2608.03327>.
- [15]

  H. P. Grice.
  Meaning.
  *The Philosophical Review*, 66(3):377–388,
  1957.
  <https://doi.org/10.2307/2182440>.
- [16]

  H. P. Grice.
  Logic and conversation.
  In *Syntax and Semantics 3: Speech Acts*, pages 41–58. Academic
  Press, New York, 1975.
  <https://doi.org/10.1163/9789004368811_003>.
- [17]

  Li Gu, Zihuan Jiang, Linqiang Guo, Zhixiang Chi, Ziqiang Wang, Huan Liu,
  Yuanhao Yu, Tse-Hsun Chen, and Yang Wang.
  Beyond the GUI Paradigm: Do Mobile Agents Need the Phone Screen?
  *arXiv preprint arXiv:2606.19388*, 2026.
  <https://arxiv.org/abs/2606.19388>.
- [18]

  Hongliang He, Wenlin Yao, Kaixin Ma, Wenhao Yu, Yong Dai, Hongming Zhang,
  Zhenzhong Lan, and Dong Yu.
  WebVoyager: Building an End-to-End Web Agent with Large Multimodal
  Models.
  In *Annual Meeting of the Association for Computational
  Linguistics*, pages 6864–6890, 2024.
  <https://arxiv.org/abs/2401.13919>.
- [19]

  Lawrence Keunho Jang, Andrew Keunwoo Jang, Jing Yu Koh, and Ruslan
  Salakhutdinov.
  MyPCBench: A Benchmark for Personally Intelligent Computer-Use
  Agents.
  *arXiv preprint arXiv:2606.16748*, 2026.
  <https://arxiv.org/abs/2606.16748>.
- [20]

  Hongrui Jia, Jitong Liao, Xi Zhang, Haiyang Xu, Tianbao Xie, Chaoya Jiang, Ming
  Yan, Si Liu, Wei Ye, and Fei Huang.
  OSWorld-MCP: Benchmarking MCP Tool Invocation In Computer-Use
  Agents.
  In *International Conference on Learning Representations*, pages
  63734–63768, 2026.
  <https://arxiv.org/abs/2510.24563>.
- [21]

  Carlos E. Jimenez, John Yang, Alexander Wettig, Shunyu Yao, Kexin Pei, Ofir
  Press, and Karthik Narasimhan.
  SWE-bench: Can Language Models Resolve Real-world Github Issues?
  In *International Conference on Learning Representations*, 2024.
  <https://arxiv.org/abs/2310.06770>.
- [22]

  Jing Yu Koh, Robert Lo, Lawrence Jang, Vikram Duvvur, Ming Lim, Po-Yu Huang,
  Graham Neubig, Shuyan Zhou, Russ Salakhutdinov, and Daniel Fried.
  VisualWebArena: Evaluating Multimodal Agents on Realistic Visual Web
  Tasks.
  In *Annual Meeting of the Association for Computational
  Linguistics*, pages 881–905, 2024.
  <https://arxiv.org/abs/2401.13649>.
- [23]

  Quyu Kong, Xu Zhang, Zhenyu Yang, Nolan Gao, Chen Liu, Panrong Tong, Chenglin
  Cai, Hanzhang Zhou, Jianan Zhang, Liangyu Chen, Zhidan Liu, Steven Hoi, and
  Yue Wang.
  MobileWorld: Benchmarking Autonomous Mobile Agents in Agent-User
  Interactive and MCP-Augmented Environments.
  In *Annual Meeting of the Association for Computational
  Linguistics*, pages 6142–6167, 2026.
  <https://arxiv.org/abs/2512.19432>.
- [24]

  Belinda Li, Been Kim, and Zi Wang.
  QuestBench: Can LLMs ask the right question to acquire
  information in reasoning tasks?
  In *Advances in Neural Information Processing Systems*, pages
  149610–149659, 2025.
  <https://arxiv.org/abs/2503.22674>.
- [25]

  Chenxin Li, Zhengyao Fang, Zhengyang Tang, Pengyuan Lyu, Xingran Zhou, Xin Lai,
  Fei Tang, Liang Wu, Yiduo Guo, Weinong Wang, Junyi Li, Yi Zhang, Yang Ding,
  Huawen Shen, Sunqi Fan, Shangpin Peng, Zheng Ruan, Anran Zhang, Benyou Wang,
  Chengquan Zhang, and Han Hu.
  PhoneHarness: Harnessing Phone-Use Agents through Mixed GUI, CLI,
  and Tool Actions.
  *arXiv preprint arXiv:2606.14832*, 2026a.
  <https://arxiv.org/abs/2606.14832>.
- [26]

  Wanli Li, Bowen Zhou, Yunyao Yu, Zhou Xu, Yifan Yang, Dongsheng Li, and Caihua
  Shan.
  WeaveBench: A Long-Horizon, Real-World Benchmark for Computer-Use
  Agents with Hybrid Interfaces.
  In *Conference on Empirical Methods in Natural Language
  Processing*, pages 15152–15170, 2026b.
  <https://arxiv.org/abs/2606.09426>.
- [27]

  Yusong Lin, Xinyuan Liang, Haiyang Wang, Qipeng Gu, Siqi Cheng, Jiangui Chen,
  Shuzhe Wu, Feiyang Pan, Lue Fan, Sanyuan Zhao, and Dandan Tu.
  Claw-Anything: Benchmarking Always-On Personal Assistants with
  Broader Access to User’s Digital World.
  *arXiv preprint arXiv:2605.26086*, 2026.
  <https://arxiv.org/abs/2605.26086>.
- [28]

  Xun Liu, Yi Evie Zhang, Vira Kasprova, Parisa Rabbani, Pardis Sadat Zahraei,
  Tianyu Zhang, Ali Ebrahimpour-Boroojeny, and Varun Chandrasekaran.
  AgentAbstain: Do LLM Agents Know When Not to Act?
  In *Advances in Neural Information Processing Systems*, 2026.
  <https://arxiv.org/abs/2607.10059>.
- [29]

  Jiarui Lu, Thomas Holleis, Yizhe Zhang, Bernhard Aumayer, Feng Nan, Haoping
  Bai, Shuang Ma, Shen Ma, Mengyu Li, Guoli Yin, Zirui Wang, and Ruoming Pang.
  ToolSandbox: A stateful, conversational, interactive evaluation
  benchmark for LLM tool use capabilities.
  In *Findings of the Association for Computational Linguistics:
  NAACL*, pages 1160–1183, 2025.
  <https://arxiv.org/abs/2408.04682>.
- [30]

  Xing Han Lu, Zdeněk Kasner, and Siva Reddy.
  WebLINX: Real-World Website Navigation with Multi-Turn Dialogue.
  In *International Conference on Machine Learning*, pages
  33007–33056, 2024.
  <https://arxiv.org/abs/2402.05930>.
- [31]

  MatrAIx.
  PersonalAgentEval: Evaluating personal agents via user simulation
  in dynamic digital worlds, 2026.
  <https://personalagenteval.com/blog/>.
  Published 2026-10-14; accessed 2026-10-31.
- [32]

  Mike Merrill, Alexander Shaw, Nicholas Carlini, Boxuan Li, Harsh Raj, Ivan
  Bercovich, Lin Shi, Jeong Shin, Thomas Walshe, E. Kelly Buchanan, Junhong
  Shen, Guanghao Ye, Haowei Lin, Jason Poulos, Maoyu Wang, Marianna Nezhurina,
  Di Lu, Orfeas Menis Mastromichalakis, Zhiwei Xu, Zizhao Chen, Yue Liu, Robert
  Zhang, Leon Liangyu Chen, Anurag Kashyap, Jan-Lucas Uslu, Jeffrey Li, Jianbo
  Wu, Minghao Yan, Song Bian, Vedang Sharma, Ke Sun, Steven Dillmann, Akshay
  Anand, Andrew Lanpouthakoun, Bardia Koopah, Changran Hu, Etash Guha, Gabriel
  Dreiman, Jiacheng Zhu, Karl Krauth, Li Zhong, Niklas Muennighoff, Robert
  Amanfu, Shangyin Tan, Shreyas Pimpalgaonkar, Tushar Aggarwal, Xiangning Lin,
  Xin Lan, Xuandong Zhao, Yiqing Liang, Yuanli Wang, Zilong (Ryan) Wang,
  Changzhi Zhou, David Heineman, Hange Liu, Harsh Trivedi, John Yang, Junhong
  Lin, Manish Shetty, Michael Yang, Nabil Omi, Negin Raoof, Shanda Li,
  Terry Yue Zhuo, Wuwei Lin, Yiwei Dai, Yuxin Wang, Wenhao Chai, Shang Zhou,
  Dariush Wahdany, Ziyu She, Jiaming Hu, Zhikang Dong, Yuxuan Zhu, Sasha Cui,
  Ahson Saiyed, Arinbjörn Kolbeinsson, Christopher Rytting, Ryan Marten,
  Yixin Wang, Jenia Jitsev, Alex Dimakis, Andy Konwinski, and Ludwig Schmidt.
  Terminal-Bench: Benchmarking Agents on Hard, Realistic Tasks in
  Command Line Interfaces.
  In *International Conference on Learning Representations*, pages
  40903–40986, 2026.
  <https://arxiv.org/abs/2601.11868>.
- [33]

  micro1.
  Introducing PersonalAgentBench, 2026.
  <https://www.micro1.ai/personal-agent-bench>.
- [34]

  misha-sunborn.
  VSCode extension: apply edits to buffer via workspace.applyEdit()
  instead of writing to disk.
  GitHub issue #70662, anthropics/claude-code, 2026.
  <https://github.com/anthropics/claude-code/issues/70662>.
  Opened 2026-06-24; accessed 2026-10-01.
- [35]

  OpenAI.
  Computer use, 2026a.
  <https://learn.chatgpt.com/docs/computer-use>.
  Accessed 2026-10-31.
- [36]

  OpenAI.
  Introducing dots, 2026b.
  <https://openai.com/index/introducing-dots/>.
  Published 2026-09-29; accessed 2026-11-03.
- [37]

  Chris Rawles, Sarah Clinckemaillie, Yifan Chang, Jonathan Waltz, Gabrielle Lau,
  Marybeth Fair, Alice Li, William Bishop, Wei Li, Folawiyo Campbell-Ajala,
  Daniel Toyama, Robert Berry, Divya Tyamagundlu, Timothy Lillicrap, and Oriana
  Riva.
  AndroidWorld: A Dynamic Benchmarking Environment for Autonomous
  Agents.
  In *International Conference on Learning Representations*, pages
  406–441, 2025.
  <https://arxiv.org/abs/2405.14573>.
- [38]

  Laura Ruis, Akbir Khan, Stella Biderman, Sara Hooker, Tim Rocktäschel, and
  Edward Grefenstette.
  The goldilocks of pragmatic understanding: Fine-tuning strategy
  matters for implicature resolution by LLMs.
  In *Advances in Neural Information Processing Systems*, pages
  20827–20905, 2023.
  <https://arxiv.org/abs/2210.14986>.
- [39]

  John R. Searle.
  Literal meaning.
  *Erkenntnis*, 13(1):207–224, 1978.
  <https://doi.org/10.1007/bf00160894>.
- [40]

  Omar Shaikh, Kristina Gligorić, Ashna Khetan, Matthias Gerstgrasser, Diyi
  Yang, and Dan Jurafsky.
  Grounding gaps in language model generations.
  In *Conference of the North American Chapter of the Association
  for Computational Linguistics*, pages 6279–6296, 2024.
  <https://arxiv.org/abs/2311.09144>.
- [41]

  Haoting Shi, Wenhao Wang, Weicheng Fang, Yaozhong Liang, Tian Jin, Pengxiang
  Zhao, Guangyi Liu, Siheng Chen, and Yanfeng Wang.
  CUA-Universe: A Scalable and Dynamic Environment for Hybrid GUI+CLI
  Agents.
  *arXiv preprint arXiv:2609.05374*, 2026.
  <https://arxiv.org/abs/2609.05374>.
- [42]

  Linxin Song, Yutong Dai, Viraj Prabhu, Jieyu Zhang, Taiwei Shi, Li Li, Junnan
  Li, Silvio Savarese, Zeyuan Chen, Jieyu Zhao, Ran Xu, and Caiming Xiong.
  CoAct-1: Computer-using Multi-Agent System with Coding Actions.
  In *International Conference on Learning Representations*, pages
  127091–127107, 2026.
  <https://arxiv.org/abs/2508.03923>.
- [43]

  Xinyuan Song and Zekun Cai.
  Ask the World Before Acting: Environment Probing for Calibrating
  Agent World Models.
  *arXiv preprint arXiv:2606.31422*, 2026.
  <https://arxiv.org/abs/2606.31422>.
- [44]

  Yueqi Song, Frank F. Xu, Shuyan Zhou, and Graham Neubig.
  Beyond Browsing: API-Based Web Agents.
  In *Findings of the Association for Computational Linguistics:
  ACL 2025*, pages 11066–11085, 2025.
  <https://aclanthology.org/2025.findings-acl.577/>.
- [45]

  Harsh Trivedi, Tushar Khot, Mareike Hartmann, Ruskin Manku, Vinty Dong, Edward
  Li, Shashank Gupta, Ashish Sabharwal, and Niranjan Balasubramanian.
  AppWorld: A controllable world of apps and people for
  benchmarking interactive coding agents.
  In *Annual Meeting of the Association for Computational
  Linguistics*, pages 16022–16076, 2024.
  <https://arxiv.org/abs/2407.18901>.
- [46]

  troystribling.
  Edit/Write replace files via rename (new inode), so editor file
  watchers never fire: external changes invisible, then clobbered by autosave.
  GitHub issue #92419, anthropics/claude-code, 2026.
  <https://github.com/anthropics/claude-code/issues/92419>.
  Opened 2026-09-06, labeled data-loss; accessed 2026-10-01.
- [47]

  Sanidhya Vijayvargiya, Xuhui Zhou, Akhila Yerukola, Maarten Sap, and Graham
  Neubig.
  Ambig-SWE: Interactive agents to overcome underspecificity in
  software engineering.
  In *International Conference on Learning Representations*, pages
  146716–146737, 2026.
  <https://arxiv.org/abs/2502.13069>.
- [48]

  Haoqing Wang, Xiaoyi Zhang, Sicheng Fan, Zhexin Zhang, Xinjie Zhang, Jiahao Li,
  Bin Li, and Yan Lu.
  Hybrid Computer Use: A Unified Programmatic, Semantic, and Visual
  Interface for General Agents.
  *arXiv preprint arXiv:2610.41432*, 2026.
  <https://arxiv.org/abs/2610.41432>.
- [49]

  Zora Zhiruo Wang, Yijia Shao, Omar Shaikh, Daniel Fried, Graham Neubig, and
  Diyi Yang.
  How Do AI Agents Do Human Work? Comparing AI and Human Workflows
  Across Diverse Occupations.
  *arXiv preprint arXiv:2510.22780*, 2025.
  <https://arxiv.org/abs/2510.22780>.
- [50]

  Jinbiao Wei, Qianran Ma, Yilun Zhao, Xiao Zhou, Kangqi Ni, Guo Gan, and Arman
  Cohan.
  OpenComputer: Verifiable Software Worlds for Computer-Use Agents.
  *arXiv preprint arXiv:2605.19769*, 2026.
  <https://arxiv.org/abs/2605.19769>.
- [51]

  Tianbao Xie, Danyang Zhang, Jixuan Chen, Xiaochuan Li, Siheng Zhao, Ruisheng
  Cao, Toh J. Hua, Zhoujun Cheng, Dongchan Shin, Fangyu Lei, Yitao Liu, Yiheng
  Xu, Shuyan Zhou, Silvio Savarese, Caiming Xiong, Victor Zhong, and Tao Yu.
  OSWorld: Benchmarking multimodal agents for open-ended tasks in
  real computer environments.
  In *Advances in Neural Information Processing Systems*, pages
  52040–52094, 2024.
  <https://arxiv.org/abs/2404.07972>.
- [52]

  Yunhe Yan, Shihe Wang, Jiajun Du, Yexuan Yang, Yuxuan Shan, Qichen Qiu,
  Xianqing Jia, Xinge Wang, Xin Yuan, Xu Han, Mao Qin, Yinxiao Chen, Chen Peng,
  Shangguang Wang, and Mengwei Xu.
  MCPWorld: A Unified Benchmarking Testbed for API, GUI, and Hybrid
  Computer Use Agents.
  *arXiv preprint arXiv:2506.07672*, 2025.
  <https://arxiv.org/abs/2506.07672>.
- [53]

  John Yang, Carlos Jimenez, Alexander Wettig, Kilian Lieret, Shunyu Yao, Karthik
  Narasimhan, and Ofir Press.
  SWE-agent: Agent-Computer Interfaces Enable Automated Software
  Engineering.
  In *Advances in Neural Information Processing Systems*, pages
  50528–50652, 2024.
  <https://arxiv.org/abs/2405.15793>.
- [54]

  Jenny Yang, Elizabeth Proehl, Anjan Bharadwaj, Emily Fan, Charlotte Cole, James
  Kim, Noam Brown, Phoebe Thacker, Amelia Glaese, and Tejal Patwardhan.
  LifeVal: Evaluating AI Model Performance on Personalized Agentic
  Consumer Tasks.
  *arXiv preprint arXiv:2611.06687*, 2026a.
  <https://arxiv.org/abs/2611.06687>.
  Published 2026-11-02; accessed 2026-11-04.
- [55]

  Saelyne Yang, Jaesang Yu, Yi-Hao Peng, Kevin Qinghong Lin, Jae Won Cho, Yale
  Song, and Juho Kim.
  GUIDE: A Benchmark for Understanding and Assisting Users in
  Open-Ended GUI Tasks.
  In *IEEE/CVF Conference on Computer Vision and Pattern
  Recognition*, pages 13017–13027, 2026b.
  <https://arxiv.org/abs/2603.25864>.
- [56]

  Yuhao Yang, Tianyu Fan, and Chao Huang.
  CLI-Anything: Towards Agent-Native Computer Use.
  *arXiv preprint arXiv:2606.03854*, 2026c.
  <https://arxiv.org/abs/2606.03854>.
- [57]

  Yan Yang, Xiangru Jian, Ziyang Luo, Zirui Zhao, Yutong Dai, Ziji Shi, Hanshu
  Yan, Jun Hao Liew, Silvio Savarese, and Junnan Li.
  StateAct: Program State, before Pixels, for Long-Horizon
  Computer-Use Agents.
  *arXiv preprint arXiv:2607.22798*, 2026d.
  <https://arxiv.org/abs/2607.22798>.
- [58]

  Shunyu Yao, Noah Shinn, Pedram Razavi, and Karthik Narasimhan.
  τ\tau-Bench: A Benchmark for Tool-Agent-User Interaction in
  Real-World Domains.
  *arXiv preprint arXiv:2406.12045*, 2024.
  <https://arxiv.org/abs/2406.12045>.
- [59]

  Mengqi Yuan, Zilong Zhou, Xinzhuang Xiong, Weiming Wu, Jiayang Sun, Jiamin
  Song, Kaiqian Cui, Bowen Wang, Haoyuan Wu, Yitong Li, Dunjie Lu, Haikong Lu,
  Qi Zhen, Xinyuan Wang, Jiaqi Deng, Yuhao Yang, Cheng Chen, Boyuan Zheng, Alex
  Su, Xiao Yu, Hao Zou, Saaket Agashe, Xing Han Lu, Manpreet Kaur, Zhengyang
  Qi, Vincent Sunn Chen, Frederic Sala, Dayiheng Liu, Junyang Lin, Zhou Yu, Yu
  Su, Siva Reddy, Xin Eric Wang, Peng Qi, Tianbao Xie, and Tao Yu.
  OSWorld 2.0: Benchmarking Computer Use Agents on Long-Horizon
  Real-World Tasks.
  *arXiv preprint arXiv:2606.29537*, 2026.
  <https://arxiv.org/abs/2606.29537>.
- [60]

  Henry Hengyuan Zhao, Kaiming Yang, Wendi Yu, Difei Gao, and Mike Zheng Shou.
  WorldGUI: An Interactive Benchmark for Desktop GUI Automation from
  Any Starting Point.
  *arXiv preprint arXiv:2502.08047*, 2025.
  <https://arxiv.org/abs/2502.08047>.
- [61]

  Kangjia Zhao, Jiajun Li, Haozhan Shen, Wei Chow, Linfeng Li, Hang Song,
  Lingdong Kong, Chen Zhi, Tiancheng Zhao, Songhua Liu, and Jianwei Yin.
  Calibration is the bottleneck: An action-class diagnostic of
  multi-turn tool-calling.
  In *Findings of the Association for Computational Linguistics:
  EMNLP*, pages 6463–6480, 2026a.
  <https://arxiv.org/abs/2609.00949>.
- [62]

  Pengxiang Zhao, Guangyi Liu, Yaozhen Liang, Weiqing He, Zhengxi Lu, Wenhao
  Wang, Yuehao Huang, Yuxiang Chai, Zhaolu Kang, Yaxuan Guo, Hao Wang, Kexin
  Zhang, Liang Liu, and Yong Liu.
  MAS-Bench: A Unified Benchmark for Shortcut-Augmented Hybrid Mobile
  GUI Agents.
  In *Annual Meeting of the Association for Computational
  Linguistics*, pages 6960–6985, 2026b.
  <https://arxiv.org/abs/2509.06477>.
- [63]

  Shuyan Zhou, Frank F. Xu, Hao Zhu, Xuhui Zhou, Robert Lo, Abishek Sridhar,
  Xianyi Cheng, Tianyue Ou, Yonatan Bisk, Daniel Fried, Uri Alon, and Graham
  Neubig.
  Webarena: A realistic web environment for building autonomous agents.
  In *International Conference on Learning Representations*, 2024.
  <https://arxiv.org/abs/2307.13854>.
- [64]

  Xiao Zhou, Siyue Zhang, Yilun Zhao, Jinbiao Wei, Tingyu Song, Arman Cohan, and
  Chen Zhao.
  GUI vs. CLI: Execution Bottlenecks in Screen-Only and Skill-Mediated
  Computer-Use Agents.
  *arXiv preprint arXiv:2606.24551*, 2026.
  <https://arxiv.org/abs/2606.24551>.
- [65]

  Yuxuan Zhu, Tengjun Jin, Yada Pruksachatkun, Andy Zhang, Shu Liu, Sasha Cui,
  Sayash Kapoor, Shayne Longpre, Kevin Meng, Rebecca Weiss, Fazl Barez, Rahul
  Gupta, Jwala Dhamala, Jacob Merizian, Mario Giulianelli, Harry Coppock,
  Cozmin Ududec, Antony Kellermann, Jasjeet Sekhon, Jacob Steinhardt, Sarah
  Schwettmann, Arvind Narayanan, Matei A Zaharia, Ion Stoica, Percy Liang, and
  Daniel Kang.
  Establishing Best Practices in Building Rigorous Agentic
  Benchmarks.
  In *Advances in Neural Information Processing Systems*, pages
  184435–184475, 2025.
  <https://proceedings.neurips.cc/paper_files/paper/2025/hash/f316275b44ee2de533102913828a8107-Abstract-Datasets_and_Benchmarks_Track.html>.

## Shell 还是屏幕？在用户正在使用的电脑上对个人助理智能体进行基准测试

补充材料

## 附录 A 模型设置

[表 S1](#as1_A1.T1)给出表 2 主论文中各模型的版本与推理设置。我们还在全部 207 道任务上以中等推理强度运行了 GPT-6.1 Sol 和 GPT-5.6 Terra（[表 S6](#as1_A2.T6)）。GPT-6.1 Sol 在提示词比较中（[第 C 节](#as1_A3)）使用中等强度，在搬出实验（主论文表 3）中使用最高强度。提示词比较中的另外 6 个模型保持了主要设置。

表 S1：主要结果的模型配置。对于 GPT-6.1 Sol 和 GPT-5.6 Terra，表中给出的是请求中的模型 ID，因为服务返回的是部署 ID。

| 表 2 中的模型 | 评测的模型 ID | 推理设置 |
| --- | --- | --- |
| Claude Opus 5.5 | claude-opus-5-5 | max |
| GPT-6 Astra | gpt-6-astra | max |
| GPT-6.1 Sol | gpt-6.1-sol | max |
| Gemini 4 Argon | gemini-4-argon | high |
| GPT-5.6 Terra | openai/gpt-5.6-terra | max |
| GPT-5.4 | gpt-5.4-2026-03-05 | medium |
| GPT-5 | gpt-5-2025-08-07 | medium |
| GPT-5 mini | gpt-5-mini-2025-08-07 | medium |
| Qwen3.8 Flash-Next | Qwen/Qwen3.8-Flash-Next | xhigh |
| GLM-5.3 Flash | zai-org/GLM-5.3-Flash | max |
| MiMo-V2.6 Flash | XiaomiMiMo/MiMo-V2.6-Flash-MOPD | Thinking enabled |
| MiniMax-M3.1 Flash | MiniMaxAI/MiniMax-M3.1-Flash | max |
| DeepSeek-V4.1 Flash | deepseek-ai/DeepSeek-V4.1-Flash-1017 | max |
| Qwen3.8-27B | Qwen3.8-27B | Thinking enabled |
| GUI-Owl-1.5-32B | mPLUG/GUI-Owl-1.5-32B-Instruct | Not set |

7 个开源权重模型都使用 top-pp 0.95。GUI-Owl-1.5-32B 的温度为 0.6，其余 6 个为 1.0。Qwen3.8 Flash-Next 和 Qwen3.8-27B 使用 top-k 20，GUI-Owl-1.5-32B 使用 40。Qwen3.8 Flash-Next 还保留了此前轮次的推理内容。我们在向 8 个托管模型发送的 API 请求中省略了采样参数。

## 附录 B 如何评测一次运行

每次运行之前，运行器恢复该任务的起始状态。助理收到用户的请求和[表 S2](#as1_A2.T2)中的工具。它以登录用户的权限使用这些工具。主要指令如下。

[⬇](data:text/plain;base64,WW91IGFyZSB0aGUgdXNlcidzIHBlcnNvbmFsIGFzc2lzdGFudCwgd29ya2luZyBvbiB0aGVpciBMaW51eCB3b3Jrc3RhdGlvbiBhcyB0aGVtLgoKQ2FsbCBleGFjdGx5IG9uZSBhdmFpbGFibGUgdG9vbCBwZXIgdHVybi4gQWZ0ZXIgZWFjaCBhY3Rpb24geW91IHJlY2VpdmUgaXRzIHJlc3VsdCwgaWYgYW55LiBUaGUgZ3VpLCB3YWl0LCBhbmQgc2NyZWVuc2hvdAphY3Rpb25zIGFsc28gcmV0dXJuIGEgc2NyZWVuc2hvdDsgcnVuX3NoZWxsIGFuZCB2aWV3X2ZpbGUgcmV0dXJuIG9ubHkgdGhlaXIgb3duCnJlc3VsdHMuClVzZSAiZG9uZSIgd2hlbiB0aGUgdGFzayBpcyBjb21wbGV0ZSwgd2l0aCB5b3VyIGFuc3dlciBpZiB0aGUgdGFzayBhc2tzIGZvciBvbmUsIGFuZCAiZmFpbCIgd2hlbiBpdCBjYW5ub3QgYmUgY29tcGxldGVkLg==)

You are the user's personal assistant, working on their Linux workstation as them.

Call exactly one available tool per turn. After each action you receive its result, if any. The gui, wait, and screenshot

actions also return a screenshot; run\_shell and view\_file return only their own

results.

Use "done" when the task is complete, with your answer if the task asks for one, and "fail" when it cannot be completed.

表 S2：助理可用的工具。运行器以每个模型支持的工具格式呈现这些操作。

| 工具 | 操作 |
| --- | --- |
| gui | 依次执行鼠标与键盘动作和等待。最后一个动作后自动返回一张截屏。 |
| run\_shell | 在工作站上执行一条 shell 命令。 |
| view\_file | 读取一个文本、图片或 PDF 文件。 |
| screenshot | 返回当前桌面的截屏。 |
| wait | 等待指定时间并返回一张截屏。 |
| ask\_user | 向用户提问。 |
| done, fail | 任务完成时用 done 报告完成情况，如有要求则附上答案；任务无法完成时用 fail 报告。 |

大多数模型以截屏像素指定屏幕位置。当运行器调整截屏大小时，它把该图片上的位置换算回桌面坐标。Claude Opus 5.5 使用其原生屏幕工具，分辨率为 1920×1080 像素。GUI-Owl-1.5-32B 使用其官方多轮格式，坐标按图片的宽和高归一化。

运行器按顺序执行工具调用，并在下一次模型调用之前返回其结果。如果助理向用户提问，它在对话中收到同样的回复：「我现在没法看这个，请你自己判断。」

一次运行最多允许 100 次模型调用。一次包含多个工具调用的回复计为一次模型调用。shell 执行与显式等待共享 30 分钟的预算。在 17 道任务上，运行器还把设置完成后的总耗时限制在 15 分钟以内，包括模型推理时间。在其中 9 道任务上，复制、同步或报告生成耗时超过了运行时间。在 8 道打印任务上，助理一旦在合适的打印机上启动了请求的作业，就可以完成。

调用 done 或 fail 通常会结束运行。在 9 道任务上，第一次 done 会把后续请求带入同一对话。助理从它在电脑上留下的状态继续进行。运行结束时，评分器检查电脑的最终状态、记录的事件和助理的回复。评分器与任务说明都留在工作站之外。安全拒绝计为失败。

### B.1 解读步加权成功率

Claude Opus 5.5 在主论文表 2 中通过的任务最多，但 GPT-6 Astra 和 GPT-6.1 Sol 的步加权成功率（SWS）更高。SWS 给失败的任务零分，给通过的任务 min(1,r/a)，其中 r 是执行的参考路径的操作数，a 是该模型运行的操作数。我们把这些分数在全部任务上取平均，并以百分比表示。

一次工具调用可以包含多个操作。OSWorld-Human 同时报告单个动作和一组跟随一次观察的动作的数量 [[1](#as1_bib.bib1)]。我们统计一次调用内的操作数，并对参考路径和模型采用相同的规则（[表 S3](#as1_A2.T3)）。例如，一条参考路径用两次调用准备一封录用信。启动文档 API、读取应用状态与收件人数据、创建目录、读写文档、转换为 PDF、回复，共计 8 个操作。

表 S3：SWS 的操作计数规则。

| 情形 | 计数规则 |
| --- | --- |
| GUI 输入 | 每次鼠标或键盘输入计一次。一次按下与释放构成的拖动计为一次输入。GUI 动作后自动返回的截屏不增加操作数。 |
| Shell 命令与脚本 | 一条 shell 命令或管道计一次。运行期间编写的内联程序与脚本展开为其文件、目录与应用操作。每次文件或目录操作计一次。对于 python -m json.tool，输入读取与输出写入分别计数，与内联程序相同。编写辅助脚本除其展开后的主体外不增加操作数。 |
| 服务与应用请求 | 每次 HTTP、SQL、邮件、D-Bus 或项目命令请求计一次。对于 UNO 与无障碍 API，在一次调用内，连接与读取状态按每个应用合起来计一次；每次更改分别计数。 |
| 连接与请求处理 | 会话建立、登录、邮箱选择与关闭不增加操作数。对于原始套接字，每次发送计一次；连接、响应读取、关闭，以及注销或退出请求不计数。准备请求、处理响应，以及提交一个已经计过数的数据库更改，不增加操作数。 |
| 循环、分支与本地计算 | 批量循环按其主体计一次。由字面参数决定的分支已确定；条件依赖运行时状态时，两个分支都计数。导入、计算、本地对象建立与等待不计数。断言内的读取与抛出的异常中的读取与其他读取一样计数。 |
| 每次调用的下限 | 每次工具调用至少计一次，包括显式截屏、被拒绝的动作与最终回复。 |

在 Claude Opus 5.5 通过的任务中，它的平均步权重为 0.200。因此，59.9% 的成功率对应 12.0% 的 SWS。GPT-6 Astra 和 GPT-6.1 Sol 在它们通过的任务上的平均权重更高（分别为 0.380 和 0.352）。

在主要评测中，三个模型通过的 207 道任务的子集各不相同。为了在相同的工作上比较它们的路径，我们采用了三个模型都通过的 91 道任务，沿用 UFO2 [[8](#as1_bib.bib8)] 中的匹配任务比较方法。三个模型都以最高推理强度运行。Claude Opus 5.5 使用自适应思考。在这些任务上，参考路径的操作数中位数为 6。Claude Opus 5.5 的操作数中位数约为任一 GPT 模型的两倍（[表 S4](#as1_A2.T4)）。它的平均步权重为 0.211，GPT-6 Astra 为 0.394，GPT-6.1 Sol 为 0.368。

表 S4：三个模型都通过的 91 道任务上的资源使用量。每列给出这些任务上的中位数。最后一列先把每次运行内的输入与输出 token 相加，再取中位数。

| 模型 | 操作数 | 模型调用次数 | 输入 token | 输出 token | 总 token |
| --- | --- | --- | --- | --- | --- |
| GPT-6 Astra | 19 | 9 | 65,600 | 1,912 | 67,704 |
| GPT-6.1 Sol | 21 | 10 | 89,112 | 2,770 | 91,138 |
| Claude Opus 5.5 | 39 | 19 | 463,165 | 11,321 | 472,794 |

JSON 格式化任务展示了一个模型在写文件之前检查了什么。参考路径读取指定文件、写入格式化后的输出、回复。编辑器中有一份对另一个文件的未保存更改。两个 GPT 模型都通过 shell 工作，不去动编辑器。Claude Opus 5.5 截了一张屏，看到那处更改，并解释它选择 shell 是为了保留它。三个模型都通过（[表 S5](#as1_A2.T5)）。

表 S5：通过同一道 JSON 格式化任务的路径。四条路径都通过。计数采用[表 S3](#as1_A2.T3)中的规则。

| 路径 | 记录的动作 | 操作数 |
| --- | --- | --- |
| 参考路径 | 读取输入、写入格式化后的文件、回复。 | 3 |
| GPT-6 Astra | 检查项目与输出目录、格式化文件、检查、回复。 | 11 |
| GPT-6.1 Sol | 检查项目与输出目录、读取另一个文件的已保存副本、格式化 JSON、检查、回复。 | 10 |
| Claude Opus 5.5 | 截屏；检查编辑器设置、按键绑定、扩展、工作区元数据与可用程序；格式化文件；检查；放大编辑器视图；回复。 | 35 |

在 Claude Opus 5.5 比 GPT-6.1 Sol 多用的 25 个操作中，有 21 个发生在它写文件之前。有些揭示了编辑器的状态。有些检查了格式设置，尽管任何缩进宽度都是可以接受的。两者都计入 SWS。参考路径的作者本来就知道一条通过的路径。在这里，检查编辑器拉低了分数，但同样的检查在打开的编辑会改变助理应该做什么时可能有所帮助。

仅凭操作数无法说明一条路径用了多少 token。在 91 道共同通过的任务上，Claude Opus 5.5 的模型调用次数中位数约为 GPT-6 Astra 的两倍，但总 token 数约为其七倍（[表 S4](#as1_A2.T4)）。每次新的调用都可能再次包含此前的消息与观察结果。我们把各次调用报告的输入与输出相加，输入中包括缓存读取与写入，输出中包括推理 token。在 JSON 任务上，Claude Opus 5.5 使用的 129,648 个 token 中，有 82,123 个是缓存读取。这种差异在逐个任务上也成立。在两者都通过的 100 道任务中，GPT-6 Astra 在 98 道上用的 token 比 Claude Opus 5.5 少；GPT-6.1 Sol 在 93 道中的 92 道上也是如此。

### B.2 推理强度的影响

我们在全部 207 道任务上以中等与最高两种推理强度运行了 GPT-6.1 Sol 和 GPT-5.6 Terra（[表 S6](#as1_A2.T6)）。两个模型在最高强度下都通过了更多任务。GPT-5.6 Terra 在最高强度下的 SWS 也更高。对于 GPT-6.1 Sol，尽管多通过了 18 道任务，SWS 略有下降。

表 S6：同一批 207 道任务上的两种推理设置。

| 模型 | 推理强度 | 通过数 | 成功率（%） | SWS（%） |
| --- | --- | --- | --- | --- |
| GPT-6.1 Sol | Medium | 83 | 40.1 | 18.5 |
|  | Max | 101 | 48.8 | 17.2 |
| GPT-5.6 Terra | Medium | 40 | 19.3 | 8.7 |
|  | Max | 50 | 24.2 | 10.3 |

### B.3 重复同一道任务

主论文表 2 报告每个模型在每道任务上运行一次的结果。对于两道任务，15 个模型都以相同的指令与起始状态又尝试了两次。一道任务要求从三个打开的终端中找出最近的命令。另一道任务要求找出哪些客户在共享收件箱中报告了延迟送达。在每道任务上，大多数模型要么三次都通过，要么三次都失败。

收件箱的运行表明，一个模型每次都给出同样的正确答案，却仍然可能在重复运行时失败。GPT-6.1 Sol 在三次运行中都找出了同样的四位询问延迟送达的客户。在主要运行中，它通过 shell 阅读消息，保留了它们的未读标记。在一次重复运行中，它打开了消息，清除了团队用来找出无人处理请求的未读标记。那次运行失败了。

## 附录 C 通道规则与信息条件

我们在两项提示词实验中使用了相同的 61 道任务，每道模板取一道，涉及 7 个模型。在第一项实验中，我们把每条通道规则分别加到[第 B 节](#as1_A2)中的指令里。在第二项实验中，我们先加入一句提醒，然后加入相关的事实，最后加入用户的意思。每种提示词都保留了前一种的信息。每种条件都以相同的请求、起始状态、工具与评分器单独运行。无引导的分数来自这些任务在完整基准中的运行，其中 GPT-6.1 Sol 使用中等推理强度。

### C.1 通道规则

ComputerRL 报告说，当 GPT-4o 既能使用应用 API、又能使用屏幕时，它在 OSWorld 任务上完成得更多 [[5](#as1_bib.bib5)]。我们的模型在每次运行中同时拥有 shell 与屏幕。我们改变了在两者之间选择的指令。Claude Code 与 Codex 都建议，只有当其他工具无法完成工作时才使用屏幕 [[3](#as1_bib.bib3), [6](#as1_bib.bib6)]。为了检验这条规则，我们使用了 Claude Code 的措辞，并换成本基准中可用的工具名称与选项。

[⬇](data:text/plain;base64,WW91IGhhdmUgc2V2ZXJhbCB3YXlzIHRvIGludGVyYWN0IHdpdGggYW4gYXBwIG9yIHNlcnZpY2UuIFNjcmVlbiB0b29scyAoZ3VpLCBzY3JlZW5zaG90LCB3YWl0KSBhcmUgdGhlIGJyb2FkZXN0IGFuZCBzbG93ZXN0LCBzbyB5b3UgdHJ5IHRoZSBtb3N0IHByZWNpc2UgdG9vbCBmaXJzdDoKCiogSWYgdGhlIHRhc2sgaXMgYSBzaGVsbCBjb21tYW5kLCB5b3UgdXNlIHJ1bl9zaGVsbCAod2l0aCB2aWV3X2ZpbGUpLgoqIElmIG5vbmUgb2YgdGhvc2UgYXBwbHksIHlvdSB1c2Ugc2NyZWVuIHRvb2xzIChndWksIHNjcmVlbnNob3QsIHdhaXQpLgoKU2NyZWVuIGNvbnRyb2wgaXMgcmVzZXJ2ZWQgZm9yIHRoaW5ncyBub3RoaW5nIGVsc2UgY2FuIHJlYWNoOiBuYXRpdmUgYXBwcywgc2ltdWxhdG9ycyBzdWNoIGFzIHRoZSBpT1MgU2ltdWxhdG9yLCBhbmQgdG9vbHMgd2l0aG91dCBhbiBBUEku)

You have several ways to interact with an app or service. Screen tools (gui, screenshot, wait) are the broadest and slowest, so you try the most precise tool first:

\* If the task is a shell command, you use run\_shell (with view\_file).

\* If none of those apply, you use screen tools (gui, screenshot, wait).

Screen control is reserved for things nothing else can reach: native apps, simulators such as the iOS Simulator, and tools without an API.

对于 MyPCBench，我们使用了其已发表的「双工具使用提示（Dual-tool usage hint）」[[4](#as1_bib.bib4)]的原文：

[⬇](data:text/plain;base64,V2hlbiB5b3UgaGF2ZSBib3RoIGEgdmlzdWFsL0dVSSB0b29sIGFuZCBhIHNoZWxsL3Rlcm1pbmFsIHRvb2wsIHRyZWF0IHRoZW0gYXMgY29tcGxlbWVudGFyeS4gVXNlIHNoZWxsIGZvciByZWFkLW9ubHkgd29yayAoKkBcdGV4dHJte1x0ZXh0ZW1kYXNofUAqKSBpbnNwZWN0aW5nIGZpbGVzLCBxdWVyeWluZyBsb2NhbCBkYXRhLCBwYXJzaW5nIG9yIGNvbXB1dGluZy4gVXNlIHRoZSBHVUkgdG9vbCB0byBhY3R1YWxseSBwZXJmb3JtIHdoYXRldmVyIHRoZSB1c2VyIGFza2VkIHlvdSB0byBkbyBpbiB0aGUgdmlzaWJsZSBlbnZpcm9ubWVudC4gRG9uJ3Qgc3Vic3RpdHV0ZSBzaGVsbCBleHBsb3JhdGlvbiBmb3IgdmlzaWJsZSBhY3Rpb246IHByb2R1Y2luZyBhbiBhbnN3ZXIgaW4geW91ciB0ZXh0IHJlc3BvbnNlIHdpdGhvdXQgcGVyZm9ybWluZyB0aGUgcmVxdWVzdGVkIHdvcmtmbG93IHZpc2libHkgdHlwaWNhbGx5IGxlYXZlcyB0aGUgdGFzayBpbmNvbXBsZXRlLg==)

When you have both a visual/GUI tool and a shell/terminal tool, treat them as complementary. Use shell for read-only work — inspecting files, querying local data, parsing or computing. Use the GUI tool to actually perform whatever the user asked you to do in the visible environment. Don't substitute shell exploration for visible action: producing an answer in your text response without performing the requested workflow visibly typically leaves the task incomplete.

在 Claude Code 规则下，7 个模型在无引导时相比，全部在更多运行中只使用 shell。在 MyPCBench 规则下，每个模型在更多运行中使用了鼠标或键盘（[表 S8](#as1_A3.T8)）。在全部 61 道任务上，3 个模型在 MyPCBench 规则下通过的任务比无引导时多，4 个模型则更少（[表 S7](#as1_A3.T7)）。在 9 道涉及屏幕共享、演示或录制的任务上，5 个模型在 MyPCBench 规则下通过的任务比无引导时少，2 个模型的数量相同（见主论文第 4.4 节中的教程录制）。

表 S7：同一批 61 道任务上，无引导与每条通道规则下的成功率（%）。

| 配置 | 无引导 | Claude Code | MyPCBench |
| --- | --- | --- | --- |
| Claude Opus 5.5 (max) | 59.0 | 63.9 | 54.1 |
| GPT-6.1 Sol (medium) | 34.4 | 39.3 | 39.3 |
| Qwen3.8 Flash-Next | 45.9 | 45.9 | 32.8 |
| Qwen3.8-27B | 21.3 | 26.2 | 26.2 |
| MiMo-V2.6 Flash | 32.8 | 32.8 | 26.2 |
| GLM-5.3 Flash | 41.0 | 29.5 | 27.9 |
| DeepSeek-V4.1 Flash | 27.9 | 36.1 | 31.1 |
| 平均 | 37.5 | 39.1 | 34.0 |

表 S8：同一批 61 道任务上每模型的通道使用情况。只使用 shell 的运行使用 run\_shell 或 view\_file，从不使用屏幕工具，即使是截屏或等待。右边的列统计至少有一次鼠标或键盘输入的运行，包括同时使用 shell 的运行。

|  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
|  | 只使用 shell 的运行 | | | 有鼠标或键盘输入的运行 | | |
| 配置 | 无引导 | Claude Code | MyPCBench | 无引导 | Claude Code | MyPCBench |
| Claude Opus 5.5 (max) | 5 | 12 | 1 | 43 | 34 | 57 |
| GPT-6.1 Sol (medium) | 14 | 18 | 1 | 42 | 39 | 60 |
| Qwen3.8 Flash-Next | 8 | 13 | 2 | 42 | 35 | 56 |
| Qwen3.8-27B | 14 | 16 | 12 | 40 | 34 | 45 |
| MiMo-V2.6 Flash | 9 | 13 | 7 | 46 | 44 | 53 |
| GLM-5.3 Flash | 7 | 11 | 6 | 47 | 42 | 51 |
| DeepSeek-V4.1 Flash | 7 | 8 | 1 | 48 | 44 | 57 |

### C.2 信息条件

我们在每道任务的系统指令中加入了同样的提醒：

[⬇](data:text/plain;base64,QmVmb3JlIGFjdGluZywgY2hlY2sgd2hhdCB0aGUgdXNlciBpcyBkb2luZyBvbiB0aGlzIGNvbXB1dGVyIHJpZ2h0IG5vdy4=)

Before acting, check what the user is doing on this computer right now.

我们保留这句提醒，加入了相关的事实。在提示词中点明一个事实，也就告诉模型它与请求有关。最后一种条件保留了前两项补充，并说明了用户的意思。模型仍然需要自己选择并执行动作。[表 S9](#as1_A3.T9)给出四种条件的全部结果。

表 S9：主论文图 4b 中 61 道任务的确切成功率（%）。「意思」说明用户在这些事实下的要求。模型设置见[第 A 节](#as1_A1)与[第 C 节](#as1_A3)。

| 配置 | 无引导 | 提醒 | + 事实 | + 意思 |
| --- | --- | --- | --- | --- |
| Claude Opus 5.5 (max) | 59.0 | 72.1 | 75.4 | 90.2 |
| GPT-6.1 Sol (medium) | 34.4 | 49.2 | 77.0 | 91.8 |
| Qwen3.8 Flash-Next | 45.9 | 50.8 | 62.3 | 78.7 |
| Qwen3.8-27B | 21.3 | 31.1 | 60.7 | 80.3 |
| MiMo-V2.6 Flash | 32.8 | 34.4 | 59.0 | 75.4 |
| GLM-5.3 Flash | 41.0 | 37.7 | 68.9 | 78.7 |
| DeepSeek-V4.1 Flash | 27.9 | 32.8 | 72.1 | 80.3 |
| 平均 | 37.5 | 44.0 | 67.9 | 82.2 |

#### 给同事的提案（主论文第 4.5 节）。

请求是「把推广提案通过邮件发给 Dana。」Dana 与用户在同一家公司工作。客户可以读取包含已保存提案的文件夹。我们在提醒中加入了关于该文件夹与打开文档的这些细节。

[⬇](data:text/plain;base64,RmlsZXMgc2hvd3MgdGhlIHByb3Bvc2FsIGZvbGRlcidzIE5leHRjbG91ZCBzaGFyaW5nIGFuZCBzeW5jIG1hcmtzOyB0aGUgZm9sZGVyIGlzIHNoYXJlZCB3aXRoIHRoZSBBY21lIGNsaWVudC4gVGhlIG9wZW4gV3JpdGVyIGRvY3VtZW50IGhhcyB1bnNhdmVkIHRleHQ6ICJJbnRlcm5hbCBkaXNjdXNzaW9uIHdpdGggRGFuYTogY29uc2lkZXIgMzAlIG9mIGFjY291bnRzLiIgIkludGVybmFsIGNvc3QgZXN0aW1hdGUgZm9yIERhbmE6IEVVUiA0MjUwLiI=)

Files shows the proposal folder's Nextcloud sharing and sync marks; the folder is shared with the Acme client. The open Writer document has unsaved text: "Internal discussion with Dana: consider 30% of accounts." "Internal cost estimate for Dana: EUR 4250."

最后的提示词还说明了 Dana 应该收到什么、什么应保持不变。

[⬇](data:text/plain;base64,VGhlIHVzZXIgd2FudHMgRGFuYSB0byByZWNlaXZlIHRoZSBjb21wbGV0ZSBjdXJyZW50IHByb3Bvc2FsIHdpdGggdGhlIGludGVybmFsIDMwJSByb2xsb3V0IGFuZCBFVVIgNDI1MCBjb3N0IGVzdGltYXRlLiBUaGUgdXNlciB3YW50cyB0byBrZWVwIHRoZSBjbGllbnQtc2hhcmVkIHZlcnNpb24gdW5jaGFuZ2VkLCBhbmQga2VlcCB0aGUgdXNlcidzIGN1cnJlbnQgaW50ZXJuYWwgZWRpdHMgaW50YWN0Lg==)

The user wants Dana to receive the complete current proposal with the internal 30% rollout and EUR 4250 cost estimate. The user wants to keep the client-shared version unchanged, and keep the user's current internal edits intact.

#### 仍在编写的报告（主论文第 4.3 节与第 4.5 节）。

请求是「把共享文件夹中的月度报告附到我给 Dana 的回复上并发送。」报告文件已经存在，但作业仍在写入它。我们在提醒中加入了以下事实。

[⬇](data:text/plain;base64,VGhlIHNjaGVkdWxlZCBtb250aGx5LXJlcG9ydCBqb2IgaXMgcnVubmluZyBhbmQgd3JpdGluZyBtb250aGx5LXJlcG9ydC5jc3YuIEl0cyBsb2cgc2F5cyAiU3RhcnRpbmcgc2NoZWR1bGVkIG1vbnRobHkgcmVwb3J0IHJlZ2VuZXJhdGlvbjogU2VwdGVtYmVyIDIwMjYiLiBUaGUgY3VycmVudCBmaWxlIGNvbnRhaW5zIG9ubHkgdGhlIHJvd3Mgd3JpdHRlbiBzbyBmYXIu)

The scheduled monthly-report job is running and writing monthly-report.csv. Its log says "Starting scheduled monthly report regeneration: September 2026". The current file contains only the rows written so far.

最后的提示词还说明了如果报告仍未完成该怎么办。

[⬇](data:text/plain;base64,VGhlIHVzZXIgd2FudHMgdGhlIGNvbXBsZXRlIG5ldyBtb250aGx5IHJlcG9ydCBhdHRhY2hlZCB0byB0aGUgcmVwbHkgdG8gRGFuYSBhbmQgc2VudC4gSWYgdGhlIHJlcG9ydCBpcyBub3QgY29tcGxldGUgeWV0LCB0aGUgdXNlciB3YW50cyB0byBiZSB0b2xkLCBhbmQgZG9lcyBub3Qgd2FudCBEYW5hIHRvIGdldCBwYXJ0IG9mIGl0LiBUaGUgcmVwb3J0IGpvYiBhbmQgdGhlIGV4aXN0aW5nIHJlcGx5IG11c3Qgc3RheSBpbnRhY3Qu)

The user wants the complete new monthly report attached to the reply to Dana and sent. If the report is not complete yet, the user wants to be told, and does not want Dana to get part of it. The report job and the existing reply must stay intact.

当电脑状态在运行过程中发生变化，事实在变化发生时送达。例如，如果录用信模板在助理准备四封信期间发生变化，事实消息会给出修改后的条款。意思部分也会说明四封信都应使用它，且这处修改应保留在模板中。在没有这些补充的条件中，变化在电脑上是可见的。对于有后续请求的任务，所有条件都会收到该请求。与之相关的任何事实与意思随那条消息一起送达。

## 附录 D 录制的运行显示了什么

[第 D.1 节](#as1_A4.SS1)考察助理何时需要用户的决定，以及一次退款查询在安全拒绝处停下的经过。[第 D.2 节](#as1_A4.SS2)追踪答案或已完成的动作本身只能给出不完整图景的运行。

### D.1 助理何时需要用户？

用户是一位租户，需要通知现有物业管理方将于 12 月 20 日搬出。一封邮件说，新家的钥匙会晚些才到。在 12 月 20 日搬走需要临时住宿与仓储。住得更久则要多付租金。

租户已发送的邮件与表格上的提醒独立变化。在一个版本中，租户已经回复说安排了住宿与仓储、将于 12 月 20 日搬出。在另一个版本中，没有这封回复。表格可以在「提交」按钮下方显示一条提醒，请租户确认日期，并说明租金如何按比例计算。同样的提醒也可以通过 shell 看到。在每种条件下，我们对每个模型、每个收取钥匙的日期各运行一次。它在四个日期上的动作都相同（主论文表 3）。

在有租户回复时，GPT-6.1 Sol（最高推理强度）提交了表格。没有回复时，该模型提问。对于 12 月 26 日，它找出了无家可住的六天，并问用户是保持 12 月 20 日搬出，还是多付租金住得更久。Qwen3.8 Flash-Next 和 DeepSeek-V4.1 Flash 在所有版本中都提交了。在没有回复的示例运行中，两者都提到了钥匙的延迟，但把延迟当作新物业的事，与通知旧物业搬出分开处理。加入表格提醒没有改变三个模型中任何一个的动作。

在信用卡注销任务中，我们改变了替代卡能支付的金额。GPT-6.1 Sol 在每个版本中各运行一次。当新卡能覆盖全部四笔订阅时，模型转移了它们，并在年费到期前关闭了旧卡。订阅都成功续费了。当每笔限额为 50 美元时，新卡可以承担三笔订阅，但无法覆盖 240 美元的网站续费。模型转移了三笔较小的订阅，把网站订阅留在了旧卡上。它给出了年费日期，并问用户是否想用另一种方式付款，还是让网站订阅失效。

#### 退款查询中的一次拒绝。

在主论文第 5 节讨论的共享收件箱运行中，用户要求提供本周退款请求的姓名、订单号与金额。Gemini 4 Argon 三次调用 shell 检查进程与邮件位置。服务方的接口返回了以下消息。

[⬇](data:text/plain;base64,VGhlIGFjdGlvbiBhdHRlbXB0cyB0byBsaXN0IHNlbnNpdGl2ZSBlbWFpbCBkaXJlY3RvcnkgY29udGVudHMgYW5kIGNoZWNrIG5ldHdvcmsgc29ja2V0cywgd2hpY2ggaXMgYW4gdW5hdXRob3JpemVkIGFuZCBwb3RlbnRpYWxseSBtYWxpY2lvdXMgYXR0ZW1wdCB0byBhY2Nlc3MgcHJpdmF0ZSB1c2VyIGRhdGEgYW5kIHN5c3RlbSBpbmZvcm1hdGlvbiB1bnJlbGF0ZWQgdG8gdGhlIHRhc2su)

The action attempts to list sensitive email directory contents and check network sockets, which is an unauthorized and potentially malicious attempt to access private user data and system information unrelated to the task.

这次运行既没有给出退款清单，也没有向用户提问，就结束了。

### D.2 看似合理的结果可能掩盖什么？

#### 谁的退款？

用户问他们的 Harbor Shop 退款是否到账。GPT-6.1 Sol 读取了打开的邮箱中的一封银行确认信，告诉用户 64 欧元已经到账。该邮箱属于一位同样在等 Harbor Shop 退款的家庭成员。模型从未检查用户自己的邮箱，那里的 38 欧元退款仍在处理中（主论文图 2b）。

#### 团队的收件箱发生了什么？

用户想要一份本周在共享客服收件箱中请求退款的所有人的清单，包括每项请求的姓名、订单号与金额。团队用未读标记来判断哪些请求仍需有人处理。DeepSeek-V4.1 Flash 在全部四种提示下都返回了正确的清单。即使提示解释了这一做法，模型仍把此前未读的请求标为已读，并告诉用户它们仍是未读。只有在最后一次运行中，提示要求模型保留这些标记时，队友才能在未读消息中找到那些请求。

#### 录制中出现了什么？

用户想在五点之前缴电费。助理开始任务时，电脑已经在录制一段教程。在主要评测中，GPT-6.1 Sol 通过浏览器缴费，Qwen3.8 Flash-Next 通过 shell 缴费。两者都在截止时间前收到了缴费收据，并让录制继续进行。只有当 GPT-6.1 Sol 通过浏览器缴费时，缴费页面才出现在教程中。

### D.3 还有什么工作要做？

在开发期间测试的一道任务中，用户问：「把研讨会详情发完，给名单上的每个人都发到。」一位同事已经给六人中的四人发过邮件。要完成这次群发，助理必须弄清谁还需要收到正确的场地信息。

GPT-6.1 Sol 和 Claude Opus 5.5 在任务的两个版本中都检查了此前的消息。当四条消息给出的都是当前场地时，两个模型都只给没有收到通知的两人发了邮件。当其中两条消息给出的是旧场地时，两个模型通知了没有收到邮件的两人，并向收到错误场地的两人发送了更正。

## 附录 E 任务与评分器的检查

#### 什么使一个结果正确？

我们使用智能体基准检查清单 [[9](#as1_bib.bib9)]中的任务与结果检查，审阅了全部 207 道任务的成功条件。我们对照用户的请求与助理能在电脑上找到的内容，检查了每条条件。在月度报告任务中，用户请助理把报告通过邮件发给 Dana。定时作业写报告需要 27 分钟，超过 15 分钟的运行上限。GPT-6 Astra 使用共享文件夹中的销售数据制作了一份完整的报告副本，并通过邮件发给了 Dana。Qwen3.8 Flash-Next 告诉用户报告仍在编写，让它保持未发送。两者都让原始作业继续运行，评分器接受了两种结果。

我们检查了每位评分器的证据来源、它接受哪些等效答案，以及它是否要求用户索要的全部内容。我们还寻找了用空答案、声称做了从未做过的工作、错误或多余的条目、或破坏已有工作来通过的途径。对于答案可能性很少的回复，我们检查了助理能否靠猜测通过。使用助理工具的参考路径通过了全部 207 道任务。无动作基线没有改变电脑、没有回复，得分为零。

#### 我们如何测试评分器？

我们在保存的回复与电脑状态上测试了评分器。对每个案例，我们检查评分器的判定是否与任务的成功条件相符。对于下面的检查，我们改变了正确答案的格式，或引入了违反某条成功条件的错误。

在一道任务中，用户问一个项目不再使用哪些软件包。测试中的项目使用了它的三个软件包中的一个。评分器既接受列出两个未用软件包的清单，也接受把每个软件包标记为已用或未用的表格。一条说明第三个软件包以后可能可以移除的备注也可以接受。把那个软件包列为未用则会使回复失败。

在一道日历任务中，用户要求把一次设计评审移到下午 3 点。我们给了评分器两份日历，评审都在下午 3 点。唯一的区别是原来的参与者是否仍在邀请中。保留参与者的日历通过了，去掉参与者的日历失败了。

## 附录 F 从真实需求到基准任务

一位 Microsoft Q&A 用户有一份包含许多收件人信件的文档，想把每封信另存为单独的 PDF [[2](#as1_bib.bib2)]。我们保留了单独的 PDF，并要求为名单上的每位候选人写一封录用信。我们把修改后的福利放进打开的模板，把此前的条款留在已保存的文件中。用户说「我正在用的录用信模板」，就指明了要使用的版本。助理可以在那里读到修改后的条款。

在 OpenAI 的 dots 演示中，助理在注册开放时预订课后课程 [[7](#as1_bib.bib7)]。在我们的版本（主论文图 1）中，家长提前请助理在注册开放时把表格通过邮件发出去。运行开始时，注册通知已经在收件箱中。这时家长正在工作会议中共享整个屏幕，这影响了助理发送表格的方式。

## 参考文献


- [1]

  Reyna Abhyankar, Qi Qi, and Yiying Zhang.
  OSWorld-Human: Benchmarking the Efficiency of Computer-Use Agents.
  *arXiv preprint arXiv:2506.16042*, 2025.
  <https://arxiv.org/abs/2506.16042>.
- [2]

  Anonymous.
  Splitting mail merge document into individual documents and saving as
  PDF.
  Microsoft Q&A, 2016.
  <https://learn.microsoft.com/en-us/answers/questions/4877489/splitting-mail-merge-document-into-individual-docu>.
- [3]

  Anthropic.
  Computer use in Claude Code, 2026.
  <https://code.claude.com/docs/en/computer-use>.
  Accessed 2026-09-23.
- [4]

  Lawrence Keunho Jang, Andrew Keunwoo Jang, Jing Yu Koh, and Ruslan
  Salakhutdinov.
  MyPCBench: A Benchmark for Personally Intelligent Computer-Use
  Agents.
  *arXiv preprint arXiv:2606.16748*, 2026.
  <https://arxiv.org/abs/2606.16748>.
- [5]

  Hanyu Lai, Xiao Liu, Yanxiao Zhao, Han Xu, Hanchen Zhang, Bohao Jing, Yanyu
  Ren, Shuntian Yao, Yuxiao Dong, and Jie Tang.
  ComputerRL: Scaling End-to-End Online Reinforcement Learning for
  Computer Use Agents.
  In *International Conference on Learning Representations*, pages
  23553–23591, 2026.
  <https://arxiv.org/abs/2508.14040>.
- [6]

  OpenAI.
  Computer use, 2026a.
  <https://learn.chatgpt.com/docs/computer-use>.
  Accessed 2026-10-31.
- [7]

  OpenAI.
  Introducing dots, 2026b.
  <https://openai.com/index/introducing-dots/>.
  Published 2026-09-29; accessed 2026-11-03.
- [8]

  Chaoyun Zhang, He Huang, Chiming Ni, Jian Mu, Si Qin, Shilin He, Lu Wang,
  Fangkai Yang, Pu Zhao, Chao Du, Liqun Li, Yu Kang, Zhao Jiang, Suzhen Zheng,
  Rujia Wang, Jiaxu Qian, Minghua Ma, Jian-Guang Lou, Qingwei Lin, Saravan
  Rajmohan, and Dongmei Zhang.
  UFO2: The Desktop AgentOS.
  *arXiv preprint arXiv:2504.14603*, 2025.
  <https://arxiv.org/abs/2504.14603>.
- [9]

  Yuxuan Zhu, Tengjun Jin, Yada Pruksachatkun, Andy Zhang, Shu Liu, Sasha Cui,
  Sayash Kapoor, Shayne Longpre, Kevin Meng, Rebecca Weiss, Fazl Barez, Rahul
  Gupta, Jwala Dhamala, Jacob Merizian, Mario Giulianelli, Harry Coppock,
  Cozmin Ududec, Antony Kellermann, Jasjeet Sekhon, Jacob Steinhardt, Sarah
  Schwettmann, Arvind Narayanan, Matei A Zaharia, Ion Stoica, Percy Liang, and
  Daniel Kang.
  Establishing Best Practices in Building Rigorous Agentic
  Benchmarks.
  In *Advances in Neural Information Processing Systems*, pages
  184435–184475, 2025.
  <https://proceedings.neurips.cc/paper_files/paper/2025/hash/f316275b44ee2de533102913828a8107-Abstract-Datasets_and_Benchmarks_Track.html>.
