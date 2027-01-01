---
title: "Claude Duet：运行环境"
linkTitle: "运行环境"
weight: 10
analyzedAt: 2027-01-01
sourcesUntil: 2027-01-01
description: >
  Claude Duet 在 Anthropic 云端自己的计算机上工作，浏览器另放在一台专用虚拟机里，请求带 Claude-Agent 标记、IP 公开；2026-12-10 退出研究预览起，用户可以观看并接管这个浏览器，Duet 也正式接到用户电脑：Mac 应用可开 computer use 和只读文件夹，Duet 可在云端或用户电脑上启动 Claude Code 会话，但电脑须开着、醒着。
---

## 概要

- 官方称 Duet 在云端「自己的计算机」上工作，带自己的浏览器，关掉应用后继续运行（[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})、[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})、[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})），12-10 之后的说法没有变。规格官方未公布；有用户 12-03 观测到 Firecracker 系小型虚拟机、按每条消息启动、磁盘文件保留、实际 4 核 15 GiB（[三产品技术比较]({{< relref "/docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison" >}})）。
- 浏览器单独运行在一台云端专用虚拟机上，智能体只能用固定命令驱动它，请求带 `Claude-Agent` 标记、IP 公开（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})、[帮助：托管浏览器标识]({{< relref "/docs/claude-duet/sources/official/2026-11-04-help-hosted-browser-identification" >}})）。官方称推出前联系过几家大型网站，有些选择阻止 Duet；有用户报告云端浏览器被 Kayak、Priceline、Avis 当作机器人拦截。
- 12-10 之前用户看不到、也不能接管这个浏览器；12-10 起可以观看并随时接管，接管期间 Claude 不看页面，交还后能看到页面上的残留内容（[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})、[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})、[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）。产品页还称经用户许可它可以切换到用户的 Chrome 浏览器（[产品页]({{< relref "/docs/claude-duet/sources/official/2026-11-05-product-page" >}})）。
- 12-10 起官方写明 Duet 可以「在你允许时使用你自己的计算机」：Mac 应用可开启 computer use（beta、默认关闭）和只读文件夹访问，Duet 可在云端或用户电脑上启动 Claude Code 会话（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})、[帮助：Mac 版安装使用]({{< relref "/docs/claude-duet/sources/official/2026-12-10-help-install-use-mac" >}})、[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})）。此前已有用户看到经「Message to Claude」批准卡把任务转交给电脑上的 Claude 会话。
- 本机这一路的限制来自实测：电脑须开机联网并运行 Claude 应用，Duet 只能接续自己开的会话，电脑离线时报「会话未连接」且恢复后不自动执行（[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})）；据 Duet 自述，不能把工作交给睡眠中的电脑，定期执行和提醒也不能发起电脑端作业（[Innovatopia 两日实测]({{< relref "/docs/claude-duet/sources/media/2026-12-13-innovatopia-duet-two-day-test" >}})）。云端一侧读不到本机的 CLAUDE.md 和本地 skill（[Coolkid Duet 实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-coolkid-duet-review" >}})）。
- 后台任务慢：多份实测称任务要十多分钟；AIMultiple 定时监测任务的耗时中位数 11 分钟，Dots 为 4 分钟。

## 云端计算机加一台专用浏览器虚拟机

发布稿称 Duet「有一台带自己浏览器的虚拟机」，不需要用户的笔记本或手机开着；用户发一条简短消息描述任务，它在后台自己决定用哪些应用和步骤，完成或需要审阅时通知用户（[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})）。12-10 的退出预览发布文沿用这一说法：Duet「在云端有自己的计算机和浏览器，所以你离开时它也能继续工作」（[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})）；同日改写的帮助文档写明，对没有连接器的网站，Duet 使用「它在云端的自己的浏览器」（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。

安全文章（12-10 改写版）把浏览器和智能体分开描述：浏览器运行在云端一台专用虚拟机中，与模型及智能体工作的云端计算机分离；智能体只通过一组固定命令（打开页面、点击、输入）驱动浏览器，网站代码和 Cookie 留在浏览器机器上，返回给智能体的是页面文本、截图（如使用）和下载内容（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）。登录时，密码在应用内表单中用只存在于浏览器机器上的一次性密钥加密，12-10 起也可用 1Password 登录（同上）。

浏览器状态会保留：帮助文档写明，用户接管期间保存的 Cookie 和站点数据（登录、购物车、草稿）留在云端浏览器中，Claude 可以使用（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）；有用户在账户页看到「让 Claude 从网站登出」（Sign Claude out of websites），可把云端浏览器从登录过的网站全部登出，不碰用户自己的设备（[Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}})）。

