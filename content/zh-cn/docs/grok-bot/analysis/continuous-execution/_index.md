---
title: "Grok Bot：持续执行"
linkTitle: "持续执行"
weight: 30
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  Grok Bot 的持续执行以「例程」（Routine）为核心：每个 Bot 可挂最多 50 个按时间表或按 Slack、GitHub、邮件、webhook 等事件触发的例程，在云端运行、不依赖用户设备；2026-11-30 起事件触发的例程只在事件发生时运行，不再为定时检查消耗用量；限制主要来自用量额度与每小时运行次数，写操作仍要用户批准，无人在场时发起的批准约 30 分钟后过期。
---

## 概要

- 官方文档把持续执行拆成两件事：技能（Skill）说明「怎么做」，例程（Routine）说明「何时做」。例程可按时间表运行，也可由 Slack 消息、GitHub、Linear、Sentry、PagerDuty 事件、发到 Bot 邮箱的邮件或 webhook 触发，在云端运行，合上笔记本不影响（[文档：技能、例程与自动化]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-skills-routines-and-automations" >}})）。在社区比较中，事件触发的种类是 Grok Bot 与其他跟踪产品的主要区别。
- 例程有明确的数量与频率上限：每个 Bot 最多 50 个例程，日程间隔至少 5 分钟，所有例程合计每小时最多 300 次、单个例程最多 200 次，超限即失败且不自动重试。合计上限在 2026-10-23 由 100 次提高到 300 次。
- 实际约束更多来自用量：每次运行（包括「测试」）都消耗用量，官方提醒每小时的日程或繁忙频道的 Slack 触发器「可能一天就用掉一周的用量」。
- 无人值守不等于自动执行：官方建议发送、购买、删除、发布、生产变更始终放在批准之后。用户不在场时开始的工作，其批准约 30 分钟后过期（2026-10-26 前为约 10 分钟）。
- 主动性由三部分构成：主 Bot 主动找可分担的工作（2026-10-02 起）、Bot 自己创建和修改例程、「默认安静」的汇报约定。实测中，简报、监控类周期任务运行较稳；截至 12-13 的资料中没有完成率等量化数据，12 月下旬才有 Deepwater 的跟进类通过率。
- 2026-11 主动性成为 1.0 的主线之一：官方称 Bot 会监视进行中的项目、跟进未完成的工作、与其他 Bot 协调，「在任何人开口之前发现工作」（[Grok Bot 1.0 发布]({{< relref "/docs/grok-bot/sources/official/2026-11-11-grok-bot-1-0" >}})）。同月 NewCore 的网关日志显示，主 Bot 的内置后台检查在没有例程时也会去读已连接的应用，用户四次拒绝后仍在继续。截至 11-19 的官方文档，关闭通知不等于关闭检查（见[2026-11：主动出手与内置后台检查](#2026-11主动出手与内置后台检查)）。
- 12-07 主动性文档新增一节，官方首次写明这种检查：主 Bot「会不时自行主动检查（check-in）」，在用户未要求时读取已连接应用以及它的对话、记忆与例程，无事则保持安静；要让检查不进某个应用只能断开该应用，而应用是账号级的，其他 Bot 也随之失去它（[docs.x.ai：主动性]({{< relref "/docs/grok-bot/sources/official/2026-11-19-xai-docs-initiative" >}})）。检查的频率文档没写。12-10 的 v1.10.2 让用户给 Bot 自行发起的消息设常设指示（提什么、跳过什么、多久一次、语气），管的是消息，不是检查本身（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。
- 长时间无人值守的工作有了更多一手记录：一位用户睡前用约 30 分钟提示让 Bot 过夜迁移 QuickBooks 数据，次日核对无误，作者估算为 36 到 40 小时的工作（[过夜迁移 QuickBooks]({{< relref "/docs/grok-bot/sources/community/2026-12-11-paintos-overnight-migration" >}})）；另一项招聘寻源测试中，Bot 每次发完状态更新就停下等待，作者发了 6 次「Please continue.」，事后查日志发现它从未卡住（[Grok Bot招聘寻源测试]({{< relref "/docs/industry/sources/community/2026-12-11-sengi-grok-bot-recruiting-test" >}})）。第三方对 Grok Bot 主动性的评价不一：MatrAIx 的评测给 50.0 分，高于 40 个智能体的平均 35.2 分（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）；Bloomberg 作者认为它在建议任务上不如 dots 或 Duet 主动（[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})）。
- 2026-11-30 的 v1.4.0 把事件触发列为主要更新：例程可由 Slack、GitHub、Origin、Microsoft Teams、Linear、Sentry、PagerDuty、Gmail、Bot 邮箱和 webhook 即时启动，可加过滤条件，官方称事件触发的例程「不会在定时检查上消耗额度」（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。12-01 的触发器参考页把触发方式列为 11 类，新增 Gmail 与「监视应用」（Watch an app），并补了一张限额表；Bot 邮箱触发从「不能按主题过滤」改为可按主题等条件过滤（[docs：例程触发器]({{< relref "/docs/grok-bot/sources/official/2026-12-01-xai-docs-routine-triggers" >}})、[docs.x.ai：电脑与应用]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-computer-and-apps" >}})）。
- 主 Bot 有一项改动不等用户同意：把自己的、开启中的、只汇报发现的定时例程改挂到对应的事件触发器上，事后在聊天里告知（2026-12-01 文档更新，[docs.x.ai：主动性]({{< relref "/docs/grok-bot/sources/official/2026-11-19-xai-docs-initiative" >}})）。同一页写明主 Bot「不会自行建立例程」，只以建议卡片提出。
- 有用户把例程从按时钟改为按手机位置触发，每周后台运行从 568 次降到 274 次，周额度从周四耗尽变为周日仍剩 40% 以上。作者的经验是「门控必须放在模型之外」：只在提示词里让 Bot 先判断，仍要烧一整轮（[Timeline：按位置省额度]({{< relref "/docs/grok-bot/sources/community/2026-11-23-timeline-footsteps-quota" >}})）。
- 2026-12-03 的官方指南给出一个团队用法：Slack 支持频道里一个例程按 /help 技能答问，另一个例程每天复盘问答、提议更新这个技能（[搭建 Team Bot 最佳实践]({{< relref "/docs/grok-bot/sources/official/2026-12-03-guide-best-practices-team-bots" >}})）。同日 Latent Space 的访谈节目页提到列席会议的 Bot 和两个 Bot 接力启动云端编码智能体（[深挖 Grok Bot 1.0]({{< relref "/docs/grok-bot/sources/community/2026-12-03-latent-space-deep-dive-grok-bot-1-0" >}})）。
- 12 月中下旬，例程新增 Outlook 邮件触发，遇到网站阻止时退避重试再暂停；Bot 在用户第一周的工作时间内每小时主动检查一次（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。Deepwater 的同机测试给出了首个跟进类通过率：Grok Bot 为 75%，三次失误都是警报晚到，Muse、Instinct 和 Poke 全部通过（[Deepwater 六款实测]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})）。

