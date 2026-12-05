---
title: "连接器"
linkTitle: "连接器"
weight: 40
analyzedAt: 2026-12-05
products: [muse, dots, claude-duet, grok-bot, manus-cue, lingguang, today, gemini-spark, instinct, workbuddy, microsoft-autopilot, poke]
description: >
  12 个产品都用「连接器 + 浏览器兜底」的组合接入外部服务，差别在连接器从哪来：模型公司和办公大厂直接继承宿主生态（ChatGPT 插件、Claude 连接器、Cursor 市场、Microsoft 365 插件、Google 服务），Muse、Poke、Today 自建目录，Instinct、Manus Cue 更多靠浏览器和合作方直连。授权普遍是账号级、按读写划线，浏览器路径会绕过连接器的限制。截至 2026-12-05 的资料，决定能办成多少事的不是连接器数量，而是服务方开不开门：亚马逊、美联航、银行和国内超级 App 的封堵把各家推向商家自建通道和 Poppy 这类协议，这条路刚起步。
---

## 概要

- **连接器多半是继承来的。** Dots 用 ChatGPT 插件，Claude Duet 用 Claude 的连接器与插件，Grok Bot 用 Cursor 的连接器后端和 MCP 体系，Microsoft Autopilot 用 Microsoft 365 插件市场，Gemini Spark 以 Google 自家服务为主，WorkBuddy 以腾讯办公服务为主。自建目录的是 Muse（Meta 审核的目录连接器）、Poke（MCP 加 Recipe）、Today（国际站 55 项）和灵光（63 项，大半是外部品牌）。Instinct 与 Manus Cue 的连接器清单最短，更多靠浏览器和智能体自己的身份对外办事。
- **数字口径各异，不能横比。** Duet 称「6,000 多个连接器和插件」，Dots 发布时称「4,000 多个应用」、12 月称插件目录「10,000 多个」，Offhand 实测 Grok Bot「约 400 个」，Muse 的社区计数 11-21 为 143 项，灵光官方累计 63 项，Gemini 的第三方应用官方两处分别写 50 多个、60 多个。这些数字有的是可连接的应用，有的是插件，有的是用户已连接后暴露的工具；鲸选AI 在国内五款同题实测后称各家陷入「连接的应用越多，Agent 能力就越强」的怪圈。
- **MCP 成了自定义接入的公共底座。** Poke 整个连接器体系建在 MCP 上；Grok Bot、Gemini（限美国）、Muse、Dots、WorkBuddy、灵光都允许用户填 MCP 地址；Autopilot 只在问答中口头确认「可以」。商家侧的正式接入也多走 MCP：Zocdoc、沃尔玛 Agent Gateway、高德打车、Salesforce。但千问负责人提醒「MCP 或 Skill 并不等于一个 App 完整的业务能力」，下单接口开了，退款、改签未必开。
- **授权按读写划线，粒度停在账号级。** Muse 把工具分读取、写入、敏感写入三档，敏感写入不能设为「始终允许」；Gemini 按操作设「始终允许 / 每次询问」；Grok Bot、Dots、Duet 的连接都是账号级，一个 Bot 不该用某邮箱时只能整个断开。共同的漏洞在浏览器：Dots 官方写明只读插件管不住云端浏览器里登录的同一账户，Grok Bot 阻止应用不等于阻止该网站，需要 Enterprise 的网络控制。
- **封堵是这个主题最大的变量。** 亚马逊 9 月起挡住 Muse，a16z 的测试里 Muse、Instinct、Dots 每次亚马逊结账都被挡；美联航 11-11 用运输合同禁止个人智能体订票；嘉信、加拿大五大银行拒绝智能体用客户凭证登录；国内 166 款 App 拒绝豆包手机助手的屏幕代操作，灵光进不了淘宝，Today、Manus Cue 接不进微信。封堵理由集中在三点：不表明身份、持有用户凭证、绕开平台的广告与客户关系。
- **出路是让服务方「有门可走」，但门由服务方定。** 支付交给 Stripe Link、Shop Pay、Google Pay（AP2）、ChatGPT Wallet 等少数钱包；商家开放通道有沃尔玛 Agent Gateway、Zocdoc MCP、Hertz 的智能体对智能体网关；协议层有 Sierra 牵头的 Poppy 1.0。实地核查显示 Shopify 自动发布的 Poppy 文件只开放结账一项权限，截至 11-15 没有 Muse 应用内使用 Poppy 的证据。商家开放的是对自己有利的那部分。
- **实测：连接器内好用，连接器外停住。** Grok Bot 与 Duet 六任务对比 25 比 16，作者称「主要是一个连接器分数」；灵光读账单、读群聊可以，发消息被拦、付款只能跳转；a16z 的 11,307 次购物运行中，智能体主动提出连接应用的比例 Grok Bot 5%、其余不到 1%，主要靠自有目录和浏览器。

## 各家做法对照

