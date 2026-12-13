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
translation: 已翻译
collectedAt: 2026-12-10
dateNote: "文档不标发布日期；日期取站点 sitemap 的 lastmod（2026-12-10）"
tags: [运行环境, 安全, 设备]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：docs.grok.com 安全文档拆分后新增的子页（站点 sitemap 的 lastmod 为 2026-12-10）。直接下载站点提供的 Markdown 版本，去掉了文首的分组标签与文末的相关页面列表，相对链接补为绝对地址。原文全文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：每位成员的全部 Bot 共用一台 SpaceXSI 云端的 Firecracker microVM（Debian 系 Linux，位于美国），镜像由 SpaceXSI 构建维护，不能自带镜像或在自有环境运行。系统镜像带最新操作系统安全更新、至多每天发布一次，发布前扫描，含已知在野利用漏洞则阻断发布；空闲计算机自动迁到最新镜像，工作区与主目录文件、浏览器登录保留，自行安装的应用与软件包被移除。计算机不纳入 MDM、默认不跑设备信任代理，要求受管设备的登录规则会在其浏览器中失败，也没有内置 EDR 数据流，Enterprise 可用 Team Setup Scripts 自行安装工具。脚本在 Debian 13 上运行：Allow Sudo 开启（默认）时以非 root 计算机用户加免密 sudo 运行，关闭时直接以 root 运行而 Bot 无 sudo；启动时与约每天一次刷新时执行，单脚本超时 30 分钟，失败不阻断计算机、下轮重试。Team Secrets 加密存储、保存后仪表盘不再显示，只在脚本运行环境中存在，每团队至多 100 个、单值至多 32 KB、合计至多 96 KB；Setup files 至多 20 个、每个至多 256 MB，脚本经一小时有效的下载链接与 SHA256 取用；另可添加 PEM 格式的受信 CA 证书，存量计算机重启后生效。

**保留理由**：集中写明镜像更新节奏与漏洞阻断、sudo 关闭时脚本改以 root 运行、Team Secrets 与 Setup files 的具体限额，是评估云端计算机可控程度与供应链风险的直接材料。

---

Bot 计算机

