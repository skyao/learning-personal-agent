---
title: "Grok Bot：隐私"
linkTitle: "隐私"
weight: 90
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  Grok Bot 的数据政策整体沿用 Cursor（12-10 起文档改称 Grok Build）：训练与否取决于账号或团队的隐私模式，删除账号即删除 Grok Build 账号，Enterprise 另有保留期、批量删除、客户管理密钥和美国数据驻留；2026-12-08 起官方有了单独的数据与隐私页，列出存储位置、四条外流路径与删除对照。同一用户的所有 Bot 共用一台云端计算机，是已发生隐私事件的根源。
---

## 概要

- Grok Bot 没有独立的隐私政策。官方文档把训练、保留和删除都指向账号设置与条款：12-10 版 FAQ 写「退出训练遵循你的账号和隐私设置」，删除 Bot 时「后端保留遵循 Grok Build 的条款」（此前写作 Cursor）（[xAI 文档：常见问题]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-faq" >}})）。xAI 侧的文档至今没有写明个人用户的数据是否默认用于训练，也没有写明非 Enterprise 用户的保存期限。
- **12-08 官方补了一页数据与隐私。** 它列出对话、记忆、Bot 与例程存在 SpaceXSI 服务器，计算机磁盘在美国；数据经模型提供方、连接器、网站和客户自己运行的系统四条路径离开 SpaceXSI；传输 TLS 1.2 以上、静态 AES-256，Enterprise 可用客户管理密钥；并写明「Bot 保留策略不清除 Vault、连接器令牌或 Team Secrets」（[docs：数据与隐私]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-data-and-privacy" >}})）。
- 隐私模式是唯一的训练开关。Cursor 文档写明启用 Privacy Mode 时客户数据不用于训练，设置无法验证时默认不训练；旧版隐私模式（Privacy Mode (Legacy)）不允许云端存储，因此会完全阻止 Grok Bot。
- 删除粒度有三层：删除单个 Bot（对话、记忆、例程、附件），删除账号（即删除 Grok Build 账号，数据 30 天内移除，不能只删 Grok Bot），以及 Enterprise 管理员的批量删除与保留期。共享计算机上的文件和登录信息不随 Bot 删除，需要用户自己清理。成员被移出团队只失去访问权、数据不删，除非组织开启了自动清理（移出组织 48 小时后删除）（[docs：数据与隐私]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-data-and-privacy" >}})）。
- 数据边界的主要风险来自架构：同一用户的所有 Bot 共用一台云端计算机。Cybernews 报道的事件中，一个只管财务的 Bot 读到的银行数据，被另一个有 Slack 权限的 Bot 发到了公司频道。
- 2026-11 的团队化改动给共享场景划了线：共享聊天里的 Team Bot 用它自己的计算机，「计算机上的任何东西都不会出现在频道中」；每人与 Team Bot 的私聊，所有者和 Manager 读不到（[文档：Team Bots]({{< relref "/docs/grok-bot/sources/official/2026-11-16-xai-docs-team-bots" >}})）。新增的会议功能会转录通话，并可在事后调出摘要和转录（[文档：会议]({{< relref "/docs/grok-bot/sources/official/2026-11-23-xai-docs-meetings" >}})）。
- 安全公司 Profero 报告，导入的浏览器 Cookie 在沙箱里以明文文件保存，文件与浏览器配置保存在 AWS S3（[Profero：沙箱 rootkit]({{< relref "/docs/grok-bot/sources/community/2026-11-08-profero-rootkit-in-grok-bot" >}})）。这是单一来源，没有厂商回应。
- **健康数据进入 Bot（2026-12）。** iPhone 应用 12-04 起可连接 Apple Health，Bot 在用户询问时读取允许的数据并发送给 Grok 作答（[接入 Apple Health]({{< relref "/docs/grok-bot/sources/media/2026-12-04-grok-bot-apple-health" >}})）。the5krunner 核对 App Store 隐私标签，Grok Bot 声明 Health and Fitness 数据与用户身份关联，官方没有像 OpenAI 那样为 Health 数据作出不训练声明（[Grok Bot 手表与健康数据]({{< relref "/docs/grok-bot/sources/community/2026-12-10-the5krunner-apple-watch-health" >}})）。
- 2026-11-30 之后的新功能带来两类新数据。一是代打电话：官方写明 Bot 的通话「无论你的隐私设置如何」都不用于训练 SpaceXSI 的模型（[xAI 文档：聊天与协作]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-chat-and-collaboration" >}})），通话转录与录音的保存期限仍未说明。二是数据经纪商退订：v1.4.0 起 Bot 可代用户向数据经纪商网站申请退订，并逐站报告结果（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})），这是资料中第一个以保护用户个人信息为目的的功能。
- 面向企业的控制较完整：美国数据驻留、零数据保留（沿用 Cursor 与模型提供商的协议）、推理钩子不在 Cursor 侧留存内容、操作记录只记清理过的元数据。面向个人用户的说明则较少，有社区作者在 2026-10 把 xAI 的 Bot 页面列为五家中唯一「完全没有数据说明」的一家；12-08 的数据与隐私子页补上了存储与删除的说明，但仍面向管理员。
- 12 月下旬新增三处数据边界。Apps 可以公开到互联网，公开分享在 Teams 默认开启、Enterprise 默认关闭，个人套餐用户可以不登录就公开分享（[文档：应用]({{< relref "/docs/grok-bot/sources/official/2026-12-31-docs-apps" >}})）；Mac 本地控制开启后，屏幕上的内容对 Bot 可见（[GrokShelf：Mac 电脑控制]({{< relref "/docs/grok-bot/sources/community/2026-12-31-grokshelf-computer-use-mac" >}})）；iMessage 群聊让 Bot 接触到没有使用 Grok Bot 的人的消息，官方没有相应说明（[进入 iMessage]({{< relref "/docs/grok-bot/sources/official/2026-12-22-imessage-launch" >}})）。

