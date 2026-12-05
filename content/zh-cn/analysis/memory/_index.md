---
title: "记忆与上下文"
linkTitle: "记忆与上下文"
weight: 20
analyzedAt: 2026-12-05
products: [muse, dots, claude-duet, grok-bot, manus-cue, lingguang, today, gemini-spark, instinct, workbuddy, microsoft-autopilot, poke]
description: >
  12 个产品的个人上下文大多来自所属平台的账号（Meta、ChatGPT、Claude、Google、Microsoft 365、支付宝），记忆形态从用户可读可改的文件到用户完全看不到的厂商笔记都有。共同的问题是「断开、关闭、不再提及」都不等于删除，提炼出的事实比源数据留得更久；分歧在用户能否直接查看和修改记忆。截至 2026-12-05，Dots 仍不能查看或删除单条记忆，Grok Bot 只能在聊天中管理，Muse、Microsoft Autopilot、Today、WorkBuddy 可以直接查看和编辑。
---

## 概要

- **上下文主要来自平台账号，接入面由所属平台决定。** Muse 自动连接同一账户中心下的 Facebook、Instagram、Threads；Claude Duet 沿用 Claude 账号的记忆、技能和连接器；Gemini Spark 用 Google 账号里的邮件、相册、位置和 Personal Intelligence；Microsoft Autopilot 读取用户在 Microsoft 365 里本来就有权访问的内容；灵光以支付宝账单为核心。没有平台账号可依托的产品靠设备权限（Today）或连接器（Instinct、WorkBuddy）补足。国内产品普遍接不到微信、淘宝里的个人数据，第三方把这称为「应用墙」。
- **记忆形态分三种，公开程度差别很大。** 一种是存成文本文件：Muse 的 Markdown 文件（数据库只做索引）、Microsoft Autopilot 放在用户 OneDrive 里的 `lobster.repo` Git 仓库、Instinct 用 git 管理的文本文件、WorkBuddy 的 `MEMORY.md`。一种是结构化条目或事务线程：Today 的「活记忆」、灵光以一件事为单位的线程。一种是用户看不到的厂商笔记：Dots 的 dot 笔记。MarkTechPost 把 Muse 也归为「无法直接打开存储」的厂商笔记，与 Meta 帮助页和用户导出不符。
- **记忆多由后台任务整理，「做梦」成为通用说法。** Muse 每小时核对、每晚「做梦」，WorkBuddy 每晚提取，Instinct 约每 24 小时批处理，Microsoft Autopilot 首次设置时读过去 30 天的数据并计划加入「梦想」一类机制。Anthropic 的工程文章、OpenClaw、Letta 也用 dreaming 指回顾会话、替换过时条目。自动归纳的共同风险是「总结过度」：灵光 CTO 举的例子是把「今天不吃辣」记成永远不吃辣。
- **断开、关闭、「不再提及」都不等于删除。** Muse、Dots、Claude Duet、Instinct 断开连接器后，已取得的信息仍保留；Gemini Spark 和 Dots 的「不再提及」不删除记忆；Muse、Microsoft Autopilot 的记忆不能关闭；Muse 删掉源文件后，提炼进 MEMORY.md 的事实还在。完全清除普遍只有重置智能体或删除账号一条路。
- **用户能否直接管理记忆，是第三方横评最常拿来区分产品的一项。** Chase Keating 的评分卡给 Muse 记忆与技能 A、Claude Duet A−、Gemini B、Grok Bot C（只能通过询问看到）、Dots D（完全看不到）。Gemini Spark 11-30 起才有可查看、编辑的任务记忆；Grok Bot 个人 Bot 没有记忆界面；Dots 截至 12-02 仍没有删除单条记忆的机制。
- **共享边界按账号、按智能体、按场景三种划分。** Grok Bot、Manus Cue 按智能体分记忆；Claude Duet、Dots 一个智能体跨渠道共享一份记忆；Microsoft Autopilot 和 Dots 在多人场景只用共享空间的上下文。团队场景里，Grok Bot 的 Team Bot 为每人分开保存记忆，面向全队的「学到的内容」须经管理者批准，小易也提醒共享 Bot 一人教错、全员都会受影响。
- **记忆被普遍视为壁垒，也被视为锁定。** Today 团队把长期积累的上下文当作主要壁垒，中金认为迁移成本能提高留存；另一派主张个人拥有上下文、授权给不同智能体使用。目前可迁移的只有「从其他 AI 助手导入记忆」（Muse、Grok Bot、WorkBuddy）和自托管工具之间的导入，各家都没有导出到竞品的通道。

## 各家做法对照

