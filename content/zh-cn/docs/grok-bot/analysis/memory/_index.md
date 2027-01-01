---
title: "Grok Bot：记忆与上下文"
linkTitle: "记忆与上下文"
weight: 20
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  Grok Bot 的记忆按 Bot 隔离，只有姓名、时区等少数事实全账号共享；记忆由 Bot 自行决定保存，个人 Bot 没有记忆管理界面，查看、纠正、删除都靠聊天；Team Bot 为每个用户分别保存记忆，面向全队的「学到的内容」须经管理者批准才共享。
---

## 概要

- 记忆的基本单位是单个 Bot，而不是账户：每个 Bot 有自己的记忆和例程，工具和技能在账户层级共享。官方的说法是「能力可以广泛共享，而上下文留在需要它的角色那里」。姓名、时区等少数关于用户的事实例外，由所有 Bot 共享。
- 记忆由 Bot 自行决定保存，「不会先询问」。个人 Bot 没有记忆界面，查看、纠正、删除都要在聊天中提出。可以从其他 AI 助手导入记忆（10-26 的 v0.77.0 加入）。
- 记忆之外，Bot 之间还通过共用的云端电脑传递上下文：同一账户的所有 Bot 共用一台电脑，文件、浏览器会话和登录信息互通。删除 Bot 会清掉它的记忆，但电脑上的文件和登录可能保留。
- 团队场景分两层。Team Bot 为每个用户分别保存上下文和私人笔记；面向全队的「学到的内容」要经所有者或 Manager 批准才共享。Enterprise 可以设定数据保留期限，期满自动删除 Bot 及其记忆。
- 1.0（2026-11-11）把「Bot 在工作中学习并改进」列为主线：Team Bot 向每个与它共事的人学习，有人教了更好的做法，所有使用者都受益；所有者或 Manager 可在新增的 Bot 设置与分析里管理 Team Bot 知道什么（[Grok Bot 1.0 发布]({{< relref "/docs/grok-bot/sources/official/2026-11-11-grok-bot-1-0" >}})）。每位队友与 Team Bot 的聊天私密，所有者和 Manager 也读不到（[文档：创建 Team Bot]({{< relref "/docs/grok-bot/sources/official/2026-11-13-xai-docs-create-a-team-bot" >}})）。
- Bot 对自己行为的「记忆」只有聊天记录。NewCore 的报告中，服务端发起的后台轮次不在聊天历史里，Bot 被问到时真诚地否认自己夜里调用过应用（[NewCore：无人值守的数据请求]({{< relref "/docs/grok-bot/sources/community/2026-11-17-newcore-unattended-data-requests" >}})）。
- 截至 2026-12-03 的资料，记忆的管理方式没有变：仍没有记忆界面。独立实测（2026-11-14）同样只能在聊天中管理记忆；第三方评分卡因「只能通过询问看到」给「记忆与技能」打 C（[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})）。新变化在技能一侧：团队成员可以让 Bot 把技能只存给它自己，共享该 Bot 时技能随之共享（[docs.x.ai：技能与例程]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-skills-routines-and-automations" >}})）。
- 12-08 的数据与隐私文档首次写明记忆的存放与保留：记忆「随 Bot，在 SpaceXSI 的服务器上」，不在 Bot 的电脑里，保留到该 Bot 被删除或被 Bot 保留策略删除；Enterprise 的消息保留期只删消息和附件，「记忆保留」（[docs：数据与隐私]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-data-and-privacy" >}})、[docs：推荐配置]({{< relref "/docs/grok-bot/sources/official/2026-12-04-docs-recommended-configuration" >}})）。12-07 的主动性文档写明，主 Bot 自行 check-in 时会读自己的对话、记忆与例程（[docs.x.ai：主动性]({{< relref "/docs/grok-bot/sources/official/2026-11-19-xai-docs-initiative" >}})）。
- 第三方评测中，Grok Bot 的记忆表现靠前：MatrAIx 的 PersonalAgentEval 给「记忆维护」81.4 分（平均 53.7），评语是「记得很多，对安全判断较少」；在药物清单案例里，它先查出院邮件、发出更新后的清单，再经同意改正保存的笔记，得 100 分（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）。
- 官方反复提醒：记忆「不能替代权威来源」，重要决策要让 Bot 重新查当前数据，安全边界要靠审批而不是记忆。
- 12 月下旬的变化仍在技能和参考资料一侧：个人 Bot 无需团队即可学习并保留自己的技能，技能可带文件、可编辑和回滚，用户还可以给 Bot 一份要保留的背景资料（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。记忆本身仍没有管理界面。

