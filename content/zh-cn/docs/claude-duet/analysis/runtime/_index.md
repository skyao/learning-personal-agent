---
title: "Claude Duet：运行环境"
linkTitle: "运行环境"
weight: 10
analyzedAt: 2026-12-04
sourcesUntil: 2026-12-03
description: >
  Claude Duet 在 Anthropic 云端自己的计算机上工作，浏览器另放在一台专用虚拟机里，模型只能用固定命令驱动它，请求带 Claude-Agent 标记、IP 公开；截至 2026-12-03 用户仍看不到、不能接管这个浏览器，Duet 也看不到本机文件，但已有用户看到它把任务转交给用户电脑上的 Claude 会话。
---

## 概要

- 官方称 Duet 在云端「自己的计算机」上工作，带自己的浏览器，关掉应用、手机和电脑关着也继续运行（[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})、[学院教程：主动处理日常任务]({{< relref "/docs/claude-duet/sources/official/2026-11-30-use-claude-duet-proactively-handle-tasks" >}})）。多名用户证实合上笔记本、关掉手机后工作照常进行。
- 浏览器单独运行在一台云端专用虚拟机上，与模型和智能体所用的计算机分开；智能体只能用打开页面、点击、输入等固定命令驱动它，网站代码和 Cookie 留在浏览器机器上。这一层主要为凭证隔离服务（见[安全]({{< relref "/docs/claude-duet/analysis/security" >}})）。
- 浏览器的对外身份公开：帮助中心 11-04 写明，Anthropic 托管浏览器的请求在浏览器自身的 User-Agent 后加 `Claude-Agent` 标记，IP 地址发布在 `claude.com/.well-known/sail`，网站可以据此允许或拒绝，与 ClaudeBot 等爬虫分开设置。
- 环境对用户不透明，截至 2026-12-03 没有变：用户不能观看或接管浏览器，卡住时无法介入；Duet 看不到用户电脑上的文件和本地 Claude Code 会话，对已有的 Claude 作品只读。官方资料之外，有用户看到两种通往本机的途径：经「Message to Claude」批准卡把任务转交给用户电脑上的 Claude 会话；引导设置中可选择连接用户的计算机。官方没有说明。
- 虚拟机规格、持久化、休眠与回收、并发与超时，官方都没有公布。用户观察到多个任务可在后台并行，安装依赖前会征求同意，没有代码合并权限。
- 后台任务慢：多份实测称任务要十多分钟；AIMultiple 定时监测任务的耗时中位数 11 分钟，Dots 为 4 分钟。

## 云端计算机加一台专用浏览器虚拟机

发布稿称 Duet「有一台带自己浏览器的虚拟机」，不需要用户的笔记本或手机开着；用户发一条简短消息描述任务，它在后台自己决定用哪些应用和步骤，完成或需要审阅时通知用户（[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})）。帮助文档写明，对没有连接器的网站，Duet 使用「它在云端的自有浏览器」（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。

安全文章把浏览器和智能体分开描述：浏览器运行在云端一台专用虚拟机中，与模型及智能体所用的云计算机分离；智能体只通过一组固定命令（打开页面、点击、输入）驱动浏览器，网站代码和 Cookie 留在浏览器机器上，返回给智能体的是页面文本和下载内容；经浏览器上传的文件与消息接受同样的敏感信息检查（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）。登录时，密码在用户手机上加密，只在这台浏览器机器上解密（同上）。

完成的较大工作（研究报告、财务模型、幻灯片、仪表盘等）以文件形式出现在「制作（Make）」标签页（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。

## 浏览器的对外标识

帮助中心 11-04 的页面说明了 Anthropic 托管浏览器（agentic browser use）的识别方式，Claude Duet 是使用它的产品之一（[帮助：托管浏览器标识]({{< relref "/docs/claude-duet/sources/official/2026-11-04-help-hosted-browser-identification" >}})）：

