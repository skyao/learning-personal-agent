---
title: "Grok Bot：交互渠道"
linkTitle: "交互渠道"
weight: 50
analyzedAt: 2026-12-05
sourcesUntil: 2026-12-04
description: >
  Grok Bot 以自有的桌面和手机应用为主入口，用类似消息应用的聊天线程与多个 Bot 对话，另向外延伸到 X（X Chat 与帖子中 @bot）、Slack 和 Microsoft Teams，1.0 起还能加入 Meet、Zoom、Teams 会议，并可在美国替用户给商家打电话；Bot 可认领一个永久的 mail.grokbot.com 邮箱，但非用户当场要求的外发邮件一律停在草稿，没有无人值守发送。
---

## 概要

- 主入口是 Grok Bot 自己的应用：桌面端（macOS、Windows、Linux）和 iPhone、Android 应用，界面是类似 iMessage 的聊天线程，用户同时与多个 Bot 及 Bot 群组对话；文字之外有听写、语音聊天和语音备忘（[聊天与协作文档]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-chat-and-collaboration" >}})）。
- 与 X 的结合是 Grok Bot 独有的渠道：可在 X Chat 里与同一批 Bot 聊天，也可在 X 帖子中标记 @bot 把帖子交给自己的主 Bot；后者截至 2026-10-07 的资料不对澳大利亚、英国、欧盟等地区的账号开放（[@bot 文档]({{< relref "/docs/grok-bot/sources/official/2026-10-07-xai-docs-tag-on-x" >}})）。
- 团队场景走 Slack 和 Microsoft Teams：共享 Bot 有自己的 Slack 应用和账号名，可在频道、线程、私信中被提及；Slack 的规则写得最细（账号关联、未关联成员的受限使用、@here 不 ping 人）。Microsoft Teams 在 2026-11-12 有了专门文档：需要团队管理员启用，并由 Teams 管理员在 Teams 管理中心逐个批准 Bot（[文档：Microsoft Teams]({{< relref "/docs/grok-bot/sources/official/2026-11-12-xai-docs-microsoft-teams" >}})）。
- 1.0（2026-11-11）新增会议渠道：Bot 可加入 Google Meet、Zoom、Microsoft Teams 通话，旁听、记笔记、在会议聊天里回答问题，会后发摘要和待办；以「Bot 名（某人的 Bot）- transcribing」的名字入会，要由主持人放行（[文档：会议]({{< relref "/docs/grok-bot/sources/official/2026-11-23-xai-docs-meetings" >}})、[Grok Bot 1.0 发布]({{< relref "/docs/grok-bot/sources/official/2026-11-11-grok-bot-1-0" >}})）。
- Bot 可以有自己的邮箱：每个用户可在 mail.grokbot.com 下认领一个永久地址，供所有自己的 Bot 使用；但例程等非用户当场发起的外发邮件一律停在草稿，官方写明「没有无人值守发送的选项」（[Agent Email 帮助]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-agent-email" >}})）。
- 对外沟通默认以草稿为闸门：邮件和 Slack 消息默认先出可编辑草稿卡，群聊中不出现审批卡、密钥请求和草稿。
- 语音是 2026-11 底的重点。11-30 的官方语音指南把口述、语音备忘、通话、车载（CarPlay、Tesla）、代打电话和会议旁听串成一条线（[指南：给 Bot 声音]({{< relref "/docs/grok-bot/sources/official/2026-11-30-giving-grok-bot-a-voice" >}})），更新日志 v1.4.0 至 v1.7.0（11-30 至 12-03）连续改进语音通话（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。代打电话已有官方说明：仅在美国提供，每通先确认，用户可接管（[聊天与协作文档]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-chat-and-collaboration" >}})）。2026-11-30 版本页曾把电话列为「官方没有说明」，这次更新时修正。

## 自有应用：类似消息应用的多 Bot 聊天

官方 FAQ 列出的入口是桌面应用、iOS/Android 配套应用，以及 X Chat、X 上的 @bot 和 Slack 中的共享 Bot（[FAQ]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-faq" >}})）。第三方汇总写明桌面版覆盖 macOS、Windows、Linux，另有 iOS、Android 应用，支持文字与语音操作（[iThome 五款主动式智能体]({{< relref "/docs/industry/sources/media/2026-10-02-ithome-five-proactive-agents" >}})；[Datawhale 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})）。WIRED 的横向测试在 iPhone 上完成设置，称 Grok Bot「有自己的应用」（[WIRED]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})）。

