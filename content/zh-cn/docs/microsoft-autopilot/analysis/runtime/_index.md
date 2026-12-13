---
title: "Microsoft Autopilot：运行环境"
linkTitle: "运行环境"
weight: 10
analyzedAt: 2026-12-13
sourcesUntil: 2026-12-10
description: >
  截至 2026-12-04 的资料，Autopilot 运行在微软托管的云环境中，每个用户一个。Ignite 专场披露了两层架构：智能体核心以 OpenClaw 运行时跑在每人一个、不存凭据的「不可信沙箱」容器里，微软运营的可信多租户服务居中管理能力、审批动作、代理数据请求。它目前不访问本地文件夹或应用，唯一的本机触点是借用户的 Edge 操作已登录站点；Windows PC 上的「电脑使用」、利用用户电脑算力的「混合智能」都还是即将推出或私有预览。云端计算机的规格仍没有文档。
---

## 概要

- Autopilot 是 Microsoft Copilot 中的常驻云端智能体，有自己的身份、记忆、远程计算机和工作区，在微软管理的云环境中运行；用户关掉应用、合上笔记本或关机后，工作照常继续。Mechanics 演示称它配有「专用算力 24×7 运行分配的任务」。
- 两层架构（2026-11-17、11-18 Ignite 专场）：核心智能体基于 OpenClaw，跑在每个 Autopilot 一个的隔离容器里，微软「在设计上就把那个运行时视为不可信」，容器里不放凭据；可信多租户服务在沙箱之外管理能力、批准操作、为每个数据请求加上凭据代理访问。
- 目前「无法访问本地文件夹或应用」，无需在设备上安装代理；唯一的本机触点是 Edge 浏览器模式，只在所有者的私人对话中操作已登录站点。12-03 的已知问题文档仍是这一口径。
- 本地执行在路线图上：Windows PC 上的「电脑使用」让 Autopilot 用自己的浏览器和身份、作为受管设备运行；「混合智能」利用用户电脑的算力；Mechanics 演示的管理设置可选「仅云端」或「也在受管设备上运行」。这些与当前用户文档的关系没有说明。
- 部署前提新增一条（11-17 入门页 12-03 更新）：租户须允许创建 OneDrive，Autopilot 的代理身份需要自己的 OneDrive。隔离执行环境 MXC 的全称在 12 月的官方文档中统一为 Microsoft Execution Containers。
- 规格、持久化、并发、超时都没有文档；「远程计算机」是否基于 Windows 365 for Agents，官方没有说明。
- 12-09 的一份用户实测显示，OpenClaw 的痕迹在产品里直接可见：Autopilot 读取 USER.md 的活动记录写的是 `~/.openclaw/workspace/USER.md`，面板新对话列出的 12 个文件包括 SOUL.md、AGENTS.md、HEARTBEAT.md 等 OpenClaw 工作区的文件名（[Autopilot 背后有什么]({{< relref "/docs/microsoft-autopilot/sources/community/2026-12-09-what-is-behind-copilot-autopilot" >}})）。同一位用户到 12-11 仍连不上 Edge（[Autopilot 浏览器打不开]({{< relref "/docs/microsoft-autopilot/sources/community/2026-12-11-copilot-autopilot-browser-access" >}})）。

## 每人一台托管的云端计算机

Ignite 当天的消息中心通告把 Autopilot 定义为「常驻的、基于云的个人智能体」，有自己的账户与身份、存储和邮箱，「以及自己的远程计算机」（[消息中心 MC1557730]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-mc1557730-autopilot-frontier" >}})）；9 月的维护模式通告已称它是「常驻云端的个人智能体」（[消息中心 MC1479273]({{< relref "/docs/microsoft-autopilot/sources/official/2026-09-25-scout-desktop-maintenance-mode" >}})）。FAQ 写明它在微软管理的云环境中运行，关闭 Copilot 应用、笔记本合上或关机都继续工作；工作区跨会话保留上下文，任务期间的临时文件完成后不保留（[Autopilot 常见问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-faq" >}})）。概述页称设备关机时仍能运行计划中的工作，前提是访问权限、审批和服务可用（[Autopilot 概述]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-overview" >}})）。管理员文档称它「作为 Microsoft Copilot 的一部分在云端运行」，管理员可在 Agents > Autopilot (Frontier) > Instances 查看组织内的实例（[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})）。