- 它是运行在 Anthropic 基础设施上的真实浏览器，按用户指示完成任务，与 ClaudeBot、Claude-User、Claude-SearchBot 这些爬虫不同，网站对两者的设置相互独立。
- 请求的 User-Agent 是浏览器自身的字符串加 `Claude-Agent` 标记（示例含 `Claude-Agent/1.0`、`Chrome/154`、`Linux x86_64`），官方建议匹配标记而不是整个字符串。
- IP 地址发布在 `claude.com/.well-known/sail` 的 `Claude-Agent` 条目中，格式依据 IETF 草案 draft-kelley-webbotauth-sail-00（不是正式标准）。
- 任何人都能发送相同的 User-Agent，网站应同时核对来源 IP。网站允许与否，决定其用户能否让 Claude 服务借助这一浏览器在该站完成任务。

这是安全文章中「独特的 User-Agent、公开的 IP 地址」一说的具体落实（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）。浏览器的 User-Agent 写的是 Linux x86_64，与「云端专用虚拟机」的说法一致，但页面没有给出更多规格。

## 用户看不到浏览器，Duet 看不到本机

帮助文档列出的局限包括：用户不能观看 Duet 在浏览器中工作，也不能接管；它看不到用户的所有项目，也看不到用户计算机上的文件；它可以读取用户在 Claude 中的工作，但不能修改（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。发布稿也写明它「目前还不能向你展示它的浏览器」（[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})）。

这些限制在实测中都有体现。Chris Alarcon 第一天就碰到访问不到本地代码仓库、MacBook 和 Mac mini 的问题（[Alarcon：第一天]({{< relref "/docs/claude-duet/sources/community/2026-10-29-chris-alarcon-first-day" >}})）。施言转述的一则 Reddit 案例中，Duet 投递简历时卡在 Cloudflare 验证码，既不能自己通过，也没有顺利交给用户接手（[施言：十个海外案例]({{< relref "/docs/industry/sources/community/2026-11-10-shiyan-ten-overseas-cases" >}})，二手转述，无原帖链接）。

与其他跟踪产品对照，第三方资料的说法一致：Dots 的电脑可以由用户打开并接管，Muse 可以打开查看窗口、接管或停止任务，Duet 的浏览器则完全看不到（[LaoZhang：入门成本对比]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}})、[aiagentslibrary：Duet 与 Muse]({{< relref "/docs/industry/sources/community/2026-10-22-aiagentslibrary-duet-vs-muse" >}})、[PM九筒：什么是 Personal Agent]({{< relref "/docs/industry/sources/community/2026-10-28-pmjiutong-what-is-personal-agent" >}})）。详见 [Muse：运行环境]({{< relref "/docs/muse/analysis/runtime" >}})、[Dots：运行环境]({{< relref "/docs/dots/analysis/runtime" >}})。

推断：不让用户看到浏览器，和「智能体只能用固定命令操作浏览器、凭证只在浏览器机器上解密」的设计是一致的，可能是有意收窄的界面；但资料里没有 Anthropic 对这一取舍的解释，发布稿用的是「目前还不能」，说明它被当作待补的功能。

## 工作的层级与本地访问

有用户描述了 Duet 内部的权限层级：顶层能看到所有工作线但没有底层权限，频道权限更多但上下文受限，频道派生的子线程在特定的代码沙箱里工作时权限还可以再收窄；桌面应用可以访问用户允许的本地主机，作者只把它用于云端写完代码后的 QA 或部署（[fig.blue]({{< relref "/docs/claude-duet/sources/community/2026-10-29-figblue-duet-is-the-future" >}})）。这是单个用户的描述，官方资料没有对应说明。

