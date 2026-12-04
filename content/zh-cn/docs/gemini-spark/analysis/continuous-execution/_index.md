---
title: "Gemini Spark：持续执行"
linkTitle: "持续执行"
weight: 30
analyzedAt: 2026-12-04
sourcesUntil: 2026-12-03
description: >
  Task（原 Spark）用「任务、计划、技能」拼出后台工作。11-17 免费开放后计划按档位分层：免费和 Plus 每天最多一次、只能选大致时段、最多 10 个；Pro 和 Ultra 可精确定时、按 Gmail 来信或话题触发、最多 50 个。购物、电话、短信也能在后台运行。实测中定时简报可靠，主动跟进弱于 Dots。
---

## 概要

- 官方把持续执行拆成三块：任务是「做什么」，计划是「何时做」，技能是「如何做」。同一时刻最多 15 个任务运行。
- 计划按档位分层（截至 2026-11-28 的帮助页）：Pro、Ultra 有三种触发（按时间、Gmail 来信、话题事件），可在具体时间一天多次运行，最多 50 个活跃计划；免费和 Plus 每天最多运行一次，只能选夜间、白天或晚上这样的大致时段，最多 10 个。
- 11-17 新增的几类动作也是后台运行的：购物任务可以监控补货和降价，在预算内下单，期限最长 14 天；代打电话可以排到以后某个时间，商家没接会再试一次；短信渠道里 Gemini 会按时发进度消息。
- 官方明说计划不精确：运行时间是大致的，高流量时延迟，监控不适合变化很快的数据。
- 实测：免费档每日简报被认为「效果很好」，有人称早上 7 点的简报可能 8 点才到；与 Dots 对照，早报质量持平、Task 从未漏发，但 Dots 会主动发现作者没要求的变化。Lifehacker 的结论是 Task「不是主动型智能体，也不打算成为」。
- 例外是 Google Messages 测试版（美国）：9to5Google 作者连续数日每天早上收到 Gemini 主动发来的消息，提醒降价、订阅到期、旅行日期和包裹送达。

## 任务、计划、技能

帮助页把三者看作「做什么、何时做、如何做」（[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})）。计划是任务的自动触发器，可以在对话中创建，也可以在「Scheduled」页面创建；分活跃、已暂停、已完成三种状态，已完成的只能删除；可以「Run now」测试；删除任务线程会删除其中全部计划（[帮助：计划]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-schedules" >}})）。Scheduled 页面在 2026-10 改版时出现（[Chrome Unboxed]({{< relref "/docs/gemini-spark/sources/media/2026-10-01-chromeunboxed-ditching-spark-brand" >}})、[9to5Google]({{< relref "/docs/gemini-spark/sources/media/2026-10-12-9to5google-task-redesign" >}})）。

官方示例：每周一上午 9:00 扫描过去一周邮件，给出按优先级排序的待办并在日历上排深度工作时段；每周一汇总新奥尔良的室内设计实习岗位（[11 月产品页]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-tasks-product-page" >}})）。Google 给的事件触发例子是「航班延误时提议新行程」（[Techno360 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-19-techno360-tasks-free-india" >}})）。

## 按档位分层的计划

截至 2026-11-28 的帮助页（[帮助：计划]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-schedules" >}})）：

| | Google AI Pro、Ultra | 无订阅、Google AI Plus |
| --- | --- | --- |
| 触发方式 | 按时间（一次、每小时、每天、每周、每月、每年）、Gmail 监控、话题监控（新闻、财经、体育、本地活动） | 按时间 |
| 运行时间 | 可以指定具体时间，一天多次 | 每天最多一次，只能选夜间、白天或晚上 |
| 活跃计划上限 | 50 | 10 |

