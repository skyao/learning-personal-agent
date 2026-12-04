---
title: "Claude Duet：交互渠道"
linkTitle: "交互渠道"
weight: 50
analyzedAt: 2026-12-04
sourcesUntil: 2026-12-03
description: >
  Claude Duet 是独立应用，iOS、Android 与 claude.ai 都能用，11 月下旬起有用户在 Claude 桌面应用侧边栏和 CarPlay 中使用；交流方式是打字或语音，主对话 Everything 加若干频道；对外只经批准从用户账号发邮件和 Slack 消息，不打电话、不发短信，只能单人使用。
---

## 概要

- Duet 是与主 Claude 应用分开的独立应用，官方列出 iOS、Android 与 claude.ai。11 月下旬起，有用户称 Duet 出现在 Claude 桌面应用的侧边栏，三端同步、手机上开始的对话可以在电脑上接着说；也有用户 12-02 称桌面应用里还没有。另有用户在车上经 CarPlay 用语音委托任务。
- 交流方式像给人发消息：打字或语音，主对话 Everything 加若干主题频道，频道可以分组；手机底部是 Chat、Tasks、Make 三个标签。The Verge 描述建议以卡片呈现，左右滑动隐藏或接受。
- 语音：iPhone 应用有语音模式，网页端只有听写；有用户在电脑端用「说话」按钮像打电话一样连续对话。
- 对外沟通只有经批准的一条路：从已连接的账号发邮件、发 Slack 消息（消息带「sent with Claude」标签）。官方教程再次写明它不打电话、不向别人发短信。Duet 也不进 Teams 或 Slack 频道。
- 界面评价高，短板是只能单人使用，频道不能与他人共享；网页端对屏幕阅读器不够友好。

## 独立应用，以手机为主

发布稿称 Duet「存在于自己的应用中，与主 Claude 应用分开」，提供 iOS、Android 与 claude.ai，从早期用户那里学到的东西将决定两者如何协同（[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})）。帮助文档要求加入候补名单时选择 iPhone 或 Android，邀请邮件在手机上打开，访问权限与候补名单所用邮箱及手机上的 Apple 或 Google 账号绑定（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。

桌面端的资料互相矛盾：Claire Vo 测试 TestFlight 早期版本时 Duet 没有桌面应用，她认为仅限手机的体验与她工作的地方脱节（[Claire Vo 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-26-chatprd-claire-vo-duet-review" >}})）；fig.blue 则提到桌面应用可以访问用户允许的本地主机（[fig.blue]({{< relref "/docs/claude-duet/sources/community/2026-10-29-figblue-duet-is-the-future" >}})）；Alarcon 称领取限额重置的按钮只在网页或桌面应用中，Duet 手机应用不显示（[Alarcon：第一天]({{< relref "/docs/claude-duet/sources/community/2026-10-29-chris-alarcon-first-day" >}})）。11 月下旬的资料出现了新的说法：Mike Murphy 称 Duet 已出现在 Claude 桌面应用和 claude.ai 的侧边栏（[Mike Murphy：设置指南]({{< relref "/docs/claude-duet/sources/community/2026-11-25-claude-duet-setup-guide" >}})），Taylor 11-13 和 Jovin 12-02 则称桌面应用里还没有（[Taylor 拆解]({{< relref "/docs/claude-duet/sources/community/2026-11-13-claude-duet-teardown-blind-developer" >}})、[Jovin：重置 1 到 4 次]({{< relref "/docs/claude-duet/sources/community/2026-12-02-jovin-duet-usage-resets" >}})）。见下文「桌面、网页与车载入口」。

## 主线程、频道与 Everything

用户通过打字或语音，在同一个持续的对话线程里给 Duet 发消息（[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})）；主线程保持在一处，可以为不同主题建独立频道，频道共享同一份记忆（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。

评测者描述的界面：「Everything」汇总所有请求，频道是针对单一工作流的独立聊天，分组把频道归在一起；在 Everything 里让它规划下周内容，它会自己拆成任务并归到各频道；任务卡、按钮选项设计得好（[Aakash 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-31-aakash-claude-duet-review" >}})）。fig.blue 称可以用 Cmd-k 调出频道列表切换（[fig.blue]({{< relref "/docs/claude-duet/sources/community/2026-10-29-figblue-duet-is-the-future" >}})）。

语音方面，fig.blue 认为 Duet 的语音交互只是「美化版的语音转文字」，Dots 在语音上仍占优（[fig.blue]({{< relref "/docs/claude-duet/sources/community/2026-10-29-figblue-duet-is-the-future" >}})）。

## 不打电话、不发短信，经批准从用户账号发邮件

帮助文档写明 Duet「不会给其他人打电话或发送短信」；经用户批准，它可以从已连接的账号发送电子邮件（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。资料中没有 Duet 拥有自己的邮箱、号码或对外身份的说法；对外沟通都以用户的账号进行，发出前需要批准（见[安全]({{< relref "/docs/claude-duet/analysis/security" >}})）。

与其他产品对照：Instinct 通过短信、iMessage、WhatsApp、电话工作，Muse 有 App 和 WhatsApp，Duet 则在应用内给用户发消息，「仍不能发短信或打电话」（[LaoZhang：入门成本对比]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}})、[Aakash 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-31-aakash-claude-duet-review" >}})、[Top5Apps]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})）。Aakash 把这一点列为他仍首选 Instinct 的原因之一（[Aakash 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-31-aakash-claude-duet-review" >}})）。

