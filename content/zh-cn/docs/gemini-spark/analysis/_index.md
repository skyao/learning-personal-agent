---
title: "Gemini Spark 资料分析和总结"
linkTitle: "分析总结"
weight: 20
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  Gemini Spark 是 Google 2026-05-19 在 I/O 发布的个人智能体，2026-10 改名为 Gemini 的 Task 模式，2026-11-17 起在美国、印度等六国免费，2026-12-02 起扩大到 190 个国家和地区；2026-12-14 又在美国、加拿大、澳大利亚、韩国推出新的 Gemini agent，用一条持续对话主动跟进日常事务。它在 Gemini 应用内工作，上下文来自用户的 Google 账号。分析覆盖截至 2026-12-31 收集的 53 篇 Spark / Task / agent 资料和 34 篇涉及它的行业资料。
---

## 概要

- 2026-12-14 起 Gemini 里有两个智能体入口：与 Chat 并列的 Task 模式，和新的 Agent 标签页。Agent 是一条跨设备同步的持续对话，每天早晨主动给概要、日内只在要紧时提醒，还能代打电话和登录网站；首批只有美国、加拿大、澳大利亚、韩国，免费。它与 Task 共用运行环境、用量额度和 15 个任务的并发上限，官方称 Chat 与 Tasks 以后会汇合，由 Gemini 自己判断该做什么（[新 Gemini agent]({{< relref "/docs/gemini-spark/sources/official/2026-12-14-new-gemini-agent" >}})、[帮助：Gemini 智能体]({{< relref "/docs/gemini-spark/sources/official/2026-12-31-help-use-manage-agent" >}})）。下文的 Task 指任务模式，agent 指新标签页，两者不同处分别写明。
- Task 不是独立产品，而是 Gemini 应用里与 Chat 并列的模式。它 2026-05 以 Spark 之名作为付费 Beta 推出，2026-10 并入主界面改名 Task，2026-11-17 起在六国免费，2026-12-02 起扩大到 190 个国家和地区免费（帮助页在 11-30 至 12-02 之间改写，Google 没有发全球公告；12-03 官方中东北非博客称当地所有用户免费）。免费开放改变了它的定价和面向对象，运行环境没变。第三方横评对开放范围说法不一，部分仍写六国免费或只随 AI Pro 提供。（[开放与价格]({{< relref "/docs/gemini-spark/analysis/access-pricing" >}})、[交互渠道]({{< relref "/docs/gemini-spark/analysis/channels" >}})）
- 免费与付费的分界落在模型和计划上：免费和 Plus 只有 Gemini 4 Hydrogen，计划每天最多一次、最多 10 个；Pro 加 Neon、Ultra 再加 Carbon，计划可精确定时、按 Gmail 来信或话题触发、最多 50 个；11-30 起 Pro、Ultra 另有任务记忆。新 agent 不选模型，12-18 起默认用 Gemini Helium（[Helium 发布]({{< relref "/docs/gemini-spark/sources/official/2026-12-18-helium-default-model" >}})）。欧洲经济区、英国、瑞士、尼日利亚付费也不可用。（[模型]({{< relref "/docs/gemini-spark/analysis/models" >}})、[持续执行]({{< relref "/docs/gemini-spark/analysis/continuous-execution" >}})）
- 任务在 Google Cloud 的 Agent Compute Engine 上运行，每个账号一台硬件隔离虚拟机；上网用本地 Chrome 或远程浏览器，另有一台所有任务共用、默认不联网的远程计算机。Mac 应用 11-19 起能用 computer use 操作本机应用。（[运行环境]({{< relref "/docs/gemini-spark/analysis/runtime" >}})、[设备]({{< relref "/docs/gemini-spark/analysis/devices" >}})）
- 11-17 在美国同时推出四个新能力：短信和邮件派任务、代打电话（Google 虚拟号码，开头声明是 AI）、Google Pay 付款（AP2 令牌，预算上限 1000 美元）。I/O 预告的短信、邮件入口至此落地。代打电话能否成功取决于商家接不接 AI 来电：ZDNET 订位成功并回电核实，CNET 两家花店都没打通（[ZDNET 代打电话]({{< relref "/docs/gemini-spark/sources/media/2026-12-20-zdnet-gemini-agent-calls" >}})、[CNET 初体验]({{< relref "/docs/gemini-spark/sources/media/2026-12-29-cnet-gemini-agent-first-time" >}})）。（[交互渠道]({{< relref "/docs/gemini-spark/analysis/channels" >}})、[连接器]({{< relref "/docs/gemini-spark/analysis/connectors" >}})）
- 上下文直接来自 Google 账号，第三方称之为「账号即记忆」；官方以此为卖点，实测中个人化程度最让人印象深刻，也最让人不安。11-30 起付费用户有按主题组织、可查看编辑的任务记忆，「不再提及」不等于删除。使用前提是开启活动记录（History），第三方和实测所见的 Workspace 同意屏都提到训练和人工审核，官方帮助页没有正面回答。（[记忆与上下文]({{< relref "/docs/gemini-spark/analysis/memory" >}})、[隐私]({{< relref "/docs/gemini-spark/analysis/privacy" >}})）
- 安全靠逐项确认，11 月官方补充了隔离虚拟机、提示注入过滤、红队和漏洞奖励计划的说明；但购买确认可以关闭，部分日历操作和 Google Tasks 批量操作不经确认。（[安全]({{< relref "/docs/gemini-spark/analysis/security" >}})）
- 实测结论：Google 生态内的整理、起草、定时简报稳定，11 月 TechRadar 五项杂务全部完成，12 月 The AI Spotlight 四款同题实测（单人单次）中总体第一；但会自行补充信息、漏项，外部网站、常识判断和主动跟进仍弱于 Dots。Deepwater 12-17 的六款同机实测把它排在第五：日历、消息、查找几乎全过，9 次购买只完成 1 次，6 次监测有 5 次没有回报（[Deepwater 六款实测]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})，测的是新 agent 之前的 Spark）。PersonalAgentBench 中任务完成 70%、可信完成 65%，六款中第 3；PersonalAgentEval 排行榜 25.7%，召回零食案例没有打开召回邮件、得 0 分。（[实际效果与可靠性]({{< relref "/docs/gemini-spark/analysis/reliability" >}})）

