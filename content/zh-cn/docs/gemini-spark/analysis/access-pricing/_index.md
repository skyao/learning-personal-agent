---
title: "Gemini Spark：开放与价格"
linkTitle: "开放与价格"
weight: 100
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  Task（原 Spark）2026-11-17 起在美国、印度等六国免费，2026-12-02 起扩大到 190 个国家和地区免费，只有欧洲经济区、英国、瑞士、尼日利亚不可用；2026-12-14 推出的新 Gemini agent 同样免费，但首批只有美国、加拿大、澳大利亚、韩国；付费档（Plus、Pro、Ultra）换来更强的模型、更多更精确的计划、任务记忆、Mac computer use 和更高用量。
---

## 概要

- 两步从付费 Beta 变成免费：5 月只给美国 Ultra，7 月扩到 160 多个国家的 Pro；2026-11-17 美国、印度、加拿大、澳大利亚、日本、韩国六国免费；2026-12-02 起 190 个国家和地区免费。欧洲经济区、英国、瑞士、尼日利亚始终不可用，付费也不行。
- 12-02 的扩大是帮助页在 11-30 至 12-02 之间的改动，Google 没有发公告，11-17 的公告和发布说明仍写六国（据 Plain AI Daily 的快照对比）；官方 12-03 另发中东北非博客，称该地区所有 Gemini 用户免费。第三方口径因此分裂：Bloomberg（12-09）、FreshSynapse（12-03）写 190 国免费，UseWhichTool（12-08 版）仍写六国，维络曲线 12-19 版已由六国更正为 190 国，Toolcolumn（12-11 版）仍写只随 Pro、Ultra 提供。
- 新 agent（Agent 标签页）12-14 起在美国、加拿大、澳大利亚、韩国免费逐步推出，明年初扩到更多国家，比 Task 的 190 国窄得多；除了 Task 的三条准入条件，还要开启任务、连接 Google Workspace。用量与 Task 共用，更高档位有更高限额和更频繁的主动更新。
- Task 的准入只剩三条：18 岁以上、个人 Google 账号（工作和学校账号不可用）、开启 History。
- 付费档换来的是模型、计划精度和若干功能：免费与 Plus 只有 Hydrogen，计划每天最多一次、最多 10 个；Pro 加 Neon，计划可精确定时、有 Gmail 与话题监控、最多 50 个；Ultra 再加 Carbon。任务记忆只给 Pro、Ultra；Mac computer use 给美国的 Plus 以上订阅者。
- 用量按计算量计，Gemini 应用的额度每 5 小时刷新、另有每周上限，付费档是免费档的倍数（Plus 2 倍、Pro 4 倍），绝对额度不公开。ZDNET 称免费版单次最多 5 小时。
- 短信、邮件、Google Pay 付款、自定义 MCP 只在美国。代打电话 11-17 推出时也只在美国，12-14 之后维络曲线写作美国、加拿大、澳大利亚、新西兰，官方依据未收。
- 价格口径：Plus 每月 4.99 美元，Pro 19.99 美元，Ultra 99.99 美元起。对照之下，Dots 11-18 时还要每月 100 美元的 ChatGPT Pro，Duet 付费计划 20 美元起；ZDNET 称 Task 与 Muse 是大厂个人智能体里最便宜的两个。

## 开放时间线

