---
title: "文档（docs.grok.com）：审批与自动审查"
linkTitle: "docs：审批与自动审查"
date: 2026-12-08
originalTitle: "Approvals and auto-review"
sourceUrl: "https://docs.grok.com/grok-bot/security/approvals-and-auto-review"
author: "未署名"
publisher: "SpaceXSI（Grok Bot 文档，docs.grok.com）"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-10
dateNote: "文档不标发布日期；日期取站点 sitemap 的 lastmod（2026-12-08）"
tags: [安全, 持续执行, 运行环境]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：docs.grok.com 安全文档拆分后新增的子页（站点 sitemap 的 lastmod 为 2026-12-08），承接原安全总览页中的审批与 Auto-review 部分。直接下载站点提供的 Markdown 版本，去掉了文首的分组标签与文末的相关页面列表，相对链接补为绝对地址。原文全文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：审批线由四层共同决定：团队设置先决定 Bot 能做什么，Auto-review 检查每个高风险动作并放行、转交成员或拦截，规则调整 Auto-review 在何处停下，最后由成员决定需要批准的动作；文中提醒 Auto-review 是模型判断，应与网络策略、连接器策略、推理钩子等不依赖模型的设置配合。Auto-review 是独立的第二模型，事前检查 shell 命令、连接器调用、计算机使用、例程变更、启动 Cloud Agents 与子智能体，不看记忆写入和多数设置变更；默认开启、成员可关，Enterprise 可用 Enforce Auto-review 强制开启。批准有 Allow once、Always allow（存为由模型套用到相似动作的规则）、Deny（Bot 在成员再发消息前不再重试）三种；Ask first 与 Allow automatically 规则冲突时前者胜，团队规则仅在强制 Auto-review 时生效，个人规则不能覆盖团队规则。Team Bot 在 Slack 频道、讨论串与群聊中无人能批准，未强制 Auto-review 时在这些场合不经 Auto-review 运行；例程无人值守，靠 Auto-review 检查，且没有团队级例程列表。本地执行默认每条命令都问并显示确切命令，管理员可用 Execution on Local Computer 封顶（默认 Always allow，即交成员自选）；文末表格列出 Cloud Agents、Allow Sudo、Agent Email、Page sharing、Template sharing、Team Rules 等能力开关的默认值及用户组覆盖的宽严规则。

**保留理由**：这是审批与 Auto-review 首次单独成页，写清了 Team Bot 在群聊中无人批准、例程无团队级列表、团队规则只在强制开启时生效等总览页没有的细节，是判断无人值守运行边界的主要依据。

---

审批与自动审查

