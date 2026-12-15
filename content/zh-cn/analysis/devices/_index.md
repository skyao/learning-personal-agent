---
title: "设备"
linkTitle: "设备"
weight: 60
analyzedAt: 2026-12-15
products: [muse, dots, claude-duet, grok-bot, manus-cue, lingguang, today, gemini-spark, instinct, workbuddy, microsoft-autopilot, poke]
description: >
  12 个产品中 10 个让智能体在厂商云端工作，终端只是入口、数据源和审批器；WorkBuddy 以用户电脑为执行端，Poke 没有资料。截至 2026-12-14 收集的资料，用户电脑已是云端产品的常见第二执行场所（Dots 11-28 起可连多台，Grok Bot、Gemini Spark 之外，Claude Duet 12-10 起经 Mac 应用加入），手机一侧的权限仍由操作系统和应用把门。12 月小屏入口继续增加：Grok Bot 上了 Apple Watch，Muse 进了 CarPlay 和 HomeView，WorkBuddy 进了 Flyme AIOS 手机系统和雷鸟 iO 眼镜。只有 Meta 为 Muse 做了专用硬件（Muse Charm，299 美元，仅美国），12 月的评测普遍认为它做不到手机做不到的事；业内对硬件的兴趣转向戒指、录音卡、家用盒子这类采集上下文或在本地保存数据的设备。
---

## 概要

- **执行在云端，终端退为入口、数据源和审批器。** Muse、Dots、Claude Duet、Grok Bot、Manus Cue、Gemini Spark、Microsoft Autopilot 等的任务在厂商云端运行，用户设备关着也能继续；终端负责下达任务、把通讯录、日历、健康数据同步上去，以及批准付款等关键动作。生活有变量提醒，多一个移动端入口不等于任务在本地执行。WorkBuddy 是例外，执行端是用户的电脑。
- **用户电脑已是云端产品的常见第二执行场所。** Dots 从桌面应用连接个人电脑（11-28 起可连多台、每个线程一台），Grok Bot 能在用户电脑上运行命令、把网页流量经用户电脑转出，Gemini Spark 的 Mac 应用可在后台窗口操作本机应用，Claude Duet 12-10 起由 Mac 应用开放 computer use 与只读文件夹，并可在用户电脑上启动 Claude Code 会话。权限都要用户逐台开启，电脑要开着。12-04 的一份第三方简报还把 Duet 列为纯云端、「本地」一栏唯一标 ○ 的产品，6 天后即过时。手机仍没有一家用作执行端（Muse 的 Android「节点」除外）。
- **本地权限的宽窄，决定了终端能做什么，也决定了风险。** Muse 在 Android 上借通知权限读到 Signal 消息，同样的请求在 iPhone 上被拦截；Apple 随后改写了 macOS 27.3 beta 2 的权限界面。Muse 至今没有接 iOS App Intents 和 Android 的系统级连动，靠云端浏览器和连接器绕开系统。国内的豆包手机助手被 166 款应用拒绝，工信部 42 号文又把手机终端智能体调用应用改为须经开发者同意。终端的门握在操作系统和应用手里，Apple 被评论者看作潜在优势最大的一方。
- **手表、眼镜、车、家庭屏是「小屏入口」，主要用于语音委派、提醒和确认。** Muse 有 Apple Watch、Wear OS、眼镜 Beta，12 月加上 CarPlay 和 Apple 的 HomeView；Grok Bot 12-10 上了 Apple Watch，另有 CarPlay、Tesla；Dots、Claude Duet 有 CarPlay 语音；WorkBuddy 据合作方称可在雷鸟 iO 眼镜上看 Agent 进度。CarPlay 和 HomeView 是 Apple 统一给第三方 AI 应用开的通道，体验与 ChatGPT、Claude 等没有差别。
- **只有 Meta 做了专用硬件，评测不看好。** Muse Charm 12-01 在美国开售，299 美元含 12 个月 5G，渠道从 Muse 对话扩到 Meta Lab 门店和网店，但欧盟、新西兰、台湾、挪威上线时都不卖。WIRED 打 3 分、The Verge 打 5 分（满分 10），结论都是它做不到手机做不到的事。OpenAI 没有 Dots 硬件，Today 称硬件交给合作伙伴、2027 年要与硬件连接，其余产品资料中没有硬件。
- **业内的硬件兴趣转向上下文采集和本地保存。** Linkloud 对谈称做 Local Device 的硬件已是湾区讨论的主线，项链、戒指拿到主流基金投资，也有放在家里、资料全存本地的 Agent 盒子；极客公园 PA 专场上有嘉宾说手机权限很难拿，自己做硬件权限反而更好获得。端云协同仍被多数人看作方向（2024 年一份综述的专家调研中 88% 倾向边缘-云端协同），但跟踪产品里还没有一家公开端侧模型分工。

## 各家做法对照

| 产品 | 终端（截至 2026-12-14 收集的资料） | 用户设备上的执行 | 手表、眼镜、车、家庭屏 | 专用硬件 | 详见 |
| --- | --- | --- | --- | --- | --- |
| Muse | iOS、Android、网页、Mac、iPad、Chrome 扩展；Mac 应用并非各市场都开放 | Mac 计算机操作；Android「节点」可代打电话、读发短信 | Apple Watch、Wear OS（11-09）；眼镜 Beta（替换 Meta AI）；CarPlay（12-07）；HomeView（12-10） | Muse Charm（12-01，299 美元，仅美国）；Home Link；Gadgets SDK | [Muse：设备]({{< relref "/docs/muse/analysis/devices" >}}) |
| Dots | ChatGPT 的 iOS、Android、macOS、Windows、桌面网页；终端（Codex CLI）只见于代码提交 | 桌面应用连接个人电脑（默认关闭，11-28 起可连多台） | CarPlay 通话 | 无；Altman 拒答硬件问题 | [Dots：设备]({{< relref "/docs/dots/analysis/devices" >}}) |
| Claude Duet | iOS、Android、网页；12-10 起 Mac 应用；有用户在 Windows 版 Claude 桌面应用看到入口 | 12-10 起 Mac 应用的 computer use（beta）与只读文件夹；在用户电脑上启动 Claude Code 会话 | 有用户经 CarPlay 语音委托 | 无 | [Claude Duet：运行环境]({{< relref "/docs/claude-duet/analysis/runtime" >}}) |
| Grok Bot | macOS、Windows、Linux、iPhone、iPad、Android | 在用户电脑上运行命令、复制文件；经用户电脑转出网页流量 | Apple Watch（12-10）；CarPlay、Tesla；iPhone 读 Apple Health（12-04） | 无 | [Grok Bot：设备]({{< relref "/docs/grok-bot/analysis/devices" >}}) |
| Manus Cue | 网页、macOS（M 系列）、Windows、iOS / iPadOS / visionOS、Android | Windows 版设置里出现「本地电脑」，未经实测 | 无 | 无 | [Manus Cue：设备]({{< relref "/docs/manus-cue/analysis/devices" >}}) |
| 灵光 | 手机为主，网页次之 | 手机本机能力（短信、闹钟），11-20 起经快捷指令改壁纸、备忘录 | 经手机「健康」读取 Apple Watch 数据 | 无；林怿把耳机、车机、眼镜视为方向 | [灵光 总览]({{< relref "/docs/lingguang/analysis" >}}) |
| Today | macOS、Windows、Linux、iOS、Android、网页、Chrome 插件 | macOS 读屏、Computer Control、Shell；手机提供健康数据、录音 | 无 | 与合作伙伴做；2027 年想验证与硬件连接 | [Today：设备]({{< relref "/docs/today/analysis/devices" >}}) |
| Gemini Spark | Gemini 的 Android、iPhone、网页、Mac 应用；Android 可长按电源键进入；Windows 应用 Google 各页面说法不一 | Mac computer use（11-19）；桌面 Chrome 自动浏览 | 无；三星 Gemini 眼镜定于 12-10 发布，与任务的关系未说明 | 无 | [Gemini Spark：设备]({{< relref "/docs/gemini-spark/analysis/devices" >}}) |
| Instinct | 短信、iMessage、电话、Signal、Telegram、RCS、WhatsApp（12-14 起多数地区被停）；12-10 起 Android 应用、iOS 早期访问 | 无 | 经短信通道可在手表、CarPlay 上使用 | 无 | [Instinct：交互渠道]({{< relref "/docs/instinct/analysis/channels" >}}) |
| WorkBuddy | Mac、Windows、国产 Linux、鸿蒙电脑为执行端；iOS、Android、鸿蒙 App、微信小程序、网页、即时通讯遥控；12-03 起进入 Flyme AIOS | 用户电脑是主执行端；云电脑为 BETA；手机远程控制整台电脑（灰度回归） | 雷鸟 iO 眼镜（12-11 发布会称可看 Agent 进度） | 无 | [WorkBuddy：设备]({{< relref "/docs/workbuddy/analysis/devices" >}}) |
| Microsoft Autopilot | 无需安装；移动端借 Microsoft 365 Copilot、Teams、Outlook | 只经 Edge 浏览器；Windows「电脑使用」未推出 | 无 | 无 | [Microsoft Autopilot 总览]({{< relref "/docs/microsoft-autopilot/analysis" >}}) |
| Poke | 无独立 App；网页只做设置 | 无；可用 API 自建浏览器、VS Code 扩展 | 无 | 无 | [Poke 总览]({{< relref "/docs/poke/analysis" >}}) |