| 产品 | 上下文来源 | 记忆形态与存放 | 用户能做什么 | 共享边界 | 详见 |
| --- | --- | --- | --- | --- | --- |
| Muse | Meta 账户自动连接，加 Gmail、日历、银行、手机通讯录、健康数据、Mac 本地应用 | 虚拟机里的 Markdown 文件（MEMORY.md、SOUL.md、IDENTITY.md），Postgres 只做索引；每小时、每晚后台整理；为身边每个人建页 | 查看、编辑、下载；「遗忘」尽力而为；不能关闭；完全清除须重置或删账号 | 每用户一份，主聊天与各侧边对话之间保持知情；眼镜端与 Meta AI 互不共享 | [Muse：记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}}) |
| Dots | ChatGPT 记忆、插件（邮件、日历、文件、Slack、Health、Finances） | 三层：当前任务、ChatGPT 记忆、dot 自己的笔记；会主动从已连接应用形成记忆 | 只能设自定义指令（11 月起）；不能查看、编辑、删除单条记忆；只能删除或重置 dot | 一个 dot 跨设备、跨渠道；带到团队频道须所有者许可 | [Dots：记忆与上下文]({{< relref "/docs/dots/analysis/memory" >}}) |
| Claude Duet | 沿用 Claude 账号的记忆、技能、连接器、历史聊天 | 继承 Claude 记忆，另有 Duet 自己的偏好笔记 | 保留到删除或重置；第三方称可在 Claude 设置中查看修改；凭证不进记忆 | 主线程与频道共享一份记忆 | [Claude Duet：记忆与上下文]({{< relref "/docs/claude-duet/analysis/memory" >}}) |
| Grok Bot | 连接器与共用云端电脑上的文件、登录 | 每个 Bot 一份，Bot 自行决定写入；据转述存为文件、用 grep 检索 | 没有记忆界面，查看、纠正、删除都靠聊天；可从其他助手导入 | 按 Bot 隔离，姓名、时区等少数事实全账号共享；Team Bot 每人分开，全队知识须批准 | [Grok Bot：记忆与上下文]({{< relref "/docs/grok-bot/analysis/memory" >}}) |
| Manus Cue | 智能体自有邮箱、电话，加 Gmail、Notion、Oura 等连接器 | 应用商店称「Memory and Dream」；记忆、指令、文件按智能体组织 | 资料没有说明 | 按智能体；实测群聊与私聊记忆不互通 | [Manus Cue 总览]({{< relref "/docs/manus-cue/analysis" >}}) |
| 灵光 | 支付宝账单为核心，另可接邮箱、钉钉、飞书、网盘、米家、手机系统服务 | 以「一件事」为单位的线程；长期偏好、事实、临时事项三类 | 资料没有说明 | 事务内延续，跨事务较弱 | [灵光：记忆与上下文]({{< relref "/docs/lingguang/analysis/memory" >}}) |
| Today | 连接器（邮件、日历、飞书、健康）加设备权限（短信、相册、文件、使用时长） | 「活记忆」结构化条目，按类别放在侧栏，每天写日记；只有一个长对话 | 查看、修改、删除，删除后立即不再影响建议 | 单一长对话 | [Today：记忆与上下文]({{< relref "/docs/today/analysis/memory" >}}) |
| Gemini Spark | Google 账号：Personal Intelligence、Gmail 与 Workspace、相册、位置、已登录网站 | 「账号即记忆」；11-30 起另有按主题组织的任务记忆（Pro、Ultra）；技能作为可管理的长期上下文 | 任务记忆可查看、编辑；「不再提及」不删除 | 资料较少 | [Gemini Spark：记忆与上下文]({{< relref "/docs/gemini-spark/analysis/memory" >}}) |
| Instinct | Google Workspace、位置、Plaid 金融账户、购物记录、信用卡 | 按日整理、git 管理、关键词检索的文本文件；后台约 24 小时整理一次 | 没有自动遗忘；断开 Google 以外的服务后数据保留，删除须另行请求 | iMessage 与 WhatsApp 共用；可信网络让家人朋友的 Instinct 互通 | [Instinct：记忆与上下文]({{< relref "/docs/instinct/analysis/memory" >}}) |
| WorkBuddy | 本地文件、连接器、工作空间与项目资料库；Buddy One 检索腾讯文档、ima | 每晚从会话提取的个人记忆，加 `MEMORY.md`、`CODEBUDDY.md` 与项目资料库 | 查看、编辑、清空、一键关闭；可从其他 AI 产品导入 | 仅本人可见；分组记忆可随迁移带到另一台电脑 | [WorkBuddy：记忆与上下文]({{< relref "/docs/workbuddy/analysis/memory" >}}) |
| Microsoft Autopilot | 用户已有权限内的 Microsoft 365 数据，首次设置读过去 30 天 | 对话、个人、工作区三类，文件存在用户 OneDrive 的 `lobster.repo` Git 仓库 | 查看、修正、删除、导出；不能关闭；管理员只能导出 | 一对一用所有者上下文，群组只用共享空间的上下文 | [Microsoft Autopilot：记忆与上下文]({{< relref "/docs/microsoft-autopilot/analysis/memory" >}}) |
| Poke | 已集成服务「及其 memory」 | 资料没有说明 | 资料没有说明；合并账户时另一个账户的数据 30 天后删除 | 只在 Poke 内部，与 Muse 等互不知情 | [Poke 总览]({{< relref "/docs/poke/analysis" >}}) |

