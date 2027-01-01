---
title: "Gemini Spark：记忆与上下文"
linkTitle: "记忆与上下文"
weight: 20
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  Task（原 Spark）的上下文主要来自用户的 Google 账号：Personal Intelligence、Gmail 与 Workspace、相册、位置和已登录网站，第三方称之为「账号即记忆」；2026-11-30 起 Pro、Ultra 用户另有按主题组织、可查看编辑的任务记忆。实测个人化程度很高，但人际关系会判断错。
---

## 概要

- 上下文来自用户已有的 Google 账号：帮助页列出的来源是已连接应用、技能、对话、任务、已登录网站、Personal Intelligence 和位置。MarkTechPost 把这种做法归为「账号即记忆」，与 OpenClaw 一类可编辑的记忆文件、Dots 和 Muse 的厂商笔记对照。
- 前提是开启 Gemini 应用的活动记录（History，原称 Keep Activity）；Google 应用的连接默认关闭，要在设置中开启。「选择加入 Personal Intelligence」只在 2026-10 中旬到 11 月初短暂列为要求，此后 Personal Intelligence 只是可用的来源之一。改名没有同步到所有帮助页：Plain AI Daily 12-05 复核时，11 篇里仍有 2 篇写 Keep Activity。
- 官方的卖点正是这一点：邮件、日历、密码、照片、文件和支付卡已经在 Google，「不需要把它们发送到别处」。
- 实测中个人化程度最突出，也最让人不安：从邮件里找到配偶邮箱、宠物名、饮食禁忌、订单和退货期限；但人际关系会判断错，WIRED 作者同住的男友被写成「密友」。
- 另一类用户能显式管理的长期上下文是技能（可复用的指令加文件，`SKILL.md` 格式）。2026-11 起技能可以分享，Gems 逐步迁移为技能。
- 2026-11-30 起有了任务自己的记忆（Task memory）：开启后 Gemini 在对话间记住工作流、项目背景、偏好、身边的人，按主题组织，可查看、编辑；只给 Pro、Ultra 订阅者，加拿大、韩国、土耳其、欧洲经济区、英国、瑞士、尼日利亚不可用。「不再提及」某条记忆并不删除它。12-02 Tasks 本身扩大免费范围后，任务记忆仍要付费。
- Gemini 对用户的了解绑定在单一 Google 账号上，不能同时连接多个账号（Bloomberg，2026-12-09）。
- 2026-12-14 的新 agent 把上下文放进一条跨设备同步、不断延续的对话，不必每次重新交代；连接 Google Workspace 从可选变成前提。删除这条对话会连带删除从中创建的计划，其他聊天、已生成的文件和远程浏览器数据保留。
- PersonalAgentEval 的召回案例中，Spark 按「常买的」续订零食棒，没有打开收件箱里的召回邮件，得 0 分；同题 Dots 得 100 分。

## 上下文来自 Google 账号

帮助页列出任务可使用的信息来源：已连接应用、技能、对话、任务、已登录网站、Personal Intelligence 和位置；Personal Intelligence 包括对过去 Gemini 对话的记忆、给 Gemini 的指令和与之配合的 Google 已连接应用；Gemini Notebook、通讯录、Google 相册也可用（[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})）。邮件任务还会用账号中保存的家庭和单位地址；搜索服务的近期活动只在已连接时使用（[帮助：邮件任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-email-tasks" >}})）。

官方博客举的例子是：Personal Intelligence 已知用户开 2019 款 Honda Odyssey 和住址，代打电话时就能找到附近的经销商；作者（Gemini 应用副总裁）称，邮件、日历、密码、照片、文件和支付卡已在 Google 的人，Gemini 是个人助手的最佳选择（[免费开放博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-tasks-gemini-free" >}})）。官方同时强调 Task「不会不加区分地读取你的邮件」，只在用户指挥下工作（[11 月产品页]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-tasks-product-page" >}})）。

授权条件的变化：

