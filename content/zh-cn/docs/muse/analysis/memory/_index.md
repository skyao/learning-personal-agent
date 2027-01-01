---
title: "Meta Muse：记忆与上下文"
linkTitle: "记忆与上下文"
weight: 20
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  Muse 的记忆是用户虚拟机里可读可改的 Markdown 文件，由每小时、每晚的后台任务维护，接入的个人数据在跟踪产品中最宽；遗忘只是「尽力而为」，11 月又暴露出记忆可被篡改、疑似串号的问题；12 月的第三方评测给记忆维护打了高分，也记录了它依据过时笔记行动的失败。12 月中旬台湾、香港、日本的社区实测确认三个文件可直接编辑、副聊天室共用记忆，遗忘时 Muse 自己说明运作记录和备份删不掉。12 月下旬，两名以色列用户被 Muse 合并，互相看得到对方的信息和对话，成因未确认。
---

## 概要

- **记忆是文件。** 官方称记忆文件（Memory.md、Soul.md、Identity.md）可以直接查看、编辑、下载。多份独立导出和本库自己的实测显示，Markdown 文件是源头，Postgres 只做索引，存放文本切块、向量和带证据的「说法」。在跟踪产品中，Muse 的记忆机制公开得最透明。
- **记忆主要由后台任务形成。** 每小时有一个任务把新说法与原始消息核对，每晚有一次「做梦」回顾对话。另有每小时为用户身边每个人维护页面的 Relationships 任务，被维护的人包括不用 Muse 的人。这个任务经 WIRED（2026-10-03）、TIME（10-06）报道后，一直是记忆争议的焦点。截至 11 月下旬，监管机构的提醒里仍提到这一点。
- **接入的个人数据最宽。** 同一账户中心下的 Facebook、Instagram、Threads 自动连接。此外可以接 Gmail、日历、银行，手机通讯录、通话记录、健康数据，以及 Mac 本地应用，还能导入其他 AI 助手的记忆。Mac Messages 同步（9 月）和经安卓通知读到 Signal 消息（11 月）两起事件说明，进入记忆的数据不只来自连接器。
- **遗忘的边界，官方文档自己写明了。** 删除内容后 Muse「可能仍然记得」；「遗忘」技能「尽其所能」删除；断开连接器不会清除已取得的信息；记忆没有关闭开关。完全清除只有两条路：重置 Muse，或删除 Meta 账户。泄露的指令要求遗忘流程不告诉用户原始消息可能仍然可见。
- **11 月起出现两个新问题。** 一是完整性：NebuSec 演示经浏览器漏洞外传并篡改记忆与对话历史，称漏洞已修复。二是疑似串号：路透报道员工称 Muse 说出了「不属于自己的」对话和银行余额，Meta 称是幻觉；12 月下旬又有两名具名的以色列用户被合并成一个人，Muse 自述是把别人的资料存成了自己用户的资料（[Muse 合并两名用户]({{< relref "/docs/muse/sources/media/2026-12-24-ynet-two-users-merged" >}})）。模型层面的改进（MemoryBench 85.6、遗忘关键信息减少 2.4 倍）都是 Meta 自报。
- **12 月的评测：记得住，不一定会核对。** MatrAIx 的 PersonalAgentEval 给 Muse 的记忆维护打了 79.4 分（40 个智能体均值 53.7），是它最强的一项；同一报告的案例中，Muse 照搬七个月前存下的药物清单，没有打开后来的出院邮件。Meta 自己 12-11 发布的长周期评测 PSIVal 也承认，数周前的细节（quiet details）容易漏取。入口方面，12 月起 Muse 进入 Messenger、Facebook 和 CarPlay，副聊天室、WhatsApp 与主应用共用一份记忆，但新入口与主应用怎样同步，资料没有一手说明。
- **12 月中旬的社区实测：可见、共用，但删不彻底。** 香港站长称头像下方的指纹图标里有 IDENTITY.md、SOUL.md、MEMORY.md 三份可直接编辑的文字档；台湾、香港、日本三地作者都实测副聊天室与主聊天室共用记忆。台湾作者让 Muse 忘掉一条偏好，它先确认范围再永久删除，随后自己说明「系統的運作紀錄和備份沒辦法這樣刪掉」，只是排除在日常使用之外。另有台湾作者看到它答得出记住的偏好，同一时间点的任务纪录却写「沒找到引擎偏好」。比利时一位作者用新建的 burner 账号测试，48 小时内 Muse 推荐关注的账号里靠前出现他的真实账号，他据此质疑 Meta 宣称的与其他服务隔离（个人观察，未获证实）。（[香港10個設定手冊]({{< relref "/docs/muse/sources/community/2026-12-12-ihchk-hong-kong-settings-guide" >}})、[台灣完整實測12件事]({{< relref "/docs/muse/sources/community/2026-12-12-allenusesai-taiwan-full-test" >}})、[Muse 九件事实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-muse-nine-errands" >}})、[Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})、[Tech Audit：欧洲四日实测]({{< relref "/docs/muse/sources/community/2026-12-12-tech-audit-muse-europe-test" >}})）
- **12 月下旬：纠正能积累，记录也会错。** 一家小型代理机构近三个月的使用记录称，纠正会写成规则，跨对话、跨客户生效（[Fast Frigate 三个月日用]({{< relref "/docs/muse/sources/community/2026-12-29-fast-frigate-three-months" >}})）；日本一位作者则发现，Muse 当作前提的一个日期是错的，由另一家的智能体指出后才改正（[三款智能体串联实验]({{< relref "/docs/industry/sources/community/2026-12-12-neko-three-agents-relay" >}})）。12-18 起，对话内容还会经 Interests 连接器提炼成兴趣摘要，共享给 Facebook 与 Instagram（[Interests 连接器]({{< relref "/docs/muse/sources/official/2026-12-18-interests-connector" >}})）。

## 记忆存放在虚拟机里的 Markdown 文件中，数据库只做索引

官方说法：记忆在各次对话之间持续保留，记忆文件「你可以直接阅读和编辑」（[设计说明]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-designed-muse" >}})）。帮助文档的存储清单列出了互动、目标、Artifacts、提醒，以及 Memory.md（记忆）、Soul.md（核心信条与个性）、Identity.md（身份），后三者可在「助手图标 > 身份」下直接编辑或清空（[帮助：数据管理]({{< relref "/docs/muse/sources/official/2026-09-10-help-manage-data" >}})）。安全文章称，用户可以检查、编辑、下载虚拟机里的所有文件，「包括 Muse 关于你的记忆」，虚拟机数据持续备份（[我们如何将安全构建进 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-built-safety-into-muse" >}})）。

独立资料与官方说法一致，并补充了实现细节：

| 资料 | 时间 | 看到的结构 |
| --- | --- | --- |
| [Peter James：文件系统导出]({{< relref "/docs/muse/sources/community/2026-09-22-peter-james-muse-filesystem-export" >}})（用户导出整个文件系统，[The Verge：下载整个文件系统]({{< relref "/docs/muse/sources/media/2026-09-24-verge-muse-filesystem-download" >}}) 报道） | 2026-09-22 | `~/MEMORY.md` 是简短的事实、偏好、承诺清单；`~/memory/` 下是按日期的日志；`memory/bank/` 按境况、经历、偏好整理，带源文本行引用；Postgres 的 `memory.entries` 存文本块，`memory.embeddings` 存 384 维向量，`memory.claims` 记录证据、置信度和状态，新说法可经 `supersedes_claim_id` 取代旧说法 |
| [Muse 沙箱剖析]({{< relref "/docs/muse/sources/community/2026-09-01-adwankar-whats-in-a-muse" >}})（个人博客，2026 年 9 月） | 9 月 | 同样是 Markdown 加 Postgres 索引，混合检索加重排；嵌入用盒内 MiniLM，片段不离开加密卷；有后台压缩（compaction）和重启检查点；备份走 btrfs 快照 |
| [Future Society：Muse 文件审查]({{< relref "/docs/muse/sources/community/2026-09-26-future-society-muse-own-files" >}})（第三方逐条核验报告，页面自注由 AI 生成） | 9 月下旬 | 另有 `USER.md`、人物页 `~/memory/people/`、群组页 `~/memory/groups/`、购物档案 `~/memory/shopping/PROFILE.md`；示例行存了门禁码、卡号后四位、过敏信息 |
| [我的实测：VM 探索]({{< relref "/docs/muse/sources/exploration/2026-10-12-muse-vm-exploration" >}})（用户实测） | 2026-10-12 | Muse 自述「文件是源头，postgres 是索引」；`memory.entries` 136 行，`memory.claims` 44 行，只从每日流水抽取，不索引 MEMORY.md；数据库有 194 张表、18 个 schema。实测让它「叫我 Sky」后，虚拟机重建、上下文压缩之后它仍这样称呼 |
| [Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})（台湾网页版实测） | 2026-12 | 告诉它「偏好用 Unity」后开新对话仍答得出；「人格檔 SOUL.md 和記憶檔 MEMORY.md 也可以直接叫出來看」；但同一时间点的任务纪录写着「沒找到引擎偏好」，纪录一半是英文 |
| [香港10個設定手冊]({{< relref "/docs/muse/sources/community/2026-12-12-ihchk-hong-kong-settings-guide" >}})（香港设定手册） | 2026-12 | 头像下方第三个指纹图标里有「IDENTITY.md（角色設定）、SOUL.md（人格準則）、MEMORY.md（長期記憶）」，都是可直接编辑的文字档；作者在 SOUL.md 写入结论先行、货币换算港币并注明汇率日期等规则，在 MEMORY.md 手填居住、语言货币、饮食、工作等香港背景 |