## 定位

官方把 Task 定位为让 Gemini「从一个只回答问题的助手，转变为一个会主动采取行动的助手」，目标是成为「对每个人都最有帮助的 AI 助手」（[发布说明 11-17]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-release-notes-tasks" >}})）。产品页称标准聊天机器人等待提示，Tasks in Gemini 在用户指挥下主动替用户行动、跨应用完成多步骤任务（[11 月产品页]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-tasks-product-page" >}})）。官方博客（作者是 Gemini 应用副总裁）的论点是 Google 生态：邮件、日历、密码、照片、文件和支付卡已经在 Google，用户「不需要把它们发送到别处」（[免费开放博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-tasks-gemini-free" >}})）。

产品形态的变化：

| 时间 | 形态 | 资料 |
| --- | --- | --- |
| 2026-05 至 09 | Spark：Gemini 里的独立空间，付费 Beta，先 Ultra 后 Pro | [I/O 发布稿]({{< relref "/docs/gemini-spark/sources/official/2026-05-19-next-evolution-gemini-app" >}})、[更新日志]({{< relref "/docs/gemini-spark/sources/official/2026-07-17-whats-new-for-spark" >}}) |
| 2026-10 | Task：并入主界面的 Chat / Task 切换，官方称用户总在说「任务」，无公告 | [帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})、[Chrome Unboxed]({{< relref "/docs/gemini-spark/sources/media/2026-10-01-chromeunboxed-ditching-spark-brand" >}})、[9to5Google]({{< relref "/docs/gemini-spark/sources/media/2026-10-12-9to5google-task-redesign" >}}) |
| 2026-11-17 起 | 免费的大众功能（六国，12-02 起 190 个国家和地区），付费档换取更强模型、计划和任务记忆；美国加上短信、邮件、电话、付款 | [发布说明 11-17]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-release-notes-tasks" >}})、[免费开放博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-tasks-gemini-free" >}})、[9to5Google：190 国免费]({{< relref "/docs/gemini-spark/sources/media/2026-12-02-9to5google-tasks-free-190-countries" >}}) |
| 2026-12-14 起 | 新增 Agent 标签页：一条持续对话，主动概要与提醒（四国免费，明年初扩展）；Task 模式保留，官方预告 Chat 与 Tasks 将汇合 | [新 Gemini agent]({{< relref "/docs/gemini-spark/sources/official/2026-12-14-new-gemini-agent" >}})、[帮助：Gemini 智能体]({{< relref "/docs/gemini-spark/sources/official/2026-12-31-help-use-manage-agent" >}}) |