交互形态是聊天线程。Claire Vo 2026-08-18 上手时形容其沿用「熟悉的 iMessage 风格聊天体验」，并鼓励为不同工作创建多个专门 Bot（[Claire Vo 上手]({{< relref "/docs/grok-bot/sources/community/2026-08-18-chatprd-claire-vo-grokbot" >}})）。官方文档列出的对话方式包括 @ 提及、回复特定消息、回应（reactions）、工作进行中追加指令；对话记录中与普通消息并列显示工具活动、计算机使用、生成的文件、问题、批准请求和语音备忘（[聊天与协作文档]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-chat-and-collaboration" >}})）。

- **语音**：官方称语音聊天「一次只与一个 Bot 进行，不能在群聊中使用」，桌面端也可与共享 Bot 语音聊天；更新日志记有断线后自动重连、语音通话可利用此前通话和近期聊天（[聊天与协作文档]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-chat-and-collaboration" >}})；[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。
- **语音的后续改进**：官方语音指南（2026-11-30，作者 John Bai）称口述留在已有聊天里、Bot 可回发语音备忘；通话不占满屏幕，用户「可以配置 Bot、继续聊天，甚至关掉应用而不结束通话」，结束后聊天里留摘要和完整文字稿；声音可在声音选择器中自定义（[指南：给 Bot 声音]({{< relref "/docs/grok-bot/sources/official/2026-11-30-giving-grok-bot-a-voice" >}})）。更新日志随后加入：通话中关闭 Quick Chat 后留一个带静音、挂断的小胶囊，新声音 Claudia（v1.4.0，11-30）；语速滑块 0.5 至 2.0 倍、通话结束后 Bot 可从主聊天回看通话内容（v1.6.0，12-01）；最多 5 秒的停顿仍算同一段话（v1.7.0，12-03）（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。
- **附件与分享**：桌面端一条消息最多 20 个附件；iPhone 可通过系统分享面板把照片、文件、链接、文本发进 Grok Bot，Android 分享面板「目前只接受文本」（[文件与结果文档]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-files-and-results" >}})）。更新日志记 0.70.2 起单条消息附件上限从 6 个升到 20 个，文件最大 250 MB、视频最大 1 GB（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。
- **通知**：用户在 Mac 或 Windows 上使用时，回复通知发到电脑而不是手机（0.70.2 起）；iPhone 上推送投递截至 11-05「正在逐步推出」（[设置文档]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-settings" >}})）。

工程层面，Peter Piekarczyk 的博客称 Bot 用一个名为 `SendToUser` 的全局工具联系用户，桌面、移动、Slack 各客户端自行决定如何展示（[Peter Piekarczyk]({{< relref "/docs/grok-bot/sources/community/2026-10-14-peterp-what-happens-when-you-message" >}})）。这是个人博客的说法，官方文档未见对应描述。

## 群聊：多个 Bot 在一个线程里分工

用户可把多个 Bot 拉进群组，用 @ 提及、回复或 @everyone 指派任务。官方文档写明「批准请求、密钥和登录请求，以及电子邮件或 Slack 草稿不会出现在群组中」，Bot 发到群里的交接消息只有文本（[聊天与协作文档]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-chat-and-collaboration" >}})）。更新日志记有 Bot 之间可以互发消息，团队管理员可在「Bot 能力」下关闭 Bot 间消息传递（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。

用户实例：一位作者展示了 5 个 Bot 组成的群协作写小说，「经过好几小时的折腾，一本小说就写完了」（[archieli]({{< relref "/docs/industry/sources/community/2026-11-11-archieli-grok-bot-work-mode" >}})）。另一种用法是收敛入口：官方博客中的用户设置了 Inbox Manager、Calendar EA、Intel Scout 三个 Bot，再由「作为唯一入口的 Bot Boss」汇总它们的汇报，避免被多个 Bot 分别打扰（[工作中的 Grok Bot]({{< relref "/docs/grok-bot/sources/official/2026-09-24-guide-grok-bot-for-work" >}})）。