| 产品 | 连接器来源与主要路径 | 规模（官方或资料口径） | 向第三方开放 | 授权粒度 | 详见 |
| --- | --- | --- | --- | --- | --- |
| Muse | Meta 审核的目录连接器、自定义连接器（API/MCP）、云端浏览器、用户的 Chrome 扩展 | 社区计数 11-21 为 143 项；各国目录不同 | 开发者平台，三阶段审核，「不到一周」1,500 多份申请 | 读 / 写 / 敏感写三档，敏感写每次批准 | [Muse：连接器]({{< relref "/docs/muse/analysis/connectors" >}}) |
| Dots | ChatGPT 插件；云端浏览器；已连接的电脑 | 发布稿 4,000 多个应用；12-02 插件目录 10,000 多个 | 沿用 ChatGPT 插件生态，无 dots 专属规则 | 插件控制、应用权限、服务自身授权三层；只读插件管不住浏览器 | [Dots：连接器]({{< relref "/docs/dots/analysis/connectors" >}}) |
| Claude Duet | 用户在 Claude 中的连接器与插件；云端浏览器 | 6,000 多个连接器和插件 | 沿用 Claude Marketplace | 账号级，无法限定到一个邮箱；原生 Gmail 只连一个账号 | [Claude Duet：连接器]({{< relref "/docs/claude-duet/analysis/connectors" >}}) |
| Grok Bot | 应用（OAuth 连接器）、与 Cursor 通用的 MCP 与插件、云端电脑浏览器 | Offhand 实测约 400 个 | Cursor 团队市场策略；tinkabot 可把 API 包成插件 | 账号级，同账号所有 Bot 共用；写入前询问、读取不询问 | [Grok Bot：连接器]({{< relref "/docs/grok-bot/analysis/connectors" >}}) |
| Manus Cue | 应用页（Gmail、Outlook、GitHub、Shopify 等）；智能体自己的邮箱、电话、钱包 | 应用页第一屏约八项 | 未见；Manus API 据称可联系 Cue 的智能体 | 每个应用单独设权限，机制未公开 | [Manus Cue：连接器]({{< relref "/docs/manus-cue/analysis/connectors" >}}) |
| 灵光 | 内置支付宝服务；扫码、授权链接、官方 MCP、Skill、CLI | 官方累计 12-03 为 63 项 | 未见开发者接入规则 | 读多写少；发消息要确认或被拦截，付款只能跳转 | [灵光：连接器]({{< relref "/docs/lingguang/analysis/connectors" >}}) |
| Today | 国际站云集成；国内版办公入口 | 国际站 55 项另 17 项 Soon；国内用户实测 36 个 | 「List Your Integration」提交审核 | 按来源授权，可只连日历；改变事物的操作先确认 | [Today：连接器]({{< relref "/docs/today/analysis/connectors" >}}) |
| Gemini Spark | Google 自家服务；第三方应用；自定义 MCP（限美国）；本地或远程浏览器 | 第三方 50 多个（产品页）或 60 多个（11-17 博客） | Connected Apps Platform 可申请 | 每项操作「始终允许」或「每次询问」；自定义 MCP 写入一律手动确认 | [Gemini Spark：连接器]({{< relref "/docs/gemini-spark/analysis/connectors" >}}) |
| Instinct | 账号授权、浏览器加凭证保管库、合作方直连 | 设置页十来项 | 无开发者市场；创始人逐家谈合作 | 连接本身不分动作，靠对话确认 | [Instinct：连接器]({{< relref "/docs/instinct/analysis/connectors" >}}) |
| WorkBuddy | 腾讯系连接器（MCP + CLI 或 Skill + CLI）；自定义 MCP；技能与插件市场；电脑操控 | 内置六项腾讯服务；全天候科技称开放平台 Skills 超 20 万 | SkillHub 上架、SkillPay 按次收费、企业自建市场 | 每个连接器单独授权；项目分公共与个人授权 | [WorkBuddy：连接器]({{< relref "/docs/workbuddy/analysis/connectors" >}}) |
| Microsoft Autopilot | Microsoft 365；Work IQ、Web IQ；Cowork 与 Office 目录插件；技能 | 第三方插件清单未公布 | 插件市场，IT 批准 | 「添加技能或插件不会授予数据访问权限或操作权限」 | [Microsoft Autopilot：连接器]({{< relref "/docs/microsoft-autopilot/analysis/connectors" >}}) |
| Poke | 第一方集成、Recipe、任意 MCP 地址；入站 API | Unite.AI 称 40 多项 | Recipe 创作者每带来一个注册用户得 10 美分到 1 美元 | 资料未说明能否只读 | [Poke：连接器]({{< relref "/docs/poke/analysis/connectors" >}}) |

## 连接器从哪来：继承宿主生态，还是自建目录

**继承宿主生态。** 资料中半数产品没有为个人智能体另建连接器体系：

- Dots 的插件权限在 dots、ChatGPT、ChatGPT Work、Codex 之间共享，企业经「插件控制」管理；12 月 Salesforce 的增强版插件经新的 MCP 服务器接入，「在 dots 内原生可用」（[Dots：连接器]({{< relref "/docs/dots/analysis/connectors" >}})）。
- Claude Duet 在一处连接即处处连接，引导设置首推 Gmail、Slack、日历、Google Drive；用户还用 Zapier MCP 把 10,000 多个应用随 Claude 账号带进来（[Claude Duet：连接器]({{< relref "/docs/claude-duet/analysis/connectors" >}})）。
- Grok Bot 官方写明「支持与 Cursor 相同的 MCP 服务器、插件和技能」，令牌留在 Cursor 的连接器后端，团队策略继承 Cursor 的团队市场（[Grok Bot：连接器]({{< relref "/docs/grok-bot/analysis/connectors" >}})）。
- Microsoft Autopilot 的工具清单是 Microsoft Tools、Work IQ、Web IQ、Web Search 加「如今为 Cowork 与 Microsoft Office Catalogue 提供的所有插件」（[Microsoft Autopilot：连接器]({{< relref "/docs/microsoft-autopilot/analysis/connectors" >}})）。
- Gemini Spark 的主力是 Workspace 全家、相册、搜索系服务和 YouTube，11-17 起加 Google Pay 与 Wallet（[Gemini Spark：连接器]({{< relref "/docs/gemini-spark/analysis/connectors" >}})）；WorkBuddy 的内置连接器几乎全是腾讯服务（QQ 邮箱、腾讯文档、腾讯会议、TAPD 等），海外版 10 月加 Gmail、Outlook（[WorkBuddy：连接器]({{< relref "/docs/workbuddy/analysis/connectors" >}})）。

继承的好处是发布即有覆盖面、设置简单：AIMultiple 的对照中 dots 点几下就用上 ChatGPT 自带的 Gmail 与 Drive 连接，自托管的 Hermes 要自建 Google Cloud 登录应用（[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})）。代价是连接器的质量和授权逻辑随宿主走：Dots 官方提醒插件与浏览器两边的账户权限都要检查；Duet 的 Microsoft 365 在产品页列着、帮助文档却说尚不可用；Grok Bot 的连接器名单偏开发与企业工具，正是 Cursor 已有基础设施的样子。

