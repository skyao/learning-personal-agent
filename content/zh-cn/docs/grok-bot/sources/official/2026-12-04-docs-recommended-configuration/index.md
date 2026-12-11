---
title: "文档（docs.grok.com）：推荐配置"
linkTitle: "docs：推荐配置"
date: 2026-12-04
originalTitle: "Recommended configuration"
sourceUrl: "https://docs.grok.com/grok-bot/security/recommended-configuration"
author: "未署名"
publisher: "SpaceXSI（Grok Bot 文档，docs.grok.com）"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-10
dateNote: "文档不标发布日期；日期取站点 sitemap 的 lastmod（2026-12-04）"
tags: [安全, 隐私, 概念与演进]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：docs.grok.com 安全文档拆分后新增的子页，站点 sitemap 的 lastmod 为 2026-12-04，早于本轮窗口，属此前轮次漏网，本轮补收。直接下载站点提供的 Markdown 版本，去掉了文首的分组标签与文末的相关页面列表，相对链接补为绝对地址。原文全文存于本目录的 original.md，网站上不显示，待翻译。

**内容摘要**：面向安全敏感团队的上线清单，按顺序十步：先备网络与登录（TLS 检查网关放行 *.cursor.sh、*.cursorvm.com 与 *.*.cursorvm.com 并免检，移出 Privacy Mode (Legacy)，强制 SSO，身份提供方加设备感知策略，SCIM 供删），再以小范围试点组开始（Enterprise 默认关闭、按组开启；Teams 全员开启且不能关，Privacy Mode (Legacy) 与旧按请求计费套餐除外）。连接器只放行已评审的、加远程 MCP 允许列表、只查不改的设为只读；网络设 Team Allowlist Only（浏览广泛时 Defaults + Team Allowlist），加连接器主机后开启 Apply to MCP servers，锁定全部组策略，并从非管理员账号验证名单外站点确实失败，称允许列表是最强的单项防外流控制，因为不依赖模型判断。Enterprise 强制 Auto-review 并加 Ask first 规则（对外发邮件、经连接器分享或改权限、部署或改生产系统、接受条款或合同、经连接器删记录），Allow automatically 规则保持窄，组级解除强制须有书面理由并对 grok_bot_group_settings 告警；本地执行设 Never allow，Local Egress Routing 设 Always off。关掉不用的能力：Allow Sudo（变更须重建计算机才生效，用 Restart all VMs）、Cloud Agents、Agent Email，Template sharing 设 Team only 或 Off，Page sharing 设 Specific teammates 或关；逐个审查 Team Bot 的 Access 与 Auto-add 列及其连接器与秘密。监控上把审计日志流到 SIEM、开启 Action Recording 并经 OpenTelemetry Export 送出、决定是否导出对话内容、推理钩子先 Shadow 再转 Allow 或 Block、设建议告警；保留期设 Bot 60 至 365 天、计算机 30 至 365 天、消息 30 至 365 天，均默认关闭。文末以提示注入的三要素（私有数据访问、攻击者控制的内容、外送通道）解释各步如何封堵外送通道，并区分不依赖模型的硬限制与行动前审查，说明只能降低不能消除风险。

**保留理由**：官方给出的完整上线顺序与每步的验证动作（非管理员账号实测、批准卡实测、审计日志核对）集中在一页，是对照检查部署是否合规的清单。
