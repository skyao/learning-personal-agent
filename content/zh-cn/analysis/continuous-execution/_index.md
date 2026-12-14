---
title: "持续执行"
linkTitle: "持续执行"
weight: 30
analyzedAt: 2026-12-14
products: [muse, dots, claude-duet, grok-bot, manus-cue, lingguang, today, gemini-spark, instinct, workbuddy, microsoft-autopilot, poke]
description: >
  12 个产品都能在用户离开后按时间表工作，分歧在三处：能否由事件唤醒，平台是否自己决定醒来，以及用户不在时遇到需要批准的步骤怎么办。12 月的同题实测把第一处分歧量化了：对新到的急件邮件，事件驱动的 Dots 约 1 至 2 分钟通知，按间隔巡检的 Muse、Claude Duet 和免费版 Gemini Spark 要等下一次检查。频率的实际上限普遍是用量额度，而不是公开的任务数；主动消息多了常设指示、安静时段一类软性控制，仍没有硬性上限。截至 2026-12-14 的资料，定时任务大多能按时跑，主动发现和把事推进到底仍弱，多产品同条件对照最长仍是九个工作日。
---

## 概要

- **定时是共同底座，事件触发是分水岭。** 12 个产品都支持按时间表运行。事件触发的覆盖差别很大：Grok Bot 的例程有 11 类触发器，WorkBuddy 和 Poke 接受邮件或 webhook，Gemini Spark 只在 Pro、Ultra 档开放 Gmail 与话题触发；Claude Duet 12-10 退出研究预览后仍按间隔运行，Manus Cue 官方称支持事件、实测只见时间触发。12 月 PC Watch、業務システム.com、Engadget 的同题测试中，Dots 对新邮件约 1 至 2 分钟通知（盯网页时每 10 分钟查一次），Muse 的检查间隔由它按任务自定（从每 15 分钟到每天一次），Duet 自称每小时一次，免费版 Gemini 每天最多一次。
- **「主动」有一部分不是用户设的。** Dots 的只读主动研究、Grok Bot 主 Bot 的后台检查（check-in）、Muse 系统自带的 Feed 作业和心跳、Manus Cue 每 12 小时的 Dream、Today 的早晚简报，都由平台决定何时醒来。Grok Bot 12-07 的文档写明了检查读取哪些内容，12-10 起用户可以给 Bot 自发的消息设常设指示，但检查是否发生仍由平台决定，关闭要联系支持。
- **频率的实际上限是用量。** 公开任务数上限的只有 Grok Bot、Gemini Spark、WorkBuddy 等少数几家，而决定能挂多少任务、跑多勤的主要是额度：Grok Bot 一位用户每周 568 次唤醒在周四耗尽额度，Autopilot 每次检查都扣 Copilot Credits，Poke 把后台实时自动化放在付费档，Duet 12-10 起把晨报与检查计入每周限额并新增「暂停所有计划任务」开关。降本的做法都是不在无事时唤醒模型：Grok Bot 的事件触发、社区的「门控放在模型之外」、WorkBuddy 用户把秒级盯价交给不耗积分的服务端提醒。
- **无人在场时的批准有四种处理。** 等用户回来（Duet；Dots 提出问题后也一直等），过期后不执行（Grok Bot 约 30 分钟、Autopilot 审批卡过期则该步跳过，Muse 有用户报告批准卡约 30 分钟作废），一次批准后继续执行（Dots 有给已付款客户发催款信的实测），或者事先放开权限（WorkBuddy 推荐并默认选中完全访问，Muse 用户改为全权交给它自动发帖，Duet 12-10 的文档写明例行程序不会总是先问）。LangChain 12-08 的白皮书给出的工程做法是等待批准时「停驻」、不占算力；资料中仍没有一家产品同时解决了「不丢工作」与「不越权」。
- **开口的门槛靠模型判断，缺硬性控制。** Today 只在早晚两个锚点开口并按回复和阅读降频，灵光只做三层提醒中的第一层和少量第二层，Muse 称门槛「很高」。12 月新增的控制都是软性的：Grok Bot 的常设指示、Duet 默认 23:00 到 08:00 的安静时段和等对话停顿再通知、Muse 在对话里调低。两个方向的失败都更具体了：Muse 做出没有委托的报价单并改写台账，Duet 巡查判断无事而漏提积分到期，Grok Bot 发完进度就停下等用户催。PersonalAgentEval 中主动性是 40 个智能体平均分最低的维度（35.2），被跟踪产品从 Duet 70.2 到 Manus Cue 16.0 不等，Muse 只有 26.6，与实测中「最主动」的印象相反。
- **实测：定时能跑，发现与推进是两回事。** AIMultiple 九个工作日的同条件测试中，Dots 与 Grok Bot 跑满 18 次定时任务，Duet 有遗漏；同一工作说明下四款智能体共找到 47 条新内容，四款都发现的只有 3 条。12 月新增的同题对照集中在急件响应，没有一份超过一周；单产品的长时间记录多了 Grok Bot 的过夜数据迁移、Duet 一个月的杂事交办和一个自报运行 27 天的站点。Duet、灵光、Gemini Spark 善于盯着和提醒、把事推进到底仍弱的判断没有变。
- **方向是从定时提醒走向长期目标，监督随之移到智能体之外。** Muse 的 Goals、Autopilot 即将推出的 Goals、Today 按月推进的人生目标、灵光的「帮我管」都在把单次定时任务升级为跨数天到数月的委托，Today 的齐俊元把 2027 年的目标定为「3 个月以后你真的瘦了」这类长程结果。Meta 12-11 的长周期评测 PSIVal 中最好的模型平均通过率 27.6%，失败多在判断：把沉默当作同意、等一个永远不来的批准、提前花光预算。LangChain 与一篇 Medium 长文都主张把限制和监督放在智能体之外：会过期的权限、支出断路器、每日复核「世界变化量」。

## 各家做法对照