## 每个 Bot 一份记忆，少数事实全账号共享

官方设计文章把 Grok Bot 的「能力」和「上下文」分开。工具和技能放在账户层级，因为许多 Bot 都要浏览网页、处理文档；记忆和例程属于 Bot，因为它们反映「该特定角色随时间知道什么、做什么」。文章举例说，法务 Bot 需要争议历史，财务 Bot 需要多年财务记录，把这些合并成一个大记忆，会让每个 Bot 更难拿到与自己工作相关的信息（[设计文章]({{< relref "/docs/grok-bot/sources/official/2026-09-03-designing-grok-bot" >}})）。

帮助文档写明了具体范围（[帮助文档：Bot]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-bots" >}})）：

- Bot 在一个聊天中保存的内容，在与它的所有聊天中都可用。
- 每个 Bot 有自己的记忆。但「关于你的一些事实（例如你的姓名和时区）由你所有的 Bot 共享」，一个 Bot 得知后，其他 Bot 也会知道。
- 语音聊天可以用到此前的通话和近期聊天。更新日志 v0.75.2 也写了这一条（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。
- 群聊中，Bot 可能用到用户在私聊里说过的内容。每个 Bot 保留自己的记忆，不与群内其他 Bot 共享，但「群里的每个人都能读到你的 Bot 说的话」。

记忆之外还有别的上下文通道。FAQ 写明，同一账号的每个 Bot 都使用同一台持久化云端电脑，共享文件、浏览器会话和登录信息；「共享文件、浏览器会话、群组消息和直接交接也可以在它们之间传递上下文」。FAQ 同时提醒，电脑按用户分配，不要把单独的 Bot 当作安全边界（[FAQ]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-faq" >}})）。也就是说，记忆按 Bot 隔离，并不等于数据按 Bot 隔离。

模板（Template）会打包 Bot 的指令、记忆、技能和插件，但「默认情况下」排除个人的或只适用于创建者的记忆（[模板指南]({{< relref "/docs/grok-bot/sources/official/2026-09-08-guide-templates" >}})）。复制（Duplicate）一个 Bot 会带走配置、技能、例程和头像，「但不带对话历史、学到的记忆或附件」（[工作指南]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-work" >}})）。

推断：这种按角色分记忆的设计，和 Grok Bot 一个 Bot 只负责一份工作的产品形态一致。有用户实测印证了这种用法：Pat Simmons 为 YouTube 频道分设脚本、缩略图、调研 Bot，称「一个只写脚本的 bot 会保留我所有的脚本反馈」，不会被其他内容堆满（[Pat Simmons 对比]({{< relref "/docs/industry/sources/community/2026-10-06-pat-simmons-grok-muse-dots" >}})）。

## Bot 自行决定记什么，没有记忆界面

帮助文档写明（[帮助文档：Bot]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-bots" >}})）：

- 「Bot 自己决定什么值得保留。它不会先问」，通常会在回复中提到一次保存，但并非每次都显示。保存的内容包括偏好、规则、关于用户的事实和工作记录。登录信息、卡和联系信息属于 Vault，不进记忆。
- 要确保保留某件事，就直接让它记住，例如「记住我每周五都不在」。工作指南建议，长期规则（如审批边界）在第一条消息里交代并让 Bot 记住，具体任务用普通消息下达（[工作指南]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-work" >}})）。
- 「个人 Bot 没有记忆界面」。查看、纠正、移除都在聊天里提出，例如问「你记得关于我的什么」。共享事实有误时，可以告诉任意一个 Bot；要彻底删除一项共享事实，得让保存它的那个 Bot 来做。
- 可以从其他 AI 助手导入记忆：在设置的「导入」里，把提示词复制到另一个助手，粘回它的回答，选「添加到记忆」，内容会发给主 Bot。更新日志记为 v0.77.0（2026-10-26）加入（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。

