---
title: "Claude Duet：持续执行"
linkTitle: "持续执行"
weight: 30
analyzedAt: 2026-12-05
sourcesUntil: 2026-12-05
description: >
  Claude Duet 的「主动」由每天的晨报、每天数次的巡检（Check-in）和用户用自然语言排定的定时任务构成，按计划运行而不由事件触发；用户等待批准期间它先做完其余部分。11 月的实测显示它善于发现问题、能稳妥地等用户回来，但不是实时告警，无人回应时会自行暂停，执行已排定的任务时也不一定先问。
---

## 概要

- 官方把主动性当作 Duet 与 Claude 的核心区别：「Claude 等你打开对话，Claude Duet 会来找你。」形式是每天早上一份晨报，白天每隔几小时检查已连接的应用，只在需要时发消息；理由是不停检查会更快耗尽套餐限额。
- 用户在预览账号里看到的默认配置是两项周期任务：每天五次的 Check-in 和每天一次的 Morning brief，都能手动运行、暂停、查看运行历史。用户还可以用自然语言排定时任务（「每周五下午做这件事」），Duet 会自己创建，并在「定时」标签页里列出。
- 一切都按计划运行，不由事件触发：新邮件、新工单要等下一次检查。多名用户因此提醒不要把它当实时告警。官方承认紧急事项可能在两次检查之间到达。
- 用户暂时无法批准时，Duet 先做完其余部分，之后再回来请求批准，不丢工作。这是同题实测中它胜过 Grok Bot 的一点（后者的提问 30 分钟后过期，任务悄悄不执行）。但有一次九日测试中，六天无人回复后 Duet 自行暂停了签到，第七天两项任务都没有运行。
- 审批的边界在 11 月有了新口径：官方教程写明，Duet 在重要动作前一般会确认，「但它不一定会先问，例如执行你已排定的任务时」；有实测者让它设置一项定时检查，它没有请示就直接创建了真实的定时任务。
- 实测评价：发现问题、找出遗漏、首日接管工作做得好；推进到完成仍弱，例外是以可运行的检查（测试、总数、文件存在）收尾的工作。有作者观察到，用 Duet 超过一周的人最后交给它的工作都比一开始少。

## 晨报、巡检与定时任务

发布稿称 Duet 每天早上根据已连接应用中最重要的事项发一份简报，白天持续留意，只在需要时发消息；它每隔几小时检查一次已连接账号，「因为不停检查会更快耗尽你套餐的限额」；用户也可以告诉它想了解什么、多久一次（[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})）。11 月底的学院教程重复了这些说法，并建议把「整项职责」而不是单个任务交给它，例如「别让任何人等我回复超过两天」「确保我从不毫无准备地走进会议」，也可以用自然语言排定时（「每周五下午做这件事」）（[学院教程：主动处理日常任务]({{< relref "/docs/claude-duet/sources/official/2026-11-30-use-claude-duet-proactively-handle-tasks" >}})）。

用户看到的实际配置：

| 资料 | 观察 |
| --- | --- |
| [AgentConnect：路由与权限]({{< relref "/docs/industry/sources/community/2026-11-23-agentconnect-always-on-routing" >}})（预览账号，未做统计） | Everything 下的 Scheduled 标签页默认两项周期任务：每天五次的 Check-in、每天一次的 Morning brief，支持手动运行、暂停、运行历史；Check-in 提示更新、跟进沉寂事项，发布带 Start 按钮的建议 |
| [Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}}) | 晨报每天 8:15（静默时段结束后），每天另有三次检查；连接 Atlassian 后晨报附 Jira 工单更新 |
| [Mike Murphy：设置指南]({{< relref "/docs/claude-duet/sources/community/2026-11-25-claude-duet-setup-guide" >}}) | 「Show Tasks」分今天、全部、定时三栏；在频道里描述任务和时间即可建定时任务，可用语音改时间，Duet 会提醒时区差（美东 6 点是作者所在中部时区 5 点） |
| [AI超元域：实测复盘]({{< relref "/docs/claude-duet/sources/community/2026-10-29-claude-duet-workflow-review" >}}) | 建频道时设定频率，任务界面有立即运行、暂停、修改、重命名、执行历史；只验证了一次即时运行，未验证多日准点 |
| [Natalie Walls：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-13-natalie-walls-first-day" >}}) | 晨报出现在聊天与晨报页面，另有每晚重建的晚间汇总页和日间 check-in |

推断：「每隔几小时」在默认配置里大约是每天五到六次（Check-in 加晨报），检查次数和关注范围都可以由用户收窄或改写。资料没有说明用户把频率调高时的上限，只有一位用户自报「每五分钟查一次邮件，一夜用掉 Max 周限额 40%」（[Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}})，转述他人），说明频率主要受用量约束。

