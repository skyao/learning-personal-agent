---
title: "Microsoft Autopilot 资料分析和总结"
linkTitle: "分析总结"
weight: 20
analyzedAt: 2026-12-13
sourcesUntil: 2026-12-12
description: >
  Microsoft Autopilot 是微软 Microsoft Copilot 中的常驻云端个人智能体，前身是 2026-06-02 发布的 Microsoft Scout，2026-09-25 更名，2026-11-17 起在 Frontier 向美国部分客户分阶段推出（公开预览日期 11-30），仍限美国、没有 GA 日期；每个 Autopilot 每月固定 100 Copilot Credits、其余按量计费（0.01 美元/credit）。分析覆盖到 2026-12-12 收集的资料，其中包括 12-08 至 12-11 第一份微软以外的用户实测。
---

## 概要

- Autopilot 运行在微软托管的云环境中，每人一个，关机后继续工作。Ignite 专场披露了两层架构：智能体本体跑在每个 Autopilot 一个、不存凭据的「不可信」隔离容器里（OpenClaw 运行时），由微软的可信服务居中管理能力、审批和数据请求；它仍无法访问本地文件夹或应用，只借 Edge 操作已登录站点，Windows PC 上的「电脑使用」尚未推出（[运行环境]({{< relref "/docs/microsoft-autopilot/analysis/runtime" >}})）。
- 它有自己的名称、邮箱、日历和 Entra Agent ID，显示为所有者的直属下级；一对一私聊中可用所有者的身份，自主工作或与他人往来时只用自己的身份。官方演示同事在群聊、频道中 @提及它，但 12-03 已知问题文档称这些场景「尚未完全支持」（[交互渠道]({{< relref "/docs/microsoft-autopilot/analysis/channels" >}})）。
- 审批靠自动审查，官方名为 CrossCheck：微软称早期逐项审批时用户 99% 都点同意、约四分之一过期无人答复导致工作停下，于是改由第二个模型把操作与请求比对，付款等高风险步骤始终要人批准。Learn 文档称本版本没有审查设置，Mechanics 演示却展示了管理员的自动批准开关（[安全]({{< relref "/docs/microsoft-autopilot/analysis/security" >}})）。
- 模型仍是 OpenAI 的 GPT-6.1 Sol，管理员关掉 OpenAI 时改用 Azure OpenAI 的 GPT-5.6 Sol，用户不能选（[模型]({{< relref "/docs/microsoft-autopilot/analysis/models" >}})）。记忆分三类，存在用户 OneDrive 的 lobster.repo，不能关闭；12-03 起入门页把「允许创建 OneDrive」列为前提（[记忆与上下文]({{< relref "/docs/microsoft-autopilot/analysis/memory" >}})、[隐私]({{< relref "/docs/microsoft-autopilot/analysis/privacy" >}})）。
- 后台工作在文档里仍是例程；Ignite 演示了持续数天到数月的「目标」（Goals），专场称即将推出。每次检查都消耗额度，额度用完静默停止，已知问题文档确认「目前不会为此显示消息」（[持续执行]({{< relref "/docs/microsoft-autopilot/analysis/continuous-execution" >}})）。
- 价格已部分公布：Copilot Credits 许可指南与智能体资源服务说明写明每个 Autopilot 每月固定 100 Copilot Credits、全部活动另按量计费，按量单价 0.01 美元/credit；11 月版的月用量估算（轻度 5,000–10,000 到重度 40,000+）在 12 月版中删去，最终打包仍称 GA 前公布（[开放与价格]({{< relref "/docs/microsoft-autopilot/analysis/access-pricing" >}})）。
- 规模只有 Ignite 口头给出的内部数字：Scout 桌面版曾约 5 万周活，数千名微软员工在用 Autopilot；独立实测仍没有，新资料的使用经验都来自微软内部（[商业与规模]({{< relref "/docs/microsoft-autopilot/analysis/business" >}})、[实际效果与可靠性]({{< relref "/docs/microsoft-autopilot/analysis/reliability" >}})）。
- 第一份微软以外的实测（Mark Smith，新西兰租户，12-08 至 12-11）：设置与入职顺利，记忆能跨对话读写，工作区里能看到 OpenClaw 的路径和文件；浏览器到 12-11 仍连不上，同一个问题在两个对话里答案不同；管理员在 All agents 与 Purview 里都找不到它（[实际效果与可靠性](reliability/)、[运行环境](runtime/)、[安全](security/)）。
## 定位