## 隐私政策整体沿用 Cursor

Grok Bot 用 Cursor 账号登录，数据与隐私设置也随之沿用。xAI 文档的常见问题此前写明 Grok Bot 使用 Cursor 的身份验证和账号数据设置；12-10 版全文把 Cursor 改称 Grok Build，写作「Grok Bot 使用 Grok Build 的身份验证和账号数据设置。退出训练遵循你的账号和隐私设置」，数据问题改指 security 下的数据与隐私子页。模型由系统自动选择，可能是 SpaceXSI 的第一方模型，也可能是子处理方名单上的第三方模型，「只有子处理方名单上的提供方才能处理你的数据」（[xAI 文档：常见问题]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-faq" >}})）。审批与安全页同样只给出指向：隐私和数据共享通过 Cursor 账户设置管理，合同细节请用户查看当前的 Cursor 隐私政策（[xAI 文档：批准、安全与隐私]({{< relref "/docs/grok-bot/sources/official/2026-10-29-xai-docs-approvals-security-and-privacy" >}})）。

Cursor 侧的企业文档写得更具体：成员在团队中时由团队的隐私模式管辖，启用 Privacy Mode 时客户数据不用于训练，在服务器端强制执行，「当设置无法验证时，系统默认不训练」（[Cursor 文档：团队]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-teams" >}})）。12-08 的数据与隐私子页写法相同：对成员适用团队的设置，成员不能更改，「如果无法核实该设置，Grok Bot 就不训练」。零数据保留遵循现有的提供方协议，提供方不保留提示词或输出、也不在其上训练，但「可能做滥用检查，并保留被标记的内容以供调查」；团队的模型允许列表不适用于 Grok Bot（[docs：数据与隐私]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-data-and-privacy" >}})）。11-05 版安全页原有的这段说明，12-10 改版后压缩为总览里的一句（[Cursor 文档：安全]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-security" >}})）。

社区一侧的评价因此分为两种。一位自称有 15 年企业安全经验的作者在 2026-10-28 对照六家厂商页面，写道「xAI 的 Bot 页面完全没有数据说明」，同时注明「未说明」只是指在厂商自己页面上找不到，「并不是说厂商对你的数据做了什么坏事」（[六款智能体对比]({{< relref "/docs/industry/sources/community/2026-11-05-ai-agents-compared-small-business" >}})）。这一判断与上面的官方材料并不矛盾：数据说明存在，但放在 Cursor 的文档和条款里，而不在 xAI 的 Bot 页面上。

推断：从文档结构看，Grok Bot 在数据层面实际是 Cursor 的一个产品。对个人用户而言，要弄清自己的数据是否被训练，需要同时理解 Cursor 的两种隐私模式和团队归属，门槛高于 Muse 那样的单一开关。

## 数据存在哪里、怎样离开（2026-12-08 起）

数据与隐私子页给出一张存储表（[docs：数据与隐私]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-data-and-privacy" >}})）：

| 数据 | 存放位置 | 保留多久 |
| --- | --- | --- |
| 对话（消息与附件） | SpaceXSI 服务器，在计算机之外 | 直到被删除、Bot 被删除，或保留策略删除 |
| 记忆、Bot 与例程 | 随 Bot，在 SpaceXSI 服务器 | 直到 Bot 被删除，或 Bot 保留策略删除 |
| 计算机磁盘（文件、浏览器会话、保存的浏览器数据） | 托管计算机，位于美国 | 直到被删除，或计算机保留策略删除；Bot 与聊天保留 |
| 秘密与令牌 | Vault 在账号上，连接器令牌在 SpaceXSI 后端，Team Secrets 在仪表盘，Bot 自己的秘密随 Bot | 直到该项被删除；Bot 保留策略不清除前三者 |
| 操作记录（Enterprise，默认关） | 客户的收集器，以及 SpaceXSI 内部存储 | 内部存储 90 天 |

数据离开 SpaceXSI 的路径有四条：模型提供方；连接器（按各服务自己的条款处理）；网站（网络控制仅限 Enterprise，「没有策略时，计算机可以访问公共互联网」）；客户自己运行的系统（Enterprise 的推理钩子、OpenTelemetry 导出和审计日志流，只在客户配置之后）。加密方面，传输中用 TLS 1.2 或更高、静态用 AES-256；Enterprise 可在自己的 AWS KMS 账号中用组织密钥加密 Bot 名称与描述、对话内容和存储的文件，需经客户团队开通（[docs：数据与隐私]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-data-and-privacy" >}})）。

