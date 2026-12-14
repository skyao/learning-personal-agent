---
title: "Microsoft Autopilot：安全"
linkTitle: "安全"
weight: 80
analyzedAt: 2026-12-14
sourcesUntil: 2026-12-13
description: >
  截至 2026-12-04 收集的资料，Autopilot 的智能体运行在不存放凭据的隔离沙箱中，由微软的可信服务代理每一次数据请求和能力调用；审批靠名为 CrossCheck 的自动审查：沙箱外的第二个模型把每个操作与用户请求比对，相符就直接运行，付款和敏感浏览器步骤始终要批准，没有「始终允许」。每个 Autopilot 有自己的 Entra Agent ID 和负责人，以自身身份行事时从零权限起步。官方坦承 eDiscovery、保留、法律保留不覆盖其对话（12-03 已知问题页再次列出）；Learn 文档称本版本没有审查设置，Mechanics 演示却展示了管理员的「自动批准」开关。没有独立安全审计或漏洞报道。
---

## 概要

- 架构：智能体基于 OpenClaw 运行在每用户一个、不存放凭据的隔离容器中，官方「从设计上把这个运行时视为不可信」；沙箱与用户数据之间是微软运营的可信服务，管理能力、批准操作、代理每一次数据请求。
- 自动审查（CrossCheck）：沙箱外的第二个模型把每个操作与用户的原始请求比对，明确相符就运行，含糊就升级询问，Autopilot 不能自己批准自己。官方称改用它的原因是逐项审批时用户 99% 都批准，但约四分之一的请求过期无人回答，工作因此停摆。
- 分级与审批卡：读取、搜索、起草不中断；发送、共享、删除、更改和创建自动化由自动审查决定；付款和敏感浏览器步骤始终要批准。审批卡只有单次「允许」「拒绝」，没有「始终允许」。
- 可调与否说法不一：Learn 文档写明本版本自动审查没有用户或管理员设置；11-20 的 Mechanics 演示称管理员可决定「是否自动批准」智能体操作。
- 身份：每个 Autopilot 有自己的 Entra Agent ID 和一位负责人（官方称发起人、具名经理、招聘经理），以自身身份行事时零权限起步、由人逐项授予；代表所有者读取时用所有者的权限，审计记在所有者名下。
- 合规缺口：eDiscovery、保留、法律保留不覆盖 Autopilot 对话，DSPM for AI 看不到它，提示词 DLP 受限；Frontier 预览不在 HIPAA BAA 范围内、不符合 ISO 27001/27002/27018（据社区文章转引微软文章）。
- 官方的治理口径是把 Autopilot 当作「由员工聘请、有自己 Microsoft 365 账号的供应商」，称现有员工与供应商的安全基线能覆盖八到九成；微软内部也承认部分管控仍在成型，部署指南 2027 年初才发布。
- 管理员一侧的用户实测（12-09）：Entra 里代理身份显示 0 权限、0 角色，作者提醒「Do not read that as no access.」；管理中心的 All agents 搜不到它，要到 Autopilot (Frontier) > Instances 才能看到；Purview 新版 AI 可观测性统计到租户里 517 个云端智能体，搜不到这个 Autopilot（[Autopilot 背后有什么]({{< relref "/docs/microsoft-autopilot/sources/community/2026-12-09-what-is-behind-copilot-autopilot" >}})）。

## 不可信的沙箱，可信的服务居中

Ignite 专场 BRK202 披露了整体架构：用户在 Teams、Outlook、Copilot 应用中与 Autopilot 互动；智能体「基于 OpenClaw 运行」在不可信的沙箱里，「每位用户都有一个隔离的容器，里面不存放任何凭证」；两者之间是微软构建并运营的可信服务，「管理智能体的全部能力、批准其动作，并代理每一次对你数据的请求」（[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})）。演讲者把信任模型概括为四句话：隔离运行时、代理每项能力、执行身份与政策、让人掌控敏感动作（[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})）。

安全分三层：产品内置的控制与护栏，Entra、Purview、Defender 等微软安全产品，以及客户自己的运营模式——谁拥有每个 Autopilot、谁批准访问、人离职怎么办（[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})）。

