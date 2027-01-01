---
title: "OpenAI Dots：设备"
linkTitle: "设备"
weight: 60
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  dot 的执行主体在云端，手机和桌面是入口；桌面应用是连接本地电脑的唯一途径，11-28 起可连多台。iOS 有小组件、快捷指令、CarPlay 通话和 12-17 起的 Apple Watch 应用，iPhone 的提醒事项、通讯录、家庭、闹钟可作为插件接入；移动端改版给 dot 独立标签页；Android 的深度集成只在 APK 拆解中出现，Codex 终端入口只在代码提交中出现。没有专用硬件。
---

## 概要

- dot 的执行主体在云端，用户设备关机时云端工作可以继续；终端只是入口。
- 手机（iOS、Android 的 ChatGPT 应用）用于创建 dot、发请求、查看云端会话；2026-10-09 起才能在手机上创建 dot。11-19 起新的移动端界面给 dot 一个独立标签页，12-02 官方称推给全部 Plus、Pro、Business 用户，Engadget 12-05 写要在设置里手动打开新设计。
- 桌面应用（macOS、Windows）是唯一能把本地计算机连接给 dot 的地方。2026-11-28 收集的文档已从一次只能连一台改为可连多台、每个线程一次用一台；连接后本地文件、已登录的浏览器和 Codex 任务可供 dot 使用，但电脑要在线并打开 ChatGPT 应用。PC Watch 12 月初实测，从外出地点经手机可以让 dot 接着做 PC 上已开始的 Work 会话，PC 断网后则无法作业。
- 2026-12-17 起有 Apple Watch 应用：看 dot 消息、打字或听写回复、应用内通话，登录后可脱离手机经 Wi-Fi 或蜂窝连接；同日 iPhone 上的提醒事项、通讯录、家庭、闹钟可以接入 ChatGPT 和 dot。
- iOS 有小组件、快捷指令、操作按钮、通知回复和 CarPlay 通话等专属入口。Android 上，Android Authority 在 APK 中发现了锁屏唤起 dot、把 dot 设为默认助手的代码字符串，未发布、未证实。
- ChatGPT Wallet 的每笔付款要在受支持设备上用 Face ID 或 Touch ID 等生物识别批准，电脑合盖时可转到手机。
- 没有专用硬件。Wired 问及 Dots 与 OpenAI 传闻中硬件的关系，Altman 拒绝回答；PC Watch 对照提到 Meta 已在美国销售 299 美元的 Muse Charm。
- Codex CLI 的公开代码提交中出现了终端里的 Dot 对话（开发中、默认关闭），尚未宣布。

## 各终端的角色

| 终端 | 能做什么 | 资料 |
| --- | --- | --- |
| 手机（iOS、Android ChatGPT 应用） | 创建 dot（2026-10-09 起）、发消息和通话、管理插件和记忆、查看云端会话线程；云端计算机在移动端以受控方式打开 | [移动端创建 dot]({{< relref "/docs/dots/sources/official/2026-10-09-docs-whats-new-dots-mobile" >}})、[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}}) |
| iOS 专属 | 主屏小组件、快捷指令「打开你的 dot」（消息、听写、通话三种模式）、操作按钮；2026-11-04 起可从通知直接回复、从其他应用分享内容 | [文档：给你的 dot 发消息]({{< relref "/docs/dots/sources/official/2026-11-05-docs-message-your-dot" >}})、[11 月 2–6 日更新]({{< relref "/docs/dots/sources/official/2026-11-04-docs-whats-new-november-2-6" >}}) |
| 桌面应用（macOS、Windows） | 创建 dot、连接本地计算机、查看活动和已安排任务、管理委派任务 | [文档：连接计算机和应用]({{< relref "/docs/dots/sources/official/2026-11-05-docs-computers-and-apps" >}}) |
| 桌面浏览器 | 创建 dot、发消息、通话；不支持移动端网页 | [文档：认识 dots]({{< relref "/docs/dots/sources/official/2026-11-05-docs-meet-dots" >}})、[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}}) |
| 终端（Codex CLI，未宣布） | 公开提交中有 /dot 命令和 Dot 对话视图，藏在开发中的功能标志后 | [Dots 进 Codex CLI]({{< relref "/docs/dots/sources/media/2026-12-09-dots-support-codex-cli" >}}) |
| Apple Watch | 12-17 起：看 dot 消息、打字或听写、应用内通话、表盘快捷方式；要 watchOS 26 和有效的 dot，普通 ChatGPT 对话不可用 | [发布说明：Apple Watch]({{< relref "/docs/dots/sources/official/2026-12-17-relnotes-apple-watch" >}})、[Apple Watch 帮助]({{< relref "/docs/dots/sources/official/2026-12-17-help-apple-watch" >}}) |
| 车载（Apple CarPlay） | 给 dot 打电话 | [dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}}) |
| 眼镜、音箱 | 资料中没有任何支持的说法 | — |

