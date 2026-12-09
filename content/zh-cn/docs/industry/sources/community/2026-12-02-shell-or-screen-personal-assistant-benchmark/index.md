---
title: "ShellOrScreen：207 道个人助理任务实测，Opus 5.5 以 59.9% 居首"
linkTitle: "ShellOrScreen 基准实测"
date: 2026-12-02
originalTitle: "Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use"
sourceUrl: "https://arxiv.org/abs/2612.04217"
altUrls: ["https://arxiv.org/html/2612.04217v1"]
author: "Kangjia Zhao, Chenglong Li, Xingwei Qu, Wei Chow, Haozhan Shen, Yuhao Xia, Jiajun Li, Lingdong Kong, Songhua Liu, Tiancheng Zhao, Chen Zhi, Jianwei Yin"
publisher: "arXiv"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-08
tags: [实测评测, 概念与演进, 模型]
products: []
---

{{< source-info >}}

**收录说明**：直接下载 arXiv HTML 版全文；原文全文存于本目录的 original.md，网站上不显示，待翻译。表 2（15 个模型分任务组成功率）在 HTML 渲染中被压平为数字序列，已按原文表头与正文叙述逐行重建为表格，前导 0 已去掉（如 04.1 记为 4.1）；其余表格均按原文保留。两张配图已本地化到 images/。脚注标记已清理。代码与榜单见 https://github.com/fbj2333/ShellOrScreen。正文提及 dots 一次，仅作个人助理的例子，未将其作为受测对象，products 留空。

**内容摘要**：论文提出 ShellOrScreen 基准：207 道任务，让个人助理在用户正在使用的同一台电脑上工作，请求只说出一部分意思，其余要靠电脑当前状态推断，并决定用 shell 还是屏幕操作。15 个模型参测，Claude Opus 5.5 以 59.9% 居首，13 个模型不足一半；GPT-6 Astra 52.2%、GPT-6.1 Sol 48.8%，最好的开源权重模型 Qwen3.8 Flash-Next 为 41.5%。两条已发表的 shell/屏幕选择规则（Claude Code 式与 MyPCBench 式）在 61 道任务上几乎不改变平均成功率；给模型一句提醒可把平均成功率从 37.5% 提到 44.0%，再给出情境事实提到 67.9%，连同用户本意一起说明则提到 82.2%。论文的结论是：有用的助理必须推断情境要求、把工作做完，并在决定权仍属用户时提问。

**保留理由**：这是针对个人助理本体的第三方基准研究，207 道任务全部围绕“请求没说出口的那部分意思”设计，与已收的 PlaceBench、PersonalAgentBench、ShellBench 形成对照；它给出“情境事实比通道选择规则更重要”的实测证据。