Bot 自行行动：它们通过 [MCP 服务器](https://docs.grok.com/grok-bot/mcp)调用工具、运行 shell 命令、发送消息、浏览互联网。作为管理员，你决定哪些操作需要人工审批。本页说明 Grok Bot 如何划这条线，以及控制 Bot 行动的设置。

## Grok Bot 如何决定何时询问

有几层共同起作用：

1. 你的设置先决定 Bot 究竟能做什么，例如它们能否发送邮件，或在成员的笔记本上运行命令。
2. **Auto-review（自动审查）**检查每个高风险操作，并放行、询问成员或拦截它。
3. 规则调整 **Auto-review** 适用于何处。
4. 由成员对任何需要审批的事情做出决定。

自动审查是模型的判断，所以要把它与不依赖模型的设置搭配：你的[网络策略](https://docs.grok.com/grok-bot/security/network-and-connectivity#network-access)、你的[连接器策略](https://docs.grok.com/grok-bot/security/network-and-connectivity#connector-policy)、[推理钩子](https://docs.grok.com/grok-bot/inference-hooks)，以及本页末尾的能力设置。

## 自动审查

**Auto-review（自动审查）**是第二个模型，在 Bot 的高风险操作运行之前检查它们：shell 命令、连接器调用、计算机使用、对例程的更改，以及启动 Cloud Agent 或子智能体。

它默认开启，成员可以关闭它。在 Enterprise 套餐上，在 Grok Bot 页面开启 **Enforce Auto-review（强制自动审查）**，就能始终为所有人保持开启。

自动审查不看记忆写入或大多数设置变更；那些由本页的其他设置覆盖。成员自己机器上的 shell 命令由自动审查连同本地执行权限一起检查。

## 审批

一次审批把某个具体操作的决定权交给成员。成员在应用里或手机上看到 Bot 想做什么、用哪些输入。

* **Allow once（允许一次）**让那一个操作运行。
* **Always allow（始终允许）**保存一条规则，模型会把它套用到以后类似的操作上。
* **Deny（拒绝）**停止该操作。在成员再发一条消息之前，Bot 不会重试它。

一次审批覆盖的是拟执行的操作，不是 Bot 已经完成的工作。

## 规则

规则移动自行运行与等待之间的那条线。

* **Ask first（先询问）**规则让审查器（reviewer）停下匹配的操作等待审批。它们指导审查器，不是硬性拦截。
* **Allow automatically（自动放行）**规则让匹配的操作运行，除非审查器找到别的理由停下它。

规则冲突时，**先询问**胜出。

### 团队规则

在 Enterprise 套餐上，管理员用 Grok Bot 设置页面上的 **Configure Rules（配置规则）**添加团队规则。团队规则适用于每个成员，成员不能编辑它们。团队规则只在**强制自动审查**开启时适用。

### 个人规则

成员在 **Settings > General > Auto-review** 下添加自己的规则。个人规则只适用于该成员的 Bot，在**强制自动审查**开启时不能覆盖团队规则。

### 编写有效的规则

某个操作是否匹配规则由模型判断，所以要写关于具体操作的窄规则。例如：

* 「在公司之外发送邮件前先询问」
* 「通过连接器删除记录前先询问」

## Team Bot

[Team Bot](https://docs.grok.com/grok-bot/team-bots) 带来两个问题：它们用谁的账号，以及当对话里有好几个人时由谁审批它们的操作。答案取决于对话发生在哪里。

| 位置 | 计算机 | 账号 | 谁审批 |
| --- | --- | --- | --- |
| 队友自己的聊天，或 Slack 私信 | 该成员的计算机 | 该成员的账号（询问之后），再加上所有者（Owner）或管理者（Manager）添加的连接器 | 该成员 |
| Slack 频道、讨论串或群聊 | 该 Bot 的一台共享计算机 | 所有者或管理者添加的连接器 | 没有人能 |

在 Slack 频道与群聊中，没有人能回答审批，所以除非你开启**强制自动审查**，Team Bot 在这些场合不经自动审查运行。

管理员在 Grok Bot 页面的 **Manage Shared Bots（管理共享 Bot）**中选择谁能使用每个 Team Bot，以及哪些组自动看到它。在那里删除 Team Bot 会为整个团队移除它及其 Slack 应用。

## 例程

[例程](https://docs.grok.com/grok-bot/skills-routines-and-automations#create-a-routine)无人看管地运行，所以它们的检查必须在没有人参与的情况下工作。它们按计划或在某事发生时启动 Bot：一条 Slack 消息，一个 GitHub、Linear、Sentry 或 PagerDuty 事件，一个 webhook，或一封来信。

* 自动审查检查它们的高风险操作。强制开启它，成员就不能关闭。
* 成员暂停或删除自己的例程。不存在团队级的例程列表。

## 本地执行

成员自己的笔记本位于 SpaceXSI 云之外，所以 Grok Bot 在其上工作之前会先询问。通过桌面应用，Bot 可以运行命令、读取文件，并在它的计算机与成员的机器之间移动文件。默认情况下，它在每条命令之前都询问，并显示确切的命令。成员在 **Settings > Computer** 下选择 **Ask every time（每次都问）**、**Always allow（始终允许）**或 **Never allow（从不允许）**。

管理员用 Grok Bot 页面上的 **Execution on Local Computer（在本地计算机上执行）**为团队封顶。它的默认值 **Always allow** 把选择留给每位成员。除非 Bot 需要在成员的机器上工作，否则选择 **Never allow**。成员自己的设置更严格时仍然生效。

## Bot 能力

最简单的控制是关掉你的团队不用的东西。Grok Bot 页面上的这些团队设置成组地开启或关闭能力。

| 设置 | 控制什么 | 默认值 |
| --- | --- | --- |
| **Cloud Agents** | Bot 是否可以为编码任务启动 Cloud Agent | 开启 |
| [**Allow Sudo on Bot Computers**](https://docs.grok.com/grok-bot/security/bot-computers#root-access)（允许在 Bot 计算机上使用 Sudo） | Bot 是否可以在其计算机上以 root 运行命令（Enterprise） | 开启 |
| **Agent Email（智能体邮箱）** | 成员是否可以给 Bot 一个 `mail.grokbot.com` 地址来收发邮件 | 关闭 |
| **Page sharing（页面分享）** | 成员可以在团队内把[页面](https://docs.grok.com/grok-bot/pages)分享给谁 | 团队中的任何人 |
| **Template sharing（模板分享）** | 控制成员是否可以发布 Bot 模板（**Public**、**Team only** 或 **Off**） | Enterprise 上为 **Team only** 或 **Off**；Teams 上为 **Public** |
| **Team Rules（团队规则）** | 每个成员的 Bot 都遵循的指示 | 无 |

在 Enterprise 套餐上，[某个组的 Grok Bot 标签页](https://docs.grok.com/grok-bot/teams-and-enterprises#group-settings)可以覆盖 **Cloud Agents**、**Agent Email**、**Execution on Local Computer**、[**Local Egress Routing**](https://docs.grok.com/grok-bot/security/network-and-connectivity#where-traffic-comes-from)、**Enforce Auto-review**、**Network**、组规则与组安装脚本。**Allow Sudo on Bot Computers**、**Page sharing** 与 **Template sharing** 适用于整个团队，不能按组设置。组标签页上的 **Enforce Auto-review** 与 **Network** 可以收紧或放宽团队策略；其他组级能力覆盖只会放宽团队默认值。