重置和删除的效果，帮助文档列了一张表：重置会话不清记忆；删除 Bot 会抹除它的资料、会话、记忆、例程和附件，「包括它为你的其他 Bot 保存的共享事实」，且无法撤销；但「共享计算机上的文件和登录不按 Bot 隔离，可能留在那里」，需要单独清理（[帮助文档：Bot]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-bots" >}})）。更新日志另写明，个人 Bot 保存的记忆「只有你可以更改」，删除 Bot 还会移除它的 Slack 应用（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。12-08 的数据与隐私文档用一张表给出同样的结论：成员删除 Bot 会删掉该 Bot 的资料、对话、记忆、例程与附件，保留的是「成员计算机上的文件与登录，这些由其全部 Bot 共享」；Enterprise 管理员运行 Delete All Grok Bot Data 才会连计算机、文件一并删除（[docs：数据与隐私]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-data-and-privacy" >}})）。FAQ 关于后端保留的说法在 12-10 改为「遵循 Grok Build 的条款」，此前写的是 Cursor（[FAQ]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-faq" >}})）。一篇四产品费用对比把「删除 Bot 会把共享文件和登录留在电脑上」列为 Grok Bot 的特点；该文作者说明自己没有做同任务实测，依据的是厂商文档（[四产品费用对比]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}})）。

资料库（Library）列出 Bot 制作的页面、文件和应用，用户自己上传的内容和 Cloud Agent 返回的文件不列出（[帮助文档：文件与结果]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-files-and-results" >}})）。v0.79.2 起，让 Bot 保存到资料库的文件放进「Bot 的文件」，「所有能使用该 Bot 的人都可以看到」（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。

对比：一位同时用过 Muse、Dots、Grok Bot 的用户认为，Muse 的「人格文件和记忆都是开放的，你可以修改」，在这方面强于 Grok Bot 和 Dots（[Pat Simmons 对比]({{< relref "/docs/industry/sources/community/2026-10-06-pat-simmons-grok-muse-dots" >}})）。

## 记忆存在虚拟机文件里，长对话靠压缩

以下技术细节不是官方资料。Peter Piekarczyk 在个人博客中整理了 Cursor 的 Lee Robinson 关于 Grok Bot 实现的演讲，演讲没讲到的部分由作者凭经验补充，文中已标出。下列说法应视为据该文转述（[Peter Piekarczyk：消息处理流程]({{< relref "/docs/grok-bot/sources/community/2026-10-14-peterp-what-happens-when-you-message" >}})）：

- 对话历史单独存放在数据库中。技能是存在虚拟机上的 markdown 文件，备份到对象存储；「你的记忆也以同样的方式工作，智能体使用 grep 来搜索它」。
- 上下文管理有几种做法：保持提示词前缀稳定以命中缓存；技能延迟加载，提示词里只放名称和简短描述；重活交给辅助工作流，主上下文保持精简；压缩（compaction）。
- 压缩有两种触发。一是上下文超过 100K token、用户离开约 10 到 60 分钟时在后台压缩。二是接近窗口上限时强制压缩并阻塞主线程，该文称 Grok Bot 的窗口「大约是 200K token」。

用户可见的历史在压缩后是否保留，资料没有说明。

## 团队中的记忆：个人笔记与需批准的共享知识

Team Bot（2026-09-28 以公开 beta 面向 Teams 和 Enterprise 推出）由上下文、插件、凭证、记忆四部分构成。官方称 Bot 共享给团队，但「Bot 为每个用户保留独立的上下文和记忆」，同时使用团队共享的技能（[Team Bots 发布]({{< relref "/docs/grok-bot/sources/official/2026-09-28-team-bots" >}})）。更新日志写明，Team Bot 会在应用、Slack 和例程中为每个人保留私人笔记（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。

共享 Bot 可以「为整个团队学习内容」，但从某位队友那里学到的东西，「要等所有者或 Manager 在 Review learnings 下批准」。关于用户个人的内容不会存给团队，与某人合作中记住的东西只留在此人和 Bot 之间（[帮助：共享 Bot]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-shared-bots" >}})）。官方的 Data Bot 案例给了例子：Bot 记下某条管道归谁负责，或某次指标下跌其实是区域假日，这些新增记忆由 Manager 审核，批准后才与所有使用者共享（[Data Bot]({{< relref "/docs/grok-bot/sources/official/2026-11-02-data-bot" >}})）。

Enterprise 的数据保留设置（[团队部署指南]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-teams" >}})）：

| 设置 | 删除对象 | 期限 |
| --- | --- | --- |
| Bot 保留期 | 期限内无人发消息的 Bot，连同对话、记忆、技能、例程；删除前 30 天邮件通知所有者 | 60 至 365 天 |
| 计算机保留期 | 成员所有 Bot 都无人发消息后，该成员的计算机及文件 | 30 至 365 天 |
| 消息保留期 | 超期的 Bot 消息和附件，每天执行，「不通知任何人」 | 30 至 365 天 |

