---
title: "Gemini Spark：设备"
linkTitle: "设备"
weight: 60
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  Task（原 Spark）覆盖手机、网页和 Mac 三端，11 月起也能从短信和邮件派任务；Mac 应用 11-19 起有 computer use，能在隔离的后台窗口里操作本机应用。2026-12-14 推出的新 agent 官方支持 Windows 应用，Task 模式在 Windows 上是否可用则说法不一。没有专用硬件。
---

## 概要

- 任务在 Gemini 移动应用（Android、iPhone）、Mac 应用和网页版可用；11-17 起美国用户还可以从手机短信（Google Messages、iMessage）和任意 Gmail 客户端派任务（详见[交互渠道]({{< relref "/docs/gemini-spark/analysis/channels" >}})）。
- Mac 是唯一能碰本机的终端：最早处理「已连接的文件夹」里的文件，7 月起可被另一台设备远程控制，2026-11-19 起 computer use 能操作桌面应用，条件是 Apple Silicon、macOS 15 以上，美国 Plus、Pro、Ultra 订阅者。
- 各端分工不同：Chrome 自动浏览只在桌面，远程浏览器只在移动设备上用；远程计算机设置、自定义 MCP 应用只在手机和网页。
- 新 agent 是第一个官方明确支持 Windows 应用的入口：12-14 公告和帮助页都列出 Android、iOS、网页、macOS、Windows，对话在各设备间同步。
- Windows 是否支持 Task 模式，Google 自己的页面说法不一：购买与付款帮助页把「Windows 版 Gemini 应用」列为可用入口，9-11 的 Windows 发布文章称可以把多步骤任务交给 Spark，任务帮助页（10-16 重读）和 Windows 应用帮助页都没有列出。12 月的第三方对照多按「无 Windows 应用」或只列网页、Android、iOS、Mac 来写。
- Android 上还可以长按电源键唤起助手进入 Task 模式；Bloomberg 称 Gemini 与 Android 设备整合最好。
- 没有手表、眼镜等专用硬件；三星与 Gentle Monster、Warby Parker 合作的 Gemini 眼镜定于 12-10 发布，资料没有说明它与任务的关系。

## 各端分工

| 终端 | 能做什么 | 限制 | 资料 |
| --- | --- | --- | --- |
| 移动应用（Android、iPhone） | 发起和管理任务、计划、技能；远程浏览器；远程计算机设置；自定义应用；相册任务；Android 可长按电源键从助手进入 | 不能用 Chrome 自动浏览 | [帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})、[帮助：远程计算机]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-remote-computer" >}})、[帮助：自定义应用]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-custom-apps" >}})、[帮助：相册工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-google-photos-workflows" >}})、[一提示词管晨间]({{< relref "/docs/gemini-spark/sources/media/2026-12-06-howtogeek-morning-routine-one-prompt" >}}) |
| 网页版 | 同上；自定义应用、短信与邮件渠道在网页设置中开启 | — | [帮助：自定义应用]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-custom-apps" >}})、[帮助：短信任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-text-tasks" >}})、[帮助：邮件任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-email-tasks" >}}) |
| Mac 应用 | 本机文件、computer use、计划与技能、被远程控制 | 远程计算机设置、自定义应用未列入 | [帮助：Mac 上的任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-on-mac" >}})、[Mac computer use 博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-19-computer-use-mac" >}})、[帮助：计划]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-schedules" >}}) |
| 桌面 Chrome（Windows、macOS） | Chrome 自动浏览，用已登录的网站 | 设备和 Chrome 要开着 | [帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})、[TechRadar Chrome 实测]({{< relref "/docs/gemini-spark/sources/media/2026-08-05-gemini-spark-chrome-hands-on" >}}) |
| Windows 应用 | 购买与付款帮助页列为入口；Windows 发布文章称可交办 Spark | 任务帮助页、Windows 应用帮助页未提 | [帮助：购买与付款]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-purchases-payments" >}})、[Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}}) |
| 短信、邮件 | 派任务、补充信息、收进度（短信）；Android 的 Messages 测试版中有 Tasks 聊天 | 仅美国 | [帮助：短信任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-text-tasks" >}})、[帮助：邮件任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-email-tasks" >}})、[9to5Google：Messages 中的 Tasks]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-9to5google-messages-tasks" >}}) |

帮助页写明「目前，Chrome 自动浏览仅在桌面端提供」「仅在移动设备上使用远程浏览器」（[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})）。TechRadar 8 月在 Windows 和 macOS 的 Chrome 中试用了 Spark，设置路径在 Chrome 的 AI 创新或 Gemini 权限中（[TechRadar Chrome 实测]({{< relref "/docs/gemini-spark/sources/media/2026-08-05-gemini-spark-chrome-hands-on" >}})）。

How-To Geek 12-06 的实测写明，Android 上可以打开 Gemini 应用，或长按电源键通过助手唤起 Gemini，两个界面都有同样的 Chat / Task 切换（[一提示词管晨间]({{< relref "/docs/gemini-spark/sources/media/2026-12-06-howtogeek-morning-routine-one-prompt" >}})）。Bloomberg 称 Gemini「与 Google 账户、Android 设备整合最好」，创建自定义小组件等功能只对较新 Android 设备开放，Google 正把 Gemini 整合进 Android 手机和笔记本（[Bloomberg 五款对照]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})）。