11-17 之前任务只对 Pro、Ultra 开放，上表左栏即原来的全部能力；免费开放的同时，官方为免费和 Plus 用户新加了右栏的限制。第三方的描述与此一致：四款对比一文称免费档最多 10 个有效定时任务，在设定时间一小时内执行，Pro 增加每小时定时和 Gmail、新闻触发（[20 美元四款对比]({{< relref "/docs/industry/sources/community/2026-11-22-four-agents-twenty-dollars" >}})）；Lifehacker 称免费档每天只能运行一次、不能指定精确时间（[Lifehacker 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-gemini-tasks-surprisingly-useful" >}})）。

所有档位共同的规则（[帮助：计划]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-schedules" >}})、[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})）：

- **不运行的原因**：达到计算用量上限、已有 15 个任务在运行、运行时间本身是大致的、高流量延迟；任务模式关闭或设备关机期间计划不运行。
- **不适合的场景**：监控「仍不适合追踪变化很快的数据」，也不适合门票一开售就通知这类时间要求极高的任务。
- **时区**：按时间的计划锁定在创建地的时区，旅行时仍按原时区运行。
- **离线风险**：计划在用户离线时运行，用户「可能无法阻止 Gemini 完成意外的操作」。

## 11-17 新增的后台动作

| 动作 | 后台行为 | 限制 | 资料 |
| --- | --- | --- | --- |
| 购物 | 监控补货和降价，条件满足时在预算内下单；默认先通知用户确认 | 预算最多 1000 美元，期限在 14 天内，到期未完成则取消；修改须先取消再新建 | [发布说明 11-17]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-release-notes-tasks" >}})、[帮助：购买与付款]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-purchases-payments" >}}) |
| 代打电话 | 可以排到以后某天某时，同时打给多家；商家没接可再试一次；结束后发通知 | 每天的通话数有上限（未给数字） | [发布说明 11-17]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-release-notes-tasks" >}})、[帮助：代打电话]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-phone-calls" >}}) |
| 短信 | 任务进行中用户回短信即可改方向，Gemini 按时发进度消息 | 仅美国 | [发布说明 11-17]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-release-notes-tasks" >}}) |
| 邮件 | 只能创建任务；再发邮件询问进展会新建任务，不续接旧任务 | 仅美国 | [帮助：邮件任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-email-tasks" >}}) |

进行中的购买任务同时显示在 Scheduled 页面和 Google Wallet 网站（[帮助：购买与付款]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-purchases-payments" >}})）。9to5Google 12-02 列出的示例还有机票和酒店降到预算内时提醒（[9to5Google：190 国免费]({{< relref "/docs/gemini-spark/sources/media/2026-12-02-9to5google-tasks-free-190-countries" >}})）。

## 其他入口创建和查看任务

- **Gemini Live**：已可以创建单次或定时任务；Android Authority 在 Google app 17.78.14 中手动激活了未发布的 Live「Activity」入口，内有 Tasks（后台运行的操作）和 Scheduled（周期任务）两个标签，测试时都为空，是否推出不确定（[Gemini Live 拆包]({{< relref "/docs/gemini-spark/sources/media/2026-11-27-gemini-live-tasks-front-center" >}})）。
- **Google Messages**：美国的 Messages 测试版用基于 RCS Business Messaging 的 Tasks 聊天取代旧的 Gemini 集成，需要先在 Gemini 应用中开启任务（[9to5Google：Messages 中的 Tasks]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-9to5google-messages-tasks" >}})）。

## 实测：定时可靠，主动跟进弱

| 实测 | 结果 | 资料 |
| --- | --- | --- |
| Techno360，2026-11，AI Pro 账号 | 一句话建好每天 8 点的新闻简报，30 秒内完成，确认约 IST 8:00 运行 | [Techno360 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-19-techno360-tasks-free-india" >}}) |
| Lifehacker，2026-11 | 每日早间简报（邮件、日程、待办）「效果很好」，提醒了截稿、待审投稿、信用卡账单和假日；每日价格监控中 Amazon 被拦截，Croma 用近一分钟判断价格未到目标 | [Lifehacker 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-gemini-tasks-surprisingly-useful" >}}) |
| 早报对照 Dots，2026-11 | 同一份早报质量与广度持平，Task 从未漏发；Dots 有一次 7 点的早报 10 点才到，但会自发发现作者三个月前文章的条款更新、评测商品的价格变化 | [Dots 与 Tasks 早报实测]({{< relref "/docs/industry/sources/community/2026-11-24-dots-vs-gemini-tasks-real-world-test" >}}) |
| 数位时代，2026-11 下旬，Pro 账号 | 要求「现在先执行一次，之后每周一早上 9 点自动执行」的产业新闻汇整，约 10 分钟完成并生成 Google 文档，计划出现在「已排定」页；没有验证之后是否准时 | [数位时代实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-30-bnext-gemini-tasks-hands-on" >}}) |
| Google Messages 测试版，2026-11，美国 | 每天早上主动发消息：当天日程、黑五降价、将到期的订阅、旅行日期、包裹投递（送达后立即再发一条） | [9to5Google：Messages 中的 Tasks]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-9to5google-messages-tasks" >}}) |
| WIRED 六款同测，2026-10 | 要求研究 30 分钟，Spark 几分钟交卷；日程冲突没指出，得 1/5 | [WIRED：六款智能体]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}}) |
| The Verge，2026-06 | 多步骤任务约 4 分钟完成，作者一直盯着，质疑「每一步都要你微观管理」的价值 | [The Verge 上手]({{< relref "/docs/gemini-spark/sources/media/2026-06-01-verge-spark-hands-on" >}}) |

四款对比一文称，免费档一份每日早报「花费零美元」，是「市场上最便宜的定时任务」；作者引用的实测称早上 7 点的简报可能 8 点才到（[20 美元四款对比]({{< relref "/docs/industry/sources/community/2026-11-22-four-agents-twenty-dollars" >}})）。用量对照一文写于 11-15，称 Gemini 的定时操作属于付费档，11-17 后已过时（[用量限额对照]({{< relref "/docs/industry/sources/media/2026-11-15-ai-agent-usage-limits-compared" >}})）。

Lifehacker 的判断是：Task「不是主动型智能体，也不打算成为」，仍需检查成果、批准重要步骤（[Lifehacker 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-gemini-tasks-surprisingly-useful" >}})）。

Easy AI How-Tos 建议定时任务只做查看和汇报，不做删除或购买，理由是帮助页的离线风险提示（[免费版 Tasks 实测（Easy AI How-Tos）]({{< relref "/docs/gemini-spark/sources/media/2026-11-28-how-to-use-gemini-tasks" >}})）。Chase Keating 的评分卡中「无需你操心」一项给 B+，作者自述未用过（[Chase Keating 分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})）。

推断：计划机制在付费档设计得比较完整，免费档的「每天一次、大致时段」更像定时简报而不是监控。现有实测几乎都是定时简报和单次任务，没有 Gmail 监控、话题监控或购物监控的长期实测；与 Dots 的对照显示，Task 按时执行可靠，但不会在没被要求的地方主动跟进。Messages 测试版的每日主动消息是目前唯一的反例，还只在美国测试版中。

## 资料缺口

- Gmail 监控、话题监控、购物降价监控的长期实测（延迟、漏报、误报）。
- 免费档「一小时内执行」的官方口径；代打电话的每日上限。
- 计划在用户离线时遇到需要确认的步骤，会等多久、如何通知。

## 主要资料

- 官方：[帮助：计划]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-schedules" >}})（分档计划）；[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})；[11 月产品页]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-tasks-product-page" >}})（示例）；[发布说明 11-17]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-release-notes-tasks" >}})、[帮助：购买与付款]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-purchases-payments" >}})、[帮助：代打电话]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-phone-calls" >}})、[帮助：邮件任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-email-tasks" >}})（新增动作）。
- 媒体：[Techno360 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-19-techno360-tasks-free-india" >}})、[Lifehacker 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-gemini-tasks-surprisingly-useful" >}})、[数位时代实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-30-bnext-gemini-tasks-hands-on" >}})、[9to5Google：Messages 中的 Tasks]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-9to5google-messages-tasks" >}})、[Gemini Live 拆包]({{< relref "/docs/gemini-spark/sources/media/2026-11-27-gemini-live-tasks-front-center" >}})、[免费版 Tasks 实测（Easy AI How-Tos）]({{< relref "/docs/gemini-spark/sources/media/2026-11-28-how-to-use-gemini-tasks" >}})、[9to5Google：190 国免费]({{< relref "/docs/gemini-spark/sources/media/2026-12-02-9to5google-tasks-free-190-countries" >}})、[The Verge 上手]({{< relref "/docs/gemini-spark/sources/media/2026-06-01-verge-spark-hands-on" >}})、[Chrome Unboxed]({{< relref "/docs/gemini-spark/sources/media/2026-10-01-chromeunboxed-ditching-spark-brand" >}})、[9to5Google]({{< relref "/docs/gemini-spark/sources/media/2026-10-12-9to5google-task-redesign" >}})；[WIRED：六款智能体]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})、[用量限额对照]({{< relref "/docs/industry/sources/media/2026-11-15-ai-agent-usage-limits-compared" >}})。
- 社区：[20 美元四款对比]({{< relref "/docs/industry/sources/community/2026-11-22-four-agents-twenty-dollars" >}})、[Dots 与 Tasks 早报实测]({{< relref "/docs/industry/sources/community/2026-11-24-dots-vs-gemini-tasks-real-world-test" >}})、[Chase Keating 分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})。