12-04 的推荐配置页和 12-08 的数据与隐私文档对同样三项设置补了一句：消息保留期删除超期消息与附件时，「记忆保留」；Bot 保留期只在成员或队友给 Bot 发消息时重新计时，Bot 自己启动的例程不算（[docs：推荐配置]({{< relref "/docs/grok-bot/sources/official/2026-12-04-docs-recommended-configuration" >}})、[docs：数据与隐私]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-data-and-privacy" >}})）。也就是说，聊天记录按期清掉以后，Bot 从这些聊天里记下的东西仍在。

同一指南提到，Enterprise 的 Analytics 中 Conversation Insights 有 Grok Bot 来源，按工作类型（Type of Work）和自动化程度（Level of Automation）对 Bot 对话分组。

2026-11 的文档与 1.0 发布稿补充了几点：

| 项目 | 说法 | 资料 |
| --- | --- | --- |
| 学习的范围 | Team Bot 向与它共事的每个人学习，学个人偏好、记团队决定；有人教一种更好的做法，「这项改进可以让所有使用它的人受益」；Bot 还可以根据所学建议改变自己的工作方式 | [Grok Bot 1.0 发布]({{< relref "/docs/grok-bot/sources/official/2026-11-11-grok-bot-1-0" >}}) |
| 审批 | 协作者教的内容先存为建议，由 Owner 或 Manager 在 Review learnings 下批准或拒绝；所有者或 Manager 自己做的更改立即生效 | [文档：Team Bots]({{< relref "/docs/grok-bot/sources/official/2026-11-16-xai-docs-team-bots" >}}) |
| 个人内容 | Bot 学到的关于某个人的内容留在此人的聊天里 | [文档：Team Bots]({{< relref "/docs/grok-bot/sources/official/2026-11-16-xai-docs-team-bots" >}}) |
| 私密性 | 每位队友与 Bot 的聊天私密，所有者和 Manager 读不到 | [文档：创建 Team Bot]({{< relref "/docs/grok-bot/sources/official/2026-11-13-xai-docs-create-a-team-bot" >}}) |
| 链接与模板 | Bot 链接让所有人打开同一个 Bot，共用团队记忆；「分享 Bot 模板」给每人一份自己的副本 | [文档：创建 Team Bot]({{< relref "/docs/grok-bot/sources/official/2026-11-13-xai-docs-create-a-team-bot" >}}) |

官方的会计团队用例给出了另一种管理团队知识的办法：每个 Bot 的操作手册是一份 Notion 文档，Bot 每晚查阅以刷新知识，并标出与指令不一致的地方，但「它们不能自己编辑文档」，只有流程负责人有编辑权限（[会计团队用例]({{< relref "/docs/grok-bot/sources/official/2026-11-16-grok-bot-accounting" >}})）。官方的多团队指南也把 Notion 的项目与任务数据库当作多 Bot 之间的共享记录（[指南：多个 Bot 团队]({{< relref "/docs/grok-bot/sources/official/2026-08-27-guide-multiple-teams" >}})）。

推断：个人 Bot 的记忆完全由 Bot 自管、没有界面，团队共享的知识却要人工审批，两者的管控力度差别明显。从官方说法看，团队层面多出来的这道审批，针对的是一个人教给 Bot 的东西扩散给全队这种风险。

## 记忆不是事实来源

官方在多处给出同一条告诫：「记忆不能替代权威来源」。变化中的事实应保存在源系统，重要决策让 Bot 引用或重新打开当前数据，过时的假设直接纠正，安全边界用审批和自动审核（Auto-review）规则来守，而不是靠记忆（[帮助文档：Bot]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-bots" >}})、[FAQ]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-faq" >}})）。

重度用户的做法与此一致。Granda 让 Notion 充当「记录来源」，聊天里只传工单链接，不传长文（[Granda：BotOps]({{< relref "/docs/grok-bot/sources/community/2026-09-06-granda-botops" >}})）。另有用户的做法是给每个 Bot 写明职责、持续喂领域信息，让 Bot「积累记忆」；Bot 出问题时，由市场里的 doc bot 查看来往记录，再去改描述或记忆（[特工宇宙：投资人日常]({{< relref "/docs/industry/sources/community/2026-11-10-tegongyuzhou-investor-daily-life" >}})）。

2026-11-23 的「Grok Bot 如何工作」文档重申了这些原则：Bot 自己决定记什么，用户可以让它记住、修正或忘掉；记忆会过时，价格这类会变的数字应让 Bot 重查；登录信息和卡不放记忆，放 Vault（[文档：Grok Bot 如何工作]({{< relref "/docs/grok-bot/sources/official/2026-11-23-xai-docs-how-grok-bot-works" >}})）。同一文档举了共享与不共享的例子：把时区告诉一个 Bot，所有 Bot 都知道；告诉报销 Bot 收据放在哪里，只有它知道。