## Windows：Google 各页面说法不一

Plain AI Daily 逐页对照了 Google 关于 Windows 的说法（[Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}})）：

| Google 页面 | 读取时间 | 说法 |
| --- | --- | --- |
| 任务帮助文章 | 2026-10-16 重读 | 任务「仅在 Gemini 移动应用、Mac 版 Gemini 应用和 gemini.google.com 上的 Gemini 网页应用中提供」，没有 Windows |
| Windows 应用帮助文章 | 2026-10-16 重读 | 列出回答、起草、总结等能力，没有出现「Spark」或「任务」 |
| 发布说明 2026.09.10 | 2026-09-11 | 介绍 Windows 应用，没有提 Spark |
| Windows 发布文章 | 2026-09-11 | 「把多步骤任务交给 Gemini Spark，你的全天候个人 AI 智能体。」 |

作者不替读者选边，建议装了 Windows 应用的用户看提示框下方有没有 Chat / Task 切换，没有就改用网页版。本库的购买与付款帮助页另把 Windows 应用列为入口（[帮助：购买与付款]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-purchases-payments" >}})）。第三方对照的写法：十款常驻智能体对照（核查于 12-04）在 Gemini 的限制中写「无 Windows 应用」，平台列为 Android、iOS、Web、macOS（[十款常驻智能体对照]({{< relref "/docs/industry/sources/community/2026-12-03-beyond-chatbot-always-on-agents" >}})）；Toolcolumn 12-11 版列为网页、Android、iOS 和 Mac 应用（[Toolcolumn 按套餐对照]({{< relref "/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan" >}})）；FreshSynapse 列为移动应用、Mac 应用和网页，并称推广到账号后 Task 按钮才会出现在 Chat 旁边，有些用户还看不到（[Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}})）。

新 agent 没有这种分歧：12-14 公告写明跨 Android、iOS、网页、macOS、Windows 推出，帮助页列出 Windows 的 Gemini 应用，并多次以「Mac 或 Windows 上的 Gemini 应用」给出操作步骤（[新 Gemini agent]({{< relref "/docs/gemini-spark/sources/official/2026-12-14-new-gemini-agent" >}})、[帮助：Gemini 智能体]({{< relref "/docs/gemini-spark/sources/official/2026-12-31-help-use-manage-agent" >}})）。电脑上的 agent 用本地 Chrome 自动浏览，或在远程浏览器中运行并由用户查看实时视图接管。AI Navigator 用 Windows 网页版实测 Task，要求列出本机文件夹的文件，Gemini 回答自己运行在云端沙箱里，读不到（[AI Navigator 任务长测]({{< relref "/docs/gemini-spark/sources/community/2026-12-14-ai-navigator-gemini-task" >}})）。

推断：agent 支持 Windows 应用，并不等于能操作 Windows 本机；资料中只有 Mac 应用有本机文件和 computer use。

## Mac 应用

| 日期 | 变化 | 资料 |
| --- | --- | --- |
| 2026-05-19 | Gemini 的 macOS 应用开放下载，Spark 预告夏天进入，处理本地文件 | [I/O 发布稿]({{< relref "/docs/gemini-spark/sources/official/2026-05-19-next-evolution-gemini-app" >}}) |
| 2026-06-30 | Spark for macOS 以 Beta 面向美国 18 岁以上 Ultra 用户推出 | [6 月更新]({{< relref "/docs/gemini-spark/sources/official/2026-06-30-spark-updates-june" >}}) |
| 2026-07-14 | 可以从另一台设备远程控制 Mac 上的 Gemini（同一账号，同一 Wi-Fi 或蓝牙） | [更新日志]({{< relref "/docs/gemini-spark/sources/official/2026-07-17-whats-new-for-spark" >}})、[帮助：Mac 上的任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-on-mac" >}}) |
| 2026-11-19 | computer use：在隔离的后台窗口里跨本地文件、桌面应用和网页工作，有实时预览，不占用屏幕和光标；美国、英语、Plus/Pro/Ultra，逐步推出 | [Mac computer use 博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-19-computer-use-mac" >}})、[发布说明 11-17]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-release-notes-tasks" >}}) |
| 2026-12-01 前后 | 帮助页补充：开启相应权限后，远程控制时也能让 Gemini 操作 Mac 上的桌面应用 | [帮助：Mac 上的任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-on-mac" >}}) |

computer use 的使用方式：用户选择 Gemini 可访问的应用（「已屏蔽」「已允许」两个列表），可以实时观看、随时暂停或一键停止，登录或付款时 Gemini 暂停，敏感操作前请求确认（[Mac computer use 博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-19-computer-use-mac" >}})、[帮助：任务权限]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-task-permissions" >}})）。官方示例包括批量调色、从本地 PDF 提取数据填运费表、从多地区仪表盘生成 Google Slides、批量上架转售商品（[Mac computer use 博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-19-computer-use-mac" >}})）。四款对比一文把这一功能列为 Gemini「自有常驻电脑」一栏的补充：云端运行，本地应用需要 Mac 应用（[20 美元四款对比]({{< relref "/docs/industry/sources/community/2026-11-22-four-agents-twenty-dollars" >}})）。

computer use 面向 Plus 以上的订阅者，不随 11-17 的免费 Task 开放；Mac 下载地址在发布说明中写作 gemini.google/desktop，博客写作 gemini.google/mac（[发布说明 11-17]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-release-notes-tasks" >}})、[Mac computer use 博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-19-computer-use-mac" >}})）。

