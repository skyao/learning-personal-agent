---
title: "文档（docs.grok.com）：数据与隐私"
linkTitle: "docs：数据与隐私"
date: 2026-12-08
originalTitle: "Data and privacy"
sourceUrl: "https://docs.grok.com/grok-bot/security/data-and-privacy"
author: "未署名"
publisher: "SpaceXSI（Grok Bot 文档，docs.grok.com）"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-10
dateNote: "文档不标发布日期；日期取站点 sitemap 的 lastmod（2026-12-08）"
tags: [隐私, 安全, 记忆与上下文]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：docs.grok.com 安全文档拆分后新增的子页（站点 sitemap 的 lastmod 为 2026-12-08），承接原安全总览页中的数据保留与模型部分。直接下载站点提供的 Markdown 版本，去掉了文首的分组标签与文末的相关页面列表，相对链接补为绝对地址。原文全文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：存储表逐项列明位置与保留：对话、记忆、Bot 与例程在计算机之外的 SpaceXSI 服务器上，计算机磁盘（文件、浏览器会话）在美国的托管计算机上，Vault 在账号上、连接器令牌在 SpaceXSI 后端、Team Secrets 在仪表盘、Bot 自有秘密随该 Bot，Action Recording 在客户收集器与 SpaceXSI 内部存储（内部保留 90 天）；连接器令牌从不存放在计算机上，Bot 读不到。数据经四条路径离开 SpaceXSI：模型提供方（第一方或子处理方名单内，零数据保留，但可做滥用检查并保留被标记内容，团队模型允许列表不适用于 Grok Bot）、连接器所连服务、Bot 浏览器访问的网站、客户自运行的系统（推理钩子、OpenTelemetry Export、审计日志流，Enterprise 且需自行配置）。Privacy Mode 开启时数据不用于训练，团队设置对成员生效且成员不能改，无法核实设置时默认不训练；Privacy Mode (Legacy) 开启时 Grok Bot 不可用。传输加密为 TLS 1.2 以上、静态加密 AES-256，Enterprise 可用客户自有 AWS KMS 的组织密钥加密 Bot 名称与描述、对话内容与存储文件；计算机在美国，Enterprise 的仅美国数据驻留使推理、处理与存储也留在美国，但登录、连接器与网站、对外分享链接不在其覆盖内。保留期均默认关闭：Bot 60 至 365 天（删除前 30 天邮件通知所有者）、计算机 30 至 365 天、消息 30 至 365 天（记忆保留），Bot 与计算机的计时以真人消息重置、例程不重置；删除对照表逐项写明重置、重建、终止、删 Bot、删计算机及数据、Delete All Grok Bot Data、移除成员各删什么留什么，组织自动清理开启时移除成员 48 小时后删其全部 Grok Bot 数据，法律保全成员除外，合同结束时按 DPA 在书面指示后 30 天内删除或返还。

**保留理由**：首次把存储位置、数据外流四路径、加密与驻留例外、保留期与删除对照完整列成表，是核对数据治理承诺的主要依据。

---

数据与隐私

