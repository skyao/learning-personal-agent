---
title: "Grok Bot：设备"
linkTitle: "设备"
weight: 60
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  Grok Bot 的工作在每位用户一台的云端计算机上完成。桌面端（macOS、Windows、Linux）和手机端（iPhone、Android）主要用来聊天、审核和审批，两端看到的是同一批 Bot 和同一台云端计算机。桌面电脑还可以作为 Bot 的本地执行端和网络出口；Mac 版 1.17.0 起，获准的 Bot 还能看屏幕并操作鼠标键盘，仍在渐进放量。车内可经 CarPlay 和 Tesla 与 Bot 语音交流。2026-12 起 iPhone 应用可读 Apple Health，Apple Watch 应用可在手腕上与 Bot 语音通话；资料中没有眼镜或专用硬件。
---

## 概要

- 截至 2026-11-12 的资料，Grok Bot 的客户端有两类：桌面应用（macOS、Windows、Linux）和手机应用（iOS 18 以上的 iPhone、Android 9 以上）。12-10 版常见问题补了一句，iOS 应用也能在 iPadOS 18 以上的 iPad 上运行（[常见问题]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-faq" >}})）。官方部署文档把客户端定为聊天、审核和审批的「瘦客户端」，工作在托管的云端计算机上完成。
- 手机与桌面连接的是同一批 Bot、对话、例程和同一台云端计算机，因此登录状态两端通用。11-05 版入门文档写示范教学、测试例程、更新计算机仍只能在桌面端做，11-28 版删去了这句（资料页收录说明记载）；手机端 1.19.0 起不能新建群聊。
- 用户自己的桌面电脑有两个额外角色。一是作为 Bot 的本地执行端：Bot 可在上面运行命令、复制文件，每台电脑可分别设为「始终允许」「每次询问」「从不允许」。二是作为网络出口：开启后，Bot 云端计算机的网页流量经桌面转出。
- 通知按设备做了分工和去重：用户正在用桌面时，提醒先发到桌面，约 3 分钟后才推送到手机。
- 本地执行端只属于个人 Bot。Team Bot 在云端运行，不能在用户自己的电脑上工作（[文档：创建 Team Bot]({{< relref "/docs/grok-bot/sources/official/2026-11-13-xai-docs-create-a-team-bot" >}})）。
- 2026-11 有用户把手机当作触发源：手机的到达与离开事件经 webhook 唤醒 Bot，原始 GPS 轨迹不上云（[Timeline：位置触发 Bot]({{< relref "/docs/grok-bot/sources/community/2026-11-21-timeline-grok-bot-symbiosis" >}})、[Timeline：按位置省额度]({{< relref "/docs/grok-bot/sources/community/2026-11-23-timeline-footsteps-quota" >}})）。这是用户自己搭的做法，不是官方功能。
- 2026-11-30 的官方语音指南把 CarPlay 和 Tesla 列为车内使用 Bot 的途径（[指南：给 Bot 声音]({{< relref "/docs/grok-bot/sources/official/2026-11-30-giving-grok-bot-a-voice" >}})），车辆从只有一句话的线索变成了官方写明的入口；交互细节仍很少，语音能力本身见[交互渠道]({{< relref "/docs/grok-bot/analysis/channels" >}})。
- 2026-12 Apple 设备一侧有两次扩展。12-04 iPhone 应用加入 Apple Health 连接器，只读心率、活动、睡眠等用户允许的数据，读取后发给 Grok 作答（[接入 Apple Health]({{< relref "/docs/grok-bot/sources/media/2026-12-04-grok-bot-apple-health" >}})）。12-10 Apple Watch 应用上线，有通话按钮、设置和以文字显示回复的界面，主要是与 Bot 语音通话（[登陆 Apple Watch]({{< relref "/docs/grok-bot/sources/media/2026-12-10-grok-bot-apple-watch" >}})）；社区作者称手表是启动和批准任务的遥控器，工作仍在云端电脑上完成（[Grok Bot 手表与健康数据]({{< relref "/docs/grok-bot/sources/community/2026-12-10-the5krunner-apple-watch-health" >}})）。资料中没有眼镜或专用硬件。
- Bloomberg 12-09 比较 Apple 用户的体验时写道，Dots 有 iCloud Mail 和 Calendar 插件，设备不在线也能处理；Muse 和 Grok 的邮件与日历整合「只在你的 Mac 开着时才有效」，但两者的 iPhone 应用能与 Apple Home 整合（[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})）。这类经用户设备读写 Apple 数据的集成，与托管电脑上的工作不同，依赖用户设备在线。
- 2026-11 中旬有一份 Windows 真机安装实测（[实测：Grok Bot 指南]({{< relref "/docs/grok-bot/sources/community/2026-11-15-grok-bot-setup-running-bots-office" >}})）：安装包由 Cursor 背后的 Anysphere, Inc. 签名，Windows 1.1.0 版中作者找不到 Settings 界面，用量和连接改到 grok.com/dashboard 管理。
- 2026-12 下旬，用户自己的 Mac 多了一个角色：第三方在 1.17.0 版中核实，Bot 可在获准后看到屏幕、移动鼠标和打字；功能按账号渐进放量，官方更新日志与文档截至 12-31 都没有记载（[GrokShelf：Mac 电脑控制]({{< relref "/docs/grok-bot/sources/community/2026-12-31-grokshelf-computer-use-mac" >}})）。12-18 iPhone 应用正式支持 CarPlay（[9to5Mac：CarPlay]({{< relref "/docs/grok-bot/sources/media/2026-12-18-grok-bot-carplay" >}})）。