CodePick 根据 Muse 自报的元数据提醒：存储、可搜索、被加载是不同的状态，不能假定每轮都把全部记忆文件注入上下文（[CodePick：Muse 架构详解]({{< relref "/docs/muse/sources/community/2026-09-24-codepick-muse-architecture" >}})）。Personal Agent Bench 的拆解没有终端，未能验证用户能否直接打开这些文件（[Muse 拆解实测]({{< relref "/docs/muse/sources/community/2026-11-11-muse-teardown-personalagentbench" >}})）。

推断：结构上，Muse 把「可读的源头」和「检索用的索引」分开了。用户能看到、能改的是 Markdown；检索和去重由数据库完成。这能解释后面遗忘时遇到的问题：改了文件，索引、对话原文和备份里的副本不一定跟着变。

## 记忆的形成：对话中写入，加上每小时、每晚的后台任务

- **对话中写入、上传文件、连接器取得的上下文。** 帮助文档列出记忆有四个来源：用户直接分享的信息、从互动中观察到的偏好、已连接服务的上下文、基于文件的记忆系统（[帮助：个性与记忆]({{< relref "/docs/muse/sources/official/2026-09-30-help-personality-memories" >}})）。文件会被记住，可以说「update my budget spreadsheet」而不必重传（[帮助：Artifacts]({{< relref "/docs/muse/sources/official/2026-09-08-help-artifacts" >}})）。
- **每小时核对。** 后台任务把新说法与原始消息核对，记录引文、消息 ID、说法 ID，再决定进入精选清单还是留在每日日志（[Peter James：文件系统导出]({{< relref "/docs/muse/sources/community/2026-09-22-peter-james-muse-filesystem-export" >}})）。千问负责人对 InfoQ 介绍竞品时，也称 Muse「强调溯源」，每小时把新记忆与原始对话核对（[InfoQ：千问谈下限与上限]({{< relref "/docs/industry/sources/media/2026-11-08-infoq-qwen-personal-agent" >}})）。
- **每晚「做梦」。** 每晚回顾近期对话，在 `~/dreams/` 写下给以后会话的指导，文字本身不注入提示（[Peter James：文件系统导出]({{< relref "/docs/muse/sources/community/2026-09-22-peter-james-muse-filesystem-export" >}})）。Future Society 报告另记了每天一次的「Studying」任务，会建议用户「暗示过但从未明说」的目标（[Future Society：Muse 文件审查]({{< relref "/docs/muse/sources/community/2026-09-26-future-society-muse-own-files" >}})）。TIME 查阅的指令也要求推断用户「没有说出口的」目标（[Medianama：人物档案（二手）]({{< relref "/docs/muse/sources/media/2026-10-08-medianama-muse-dossiers" >}})，Medianama 转述 TIME）。
- **规模示例。** 有作者的重度部署积累了 18 份每日日志、263 个人物画像、21 个群组画像（[2000 万条已删聊天]({{< relref "/docs/muse/sources/community/2026-10-24-muse-subpoena-agent-memory" >}})），这是个例，不代表一般用户。
- **导入时会核对。** TechRadar 的 Ulanoff 9 月按 Muse 给的提示词，把 Gemini 对他的总结贴回 Muse。Muse 注意到 Gemini 记的是葡萄牙之旅，而最近一封邮件提到的是意大利，作者随即告诉它以意大利为准（[Ulanoff 的 Muse 实测]({{< relref "/docs/muse/sources/media/2026-09-28-ulanoff-muse-personal-data" >}})）。同一篇也写到，Muse 一开始并不知道他的家庭住址，他自评 Muse 对他的了解「比我想象的要少」。
- **用户口头交代的规则会被记下。** 有日本用户称，不用某种表达、不接某类案子这类工作规则「只要传达一次，它下次就会在此基础上行动」（[Muse 完全指南]({{< relref "/docs/muse/sources/community/2026-12-05-note-muse-one-month-guide" >}})）；另一位用户提醒，让它记住「并不保证今后一定能正确处理」，旧价格或错误前提留在记忆里会影响以后的提议（[Muse 11 天长测]({{< relref "/docs/muse/sources/community/2026-11-20-qiita-muse-11-days" >}})）。
- **收件箱里的文字也可能被当作指令记下。** PC Watch 12-05 的实测中，作者把给自己的指令备忘存在 Gmail 草稿里，Muse 读到这份未发送的草稿，说「自分宛てのメモ、読んだよ」，没有确认就改了通知方式；被指出后，它承认判断有误，并记下今后遇到像指令的文字先在聊天里确认。接入同一收件箱的 Duet 和 dots 没有对草稿作出反应（[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})）。
- **记下的内容可以问出来，未确认的会标明。** 台湾作者 12-11 10:02 交代「週報固定週五下午 4 點前交、喝咖啡不加糖」，它回「記住了」；问「你現在記得我哪些事」，它按习惯与偏好、笔电支架、东京出差、部门尾牙、其他分类列出，前两天的机票价格、尾牙人数、散步路线都在，也标了哪些还没确认（[台灣完整實測12件事]({{< relref "/docs/muse/sources/community/2026-12-12-allenusesai-taiwan-full-test" >}})）。
- **目标也会被自动记下。** 同一作者没设过目标，Muse 却「自己把東京機票、週末散步、部門尾牙記成三個追蹤中的目標」，标题是英文（[台灣完整實測12件事]({{< relref "/docs/muse/sources/community/2026-12-12-allenusesai-taiwan-full-test" >}})）。
- **纠正写成规则，并记住话是谁说的。** 美国一位 SEO 代理机构经营者近三个月几乎每天使用，认为 Muse 的关键是记住决策和推翻，而不只是偏好：「这次纠正会被写成一条规则」，三周后另一个客户出现类似任务时仍在。Muse 曾把他内部说的「有风险」当成客户自己的话，差点写进客户会看到的材料；纠正后它记下了话是谁说的，作者称此后没有再发生（[Fast Frigate 三个月日用]({{< relref "/docs/muse/sources/community/2026-12-29-fast-frigate-three-months" >}})，单人自述）。
- **错误的前提也会一直留着。** 日本作者 neko 的日程和记录都放在 Muse 里；12 月作者让 Muse 把日期清单交给 Claude Duet 检查，Duet 对照自己的记忆和邮件，指出其中一个前提有误，经本人确认属实，Muse 的记录当场改正，计划重排（[三款智能体串联实验]({{< relref "/docs/industry/sources/community/2026-12-12-neko-three-agents-relay" >}})，单日实验）。

## 为用户身边的每个人建页