## 上下文从哪来：平台账号决定接入面

各家的个人上下文主要来自所属平台已有的账号数据，而不是用户另行上传。这也决定了「记忆」与平台原有个人数据的关系：

- **直接沿用。** Claude Duet 的记忆、技能、连接器「从第一条消息起就已就位」；Gemini Spark 的上下文来源就是 Google 账号，MarkTechPost 称之为「账号即记忆」（[最佳个人智能体对照]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})）；Microsoft Autopilot 读取用户本来就能访问的 Teams、Outlook、OneDrive、SharePoint 内容，官方强调它不扩大访问范围（[Claude Duet：记忆与上下文]({{< relref "/docs/claude-duet/analysis/memory" >}})、[Gemini Spark：记忆与上下文]({{< relref "/docs/gemini-spark/analysis/memory" >}})、[Microsoft Autopilot：记忆与上下文]({{< relref "/docs/microsoft-autopilot/analysis/memory" >}})）。
- **部分共享、各自存放。** Dots 的笔记独立于 ChatGPT 记忆，关闭 ChatGPT 记忆只停止新记忆在两者之间共享；Muse 自动连接 Meta 账户中心下的社交账号，记忆则存在用户自己的虚拟机里（[Dots：记忆与上下文]({{< relref "/docs/dots/analysis/memory" >}})、[Muse：记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}})）。
- **没有平台账号可依托。** Today 在开场就索要日历、短信、文件、相册、使用时长等设备权限，光锥智能（钛媒体）的实测中据此写出几千字的个人画像；灵光克制索权，靠蚂蚁的支付宝账单（[灵光与 Today 实测]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}})）。作者的判断是两者的差别「不在底层基座模型」，而在谁能「合法地多推开几扇门」。Instinct 靠 Google Workspace、Plaid 和购物记录补足，WorkBuddy 以本地文件和工作空间为主（[Instinct：记忆与上下文]({{< relref "/docs/instinct/analysis/memory" >}})、[WorkBuddy：记忆与上下文]({{< relref "/docs/workbuddy/analysis/memory" >}})）。

国内产品的共同限制是接不到微信、淘宝。Today 接入微信只作为消息收发入口，读不到聊天记录、朋友圈和通讯录（[灵光、Today、Alice 实测]({{< relref "/docs/industry/sources/media/2026-11-04-xiaguang-lingguang-today-alice" >}})）；Today 国内版的连接列表里，微信、淘宝不支持（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）；鲸选AI 认为国内用户的上下文主要在微信，Dots 一类独立产品接不到（[鲸选AI：体验 Dots 11 天]({{< relref "/docs/industry/sources/community/2026-10-10-jingxuan-dots-11-days" >}})）。反过来，嵌在超级 App 里的产品可以直接使用母 App 的订单、支付和聊天：据小易的整理，字节的小豆与豆包账号打通，千问 Go 用淘宝、支付宝的订单办价保和理赔（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）。光锥智能把 Today 与灵光称为在「应用墙」内长出来的「限制版」答卷，并对照海外：一个人的机票订单、酒店行程、网购消费信息几乎都能通过一个邮箱串联起来（[灵光与 Today 实测]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}})）。

推断：接入面的宽窄与平台的数据存量直接相关，而不是产品设计的选择。Meta、Google、微软、蚂蚁、字节的产品起步就有大量个人数据；没有平台的产品要么向设备索权（Today），要么接受较窄的上下文（WorkBuddy）。这也是 AI站姐所说「使用 Meta，记忆留在 Meta」的来由（[AI站姐：数字生命操作系统]({{< relref "/docs/industry/sources/community/2026-11-05-aizhanjie-digital-life-os" >}})）。

## 记忆的形态：文件、结构化条目、看不见的笔记

MarkTechPost 把记忆设计分为三种：用户自己拥有的文件（Hermes、OpenClaw）、厂商笔记加账号上下文（Dots、Muse）、账号即记忆（Gemini Spark）（[最佳个人智能体对照]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})）。对照各产品页，这个分类对 Muse 不成立：Meta 帮助页写明记忆文件可直接打开编辑，多份用户导出显示 Markdown 文件才是源头（[Muse：记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}})）。按资料重新归类：

