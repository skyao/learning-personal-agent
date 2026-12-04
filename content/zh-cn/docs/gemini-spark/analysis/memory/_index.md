---
title: "Gemini Spark：记忆与上下文"
linkTitle: "记忆与上下文"
weight: 20
analyzedAt: 2026-12-04
sourcesUntil: 2026-11-29
description: >
  Task（原 Spark）不另建记忆，上下文直接来自用户的 Google 账号：Personal Intelligence、Gmail 与 Workspace、相册、位置和已登录网站；第三方称之为「账号即记忆」。实测个人化程度很高，但人际关系会判断错；用户可显式管理的长期上下文主要是技能。
---

## 概要

- 上下文来自用户已有的 Google 账号：帮助页列出的来源是已连接应用、技能、对话、任务、已登录网站、Personal Intelligence 和位置。MarkTechPost 把这种做法归为「账号即记忆」，与 OpenClaw 一类可编辑的记忆文件、Dots 和 Muse 的厂商笔记对照。
- 前提是开启 Gemini 应用的活动记录（History，2026-11 前称 Keep Activity）；Google 应用的连接默认关闭，要在设置中开启。「选择加入 Personal Intelligence」的要求在 2026-11-10 从帮助页删去。
- 官方的卖点正是这一点：邮件、日历、密码、照片、文件和支付卡已经在 Google，「不需要把它们发送到别处」。
- 实测中个人化程度最突出，也最让人不安：从邮件里找到配偶邮箱、宠物名、饮食禁忌、订单和退货期限；但人际关系会判断错，WIRED 作者同住的男友被写成「密友」。
- 用户能显式管理的长期上下文主要是技能（可复用的指令加文件，`SKILL.md` 格式）。2026-11 起技能可以分享，Gems 逐步迁移为技能。
- Task 自己如何形成、更新、遗忘记忆，官方没有说明；第三方提到任务设置里有「管理任务记忆」入口，细节未见。

## 上下文来自 Google 账号

帮助页列出任务可使用的信息来源：已连接应用、技能、对话、任务、已登录网站、Personal Intelligence 和位置；Personal Intelligence 包括对过去 Gemini 对话的记忆、给 Gemini 的指令和与之配合的 Google 已连接应用；Gemini Notebook、通讯录、Google 相册也可用（[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})）。邮件任务还会用账号中保存的家庭和单位地址；搜索服务的近期活动只在已连接时使用（[帮助：邮件任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-email-tasks" >}})）。

官方博客举的例子是：Personal Intelligence 已知用户开 2019 款 Honda Odyssey 和住址，代打电话时就能找到附近的经销商；作者（Gemini 应用副总裁）称，邮件、日历、密码、照片、文件和支付卡已在 Google 的人，Gemini 是个人助手的最佳选择（[免费开放博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-tasks-gemini-free" >}})）。官方同时强调 Task「不会不加区分地读取你的邮件」，只在用户指挥下工作（[11 月产品页]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-tasks-product-page" >}})）。

授权条件的变化：

| 时间 | 条件 | 资料 |
| --- | --- | --- |
| 2026-10-28 前后 | 开启 Keep Activity，并主动选择加入 Personal Intelligence | [Freistyle AI 小企业对比]({{< relref "/docs/industry/sources/community/2026-11-05-ai-agents-compared-small-business" >}})（引帮助页） |
| 2026-11-10 | 帮助页删去「选择加入 Personal Intelligence」，Keep Activity 仍是前提 | [帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})（收录说明记载） |
| 2026-11-28 | Keep Activity 改称 History，仍是前提；关闭时任务不列在侧栏，自定义应用不可用 | [帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})、[帮助：自定义应用]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-custom-apps" >}})、[帮助：查找与管理任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-find-and-manage-tasks" >}}) |

