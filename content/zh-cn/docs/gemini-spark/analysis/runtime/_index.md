---
title: "Gemini Spark：运行环境"
linkTitle: "运行环境"
weight: 10
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  Task（原 Spark）在 Google Cloud 的 Agent Compute Engine 上运行，每个账号一台硬件隔离虚拟机；上网有本地 Chrome 和云端远程浏览器两条路径，另有一台所有任务共用、默认不联网的远程计算机；Mac 应用 11-19 起能在隔离的后台窗口里操作本机应用。
---

## 概要

- 官方在 2026-11-17 首次说明运行环境：任务在 Google Cloud 的 Agent Compute Engine 上运行，用的是「专属于你的账号、从不与其他用户共享的硬件隔离虚拟机」，沙箱由安全红队定期测试。此前只有第三方综述的「专用虚拟机」「临时 VM」说法，未注出处。
- 上网有两条路径：用户桌面上的 Chrome（可用已登录的网站，设备和 Chrome 要开着），或云端的远程浏览器（设备关机也继续，遇到登录就暂停等用户接管）。有订阅的用户可以设成「让 Gemini 决定」或「仅使用远程浏览器」。
- 2026-12-14 的新 agent 用同一套环境：后台网络工作跑在专用、硬件隔离的虚拟机里，由 Agent Compute Engine 驱动；进度在 Activity 中看，可以随时接管屏幕。它与 Task 共用 15 个任务的并发上限和算力限额。
- 远程计算机负责运行代码、处理文件，用户所有任务共用同一台；默认不联网，网络访问要在任务设置中手动开启，关闭时立即删除其中的文件和工具。
- 2026-11-19 起，Mac 应用的 computer use 在 Gemini 自己的隔离后台窗口里操作本机文件、桌面应用和网页，不占用用户的屏幕和光标；面向美国的 Plus、Pro、Ultra 订阅者。
- 硬性限制：同一时刻最多 15 个任务运行；用量按计算量计，随订阅档位提高，具体额度未公开。
- 截至 2026-12-10 的第三方对照大多沿用每个账号一台硬件隔离虚拟机的官方口径；Personal Agent 深度调研（12-02）写的「每个任务启动一台临时 VM」没有出处，与官方说法不同。
- 任务与 Mac 的 computer use 是两项功能：任务在 Google 一侧运行，computer use 操作用户自己的 Mac；后者限美国 Plus、Pro、Ultra 订阅者，不随任务的免费开放（各资料对免费范围说法不一，见[开放与价格]({{< relref "/docs/gemini-spark/analysis/access-pricing" >}})）。

## Agent Compute Engine：每个账号一台隔离虚拟机

官方博客称，给 Gemini 分配任务时，它使用 Google Cloud 的 Agent Compute Engine，在「专属于你的账号、从不与其他用户共享的硬件隔离虚拟机」中工作，沙箱「只是多层防御中的一层」，由安全红队定期测试（[免费开放博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-tasks-gemini-free" >}})）。帮助页说法一致：Gemini 在云端运行，而不是在用户的手机或电脑上，设备关机后任务继续（[帮助：计划]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-schedules" >}})）。第三方资料随后采用了这一口径（[Techno360 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-19-techno360-tasks-free-india" >}})、[Muse 替代品对照]({{< relref "/docs/industry/sources/media/2026-11-25-meta-muse-alternatives-9-agents" >}})）。2026-12-03 的中东北非官方博客原样重复了这段说明，并称建好任务后可以关闭浏览器或让笔记本休眠，任务在云端继续运行直至完成（[Tasks 中东北非免费]({{< relref "/docs/gemini-spark/sources/official/2026-12-03-tasks-gemini-mena-free" >}})）。

数位时代转述的 Google 说明相同：每个账号的任务在专属、与其他用户隔离的虚拟机中运行，关闭应用后在云端继续，完成后通知（[数位时代实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-30-bnext-gemini-tasks-hands-on" >}})）。

这改写了此前的资料状况：11-17 之前，「Google Cloud 专用虚拟机」只出自 Datawhale 综述和几乎逐句沿用它的鸿煊（[Datawhale 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})、[鸿煊]({{< relref "/docs/industry/sources/community/2026-11-06-hongxuan-what-is-new" >}})），iThome 的每项任务一台临时 VM（[iThome 五款比较]({{< relref "/docs/industry/sources/media/2026-10-02-ithome-five-proactive-agents" >}})）也未注出处。官方口径是「每个账号」，不是「每项任务」。

12 月的第三方对照大多采用每账号口径：十款常驻智能体对照（核查于 12-04）写作「每账号硬件隔离虚拟机」，含浏览器与代码执行（[十款常驻智能体对照]({{< relref "/docs/industry/sources/community/2026-12-03-beyond-chatbot-always-on-agents" >}})）；FreshSynapse 写作每个 Task 都在「每个账户专属的硬件隔离虚拟机中运行」（[Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}})，同文另一译本 [Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}})，两篇都是案头对照，未实测）；维络曲线写作「每位用戶一台硬體隔離的 VM」（[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})）；四智能体同题实测转述 Google 的同一说法（[四智能体同题实测]({{< relref "/docs/industry/sources/media/2026-12-02-four-agent-same-prompt-test" >}})）。例外是 Personal Agent 深度调研（12-02），称 Spark「每个任务启动一台临时 VM，任务结束就销毁」，与 iThome 的说法相同，也没有注明出处（[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})）。