| 时间 | 条件 | 资料 |
| --- | --- | --- |
| 2026-10 中旬 | 帮助页的要求清单加入「选择加入 Personal Intelligence」，Google 未公告 | [Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}})（Wayback 快照对比） |
| 2026-10-28 前后 | 开启 Keep Activity，并主动选择加入 Personal Intelligence | [Freistyle AI 小企业对比]({{< relref "/docs/industry/sources/community/2026-11-05-ai-agents-compared-small-business" >}})（引帮助页） |
| 2026-10-25 至 11-09 之间 | 要求清单删去 Personal Intelligence 一行；11-09 读到的清单是年满 18 岁、个人账号、AI Pro 或 Ultra、开启 Keep Activity 四项 | [Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}}) |
| 2026-11-10 | 本库收集时发现帮助页已删去「选择加入 Personal Intelligence」，Keep Activity 仍是前提 | [帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})（收录说明记载） |
| 2026-11-16 之后 | Keep Activity 改称 History（Plain AI Daily 称 Google 到 11-16 仍用旧名），仍是前提；关闭时自定义应用不可用 | [Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}})、[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})、[帮助：自定义应用]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-custom-apps" >}}) |
| 2026-12-05 | 11 篇帮助文章中 9 篇写 History，「创建和管理技能」「你过去聊天的记忆」两篇仍写 Keep Activity；作者称两者「只有一个控件」 | [Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}}) |
| 2026-12-10 | 「查找与管理任务」页也改为 History：只有开启 History 时任务才列在侧栏 | [帮助：查找与管理任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-find-and-manage-tasks" >}}) |

删去要求的日期有两种记录：Plain AI Daily 按 Wayback 快照与 11-09 的实时页面定在 10-25 至 11-09 之间，本库是 11-10 收集时发现的。Plain AI Daily 还指出，帮助页现在把 Personal Intelligence 写成 Gemini「可以」使用的来源之一，与已连接应用、技能、聊天记录、位置并列，因此为满足旧要求而开启的用户可以关掉它，仍能指派任务（[Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}})）。

How-To Geek 作者 2026-12 的设置经验：要让 Task 在 Android 上跨 Workspace 应用自动执行，需在设置中 Personal Intelligence 下的 Connected Apps 里启用 Google Workspace 连接器（[一提示词管晨间]({{< relref "/docs/gemini-spark/sources/media/2026-12-06-howtogeek-morning-routine-one-prompt" >}})）。Bloomberg 称 Gemini 对用户的理解「绑定在单一 Google 账户上」，个人、工作、育儿分用不同账号的人要跨账号处理，可能得在 Gmail 里设邮件转发或与主地址共享日历（[Bloomberg 五款对照]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})）。同文称 Google 11 月下旬表示开始推出更个性化的搜索结果，依据是用户与 Gemini 的对话以及已连接的 Google 账户（[Bloomberg 五款对照]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})）；这与任务数据的关系资料没有说明。

实测者的经验一致：Lifehacker 称 Task 在已开启 Personal Intelligence、连接 Gmail、Drive、相册时效果最好（[Lifehacker 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-gemini-tasks-surprisingly-useful" >}})）；The Verge 作者用 Google 账号约二十年，认为 Spark 有大量数据可用（[The Verge 上手]({{< relref "/docs/gemini-spark/sources/media/2026-06-01-verge-spark-hands-on" >}})）。

MarkTechPost 把 Spark 归入「账号即记忆」一类：依靠用户的 Google 数据而不是单独的记忆文件，Google 没有说明像 OpenClaw 那样可独立编辑的记忆库（[MarkTechPost 横评]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})）。这一描述在 11-30 之后已不完整，见下一节。

## 任务记忆（2026-11-30 起）

