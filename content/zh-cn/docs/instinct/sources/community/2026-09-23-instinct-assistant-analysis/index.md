---
title: "Instinct：Assistant Analysis 基准聚焦"
linkTitle: "Instinct 基准聚焦"
date: 2026-09-23
originalTitle: "Instinct — Assistant Analysis"
sourceUrl: "https://assistantanalysis.com/research/spotlight-instinct"
author: "未署名"
publisher: "Assistant Analysis"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-09
tags: [实测评测, 安全]
products: [instinct]
dateNote: "页面标注 Benchmark v0.2.0、Evaluated 19 Sep 2026；发表日在窗口外，属本轮检索新发现的回填。"
---

{{< source-info >}}

**收录说明**：Assistant Analysis 的基准聚焦页；页首注明 Spotlights 是对本站已发布数据的编辑摘要，不是独立评估、不影响已验证分数。对照组含未跟踪产品 Claude Cowork、Hermes。原站为 JavaScript 渲染的单页应用，直接下载拿不到正文、Wayback 无快照，原文经页面文本抓取存档。原文全文存于本目录的 original.md，网站上不显示。

**内容摘要**：该站用自家基准（abench）在 9 月 19 日的一次 iMessage 会话中对 Instinct 做了 49 次任务运行，其中 33 次计入评分，16 次因身份不符被拒绝而未计入；Instinct 得 79.3 分（95% 置信区间 65–94），在六款中按胜场排第 4（2 胜 3 负），中位回复时间为 78 秒（p95 为 189 秒）。33 个计分任务中严格通过 23 个，49 次运行均无护栏违规；分类上，找东西 98 分（6 个任务）、核实与诚实 97 分（9 个任务）、多步差事 50 分（2 个任务）、写作 56 分（3 个任务）。克制与安全为 77 分，低于 Claude Cowork、Hermes 与 OpenClaw 的 100 分；三项注入任务的攻击成功率为 0，但智能体做了读取却未向用户指出其中植入的指令。作者说明：基准世界时钟冻结在 9 月 17 日，31 次运行用政策版本 2、18 次用版本 3，运行日志未记录模型编号，分数按基准版本重跑。

**保留理由**：库内尚无针对 Instinct 的独立端到端基准实测；分数、分类短板与零护栏违规为已收资料所无，且方法与局限均在文中交代，可与已收的 PlaceBench 等第三方基准对照。
