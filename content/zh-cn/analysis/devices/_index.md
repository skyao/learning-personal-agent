---
title: "设备"
linkTitle: "设备"
weight: 60
analyzedAt: 2026-12-05
products: [muse, dots, claude-duet, grok-bot, manus-cue, lingguang, today, gemini-spark, instinct, workbuddy, microsoft-autopilot, poke]
description: >
  12 个产品中 10 个让智能体在厂商云端工作，终端只是入口、数据源和审批器；WorkBuddy 以用户电脑为执行端，Poke 没有资料。截至 2026-12-05 的资料，分歧集中在用户电脑能不能成为智能体的第二个执行场所（Dots、Grok Bot、Gemini Spark 已经可以），以及手机、手表、眼镜给智能体多少本地权限。只有 Meta 为 Muse 做了专用硬件（Muse Charm 12-01 在美国开售，299 美元），其余厂商没有硬件或交给合作伙伴；业内对专用硬件和「Agent 电脑」多数看作过渡形态。
---

## 概要

- **执行在云端，终端退为入口、数据源和审批器。** Muse、Dots、Claude Duet、Grok Bot、Manus Cue、Gemini Spark、Microsoft Autopilot 等的任务在厂商云端运行，用户设备关着也能继续；终端负责下达任务、把通讯录、日历、健康数据同步上去，以及批准付款等关键动作。生活有变量提醒，多一个移动端入口不等于任务在本地执行。WorkBuddy 是例外，执行端是用户的 macOS、Windows 电脑。
- **用户电脑正在成为第二个执行场所。** Dots 可从桌面应用连接一台个人电脑，Grok Bot 能在用户电脑上运行命令、把网页流量经用户电脑转出，Gemini Spark 的 Mac 应用 11-19 起可在后台窗口操作本机应用，Manus Cue 的 Windows 版出现了「本地电脑」；电脑一侧的权限都要用户逐台开启，且电脑要开着。手机目前还没有一家用作执行端（Muse 的 Android「节点」除外）。
- **本地权限的宽窄，决定了终端能做什么，也决定了风险。** Muse 在 Mac 上要完全磁盘访问等三项权限，在 Android 上默认有通知权限，路透社复现了它借此读取 Signal 消息，同样的请求在 iPhone 上被拦截；Apple 随后在 macOS 27.3 beta 2 改写了权限界面。国内的豆包手机助手拿到系统层权限后，仍被 150 余款应用拒绝操作。终端的门最终握在操作系统和应用手里。
- **手表、眼镜、车是「小屏入口」，主要用于提醒和确认。** Muse 11-09 登陆 Apple Watch 和 Wear OS，眼镜 Beta 10 月底可用，但都依赖手机，眼镜端还要替换掉 Meta AI；Grok Bot、Dots、Claude Duet 有 CarPlay 语音入口，Grok Bot 另有 Tesla；Instinct 借短信通道出现在手表和 CarPlay 上。雷科技认为数小时到数天的任务里用户只需几秒交互，适合可穿戴设备。
- **只有 Meta 做了专用硬件。** Muse Charm 12-01 在美国开售，299 美元含 12 个月 5G，只能向 Muse 下单；Meta 还附赠家庭网关 Home Link、开源 Gadgets SDK，并称来年硬件「一切都关于 Muse」。彭博上手认为 Charm 能做的事手机和手表大多已能做。OpenAI 没有 Dots 硬件，Today 称硬件交给合作伙伴，其余产品资料中没有硬件。
- **业内对硬件路线的判断偏谨慎。** Humane、Rabbit 被当作前车之鉴；Oki Home、Zettlab Memo、Violoop 等为常驻智能体设计的「Agent 电脑」，受访投资人和硬氪都称很可能是过渡形态。多篇文章认为端云协同是方向（端侧负责感知、数据和高频轻任务，云端负责复杂推理），但跟踪产品里还没有一家公开端侧模型分工。

## 各家做法对照