虚拟机规格、休眠与回收，官方仍没有写。AI Navigator 在 Task 中询问时看到的工作环境是 Debian GNU/Linux 12，用户名 spark，步骤里还出现名为 gemini-spark-instructions 的技能（[AI Navigator 任务长测]({{< relref "/docs/gemini-spark/sources/community/2026-12-14-ai-navigator-gemini-task" >}})），说明改名后内部仍沿用 Spark。

新 agent 的说法相同：官方 12-14 称后台网络工作运行在专用的硬件隔离虚拟机中（[新 Gemini agent]({{< relref "/docs/gemini-spark/sources/official/2026-12-14-new-gemini-agent" >}})）；ZDNET 转述 Google 的说法，这台虚拟机专属于用户的账户，从不与其他用户共享（[ZDNET 代打电话]({{< relref "/docs/gemini-spark/sources/media/2026-12-20-zdnet-gemini-agent-calls" >}})）。

## 本地 Chrome 与云端远程浏览器

| 路径 | 在哪里运行 | 能用什么 | 设备要求 | 资料 |
| --- | --- | --- | --- | --- |
| Chrome 自动浏览 | 用户桌面上的本地 Chrome | 用户已登录的网站；经许可可用 Password Manager 中的登录信息 | 设备和 Chrome 保持唤醒；不可用时可能改用远程浏览器；目前仅桌面端 | [帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}}) |
| 远程浏览器 | 云端单独的浏览器 | 一般网站；Cookie 等登录状态为后续会话保存，设定的不活动时间后自动删除 | 设备关机也继续；登录等步骤暂停等用户接管；帮助页称「仅在移动设备上使用远程浏览器」 | [帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})、[帮助：任务权限]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-task-permissions" >}}) |

有 Google AI 订阅的用户可以在任务权限中选择浏览方式：「让 Gemini 决定」（每项任务在本机 Chrome 与远程浏览器之间选）或「仅使用远程浏览器」（外出、设备不可用时）（[帮助：任务权限]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-task-permissions" >}})）。Plain AI Daily 转述帮助页时也记下了这道订阅门槛（[Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}})）。Chrome 自动浏览 2026-07-30 上线（[Chrome 集成]({{< relref "/docs/gemini-spark/sources/official/2026-07-30-spark-chrome" >}})）；TechRadar 8 月的实测中，开启「Let Gemini browse for you」后 Spark 先展示计划再动手，作者称关闭浏览器后也能继续（[TechRadar Chrome 实测]({{< relref "/docs/gemini-spark/sources/media/2026-08-05-gemini-spark-chrome-hands-on" >}})）。

用户阻止网页浏览后，Gemini 可能改用远程浏览器、其他工具，或放弃任务（[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})）。AI Navigator 从自己的桌面 Chrome 派出只看网站的任务，实际运行的仍是远程浏览器，本地没有打开新标签页；该账号是 AI Pro、Windows 网页版，12-14 查看设置时没有帮助页所说的浏览方式选项（[AI Navigator 任务长测]({{< relref "/docs/gemini-spark/sources/community/2026-12-14-ai-navigator-gemini-task" >}})）。

