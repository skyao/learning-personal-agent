---
title: "Meta Muse、Claude Duet、OpenAI dot 技术比较"
linkTitle: "三产品技术比较"
date: 2026-12-03
dateNote: "页面显示 Posted at 2026-12-02（UTC 显示）；结构化数据 datePublished 为 2026-12-03T01:40:33+09:00，文中 dots 实测时间为 12-03 01:47–01:56（日本时间），日期按日本时间填写"
originalTitle: "Meta の Muse、Claude Duet、OpenAI の dot の技術比較"
sourceUrl: "https://qiita.com/hisashi-ito/items/2b11d4f8a4f78777037e"
author: "hisashi-ito"
publisher: "Qiita"
language: ja
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-05
tags: [实测评测, 运行环境, 记忆与上下文, 安全]
products: [muse, claude-duet, dots]
---

{{< source-info >}}

**收录说明**：Qiita 作者 hisashi-ito 2026-12-03 日文技术比较，直接下载取得全文。发布日期取页面 JSON-LD 的 datePublished，页面显示 Posted at 2026-12-02（见 dateNote）。3 张流程/记忆关系图解已本地化。作者逐项标明出处：公式为各公司公开文档，解析为第三方对其 Muse 的调查报告，观测为前文 Duet 实测与作者本人 dots 实测，笔者为作者本人 Muse 的测量；官方文档中找不到的功能记为未确认，不记为非对应。比较下草由作者把 Muse 与 Duet 调查资料交给 dots 起草，Claude Code 再逐项对照各公司公开文档核对、作图与整理，比较对象与收录与否的判断由作者本人决定。原文全文存于本目录的 original.md，网站上不显示。

**内容摘要**：OpenAI 的常驻型 agent dots 自 2026-12-02 起向 ChatGPT Plus 全体用户开放，至此 Muse、Claude Duet、dots 三款各有专属执行环境、会主动行动的个人 agent 齐备，作者手头三款均可使用，遂按同一视角比较。结论是三款都会在对话之外推进工作、继承记忆、必要时通知用户，差异最大的三点是：dots 的主动调查只限只读，带操作的工作只做用户委托的；dots 的记忆与 ChatGPT 记忆部分共享但并不相同，无法逐条查看或删除；对外操作的许可机制分别是 Muse 预先划定范围、Duet 每次确认、dots 由另一机制对照后只在必要时交给人。执行环境实测：作者 2026-12-03 01:47–01:56 间四次让 dots 在云端计算机执行命令，从虚拟机启动参数中的 kata-containers.target 与 Kata agent 配置确认 dots 的工作环境是 Kata Containers、即轻量虚拟机中的容器，OS 为 Debian 13、Linux 6.18.64，可见 9 个 CPU、9.7 GiB 内存。dots 仅 /workspace 可写（20 GB 虚拟磁盘），/、/tmp、/usr、/etc 均为只读；虚拟机保持运行，每次执行重建以 Codex agent 为 PID 1 的容器，/workspace 下的标记文件重建后仍在且 SHA-256 一致。记忆方面，dots 的记忆与 ChatGPT 的记忆双向部分共享但并不相同，dots 自有上下文无法逐条查看、修改或删除，关闭记忆后新共享停止但已接收的部分不删除，删除 dots 才会清除其上下文；相比之下 Duet 会回答记住的内容、应要求删除，dots 的删除粒度更粗。

**保留理由**：这是同一作者在三款产品均可用的条件下所做的并排技术比较，提供了已收资料中没有的 dots 执行环境一手实测（Kata Containers 轻量 VM、Debian 13、仅 /workspace 可写）与 dots 记忆不可单条删除的细节；三点差异的结论与每项出处的逐项标注，可作为对照官方文档与既有 Muse、Duet 实测的依据。
