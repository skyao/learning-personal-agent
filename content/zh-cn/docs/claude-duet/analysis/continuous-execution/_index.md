---
title: "Claude Duet：持续执行"
linkTitle: "持续执行"
weight: 30
analyzedAt: 2027-01-01
sourcesUntil: 2027-01-01
description: >
  Claude Duet 的「主动」由每天的晨报、白天的定期检查（Check-in）和用户用自然语言排定的例行程序构成，按间隔运行而不由事件触发，12-10 退出研究预览后仍是如此；官方称新版发消息前推理更久、等对话停顿再通知。12 月的多组同题实测显示它发现问题、推进到发送前一步做得好，但急件要等下一次检查（Duet 自称每小时一次），排定的任务不一定先问，无人回应时会自行暂停。12 月下旬一份一个月的对照实测称它比 Dots 主动得多，另一份成本实测则显示默认的检查和简报会持续消耗额度。
---

## 概要

- 官方把主动性当作 Duet 与 Claude 的核心区别：每天早上一份晨报，白天每隔几小时检查已连接的应用，只在需要时发消息；理由是不停检查会更快耗尽套餐限额。12-10 退出研究预览后机制未变，帮助页把后台主动工作（晨报、检查）改为只计每周限额、不计五小时限额，并新增「暂停所有计划任务」开关；官方称新版在发晨报和检查前推理更久、等对话停顿时再通知。
- 一切都按间隔运行，不由事件触发。12 月的同题实测给出了具体差距：Duet 在 PC Watch、Engadget 的测试中自称每小时检查一次，Dots 由邮件到达触发或每 10 分钟检查；一组急件测试中 Dots 约 2 分钟通知，Duet 10 分钟仍未通知。多名用户提醒不要把它当实时告警，官方也承认紧急事项可能在两次检查之间到达。
- 用户暂时无法批准时，Duet 先做完其余部分，之后再回来请求批准，不丢工作；但无人回应时它会安静下来，有作者错过待处理的请求，AIMultiple 的九日测试中六天无人回复后它自行暂停了签到，Producing Paradise 称约两周不打开 Duet 例行程序可能暂停。对已交出却没有标记完成的事，Bloomberg 的作者反而嫌它每天跟进太执着，各家观察不一致。
- 审批边界：12-10 改写的安全文章写明，用户不在时运行的例行程序有同样的禁区操作，但不会总是先问；帮助页补充小改动（存邮件草稿、加无客人的日历事件）可以不问，付款即使在例行程序里也设计为先问。有实测者让它「设置」定时检查，它没有请示就创建了真实任务。
- 主动性的正面证据在 12 月下旬变强：XDA 一个多月的对照中，Duet 连续 16 天在 8:04 发来晨间消息，Dots 两三天才主动联系一次（[XDA 一个月对比长测]({{< relref "/docs/industry/sources/media/2026-12-30-xda-duet-dots-month" >}})）。代价也更清楚：默认的检查和简报由 Duet 自建，不发消息也每天消耗数美元额度，停掉才归零（[LabHounds 成本实测]({{< relref "/docs/claude-duet/sources/community/2026-12-15-labhounds-cost-review" >}})）。
- 实测评价：发现问题、找出遗漏、把事情推进到发送前一步做得好（PC Watch、Start Ugly、三周长测都有实例）；推进到完成仍弱，例外是以可运行的检查收尾的工作。也有相反的抱怨：一次只提醒一次、不刷屏被视为优点（Inc.），初期通知噪音大又被视为缺点（两周长测）。

## 晨报、巡检与定时任务

发布稿称 Duet 每天早上根据已连接应用中最重要的事项发一份简报，白天持续留意，只在需要时发消息；它每隔几小时检查一次已连接账号，「因为不停检查会更快耗尽你套餐的限额」；用户也可以告诉它想了解什么、多久一次（[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})）。11 月底的学院教程重复了这些说法，并建议把「整项职责」而不是单个任务交给它，例如「别让任何人等我回复超过两天」「确保我从不毫无准备地走进会议」，也可以用自然语言排定时（「每周五下午做这件事」）（[学院教程：主动处理日常任务]({{< relref "/docs/claude-duet/sources/official/2026-11-30-use-claude-duet-proactively-handle-tasks" >}})）。12-10 版帮助页的写法相同：每天早上发简报，白天每隔几小时检查已连接的应用、推进工作并跟进已经沉寂的对话串，可以设提醒和例行程序（例：「每周五下午 3 点，列出我本周承诺了什么。」）（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。

12-10 的官方文章在此基础上列出新版的改动：晨报会标出日历冲突并提出调整，跟踪用户所在的聊天和频道、即使没被 @ 也标出时间敏感的事，记下用户承诺过的事并主动起草；发晨报或检查之前推理更久，摘要更准、消息更短，通知时机「会等对话出现停顿时再发送」（[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})）。退出预览日志把这一版概括为完成更多工作、更少打扰、与其他 Claude 产品更深整合、更多展示它在做什么（[退出研究预览日志]({{< relref "/docs/claude-duet/sources/official/2026-12-10-out-of-research-preview" >}})）。产品页改版后用一天四个时段（8:30 晨报、11:05 处理积压、1:50 告知聊天里与你相关的事、4:10 把目标拆成任务）示范这种节奏（[产品页]({{< relref "/docs/claude-duet/sources/official/2026-11-05-product-page" >}})）。

用户看到的实际配置：

