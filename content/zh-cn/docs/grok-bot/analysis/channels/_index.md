---
title: "Grok Bot：交互渠道"
linkTitle: "交互渠道"
weight: 50
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  Grok Bot 以自有的桌面和手机应用为主入口，用类似消息应用的聊天线程与多个 Bot 对话，另向外延伸到 X（X Chat 与帖子中 @bot）、Slack 和 Microsoft Teams，1.0 起还能加入 Meet、Zoom、Teams 会议，并可在部分国家替用户给商家打电话；2026-12-22 起进入 iMessage 单聊与群聊；Bot 可认领一个永久的 mail.grokbot.com 邮箱，但非用户当场要求的外发邮件一律停在草稿，没有无人值守发送。
---

## 概要

- 主入口是 Grok Bot 自己的应用：桌面端（macOS、Windows、Linux）和 iPhone、Android 应用，界面是类似 iMessage 的聊天线程，用户同时与多个 Bot 及 Bot 群组对话；文字之外有听写、语音聊天和语音备忘（[聊天与协作文档]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-chat-and-collaboration" >}})）。
- 与 X 的结合是 Grok Bot 独有的渠道：可在 X Chat 里与同一批 Bot 聊天，也可在 X 帖子中标记 @bot 把帖子交给自己的主 Bot；后者截至 2026-10-07 的资料不对澳大利亚、英国、欧盟等地区的账号开放（[@bot 文档]({{< relref "/docs/grok-bot/sources/official/2026-10-07-xai-docs-tag-on-x" >}})）。
- 团队场景走 Slack 和 Microsoft Teams：共享 Bot 有自己的 Slack 应用和账号名，可在频道、线程、私信中被提及；Slack 的规则写得最细（账号关联、未关联成员的受限使用、@here 不 ping 人）。Microsoft Teams 在 2026-11-12 有了专门文档：需要团队管理员启用，并由 Teams 管理员在 Teams 管理中心逐个批准 Bot（[文档：Microsoft Teams]({{< relref "/docs/grok-bot/sources/official/2026-11-12-xai-docs-microsoft-teams" >}})）。
- 1.0（2026-11-11）新增会议渠道：Bot 可加入 Google Meet、Zoom、Microsoft Teams 通话，旁听、记笔记、在会议聊天里回答问题，会后发摘要和待办；以「Bot 名（某人的 Bot）- transcribing」的名字入会，要由主持人放行（[文档：会议]({{< relref "/docs/grok-bot/sources/official/2026-11-23-xai-docs-meetings" >}})、[Grok Bot 1.0 发布]({{< relref "/docs/grok-bot/sources/official/2026-11-11-grok-bot-1-0" >}})）。
- Bot 可以有自己的邮箱：每个用户可在 mail.grokbot.com 下认领一个永久地址，供所有自己的 Bot 使用；但例程等非用户当场发起的外发邮件一律停在草稿，官方写明「没有无人值守发送的选项」（[Agent Email 帮助]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-agent-email" >}})）。
- 对外沟通默认以草稿为闸门：邮件和 Slack 消息默认先出可编辑草稿卡，群聊中不出现审批卡、密钥请求和草稿。12-08 的审批文档写明，Slack 频道、讨论串和群聊里的 Team Bot 用共享电脑和所有者添加的连接器，没有人能审批（[docs：审批与自动审查]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-approvals-and-auto-review" >}})）。
- 群聊 11-30 被改为只读、提示即将取消，当天撤回；12-02 团队成员 Eric Zakariasson 称不再弃用群聊，「可预见的未来」保留，之后可能重新审议（据 AgentMsgr 梳理的论坛与 X 帖，[群聊回来了]({{< relref "/docs/grok-bot/sources/community/2026-11-30-grok-bot-group-chat-removed" >}})）。官方更新日志和文档没有记这件事。
- 2026-12 新增的入口与出口：12-10 Apple Watch 应用上线，可在手腕上与 Bot 语音通话（[登陆 Apple Watch]({{< relref "/docs/grok-bot/sources/media/2026-12-10-grok-bot-apple-watch" >}})）；12-07 的 Pages 文档让 Bot 做的页面可经 `pages.grok.bot` 链接分享给队友、组织或任何有链接的人（[docs：制作并分享页面]({{< relref "/docs/grok-bot/sources/official/2026-12-07-docs-make-and-share-a-page" >}})）；macOS 的「指向即问（Point and Chat）」可从菜单栏或快捷键唤起（v1.11.1，12-11，[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。TestingCatalog 12-11 在 macOS 隐藏界面里发现 Projects 侧边栏与会议账号设置，均未开放（[协作Projects测试中]({{< relref "/docs/grok-bot/sources/media/2026-12-11-testingcatalog-collaborative-projects" >}})）。
- 语音是 2026-11 底的重点。11-30 的官方语音指南把口述、语音备忘、通话、车载（CarPlay、Tesla）、代打电话和会议旁听串成一条线（[指南：给 Bot 声音]({{< relref "/docs/grok-bot/sources/official/2026-11-30-giving-grok-bot-a-voice" >}})），更新日志 v1.4.0 至 v1.7.0（11-30 至 12-03）连续改进语音通话（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。代打电话已有官方说明：12-30 版文档由「仅美国」改为「在部分国家可用」，每通先确认，用户可接管（[聊天与协作文档]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-chat-and-collaboration" >}})）。2026-11-30 版本页曾把电话列为官方没有说明，12-05 更新时修正。12-09 至 12-11 的更新日志又加了不拨打「Do Not Call」名单上的号码、拨打用户自己已验证的号码不再出批准卡等细节（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。
- 12 月下旬入口继续外扩：12-22 官方宣布进入 iMessage，可单聊，也可加入用户与朋友的群聊（[进入 iMessage]({{< relref "/docs/grok-bot/sources/official/2026-12-22-imessage-launch" >}})）；12-20 的 v1.14.0 让用户在 Slack 任意线程里 @Bot 召来自己的 Bot，不再只有 Team Bot 能进频道（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）；12-18 iPhone 应用正式支持 CarPlay（[9to5Mac：CarPlay]({{< relref "/docs/grok-bot/sources/media/2026-12-18-grok-bot-carplay" >}})）。

## 自有应用：类似消息应用的多 Bot 聊天

官方 FAQ 列出的入口是桌面应用、iOS/Android 配套应用，以及 X Chat、X 上的 @bot 和 Slack 中的共享 Bot（[FAQ]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-faq" >}})）。第三方汇总写明桌面版覆盖 macOS、Windows、Linux，另有 iOS、Android 应用，支持文字与语音操作（[iThome 五款主动式智能体]({{< relref "/docs/industry/sources/media/2026-10-02-ithome-five-proactive-agents" >}})；[Datawhale 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})）。WIRED 的横向测试在 iPhone 上完成设置，称 Grok Bot「有自己的应用」（[WIRED]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})）。

交互形态是聊天线程。Claire Vo 2026-08-18 上手时形容其沿用「熟悉的 iMessage 风格聊天体验」，并鼓励为不同工作创建多个专门 Bot（[Claire Vo 上手]({{< relref "/docs/grok-bot/sources/community/2026-08-18-chatprd-claire-vo-grokbot" >}})）。官方文档列出的对话方式包括 @ 提及、回复特定消息、回应（reactions）、工作进行中追加指令；对话记录中与普通消息并列显示工具活动、计算机使用、生成的文件、问题、批准请求和语音备忘（[聊天与协作文档]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-chat-and-collaboration" >}})）。

- **语音**：官方称语音聊天「一次只能与一个 Bot 进行，不能在群聊中使用」，桌面端也可与共享 Bot 语音聊天；更新日志记有断线后自动重连、语音通话可利用此前通话和近期聊天（[聊天与协作文档]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-chat-and-collaboration" >}})；[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。
- **语音的后续改进**：官方语音指南（2026-11-30，作者 John Bai）称口述留在已有聊天里、Bot 可回发语音备忘；通话不占满屏幕，用户「可以配置 Bot、继续聊天，甚至关掉应用而不结束通话」，结束后聊天里留摘要和完整文字稿；声音可在声音选择器中自定义（[指南：给 Bot 声音]({{< relref "/docs/grok-bot/sources/official/2026-11-30-giving-grok-bot-a-voice" >}})）。更新日志随后加入：通话中关闭 Quick Chat 后留一个带静音、挂断的小胶囊，新声音 Claudia（v1.4.0，11-30）；语速滑块 0.5 至 2.0 倍、通话结束后 Bot 可从主聊天回看通话内容（v1.6.0，12-01）；最多 5 秒的停顿仍算同一段话（v1.7.0，12-03）（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。
- **附件与分享**：桌面端一条消息最多 20 个附件；iPhone 可通过系统分享面板把照片、文件、链接、文本发进 Grok Bot，Android 分享面板早先只收文本，截至 12-08 重收的文档已改为可分享文字、照片、视频、音频或 PDF（[文件与结果文档]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-files-and-results" >}})）。更新日志记 0.70.2 起单条消息附件上限从 6 个升到 20 个，文件最大 250 MB、视频最大 1 GB（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。
- **通知**：用户在 Mac 或 Windows 上使用时，回复通知发到电脑而不是手机（0.70.2 起）；iPhone 上推送投递截至 11-05「正在逐步推出」（[设置文档]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-settings" >}})）。

工程层面，Peter Piekarczyk 的博客称 Bot 用一个名为 `SendToUser` 的全局工具联系用户，桌面、移动、Slack 各客户端自行决定如何展示（[Peter Piekarczyk]({{< relref "/docs/grok-bot/sources/community/2026-10-14-peterp-what-happens-when-you-message" >}})）。这是个人博客的说法，官方文档未见对应描述。

## 群聊：多个 Bot 在一个线程里分工

用户可把多个 Bot 拉进群组，用 @ 提及、回复或 @everyone 指派任务。官方文档写明「审批请求、密钥和登录请求，以及电子邮件或 Slack 草稿不会出现在群里」，Bot 发到群里的交接消息只有文本（[聊天与协作文档]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-chat-and-collaboration" >}})）。更新日志记有 Bot 之间可以互发消息，团队管理员可在「Bot 能力」下关闭 Bot 间消息传递（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。

用户实例：一位作者展示了 5 个 Bot 组成的群协作写小说，「经过好几小时的折腾，一本小说就写完了」（[archieli]({{< relref "/docs/industry/sources/community/2026-11-11-archieli-grok-bot-work-mode" >}})）。另一种用法是收敛入口：官方博客中的用户设置了 Inbox Manager、Calendar EA、Intel Scout 三个 Bot，再由「作为唯一入口的 Bot Boss」汇总它们的汇报，避免被多个 Bot 分别打扰（[工作中的 Grok Bot]({{< relref "/docs/grok-bot/sources/official/2026-09-24-guide-grok-bot-for-work" >}})）。

### 群聊的只读与恢复（2026-11-30 至 12-04）

AgentMsgr 2026-11-30 的评测曾写群聊已改为只读（[AgentMsgr 深度评测]({{< relref "/docs/grok-bot/sources/community/2026-11-10-grok-bot-review-agentmsgr" >}})），12-05 该文改写为短暂只读后恢复（据资料页收录说明）。同一团队另写了一篇带出处的时间线（[群聊回来了]({{< relref "/docs/grok-bot/sources/community/2026-11-30-grok-bot-group-chat-removed" >}})）：

| 日期 | 经过 |
| --- | --- |
| 10-15 前后 | 桌面版的 + 按钮改为新建 Bot，新建群聊的入口从主界面消失 |
| 11-30 上午 | 所有群聊变为只读，提示「这个群聊现已只读。群聊即将取消。你可以继续使用这个聊天中的任意 Bot。」Cursor 论坛一名标为员工的支持工程师确认 |
| 11-30 稍后 | 改动撤销；Eric Zakariasson 在 X 上称是「为了争取更多时间并建立适当的迁移流程」，群聊仍将在大约一周内变为只读 |
| 12-02 | Zakariasson 称团队决定不再弃用群聊，群聊将在「可预见的未来」继续存在，之后可能重新审议 |
| 12-04 | 支持团队在论坛转达同一决定 |

取消的理由是用量：据该文引 Zakariasson 11-30 的帖子，群聊「用量消耗得很快」，因为房间里每个 Bot 都要读每一条消息，由一个主 Bot 分派工作协调效果更好；一名用户核查后称群聊占其一周用量的 32%。反对的声音来自把工作流建在群聊上的用户，有人为每个项目开一个房间，有人运营约七个 Bot 的团队（[群聊回来了]({{< relref "/docs/grok-bot/sources/community/2026-11-30-grok-bot-group-chat-removed" >}})）。现在仍可「新建聊天」再选「新建群聊」，添加二至六个 Bot；群里只能有 Grok Bot。

官方一侧只有间接的变化：v1.9.0（12-08）写明被另一个 Bot 提问的 Team Bot 可以回复用户正在聊的 Team Bot，「Bot 之间往来 20 条消息后会停止」（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。12-07 的 Pages 文档写明页面上的按钮不能在群聊中使用（[docs：制作并分享页面]({{< relref "/docs/grok-bot/sources/official/2026-12-07-docs-make-and-share-a-page" >}})）。

推断：群聊保留下来，但成本问题没有解决；官方推荐的一个主 Bot 一对一分派，与上文 Bot Boss 的用户做法一致，往后群聊仍可能被收窄。AgentMsgr 自己卖跨厂商群聊产品，文中的成本分析带有产品立场；只读与撤回的经过有论坛帖和 X 帖为证，官方更新日志与文档都没有记载。

推断：群聊里不出现审批、密钥和草稿，说明涉及权限与对外发送的操作被收回到一对一线程处理；多 Bot 的设计让入口数量变多，Bot Boss 这类用户自建的汇总 Bot 是对打扰问题的回应。

## X：X Chat 与帖子中的 @bot

- **X Chat**：用户可在 iOS、Android 的 X 应用和 x.com 的 X Chat 中与 Bot 聊天，官方称「它们就是你在 Grok Bot 应用中使用的同一个 Bot」。官方称该支持「正在逐步推出」，需要最新版 X 应用；方案上需 The X Subscription 的 Premium、Super 或 Ultra，Plus 不包含 Grok Bot（[聊天与协作文档]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-chat-and-collaboration" >}})）。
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

12 月的文档与更新日志补了 Slack、Teams 里的几条规则：

- **谁的电脑、谁的账号、谁审批。** 12-08 的审批文档分两种场合：队友自己的聊天或 Slack 私信，用该成员的电脑，询问后用该成员的账号，由该成员审批；Slack 频道、讨论串或群聊，用该 Bot 的一台共享电脑和所有者或 Manager 添加的连接器，审批一栏为「没有人能」（[docs：审批与自动审查]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-approvals-and-auto-review" >}})）。11-16 的 Team Bot 文档写的是共享聊天中「只有它正在回答的人」处理审批卡（[文档：Team Bots]({{< relref "/docs/grok-bot/sources/official/2026-11-16-xai-docs-team-bots" >}})），两份文档说法不同。
- **发送回执与失败说明。** v1.9.0（12-08）起，Bot 发到 Slack 的回复下方显示「已发送至 Slack」，公开频道写频道名，点击在 Slack 中打开；在 Slack 或 Teams 中监听的例程，除非 Bot 已在该讨论串发过消息或被 @ 提及，不再在讨论串里显示工作状态。v1.10.0（12-09）起，聊天无法向 Slack 发布时，Bot「会说明没有发送任何内容，而不是声称已发送」。v1.11.1（12-11）起，Teams 频道的回形针附件以发送者的身份加载（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。

第三方横评对渠道的归纳比较一致：Grok Bot 是这批产品里进 Slack 和 Teams 的那一款。Daisuke Masuda 的十款常驻智能体对照在决策指南里把「在 Slack / Teams 中工作」指向 Grok Bot（[十款常驻智能体对照]({{< relref "/docs/industry/sources/community/2026-12-03-beyond-chatbot-always-on-agents" >}})），维络曲线 Velocity Curve 的规格总表写主要入口为桌面 App、手机、X、Slack、Teams（[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})）；Secmunch 写 Grok Bot 可在 Super 与 Ultra 方案上加入 Meet、Zoom、Teams 通话（[六款智能体接管一天]({{< relref "/docs/industry/sources/media/2026-12-06-six-agents-run-your-day" >}})）。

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