## 执行在云端，终端负责入口、数据和审批

**云端执行是多数产品的共同前提。** DataCamp 对 Dots 与 Muse 的概括是「两款智能体都运行在远程机器上，而不是你的设备上」（[Dots 与 Muse 横评]({{< relref "/docs/industry/sources/media/2026-10-27-datacamp-dots-vs-muse" >}})）；七款智能体对照把 Dots、Muse、Grok Bot、Claude Duet 归为「住在厂商云里」的一类，与跑在用户自己硬件上的 OpenClaw、Hermes 相对（[七款智能体对照]({{< relref "/docs/industry/sources/community/2026-11-29-grok-bot-muse-openclaw-dots-best-ai-agent" >}})）。甲子光年解释了这样做的原因：早期智能体占用用户本地设备的屏幕，关机断网就中断，Muse、Dots 等因此配置了独立的云端虚拟机（[甲子光年：是不是好生意]({{< relref "/docs/industry/sources/media/2026-10-26-jazzyear-personal-agent-business" >}})）。运行环境本身的比较见[运行环境]({{< relref "/analysis/runtime" >}})。

生活有变量提醒区分两个问题：手机上的联系入口和任务在哪里执行是两回事，「多了一个移动端入口，并不能证明任务已经在本地执行」（[生活有变量：大厂的防守战]({{< relref "/docs/industry/sources/community/2026-10-30-shenghuoyoubianliang-big-tech-defense" >}})）。从跟踪产品看，终端在云端架构里承担三种角色：

- **入口。** 下达任务、查看进度、接管云端电脑。Grok Bot 官方文档把客户端定为聊天、审核和审批的「瘦客户端」，手机和桌面连的是同一台云端计算机，登录状态两端通用（[Grok Bot：设备]({{< relref "/docs/grok-bot/analysis/devices" >}})）；Dots 可在一台设备开始对话、在另一台继续（[Dots：设备]({{< relref "/docs/dots/analysis/devices" >}})）。
- **数据源。** Muse 的数据库有一个 `device` schema，存着配对设备同步上来的通讯录、日历、通话记录和媒体；健康数据在 iPhone 上来自 Apple Health，在 Android 上来自 Health Connect（[Muse：设备]({{< relref "/docs/muse/analysis/devices" >}})）。Today 的手机端提供 Apple Health、Health Connect、照片与录音（[Today：设备]({{< relref "/docs/today/analysis/devices" >}})）；鲸选AI 实测中灵光经手机「健康」读到 Apple Watch 的数据（[灵光 总览]({{< relref "/docs/lingguang/analysis" >}})）。
- **审批器。** Dots 的 ChatGPT Wallet 每笔付款要在受支持设备上用 Face ID 或指纹批准，电脑合盖时转到手机（[Dots：设备]({{< relref "/docs/dots/analysis/devices" >}})）；Grok Bot 可以在另一台已登录的电脑上批准某台电脑上的任务，用户正用桌面时通知先发桌面、约 3 分钟后才推到手机（[Grok Bot：设备]({{< relref "/docs/grok-bot/analysis/devices" >}})）。审批规则本身见[安全]({{< relref "/analysis/security" >}})。

**多端之间共享一个智能体，但功能并不对等。** Grok Bot 11-05 版入门文档写示范教学、测试例程、更新计算机只能在桌面做，11-28 版删去了这句，现行差异没有完整清单，手机端 1.19.0 起不能新建群聊；Gemini Spark 的 Chrome 自动浏览只在桌面，远程浏览器只在移动设备上用，远程计算机设置和自定义应用只在手机和网页（[Grok Bot：设备]({{< relref "/docs/grok-bot/analysis/devices" >}})、[Gemini Spark：设备]({{< relref "/docs/gemini-spark/analysis/devices" >}})）。Manus Cue 的五个平台都是管理云端智能体的客户端，各端功能有无差异资料没有说明（[Manus Cue：设备]({{< relref "/docs/manus-cue/analysis/devices" >}})）。

推断：在云端架构下，终端的价值主要在数据和权限，而不在算力。哪一端拿得到通讯录、健康数据、通知、桌面文件，哪一端就能为智能体提供别处拿不到的上下文；这也解释了下文各家为什么集中在电脑和手机的本地权限上做文章。

## 用户电脑：从入口变成可选的执行端

云端产品陆续给用户电脑开了一个执行面，原因与网页操作被拦截、本地文件和已登录状态拿不到有关（见[运行环境]({{< relref "/analysis/runtime" >}})的「云端、本机与混合」一节）。各家的做法：

| 产品 | 用户电脑能做什么 | 条件与限制 |
| --- | --- | --- |
| Dots | 使用本地文件、已登录的浏览器上下文，启动和管理本地 Codex 任务；手机上也能指挥 | 默认关闭，只能从桌面应用连接；11-05 收集的文档写一次一台，11-28 版改为可连多台、每个线程一次用一台；电脑要在线并打开 ChatGPT 应用；企业由管理员开启 |
| Grok Bot | 在用户电脑上运行命令、在两台电脑间复制文件；「通过这台计算机路由流量」让网站看到用户自己的连接 | 每台电脑设「始终允许」「每次询问」「从不允许」，12-08 的审批文档写明默认每条命令前询问并显示确切命令，管理员可为团队封顶；同一时间只有一台桌面路由；Team Bot 不能在用户电脑上工作 |
| Claude Duet | 12-10 起 Mac 应用可开 computer use（beta），在用户逐个批准的应用里查看、点击、输入；可加只读文件夹；可在用户电脑上启动 Claude Code 会话 | computer use 默认关闭，Team、Enterprise 须所有者先开启；Mac 应用要 Apple 芯片、macOS 26.5 以上；电脑须开着、醒着；本机会话依赖 Remote Control；官方没有列 Windows |
| Gemini Spark | Mac 应用处理已连接文件夹的文件；11-19 起 computer use 在隔离的后台窗口操作桌面应用；可被另一台设备远程控制 | Apple Silicon、macOS 15 以上，美国 Plus、Pro、Ultra；远程控制要求同一 Wi-Fi 或蓝牙 |
| Muse | Mac 应用操作桌面应用，读写 Messages、备忘录、邮件等本地应用 | 要完全磁盘访问、自动化、通知三项权限；关掉要去系统设置撤销；Mac 应用并非各市场都开放，比利时用户在欧盟上线后几天才收到地区锁定的提示 |
| Manus Cue | Windows 版设置里把用户电脑登记为「本地电脑」并显示在线 | 只有 innovaTopia 一张截图，Rank Agents 未找到官方说明 |
| Today | macOS 读屏、Computer Control、剪贴板、Shell 脚本（每次运行需批准） | Windows、Linux 部分能力标为 Soon |
| Microsoft Autopilot | 只在所有者的私人对话中借 Edge 操作已登录站点 | Windows PC 上的「电脑使用」尚未推出 |