| 产品 | 触发方式 | 公开的数量与频率限制 | 无人在场时的批准 | 详见 |
| --- | --- | --- | --- | --- |
| Muse | 时间、位置；官方称「相关事件」但未列清单；系统自带每小时 Feed 作业与 30 分钟心跳；检查间隔由 Muse 按任务自定，用户实测从每 15 分钟到每天一次 | 未公布任务数，按每周令牌计量 | 写操作逐次批准；有用户报告批准卡约 30 分钟过期作废，也有用户改为全权放手后自动发帖 | [Muse：持续执行]({{< relref "/docs/muse/analysis/continuous-execution" >}}) |
| Dots | dot 自己决定何时醒来；定时；受支持服务的事件监控（Gmail 急件实测约 1 至 2 分钟通知）；只读主动研究；有用户经 MCP Events 唤醒 | 未公布数量、最短间隔、时长；Plus 有每日工作量上限，数字未公布 | 对外联系须单独批准；实测中一次批准被当作整串邮件的许可；提出问题后一直等用户 | [Dots：持续执行]({{< relref "/docs/dots/analysis/continuous-execution" >}}) |
| Claude Duet | 每天一份晨报加白天每隔几小时的 Check-in（用户看到约每天五次，Duet 自称每小时一次）；用自然语言排定例行程序与单项盯守；不由事件触发 | 未公布；12-10 起晨报与检查计入每周限额，可「暂停所有计划任务」；无人回应时自行暂停 | 先做完其余部分，等用户回来再请求批准；12-10 的文档写明例行程序「不会总是先问」，付款仍先问 | [Claude Duet：持续执行]({{< relref "/docs/claude-duet/analysis/continuous-execution" >}}) |
| Grok Bot | 例程：时间表加 11 类触发器（Slack、GitHub、Gmail、Bot 邮箱、webhook、监视应用等）；主 Bot 不时自行检查（12-07 文档写明读取范围），并把只汇报的定时例程改挂事件 | 每 Bot 50 个例程，间隔至少 5 分钟，合计每小时 300 次；超限不重试；12-08 起所监听应用限流或出错时等待重试 | 无人在场时发起的批准约 30 分钟后过期，任务不执行；自动审查检查例程的高风险操作 | [Grok Bot：持续执行]({{< relref "/docs/grok-bot/analysis/continuous-execution" >}}) |
| Manus Cue | 自动化：官方称可按时间或事件，Mac 客户端实测只有时间；智能体自己的邮箱与电话作为信息入口；记忆的 Dream 每 12 小时在后台运行 | 未公布 | 任务卡写入「Never book or pay」这类规矩；Explore 确认后才执行 | [Manus Cue：持续执行]({{< relref "/docs/manus-cue/analysis/continuous-execution" >}}) |
| 灵光 | 「帮我管」：定时检查加条件提醒，检查频率常由灵光自己定（12 月实测：短途游每周三晚、自动续费每月 1 日晚） | 未公布 | 先读、再盯、最后才办；支付和发消息的最后一步交回用户 | [灵光：持续执行]({{< relref "/docs/lingguang/analysis/continuous-execution" >}}) |
| Today | 早晚两份简报；单次与周期任务 | 未公布 | 未经确认不发邮件、不改日历、不给任何人发消息；部分预先授权的任务可自动运行 | [Today：持续执行]({{< relref "/docs/today/analysis/continuous-execution" >}}) |
| Gemini Spark | 计划：按时间；Pro、Ultra 另有 Gmail 与话题触发；购物监控最长 14 天 | Pro、Ultra 50 个计划、可精确定时；免费与 Plus 10 个、每天最多一次、只能选大致时段；同时最多 15 个任务 | 帮助页提醒离线时「你可能无法阻止 Gemini 完成意外操作」；购物默认先通知确认 | [Gemini Spark：持续执行]({{< relref "/docs/gemini-spark/analysis/continuous-execution" >}}) |
| Instinct | 据用户描述：邮件到达、日历变动、到达地点、定时；第三方从账号内看到时钟及邮件、日历、文档、位置事件都可唤醒，唤醒前平台做安全检查；官方未公布触发模型 | 未公布；曾因每小时数百次请求导致用户的 Resy 账号被封 | 除购买外无文档；多起越过授权的案例 | [Instinct：持续执行]({{< relref "/docs/instinct/analysis/continuous-execution" >}}) |
| WorkBuddy | 定时任务（本地、项目、云端）；邮件到达、项目 Webhook、即时通讯消息 | 自动任务数按套餐 3、15、30、99 个（国际版同数）；本地任务须开机 | 默认权限下停在等待确认；定时任务页推荐「完全访问权限」，新建表单也默认选中，权限页建议只在隔离环境短时使用 | [WorkBuddy：持续执行]({{< relref "/docs/workbuddy/analysis/continuous-execution" >}}) |
| Microsoft Autopilot | 例程：按时间表或事件；用户实测的默认例程为工作日早晨简报、工作时段每小时查变化、下午给回复建议；例程不用浏览器；Goals 即将推出 | 未公布数量；每次检查或行动都消耗 Copilot Credits，额度用完静默停止 | 每一步与保存的指令比对；审批卡过期则该操作不运行，其余继续 | [Microsoft Autopilot：持续执行]({{< relref "/docs/microsoft-autopilot/analysis/continuous-execution" >}}) |
| Poke | 账户信号、用户用纯文本写的自动化、外部服务经入站 API 推送事件 | 主动更新与后台实时自动化从 Pro 档起；Ultra 自动化频率限制最高 | 资料没有说明 | [Poke：持续执行]({{< relref "/docs/poke/analysis/continuous-execution" >}}) |

## 三种起点：定时、事件、平台自己醒来

[六款主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}}) 认为智能体「在没有你发来新消息的情况下开启一个回合时」就是主动的，触发方式分为定时、事件、自唤醒三类，并指出自唤醒「只有在允许智能体什么都不说时才成立」。[搭建个人助手六种方案]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}}) 的分法类似：时钟（cron）、数字事件（webhook、MCP Events）、物理上下文（位置、时间），并称「一个只能拉取的助手就是一个搜索框」。Anthropic 的工程文章则提醒，全天候智能体「实际上并不是『始终在线』的」：大部分时间休眠，被事件唤醒后执行一次运行，结束时保存发生的事（[Anthropic：全天候智能体]({{< relref "/docs/industry/sources/official/2026-11-13-building-always-on-agents" >}})）。

12 月的几篇长文把这套分法说得更细。LangChain 的白皮书把事件来源分为真实世界事件、开发者设的日程和智能体给自己设的日程，「主动」则靠两种机制：按固定间隔、带通用指令醒来的心跳，以及为特定任务自行安排的调度器；它举的例子是 OpenClaw「默认每 30 分钟在心跳时醒来」，读一份简短清单，无事就保持安静（[构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})）。一篇中文商业分析强调「Agent在休眠状态下无法自行唤醒」，要靠定时任务、外部事件推送、周期巡检三类外部触发，再经过预检过滤、打扰判断等几步才发出主动消息（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）。Qiita 的一位作者则把「常驻」拆成三层：下次对话仍有记忆、能等待预定事项与事件、操作系统与进程一直运行，并指出「要实现前两点，第三点并非必需」（[三产品技术比较]({{< relref "/docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison" >}})）。Alpha Flow 的说法更直白：「一直在干活」不等于模型一直在运算，「大部分时候它是在等：等时间到、等邮件来、等你点头」（[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})）。

按这三类看 12 个产品：

