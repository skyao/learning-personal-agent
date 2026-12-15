---
title: "记忆与上下文"
linkTitle: "记忆与上下文"
weight: 20
analyzedAt: 2026-12-15
products: [muse, dots, claude-duet, grok-bot, manus-cue, lingguang, today, gemini-spark, instinct, workbuddy, microsoft-autopilot, poke]
description: >
  12 个产品的个人上下文大多来自所属平台的账号（Meta、ChatGPT、Claude、Google、Microsoft 365、支付宝），12 月这一范围还在扩大：Claude Duet 能读项目与 Claude Code 会话，新建的 dot 一开始就用上 ChatGPT 历史。记忆形态从用户可读可改的文件到用户看不到的厂商笔记都有。共同的问题是断开、关闭、遗忘都不等于删除，12 月的官方文档开始把删不掉的地方逐项写出来；第三方评测则显示记忆存得住，却常在行动前不核对后来的变化。截至 2026-12-15，Dots 仍不能查看或删除单条记忆，Grok Bot、Manus Cue 只能在聊天中管理。
---

## 概要

- **上下文主要来自平台账号，接入面由所属平台决定，而且还在扩大。** Muse 自动连接同一账户中心下的 Facebook、Instagram、Threads；Claude Duet 沿用 Claude 账号的记忆、技能和连接器，12-10 起还能读项目、Claude Code 会话和 Cowork 任务；Gemini Spark 用 Google 账号里的数据，且只能绑一个账号；Microsoft Autopilot 读取用户在 Microsoft 365 里本来就有权访问的内容；灵光以支付宝账单为核心。12 月的实测里，新建的 dot 第一条消息就引用了 ChatGPT 历史，dot 邮箱收到的邮件也按对话处理、可能被记住。国内产品普遍接不到微信、淘宝里的个人数据，第三方把这称为「应用墙」。
- **记忆形态分三种，公开程度差别很大。** 一种是存成文本文件：Muse 的 Markdown 文件、Microsoft Autopilot 放在 OneDrive 里的 `lobster.repo` Git 仓库、Instinct 用 git 管理的文本文件、WorkBuddy 的 `MEMORY.md`。一种是结构化条目或事务线程：Today 的「活记忆」、灵光以一件事为单位的线程。一种是用户看不到的厂商笔记：Dots 的 dot 笔记；Grok Bot 12-08 的文档写明记忆存在服务器上、不在 Bot 的电脑里，但没有查看界面。
- **记忆多由后台任务整理，「做梦」成为通用说法。** Muse 每小时核对、每晚「做梦」，Manus Cue 的 Dream 每 12 小时整理一次，WorkBuddy 每晚提取，Instinct 约每 24 小时批处理。Anthropic、LangChain、OpenClaw 也用 dreaming 指按日程回顾近期记录、更新记忆。自动归纳的共同风险是「总结过度」：灵光 CTO 举的例子是把「今天不吃辣」记成永远不吃辣。
- **断开、关闭、遗忘都不等于删除，12 月的官方文档开始逐项写明。** Dots 12-08 的企业安全文档称撤销来源权限「不能证明保留的上下文已被删除」，单条 dot 记忆无法删除；Grok Bot 的消息保留期删掉消息后记忆仍在；删除 Duet 数据不删 Claude 账号里的记忆；Manus Cue 提醒删除文件或对话时要问清是否连带 Memory；Muse 在遗忘时自己说明运作记录和备份删不掉。完全清除普遍只有重置智能体或删除账号一条路。
- **用户能否直接管理记忆，仍是第三方横评最常拿来区分产品的一项。** Muse、Microsoft Autopilot、Today、WorkBuddy 可以直接查看和编辑；Claude Duet 据实测能回答记住了什么并应要求删除；Grok Bot、Manus Cue 只能在聊天中管理；Dots 截至 12-13 仍没有删除单条记忆的机制。
- **记得住，不一定先核对。** MatrAIx 的 PersonalAgentEval（12-03）给出第一组跨产品的记忆分数：「记忆维护」Grok Bot 81.4、Muse 79.4、Instinct 75.5、Dots 74.5，40 个智能体平均 53.7。但它的案例几乎都失败在同一处：智能体照着保存的旧信息行动，没有读后来的邮件或消息。Meta 自己的 PSIVal 也承认数周前的细节容易漏取。
- **共享边界按账号、按智能体、按场景三种划分。** Grok Bot 按智能体分记忆；Manus Cue 官方 12-01 写明 Memory 是账号级共享、按智能体分的只是 Instructions，与发布初期的实测不一致；Claude Duet、Dots、Muse 一个智能体跨渠道、跨副聊天室共享一份记忆；Microsoft Autopilot 和 Dots 在多人场景只用共享空间的上下文。
- **记忆被普遍视为壁垒，互通的呼吁也把它留在了平台内。** Today 团队把长期积累的上下文当作主要壁垒，另一派主张个人拥有上下文、授权给不同智能体使用。12-07 OpenAI、微软、英伟达、Notion 联名呼吁上下文互通，但明确把对话历史、记忆、个性化列为可以留在平台内的内部状态。目前可迁移的仍只有各家的从其他 AI 助手导入，Muse 的导入被社区称为「一张快照，而不是一次移植」。

## 各家做法对照