资料：[Dots：设备]({{< relref "/docs/dots/analysis/devices" >}})、[Grok Bot：设备]({{< relref "/docs/grok-bot/analysis/devices" >}})、[Claude Duet：运行环境]({{< relref "/docs/claude-duet/analysis/runtime" >}})、[Gemini Spark：设备]({{< relref "/docs/gemini-spark/analysis/devices" >}})、[Muse：设备]({{< relref "/docs/muse/analysis/devices" >}})、[Manus Cue：设备]({{< relref "/docs/manus-cue/analysis/devices" >}})、[Today：设备]({{< relref "/docs/today/analysis/devices" >}})、[Microsoft Autopilot 总览]({{< relref "/docs/microsoft-autopilot/analysis" >}})。

WorkBuddy 的方向相反：执行端本来就是用户的电脑（Mac、Windows、国产 Linux、鸿蒙电脑），云电脑（BETA）是后加的第二个运行位置；移动端 App 有「云端工作」「连接电脑」两种模式，手机远程控制整台电脑的功能 10 月上线后下线，又在 5.13.0 灰度版以 Beta 回来，同账号的电脑之间可以迁移任务（[WorkBuddy：设备]({{< relref "/docs/workbuddy/analysis/devices" >}})）。跟踪产品以外，Muse 替代品对照列出的 Claude Cowork、Perplexity Computer、Genspark Claw 也都是云端为主、本地模式可选：Cowork 的本地文件、浏览器和电脑操作「需要打开桌面应用」，Perplexity Computer 在 Apple 芯片 Mac 与受支持的 NVIDIA 硬件上有本地模式（[Muse 替代品对照]({{< relref "/docs/industry/sources/media/2026-11-25-meta-muse-alternatives-9-agents" >}})）。

**12 月的实测：手机指挥、电脑执行已经可用。** PC Watch 12 月初在手机用移动网络、PC 开着桌面应用的条件下测试：从外出地点经手机给 Dots 派活，它会找到 PC 上已开始的 Work 会话接着做，PC 断网后则回答无法打开文件；Claude Duet 一侧，用 Claude Code 的 remote-control 连接的机器也会列进 Duet 的「计算机」列表（[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})、[Dots：设备]({{< relref "/docs/dots/analysis/devices" >}})）。業務システム.com 的作者在 Plus 上从手机追加条件，dot 明白指的是 PC 上进行中的报价（[Dots：设备]({{< relref "/docs/dots/analysis/devices" >}})）。Bloomberg 12-09 的一月实测指出另一面：Muse 与 Grok Bot 的邮件、日历整合只在用户的 Mac 开着时有效，Dots 的 iCloud Mail、Calendar 插件则不依赖设备在线（[Grok Bot：设备]({{< relref "/docs/grok-bot/analysis/devices" >}})、[Muse：设备]({{< relref "/docs/muse/analysis/devices" >}})）。

**第三方对「在哪里执行」的划分，跟不上产品变化。**

| 资料（时点） | 划分 |
| --- | --- |
| [九款个人智能体横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}})（11-03） | 本地自托管（OpenClaw、Hermes）、托管云（Dots、Gemini Spark）、混合（Cowork、Perplexity Personal Computer、Manus，本地文件任务需要桌面开机）；仍按旧文档写 Dots 一次只连一台电脑 |
| [十款常驻智能体对照]({{< relref "/docs/industry/sources/community/2026-12-03-beyond-chatbot-always-on-agents" >}})（核对于 12-04） | 纯云端（Claude Duet、Manus Cue）、云优先兼及本地（Dots、Grok Bot、Muse、Gemini）、混合（Genspark Claw）、本地优先（AutoClaw）、自托管（OpenClaw、Hermes）；「本地」一列 Dots ●、Grok Bot 与 Muse ◐、Duet ○ |
| [13 款助手对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}})（核对于 11-21 至 12-08） | 「是否使用你自己的电脑或浏览器」：Dots 部分（可选，默认关闭）、Gemini 是（本地浏览器，Mac）、Grok Bot 部分（每次都询问）；Muse、Duet 未说明 |
| [史旺基九款代理比較]({{< relref "/docs/industry/sources/community/2026-12-10-swanky-personal-agents-compared" >}})（截至 12-10） | 厂商给云端电脑（Muse、Dots、Grok Bot）、长在订阅助理里（Spark、Cowork、Copilot Tasks）、自架（OpenClaw、Hermes）、住在消息 App 里（Poke） |

Duet 在 12-04 的简报里还是「本地」一栏唯一标 ○ 的产品，12-10 的 Mac 应用就让这一格过时；同一产品在四份对照里分属三类。

**两端都要开着，是这条路的共同代价。** Dots 的本地任务要求电脑在线；Gemini Spark 的 computer use 在后台窗口运行，但 Mac 同样要开着（[Dots：设备]({{< relref "/docs/dots/analysis/devices" >}})、[Gemini Spark：设备]({{< relref "/docs/gemini-spark/analysis/devices" >}})）。Grok Bot 的做法最细：工作原本是给某台离线电脑准备的时，Bot 会告诉用户，不会擅自换到另一台电脑；团队管理员设「始终开启」路由而成员电脑都不在线时，Bot 拒绝本该路由的站点，不改走云端（[Grok Bot：设备]({{< relref "/docs/grok-bot/analysis/devices" >}})）。

推断：云端干活、手机指挥、电脑授权，已经是云端产品的共同分工，12 月 Claude Duet 的加入使主要的美国产品中只剩 Muse 的本机执行仍限于 Mac 计算机操作。用户电脑提供的是登录状态、本地文件和一个不被网站拦截的出口，而不是算力；这让云端产品在一部分任务上重新依赖用户的设备在线，与「关机也能继续」的卖点存在张力。

## 手机与操作系统：权限的门在系统和应用手里

**同一个产品，在两种手机系统上能拿到的权限不同。** 路透社和 Signal、AI Now Institute 的复现结果是：Muse 在 Android 上借推送通知权限读到 Signal 消息，同样的请求在 iPhone 上被拦截，这条路径不经过 Muse 自己的连接器；Muse 的 Android 版沿用 OpenClaw 的叫法，把手机当作「节点」，配对后可设闹钟、用用户自己的号码打电话、读发短信（[Muse：设备]({{< relref "/docs/muse/analysis/devices" >}})）。OpenClaw 的网关架构文档里，macOS、iOS、Android 与无头设备都可作为「节点」连到网关，提供 `camera.*`、`screen.record`、`location.get` 等命令，新设备要经配对批准、签发设备令牌（[OpenClaw 网关架构]({{< relref "/docs/industry/sources/official/2026-10-24-openclaw-gateway-architecture" >}})）。Today 在 Android 上的短信、通话能力只在直装版提供（[Today：设备]({{< relref "/docs/today/analysis/devices" >}})）。Gemini Spark 在 Android 上可以长按电源键从助手进入 Task 模式，Bloomberg 称 Gemini 与 Android 设备整合最好（[Gemini Spark：设备]({{< relref "/docs/gemini-spark/analysis/devices" >}})）；Instinct 12-10 才发布 Android 应用，iOS 为早期访问（[Instinct：交互渠道]({{< relref "/docs/instinct/analysis/channels" >}})）。Dots 的 Android 入口在官方资料里没有，Android Authority 只在 APK 中看到锁屏唤起、设为默认助手的字符串（[Dots：设备]({{< relref "/docs/dots/analysis/devices" >}})）。