| 资料 | 观察 |
| --- | --- |
| [AgentConnect：路由与权限]({{< relref "/docs/industry/sources/community/2026-11-23-agentconnect-always-on-routing" >}})（预览账号，未做统计） | Everything 下的 Scheduled 标签页默认两项周期任务：每天五次的 Check-in、每天一次的 Morning brief，支持手动运行、暂停、运行历史；Check-in 提示更新、跟进沉寂事项，发布带 Start 按钮的建议 |
| [Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}}) | 晨报每天 8:15（静默时段结束后），每天另有三次检查；连接 Atlassian 后晨报附 Jira 工单更新 |
| [Mike Murphy：设置指南]({{< relref "/docs/claude-duet/sources/community/2026-11-25-claude-duet-setup-guide" >}}) | 「Show Tasks」分今天、全部、定时三栏；在频道里描述任务和时间即可建定时任务，可用语音改时间，Duet 会提醒时区差（美东 6 点是作者所在中部时区 5 点） |
| [AI超元域：实测复盘]({{< relref "/docs/claude-duet/sources/community/2026-10-29-claude-duet-workflow-review" >}}) | 建频道时设定频率，任务界面有立即运行、暂停、修改、重命名、执行历史；只验证了一次即时运行，未验证多日准点 |
| [Natalie Walls：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-13-natalie-walls-first-day" >}}) | 晨报出现在聊天与晨报页面，另有每晚重建的晚间汇总页和日间 check-in |
| [Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}})（12-11，退出预览次日） | 设置 > 通知下三个开关默认都开：晨报在安静时段结束时到达，定期检查在白天找不能等的事，安静时段默认 23:00 到 08:00，时区取自设备；刚完成引导时用量页列出次日 8:13 的检查和 8:43 的晨报 |
| [Innovatopia 两日实测]({{< relref "/docs/claude-duet/sources/media/2026-12-13-innovatopia-duet-two-day-test" >}})（12-11、12-12，日本） | 检查一天 5 次；晨报预定 8:11、实际 8:17 到达，选出两件当日要事；16:41 的一次检查判断无事可报，没有发通知 |
| [note Duet 一天后篇]({{< relref "/docs/industry/sources/community/2026-12-11-note-duet-one-day-projects" >}})（12-11，日本） | 当天巡查 13:41 与 19:41 两次，判断「没有急事」而未通知，其中有作者希望被提醒的积分失效预告；作者让它预约「今晚 20 点来问我感想」，20 点整按时发来 |
| [交办杂事一个月]({{< relref "/docs/claude-duet/sources/community/2026-12-05-startugly-duet-errands" >}})（一个月） | 每天 6:00 晨报加日间几次查看；「盯守」（watches）每天数次检查某一封特定邮件，到达或过截止期后自行停止，作者称这是最喜欢的功能 |
| [Qiita Duet 盯守与手机开发]({{< relref "/docs/claude-duet/sources/community/2026-12-09-qiita-duet-advent-watch-todo" >}})（12-09，日本） | 把原用 Claude 定时任务做的 Advent Calendar 新帖盯守迁到 Duet，改为每 3 小时检查，有新帖时生成 Discord 告知文并推送，无新帖时不通知 |

推断：默认配置是每天一份晨报加约五次检查，各家看到的检查时刻不同，安静时段和通知开关可以改，用户也能用自然语言把单项监视设成每 3 小时之类的频率。但有作者没找到设置检查频率的选项（[Duet 与 Claude Code]({{< relref "/docs/claude-duet/sources/community/2026-12-10-duet-and-claude-code" >}})），Duet 在两组测试中都自称最多每小时检查一次（见下节），所以「每隔几小时」的整体巡检间隔大概不由用户直接调。频率主要受用量约束：一位用户的 Duet「选择每五分钟检查一次邮件，一夜之间用掉了 Max 周限额的 40%」（[Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}})，转述他人）。