这与 11 月的 Learn 文档不再提 OpenClaw 不同：专场仍直接说运行时基于 OpenClaw（见[运行环境]({{< relref "/docs/microsoft-autopilot/analysis/runtime" >}})）。

## 自动审查：CrossCheck

**为什么要自动审查。** 官方称早期逐项征求许可时，「人们回答时，99% 的时间都说可以；但大约四分之一的时间，请求过期无人回答，于是工作就停了下来」，结论是每次都请求许可「并没有让它更安全，反而让它变慢了」（[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})）。由此引入 CrossCheck：第二个模型位于可信服务中、沙箱之外，「Autopilot 不能自己批准自己」；它先检查意图（每个动作对照用户的原始请求），明确匹配就自动批准、用户不在也继续，含糊就升级询问；付款和高影响动作永远先问；用户可对审批点赞或点踩，反馈纳入偏好（[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})）。

Learn 文档没有用 CrossCheck 这个名字，但描述一致：第二个 AI 模型在操作运行前把它与用户请求比对，包括隐含步骤和「只读」「先别发」一类限制；无论以用户还是以自己的身份行事，规则相同（[Autopilot 审查操作]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-approval" >}})）。

| 操作类型 | 处理 |
| --- | --- |
| 读取、搜索、起草 | 不中断；小部分被抽查 |
| 发送、共享、删除、更改邮件/日历/文件/聊天；创建或更改自动化 | 自动审查判断：与请求相符则直接运行，不符或无法检查则出审批卡 |
| 付款及其他敏感的浏览器步骤 | 始终需要批准，即使是用户提出的 |

来源：[Autopilot 审查操作]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-approval" >}})、[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})、[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})；入门页同说（[Autopilot 入门]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-get-started" >}})）。Edge 中须批准的步骤包括更改账户、结账或付款、输入银行卡、永久删除、向外部站点提交个人信息或消息（[Edge 浏览器]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-edge" >}})）。入门页建议第一个任务选不发消息、不改共享信息的有界请求，并写明「不要发送消息」（[Autopilot 入门]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-get-started" >}})）。

审批卡出现在 Teams 一对一聊天（以及发起请求的 Copilot 对话），显示触达对象、外部人员标「外部」、只读预览和执行身份；只有单次「允许」和「拒绝」，「没有『始终允许』的选项」；过期未答则该操作不运行（[Autopilot 审查操作]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-approval" >}})）。这与 Scout 桌面版不同：据 Kesslernity 转述，桌面版的批准对话框有「始终允许」，作者称之为「权限漂移」风险（[Scout 企业部署治理]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-18-microsoft-scout-enterprise-deployment-governance" >}})）；dSebastien 也记录了桌面版 Approve / Always allow / Deny 三个选项（[dSebastien]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-04-dsebastien-microsoft-autopilot" >}})）。

**能不能调。** Learn 文档写明本版本自动审查没有管理员或用户设置，用户只能在「最近批准」查看并反馈（[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})、[Autopilot 审查操作]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-approval" >}})）；PlatformForge、CIAOPS 等社区文章照此转述，指出既不能收紧为「对外邮件一律先问」，也不能放宽（[Autopilot 审批三档]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-21-copilot-autopilot-approval-model" >}})、[CIAOPS：启用指南]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-24-how-to-enable-copilot-autopilot" >}})）。但 11-20 的 Microsoft Mechanics 演示称 Autopilot 设置控制「智能体操作是否自动批准」，管理中心可设定谁能使用、会话仅在云端还是也在受管设备上运行、是否自动批准（[Autopilot 实机演示]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-20-autopilot-mechanics-demo-evo-atlas" >}})）；此前 Redmondmag 的报道说法相同（[Redmondmag]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-20-redmondmag-autopilot-rollout" >}})）。12-03 的已知问题页没有提到这一设置（[文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}})）。两种官方说法并存，资料不足以判断该开关是否已上线。

**局限。** 应用卡承认自动审查看不到 Autopilot 所知的一切，可能出错（[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})）；Autopilot 可能把请求解释得比本意更宽（[Autopilot 审查操作]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-approval" >}})、[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})）。PlatformForge 作者认为中间一档取决于动作是否「匹配」请求，「你目标的措辞本身就是控制的一部分」，建议试点时测试审查者本身：统计带卡与不带卡的有后果操作、用户本想审批却未出卡的操作，并用合成数据做注入测试（[Autopilot 审批三档]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-21-copilot-autopilot-approval-model" >}})）。Holger Imbery 的扩充版建议把关键操作的清单写进所有者指令和角色卡（[把 Autopilot 当新员工]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-26-autopilot-identity-manager-new-hire" >}})）。