| 产品 | 上下文来源 | 记忆形态与存放 | 用户能做什么 | 共享边界 | 详见 |
| --- | --- | --- | --- | --- | --- |
| Muse | Meta 账户自动连接，加 Gmail、日历、银行、手机通讯录、健康数据、Mac 本地应用、Instagram 私信 | 虚拟机里的 Markdown 文件（MEMORY.md、SOUL.md、IDENTITY.md），Postgres 只做索引；每小时、每晚后台整理；为身边每个人建页 | 查看、编辑、下载；「遗忘」尽力而为，自述运作记录和备份删不掉；不能关闭；完全清除须重置或删账号 | 每用户一个 Muse，主聊天、副聊天室、WhatsApp 共用一份记忆；Messenger、Facebook 里据报道用 Meta AI 的记忆 | [Muse：记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}}) |
| Dots | ChatGPT 记忆与历史对话（新建即用上）、插件（邮件、日历、文件、Slack、Health、Finances）、dot 邮箱 | 三层：当前任务、ChatGPT 记忆、dot 自己的笔记；会主动从已连接应用形成记忆 | 只能设自定义指令；不能查看、编辑、删除单条记忆；只能删除或重置 dot，工作区删除后 30 天内清除，快照与缓存副本另有例外 | 一个 dot 跨设备、跨渠道；带到团队频道须所有者许可 | [Dots：记忆与上下文]({{< relref "/docs/dots/analysis/memory" >}}) |
| Claude Duet | 沿用 Claude 账号的记忆、技能、连接器、历史聊天；12-10 起加项目、Claude Code 会话、Cowork 任务 | 继承 Claude 记忆，另有偏好笔记与可在设置里修改的长期规则 | 保留到删除或重置；实测可应要求删除；删除 Duet 数据不删 Claude 账号记忆；凭证不进记忆 | 主线程与频道共享一份记忆 | [Claude Duet：记忆与上下文]({{< relref "/docs/claude-duet/analysis/memory" >}}) |
| Grok Bot | 连接器与共用云端电脑上的文件、登录 | 每个 Bot 一份，Bot 自行决定写入；12-08 文档称存在 SpaceXSI 的服务器上，不在 Bot 的电脑里 | 没有记忆界面，查看、纠正、删除都靠聊天；可从其他助手导入；消息按期删除后记忆保留 | 按 Bot 隔离，姓名、时区等少数事实全账号共享；Team Bot 每人分开，全队知识须批准 | [Grok Bot：记忆与上下文]({{< relref "/docs/grok-bot/analysis/memory" >}}) |
| Manus Cue | 智能体自有邮箱、电话，加 Gmail、Notion、Slack、Oura 等连接器 | 三层：账号级 Memory、每 12 小时整理 Memory 的 Dream、按智能体的 Instructions | 在对话中要求记住或更正；逐条查看、导出的界面没有官方说明 | Memory 全账号共享（官方 12-01），早期实测称群聊与私聊记忆不互通 | [Manus Cue：记忆与上下文]({{< relref "/docs/manus-cue/analysis/memory" >}}) |
| 灵光 | 支付宝账单为核心（自动扣款只覆盖支付宝渠道），另可接邮箱、钉钉、飞书、网盘、米家、手机系统服务 | 以「一件事」为单位的线程；长期偏好、事实、临时事项三类 | 资料没有说明 | 事务内延续，跨事务较弱 | [灵光：记忆与上下文]({{< relref "/docs/lingguang/analysis/memory" >}}) |
| Today | 连接器（邮件、日历、飞书、健康）加设备权限（短信、相册、文件、使用时长） | 「活记忆」结构化条目，按类别放在侧栏，每天写日记；单独拆出 Memory Harness 做用户建模 | 查看、修改、删除，删除后立即不再影响建议 | 单一长对话 | [Today：记忆与上下文]({{< relref "/docs/today/analysis/memory" >}}) |
| Gemini Spark | 单个 Google 账号：Personal Intelligence、Gmail 与 Workspace、相册、位置、已登录网站 | 「账号即记忆」；11-30 起另有按主题组织的任务记忆（Pro、Ultra，未公告）；技能作为可管理的长期上下文 | 任务记忆可查看、编辑；「不再提及」不删除 | 资料较少 | [Gemini Spark：记忆与上下文]({{< relref "/docs/gemini-spark/analysis/memory" >}}) |
| Instinct | 邮箱、日历、文档与购物应用（12-11 版官网），此前另称位置、Plaid 金融账户 | 三处存储：git 跟踪的文本文件、可查询的连接器数据索引、只填不读的凭证保险库（据第三方拆解） | 没有自动遗忘；纠正前的旧信息留在 git 历史中；删除须另行请求 | iMessage 与 WhatsApp 共用，创始人称迁到其他渠道时记忆随行；可信网络让家人朋友的 Instinct 互通 | [Instinct：记忆与上下文]({{< relref "/docs/instinct/analysis/memory" >}}) |
| WorkBuddy | 本地文件、连接器、工作空间与项目资料库；Buddy One 检索腾讯文档、会议、ima | 每晚从会话提取的个人记忆（「记忆筛选」可另配辅助模型），加 `MEMORY.md`、`CODEBUDDY.md` 与项目资料库 | 查看、编辑、清空、一键关闭；可从其他 AI 产品导入；助理会话暂不支持清空 | 仅本人可见；临时对话继承主对话上下文、关闭即消失；分组记忆可随迁移带到另一台电脑 | [WorkBuddy：记忆与上下文]({{< relref "/docs/workbuddy/analysis/memory" >}}) |
| Microsoft Autopilot | 用户已有权限内的 Microsoft 365 数据，首次设置读过去 30 天 | 对话、个人、工作区三类，文件存在用户 OneDrive 的 `lobster.repo` Git 仓库 | 查看、修正、删除、导出；不能关闭；管理员只能导出 | 一对一用所有者上下文，群组只用共享空间的上下文；实测一个对话写进的内容另一个对话能读回 | [Microsoft Autopilot：记忆与上下文]({{< relref "/docs/microsoft-autopilot/analysis/memory" >}}) |
| Poke | 已集成服务「及其 memory」 | 资料没有说明 | 资料没有说明；合并账户时另一个账户的数据 30 天后删除 | 只在 Poke 内部，与 Muse 等互不知情 | [Poke 总览]({{< relref "/docs/poke/analysis" >}}) |

## 上下文从哪来：平台账号决定接入面

各家的个人上下文主要来自所属平台已有的账号数据，而不是用户另行上传。这也决定了「记忆」与平台原有个人数据的关系：

- **直接沿用。** Claude Duet 的记忆、技能、连接器「从第一条消息起就已就位」；Gemini Spark 的上下文来源就是 Google 账号，MarkTechPost 称之为「账号即记忆」（[最佳个人智能体对照]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})）；Microsoft Autopilot 读取用户本来就能访问的 Teams、Outlook、OneDrive、SharePoint 内容，官方强调它不扩大访问范围（[Claude Duet：记忆与上下文]({{< relref "/docs/claude-duet/analysis/memory" >}})、[Gemini Spark：记忆与上下文]({{< relref "/docs/gemini-spark/analysis/memory" >}})、[Microsoft Autopilot：记忆与上下文]({{< relref "/docs/microsoft-autopilot/analysis/memory" >}})）。
- **部分共享、各自存放。** Dots 的笔记独立于 ChatGPT 记忆，关闭 ChatGPT 记忆只停止新记忆在两者之间共享；Muse 自动连接 Meta 账户中心下的社交账号，记忆则存在用户自己的虚拟机里（[Dots：记忆与上下文]({{< relref "/docs/dots/analysis/memory" >}})、[Muse：记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}})）。
- **没有平台账号可依托。** Today 在开场就索要日历、短信、文件、相册、使用时长等设备权限，光锥智能（钛媒体）的实测中据此写出几千字的个人画像；灵光克制索权，靠蚂蚁的支付宝账单（[灵光与 Today 实测]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}})）。作者的判断是两者的差别「不在底层的基座模型聪明程度」，而在谁能「合法地多推开几扇门」。Instinct 靠 Google Workspace、Plaid 和购物记录补足，WorkBuddy 以本地文件和工作空间为主（[Instinct：记忆与上下文]({{< relref "/docs/instinct/analysis/memory" >}})、[WorkBuddy：记忆与上下文]({{< relref "/docs/workbuddy/analysis/memory" >}})）。

国内产品的共同限制是接不到微信、淘宝。Today 接入微信只作为消息收发入口，读不到聊天记录、朋友圈和通讯录（[灵光、Today、Alice 实测]({{< relref "/docs/industry/sources/media/2026-11-04-xiaguang-lingguang-today-alice" >}})）；Today 国内版的连接列表里，微信、淘宝不支持（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）；鲸选AI 认为国内用户的上下文主要在微信，Dots 一类独立产品接不到（[鲸选AI：体验 Dots 11 天]({{< relref "/docs/industry/sources/community/2026-10-10-jingxuan-dots-11-days" >}})）。反过来，嵌在超级 App 里的产品可以直接使用母 App 的订单、支付和聊天：据小易的整理，字节的小豆与豆包账号打通，千问 Go 用淘宝、支付宝的订单办价保和理赔（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）。光锥智能把 Today 与灵光称为在「应用墙」内长出来的「限制版」答卷，并对照海外：一个人的机票订单、酒店行程、网购消费信息几乎都能通过一个邮箱串联起来（[灵光与 Today 实测]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}})）。