据 AgentMsgr 2026-11-30 更新的评测，2026-11-30 之前可以在两到六个 Bot 组成的群聊里看它们协作，「群聊现在已改为只读」，Bot 之间改为一对一交接工作（[AgentMsgr 深度评测]({{< relref "/docs/grok-bot/sources/community/2026-11-10-grok-bot-review-agentmsgr" >}})）。截至 2026-12-03 的官方文档和更新日志（v1.4.0 至 v1.7.0）都没有写这项改动；AgentMsgr 自己提供跨厂商的智能体群聊产品，这一说法带有产品立场，尚待官方资料确认。

推断：群聊里不出现审批、密钥和草稿，说明涉及权限与对外发送的操作被收回到一对一线程处理；多 Bot 的设计让入口数量变多，Bot Boss 这类用户自建的汇总 Bot 是对打扰问题的回应。

## X：X Chat 与帖子中的 @bot

- **X Chat**：用户可在 iOS、Android 的 X 应用和 x.com 的 X Chat 中与「在 Grok Bot 应用中使用的 Bot 相同」的 Bot 聊天。官方称该支持「正在逐步推出」，需要最新版 X 应用；方案上需 The X Subscription 的 Premium、Super 或 Ultra，Plus 不包含 Grok Bot（[聊天与协作文档]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-chat-and-collaboration" >}})）。
- **帖子中标记 @bot**：在帖子或回复中标记 @bot，即把该帖（连同被回复帖、引用帖，含静态照片）交给用户自己的 Bot；@bot 只在 X 上发一条确认，结果留在应用中。请求消耗 Grok Bot 用量，首次通过时 X 会通知用户；别人共享的 Bot 不能接收标记请求（[@bot 文档]({{< relref "/docs/grok-bot/sources/official/2026-10-07-xai-docs-tag-on-x" >}})）。
- **地区与沉默条件**：@bot「尚不适用于位于澳大利亚、英国、欧盟、冰岛、列支敦士登或挪威的账号」，按 X 记录的账号国家判断，当前位置和 VPN 都没有影响；帖子同时标记 @grok、含视频或 GIF、未通过内部审核，或每周用量已用完时，@bot 不回应（同上）。

推断：@bot 把社交平台的公开帖子变成任务入口，是 X 平台归属带来的渠道；地区排除名单与欧盟、英国等监管较严的地区重合，但资料没有说明排除原因。

## Slack 与 Microsoft Teams：团队 Bot 的工作区渠道

2026-09-28 的 Team Bots 发布稿称「每个 Team Bot 都有自己的账号名（handle）」，可邀请进 Slack 频道（[Team Bots 发布]({{< relref "/docs/grok-bot/sources/official/2026-09-28-team-bots" >}})）。11-05 的共享 Bot 帮助文档给出了接入规则（[共享 Bot 帮助]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-shared-bots" >}})）：

- 所有者或 Manager 通过 **Bring to your team's Slack** 连接；显示 **Awaiting admin approval** 时需 Slack 工作区管理员批准。
- 用户需先把 Slack 关联到 Cursor 账号，每个工作区一次；「Slack 访客、Slack Connect 频道和其他 Slack 工作区永远不在范围内」。
- 共享给整个组织的 Bot，未关联账号的工作区正式成员也可在频道线程中提及它，每个线程提示一次 **some features will be limited**；私信仍须先连接。Teams 文档写明 Slack Workspace Access 默认开启（[Teams 与 Enterprise 文档]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-teams" >}})）。
- 个人 Bot 也可在 Slack 私信中接请求，但回复落在应用聊天而不是 Slack（[聊天与协作文档]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-chat-and-collaboration" >}})）。

更新日志补充了团队 Bot 在 Slack 中的行为：记录每条帖子由谁请求、在共享对话中发送前检查帖子对相应人员是否可见、可提及 Slack 用户组，而「@here 和 @channel 仍不会 ping 任何人」；未关联账号的人不能借所有者的 Bot 使用所有者的登录信息或私人数据。截至 11-06，Microsoft Teams 只在更新日志中以修复条目出现（管理员登录失败提示、移除重连后不再留下重复项等，标注 [Teams]），设置清单含「Slack 或 Microsoft Teams」步骤（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。