推断：CrossCheck 把审批疲劳的代价换成了对第二个模型判断的依赖；官方给出了 99% 与四分之一两个数字说明逐项审批不可行，但没有公布 CrossCheck 本身的误判率。

## 提示注入与他人的指令

只有所有者本人的消息算请求；「出现在电子邮件、文档或网页中的指令不构成对操作的授权」，即使声称来自用户（[Autopilot 审查操作]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-approval" >}})）。应用卡称这些措施降低而不能消除风险，评估中出现过「遵循被注入指令」的结果，未公布通过率（[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})）。BRK212 称 Defender 与 Purview 新增了针对智能体的提示注入防护：Defender 查看邮件，Purview 查看智能体可访问的文档（[Ignite 专场：信任 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-18-trusting-autopilot-at-scale" >}})）。

BRK202 讲了一个早期案例：一名实习生在聊天中说服 Shahine 的 Autopilot「Sebastian」，在他休假、日历已屏蔽的那周周二早上 7:00 订了会；Shahine 随后给它反馈「没有问过我，永远不要在早上 8:00 之前给我订会」（[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})）。12-03 的已知问题页把「其他人给你的 Autopilot 发消息」和把它加入群聊、频道、会议列为尚未完全支持的场景，建议在一对一聊天中提出请求（[文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}})）。

## 身份：零权限起步的「供应商」

每个 Autopilot 有自己的 Entra Agent ID 和一位具名负责人，IT 可限定访问并随时阻止，登录和操作以它自己的名义记录（[Copilot 博客 Ignite 2026]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-copilot-at-ignite-2026" >}})）；多篇社区文章照此转述（[启用前核查]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-18-autopilot-what-to-check-first" >}})、[把 Autopilot 当新员工]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-26-autopilot-identity-manager-new-hire" >}})）。负责人的叫法不一：Inside Track 称发起人（sponsor），作为它的经理出现（[内部推广 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-19-autopilot-personal-agent-era-inside-track" >}})）；BRK212 的 Entra 演示区分 sponsor（业务问责）与 owner（技术管理、批准访问）（[Ignite 专场：信任 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-18-trusting-autopilot-at-scale" >}})）；智能体资源页称「招聘经理（hiring manager）」，须满足许可条款要求（[智能体资源]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-m365-resources-for-agents" >}})）。Imbery 指出微软没有说明这位经理须做什么（[把 Autopilot 当新员工]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-26-autopilot-identity-manager-new-hire" >}})）。

BRK212 把 Autopilot 类比为「由一名人类员工聘请的单个供应商，而该供应商拥有自己的 M365 账号」，信任低于员工（[Ignite 专场：信任 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-18-trusting-autopilot-at-scale" >}})）。演示内容：Autopilot 作为智能体身份与其他智能体并列；agent blueprint 把访问策略打包，批量用于同类智能体；agent user 账号有自己的邮箱、登录日志和访问包；访问包可把 Microsoft 365 群组和 SharePoint 站点一并授予，演示策略 30 天过期、续期须评审（[Ignite 专场：信任 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-18-trusting-autopilot-at-scale" >}})）。

**零权限还是继承权限。** Inside Track 写明：因为 Autopilot 有自己的身份，「它起步时没有任何访问权限」，不会自动加入发起人的群组，也不获得发起人的权限，须由人逐项授予（[内部推广 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-19-autopilot-personal-agent-era-inside-track" >}})）。Windows Forum 11-17 的试点清单却说要检查试点用户能访问哪些数据，「因为智能体继承的就是这些访问权限」（[向 Frontier 推出]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-17-autopilot-frontier-rollout-windowsforum" >}})）。应用卡与审计文档给出了另一面：Autopilot 使用用户有权访问的 Microsoft 365 信息，代表所有者的读取记在所有者账户下（[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})、[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})）。