规格官方没有公布，用户的观测如下：

- Qiita 作者 12-03 观测：Duet 的作业环境是 Firecracker 系小型虚拟机，按每条消息启动，约 3 秒后首条命令开始执行，磁盘上的文件会保留；实际 4 核、15 GiB，根目录 ext4 剩余约 30 GB。同文对照 Muse 为 Cloud Hypervisor 系、实际 1.5 核 7.7 GiB，Dots 为 Kata Containers 轻量虚拟机中的容器（[三产品技术比较]({{< relref "/docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison" >}})）。
- ComputingForGeeks 12-11 让 Duet 启动一个无仓库的云端 Claude Code 会话，回报 Ubuntu 24.04.5 LTS、4 个 CPU、约 15 GiB 空闲内存、Python 3.13.18（[Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}})）。这是 Duet 启动的 Claude Code 云端会话的环境，不一定是 Duet 自己的计算机。

完成的较大工作（研究报告、财务模型、幻灯片、仪表盘等）以文件形式出现在「制作（Make）」标签页（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。

推断：Qiita 观测到的「按每条消息启动再停止虚拟机」说明，Duet 的「始终在线」不靠一台一直运行的机器，而是靠外部的记忆和定时检查（[三产品技术比较]({{< relref "/docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison" >}})）。Vaul Labs 的作者也认为「始终在线」多半是营销说法，这类智能体是到点醒来查看（[四款并行两周体验]({{< relref "/docs/industry/sources/community/2026-12-10-vaullabs-fall-for-grokbot" >}})）。两者都是单一来源，官方没有说明休眠与唤醒机制。

## 浏览器的对外标识

帮助中心 11-04 的页面说明了 Anthropic 托管浏览器（agentic browser use）的识别方式，Claude Duet 是使用它的产品之一（[帮助：托管浏览器标识]({{< relref "/docs/claude-duet/sources/official/2026-11-04-help-hosted-browser-identification" >}})）：

- 它是运行在 Anthropic 基础设施上的真实浏览器，按用户指示完成任务，与 ClaudeBot、Claude-User、Claude-SearchBot 这些爬虫不同，网站对两者的设置相互独立。
- 请求的 User-Agent 是浏览器自身的字符串加 `Claude-Agent` 标记（示例含 `Claude-Agent/1.0`、`Chrome/154`、`Linux x86_64`），官方建议匹配标记而不是整个字符串。
- IP 地址发布在 `claude.com/.well-known/sail` 的 `Claude-Agent` 条目中，格式依据 IETF 草案 draft-kelley-webbotauth-sail-00（不是正式标准）。
- 任何人都能发送相同的 User-Agent，网站应同时核对来源 IP。网站允许与否，决定其用户能否让 Claude 服务借助这一浏览器在该站完成任务。

这是安全文章中「独特的 User-Agent 头」与公开 IP 地址一说的具体落实（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）。浏览器的 User-Agent 写的是 Linux x86_64，与「云端专用虚拟机」的说法一致，但页面没有给出更多规格。12-10 版安全文章补充，推出前 Anthropic 联系了几家大型网站，让它们选择是否阻止 Duet，「有些选择了阻止」（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）。

自我标识的代价是被拦截。有用户 11-08 报告，Duet 用云端浏览器搜租车，被 Kayak、Priceline、Avis 当作机器人弹出验证，答不了，三天跑了五轮仍未订成；作者称 Duet 其实能用他自己的浏览器，但到第五轮才用，也没有提示（[Duet 短臂私人助理]({{< relref "/docs/claude-duet/sources/community/2026-11-08-duet-review-short-arms" >}})）。Velocity Curve 的横评认为，纯云端的做法遇到公司内网或封锁云端连接的网站就无能为力（[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})，作者观点）。

## 12-10 起可以观看并接管浏览器

研究预览期间，用户看不到 Duet 的浏览器：发布稿写明它「目前还不能向你展示它的浏览器」（[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})），12-07 的第三方对照仍引帮助中心称「在预览期间你无法观看或接管那个浏览器」（[Duet 对 Dots 创始人实测]({{< relref "/docs/industry/sources/community/2026-12-07-claude-duet-vs-openai-dots-nikhil-shukla" >}})）。12-10 的发布文回顾，研究预览初期用户看不到它浏览网站，登录这类任务可能卡住（[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})）。实测中也有体现：施言转述的一则 Reddit 案例中，Duet 投递简历时卡在 Cloudflare 验证码，既不能自己通过，也没有顺利交给用户接手（[施言：十个海外案例]({{< relref "/docs/industry/sources/community/2026-11-10-shiyan-ten-overseas-cases" >}})，二手转述，无原帖链接）。当时的第三方对照一致写 Dots、Muse 可以让用户查看或接管，Duet 不行（[LaoZhang：入门成本对比]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}})、[aiagentslibrary：Duet 与 Muse]({{< relref "/docs/industry/sources/community/2026-10-22-aiagentslibrary-duet-vs-muse" >}})、[PM九筒：什么是 Personal Agent]({{< relref "/docs/industry/sources/community/2026-10-28-pmjiutong-what-is-personal-agent" >}})）。

