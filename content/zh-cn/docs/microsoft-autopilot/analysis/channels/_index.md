---
title: "Microsoft Autopilot：交互渠道"
linkTitle: "交互渠道"
weight: 50
analyzedAt: 2026-12-05
sourcesUntil: 2026-12-04
description: >
  截至 2026-12-04 的资料，Autopilot 在 Copilot 网页或桌面应用的 Home 导航中配置，日常沟通走 Teams 一对一私聊和邮件；它有自己的名称、头像、邮箱、日历、OneDrive 和 Entra 代理身份，在组织架构中显示为所有者的直属下属。Ignite 演示中同事可在 Teams 频道、群聊中 @提及它，但 12-03 的已知问题文档称群组场景「尚未完全支持」。一对一时可用所有者的身份，自主工作或与他人对话时只用自己的身份。移动端借 Microsoft 365 Copilot、Teams、Outlook 应用，没有消费级渠道。
---

## 概要

- 配置入口是 Copilot 网页（copilot.cloud.microsoft）或桌面应用的 Home 左侧导航，以 Autopilot 的名字出现，面板含 Overview、Activity、Routines、Settings；只能从 Copilot 主页创建，从「插件」「代理」页面创建会报错。
- 日常沟通走 Teams 一对一私聊（更新、提问、审批卡）和邮件：它有自己的邮箱，用户直接回复它发来的邮件就能批准或继续委派。Ignite 安全专场另举了 Word 评论串中 Autopilot 回复讨论的例子。
- 对同事：它有自己的名称、头像和邮箱，在 Copilot、Teams、Outlook 中与用户并列出现，在组织架构图中是所有者的直属下属。Microsoft 内部的说法是「不需要使用或学习一种新的交互范式」。
- 群组场景说法不一：Ignite 专场与 Mechanics 演示中同事在 Teams 频道 @提及它、由它约会议，并称所有者须同在该群聊或频道、别人单独找它只能约时间；12-03 的已知问题文档则称他人给 Autopilot 发消息、把它加入群聊或频道都「尚未完全支持」，建议在一对一聊天中提出。
- 身份按场景分：一对一时它可以用所有者的身份，自主工作或与他人对话时「只能以自己的身份行动」；读日历等操作用代表所有者的授权。
- 移动端没有独立 App，用 iOS/Android 上的 Microsoft 365 Copilot、Teams、Outlook；Shahine 演示了用 iPhone 的操作按钮语音委派。没有短信、iMessage、WhatsApp 等消费级渠道。

## 入口一览

| 入口 | 用途 | 来源 |
| --- | --- | --- |
| Copilot 网页或桌面应用 Home 导航 | 创建、配置、查看活动；面板含 Overview、Activity、Routines、Settings | [Autopilot 概述]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-overview" >}})、[Autopilot 入门]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-get-started" >}})、[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}}) |
| Teams 一对一私聊 | Autopilot 主动联系用户：更新、提问、需批准的决定；审批卡也出现在这里 | [Autopilot 要求]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-requirements" >}})、[Autopilot 入门]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-get-started" >}})、[Autopilot 审查操作]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-approval" >}}) |
| 邮件 | 有自己的邮箱，可把简报等用邮件发给用户，回复即继续对话或批准 | [Tech Community 博文]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-trusted-personal-teammate" >}})、[TestingCatalog 11-17]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-17-testingcatalog-autopilot-launch" >}})、[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}}) |
| Teams 群聊、频道、会议 | 同事 @提及；用户把工作委派给它；产品页称可把它带进 Teams 的聊天和会议；已知问题文档称尚未完全支持 | [Ignite 新闻手册]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-ignite-2026-book-of-news" >}})、[Tech Community 博文]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-trusted-personal-teammate" >}})、[Autopilot 产品页]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-autopilot-product-page" >}})、[文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}}) |
| Word 评论串 | 在文档评论中回复讨论（安全专场举例） | [Ignite 专场：信任 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-18-trusting-autopilot-at-scale" >}}) |
| 移动端 | iOS/Android 上的 Microsoft 365 Copilot、Teams、Outlook 应用 | [Autopilot 入门]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-get-started" >}})、[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})、[Autopilot 常见问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-faq" >}}) |

场景页举例：把简报投递到 Teams、在 Teams 讨论串中跟进负责人、起草并发布回复，已发布的回复对能看到讨论串的人可见（[Autopilot 场景]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-scenarios" >}})）。11-17 专场的差旅演示中，Sebastian 从自己的收件箱给 Shahine 发邮件请他做决定，Shahine 直接点「发送」回复，称「能通过邮件把工作委派给 AI 智能体真是太好了」（[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})）。同一场中 Shahine 演示了把 iPhone 的「操作」按钮接到 Sebastian 上语音下达任务（[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})），此前只有 TestingCatalog 对他推文的转述（[TestingCatalog 11-17]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-17-testingcatalog-autopilot-launch" >}})）。用户还可以直接让 Autopilot 把反馈转给产品团队（[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})）。

