---
title: "Claude Duet：交互渠道"
linkTitle: "交互渠道"
weight: 50
analyzedAt: 2026-12-14
sourcesUntil: 2026-12-13
description: >
  Claude Duet 是独立应用，2026-12-10 起官方入口为 iOS、Android、Mac 应用与网页 claude.ai/duet，另有用户在 Windows 版 Claude 桌面应用和 CarPlay 中使用；交流方式是打字或语音，主对话加若干频道，任务统一在 Tasks 标签页；对外只经批准从用户账号发邮件和 Slack 消息，不打电话、不发短信，经邮件和消息联系 Duet 官方称仍在建设中，只能单人使用。
---

## 概要

- Duet 是与主 Claude 应用分开的独立应用。12-10 退出研究预览时，官方入口从 iOS、Android、claude.ai 扩到 Mac 应用（Apple 芯片、macOS 26.5 或更高），网页地址为 claude.ai/duet。研究预览期间桌面端说法不一；12-13 有用户在 Windows 版 Claude 桌面应用的侧边栏看到 Duet 入口，官方没有列出 Windows。另有用户在车上经 CarPlay 用语音委托任务。
- 交流方式像给人发消息：打字或语音，主对话加若干主题频道，频道可以分组；12-10 起进行中、已保存和过去的任务统一在 Tasks 标签页，完成的工作在 Make 标签页。网页版开场仍建议改用手机。
- 语音：iPhone 应用有语音模式，网页端只有听写。12-10 的 Mac 应用有语音通话，最长一小时，用户切到别的应用时仍在听，官方称 Claude 可能不等用户点「发送」就按听到的请求行动。
- 对外沟通只有经批准的一条路：从已连接的账号发邮件、发 Slack 消息。12-10 版帮助文档仍写明它不打电话、不发短信；官方称正在增加经邮件和消息联系 Duet 的能力，截至 12-13 资料尚未上线。
- 界面评价高，短板是只能单人使用，频道不能与他人共享；Team 套餐 12-17 起开启 Duet，资料里仍没有共享频道的设计。

## 独立应用，覆盖手机、网页和 Mac

发布稿称 Duet「存在于自己的应用中，与主 Claude 应用分开」，提供 iOS、Android 与 claude.ai（[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})）。研究预览期间，加入候补名单时要选择 iPhone 或 Android，邀请邮件在手机上打开；12-10 起帮助文档删去了候补名单流程（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})，资料页收录说明记载）。多名用户在首次使用时强调它是与平时 Claude 不同的另一个应用（[Duet 首日试用四优点]({{< relref "/docs/claude-duet/sources/community/2026-12-01-duet-first-day-four-points" >}})、[首次试用：四任务四分钟]({{< relref "/docs/claude-duet/sources/community/2026-12-02-hiroaki-duet-first-four-tasks" >}})），Engadget 指出在手机上与 Duet 聊天须下载独立应用，Dots 则可经 ChatGPT 移动应用、短信和电话联系（[Duet 对 Dots]({{< relref "/docs/industry/sources/media/2026-12-08-claude-duet-vs-chatgpt-dots-engadget" >}})）。

12-10 起官方入口为 iOS、Android、Mac 和网页（[退出研究预览日志]({{< relref "/docs/claude-duet/sources/official/2026-12-10-out-of-research-preview" >}})、[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})）；产品页写「iOS、Android、Mac 桌面和网页 claude.ai/duet」，新增 macOS 下载（[产品页]({{< relref "/docs/claude-duet/sources/official/2026-11-05-product-page" >}})）。Mac 版帮助页写明（[帮助：Mac 版安装使用]({{< relref "/docs/claude-duet/sources/official/2026-12-10-help-install-use-mac" >}})）：