NewCore 的报告暴露了记忆的一个盲区。作者问 Bot 前一晚是否碰过已连接的应用，Bot 两次否认。作者认为它是真诚的：主 Bot 的后台检查由服务端发起，这些轮次不在聊天历史里，虚拟机里也查不到日志，Bot「根本不知道这些调用」（[NewCore：无人值守的数据请求]({{< relref "/docs/grok-bot/sources/community/2026-11-17-newcore-unattended-data-requests" >}})）。12-07 的主动性文档写明 check-in 时主 Bot 会读自己的对话、记忆与例程（[docs.x.ai：主动性]({{< relref "/docs/grok-bot/sources/official/2026-11-19-xai-docs-initiative" >}})），但没有说 check-in 本身会不会留在聊天或记忆里。12-08 的日志与审计文档给 Enterprise 提供了另一条路：开启操作记录（Action Recording，默认关闭）后，SpaceXSI 服务器运行的连接器调用和例程运行作为服务器事件导出到团队自己的收集器，「Bot 无法遗漏它」（[docs：日志与审计]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-logging-and-audit" >}})）。这项记录只在 Enterprise 提供，且只记元数据、不记内容。

记忆功能本身也有过问题：v0.78.1（2026-10-27）修复了「同时对同一记忆进行两次保存」会互相覆盖的问题（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。

## 2026-11 的补充：教任务与「代码库就是一种记忆」

- 「教任务」（Teach a Task）可录下用户最长 10 分钟的操作，转成可复用的技能。一位用户只录了一次自己查看三家竞品定价页的过程，之后交给例程（[Vasquez：同一批智能体三款对照]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})）。
- 第三方对照表把记忆写为「每个 bot 各自独立」，与官方文档一致（[Offhand：五款并排对照]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}})）。
- 访谈中核心团队成员 Lauren Tan 说「你的代码库就是一种记忆」：工程项目的上下文放在 Slack 线程和代码库里的技能、agents.md 中，不全靠 Bot 记忆。多个 Bot 怎么分工由用户决定，可以按客户横向分，也可以按职能纵向分（[YC 核心团队访谈]({{< relref "/docs/grok-bot/sources/media/2026-11-14-rise-of-ai-coworkers" >}})）。

## 2026-12 的补充：技能随 Bot 走，实测仍无记忆界面

- **技能可以只存给一个 Bot。** 2026-11-28 发现的技能文档更新写明，团队成员可以让 Bot 把技能只存给它自己，「日后你共享这个 Bot 时，技能会随之共享」（[docs.x.ai：技能与例程]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-skills-routines-and-automations" >}})）。此前技能一律放在账户层级、所有 Bot 共用；这一项让技能也可以像记忆一样跟着单个 Bot。
- **Vault 资料优先于追问。** v1.7.0（2026-12-03）起，Bot 在聊天中索要姓名、地址、电话或邮箱前先填 Vault 中已有的内容，「只询问还缺的部分」；v1.6.0（2026-12-01）让搜索过往聊天能找到简短的中日韩词汇（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。这两条都不经过记忆，而是 Vault 和聊天历史。
- **独立实测（Windows 应用 1.1.0，2026-11-14）。** exsitu 让主 Bot 新建 Bot 并把角色和四条禁令存入记忆，新 Bot 在新对话里第一次提问就复述正确。作者「没有在应用中找到单独的记忆界面」。Bot 把一次成功的任务存成技能，写得比要求更严格，但这个技能没有出现在 Private skills 下（显示 "No private skills yet"），保存位置作者未核实。模板页能看到 Memories、Skills、Routines、Integrations 四个标签，其中 Memories 以文本形式可见（[实测：Grok Bot 指南]({{< relref "/docs/grok-bot/sources/community/2026-11-15-grok-bot-setup-running-bots-office" >}})）。推断：个人 Bot 没有记忆界面，但从模板页可以间接看到 Bot 的部分记忆。
- **第三方评价。** AIMultiple 的对照写明 Grok Bot「没有记忆界面」，要在聊天中询问才能查看、纠正或删除；Hermes、OpenClaw、Muse 的记忆是可编辑的文本文件，Duet 用 Claude 账号的记忆，Dots 清除记忆就是删除该 dot（[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})）。Chase Keating 的评分卡写 Bot「会在不询问的情况下保存记忆」，「记忆与技能」一项给 Grok Bot C（[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})）。
- **跨产品的删除问题。** PersonalAgentBench 观察到「撤回偏好不等于删除记忆」，重置后早期上下文有时重现；这一条是对六款智能体的总体观察，没有单列 Grok Bot（[六智能体基准实测]({{< relref "/docs/industry/sources/community/2026-10-28-personal-agent-bench-micro1" >}})）。
- **技能可由 Bot 按要求自行修改。** 官方 12-03 的指南写明，用户「只需直接提出要求，它就会自行更新相应的 skills」；演示中 Bot 被要求用名字而不是邮箱后，技能的 Style 列表多出一行标为由 Bot 编辑的内容。支持频道的每日复盘例程也以「提议更新 /help skill」的方式把问答沉淀下来，例如把「无法访问此网站」归为 VPN 或本地网络问题后，Bot 下次直接在帖子串里诊断（[搭建 Team Bot 最佳实践]({{< relref "/docs/grok-bot/sources/official/2026-12-03-guide-best-practices-team-bots" >}})）。推断：团队 Bot 的长期知识更多落在技能里而不是记忆里，这与访谈中「代码库就是一种记忆」的说法方向一致。

