---
title: "Microsoft Autopilot：连接器"
linkTitle: "连接器"
weight: 40
analyzedAt: 2026-12-05
sourcesUntil: 2026-12-04
description: >
  截至 2026-12-04 的资料，Autopilot 内置的连接面是 Microsoft 365（Teams、Outlook、OneDrive、SharePoint，另有自己的邮箱、日历，可用 To Do 和 Planner），Ignite 专场列出的工具还有 Work IQ、Web IQ、Web Search 和 Cowork 与 Office 目录中的全部插件；外部扩展靠技能（SKILL.md）和插件（可含连接器），由 IT 批准，产品负责人在问答中确认可接入自定义 MCP。添加技能或插件不授予额外权限。官方仍没有给出 Autopilot 可用的第三方插件清单。
---

## 概要

- 首要连接面是 Microsoft 365：通过可用工具使用用户有权访问的 Teams、Outlook、OneDrive、SharePoint；Autopilot 另有自己的邮箱、日历和 OneDrive，可用 To Do 和 Planner 跟踪任务。
- 工具清单（2026-11-17 Ignite 专场）：Microsoft Tools、Work IQ、Web IQ、Web Search，以及「如今为 Cowork 与 Microsoft Office Catalogue 提供的所有插件」；问答中 Shahine 对「能否接入 Bloomberg MCP 这类自定义 MCP」答「可以」。
- 扩展分两种：技能（任务指令，可在对话中创建或上传含 SKILL.md 的文件夹）和插件（连接工具与服务，可含技能、连接器或两者），插件经 Microsoft 365 插件市场分发。Mechanics 演示中的 Autopilot 有 10 个插件，横跨微软与非微软服务，均经 IT 批准。
- 「添加技能或插件不会授予数据访问权限或操作权限」；技能可分享给组织内的人，但不分享登录、连接或权限。
- 治理集中在 IT：被策略阻止的插件标「Blocked by policy」，管理员可自动部署插件；租户须允许「由 Microsoft 构建的智能体和插件」，Autopilot 才可用。
- 资料仍没有列出 Autopilot 可用的第三方插件；Ignite 公布的 Dynamics 365、Salesforce 等插件与技能数是 Copilot 整体的。

## Microsoft 365 范围

应用卡写明 Autopilot 通过可用工具使用用户有权访问的 Teams、Outlook、OneDrive、SharePoint 信息，不扩大访问范围（[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})）。概述页补充：Autopilot 在用户的邮箱和日历之外有自己的邮箱和日历，可把草稿共享到用户现有 OneDrive 文件夹，用 To Do 和 Planner 共享任务追踪进度（[Autopilot 概述]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-overview" >}})）。场景页提到可请求演示文稿、电子表格或 Loop 内容，产出存 OneDrive（[Autopilot 场景]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-scenarios" >}})）。FAQ 称它可处理已授权的 Teams、邮件、日历和 OneDrive/SharePoint 文件（[Autopilot 常见问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-faq" >}})）。

11-17 的 Ignite 专场给出的工具清单是 Microsoft Tools、Work IQ、Web IQ、Web Search，以及为 Cowork 与 Microsoft Office Catalogue 提供的全部插件，目标是在 Microsoft 365 上做到「人类用双手能做的任何事」（[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})）。Credits Guide 在计费构成里把「更新文档、访问网站等」列为工具用量的例子（[许可指南]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-copilot-credits-guide-autopilot-pricing" >}})）。

9 月的消息中心通告称 Work IQ 新增 Dynamics 365 Sales、Customer Service 和 Power Platform 数据（公开预览），管理员经 Agents > Tools 下的 Work IQ MCP 管理访问（[消息中心 MC1479277]({{< relref "/docs/microsoft-autopilot/sources/official/2026-09-25-mc1479277-new-copilot-autopilot" >}})）；资料没有说 Autopilot 是否使用这些数据。

## 技能与插件