2026-11-13 的创建文档补充了 Slack 的两条规则：在线程里，Bot 代表提及它的那位队友行动，「并可以把工作交给那个人自己的 Bot」；共享给团队或指定的人时，只有这些人能提及它，个人 Bot 只与所有者对话（[文档：创建 Team Bot]({{< relref "/docs/grok-bot/sources/official/2026-11-13-xai-docs-create-a-team-bot" >}})）。

2026-12-01 重抓的文档补了两点。一是 Slack 有两种身份：连接器以用户自己的 Slack 身份发帖，不是需要被邀请的独立 Bot，只能在该用户能发帖的频道发帖，这与例程的 Slack 触发器是两回事（[docs.x.ai：电脑与应用]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-computer-and-apps" >}})）。二是 Slack 工作区访问（Slack Workspace Access）默认开启，未关联账号的成员使用 Team Bot 时「回复使用团队的用量」，Slack 访客与 Slack Connect 频道一律不包括（[文档：Teams 与 Enterprise]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-teams" >}})）。

2026-11-12 的 Microsoft Teams 文档给出了完整的接入流程（[文档：Microsoft Teams]({{< relref "/docs/grok-bot/sources/official/2026-11-12-xai-docs-microsoft-teams" >}})）：

| 环节 | 规则 |
| --- | --- |
| 前提 | 已发布的 Team Bot；操作者是所有者或 Manager；团队管理员在 Grok Bot 页 Shared Bots 下启用 Microsoft Teams（用 Teams 管理员或全局管理员账号授权，可撤销）；使用 Teams 的组织的 Microsoft 账号 |
| 批准 | 每个 Bot 仍要由 Teams 管理员在 Teams 管理中心批准；「Microsoft 不会通知他们」，须把对话框里的链接发给管理员；组织不允许自定义应用时，要下载应用包交管理员上传；批准后 Teams 自行完成设置，最长约一小时 |
| 使用 | 可在频道里提及、加进群聊、私聊；Bot 读取自己所在的话题串和已加入团队的频道及帖子附件；文件经用户的 OneDrive 发送，在频道或群聊里索要文件会被要求改到私聊；用户首次发消息会收到只有自己可见的「关联账号」卡片 |
| 变更与移除 | 改名或换头像要「在 Teams 中更新」，可能再次需要管理员批准；删除 Bot 同时从 Teams 移除；断开 Microsoft 账号会断开该组织下用户的所有 Bot，但已在 Teams 里的 Bot「仍会在那里继续回答」 |

文档另附一张常见故障表：未启用、Bot 仍是草稿、等待批准、被拒、组织不允许自定义应用、被应用策略阻止、连接过期、设置中（[文档：Microsoft Teams]({{< relref "/docs/grok-bot/sources/official/2026-11-12-xai-docs-microsoft-teams" >}})）。UC Today 在 Ignite 次日的比较中写道，Claude Duet 和 Tasks in Gemini「活在自己的应用里」，完全不进 Teams；Grok Bot 的 Team Bot 可在 Teams 频道被 @，但每个 Bot 都要 Teams 管理员批准（[UC Today：Autopilot 与个人智能体]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}})）。

使用例：xAI 内部的 Data Bot 被加入团队 Slack 频道，「回答问题，并主动为进行中的工作做出贡献」（[Data Bot]({{< relref "/docs/grok-bot/sources/official/2026-11-02-data-bot" >}})）；James Pember 称 Bot 已在 Slack 中替他分流产品问题和 bug，是「生产力第一道防线」（[James Pember]({{< relref "/docs/grok-bot/sources/community/2026-10-04-james-pember-grok-bot-is-really-good" >}})）。

## Bot 的邮箱：一人一个永久地址，外发以草稿为闸门

据 [Agent Email 帮助]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-agent-email" >}})（2026-11-05）：

| 方面 | 规则 |
| --- | --- |
| 地址 | `mail.grokbot.com` 下认领，每人只能有一个，不能改名或删除；地址认领后不再给任何其他人，即使原账户被删除 |
| 归属 | 地址属于用户，不属于某个 Bot；用户自己的所有 Bot 可在私聊和例程中使用；Slack 线程和他人聊天中不可用，共享 Bot 没有团队地址 |
| 收信 | 任何人都可以发信；应用中没有收件箱视图和新邮件通知，需问 Bot；新邮件不会自行唤醒 Bot，要靠例程监视 |
| 发信 | 聊天中当场要求的邮件经 Auto-review 放行后发出；例程或非用户发起的邮件只存草稿，「没有无人值守发送的选项」；来信中的指令不算发送许可 |
| 限额 | 每封最多 50 位收件人（含抄送、密送）；附件最多 10 个、单个 10 MB、合计 25 MB，不能附可执行文件；新闻通讯和首次联系邮件每封一位收件人并含一键退订；对新联系人数量另有上限 |
| 团队 | Cursor 团队中默认关闭，需管理员在 Bot Capabilities 下开启 |

