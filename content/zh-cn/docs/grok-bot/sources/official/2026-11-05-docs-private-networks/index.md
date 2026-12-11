---
title: "文档：连接私有网络"
linkTitle: "文档：私有网络"
date: 2026-11-05
originalTitle: "Connect to private networks"
sourceUrl: "https://docs.grok.com/grok-bot/private-networks"
altUrls: ["https://docs.x.ai/grok-bot/private-networks", "https://cursor.com/docs/grok-bot/private-networks"]
author: "未署名"
publisher: "SpaceXSI（Grok Bot 文档，docs.grok.com）"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-10
updatedAt: 2026-12-10
dateNote: "文档不标日期，取收集日期；2026-11-28 发现原文更新：Enterprise 管理员对本地出口路由的控制由「关闭 Allow Local Egress Routing」改为 Always on / Always off 两种锁定，Always off 时用户组设置仍可为该组成员放行；2026-11-30 发现原文更新：新增「Connect Tailscale」整节，公司 tailnet 一次接通、各成员以自有 Tailscale 身份接入、每人每 tailnet 一个 Grok Bot 设备、custom node attribute grokbot、MagicDNS 全名访问及 Bot computers can reach 开关，明确为推荐的私有网络接入方式；网络策略、常见问题等处配合改写；2026-12-10 发现原文更新：Team Setup Scripts 身份改写，Allow Sudo 开时以非 root 用户加免密 sudo 运行、关时直接以 root 运行（Bot 无 sudo），脚本可执行特权命令；专用出口 IP 改为 Enterprise 可经 SpaceXSI 客户团队开通（此前为不提供）；Cursor 改称 Grok Build，链接改指 security 子页"
tags: [运行环境, 安全]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：2026-11 起 cursor.com 的 Grok Bot 文档地址 308 跳转到 docs.x.ai 的同名页，docs.x.ai 现又 301 跳转到 docs.grok.com；2026-11-30 更新时改按 docs.grok.com 的 Markdown 版本存档，去掉了文首的分组标签和文末的相关页面列表。以下为首次收录时的说明：Grok Bot 的产品文档与帮助页由 Cursor 托管（Cursor 于 2026-08-14 并入 SpaceXSI）。直接下载；去掉了文末的相关页面列表与反馈按钮；折叠式 FAQ 的问题文字原在按钮中，抽取时已保留。原文全文存于本目录的 original.md，网站上不显示，待翻译。2026-12-10 发现原文更新，已按 docs.grok.com 的 Markdown 版本覆盖原文存档，删去旧译文，待重新翻译。

**内容摘要**：Grok Bot 计算机运行在云端，通过共享的静态出口 IP 访问互联网，Enterprise 可经 SpaceXSI 客户团队开通专用出口 IP。需要访问私有网络时现以连接公司 tailnet 的 Tailscale 为推荐方式：团队管理员在仪表盘一次接通公司 tailnet，各成员以自有 Tailscale 身份接入，每人每 tailnet 一个 Grok Bot 设备（设备名以 `grokbot-team-` 开头、带 custom node attribute `custom:grokbot`），管理员另须打开 **Bot computers can reach** 开关，Bot 计算机才能以 MagicDNS 全名访问 tailnet 主机；tailnet 须使用支持自定义节点属性的 Tailscale 套餐并放行 Grok Bot 的 Tailscale 应用。另外两种办法是把单个成员的流量经其桌面转出，使目标站点看到该设备的 IP（私有或 VPN 地址的站点仍默认被阻止），Enterprise 管理员可把这项锁为 Always on 或 Always off，Always off 时用户组设置仍可为该组成员放行；或者用 Team Setup Scripts 在每台团队计算机上安装组织自己的网络客户端。后者仅限 Enterprise，脚本在 Allow Sudo 开启时以非 root 计算机用户加免密 sudo 运行、关闭时直接以 root 运行（Bot 无 sudo），计算机启动时和大约每天一次刷新时执行，单个脚本超时 30 分钟，凭据应存为 Team Secret 而不是写进脚本；文中以 Tailscale 客户端（经内部出口节点）和 Cloudflare Tunnel 作为两种已验证的配置，Tailscale 客户端做法现仅建议在希望客户端装在每台计算机上时使用。网络策略是单独一层，仍然适用；仅允许列表下 Connect Tailscale 的计算机只能以网页流量访问 tailnet 主机，不能走 SSH、数据库等 TCP 服务。Grok Build 不安装、运营或监控这些网络客户端，也没有脚本结果的整体视图。

**保留理由**：说明托管计算机怎样接入企业内网、哪些由 Grok Build 负责哪些由客户自己负责，对评估私有部署场景的限制有用。
