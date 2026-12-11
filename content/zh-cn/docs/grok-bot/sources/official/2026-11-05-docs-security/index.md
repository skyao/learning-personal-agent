---
title: "文档（docs.grok.com）：安全总览"
linkTitle: "文档：安全总览"
date: 2026-11-05
originalTitle: "Security overview"
sourceUrl: "https://docs.x.ai/grok-bot/security"
altUrls: ["https://cursor.com/docs/grok-bot/security", "https://docs.grok.com/grok-bot/security"]
author: "未署名"
publisher: "SpaceXSI（Grok Bot 文档，docs.grok.com）"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-10
updatedAt: 2026-12-10
dateNote: "文档不标日期，取收集日期；2026-11-28 发现原文更新：网络策略增为四种模式，新增 Allow All Sites Except These（至多 50 个站点）；应用聊天中 Bot 可见 Vault 已存卡的号码和安全码；Shared Bot 改称 Team Bot；2026-12-10 发现原文更新：页面改题 Security overview 并大幅精简为总览，原网络、审批、日志、数据等细节拆至 security/ 下六个子页（本轮另收）；新增安全模型简述、四条信任边界、共同责任与 FAQ（原 security-faq 并入此处，旧地址 308 跳转至本页 #faq）；专用出口 IP 写明可经客户团队申请"
tags: [安全, 隐私, 运行环境, 模型]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：2026-11 起 cursor.com 的 Grok Bot 文档地址 308 跳转到 docs.x.ai 的同名页，2026-11-28 起改按 docs.x.ai 的 Markdown 版本存档，去掉了文首的分组标签和文末的相关页面列表。以下为首次收录时的说明：Grok Bot 的产品文档与帮助页由 Cursor 托管（Cursor 于 2026-08-14 并入 SpaceXSI）。直接下载；去掉了文末的相关页面列表与反馈按钮；折叠式 FAQ 的问题文字原在按钮中，抽取时已保留。原文全文存于本目录的 original.md，网站上不显示，待翻译。2026-12-10 发现原文更新，已按 docs.grok.com 的 Markdown 版本覆盖原文存档，删去旧译文，待重新翻译。

**内容摘要**：页面改题 Security overview，成为安全文档的总览：安全模型简述为每位成员一台隔离的云端计算机、Bot 除邮箱外无自有账号而继承用户授予的连接器与登录（模型不见密码与令牌）、不依赖大模型的硬限制（隔离、网络规则、连接器策略、推理钩子）加 Auto-review 与批准、管理员控制、Enterprise 的审计与 Action Recording、计算机与数据在美国。运作方式按四条信任边界说明：用户设备、SpaceXSI 服务器（运行智能体、调用连接器、存对话与令牌）、Bot 的 microVM 计算机、外部服务（零数据保留的模型提供方、允许的连接器、网络策略内的网站）；例程由 SpaceXSI 服务器按计划或事件运行，空闲计算机休眠、下次工具调用唤醒。各节概述隔离（每用户一台 Firecracker microVM，Slack 与群聊中的 Team Bot 共用一台，智能体框架在计算机之外运行，不支持本地部署与自带镜像）、身份与访问（连接器令牌不达 Bot 与其计算机，Vault、1Password 与 Secure Form 按引用填入，Team Bot 例外可让队友够到其本无权用的连接器）、行动与批准、网络与数据外流（默认可达任何目的地，Enterprise 用 Network Controls 限于允许列表，专用 IP 可经客户团队申请）、数据与隐私、可见性与审计，并新增 SpaceXSI、管理员、用户三方共同责任。合规一节称 Trust Center 为准绳，Grok Bot 有 SOC 2 Type 1 报告并在 ISO/IEC 27001 与 ISO/IEC 42001 范围内。文末 FAQ 并入原 security-faq 的问题：Bot 能否超出用户权限、屏蔽连接器后能否经浏览器到达、能否限制模型、能否本地部署、自有安全工具检查、提示注入、数据如何删除。

**保留理由**：这是安全文档的总览与入口，新增的安全模型简述、信任边界与共同责任是理解整套控制的框架；细节已拆至六个子页，本页与子页配合才完整。
