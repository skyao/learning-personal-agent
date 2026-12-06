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
translation: 待翻译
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