邮件之外，Bot 发邮件或 Slack 消息时默认也先出可编辑草稿卡，可对单个 Bot 关闭草稿；但从 Bot 自己的地址发出、用户没有在聊天中要求的邮件（例如例程发出的邮件）「总是先作为草稿等待」（[聊天与协作文档]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-chat-and-collaboration" >}})）。

推断：邮箱给了 Bot 一个独立于用户的对外身份，用来注册服务和收验证码；永久不可改、不可回收、一人一个，加上外发强制草稿和新联系人上限，看起来是为了防止地址被滥用来群发。

## 会议：加入 Meet、Zoom、Teams 通话

会议功能随 1.0 推出（[Grok Bot 1.0 发布]({{< relref "/docs/grok-bot/sources/official/2026-11-11-grok-bot-1-0" >}})），2026-11-23 的文档写明了用法（[文档：会议]({{< relref "/docs/grok-bot/sources/official/2026-11-23-xai-docs-meetings" >}})）：

- **入会。** 用户贴会议链接并批准卡片，Bot 以「Bot 名（某人的 Bot）- transcribing」的名字加入，由主持人放行。跟随日历的 Bot 可以自行加入已安排的会议；例程也可以派 Bot 入会，这时 Bot 只做笔记，不在会议聊天里回答。
- **会中。** Bot 旁听、做笔记，在会议聊天里回答问题。有人索要 Bot 手里尚未发出的内容时，Bot 告诉用户是谁在问并提出代发，「不会在会议中分享你的凭据」。会议室设备发来的请求视为来自房间；Zoom 私聊会私下回答。
- **会后。** 在聊天里发摘要和待办，更长的报告放在 Pages；用户可以随时索要过去会议的摘要或转录。会议使用发起会议者的设置。
- **控制。** 可在 Upcoming 中禁用交互、取消或让 Bot 退出。Enterprise 管理员可在团队仪表盘 Grok Bot 页的 Bot Capabilities 下开关全员 Bot 入会。
- **识别主人（测试中）。** TestingCatalog 12-11 在 macOS 版设置里发现一个 Meeting accounts 标签页，说明写「当这些账号之一在会议中时，你的 Bot 知道那是你」；社区版主 blankspeaker 把它列入 1.9.0 前发现的变更，但 1.9.0 的官方更新日志里没有这一项（[协作Projects测试中]({{< relref "/docs/grok-bot/sources/media/2026-12-11-testingcatalog-collaborative-projects" >}})）。