Microsoft Mechanics 演示称，创建 Autopilot 时它在 Agent 365 中作为有独立身份的智能体生成，「配有专用算力 24×7 运行分配的任务」，可访问 Teams、Outlook、OneDrive（[Autopilot 实机演示]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-20-autopilot-mechanics-demo-evo-atlas" >}})）。演示中 Autopilot 在「远程电脑」（Remote Computer）的浏览器里打开公司报销 Web 应用、填表上传收据，遇到需要说明的迷你吧消费先问用户，提交前再确认；用户可以展开步骤或关掉远程电脑视图（[Autopilot 实机演示]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-20-autopilot-mechanics-demo-evo-atlas" >}})）。应用卡把 Workspace 定义为可跨会话保留上下文的云端工作环境，独立于本地设备和交付物的发布位置；后台运行依赖 Microsoft 365 应用和所连服务的可用性，不保证不中断（[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})）。

创建流程：在 Copilot 的 Home 中选名称和外观，审阅建议的起始例程，随后自动预配，需要 10 到 30 分钟，就绪时发邮件和 Teams 通知（[Autopilot 入门]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-get-started" >}})）。每个启用的用户只能有一个（[Autopilot 要求]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-requirements" >}})）；Ignite 问答中 Shahine 称「其实没有上限」，限一人一个是因为产品形态设计为个人助理（[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})）。设置标签页可看到它的名称、外观、记忆和「计算机」（[Autopilot 入门]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-get-started" >}})）。

智能体的工作区落在 Microsoft 365 里：它有自己的 Exchange 邮箱和 OneDrive（[内部推广 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-19-autopilot-personal-agent-era-inside-track" >}})、[许可指南]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-copilot-credits-guide-autopilot-pricing" >}})）。入门页 2026-12-03 更新时在前提中新增「代理身份需要启用 OneDrive 创建」，已知问题文档也写明 SharePoint 中限制 OneDrive 个人站点创建的设置会让整个组织的设置无法完成（[Autopilot 入门]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-get-started" >}})、[文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}})）。

## 两层架构：不可信沙箱与可信服务

11-17 的 Ignite 专场「让 Autopilot 把后续工作跟进到底」与 11-18 的安全专场用同一张架构图说明 Autopilot 的组成（[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})、[Ignite 专场：信任 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-18-trusting-autopilot-at-scale" >}})）：

| 层 | 内容 |
| --- | --- |
| 界面 | Teams、Outlook、Copilot 应用；安全专场另举 Word 评论串中 Autopilot 回复讨论的例子 |
| 可信多租户服务 | 微软运营；管理智能体的全部能力、批准它的操作，并「通过添加凭据来代理每一个对你的数据的请求」 |
| 不可信沙箱 | 核心智能体在此运行，「我们这里恰好用的是 OpenClaw」；每个 Autopilot 一个隔离容器，「从不把凭据放进那个容器本身」 |

官方的说法是「即使沙箱有一天被攻破，里面也没有凭据可偷」（[Ignite 专场：信任 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-18-trusting-autopilot-at-scale" >}})）。安全专场的 Eric Sachs 把运行时环境比作员工需要的企业受管设备（[Ignite 专场：信任 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-18-trusting-autopilot-at-scale" >}})）。审批与凭据的安全含义见[安全]({{< relref "/docs/microsoft-autopilot/analysis/security" >}})。

这也修正了旧页的一处判断：2026-11-28 时 Learn 文档不再提 OpenClaw，本页据此写过「11 月的 Autopilot 文档不再提 OpenClaw」；Ignite 两场专场则由产品团队当面说明核心运行时是 OpenClaw。社区方面，empowering.cloud 的 Tom Arbuthnot 在 9-27 的文章中已引述 Nadella 对 Alex Heath 说它运行在「强化版 OpenClaw」之上（[新 Copilot 详解]({{< relref "/docs/microsoft-autopilot/sources/community/2026-09-27-new-copilot-explained-empowering-cloud" >}})）；dSebastien 11-04 指出当时只有 OpenClaw 博客说 Autopilot 运行在 OpenClaw 上（[dSebastien]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-04-dsebastien-microsoft-autopilot" >}})）。

## 不碰本机，只借 Edge

