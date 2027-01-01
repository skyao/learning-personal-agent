---
title: "试用 Claude Duet 后弄清楚的事"
linkTitle: "Duet 与 Claude Code 搭配"
date: 2026-12-07
originalTitle: "Claude Duetを触ってみて分かったこと"
sourceUrl: "https://zenn.dev/acntechjp/articles/934874cbf09c6f"
author: "shinya.hara"
publisher: "Accenture Japan（有志，Zenn）"
language: ja
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-31
tags: [实测评测, 连接器, 持续执行, 安全]
products: [claude-duet]
---

{{< source-info >}}

**收录说明**：直接下载后用 extract.py 抽取；删去页首标签、招聘链接、作者名片与目录。作者为埃森哲日本员工，以个人名义发表。原文逐条标注「官方」「试过」「Duet 的说明」，区分了依据来源。写于研究预览期（12 月 10 日结束预览之前）。窗口外补收。原文全文存于本目录的 original.md，网站上不显示，待翻译。

**内容摘要**：作者测试 Claude Duet 与 Claude Code、技能、连接器搭配时的能力与限制。Duet 的预约由 Duet 自己执行，与 Claude Code 的定期任务是两回事，关闭应用后仍按时运行。Duet 可以给已有的 Claude Code 会话发指令并读取结果，但不能指定带 API 密钥的环境来启动新会话；首次发消息时需授权，授权后该频道只接受受信任设备的指令，且不能恢复。Duet 没有存放自有 API 密钥的设置；写入 Google Drive 文件时没有要求批准。作者据此提出两种分工方案，并列出尚未弄清的问题。

**保留理由**：逐条区分官方说法与实测结果的机制类记录，写明 Duet 调度 Claude Code 会话的边界、密钥存放限制与不经批准的写入，这些官方页面没有写。