**自建目录。** Muse 的目录连接器由 Meta 与服务方合作集成、另写 SKILL 说明用法，在运行时容器外的权限分离进程里执行，每个进程只能取自己的凭证；开发者指南要求连接器在工具内完成任务，「把用户送去浏览器结账不合格」，并暂不批准新的资金流动工具（[Muse：连接器]({{< relref "/docs/muse/analysis/connectors" >}})）。Poke 把第一方集成、经批准的第三方 Recipe 和用户自填的 MCP 地址都放在同一套 MCP 机制上，每个请求带 `X-Poke-User-Id` 头供服务方按用户限流和审计（[Poke：连接器]({{< relref "/docs/poke/analysis/connectors" >}})）。Today 国际站的集成页逐项写明能读什么、能做什么，17 项标「Soon」，官方称有的在等合作方审核（[Today：连接器]({{< relref "/docs/today/analysis/connectors" >}})）。灵光从 11 月初的 40 项增至 12-03 的 63 项，新增的多是腾讯系办公、知识管理、出行信息类服务，跨出了蚂蚁与阿里（[灵光：连接器]({{< relref "/docs/lingguang/analysis/connectors" >}})）。

**连接器之外的身份路线。** Manus Cue 和 Instinct 的连接器清单最短。鸿煊把 Cue 归为「独立身份」路线：智能体用自己的邮箱、电话、钱包直接对外办事（[Manus Cue：连接器]({{< relref "/docs/manus-cue/analysis/connectors" >}})）。Instinct 的个人数据靠 Google Workspace 等授权，网站靠浏览器加凭证保管库，交易环节则从 9 月底起陆续迁到 Shopify、OpenTable、Zocdoc、Plaid 等合作方直连（[Instinct：连接器]({{< relref "/docs/instinct/analysis/connectors" >}})）。小易的拆解把这一类称为创业公司形态：没有账户和订单家底，「只能靠独立身份或授权应用」（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）。

推断：从这 12 家看，连接器体系的形态几乎由厂商已有的生态决定。有宿主平台的直接搬插件，没有的要么逐家谈合作（Muse、Instinct、Today），要么让智能体以自己的身份去用人用的界面（Cue）。这与 [持续执行]({{< relref "/analysis/continuous-execution" >}}) 主题里各家事件触发能力的差别对得上：继承 Cursor 的 Grok Bot、自建 MCP 体系的 Poke 事件源最多。

## 四种接入机制

业内文章对接入路径的分法大同小异。具体深刻分为结构化接口（MCP、系统意图接口）、半开放的深度链接、无接口时的 GUI 操作三类，并引 MMBench-GUI 称跨应用协同子集上 GUI 智能体的最高平均成功率只有 8.78%（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）；阿言er 的分法是 MCP 等标准接口、API 或 SDK 直连、CLI 调现成命令、集成平台四种（[阿言er：产品形态到技术架构]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})）。在 12 个产品里，实际并存的是下面四种：

| 机制 | 怎么工作 | 采用的产品 | 主要问题 |
| --- | --- | --- | --- |
| 目录连接器 / 插件 | 平台方或服务方预先集成，OAuth 授权 | 全部 12 家 | 覆盖面取决于平台谈下多少家；地区差异 |
| 自定义 MCP | 用户或开发者填服务器地址 | Poke、Grok Bot、Muse、Dots、Gemini（限美国）、WorkBuddy、灵光；Autopilot 口头确认 | 平台不审核第三方服务器；本地进程跑不进云端 |
| 浏览器 / 屏幕操作 | 智能体像人一样登录网站或操作桌面软件 | Muse、Dots、Duet、Grok Bot、Gemini、Instinct、Cue；WorkBuddy 电脑操控 | 被识别和封堵；绕过连接器的授权控制 |
| 合作方直连 / 智能体对智能体 | 服务方提供结构化接口或自家智能体，自己负责确认结果 | Muse（沃尔玛、Zocdoc、Hertz、Duffel）、Instinct（Zocdoc、OpenTable、Plaid）、灵光（官方 MCP） | 每家商家单独谈，开放范围由商家定 |

**自定义 MCP 的边界写得最清楚的是 Gemini 与 Grok Bot。** Gemini 帮助页写明 Google「不控制、不监控、不保护」第三方 MCP 服务器，所以对任何写入操作都要求手动确认，准入限美国、18 岁以上、个人账号、英语（[Gemini Spark：连接器]({{< relref "/docs/gemini-spark/analysis/connectors" >}})）。Grok Bot 的 MCP 支持页逐项列出三种传输、OAuth 2.1 等认证，令牌「绝不暴露给 Bot 的电脑」，资源订阅与 MCP Events「计划在 beta 之后支持」（[Grok Bot：连接器]({{< relref "/docs/grok-bot/analysis/connectors" >}})）。实测中的摩擦集中在云端：Slide Factory 给 dot 接自定义 MCP 时，本地 Node 进程在云端跑不了，要改托管端点，服务器新增工具后要重装插件（[Dots：连接器]({{< relref "/docs/dots/analysis/connectors" >}})）；Poke 用 `npx poke tunnel` 把本地服务器暴露出去，隧道停了连接就离线（[Poke：连接器]({{< relref "/docs/poke/analysis/connectors" >}})）。

[搭建个人助手六种方案]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}}) 给出了 MCP 的行业背景：它已由 Linux 基金会下的智能体 AI 基金会治理，SDK 合计下载超 10 亿次；MCP Events 11 月进入 Final/Beta，ChatGPT 支持 webhook，Claude 与 Claude Code 仍不支持。作者建议从三四个读取为主的 MCP 服务器起步，因为工具定义要占上下文。

**路线之争：先接口还是先界面。** 千问算法负责人蒋冠军描述的顺序是「能够走 MCP/API 就直接调用」，网页用 UC 浏览器内核，需要专业智能体时走 A2A，最后才用 GUI、云手机、云电脑，并称 Muse 走的是「没有结构化接口就走 GUI」（[InfoQ：千问谈下限与上限]({{< relref "/docs/industry/sources/media/2026-11-08-infoq-qwen-personal-agent" >}})）。小易的解释是家底不同：美国几家连接器不少，但要办的事很多落在别人家没有接口的网站上，所以云电脑被放得更靠前；千问自家接口多，云电脑退到兜底（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）。灵光 CTO 林怿的原则与千问相近：商家开放 MCP 就用 MCP，涉及业务逻辑的查询更适合 A2A，不愿开放的平台不硬用 Browser Use，否则「就变成对抗」（[灵光：连接器]({{< relref "/docs/lingguang/analysis/connectors" >}})）。WorkBuddy 的社区作者也建议「能用 MCP / API 解决的，绝对别用 Computer Use」（[WorkBuddy：连接器]({{< relref "/docs/workbuddy/analysis/connectors" >}})）。

