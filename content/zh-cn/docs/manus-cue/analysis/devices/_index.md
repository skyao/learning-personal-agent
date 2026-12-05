---
title: "Manus Cue：设备"
linkTitle: "设备"
weight: 60
analyzedAt: 2026-12-05
sourcesUntil: 2026-12-04
description: >
  Cue 没有专用硬件，覆盖网页、macOS、Windows、iOS、Android 五个平台，各平台都只是管理云端智能体的客户端。值得注意的是，11 月的 Windows 版把用户自己的电脑登记为智能体的「本地电脑」，这是资料中唯一一处本地执行的迹象，未得到其他资料证实。
---

## 概要

- 没有专用硬件。Cue 是一个跨平台应用，覆盖网页、macOS（仅 M 系列芯片）、Windows、iOS/iPadOS（还能在 Vision Pro 上运行）和 Android，各端都是管理和对话的入口，任务在云端执行（[App Store 介绍]({{< relref "/docs/manus-cue/sources/official/2026-11-05-app-store-listing" >}})、[innovaTopia 试用]({{< relref "/docs/manus-cue/sources/media/2026-11-28-innovatopia-cue-hands-on" >}})、[Cue 与 Muse 对照]({{< relref "/docs/industry/sources/community/2026-11-27-cue-vs-muse-design-comparison" >}})）。
- 平台是陆续补齐的：发布时有网页、桌面和 Android，iOS 待审，Windows「即将推出」；11-05 前 iOS 已在美国区上架；11-27 前 Windows 版已上线（[Manus 2.0 发布文]({{< relref "/docs/manus-cue/sources/official/2026-09-28-introducing-manus-2-0" >}})、[小墨同学上手指南]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiaomovps-cue-getting-started-guide" >}})、[App Store 介绍]({{< relref "/docs/manus-cue/sources/official/2026-11-05-app-store-listing" >}})、[innovaTopia 试用]({{< relref "/docs/manus-cue/sources/media/2026-11-28-innovatopia-cue-hands-on" >}})）。
- innovaTopia 11-27 在设置里看到，自己的 Windows 电脑被登记为智能体的「本地电脑」并显示在线。Rank Agents 则称没有找到智能体在用户自己机器上运行的说明，两说并存（[innovaTopia 试用]({{< relref "/docs/manus-cue/sources/media/2026-11-28-innovatopia-cue-hands-on" >}})、[RankAgents 评测]({{< relref "/docs/manus-cue/sources/community/2026-11-20-rankagents-cue-review" >}})）。
- 用户自己的设备里只有电脑可以接进来，没有手表、眼镜等其他终端，智能体接触外部世界靠自己的电话号码和邮箱（见[交互渠道]({{< relref "/docs/manus-cue/analysis/channels" >}})）。

## 客户端平台

| 平台 | 状态 | 资料 |
| --- | --- | --- |
| 网页 | 发布时上线；xiangxiang103 9-29 没找到登录入口；Cue 官网常见问题列有网页 | [Manus 2.0 发布文]({{< relref "/docs/manus-cue/sources/official/2026-09-28-introducing-manus-2-0" >}})、[xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}})、[Cue 与 Muse 对照]({{< relref "/docs/industry/sources/community/2026-11-27-cue-vs-muse-design-comparison" >}}) |
| macOS | 发布时上线，只支持 Apple M 系列芯片，9-29 客户端版本为 1.0.1；App Store 版要求 macOS 15 以上、M1 及以上 | [小墨同学上手指南]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiaomovps-cue-getting-started-guide" >}})、[Simon聊AI 教程]({{< relref "/docs/manus-cue/sources/community/2026-09-29-hanzhang-cue-tutorial" >}})、[App Store 介绍]({{< relref "/docs/manus-cue/sources/official/2026-11-05-app-store-listing" >}}) |
| Windows | 9-29「Coming soon」；11-27 前已上线，从 Microsoft Store 免费下载，含内购 | [小墨同学上手指南]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiaomovps-cue-getting-started-guide" >}})、[innovaTopia 试用]({{< relref "/docs/manus-cue/sources/media/2026-11-28-innovatopia-cue-hands-on" >}}) |
| Android | 发布时上线；开发者是 BUTTERFLY EFFECT PTE. LTD.；下载量 11-20 超过 5 万，11-27 超过 10 万 | [Manus 2.0 发布文]({{< relref "/docs/manus-cue/sources/official/2026-09-28-introducing-manus-2-0" >}})、[innovaTopia 试用]({{< relref "/docs/manus-cue/sources/media/2026-11-28-innovatopia-cue-hands-on" >}})、[RankAgents 评测]({{< relref "/docs/manus-cue/sources/community/2026-11-20-rankagents-cue-review" >}})、[Cue 与 Muse 对照]({{< relref "/docs/industry/sources/community/2026-11-27-cue-vs-muse-design-comparison" >}}) |
| iOS / iPadOS / visionOS | 发布时待审；11-05 前已在美国区 App Store 上架，要求 iOS 18、iPadOS 18、visionOS 2.0 以上 | [Manus 2.0 发布文]({{< relref "/docs/manus-cue/sources/official/2026-09-28-introducing-manus-2-0" >}})、[App Store 介绍]({{< relref "/docs/manus-cue/sources/official/2026-11-05-app-store-listing" >}}) |

