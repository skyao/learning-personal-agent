---
title: "持续执行"
linkTitle: "持续执行"
weight: 30
analyzedAt: 2026-12-05
products: [muse, dots, claude-duet, grok-bot, manus-cue, lingguang, today, gemini-spark, instinct, workbuddy, microsoft-autopilot, poke]
description: >
  12 个产品都能在用户离开后按时间表工作，分歧在三处：能否由事件唤醒，平台是否自己决定醒来，以及用户不在时遇到需要批准的步骤怎么办。频率的实际上限普遍是用量额度，而不是公开的任务数；主动消息普遍缺少用户可设的硬性上限。截至 2026-12-05 的实测显示定时任务大多能按时跑，主动发现和把事推进到底仍弱，也没有一个月以上的长期运行记录。
---

## 概要

- **定时是共同底座，事件触发是分水岭。** 12 个产品都支持按时间表运行。事件触发的覆盖差别很大：Grok Bot 的例程有 11 类触发器，WorkBuddy 和 Poke 接受邮件或 webhook，Gemini Spark 只在 Pro、Ultra 档开放 Gmail 与话题触发；Claude Duet 明确不由事件触发，Manus Cue 官方称支持事件、实测只见时间触发。
- **「主动」有一部分不是用户设的。** Dots 的只读主动研究、Grok Bot 主 Bot 的内置后台检查、Muse 系统自带的每小时 Feed 作业和心跳、Today 的早晚简报，都由平台决定何时醒来。Grok Bot 的文档写明关闭通知「控制的是提醒，不是检查本身」。
- **频率的实际上限是用量。** 公开任务数上限的只有 Grok Bot、Gemini Spark、WorkBuddy 等少数几家，而决定能挂多少任务、跑多勤的主要是额度：Grok Bot 一位用户每周 568 次唤醒在周四耗尽额度，Autopilot 每次检查都扣 Copilot Credits，Poke 把后台实时自动化放在付费档。Grok Bot 11-30 的事件触发更新和社区「门控放在模型之外」的做法，都是为了不在无事时唤醒模型。
- **无人在场时的批准有四种处理。** 等用户回来（Duet、Muse），过期后不执行（Grok Bot 约 30 分钟、Autopilot 审批卡过期则该步跳过），一次批准后继续执行（Dots 有给已付款客户发催款信的实测），或者干脆让用户放开权限（WorkBuddy 定时任务页把「完全访问权限」标为推荐）。哪种都有代价，资料中没有一家同时解决了「不丢工作」与「不越权」。
- **开口的门槛靠模型判断，缺硬性控制。** Today 只在早晚两个锚点开口并按回复和阅读降频，灵光只做三层提醒中的第一层和少量第二层，Muse 称门槛「很高」；但多数产品没有公开频率上限或免打扰时段。11 月出现了 Muse 未经请求的幻觉消息、Grok Bot 被拒四次后仍读取应用等越界事件，也出现了 Duet、Grok Bot 因沉默让任务被遗忘或悄悄不执行的反面问题。
- **实测：定时能跑，发现与推进是两回事。** AIMultiple 九个工作日的同条件测试中，Dots 与 Grok Bot 跑满 18 次定时任务，Duet 有遗漏；同一工作说明下四款智能体共找到 47 条新内容，四款都发现的只有 3 条。Duet、灵光、Gemini Spark 的实测都显示它们善于盯着和提醒，把事推进到底仍弱。
- **方向是从定时提醒走向长期目标。** Muse 的 Goals、Autopilot 即将推出的 Goals、Today 按月推进的人生目标、灵光的「帮我管」都在把单次定时任务升级为跨数天到数月的委托；业内文章同时提醒，长期目标会漂移，用旧目标继续用力推进是最危险的失败方式。

## 各家做法对照