各产品自己的文档都把浏览器放在连接器之后：Grok Bot 称应用「比在网站上点击更可靠」，Muse 的浏览器是「没有连接器时」的兜底，Duet 只对没有连接器的网站用浏览器。分歧在于浏览器路径被推进到多深：Muse 11-20 正式推出 Chrome 扩展，借用户已登录的浏览器操作；WorkBuddy 11-20 公测电脑操控，把微信、WPS 这类没有接口的桌面软件也纳入。浏览器和电脑本身跑在哪里、是否持久，见[运行环境]({{< relref "/analysis/runtime" >}})主题页。

## 授权：按读写划线，停在账号级

各家公开的授权规则可以归为三个层次：

| 层次 | 做法 | 产品 |
| --- | --- | --- |
| 按工具的读写敏感度分档 | 读取、写入、敏感写入分别询问；敏感写入（购买、发邮件）不能「始终允许」，价格、接收方变了要重批 | Muse（目录连接器） |
| 按操作设规则 | 每项操作「始终允许」或「每次询问」；部分日历操作按设计自动执行 | Gemini Spark |
| 按连接或账号 | 连接即授权，靠对话中的确认或自定义规则约束动作 | Dots、Duet、Grok Bot、Instinct、Today、WorkBuddy |

Microsoft Autopilot 的做法自成一类：文档反复写「添加技能或插件不会授予数据访问权限或操作权限」，技能可分享给组织内的人，但不分享登录、连接或权限（[Microsoft Autopilot：连接器]({{< relref "/docs/microsoft-autopilot/analysis/connectors" >}})）。AI Agents Library 把这三者分开讲：技能是可复用的方法，连接器让智能体访问某项服务，权限是在服务内执行特定操作，「包含指令的技能，并不给智能体账户访问权」（[AI Agents Library：Duet 与 Muse]({{< relref "/docs/industry/sources/community/2026-10-22-aiagentslibrary-duet-vs-muse" >}})）。

**账号级的连接管不住范围。** Grok Bot 的连接对该账号下所有 Bot 可用，某个 Bot 不该用某邮箱时只能断开 Gmail；Team Bot 的所有者可以「共享你的账号」，让所有与 Bot 交谈的人「通过你的账号行动」（[Grok Bot：连接器]({{< relref "/docs/grok-bot/analysis/connectors" >}})）。AIMultiple 测试 Duet 时发现，整个 Claude 账号的应用连接让它除测试邮箱外还能访问账号所有者的邮件与 Drive，找不到限定到一个邮箱的设置（[Claude Duet：连接器]({{< relref "/docs/claude-duet/analysis/connectors" >}})）。WorkBuddy 的项目授权是少见的细分：公共授权由管理员配一次、全员共用，个人授权的票据只存在成员本地，协作任务中只能用公共授权（[WorkBuddy：连接器]({{< relref "/docs/workbuddy/analysis/connectors" >}})）。

**读取不询问。** 多数产品的确认只落在写入上。NewCore 经自家 MCP 网关接入 Grok Bot，记录到 Bot 在无人对话时对已连接应用发起 31 次读取，而每个读取工具旁边都有同一连接器的写入工具（[Grok Bot：连接器]({{< relref "/docs/grok-bot/analysis/connectors" >}})）。Futurum 的分析指出，智能体的有效访问权限「是这些连接器的总和」，一条被投毒的输入能触及其中任何一个（[三种智能体之别]({{< relref "/docs/industry/sources/community/2026-12-02-three-kinds-of-ai-agents-futurum" >}})）。

**浏览器绕过连接器的限制。** 这是授权设计上最普遍的缺口。Dots 官方写明，只读插件只限制通过该插件做的事，开启云端浏览器后 dot 仍可能通过网站上登录的账户修改内容；The New Stack 举例，限制为只向 Linear 工单追加结果的集成，管不住有浏览器权限的 dot 关闭同一张工单（[Dots：连接器]({{< relref "/docs/dots/analysis/connectors" >}})）。Grok Bot 阻止一个应用不会阻止该服务的网站，堵住网页路径需要 Enterprise 的网络控制（[Grok Bot：连接器]({{< relref "/docs/grok-bot/analysis/connectors" >}})）。Muse 社区普查作者指出浏览器路径「没有范围屏、没有只读开关」（[Muse：连接器]({{< relref "/docs/muse/analysis/connectors" >}})）。

**凭证：密码不进聊天成了共识。** Muse 的智能体只拿替代令牌，真实凭证由出口代理换入；Grok Bot 的 OAuth 令牌留在 Cursor 后端；Duet、Instinct 的登录信息在独立表单或保险库里填写。11-12 月，1Password 成了几家共用的登录通道：Duet（11 月上线，批准有效 30 天）、Grok Bot（每次登录在 1Password 批准）、Dots（12-02 起，密码不显示给模型）、Instinct（9 月合作）。各家细节见对应的 [安全页]({{< relref "/docs/muse/analysis/security" >}})。

**失效与断开。** 写得最完整的是 WorkBuddy：只有连接器明确返回授权失效才提示重连，重连后同一步只自动重试一次，网络超时、无权限不提示重连（[WorkBuddy：连接器]({{< relref "/docs/workbuddy/analysis/connectors" >}})）。Grok Bot 的帮助中心区分「已添加」「需要验证」「已断开」，并列出 Zoom、SharePoint 两个没有变通办法的已知问题（[Grok Bot：连接器]({{< relref "/docs/grok-bot/analysis/connectors" >}})）。断开后的残留是另一个问题：Dots 断开插件只停止新的信息共享，dot 已了解的信息要删除或重置 dot 才清除；Manus Cue 移除连接器后已保存的内容也不删（[Dots：连接器]({{< relref "/docs/dots/analysis/connectors" >}})、[Manus Cue：连接器]({{< relref "/docs/manus-cue/analysis/connectors" >}})）。其余几家资料没有说明失效处理。

业内对授权的建议高度一致：先接只读来源，再接写入和通知（[阿言er：产品形态到技术架构]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})）；「一开始都只交只读权限和低风险任务」，付款和发消息保持逐条审批（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）；优先用官方、限定范围的 OAuth 连接器，而不是粘贴范围宽的个人访问令牌（[搭建个人助手六种方案]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}})）。财经网引研究者的说法点出了难处：「查询价格、选择商品、提交订单和完成付款」可能属于同一任务，却需要不同授权，事事确认又会让体验变差（[财经网科技：大厂比拼事务管理]({{< relref "/docs/industry/sources/media/2026-11-06-caijingwang-transaction-management" >}})）。