**iPhone 一侧，产品只能用系统开放的接口。** 灵光 11-20 起经快捷指令改壁纸、备忘录（[灵光 总览]({{< relref "/docs/lingguang/analysis" >}})）；Dots 的 iOS 入口是小组件、快捷指令、操作按钮和通知回复（[Dots：设备]({{< relref "/docs/dots/analysis/devices" >}})）；Grok Bot 能添加带到达、离开条件的 iPhone 提醒，Timeline 的开发者则自己把手机的到达、离开事件经 webhook 接进 Grok Bot，原始 GPS 轨迹不上云（[Grok Bot：设备]({{< relref "/docs/grok-bot/analysis/devices" >}})）。霞光AI实验室实测中，Today 因手机闹钟接口不支持选日期而改用日历提醒（[Today：设备]({{< relref "/docs/today/analysis/devices" >}})）。12-04 Grok Bot 的 iPhone 应用接入 Apple Health，只在用户问到时读取心率、活动、睡眠等允许的数据再发给 Grok；Bloomberg 称 Muse、Grok Bot 的 iPhone 应用能与 Apple Home 整合，Dots 不能（[Grok Bot：设备]({{< relref "/docs/grok-bot/analysis/devices" >}})）。Mashdigi 12-10 写道，Muse 尚未支持 iOS App Intents 与 Android Connected Apps 的系统底层连动，靠云端无头浏览器、MCP 和第三方 API 连接器执行，避开了手机系统的权限限制（[Muse 平台守卫战]({{< relref "/docs/industry/sources/media/2026-12-10-muse-platform-guard-wars" >}})）。

**Mac 上，操作系统厂商已经开始改规则。** 社区整理称，Muse 借辅助功能和截图读取 Signal 一事之后，Apple 2026-11-16 宣布 macOS 27.3 beta 2 为完全磁盘访问和相关 API 增加透明度：授权改为从列表选应用、可设为每次访问都询问、一个应用控制另一个应用时显示指示器（[Muse：设备]({{< relref "/docs/muse/analysis/devices" >}})）。Muse 是在新权限落地之前上线的，截至 12-14 收集的资料，仍没有覆盖正式版之后各家 Mac 端的变化。

**国内的手机助手说明，拿到系统权限也不够。** 豆包手机助手推出《屏幕自动化操作声明协议》，10-14 公示结束时，拒绝名单列出 155 款应用，微信、淘宝、支付宝、美团都在其中（[中国版 Muse 有多远]({{< relref "/docs/industry/sources/media/2026-11-01-china-muse-how-far-163" >}})；甲子光年写作「150余款」，[甲子光年：是不是好生意]({{< relref "/docs/industry/sources/media/2026-10-26-jazzyear-personal-agent-business" >}})）。硬氪指出，豆包手机助手跨应用操作的基础是中兴、字节系和部分已接入的第三方应用，千问能订票点外卖靠的是阿里内部服务打通（[硬氪：Agent 电脑硬件]({{< relref "/docs/industry/sources/media/2026-11-11-yingke-agent-computer-hardware" >}})）。AIX财经转述的投资人观点是，豆包手机说明拿到系统层面的权限，应用照样可以拒绝（[AIX财经：共识还是泡沫]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})）。12 月的资料补上了后续：拒绝名单一周后调整为 166 款，高德地图一个月后改经标准 MCP 接入字节的小豆；工信部 42 号文（10-24 印发、11-06 公布）要求预置智能体的手机、平板等终端，未经应用开发者电子签名声明同意不得强制调用应用，作者称部分终端进入支付与密码页还会触发系统黑屏保护（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})，连接器一侧见[连接器]({{< relref "/analysis/connectors" >}})）。小豆本身连着 45 个应用，拿到联系人、通话记录、日历、短信、位置等手机权限（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）。

**国内产品开始与手机系统和设备厂商合作。** 上一版资料缺口里国内产品与手机厂商在系统层的合作一项，12 月有了几条线索，都来自 WorkBuddy 或手机厂商：WorkBuddy 鸿蒙版 6-26 上线，腾讯称与华为一起打通了账号登录、电脑连接、连接器、技能调用等链路；ECARX 12-03 推送的 Flyme AIOS 在助手的「工作模式」里接入 WorkBuddy、QwenWork、DuMate（[WorkBuddy：设备]({{< relref "/docs/workbuddy/analysis/devices" >}})）。华为 11 月发布的鸿蒙 AI 手机 OSTA O1 Pro，官方称小艺连接 500 余项生态技能和 2,100 余项系统能力，并与微信推进 A2A 有限场景调用；作者认为不直接运营电商或内容货架的手机厂商在跨应用协同上更容易合作（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）。

**手机和操作系统厂商被看作潜在的对手。** Z Finance 认为，苹果和谷歌掌握移动操作系统、应用权限和硬件入口，个人智能体若被整合进手机系统，「就可能获得更加原生的上下文访问和操作能力」，而 Meta 主要靠 App、云端环境和外部连接器（[Z Finance：齐俊元与伪命题]({{< relref "/docs/industry/sources/media/2026-10-21-zfinance-qi-junyuan-today" >}})）。AIX财经称苹果、华为尚未推出与 Muse 同形态的独立产品，「但它们掌握硬件、操作系统和端侧数据」（[AIX财经：共识还是泡沫]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})）。生活有变量的洞幺儿认为，手机和操作系统可以先接收需求、再找服务，互联网平台因此「还要面对来自设备和系统的竞争」（[生活有变量：大厂的防守战]({{< relref "/docs/industry/sources/community/2026-10-30-shenghuoyoubianliang-big-tech-defense" >}})）。阿里 9 月推出面向手机厂商的 Qwen Intelligence（[中国版 Muse 有多远]({{< relref "/docs/industry/sources/media/2026-11-01-china-muse-how-far-163" >}})），Today 的投资方中有手机厂商传音控股，但资料没有双方硬件合作的信息（[Z Finance：齐俊元与伪命题]({{< relref "/docs/industry/sources/media/2026-10-21-zfinance-qi-junyuan-today" >}})、[Today：设备]({{< relref "/docs/today/analysis/devices" >}})）。跟踪产品中 Gemini Spark 出自 Android 的厂商，但资料里它在手机上仍是 Gemini 应用里的功能，没有提到系统层的执行能力（[Gemini Spark：设备]({{< relref "/docs/gemini-spark/analysis/devices" >}})）。PersonalAgentEval 报告认为 Apple 同时掌控设备与操作系统，在系统内置路线上有潜在优势，9 月的 Siri AI 已描述对个人上下文、屏幕内容与应用操作的访问，但能否成为有用的个人智能体仍取决于可靠性（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）。Mashdigi 称 Apple 在 WWDC 2026 退役 SiriKit、推出 App Intents 2.0 与 Siri Extensions API，并「傳」Apple 在研议为 AI 代理设专属 App Store 入口；它把 2027 年的竞争概括为「雲端無頭瀏覽器」（Meta、OpenAI）与「作業系統底層控制權」（Apple、Google、豆包手机这类端侧 AI 手机）之争（[Muse 平台守卫战]({{< relref "/docs/industry/sources/media/2026-12-10-muse-platform-guard-wars" >}})）。

推断：跟踪产品都是以应用身份进入手机，权限上限由 iOS、Android 决定，并会随系统更新收紧（macOS 27.3 是第一个例子）；Muse、Dots 用云端浏览器和连接器绕开手机，代价是拿不到手机上的数据和操作。资料中能拿到系统层权限的只有豆包手机这类厂商合作的方案，而它又被应用方拒绝、被 42 号文改为须经同意；国内的新动向是智能体以应用身份接入手机厂商的系统助手（Flyme AIOS、鸿蒙），而不是自己拿系统权限。两条路的限制来自不同的门，但都不在智能体厂商手里。

## 手表、眼镜、车与家庭屏：只做提醒和确认的小屏入口