UseWhichTool 12-08 修订版称，Gemini in Chrome 在电脑上的自动浏览开放到美国与印度，需要 Google AI Plus、Pro 或 Ultra，年满 18 岁（[UseWhichTool 13 款助手对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}})）。该文引的是 Gemini in Chrome 的帮助页，没有说明它与任务的 Chrome 自动浏览（最初仅美国，见 [Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}})）是否同一项开放。

## 远程计算机：所有任务共用，默认不联网

2026-11 的帮助页单独说明了远程计算机（[帮助：远程计算机]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-remote-computer" >}})）：

- **用途**：运行代码、处理文档与数据、制图、下载开源音视频工具等；任务需要额外算力或编程工具时 Gemini 自动使用。可生成 .pdf、.docx、.xlsx、.pptx、代码、.html、图像、.mp3、.mp4、.zip 等文件（[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})）。
- **共用**：「Gemini 在你所有任务中使用同一台远程计算机」，其中存有工具和软件、个人配置、工具登录令牌、命令历史和文件；部分在设定时间后过期，部分保留到用户删除。
- **网络**：默认不连互联网；用户在任务设置中开启「远程计算机的网络访问」后才能上网、装软件包、调外部 API，官方称网络访问「正在逐步开放」。关闭网络访问会立即断网，并删除远程计算机上保存的文件和工具。
- **可见与删除**：任务线程顶部「计算机」可查看已执行代码的快照；任务设置中「删除远程代码执行」一键删除；也可以问 Gemini 存了哪些数据。
- **终端**：远程计算机的设置只在移动应用和网页应用中。

关闭任务模式会删除远程浏览器数据和远程代码执行数据，不清除本地 Chrome 的数据；任务、线程、计划和文件保留，计划在任务模式关闭期间不运行（[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})）。

共用的后果有实测：AI Navigator 让 Gemini 执行 `ls` 后，看到早上另一项任务留下的脚本和 .xlsx 仍在另一个会话的目录里，而 Gemini 起初回答没有残留（[AI Navigator 任务长测]({{< relref "/docs/gemini-spark/sources/community/2026-12-14-ai-navigator-gemini-task" >}})）。同一账号的网络访问设置是打开的，与帮助页所写的默认关闭不同，作者没有说明是否自己开过。

推断：所有任务共用一台、令牌与文件长期保留，意味着一项任务中引入的恶意代码可能影响后续任务；官方在开启网络访问时专门提示了这一风险（详见[安全]({{< relref "/docs/gemini-spark/analysis/security" >}})）。

## Mac：本机文件与 computer use

Mac 应用最早用于本机文件：只能看到用户加入「已连接的文件夹」的文件，改动前做临时备份，24 小时后删除；7 月 14 日起可以从另一台设备让 Gemini 在 Mac 上执行操作（[帮助：Mac 上的任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-on-mac" >}})、[更新日志]({{< relref "/docs/gemini-spark/sources/official/2026-07-17-whats-new-for-spark" >}})）。

2026-11-19 推出的 computer use 把范围扩到桌面应用：Gemini 在自己的隔离后台窗口里工作，聊天中有实时预览，不占用用户的屏幕和光标，可以跨本地文件、桌面应用和网页完成杂务（[Mac computer use 博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-19-computer-use-mac" >}})、[发布说明 11-17]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-release-notes-tasks" >}})）。条件是 Apple Silicon、macOS Sequoia 15.0 及以上，美国、英语、18 岁以上、个人账号，面向 Plus、Pro、Ultra 订阅者，逐步推出（[Mac computer use 博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-19-computer-use-mac" >}})）。可访问的应用由「已屏蔽的应用」「已允许的应用」两个列表控制（[帮助：任务权限]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-task-permissions" >}})）。

Plain AI Daily 专门区分了两者：任务在 Google 一侧运行，触及已连接应用和网络，据该文 12-02 起不需要 Google AI 套餐；computer use「操作你自己 Mac 上的软件」，需要 Plus、Pro 或 Ultra，仅美国、英语、Apple Silicon（[Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}})）。十款常驻智能体对照的 Gemini 卡片写着「云优先，另加 Mac 电脑控制（美国）」，能力矩阵的「本地」一列却填「?」，同一篇内不一致（[十款常驻智能体对照]({{< relref "/docs/industry/sources/community/2026-12-03-beyond-chatbot-always-on-agents" >}})）。