「自定义 Autopilot 能做什么」一页的定义（[自定义 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-20-autopilot-plugins" >}})）：

| 类型 | 做法 |
| --- | --- |
| 技能 | 提供任务指令；在对话中创建，或上传含 SKILL.md 的 ZIP/文件夹，输入 / 调用；保存前须用户批准；提醒不要把凭据写进技能 |
| 插件 | 连接工具与服务，可含技能、连接器或两者；从目录添加，经 Microsoft 365 插件市场分发；详情显示创建者、版本、隐私政策与服务条款 |
| 首次登录 | 需要登录的插件在对话中显示连接请求，说明所需访问及原因 |
| 分享 | 技能可分享给组织内特定人员，接收者用自己的访问权限；不分享登录、连接或权限 |

Mechanics 演示中，插件把 Autopilot 连到 Work IQ、其他智能体和「Microsoft 与非 Microsoft 的业务服务」，技能让它创建 Word 文档、Excel 工作簿、Figma 设计等；演示者的 Autopilot「有 10 个插件」，均已获 IT 批准，下方还可发现更多（[Autopilot 实机演示]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-20-autopilot-mechanics-demo-evo-atlas" >}})）。演示没有列出这 10 个插件的名称。

文档反复强调技能和插件不授予权限：「添加技能或插件不会授予数据访问权限或操作权限」（[自定义 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-20-autopilot-plugins" >}})）；「技能与例程不会授予访问权」（[Autopilot 要求]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-requirements" >}})）；目录中列出不等于已安装或已许可（[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})）。Redmondmag 称它可用 IT 批准的插件扩展能力（[Redmondmag]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-20-redmondmag-autopilot-rollout" >}})），WindowsForum 照此转述（[向 Frontier 推出]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-17-autopilot-frontier-rollout-windowsforum" >}})）。

## 自定义 MCP 与外部应用

2026-11-28 时本页把「是否支持用户自行接入 MCP 服务器」列为资料缺口。11-17 专场的问答中，提问者问自定义 MCP（如 Bloomberg MCP）能否接入 Autopilot，Shahine 答「可以」，没有展开接入方式（[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})）。Credits Guide 的推荐控制中有 Entra Global Secure Access 对「工具、MCP 与数据」的检查（[许可指南]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-copilot-credits-guide-autopilot-pricing" >}})）；新闻手册称 MCP 服务器治理（经 Azure AI Gateway 等网关）为预览（[Ignite 新闻手册]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-ignite-2026-book-of-news" >}})）。

安全专场的 Eric Sachs 称，帮助配置供应商在 Azure、GitHub、Salesforce 和企业自有应用中访问权限的微软安全工具，同样可用于配置 Autopilot 的访问（[Ignite 专场：信任 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-18-trusting-autopilot-at-scale" >}})）。这是治理思路的说明，不是已发布的集成清单。

推断：「可以」是现场口头答复，Learn 文档的技能与插件页没有 MCP 一词；从「插件可含连接器」和 MCP 治理预览看，自定义 MCP 可能要先被包装成插件、经 IT 批准后才对 Autopilot 可用，资料没有说明。

## IT 治理

被组织策略阻止的插件显示「Blocked by policy」，无法添加；由组织管理的插件，连接由管理员处理，用户无需登录或输入密钥；管理员可自动部署插件，部分插件用户不能移除（[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})、[自定义 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-20-autopilot-plugins" >}})）。CIAOPS 的启用指南引管理员文档称，管理中心「智能体和插件访问」中必须勾选「允许由 Microsoft 构建的智能体和插件」（[CIAOPS：启用指南]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-24-how-to-enable-copilot-autopilot" >}})）。新闻手册宣布 Agent 365 的「Copilot 和 Cowork 的插件与技能治理」正式可用（[Ignite 新闻手册]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-ignite-2026-book-of-news" >}})）。插件注册表在 9 月更名时已宣布，汇集微软、合作伙伴和自定义插件，由 IT 集中批准（[新版 Copilot 与 Autopilot 发布]({{< relref "/docs/microsoft-autopilot/sources/official/2026-09-25-new-copilot-home-code-autopilot" >}})）；empowering.cloud 据 MC1479277 称插件注册表「未来几周内正式发布」，插件入口取代 Chat 中的智能体入口与 Cowork 中的自定义（[新 Copilot 详解]({{< relref "/docs/microsoft-autopilot/sources/community/2026-09-27-new-copilot-explained-empowering-cloud" >}})）；Ignite 上推出新的插件目录（[Copilot 博客 Ignite 2026]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-copilot-at-ignite-2026" >}})）。

