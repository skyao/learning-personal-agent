---
title: "Microsoft Autopilot：持续执行"
linkTitle: "持续执行"
weight: 30
analyzedAt: 2026-12-13
sourcesUntil: 2026-12-12
description: >
  截至 2026-12-04 的资料，Autopilot 的后台工作以「例程」（routine）为单位，按时间表或事件触发，运行在云端、设备关机也继续；例程只在运行时检查来源，「不是实时监控」，不继承创建对话的全部权限。Ignite 专场把持续数天到数月的「目标」（Goals）列为即将推出的功能；每次检查或行动都消耗 Copilot Credits，额度用完时静默停止，12-03 的已知问题文档仍确认应用内没有提示。官方演示与微软员工的内部经验展示了晨间简报、跟进催办、报销记账等用法，但仍没有独立的长期运行报告。
---

## 概要

- 后台工作叫例程（routine）：按计划或在事件发生时运行，须写明做什么、何时运行、投递到哪里；Autopilot 自行判断一个请求是当前任务还是例程，已有例程恰好匹配则复用。
- 例程多是固定时刻：分拣收件箱、晨间简报、周报等；官方称例程「只在运行时检查来源，这不是实时监控」。
- 「目标」（Goals）是更长期的形态：把意图交给 Autopilot，持续数天、数周、数月，由它拆成任务并主动汇报。11-17 Ignite 专场演示了「带我去 Ignite 并回来」，同时把 Goals 列为「即将推出」；11-20 的 Mechanics 演示中已在使用目标。
- 成本随频率走：Copilot Credits 许可指南写明经常性工作「每次在 Autopilot 检查或采取行动时」都消耗额度；社区作者据此提醒，无事可做的例程每天照样花钱。
- 额度用完或不在支出策略内时，例程静默停止；12-03 的官方已知问题文档仍写「Autopilot 目前不会为此显示消息」。
- 定时工作不继承创建对话的全部权限，每一步与保存的指令比对；停止请求不证明已取消或回滚，IT 阻止约需一小时生效。
- 新增的使用证据都来自微软内部：专场主讲人的 Autopilot 已用六个月，一位 IT 经理自述用它跟踪工单与供应商承诺、所有对外消息先草稿待批；都不是独立实测。
- 用户实测（12-08）看到的默认例程有三个：工作日早晨的「Start my day prepared」、工作时段每小时的「Flag changes that matter」、工作日下午的「Help me reply」，最后一个只给建议，不发送也不存草稿；例程不使用浏览器，查网页的事不能排成例程（[认识 Ray：上手记]({{< relref "/docs/microsoft-autopilot/sources/community/2026-12-08-set-up-copilot-autopilot-meet-ray" >}})、[Autopilot 浏览器打不开]({{< relref "/docs/microsoft-autopilot/sources/community/2026-12-11-copilot-autopilot-browser-access" >}})）。

## 例程

使用页说明例程可按时间表或在事件发生时运行；Autopilot 自行判断请求是当前任务还是例程，已有例程恰好就是所要求的就复用，否则新建而不改已有的；例程只有创建者可见，可开关定时运行、立即运行（Run now）、编辑、删除，暂停不撤销已完成的工作（[使用 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-use" >}})）。FAQ 要求例程写明做什么、何时运行、投递位置，计划运行不继承创建时对话的全部上下文（[Autopilot 常见问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-faq" >}})）。应用卡称自动化「使用计划和完整保存的指令」，按保存的身份、目标位置和权限运行（[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})）。创建时 Autopilot 会建议一组起始例程供审阅（[Autopilot 入门]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-get-started" >}})）。

场景页的示例（[Autopilot 场景]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-scenarios" >}})）：

| 例程 | 时间 |
| --- | --- |
| 收件箱分拣 | 工作日 8 点和 13 点 |
| 会议简报 | 7:30 |
| 每日简报 | 东部时间 8 点 |
| 周报 | 每周四东部时间 15 点 |
| 承诺跟踪、跟进循环、盯住某事变化、保护日历专注时间、项目推进 | 按需 |

TestingCatalog 举的例子是每周日发送的周报邮件（[TestingCatalog 11-17]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-17-testingcatalog-autopilot-launch" >}})）；Tech Community 博文作者的「Sunday Reset」通过邮件投递，回复即可继续对话（[Tech Community 博文]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-trusted-personal-teammate" >}})）。博文的另一个例子「把我送到 Ignite 再送回来」包括订机票酒店（批准后预订）、注册、地面交通和报销（[Tech Community 博文]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-trusted-personal-teammate" >}})）。

活动标签页分「Working now」与「Needs your input」，可按类型（Chats、Routines、Files、Approvals）、来源（Teams、Outlook）、状态（Needs you、In progress、Didn't finish、Completed）筛选；用户可在对话中回复来重定向或停止（[Autopilot 入门]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-get-started" >}})、[使用 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-use" >}})）。