任务的生命周期：Tasks 标签页集中进行中、保存待办和过去的任务，需要输入的会被突出；任务完成或需要决定时，Duet 在主对话串发消息（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})、[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})）。12-10 改写的安全文章称每个任务有自己的页面，用户可以在任务中途引导它（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）。Duet 判断任务结束时可以自行关闭，关太早可以重新打开（[学院教程：主动处理日常任务]({{< relref "/docs/claude-duet/sources/official/2026-11-30-use-claude-duet-proactively-handle-tasks" >}})）。用户看到的状态有 Ready for review、Needs input、Resolved，只有用户能把任务标为 Resolved（[AgentConnect：路由与权限]({{< relref "/docs/industry/sources/community/2026-11-23-agentconnect-always-on-routing" >}})）；三周长测的作者称已完成任务留在「待审阅」列表直到他标记完成，他每周复核一次，上次复核后 Duet 关闭了 17 项任务（[Duet 三周长测]({{< relref "/docs/claude-duet/sources/community/2026-11-15-claude-duet-three-week-test" >}})）。较大的成果（研究简报、财务模型、幻灯片、仪表盘）出现在 Make 标签页（[学院教程：主动处理日常任务]({{< relref "/docs/claude-duet/sources/official/2026-11-30-use-claude-duet-proactively-handle-tasks" >}})、[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。

并行：多名用户观察到多个任务同时在后台运行，新任务不打断旧任务（[AI超元域：实测复盘]({{< relref "/docs/claude-duet/sources/community/2026-10-29-claude-duet-workflow-review" >}})、[Susan Sly：三款对比]({{< relref "/docs/claude-duet/sources/community/2026-11-27-claude-duet-review-muse-grok" >}})）；有日本用户 18:14 交出四项任务，18:15 到 18:18 陆续返回（[首次试用：四任务四分钟]({{< relref "/docs/claude-duet/sources/community/2026-12-02-hiroaki-duet-first-four-tasks" >}})）。AI超元域提醒这只是一次观察，不能外推到无限并行（[AI超元域：实测复盘]({{< relref "/docs/claude-duet/sources/community/2026-10-29-claude-duet-workflow-review" >}})）。12-10 起 Duet 还可以启动 Claude Code 会话、给项目发更新（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）；有实测者让它向运行中的 Claude Code 云会话传话，它在等回复期间先用会话已有记录作答，再转来会话的正式回复（[Duet联动Claude Code实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-developersio-duet-claude-code" >}})）。详见[运行环境]({{< relref "/docs/claude-duet/analysis/runtime" >}})。

## 按计划运行，不是实时告警

官方教程和 12-10 版帮助页都写明，Duet 按设定的间隔检查账号，紧急事项可能在两次检查之间到达，它可能不会立即看到（[学院教程：主动处理日常任务]({{< relref "/docs/claude-duet/sources/official/2026-11-30-use-claude-duet-proactively-handle-tasks" >}})、[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。用户和媒体的说法一致：

- Zoya Vasquez 两周实测称 Duet「对任何事情都不会实时作出反应」，10:05 到的工单要等下一次检查；Grok Bot 与 Dots 可以由事件触发（[Zoya Vasquez：同题三智能体]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})）。
- PC Watch 12 月 4–5 日用 5 封急件、2 封非急件测三款：被要求有急件就通知后，Dots 回答新邮件一到就确认，Muse 每 15 分钟，Duet 回答「每 1 小时确认一次」（此前它说明的是一天 4 次）；Duet 和 Muse 的等待时间取决于邮件在检查前还是后到达，作者的结论是 Duet「容易漏看急件」（[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})）。
- Engadget 的作者让 Dot 和 Duet 在 NVIDIA 新闻室发稿时提醒，Dot 每 10 分钟检查一次，Claude 说它「只能每小时检查一次」，Dot 先抓到公告；作者认为有时效的重复任务目前 OpenAI 的产品更合适（[Duet 对 Dots]({{< relref "/docs/industry/sources/media/2026-12-08-claude-duet-vs-chatgpt-dots-engadget" >}})）。
- 一组日本中小企业场景的同题实测（12-12）中，紧急邮件到达后 Dots 约 2 分钟主动通知，Duet 10 分钟仍未通知（[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})）。
- Qiita 的作者总结：离开期间托付任务、每小时一次的定期监视可以做，「常时监视并即时反应」这类用法基本做不到（[Qiita Duet 盯守与手机开发]({{< relref "/docs/claude-duet/sources/community/2026-12-09-qiita-duet-advent-watch-todo" >}})）。
- 找找AI、Kushal Banda、DEV Community 的作者在 11 月得出同样的结论，建议不能错过的截止日期另设日历提醒（[找找AI：一周邮箱]({{< relref "/docs/claude-duet/sources/community/2026-11-20-zhaozhaoai-duet-email-week" >}})、[Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}})、[DEV：先开口的控制权]({{< relref "/docs/claude-duet/sources/community/2026-11-14-devto-claude-duet-control" >}})）。

检查间隔的数字各有口径：官方只说「每隔几小时」；Duet 自己在两组测试中回答每小时一次；用户看到的默认是每天约五次。Engadget 认为这种保守做法是出于额度考虑，在某些情况下让 Duet 不那么有用（[Duet 对 Dots]({{< relref "/docs/industry/sources/media/2026-12-08-claude-duet-vs-chatgpt-dots-engadget" >}})）。有作者从商业角度分析：后台唤醒频次一旦失控，单用户推理成本很容易超过常规 20 美元的个人月费，因此各家要么限制巡检频次，要么给重度用户定更高的档位（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）。这是作者的推断，文中没有给出 Duet 的实际推理成本。

官方 12-10 的文章预告，正在增加通过邮件和消息联系 Duet 的能力（[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})），没有提到事件触发。

Zoya Vasquez 还发现，Duet 的定时任务不能使用与其他应用的自定义连接，所以它做不了她的催款工作（[Zoya Vasquez：同题三智能体]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})）；TechRounder 认为这一说法缺一手来源，视为未证实（[TechRounder：信息防火墙]({{< relref "/docs/claude-duet/sources/community/2026-10-22-claude-duet-information-firewall" >}})）。

## 等用户回来，也会自行暂停

用户暂时无法批准时，Duet 完成其余部分，之后回来请求批准（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})、[学院教程：主动处理日常任务]({{< relref "/docs/claude-duet/sources/official/2026-11-30-use-claude-duet-proactively-handle-tasks" >}})）。Zoya Vasquez 的同题实测中，这是 Duet 被留下的主要原因：Grok Bot 的提问请求 30 分钟后过期、任务悄悄不执行，Duet「会等着我而不丢掉工作」（[Zoya Vasquez：同题三智能体]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})）。

另一面是无人回应时的暂停。AIMultiple 九个工作日的测试（11-04 起）中，Duet 每天早上给账号所有者发建议消息，六天无人回复后表示将暂停签到，11-11 两项任务都没有运行；作者指出产品简介里写的是约一周没有用户消息后暂停日程（[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})）。

推断：暂停机制对个人用户合理（没人看的晨报只会消耗额度），但对把 Duet 当作无人值守监控的用法是一个隐含限制：定时任务的持续运行取决于用户是否在回应。