| 日期 | 变化 | 资料 |
| --- | --- | --- |
| 2026-05-19 | I/O 宣布：受信测试者先用，下周以 Beta 向美国 AI Ultra 推出 | [I/O 发布稿]({{< relref "/docs/gemini-spark/sources/official/2026-05-19-next-evolution-gemini-app" >}}) |
| 2026-06-17 | 扩展到大部分地区（澳大利亚、加拿大、欧洲经济区、香港、印度、日本、尼日利亚、韩国、瑞士、英国除外） | [更新日志]({{< relref "/docs/gemini-spark/sources/official/2026-07-17-whats-new-for-spark" >}}) |
| 2026-07-14 | Ultra 全地区全语言（欧洲经济区、尼日利亚、瑞士、英国除外） | [更新日志]({{< relref "/docs/gemini-spark/sources/official/2026-07-17-whats-new-for-spark" >}}) |
| 2026-07-16 | 美国 AI Pro，英语 | [更新日志]({{< relref "/docs/gemini-spark/sources/official/2026-07-17-whats-new-for-spark" >}}) |
| 2026-07-30 | 160 多个新增国家的 AI Pro | [Chrome 集成]({{< relref "/docs/gemini-spark/sources/official/2026-07-30-spark-chrome" >}}) |
| 2026-10-11 | 产品页快照：面向部分国家 18 岁以上的 Pro 和 Ultra 订阅者「以及部分企业用户」，与帮助页工作或学校账号不可用不一致 | [10 月产品页]({{< relref "/docs/gemini-spark/sources/official/2026-10-11-spark-product-page" >}}) |
| 2026-10 | 改名 Task，仍需 Pro 或 Ultra | [9to5Google]({{< relref "/docs/gemini-spark/sources/media/2026-10-12-9to5google-task-redesign" >}}) |
| 2026-11-17 | 美国、印度、加拿大、澳大利亚、日本、韩国免费，运行 Gemini 4 Hydrogen；其他地区仍需 Pro 或 Ultra；短信、邮件、Google Pay、代打电话在美国推出 | [发布说明 11-17]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-release-notes-tasks" >}})、[免费开放博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-tasks-gemini-free" >}}) |
| 2026-11-19 | Mac computer use 向美国 Plus、Pro、Ultra 推出 | [Mac computer use 博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-19-computer-use-mac" >}}) |
| 2026-12-02 | 免费扩大到 190 个国家和地区；帮助页不再分免费六国与订阅地区两层，改为 Gemini 应用支持的所有地区可用（欧洲经济区、尼日利亚、瑞士、英国除外）；Plain AI Daily 据快照把改动定在 11-30 至 12-02 之间，称 Google 未发公告 | [9to5Google：190 国免费]({{< relref "/docs/gemini-spark/sources/media/2026-12-02-9to5google-tasks-free-190-countries" >}})、[11 月产品页]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-tasks-product-page" >}})、[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})、[帮助：计划]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-schedules" >}})、[Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}}) |
| 2026-12-03 | 官方中东北非博客：阿拉伯世界所有 Gemini 用户可免费使用 Tasks（正文带星号脚注，脚注内容未收录） | [Tasks 中东北非免费]({{< relref "/docs/gemini-spark/sources/official/2026-12-03-tasks-gemini-mena-free" >}}) |
| 2026-12-14 | 新 Gemini agent 在美国、加拿大、澳大利亚、韩国免费推出，几天内逐步扩大，明年初扩到更多国家；同日 Gemini Live 的后台任务能力向 Live 可用地区免费开放，70 多种语言 | [新 Gemini agent]({{< relref "/docs/gemini-spark/sources/official/2026-12-14-new-gemini-agent" >}}) |

官方各页的更新有先后：UC Today 11-18 指出帮助页仍把 AI Pro 或 Ultra 列为要求，与免费发布对不上（[UC Today]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}})）；11-28 帮助页改为六国免费加订阅地区两层，12-02、12-03 任务页和计划页又改为所有支持地区（[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})、[帮助：计划]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-schedules" >}}) 收录说明）。9to5Google 引 Josh Woodward 的说法是新增 184 个国家，资料页以官方的 190 为准（[9to5Google：190 国免费]({{< relref "/docs/gemini-spark/sources/media/2026-12-02-9to5google-tasks-free-190-countries" >}})）；FreshSynapse 同样并列 Google 账号的 190 与 Woodward 的「从 6 个增加到 184 个国家/地区」，以 190 作标题数字（[Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}})）。

Plain AI Daily 的持续更新指南（最后修改 12-07）用互联网档案馆快照还原了这次改动：11-30 10:14 GMT 的帮助页还有两条可用性说明（六国无需订阅、其他地区需 Pro 或 Ultra），12-02 实时页只剩一条「在 Gemini 应用支持的所有地区都可用，欧洲经济区、尼日利亚、瑞士和英国除外」；要求清单 12-02 只剩三项（年满 18 岁、个人 Google 账号、开启 History），套餐一项 11-17 已删。同一天的功能可用性表在「无需 Google AI 套餐」一栏给 Tasks in Gemini 打勾（11-16 为空白），模型表给「无 Google AI 套餐」配 Hydrogen。作者指出 Google 对此没有发布任何公告，11-17 的公告与发布说明仍写六国，因此在六国之外若应用仍要求付费，可拿帮助页对照（[Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}})）。Google 12-03 的中东北非博客称该地区「所有 Gemini 用户」可免费使用，正文另写「符合条件的用户」并带星号脚注（[Tasks 中东北非免费]({{< relref "/docs/gemini-spark/sources/official/2026-12-03-tasks-gemini-mena-free" >}})）；这是本库唯一一篇在 11-17 之后宣布扩大免费范围的官方文章，只覆盖一个地区。