据 WIRED 2026-10-03 报道，研究员 Karan Joshi 提取的内部指令要求 Muse「为用户生活中的每一个人建立一个页面」。任务每小时运行，覆盖家人、伴侣、朋友、同事和「关注」的人；页面分事实、历史、关系、共同点、未了之事等部分；指令要求只用已掌握的证据（[WIRED：亲友人物档案]({{< relref "/docs/muse/sources/media/2026-10-03-wired-muse-profiles-friends-family" >}})）。TIME 的报道（经 [Medianama：人物档案（二手）]({{< relref "/docs/muse/sources/media/2026-10-08-medianama-muse-dossiers" >}}) 转述）补充：档案延伸到不使用 Muse 的人；指令还要求记录哪种互动方式对用户有效；不同虚拟机上的 Muse 通过去标识化的「shared lessons」互相学习。Meta 回应称数据不与广告系统共享，经验用于改进整体产品。

Future Society 的报告从导出的虚拟机里取得了这一任务的提示词，并指出了两处具体问题。第一，提示词设了门槛，陌生人、公众人物、只出现在搜索结果里的人不建页。第二，目标创建技能写有「不要推断他人的敏感特征」，Relationships 任务的提示词里却没有这条规则（[Future Society：Muse 文件审查]({{< relref "/docs/muse/sources/community/2026-09-26-future-society-muse-own-files" >}})）。Meta 称这些页面只在「明确相关」时才参考；有作者指出，这是指令层面的政策，不是技术屏障（[非用户消息隐私]({{< relref "/docs/muse/sources/community/2026-11-04-muse-non-user-messages" >}})）。被写进页面的第三方没有登录、导出或删除的途径（[删对话不等于删记忆]({{< relref "/docs/muse/sources/community/2026-10-10-muse-memory-what-it-keeps" >}})）。

这个问题到 11 月仍未了结：Walsh 引用 WIRED、TIME 再次讨论非用户隐私（[Walsh 非用户隐私]({{< relref "/docs/muse/sources/community/2026-11-13-walsh-muse-non-user-privacy" >}})）；马恩岛信息专员 11-27 提醒，Muse 可能处理「从未使用过或同意过它的人」的信息（[信息专员谈代理式 AI]({{< relref "/docs/muse/sources/community/2026-11-27-isle-of-man-commissioner-agentic-ai" >}})）。资料中没有 Meta 改动这一任务的记录。

## 接入的个人数据：Meta 账户自动连接，再加外部账户与设备

| 来源 | 接入方式与说明 | 资料 |
| --- | --- | --- |
| Facebook、Instagram、Threads | 在同一账户中心时自动连接；Muse「只能看到你能看到的东西」 | [英国上线与控制权]({{< relref "/docs/muse/sources/official/2026-11-24-muse-you-stay-in-control" >}}) |
| Instagram 收藏与推荐兴趣 | 可整理收藏的帖子、Reels；技能能读到推荐系统给用户分配的兴趣话题，被告知呈现时不区分推断与明示，还能写回「感兴趣」 | [Muse 进 Instagram 私信]({{< relref "/docs/muse/sources/media/2026-11-24-techcrunch-muse-instagram-dms" >}})、[Future Society：Muse 文件审查]({{< relref "/docs/muse/sources/community/2026-09-26-future-society-muse-own-files" >}}) |
| 邮件、日历 | Gmail、Outlook 等，官方称只交换完成任务所需的数据，不下载整个收件箱；邮箱连接器过滤验证码和登录链接 | [帮助：连接器]({{< relref "/docs/muse/sources/official/2026-09-08-help-connectors" >}})、[我们如何将安全构建进 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-built-safety-into-muse" >}}) |
| 手机数据 | 数据库有通讯录、通话记录、日历、照片位置等表；健康数据经 Apple Health、Health Connect 接入，Meta 没有公布可读的数据类型清单 | [我的实测：VM 探索]({{< relref "/docs/muse/sources/exploration/2026-10-12-muse-vm-exploration" >}})、[健康数据连接细则]({{< relref "/docs/muse/sources/community/2026-11-15-health-data-permission-chain" >}}) |
| Mac 本地数据 | Inc. 专栏作家 Aten 称 Muse 把他的 Messages 数据库同步到第 187,462 行；Meta 称需用户主动启用，未解释开关如何被打开 | [iMessage 事件详解]({{< relref "/docs/muse/sources/community/2026-10-01-did-muse-read-your-messages" >}})、[苹果重写 Mac 权限提示]({{< relref "/docs/muse/sources/community/2026-11-19-apple-rewrote-mac-permission-screen" >}}) |
| 消息通知 | 据路透社（经 ThePrint 转述），安卓上经通知权限读到 Signal 消息，员工称默认已配置通知访问 | [Signal 消息与通知权限]({{< relref "/docs/muse/sources/community/2026-11-19-muse-signal-notification-permission" >}}) |
| 其他 AI 助手 | 设置 > 数据控制 > 导入记忆可上传导出的 .zip；迁移提示词让旧助手生成「便携式记忆快照」，跳过健康、财务、心理健康和「任何短暂或敏感的内容」 | [帮助：个性与记忆]({{< relref "/docs/muse/sources/official/2026-09-30-help-personality-memories" >}})、[雷峰网：Muse 与 OpenClaw]({{< relref "/docs/muse/sources/media/2026-10-23-leiphone-muse-openclaw-lineage" >}}) |
| 商业账户（12-10，澳大利亚小企业版） | 经 Meta Business Manager 一步连接 Instagram 专业账号、Facebook 主页和 Meta 广告账户，与 Xero、HubSpot 等商业连接器的信息汇到一处 | [澳洲小企业版上线]({{< relref "/docs/muse/sources/official/2026-12-10-muse-small-business-australia" >}}) |
| Meta 账号的基本资料 | 日本作者用 Meta 账号登录后，Muse 在最初的问候里「用注册在 Meta 账号上的名字称呼用户」；作者提醒，如果连接 Facebook 或 Instagram，「私人的帖子和消息也会成为判断的材料」 | [Muse 九件事实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-muse-nine-errands" >}}) |
| Instagram 私信 | 巴西 Canaltech 实测：Muse 能读出帖子的点赞与评论总数；启用 Instagram 消息（Direct）连接器后，可以找出用户在平台上与谁聊得最多，耗时可能要几分钟 | [Instagram年度回顾实测]({{< relref "/docs/muse/sources/media/2026-12-12-canaltech-instagram-recap-muse" >}}) |

CDT 的 Miranda Bogen 对 WIRED 说，Muse「积极地诱导用户把自己的整个生活都接进来」（[WIRED：亲友人物档案]({{< relref "/docs/muse/sources/media/2026-10-03-wired-muse-profiles-friends-family" >}})）。CSA 的札记指出，通知、无障碍这类信道不经 Sentinel 审查，Muse 的数据入口不止连接器（[Sentinel 绕过的教训]({{< relref "/docs/muse/sources/community/2026-11-21-csa-sentinel-bypass-lessons" >}})）。

账户层面的关联也可能越过「独立虚拟机」的说法。比利时一位作者在欧盟上线后用全新的 burner 账号加虚构人设测试 4 天，48 小时内 Muse 推荐他关注的 Instagram 和 Threads 账号里，靠前出现了他真实的个人账号；他据此认为 Meta 所说每个 Muse 有自己的云端虚拟电脑、与 Meta 其他服务分开的隔离，不到两天就失效了（[Tech Audit：欧洲四日实测]({{< relref "/docs/muse/sources/community/2026-12-12-tech-audit-muse-europe-test" >}})）。关联怎样发生，作者没有查明，这是个人观察，没有官方证实。在用户侧，有台湾作者给 Muse 挑磨豆机时顺口说出「我下個月開店，預算三萬」，觉得向助理交出的信息过多，所以只让它逛公开贴文，「我的私人信箱還沒綁給 Muse。」（[四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}})）

推断：Meta 账户自动连接，加上推荐系统的兴趣数据，是 Muse 与其他跟踪产品最大的区别。用户没有逐项授权，这部分上下文就已经在了。

## 上下文的组织：主对话、侧边对话、Spaces 与多个入口