开放范围两处说法不一：1.0 发布稿写 Team、Enterprise 和 Ultra（[Grok Bot 1.0 发布]({{< relref "/docs/grok-bot/sources/official/2026-11-11-grok-bot-1-0" >}})），会议文档写 Team、Enterprise、Ultra 和 Super（[文档：会议]({{< relref "/docs/grok-bot/sources/official/2026-11-23-xai-docs-meetings" >}})）。12-01 重抓的 Teams 与 Enterprise 文档同样写「会议在 Team、Enterprise、Ultra 和 Super 套餐上可用」（[文档：Teams 与 Enterprise]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-teams" >}})），第三方对照 11-29 仍写 Team、Enterprise 和 Ultra（[七款智能体对照]({{< relref "/docs/industry/sources/community/2026-11-29-grok-bot-muse-openclaw-dots-best-ai-agent" >}})）。官方现有两份文档一致包含 Super，发布稿的写法可能是较早的范围。OpenAssistant 的 15 款对照在 12-02 复核时也写 Team、Enterprise、Super 与 Ultra 可加入会议（[十五款个人助理对照]({{< relref "/docs/industry/sources/community/2026-10-03-15-personal-assistants-openassistant" >}})）。

## 电话与车载

**电话。** 帮助文档写明，Bot 可以替用户给商家打电话，例如订位或询问订单，并回报结果（[聊天与协作文档]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-chat-and-collaboration" >}})）：