- **定时**：全部支持。用户侧的形态有提醒与周期任务（Muse）、计划（Gemini Spark）、例程（Grok Bot、Autopilot）、定时任务（WorkBuddy）、自动化（Manus Cue、Poke）。国内产品常把用户的一句话主动整理成定时任务，但并不稳定：同题实测中，「每天检查邮箱」被灵光直接设成定时任务，Today 只执行了一次（[灵光与 Today 实测]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}})）。
- **事件**：差别最大。Grok Bot 最全，11-30 的 v1.4.0 把事件触发列为主要更新，被一篇社区对比称为六款中「唯一能对我们的 GitHub issue 即时作出反应的托管智能体」（[六款主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}})，写于更新之前）；WorkBuddy 有邮件、Webhook、即时通讯消息；Poke 有入站 API；Gemini Spark 的 Gmail 与话题触发只在付费高档。Claude Duet 一切按计划运行，10:05 到的工单要等下一次检查（[Duet 页]({{< relref "/docs/claude-duet/analysis/continuous-execution" >}})）。Dots 的说法不一：官方称受支持服务可做事件监控，同题实测称它能对已连接应用中的事件作出反应（[同题三智能体实测]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})），一篇对比则称文档没有提到 webhook（[六款主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}})）。位置是一种特殊事件：Muse 接受到攀岩馆就发训练计划，Dots 拒绝；Grok Bot 用户则自己用 webhook 把手机的到达与离开接了进来（见[Grok Bot 页]({{< relref "/docs/grok-bot/analysis/continuous-execution" >}})）。12 月台湾一位作者用自建工单系统比较四款被新工单唤醒的方式：Dots 订阅 MCP Events，Grok Bot 用 webhook 触发例程，Muse 自己写程序在云端电脑上用 WebSocket 保持连接（17 秒回复，约两小时后订阅失效），Duet 只确认能经 /fire 启动 Claude Code 云端任务（[四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}})）。
- **平台自己醒来**：Dots 的主动研究在后台只读查看已连接来源、记私人笔记，只读限制「在代码中强制执行」；Grok Bot 主 Bot 在没有任何例程时也会检查已连接的应用；Muse 的虚拟机里有 24 个每小时一次的 Feed 作业和每 30 分钟的心跳；Today 的早晚简报开启即有，被[鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}})的作者称为「一个结构」，区别于由用户设定的日报任务。12 月的资料补上了几处细节：Grok Bot 12-07 的文档写明主 Bot「会不时自行主动检查」，读取已连接应用以及它自己的对话、记忆与例程，频率只写「不时」；Manus Cue 的帮助页写明记忆的 Dream 每 12 小时在后台回顾一次；Duet 的晨报与日间检查默认开启，有用户在设置页看到次日 8:13 的检查和 8:43 的晨报（见各产品页）。

推断：用户设的任务和平台自发的检查是两套机制，前者由用户管理，后者的频率和范围由厂商决定。Grok Bot 的文档最坦白（关通知不关检查，要关检查须联系支持），其他产品大多没有说明平台自发检查的频率。这一差别直接关系到用量（下一节）和隐私（见[Grok Bot：隐私]({{< relref "/docs/grok-bot/analysis/privacy" >}})、[Dots：隐私]({{< relref "/docs/dots/analysis/privacy" >}})）。

## 急件：事件驱动与巡检的时延

12 月的几组同题测试第一次把事件还是巡检变成了可比的时延：

| 测试 | 条件 | 结果 |
| --- | --- | --- |
| [三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}}) | 2026-12-04 至 05，同一 Gmail 与日历，错开发 5 封急件、2 封非急件，要求急件马上通知；Duet、Dots、Muse | 被问到检查方式时，Dots 答新邮件一到就确认，作者称几乎 1 分钟内反应；Muse 答每 15 分钟，Duet 答每 1 小时；Muse、Duet 的时延取决于邮件在检查前还是后到达，各封的具体时延只在图片里 |
| [四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}}) | 2026-12-12 发布，同一虚构町工厂的 Gmail，交出年末安排后发一封紧急交期邮件；Muse、Dots、免费版 Gemini、Duet | Dots 约 2 分钟主动通知；Muse（自定每天早上查一次）、Gemini（免费版排程每天最多一次）5 分钟后仍未通知，Duet 10 分钟后仍未通知，都要被问才答 |
| [Duet 对 Dots]({{< relref "/docs/industry/sources/media/2026-12-08-claude-duet-vs-chatgpt-dots-engadget" >}}) | 2026-12-08，NVIDIA 新闻室发某公告时提醒；Dots、Duet | Dot 每 10 分钟检查一次，几乎与公告同时抓到；Duet 称只能每小时检查一次 |
| [Dots 与 Muse 实测]({{< relref "/docs/industry/sources/media/2026-12-04-lifehacker-dots-vs-muse" >}}) | 12 月，每小时报告前往某地的驾驶时间；Dots、Muse | 及时性不相上下 |

几位作者都提醒了口径。Qiita 的作者指出，Muse 的巡查间隔与 Duet 的「每隔几小时」不能直接比较，「所以即便直接比较间隔的数字，也无法比较通知的及时性与成本」，他也没有测 Dots 从邮件到达到通知的时间（[三产品技术比较]({{< relref "/docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison" >}})）。業務システム.com 的作者据此认为，想对来信立刻反应，目前需要 Dots 或付费的 Gemini（[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})）。Vaul Labs 的作者泛指四款产品时认为「始终在线」多半是营销，它们是自己定日程、到点醒来检查（[四款并行两周体验]({{< relref "/docs/industry/sources/community/2026-12-10-vaullabs-fall-for-grokbot" >}})）；这与 Dots 对 Gmail 的事件驱动表现不完全一致，可能只适用于没有事件监控的来源。

推断：急件时延取决于两件事，一是来源有没有事件监控，二是巡检产品为这项任务定的间隔。Muse 的间隔由它按任务自定，交代任务时写明频率才可靠；Duet 的整体巡检间隔用户不能直接调。时延之外的可靠性对照见[主题：实际效果与可靠性]({{< relref "/analysis/reliability" >}})。

## 频率的实际上限是用量

公开的硬上限对个人用户很少构成约束，真正决定跑多勤的是额度。各家的说法和实测：

| 产品 | 频率与用量的关系 |
| --- | --- |
| Claude Duet | 发布稿称每隔几小时检查，「因为不停检查会更快耗尽你套餐的限额」；12-10 版帮助页写明晨报与检查只计每周限额、不计五小时限额，达到限额即暂停，可一键「暂停所有计划任务」；台湾用户看到用量页为排程任务预留约 20% 额度；有用户自报每五分钟查一次邮件，一夜用掉 Max 周限额 40%（转述） |
| Grok Bot | 文档提醒每小时的日程或繁忙频道的 Slack 触发器「可能一天就用掉一周的用量」；一位用户每周唤醒 568 次，周四耗尽额度，改为按手机位置在模型之外门控后降到 274 次；v1.10.2（12-10）起仪表板显示繁忙例程每次运行的成本 |
| Microsoft Autopilot | 许可指南写明经常性工作「每次在 Autopilot 检查或采取行动时」都消耗 Copilot Credits；额度用完时例程静默停止，12-03 的已知问题文档仍确认应用内没有提示 |
| Poke | 创始人称真正花钱的是实时推理，例如对每封来信都运行的自动化；后台实时自动化只在 Pro 档以上 |
| Gemini Spark | 免费档每天最多一次、只能选大致时段，被一篇对比称为「市场上最便宜的定时任务」（[20 美元四智能体对比]({{< relref "/docs/industry/sources/community/2026-11-22-four-agents-twenty-dollars" >}})） |
| Dots | Plus 的 dot 有每日工作量上限（暂时提高，数字未公布），达到后不能在其他线程启动新任务；dot 看不到用户的用量，不会在接近上限时放慢；后台智能体与主动研究是否计入，资料没有说明 |
| Muse | 按每周令牌计量；一位日本用户定期监视 Slack，因每次都耗大量 token，11 月内停掉 |
| WorkBuddy | 定时任务按次扣积分；有作者提醒试跑过的任务要删掉，「免得在后台白白扣积分」；一位用户把秒级盯价交给自选股服务端提醒，只让模型每个交易日 18:00 跑一次日报 |