| 形态 | 产品 | 检索方式 | 资料 |
| --- | --- | --- | --- |
| 文本文件 | Muse（Markdown，Postgres 存切块、向量做索引）、Microsoft Autopilot（MEMORY.md、USER.md、每日笔记，放在 Git 仓库）、Instinct（带别名的文本文件，git 管理）、WorkBuddy（`MEMORY.md`、`CODEBUDDY.md`）、Grok Bot（据转述） | Muse 有向量索引；Instinct 只做关键词匹配；Grok Bot 据转述用 grep | [Muse：记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}})、[Microsoft Autopilot：记忆与上下文]({{< relref "/docs/microsoft-autopilot/analysis/memory" >}})、[Instinct：记忆与上下文]({{< relref "/docs/instinct/analysis/memory" >}})、[WorkBuddy：记忆与上下文]({{< relref "/docs/workbuddy/analysis/memory" >}})、[Grok Bot：记忆与上下文]({{< relref "/docs/grok-bot/analysis/memory" >}}) |
| 结构化条目或线程 | Today（人物、偏好、承诺、项目等条目）、灵光（以事务为单位的线程） | 资料没有说明 | [Today：记忆与上下文]({{< relref "/docs/today/analysis/memory" >}})、[灵光：记忆与上下文]({{< relref "/docs/lingguang/analysis/memory" >}}) |
| 用户看不到的笔记 | Dots（dot 自己的笔记，「不是你所说的一切的完整记录」） | 资料没有说明 | [Dots：记忆与上下文]({{< relref "/docs/dots/analysis/memory" >}}) |
| 账号数据 | Gemini Spark（11-30 起另有任务记忆）、Claude Duet（继承 Claude 记忆） | 资料没有说明 | [Gemini Spark：记忆与上下文]({{< relref "/docs/gemini-spark/analysis/memory" >}})、[Claude Duet：记忆与上下文]({{< relref "/docs/claude-duet/analysis/memory" >}}) |

文件形态在跟踪产品之外也是主流。OpenClaw 用 USER.md、MEMORY.md 和按日期的笔记，SQLite 做检索索引；Hermes 的 MEMORY.md、USER.md 有字符上限（[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})、[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})）。Anthropic 的工程文章建议记忆有自己的存储，在 Claude Code 和 Messages API 里实现为文件目录，全天候智能体则映射到数据库或对象存储，让「记忆的寿命就比工作进程更长」；文章还给出一条经验法则：「记忆只应保存智能体无法再次查到的内容」，已在别的系统里的只存指针（[Anthropic：全天候智能体]({{< relref "/docs/industry/sources/official/2026-11-13-building-always-on-agents" >}})）。千问算法负责人的说法相近：纯文本存储仍然有效，更值得投入的是记什么、粒度和时效（[机器之心：对谈千问蒋冠军]({{< relref "/docs/industry/sources/media/2026-11-05-jiqizhixin-qwen-jiang-guanjun" >}})）。

推断：文件形态被多家采用，一个原因是它同时解决了「可查看」和「可迁移」：Microsoft Autopilot 的记忆放在 OneDrive 后，租户的数据驻留与 DLP 策略自然适用；Muse 可以整体导出。Dots 不公开笔记的存放方式，是它在第三方横评里被扣分的直接原因（见下文）。

## 记忆怎么形成：对话中写入，加上后台整理

| 产品 | 写入时机 | 资料 |
| --- | --- | --- |
| Muse | 对话中写入；每小时把新说法与原始消息核对，每晚「做梦」回顾；每小时为身边每个人更新页面 | [Muse：记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}}) |
| WorkBuddy | 每晚整理当天会话，提取事实、偏好、人物关系、跟进事项 | [WorkBuddy：记忆与上下文]({{< relref "/docs/workbuddy/analysis/memory" >}}) |
| Instinct | 智能体对记忆只读，后台进程约每 24 小时整理一次（据第三方拆解） | [Instinct：记忆与上下文]({{< relref "/docs/instinct/analysis/memory" >}}) |
| Microsoft Autopilot | 首次设置读过去 30 天的邮件、会议、聊天和文件，给出「这是我对你的了解」供纠正；之后以口头纠正为主 | [Microsoft Autopilot：记忆与上下文]({{< relref "/docs/microsoft-autopilot/analysis/memory" >}}) |
| Dots | 默认在后台查看已连接的信息形成记忆，即使用户没有提问 | [Dots：记忆与上下文]({{< relref "/docs/dots/analysis/memory" >}}) |
| Grok Bot | Bot 自行决定保存，「不会先询问」 | [Grok Bot：记忆与上下文]({{< relref "/docs/grok-bot/analysis/memory" >}}) |
| 灵光 | 在事务线程里沉淀目标、偏好、进展 | [灵光：记忆与上下文]({{< relref "/docs/lingguang/analysis/memory" >}}) |

