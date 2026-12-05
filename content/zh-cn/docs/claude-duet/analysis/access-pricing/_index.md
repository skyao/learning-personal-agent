---
title: "Claude Duet：开放与价格"
linkTitle: "开放与价格"
weight: 100
analyzedAt: 2026-12-05
sourcesUntil: 2026-12-05
description: >
  Claude Duet 仍是候补名单制的研究预览，开放范围从美国扩到印度、印度尼西亚、巴西、日本（截至 2026-12-01 的帮助文档），Team 套餐已可开启；不另收费，但后台工作与聊天、Claude Code 共用套餐限额，实测中消耗很快，官方先后用限额重置和美国用户每周 500 美元的推广额度补偿。
---

## 概要

- 开放范围在 11 月下旬扩大：10-21 发布时只对美国的 Pro、Max、Ultra 订阅者开放候补名单；11-25 起扩到印度，据第三方转述截至 12-01 的帮助文档，适用国家为美国、印度、印度尼西亚、巴西、日本。仍是研究预览，仍要候补名单邀请，免费档不能用。
- Team 的状态各资料说法不一：产品页 FAQ 仍写 Team 与 Enterprise「尚未包含」；官方推广额度条款（11-23）却把 Team 列为合格套餐，并提到「之后才开启 Claude Duet 的 Team」；BusinessLine 称印度 Team 公开测试、企业私有测试。可以确定的是 Team 管理员至少在美国已能开启 Duet，Enterprise 仍不在范围内。
- 研究预览期间不另收费，入门成本仍是 Claude Pro 每月 20 美元。代价在用量：Duet 没有自己的额度，晨报、巡检、任务与聊天、Claude Code 共用五小时和每周限额。实测中消耗很快：有用户第一天用掉 Pro 每周额度约 75%，有用户头两天用光会话限额。
- 官方的补偿手段换了几轮：先是每人一次限额重置（11-30 到期），11 月上旬改为 Pro 三次、Max 与 Ultra 各一次（12-15 到期），之后有用户的重置次数又被加到四次；11-23 起，名单内的美国用户每周获得 500 美元推广额度，按标准 API 费率计，先于套餐限额扣除；推广期原定至 12-31、总额最多 3,000 美元，12-04 收集时帮助页已改为延至 2027-01-08、总额最多 3,500 美元。
- 官方仍没有公布研究预览之后的定价，也没有公布每档能跑多少任务。第三方评分把 Duet 的「价格与准入」列为几款常驻智能体中最差的一档。

## 开放范围：从美国扩到五个国家

| 时间 | 范围 | 资料 |
| --- | --- | --- |
| 2026-10-21 发布 | 研究预览，候补名单，美国的 Pro、Max、Ultra 订阅者；Team、Enterprise 计划以后引入 | [推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})、[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}}) |
| 2026-11-13 前后 | 仍只限美国：The Verge、Zoya Vasquez 等 11 月中旬的资料都这样写 | [The Verge 一周实测]({{< relref "/docs/claude-duet/sources/media/2026-11-13-theverge-claude-duet-hands-on" >}})、[Zoya Vasquez：同题三智能体]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}}) |
| 2026-11-25（周三） | 扩到印度：Pro、Max、Ultra 用户经候补名单，Team 公开测试，企业客户私有测试（媒体报道） | [Duet 印度上线]({{< relref "/docs/claude-duet/sources/media/2026-11-25-businessline-duet-india-team-beta" >}}) |
| 截至 2026-12-01 | 帮助文档的适用国家为美国、印度、印度尼西亚、巴西、日本，适用套餐 Pro、Max、Ultra；作者 11-29 查询时还没有写日本 | [note.com：语音实务 14/17]({{< relref "/docs/claude-duet/sources/community/2026-12-01-duet-voice-office-test-14-17" >}})（转述帮助文档） |

Chase Keating 称 Duet「在 25 日前后新增了四个国家」（[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})）；Toolcolumn 的套餐对照表 12-02 核对时也写五国候补（[七款智能体套餐对照]({{< relref "/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan" >}})）。资料库中的帮助文档快照（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）早于这次扩展，仍写仅限美国；五国的说法来自第三方转述，没有官方页面原文。AI Explained 12-03 核查时据 Anthropic 帮助页写 Duet 在五个国家邀请制研究预览，随 Pro、Max、Ultra 提供并消耗套餐限额（[六款智能体对照]({{< relref "/docs/industry/sources/community/2026-12-01-six-agents-compared-explained-ai" >}})）；Top5Apps 12-04 版仍写「美国候补名单」预览（[Top5Apps]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})），与五国说法不一致，应是没有跟上 11 月下旬的扩展。