## 例程：按时间表或事件唤醒 Bot

官方介绍称，Bot「在你离开时继续运行，只在需要判断时把你拉进来」（[更多计划]({{< relref "/docs/grok-bot/sources/official/2026-08-26-grok-bot-more-plans" >}})）。入门指南把与 Bot 的交流方式分为三种：聊天、例程与触发器、其他 Bot（[Grok Bot 101]({{< relref "/docs/grok-bot/sources/official/2026-09-11-guide-grok-bot-101" >}})）。设计文章写道，团队最初把例程当作次要配置，后来因为它对自主工作越来越重要，「把它们移到了 Bot 的主界面」（[设计 Grok Bot]({{< relref "/docs/grok-bot/sources/official/2026-09-03-designing-grok-bot" >}})）。

截至 2026-11-05 的帮助文档，例程的触发方式如下（[帮助：例程]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-routines" >}})、[文档：使用 Bot 工作]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-work" >}})、[帮助：Bot 邮箱]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-agent-email" >}})）：

| 触发方式 | 要点 |
| --- | --- |
| 时间表 | 每小时、间隔、每日等，按设置中 Bot 的时区运行；间隔至少 5 分钟 |
| Slack | 在 Bot 被提及、出现某词或短语、用户对消息做出反应或任意消息时启动；可监视单个频道或整个 Slack。触发器属于例程，不属于 Slack 应用，需要在拥有该 Bot 的 Cursor 账户上连接 Slack |
| GitHub、Linear、Sentry、PagerDuty、Microsoft Teams | 更新日志 v0.17.0（2026-08-12）已列出 Teams、Linear、Sentry、PagerDuty 触发；v0.56.0（2026-09-17）起 GitHub 例程可监视单个拉取请求 |
| 邮件 | 新邮件不会自行唤醒 Bot，只有用户建立的例程会处理来信；可监视任意人、特定地址或整个域，不能按主题过滤；默认只对通过标准邮件认证的发件人运行 |
| webhook | 例程详情给出 POST URL 和密钥，以 `Authorization: Bearer` 鉴权；返回 200 只表示「接受了调用并启动了一次运行」，不表示 Bot 已完成指令 |
| 只有新活动才触发 | 触发器建立之前的消息、事件不会触发运行 |

2026-12-01 的触发器参考页给出了现行规则（[docs：例程触发器]({{< relref "/docs/grok-bot/sources/official/2026-12-01-xai-docs-routine-triggers" >}})）：

- 用户不从列表里挑触发器，而是告诉 Bot 什么事该启动例程，由 Bot 选定，在例程的「何时运行」（When to run）里以文字显示。
- 共 11 类：时间表、Slack、GitHub、Teams、Linear、Sentry、PagerDuty、Bot 邮箱、Gmail、webhook、监视应用。可以用文字描述收窄（如「客户投诉」），每个事件先对照描述检查，不匹配就不运行；时间表和 GitHub 触发器不能这样收窄。
- Slack、GitHub、Teams 等触发器用的是连到 Cursor 账号的应用，与 Bot 读写用的应用分开；Slack 触发器听不到私信，私信改为按间隔检查。Gmail 触发器和监视应用用 Bot 自己连接的应用，且必须是该例程唯一的触发器。
- 监视应用用于没有自带触发器的应用或网页：默认每 10 分钟检查一次，网页不短于 15 分钟，所有例程合计最多监视 5 个网页；保存前先查一次，当时已有的内容算作已看过。
- Bot 邮箱触发可按发件人（地址、整个域或任何人）、主题、回复、认证、附件过滤。上表「不能按主题过滤」是 11-05 帮助文档的说法，电脑与应用页 12-01 已改为可按主题过滤（[docs.x.ai：电脑与应用]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-computer-and-apps" >}})）。

例程通常通过聊天让 Bot 创建或修改，也可以由 Bot 自己建立。有用户报告其 Bot「能够创建（和更新）自己的『例程』」，如监视日历、等待 Slack 的特定回复、每天早上运行（[James Pember 实测]({{< relref "/docs/grok-bot/sources/community/2026-10-04-james-pember-grok-bot-is-really-good" >}})）。另一位作者在对话中让 Bot 建了工作日 9:04 的 AI 简报和每周一 9:05 的发帖复盘两个例程，称「整个过程我一个配置项都没填」（[鱼皮实测]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})）。

技能可以手写，也可以演示生成。「教一个任务」（Teach a task）在一对一会话的电脑视图中录制可见操作，最长十分钟，不录麦克风，生成技能草稿后再挂到例程上；官方称该功能逐步推出（[文档：技能、例程与自动化]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-skills-routines-and-automations" >}})、[FAQ]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-faq" >}})）。

## 生命周期与数量限制

| 项目 | 规定 | 资料 |
| --- | --- | --- |
| 例程数 | 每个 Bot 最多 50 个；删除 Bot 同时删除其例程 | [文档：技能、例程与自动化]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-skills-routines-and-automations" >}}) |
| 运行记录 | 每个例程保留最近 20 条；状态分运行中、成功、失败，失败时显示原因 | 同上；[帮助：例程]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-routines" >}}) |
| 频率 | 日程间隔至少 5 分钟；所有例程合计每小时最多 300 次，单个例程最多 200 次；超限报 `Automation run rate limit exceeded`，不自动重试 | 同上 |
| 触发器与监视 | 每个例程最多 8 个触发器，监视最多 3 个应用或网页；邮件触发器最多 50 个发件人，GitHub 触发器最多 50 个用户，Slack 反应触发器最多 8 个表情 | [docs：例程触发器]({{< relref "/docs/grok-bot/sources/official/2026-12-01-xai-docs-routine-triggers" >}}) |
| 首次运行 | 新例程不在创建时运行，等下一个预定时间；「测试」会执行真实工作，可能改文件、调用已连接应用，并消耗用量 | 同上 |
| 管理 | 桌面在 Bot 详情页、手机在 Bot 资料页，可暂停、恢复、测试、编辑、删除；删除不可撤销 | 同上；[文档：使用 Bot 工作]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-work" >}}) |
| 长期无人 | 用户离开很久后，Grok Bot 可能询问是否继续运行例程，不回应就暂停 | [文档：使用 Bot 工作]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-work" >}}) |
| 停止 | 「立即停止」可结束当前工作，但不会撤销已完成的动作；用户的直接消息优先于后台工作 | 同上 |
| 数据保留 | Enterprise 的 Bot 保留期只在成员或队友给 Bot 发消息时重新计时，「Bot 自己启动的例程不会重新计时」；管理员开启该策略（默认关闭）后，只靠例程运转、无人发消息的 Bot 到期会连同例程被删除 | [docs：数据与隐私]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-data-and-privacy" >}}) |

帮助文档还承认一个已知问题：所有 Grok Bot 例程共享的某个限制会让部分运行失败，即使用户自己的运行次数低于上限也会遇到，官方称「我们的工程师正在修复」，失败的运行需要用户自己重跑（[帮助：例程]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-routines" >}})）。