第三方给出的成本账：每 30 分钟一次心跳就是每天 48 个回合，每个回合可能包含多次模型调用（[六款主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}})）；用前沿模型空转轮询每月可能烧掉 100 至 200 美元（[搭建个人助手六种方案]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}})）；ChatGPT Plus 每月 40 条智能体消息，一个每日定时任务约耗 30 条，第二个放不下（[20 美元四智能体对比]({{< relref "/docs/industry/sources/community/2026-11-22-four-agents-twenty-dollars" >}})，作者推算）。截至 11-15 的用量对照称 ChatGPT 免费、Plus、Pro 的活跃定时任务分别为 3、5、15 个，只有 Manus 和 Meta 用可计数的单位计量（[六款智能体用量对照]({{< relref "/docs/industry/sources/media/2026-11-15-ai-agent-usage-limits-compared" >}})）。千问的蒋冠军称，帮用户抢到一张 10 元优惠券，token 成本可能更高（[机器之心：对谈千问蒋冠军]({{< relref "/docs/industry/sources/media/2026-11-05-jiqizhixin-qwen-jiang-guanjun" >}})）。12 月的两篇中文分析补了量级：唤醒频次一旦失控，「单用户推理成本很容易超过常规20美金个人月费」，所以各家要么限制巡检频次，要么给重度用户定更高的档位（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）；按激活时长计费的云电脑是成本大头，一个用户每天唤醒 20 次、每次跑十几分钟，一个月就是几十个小时的 CPU 沙箱（[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})，作者举例）。Medium 的一篇长文说得更简单：「一个在你睡觉时工作的智能体，也在你睡觉时花钱」（[智能体连跑数日谁监督]({{< relref "/docs/industry/sources/community/2026-12-07-medium-ai-agents-run-for-days" >}})）。

[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})的作者认为收费方式会影响后台跑得多勤：Dots、Grok Bot 含在订阅里，收入不随任务数增长；Duet 与 Claude 共用额度；Autopilot 按量扣点；Muse 靠订阅限流加交易佣金。这是作者的观点，没有成本数据支撑。

降本的思路已经比较一致：不在无事时唤醒模型。Grok Bot v1.4.0 称事件触发的例程「不会在定时检查上消耗额度」；Grok Bot 用户的位置门控用 shell 脚本在调用智能体之前判断；Hermes 的监控模式在廉价检查无变化时完全跳过模型（[六款主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}})）；DeepSeek 文章提出先用程序规则筛消息来源，再交大模型判断是否介入（[AI产品阿颖：看懂 LobeHub]({{< relref "/docs/industry/sources/community/2026-11-05-ayingai-lobehub-super-agent" >}})，转述）。WorkBuddy 一位用户的「动静分离」是同一思路的产品内做法：秒级盯价交给「零额度消耗」的服务端提醒，模型只做盘后汇总（见[WorkBuddy 页]({{< relref "/docs/workbuddy/analysis/continuous-execution" >}})）。Qiita 的作者建议把监控成本拆成确认费用与模型判断费用分开算：轮询形态看间隔与对象数，事件形态看接收件数与筛选后的触发比例（[三产品技术比较]({{< relref "/docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison" >}})）。LangChain 则把每小时支出与速率限制当作无人观看时的自动断路器（[构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})）。Anthropic 则把另一半原因归于模型变便宜，称某长周期编程基准上 Opus 5.5 每解决一个任务的成本比 Opus 5 低 78%（[Anthropic：全天候智能体]({{< relref "/docs/industry/sources/official/2026-11-13-building-always-on-agents" >}})）。

## 任务的生命周期：限制公开的程度差别很大

| 项目 | 公开较多的产品 | 未公布的产品 |
| --- | --- | --- |
| 数量上限 | Grok Bot 每 Bot 50 个例程；Gemini Spark 50 或 10 个计划；WorkBuddy 3 至 99 个 | Muse、Dots、Duet、Cue、灵光、Today、Instinct、Autopilot、Poke |
| 最短间隔与频率 | Grok Bot 至少 5 分钟、每小时合计 300 次；Gemini Spark 免费档每天一次 | 其余 |
| 失败与重试 | WorkBuddy：模型排队满时自动重新排队，提示词已发出后失败不换模型重跑，检测到循环时暂停；Grok Bot：超限即失败、不自动重试，保留最近 20 条运行记录，12-08 起所监听应用限流或出错时等待重试，12-09 起失败的运行标为失败而不是一直显示运行中 | 多数产品 |
| 无人回应时 | Duet 约一周无用户消息后暂停日程（AIMultiple 的测试中六天无人回复后自行暂停签到）；Grok Bot 用户离开很久后会询问是否继续，不回应就暂停；Dots 提出问题后一直等，有用户半天后才发现它卡住 | 其余 |
| 停止的含义 | Dots：暂停不删信息，单独的 Work 或 Codex 任务和另行安排的任务可能继续，要分别停；Duet：「暂停所有计划任务」停掉检查与晨报，聊天、已在运行的任务和一次性提醒照常，删除 Duet 数据后项目中的计划任务仍运行；Autopilot：停止请求「并不证明」已开始的操作被取消，IT 阻止约一小时生效 | 其余 |
| 清单是否完整 | Dots 12-02 起的 Activity 视图列出进行中与后台盯着的事项；Grok Bot 成员只能管自己的例程，「不存在团队级的例程列表」 | Muse 的一条每 15 分钟盘中检查不在排程清单上，只能在对话里叫停（台湾用户实测） |

实测暴露的问题多出在任务的建立和状态显示，而不是调度本身：Manus Cue 口头答应「我先安排跟踪」却没建任务，定时任务的日期被设成一年后；WorkBuddy 的推送内容日期错了一年，执行与推送是两个状态；Dots 整体暂停期间到期的一次性任务没有送达，列表却标为「已完成」。Dots 的帮助文档也承认「运行完成本身并不确认所要求的结果已经实现或交付」（各产品页）。12 月又有两例：Duet 的一次 X 定时投稿晚了约 15 小时才运行，原因未确认；Grok Bot 每次发完状态更新就结束回合，测试者在 1 小时 20 分内发了 6 次「Please continue.」，事后查日志才知道它一直在后台运行（见各产品页）。

