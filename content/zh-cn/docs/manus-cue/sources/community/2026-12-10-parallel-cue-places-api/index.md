---
title: "Parallel 发布个人智能体搜索：Cue 用 Places API 做本地研究"
linkTitle: "Parallel：Cue 本地研究"
date: 2026-12-10
originalTitle: "Announcing Parallel for Personal Agents"
sourceUrl: "https://parallel.ai/blog/personal-agents"
author: "未署名"
publisher: "Parallel"
language: en
fidelity: 节选
translation: 待翻译
collectedAt: 2026-12-13
dateNote: "发布时间取页面结构化数据（2026-12-10T15:00:00Z）；只节选与 Cue 相关的部分"
tags: [连接器, 功能更新]
products: [manus-cue]
---

{{< source-info >}}

**收录说明**：Parallel 自家博客的发布文，Cue 是其 Places API 的客户案例，文中引 Manus 联合创始人、首席产品官张涛（Tao Zhang）的原话。只收导语、14 倍性能说法、Cue 案例一节与四类结构化结果清单；Tomo 案例、Monitor API 与代码示例未收。演示视频以占位行表示，Cue Trip Planner 配图已下载到 images/。原文存于本目录的 original.md，网站上不显示，待翻译。性能数字为厂商自述，未经独立验证。

**内容摘要**：Parallel 发布面向个人智能体的结构化搜索，覆盖购物、地点、机票与酒店，称在同题对照测试中比浏览器操作快 14 倍、每个正确答案成本低 4 倍。Cue 案例一节标题称 Manus 用 Parallel 做地点研究快 300 倍：张涛说本地信息是用户最常让 Cue 查的事，过去要花数分钟浏览地图和逐页研究，改用 Places API 后可直接拿到结构化结果；正文称 Cue 把结构化本地选项拉进 Trip Planner 约需 2 秒。

**保留理由**：这是首次披露 Cue 后端接入了第三方结构化搜索 API（Parallel Places）替代部分浏览器检索，并给出官方负责人原话与 2 秒量级的耗时说法，此前已收资料只写 Cue 在云电脑里操作浏览器。