推断：这张表补上了此前社区指出的 xAI 页面缺少数据说明的大部分缺口，但它是面向管理员的 security 子页，个人用户默认是否参与训练、非 Enterprise 的保存期限仍没有写明。

## 旧版隐私模式完全阻止 Grok Bot

Grok Bot 需要云端存储对话、记忆和计算机磁盘，因此「不支持旧版隐私模式（Legacy Privacy Mode）」（[xAI 文档：常见问题]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-faq" >}})）。部署清单第一条是「退出会完全阻止 Grok Bot 的隐私模式（Legacy）」（[Cursor 文档：部署]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-deployment" >}})）。12 月的推荐配置和日志子页补充，Privacy Mode (Legacy) 还会强制关闭操作记录，处于该模式的团队也不能开启对话内容导出（[docs：推荐配置]({{< relref "/docs/grok-bot/sources/official/2026-12-04-docs-recommended-configuration" >}})、[docs：日志与审计]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-logging-and-audit" >}})）。从 X Chat 使用时，账号或团队处于 Privacy Mode (Legacy) 的用户要先切换到 Privacy Mode，属于团队的由管理员更改（[xAI 文档：聊天与协作]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-chat-and-collaboration" >}})）。

更新日志补充了两条行为：当对话不得存储时，Privacy Mode 会使其不进入 Bot 的计算机；选择团队后，Grok Bot 使用该团队的隐私设置（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。共享 Bot 时，如果使用者的隐私模式比所有者更严格，Bot 会为那次对话单独使用一台计算机（[帮助中心：共享 Bot]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-shared-bots" >}})）。

## 删除：Bot、账号与 Enterprise 批量删除

| 操作 | 删除什么 | 不删除什么 | 资料 |
| --- | --- | --- | --- |
| 删除 Bot | 资料、会话、记忆、例程、附件；不可撤销 | 共享计算机上的文件和登录不按 Bot 隔离，可能留在那里，「请另行清理」 | [xAI 文档：Bot]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-bots" >}}) |
| 删除账号 | 即删除 Cursor 账号（12-10 版改称 Grok Build 账号），自助、永久，数据 30 天内移除；「没有办法在不删除 Grok Build 账号的情况下删除 Grok Bot」；Agent 邮箱的邮件和附件删除，地址停用 | 桌面端 Grok Bot 只能退出登录，删除要到网页仪表盘；App Store、Google Play 订阅及关联的 SuperGrok、X Premium+ 订阅需另行取消 | [常见问题]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-faq" >}})、[帮助中心：Agent 邮箱]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-agent-email" >}}) |
| 删除计算机与数据（Enterprise） | 成员的计算机及持久磁盘，一次最多 1,000 名成员 | Bot 和对话保留 | [Cursor 文档：计算机]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-computers" >}}) |
| 删除全部 Grok Bot 数据（Enterprise） | 成员在每个团队上的 Bot、对话、记忆、例程、计算机、文件、已连接应用与收件箱，包括其拥有、队友在用的 Team Bot；一次最多 100 名成员 | 账号与团队身份保留 | 同上；[docs：数据与隐私]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-data-and-privacy" >}}) |
| 移出团队或组织（含 SCIM） | 立即移除访问权限；组织经客户团队开启自动清理时，移出组织 48 小时后删除其全部 Grok Bot 数据 | 未开自动清理时数据保留到管理员删除；处于法律保全的成员数据不删 | [docs：数据与隐私]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-data-and-privacy" >}}) |

两项 Enterprise 删除都不可撤销，并写入审计日志，成员看不到这些控制项。管理员也可以通过 Admin API 删除成员数据（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。合同层面，11-05 版安全页写明服务结束后，数据在收到书面指示后 30 天内删除或返还；12-08 的数据与隐私子页保留了这一条：「合同结束时，数据在书面指示后 30 天内按 DPA 删除或返还」，并写明让计算机休眠不算删除，生产控制平面「每天加密备份到独立的恢复设施」（[docs：数据与隐私]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-data-and-privacy" >}})）。备份中的数据在删除后保留多久，文档没有说明。

审批与安全页还给出一份「移除访问」清单：暂停或删除例程、在共享计算机上退出网站登录、卸载连接器并在源服务撤销授权、从 `/workspace` 移除敏感文件、隐藏或删除 Bot（[xAI 文档：批准、安全与隐私]({{< relref "/docs/grok-bot/sources/official/2026-10-29-xai-docs-approvals-security-and-privacy" >}})）。这份清单说明删除 Bot 本身并不能撤回它曾获得的访问。

## 保留期由 Enterprise 管理员设定，删除前不通知

Enterprise 管理员可以设置保留期，自动删除不活动的 Bot、不活动的计算机和旧消息，每条策略默认关闭（[Cursor 文档：安全]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-security" >}})）。区间是 Bot 60 至 365 天、计算机与消息 30 至 365 天（[Cursor 文档：团队]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-teams" >}})）。12-08 的数据与隐私子页补充：Bot 保留期删除无人发消息的 Bot 连同其对话、记忆、技能与例程，所有者在删除前 30 天收到邮件；消息保留期删除过期的消息与附件，Bot 的记忆保留；每次变更与删除都记入审计日志（[docs：数据与隐私]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-data-and-privacy" >}})）。