## 桌面与手机：同一台云端计算机的两个入口

官方部署文档写明，客户端只用于聊天、审核和审批，Bot 在托管计算机上工作。托管计算机是 Cursor 云端的 Linux 机器，每位成员一台，不加入 MDM（[部署文档]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-deployment" >}})）。运行环境的细节见[运行环境]({{< relref "/docs/grok-bot/analysis/runtime" >}})。

2026-08-11 发布时，beta 只面向桌面和 iOS（[官方发布]({{< relref "/docs/grok-bot/sources/official/2026-08-11-introducing-grok-bot" >}})）；Android 应用出现在之后的文档中。

各终端的系统要求，以 docs.x.ai 常见问题（2026-10-28 版）和 Cursor 部署文档（2026-11-05 收集）为准：

| 终端 | 要求与形态 | 资料 |
| --- | --- | --- |
| macOS | Apple 芯片与 Intel；`.dmg` 安装 | [常见问题]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-faq" >}})、[部署文档]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-deployment" >}}) |
| Windows | x64、Arm64；Setup `.exe`，按用户安装 | 同上 |
| Linux | x64、Arm64；`.deb`、`.rpm`、AppImage | 同上 |
| iPhone | iOS 18 以上，App Store 分发 | 同上 |
| Android | Android 9 以上，Google Play 分发 | 同上 |

平台清单在官方页面之间并不一致。据 UseWhichTool 截至 2026-11-21 的核查，x.ai/bot 产品页只提供 macOS 下载、提到桌面端和 iOS，文档则列出三种桌面系统和 iOS、Android（[13 款助手对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}})）。AgentMsgr 的评测另写可在 iPad 上使用（[AgentMsgr 深度评测]({{< relref "/docs/grok-bot/sources/community/2026-11-10-grok-bot-review-agentmsgr" >}})），12-10 版常见问题也写明「iOS 应用还可以在 iPadOS 18 或更高版本的 iPad 上运行」（[常见问题]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-faq" >}})）。第三方对照对 Grok Bot 应用端的写法各不相同，MadRobot 列为「Mac、iPhone、Android、特斯拉汽车」（[四款横评：谁值得付费]({{< relref "/docs/industry/sources/community/2026-12-02-dots-muse-duet-grok-bot-compared" >}})）；Stacktree 8 月写 Android 版据称即将推出（[Grok Bot 详解]({{< relref "/docs/grok-bot/sources/community/2026-08-20-grok-bot-explained-stacktree" >}})），Crumpy.net 12-11 仍写「Android 标注为即将推出」（[Grok Bot 与 Duet 配置]({{< relref "/docs/industry/sources/community/2026-12-11-crumpy-grok-bot-duet-setup" >}})），与官方列出的 Android 9 以上应用不符。