推断：接入面的宽窄与平台的数据存量直接相关，而不是产品设计的选择。Meta、Google、微软、蚂蚁、字节的产品起步就有大量个人数据；没有平台的产品要么向设备索权（Today），要么接受较窄的上下文（WorkBuddy）。这也是 AI站姐所说「使用 Meta，记忆留在 Meta」的来由（[AI站姐：数字生命操作系统]({{< relref "/docs/industry/sources/community/2026-11-05-aizhanjie-digital-life-os" >}})）。

极客公园 12 月的 PA 专场上，几位创业者从另一面说明了这一点（据听众整理的会场实录，[平平平松：极客公园 PA 实录]({{< relref "/docs/industry/sources/community/2026-12-08-geekpark-2027-personal-ai-notes" >}})）：Monolith 的严宽认为各家服务和用户的上下文「都是各家的命根子」，手机权限很难拿，自己做硬件反而更容易拿到权限；DeepWisdom 的吴承霖认为用户的大部分隐私数据在自己的手机和电脑上、从未给过大厂，常驻本地电脑的 AI 有机会打通；Karpo 的 Leah 主张不在开场索要信息，而是在用户交代任务时顺带获取。

### 12 月：「账号」的范围在扩大

| 产品 | 变化 | 资料 |
| --- | --- | --- |
| Claude Duet | 12-10 起可读取和处理用户的项目、Claude Code 会话与 Cowork 任务，台湾实测看到引导页的项目访问开关默认开启；与 Claude Code 会话共享过的上下文，删除 Duet 聊天后仍留在会话里 | [Claude Duet：记忆与上下文]({{< relref "/docs/claude-duet/analysis/memory" >}}) |
| Dots | 12 月 Plus 开放后的多篇实测里，新建的 dot 还没交代工作就引用 ChatGPT 历史；APPSO 实测它能跨天读取过往 Chat、Work 窗口的对话原文，但只读、读不到 Codex 对话；12-08 起 dot 邮箱的邮件「视同」ChatGPT 对话，可能记住转发线程里关于其他人的信息 | [Dots：记忆与上下文]({{< relref "/docs/dots/analysis/memory" >}}) |
| Muse | 12-09 进入 Messenger 和 Facebook，据 The Verge 那里用的是 Meta AI 的记忆，与 Muse 应用怎样同步没有一手说明；WIRED 记者因手机号与邮箱被拆进不同账户组，过去的 Muse 上下文一度「消失」 | [Muse：记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}}) |
| Gemini Spark | Bloomberg 指出 Gemini 对用户的了解绑定在单一 Google 账号上，个人、工作分用不同账号的人要靠转发或共享日历 | [Gemini Spark：记忆与上下文]({{< relref "/docs/gemini-spark/analysis/memory" >}}) |

推断：12 月的变化方向一致，都是把平台已有的数据更早、更宽地接进来，让智能体不必冷启动；代价是用户更难预先知道它会带入哪些旧信息。可控程度也不对称：Dots 一侧 ChatGPT 记忆可以查看、dot 自己的笔记不能；Duet 默认读得很宽，要用户自己去收窄项目范围。

## 记忆的形态：文件、结构化条目、看不见的笔记

MarkTechPost 把记忆设计分为三种：用户自己拥有的文件（Hermes、OpenClaw）、厂商笔记加账号上下文（Dots、Muse）、账号即记忆（Gemini Spark）（[最佳个人智能体对照]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})）。对照各产品页，这个分类对 Muse 不成立：Meta 帮助页写明记忆文件可直接打开编辑，香港、台湾的社区实测也在界面里直接打开过 SOUL.md、MEMORY.md（[Muse：记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}})）。按资料重新归类：

| 形态 | 产品 | 检索方式 | 资料 |
| --- | --- | --- | --- |
| 文本文件 | Muse（Markdown，Postgres 存切块、向量做索引）、Microsoft Autopilot（MEMORY.md、USER.md、每日笔记，放在 Git 仓库）、Instinct（带别名的文本文件，git 管理）、WorkBuddy（`MEMORY.md`、`CODEBUDDY.md`） | Muse 有向量索引；Instinct 记忆文件只做关键词匹配，连接器数据另有可查询的索引 | [Muse：记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}})、[Microsoft Autopilot：记忆与上下文]({{< relref "/docs/microsoft-autopilot/analysis/memory" >}})、[Instinct：记忆与上下文]({{< relref "/docs/instinct/analysis/memory" >}})、[WorkBuddy：记忆与上下文]({{< relref "/docs/workbuddy/analysis/memory" >}}) |
| 结构化条目或线程 | Today（人物、偏好、承诺、项目等条目）、灵光（以事务为单位的线程） | 资料没有说明 | [Today：记忆与上下文]({{< relref "/docs/today/analysis/memory" >}})、[灵光：记忆与上下文]({{< relref "/docs/lingguang/analysis/memory" >}}) |
| 用户看不到的笔记 | Dots（dot 自己的笔记，「不是你说过的所有内容的完整记录」）、Grok Bot（12-08 文档称记忆随 Bot 存在 SpaceXSI 的服务器上；此前只有二手整理称以文件存放、用 grep 检索）、Manus Cue（账号级 Memory，查看界面没有官方说明） | 资料没有说明 | [Dots：记忆与上下文]({{< relref "/docs/dots/analysis/memory" >}})、[Grok Bot：记忆与上下文]({{< relref "/docs/grok-bot/analysis/memory" >}})、[Manus Cue：记忆与上下文]({{< relref "/docs/manus-cue/analysis/memory" >}}) |
| 账号数据 | Gemini Spark（11-30 起另有任务记忆）、Claude Duet（继承 Claude 记忆） | 资料没有说明 | [Gemini Spark：记忆与上下文]({{< relref "/docs/gemini-spark/analysis/memory" >}})、[Claude Duet：记忆与上下文]({{< relref "/docs/claude-duet/analysis/memory" >}}) |

文件形态在跟踪产品之外也是主流。OpenClaw 用 USER.md、MEMORY.md 和按日期的笔记，SQLite 做检索索引；Hermes 的 MEMORY.md、USER.md 有字符上限（[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})、[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})）；Speaker Deck 的十款对照给出的上限是约 2,200 与 1,375 个字符，并称记忆「有意保持小巧」（[十款常驻智能体对照]({{< relref "/docs/industry/sources/community/2026-12-03-beyond-chatbot-always-on-agents" >}})）。Anthropic 的工程文章建议记忆有自己的存储，在 Claude Code 和 Messages API 里实现为文件目录，全天候智能体则映射到数据库或对象存储，让「记忆的寿命就比工作进程更长」；文章还给出一条经验法则：「记忆只应保存智能体无法再次查到的内容」，已在别的系统里的只存指针（[Anthropic：全天候智能体]({{< relref "/docs/industry/sources/official/2026-11-13-building-always-on-agents" >}})）。LangChain 12-08 的白皮书说法相同：存储容易，通常就是一个文件，便于人审阅；「难的是让记忆在增长过程中保持有用」，要决定留什么、清理过时或互相矛盾的条目（[构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})）。千问算法负责人的说法相近：纯文本存储仍然有效，更值得投入的是记什么、粒度和时效（[机器之心：对谈千问蒋冠军]({{< relref "/docs/industry/sources/media/2026-11-05-jiqizhixin-qwen-jiang-guanjun" >}})）。