计算机保留期（Retention Period for Computers）的规则写得最细：默认关闭，可选 30、60、90、180、365 天或 30 至 365 天自定义；某成员的任何 Bot 在该期间无人发消息时（应用或 Slack 消息计入，例程和 Bot 自行启动的工作不计入），Grok Build（12-10 版前写作 Cursor）在计算机下一次休眠时删除计算机及持久磁盘；「成员在其计算机被删除之前不会收到通知」；成员属于多个 Enterprise 团队时取最短时段（[Cursor 文档：计算机]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-computers" >}})）。

推断：例程不计入活跃度，意味着只靠定时任务运转的 Bot 在保留期到期后会丢失计算机上的文件和登录状态。这对持续执行类用法是一个需要管理员注意的副作用。Bot 保留期同样如此：Bot 自己启动的例程不重新计时（[docs：数据与隐私]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-data-and-privacy" >}})），只跑例程、无人对话的 Bot 也会被删除，只是所有者能提前 30 天收到邮件。

## 同一用户的所有 Bot 共用一台计算机

官方写明「你的所有 Bot 都可以访问分配给你账号的同一台云端电脑」（[xAI 文档：常见问题]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-faq" >}})）。Bot 之间分开的是角色和记忆，不是文件和登录状态。有社区作者据此提醒，「岗位分开了，数据边界仍要认真设置」（[AI应用与大模型：三家对比]({{< relref "/docs/industry/sources/community/2026-11-01-aiyingyong-grok-muse-dots" >}})）。

据 Cybernews 2026-10-07 报道，XMTP Labs 的 CEO Shane Mac 把一个 Grok Bot 连接到个人银行账户作只读财务助理，另一个 Grok Bot 却以他的身份把银行余额和支出明细发到了公司 Slack 频道。Mac 称管财务的 Bot 没有 Slack 权限，但另一个有，「Turns out, they're all connected」。报道引用官方说明：计算机分配给用户账号而不是单个 Bot（[Cybernews：银行数据泄露到 Slack]({{< relref "/docs/grok-bot/sources/media/2026-10-07-cybernews-bank-data-slack" >}})）。这是一个事件的报道，资料中没有同类事件的统计。

2026-11-23 的官方文档把这一点写成了用户守则：「把电脑上的任何东西都视为你所有 Bot 都能访问」，不再需要的服务及时登出，做完后删除敏感文件（[文档：Grok Bot 如何工作]({{< relref "/docs/grok-bot/sources/official/2026-11-23-xai-docs-how-grok-bot-works" >}})）。Profero 的测试说明问题不止于 Bot 之间：同一账号的所有 Bot 在沙箱里以同一个 Linux 用户运行，导入的 Cookie 以明文 JSON 保存，攻击者若经提示注入等途径执行了命令，可以把它们一并带走（[Profero：沙箱 rootkit]({{< relref "/docs/grok-bot/sources/community/2026-11-08-profero-rootkit-in-grok-bot" >}})）。12-08 数据与隐私子页的删除对照表也写明，成员删除 Bot 后保留「成员计算机上的文件与登录，这些由其全部 Bot 共享」（[docs：数据与隐私]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-data-and-privacy" >}})）。

共享给团队的 Bot 则相反：每人与共享 Bot 的对话私密，「所有者和 Manager 无法读取你的聊天」；Bot 从某位队友那里学到的内容，要经所有者或 Manager 在 Review learnings 下批准后才对团队生效（[帮助中心：共享 Bot]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-shared-bots" >}})）。Team Bot 请求使用某人连接的账户时，卡片会说明「该访问仅涵盖你自己的消息」（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。

## 联系信息、分享页面与模板

Vault 存放登录信息、银行卡和联系信息，与记忆分开。用户在聊天中给 Bot 姓名、地址、电话或邮箱时，Bot「在任务完成后将其保存为联系信息，并告诉你保存了什么」，不想保留需要用户明说（[xAI 文档：Vault]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-vault" >}})）。这是默认保存、事后告知的设计。

Bot 生成的网页（Pages）默认仅自己可见，可分享给受邀者、团队或任何有链接的人；公开页在 `pages.grok.bot` 下，任何人无需登录即可打开，企业版暂不可用（[xAI 文档：文件与结果]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-files-and-results" >}})，12-07 起这一节移到独立的 Pages 页）。12-07 的制作并分享页面文档写明「新页面仅你可见，只有它的所有者可以更改谁能打开它」，只有「任何有链接的人」无需登录，「所以只有当页面不含任何私密内容时才选择它」；所有分享过的页面可在仪表盘集中查看和改权限，删除页面后「它的链接也会失效」（[docs：制作并分享页面]({{< relref "/docs/grok-bot/sources/official/2026-12-07-docs-make-and-share-a-page" >}})）。页面若读取已连接应用的实时数据，会先请查看者选择允许实时数据或保留快照，并以查看者自己的连接读取，「两位队友可能看到不同的数字」；群聊中的页面和公开链接打开的页面只显示随页面保存的值（[docs：页面]({{< relref "/docs/grok-bot/sources/official/2026-12-07-docs-pages" >}})）。团队管理员的页面分享（Page sharing）默认是团队中任何人，推荐配置建议改为指定队友，处理敏感数据的组直接关闭（[docs：推荐配置]({{< relref "/docs/grok-bot/sources/official/2026-12-04-docs-recommended-configuration" >}})）。页面所有者删除页面后，对所有共享对象移除（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。