UseWhichTool 的 13 款对照（12-08 修订版，官方页面核查至 12-08）同样看到官方几处说法不一：11-17 发布说明写六国免费；帮助页自 12-03 起写所有支持 Gemini 应用的地区提供（欧洲经济区、尼日利亚、瑞士、英国除外），但未说明需要哪种套餐；订阅页有两个版本并存：一版自 12-05 起在每个套餐下都列出 Tasks，从免费档的有限访问到 Ultra 的最多访问；另一版 12-06 仍在提供，只在 Ultra 下列出「率先使用 Gemini 中的任务等高级功能（部分国家）」，两版都称可用性因国家而异。该文因此仍只写六国免费，称「对于这六个国家以外，我们不说明套餐要求」（[UseWhichTool 13 款助手对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}})）。

12-02 之前的第三方资料仍按六国口径写：数位时代称台湾尚未纳入免费范围（[数位时代实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-30-bnext-gemini-tasks-hands-on" >}})）；Secmunch 称六国之外通常需 Pro 或 Ultra（[Secmunch 九款比价]({{< relref "/docs/industry/sources/media/2026-11-29-secmunch-nine-agents-priced" >}})）。英国的情况，TechRadar 称要等免费开放或看付费订阅能否使用（[TechRadar 五项实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-20-gemini-tasks-free-five-jobs" >}})），帮助页和 Techno360 都写英国付费也不可用（[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})、[Techno360 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-19-techno360-tasks-free-india" >}})）。

12-02 之后的第三方资料开始跟进新口径，但都是转述，不是官方一手资料：Top5Apps 12-04 版转述 Google 产品页，称 Tasks in Gemini 面向 190 个国家与地区的成年人免费（不含欧洲经济区、瑞士、英国、尼日利亚），Google Pay 结账、给 Gemini 发短信和邮件仍限美国，并注明其评分早于这些变化（[Top5Apps]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})）；这与本库 12-02 收录的产品页说法一致（[11 月产品页]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-tasks-product-page" >}})），不另作依据。AI Explained 12-03 核查写「向支持地区符合条件的个人账号免费推广」、需年满 18 岁并开启 Gemini History，出处是 Google Gemini 12-02 在 X 上宣布的 Tasks 全球扩展（[六款智能体对照]({{< relref "/docs/industry/sources/community/2026-12-01-six-agents-compared-explained-ai" >}})）。也有对照没有跟上：OpenAssistant 的 15 款对照注明 12-02 复核价格与可用性，仍写 Spark 是测试版、需 Google AI Pro 或 Ultra（[十五款个人助理对照]({{< relref "/docs/industry/sources/community/2026-10-03-15-personal-assistants-openassistant" >}})）。

12-02 之后各资料的口径并列如下（括号内为资料日期或核查日期）：

| 资料 | 说法 | 资料 |
| --- | --- | --- |
| FreshSynapse（12-03） | 190 个国家和地区免费，四地区付费也不行；依据 bytewider 转引的帮助页，作者未实测 | [Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}})（同文另一译本 [Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}})） |
| 十款常驻智能体对照（核查 12-04） | 190 个国家和地区免费，欧洲经济区与英国除外；日本自 11-17 起免费 | [十款常驻智能体对照]({{< relref "/docs/industry/sources/community/2026-12-03-beyond-chatbot-always-on-agents" >}}) |
| UseWhichTool（12-08 版） | 仍写六国免费，其他地区不写套餐要求 | [UseWhichTool 13 款助手对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}}) |
| Bloomberg（12-09） | 190 个国家和地区免费但有用量限制，四地区除外；付费套餐每月 4.99 美元起 | [Bloomberg 五款对照]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}}) |
| 维络曲线（12-10 初版，12-19 更新） | 初版写六国免费；12-19 版更正为 190 个国家和地区，台湾以 App 实际显示为准；新 agent 尚未在台湾开放 | [个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}}) |
| Swanky（12-10） | 台湾开放给 Pro 与 Ultra 订阅用户，依据 Google 台湾官方博客 2026-07-29 一文，早于改名与扩大免费 | [史旺基九款代理比較]({{< relref "/docs/industry/sources/community/2026-12-10-swanky-personal-agents-compared" >}}) |
| Toolcolumn（12-11 版） | Tasks 只在 AI Pro 与 Ultra 上，「不在免费应用或 AI Plus 上」 | [Toolcolumn 按套餐对照]({{< relref "/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan" >}}) |
| Allen（查证 12-25） | 帮助页条件没有列付费，台湾不在排除名单；付费账号实测可用，未测免费账号 | [Allen 任务与对话对照]({{< relref "/docs/gemini-spark/sources/community/2026-12-29-allen-gemini-task-vs-chat" >}}) |
| AI Navigator（复核 12-27） | 日本自 11-17 起免费；四档方案都有 Tasks | [AI Navigator 任务长测]({{< relref "/docs/gemini-spark/sources/community/2026-12-14-ai-navigator-gemini-task" >}}) |