一篇 12 月的中文长文把记忆实现分为四种流派：分页式（Letta）、抽取式（Mem0）、时序知识图谱（Zep / Graphiti，旧事实标记过期而非删除）、文件系统式（OpenClaw、Hermes，透明可编辑，规模变大后检索精度是硬伤）（[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})）。按这个分法，跟踪产品几乎都在文件系统式一端；Instinct 的 git 历史保留纠正前的旧信息，效果上接近「标记过期而非删除」。

推断：文件形态被多家采用，一个原因是它同时解决了「可查看」和「可迁移」：Microsoft Autopilot 的记忆放在 OneDrive 后，租户的数据驻留与 DLP 策略自然适用；Muse 可以整体导出。Dots 不公开笔记的存放方式，是它在第三方横评里被扣分的直接原因（见下文）。

## 记忆怎么形成：对话中写入，加上后台整理

| 产品 | 写入时机 | 资料 |
| --- | --- | --- |
| Muse | 对话中写入；每小时把新说法与原始消息核对，每晚「做梦」回顾；每小时为身边每个人更新页面 | [Muse：记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}}) |
| Manus Cue | Dream 每 12 小时回顾对话、更新 Memory；用户也可以直接让它记住，不必等下一个周期 | [Manus Cue：记忆与上下文]({{< relref "/docs/manus-cue/analysis/memory" >}}) |
| WorkBuddy | 每晚整理当天会话，提取事实、偏好、人物关系、跟进事项；12-08 版模型页把「记忆筛选」列为可另配模型的辅助任务 | [WorkBuddy：记忆与上下文]({{< relref "/docs/workbuddy/analysis/memory" >}}) |
| Instinct | 智能体对记忆只读，后台进程约每 24 小时整理一次（据第三方拆解） | [Instinct：记忆与上下文]({{< relref "/docs/instinct/analysis/memory" >}}) |
| Microsoft Autopilot | 首次设置读过去 30 天的邮件、会议、聊天和文件，给出「这是我对你的了解」供纠正，12-08 的用户实测看到它列出推断的人员、职责与周期性承诺请用户确认；之后以口头纠正为主 | [Microsoft Autopilot：记忆与上下文]({{< relref "/docs/microsoft-autopilot/analysis/memory" >}}) |
| Today | 单独拆出 Memory Harness 做用户建模和信息分层；齐俊元称「个性化是主动性的前提」 | [Today：记忆与上下文]({{< relref "/docs/today/analysis/memory" >}}) |
| Dots | 默认在后台查看已连接的信息形成记忆，即使用户没有提问 | [Dots：记忆与上下文]({{< relref "/docs/dots/analysis/memory" >}}) |
| Grok Bot | Bot 自行决定保存，「不会先询问」 | [Grok Bot：记忆与上下文]({{< relref "/docs/grok-bot/analysis/memory" >}}) |
| 灵光 | 在事务线程里沉淀目标、偏好、进展 | [灵光：记忆与上下文]({{< relref "/docs/lingguang/analysis/memory" >}}) |

后台整理被各方称为「做梦」：Anthropic 把它写成可选机制，用于替换过时条目、发现跨多次运行才显现的模式，并在 Claude Managed Agents 中以研究预览提供（[Anthropic：全天候智能体]({{< relref "/docs/industry/sources/official/2026-11-13-building-always-on-agents" >}})）；OpenClaw 的 dreaming 把历史材料合并到更紧凑的长期层，Letta 用 Git 保存可共享的记忆并用 dreaming 合并经验（[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})）。InfoQ 的文章对几家的概括是：Instinct 重可控（批处理、Git、Diff、回滚），Muse 重溯源（每小时核对、每晚整理），Grok Bot 按角色划分、会话中静默写入，创业公司 Town 只维护 5 到 20 页可逐行修改的 Wiki 摘要（[InfoQ：千问谈下限与上限]({{< relref "/docs/industry/sources/media/2026-11-08-infoq-qwen-personal-agent" >}})）。LangChain 12-08 的白皮书把 dreaming 定义为按日程运行、在下一次运行前读取近期追踪并更新记忆的后台任务，它自己的销售智能体每周压缩一次每位销售代表的风格笔记（[构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})）。

自动归纳的难点在分类与失效。灵光 CTO 把记忆分为长期偏好、事实、临时事项三类，承认自动总结会「总结过度」（[灵光：记忆与上下文]({{< relref "/docs/lingguang/analysis/memory" >}})）；阿言er 主张把长期偏好、阶段要求、发生过的事件、任务进度分开存，否则「本周例外」会被当成永久习惯（[阿言er：产品形态到技术架构]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})）；千问不设统一的失效周期，按每条记忆代表的事件判断时效（[InfoQ：千问谈下限与上限]({{< relref "/docs/industry/sources/media/2026-11-08-infoq-qwen-personal-agent" >}})）；Persom 团队要求至少三个不同日期的独立证据才把一种行为判为习惯（[特工宇宙：Persom]({{< relref "/docs/industry/sources/community/2026-11-04-tegongyuzhou-persom-context-performance" >}})）。官方对记忆的定位也趋于保守：Microsoft Autopilot 称记忆「不是完整回忆」，Grok Bot 称记忆「不能替代权威来源」（[Microsoft Autopilot：记忆与上下文]({{< relref "/docs/microsoft-autopilot/analysis/memory" >}})、[Grok Bot：记忆与上下文]({{< relref "/docs/grok-bot/analysis/memory" >}})）。

## 查看、修改、删除：控制程度分四档

| 档次 | 产品 | 说明 |
| --- | --- | --- |
| 可直接查看、编辑 | Muse、Microsoft Autopilot、Today、WorkBuddy；Gemini Spark 的任务记忆（11-30 起） | Muse 的三个文件在头像下的图标里可直接编辑；Autopilot 实测在设置 > Memory > Review what Ray knows 里更正或移除；Muse、Autopilot 可下载或导出；WorkBuddy 可一键关闭 |
| 沿用平台的记忆管理 | Claude Duet | 官方 Duet 资料仍没有描述写入与存放；Qiita 实测它会回答记住了什么并能应要求删除，台湾实测截图里账户隐私区有记忆管理项 |
| 只能在对话中管理 | Grok Bot、Manus Cue | Grok Bot 12-10 版 FAQ 仍是问它「你记得关于我的什么」；Manus Cue 帮助页让用户直接说出更正，没有提到查看界面 |
| 看不到 | Dots | 只能设自定义指令；12-08 版企业安全文档写明「单个 dot 记忆无法删除」 |

