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
translation: 待翻译
collectedAt: 2026-12-10
dateNote: "文档不标发布日期；日期取站点 sitemap 的 lastmod（2026-12-08）"
tags: [安全, 持续执行, 运行环境]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：docs.grok.com 安全文档拆分后新增的子页（站点 sitemap 的 lastmod 为 2026-12-08），承接原安全总览页中的审批与 Auto-review 部分。直接下载站点提供的 Markdown 版本，去掉了文首的分组标签与文末的相关页面列表，相对链接补为绝对地址。原文全文存于本目录的 original.md，网站上不显示，待翻译。

**内容摘要**：审批线由四层共同决定：团队设置先决定 Bot 能做什么，Auto-review 检查每个高风险动作并放行、转交成员或拦截，规则调整 Auto-review 在何处停下，最后由成员决定需要批准的动作；文中提醒 Auto-review 是模型判断，应与网络策略、连接器策略、推理钩子等不依赖模型的设置配合。Auto-review 是独立的第二模型，事前检查 shell 命令、连接器调用、计算机使用、例程变更、启动 Cloud Agents 与子智能体，不看记忆写入和多数设置变更；默认开启、成员可关，Enterprise 可用 Enforce Auto-review 强制开启。批准有 Allow once、Always allow（存为由模型套用到相似动作的规则）、Deny（Bot 在成员再发消息前不再重试）三种；Ask first 与 Allow automatically 规则冲突时前者胜，团队规则仅在强制 Auto-review 时生效，个人规则不能覆盖团队规则。Team Bot 在 Slack 频道、讨论串与群聊中无人能批准，未强制 Auto-review 时在这些场合不经 Auto-review 运行；例程无人值守，靠 Auto-review 检查，且没有团队级例程列表。本地执行默认每条命令都问并显示确切命令，管理员可用 Execution on Local Computer 封顶（默认 Always allow，即交成员自选）；文末表格列出 Cloud Agents、Allow Sudo、Agent Email、Page sharing、Template sharing、Team Rules 等能力开关的默认值及用户组覆盖的宽严规则。

**保留理由**：这是审批与 Auto-review 首次单独成页，写清了 Team Bot 在群聊中无人批准、例程无团队级列表、团队规则只在强制开启时生效等总览页没有的细节，是判断无人值守运行边界的主要依据。