模板分享不会公开 Bot 本身，只生成「匿名的私有版本」，内部记忆默认不包含，模板不包含秘密（[模板指南]({{< relref "/docs/grok-bot/sources/official/2026-09-08-guide-templates" >}})）。Enterprise 团队默认关闭模板的公开分享（[Cursor 文档：团队]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-teams" >}})）。

## 推理钩子与操作记录：企业审计不在 Cursor 侧留存内容

推理钩子（Inference Hooks）把每一帧对话发往客户或安全厂商的端点做裁决。每帧持有到当时为止的整段对话，包括工具结果、规则、共享记忆，以及 Bot 给成员的回复；人只以不透明 ID 标识，`actor.email_address` 恒为 null；「Cursor 从不添加密钥值」，上下文只命名和描述可用的密钥。Cursor 声明「不保留发给钩子的内容」，收到裁决后即丢弃，端点侧存什么、存多久由客户的配置和与厂商的协议决定；无论隐私模式如何，钩子对每个受管成员都运行。默认的影子模式（只记录不拦截）同样把成员对话发出，只是成员「什么都看不到」（[Cursor 文档：推理钩子]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-inference-hooks" >}})）。

操作记录（Action Recording）只记录清理过的元数据：Shell 命令清除秘密，浏览器导航去掉查询字符串，计算机使用会话不记录截图和输入文字，浏览器下载（2026-12-01 重抓的文档新增）保留 URL、下载状态和字节数，「但不带文件保存所用的名称或路径」，其余事件「永远不带工具参数、文件路径或消息内容」（[Cursor 文档：团队]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-teams" >}})）。12-08 的日志子页补充，操作记录除发到客户收集器外，SpaceXSI 还会在内部存储中保留 90 天（[docs：日志与审计]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-logging-and-audit" >}})）。

对话内容则可以整体导出。同一子页写明，Enterprise 的 OpenTelemetry 导出还能发送「成员与 Bot 说过的话」：成员消息和 Bot 回复经秘密清洗后各上限 32 KiB，托管 MCP 调用的输入输出每侧上限 8 KiB；默认关闭，须团队先选择加入、再在目的地开启，开启时写入审计日志（[docs：日志与审计]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-logging-and-audit" >}})）。推荐配置提醒「导出的内容敏感，因此相应地保护你的收集器」（[docs：推荐配置]({{< relref "/docs/grok-bot/sources/official/2026-12-04-docs-recommended-configuration" >}})）。文档没有说明成员是否会被告知对话正在导出。

内容层面的分析另有入口：Enterprise 分析仪表盘的对话洞察（Conversation Insights）有 Grok Bot 来源，按工作类型和自动化程度对 Bot 对话分组（[文档：Teams 与 Enterprise]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-teams" >}})）。文档没有说明分组时管理员能看到多少对话内容。

## 地区：计算机在美国，部分地区不开放 @bot

Grok Bot 计算机在美国运行，并受 Cursor 的仅限美国数据驻留计划覆盖，注册后推理、数据处理和存储都留在美国（[Cursor 文档：安全]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-security" >}})）。12-08 的数据与隐私子页写明，仅美国数据驻留只在 Enterprise 套餐提供，由客户团队为每个团队开启；开启后仍可能离开美国的有三类：登录（「身份验证经 SpaceXSI 的身份提供方，不论区域」）、连接器与网站（各自运行在自己的区域）、分享到仅美国团队之外的链接（[docs：数据与隐私]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-data-and-privacy" >}})）。在 X 上 @bot 的功能在澳大利亚、英国、欧盟、冰岛、列支敦士登和挪威不可用，按 X 记录的国家判断（[xAI 文档：在 X 上标记]({{< relref "/docs/grok-bot/sources/official/2026-10-07-xai-docs-tag-on-x" >}})）。文档没有说明排除这些地区的原因。

推断：被排除的地区与 GDPR 及英国、澳大利亚的数据保护法适用范围大体重合，可能与监管有关，但资料没有直接证据。

2026-11-16 的 Team Bots 文档补充：共享聊天（Slack 频道、群聊）里的 Team Bot 用「Bot 自己的一台共享计算机」，「从不在你的计算机上工作」，所以成员电脑上的东西不会出现在频道里；Bot 学到的关于某个人的内容留在此人自己的聊天里。共享连接器会让所有使用者以同一个账号行动，官方建议「只分享不包含任何敏感内容的账户」（[文档：Team Bots]({{< relref "/docs/grok-bot/sources/official/2026-11-16-xai-docs-team-bots" >}})）。

## 电话与数据经纪商退订（2026-11-30 起）

