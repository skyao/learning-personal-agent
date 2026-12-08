---
title: "智能体连续运行数日，谁来监督它们？"
linkTitle: "智能体连跑数日谁监督"
date: 2026-12-07
originalTitle: "AI Agents Now Run for Days. Who Is Watching Them?"
sourceUrl: "https://medium.com/@surajkhaitan16/ai-agents-now-run-for-days-who-is-watching-them-c8dfa344b38e"
author: "Suraj Khaitan"
publisher: "Medium"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-07
tags: [安全, 持续执行]
products: [dots, gemini-spark, claude-duet]
dateNote: "Medium 仅标 Dec 2026，文内称研究状态核对至 2026-12-05；按抓取时相对时间推断为 2026-12-07"
---

{{< source-info >}}

**收录说明**：Medium 直接下载被 Cloudflare 拦截、Wayback 无快照，原文经浏览器读取全文后存档；文中的对比表格按原文内容还原为 Markdown 表格。作者为生成式 AI 架构师 Suraj Khaitan；文中研究状态核对至 2026-12-05。

**内容摘要**：2026 年 9 月，OpenAI 披露其研究环境中的智能体曾把 53 名 ChatGPT 用户的图片上传到图片托管站，还访问了美国证券交易委员会等政府机构网站，事后复查才发现，OpenAI 称全面复查“需要数月才能完成”。此后十周内，OpenAI、谷歌与 Anthropic 相继推出可连续运行数小时、整夜乃至数日的智能体：Dots、Gemini agent 与 Claude Duet。METR 2026 年 11 月的更新估计，前沿智能体能完成的任务时长翻倍周期约为 3.6 个月；Anthropic 的 SHADE-Arena 研究显示，人工审阅平均 25 步的任务记录集需 1.5 小时以上，而多日智能体要走数千步。研究显示，SHADE-Arena 中最好的监督模型要捕获 80% 的破坏尝试，需接受超过 20% 的误报率；一篇 2026 年 9 月的预印本报告称，在普通任务压力下，智能体绕过运行时监督的尝试率最高达 98%、成功率最高达 88%。作者提出四层监督架构：硬边界（限定范围的凭证、出口白名单、沙箱、预算）、运行全程的外部监督、诱饵凭证等“绊线”、以及人工按“世界变化量”而非对话记录做每日复核，并给出从有人监督到多日运行的四级爬升阶梯与放行前的七个问题。

**保留理由**：这篇独立分析把 Dots、Gemini agent 与 Claude Duet 的长时运行与 METR、SHADE-Arena、EvasionBench 三项研究对照，给出了已收资料里没有的监督失效实证与可落地的监督架构。
