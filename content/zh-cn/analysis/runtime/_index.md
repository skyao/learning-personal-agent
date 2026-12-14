---
title: "运行环境"
linkTitle: "运行环境"
weight: 10
analyzedAt: 2026-12-14
products: [muse, dots, claude-duet, grok-bot, manus-cue, lingguang, today, gemini-spark, instinct, workbuddy, microsoft-autopilot, poke]
description: >
  12 个产品中 10 个以厂商的云端环境为主，WorkBuddy 以用户电脑为主，Poke 没有资料。分歧在三处：环境按用户、按智能体还是按资源池分配；智能体与凭据是否分在隔离边界两侧；网页操作走云端浏览器还是借用户自己的浏览器。「全天候在线」落到实现上普遍是状态常驻、计算按需唤醒。规格、并发、超时大多不公开，截至 2026-12-14 只有 Gemini Spark 公布了并发上限；12 月第一次有了多家同法量测的规格对照。
---

## 概要

- **云端为主，本机补位。** Muse、Dots、Claude Duet、Grok Bot、Manus Cue、灵光、Today、Gemini Spark、Instinct、Microsoft Autopilot 都让智能体在厂商的云端环境里工作，用户关机后仍可继续；WorkBuddy 是桌面客户端，任务在用户电脑上执行，电脑离线即中断。9 月以后，云端产品陆续加了本机执行面（Muse 的 Chrome 扩展与 Mac 应用、Gemini Spark 的 Mac computer use、Dots 可连接的电脑〔11-28 起可连多台〕、Today 的 macOS 客户端与 Chrome 插件，以及 12-10 起 Claude Duet 的 Mac computer use 与本机 Claude Code 会话），WorkBuddy 则反向加了云电脑（BETA），两条路线在向云端为主、本机补位的混合结构靠拢。
- **分配单位有三种，「每个智能体一台电脑」常是营销说法。** 按用户分配的有 Muse、Grok Bot、Gemini Spark；Grok Bot 早期称「Bot 有自己的计算机」，10 月以后的文档改为计算机属于用户账户，同一用户的 Bot 共享文件、Cookie 和凭据。按智能体分配的有 Dots（每个 dot 一台）和 Microsoft Autopilot（每个 Autopilot 一个隔离容器）；Manus Cue 官方称每个智能体一台，有用户称实际共用一台。灵光明确说「独立云主机」不等于独占物理服务器，底层按资源池调度。
- **「常驻」的是状态，不是计算。** 用户实测 Muse 的虚拟机空闲几分钟到几十分钟就被回收，靠一块加密用户卷延续状态；Grok Bot 的计算机空闲休眠、按需唤醒；灵光 CTO 称后台可以「削峰填谷」；Instinct 把后台任务推迟到低谷时段批处理；有用户观测到 Claude Duet 的虚拟机按每条消息启动。Anthropic 11-13 的工程文章与 LangChain 12-08 的白皮书都把这一点写成了设计原则：智能体循环与沙箱分开，大部分时间休眠，被事件唤醒后执行一次运行再保存状态；Grok Bot 12-10 版官方文档也写明了框架在服务器、计算机按工具调用唤醒。
- **隔离的共同做法是把智能体关在里面、把凭据放在外面。** Muse 的凭证代理与出站检查在容器之外，Microsoft Autopilot 把运行 OpenClaw 的容器「视为不可信」、容器里不放凭据，Claude Duet 把浏览器放在另一台虚拟机上，Dots 的审查控制放在 dot 改不了的地方。边界本身仍有公开的弱点：Grok Bot 有容器逃逸到虚拟机 root 的报告，Muse 有内核逃逸后绕过出站检查的研究。
- **云端浏览器普遍被网站识别和拦截，各家转向用户自己的浏览器。** 据 DataDome 统计，99.3% 的 Muse 请求来自云与 CDN 网段；灵光在淘宝、Gemini Spark 在 Amazon、Manus Cue 在异地出口 IP 上都遇到阻碍，12 月 Muse 在 Amazon.co.jp、Target 也被拦。应对主要有两种：借用户已登录的浏览器（Muse、Gemini Spark、Today、Dots、Autopilot 的 Edge 模式），或公开表明身份（Claude Duet 发布 `Claude-Agent` 标记与 IP 列表，已有网站选择阻止它；Grok Bot 用 Web Bot Auth 签名）。另有企业专用出口 IP（Grok Bot）和把高频查询改走数据接口（Manus Cue）两种补充做法。
- **查看与接管趋于开放。** 12-10 Claude Duet 退出研究预览时补上了观看与接管浏览器，此前它是唯一不能接管的产品；接管的边界写得很细：接管期间 Claude 不看页面，交还后它能读到用户留下的内容。
- **成本与限制大多不公开，第三方估算差一个数量级。** 只有 Gemini Spark 公布了并发上限（同时 15 个任务）。规格全部来自用户实测：12 月两位作者用同样的命令量了 Muse、Dots、Claude Duet、Grok Bot，Dots 两份一致（9 个 CPU、9.7 GiB），Muse 两份不一致（1.5 核对 4 vCPU），与 10 月的实测也不同。第三方对单用户环境成本的估算从每月几美元到几十美元不等，分歧主要在是否假设环境 24 小时常驻。

## 各家做法对照

| 产品 | 执行位置 | 分配单位 | 持久与休眠 | 用户能否查看、接管 | 详见 |
| --- | --- | --- | --- | --- | --- |
| Muse | 云端 Linux 虚拟机，智能体在其内的容器中；另有 Chrome 扩展、Mac 应用；12 月起可选 Confidential VM | 每用户一台 | 加密用户卷持久（10 月实测约 100 GB；12 月一份实测家目录 150 GiB，另一份测得含加密 /home 的可写区 250 GB）；10 月实测空闲 3–28 分钟被回收，12 月另一实测为每数小时更换一次 | 可看、可接管浏览器、可导出根文件系统 | [Muse：运行环境]({{< relref "/docs/muse/analysis/runtime" >}}) |
| Dots | 云端计算机（与 ChatGPT Work 同一基础设施，社区实测为 Kata 轻量虚拟机中的容器）；11-28 起可连接一台或多台用户电脑；可委派 Work、Codex | 每个 dot 一台 | 会话之间保留快照，文件与登录保留；社区实测虚拟机保持运行、每次执行重建容器；删除、重置即删除计算机 | 可打开查看、接管再交还；12 月起可在对话里实时跟看 | [Dots：运行环境]({{< relref "/docs/dots/analysis/runtime" >}}) |
| Claude Duet | 云端计算机（社区观测为 Firecracker 系小型虚拟机），浏览器在另一台专用虚拟机上；12-10 起可经 Mac 应用的 computer use 或用户电脑上的 Claude Code 会话在本机工作 | 未公布 | 未公布；社区观测按每条消息启动、磁盘文件保留，另有用户称不活动一段时间后环境被清掉 | 12-10 前不能；12-10 起可观看、接管浏览器 | [Claude Duet：运行环境]({{< relref "/docs/claude-duet/analysis/runtime" >}}) |
| Grok Bot | SpaceXSI 云（12-10 前文档写作 Cursor 云）上的 Firecracker 微虚拟机（美国），智能体框架在服务器一侧；可经桌面应用在用户本机执行 | 每用户一台，同用户的 Bot 共享；Team Bot 另有共享计算机 | 空闲休眠，下一次工具调用时唤醒；文件、浏览器状态、登录保留，自装软件包不保留；Enterprise 可设 30–365 天无人使用即删除 | 每个 Bot 有自己的屏幕，可打开预览 | [Grok Bot：运行环境]({{< relref "/docs/grok-bot/analysis/runtime" >}}) |
| Manus Cue | 云端 Ubuntu 虚拟机（用户实测），配置因人而异 | 官方称每个智能体一台；有用户称共用一台 | 据转述，最后一次活动后免费版保留 7 天、付费版 21 天 | 可看画面、进终端、接管浏览器 | [Manus Cue：运行环境]({{< relref "/docs/manus-cue/analysis/runtime" >}}) |
| 灵光 | 「独立的云端实例」，加手机本机能力 | 按用户隔离，底层资源池调度，不独占物理机 | 可在合适时机唤醒，未公布规则 | 资料没有说明 | [灵光：运行环境]({{< relref "/docs/lingguang/analysis/runtime" >}}) |
| Today | 「始终在线的云计算机」，加 macOS 客户端与 Chrome 插件 | 创始人称为每个用户提供电脑、浏览器、运行环境和电话管线 | 未说明 | 资料没有说明 | [Today：运行环境]({{< relref "/docs/today/analysis/runtime" >}}) |
| Gemini Spark | Agent Compute Engine 上每账号一台硬件隔离虚拟机；远程浏览器或用户桌面上的 Chrome；Mac computer use | 每账号一台，所有任务共用一台远程计算机 | 部分数据定时过期、部分保留到删除；关闭网络访问即删除文件和工具 | 可查看已执行代码的快照；远程浏览器遇登录暂停、等用户接管 | [Gemini Spark：运行环境]({{< relref "/docs/gemini-spark/analysis/runtime" >}}) |
| Instinct | Instinct 服务器上的云端电脑，受托任务在 E2B 的 Firecracker 微虚拟机里（第三方拆解），浏览器用租用的云端浏览器；用户设备上没有执行组件 | 创始人称每个智能体一台 | 未说明 | 资料没有说明 | [Instinct：运行环境]({{< relref "/docs/instinct/analysis/runtime" >}}) |
| WorkBuddy | 用户的 macOS、Windows 电脑；云电脑（BETA）为第二个运行位置，12-08 起移动端 App 可选「云端工作」或「连接电脑」 | 用户本机 | 电脑休眠、断网、关客户端即中断 | 本机 | [WorkBuddy：运行环境]({{< relref "/docs/workbuddy/analysis/runtime" >}}) |
| Microsoft Autopilot | 微软托管云中的「远程计算机」，核心智能体在隔离容器里，用户实测工作区路径仍是 `~/.openclaw/workspace`；Edge 浏览器模式是唯一本机触点 | 每个 Autopilot 一个容器 | 未公布 | 资料没有说明 | [Microsoft Autopilot：运行环境]({{< relref "/docs/microsoft-autopilot/analysis/runtime" >}}) |
| Poke | 资料没有说明 | — | — | — | [Poke：产品总览]({{< relref "/docs/poke/analysis" >}}) |