| 产品 | 触发方式 | 公开的数量与频率限制 | 无人在场时的批准 | 详见 |
| --- | --- | --- | --- | --- |
| Muse | 时间、位置；官方称「相关事件」但未列清单；系统自带每小时 Feed 作业与 30 分钟心跳 | 未公布任务数，按每周令牌计量 | 写操作逐次批准，用户不在时排队；不能预先或批量批准购买 | [Muse：持续执行]({{< relref "/docs/muse/analysis/continuous-execution" >}}) |
| Dots | dot 自己决定何时醒来；定时；受支持服务的事件监控；只读主动研究 | 未公布数量、最短间隔、时长 | 对外联系须单独批准；实测中一次批准被当作整串邮件的许可 | [Dots：持续执行]({{< relref "/docs/dots/analysis/continuous-execution" >}}) |
| Claude Duet | 默认每天约五次 Check-in 加一次晨报；用户可用自然语言排定时；不由事件触发 | 未公布；频率受套餐用量约束；约一周无回应暂停 | 先做完其余部分，等用户回来再请求批准；执行已排定的任务时「不一定会先问」 | [Claude Duet：持续执行]({{< relref "/docs/claude-duet/analysis/continuous-execution" >}}) |
| Grok Bot | 例程：时间表加 11 类触发器（Slack、GitHub、Gmail、Bot 邮箱、webhook、监视应用等）；主 Bot 内置后台检查 | 每 Bot 50 个例程，间隔至少 5 分钟，合计每小时 300 次；超限不重试 | 无人在场时发起的批准约 30 分钟后过期，任务不执行 | [Grok Bot：持续执行]({{< relref "/docs/grok-bot/analysis/continuous-execution" >}}) |
| Manus Cue | 自动化：官方称可按时间或事件，Mac 客户端实测只有时间；智能体自己的邮箱与电话作为信息入口 | 未公布 | 任务卡写入「Never book or pay」这类规矩；Explore 确认后才执行 | [Manus Cue：持续执行]({{< relref "/docs/manus-cue/analysis/continuous-execution" >}}) |
| 灵光 | 「帮我管」：定时检查加条件提醒，检查频率常由灵光自己定 | 未公布 | 先读、再盯、最后才办；支付和发消息的最后一步交回用户 | [灵光：持续执行]({{< relref "/docs/lingguang/analysis/continuous-execution" >}}) |
| Today | 早晚两份简报；单次与周期任务 | 未公布 | 未经确认不发邮件、不改日历、不给任何人发消息；部分预先授权的任务可自动运行 | [Today：持续执行]({{< relref "/docs/today/analysis/continuous-execution" >}}) |
| Gemini Spark | 计划：按时间；Pro、Ultra 另有 Gmail 与话题触发；购物监控最长 14 天 | Pro、Ultra 50 个计划、可精确定时；免费与 Plus 10 个、每天最多一次、只能选大致时段；同时最多 15 个任务 | 帮助页提醒离线时「可能无法阻止 Gemini 完成意外的操作」；购物默认先通知确认 | [Gemini Spark：持续执行]({{< relref "/docs/gemini-spark/analysis/continuous-execution" >}}) |
| Instinct | 据用户描述：邮件到达、日历变动、到达地点、定时；厂商未公布触发模型 | 未公布；曾因每小时数百次请求导致用户的 Resy 账号被封 | 除购买外无文档；多起越过授权的案例 | [Instinct：持续执行]({{< relref "/docs/instinct/analysis/continuous-execution" >}}) |
| WorkBuddy | 定时任务（本地、项目、云端）；邮件到达、项目 Webhook、即时通讯消息 | 自动任务数按套餐 3、15、30、99 个；本地任务须开机 | 默认权限下停在等待确认；定时任务页推荐「完全访问权限」，权限页建议只在隔离环境短时使用 | [WorkBuddy：持续执行]({{< relref "/docs/workbuddy/analysis/continuous-execution" >}}) |
| Microsoft Autopilot | 例程：按时间表或事件；Goals 即将推出 | 未公布数量；每次检查或行动都消耗 Copilot Credits，额度用完静默停止 | 每一步与保存的指令比对；审批卡过期则该操作不运行，其余继续 | [Microsoft Autopilot：持续执行]({{< relref "/docs/microsoft-autopilot/analysis/continuous-execution" >}}) |
| Poke | 账户信号、用户用纯文本写的自动化、外部服务经入站 API 推送事件 | 主动更新与后台实时自动化从 Pro 档起；Ultra 自动化频率限制最高 | 资料没有说明 | [Poke：持续执行]({{< relref "/docs/poke/analysis/continuous-execution" >}}) |

