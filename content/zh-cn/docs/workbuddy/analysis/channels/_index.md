---
title: "WorkBuddy：交互渠道"
linkTitle: "交互渠道"
weight: 50
analyzedAt: 2026-12-13
sourcesUntil: 2026-12-12
description: >
  WorkBuddy 以桌面客户端为主入口，手机端有 App（官方推荐）和五种即时通讯「助理」作为遥控器（12-08 版帮助页删去了微信客服号）；WorkBuddy 有自己的 agent.qq.com 邮箱，不借用用户邮箱代发。10 月起以机器人身份进入企业微信通讯录；可操控整台电脑的手机远程控制插件（Beta）一度下线，据社区作者 12-11 的记录在 5.13.0 灰测版回归。12 月起还经 Flyme AIOS 工作模式和雷鸟 iO 眼镜进入第三方设备入口。
---

## 概要

- 主入口是桌面客户端。手机上有两条路：WorkBuddy 移动端 App（接入指南开头即推荐），以及在微信、企业微信、QQ、飞书、钉钉里绑定的「助理」。12-08 版帮助页的平台表和接入指南已删去微信客服号，此前列为第六种接入方式。
- 助理是「远程任务」功能，帮助页称用手机「远程调度」电脑上的 WorkBuddy：手机发指令、回答追问、批准操作，执行在电脑上完成，结果回到手机；所有远程指令进同一个会话。
- 接入门槛差别很大：微信扫码即可绑定；企业微信、QQ、飞书、钉钉要先在平台侧创建机器人或应用（QQ 建好后可在 WorkBuddy 里扫码连接），飞书要导入大量权限，钉钉要管理员权限。
- WorkBuddy 有自己的邮箱身份（如 `xxx.agent@agent.qq.com`，由 Agent Mail 提供），回复、转发须用户确认。
- 10 月 14 日起以企业微信机器人的形式进入企业微信通讯录，可以私聊或拉进群聊；聊天消息经企业微信助手「大圆」读取，发消息、建群前须用户确认对象和内容。据全天候科技，WorkBuddy 还已接入 Slack、Telegram 等海外协作工具。
- 手机 App 之外，10 月下旬出现远程控制插件（WorkBuddy Remote，Beta）：手机实时查看并操控整台电脑，不限于 WorkBuddy 本身。据产品笔记作者三哥 12-11 的记录，该功能其后无说明下线，5.13.0 灰测版中回归，新增多显示屏选择和防窥模式；更新日志没有写这次回归。
- 12 月起 WorkBuddy 出现在第三方设备的系统入口：Flyme AIOS 的工作模式（合作方 ECARX 通稿，12 月初起全国 OTA）和雷鸟 iO 智能眼镜（12-11 发布会快讯，接入方式未披露）。
- 电脑操控（11-20 公测）让 WorkBuddy 能直接操作微信桌面端：社区实测中它代发私聊、读取回复、总结朋友圈，不经微信助理（ClawBot）。

## 手机上的两条路：App 与助理

接入指南称助理支持通过微信、企业微信、QQ、飞书、钉钉远程控制电脑上的 WorkBuddy，同时在开头「推荐使用移动端 App」：App 可用文字、语音、图片、文件下达任务，有「云端工作」和「连接电脑」两种模式，同账号登录即可，不必创建机器人；需要用即时通讯平台时才看下方各平台的指南（[帮助：助理接入指南]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant-guide" >}})）。

App 的平台官方帮助页没有列出。据程序员鱼皮 12-04 的教程，手机端支持 iOS、Android、鸿蒙手机版和微信小程序，个人用户可在「设置 → 助理」里用「微信助理」扫码绑定，或用「腾讯 WorkBuddy」微信小程序连接电脑（[国产版 Codex 保姆级教程]({{< relref "/docs/workbuddy/sources/community/2026-12-04-yupi-workbuddy-hands-on" >}})）。天工开智的实测者也称有电脑端、手机客户端和小程序三端，通勤时在手机上发条微信，家里的电脑接着干（[天工开智实测]({{< relref "/docs/workbuddy/sources/media/2026-11-24-tiangongkaizhi-workbuddy-hands-on" >}})）。5.13.0（12-09，灰度中）新增「移动端登录与远程连接的独立开关，可按渠道配置生效范围」（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。