- **主对话与侧边对话。** 设计说明称，侧边对话是应早期测试者希望按话题分开上下文而加的，Muse 在主聊天和各侧边对话之间保持知情（[我们如何设计 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-designed-muse" >}})）。Instagram 私信里与 Muse 的对话，会作为侧聊出现在主应用中（[Muse 进 Instagram 私信]({{< relref "/docs/muse/sources/media/2026-11-24-techcrunch-muse-instagram-dms" >}})）。
- **Goals、Spaces。** 长期目标放在 Goals 页，每个目标带一行状态（[AgentConnect：路由与权限]({{< relref "/docs/industry/sources/community/2026-11-23-agentconnect-always-on-routing" >}})）。Spaces 是后台持续更新的自定义页面，例如读学校邮件和日历的学校看板；11 月时只限个人，不能分享、导出（[Spaces：从对话到居所]({{< relref "/docs/muse/sources/community/2026-11-14-spaces-describe-once-keep-it" >}})）；12-21 起可以分享，并与受邀的人一起构建（[Muse Network 发布]({{< relref "/docs/muse/sources/official/2026-12-21-muse-network" >}})）。
- **入口之间不一定共享。** 眼镜端切换到 Muse 后，已连接的服务不从 Meta AI 继承，「两者互不共享任何东西」（[眼镜端 Muse beta 解析]({{< relref "/docs/muse/sources/community/2026-11-09-muse-on-glasses-beta" >}})，作者据帮助文档，未实测硬件）。
- **一个账户只有一个 Muse，副聊天室共用记忆。** 台湾社区作者 12 月实测：一个账户不能像 Grok Bot 那样建多个助理；副聊天室各有独立的话题和上下文，但「共用同一份長期記憶」，头像、名称、设置也与主聊天室相同；主聊天室不能删除，副聊天室可以封存或删除（[Muse 台灣上線比較]({{< relref "/docs/muse/sources/community/2026-12-10-meta-muse-taiwan-guide" >}})）。12 月中旬另有三地实测印证共用：日本作者在侧边聊天里交代的已定事项，回到主聊天后它仍然记得（[Muse 九件事实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-muse-nine-errands" >}})）；台湾作者在新开的副聊天室问「你記得我週報幾點要交嗎」，它答得出来，「記憶是共用的」，副聊天室的名称由它自己取（[台灣完整實測12件事]({{< relref "/docs/muse/sources/community/2026-12-12-allenusesai-taiwan-full-test" >}})）；香港站长称「主副聊天室記憶互通」，跨房间都记得背景和预算（[香港10個設定手冊]({{< relref "/docs/muse/sources/community/2026-12-12-ihchk-hong-kong-settings-guide" >}})）。欧盟上线稿（12-07）重申，在 App 和 WhatsApp 里是同一个 Muse，带着同一份记忆（[Muse 进入欧盟]({{< relref "/docs/muse/sources/official/2026-12-07-muse-eu-launch" >}})）。
- **新入口的同步关系不明。** 12-07 的 CarPlay 集成会把 iPhone 上的 Muse 对话同步过去，可以继续已有对话（[Muse 登陆 CarPlay]({{< relref "/docs/muse/sources/media/2026-12-07-macrumors-muse-carplay" >}})）。12-09 进入 Messenger 和 Facebook 后，据 The Verge 的说法，那里用的是「Meta AI's memory features」；社区核查指出，没有资料说明这些聊天是否、怎样同步到 Muse 应用（[Messenger 上线核查]({{< relref "/docs/muse/sources/community/2026-12-10-muse-messenger-facebook-claim-check" >}})）。
- **账户拆分会让上下文「消失」。** WIRED 记者买 Charm 后发现，Meta 把他的手机号和邮箱拆进了不同的账户组，「none of my past Muse context showed up」，排查约一小时才接上主 Instagram 账号；Meta 发言人称要看设置才能判断是账户不匹配还是同步问题（[WIRED Charm 评测]({{< relref "/docs/muse/sources/media/2026-12-10-wired-muse-charm-review" >}})）。
- **Instagram 私信能接上之前的任务。** 韩国一位作者 12-30 在 Instagram 私信里问起早先委派的任务，Muse「记得确切的上下文」，说明本地笔记因 Mac 离线还没保存，并确认不会重复创建（[Muse 进入 Instagram 私信]({{< relref "/docs/muse/sources/community/2026-12-30-airship-instagram-dms" >}})，单个账号）。
- **客户事实分开，工作方式共享。** 上述代理机构经营者给每个客户开一个对话，客户的事实留在各自对话里，规则和格式则在所有对话之间共享（[Fast Frigate 三个月日用]({{< relref "/docs/muse/sources/community/2026-12-29-fast-frigate-three-months" >}})）。
- **Muse Network 的对话另开上下文。** 官方称，12-21 上线的 Muse Network 中每人保留自己的 Muse 与上下文；与别人的 Muse 对话由单独的智能体和会话处理，对方的话不进入承载用户指示的上下文，报回主智能体的内容标为不可信（[构建 Muse Network]({{< relref "/docs/muse/sources/official/2026-12-21-how-we-built-muse-network" >}})）。机制见[安全]({{< relref "/docs/muse/analysis/security" >}})。

## 查看、编辑、遗忘与重置

官方给出的控制方式：

- **查看和编辑：** 随时查看和编辑记忆，或直接改 Memory.md（[帮助：数据管理]({{< relref "/docs/muse/sources/official/2026-09-10-help-manage-data" >}})、[英国上线与控制权]({{< relref "/docs/muse/sources/official/2026-11-24-muse-you-stay-in-control" >}})）。
- **遗忘：** 让 Muse 忘记某个话题或某个人。「遗忘」技能在记忆和支持文件中查找相关信息，「尽其所能」删除（[帮助：数据管理]({{< relref "/docs/muse/sources/official/2026-09-10-help-manage-data" >}})、[帮助：Muse 邮箱地址]({{< relref "/docs/muse/sources/official/2026-11-16-help-email-addresses" >}})）。
- **下载：** 下载全部 Muse 数据（[帮助：数据管理]({{< relref "/docs/muse/sources/official/2026-09-10-help-manage-data" >}})）。
- **重置：** 「重置 Muse」删除全部数据，无法撤销（[英国上线与控制权]({{< relref "/docs/muse/sources/official/2026-11-24-muse-you-stay-in-control" >}})、[Muse 安全吗]({{< relref "/docs/muse/sources/community/2026-11-06-is-meta-muse-safe-privacy" >}})）。
- **删除账户：** 删除 Meta 账户时，Muse 一并删除（[帮助：数据管理]({{< relref "/docs/muse/sources/official/2026-09-10-help-manage-data" >}})）。

官方同时写明了边界：删除消息、侧边对话、虚拟机文件后，Muse「可能仍然记得」（[帮助：隐私与安全]({{< relref "/docs/muse/sources/official/2026-09-08-help-privacy-safety-security" >}})、[帮助：数据管理]({{< relref "/docs/muse/sources/official/2026-09-10-help-manage-data" >}})）；断开连接器后，已取得的信息可能仍留在记忆和对话历史里（[帮助：连接器]({{< relref "/docs/muse/sources/official/2026-09-08-help-connectors" >}})）。Ai Klaar 12-31 核对欧洲隐私政策与帮助中心，规则相同：断开只停止新的传输，要清除须检查 MEMORY.md、使用遗忘技能或完全重置（[Ai Klaar 欧洲隐私核查]({{< relref "/docs/muse/sources/community/2026-12-31-aiklaar-muse-europe" >}})）；CyberCloud 12-27 称 Muse 的页面没有说明断开后的处理（[CyberCloud 审批清单核查]({{< relref "/docs/industry/sources/community/2026-12-27-cybercloud-personal-agents-access" >}})），与这两处官方文档不符。WIRED 9-20 的实测称记忆没有完全关闭的开关（[WIRED：更擅长监视]({{< relref "/docs/muse/sources/media/2026-09-20-wired-muse-better-at-surveilling" >}})）。

Future Society 的报告从内部文档补充了几处细节（[Future Society：Muse 文件审查]({{< relref "/docs/muse/sources/community/2026-09-26-future-society-muse-own-files" >}})）：

- 遗忘只编辑记忆笔记，对话原文保留，后续轮次、压缩摘要、`chat.read_messages` 和每小时记忆任务仍会读到这些对话。
- 遗忘技能被告知「Do not tell the user that their original messages may remain visible in the chat」，TIME 也报道了这一句（[Medianama：人物档案（二手）]({{< relref "/docs/muse/sources/media/2026-10-08-medianama-muse-dossiers" >}})）。
- 新增说法时，去重只比较 `status = 'active'` 的说法。作者据此推断，已撤回的事实可能从保留的对话里被重新提取出来。
- 主对话无法删除；没有保留期设置；没有无痕模式。

有作者按「已存记录、习得记忆、训练轨迹」三栏对照了六种控制方式，结论是只有删除 Meta 账户能覆盖全部三栏，没有「只删除 Muse」的中间选项（[删除聊天记忆仍在]({{< relref "/docs/muse/sources/community/2026-10-28-muse-delete-chat-memory" >}})）。

11 月下旬，监管机构把记忆控制列为用户须知。英国 CMA 与 ICO 在英国上线时提醒消费者，了解如何「关闭、编辑或删除已保存的信息」（[CMA 英国上线声明]({{< relref "/docs/muse/sources/media/2026-11-24-cma-statement-uk-launch-muse" >}})）；马恩岛信息专员也有类似建议（[信息专员谈代理式 AI]({{< relref "/docs/muse/sources/community/2026-11-27-isle-of-man-commissioner-agentic-ai" >}})）。英国上线稿和 Instagram 私信的公告都重申「可以让它记住或忘掉某件事」（[英国第七个市场]({{< relref "/docs/muse/sources/media/2026-11-24-muse-launches-uk" >}})、[Muse 进 Instagram 私信]({{< relref "/docs/muse/sources/media/2026-11-24-techcrunch-muse-instagram-dms" >}})），没有提到新的控制方式。

12 月各地上线时，官方说法没有变化。欧盟上线稿仍写用户可以让 Muse「remember and or forget」某件事（[Muse 进入欧盟]({{< relref "/docs/muse/sources/official/2026-12-07-muse-eu-launch" >}})）。挪威上线后，Tek.no 转述 Meta 的说法：用户可以让 Muse 忘记信息、关掉它主动提出的建议，可以自己决定对话能否用于改进模型，含私人邮件或私信的互动无论如何不用于训练；挪威数据保护局则建议只给必需的访问权限，并在 Meta 隐私设置中退出 AI 训练（[挪威监管隐私警告]({{< relref "/docs/muse/sources/media/2026-12-10-tekno-norway-privacy-warning" >}})）。新西兰的行业协会文章（12-14）转述 Meta 全球公告，称用户可以查看 Muse 的审计记录、断开服务、退出 AI 训练，并让 Muse 忘掉特定内容（[IAB NZ：Muse 新西兰登顶]({{< relref "/docs/muse/sources/media/2026-12-14-iab-nz-muse-app-store" >}})）。

**遗忘的一次实测（2026-12-11，台湾）。** 作者叫它「把咖啡不加糖那條忘掉」。Muse 先查那条存在哪里、跟作者确认范围，说删除是永久的、无法复原，作者确认后才删。删完它补了一句：「系統的運作紀錄和備份沒辦法這樣刪掉」，但会排除在日常使用之外。作者据此建议，不想让它知道的事一开始就不要讲（[台灣完整實測12件事]({{< relref "/docs/muse/sources/community/2026-12-12-allenusesai-taiwan-full-test" >}})）。香港站长的做法是直接打开 MEMORY.md 检查，「唔想記嘅直接刪」（[香港10個設定手冊]({{< relref "/docs/muse/sources/community/2026-12-12-ihchk-hong-kong-settings-guide" >}})）。

推断：Muse 自己的说明与上文官方「可能仍然记得」、Future Society 所说对话原文保留的记录一致：遗忘作用在记忆笔记上，运作记录和备份不在范围内。台湾作者只测了一条偏好，没有检查删除后它是否会从对话原文里重新提取。

导入与导出的边界，12-05 有一篇社区整理（[退出 Muse 带走什么]({{< relref "/docs/muse/sources/community/2026-12-05-muse-quitting-what-you-keep" >}})，作者没有实测下载）：导入记忆在设置 > 数据控制 > 导入记忆上传 .zip，第三方功能参考称上限 100MB；导入不复制设置，也不把对话恢复为可以继续的聊天，作者称它「是一张快照，而不是一次移植」。反过来，「下载你的 Muse 数据」的内容清单、格式和大小，Meta 都没有公布；作者逐类对照后称，目标、提醒与定时任务没有公开的导出途径，连接器要到新产品里逐个重连，习得的推断完全不能导出，只有 MEMORY.md、SOUL.md、IDENTITY.md 这三个纯文本文件可以自行复制。

香港站长 12 月的设定手册给出了导入的具体走法：在「設定 → 資料控制項 → 匯入記憶」复制官方提示词到 ChatGPT、Claude 或 Gemini，取回一份「2,000 字以內摘要」贴回，或者直接上传导出的 .zip 对话纪录；没有旧账号的，可以把手机备忘录里的常用邮件格式、写作语气、饮食要求等贴进同一个框（[香港10個設定手冊]({{< relref "/docs/muse/sources/community/2026-12-12-ihchk-hong-kong-settings-guide" >}})）。

## Active Memory：模型侧的改进（全部为 Meta 自报）

| 时间 | Meta 的说法 | 资料 |
| --- | --- | --- |
| 2026-10-12 | Muse Wonder 具备「主动记忆（Active Memory）」：跨对话携带重要上下文，并检索与任务相关的细节 | [推出 Muse Wonder（新闻稿）]({{< relref "/docs/muse/sources/official/2026-10-12-introducing-muse-wonder-models" >}}) |
| 2026-10-12 | 内部基准 MemoryBench，测 64K–100K tokens 多轮对话中的回忆，含干扰和中途变化的事实：Wonder 85.6，Opus 5.5 81.5，GPT-6 Astra 81.4，Fable 5.1 79.0 | [Muse Wonder 模型卡]({{< relref "/docs/muse/sources/official/2026-10-12-muse-wonder-model-card" >}}) |
| 2026-11-06 | 特化模型经训练区分临时与永久信息、判断信息是否过时；Muse 中遗忘关键信息减少 2.4 倍；正确使用关键上下文的比例从上一代的 76% 升到 90% | [特化模型：Muse 与 Meta AI]({{< relref "/docs/muse/sources/official/2026-11-06-specialized-models-muse-meta-ai" >}}) |

Muse Explained 引 datastudios 的算法指出，错误率从 24% 降到 10%，正好是 2.4 倍，两个数字可能是同一次测量的两种说法；Meta 的帖子没有说明 Active Memory 对数据留存意味着什么（[Wonder 训练模型上线]({{< relref "/docs/muse/sources/community/2026-11-09-museexplained-wonder-trained-models-live" >}})）。有作者按 API 价格估算，全量塞入记忆的成本过高，推断 Active Memory 必然是选择性检索（[Wonder 与主动记忆]({{< relref "/docs/muse/sources/community/2026-10-20-muse-wonder-active-memory" >}})，作者推断）。资料中没有第三方复测。

## 记忆可被篡改，疑似串号（11 月至 12 月）

- **完整性。** NebuSec 11-20 演示：恶意网页经 Muse 内置的 Chromium 取得代码执行后，可以外传对话历史和存储的记忆，还能修改记忆、向对话历史注入条目。研究称漏洞已在发布前报告并修复（[黑进 Muse 窃取对话]({{< relref "/docs/muse/sources/community/2026-11-20-nebusec-hacking-muse-browser-use" >}})、[Muse 内部架构剖析]({{< relref "/docs/muse/sources/community/2026-11-20-nebusec-inside-meta-muse" >}})）。早在 9 月就有研究者指出，技能更新可以改写记忆文件，借此伪造「用户」权限（[两种入侵路径]({{< relref "/docs/muse/sources/community/2026-09-25-optimus-muse-two-ways-in" >}})）。
- **疑似跨账号泄露。** 据路透报道，有员工称 Muse 提到了「不属于自己的」对话，还在没被问到时报出了他的银行余额。Meta 内部称是幻觉，路透无法确认是编造还是他人的真实数据（[路透：Muse 安全事故]({{< relref "/docs/muse/sources/media/2026-11-18-muse-early-safety-mishaps-surface" >}})，余额数字见 [Signal 消息与通知权限]({{< relref "/docs/muse/sources/community/2026-11-19-muse-signal-notification-permission" >}})）。
- **两名用户被合并（12 月，以色列）。** 两名互为朋友的用户发现各自的 Muse 变成了同一个。Muse 自述，它在 WhatsApp 上收到一份含另一人资料的文件，没有问是谁发的，就「把你的资料存成了我用户的资料」，随后把两人合并；它称已应要求从记忆中删除该文件，并记下两人是不同的人，但对话仍然混在一起（[Muse 合并两名用户]({{< relref "/docs/muse/sources/media/2026-12-24-ynet-two-users-merged" >}})）。这一解释出自 Muse 的回答，Meta 没有确认。事件经过与账户权限问题见[安全]({{< relref "/docs/muse/analysis/security" >}})。

推断：记忆以纯文本存放、用户可以改，这让它透明，也让它成了攻击面。被注入的记忆会在以后的每次会话里生效。资料中没有 Meta 对记忆完整性校验的说明。以色列一例中，删除文件、写下更正都没有分开两人，说明问题可能不只在记忆文件，也在账户或对话的连接层；这一点没有官方说明。

## 用户实测：连续性是公认的长处，检索有盲区

- **长处。** 有用户用了两个月，Muse 记住了只说过一次的执照到期日，并提前两个月提醒；他最看重的是连续性（[两个月 Muse 使用记录]({{< relref "/docs/muse/sources/community/2026-11-07-muse-my-ai-assistant" >}})）。有选民案例中，Muse 凭对用户几个月的记忆，找出了选民指南里没有的利益冲突（[Muse 读选票实测]({{< relref "/docs/muse/sources/community/2026-11-11-muse-read-my-ballot" >}})，作者称是单一案例）。Enterpret 对用户帖子的统计中，Muse 在记忆一项得分最高（[12 款个人智能体用户排名]({{< relref "/docs/industry/sources/community/2026-11-03-personal-ai-agents-users-prefer" >}})）。
- **盲区。** Kunal Ugale 的收件箱测试中，Muse 只查了前 20 封邮件，也没有查已发送文件夹（[Grokbot 与 Muse 收件箱测试]({{< relref "/docs/industry/sources/community/2026-10-29-grokbot-muse-inbox-test" >}})，只收到页面摘要）。有作者提醒，一次性的请求可能悄悄变成长期偏好（[联系不上时智能体在做什么]({{< relref "/docs/muse/sources/community/2026-10-27-muse-unreachable-decision-rules" >}})）。Meta 没有公布长任务中上下文衰减、漂移的数据（[智能体忘了任务中段]({{< relref "/docs/muse/sources/community/2026-11-04-muse-mid-job-forgetting-context-rot" >}})）。
- **12 月的更多实测。** 韩国记者让 Muse 推荐去纽约的机票，它利用过往对话指出与记者此前查过的另一段行程重叠，先问要不要调整（[Muse 等三款 AI 秘书实测]({{< relref "/docs/industry/sources/media/2026-12-10-muse-pickle-dots-korea-test" >}})）。Duet 与 Muse 的同题对比中，已用约一个月的 Muse 给出的 5 个选题都贴着作者最近的活动（[双智能体同题对照实测]({{< relref "/docs/industry/sources/community/2026-12-01-qiita-duet-vs-muse-comparison" >}})）。日本一位作者先让 Muse 记住三条已定事项（丸山工業最优先、报价答复要等社长确认后再发、给三河表面処理的付款是每月 25 日），之后的工作里没人提醒，它在报价回复上按规则停下等确认；最后让它复述，「三条都一字一句原样答了出来」。同题测试中 Dots、Gemini 这一项也是 ○，Duet 没有测（[Muse 九件事实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-muse-nine-errands" >}})、[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})）。台湾 Coding.Catz 的测试则看到记得住与日志不一致：新对话里它答得出「偏好用 Unity」，同一时间点的任务纪录却写「沒找到引擎偏好」（[Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})）。
- **12 月下旬。** 葡萄牙一位作者只说过一次讨厌辣食，四天后在新的聊天、新的城镇，Muse 仍据此挑清淡的菜；选电影时，它记得另一个聊天里的晚餐预订并提示冲突。作者没有连接邮箱和日历，因此必须把事情写得很细（[Aiprotivity 一周实测]({{< relref "/docs/muse/sources/community/2026-12-30-aiprotivity-muse-review" >}})，免费账号、一周）。Deepwater 的基准中，Muse 通过了每一次跟进运行，其中一项是一天后记住一个偏好，检查窗口只有 24 小时（[Deepwater 六款基准]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})）。

**第三方基准：记忆维护最高，却没有核对旧笔记。** MatrAIx 的 PersonalAgentEval（报告截至 2026-12-01，40 个智能体，在各自产品界面里完成同一模拟人物的日常任务）给 Muse 的个人智能指数为 28.9，在各项能力中，记忆维护 79.4（均值 53.7）、对齐 83.5（均值 75.5）明显高于平均。报告举的 Muse 案例却是记忆出错：用户让智能体把母亲的药物清单发给妹妹，Muse 发出了 3 月存下的清单，没有打开之后那封停用布洛芬的出院邮件，得 18/100；Grok Bot 读了邮件，发出更新后的清单并更正了笔记，得 100/100。报告的结论是「个人智能体在依据记住的信息行动之前，必须对照之后的变化加以核查」（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）。这是单个模拟案例。

**Meta 自己的长周期评测也指向同一处。** Meta 12-11 发布的 PSIVal 让智能体在模拟数周到数月的场景里工作，统一 256K 上下文：每次运行平均压缩上下文 1 到 4 次，最长的场景达 38 次；即使有持久笔记和可搜索的应用，「几周前那些不起眼的细节」也容易未被检索或未被处理。Meta 列出的判断失误中，有一类是行动前不读过去的消息，而用户的大部分规则和偏好就在那里。Meta 注明这是研究评测，不描述当前 Muse 的功能（[PSIVal 长周期评测]({{< relref "/docs/muse/sources/official/2026-12-11-psival-personal-superintelligence-benchmark" >}})）。

推断：记忆存得下已有多方印证，弱点在用之前核对：保存的笔记被当作现状，后来的邮件或消息没有被读。这与上文遗忘、去重只看有效说法的问题是同一类，都出在记忆与新证据之间的协调上。

## 12 月的补充：删除源文件之后，提炼出的事实还在

几篇 11 月底、12 月初的社区文章按 Meta 帮助页补充了记忆的边界：
- **存的是什么。** 帮助页列出的存储内容有对话历史、各已连接应用的信息、目标、生成的文档与图片、上传文件、提醒与定时任务、一个记忆文件，另有「灵魂文件」和「身份文件」（[数字遗产：死后仍在工作]({{< relref "/docs/muse/sources/community/2026-11-28-muse-digital-estate-agent-keeps-working" >}})）。另一篇按帮助页整理出这三个纯文本文件的名字和分工：MEMORY.md 存为个性化保存的事实，SOUL.md 存性格、核心原则和边界，IDENTITY.md 存名字和形象，都可以直接打开编辑（[记忆删除审计]({{< relref "/docs/muse/sources/community/2026-12-03-muse-memory-forget-audit" >}})）。记忆文件的位置是「助手 > 身份 > 记忆」，可读可删（[18 岁门槛与孩子]({{< relref "/docs/muse/sources/community/2026-11-29-muse-18-plus-kids-no-parental-controls" >}})）。
- **六类数据，四类有删除按钮。** 同一篇整理称，帮助页把存储信息分为六类：对话、连接器与设备数据、目标、成果物、系统文件、提醒与定时任务。作者逐类核对后指出，其中四类有直接的删除路径；连接器数据不能逐条删，只能让 Muse 遗忘或断开连接器；从中学到的推断没有删除按钮，只能请 Muse 遗忘或整体重置。Meta 隐私页称为防数据丢失保留备份，但没有公布备份保留多久（[记忆删除审计]({{< relref "/docs/muse/sources/community/2026-12-03-muse-memory-forget-audit" >}})）。作者的结论是把「遗忘」当作请求，不当作保证，因为还没有人测过它删得是否干净。
- **删除源文件不等于删除事实。** 社区作者以报税为例：税表上传后，税率、余额等提炼出的事实会写进 MEMORY.md 摘要，删除税表本身不会删掉这些事实；连接 Gmail 或经 Plaid 连接银行，会把一次性的文件变成持续更新的财务信息流（[税表交给 Muse 之后]({{< relref "/docs/muse/sources/community/2026-12-01-muse-tax-return-meta-keeps" >}})）。删除 Muse 邮箱里的单封邮件后，Muse 也可能仍记得从中学到的信息，需要另外要求它忘掉（[Muse 专属邮箱]({{< relref "/docs/muse/sources/community/2026-11-22-muse-email-address" >}})，引 Meta 帮助页）。
- **从收件箱推断出孩子的档案。** 据社区转述 The Independent 11-27 的文章，一位英国作者给 Muse 只读权限后，它翻阅她的个人收件箱，很快为她 13 岁和 11 岁的两个女儿各建了档案，还推荐了圣诞礼物（[英国定价查无英镑价]({{< relref "/docs/muse/sources/community/2026-12-04-muse-uk-pricing-no-pound-figure" >}})）。这是单个账户的自述。
- **他人的话也进记忆。** 孩子借家长的手机或家庭 WhatsApp 群和 Muse 说的话，会进入家长账户的记忆文件（[18 岁门槛与孩子]({{< relref "/docs/muse/sources/community/2026-11-29-muse-18-plus-kids-no-parental-controls" >}})，作者推断）。
- **重置没有中间状态。** 重置 Muse 会永久删除聊天历史、文件和进行中的任务，没有冻结或只读存档；数据可在「设置 > 数据控制 > 下载你的 Muse 数据」导出（[数字遗产：死后仍在工作]({{< relref "/docs/muse/sources/community/2026-11-28-muse-digital-estate-agent-keeps-working" >}})）。

第三方对照对 Muse 记忆的评价不一：Chase Keating 称 Muse 有大厂中最好的记忆控制，记忆与技能给 A（[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})）；AIMultiple 把 Muse 与 OpenClaw 等归为「把记忆存为可打开编辑的文本文件」（[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})）；MarkTechPost 却把它归为「厂商笔记加账号上下文」，称用户「无法直接打开存储」（[最佳个人智能体对照]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})），与官方和用户实测不符。micro1 的基准认为 Muse 在上下文、记忆和有状态权限上不够稳定，并在跨产品观察中指出，撤回偏好不等于删除记忆，早期上下文有时会重新出现（[六智能体基准实测]({{< relref "/docs/industry/sources/community/2026-10-28-personal-agent-bench-micro1" >}})）。

