---
title: "PlaceBench：150 道地点题实测六款助手，Dots 92 分居首"
linkTitle: "地点题基准实测"
date: 2026-11-18
originalTitle: "PlaceBench: we tested six AI assistants on 150 questions about real places"
sourceUrl: "https://dev.to/voygr/placebench-we-tested-six-ai-assistants-on-150-questions-about-real-places-4gik"
altUrls: ["https://root.benhalpern.com/voygr/placebench-we-tested-six-ai-assistants-on-150-questions-about-real-places-4gik"]
author: "VOYGR"
publisher: "DEV Community"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-11-30
tags: [实测评测]
products: [dots, muse, claude-duet, instinct, grok-bot]
---

{{< source-info >}}

**收录说明**：直接下载全文；删去作者头像与文末评论区。原文发于 dev.to，同一内容另见作者博客 root.benhalpern.com（11-24 转贴），以 dev.to 版为准。无配图。评分模型为 Claude，与被测的 Claude Duet 同源，原文已在局限中说明。

**内容摘要**：Voygr 的 PlaceBench 用 150 道关于真实地点的日常问题实测六款助手，问题覆盖 121 个城市，答案以地点自家网站、运营方时刻表等来源逐条核对，46 道用当地语言写成，多数指定 2026 年 11 月 15–21 日之间的某日某时。Dots 得 92 分居首、且 150 题无一答错；Muse 83 分、Claude Duet 79 分、Instinct 76 分、Grok Bot 73 分，四款在误差范围内接近；对照组 Ask Maps 49 分垫底、答错 30 题。20 道题各问三遍，Dots 三次全对 17 道，Instinct 仅 5 道；另有 12 个答案把人引向已关门、搬迁或改名的地方。全部题目、答案、来源与评分已在 GitHub 以 CC BY 4.0 公开，并附重算分数的脚本。

**保留理由**：以开放数据与置信区间做的地点事实核查基准，覆盖五款跟踪产品；评分由 Claude Opus 5.5 判定、并用 GPT-6.1-Sol 抽查 60 题复核，方法透明。