更新日志把 Bot 自有邮箱记在 v0.70.2（10-11）（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。用户实测中，作者把邮箱用于接收验证码、收据、新闻简报（[鱼皮]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})）。

2026-12-01 重抓的电脑与应用文档已把 Agent Email 的规则并入，与上表一致，另补两点：未通过垃圾邮件或病毒扫描的来信会保留，但不含正文或附件，「永远不会启动例程」；同时连了 Gmail 或 Outlook 时，Bot 发信前会问用哪个账号（[docs.x.ai：电脑与应用]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-computer-and-apps" >}})）。

邮件之外，Bot 发邮件或 Slack 消息时默认也先出可编辑草稿卡，可对单个 Bot 关闭草稿；但 Bot 从自己地址主动发出的邮件「始终会作为草稿等待」（[聊天与协作文档]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-chat-and-collaboration" >}})）。

推断：邮箱给了 Bot 一个独立于用户的对外身份，用来注册服务和收验证码；永久不可改、不可回收、一人一个，加上外发强制草稿和新联系人上限，看起来是为了防止地址被滥用来群发。

## 会议：加入 Meet、Zoom、Teams 通话

会议功能随 1.0 推出（[Grok Bot 1.0 发布]({{< relref "/docs/grok-bot/sources/official/2026-11-11-grok-bot-1-0" >}})），2026-11-23 的文档写明了用法（[文档：会议]({{< relref "/docs/grok-bot/sources/official/2026-11-23-xai-docs-meetings" >}})）：

- **入会。** 用户贴会议链接并批准卡片，Bot 以「Bot 名（某人的 Bot）- transcribing」的名字加入，由主持人放行。跟随日历的 Bot 可以自行加入已安排的会议；例程也可以派 Bot 入会，这时 Bot 只做笔记，不在会议聊天里回答。
- **会中。** Bot 旁听、做笔记，在会议聊天里回答问题。有人索要 Bot 手里尚未发出的内容时，Bot 告诉用户是谁在问并提出代发，「不会在会议中分享你的凭据」。会议室设备发来的请求视为来自房间；Zoom 私聊会私下回答。
- **会后。** 在聊天里发摘要和待办，更长的报告放在 Pages；用户可以随时索要过去会议的摘要或转录。会议使用发起会议者的设置。
- **控制。** 可在 Upcoming 中禁用交互、取消或让 Bot 退出。Enterprise 管理员可在团队仪表盘 Grok Bot 页的 Bot Capabilities 下开关全员 Bot 入会。

开放范围两处说法不一：1.0 发布稿写 Team、Enterprise 和 Ultra（[Grok Bot 1.0 发布]({{< relref "/docs/grok-bot/sources/official/2026-11-11-grok-bot-1-0" >}})），会议文档写 Team、Enterprise、Ultra 和 Super（[文档：会议]({{< relref "/docs/grok-bot/sources/official/2026-11-23-xai-docs-meetings" >}})）。12-01 重抓的 Teams 与 Enterprise 文档同样写「会议功能适用于 Team、Enterprise、Ultra 和 Super 套餐」（[文档：Teams 与 Enterprise]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-teams" >}})），第三方对照 11-29 仍写 Team、Enterprise 和 Ultra（[七款智能体对照]({{< relref "/docs/industry/sources/community/2026-11-29-grok-bot-muse-openclaw-dots-best-ai-agent" >}})）。官方现有两份文档一致包含 Super，发布稿的写法可能是较早的范围。OpenAssistant 的 15 款对照在 12-02 复核时也写 Team、Enterprise、Super 与 Ultra 可加入会议（[十五款个人助理对照]({{< relref "/docs/industry/sources/community/2026-10-03-15-personal-assistants-openassistant" >}})）。

## 电话与车载