用户可以在一台设备开始对话，在另一台设备继续与同一个 dot 交谈（[文档：认识 dots]({{< relref "/docs/dots/sources/official/2026-11-05-docs-meet-dots" >}})）。

## 云端为主，本地计算机可选

官方文档写明，dot「住在云端」，有自己的计算机和浏览器（[文档：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-docs-getting-started" >}})）；用户的电脑关机时它仍然可用，用户在自己电脑上登录某个网站，不会让 dot 也登录（[文档：连接计算机和应用]({{< relref "/docs/dots/sources/official/2026-11-05-docs-computers-and-apps" >}})）。云端环境的细节见[运行环境]({{< relref "/docs/dots/analysis/runtime" >}})。

连接自己的计算机是可选项，默认关闭，只能从桌面应用连接；连接后 dot 可以使用本地文件、已登录的浏览器上下文，启动和管理本地 Codex 任务，本地任务要求计算机在线并打开 ChatGPT 应用（[文档：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-docs-getting-started" >}})、[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})）。电脑数量的说法变过：11-05 收集的文档写一次只能连一台，2026-11-28 收集的版本改为可以在每台电脑的 ChatGPT 应用里重复连接，「每个线程一次使用一台电脑」（[文档：连接计算机和应用]({{< relref "/docs/dots/sources/official/2026-11-05-docs-computers-and-apps" >}})，变化见资料页收录说明）。对电脑的访问权在给同一个 dot 发消息的任何地方都有效，「包括从手机上」（[文档：连接计算机和应用]({{< relref "/docs/dots/sources/official/2026-11-05-docs-computers-and-apps" >}})），也就是说用户可以在手机上指挥 dot 操作家里或办公室的电脑；安全文档也写，成员可以从另一台设备经消息渠道发请求，dot 在已连接电脑可用时启动附带该电脑的新会话（[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})）。摄像头、麦克风与屏幕访问还取决于已连接的计算机，以及设备设置中授予 ChatGPT 应用的权限（[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})）。

企业侧要由管理员开启本地计算机访问（Enterprise 默认关闭），员工的桌面应用需要 26.929 或更高版本；本地执行遵循设备管理（MDM）和智能体安全策略（[文档：Work Cloud 与本地计算机访问]({{< relref "/docs/dots/sources/official/2026-11-05-docs-cloud-local-access" >}})）。

实测中的摩擦：Slide Factory 报告一台在线的 Mac 仍无法使用，原因是要先在该电脑的桌面应用里完成连接确认；文章还转引一个 GitHub issue，称在 Mac 上创建的任务从移动端看不到（[Slide Factory 第一天]({{< relref "/docs/dots/sources/community/2026-10-03-slidefactory-dots-first-day" >}})）。Datawhale 综述转引有用户反馈 Windows 本机的电脑操作还不可用（2026-10-18，[Datawhale 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})）；2026-11-04 官方称 Windows 上的本地任务、电脑与浏览器操作更可靠了，资料无法确认此前的问题是否已解决。Explore AI Together 12-03 的 Plus 实测中，作者的 Windows 电脑上一开始找不到允许访问的选项，原因是「应用版本落后，还没有这个设置」，更新后两台电脑都显示在线（[Plus 实测：设置与用量上限]({{< relref "/docs/dots/sources/community/2026-12-03-dots-plus-setup-first-jobs-limits" >}})）。

推断：设备分工体现的是云端干活、手机指挥、桌面授权。手机上没有本地执行能力；12-17 之前，资料中没有 dot 读取手机数据的说法，此后 iPhone 上的通讯录、提醒事项、家庭和闹钟可以经插件接入，其余个人设备上的数据仍要靠连接桌面电脑。

## 手机指挥、电脑执行：12 月的实测

12 月的几篇实测补上了从手机指挥电脑的具体体验：

- PC Watch 12 月 4–5 日实测，从外出地点经手机给 dot 派活时，dot 不需要给出作业名，就会找到 PC 上 ChatGPT 里已经开始的 Work 会话并接着做；PC 断网后 dots 回答「PC 离线，无法打开文件」，PC 重新联网后也没有自动执行，但会话保存在云端，离线时仍能询问会话内容（[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})）。
- 業務システム.com 作者在 Plus 上实测，做报价单途中从手机的 ChatGPT 应用追加条件，作者只说刚才那份报价，dot 就明白指的是 PC 上进行中的报价，PC 画面同步显示同一流程；作者没有把自己的电脑连给 dot，只用 dot 的云端电脑（[中小企业实测 dot]({{< relref "/docs/dots/sources/community/2026-12-12-dots-plus-small-business-test" >}})）。同一作者的四款同题实测认为，「如果事务工作以 PC 为中心，Dots 或 Gemini 更好用」，而「以手机应用为中心的 Muse，我觉得与业务不是一回事」（[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})）。
- note.com 用户 12 月 4–5 日在 Windows 11（Web 版与应用版）与 iPhone 上试用，同一条提醒在两端的推送到达情况不一致：第一次只有 iPhone 收到，第二次两端都没收到，第三次 Windows 应用最小化时两端都收到；作者说明无法据此判断原因（[Dots 新手实测与通知]({{< relref "/docs/dots/sources/community/2026-12-08-dots-plus-first-use-notifications" >}})）。通知的细节见[持续执行]({{< relref "/docs/dots/analysis/continuous-execution" >}})。
- Bloomberg 12-09 的一个月实测指出，Dots 有 iCloud Mail 和 Calendar 插件，设备不在线也能远程管理收件箱和日历，而 Muse 与 Grok 的同类整合要 Mac 开着；但 Muse 与 Grok 的 iPhone 应用能与 Apple Home 整合，「而 Dots 不能」（[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})）。后一点在 12-17 已改变，见下文 iPhone 插件一段。