另有一种安静的失败：AgentConnect 转述一位评测者的话，Duet 在任务摆着没动时保持安静，他「干脆忘了还有未完成的工作」（[AgentConnect：路由与权限]({{< relref "/docs/industry/sources/community/2026-11-23-agentconnect-always-on-routing" >}})）；Claire Vo 早期的球票任务也是交出去后没有再被提起（[Claire Vo 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-26-chatprd-claire-vo-duet-review" >}})）。12 月的对照文里，作者称自己「有时会错过待处理的请求」，回来才发现工作一直在等他，并认为 Dots 的审批请求更容易发现（[Duet 对 Dots 创始人实测]({{< relref "/docs/industry/sources/community/2026-12-07-claude-duet-vs-openai-dots-nikhil-shukla" >}})）。

相反的观察来自 Bloomberg 一个月的五款实测：Duet 对它认为未完成的任务跟进最执着，用户忘了告诉它某事已完成或改了主意时，它「会每天跟进，或把它记进我的提醒里」，作者认为这可能反而增加工作量（[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})）。推断：两种说法未必矛盾，前者说的是等待用户批准的任务，后者说的是 Duet 从邮件或对话里认定的待办；但资料不足以确认。

## 执行已排定的任务时不一定先问

官方教程写明：Duet 被设计成在重要动作（如发邮件、购物）前确认，「但它不一定会先问，例如执行你已排定的任务时」（[学院教程：主动处理日常任务]({{< relref "/docs/claude-duet/sources/official/2026-11-30-use-claude-duet-proactively-handle-tasks" >}})）。退出预览日志重复了这一说法（[退出研究预览日志]({{< relref "/docs/claude-duet/sources/official/2026-12-10-out-of-research-preview" >}})）。12-10 改写的安全文章把口径写成：「在你不在时运行的例行程序有同样的禁区操作，但不会总是先问」；付款或汇款、删除订单、创建账户等步骤不受「不要再问我」规则覆盖（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）。10 月版的同一篇文章说的是例行程序享有同样的审批防护，12-10 版改成了现在的写法（据资料页收录说明）。

12-10 版帮助页给出了更细的边界：Duet 可能不经询问做小改动，例如保存一封邮件草稿、添加一个没有客人的日历事件；「例行程序自行运行，因此它们不会总是先询问，但自动模式（auto mode）会检查重要操作」；付款即使在例行程序里或用户已设规则时也设计为先问。用户可以用「允许一次」批准单个操作，也可以设长期规则，在设置 > 规则里修改（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。

实测中的例子：六任务实测的第六轮，作者要求每个工作日东京时间上午 9 点检查、只在紧急时通知，Duet 按「设置」二字直接创建了真实的定时任务，没有请作者确认；任务面板显示「紧急 Japan AI 邮件检查」，每天早上检查一次，不是随收随查。由于 Duet 看不到作者的工作邮箱，这项任务的沉默可能被误读为「没有紧急邮件」。作者把这一点记为 Duet「控制较弱」（[六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}})）。日本的首日实测者据官方介绍提醒，按时间自动执行的任务有时会在没有确认的情况下推进，熟悉之前最好不要交给它（[Duet 首日试用四优点]({{< relref "/docs/claude-duet/sources/community/2026-12-01-duet-first-day-four-points" >}})）。反方向的例子：一个定期执行因写不进 GitHub 而失败时，Duet 先报告失败，在添加仓库、扩大权限前征求许可，但连只读就能处理完的促销邮件也一并停住，作者称「停法未免太老实了」（[Duet 三日试用]({{< relref "/docs/claude-duet/sources/community/2026-12-04-shumatsu-duet-three-days" >}})）。

DEV Community 的作者把这种变化概括为：主动式智能体把同意从「逐项批准每个请求」变成「授予常驻权限」（[DEV：先开口的控制权]({{< relref "/docs/claude-duet/sources/community/2026-11-14-devto-claude-duet-control" >}})）。安全上的讨论见[安全]({{< relref "/docs/claude-duet/analysis/security" >}})。

## 实测：发现问题较好，推进和跟进较弱