- 12-30 版文档写「电话功能在部分国家可用」，桌面和手机应用均支持，「可以问你的 Bot 它能打到哪里」；此前的版本写仅在美国提供。首次使用要同意通话条款，其中包括只联系「同意接听电话的商家和个人」。
- 每通电话前，卡片显示打给谁，用户选 Call 或 Cancel。通话中卡片显示状态和实时文字稿，可结束通话或接管（Take over）。对方问到 Bot 答不上的问题时，卡片显示问题和剩余回应时间，用户在 Your answer 中输入或跳过；Bot 想向对方提供更多细节时先问用户。
- 结束后可读文字稿、播放录音，桌面端可导出文字稿、下载录音。文档称「无论你的隐私设置如何，Bot 拨打的电话都不会用于训练 SpaceX 模型」。

官方语音指南（11-30）称「我们最近做了一个让 Grok Bot 代你打这些电话的方式」，强调接听方要知道是谁、为什么打来，并有审批和事后回顾（[指南：给 Bot 声音]({{< relref "/docs/grok-bot/sources/official/2026-11-30-giving-grok-bot-a-voice" >}})）。更新日志 v1.4.0（11-30）称呼出电话打给华盛顿或伊利诺伊的人或号码时「不再被拒绝」，没有说明此前限制的原因；同一版本还写道已验证的来电号码 30 天后过期，从临时号码打来的通话结束后，Bot 会提议设置用户自己的号码（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。从这条看，用户也可以打电话给 Bot，但没有资料说明拨入的方式。

