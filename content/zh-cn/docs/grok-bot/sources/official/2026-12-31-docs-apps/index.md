---
title: "文档（docs.grok.com）：Apps"
linkTitle: "docs：Apps"
date: 2026-12-31
originalTitle: "Apps"
sourceUrl: "https://docs.grok.com/grok-bot/apps"
author: "未署名"
publisher: "SpaceXSI（Grok Bot 文档，docs.grok.com）"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-31
tags: [功能更新, 运行环境, 安全]
products: [grok-bot]
dateNote: "文档不标发布日期；date 取 sitemap.xml 中该页的 lastmod（2026-12-31），为本轮新发现的页面"
---

{{< source-info >}}

**收录说明**：直接下载站点提供的 Markdown 版本，去掉了文首的分组标签。已翻译。

**内容摘要**：Grok Bot 可构建并托管可运行的 web 应用（如 dashboard、portal），实际由 Grok Build 的 Cloud Agent 构建，托管、数据库、auth 与 secrets 由 Grok Build 处理，可从新 Origin 仓库或既有 GitHub 仓库部署。分享分邀请、团队、公开三档，公开分享 Teams 默认开、Enterprise 默认关；私有与团队应用在登录墙后，可用 Grok Build API key（x-cursor-app-token 头）供 Bot、脚本与 CI 访问。发布前有四项常开检查（拦截文件内 secrets、凭证文件、.env、source map）外加 AI 安全审查，管理员可关 Apps、禁公开应用、设 60 至 365 天保留期（Enterprise）。可用范围为所有带 Cloud Agents 权限的付费套餐。

**保留理由**：库中尚无此页，是 Bot 从「做页面」扩展到「委托建并托管应用」的官方机制说明。

---

应用（Apps）

Grok Bot 可以为你构建并托管一个可用的 web 应用，例如仪表盘（dashboard）、门户（portal）或微站点（microsite）。Grok Bot 里的应用由 Grok Build 中的云智能体（Cloud Agent）构建：你在聊天里描述你想要什么，你的 Bot 把构建工作交给 Grok Build 的一个云智能体，由 Grok Build 处理托管、数据库、认证（auth）和秘密（secret）。

## 开始使用

要明确说出你想让 Bot 构建一个应用。你的 Bot 会把工作交给 Grok Build 中的一个云智能体，它可以从一个新的 Origin 仓库从零开始，也可以从现有的 GitHub 仓库部署一个应用。

示例提示词：

* "Build an app that shows our weekly signups as a dashboard, with a chart and a
  table I can filter by plan."
* "Build an internal app where my team can submit bug reports and track their
  status."
* "Build a microsite for our product launch with a sign-up form that collects
  emails."
* "Deploy this repo as an app."

当云智能体准备好了应用，你会看到一个托盘，可以在其中预览应用并发布它。发布时，你挑选应用的 URL（之后可以更改），Grok Build 会运行确定性安全检查和智能体化安全检查。如果所有检查都通过，你会得到一个可访问的链接。如果没有通过，它会列出应用部署前需要修复的问题。要求修复这些问题，然后再次发布。在你选择发布之前，不会有任何东西上线。

## 工作方式

因为 Grok Bot 把应用构建交给 Grok Build 中的云智能体，所以每个应用都运行在 Grok Build 的托管与安全基础设施上：

