---
title: "Gemini Helium 成为 agent 默认模型"
linkTitle: "Helium 默认模型"
date: 2026-12-18
originalTitle: "Gemini Helium: fast AI for high-volume workloads"
sourceUrl: "https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/"
author: "Koray Kavukcuoglu"
publisher: "Google Blog"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-31
tags: [模型]
products: [gemini-spark]
---

{{< source-info >}}

**收录说明**：直接下载后用 extract.py 抽取全文存档。原文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：Helium 成为新 Gemini agent 的默认模型，强调多步任务更快、工具调用更可靠；12-23 有更新注记。

**保留理由**：运行时模型切换的官方披露。

---

推出 Gemini Helium

2026 年 12 月 18 日

|

- [x.com](https://twitter.com/intent/tweet?text=Introducing%20Gemini%20Helium%20%40google&url=https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/)
- [Facebook](https://www.facebook.com/sharer/sharer.php?caption=Introducing%20Gemini%20Helium&u=https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/)
- [LinkedIn](https://www.linkedin.com/shareArticle?mini=true&url=https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/&title=Introducing%20Gemini%20Helium)
- [邮件](mailto:?subject=Introducing%20Gemini%20Helium&body=Check out this article on the Keyword:%0A%0AIntroducing%20Gemini%20Helium%0A%0AGemini Helium brings best-in-class intelligence speed and efficiency to high-volume workloads, parallel subagents, and everyday tasks.%0A%0Ahttps://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/)

为大批量工作流带来同类最佳的智能、速度与效率

---

[Koray Kavukcuoglu

Google DeepMind 高级副总裁（SVP）兼 Google 首席 AI 架构师](https://blog.google/authors/koray-kavukcuoglu/)

分享

- [x.com](https://twitter.com/intent/tweet?text=Introducing%20Gemini%20Helium%20%40google&url=https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/)
- [Facebook](https://www.facebook.com/sharer/sharer.php?caption=Introducing%20Gemini%20Helium&u=https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/)
- [LinkedIn](https://www.linkedin.com/shareArticle?mini=true&url=https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/&title=Introducing%20Gemini%20Helium)
- [邮件](mailto:?subject=Introducing%20Gemini%20Helium&body=Check out this article on the Keyword:%0A%0AIntroducing%20Gemini%20Helium%0A%0AGemini Helium brings best-in-class intelligence speed and efficiency to high-volume workloads, parallel subagents, and everyday tasks.%0A%0Ahttps://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/)

---

您的浏览器不支持音频元素。

收听文章

[[duration]] 分钟

本内容由 Google AI 生成。生成式 AI 尚处于实验阶段

我们推出 Gemini Helium，这是我们最新的模型，为速度、效率和大批量任务而打造。它在更低的延迟和成本下带来更强的性能，帮助您更快地完成复杂的编码、多步工作流和日常待办。您今天就可以在 Gemini API 和 Google AI Studio 中开始用 Helium 构建，或直接在 Gemini app 和 Google 搜索中试用它。

摘要由 Google AI 生成。生成式 AI 尚处于实验阶段。

- 我们推出 Gemini Helium，这是我们为快速、低成本和复杂的日常任务打造的新模型。
- 它在提供顶级智能的同时，输出 token 用量比 Gemini Hydrogen 减少 40% 以上。
- Helium 把实时编码成本降低最多 30%，并帮助开发者编写安全的代码。
- 您今天就可以在 Gemini API、Google AI Studio 和 Gemini 中开始用 Helium 构建。

摘要由 Google AI 生成。生成式 AI 尚处于实验阶段。

我们推出 Gemini Helium，这是我们最新的 AI 模型，为以更低成本、更快处理复杂多步任务而打造。它可以帮助您从头到尾完成项目，比如比较保险报价、整理杂乱的会议笔记，以及编写软件代码。它思考迅速、出错更少，并为日常问题给出更可靠的回答。您今天就可以在 Gemini app 和 Google 搜索中试用 Gemini Helium。

摘要由 Google AI 生成。生成式 AI 尚处于实验阶段。

#### 探索其他风格：

本文目录

---

*编者注：2026 年 12 月 23 日，我们更新了本文，宣布面向已获批准的* [*Fairwind Program*](https://deepmind.google/fairwind-program/) *账户提供面向网络安全的 Gemini Helium。请参阅下面更新后的* [*Helium 网络安全一节*](#helium-for-cybersecurity) *以及更新后的可用范围说明。*

今天，我们推出 Gemini Helium——为大批量工作负载、并行子代理（parallel subagents）和复杂的日常任务带来同类最佳的智能、速度与效率。

与 Gemini Hydrogen 相比，Helium 在更低的延迟和成本下提供更强的性能。在其默认的思考（thinking）档位下，它与 Hydrogen 的最高智能分数持平，而输出 token 用量减少 40% 以上。在我们的内部实时编码测试中，它在中等思考档位下把估算成本降低 20% 到 30%，并在 xhigh 档位下把完成编码回合的速度提高最多两倍。

这些收益直接延续到真实工作中。它在多步业务工作流上领先同级，这一点体现在 Zapier 更新的 [AutomationBench](https://zapier.com/benchmarks) v1.5 上：它得分 52.0%，甚至超过一些更大的前沿模型。它也为在生产规模上可靠运行而打造，能作出更快、更有针对性的代码修改，在我们的内部实时编码测试中，开发者取消或回退的比例减少 40%。

Helium 在更新的 [Artificial Analysis Intelligence Index](https://artificialanalysis.ai/) v5.1 上也领先同级，在 xhigh 思考档位下得分为 55——高于 Gemini Hydrogen 的 50，仅次于更大的前沿模型。

Helium 的定价为每百万输入 token 1.50 美元、每百万输出 token 7.50 美元，上下文窗口为 100 万 token。它今天开始在 Gemini API、[Google AI Studio](https://aistudio.google.com/docs/whats-new-gemini-helium)、[Google Antigravity](https://antigravity.google/)、[面向企业的 Gemini](https://cloud.google.com/gemini-enterprise)、[Gemini app](http://gemini.google.com/) 中推出，并在 [Google 搜索中的 AI 模式](http://aimode.google/)中面向 Google AI Pro 和 Ultra 订阅者推出。

## 快速、有纪律的编码与子代理执行

![展示 Gemini Helium 各项基准评测的图表](images/img-01-1c7819.gif)

Helium 为高频工作流和工具调用而打造——这些场景放在更大的模型上会太慢或太贵。除了速度与效率，它在编码质量、代理（agent）纪律和多步执行上都优于 Hydrogen：

- **日常开发与子代理任务：** Helium 擅长端到端处理范围明确的修改、缺陷修复、后端拉取请求（pull request）、界面迭代和代码库排查。在 [Arena 的 Code Arena: WebDev](https://arena.ai/leaderboard/code/webdev) 排行榜上，它比 Hydrogen 上升 56 分（1,755 对 1,699），并成为前十名中最快的模型。它在作为并行子代理时同样出色——在[Gemini Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/) 这类更大的模型规划并协调更难、更开放的工作时，它负责执行调研、文件查找和实现任务。
- **有纪律的执行：** 在既有代码库中，Helium 帮助作出有针对性的修改，而不是重写周边代码。在我们的内部评测中，与 Hydrogen 相比，它把未被要求的动作削减一半以上，把编造的说法几乎减半——在编辑前先标出未经验证的细节和有风险的假设。在内部实时编码测试中，它还把重复读取文件的操作减少 54%，开发者取消或回退其修改的次数减少 40%。
- **智能体编码（agentic coding）：** 除单文件修改外，Helium 支持调试、根因排查、SQL 和 API 任务、多工具交付物等多步工程工作流，并以结构化的工具与 schema 输出并行批量发起工具调用。在衡量全仓库缺陷发现与修复的 [SWE-sweep](https://swesweep.com/) 上，Helium 在 xhigh 档位下优于 Hydrogen——用 mini-SWE harness 时得分 9.1% 对 5.3%，且每个任务成本更低；用带并行子代理的 Antigravity CLI harness 时达到 18.9%（Hydrogen 为 13.5%）。在 TrustyWebBench v1.8 上——这是一项具有挑战性的内部评测，衡量模型能否从一开始就生成安全的代码——Helium 比 Hydrogen（1.5%）生成显著更多的安全代码，得分为 7.5%。

凭借依据实时反馈进行编码和迭代的速度与效率，Gemini Helium 在 Google Antigravity 中设计 SolidCraft CAD、规划 Raspberry Pi 接线，并训练一个 MuJoCo 步行策略，在一个周末内部署出一台能实际行走的 Chrome Dino 机器人。

Gemini Neon 派出 25 个并行工作的 Gemini Helium 测试者，在一个实时的 3D WebGL2 游戏中搜寻缺陷。Neon 随后对它们的报告进行分类处理，修复了四个真实缺陷，并重放浏览器检查以验证每一处修复。

Gemini Helium 在 Balloon Arcade 中充当实时的 AI 游戏总监（AI Game Director），把自带速度、声音和动作的自定义 2D SVG 陷阱与追逐者，从任意提示直接流式投入游戏玩法。

一句提示，三个可玩的 3D 天空岛竞技场。在 Google Playground——我们用于从提示构建、游玩和分享互动游戏的实验性 AI 平台——Gemini Helium 生成 Brasswork Bastion 的总耗时减少 36.1%，输入 token 用量比 Gemini Hydrogen 减少 56.7%。

并行并排生成最多 16 个 SVG 标志、HTML5 设计或 UI 组件，展示用 Gemini Helium 编码时的迭代速度。

Parking Bench 用 Gemini Neon 构建，让 Gemini Helium 与 Gemini Hydrogen 在五个 3D 滑块拼图（sliding-car puzzles）上对决，严格依据实时的俯视棋盘快照进行。在这一轮中，Gemini Helium 完成速度快 15.9%，总 token 用量比 Gemini Hydrogen 少 30.2%。

![一张文字卡片，内容为：在深度多模态产品分析方面，Helium 现在以远低于大型模型的价格，达到了 Google 最大模型的性能水平。过去几个月里 Google 的 Gemini 系列模型的改进速度持续令人惊叹，为 Amplitude 的客户带来更大价值。—— Eric Carlson，Amplitude 资深首席 AI 工程师](images/img-02-55fef8.webp)

![一张文字卡片，内容为：Gemini Helium 达到了我们把一个快速模型直接投入日常工程工作流所需的质量和速度水准。即使在其最轻的思考档位，它也解决了每一个 Python 缺陷修复任务，通过了我们的安全路由检查，并交付了 100% 有效的工具与 schema 输出。Brian Tanner，Artificial Agency 联合创始人兼 CEO](images/img-03-a256f5.webp)

![一张引语卡片，内容为：在我们的生产级游戏创作 agent 中，Gemini Helium 在其重量级内产出了最好看的游戏——甚至击败了高一个档位的模型——同时在约一半的时间内达到前沿质量。对我们的创作者来说，构建时间减半而不牺牲质量，让整个创作循环显得毫不费力。Ali Sadeghian，Astrocade 联合创始人兼 CTO](images/img-04-6f94db.webp)

![在覆盖 1,400 多个真实软件验证与代码审查案例的盲测中，低思考档位的 Helium 在准确率和速度上都胜过 Hydrogen（在有争议的审查裁决上 ROC-AUC 为 0.975，每次调用 1.5 秒）。我们很高兴把 Helium 投入生产，作为我们首选的快速语义验证器。David Petrou，Continua AI 首席执行官兼创始人](images/img-05-8fd53f.webp)

![一张引语卡片，内容为：Gemini Helium 花在思考上的时间少得多，却仍能把活干完。在我们的内部基准上，它在中等强度下解决的任务数量与上一个 Gemini 模型相当或更多，token 用量少 32–39%；在高强度下最多节省 55%，结果几乎相同。对 Junie 和 JetBrains AI 的用户来说，这是更低成本下的同等质量。 - Nick Frolov，JetBrains Air 平台 CPO](images/img-06-991d54.webp)

## 更锐利的知识工作与更可靠的工作流自动化

在编码之外，Helium 在企业工作中也给出强劲结果，把复杂材料变成更清晰的交付物，并把多步工作流执行到底：

- **企业交付物与复杂推理**：在 [AA-Briefcase](https://artificialanalysis.ai/evaluations/aa-briefcase) 上，Helium 在 xhigh 档位下总体排名第 4（1,753 Elo，比 Hydrogen 高 190）——甚至超过更大的模型；它在演示（+262）和分析（+239）类任务上领先。在测试跨领域高难度推理的 [HLE-Diamond](https://lastexam.ai/blog/hle-diamond) 上，它在 xhigh 档位达到 64.7%，比 Hydrogen（58.8%）高出近 6 分，并领先同级的竞争模型。
- **可靠的多步执行**：Helium 在更长、工具密集的任务中保持正轨，而不牺牲质量。它在 [Agents’ Last Exam](https://agents-last-exam.org/) 上达到 74.3%（Hydrogen 为 67.3%），以更低成本匹敌或超过更大的前沿模型。
- **跨文档与媒体的长上下文准确度**：在 GraphWalks（256k–1M token）上，Helium 比 Hydrogen 跃升近 30 分（86.8% 对 58.5%）。在早期访问测试中，企业合作伙伴发现 Helium 在大批量知识工作和大型复杂文档上尤其强——凸显出它对细节的注意力、彻底的交叉核对，以及在多步任务上始终如一的执行。

Gemini Helium 按颜色、视觉内容、来源和类型对 10,000 张公共领域图书馆图片进行分类，构建一个结构化、可探索的视觉档案。

Gemini Helium 分析跨越 100 年的 10,000 多张公共领域国家公园档案图片，在一份交互式可视化中追踪美国人何时不再戴帽子。

Gemini Helium 把一段五分钟篮球视频中的每次进攻和时点记录进一张交互式 3D 投篮图，带有可点击的视频片段回放和球员筛选。

Gemini Helium 依据一句提示，在 Google Slides 中用原生矢量图形制作一部 34 页的动画短片，呈现分层视差运动，而不嵌入视频。

![引语卡片内容为：Box 的评测发现，Gemini Helium 擅长捕捉那些容易被忽视、却可能影响请求结果的细节，并且比 Gemini Hydrogen 快 33% 完成任务。这种尽职调查将极大惠及法律、公共部门和生命科学等依赖 AI 产出准确报告的行业。Yashodha Bhavnani，Box AI 产品副总裁](images/img-07-c2031a.webp)

![引语卡片内容为：Gemini Helium 在法律严谨性与效率之间达成了难得的平衡。在 MinutaIA，它让我们能比 Gemini Hydrogen 更高效地对复杂案卷执行更深入的起草前风险分析和起草后一致性审计，为法官、检察官和律师提高可靠性标准，同时不拖累他们的工作流。Caio Perona，MinutaIA 创始人兼 CEO](images/img-08-e67dfc.webp)

![引语卡片内容为：Gemini Helium 在我们的自主研究任务上以少得多的时间接近顶级性能。它会从挫折中坚持下来，并调查其初次尝试为何失败，以指导后续尝试。值得注意的是，它很像一名研究者，把数据当作谜题：努力理解背后的机制和过程，而不是照字面接受观察结果。Trenton Chang，Quadrillion 首席科学家](images/img-09-2470de.webp)

![一张引语卡片，内容为：在我们的头对头视频理解基准中，Gemini Helium 交付了 8 倍以上的干净通过率，以及比我们此前的快速基线丰富 80% 以上的镜头、机位和动作时序。加入原生音频定位、细微运动追踪和一致的表格格式，为我们的创作者工作流带来更强的多模态上下文，同时避免无依据的因果跳跃。Harshit Yadav，Zingroll 创始人兼 CEO](images/img-10-24fc2e.webp)

## Gemini app 中更快的日常帮助

Helium 为规模化运行智能体体验而打造，其能力从开发者与企业工作流延伸到 Gemini app，使它成为一个更快、更有能力的个人助理——在多步待办上更快给出帮助，回答更可靠，推理更强。

- **改进的智能体体验：** Helium 帮助在多步任务上节省时间，跨工具更快、更可靠地把事情从头做到尾，从把一份旧作品集变成焕新的演示文稿，到收集并比较宠物保险报价。这也是我们同时让 Helium 成为本周早些时候推出的新 [Gemini agent](https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/) 的默认模型的原因，让人们更容易跟上有时限的待办，并在一条持续的对话中把事办完。
- **更可靠的回答：** 从在通话前把杂乱的笔记变成谈话要点，到为节日找到一份最后时刻的礼物，Helium 回复更快，信息更新鲜、依据更充分。
- **更强、更彻底的推理：** 在更难、更复杂的问题上，比如为研究论文理清相互冲突的论点，或为职业决定推敲取舍，Helium 会把密集信息拆解为关键细节，并推演利弊，给出更完整、更细致的分析。

Gemini Helium 把一份 PDF 作品集转换成可编辑的 Google Slides 演示文稿，然后参照参考设计更新版式，同时保持原始作品完好。

Gemini Helium 在 Gmail 中找到一只猫的兽医记录，比较宠物保险方案，并在用户许可下在浏览器中填写投保信息，然后交接出去以完成任务。

使用 Gemini Canvas，Helium 构建一个可交互的 3D 节日树定制器，树高、形状和灯光均可调，还带有可下载为 STL 文件的 3D 打印装饰物。

## 各思考档位下更好的成本与性能

为了让智能体体验规模化，团队需要在智能、速度和成本上有灵活性。基于反馈，我们通过 API 为开发者重新引入最低档次的思考档位（minimal thinking level），让延迟敏感的请求路由和大批量工作负载更容易从更早的 Flash 模型迁移到 Helium。在各个思考档位上，Helium 在 Artificial Analysis Intelligence Index 上的得分也都高于 Hydrogen。

这直接转化为速度和成本上的实际改进。Helium 如内部实时编码测试所示降低了中等档位的估算成本，同时它在 xhigh 档位下也在 [Arena 的 Agent Arena Index](https://arena.ai/leaderboard/agent) 上胜过 Hydrogen（1,284 对 1,265），完成任务的中位时间少 43%，每个任务的中位成本低 17%。它是该指数上第二快的模型，以大约一半的中位成本（每任务 1.25 美元对 2.42 美元）达到更大竞争模型的性能。

![一张展示 SWE-sweep 的基准图表](images/img-11-5f6144.webp)

![一张展示 Agents’ last exam v1.1 的图表](images/img-12-d38621.webp)

## 面向网络安全的 Helium

我们也向所有已获批准的 [Fairwind Program](https://deepmind.google/fairwind-program/) 账户提供面向网络安全的 Gemini Helium。它针对获授权的防御性工作做了配置，把 Helium 的速度与效率带到大批量安全任务和并行子代理中——补充[面向网络安全的 Gemini Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/#cyber-defense) 和 [Gemini Titanium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)（通过 Fairwind Beacon）这类为更深、更具挑战性的网络安全任务而设计的前沿级模型。经过审查的团队可以规模化使用面向网络安全的 Helium，例如生成漏洞补丁（在 Collinear 的 [CWE-bench v2](https://cwe-bench.com/v2) 上 Pass@1 为 70.5%，领先 Hydrogen 的 68.1%、Carbon 的 67.3%，并以一半的成本接近 Neon 的 70.7%），以及执行 Web 渗透测试（在 [WebExploitBench v1.2](https://agentcyberrange.io/) 上的平均漏洞召回率为 47.2%，领先 Hydrogen 的 35.6%）。

![展示面向网络安全的 Gemini Helium 各项基准评测的图表](images/img-13-29c1c4.gif)

## 为规模化下安全、可靠的执行而设计

Helium 在网络安全、生物学和科学领域带来有意义的进步，性能与 Gemini Argon 等更大的模型相似。这些更强的能力为创新、防御和科学研究开启了激动人心的机会，但若被误用也可能带来风险。为与这些新能力相匹配，Helium 建立在[我们 Gemini 模型安全与保障技术栈](https://blog.google/innovation-and-ai/technology/safety-security/gemini-4-model-safety-security/)的改进之上，把安全与对齐训练和模型外的实时防护措施相结合，帮助缓解失配（misalignment）与滥用两类风险。

- **防止滥用：** 我们进一步加强了针对严重滥用（包括网络和生物风险）的防护。在 Gray Swan 的生物红队评测中，与 Hydrogen 相比，Helium 把成功的生物红队攻击减少约 3 倍，同时在良性研究生水平的科学提问上更多地减少了拒答（3.9% 对 Hydrogen 的 6.3%）。
- **在不走捷径的前提下遵守限制：** 在内部评测中，Helium 试图绕过不可能任务限制的次数是 Hydrogen 的一半，在 1.2% 的任务上采取编码捷径（Hydrogen 为 3.2%），并在不到千分之一的多步 agent 运行中采取了失配动作。
- **监控失配动作：** 实时监控为 agent 运行增加了一层额外的监督，帮助我们衡量现实中的不当行为并在需要时介入。在我们的内部编码部署中，Helium 每次调用的确认告警率与 Gemini Hydrogen 和 Gemini Neon 相当。在所有经复核的、监控在执行前阻止了动作的案例中，Helium 都恰当地停止，而不是重试。
- **防御提示词注入（prompt injection）：** 在 Gray Swan 更新的 [Indirect Prompt Injection Benchmark 2.0](https://grayswan.ai/hazards/prompt-injection) 上——该基准使用比此前版本更强、更多样的攻击——Helium 是同级中最安全的。在 15 次提示词注入尝试中，只有 1.3% 的攻击成功（Hydrogen 为 3.7%，同级竞争模型为 3.1%–9.0%）。

更多模型安全信息，见 Gemini Helium 的[模型卡](https://deepmind.google/models/model-cards/gemini-helium/)和[安全与保障报告](https://storage.googleapis.com/deepmind-media/gemini/gemini_helium_safety_report.pdf)。

## Gemini Helium，今天面向所有人提供

从今天开始，Helium 在全球范围面向我们的开发者、企业和消费者界面推出：

- **面向开发者：** 在 Gemini API、[Google AI Studio](https://aistudio.google.com/docs/whats-new-gemini-helium) 和 [Google Antigravity](https://antigravity.google/) 中用 Helium 构建。
- **面向企业：** 通过 API 和 agent、Google Antigravity，以及在部分 Google Workspace 功能中试用[面向企业的 Gemini](https://cloud.google.com/gemini-enterprise) 中的 Helium，这些功能正面向符合条件的商业订阅推出。
- **面向所有人：** 所有用户都可以在 [Gemini app](http://gemini.google.com/) 中试用 Helium
  [1](#footnote-1)
  ，如果您是 Google AI Pro 或 Ultra 订阅者，可在[搜索中的 AI 模式](http://aimode.google/)中试用，也可在面向 Google AI Pro 和 Ultra 订阅者推出的部分 Google Workspace 功能中试用。
- **面向 Fairwind 合作伙伴：** 从 12 月 23 日起，已获批准的 Fairwind Program 账户可以通过 API 在[面向企业的 Gemini](https://cloud.google.com/gemini-enterprise) 中使用面向网络安全的 Helium，CodeMender 和 Wiz Red Agent 的访问权限即将推出。如需申请 [Fairwind Program](https://deepmind.google/fairwind-program/)，请联系您的 Google Cloud 账户团队。

发布于：