每位成员的 Bot 都在部署到 SpaceXSI 云的一台计算机上工作。这些计算机由 SpaceXSI 构建并运行，你可以向它们添加自己的工具、文件与证书。本页说明一台计算机上运行什么、你可以改什么，以及变更如何推出。隔离如何嵌入整体安全模型，见[安全总览](https://docs.grok.com/grok-bot/security)。

## 计算机上运行什么

* **每位成员一台计算机：**一台运行 Debian 系 Linux 的 Firecracker microVM，位于美国。成员的全体 Bot 共用它，包括浏览器会话与文件。
* **SpaceXSI 的镜像：**镜像由 SpaceXSI 构建和维护。你不能自带镜像，也不能在自己的环境中运行计算机。
* **安全更新：**SpaceXSI 用当前的操作系统安全更新重建计算机的系统镜像，至多每天发布一次。每个镜像在发布前都会扫描，如果含有已知在野利用的漏洞，发布会被阻断。空闲的计算机自动迁移到最新镜像，你也可以随时从设置中更新。工作区与主目录中的文件以及浏览器登录会保留；安装的应用与软件包会被移除。
* **持久磁盘：**文件、浏览器会话与保存的登录持久保存在加密磁盘上。计算机被重建或终止时，成员自己安装的应用会被移除，而你的脚本安装的东西会回来。
* **不是受管设备：**计算机不加入 MDM，默认也不运行设备信任代理，所以要求受管设备的登录规则会在计算机的浏览器中失败。在 Enterprise 套餐上，你可以用 Team Setup Script 安装 Okta Verify；见[设置 Okta Verify 与 FastPass](https://docs.grok.com/grok-bot/okta-fastpass)。其他 Okta 与 Entra ID 设置见[配置身份与访问](https://docs.grok.com/grok-bot/identity-and-access)。
* **没有内置 EDR 数据流：**SpaceXSI 监控计算机的健康与滥用情况，这种监控不含客户数据。在 Enterprise 套餐上，管理员可以用 [**Team Setup Scripts**](#team-setup-scripts)（团队安装脚本）安装自己的工具。

## 你可以改什么

这些设置在仪表盘的 Grok Bot 设置页面上。成员不能更改它们。

| 设置 | 作用 |
| --- | --- |
| [**Team Setup Scripts**](#team-setup-scripts)（团队安装脚本） | 在每位成员的计算机上运行你的安装脚本（Enterprise） |
| [**Team Secrets**](#team-secrets)（团队秘密） | 存储脚本读取的值，例如许可证密钥（Enterprise） |
| [**Setup files**](#setup-files)（安装文件） | 存储脚本下载的安装器与归档（Enterprise） |
| [**Trusted CA certificates**](#trusted-ca-certificates)（受信 CA 证书） | 让计算机信任你的内部服务（Enterprise） |
| [**Allow Sudo on Bot Computers**](#root-access)（允许在 Bot 计算机上使用 Sudo） | 决定 Bot 与成员是否可以用 root 运行命令（Enterprise） |

## 团队安装脚本

**Team Setup Scripts** 在每位成员的计算机上安装同一套工具，例如安全代理、网络客户端或密码管理器。

* Setup Scripts（安装脚本）与 Check Scripts（检查脚本）在基于 Debian 13 的 Linux 上以非 root 的计算机用户运行，并在 **Allow Sudo on Bot Computers** 开启（默认）时免密使用 `sudo`；它关闭时，脚本直接以 `root` 运行。
* 它们在计算机启动时运行，之后大约每天刷新一次。
* 检查脚本可以在已经装好的计算机上跳过安装。
* 每个脚本有 30 分钟超时。脚本失败不会阻断计算机，并会在下次刷新时再次运行。

SpaceXSI 不运营也不监控你的脚本安装了什么，仪表盘也不显示全机群的生产运行输出（只有开启 **Test setup scripts（测试安装脚本）**时的临时测试输出）。在全量推出之前先在 1 或 2 台计算机上测试。脚本留在计算机上的任何东西，该成员运行的每个 Bot 都能访问到。

## 团队秘密

**Team Secrets** 存放脚本需要的值，例如许可证密钥、认证密钥或服务令牌，这样值就不必写在脚本里。脚本把它们作为环境变量读取。

* 值加密存储，保存之后仪表盘不再显示它们。
* 值只在脚本运行期间存在于脚本的环境中。如果脚本把它写到磁盘，该成员运行的每个 Bot 都能访问到。
* 脚本输出在记录之前会检查是否含秘密值，匹配到的会被打码。
* 只有当计算机的安装来自一个团队时，它才会获得秘密。计算机应用了多个团队的设置时，该成员一个也拿不到。
* 每个团队最多存储 100 个秘密，单个值最大 32 KB，总计最大 96 KB。

**Team Secrets** 从不直接到达 Bot，并且与成员添加到 Bot 的秘密是分开的。

## 安装文件

安装文件存放脚本需要的安装器与归档，这样脚本不必从互联网下载它们。每个团队最多上传 20 个文件，每个最大 256 MB。每次上传都是一个新版本，文件静态加密。

脚本读取 `SETUP_FILE_<NAME>_URL`（一个有效一小时的下载链接）与 `SETUP_FILE_<NAME>_SHA256`，在安装前校验文件。

## 受信 CA 证书

如果 Bot 使用由你自己的证书颁发机构签名的内部服务，请以 PEM 格式添加你的 CA 证书。新计算机会信任它们，已有计算机在重启后获得变更。

## Root 访问

**Allow Sudo on Bot Computers** 决定 Bot 以及使用该计算机的成员是否可以用 root 运行命令。它默认开启。开启时，Bot、成员与 **Team Setup Scripts** 以非 root 的计算机用户运行，可免密使用 `sudo`。关闭它会移除 Bot 与成员的 `sudo`，同时 **Team Setup Scripts**（以及 Check Scripts）直接以 `root` 运行，这样你可以安装自己的工具，而 Bot 无法更改系统设置。除非 Bot 需要 root，否则关闭它。计算机在重启后获得变更。

## 推出变更

新计算机在启动时运行你的脚本，运行中的计算机在每日刷新时获得脚本变更。要立即应用变更，请从 Grok Bot 页面的 **Manage Member Computers and Data（管理成员计算机与数据）**重建计算机。重建保留每位成员的 Bot、文件与登录，但计算机内部的登录可能需要重新进行。了解关于[管理 Grok Bot 计算机](https://docs.grok.com/grok-bot/computers)的更多信息。