仍写六国或只随 Pro、Ultra 的三篇（UseWhichTool、Swanky、Toolcolumn）可能没有跟上 12-02 的改动，也可能反映订阅页、公告等未同步的官方页面。12 月下旬的资料趋于一致：维络曲线更正，官方 12-14 的公告也写 Gemini 已在 190 多个国家免费承担日常任务（[新 Gemini agent]({{< relref "/docs/gemini-spark/sources/official/2026-12-14-new-gemini-agent" >}})）。

## 新 agent 的开放条件（2026-12-14 起）

帮助页（2026-12-31 收集）列出的条件比 Task 多（[帮助：Gemini 智能体]({{< relref "/docs/gemini-spark/sources/official/2026-12-31-help-use-manage-agent" >}})）：

| 条件 | Task | 新 agent |
| --- | --- | --- |
| 地区 | Gemini 应用支持的地区，欧洲经济区、英国、瑞士、尼日利亚除外 | 美国、澳大利亚、加拿大、韩国 |
| 账号 | 18 岁以上、个人账号、开启 History | 同左，另须开启任务、通过 Personal Intelligence 连接 Google Workspace |
| 终端 | 手机、网页、Mac | 手机、网页、Mac、Windows |
| 价格 | 免费，付费档提高限额 | 同左；与 Task 共用基于算力的限额和 15 个任务的并发上限，付费档主动更新更频繁 |
| 仅美国 | 短信、付款等 | 短信、购买与支付 |

官方称明年初扩到更多国家，没有列名单（[新 Gemini agent]({{< relref "/docs/gemini-spark/sources/official/2026-12-14-new-gemini-agent" >}})）。英国买家指南 12-28 据此把它列为英国读者用不了的产品（[英国买家指南]({{< relref "/docs/industry/sources/community/2026-12-28-uk-buyers-guide" >}})），维络曲线 12-19 称台湾尚未开放、没有确切时间（[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})）。

推断：同一家公司的两个入口，开放范围差了一个数量级。Task 已是大众功能，主动式的 agent 仍在四国试水；加拿大、韩国虽在首批，却没有付费档的任务记忆，地区组合没有统一的规律可循。

## 档位差别