应用卡、要求页、FAQ、Edge 页都写明 Autopilot 无法访问用户设备上的本地文件夹或应用（[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})、[Autopilot 要求]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-requirements" >}})、[Autopilot 常见问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-faq" >}})、[Edge 浏览器]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-edge" >}})）；2026-12-03 新发的已知问题文档仍把这一点列为当前限制，并称 Edge 中的浏览器使用在预览期间逐步推出（[文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}})）。要求页称使用 Autopilot 无需在设备上单独安装代理，并提醒「不要把早期桌面预览的说明当作云端体验的设置要求」（[Autopilot 要求]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-requirements" >}})）。

十月新功能汇总另称 Autopilot 能「跨用户的本地文件和它自己的远程计算机运行」（[Copilot 十月新功能]({{< relref "/docs/microsoft-autopilot/sources/official/2026-10-30-whats-new-copilot-october-2026" >}})），与 11-17 之后的文档不一致；该页为第 5 版（11-13 修改），资料没有说明这一句是否是旧口径。

Edge 模式（[Edge 浏览器]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-edge" >}})）：

| 项目 | 说明 |
| --- | --- |
| 前提 | 组织启用；Edge 已打开、以工作账户登录并连接 Autopilot；逐步推出 |
| 范围 | 只限所有者的私人对话（Copilot 或一对一 Teams 聊天）；只在对话涉及的标签页内操作，看不到其他标签页 |
| 不用浏览器 | 例程、共享对话（[Autopilot 常见问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-faq" >}}) 同说） |
| 数据 | 密码和 cookie 留在 Edge；读到的页面内容送云端模型处理 |
| 须批准的步骤 | 更改账户、结账付款、输入银行卡、永久删除、向外部站点提交个人信息（见[安全]({{< relref "/docs/microsoft-autopilot/analysis/security" >}})） |

Ignite 专场的差旅演示用的就是这种方式：Autopilot 在用户已登录的 Edge 里、后台的另一个标签页中订票，以用户身份登录、遵循用户同样的策略（[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})）。Shahine 称浏览器使用「实际上昨天已向我们内部基于团队的 Autopilot 推出」，理由是「不是所有网站都有对智能体友好的 API」（[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})）。

## 本地执行：路线图上的三件事

Ignite 专场列出的「即将推出」包括「本地与云端电脑及浏览器使用」（[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})）：

| 项目 | 官方说法 | 状态 |
| --- | --- | --- |
| 电脑使用 | Autopilot 在 Windows PC 上用自己的浏览器和自己的身份运行，作为受管设备经 Intune 管理；Shahine 比作「去买一个 Windows 365 许可证」分配给它的 Entra 身份 | 即将推出 |
| 混合智能（hybrid intelligence） | 「让 Autopilot 可以利用你电脑上的计算资源」 | 同一段列出「私有预览」，原文所指略含混 |
| 云端或受管设备会话 | Mechanics 演示的管理端设置：智能体会话「仅在云端，还是在你的受管设备上本地运行」，另有云端/受管设备会话的用量报表 | 演示中出现，Learn 文档没有 |

来源：[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})、[Autopilot 实机演示]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-20-autopilot-mechanics-demo-evo-atlas" >}})。2026-11-28 时「受管设备本地运行」只有 Redmondmag 的报道（[Redmondmag]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-20-redmondmag-autopilot-rollout" >}})），现在 Mechanics 演示页给出了一手出处。9 月的维护模式通告已预告方向：微软「正在努力将本地与浏览器能力带到 Autopilot」，预计在 Frontier Public 阶段与 Scout 桌面应用有一段重叠期（[消息中心 MC1479273]({{< relref "/docs/microsoft-autopilot/sources/official/2026-09-25-scout-desktop-maintenance-mode" >}})）。

隔离执行环境 MXC 是要求页列出的必需安全能力（需 Intune Plan 1 或 Microsoft 365 E3）（[Autopilot 要求]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-requirements" >}})）。名称有过变化：要求页和 11 月版 Credits Guide 写「Microsoft local (MXC)」「Microsoft local containers」，Resources for Agents 12-01 更新与 12 月版 Credits Guide 改称「Microsoft Execution Containers（MXC）」，标为「隔离运行时环境」（[智能体资源]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-m365-resources-for-agents" >}})、[许可指南]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-copilot-credits-guide-autopilot-pricing" >}})）。新闻手册和 Copilot 博客把 MXC 描述为隔离设备上本地智能体的机制（[Ignite 新闻手册]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-ignite-2026-book-of-news" >}})、[Copilot 博客 Ignite 2026]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-copilot-at-ignite-2026" >}})）；OpenClaw 博客列出的微软上游贡献中有基于 MXC 的沙箱后端（[OpenClaw 贡献说明]({{< relref "/docs/microsoft-autopilot/sources/community/2026-09-25-openclaw-autopilot-contributions" >}})、[dSebastien]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-04-dsebastien-microsoft-autopilot" >}})）。