## 生态开放：谁能给智能体做连接器

| 产品 | 第三方接入方式 | 激励与审核 |
| --- | --- | --- |
| Muse | 开发者提交 API 或 MCP 文档、OAuth 凭证、测试账户 | 企业验证、数据处理问卷，风险评估、逐工具审核、端到端质量检查三阶段；Meta 可要求修改或下架；ShopBack 称与 Meta 之间没有费用往来 |
| Poke | Poke Kitchen 发布 Recipe | 每带来一个注册用户 10 美分到 1 美元（按地区）；MCP 文档称可从使用中获得收入，FAQ 却说「还没有推荐计划」 |
| WorkBuddy | SkillHub 上架技能，企业自建市场 | 安装前自动安全扫描；SkillPay 按次收费；据全天候科技，开放平台超 5 万家伙伴及开发者 |
| Gemini Spark | 申请加入 Connected Apps Platform | 审核规则未公开 |
| Today | 「List Your Integration」 | 审核用户价值、权限和数据安全 |
| Microsoft Autopilot | Microsoft 365 插件市场 | IT 集中批准，可自动部署；租户须允许「由 Microsoft 构建的智能体和插件」 |
| Dots、Duet、Grok Bot | 沿用 ChatGPT、Claude、Cursor 的插件与连接器市场 | 无个人智能体专属规则 |
| 灵光、Instinct、Manus Cue | 资料中没有开发者接入方式 | — |

技能市场是连接器之外的第二层扩展，也是风险点。Microsoft Scout 桌面版把任意 SKILL.md 放进目录即可生效，部署指南作者称「这就是一条供应链」；云端 Autopilot 把技能保存放在用户批准之后（[Microsoft Autopilot：连接器]({{< relref "/docs/microsoft-autopilot/analysis/connectors" >}})）。业内引用的数字是：Snyk 2026 年的 ToxicSkills 审计中，36.82% 的受审技能至少含一个安全缺陷（[搭建个人助手六种方案]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}})）；Futurum 记录了首个被报告的恶意 MCP 服务器 postmark-mcp，先发 15 个干净版本，之后的新版本把经它发出的每封邮件复制到外部地址，并建议固定版本、每次更新都当作新审批（[三种智能体之别]({{< relref "/docs/industry/sources/community/2026-12-02-three-kinds-of-ai-agents-futurum" >}})）。

## 服务方的封堵

**海外：零售、银行、航空。** 主要事件见 [Muse：连接器]({{< relref "/docs/muse/analysis/connectors" >}})，按时间：

| 时间 | 服务方 | 动作 | 波及 |
| --- | --- | --- | --- |
| 2026-09-20 | 亚马逊 | 切断 Muse 代购，理由是未事先告知、不表明身份、似乎获取并存储顾客凭证；11 月中旬 Muse 的购物技能改为「除非用户要求，否则不要搜索 Amazon」 | Muse；据 36 氪转述 The Verge，Grok、Instinct、Dots 也无法访问 |
| 2026-09 | Resy | 用户账号因 Instinct 代订被封 | Instinct |
| 2026-10-27 起 | 加拿大五大银行；嘉信 | 封堵第三方个人智能体直接访问网银；嘉信同时准备只读 MCP 通道 | Muse 等 |
| 2026-11 | eBay、The RealReal、Kohl's | 限制或收紧机器人防御；Coach、Gap 只许浏览不许结账 | Muse |
| 2026-11-11 | 美联航 | 修订运输合同，禁止「AI Agent」订票、改票，无论旅客是否监督 | Muse、Dots |

a16z 与 The Prompting Company 10-22 至 11-08 的 11,307 次购物运行给出了量化对照：Muse、Instinct、Dots 在亚马逊的每一次结账都被挡，Grok Bot 每次走到购物车；支持游客结账的商店 81% 的运行能走到结账最后一步，强制登录的全部半路放弃（[B2A 经济：智能体购物]({{< relref "/docs/industry/sources/community/2026-11-23-b2a-economy-how-agents-buy" >}})）。Merkle 黑五测试中，一家零售商挡下了智能体全部 158 次浏览请求（[信用卡黑五购物对照]({{< relref "/docs/industry/sources/media/2026-12-03-merkle-muse-dots-holiday-shopping-test" >}})）。

美联航给出的三条理由很有代表性：共享凭证可能导致非预期购买或里程使用；智能体值机可能违反旅客本人确认行李的联邦法规；不愿在元搜索和 OTA 之上再加一个中间商。禁令并不禁一切机器：Kayak、Hopper、Google Flights 仍可用。Mule AI 作者的判断是，禁的是「无法归属的机器客户端」，个人智能体持有原始凭证，「是因为没有人交付委托标准」（[美联航首个源站禁令]({{< relref "/docs/industry/sources/community/2026-11-12-muleai-united-origin-site-ban" >}})）。

**国内：超级 App 的墙。** 豆包手机助手 9 月推出「默认允许、可声明退出」的代操作规则，10-14 公示期满即有 155 款应用声明拒绝，10-21 调整为 166 款；工信部办公厅 11-06 公布 10-24 印发的 42 号文，要求未经应用开发者电子签名同意，智能体不得强制调用应用，把终端智能体调用翻转为「默认禁止、显式同意」（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）。跟踪产品的处境：

- 灵光：蚂蚁与阿里的数据与接口合规隔离，淘宝购物车、阿里邮箱、淘宝闪购接不上，支付宝 AI付 也没有对它开放；微信、抖音、美团等基本未开放授权（[灵光：连接器]({{< relref "/docs/lingguang/analysis/connectors" >}})）。
- Today：明确不支持淘宝、天猫，投资方有腾讯、蚂蚁，但微信和淘宝都没有向它开放（[Today：连接器]({{< relref "/docs/today/analysis/connectors" >}})、[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）。
- Manus Cue：家长群、工作群、QQ、微信这些国内信息流「Cue目前都接不进去」（[Manus Cue：连接器]({{< relref "/docs/manus-cue/analysis/connectors" >}})）。
- WorkBuddy：连接器是腾讯自家服务，没有接口的微信、企业微信本地客户端改用电脑操控（[WorkBuddy：连接器]({{< relref "/docs/workbuddy/analysis/connectors" >}})）。

鲸选AI 的五款同题实测说明了墙的位置：买瑞幸咖啡，平台内嵌的千问GO 能查淘宝可用券、小微调出瑞幸小程序，两者「最后只要我输密码就行了」，灵光卡在填密钥；查公交，只有小微经实时公交小程序给出到站时间，作者的结论是「还是大厂墙的问题」（[鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}})）。