官方常见问题早先称桌面端界面有 37 种语言、手机应用有 12 种，11-28 版改为「桌面端和手机应用各有 38 种语言」（据资料页收录说明与内容摘要）。桌面、iPhone 和 Android 都支持实时语音聊天，Bot 还可以发送语音备忘录（[常见问题]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-faq" >}})）。社区教程的描述是「你在电脑上和手机上看到的是同一批 Bot，聊天记录也是同步的」（[鱼皮：大厂为什么都在卷]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})）。

xAI 的入门指南从用户角度说明了「同一台计算机」的效果。作者称 Bot 在云端运行，「我在手机和桌面上得到的是同一台计算机」，所以 Facebook 已登录的状态两端都能用；作者的个人 CRM Bot 是「在手机上用 10 到 15 分钟搭好」的（[Grok Bot 入门 101]({{< relref "/docs/grok-bot/sources/official/2026-09-11-guide-grok-bot-101" >}})）。用量也不分端：帮助文档写明，macOS 和 iOS 共享同一个与 Cursor 账号绑定的用量桶，两个应用调用同一后端（[套餐与计费]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-plans" >}})）。

### Windows 真机安装实测

以色列 exsitu 2026-11-14 至 11-15 在 Windows 11 和 iPhone 上自费实测（[实测：Grok Bot 指南]({{< relref "/docs/grok-bot/sources/community/2026-11-15-grok-bot-setup-running-bots-office" >}})），macOS、Linux、Android 未测。要点：

- 安装包 `Grok_Bot_1.1.0_Setup.exe` 约 127MB，安装需约 420MB（「Space required: 419.5 MB」），可选只为当前用户或为所有用户安装，测试选了前者。
- 用 PowerShell 校验签名，结果为 Valid，签名者是 Anysphere, Inc.；作者解释这是 Cursor 背后的公司。发布页的下载按钮指向 api2.cursor.sh，作者建议只从 x.ai/bot 下载并校验签名。
- 在测试的 Windows 1.1.0 版中，作者「没有找到 Settings」，自动审核等设置只能按文档记录、未实测；用量、额度和连接要到 grok.com/dashboard 管理。

推断：官方文档按桌面端写设置路径，Windows 版在 11 月中旬可能还没有完整的设置界面；资料只有这一份 Windows 实测，无法判断是版本差异还是作者没找到入口。

### 手机端能做的事比桌面少

据官方入门文档，手机端可以「给 Bot 发消息、查看并接管计算机、批准操作、暂停或恢复例程」（[开始使用]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-get-started" >}})）。11-05 版还写示范教学、测试例程和更新计算机仍在桌面端，11-28 版删去了这句（资料页收录说明记载），没有说明这些功能是否已能在手机上做。帮助文档还列出了几处手机端限制：

- 手机应用 1.19.0 起不能新建群聊，只能在电脑上创建（[群聊]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-group-chats" >}})）。
- 有些提供方无法从手机浏览器完成登录。在 1.19.0 以上的手机应用中，Adapter、Robinhood、Intercom 以及 iPhone 上的 Postiz 会提示在电脑上连接（[连接应用]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-connect-apps" >}})）。
- 手机上共享和浏览 Bot 需要 1.19.0 以上；共享 Bot 不能成为主 Bot（[共享 Bot]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-shared-bots" >}})）。
- 1Password 的新集成没有覆盖的账号，手机上会提示「1Password can only be set up on a Mac」，要回到电脑上设置（[docs.x.ai：电脑与应用]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-computer-and-apps" >}})）。

更新日志 v1.3.0（2026-11-24）起，设置会列出账户上的设备，可以移除已离线的手机；v1.10.0（12-09）起，「在你组织管理的手机上，登录会遵循其设备登录策略」，手机上的拉取请求卡片显示实时合并状态（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。

推断：从这些限制看，手机端的定位是随时查看和审批，需要较长交互或复杂登录的配置仍放在桌面端。

## 用户自己的电脑：本地执行端与网络出口

### Bot 可以在用户电脑上运行命令

11-05 版推理钩子文档的工具分类中，有成员电脑上的工具与两台电脑之间的文件复制（`user-computer`），以及手机和设备工具（`user-phone`、`user-device`）（[推理钩子]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-inference-hooks" >}})）。11-28 重收的存档里已没有这份分类，收录说明也没有记载这项删改；`user-phone`、`user-device` 能做哪些操作，资料始终没有说明。