实测者的经验一致：Lifehacker 称 Task 在已开启 Personal Intelligence、连接 Gmail、Drive、相册时效果最好（[Lifehacker 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-gemini-tasks-surprisingly-useful" >}})）；The Verge 作者用 Google 账号约二十年，认为 Spark 有大量数据可用（[The Verge 上手]({{< relref "/docs/gemini-spark/sources/media/2026-06-01-verge-spark-hands-on" >}})）。

MarkTechPost 把 Spark 归入「账号即记忆」一类：依靠用户的 Google 数据而不是单独的记忆文件，Google 没有说明像 OpenClaw 那样可独立编辑的记忆库（[MarkTechPost 横评]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})）。Techno360 提到任务设置中有「管理任务记忆」的入口，没有展开（[Techno360 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-19-techno360-tasks-free-india" >}})）。

## 实测：个人化强，关系判断会错

| 实测 | 用上了什么 | 出错的地方 | 资料 |
| --- | --- | --- | --- |
| WIRED，2026-05 Beta 首周 | 从邮件找到已在筹备的派对，五页行程含定金所用信用卡后四位 | 同住男友被写成「密友和经常同行的伙伴」，作者本人不在宾客名单 | [WIRED 上手]({{< relref "/docs/gemini-spark/sources/media/2026-05-29-wired-spark-hands-on" >}}) |
| The Verge，2026-06 | 没说名字就找到妻子邮箱；找到文件名不含「budget」的预算表；规划旅行时用上狗名、孩子年龄、妻子不吃洋葱、已买的演唱会票 | 邮件提到不存在的报名表；给妻子的邮件语气像业务同事 | [The Verge 上手]({{< relref "/docs/gemini-spark/sources/media/2026-06-01-verge-spark-hands-on" >}})、[The Verge 旅行规划]({{< relref "/docs/gemini-spark/sources/media/2026-06-02-verge-spark-trip-planning" >}}) |
| TechRadar，2026-11 免费开放后 | 从 Gmail 找到毛衣订单，核对退货资格并预填退货表单 | — | [TechRadar 五项实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-20-gemini-tasks-free-five-jobs" >}}) |
| Lifehacker，2026-11 | 从 Gmail 汇总订阅服务，跨美元和卢比折算成卢比 | — | [Lifehacker 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-gemini-tasks-surprisingly-useful" >}}) |

推断：从 WIRED 的例子看，Task 能从交易和行程记录里拼出事实，却缺少对人际关系的可靠判断；关系是从关键词和共同行程推出的，而不是用户声明过的。

## 技能：用户可管理的长期上下文

技能是保存下来的可复用指令加补充文件，聊天和任务通用，可以组合；规则包括上传总大小不超过 100 MB、名称全小写用连字符、根目录有 `SKILL.md`，脚本不能联网（[帮助：技能]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-skills" >}})）。技能最早是 Spark 的功能，2026-09-30 起扩展到普通聊天（[帮助：技能]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-skills" >}}) 收录说明）。

2026-11 的变化：

- 技能可以分享，只有所有者和 Editor 能分享，访问级别分 Viewer 与 Editor，附带笔记本的技能暂不能分享（[帮助：技能]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-skills" >}})）。
- 关闭 History 时技能仍可用，但依赖它的功能不可用，例如无法访问日历和云端硬盘（[帮助：技能]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-skills" >}})）。
- Gems 逐步迁移为技能：个人账号从 2026-11 起，Workspace 商业、企业和非营利客户从 2027-03 起，教育客户从 2027-06 起（[11 月产品页]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-tasks-product-page" >}})）。
- 产品页的示例技能有 `@match-my-writing-style`（从用户在 Workspace 中的真实写作生成语气卡片）和 `@prep-for-meetings`；技能可以导入在其他平台制作的技能文件（[11 月产品页]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-tasks-product-page" >}})）。

## Task 线程与 Google Tasks 清单

Task 线程放在 Gemini 的侧栏，按就绪、需要关注、进行中筛选；删除线程会删除该任务、活动记录中的相关活动和关联计划，不删除已创建的文件、远程浏览器和远程代码执行数据（[帮助：查找与管理任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-find-and-manage-tasks" >}})）。

2026-10 改名后，「Tasks in Gemini」与待办应用 Google Tasks 同名。heysidekick 指出两者是不同的东西：Task 线程不会写入 Google Tasks 清单，要写入需在请求中指明清单；Google Tasks API 只记录日期、不记录时间（[heysidekick 辨析]({{< relref "/docs/gemini-spark/sources/community/2026-11-25-heysidekick-tasks-vs-google-tasks" >}})）。

推断：Task 的「记忆」分散在 Google 账号原始数据、Personal Intelligence、技能、任务线程与活动记录、远程浏览器和远程计算机几处，各有删除入口，没有一个统一的「Task 记得什么」视图。

## 资料缺口

- Task 是否从任务中沉淀长期记忆；「管理任务记忆」入口的内容。
- Personal Intelligence 与 Task 的具体关系，删去「选择加入」后的默认状态。
- 免费档与付费档在上下文来源上是否有差别。

## 主要资料

- 官方：[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})、[帮助：邮件任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-email-tasks" >}})（信息来源）；[免费开放博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-tasks-gemini-free" >}})、[11 月产品页]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-tasks-product-page" >}})（官方定位、Gems 迁移、技能示例）；[帮助：技能]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-skills" >}})（技能）；[帮助：查找与管理任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-find-and-manage-tasks" >}})、[帮助：自定义应用]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-custom-apps" >}})。
- 媒体：[WIRED 上手]({{< relref "/docs/gemini-spark/sources/media/2026-05-29-wired-spark-hands-on" >}})、[The Verge 上手]({{< relref "/docs/gemini-spark/sources/media/2026-06-01-verge-spark-hands-on" >}})、[The Verge 旅行规划]({{< relref "/docs/gemini-spark/sources/media/2026-06-02-verge-spark-trip-planning" >}})、[TechRadar 五项实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-20-gemini-tasks-free-five-jobs" >}})、[Lifehacker 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-gemini-tasks-surprisingly-useful" >}})、[Techno360 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-19-techno360-tasks-free-india" >}})；[MarkTechPost 横评]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})。
- 社区：[heysidekick 辨析]({{< relref "/docs/gemini-spark/sources/community/2026-11-25-heysidekick-tasks-vs-google-tasks" >}})；[Freistyle AI 小企业对比]({{< relref "/docs/industry/sources/community/2026-11-05-ai-agents-compared-small-business" >}})。