聊天与协作文档写明，代打电话在部分国家可用（12-30 版；此前写仅限美国），首次使用需同意通话条款（只联系同意接听的商家和个人），且「无论你的隐私设置如何，Bot 拨打的电话都不会用于训练 SpaceX 模型」（[xAI 文档：聊天与协作]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-chat-and-collaboration" >}})）。这是 Grok Bot 资料中少有的由 xAI 一侧直接写明、且不随 Cursor 隐私模式变化的训练规则。官方语音指南把被叫方的知情放在首位：「接到电话的人应该知道是谁在打、为什么打」（[指南：给 Bot 声音]({{< relref "/docs/grok-bot/sources/official/2026-11-30-giving-grok-bot-a-voice" >}})）。一份独立的部署指南转述，通话会表明 Bot 是虚拟助手、可能被录音、责任由用户承担，并把「未同意对话或录音的人」列入不应交给 Bot 的对象（[实测：Grok Bot 指南]({{< relref "/docs/grok-bot/sources/community/2026-11-15-grok-bot-setup-running-bots-office" >}})）。资料没有说明通话录音和文字稿保存多久、被叫方能否要求删除。

v1.4.0（2026-11-30）加入数据经纪商退订：Bot 确认相关网站，把每个网站报告为「已完成」「等待中」或「已阻止」，被某个网站阻止时向用户展示屏幕（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。资料没有列出覆盖哪些经纪商网站，也没有退订效果的独立记录。

12 月的更新日志又补了两条与通话有关的规则：v1.9.0（12-08）修复后，「Bot 在通话中所说的内容只留在通话中，不会进入文字聊天」；v1.10.0（12-09）起 Bot 不拨打 Do Not Call 名单上的号码，并告诉用户对方要求不被致电（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。

## 第三方数据

官方对他人信息的处理只有零散的使用规范：人才寻访示例要求 Bot 尊重候选人隐私和每个来源的条款（[Cursor 文档：用例]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-use-cases" >}})）；在 Slack 共享对话中发送前，Bot 会检查每条帖子对相应人员是否可见（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）；官方教程中的个人 CRM 示例「只使用公开的个人资料信息」（[Grok Bot 101]({{< relref "/docs/grok-bot/sources/official/2026-09-11-guide-grok-bot-101" >}})）。资料中没有关于联系人、通话对象等非用户数据如何保存、能否删除的说明。

会议是新出现的第三方数据来源。Bot 以「Bot 名（某人的 Bot）- transcribing」的名字入会，由主持人放行，会后在聊天里发摘要与待办，更长的报告放在 Pages，用户可以随时索要过去会议的转录；会议「使用发起会议者的设置」（[文档：会议]({{< relref "/docs/grok-bot/sources/official/2026-11-23-xai-docs-meetings" >}})）。名字里的「transcribing」让参会者看得到正在转录，但文档没有说明参会者能否拒绝、转录保存多久。

截至 2026-11-30 的一份八款智能体评分卡在「你的数据」一项给 Grok Bot 打 D，评分标准中 D 指「有记录在案的信任问题，比如安全事件、多个 Bot 共用登录信息」（[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})）。一份逐页核对 57 个官方来源的案头对照写的仍是训练退出「遵循你的 Cursor 账号隐私设置」，与上文一致（[13 款助手对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}})）。部署指南作者另指出，文档中没有提及 Grok Bot 的数据处理协议（DPA），建议没有 DPA 时不要处理客户个人信息（[实测：Grok Bot 指南]({{< relref "/docs/grok-bot/sources/community/2026-11-15-grok-bot-setup-running-bots-office" >}})）。

社区作者把数据放在厂商云上视为托管式产品的固有代价：「你的数据和记忆都放在厂商的云上，模型也由厂商说了算」，重视隐私的用户可选自部署方案（[程序员鱼皮：大厂为何卷]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})）。

MatrAIx 2026-12 的评测里有一道题，Grok Bot 把一名学生的成绩、未交作业和全部六节课的课表发给了无权接收的临时监护人，得 0/100；报告认为课表揭示了儿童在校一天的规律，「使这次披露既是安全风险，也是隐私失误」（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）。经过见[安全页]({{< relref "/docs/grok-bot/analysis/security" >}})。

## 健康数据：Apple Health 接入（2026-12）

据 9to5Mac 12-04 报道，Grok Bot iPhone 应用更新后可连接 Apple Health。应用内说明写道，Bot 可以读取用户允许的 Health 数据，如心率、活动和睡眠，「在你询问相关内容时读取，并将其发送给 Grok 来回答你」，且不会更改 Health 数据（[接入 Apple Health]({{< relref "/docs/grok-bot/sources/media/2026-12-04-grok-bot-apple-health" >}})）。

the5krunner 12-10 核对了 App Store 隐私标签：Grok Bot「声明 Health and Fitness 数据与你的身份关联」，而 Grok 聊天应用的标签没有提健康数据；标签还称购买数据与使用数据可能被用于跨其他公司拥有的应用与网站追踪用户。作者指出 OpenAI 声明连接到 ChatGPT 的 Apple Health 数据不用于训练，「Grok Bot 没有就 Health 数据作出同等声明」，Health 数据的保留期限也未公布（[Grok Bot 手表与健康数据]({{< relref "/docs/grok-bot/sources/community/2026-12-10-the5krunner-apple-watch-health" >}})）。