印度的个例：Kushal Banda 称 Duet 11-25 在印度开放后不久就拿到访问（[Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}})）；Jovin 用印度的 Pro 账号加入候补名单，没有美国账单地址、没用 VPN 也获得了邀请（[Jovin：重置 1 到 4 次]({{< relref "/docs/claude-duet/sources/community/2026-12-02-jovin-duet-usage-resets" >}})）。BusinessLine 引 Anthropic 称，Duet 会引起印度创始人、运营者、顾问和小企业主的共鸣（[Duet 印度上线]({{< relref "/docs/claude-duet/sources/media/2026-11-25-businessline-duet-india-team-beta" >}})）。

时点差异导致 11 月下旬的多产品对照说法不一：Offhand（页面核对 11-28）、一篇 11-29 的七款对照（价格口径 11-13）仍写仅限美国（[Offhand：五款并排]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}})、[七款智能体对照]({{< relref "/docs/industry/sources/community/2026-11-29-grok-bot-muse-openclaw-dots-best-ai-agent" >}})），11-29 的一篇中文拆解也写「现在只对美国的 Claude Pro、Max、Ultra 用户开放」（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})），12-02 的四款横评写五国（[四款横评：谁值得付费]({{< relref "/docs/industry/sources/community/2026-12-02-dots-muse-duet-grok-bot-compared" >}})）。

候补名单的条件没有变：所用邮箱要与付费套餐的 Claude 账号一致，填写手机类型和一句话用途，收到批准邮件后在手机上扫码接受（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})、[Jovin：重置 1 到 4 次]({{< relref "/docs/claude-duet/sources/community/2026-12-02-jovin-duet-usage-resets" >}})）。等待时间的个例：Max 用户 Taylor 约 48 小时（[Taylor 拆解]({{< relref "/docs/claude-duet/sources/community/2026-11-13-claude-duet-teardown-blind-developer" >}})），Mike Murphy 约两周（[Mike Murphy：设置指南]({{< relref "/docs/claude-duet/sources/community/2026-11-25-claude-duet-setup-guide" >}})），Alarcon 八天（[Alarcon：第一天]({{< relref "/docs/claude-duet/sources/community/2026-10-29-chris-alarcon-first-day" >}})）。Susan Sly 称 Anthropic 没有公布有多少人获得了访问（[Susan Sly：三款对比]({{< relref "/docs/claude-duet/sources/community/2026-11-27-claude-duet-review-muse-grok" >}})）。

## Team 与 Enterprise：官方页面之间不一致

| 说法 | 资料 |
| --- | --- |
| 产品页 FAQ：Team 与 Enterprise 尚未包含（资料页收录者 12-02 核对） | [Duet 印度上线]({{< relref "/docs/claude-duet/sources/media/2026-11-25-businessline-duet-india-team-beta" >}}) 的收录说明 |
| 帮助文档只写 Enterprise「还没有」（作者 12-01 转述），作者按 Team 与 Enterprise 都不可用处理 | [note.com：语音实务 14/17]({{< relref "/docs/claude-duet/sources/community/2026-12-01-duet-voice-office-test-14-17" >}}) |
| 推广额度条款：合格套餐包含 Pro、Max、Ultra 与 Team，不含 Enterprise；名单关闭后「之后才开启 Claude Duet 的 Team」不能加入；Team 上额度「属于人，而不是席位」 | [帮助：推广额度]({{< relref "/docs/claude-duet/sources/official/2026-11-23-help-promotional-credit" >}}) |
| BusinessLine：印度 Team 公开测试，企业客户私有测试 | [Duet 印度上线]({{< relref "/docs/claude-duet/sources/media/2026-11-25-businessline-duet-india-team-beta" >}}) |

推断：推广额度条款是官方文件，按它的写法，美国的 Team 在 11-23 之前已经可以开启 Duet；产品页 FAQ 可能没有及时更新。印度 Team 公开测试、企业私有测试只有媒体报道，官方页面没有对应说明（已记入 `progress.md` 资料缺口）。