Ignite 公布的插件与技能数量——Dynamics 365 插件 100 多项预构建技能、Salesforce in Copilot 38 项以上销售技能，以及销售、客服、财务、法律等角色技能——是 Copilot 整体的，没有说 Autopilot 能否使用（[Copilot 博客 Ignite 2026]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-copilot-at-ignite-2026" >}})、[Ignite 新闻手册]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-ignite-2026-book-of-news" >}})）。

已知问题文档另提醒：在 Copilot 应用的「插件」或「代理」页面看到 Autopilot (Frontier) 并不代表租户已启用，从这两个页面创建会报错，必须从 Copilot 主页创建（[文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}})）。

浏览器路径有两条：官方演示中 Autopilot 在远程电脑上驱动浏览器填报销表，点提交前与用户确认（[Autopilot 实机演示]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-20-autopilot-mechanics-demo-evo-atlas" >}})）；启用后它还能在用户设备的 Microsoft Edge 中工作，但只限用户在私密对话中提出的请求（[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})）。管理员文档写到的控制分两层。一层是去不去：「你组织的策略、Edge 策略和数据丢失防护仍可阻止浏览器操作」，也就是沿用企业已有的 Edge 与 DLP 管控，而不是为 Autopilot 另设网站列表；文档没有列出具体能按什么拦。另一层是站内操作：第二个 AI 模型在操作运行前审查，「付款和敏感的浏览器步骤」始终需要用户批准，但「本版本中，自动审查系统没有管理员或用户设置」（同上）。截至 12-04 的资料里没有按网站设只读。对照其他产品，Dots 的管理员可以按域名放行或屏蔽，Grok Bot 有网络控制和管站内操作的 Auto-review 规则，Muse 有网页访问的询问档与按网站放行（[Dots：连接器]({{< relref "/docs/dots/analysis/connectors" >}})、[Grok Bot：连接器]({{< relref "/docs/grok-bot/analysis/connectors" >}})、[Muse：连接器]({{< relref "/docs/muse/analysis/connectors" >}})）。推断：Autopilot 把浏览器的去向交给企业现成的 Edge 策略与 DLP，这在已经管着 Edge 的组织里比另起一套列表省事；站内操作的审查与 Grok Bot 相似，都是模型判断，但 Grok Bot 可以写规则调它，Autopilot 目前不能。

## 与 Cowork、其他智能体的关系

Shahine 在问答中区分两者：Cowork 是用户「去」的地方，带着具体产出目标；Autopilot 是全天候的智能体，其他人会与之共事；「人类会用 Cowork，Autopilot 也可以用 Cowork」，最终会把 Cowork 的工具交给 Autopilot 作为一项能力（[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})）。Inside Track 的案例中，东南亚远程运维负责人先后试用 Copilot Studio 与 Copilot Cowork，最后把核心工作流迁到 Autopilot（[五条智能体工作流建议]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-five-tips-building-ai-agent-workflows" >}})）。

Tech Community 博文称微软把支撑 Autopilot 的能力开放给产品组合中其他受支持的智能体，如 Sales Development Agent 和 Copilot Studio 智能体，它们也可配备自己的邮箱地址和受保护的 Microsoft 365 资源（[Tech Community 博文]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-trusted-personal-teammate" >}})）；TestingCatalog 转述相同（[TestingCatalog 11-17]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-17-testingcatalog-autopilot-launch" >}})），WindowsForum 当时称官方材料尚未确认（[向 Frontier 推出]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-17-autopilot-frontier-rollout-windowsforum" >}})）。Learn 的 Resources for Agents 页现在把 Autopilot、Sales Development Agent 与 Service Agent、Copilot Studio 智能体并列为三列，功能列表相同（[智能体资源]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-m365-resources-for-agents" >}})），这一点已有官方文档。