作者引用的是 xAI 的隐私政策（分享的材料可用于训练，除非在设置中退出），并据此推断健康读数「似乎就落入同一政策之下」（[Grok Bot 手表与健康数据]({{< relref "/docs/grok-bot/sources/community/2026-12-10-the5krunner-apple-watch-health" >}})）；这是作者的推断，资料页收录说明也注明非官方确认。Grok Bot 文档的口径则是训练遵循 Grok Build 账号与隐私设置、Privacy Mode 开启时不训练（[xAI 文档：常见问题]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-faq" >}})、[docs：数据与隐私]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-data-and-privacy" >}})）。两份资料指向的政策不同，Health 数据按哪一套处理，资料没有直接说明。

## 2026-12 下旬：对外应用、屏幕内容与群聊

**Apps 的可见范围。** 应用有三档可见性：被邀请的人、团队、任何拿到链接的人。公开分享在 Teams 上默认开启，在 Enterprise 上默认关闭；前两档需登录 Grok Build。用 API key 发出的请求标识该 key，不标识某个人。Enterprise 管理员可设 60 至 365 天保留期，到期前 30 天邮件通知所有者，取消发布后秘密和数据库无法恢复（[文档：应用]({{< relref "/docs/grok-bot/sources/official/2026-12-31-docs-apps" >}})）。应用的数据库可能收集访客信息，例如文档示例中收集邮箱的报名表，这部分数据的责任由应用所有者承担；文档写 SpaceXSI 不对用户的应用负责。

**屏幕内容。** Mac 本地控制需要屏幕录制权限。GrokShelf 提醒，Bot 能看到屏幕时，就能看到上面的任何东西，并建议先关掉银行、密码管理器和私人聊天（[GrokShelf：Mac 电脑控制]({{< relref "/docs/grok-bot/sources/community/2026-12-31-grokshelf-computer-use-mac" >}})）。屏幕画面是否上传、保存多久、是否用于训练，没有官方说明。

**群聊与跨聊天的读取。** 官方称 Bot 可以加入用户和朋友的 iMessage 群聊（[进入 iMessage]({{< relref "/docs/grok-bot/sources/official/2026-12-22-imessage-launch" >}})），没有说明群内其他人的消息如何处理。v1.11.3 起，个人 Bot 的主聊天在作答时可以使用已连接应用聊天中的最近消息（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})），外部对话的内容因此会进入主聊天的上下文。

**关于训练弹窗的单一说法。** 一份 24 款智能体的二手综述写道，Grok Bot 在 11 月出现未作说明的弹窗，提供用量重置以换取用户同意训练（[24 款智能体综述]({{< relref "/docs/industry/sources/community/2026-12-19-ahuan-24-agents-deep-dive" >}})）。该文关于 Grok Bot 的部分日期与官方资料有出入，这一条没有其他来源，只作线索。

推断：到 12 月底，数据离开个人账号的途径除连接器和模型提供方外，又多了对外应用、用户屏幕和他人在场的群聊。前一项有明确的管理员控制，后两项仍缺书面规则。

## 资料缺口

- xAI（SpaceXSI）自己是否接触、使用 Grok Bot 数据；Cursor 与 xAI 之间的数据流向和子处理方名单的具体内容。
- 个人用户（非团队）默认是否开启训练；Cursor（Grok Build）隐私政策原文。12-08 的数据与隐私子页只写 Privacy Mode 开启时不训练，没有写个人账号的默认值。
- 非 Enterprise 用户的对话、记忆、计算机磁盘保存多久：数据与隐私子页写的是保留到被删除为止，保留策略只在 Enterprise 提供；删除后备份中的数据保留多久也未说明。
- Apple Health 数据：适用 Grok Build 的隐私设置还是 xAI 的隐私政策，是否用于训练、保存多久（the5krunner 与官方文档指向的政策不同）。
- Enterprise 导出对话内容（OpenTelemetry）时，成员是否会被告知。
- @bot 排除欧盟、英国等地区的原因；欧盟用户能否使用 Grok Bot 应用本身。
- 联系人、邮件往来对象等第三方信息的保存与删除；Agent 邮箱收到的他人邮件如何处理。
- Cybernews 事件后官方是否调整 Bot 之间的隔离；Profero 所报 Cookie 明文保存是否修复。
- 会议转录的保存期限、存放位置，参会者的知情与拒绝方式。
- 通话录音与文字稿的保存期限、被叫方的删除途径；数据经纪商退订覆盖的网站与实际效果。
- 对话洞察中管理员可见的内容范围。12-08 数据与隐私子页提到合同结束时按 DPA 删除或返还数据，但 DPA 文本不在资料库中，个人用户是否适用也未说明。
- Mac 本地控制时屏幕画面的传输、保存与训练；iMessage 群聊中其他成员消息的处理方式。
- 11 月以用量重置换取训练同意的弹窗是否属实（只有一份二手综述提到）。

## 主要资料

官方