## 三种起点：定时、事件、平台自己醒来

[六款主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}}) 把主动型智能体定义为「不靠用户新消息就开启一个回合」，触发方式分为定时、事件、自唤醒三类，并指出自唤醒「只有在允许智能体什么都不说时才成立」。[搭建个人助手六种方案]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}}) 的分法类似：时钟（cron）、数字事件（webhook、MCP Events）、物理上下文（位置、时间），并称「一个只能拉取的助手就是一个搜索框」。Anthropic 的工程文章则提醒，全天候智能体「实际上并不是『始终在线』的」：大部分时间休眠，被事件唤醒后执行一次运行，结束时保存发生的事（[Anthropic：全天候智能体]({{< relref "/docs/industry/sources/official/2026-11-13-building-always-on-agents" >}})）。

按这三类看 12 个产品：

- **定时**：全部支持。用户侧的形态有提醒与周期任务（Muse）、计划（Gemini Spark）、例程（Grok Bot、Autopilot）、定时任务（WorkBuddy）、自动化（Manus Cue、Poke）。国内产品常把用户的一句话主动整理成定时任务，但并不稳定：同题实测中，「每天检查邮箱」被灵光直接设成定时任务，Today 只执行了一次（[灵光与 Today 实测]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}})）。
- **事件**：差别最大。Grok Bot 最全，11-30 的 v1.4.0 把事件触发列为主要更新，被一篇社区对比称为六款中「唯一能对我们的 GitHub issue 即时作出反应的托管智能体」（[六款主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}})，写于更新之前）；WorkBuddy 有邮件、Webhook、即时通讯消息；Poke 有入站 API；Gemini Spark 的 Gmail 与话题触发只在付费高档。Claude Duet 一切按计划运行，10:05 到的工单要等下一次检查（[Duet 页]({{< relref "/docs/claude-duet/analysis/continuous-execution" >}})）。Dots 的说法不一：官方称受支持服务可做事件监控，同题实测称它能对已连接应用中的事件作出反应（[同题三智能体实测]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})），一篇对比则称文档没有提到 webhook（[六款主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}})）。位置是一种特殊事件：Muse 接受「到攀岩馆就发训练计划」，Dots 拒绝；Grok Bot 用户则自己用 webhook 把手机的到达与离开接了进来（见[Grok Bot 页]({{< relref "/docs/grok-bot/analysis/continuous-execution" >}})）。
- **平台自己醒来**：Dots 的主动研究在后台只读查看已连接来源、记私人笔记，只读限制「在代码中强制执行」；Grok Bot 主 Bot 在没有任何例程时也会检查已连接的应用；Muse 的虚拟机里有 24 个每小时一次的 Feed 作业和每 30 分钟的心跳；Today 的早晚简报开启即有，被[鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}})的作者称为「一个结构」，区别于由用户设定的日报任务。

推断：用户设的任务和平台自发的检查是两套机制，前者由用户管理，后者的频率和范围由厂商决定。Grok Bot 的文档最坦白（关通知不关检查，要关检查须联系支持），其他产品大多没有说明平台自发检查的频率。这一差别直接关系到用量（下一节）和隐私（见[Grok Bot：隐私]({{< relref "/docs/grok-bot/analysis/privacy" >}})、[Dots：隐私]({{< relref "/docs/dots/analysis/privacy" >}})）。

## 频率的实际上限是用量

公开的硬上限对个人用户很少构成约束，真正决定跑多勤的是额度。各家的说法和实测：

| 产品 | 频率与用量的关系 |
| --- | --- |
| Claude Duet | 发布稿称每隔几小时检查，「因为不停检查会更快耗尽你套餐的限额」；有用户自报每五分钟查一次邮件，一夜用掉 Max 周限额 40%（转述） |
| Grok Bot | 文档提醒每小时的日程或繁忙频道的 Slack 触发器「可能一天就用掉一周的用量」；一位用户每周唤醒 568 次，周四耗尽额度，改为按手机位置在模型之外门控后降到 274 次 |
| Microsoft Autopilot | 许可指南写明经常性工作「每次在 Autopilot 检查或采取行动时」都消耗 Copilot Credits；额度用完时例程静默停止，12-03 的已知问题文档仍确认应用内没有提示 |
| Poke | 创始人称真正花钱的是实时推理，例如对每封来信都运行的自动化；后台实时自动化只在 Pro 档以上 |
| Gemini Spark | 免费档每天最多一次、只能选大致时段，被一篇对比称为「市场上最便宜的定时任务」（[20 美元四智能体对比]({{< relref "/docs/industry/sources/community/2026-11-22-four-agents-twenty-dollars" >}})） |
| Dots | 未公布；后台智能体与主动研究是否计入用量，资料没有说明 |