12-10 起，官方称用户「现在你可以观看它的浏览器、随时接管」，完成登录或付款这类步骤后交还（[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})）。帮助文档和安全文章写明接管的边界（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})、[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）：

- 用户在 Claude 请求时或它打开某个网站时可以接管；接管期间 Claude 不看页面，也不截图。
- 交还后 Claude 用包括截图在内的工具继续，能读到页面上的内容，包括用户输入但没有提交的内容，并使用用户已登录的账户。浏览器会尝试隐藏密码、卡号等字段，但官方承认「它可能无法识别每一个」。
- 不交还时，浏览器窗口在 Claude 继续之前关闭，未提交的内容丢失。只需登录时，官方建议用安全登录提示而不是接管。

产品页 12-10 版另称，经用户许可，Duet「可以切换到你的 Chrome 浏览器」，浏览用户已登录的站点（[产品页]({{< relref "/docs/claude-duet/sources/official/2026-11-05-product-page" >}})），但没有说明切换方式和适用平台。

Velocity Curve 横评到 12-19 版的对照表仍写 Duet「目前無法看它操作瀏覽器」（[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})），已与官方说法不符。与其他产品的对照见 [Muse：运行环境]({{< relref "/docs/muse/analysis/runtime" >}})、[Dots：运行环境]({{< relref "/docs/dots/analysis/runtime" >}})。

推断：预览期的发布稿用的是「目前还不能」，12-10 补上了观看与接管，但把可见性限制在接管前后的交接点上，与凭证只在浏览器机器上解密的设计保持一致；资料里没有用户对接管功能的实测。

## 工作的层级

有用户描述了 Duet 内部的权限层级：顶层能看到所有工作线但没有底层权限，频道权限更多但上下文受限，频道派生的子线程在特定的代码沙箱里工作时权限还可以再收窄（[fig.blue]({{< relref "/docs/claude-duet/sources/community/2026-10-29-figblue-duet-is-the-future" >}})）。12 月的用户资料给出类似的描述：用户只和一个 Claude 对话，大任务由它在后台起 helper，进度在 Tasks 页，用户不挑选、不命名 helper（[Grok Bot 与 Duet 配置]({{< relref "/docs/industry/sources/community/2026-12-11-crumpy-grok-bot-duet-setup" >}})）；另有用户 11-08 称一次 Duet 语音通话里有两个 Claude，一个与用户对话、一个干活，用户的话原样传过去，干活一侧的追问不会回传（[Duet 短臂私人助理]({{< relref "/docs/claude-duet/sources/community/2026-11-08-duet-review-short-arms" >}})，作者自己的归因）。这些都是单个用户的描述，官方资料没有对应说明。

Qiita 作者称 Duet 自己说后台运行的是 Claude Code，但那个会话不出现在 claude.ai/code 的会话列表中（[Qiita Duet 盯守与手机开发]({{< relref "/docs/claude-duet/sources/community/2026-12-09-qiita-duet-advent-watch-todo" >}})）。DC33 的作者核查本机后指出，Claude Code 2.1.341 的帮助中没有 Duet 命令，而 Mac 版 Claude 桌面应用里有 Duet 邀请路由和对「ClaudeDuet」用户代理的检查，他推断「Duet 是一个自己的客户端」，共享 Claude 的连接器登录（[Duet 与 Claude Code]({{< relref "/docs/claude-duet/sources/community/2026-12-10-duet-and-claude-code" >}})）。

## 后台工作慢、用量大