| 资料 | 观察 |
| --- | --- |
| [WIRED：六款智能体]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})（发布约一天后） | 日程冲突 4/5，只有 Dots 和 Duet 主动发现；半夜的开放式检查 2/5 |
| [Duet 知道何时停手]({{< relref "/docs/claude-duet/sources/media/2026-10-30-inc-duet-knowing-when-to-stop" >}})（10 月底） | 同一条门票开售前一小时提醒的请求：Muse 一天通知 7 次，Duet 只在预售前一小时提醒一次，作者认为它知道何时停手；让它每天下午 4 点查收件箱、Slack、Asana 列待办，作者称做得很好 |
| [Zapier 上手实测]({{< relref "/docs/claude-duet/sources/community/2026-11-04-zapier-what-is-claude-duet" >}}) | 连接 Gmail、日历、Drive 后没有下任何指令，次日早晨 Duet 已汇总 Google 安全提醒邮件；Tasks 标签起初为空，当天上午已有两个它主动找到的任务在运行 |
| [Duet 短臂私人助理]({{< relref "/docs/claude-duet/sources/community/2026-11-08-duet-review-short-arms" >}})（11-08） | 只看截止日期和未办事项，在作者等团队把关的文案上不停催促，作者概括为「它知道时间。不知道人。」；它自己提出的租车比较三天跑五轮，五次「最便宜」从 354 美元到近 1200 美元，最终未订成 |
| [The Verge 一周实测]({{< relref "/docs/claude-duet/sources/media/2026-11-13-theverge-claude-duet-hands-on" >}})（一周） | 发现休假前剩余工作日不够完成大稿，主动提方案、更新编辑的每周笔记并起草 Slack 消息；也有过度积极：9 点前就催改稿，没读出那不是硬截止，也没注意到编辑那边才早上 7 点 |
| [Duet 三周长测]({{< relref "/docs/claude-duet/sources/community/2026-11-15-claude-duet-three-week-test" >}})（三周） | 提醒作者漏邀次日会议的一位参与者，依据是他没打开的 Gmail 通知里客户的附言；作者起初以为是幻觉，核实后属实，称此后又发生几次 |
| [九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})（九个工作日） | 定时监测六个基准网站：Duet 抓到 12 条新内容，抓取率 0.26，四款最低；耗时中位数监测 11 分钟、事实核查 13 分钟；Dots 与 Grok Bot 跑完全部 18 次，Duet 漏掉一些 |
| [找找AI：一周邮箱]({{< relref "/docs/claude-duet/sources/community/2026-11-20-zhaozhaoai-duet-email-week" >}})（约 72 小时） | 每天早上 8 点查 Gmail、起草放进 Tasks：三次提醒中 1 次真的有用，1 次需重写，1 次把信用卡可疑交易通知误判为需回复 |
| [六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}})（周六一次） | 无人提示时 8:47 主动推送「我可以帮忙的任务」清单；作者未给主动行为打分 |
| [Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}}) | 「Duet 非常善于发现问题。它不擅长把事情做完」，例外是以它能运行的检查收尾的工作；转述多名用户的失败：一人 6 天 10 项工作只成了一件求职申请，另一人十项任务「它没能从头做到尾，但它在提醒方面真的很擅长」 |
| [交办杂事一个月]({{< relref "/docs/claude-duet/sources/community/2026-12-05-startugly-duet-errands" >}})（一个月） | 当晚交办四件拖了一周多的杂事（预约清理烘干机通风口、取太阳镜、回改期邮件、起草感谢信），次日下午全部完成，作者「只是逐项批准了返回给我的操作」 |
| [Duet 三日试用]({{< relref "/docs/claude-duet/sources/community/2026-12-04-shumatsu-duet-three-days" >}})（12-01 至 12-03） | 三件定时工作都跑起来了，但没有一件第一次就通过：一次定期执行写不进 GitHub 而停住；X 自动投稿的定时执行晚了约 15 小时才运行，原因未确认 |
| [两周使用 Duet：幕僚长频道]({{< relref "/docs/claude-duet/sources/community/2026-12-07-duet-two-week-test" >}})（两周） | 提醒和定时签到「运转得非常好」；初期它为不重要的邮件设截止日期和提醒，通知到处都是，后来仍每天有噪音，作者只能学会忽略 |
| [三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})（12-04、12-05） | 前一晚傍晚到的采访邀请，次日早间报告中 Duet 把流程推进得最远：指出与发布会撞车并起草回复，停在发送前；作者认为 Duet 和 Dots 的干涉度都不及 Muse，Duet 抢先的程度「正好」 |
| [四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})（12-12） | 把进行方式交给它时 Duet 推进到登记期限、写好草稿，并发现一张含尚未接单货品电镀费的发票、建议暂缓付款 |
| [note Duet 对 Muse 前篇]({{< relref "/docs/industry/sources/community/2026-12-11-note-duet-vs-muse-morning-brief" >}})、[note Duet 一天后篇]({{< relref "/docs/industry/sources/community/2026-12-11-note-duet-one-day-projects" >}})（12-11，日本） | 未受托时在早上 8 点多另发晨间汇总，提醒二手平台售出品的发货；作者让它做美股晨报时，它自设「收盘价要在两处确认」的标准，持仓股几乎全部空白；同日的巡查两次都没通知作者希望被提醒的积分到期 |
| [NeatRead 四款实测对照]({{< relref "/docs/industry/sources/community/2026-12-12-neatread-duet-dots-muse-grok" >}})（12-10 之后） | 晨报抓出站内待审写手和索引问题，建议处理时间并往清单加了三个任务，「在我没有动作的情况下什么都没发生」 |
| [Duet 运营站点案例]({{< relref "/docs/claude-duet/sources/community/2026-11-16-duet-runs-all-things-duet" >}})（截至 12-10） | 一个由 Duet 按定时流程运营的站点自报运行 27 天、Duet 写了 31 篇文章、85 次提交，站长只定方向和审批；构建日志里有针对错过天数的检查，说明有漏发的日子 |
| [Claire Vo 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-26-chatprd-claire-vo-duet-review" >}})、[Aakash 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-31-aakash-claude-duet-review" >}})、[Alarcon：第一天]({{< relref "/docs/claude-duet/sources/community/2026-10-29-chris-alarcon-first-day" >}})（10 月底） | 交出去的任务没有再被提起；大部分功能要靠提示；保险跟进只做了总结 |

Kushal Banda 据此给出的用法是：只交两类工作，一类是纯观察（许诺、回复、冲突、过期工单），一类是能用机器检查收尾的（测试、总数、文件存在），其余当草稿助手；他还称，读过的每个用 Duet 超过一周的人，最后交给它的工作都比一开始少，常见习惯是频道保持少量、检查少而窄（如每天两次、三个收件箱）（[Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}})，转述他人）。三周长测的作者则把 Duet 定位为「贴近环路（near the loop）」：智能体做完工作，只在需要决定或有结果时回来找人（[Duet 三周长测]({{< relref "/docs/claude-duet/sources/community/2026-11-15-claude-duet-three-week-test" >}})）。

推断：12 月的资料没有推翻 11 月的判断，只是把它说得更具体。Duet 的主动性强在读和发现，并把工作推进到发送前一步（起草回复、指出冲突、建议暂缓付款）；弱在需要持续推进的多步事务、网站上的操作和对时效的响应。它的「克制」一面两头被评价：一次提醒不刷屏被视为优点，自设过严标准、判断无事而不通知、失败时整个停住则被视为缺点。