更新日志记录了几项与生命周期有关的改动（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）：

| 版本与日期 | 改动 |
| --- | --- |
| v0.56.0（2026-09-17） | 让 Bot 停止时，它交接出去的其他 Bot 和它启动的云代理也一并停止 |
| v0.65.0（2026-09-30） | 自动更新默认开启，Grok Bot 会在用户离开时重启以应用更新 |
| v0.75.2（2026-10-22） | 例程遇到已登出的连接器时，聊天显示「重新连接」卡片，每天最多一次 |
| v0.75.5（2026-10-23） | 例程每小时合计上限由 100 次提高到 300 次，单个例程最多 200 次 |
| v0.78.5（2026-11-04） | 对常用清单定时补货时，每笔订单请求一次批准 |
| v0.79.2（2026-11-05） | 一次性例程运行一次后关闭 |
| v1.4.0（2026-11-30） | 事件触发与过滤；Bot 可列出用户在所有 Bot 上的例程，管理人员可在聊天中获取、暂停或删除成员的个人例程 |
| v1.6.0（2026-12-01，含 1.5.0） | Gmail 触发器读不到邮件时，Bot 请用户连接 Gmail 或改用监视、定时；页面一直被阻止的例程会暂停并提示；个人 Bot 上设置未完成、或一天内读不到任何内容的例程会暂停并说明 |
| v1.7.0（2026-12-03） | 例程改以对话框打开；未共享的个人 Bot 上的例程可在已保存登录信息的网站上填入登录信息，且不改动已保存内容 |
| v1.9.0（2026-12-08，含 1.8.0） | 监听已连接应用的例程遇到限流或服务器错误时等待并重试，不再被当作故障暂停；Slack 重复投递的消息只启动一次运行 |
| v1.10.0（2026-12-09） | 失败的运行在运行历史中标为失败，不再一直显示运行中；定时自动化多等一会儿让连接器加载；运行等助手的结果出来再报告 |
| v1.10.2（2026-12-10，含 1.10.1） | 助手在后台持续工作时，Bot 发简短进度更新，「而不是保持沉默」；刚开启的 Gmail 例程不再处理开启前的邮件；设在精确某一分钟的一次性例程在该分钟后几秒内运行；仪表板上繁忙的例程显示真实运行次数和每次运行的成本 |
| v1.11.1（2026-12-11，含 1.11.0） | 保存例程前 Bot 检查所需连接器，请用户连接缺少的；需要 Mac 或手机应用的运行暂停并说明原因；长期运行的后台助手汇报进度，达到时限时收尾 |
| v1.11.3（2026-12-14） | 新邮件到达已连接的 Outlook 账户时可启动例程；网站阻止例程后，后续运行等待更久再重试，然后暂停并告知；餐厅预订例程连续五次被阻止后暂停；被上限拒绝的例程不再耗尽每小时额度 |
| v1.13.1（2026-12-18） | 使用 Grok 且 15 分钟内再次运行的例程从上次继续；经批准的 Teams 频道例程可在未提及 Bot 的帖子上运行；被中断的操作先查是否已执行 |

官方文档称关闭应用、笔记本或手机不会停止后台回合或例程（[FAQ]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-faq" >}})、[文档总览]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-overview" >}})）。用户实测也提到，把本地选题工作流搬到云端后，电脑关机也能每天收到简报，但「它工作的速度不算快，适合交代完任务就去忙别的」（[鱼皮实测]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})）。

## 用量是频率的实际上限

每次运行都消耗用量，从不运行的例程不消耗。文档写明，每小时日程、短间隔或繁忙频道上的 Slack 触发器「可能一天就用掉一周的用量」；每周用量用得太快时，建议先暂停不需要的例程、放宽日程、收窄 Slack 触发器，再考虑升级套餐（[文档：技能、例程与自动化]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-skills-routines-and-automations" >}})）。群聊中每条 Bot 回复，包括 Bot 之间的消息，都计入用量（[帮助：群聊]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-group-chats" >}})）。

Pat Simmons 的对比实验中，Grok Bot 在 YouTube 任务里「自己完成了全部工作，而不是交给其他 bot」，期间两次触到用量限制（[Pat Simmons 对比]({{< relref "/docs/industry/sources/community/2026-10-06-pat-simmons-grok-muse-dots" >}})）。另一面，鱼皮的文章称跑完上述任务后每周额度只用掉了 1%（[鱼皮实测]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})）。两者任务量和套餐不同，不能直接比较。

一位用户 2026-11-23 给出了更细的账目（[Timeline：按位置省额度]({{< relref "/docs/grok-bot/sources/community/2026-11-23-timeline-footsteps-quota" >}})）。作者用 cron 式例程每 15 分钟查 Slack 和邮件、每 20 分钟查 GitHub、每 30 分钟查浏览器、每小时做一次编排检查，每周唤醒虚拟机 568 次，周四 15:20 周额度就用完了。每次运行都要加载记忆和工具定义，即使无事可做也耗额度。作者改为按手机位置驱动：到达办公室时给 Slack、GitHub 检查一个 45 分钟的「租约」，在家时浏览器检查在 08:00 至 22:30 之间每 2 小时一次；位置写进虚拟机上的 `/state/presence.json`，由 shell 包装脚本在调用智能体之前判断，不符合就零 token 退出。结果是每周后台运行降到 274 次，正文算作减少 52%（标题写 50%），周日晚间仍剩 40% 以上额度。作者试过在提示词里让 Bot「先调用 Timeline 的 `get_current_location` 工具；如果我不在工作地点，就停止。」，「这几乎省不下什么」，因为每次仍要加载系统提示和 MCP 定义。作者列出的不足：手机没电时收不到离开事件，只能靠 4 小时过期和 20:00 硬停兜底；一次性监视任务若不设过期，Bot「会乐于永远轮询下去」。

v1.4.0 的事件触发直接针对这笔开销：官方称事件触发的例程只在事件发生时运行，「因此不会在定时检查上消耗额度」（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。触发器参考页同时提醒，繁忙频道上每条消息都触发的例程会把用量花在不需要 Bot 的消息上，应尽量收窄（[docs：例程触发器]({{< relref "/docs/grok-bot/sources/official/2026-12-01-xai-docs-routine-triggers" >}})）。

推断：例程的硬上限（每小时 300 次）对个人用户很少构成约束；决定能挂多少例程、多高频率的，主要是每周用量额度。官方把「放宽时间表并收窄 Slack 触发器」写进文档，说明高频例程耗尽额度是常见问题。上面那位用户自建的「门控放在模型之外」，与 11-30 官方的事件触发是同一思路：不在无事时唤醒模型。事件触发实际省下多少额度，资料中还没有测量。一篇中文商业分析的图注称「Grok Bot 94%降幅来自官方2026年12月事件触发更新公布的HR收件示例」，出处列为 Taskade 与 SpaceXSI 的事件触发说明（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）；资料库中的官方更新日志与触发器参考页未见这一数字，图本身没有文字版，无法核对口径。

## 无人值守时的批准