## 桌面、网页与车载入口

| 入口 | 观察 | 资料 |
| --- | --- | --- |
| iOS、Android 应用 | 官方入口，通知发到手机；底部 Chat、Tasks、Make 三个标签，可加 Channels | [学院教程：主动处理日常任务]({{< relref "/docs/claude-duet/sources/official/2026-11-30-use-claude-duet-proactively-handle-tasks" >}}) |
| claude.ai 网页 | 侧边栏有 Duet 入口，可能藏在「更多」下，需「编辑侧边栏」拖出；右上角 Show Tasks、Show Make、New Session | [Mike Murphy：设置指南]({{< relref "/docs/claude-duet/sources/community/2026-11-25-claude-duet-setup-guide" >}})、[Jovin：重置 1 到 4 次]({{< relref "/docs/claude-duet/sources/community/2026-12-02-jovin-duet-usage-resets" >}}) |
| Claude 桌面应用 | Mike Murphy 称已出现在侧边栏，三端保持同步，桌面侧边栏有二维码可扫码装手机应用；Jovin 称桌面应用里还没有 | [Mike Murphy：设置指南]({{< relref "/docs/claude-duet/sources/community/2026-11-25-claude-duet-setup-guide" >}})、[Jovin：重置 1 到 4 次]({{< relref "/docs/claude-duet/sources/community/2026-12-02-jovin-duet-usage-resets" >}}) |
| 手机与电脑接续 | note.com 作者在手机上开始的对话可在电脑上原样继续 | [note.com：语音实务 14/17]({{< relref "/docs/claude-duet/sources/community/2026-12-01-duet-voice-office-test-14-17" >}}) |
| CarPlay | 有用户在近 5 小时的车程中经 CarPlay 打开 Duet，让它找到刚听完的节目文字稿并做速查表，到达时已有可编辑的成果 | [长途开车实测]({{< relref "/docs/claude-duet/sources/community/2026-12-01-streamlined-duet-long-drive" >}}) |

印度上线的报道同样只列 iOS、Android 与 claude.ai（[Duet 印度上线]({{< relref "/docs/claude-duet/sources/media/2026-11-25-businessline-duet-india-team-beta" >}})）。官方资料没有提到桌面应用和 CarPlay。

## 语音与无障碍

- iPhone 应用有语音模式，网页端没有完整的语音模式，只有听写；作者上次查看时语音选项只有 4 个（[Taylor 拆解]({{< relref "/docs/claude-duet/sources/community/2026-11-13-claude-duet-teardown-blind-developer" >}})）。
- note.com 的作者以语音为主要使用方式：电脑输入框右侧有「说话」按钮，不必每次点发送，可以像打电话一样连续对话；识别有小错（把「Duetさん」听成「データさん」），委托内容没有传错。作者指出 12-01 的帮助文档只写「输入文字，或录制语音消息」（[note.com：语音实务 14/17]({{< relref "/docs/claude-duet/sources/community/2026-12-01-duet-voice-office-test-14-17" >}})）。
- 盲人开发者 Taylor 的测试：iPhone 应用的 VoiceOver 基本可用，语音模式下 VoiceOver 会与语音同时朗读；网页端弹窗的选项按钮被 VoiceOver 读作灰色不可用，要用 Tab 才能到达（[Taylor 拆解]({{< relref "/docs/claude-duet/sources/community/2026-11-13-claude-duet-teardown-blind-developer" >}})）。
- note.com 作者提醒，在办公室说话会让周围人听到客户名称，任务一览也可能暴露其他工作的收件人（[note.com：语音实务 14/17]({{< relref "/docs/claude-duet/sources/community/2026-12-01-duet-voice-office-test-14-17" >}})）。

## 界面的新细节