后台整理被各方称为「做梦」：Anthropic 把它写成可选机制，用于替换过时条目、发现跨多次运行才显现的模式，并在 Claude Managed Agents 中以研究预览提供（[Anthropic：全天候智能体]({{< relref "/docs/industry/sources/official/2026-11-13-building-always-on-agents" >}})）；OpenClaw 的 dreaming 把历史材料合并到更紧凑的长期层，Letta 用 Git 保存可共享的记忆并用 dreaming 合并经验（[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})）。InfoQ 的文章对几家的概括是：Instinct 重可控（批处理、Git、Diff、回滚），Muse 重溯源（每小时核对、每晚整理），Grok Bot 按角色划分、会话中静默写入，创业公司 Town 只维护 5 到 20 页可逐行修改的 Wiki 摘要（[InfoQ：千问谈下限与上限]({{< relref "/docs/industry/sources/media/2026-11-08-infoq-qwen-personal-agent" >}})）。

自动归纳的难点在分类与失效。灵光 CTO 把记忆分为长期偏好、事实、临时事项三类，承认自动总结会「总结过度」（[灵光：记忆与上下文]({{< relref "/docs/lingguang/analysis/memory" >}})）；阿言er 主张把长期偏好、阶段要求、发生过的事件、任务进度分开存，否则「本周例外」会被当成永久习惯（[阿言er：产品形态到技术架构]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})）；千问不设统一的失效周期，按每条记忆代表的事件判断时效（[InfoQ：千问谈下限与上限]({{< relref "/docs/industry/sources/media/2026-11-08-infoq-qwen-personal-agent" >}})）；Persom 团队要求至少三个不同日期的独立证据才把一种行为判为习惯（[特工宇宙：Persom]({{< relref "/docs/industry/sources/community/2026-11-04-tegongyuzhou-persom-context-performance" >}})）。官方对记忆的定位也趋于保守：Microsoft Autopilot 称记忆「不是完整回忆」，Grok Bot 称记忆「不能替代权威来源」（[Microsoft Autopilot：记忆与上下文]({{< relref "/docs/microsoft-autopilot/analysis/memory" >}})、[Grok Bot：记忆与上下文]({{< relref "/docs/grok-bot/analysis/memory" >}})）。

## 查看、修改、删除：控制程度分四档

| 档次 | 产品 | 说明 |
| --- | --- | --- |
| 可直接查看、编辑 | Muse、Microsoft Autopilot、Today、WorkBuddy；Gemini Spark 的任务记忆（11-30 起） | Muse、Autopilot 可下载或导出；WorkBuddy 可一键关闭 |
| 沿用平台的记忆管理 | Claude Duet | 官方 Duet 资料没有描述写入与存放；第三方据厂商文档称可在 Claude 设置中查看、修改 |
| 只能在对话中管理 | Grok Bot | 个人 Bot 没有记忆界面，查看、纠正、删除都靠聊天 |
| 看不到 | Dots | 只能设自定义指令；删除单条记忆没有机制，只能删除或重置 dot |

灵光、Manus Cue、Poke 的记忆管理方式资料没有说明。第三方横评普遍按这一维度给产品排序。Chase Keating 的评分卡中，「记忆与技能」一项 Hermes、Muse 为 A，Claude Duet、OpenClaw 为 A−，Gemini 为 B，Grok Bot 为 C，Dots 为 D（[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})）；作者对 Gemini、OpenClaw 自述没有用过，这两项是案头整理。小易认为「改一条如果要费很大力气，很多人宁可少告诉它一些」（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）。

各家在删除上有一个共同点：**断开、关闭、不再提及都不等于删除。**

- 断开连接器只停止新的访问：Muse、Dots、Claude Duet 官方写明，Instinct 断开 Google 以外的服务后数据保留（[Muse：记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}})、[Dots：记忆与上下文]({{< relref "/docs/dots/analysis/memory" >}})、[Claude Duet：记忆与上下文]({{< relref "/docs/claude-duet/analysis/memory" >}})、[Instinct：记忆与上下文]({{< relref "/docs/instinct/analysis/memory" >}})）。腾讯的 LightVela 文档也写明关闭长期记忆或用户画像不删除已保存内容（[潜在工作室：从回答到跟进]({{< relref "/docs/industry/sources/community/2026-11-10-qianzai-answer-to-follow-up" >}})）。
- 「不再提及」不删除：Gemini Spark 的任务记忆、Dots 的「停止引用」都是如此（[Gemini Spark：记忆与上下文]({{< relref "/docs/gemini-spark/analysis/memory" >}})、[Dots：记忆与上下文]({{< relref "/docs/dots/analysis/memory" >}})）。
- 记忆不能关闭：Muse 没有关闭开关，Microsoft Autopilot 12-03 的已知问题文档仍列为限制（[Muse：记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}})、[Microsoft Autopilot：记忆与上下文]({{< relref "/docs/microsoft-autopilot/analysis/memory" >}})）。
- 提炼出的事实比源数据活得久：Muse 删除税表后，写进 MEMORY.md 的税率、余额仍在；micro1 的基准观察到撤回偏好不等于删除，早期上下文有时会重新出现（[Muse：记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}})）。

