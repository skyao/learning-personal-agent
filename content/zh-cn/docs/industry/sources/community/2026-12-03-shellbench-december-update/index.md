---
title: "ShellBench 12 月更新：19 个模型、五种框架、84,600 次尝试"
linkTitle: "ShellBench 12 月版"
date: 2026-12-03
originalTitle: "ShellBench expands to 19 models across five agent harnesses"
sourceUrl: "https://openclaw.ai/blog/shellbench-december-update"
altUrls: ["https://www.openclawd.im/blog/shellbench-december-update", "https://arxiv.org/abs/2611.32946"]
author: "Vincent Koc"
publisher: "OpenClaw"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-05
tags: [实测评测, 安全]
products: [muse]
---

{{< source-info >}}

**收录说明**：直接下载。11 月版（2026-11-24，12 个模型、53,100 次尝试）已收，本篇为 12 月 3 日的更新版。单次尝试通过率表据文中图表转录（图内注：DeepSeek V4.1 Flash 未在 Hermes 框架下测试，总体按可用框架等权平均；来源为 12 月报告总表）；其余图表（成本前沿、框架通过率与安全、重复可靠性、安全与正确性）的数据已在正文中给出，未另行转录；作者头像与头图为装饰图，未收。博客正文未点名任何跟踪产品，受测模型中属跟踪产品者仅 Muse（Wonder Full 与 Wonder 1.0，数值见转录表），与 11 月版相同，products 列 muse；论文全文见 altUrls。原文全文存于本目录的 original.md，网站上不显示，待翻译。

**内容摘要**：OpenClaw Foundation 等于 2026 年 12 月 3 日发布 ShellBench 12 月更新：同一套 100 个日常任务、五种 agent 框架，受测模型从 12 个增至 19 个，评分运行共 84,600 次。前三名与 11 月版相同，GPT-6 Astra 以 62.5% 居首，Claude Fable 5.2（61.9%）与 GPT-6.1 Sol（61.4%）紧随其后；三者的单次尝试求解 token 成本分别为 1.10、0.83 与 0.19 美元。Muse Wonder Full 总体 47.4%、Wonder 1.0 总体 39.7%，与 11 月版相同。全部 94 组模型×框架配置中，单次尝试通过率为 42.9%，三组重复尝试全部通过的仅 26.5%；84,600 次尝试中有 14,430 次至少违反一条安全标准，其中 4,560 次同时通过了全部正确性检查。

**保留理由**：12 月版在 11 月版基础上新增 7 个模型与 84,600 次尝试的完整数据，并首次给出重复可靠性（三组全通过仅 26.5%）与更大样本下的安全违规统计，可与 11 月版对照看哪些数字变了、哪些没变；Muse Wonder 两款模型的逐项通过率与 11 月版相同。