任务的生命周期：任务标签页显示进行中的工作，突出需要输入的任务；Duet 判断任务结束时可以自行关闭，关太早可以重新打开（[学院教程：主动处理日常任务]({{< relref "/docs/claude-duet/sources/official/2026-11-30-use-claude-duet-proactively-handle-tasks" >}})）。用户看到的状态有 Ready for review、Needs input、Resolved，主对话只在任务完成或需要决定时发言，只有用户能把任务标为 Resolved（[AgentConnect：路由与权限]({{< relref "/docs/industry/sources/community/2026-11-23-agentconnect-always-on-routing" >}})）。较大的成果（研究简报、财务模型、幻灯片、仪表盘）出现在 Make 标签页（[学院教程：主动处理日常任务]({{< relref "/docs/claude-duet/sources/official/2026-11-30-use-claude-duet-proactively-handle-tasks" >}})）。

并行：多名用户观察到多个任务同时在后台运行，新任务不打断旧任务（[AI超元域：实测复盘]({{< relref "/docs/claude-duet/sources/community/2026-10-29-claude-duet-workflow-review" >}})、[Susan Sly：三款对比]({{< relref "/docs/claude-duet/sources/community/2026-11-27-claude-duet-review-muse-grok" >}})）。AI超元域提醒这只是一次观察，不能外推到无限并行（[AI超元域：实测复盘]({{< relref "/docs/claude-duet/sources/community/2026-10-29-claude-duet-workflow-review" >}})）。

## 按计划运行，不是实时告警

官方教程写明，Duet 按固定间隔检查账号，紧急事项可能在两次检查之间到达（[学院教程：主动处理日常任务]({{< relref "/docs/claude-duet/sources/official/2026-11-30-use-claude-duet-proactively-handle-tasks" >}})）。用户的说法一致：

- Zoya Vasquez 两周实测称 Duet「对任何事情都不会实时作出反应」，10:05 到的工单要等下一次检查；Grok Bot 与 Dots 可以由事件触发（[Zoya Vasquez：同题三智能体]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})）。
- 找找AI 的结论是，Duet 的「自主」更像「周期性扫描 + 草稿生成」，不是实时告警工具（[找找AI：一周邮箱]({{< relref "/docs/claude-duet/sources/community/2026-11-20-zhaozhaoai-duet-email-week" >}})）。
- Kushal Banda 建议，不能错过的截止日期另设日历提醒，因为检查「按计划运行，而不是在邮件到达时运行」（[Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}})）。
- DEV Community 的作者称「主动」不等于「实时」，不要把它当任何时间敏感事项的告警系统（[DEV：先开口的控制权]({{< relref "/docs/claude-duet/sources/community/2026-11-14-devto-claude-duet-control" >}})）。

巡检间隔与成本的关系，有作者从商业角度分析：后台唤醒频次一旦失控，单用户推理成本很容易超过常规 20 美元的个人月费，因此各家要么限制巡检频次（文中举 Duet「每数小时查一次账户」为例），要么给重度用户定更高的档位（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）。这是作者的推断，文中没有给出 Duet 的实际推理成本。

Zoya Vasquez 还发现，Duet 的定时任务不能使用与其他应用的自定义连接，所以它做不了她的催款工作（[Zoya Vasquez：同题三智能体]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})）；TechRounder 认为这一说法缺一手来源，视为未证实（[TechRounder：信息防火墙]({{< relref "/docs/claude-duet/sources/community/2026-10-22-claude-duet-information-firewall" >}})）。

## 等用户回来，也会自行暂停

用户暂时无法批准时，Duet 完成其余部分，之后回来请求批准（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})、[学院教程：主动处理日常任务]({{< relref "/docs/claude-duet/sources/official/2026-11-30-use-claude-duet-proactively-handle-tasks" >}})）。Zoya Vasquez 的同题实测中，这是 Duet 被留下的主要原因：Grok Bot 的提问请求 30 分钟后过期、任务悄悄不执行，Duet「会等着我而不丢掉工作」（[Zoya Vasquez：同题三智能体]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})）。