官方说较大的任务（财务模型、演示文稿）需要更多模型轮次和后台工作（[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})），这些工作计入套餐用量（见[开放与价格]({{< relref "/docs/claude-duet/analysis/access-pricing" >}})）。Claire Vo 称手机界面本身轻快，但邮件、幻灯片、编辑、社交等多个线程常要 10 分钟以上才完成、返回或请求权限（[Claire Vo 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-26-chatprd-claire-vo-duet-review" >}})）；ChatPRD 的九项任务横评也说 Duet「很慢」（[ChatPRD：九项任务]({{< relref "/docs/industry/sources/community/2026-10-29-chatprd-four-agents-nine-tasks" >}})）。fig.blue 的感受相反，称 Duet 响应快，先给简短回复、把工作放到后台（[fig.blue]({{< relref "/docs/claude-duet/sources/community/2026-10-29-figblue-duet-is-the-future" >}})）。两者并不矛盾：前者说的是任务完成时间，后者说的是对话响应。11 月的同题测试给出了数字：AIMultiple 定时监测任务的耗时中位数 11 分钟，事实核查 13 分钟，Dots 分别为 4 分钟（[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})）；Zoya Vasquez 称有些任务十多分钟才有结果（[Zoya Vasquez：同题三智能体]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})）；六任务实测中对话响应约 30 秒至 1.5 分钟（[六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}})）。

## 云端能做与不能做的事

用户实测补充了这台云端计算机的边界：

| 观察 | 资料 |
| --- | --- |
| 在云端机器上安装依赖前先征求同意，在分支与 main 上分别跑测试，把补丁和输出交给用户 | [Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}}) |
| 能访问用户自己的 fork，请求访问第三方仓库被拒后无法重试，不能代发 PR 评论 | [Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}}) |
| 没有合并权限，代码改动以拉取请求交回，由用户合并 | [automateherlife：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-11-claude-duet-first-day" >}})、[Natalie Walls：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-13-natalie-walls-first-day" >}}) |
| 看不到已部署的线上页面或预览，无法确认改动真正上线；Cloudflare 控制台的令牌、密钥等步骤仍须用户自己做 | [Natalie Walls：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-13-natalie-walls-first-day" >}}) |
| 多个任务在后台同时运行，新任务不打断旧任务；作者提醒不能外推到无限并行 | [AI超元域：实测复盘]({{< relref "/docs/claude-duet/sources/community/2026-10-29-claude-duet-workflow-review" >}})、[Susan Sly：三款对比]({{< relref "/docs/claude-duet/sources/community/2026-11-27-claude-duet-review-muse-grok" >}}) |
| 不使用用户在 Claude 里设置好的项目指令，规则要在主聊天里告诉它，存进它自己的笔记 | [automateherlife：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-11-claude-duet-first-day" >}}) |
| 预览期看不到笔记本电脑上的文件与本地 Claude Code、Cowork 会话；有用户用一个由定时 Cowork 任务每天更新的 Google Drive 文件夹交换笔记 | [Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}})、[automateherlife：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-11-claude-duet-first-day" >}})、[Duet 三周长测]({{< relref "/docs/claude-duet/sources/community/2026-11-15-claude-duet-three-week-test" >}}) |
| 定期执行能读 Gmail 并报告，但写不进 GitHub，手动添加仓库对定期执行不生效；改为定期执行只报告、写仓库交给任务线程后跑通（11-30 至 12-03） | [Duet 三日试用]({{< relref "/docs/claude-duet/sources/community/2026-12-04-shumatsu-duet-three-days" >}}) |
| 打不开用户的 Discord 服务器和 Apps Script，改为给出可粘贴的指令（12-11） | [Medium Duet 首日实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-medium-first-day-duet" >}}) |
| 云端对话读不到本机的全局 CLAUDE.md 和只放在电脑上的 skill，只能用账号里和内建的；要用就得把内容贴进主对话、维护两份（Duet 自己的回答，12-11） | [Coolkid Duet 实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-coolkid-duet-review" >}}) |
| 从 Duet 启动的 Claude Code 会话在克隆阶段因账号没连 GitHub 几秒内失败，Duet 出卡片前没有检查，失败会话不能恢复；随后 Duet 还误报会话「还在启动中」 | [Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}}) |

## 12-10 起正式接到用户电脑

研究预览期间，帮助文档写的是 Duet 看不到用户计算机上的文件，第三方的 12-02、12-03 对照也把 Duet 列为纯云端、不能读本地文件（[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})、[十款常驻智能体对照]({{< relref "/docs/industry/sources/community/2026-12-03-beyond-chatbot-always-on-agents" >}})）。但用户资料里已经出现通往本机的途径：4Spot Consulting 11-18 的录屏中，Duet 出示标注「Message to Claude」的批准卡，把任务转交给作者电脑（「Your computer」）上的 Claude 会话，作者称「手机是前门，而工作发生在你的文件和工具所在的地方」（[4Spot：Duet 评测]({{< relref "/docs/claude-duet/sources/community/2026-11-18-claude-duet-review-4spot" >}})）；No Code MBA 称引导设置中可以选择连接用户的计算机（[No Code MBA：初次设置]({{< relref "/docs/claude-duet/sources/community/2026-11-11-nocode-mba-duet-review" >}})）；三周长测的作者 11-15 写到 Duet 团队已宣布可与 Claude Code 会话协作，包括在用户电脑上运行的会话（[Duet 三周长测]({{< relref "/docs/claude-duet/sources/community/2026-11-15-claude-duet-three-week-test" >}})）；PC Watch 12-04 至 12-05 的实测中，Duet 已能把作业交给 PC（[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})）。据 Kushal Banda 转述，Duet 产品负责人 Karan Ahuja 在 X 上称跨对话、Cowork、Claude Code、本地对话的「全局编排器」是团队愿景（[Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}})）。