Mechanics 演示的 Copilot 应用界面：左侧有 Autopilot 入口，右侧栏列出处理中的文件、例程、最近对话、它在 Teams 频道中的互动和共享的邮件往来；创建时选形状、颜色并命名（[Autopilot 实机演示]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-20-autopilot-mechanics-demo-evo-atlas" >}})）。已知问题文档提醒，在「插件」或「代理」页面看到 Autopilot (Frontier) 不代表已启用，从这些页面创建会报「出了点问题」，须从 Copilot 主页创建（[文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}})）。

## 自己的名字、邮箱，以及经理

应用卡写明 Autopilot「有自己的名称、头像和电子邮件地址」，在 Copilot、Teams、Outlook 中与用户并列出现，让同事区分它的工作（[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})）；概述页称它另有自己的日历（[Autopilot 概述]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-overview" >}})）。Inside Track 称每个 Autopilot 是 Entra 中真实的代理用户，有自己的 Outlook 邮箱和 OneDrive，并把所有者列为经理，「因此它会显示为该员工的一名直属下属」（[内部推广 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-19-autopilot-personal-agent-era-inside-track" >}})）；Mechanics 演示中新建的 Atlas「在组织架构图中向 Elvia 汇报」（[Autopilot 实机演示]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-20-autopilot-mechanics-demo-evo-atlas" >}})）。用户可在 Microsoft 365 个人资料的「联系人 > 助手」字段把它设为助手，该字段由管理员控制，设置本身不授予权限（[Autopilot 常见问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-faq" >}})）。审批卡把组织外的收件人标为「外部」（[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})、[Autopilot 审查操作]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-approval" >}})）。

Microsoft Teams 首席产品经理 Alex Weingart 的说法是，在 Teams 或 Outlook 中像对真人一样把工作交给它，「你不需要使用或学习一种新的交互范式」（[内部推广 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-19-autopilot-personal-agent-era-inside-track" >}})）。场景页写明 Autopilot 以自己的身份发送跟进消息，收件人能看出来自谁的 Autopilot（[Autopilot 场景]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-scenarios" >}})）。社区作者建议启用前告知可能收到智能体邮件的客户与供应商（[启用前核查]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-18-autopilot-what-to-check-first" >}})）；Holger Imbery 12 月修订版称，Autopilot 一旦在频道发帖或给利益相关方发邮件，对方会把它看作在替所有者发声（[把 Autopilot 当新员工]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-26-autopilot-identity-manager-new-hire" >}})）。

## 群组场景：演示与已知问题不一致

| 来源 | 说法 |
| --- | --- |
| Tech Community 博文（11-17） | 别人可以在 Teams 里和 Sebastian 说话约 Shahine 的时间；他也在群聊和频道中把工作委派给它（[Tech Community 博文]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-trusted-personal-teammate" >}})） |
| Ignite 专场（11-17） | 同事在 Teams 频道向 Sebastian 提问，它按联系人知识回答、按日历偏好约时间，把「加 Daron 进通话」升级给 Shahine 批准；规则是「今天你必须和你的 Autopilot 一起在团队、频道或群聊中」，「唯一允许别人在没有你的情况下与你的 Autopilot 对话的时候是安排日程」；所有者可限制谁能和它说话，也可让它「别在这里互动了」（[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})） |
| Mechanics 演示（11-20） | 「发布准备」Teams 对话中用户 @Evo 让它整理文档、约电话会，Evo 回复下午 3:30 大家都合适，确认后发出会议邀请（[Autopilot 实机演示]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-20-autopilot-mechanics-demo-evo-atlas" >}})） |
| 已知问题文档（12-03） | Autopilot 为所有者的一对一聊天而设计；他人给你的 Autopilot 发消息、把它加入群聊/频道/会议聊天「尚未完全支持，可能无法按预期工作」；要对群组对话采取行动，在一对一聊天中提出（[文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}})） |

Maxime Hiez 11-21 已指出这一分歧：微软博客与新闻手册称可在群聊、频道提及同事的 Autopilot，Learn 只写与负责人的私人一对一对话，「在 Learn 定稿之前，这一点尚无定论」（[Autopilot 预览与治理缺口]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-21-copilot-autopilot-workspaces-frontier" >}})）。

推断：「尚未完全支持」与「所有者须在场」两种说法并不互斥——专场描述的是有限的规则，已知问题文档把整个群组场景标成不保证可用。截至 12-03，群组协作更接近演示中的能力，而非 Frontier 客户可依赖的功能。

