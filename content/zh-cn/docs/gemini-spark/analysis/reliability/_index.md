---
title: "Gemini Spark：实际效果与可靠性"
linkTitle: "实际效果与可靠性"
weight: 120
analyzedAt: 2026-12-04
sourcesUntil: 2026-11-29
description: >
  Task（原 Spark）在 Google 生态内的整理、起草和定时简报上表现稳定；11-17 免费开放后的实测成功率明显高于 5–6 月，TechRadar 五项杂务全部完成。外部网站仍是主要障碍，常识与主动跟进弱于 Dots。各测评的排名从并列第一到中下游不等。
---

## 概要

- 强项是 Google 生态内的读和写：收件箱分拣、周报、行程、订阅汇总、退货核对、每日简报。AI Agents Library 中十项均分 8.7，与 Dots 的 8.8 接近；Lifehacker 认为深度 Gmail 集成「光这一点就值了」。
- 11 月的实测成功率明显提高：TechRadar 五项杂务（汽车保养、买充电线、退货、订餐、催问包裹）全部完成，每到关键步骤都停下请求批准；Techno360 用约五分钟比价五款手机并做成表格，还标出了信源冲突。
- 外部网站仍是主要障碍：5–6 月订寿司店、订 Airbnb 失败，10 月 WIRED 的午餐只点了一个春卷，11 月 Amazon 立刻拦截。官方承认部分网站上要用户点最后一个按钮。
- 常识与主动性弱：把同住男友当成「密友」，日程冲突没指出，30 分钟研究几分钟交卷；对照 Dots，早报质量持平，但 Dots 会主动发现没被要求的变化。
- 排名差异大：AI Agents Library 与 Dots 几乎持平；MarkTechPost 排第 3；Top5Apps 第 4；Enterpret 用户讨论统计 12 款中第 8，「完成任务」一项第 10。
- 已知的系统性故障只有 2026-10-13 至 10-16 的表格写入失败。官方没有公布完成率、出错率或可用性数据，只承认「没有消除所有错误」。

## 实测一览