12-10 起官方写明这一层。安全文章改称 Duet 是一个智能体，「使用一台云端计算机，或者在你允许时使用你自己的计算机」（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）。具体有两条路：

- **Mac 应用直接用这台 Mac**：可开启 computer use（beta、默认关闭，Team 和 Enterprise 须所有者先开启），Claude 可在用户允许的应用中查看、点击、输入，「你是逐个应用批准，而不是逐个步骤批准」，完全控制时能看见整个屏幕；工作时截图，Mac 锁定时也截，截图随对话保存。也可添加只读文件夹，不能添加系统或源代码文件夹，文件在 Anthropic 服务器上处理（[帮助：Mac 版安装使用]({{< relref "/docs/claude-duet/sources/official/2026-12-10-help-install-use-mac" >}})、[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})）。帮助文档的局限一节相应改为：它看不到用户电脑上的文件，但附加、放入或用 Mac 应用打开的文件除外（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。
- **启动或联络 Claude Code 会话和项目**：可以从应用内启动项目或 Claude Code 会话，并选择它能读取和操作什么（[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})）。有用户看到启动卡可选位置「云端」或「你的电脑」、仓库或无仓库、权限 Auto / Accept edits / Plan，预选 Auto（[Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}})）；另有用户在 Web 版看到选「在自己的电脑上」时要求在该设备上本人确认（[Duet联动Claude Code实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-developersio-duet-claude-code" >}})）。本地 Claude Code 会话出现在 Duet 侧边栏、标为「你的电脑」（[Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}})）；PC Watch 称用 Claude Code「remote-control」连接的机器也会排进 Duet 的「计算机」列表（[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})）。有用户在 Windows 电脑上从 iOS 发起本机会话，会话里全局与项目 CLAUDE.md、记忆、本地 skill、hooks 都生效（[Coolkid Duet 实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-coolkid-duet-review" >}})）。它不能给经典项目发消息（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。

使用条件与限制：

| 项目 | 内容 | 资料 |
| --- | --- | --- |
| 从手机用 Mac | 须开启「从你的其他设备使用这台 Mac」；一次只能用一台 Mac，Mac 须唤醒、开着 Duet 并解锁；每 18 小时在 Mac 上确认一次本人 | [帮助：Mac 版安装使用]({{< relref "/docs/claude-duet/sources/official/2026-12-10-help-install-use-mac" >}}) |
| 受信任设备 | 首次从手机用电脑时，会被要求把该聊天限定于受信任设备，官方写明「此操作无法撤销」；有用户实测看到同样的提示，并被引导设置 passkey | [帮助：Mac 版安装使用]({{< relref "/docs/claude-duet/sources/official/2026-12-10-help-install-use-mac" >}})、[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})、[Innovatopia 两日实测]({{< relref "/docs/claude-duet/sources/media/2026-12-13-innovatopia-duet-two-day-test" >}}) |
| 电脑须在线 | PC 须开机联网并运行 Claude 桌面应用；离线时 Duet 报「会话未连接」，恢复连接后不自动执行 | [三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}}) |
| 只接续自己开的会话 | Duet 看不到直接在 PC 上开始的作业，只能接续 Duet 自己开的会话（可读不能接手）；Dots 能找到并接续 PC 上已开始的会话 | [三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}}) |
| 睡眠与定时 | 据 Duet 自述，不能把工作交给睡眠中的电脑，醒来后也不会自动交付；电脑端作业只能由用户当时的消息发起，定期执行和提醒不能发起；作者注明没找到官方规格。同一作者预设了清晨 5 点的定期执行，Duet 称 5 点整开始，而电脑记录显示 5:05 才从睡眠恢复 | [Innovatopia 两日实测]({{< relref "/docs/claude-duet/sources/media/2026-12-13-innovatopia-duet-two-day-test" >}}) |
| 回传方向 | 可以从 Duet 给 Claude Code 发消息，反过来不行，结果要用户自己转述（12-03） | [Duet 三日试用]({{< relref "/docs/claude-duet/sources/community/2026-12-04-shumatsu-duet-three-days" >}}) |
| 只读交代不是权限边界 | 默认权限为「自动」；作者交代只读，Claude Code 没改文件，却在目标文件夹外写了一份作业备忘；ComputingForGeeks 建议只读任务切到 Plan，但 Plan 模式仍会在工作区写计划文件 | [Innovatopia 两日实测]({{< relref "/docs/claude-duet/sources/media/2026-12-13-innovatopia-duet-two-day-test" >}})、[Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}}) |
| 桌面应用同步 | 有用户报告：能在桌面应用开新会话、不必逐个设置 Remote Control 就能看到旧会话；但归档只单向同步，在 Duet 界面输入「/」不弹 skill 清单 | [Coolkid Duet 实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-coolkid-duet-review" >}}) |

审批方面的出入（发布文称不必每次出权限卡、帮助文档称设计为先问）见[安全]({{< relref "/docs/claude-duet/analysis/security" >}})。

推断：Duet 本身仍在云端运行，接到本机的工作由 Mac 应用的 computer use 或本机的 Claude Code 会话完成，Duet 起的是派发和转述的作用，这与 12-10 发布文把 Duet 称为「一个跨其他 Claude 产品协调的场所」一致（[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})）。由此也解释了电脑须醒着、定时任务不能派发本机作业这些限制。