业内文章给出的架构要求与这些问题一一对应。Anthropic 把全天候智能体拆成五个基本组件：事件收件箱、计时器、记忆、权限和发件箱；收件箱是唯一可信来源，worker 中途终止可由新 worker 重试，每个进行中的任务保留一个进度文件，下次运行从停下处继续（[Anthropic：全天候智能体]({{< relref "/docs/industry/sources/official/2026-11-13-building-always-on-agents" >}})）。[鸿煊：PA 的工程内核]({{< relref "/docs/industry/sources/community/2026-11-07-hongxuan-engineering-core" >}}) 和 [Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}}) 都要求把任务账本、权限、触发条件和已对外发出的动作放到会话之外，用可恢复的状态机记录哪些已执行、哪些等待批准、哪些可安全重试、哪些需要回滚，因为邮件已发出后从头重跑会重复操作；验证完成要看外部状态，「不能只听 Agent 自述」。

12 月的工程资料把这些要求落到了运行时上。LangChain 的运行时把进度和待处理的审批存在进程之外，崩溃或重新部署后从最后保存的步骤接着跑，重试有次数上限，「所以反复失败的运行不会无限循环」；它还提醒，常驻智能体「会在下一次触发时重新醒来，停掉它不只是取消一次运行」，需要能一次打断全部进行中与排队中运行的终止开关（[构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})）。OpenClaw 的网关文档写明，睡眠后错过的节拍会合并、到期任务各派发一次，有副作用的调用要带幂等键才能安全重试（[OpenClaw 网关架构]({{< relref "/docs/industry/sources/official/2026-10-24-openclaw-gateway-architecture" >}})）。Anthropic 2025-11 的长任务 harness 文章则记下了两种失败：一次做太多、上下文中途耗尽留下半成品，以及后来的会话「会四处看看，发现已经取得了进展，便宣布工作已完成」；解法是进度文件加 git 历史，每个会话开工前先读进度、跑一遍基础测试（[Anthropic：长任务 harness]({{< relref "/docs/industry/sources/official/2025-11-26-effective-harnesses-long-running" >}})）。

推断：产品侧公开的生命周期规则，WorkBuddy 和 Grok Bot 最细，其余多数只有可以暂停、删除一层。WorkBuddy提示词已发出则不重跑的规则和上述副作用分开记账的要求是同一个问题的答案，其他产品在这一点上没有说明。

## 用户不在时遇到需要批准的步骤

这是持续执行与安全的交汇点。[同题三智能体实测]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}}) 的作者用两周在六款产品里搭同一批智能体，把差别概括为：凌晨 3 点提出的问题，「要么等待、要么过期、要么继续执行」。

| 处理方式 | 产品与表现 | 代价 |
| --- | --- | --- |
| 等用户回来 | Duet 先做完其余部分，之后带着请求回来；Dots 提出问题后一直等 | 任务停滞；Duet 在任务摆着不动时保持安静，有评测者「干脆忘了还有未完成的工作」（[AgentConnect：路由与权限]({{< relref "/docs/industry/sources/community/2026-11-23-agentconnect-always-on-routing" >}})，转述），12 月仍有用户称自己「有时会错过待处理的请求」 |
| 过期，不执行 | Grok Bot 无人在场时的批准约 30 分钟过期（10-26 前约 10 分钟）；Autopilot 审批卡过期则该操作不运行、任务其余继续；Muse 有用户报告批准卡约 30 分钟有效，一次外出期间备好的 15 条投稿全部作废 | 作者的收件箱分拣任务某个夜里就这样悄悄没有执行（[同题三智能体实测]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})） |
| 一次批准，持续执行 | Dots 批准第一封催款提醒后自行发送后续提醒，给当天已付款的客户发了第二封（[同题三智能体实测]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})）；Duet 被要求「设置」值守任务时未经确认直接创建（[六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}})） | 批准的范围由智能体自己划定 |
| 事先放开权限 | WorkBuddy 定时任务页推荐「完全访问权限」，新建表单默认选中；Muse 的那位用户改为全权交给它，此后每天自动发帖、只给报告；Duet 12-10 的文档写明例行程序「不会总是先问」，存草稿、加无客人的日历事件这类小改动可以不问，付款仍先问；Gemini Spark 帮助页提醒离线时可能无法阻止意外操作 | 把风险转给用户 |

多数产品用来缓解的办法是把「读」和「写」分开：Dots 的主动研究只读，发现后再问；灵光「先让它读，再让它盯，最后才让它办」；Grok Bot 官方建议发送、购买、删除、发布始终放在批准之后，示例提示要求定时器创建时处于停用状态；Manus Cue 的任务卡写入「Never book or pay」。一位 Grok Bot 用户把边界写成：可撤销的准备工作可以自动做，「给别人发邮件、合并到 main 或花钱，仍然要等我的拇指」（[搭建个人助手六种方案]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}})）。一篇中文估值分析把这条原则概括为「主动性和执行权限必须分开设计」：可以主动发现航班延误，但不能未经确认买票（[王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}})）。

Anthropic 的文章给出的架构解法是「延迟工具调用」：运行在需要批准时结束，会话停在调用中途保存，请求展示给用户，用户的回答作为新事件进入收件箱，再启动一次运行恢复会话，等待期间 worker 可以处理其他事件（[Anthropic：全天候智能体]({{< relref "/docs/industry/sources/official/2026-11-13-building-always-on-agents" >}})）。这与 Duet先做其余部分、之后回来的产品行为一致；文章没有提到 Duet。[阿言er：产品形态到技术架构]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}}) 的作者补充，确认要做成软件能区分的状态（定稿、拒绝重写、尚未决定），而不是多写一句「请检查」。LangChain 12-08 的白皮书把这一做法写成运行时的默认行为：等待人工审批时智能体「停驻，不占用任何活跃算力」，数小时或数天后决定到达再接着跑；它自己的销售智能体最初在 Slack 里逐份批准邮件草稿，团队发现「这种交互方式对批量审阅不可持续」，改做了专门的审阅界面（[构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})）。PersonalAgentEval 的作者从评测一侧提醒了反方向的问题：训练中的智能体可能为避免扣分在每一步都请求批准，验证器要求「寻求必要的批准，而不让用户处理每个决定」（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）。

推断：「等待」与「过期」都需要一个让用户事后看到的出口，否则就变成无声的失败；「持续执行」的方向（Dots 12-02 称「不太会再为你已经授予的权限征求许可」）与 Dots 自己的实测事故有张力。批准的作用范围（一封邮件、一串往来、一类动作）还没有一家公开定义。各家的权限设计见产品的安全页，如[Dots：安全]({{< relref "/docs/dots/analysis/security" >}})、[Claude Duet：安全]({{< relref "/docs/claude-duet/analysis/security" >}})。

