---
title: "Gemini Spark：持续执行"
linkTitle: "持续执行"
weight: 30
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  Task（原 Spark）用任务、计划、技能拼出后台工作。11-17 免费开放后计划按档位分层：免费和 Plus 每天最多一次、只能选大致时段、最多 10 个；Pro 和 Ultra 可精确定时、按 Gmail 来信或话题触发、最多 50 个。购物、电话、短信也能在后台运行。2026-12-14 起四国的新 agent 不用建计划也会主动给早间概要和紧急提醒。实测中定时简报可靠，监测与跟进弱于 Dots 等产品。
---

## 概要

- 官方把持续执行拆成三块：任务是「做什么」，计划是「何时做」，技能是「如何做」。同一时刻最多 15 个任务运行。
- 计划按档位分层（截至 2026-11-28 的帮助页）：Pro、Ultra 有三种触发（按时间、Gmail 来信、话题事件），可在具体时间一天多次运行，最多 50 个活跃计划；免费和 Plus 每天最多运行一次，只能选夜间、白天或晚上这样的大致时段，最多 10 个。
- 11-17 新增的几类动作也是后台运行的：购物任务可以监控补货和降价，在预算内下单，期限最长 14 天；代打电话可以排到以后某个时间，商家没接会再试一次；短信渠道里 Gemini 会按时发进度消息。
- 官方明说计划不精确：运行时间是大致的，高流量时延迟，监控不适合变化很快的数据。
- 实测：免费档每日简报被认为「效果很好」，有人称早上 7 点的简报可能 8 点才到；与 Dots 对照，早报质量持平、Task 从未漏发，但 Dots 会主动发现作者没要求的变化。Lifehacker 的结论是 Task 不是主动型智能体，也没打算成为。
- 2026-12-14 推出的新 agent 把主动性做成了默认行为：早间检查、白天定期后台检查、最多 5 项已确认承诺事项的跟踪，可以用一句话静音某个话题，也可以整体关闭。首批只有四国，效果还没有长期实测。
- 监测是已知最弱的一环：Deepwater 12-17 的实测中，Spark 的 6 次订单和价格监测有 5 次没有回报，跟进类通过率 67%，Muse、Instinct、Poke 都是全部通过。
- 更早的例外是 Google Messages 测试版（美国）：9to5Google 作者连续数日每天早上收到 Gemini 主动发来的消息，提醒降价、订阅到期、旅行日期和包裹送达。
- 12 月的新资料（截至 2026-12-11）：How-To Geek 用两个每日例行任务（工作日晨间简报、五日健身计划）实测，Task 为健身计划自写一段 Apps Script，每晚 9 点检查当天训练是否完成、未完成则顺延；例行任务列在 Scheduled 分区，可随时中断或改指令。第三方评测对主动性的判断不一：PersonalAgentEval 报告正文中 Spark 的主动性 48.9，高于 40 个智能体平均 35.2；十款常驻智能体对照把 Gemini Task 的「主动」标为部分满足，同表其余五款被跟踪产品为满项。

## 任务、计划、技能

帮助页把三者看作「做什么、何时做、怎么做」（[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})）。计划是任务的自动触发器，可以在对话中创建，也可以在「Scheduled」页面创建；分活跃、已暂停、已完成三种状态，已完成的只能删除；可以「Run now」测试；删除任务线程会删除其中全部计划（[帮助：计划]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-schedules" >}})）。Scheduled 页面在 2026-10 改版时出现（[Chrome Unboxed]({{< relref "/docs/gemini-spark/sources/media/2026-10-01-chromeunboxed-ditching-spark-brand" >}})、[9to5Google]({{< relref "/docs/gemini-spark/sources/media/2026-10-12-9to5google-task-redesign" >}})）。

官方示例：每周一上午 9:00 扫描过去一周邮件，给出按优先级排序的待办并在日历上排深度工作时段；每周一汇总新奥尔良的室内设计实习岗位（[11 月产品页]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-tasks-product-page" >}})）。Google 给的事件触发例子是航班延误时通知用户并提议新行程（[Techno360 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-19-techno360-tasks-free-india" >}})）。12-03 的中东北非发布文列出的例子是按邮件与日历准备每日晨报、维护预算表、在设定预算内监控机票与酒店降价，官方称任务「可一次性执行，也可按周期执行」，执行中可随时介入补充指令，关键步骤前会停下确认（[Tasks 中东北非免费]({{< relref "/docs/gemini-spark/sources/official/2026-12-03-tasks-gemini-mena-free" >}})）。