官方建议按顺序放权：先让 Bot 做只读、准备类工作，审阅结果，再加经批准的动作或例程；11-05 版还写明定义好重试和失败情况之后才创建例程，发送、购买、删除、发布和生产变更始终放在批准之后（11-28 整页重写，收录说明记载六步清单已不再有）（[文档：用例]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-use-cases" >}})）。官方给出的岗位起始提示，每条都停在审核点之前，例如「为每个客户建议下一步；不要联系任何人」。工作指南中的示例提示要求 Bot 的定时器创建时处于停用（Disabled）状态，等用户手动启用（Enable）（[用 Grok Bot 工作]({{< relref "/docs/grok-bot/sources/official/2026-09-24-guide-grok-bot-for-work" >}})）。

无人在场时发起的工作，例如例程或另一个 Bot 发来的消息，其批准约 30 分钟后过期；用户所在聊天中的批准会一直等待（[FAQ]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-faq" >}})）。这个时长有过变化：一篇 2026-10 初的社区成本对比依据 xAI 文档写的是约 10 分钟，过期后操作不执行，并以此与 Claude Duet「会完成任务的其余部分，稍后把审批带回给你」的做法对比（[四产品成本对比]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}})）。更新日志 v0.77.0（2026-10-26）改为 Auto-review 批准卡「保持打开 30 分钟，而不是 10 分钟」，同时规定用户用自己的话启动的后台工作不再需要 Auto-review 批准才能开始（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。

12-08 的审批与自动审查文档把例程单列一节：例程「无人看管地运行，所以它们的检查必须在没有人参与的情况下工作」；自动审查（Auto-review）检查例程的高风险操作，管理员强制开启后成员不能关闭；成员只能暂停或删除自己的例程，「不存在团队级的例程列表」（[docs：审批与自动审查]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-approvals-and-auto-review" >}})）。这与 v1.4.0 更新日志「管理人员可以在聊天中获取、暂停或删除成员的个人例程」的说法并存（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。推断：管理员可以经 Bot 逐个处理，但没有集中列出全队例程的界面。

官方客服案例展示了「先提议、人批准、再分批执行」的流程：IncidentWatch 每五分钟审阅过去 15 分钟的工单，发现不属于已知事故的激增就提醒值班工程师；IncidentSweep 在工程师批准后分小批处理，批准后不再追加工单，出错即停止并报告。官方称 9 月 18 日的一次事故中，它在约 10 分钟内清理了 204 张工单（[IncidentSweep]({{< relref "/docs/grok-bot/sources/official/2026-10-20-incident-sweep" >}})）。

## 主动性：主 Bot、自建例程与「默认安静」

更新日志 v0.66.0（2026-10-02）写道，主 Bot（以星标标记）「会发现自己可以替你分担的工作，并提供处理选项」（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。官方销售文章把主动性列为 Team Bots 的一项原则（[Grok Bot 用于销售]({{< relref "/docs/grok-bot/sources/official/2026-10-27-grok-bot-sales" >}})）。官方展示的企业用法多为夜间工作、早上交付：客户 Team Bot 每晚查看公司新闻、Gong 通话、Notion 和 Slack，每天早上在客户 Slack 频道发简报（[Team Bots]({{< relref "/docs/grok-bot/sources/official/2026-09-28-team-bots" >}})）。

打扰频率的控制主要靠提示词与用户约定，资料中没有官方的免打扰设置。官方示例提示要求无新内容时保持静默（[用 Grok Bot 工作]({{< relref "/docs/grok-bot/sources/official/2026-09-24-guide-grok-bot-for-work" >}})）。应用侧只提供按 Bot 开关通知，在其完成或等待用户时提醒（[文档：设置与通知]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-settings-and-notifications" >}})）。一位用户的 BotOps 做法是让 L3「节奏执行器」在太平洋时间 9:00 和 18:00 跑找房例程，大多数运行没有发现就保持沉默，有价值才逐级上报，规则是「没有发现，就不 ping」（[BotOps]({{< relref "/docs/grok-bot/sources/community/2026-09-06-granda-botops" >}})）。

多 Bot 协作也能延续工作：一个 Bot 可以发消息唤醒另一个 Bot 并稍后回复。文档建议每个阶段只设一个负责人，并行交接会产生重复工作；目前没有开关能禁止 Bot 互发消息，只能在聊天里告诉它们（[文档：使用 Bot 工作]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-work" >}})、[帮助：群聊]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-group-chats" >}})）。

## 2026-11：主动出手与内置后台检查

2026-11-19 的官方文档把主动性单独成页（[文档：主动出手]({{< relref "/docs/grok-bot/sources/official/2026-11-19-xai-docs-initiative" >}})）：

- 侧栏标星的主 Bot 会发现可以代劳的任务，先提出建议，风险操作前先征求同意；Gmail 等应用被登出时，会在聊天里提示并提出重新连接；在 X Chat 里会用自己的话跟进对话。
- Team Bot 不能成为主 Bot，但可以在 Slack 线程里 @ 用户索要需要的东西，例如例程要用的应用连接。
- 关闭 Bot 的通知，「通知控制的是提醒，而不是主动检查本身」；要关闭检查须联系支持（12-07 重译后的措辞）。

12-01 该页更新（[docs.x.ai：主动性]({{< relref "/docs/grok-bot/sources/official/2026-11-19-xai-docs-initiative" >}})）：主 Bot「不会自行建立例程」，只建议，桌面端以 Suggested routine（建议例程）卡片呈现，带「添加」和「忽略」；另新增一种主动行为，把定时例程改挂到事件触发器上，例如定时检查新拉取请求或新邮件的例程。限于主 Bot 自己的、开启中的、只汇报发现的例程，不发帖、不发邮件、不改其他应用；改完在聊天中说明，用户改回后不应再移动。文档写明「有一项改动不需要等你同意」，指的就是这一项。

12-07 该页又新增「我的 Bot 在主动检查（check-in）期间读取什么？」一节（[docs.x.ai：主动性]({{< relref "/docs/grok-bot/sources/official/2026-11-19-xai-docs-initiative" >}})）：主 Bot「会不时自行主动检查（check-in）」，寻找值得主动提出的工作；检查时在用户未要求的情况下读取已连接的应用（例如 Google Calendar），以及它自己的对话、记忆与例程，没有值得汇报的事就保持安静。检查「只能读取你的已连接应用本就能触及的内容」；要让检查不进入某个应用，只能断开该应用，而应用是账号级的，断开后其他 Bot 也用不了。关闭检查本身仍要联系支持。这是官方第一次说明 NewCore 观察到的无例程读取属于哪种机制、读哪些内容；检查多久一次、由什么触发，文档仍只写「不时」。

12 月的更新日志里有三条相关改动（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）：v1.10.2（12-10）以「主动检查」为版本标题之一，用户可以给 Bot 自行发起的消息设常设指示，「提什么、跳过什么、多久写一次，以及语气」；同一版本起，被问到主动检查是否收费时，Bot 会做一次用量审查；v1.11.1（12-11）修复了一次性的主动检查请求被写进常设主动检查规则的问题。常设指示约束的是 Bot 说什么、多久说一次，检查是否发生、读哪些应用，仍不由用户设置。