## 通知开关、暂停与用量

12-10 版帮助页把后台工作的开关和用量写得更明确（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）：

- 晨报、检查这类主动后台工作计入每周限额，不计五小时限额；Duet 在用户离开时继续工作，因此可能比只聊天更早碰到每周限额。
- 达到限额时晨报和检查暂停到限额重置；例行程序等其他工作只在开启用量额度时继续。Team 套餐的管理员还可以让晨报和检查使用用量额度。实测者看到 Team 组织设置里「主动工作的用量额度」默认为关（[Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}})）。
- 要少用一些，可以关掉晨报或检查、让它停掉不再需要的例行程序，或在设置里选择「暂停所有计划任务（Pause all scheduled tasks）」，停止计划任务、检查和晨报并保留数据。实测者补充，暂停后聊天和已在运行的任务继续，一次性提醒仍会触发，Claude Code 中的例行任务不受影响（[Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}})）。
- 删除 Duet 数据后，Duet 的计划任务停止，但项目中的计划任务继续运行（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。

## 12 月中旬的实测：晨报、冲突提醒与用量预留

- XDA 的作者每天早上都收到 Duet 的消息；晨报做成 Make 标签页里的页面，设例程每天 6:30 刷新。Duet 提前几天发现工作会议与课程冲突，找好替代时段并备好改期请求，作者称连日历更久的 Dot「两次都没有提醒过我」；它还主动为每周一的例会做文档，并建议改成循环任务（[XDA：Duet 多日实测]({{< relref "/docs/claude-duet/sources/media/2026-12-13-xda-duet-manage-my-life" >}})）。
- 有用户第二天 8:21 收到第一份晨报，只挑了两件事，没有把收件箱里的一切都列出来（[Medium：Duet 第二日实测]({{< relref "/docs/claude-duet/sources/community/2026-12-12-medium-second-day-duet" >}})）。
- 台湾的实测者看到用量页写明会在周四重置前为排程任务预留约 20% 额度；官方只说每隔几小时检查一次、频率不能设置，作者测试不到一天，没有观察到实际间隔（[Moksa：Duet 台湾实测]({{< relref "/docs/claude-duet/sources/community/2026-12-13-moksa-duet-taiwan-test" >}})）。

## 12 月下旬：更主动，也更需要修剪

**主动性。** XDA 的作者用了一个多月后，把 Duet 列为首选助手、Dots 列为落败方（[XDA 一个月对比长测]({{< relref "/docs/industry/sources/media/2026-12-30-xda-duet-dots-month" >}})）：

- Duet 每天早上都发消息，她数出连续 16 天在 8:04；Dot 通常两三天才联系一次，而且多有具体理由。没什么事的日子，Duet 也会找出可能帮得上的事。
- 跟进更执着：一篇只差配图的文章，Duet 连续四个早晨提醒；它建议下午 4:30 前没收到回复就申请延期，并在 4:39 回来报告仍无回复、编辑当时在 Slack 上活跃。
- 提前做完一半：两款都为同一场简报会选了相同时段，Duet 另起草了回信，并在当天早上未经要求整理出产品资料和六个提问。

这与 Bloomberg 作者嫌它跟进太执着是同一种行为的两种评价；XDA 的作者自称爱拖延，认为这「反而对 Duet 有利」。

其他一手记录方向一致：Anish Patil 一周内看到 Duet 当晚标出改期造成的冲突，此前没有让它盯这件事（[一周邮件日历长测]({{< relref "/docs/claude-duet/sources/community/2026-12-22-anish-week-email-calendar" >}})）；Sergio Reis 的一个工作日里，它标出通话与出行撞在一起，并备好改期邮件（[10 小时实测]({{< relref "/docs/claude-duet/sources/community/2026-12-14-sergio-10-hours" >}})）；Android Police 的作者没开 Slack 就得知会议改时间（[Android Police 取代 Gemini]({{< relref "/docs/claude-duet/sources/media/2026-12-20-android-police-replacing-gemini" >}})）。

**默认配置与频率。** 新资料给出的检查次数不同：

| 资料 | 检查与简报 |
| --- | --- |
| [LabHounds 成本实测]({{< relref "/docs/claude-duet/sources/community/2026-12-15-labhounds-cost-review" >}})（12-15，Pro，没有连接应用） | 检查每天 8:10、14:10、20:10 三次，晨间简报 8:40，都不是作者创建的 |
| [Duet 审计聊天实测]({{< relref "/docs/claude-duet/sources/community/2026-12-30-producing-paradise-duet-audit" >}})（12 月，没有邮箱和日历权限） | 检查原设为每天五次；约两周不打开 Duet，例行程序可能暂停 |
| [Analytics Vidhya 实测]({{< relref "/docs/claude-duet/sources/community/2026-12-22-analytics-vidhya-review" >}})（12 月） | 等一位同事回复时，Duet 自己选定 9:35 至 21:35 每小时查一次，后来自行暂停并先问再继续；作者说明这个频率只属于这次盯守 |
| [三款智能体串联实验]({{< relref "/docs/industry/sources/community/2026-12-12-neko-three-agents-relay" >}})（12-12） | 只请它核对日期清单，它自行设定每晚 20:40 检查，在重要日子三天前和前一天通知；能否送达尚未验证 |

推断：单项盯守可以到每小时一次，整体检查是每天三到五次。此前 Duet 自称最多每小时检查一次，可能说的是前者。检查次数为何因账号而异，资料没有说明。