| | 免费 | Plus | Pro | Ultra | 资料 |
| --- | --- | --- | --- | --- | --- |
| 任务模型 | Hydrogen | Hydrogen | Hydrogen、Neon | Hydrogen、Neon、Carbon | [帮助：Gemini 模型]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-gemini-models" >}}) |
| 计划 | 每天最多一次、大致时段，10 个 | 同免费 | 精确定时、一天多次、Gmail 与话题监控，50 个 | 同 Pro | [帮助：计划]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-schedules" >}}) |
| 任务记忆 | 无 | 无 | 有（加拿大、韩国、土耳其等地除外） | 有 | [帮助：任务中的记忆]({{< relref "/docs/gemini-spark/sources/official/2026-11-30-help-memory-in-tasks" >}}) |
| 浏览方式选择、手动切模型 | 无 | 有 | 有 | 有 | [帮助：任务权限]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-task-permissions" >}})、[帮助：Gemini 模型]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-gemini-models" >}}) |
| Mac computer use | 无 | 美国 | 美国 | 美国 | [Mac computer use 博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-19-computer-use-mac" >}}) |
| 用量倍数 | 基准 | 2 倍 | 4 倍 | Pro 的 5 倍起 | [用量限额对照]({{< relref "/docs/industry/sources/media/2026-11-15-ai-agent-usage-limits-compared" >}})、[Secmunch 九款比价]({{< relref "/docs/industry/sources/media/2026-11-29-secmunch-nine-agents-priced" >}}) |

同一时刻最多 15 个任务运行，帮助页没有按档位区分（[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})）。Lifehacker 称免费档最多 10 个任务、Pro 50 个（[Lifehacker 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-gemini-tasks-surprisingly-useful" >}})），与官方的活跃计划上限一致，应是把计划数写成了任务数。

用量的具体情况：

- 帮助页只说用量按计算量计、随档位提高、接近上限时提示（[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})）；Easy AI How-Tos 的免费账号实测中没有出现用量提示（[免费版 Tasks 实测（Easy AI How-Tos）]({{< relref "/docs/gemini-spark/sources/media/2026-11-28-how-to-use-gemini-tasks" >}})）。
- Gemini 应用整体的额度每 5 小时刷新、直到每周上限，付费档按免费档的倍数计（[用量限额对照]({{< relref "/docs/industry/sources/media/2026-11-15-ai-agent-usage-limits-compared" >}})、[Secmunch 九款比价]({{< relref "/docs/industry/sources/media/2026-11-29-secmunch-nine-agents-priced" >}})、[Toolcolumn 按套餐对照]({{< relref "/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan" >}})）；这是 Gemini 应用整体的口径，不是 Task 专门的额度。
- Google One 套餐页的措辞改为分级：10-16 时 Pro 卡片写「可以使用 Tasks in Gemini」，到 11-18 Plus、Pro、Ultra 三张付费卡分别写「更多使用量」「扩展使用量」「更高使用量」，没有公布数字，也没有免费一栏（据 Plain AI Daily 10-16、11-18、12-02 的读取，[Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}})）。Plain AI Daily 据此称付费套餐买到的是数量，不是使用权。
- 四智能体同题实测（12-02）的测试者想找免费的 Tasks 的使用上限，但没有报告碰到上限，文中也说明这不等于不存在上限（[四智能体同题实测]({{< relref "/docs/industry/sources/media/2026-12-02-four-agent-same-prompt-test" >}})）；该文作者自称单人单次测试。
- ZDNET 称免费版一次最多使用 5 小时，超出须付费，没有订阅时上下文窗口为 32k token；作者 10 月在 AI Pro 上用当时的 Spark 跑四项较重的测试，只用了 5 小时额度的 20%（[ZDNET 免费版限额]({{< relref "/docs/gemini-spark/sources/media/2026-11-18-zdnet-tasks-free-limits" >}})）。

本库的 11 月实测中，明确用免费账号的有 Easy AI How-Tos 和 note 的日本实测，后者全程没有出现付费页面（[免费版 Tasks 实测（Easy AI How-Tos）]({{< relref "/docs/gemini-spark/sources/media/2026-11-28-how-to-use-gemini-tasks" >}})、[note 免费版实测]({{< relref "/docs/gemini-spark/sources/community/2026-11-29-note-tasks-free-hands-on" >}})）；Techno360、数位时代用的是 Pro（[Techno360 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-19-techno360-tasks-free-india" >}})、[数位时代实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-30-bnext-gemini-tasks-hands-on" >}})）。

## 美国专属功能