- The Verge：界面极简，建议以卡片呈现，可以左右滑动隐藏或接受，作者称之为「待办清单版 Tinder」（[The Verge 一周实测]({{< relref "/docs/claude-duet/sources/media/2026-11-13-theverge-claude-duet-hands-on" >}})）。
- 主对话 Everything 汇总所有频道的任务并标出来源频道，可以直接驱动其他频道中的任务（[AgentConnect：路由与权限]({{< relref "/docs/industry/sources/community/2026-11-23-agentconnect-always-on-routing" >}})）；频道可以拖进分组（[Mike Murphy：设置指南]({{< relref "/docs/claude-duet/sources/community/2026-11-25-claude-duet-setup-guide" >}})）。
- 回复草稿不放进 Gmail 草稿夹，而是在任务卡片中逐封排列，每封带「发送」按钮（[note.com：语音实务 14/17]({{< relref "/docs/claude-duet/sources/community/2026-12-01-duet-voice-office-test-14-17" >}})）。
- Duet 发出的 Slack 消息带「sent with Claude」标签（[The Verge 一周实测]({{< relref "/docs/claude-duet/sources/media/2026-11-13-theverge-claude-duet-hands-on" >}})）；六任务实测中它提供「起草两条 Slack 回复」的快捷按钮（[六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}})）。
- UC Today 指出 Duet 与 Tasks in Gemini 完全不进 Teams，「活在自己的应用里」，Dots、Grok Bot 则能在 Slack 或 Teams 中出现（[UC Today 11-18]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}})）。

## 界面评价与单人限制

WIRED 称 Duet 的专用应用在导航和跟进进行中的任务方面「极其易用」，在六款中评为「最佳界面」（[WIRED：六款智能体]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})）。Aakash 称它「几乎就像 Claude 的一个简化视图」（[Aakash 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-31-aakash-claude-duet-review" >}})）。

Claire Vo 认为频道借用了 Slack 的理念，让每个项目有专属空间，但频道只用于组织一个人的工作，不能与他人共享；「Duet 显然是一个单人智能体」，不适合需要共享的小团队（[Claire Vo 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-26-chatprd-claire-vo-duet-review" >}})）。官方称 Team 与 Enterprise 套餐计划以后引入（见[开放与价格]({{< relref "/docs/claude-duet/analysis/access-pricing" >}})）。

## 资料缺口

- 桌面应用入口的官方说明；CarPlay 是否为正式支持的入口。
- 是否计划接入短信、WhatsApp 等外部渠道，或进入 Slack、Teams 频道。
- 多人共享频道或团队版的交互设计（Team 套餐已可开启 Duet，见[开放与价格]({{< relref "/docs/claude-duet/analysis/access-pricing" >}})）。
- 支持的语言清单（note.com 作者称官方没有一览，日语可用）。

## 主要资料

- 官方：[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})（独立应用、平台、主线程）、[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})（候补名单选手机、频道、不打电话不发短信）、[学院教程：主动处理日常任务]({{< relref "/docs/claude-duet/sources/official/2026-11-30-use-claude-duet-proactively-handle-tasks" >}})（底部标签、不打电话不发短信）
- 媒体：[The Verge 一周实测]({{< relref "/docs/claude-duet/sources/media/2026-11-13-theverge-claude-duet-hands-on" >}})（卡片界面、Slack 标签）、[Duet 印度上线]({{< relref "/docs/claude-duet/sources/media/2026-11-25-businessline-duet-india-team-beta" >}})（印度平台）、[WIRED：六款智能体]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})（最佳界面）、[UC Today 11-18]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}})（不进 Teams）
- 社区：[Mike Murphy：设置指南]({{< relref "/docs/claude-duet/sources/community/2026-11-25-claude-duet-setup-guide" >}})、[Jovin：重置 1 到 4 次]({{< relref "/docs/claude-duet/sources/community/2026-12-02-jovin-duet-usage-resets" >}})（桌面与网页入口）、[note.com：语音实务 14/17]({{< relref "/docs/claude-duet/sources/community/2026-12-01-duet-voice-office-test-14-17" >}})（语音连续对话、跨设备）、[Taylor 拆解]({{< relref "/docs/claude-duet/sources/community/2026-11-13-claude-duet-teardown-blind-developer" >}})（无障碍、语音模式）、[长途开车实测]({{< relref "/docs/claude-duet/sources/community/2026-12-01-streamlined-duet-long-drive" >}})（CarPlay）、[AgentConnect：路由与权限]({{< relref "/docs/industry/sources/community/2026-11-23-agentconnect-always-on-routing" >}})（Everything）、[六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}})、[Aakash 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-31-aakash-claude-duet-review" >}})（界面概念、与 Instinct 对比）、[Claire Vo 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-26-chatprd-claire-vo-duet-review" >}})（无桌面端、单人）、[fig.blue]({{< relref "/docs/claude-duet/sources/community/2026-10-29-figblue-duet-is-the-future" >}})（频道切换、语音、桌面应用）、[Alarcon：第一天]({{< relref "/docs/claude-duet/sources/community/2026-10-29-chris-alarcon-first-day" >}})（重置按钮不在手机端）、[LaoZhang：入门成本对比]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}})、[Top5Apps]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})（渠道对比）