助理的帮助页说它解决「离开电脑后无法及时处理工作」的问题：手机发一条消息，电脑上的 WorkBuddy 自动执行，完成后把结果同步回对应平台，场景是外出、通勤、会议期间和日常协作中跟进任务（[帮助：助理]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant" >}})）。12-08 改写后的帮助页不再用「遥控器」的比喻，改称「远程任务」，定位未变。助理固定一个会话、一个专属文件夹（见[运行环境]({{< relref "/docs/workbuddy/analysis/runtime" >}})）。微信发起的任务可以回到电脑上查看完整的执行过程和结果，接着追问、细化；微信消息到达时桌面端自动切到「助理」标签（[帮助：助理接入指南]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant-guide" >}})）。

## 五种即时通讯接入的门槛

12-08 版帮助页列出五种平台：微信助理、企微助理、QQ 机器人、飞书、钉钉机器人（[帮助：助理]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant" >}})）。此前与微信助理功能相同、二选一的「微信客服号」已从平台表和接入指南中整节删去（[帮助：助理]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant" >}})、[帮助：助理接入指南]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant-guide" >}}) 的收录说明），帮助页没有说明原因。程序员鱼皮 12-04 的教程称「设置 → 助理」里可以看到「7 大国内通道」（[国产版 Codex 保姆级教程]({{< relref "/docs/workbuddy/sources/community/2026-12-04-yupi-workbuddy-hands-on" >}})），与帮助页的五种不一致，教程没有列出是哪七种。

| 平台 | 绑定方式 | 要求与限制 |
| --- | --- | --- |
| 微信助理 | 扫码，不需要 App ID/Secret；卡片上点「连接」，绑定后显示「取消连接」 | WorkBuddy ≥ 4.6.4、微信 ≥ 8.0.70；一对一绑定，换微信账号须先解绑 |
| 企业微信 | 管理员在管理后台、普通成员在企业微信客户端「工作台 → 智能机器人应用」创建 API 模式机器人；推荐 WebSocket 长连接（Bot ID + Secret，在 WorkBuddy「企业微信机器人 → 连接 → 更多连接方式」中填写），备选 URL 回调 | 支持私有化部署企业微信的自定义地址；群聊 @机器人 下发任务 |
| QQ | 在 QQ 开放平台创建机器人取得 AppID/AppSecret，再在 WorkBuddy 里 QQ 扫码连接，或选 WebSocket 长连接、URL 回调手填凭证 | 须实名认证的 QQ 账号；AppSecret 二次查看强制重置；私聊与群聊 @ |
| 飞书 | 企业自建应用，批量导入消息、日历、多维表格、云文档等权限，配事件订阅与卡片回调后发布 | WebSocket 适合没有公网 IP 的用户 |
| 钉钉 | 创建应用并开通三项权限 | 须企业管理员权限；群的归属组织须与机器人相同 |

12-08 版接入指南把「推荐」留给了移动端 App，表内各平台不再标推荐项；企业微信一节不再提扫码快捷绑定，长连接改为在「更多连接方式」里手填 Bot ID 和 Secret（[帮助：助理接入指南]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant-guide" >}})）。

来源：[帮助：助理接入指南]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant-guide" >}})、[帮助：助理]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant" >}})。解绑在「设置 → 助理」的平台卡片上点「取消链接」：本地删除该平台的接入配置，平台侧的机器人仍在但消息不再被接收，已执行任务的历史保留，其他平台不受影响（[帮助：助理]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant" >}})）。微信助理能做的事包括启动或继续任务、回答追问、批准命令执行和文件修改、查看输出和差异、收到完成通知，支持文字、图片、文件和语音（需开启微信语音转文字）（[帮助：助理接入指南]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant-guide" >}})）。接入指南中飞书、钉钉两节把用途写成「远程控制 WorkBuddy 完成各种编程任务」，其余各节写办公场景（[帮助：助理接入指南]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant-guide" >}})）。

渠道的时间线（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）：4.6.0（03-19）企业微信、钉钉、飞书、QQ 多渠道机器人；4.6.4（03-22）微信 ClawBot；4.9.1 IM 文本审批，可以用文字回复批准高危命令；5.3.11（08-07）企微助理逐字流式输出。日志也记录了多次渠道故障修复，如 4.22.4 修复「群消息未检查 @mention 就自动回复」、5.5.3 修复企微群聊 @机器人后一直「思考中」、5.8.1 修复扫码连接微信客服号后无法发消息（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。