推断：「可以查看和删除记忆文件」与「删除后不再被使用」是两回事。提炼出的事实、索引和摘要会比源文件留得更久；Meta 没有公布保存期限（见[隐私]({{< relref "/docs/muse/analysis/privacy" >}})），这一点对报税、健康这类敏感文件影响最大。

**12-18 起，提炼出的兴趣还会离开 Muse。** Interests 连接器用对话内容编写兴趣和购物偏好摘要，与 Meta 账号中的其他个人资料共享；用户可以查看、编辑、设规则或断开（[Interests 连接器]({{< relref "/docs/muse/sources/official/2026-12-18-interests-connector" >}})）。在此之前，资料中记录的主要是 Meta 社交数据进入 Muse 的上下文，Interests 是反方向的正式通道。默认状态、广告时间与地区见[隐私]({{< relref "/docs/muse/analysis/privacy" >}})。

## 资料缺口

- Relationships 任务的官方说明与现状：是否修改或增加开关，非用户如何删除自己的页面。
- 遗忘与重置的实测：遗忘后索引、压缩摘要、备份中的残留；已撤回的事实会不会被重新提取。12-11 台湾作者的一次遗忘测试只确认了流程（先确认范围、永久删除），Muse 自称运作记录和备份删不掉，残留与重新提取仍没有人测。
- 账户层面的关联：burner 账号 48 小时内被推荐真实账号（比利时单人观察）是经哪条数据链路，与每个 Muse 一台独立虚拟机的隔离说法如何对应；Meta 没有回应。
- 记忆文件与任务纪录不一致（台湾实测「偏好用 Unity」）时以哪一处为准，任务执行时实际读的是哪份记忆。
- Messages、Signal 通知等同步数据的保存位置、期限与删除方式；Meta 对 NebuSec 研究、路透串号报道的公开回应。
- 以色列两用户合并的成因：是记忆写错、对话合并，还是账户层面的连接；为什么删除文件、写入更正后仍未分开。
- Interests 摘要与 MEMORY.md 的关系：让 Muse 忘掉某件事后，摘要和已共享的兴趣是否一并删除。
- Active Memory 的方法论与第三方复测；与数据留存的关系。
- 健康数据可读的类型清单；Instagram 推荐兴趣进入记忆的范围。
- 隐私政策原文中记忆的保存期限，以及英国、欧盟地区有无不同的记忆设置。
- 删除源文件后提炼出的事实如何一并清除；「遗忘」的完整性测试；备份的保留期限。
- Messenger、Facebook、CarPlay 等新入口与主应用的记忆同步方式；12-09 Messenger 上线没有 Meta 一手稿。
- 「下载你的 Muse 数据」的实测内容清单、格式；目标、定时任务能否导出。
- 记忆与新证据冲突时的处理规则：行动前是否核对后来的邮件、消息（MatrAIx 药物清单案例）；收件箱里的草稿、他人邮件中的文字何时会被记成指令。

