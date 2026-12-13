---
title: "Gemini Spark：隐私"
linkTitle: "隐私"
weight: 90
analyzedAt: 2026-12-13
sourcesUntil: 2026-12-12
description: >
  使用 Task（原 Spark）必须开启 Gemini 活动记录（History，原 Keep Activity），第三方和实测所见的同意屏都提到训练和人工审核；11-30 起付费用户的任务记忆可能保存敏感细节，「不再提及」不等于删除；官方承认任务中会向网站、第三方应用和被呼叫的商家分享用户信息。11 月新增的短信不是端到端加密；数据删除分散在多个入口，他人信息如何处理没有说明。
---

## 概要

- 使用前提是开启 Gemini 活动记录，2026-11 起帮助页把 Keep Activity 改称 History（12-05 仍有两篇帮助文章用旧名，12-10「查找与管理任务」页也已改名）。Personal Intelligence 不再是前提，为满足 10 月短暂出现的要求而开启的用户可以关掉。Freistyle AI 引 Google 帮助页称，这意味着活动数据用于改进服务（包括训练），有部分人工审核，被审核的聊天最多保留 3 年；Easy AI How-Tos 实测时看到连接 Google Workspace 的同意屏也提到人工审核和数据可能用于训练。The Verge 转述 Google 承诺 Personal Intelligence「不会直接在你的 Gmail 收件箱上训练」。本库没有 Gemini 隐私政策原文，11 月的官方博客和帮助页也没有谈训练。
- 2026-11-30 起 Pro、Ultra 用户有任务记忆，可能保存饮食限制、家人关系、日程等敏感细节；关闭记忆会删除已保存的任务记忆，但「不再提及」某条记忆并不删除它。
- 官方列明会向外分享的信息：浏览时可能向网站分享姓名、联系方式、文件、偏好和敏感信息；自定义 MCP 应用可能拿到聊天和已连接应用中的数据；代打电话时向商家提供用户姓名和联系方式。
- 11-17 新增的渠道各有隐私规则：短信不是端到端加密，运营商可能访问；删除短信或邮件不删除 Gemini 中的记录，反之亦然；电话在录音线路上进行，摘要和完整记录存在用户的聊天中。
- 删除分散在多个入口：任务线程、远程浏览器、远程计算机、短信、邮件、Wallet 各自删除。远程浏览器数据在不活动一段时间后自动删除，远程计算机上的数据部分过期、部分保留到用户删除。
- 他人信息（配偶邮箱、宾客名单、通讯录、被呼叫的商家）如何处理，资料中只有商家可以退出电话这一条规则。
- 地区上，欧洲经济区、瑞士、英国和尼日利亚付费也不可用，官方没有说明原因；12-02 扩围后这份排除清单没有变。工作和学校账号仍不能用，Google 12-09 在 Workspace 推出的 Gemini Minis 是另一个产品。

## 训练与活动记录

| 说法 | 来源与口径 | 资料 |
| --- | --- | --- |
| 开启 Personal Intelligence 时，Gemini「不会直接在你的 Gmail 收件箱上训练」 | The Verge 转述 Google 的承诺，2026-06-01 | [The Verge 上手]({{< relref "/docs/gemini-spark/sources/media/2026-06-01-verge-spark-hands-on" >}}) |
| Tasks 必须开启 Keep Activity：活动数据用于改进服务（包括训练），有部分人工审核，被审核的聊天最多保留 3 年 | Freistyle AI 引 Google 帮助页，2026-10-28 访问 | [Freistyle AI 小企业对比]({{< relref "/docs/industry/sources/community/2026-11-05-ai-agents-compared-small-business" >}}) |
| 「默认用收件箱衍生的摘要训练」 | Top5Apps，未注出处 | [Top5Apps]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}}) |
| 产品页和帮助页「没有说明这些功能的训练政策」 | UseWhichTool，官方页面核查于 2026-11-21 至 12-03 | [UseWhichTool 13 款助手对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}}) |
| 任务需要开启 History | 帮助页，截至 2026-11-28；Keep Activity 改称 History | [帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})、[帮助：自定义应用]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-custom-apps" >}})、[帮助：购买与付款]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-purchases-payments" >}}) |
| 连接 Google Workspace 的同意屏提到人工审核，以及数据可能用于训练生成式 AI 模型 | Easy AI How-Tos 免费账号实测所见，2026-11-28 | [免费版 Tasks 实测（Easy AI How-Tos）]({{< relref "/docs/gemini-spark/sources/media/2026-11-28-how-to-use-gemini-tasks" >}}) |
| History 与 Keep Activity 是同一个设置，「只有一个控件」；完整统计指向作者另一篇「阻止 Gemini 用你的聊天记录做训练」的指南 | Plain AI Daily，12-05 复核帮助文章 | [Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}}) |
| 只有开启 History 时，任务才会列在侧栏中 | 帮助页，2026-12-10 原文更新时由 Keep Activity 改称 History | [帮助：查找与管理任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-find-and-manage-tasks" >}}) |

11 月新收的官方博客、产品页和六篇帮助页都没有谈训练；购买、电话等帮助页只链接到隐私中心的条目（如 agentic_calling），本库没有收这些条目（[帮助：代打电话]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-phone-calls" >}})、[帮助：购买与付款]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-purchases-payments" >}})）。官方博客强调用户可以随时断开应用、删除对话历史（[免费开放博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-tasks-gemini-free" >}})），产品页称 Task「不会不加区分地读取你的邮件」（[11 月产品页]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-tasks-product-page" >}})）。FreshSynapse 转引帮助页称，Tasks 是实验性功能，用户应留意运行中的 Task，「避免创建处理敏感信息的 Task」（[Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}})）。