How-To Geek 12-06 的实测补充了管理界面的细节：在 Android 上，例行任务列在 Gemini 应用的 Scheduled 分区（左上角汉堡菜单进入），作者可以打开任务、中断例行任务或修改指令，截图中把一项定时安排从早上 7 点改到 8 点也是用对话完成的（[一提示词管晨间]({{< relref "/docs/gemini-spark/sources/media/2026-12-06-howtogeek-morning-routine-one-prompt" >}})）。

## 按档位分层的计划

截至 2026-11-28 的帮助页（[帮助：计划]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-schedules" >}})）：

| | Google AI Pro、Ultra | 无订阅、Google AI Plus |
| --- | --- | --- |
| 触发方式 | 按时间（一次、每小时、每天、每周、每月、每年）、Gmail 监控、话题监控（新闻、财经、体育、本地活动） | 按时间 |
| 运行时间 | 可以指定具体时间，一天多次 | 每天最多一次，只能选夜间、白天或晚上 |
| 活跃计划上限 | 50 | 10 |

11-17 之前任务只对 Pro、Ultra 开放，上表左栏即原来的全部能力；免费开放的同时，官方为免费和 Plus 用户新加了右栏的限制。第三方的描述与此一致：四款对比一文称免费档最多 10 个有效定时任务，在设定时间一小时内执行，Pro 增加每小时定时和 Gmail、新闻触发（[20 美元四款对比]({{< relref "/docs/industry/sources/community/2026-11-22-four-agents-twenty-dollars" >}})）；Lifehacker 称免费档每天只能运行一次、不能指定精确时间（[Lifehacker 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-gemini-tasks-surprisingly-useful" >}})）。12 月的几份案头对照也一致：十款常驻智能体对照记免费套餐「每天一个计划，10 个有效计划」，触发器为基于时间的计划、Gmail 过滤器和主题监控（[十款常驻智能体对照]({{< relref "/docs/industry/sources/community/2026-12-03-beyond-chatbot-always-on-agents" >}})，核查于 12-04）；Toolcolumn 12-11 版写最多同时 15 个任务和 50 个日程，Tasks 取用 Gemini 应用的限额，每五小时刷新，直至每周上限（[Toolcolumn 按套餐对照]({{< relref "/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan" >}})）。

所有档位共同的规则（[帮助：计划]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-schedules" >}})、[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})）：

- **不运行的原因**：达到计算用量上限、已有 15 个任务在运行、运行时间本身是大致的、高流量延迟；任务模式关闭或设备关机期间计划不运行。
- **不适合的场景**：监控「仍不适合追踪变化很快的数据」，也不适合门票一开售就通知这类时间要求极高的任务。
- **时区**：按时间的计划锁定在创建地的时区，旅行时仍按原时区运行。
- **离线风险**：计划在用户离线时运行，用户「可能无法阻止 Gemini 完成意外操作」。

## 11-17 新增的后台动作

| 动作 | 后台行为 | 限制 | 资料 |
| --- | --- | --- | --- |
| 购物 | 监控补货和降价，条件满足时在预算内下单；默认先通知用户确认 | 预算最多 1000 美元，期限在 14 天内，到期未完成则取消；修改须先取消再新建 | [发布说明 11-17]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-release-notes-tasks" >}})、[帮助：购买与付款]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-purchases-payments" >}}) |
| 代打电话 | 可以排到以后某天某时，同时打给多家；商家没接可再试一次；结束后发通知 | 每天的通话数有上限（未给数字） | [发布说明 11-17]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-release-notes-tasks" >}})、[帮助：代打电话]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-phone-calls" >}}) |
| 短信 | 任务进行中用户回短信即可改方向，Gemini 按时发进度消息 | 仅美国 | [发布说明 11-17]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-release-notes-tasks" >}}) |
| 邮件 | 只能创建任务；再发邮件询问进展会新建任务，不续接旧任务 | 仅美国 | [帮助：邮件任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-email-tasks" >}}) |

进行中的购买任务同时显示在 Scheduled 页面和 Google Wallet 网站（[帮助：购买与付款]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-purchases-payments" >}})）。9to5Google 12-02 列出的示例还有机票和酒店降到预算内时提醒（[9to5Google：190 国免费]({{< relref "/docs/gemini-spark/sources/media/2026-12-02-9to5google-tasks-free-190-countries" >}})）。

## 新 agent：不用建计划的主动更新（2026-12-14 起）

Task 的计划要用户先定触发条件；新 agent 开启主动更新后，Gemini 会自己在后台检查并发消息（[新 Gemini agent]({{< relref "/docs/gemini-spark/sources/official/2026-12-14-new-gemini-agent" >}})、[帮助：Gemini 智能体]({{< relref "/docs/gemini-spark/sources/official/2026-12-31-help-use-manage-agent" >}})）：

| 类型 | 内容 |
| --- | --- |
| 早间检查 | 每日概要：天气、Gmail 与日历之间的日程冲突、即将到来的优先事项 |
| 白天及时更新 | 定期后台检查，标记航班延误、预订变更、订单延期等紧急变化，并给出下一步 |
| 承诺事项跟踪 | 临时监控最多 5 项已确认的承诺事项（航班、预订、配送等），完成或取消后自动停止 |

- **调整**：在对话里说「不要给我发送包裹配送的更新。」一类的话即可；也可在任务设置中关闭「获取主动帮助」，关闭后不影响用户自己建的计划。
- **计划仍在**：在对话中用自然语言创建，结果发回这条对话，在「已安排」页暂停、编辑、删除。
- **并行**：同时最多 15 个任务，与 Task 共用；付费档主动更新更频繁，帮助页没有给出频率。
- **Gemini Live**：12-14 起在 Live 中交办的任务挂断后继续运行（[新 Gemini agent]({{< relref "/docs/gemini-spark/sources/official/2026-12-14-new-gemini-agent" >}})）。

ZDNET 作者的实测给出一个主动发现的例子：交代订餐时，agent 没有被要求就指出一封邮件写的活动时间是 5 点到 7 点，而日历上只到 6 点（[ZDNET 代打电话]({{< relref "/docs/gemini-spark/sources/media/2026-12-20-zdnet-gemini-agent-calls" >}})）。

推断：这是 Google 对只在用户指挥下工作这一定位的修正。此前 Task 的主动性靠用户写计划，现在由系统决定什么值得提醒，用户只做减法；代价是 Gemini 要持续读取邮件和日历，开关与可见性因此更要紧（见[隐私]({{< relref "/docs/gemini-spark/analysis/privacy" >}})）。

## 其他入口创建和查看任务

- **Gemini Live**：已可以创建单次或定时任务；Android Authority 在 Google app 17.78.14 中手动激活了未发布的 Live「Activity」入口，内有 Tasks（后台运行的操作）和 Scheduled（周期任务）两个标签，测试时都为空，是否推出不确定（[Gemini Live 拆包]({{< relref "/docs/gemini-spark/sources/media/2026-11-27-gemini-live-tasks-front-center" >}})）。
- **Google Messages**：美国的 Messages 测试版用基于 RCS Business Messaging 的 Tasks 聊天取代旧的 Gemini 集成，需要先在 Gemini 应用中开启任务（[9to5Google：Messages 中的 Tasks]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-9to5google-messages-tasks" >}})）。

## 实测：定时可靠，主动跟进弱

| 实测 | 结果 | 资料 |
| --- | --- | --- |
| How-To Geek，2026-12-06 刊出，Android，未写档位 | 工作日定时晨间简报：当日日历、本地预报、三条本地新闻、12 小时内未读邮件中中午前需回复的紧急项与包裹动态，并据此生成高中低优先级待办；五日健身计划：按 Keep 笔记在 Google Tasks 和日历中建每天 7–8 点的训练，Task 自写 Apps Script 每晚 9 点检查完成情况，未完成就顺延并调整次日；作者评价正面，文中没有报告漏发或延迟，也没有给出运行了多久 | [一提示词管晨间]({{< relref "/docs/gemini-spark/sources/media/2026-12-06-howtogeek-morning-routine-one-prompt" >}}) |
| The AI Spotlight 四智能体同题，2026-12-02 刊出，免费档 | 开店一轮要求设两项自动监测：每天早上 8 点的每日简报、竞争对手调价或改策略时每小时提醒；文中记 Grok Bot、Duet 的自动运行程序已启动或在运行，Gemini 一节没有写监测的设置与运行情况 | [四智能体同题实测]({{< relref "/docs/industry/sources/media/2026-12-02-four-agent-same-prompt-test" >}}) |
| Techno360，2026-11，AI Pro 账号 | 一句话建好每天 8 点的新闻简报，30 秒内完成，确认约 IST 8:00 运行 | [Techno360 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-19-techno360-tasks-free-india" >}}) |
| Lifehacker，2026-11 | 每日早间简报（邮件、日程、待办）「效果很好」，提醒了截稿、待审投稿、信用卡账单和假日；每日价格监控中 Amazon 被拦截，Croma 用近一分钟判断价格未到目标 | [Lifehacker 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-gemini-tasks-surprisingly-useful" >}}) |
| 早报对照 Dots，2026-11 | 同一份早报质量与广度持平，Task 从未漏发；Dots 有一次 7 点的早报 10 点才到，但会自发发现作者三个月前文章的条款更新、评测商品的价格变化 | [Dots 与 Tasks 早报实测]({{< relref "/docs/industry/sources/community/2026-11-24-dots-vs-gemini-tasks-real-world-test" >}}) |
| 数位时代，2026-11 下旬，Pro 账号 | 要求现在先执行一次、之后每周一早上 9 点自动执行的产业新闻汇整，约 10 分钟完成并生成 Google 文档，计划出现在「已排定」页；没有验证之后是否准时 | [数位时代实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-30-bnext-gemini-tasks-hands-on" >}}) |
| Google Messages 测试版，2026-11，美国 | 每天早上主动发消息：当天日程、黑五降价、将到期的订阅、旅行日期、包裹投递（送达后立即再发一条） | [9to5Google：Messages 中的 Tasks]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-9to5google-messages-tasks" >}}) |
| WIRED 六款同测，2026-10 | 要求研究 30 分钟，Spark 几分钟交卷；日程冲突没指出，得 1/5 | [WIRED：六款智能体]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}}) |
| 業務システム.com 四款同题，2026-12-12 刊出，日本，免费版 | 交出年末年初安排后发来紧急交货期咨询：Dots 约 2 分钟主动通知，Gemini 过了 5 分钟也没有通知，问了才回答；作者归因于「免费版的排程最多每天 1 次」，称要对来信立刻反应，目前需要 Dots 或付费的 Google AI Pro | [四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}}) |
| The Verge，2026-06 | 多步骤任务约 4 分钟完成，作者一直盯着，质疑「每一步都要你微观管理」的价值 | [The Verge 上手]({{< relref "/docs/gemini-spark/sources/media/2026-06-01-verge-spark-hands-on" >}}) |
| Deepwater 六款实测，2026-12-17 刊出，AI Pro，测的是新 agent 之前的 Spark | 6 次订单和价格监测有 5 次没有回报；跟进类 67%，低于 Muse、Instinct、Poke 的全部通过和 Grok Bot 的 75% | [Deepwater 六款实测]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}}) |
| AI Navigator、Allen，2026-12，付费账号 | 离开页面或关闭设备后任务继续（Allen 离开约两分钟后回来仍在执行）；两篇都没有实测定时与 Gmail 触发 | [AI Navigator 任务长测]({{< relref "/docs/gemini-spark/sources/community/2026-12-14-ai-navigator-gemini-task" >}})、[Allen 任务与对话对照]({{< relref "/docs/gemini-spark/sources/community/2026-12-29-allen-gemini-task-vs-chat" >}}) |

