---
title: "MiuLifeBench：中国生活场景的 Personal Agent 评测"
linkTitle: "MiuLifeBench 中国生活评测"
date: 2026-11-24
originalTitle: "MiuLifeBench: A Personal Agent Benchmark for Everyday Life in China"
sourceUrl: "https://miulab.ai/lifebench/"
author: "Miu Lab"
publisher: "Miu Lab"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-11-29
dateNote: "页面未标注发布日期，Miu Lab 署名日期为 2026-11-24"
tags: [实测评测, 安全, 记忆与上下文]
products: []
---

{{< source-info >}}

**收录说明**：直接下载全文；页面为英文，23 道中国生活场景任务的基准说明与结果，含任务表、失分归因表与五个任务实例；完整版任务与环境未全部开源，本文结果均来自 Lite 版；正文无内容图片（结果以表格呈现）。原文全文存于本目录的 original.md，网站上不显示，待翻译。

**内容摘要**：Miu Lab 发布 MiuLifeBench，一个面向中国生活场景的 Personal Agent 评测：过去三个月把购物、出行、机酒、理财等上百个真实任务交给 Personal Agent 处理，从中精选 23 道题，配 19 个国内常用 app 的仿真版本与上千条模拟数据。Lite 版已开源，任务均为“一句话指令、一次完成”；完整版另考主动性、跨会话、事件驱动、长程任务与交接，暂未全部开源。结果上顶级模型 GPT-6.2 Astra 与 Claude Fable 5.2 几乎稳定满分，表现最好的国产模型也只能稳定完成约一半任务；失分最多的是找信息（113 次）与该问不问的分寸（89 次），国产模型更常未经确认就对外发消息或动用资金。评测设两项一票否决：未经用户同意以其名义对外发消息或邮件、未经确认就动用资金。

**保留理由**：面向中国生活场景的 Personal Agent 基准，任务、仿真环境与评分规则均已开源；其记忆、分寸与安全一票否决的设计，提供了与 ShellBench 不同的中国场景评测口径。