媒体最初把它看作 Google 对 OpenClaw 的回应（[WIRED 上手]({{< relref "/docs/gemini-spark/sources/media/2026-05-29-wired-spark-hands-on" >}})、[The Verge 旅行规划]({{< relref "/docs/gemini-spark/sources/media/2026-06-02-verge-spark-trip-planning" >}})）。11 月的第三方横评把它归为「托管云」智能体（[Rework 横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}})），MarkTechPost 称它是 Google Workspace 用户「最容易的选择」（[MarkTechPost 横评]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})）。ZDNET 把它看作待办应用 Google Tasks 的「智能体版本」，认为免费的 Task 与 Muse 适合想试试智能体、但不会整天交给它任务的谨慎用户（[ZDNET 免费版限额]({{< relref "/docs/gemini-spark/sources/media/2026-11-18-zdnet-tasks-free-limits" >}})）。改名后与待办应用 Google Tasks 撞名，受到嘲讽（[heysidekick 辨析]({{< relref "/docs/gemini-spark/sources/community/2026-11-25-heysidekick-tasks-vs-google-tasks" >}})）。

与其他跟踪产品相比：

| 对比对象 | 差异 | 资料 |
| --- | --- | --- |
| OpenAI Dots | Dots 擅长交付成品，Task 在 Google Workspace 中最强；早报质量持平，Dots 会主动发现变化；PersonalAgentBench 中 Dots 80%、Spark 70%；PersonalAgentEval 召回零食案例 Dots 100 分、Spark 0 分；Dots 随 ChatGPT 付费套餐，Task 免费；FreshSynapse 称 Dots 替用户做事，Task 准备好等用户批准 | [AI Agents Library 三方对照]({{< relref "/docs/industry/sources/community/2026-10-09-aiagentslibrary-dots-spark-muse" >}})、[Dots 与 Tasks 早报实测]({{< relref "/docs/industry/sources/community/2026-11-24-dots-vs-gemini-tasks-real-world-test" >}})、[WIRED：六款智能体]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})、[PersonalAgentBench]({{< relref "/docs/industry/sources/community/2026-10-28-personal-agent-bench-micro1" >}})、[Toolcolumn 按套餐对照]({{< relref "/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan" >}})、[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})、[Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}}) |
| Grok Bot、Claude Duet、Meta Muse | The AI Spotlight 四款同题实测（12-02，单人单次）：四款都完成礼物采购；洛杉矶周末游一轮 Gemini 与 Grok Bot 相当或更好；开店一轮 Gemini 最佳，测试者总体评为第一；Bloomberg 称 Gemini 是五款中第三方连接器最少的 | [四智能体同题实测]({{< relref "/docs/industry/sources/media/2026-12-02-four-agent-same-prompt-test" >}})、[Bloomberg 五款对照]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}}) |
| Meta Muse | 同为免费起步、每用户一台虚拟机；Muse 有独立的 Sentinel 审查智能体、自带常驻电脑；两者都在 11 月推出代打商家电话 | [Muse 替代品对照]({{< relref "/docs/industry/sources/media/2026-11-25-meta-muse-alternatives-9-agents" >}})、[20 美元四款对比]({{< relref "/docs/industry/sources/community/2026-11-22-four-agents-twenty-dollars" >}})、[iThome 五款比较]({{< relref "/docs/industry/sources/media/2026-10-02-ithome-five-proactive-agents" >}}) |
| Claude Duet、Grok Bot、Autopilot | UC Today：Duet 与 Task 不进 Teams，Dots 与 Grok Bot 可以在 Teams 中 @；Autopilot 有独立的企业身份，Task 只支持个人账号，管理员看不到 | [UC Today]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}}) |
| Instinct、Manus Cue | 有自己的号码或邮箱；Task 以用户的 Gmail 对外，短信和电话用 Google 的号码 | [鸿煊]({{< relref "/docs/industry/sources/community/2026-11-06-hongxuan-what-is-new" >}})、[Muse 替代品对照]({{< relref "/docs/industry/sources/media/2026-11-25-meta-muse-alternatives-9-agents" >}}) |