UC Today 指出，企业 IT 看不到员工个人账户上运行的 Duet 这类智能体（[UC Today 11-18]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}})）；DEV Community 的作者称个人 Pro、Max 账号连接工作邮箱是「影子智能体」问题（[DEV：先开口的控制权]({{< relref "/docs/claude-duet/sources/community/2026-11-14-devto-claude-duet-control" >}})）。日本用户 note.com 的作者用个人 Max 套餐、经公司同意连接公司邮箱，建议先与公司约定范围（[note.com：语音实务 14/17]({{< relref "/docs/claude-duet/sources/community/2026-12-01-duet-voice-office-test-14-17" >}})）。

## 不另收费，但与聊天、Claude Code 共用限额

官方说法没有变：研究预览期间 Duet 包含在 Pro、Max、Ultra 套餐内，不额外收费；它按与聊天相同的费率消耗五小时和每周限额，晨报、例行检查等后台工作也计入，可能比只用聊天时更早触顶（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})、[学院教程：主动处理日常任务]({{< relref "/docs/claude-duet/sources/official/2026-11-30-use-claude-duet-proactively-handle-tasks" >}})）。发布稿解释巡检只是每隔几小时一次，因为不停检查会更快耗尽限额（[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})）。

各档价格（第三方据厂商价格页整理）：Pro 每月 20 美元（按年付每月 17 美元），Max 100 美元，Ultra 200 美元，Free 不含 Duet（[七款智能体套餐对照]({{< relref "/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan" >}})、[四款横评：谁值得付费]({{< relref "/docs/industry/sources/community/2026-12-02-dots-muse-duet-grok-bot-compared" >}})、[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})）。Alarcon 称 Max 的用量为 Pro 的 5 倍、Ultra 每周限额为 Pro 的 10 倍（[Alarcon：第一天]({{< relref "/docs/claude-duet/sources/community/2026-10-29-chris-alarcon-first-day" >}})），官方 Duet 资料没有这些数字。

用量实际有多大，11 月的实测给出了一些个例，都是自报，口径不一：

| 资料 | 套餐 | 消耗 |
| --- | --- | --- |
| [Natalie Walls：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-13-natalie-walls-first-day" >}}) | 20 美元套餐 | 第一天的工作（数据库迁移、网站改动等）用掉每周额度约 75% |
| [Zapier 上手实测]({{< relref "/docs/claude-duet/sources/community/2026-11-04-zapier-what-is-claude-duet" >}}) | — | 头两天测试用光全部会话限额；应用没有明确告知用的是 Pro 套餐限额 |
| [找找AI：一周邮箱]({{< relref "/docs/claude-duet/sources/community/2026-11-20-zhaozhaoai-duet-email-week" >}}) | Pro | 后台每天检查一次邮箱，三天消耗约相当于平时用 Claude 聊天一周 |
| [Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}}) | Pro | 本周第二天已用 19% |
| [Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}})（转述 Feedback Bench、r/ClaudeDuet 的自报） | Pro、Max | 一次晨报约占 Pro 周限额 2%；做 3 个仪表盘花掉 Pro 70% 以上；每五分钟查一次邮件一夜用掉 Max 周限额 40%；约 13 项后台任务约占一周 6%；写代码触到限额时 Duet 也不可用 |

Kushal Banda 认为，对用 Claude 写代码的人，共用额度「才是真正的成本」（[Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}})）；Zoya Vasquez 因此称 Duet「是这批里最贵的一款」（[Zoya Vasquez：同题三智能体]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})）。Zapier 的作者建议让 Duet 搭建 Zap，把每天重复的工作交给确定性自动化，不消耗模型额度（[Zapier 上手实测]({{< relref "/docs/claude-duet/sources/community/2026-11-04-zapier-what-is-claude-duet" >}})，厂商推广自家产品）。

## 限额重置：三个版本

| 版本 | 内容 | 资料 |
| --- | --- | --- |
| 早期（10 月下旬至 11 月中旬的转述） | 获准加入后得到一次完整的限额重置，覆盖五小时和每周两个窗口，可用至 2026-11-30 | [Alarcon：第一天]({{< relref "/docs/claude-duet/sources/community/2026-10-29-chris-alarcon-first-day" >}})、[TechRounder：信息防火墙]({{< relref "/docs/claude-duet/sources/community/2026-10-22-claude-duet-information-firewall" >}})、[DEV：先开口的控制权]({{< relref "/docs/claude-duet/sources/community/2026-11-14-devto-claude-duet-control" >}}) |
| 2026-11-10 前后的帮助文档 | Pro 三次，Max 与 Ultra 各一次；未用的 2026-12-15 过期 | [帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})；[note.com：语音实务 14/17]({{< relref "/docs/claude-duet/sources/community/2026-12-01-duet-voice-office-test-14-17" >}}) 12-01 转述相同 |
| 11 月下旬的用户截图 | 印度 Pro 用户创建第一个频道后，重置次数从 1 次变为 4 次，新增 3 次 12-16 到期；另一位 Pro 用户显示 4 次，首次 12-11 到期 | [Jovin：重置 1 到 4 次]({{< relref "/docs/claude-duet/sources/community/2026-12-02-jovin-duet-usage-resets" >}})、[Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}}) |