本页说明 Grok Bot 存储什么、数据去哪里、如何保护、保留多久，以及如何删除。安全模型见[安全总览](https://docs.grok.com/grok-bot/security)。

## Grok Bot 存储什么

| 数据 | 存放位置 | 保留多久 |
| --- | --- | --- |
| 对话（消息与附件） | SpaceXSI 的服务器，在计算机之外 | 直到被删除、直到 Bot 被删除，或直到针对消息或 Bot 的保留策略删除它们 |
| 记忆 | 随 Bot，在 SpaceXSI 的服务器上 | 直到该 Bot 被删除，或 Bot 保留策略删除它 |
| Bot 与[例程](https://docs.grok.com/grok-bot/skills-routines-and-automations#create-a-routine)（资料、技能、计划、触发器） | SpaceXSI 的服务器 | 直到该 Bot 被删除，或 Bot 保留策略删除它 |
| 计算机磁盘（文件、浏览器会话、保存的浏览器数据） | 托管的计算机，位于美国 | 直到被删除，或直到计算机保留策略删除该计算机及其文件。Bot 与聊天保留 |
| 秘密与令牌 | 分散存放。[Vault](https://docs.grok.com/grok-bot/vault) 在账号上，连接器令牌留在 SpaceXSI 后端，[Team Secrets](https://docs.grok.com/grok-bot/security/bot-computers#team-secrets) 在仪表盘上，Bot 自己的[秘密](https://docs.grok.com/grok-bot/vault#api-keys-and-other-secrets)随该 Bot | 直到该项被删除。Bot 保留策略不清除 Vault、连接器令牌或 Team Secrets |
| [操作记录（Action Recording）](https://docs.grok.com/grok-bot/security/logging-and-audit#action-recording)（Enterprise，开启之前为关闭） | 你的收集器（[OpenTelemetry Export](https://docs.grok.com/build/agents-window/enterprise/opentelemetry-export) 开启后），以及 SpaceXSI 的内部存储 | 内部存储中 90 天。在你的收集器中管理 |

连接器令牌从不存放在计算机上，所以 Bot 读不到它们。关于计算机上还有什么，见 [Bot 计算机](https://docs.grok.com/grok-bot/security/bot-computers)。

## 数据去哪里

Grok Bot 沿四条路径把数据送出 SpaceXSI 之外：

* **模型提供方（Model providers）：**每个请求发往第一方模型，或[子处理方名单](https://trust.cursor.com/subprocessors)上的提供方。零数据保留（zero data retention）遵循现有的提供方协议：提供方不保留提示词或输出，也不在其上训练。它们可能做滥用检查，并保留被标记的内容以供调查。团队的模型允许列表不适用于 Grok Bot。
* **连接器（Connectors）：**Bot 把数据发送给成员连接的服务，按这些服务自己的条款处理。
* **网站（Websites）：**Bot 的浏览器发送任务所需的内容。[**Network Controls**](https://docs.grok.com/grok-bot/security/network-and-connectivity#network-access)（网络控制）仅限 Enterprise。没有策略时，计算机可以访问公共互联网。
* **你运行的系统（Systems you run）：**在 Enterprise 上，[推理钩子](https://docs.grok.com/grok-bot/inference-hooks)、[**OpenTelemetry Export**](https://docs.grok.com/build/agents-window/enterprise/opentelemetry-export) 与[审计日志](https://docs.grok.com/grok-bot/security/logging-and-audit#audit-log)流会把数据送到你运行的系统，且只在你配置之后。

每条路径及其设置见[网络与连接](https://docs.grok.com/grok-bot/security/network-and-connectivity)。

## 训练与隐私模式

开启 **Privacy Mode（隐私模式）**时，Grok Bot 的数据不用于训练。对成员而言，适用团队的设置，成员不能更改。如果无法核实该设置，Grok Bot 就不训练。**Privacy Mode (Legacy)** 开启时，Grok Bot 无法使用。

## 加密

* **传输中与静态：**数据在传输中用 TLS 1.2 或更高版本加密，静态用 AES-256 加密。
* **客户管理的密钥（Enterprise）：**你自己 AWS KMS 账号中的组织密钥加密 Bot 名称与描述、对话内容与存储的文件。请你的客户团队来设置。

## 数据驻留

Grok Bot 计算机在美国运行。使用仅美国数据驻留（US-only data residency）时，Grok Bot 的推理、处理与存储也留在美国。它在 Enterprise 套餐上提供，由你的客户团队为每个团队开启。

即使使用仅美国数据驻留，有些数据仍可能离开美国：

* **登录：**身份验证经 SpaceXSI 的身份提供方，不论区域。
* **连接器与网站：**这些是独立的服务，各自运行在自己的区域。
* **分享链接：**在仅美国团队之外分享的链接，对收到它的人不提供覆盖。

了解关于[数据驻留](https://docs.grok.com/build/agents-window/enterprise/privacy-and-data-governance)的更多信息。

## 保留

保留策略可在仪表盘 Grok Bot 设置页面的 **Data Retention（数据保留）**下设置。每条策略默认关闭，直到管理员开启。对 Bot 与计算机，成员或队友给 Bot 发消息时，期限重新开始计时。Bot 自己启动的例程不会重新计时。每次变更与删除都记录在审计日志中。

* **Bot 保留期（Retention Period for Bots，Enterprise，60 至 365 天）：**在该期限内没有收到人类消息的 Bot 会被永久删除，连同它的对话、记忆、技能与例程。Bot 的所有者在删除前 30 天收到邮件，一条新消息会重新开始计时。
* **计算机保留期（Retention Period for Computers，Enterprise，30 至 365 天）：**成员在该期限内没有发送人类消息时，其计算机会被删除，包括它的持久存储。
* **消息保留期（Retention Period for Messages，Enterprise，30 至 365 天）：**超过该期限的 Bot 消息与附件会被删除。Bot 的记忆保留。

生产控制平面还会每天加密备份到独立的恢复设施。

## 删除

让计算机休眠不算删除。下面的删除无法撤销，管理员执行的删除会记录在审计日志中。

把成员移出团队（包括通过 [SCIM](https://docs.grok.com/grok-bot/identity-and-access)）会立即移除访问权限。它不会删除该成员的 Grok Bot 数据，除非你的组织已通过客户团队开启自动清理；在后一种情况下，把该成员移出组织会在 48 小时后删除其 Grok Bot 数据。处于法律保全（legal hold）的成员数据在其被移除时不删除。否则，请从[管理成员计算机与数据](https://docs.grok.com/grok-bot/computers)删除数据。

自动计算机清理由 **计算机保留期**（30 至 365 个闲置日）控制，它会同时删除计算机及其持久磁盘。合同结束时，数据在书面指示后 30 天内按 DPA 删除或返还。

| 操作 | 删除什么 | 保留什么 |
| --- | --- | --- |
| 成员重置自己的计算机 | 无法保存的近期变更。 | 已保存的文件与数据。这不是重建。 |
| 管理员重建计算机（Enterprise） | 成员安装的应用与软件包。登录会话可能中断。 | 持久磁盘，其中有已同步的 Bot、文件与登录。Team Setup Scripts 会重新安装它们的工具。 |
| 管理员终止计算机（Enterprise） | 计算机、正在运行的工作，以及成员安装的应用。 | 持久磁盘。成员的下一条消息会以他们的 Bot、文件与登录启动一台新计算机。访问权限不受影响。 |
| 成员删除 Bot | 该 Bot 的资料、对话、记忆、例程与附件。Team Bot 会对所有使用它的人移除。 | 成员计算机上的文件与登录，这些由其全部 Bot 共享。 |
| 管理员删除计算机及其数据（Enterprise） | 计算机及其持久磁盘，包括文件、登录与安装的应用。 | Bot、对话与聊天附件。只存在于该计算机上的文件会消失。 |
| 管理员运行 **Delete All Grok Bot Data**（Enterprise） | 该成员在每个团队上的 Bot、对话、记忆、例程、计算机、文件、已连接应用与收件箱，包括其拥有、队友在用的 Team Bot。 | 该成员的 Cursor 账号与团队身份。 |
| 管理员把成员移出组织，包括通过 SCIM | 立即移除访问权限。如果组织清理已开启，48 小时后删除其全部 Grok Bot 数据，包括其拥有的 Team Bot。 | 如果组织清理已关闭，全部 Grok Bot 数据保留到管理员删除它。处于法律保全的成员数据在移除时从不删除。 |