## 12 月中旬的实测：环境会清空，登录不保存

- 有用户 12-13 把 Duet 与家里常开的 Claude Code 机器对照：Duet 的云端计算机能跑 Docker 容器，但作者无法从自己家里的浏览器打开里面的应用；据作者让 Duet 自测，工作环境在一段时间不活动后会被清掉（[Medium：Duet 成本对照]({{< relref "/docs/claude-duet/sources/community/2026-12-13-medium-duet-vs-always-on-machine" >}})）。
- 云端浏览器里的登录不保存，每次都要用户本人重新输入（12-13 的报告；12-18 起有保存登录 beta，见下节）；有开发者因此为自己的网站写了 MCP 服务器，改走连接器（[Medium：Duet 登录与 MCP]({{< relref "/docs/claude-duet/sources/community/2026-12-13-medium-duet-login-mcp-server" >}})，见[连接器]({{< relref "/docs/claude-duet/analysis/connectors" >}})）。
- 从 Duet 打开 Claude Code 会话时，选本机要先完成设备验证，选云端则可直接开，云端会话是 Anthropic 托管的 Linux 容器（[Moksa：Duet 台湾实测]({{< relref "/docs/claude-duet/sources/community/2026-12-13-moksa-duet-taiwan-test" >}})）。驱动本机会话依赖 Remote Control：有用户重启家中主机后 Remote Control 停了，Duet 一度显示已连接，实为过期状态，最后让 Duet 把它设成 systemd 服务（[Medium：Duet 成本对照]({{< relref "/docs/claude-duet/sources/community/2026-12-13-medium-duet-vs-always-on-machine" >}})）。
- 同一作者称 Duet 写同样的代码约 30 分钟、家中机器约 20 分钟，并注明只是印象、没有计时；Duet 自述长任务交给单独线程、开始时要重读指令和记忆，作者注明没有官方确认（[Medium：Duet 成本对照]({{< relref "/docs/claude-duet/sources/community/2026-12-13-medium-duet-vs-always-on-machine" >}})）。

## 12 月下旬：登录可以保存，浏览器的所在地不明