MarkTechPost 横评称 Spark「无法直接访问你本地系统上的文件」，并认为这限制了出事时的影响范围（[MarkTechPost 横评]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})）；这一说法与 Mac 应用的本机文件功能和 11-19 的 computer use 都不符。

## 并发与用量上限

- 同一时刻最多 15 个任务运行，达到上限要等任务完成；已有 15 个任务运行时计划不会触发（[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})、[帮助：计划]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-schedules" >}})）。
- 用量按计算量计，Google AI 订阅档位越高，用量限制越高，接近上限时 Gemini 会提示（[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})）。Techno360 称 Google 不公布免费档的确切额度（[Techno360 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-19-techno360-tasks-free-india" >}})）；ZDNET 称免费版单次最多使用 5 小时，作者 10 月在 AI Pro 上跑四项较重的测试只用了 5 小时额度的 20%（[ZDNET 免费版限额]({{< relref "/docs/gemini-spark/sources/media/2026-11-18-zdnet-tasks-free-limits" >}})）。档位与额度详见[开放与价格]({{< relref "/docs/gemini-spark/analysis/access-pricing" >}})。
- 计划的运行时间是大致的，高流量期可能延迟（[帮助：计划]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-schedules" >}})）。
- 12 月的第三方资料都按 15 个写：Plain AI Daily、FreshSynapse 引帮助页（[Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}})、[Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}})）；Toolcolumn 12-11 版写作「最多同时 15 个任务和 50 个日程」（[Toolcolumn 按套餐对照]({{< relref "/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan" >}})）。
- Bloomberg 记者试用几周后称，Task 模式通常比普通聊天消耗更多 token；Gemini 可以指定某项任务使用哪个模型，以便节省用量，Grok Bot 不行（[Bloomberg 五款对照]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})）。模型档位详见[模型]({{< relref "/docs/gemini-spark/analysis/models" >}})。

第三方对并发数的说法不一：Techno360 和 heysidekick 引帮助页写 15 个（[Techno360 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-19-techno360-tasks-free-india" >}})、[heysidekick 辨析]({{< relref "/docs/gemini-spark/sources/community/2026-11-25-heysidekick-tasks-vs-google-tasks" >}})）；Lifehacker 称免费档最多 10 个任务、AI Pro 50 个（[Lifehacker 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-gemini-tasks-surprisingly-useful" >}})）。10 与 50 是官方的活跃计划上限（[帮助：计划]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-schedules" >}})），Lifehacker 的说法应是把计划数当成了任务数。

## 网站拦截

实测中卡住任务的往往不是运行环境，而是目标网站：WIRED 订寿司店触发验证码失败（[WIRED 上手]({{< relref "/docs/gemini-spark/sources/media/2026-05-29-wired-spark-hands-on" >}})）；The Verge 订 Airbnb 被网站的认证政策挡住（[The Verge 旅行规划]({{< relref "/docs/gemini-spark/sources/media/2026-06-02-verge-spark-trip-planning" >}})）；Lifehacker 11 月的价格监控中，Amazon「立刻」拦截，印度零售商 Croma 可以打开（[Lifehacker 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-gemini-tasks-surprisingly-useful" >}})）。官方博客承认部分网站上 Gemini 会走完大部分流程后把屏幕交还用户点最后一个按钮，并称正与主要网站和安全服务商合作，主张「开放、可验证的标准」（[免费开放博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-tasks-gemini-free" >}})）。Deepwater 的实测中，Walmart 的 CAPTCHA 迫使 Gemini 交给人接管（[Deepwater 六款实测]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})）。

维络曲线把这归为纯云端路线的共同缺点：Muse、Dots、Duet、Gemini Tasks 每位用户一台云端虚拟机，手机关机、笔记本合上任务照跑，但遇到需要登录公司内网或网站封锁云端连线时无能为力（[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})）。

## 资料缺口

- 新 agent 的虚拟机与 Task 的远程计算机是不是同一台；官方链接的 Agent Compute Engine 深度文章未收。
- 虚拟机规格、休眠与回收；Agent Compute Engine 的技术说明。
- 本地 Chrome 与远程浏览器之间如何选择；「仅在移动设备上使用远程浏览器」的确切含义。
- 远程计算机网络访问开放到哪些用户；各项数据的过期时间。
- 各档位的计算量额度。
- Gemini in Chrome 自动浏览扩到印度（UseWhichTool 12-08 版）是否也适用于任务的 Chrome 自动浏览。