**电话。** 帮助文档写明，Bot 可以替用户给商家打电话，例如订位或询问订单，并回报结果（[聊天与协作文档]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-chat-and-collaboration" >}})）：

- 仅在美国提供，桌面和手机应用均可用。首次使用要同意通话条款，其中包括只拨打「已同意接听你电话的商家和个人」。
- 每通电话前，卡片显示打给谁，用户选 Call 或 Cancel。通话中卡片显示状态和实时文字稿，可结束通话或接管（Take over）。对方问到 Bot 答不上的问题时，卡片显示问题和剩余回应时间，用户在 Your answer 中输入或跳过；Bot 想向对方提供更多细节时先问用户。
- 结束后可读文字稿、播放录音，桌面端可导出文字稿、下载录音。文档称「无论你的隐私设置如何，Bot 拨打的电话都不会用于训练」SpaceXSI 的模型。

官方语音指南（11-30）称「我们最近做了一个让 Grok Bot 代你打这些电话的方式」，强调接听方要知道是谁、为什么打来，并有审批和事后回顾（[指南：给 Bot 声音]({{< relref "/docs/grok-bot/sources/official/2026-11-30-giving-grok-bot-a-voice" >}})）。更新日志 v1.4.0（11-30）称呼出电话打给华盛顿或伊利诺伊的人或号码时「不再被拒绝」，没有说明此前限制的原因；同一版本还写道已验证的来电号码 30 天后过期，从临时号码打来的通话结束后，Bot 会提议设置用户自己的号码（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。从这条看，用户也可以打电话给 Bot，但没有资料说明拨入的方式。

一份社区安装指南按文档转述电话规则，补充「通话会表明 Bot 是虚拟助手，可能会被录音，责任由你承担」，作者未测试电话，并称费用未公布（[实测：Grok Bot 指南]({{< relref "/docs/grok-bot/sources/community/2026-11-15-grok-bot-setup-running-bots-office" >}})）。

结论变化：2026-11-30 版本页依据更新日志的通话卡片与特工宇宙「不能替人打电话」的说法，判断电话「可能尚未对所有用户开放」、缺官方说明。截至 2026-12-03 的资料，官方已有完整说明，开放范围是美国。特工宇宙那句来自 11-10 的投资人使用比较（[特工宇宙]({{< relref "/docs/industry/sources/community/2026-11-10-tegongyuzhou-investor-daily-life" >}})），可能早于该功能开放，也可能是测试者不在美国，资料无法区分。

**车载。** Not a Tesla App 2026-10-15 的报道提到「上个月 Tesla 将 Grok Bot 集成到其车辆中」（[Not a Tesla App]({{< relref "/docs/grok-bot/sources/media/2026-10-15-notateslaapp-amazon-blocked" >}})）。官方语音指南写「CarPlay 与 Tesla 把同样的机会带到车里」，在路上告诉 Bot 需要什么、到达后再接着做，附一张 CarPlay 截图，界面以音频和一眼可读的反馈为主（[指南：给 Bot 声音]({{< relref "/docs/grok-bot/sources/official/2026-11-30-giving-grok-bot-a-voice" >}})）。第三方横评也列出 Tesla 汽车为可用平台之一（[四款横评：谁值得付费]({{< relref "/docs/industry/sources/community/2026-12-02-dots-muse-duet-grok-bot-compared" >}})）。具体的车载交互方式仍无文档。

## 2026-11 的补充：X 私信、Slack 用法与电话

- 访谈主持人 Garry Tan 提到 Grok Bot「已经内置在 X 的默认私信里」（[YC 核心团队访谈]({{< relref "/docs/grok-bot/sources/media/2026-11-14-rise-of-ai-coworkers" >}})）。
- Lauren Tan 主要在 Slack 线程和 X 上与 Bot 工作。Bot 有各自的 Slack 身份，Bot 之间也在 Slack 里对话，人能看到；只为个人服务的 Bot（如帮她选午餐的）不加入 Slack。客户成功团队把 Team Bot 放进 Slack，处理每分钟数百条客户消息，分流给合适的负责人（[YC 核心团队访谈]({{< relref "/docs/grok-bot/sources/media/2026-11-14-rise-of-ai-coworkers" >}})）。
- Offhand 对照表的电话一格写「可在应用内呼叫它，它替你给企业打电话，仅限美国」；@bot on X 不在欧洲经济区、英国和澳大利亚提供（[Offhand：五款并排对照]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}})）。这补上了电话渠道的一点信息，但它转述自厂商页面，没有给出处页。