桌面端的说法不一：发布稿列出的入口是 iOS、Android 与 claude.ai（[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})）；Claire Vo 测试 TestFlight 早期版本时没有桌面应用（[Claire Vo 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-26-chatprd-claire-vo-duet-review" >}})）；fig.blue 则提到桌面应用和本地主机访问。11 月下旬，Mike Murphy 称 Duet 已出现在 Claude 桌面应用的侧边栏（[Mike Murphy：设置指南]({{< relref "/docs/claude-duet/sources/community/2026-11-25-claude-duet-setup-guide" >}})），Jovin 12-02 则称桌面应用里还没有、要在 claude.ai 侧边栏找（[Jovin：重置 1 到 4 次]({{< relref "/docs/claude-duet/sources/community/2026-12-02-jovin-duet-usage-resets" >}})），桌面入口可能在逐步推出（见[交互渠道]({{< relref "/docs/claude-duet/analysis/channels" >}})）。

## 后台工作慢、用量大

官方说较大的任务（财务模型、演示文稿）需要更多模型轮次和后台工作（[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})），这些工作计入套餐用量（见[开放与价格]({{< relref "/docs/claude-duet/analysis/access-pricing" >}})）。Claire Vo 称手机界面本身轻快，但邮件、幻灯片、编辑、社交等多个线程常要 10 分钟以上才完成、返回或请求权限（[Claire Vo 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-26-chatprd-claire-vo-duet-review" >}})）；ChatPRD 的九项任务横评也说 Duet「很慢」（[ChatPRD：九项任务]({{< relref "/docs/industry/sources/community/2026-10-29-chatprd-four-agents-nine-tasks" >}})）。fig.blue 的感受相反，称 Duet 响应快，先给简短回复、把工作放到后台（[fig.blue]({{< relref "/docs/claude-duet/sources/community/2026-10-29-figblue-duet-is-the-future" >}})）。两者并不矛盾：前者说的是任务完成时间，后者说的是对话响应。11 月的同题测试给出了数字：AIMultiple 定时监测任务的耗时中位数 11 分钟，事实核查 13 分钟，Dots 分别为 4 分钟（[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})）；Zoya Vasquez 称有些任务十多分钟才有结果（[Zoya Vasquez：同题三智能体]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})）；六任务实测中对话响应约 30 秒至 1.5 分钟（[六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}})）。

## 云端能做与不能做的事

11 月的用户实测补充了这台云端计算机的边界：

| 观察 | 资料 |
| --- | --- |
| 在云端机器上安装依赖前先征求同意，在分支与 main 上分别跑测试，把补丁和输出交给用户 | [Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}}) |
| 能访问用户自己的 fork，请求访问第三方仓库被拒后无法重试，不能代发 PR 评论 | [Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}}) |
| 没有合并权限，代码改动以拉取请求交回，由用户合并 | [automateherlife：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-11-claude-duet-first-day" >}})、[Natalie Walls：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-13-natalie-walls-first-day" >}}) |
| 看不到已部署的线上页面或预览，无法确认改动真正上线；Cloudflare 控制台的令牌、密钥等步骤仍须用户自己做 | [Natalie Walls：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-13-natalie-walls-first-day" >}}) |
| 多个任务在后台同时运行，新任务不打断旧任务；作者提醒不能外推到无限并行 | [AI超元域：实测复盘]({{< relref "/docs/claude-duet/sources/community/2026-10-29-claude-duet-workflow-review" >}})、[Susan Sly：三款对比]({{< relref "/docs/claude-duet/sources/community/2026-11-27-claude-duet-review-muse-grok" >}}) |
| 不使用用户在 Claude 里设置好的项目指令，规则要在主聊天里告诉它，存进它自己的笔记 | [automateherlife：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-11-claude-duet-first-day" >}}) |
| 看不到笔记本电脑上的文件与本地 Claude Code 会话 | [Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}})、[automateherlife：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-11-claude-duet-first-day" >}}) |

## 通往用户电脑的两条途径

官方资料一直写 Duet 看不到用户计算机上的文件（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})），但两份用户资料描述了与本机的连接：

- 4Spot Consulting 的录屏中，Duet 出示标注「Message to Claude」的批准卡，把任务转交给作者电脑（「Your computer」）上的 Claude 会话，批准后请求发到那个会话；作者称「手机是前门，工作发生在你的文件和工具所在的地方」（[4Spot：Duet 评测]({{< relref "/docs/claude-duet/sources/community/2026-11-18-claude-duet-review-4spot" >}})）。
- No Code MBA 称引导设置会给 Claude 一台云端计算机，「并可以选择连接你的计算机」，使其能使用已登录的网站（[No Code MBA：初次设置]({{< relref "/docs/claude-duet/sources/community/2026-11-11-nocode-mba-duet-review" >}})）。