推断：这些实测说明上述分工在 Plus 用户手里已经可用，但电脑一侧仍依赖桌面应用版本和在线状态，通知到达也因终端而异。

my2cents.ai 作者 12-16 在 macOS 27.2 上测了连接电脑的全过程：dot 资料的设备一栏里电脑默认无访问权限；允许后，macOS 询问桌面文件夹权限，聊天里再询问能否使用 Finder（总是允许、允许一次、允许你的 dot 访问此应用、拒绝）；选允许一次后约 42 秒，dot 写出了正确的三行摘要，还指出笔记里把星期六写成了星期五。写文件前没有询问，活动记录里也没有这项任务的条目（[英国 Plus 实测]({{< relref "/docs/dots/sources/community/2026-12-18-my2cents-hands-on" >}})）。软银工程师则把家里常开的 Mac mini 连给 dot，让它推进 Mac 上的 Codex、Claude Code 开发任务，并经 MCP 查看家人的共享日历（[三智能体 Slack 一个月]({{< relref "/docs/industry/sources/community/2026-12-23-softbank-three-agents-slack" >}})）。

## Apple Watch 与 iPhone 系统应用：12-17 起

| 项目 | 官方说法 | 资料 |
| --- | --- | --- |
| 手表登录 | 在 iPhone 上批准；之后手表可自行经 Wi-Fi 或蜂窝连接，手机不在身边也能发消息和通话 | [Apple Watch 帮助]({{< relref "/docs/dots/sources/official/2026-12-17-help-apple-watch" >}}) |
| 手表通知 | 镜像 iPhone 的通知，配对的 iPhone 要在线；iPhone 解锁时通知通常出现在手机上 | [Apple Watch 帮助]({{< relref "/docs/dots/sources/official/2026-12-17-help-apple-watch" >}}) |
| 手表限制 | Enterprise、Edu、Healthcare 和要求单点登录的工作区不可用；开启高级账号安全时不能登录 | [Apple Watch 帮助]({{< relref "/docs/dots/sources/official/2026-12-17-help-apple-watch" >}})、[发布说明：Apple Watch]({{< relref "/docs/dots/sources/official/2026-12-17-relnotes-apple-watch" >}}) |
| iPhone 插件 | Plus 与 Pro 可让 ChatGPT 或 dot 查联系人并建提醒、关客厅的灯、设闹钟；在 ChatGPT 里设的闹钟在闹钟插件设置中管理，「不会出现在时钟（Clock）应用中」 | [发布说明：iPhone 四插件]({{< relref "/docs/dots/sources/official/2026-12-17-relnotes-iphone-plugins" >}}) |

