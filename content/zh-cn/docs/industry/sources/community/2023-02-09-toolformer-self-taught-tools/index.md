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
translation: 待翻译
collectedAt: 2026-12-06
dateNote: "arXiv v1 提交于 2023-02-09，仅此一版"
tags: [概念与演进, 模型, 连接器]
products: []
---

{{< source-info >}}

**收录说明**：用户 2026-12-06 决定为「概念与演进」主题（第三阶段总览篇的前置任务）收录；旧仓库 learning-ai-agent 总览篇的演进与定义部分引用过此文。取自 ar5iv（arXiv 官方实验室的 HTML 渲染，v1），删去 ar5iv 页面导航与页脚。ar5iv 渲染版没有插图，图注与表格保留；公式按渲染出的文本保存。作者来自 Meta AI Research，论文与跟踪产品无关，按研究者论文放 community，`products` 留空。

**内容摘要**：论文提出 Toolformer，一个通过自监督方式学会调用外部工具的语言模型，每个 API 只需少量人工示例。做法是先让模型在语言建模数据（CCNet 子集）上采样 API 调用，执行后只保留能降低后续 token 损失的调用，再用这些调用微调模型本身。模型基于 6.7B 参数的 GPT-J，接入问答系统、Wikipedia 搜索、计算器、翻译系统和日历五种工具；在零样本设置下，Toolformer 在 LAMA、数学（ASDiv 40.4、SVAMP 29.4、MAWPS 44.0）和问答任务上明显优于同规模基线，数学任务上超过 GPT-3（175B），问答任务上仍落后于 GPT-3，困惑度（perplexity）未因此变差。规模实验显示工具使用能力在约 775M 参数时才出现。论文列出的局限包括：不能链式使用工具、不能交互式使用工具（如多轮改写搜索词）、对输入措辞敏感、样本效率低（处理超过一百万篇文档只得到几千条有用的计算器调用）、不考虑调用成本。

**保留理由**：「模型自己决定何时、用什么参数调用哪个工具」这一工具调用（tool use）思路的早期出处，时间为 2023 年 2 月。其中对链式与交互式调用的局限说明，可与后来的 Agent 工具循环对照。