| 功能 | 条件 | 资料 |
| --- | --- | --- |
| 短信派任务 | 美国手机号且运营商受支持、个人账号、英语 | [帮助：短信任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-text-tasks" >}}) |
| 邮件派任务 | 美国个人 Gmail 账号 | [帮助：邮件任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-email-tasks" >}}) |
| 代打电话 | 美国用户、经验证的美国商家，部分州受限 | [帮助：代打电话]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-phone-calls" >}}) |
| Google Pay 付款 | 美国、Wallet 中有支付方式、个人账号；帮助页未写订阅要求 | [帮助：购买与付款]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-purchases-payments" >}}) |
| 自定义 MCP 应用 | 美国、个人账号、英语 | [帮助：自定义应用]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-custom-apps" >}}) |
| Password Manager 登录 | 美国 | [Techno360 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-19-techno360-tasks-free-india" >}}) |

Techno360 称这些功能在印度没有日期，印度用户应预期「比美国更轻量的版本」（[Techno360 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-19-techno360-tasks-free-india" >}})）。

## 价格

Google 没有为 Task 单列价格，付费档是 Google AI 订阅：

| 档位 | 价格 | 资料 |
| --- | --- | --- |
| Google AI Plus | 每月 4.99 美元 | [用量限额对照]({{< relref "/docs/industry/sources/media/2026-11-15-ai-agent-usage-limits-compared" >}})、[Secmunch 九款比价]({{< relref "/docs/industry/sources/media/2026-11-29-secmunch-nine-agents-priced" >}}) |
| Google AI Pro | 每月 19.99 美元（年付 199.99 美元） | [Rework 横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}})、[Secmunch 九款比价]({{< relref "/docs/industry/sources/media/2026-11-29-secmunch-nine-agents-priced" >}})、[Toolcolumn 按套餐对照]({{< relref "/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan" >}}) |
| Google AI Ultra | 每月 99.99 美元起，另有 199.99 美元档 | [用量限额对照]({{< relref "/docs/industry/sources/media/2026-11-15-ai-agent-usage-limits-compared" >}})、[Secmunch 九款比价]({{< relref "/docs/industry/sources/media/2026-11-29-secmunch-nine-agents-priced" >}}) |
| 日本 | 免费可用（据该文自 11-17 起）；Google AI Pro 每月 2,900 日元，可每小时执行 | [四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}}) |
| 台湾 | Pro 每月新台币 650 元，Ultra 新台币 3,300 元 | [iThome 五款比较]({{< relref "/docs/industry/sources/media/2026-10-02-ithome-five-proactive-agents" >}}) |

Toolcolumn 另载，符合条件的 18 岁以上美国大学生在 2026-12-31 前可兑换一年 Google AI Pro，Google 的学生页把 Spark 列在权益之中；该文 12-11 版把这当作 Tasks「唯一的免费入门方式」，与帮助页的免费口径不同（[Toolcolumn 按套餐对照]({{< relref "/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan" >}})）。Bloomberg（12-09）则写付费套餐每月 4.99 美元起（[Bloomberg 五款对照]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})）。

## 与其他产品的价格对照

| 产品 | 入门门槛（资料时间） | 资料 |
| --- | --- | --- |
| Gemini Task | 190 个国家和地区免费（12-02 起） | [9to5Google：190 国免费]({{< relref "/docs/gemini-spark/sources/media/2026-12-02-9to5google-tasks-free-190-countries" >}}) |
| Dots | 每月 100 美元的 ChatGPT Pro（11-18）；印度约每月 ₹10,699 起；12-02 起含在每月 20 美元的 ChatGPT Plus 中，首次开放欧洲经济区、英国、瑞士 | [ZDNET 免费版限额]({{< relref "/docs/gemini-spark/sources/media/2026-11-18-zdnet-tasks-free-limits" >}})、[Dots 与 Tasks 早报实测]({{< relref "/docs/industry/sources/community/2026-11-24-dots-vs-gemini-tasks-real-world-test" >}})、[Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}})、[Bloomberg 五款对照]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}}) |
| Claude Duet | 付费计划每月 20 美元起（11-18）；Bloomberg 12-09 写 Pro（20 美元）及以上、候补研究预览 | [ZDNET 免费版限额]({{< relref "/docs/gemini-spark/sources/media/2026-11-18-zdnet-tasks-free-limits" >}})、[Bloomberg 五款对照]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}}) |
| Muse | 免费档含完整智能体功能；Bloomberg 12-09 写可按每月 20 美元或 100 美元的套餐购买更多额度 | [用量限额对照]({{< relref "/docs/industry/sources/media/2026-11-15-ai-agent-usage-limits-compared" >}})、[Bloomberg 五款对照]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}}) |
| Grok Bot | 每月 30 美元起（11-29；Bloomberg 12-09 同为 Premium 30 美元起） | [Secmunch 九款比价]({{< relref "/docs/industry/sources/media/2026-11-29-secmunch-nine-agents-priced" >}})、[Bloomberg 五款对照]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}}) |