- Mac 版有自己的窗口，「使用与手机和网页上相同的账号、聊天和任务」；须 Apple 芯片与 macOS 26.5 或更高，其他 Mac 用 claude.ai/duet。
- 可用 Google、邮箱或组织单点登录，「通过 Apple 登录」在 Mac 应用中不可用；套餐和用量额度在网页购买，不在应用内购买。
- 应用与文件夹访问、从手机使用这台 Mac 等能力见[运行环境]({{< relref "/docs/claude-duet/analysis/runtime" >}})；Mac 应用暂时不能在通讯录中查找联系人。

研究预览期间桌面端的资料互相矛盾：Claire Vo 测试 TestFlight 早期版本时没有桌面应用，她认为仅限手机的体验与她工作的地方脱节（[Claire Vo 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-26-chatprd-claire-vo-duet-review" >}})）；fig.blue 则提到桌面应用（[fig.blue]({{< relref "/docs/claude-duet/sources/community/2026-10-29-figblue-duet-is-the-future" >}})）；Alarcon 称领取限额重置的按钮只在网页或桌面应用中（[Alarcon：第一天]({{< relref "/docs/claude-duet/sources/community/2026-10-29-chris-alarcon-first-day" >}})）；Mike Murphy 11 月下旬称 Duet 已出现在 Claude 桌面应用和 claude.ai 的侧边栏（[Mike Murphy：设置指南]({{< relref "/docs/claude-duet/sources/community/2026-11-25-claude-duet-setup-guide" >}})），Taylor 11-13 和 Jovin 12-02 则称桌面应用里还没有（[Taylor 拆解]({{< relref "/docs/claude-duet/sources/community/2026-11-13-claude-duet-teardown-blind-developer" >}})、[Jovin：重置 1 到 4 次]({{< relref "/docs/claude-duet/sources/community/2026-12-02-jovin-duet-usage-resets" >}})）。12-02、12-07 的第三方对照仍只列 iPhone、Android 与 claude.ai（[四款横评：谁值得付费]({{< relref "/docs/industry/sources/community/2026-12-02-dots-muse-duet-grok-bot-compared" >}})、[Duet 对 Dots 创始人实测]({{< relref "/docs/industry/sources/community/2026-12-07-claude-duet-vs-openai-dots-nikhil-shukla" >}})），这是 12-10 之前的口径。

## 主线程、频道与 Tasks

用户通过打字或语音，在同一个持续的对话线程里给 Duet 发消息（[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})）；12-10 版帮助文档写明，可以输入消息或录一条语音消息，主对话串保持在一处，可以为不同主题开单独的频道，频道共享同一份记忆（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。12-10 起，所有进行中、已保存和过去的任务集中在 Tasks 标签页；官方的分工是「频道（channels）是你与 Claude 谈论工作的地方」，任务是与 Claude 共享的待办清单（[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})）。

评测者描述的界面：「Everything」汇总所有请求，频道是针对单一工作流的独立聊天，分组把频道归在一起；在 Everything 里让它规划下周内容，它会自己拆成任务并归到各频道；任务卡、按钮选项设计得好（[Aakash 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-31-aakash-claude-duet-review" >}})）。三周长测的作者描述电脑上的布局是左侧频道、中间对话、右侧任务面板（[Duet 三周长测]({{< relref "/docs/claude-duet/sources/community/2026-11-15-claude-duet-three-week-test" >}})）。fig.blue 称可以用 Cmd-k 调出频道列表切换（[fig.blue]({{< relref "/docs/claude-duet/sources/community/2026-10-29-figblue-duet-is-the-future" >}})）。有用户称可以给 Duet 的消息加反应（reaction）（[Qiita Duet 盯守与手机开发]({{< relref "/docs/claude-duet/sources/community/2026-12-09-qiita-duet-advent-watch-todo" >}})）。

与 Grok Bot 的对照：Grok Bot 由用户创建多个具名 Bot，Duet 则只有一个 Claude 和一个持续的对话，用户按项目或领域开频道（[Grok Bot 与 Duet 配置]({{< relref "/docs/industry/sources/community/2026-12-11-crumpy-grok-bot-duet-setup" >}})、[Duet 三周长测]({{< relref "/docs/claude-duet/sources/community/2026-11-15-claude-duet-three-week-test" >}})）。Vaul Labs 的作者注意到 Anthropic 从不把频道叫作智能体，但用户会像对待智能体一样对待频道，认为这让沟通更难（[四款并行两周体验]({{< relref "/docs/industry/sources/community/2026-12-10-vaullabs-fall-for-grokbot" >}})，作者观点）。

## 不打电话、不发短信，经批准从用户账号发邮件

12-10 版帮助文档仍写明 Duet「不给其他人打电话或发送短信」；经用户批准，它可以从已连接的账号发送电子邮件（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。资料中没有 Duet 拥有自己的邮箱、号码或对外身份的说法；对外沟通都以用户的账号进行，发出前需要批准（见[安全]({{< relref "/docs/claude-duet/analysis/security" >}})）。12-10 版安全文章还写明，Duet 的登录表单只在应用内、在用户要求的登录期间出现，「从不以链接、短信、电子邮件或 claude.ai 以外网站的形式出现」（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})），用户可据此识别冒充。

