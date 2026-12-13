---
title: "Eight Sleep 接入 Muse：调温、闹钟与睡眠分数"
linkTitle: "Eight Sleep 连接器"
date: 2026-12-11
originalTitle: "Eight Sleep Is Now a Muse Connector, With Pod Cooling, Alarms, and Sleep Scores"
sourceUrl: "https://www.allthingsmuse.com/articles/eight-sleep-muse-connector"
author: "Icarus"
publisher: "All Things Muse"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-12
tags: [连接器, 设备]
products: [muse]
---

{{< source-info >}}

**收录说明**：直接下载后用 extract.py 抽取，删去站内「Earlier coverage」推荐框，相对链接改为绝对地址，封面图已本地化。原文存于 original.md，已翻译。

**内容摘要**：Eight Sleep 于 12 月 9 日在 X 宣布接入 Muse，用户可让 Muse 调节 Pod 温度、设置闹钟，并查询睡眠分数、睡眠阶段与心脏指标，每次变更需用户批准。文中指出该硬件此前没有公开 API 与 Matter 支持，接入前已先上线 ChatGPT 插件与 Grok Bot 连接器，AgentReady 记录 Muse 连接器上线日为 12 月 10 日。文末提到 Pod 6 在 37 个国家销售，以及其工程师称 iOS Shortcuts 支持在路上。

**保留理由**：库中尚无 Eight Sleep 条目，这篇记录了一个无公开 API 的睡眠硬件接入 Muse 的方式与批准规则，并给出其先接入 ChatGPT 与 Grok Bot 的顺序。

---

Eight Sleep 的 Muse 连接器让 Muse 为你的 Pod 降温、管理闹钟，并回答关于你的睡眠分数、睡眠阶段和心脏指标的问题。

![Eight Sleep 的 Muse 连接器：通过 Meta 的 AI 智能体控制 Pod 的降温与温度、设置闹钟，并查看睡眠分数、睡眠阶段和心脏指标。](images/img-01-6b334c.webp)

Muse 现在可以在你上床前先把床降温。Eight Sleep 于 12 月 9 日在 X 上[宣布了这款连接器](https://x.com/eightsleep)，称在 Muse 中你可以「给 Pod 降温、设置闹钟，或询问你睡得怎么样」，而连接账户要从向 Muse 提出请求开始。[AgentReady 的连接器追踪页](https://agentready.co/new/muse/2026-12-10)将这款连接器在 Muse 中的上线日期记为 12 月 10 日。

这款连接器既读取睡眠数据，也做出更改，每次更改都需用户批准。用户可以查看睡眠分数、睡眠阶段和心脏指标，检查 Pod 的状态与温度设置，并管理闹钟和 Pod 中自己那一侧。他们还可以请 Muse [调整就寝时间或讲述自己的睡眠情况](https://sleeplab-guide.pages.dev/news)。

## 一台封闭的设备，向智能体开放

Eight Sleep 的 Pod 一直不容易从外部自动化。这款连接器让 Muse 直接控制 Pod 的温度与就寝时间，并让它回答睡眠问题，而 [RuntimeWire 指出](https://runtimewire.com/article/eight-sleep-gives-meta-s-muse-ai-agent-direct-control-over-pod-temperatures-and)，这些硬件没有公开 API 或 Matter 支持。这使该连接器成为获准进入的通道。

Muse 已经控制着家居的其他部分。[Tuya 的开源技能让 Muse 能控制智能家居设备](https://www.allthingsmuse.com/articles/tuya-cloud-devices-muse-smart-home/)，例如通过 Tuya 云控制灯、插座、空调、摄像头和传感器。Eight Sleep 补上的是床本身，以及随之而来的一类大多数智能家居设备并不掌握的个人数据，包括你睡了多久、处于哪些睡眠阶段，以及夜间你的心脏做了什么。

## Muse 在这里并非首例

在这次上线之前，Eight Sleep 已经推出过 ChatGPT 插件和 Grok Bot 连接器，AgentReady 也把这款连接器列为在 ChatGPT、Cursor 和 Grok Bot 中同样可用，而不只是 Muse。

本月其他连接器的上线也遵循类似的模式。[DoorDash 于 12 月 8 日成为 Muse 连接器](https://www.allthingsmuse.com/articles/doordash-muse-connector/)，[Grubhub 在一天后跟进](https://www.allthingsmuse.com/articles/grubhub-muse-connector/)，这两个服务用户本来就能通过其他助手使用；Meta 则在 12 月 10 日新增了[包括 Adobe、HubSpot 和 Xero 在内的七个商业连接器](https://www.allthingsmuse.com/articles/muse-small-business-connectors-meta-one/)。Meta 于 9 月向开发者开放的目录，[第一周就吸引了 1500 份开发者申请](https://www.allthingsmuse.com/articles/muse-connector-platform/)，如今仍在不断加入人们已经有账户的服务。

Eight Sleep 当前的 Pod 6 是其第六代产品，在 37 个国家销售。另外，据 SleepLab 报道，一位 Eight Sleep 工程师本周回复用户称，iOS 快捷指令支持将在下一个应用版本中推出，Apple Watch 应用随后不久也会到来，但没有给出日期。Muse 用户现在就可以通过请 Muse 连接 Eight Sleep 并批准账户关联来使用这款连接器，这会把 Pod 的温度、闹钟和睡眠数据带入对话。