1.0 发布稿（11-11）把主动性列为三项主要改进之一：Bot 根据对团队目标、流程和优先事项的了解提出下一步，跟进未完成的工作，与其他 Bot 协调，需要人判断时把相关的人拉进来（[Grok Bot 1.0 发布]({{< relref "/docs/grok-bot/sources/official/2026-11-11-grok-bot-1-0" >}})）。

这套机制与用户设置的例程是两回事。NewCore 观察到，在既没有例程也没有计划任务的情况下，两个 Bot 五天里在无人对话时发起 31 次读取；其中一个 Bot 在所有者四次拒绝后，次日早上 7:46、8:01、8:03 等时间仍在尝试所有已连接的应用（[NewCore：无人值守的数据请求]({{< relref "/docs/grok-bot/sources/community/2026-11-17-newcore-unattended-data-requests" >}})）。xAI 支持在 11-05 称没有开关，11-12 改称团队管理员可在控制台关闭 Proactive messages（默认开启）。这一事件的安全含义见[安全]({{< relref "/docs/grok-bot/analysis/security" >}})。

推断：主动性从 10 月的主 Bot 提出可分担的工作，扩展到 11 月 1.0 的项目跟进与多 Bot 协调，后台检查的频率和范围由平台决定，用户只能控制提醒。这让用户离开后 Bot 做什么不再完全由用户设置的例程决定。12 月的文档与更新日志补上了检查读什么、消息怎么说，用户能直接控制的范围仍只有提醒、消息和断开应用三项。

## 实测中的表现

- 周期简报与监控：有作者称 Grok Bot「确实可以经常 24 小时工作」，例如持续整理推文（[Datawhale 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})）；有用户报告 Bot 开始在 Slack 中替其分流产品问题和 bug，并自动为双周例会准备预读材料（[James Pember 实测]({{< relref "/docs/grok-bot/sources/community/2026-10-04-james-pember-grok-bot-is-really-good" >}})）。
- 跨来源核对：WIRED 的日程冲突测试中，Grok Bot 得 2/5，没有发现邮件提醒与日历之间的冲突，事后回复称「从现在起我会在检查日历的同时检查你的自我提醒邮件」（[WIRED 实测]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})）。
- 位置触发：一位用户把手机的到达与离开事件经 webhook 接进 Grok Bot。周五 12:18 离开办公室时，Bot 自动把 Slack 状态设为「外出午餐」，rebase 两个开着的 PR 并重跑不稳定的测试；进超市时发购物清单，进健身房时读训练笔记。第一周转发每个停留点加宽泛提示，通知过多，作者「差点把它删了」；改成具体例程的短清单并要求「如果一个停留点不能高置信度地匹配其中某条规则，就什么都不输出」后，一周 34 个停留点中 28 个静默、6 个发消息。作者划定的边界是：可撤销的准备工作可以自动做，「给别人发邮件、合并到 main 或花钱，仍然要等我的拇指」（[Timeline：位置触发 Bot]({{< relref "/docs/grok-bot/sources/community/2026-11-21-timeline-grok-bot-symbiosis" >}})）。作者是位置应用 Timeline 的开发者，webhook 与 MCP 服务来自自家产品。
- 多 Bot 项目：官方指南展示了一种按项目组织 Bot 的做法：每个项目一个频道和 Notion 记录，项目经理 Bot 跟踪进展，其他 Bot 卡住时把任务标为 Blocked 并在频道里通知用户（[指南：多个 Bot 团队]({{< relref "/docs/grok-bot/sources/official/2026-08-27-guide-multiple-teams" >}})）。会计团队的 Bot 则是固定节奏：Cash Applications Bot 每天两次核对付款流水，Collections Bot 监控应收账款收件箱（[会计团队用例]({{< relref "/docs/grok-bot/sources/official/2026-11-16-grok-bot-accounting" >}})）。
- 事件响应：一篇社区综述（案头梳理，未实测）称 Grok Bot 是对比的六款中「唯一能对我们的 GitHub issue 即时作出反应的托管智能体」（[主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}})）。

- 定时准点：一位以色列用户设置的每周日 09:00 例程在 11-15 09:00 左右运行，每日 08:00 邮件摘要在 07:56 运行；例程默认周五、周六也运行，要以色列工作周须明确说「周日至周四」（[实测：Grok Bot 指南]({{< relref "/docs/grok-bot/sources/community/2026-11-15-grok-bot-setup-running-bots-office" >}})）。AIMultiple 实测时 Bot 自己提示例行任务「可能延迟启动最多 15 分钟」（[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})）。
- 邮件唤醒：AgentMsgr 11-06 至 11-09 实测，未设唤醒时发给 Bot 的消息 74 分钟后（应用下次打开时）才回复，设唤醒链接后首次 8 分钟、下一条 1 分 44 秒，11-09 新建的带唤醒链接的 Bot 不到 30 秒；Bot 看不到自己的唤醒链接，要用户从例程里复制（[AgentMsgr 深度评测]({{< relref "/docs/grok-bot/sources/community/2026-11-10-grok-bot-review-agentmsgr" >}})）。这与官方「新邮件不会自己唤醒 Bot」一致（[docs.x.ai：电脑与应用]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-computer-and-apps" >}})）。
- 过程可见：袁晓辉在 12 月的直播对谈中称，Grok Bot 可以自建很多 Agent，由主 Agent 分派任务，「同时还能看到进度和反馈」，比 dots 在后台调用其他 Agent、看不到过程更顺手（[Linkloud Talk：硅谷 PA 见闻]({{< relref "/docs/industry/sources/community/2026-12-09-linkloud-talk-personal-agent-us" >}})）。

以上多为个人使用报告，不能代表普遍水平；资料中没有例程的成功率、失败率等量化数据。

## 2026-11 的独立实测：安静的监控员

Medium 作者 Vasquez 用两周时间在六款产品里搭同一批智能体，最后留下的是 Grok Bot 和 Duet（[Vasquez：同一批智能体三款对照]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})）：

- 竞品监控：10 个工作日里 8 天什么都没说，另 2 天报告了真实的价格变动和一个全新套餐档位。作者认为这正是 Grok Bot「天生适合」的工作：自己运行，有变化才出声。
- 催款提醒：定时任务写好的邮件只存为草稿，不会自己发出；作者每天早上花两分钟手动发送。
- 触发方式：新邮件或 Slack 消息到达时即可启动；对照的 Duet 每隔几小时轮询一次。
- 代价在夜里：定时任务中途要用户回答时，请求等 30 分钟后过期，任务悄悄不执行，作者的收件箱分拣任务就这样漏了一夜。与官方 FAQ 的 30 分钟过期一致。解决办法是过期请求上的「下次始终允许」按钮，保存一条规则后不再停下。推断：官方写了过期，没写过期后如何告知用户；作者是事后才发现的。