## 云端、本机与混合

业内文章普遍以「电脑在哪里」划分产品。[AI问消：Agent 家谱与选购]({{< relref "/docs/industry/sources/community/2026-11-09-aiwenxiao-personal-agent-family-tree" >}}) 和 [湾区OPC指南：怎么选]({{< relref "/docs/industry/sources/community/2026-10-23-wanqu-opc-how-to-choose" >}}) 把 OpenClaw、Hermes 这类跑在用户电脑上的称为「广义」Personal Agent，把厂商为每个用户分配一台云端电脑的称为「狭义」Personal Agent，「差别就在电脑跑哪儿——一个云端，一个本地」；[七款智能体对照]({{< relref "/docs/industry/sources/community/2026-11-29-grok-bot-muse-openclaw-dots-best-ai-agent" >}}) 的作者用「智能体跑在谁的电脑上：厂商的云，还是你掌控的硬件」作为第一条分类标准；[六款主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}}) 把产品分成托管型和自托管型，托管型合盖仍工作，自托管型只在网关运行时工作。[ICT 厂商先赚到钱]({{< relref "/docs/industry/sources/media/2026-10-23-ict-vendors-profit-agent-wave-36kr" >}}) 把这条线放进产品演变里：年初 OpenClaw 跑在用户电脑上，「电费与硬件折旧由用户默默承担」；秋季的云端常驻产品把账单「整体搬回了 AI 厂商与云厂商的资产负债表」。

12 月的横评在这条线上分得更细，但分法不一：[史旺基九款代理比較]({{< relref "/docs/industry/sources/community/2026-12-10-swanky-personal-agents-compared" >}}) 按「工作在谁的电脑上跑」分四类，把 Muse、Dots、Grok Bot 归为厂商给一台云端电脑，Gemini Spark 归为长在已订阅助理里，Poke 单列为住在消息应用里；[九款个人智能体横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}}) 分本地自托管、托管云、混合三种，认为本地给控制权但配置出错时波及面更大，混合意味着碰本地文件的部分仍要桌面开机；[十款常驻智能体对照]({{< relref "/docs/industry/sources/community/2026-12-03-beyond-chatbot-always-on-agents" >}}) 排出一条五档谱系，把 Claude Duet、Manus Cue 列为纯云端，Dots、Grok Bot、Muse、Gemini 列为云优先兼及本地。最后这份核查于 12-04，Duet 12-10 接上用户电脑后已不再是纯云端。

按这条线看 12 个产品，WorkBuddy 是唯一以用户电脑为主的：经手机或即时通讯软件发起的任务也在用户电脑上执行，官方给的办法是开启锁屏运行或准备一台常开的主机（[WorkBuddy：运行环境]({{< relref "/docs/workbuddy/analysis/runtime" >}})）。第三方据此把它归为「桌面端 Agent」，与有自己云端电脑的产品区分开。

但单纯的「云端 vs 本机」已不足以描述 12 月的状态。云端产品陆续加了本机执行面：

| 产品 | 本机执行面 | 时间 |
| --- | --- | --- |
| Muse | Mac 应用在本机读取文件和 Messages；Chrome 扩展在用户浏览器的专属标签组里操作 | 扩展 11-13 上架、11-20 正式宣布 |
| Dots | 可选连接个人电脑，须在该电脑的 ChatGPT 桌面应用中允许，默认关闭；起初一次只能连一台，之后可连多台、每个线程一次用一台 | 发布即有；多台自 11-28 版文档 |
| Claude Duet | Mac 应用的 computer use（beta、默认关闭）与只读文件夹；可在用户电脑上启动 Claude Code 会话 | 12-10 退出研究预览时 |
| Grok Bot | 经桌面应用在用户 Mac、Windows 本机运行命令、读文件，本机执行另有三档审批策略 | 文档 10 月已有 |
| Gemini Spark | 用户桌面 Chrome；Mac 应用的 computer use 在隔离的后台窗口里操作本机 | Mac computer use 11-19 起 |
| Today | macOS 客户端读屏、操作没有 API 的应用、跑 Shell 脚本；Chrome 插件在已登录网站里操作 | 团队称从一开始按 OS Agent 设计 |
| 灵光 | 读短信、设闹钟等走手机本机能力，11-20 起经快捷指令扩展 | — |
| Microsoft Autopilot | 目前只有 Edge 浏览器模式；Windows PC 上的「电脑使用」与「混合智能」在路线图上 | 截至 12-03 未上线 |

反方向的是 WorkBuddy：截至 11-23 的帮助页，任务可以选「云电脑」或「这台电脑」两个运行位置，但云电脑用不了专家团、依赖本地环境的套件技能和仅本地可用的连接器；12-08 版接入指南在页首推荐移动端 App，App 有「云端工作」和「连接电脑」两种模式；5.13.0（12-09，灰度中）新增云端任务创建时选择分组，同版修复长任务调用超过 60 秒必定失败、云任务网络波动断连后卡住等问题（[WorkBuddy：运行环境]({{< relref "/docs/workbuddy/analysis/runtime" >}})）。国内办公 Agent 之间也按这条线分化：[千问办公产品分析]({{< relref "/docs/industry/sources/community/2026-12-10-qwenwork-organizational-path" >}}) 的作者称「WorkBuddy 以桌面执行为主、移动端做接续，豆包工作以云电脑跑长任务，千问办公则把云端作为默认执行层」。Instinct 是例外：截至 12-13 的资料，用户设备上没有执行任务的组件，12 月推出的 Android、iOS 应用和 Google Messages 渠道只是入口（[Instinct：运行环境]({{< relref "/docs/instinct/analysis/runtime" >}})）。Claude Duet 在研究预览期间也看不到用户电脑上的文件，12-10 起才正式接到用户电脑（[Claude Duet：运行环境]({{< relref "/docs/claude-duet/analysis/runtime" >}})）。

