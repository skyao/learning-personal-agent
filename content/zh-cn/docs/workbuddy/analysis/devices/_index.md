---
title: "WorkBuddy：设备"
linkTitle: "设备"
weight: 60
analyzedAt: 2026-12-13
sourcesUntil: 2026-12-12
description: >
  WorkBuddy 的终端很多：桌面端有 Mac、Windows、国产 Linux、鸿蒙电脑，手机端有 iOS、Android、鸿蒙、微信小程序，另有网页端；12 月又出现在 Flyme AIOS 手机系统和雷鸟 iO 智能眼镜里。但执行几乎都在用户的电脑上，其余终端只负责下指令、看进度、遥控。腾讯没有自己的专用硬件。
---

## 概要

- 终端覆盖广：据一篇社区教程，官网下载区有 8 个入口，桌面端覆盖 Mac、Windows、国产 Linux、鸿蒙电脑，手机端覆盖 iOS、Android、鸿蒙、微信小程序，另有网页版（[国产版 Codex 保姆级教程]({{< relref "/docs/workbuddy/sources/community/2026-12-04-yupi-workbuddy-hands-on" >}})）。
- 终端分工明确：电脑是执行端，手机、小程序、即时通讯助理负责下指令、审批和接收结果。12-08 版接入指南把移动端 App 列为推荐的远程方式，App 有「云端工作」「连接电脑」两种执行模式（[帮助：助理接入指南]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant-guide" >}})）。
- 鸿蒙是唯一有数字的平台：据快科技转述的官方数据，鸿蒙版 6-26 上线，在华为应用市场累计下载超 266 万次；7 月上架鸿蒙电脑应用市场，手机、平板、PC 全覆盖（[WorkBuddy 鸿蒙年度应用]({{< relref "/docs/workbuddy/sources/media/2026-12-09-workbuddy-harmonyos-annual-app" >}})）。
- 12 月进入第三方设备：12-03 起 Flyme AIOS 经 OTA 在手机助手的「工作模式」里接入 WorkBuddy（[Flyme AIOS 接入 WorkBuddy]({{< relref "/docs/workbuddy/sources/community/2026-12-03-ecarx-flyme-aios-workbuddy" >}})）；12-11 雷鸟 iO 发布会称已接入 WorkBuddy，可在眼镜上查看 Agent 进度（[WorkBuddy 接入雷鸟iO]({{< relref "/docs/workbuddy/sources/media/2026-12-11-rayneo-io-workbuddy" >}})）。两条都是合作方口径，接入深度、可用范围不明。
- 手机远程操控整台电脑的「远程控制」10 月上线，后来没有说明就下线了，又在 5.13.0 灰度版里以 Beta 形式回来，新增多屏选择和防窥（据社区作者实测，[WorkBuddy 远程控制回归]({{< relref "/docs/workbuddy/sources/community/2026-12-11-workbuddy-remote-control-returns" >}})）。
- 没有专用硬件，也没有资料提到腾讯要做。

## 电脑是执行端，其余终端负责遥控

任务在用户电脑的工作空间里执行，电脑离线时远程任务中断（详见 [运行环境]({{< relref "/docs/workbuddy/analysis/runtime" >}})）。各终端的角色：

| 终端 | 角色 | 资料 |
| --- | --- | --- |
| macOS、Windows（含 Windows ARM）桌面客户端 | 主入口与执行端；电脑操控 11-20 起两个平台都公测 | [更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})、[IT之家：电脑操控公测]({{< relref "/docs/workbuddy/sources/media/2026-11-20-workbuddy-computer-use-public-beta" >}}) |
| 国产 Linux、鸿蒙电脑 | 桌面端，据社区教程与快科技列出；更新日志有鸿蒙 PC 窗口修复与 macOS / Linux 进程清理修复 | [国产版 Codex 保姆级教程]({{< relref "/docs/workbuddy/sources/community/2026-12-04-yupi-workbuddy-hands-on" >}})、[WorkBuddy 鸿蒙年度应用]({{< relref "/docs/workbuddy/sources/media/2026-12-09-workbuddy-harmonyos-annual-app" >}})、[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}}) |
| 移动端 App（iOS、Android、鸿蒙） | 文字、语音、图片、文件下任务，「云端工作」或「连接电脑」两种模式；12-08 版接入指南列为推荐方式 | [帮助：助理接入指南]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant-guide" >}}) |
| 微信、企业微信、QQ、飞书、钉钉等即时通讯助理 | 发指令、回答追问、批准命令与文件修改、收通知；执行仍在电脑上 | [帮助：助理]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant" >}})、[交互渠道]({{< relref "/docs/workbuddy/analysis/channels" >}}) |
| 微信小程序、网页版 | 小程序可连接电脑；网页版免安装在线使用 | [国产版 Codex 保姆级教程]({{< relref "/docs/workbuddy/sources/community/2026-12-04-yupi-workbuddy-hands-on" >}}) |
| 云电脑（BETA） | 不依赖本机的第二个运行位置，能力少于本机 | [运行环境]({{< relref "/docs/workbuddy/analysis/runtime" >}}) |

一篇千问办公分析把这种分工概括为「WorkBuddy 以桌面执行为主、移动端做接续」，对照豆包工作用云电脑跑长任务、千问办公默认在云端执行（[千问办公产品分析]({{< relref "/docs/industry/sources/community/2026-12-10-qwenwork-organizational-path" >}})，社区作者观点）。

同一账号的电脑之间可以迁移任务、分组与定时任务（[分组与跨设备迁移实测]({{< relref "/docs/workbuddy/sources/community/2026-11-21-workbuddy-grouping-cross-device-migration" >}})），见 [持续执行]({{< relref "/docs/workbuddy/analysis/continuous-execution" >}})。