推断：「不可信沙箱」容器、Windows PC 上的受管设备会话、MXC 三者可能是同一套隔离思路在云端和本机的两种落点；资料没有把 MXC 与云端容器直接对应，不能据此认定。用户文档与已知问题文档一致写「无法访问本地文件夹或应用」，说明本机执行在 12-03 时尚未面向 Frontier 客户开放。

## Scout 桌面应用进入维护模式

消息中心 MC1479273（2026-09-25）宣布，Scout 桌面应用（Windows/macOS）自 9 月 30 日起进入维护模式，「不再向该应用添加新功能」，现有用户可继续使用（[消息中心 MC1479273]({{< relref "/docs/microsoft-autopilot/sources/official/2026-09-25-scout-desktop-maintenance-mode" >}})）。Kesslernity 11-18 的部署指南称桌面版仍可下载（Windows 11+、macOS 12+，安装需本地管理员权限，10-19 发布的下载页给出构建号为 0.23.578 与 0.23.788），有本地文件系统、shell、Playwright 浏览器自动化、MCP 与子智能体，指南的多数内容讲的是桌面版而非云端 Autopilot；作者还发现预发布 Intune 模板里仍有内部名 Clawpilot（[Scout 企业部署治理]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-18-microsoft-scout-enterprise-deployment-governance" >}})）。dSebastien 认为更名时发生了架构变更，桌面应用是否保留「没有文档说明」（[dSebastien]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-04-dsebastien-microsoft-autopilot" >}})）。

## 底层基础设施没有说明

新闻手册宣布 Copilot Managed Runtime 正式可用，托管 Copilot Code、Cowork、Copilot Studio 中创建的应用，列举对象中没有 Autopilot；Windows 365 for Agents 将在 Frontier 支持持久云 PC，用于「始终在线的个人智能体」，同样没有点名 Autopilot（[Ignite 新闻手册]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-ignite-2026-book-of-news" >}})）。WindowsForum 的综述据此称「远程计算机」可能由 Windows 365 for Agents 实现，但「应视为可能而非已确认」（[向 Frontier 推出]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-17-autopilot-frontier-rollout-windowsforum" >}})）。管理员与记忆文档的导出排障提到脚本会临时修改 hosts 文件中的 `cowork.local.microsoft.com` 条目（[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})、[Autopilot 记忆]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-memory" >}})）。Credits Guide 把「运行时」列为计费构成之一，定义为「运行智能体并使其持续跨任务工作的托管云编排，包括长时间运行的工作」，Cowork 同样列此项（[许可指南]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-copilot-credits-guide-autopilot-pricing" >}})）。

推断：`cowork.local` 域名和 Credits Guide 中与 Cowork 相同的「运行时」口径，提示 Autopilot 与 Cowork 可能共用部分底层服务；Shahine 把电脑使用比作给代理身份分一个 Windows 365 许可证，说明 Windows 365 for Agents 至少与本机侧的路线有关。云端「远程计算机」本身是什么，资料仍没有说明。

存储文件名 `lobster.repo` 沿用了原型 Lobster 的名字（[Autopilot 记忆]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-memory" >}})）；Shahine 在专场中称 Lobster 最初是他业余时间用一台旧笔记本搭起来的，团队内部把 Autopilot 当作员工，给它身份、资源和「一台笔记本电脑」（[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})）。

## 用户实测：工作区里是 OpenClaw 的文件

Mark Smith 在新西兰租户的实测（12-09）给出了运行环境的直接痕迹：Autopilot 读取用户资料文件时，活动记录显示「Read ~/.openclaw/workspace/USER.md」，作者写「That is the OpenClaw folder, by name, inside Microsoft Copilot.」（[Autopilot 背后有什么]({{< relref "/docs/microsoft-autopilot/sources/community/2026-12-09-what-is-behind-copilot-autopilot" >}})）。在右侧面板新开的对话里，Ray 列出可访问的 12 个文件：SOUL.md、AGENTS.md、USER.md、IDENTITY.md、MEMORY.md、TOOLS.md、HEARTBEAT.md、一份入职简报、人员索引、两份每日笔记，以及垃圾箱里一个旧的设置文件（同上）。作者也说明，他还不能断言微软加载这些文件的方式与 OpenClaw 相同（同上）。每日笔记的日期比创建日早一天，作者猜测 Ray 的日记按协调世界时记日期（同上）。