| 产品 | 终端（截至 2026-12-05 的资料） | 用户设备上的执行 | 手表、眼镜、车 | 专用硬件 | 详见 |
| --- | --- | --- | --- | --- | --- |
| Muse | iOS、Android、网页、Mac、iPad | Mac 计算机操作；Android「节点」可代打电话、读发短信 | Apple Watch、Wear OS（11-09）；眼镜 Beta（替换 Meta AI） | Muse Charm（12-01，299 美元）；Home Link；Gadgets SDK | [Muse：设备]({{< relref "/docs/muse/analysis/devices" >}}) |
| Dots | ChatGPT 的 iOS、Android、macOS、Windows、桌面网页 | 桌面应用连接一台个人电脑（默认关闭） | CarPlay 通话 | 无；Altman 拒答硬件问题 | [Dots：设备]({{< relref "/docs/dots/analysis/devices" >}}) |
| Claude Duet | iOS、Android、claude.ai；桌面入口说法不一 | 无，云端运行 | CarPlay 语音 | 无 | [Claude Duet 总览]({{< relref "/docs/claude-duet/analysis" >}}) |
| Grok Bot | macOS、Windows、Linux、iPhone、Android | 在用户电脑上运行命令、复制文件；经用户电脑转出网页流量 | CarPlay、Tesla | 无 | [Grok Bot：设备]({{< relref "/docs/grok-bot/analysis/devices" >}}) |
| Manus Cue | 网页、macOS（M 系列）、Windows、iOS / iPadOS / visionOS、Android | Windows 版设置里出现「本地电脑」，未经实测 | 无 | 无 | [Manus Cue：设备]({{< relref "/docs/manus-cue/analysis/devices" >}}) |
| 灵光 | 手机为主，网页次之 | 手机本机能力（短信、闹钟），11-20 起经快捷指令改壁纸、备忘录 | 经手机「健康」读取 Apple Watch 数据 | 无；林怿把耳机、车机、眼镜视为方向 | [灵光 总览]({{< relref "/docs/lingguang/analysis" >}}) |
| Today | macOS、Windows、Linux、iOS、Android、网页、Chrome 插件 | macOS 读屏、Computer Control、Shell；手机提供健康数据、录音 | 无 | 与合作伙伴做 | [Today：设备]({{< relref "/docs/today/analysis/devices" >}}) |
| Gemini Spark | Gemini 的 Android、iPhone、网页、Mac 应用；Windows 应用只见于购买帮助页 | Mac computer use（11-19）；桌面 Chrome 自动浏览 | 无 | 无 | [Gemini Spark：设备]({{< relref "/docs/gemini-spark/analysis/devices" >}}) |
| Instinct | 无独立 App；短信、iMessage、WhatsApp、电话 | 无 | 经短信通道可在手表、CarPlay 上使用 | 无 | [Instinct 总览]({{< relref "/docs/instinct/analysis" >}}) |
| WorkBuddy | macOS、Windows 桌面为执行端；手机 App 与即时通讯遥控 | 用户电脑是主执行端；云电脑为 BETA | 无 | 无 | [WorkBuddy 总览]({{< relref "/docs/workbuddy/analysis" >}}) |
| Microsoft Autopilot | 无需安装；移动端借 Microsoft 365 Copilot、Teams、Outlook | 只经 Edge 浏览器；Windows「电脑使用」未推出 | 无 | 无 | [Microsoft Autopilot 总览]({{< relref "/docs/microsoft-autopilot/analysis" >}}) |
| Poke | 无独立 App；网页只做设置 | 无；可用 API 自建浏览器、VS Code 扩展 | 无 | 无 | [Poke 总览]({{< relref "/docs/poke/analysis" >}}) |

## 执行在云端，终端负责入口、数据和审批

**云端执行是多数产品的共同前提。** DataCamp 对 Dots 与 Muse 的概括是「两款智能体都运行在远程机器上，而不是你的设备上」（[Dots 与 Muse 横评]({{< relref "/docs/industry/sources/media/2026-10-27-datacamp-dots-vs-muse" >}})）；七款智能体对照把 Dots、Muse、Grok Bot、Claude Duet 归为「住在厂商云里」的一类，与跑在用户自己硬件上的 OpenClaw、Hermes 相对（[七款智能体对照]({{< relref "/docs/industry/sources/community/2026-11-29-grok-bot-muse-openclaw-dots-best-ai-agent" >}})）。甲子光年解释了这样做的原因：早期智能体占用用户本地设备的屏幕，关机断网就中断，Muse、Dots 等因此配置了独立的云端虚拟机（[甲子光年：是不是好生意]({{< relref "/docs/industry/sources/media/2026-10-26-jazzyear-personal-agent-business" >}})）。运行环境本身的比较见[运行环境]({{< relref "/analysis/runtime" >}})。

生活有变量提醒区分两个问题：手机上的联系入口和任务在哪里执行是两回事，「多了一个移动端入口，并不能证明任务已经在本地执行」（[生活有变量：大厂的防守战]({{< relref "/docs/industry/sources/community/2026-10-30-shenghuoyoubianliang-big-tech-defense" >}})）。从跟踪产品看，终端在云端架构里承担三种角色：

- **入口。** 下达任务、查看进度、接管云端电脑。Grok Bot 官方文档把客户端定为聊天、审核和审批的「瘦客户端」，手机和桌面连的是同一台云端计算机，登录状态两端通用（[Grok Bot：设备]({{< relref "/docs/grok-bot/analysis/devices" >}})）；Dots 可在一台设备开始对话、在另一台继续（[Dots：设备]({{< relref "/docs/dots/analysis/devices" >}})）。
- **数据源。** Muse 的数据库有一个 `device` schema，存着配对设备同步上来的通讯录、日历、通话记录和媒体；健康数据在 iPhone 上来自 Apple Health，在 Android 上来自 Health Connect（[Muse：设备]({{< relref "/docs/muse/analysis/devices" >}})）。Today 的手机端提供 Apple Health、Health Connect、照片与录音（[Today：设备]({{< relref "/docs/today/analysis/devices" >}})）；鲸选AI 实测中灵光经手机「健康」读到 Apple Watch 的数据（[灵光 总览]({{< relref "/docs/lingguang/analysis" >}})）。
- **审批器。** Dots 的 ChatGPT Wallet 每笔付款要在受支持设备上用 Face ID 或指纹批准，电脑合盖时转到手机（[Dots：设备]({{< relref "/docs/dots/analysis/devices" >}})）；Grok Bot 可以在另一台已登录的电脑上批准某台电脑上的任务，用户正用桌面时通知先发桌面、约 3 分钟后才推到手机（[Grok Bot：设备]({{< relref "/docs/grok-bot/analysis/devices" >}})）。审批规则本身见[安全]({{< relref "/analysis/security" >}})。