家庭插件补上了 Bloomberg 12-09 指出的 Apple Home 缺口。资料中还没有手表和 iPhone 插件的第三方实测，也没有说明 dot 在后台、手机锁定时能否调用这些插件。

## 没有专用硬件

官方资料没有 dot 专用硬件，只有企业预览中的「专职 dots」提到「IT 配置的硬件」（[推出 dots]({{< relref "/docs/dots/sources/official/2026-09-29-introducing-dots" >}})）。Wired 在发布时问 Altman，Dots 是否是 OpenAI 传闻中硬件的软件先导，Altman 拒绝回答（[Wired：个人智能体之战]({{< relref "/docs/industry/sources/media/2026-09-30-wired-battle-personal-agent" >}})）。官方文档中的「眼镜」只是 dot 卡通形象的外观配件（[文档：认识 dots]({{< relref "/docs/dots/sources/official/2026-11-05-docs-meet-dots" >}})）。PC Watch 12-11 的对照提到，Meta 已在美国销售 299 美元的专用终端「Muse Charm」，按键就能呼出 Muse（[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})）；资料中 Dots 没有同类设备。

## 移动端与 Android 的新线索

iOS 入口在 10-12 那周加入小组件、快捷指令和操作按钮（[What's new：iOS 小组件]({{< relref "/docs/dots/sources/official/2026-10-12-docs-whats-new-ios-widgets" >}})），12-02 官方又列出 CarPlay 通话（[dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}})）。11-19 起新的移动端界面让 dot 在底部有自己的标签页，首批不含 EEA、英国、瑞士、韩国（[发布说明：移动端新体验]({{< relref "/docs/dots/sources/official/2026-11-19-relnotes-new-mobile-experience" >}})），12-02 起推给全部 Plus、Pro、Business（[dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}})）。Engadget 12-05 写改版正向 Pro 与 Plus 更广泛发布，要在手机设置菜单顶部手动打开「New ChatGPT design」，Dot 在主导航栏有自己的标签页，常用功能可以固定到底部栏（[新版ChatGPT如何开启]({{< relref "/docs/dots/sources/media/2026-12-05-engadget-redesigned-chatgpt-app" >}})）。The Verge 引 OpenAI 员工称，免费用户何时获得新界面和 dots 没有时间表（[dots 降价 80 美元]({{< relref "/docs/dots/sources/media/2026-12-02-the-verge-dots-plus-80-dollars" >}})）；Engadget 也写 OpenAI 尚未说明免费用户何时能获得改版（[新版ChatGPT如何开启]({{< relref "/docs/dots/sources/media/2026-12-05-engadget-redesigned-chatgpt-app" >}})）。Plus 用户首次设置可以在桌面浏览器、桌面应用（Mac、Windows）或移动应用的 Dot 标签页完成，语音通话可经移动应用或 Apple CarPlay（[Plus 实测：设置与用量上限]({{< relref "/docs/dots/sources/community/2026-12-03-dots-plus-setup-first-jobs-limits" >}})）。

Android 的同类入口在官方资料中仍然没有。Android Authority 拆解 ChatGPT Android 1.2026.328 的 APK，发现 ChatGPT 可能获得读屏、打电话、读发短信、控制媒体的能力，dots 方面有 Dot card、`allowedWhileLocked`、`useDotAsAssistant` 等字符串，即锁屏时唤起、设为默认助手；文章自己说明没有证据表明这些功能会如何运作、何时上线（[安卓版 ChatGPT 新能力]({{< relref "/docs/dots/sources/media/2026-11-27-chatgpt-android-call-text-view-screen" >}})）。

付款批准也落在设备上：Wallet 的每笔购买要用受支持设备上的生物识别批准，电脑合上盖子时要打开或经链接、二维码转到手机；添加 Chase 卡要在 Chase 手机应用里批准（[帮助：ChatGPT Wallet]({{< relref "/docs/dots/sources/official/2026-11-13-help-chatgpt-wallet" >}})）。

第三方对照列出的终端是 iPhone、Android、Mac、Windows 应用和网页（[五款智能体并排对照]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}})、[四款横评：谁值得付费]({{< relref "/docs/industry/sources/community/2026-12-02-dots-muse-duet-grok-bot-compared" >}})），对照 Muse 有 Apple Watch（当时 dots 还没有手表应用），Grok Bot 有 Linux 和 Tesla 车载，Duet 只有手机和网页（[五款智能体并排对照]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}})）。

