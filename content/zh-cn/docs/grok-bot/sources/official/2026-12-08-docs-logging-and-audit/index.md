---
title: "文档（docs.grok.com）：日志与审计"
linkTitle: "docs：日志与审计"
date: 2026-12-08
originalTitle: "Logging and audit"
sourceUrl: "https://docs.grok.com/grok-bot/security/logging-and-audit"
author: "未署名"
publisher: "SpaceXSI（Grok Bot 文档，docs.grok.com）"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-10
dateNote: "文档不标发布日期；日期取站点 sitemap 的 lastmod（2026-12-08）"
tags: [安全, 隐私, 持续执行]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：docs.grok.com 安全文档拆分后新增的子页（站点 sitemap 的 lastmod 为 2026-12-08），承接原安全总览页中的日志审计部分。直接下载站点提供的 Markdown 版本，去掉了文首的分组标签与文末的相关页面列表，相对链接补为绝对地址。原文全文存于本目录的 original.md，网站上不显示，待翻译。

**内容摘要**：两份记录分工明确：审计日志记人做的变更（设置、访问、Bot、例程、连接器、计算机），对所有团队始终开启，但只有 Enterprise 能在仪表盘、CSV 导出或 SIEM 中读取，不含提示词、Bot 输出与凭证；Action Recording 记 Bot 的动作（工具调用、批准、命令、页面访问、发出的消息），默认关闭、Enterprise 开启，经 OpenTelemetry Export 送到客户收集器，SpaceXSI 内部另存 90 天，不含工具参数与结果、文件路径、消息正文与凭证。审计事件按访问与设置、连接器与账号、Bot 与例程、计算机、推理钩子、语音通话与保留逐表列出事件名与触发条件；Bot 在所有者回合中行动时 actor 显示为 Bot: 加所有者邮箱，无 actor 时显示 System，流式导出到 SIEM 需联系 hi@cursor.com。Action Recording 事件逐项列明（工具结果与裁决、MCP 调用、shell 命令、浏览器导航与下载、计算机使用会话、文件传输、消息投递、例程运行、护栏、委派、语音通话、技能激活），只带元数据：shell 命令文本经秘密清洗、上限 8 KiB，浏览器 URL 保留协议、主机、路径与页面标题，去掉查询串、片段与凭证，路径中的令牌打码。每个事件标注来源可信度：server 为 SpaceXSI 服务器观察、Bot 无法遗漏，client 为运行时自报、被篡改的计算机可遗漏或伪造，属尽力而为；事件可用 conversation、turn、tool_call、decision 四个 ID 关联，同一回合按 sequence 而非时间戳排序。Enterprise 还可另行导出对话内容（成员与 Bot 消息各上限 32 KiB、托管 MCP 工具输入输出每侧上限 8 KiB，均经秘密清洗，默认关闭，Privacy Mode (Legacy) 团队不能开启），文末给出九条建议告警，如网络控制放宽、组级强制解除、推理钩子未检查、批量删除与拒绝激增。

**保留理由**：事件名全表、server 与 client 两种来源的可信度区分、关联 ID 与建议告警都是总览页没有的，是评估可观测性与取证能力的直接材料。