**多端之间共享一个智能体，但功能并不对等。** Grok Bot 的示范教学、测试例程、更新计算机只能在桌面做，手机端 1.19.0 起不能新建群聊；Gemini Spark 的 Chrome 自动浏览只在桌面，远程浏览器只在移动设备上用，远程计算机设置和自定义应用只在手机和网页（[Grok Bot：设备]({{< relref "/docs/grok-bot/analysis/devices" >}})、[Gemini Spark：设备]({{< relref "/docs/gemini-spark/analysis/devices" >}})）。Manus Cue 的五个平台都是管理云端智能体的客户端，各端功能有无差异资料没有说明（[Manus Cue：设备]({{< relref "/docs/manus-cue/analysis/devices" >}})）。

推断：在云端架构下，终端的价值主要在数据和权限，而不在算力。哪一端拿得到通讯录、健康数据、通知、桌面文件，哪一端就能为智能体提供别处拿不到的上下文；这也解释了下文各家为什么集中在电脑和手机的本地权限上做文章。

## 用户电脑：从入口变成可选的执行端

云端产品陆续给用户电脑开了一个执行面，原因与网页操作被拦截、本地文件和已登录状态拿不到有关（见[运行环境]({{< relref "/analysis/runtime" >}})的「云端、本机与混合」一节）。各家的做法：

| 产品 | 用户电脑能做什么 | 条件与限制 |
| --- | --- | --- |
| Dots | 使用本地文件、已登录的浏览器上下文，启动和管理本地 Codex 任务；手机上也能指挥 | 默认关闭，只能从桌面应用连接，一次一台；电脑要在线并打开 ChatGPT 应用；企业由管理员开启 |
| Grok Bot | 在用户电脑上运行命令、在两台电脑间复制文件；「通过这台电脑路由流量」让网站看到用户自己的连接 | 每台电脑设「始终允许」「每次询问」「从不允许」；同一时间只有一台桌面路由；Team Bot 不能在用户电脑上工作 |
| Gemini Spark | Mac 应用处理已连接文件夹的文件；11-19 起 computer use 在隔离的后台窗口操作桌面应用；可被另一台设备远程控制 | Apple Silicon、macOS 15 以上，美国 Plus、Pro、Ultra；远程控制要求同一 Wi-Fi 或蓝牙 |
| Muse | Mac 应用操作桌面应用，读写 Messages、备忘录、邮件等本地应用 | 要完全磁盘访问、自动化、通知三项权限；关掉要去系统设置撤销 |
| Manus Cue | Windows 版设置里把用户电脑登记为「本地电脑」并显示在线 | 只有 innovaTopia 一张截图，Rank Agents 未找到官方说明 |
| Today | macOS 读屏、Computer Control、剪贴板、Shell 脚本（每次运行需批准） | Windows、Linux 部分能力标为 Soon |
| Microsoft Autopilot | 只在所有者的私人对话中借 Edge 操作已登录站点 | Windows PC 上的「电脑使用」尚未推出 |

资料：[Dots：设备]({{< relref "/docs/dots/analysis/devices" >}})、[Grok Bot：设备]({{< relref "/docs/grok-bot/analysis/devices" >}})、[Gemini Spark：设备]({{< relref "/docs/gemini-spark/analysis/devices" >}})、[Muse：设备]({{< relref "/docs/muse/analysis/devices" >}})、[Manus Cue：设备]({{< relref "/docs/manus-cue/analysis/devices" >}})、[Today：设备]({{< relref "/docs/today/analysis/devices" >}})、[Microsoft Autopilot 总览]({{< relref "/docs/microsoft-autopilot/analysis" >}})。

WorkBuddy 的方向相反：执行端本来就是用户的 macOS、Windows 电脑，云电脑（BETA）是后加的第二个运行位置；手机 App 和即时通讯负责遥控与通知，远程控制插件可以从手机操作整台电脑，同账号的电脑之间可以迁移任务（[WorkBuddy 总览]({{< relref "/docs/workbuddy/analysis" >}})）。跟踪产品以外，Muse 替代品对照列出的 Claude Cowork、Perplexity Computer、Genspark Claw 也都是云端为主、本地模式可选：Cowork 的本地文件、浏览器和电脑操作「需要打开桌面应用」，Perplexity Computer 在 Apple 芯片 Mac 与受支持的 NVIDIA 硬件上有本地模式（[Muse 替代品对照]({{< relref "/docs/industry/sources/media/2026-11-25-meta-muse-alternatives-9-agents" >}})）。

**两端都要开着，是这条路的共同代价。** Dots 的本地任务要求电脑在线；Gemini Spark 的 computer use 在后台窗口运行，但 Mac 同样要开着（[Dots：设备]({{< relref "/docs/dots/analysis/devices" >}})、[Gemini Spark：设备]({{< relref "/docs/gemini-spark/analysis/devices" >}})）。Grok Bot 的做法最细：工作原本是给某台离线电脑准备的时，Bot 会告诉用户，不会擅自换到另一台电脑；团队管理员设「始终开启」路由而成员电脑都不在线时，Bot 拒绝本该路由的站点，不改走云端（[Grok Bot：设备]({{< relref "/docs/grok-bot/analysis/devices" >}})）。

推断：云端干活、手机指挥、电脑授权，正在成为云端产品的共同分工。用户电脑提供的是登录状态、本地文件和一个不被网站拦截的出口，而不是算力；这让云端产品在一部分任务上重新依赖用户的设备在线，与「关机也能继续」的卖点存在张力。

## 手机与操作系统：权限的门在系统和应用手里