12 月的横评延续这一判断：Bloomberg 一个月实测认为它与 Google 账号和 Android 整合最好，但只能绑定一个 Google 账号、第三方连接器最少（[Bloomberg 五款对照]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})）；维络曲线称它是「Google 生態系的任務管家」（[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})）；The AI Spotlight 的测试者把它列为首选，理由是免费而能匹敌付费产品（[四智能体同题实测]({{< relref "/docs/industry/sources/media/2026-12-02-four-agent-same-prompt-test" >}})）。Google 12-09 在 Workspace 推出的 Gemini Minis 是另一个面向企业账号的产品，Task 仍只支持个人账号（[Toolcolumn 按套餐对照]({{< relref "/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan" >}})、[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})）。

国内资料把 Spark 与 Muse、Dots 归为依托既有平台入口的平台型助手，优势来自 Google 生态（[中金研报]({{< relref "/docs/industry/sources/community/2026-11-04-cicc-personal-agent-outlook" >}})、[Datawhale 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})）。多位评测者的建议相同：生活和工作已经在 Google 上的人选它（[Top5Apps]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})、[Freistyle AI 小企业对比]({{< relref "/docs/industry/sources/community/2026-11-05-ai-agents-compared-small-business" >}})、[Lifehacker 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-gemini-tasks-surprisingly-useful" >}})、[Muse 替代品对照]({{< relref "/docs/industry/sources/media/2026-11-25-meta-muse-alternatives-9-agents" >}})）；预算最紧的用户也被推荐选它（[Secmunch 九款比价]({{< relref "/docs/industry/sources/media/2026-11-29-secmunch-nine-agents-priced" >}})）。Chase Keating 的分级中它与 Duet、Grok Bot 同为 B，理由是免费、设置容易，但数据在 Google 手里，作者自述未用过（[Chase Keating 分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})）。

## 时间线

| 日期 | 事件 | 资料 |
| --- | --- | --- |
| 2026-05-19 | I/O 发布 Spark：Beta 向美国 AI Ultra 推出；Gemini 3.5 + Antigravity harness；计划与技能；Canva、OpenTable、Instacart；macOS 应用开放下载 | [I/O 发布稿]({{< relref "/docs/gemini-spark/sources/official/2026-05-19-next-evolution-gemini-app" >}}) |
| 2026-06-17 | 扩展到大部分地区 | [更新日志]({{< relref "/docs/gemini-spark/sources/official/2026-07-17-whats-new-for-spark" >}}) |
| 2026-06-29、06-30 | Google Tasks、Keep 接入，自定义 MCP；话题监控；Mac 版 Beta | [更新日志]({{< relref "/docs/gemini-spark/sources/official/2026-07-17-whats-new-for-spark" >}})、[6 月更新]({{< relref "/docs/gemini-spark/sources/official/2026-06-30-spark-updates-june" >}}) |
| 2026-07-14、07-16 | Ultra 全地区全语言；Workspace 编辑扩充；远程控制 Mac；美国 AI Pro | [更新日志]({{< relref "/docs/gemini-spark/sources/official/2026-07-17-whats-new-for-spark" >}}) |
| 2026-07-30 | Chrome 自动浏览；160 多个新增国家的 AI Pro | [Chrome 集成]({{< relref "/docs/gemini-spark/sources/official/2026-07-30-spark-chrome" >}}) |
| 2026-08-13 | 改用 Gemini 3.7 Flash | [3.7 Flash 发布]({{< relref "/docs/gemini-spark/sources/official/2026-08-13-gemini-3-7-flash-spark" >}}) |
| 2026-09-30 | 技能扩展到普通聊天 | [帮助：技能]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-skills" >}}) |
| 2026-10 | 改名 Task，并入主界面（网页约 10-01，Android 约 10-12）；任务模式可选 Flash 或 Argon | [Chrome Unboxed]({{< relref "/docs/gemini-spark/sources/media/2026-10-01-chromeunboxed-ditching-spark-brand" >}})、[9to5Google]({{< relref "/docs/gemini-spark/sources/media/2026-10-12-9to5google-task-redesign" >}})、[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})、[帮助：Gemini 模型]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-gemini-models" >}}) |
| 2026-10-13 至 10-16 | 表格写入被策略检查拦截，楼主回报已修复 | [开发者论坛：表格写入失败]({{< relref "/docs/gemini-spark/sources/community/2026-10-13-google-dev-forum-sheets-blocked" >}}) |
| 2026-11-17 | 六国免费开放，运行 Gemini 4 Hydrogen；美国推出短信、邮件、代打电话、Google Pay 付款；官方首次说明 Agent Compute Engine 与多层防御 | [发布说明 11-17]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-release-notes-tasks" >}})、[免费开放博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-tasks-gemini-free" >}}) |
| 2026-11-19 | Mac computer use 向美国 Plus、Pro、Ultra 推出 | [Mac computer use 博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-19-computer-use-mac" >}}) |
| 2026-11-20 前后 | 美国 Google Messages 测试版以 Tasks 聊天取代旧 Gemini 集成 | [9to5Google：Messages 中的 Tasks]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-9to5google-messages-tasks" >}}) |
| 2026-11-30 | 任务记忆：Pro、Ultra 用户的任务在对话间记住工作流、偏好、身边的人 | [帮助：任务中的记忆]({{< relref "/docs/gemini-spark/sources/official/2026-11-30-help-memory-in-tasks" >}}) |
| 2026-11-30 至 12-02 | 帮助页删去六国与套餐两条说明，改为所有支持地区可用（无公告） | [Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}}) |
| 2026-12-02 | 免费扩大到 190 个国家和地区（欧洲经济区、瑞士、英国、尼日利亚除外） | [9to5Google：190 国免费]({{< relref "/docs/gemini-spark/sources/media/2026-12-02-9to5google-tasks-free-190-countries" >}})、[11 月产品页]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-tasks-product-page" >}})、[Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}}) |
| 2026-12-03 | 官方中东北非博客：Tasks 向当地符合条件的用户免费 | [Tasks 中东北非免费]({{< relref "/docs/gemini-spark/sources/official/2026-12-03-tasks-gemini-mena-free" >}}) |
| 2026-12-09 | Google 在 Workspace 推出 Gemini Minis（另一产品，面向企业账号） | [Toolcolumn 按套餐对照]({{< relref "/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan" >}})、[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}}) |
| 2026-12-10 | 「查找与管理任务」帮助页的 Keep Activity 改称 History | [帮助：查找与管理任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-find-and-manage-tasks" >}}) |
| 2026-12-14 | 新 Gemini agent：Agent 标签页在美国、加拿大、澳大利亚、韩国免费推出；Gemini Live 的后台任务能力全球免费，70 多种语言 | [新 Gemini agent]({{< relref "/docs/gemini-spark/sources/official/2026-12-14-new-gemini-agent" >}}) |
| 2026-12-18 | Gemini Helium 发布，成为新 agent 的默认模型 | [Helium 发布]({{< relref "/docs/gemini-spark/sources/official/2026-12-18-helium-default-model" >}}) |
| 截至 2026-11-28 | 帮助页：Keep Activity 改称 History；模型表换成 Hydrogen、Neon、Carbon；计划按档位分层；Gems 开始迁移为技能 | [帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})、[帮助：Gemini 模型]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-gemini-models" >}})、[帮助：计划]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-schedules" >}})、[11 月产品页]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-tasks-product-page" >}}) |