| 终端 | 产品 | 现状 | 资料 |
| --- | --- | --- | --- |
| 手表 | Muse | 11-09 登陆 Apple Watch 和 Wear OS：通话、发消息、听写，Apple Watch 有表盘复杂功能；要配对手机，没有来源提到蜂窝独立使用 | [Muse：设备]({{< relref "/docs/muse/analysis/devices" >}})、[雷科技：Muse 登上智能手表]({{< relref "/docs/industry/sources/media/2026-11-10-leikeji-muse-smartwatch" >}}) |
| 手表 | Grok Bot | 12-10 Apple Watch 应用：通话按钮、设置，以文字显示回复，watchOS 26 以上；官方没有说明能否审批、看进度，社区作者称它是启动和批准任务的遥控器 | [Grok Bot：设备]({{< relref "/docs/grok-bot/analysis/devices" >}}) |
| 手表 | Instinct | 无专门应用，经短信通道在手表上使用 | [Instinct：交互渠道]({{< relref "/docs/instinct/analysis/channels" >}}) |
| 眼镜 | Muse | 10-27 起有 Beta 帮助页：Meta AI 应用负责配对，Muse 应用负责对话，一次只能启用一个助手；部分音乐、通话、消息、导航不支持；欧盟（12-07）、新西兰（12-10）上线稿称眼镜端即将推出，台湾用户 12-12 在网页版上没看到 | [Muse：设备]({{< relref "/docs/muse/analysis/devices" >}}) |
| 眼镜 | WorkBuddy | 12-11 雷鸟 iO 发布会称已接入 WorkBuddy、千问办公、豆包工作，「抬头即可在眼镜上查看 Agent 工作进度」；接入方式、可用时间未披露 | [WorkBuddy：设备]({{< relref "/docs/workbuddy/analysis/devices" >}}) |
| 眼镜 | Gemini Spark | 三星与 Gentle Monster、Warby Parker 合作的 Gemini 眼镜定于 12-10 发布，截至 12-01 未发布；与任务的关系资料没有说明 | [Gemini Spark：设备]({{< relref "/docs/gemini-spark/analysis/devices" >}})、[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}}) |
| 车 | Grok Bot | 11-30 的官方语音指南列出 CarPlay 与 Tesla；开锁、借出 Tesla 的命令始终请求批准 | [Grok Bot：设备]({{< relref "/docs/grok-bot/analysis/devices" >}}) |
| 车 | Muse | 12-07 起 iPhone 应用支持 CarPlay：对话与 iPhone 同步，可免手持问答，不能控制车辆或 iPhone 功能，没有唤醒词；消息源是 Wang 的 X 帖，没有官方公告 | [Muse：设备]({{< relref "/docs/muse/analysis/devices" >}}) |
| 车 | Dots、Claude Duet、Instinct | Dots 12-02 官方列出 CarPlay 通话；有用户经 CarPlay 给 Duet 语音委托任务；Instinct 经短信通道在 CarPlay 上使用 | [Dots：设备]({{< relref "/docs/dots/analysis/devices" >}})、[Claude Duet：交互渠道]({{< relref "/docs/claude-duet/analysis/channels" >}})、[Instinct：交互渠道]({{< relref "/docs/instinct/analysis/channels" >}}) |
| 家庭屏 | Muse 等 | 12-10 HomeView 27.3 起，已支持 CarPlay 的 AI 应用可在 Apple 的家庭中枢上运行，名单含 ChatGPT、Gemini、Grok、Claude、Copilot、Muse、Perplexity；只能语音，要先打开应用 | [Muse：设备]({{< relref "/docs/muse/analysis/devices" >}}) |

手表的专门应用 12 月起有两家：Muse（11-09）和 Grok Bot（12-10）；眼镜的专门入口仍只有 Muse 的 Beta，WorkBuddy 的雷鸟 iO 接入是合作方口径。雷科技认为，个人智能体「很难只依靠一个手机App满足所有需求」：电脑上布置的任务几小时后需要确认时，手表比掏手机方便，数小时到数天的任务里用户交互只有几秒；同时它判断 Muse「也还远没有获得完整的系统级权限」，对手表市场的影响未必很快显现（[雷科技：Muse 登上智能手表]({{< relref "/docs/industry/sources/media/2026-11-10-leikeji-muse-smartwatch" >}})）。雷科技还比较了 Today 与千问 GO，称没有充分证据表明它们已登陆主流智能手表（[雷科技：Muse 登上智能手表]({{< relref "/docs/industry/sources/media/2026-11-10-leikeji-muse-smartwatch" >}})）。PersonalAgentEval 报告引高通 2026 年的调查，约 70% 的可穿戴设备用户与潜在购买者对能管理设备、应用与日常任务的个人 AI 智能体感兴趣；报告认为同一智能体可以同时出现在手机、眼镜与家居屏幕上，但家居助手还要分辨谁在说话、可以展示谁的信息、谁可以批准一项行动（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）。

眼镜是唯一被宣传为看见就能行动的终端：Connect 上 Meta 称 Muse 可以针对眼前的商品、传单行动（[Muse：设备]({{< relref "/docs/muse/analysis/devices" >}})）。但截至 12 月的 Beta 是替换方案，切换后 Meta AI 里已连接的服务不会带过去，要在 Muse 里逐项重连（[Muse：设备]({{< relref "/docs/muse/analysis/devices" >}})）。灵光的林怿把耳机、车机、眼镜视为 3.0 的方向，K2Lab 创始人王铭对甲子光年称，智能体需要不断获取用户上下文，「极有可能是软硬一体的，比如以后人均一个AI眼镜也不是不可能」（[灵光 总览]({{< relref "/docs/lingguang/analysis" >}})、[甲子光年：是不是好生意]({{< relref "/docs/industry/sources/media/2026-10-26-jazzyear-personal-agent-business" >}})）。

语音入口与车载的交互细节见[交互渠道]({{< relref "/analysis/channels" >}})的「语音与车载」一节。

推断：小屏终端在各家都只承担提醒、确认和语音委派，任务的展开与审批的细节仍回到手机。车和家庭屏走的是 Apple 统一给第三方 AI 应用开的通道（CarPlay、HomeView），各家体验没有差别，也拿不到车辆和系统控制权；厂商自己能做出差别的小屏入口，目前只有手表应用和 Muse 的眼镜 Beta。可穿戴设备上的传感器（摄像头、健康数据）是它们区别于手机的地方，但 Muse 手表版未宣布读取手表传感器，眼镜摄像头数据怎样处理也没有说明，这部分价值还停留在宣传里。

## 专用硬件：只有 Meta 做了

**Muse Charm 是跟踪产品中唯一的专用硬件。** Connect（09-23）发布，12-01 在美国开售：299 美元，含 12 个月 Verizon 5G，只能在 Muse 对话里下单，12-03 起 Meta Lab 门店也有售；官方规格为 2 英寸 OLED、前后摄像头、麦克风、扬声器、指纹传感器、最长 24 小时续航（[Muse：设备]({{< relref "/docs/muse/analysis/devices" >}})）。官方称「Charm 里是同一个 Muse」，它不承载智能体。彭博上手认为它能做的事 Muse 手机应用和 Apple Watch 大多已能做，而且不支持电话和手机通知；The Verge 记者用 50 美元的开发板按 Gadgets 方案自制了一个，结论是专用硬件应该做手机做不到的事（[Muse：设备]({{< relref "/docs/muse/analysis/devices" >}})）。

**开售后的评测印证了这一判断。** 12-07 起 Charm 上了 Meta 网店，网店规格栏补上 IP54、4GB 内存等参数；但销售范围没有随 Muse 扩张，欧盟、新西兰、台湾、挪威上线时都不卖。12-07 至 12-11 的买家与媒体评测结论相近：做工好，但语音模型弱于应用里的 Wonder，打不了电话、发不了短信，美国以外的账号用不了高级语音和笔记；WIRED 打 3 分，结论是「Just get a smartwatch.」，The Verge 打 5 分，缺点一栏写它做不到手机做不到的事。Bosworth 称首日销量超出预期，没有给数字（[Muse：设备]({{< relref "/docs/muse/analysis/devices" >}})）。PC Watch 把 Charm 看作把呼出 Muse 的方式扩展到实体设备（[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})）；Tech星球引一位 AI 开发者称，个人智能体加专属硬件的组合，国内大厂后续大概率也会跟进（[腾讯字节阿里争个人智能体]({{< relref "/docs/industry/sources/media/2026-12-05-techstar-office-agent-personal-agent" >}})）。