官方称 Autopilot 是「常驻的、基于云的个人智能体」，替用户分担工作、让工作持续推进而无需指挥每一步（[消息中心 MC1557730]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-mc1557730-autopilot-frontier" >}})、[Copilot 十月新功能]({{< relref "/docs/microsoft-autopilot/sources/official/2026-10-30-whats-new-copilot-october-2026" >}})）。新闻手册称它是「微软首个面向个人生产力的企业级长时运行智能体」，与 Home、Code、Managed Runtime 等并列为「新的 Copilot」（[Ignite 新闻手册]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-ignite-2026-book-of-news" >}})）。产品页称它处理跨数天、数周的目标、决策和承诺，「带给你决策，而不是通知」（[Autopilot 产品页]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-autopilot-product-page" >}})）。

与微软其他 Copilot 体验的分工：Chat 用于提问，Cowork 处理委托的多步任务，Code 构建软件，Autopilot 专注持久工作和跟进；Office 与 Code 的能力不自动成为 Autopilot 的功能（[Autopilot 常见问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-faq" >}})）。Redmondmag 的说法是 Cowork 完成单个多步任务，Autopilot 管理没有明确终点的持续职责（[Redmondmag]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-20-redmondmag-autopilot-rollout" >}})）。应用卡强调 Teams 的 @Copilot 不是 Autopilot（[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})）。

起源是 CVP Omar Shahine 用开源 OpenClaw 搭的个人助手 Lobster；Build 发布时 Nadella 称 Autopilots 是「企业级的 Claws」（[GeekWire 05-04]({{< relref "/docs/microsoft-autopilot/sources/media/2026-05-04-geekwire-openclaw-team-personal-assistant" >}})、[OpenClaw 进入企业]({{< relref "/docs/microsoft-autopilot/sources/official/2026-06-02-openclaw-goes-enterprise-scout" >}})、[TechRadar]({{< relref "/docs/microsoft-autopilot/sources/media/2026-06-03-techradar-scout-first-autopilot" >}})）。11 月的文档不再提 OpenClaw，但存储文件名 lobster.repo 沿用了原型的名字（[Autopilot 记忆]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-memory" >}})）。

与其他跟踪产品相比：The Neuron 把它看作微软对 Muse、Dots、Grok Bot、Claude Duet 的回应，优势在于离工作近（[The Neuron 11-17]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-17-neuron-ignite-autopilot-today" >}})）；UC Today 认为 Ignite 上各家智能体都进了 Teams，只有 Autopilot 有独立的目录身份和具名管理者（[UC Today]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}})）；iThome 把它归为「企业数字同事」（[iThome 五大主动型 Agent 比较]({{< relref "/docs/industry/sources/media/2026-10-02-ithome-five-proactive-agents" >}})）。dSebastien 指出 dots、Muse、Grok Bot、Gemini、Claude Duet 都先面向个人销售，Autopilot 住在 Microsoft 365 里、只面向企业（[dSebastien]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-04-dsebastien-microsoft-autopilot" >}})）。