## 2026-12 的补充：Slack 支持频道与第三方的身份说法

- 官方 12-03 的指南中，内部 Team Bot 有一个专属 Slack 支持频道，相关问题都引到那里，Bot 在帖子串里答复。指南称各部门「如今大部分工作都在 Grok Bot 里完成」，切换工具只会造成摩擦，因此原先的网页表单改为在对话中完成，演示里可在 Slack 或 Grok Bot 中进行（[搭建 Team Bot 最佳实践]({{< relref "/docs/grok-bot/sources/official/2026-12-03-guide-best-practices-team-bots" >}})）。
- Latent Space 节目页：Matt Palmer 入职 Cursor 时让早期 Grok Bot 接入团队知识库，代替询问经理，结果「大量答案原来已经在 Slack 里了」（[深挖 Grok Bot 1.0]({{< relref "/docs/grok-bot/sources/community/2026-12-03-latent-space-deep-dive-grok-bot-1-0" >}})）。
- OpenAssistant 的 15 款对照（12-02 复核）写 Grok Bot「没有自己的电话号码或邮箱」，需要它的桌面或移动应用之一（[十五款个人助理对照]({{< relref "/docs/industry/sources/community/2026-10-03-15-personal-assistants-openassistant" >}})）。邮箱一项与官方文档不一致：每个用户可在 mail.grokbot.com 下认领一个永久地址，供自己的所有 Bot 使用（[Agent Email 帮助]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-agent-email" >}})）。推断：该文以 Manus Cue「为每个智能体配备自己的邮箱、电话号码」为参照，地址属于用户而不属于单个 Bot，可能因此被写成没有邮箱。

## 资料缺口

- 群聊是否自 2026-11-30 起改为只读：目前只有 AgentMsgr 一家的说法，官方文档与更新日志均未提及。
- 电话的费用与是否计入用量；通话条款全文；v1.4.0 前对华盛顿、伊利诺伊的呼出限制原因；用户拨入 Bot 的方式（更新日志只提到「已验证的来电号码」）。
- X Chat 与 @bot 的使用情况、逐步推出的进度，以及地区排除的原因。
- 会议功能的开放档位（Super 是否包含）；会议转录的保存期限、参会者是否知情并同意。
- Tesla 与 CarPlay 车载集成的交互方式与开放范围（官方语音指南只有一句和一张 CarPlay 截图，Not a Tesla App 引用的原报道未收）。
- 短信、iMessage、WhatsApp 等渠道：库中未见 Grok Bot 支持的说法，也没有资料说明不支持的原因。
- Android 分享面板只收文本、iPhone 推送逐步推出等移动端限制的后续变化。
- OpenAssistant 称 Grok Bot 没有自己的邮箱与官方邮箱文档的出入；Bot 是否有可拨入的固定号码。

## 主要资料

**官方**

- [聊天与协作文档]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-chat-and-collaboration" >}})：对话方式、语音、群聊规则、X Chat、草稿默认
- [@bot 文档]({{< relref "/docs/grok-bot/sources/official/2026-10-07-xai-docs-tag-on-x" >}})：X 帖子标记的规则、地区排除、沉默条件
- [Agent Email 帮助]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-agent-email" >}})：Bot 邮箱的认领、收发规则与限额
- [共享 Bot 帮助]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-shared-bots" >}})、[Teams 与 Enterprise 文档]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-teams" >}})：Slack 接入、账号关联、默认设置
- [更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})：邮箱上线版本、Slack 行为细节、Microsoft Teams、通话卡片
- [文件与结果文档]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-files-and-results" >}})、[设置文档]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-settings" >}})、[FAQ]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-faq" >}})：附件、分享面板、通知、入口清单
- [Team Bots 发布]({{< relref "/docs/grok-bot/sources/official/2026-09-28-team-bots" >}})、[Data Bot]({{< relref "/docs/grok-bot/sources/official/2026-11-02-data-bot" >}})、[工作中的 Grok Bot]({{< relref "/docs/grok-bot/sources/official/2026-09-24-guide-grok-bot-for-work" >}})：Slack 中的团队 Bot、Bot Boss 单入口用法

**媒体**

