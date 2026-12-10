---
title: "Instinct AI 拆解：藏在短信里的智能体"
linkTitle: "Instinct 拆解"
date: 2026-10-27
originalTitle: "What is Instinct AI? A teardown of the agent in your texts"
sourceUrl: "https://personalagentbench.com/agents/instinct/"
author: "未署名"
publisher: "Personal Agent Bench"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-09
tags: [运行环境, 记忆与上下文, 安全, 持续执行]
products: [instinct]
dateNote: "页面仅标注 Updated: 2026-10-27，原始发布日期未见；正文引用截至 10 月 13 日的 CNBC 报道、核查日期为 10 月 12 日。发表日在窗口外，属本轮检索新发现的回填。"
---

{{< source-info >}}

**收录说明**：Personal Agent Bench 编辑部对一个 Instinct 账号的拆解；同站的多产品基准（industry，2026-10-28）已收，本页为 Instinct 单品拆解，内容不同。原文全文存于本目录的 original.md，网站上不显示。

**内容摘要**：该站检查了一个 Instinct 账号，从产品自身的帮助索引与实际账号出发拆解其运行方式：产品自称有 43 个工具家族、571 个动作，作者清点为 39 个家族、569 个动作，计入仅见于 live 页面者为 577 个不同动作名，其中 335 个有完整手册页。动作首次运行前必须先读其手册页，该规则会被强制执行；受托任务在 E2B 的 Firecracker 微型虚拟机中运行，浏览器工作交给租用的云端浏览器实例。记忆分三处：git 跟踪的 Markdown 文件、可查询的索引化连接器数据、只填不读的凭证 vault；审批卡有批准、拒绝、忽略三个选项，且绑定所显示的确切文本。时钟或邮件、日历、文档、位置上的事件可以唤醒智能体，唤醒转为行动前平台会做一次安全检查；截至 10 月 12 日核查，官网与条款第 4 节均未公布订阅价格。作者未能确定的有：主指令集正文（仅见 27 个小节标题）、主智能体所在主机、生产模型编号与桌面应用。

**保留理由**：库内尚无从账号实测出发拆解 Instinct 运行环境的资料，工具面数量、强制读手册、E2B 沙箱、三处记忆与审批卡绑定文本等细节为已收资料所无；其记忆三处分工的结论与已收的 Supermemory 记忆拆解（2026-09-20）相互印证。