**排定任务时不请示、还会改时间。** LabHounds 请它每天 20:00 查价，Duet 先说在任务对话里设不了例行程序，同一条回复里又建好了，没有确认步骤，并把时间改成 19:41，理由是避开「整点时段繁忙的服务器流量」，同时说明可以要求正好 20:00；任务当天 19:41 准时运行（[LabHounds 成本实测]({{< relref "/docs/claude-duet/sources/community/2026-12-15-labhounds-cost-review" >}})）。Analytics Vidhya 的 9 点简报也排在约 8:50（[Analytics Vidhya 实测]({{< relref "/docs/claude-duet/sources/community/2026-12-22-analytics-vidhya-review" >}})）。这为前文晨报多在 8:11 至 8:43 之间到达提供了一种解释。

**用法要从聊天改为交办。** Android Police 的一位作者五天里约 60 小时把 Duet 当普通聊天应用用，所有内容堆在主频道，Duet 开始反复回查 15 到 30 分钟前说过的话；改为连接应用、交代持续性任务后才好用，作者推测原因是单个频道过长，没有验证（[用错 Duet 的 60 小时]({{< relref "/docs/claude-duet/sources/media/2026-12-26-android-police-duet-60-hours" >}})）。Producing Paradise 的建议是例行程序要少，先用一件自己知道好结果是什么样的重复工作试；作者的每周数字摘要两次运行都没有新的待办（[Duet 审计聊天实测]({{< relref "/docs/claude-duet/sources/community/2026-12-30-producing-paradise-duet-audit" >}})）。

**与 Claude Code 定时任务的区别。** 埃森哲日本的一位员工逐条标注依据后指出：Duet 的预约由 Duet 自己执行，能用连接器、浏览器、记忆和技能；Claude Code 的定期任务每次新开工作区，能用仓库、环境里的 API 密钥和脚本，还能由 API 和 GitHub 事件触发。两者可经 Google Drive 交接，作者没有跑通完整流程（[Duet 与 Claude Code 搭配]({{< relref "/docs/claude-duet/sources/community/2026-12-07-accenture-duet-claude-code" >}})，写于研究预览期）。

## 资料缺口

- 检查频率的官方数字与可调范围：官方只说「每隔几小时」，Duet 自称每小时一次，用户看到每天约五次，有作者找不到设置项；单项监视（如每 3 小时）与整体巡检的关系未说明。
- 定时任务数量、频率、时长的上限。
- 暂停机制的官方规则（多久无回应暂停、如何恢复）：第三方说法有约一周和约两周两种，产品简介原文不在资料库中。
- 定时任务能否使用自定义连接器的官方说明。
- 排定任务中哪些步骤可以不经确认执行：帮助页只举了存草稿、加无客人事件两例，以及付款必问。
- 12-10 新版推理更久、等对话停顿再通知的实际效果，以及是否改变了无人回应时的暂停行为。
- 数周以上的长期运行记录仍少：只有三周、两份一个月左右的个人长测和一个自报 27 天的站点。
- 默认检查次数因账号而异（每天三次或五次）的原因；Duet 避开整点排程是否为固定规则。

## 主要资料

