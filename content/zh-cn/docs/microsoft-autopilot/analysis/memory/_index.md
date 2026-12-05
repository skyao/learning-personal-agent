---
title: "Microsoft Autopilot：记忆与上下文"
linkTitle: "记忆与上下文"
weight: 20
analyzedAt: 2026-12-05
sourcesUntil: 2026-12-04
description: >
  截至 2026-12-04 的资料，Autopilot 的上下文来自用户已有权限内的 Microsoft 365 数据，首次设置时熟悉过去 30 天的邮件、会议、聊天和文件，并先给出「这是我对你的了解」供用户纠正；记忆分对话、个人、工作区三类，以文件形式存在用户 OneDrive 的 lobster.repo（Git 仓库）中，可查看、修正、删除、导出，但不能关闭（12-03 已知问题文档再次确认）。群组场景只用共享空间的上下文；管理员能导出不能删除，批量与离职删除要找微软支持。
---

## 概要

- 数据来源是用户 Microsoft 365 账户本来就能访问的 Teams、Outlook、OneDrive、SharePoint 内容，经 Microsoft IQ / Work IQ 获取，不需手动连接；Autopilot 不扩大用户的访问范围。
- 首次设置时，Autopilot 熟悉用户有权访问的过去 30 天邮件、会议、聊天和文件，期间不发送或更改任何内容；就绪后给出它推断的人员、职责和周期性承诺，官方要求「将这份档案视为初稿」。Ignite 专场称这一步借助内部的 Substrate，并计划加入「梦想」「学习」一类持续调整机制。
- 记忆分三类：对话记忆、关于所有者的个人记忆、工作区记忆；以 MEMORY.md、USER.md、每日笔记等文件形式存在，统一放在用户 OneDrive 中名为 `lobster.repo` 的 Git 仓库里，因此租户对 OneDrive 的数据驻留与 DLP 策略同样适用。
- 用户可查看、修正、删除、导出记忆，但记忆不能关闭（12-03 已知问题文档列为当前限制）；删除对话不删记忆，忘记记忆也不删旧消息和导出文件；管理员只能导出，批量与离职删除须经微软支持。
- 一对一对话可用所有者的上下文，群组场景只用该共享空间的上下文和较窄的工具，防止私人信息流入多人对话。
- 训练方式以口头反馈为主：专场主讲人的 Autopilot 一次被纠正后记住「早上 8:00 前不订会」；微软 IT 经理把每次经核实的纠正固化为长期规则。
- 官方反复声明记忆「不是完整回忆，也不是访问数据的权限」。

## 上下文：用户已有的 Microsoft 365 权限

应用卡写明 Autopilot 通过可用工具使用用户有权访问的 Teams、Outlook、OneDrive、SharePoint 信息，「不会扩大用户对 Microsoft 365 数据的访问范围」（[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})）。Tech Community 博文与 TestingCatalog 称它建立在 Microsoft IQ 之上，不需要手动连接工具（[Tech Community 博文]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-trusted-personal-teammate" >}})、[TestingCatalog 11-17]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-17-testingcatalog-autopilot-launch" >}})）；Copilot 博客称它由 Work IQ 驱动，在现有权限范围内理解组织如何运作（[Copilot 博客 Ignite 2026]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-copilot-at-ignite-2026" >}})）。

社区作者在 Scout 时期就提醒，用户能触及的一切都会被智能体遍历，SharePoint 的过度共享会因此暴露（[CIAOPS]({{< relref "/docs/microsoft-autopilot/sources/community/2026-10-27-ciaops-scout-now-autopilot" >}})）。

## 首次设置：读过去 30 天

产品页称首次设置时，Autopilot 针对用户已有访问权限的过去 30 天邮件、会议、聊天和文件进行熟悉，了解优先级、偏好和工作风格，期间不发送或更改任何内容（[Autopilot 产品页]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-autopilot-product-page" >}})）；Redmondmag 所引演示说法相同（[Redmondmag]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-20-redmondmag-autopilot-rollout" >}})）。入门页称就绪后用户审阅它推断出的人员、职责和周期性承诺，可确认（Looks good）、修改或重置（[Autopilot 入门]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-get-started" >}})）。

## 三类记忆，存在 lobster.repo

记忆页与管理员文档列出三类记忆：对话记忆、关于用户的个人记忆、针对其工作的工作区记忆（[Autopilot 记忆]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-memory" >}})、[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})）。记忆以文件形式存在，如 MEMORY.md、USER.md、每日笔记，「文件名和可用记录在预览期间可能变化」；用户可要求它展示保存的内容及来源（[Autopilot 记忆]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-memory" >}})）。