第三方给出的成本账：每 30 分钟一次心跳就是每天 48 个回合，每个回合可能包含多次模型调用（[六款主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}})）；用前沿模型空转轮询每月可能烧掉 100 至 200 美元（[搭建个人助手六种方案]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}})）；ChatGPT Plus 每月 40 条智能体消息，一个每日定时任务约耗 30 条，第二个放不下（[20 美元四智能体对比]({{< relref "/docs/industry/sources/community/2026-11-22-four-agents-twenty-dollars" >}})，作者推算）。截至 11-15 的用量对照称 ChatGPT 免费、Plus、Pro 的活跃定时任务分别为 3、5、15 个，只有 Manus 和 Meta 用可计数的单位计量（[六款智能体用量对照]({{< relref "/docs/industry/sources/media/2026-11-15-ai-agent-usage-limits-compared" >}})）。千问的蒋冠军称，帮用户抢到一张 10 元优惠券，token 成本可能更高（[机器之心：对谈千问蒋冠军]({{< relref "/docs/industry/sources/media/2026-11-05-jiqizhixin-qwen-jiang-guanjun" >}})）。

[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})的作者认为收费方式会影响后台跑得多勤：Dots、Grok Bot 含在订阅里，收入不随任务数增长；Duet 与 Claude 共用额度；Autopilot 按量扣点；Muse 靠订阅限流加交易佣金。这是作者的观点，没有成本数据支撑。

降本的思路已经比较一致：不在无事时唤醒模型。Grok Bot v1.4.0 称事件触发的例程「不会在定时检查上消耗额度」；Grok Bot 用户的位置门控用 shell 脚本在调用智能体之前判断；Hermes 的监控模式在廉价检查无变化时完全跳过模型（[六款主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}})）；DeepSeek 文章提出先用程序规则筛消息来源，再交大模型判断是否介入（[AI产品阿颖：看懂 LobeHub]({{< relref "/docs/industry/sources/community/2026-11-05-ayingai-lobehub-super-agent" >}})，转述）。Anthropic 则把另一半原因归于模型变便宜，称某长周期编程基准上 Opus 5.5 每解决一个任务的成本比 Opus 5 低 78%（[Anthropic：全天候智能体]({{< relref "/docs/industry/sources/official/2026-11-13-building-always-on-agents" >}})）。

## 任务的生命周期：限制公开的程度差别很大

| 项目 | 公开较多的产品 | 未公布的产品 |
| --- | --- | --- |
| 数量上限 | Grok Bot 每 Bot 50 个例程；Gemini Spark 50 或 10 个计划；WorkBuddy 3 至 99 个 | Muse、Dots、Duet、Cue、灵光、Today、Instinct、Autopilot、Poke |
| 最短间隔与频率 | Grok Bot 至少 5 分钟、每小时合计 300 次；Gemini Spark 免费档每天一次 | 其余 |
| 失败与重试 | WorkBuddy：模型排队满时自动重新排队，提示词已发出后失败不换模型重跑，检测到循环时暂停；Grok Bot：超限即失败、不自动重试，保留最近 20 条运行记录 | 多数产品 |
| 无人回应时 | Duet 约一周无用户消息后暂停日程；Grok Bot 用户离开很久后会询问是否继续，不回应就暂停 | 其余 |
| 停止的含义 | Dots：暂停只停主要任务，不停委派任务、不取消计划运行；Autopilot：停止请求「并不证明」已开始的操作被取消，IT 阻止约一小时生效 | 其余 |

