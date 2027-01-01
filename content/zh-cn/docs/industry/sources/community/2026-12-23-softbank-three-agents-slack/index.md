---
title: "个人 AI 智能体能成为团队吗：把三个智能体集中到 Slack 用一个月"
linkTitle: "三智能体 Slack 一个月"
date: 2026-12-23
originalTitle: "パーソナル AI エージェントはチームになるのか？ ― 3体を Slack に集めて1か月使って見えた、仕事の受け渡し方"
sourceUrl: "https://zenn.dev/softbank/articles/6a7e5209a74de0"
author: "辻 拓真"
publisher: "SoftBank Tech Blog（Zenn）"
language: ja
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-31
tags: [实测评测, 持续执行, 交互渠道, 运行环境]
products: [muse, dots]
---

{{< source-info >}}

**收录说明**：直接下载后用 extract.py 抽取；删去页首标签、作者名片、评论区与目录。作者是软银工程师，内容是个人账户上的使用经验。文中第三个产品 Pickle 不在跟踪清单中，products 不列。窗口外补收。原文全文存于本目录的 original.md，网站上不显示，待翻译。

**内容摘要**：作者把 dots、Muse、Pickle 三个智能体接入同一个个人 Slack 工作区，用了约一个月。文中列出三者的云电脑规格（dots 为 Debian 13、9 核、9.7 GiB 内存，Muse 为 Ubuntu 24.04、1.5 核、6 GiB 内存）及价格、凭证保管等对照，为 2026 年 12 月 23 日的观测。Muse 的标准 Slack 连接以用户名义发帖，作者另建了 Slack 应用；同时用实时接收和轮询补漏时出现重复回复，且 Muse 的云电脑时常停止，两条接收路径会一起中断。一次改约之后，三个智能体分别提醒、重复登记，后来改为每件事只由一个智能体负责写操作。作者提醒三者说法一致不等于正确，因为它们可能引用同一份过时数据。

**保留理由**：少见的多智能体协作长期实测，有 dots 与 Muse 云电脑规格的并列观测，以及重复回复、共同故障点、写操作归属等具体问题与处理办法。