- **保存登录**：12-18 起，云端浏览器可以保存网站登录供下次使用，适用于网页、Mac 和 iOS，Claude 与 Duet 通用，先在美国的 Pro、Max、Ultra 推出（[保存登录 beta]({{< relref "/docs/claude-duet/sources/official/2026-12-18-saved-logins-browser-tasks" >}})）。批准方式和密钥归属见[安全]({{< relref "/docs/claude-duet/analysis/security" >}})。
- **接管的一手描述**：Sergio Reis 称可以看着 Duet 在云端浏览器里点击，随时按「接管」处理登录或两步验证，再交还；文中没有写具体网站和结果（[10 小时实测]({{< relref "/docs/claude-duet/sources/community/2026-12-14-sergio-10-hours" >}})）。
- **地区影响结果**：LabHounds 从巴基斯坦看 Make 的价格是 10.59 美元，Duet 的云端浏览器看到的是 16 美元，截图证明它读得没错。Duet 说不出自己的浏览器在哪个国家，只知道显示美元和 UTC 时钟（[LabHounds 成本实测]({{< relref "/docs/claude-duet/sources/community/2026-12-15-labhounds-cost-review" >}})）。推断：用 Duet 查价、比价时，得到的可能不是用户所在地的价格。
- **合上电脑后继续**：Sergio Reis 交代核对三份发票后合上笔记本，约四十分钟后收到完成的汇总（[10 小时实测]({{< relref "/docs/claude-duet/sources/community/2026-12-14-sergio-10-hours" >}})）。四个定价页的查询约 2 分钟（[LabHounds 成本实测]({{< relref "/docs/claude-duet/sources/community/2026-12-15-labhounds-cost-review" >}})）。
- **与 Claude Code 会话的边界**（研究预览期）：启动卡的位置当时只能选云端，仓库要写成 `owner/repo` 才能填入，指定带 API 密钥的环境会被拒绝（[Duet 与 Claude Code 搭配]({{< relref "/docs/claude-duet/sources/community/2026-12-07-accenture-duet-claude-code" >}})）。12-10 之后的启动卡已可选「你的电脑」，能否指定环境没有新资料。
- 普通 Claude 应用也在推出自己的云端浏览器（[用错 Duet 的 60 小时]({{< relref "/docs/claude-duet/sources/media/2026-12-26-android-police-duet-60-hours" >}})、[保存登录 beta]({{< relref "/docs/claude-duet/sources/official/2026-12-18-saved-logins-browser-tasks" >}})）。推断：只为完整读网页而用 Duet 的理由会减弱，Duet 的差别更集中在主动性和跨产品协调上。

## 资料缺口

- 云端计算机和浏览器虚拟机的官方规格、是否每个用户独占、休眠与回收机制、并发与超时上限（目前只有用户观测）。
- 多个频道、并行任务是否共用同一台计算机。
- 「切换到你的 Chrome 浏览器」的方式、前提和适用平台。
- Windows 电脑：官方只列 Mac 应用，Windows 上能否用 computer use 与文件夹、本机 Claude Code 会话需要哪些前提。
- 定期执行不能发起电脑端作业、睡眠电脑不能接任务的官方说明（目前只有 Duet 自述）。
- 用户对 12-10 新增的浏览器接管、Mac computer use 的详细实测；云端浏览器的出口地区与能否选择。
- 用户对 Duet 运行环境的实测（资料库目前没有 `exploration/` 资料）。

## 主要资料