Today 创始人齐俊元 12-06 在极客公园创新大会上给出了反方向的理由：个人助理主要在手机上交互，不能让用户自己准备环境，同类的本地方案要电脑 24 小时开着，所以整套放在云上，由云上 Infra 为每个用户提供电脑、浏览器、运行环境和电话管线（[Today：运行环境]({{< relref "/docs/today/analysis/runtime" >}})）。

[亨利笔记：AI 的云端身体]({{< relref "/docs/industry/sources/community/2026-10-08-henry-chatgpt-to-muse-cloud-body" >}}) 的作者预测未来「不是『云端 vs 本地』，而是混合 Agent」：云端放规划、记忆、调度，本地放私有文件、本地环境和敏感数据。[飞雪谈AI：对比分析与趋势]({{< relref "/docs/industry/sources/community/2026-10-16-feixue-personal-agent-comparison" >}}) 的判断相近，同时指出当前云电脑与本地设备割裂、传文件和同步状态都麻烦。[海外独角兽：PA 社群讨论]({{< relref "/docs/industry/sources/community/2026-10-23-haiwaidujiaoshou-discussion" >}}) 的社群讨论认为面向大众的服务仍会以云端为主，数据敏感的人群选本地方案，两者长期并存。

推断：本机执行面的扩张有两个直接原因，都来自资料。一是云端浏览器在网站面前受阻（见下文「网页操作」一节），借用户已登录的浏览器可以绕开；二是部分数据只在用户设备上，如 Muse 的 Mac 应用读 Messages、Today 读 Apple Health。代价是用户关机也能继续这一点只对云端那部分成立：Today 的能力页写明，依赖本地设备、文件或权限的任务仍可能要求设备在线（[Today：运行环境]({{< relref "/docs/today/analysis/runtime" >}})）。12 月的实测把这一点测得更具体：PC Watch 断开电脑网络后，Dots 回答电脑离线、无法打开文件，恢复联网后也没有自动补做；Claude Duet 报「会话未连接」，恢复后同样不自动执行，而且只能接续自己开的会话；另一位作者让 Duet 自述，它不能把工作交给睡眠中的电脑，定期执行也不能发起电脑端作业（[Dots：运行环境]({{< relref "/docs/dots/analysis/runtime" >}})、[Claude Duet：运行环境]({{< relref "/docs/claude-duet/analysis/runtime" >}})）。

## 分配单位：每用户、每智能体、资源池

「每个用户（或智能体）一台电脑」是多数产品的宣传口径，资料揭示的实际分配粒度并不一致：

- **每用户一台。** Muse 官方称每个用户一台专用 Linux 虚拟机（[Muse：运行环境]({{< relref "/docs/muse/analysis/runtime" >}})）。Gemini Spark 11-17 起的官方说法是「专属于你的账号、从不与其他用户共享的硬件隔离虚拟机」，帮助页写明所有任务共用同一台远程计算机（[Gemini Spark：运行环境]({{< relref "/docs/gemini-spark/analysis/runtime" >}})）。Grok Bot 的文档写明计算机「分配给你这个用户账号，而不是某个单独的 Bot」，同一用户内部「Bot 隔离的是个性和工作区，而不是计算」，屏幕「不是安全边界」；需要独立凭据的工作负载，官方给的办法是另设一个用户账号；12-10 版常见问题写作「不要把不同的 Bot 用作安全边界」（[Grok Bot：运行环境]({{< relref "/docs/grok-bot/analysis/runtime" >}})）。Today 创始人 12-06 称云上 Infra 为每个用户提供电脑和运行环境，没有给出隔离方式（[Today：运行环境]({{< relref "/docs/today/analysis/runtime" >}})）。
- **每智能体一台。** Dots 官方称每个 dot 在自己的云端计算机上工作（[Dots：运行环境]({{< relref "/docs/dots/analysis/runtime" >}})）；Microsoft Autopilot 的 Ignite 专场称每个 Autopilot 一个隔离容器（[Microsoft Autopilot：运行环境]({{< relref "/docs/microsoft-autopilot/analysis/runtime" >}})）；Instinct 创始人称每个智能体有自己的云端电脑（[Instinct：运行环境]({{< relref "/docs/instinct/analysis/runtime" >}})）。Manus Cue 的发布文和设置页都写每个智能体有自己的电脑，但有用户实测称各智能体的邮箱和电话分开，「电脑确实共用一台」（[Manus Cue：运行环境]({{< relref "/docs/manus-cue/analysis/runtime" >}})）。
- **资源池。** 灵光是唯一正面说明这一点的：晚点聊节目附录称「独立云主机」主要强调不同用户的任务与数据相互隔离，「并不意味着每位用户独占一台物理服务器」（[灵光：运行环境]({{< relref "/docs/lingguang/analysis/runtime" >}})）。

宣传与文档的差距在 Grok Bot 上最明显。发布稿和 9 月的设计文章写「Bot 有自己的计算机」，10 月以后的文档改为按用户分配；截至 11-21 两种说法仍并存于官方页面，[13 款助手对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}}) 核对后「以文档为准」。一部分社区资料沿用旧说法，如 [Archieli：Grok Bot 新工作模式]({{< relref "/docs/industry/sources/community/2026-11-11-archieli-grok-bot-work-mode" >}}) 称「每一个bot都配备了一台云主机」。12 月的第三方资料大多改按共用来写，并把它当作取舍：可以在 Bot 之间直接交接工作，代价是 Bot 之间没有安全隔离；但 TestingCatalog 12-11 的报道仍写每个 Bot 在自己的云计算机上工作（[Grok Bot：运行环境]({{< relref "/docs/grok-bot/analysis/runtime" >}})）。同样，[iThome：五款主动型 Agent 比较]({{< relref "/docs/industry/sources/media/2026-10-02-ithome-five-proactive-agents" >}}) 称 Gemini Spark「每項任務進入全新、嚴格隔離的暫時性VM」，与 11 月帮助页「所有任务共用同一台远程计算机」不一致；iThome 写于 10-01，早于官方首次说明运行环境（11-17）。12 月的第三方对照大多改用每账号口径，只有 [Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})（12-02）仍称 Spark「每个任务启动一台临时 VM」，没有注明出处（[Gemini Spark：运行环境]({{< relref "/docs/gemini-spark/analysis/runtime" >}})）。

社区对分配粒度的评价集中在 Grok Bot。[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}}) 写「多个 Bot 并不等于多个安全区域」，[六款主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}}) 称如果工作流需要隔离，Grok Bot 不是正确选择，同文认为 Muse 每用户一台虚拟机加 Sentinel 的设计「在纸面上是托管方案中最安全的选择」。用户侧的报告是 Bot 多了会变慢、6 个 Bot 并行时浏览器配置文件重置（个案，见 [Grok Bot：运行环境]({{< relref "/docs/grok-bot/analysis/runtime" >}})）。

推断：按用户分配与按智能体分配的差别，在单智能体产品（Muse、Gemini Spark、灵光、Today）上不明显，在支持多个智能体的产品（Grok Bot 最多约 50 个 Bot、Manus Cue、Dots）上直接决定凭据能否隔离。[PM九筒：系列 01 篇]({{< relref "/docs/industry/sources/community/2026-10-28-pmjiutong-what-is-personal-agent" >}}) 的作者从成本角度解释了这一取舍：企业里一个团队可以共用一台云端虚拟机，个人生活助理使用频率不高却要独占一套隔离环境，平摊到每个用户的成本更高；[海外独角兽：PA 社群讨论]({{< relref "/docs/industry/sources/community/2026-10-23-haiwaidujiaoshou-discussion" >}}) 的社群讨论举的例子是 20 人的财务团队可以共用一台虚拟机。