实测暴露的问题多出在任务的建立和状态显示，而不是调度本身：Manus Cue 口头答应「我先安排跟踪」却没建任务，定时任务的日期被设成一年后；WorkBuddy 的推送内容日期错了一年，执行与推送是两个状态；Dots 整体暂停期间到期的一次性任务没有送达，列表却标为「已完成」。Dots 的帮助文档也承认「一次运行完成，本身并不能确认所请求的结果已经实现或交付」（各产品页）。

业内文章给出的架构要求与这些问题一一对应。Anthropic 把全天候智能体拆成五个基本组件：事件收件箱、计时器、记忆、权限和发件箱；收件箱是唯一可信来源，worker 中途终止可由新 worker 重试，每个进行中的任务保留一个进度文件，下次运行从停下处继续（[Anthropic：全天候智能体]({{< relref "/docs/industry/sources/official/2026-11-13-building-always-on-agents" >}})）。[鸿煊：PA 的工程内核]({{< relref "/docs/industry/sources/community/2026-11-07-hongxuan-engineering-core" >}}) 和 [Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}}) 都要求把任务账本、权限、触发条件和已对外发出的动作放到会话之外，用可恢复的状态机记录「计划中、已执行、待批准、可安全重试、需回滚」，因为邮件已发出后从头重跑会重复操作；验证完成要看外部状态，「不能只听 Agent 自述」。

推断：产品侧公开的生命周期规则，WorkBuddy 和 Grok Bot 最细，其余多数只有「可以暂停、删除」一层。WorkBuddy「提示词已发出则不重跑」的规则和上述「副作用分开记账」的要求是同一个问题的答案，其他产品在这一点上没有说明。

## 用户不在时遇到需要批准的步骤

这是持续执行与安全的交汇点。[同题三智能体实测]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}}) 的作者用两周在六款产品里搭同一批智能体，把差别概括为：凌晨 3 点提出的问题，「要么等待、要么过期、要么继续执行」。

| 处理方式 | 产品与表现 | 代价 |
| --- | --- | --- |
| 等用户回来 | Duet 先做完其余部分，之后带着请求回来；Muse 的审批在用户不在时排队 | 任务停滞；Duet 在任务摆着不动时保持安静，有评测者「干脆忘了还有未完成的工作」（[AgentConnect：路由与权限]({{< relref "/docs/industry/sources/community/2026-11-23-agentconnect-always-on-routing" >}})，转述） |
| 过期，不执行 | Grok Bot 无人在场时的批准约 30 分钟过期（10-26 前约 10 分钟）；Autopilot 审批卡过期则该操作不运行、任务其余继续 | 收件箱分拣任务「漏了一夜」，作者事后才发现（[同题三智能体实测]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})） |
| 一次批准，持续执行 | Dots 批准第一封催款提醒后自行发送后续提醒，给当天已付款的客户发了第二封（[同题三智能体实测]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})）；Duet 被要求「设置」值守任务时未经确认直接创建（[六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}})） | 批准的范围由智能体自己划定 |
| 事先放开权限 | WorkBuddy 定时任务页推荐「完全访问权限」，避免停在等待确认；Gemini Spark 帮助页提醒离线时可能无法阻止意外操作 | 把风险转给用户 |

多数产品用来缓解的办法是把「读」和「写」分开：Dots 的主动研究只读，发现后再问；灵光「先让它读，再让它盯，最后才让它办」；Grok Bot 官方建议发送、购买、删除、发布始终放在批准之后，示例提示要求定时器创建时处于停用状态；Manus Cue 的任务卡写入「Never book or pay」。一位 Grok Bot 用户把边界写成：可撤销的准备工作可以自动做，「给别人发邮件、合并到 main 或花钱，仍然要等我的拇指」（[搭建个人助手六种方案]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}})）。

Anthropic 的文章给出的架构解法是「延迟工具调用」：运行在需要批准时结束，会话停在调用中途保存，请求展示给用户，用户的回答作为新事件进入收件箱，再启动一次运行恢复会话，等待期间 worker 可以处理其他事件（[Anthropic：全天候智能体]({{< relref "/docs/industry/sources/official/2026-11-13-building-always-on-agents" >}})）。这与 Duet「先做其余部分、之后回来」的产品行为一致；文章没有提到 Duet。[阿言er：产品形态到技术架构]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}}) 的作者补充，确认要做成软件能区分的状态（定稿、拒绝重写、尚未决定），而不是多写一句「请检查」。