四款对比一文称，免费档一份每日早报「花费零美元」，是「市场上最便宜的定时任务」；作者引用的实测称早上 7 点的简报可能 8 点才到（[20 美元四款对比]({{< relref "/docs/industry/sources/community/2026-11-22-four-agents-twenty-dollars" >}})）。用量对照一文写于 11-15，称 Gemini 的定时操作属于付费档，11-17 后已过时（[用量限额对照]({{< relref "/docs/industry/sources/media/2026-11-15-ai-agent-usage-limits-compared" >}})）。

Lifehacker 的判断是：Task 不是主动型智能体，也没打算成为，仍需检查成果、批准重要步骤（[Lifehacker 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-gemini-tasks-surprisingly-useful" >}})）。

12 月的第三方评测给出的主动性判断不一：

- PersonalAgentEval 报告正文第 3 章给 Spark 的主动性 48.9，40 个智能体的平均为 35.2，主动性是全体平均最低的维度；同一节的评语是「推理强劲，跟进落实不稳定」（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）。同一节的总分写 34.2、L2，而 12-03 更新的排行榜写 25.7，两者不一致，资料页已注明。
- 十款常驻智能体对照（核查于 12-04）的能力矩阵中，Gemini Task 的「主动」一列为「部分或需额外配置」，同表 dots、Grok Bot、Muse、Duet、Cue 均为已确认（[十款常驻智能体对照]({{< relref "/docs/industry/sources/community/2026-12-03-beyond-chatbot-always-on-agents" >}})）。
- Bloomberg 记者过去几周试用五款，称各家都能主动发送所连邮箱和日历的每日简报、提醒新闻；建议任务方面点名 Dots 和 Duet 比 Grok Bot 主动，Duet 最执着于跟进未完成的事，对 Gemini 的主动性没有单独评价（[Bloomberg 五款对照]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})）。

