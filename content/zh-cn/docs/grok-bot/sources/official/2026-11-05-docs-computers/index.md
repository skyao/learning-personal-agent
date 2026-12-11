---
title: "文档：管理成员的计算机与数据"
linkTitle: "文档：管理计算机"
date: 2026-11-05
originalTitle: "Manage Grok Bot computers"
sourceUrl: "https://docs.x.ai/grok-bot/computers"
altUrls: ["https://cursor.com/docs/grok-bot/computers", "https://docs.grok.com/grok-bot/computers"]
author: "未署名"
publisher: "SpaceXSI（Grok Bot 文档，docs.grok.com）"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-10
updatedAt: 2026-12-10
dateNote: "文档不标日期，取收集日期；2026-11-28 发现原文更新：新增 Enterprise 团队管理员可在设置变更后用 Restart all VMs 重建全员计算机；操作限每团队同时一个，他人启动显示 Not Started；新增失败原因 Recreation status unavailable；2026-12-10 发现原文更新：网络策略变更改为运行中计算机须 Restart all VMs 才生效（此前为无需重建即可到达）；仪表盘与审计日志链接迁至 grok.com，Cursor 改称 Grok Build"
tags: [运行环境, 隐私, 安全]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：2026-11 起 cursor.com 的 Grok Bot 文档地址 308 跳转到 docs.x.ai 的同名页，2026-11-28 起改按 docs.x.ai 的 Markdown 版本存档，去掉了文首的分组标签和文末的相关页面列表。以下为首次收录时的说明：Grok Bot 的产品文档与帮助页由 Cursor 托管（Cursor 于 2026-08-14 并入 SpaceXSI）。直接下载；去掉了文末的相关页面列表与反馈按钮；折叠式 FAQ 的问题文字原在按钮中，抽取时已保留。原文全文存于本目录的 original.md，网站上不显示，已翻译。2026-12-10 发现原文更新，已按 docs.grok.com 的 Markdown 版本覆盖原文存档，删去旧译文，已重新翻译。

**内容摘要**：每个团队成员有一台托管计算机，其上的所有 Bot 都在这里工作。**Manage Member Computers and Data** 仅限 Enterprise，组织管理员和 Enterprise 团队管理员可用，可批量重建（Recreate）或终止（Terminate）成员的计算机，删除计算机及数据，或删除成员的全部 Grok Bot 数据。重建和终止都保留成员的持久磁盘，重建时正在执行的 Bot 会在安全点暂停并在新计算机上继续，终止则让运行中的工作停止，下次发消息会在同一磁盘上新建计算机；删除计算机及数据一次最多 1,000 名成员，删除全部数据一次最多 100 名，均不可撤销并写入审计日志。每个团队同时只能有一个操作，包括其他管理员或 API 发起的；团队设置变更后，Grok Bot 页会出现 **Restart VMs to apply changed settings**，可用 **Restart all VMs** 重建全员计算机，网络策略变更对运行中的计算机也须经此才生效。还可设置保留期，在无人给成员的任何 Bot 发消息达 30 至 365 天后自动删除休眠的计算机，默认关闭且删除前不通知。

**保留理由**：写明了计算机重建、终止、删除的差别和数据保留规则，是了解云端计算机生命周期与持久磁盘的直接材料。

---

管理 Grok Bot 计算机