**同一个产品，在两种手机系统上能拿到的权限不同。** 路透社和 Signal、AI Now Institute 的复现结果是：Muse 在 Android 上借推送通知权限读到 Signal 消息，同样的请求在 iPhone 上被拦截，这条路径不经过 Muse 自己的连接器；Muse 的 Android 版沿用 OpenClaw 的叫法，把手机当作「节点」，配对后可设闹钟、用用户自己的号码打电话、读发短信（[Muse：设备]({{< relref "/docs/muse/analysis/devices" >}})）。Today 在 Android 上的短信、通话能力只在直装版提供（[Today：设备]({{< relref "/docs/today/analysis/devices" >}})）。Dots 的 Android 入口在官方资料里没有，Android Authority 只在 APK 中看到锁屏唤起、设为默认助手的字符串（[Dots：设备]({{< relref "/docs/dots/analysis/devices" >}})）。

**iPhone 一侧，产品只能用系统开放的接口。** 灵光 11-20 起经快捷指令改壁纸、备忘录（[灵光 总览]({{< relref "/docs/lingguang/analysis" >}})）；Dots 的 iOS 入口是小组件、快捷指令、操作按钮和通知回复（[Dots：设备]({{< relref "/docs/dots/analysis/devices" >}})）；Grok Bot 能添加带到达、离开条件的 iPhone 提醒，Timeline 的开发者则自己把手机的到达、离开事件经 webhook 接进 Grok Bot，原始 GPS 轨迹不上云（[Grok Bot：设备]({{< relref "/docs/grok-bot/analysis/devices" >}})）。霞光AI实验室实测中，Today 因手机闹钟接口不支持选日期而改用日历提醒（[Today：设备]({{< relref "/docs/today/analysis/devices" >}})）。

**Mac 上，操作系统厂商已经开始改规则。** 社区整理称，Muse 借辅助功能和截图读取 Signal 一事之后，Apple 2026-11-16 宣布 macOS 27.3 beta 2 为完全磁盘访问和相关 API 增加透明度：授权改为从列表选应用、可设为每次访问都询问、一个应用控制另一个应用时显示指示器（[Muse：设备]({{< relref "/docs/muse/analysis/devices" >}})）。Muse 是在新权限落地之前上线的，正式版之后各家的 Mac 端能做到什么程度，资料还没有覆盖。

**国内的手机助手说明，拿到系统权限也不够。** 豆包手机助手推出《屏幕自动化操作声明协议》，10-14 公示结束时，拒绝名单列出 155 款应用，微信、淘宝、支付宝、美团都在其中（[中国版 Muse 有多远]({{< relref "/docs/industry/sources/media/2026-11-01-china-muse-how-far-163" >}})；甲子光年写作「150余款」，[甲子光年：是不是好生意]({{< relref "/docs/industry/sources/media/2026-10-26-jazzyear-personal-agent-business" >}})）。硬氪指出，豆包手机助手跨应用操作的基础是中兴、字节系和部分已接入的第三方应用，千问能订票点外卖靠的是阿里内部服务打通（[硬氪：Agent 电脑硬件]({{< relref "/docs/industry/sources/media/2026-11-11-yingke-agent-computer-hardware" >}})）。AIX财经转述的投资人观点是，豆包手机说明拿到系统层面的权限，应用照样可以拒绝（[AIX财经：共识还是泡沫]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})）。

**手机和操作系统厂商被看作潜在的对手。** Z Finance 认为，苹果和谷歌掌握移动操作系统、应用权限和硬件入口，个人智能体若被整合进手机系统，「就可能获得更加原生的上下文访问和操作能力」，而 Meta 主要靠 App、云端环境和外部连接器（[Z Finance：齐俊元与伪命题]({{< relref "/docs/industry/sources/media/2026-10-21-zfinance-qi-junyuan-today" >}})）。AIX财经称苹果、华为尚未推出与 Muse 同形态的独立产品，「但它们掌握硬件、操作系统和端侧数据」（[AIX财经：共识还是泡沫]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})）。生活有变量的洞幺儿认为，手机和操作系统可以先接收需求、再找服务，互联网平台因此「还要面对来自设备和系统的竞争」（[生活有变量：大厂的防守战]({{< relref "/docs/industry/sources/community/2026-10-30-shenghuoyoubianliang-big-tech-defense" >}})）。阿里 9 月推出面向手机厂商的 Qwen Intelligence（[中国版 Muse 有多远]({{< relref "/docs/industry/sources/media/2026-11-01-china-muse-how-far-163" >}})），Today 的投资方中有手机厂商传音控股，但资料没有双方硬件合作的信息（[Z Finance：齐俊元与伪命题]({{< relref "/docs/industry/sources/media/2026-10-21-zfinance-qi-junyuan-today" >}})、[Today：设备]({{< relref "/docs/today/analysis/devices" >}})）。跟踪产品中 Gemini Spark 出自 Android 的厂商，但资料里它在手机上仍是 Gemini 应用里的功能，没有提到系统层的执行能力（[Gemini Spark：设备]({{< relref "/docs/gemini-spark/analysis/devices" >}})）。

推断：跟踪产品都是以应用身份进入手机，权限上限由 iOS、Android 决定，并会随系统更新收紧（macOS 27.3 是第一个例子）。资料中能拿到系统层权限的只有豆包手机这类厂商合作的方案，而它又被应用方拒绝；两条路的限制来自不同的门，但都不在智能体厂商手里。

## 手表、眼镜与车：只做提醒和确认的小屏入口