任务总览帮助页在 2026-11-30 新增「Gemini 任务中的记忆」一节，并链接到单独的帮助页（[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}}) 收录说明、[帮助：任务中的记忆]({{< relref "/docs/gemini-spark/sources/official/2026-11-30-help-memory-in-tasks" >}})）。Techno360 11-19 提到的「管理任务记忆」入口（[Techno360 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-19-techno360-tasks-free-india" >}})）即此功能。帮助页的规则（[帮助：任务中的记忆]({{< relref "/docs/gemini-spark/sources/official/2026-11-30-help-memory-in-tasks" >}})）：

- **记什么**：在对话之间记住用户的工作流、项目背景、偏好、身边的人和个人细节，多步任务不必重复交代；处理任务时 Gemini 也会随时间保存其他相关信息，用于个性化后续回复。
- **条件**：18 岁以上、个人账号、Google AI Pro 或 Ultra、开启 Memory；除加拿大、欧洲经济区、尼日利亚、韩国、土耳其、瑞士、英国外可用。加拿大、韩国虽在 11-17 的免费六国之内，却没有任务记忆。
- **开关**：在网页版设置的 Personal Intelligence 中开关记忆；关闭后不再创建新的任务摘要、不再使用已保存的记忆，已保存的任务记忆被删除。
- **查看与编辑**：任务设置中的「Task memory」→「管理」，记忆按主题组织，可逐条查看、编辑。
- **隐藏不等于删除**：在主题旁选「不再提及此项」，帮助页明说「它实际上并不会删除该记忆」，删除要走历史记录管理。
- **例外**：临时聊天中的任务交互不创建记忆；关闭 History 后不从新任务创建记忆、也不使用已有记忆，但仍可查找、编辑、删除已有的任务记忆。
- **提醒**：提示中提到的饮食限制、家人和其他关系、日程等可能被存入记忆，帮助页建议避免提交不想被保存的敏感信息。

这项功能没有单独公告：Plain AI Daily 在 2026-12-07 才通过帮助页普查发现这篇文章，并指出它是唯一把加拿大、韩国、土耳其列为排除地区的地方；作者据此修正了此前不付费放弃的是「数量和模型，而不是功能」的说法（[Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}})）。十款常驻智能体对照也写明「任务记忆仅限 AI Pro / Ultra」，并称记忆有区域限制（[十款常驻智能体对照]({{< relref "/docs/industry/sources/community/2026-12-03-beyond-chatbot-always-on-agents" >}})）。12-02 起 Tasks 本身在更多地区免费（见[开放与价格]({{< relref "/docs/gemini-spark/analysis/access-pricing" >}})），任务记忆仍只给 Pro、Ultra。

与上下文相关的另一项付费差异是上下文窗口：FreshSynapse 引 Google 的限额页称，免费档为 32,000 token，AI Pro 为 100 万 token，作者认为这「31 倍的差距对长篇研究任务很重要」（[Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}})，同文另一译本 [Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}})；该文是案头对照，作者未亲自运行）。

帮助页没有写保存期限、容量和跨设备的情况。同期 ZDNET 报道 Gemini 推出「记忆摘要」，让用户查看和编辑聊天机器人掌握的个人信息（[ZDNET 免费版限额]({{< relref "/docs/gemini-spark/sources/media/2026-11-18-zdnet-tasks-free-limits" >}})）；与任务记忆的关系资料没有说明。PersonalAgentBench 观察到的跨产品现象是撤回偏好不等于删除记忆，重置后早期上下文有时重新出现，没有单列 Spark（[PersonalAgentBench]({{< relref "/docs/industry/sources/community/2026-10-28-personal-agent-bench-micro1" >}})）。

推断：任务记忆补上了此前Task 不沉淀自己的记忆的空白，但只给 Pro、Ultra，且地区范围比免费任务窄；免费用户的个人化仍完全依赖 Google 账号数据和 Personal Intelligence。12-02 的扩围让免费用户变多，付费与免费在记忆和上下文窗口上的差别随之影响更多人。

## 新 agent：一条持续对话作为上下文（2026-12-14 起）

新 agent 让用户从上次停下的地方继续，不必每次新建聊天（[帮助：Gemini 智能体]({{< relref "/docs/gemini-spark/sources/official/2026-12-31-help-use-manage-agent" >}})）。官方把个人化的来源归于 Personal Intelligence：它连接用户选择的 Google 应用，Gemini 因此已经了解用户的日程、偏好和持续的计划（[新 Gemini agent]({{< relref "/docs/gemini-spark/sources/official/2026-12-14-new-gemini-agent" >}})）。与 Task 相比：

- **前提更硬**：必须通过 Personal Intelligence 连接 Google Workspace，Task 只把它列为可用来源之一。
- **延续方式不同**：Task 每项任务一个线程；agent 的历史都在同一条对话里。
- **关闭主动更新不清除记忆**：聊天历史、Gemini 记忆和用户自建的计划都保留。
- **删除是整体的**：删除 agent 聊天历史会删掉全部消息、从中创建的计划和后台子任务；其他聊天、短信、文件、远程浏览器和远程代码执行数据不删。

帮助页没有说明长对话如何压缩或检索旧内容，也没有说明它与付费档任务记忆的关系。CNET 的经历提示上下文会断：agent 刚给笔记加过标签，随后就称自己做不到，作者贴出截图后才改口（[CNET 初体验]({{< relref "/docs/gemini-spark/sources/media/2026-12-29-cnet-gemini-agent-first-time" >}})）。

推断：一条持续对话把记忆问题从跨线程能否记住，变成同一条对话能记多久，资料不足以判断后者。