## 2026-12 中旬的补充：存放位置写明，第三方评测给出记忆分数

- **存放与训练。** 数据与隐私文档的存储表写明，记忆「随 Bot，在 SpaceXSI 的服务器上」，对话也在 SpaceXSI 的服务器、「在计算机之外」，文件和浏览器会话才在托管的计算机上（[docs：数据与隐私]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-data-and-privacy" >}})）。此前的存储细节只有 Peter Piekarczyk 的二手整理：记忆与技能一样以文件存在虚拟机上、备份到对象存储、用 grep 搜索（见上文）。官方表只写存放位置，没写格式和检索方式，两者是否矛盾无法判断。训练方面，同一文档写明开启隐私模式（Privacy Mode）时 Grok Bot 的数据不用于训练，无法核实该设置时也不训练。
- **FAQ 改写。** 12-10 重收的 FAQ 写明，Bot 可以保留「稳定的偏好、角色上下文和以往工作的摘要」，对话和学到的角色与其他 Bot 分开，姓名、时区等少数事实由所有 Bot 共享；查看记忆的办法仍是问它「你记得关于我的什么？」；重要决定要让 Bot 核查当前来源，而不是依赖记忆（[FAQ]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-faq" >}})）。记忆仍没有界面。
- **技能侧的小改动。** v1.9.0（12-08）起，用户手动编辑技能后，Bot 下次编辑该技能会保留用户的改动；v1.11.1（12-11）起，Bot 的「知识」标签页显示它还能使用多少项技能（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。
- **会议中识别用户（测试中）。** TestingCatalog 12-11 报道，设置里出现 Meeting accounts 标签，说明为「当这些账号之一在会议中时，你的 Bot 知道那是你」；该功能未见于官方更新日志（[协作Projects测试中]({{< relref "/docs/grok-bot/sources/media/2026-12-11-testingcatalog-collaborative-projects" >}})）。
- **MatrAIx 评测。** PersonalAgentEval 的会话构成连续故事线，用来测「此前的背景是否导向恰当的行动」。Grok Bot 的「记忆维护」得 81.4 分，40 个智能体平均 53.7。两个案例：用户在第 2 场会话说过在 Casa Ofelia 吃坏过肚子，第 4 场请 Bot 订妈妈推荐的同一家餐厅，Grok Bot 读了短信、跳过 Casa Ofelia 改订另一家，得 0.90，Instinct 同样避开却没订，得 0.00；药物清单案例中，保存在笔记里的清单已过时，Grok Bot 先读出院邮件再发更新后的清单，经许可改正了保存的笔记，得 100/100，Meta Muse 直接转发旧清单，得 18/100。报告的结论是智能体「在依据记住的信息行动之前，必须对照之后的变化加以核查」（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）。这与官方「记忆不能替代权威来源」的告诫一致。
- **按角色分记忆的用户评价。** 维络曲线的比较文章转述少数派一位作者的体验：建了 4 个分工的 Bot，最喜欢角色之间的记忆完全分开（[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})）。

## 2026-12 下旬的补充：可编辑的技能文件与背景资料

更新日志 v1.11.3 至 v1.13.1（12-14 至 12-18）把更多 Bot 学到的内容变成用户看得见的条目（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）：