12 月中旬的更新日志继续补电话的规则（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）：v1.10.0（12-09）起 Bot 不拨打 Do Not Call 名单上的号码，并告诉用户对方要求不被致电；v1.10.2（12-10）起用另一种语言打电话时整段开场白都用该语言；v1.11.1（12-11）起，接受通话条款后拨打用户自己已验证的号码立即拨出、不再出批准卡，外呼在接通前失败时说明没有拨出任何号码并提供重试，接通后无人说话则报告没有转写内容，不编造对话。

一份社区安装指南按文档转述电话规则，补充「通话会表明 Bot 是虚拟助手，可能会被录音，责任由你承担」，作者未测试电话，并称费用未公布（[实测：Grok Bot 指南]({{< relref "/docs/grok-bot/sources/community/2026-11-15-grok-bot-setup-running-bots-office" >}})）。

结论变化：2026-11-30 版本页依据更新日志的通话卡片与特工宇宙「不能替人打电话」的说法，判断电话可能尚未对所有用户开放、缺官方说明。截至 2026-12-03 的资料，官方已有完整说明，开放范围是美国；12-30 版文档又放宽到部分国家，没有列出清单。特工宇宙那句来自 11-10 的投资人使用比较（[特工宇宙]({{< relref "/docs/industry/sources/community/2026-11-10-tegongyuzhou-investor-daily-life" >}})），可能早于该功能开放，也可能是测试者不在美国，资料无法区分。

**车载。** Not a Tesla App 2026-10-15 的报道提到「上个月 Tesla 将 Grok Bot 集成到其车辆中」（[Not a Tesla App]({{< relref "/docs/grok-bot/sources/media/2026-10-15-notateslaapp-amazon-blocked" >}})）。官方语音指南写「CarPlay 与 Tesla 把同样的机会带到车里」，在路上告诉 Bot 需要什么、到达后再接着做，附一张 CarPlay 截图，界面以音频和一眼可读的反馈为主（[指南：给 Bot 声音]({{< relref "/docs/grok-bot/sources/official/2026-11-30-giving-grok-bot-a-voice" >}})）。第三方横评也列出 Tesla 汽车为可用平台之一（[四款横评：谁值得付费]({{< relref "/docs/industry/sources/community/2026-12-02-dots-muse-duet-grok-bot-compared" >}})）。

CarPlay 在 12-18 正式开放。据 9to5Mac，iPhone 应用更新后支持 CarPlay，演示中用户让 Bot 把 10 点的会议改到 10:30，双方说的话显示在屏幕上，可静音或结束通话；它与 5 月已支持 CarPlay 的 Grok 应用是两个应用（[9to5Mac：CarPlay]({{< relref "/docs/grok-bot/sources/media/2026-12-18-grok-bot-carplay" >}})）。Tesla 一侧，英国选购指南写 2026 Holiday Update（软件 2026.44.25）让已经拥有 Grok Bot 的车主可以从驾驶座与 Bot 对话，并说明车内自带的 Grok 助手与 Grok Bot 相互独立（[英国选购指南]({{< relref "/docs/industry/sources/community/2026-12-28-uk-buyers-guide" >}})，案头整理）。官方仍没有车载文档。

## 2026-12 的新入口：Apple Watch、页面链接与 macOS 指向即问