「Autopilot 把你的记忆和会话保存在 OneDrive 中一个名为 lobster.repo 的文件里」，内部是含历史版本的 Git 仓库；Windows 上的导出脚本可下载最新文件、完整 Git 历史和说明文件（[Autopilot 记忆]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-memory" >}})、[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})）。对话和个人工作保存在用户 OneDrive，任务临时文件完成后不保留（[Autopilot 常见问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-faq" >}})、[使用 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-use" >}})）。

推断：`lobster.repo` 沿用了发布前原型 Lobster 的名字（[GeekWire 05-04]({{< relref "/docs/microsoft-autopilot/sources/media/2026-05-04-geekwire-openclaw-team-personal-assistant" >}})、[OpenClaw 进入企业]({{< relref "/docs/microsoft-autopilot/sources/official/2026-06-02-openclaw-goes-enterprise-scout" >}})），MEMORY.md、USER.md 的文件式记忆也与 OpenClaw 一类开源智能体的做法相近；文档虽不再提 OpenClaw，存储结构仍可见其来源。

## 查看、修正、删除、导出

| 操作 | 做法与限制 | 来源 |
| --- | --- | --- |
| 查看、修正、删除 | Settings > Memory >「Review what [name] knows」；或在私人对话中要求展示、修正、忘记（如「忘掉我正在做 Project X」） | [Autopilot 记忆]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-memory" >}})、[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}}) |
| 关闭 | 本版本无法关闭；Microsoft 365 Copilot 的个性化设置不适用 | [Autopilot 记忆]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-memory" >}})、[Autopilot 常见问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-faq" >}})、[消息中心 MC1557730]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-mc1557730-autopilot-frontier" >}}) |
| 删除对话 | 列表中删除只移出列表，存储记录保留；要永久删须让它删除指定会话并确认；删除对话不删记忆 | [Autopilot 记忆]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-memory" >}}) |
| 忘记记忆 | 不删除更早的聊天消息或导出文件 | [Autopilot 记忆]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-memory" >}})、[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}}) |
| Teams 中改消息 | 编辑或删除消息会同步到 Autopilot 的对话副本 | [Autopilot 记忆]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-memory" >}})、[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}}) |
| 导出 | 记忆或对话导出为 JSON 存到 OneDrive，保存需经批准卡；导出是快照，可能不带敏感度标签 | [Autopilot 记忆]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-memory" >}})、[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}}) |

应用卡区分了几种记录：工作上下文、对话历史、已保存记忆、导出文件互不相同；「记忆不是完整回忆，也不是访问数据的权限」，记忆和技能指令不授予权限（[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})）。删除的合规口径与管理员导出见[隐私]({{< relref "/docs/microsoft-autopilot/analysis/privacy" >}})。

十月汇总提到 Purview 数据生命周期管理可为 Microsoft Copilot 记忆配置保留（[Copilot 十月新功能]({{< relref "/docs/microsoft-autopilot/sources/official/2026-10-30-whats-new-copilot-october-2026" >}})），而管理员文档称 eDiscovery 与保留不适用于 Autopilot 会话（[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})）。推断：Copilot 通用记忆的保留策略不覆盖 Autopilot 的 lobster.repo。

## 「也需要忘掉」

发布前的官方对谈中，Jakob Werner 描述分层记忆：常用的相关性上升，不用的随时间消退，而不是无限增长的日记；Omar Shahine 以孩子年龄不更新为例，说明事实需随时间变化（[OpenClaw 进入企业]({{< relref "/docs/microsoft-autopilot/sources/official/2026-06-02-openclaw-goes-enterprise-scout" >}})）。这是设计理念，现有文档没有说明消退机制是否实现。

## 首次入职：先说「这是我对你的了解」

Ignite 专场（11-17）中，Adam Sheppard 称微软内部有一个叫 Substrate 的系统，对用户的工作、项目和常合作的人有详细了解，因此 Autopilot 首次入职时「不必从零开始」：第一次互动就是说「这是我对你的了解，这些都是，你看对了吗？」，给用户立即纠正的机会；团队「正在加入梦想（dreaming）、学习（studying）之类的东西」，按观察持续调整（[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})）。入门页对应的步骤是审阅推断出的档案，「将其视为初稿」，确认无误后选「Looks good」，或在依赖前修正、重置（[Autopilot 入门]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-get-started" >}})）。Mechanics 演示中新建的 Atlas 先梳理用户的工作承诺、协作者和工作模式，再提出计划（[Autopilot 实机演示]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-20-autopilot-mechanics-demo-evo-atlas" >}})）。

主讲人 Omar Shahine 称最简单的训练方式是「直接和它说话」，他点「转录」说上几分钟；他的 Autopilot Sebastian 已用六个月，有一次被同事说服在早上 7:00 订了会，他反馈「永远不要在早上 8:00 之前给我订会」后，这成为固定偏好（[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})）。微软 IT 经理 Desmond Lam 的做法类似：把每一条经核实的纠正固化为长期运行规则，让同类错误不再重复（[五条智能体工作流建议]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-five-tips-building-ai-agent-workflows" >}})）。

