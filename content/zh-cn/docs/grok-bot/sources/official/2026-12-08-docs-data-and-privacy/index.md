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
translation: 待翻译
collectedAt: 2026-12-10
dateNote: "文档不标发布日期；日期取站点 sitemap 的 lastmod（2026-12-08）"
tags: [隐私, 安全, 记忆与上下文]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：docs.grok.com 安全文档拆分后新增的子页（站点 sitemap 的 lastmod 为 2026-12-08），承接原安全总览页中的数据保留与模型部分。直接下载站点提供的 Markdown 版本，去掉了文首的分组标签与文末的相关页面列表，相对链接补为绝对地址。原文全文存于本目录的 original.md，网站上不显示，待翻译。

**内容摘要**：存储表逐项列明位置与保留：对话、记忆、Bot 与例程在计算机之外的 SpaceXSI 服务器上，计算机磁盘（文件、浏览器会话）在美国的托管计算机上，Vault 在账号上、连接器令牌在 SpaceXSI 后端、Team Secrets 在仪表盘、Bot 自有秘密随该 Bot，Action Recording 在客户收集器与 SpaceXSI 内部存储（内部保留 90 天）；连接器令牌从不存放在计算机上，Bot 读不到。数据经四条路径离开 SpaceXSI：模型提供方（第一方或子处理方名单内，零数据保留，但可做滥用检查并保留被标记内容，团队模型允许列表不适用于 Grok Bot）、连接器所连服务、Bot 浏览器访问的网站、客户自运行的系统（推理钩子、OpenTelemetry Export、审计日志流，Enterprise 且需自行配置）。Privacy Mode 开启时数据不用于训练，团队设置对成员生效且成员不能改，无法核实设置时默认不训练；Privacy Mode (Legacy) 开启时 Grok Bot 不可用。传输加密为 TLS 1.2 以上、静态加密 AES-256，Enterprise 可用客户自有 AWS KMS 的组织密钥加密 Bot 名称与描述、对话内容与存储文件；计算机在美国，Enterprise 的仅美国数据驻留使推理、处理与存储也留在美国，但登录、连接器与网站、对外分享链接不在其覆盖内。保留期均默认关闭：Bot 60 至 365 天（删除前 30 天邮件通知所有者）、计算机 30 至 365 天、消息 30 至 365 天（记忆保留），Bot 与计算机的计时以真人消息重置、例程不重置；删除对照表逐项写明重置、重建、终止、删 Bot、删计算机及数据、Delete All Grok Bot Data、移除成员各删什么留什么，组织自动清理开启时移除成员 48 小时后删其全部 Grok Bot 数据，法律保全成员除外，合同结束时按 DPA 在书面指示后 30 天内删除或返还。

**保留理由**：首次把存储位置、数据外流四路径、加密与驻留例外、保留期与删除对照完整列成表，是核对数据治理承诺的主要依据。
