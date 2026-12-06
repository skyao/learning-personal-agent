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
translation: 待翻译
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