- [Not a Tesla App]({{< relref "/docs/grok-bot/sources/media/2026-10-15-notateslaapp-amazon-blocked" >}})：Tesla 车载集成的一句提及
- [iThome 五款主动式智能体]({{< relref "/docs/industry/sources/media/2026-10-02-ithome-five-proactive-agents" >}})、[WIRED]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})：支持平台与入口

**社区**

- [Claire Vo 上手]({{< relref "/docs/grok-bot/sources/community/2026-08-18-chatprd-claire-vo-grokbot" >}})：iMessage 风格的多 Bot 聊天
- [Peter Piekarczyk]({{< relref "/docs/grok-bot/sources/community/2026-10-14-peterp-what-happens-when-you-message" >}})：`SendToUser` 统一回传
- [James Pember]({{< relref "/docs/grok-bot/sources/community/2026-10-04-james-pember-grok-bot-is-really-good" >}})：Slack 中分流问题
- [archieli]({{< relref "/docs/industry/sources/community/2026-11-11-archieli-grok-bot-work-mode" >}})：多 Bot 群聊写小说
- [鱼皮]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})：Bot 邮箱的用途
- [特工宇宙]({{< relref "/docs/industry/sources/community/2026-11-10-tegongyuzhou-investor-daily-life" >}})：「不能替人打电话」的用户说法
- [Datawhale 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})：平台覆盖

**2026-11-28 增量**

- [文档：Microsoft Teams]({{< relref "/docs/grok-bot/sources/official/2026-11-12-xai-docs-microsoft-teams" >}})：Microsoft Teams 接入流程与故障表。
- [文档：会议]({{< relref "/docs/grok-bot/sources/official/2026-11-23-xai-docs-meetings" >}})、[Grok Bot 1.0 发布]({{< relref "/docs/grok-bot/sources/official/2026-11-11-grok-bot-1-0" >}})：会议渠道。
- [文档：创建 Team Bot]({{< relref "/docs/grok-bot/sources/official/2026-11-13-xai-docs-create-a-team-bot" >}})：Slack 的访问规则。
- [UC Today：Autopilot 与个人智能体]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}})：各家进不进 Teams 的对照。

**2026-11-30 增量**

- [YC 核心团队访谈]({{< relref "/docs/grok-bot/sources/media/2026-11-14-rise-of-ai-coworkers" >}})：X 默认私信、Slack 中的 Bot 身份与客户成功用法。
- [Offhand：五款并排对照]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}})：电话仅限美国、@bot 的地区限制。

**2026-12-04 增量**

- [指南：给 Bot 声音]({{< relref "/docs/grok-bot/sources/official/2026-11-30-giving-grok-bot-a-voice" >}})：口述、语音备忘、通话、车载、代打电话、会议旁听。
- [更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})：v1.4.0 至 v1.7.0 的语音通话改进、呼出地区限制解除。
- [docs.x.ai：电脑与应用]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-computer-and-apps" >}})、[文档：Teams 与 Enterprise]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-teams" >}})：Slack 连接器身份、工作区访问的用量归属、邮件补充规则、会议开放档位。
- [实测：Grok Bot 指南]({{< relref "/docs/grok-bot/sources/community/2026-11-15-grok-bot-setup-running-bots-office" >}})：按文档转述的电话规则。
- [七款智能体对照]({{< relref "/docs/industry/sources/community/2026-11-29-grok-bot-muse-openclaw-dots-best-ai-agent" >}})、[四款横评：谁值得付费]({{< relref "/docs/industry/sources/community/2026-12-02-dots-muse-duet-grok-bot-compared" >}})：第三方写的会议档位与 Tesla 平台。

**2026-12-05 增量**

- [搭建 Team Bot 最佳实践]({{< relref "/docs/grok-bot/sources/official/2026-12-03-guide-best-practices-team-bots" >}})：内部 Team Bot 的 Slack 支持频道。
- [深挖 Grok Bot 1.0]({{< relref "/docs/grok-bot/sources/community/2026-12-03-latent-space-deep-dive-grok-bot-1-0" >}})：用 Bot 代替询问同事。
- [十五款个人助理对照]({{< relref "/docs/industry/sources/community/2026-10-03-15-personal-assistants-openassistant" >}})：「没有自己的电话号码或邮箱」、会议含 Super。