另一面是无人回应时的暂停。AIMultiple 九个工作日的测试（11-04 起）中，Duet 每天早上给账号所有者发建议消息，六天无人回复后表示将暂停签到，11-11 两项任务都没有运行；作者指出产品简介里写的是约一周没有用户消息后暂停日程（[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})）。

推断：暂停机制对个人用户合理（没人看的晨报只会消耗额度），但对把 Duet 当作无人值守监控的用法是一个隐含限制：定时任务的持续运行取决于用户是否在回应。

另有一种安静的失败：AgentConnect 转述一位评测者的话，Duet 在任务摆着没动时保持安静，他「干脆忘了还有未完成的工作」（[AgentConnect：路由与权限]({{< relref "/docs/industry/sources/community/2026-11-23-agentconnect-always-on-routing" >}})）。这与 Claire Vo 早期的球票任务一致：交出去的任务没有再被提起（[Claire Vo 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-26-chatprd-claire-vo-duet-review" >}})）。

## 执行已排定的任务时不一定先问

官方教程写明：Duet 被设计成在重要动作（如发邮件、购物）前确认，「但它不一定会先问，例如执行你已排定的任务时」；用户可以在连接器设置里关掉某个连接器的工具（[学院教程：主动处理日常任务]({{< relref "/docs/claude-duet/sources/official/2026-11-30-use-claude-duet-proactively-handle-tasks" >}})）。安全文章则称，用户不在时运行的例程享有同样的审批防护，付款或转账、删除订单、创建账号等步骤不受「别再问我」规则覆盖（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）。两者合起来看：排定的任务可以不经逐项确认地执行一般步骤，高风险步骤仍要再问。

实测中的例子：六任务实测的第六轮，作者说「每个工作日东京时间 9 点只在紧急时通知」，Duet 按「设置」二字直接创建了真实的定时任务，没有请作者确认；任务面板显示「紧急 Japan AI 邮件检查」，每天早上检查一次，不是随收随查。由于 Duet 看不到作者的工作邮箱，这项任务的沉默可能被误读为「没有紧急邮件」。作者把这一点记为 Duet「控制较弱」（[六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}})）。

DEV Community 的作者把这种变化概括为：主动式智能体把同意从「逐项批准每个请求」变成「授予常驻权限加审批」（[DEV：先开口的控制权]({{< relref "/docs/claude-duet/sources/community/2026-11-14-devto-claude-duet-control" >}})）。安全上的讨论见[安全]({{< relref "/docs/claude-duet/analysis/security" >}})。

## 实测：发现问题较好，推进和跟进较弱

| 资料 | 观察 |
| --- | --- |
| [WIRED：六款智能体]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})（发布约一天后） | 日程冲突 4/5，只有 Dots 和 Duet 主动发现；半夜的开放式检查 2/5 |
| [Zapier 上手实测]({{< relref "/docs/claude-duet/sources/community/2026-11-04-zapier-what-is-claude-duet" >}}) | 连接 Gmail、日历、Drive 后没有下任何指令，次日早晨 Duet 已汇总 Google 安全提醒邮件；Tasks 标签起初为空，当天上午已有两个它主动找到的任务在运行 |
| [The Verge 一周实测]({{< relref "/docs/claude-duet/sources/media/2026-11-13-theverge-claude-duet-hands-on" >}})（一周） | 发现休假前剩余工作日不够完成大稿，主动提方案、更新编辑的每周笔记并起草 Slack 消息；也有过度积极：9 点前就催改稿，没读出那不是硬截止，也没注意到编辑那边才早上 7 点 |
| [Mike Murphy：设置指南]({{< relref "/docs/claude-duet/sources/community/2026-11-25-claude-duet-setup-guide" >}}) | 设置次日主动发现通讯第 86 期原定感恩节次日发布还没动笔，询问是否起草 |
| [九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})（九个工作日） | 定时监测六个基准网站：Duet 抓到 12 条新内容，抓取率 0.26，四款最低；耗时中位数监测 11 分钟、事实核查 13 分钟；Dots 与 Grok Bot 跑完全部 18 次，Duet 漏掉一些 |
| [找找AI：一周邮箱]({{< relref "/docs/claude-duet/sources/community/2026-11-20-zhaozhaoai-duet-email-week" >}})（约 72 小时） | 每天早上 8 点查 Gmail、起草放进 Tasks：三次提醒中 1 次真的有用，1 次需重写，1 次把信用卡可疑交易通知误判为需回复 |
| [六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}})（周六一次） | 无人提示时 8:47 主动推送「我可以帮忙的任务」清单；作者未给主动行为打分 |
| [Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}}) | 「非常善于发现问题，不擅长把事情做完」，例外是以它能运行的检查收尾的工作；转述多名用户的失败：一人 6 天 10 项工作只成了一件求职申请，另一人十项任务「没能从头做到尾，但提醒真的很擅长」 |
| [Claire Vo 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-26-chatprd-claire-vo-duet-review" >}})、[Aakash 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-31-aakash-claude-duet-review" >}})、[Alarcon：第一天]({{< relref "/docs/claude-duet/sources/community/2026-10-29-chris-alarcon-first-day" >}})（10 月底） | 交出去的任务没有再被提起；大部分功能要靠提示；保险跟进只做了总结 |