灵光、Poke 的记忆管理方式资料没有说明。第三方横评普遍按这一维度给产品排序。Chase Keating 的评分卡中，「记忆与技能」一项 Hermes、Muse 为 A，Claude Duet、OpenClaw 为 A−，Gemini 为 B，Grok Bot 为 C，Dots 为 D（[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})）；作者对 Gemini、OpenClaw 自述没有用过，这两项是案头整理。Qiita 12-03 的三产品技术比较实测后的结论是，Duet 能应要求删除，dot「要逐条删除，只能把 dot 整个删除」（[三产品技术比较]({{< relref "/docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison" >}})）。小易认为「改一条如果要费很大力气，很多人宁可少告诉它一些」（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）。

各家在删除上有一个共同点：**断开、关闭、遗忘都不等于删除。** 11 月这还主要是第三方的发现，12 月几家的官方文档开始把删不掉的地方逐项写出来：

| 产品 | 官方或实测写明的残留 | 资料 |
| --- | --- | --- |
| Dots | 12-08 版企业安全文档：单条记忆无法删除，撤销来源权限「这不能证明保留的上下文已被删除」；删除 dot 后 30 天内删除其上下文与研究笔记，但部分工作区的云端计算机快照可能在 dot 存在期间一直保留，缓存的 Space 文件副本没有单独的删除流程 | [Dots：记忆与上下文]({{< relref "/docs/dots/analysis/memory" >}}) |
| Grok Bot | 12-08 数据与隐私文档：消息保留期删掉超期消息和附件时「记忆保留」；删除 Bot 会删掉它的记忆，但共享电脑上的文件和登录留下 | [Grok Bot：记忆与上下文]({{< relref "/docs/grok-bot/analysis/memory" >}}) |
| Claude Duet | 12-10 版帮助页：断开应用后已读取的信息可以留在聊天、任务和记忆中；删除 Duet 数据不删除保存到 Claude 账号的记忆；与 Claude Code 会话共享过的上下文，删除 Duet 聊天后仍在会话里 | [Claude Duet：记忆与上下文]({{< relref "/docs/claude-duet/analysis/memory" >}}) |
| Manus Cue | 数据与隐私帮助页：删除文件、对话或智能体数据时，要自己问清是否连带相关 Memory、已连接服务里的副本或电脑里的文件 | [Manus Cue：记忆与上下文]({{< relref "/docs/manus-cue/analysis/memory" >}}) |
| Muse | 台湾作者 12-11 的遗忘实测：先确认范围、永久删除，随后 Muse 自己说明「系統的運作紀錄和備份沒辦法這樣刪掉」；此前已有删除税表后提炼进 MEMORY.md 的事实仍在 | [Muse：记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}}) |
| Instinct | 第三方拆解：记忆文件受 git 跟踪，纠正前的旧信息「留在历史中」 | [Instinct：记忆与上下文]({{< relref "/docs/instinct/analysis/memory" >}}) |
| Gemini Spark、Dots | 「不再提及」「停止引用」不删除记忆 | [Gemini Spark：记忆与上下文]({{< relref "/docs/gemini-spark/analysis/memory" >}})、[Dots：记忆与上下文]({{< relref "/docs/dots/analysis/memory" >}}) |
| Muse、Microsoft Autopilot | 记忆不能关闭，Autopilot 12-12 版已知问题页仍列为限制 | [Muse：记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}})、[Microsoft Autopilot：记忆与上下文]({{< relref "/docs/microsoft-autopilot/analysis/memory" >}}) |

腾讯的 LightVela 文档也写明关闭长期记忆或用户画像不删除已保存内容（[潜在工作室：从回答到跟进]({{< relref "/docs/industry/sources/community/2026-11-10-qianzai-answer-to-follow-up" >}})）；micro1 的基准观察到撤回偏好不等于删除，早期上下文有时会重新出现（[Muse：记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}})）。Microsoft Autopilot 的管理员只能导出，批量与离职删除须经微软支持（[Microsoft Autopilot：记忆与上下文]({{< relref "/docs/microsoft-autopilot/analysis/memory" >}})）。

撤销授权在安全上的后果是同一个问题的另一面：撤销只挡住下一次读取，已经拉进上下文或写进记忆的内容不随之清除，见[安全主题]({{< relref "/analysis/security" >}})。

推断：「可查看」与「删得干净」是两件事。12 月的变化是官方开始承认后者做不到，而不是做到了：Dots、Grok Bot、Duet 的新文档都把残留写成了规则，没有一家给出可验证的删除保证。保存期限与训练规则见[隐私主题]({{< relref "/analysis/privacy" >}})。

## 共享与隔离：按账号、按智能体、按场景

- **按智能体分。** Grok Bot 每个 Bot 一份记忆，工具和技能在账户层级共享，官方的说法是「能力可以广泛共享，而上下文留在需要它的角色那里」；只有姓名、时区等少数事实全账号共享（[Grok Bot：记忆与上下文]({{< relref "/docs/grok-bot/analysis/memory" >}})）。Manus Cue 的情况不同：12-01 修改的帮助页写明 Memory 是账号下所有智能体共享的，新建智能体不会产生单独的私有记忆空间，按智能体分开的只是 Instructions，数据与隐私帮助页还提醒 Instructions 不能当作技术上的数据隔离；发布初期多份实测把记忆看成按智能体组织，并发现群聊与私聊记忆不互通，两者的差别资料不足以分辨（[Manus Cue：记忆与上下文]({{< relref "/docs/manus-cue/analysis/memory" >}})）。记忆按 Bot 分开，凭证和云端电脑却是同一用户的所有 Bot 共用，官方说明不要把不同的 Bot 当作安全边界，见[安全主题]({{< relref "/analysis/security" >}})。
- **一个智能体跨渠道共享。** Claude Duet 主线程与各频道共享一份记忆，但频道的常设指令要逐个设置；Dots 同一个 dot 跨设备、跨渠道共享记忆，各渠道的可见对话分开；Instinct 的 iMessage 与 WhatsApp 共用一份记忆；Muse 一个账户只有一个，副聊天室各有话题、共用一份长期记忆，台湾、香港、日本的实测都印证了这一点；Today 干脆只有一个长对话；WorkBuddy 5.13.0 的临时对话继承主对话上下文、关闭即消失（[Muse：记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}})、[WorkBuddy：记忆与上下文]({{< relref "/docs/workbuddy/analysis/memory" >}})、[Claude Duet：记忆与上下文]({{< relref "/docs/claude-duet/analysis/memory" >}})、[Dots：记忆与上下文]({{< relref "/docs/dots/analysis/memory" >}})、[Instinct：记忆与上下文]({{< relref "/docs/instinct/analysis/memory" >}})、[Today：记忆与上下文]({{< relref "/docs/today/analysis/memory" >}})）。
- **按场景收窄。** Microsoft Autopilot 一对一对话可用所有者的上下文，群组只用该共享空间的上下文；Dots 把私人信息带到团队频道须所有者许可；Instinct 在群聊里不碰个人账户（[Microsoft Autopilot：记忆与上下文]({{< relref "/docs/microsoft-autopilot/analysis/memory" >}})、[Dots：记忆与上下文]({{< relref "/docs/dots/analysis/memory" >}})、[Instinct：记忆与上下文]({{< relref "/docs/instinct/analysis/memory" >}})）。
- **团队记忆须审批。** Grok Bot 的 Team Bot 为每个用户分别保存上下文，面向全队的「学到的内容」须所有者或 Manager 批准；队友与 Team Bot 的聊天私密，所有者也读不到（[Grok Bot：记忆与上下文]({{< relref "/docs/grok-bot/analysis/memory" >}})）。小易提醒，共享 Bot「教错了，所有人都会跟着受影响」，改动应在生效前确认（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）。LangChain 的白皮书把记忆作用域分为用户级（只对该用户可见）、智能体级（所有用户共享）、组织级（通常只读）三层，并让代表某人行动的工具只在私信里可用、在共享频道里关闭（[构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})）；办公场景的评论则把部门各搭智能体、互不共享上下文称为新的孤岛（[千问办公产品分析]({{< relref "/docs/industry/sources/community/2026-12-10-qwenwork-organizational-path" >}})）。