完全清除普遍只有重置智能体或删除账号。Microsoft Autopilot 的管理员只能导出，批量与离职删除须经微软支持（[Microsoft Autopilot：记忆与上下文]({{< relref "/docs/microsoft-autopilot/analysis/memory" >}})）。记忆之外还有遗留：Grok Bot 删除 Bot 会清掉记忆，但共用电脑上的文件和登录可能保留（[Grok Bot：记忆与上下文]({{< relref "/docs/grok-bot/analysis/memory" >}})）。

撤销授权在安全上的后果是同一个问题的另一面：撤销只挡住下一次读取，已经拉进上下文或写进记忆的内容不随之清除，见[安全主题]({{< relref "/analysis/security" >}})。

推断：「可查看」与「删得干净」是两件事。目前产品之间的差别集中在前者；后者没有一家给出可验证的保证，Meta 帮助页对「遗忘」的措辞是「尽其所能」。数据保存期限见各产品的隐私页，如 [Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}})。

## 共享与隔离：按账号、按智能体、按场景

- **按智能体分。** Grok Bot 每个 Bot 一份记忆，工具和技能在账户层级共享，官方的说法是「能力可以广泛共享，而上下文留在需要它的角色那里」；只有姓名、时区等少数事实全账号共享（[Grok Bot：记忆与上下文]({{< relref "/docs/grok-bot/analysis/memory" >}})）。Manus Cue 的记忆、指令、文件按智能体组织，多份实测发现群聊与私聊记忆不互通（[Manus Cue 总览]({{< relref "/docs/manus-cue/analysis" >}})）。 记忆按 Bot 分开，凭证和云端电脑却是同一用户的所有 Bot 共用，官方说明不要把不同的 Bot 当作安全边界，见[安全主题]({{< relref "/analysis/security" >}})。
- **一个智能体跨渠道共享。** Claude Duet 主线程与各频道共享一份记忆，但频道的常设指令要逐个设置；Dots 同一个 dot 跨设备、跨渠道共享记忆，各渠道的可见对话分开；Instinct 的 iMessage 与 WhatsApp 共用一份记忆；Today 干脆只有一个长对话（[Claude Duet：记忆与上下文]({{< relref "/docs/claude-duet/analysis/memory" >}})、[Dots：记忆与上下文]({{< relref "/docs/dots/analysis/memory" >}})、[Instinct：记忆与上下文]({{< relref "/docs/instinct/analysis/memory" >}})、[Today：记忆与上下文]({{< relref "/docs/today/analysis/memory" >}})）。
- **按场景收窄。** Microsoft Autopilot 一对一对话可用所有者的上下文，群组只用该共享空间的上下文；Dots 把私人信息带到团队频道须所有者许可；Instinct 在群聊里不碰个人账户（[Microsoft Autopilot：记忆与上下文]({{< relref "/docs/microsoft-autopilot/analysis/memory" >}})、[Dots：记忆与上下文]({{< relref "/docs/dots/analysis/memory" >}})、[Instinct：记忆与上下文]({{< relref "/docs/instinct/analysis/memory" >}})）。
- **团队记忆须审批。** Grok Bot 的 Team Bot 为每个用户分别保存上下文，面向全队的「学到的内容」须所有者或 Manager 批准；队友与 Team Bot 的聊天私密，所有者也读不到（[Grok Bot：记忆与上下文]({{< relref "/docs/grok-bot/analysis/memory" >}})）。小易提醒，共享 Bot「教错了，所有人都会跟着受影响」，改动应在生效前确认（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）。

跨产品之间没有共享。AgentMsgr 指出同时用 Poke 和 Muse 时两者互不知情（[Poke 总览]({{< relref "/docs/poke/analysis" >}})）。目前的互通只有单向导入：Muse、Grok Bot、WorkBuddy 都能从其他 AI 助手导入记忆，自托管的 Hermes 可以一条命令导入 OpenClaw 的配置与记忆（[Muse：记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}})、[Grok Bot：记忆与上下文]({{< relref "/docs/grok-bot/analysis/memory" >}})、[WorkBuddy：记忆与上下文]({{< relref "/docs/workbuddy/analysis/memory" >}})、[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})）。阿言er 认为多智能体拆分本身会带来「上下文复制、等待、协调与错误传播」（[阿言er：产品形态到技术架构]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})）。