12-08 的审批文档写明了本地执行的现行规则（[docs：审批与自动审查]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-approvals-and-auto-review" >}})）：成员的笔记本在 SpaceXSI 云之外，Bot 在上面工作前先询问；通过桌面应用，Bot 可以运行命令、读取文件，在它的电脑与成员的机器之间移动文件，默认每条命令前询问，「并显示确切的命令」。成员在 Settings > Computer 下选每次都问、始终允许或从不允许；管理员用 Execution on Local Computer 为团队封顶，默认值 Always allow 把选择留给成员，成员自己更严格的设置仍然生效；Enterprise 可按用户组覆盖。

更新日志记录了这部分能力的演进（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）：

- 设置中有「计算机」部分，列出用户的计算机，每台可分别选「始终允许」「每次询问」或「从不允许」。
- 用户可以在另一台已登录的计算机上批准某台计算机上的任务。
- Bot 在用户计算机上运行的命令会在短暂连接中断和长时间等待中继续。工作原本是给某台离线计算机准备的时，Bot 会告诉用户，不会未经询问就换到另一台计算机上运行。

审批规则的整体设计见[安全]({{< relref "/docs/grok-bot/analysis/security" >}})。

### 经桌面转出网页流量

部分网站会屏蔽云端计算机的流量。为此，官方提供「通过本计算机路由流量」开关，打开后「让网站看到你自己的连接」（[常见问题]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-faq" >}})）。设置文档的说明如下（[设置]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-settings" >}})、[设置与通知]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-settings-and-notifications" >}})）：

- 打开后，Bot 计算机的网页流量经当前桌面转出，目的地看到的是桌面的 IP 地址。
- 解析到私有地址或 VPN 地址的站点会被阻止，除非组织已经允许；设置里会显示本次会话阻止了多少站点。
- 同一时间只有一台桌面在路由。
- 管理员的控制方式变了。2026-11-05 收集的设置文档写的是：Enterprise 管理员关闭「Allow Local Egress Routing」后，开关锁定，生效中的路由在五分钟内停止。2026-11-28 起的私有网络文档和 Teams 文档改为团队级三档（[文档：私有网络]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-private-networks" >}})、[文档：Teams 与 Enterprise]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-teams" >}})）：「始终开启」要求路由，成员关不掉，成员的电脑都不在线时 Bot 拒绝本该路由的站点，不改走云端；「由成员决定」是默认值；「始终关闭」停止路由，但可以按用户组为组内成员放行。
- 更新日志 v1.6.0（2026-12-01）称，开启路由时过期的令牌会被替换、电脑网络会自行恢复，管理员锁定时 Bot 会说明由管理员控制（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。私有网络的其他接入方式（Tailscale 等）见[运行环境]({{< relref "/docs/grok-bot/analysis/runtime" >}})。

## 通知在桌面与手机之间分工

据 docs.x.ai 的设置文档，macOS 或 Windows 桌面正在使用时，Bot 的通知发到桌面，不发手机；Bot 需要用户输入时，手机约 3 分钟后才收到通知，除非用户先打开了该 Bot、关闭了通知或隐藏了它（[设置与通知]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-settings-and-notifications" >}})）。Cursor 版设置文档补充，Grok Bot 处于焦点时通知会被抑制；群聊没有按 Bot 的通知开关（[设置]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-settings" >}})）。更新日志中，桌面通知会跳过用户在另一台设备上已读的回复（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。

设置也分账号级和设备级：个人的 Auto-review 规则保存到账号，「相同的规则会应用于每台桌面和 iPhone」（[设置]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-settings" >}})）。

2026-11-19 的主动出手文档写明，通知开关在手机上位于 Bot 的配置文件里，在桌面端则要让 Bot 自己关闭通知（[文档：主动出手]({{< relref "/docs/grok-bot/sources/official/2026-11-19-xai-docs-initiative" >}})）。

## 手机位置作为触发源（用户自建）