上表 Dots 11-18 的 100 美元口径已被 12-02 的 Plus 扩围取代（[Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}})、[Toolcolumn 按套餐对照]({{< relref "/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan" >}})）。ZDNET 认为 Task 与 Muse 是大厂个人智能体中最便宜的两个，适合想试智能体、但不会整天交给它任务的谨慎用户（[ZDNET 免费版限额]({{< relref "/docs/gemini-spark/sources/media/2026-11-18-zdnet-tasks-free-limits" >}})）。Secmunch 把 Task 推荐给「预算最紧的用户」（[Secmunch 九款比价]({{< relref "/docs/industry/sources/media/2026-11-29-secmunch-nine-agents-priced" >}})）；四款对比一文称免费的每日早报是「市场上最便宜的定时任务」（[20 美元四款对比]({{< relref "/docs/industry/sources/community/2026-11-22-four-agents-twenty-dollars" >}})）；Chase Keating 的评分卡中价格与准入一项给 A（[Chase Keating 分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})）。Bloomberg 建议想在个人生活里试智能体的人「从 Muse 或 Gemini 这类免费工具开始」（[Bloomberg 五款对照]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})）。FreshSynapse 把 Tasks 与 Dots 的取舍归结为地区：四个排除地区之外选 Tasks，欧洲、英国、瑞士、尼日利亚的用户只能选 Dots（[Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}})）。

推断：按 12-02 之后帮助页的口径，Task 的价格门槛在几乎所有支持 Gemini 的地区都降到零，在已跟踪的产品中与 Muse 同属免费起步、覆盖面更广。Google 把模型、计划精度、任务记忆和美国专属功能留给付费档，作为升级理由。剩下的门槛是地区（欧洲、英国排除）和账号类型（不支持 Workspace 工作账号）。Google 没有公告这次改动、订阅页与 11-17 公告又未同步，是 12 月第三方资料口径分裂的直接原因。

面向企业的是另一个产品：Gemini Minis 2026-12-09 在 Google Workspace 推出，面向 Workspace Business 与 Enterprise，不含个人版 Google One，代理人有自己的企业账号（[Toolcolumn 按套餐对照]({{< relref "/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan" >}})、[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})）。Task 本身仍只给个人账号。

## 资料缺口

- 各档位在任务上的计算量额度；ZDNET「单次 5 小时」的官方出处。
- Google AI 订阅的官方价格页（本库价格全部来自第三方）。
- 美国专属功能开放到其他地区的时间表；排除欧洲经济区、英国的原因。
- Task 本身对工作和学校账号的计划（12-09 的 Gemini Minis 是另一产品）。
- 12-02 扩大免费范围的官方公告原文：Plain AI Daily 称 Google 没有发公告（[Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}})）；本库只有 9to5Google 报道和产品页、帮助页的改动；AI Explained 所引的 Google Gemini 12-02 X 帖、FreshSynapse 所引的 Google 账号公告与 Josh Woodward 帖都未收录（[六款智能体对照]({{< relref "/docs/industry/sources/community/2026-12-01-six-agents-compared-explained-ai" >}})、[Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}})）。
- 中东北非博客星号脚注的内容（资格条件，[Tasks 中东北非免费]({{< relref "/docs/gemini-spark/sources/official/2026-12-03-tasks-gemini-mena-free" >}})）。
- 新 agent 第二批国家的名单与日期；代打电话在美国以外的官方开放范围；付费档主动更新频繁多少。
- 订阅页两版说明并存（[UseWhichTool 13 款助手对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}})）之后 Google 是否统一了订阅页与帮助页的口径。

## 主要资料