Easy AI How-Tos 建议定时任务只做查看和汇报，不做删除或购买，理由是帮助页的离线风险提示（[免费版 Tasks 实测（Easy AI How-Tos）]({{< relref "/docs/gemini-spark/sources/media/2026-11-28-how-to-use-gemini-tasks" >}})）。Chase Keating 的评分卡中「无需你操心」一项给 B+，作者自述未用过（[Chase Keating 分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})）。

推断：计划机制在付费档设计得比较完整，免费档的每天一次、大致时段更像定时简报而不是监控。现有实测几乎都是定时简报和单次任务，没有 Gmail 监控、话题监控或购物监控的长期实测；与 Dots 的对照显示，Task 按时执行可靠，但不会在没被要求的地方主动跟进。Messages 测试版的每日主动消息和 12-14 的新 agent 改变了产品设计，但新 agent 的提醒是否及时、有没有漏报误报，还没有长期实测；Deepwater 记下的监测沉默说明，同一套后台机制此前并不可靠。

推断（2026-12-13 补充）：12 月的新资料没有改变上面的判断。How-To Geek 的健身计划显示了另一种用法：让 Task 写一段 Apps Script 承担每晚的检查与顺延，而不是靠 Task 自己的计划触发；这说明定时逻辑可以部分转移到 Google 自家的自动化工具上，但文中没有说明这段脚本如何授权、由谁的账号运行（Scheduled 分区里列出的是「健身计划」这项每日自动化）。第三方评测在主动性上的分歧（PersonalAgentEval 高于平均，十款对照标为部分满足）与口径有关：前者是模拟环境中的任务得分，后者是按厂商文档逐项打勾。