## 定时，而非实时

场景页写明「例程只在运行时检查来源，这不是实时监控」，云端运行也不保证简报在特定时间前准备好（[Autopilot 场景]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-scenarios" >}})）。应用卡称监控条件本身并不使每个事件或工作信号都成为触发器，监控不保证立即检测到（[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})）。

应用卡另声明，Teams 中的 @Copilot 和其他 Copilot 体验里的并行智能体都不构成 Autopilot 的同等能力（[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})）。同期 Cowork 有按计划或事件运行任务的 Automations（[Copilot 十月新功能]({{< relref "/docs/microsoft-autopilot/sources/official/2026-10-30-whats-new-copilot-october-2026" >}})），Today Feed 全天刷新需要 Copilot 额度（[Ignite 新闻手册]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-ignite-2026-book-of-news" >}})）；三者与 Autopilot 例程的分工，资料没有说明。

## 权限与停止

定时工作不继承创建对话的全部权限；创建或更改自动化本身要经自动审查（[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})、[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})）。运行期间每一步与保存的指令比对，不符时审批卡出现在该自动化的投递聊天；审批卡过期未答，该操作不运行，任务其余部分继续（[Autopilot 审查操作]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-approval" >}})）。详见[安全]({{< relref "/docs/microsoft-autopilot/analysis/security" >}})。

停止与结果的口径：

- 「停止请求并不证明已经开始的操作已被取消或回退」；审批不证明操作已完成，须在目的地核实（[Autopilot 常见问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-faq" >}})、[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})）。
- IT 阻止用户约需一小时传到 Autopilot，代表所有者进行的工作可能持续更久，「不要依赖它来立即停止」（[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})）。
- 用户不在支出策略覆盖内或策略达上限时，Autopilot 停止运行自动化和监视工作、不响应新请求，且不向用户显示说明；自动化可能显示为已暂停（[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})、[使用 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-use" >}})）。12-03 的已知问题文档仍把「停止响应或停止运行例程」列为已知问题，原因可能是额度用完，「Autopilot 目前不会为此显示消息」，建议检查策略用量并设支出提醒（[文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}})）。
- 后台工作依赖已授权访问与可用服务，待处理审批、缺失权限或服务问题都可能阻塞计划运行（[Autopilot 要求]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-requirements" >}})）。

## 「长期角色」的宣传

Copilot 博客与新闻手册称 Autopilot 监视 Teams 频道、跟进邮件、运行周期性工作、无需再次提示就推进项目，示例是供应商评审流程（[Copilot 博客 Ignite 2026]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-copilot-at-ignite-2026" >}})、[Ignite 新闻手册]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-ignite-2026-book-of-news" >}})）；这一说法 9 月更名时已出现：给它名字、角色和目标，它可在数天后重拾项目（[新版 Copilot 与 Autopilot 发布]({{< relref "/docs/microsoft-autopilot/sources/official/2026-09-25-new-copilot-home-code-autopilot" >}})、[Fortune]({{< relref "/docs/microsoft-autopilot/sources/media/2026-09-25-fortune-copilot-super-app" >}})）。产品页称它处理跨数天、数周的目标、决策和承诺，「带给你决策，而不是通知」（[Autopilot 产品页]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-autopilot-product-page" >}})）。博文作者称「主动不意味着不断打扰我」，结果有时是完成的任务，有时是准备到可迅速决定的状态（[Tech Community 博文]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-trusted-personal-teammate" >}})）。Redmondmag 把它与 Cowork 区分为：Cowork 完成单个多步任务，Autopilot 管理没有明确终点的持续职责（[Redmondmag]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-20-redmondmag-autopilot-rollout" >}})）。

推断：文档层面的持续执行是「定时或事件例程 + 运行时检查」，「长期角色」主要体现在记忆和身份上，而不是实时的事件驱动；打扰频率、例程数量与时长上限，资料都没有给出。

## 目标（Goals）：持续数天到数月的意图

Ignite 专场「让 Autopilot 把后续工作跟进到底」（11-17）中，Omar Shahine 把 Goals 解释为把「意图或希望它跟踪的事情」交给 Autopilot，「可以持续数天、数周、数月」；演示以「带我去 Ignite 并回来」为目标，由他用了六个月的 Autopilot「Sebastian」拆出订机票酒店、行前准备、会议、返程等任务（[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})）。同一场次把 Goals 与 Voice 列在「很快要推出」的功能里（[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})）。11-20 的 Mechanics 演示中，用户已在 Autopilot「Evo」的目标里要求每天发邮件汇报即将发布的产品状态，Evo 在状态邮件中提示一批货可能赶不上收货截止时间（[Autopilot 实机演示]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-20-autopilot-mechanics-demo-evo-atlas" >}})）。