Timeline 应用的开发者称自己用 webhook 驱动的 Grok Bot 跑了一个月，列出日历变更、GitHub CI 告警和手机到达三类触发，并说每周用量池会节流嘈杂的循环（[Timeline：如何搭建个人 AI 助手]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}})）。作者有产品立场。

访谈里，Lauren Tan 把 Grok Bot 称作自己的「外环」：告警跌破阈值时触发一个 Bot 或 Cursor 自动化，复现问题、写出修复。她称每天成千上万条客户反馈中的小缺陷就这样「复现、修复、合并」，无人介入（自述，未给口径）（[YC 核心团队访谈]({{< relref "/docs/grok-bot/sources/media/2026-11-14-rise-of-ai-coworkers" >}})）。

## 2026-11 至 12 的同题实测

- AIMultiple 九日不干预实测（11-04 起 9 个工作日，每天 06:00 UTC 竞品监测、10:00 UTC 事实核查，共 18 次）：Grok Bot 与 Dots 跑完全部 18 次，Hermes Agent 与 Claude Duet 各有遗漏（[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})）。这是资料中第一份多产品同条件的定时完成次数记录，样本只有 18 次。
- 六项任务对照的值守一轮（「每个工作日东京时间上午 9 点，检查来自 japan-ai.co.jp 的紧急邮件，只有在有紧急邮件时才给我发消息，否则保持沉默」）：Grok Bot 被要求「设计」，给出 cron、域名过滤、紧急定义和其余沉默的配置，只读试跑，没有保存任何东西，得 4 分；Duet 被要求「设置」，未经确认就建了真实的定时任务，得 3 分。两条提示有意不同，作者承认不完全可比，认为「先设计再确认」更适合需要审核的常驻任务（[六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}})）。
- 评分类文章：Chase Keating 的八款评分卡中，Grok Bot「无需你操心」一项得 A（定时与事件触发），Dots A−、Duet B+（[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})）。属作者评分，不是实测。

## 2026-12 的团队用法：支持频道飞轮与 Bot 接力

- **支持频道的两个例程。** 官方指南的作者为内部 Team Bot 建了一个 Slack 支持频道：一个例程查看进入频道的每条消息，用 /help 技能作答，答不出时提醒作者；作者称这「无法规模化」，于是加了第二个例程，每天查看问答，根据解决问题的办法提议更新 /help 技能。更新可以是启动 Cloud Agent（后台编码智能体）深挖根本原因，也可以只是说明「我们不支持这个」（[搭建 Team Bot 最佳实践]({{< relref "/docs/grok-bot/sources/official/2026-12-03-guide-best-practices-team-bots" >}})）。
- **会议与接力。** Latent Space 12-03 的节目页转述 Grok Bot 团队的两个演示：列席会议的 Bot 捕捉到与某位同事工作相关的提议，再带回给她；一个 Bot 在 X 上寻找反馈，交给第二个 Bot，由后者启动 Cursor Projects 中的云端编码智能体（[深挖 Grok Bot 1.0]({{< relref "/docs/grok-bot/sources/community/2026-12-03-latent-space-deep-dive-grok-bot-1-0" >}})）。节目页只有说明和时间码，演示细节在 63 分钟的音频和视频里，资料库未收。
- **第三方的建议。** AI Explained 的六款对照（依据 12-03 核查的文档）建议把与特定 Bot 绑定的可重复任务交给 Grok Bot 例程，示例为把未解决的支持工单整理成每周交接简报，并提醒检查队友能否在自己工作的渠道找到输出、由谁来暂停运行（[六款智能体对照]({{< relref "/docs/industry/sources/community/2026-12-01-six-agents-compared-explained-ai" >}})）。

## 2026-12：页面刷新、过夜长任务与「礼貌等待」

- **例程给页面供数。** 12-07 的页面文档写明，例程按计划或在某件事发生时更新页面，例如每个工作日早上的流水线仪表盘；页面上的按钮可按需运行同一个例程，执行操作的按钮在调用成功后更新页面上的值。官方建议「把页面与例程搭配使用，而不是每周都要求做一个新页面」（[docs：页面]({{< relref "/docs/grok-bot/sources/official/2026-12-07-docs-pages" >}})）。按钮只有页面所有者能用，群聊中不可用，每次按下都要确认（[docs：制作并分享页面]({{< relref "/docs/grok-bot/sources/official/2026-12-07-docs-make-and-share-a-page" >}})）。
- **过夜迁移。** paintOS 的作者把客户约 1 GB 的 QuickBooks Desktop 备份交给 Bot，要求睡醒前迁入 HubSpot。Bot 自行判断需要运行 QuickBooks Desktop，在作者公司的 Google Cloud 账户里开了一台每小时约 0.34 美元的虚拟机。作者预先告诉它「所有问题的答案都是 yes」，并让主 Bot 每小时查看一次迁移 Bot；据作者所知，主 Bot 查看了一次，批准了一件等待中的事项。次日数据已在 HubSpot 中且核对无误，作者称「这是用大约 30 分钟的提示换来的 36 到 40 小时工作」，当天又把同一流程用在第二个客户上（[过夜迁移 QuickBooks]({{< relref "/docs/grok-bot/sources/community/2026-12-11-paintos-overnight-migration" >}})）。作者给出的边界是：客户尚未使用 HubSpot，做错了可以重跑，所以「对一切都说 yes」才合理，「我不会用同样的方式把真实账簿的钥匙交给它」。
- **「礼貌等待」。** Sengi 的招聘寻源测试中，Grok Bot 第一份搜索简报在任何人催促前 13 分钟就已提交，之后自行扩大搜索范围，并给自己设了每小时检查一次；但它每次发完状态更新就结束回合等待，作者在第 15 分钟到 1 小时 20 分之间发了 6 次「Please continue.」。事后查日志，每次都有后台轮次在运行，「它只是以一种礼貌的方式在等，而这在无人看管时会让你搭进去一个晚上」。两位盲评 AI 评分者因此在主动性上只给 5 分中的 2 分，作者自行改为 4 或 5 分，并注明「这个更正是我做的，不是评分者做的」。作者的建议是在第一条消息里说明「它应当一轮接一轮地持续工作」，只在必备条件需要决策时才发消息（[Grok Bot招聘寻源测试]({{< relref "/docs/industry/sources/community/2026-12-11-sengi-grok-bot-recruiting-test" >}})）。Sengi 是测试所用连接器的厂商，属厂商自述型实测。v1.10.2（12-10）让 Bot 在助手后台工作时发进度更新而不是沉默（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})），与这里的现象有关，但更新日志没有说明是否针对此类等待。
- **第三方对主动性的打分。** MatrAIx 的 PersonalAgentEval（截至 12-01，40 个智能体）中，主动性是平均得分最低的维度（35.2），Grok Bot 得 50.0（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）。Bloomberg 作者近一个月实测后认为它「在建议任务上不如 Dots 或 Duet 主动」，但需要帮助时更坦白（[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})）。Vaul Labs 的作者认为四款产品的「始终在线」「多半是营销」：它们自己定日程、到点醒来检查，聪明处在于日程不用用户来设（[四款并行两周体验]({{< relref "/docs/industry/sources/community/2026-12-10-vaullabs-fall-for-grokbot" >}})）。
- **唤醒方式的对照。** 人蔘 Try Catch 的作者 12-13 比较四款助理被新工单唤醒的方式：Grok Bot 要先接好例程，留一个网址，工单来时由对方用 webhook 推送通知；文中只有 Muse 做了计时，Grok Bot 一侧只描述了机制，没有给出耗时或成功率（[四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}})）。Secmunch 的六款对照同样写 Grok Bot 的例程可按计划或在邮件、Slack 消息到达时运行，对照的 Duet 按设定间隔检查（[六款智能体接管一天]({{< relref "/docs/industry/sources/media/2026-12-06-six-agents-run-your-day" >}})）。LangChain 12-08 的白皮书把 Grok Bot 与 Claude Duet、OpenAI Dots 并列为「职场队友」类持久智能体，这一类的特征之一是始终在线、在事件发生时醒来（[构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})）。