App Store 页显示，截至 12-03 的版本是 26.19.9，安装包 310 MB，支持英语和另外 22 种语言（11-27 版新增希伯来语）（[App Store 介绍]({{< relref "/docs/manus-cue/sources/official/2026-11-05-app-store-listing" >}})）。Rank Agents 统计，10-08 至 11-20 之间 App Store 发布了 22 个版本，说明全都是错误修复与稳定性改进（[RankAgents 评测]({{< relref "/docs/manus-cue/sources/community/2026-11-20-rankagents-cue-review" >}})）。七款智能体套餐对照列出的平台没有网页（[七款智能体套餐对照]({{< relref "/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan" >}})），Cue 与 Muse 对照引官网常见问题列有网页（[Cue 与 Muse 对照]({{< relref "/docs/industry/sources/community/2026-11-27-cue-vs-muse-design-comparison" >}})），两处不一致。

## 本地与云端的分工

各端客户端的分工是一样的：用户在应用里新建智能体、对话、看它的云电脑画面，任务在云端执行，关掉应用继续跑（见[运行环境]({{< relref "/docs/manus-cue/analysis/runtime" >}})）。Simon聊AI 的 Mac 客户端执行时只显示「正在处理……」，命令行在云端后台运行（[Simon聊AI 教程]({{< relref "/docs/manus-cue/sources/community/2026-09-29-hanzhang-cue-tutorial" >}})）。

innovaTopia 11-27 在 Windows 版上看到一个不同的地方：设置里除了云电脑，作者自己的 Windows 电脑也被登记为「本地电脑（ローカルコンピュータ）」，状态显示在线，也就是说用户的电脑可以作为智能体的工作场所（[innovaTopia 试用]({{< relref "/docs/manus-cue/sources/media/2026-11-28-innovatopia-cue-hands-on" >}})）。Rank Agents 在 11-20 核查官方文档时把「本地执行」标为「未验证」，没有找到智能体在用户自己机器上运行的说明（[RankAgents 评测]({{< relref "/docs/manus-cue/sources/community/2026-11-20-rankagents-cue-review" >}})）。Manus 2.0 本体有一项「从手机远程控制你自己的电脑」的功能（据[Muse 替代品对照]({{< relref "/docs/industry/sources/media/2026-11-25-meta-muse-alternatives-9-agents" >}})），Cue 的本地电脑是否用的是同一种机制，资料没有说明。

推断：如果「本地电脑」真的可用，Cue 就从纯云端变成了云端加用户电脑两种执行场所，有些问题（比如出口 IP、网站风控）可能因此缓解。但目前只有一张截图，没有人实测智能体在本地电脑上执行任务。

## 资料缺口

- 「本地电脑」功能的官方说明与实测：支持哪些系统、能做什么、需要什么授权。
- 网页版的现状；Intel Mac 是否支持。
- 各端功能有没有差异（如电话、钱包、群聊在网页版上是否可用）。

## 主要资料

官方
- [App Store 介绍]({{< relref "/docs/manus-cue/sources/official/2026-11-05-app-store-listing" >}})：系统要求、版本、语言
- [Manus 2.0 发布文]({{< relref "/docs/manus-cue/sources/official/2026-09-28-introducing-manus-2-0" >}})：发布时的平台

媒体
- [innovaTopia 试用]({{< relref "/docs/manus-cue/sources/media/2026-11-28-innovatopia-cue-hands-on" >}})：Windows 版、本地电脑
- [Muse 替代品对照]({{< relref "/docs/industry/sources/media/2026-11-25-meta-muse-alternatives-9-agents" >}})：Manus 2.0 的远程控制电脑功能

社区
- [小墨同学上手指南]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiaomovps-cue-getting-started-guide" >}})、[Simon聊AI 教程]({{< relref "/docs/manus-cue/sources/community/2026-09-29-hanzhang-cue-tutorial" >}})、[xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}})：首日的平台与 Mac 客户端
- [RankAgents 评测]({{< relref "/docs/manus-cue/sources/community/2026-11-20-rankagents-cue-review" >}})：本地执行未验证、下载量、发布频率
- [Cue 与 Muse 对照]({{< relref "/docs/industry/sources/community/2026-11-27-cue-vs-muse-design-comparison" >}})、[七款智能体套餐对照]({{< relref "/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan" >}})：平台列举与下载量