## 鸿蒙：全终端与下载量

据快科技转述的腾讯官方数据，WorkBuddy 鸿蒙版 2026-06-26 上线，不到半年在华为应用市场累计下载突破 266 万次；7 月上架鸿蒙电脑应用市场，称是鸿蒙平台首个桌面办公智能体，至此覆盖鸿蒙手机、平板、PC；12-09 获 HarmonyOS 年度先锋榜唯一的「年度手机应用」（[WorkBuddy 鸿蒙年度应用]({{< relref "/docs/workbuddy/sources/media/2026-12-09-workbuddy-harmonyos-annual-app" >}})）。腾讯称鸿蒙适配「并非简单移植」，与华为一起打通了账号登录、电脑连接、连接器、技能调用、产物预览等链路（同上）。「首个」是厂商口径，266 万次是累计下载，不是活跃用户。

## 第三方设备：手机系统与智能眼镜

- **Flyme AIOS**：ECARX 12-03 宣布 Flyme AIOS 重大 OTA，Flyme AI 助手的「工作模式」接入 WorkBuddy、阿里 QwenWork、百度 DuMate，12 月初起在中国全国推送。三家中只有 WorkBuddy 被写到可以在连接并授权后从移动设备操作本地电脑。通稿称 Flyme AIOS 以后会探索智能硬件与车机座舱，没有说 WorkBuddy 上车（[Flyme AIOS 接入 WorkBuddy]({{< relref "/docs/workbuddy/sources/community/2026-12-03-ecarx-flyme-aios-workbuddy" >}})，合作方新闻稿）。
- **雷鸟 iO 智能眼镜**：12-11 雷鸟 iO 系列技术发布会称 WorkBuddy、千问办公、豆包工作已接入，可以处理梳理消息、提炼文档、处理邮件等事务，「抬头即可在眼镜上查看 Agent 工作进度」。接入方式、可用时间、是否需要 OTA 都没有披露（[WorkBuddy 接入雷鸟iO]({{< relref "/docs/workbuddy/sources/media/2026-12-11-rayneo-io-workbuddy" >}})，发布会快讯）。

两次接入里，WorkBuddy 都和千问办公、豆包工作（或 DuMate）一起出现。眼镜和手机系统只是新的入口和进度看板，执行仍然靠背后的 WorkBuddy。

## 手机远程控制整台电脑：下线后回归

「远程遥控」（后来叫「远程控制」）10 月上线，位置在「设置 - 设备连接」，用手机看到并操作电脑桌面（[产品笔记：远程控制]({{< relref "/docs/workbuddy/sources/community/2026-10-27-chanpinbiji-remote-control" >}})）。据社区作者「三哥」12-11 的文章，这个功能后来悄悄下线了，官方没有说明（作者推测是灰度测试的 Beta 功能）；5.13.0 灰度版里它又回来了，仍标 Beta，WorkBuddy Remote 插件从 V1.0.0.60 升到 V1.1.0.97，手机首页右上角可以一键连接。新增两项：电脑接多块显示屏时，可以在手机上选择投送和操控哪一块；开启「电脑端隐私屏保」后，远程时电脑本机屏幕黑屏或显示屏保（[WorkBuddy 远程控制回归]({{< relref "/docs/workbuddy/sources/community/2026-12-11-workbuddy-remote-control-returns" >}})）。下线与恢复的具体日期文中没有给，更新日志 5.13.0 也没有写这两项新能力。安全上的含义见 [安全]({{< relref "/docs/workbuddy/analysis/security" >}})。

## 资料缺口

- 移动端 App 各平台的上线时间与用户数（鸿蒙的下载量之外）；国产 Linux 版的官方说明。
- 雷鸟 iO 与 Flyme AIOS 接入的方式、可用范围、能否下发任务，还是只能查看进度。
- 远程控制下线与回归的官方说明与日期；远程连接的认证与加密。
- 有没有可穿戴或专用硬件的计划。

## 主要资料

- [国产版 Codex 保姆级教程]({{< relref "/docs/workbuddy/sources/community/2026-12-04-yupi-workbuddy-hands-on" >}})：8 个入口与终端清单（社区教程）
- [帮助：助理接入指南]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant-guide" >}})、[帮助：助理]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant" >}})：移动端 App 两种模式、助理的分工（12-08 版）
- [WorkBuddy 鸿蒙年度应用]({{< relref "/docs/workbuddy/sources/media/2026-12-09-workbuddy-harmonyos-annual-app" >}})：鸿蒙版上线时间、下载量、全终端覆盖
- [Flyme AIOS 接入 WorkBuddy]({{< relref "/docs/workbuddy/sources/community/2026-12-03-ecarx-flyme-aios-workbuddy" >}})：Flyme AIOS 接入（ECARX 新闻稿）
- [WorkBuddy 接入雷鸟iO]({{< relref "/docs/workbuddy/sources/media/2026-12-11-rayneo-io-workbuddy" >}})：雷鸟 iO 眼镜接入（发布会快讯）
- [WorkBuddy 远程控制回归]({{< relref "/docs/workbuddy/sources/community/2026-12-11-workbuddy-remote-control-returns" >}})、[产品笔记：远程控制]({{< relref "/docs/workbuddy/sources/community/2026-10-27-chanpinbiji-remote-control" >}})：远程控制的上线、下线与回归
- [千问办公产品分析]({{< relref "/docs/industry/sources/community/2026-12-10-qwenwork-organizational-path" >}})：三家办公 Agent 的执行层对比