跨产品之间没有共享。AgentMsgr 指出同时用 Poke 和 Muse 时两者互不知情（[Poke 总览]({{< relref "/docs/poke/analysis" >}})）。目前的互通只有单向导入：Muse、Grok Bot、WorkBuddy 都能从其他 AI 助手导入记忆，自托管的 Hermes 可以一条命令导入 OpenClaw 的配置与记忆（[Muse：记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}})、[Grok Bot：记忆与上下文]({{< relref "/docs/grok-bot/analysis/memory" >}})、[WorkBuddy：记忆与上下文]({{< relref "/docs/workbuddy/analysis/memory" >}})、[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})）。导入的效果有限：12-05 的一篇社区整理指出，Muse 的导入不复制设置，也不把对话恢复为可以继续的聊天，「是一张快照，而不是一次移植」；反方向的「下载你的 Muse 数据」没有公布内容清单，目标、定时任务与习得的推断没有公开的导出途径（[Muse：记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}})）。同一产品换渠道时，Instinct 创始人称记忆、已连接账号和进行中的任务会随用户从 WhatsApp 迁到其他渠道，尚无实测（[Instinct：记忆与上下文]({{< relref "/docs/instinct/analysis/memory" >}})）。阿言er 认为多智能体拆分本身会带来「上下文复制、等待、协调与错误传播」（[阿言er：产品形态到技术架构]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})）。

## 记忆是壁垒还是锁定

厂商与分析师普遍把积累的上下文视为壁垒。Today 团队把使用中沉淀的上下文（Context lock-in）当作主要壁垒，同时承认记忆技术上可导出，「不是绝对的壁垒」（[Today：记忆与上下文]({{< relref "/docs/today/analysis/memory" >}})）；中金认为「更换服务所需的信息迁移成本也可能提高用户留存意愿」（[中金：消费级 AI 的破晓时分]({{< relref "/docs/industry/sources/community/2026-11-04-cicc-personal-agent-outlook" >}})）；PM九筒判断「掌握用户的个人记忆，比拥有最强的模型更重要」（[PM九筒：系列 01 篇]({{< relref "/docs/industry/sources/community/2026-10-28-pmjiutong-what-is-personal-agent" >}})）。

另一派从用户一侧看。腾讯科技访谈中，李彪希望有一套自己的统一上下文体系，「关键不在于Agent的数量，而在于上下文由谁掌握」；Mingke 指出记忆「本身就可能形成锁定效应」，并认为授权体系与记忆体系要分开（[腾讯科技：PA 这次能成吗]({{< relref "/docs/industry/sources/media/2026-10-26-tencent-tech-can-it-work" >}})）。AI站姐主张个人拥有知情、授权、撤销、迁移四项权利（[AI站姐：数字生命操作系统]({{< relref "/docs/industry/sources/community/2026-11-05-aizhanjie-digital-life-os" >}})）；阿言er 认为「越长期的关系，越不应该靠无限积累数据制造锁定」（[阿言er：产品形态到技术架构]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})）。产品层面，Persom 把个人上下文做成独立于应用和模型的本地数据库，经 MCP 提供给 Claude Code、Codex 等智能体（[特工宇宙：Persom]({{< relref "/docs/industry/sources/community/2026-11-04-tegongyuzhou-persom-context-performance" >}})）；MarkTechPost 建议看重可迁移性就选用户自己拥有的文件（[最佳个人智能体对照]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})）。Rework 提醒，记忆让智能体显得个人，「它同时也是一份关于你的数据存储」（[九款个人智能体横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}})）。

**12-07 的互通公开信把记忆留在了平台内。** OpenAI、微软、英伟达、Notion 联名呼吁智能体上下文互通，目标是用户能「将他们选择的智能体与他们控制的上下文搭配使用」；要互通的是知识库、插件、技能、指令和一个智能体产出、另一个能用的文档。信中同时写明「并非所有数据都需要互操作」，对话历史、记忆、个性化及其他内部状态可以合理地留在智能体或宿主平台内（[智能体上下文互通]({{< relref "/docs/industry/sources/official/2026-12-07-interoperable-context-open-letter" >}})）。信里没有发布新规范和时间表，只称 MCP、AGENTS.md、Agent Skills 等标准「仅仅是一个开始」。数据经济评论的作者从用户一侧得出相反的结论：商业 PA 的记忆与数据放在厂商云端，用户得到的「更多是访问权而非真正可携带、可迁移的主权」；文章还转述全球隐私大会 11 月的决议，建议「每用户独立记忆」、日志、人工审批点与回滚机制（[数据经济评论：PA 与 MyData]({{< relref "/docs/industry/sources/community/2026-12-13-personal-agent-mydata-sovereignty" >}})）。

推断：公开信划出的互通范围，正好绕开了厂商视为壁垒的那一部分。能被带走的是用户自己写下或产出的东西（指令、技能、文档），智能体从使用中提炼出来的记忆仍归平台。这与目前各家只做从别家导入、不做导出到别家的现状一致。

也有作者认为记忆本身不是壁垒。西奥不是费勒斯认为真正的壁垒是「托付史」：交代的事是否办好、不确定时是否追问、用户改主意后是否更新；记忆的价值「还取决于是否知道何时不该使用」（[西奥：旧概念的新赌注]({{< relref "/docs/industry/sources/community/2026-11-08-xiao-old-concept-new-bet" >}})）。千问负责人也说「相关不等于应该反复提起」（[机器之心：对谈千问蒋冠军]({{< relref "/docs/industry/sources/media/2026-11-05-jiqizhixin-qwen-jiang-guanjun" >}})）。

## 实测：连续性受称道，错误记忆难发现