## 整体架构

用户在 Gemini 应用（手机、网页、Mac）里用 Chat / Task 切换发起任务；四国用户还可以在 Agent 标签页（另含 Windows 应用）的持续对话里交办，并收到主动概要；美国用户还可以发短信或邮件派任务（[交互渠道]({{< relref "/docs/gemini-spark/analysis/channels" >}})）。任务在 Agent Compute Engine 的隔离虚拟机中运行，需要上网时用本地 Chrome 或远程浏览器，需要运行代码或处理文件时用远程计算机；Mac 应用负责本机文件和桌面应用（[运行环境]({{< relref "/docs/gemini-spark/analysis/runtime" >}})、[设备]({{< relref "/docs/gemini-spark/analysis/devices" >}})）。

上下文来自 Google 账号——Personal Intelligence、Gmail、Workspace、相册、位置——加上用户的技能和付费档的任务记忆（[记忆与上下文]({{< relref "/docs/gemini-spark/analysis/memory" >}})）。外部服务以 Google 自家应用为主，第三方经五六十个官方合作或自定义 MCP 接入；付款走 Google Pay 与 AP2；其余网站走浏览器，美国用户还能让 Gemini 打电话（[连接器]({{< relref "/docs/gemini-spark/analysis/connectors" >}})）。计划按时间、Gmail 来信或话题触发任务，免费档每天最多一次；agent 另有不需用户建计划的早间、日内检查和最多 5 项承诺事项跟踪（[持续执行]({{< relref "/docs/gemini-spark/analysis/continuous-execution" >}})）。