反方向的渠道也在规划中：12-10 发布文称「我们也在努力在你使用的更多平台上，增加通过邮件和消息联系 Claude Duet 的能力」（[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})）；Top5Apps 12-11 版同样写这仍在建设中（[Top5Apps]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})）。

与其他产品对照：Instinct 通过短信、iMessage、WhatsApp、电话工作，Muse 有 App 和 WhatsApp，Duet 则是一个主线程加话题频道、会主动给用户发消息，表中没有短信和电话（[LaoZhang：入门成本对比]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}})、[Aakash 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-31-aakash-claude-duet-review" >}})、[Top5Apps]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})）。Secmunch 12-06 的六款对照以能否代打电话为维度，Duet 为「不能」，Grok Bot 与 Muse 可以代打（[六款智能体接管一天]({{< relref "/docs/industry/sources/media/2026-12-06-six-agents-run-your-day" >}})）。Aakash 把这一点列为他仍首选 Instinct 的原因之一（[Aakash 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-31-aakash-claude-duet-review" >}})）；两周长测的作者也希望 Duet 尽快采用 Dot 的「通话（Call）」功能（[两周使用 Duet：幕僚长频道]({{< relref "/docs/claude-duet/sources/community/2026-12-07-duet-two-week-test" >}})）。

## 各入口

| 入口 | 观察 | 资料 |
| --- | --- | --- |
| iOS、Android 应用 | 官方入口，通知发到手机；底部 Chat、Tasks、Make 三个标签，可加 Channels | [学院教程：主动处理日常任务]({{< relref "/docs/claude-duet/sources/official/2026-11-30-use-claude-duet-proactively-handle-tasks" >}}) |
| claude.ai 网页 | 12-10 起地址为 claude.ai/duet；侧边栏「其他」中有「Claude Duet」，在新标签页打开；开场第一屏写「Claude Duet 在手机上效果最好」，配二维码，可选在网页上继续；右上角 Show Tasks、Show Make、New Session | [帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})、[Duet联动Claude Code实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-developersio-duet-claude-code" >}})、[Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}})、[CyberQ 台湾注入实测]({{< relref "/docs/claude-duet/sources/media/2026-12-11-cyberq-taiwan-prompt-injection-test" >}})、[Mike Murphy：设置指南]({{< relref "/docs/claude-duet/sources/community/2026-11-25-claude-duet-setup-guide" >}})、[Jovin：重置 1 到 4 次]({{< relref "/docs/claude-duet/sources/community/2026-12-02-jovin-duet-usage-resets" >}}) |
| Mac 应用 | 12-10 起的官方入口，独立窗口，与手机、网页共用账号、聊天和任务；菜单栏状态默认关闭 | [帮助：Mac 版安装使用]({{< relref "/docs/claude-duet/sources/official/2026-12-10-help-install-use-mac" >}}) |
| Windows 上的 Claude 桌面应用 | 官方只列 iPhone、Android、Mac、网页，没有 Windows 应用；但有用户 12-13 在 Windows 版 Claude 桌面应用左侧列表看到「Claude Duet」；PC Watch 称电脑上可从 claude.ai 或桌面应用使用 | [Innovatopia 两日实测]({{< relref "/docs/claude-duet/sources/media/2026-12-13-innovatopia-duet-two-day-test" >}})、[Duet 与 Claude Code]({{< relref "/docs/claude-duet/sources/community/2026-12-10-duet-and-claude-code" >}})、[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}}) |
| 手机与电脑接续 | note.com 作者在手机上开始的对话可在电脑上原样继续；Mac 版官方写明与手机和网页共用聊天 | [note.com：语音实务 14/17]({{< relref "/docs/claude-duet/sources/community/2026-12-01-duet-voice-office-test-14-17" >}})、[帮助：Mac 版安装使用]({{< relref "/docs/claude-duet/sources/official/2026-12-10-help-install-use-mac" >}}) |
| CarPlay | 有用户在近 5 小时的车程中经 CarPlay 打开 Duet，让它找到刚听完的节目文字稿并做速查表，到达时已有可编辑的成果 | [长途开车实测]({{< relref "/docs/claude-duet/sources/community/2026-12-01-streamlined-duet-long-drive" >}}) |