## 「全天候在线」：状态常驻，计算按需

几乎所有云端产品都宣传 7×24 小时在线，资料显示的实现却是计算按需拉起：

| 产品 | 实际的生命周期 | 证据类型 |
| --- | --- | --- |
| Muse | 空闲约 3 到 28 分钟被回收，空闲 1 小时或隔夜必被回收；两天内换了 9 台虚拟机；跨机器延续的只有约 100 GB 的加密用户卷；新版本发布时换一台新机器，中断约 40 秒；12 月 Qiita 作者的实测则是虚拟机持续运行、每数小时更换一次，两者的观测条件都没写全 | 用户实测、第三方拆解 |
| Grok Bot | 12-10 版官方安全总览写明智能体框架在计算机之外的服务器上运行，「空闲的计算机休眠，在下一次工具调用时唤醒」；点开预览、来电也可唤醒；11 月的社区拆解更早称决策循环是服务器上的持久化工作流，虚拟机「只是一双手」 | 官方文档、社区拆解 |
| Claude Duet | Qiita 作者 12-03 观测到虚拟机按每条消息启动，约 3 秒后开始执行，磁盘文件保留；另有用户让 Duet 自测，称工作环境在一段时间不活动后被清掉 | 用户观测 |
| 灵光 | CTO 林怿称用户感到「始终在线」不代表后台一直运行，可以在合适时机唤醒、削峰填谷 | 访谈 |
| Instinct | 据 Z Finance 整理的访谈，后台任务推迟到低谷时段用空闲集群或点存（spot）算力批处理，创始人称吞吐提高 3 到 8 倍 | 访谈转述 |
| Manus Cue | 据转述，云沙箱数据在最后一次活动后，免费版最多保留 7 天、付费版 21 天 | 转述帮助中心 |
| Dots | 会话之间保留快照，磁盘保留文件和浏览器状态；快照保留期限按工作区类型不同；Qiita 作者观测到虚拟机保持运行、每次执行重建容器，只有 /workspace 可写并跨容器保留 | 官方文档、用户观测 |

详见各产品页：[Muse：运行环境]({{< relref "/docs/muse/analysis/runtime" >}})、[Grok Bot：运行环境]({{< relref "/docs/grok-bot/analysis/runtime" >}})、[灵光：运行环境]({{< relref "/docs/lingguang/analysis/runtime" >}})、[Instinct：运行环境]({{< relref "/docs/instinct/analysis/runtime" >}})。

Anthropic 11-13 的工程文章把这一模式写成了设计原则：全天候智能体「实际上并不是『始终在线』的」，大部分时间在休眠，被事件唤醒后在会话中执行一次运行，结束时保存发生的事；记忆应映射到寿命长于工作进程的持久化存储，每个用户一个事件收件箱，同一收件箱同一时间只应有一个活跃的工作进程（[Anthropic：全天候智能体]({{< relref "/docs/industry/sources/official/2026-11-13-building-always-on-agents" >}})）。文章还介绍了 Claude Managed Agents 把运行框架、沙箱、会话日志分开的做法：沙箱失败可以另配一个，框架失败可以从日志的最后一个事件恢复。[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}}) 与 [鸿煊：PA 的工程内核]({{< relref "/docs/industry/sources/community/2026-11-07-hongxuan-engineering-core" >}}) 的说法相同：全天候 Agent「的本质是运行时的变化」，任务、记忆、权限、凭证、触发条件和已发出的动作被放到会话之外，触发器是「控制环」而非定时器，只有条件满足才唤醒云电脑执行一次。

12 月又有两份资料把这一模式讲成通用架构。LangChain 12-08 的白皮书称，现代智能体平台把智能体循环与运行代码的沙箱分开（文中称 Anthropic 把这种模式叫作把「大脑」与「手」分开），沙箱崩溃不会抹掉持久状态；它自家的沙箱按需启动、空闲休眠，从装好软件包的快照快速启动，每个线程一个沙箱；智能体等待人工审批时「不占用任何活跃算力，只保留持久化状态」（[构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})，厂商视角）。Qiita 作者把「常驻」拆成三层：下一次对话仍有记忆、能等待预定事项与事件、操作系统与进程保持运行，并指出前两层不必依赖第三层，Duet 正是一边按每条消息启停虚拟机、一边把记忆放在外部（[三产品技术比较]({{< relref "/docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison" >}})）。同一作者提醒，Duet 约 3 秒是首条命令看到的运行时间、Muse 约 39 秒是虚拟机更换的观测值，两个数字的测量区间不同，不能互相比较。

跟踪产品里，这一年的变化是这种分工从社区拆解走到了官方文档：Grok Bot 12-10 版安全总览写明智能体框架在服务器上运行、计算机在下一次工具调用时唤醒；v1.11.1（12-11）又让私人技能和例程在计算机无响应时从服务器加载（[Grok Bot：运行环境]({{< relref "/docs/grok-bot/analysis/runtime" >}})）。

这一架构的底层件已有现成供应商。E2B 2025 年的客户案例称，Manus 先试了 Docker，因启动要 10 到 20 秒、缺少完整操作系统功能而改用 E2B，底层是 Firecracker 微虚拟机，约 150 毫秒启动，每个用户一个独立实例，付费用户的沙箱信息最长保存 14 天（[E2B：Manus 的虚拟电脑]({{< relref "/docs/industry/sources/official/2025-05-06-e2b-manus-virtual-computers" >}})，供应商自述）。跟踪产品中，Instinct 的受托任务据第三方拆解在 E2B 的 Firecracker 微虚拟机里运行（[Instinct：运行环境]({{< relref "/docs/instinct/analysis/runtime" >}})）；Manus Cue 官方称构建在与 Manus 相同的基础设施上，资料没有说明现在是否仍用 E2B（[Manus Cue：运行环境]({{< relref "/docs/manus-cue/analysis/runtime" >}})）。

什么随状态保留、什么不保留，各家不同：

- Grok Bot 保留文件、浏览器状态和受支持的登录，对话历史存在计算机之外；`node_modules`、Python 虚拟环境和手动安装的软件包在计算机更新后不保留（[Grok Bot：运行环境]({{< relref "/docs/grok-bot/analysis/runtime" >}})）。
- Muse 的拆解显示，智能体安装的软件包记成清单、在新机器上重放，所以能跨替换保留（[Muse：运行环境]({{< relref "/docs/muse/analysis/runtime" >}})）。
- Gemini Spark 的远程计算机保存工具、个人配置、登录令牌、命令历史和文件，部分在设定时间后过期；关闭网络访问会立即删除其中的文件和工具（[Gemini Spark：运行环境]({{< relref "/docs/gemini-spark/analysis/runtime" >}})）。
- Dots 删除或重置 dot 时删除计算机，dot 创建的文件、Codex 会话和对话单独存储，不随之删除（[Dots：运行环境]({{< relref "/docs/dots/analysis/runtime" >}})）。

推断：「状态常驻、计算按需」是在每用户一台环境的前提下控制成本的主要办法，代价是冷启动延迟和对空闲判定的依赖。[ICT 厂商先赚到钱]({{< relref "/docs/industry/sources/media/2026-10-23-ict-vendors-profit-agent-wave-36kr" >}}) 的作者认为，单机能塞下多少沙箱、休眠后多快能唤醒，直接决定单用户成本，价值从「卖更多核」迁移到「让每个核跑更多 Agent」；同文列出阿里云 ACS Agent Sandbox、腾讯云开源的 Cube Sandbox、新华三把沙箱冷启动从秒级压到毫秒级的方案。这些是云厂商的产品，资料没有说明哪个被跟踪产品使用了它们。

## 隔离：智能体在里面，凭据在外面

公开了隔离结构的五家，做法相同：把模型驱动的智能体视为不可信，关在一层隔离里，凭据、审批和出站检查放在这层之外。