## 终端：Codex CLI 里的 Dot（代码迹象）

TestingCatalog 12-09 依据 OpenAI 公开仓库 openai/codex 的提交报道，Codex CLI 的终端界面加入了 Dot 对话，藏在开发中、默认关闭的功能标志 features.tui_dots 之后，以 ChatGPT 登录后可用 /dot 打开自己的主 Dot；文章认为 Codex CLI 会把终端加入 dot 的入口列表（[Dots 进 Codex CLI]({{< relref "/docs/dots/sources/media/2026-12-09-dots-support-codex-cli" >}})）。这是未宣布的代码迹象，渠道层面的细节见[交互渠道]({{< relref "/docs/dots/analysis/channels" >}})。

## 资料缺口

- Android 与 iOS 的功能差异；APK 中锁屏唤起、默认助手等功能是否上线。
- 桌面应用支持的系统版本，是否支持 Linux 桌面；可连接电脑的数量上限。
- 手机上接管（Take over）云端计算机的具体体验；摄像头、麦克风、屏幕访问的实际效果（官方只说明取决于已连接电脑和 ChatGPT 应用获得的设备权限）。
- 各终端推送通知的规则；资料中只有单个用户的不一致报告。
- Codex CLI 中的 Dot 是否会正式推出，终端里能做哪些操作。
- Apple Watch 与 iPhone 四个插件的实测；Android 与 Wear OS 有无对应计划；眼镜、音箱等终端以及硬件计划，资料中均无。
- 在用户电脑上做的任务为何没有出现在活动记录里（只有一例报告）。