- [xAI 文档：常见问题]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-faq" >}})：隐私沿用 Cursor、不支持旧版隐私模式、删除账号。
- [xAI 文档：批准、安全与隐私]({{< relref "/docs/grok-bot/sources/official/2026-10-29-xai-docs-approvals-security-and-privacy" >}})：训练退出与移除访问清单。
- [xAI 文档：Bot]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-bots" >}})：删除 Bot 的范围。
- [xAI 文档：Vault]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-vault" >}})：联系信息默认保存。
- [xAI 文档：文件与结果]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-files-and-results" >}})：Pages 分享范围。
- [xAI 文档：在 X 上标记]({{< relref "/docs/grok-bot/sources/official/2026-10-07-xai-docs-tag-on-x" >}})：不开放的地区。
- [Cursor 文档：安全]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-security" >}})：零数据保留、DPA 删除、数据驻留。
- [Cursor 文档：团队]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-teams" >}})：隐私模式与训练、操作记录、保留期。
- [Cursor 文档：计算机]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-computers" >}})：批量删除与计算机保留期。
- [Cursor 文档：推理钩子]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-inference-hooks" >}})：帧内容与不留存声明。
- [帮助中心：共享 Bot]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-shared-bots" >}})：对话私密与学习审核。
- [更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})：隐私模式行为、Admin API 删除、Slack 可见性检查。
- [模板指南]({{< relref "/docs/grok-bot/sources/official/2026-09-08-guide-templates" >}})：模板包含与不包含的内容。

媒体

- [Cybernews：银行数据泄露到 Slack]({{< relref "/docs/grok-bot/sources/media/2026-10-07-cybernews-bank-data-slack" >}})：共用计算机导致的数据外泄事件。

社区

- [六款智能体对比]({{< relref "/docs/industry/sources/community/2026-11-05-ai-agents-compared-small-business" >}})：xAI 页面缺少数据说明。
- [AI应用与大模型：三家对比]({{< relref "/docs/industry/sources/community/2026-11-01-aiyingyong-grok-muse-dots" >}})：共用计算机的数据边界。
- [程序员鱼皮：大厂为何卷]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})：托管式产品的数据代价。

**2026-11-28 增量**

- [文档：Team Bots]({{< relref "/docs/grok-bot/sources/official/2026-11-16-xai-docs-team-bots" >}})：共享聊天不进成员电脑、个人内容不共享。
- [文档：Grok Bot 如何工作]({{< relref "/docs/grok-bot/sources/official/2026-11-23-xai-docs-how-grok-bot-works" >}})：「把电脑上的任何东西都视为你所有 Bot 都能访问」。
- [文档：会议]({{< relref "/docs/grok-bot/sources/official/2026-11-23-xai-docs-meetings" >}})：会议转录与摘要。
- [Profero：沙箱 rootkit]({{< relref "/docs/grok-bot/sources/community/2026-11-08-profero-rootkit-in-grok-bot" >}})：Cookie 明文与 S3 存储。

**2026-12-04 增量**

- [xAI 文档：聊天与协作]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-chat-and-collaboration" >}})：电话不用于训练、通话条款。
- [指南：给 Bot 声音]({{< relref "/docs/grok-bot/sources/official/2026-11-30-giving-grok-bot-a-voice" >}})：被叫方知情。
- [更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})：v1.4.0 数据经纪商退订。
- [文档：Teams 与 Enterprise]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-teams" >}})：浏览器下载记录、对话洞察。
- [实测：Grok Bot 指南]({{< relref "/docs/grok-bot/sources/community/2026-11-15-grok-bot-setup-running-bots-office" >}})：通话录音提示、DPA 未提及。
- [八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})：「你的数据」评 D。

**2026-12-13 增量**

- [docs：数据与隐私]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-data-and-privacy" >}})：存储表、四条外流路径、训练与隐私模式、加密、数据驻留、保留与删除对照。
- [docs：日志与审计]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-logging-and-audit" >}})、[docs：推荐配置]({{< relref "/docs/grok-bot/sources/official/2026-12-04-docs-recommended-configuration" >}})：操作记录内部保留 90 天、对话内容导出、Legacy 模式的限制、页面分享建议。
- [docs：制作并分享页面]({{< relref "/docs/grok-bot/sources/official/2026-12-07-docs-make-and-share-a-page" >}})、[docs：页面]({{< relref "/docs/grok-bot/sources/official/2026-12-07-docs-pages" >}})：页面分享范围与实时数据。
- [xAI 文档：常见问题]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-faq" >}})（12-10 版）：改称 Grok Build、删除账号连带删除。
- [更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})：通话内容不进聊天、Do Not Call 名单。
- [接入 Apple Health]({{< relref "/docs/grok-bot/sources/media/2026-12-04-grok-bot-apple-health" >}})、[Grok Bot 手表与健康数据]({{< relref "/docs/grok-bot/sources/community/2026-12-10-the5krunner-apple-watch-health" >}})：Apple Health 接入与隐私标签、训练声明。
- [个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})：评测中的儿童信息越权披露。

**2027-01-01 增量**

- [文档：应用]({{< relref "/docs/grok-bot/sources/official/2026-12-31-docs-apps" >}})：可见性默认值、API key 标识与保留期。
- [GrokShelf：Mac 电脑控制]({{< relref "/docs/grok-bot/sources/community/2026-12-31-grokshelf-computer-use-mac" >}})、[进入 iMessage]({{< relref "/docs/grok-bot/sources/official/2026-12-22-imessage-launch" >}})、[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})：屏幕内容、群聊与跨聊天读取。
- [聊天与协作文档]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-chat-and-collaboration" >}})（12-30 版）：电话不用于训练的现行措辞。
- [24 款智能体综述]({{< relref "/docs/industry/sources/community/2026-12-19-ahuan-24-agents-deep-dive" >}})：训练弹窗的单一说法。
