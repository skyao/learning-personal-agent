---
title: "拆解 Instinct 的记忆：git 管理的 Markdown 文件，不用向量检索"
linkTitle: "Supermemory 拆解 Instinct 记忆"
date: 2026-09-20
originalTitle: "Reverse-engineering Instinct's memory"
sourceUrl: "https://supermemory.ai/blog/reverse-engineering-instinct-memory/"
author: "Dhravya Shah"
publisher: "Supermemory（博客）"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-02
tags: [记忆与上下文, 运行环境, 实测评测]
products: [instinct]
updatedAt: "2026-10-08"
---

{{< source-info >}}

**收录说明**：Supermemory 创始人 Dhravya Shah 通过 iMessage 界面黑盒探测，还原 Instinct 记忆系统的文章，2026-09-20 发布、10-08 更新；直接下载全文，封面图已本地化。作者在文中声明未见源码、部分推断可能有误；文末附约 60 行用 Supermemory 复现该记忆模式的代码，属作者自家产品演示。窗口外补收（发表于 9 月 20 日，此前轮次未发现）。

**内容摘要**：作者通过多日探测发现，Instinct 的记忆以 git 管理的 Markdown 文件保存，按 entities、knowledge、comms、timeline、workstreams 等目录组织，文件带 ID 与别名并以 [[链接]] 互联，另有约 4250 token 的用户画像、约 8750 token 的压缩回顾与待办看板在每次回答时注入模型。检索不用向量或 BM25，只靠关键词与 grep 式匹配，别名正是为此而设；作者用 pasta、takeout、拼写错误等查询验证了这一点。记忆约每 24 小时摄取一次，对代理本身只读，旧信息保留在 git 历史中，自动遗忘尚未实现。作者按单事实回忆、多跳、时效、更新与矛盾、遗忘等维度给了实测评分，结论是显式检索下可用、自然个性化不一致、遗忘保障未解决。

**保留理由**：目前已收资料中唯一对 Instinct 记忆机制的系统性黑盒拆解，给出了文件结构、token 规模、检索方式与摄取周期等已收官方资料没有的一手细节。