## 一对一与群组的上下文边界

Inside Track 写明，智能体初始权限为零，不自动继承发起人的群组与权限；一对一交互时可用发起人的上下文，群组场景以自己的身份运行，仅限该共享空间可用的上下文与工具，目的是防止私人信息流入多人对话（[内部推广 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-19-autopilot-personal-agent-era-inside-track" >}})）。12-03 的已知问题文档同样把「群组场景未完全支持」列为当前限制，称 Autopilot 是为所有者的一对一对话设计的个人智能体（[文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}})）。Holger Imbery 担心跨数周的记忆「会让信息以用户意想不到的方式在任务之间流动」，所有者必须知道如何检查（[把 Autopilot 当新员工]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-26-autopilot-identity-manager-new-hire" >}})）。

## 存在 OneDrive 的后果

安全专场称记忆经 Work IQ 存在 OneDrive，「如果你的公司对 OneDrive 有策略」，如地理存放位置和数据丢失防护，它们对智能体创建的内容同样适用（[Ignite 专场：信任 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-18-trusting-autopilot-at-scale" >}})）；跟进专场也说它创建和记住的内容存在租户内的 OneDrive（[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})）。Microsoft 365 智能体资源文档称受支持的智能体获得对专属邮箱、日历和 OneDrive 工作区的持久访问（[智能体资源]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-m365-resources-for-agents" >}})）。社区启用指南转述官方说明：管理员可用导出脚本导出，脚本需临时访问用户的 OneDrive；批量删除或离职用户的数据删除要通过微软支持（[CIAOPS：启用指南]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-24-how-to-enable-copilot-autopilot" >}})、[把 Autopilot 当新员工]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-26-autopilot-identity-manager-new-hire" >}})）。

记忆也影响成本：Copilot Credits 许可指南写明 Autopilot 为理解工作参考的邮件、文件、会议与聊天越多，消耗的额度越多（[许可指南]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-copilot-credits-guide-autopilot-pricing" >}})）。

## 资料缺口

- 记忆的数量上限；「梦想」「学习」等调整机制和消退机制是否实现。
- 30 天初始熟悉读取的具体范围，是否可排除某些邮箱或站点；Substrate 为 Autopilot 提供哪些数据。
- 群组场景开放后记忆如何隔离。
- Microsoft IQ / Work IQ 为 Autopilot 索引的范围与刷新频率。

## 主要资料

- 官方：[Autopilot 记忆]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-memory" >}})、[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})（三类记忆、lobster.repo、删除与导出）；[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})、[Autopilot 常见问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-faq" >}})、[使用 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-use" >}})、[消息中心 MC1557730]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-mc1557730-autopilot-frontier" >}})、[文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}})（不可关闭、记忆不是权限、已知限制）；[Autopilot 产品页]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-autopilot-product-page" >}})、[Autopilot 入门]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-get-started" >}})（30 天初始熟悉、就绪审阅）；[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})、[Autopilot 实机演示]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-20-autopilot-mechanics-demo-evo-atlas" >}})（入职与口头训练）；[内部推广 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-19-autopilot-personal-agent-era-inside-track" >}})（一对一与群组）；[Ignite 专场：信任 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-18-trusting-autopilot-at-scale" >}})、[智能体资源]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-m365-resources-for-agents" >}})（OneDrive 策略适用）；[五条智能体工作流建议]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-five-tips-building-ai-agent-workflows" >}})（纠正固化为规则）；[许可指南]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-copilot-credits-guide-autopilot-pricing" >}})（上下文与额度）；[Copilot 博客 Ignite 2026]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-copilot-at-ignite-2026" >}})、[Tech Community 博文]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-trusted-personal-teammate" >}})、[Copilot 十月新功能]({{< relref "/docs/microsoft-autopilot/sources/official/2026-10-30-whats-new-copilot-october-2026" >}})；[OpenClaw 进入企业]({{< relref "/docs/microsoft-autopilot/sources/official/2026-06-02-openclaw-goes-enterprise-scout" >}})（遗忘的设计理念）。
- 媒体：[Redmondmag]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-20-redmondmag-autopilot-rollout" >}})、[TestingCatalog 11-17]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-17-testingcatalog-autopilot-launch" >}})、[GeekWire 05-04]({{< relref "/docs/microsoft-autopilot/sources/media/2026-05-04-geekwire-openclaw-team-personal-assistant" >}})。
- 社区：[CIAOPS]({{< relref "/docs/microsoft-autopilot/sources/community/2026-10-27-ciaops-scout-now-autopilot" >}})；[CIAOPS：启用指南]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-24-how-to-enable-copilot-autopilot" >}})、[把 Autopilot 当新员工]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-26-autopilot-identity-manager-new-hire" >}})（管理员导出与删除、跨任务流动）。