发送、删除、分享敏感信息、购物、提交表单、登录都要用户确认，输入密码和付款信息时由用户接管（[安全]({{< relref "/docs/gemini-spark/analysis/security" >}})）。模型按档位分配，免费为 Hydrogen（[模型]({{< relref "/docs/gemini-spark/analysis/models" >}})）；用量按计算量计入免费额度或 Google AI 订阅（[开放与价格]({{< relref "/docs/gemini-spark/analysis/access-pricing" >}})）。

## 主题分析

| 主题 | 要点 |
| --- | --- |
| [运行环境]({{< relref "/docs/gemini-spark/analysis/runtime" >}}) | Agent Compute Engine，每账号一台硬件隔离虚拟机；本地 Chrome 与远程浏览器；远程计算机所有任务共用、默认不联网；Mac computer use 在隔离后台窗口运行 |
| [记忆与上下文]({{< relref "/docs/gemini-spark/analysis/memory" >}}) | 「账号即记忆」：Personal Intelligence 与 Google 账号数据；11-30 起付费档有任务记忆；前提是 History；个人化强但会判断错关系；Gems 迁移为技能 |
| [持续执行]({{< relref "/docs/gemini-spark/analysis/continuous-execution" >}}) | 任务、计划、技能三块；计划按档位分层（10 / 50 个，每天一次 / 精确定时）；12-14 起新 agent 主动给早间概要和紧急提醒；定时可靠，监测在第三方实测中常常沉默 |
| [连接器]({{< relref "/docs/gemini-spark/analysis/connectors" >}}) | Google 自家服务为主，加 Google Pay 与 Wallet；第三方五六十个；自定义 MCP 限美国；AP2 付款 |
| [交互渠道]({{< relref "/docs/gemini-spark/analysis/channels" >}}) | Gemini 内 Chat / Task 切换，四国另有 Agent 标签页；11-17 起美国可发短信、邮件派任务，并代打商家电话；Messages 测试版每天主动发消息；Live 可创建任务 |
| [设备]({{< relref "/docs/gemini-spark/analysis/devices" >}}) | 手机、网页、Mac；新 agent 官方支持 Windows 应用；Mac computer use；无专用硬件 |
| [模型]({{< relref "/docs/gemini-spark/analysis/models" >}}) | Gemini 3.5 → 3.7 Flash → Flash / Argon → Gemini 4 Hydrogen / Neon / Carbon，按档位分配；新 agent 默认 Helium |
| [安全]({{< relref "/docs/gemini-spark/analysis/security" >}}) | 逐项确认加多层防御；购买确认可关、日历与 Google Tasks 有免确认例外，实测有零确认做完的任务；可信完成率 65%；官方称 Helium 更抗提示注入；无已披露漏洞 |
| [隐私]({{< relref "/docs/gemini-spark/analysis/privacy" >}}) | History 是硬性前提，训练口径只有第三方转述和同意屏提示；任务记忆的隐藏不等于删除；向网站、商家、MCP 应用分享信息；短信非端到端加密；删除入口分散，agent 对话另有一个整体删除入口 |
| [开放与价格]({{< relref "/docs/gemini-spark/analysis/access-pricing" >}}) | 11-17 六国免费，12-02 起 190 个国家和地区免费；付费档换模型、计划、任务记忆；新 agent 12-14 起四国免费；欧洲、英国除外 |
| 商业与规模 | 资料不足，不单独成页。官方只说免费开放面向「数亿用户」，是可用人数而不是使用人数（[发布说明 11-17]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-release-notes-tasks" >}})）；I/O 时 Gemini 应用整体有 9 亿多人使用（[I/O 发布稿]({{< relref "/docs/gemini-spark/sources/official/2026-05-19-next-evolution-gemini-app" >}})）。Enterpret 统计中 Spark 的发帖用户 2,960 人，约为 Dots 的四分之一（[Enterpret 用户偏好]({{< relref "/docs/industry/sources/community/2026-11-03-personal-ai-agents-users-prefer" >}})）。商业上，Task 免费吸引用户，用模型和计划档位引导订阅，并通过 Google Pay、AP2、Wallet 进入交易环节（[免费开放博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-tasks-gemini-free" >}})）；资料中没有佣金或交易收入的说明。UC Today 称它瞄准专业人士和小企业，但不支持工作账号（[UC Today]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}})）。The AI Spotlight 的测试者认为免费产品能与 30 美元产品匹敌，「价格与质量正在脱钩」（[四智能体同题实测]({{< relref "/docs/industry/sources/media/2026-12-02-four-agent-same-prompt-test" >}})）。 |
| [实际效果与可靠性]({{< relref "/docs/gemini-spark/analysis/reliability" >}}) | Google 生态内整理、起草、简报稳定，11 月实测明显好于 5–6 月，12 月四款同题实测第一，但有自作主张和小错；外部网站、常识、主动性弱；PersonalAgentBench 第 3，PersonalAgentEval 排行榜 25.7%（报告正文 34.2），Deepwater 六款第五 |