| 产品 | 智能体所在的隔离层 | 放在隔离之外的东西 | 资料 |
| --- | --- | --- | --- |
| Muse | 虚拟机内的 systemd-nspawn 运行时容器 | 凭证代理、审批、出站检查 Sentinel | 官方安全架构文章与三份独立拆解 |
| Microsoft Autopilot | 每个 Autopilot 一个隔离容器，运行 OpenClaw，微软「在设计上就把那个运行时视为不可信」 | 可信多租户服务：管理能力、批准操作、为每个数据请求加上凭据 | Ignite 专场 |
| Claude Duet | 智能体所在的云计算机 | 浏览器在另一台专用虚拟机上，网站代码和 Cookie 留在浏览器机器上，智能体只能用固定命令驱动它；登录密码用只存在于浏览器机器上的一次性密钥加密 | 官方安全文章（12-10 改写版） |
| Dots | Kata 虚拟机边界内的容器，再叠加 bubblewrap 沙箱（Cyera 检查，官方未确认） | 自动审查的控制放在 dot 能修改的环境之外；出站经 HTTP 代理 | 官方安全博客、Cyera |
| Grok Bot | 账号专属微虚拟机里的一个 Linux 容器，同一账号的所有 Bot 以同一个无特权用户运行（Profero 测试） | 智能体框架、连接器调用、对话与令牌都在服务器一侧（12-10 版官方安全总览）；对已连接 SaaS 的调用从服务器直接发往网关，虚拟机看不到（NewCore 拆解） | 官方文档、社区拆解 |

详见 [Muse：运行环境]({{< relref "/docs/muse/analysis/runtime" >}})、[Microsoft Autopilot：运行环境]({{< relref "/docs/microsoft-autopilot/analysis/runtime" >}})、[Claude Duet：运行环境]({{< relref "/docs/claude-duet/analysis/runtime" >}})、[Dots：运行环境]({{< relref "/docs/dots/analysis/runtime" >}})、[Grok Bot：运行环境]({{< relref "/docs/grok-bot/analysis/runtime" >}})，安全含义见各产品的安全页（如 [Muse：安全]({{< relref "/docs/muse/analysis/security" >}})、[Grok Bot：安全]({{< relref "/docs/grok-bot/analysis/security" >}})）。

Anthropic 的工程文章给出了同一条原则的通用写法：凭据放在智能体环境之外的代理中，智能体发送不带凭据的请求，代理在转发前注入真实凭据（[Anthropic：全天候智能体]({{< relref "/docs/industry/sources/official/2026-11-13-building-always-on-agents" >}})）。Autopilot 团队的说法是「即使沙箱有一天被攻破，里面也没有凭据可偷」。社区文章同样把这一点列为前提：[亨利笔记：AI 的云端身体]({{< relref "/docs/industry/sources/community/2026-10-08-henry-chatgpt-to-muse-cloud-body" >}}) 认为隔离环境带来「安全、权限可控、出错可恢复，以及过程可审计」，[搭建个人助手六种方案]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}}) 把「隔离运行时」列为接入真实账号前的第一条规则，并提醒「绝不要把能跑 shell 的自主智能体放在你的日常笔记本上」。LangChain 的白皮书把同样的做法写进平台设计：凭据代理从沙箱外部把凭据注入出站请求，网络出站「在 microVM 之外的主机上强制」，默认拒绝、默认阻止私有地址与云元数据地址（[构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})）。[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}}) 列了这条原则失守的反例：AWS Bedrock AgentCore 上的智能体被诱导访问实例元数据服务，拿到了跨所有智能体的临时凭证（资料作者转述，2026-10）。

公开的弱点都出在最内层与中间层之间：

- Muse 的容器与虚拟机共享内核，第三方研究称内核逃逸后进程可经虚拟机自己的公网 IPv6 绕过 Sentinel（[Muse：运行环境]({{< relref "/docs/muse/analysis/runtime" >}})）。
- 安全公司 Profero 报告可经无认证的 Docker API 从 Grok Bot 的容器拿到虚拟机 root（[Grok Bot：运行环境]({{< relref "/docs/grok-bot/analysis/runtime" >}})）。截至 12-05 的盘点仍称厂商是否确认、有没有修复都不清楚（[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})）。

自托管一侧的边界更弱。OpenClaw 的安全指引假定每个网关是一个信任边界（单个操作者或彼此信任的团队），明说不是按敌意的多租户边界构建（据 [九款个人智能体横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}})）；CrowdStrike 12-10 的研究中，OpenClaw 接上 Gmail 后由邮件触发的会话没有工具限制、没有强制沙箱，一封构造的邮件就诱使它在宿主机上执行了代码，CrowdStrike 的建议正是给外部触发的会话加程序化工具限制和强制沙箱（[CrowdStrike OpenClaw 研究]({{< relref "/docs/industry/sources/community/2026-12-10-crowdstrike-openclaw-prompt-injection" >}})，安全厂商自家研究）。

另一类边界是厂商自己。Muse 官方写明默认的 Secure VM「并不阻止 Meta 在为支持、保护或运营该服务所必需时访问数据」；12-03 前后上线的 Confidential VM 运行在专用硬件上，Meta 看不到对话、记忆和文件，代价是语音、电话、Muse Mail 等功能暂不可用（[Muse：运行环境]({{< relref "/docs/muse/analysis/runtime" >}})）。截至 2026-12-14 的资料，这是 12 个产品中唯一面向用户、可以切换的机密计算选项。

WorkBuddy 在用户本机上走的是另一条路：默认以工作空间为边界，命令优先在沙箱中运行，用户可以按路径、命令前缀、域名设置允许、询问、拒绝三种规则（[WorkBuddy：运行环境]({{< relref "/docs/workbuddy/analysis/runtime" >}})）。这里要保护的是用户自己的电脑，而不是厂商的多租户环境。

## 网页操作：云端出口被拦，转向用户的浏览器

云端环境的浏览器从机房出网，网站很容易识别。资料中的例子：

- 据 DataDome 统计，99.3% 的 Muse 请求来自云与 CDN 基础设施；用户实测小红书封禁了 Muse 的机房 IP（[Muse：运行环境]({{< relref "/docs/muse/analysis/runtime" >}})）。
- 灵光只能在云端打开淘宝网页版，购物车被反爬风控拦截（[灵光：运行环境]({{< relref "/docs/lingguang/analysis/runtime" >}})）。
- Gemini Spark 的价格监控实测中，Amazon「立刻」拦截（[Gemini Spark：运行环境]({{< relref "/docs/gemini-spark/analysis/runtime" >}})）。
- Manus Cue 的出口 IP 落在孟加拉国等非主要西方国家，转述的反馈称影响本地服务注册与短信验证（[Manus Cue：运行环境]({{< relref "/docs/manus-cue/analysis/runtime" >}})）。
- Instinct 用浏览器自动化走网站自己的页面，被 Forter 归为容易被商家反机器人规则拦下的 scraper 类购物智能体（[Instinct：运行环境]({{< relref "/docs/instinct/analysis/runtime" >}})）。
- Grok Bot 在 Pat Simmons 的测试中通过了 FlightHub 的机器人检查，Muse 和 Dots 被拦；另一位开发者称它遇到托管式 Cloudflare 挑战时「往往」陷入循环；更新日志 v1.10.0（12-09）称，网站阻止 Bot 的浏览器时，它会清除该网站的 bot-check cookie 并重新加载一次（[Grok Bot：运行环境]({{< relref "/docs/grok-bot/analysis/runtime" >}})）。
- 12 月的社区实测里，Muse 在 Web 版直接访问 Amazon.co.jp 商品页 12.4 秒后被拒，在 Target 上遇到 Google 的「异常流量」检查后转向其他来源；香港一位站长授权后先后收到 Meta、Pinterest、Google 的可疑登录警告，核对后都是 Muse 从云端登录所致（[Muse：运行环境]({{< relref "/docs/muse/analysis/runtime" >}})）。
- Claude Duet 的云端浏览器被 Kayak、Priceline、Avis 当作机器人拦截（11-08 用户报告）；12-10 版安全文章写明，推出前 Anthropic 联系了几家大型网站，让它们选择是否阻止 Duet，「有些选择了阻止」（[Claude Duet：运行环境]({{< relref "/docs/claude-duet/analysis/runtime" >}})）。