演示还强调主动性：Sebastian 会主动发消息，如出发前汇总准备情况、返程后询问是否开始处理报销；用户用语音记下一笔 8 美元的拿铁，它在 OneDrive 中建表持续记录，几天后起草报销（[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})）。另一个演示账号「Atlas」从零创建后先提出目标建议，用户选「移走一对一会议并整理我的日历」，批准后它在后台工作，有变更或需批准时再通知（[Autopilot 实机演示]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-20-autopilot-mechanics-demo-evo-atlas" >}})）。

社区资料对演示的边界有提醒：Windows Forum 的综述认为 TestingCatalog 所举的 40 份回复草稿等示例「应视为演示素材，而非有保障的行为」，把整趟出差交出去「是一种愿景，而不是今天就能开启的功能」（[向 Frontier 推出]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-17-autopilot-frontier-rollout-windowsforum" >}})）。

推断：Goals 是官方对「长期持有角色」的产品化回答，把旧页所说的「定时例程 + 运行时检查」往上加了一层任务分解与主动汇报；截至 12-04 的 Learn 文档仍以例程为单位描述后台工作，Goals 的开放状态、目标数量与运行规则没有文档。

## 微软内部的用法

| 来源 | 用法 | 资料 |
| --- | --- | --- |
| Inside Track 内部推广 | 晨间简报、下班小结（整理明天三件优先事项）、日历整理；按节奏分拣收件箱，以用户语气起草待批，在委派范围内以署名 Autopilot 的身份回复；识别未回复讨论串与未兑现承诺并直接催促负责人；员工不在时在讨论串中代答常规问题 | [内部推广 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-19-autopilot-personal-agent-era-inside-track" >}}) |
| IT 经理 Desmond Lam | 扫描工单队列、跟踪供应商承诺、汇总会议跟进、起草月度 IT 贴士通讯和给经理的工作记录；「每一条对外消息在发送前都等待我的批准」 | [五条智能体工作流建议]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-five-tips-building-ai-agent-workflows" >}}) |
| Ignite 专场 | 持续拉取 Salesforce 管道数据每小时更新 Excel 预测、持续处理某邮箱中的预算申请（讲者举例，非已发布功能） | [Ignite 专场：信任 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-18-trusting-autopilot-at-scale" >}}) |

Lam 把每一次经核实的纠正固化为长期运行规则；与智能体共事约两个月时 token 消耗超出预期，他另建一个只提议、不执行的成本监控智能体「Cost Sentinel」；他估计通讯制作由约四天降至约半天，但说明没有做过前后对照测量，「估算就应该还是估算」；初期每天在工作之外花两到三小时学习与打磨（[五条智能体工作流建议]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-five-tips-building-ai-agent-workflows" >}})）。他的放权原则是「自主性必须靠证据逐步赢得」（[五条智能体工作流建议]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-five-tips-building-ai-agent-workflows" >}})）；Inside Track 同样描述从审核检查点和较窄权限开始、随可靠性扩大边界的渐进式自主（[内部推广 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-19-autopilot-personal-agent-era-inside-track" >}})）。社区启用指南转述微软对第一项任务的建议：从有边界的请求开始，「不要发消息、不要改动共享信息」（[CIAOPS：启用指南]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-24-how-to-enable-copilot-autopilot" >}})）。

这些是微软员工和官方渠道的自述，不是独立实测。

## 每次检查都花额度

Copilot Credits 许可指南列出 Autopilot 消耗的几个因素，其中运行频率一项写明，持续的收件箱管理、定期承诺跟进这类经常性工作「每次在 Autopilot 检查或采取行动时都会消耗 Copilot Credits」，参考的邮件、文件、会议越多消耗越多（[许可指南]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-copilot-credits-guide-autopilot-pricing" >}})）。PlatformForge 的作者据此指出，每天早上检查频道的例程「不管有没有发生有用的事，每天都会消耗额度」（[Autopilot 审批三档]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-21-copilot-autopilot-approval-model" >}})）。Holger Imbery 12 月修订的文章认为沉默是真实风险：额度耗尽后供应商评审可能就此停掉，直到供应商问起才被发现；多个 Autopilot 共用一个带月度上限的策略时，「一个繁忙的智能体可能把大家的预算都用光」（[把 Autopilot 当新员工]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-26-autopilot-identity-manager-new-hire" >}})）。专场问答中，讲者提到内部 Autopilot 在 Teams 频道里互相调侃「会有点费 token」（[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})）。单价与额度见[开放与价格]({{< relref "/docs/microsoft-autopilot/analysis/access-pricing" >}})。

## 用户实测：三个默认例程，例程不用浏览器