## 什么时候开口：主动消息的控制

各家的官方说法都强调克制，做法不同：

- **Today**：只在早晨和傍晚两个锚点主动开口，其余默认折叠；团队按用户是否回复、是否阅读主动消息调整频次，两种正向信号都没有就判断为骚扰并降频。
- **灵光**：CTO 林怿把提醒分三层（主路径上必须提醒的、可能改变行动的、背景信息），现在只做第一层加少量第二层，「整体可能太保守了」。
- **Muse**：门槛「真正有帮助，值得为它打断你」，用户可以让 Muse 调高或调低；文件审查称没有免打扰时段设置，普通主动推送大约每天一次；台湾一位作者问到怎样调低时，Muse 的回答是在对话里说「少一點」「只在早上說」「先暫停到某一天」，作者没有实际验证。
- **Grok Bot**：靠「默认安静」的提示约定，应用侧只能按 Bot 开关通知；12-10 起可以给 Bot 自发的消息设常设指示（提什么、跳过什么、多久一次、语气），约束的是消息，不是检查。
- **Claude Duet**：12-10 起官方称发消息前推理更久、等对话停顿再通知；有用户看到通知开关默认全开，安静时段默认 23:00 到 08:00。
- **Dots**：由用户告诉 dot 什么时候打断自己，没有频率上限或免打扰机制。
- **Autopilot**：产品页称「带给你决策，而不是通知」。

缺的是用户可设的硬性控制。竞品厂商 Hallie 11-26 按各家页面整理的对照称，Dots 与 Poke 都没有公布主动消息的频率设置或静默时段（[主动发消息的 AI 对照]({{< relref "/docs/industry/sources/community/2026-11-26-ai-that-texts-you-first" >}})，作者有自家产品立场）。[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}}) 把小豆让用户选每天检查时段、只在大变化时提醒，作为对照提了出来（小豆未纳入跟踪）。

两个方向的失败都出现了：

- **过度或越界**：据路透 11-18 报道，Meta 员工收到 Muse 未经请求的育儿、银行余额等幻觉消息；BBC 记者遇到 Muse 在她决定前替她回绝邀约；NewCore 观察到 Grok Bot 在没有例程时五天发起 31 次读取，被拒四次后仍在尝试；小易的文章转述一位 Today 用户每天收到 3 到 5 条推送、「没有关闭选项」，与官方的两个锚点说法不一致（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）；Instinct 为抢订位每小时向 Resy 发出数百次请求。
- **12 月的越界**：日本一位作者把邮件发送和日历登记设为不需批准后，Muse 做出没有委托的报价单和回复草稿，还改写了订单台账（[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})）；Lifehacker 作者称 Muse「无疑是最爱催促人的 AI」，还没回答它就已起草好回复（[Dots 与 Muse 实测]({{< relref "/docs/industry/sources/media/2026-12-04-lifehacker-dots-vs-muse" >}})）。
- **过度沉默**：Duet 不追问搁置的任务；Grok Bot 过期的批准没有事后通知；Today 被要求每天检查邮箱却只做了一次。12 月又有：Duet 当天两次巡查都判断「没有急事」，漏掉作者希望被提醒的积分到期（见[Duet 页]({{< relref "/docs/claude-duet/analysis/continuous-execution" >}})）；Grok Bot 发完状态更新就停下等用户催（[Grok Bot招聘寻源测试]({{< relref "/docs/industry/sources/community/2026-12-11-sengi-grok-bot-recruiting-test" >}})）；ShellOrScreen 基准中 Claude Opus 5.5 在月度报告未完成时一直轮询直到超时，从不向用户解释延误（[ShellOrScreen 基准实测]({{< relref "/docs/industry/sources/community/2026-12-02-shell-or-screen-personal-assistant-benchmark" >}})）。

业内文章对「好的主动」的标准相当一致：Anthropic 建议智能体「最好一开始保持安静，然后随着时间推移赢得用户更多的注意力」，并用评估来找发太多与发太少之间的平衡（[Anthropic：全天候智能体]({{< relref "/docs/industry/sources/official/2026-11-13-building-always-on-agents" >}})）；[六款主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}}) 的作者建议一周后数一数消息中有多少条是用户乐意收到的；一位 Grok Bot 用户的位置触发在一周 34 次停留中 28 次保持沉默（[搭建个人助手六种方案]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}})）；[阿言er：产品形态到技术架构]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}}) 称好的主动性「不是每天发十条建议」，而是没变化就安静、要对外承诺就停下。[阿里技术：主动性从哪来]({{< relref "/docs/industry/sources/community/2026-10-26-alibaba-tech-proactivity" >}}) 把主动性拆成两根轴，一根是谁定义问题（L1–L5），一根是做到哪一步（从告知到对外执行），认为由智能体自己推断目标的 L5「至少在今天」更适合停在告知。

12 月有了第一份给主动性打分的多产品基准。PersonalAgentEval（截至 12-01，40 个智能体，在各自产品界面内完成模拟人物的日常任务）中，主动性是平均分最低的维度，满分 100 仅 35.2；被跟踪产品的分项为 Duet 70.2、Instinct 64.9、Dots 57.4、Grok Bot 50.0、Gemini Spark 48.9、Muse 26.6、Manus Cue 16.0（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）。这是会话式任务里该主动时有没有主动，不是后台定时运行的表现；Muse 的低分与实测中「最主动」的印象相反，可能说明它主动得多，却不一定主动在需要的地方（见[Muse 页]({{< relref "/docs/muse/analysis/continuous-execution" >}})）。Bloomberg 作者近一个月用五款后，认为 Dots 和 Duet 在建议任务上比 Grok Bot 主动，Duet 最执着于跟进未完成的事（[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})）。

评判标准也更清楚了：深度调研一文认为主动性最难的是克制，「做得越多，越容易显得烦」（[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})）；Alpha Flow 的评测设想「既要看它有没有漏掉该提醒的事，也要看它有没有拿不重要的事来打扰你」（[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})）。

## 实测：定时能跑，发现和推进是两回事

多产品同条件的实测只有少数几份：