据 Kushal Banda 转述，Duet 产品负责人 Karan Ahuja 在 X 上称，跨对话、Cowork、Claude Code、本地对话的「全局编排器」是团队愿景，并预计「在下周末之前」消除大部分差距；作者强调这是说法，不是发布日期（[Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}})）。

推断：Duet 本身仍不碰本机，「转交」是把任务交给本机上另一个 Claude 会话去做，并经过批准卡。这与早期 fig.blue 提到的桌面应用本地主机访问可能是同一方向（[fig.blue]({{< relref "/docs/claude-duet/sources/community/2026-10-29-figblue-duet-is-the-future" >}})）。两条途径都只有单个用户的描述，官方资料没有说明其范围和授权方式。

## 资料缺口

- 云端计算机和浏览器虚拟机的规格、是否每个用户独占、是否持久、休眠与回收机制、并发与超时上限。
- 多个频道、并行任务是否共用同一台计算机。
- 「Message to Claude」转交和「连接你的计算机」的官方说明与授权方式；「全局编排器」的进展。
- 桌面应用入口的正式说明。
- 用户对 Duet 运行环境的实测（资料库目前没有 `exploration/` 资料）。

## 主要资料

- 官方：[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})（虚拟机与浏览器、不能展示浏览器）、[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})（浏览器虚拟机分离、固定命令）、[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})（局限清单、Make 标签页）、[帮助：托管浏览器标识]({{< relref "/docs/claude-duet/sources/official/2026-11-04-help-hosted-browser-identification" >}})（托管浏览器标识）、[学院教程：主动处理日常任务]({{< relref "/docs/claude-duet/sources/official/2026-11-30-use-claude-duet-proactively-handle-tasks" >}})（云端自己的计算机）
- 社区：[4Spot：Duet 评测]({{< relref "/docs/claude-duet/sources/community/2026-11-18-claude-duet-review-4spot" >}})（转交电脑上的 Claude 会话）、[No Code MBA：初次设置]({{< relref "/docs/claude-duet/sources/community/2026-11-11-nocode-mba-duet-review" >}})（可选连接计算机）、[Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}})（依赖、测试、仓库权限、全局编排器）、[Natalie Walls：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-13-natalie-walls-first-day" >}})（看不到线上页面）、[automateherlife：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-11-claude-duet-first-day" >}})（无合并权限、项目指令）、[AI超元域：实测复盘]({{< relref "/docs/claude-duet/sources/community/2026-10-29-claude-duet-workflow-review" >}})、[Susan Sly：三款对比]({{< relref "/docs/claude-duet/sources/community/2026-11-27-claude-duet-review-muse-grok" >}})（并行）、[Mike Murphy：设置指南]({{< relref "/docs/claude-duet/sources/community/2026-11-25-claude-duet-setup-guide" >}})、[Jovin：重置 1 到 4 次]({{< relref "/docs/claude-duet/sources/community/2026-12-02-jovin-duet-usage-resets" >}})（桌面入口）、[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})、[Zoya Vasquez：同题三智能体]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})、[六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}})（耗时）、[fig.blue]({{< relref "/docs/claude-duet/sources/community/2026-10-29-figblue-duet-is-the-future" >}})（权限层级、本地主机）、[Alarcon：第一天]({{< relref "/docs/claude-duet/sources/community/2026-10-29-chris-alarcon-first-day" >}})（无本机访问）、[Claire Vo 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-26-chatprd-claire-vo-duet-review" >}})（速度、无桌面端）、[ChatPRD：九项任务]({{< relref "/docs/industry/sources/community/2026-10-29-chatprd-four-agents-nine-tasks" >}})（速度）、[LaoZhang：入门成本对比]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}})、[aiagentslibrary：Duet 与 Muse]({{< relref "/docs/industry/sources/community/2026-10-22-aiagentslibrary-duet-vs-muse" >}})（与 Dots、Muse 对照）、[施言：十个海外案例]({{< relref "/docs/industry/sources/community/2026-11-10-shiyan-ten-overseas-cases" >}})（验证码案例，二手）