* 托管运行在 Grok Build 为你的团队创建的专用账户中，在个人套餐上则是为你自己创建的账户。每个托管账户与其他团队和用户的账户相互隔离。
* 数据库的置备（provisioning）是自动的。如果应用需要数据库，Grok Build 会为它置备一个 Postgres 数据库。
* 认证把私有应用和团队应用保护在 Grok Build 登录之后，因此只有你分享给的人才能打开它们。个人套餐上的用户可以不登录就公开分享应用。
* 秘密让你的应用使用你自己的资源或连接其他系统，例如数据仓库。系统会提示你输入应用需要的秘密，而智能体永远看不到这些值。多数情况下由团队管理员在[应用仪表盘（Apps dashboard）](https://grok.com/dashboard/shared-resources/apps/security/secrets)中创建团队秘密。如果你有权创建个人秘密，也可以添加自己的。

你可以带入自己的资源和集成。在构建应用时，或在[应用仪表盘](https://grok.com/dashboard/shared-resources/apps/security/secrets)中，为它们配置秘密和密钥。

要给一个已发布的应用提供你已保存的某个秘密，在应用仪表盘中打开该应用的 **秘密（Secrets）** 部分，然后点击 **添加秘密（Add secret）**。带该秘密的新部署会立即开始。如果该秘密仅限于其他应用使用，**扩大范围并添加（Widen and add）** 也会让这个应用获得它的访问权限。

## 分享

| 可见性 | 谁可以打开 |
| :--------- | :-------------- |
| 你邀请的人 | 只有你或特定的团队成员和群组，且已登录 Grok Build |
| 团队 | 你和你的整个团队，且已登录 Grok Build |
| 公开 | 任何拿到链接的人 |

公开分享在 Teams 上默认开启，在 Enterprise 上默认关闭。团队管理员可以在[应用仪表盘](https://grok.com/dashboard/shared-resources/apps)中开启或关闭它。

要更改谁能打开一个应用，在应用仪表盘中该应用页面上使用 **访问权限（Access）** 部分。在 **谁可以访问（Who can access）** 下选择一种可见性，然后点击 **添加人员或群组（Add people or groups）**，给每个人或群组一个角色：

| 角色 | 他们能做什么 |
| :--- | :--------------- |
| 查看者（Viewer） | 在应用为私有时打开它 |
| 编辑者（Editor） | 打开应用，并从他们自己的智能体重新发布它 |

编辑者可以更改应用的代码，包括使用你的秘密和 API key 的代码，并把改动发布到应用的地址。只添加你愿意让其持有这些密钥的人。只有所有者可以更改应用的设置。编辑者只以只读方式看到应用的仪表盘页面，带一个「与你共享（Shared with you）」横幅，且看不到应用的操作、秘密或访问设置。

## 供 Grok Bot 和脚本使用的 API key

私有应用和团队应用位于登录之后，自动化工具无法通过。Grok Build 的 API key 让 Grok Bot、脚本、CI 任务和其他工具能像已登录的用户那样使用应用。

### 工作方式

* 个人 API key 打开其所有者能打开的应用。
* 团队 API key 只打开它被授予访问权限的团队应用。
* 公开应用对任一 key 都开放，就像对普通访客一样。

不被允许进入的 key 会被当作没有任何访问权限的用户，因此调用方会收到登录重定向。

### 用 HTTP 头使用

在每一个请求的 `x-cursor-app-token` 头中发送这个 key：

```bash
curl -H "x-cursor-app-token: $CURSOR_API_KEY" https://<your-app-url>
```

这个 key 只能作为头使用。没有查询参数，也没有 cookie，所以你的工具必须在每个请求上设置该头。

用 key 发出的请求会被标记为自动化，并标识该 key，永不标识某个人。在[应用仪表盘](https://grok.com/dashboard/shared-resources/apps/security/api-keys)中查看与各应用关联的所有 API key。

## 安全与控制

[应用仪表盘](https://grok.com/dashboard/shared-resources/apps)列出你创建的应用以及分享给你的应用。团队管理员可以看到团队里的每个应用和秘密，并可以取消发布任何应用。

每次发布前都会运行四项检查。它们始终开启，即使安全审查关闭时也是如此：

* 写在应用文件里的秘密会被拦下。如果某个文件含有 API key 或访问令牌，发布就会停止。
* 凭证文件会被拦下。如果某次发布包含私钥、服务账户密钥或带认证令牌的文件，发布就会停止。
* `.env` 文件永不发布，会从发布内容中排除。
* 源映射（source map）永不发布，因此访客无法读到原始源代码。

在这些之上，AI 安全审查会读取应用的文件，在应用上线前拦截严重问题。团队管理员可以在[应用仪表盘](https://grok.com/dashboard/shared-resources/apps)中向审查提示词添加自己的指令。自定义指令可以增加规则，但不能移除内置检查。

团队管理员还可以：

* 为团队开启或关闭应用（Apps）。参见[关闭应用发布](https://docs.grok.com/build/agents-window/cloud-agent/apps#turn-off-app-publishing)。
* 允许或禁止公开应用。禁止会把现有的公开应用移回团队可见性。
* 允许或禁止 API key 打开应用。
* 批准被审查拦截的发布，恶意代码、硬编码秘密或暴露的凭证除外。
* 在 Enterprise 套餐上，在 **数据保留（Data retention）** 下设置 60 到 365 天的应用保留期（retention period）。在那段时间内没有任何活动的应用会被取消发布，且所有者会在 30 天前收到邮件。被取消发布的应用，其秘密和数据库无法恢复。

对这些设置的更改会记录在团队的审计日志中。

## 可用范围

应用（Apps）在所有可访问 Grok Build 中云智能体的付费套餐上可用。团队管理员控制 Bot 能否委托给云智能体，见[团队与企业](https://docs.grok.com/grok-bot/teams-and-enterprises)。

SpaceXSI 只提供供你使用的技术和工具，不作任何陈述或保证，也不对你的应用负责，包括你的提示词和任何输出。发布一个应用不构成 SpaceXSI 的认可。如果某个子域名、关联账户或已发布的应用违反这些条款、管辖你账户的条款或[可接受使用政策](https://cursor.com/acceptable-use-policy)，或出于业务、财务或法律原因，可能会被撤销、终止、移除或暂停。你还同意，托管独立于 SpaceXSI 的服务、不属于其服务的一部分，并按「现状」和「可用时」提供。

## 最佳实践

* 当你需要一个有自己的 URL、数据库或自定义后端的在线 web 工具时，才要求一个应用。报告、仪表盘或追踪器请用[页面（Pages）](https://docs.grok.com/grok-bot/pages)，它们留在你 Bot 的 Library 中。
* 把凭证保存在应用仪表盘中，而不是粘贴到聊天或应用文件里。
* 只分享给需要该应用的最小群体，并且只把编辑者角色授予你愿意让其持有应用秘密的人。

## 相关页面

* [页面](https://docs.grok.com/grok-bot/pages)：Bot 构建并在其 Library 中持续更新的报告、仪表盘和追踪器。

* [团队与企业](https://docs.grok.com/grok-bot/teams-and-enterprises)：Grok Bot 的管理员控制，包括云智能体委托。

* [安全](https://docs.grok.com/grok-bot/security)：Grok Bot 如何保护你的数据、计算机和已连接的工具。