印度上线的报道同样只列 iOS、Android 与 claude.ai（[Duet 印度上线]({{< relref "/docs/claude-duet/sources/media/2026-11-25-businessline-duet-india-team-beta" >}})）。官方资料至今没有提到 Windows 和 CarPlay。从手机经 Duet 使用用户电脑（Mac 应用、本机 Claude Code 会话）见[运行环境]({{< relref "/docs/claude-duet/analysis/runtime" >}})。

## 语音与无障碍

- iPhone 应用有语音模式，网页端没有完整的语音模式，只有听写；作者上次查看时语音选项只有 4 个（[Taylor 拆解]({{< relref "/docs/claude-duet/sources/community/2026-11-13-claude-duet-teardown-blind-developer" >}})）。
- Mac 应用（12-10）：选择「与 Claude 交谈」或按 Control-Command-T 开始语音通话；用户使用其他应用时通话继续收听，最长一小时，没人说话会更早结束，锁屏或睡眠会结束通话。官方写明「Claude 可能根据它听到的请求行动，而不等你点击「发送」」，Enterprise 套餐和某些组织中则等待「发送」；通话中附近的人说的话也可能保存在聊天中（[帮助：Mac 版安装使用]({{< relref "/docs/claude-duet/sources/official/2026-12-10-help-install-use-mac" >}})）。
- fig.blue 认为 Duet 的语音交互只是「美化版的语音转文字」，Dots 在语音上仍占优（[fig.blue]({{< relref "/docs/claude-duet/sources/community/2026-10-29-figblue-duet-is-the-future" >}})）。
- PC Watch 12-04 的实测中，Duet 能语音往来、对话自然，但还不能设定角色；Dots 可以像打电话一样对话，Dots 和 Muse 都能自定义角色（[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})）。
- note.com 的作者以语音为主要使用方式：电脑输入框右侧有「说话」按钮，不必每次点发送，可以像打电话一样连续对话；识别有小错，委托内容没有传错（[note.com：语音实务 14/17]({{< relref "/docs/claude-duet/sources/community/2026-12-01-duet-voice-office-test-14-17" >}})）。台湾用户 12-11 自评语音听写 90 分，中文尚可、英文和数字会漏听；默认「中文」是普通话大陆口音、输出简体，没找到改成台湾口音和繁体的办法（[Coolkid Duet 实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-coolkid-duet-review" >}})）。
- 盲人开发者 Taylor 的测试：iPhone 应用的 VoiceOver 基本可用，语音模式下 VoiceOver 会与语音同时朗读；网页端弹窗的选项按钮被 VoiceOver 读作灰色不可用，要用 Tab 才能到达（[Taylor 拆解]({{< relref "/docs/claude-duet/sources/community/2026-11-13-claude-duet-teardown-blind-developer" >}})）。
- note.com 作者提醒，在办公室说话会让周围人听到客户名称，任务一览也可能暴露其他工作的收件人（[note.com：语音实务 14/17]({{< relref "/docs/claude-duet/sources/community/2026-12-01-duet-voice-office-test-14-17" >}})）。

## 界面的新细节

- The Verge：界面极简，建议以卡片呈现，可以左右滑动隐藏或接受，作者说有点像「待办清单版的 Tinder」（[The Verge 一周实测]({{< relref "/docs/claude-duet/sources/media/2026-11-13-theverge-claude-duet-hands-on" >}})）。
- 主对话 Everything 汇总所有频道的任务并标出来源频道，可以直接驱动其他频道中的任务（[AgentConnect：路由与权限]({{< relref "/docs/industry/sources/community/2026-11-23-agentconnect-always-on-routing" >}})）；频道可以拖进分组（[Mike Murphy：设置指南]({{< relref "/docs/claude-duet/sources/community/2026-11-25-claude-duet-setup-guide" >}})）。
- 回复草稿不放进 Gmail 草稿夹，而是在任务卡片中逐封排列，每封带「发送」按钮（[note.com：语音实务 14/17]({{< relref "/docs/claude-duet/sources/community/2026-12-01-duet-voice-office-test-14-17" >}})）。12-11 的两份实测相同：跟进邮件以带「发送（Send）」按钮的卡片出现，按下后以同一邮件串的回复发出（[Medium Duet 首日实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-medium-first-day-duet" >}})）；寄给第三方的信生成带「編輯」「傳送」按钮的草稿卡（[CyberQ 台湾注入实测]({{< relref "/docs/claude-duet/sources/media/2026-12-11-cyberq-taiwan-prompt-injection-test" >}})）。
- Duet 发出的 Slack 消息带「sent with Claude」标签（[The Verge 一周实测]({{< relref "/docs/claude-duet/sources/media/2026-11-13-theverge-claude-duet-hands-on" >}})）；六任务实测中它提供「起草两条 Slack 回复」的快捷按钮（[六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}})）。
- Mac 应用可在菜单栏显示简短状态（如「通话中」），默认关闭；开启后应用会检查最近的输入、前台应用、其他应用的麦克风与通话、屏幕锁定等（[帮助：Mac 版安装使用]({{< relref "/docs/claude-duet/sources/official/2026-12-10-help-install-use-mac" >}})）。
- 有用户认为「包括通知能送到这一点在内，我觉得 Duet 适合手机」（[Qiita Duet 盯守与手机开发]({{< relref "/docs/claude-duet/sources/community/2026-12-09-qiita-duet-advent-watch-todo" >}})）。
- UC Today 指出 Duet 与 Tasks in Gemini 完全不进 Teams，「活在自己的应用里」，Dots、Grok Bot 则能在 Slack 或 Teams 中出现（[UC Today 11-18]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}})）。