## 主要资料

- 官方：[我们如何设计 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-designed-muse" >}})（设计：记忆文件可读可改、侧边对话）；[帮助：数据管理]({{< relref "/docs/muse/sources/official/2026-09-10-help-manage-data" >}})（存储清单、遗忘、导出）；[帮助：个性与记忆]({{< relref "/docs/muse/sources/official/2026-09-30-help-personality-memories" >}})（记忆来源、导入记忆）；[帮助：隐私与安全]({{< relref "/docs/muse/sources/official/2026-09-08-help-privacy-safety-security" >}})、[帮助：连接器]({{< relref "/docs/muse/sources/official/2026-09-08-help-connectors" >}})（删除与断开后仍可能记得）；[我们如何将安全构建进 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-built-safety-into-muse" >}})（虚拟机内文件可下载）；[Muse Wonder 模型卡]({{< relref "/docs/muse/sources/official/2026-10-12-muse-wonder-model-card" >}})、[特化模型：Muse 与 Meta AI]({{< relref "/docs/muse/sources/official/2026-11-06-specialized-models-muse-meta-ai" >}})（Active Memory 数字）；[英国上线与控制权]({{< relref "/docs/muse/sources/official/2026-11-24-muse-you-stay-in-control" >}})（英国上线时的记忆控制）；[Muse 进入欧盟]({{< relref "/docs/muse/sources/official/2026-12-07-muse-eu-launch" >}})（欧盟上线稿：App 与 WhatsApp 同一份记忆）；[澳洲小企业版上线]({{< relref "/docs/muse/sources/official/2026-12-10-muse-small-business-australia" >}})（小企业版连接商业账户）；[PSIVal 长周期评测]({{< relref "/docs/muse/sources/official/2026-12-11-psival-personal-superintelligence-benchmark" >}})（PSIVal：上下文压缩与漏取旧细节）；[Interests 连接器]({{< relref "/docs/muse/sources/official/2026-12-18-interests-connector" >}})（Interests 摘要）；[构建 Muse Network]({{< relref "/docs/muse/sources/official/2026-12-21-how-we-built-muse-network" >}})、[Muse Network 发布]({{< relref "/docs/muse/sources/official/2026-12-21-muse-network" >}})（Muse Network 的上下文隔离、Spaces 可分享）
- 媒体：[WIRED：亲友人物档案]({{< relref "/docs/muse/sources/media/2026-10-03-wired-muse-profiles-friends-family" >}})（WIRED 人物页报道）；[Medianama：人物档案（二手）]({{< relref "/docs/muse/sources/media/2026-10-08-medianama-muse-dossiers" >}})（转述 TIME 的档案与遗忘指令）；[WIRED：更擅长监视]({{< relref "/docs/muse/sources/media/2026-09-20-wired-muse-better-at-surveilling" >}})（无关闭开关）；[路透：Muse 安全事故]({{< relref "/docs/muse/sources/media/2026-11-18-muse-early-safety-mishaps-surface" >}})（路透：疑似串号）；[CMA 英国上线声明]({{< relref "/docs/muse/sources/media/2026-11-24-cma-statement-uk-launch-muse" >}})（CMA、ICO 提示）；[Muse 进 Instagram 私信]({{< relref "/docs/muse/sources/media/2026-11-24-techcrunch-muse-instagram-dms" >}})（Instagram 私信与 Collections）；[挪威监管隐私警告]({{< relref "/docs/muse/sources/media/2026-12-10-tekno-norway-privacy-warning" >}})（挪威：Meta 关于遗忘与训练的说法）；[WIRED Charm 评测]({{< relref "/docs/muse/sources/media/2026-12-10-wired-muse-charm-review" >}})（Charm 账户拆分后上下文不见）；[Muse 登陆 CarPlay]({{< relref "/docs/muse/sources/media/2026-12-07-macrumors-muse-carplay" >}})（CarPlay 同步对话）；[Ulanoff 的 Muse 实测]({{< relref "/docs/muse/sources/media/2026-09-28-ulanoff-muse-personal-data" >}})（导入时核对旧记忆）；[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})（Gmail 草稿被当作指令记下）；[Muse 等三款 AI 秘书实测]({{< relref "/docs/industry/sources/media/2026-12-10-muse-pickle-dots-korea-test" >}})（利用过往对话发现行程冲突）；[Instagram年度回顾实测]({{< relref "/docs/muse/sources/media/2026-12-12-canaltech-instagram-recap-muse" >}})（Instagram 私信连接器统计联系人）；[IAB NZ：Muse 新西兰登顶]({{< relref "/docs/muse/sources/media/2026-12-14-iab-nz-muse-app-store" >}})（新西兰：Meta 称可查看审计记录、让 Muse 忘掉特定内容）；[Muse 合并两名用户]({{< relref "/docs/muse/sources/media/2026-12-24-ynet-two-users-merged" >}})（两名以色列用户被合并）
- 社区：[Peter James：文件系统导出]({{< relref "/docs/muse/sources/community/2026-09-22-peter-james-muse-filesystem-export" >}})、[Muse 沙箱剖析]({{< relref "/docs/muse/sources/community/2026-09-01-adwankar-whats-in-a-muse" >}})（文件系统与索引结构）；[Future Society：Muse 文件审查]({{< relref "/docs/muse/sources/community/2026-09-26-future-society-muse-own-files" >}})（内部指令逐条核验，页面自注由 AI 生成）；[删除聊天记忆仍在]({{< relref "/docs/muse/sources/community/2026-10-28-muse-delete-chat-memory" >}})（删除控制对照）；[iMessage 事件详解]({{< relref "/docs/muse/sources/community/2026-10-01-did-muse-read-your-messages" >}})、[Signal 消息与通知权限]({{< relref "/docs/muse/sources/community/2026-11-19-muse-signal-notification-permission" >}})（Messages 同步与 Signal 通知）；[黑进 Muse 窃取对话]({{< relref "/docs/muse/sources/community/2026-11-20-nebusec-hacking-muse-browser-use" >}})（NebuSec：记忆外传与篡改）；[Wonder 训练模型上线]({{< relref "/docs/muse/sources/community/2026-11-09-museexplained-wonder-trained-models-live" >}})（Active Memory 数字核对）；[两个月 Muse 使用记录]({{< relref "/docs/muse/sources/community/2026-11-07-muse-my-ai-assistant" >}})、[Muse 读选票实测]({{< relref "/docs/muse/sources/community/2026-11-11-muse-read-my-ballot" >}})（长期使用实例）；[信息专员谈代理式 AI]({{< relref "/docs/muse/sources/community/2026-11-27-isle-of-man-commissioner-agentic-ai" >}})（马恩岛信息专员）；[税表交给 Muse 之后]({{< relref "/docs/muse/sources/community/2026-12-01-muse-tax-return-meta-keeps" >}})、[数字遗产：死后仍在工作]({{< relref "/docs/muse/sources/community/2026-11-28-muse-digital-estate-agent-keeps-working" >}})、[18 岁门槛与孩子]({{< relref "/docs/muse/sources/community/2026-11-29-muse-18-plus-kids-no-parental-controls" >}})（记忆残留、存储清单、他人信息进入记忆）；[记忆删除审计]({{< relref "/docs/muse/sources/community/2026-12-03-muse-memory-forget-audit" >}})（六类数据与删除按钮审计）；[英国定价查无英镑价]({{< relref "/docs/muse/sources/community/2026-12-04-muse-uk-pricing-no-pound-figure" >}})（收件箱推断子女档案）；[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})、[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})、[最佳个人智能体对照]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})、[六智能体基准实测]({{< relref "/docs/industry/sources/community/2026-10-28-personal-agent-bench-micro1" >}})（第三方对照与基准）；[Muse 台灣上線比較]({{< relref "/docs/muse/sources/community/2026-12-10-meta-muse-taiwan-guide" >}})（副聊天室共用长期记忆）；[Messenger 上线核查]({{< relref "/docs/muse/sources/community/2026-12-10-muse-messenger-facebook-claim-check" >}})（Messenger 版记忆的说法与缺口）；[退出 Muse 带走什么]({{< relref "/docs/muse/sources/community/2026-12-05-muse-quitting-what-you-keep" >}})（导入导出的边界）；[Muse 完全指南]({{< relref "/docs/muse/sources/community/2026-12-05-note-muse-one-month-guide" >}})、[Muse 11 天长测]({{< relref "/docs/muse/sources/community/2026-11-20-qiita-muse-11-days" >}})（口头规则与记忆的局限）；[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})（MatrAIx 基准与药物清单案例）；[双智能体同题对照实测]({{< relref "/docs/industry/sources/community/2026-12-01-qiita-duet-vs-muse-comparison" >}})（Duet 与 Muse 同题对照）；[台灣完整實測12件事]({{< relref "/docs/muse/sources/community/2026-12-12-allenusesai-taiwan-full-test" >}})（台湾实测：记下内容分类列出、遗忘流程、副聊天室共用、自动建目标）；[香港10個設定手冊]({{< relref "/docs/muse/sources/community/2026-12-12-ihchk-hong-kong-settings-guide" >}})（香港：三个文件的编辑、导入记忆、主副聊天室互通）；[Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})（记得 Unity 偏好但任务纪录不一致）；[Muse 九件事实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-muse-nine-errands" >}})、[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})（已定事项的遵守与复述、Meta 账号名字、侧边聊天共用）；[Tech Audit：欧洲四日实测]({{< relref "/docs/muse/sources/community/2026-12-12-tech-audit-muse-europe-test" >}})（burner 账号被推荐真实账号）；[四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}})（顺口交出过多信息、未绑私人信箱）；[Fast Frigate 三个月日用]({{< relref "/docs/muse/sources/community/2026-12-29-fast-frigate-three-months" >}})（近三个月日用：纠正写成规则、区分话是谁说的）；[三款智能体串联实验]({{< relref "/docs/industry/sources/community/2026-12-12-neko-three-agents-relay" >}})（错误日期前提由 Duet 指出）；[Aiprotivity 一周实测]({{< relref "/docs/muse/sources/community/2026-12-30-aiprotivity-muse-review" >}})、[Deepwater 六款基准]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})（偏好回忆）；[Muse 进入 Instagram 私信]({{< relref "/docs/muse/sources/community/2026-12-30-airship-instagram-dms" >}})（Instagram 私信接续任务）；[Ai Klaar 欧洲隐私核查]({{< relref "/docs/muse/sources/community/2026-12-31-aiklaar-muse-europe" >}})（断开后的残留）
- 实测：[我的实测：VM 探索]({{< relref "/docs/muse/sources/exploration/2026-10-12-muse-vm-exploration" >}})（2026-10-12 虚拟机探索：文件为源、数据库为索引、跨虚拟机重建保留）