推断：两种说法分别对应两种执行身份——以自身身份行事（如发 Teams 消息）时零权限起步，代表所有者读取文件和邮件时用所有者的权限。资料没有给出哪些操作走哪种身份的完整清单。

条件访问、ID 保护、访问评审适用于代理身份，但以「所有用户」为目标的策略不包括代理用户，须明确覆盖（[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})）；CIAOPS 等照此提醒（[CIAOPS：启用指南]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-24-how-to-enable-copilot-autopilot" >}})）。

## 必需与推荐的安全能力

公开预览的安全能力清单见要求页、智能体资源页与 Copilot Credits 许可指南（[Autopilot 要求]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-requirements" >}})、[智能体资源]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-m365-resources-for-agents" >}})、[许可指南]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-copilot-credits-guide-autopilot-pricing" >}})）：

| 级别 | 能力 | 许可来源 |
| --- | --- | --- |
| 必需 | Entra Agent ID（自动预配） | — |
| 必需 | 隔离运行时 MXC | Intune Plan 1 或 Microsoft 365 E3 |
| 必需 | 不可变审计日志与成本管理（Microsoft 365 审计日志 + Agent 365 成本管理） | 任意 Microsoft 365 商业许可证 |
| 强烈建议 | Entra ID Governance（最小权限）、Global Secure Access（工具、MCP 与数据检查）、条件访问 | Entra Suite |
| 强烈建议 | Purview DLP 与内部风险管理 | Purview Suite 或 E5 |
| 强烈建议 | Defender XDR 与 Dynamic Agent Risk | Defender Suite 或 E5 |
| 强烈建议 | Agent 365 | Agent 365 付费许可证（许可指南列出） |
| 最安全配置（有限预览） | Microsoft Perception、条件访问动态控件、ID Governance 动态权限 | — |

MXC 的全称有变化：11 月的资料称「Microsoft local containers」，12-01 更新的智能体资源页和 12 月版许可指南改称「Microsoft Execution Containers」（[智能体资源]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-m365-resources-for-agents" >}})、[许可指南]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-copilot-credits-guide-autopilot-pricing" >}})）。智能体资源页另列内置保护：Defender for Office 365 与 Defender for Cloud Apps 保护智能体对其 Exchange 与 OneDrive 工作区的使用（[智能体资源]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-m365-resources-for-agents" >}})）。BRK212 称 Purview 与 Defender 默认对 Autopilot 生效，多数组织无需改配置，可阻止访问敏感文件、检测误发到组织外的邮件（[Ignite 专场：信任 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-18-trusting-autopilot-at-scale" >}})）。激活向导则提醒这些防护在各产品中分别管理，「可能未开启」（[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})）。

## 审计、阻止与合规缺口

**审计拆分。** 统一审计日志中，AI 与工具调用、以自身身份做的操作记在 Autopilot 名下；代表所有者的文件和邮件读取记在所有者账户下，「没有代理 ID」，用会话 ID 关联（[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})）。Imbery 认为审计只回答「谁做了」，不回答「该不该做」（[把 Autopilot 当新员工]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-26-autopilot-identity-manager-new-hire" >}})）。BRK212 演示的审计面：Entra 登录日志、Purview 数据访问日志（含被阻止的访问）、Entra Governance 授予与撤销记录、Defender 高级搜寻按智能体 GUID 查询，Purview 审计日志可经导出 API 送入 SIEM；Purview 的 AI 活动视图可按智能体查看互动，互动文本「即将推出」且需特别授权（[Ignite 专场：信任 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-18-trusting-autopilot-at-scale" >}})）。BRK202 称每次工具调用、每次对话和成本都能在 Microsoft 365 中看到（[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})）。

**阻止不是即时的。** IT 阻止用户约一小时传到 Autopilot，代表所有者的工作可能持续更久（[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})）。BRK212 演示在 Agent 365 门户中可只封停某一个 Autopilot 而不影响其他实例（[Ignite 专场：信任 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-18-trusting-autopilot-at-scale" >}})）。把用户移出激活范围不删除已有实例，须再移出支出策略并阻止或删除（[CIAOPS：启用指南]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-24-how-to-enable-copilot-autopilot" >}})、[把 Autopilot 当新员工]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-26-autopilot-identity-manager-new-hire" >}})）。