## 主要资料

- 官方：[免费开放博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-tasks-gemini-free" >}})（Agent Compute Engine）；[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})、[帮助：计划]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-schedules" >}})（两种浏览器、并发与用量）；[帮助：远程计算机]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-remote-computer" >}})（远程计算机）；[帮助：任务权限]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-task-permissions" >}})（浏览方式、Mac 应用列表）；[Mac computer use 博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-19-computer-use-mac" >}})、[发布说明 11-17]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-release-notes-tasks" >}})（Mac computer use）；[帮助：Mac 上的任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-on-mac" >}})、[更新日志]({{< relref "/docs/gemini-spark/sources/official/2026-07-17-whats-new-for-spark" >}})、[Chrome 集成]({{< relref "/docs/gemini-spark/sources/official/2026-07-30-spark-chrome" >}})。
- 媒体：[TechRadar Chrome 实测]({{< relref "/docs/gemini-spark/sources/media/2026-08-05-gemini-spark-chrome-hands-on" >}})、[Techno360 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-19-techno360-tasks-free-india" >}})、[Lifehacker 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-gemini-tasks-surprisingly-useful" >}})、[ZDNET 免费版限额]({{< relref "/docs/gemini-spark/sources/media/2026-11-18-zdnet-tasks-free-limits" >}})、[数位时代实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-30-bnext-gemini-tasks-hands-on" >}})、[WIRED 上手]({{< relref "/docs/gemini-spark/sources/media/2026-05-29-wired-spark-hands-on" >}})、[The Verge 旅行规划]({{< relref "/docs/gemini-spark/sources/media/2026-06-02-verge-spark-trip-planning" >}})；[MarkTechPost 横评]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})、[Muse 替代品对照]({{< relref "/docs/industry/sources/media/2026-11-25-meta-muse-alternatives-9-agents" >}})、[iThome 五款比较]({{< relref "/docs/industry/sources/media/2026-10-02-ithome-five-proactive-agents" >}})。
- 社区：[heysidekick 辨析]({{< relref "/docs/gemini-spark/sources/community/2026-11-25-heysidekick-tasks-vs-google-tasks" >}})；[Datawhale 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})、[鸿煊]({{< relref "/docs/industry/sources/community/2026-11-06-hongxuan-what-is-new" >}})。
- 2026-12-13 补充：[Tasks 中东北非免费]({{< relref "/docs/gemini-spark/sources/official/2026-12-03-tasks-gemini-mena-free" >}})（中东北非博客重复每账号 VM 说明）、[Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}})（浏览方式的订阅门槛、任务与 computer use 的区别）、[Bloomberg 五款对照]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})（Task 模式耗 token、可指定模型）、[四智能体同题实测]({{< relref "/docs/industry/sources/media/2026-12-02-four-agent-same-prompt-test" >}})（转述 Google 的 VM 说法）、[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})（每任务临时 VM无出处）、[十款常驻智能体对照]({{< relref "/docs/industry/sources/community/2026-12-03-beyond-chatbot-always-on-agents" >}})、[Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}})、[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})（第三方沿用每账号口径；纯云端的局限）、[Toolcolumn 按套餐对照]({{< relref "/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan" >}})（15 任务与 50 日程）、[UseWhichTool 13 款助手对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}})（Gemini in Chrome 自动浏览扩至印度）。
- 2027-01-01 补充：[新 Gemini agent]({{< relref "/docs/gemini-spark/sources/official/2026-12-14-new-gemini-agent" >}})、[帮助：Gemini 智能体]({{< relref "/docs/gemini-spark/sources/official/2026-12-31-help-use-manage-agent" >}})（agent 的运行环境与共用限额）、[AI Navigator 任务长测]({{< relref "/docs/gemini-spark/sources/community/2026-12-14-ai-navigator-gemini-task" >}})（系统环境、远程浏览器与残留文件）、[ZDNET 代打电话]({{< relref "/docs/gemini-spark/sources/media/2026-12-20-zdnet-gemini-agent-calls" >}})（转述虚拟机说法）、[Deepwater 六款实测]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})（CAPTCHA）。