你团队的每位成员都有一台托管计算机，他们运行的每个 Bot 都在那里完成其工作。位于[仪表盘 Grok Bot 页](https://grok.com/dashboard/grok-bot) **Security & Compliance** 下的 **Manage Member Computers and Data**，让管理员可以一次性为许多成员重建或终止计算机、[删除计算机及其数据](#delete-vms-and-data)，或[删除一位成员的全部 Grok Bot 数据](#delete-all-grok-bot-data)。位于 **Data Retention** 下的 **Retention Period for Computers** 会为你[删除不活跃的计算机](#delete-inactive-computers-automatically)。其余管理员控制项见 [Grok Bot for teams and enterprises](https://docs.grok.com/grok-bot/teams-and-enterprises)。

**Manage Member Computers and Data 仅限 Enterprise**。组织管理员和 Enterprise 团队管理员可以使用它。成员永远看不到这个控制项。团队管理员还可以在[设置变更后重启团队的计算机](#restart-after-a-settings-change)。

## 重建或终止

这两种操作都保留成员的持久磁盘（durable disk），因此他们已同步的 Bot、文件和登录信息会在下一台计算机上回来。两者都会移除成员自己安装的应用和软件包。你的 Team Setup Scripts 安装的任何东西都会在新计算机上回来。

| 操作 | 发生什么 | 何时使用 |
| --- | --- | --- |
| **Recreate** | 在最新镜像上构建一台替代计算机，并运行 [Team Setup Scripts](https://docs.grok.com/grok-bot/private-networks)。当前计算机在替代计算机准备好之前保持可用，然后 Grok Bot 切换过去。一个正处于一轮执行中途的 Bot 会在安全点暂停，并在新计算机上继续。如果它无法及时暂停，该成员的重建就不会启动，并显示为失败。 | 一次性向许多成员推出新镜像或 Team Setup 清单。运行中的计算机需要用 **Restart all VMs** 来应用[网络策略](https://docs.grok.com/grok-bot/security/network-and-connectivity#when-changes-take-effect)变更。 |
| **Terminate** | 删除成员的计算机，无论它正在运行还是已休眠。正在运行的工作会停止。计算机不会自行重启；成员的下一条消息会在同一持久磁盘上启动一台新的计算机。 | 结束一位成员当前的工作，或清除一台卡住的计算机。终止不会移除访问权限；见[常见问题](#faq)。 |

## 删除 VM 与数据

**Delete VMs and Data** 删除一位成员的计算机及其持久磁盘。他们的 Bot 和对话会保留，他们的下一条消息会启动一台空的计算机。

* 每次操作**至多 1,000 名成员**。
* **它无法撤销。**每次操作都记录在[审计日志](https://grok.com/dashboard/audit-logs)中。

## 删除全部 Grok Bot 数据

**Delete All Grok Bot Data** 永久删除一位成员在其所属每个团队中的 Bot、对话、记忆、例行任务（routines）和计算机。这包括队友使用的 Team Bots、已连接的应用、电子邮件收件箱和文件。他们的账号会保留，他们会留在团队中，并在下次使用 Grok Bot 时从头开始。

* 每次操作**至多 100 名成员**。
* **它无法撤销。**每次操作都记录在[审计日志](https://grok.com/dashboard/audit-logs)中。

## 运行一次操作

### 打开 Manage Member Computers and Data

前往[仪表盘中的 Grok Bot](https://grok.com/dashboard/grok-bot)，在 **Security & Compliance** 下找到 **Manage Member Computers and Data**，然后选择 **Manage**。

### 选择成员

按姓名或电子邮件搜索，然后勾选你想要的成员。**Select all** 选中当前结果中的所有人。

### 选择一项操作

打开 **Manage selected**，选择 **Recreate VMs** 或 **Terminate VMs**。一个确认界面会重述该操作以及它影响的成员人数。同一菜单还提供 [Delete VMs and Data](#delete-vms-and-data) 和 [Delete All Grok Bot Data](#delete-all-grok-bot-data)。只有当你想让该成员从空状态开始时，才使用其中任一项。

### 确认

选择 **Recreate VMs** 或 **Terminate VMs** 以启动。没有计算机的成员会被跳过。

### 查看结果

一张进度卡显示已排队、运行中、已完成、已跳过和已失败的计数，每位成员的行显示其状态。操作完成后，选择 **Done** 以清除结果并开始另一次操作。

## 一次操作如何运行

* **它在服务器端运行。**关闭对话框或浏览器不会停止它。在同一浏览器中重新打开 **Manage**，即可接续查看进度。
* **大型操作需要一段时间。**成员分批处理，每次重建都要等替代计算机准备好，才计为完成。
* **每个团队同时只能有一次操作。**在你对已完成的结果选择 **Done** 之前，操作按钮保持禁用。该限制涵盖每位管理员：在团队的另一次操作仍在运行时启动，会显示 **Not Started** 且不做任何更改。选择 **Done**，等正在运行的操作完成，然后重新启动。
* **Retry Start 永远不会重复工作。**当仪表盘无法确认操作已启动时，使用它。
* **被拒绝的启动会说明原因。**一次无法运行的启动，例如因为所选成员都不再在团队中，会显示 **Not Started** 及原因，且不做任何更改。

## 通过 API 运行操作

要从脚本向许多团队推出，用 Organization API 启动同样的操作。组织管理员可以重建、终止或删除成员的计算机，或删除他们的全部 Grok Bot 数据。你发送一个团队、一份成员名单和一项操作，然后轮询该操作以获取其计数，并且对于至多 1,000 名成员的操作，获取每位成员的结果。

API 与仪表盘共享每个团队同时只能有一次操作的限制。从任一处启动的操作都会阻塞另一处，直到它完成。

该 API 需要一个具有 `admin:*` 范围的 Organization API 密钥。端点、请求字段和错误代码见 Organization API 参考中的 [Grok Bot computers](https://docs.grok.com/build/agents-window/account/organizations/organization-admin-api#grok-bot-computers)。

## 被跳过和失败的成员

一次已完成的操作会列出你所选每位成员的结果。

| 结果 | 含义 | 该怎么做 |
| --- | --- | --- |
| **Skipped**，无 VM | 该成员没有正在运行或已休眠的计算机。 | 无需做任何事。 |
| **Skipped**，操作无法完成 | 该成员已离开团队或从未登录过，或其账号在操作排队期间发生了变化。 | 无需做任何事。 |
| **Failed**，另一次重建正在进行 | 该成员的计算机已经在被重建，由一次更新或另一位管理员发起。 | 等它完成，然后为该成员重新运行。 |
| **Failed**，VM 扫描未完成 | Grok Build 无法确认该成员计算机的状态，因此未做任何更改。 | 几分钟后重新运行该操作。 |
| **Failed**，另一次删除正在进行 | 该成员的 Grok Bot 数据已经在被删除。 | 等它完成。 |
| **Failed**，Grok Bot 数据无法删除 | 删除未完成。 | 重新运行该操作。如果它失败两次，[联系支持](https://docs.grok.com/grok-bot/troubleshooting#before-contacting-support)。 |
| **Failed**，操作无法完成 | 重建或终止未完成。对于重建，该成员计算机上的一个 Bot 可能无法及时暂停，该成员保留其当前计算机。 | 为受影响的成员重新运行该操作，如果可以，等他们的 Bot 空闲时再运行。如果它失败两次，[联系支持](https://docs.grok.com/grok-bot/troubleshooting#before-contacting-support)，并提供该成员的电子邮件和操作时间。 |
| **Failed**，重建状态不可用 | Grok Build 无法判断该成员的计算机上是否已经在运行一次重建，因此未做任何更改。 | 几分钟后重新运行该操作。 |

## 设置变更后重启

在团队设置的某些变更之后，Grok Bot 页顶部会显示 **Restart VMs to apply changed settings**。选择 **Restart all VMs**，然后选择 **Recreate VMs**，以当前团队设置重建团队每位成员的计算机。该重启像任何其他重建操作一样运行，具有相同的进度卡和结果，提示会在它启动后清除。

Enterprise 团队的团队管理员可以运行这次重启，不只是组织管理员。它只做重建；**Terminate VMs** 和 **Delete VMs and Data** 位于 **Manage Member Computers and Data** 下。

## 自动删除不活跃的计算机

一台已休眠的计算机会一直保留，直到有人删除它，即使该成员已经离开或停止使用 Grok Bot。同一仪表盘页 **Data Retention** 下的 **Retention Period for Computers** 会为你做这项清理。当在你选择的期间内没有人给一位成员的任何 Bot 发过消息时，Grok Build 会在他们的计算机下次处于睡眠状态时，删除它及其持久磁盘。消息计入来自应用或 Slack 的消息，无论是该成员还是队友发送的。例行任务和 Bot 自行启动的其他工作不计入。发送一条消息会重新开始计数。

该设置默认关闭。选择 30、60、90、180 或 365 天，或 30 至 365 天的自定义期间。开启它或缩短期间会先打开一个确认界面。

* **删除的工作方式与 [Delete VMs and data](#delete-vms-and-data) 相同。**该成员的 Bot 和对话会保留。他们的文件、登录信息和已安装应用将永远消失，他们的下一条消息会启动一台空的计算机。
* **没有任何警告。**成员在其计算机被删除之前不会收到通知。
* **最短的期间胜出。**一台计算机跨越一位成员所属的每个团队，因此它遵循其任一 Enterprise 团队设定的最短期间。

每次删除都记录在[审计日志](https://grok.com/dashboard/audit-logs)中。关闭该设置会停止进一步的删除。

## 成员看到什么

在重建期间，桌面应用会显示 **Updating Grok Bot's computer**，直到切换完成。正在工作的 Bot 会在安全点暂停，并在新计算机上继续。计算机内的登录会话在它被重建时可能掉线，因此成员要按照你的身份提供方的策略，重新登录公司工具。

在终止之后，该成员的下一条消息会在其持久磁盘上启动一台新的计算机。重新连接可能需要几分钟。已同步的 Bot、文件和登录信息会回来；正在运行的一轮执行会丢失。

## 常见问题

### 我可以从另一个团队重建一位成员的计算机吗？

可以。从他们所属的任何团队中选择该成员。一台计算机服务于该成员所在的每个团队，因此从一个团队重建或终止它，会影响各处的同一台计算机。

### 终止会阻止一位成员使用 Grok Bot 吗？

不会。终止一台计算机结束该成员当前的工作。他们的下一条消息会在同一持久磁盘上启动一台新的计算机，带着他们的 Bot、文件和登录信息。要移除访问权限，把该成员从团队中移除，或用 **Manage Group Access** 关闭其访问权限，并在你的身份提供方中撤销其会话。见 [Enable Grok Bot](https://docs.grok.com/grok-bot/teams-and-enterprises#enable-grok-bot)。

### 自动删除会打断一个仍在工作的 Bot 吗？

不会。它只删除一台处于睡眠状态的计算机。一台处于唤醒状态的计算机，因为一个 Bot 正在工作或该成员正在使用 Grok Bot，永远不会被该设置删除，即使该成员的 Bot 在整个期间都没有收到过消息。