- 官方：[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})（云端计算机与浏览器、可观看接管、启动 Claude Code 会话与项目、Mac computer use）、[帮助：Mac 版安装使用]({{< relref "/docs/claude-duet/sources/official/2026-12-10-help-install-use-mac" >}})（Mac 应用的 computer use、文件夹、从手机用 Mac 的条件）、[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})（12-10 版：浏览器虚拟机分离、接管边界、使用用户自己的计算机、部分网站阻止）、[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})（接管后可见内容、本机文件局限、受信任设备）、[产品页]({{< relref "/docs/claude-duet/sources/official/2026-11-05-product-page" >}})（切换到用户 Chrome）、[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})（虚拟机与浏览器、预览期不能展示浏览器）、[帮助：托管浏览器标识]({{< relref "/docs/claude-duet/sources/official/2026-11-04-help-hosted-browser-identification" >}})（托管浏览器标识）、[学院教程：主动处理日常任务]({{< relref "/docs/claude-duet/sources/official/2026-11-30-use-claude-duet-proactively-handle-tasks" >}})（云端自己的计算机）
- 媒体：[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})（派发 PC 作业的条件、离线、只接续自己的会话）、[Innovatopia 两日实测]({{< relref "/docs/claude-duet/sources/media/2026-12-13-innovatopia-duet-two-day-test" >}})（睡眠电脑、受信任设备、只读交代仍写入）
- 社区：[三产品技术比较]({{< relref "/docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison" >}})（虚拟机类型与规格）、[Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}})（Claude Code 启动卡、云端会话环境、GitHub 失败、云端浏览器登出）、[Coolkid Duet 实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-coolkid-duet-review" >}})（云端读不到本机设置、本机会话继承设置、同步缺口）、[Duet联动Claude Code实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-developersio-duet-claude-code" >}})（在自己电脑上启动需本人确认）、[Duet 三日试用]({{< relref "/docs/claude-duet/sources/community/2026-12-04-shumatsu-duet-three-days" >}})（定期执行写不进 GitHub、单向消息）、[Duet 与 Claude Code]({{< relref "/docs/claude-duet/sources/community/2026-12-10-duet-and-claude-code" >}})（Duet 是独立客户端的推断）、[Qiita Duet 盯守与手机开发]({{< relref "/docs/claude-duet/sources/community/2026-12-09-qiita-duet-advent-watch-todo" >}})（后台 Claude Code）、[Grok Bot 与 Duet 配置]({{< relref "/docs/industry/sources/community/2026-12-11-crumpy-grok-bot-duet-setup" >}})（后台 helper）、[Duet 短臂私人助理]({{< relref "/docs/claude-duet/sources/community/2026-11-08-duet-review-short-arms" >}})（网站拦截、两个 Claude）、[Medium Duet 首日实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-medium-first-day-duet" >}})（打不开 Discord）、[Duet 三周长测]({{< relref "/docs/claude-duet/sources/community/2026-11-15-claude-duet-three-week-test" >}})（预览期无本地上下文、Drive 变通）、[Duet 对 Dots 创始人实测]({{< relref "/docs/industry/sources/community/2026-12-07-claude-duet-vs-openai-dots-nikhil-shukla" >}})（预览期不能观看接管）、[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})（纯云端的局限、过时表述）、[四款并行两周体验]({{< relref "/docs/industry/sources/community/2026-12-10-vaullabs-fall-for-grokbot" >}})（「始终在线」的观点）、[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})、[十款常驻智能体对照]({{< relref "/docs/industry/sources/community/2026-12-03-beyond-chatbot-always-on-agents" >}})（预览期纯云端口径）、[4Spot：Duet 评测]({{< relref "/docs/claude-duet/sources/community/2026-11-18-claude-duet-review-4spot" >}})（转交电脑上的 Claude 会话）、[No Code MBA：初次设置]({{< relref "/docs/claude-duet/sources/community/2026-11-11-nocode-mba-duet-review" >}})（可选连接计算机）、[Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}})（依赖、测试、仓库权限、全局编排器）、[Natalie Walls：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-13-natalie-walls-first-day" >}})（看不到线上页面）、[automateherlife：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-11-claude-duet-first-day" >}})（无合并权限、项目指令）、[AI超元域：实测复盘]({{< relref "/docs/claude-duet/sources/community/2026-10-29-claude-duet-workflow-review" >}})、[Susan Sly：三款对比]({{< relref "/docs/claude-duet/sources/community/2026-11-27-claude-duet-review-muse-grok" >}})（并行）、[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})、[Zoya Vasquez：同题三智能体]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})、[六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}})（耗时）、[fig.blue]({{< relref "/docs/claude-duet/sources/community/2026-10-29-figblue-duet-is-the-future" >}})（权限层级）、[Claire Vo 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-26-chatprd-claire-vo-duet-review" >}})、[ChatPRD：九项任务]({{< relref "/docs/industry/sources/community/2026-10-29-chatprd-four-agents-nine-tasks" >}})（速度）、[LaoZhang：入门成本对比]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}})、[aiagentslibrary：Duet 与 Muse]({{< relref "/docs/industry/sources/community/2026-10-22-aiagentslibrary-duet-vs-muse" >}})、[PM九筒：什么是 Personal Agent]({{< relref "/docs/industry/sources/community/2026-10-28-pmjiutong-what-is-personal-agent" >}})（预览期与 Dots、Muse 对照）、[施言：十个海外案例]({{< relref "/docs/industry/sources/community/2026-11-10-shiyan-ten-overseas-cases" >}})（验证码案例，二手）、[Medium：Duet 成本对照]({{< relref "/docs/claude-duet/sources/community/2026-12-13-medium-duet-vs-always-on-machine" >}})（Docker、环境清空、Remote Control、速度）、[Medium：Duet 登录与 MCP]({{< relref "/docs/claude-duet/sources/community/2026-12-13-medium-duet-login-mcp-server" >}})（登录不保存）、[Moksa：Duet 台湾实测]({{< relref "/docs/claude-duet/sources/community/2026-12-13-moksa-duet-taiwan-test" >}})（云端 Claude Code 容器、设备验证）
- 2027-01-01 补充：官方 [保存登录 beta]({{< relref "/docs/claude-duet/sources/official/2026-12-18-saved-logins-browser-tasks" >}})（保存登录）；媒体 [用错 Duet 的 60 小时]({{< relref "/docs/claude-duet/sources/media/2026-12-26-android-police-duet-60-hours" >}})（云端浏览器的用途）；社区 [LabHounds 成本实测]({{< relref "/docs/claude-duet/sources/community/2026-12-15-labhounds-cost-review" >}})（浏览器地区与查价耗时）、[10 小时实测]({{< relref "/docs/claude-duet/sources/community/2026-12-14-sergio-10-hours" >}})（接管、合上电脑后完成）、[Duet 与 Claude Code 搭配]({{< relref "/docs/claude-duet/sources/community/2026-12-07-accenture-duet-claude-code" >}})（启动卡限制）。
