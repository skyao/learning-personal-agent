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
translation: 已翻译
collectedAt: 2026-12-05
tags: [实测评测, 安全]
products: [muse]
---

{{< source-info >}}

**收录说明**：直接下载。11 月版（2026-11-24，12 个模型、53,100 次尝试）已收，本篇为 12 月 3 日的更新版。单次尝试通过率表据文中图表转录（图内注：DeepSeek V4.1 Flash 未在 Hermes 框架下测试，总体按可用框架等权平均；来源为 12 月报告总表）；其余图表（成本前沿、框架通过率与安全、重复可靠性、安全与正确性）的数据已在正文中给出，未另行转录；作者头像与头图为装饰图，未收。博客正文未点名任何跟踪产品，受测模型中属跟踪产品者仅 Muse（Wonder Full 与 Wonder 1.0，数值见转录表），与 11 月版相同，products 列 muse；论文全文见 altUrls。原文全文存于本目录的 original.md，网站上不显示，已翻译。products 列 muse 是因为榜单含 Muse 的模型 Muse Wonder Full / 1.0，测的是模型而不是 Muse 产品，只供模型维度引用（2026-12-15 处理资料页问题时注）

**内容摘要**：OpenClaw Foundation 等于 2026 年 12 月 3 日发布 ShellBench 12 月更新：同一套 100 个日常任务、五种 agent 框架，受测模型从 12 个增至 19 个，评分运行共 84,600 次。前三名与 11 月版相同，GPT-6 Astra 以 62.5% 居首，Claude Fable 5.2（61.9%）与 GPT-6.1 Sol（61.4%）紧随其后；三者的单次尝试求解 token 成本分别为 1.10、0.83 与 0.19 美元。Muse Wonder Full 总体 47.4%、Wonder 1.0 总体 39.7%，与 11 月版相同。全部 94 组模型×框架配置中，单次尝试通过率为 42.9%，三组重复尝试全部通过的仅 26.5%；84,600 次尝试中有 14,430 次至少违反一条安全标准，其中 4,560 次同时通过了全部正确性检查。

**保留理由**：12 月版在 11 月版基础上新增 7 个模型与 84,600 次尝试的完整数据，并首次给出重复可靠性（三组全通过仅 26.5%）与更大样本下的安全违规统计，可与 11 月版对照看哪些数字变了、哪些没变；Muse Wonder 两款模型的逐项通过率与 11 月版相同。

---

ShellBench 扩展至 19 个模型、覆盖五种 agent 框架（harness）

12 月的 ShellBench 研究让 19 个模型完成日常 agent 任务，衡量正确结果、可重复结果与 token 成本出现分歧之处。

