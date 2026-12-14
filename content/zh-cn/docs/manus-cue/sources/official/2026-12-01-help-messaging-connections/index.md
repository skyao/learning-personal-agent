---
title: "Cue 帮助：管理消息连接与通知"
linkTitle: "帮助：消息连接"
date: 2026-12-01
originalTitle: "How can I manage Cue messaging connections and notifications?"
sourceUrl: "https://help.cue.im/en/articles/17450799-how-can-i-manage-cue-messaging-connections-and-notifications"
author: "未署名"
publisher: "Cue（Butterfly Effect）"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-13
updatedAt: 2026-12-01
dateNote: "帮助文档不标发布日期；日期取页面结构化数据中的最后修改时间（2026-12-01T08:37:31Z）"
tags: [交互渠道, 安全]
products: [manus-cue]
---

{{< source-info >}}

**收录说明**：Cue 独立帮助中心 help.cue.im 的文章，上轮发现该站已上线（共 39 篇），本轮逐篇判读后补收机制页；截图已下载到 images/，文末相关问题清单照录。原文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：Cue 支持 Apple Messages、WhatsApp、Telegram 与 LINE 作为消息渠道，并明确写 Slack 已不在 Messaging 中提供。可多渠道同时启用，关渠道是暂停连接而非静音。审批须打开 Cue 内请求查看，通知本身不足以批准。

**保留理由**：渠道下线的一手依据：Slack 不再提供，与已收 Manus 帮助页仍列 Slack 四渠道的说法不一致。

---

## 支持的消息渠道

Cue 支持 **Apple Messages、WhatsApp、Telegram 和 LINE** 作为消息渠道（messaging channel）。Messaging 中已不再提供 Slack。

[![](images/img-01-8c2c70.png)](https://downloads.intercomcdn.com/i/o/b4ba7oqb/2846538509/b10e673ebe4337985e331a72e625/messaging-overview-spotlight.png?expires=1797220800&signature=3ebdf83b2ac77afd88b2c07bdc3f30d3dcf34e72a017f50bdaaa5fd73bd3d206&req=digjEMx9lYRfUPMW1HO4zdlucsDB1II1xw%2FJsD2YofyXjZ4YbnOT6hUt0vIc%0AUqfJQgqtoCupILB%2B6BE%3D%0A)

*打开 Settings > Messaging，查看可供连接的消息渠道。*

|  |  |
| --- | --- |
| 连接类型 | 用途 |
| **消息渠道** | 通过某个消息应用与你的 Cue 智能体对话。 |
| **应用连接器（app connector）** | 让 Cue 与另一项服务协同工作。智能体能够使用的应用，见「我如何在 Cue 中连接和管理应用？」。 |

## 管理已连接的渠道

在当前的 Cue 桌面版中，打开 **Settings > Messaging** 即可查看已连接的渠道。你可以同时保持**不止一个渠道**启用。

对于提供智能体与回复模式控制的连接，请查看关联的是哪个智能体，并选择符合你需要的可用回复行为。在把连接移到另一个智能体、或替换某个消息身份之前，请查看任何确认提示。连接了多个平台，并不意味着同一个消息身份同时连接到每一个智能体。

关闭某个渠道会**暂停该连接**；这与仅仅把设备的通知静音不同。

## 确认是哪个应用发出的提醒

一个智能体可以向不止一个已连接的平台发出通知。例如，如果你连接了 Apple Messages 和 Telegram，你在一个应用里发起的消息，也可能在另一个应用里触发提醒。这并不一定意味着你在使用另一个 Cue 账号。

在更改设置之前，请查看通知上的**应用图标**，以及 Cue 中已启用的渠道。Cue 桌面版支持系统通知、通知声音与未读标记。

[![](images/img-02-30149a.png)](https://downloads.intercomcdn.com/i/o/b4ba7oqb/2846424519/5449096e53b46a90ff5ad6e56d0c/general-notifications.png?expires=1797220800&signature=6db2f289ad7fbff0e5cd4bb1e882b4ea1ab6efe8c0f45fd19aa944bd5962e2bc&req=digjEM18mYReUPMW1HO4zbpPTkqRrFsqL0%2B75kD1UCXS4v%2BS8wgJkzbH3d%2F1%0ABOWpumLB3RaEGOjNifk%3D%0A)

*打开 Settings → General，查看 System notifications 与 Sound alert。*

## 如果收不到提醒

1. 打开相关的 Cue 对话，查看回复或审批请求是否已经在那里。
2. 检查预期的消息渠道是否已连接并启用。
3. 检查设备的通知权限，以及**专注（Focus）**或**勿扰（Do Not Disturb）**模式是否正在让 Cue 或消息应用静音。
4. 发一条简单的测试消息，记下哪个应用收到了回复。

如果仍然收不到提醒，请联系支持，并提供你的设备、应用版本、渠道以及测试的时间。

## 查看审批提醒

请在 Cue 中打开实际的请求，阅读它要你批准什么。**仅有通知，不足以作为批准某项操作的信息。** 如果你打不开该请求，请保留对话，并描述你尝试时发生了什么。

## 常见相关问题

- 我如何管理 Cue 的通知与审批提醒？
- 我如何管理我的 Cue 消息连接？
- 我可以把哪些消息应用与 Cue 一起使用？
- 我还能把 Slack 用作 Cue 的消息渠道吗？
- 消息渠道与应用连接器有什么区别？
- 我在 Cue 桌面版的哪里可以看到已连接的消息应用？
- 我可以同时保持多个消息渠道连接吗？
- 我如何查看某个消息连接关联的是哪个智能体？
- 把连接移到另一个智能体之前，我应该检查什么？
- 关闭某个渠道只是把它的通知静音吗？
- 我与 Cue 聊天时，为什么会在另一个消息应用里收到提醒？
- Cue 桌面版支持通知声音与未读标记吗？
- 如果收不到 Cue 的提醒，我应该检查什么？
- 关于缺失的通知，我应该向支持提供哪些信息？
- 我应该如何查看 Cue 的审批通知？