**Meta 同时在开放设备一侧。** Muse Gadgets SDK 开源，可把 ESP32、Raspberry Pi 接到 Muse，每台设备凭 Meta 发的令牌配对；家庭网关 Home Link 随订阅附赠、仅限美国，据报道只做了 5,000 台；涂鸦的 Tuya Skill 11-10 合并进官方仓库，把 Muse 接到量产的智能家居设备（[Muse：设备]({{< relref "/docs/muse/analysis/devices" >}})）。社区的解读是开放的是设备、不是智能体。Bosworth 12-03 称 Meta 硬件的「中心是 Muse」，搁置的智能手表和 Portal 因 Muse 重新有了理由，内部备忘录标题是「2027：一切都关于 Muse」（[Muse：设备]({{< relref "/docs/muse/analysis/devices" >}})）。雷科技把这概括为 Meta 从手机、电脑到眼镜、手表再到独立硬件，「正在尽可能扩大Muse的使用场景」（[雷科技：Muse 登上智能手表]({{< relref "/docs/industry/sources/media/2026-11-10-leikeji-muse-smartwatch" >}})）。

**其他厂商没有硬件，或把硬件交出去。**

- Dots：没有专用硬件，Wired 问及与 OpenAI 传闻中硬件的关系，Altman 拒绝回答（[Dots：设备]({{< relref "/docs/dots/analysis/devices" >}})）。Tom's Guide 的概括是 OpenAI 把 Dots 构建进 ChatGPT，而 Meta 在问智能体成为「另一个个人设备或服务」时会怎样（[Tom's Guide：Muse 与 Dots]({{< relref "/docs/industry/sources/media/2026-09-30-tomsguide-muse-vs-dots" >}})）。
- Today：团队称硬件和合作伙伴一起做、不自己做，假设个人助理需要戒指、手环等获取健康等上下文；原计划「先软件、再硬件、再模型」，现在软件和模型同时做。齐俊元 12-06 把「与硬件连接」列为 2027 年想验证的三件事之一：把聊天、头脑风暴、听讲座这些生活里的上下文经硬件接入，并认为硬件不可能由一家「全家桶」做完（[Today：设备]({{< relref "/docs/today/analysis/devices" >}})）。同场的 DeepWisdom 吴承霖也说「没有哪家能全包全家桶」，中立公司可以把各种硬件连起来（[平平平松：极客公园 PA 实录]({{< relref "/docs/industry/sources/community/2026-12-08-geekpark-2027-personal-ai-notes" >}})）。
- Grok Bot、Manus Cue、Gemini Spark、Claude Duet、Instinct、WorkBuddy、Microsoft Autopilot、Poke、灵光：资料中没有专用硬件（各产品设备页或总览）；WorkBuddy 进入雷鸟 iO 眼镜、Flyme AIOS 是第三方设备接入，不是自有硬件。

**跟踪产品以外，硬件路线的前例多是反面。** 潮涌AI 写道，「AI硬件的坟场里躺着Humane和Rabbit，这条路比软件凶险得多」；它列出的 Friend 吊坠 2.0 定价 249 美元、一代只卖出几千台，而 YC 的 Moonshot Computer 想用 iPhone 上的纯软件做同样的「环境聆听」（[潮涌AI：全球 Top15]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}})）。Rabbit 已把重心延伸到新一代 OS3，用户可经网页或 r1 使用（[中国版 Muse 有多远]({{< relref "/docs/industry/sources/media/2026-11-01-china-muse-how-far-163" >}})）。国内的千问在云栖大会一次推出 AI 眼镜 N1 系列、QwenNote A2 录音卡、QwenNote Eva 桌面机器人和千问电脑等硬件（[雷科技：Muse 登上智能手表]({{< relref "/docs/industry/sources/media/2026-11-10-leikeji-muse-smartwatch" >}})）。

**硬件厂商对第三方智能体的态度并不一致。** 雷科技的观察是，态度取决于硬件厂商靠什么建立竞争优势：Even G2 眼镜可经自定义 Agent 配置连接 OpenClaw 等外部工具，Plaud 11 月推出 MCP 和 CLI 让 ChatGPT、Claude 读取授权的录音和摘要，同时推出自己的 Plaud Agent；千问、Meta 这类有完整 AI 生态的则更想保留主要入口（[雷科技：Muse 登上智能手表]({{< relref "/docs/industry/sources/media/2026-11-10-leikeji-muse-smartwatch" >}})）。它判断个人智能体越能跨设备，「用户就越不需要为了获得某种AI能力，专门购买一件新硬件」，只把 AI 助手装进新外壳的产品（如 AI 项链、胸针）受冲击更大，而录音收音、眼镜显示、手表健康监测这些硬件自身的价值不会消失（[雷科技：Muse 登上智能手表]({{< relref "/docs/industry/sources/media/2026-11-10-leikeji-muse-smartwatch" >}})）。硬件出身的创业者蒙莱特持相近看法：硬件「不应只是Agent的实体外壳」，应提供感知真实世界等纯软件难以提供的价值（[蒙莱特：7 月的主动式 Agent]({{< relref "/docs/industry/sources/community/2026-11-08-menglaite-july-personal-agent" >}})）。灵螺创新则称可穿戴与录音硬件不是配件生意，而是入口生意，这是推广自家产品的创业团队观点（[灵螺创新：Personal AI Center]({{< relref "/docs/industry/sources/community/2026-11-04-lingluo-personal-ai-center" >}})）。

**12 月：硬件兴趣转向采集上下文的设备。** Linkloud 对谈中，高宁称在湾区「做 Local Device 的硬件产品，好像已经成为讨论很多的一条主线」，做会议总结的项链、戒指拿到美国主流基金投资；袁晓辉转述硅谷孵化器的看法，「大家现在觉得 AI 软件的护城河太低了」，所以更看重硬件（[Linkloud Talk：硅谷 PA 见闻]({{< relref "/docs/industry/sources/community/2026-12-09-linkloud-talk-personal-agent-us" >}})）。极客公园的 PA 专场上，Monolith 的严宽认为权限本质是商业博弈，「手机权限很难拿，自己做硬件权限反而更好获得」；做智能戒指的 Alloop 吴昊称戒指 95% 以上用户睡觉都戴（智能手表不到一半），但全球手表手环每年出货约 2 亿台，有品牌的智能戒指不到 500 万台；听众作者的结论是上下文的最终获取还是要回归硬件（[平平平松：极客公园 PA 实录]({{< relref "/docs/industry/sources/community/2026-12-08-geekpark-2027-personal-ai-notes" >}})）。PersonalAgentEval 报告列出 Sandbar 的 Stream Ring、Plaud 的 NotePin S，称「这些设备把个人助手带出了手机屏幕」（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）。

推断：Charm 的定位与雷科技所说受冲击最大的一类（新外壳里的通用助手）有相似之处，差异只在随身独立联网和摄像头，12 月的评测结论与此一致；业内新的兴趣点在戒指、录音卡这类为智能体采集手机拿不到的上下文的设备，与 Charm 的方向不同；Meta 的硬件优势更可能来自眼镜这类已有销量的设备，以及把手表、Portal 等搁置产品重新串起来。其他厂商不做硬件，与它们的入口在 ChatGPT、Gemini、Microsoft 365 等已有平台里一致。

## 本地派：Agent 电脑、端侧优先与 Sovereign Agent

不走厂商云的方案要求用户自备一台常开的机器，这催生了为常驻智能体设计的硬件（运行环境一侧的比较见[运行环境]({{< relref "/analysis/runtime" >}})的「本机路线的另一面」）：