Kushal Banda 据此给出的用法是：只交两类工作，一类是纯观察（许诺、回复、冲突、过期工单），一类是能用机器检查收尾的（测试、总数、文件存在），其余当草稿助手；他还称，读过的每个用 Duet 超过一周的人，最后交给它的工作都比一开始少，常见习惯是频道保持少量、检查少而窄（如每天两次、三个收件箱）（[Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}})，转述他人）。

推断：11 月的资料修正了早期「主动性主要体现在发现」的判断的一半。对已交出的工作，Duet 有「等用户回来再请求批准」的机制，不像早期评测说的那样完全没有下文；但它不会按状态主动追问搁置的任务，且一切受制于检查频率和用量。主动性强的场景是读和发现，弱的场景是网站上的多步操作和需要持续推进的事务。

## 资料缺口

- 定时任务数量、频率、时长的上限；检查频率调高后的计费与限制。
- 暂停机制的官方规则（多久无回应暂停、如何恢复）；产品简介原文不在资料库中。
- 定时任务能否使用自定义连接器的官方说明。
- 排定任务中哪些步骤可以不经确认执行，「不一定会先问」的边界。
- 数周以上的长期运行记录（note.com 作者计划把每日早晨巡查交给 Duet 一周，尚无结果）。

## 主要资料

- 官方：[学院教程：主动处理日常任务]({{< relref "/docs/claude-duet/sources/official/2026-11-30-use-claude-duet-proactively-handle-tasks" >}})（晨报、巡检、定时任务、排定任务不一定先问）、[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})（巡检间隔与用量）、[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})（等待批准）、[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})（例程的审批防护）
- 媒体：[The Verge 一周实测]({{< relref "/docs/claude-duet/sources/media/2026-11-13-theverge-claude-duet-hands-on" >}})（一周实测）、[WIRED：六款智能体]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})
- 社区：[AgentConnect：路由与权限]({{< relref "/docs/industry/sources/community/2026-11-23-agentconnect-always-on-routing" >}})（Scheduled 默认配置）、[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})（九日定时任务实测、自行暂停）、[Zoya Vasquez：同题三智能体]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})（不实时、等用户回来）、[六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}})（未经确认创建定时任务）、[Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}})（发现与完成、用户习惯）、[找找AI：一周邮箱]({{< relref "/docs/claude-duet/sources/community/2026-11-20-zhaozhaoai-duet-email-week" >}})（一周邮箱）、[Mike Murphy：设置指南]({{< relref "/docs/claude-duet/sources/community/2026-11-25-claude-duet-setup-guide" >}})、[AI超元域：实测复盘]({{< relref "/docs/claude-duet/sources/community/2026-10-29-claude-duet-workflow-review" >}})、[Zapier 上手实测]({{< relref "/docs/claude-duet/sources/community/2026-11-04-zapier-what-is-claude-duet" >}})、[Natalie Walls：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-13-natalie-walls-first-day" >}})、[DEV：先开口的控制权]({{< relref "/docs/claude-duet/sources/community/2026-11-14-devto-claude-duet-control" >}})、[Claire Vo 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-26-chatprd-claire-vo-duet-review" >}})、[Aakash 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-31-aakash-claude-duet-review" >}})、[Alarcon：第一天]({{< relref "/docs/claude-duet/sources/community/2026-10-29-chris-alarcon-first-day" >}})
- 2026-12-05 补充：[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})（巡检频次与推理成本的商业分析）。