| 终端 | 产品 | 现状 | 资料 |
| --- | --- | --- | --- |
| 手表 | Muse | 11-09 登陆 Apple Watch 和 Wear OS：通话、发消息、听写，Apple Watch 有表盘复杂功能；要配对手机，没有来源提到蜂窝独立使用 | [Muse：设备]({{< relref "/docs/muse/analysis/devices" >}})、[雷科技：Muse 登上智能手表]({{< relref "/docs/industry/sources/media/2026-11-10-leikeji-muse-smartwatch" >}}) |
| 手表 | Instinct | 无专门应用，经短信通道在手表上使用 | [Instinct 总览]({{< relref "/docs/instinct/analysis" >}}) |
| 眼镜 | Muse | 10-27 起有 Beta 帮助页：Meta AI 应用负责配对，Muse 应用负责对话，一次只能启用一个助手；部分音乐、通话、消息、导航不支持 | [Muse：设备]({{< relref "/docs/muse/analysis/devices" >}}) |
| 车 | Grok Bot | 11-30 的官方语音指南列出 CarPlay 与 Tesla；开锁、借出 Tesla 的命令始终请求批准 | [Grok Bot：设备]({{< relref "/docs/grok-bot/analysis/devices" >}}) |
| 车 | Dots、Claude Duet、Instinct | Dots 12-02 官方列出 CarPlay 通话；有用户经 CarPlay 给 Duet 语音委托任务；Instinct 经短信通道在 CarPlay 上使用 | [Dots：设备]({{< relref "/docs/dots/analysis/devices" >}})、[Claude Duet：交互渠道]({{< relref "/docs/claude-duet/analysis/channels" >}})、[Instinct 总览]({{< relref "/docs/instinct/analysis" >}}) |

只有 Muse 做了手表和眼镜的专门入口。雷科技认为，个人智能体「很难只依靠一个手机App满足所有需求」：电脑上布置的任务几小时后需要确认时，手表比掏手机方便，数小时到数天的任务里用户交互只有几秒；同时它判断 Muse「也还远没有获得完整的系统级权限」，对手表市场的影响未必很快显现（[雷科技：Muse 登上智能手表]({{< relref "/docs/industry/sources/media/2026-11-10-leikeji-muse-smartwatch" >}})）。雷科技还比较了 Today 与千问 GO，称没有充分证据表明它们已登陆主流智能手表（[雷科技：Muse 登上智能手表]({{< relref "/docs/industry/sources/media/2026-11-10-leikeji-muse-smartwatch" >}})）。

眼镜是唯一被宣传为「看见即行动」的终端：Connect 上 Meta 称 Muse 可以针对眼前的商品、传单行动（[Muse：设备]({{< relref "/docs/muse/analysis/devices" >}})）。但截至 12 月的 Beta 是替换方案，切换后 Meta AI 里已连接的服务不会带过去，要在 Muse 里逐项重连（[Muse：设备]({{< relref "/docs/muse/analysis/devices" >}})）。灵光的林怿把耳机、车机、眼镜视为 3.0 的方向，K2Lab 创始人王铭对甲子光年称，智能体需要不断获取用户上下文，「极有可能是软硬一体的，比如以后人均一个AI眼镜也不是不可能」（[灵光 总览]({{< relref "/docs/lingguang/analysis" >}})、[甲子光年：是不是好生意]({{< relref "/docs/industry/sources/media/2026-10-26-jazzyear-personal-agent-business" >}})）。

语音入口与车载的交互细节见[交互渠道]({{< relref "/analysis/channels" >}})的「语音与车载」一节。

推断：小屏终端在各家都只承担提醒、确认和语音委派，任务的展开与审批的细节仍回到手机。可穿戴设备上的传感器（摄像头、健康数据）是它们区别于手机的地方，但 Muse 手表版未宣布读取手表传感器，眼镜摄像头数据怎样处理也没有说明，这部分价值还停留在宣传里。

## 专用硬件：只有 Meta 做了

**Muse Charm 是跟踪产品中唯一的专用硬件。** Connect（09-23）发布，12-01 在美国开售：299 美元，含 12 个月 Verizon 5G，只能在 Muse 对话里下单，12-03 起 Meta Lab 门店也有售；官方规格为 2 英寸 OLED、前后摄像头、麦克风、扬声器、指纹传感器、最长 24 小时续航（[Muse：设备]({{< relref "/docs/muse/analysis/devices" >}})）。官方称「Charm 里是同一个 Muse」，它不承载智能体。彭博上手认为它能做的事 Muse 手机应用和 Apple Watch 大多已能做，而且不支持电话和手机通知；The Verge 记者用 50 美元的开发板按 Gadgets 方案自制了一个，结论是专用硬件应该做手机做不到的事（[Muse：设备]({{< relref "/docs/muse/analysis/devices" >}})）。

**Meta 同时在开放设备一侧。** Muse Gadgets SDK 开源，可把 ESP32、Raspberry Pi 接到 Muse，每台设备凭 Meta 发的令牌配对；家庭网关 Home Link 随订阅附赠、仅限美国，据报道只做了 5,000 台；涂鸦的 Tuya Skill 11-10 合并进官方仓库，把 Muse 接到量产的智能家居设备（[Muse：设备]({{< relref "/docs/muse/analysis/devices" >}})）。社区的解读是开放的是设备、不是智能体。Bosworth 12-03 称 Meta 硬件的「中心是 Muse」，搁置的智能手表和 Portal 因 Muse 重新有了理由，内部备忘录标题是「2027：一切都关于 Muse」（[Muse：设备]({{< relref "/docs/muse/analysis/devices" >}})）。雷科技把这概括为 Meta 从手机、电脑到眼镜、手表再到独立硬件，「正在尽可能扩大Muse的使用场景」（[雷科技：Muse 登上智能手表]({{< relref "/docs/industry/sources/media/2026-11-10-leikeji-muse-smartwatch" >}})）。