位置应用 Timeline 的开发者在 2026-11-21、11-23 的两篇文章里，把手机的到达与离开事件（iOS 的访问检测）经签名 webhook 接进 Grok Bot，用来触发例程（[Timeline：位置触发 Bot]({{< relref "/docs/grok-bot/sources/community/2026-11-21-timeline-grok-bot-symbiosis" >}})、[Timeline：按位置省额度]({{< relref "/docs/grok-bot/sources/community/2026-11-23-timeline-footsteps-quota" >}})）。作者只发解析后的停留点，原始 GPS 轨迹不上云；保留投递日志，可以查看每次唤醒的载荷，一键撤销访问。作者列出的局限都来自设备侧：iOS 的访问检测为了省电会延迟几分钟，不适合即时用途；手机没电时收不到离开事件；Bot 的 macOS 集成（Messages、Notes、Reminders）依赖 MacBook，笔记本休眠时 Bot 不知道用户在不在。作者也提到 OwnTracks、Home Assistant 或快捷指令可以做同样的事。

官方也有一项与位置有关的手机功能：更新日志 v1.1.0（2026-11-13）称，Bot 可以添加、更改或移除 iPhone 提醒，在用户到达或离开某地时提醒（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。这是借用 iPhone 提醒的位置触发，提醒由手机发出，资料没有说明 Bot 能否据此被唤醒；Timeline 的做法是反过来，让位置事件唤醒 Bot。

## 企业部署：无法由管理员关闭更新

部署文档写明，安装包只有 macOS `.dmg`、Windows Setup `.exe` 和 Linux 的 `.deb`、`.rpm`、AppImage，没有 MSI 或 PKG；管理工具需要特定包格式时，把 `.dmg` 或 `.exe` 包进去（[部署文档]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-deployment" >}})）。更新策略如下：

- 管理员没有办法关闭应用更新。成员可以关闭自动更新，但仍会收到新版提示。
- 低于最低版本或超过最大期限的旧版会显示「Update required」，两项限制由 Cursor 远程设置，不对外公布。
- 托管计算机的镜像由 Cursor 维护。

docs.x.ai 的设置文档称，桌面自动更新默认开启，只在屏幕锁定、空闲至少 10 分钟且 Bot 不忙时安装（[设置与通知]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-settings-and-notifications" >}})）。2026-11-30 至 12-03 的更新日志（v1.4.0 至 v1.7.0）在桌面端多是平台细节（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）：v1.7.0 让 Windows 和 Linux 的快捷键提示显示 Ctrl、Alt、Shift；Linux 上装在 /opt 下、没有包管理器接管的安装不再被推送无法使用的更新，「设置」会写明「此平台不提供更新」，经 apt 或 dnf 更新的安装也不再被误判为旧版。Bot 从自己的电脑复制到用户电脑的大文件，慢速连接下不再两分钟后失败。

Teams 文档建议通过身份提供商把登录限制到受管设备，同时说明「这限制登录，不限制托管计算机本身」（[Teams 与 Enterprise]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-teams" >}})）。12-10 的「Bot 计算机」文档写明，Bot 的电脑不加入 MDM，默认也不运行设备信任代理，要求受管设备的登录规则会在它的浏览器里失败；推荐配置建议在身份提供方的规则里放行这个运行在 Linux 上的浏览器，或装 Okta Verify 与 FastPass（[docs：Bot 计算机]({{< relref "/docs/grok-bot/sources/official/2026-12-10-docs-bot-computers" >}})、[docs：推荐配置]({{< relref "/docs/grok-bot/sources/official/2026-12-04-docs-recommended-configuration" >}})）。

## Apple Health 与 Apple Watch（2026-12）

**iPhone 读 Apple Health（12-04）。** 据 9to5Mac，Apple Health 连接器随当日的 iPhone 应用更新上线，位于「连接应用」菜单的 iPhone 标签下，与已有的 Calendar、Home、Reminders 等集成并列；官方渠道只有 X 帖和移动端更新日志的 iPhone 1.30.0 条目（据该资料页收录说明）。应用内说明写 Bot 读取用户允许的心率、活动、睡眠等数据，「在你询问相关内容时读取，并将其发送给 Grok 来回答你。它绝不会更改你的 Health 数据。」（[接入 Apple Health]({{< relref "/docs/grok-bot/sources/media/2026-12-04-grok-bot-apple-health" >}})）the5krunner 列出的可读类型是步数、睡眠、心率与静息心率，不含 HRV、训练负荷和跑步功率，Bot 只在被要求时读取，所以只能事后回顾一次训练，不能像 Siri 的 Workout Buddy 那样在训练中指导（[Grok Bot 手表与健康数据]({{< relref "/docs/grok-bot/sources/community/2026-12-10-the5krunner-apple-watch-health" >}})）。连接器的数据去向见[连接器]({{< relref "/docs/grok-bot/analysis/connectors" >}})。