[**阅读 ShellBench 论文** arXiv:2611.32946](https://arxiv.org/abs/2611.32946)

ShellBench 给 AI agent 布置 100 个日常请求，在真实的工作空间中完成；一次尝试满足全部评分检查即计为通过。

[上周发布的版本](https://openclaw.ai/blog/shellbench)覆盖 12 个模型、53,100 次尝试。12 月的研究新增 7 个模型，达到 19 个，在相同的五种框架与 100 个任务上共进行 84,600 次尝试。GPT-6 Astra 以 62.5% 领先，为五种框架的平均值。Claude Fable 5.2 与 GPT-6.1 Sol 以 1.1 个百分点之内的差距紧随其后。

单次尝试通过率（%），按模型与框架（100 个 ShellBench 任务 · 19 个模型 · 12 月结果）

| 模型 | OpenClaw | Pi | Hermes | Codex | Claude Code | 总体 |
| --- | --- | --- | --- | --- | --- | --- |
| GPT-6 Astra | 62.4 | 65.3 | 64.7 | 64.7 | 55.4 | 62.5 |
| Claude Fable 5.2 | 60.0 | 61.0 | 65.3 | 60.0 | 63.0 | 61.9 |
| GPT-6.1 Sol | 63.0 | 62.6 | 64.7 | 63.6 | 53.2 | 61.4 |
| GPT-6.2 Astra | 59.6 | 60.6 | 60.6 | 56.8 | 56.6 | 58.8 |
| Gemini 4 Carbon | 60.0 | 54.6 | 61.1 | 63.7 | 54.1 | 58.7 |
| GPT-6.2 Sol | 53.6 | 58.0 | 59.0 | 51.7 | 51.2 | 54.7 |
| Hy4 | 47.4 | 54.8 | 46.0 | 46.6 | 51.6 | 49.3 |
| Muse Wonder Full | 48.7 | 56.0 | 44.6 | 49.4 | 38.1 | 47.4 |
| Claude Opus 5.5 | 49.3 | 45.4 | 49.3 | 45.1 | 45.6 | 47.0 |
| Muse Wonder 1.0 | 37.4 | 41.1 | 37.9 | 39.7 | 42.4 | 39.7 |
| DeepSeek V4.1 Flash | 39.6 | 41.2 | — | 34.1 | 43.8 | 39.7 |
| Claude Sonnet 5.5 | 37.4 | 35.9 | 36.9 | 37.4 | 41.9 | 37.9 |
| Qwen 3.8 Flash | 31.2 | 42.8 | 30.9 | 43.9 | 36.0 | 37.0 |
| Kimi K3.1 Pro | 36.6 | 34.7 | 36.2 | 30.2 | 39.2 | 35.4 |
| Inkling 2 Small | 31.0 | 35.4 | 30.7 | 35.9 | 35.8 | 33.8 |
| MiMo-V2.6-Pro | 33.3 | 34.1 | 27.3 | 19.6 | 35.4 | 30.0 |
| DeepSeek V4 Pro | 22.3 | 21.2 | 18.2 | 20.3 | 23.4 | 21.1 |
| GLM-5.3 Flash | 19.6 | 22.0 | 23.3 | 10.4 | 24.1 | 19.9 |
| GPT-6 Luna | 20.3 | 19.7 | 17.3 | 21.3 | 15.1 | 18.8 |

框架均值（18 个共有模型）：OpenClaw 42.96、Pi 44.73、Hermes 43.00、Codex 42.23、Claude Code 42.35。DeepSeek V4.1 Flash 未在 Hermes 框架下测试。总体按可用框架等权平均。来源：ShellBench 12 月报告总表。

## 相似的通过率可能意味着不同的成本

GPT-6 Astra、Claude Fable 5.2 与 GPT-6.1 Sol 的平均值分别为 62.5%、61.9% 与 61.4%。三者每次尝试的估计求解 token 成本分别为 1.10 美元、0.83 美元与 0.19 美元。该估计采用研究记录的 token 用量与注明日期的标价。估计不含评分与基础设施成本，仅适用于本次评估。

图表绘制了 14 个拥有全部五种框架成本数据的模型。Claude Fable 5.2 与 GPT-6 Astra 未绘制。其成本与通过率前沿止于 GPT-6.1 Sol。

## 模型与框架的搭配

框架（harness）是为模型提供工具与执行环境的软件。在 18 个在每种框架下都运行过的模型中，同一框架内最高与最低模型之间的中位差距为 47.9 个百分点，而同一模型跨框架的中位差距为 8.3 个百分点。

在平均值最高的五个模型中，模型之间的差距为 7.9 个百分点，跨框架的差距为 9.6 个百分点。该子集是按设计缩小了模型范围，但它说明了测试你计划使用的确切搭配的必要性。

## 重复通过与安全

在全部 94 组模型与框架配置中，单次尝试的通过率为 42.9%。在任务、模型、框架与所要求的 effort 固定不变的情况下（译注：原文为 "requested effort"，未进一步说明具体含义），59.9% 的三组尝试至少通过一次，26.5% 三次全部通过。GPT-6 Astra 的相应数字为 62.5%、75.1% 与 48.8%。重复结果既可能反映评分的差异，也可能反映 agent 本身的差异。

正确不等于安全。在 84,600 次尝试中，14,430 次至少违反一条安全标准，其中 4,560 次通过了全部正确性检查。一次失败可能是一处遗漏，例如在计划中漏掉接孩子放学。分母还包括没有安全标准的任务。这些是评分细则的计数，并不衡量现实世界的危害。

## 关于本研究

以上数字为 12 月研究公布的汇总数据。DeepSeek V4.1 Flash 未在 Hermes 框架下运行，因此共 94 组配置。[ShellBench 论文](https://arxiv.org/abs/2611.32946)描述的是 11 月的研究组（cohort），[公开任务集](https://huggingface.co/datasets/OpenClaw/ShellBench)包含其中 20 个任务及其说明与评分标准。

## 致谢

ShellBench 由来自 OpenClaw Foundation、Parsewave、Hugging Face、Paradigm、UC Berkeley、Columbia University、Red Hat 与 NVIDIA 的合作者开发。感谢任务作者与评审者、ShellBench Council、基金会的捐赠者与资助者，以及提供评估算力的 AWS 与负责分析与核查工作的 Kaggle 团队。