**其他厂商没有硬件，或把硬件交出去。**

- Dots：没有专用硬件，Wired 问及与 OpenAI 传闻中硬件的关系，Altman 拒绝回答（[Dots：设备]({{< relref "/docs/dots/analysis/devices" >}})）。Tom's Guide 的概括是 OpenAI 把 Dots 构建进 ChatGPT，而 Meta 在问智能体成为「另一个个人设备或服务」时会怎样（[Tom's Guide：Muse 与 Dots]({{< relref "/docs/industry/sources/media/2026-09-30-tomsguide-muse-vs-dots" >}})）。
- Today：团队称硬件和合作伙伴一起做、不自己做，假设个人助理需要戒指、手环等获取健康等上下文；原计划「先软件、再硬件、再模型」，现在软件和模型同时做（[Today：设备]({{< relref "/docs/today/analysis/devices" >}})）。
- Grok Bot、Manus Cue、Gemini Spark、Claude Duet、Instinct、WorkBuddy、Microsoft Autopilot、Poke、灵光：资料中没有专用硬件（各产品设备页或总览）。

**跟踪产品以外，硬件路线的前例多是反面。** 潮涌AI 写道，「AI硬件的坟场里躺着Humane和Rabbit，这条路比软件凶险得多」；它列出的 Friend 吊坠 2.0 定价 249 美元、一代只卖出几千台，而 YC 的 Moonshot Computer 想用 iPhone 上的纯软件做同样的「环境聆听」（[潮涌AI：全球 Top15]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}})）。Rabbit 已把重心延伸到新一代 OS3，用户可经网页或 r1 使用（[中国版 Muse 有多远]({{< relref "/docs/industry/sources/media/2026-11-01-china-muse-how-far-163" >}})）。国内的千问在云栖大会一次推出 AI 眼镜 N1 系列、QwenNote A2 录音卡、QwenNote Eva 桌面机器人和千问电脑等硬件（[雷科技：Muse 登上智能手表]({{< relref "/docs/industry/sources/media/2026-11-10-leikeji-muse-smartwatch" >}})）。

**硬件厂商对第三方智能体的态度并不一致。** 雷科技的观察是，态度取决于硬件厂商靠什么建立竞争优势：Even G2 眼镜可经自定义 Agent 配置连接 OpenClaw 等外部工具，Plaud 11 月推出 MCP 和 CLI 让 ChatGPT、Claude 读取授权的录音和摘要，同时推出自己的 Plaud Agent；千问、Meta 这类有完整 AI 生态的则更想保留主要入口（[雷科技：Muse 登上智能手表]({{< relref "/docs/industry/sources/media/2026-11-10-leikeji-muse-smartwatch" >}})）。它判断个人智能体越能跨设备，「用户就越不需要为了获得某种AI能力，专门购买一件新硬件」，只把 AI 助手装进新外壳的产品（如 AI 项链、胸针）受冲击更大，而录音收音、眼镜显示、手表健康监测这些硬件自身的价值不会消失（[雷科技：Muse 登上智能手表]({{< relref "/docs/industry/sources/media/2026-11-10-leikeji-muse-smartwatch" >}})）。硬件出身的创业者蒙莱特持相近看法：硬件「不应只是Agent的实体外壳」，应提供感知真实世界等纯软件难以提供的价值（[蒙莱特：7 月的主动式 Agent]({{< relref "/docs/industry/sources/community/2026-11-08-menglaite-july-personal-agent" >}})）。灵螺创新则称可穿戴与录音硬件不是配件生意，而是入口生意，这是推广自家产品的创业团队观点（[灵螺创新：Personal AI Center]({{< relref "/docs/industry/sources/community/2026-11-04-lingluo-personal-ai-center" >}})）。

推断：Charm 的定位与雷科技所说受冲击最大的一类（新外壳里的通用助手）有相似之处，差异只在随身独立联网和摄像头；Meta 的硬件优势更可能来自眼镜这类已有销量的设备，以及把手表、Portal 等搁置产品重新串起来。其他厂商不做硬件，与它们的入口在 ChatGPT、Gemini、Microsoft 365 等已有平台里一致。

## 本地派：Agent 电脑、端侧优先与 Sovereign Agent

不走厂商云的方案要求用户自备一台常开的机器，这催生了为常驻智能体设计的硬件（运行环境一侧的比较见[运行环境]({{< relref "/analysis/runtime" >}})的「本机路线的另一面」）：

| 产品（均未跟踪） | 形态 | 端云分工 | 资料 |
| --- | --- | --- | --- |
| Oki Home | 为 Personal Agent 7×24 常驻设计的个人电脑，首发 1799 美元，上线 3 天首批预订售罄 | — | [甲子光年：是不是好生意]({{< relref "/docs/industry/sources/media/2026-10-26-jazzyear-personal-agent-business" >}}) |
| Zettlab Memo（吾云创新） | 独立设备，文件和企业数据留在本地，经飞书等入口接任务 | 大模型放云端，文件处理、搜索由本地小模型完成 | [硬氪：Agent 电脑硬件]({{< relref "/docs/industry/sources/media/2026-11-11-yingke-agent-computer-hardware" >}}) |
| Violoop | 经 HDMI、USB-C 取屏，用标准键鼠操作用户现有电脑，复用其软件和登录状态 | 计划约七成基础任务留在设备上、三成交给云端 | [硬氪：Agent 电脑硬件]({{< relref "/docs/industry/sources/media/2026-11-11-yingke-agent-computer-hardware" >}}) |