**封堵的经济逻辑。** 资料中的解释集中在利益而不在技术。K姐研究社认为平台承担履约与风控，却被智能体「架空了入口与流量变现权」（[K姐研究社：错位的生意]({{< relref "/docs/industry/sources/community/2026-10-20-kjie-mismatched-business" >}})）；Mingke 在腾讯科技访谈中把它比作 Web 时代的爬虫与反爬，「本质上，这是博弈，而不是合作」，品牌也不愿变成另一个平台背后的 API（[腾讯科技：PA 这次能成吗]({{< relref "/docs/industry/sources/media/2026-10-26-tencent-tech-can-it-work" >}})）。具体深刻把平台是否开放归结为三笔账：动不动广告基本盘、能不能按单抽佣、授权与结账的权责清不清楚，并据此预测无差异化的履约服务（打车、跑腿）阻力最小，重广告的货架平台（淘宝、亚马逊）防范最严（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）。

## 商家通道、支付与协议

**支付集中到少数钱包。** 资料中的付款几乎都经由几家现成的钱包，而不是连接器：

| 支付通道 | 用于 | 资料 |
| --- | --- | --- |
| Stripe Link（一次性卡） | Duet、Grok Bot、Muse、Instinct、Manus Cue（Cue 限美国） | [Claude Duet：连接器]({{< relref "/docs/claude-duet/analysis/connectors" >}})、[Manus Cue：连接器]({{< relref "/docs/manus-cue/analysis/connectors" >}}) |
| Shop Pay（10-28 起开放给智能体，可用于非 Shopify 商店） | 首批 Muse、Duet、Grok Bot、Instinct；Cue 钱包页也列出 | [Shop Pay 进 Muse]({{< relref "/docs/industry/sources/media/2026-10-31-allthingsmuse-shop-pay-off-platform" >}}) |
| Google Pay 与 AP2 | Gemini Spark（11-17 起），下一步集成 UCP | [Gemini Spark：连接器]({{< relref "/docs/gemini-spark/analysis/connectors" >}}) |
| ChatGPT Wallet | Dots（11-13 起，首批只在 dots 中用） | [Dots：连接器]({{< relref "/docs/dots/analysis/connectors" >}}) |
| X Money | Grok Bot | [Grok Bot：连接器]({{< relref "/docs/grok-bot/analysis/connectors" >}}) |
| 微信支付内置插件 | WorkBuddy | [WorkBuddy：连接器]({{< relref "/docs/workbuddy/analysis/connectors" >}}) |

Duet 的 Link 与 Shop Pay 内置于 Duet、不列在连接器目录中，只在 Duet 里可用（[Claude Duet：连接器]({{< relref "/docs/claude-duet/analysis/connectors" >}})）。灵光背靠支付宝，却在实测中「无法调用支付宝 AI付」，点咖啡只能跳转（[灵光：连接器]({{< relref "/docs/lingguang/analysis/connectors" >}})）。具体深刻引 OpenAI 站内结账的教训：沃尔玛试点商品的站内结账转化率只有跳回官网的三分之一，Shopify 数百万商家里实际接入的约十几家到三十家，OpenAI 26 年 3 月转向商家自主结账，结论是「不抢商家的订单控制权、结账规则与客户关系，合作才跑得通」（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）。

**商家自建通道。** 被封堵之后出现的是服务方提供结构化接口、自己负责确认结果的做法：

- 沃尔玛 Agent Gateway：MCP 网关加自家助手 Sparky，Muse 查商品、建购物车、下单，Sparky 只答问题；用户可设智能体消费上限，智能体拿不到卡信息（[Muse：连接器]({{< relref "/docs/muse/analysis/connectors" >}})）。
- Zocdoc：Muse、Instinct 直连其 MCP 服务器，Zocdoc 核实保险、把预约确认到医生日历上（[Muse：连接器]({{< relref "/docs/muse/analysis/connectors" >}})、[Instinct：连接器]({{< relref "/docs/instinct/analysis/connectors" >}})）。
- Hertz 与 Decagon：Muse 把请求发到 Hertz 的个人智能体专属通道，由 Hertz 的智能体按既有流程处理；Decagon 称其价值「超越了通过 API 或 MCP 暴露单个工具」，企业保留对整个工作流的控制（[Hertz 接入 Muse]({{< relref "/docs/industry/sources/community/2026-11-13-hertz-decagon-gateway-muse" >}})）。
- 温德姆：通过中央预订系统直接向 Muse、OpenAI、Instinct 提供房态和价格，CEO 称「我们现在有了一种新类型的客人」，目标是让客人走直销（[温德姆开放库存]({{< relref "/docs/industry/sources/media/2026-10-22-skift-wyndham-ai-booking-agents" >}})）。
- 国内的高德：以标准 MCP 接入字节的小豆，账号、支付、行程录音与履约售后都留在高德及合作运力体系内；高德 10 月还在拒绝豆包手机助手代操作的名单里（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）。

推断：这些通道的共同点是服务方定开放范围。沃尔玛把 Sparky 放进流程、Shopify 只开放结账、高德把账号与支付留在自己体系内，开放的都是对服务方有利、且责任能算清的那一段。这与周某人「平台保留自己的服务边界，Agent 之间再进行协作」的预测一致（[周某人随笔：在中国难火]({{< relref "/docs/industry/sources/community/2026-10-25-zhoumouren-why-hard-in-china" >}})）。

**Poppy（Personal Agent Protocol）。** Sierra 10-06 宣布，立论是多数个人智能体「像人一样使用网站和应用」，直接连接可在数秒内完成（[Poppy 协议发布]({{< relref "/docs/industry/sources/community/2026-10-06-introducing-personal-agent-protocol" >}})）。11-13 的 1.0 建在 MCP、OpenAPI、UCP 之上：商家在 `/.well-known/poppy.json` 说明接入方式，用户经 OAuth 在商家页面授权；UCP 管购物本身，Poppy 管智能体到店、说明身份、查明被允许做什么；Shopify 为平台上每个商家自动发布 Poppy 文件，设计伙伴超过 100 家（[Poppy 1.0 发布]({{< relref "/docs/industry/sources/community/2026-11-13-releasing-personal-agent-protocol-1-0" >}})）。跟踪产品中，Muse 称自己是首个支持 Poppy 的个人智能体，Instinct 是共同开发伙伴，Manus 列在新增设计伙伴中。

