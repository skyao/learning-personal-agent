---
title: "文档（docs.grok.com）：Bot 计算机"
linkTitle: "docs：Bot 计算机"
date: 2026-12-10
originalTitle: "Bot computers"
sourceUrl: "https://docs.grok.com/grok-bot/security/bot-computers"
author: "未署名"
publisher: "SpaceXSI（Grok Bot 文档，docs.grok.com）"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-10
dateNote: "文档不标发布日期；日期取站点 sitemap 的 lastmod（2026-12-10）"
tags: [运行环境, 安全, 设备]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：docs.grok.com 安全文档拆分后新增的子页（站点 sitemap 的 lastmod 为 2026-12-10）。直接下载站点提供的 Markdown 版本，去掉了文首的分组标签与文末的相关页面列表，相对链接补为绝对地址。原文全文存于本目录的 original.md，网站上不显示，待翻译。

**内容摘要**：每位成员的全部 Bot 共用一台 SpaceXSI 云端的 Firecracker microVM（Debian 系 Linux，位于美国），镜像由 SpaceXSI 构建维护，不能自带镜像或在自有环境运行。系统镜像带最新操作系统安全更新、至多每天发布一次，发布前扫描，含已知在野利用漏洞则阻断发布；空闲计算机自动迁到最新镜像，工作区与主目录文件、浏览器登录保留，自行安装的应用与软件包被移除。计算机不纳入 MDM、默认不跑设备信任代理，要求受管设备的登录规则会在其浏览器中失败，也没有内置 EDR 数据流，Enterprise 可用 Team Setup Scripts 自行安装工具。脚本在 Debian 13 上运行：Allow Sudo 开启（默认）时以非 root 计算机用户加免密 sudo 运行，关闭时直接以 root 运行而 Bot 无 sudo；启动时与约每天一次刷新时执行，单脚本超时 30 分钟，失败不阻断计算机、下轮重试。Team Secrets 加密存储、保存后仪表盘不再显示，只在脚本运行环境中存在，每团队至多 100 个、单值至多 32 KB、合计至多 96 KB；Setup files 至多 20 个、每个至多 256 MB，脚本经一小时有效的下载链接与 SHA256 取用；另可添加 PEM 格式的受信 CA 证书，存量计算机重启后生效。

**保留理由**：集中写明镜像更新节奏与漏洞阻断、sudo 关闭时脚本改以 root 运行、Team Secrets 与 Setup files 的具体限额，是评估云端计算机可控程度与供应链风险的直接材料。