| 产品（均未跟踪） | 形态 | 端云分工 | 资料 |
| --- | --- | --- | --- |
| Oki Home | 为 Personal Agent 7×24 常驻设计的个人电脑，首发 1799 美元，上线 3 天首批预订售罄 | — | [甲子光年：是不是好生意]({{< relref "/docs/industry/sources/media/2026-10-26-jazzyear-personal-agent-business" >}}) |
| Zettlab Memo（吾云创新） | 独立设备，文件和企业数据留在本地，经飞书等入口接任务 | 大模型放云端，文件处理、搜索由本地小模型完成 | [硬氪：Agent 电脑硬件]({{< relref "/docs/industry/sources/media/2026-11-11-yingke-agent-computer-hardware" >}}) |
| Violoop | 经 HDMI、USB-C 取屏，用标准键鼠操作用户现有电脑，复用其软件和登录状态 | 计划约七成基础任务留在设备上、三成交给云端 | [硬氪：Agent 电脑硬件]({{< relref "/docs/industry/sources/media/2026-11-11-yingke-agent-computer-hardware" >}}) |
| Ghost | 放在家里的硬件盒子，内有 GPU 和内存，用手机控制，可打电话办事 | 资料全部保存在本地（高宁转述） | [Linkloud Talk：硅谷 PA 见闻]({{< relref "/docs/industry/sources/community/2026-12-09-linkloud-talk-personal-agent-us" >}}) |
| Pocket | 录音卡形态，比 PLAUD 厚两三倍，内含存储和 CPU | 会议纪要在本地生成，不放云端（高宁转述） | [Linkloud Talk：硅谷 PA 见闻]({{< relref "/docs/industry/sources/community/2026-12-09-linkloud-talk-personal-agent-us" >}}) |
| Perplexity Personal Computer | Mac、Windows 桌面应用，可访问本地文件和原生应用，推荐用 Mac mini 常开 | Mac 上用隐私闸门：本地模型处理私有文件和敏感步骤，云端模型负责规划、搜索和推理；本地处理不消耗 Computer 额度 | [九款个人智能体横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}}) |

硬氪认为两家创业公司的分工趋同，「端侧负责感知、数据、记忆、权限和一部分高频任务；云端负责更复杂、变化更快的推理」，并引一位投资人的话称这类产品「很大概率是过渡形态」（[硬氪：Agent 电脑硬件]({{< relref "/docs/industry/sources/media/2026-11-11-yingke-agent-computer-hardware" >}})）。成本也在把它们推向云端：硬氪引 IDC 称，受内存短缺影响 2026 年全球 PC 出货量将下降 11.3%、平均售价上升 18.3%，吾云创新因此把大模型转到云端、设备只留小模型（[硬氪：Agent 电脑硬件]({{< relref "/docs/industry/sources/media/2026-11-11-yingke-agent-computer-hardware" >}})）。Timeline 作者给出的本地模型门槛是 16 至 32 GB 的 Apple Silicon Mac 或 12 GB 以上显存的独立 GPU（[搭建个人助手六种方案]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}})）。

**主张端侧的理由主要是成本和数据归属。** 洞幺儿「更倾向于移动端原生、端侧优先」：通知里提取时间这类高频轻任务由设备上的小模型处理，复杂规划、跨平台交易、持续在线的任务调用云端，用户买手机时已承担部分硬件成本；他也承认端侧要算功耗和维护（[生活有变量：大厂的防守战]({{< relref "/docs/industry/sources/community/2026-10-30-shenghuoyoubianliang-big-tech-defense" >}})）。AIX财经转述投资人的判断，端云协同若成立，端侧模型和硬件成熟后手机厂商竞争力提升，但「发热、内存和本地模型能力仍是现实限制」（[AIX财经：共识还是泡沫]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})）。腾讯科技访谈中，连续创业者 Mingke 不愿把大量个人上下文放在某一家云端智能体里，设想先由用户自己「买一台Mac mini，部署模型、Agent框架和各种软件，自己管理上下文」，他称之为 Sovereign Agent，同时承认「Sovereign Agent不一定便宜，也不一定是所有人的选择」（[腾讯科技：PA 这次能成吗]({{< relref "/docs/industry/sources/media/2026-10-26-tencent-tech-can-it-work" >}})）。Linkloud 对谈中袁晓辉认为本地化和隐私是刚需，「未来可能每个人都有一个盒子，或者每个家庭有一个 Center」保存信息（[Linkloud Talk：硅谷 PA 见闻]({{< relref "/docs/industry/sources/community/2026-12-09-linkloud-talk-personal-agent-us" >}})）。Rework 则提醒，把本地运行当成安全是常见误区，文件访问范围广又没有沙箱的本地智能体同样有风险（[九款个人智能体横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}})）。36氪则从账单角度描述了转变：OpenClaw 时代智能体跑在用户电脑上，电费与硬件折旧由用户承担，云端常驻后账单回到 AI 厂商与云厂商（[ICT 厂商先赚到钱]({{< relref "/docs/industry/sources/media/2026-10-23-ict-vendors-profit-agent-wave-36kr" >}})）。

**端云协同的期待早于这一轮产品。** 2024 年 1 月 Yuanchun Li 等人的个人 LLM 智能体综述（作者含 vivo AI Lab）调研了 8 家公司的 25 位专家：88% 倾向边缘-云端协同，81.82% 对仅云端方案不满意，理由是延迟、隐私与成本；同时承认个人设备资源受限，端侧推理批量通常为 1、受内存带宽限制，数据完全留在本地「通常很困难，甚至不可能」。综述称华为、小米、OPPO、vivo 当时已把大模型集成到手机助手，部分用本地部署的轻量模型，但多只是把聊天界面简单集成进助理（[综述：个人 LLM 智能体]({{< relref "/docs/industry/sources/community/2024-01-10-personal-llm-agents-survey" >}})）。

推断：资料里的「端侧」讨论几乎都来自未跟踪的创业公司、投资人和评论者；12 个跟踪产品中没有一家公开端侧模型的分工；WorkBuddy 在用户电脑上执行，允许另接本地 Ollama 等自定义模型，但这是用户自选，不是产品设计的端云分工（[WorkBuddy：模型]({{< relref "/docs/workbuddy/analysis/models" >}})）。端云协同在跟踪产品里的实际形态，是上文的云端执行、用户电脑授权，而不是 2024 年综述里专家期待的本地推理；12 月新冒出的本地方案（家用盒子、本地生成纪要的录音卡）也都来自未跟踪的创业公司。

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
| 2026-11-28 | Dots 文档改为可连多台电脑、每个线程一次用一台 | [Dots：设备]({{< relref "/docs/dots/analysis/devices" >}}) |
| 2026-11-30 | Grok Bot 官方语音指南列出 CarPlay 与 Tesla | [Grok Bot：设备]({{< relref "/docs/grok-bot/analysis/devices" >}}) |
| 2026-12-01 至 12-03 | Muse Charm 在美国开售，12-03 进 Meta Lab 门店；Bosworth 称硬件「中心是 Muse」 | [Muse：设备]({{< relref "/docs/muse/analysis/devices" >}}) |
| 2026-12-02 | Dots 推向 Plus，官方列出 CarPlay 通话 | [Dots：设备]({{< relref "/docs/dots/analysis/devices" >}}) |
| 2026-12-03 | Flyme AIOS 推送，助手「工作模式」接入 WorkBuddy | [WorkBuddy：设备]({{< relref "/docs/workbuddy/analysis/devices" >}}) |
| 2026-12-04 | Grok Bot 的 iPhone 应用接入 Apple Health | [Grok Bot：设备]({{< relref "/docs/grok-bot/analysis/devices" >}}) |
| 2026-12-07 | Muse 支持 CarPlay；Charm 上 Meta 网店 | [Muse：设备]({{< relref "/docs/muse/analysis/devices" >}}) |
| 2026-12-08 | Grok Bot 审批文档写明本地执行规则与管理员封顶 | [Grok Bot：设备]({{< relref "/docs/grok-bot/analysis/devices" >}}) |
| 2026-12-09 | Codex CLI 公开提交出现终端里的 Dot（未宣布） | [Dots：设备]({{< relref "/docs/dots/analysis/devices" >}}) |
| 2026-12-10 | Grok Bot 上 Apple Watch；Claude Duet 推出 Mac 应用（computer use、只读文件夹、本机 Claude Code 会话）；Instinct 发布 Android 应用；HomeView 27.3 接入第三方 AI 应用 | [Grok Bot：设备]({{< relref "/docs/grok-bot/analysis/devices" >}})、[Claude Duet：运行环境]({{< relref "/docs/claude-duet/analysis/runtime" >}})、[Instinct：交互渠道]({{< relref "/docs/instinct/analysis/channels" >}})、[Muse：设备]({{< relref "/docs/muse/analysis/devices" >}}) |
| 2026-12-11 | 雷鸟 iO 发布会称已接入 WorkBuddy | [WorkBuddy：设备]({{< relref "/docs/workbuddy/analysis/devices" >}}) |