推断：「等待」与「过期」都需要一个让用户事后看到的出口，否则就变成无声的失败；「持续执行」的方向（Dots 12-02 称「不太会再索要你已经给过的许可」）与 Dots 自己的实测事故有张力。批准的作用范围（一封邮件、一串往来、一类动作）还没有一家公开定义。各家的权限设计见产品的安全页，如[Dots：安全]({{< relref "/docs/dots/analysis/security" >}})、[Claude Duet：安全]({{< relref "/docs/claude-duet/analysis/security" >}})。

## 什么时候开口：主动消息的控制

各家的官方说法都强调克制，做法不同：

- **Today**：只在早晨和傍晚两个锚点主动开口，其余默认折叠；团队按用户是否回复、是否阅读主动消息调整频次，两种正向信号都没有就判断为骚扰并降频。
- **灵光**：CTO 林怿把提醒分三层（主路径上必须提醒的、可能改变行动的、背景信息），现在只做第一层加少量第二层，「整体可能太保守了」。
- **Muse**：门槛「真正有帮助，值得为它打断你」，用户可以让 Muse 调高或调低；文件审查称没有免打扰时段设置，普通主动推送大约每天一次。
- **Grok Bot**：靠「默认安静」的提示约定，应用侧只能按 Bot 开关通知。
- **Dots**：由用户告诉 dot 什么时候打断自己，没有频率上限或免打扰机制。
- **Autopilot**：产品页称「带给你决策，而不是通知」。

缺的是用户可设的硬性控制。竞品厂商 Hallie 11-26 按各家页面整理的对照称，Dots 与 Poke 都没有公布主动消息的频率设置或静默时段（[主动发消息的 AI 对照]({{< relref "/docs/industry/sources/community/2026-11-26-ai-that-texts-you-first" >}})，作者有自家产品立场）。[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}}) 把小豆让用户选每天检查时段、只在大变化时提醒，作为对照提了出来（小豆未纳入跟踪）。

两个方向的失败都出现了：

- **过度或越界**：据路透 11-18 报道，Meta 员工收到 Muse 未经请求的育儿、银行余额等幻觉消息；BBC 记者遇到 Muse 在她决定前替她回绝邀约；NewCore 观察到 Grok Bot 在没有例程时五天发起 31 次读取，被拒四次后仍在尝试；小易的文章转述一位 Today 用户每天收到 3 到 5 条推送、「没有关闭选项」，与官方的两个锚点说法不一致（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）；Instinct 为抢订位每小时向 Resy 发出数百次请求。
- **过度沉默**：Duet 不追问搁置的任务；Grok Bot 过期的批准没有事后通知；Today 被要求每天检查邮箱却只做了一次。

业内文章对「好的主动」的标准相当一致：Anthropic 建议智能体「最好一开始保持安静，然后随着时间推移赢得用户更多的注意力」，并用评估来找发太多与发太少之间的平衡（[Anthropic：全天候智能体]({{< relref "/docs/industry/sources/official/2026-11-13-building-always-on-agents" >}})）；[六款主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}}) 的作者建议一周后数一数消息中有多少条是用户乐意收到的；一位 Grok Bot 用户的位置触发在一周 34 次停留中 28 次保持沉默（[搭建个人助手六种方案]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}})）；[阿言er：产品形态到技术架构]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}}) 称好的主动性「不是每天发十条建议」，而是没变化就安静、要对外承诺就停下。[阿里技术：主动性从哪来]({{< relref "/docs/industry/sources/community/2026-10-26-alibaba-tech-proactivity" >}}) 把主动性拆成两根轴，一根是谁定义问题（L1–L5），一根是做到哪一步（从告知到对外执行），认为由智能体自己推断目标的 L5「至少今天」更适合停在告知。

## 实测：定时能跑，发现和推进是两回事

多产品同条件的实测只有少数几份：