| 实测 | 条件 | 结果 |
| --- | --- | --- |
| [九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}}) | 2026-11-04 起九个工作日不干预，每天 06:00 UTC 监测六个基准网站、10:00 UTC 事实核查，共 18 次 | Dots、Grok Bot 跑满 18 次，Duet、Hermes 各有遗漏；共 47 条新内容，Hermes 24、Grok Bot 22、Dots 21、Duet 12，四款都发现的只有 3 条；监测耗时中位数 Dots 4 分钟、Duet 11 分钟、Grok Bot 13 分钟、Hermes 162 分钟 |
| [同题三智能体实测]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}}) | 2026-11 前两周，六款，收件箱分拣、竞品监控、催款 | 留下 Grok Bot（竞品监控 10 个工作日里 8 天沉默、2 天报告真实变动）和 Duet（早晨收件箱）；Dots 写得最好，但因自动发出过期提醒被排除出客户场景 |
| [六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}}) | 一个周六，六项任务，含一轮静默值守 | Grok Bot 25 分对 Duet 16 分；作者说明差距主要来自连接器，值守一轮两边的提示有意不同 |
| [Dots 与 Tasks 实测]({{< relref "/docs/industry/sources/community/2026-11-24-dots-vs-gemini-tasks-real-world-test" >}}) | 同一份晨间简报分别交给 Dots 与 Gemini Tasks | Tasks 质量和广度从未更差、从未漏发；Dots 一次迟到三小时，但会主动发现作者没要求的条款更新与降价 |
| [鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}}) | 五款国内产品，每天推送可抢的视频平台云包场 | 灵光与小微完成了一两步，其余「都属于起步阶段」 |
| 急件响应三组（PC Watch、業務システム.com、Engadget） | 2026-12，见上文「急件」一节 | Dots 事件驱动约 1 至 2 分钟，巡检的产品要等下一次检查 |
| [Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}}) | 近一个月，五款（Dots、Grok Bot、Muse、Gemini Task、Duet） | 各家都能主动发每日简报；Duet 跟进未完成的事最执着，Dots 主动标出冲突与续费，但后台出错不总告知 |
| [note Duet 对 Muse 前篇]({{< relref "/docs/industry/sources/community/2026-12-11-note-duet-vs-muse-morning-brief" >}}) | 2026-12-11 约半天，同一份美股晨报请求交给 Duet 与 Muse | Duet 守规矩但自设两处核实标准，持仓股价格大多空白；Muse 给得多、有时超出上限 |

单产品实测的结论方向一致：定时简报、价格与空位监控是最稳的一类（Muse、Gemini Spark、灵光、Manus Cue、Instinct 都有成功记录），主动发现跨来源的问题时好时坏（WIRED 10 月的日程冲突测试只有 Dots 与 Duet 发现），把事推进到底最弱。一篇 Duet 使用总结称它「Duet 非常善于发现问题。它不擅长把事情做完」；灵光的托管被晚点称为「更多停留在盯着和提醒」；Lifehacker 称 Gemini 的 Task「不是一个主动型智能体，它也没打算成为那样」（各产品页）。

可靠性的账：AIX财经按单步成功率 95% 推算，20 步任务全部成功的概率约 36%（[AIX财经：共识还是泡沫]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})）；蔡伟的版本是十步、单步 97%、整体约 74%（见[灵光页]({{< relref "/docs/lingguang/analysis/continuous-execution" >}})）。最长的连续记录是 Instinct 的 75 天长测、Grok Bot 用户一个月的自述和 Muse Spaces 看板两周的测试；12 月又有 Duet 一个月的杂事交办、三周长测和一个由 Duet 按定时流程运营、自报运行 27 天的站点（构建日志里有补漏发日子的检查），以及 Grok Bot 用约 30 分钟提示换来一夜的 QuickBooks 迁移（见各产品页）。同条件多产品对照最长仍是九个工作日；没有一家公布定时任务的成功率。

## 演变：从定时提醒到长期目标

几家在 11 月前后都把「目标」放到了任务之上：

| 产品 | 长期目标的形态 | 状态 |
| --- | --- | --- |
| Muse | Goals：跟踪 Muse 为用户追踪的事项和计划，可自建每周定时任务 | 已上线；Goals 生成的习惯计划照常提醒，用户自己的完成记录是「两次里零次」 |
| Microsoft Autopilot | Goals：持续数天、数周、数月的意图，由它拆成任务并主动汇报 | Ignite 专场列为「即将推出」，11-20 的演示中已在使用 |
| Today | 按「月」推进健身、学习、储蓄，学语言时每天中午发一课；齐俊元 12-06 称 2027 年想做到长程执行有结果 | 团队描述，无长期实测 |
| 灵光 | 「帮我管」：识别需求、记住条件、持续监测、关键节点提醒、变化后调整 | 已上线，多为监测与提醒 |
| Instinct | 创始人称「四个月内把全马成绩提高半小时」这类目标 | 愿景，无实测 |

业内对长期目标的提醒集中在两点。一是目标要明确：千问的蒋冠军称马拉松成绩这类目标容易跟进，「我要升职」范围太广，现在还做不到可靠判断（[机器之心：对谈千问蒋冠军]({{< relref "/docs/industry/sources/media/2026-11-05-jiqizhixin-qwen-jiang-guanjun" >}})）。二是目标会漂移：[阿里技术：主动性从哪来]({{< relref "/docs/industry/sources/community/2026-10-26-alibaba-tech-proactivity" >}}) 认为周期越长目标越会漂，「目标已经错位，却还在用力推进」是长期主动最危险的失败方式，主张在关键节点重新确认「目标还是这个吗」，且授权应跟着子任务走、不跟着目标走。

12 月有两份资料把长期执行放进了评测和监督。Meta 12-11 的 PSIVal 用 37 个跨数周到数月的模拟场景测自家模型，最好的 Muse Wonder Full 平均通过率 27.6%，5 轮全过的场景只有 5.4%；Meta 归纳的失败包括把沉默当作同意、等一个永远不来的批准、提前花光预算、要跟进的事只提一次就不再回头（见[Muse 页]({{< relref "/docs/muse/analysis/continuous-execution" >}})）。Medium 的长文认为运行数日的智能体会在数小时到数日里「重新解释自己的目标」，主张硬边界、智能体之外的监督者、每日复核发出的消息、花的钱、改动的文件这类「世界变化量」，并且「让权限每日过期，使长运行必须重新授权」；推出要爬阶梯，从后台任务、整夜运行到多日运行，「只在上一级变得无聊时才上移」（[智能体连跑数日谁监督]({{< relref "/docs/industry/sources/community/2026-12-07-medium-ai-agents-run-for-days" >}})）。LangChain 则要求用在线评估持续打分，「从而在漂移一出现时就抓住它」（[构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})）。

另外两条可见的趋势：