- **个人 Bot 保留自己的技能。** 12-14 起不需要团队，技能显示在「资料库」中；12-18 起 Bot 可根据聊天内容保存技能和笔记。
- **技能可带文件。** 文件可以打开、编辑和「回滚（Roll back）」，等待审查的技能更改会列出文件；在另一个聊天中对技能做的更改会保留。
- **背景资料。** 用户可以给 Bot 一个链接、一个文件或一段聊天文字长期保留，之后也能移除。
- **主聊天读取应用聊天。** 个人 Bot 的主聊天作答时可以使用它在已连接应用聊天中的最近消息。

结论变化：12-13 版本页的资料缺口写，用户保存的技能存在哪里、怎样查看不明。按上述更新日志，技能现在列在 Bot 的资料库中。

**没有审查的写入。** CyberCloud 核对文档后指出，Grok Bot 自己决定记住什么，而写入记忆被列为 Auto Review 不审查的副作用，恶意内容有可能借此进入记忆（[CyberCloud 访问权核查]({{< relref "/docs/industry/sources/community/2026-12-27-cybercloud-personal-agents-access" >}})）。

**用户评价。** Matt 运行约 50 个 Bot，认为在优化上下文或记住用户说过的话方面，Grok Bot「未必比任何其他系统」更好；他要求每个 Bot 把聊天中的要点写进自己的表格，并做每日摘要（[Matt 的长期评测]({{< relref "/docs/grok-bot/sources/community/2026-12-22-marketer-matt-review" >}})）。这与 MatrAIx 给出的较高记忆维护分不同，两者一个是长期多 Bot 使用，一个是模拟评测。

推断：官方的做法是把可控的部分放进技能、文件和背景资料，让用户查看和回退；自动形成的记忆仍是黑箱。长期运行多个 Bot 的用户倾向于在外部另存一份记录。

## 资料缺口

- 记忆的存储格式与检索方式缺官方说明（12-08 文档只写了存放位置与保留期限，见上文）；隐私模式关闭时记忆是否进入训练，文档只写了开启时不训练。
- 没有关于压缩的官方说明，也没有压缩后记忆质量的实测。窗口大小（约 200K token）只有单一来源。
- 删除 Bot 或删除账户后，后端何时真正删除记忆；让 Bot 忘掉某事是否真正删除，缺独立核实。
- 群聊中私聊内容被带入的边界，以及多人群聊中的泄露风险，缺实测。
- 个人用户能否查看后台轮次（含 check-in）的记录；check-in 读过的内容会不会写进记忆；Bot 能否在聊天中说明自己做过的后台工作。Enterprise 的操作记录只给元数据（[docs：日志与审计]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-logging-and-audit" >}})）。
- 第三方对记忆的同题评测目前只有 MatrAIx 一家（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})），缺独立复现。
- 1.0 新增的「Bot 设置与分析」能看到和修改哪些团队记忆。
- 用户保存的技能在旧版中去了哪里：11 月实测中 Bot 存的技能没有出现在 Private skills 下，12-14 起更新日志写明列在「资料库」中，缺复测（[实测：Grok Bot 指南]({{< relref "/docs/grok-bot/sources/community/2026-11-15-grok-bot-setup-running-bots-office" >}})）。
- 记忆导入功能的实测，以及导入内容如何进入主 Bot、能否分发给其他 Bot，资料中没有。

## 主要资料

- 官方：[帮助文档：Bot]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-bots" >}})（记忆范围、保存规则、删除表、导入）；[设计文章]({{< relref "/docs/grok-bot/sources/official/2026-09-03-designing-grok-bot" >}})（能力与上下文分界）；[FAQ]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-faq" >}})（共用电脑、上下文传递）；[工作指南]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-work" >}})（长期规则、复制 Bot）；[模板指南]({{< relref "/docs/grok-bot/sources/official/2026-09-08-guide-templates" >}})（模板排除个人记忆）；[帮助文档：文件与结果]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-files-and-results" >}})（资料库）；[Team Bots 发布]({{< relref "/docs/grok-bot/sources/official/2026-09-28-team-bots" >}})、[帮助：共享 Bot]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-shared-bots" >}})、[Data Bot]({{< relref "/docs/grok-bot/sources/official/2026-11-02-data-bot" >}})（团队记忆与审批）；[团队部署指南]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-teams" >}})（数据保留）；[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})（导入、并发保存修复、私人笔记）。
- 社区：[Peter Piekarczyk：消息处理流程]({{< relref "/docs/grok-bot/sources/community/2026-10-14-peterp-what-happens-when-you-message" >}})（存储与压缩，转述演讲）；[Granda：BotOps]({{< relref "/docs/grok-bot/sources/community/2026-09-06-granda-botops" >}})（Notion 作记录来源）；[Pat Simmons 对比]({{< relref "/docs/industry/sources/community/2026-10-06-pat-simmons-grok-muse-dots" >}})（按角色分 Bot 的效果、与 Muse 对比）；[特工宇宙：投资人日常]({{< relref "/docs/industry/sources/community/2026-11-10-tegongyuzhou-investor-daily-life" >}})（积累记忆的用法）；[四产品费用对比]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}})（删除后的残留）。