Autopilot 之间的协作也没有推出。专场中 Karl Moukarzel 称「多人协作（multi-player）今天不推出是有原因的」：让 Autopilot 互相交谈时，它们有时「没完没了地说个不停」；内部有一个叫 Lobster Roast 的 Teams 频道，几个 Autopilot 在里面互相调侃，「有点费 token」（[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})）。新闻手册称团队「即将」可以把个人 Autopilot 带入 Copilot Workspaces（[Ignite 新闻手册]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-ignite-2026-book-of-news" >}})），Copilot 博客称 Workspaces 中 Autopilot 可领任务（[Copilot 博客 Ignite 2026]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-copilot-at-ignite-2026" >}})）；Ars Technica 记录了 Nadella 的说法，Workspaces 让 AI「成为真正的多人体验」，并称很快可以把个人 Autopilot 带入（[Ars Technica 11-18]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-18-copilot-new-os-for-work" >}})）。

## 以谁的名义

11-17 专场中 Daron Spektor 的说法：「当你与它一对一对话时，它在与你对话时实际上可以使用你的身份。当它自主工作或别人与它对话时，它只能以自己的身份行动。」（[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})）FAQ 称身份与操作账户「相关但不同」：有些操作用 Autopilot 自己的身份，有些用代表用户获得的授权访问，例如用用户的权限读日历、以自己的身份与同事沟通；独立身份不意味着不受限的访问（[Autopilot 常见问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-faq" >}})）。管理员文档举例以自身身份发 Teams 消息，并说明执行访问由实际执行的账户、资源、操作和策略决定，专用身份不绕过检查（[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})）。两类操作在审计日志中分别记在 Autopilot 名下和所有者名下，见[安全]({{< relref "/docs/microsoft-autopilot/analysis/security" >}})。

发布前原型就有自己的 Entra ID、Exchange 邮箱与 Teams 在线状态（[GeekWire 05-04]({{< relref "/docs/microsoft-autopilot/sources/media/2026-05-04-geekwire-openclaw-team-personal-assistant" >}})）；6 月 Scout 预览的消息中心通告则写「使用用户身份进行操作」（[消息中心 MC1332811]({{< relref "/docs/microsoft-autopilot/sources/official/2026-06-02-mc1332811-introducing-scout" >}})）。Kesslernity 指出 Scout 桌面版有自己的聊天界面，发布公告把 Teams 描述为入口，实际发布的应用中 Teams 只是数据来源之一（[Scout 企业部署治理]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-18-microsoft-scout-enterprise-deployment-governance" >}})）。

UC Today 认为 Ignite 上「每个智能体都进了 Teams」，在频道里出现已不特殊，区别在于智能体向谁负责，而 Autopilot 是唯一有独立目录身份和具名管理者的（[UC Today]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}})）。

## 资料缺口

- 群组场景何时正式支持；他人在所有者不在场时能让它做什么（专场只说约时间）。
- Teams 会议中 Autopilot 能做什么（产品页提到「会议」，没有细节）。
- 带入 Workspaces 与多个 Autopilot 协作的上线时间。
- 与组织外联系人往来邮件的限制。

## 主要资料

- 官方：[Autopilot 概述]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-overview" >}})、[Autopilot 入门]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-get-started" >}})、[Autopilot 要求]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-requirements" >}})、[Autopilot 常见问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-faq" >}})（入口与移动端）；[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})（邮件委派、群组规则、身份、多人协作）；[文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}})（群组场景未完全支持、创建入口）；[Autopilot 实机演示]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-20-autopilot-mechanics-demo-evo-atlas" >}})（界面与 Teams 演示、组织架构）；[内部推广 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-19-autopilot-personal-agent-era-inside-track" >}})（直属下属、交互范式）；[Ignite 专场：信任 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-18-trusting-autopilot-at-scale" >}})（Word 评论串）；[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})、[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})、[Autopilot 审查操作]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-approval" >}})（名称、邮箱、身份分工）；[Autopilot 场景]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-scenarios" >}})、[Tech Community 博文]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-trusted-personal-teammate" >}})、[Autopilot 产品页]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-autopilot-product-page" >}})、[Ignite 新闻手册]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-ignite-2026-book-of-news" >}})、[Copilot 博客 Ignite 2026]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-copilot-at-ignite-2026" >}})（Teams 与邮件用例、Workspaces）；[消息中心 MC1332811]({{< relref "/docs/microsoft-autopilot/sources/official/2026-06-02-mc1332811-introducing-scout" >}})。
- 媒体：[Ars Technica 11-18]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-18-copilot-new-os-for-work" >}})（Workspaces）；[TestingCatalog 11-17]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-17-testingcatalog-autopilot-launch" >}})、[GeekWire 05-04]({{< relref "/docs/microsoft-autopilot/sources/media/2026-05-04-geekwire-openclaw-team-personal-assistant" >}})。
- 社区：[Autopilot 预览与治理缺口]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-21-copilot-autopilot-workspaces-frontier" >}})（群组场景分歧）；[启用前核查]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-18-autopilot-what-to-check-first" >}})、[把 Autopilot 当新员工]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-26-autopilot-identity-manager-new-hire" >}})（告知收件人）；[Scout 企业部署治理]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-18-microsoft-scout-enterprise-deployment-governance" >}})。
- industry：[UC Today]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}})（Teams 中各家智能体的身份对比）。