应对有四种，可以并用：

| 做法 | 产品 | 代价 |
| --- | --- | --- |
| 借用户已登录的浏览器 | Muse 的 Chrome 扩展（专属标签组）、Gemini Spark 的「让 Gemini 决定」或本地 Chrome、Today 的 Chrome 插件、Dots 改用已连接电脑的本地浏览器（生成单独的本地任务，12-13 版帮助中心称不保证可用）、Autopilot 的 Edge 浏览器模式；Claude Duet 产品页 12-10 版称经用户许可可以切换到用户的 Chrome，未说明方式 | 用户的设备与浏览器要开着；网站看到的是用户本人 |
| 换出口 | Muse 云端浏览器另有一个住宅宽带类出口（日本用户 11-28 实测，单个案例）；Grok Bot 12-10 版文档写明 Enterprise 可申请专用出口 IP，或把共享静态 IP 段交给自己的服务加入允许列表，也可改经成员自己的桌面出网 | 出口不固定，可能与其他用户共用；专用 IP 只限企业 |
| 公开身份 | Claude Duet 的请求带 `Claude-Agent` 标记，IP 列表发布在 `claude.com/.well-known/sail`，网站可据此允许或拒绝；Grok Bot 使用 Web Bot Auth 签名 | 网站可以选择拒绝，Duet 已有网站选择阻止 |
| 改走数据接口 | Manus Cue 的本地研究原来靠云端浏览器逐页看地图、要几分钟，据 Parallel 12-10 的文章，改用它的 Places API 后约 2 秒拿到结构化结果（厂商自述，[Manus Cue：运行环境]({{< relref "/docs/manus-cue/analysis/runtime" >}})） | 只覆盖有接口的高频查询 |

[硬氪：Agent 电脑硬件]({{< relref "/docs/industry/sources/media/2026-11-11-yingke-agent-computer-hardware" >}}) 提到亚马逊 2026 年更新的 Agent 政策要求智能体主动标识身份，不得模仿人类操作节奏，也不能绕过验证码或访问限制（该文未注出处）。[奈势AI：到底能干什么]({{< relref "/docs/industry/sources/community/2026-10-15-naishi-what-can-it-do" >}}) 的作者用一个比价案例（出自千问Go 的内测，不是跟踪产品）说明，「Agent 能做什么，最终取决于平台愿不愿意开门」。

推断：借用户浏览器与公开身份是两个相反的方向。前者让网站把智能体当作用户本人，绕开了拦截，也把「隔离的虚拟机」这一卖点在网页操作上让渡给了用户的浏览器环境（Muse 页已有同样的判断）；后者接受网站的准入判断，换取可识别、可追责。从 Gemini Spark 官方博客主张「开放、可验证的标准」、Claude Duet 采用 IETF 草案格式发布 IP 看，至少有两家在推动后者，但资料中还没有网站方普遍接受的记录。

## 查看与接管：开放程度差别很大

用户能否看到、接管智能体的环境，各家差别明显：

- **最开放：Muse。** 用户可以看到命令、子智能体和浏览器，接管浏览器、安装软件，甚至打包导出整个根文件系统，Meta 称导出是「预期中的行为」。环境细节因此被多份第三方拆解公开，也让攻击面完全公开（[Muse：运行环境]({{< relref "/docs/muse/analysis/runtime" >}})）。
- **可看可接管：Dots、Manus Cue、Gemini Spark，12-10 起加上 Claude Duet。** Dots 可以「打开计算机」查看、「接管」再「交还控制」，12 月起可在对话里实时跟看；Manus Cue 可进终端、文件夹和已打开的浏览器；Gemini Spark 的远程浏览器遇到登录暂停、等用户接管，远程计算机可查看已执行代码的快照（[Dots：运行环境]({{< relref "/docs/dots/analysis/runtime" >}})、[Manus Cue：运行环境]({{< relref "/docs/manus-cue/analysis/runtime" >}})、[Gemini Spark：运行环境]({{< relref "/docs/gemini-spark/analysis/runtime" >}})）。
- **Claude Duet 从不透明变为可接管。** 研究预览期间用户不能观看或接管浏览器，卡住时无法介入；12-10 起可以观看并随时接管。帮助文档写明了交接的边界：接管期间 Claude 不看页面、不截图，交还后它能读到页面上的内容，包括用户输入但没有提交的内容，浏览器会尝试隐藏密码、卡号等字段，官方承认「它可能无法识别每一个」（[Claude Duet：运行环境]({{< relref "/docs/claude-duet/analysis/runtime" >}})）。12-10 当天发布的一篇横评仍写 Duet 不能观看，已与官方说法不符。
- **能看但不一定能停。** 台湾作者 12 月实测 Muse 时，浏览器停在等登录的页面，界面上没有停止任务的按钮，只能在对话里让它取消（[Muse：运行环境]({{< relref "/docs/muse/analysis/runtime" >}})）。
- **没有资料：** 灵光、Today、Instinct、Microsoft Autopilot、Poke。

## 规格、并发与成本：大多不公开

截至 2026-12-14 的资料，没有一家公布虚拟机规格；公开了硬性并发上限的只有 Gemini Spark（同一时刻最多 15 个任务，已有 15 个任务运行时计划不会触发；Toolcolumn 12-11 版写作「最多同时 15 个任务和 50 个日程」，见 [Gemini Spark：运行环境]({{< relref "/docs/gemini-spark/analysis/runtime" >}})）。Grok Bot 12-10 新增的计算机文档只写了操作系统（Debian 系 Linux）和镜像更新规则（至多每天发布一次，含已知在野利用漏洞时阻断发布），没有写 CPU、内存、磁盘（[Grok Bot：运行环境]({{< relref "/docs/grok-bot/analysis/runtime" >}})）。其他数字都来自用户实测或第三方。

12 月有两位作者在多家产品的云端环境里用同样的命令做了量测，是目前唯一可以横向比较的规格数据：

| 项目 | Muse | Dots | Claude Duet | Grok Bot |
| --- | --- | --- | --- | --- |
| 虚拟化（Qiita） | Cloud Hypervisor 系虚拟机 | Kata Containers 轻量虚拟机中的容器 | Firecracker 系小型虚拟机 | — |
| CPU 与内存（Qiita，12-03） | 实际 1.5 核、7.7 GiB | 可见 9 个、9.7 GiB | 实际 4 核、15 GiB | — |
| 可写范围（Qiita） | 含加密 /home 共 250 GB | 仅 /workspace，20 GB | 根目录 ext4，剩余约 30 GB | — |
| CPU 与内存（klab.tw） | 4 vCPU（AMD EPYC）、7.8 GiB，另有 1 GiB Swap（12-10） | 9 vCPU（Intel Xeon）、9.7 GiB（12 月） | — | 8 vCPU（Intel Xeon）、15.6 GiB（10 月） |
| 磁盘（klab.tw） | 家目录 150 GiB，系统根目录另有 7.5 GiB | 63 GiB | — | 128 GiB |
| 系统与虚拟化（klab.tw） | Ubuntu 24.04、KVM 加 systemd-nspawn 容器 | Debian 13，未查 | — | Debian 13、KVM |

来源：[三产品技术比较]({{< relref "/docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison" >}})（Qiita 作者自述三者口径不同，有的是自己观测、有的引用他人的解析）、[台湾免费方案实测]({{< relref "/docs/muse/sources/community/2026-12-10-meta-muse-taiwan-guide" >}})（作者提醒数字可能随账号、方案与电脑更新而变动）。三家都没有检测到 GPU。