## 资料缺口

- 新 agent 主动更新的长期实测：检查频率、漏报与误报；各档位「更频繁」的具体差别。
- Gmail 监控、话题监控、购物降价监控的长期实测（延迟、漏报、误报）。
- 免费档「一小时内执行」的官方口径；代打电话的每日上限。
- 计划在用户离线时遇到需要确认的步骤，会等多久、如何通知。
- Task 编写的 Apps Script 如何授权、以谁的身份运行、是否计入任务与计划的上限（[一提示词管晨间]({{< relref "/docs/gemini-spark/sources/media/2026-12-06-howtogeek-morning-routine-one-prompt" >}}) 只说明了用途）。
- 每五小时刷新、直至每周上限的限额只见于第三方转述（[Toolcolumn 按套餐对照]({{< relref "/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan" >}})），官方帮助页原文未收。

## 主要资料

- 官方：[帮助：计划]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-schedules" >}})（分档计划）；[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})；[11 月产品页]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-tasks-product-page" >}})（示例）；[发布说明 11-17]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-release-notes-tasks" >}})、[帮助：购买与付款]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-purchases-payments" >}})、[帮助：代打电话]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-phone-calls" >}})、[帮助：邮件任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-email-tasks" >}})（新增动作）。
- 媒体：[Techno360 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-19-techno360-tasks-free-india" >}})、[Lifehacker 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-gemini-tasks-surprisingly-useful" >}})、[数位时代实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-30-bnext-gemini-tasks-hands-on" >}})、[9to5Google：Messages 中的 Tasks]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-9to5google-messages-tasks" >}})、[Gemini Live 拆包]({{< relref "/docs/gemini-spark/sources/media/2026-11-27-gemini-live-tasks-front-center" >}})、[免费版 Tasks 实测（Easy AI How-Tos）]({{< relref "/docs/gemini-spark/sources/media/2026-11-28-how-to-use-gemini-tasks" >}})、[9to5Google：190 国免费]({{< relref "/docs/gemini-spark/sources/media/2026-12-02-9to5google-tasks-free-190-countries" >}})、[The Verge 上手]({{< relref "/docs/gemini-spark/sources/media/2026-06-01-verge-spark-hands-on" >}})、[Chrome Unboxed]({{< relref "/docs/gemini-spark/sources/media/2026-10-01-chromeunboxed-ditching-spark-brand" >}})、[9to5Google]({{< relref "/docs/gemini-spark/sources/media/2026-10-12-9to5google-task-redesign" >}})；[WIRED：六款智能体]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})、[用量限额对照]({{< relref "/docs/industry/sources/media/2026-11-15-ai-agent-usage-limits-compared" >}})。
- 社区：[20 美元四款对比]({{< relref "/docs/industry/sources/community/2026-11-22-four-agents-twenty-dollars" >}})、[Dots 与 Tasks 早报实测]({{< relref "/docs/industry/sources/community/2026-11-24-dots-vs-gemini-tasks-real-world-test" >}})、[Chase Keating 分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})。
- 2026-12-13 补充：[Tasks 中东北非免费]({{< relref "/docs/gemini-spark/sources/official/2026-12-03-tasks-gemini-mena-free" >}})（官方 12-03 对一次性与周期任务、执行中介入的表述）、[一提示词管晨间]({{< relref "/docs/gemini-spark/sources/media/2026-12-06-howtogeek-morning-routine-one-prompt" >}})（两个每日例行任务的实测与 Scheduled 分区）、[四智能体同题实测]({{< relref "/docs/industry/sources/media/2026-12-02-four-agent-same-prompt-test" >}})（开店轮的两项自动监测要求）、[Bloomberg 五款对照]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})（Bloomberg 对各家主动简报的评价）、[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})（主动性 48.9 与平均 35.2）、[十款常驻智能体对照]({{< relref "/docs/industry/sources/community/2026-12-03-beyond-chatbot-always-on-agents" >}})（免费档计划数与主动性矩阵）、[Toolcolumn 按套餐对照]({{< relref "/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan" >}})（15 个任务、50 个日程与五小时限额）。
- 2026-12-14 补充：[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})（免费版察觉急件的对照）。
- 2027-01-01 补充：[新 Gemini agent]({{< relref "/docs/gemini-spark/sources/official/2026-12-14-new-gemini-agent" >}})、[帮助：Gemini 智能体]({{< relref "/docs/gemini-spark/sources/official/2026-12-31-help-use-manage-agent" >}})（早间检查、日内更新、承诺事项跟踪与开关）、[Deepwater 六款实测]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})（监测沉默与跟进通过率）、[ZDNET 代打电话]({{< relref "/docs/gemini-spark/sources/media/2026-12-20-zdnet-gemini-agent-calls" >}})（主动指出时间不一致）、[AI Navigator 任务长测]({{< relref "/docs/gemini-spark/sources/community/2026-12-14-ai-navigator-gemini-task" >}})、[Allen 任务与对话对照]({{< relref "/docs/gemini-spark/sources/community/2026-12-29-allen-gemini-task-vs-chat" >}})（后台续跑与分档对照）。