浏览器一侧，同一位作者 12-08、12-11 两次让 Autopilot 用 Edge 打开网页，都回答没有 Edge 连接，而同一个 Edge 窗口里的 Cowork 能用；他还转述，按微软文档，浏览器只在为该对话打开的标签页里工作，读到的页面内容会送往云端模型，密码和 cookie 留在 Edge，例程不使用浏览器（[Autopilot 浏览器打不开]({{< relref "/docs/microsoft-autopilot/sources/community/2026-12-11-copilot-autopilot-browser-access" >}})，详见[实际效果与可靠性](../reliability/)）。

推断：官方文档在 Ignite 之后不再提 OpenClaw，但工作区路径与文件结构保留了 OpenClaw 的约定，与 Ignite 专场所说的核心智能体基于 OpenClaw 一致。

## 资料缺口

- 云端计算机与沙箱容器的规格、持久化、休眠与回收、并发上限、超时；「远程计算机」是否基于 Windows 365 for Agents 或 Managed Runtime。
- 电脑使用、混合智能、受管设备会话的上线时间与开放范围；MXC 与云端沙箱容器的对应关系。
- Scout 桌面应用的停用时间表（维护模式通告称「将提供更多信息」）。
- 十月汇总「跨本地文件运行」一句的来历。

## 主要资料

- 官方：[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})、[Ignite 专场：信任 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-18-trusting-autopilot-at-scale" >}})（两层架构、浏览器使用、本地执行路线）；[Autopilot 实机演示]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-20-autopilot-mechanics-demo-evo-atlas" >}})（专用算力、远程电脑演示、受管设备会话设置）；[消息中心 MC1557730]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-mc1557730-autopilot-frontier" >}})、[Autopilot 常见问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-faq" >}})、[Autopilot 概述]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-overview" >}})、[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})、[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})（云端计算机与工作区）；[Autopilot 要求]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-requirements" >}})、[文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}})（无需安装、不访问本地、当前限制）；[Autopilot 入门]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-get-started" >}})（创建、预配、OneDrive 前提）；[智能体资源]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-m365-resources-for-agents" >}})、[许可指南]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-copilot-credits-guide-autopilot-pricing" >}})（MXC 更名、运行时计费口径）；[Edge 浏览器]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-edge" >}})（浏览器模式）；[消息中心 MC1479273]({{< relref "/docs/microsoft-autopilot/sources/official/2026-09-25-scout-desktop-maintenance-mode" >}})（Scout 桌面维护模式）；[内部推广 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-19-autopilot-personal-agent-era-inside-track" >}})；[Copilot 十月新功能]({{< relref "/docs/microsoft-autopilot/sources/official/2026-10-30-whats-new-copilot-october-2026" >}})；[Ignite 新闻手册]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-ignite-2026-book-of-news" >}})、[Copilot 博客 Ignite 2026]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-copilot-at-ignite-2026" >}})；[Autopilot 记忆]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-memory" >}})。
- 媒体：[Redmondmag]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-20-redmondmag-autopilot-rollout" >}})。
- 社区：[OpenClaw 贡献说明]({{< relref "/docs/microsoft-autopilot/sources/community/2026-09-25-openclaw-autopilot-contributions" >}})、[新 Copilot 详解]({{< relref "/docs/microsoft-autopilot/sources/community/2026-09-27-new-copilot-explained-empowering-cloud" >}})、[dSebastien]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-04-dsebastien-microsoft-autopilot" >}})（OpenClaw 基础）；[向 Frontier 推出]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-17-autopilot-frontier-rollout-windowsforum" >}})（远程计算机与 Windows 365 for Agents）；[Scout 企业部署治理]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-18-microsoft-scout-enterprise-deployment-governance" >}})（桌面版现状）；[Autopilot 背后有什么]({{< relref "/docs/microsoft-autopilot/sources/community/2026-12-09-what-is-behind-copilot-autopilot" >}})（OpenClaw 工作区路径与 12 个文件）、[Autopilot 浏览器打不开]({{< relref "/docs/microsoft-autopilot/sources/community/2026-12-11-copilot-autopilot-browser-access" >}})（Edge 连不上）。