隐私中心本身也有变动的痕迹：Plain AI Daily 记 Gemini 应用隐私中心标「最后更新：2026 年 10 月 13 日」，并新增一行「了解有关 Tasks in Gemini（以前称为 Spark）的更多信息」，这是改名唯一有日期的证据（[Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}})）。本库仍没有收隐私中心正文。

Personal Intelligence 可利用 Gmail、通讯录、Photos、搜索记录和 YouTube 记录。它在 2026-10 中旬被加入任务的要求清单，10-25 至 11-09 之间又被删去，Google 两次都没有公告；Plain AI Daily 据此提醒，为此开启的用户「现在可以把它关掉，仍然可以指派任务」（[Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}})）。另据 Bloomberg，Google 11 月下旬表示开始推出更个性化的搜索结果，依据是用户与 Gemini 的对话以及已连接的 Google 账户（[Bloomberg 五款对照]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})），是否包括任务对话没有说明。

推断：Task 仍没有「不训练」的开关可选，关闭 History 就用不了任务。11 月的免费开放把这一前提带给了六国的全部个人用户，12-02 的扩围又带给了更多地区，而训练与审核的口径仍只有第三方转述。Plain AI Daily 把 History 开关放在一篇讲如何阻止 Gemini 用聊天记录做训练的指南里讨论，说明第三方把它理解为训练相关的设置，但这不是官方说法。

## 任务中向外分享的信息