**Apple Watch（12-10）。** 据 9to5Mac，手表应用把与 Bot 的语音通话带到手腕上，有通话按钮、设置，对话中以文字显示 Bot 的回复，可在手表上静音或结束通话；更新同一个移动应用即可使用（[登陆 Apple Watch]({{< relref "/docs/grok-bot/sources/media/2026-12-10-grok-bot-apple-watch" >}})）。据该资料页收录说明引 iPhone in Canada，手表版要求 watchOS 26 以上，iPhone 1.31.0 同日上线。the5krunner 写手表应用从配对 iPhone 上的 Watch 应用安装，应用免费，但 Bot 需要付费套餐；作者自己没有确认手表应用暴露了多少功能，建议把手腕当作启动与批准任务的地方（[Grok Bot 手表与健康数据]({{< relref "/docs/grok-bot/sources/community/2026-12-10-the5krunner-apple-watch-health" >}})）。9to5Mac 把它列入 watchOS 上 Claude、Muse 之后的又一款 AI 应用（[登陆 Apple Watch]({{< relref "/docs/grok-bot/sources/media/2026-12-10-grok-bot-apple-watch" >}})）。

推断：手表和 Health 都没有改变工作在云端电脑上完成的结构。手表只是又一个语音入口；Health 则是第一类必须由用户的手机读取、再上传给 Bot 的数据，和 Bloomberg 提到的依赖 Mac 在线的邮件与日历整合一样，可用性取决于用户设备（[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})）。

## 车辆：CarPlay 与 Tesla

Not a Tesla App 在 2026-10-15 的报道中提到，上个月特斯拉在车辆中集成了 Grok Bot，但没有展开（[Not a Tesla App：被亚马逊屏蔽]({{< relref "/docs/grok-bot/sources/media/2026-10-15-notateslaapp-amazon-blocked" >}})）。更新日志 v0.79.2（2026-11-05）写明，打开或解锁 Tesla、或让别人驾驶它的命令「始终会请求你的批准」（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。

2026-11-30 的官方语音指南写道：「CarPlay 与 Tesla 把同样的机会带到车里」，用户可以在路上告诉 Bot 需要什么，到达后再接着做，并配有 CarPlay 上的 Bot 截图（[指南：给 Bot 声音]({{< relref "/docs/grok-bot/sources/official/2026-11-30-giving-grok-bot-a-voice" >}})）。语音指南的其他内容（通话、口述、会议）见[交互渠道]({{< relref "/docs/grok-bot/analysis/channels" >}})。

推断：语音指南说明车里至少有语音入口；更新日志的审批规则说明 Bot 还能向 Tesla 车辆发出开锁、借车类控制命令。两者是否是同一个集成、经车载系统还是 Tesla 账号连接器实现，资料没有说明。

2026-12 下旬两个入口都有了进展。9to5Mac 12-18 报道 iPhone 应用正式支持 CarPlay，也可在 Apple 的 HomeView 上使用；Muse 与 Claude Duet 在同一个月登陆 CarPlay（[9to5Mac：CarPlay]({{< relref "/docs/grok-bot/sources/media/2026-12-18-grok-bot-carplay" >}})）。英国选购指南写 Tesla 2026 Holiday Update（2026.44.25）让已有 Grok Bot 的车主可从驾驶座与 Bot 对话（[英国选购指南]({{< relref "/docs/industry/sources/community/2026-12-28-uk-buyers-guide" >}})，案头整理）。

## Mac 本地电脑控制（2026-12-31 起见于第三方核查）

此前 Bot 对用户电脑只能执行命令、处理文件和借用网络出口，看不到屏幕。GrokShelf 12-31 打开自有 Mac 上的 1.17.0 应用，在 Settings > Permissions 下看到「Control this computer」，应用的说明是「Grok Bot 在工作时会看到你的屏幕并移动你的鼠标和键盘。按 Stop 即可收回控制权。」（[GrokShelf：Mac 电脑控制]({{< relref "/docs/grok-bot/sources/community/2026-12-31-grokshelf-computer-use-mac" >}})）

