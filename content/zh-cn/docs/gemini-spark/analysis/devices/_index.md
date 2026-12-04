---
title: "Gemini Spark：设备"
linkTitle: "设备"
weight: 60
analyzedAt: 2026-12-04
sourcesUntil: 2026-12-03
description: >
  Task（原 Spark）覆盖手机、网页和 Mac 三端，11 月起也能从短信和邮件派任务；Mac 应用 11-19 起有 computer use，能在隔离的后台窗口里操作本机应用。购买帮助页列出了 Windows 版 Gemini 应用，没有专用硬件。
---

## 概要

- 任务在 Gemini 移动应用（Android、iPhone）、Mac 应用和网页版可用；11-17 起美国用户还可以从手机短信（Google Messages、iMessage）和任意 Gmail 客户端派任务（详见[交互渠道]({{< relref "/docs/gemini-spark/analysis/channels" >}})）。
- Mac 是唯一能碰本机的终端：最早处理「已连接的文件夹」里的文件，7 月起可被另一台设备远程控制，2026-11-19 起 computer use 能操作桌面应用，条件是 Apple Silicon、macOS 15 以上，美国 Plus、Pro、Ultra 订阅者。
- 各端分工不同：Chrome 自动浏览只在桌面，远程浏览器只在移动设备上用；远程计算机设置、自定义 MCP 应用只在手机和网页。
- 购买与付款帮助页把「Windows 版 Gemini 应用」列为可用入口，是本库资料中第一次出现 Windows 应用；任务总览页没有列出。
- 没有手表、眼镜等专用硬件。

## 各端分工

| 终端 | 能做什么 | 限制 | 资料 |
| --- | --- | --- | --- |
| 移动应用（Android、iPhone） | 发起和管理任务、计划、技能；远程浏览器；远程计算机设置；自定义应用；相册任务 | 不能用 Chrome 自动浏览 | [帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})、[帮助：远程计算机]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-remote-computer" >}})、[帮助：自定义应用]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-custom-apps" >}})、[帮助：相册工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-google-photos-workflows" >}}) |
| 网页版 | 同上；自定义应用、短信与邮件渠道在网页设置中开启 | — | [帮助：自定义应用]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-custom-apps" >}})、[帮助：短信任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-text-tasks" >}})、[帮助：邮件任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-email-tasks" >}}) |
| Mac 应用 | 本机文件、computer use、计划与技能、被远程控制 | 远程计算机设置、自定义应用未列入 | [帮助：Mac 上的任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-on-mac" >}})、[Mac computer use 博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-19-computer-use-mac" >}})、[帮助：计划]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-schedules" >}}) |
| 桌面 Chrome（Windows、macOS） | Chrome 自动浏览，用已登录的网站 | 设备和 Chrome 要开着 | [帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})、[TechRadar Chrome 实测]({{< relref "/docs/gemini-spark/sources/media/2026-08-05-gemini-spark-chrome-hands-on" >}}) |
| Windows 应用 | 购买与付款帮助页列为入口 | 其他帮助页未提 | [帮助：购买与付款]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-purchases-payments" >}}) |
| 短信、邮件 | 派任务、补充信息、收进度（短信）；Android 的 Messages 测试版中有 Tasks 聊天 | 仅美国 | [帮助：短信任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-text-tasks" >}})、[帮助：邮件任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-email-tasks" >}})、[9to5Google：Messages 中的 Tasks]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-9to5google-messages-tasks" >}}) |

帮助页写明「目前，Chrome 自动浏览仅在桌面端可用」「仅在移动设备上使用远程浏览器」（[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})）。TechRadar 8 月在 Windows 和 macOS 的 Chrome 中试用了 Spark，设置路径在 Chrome 的 AI 创新或 Gemini 权限中（[TechRadar Chrome 实测]({{< relref "/docs/gemini-spark/sources/media/2026-08-05-gemini-spark-chrome-hands-on" >}})）。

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

推断：远程控制 Mac 要求两台设备在同一 Wi-Fi 或蓝牙范围内，「出门在外让家里的 Mac 干活」未必能直接实现；computer use 在后台窗口运行，但同样需要 Mac 开着。

## 没有专用硬件

资料中没有手表、眼镜、音箱等终端。iThome 的比较表中，五款产品只有 Muse 宣布将支持 AI 眼镜（[iThome 五款比较]({{< relref "/docs/industry/sources/media/2026-10-02-ithome-five-proactive-agents" >}})）。

## 资料缺口

- Windows 版 Gemini 应用的任务能力（帮助页只在购买页提到）。
- computer use 的独立实测；远程控制 Mac 能否跨网络。
- 短信渠道在 iPhone 上的实际体验。

## 主要资料

- 官方：[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})；[Mac computer use 博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-19-computer-use-mac" >}})、[发布说明 11-17]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-release-notes-tasks" >}})（computer use）；[帮助：Mac 上的任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-on-mac" >}})、[6 月更新]({{< relref "/docs/gemini-spark/sources/official/2026-06-30-spark-updates-june" >}})、[更新日志]({{< relref "/docs/gemini-spark/sources/official/2026-07-17-whats-new-for-spark" >}})、[I/O 发布稿]({{< relref "/docs/gemini-spark/sources/official/2026-05-19-next-evolution-gemini-app" >}})（Mac 应用历程）；[帮助：购买与付款]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-purchases-payments" >}})（Windows 应用）；[帮助：任务权限]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-task-permissions" >}})、[帮助：远程计算机]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-remote-computer" >}})、[帮助：自定义应用]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-custom-apps" >}})、[帮助：相册工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-google-photos-workflows" >}})、[帮助：计划]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-schedules" >}})、[帮助：短信任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-text-tasks" >}})、[帮助：邮件任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-email-tasks" >}})。
- 媒体：[TechRadar Chrome 实测]({{< relref "/docs/gemini-spark/sources/media/2026-08-05-gemini-spark-chrome-hands-on" >}})；[iThome 五款比较]({{< relref "/docs/industry/sources/media/2026-10-02-ithome-five-proactive-agents" >}})。
- 社区：[20 美元四款对比]({{< relref "/docs/industry/sources/community/2026-11-22-four-agents-twenty-dollars" >}})。