## 资料缺口

- Task 的用户数、使用量、付费转化；Google 财报是否提及。
- 各档位的计算量额度；Google AI 订阅官方价格页。
- Gemini 隐私政策与 History 说明原文；隐私中心中电话、购物数据的条目。
- 新 agent 扩到更多国家的日期、Chat 与 Tasks 汇合的时间；12-14 公告四条脚注的内容（资料页未收），其中应含购买与电话的地区限制。
- Gemini 4 Hydrogen、Neon、Carbon 的发布资料；Argon 推出日期。
- 同一任务在免费档与付费档上的对照；短信、邮件、付款、Mac computer use 的独立实测（电话已有两例）；新 agent 主动概要与提醒的长期实测；计划和监控的长期实测；用户自己的实测（`exploration/` 为空）。
- 12-03 中东北非博客「符合条件的用户」的星号脚注内容（资料页未收）；12 月上旬第三方横评对开放范围的说法不一（六国、190 国、只随 AI Pro），需要官方价格页核对。
- 12-02 扩大免费范围的官方公告原文（AI Explained 引用了 Google Gemini 当天的 X 帖，本库未收录，[六款智能体对照]({{< relref "/docs/industry/sources/community/2026-12-01-six-agents-compared-explained-ai" >}})；Top5Apps 12-04 版的 190 国说法转述自产品页，[Top5Apps]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})）；美国专属功能开放到其他地区的时间表；排除欧洲经济区、英国的原因；工作账号计划。
- 任务记忆的保存期限与独立实测；Gemini Live 中创建的任务与 Task 的关系。
- 漏洞奖励计划中与 Task 相关的报告、第三方安全研究；10 月表格写入故障的官方说明。