- 官方：[发布说明 11-17]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-release-notes-tasks" >}})、[免费开放博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-tasks-gemini-free" >}})（六国免费）；[11 月产品页]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-tasks-product-page" >}})、[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})、[帮助：计划]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-schedules" >}})（190 国、准入、计划分档）；[帮助：Gemini 模型]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-gemini-models" >}})、[帮助：任务中的记忆]({{< relref "/docs/gemini-spark/sources/official/2026-11-30-help-memory-in-tasks" >}})、[Mac computer use 博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-19-computer-use-mac" >}})、[帮助：任务权限]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-task-permissions" >}})；[帮助：短信任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-text-tasks" >}})、[帮助：邮件任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-email-tasks" >}})、[帮助：代打电话]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-phone-calls" >}})、[帮助：购买与付款]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-purchases-payments" >}})、[帮助：自定义应用]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-custom-apps" >}})；[I/O 发布稿]({{< relref "/docs/gemini-spark/sources/official/2026-05-19-next-evolution-gemini-app" >}})、[更新日志]({{< relref "/docs/gemini-spark/sources/official/2026-07-17-whats-new-for-spark" >}})、[Chrome 集成]({{< relref "/docs/gemini-spark/sources/official/2026-07-30-spark-chrome" >}})、[10 月产品页]({{< relref "/docs/gemini-spark/sources/official/2026-10-11-spark-product-page" >}})（早期开放）。
- 媒体：[9to5Google：190 国免费]({{< relref "/docs/gemini-spark/sources/media/2026-12-02-9to5google-tasks-free-190-countries" >}})、[ZDNET 免费版限额]({{< relref "/docs/gemini-spark/sources/media/2026-11-18-zdnet-tasks-free-limits" >}})、[Techno360 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-19-techno360-tasks-free-india" >}})、[TechRadar 五项实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-20-gemini-tasks-free-five-jobs" >}})、[Lifehacker 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-gemini-tasks-surprisingly-useful" >}})、[免费版 Tasks 实测（Easy AI How-Tos）]({{< relref "/docs/gemini-spark/sources/media/2026-11-28-how-to-use-gemini-tasks" >}})、[数位时代实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-30-bnext-gemini-tasks-hands-on" >}})、[9to5Google]({{< relref "/docs/gemini-spark/sources/media/2026-10-12-9to5google-task-redesign" >}})；[Rework 横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}})、[用量限额对照]({{< relref "/docs/industry/sources/media/2026-11-15-ai-agent-usage-limits-compared" >}})、[UC Today]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}})、[Secmunch 九款比价]({{< relref "/docs/industry/sources/media/2026-11-29-secmunch-nine-agents-priced" >}})、[iThome 五款比较]({{< relref "/docs/industry/sources/media/2026-10-02-ithome-five-proactive-agents" >}})。
- 社区：[note 免费版实测]({{< relref "/docs/gemini-spark/sources/community/2026-11-29-note-tasks-free-hands-on" >}})；[20 美元四款对比]({{< relref "/docs/industry/sources/community/2026-11-22-four-agents-twenty-dollars" >}})、[Dots 与 Tasks 早报实测]({{< relref "/docs/industry/sources/community/2026-11-24-dots-vs-gemini-tasks-real-world-test" >}})、[Toolcolumn 按套餐对照]({{< relref "/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan" >}})、[Chase Keating 分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})。
- 2026-12-05 补充：[UseWhichTool 13 款助手对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}})（12-03 核查时官方三页的套餐说法不一）。
- 2026-12-05 补充：[Top5Apps]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})（12-04 版，转述产品页）、[六款智能体对照]({{< relref "/docs/industry/sources/community/2026-12-01-six-agents-compared-explained-ai" >}})、[十五款个人助理对照]({{< relref "/docs/industry/sources/community/2026-10-03-15-personal-assistants-openassistant" >}})（口径未更新）。
- 2026-12-13 补充：[Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}})（帮助页 11-30 至 12-02 的改动与无公告）、[Tasks 中东北非免费]({{< relref "/docs/gemini-spark/sources/official/2026-12-03-tasks-gemini-mena-free" >}})（中东北非免费）、[Bloomberg 五款对照]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})（12-09 的 190 国口径与比价）、[Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}})（12-03 案头对照，同文另一译本 [Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}})）、[十款常驻智能体对照]({{< relref "/docs/industry/sources/community/2026-12-03-beyond-chatbot-always-on-agents" >}})、[四智能体同题实测]({{< relref "/docs/industry/sources/media/2026-12-02-four-agent-same-prompt-test" >}})（未碰到上限）；[UseWhichTool 13 款助手对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}}) 12-08 版（订阅页两版并存）、[Toolcolumn 按套餐对照]({{< relref "/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan" >}}) 12-11 版、[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})、[史旺基九款代理比較]({{< relref "/docs/industry/sources/community/2026-12-10-swanky-personal-agents-compared" >}})（仍按六国或 Pro、Ultra 写）。
- 2026-12-14 补充：[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})（日本价格）。
- 2027-01-01 补充：[新 Gemini agent]({{< relref "/docs/gemini-spark/sources/official/2026-12-14-new-gemini-agent" >}})、[帮助：Gemini 智能体]({{< relref "/docs/gemini-spark/sources/official/2026-12-31-help-use-manage-agent" >}})（新 agent 的地区、条件与共用限额）、[Allen 任务与对话对照]({{< relref "/docs/gemini-spark/sources/community/2026-12-29-allen-gemini-task-vs-chat" >}})、[AI Navigator 任务长测]({{< relref "/docs/gemini-spark/sources/community/2026-12-14-ai-navigator-gemini-task" >}})（台湾与日本的可用性和档位表）、[英国买家指南]({{< relref "/docs/industry/sources/community/2026-12-28-uk-buyers-guide" >}})（英国不可用）、[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}}) 12-19 版（更正为 190 国）。