到期日 12-15 与 12-16 相差一天，可能是时区或核查时间不同。Jovin 称 Anthropic 不保证每位候补名单用户都有额外重置（[Jovin：重置 1 到 4 次]({{< relref "/docs/claude-duet/sources/community/2026-12-02-jovin-duet-usage-resets" >}})）。

## 美国用户的推广额度（2026-11-23 至 2027-01-08）

官方帮助文档 11-23 公布了一项只面向美国的推广额度（[帮助：推广额度]({{< relref "/docs/claude-duet/sources/official/2026-11-23-help-promotional-credit" >}})）。条款有过一次延长：11-23 版写推广至 2026-12-31、总额最多 3,000 美元；12-04 收集时帮助页顶部新增更新说明，称推广「将于太平洋时间 2027 年 1 月 8 日晚上 11:59 结束，而不是 2026 年 12 月 31 日」，总额最高 3,500 美元，每周 500 美元不变；页面没有标注更新日期（[帮助：推广额度]({{< relref "/docs/claude-duet/sources/official/2026-11-23-help-promotional-credit" >}}) 及其收录说明）。下列条款按 12-04 版：

- 金额：每周 500 美元，总额最多 3,500 美元；总额按已用掉的计，晚开始或某周没用完可能拿不到全额；未用完的每周失效、不累积，最后一周保留到太平洋时间 2027-01-08 23:59。周次按用户自己的每周重置周期。
- 资格：11-23 太平洋时间零点名单关闭前，同时拥有 Duet 和付费套餐的美国账号；个人套餐按账单国家，Team 按备案的账单国家。包含 Pro、Max、Ultra 与 Team，不含 Enterprise；政府及公共部门 Team、Anthropic 员工不符合。名单关闭后任何人都不能再加入。
- 范围：Duet 内的大部分工作，包括 Duet 自己任务中的编码，按标准 API 费率计；不覆盖 Cowork 会话、Duet 发起的 Claude Code 会话、fast mode、Claude Fable、需用量额度的长上下文。
- 顺序：先于套餐限额使用，每周额度用完后改用套餐限额；这项额度「绝不会开启用量额度」。
- 无需申领，分批发放，在网页版 设置 > 用量 中查看余额；无现金价值，Anthropic 可随时更改或终止。

推断：推广额度按标准 API 费率计价，每周 500 美元远超 Pro 每月 20 美元的订阅价，说明 Anthropic 愿意为美国的现有测试者承担相当于 API 价格的后台成本，以换取研究预览期间的使用数据；它只覆盖名单关闭前已在用的人，不是吸引新用户的手段。这也侧面说明套餐限额本身不够支撑常驻智能体的用量。

## 第三方的评价

- Chase Keating 的评分卡给 Duet「价格与准入」D，理由是候补名单只在少数国家开放，付费套餐只换来排队资格；同一张卡上 Tasks in Gemini 为 A、Muse 为 A−、Dots 为 B（[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})）。
- 12-02 的四款横评称 Duet「最适合经营小生意，前提是你能进去」，并指出欧盟只有 Dots 正式可用（[四款横评：谁值得付费]({{< relref "/docs/industry/sources/community/2026-12-02-dots-muse-duet-grok-bot-compared" >}})）。
- 其他产品在同一时期放宽了门槛：Tasks in Gemini 11-17 起免费，Dots 12-02 起随 Plus 20 美元全球开放（含欧洲），Duet 仍是候补预览（[四款横评：谁值得付费]({{< relref "/docs/industry/sources/community/2026-12-02-dots-muse-duet-grok-bot-compared" >}})、[UC Today 11-18]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}})）。各产品详见 [Dots：开放与价格]({{< relref "/docs/dots/analysis/access-pricing" >}})。

## 套餐更名与「Ultra」出现的时间

