---
title: "DevelopersIO 实测：从 Claude Duet 启动 Claude Code 会话"
linkTitle: "Duet联动Claude Code实测"
date: 2026-12-11
originalTitle: "Claude Code v2.1.345 の主要アップデート - Claude Duet と Claude Code の連携"
sourceUrl: "https://dev.classmethod.jp/articles/20261211-cc-updates-v2-1-345/"
author: "石川覚"
publisher: "DevelopersIO（Classmethod）"
language: "ja"
fidelity: "全文"
translation: "待翻译"
collectedAt: 2026-12-11
tags: [实测评测, 连接器, 持续执行]
products: [claude-duet]
---

{{< source-info >}}

**收录说明**：直接下载全文存档。前半为 Claude Code v2.1.345 更新汇总与 Duet 去候补的官方复述，后半为作者本人实测；整篇照录，判断时以后半为准。

**内容摘要**：作者在 Web 版 Duet 中新建 Claude Code 云端会话、选仓库下指令，再在 Duet 主聊天里让其给该会话传话。官方称 Duet 可无需每次许可卡给 Claude Code 会话发消息，实测第一次发送仍弹出确认卡，含「总是允许」开关与上下文共享说明。选「仅本次允许」后，Duet 先用会话已有记录抢答、再转报正式回复；claude.ai/code 侧可见该会话及跨会话消息记录。

**保留理由**：去候补后首篇 Duet 与 Claude Code 联动的一手实测，确认卡与官方说法出入一处为已收资料所无。