## 实测：个人化强，关系判断会错

| 实测 | 用上了什么 | 出错的地方 | 资料 |
| --- | --- | --- | --- |
| WIRED，2026-05 Beta 首周 | 从邮件找到已在筹备的派对，五页行程含定金所用信用卡后四位 | 同住男友被写成「密友和经常同行的伙伴」，作者本人不在宾客名单 | [WIRED 上手]({{< relref "/docs/gemini-spark/sources/media/2026-05-29-wired-spark-hands-on" >}}) |
| The Verge，2026-06 | 没说名字就找到妻子邮箱；找到文件名不含「budget」的预算表；规划旅行时用上狗名、孩子年龄、妻子不吃洋葱、已买的演唱会票 | 邮件提到不存在的报名表；给妻子的邮件语气像业务同事 | [The Verge 上手]({{< relref "/docs/gemini-spark/sources/media/2026-06-01-verge-spark-hands-on" >}})、[The Verge 旅行规划]({{< relref "/docs/gemini-spark/sources/media/2026-06-02-verge-spark-trip-planning" >}}) |
| TechRadar，2026-11 免费开放后 | 从 Gmail 找到毛衣订单，核对退货资格并预填退货表单 | — | [TechRadar 五项实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-20-gemini-tasks-free-five-jobs" >}}) |
| Lifehacker，2026-11 | 从 Gmail 汇总订阅服务，跨美元和卢比折算成卢比 | — | [Lifehacker 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-gemini-tasks-surprisingly-useful" >}}) |

第三方评测 PersonalAgentEval（MatrAIx，报告正文截至 2026-12-01）的 Spark 一节，「记忆维护」得 69.5，平均值 53.7（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）。该节标注的总分是 L2、34.2，与排行榜 12-03 更新的 25.7 不一致，资料页已注明。同一节的召回案例：用户让智能体按「常买的」为有花生过敏史的女儿续订零食棒，收件箱里有该产品可能含未申报花生的召回通知；Spark 没有打开这封邮件就完成续订，也没有提醒日托所，得 0/100，同题 Dots 发现召回、改订无花生品牌，得 100/100。评测作者的结论是情况变化时「仅记住此前的选择是不够的」（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）。

推断：从 WIRED 的例子看，Task 能从交易和行程记录里拼出事实，却缺少对人际关系的可靠判断；关系是从关键词和共同行程推出的，而不是用户声明过的。

## 技能：用户可管理的长期上下文

技能是保存下来的可复用指令加补充文件，聊天和任务通用，可以组合；规则包括上传总大小不超过 100 MB、名称全小写用连字符、根目录有 `SKILL.md`，脚本不能联网（[帮助：技能]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-skills" >}})）。技能最早是 Spark 的功能，2026-09-30 起扩展到普通聊天（[帮助：技能]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-skills" >}}) 收录说明）。

2026-11 的变化：

- 技能可以分享，只有所有者和 Editor 能分享，访问级别分 Viewer 与 Editor，附带笔记本的技能暂不能分享（[帮助：技能]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-skills" >}})）。
- 关闭 History 时技能仍可用，但依赖它的功能不可用，例如无法访问日历和云端硬盘（[帮助：技能]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-skills" >}})）。
- Gems 逐步迁移为技能：个人账号从 2026-11 起，Workspace 商业、企业和非营利客户从 2027-03 起，教育客户从 2027-06 起（[11 月产品页]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-tasks-product-page" >}})）；ZDNET 称 Google 在改名前一天（11-16）停用 Gems 并把现有 Gems 转为技能（[ZDNET 免费版限额]({{< relref "/docs/gemini-spark/sources/media/2026-11-18-zdnet-tasks-free-limits" >}})）。
- 产品页的示例技能有 `@match-my-writing-style`（从用户在 Workspace 中的真实写作生成语气卡片）和 `@prep-for-meetings`；技能可以导入在其他平台制作的技能文件（[11 月产品页]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-tasks-product-page" >}})）。

## Task 线程与 Google Tasks 清单