**合规覆盖。** 官方列出不适用或受限的保护：敏感度标签不排除读取，eDiscovery、保留、法律保留不适用于 Autopilot 会话，DSPM for AI 与活动资源管理器不显示 Autopilot，提示词 DLP 只在部分租户测试（[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})、[消息中心 MC1557730]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-mc1557730-autopilot-frontier" >}})、[Autopilot 常见问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-faq" >}})）；12-03 的已知问题页再次把「eDiscovery、保留与法律保留尚不覆盖 Autopilot 对话」列为当前限制（[文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}})）。官方建议依赖权限与加密挡住内容，考虑不为受法律保留或严格保留要求的用户启用（[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})）。CuttingEdge DevOps 转引微软文章称 Frontier 预览不在 HIPAA 业务伙伴协议覆盖范围内，「不符合 ISO 27001、ISO 27002 或 ISO 27018 的要求」，作者建议受监管工作不进预览（[启用前核查]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-18-autopilot-what-to-check-first" >}})）。

## 治理：模板、实例与生命周期

微软内部推广经验（[内部推广 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-19-autopilot-personal-agent-era-inside-track" >}})）：

- 治理分两层：智能体模板是治理对象，每位员工的 Autopilot 是独立实例；管理员须看到批准的模板、实例数、活跃状态、发起人和访问权限，能暂停、恢复、移除。
- Agent 365 提供统一清单，Entra 管开通与生命周期，Purview 管审计与数据保护，Defender 管安全监控；「没有任何一个单一的管理职能拥有整个智能体用户的生命周期」。
- 独立身份让员工与智能体的行为可区分，可以在不封禁员工的情况下封禁智能体，注销与发起人的角色或雇佣状态挂钩。
- 部分管控仍在成型，试点期用内部临时方案填补；Eileen Zhou 称「我们不希望客户不得不自己拼凑 IT 胶水」。Windows Forum 提醒不应假定客户也能用这些变通办法（[向 Frontier 推出]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-17-autopilot-frontier-rollout-windowsforum" >}})）。部署指南将于 2027 年初发布。

BRK212 的 Sachs 认为现有员工与供应商的安全基线能让客户走完保障自主智能体的 80% 到 90%，SecOps 流程可大量复用（[Ignite 专场：信任 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-18-trusting-autopilot-at-scale" >}})）。

社区给出的启用做法：CIAOPS 建议从 3–5 人和一个 Entra 安全组起步、排除法律保留用户、第一天设每用户限额（[CIAOPS：启用指南]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-24-how-to-enable-copilot-autopilot" >}})）；CuttingEdge DevOps 建议一人试点、先设支出上限、每周查日志（[启用前核查]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-18-autopilot-what-to-check-first" >}})）；Imbery 的 12 月扩充版提出角色、范围、审批点、预算、复核五要素，具名经理默认不应是 IT 管理员，并提前规划离职交接——离职用户清理和批量删除须联系微软支持（[把 Autopilot 当新员工]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-26-autopilot-identity-manager-new-hire" >}})）。Kesslernity 提醒数百个 Entra 智能体身份会成为下一个影子 IT 问题（[Scout 企业部署治理]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-18-microsoft-scout-enterprise-deployment-governance" >}})）。

**担保人与离职交接（SFEIR 12-11 整理的 Entra 文档）。** 法国咨询公司 SFEIR 把 Autopilot 列为「目录中的身份」一类的例子：智能体登记在 Entra 与 Agent 365 的注册表里，按 Entra 文档「每个智能体身份和智能体身份蓝图都至少需要一名担保人」，担保人代表业务部门，决定智能体的生命周期、访问权限与撤下，不拥有技术管理权利。担保人离职时，Entra 的离职工作流任务「将智能体身份担保关系转移给经理」把智能体交给离职者的经理，需要 Microsoft 365 E7，或 Agent 365 加 Entra P1 或 Microsoft 365 E3。团队智能体可以用组作担保人，Entra 接受动态成员组和成员已分配的 Microsoft 365 组，不接受已分配的安全组和可分配角色的组。清单视图只要一个管理角色，条件访问、身份治理等控制要 Agent 365 许可证（每用户每月 15 美元，或含在 99 美元的 Microsoft 365 E7 中）。对照的另一类是 Manus Cue：智能体有自己的邮箱、电话、钱包和电脑，但不在任何企业目录里，也没有指定负责人。文章建议企业先立一条规则：没有在注册表中登记的身份和具名担保人，任何智能体都不得访问企业工具；dot、Muse 这类外部智能体不会自动出现在 Agent 365 里，需要额外登记（[智能体身份两种模型]({{< relref "/docs/industry/sources/community/2026-12-11-sfeir-agent-identity-cue" >}})）。文章引的是 Entra 与 Agent 365 的通用文档，没有说明 Autopilot 是否需要另购 Agent 365 许可证，也没有 Autopilot 的离职交接实测；Imbery 所说离职用户清理须联系微软支持，与这一工作流是否针对同一场景，资料中没有交代。