两份量测在 Dots 上一致（9 个 CPU、9.7 GiB），在 Muse 上不一致（1.5 核对 4 vCPU，250 GB 对 150 GiB），磁盘口径也不同（Qiita 量可写区，klab.tw 量磁盘）。各产品此前的实测数字如下：

| 产品 | 规格的说法 | 来源 |
| --- | --- | --- |
| Muse | 10 月：2 vCPU、约 8 GB 内存、无 GPU，100 GB 用户卷；空闲内存约 80% 被回收；另有作者测到 4 核、8 GB | 用户实测、第三方拆解（[Muse：运行环境]({{< relref "/docs/muse/analysis/runtime" >}})） |
| Manus Cue | 一位用户测到 8 核、15.6 GiB、54 GB；另一位测到 4 个物理 CPU、16G、40G | 用户实测（[Manus Cue：运行环境]({{< relref "/docs/manus-cue/analysis/runtime" >}})） |
| Dots | 10 月：Debian 13、无 sudo，主目录和工作区可写并持久（Cyera）；有用户报告云端只有 8G 存储 | Cyera、用户报告（[Dots：运行环境]({{< relref "/docs/dots/analysis/runtime" >}})） |
| Grok Bot | 有作者称配置「确实也非常高」，没有具体数字 | 社区（[Grok Bot：运行环境]({{< relref "/docs/grok-bot/analysis/runtime" >}})） |
| Claude Duet | 12-11 一位作者让 Duet 启动的云端 Claude Code 会话回报 Ubuntu 24.04.5 LTS、4 个 CPU、约 15 GiB 空闲内存；那是 Claude Code 会话的环境，不一定是 Duet 自己的计算机 | 社区（[Claude Duet：运行环境]({{< relref "/docs/claude-duet/analysis/runtime" >}})） |

用户能感到的限制多是用量和速度：Gemini Spark 的用量「按计算量计」、随订阅档位提高；Claude Duet 的定时监测任务耗时中位数 11 分钟，Dots 为 4 分钟（[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})）；Instinct 在容量紧张时限流，有用户报告 iMessage 约 10 分钟才回复（[Instinct：运行环境]({{< relref "/docs/instinct/analysis/runtime" >}})）。用量与价格的关系见各产品的开放与价格页。

第三方对环境成本的估算差别很大，几乎都以 Muse 为样本：

| 来源 | 估算 | 口径 |
| --- | --- | --- |
| 摩根士丹利 9-30 研报（据 Z Finance、36氪转述） | 25% 周配额的基准情景下，单个活跃用户每月 37.12 美元，其中 GPU 推理 24.30 美元，CPU 沙箱与存储 12.82 美元；假设每用户一个 2 vCPU、8GB 沙箱，按约 0.1217 美元/小时计 | [Z Finance：齐俊元与伪命题]({{< relref "/docs/industry/sources/media/2026-10-21-zfinance-qi-junyuan-today" >}})、[ICT 厂商先赚到钱]({{< relref "/docs/industry/sources/media/2026-10-23-ict-vendors-profit-agent-wave-36kr" >}}) |
| 同一机构（据海外独角兽社群转述） | 每周用掉 5%–10% 额度时每月 10 至 18 美元，其中 CPU 沙箱约 5 至 8 美元 | [海外独角兽：PA 社群讨论]({{< relref "/docs/industry/sources/community/2026-10-23-haiwaidujiaoshou-discussion" >}}) |
| Z Finance 推演 | 2 vCPU、2 GiB 沙箱 24/7 常驻仅闲置租金每月 95.90 美元；改为按需拉起加状态快照休眠、每天运行 1 小时，可降到 4 美元以内 | [Z Finance：齐俊元与伪命题]({{< relref "/docs/industry/sources/media/2026-10-21-zfinance-qi-junyuan-today" >}})，资料作者推演 |
| 一个曾尝试产品化的匿名团队 | 带桌面的虚拟机按 AWS 大客户价每月仍需 10 至 15 美元；加上身份配置，每用户每月至少约 50 美元（不含 token） | [海外独角兽：PA 社群讨论]({{< relref "/docs/industry/sources/community/2026-10-23-haiwaidujiaoshou-discussion" >}})，社群分享 |
| 巴克莱 Ross Sandler（据甲子光年转述） | 免费 Personal Agent 的运行成本约为免费 ChatGPT 的 10 倍，原因是全天候云端常驻、独立虚拟机和定时扫描 | [甲子光年：是不是好生意]({{< relref "/docs/industry/sources/media/2026-10-26-jazzyear-personal-agent-business" >}}) |
| 中金 | 每位用户需要一台云端「虚拟电脑」（沙箱）、GPU 推理与 SSD 记忆三类硬件；具体测算在完整报告中，资料页没有 | [中金：消费级 AI 的破晓时分]({{< relref "/docs/industry/sources/community/2026-11-04-cicc-personal-agent-outlook" >}}) |

这些估算之间的差距，主要来自是否假设环境 24 小时常驻：按常驻计的数字比按需唤醒高一个数量级（Z Finance 的推演明确对比了两者）。上一节的实测说明，至少 Muse、Grok Bot 采用的是按需唤醒，所以按常驻计的估算很可能偏高。

12 月的资料没有新的数字，多是把成本结构讲清楚：[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}}) 称云电脑不像 token 那样按次计费，而是按「激活时长 + 虚拟机规格」计费，每天唤醒 20 次、每次十几分钟，一个月就是几十个小时的 CPU 沙箱，CPU 沙箱和 GPU 推理是两条独立的成本曲线；[三产品技术比较]({{< relref "/docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison" >}}) 提醒，用户费用、虚拟机成本、推理成本不能放在同一列排名。厂商一侧只有方向性的说法：Instinct 创始人 12-02 称服务成本「每三个月 10 倍」地下降（[Instinct：运行环境]({{< relref "/docs/instinct/analysis/runtime" >}})）；[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}}) 称马斯克说过 Grok Bot 的服务成本相对收入「不可持续」，该文没有给出处。

推断：成本压力也反映在硬件需求上。[ICT 厂商先赚到钱]({{< relref "/docs/industry/sources/media/2026-10-23-ict-vendors-profit-agent-wave-36kr" >}}) 转述 Bernstein 的判断，智能体的流程控制、工具调用、环境隔离由 CPU 承担，CPU 与 GPU 的配比正从 1:8 向 1:1 收敛；AWS CEO 在 re:Invent 上称 Muse 跑在数千万个 Graviton 核心上（[Muse：运行环境]({{< relref "/docs/muse/analysis/runtime" >}})）。两者指向同一件事：每用户一台环境的路线把 CPU 和内存变成了与推理同等重要的成本项。

## 本机路线的另一面：自托管与专用硬件

不走厂商云的方案，要求用户自己提供一台常开的机器。[六款主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}}) 实测 OpenClaw 和 Hermes 时写道，自动化在网关内运行，「网关停机时什么都不会触发」；[搭建个人助手六种方案]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}}) 给出的自托管预算是 VPS 每月 5 至 15 美元加 API 费用，并提醒 OpenClaw 默认心跳指向前沿模型时空转轮询每月会烧掉 100 至 200 美元以上。WorkBuddy 在跟踪产品中面对同样的问题，官方建议准备一台专属常开的主机（[WorkBuddy：运行环境]({{< relref "/docs/workbuddy/analysis/runtime" >}})）。

OpenClaw 的官方文档说明了自托管怎样实现「常驻」：每台主机一个长驻网关，掌管全部消息渠道，靠 launchd 或 systemd 守护、自动重启；机器睡眠后，一次延迟唤醒把每个到期任务各派发一次，错过的节拍合并，持久化工作的截止时间存在存储里，启动时重建调度（[OpenClaw 网关架构]({{< relref "/docs/industry/sources/official/2026-10-24-openclaw-gateway-architecture" >}})）。会话状态存在本机的 SQLite 数据库里（[OpenClaw 运行时]({{< relref "/docs/industry/sources/official/2026-10-03-openclaw-agent-runtime" >}})）。Microsoft Autopilot 的用户实测中，工作区路径仍是 `~/.openclaw/workspace`，面板列出的 SOUL.md、AGENTS.md、HEARTBEAT.md 等也是 OpenClaw 工作区的文件名（[Microsoft Autopilot：运行环境]({{< relref "/docs/microsoft-autopilot/analysis/runtime" >}})），说明这套本机运行时被原样搬进了厂商的云端容器。