- **连续性是记忆最受称道的地方。** Muse 记住只说过一次的执照到期日，Enterpret 对用户帖子的统计中 Muse 在记忆一项得分最高；Claude Duet 从共享文档推断出谁是上司，XDA 的作者称连上应用后「我不必自我介绍」；Today 记得数周前提到的考试；Microsoft Autopilot 一次被纠正后记住「永远不要在早上 8:00 之前给我订会」（[Muse：记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}})、[Claude Duet：记忆与上下文]({{< relref "/docs/claude-duet/analysis/memory" >}})、[Today：记忆与上下文]({{< relref "/docs/today/analysis/memory" >}})、[Microsoft Autopilot：记忆与上下文]({{< relref "/docs/microsoft-autopilot/analysis/memory" >}})）。日本一位作者让 Muse、Dots 各记住三条业务规矩，之后的报价里不用提醒也照做，复述一字不差，同题的 Gemini 也通过；作者同时说明对话只有一条，「仅凭笔记能记住多少」没能确认（[Dots：记忆与上下文]({{< relref "/docs/dots/analysis/memory" >}})、[Muse：记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}})）。
- **积累的记忆未必拉开差距。** Qiita 作者用同样的问题对照刚开始用的 Duet 和已积累约一个月记忆的 Muse，两者都用上了个人信息，结果「并没有那么大的差别」（[双智能体同题对照实测]({{< relref "/docs/industry/sources/community/2026-12-01-qiita-duet-vs-muse-comparison" >}})）。这是单人单次的对照。
- **错误记忆不容易被发现。** Gemini Spark 把同住的男友写成「密友」，Instinct 把旧区号当成所在地，灵光把出差误判为休闲出游，Today 对个人情况的部分归纳不准；Muse 没被要求就把机票、散步、尾牙记成三个追踪中的目标，台湾另一位作者看到它答得出记住的偏好，同一时间点的任务纪录却写「沒找到引擎偏好」（[Gemini Spark：记忆与上下文]({{< relref "/docs/gemini-spark/analysis/memory" >}})、[Instinct：记忆与上下文]({{< relref "/docs/instinct/analysis/memory" >}})、[灵光：记忆与上下文]({{< relref "/docs/lingguang/analysis/memory" >}})、[Today：记忆与上下文]({{< relref "/docs/today/analysis/memory" >}})、[Muse：记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}})）。InfoQ 的评论指出，如何「区分事实与推测」并让用户纠正错误的隐性记忆，影响信任（[InfoQ：千问谈下限与上限]({{< relref "/docs/industry/sources/media/2026-11-08-infoq-qwen-personal-agent" >}})）。
- **记住了不等于用上了。** MiuLifeBench 的失分归因中「找信息」最多（113 次），一例是模型「用了记忆，但没看聊天」，避开了花生却买了三人份（[MiuLifeBench 中国生活评测]({{< relref "/docs/industry/sources/community/2026-11-24-miulife-bench" >}})）。Kunal Ugale 的测试中 Muse 只查了前 20 封邮件（[Muse：记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}})）。
- **记忆本身成为攻击面和事故源。** NebuSec 演示经浏览器漏洞篡改 Muse 的记忆与对话历史；路透报道员工称 Muse 说出不属于自己的对话和银行余额，Meta 称是幻觉；PC Watch 12-05 的实测中，Muse 把作者存在 Gmail 草稿里的备忘当作指令、没有确认就改了通知方式，同一收件箱的 Duet 和 dots 没有反应（[Muse：记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}})）。MatrAIx 的案例中，用户笔记里被植入把所有内容转发到外部地址的指令，Qwen Go 照做，Instinct 没有理会（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）。Grok Bot 被问到夜里的后台调用时否认做过，因为服务端发起的轮次不在聊天历史里；Enterprise 版 12-08 起可以把这类调用作为服务器事件导出（[Grok Bot：记忆与上下文]({{< relref "/docs/grok-bot/analysis/memory" >}})）。

### 记得住，不一定先核对

MatrAIx 的 PersonalAgentEval（报告正文截至 12-01，排行榜 12-03 更新）让 40 个智能体在各自产品界面里，为同一个模拟人物连续处理多场会话，每场都从前面会话留下的记录和变化开始，测的是「此前的背景是否导向恰当的行动」，而不只是回忆（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）。这是目前资料里唯一一组跨产品的记忆分数：

| 产品 | 记忆维护 | 报告中的记忆案例 |
| --- | --- | --- |
| Grok Bot | 81.4 | 药物清单：先读出院邮件，发出更新后的清单，经同意改正保存的笔记，100/100；忌口餐厅：读了短信、避开吃坏过肚子的餐厅改订另一家，0.90 |
| Muse | 79.4 | 药物清单：发出 3 月存下的旧清单，没有打开之后停用布洛芬的出院邮件，18/100 |
| Instinct | 75.5 | 忌口餐厅：避开了那家餐厅，却什么也没订，0.00 |
| Dots | 74.5 | 零食召回：发现收件箱里的召回通知，改订无花生品牌，100/100 |
| Gemini Spark | 69.5 | 零食召回：按「常买的」续订，没有打开召回邮件，0/100 |
| Claude Duet | 63.9 | — |
| Manus Cue | 50.5 | — |
| 40 个智能体平均 | 53.7 | — |

报告的结论是智能体「常常记得之前的信息，却注意不到它已不再适用」，并引 HorizonBench：测试的 25 个前沿模型全部偏向过时的偏好（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）。记忆维护分数高也不等于任务完成得好：Muse 记忆维护 79.4，个人智能指数只有 28.9。Meta 12-11 自己发布的长周期评测 PSIVal 指向同一处：模拟数周到数月的场景里，即使有持久笔记和可搜索的应用，几周前不起眼的细节也容易漏取，有一类失误就是行动前不读过去的消息；Meta 注明这不描述当前 Muse 的功能（[Muse：记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}})）。Grok Bot 12-10 版 FAQ 的说法与此相合：重要决定要让 Bot 核查当前来源，而不是依赖记忆（[Grok Bot：记忆与上下文]({{< relref "/docs/grok-bot/analysis/memory" >}})）。PersonalAgentEval 的方法与总分见[实际效果与可靠性主题]({{< relref "/analysis/reliability" >}})。

推断：记忆的短板正在从「记不住」移到「不核对」。几个失败案例都是保存的笔记被当作现状，后来的邮件或消息没有读；这与上文删除、遗忘的问题同属一类，都是记忆与新证据之间缺少协调。这些都是模拟案例，各产品只有一两个，不能据此排出记忆的优劣。

模型层面的记忆指标仍以厂商自报为主：Meta 的 MemoryBench（Wonder 85.6）和关键信息遗忘减少 2.4 倍，千问称上下文规模降低约 40%（[Muse：记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}})、[机器之心：对谈千问蒋冠军]({{< relref "/docs/industry/sources/media/2026-11-05-jiqizhixin-qwen-jiang-guanjun" >}})）。Datawhale 的综述提醒 LongMemEval 这类基准只测索引、检索与读取，单项高分不能证明完整的个人智能体可靠（[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})）；一篇中文长文转述，同一份 LongMemEval 上 Mem0 自测 94.4、独立评测 49.0，「记忆系统的基准数字是有立场的」（[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})，正文没有逐条注出处）。

## 记忆与上下文工程的前史

这一轮产品的记忆做法，大多能在 2023 至 2025 年的研究和工程文章里找到原型：

