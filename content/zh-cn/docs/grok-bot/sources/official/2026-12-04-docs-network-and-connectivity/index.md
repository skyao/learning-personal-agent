---
title: "文档（docs.grok.com）：网络与连接"
linkTitle: "docs：网络与连接"
date: 2026-12-04
originalTitle: "Network and connectivity"
sourceUrl: "https://docs.grok.com/grok-bot/security/network-and-connectivity"
author: "未署名"
publisher: "SpaceXSI（Grok Bot 文档，docs.grok.com）"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-10
dateNote: "文档不标发布日期；日期取站点 sitemap 的 lastmod（2026-12-04）"
tags: [安全, 连接器, 运行环境]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：docs.grok.com 安全文档拆分后新增的子页，站点 sitemap 的 lastmod 为 2026-12-04，早于本轮窗口，属此前轮次漏网，本轮补收。直接下载站点提供的 Markdown 版本，去掉了文首的分组标签与文末的相关页面列表，相对链接补为绝对地址。原文全文存于本目录的 original.md，网站上不显示，待翻译。

**内容摘要**：网络访问模式、Apply to MCP servers、Local Egress Routing 与私有系统访问均为 Enterprise 专有，Teams 固定 Allow All Network Access 且不可改；默认计算机可达任何站点，Enterprise 可选 Allow All Sites Except These、Defaults + Team Allowlist、Team Allowlist Only，允许列表中域名与 IP 段条数不限、URL 路径条目至多 64 条。屏蔽模式只收主机名（不收协议、端口、路径与 IP 地址），含子域，团队与各组名单合计至多 50 个，覆盖 shell、浏览器、WebFetch 与连接器（含经桌面路由时），但只是按主机名尽力匹配、不是安全边界：裸 IP 可绕过，WebSearch 结果不过滤，且有站点被屏蔽期间 WebFetch 只读纯 HTML、不执行 JavaScript。组策略替代团队策略、成员属多组时取最严，锁定开关可覆盖全部组策略；策略变更在休眠计算机唤醒时生效，运行中的计算机须 Restart all VMs 才立即应用，Cloud Agents 遵循其自身的网络设置。连接器由 SpaceXSI 服务器调用、不经计算机网络，默认不受计算机允许列表约束，Enterprise 开启 Apply to MCP servers（默认关、仅允许列表模式出现）后每个连接器访问的主机都须在名单内，文中逐表列出 GitHub、X、Gmail、Google 各服务、Microsoft 365、Stripe Link、Tailscale、QuickBooks、Workday、WhatsApp Business、Zoho 等内置连接器需放行的主机。连接器策略沿用团队既有策略，可按连接器限为全部工具、只读工具或指定工具，成员各自添加、管理员不能代推，屏蔽连接器不屏蔽该服务网站。计算机与连接器经静态 IP 段出网，Enterprise 可经客户团队申请专用出口 IP；经成员桌面路由、Local Egress Routing 三种模式、私有系统接入（Tailscale 或 Cloudflare Tunnel，客户端由客户自运）与数据外流的其他路径及各自开关在文末汇总。

**保留理由**：内置连接器需放行的主机全表、屏蔽模式的 50 个上限与绕过方式、策略变更对运行中计算机的生效时机，都是部署网络控制时可直接对照的材料。