**Apple Watch（12-10）。** 据 9to5Mac，Grok Bot 上了 Apple Watch，「把你与 Bot 的语音通话带到手腕上」；手表应用有通话按钮、设置，以及在对话中以文字显示 Bot 回复的界面，可在手表上静音或结束通话。官方 @bot 账号同日发帖宣布（[登陆 Apple Watch]({{< relref "/docs/grok-bot/sources/media/2026-12-10-grok-bot-apple-watch" >}})）。the5krunner 的说法是手表充当遥控器，用户说出指令，工作在别处的电脑上完成（[Grok Bot 手表与健康数据]({{< relref "/docs/grok-bot/sources/community/2026-12-10-the5krunner-apple-watch-health" >}})）。9to5Mac 推测 CarPlay「可能是下一个」；官方 11-30 的语音指南已提到 CarPlay 并附截图（[指南：给 Bot 声音]({{< relref "/docs/grok-bot/sources/official/2026-11-30-giving-grok-bot-a-voice" >}})），CarPlay 随后在 12-18 正式开放，见上文。手表与 Apple Health 的细节见[设备]({{< relref "/docs/grok-bot/analysis/devices" >}})。

**页面链接（12-07）。** Pages 原是「文件与结果」文档里的一节，12-07 起拆成独立的两页文档（[docs：页面]({{< relref "/docs/grok-bot/sources/official/2026-12-07-docs-pages" >}})、[docs：制作并分享页面]({{< relref "/docs/grok-bot/sources/official/2026-12-07-docs-make-and-share-a-page" >}})）。页面以卡片发在聊天里；分享时可选邀请的人、团队所有人、组织所有人或「任何有链接的人」，分享出去的页面在 `pages.grok.bot` 上有自己的地址，只有最后一种无需登录（[docs：制作并分享页面]({{< relref "/docs/grok-bot/sources/official/2026-12-07-docs-make-and-share-a-page" >}})）。这给了 Bot 一个聊天之外的交付渠道：报告或仪表盘以链接发给不用 Grok Bot 的人。页面按钮只有所有者能用，且不能在群聊中使用（同上）。

**指向即问（12-11）。** v1.11.1 写明 macOS 上「指向即问（Point and Chat）」可从菜单栏或键盘快捷键打开，让用户把 Bot 指向屏幕上的任何内容提问或开工（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。

**协作 Projects（测试中）。** TestingCatalog 12-11 在 macOS 版隐藏界面中发现 Projects 侧边栏区和「New project」按钮，当前构建只能创建和列出项目，看不到内部；SpaceXSI 没有公布发布日期（[协作Projects测试中]({{< relref "/docs/grok-bot/sources/media/2026-12-11-testingcatalog-collaborative-projects" >}})）。文中称官方更新日志已提到可共享、带 Notes 页与 Library 的 Projects，但已收更新日志中只有 Bot 启动编码 Project（规划工作并运行自己的代理的云代理）的条目（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})），两者是否同一功能无法判断。

推断：Watch、页面链接和指向即问分别把入口推到了手腕、聊天之外的读者和桌面上的其他应用，都在把与 Bot 的交互从 Grok Bot 应用的聊天线程里分出去；群聊的去留和 Projects 则显示组织多个 Bot 的方式仍在调整。

## 2026-11 的补充：X 私信、Slack 用法与电话

- 访谈主持人 Garry Tan 提到 Grok Bot「已经内置在 X 的默认私信里」（[YC 核心团队访谈]({{< relref "/docs/grok-bot/sources/media/2026-11-14-rise-of-ai-coworkers" >}})）。
- Lauren Tan 主要在 Slack 线程和 X 上与 Bot 工作。Bot 有各自的 Slack 身份，Bot 之间也在 Slack 里对话，人能看到；只为个人服务的 Bot（如帮她选午餐的）不加入 Slack。客户成功团队把 Team Bot 放进 Slack，处理每分钟数百条客户消息，分流给合适的负责人（[YC 核心团队访谈]({{< relref "/docs/grok-bot/sources/media/2026-11-14-rise-of-ai-coworkers" >}})）。
- Offhand 对照表的电话一格写「在应用内呼叫它；可代你致电商家，仅美国」；@bot on X 不在欧洲经济区、英国和澳大利亚提供（[Offhand：五款并排对照]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}})）。这补上了电话渠道的一点信息，但它转述自厂商页面，没有给出处页。

## 2026-12 的补充：Slack 支持频道与第三方的身份说法