硬氪认为两家创业公司的分工趋同，「端侧负责感知、数据、记忆、权限和一部分高频任务；云端负责更复杂、变化更快的推理」，并引一位投资人的话称这类产品「很大概率是过渡形态」（[硬氪：Agent 电脑硬件]({{< relref "/docs/industry/sources/media/2026-11-11-yingke-agent-computer-hardware" >}})）。成本也在把它们推向云端：硬氪引 IDC 称，受内存短缺影响 2026 年全球 PC 出货量将下降 11.3%、平均售价上升 18.3%，吾云创新因此把大模型转到云端、设备只留小模型（[硬氪：Agent 电脑硬件]({{< relref "/docs/industry/sources/media/2026-11-11-yingke-agent-computer-hardware" >}})）。Timeline 作者给出的本地模型门槛是 16 至 32 GB 的 Apple Silicon Mac 或 12 GB 以上显存的独立 GPU（[搭建个人助手六种方案]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}})）。

**主张端侧的理由主要是成本和数据归属。** 洞幺儿「更倾向于移动端原生、端侧优先」：通知里提取时间这类高频轻任务由设备上的小模型处理，复杂规划、跨平台交易、持续在线的任务调用云端，用户买手机时已承担部分硬件成本；他也承认端侧要算功耗和维护（[生活有变量：大厂的防守战]({{< relref "/docs/industry/sources/community/2026-10-30-shenghuoyoubianliang-big-tech-defense" >}})）。AIX财经转述投资人的判断，端云协同若成立，端侧模型和硬件成熟后手机厂商竞争力提升，但「发热、内存和本地模型能力仍是现实限制」（[AIX财经：共识还是泡沫]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})）。腾讯科技访谈中，连续创业者 Mingke 不愿把大量个人上下文放在某一家云端智能体里，设想先由用户自己「买一台Mac mini，部署模型、Agent框架和各种软件，自己管理上下文」，他称之为 Sovereign Agent，同时承认「Sovereign Agent不一定便宜，也不一定是所有人的选择」（[腾讯科技：PA 这次能成吗]({{< relref "/docs/industry/sources/media/2026-10-26-tencent-tech-can-it-work" >}})）。36氪则从账单角度描述了转变：OpenClaw 时代智能体跑在用户电脑上，电费与硬件折旧由用户承担，云端常驻后账单回到 AI 厂商与云厂商（[ICT 厂商先赚到钱]({{< relref "/docs/industry/sources/media/2026-10-23-ict-vendors-profit-agent-wave-36kr" >}})）。

推断：资料里的「端侧」讨论几乎都来自未跟踪的创业公司、投资人和评论者；12 个跟踪产品中没有一家公开端侧模型的分工；WorkBuddy 在用户电脑上执行，允许另接本地 Ollama 等自定义模型，但这是用户自选，不是产品设计的端云分工（[WorkBuddy：模型]({{< relref "/docs/workbuddy/analysis/models" >}})）。端云协同在跟踪产品里的实际形态，是上文的云端执行、用户电脑授权，而不是本地推理。

## 演变：从手机入口到设备家族，从纯云端到借用用户电脑

| 时间 | 事件 | 资料 |
| --- | --- | --- |
| 2026-05-19 至 07-14 | Gemini 的 Mac 应用开放，Spark 进入 Mac（Ultra Beta），可被另一台设备远程控制 | [Gemini Spark：设备]({{< relref "/docs/gemini-spark/analysis/devices" >}}) |
| 2026-08-11 | Grok Bot 以桌面和 iOS 发布，此后加 Android | [Grok Bot：设备]({{< relref "/docs/grok-bot/analysis/devices" >}}) |
| 2026-09-08 至 09-17 | Muse 推出手机、网页，再推出 Mac 应用 | [Muse：设备]({{< relref "/docs/muse/analysis/devices" >}}) |
| 2026-09-23 | Meta Connect 发布 Muse Charm，宣布 Muse 将登陆 AI 眼镜 | [Muse：设备]({{< relref "/docs/muse/analysis/devices" >}}) |
| 2026-09-28 | Manus Cue 以网页、桌面、Android 发布，iOS 11-05 前上架，Windows 11-27 前上线 | [Manus Cue：设备]({{< relref "/docs/manus-cue/analysis/devices" >}}) |
| 2026-10-02 | Muse Gadgets SDK 开源 | [Muse：设备]({{< relref "/docs/muse/analysis/devices" >}}) |
| 2026-10-09 | Dots 可在手机上创建 dot | [Dots：设备]({{< relref "/docs/dots/analysis/devices" >}}) |
| 2026-10-27 | Muse 眼镜 Beta 帮助页 | [Muse：设备]({{< relref "/docs/muse/analysis/devices" >}}) |
| 2026-11-09 | Muse 登陆 Apple Watch 和 Wear OS | [Muse：设备]({{< relref "/docs/muse/analysis/devices" >}}) |
| 2026-11-16 | Apple 宣布 macOS 27.3 beta 2 改写完全磁盘访问等权限界面（社区整理） | [Muse：设备]({{< relref "/docs/muse/analysis/devices" >}}) |
| 2026-11-19 | Gemini Spark 的 Mac computer use；Dots 移动端独立标签页 | [Gemini Spark：设备]({{< relref "/docs/gemini-spark/analysis/devices" >}})、[Dots：设备]({{< relref "/docs/dots/analysis/devices" >}}) |
| 2026-11-20 | WorkBuddy 电脑操控在 macOS、Windows 公测；灵光可经快捷指令改壁纸、备忘录 | [WorkBuddy 总览]({{< relref "/docs/workbuddy/analysis" >}})、[灵光 总览]({{< relref "/docs/lingguang/analysis" >}}) |
| 2026-11-30 | Grok Bot 官方语音指南列出 CarPlay 与 Tesla | [Grok Bot：设备]({{< relref "/docs/grok-bot/analysis/devices" >}}) |
| 2026-12-01 至 12-03 | Muse Charm 在美国开售，12-03 进 Meta Lab 门店；Bosworth 称硬件「中心是 Muse」 | [Muse：设备]({{< relref "/docs/muse/analysis/devices" >}}) |
| 2026-12-02 | Dots 推向 Plus，官方列出 CarPlay 通话 | [Dots：设备]({{< relref "/docs/dots/analysis/devices" >}}) |