Ignite 前后的定位说法：纳德拉在主题演讲中称 Copilot 是「工作的新操作系统」，Office 应用搬进 Copilot（[Ars Technica 11-18]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-18-copilot-new-os-for-work" >}})）；Shahine 在专场中把 Autopilot 比作有身份、有资源、「姑且说还有一台笔记本电脑」的同事（[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})）；安全专场把它比作「员工雇来的供应商」（[Ignite 专场：信任 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-18-trusting-autopilot-at-scale" >}})）。Inside Track 称微软内部按受控人群分阶段推广（[内部推广 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-19-autopilot-personal-agent-era-inside-track" >}})）。12 月的资料没有改变运行环境、计费方式和面向对象：仍是企业租户中的云端智能体、Copilot 许可证加 Copilot Credits，变化在于价格数字的部分公布和功能路线图的披露。

## 时间线

| 日期 | 事件 | 资料 |
| --- | --- | --- |
| 2026-02-26 | Omar Shahine 向 Microsoft AI Accelerator 小组演示基于 OpenClaw 的个人助手 Lobster | [GeekWire 05-04]({{< relref "/docs/microsoft-autopilot/sources/media/2026-05-04-geekwire-openclaw-team-personal-assistant" >}}) |
| 2026-04 | 据 Shahine，Autopilot 项目立项，七个月从零做起 | [Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}}) |
| 2026-05-01 | 内部每天超过 3,000 名用户测试 ClawPilot（一周前 100） | [GeekWire 05-04]({{< relref "/docs/microsoft-autopilot/sources/media/2026-05-04-geekwire-openclaw-team-personal-assistant" >}}) |
| 2026-06-02 | Build 发布 Microsoft Scout，称首个 Autopilot；以桌面应用的实验版向 Frontier 组织提供 | [Scout 发布稿]({{< relref "/docs/microsoft-autopilot/sources/official/2026-06-02-introducing-microsoft-scout" >}})、[消息中心 MC1332811]({{< relref "/docs/microsoft-autopilot/sources/official/2026-06-02-mc1332811-introducing-scout" >}})、[Build 直播]({{< relref "/docs/microsoft-autopilot/sources/official/2026-06-02-build-live-scout" >}}) |
| 2026-09-25 | 更名 Autopilot，新 Copilot 分为 Home、Code、Autopilot；Autopilot 按 Copilot Credits 用量计费，需 Microsoft 365 Copilot 许可证 | [新版 Copilot 与 Autopilot 发布]({{< relref "/docs/microsoft-autopilot/sources/official/2026-09-25-new-copilot-home-code-autopilot" >}})、[Copilot 定价模式演进]({{< relref "/docs/microsoft-autopilot/sources/official/2026-09-25-copilot-pricing-model-evolution" >}})、[消息中心 MC1479277]({{< relref "/docs/microsoft-autopilot/sources/official/2026-09-25-mc1479277-new-copilot-autopilot" >}}) |
| 2026-09-30 | MC1479273：Autopilot 扩大私有预览，Scout 桌面应用进入维护模式、不再加新功能 | [消息中心 MC1479273]({{< relref "/docs/microsoft-autopilot/sources/official/2026-09-25-scout-desktop-maintenance-mode" >}}) |
| 2026-09-25 | OpenClaw 博客称 Autopilot 以 OpenClaw 为基础，列出微软的上游贡献 | [OpenClaw 贡献说明]({{< relref "/docs/microsoft-autopilot/sources/community/2026-09-25-openclaw-autopilot-contributions" >}}) |
| 2026-10-30 | 十月新功能汇总：Autopilot 11 月向 Frontier 推出 | [Copilot 十月新功能]({{< relref "/docs/microsoft-autopilot/sources/official/2026-10-30-whats-new-copilot-october-2026" >}}) |
| 2026-11-09 | MC1546354：UBB 入口 2027 年 1 月底起对 Copilot 许可证用户默认可见 | [消息中心 MC1546354]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-09-mc1546354-ubb-discoverability" >}}) |
| 2026-11-17 | Ignite：以云端形态在 Frontier 分阶段推出，初期限美国部分客户，无 GA 日期；Autopilot Learn 文档集首次出现 | [消息中心 MC1557730]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-mc1557730-autopilot-frontier" >}})、[Ignite 新闻手册]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-ignite-2026-book-of-news" >}})、[Copilot 博客 Ignite 2026]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-copilot-at-ignite-2026" >}})、[Autopilot 要求]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-requirements" >}}) |
| 2026-11-20 | 「自定义 Autopilot」文档（技能与插件） | [自定义 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-20-autopilot-plugins" >}}) |
| 2026-11-24 | 审批、FAQ、概述、使用文档更新 | [Autopilot 审查操作]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-approval" >}})、[Autopilot 常见问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-faq" >}}) |
| 2026-11-17 | Ignite 专场 BRK202：披露 CrossCheck、沙箱加可信服务架构、Goals 等路线图 | [Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}}) |
| 2026-11-18 | 安全专场 BRK212：Autopilot 将在相当长时间内处于有限预览 | [Ignite 专场：信任 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-18-trusting-autopilot-at-scale" >}}) |
| 2026-11-19 | Inside Track：微软内部推广经验 | [内部推广 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-19-autopilot-personal-agent-era-inside-track" >}}) |
| 2026-11-20 | Microsoft Mechanics 实机演示 | [Autopilot 实机演示]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-20-autopilot-mechanics-demo-evo-atlas" >}}) |
| 2026-11-28 | 产品页：最终定价与打包方案在 GA 前公布；Copilot Credits 许可指南 11 月版给出每智能体每月 100 credits 与月用量估算 | [Autopilot 产品页]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-autopilot-product-page" >}})、[许可指南]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-copilot-credits-guide-autopilot-pricing" >}}) |
| 2026-11-30 | 智能体资源服务说明（12-01 更新）所列 Autopilot 公开预览日期，原为 11-24 | [智能体资源]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-m365-resources-for-agents" >}}) |
| 2026-12-01 | 许可指南 12 月版：删去月用量估算，MXC 改称 Microsoft Execution Containers | [许可指南]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-copilot-credits-guide-autopilot-pricing" >}}) |
| 2026-12-03 | 已知问题与限制文档发布；入门页新增 OneDrive 前提 | [文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}})、[Autopilot 入门]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-get-started" >}}) |
| 2026-12-08 | 新西兰一位 MVP 的租户用上 Autopilot，12-08 至 12-11 写了三篇实测 | [认识 Ray：上手记]({{< relref "/docs/microsoft-autopilot/sources/community/2026-12-08-set-up-copilot-autopilot-meet-ray" >}})、[Autopilot 背后有什么]({{< relref "/docs/microsoft-autopilot/sources/community/2026-12-09-what-is-behind-copilot-autopilot" >}})、[Autopilot 浏览器打不开]({{< relref "/docs/microsoft-autopilot/sources/community/2026-12-11-copilot-autopilot-browser-access" >}}) |
| 2026-12-12 | 已知问题页更新：管理员账号须加入 Frontier 才能在支出策略里看到 Autopilot | [文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}}) |