| 方式 | 在哪里工作 | 能做什么 |
| --- | --- | --- |
| Bot 自己的计算机 | 云端 | 浏览、运行应用、生成文件；用户合上电脑仍继续 |
| Execution on this computer | 用户的电脑 | 运行命令、处理文件，看不到屏幕 |
| Control this computer（新） | 用户的 Mac | 看屏幕、点击、打字；Mac 须唤醒并打开 Grok Bot |

使用条件与授权（同上）：

- 仅有 1.17.0 不够，还要 xAI 为账号打开开关；macOS 会另外请求屏幕录制等权限，工作用 Mac 可能需要管理员批准。
- 授权从严到宽有四档：每次点击或按键前都问、本轮回复内有效、空闲两小时后失效、不再询问。按 Stop 立即收回。
- Windows 版有单独的开关，作者没有发现已经开通的迹象。

作者说明只核实了应用内的文字，没有做正式测试，不算评测。同文梳理的经过是：11 月初 Cursor 论坛的工作人员称该能力在 Grok Bot 中不可用，11 月下旬 TestingCatalog 发现了标为不可用的设置区块。风险见[安全]({{< relref "/docs/grok-bot/analysis/security" >}})。

推断：Grok Bot 此前的定位是把工作放在云端、不占用用户的机器。本地控制补上了没有网页版的桌面应用和只存在本机的文件，但要求用户的电脑在线，与云端持续运行、合上笔记本也不中断的主线相反，更像补充而不是替代。

## 资料缺口

- 眼镜、专用硬件：资料中没有任何说明。Apple Watch 应用除语音通话外能否审批、看任务进度，没有官方说明；Android 手表（Wear OS）没有对应资料。
- Apple Health 数据的保留期限、是否用于训练；手机离线时例程能否读取 Health；Android 是否有对应的健康数据连接器。
- 依赖 Mac 在线的邮件与日历整合具体指哪些应用（Bloomberg 只有一句）。
- Tesla 集成的官方说明与开放范围，以及 Bot 可执行的车辆命令清单；CarPlay 已于 12-18 开放，官方文档仍未见。
- Mac 本地电脑控制的官方文档、开放范围与独立实测；Windows 版何时开通。
- Windows 版的设置界面：11 月中旬的 1.1.0 实测找不到 Settings，官方文档没有说明各平台设置界面的差别。
- `user-phone`、`user-device` 的具体能力：Bot 能在手机上做什么，是否像其他产品一样读写短信、通知（这份工具分类已从推理钩子文档的现行版本中消失）。
- 手机端与桌面端功能差异的完整清单（11-28 版入门文档删去了「仍在桌面端」一句，现行限制不明）；Android 平板的支持情况（官方只写明 iOS 应用可在 iPad 上运行）。
- 用户电脑作为本地执行端的独立实测：权限范围、对 macOS 和 Windows 系统权限的要求。

## 主要资料

官方

- [官方发布]({{< relref "/docs/grok-bot/sources/official/2026-08-11-introducing-grok-bot" >}})：beta 发布时只支持桌面和 iOS。
- [部署文档]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-deployment" >}})：瘦客户端定位、安装包、更新策略
- [常见问题]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-faq" >}})：系统要求、语言、语音、流量路由
- [开始使用]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-get-started" >}})：手机端能做和不能做的事
- [设置]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-settings" >}})、[设置与通知]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-settings-and-notifications" >}})：出口路由、通知节奏、规则同步
- [更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})：本地计算机权限、离线处理、Tesla 审批
- [推理钩子]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-inference-hooks" >}})：用户电脑、手机与设备工具分类
- [群聊]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-group-chats" >}})、[连接应用]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-connect-apps" >}})、[共享 Bot]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-shared-bots" >}})、[套餐与计费]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-plans" >}})：手机端限制、用量共享
- [Teams 与 Enterprise]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-teams" >}})：受管设备登录限制
- [Grok Bot 入门 101]({{< relref "/docs/grok-bot/sources/official/2026-09-11-guide-grok-bot-101" >}})：手机与桌面共用一台计算机的使用体验

媒体