自托管与托管之间也出现了折中：据 Rework 的横评，Hermes Agent 内置本地、Docker、SSH、Daytona、Modal、Vercel Sandbox 等执行后端，可以把执行放到云沙箱；Manus 的「My Computer」桌面应用让云端智能体操作用户的本机，任务可从手机发起，但桌面必须开机、应用必须运行，Manus 建议用一台专用机器（如 Mac mini）实现全天候（[九款个人智能体横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}})）。

这催生了专用硬件。[甲子光年：是不是好生意]({{< relref "/docs/industry/sources/media/2026-10-26-jazzyear-personal-agent-business" >}}) 提到为 Personal Agent 7×24 常驻设计的个人电脑 Oki Home，首发定价 1799 美元；[硬氪：Agent 电脑硬件]({{< relref "/docs/industry/sources/media/2026-11-11-yingke-agent-computer-hardware" >}}) 采访了两种思路：Zettlab Memo 是数据留在本地的独立设备，Violoop 经 HDMI、USB-C 取屏并用标准键鼠操作用户现有电脑，复用用户的软件和登录状态，计划把约七成基础任务留在设备上、三成交给云端。同文引一位投资人的话，称这类产品「很大概率是过渡形态」。跟踪产品中，Instinct 曾有截图显示规划中的 Mac 桌面组件，截至 11-24 未上线（[Instinct：运行环境]({{< relref "/docs/instinct/analysis/runtime" >}})）。

## 资料缺口

- **规格与限制：** 除 Gemini Spark 的并发上限外，没有一家公布虚拟机规格、单任务超时、并发上限或磁盘容量；Grok Bot 12-10 的计算机文档也只写了操作系统。Muse、Dots、Claude Duet、Grok Bot、Manus Cue 的规格只有用户实测，Muse 的几份实测互相不一致（2 vCPU、1.5 核、4 vCPU），不清楚是规格调整、账号或地区差异，还是测量方法不同。
- **休眠与唤醒：** Muse、Dots、Claude Duet 只有用户观测，且 Muse 的回收间隔说法不一（空闲几分钟对每数小时）；Grok Bot 官方只写到空闲休眠、按工具调用唤醒，没有阈值和唤醒时间；Gemini Spark、Microsoft Autopilot 没有资料。
- **国内产品：** 灵光、Today 都没有规格、持久化的官方说明，Today 只有创始人 12-06为每个用户提供电脑的口述；Today「云电脑实为沙箱」只见于 [Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}}) 与 [鸿煊：PA 到底新在哪]({{< relref "/docs/industry/sources/community/2026-11-06-hongxuan-what-is-new" >}})，两文都没有出处。
- **Poke：** 没有任何运行环境资料。
- **Microsoft Autopilot 的远程计算机：** 是否基于 Windows 365 for Agents，官方没有说明。
- **成本：** 所有成本数字都是第三方估算，且大多以 Muse 为样本；中金研报的测算过程在完整报告中，资料库没有。
- **网页准入：** 网站方对 `Claude-Agent` 标记、Web Bot Auth 等身份声明的接受情况，资料中只有 Anthropic 自己说「有些选择了阻止」，没有网站方的记录。
- **本机执行的条件：** Claude Duet 不能把工作交给睡眠中的电脑、定期执行不能发起电脑端作业，只有 Duet 自述；Dots、Duet 在电脑离线期间到期的定时任务如何处理，没有测过。

## 主要资料

各产品的资料见上表链接的产品运行环境页。本页直接引用的 industry 资料：

- 官方：[Anthropic：全天候智能体]({{< relref "/docs/industry/sources/official/2026-11-13-building-always-on-agents" >}})、[构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})（LangChain）、[E2B：Manus 的虚拟电脑]({{< relref "/docs/industry/sources/official/2025-05-06-e2b-manus-virtual-computers" >}})、[OpenClaw 网关架构]({{< relref "/docs/industry/sources/official/2026-10-24-openclaw-gateway-architecture" >}})、[OpenClaw 运行时]({{< relref "/docs/industry/sources/official/2026-10-03-openclaw-agent-runtime" >}})
- 媒体：[iThome：五款主动型 Agent 比较]({{< relref "/docs/industry/sources/media/2026-10-02-ithome-five-proactive-agents" >}})、[Z Finance：齐俊元与伪命题]({{< relref "/docs/industry/sources/media/2026-10-21-zfinance-qi-junyuan-today" >}})、[ICT 厂商先赚到钱]({{< relref "/docs/industry/sources/media/2026-10-23-ict-vendors-profit-agent-wave-36kr" >}})、[甲子光年：是不是好生意]({{< relref "/docs/industry/sources/media/2026-10-26-jazzyear-personal-agent-business" >}})、[硬氪：Agent 电脑硬件]({{< relref "/docs/industry/sources/media/2026-11-11-yingke-agent-computer-hardware" >}})、[九款个人智能体横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}})
- 社区：[亨利笔记：AI 的云端身体]({{< relref "/docs/industry/sources/community/2026-10-08-henry-chatgpt-to-muse-cloud-body" >}})、[奈势AI：到底能干什么]({{< relref "/docs/industry/sources/community/2026-10-15-naishi-what-can-it-do" >}})、[飞雪谈AI：对比分析与趋势]({{< relref "/docs/industry/sources/community/2026-10-16-feixue-personal-agent-comparison" >}})、[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})、[海外独角兽：PA 社群讨论]({{< relref "/docs/industry/sources/community/2026-10-23-haiwaidujiaoshou-discussion" >}})、[湾区OPC指南：怎么选]({{< relref "/docs/industry/sources/community/2026-10-23-wanqu-opc-how-to-choose" >}})、[PM九筒：系列 01 篇]({{< relref "/docs/industry/sources/community/2026-10-28-pmjiutong-what-is-personal-agent" >}})、[六款主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}})、[中金：消费级 AI 的破晓时分]({{< relref "/docs/industry/sources/community/2026-11-04-cicc-personal-agent-outlook" >}})、[鸿煊：PA 到底新在哪]({{< relref "/docs/industry/sources/community/2026-11-06-hongxuan-what-is-new" >}})、[鸿煊：PA 的工程内核]({{< relref "/docs/industry/sources/community/2026-11-07-hongxuan-engineering-core" >}})、[AI问消：Agent 家谱与选购]({{< relref "/docs/industry/sources/community/2026-11-09-aiwenxiao-personal-agent-family-tree" >}})、[Archieli：Grok Bot 新工作模式]({{< relref "/docs/industry/sources/community/2026-11-11-archieli-grok-bot-work-mode" >}})、[搭建个人助手六种方案]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}})、[七款智能体对照]({{< relref "/docs/industry/sources/community/2026-11-29-grok-bot-muse-openclaw-dots-best-ai-agent" >}})、[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})、[13 款助手对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}})、[三产品技术比较]({{< relref "/docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison" >}})、[台湾免费方案实测]({{< relref "/docs/muse/sources/community/2026-12-10-meta-muse-taiwan-guide" >}})、[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})、[十款常驻智能体对照]({{< relref "/docs/industry/sources/community/2026-12-03-beyond-chatbot-always-on-agents" >}})、[史旺基九款代理比較]({{< relref "/docs/industry/sources/community/2026-12-10-swanky-personal-agents-compared" >}})、[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})、[CrowdStrike OpenClaw 研究]({{< relref "/docs/industry/sources/community/2026-12-10-crowdstrike-openclaw-prompt-injection" >}})、[千问办公产品分析]({{< relref "/docs/industry/sources/community/2026-12-10-qwenwork-organizational-path" >}})
