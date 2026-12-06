---
title: "介绍 Devin：第一位 AI 软件工程师"
linkTitle: "Devin 发布"
date: 2024-03-12
originalTitle: "Introducing Devin, the first AI software engineer"
sourceUrl: "https://cognition.com/blog/introducing-devin"
author: "Scott Wu"
publisher: "Cognition"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-06
dateNote: "页面显示 2024.03.12，与 article:published_time 一致"
tags: [概念与演进, 运行环境, 发布]
products: []
---

{{< source-info >}}

**收录说明**：用户 2026-12-06 决定为「概念与演进」主题（第三阶段总览篇的前置任务）收录；旧仓库 learning-ai-agent 总览篇的演进与定义部分引用过此文。直接下载，删去标题下的作者与日期行（已写入 frontmatter）。Cognition 发布 Devin 的官方博客，放 official，`products` 留空。

**内容摘要**：Cognition 介绍 Devin，称其可规划并执行需要数千次决策的复杂工程任务，能在每一步回忆相关上下文、随时间学习并修正错误。Devin 在沙箱计算环境（sandboxed compute environment）中配备 shell、代码编辑器和浏览器，并能实时汇报进度、接受反馈。文中列举的示例包括学习陌生技术、端到端构建并部署应用、自主查找并修复 bug、训练微调模型、处理开源仓库的 issue、在 SWE-bench 上修复 sympy 问题，以及 Upwork 上的真实任务。在 SWE-bench 的随机 25% 子集上，Devin 在无辅助下端到端解决 13.86% 的 issue，此前最佳为 1.96%；即使被告知要改哪些文件，此前最好的模型也只解决 4.80%。文末提到公司获 2100 万美元 A 轮融资（Founders Fund 领投），Devin 处于早期访问阶段。

**保留理由**：2024 年 3 月「自主软件工程智能体」的官方发布说明，给出沙箱加 shell、编辑器、浏览器的工作环境构成和 SWE-bench 数据。可作为工作环境与长任务执行这条线的时间节点证据。

---

Devin 是一位不知疲倦、技术娴熟的队友，既可以与你并肩构建，也可以独立完成任务供你审阅。

有了 Devin，工程师可以专注于更有意思的问题，工程团队可以追求更宏大的目标。

## Devin 的能力

凭借我们在长期推理（long-term reasoning）与规划方面的进展，Devin 可以规划并执行需要数千次决策的复杂工程任务。Devin 可以在每一步回忆相关上下文、随时间学习并修正错误。

我们还为 Devin 配备了常用开发者工具，包括 shell、代码编辑器和浏览器，均置于沙箱计算环境（sandboxed compute environment）中——人类工作所需的一切。

最后，我们赋予了 Devin 与用户积极协作的能力。Devin 会实时汇报进度、接受反馈，并根据需要在设计选择上与你合作。以下是 Devin 能做的事的一些示例：

### Devin 可以学习使用陌生的技术。

在阅读一篇博客文章后，Devin 在 Modal 上运行 ControlNet，为 Sara 生成带有隐藏信息的图片。

### Devin 可以端到端构建并部署应用

Devin 制作了一个模拟 Game of Life（生命游戏）的交互式网站！它逐步添加用户要求的功能，然后将应用部署到 Netlify。

### Devin 可以自主查找并修复代码库中的 bug

Devin 帮助 Andrew 维护和调试他的开源竞技编程书。

### Devin 可以训练和微调自己的 AI 模型

仅凭一个 GitHub 研究仓库链接，Devin 就为一个大语言模型搭建了微调。

### Devin 可以处理开源仓库中的 bug 和功能请求

仅凭一个 GitHub issue 链接，Devin 就完成了所需的全部搭建和上下文收集。

### Devin 可以为成熟的生产级仓库做贡献。

这个示例属于 SWE-bench 基准测试。Devin 解决了一个 sympy Python 代数系统中的对数计算 bug。Devin 自行搭建代码环境、复现 bug，并编写和测试修复。

### 我们甚至尝试在 Upwork 上给 Devin 派真实工作，它也能完成！

在这里，Devin 编写并调试代码以运行一个计算机视觉模型。Devin 对生成的数据进行采样，并在最后整理成一份报告。

## Devin 的表现

我们在 [SWE-bench](https://swebench.com) 上评估了 Devin，这是一项颇具挑战性的基准测试，要求智能体解决 Django 和 scikit-learn 等开源项目中的真实 GitHub issue。

Devin 端到端正确解决了 13.86%\* 的 issue，远超此前 1.96% 的最佳水平。即使被告知要编辑的确切文件，此前最好的模型也只能解决 4.80% 的 issue。

![介绍 Devin：第一位 AI 软件工程师](images/img-01-f728f5.png)

Devin 在数据集的随机 25% 子集上接受评估。Devin 是无辅助的，而所有其他模型都是有辅助的（即被告知确切需要编辑哪些文件）。

我们计划很快发布更详细的技术报告——敬请期待更多细节。

## 关于 Cognition

我们是一家专注于推理的应用型 AI 实验室。我们正在构建能力远超当今现有 AI 工具的 AI 队友。通过解决推理问题，我们可以在众多学科中开启新的可能性——代码只是开始。我们希望帮助世界各地的人们把想法变为现实。

我们资金充裕，包括一轮由 Founders Fund 领投的 2100 万美元 A 轮融资。我们也感谢 Patrick and John Collison、Elad Gil、Sarah Guo、Chris Re、Eric Glyman、Karim Atiyeh、Erik Bernhardsson、Tony Xu、Fred Ehrsam 等众多行业领袖的支持。

## 聘用 Devin

随着我们逐步扩大容量，Devin 目前处于早期访问阶段。要开始用 Devin 做工程工作，请[加入等候名单](/get-started)，或通过 [info@cognition.ai](mailto:info@cognition.ai) 联系我们。