- [Not a Tesla App：被亚马逊屏蔽]({{< relref "/docs/grok-bot/sources/media/2026-10-15-notateslaapp-amazon-blocked" >}})：Tesla 车辆集成的一句记录

社区

- [鱼皮：大厂为什么都在卷]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})：多端同步的用户描述

**2026-11-28 增量**

- [文档：创建 Team Bot]({{< relref "/docs/grok-bot/sources/official/2026-11-13-xai-docs-create-a-team-bot" >}})：Team Bot 只在云端运行。
- [文档：主动出手]({{< relref "/docs/grok-bot/sources/official/2026-11-19-xai-docs-initiative" >}})：手机与桌面的通知开关。
- [Timeline：位置触发 Bot]({{< relref "/docs/grok-bot/sources/community/2026-11-21-timeline-grok-bot-symbiosis" >}})、[Timeline：按位置省额度]({{< relref "/docs/grok-bot/sources/community/2026-11-23-timeline-footsteps-quota" >}})：手机位置作为触发源。

**2026-12-04 增量**

- [指南：给 Bot 声音]({{< relref "/docs/grok-bot/sources/official/2026-11-30-giving-grok-bot-a-voice" >}})：CarPlay 与 Tesla 车内入口。
- [docs.x.ai：电脑与应用]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-computer-and-apps" >}})、[文档：私有网络]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-private-networks" >}})、[文档：Teams 与 Enterprise]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-teams" >}})：1Password 手机端限制、出口路由的三档控制。
- [更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})：v1.4.0 至 v1.7.0 的桌面平台细节；v1.1.0 iPhone 位置提醒、v1.3.0 设备列表。
- [实测：Grok Bot 指南]({{< relref "/docs/grok-bot/sources/community/2026-11-15-grok-bot-setup-running-bots-office" >}})：Windows 11 与 iPhone 真机安装实测。
- [AgentMsgr 深度评测]({{< relref "/docs/grok-bot/sources/community/2026-11-10-grok-bot-review-agentmsgr" >}})、[四款横评：谁值得付费]({{< relref "/docs/industry/sources/community/2026-12-02-dots-muse-duet-grok-bot-compared" >}})、[13 款助手对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}})：第三方对平台清单的不同写法。

**2026-12-13 增量**

- [接入 Apple Health]({{< relref "/docs/grok-bot/sources/media/2026-12-04-grok-bot-apple-health" >}})、[登陆 Apple Watch]({{< relref "/docs/grok-bot/sources/media/2026-12-10-grok-bot-apple-watch" >}})、[Grok Bot 手表与健康数据]({{< relref "/docs/grok-bot/sources/community/2026-12-10-the5krunner-apple-watch-health" >}})：Apple Health 连接器与 Apple Watch 应用。
- [Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})：依赖 Mac 在线的邮件与日历整合、Apple Home。
- [docs：审批与自动审查]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-approvals-and-auto-review" >}})：本地执行的现行规则与管理员封顶。
- [docs：Bot 计算机]({{< relref "/docs/grok-bot/sources/official/2026-12-10-docs-bot-computers" >}})、[docs：推荐配置]({{< relref "/docs/grok-bot/sources/official/2026-12-04-docs-recommended-configuration" >}})：Bot 电脑不是受管设备。
- [常见问题]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-faq" >}})：iPad 支持、语言数。
- [更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})：受管手机的登录策略。
- [Grok Bot 详解]({{< relref "/docs/grok-bot/sources/community/2026-08-20-grok-bot-explained-stacktree" >}})、[Grok Bot 与 Duet 配置]({{< relref "/docs/industry/sources/community/2026-12-11-crumpy-grok-bot-duet-setup" >}})：第三方对 Android 的过时说法。

**2027-01-01 增量**

- [GrokShelf：Mac 电脑控制]({{< relref "/docs/grok-bot/sources/community/2026-12-31-grokshelf-computer-use-mac" >}})：三种工作方式、授权四档与放量状态。
- [9to5Mac：CarPlay]({{< relref "/docs/grok-bot/sources/media/2026-12-18-grok-bot-carplay" >}})、[英国选购指南]({{< relref "/docs/industry/sources/community/2026-12-28-uk-buyers-guide" >}})：CarPlay 正式开放与 Tesla 车内使用。