| 对象 | 可能分享什么 | 资料 |
| --- | --- | --- |
| 网站（本地 Chrome 或远程浏览器） | 对话，以及已连接应用、Personal Intelligence 等来源的姓名、联系方式、文件、偏好、敏感信息；健康、财务、证件号先请求许可 | [帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}}) |
| 自定义 MCP 应用 | 聊天及已连接应用、Personal Intelligence、技能、任务、已登录网站中的信息；数据发出后受对方隐私做法约束，应用可能索取超出所需的数据 | [帮助：自定义应用]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-custom-apps" >}}) |
| 被呼叫的商家 | 用户的姓名和联系方式（通话前用户审阅）；不分享付款和敏感账户信息 | [帮助：代打电话]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-phone-calls" >}}) |
| 商家（付款） | 用 AP2 令牌或虚拟卡号，实际卡号与商家分离 | [免费开放博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-tasks-gemini-free" >}})、[帮助：购买与付款]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-purchases-payments" >}}) |
| 邮件任务 | 使用账号中的家庭和单位地址；搜索服务的近期活动只在已连接时使用 | [帮助：邮件任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-email-tasks" >}}) |

Mac 上加入「已连接的文件夹」的公共云盘，其中被共享的数据对所有能访问该云盘的人可见（[帮助：Mac 上的任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-on-mac" >}})）。

## 保存与删除

| 数据 | 保存与删除 | 资料 |
| --- | --- | --- |
| 任务线程 | 删除线程同时删除活动记录中的相关活动和关联计划；不删除已创建的文件、远程浏览器和远程计算机数据；关闭 History 时任务不列在侧栏 | [帮助：查找与管理任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-find-and-manage-tasks" >}}) |
| 远程浏览器（Cookie 等） | 为后续会话保存，设定的不活动时间后自动删除；可在设置中手动删除。Plain AI Daily 记 Google 在 11-12 至 11-21 之间把「可能会自动删除」改为「会在一段闲置期后自动删除」，闲置期长度仍未公布（12-06 读取） | [帮助：任务权限]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-task-permissions" >}})、[Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}}) |
| 远程计算机 | 所有任务共用；工具、配置、令牌、命令历史和文件部分过期、部分保留到用户删除；可一键删除；关闭网络访问时删除其中文件和工具 | [帮助：远程计算机]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-remote-computer" >}}) |
| 关闭任务模式 | 删除远程浏览器和远程计算机数据；不清除本地 Chrome 数据；任务、线程、计划、文件保留 | [帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}}) |
| 短信、邮件 | 删除消息或邮件不删 Gemini 中的记录，反之亦然；短信不是端到端加密，运营商可能访问 | [帮助：短信任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-text-tasks" >}})、[帮助：邮件任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-email-tasks" >}}) |
| 电话 | 摘要和完整记录保存在用户的聊天中 | [帮助：代打电话]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-phone-calls" >}}) |
| 任务记忆 | 按主题保存，可查看编辑；关闭记忆即删除；「不再提及」只隐藏不删除；临时聊天不创建；关闭 History 后不新建也不使用，但仍可管理已有的 | [帮助：任务中的记忆]({{< relref "/docs/gemini-spark/sources/official/2026-11-30-help-memory-in-tasks" >}}) |
| Mac 文件备份 | 开始新任务时或 24 小时后删除 | [帮助：Mac 上的任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-on-mac" >}}) |

各类数据的具体保存期限，除 Mac 备份的 24 小时和第三方转述的人工审核 3 年外，资料中没有。

## 他人信息

实测中 Task 大量使用他人信息：The Verge 作者没说名字，Spark 就从邮件里找到妻子的邮箱，后来又直呼作者父母的名字（[The Verge 上手]({{< relref "/docs/gemini-spark/sources/media/2026-06-01-verge-spark-hands-on" >}})、[The Verge 旅行规划]({{< relref "/docs/gemini-spark/sources/media/2026-06-02-verge-spark-trip-planning" >}})）；WIRED 的宾客名单把作者同住的男友写成「密友」（[WIRED 上手]({{< relref "/docs/gemini-spark/sources/media/2026-05-29-wired-spark-hands-on" >}})）；官方博客的示例中，Gemini 主动提议给另一位家长发短信调换接送（[免费开放博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-tasks-gemini-free" >}})）。

任务记忆可能保存提示中提到的家人和其他关系，帮助页只建议用户避免提交不想被保存的敏感信息（[帮助：任务中的记忆]({{< relref "/docs/gemini-spark/sources/official/2026-11-30-help-memory-in-tasks" >}})）。唯一针对他人的官方规则是电话：Gemini 开头声明自己是 AI、在录音线路上通话，商家可以随时退出（[帮助：代打电话]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-phone-calls" >}})）。

## 实测者的感受

- WIRED 作者授权 Gmail、Docs、Calendar 后写道「隐私，再见」（[WIRED 上手]({{< relref "/docs/gemini-spark/sources/media/2026-05-29-wired-spark-hands-on" >}})）。
- The Verge 作者称 Spark 把数据当作需要挖掘的东西而不是需要保护的东西，「永远无法摆脱被监视的感觉」（[The Verge 旅行规划]({{< relref "/docs/gemini-spark/sources/media/2026-06-02-verge-spark-trip-planning" >}})）。
- Chase Keating 的评分卡中「你的数据」一项给 C，称 Task「免费、简单，但钥匙在 Google 手里」（[Chase Keating 分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})，作者自述未用过）。ZDNET 则认为，鉴于 Muse 的声誉，有人会觉得 Task 没那么激进或有风险（[ZDNET 免费版限额]({{< relref "/docs/gemini-spark/sources/media/2026-11-18-zdnet-tasks-free-limits" >}})）。
- Freistyle AI 建议只用与私人生活无关的账号使用 Tasks，客户个人信息、付款详情、密码、合同都不要放进去（[Freistyle AI 小企业对比]({{< relref "/docs/industry/sources/community/2026-11-05-ai-agents-compared-small-business" >}})）。

## 地区与账号

2026-12-02 起，Gemini 应用支持的所有地区都可免费使用，欧洲经济区、尼日利亚、瑞士、英国除外；只支持个人账号（[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})、[9to5Google：190 国免费]({{< relref "/docs/gemini-spark/sources/media/2026-12-02-9to5google-tasks-free-190-countries" >}})）。Techno360 称这些地区「付费也不可用」，没有时间表（[Techno360 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-19-techno360-tasks-free-india" >}})）。Plain AI Daily 指出，这句排除说明在 11-30 至 12-02 的改写中「一字未动」（[Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}})）；FreshSynapse 也称帮助页没有提到能在这些地区解锁 Tasks 的套餐，Google 没有给出理由（[Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}})）。12-03 Google 中东北非博客宣布 Tasks 向当地所有 Gemini 用户免费，脚注内容资料未收（[Tasks 中东北非免费]({{< relref "/docs/gemini-spark/sources/official/2026-12-03-tasks-gemini-mena-free" >}})）。各资料对免费范围的说法不一致，详见[开放与价格]({{< relref "/docs/gemini-spark/analysis/access-pricing" >}})。

任务记忆的地区范围更窄，另外排除加拿大、韩国、土耳其（[帮助：任务中的记忆]({{< relref "/docs/gemini-spark/sources/official/2026-11-30-help-memory-in-tasks" >}})）；Plain AI Daily 称这是唯一出现这三国的地方（[Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}})）。官方没有说明排除原因。