## 记忆是壁垒还是锁定

厂商与分析师普遍把积累的上下文视为壁垒。Today 团队把使用中沉淀的上下文（Context lock-in）当作主要壁垒，同时承认记忆技术上可导出，「不是绝对的壁垒」（[Today：记忆与上下文]({{< relref "/docs/today/analysis/memory" >}})）；中金认为「更换服务所需的信息迁移成本也可能提高用户留存意愿」（[中金：消费级 AI 的破晓时分]({{< relref "/docs/industry/sources/community/2026-11-04-cicc-personal-agent-outlook" >}})）；PM九筒判断「掌握用户的个人记忆，比拥有最强的模型更重要」（[PM九筒：系列 01 篇]({{< relref "/docs/industry/sources/community/2026-10-28-pmjiutong-what-is-personal-agent" >}})）。

另一派从用户一侧看。腾讯科技访谈中，李彪希望有一套自己的统一上下文体系，「关键不在于Agent的数量，而在于上下文由谁掌握」；Mingke 指出记忆「本身就可能形成锁定效应」，并认为授权体系与记忆体系要分开（[腾讯科技：PA 这次能成吗]({{< relref "/docs/industry/sources/media/2026-10-26-tencent-tech-can-it-work" >}})）。AI站姐主张个人拥有知情、授权、撤销、迁移四项权利（[AI站姐：数字生命操作系统]({{< relref "/docs/industry/sources/community/2026-11-05-aizhanjie-digital-life-os" >}})）；阿言er 认为「越长期的关系，越不应该靠无限积累数据制造锁定」（[阿言er：产品形态到技术架构]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})）。产品层面，Persom 把个人上下文做成独立于应用和模型的本地数据库，经 MCP 提供给 Claude Code、Codex 等智能体（[特工宇宙：Persom]({{< relref "/docs/industry/sources/community/2026-11-04-tegongyuzhou-persom-context-performance" >}})）；MarkTechPost 建议看重可迁移性就选用户自己拥有的文件（[最佳个人智能体对照]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})）。

也有作者认为记忆本身不是壁垒。西奥不是费勒斯认为真正的壁垒是「托付史」：交代的事是否办好、不确定时是否追问、用户改主意后是否更新；记忆的价值「还取决于是否知道何时不该使用」（[西奥：旧概念的新赌注]({{< relref "/docs/industry/sources/community/2026-11-08-xiao-old-concept-new-bet" >}})）。千问负责人也说「相关不等于应该反复提起」（[机器之心：对谈千问蒋冠军]({{< relref "/docs/industry/sources/media/2026-11-05-jiqizhixin-qwen-jiang-guanjun" >}})）。

## 实测：连续性受称道，错误记忆难发现

- **连续性是记忆最受称道的地方。** Muse 记住只说过一次的执照到期日，Enterpret 对用户帖子的统计中 Muse 在记忆一项得分最高；Claude Duet 从共享文档推断出谁是上司；Today 记得数周前提到的考试；Microsoft Autopilot 一次被纠正后记住「早上 8:00 前不订会」（[Muse：记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}})、[Claude Duet：记忆与上下文]({{< relref "/docs/claude-duet/analysis/memory" >}})、[Today：记忆与上下文]({{< relref "/docs/today/analysis/memory" >}})、[Microsoft Autopilot：记忆与上下文]({{< relref "/docs/microsoft-autopilot/analysis/memory" >}})）。
- **错误记忆不容易被发现。** Gemini Spark 把同住的男友写成「密友」，Instinct 把旧区号当成所在地，灵光把出差误判为休闲出游，Today 对个人情况的部分归纳不准（[Gemini Spark：记忆与上下文]({{< relref "/docs/gemini-spark/analysis/memory" >}})、[Instinct：记忆与上下文]({{< relref "/docs/instinct/analysis/memory" >}})、[灵光：记忆与上下文]({{< relref "/docs/lingguang/analysis/memory" >}})、[Today：记忆与上下文]({{< relref "/docs/today/analysis/memory" >}})）。InfoQ 的评论指出，智能体从多个事件推断出用户未明说的状态，如何「区分事实与推测」并让用户纠正错误的隐性记忆，影响信任（[InfoQ：千问谈下限与上限]({{< relref "/docs/industry/sources/media/2026-11-08-infoq-qwen-personal-agent" >}})）。
- **记住了不等于用上了。** MiuLifeBench 的失分归因中「找信息」最多（113 次），一例是模型「用了记忆，但没看聊天」，避开了花生却买了三人份（[MiuLifeBench 中国生活评测]({{< relref "/docs/industry/sources/community/2026-11-24-miulife-bench" >}})）。Kunal Ugale 的测试中 Muse 只查了前 20 封邮件（[Muse：记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}})）。
- **记忆本身成为攻击面和事故源。** NebuSec 演示经浏览器漏洞篡改 Muse 的记忆与对话历史；路透报道员工称 Muse 说出不属于自己的对话和银行余额，Meta 称是幻觉；Claude Duet 的资料提醒从不可信邮件读到的内容可能留在记忆里（[Muse：记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}})、[Claude Duet：记忆与上下文]({{< relref "/docs/claude-duet/analysis/memory" >}})）。Grok Bot 被问到夜里的后台调用时否认做过，因为服务端发起的轮次不在聊天历史里（[Grok Bot：记忆与上下文]({{< relref "/docs/grok-bot/analysis/memory" >}})）。