Mark Smith 在新西兰租户（12-08）创建 Autopilot 后，看到预设的三个例程（[认识 Ray：上手记]({{< relref "/docs/microsoft-autopilot/sources/community/2026-12-08-set-up-copilot-autopilot-meet-ray" >}})）：

| 例程 | 内容 | 运行时间 |
| --- | --- | --- |
| Start my day prepared | 优先事项、会议准备、日历容量简报 | 工作日早晨 |
| Flag changes that matter | 承诺与会议的重要变化 | 工作日工作时段每小时 |
| Help me reply | 对需要回复的消息给出建议回复 | 工作日下午 |

作者特别写明「Help me reply only suggests. Nothing is sent or saved as a draft.」（[认识 Ray：上手记]({{< relref "/docs/microsoft-autopilot/sources/community/2026-12-08-set-up-copilot-autopilot-meet-ray" >}})）。他把 Autopilot 与 Copilot 的另外三种模式对比：Chat、Cowork、Code 只处理被要求的事，「Autopilot keeps going between conversations.」（同上）。

例程的边界：作者转述，浏览器只能在 Copilot 或 Teams 的私聊里由用户主动要求，「Routines do not use your browser.」，所以不能让它每天早上定时去查某个网站（[Autopilot 浏览器打不开]({{< relref "/docs/microsoft-autopilot/sources/community/2026-12-11-copilot-autopilot-browser-access" >}})）。已知问题页 12-12 版仍写，Autopilot 停止响应或停止运行例程时，可能是支出策略额度用完，目前不会显示消息（[文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}})）。

每小时检查一次变化的例程按次消耗额度，与上文「每次检查都花额度」一节相关；作者没有给出三天里的用量。

## 资料缺口

- Goals 的开放时间、目标数量与运行规则；例程的数量、频率、运行时长上限；事件触发支持哪些事件。
- 失败重试策略；「Didn't finish」之后的处理。
- Autopilot 例程、Cowork Automations、Today Feed 之间的分工。
- 一个典型例程每天消耗多少 Copilot Credits。
- 数周以上的独立运行稳定性报告（现有长期使用证据只有微软员工的自述）。

## 主要资料

- 官方：[使用 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-use" >}})、[Autopilot 常见问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-faq" >}})、[Autopilot 场景]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-scenarios" >}})、[Autopilot 入门]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-get-started" >}})（例程与示例）；[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})、[Autopilot 审查操作]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-approval" >}})、[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})、[Autopilot 要求]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-requirements" >}})、[文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}})（权限、停止、额度与已知问题）；[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})、[Autopilot 实机演示]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-20-autopilot-mechanics-demo-evo-atlas" >}})（Goals 与演示）；[内部推广 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-19-autopilot-personal-agent-era-inside-track" >}})、[五条智能体工作流建议]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-five-tips-building-ai-agent-workflows" >}})、[Ignite 专场：信任 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-18-trusting-autopilot-at-scale" >}})（内部用法）；[许可指南]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-copilot-credits-guide-autopilot-pricing" >}})（额度随频率消耗）；[Autopilot 产品页]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-autopilot-product-page" >}})、[Copilot 博客 Ignite 2026]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-copilot-at-ignite-2026" >}})、[Ignite 新闻手册]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-ignite-2026-book-of-news" >}})、[新版 Copilot 与 Autopilot 发布]({{< relref "/docs/microsoft-autopilot/sources/official/2026-09-25-new-copilot-home-code-autopilot" >}})（长期角色的说法）；[Copilot 十月新功能]({{< relref "/docs/microsoft-autopilot/sources/official/2026-10-30-whats-new-copilot-october-2026" >}})、[Tech Community 博文]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-trusted-personal-teammate" >}})。
- 媒体：[TestingCatalog 11-17]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-17-testingcatalog-autopilot-launch" >}})、[Redmondmag]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-20-redmondmag-autopilot-rollout" >}})、[Fortune]({{< relref "/docs/microsoft-autopilot/sources/media/2026-09-25-fortune-copilot-super-app" >}})。
- 社区：[向 Frontier 推出]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-17-autopilot-frontier-rollout-windowsforum" >}})（演示边界）、[Autopilot 审批三档]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-21-copilot-autopilot-approval-model" >}})、[把 Autopilot 当新员工]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-26-autopilot-identity-manager-new-hire" >}})（额度与沉默）、[CIAOPS：启用指南]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-24-how-to-enable-copilot-autopilot" >}})（首个任务建议）；[认识 Ray：上手记]({{< relref "/docs/microsoft-autopilot/sources/community/2026-12-08-set-up-copilot-autopilot-meet-ray" >}})（三个默认例程）、[Autopilot 浏览器打不开]({{< relref "/docs/microsoft-autopilot/sources/community/2026-12-11-copilot-autopilot-browser-access" >}})（例程不用浏览器）。