工作和学校账号仍被排除（[Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}})、[Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}})）。面向企业的是 Google 12-09 在 Workspace 推出的 Gemini Minis，供 Business 和 Enterprise 客户使用，代理人有自己的企业账号，与 Tasks 是两个产品（[Toolcolumn 按套餐对照]({{< relref "/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan" >}})、[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})）。

## 资料缺口

- Gemini 隐私政策与 History 说明原文：任务数据是否训练、人工审核范围、保存期限。
- 隐私中心的 agentic_calling、购物数据等条目。
- 电话录音的保存期限与商家一侧的数据处理；他人信息的处理规则。
- 排除欧洲经济区、英国等地的原因；任务记忆另外排除加拿大、韩国、土耳其的原因。
- 任务记忆的保存期限；远程浏览器数据的闲置删除期限。
- 个性化搜索使用 Gemini 对话的范围，是否包括任务。

## 主要资料

- 官方：[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})、[帮助：自定义应用]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-custom-apps" >}})、[帮助：查找与管理任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-find-and-manage-tasks" >}})（前提、分享、删除）；[帮助：任务中的记忆]({{< relref "/docs/gemini-spark/sources/official/2026-11-30-help-memory-in-tasks" >}})（任务记忆）；[帮助：远程计算机]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-remote-computer" >}})、[帮助：任务权限]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-task-permissions" >}})（远程计算机与浏览器）；[帮助：短信任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-text-tasks" >}})、[帮助：邮件任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-email-tasks" >}})、[帮助：代打电话]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-phone-calls" >}})、[帮助：购买与付款]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-purchases-payments" >}})（新渠道）；[免费开放博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-tasks-gemini-free" >}})、[11 月产品页]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-tasks-product-page" >}})、[帮助：Mac 上的任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-on-mac" >}})。
- 媒体：[WIRED 上手]({{< relref "/docs/gemini-spark/sources/media/2026-05-29-wired-spark-hands-on" >}})、[The Verge 上手]({{< relref "/docs/gemini-spark/sources/media/2026-06-01-verge-spark-hands-on" >}})、[The Verge 旅行规划]({{< relref "/docs/gemini-spark/sources/media/2026-06-02-verge-spark-trip-planning" >}})、[Techno360 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-19-techno360-tasks-free-india" >}})、[免费版 Tasks 实测（Easy AI How-Tos）]({{< relref "/docs/gemini-spark/sources/media/2026-11-28-how-to-use-gemini-tasks" >}})、[ZDNET 免费版限额]({{< relref "/docs/gemini-spark/sources/media/2026-11-18-zdnet-tasks-free-limits" >}})、[9to5Google：190 国免费]({{< relref "/docs/gemini-spark/sources/media/2026-12-02-9to5google-tasks-free-190-countries" >}})。
- 社区：[Freistyle AI 小企业对比]({{< relref "/docs/industry/sources/community/2026-11-05-ai-agents-compared-small-business" >}})、[Top5Apps]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})、[Chase Keating 分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})。
- 2026-12-05 补充：[UseWhichTool 13 款助手对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}})（核查官方页面未见训练政策）。
- 2026-12-13 补充：[Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}})（History 改名进度、Personal Intelligence 要求增删、隐私中心 10-13 更新、远程浏览器删除措辞、地区排除未变）、[帮助：查找与管理任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-find-and-manage-tasks" >}})（12-10 改称 History）、[Bloomberg 五款对照]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})（个性化搜索）、[Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}})（帮助页提醒避免敏感信息、地区与账号）、[Tasks 中东北非免费]({{< relref "/docs/gemini-spark/sources/official/2026-12-03-tasks-gemini-mena-free" >}})（中东北非免费）、[Toolcolumn 按套餐对照]({{< relref "/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan" >}})、[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})（Gemini Minis）。