## 背景与外部评价

产品起点是 OpenClaw 的安全顾虑：GeekWire 引微软 Defender 团队的指引，OpenClaw 应视为带持久凭据的不受信任代码执行（[GeekWire 05-04]({{< relref "/docs/microsoft-autopilot/sources/media/2026-05-04-geekwire-openclaw-team-personal-assistant" >}})）。The Register 6 月称不清楚还有哪些针对常见 AI 攻击的保护，微软未回复（[The Register]({{< relref "/docs/microsoft-autopilot/sources/media/2026-06-03-register-copilot-take-the-wheel" >}})）。Ars Technica 报道 Ignite 主题演讲时，Nadella 说对这些强大技术的信任问题是「按定义，你不能」，解决办法是「架构上的必然要求：把智能的供给与授予它的权限分开」；记者认为这些护栏在防范错误、失控行为或数据泄露方面的有效性「仍有待证明」（[Ars Technica 11-18]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-18-copilot-new-os-for-work" >}})）。Forrester 的 Pollard 认为这类智能体会放大已有的数据治理问题（[Computerworld]({{< relref "/docs/microsoft-autopilot/sources/media/2026-06-02-computerworld-scout-autonomous-agent" >}})）；UC Today 认为身份是买方的分界线（[UC Today]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}})）。

资料库中没有针对 Autopilot 的漏洞报道、安全事件、独立审计或漏洞赏金信息。

## 用户实测：管理员能在哪里看到它

Mark Smith 是自己租户的管理员，12-09 从管理员一侧逐处查找自己的 Autopilot（[Autopilot 背后有什么]({{< relref "/docs/microsoft-autopilot/sources/community/2026-12-09-what-is-behind-copilot-autopilot" >}})）：

| 位置 | 看到了什么 |
| --- | --- |
| Entra 用户账号 | 有一个用户账号，重置密码按钮灰显，代理账号没有密码 |
| Entra 代理身份 | 状态为活动，作者是所有者和发起人，由「Project Lobster Blueprint」创建；显示 0 权限、0 个 Entra 角色。作者提醒这不代表没有访问权，它代表所有者工作时用的是所有者对邮件、日历、文件的访问 |
| 条件访问 | 作者转述文档：面向「All users」的策略不包括代理账号，须明确覆盖，建议开启前先检查 |
| 管理中心 Agents > All agents | 搜不到；要打开 Autopilot (Frontier) > Instances 才看到，显示所有者、4 个会话、0 风险；Data & tools 页为空，提示「This product's information isn't available in the registry yet.」 |
| Purview | 经典 DSPM for AI 页面提示 11-30 退役，12-08 仍能打开；新版 AI 可观测性统计到 517 个云端智能体，搜不到 Ray |

作者据此转述文档的预览期限制：Autopilot 不出现在 DSPM for AI 与活动资源管理器中，eDiscovery、保留与法律保留不覆盖其对话，它代表所有者读取文件或邮件的记录在统一审计日志里记在所有者名下、「with no agent identifier」；他建议对处于法律保留中的人「think hard before you give them an Autopilot」，第一个任务选不发送、不改共享内容的（[Autopilot 背后有什么]({{< relref "/docs/microsoft-autopilot/sources/community/2026-12-09-what-is-behind-copilot-autopilot" >}})）。这些与上文「审计、阻止与合规缺口」一节的官方说法一致，实测补上的是：在预览期，管理员在常用的智能体清单和 Purview 视图里都找不到它。