Task 线程放在 Gemini 的侧栏，按就绪、需要关注、进行中筛选；删除线程会删除该任务、活动记录中的相关活动和关联计划，不删除已创建的文件、远程浏览器和远程代码执行数据（[帮助：查找与管理任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-find-and-manage-tasks" >}})）。

2026-10 改名后，「Tasks in Gemini」与待办应用 Google Tasks 同名。heysidekick 指出两者是不同的东西：Task 线程不会写入 Google Tasks 清单，要写入需在请求中指明清单；Google Tasks API 只记录日期、不记录时间（[heysidekick 辨析]({{< relref "/docs/gemini-spark/sources/community/2026-11-25-heysidekick-tasks-vs-google-tasks" >}})）。

推断：Task 的「记忆」分散在 Google 账号原始数据、Personal Intelligence、任务记忆、技能、任务线程与活动记录、远程浏览器和远程计算机几处，各有删除入口；任务记忆按主题给出了一个可查看的视图，但只覆盖其中一部分。

## 资料缺口

- 任务记忆的保存期限、容量、跨设备情况；与 Gemini「记忆摘要」的关系；任务记忆的独立实测。
- 任务记忆为什么不在加拿大、韩国、土耳其提供。
- Personal Intelligence 在任务中默认是否开启、不开启时任务能用哪些来源。
- 新 agent 持续对话的上下文长度与压缩方式；它是否使用任务记忆（加拿大、韩国没有任务记忆却在首批）。
- 多账号支持是否在计划中；Gemini 对话用于个性化搜索时是否包括任务数据。
- PersonalAgentEval 两个总分哪个是最终口径。

## 主要资料

- 官方：[帮助：任务中的记忆]({{< relref "/docs/gemini-spark/sources/official/2026-11-30-help-memory-in-tasks" >}})（任务记忆）；[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})、[帮助：邮件任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-email-tasks" >}})（信息来源）；[免费开放博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-tasks-gemini-free" >}})、[11 月产品页]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-tasks-product-page" >}})（官方定位、Gems 迁移、技能示例）；[帮助：技能]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-skills" >}})（技能）；[帮助：查找与管理任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-find-and-manage-tasks" >}})、[帮助：自定义应用]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-custom-apps" >}})。
- 媒体：[WIRED 上手]({{< relref "/docs/gemini-spark/sources/media/2026-05-29-wired-spark-hands-on" >}})、[The Verge 上手]({{< relref "/docs/gemini-spark/sources/media/2026-06-01-verge-spark-hands-on" >}})、[The Verge 旅行规划]({{< relref "/docs/gemini-spark/sources/media/2026-06-02-verge-spark-trip-planning" >}})、[TechRadar 五项实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-20-gemini-tasks-free-five-jobs" >}})、[Lifehacker 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-gemini-tasks-surprisingly-useful" >}})、[Techno360 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-19-techno360-tasks-free-india" >}})、[ZDNET 免费版限额]({{< relref "/docs/gemini-spark/sources/media/2026-11-18-zdnet-tasks-free-limits" >}})；[MarkTechPost 横评]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})。
- 社区：[heysidekick 辨析]({{< relref "/docs/gemini-spark/sources/community/2026-11-25-heysidekick-tasks-vs-google-tasks" >}})；[Freistyle AI 小企业对比]({{< relref "/docs/industry/sources/community/2026-11-05-ai-agents-compared-small-business" >}})、[PersonalAgentBench]({{< relref "/docs/industry/sources/community/2026-10-28-personal-agent-bench-micro1" >}})。
- 2026-12-13 补充：[Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}})（Personal Intelligence 要求的增删、History 改名进度、任务记忆未公告）、[帮助：查找与管理任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-find-and-manage-tasks" >}})（12-10 改称 History）、[一提示词管晨间]({{< relref "/docs/gemini-spark/sources/media/2026-12-06-howtogeek-morning-routine-one-prompt" >}})（Workspace 连接器设置）、[Bloomberg 五款对照]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})（单账号绑定、个性化搜索）、[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})（记忆维护得分与召回案例）、[Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}})（上下文窗口）、[十款常驻智能体对照]({{< relref "/docs/industry/sources/community/2026-12-03-beyond-chatbot-always-on-agents" >}})（任务记忆仅限付费）。
- 2027-01-01 补充：[新 Gemini agent]({{< relref "/docs/gemini-spark/sources/official/2026-12-14-new-gemini-agent" >}})、[帮助：Gemini 智能体]({{< relref "/docs/gemini-spark/sources/official/2026-12-31-help-use-manage-agent" >}})（持续对话、Workspace 前提、整体删除）、[CNET 初体验]({{< relref "/docs/gemini-spark/sources/media/2026-12-29-cnet-gemini-agent-first-time" >}})（不记得自己刚做过的操作）。