- 官方 12-03 的指南中，内部 Team Bot 有一个专属 Slack 支持频道，相关问题都引到那里，Bot 在帖子串里答复。指南称各部门「如今大部分工作都在 Grok Bot 里完成」，切换工具只会造成摩擦，因此原先的网页表单改为在对话中完成，演示里可在 Slack 或 Grok Bot 中进行（[搭建 Team Bot 最佳实践]({{< relref "/docs/grok-bot/sources/official/2026-12-03-guide-best-practices-team-bots" >}})）。
- Latent Space 节目页：Matt Palmer 入职 Cursor 时让早期 Grok Bot 接入团队知识库，代替询问经理，结果「大量答案原来已经在 Slack 里了」（[深挖 Grok Bot 1.0]({{< relref "/docs/grok-bot/sources/community/2026-12-03-latent-space-deep-dive-grok-bot-1-0" >}})）。
- OpenAssistant 的 15 款对照（12-02 复核）写 Grok Bot「没有自己的电话号码或邮箱」，需要它的桌面或移动应用之一（[十五款个人助理对照]({{< relref "/docs/industry/sources/community/2026-10-03-15-personal-assistants-openassistant" >}})）。邮箱一项与官方文档不一致：每个用户可在 mail.grokbot.com 下认领一个永久地址，供自己的所有 Bot 使用（[Agent Email 帮助]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-agent-email" >}})）。推断：该文以 Manus Cue「为每个智能体配备自己的邮箱、电话号码」为参照，地址属于用户而不属于单个 Bot，可能因此被写成没有邮箱。
- 12 月中旬几份第三方对照对入口的写法互有出入：Crumpy.net 12-11 写在 macOS、Windows、Linux 桌面应用、iOS、Slack 和 X 上，「Android 标注为即将推出」（[Grok Bot 与 Duet 配置]({{< relref "/docs/industry/sources/community/2026-12-11-crumpy-grok-bot-duet-setup" >}})）；NeatRead 12-12 写「无免费方案、无网页应用」（[NeatRead 四款实测对照]({{< relref "/docs/industry/sources/community/2026-12-12-neatread-duet-dots-muse-grok" >}})）。官方 FAQ 列有 iOS/Android 配套应用（[FAQ]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-faq" >}})），Android 的说法与官方不符；没有网页版这一点与官方入口清单一致。Vaul Labs 的作者转述同事推荐 Grok Bot 的理由是「就是太方便了，我什么事都能用手机做完」（[四款并行两周体验]({{< relref "/docs/industry/sources/community/2026-12-10-vaullabs-fall-for-grokbot" >}})）。

## 2026-12 下旬：iMessage、Slack 中的个人 Bot

**iMessage（12-22）。** 官方 X 帖只有两句：「Grok Bot 现已进入 iMessage」，「直接给你的 Bot 发短信，或者让它加入你和朋友的群聊」（[进入 iMessage]({{< relref "/docs/grok-bot/sources/official/2026-12-22-imessage-launch" >}})）。9to5Mac 描述了官方演示：八人群聊找聚餐地点，Bot 用 iMessage 投票给出三个选项，胜出后给每人发一个含安排的链接；单聊中安排两晚 Big Sur 行程、预订木屋并设提醒。功能需要更新 iPhone 应用，文章内容来自演示，不是实测（[9to5Mac：iMessage]({{< relref "/docs/grok-bot/sources/media/2026-12-22-grok-bot-imessage" >}})）。更新日志与文档没有对应条目，群聊里其他成员的消息如何处理、由谁审批，都没有说明。

结论变化：12-13 版本页写库中未见 Grok Bot 支持短信、iMessage 的说法，12-22 起 iMessage 已获支持。短信一侧仍不完整：Deepwater 的测试中，Grok Bot 能起草文本消息，不能代用户发送（[Deepwater 六款实测]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})）。两件事不同：前者是用户在 iMessage 里找 Bot，后者是 Bot 替用户给别人发消息。

**Slack 中的个人 Bot（12-20）。** 此前 Slack 频道主要由 Team Bot 进入。v1.14.0 起（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）：

- 用户在任何 Slack 线程中标记 @Bot，自己的 Bot 就以它自己的名字和头像回复；多人在同一线程标记时，每人得到自己的 Bot。也可以在 Slack 里私聊。
- 它能读取用户其他 Bot 的工作作为上下文并转交任务，能找合适的队友来标记、私信多名队友收集答复，知道谁在线和各人的当地时间，也能听语音片段、发语音备忘。
- 在大型频道里除非被标记否则保持安静，回复前再看一遍线程，已有队友作答就退让。Team Bot 则会在已加入的线程中持续回复，无需再次标记。

文档与更新日志有出入：12-30 版聊天与协作文档的交接表仍写，个人 Bot 在 Slack 频道线程中不能给其他 Bot 发消息，「Bot 会说自己做不到」（[聊天与协作文档]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-chat-and-collaboration" >}})）；更新日志写 @Bot 可以把任务转交给最合适的那个 Bot。哪一个是现状，资料没有说明。

**Microsoft Teams 频道（12-18）。** v1.13.1 起，经团队所有者或管理员批准，频道例程可以在没有提及 Bot 的帖子上运行（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。

**电话的管理与规则。** v1.12.1 给团队管理员一个「电话通话」开关，默认开启；关闭后成员的 Bot 不能拨打电话、接听短信专线，也不能注册成员自己的来电显示号码（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。Deepwater 的实测中 Grok Bot 对真实商家的 9 次通话全部成功，每次约 2 分钟，报告称它是「唯一能自己打电话的 agent」（[Deepwater 六款实测]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})）。

**朗读（12-18）。** Bot 回复的菜单提供「朗读（Read aloud）」（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。

推断：iMessage 与 Slack 中的个人 Bot 把使用场景从 Grok Bot 自己的线程移到已有的对话里，别人也能看到、也能影响 Bot 的工作。群聊中的审批与隐私边界随之变得重要，而这正是官方尚未写明的部分。