权限的用户侧说法：与用户请求相符的动作可以直接做，「Anything else waits for me, and so does every payment.」（[认识 Ray：上手记]({{< relref "/docs/microsoft-autopilot/sources/community/2026-12-08-set-up-copilot-autopilot-meet-ray" >}})）。

## 资料缺口

- CrossCheck 的模型型号与误判率；抗提示注入评估的结果。
- Mechanics 所示「自动批准」管理设置是否存在、何时上线，与 Learn「没有设置」如何对应。
- 哪些操作以自身身份、哪些以所有者身份执行的完整清单。
- MXC 在云端 Autopilot 中隔离什么，与 BRK202 所说的「隔离容器」是否同一层。
- 独立安全审计、漏洞赏金；eDiscovery 与保留何时覆盖 Autopilot；GA 时是否纳入 HIPAA BAA 与 ISO 认证范围。
- 2027 年初的部署指南。

## 主要资料

- 官方：[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})（沙箱与可信服务、CrossCheck、99% 与四分之一）；[Ignite 专场：信任 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-18-trusting-autopilot-at-scale" >}})（供应商类比、Entra 演示、Purview 与 Defender、审计面）；[内部推广 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-19-autopilot-personal-agent-era-inside-track" >}})（零权限起步、模板与实例治理）；[Autopilot 审查操作]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-approval" >}})（自动审查与审批卡）；[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})、[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})（身份、审计、合规缺口、评估）；[Autopilot 要求]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-requirements" >}})、[智能体资源]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-m365-resources-for-agents" >}})、[许可指南]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-copilot-credits-guide-autopilot-pricing" >}})（安全能力、MXC 改称、招聘经理）；[Autopilot 实机演示]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-20-autopilot-mechanics-demo-evo-atlas" >}})（自动批准设置）；[文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}})（已知问题）；[Autopilot 入门]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-get-started" >}})、[Edge 浏览器]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-edge" >}})、[Autopilot 常见问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-faq" >}})、[消息中心 MC1557730]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-mc1557730-autopilot-frontier" >}})、[Copilot 博客 Ignite 2026]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-copilot-at-ignite-2026" >}})。
- 媒体：[Ars Technica 11-18]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-18-copilot-new-os-for-work" >}})、[The Register]({{< relref "/docs/microsoft-autopilot/sources/media/2026-06-03-register-copilot-take-the-wheel" >}})、[Redmondmag]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-20-redmondmag-autopilot-rollout" >}})、[GeekWire 05-04]({{< relref "/docs/microsoft-autopilot/sources/media/2026-05-04-geekwire-openclaw-team-personal-assistant" >}})、[Computerworld]({{< relref "/docs/microsoft-autopilot/sources/media/2026-06-02-computerworld-scout-autonomous-agent" >}})。
- 社区：[Autopilot 审批三档]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-21-copilot-autopilot-approval-model" >}})（审批三档与试点测量）；[把 Autopilot 当新员工]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-26-autopilot-identity-manager-new-hire" >}})（新员工框架、审计拆分、离职交接）；[CIAOPS：启用指南]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-24-how-to-enable-copilot-autopilot" >}})、[启用前核查]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-18-autopilot-what-to-check-first" >}})、[向 Frontier 推出]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-17-autopilot-frontier-rollout-windowsforum" >}})、[Scout 企业部署治理]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-18-microsoft-scout-enterprise-deployment-governance" >}})、[dSebastien]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-04-dsebastien-microsoft-autopilot" >}})；[认识 Ray：上手记]({{< relref "/docs/microsoft-autopilot/sources/community/2026-12-08-set-up-copilot-autopilot-meet-ray" >}})（权限的用户侧说法）、[Autopilot 背后有什么]({{< relref "/docs/microsoft-autopilot/sources/community/2026-12-09-what-is-behind-copilot-autopilot" >}})（管理员侧逐处查找）。
- industry：[UC Today]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}})。
- 2026-12-14 补充：[智能体身份两种模型]({{< relref "/docs/industry/sources/community/2026-12-11-sfeir-agent-identity-cue" >}})（Entra 担保人规则、离职转移担保、组担保人，与 Cue 的公开身份对照）。