## 整体架构

Autopilot 是 Microsoft Copilot 里的云端智能体，每个启用的用户一个。它在微软管理的云环境中有自己的远程计算机和工作区：智能体本体跑在不存凭据的隔离容器里，微软的可信服务代为管理能力、审批和数据请求（[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})）；不碰用户设备上的文件和应用，只在所有者的私人对话中借 Edge 浏览器操作已登录站点。数据来自用户已有权限内的 Microsoft 365（Teams、Outlook、OneDrive、SharePoint，经 Work IQ / Microsoft IQ），首次设置时熟悉过去 30 天的内容；扩展靠技能和 IT 批准的插件。用户在 Copilot 应用里配置，日常经 Teams 私聊和邮件往来，同事可在群聊、频道中 @提及它。工作由用户的请求和例程（按时间表或事件）触发，每个有后果的操作先由第二个模型审查，不符才在 Teams 中出审批卡。模型是 OpenAI 的 GPT-6.1 Sol；记忆与会话存在用户 OneDrive 的 lobster.repo。身份是独立的 Entra Agent ID，配具名管理者，由 Agent 365 治理；用量按 Copilot Credits 计费（每月固定 100 credits 加按量），由管理员的支出策略设限。

## 主题分析

| 主题 | 要点 |
| --- | --- |
| [运行环境](runtime/) | 不可信沙箱（OpenClaw 运行时）加可信服务，用户实测看到 `~/.openclaw/workspace` 路径与 SOUL.md 等文件；不能访问本地，只借 Edge；本机电脑使用尚在路线图；规格无文档 |
| [记忆与上下文](memory/) | 三类记忆存在 OneDrive 的 lobster.repo，不能关闭；群聊只用共享空间上下文；管理员可导出不能删除 |
| [持续执行](continuous-execution/) | 文档里是例程，演示中有 Goals（即将推出）；每次检查耗额度，额度用完静默停止 |
| [连接器](connectors/) | Work IQ、Web IQ 与 Cowork、Office 目录中的插件；专场称可接自定义 MCP；无第三方插件清单 |
| [交互渠道](channels/) | Teams 私聊与邮件为主；群聊与他人消息演示可用、已知问题称尚未完全支持；显示为所有者的直属下级 |
| 设备 | 无需安装，移动端借 Microsoft 365 Copilot、Teams、Outlook 应用（Ignite 用 iPhone 操作按钮语音委派），本机目前只经 Edge；Windows PC 上的「电脑使用」与混合智能尚未推出，Scout 桌面应用 9-30 起进入维护模式；没有专用硬件。资料只到这一层，不单独成页（见[运行环境]({{< relref "/docs/microsoft-autopilot/analysis/runtime" >}})、[交互渠道]({{< relref "/docs/microsoft-autopilot/analysis/channels" >}})） |
| [模型](models/) | GPT-6.1 Sol，退路 GPT-5.6 Sol；用户不能选；审查模型 CrossCheck；模型用量计入 Copilot Credits |
| [安全](security/) | CrossCheck 自动审查，付款始终要批准；零权限起步、逐项授予；合规覆盖缺口未变 |
| [隐私](privacy/) | 默认经 OpenAI 子处理，驻留自行确认；记忆不能关、eDiscovery 不覆盖；称不用于训练 |
| [开放与价格](access-pricing/) | Frontier 公开预览（11-30）、仅美国、无 GA；每月固定 100 credits 加按量，0.01 美元/credit |
| [商业与规模](business/) | 只有内部数字：Scout 约 5 万周活、数千员工用 Autopilot；无外部用户数 |
| [实际效果与可靠性](reliability/) | 第一份外部实测（新西兰租户三天）：浏览器连不上、同一问题两个对话答案不同；已知问题只涉及设置、可见性与计费；内部经验含审批过期与智能体互聊失控 |

## 资料缺口

- **独立实测与用户反馈。** 截至 12-12 只有一位外部用户（新西兰租户，三天）的实测，以设置和探查为主；没有长期使用、任务完成率或美国客户的实测。
- 最终打包方案与 GA 时间；12 月版许可指南删去月用量估算的原因；Shahine「不必另付月费」与每月固定 100 credits 的关系；美国以外的开放计划。
- 云端沙箱容器的规格与生命周期；MXC 与该容器的关系；「电脑使用」、混合智能、受管设备会话的推出时间。
- CrossCheck 的型号与误判率；抗提示注入评估的定量结果；管理员自动批准开关是否存在。
- Goals、群聊与多 Autopilot 协作的上线时间。
- OpenAI 子处理时的数据保存期限与处理地点；eDiscovery、保留覆盖 Autopilot 的时间表。
- 用户数、组织数等对外数字；「约 5 万周活」「数千名」的统计口径。