推断：远程控制 Mac 要求两台设备在同一 Wi-Fi 或蓝牙范围内，出门在外让家里的 Mac 干活未必能直接实现；computer use 在后台窗口运行，但同样需要 Mac 开着。

## 没有专用硬件

资料中没有手表、眼镜、音箱等终端。iThome 的比较表中，五款产品只有 Muse 宣布将支持 AI 眼镜（[iThome 五款比较]({{< relref "/docs/industry/sources/media/2026-10-02-ithome-five-proactive-agents" >}})）。PersonalAgentEval 报告在讨论智能体的终端形态时提到，三星 11 月宣布与 Gentle Monster、Warby Parker 合作的 Gemini 眼镜定于 12-10 发布，截至 12-01 尚未发布（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）；报告没有说这款眼镜能否使用任务，本库也没有收到发布后的资料。

## 资料缺口

- 新 agent 在 Windows 应用上的实测；CNET 所见的 iPad 与手机入口不一致是否普遍（[CNET 初体验]({{< relref "/docs/gemini-spark/sources/media/2026-12-29-cnet-gemini-agent-first-time" >}})）。
- Windows 版 Gemini 应用能否使用任务：Google 各页面说法不一，没有实测。
- 12-10 发布的 Gemini 眼镜能否派任务、收任务通知。
- computer use 的独立实测；远程控制 Mac 能否跨网络。
- 短信渠道在 iPhone 上的实际体验。

## 主要资料

- 官方：[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})；[Mac computer use 博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-19-computer-use-mac" >}})、[发布说明 11-17]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-release-notes-tasks" >}})（computer use）；[帮助：Mac 上的任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-on-mac" >}})、[6 月更新]({{< relref "/docs/gemini-spark/sources/official/2026-06-30-spark-updates-june" >}})、[更新日志]({{< relref "/docs/gemini-spark/sources/official/2026-07-17-whats-new-for-spark" >}})、[I/O 发布稿]({{< relref "/docs/gemini-spark/sources/official/2026-05-19-next-evolution-gemini-app" >}})（Mac 应用历程）；[帮助：购买与付款]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-purchases-payments" >}})（Windows 应用）；[帮助：任务权限]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-task-permissions" >}})、[帮助：远程计算机]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-remote-computer" >}})、[帮助：自定义应用]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-custom-apps" >}})、[帮助：相册工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-google-photos-workflows" >}})、[帮助：计划]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-schedules" >}})、[帮助：短信任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-text-tasks" >}})、[帮助：邮件任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-email-tasks" >}})。
- 媒体：[TechRadar Chrome 实测]({{< relref "/docs/gemini-spark/sources/media/2026-08-05-gemini-spark-chrome-hands-on" >}})；[iThome 五款比较]({{< relref "/docs/industry/sources/media/2026-10-02-ithome-five-proactive-agents" >}})。
- 社区：[20 美元四款对比]({{< relref "/docs/industry/sources/community/2026-11-22-four-agents-twenty-dollars" >}})。
- 2026-12-13 补充：[Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}})（Google 各页面对 Windows 的说法对照）、[一提示词管晨间]({{< relref "/docs/gemini-spark/sources/media/2026-12-06-howtogeek-morning-routine-one-prompt" >}})（Android 长按电源键进入）、[Bloomberg 五款对照]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})（Android 整合）、[十款常驻智能体对照]({{< relref "/docs/industry/sources/community/2026-12-03-beyond-chatbot-always-on-agents" >}})、[Toolcolumn 按套餐对照]({{< relref "/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan" >}})、[Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}})（第三方列出的平台）、[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})（Gemini 眼镜发布日期）。
- 2027-01-01 补充：[新 Gemini agent]({{< relref "/docs/gemini-spark/sources/official/2026-12-14-new-gemini-agent" >}})、[帮助：Gemini 智能体]({{< relref "/docs/gemini-spark/sources/official/2026-12-31-help-use-manage-agent" >}})（Windows 与跨设备同步）、[AI Navigator 任务长测]({{< relref "/docs/gemini-spark/sources/community/2026-12-14-ai-navigator-gemini-task" >}})（Windows 网页版读不到本机文件）、[CNET 初体验]({{< relref "/docs/gemini-spark/sources/media/2026-12-29-cnet-gemini-agent-first-time" >}})（iPad 应用更新后才出现 agent）。