推断：9 月发布时，各家的终端基本是手机加网页或桌面；三个月里扩张沿两条线进行。一条是向下扎进用户自己的电脑（Grok Bot、Dots、Gemini Spark、Manus Cue，12 月加上 Claude Duet），换取登录状态、本地文件和不被拦截的出口；另一条是向外铺到手表、眼镜、车、家庭屏和专用硬件，Meta 走得最远，12 月 Grok Bot 跟进手表，车和家庭屏则由 Apple 统一开放给所有 AI 应用。国内多了第三条：经手机系统（Flyme AIOS、鸿蒙）和眼镜厂商（雷鸟）的合作进入设备。后一条线的价值取决于终端能否带来手机拿不到的上下文（摄像头、健康传感器、位置），而这部分在资料中仍以宣传和用户自建为主。

## 资料缺口

- Muse Charm 的销量与发货数量（Bosworth 只说首日超预期）；向 Muse 下单购买的买家实测（已有的都是门店购买）；美国以外的开售计划；12 个月后蜂窝套餐的价格（[Muse：设备]({{< relref "/docs/muse/analysis/devices" >}})）。
- 各家手机端权限的官方对照：Muse Android 默认授予通知权限的依据，Grok Bot `user-phone`、`user-device` 工具的具体能力（这份分类已从现行文档消失），Dots Android 深度集成是否上线。
- macOS 27.3 正式版之后，Muse、Gemini Spark、Claude Duet、Today 等 Mac 端本地能力的实际变化与厂商应对。
- 用户电脑作为执行端的独立实测：Dots 已有 PC Watch 等 12 月实测；Claude Duet 的 Mac computer use、Grok Bot 本地命令、Manus Cue「本地电脑」仍没有；Duet 在 Windows 上能否用本机能力。
- 手表、眼镜终端读取传感器（摄像头、健康数据）的方式与数据处理；Grok Bot 手表应用能否审批、看进度；三星 Gemini 眼镜发布后能否派任务；Muse 眼镜端在美国以外的开放时间。
- 跟踪产品是否有端侧模型或本地推理的分工：资料中没有任何一家公开；OpenAI 硬件计划与 Dots 的关系只有 Altman 的拒答。
- 国内产品与手机、设备厂商的合作：WorkBuddy 的鸿蒙、Flyme AIOS、雷鸟 iO 接入的深度与可用范围（Flyme、雷鸟只有合作方口径）；Today 与投资方传音控股是否有硬件合作；42 号文落地后各家手机端能力的变化。

## 主要资料

本页的产品事实取自各产品的设备页（Muse、Dots、Grok Bot、Manus Cue、Today、Gemini Spark、WorkBuddy）和其余 5 个产品的总览或相关主题页（Claude Duet 运行环境、Instinct 交互渠道）；下面只列直接引用的 industry 资料。

- 媒体：[雷科技：Muse 登上智能手表]({{< relref "/docs/industry/sources/media/2026-11-10-leikeji-muse-smartwatch" >}})（Muse 手表与硬件厂商的态度）、[硬氪：Agent 电脑硬件]({{< relref "/docs/industry/sources/media/2026-11-11-yingke-agent-computer-hardware" >}})（Agent 电脑与端云分工）、[甲子光年：是不是好生意]({{< relref "/docs/industry/sources/media/2026-10-26-jazzyear-personal-agent-business" >}})（云端虚拟机的由来、Oki Home、软硬一体的观点）、[中国版 Muse 有多远]({{< relref "/docs/industry/sources/media/2026-11-01-china-muse-how-far-163" >}})（豆包手机拒绝名单、Rabbit、Qwen Intelligence）、[AIX财经：共识还是泡沫]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})（终端厂商与端云协同）、[Z Finance：齐俊元与伪命题]({{< relref "/docs/industry/sources/media/2026-10-21-zfinance-qi-junyuan-today" >}})（操作系统厂商的优势）、[腾讯科技：PA 这次能成吗]({{< relref "/docs/industry/sources/media/2026-10-26-tencent-tech-can-it-work" >}})（主权智能体）、[ICT 厂商先赚到钱]({{< relref "/docs/industry/sources/media/2026-10-23-ict-vendors-profit-agent-wave-36kr" >}})（算力账单的归属）、[Muse 替代品对照]({{< relref "/docs/industry/sources/media/2026-11-25-meta-muse-alternatives-9-agents" >}})（云端为主、本地可选的对照）、[Dots 与 Muse 横评]({{< relref "/docs/industry/sources/media/2026-10-27-datacamp-dots-vs-muse" >}})、[Tom's Guide：Muse 与 Dots]({{< relref "/docs/industry/sources/media/2026-09-30-tomsguide-muse-vs-dots" >}})（Muse 与 Dots 的终端对比）。
- 社区：[生活有变量：大厂的防守战]({{< relref "/docs/industry/sources/community/2026-10-30-shenghuoyoubianliang-big-tech-defense" >}})（入口与执行分开、端侧优先）、[七款智能体对照]({{< relref "/docs/industry/sources/community/2026-11-29-grok-bot-muse-openclaw-dots-best-ai-agent" >}})（厂商云与自有硬件的划分）、[潮涌AI：全球 Top15]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}})（AI 硬件的前例）、[搭建个人助手六种方案]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}})（本地模型的硬件门槛）、[蒙莱特：7 月的主动式 Agent]({{< relref "/docs/industry/sources/community/2026-11-08-menglaite-july-personal-agent" >}})、[灵螺创新：Personal AI Center]({{< relref "/docs/industry/sources/community/2026-11-04-lingluo-personal-ai-center" >}})（硬件创业者的观点）。
- 2026-12-15 增量：[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})（终端形态、Apple 的系统优势、可穿戴调查、Gemini 眼镜）、[Linkloud Talk：硅谷 PA 见闻]({{< relref "/docs/industry/sources/community/2026-12-09-linkloud-talk-personal-agent-us" >}})（湾区 Local Device 硬件、Ghost、Pocket、本地化）、[平平平松：极客公园 PA 实录]({{< relref "/docs/industry/sources/community/2026-12-08-geekpark-2027-personal-ai-notes" >}})（硬件与权限、智能戒指、全家桶）、[腾讯字节阿里争个人智能体]({{< relref "/docs/industry/sources/media/2026-12-05-techstar-office-agent-personal-agent" >}})（Charm 与国内大厂跟进）、[Muse 平台守卫战]({{< relref "/docs/industry/sources/media/2026-12-10-muse-platform-guard-wars" >}})（Muse 未接系统连动、Apple 的新接口、2027 年两条路线）、[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})（42 号文、166 款拒绝名单、华为小艺）、[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})（小豆的手机权限）、[OpenClaw 网关架构]({{< relref "/docs/industry/sources/official/2026-10-24-openclaw-gateway-architecture" >}})（OpenClaw 节点与设备配对）、[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})（手机指挥电脑实测）、[九款个人智能体横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}})、[十款常驻智能体对照]({{< relref "/docs/industry/sources/community/2026-12-03-beyond-chatbot-always-on-agents" >}})、[13 款助手对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}})、[史旺基九款代理比較]({{< relref "/docs/industry/sources/community/2026-12-10-swanky-personal-agents-compared" >}})（执行位置的四种划分）、[综述：个人 LLM 智能体]({{< relref "/docs/industry/sources/community/2024-01-10-personal-llm-agents-survey" >}})（2024 年综述的端云协同调研）。