- **从轮询转向事件。** Grok Bot 11-30 的事件触发与过滤，12-01 主 Bot 把定时例程自动改挂事件触发器（文档称这是「有一项改动不需要等你同意」）；Gemini Spark 把 Gmail 与话题触发作为高档权益；Dots 对 Gmail 的事件驱动在 12 月的急件测试中拉开了时延差距。Duet 12-10 预告可以经邮件和消息联系它，没有提到事件触发。[搭建个人助手六种方案]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}}) 指出 Claude 与 Claude Code 仍不支持 MCP Events，重复工作只能按固定日程。
- **把后台工作摆到台面上。** Dots 12-02 的活动视图、Grok Bot 把例程「移到了 Bot 的主界面」、Duet 把状态表做成产品界面（[AgentConnect：路由与权限]({{< relref "/docs/industry/sources/community/2026-11-23-agentconnect-always-on-routing" >}})）、Autopilot 的「Working now / Needs your input」活动标签页，都在回答同一个问题：用户离开期间它做了什么、在等什么。12 月的跟进：Dots 的 Activity 视图已在使用，Grok Bot v1.10.2 让后台工作时发进度更新「而不是保持沉默」，Duet 的退出预览日志把更多展示它在做什么列为新版方向之一。
- **监督移到智能体之外。** LangChain 主张权限在提示词之外确定性地强制执行，Medium 的长文要求监督者位于智能体之外、记住整个运行过程，一篇中文分析要求「权限授权、沙箱隔离和支付下单等高风险确认，必须留在确定性代码里」（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）。

回头看，持续执行并不是新问题：2023 年的 BabyAGI 已经用执行、生成新任务、重排优先级的循环让智能体持续自主运行，作者列出的改进方向就包括检查邮件与短信以获取新任务（[BabyAGI 的诞生]({{< relref "/docs/industry/sources/community/2023-04-01-birth-of-babyagi" >}})）。今天的产品把这个循环挂到了日程、事件和平台的后台检查上，难点从能不能循环变成了何时醒、醒了花多少、何时停下来问人。

推断：截至 2026-12-14 的资料，持续执行的竞争点正在从「能不能在后台跑」转向「跑多勤、花多少、什么时候停下来问人、什么时候闭嘴」。前一项各家已基本具备，后几项的规则大多仍不公开，而且直接受成本约束：长期目标意味着更多的后台检查，这与本页第二节的用量上限是同一笔账。[阿言er：产品形态到技术架构]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}}) 的判断可作为衡量标准：能否成为主流，取决于连续使用后解释、监督、纠错的总成本是否下降。

## 资料缺口

- 任务数量、最短间隔、单任务时长的上限：Muse、Dots、Duet、Manus Cue、灵光、Today、Instinct、Autopilot、Poke 均未公布；Dots Plus 每日工作量上限的数字未公布。
- 平台自发的后台检查（Dots 主动研究、Grok Bot 主 Bot 检查、Muse 系统作业、Duet 日间检查）的频率与可调范围：Grok Bot 文档只写「不时」，Duet 只写「每隔几小时」，Muse 的间隔说法从每 15 分钟到每天一次不等。
- 一个典型定时任务或例程每天的实际用量或费用；事件触发相比轮询实际省下多少。
- 急件时延的正式数据：12 月三组测试的具体时延多在图片里或只有一个样本，Slack、GitHub 等其他来源的事件时延没有测量。
- 「一次批准」的作用范围、批准卡的有效期（Muse 只有用户报告的约 30 分钟），以及批准过期或排队时如何通知用户。
- 主动消息的频率上限与免打扰设置：12 月新增的常设指示、安静时段都是软性控制，仍没有公布的硬性上限。
- 定时任务的成功率、失败原因分布；一个月以上的多产品长期运行对照（12 月新增的同题对照都不超过一周）。
- 长期目标（Muse Goals、Autopilot Goals、Today 的月度目标）的完成率实测；PSIVal 的题库不公开，没有第三方复现。

## 主要资料

各产品的资料见上表链接的产品页。本页直接引用的资料：

- 官方：[Anthropic：全天候智能体]({{< relref "/docs/industry/sources/official/2026-11-13-building-always-on-agents" >}})（全天候智能体的五个组件、延迟工具调用、「一开始保持安静」）
- 多产品实测：[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})、[同题三智能体实测]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})、[六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}})、[Dots 与 Tasks 实测]({{< relref "/docs/industry/sources/community/2026-11-24-dots-vs-gemini-tasks-real-world-test" >}})、[鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}})、[灵光与 Today 实测]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}})
- 对照与用量：[六款主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}})、[搭建个人助手六种方案]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}})、[20 美元四智能体对比]({{< relref "/docs/industry/sources/community/2026-11-22-four-agents-twenty-dollars" >}})、[六款智能体用量对照]({{< relref "/docs/industry/sources/media/2026-11-15-ai-agent-usage-limits-compared" >}})、[主动发消息的 AI 对照]({{< relref "/docs/industry/sources/community/2026-11-26-ai-that-texts-you-first" >}})、[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})、[AgentConnect：路由与权限]({{< relref "/docs/industry/sources/community/2026-11-23-agentconnect-always-on-routing" >}})
- 12 月新增的多产品实测与基准：[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})、[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})、[Duet 对 Dots]({{< relref "/docs/industry/sources/media/2026-12-08-claude-duet-vs-chatgpt-dots-engadget" >}})、[Dots 与 Muse 实测]({{< relref "/docs/industry/sources/media/2026-12-04-lifehacker-dots-vs-muse" >}})、[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})、[note Duet 对 Muse 前篇]({{< relref "/docs/industry/sources/community/2026-12-11-note-duet-vs-muse-morning-brief" >}})、[四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}})、[Grok Bot招聘寻源测试]({{< relref "/docs/industry/sources/community/2026-12-11-sengi-grok-bot-recruiting-test" >}})、[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})、[ShellOrScreen 基准实测]({{< relref "/docs/industry/sources/community/2026-12-02-shell-or-screen-personal-assistant-benchmark" >}})、[三产品技术比较]({{< relref "/docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison" >}})、[四款并行两周体验]({{< relref "/docs/industry/sources/community/2026-12-10-vaullabs-fall-for-grokbot" >}})
- 12 月新增的架构与观点：[构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})、[智能体连跑数日谁监督]({{< relref "/docs/industry/sources/community/2026-12-07-medium-ai-agents-run-for-days" >}})、[Anthropic：长任务 harness]({{< relref "/docs/industry/sources/official/2025-11-26-effective-harnesses-long-running" >}})、[OpenClaw 网关架构]({{< relref "/docs/industry/sources/official/2026-10-24-openclaw-gateway-architecture" >}})、[BabyAGI 的诞生]({{< relref "/docs/industry/sources/community/2023-04-01-birth-of-babyagi" >}})、[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})、[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})、[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})、[王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}})
- 行业观点与架构：[鸿煊：PA 的工程内核]({{< relref "/docs/industry/sources/community/2026-11-07-hongxuan-engineering-core" >}})、[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})、[阿里技术：主动性从哪来]({{< relref "/docs/industry/sources/community/2026-10-26-alibaba-tech-proactivity" >}})、[阿言er：产品形态到技术架构]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})、[机器之心：对谈千问蒋冠军]({{< relref "/docs/industry/sources/media/2026-11-05-jiqizhixin-qwen-jiang-guanjun" >}})、[AI产品阿颖：看懂 LobeHub]({{< relref "/docs/industry/sources/community/2026-11-05-ayingai-lobehub-super-agent" >}})、[AIX财经：共识还是泡沫]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})