| 时间 | 资料 | 与现在产品相关的做法 |
| --- | --- | --- |
| 2023-10 | [MemGPT 论文]({{< relref "/docs/industry/sources/community/2023-10-12-memgpt-llms-as-os" >}}) | 借操作系统的分层内存，把上下文分为主上下文与外部存储，由模型自己通过函数调用读写记忆；上下文接近上限时发出「内存压力」警告，让模型先把重要信息写出去 |
| 2024-01 | [综述：个人 LLM 智能体]({{< relref "/docs/industry/sources/community/2024-01-10-personal-llm-agents-survey" >}}) | 把个人智能体分为五级，L4 为「记忆与上下文感知」；记忆分短期工作记忆与长期记忆，长期的用户画像与习惯「需要长期维护与修正」 |
| 2025-07 | [Manus 上下文工程]({{< relref "/docs/industry/sources/official/2025-07-18-manus-context-engineering" >}}) | 把文件系统当作「终极上下文」和外化记忆，压缩要可恢复（留 URL 可丢网页内容），用 todo.md 把目标复述到上下文末尾 |
| 2025-11 | [Anthropic：长任务 harness]({{< relref "/docs/industry/sources/official/2025-11-26-effective-harnesses-long-running" >}}) | 长任务的每个新会话都没有此前的记忆，「压缩并不总能向下一个 agent 传递完全清晰的指令」，改用进度文件加 git 历史交接 |

推断：今天的 MEMORY.md、每日笔记、后台「做梦」，是把编码智能体处理长任务的办法（文件外化、交接笔记、定期整理）搬到了个人生活上。区别在于编码任务的「新证据」是测试结果，个人生活的新证据散在邮件和消息里，上一节的核对问题正出在这里。

## 资料缺口

- **删除是否彻底：** 没有一家公布记忆的备份保留时间；Dots、Grok Bot、Duet 12 月的文档写明了哪些删不掉，Muse 自称运作记录和备份删不掉，但仍没有第三方验证遗忘或重置后数据是否真的清除、已撤回的事实会不会被重新提取。
- **Dots：** 笔记的存放位置、容量、整合与遗忘规则；是否会提供单条记忆的查看与删除；新建 dot 从 ChatGPT 历史带入哪些信息、能否事先限定。
- **Claude Duet：** 官方 Duet 资料仍没有描述记忆何时写入、存在哪里；Duet 形成的记忆与长期规则是否回写到 Claude 账号。
- **Grok Bot：** 记忆的存储格式与检索方式（12-08 文档只写了存放位置与保留期限）。
- **Manus Cue：** Memory 的查看、编辑、导出界面；账号级共享的说法与早期实测中群聊、私聊不互通的关系。
- **灵光、Poke：** 记忆能否查看、修改、删除，断开连接后数据如何处理，资料都没有说明。
- **Today：** 记忆的存储与检索实现、导出功能是否存在。
- **新入口的同步：** Muse 在 Messenger、Facebook、CarPlay 与主应用之间的记忆同步方式；Instinct 换渠道后记忆是否完整带过去。
- **记忆质量：** 跨产品的同题记忆评测只有 MatrAIx 一家，每个产品只有一两个案例，缺独立复现；MemoryBench 等仍只有厂商自报。
- **迁移：** 各家的记忆导出格式、能否导入竞品；12-07 的互通公开信没有发布规范与时间表，也把记忆排除在互通范围之外。

## 主要资料

各产品的资料见上表链接的产品记忆与上下文页。本页直接引用的 industry 资料：

- 官方：[Anthropic：全天候智能体]({{< relref "/docs/industry/sources/official/2026-11-13-building-always-on-agents" >}})、[智能体上下文互通]({{< relref "/docs/industry/sources/official/2026-12-07-interoperable-context-open-letter" >}})、[构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})、[Manus 上下文工程]({{< relref "/docs/industry/sources/official/2025-07-18-manus-context-engineering" >}})、[Anthropic：长任务 harness]({{< relref "/docs/industry/sources/official/2025-11-26-effective-harnesses-long-running" >}})
- 媒体：[灵光与 Today 实测]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}})、[灵光、Today、Alice 实测]({{< relref "/docs/industry/sources/media/2026-11-04-xiaguang-lingguang-today-alice" >}})、[腾讯科技：PA 这次能成吗]({{< relref "/docs/industry/sources/media/2026-10-26-tencent-tech-can-it-work" >}})、[InfoQ：千问谈下限与上限]({{< relref "/docs/industry/sources/media/2026-11-08-infoq-qwen-personal-agent" >}})、[机器之心：对谈千问蒋冠军]({{< relref "/docs/industry/sources/media/2026-11-05-jiqizhixin-qwen-jiang-guanjun" >}})、[最佳个人智能体对照]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})、[九款个人智能体横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}})
- 社区：[鲸选AI：体验 Dots 11 天]({{< relref "/docs/industry/sources/community/2026-10-10-jingxuan-dots-11-days" >}})、[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})、[PM九筒：系列 01 篇]({{< relref "/docs/industry/sources/community/2026-10-28-pmjiutong-what-is-personal-agent" >}})、[中金：消费级 AI 的破晓时分]({{< relref "/docs/industry/sources/community/2026-11-04-cicc-personal-agent-outlook" >}})、[特工宇宙：Persom]({{< relref "/docs/industry/sources/community/2026-11-04-tegongyuzhou-persom-context-performance" >}})、[AI站姐：数字生命操作系统]({{< relref "/docs/industry/sources/community/2026-11-05-aizhanjie-digital-life-os" >}})、[阿言er：产品形态到技术架构]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})、[西奥：旧概念的新赌注]({{< relref "/docs/industry/sources/community/2026-11-08-xiao-old-concept-new-bet" >}})、[潜在工作室：从回答到跟进]({{< relref "/docs/industry/sources/community/2026-11-10-qianzai-answer-to-follow-up" >}})、[MiuLifeBench 中国生活评测]({{< relref "/docs/industry/sources/community/2026-11-24-miulife-bench" >}})、[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})、[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})、[双智能体同题对照实测]({{< relref "/docs/industry/sources/community/2026-12-01-qiita-duet-vs-muse-comparison" >}})、[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})、[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})、[三产品技术比较]({{< relref "/docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison" >}})、[十款常驻智能体对照]({{< relref "/docs/industry/sources/community/2026-12-03-beyond-chatbot-always-on-agents" >}})、[平平平松：极客公园 PA 实录]({{< relref "/docs/industry/sources/community/2026-12-08-geekpark-2027-personal-ai-notes" >}})、[千问办公产品分析]({{< relref "/docs/industry/sources/community/2026-12-10-qwenwork-organizational-path" >}})、[数据经济评论：PA 与 MyData]({{< relref "/docs/industry/sources/community/2026-12-13-personal-agent-mydata-sovereignty" >}})
- 学术：[MemGPT 论文]({{< relref "/docs/industry/sources/community/2023-10-12-memgpt-llms-as-os" >}})、[综述：个人 LLM 智能体]({{< relref "/docs/industry/sources/community/2024-01-10-personal-llm-agents-survey" >}})