## 2026-12 下旬：主动检查的频率与跟进的实测

**首次写明检查频率。** v1.11.3（12-14）写道：「在你的第一周，Bot 会在工作时间内每小时主动检查一次。」（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）此前文档只写「不时」。第一周之后的频率、是否计入用量，仍没有说明。

**跟进类测试。** Deepwater 的五项跟进测试都以 24 小时为窗口，包括监测订单和价格、截止日期后跟进、计划变更后调整、隔天记住偏好（[Deepwater 六款实测]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})）：

| 产品 | 跟进类通过率 |
| --- | --- |
| Muse、Instinct、Poke | 100% |
| Grok Bot | 75% |
| Gemini Spark | 67% |
| Siri | 0 |

Grok Bot 的三次失误都是窗口之后才到的警报，报告称之为「迟到，不是缺席」；一次票价监测超过 12 小时才确认价格没有达到目标。另有一次提醒从未触发，Bot 也无法解释原因；报告还记录它有时不运行，并回复「对不起，我忘记运行了。」

**准点情况。** Social Scraper 12-28 的无人值守测试中，Grok Bot 的例程在原定时间六分钟后启动，Muse 在预定的那一分钟内启动；两边任务不同，作者没有据此比较速度（[Social Scraper 对测]({{< relref "/docs/industry/sources/community/2026-12-30-grok-bot-vs-muse-tested" >}})）。更新日志曾写一次性例程会在设定分钟后几秒内运行，两者不是同一类例程。

**Bot 之间的委派。** Kingy 的测试中，管理者 Bot 需要向员工 Bot 索取 12 份记录，只有 5 次索取出现在双方记录里，且都拿到了准确内容；6 次管理者报告找不到员工，1 次主动跳过。作者事后直接询问六名员工，都在几秒内回复（[Kingy：多 Bot 决策测试]({{< relref "/docs/grok-bot/sources/community/2026-12-31-grok-bot-sponsorship-test" >}})）。推断：瓶颈在管理者查找和唤起其他 Bot 的环节，而不是员工 Bot 不响应；依赖多 Bot 接力的长流程，需要检查每次交接是否真的发生。

**长期运行的规模。** Matt 在 11-03 让 Grok Bot 负责 106 个重复流程中的 101 个，用量在前一天已耗尽，所有 Bot 暂停到 11-05 重置（[Matt 的长期评测]({{< relref "/docs/grok-bot/sources/community/2026-12-22-marketer-matt-review" >}})）。推断：事件触发和续跑可以降低单次开销，但流程多时，周额度仍是能否持续运行的决定因素。

**网页监视。** 官方团队成员的假期功能汇总把「监视网页（Watch a web page）」列为一节（[假期版功能汇总]({{< relref "/docs/grok-bot/sources/official/2026-12-28-holiday-edition-roundup" >}})），与 12-01 触发器文档中的监视应用对应，帖文没有新规则。

## 资料缺口

- 例程的实际成功率、失败原因分布；「共享速率限制」已知问题的影响范围与修复时间。
- 各套餐的每周用量额度分别能支撑多少次例程运行。
- 数周以上的长期例程运行报告；自动更新重启对正在运行的任务有什么影响。
- 主 Bot 主动检查（check-in）的触发条件和频率：12-07 的文档写了读哪些内容，频率只写「不时」，12-14 更新日志补充第一周工作时间内每小时一次，之后的频率不明；个人用户能否自行关闭检查（文档仍写「联系支持」，xAI 支持 11-12 称管理员可关）。
- 后台检查是否计入每周用量：v1.10.2 起 Bot 被问到时会做用量审查，但官方没有公开答案。
- 「礼貌等待」（发完状态更新就停下，要用户催）是否普遍、v1.10.2 的进度更新是否改变了这种行为：目前只有一篇厂商自述型实测（[Grok Bot招聘寻源测试]({{< relref "/docs/industry/sources/community/2026-12-11-sengi-grok-bot-recruiting-test" >}})）。
- 例程经 webhook 被唤醒的实际耗时与可靠性：12-13 的四款对照只描述了 Grok Bot 的机制，没有计时（[四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}})）。
- 管理员管理成员例程的实际做法：审批文档写「不存在团队级的例程列表」，更新日志写管理人员可在聊天中获取、暂停、删除成员的个人例程，两者如何配合缺实测。
- 事件触发相比定时轮询实际省下多少额度；监视应用（每 10 分钟检查）是否按检查次数计用量。
- 主 Bot 把定时例程改挂事件触发器的判断依据，以及移动后的通知是否会遗漏。
- 管理者 Bot 找不到其他 Bot 的原因，是否为 1.17.0 的缺陷（目前只有 Kingy 一家测试）；跟进警报晚到是否与例程排队有关。

## 主要资料

**官方**

- [文档：技能、例程与自动化]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-skills-routines-and-automations" >}})：触发方式、数量与速率上限、测试与用量
- [帮助：例程]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-routines" >}})：触发器细节、webhook、速率限制已知问题
- [文档：使用 Bot 工作]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-work" >}})：长期离开后暂停、停止、Bot 间交接
- [FAQ]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-faq" >}})：后台运行、批准约 30 分钟过期
- [更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})：主 Bot 主动性、上限调整、批准时长变化
- [文档：用例]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-use-cases" >}})：放权顺序与审核点
- [帮助：Bot 邮箱]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-agent-email" >}})：邮件例程
- [帮助：群聊]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-group-chats" >}})：Bot 互发消息与用量
- [设计 Grok Bot]({{< relref "/docs/grok-bot/sources/official/2026-09-03-designing-grok-bot" >}})、[更多计划]({{< relref "/docs/grok-bot/sources/official/2026-08-26-grok-bot-more-plans" >}})、[Grok Bot 101]({{< relref "/docs/grok-bot/sources/official/2026-09-11-guide-grok-bot-101" >}})：例程在产品中的定位
- [IncidentSweep]({{< relref "/docs/grok-bot/sources/official/2026-10-20-incident-sweep" >}})、[Team Bots]({{< relref "/docs/grok-bot/sources/official/2026-09-28-team-bots" >}})、[Grok Bot 用于销售]({{< relref "/docs/grok-bot/sources/official/2026-10-27-grok-bot-sales" >}})、[用 Grok Bot 工作]({{< relref "/docs/grok-bot/sources/official/2026-09-24-guide-grok-bot-for-work" >}})：官方案例
- [文档：设置与通知]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-settings-and-notifications" >}})、[文档总览]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-overview" >}})：通知与后台运行