## 界面评价与单人限制

WIRED 称 Duet 的专用应用在导航和跟进进行中的任务方面「极其易用」，在六款中评为「最佳界面」（[WIRED：六款智能体]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})）。Aakash 称它「几乎就像 Claude 的一个简化视图」（[Aakash 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-31-aakash-claude-duet-review" >}})）。台湾用户认为 Duet 与原 Claude 应用各有约八成功能、大多重叠，Duet 里看不到用量、账户信息和个性化设置，要回原应用，并推测两者以后会合并（[Coolkid Duet 实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-coolkid-duet-review" >}})，作者观点）。

Claire Vo 认为频道借用了 Slack 的理念，让每个项目有专属空间，但频道只用于组织一个人的工作，不能与他人共享；「Duet 显然是一个单人智能体」，不适合需要共享的小团队（[Claire Vo 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-26-chatprd-claire-vo-duet-review" >}})）。12-10 起 Team 套餐可用，12-17 自动开启，所有者可决定 Duet 能否处理成员各自的聊天、项目、Claude Code 会话和 Cowork 任务（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})），但资料中没有多人共享频道或团队协作界面的说明（见[开放与价格]({{< relref "/docs/claude-duet/analysis/access-pricing" >}})）。

## Mac 版的繁体中文界面（12 月中旬实测）

- 台湾实测者的 Mac 版界面直接是繁体中文，官方没有列出支持的语言；用中文下指令即可，确认卡里的细节字段仍是英文（[Moksa：Duet 台湾实测]({{< relref "/docs/claude-duet/sources/community/2026-12-13-moksa-duet-taiwan-test" >}})）。XDA 的作者称 Make 标签页里的成果有版本历史（[XDA：Duet 多日实测]({{< relref "/docs/claude-duet/sources/media/2026-12-13-xda-duet-manage-my-life" >}})）。

## 资料缺口

- Windows 桌面应用中的 Duet 入口是否为正式支持；CarPlay 是否为正式支持的入口。
- 经邮件和消息联系 Duet 的上线时间和支持平台；是否计划接入短信、WhatsApp，或进入 Slack、Teams 频道。
- 多人共享频道或团队版的交互设计（Team 套餐 12-17 起开启）。
- 支持的语言与语音口音清单（note.com 作者称官方没有一览，日语可用；台湾用户找不到改成台湾口音和繁体的设置）。
- iPhone、Android 应用与 Mac 应用之间语音能力的差异（Mac 的语音通话是否也在手机上提供）。

## 主要资料

- 官方：[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})（12-10 渠道、Tasks 标签页、经邮件和消息联系仍在建设）、[退出研究预览日志]({{< relref "/docs/claude-duet/sources/official/2026-12-10-out-of-research-preview" >}})（12-10 渠道）、[帮助：Mac 版安装使用]({{< relref "/docs/claude-duet/sources/official/2026-12-10-help-install-use-mac" >}})（Mac 应用、语音通话、菜单栏状态、登录）、[产品页]({{< relref "/docs/claude-duet/sources/official/2026-11-05-product-page" >}})（产品页入口与 macOS 下载）、[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})（12-10 版：入口、频道、不打电话不发短信、Team 管理）、[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})（登录表单只在应用内）、[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})（独立应用、平台、主线程）、[学院教程：主动处理日常任务]({{< relref "/docs/claude-duet/sources/official/2026-11-30-use-claude-duet-proactively-handle-tasks" >}})（底部标签、不打电话不发短信）
- 媒体：[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})（电脑端入口、语音与角色）、[Innovatopia 两日实测]({{< relref "/docs/claude-duet/sources/media/2026-12-13-innovatopia-duet-two-day-test" >}})（Windows 桌面应用入口）、[CyberQ 台湾注入实测]({{< relref "/docs/claude-duet/sources/media/2026-12-11-cyberq-taiwan-prompt-injection-test" >}})（网页开场、草稿卡）、[Duet 对 Dots]({{< relref "/docs/industry/sources/media/2026-12-08-claude-duet-vs-chatgpt-dots-engadget" >}})（须下载独立应用）、[六款智能体接管一天]({{< relref "/docs/industry/sources/media/2026-12-06-six-agents-run-your-day" >}})（不代打电话）、[The Verge 一周实测]({{< relref "/docs/claude-duet/sources/media/2026-11-13-theverge-claude-duet-hands-on" >}})（卡片界面、Slack 标签）、[Duet 印度上线]({{< relref "/docs/claude-duet/sources/media/2026-11-25-businessline-duet-india-team-beta" >}})（印度平台）、[WIRED：六款智能体]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})（最佳界面）、[UC Today 11-18]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}})（不进 Teams）、[XDA：Duet 多日实测]({{< relref "/docs/claude-duet/sources/media/2026-12-13-xda-duet-manage-my-life" >}})（Make 标签页）
- 社区：[Duet联动Claude Code实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-developersio-duet-claude-code" >}})（网页侧边栏入口）、[Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}})（网页开场引导手机）、[Duet 与 Claude Code]({{< relref "/docs/claude-duet/sources/community/2026-12-10-duet-and-claude-code" >}})（未提 Windows 应用）、[Coolkid Duet 实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-coolkid-duet-review" >}})（语音听写口音、两个应用的重叠）、[Medium Duet 首日实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-medium-first-day-duet" >}})（发送卡片）、[Qiita Duet 盯守与手机开发]({{< relref "/docs/claude-duet/sources/community/2026-12-09-qiita-duet-advent-watch-todo" >}})（反应、通知）、[Duet 三周长测]({{< relref "/docs/claude-duet/sources/community/2026-11-15-claude-duet-three-week-test" >}})（三栏布局、频道）、[Grok Bot 与 Duet 配置]({{< relref "/docs/industry/sources/community/2026-12-11-crumpy-grok-bot-duet-setup" >}})（与 Grok Bot 的形态对照）、[四款并行两周体验]({{< relref "/docs/industry/sources/community/2026-12-10-vaullabs-fall-for-grokbot" >}})（频道被当作智能体）、[两周使用 Duet：幕僚长频道]({{< relref "/docs/claude-duet/sources/community/2026-12-07-duet-two-week-test" >}})（希望有通话）、[Duet 首日试用四优点]({{< relref "/docs/claude-duet/sources/community/2026-12-01-duet-first-day-four-points" >}})、[首次试用：四任务四分钟]({{< relref "/docs/claude-duet/sources/community/2026-12-02-hiroaki-duet-first-four-tasks" >}})（独立应用）、[四款横评：谁值得付费]({{< relref "/docs/industry/sources/community/2026-12-02-dots-muse-duet-grok-bot-compared" >}})、[Duet 对 Dots 创始人实测]({{< relref "/docs/industry/sources/community/2026-12-07-claude-duet-vs-openai-dots-nikhil-shukla" >}})（12-10 之前的入口口径）、[Mike Murphy：设置指南]({{< relref "/docs/claude-duet/sources/community/2026-11-25-claude-duet-setup-guide" >}})、[Jovin：重置 1 到 4 次]({{< relref "/docs/claude-duet/sources/community/2026-12-02-jovin-duet-usage-resets" >}})（桌面与网页入口）、[note.com：语音实务 14/17]({{< relref "/docs/claude-duet/sources/community/2026-12-01-duet-voice-office-test-14-17" >}})（语音连续对话、跨设备）、[Taylor 拆解]({{< relref "/docs/claude-duet/sources/community/2026-11-13-claude-duet-teardown-blind-developer" >}})（无障碍、语音模式）、[长途开车实测]({{< relref "/docs/claude-duet/sources/community/2026-12-01-streamlined-duet-long-drive" >}})（CarPlay）、[AgentConnect：路由与权限]({{< relref "/docs/industry/sources/community/2026-11-23-agentconnect-always-on-routing" >}})（Everything）、[六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}})、[Aakash 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-31-aakash-claude-duet-review" >}})（界面概念、与 Instinct 对比）、[Claire Vo 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-26-chatprd-claire-vo-duet-review" >}})（无桌面端、单人）、[fig.blue]({{< relref "/docs/claude-duet/sources/community/2026-10-29-figblue-duet-is-the-future" >}})（频道切换、语音、桌面应用）、[Alarcon：第一天]({{< relref "/docs/claude-duet/sources/community/2026-10-29-chris-alarcon-first-day" >}})（重置按钮不在手机端）、[LaoZhang：入门成本对比]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}})、[Top5Apps]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})（渠道对比、经消息联系仍在建设）、[Moksa：Duet 台湾实测]({{< relref "/docs/claude-duet/sources/community/2026-12-13-moksa-duet-taiwan-test" >}})（Mac 版中文界面）