## 企业微信：机器人进通讯录

10 月 14 日 WorkBuddy 宣布与企业微信深度融合，以企业微信机器人的形式出现在聊天列表里；企业微信桌面端升级到 5.0.12 后，可在侧边栏「智能机器人」入口领取试用（[数智奔流企业微信实测]({{< relref "/docs/workbuddy/sources/community/2026-10-19-shuzhibenliu-wecom-hands-on" >}})）。据作者转述 10 月 15 日的官方直播，推荐用法是「手机上派活、到工位打开电脑活已干完的多端接力」（[数智奔流企业微信实测]({{< relref "/docs/workbuddy/sources/community/2026-10-19-shuzhibenliu-wecom-hands-on" >}})）。作者实测中，日常对话与定时任务都在这个机器人窗口进行，回复只发回消息的来路（[数智奔流企业微信实测]({{< relref "/docs/workbuddy/sources/community/2026-10-19-shuzhibenliu-wecom-hands-on" >}})）。

发布当天的两篇媒体实测补充了细节：

- **入口**：WorkBuddy 以机器人身份进入企业微信通讯录，可以私聊或拉进群聊；也可以在企业微信助手「大圆」里关联它；复杂任务切到 WorkBuddy 独立工作台，需要本地文件时用企业版客户端、以企业微信身份登录（[智东西企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-zhidx-wecom-hands-on" >}})、[爱范儿企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-ifanr-appso-wecom-hands-on" >}})）。
- **分工**：聊天消息的读取、检索、发送由「大圆」承接，文档、日程、会议、待办、邮件等业务数据经 wecom-unified（CLI）调用（[智东西企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-zhidx-wecom-hands-on" >}})）。全天候科技称聊天记录由独立的 Agent 保护，WorkBuddy 不能直接读其他员工的聊天（[全天候科技]({{< relref "/docs/workbuddy/sources/media/2026-10-30-quantianhoukeji-buddy-one-integration" >}})）。
- **对外动作**：可以在授权范围内发消息、建群、存微盘、@负责人提醒；建群时弹出确认框，发送文本、链接、文件前须手动确认接收对象和内容（[爱范儿企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-ifanr-appso-wecom-hands-on" >}})、[智东西企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-zhidx-wecom-hands-on" >}})）。
- **账号**：企业微信账号与原有 WorkBuddy 账号的数据和使用状态不互通（[智东西企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-zhidx-wecom-hands-on" >}})）。
- **管理**：管理员按企业微信组织架构统一分配使用资格、设置权限、管理用量、采购算力（[爱范儿企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-ifanr-appso-wecom-hands-on" >}})）。

智东西还提到企业微信新版本在灰度内测「频道」，可以把机器人加进频道协作（[智东西企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-zhidx-wecom-hands-on" >}})），可能对应 5.11.0 日志中的「频道 IM」，资料没有明说。

## 手机远程控制整台电脑（Beta）：下线后回归

产品笔记作者三哥 2026-10-27 介绍，WorkBuddy 以插件形式上线远程控制（WorkBuddy Remote），在「设置—设备连接」中，标 Beta。电脑端须授予屏幕录制与系统录音、辅助功能两项系统权限；之后手机 WorkBuddy 顶部出现连接图标，横屏显示电脑桌面，可以用虚拟键盘、虚拟鼠标和触屏手势操作，画质可选 720p、1080p；被控电脑显示屏幕共享状态，可以随时关闭（[产品笔记：远程控制]({{< relref "/docs/workbuddy/sources/community/2026-10-27-chanpinbiji-remote-control" >}})）。

它控制的是整台电脑：作者演示了远程在微信里找同事并发送电脑上的文件，称「其他远程控制软件，可以卸载了」，并称功能免费（[产品笔记：远程控制]({{< relref "/docs/workbuddy/sources/community/2026-10-27-chanpinbiji-remote-control" >}})）。这些是作者的演示和说法，官方帮助页没有收录这个插件，文中也没有延迟、断线、失败的记录。

据三哥 12-11 的后续文章，这个功能上线时叫「远程遥控」，后改称「远程控制」；没过多久被「悄悄下线」，官方没有说明，作者的解释是它本是灰测中的 Beta 功能、并非全量覆盖。5.13.0 灰测版中它重新出现在「设置—设备连接」，仍标 Beta，WorkBuddy Remote 插件从 V1.0.0.60 升到 V1.1.0.97；手机 App 首页右上角新增一键连接入口；全屏操控时右侧「操作」菜单多了「设置」，含两项新功能（[WorkBuddy 远程控制回归]({{< relref "/docs/workbuddy/sources/community/2026-12-11-workbuddy-remote-control-returns" >}})）：

- **多显示屏管理**：电脑接多块屏时，原先默认只投当前那块，现在可在手机上选择投送和操控哪一块。
- **防窥模式**：开启「电脑端隐私屏保」后，远程操控时电脑本地屏幕黑屏或显示屏保，画面只在手机上显示，回应了 10 月版本中「被控电脑显示屏幕共享状态」、旁人能看到操作画面的问题。

下线和恢复的具体日期、下线原因文中都没有给，「悄悄下线」的依据是用户留言和作者的观察；作者称有用户曾因此卸载网易 UU、向日葵等远程桌面软件，下线后又装回（[WorkBuddy 远程控制回归]({{< relref "/docs/workbuddy/sources/community/2026-12-11-workbuddy-remote-control-returns" >}})）。5.13.0 的更新日志没有写远程控制回归，只有一条「修复远程桌面远端程序被误关闭的问题」（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。合作方 ECARX 12-03 的 Flyme AIOS 通稿也提到 WorkBuddy「支持远程操作已连接的本地电脑」，在设备连接并授权后可用移动设备操作电脑（[Flyme AIOS 接入 WorkBuddy]({{< relref "/docs/workbuddy/sources/community/2026-12-03-ecarx-flyme-aios-workbuddy" >}})），三家智能体中只写了 WorkBuddy 这一项。

推断：远程控制与助理是两条不同的路：助理只把文字指令交给 WorkBuddy，远程控制则把整台电脑的画面和键鼠交给手机。后者绕开了 WorkBuddy 的审批机制，安全上依赖系统权限和用户自己的操作。

## 经电脑操控操作微信桌面端

电脑操控给了另一种进入微信的方式：不是作为机器人接收消息，而是像用户一样操作微信桌面端。三哥的实测中，它在置顶对话里找到联系人代发了一条私聊（附「WorkBuddy 自动发送」），对方回复后又读屏取回回复，还刷新朋友圈总结了最近 3 条（[产品笔记：电脑操控跨应用实测]({{< relref "/docs/workbuddy/sources/community/2026-11-21-workbuddy-computer-control-woshipm" >}})）。cxuanAI 让它在后台只读巡检两位同事的独立聊天窗口并整理出待办（[cxuanAI：电脑操控打通微信]({{< relref "/docs/workbuddy/sources/community/2026-11-30-cxuanai-computer-use-wechat" >}})）。微笑哥在 Mac 上让它只读整理微信拍摄群和企业微信接单群：拍摄群读到 11 条消息，列出 1 项待办、1 个待回复的问题、6 处需确认的细节；接单群因不断有新消息，它写了「无法精确计数」（[电脑操控办公五场景实测]({{< relref "/docs/workbuddy/sources/community/2026-11-28-weixiaoge-computer-use-office" >}})）。这是与企业微信机器人接入并行的另一条路。据 cxuanAI 解读的技能规则，代替用户在群聊、朋友圈、公开频道发消息被列为禁止，私聊要先确认（[cxuanAI：电脑操控打通微信]({{< relref "/docs/workbuddy/sources/community/2026-11-30-cxuanai-computer-use-wechat" >}})），详见[安全]({{< relref "/docs/workbuddy/analysis/security" >}})。

渠道相关的修复：5.12.1（11-27）修复微信机器人重启后首条消息发送失败、企业微信会话偶发卡住；5.12.2（11-30）修复重新打开企业微信合作机器人会话后看不到企业微信端新增的对话；助理的「自动截断上下文时间」在空闲超时后对桌面端和企业微信的新消息重置上下文（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。

## 第三方设备入口：Flyme AIOS 与雷鸟 iO

ECARX 12-03 宣布 Flyme AIOS 的一次大版本 OTA，把 WorkBuddy、阿里 QwenWork、百度 DuMate 接入 Flyme AI 助手：轻量请求仍由 Flyme AI 助手在本机处理，多步骤办公任务切换到「工作模式（Work Mode）」，在统一的系统级入口选用三家之一，由智能体拆步骤生成文档、报告、演示文稿或交互网页；推送计划 12 月初起在中国全国进行（[Flyme AIOS 接入 WorkBuddy]({{< relref "/docs/workbuddy/sources/community/2026-12-03-ecarx-flyme-aios-workbuddy" >}})）。这是合作方的新闻稿，不是腾讯一方的说法；通稿把「智能体在智能硬件与车机座舱中的部署」列为今后探索的方向，并没有说 WorkBuddy 已上车（[Flyme AIOS 接入 WorkBuddy]({{< relref "/docs/workbuddy/sources/community/2026-12-03-ecarx-flyme-aios-workbuddy" >}})）。

据每经AI快讯转引 21世纪经济报道，12-11 雷鸟 iO 系列技术发布会披露 WorkBuddy、千问办公、豆包工作已接入雷鸟 iO 智能眼镜，可处理梳理消息、提炼文档、处理邮件等事务，「抬头即可在眼睛上查看Agent工作进度」（原文如此，疑为「眼镜」）（[WorkBuddy 接入雷鸟iO]({{< relref "/docs/workbuddy/sources/media/2026-12-11-rayneo-io-workbuddy" >}})）。快讯只有一句话，接入方式、可用时间、是否需要 OTA 都没有披露。两者的设备层细节见[设备]({{< relref "/docs/workbuddy/analysis/devices" >}})。

## 桌面端的截图提问

据三哥 12-09 的实测（macOS），5.12.3 的桌面端多了一个输入入口「截图提问」，更新日志的 5.12.3 条目没有列出这一项（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。它可从输入框「+」号菜单唤起，也可用快捷键 ⌥ + ⌘ + A 在任何应用里截图，点「确定」后自动跳转到 WorkBuddy、截图作为附件带入对话；截图时可圈选、加箭头、画笔、打码、写字；首次使用须授予「录制屏幕」权限，并重启 WorkBuddy 才生效（[截图提问实测]({{< relref "/docs/workbuddy/sources/community/2026-12-09-workbuddy-screenshot-question" >}})）。文中没有说明 Windows 上的快捷键。

## 海外协作工具

据全天候科技，腾讯集团高级执行副总裁汤道生在 10 月 29 日的腾讯全球数字生态大会上宣布 WorkBuddy 将全面开放产品架构，支持企业自研 Agent、第三方 Agent、第三方即时通讯接入，WorkBuddy 已接入 Slack、Telegram 等海外协作工具（[全天候科技]({{< relref "/docs/workbuddy/sources/media/2026-10-30-quantianhoukeji-buddy-one-integration" >}})）。帮助中心 12-08 版的接入指南仍只列国内渠道，且减为五种（[帮助：助理接入指南]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant-guide" >}})）。

## 自己的邮箱

「我的邮箱」为每个用户创建专属地址（如 `xxx.agent@agent.qq.com`），由 Agent Mail 提供底层服务，让 WorkBuddy 有独立的收发邮件身份，「不借用您的个人邮箱代发」（[帮助：我的邮箱]({{< relref "/docs/workbuddy/sources/official/2026-07-27-help-mailbox" >}})）。官方称做它是为了解决入口（发封邮件就能触发）、身份和工作流三个问题，「收件在界面看，干活在对话里」（[帮助：我的邮箱]({{< relref "/docs/workbuddy/sources/official/2026-07-27-help-mailbox" >}})）。

- **开通**：手动开通，须同意补充协议并用手机号验证；开通和在界面查看不收费，在对话里处理邮件按正常任务消耗积分；端内查看邮件不消耗 Token。
- **对外动作**：回复、转发不自动发送，须用户确认；没有补充内容时会先询问「你想怎么回、发给谁」。
- **状态**：运行中、已停用、已封禁/冻结（显示错误码与原因）。

来源：[帮助：我的邮箱]({{< relref "/docs/workbuddy/sources/official/2026-07-27-help-mailbox" >}})。

## 以谁的名义对外

资料中有三种身份：即时通讯里是 WorkBuddy 的机器人；邮箱是 WorkBuddy 自己的 agent 地址；连接器（如 QQ 邮箱的发送邮件权限）则以用户本人身份和授权范围执行（[帮助：连接器]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-connector" >}})）。资料没有说明对外发信时是否标明 AI 身份。

## 资料缺口

- ~~移动端 App 的平台（iOS、Android）~~：社区教程称支持 iOS、Android、鸿蒙手机版和微信小程序（[国产版 Codex 保姆级教程]({{< relref "/docs/workbuddy/sources/community/2026-12-04-yupi-workbuddy-hands-on" >}})），官方帮助页仍未列出；上线时间与功能范围仍缺。
- 微信客服号为什么从帮助页删去，已绑定的用户是否还能用；社区教程说的「7 大国内通道」具体是哪七种。
- 邮箱的发信频率限制、反垃圾规则和封禁条件。
- 「频道 IM」（5.11.0 新增消息卡片）是否就是企业微信的「频道」。
- 远程控制插件的官方说明：是否收费、延迟、安全限制、上线日期；下线与 5.13.0 回归的原因和日期（目前只有社区作者的记录）。
- 雷鸟 iO 接入 WorkBuddy 的方式、可用时间与功能范围；Flyme AIOS 工作模式里 WorkBuddy 用的是哪个账号、按什么计费。
- 截图提问在 Windows 上的入口与快捷键。
- Slack、Telegram 接入的官方出处、开放范围与接入方式；是否支持 WhatsApp。

## 主要资料

- 官方：[帮助：助理接入指南]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant-guide" >}})（12-08 版五种接入方式的步骤、推荐移动端 App）、[帮助：助理]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant" >}})（12-08 版助理定位、平台表与解绑）、[帮助：我的邮箱]({{< relref "/docs/workbuddy/sources/official/2026-07-27-help-mailbox" >}})（专属邮箱）、[帮助：连接器]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-connector" >}})（连接器以用户身份执行）、[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})（渠道时间线与故障修复）
- 媒体：[智东西企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-zhidx-wecom-hands-on" >}})、[爱范儿企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-ifanr-appso-wecom-hands-on" >}})（企业微信接入细节）、[全天候科技]({{< relref "/docs/workbuddy/sources/media/2026-10-30-quantianhoukeji-buddy-one-integration" >}})（开放架构、Slack 与 Telegram）、[WorkBuddy 接入雷鸟iO]({{< relref "/docs/workbuddy/sources/media/2026-12-11-rayneo-io-workbuddy" >}})（雷鸟 iO 眼镜）、[天工开智实测]({{< relref "/docs/workbuddy/sources/media/2026-11-24-tiangongkaizhi-workbuddy-hands-on" >}})（三端与手机派活）
- 社区：[产品笔记：远程控制]({{< relref "/docs/workbuddy/sources/community/2026-10-27-chanpinbiji-remote-control" >}})（远程控制插件）、[WorkBuddy 远程控制回归]({{< relref "/docs/workbuddy/sources/community/2026-12-11-workbuddy-remote-control-returns" >}})（远程控制下线与回归、多屏与防窥）、[Flyme AIOS 接入 WorkBuddy]({{< relref "/docs/workbuddy/sources/community/2026-12-03-ecarx-flyme-aios-workbuddy" >}})（Flyme AIOS 工作模式，合作方通稿）、[国产版 Codex 保姆级教程]({{< relref "/docs/workbuddy/sources/community/2026-12-04-yupi-workbuddy-hands-on" >}})（移动端平台与「7 大国内通道」）、[截图提问实测]({{< relref "/docs/workbuddy/sources/community/2026-12-09-workbuddy-screenshot-question" >}})（截图提问）、[产品笔记：电脑操控跨应用实测]({{< relref "/docs/workbuddy/sources/community/2026-11-21-workbuddy-computer-control-woshipm" >}})、[cxuanAI：电脑操控打通微信]({{< relref "/docs/workbuddy/sources/community/2026-11-30-cxuanai-computer-use-wechat" >}})、[电脑操控办公五场景实测]({{< relref "/docs/workbuddy/sources/community/2026-11-28-weixiaoge-computer-use-office" >}})（经电脑操控操作微信与企业微信）、[数智奔流企业微信实测]({{< relref "/docs/workbuddy/sources/community/2026-10-19-shuzhibenliu-wecom-hands-on" >}})（企业微信机器人实测）