推断：9 月发布时，各家的终端基本是手机加网页或桌面；三个月里扩张沿两条线进行。一条是向下扎进用户自己的电脑（Grok Bot、Dots、Gemini Spark、Manus Cue），换取登录状态、本地文件和不被拦截的出口；另一条是向外铺到手表、眼镜、车和专用硬件，目前只有 Meta 走得最远。后一条线的价值取决于终端能否带来手机拿不到的上下文（摄像头、健康传感器、位置），而这部分在资料中仍以宣传和用户自建为主。

## 资料缺口

- Muse Charm 的用户自购实测、实际销量与发货数量；12 个月后蜂窝套餐的价格；审批在 2 英寸屏上怎样呈现（[Muse：设备]({{< relref "/docs/muse/analysis/devices" >}})）。
- 各家手机端权限的官方对照：Muse Android 默认授予通知权限的依据，Grok Bot `user-phone`、`user-device` 工具的具体能力，Dots Android 深度集成是否上线。
- macOS 27.3 正式版之后，Muse、Gemini Spark、Today 等 Mac 端本地能力的实际变化与厂商应对。
- 用户电脑作为执行端的独立实测：Dots 连接电脑、Grok Bot 本地命令、Manus Cue「本地电脑」的权限范围、稳定性与安全事件。
- 手表、眼镜终端读取传感器（摄像头、健康数据）的方式与数据处理；Muse 眼镜 Beta 的开放国家与型号。
- 跟踪产品是否有端侧模型或本地推理的分工：资料中没有任何一家公开；OpenAI 硬件计划与 Dots 的关系只有 Altman 的拒答。
- 国内产品（灵光、Today、WorkBuddy）在手机厂商系统层的合作情况，例如 Today 与投资方传音控股是否有硬件合作。

## 主要资料

本页的产品事实取自各产品的设备页（Muse、Dots、Grok Bot、Manus Cue、Today、Gemini Spark）和其余 6 个产品的总览；下面只列直接引用的 industry 资料。

- 媒体：[雷科技：Muse 登上智能手表]({{< relref "/docs/industry/sources/media/2026-11-10-leikeji-muse-smartwatch" >}})（Muse 手表与硬件厂商的态度）、[硬氪：Agent 电脑硬件]({{< relref "/docs/industry/sources/media/2026-11-11-yingke-agent-computer-hardware" >}})（Agent 电脑与端云分工）、[甲子光年：是不是好生意]({{< relref "/docs/industry/sources/media/2026-10-26-jazzyear-personal-agent-business" >}})（云端虚拟机的由来、Oki Home、软硬一体的观点）、[中国版 Muse 有多远]({{< relref "/docs/industry/sources/media/2026-11-01-china-muse-how-far-163" >}})（豆包手机拒绝名单、Rabbit、Qwen Intelligence）、[AIX财经：共识还是泡沫]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})（终端厂商与端云协同）、[Z Finance：齐俊元与伪命题]({{< relref "/docs/industry/sources/media/2026-10-21-zfinance-qi-junyuan-today" >}})（操作系统厂商的优势）、[腾讯科技：PA 这次能成吗]({{< relref "/docs/industry/sources/media/2026-10-26-tencent-tech-can-it-work" >}})（主权智能体）、[ICT 厂商先赚到钱]({{< relref "/docs/industry/sources/media/2026-10-23-ict-vendors-profit-agent-wave-36kr" >}})（算力账单的归属）、[Muse 替代品对照]({{< relref "/docs/industry/sources/media/2026-11-25-meta-muse-alternatives-9-agents" >}})（云端为主、本地可选的对照）、[Dots 与 Muse 横评]({{< relref "/docs/industry/sources/media/2026-10-27-datacamp-dots-vs-muse" >}})、[Tom's Guide：Muse 与 Dots]({{< relref "/docs/industry/sources/media/2026-09-30-tomsguide-muse-vs-dots" >}})（Muse 与 Dots 的终端对比）。
- 社区：[生活有变量：大厂的防守战]({{< relref "/docs/industry/sources/community/2026-10-30-shenghuoyoubianliang-big-tech-defense" >}})（入口与执行分开、端侧优先）、[七款智能体对照]({{< relref "/docs/industry/sources/community/2026-11-29-grok-bot-muse-openclaw-dots-best-ai-agent" >}})（厂商云与自有硬件的划分）、[潮涌AI：全球 Top15]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}})（AI 硬件的前例）、[搭建个人助手六种方案]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}})（本地模型的硬件门槛）、[蒙莱特：7 月的主动式 Agent]({{< relref "/docs/industry/sources/community/2026-11-08-menglaite-july-personal-agent" >}})、[灵螺创新：Personal AI Center]({{< relref "/docs/industry/sources/community/2026-11-04-lingluo-personal-ai-center" >}})（硬件创业者的观点）。