## 资料缺口

- 群聊只读与恢复的官方说明：经过只见于 AgentMsgr 整理的论坛帖与 X 帖，官方文档与更新日志均未记载；「可预见的未来」之后是否再收窄。
- 共享聊天里由谁审批：11-16 Team Bot 文档写被回答的人，12-08 审批文档写没有人能，缺变更说明。
- Apple Watch 应用能做什么：除语音通话外能否审批、看任务进度；Android 手表是否有对应应用。
- 协作 Projects 的功能与开放时间（目前只有 TestingCatalog 的未发布界面）；Meeting accounts 设置是否已上线。
- 电话的费用与是否计入用量；通话条款全文；v1.4.0 前对华盛顿、伊利诺伊的呼出限制原因；用户拨入 Bot 的方式（更新日志只提到「已验证的来电号码」）。
- X Chat 与 @bot 的使用情况、逐步推出的进度，以及地区排除的原因。
- 会议功能的开放档位（Super 是否包含）；会议转录的保存期限、参会者是否知情并同意。
- CarPlay 与 Tesla 车载集成的官方文档：CarPlay 已于 12-18 开放，Tesla 一侧只有第三方的一句说明。
- iMessage 的官方文档：开放地区与套餐，群聊中由谁审批，其他成员的消息如何保存；WhatsApp 与普通短信渠道仍未见官方说法。
- 个人 Bot 在 Slack 频道里能否把任务转交给其他 Bot：更新日志 v1.14.0 与 12-30 版文档说法不一。
- 电话可拨打的国家清单。
- iPhone 推送逐步推出等移动端限制的后续变化（Android 分享面板 12-08 版文档已不再只收文本）。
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

**2026-12-13 增量**

- [群聊回来了]({{< relref "/docs/grok-bot/sources/community/2026-11-30-grok-bot-group-chat-removed" >}})、[AgentMsgr 深度评测]({{< relref "/docs/grok-bot/sources/community/2026-11-10-grok-bot-review-agentmsgr" >}})：群聊只读一天与保留的经过。
- [docs：审批与自动审查]({{< relref "/docs/grok-bot/sources/official/2026-12-08-docs-approvals-and-auto-review" >}})：Slack 频道、群聊的电脑、账号与审批。
- [更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})：v1.9.0–v1.11.1 的 Slack 回执、Bot 间 20 条上限、电话规则、指向即问。
- [docs：制作并分享页面]({{< relref "/docs/grok-bot/sources/official/2026-12-07-docs-make-and-share-a-page" >}})、[docs：页面]({{< relref "/docs/grok-bot/sources/official/2026-12-07-docs-pages" >}})：页面分享与 `pages.grok.bot` 链接。
- [登陆 Apple Watch]({{< relref "/docs/grok-bot/sources/media/2026-12-10-grok-bot-apple-watch" >}})、[Grok Bot 手表与健康数据]({{< relref "/docs/grok-bot/sources/community/2026-12-10-the5krunner-apple-watch-health" >}})：Apple Watch 应用。
- [协作Projects测试中]({{< relref "/docs/grok-bot/sources/media/2026-12-11-testingcatalog-collaborative-projects" >}})：Projects 与 Meeting accounts（测试中）。
- [文件与结果文档]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-files-and-results" >}})：Android 分享面板。
- [六款智能体接管一天]({{< relref "/docs/industry/sources/media/2026-12-06-six-agents-run-your-day" >}})、[十款常驻智能体对照]({{< relref "/docs/industry/sources/community/2026-12-03-beyond-chatbot-always-on-agents" >}})、[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})、[四款并行两周体验]({{< relref "/docs/industry/sources/community/2026-12-10-vaullabs-fall-for-grokbot" >}})、[Grok Bot 与 Duet 配置]({{< relref "/docs/industry/sources/community/2026-12-11-crumpy-grok-bot-duet-setup" >}})、[NeatRead 四款实测对照]({{< relref "/docs/industry/sources/community/2026-12-12-neatread-duet-dots-muse-grok" >}})：第三方对入口与渠道的归纳。

**2027-01-01 增量**

- [进入 iMessage]({{< relref "/docs/grok-bot/sources/official/2026-12-22-imessage-launch" >}})、[9to5Mac：iMessage]({{< relref "/docs/grok-bot/sources/media/2026-12-22-grok-bot-imessage" >}})：iMessage 单聊、群聊与投票演示。
- [更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})：v1.12.1 至 v1.14.0 的 Slack、Teams、电话开关与朗读。
- [聊天与协作文档]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-chat-and-collaboration" >}})（12-30 版）：电话范围改为部分国家、Slack 交接表。
- [9to5Mac：CarPlay]({{< relref "/docs/grok-bot/sources/media/2026-12-18-grok-bot-carplay" >}})、[英国选购指南]({{< relref "/docs/industry/sources/community/2026-12-28-uk-buyers-guide" >}})：CarPlay 开放与 Tesla 车内使用。
- [Deepwater 六款实测]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})：电话实测与文本消息的限制。