| 测试 | 时间与条件 | 结果 | 资料 |
| --- | --- | --- | --- |
| WIRED 上手 | 2026-05 Beta 首周 | 派对行程细致到信用卡后四位；男友被写成「密友」；订寿司店触发验证码后失败 | [WIRED 上手]({{< relref "/docs/gemini-spark/sources/media/2026-05-29-wired-spark-hands-on" >}}) |
| The Verge 上手 | 2026-06-01，Ultra | 多项家务基本完成但有瑕疵；邮件提到不存在的报名表；Doc 无法共享给妻子 | [The Verge 上手]({{< relref "/docs/gemini-spark/sources/media/2026-06-01-verge-spark-hands-on" >}}) |
| The Verge 旅行规划 | 2026-06-02 | 「最详细、最个性化」的周末行程；预订 Airbnb 失败 | [The Verge 旅行规划]({{< relref "/docs/gemini-spark/sources/media/2026-06-02-verge-spark-trip-planning" >}}) |
| TechRadar Chrome 实测 | 2026-08，Chrome 内，Pro 或 Ultra | 四家零售商比价电视并加购物车；订好家庭出游的餐厅、备好门票；图书馆卡填到最终页；未见失败 | [TechRadar Chrome 实测]({{< relref "/docs/gemini-spark/sources/media/2026-08-05-gemini-spark-chrome-hands-on" >}}) |
| AI Agents Library | 2026-08，对照 Dots、Muse | 十项均分 8.7（Dots 8.8）；会后跟进 9.5 胜 Dots 的 7.0；做网页最弱（6.0） | [AI Agents Library 三方对照]({{< relref "/docs/industry/sources/community/2026-10-09-aiagentslibrary-dots-spark-muse" >}}) |
| WIRED 六款同测 | 2026-10-27 刊出，只共享 Gmail 和日历 | 晨间选题 5/5、午餐 1/5、日程冲突 1/5、度假行程 3/5、失眠检查 2/5 | [WIRED：六款智能体]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}}) |
| Techno360 | 2026-11，印度，AI Pro 账号 | 约五分钟比价五款 2 万卢比以下手机并建表，标出「3 年还是 4 年安全更新」的信源冲突；30 秒建好每日简报 | [Techno360 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-19-techno360-tasks-free-india" >}}) |
| TechRadar 五项实测 | 2026-11 免费开放后，未写档位 | 五项全部完成：保养预约获批后订好；找到两款合适的充电线可继续结账；退货表单预填后停下；约 10 分钟订好晚餐并额外订了下月几次；约 4 分钟发出包裹催问邮件 | [TechRadar 五项实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-20-gemini-tasks-free-five-jobs" >}}) |
| Lifehacker | 2026-11，疑在印度，未写档位 | 退订报告成功生成表格；几分钟汇总订阅并折算汇率；每日简报「效果很好」；价格监控中 Amazon 被拦、Croma 成功 | [Lifehacker 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-gemini-tasks-surprisingly-useful" >}}) |
| Dots 早报对照 | 2026-11，印度 | 同一早报质量持平，Task 从未漏发；Dots 一次延迟三小时，但会主动发现条款与价格变化 | [Dots 与 Tasks 早报实测]({{< relref "/docs/industry/sources/community/2026-11-24-dots-vs-gemini-tasks-real-world-test" >}}) |

## 做得好的：Google 生态内的整理和起草

AI Agents Library 的结论是，Spark 在工作位于 Google Workspace 时最强，Dots 擅长交付成品，「区分它们的是形态，而不是质量」（[AI Agents Library 三方对照]({{< relref "/docs/industry/sources/community/2026-10-09-aiagentslibrary-dots-spark-muse" >}})）。11 月的实测延续了这一点：TechRadar 的退货任务从 Gmail 找到订单、查退货政策并预填表单，包裹任务查两周的发货邮件再核对承运商网站（[TechRadar 五项实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-20-gemini-tasks-free-five-jobs" >}})）；Lifehacker 认为深度 Gmail 集成「光这一点就值了」，最适合「什么都用 Google」的人（[Lifehacker 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-gemini-tasks-surprisingly-useful" >}})）。Techno360 的比价中，Gemini 主动标出了两个来源对安全更新年限的说法冲突（[Techno360 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-19-techno360-tasks-free-india" >}})）。

## 做不好的：外部网站、常识、主动性

- **外部网站**：订寿司店失败（[WIRED 上手]({{< relref "/docs/gemini-spark/sources/media/2026-05-29-wired-spark-hands-on" >}})）；订 Airbnb 被网站挡住（[The Verge 旅行规划]({{< relref "/docs/gemini-spark/sources/media/2026-06-02-verge-spark-trip-planning" >}})）；DoorDash 午餐只给老板加了一个春卷，是该项「唯一真正失败」的一款（[WIRED：六款智能体]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})）；Amazon 立刻拦截（[Lifehacker 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-gemini-tasks-surprisingly-useful" >}})）。官方承认部分网站上 Gemini 会把屏幕交还用户点最后一个按钮（[免费开放博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-tasks-gemini-free" >}})）。
- **常识**：同住男友被写成「密友」（[WIRED 上手]({{< relref "/docs/gemini-spark/sources/media/2026-05-29-wired-spark-hands-on" >}})）；日程冲突没指出（[WIRED：六款智能体]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})）；邮件语气像业务同事（[The Verge 旅行规划]({{< relref "/docs/gemini-spark/sources/media/2026-06-02-verge-spark-trip-planning" >}})）。
- **主动性**：30 分钟研究几分钟交卷（[WIRED：六款智能体]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})）；对照 Dots，作者称「有些事 Dots 肯定做得更好」，例子是自发发现旧文条款更新和商品降价（[Dots 与 Tasks 早报实测]({{< relref "/docs/industry/sources/community/2026-11-24-dots-vs-gemini-tasks-real-world-test" >}})）；Lifehacker 称 Task「不是主动型智能体」（[Lifehacker 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-gemini-tasks-surprisingly-useful" >}})）。
- **效率**：TechRadar 和 Lifehacker 的作者都承认自己动手可能更快，Task 的价值在于派出去做和按时执行（[TechRadar 五项实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-20-gemini-tasks-free-five-jobs" >}})、[Lifehacker 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-gemini-tasks-surprisingly-useful" >}})）。

## 测评之间的分歧