10 月 30 日，Anthropic 把 Max 5x 改名为 Max（每月 100 美元），Max 20x 改名为 Ultra（每月 200 美元），价格不变（[Alarcon：第一天]({{< relref "/docs/claude-duet/sources/community/2026-10-29-chris-alarcon-first-day" >}})、[LaoZhang：入门成本对比]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}})）。Claude 发布说明 2026-10-21 的条目写「面向 Pro 和 Max 套餐」（[发布说明]({{< relref "/docs/claude-duet/sources/official/2026-10-21-relnotes-claude-duet-research-preview" >}})），之后的官方页面写 Pro、Max 和 Ultra；TechRounder（10-22）、DEV Community（11-14）仍只写 Pro 与 Max（[TechRounder：信息防火墙]({{< relref "/docs/claude-duet/sources/community/2026-10-22-claude-duet-information-firewall" >}})、[DEV：先开口的控制权]({{< relref "/docs/claude-duet/sources/community/2026-11-14-devto-claude-duet-control" >}})）。

## 资料缺口

- 研究预览结束后的定价；是否单独收费或设专门档位。
- 帮助文档五国开放的原文与生效日期；印度 Team 公开测试、企业私有测试的官方说明；产品页 FAQ 与推广额度条款对 Team 的不同说法。
- 每档套餐能支撑多少晨报、巡检和任务的官方数据（目前只有用户自报）。
- 推广额度的实际使用情况、延长的原因；2027-01-08 之后的安排。
- 美国以外地区是否有推广额度或其他补偿。

## 主要资料

- 官方：[帮助：推广额度]({{< relref "/docs/claude-duet/sources/official/2026-11-23-help-promotional-credit" >}})（推广额度条款、Team 资格）、[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})（准入条件、用量、重置）、[学院教程：主动处理日常任务]({{< relref "/docs/claude-duet/sources/official/2026-11-30-use-claude-duet-proactively-handle-tasks" >}})（可用性取决于套餐与国家）、[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})、[发布说明]({{< relref "/docs/claude-duet/sources/official/2026-10-21-relnotes-claude-duet-research-preview" >}})
- 媒体：[Duet 印度上线]({{< relref "/docs/claude-duet/sources/media/2026-11-25-businessline-duet-india-team-beta" >}})（印度上线、Team 测试）、[The Verge 一周实测]({{< relref "/docs/claude-duet/sources/media/2026-11-13-theverge-claude-duet-hands-on" >}})、[UC Today 11-18]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}})（企业 IT 视角）
- 社区：[note.com：语音实务 14/17]({{< relref "/docs/claude-duet/sources/community/2026-12-01-duet-voice-office-test-14-17" >}})（五国、Team 口径不一）、[Jovin：重置 1 到 4 次]({{< relref "/docs/claude-duet/sources/community/2026-12-02-jovin-duet-usage-resets" >}})（印度注册、重置 1 到 4 次）、[Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}})（用量自报）、[Natalie Walls：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-13-natalie-walls-first-day" >}})、[Zapier 上手实测]({{< relref "/docs/claude-duet/sources/community/2026-11-04-zapier-what-is-claude-duet" >}})、[找找AI：一周邮箱]({{< relref "/docs/claude-duet/sources/community/2026-11-20-zhaozhaoai-duet-email-week" >}})（用量个例）、[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})（评分）、[七款智能体套餐对照]({{< relref "/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan" >}})、[四款横评：谁值得付费]({{< relref "/docs/industry/sources/community/2026-12-02-dots-muse-duet-grok-bot-compared" >}})、[Zoya Vasquez：同题三智能体]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})、[Alarcon：第一天]({{< relref "/docs/claude-duet/sources/community/2026-10-29-chris-alarcon-first-day" >}})、[DEV：先开口的控制权]({{< relref "/docs/claude-duet/sources/community/2026-11-14-devto-claude-duet-control" >}})、[TechRounder：信息防火墙]({{< relref "/docs/claude-duet/sources/community/2026-10-22-claude-duet-information-firewall" >}})
- 2026-12-05 补充：[六款智能体对照]({{< relref "/docs/industry/sources/community/2026-12-01-six-agents-compared-explained-ai" >}})（12-03 核查的五国口径）、[Top5Apps]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})（12-04 版仍写美国候补名单）；[帮助：推广额度]({{< relref "/docs/claude-duet/sources/official/2026-11-23-help-promotional-credit" >}}) 12-04 原文更新（推广延长、总额上调）。
- 2026-12-05 补充：[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})（11-29 仍写仅限美国，时点滞后）。