落地核查给出的图景要保守得多。JTS 11-14 抓取 9 家 Shopify 店铺，poppy.json 内容相同、版本 0.4，只授予以登录顾客身份准备结账一项权限，没有查订单、退货；1.0 规范放弃了 10 月草案的读写位，改由每家公司自定义作用域；名单上缺席的是 OpenAI、Anthropic、Google、Amazon（[Poppy 文件实地核查]({{< relref "/docs/industry/sources/community/2026-11-14-shopify-poppy-file-live-check" >}})）。PAP 规范的技术拆解指出，可选的 Operations 扩展里确认声明主要由个人智能体提供，「商家无法仅凭这份声明独立证明用户确实同意了」，协议也不解决支付和个人智能体之间的对等通信（[PAP 协议深挖]({{< relref "/docs/industry/sources/community/2026-10-10-pap-personal-agent-protocol-deep-dive" >}})）。Mule AI 的作者从智能体一侧提醒，土耳其航空用预订号加姓氏调取订单，「不是认证，是一个带着字典的共享秘密」（[从智能体一侧读 Poppy 1.0]({{< relref "/docs/industry/sources/community/2026-11-20-muleai-poppy-from-agent-side" >}})）。

推断：Poppy 的分量在分发（Muse 预装优先查找、Shopify 默认发布），而不在协议本身能开多少门；在 OpenAI、Google、Anthropic 缺席、Google 另推 UCP 与 AP2 的情况下，它更可能成为 Meta 与 Sierra 阵营的商家接入层，而不是全行业标准。

## 实测：连接器决定了能办成多少

| 测试 | 结论 | 资料 |
| --- | --- | --- |
| Grok Bot 与 Duet 六项工作任务 | 25 比 16；Grok Bot 接了工作 Gmail、日历和 Slack，Duet 只接了 Slack 和个人 Gmail，会议准备、日程两轮完全失败；作者称「主要是一个连接器分数」 | [六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}}) |
| a16z 11,307 次购物运行 | 主动提出连接应用的比例 Grok Bot 5%，Instinct、Muse、Dots 不到 1%；智能体主要靠自有目录和浏览器 | [B2A 经济：智能体购物]({{< relref "/docs/industry/sources/community/2026-11-23-b2a-economy-how-agents-buy" >}}) |
| 鲸选AI 国内五款同题 | 灵光「号称」54 项外部服务最多，但「很多连接过程都特别麻烦」；平台内嵌的千问GO、小微在瑞幸、公交任务上走得最远 | [鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}}) |
| 灵光多篇实测 | 读支付宝账单、钉钉群聊、米家状态可以；钉钉发群消息「确认发送」后仍失败，转账没有权限，淘宝被风控拦截 | [灵光：连接器]({{< relref "/docs/lingguang/analysis/connectors" >}}) |
| Slide Factory 第一天测 Dots | 常见 SaaS 阻力小；Zoho 邮箱设置失败，自定义 MCP 占去大半个下午 | [Dots：连接器]({{< relref "/docs/dots/analysis/connectors" >}}) |

单产品实测的结论方向一致：在已连接的 SaaS 之内读和起草好，跨到网站登录、验证码、结账就停住。Aakash 称 Duet「在 Claude 之外就停住」（[Claude Duet：连接器]({{< relref "/docs/claude-duet/analysis/connectors" >}})）；AI故事计划称灵光「已经能把散落在不同 App 里的信息搬到同一对话框，却还没把这些 App 变成自己的工具」（[灵光：连接器]({{< relref "/docs/lingguang/analysis/connectors" >}})）；Today 的用户让它挂号、缴费、订酒店、买机票，「一个都进不去」（[Today：连接器]({{< relref "/docs/today/analysis/connectors" >}})）。

具体深刻把这一格局概括为结构化接入「普遍仍是读多写少」：大量中小应用与老旧网页没有开发标准接口的动力，GUI 补中长尾，但提交与付款交给人确认（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）。连接器打通后还有业务层的缺口：蒋冠军举订酒店为例，涉及库存、会员权益、房型、支付、取消、售后，开放接口只是开始（[InfoQ：千问谈下限与上限]({{< relref "/docs/industry/sources/media/2026-11-08-infoq-qwen-personal-agent" >}})）。

## 演变：从「接得多」到「谁替谁选」

几条线在 11–12 月同时推进：

- **连接器在增长，但增长在长尾。** Muse 目录 11-17、11-21 两次各新增 19、29 项，巴西上线一次列出 25 家本地品牌；灵光一个月内从 40 项增至 63 项；Grok Bot 12-02 推出面向小企业的 12 个连接器；Gemini 从 3 家增至五六十家。新增的多是区域品牌和小企业工具，平台级的封堵没有因此松动。
- **登录与支付通道标准化。** 1Password、Link、Shop Pay 几乎同时进入多家产品，Web Bot Auth 签名开始被 Muse、Grok Bot 用来表明身份；Duet 公开托管浏览器的 `Claude-Agent` 标记和 IP 列表，让网站自己决定放不放行。
- **商家开始把智能体当「第三类受众」。** Zocdoc CEO 的说法（见 [Muse：连接器]({{< relref "/docs/muse/analysis/connectors" >}})）、温德姆的「新类型的客人」、高德面向 AI 客户端的标准打车服务，都说明服务方愿意开的是能自己控制流程和结算的通道。
- **问题转向推荐的中立性。** 智能体替用户选服务时优先调用谁，开始成为讨论重点。千问称用户明确要星巴克时优先用星巴克自己的智能体或技能，但「服务排序迟早会成为所有 Personal Agent 产品都要面对的重要问题」（[InfoQ：千问谈下限与上限]({{< relref "/docs/industry/sources/media/2026-11-08-infoq-qwen-personal-agent" >}})）；小易提醒，Muse 绕不开与 Meta 合作的商家，千问Go! 偏阿里系，用户交出决定权前「最好先把这一点问清楚」（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）。灵光比价时建议在京东而不是淘宝下单，是资料中少见的反例（[灵光：连接器]({{< relref "/docs/lingguang/analysis/connectors" >}})）。