| 测评 | Spark / Task 的位置 | 口径 | 资料 |
| --- | --- | --- | --- |
| AI Agents Library | 与 Dots 几乎持平 | 工作类任务，2026-08，作者自称不是受控实验 | [AI Agents Library 三方对照]({{< relref "/docs/industry/sources/community/2026-10-09-aiagentslibrary-dots-spark-muse" >}}) |
| WIRED 六款同测 | 多数任务落后，综合最佳为 Dots | 生活类任务，一天 | [WIRED：六款智能体]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}}) |
| MarkTechPost | 第 3，「Google Workspace 用户最容易的选择」 | 案头横评，口径早于免费开放 | [MarkTechPost 横评]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}}) |
| Top5Apps | 第 4（4.2 分） | 评测 | [Top5Apps]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}}) |
| Enterpret | 12 款中第 8（44.2 分），「完成任务」第 10；评价高于 Dots | 2026-08-31 至 11-01 的用户帖子统计，Spark 2,960 名发帖用户 | [Enterpret 用户偏好]({{< relref "/docs/industry/sources/community/2026-11-03-personal-ai-agents-users-prefer" >}}) |

推断：几份测评一致的地方是，Task 在用户自己的 Google 数据上整理、起草做得好，在 Google 之外的网站上完成动作容易失败；排名差异主要取决于偏工作还是偏生活。11 月 TechRadar 五项全部完成，比 5–6 月的实测好得多，可能与 Chrome 自动浏览、模型换代和确认流程有关，但三家 11 月实测都没写明是否在免费档上进行，Techno360 用的是 Pro。

## 故障与官方说法

- 2026-10-13 起多名用户报告写入 Google 表格失败，10-16 楼主回报后端回归已修复（[开发者论坛：表格写入失败]({{< relref "/docs/gemini-spark/sources/community/2026-10-13-google-dev-forum-sheets-blocked" >}})，详见[连接器]({{< relref "/docs/gemini-spark/analysis/connectors" >}})）。
- 官方博客称已测试但「没有消除所有错误」，任务可能无法完成或达不到预期，用户可以点踩反馈（[免费开放博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-tasks-gemini-free" >}})）；帮助页称计划运行时间是大致的，高流量时延迟（[帮助：计划]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-schedules" >}})）。
- 撤销 Gemini 在 Workspace 中的操作要用户点确认信息中的链接，到对应服务里改（[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})）。

## 资料缺口

- 官方的完成率、出错率、可用性数据或状态页。
- 明确在免费档（Hydrogen）上做的实测；Neon、Carbon 与 Hydrogen 的效果对比。
- 短信、邮件、电话、付款、Mac computer use 等 11 月新功能的独立实测。
- 计划和监控的长期实测；用户自己的实测（`exploration/` 为空）。

## 主要资料

- 官方：[免费开放博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-tasks-gemini-free" >}})、[帮助：计划]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-schedules" >}})、[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})。
- 媒体：[WIRED 上手]({{< relref "/docs/gemini-spark/sources/media/2026-05-29-wired-spark-hands-on" >}})、[The Verge 上手]({{< relref "/docs/gemini-spark/sources/media/2026-06-01-verge-spark-hands-on" >}})、[The Verge 旅行规划]({{< relref "/docs/gemini-spark/sources/media/2026-06-02-verge-spark-trip-planning" >}})、[TechRadar Chrome 实测]({{< relref "/docs/gemini-spark/sources/media/2026-08-05-gemini-spark-chrome-hands-on" >}})、[Techno360 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-19-techno360-tasks-free-india" >}})、[TechRadar 五项实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-20-gemini-tasks-free-five-jobs" >}})、[Lifehacker 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-gemini-tasks-surprisingly-useful" >}})；[WIRED：六款智能体]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})、[MarkTechPost 横评]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})。
- 社区：[开发者论坛：表格写入失败]({{< relref "/docs/gemini-spark/sources/community/2026-10-13-google-dev-forum-sheets-blocked" >}})；[AI Agents Library 三方对照]({{< relref "/docs/industry/sources/community/2026-10-09-aiagentslibrary-dots-spark-muse" >}})、[Top5Apps]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})、[Enterpret 用户偏好]({{< relref "/docs/industry/sources/community/2026-11-03-personal-ai-agents-users-prefer" >}})、[Dots 与 Tasks 早报实测]({{< relref "/docs/industry/sources/community/2026-11-24-dots-vs-gemini-tasks-real-world-test" >}})。
