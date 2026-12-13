---
title: "Grok Bot 对 Claude Duet：是同一套配置吗？"
linkTitle: "Grok Bot 与 Duet 配置"
date: 2026-12-11
originalTitle: "Grok Bot vs Claude Duet: Is It the Same Setup?"
sourceUrl: "https://crumpy.net/news/grok-bot-vs-claude-duet-is-it-the-same-setup/"
author: "John Crump"
publisher: "Crumpy.net"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-13
tags: [实测评测, 安全, 运行环境]
products: [grok-bot, claude-duet]
---

{{< source-info >}}

**收录说明**：直接下载后用 extract.py 抽取；删去分享按钮与评论区，图片已下载到 images/。原文全文存于本目录的 original.md，网站上不显示，待翻译。

**内容摘要**：作者长期把 Grok Bot 用作其 homelab AI 团队的 NOC，Duet 12 月 10 日结束研究预览后开始日常使用，比较两者多智能体形态：Grok Bot 由用户创建具名 Bots、共享一台云端电脑并可互相触发，Duet 只对话一个 Claude、由其在后台起 helper 并在 Tasks 页呈现。审批上 Grok Bot 用独立审查智能体执行用户以自然语言写的 allow/block 规则，Duet 在发送、购买前询问且部分动作即使批准也禁止。用量上 Grok Bot 有独立额度（作者 Cursor 方案每周重置），Duet 与 Claude 方案共享额度、后台 check-in 也计入。

**保留理由**：同一用户长期用 Grok Bot、Duet 上线即日常使用的对照，把「谁管理智能体团队」与审批模型差异落到实际配置上。