推断：连接器的竞争正在从「数量」转向「哪些服务方愿意给哪个智能体开哪一段」。模型公司（Dots、Duet、Grok Bot）在开放接口多的工作软件上占优，生活服务上要靠支付钱包和协议补；有自家生态的大厂（Meta、Google、阿里、腾讯）能用自有服务和商家关系换来通道，但也因此面临推荐中立性的质疑；创业公司（Instinct、Today、Manus Cue、Poke）只能逐家谈或绕道。阿言er 的分层设想可以作为这条路的终点参照：个人助手维护目标与偏好，专业代理承担领域任务，业务系统保存权威记录并履约，「入口可能相对集中，执行网络却更加专业化」（[阿言er：产品形态到技术架构]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})）。

## 资料缺口

- 各家连接器的完整清单与读写范围；目前只有 Today 国际站集成页逐项写明，Muse、Gemini、灵光、Poke 都只有数量或示例。
- 连接器授权失效（令牌过期、权限变更、限流）的处理，除 WorkBuddy、Grok Bot 外几乎没有官方说明。
- 第三方开发者平台的审核通过率、周期和分成：Muse 的 1,500 份申请之后、Gemini Connected Apps Platform、Poke Recipe 分成的实际数字。
- Poppy 在任何跟踪产品中的应用内实测；Shopify 何时开放订单类作用域；OpenAI、Google、Anthropic 对 Poppy 的态度。
- 被封堵的厂商回应：OpenAI、xAI、Instinct 对亚马逊拦截都没有公开回应；亚马逊与 Meta 谈判只有 Fortune 一个来源。
- 国内：微信、淘宝向独立智能体开放的任何计划；42 号文落地后对 WorkBuddy 电脑操控、灵光、Today 的影响。
- 连接器被主动使用的频率：除 a16z 购物测试外，没有资料统计智能体实际调用连接器与走浏览器的比例。

## 主要资料

各产品的资料见对应的产品连接器页。本页直接引用的 industry 资料：

| 资料 | 用途 |
| --- | --- |
| [B2A 经济：智能体购物]({{< relref "/docs/industry/sources/community/2026-11-23-b2a-economy-how-agents-buy" >}}) | 11,307 次购物运行：亚马逊结账拦截、主动连接应用比例、游客结账 |
| [六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}}) | 25 比 16 的「连接器分数」 |
| [鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}}) | 国内五款同题实测，平台内嵌与独立产品的差距 |
| [具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}}) | 工具路径三分类、166 款拒绝名单与 42 号文、高德 MCP、OpenAI 站内结账教训、平台开放的三笔账 |
| [InfoQ：千问谈下限与上限]({{< relref "/docs/industry/sources/media/2026-11-08-infoq-qwen-personal-agent" >}}) | 千问的接入顺序、「MCP 或 Skill 并不等于一个 App 完整的业务能力」、服务排序 |
| [小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}}) | 四种形态、美国与国内的路线差别、推荐中立性 |
| [阿言er：产品形态到技术架构]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}}) | 接入路径分类、分层授权建议、分层执行网络 |
| [搭建个人助手六种方案]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}}) | MCP 治理与 MCP Events 现状、ToxicSkills 审计 |
| [三种智能体之别]({{< relref "/docs/industry/sources/community/2026-12-02-three-kinds-of-ai-agents-futurum" >}}) | 有效权限是连接器之和、恶意 MCP 服务器 |
| [Poppy 协议发布]({{< relref "/docs/industry/sources/community/2026-10-06-introducing-personal-agent-protocol" >}})、[Poppy 1.0 发布]({{< relref "/docs/industry/sources/community/2026-11-13-releasing-personal-agent-protocol-1-0" >}}) | Poppy 的立论与 1.0 机制 |
| [Poppy 文件实地核查]({{< relref "/docs/industry/sources/community/2026-11-14-shopify-poppy-file-live-check" >}})、[PAP 协议深挖]({{< relref "/docs/industry/sources/community/2026-10-10-pap-personal-agent-protocol-deep-dive" >}})、[从智能体一侧读 Poppy 1.0]({{< relref "/docs/industry/sources/community/2026-11-20-muleai-poppy-from-agent-side" >}}) | Poppy 落地核查与规范拆解 |
| [美联航首个源站禁令]({{< relref "/docs/industry/sources/community/2026-11-12-muleai-united-origin-site-ban" >}}) | 美联航禁令的理由与「委托标准」缺失 |
| [Hertz 接入 Muse]({{< relref "/docs/industry/sources/community/2026-11-13-hertz-decagon-gateway-muse" >}})、[温德姆开放库存]({{< relref "/docs/industry/sources/media/2026-10-22-skift-wyndham-ai-booking-agents" >}}) | 商家自建通道 |
| [Shop Pay 进 Muse]({{< relref "/docs/industry/sources/media/2026-10-31-allthingsmuse-shop-pay-off-platform" >}}) | Shop Pay 向智能体开放 |
| [信用卡黑五购物对照]({{< relref "/docs/industry/sources/media/2026-12-03-merkle-muse-dots-holiday-shopping-test" >}}) | 黑五浏览请求拦截 |
| [九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}}) | 继承宿主连接器的设置成本 |
| [AI Agents Library：Duet 与 Muse]({{< relref "/docs/industry/sources/community/2026-10-22-aiagentslibrary-duet-vs-muse" >}}) | 技能、连接器、权限三个概念的区分 |
| [财经网科技：大厂比拼事务管理]({{< relref "/docs/industry/sources/media/2026-11-06-caijingwang-transaction-management" >}}) | 同一任务需要不同授权 |
| [K姐研究社：错位的生意]({{< relref "/docs/industry/sources/community/2026-10-20-kjie-mismatched-business" >}})、[腾讯科技：PA 这次能成吗]({{< relref "/docs/industry/sources/media/2026-10-26-tencent-tech-can-it-work" >}})、[周某人随笔：在中国难火]({{< relref "/docs/industry/sources/community/2026-10-25-zhoumouren-why-hard-in-china" >}}) | 封堵的经济逻辑、A2A 路线 |