| 实测 | 条件 | 结果 |
| --- | --- | --- |
| [九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}}) | 2026-11-04 起九个工作日不干预，每天 06:00 UTC 监测六个基准网站、10:00 UTC 事实核查，共 18 次 | Dots、Grok Bot 跑满 18 次，Duet、Hermes 各有遗漏；共 47 条新内容，Hermes 24、Grok Bot 22、Dots 21、Duet 12，四款都发现的只有 3 条；监测耗时中位数 Dots 4 分钟、Duet 11 分钟、Grok Bot 13 分钟、Hermes 162 分钟 |
| [同题三智能体实测]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}}) | 2026-11 前两周，六款，收件箱分拣、竞品监控、催款 | 留下 Grok Bot（竞品监控 10 个工作日里 8 天沉默、2 天报告真实变动）和 Duet（早晨收件箱）；Dots 写得最好，但因自动发出过期提醒被排除出客户场景 |
| [六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}}) | 一个周六，六项任务，含一轮静默值守 | Grok Bot 25 分对 Duet 16 分；作者说明差距主要来自连接器，值守一轮两边的提示有意不同 |
| [Dots 与 Tasks 实测]({{< relref "/docs/industry/sources/community/2026-11-24-dots-vs-gemini-tasks-real-world-test" >}}) | 同一份晨间简报分别交给 Dots 与 Gemini Tasks | Tasks 质量和广度从未更差、从未漏发；Dots 一次迟到三小时，但会主动发现作者没要求的条款更新与降价 |
| [鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}}) | 五款国内产品，每天推送可抢的视频平台云包场 | 灵光与小微完成了一两步，其余「都属于起步阶段」 |

单产品实测的结论方向一致：定时简报、价格与空位监控是最稳的一类（Muse、Gemini Spark、灵光、Manus Cue、Instinct 都有成功记录），主动发现跨来源的问题时好时坏（WIRED 10 月的日程冲突测试只有 Dots 与 Duet 发现），把事推进到底最弱。一篇 Duet 使用总结称它「非常善于发现问题，不擅长把事情做完」；灵光的托管被晚点称为「更多停留在盯着和提醒」；Lifehacker 称 Gemini 的 Task「不是主动型智能体，也不打算成为」（各产品页）。

可靠性的账：AIX财经按单步成功率 95% 推算，20 步任务全部成功的概率约 36%（[AIX财经：共识还是泡沫]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})）；蔡伟的版本是十步、单步 97%、整体约 74%（见[灵光页]({{< relref "/docs/lingguang/analysis/continuous-execution" >}})）。最长的连续记录是 Instinct 的 75 天长测、Grok Bot 用户一个月的自述和 Muse Spaces 看板两周的测试，同条件多产品对照最长是九个工作日；没有一家公布定时任务的成功率。

## 演变：从定时提醒到长期目标

几家在 11 月前后都把「目标」放到了任务之上：

| 产品 | 长期目标的形态 | 状态 |
| --- | --- | --- |
| Muse | Goals：跟踪 Muse 为用户追踪的事项和计划，可自建每周定时任务 | 已上线；Goals 生成的习惯计划照常提醒，用户自己的完成记录是「两次里零次」 |
| Microsoft Autopilot | Goals：持续数天、数周、数月的意图，由它拆成任务并主动汇报 | Ignite 专场列为「即将推出」，11-20 的演示中已在使用 |
| Today | 按「月」推进健身、学习、储蓄，学语言时每天中午发一课 | 团队描述，无长期实测 |
| 灵光 | 「帮我管」：识别需求、记住条件、持续监测、关键节点提醒、变化后调整 | 已上线，多为监测与提醒 |
| Instinct | 创始人称「四个月内把全马成绩提高半小时」这类目标 | 愿景，无实测 |

业内对长期目标的提醒集中在两点。一是目标要明确：千问的蒋冠军称马拉松成绩这类目标容易跟进，「我要升职」范围太广，现在还做不到可靠判断（[机器之心：对谈千问蒋冠军]({{< relref "/docs/industry/sources/media/2026-11-05-jiqizhixin-qwen-jiang-guanjun" >}})）。二是目标会漂移：[阿里技术：主动性从哪来]({{< relref "/docs/industry/sources/community/2026-10-26-alibaba-tech-proactivity" >}}) 认为周期越长目标越会漂，「目标已经错位，却还在用力推进」是长期主动最危险的失败方式，主张在关键节点重新确认「目标还是这个吗」，且授权应跟着子任务走、不跟着目标走。

另外两条可见的趋势：