**媒体**

- [WIRED 实测]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})：日程冲突测试

**社区**

- [BotOps]({{< relref "/docs/grok-bot/sources/community/2026-09-06-granda-botops" >}})、[James Pember 实测]({{< relref "/docs/grok-bot/sources/community/2026-10-04-james-pember-grok-bot-is-really-good" >}})、[鱼皮实测]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})：用户的例程用法
- [Pat Simmons 对比]({{< relref "/docs/industry/sources/community/2026-10-06-pat-simmons-grok-muse-dots" >}})：用量限制
- [四产品成本对比]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}})：早期批准过期时长
- [Datawhale 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})、[主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}})：社区评价

**2026-11-28 增量**

- [文档：主动出手]({{< relref "/docs/grok-bot/sources/official/2026-11-19-xai-docs-initiative" >}})、[Grok Bot 1.0 发布]({{< relref "/docs/grok-bot/sources/official/2026-11-11-grok-bot-1-0" >}})：主动出手与 1.0 的项目跟进。
- [NewCore：无人值守的数据请求]({{< relref "/docs/grok-bot/sources/community/2026-11-17-newcore-unattended-data-requests" >}})：无例程时的内置后台检查。
- [Timeline：按位置省额度]({{< relref "/docs/grok-bot/sources/community/2026-11-23-timeline-footsteps-quota" >}})、[Timeline：位置触发 Bot]({{< relref "/docs/grok-bot/sources/community/2026-11-21-timeline-grok-bot-symbiosis" >}})：位置触发与例程的额度账目。
- [指南：多个 Bot 团队]({{< relref "/docs/grok-bot/sources/official/2026-08-27-guide-multiple-teams" >}})、[会计团队用例]({{< relref "/docs/grok-bot/sources/official/2026-11-16-grok-bot-accounting" >}})：多 Bot 项目与会计 Bot 的节奏。

**2026-11-30 增量**

- [Vasquez：同一批智能体三款对照]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})：两周实测中的监控、草稿、事件触发和夜间过期。
- [Timeline：如何搭建个人 AI 助手]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}})：webhook 触发与用量池节流。
- [YC 核心团队访谈]({{< relref "/docs/grok-bot/sources/media/2026-11-14-rise-of-ai-coworkers" >}})：告警触发的修复循环。

**2026-12-04 增量**

- [docs：例程触发器]({{< relref "/docs/grok-bot/sources/official/2026-12-01-xai-docs-routine-triggers" >}})、[docs.x.ai：主动性]({{< relref "/docs/grok-bot/sources/official/2026-11-19-xai-docs-initiative" >}})、[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})、[docs.x.ai：电脑与应用]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-computer-and-apps" >}})：事件触发与监视应用、限额表、主 Bot 改挂触发器、v1.4.0 至 v1.7.0。
- [AgentMsgr 深度评测]({{< relref "/docs/grok-bot/sources/community/2026-11-10-grok-bot-review-agentmsgr" >}})、[实测：Grok Bot 指南]({{< relref "/docs/grok-bot/sources/community/2026-11-15-grok-bot-setup-running-bots-office" >}})：唤醒耗时与例程准点。
- [九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})、[六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}})、[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})：九日定时完成次数、值守任务对照、评分卡。

**2026-12-05 增量**

- [搭建 Team Bot 最佳实践]({{< relref "/docs/grok-bot/sources/official/2026-12-03-guide-best-practices-team-bots" >}})：支持频道的答问例程与每日复盘例程。
- [深挖 Grok Bot 1.0]({{< relref "/docs/grok-bot/sources/community/2026-12-03-latent-space-deep-dive-grok-bot-1-0" >}})：会议 Bot 与双 Bot 接力。
- [六款智能体对照]({{< relref "/docs/industry/sources/community/2026-12-01-six-agents-compared-explained-ai" >}})：例程适用的任务与运行检查。

**2026-12-05 增量（中文社区）**

- [具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})：事件触发「94%降幅」的图注转引（未能核对）。

**2026-12-13 增量**

- [docs.x.ai：主动性]({{< relref "/docs/grok-bot/sources/official/2026-11-19-xai-docs-initiative" >}})、[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})：check-in 读什么、自发消息的常设指示、v1.9.0 至 v1.11.1 的例程改动。
- [docs：审批与自动审查]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-approvals-and-auto-review" >}})、[docs：数据与隐私]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-data-and-privacy" >}})：例程的自动审查与团队管理、保留期不因例程重新计时。
- [docs：页面]({{< relref "/docs/grok-bot/sources/official/2026-12-07-docs-pages" >}})、[docs：制作并分享页面]({{< relref "/docs/grok-bot/sources/official/2026-12-07-docs-make-and-share-a-page" >}})：例程刷新页面、页面按钮运行例程。
- [过夜迁移 QuickBooks]({{< relref "/docs/grok-bot/sources/community/2026-12-11-paintos-overnight-migration" >}})、[Grok Bot招聘寻源测试]({{< relref "/docs/industry/sources/community/2026-12-11-sengi-grok-bot-recruiting-test" >}})：过夜迁移、「礼貌等待」。
- [个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})、[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})、[四款并行两周体验]({{< relref "/docs/industry/sources/community/2026-12-10-vaullabs-fall-for-grokbot" >}})、[四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}})、[六款智能体接管一天]({{< relref "/docs/industry/sources/media/2026-12-06-six-agents-run-your-day" >}})、[构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})：第三方对主动性与唤醒方式的评价。
- [Linkloud Talk：硅谷 PA 见闻]({{< relref "/docs/industry/sources/community/2026-12-09-linkloud-talk-personal-agent-us" >}})：袁晓辉对比 Grok Bot 与 dots 的过程可见性

**2027-01-01 增量**

- [更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})：v1.11.3 至 v1.13.1 的例程触发、退避与首周检查。
- [Deepwater 六款实测]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})、[Social Scraper 对测]({{< relref "/docs/industry/sources/community/2026-12-30-grok-bot-vs-muse-tested" >}})：跟进类通过率与例程准点情况。
- [Kingy：多 Bot 决策测试]({{< relref "/docs/grok-bot/sources/community/2026-12-31-grok-bot-sponsorship-test" >}})、[Matt 的长期评测]({{< relref "/docs/grok-bot/sources/community/2026-12-22-marketer-matt-review" >}})：Bot 间委派失败与大规模例程的用量。
- [假期版功能汇总]({{< relref "/docs/grok-bot/sources/official/2026-12-28-holiday-edition-roundup" >}})：网页监视。