## 主要资料

- 官方：[文档：连接计算机和应用]({{< relref "/docs/dots/sources/official/2026-11-05-docs-computers-and-apps" >}})（云端与本地分工）；[文档：给你的 dot 发消息]({{< relref "/docs/dots/sources/official/2026-11-05-docs-message-your-dot" >}})（iOS 入口）；[移动端创建 dot]({{< relref "/docs/dots/sources/official/2026-10-09-docs-whats-new-dots-mobile" >}})；[11 月 2–6 日更新]({{< relref "/docs/dots/sources/official/2026-11-04-docs-whats-new-november-2-6" >}})（Windows、iOS 改进）；[文档：Work Cloud 与本地计算机访问]({{< relref "/docs/dots/sources/official/2026-11-05-docs-cloud-local-access" >}})（企业版本要求）。
- 媒体：[Wired：个人智能体之战]({{< relref "/docs/industry/sources/media/2026-09-30-wired-battle-personal-agent" >}})（硬件问题）。
- 社区：[Slide Factory 第一天]({{< relref "/docs/dots/sources/community/2026-10-03-slidefactory-dots-first-day" >}})（本地连接的摩擦）；[Datawhale 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})（Windows 反馈转引）。
- 2026-12 补充：[What's new：iOS 小组件]({{< relref "/docs/dots/sources/official/2026-10-12-docs-whats-new-ios-widgets" >}})、[发布说明：移动端新体验]({{< relref "/docs/dots/sources/official/2026-11-19-relnotes-new-mobile-experience" >}})（iOS 入口与移动端标签页）；[安卓版 ChatGPT 新能力]({{< relref "/docs/dots/sources/media/2026-11-27-chatgpt-android-call-text-view-screen" >}})（Android APK 拆解）；[帮助：ChatGPT Wallet]({{< relref "/docs/dots/sources/official/2026-11-13-help-chatgpt-wallet" >}})（Wallet 的设备批准）。
- 2026-12-13 补充：[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})（经消息渠道调用电脑、设备权限）；[新版ChatGPT如何开启]({{< relref "/docs/dots/sources/media/2026-12-05-engadget-redesigned-chatgpt-app" >}})（移动端改版）；[Dots 进 Codex CLI]({{< relref "/docs/dots/sources/media/2026-12-09-dots-support-codex-cli" >}})（Codex CLI 迹象）；[Plus 实测：设置与用量上限]({{< relref "/docs/dots/sources/community/2026-12-03-dots-plus-setup-first-jobs-limits" >}})、[Dots 新手实测与通知]({{< relref "/docs/dots/sources/community/2026-12-08-dots-plus-first-use-notifications" >}})、[中小企业实测 dot]({{< relref "/docs/dots/sources/community/2026-12-12-dots-plus-small-business-test" >}})（Plus 用户的设置、通知与手机追加指令）；[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})（外出差遣 PC、Muse Charm 对照）；[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})（Apple Home 与 iCloud）；[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})（PC 为中心的推荐）。
- 2027-01-01 补充：[Apple Watch 帮助]({{< relref "/docs/dots/sources/official/2026-12-17-help-apple-watch" >}})、[发布说明：Apple Watch]({{< relref "/docs/dots/sources/official/2026-12-17-relnotes-apple-watch" >}})（Apple Watch）；[发布说明：iPhone 四插件]({{< relref "/docs/dots/sources/official/2026-12-17-relnotes-iphone-plugins" >}})（iPhone 提醒事项、通讯录、家庭、闹钟）；[英国 Plus 实测]({{< relref "/docs/dots/sources/community/2026-12-18-my2cents-hands-on" >}})（连接 Mac 的逐步实测）；[三智能体 Slack 一个月]({{< relref "/docs/industry/sources/community/2026-12-23-softbank-three-agents-slack" >}})（常开的 Mac mini）。