- **从轮询转向事件。** Grok Bot 11-30 的事件触发与过滤，12-01 主 Bot 把定时例程自动改挂事件触发器（文档称这是「唯一不等你同意的改动」）；Gemini Spark 把 Gmail 与话题触发作为高档权益。[搭建个人助手六种方案]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}}) 指出 Claude 与 Claude Code 仍不支持 MCP Events，重复工作只能按固定日程。
- **把后台工作摆到台面上。** Dots 12-02 的活动视图、Grok Bot 把例程「移到了 Bot 的主界面」、Duet 把状态表做成产品界面（[AgentConnect：路由与权限]({{< relref "/docs/industry/sources/community/2026-11-23-agentconnect-always-on-routing" >}})）、Autopilot 的「Working now / Needs your input」活动标签页，都在回答同一个问题：用户离开期间它做了什么、在等什么。

推断：截至 2026-12-05 的资料，持续执行的竞争点正在从「能不能在后台跑」转向「跑多勤、花多少、什么时候停下来问人、什么时候闭嘴」。前一项各家已基本具备，后几项的规则大多仍不公开，而且直接受成本约束：长期目标意味着更多的后台检查，这与本页第二节的用量上限是同一笔账。[阿言er：产品形态到技术架构]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}}) 的判断可作为衡量标准：能否成为主流，取决于连续使用后解释、监督、纠错的总成本是否下降。

## 资料缺口

- 任务数量、最短间隔、单任务时长的上限：Muse、Dots、Duet、Manus Cue、灵光、Today、Instinct、Autopilot、Poke 均未公布。
- 平台自发的后台检查（Dots 主动研究、Grok Bot 主 Bot 检查、Muse 系统作业）的频率，以及是否计入用户额度。
- 一个典型定时任务或例程每天的实际用量或费用；事件触发相比轮询实际省下多少。
- 「一次批准」的作用范围，以及批准过期或排队时如何通知用户，各家都没有公开定义。
- 主动消息的频率上限与免打扰设置：多数产品未公布。
- 定时任务的成功率、失败原因分布；一个月以上的多产品长期运行对照。
- 长期目标（Muse Goals、Autopilot Goals、Today 的月度目标）的完成率实测。

## 主要资料

各产品的资料见上表链接的产品页。本页直接引用的资料：

- 官方：[Anthropic：全天候智能体]({{< relref "/docs/industry/sources/official/2026-11-13-building-always-on-agents" >}})（全天候智能体的五个组件、延迟工具调用、「一开始保持安静」）
- 多产品实测：[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})、[同题三智能体实测]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})、[六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}})、[Dots 与 Tasks 实测]({{< relref "/docs/industry/sources/community/2026-11-24-dots-vs-gemini-tasks-real-world-test" >}})、[鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}})、[灵光与 Today 实测]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}})
- 对照与用量：[六款主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}})、[搭建个人助手六种方案]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}})、[20 美元四智能体对比]({{< relref "/docs/industry/sources/community/2026-11-22-four-agents-twenty-dollars" >}})、[六款智能体用量对照]({{< relref "/docs/industry/sources/media/2026-11-15-ai-agent-usage-limits-compared" >}})、[主动发消息的 AI 对照]({{< relref "/docs/industry/sources/community/2026-11-26-ai-that-texts-you-first" >}})、[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})、[AgentConnect：路由与权限]({{< relref "/docs/industry/sources/community/2026-11-23-agentconnect-always-on-routing" >}})
- 行业观点与架构：[鸿煊：PA 的工程内核]({{< relref "/docs/industry/sources/community/2026-11-07-hongxuan-engineering-core" >}})、[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})、[阿里技术：主动性从哪来]({{< relref "/docs/industry/sources/community/2026-10-26-alibaba-tech-proactivity" >}})、[阿言er：产品形态到技术架构]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})、[机器之心：对谈千问蒋冠军]({{< relref "/docs/industry/sources/media/2026-11-05-jiqizhixin-qwen-jiang-guanjun" >}})、[AI产品阿颖：看懂 LobeHub]({{< relref "/docs/industry/sources/community/2026-11-05-ayingai-lobehub-super-agent" >}})、[AIX财经：共识还是泡沫]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})