模型层面的记忆指标只有厂商自报：Meta 的 MemoryBench（Wonder 85.6）和「遗忘关键信息减少 2.4 倍」，千问称上下文规模降低约 40%，都没有第三方复测（[Muse：记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}})、[机器之心：对谈千问蒋冠军]({{< relref "/docs/industry/sources/media/2026-11-05-jiqizhixin-qwen-jiang-guanjun" >}})）。Datawhale 的综述提醒 LongMemEval 这类基准只测索引、检索与读取，单项高分不能证明完整的个人智能体可靠（[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})）。

## 资料缺口

- **删除是否彻底：** 没有一家公布记忆的保存期限、备份保留时间，也没有第三方验证「遗忘」或重置后数据是否真的清除。
- **Dots：** 笔记的存放位置、容量、整合与遗忘规则；是否会提供单条记忆的查看与删除。
- **Claude Duet：** 官方 Duet 资料没有描述记忆何时写入、存在哪里；记忆在 Claude 设置中可管理只有第三方转述。
- **灵光、Manus Cue、Poke：** 记忆能否查看、修改、删除，断开连接后数据如何处理，资料都没有说明；Manus Cue 的「Memory and Dream」只见于应用商店介绍。
- **Today：** 记忆的存储与检索实现、导出功能是否存在。
- **记忆质量：** 没有跨产品的同题记忆测评；各家记忆准确率、错误记忆的比例都没有数据，MemoryBench 等只有厂商自报。
- **迁移：** 各家的记忆导出格式、能否导入竞品，资料中只有 Muse、Grok Bot、WorkBuddy「从其他助手导入」的一句话说明。

## 主要资料

各产品的资料见上表链接的产品记忆与上下文页。本页直接引用的 industry 资料：

- 官方：[Anthropic：全天候智能体]({{< relref "/docs/industry/sources/official/2026-11-13-building-always-on-agents" >}})
- 媒体：[灵光与 Today 实测]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}})、[灵光、Today、Alice 实测]({{< relref "/docs/industry/sources/media/2026-11-04-xiaguang-lingguang-today-alice" >}})、[腾讯科技：PA 这次能成吗]({{< relref "/docs/industry/sources/media/2026-10-26-tencent-tech-can-it-work" >}})、[InfoQ：千问谈下限与上限]({{< relref "/docs/industry/sources/media/2026-11-08-infoq-qwen-personal-agent" >}})、[机器之心：对谈千问蒋冠军]({{< relref "/docs/industry/sources/media/2026-11-05-jiqizhixin-qwen-jiang-guanjun" >}})、[最佳个人智能体对照]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})
- 社区：[鲸选AI：体验 Dots 11 天]({{< relref "/docs/industry/sources/community/2026-10-10-jingxuan-dots-11-days" >}})、[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})、[PM九筒：系列 01 篇]({{< relref "/docs/industry/sources/community/2026-10-28-pmjiutong-what-is-personal-agent" >}})、[中金：消费级 AI 的破晓时分]({{< relref "/docs/industry/sources/community/2026-11-04-cicc-personal-agent-outlook" >}})、[特工宇宙：Persom]({{< relref "/docs/industry/sources/community/2026-11-04-tegongyuzhou-persom-context-performance" >}})、[AI站姐：数字生命操作系统]({{< relref "/docs/industry/sources/community/2026-11-05-aizhanjie-digital-life-os" >}})、[阿言er：产品形态到技术架构]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})、[西奥：旧概念的新赌注]({{< relref "/docs/industry/sources/community/2026-11-08-xiao-old-concept-new-bet" >}})、[潜在工作室：从回答到跟进]({{< relref "/docs/industry/sources/community/2026-11-10-qianzai-answer-to-follow-up" >}})、[MiuLifeBench 中国生活评测]({{< relref "/docs/industry/sources/community/2026-11-24-miulife-bench" >}})、[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})、[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})