## 与 Scout 桌面版的差别

Scout 桌面预览可读写本地文件系统、运行 shell 命令，带 Word、PowerPoint、Loop 等文档能力（[Scout 常见问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-08-21-scout-faq" >}})）。Kesslernity 11-18 的部署指南另列出 MCP 服务器、Playwright 浏览器自动化与子智能体，并指出桌面版把任意 SKILL.md 放进技能目录即可生效，作者称这是未受管理的扩展点，「这就是一条供应链」（[Scout 企业部署治理]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-18-microsoft-scout-enterprise-deployment-governance" >}})）。云端 Autopilot 把技能保存放在用户批准之后，插件收进插件市场和 IT 审批，没有 shell 与本地文件系统。

## 资料缺口

- Autopilot 可用的第三方插件清单；演示中 10 个插件的名称；Dynamics 365、Salesforce 插件是否适用。
- 自定义 MCP 的接入方式与审批流程（目前只有专场问答的一句「可以」）。
- 插件市场的审核规则；授权失效（令牌过期、权限变更）时的处理。
- Edge 策略与 DLP 能按什么阻止 Autopilot 的浏览器操作（域名、操作类型）；远程电脑上的浏览器是否同样受这些策略约束。

## 主要资料

- 官方：[自定义 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-20-autopilot-plugins" >}})（技能与插件）；[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})（工具清单、自定义 MCP、与 Cowork 的关系）；[Autopilot 实机演示]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-20-autopilot-mechanics-demo-evo-atlas" >}})（10 个插件的演示）；[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})、[Autopilot 概述]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-overview" >}})、[Autopilot 场景]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-scenarios" >}})、[Autopilot 常见问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-faq" >}})、[Autopilot 要求]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-requirements" >}})（Microsoft 365 范围、不授权）；[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})、[Ignite 新闻手册]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-ignite-2026-book-of-news" >}})、[Copilot 博客 Ignite 2026]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-copilot-at-ignite-2026" >}})、[新版 Copilot 与 Autopilot 发布]({{< relref "/docs/microsoft-autopilot/sources/official/2026-09-25-new-copilot-home-code-autopilot" >}})、[文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}})（IT 治理、插件目录、创建入口）；[Ignite 专场：信任 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-18-trusting-autopilot-at-scale" >}})、[许可指南]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-copilot-credits-guide-autopilot-pricing" >}})（外部应用、MCP 检查）；[消息中心 MC1479277]({{< relref "/docs/microsoft-autopilot/sources/official/2026-09-25-mc1479277-new-copilot-autopilot" >}})（Work IQ）；[Tech Community 博文]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-trusted-personal-teammate" >}})、[智能体资源]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-m365-resources-for-agents" >}})（能力开放给其他智能体）；[五条智能体工作流建议]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-five-tips-building-ai-agent-workflows" >}})；[Scout 常见问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-08-21-scout-faq" >}})。
- 媒体：[TestingCatalog 11-17]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-17-testingcatalog-autopilot-launch" >}})、[Redmondmag]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-20-redmondmag-autopilot-rollout" >}})。
- 社区：[CIAOPS：启用指南]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-24-how-to-enable-copilot-autopilot" >}})（插件访问设置）；[新 Copilot 详解]({{< relref "/docs/microsoft-autopilot/sources/community/2026-09-27-new-copilot-explained-empowering-cloud" >}})（插件注册表）；[向 Frontier 推出]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-17-autopilot-frontier-rollout-windowsforum" >}})；[Scout 企业部署治理]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-18-microsoft-scout-enterprise-deployment-governance" >}})（桌面版技能的供应链风险）。
