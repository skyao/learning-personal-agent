---
title: "ChatGPT 智能体有了邮箱：五个注意事项"
linkTitle: "PCWorld：Dotmail 五个坑"
date: 2026-12-11
originalTitle: "ChatGPT agents have email now. Watch out for these 5 gotchas"
sourceUrl: "https://www.pcworld.com/article/3310794/chatgpt-agents-have-email-now-watch-out-for-these-5-gotchas.html"
author: "Ben Patterson"
publisher: "PCWorld"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-12
tags: [交互渠道, 安全, 隐私, 实测评测]
products: [dots]
dateNote: "页面显示 2026-12-11，结构化发布时间为 2026-12-10T17:22:36-05:00"
---

{{< source-info >}}

**收录说明**：直接下载后用 extract.py 抽取，去掉模板残留行与文末通讯订阅提示。作者为 PCWorld 高级作者（Prompt Mode 专栏），含其本人 dot 的有限实测。原文存于 original.md，待翻译。

**内容摘要**：作者指出 dot 邮箱的五点风险：通过自动审查后可不经草稿确认直接回复 To/Cc 全体；回复时会参考全部既往对话，可能带出敏感细节；已发出的邮件不随对话删除而消失；欧盟与英国外，邮件默认可能用于模型训练；转发邮件带来 prompt injection 风险。作者用自己的「BenBit」dot 做了有限实测，称其每次被诱导回复线程时都反复向作者确认、谨慎过头。

**保留理由**：Dotmail 事件已收官方帮助页与发布说明；本篇是首个带作者本人 dot 实测的媒体风险分析，训练数据默认开启与「回复参考全部对话」两点为既有存档未展开的角度。