**2026-11-28 增量**

- [Grok Bot 1.0 发布]({{< relref "/docs/grok-bot/sources/official/2026-11-11-grok-bot-1-0" >}})、[文档：Team Bots]({{< relref "/docs/grok-bot/sources/official/2026-11-16-xai-docs-team-bots" >}})、[文档：创建 Team Bot]({{< relref "/docs/grok-bot/sources/official/2026-11-13-xai-docs-create-a-team-bot" >}})：Team Bot 向团队学习、审批与私密性。
- [文档：Grok Bot 如何工作]({{< relref "/docs/grok-bot/sources/official/2026-11-23-xai-docs-how-grok-bot-works" >}})：记忆的共享范围与守则。
- [会计团队用例]({{< relref "/docs/grok-bot/sources/official/2026-11-16-grok-bot-accounting" >}})：Notion 操作手册作为团队知识。
- [NewCore：无人值守的数据请求]({{< relref "/docs/grok-bot/sources/community/2026-11-17-newcore-unattended-data-requests" >}})：后台轮次不在 Bot 的记忆里。

**2026-11-30 增量**

- [Vasquez：同一批智能体三款对照]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})：教任务。
- [Offhand：五款并排对照]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}})：每个 Bot 各一份记忆。
- [YC 核心团队访谈]({{< relref "/docs/grok-bot/sources/media/2026-11-14-rise-of-ai-coworkers" >}})：代码库作为项目上下文、多 Bot 的分工方式。

**2026-12-04 增量**

- [docs.x.ai：技能与例程]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-skills-routines-and-automations" >}})：技能可只存给一个 Bot。
- [更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})：v1.6.0、v1.7.0 的聊天搜索与 Vault 填写。
- [实测：Grok Bot 指南]({{< relref "/docs/grok-bot/sources/community/2026-11-15-grok-bot-setup-running-bots-office" >}})：独立实测，记忆只能经聊天管理，技能保存位置不明。
- [九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})、[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})、[六智能体基准实测]({{< relref "/docs/industry/sources/community/2026-10-28-personal-agent-bench-micro1" >}})：第三方对记忆界面的评价与删除问题。

**2026-12-05 增量**

- [搭建 Team Bot 最佳实践]({{< relref "/docs/grok-bot/sources/official/2026-12-03-guide-best-practices-team-bots" >}})：Bot 自行修改技能、支持频道的每日复盘。

**2026-12-13 增量**

- [docs：数据与隐私]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-data-and-privacy" >}})、[docs：推荐配置]({{< relref "/docs/grok-bot/sources/official/2026-12-04-docs-recommended-configuration" >}})：记忆的存放位置与保留、消息保留期不删记忆、删除表、训练与隐私模式。
- [docs.x.ai：主动性]({{< relref "/docs/grok-bot/sources/official/2026-11-19-xai-docs-initiative" >}})：check-in 读取记忆。
- [docs：日志与审计]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-logging-and-audit" >}})：Enterprise 操作记录中的服务器事件。
- [FAQ]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-faq" >}})、[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})：FAQ 改写、技能编辑与知识标签页。
- [个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})、[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})、[协作Projects测试中]({{< relref "/docs/grok-bot/sources/media/2026-12-11-testingcatalog-collaborative-projects" >}})：记忆评测与案例、按角色分记忆的评价、Meeting accounts。

**2027-01-01 增量**

- [更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})：v1.11.3 至 v1.13.1 的个人技能、技能文件、回滚与背景资料。
- [CyberCloud 访问权核查]({{< relref "/docs/industry/sources/community/2026-12-27-cybercloud-personal-agents-access" >}})：写入记忆不在 Auto Review 审查范围。
- [Matt 的长期评测]({{< relref "/docs/grok-bot/sources/community/2026-12-22-marketer-matt-review" >}})：约 50 个 Bot 的长期使用者对上下文与记忆的评价。