- 官方：[学院教程：主动处理日常任务]({{< relref "/docs/claude-duet/sources/official/2026-11-30-use-claude-duet-proactively-handle-tasks" >}})（晨报、巡检、定时任务、排定任务不一定先问）、[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})（巡检间隔与用量）、[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})（12-10 版：等待批准、例行程序、小改动不问、用量、暂停与删除）、[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})（12-10 版：例行程序同一禁区但不总先问、任务页）
- 媒体：[The Verge 一周实测]({{< relref "/docs/claude-duet/sources/media/2026-11-13-theverge-claude-duet-hands-on" >}})（一周实测）、[WIRED：六款智能体]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})、[XDA：Duet 多日实测]({{< relref "/docs/claude-duet/sources/media/2026-12-13-xda-duet-manage-my-life" >}})（6:30 晨报例程、会议冲突提醒、例会文档）
- 社区：[AgentConnect：路由与权限]({{< relref "/docs/industry/sources/community/2026-11-23-agentconnect-always-on-routing" >}})（Scheduled 默认配置）、[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})（九日定时任务实测、自行暂停）、[Zoya Vasquez：同题三智能体]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})（不实时、等用户回来）、[六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}})（未经确认创建定时任务）、[Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}})（发现与完成、用户习惯）、[找找AI：一周邮箱]({{< relref "/docs/claude-duet/sources/community/2026-11-20-zhaozhaoai-duet-email-week" >}})（一周邮箱）、[Mike Murphy：设置指南]({{< relref "/docs/claude-duet/sources/community/2026-11-25-claude-duet-setup-guide" >}})、[AI超元域：实测复盘]({{< relref "/docs/claude-duet/sources/community/2026-10-29-claude-duet-workflow-review" >}})、[Zapier 上手实测]({{< relref "/docs/claude-duet/sources/community/2026-11-04-zapier-what-is-claude-duet" >}})、[Natalie Walls：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-13-natalie-walls-first-day" >}})、[DEV：先开口的控制权]({{< relref "/docs/claude-duet/sources/community/2026-11-14-devto-claude-duet-control" >}})、[Claire Vo 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-26-chatprd-claire-vo-duet-review" >}})、[Aakash 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-31-aakash-claude-duet-review" >}})、[Alarcon：第一天]({{< relref "/docs/claude-duet/sources/community/2026-10-29-chris-alarcon-first-day" >}})、[Medium：Duet 第二日实测]({{< relref "/docs/claude-duet/sources/community/2026-12-12-medium-second-day-duet" >}})（第二天晨报）、[Moksa：Duet 台湾实测]({{< relref "/docs/claude-duet/sources/community/2026-12-13-moksa-duet-taiwan-test" >}})（排程任务预留额度）
- 2026-12-05 补充：[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})（巡检频次与推理成本的商业分析）。
- 2026-12-13 补充：
  - 官方：[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})（12-10 新版的晨报、通知时机、Tasks）、[退出研究预览日志]({{< relref "/docs/claude-duet/sources/official/2026-12-10-out-of-research-preview" >}})（退出预览、排定任务不总先问）、[产品页]({{< relref "/docs/claude-duet/sources/official/2026-11-05-product-page" >}})（一天四时段场景）
  - 媒体：[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})（急件响应与检查间隔、推进最远）、[Duet 对 Dots]({{< relref "/docs/industry/sources/media/2026-12-08-claude-duet-vs-chatgpt-dots-engadget" >}})（每小时与每 10 分钟的盯守对照）、[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})（跟进执着）、[Duet 知道何时停手]({{< relref "/docs/claude-duet/sources/media/2026-10-30-inc-duet-knowing-when-to-stop" >}})（只提醒一次）、[Innovatopia 两日实测]({{< relref "/docs/claude-duet/sources/media/2026-12-13-innovatopia-duet-two-day-test" >}})（检查次数与时刻）
  - 社区：[Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}})（通知设置、暂停、Team 用量额度）、[交办杂事一个月]({{< relref "/docs/claude-duet/sources/community/2026-12-05-startugly-duet-errands" >}})（盯守、杂事交办）、[Duet 三周长测]({{< relref "/docs/claude-duet/sources/community/2026-11-15-claude-duet-three-week-test" >}})（三周长测、主动发现疏漏、待审阅）、[Qiita Duet 盯守与手机开发]({{< relref "/docs/claude-duet/sources/community/2026-12-09-qiita-duet-advent-watch-todo" >}})（每 3 小时盯守、不能即时反应）、[Duet 与 Claude Code]({{< relref "/docs/claude-duet/sources/community/2026-12-10-duet-and-claude-code" >}})（找不到频率设置）、[Duet 三日试用]({{< relref "/docs/claude-duet/sources/community/2026-12-04-shumatsu-duet-three-days" >}})（定时执行失败与延迟）、[两周使用 Duet：幕僚长频道]({{< relref "/docs/claude-duet/sources/community/2026-12-07-duet-two-week-test" >}})（通知噪音）、[Duet 短臂私人助理]({{< relref "/docs/claude-duet/sources/community/2026-11-08-duet-review-short-arms" >}})（催促与租车）、[Duet 运营站点案例]({{< relref "/docs/claude-duet/sources/community/2026-11-16-duet-runs-all-things-duet" >}})（定时运营站点）、[Duet 首日试用四优点]({{< relref "/docs/claude-duet/sources/community/2026-12-01-duet-first-day-four-points" >}})（定时任务可能不经确认）、[首次试用：四任务四分钟]({{< relref "/docs/claude-duet/sources/community/2026-12-02-hiroaki-duet-first-four-tasks" >}})（四任务并行）、[Duet联动Claude Code实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-developersio-duet-claude-code" >}})（向 Claude Code 会话传话）、[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})（急件 10 分钟未通知）、[note Duet 一天后篇]({{< relref "/docs/industry/sources/community/2026-12-11-note-duet-one-day-projects" >}})、[note Duet 对 Muse 前篇]({{< relref "/docs/industry/sources/community/2026-12-11-note-duet-vs-muse-morning-brief" >}})（巡查不通知、自设标准）、[Duet 对 Dots 创始人实测]({{< relref "/docs/industry/sources/community/2026-12-07-claude-duet-vs-openai-dots-nikhil-shukla" >}})（错过待处理请求）、[NeatRead 四款实测对照]({{< relref "/docs/industry/sources/community/2026-12-12-neatread-duet-dots-muse-grok" >}})（只建议不执行）
- 2027-01-01 补充：媒体 [XDA 一个月对比长测]({{< relref "/docs/industry/sources/media/2026-12-30-xda-duet-dots-month" >}})（一个多月对照、连续 16 天晨间消息）、[用错 Duet 的 60 小时]({{< relref "/docs/claude-duet/sources/media/2026-12-26-android-police-duet-60-hours" >}})（单频道误用）、[Android Police 取代 Gemini]({{< relref "/docs/claude-duet/sources/media/2026-12-20-android-police-replacing-gemini" >}})；社区 [LabHounds 成本实测]({{< relref "/docs/claude-duet/sources/community/2026-12-15-labhounds-cost-review" >}})（自建任务、改时间、空闲消耗）、[Duet 审计聊天实测]({{< relref "/docs/claude-duet/sources/community/2026-12-30-producing-paradise-duet-audit" >}})（两周暂停、每天五次检查）、[Analytics Vidhya 实测]({{< relref "/docs/claude-duet/sources/community/2026-12-22-analytics-vidhya-review" >}})（每小时盯守）、[一周邮件日历长测]({{< relref "/docs/claude-duet/sources/community/2026-12-22-anish-week-email-calendar" >}})、[10 小时实测]({{< relref "/docs/claude-duet/sources/community/2026-12-14-sergio-10-hours" >}})（冲突提醒）、[三款智能体串联实验]({{< relref "/docs/industry/sources/community/2026-12-12-neko-three-agents-relay" >}})（自设每晚检查）、[Duet 与 Claude Code 搭配]({{< relref "/docs/claude-duet/sources/community/2026-12-07-accenture-duet-claude-code" >}})（与 Claude Code 定期任务的区别）。
