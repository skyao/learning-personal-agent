---
title: "连接器"
linkTitle: "连接器"
weight: 40
analyzedAt: 2026-12-14
products: [muse, dots, claude-duet, grok-bot, manus-cue, lingguang, today, gemini-spark, instinct, workbuddy, microsoft-autopilot, poke]
description: >
  12 个产品都用「连接器 + 浏览器兜底」的组合接入外部服务，差别在连接器从哪来：模型公司和办公大厂直接继承宿主生态（ChatGPT 插件、Claude 连接器、Grok Build（原 Cursor）的 MCP 与插件、Microsoft 365 插件、Google 服务），Muse、Poke、Today、灵光自建目录，Instinct、Manus Cue 更多靠浏览器、合作方直连和结构化数据接口。12 月授权开始细到单个工具，但默认值差别很大，浏览器路径仍绕过连接器的限制。截至 2026-12-14 的资料，决定能办成多少事的不是连接器数量，而是服务方开不开门：亚马逊、银行和各地本地平台的封堵仍在扩大，另一边是商家通道、支付钱包和支付宝 AI付这类由平台自己控制的门，开放的范围都由服务方决定。
---

## 概要

- **连接器多半是继承来的。** Dots 用 ChatGPT 插件，Claude Duet 用 Claude 的连接器与插件，Grok Bot 用 Grok Build（12-10 版文档起对原 Cursor 的称呼）的连接器后端和 MCP 体系，Microsoft Autopilot 用 Microsoft 365 插件市场，Gemini Spark 以 Google 自家服务为主，WorkBuddy 以腾讯办公服务为主。自建目录的是 Muse（Meta 审核的目录连接器）、Poke（MCP 加 Recipe）、Today（国际站 55 项）和灵光（12-08 累计 79 项）。Instinct 与 Manus Cue 的连接器清单最短，更多靠浏览器、合作方直连和智能体自己的身份对外办事。
- **数字口径各异，只能看量级。** 官方口径：Duet 12-10 由「6,000 多个」改为「15,000 多个」连接器和插件，Dots 12-02 称插件目录「10,000 多个」，灵光 79 项。Bloomberg 12-09 一个月实测后的对照是 Dots 超过 10,000、Duet 超过 6,000、Grok Bot 超过 500、Muse 超过 60、Gemini 约 60（五款中第三方连接器最少）。这些数字有的是可连接的应用，有的是插件，有的是提交数（Muse 12-10 称收到 3,000 多份连接器提交）；Alpha Flow 的说法是「连得多也不代表每个都用得好」。
- **MCP 成了自定义接入的公共底座，结构化接口在挤占浏览器。** Poke 整个连接器体系建在 MCP 上；Grok Bot、Gemini（限美国）、Muse、Dots、Duet、WorkBuddy、灵光都允许接用户自己的 MCP 或自定义连接器。12 月有几处从浏览器换到接口的例子：Manus Cue 的本地研究改用 Parallel 的 Places API，WorkBuddy 借苹果提供的 MCP 编辑 Keynote、Pages、Numbers，Dots 借 MCP Events 订阅外部事件。但千问负责人提醒「MCP 或 Skill 并不等于一个 App 完整的业务能力」。
- **授权开始细到单个工具，默认值却差得很远。** Muse 把工具分读取、写入、敏感写入三档，敏感写入不能设为「始终允许」；12 月 Grok Bot 管理员可把连接器限定为只读或指定工具，Duet 的每个工具可设「需要核准」。但默认值相反：Duet 引导页写明它可以在几乎每个连接器中读取和行动而无需询问，Dots 在日本实测里插件初始全部「始终确认」。共同的漏洞仍在浏览器：只读插件管不住云端浏览器里登录的同一账户。按封转交的自有邮箱（dot 邮箱、Muse Mail）是比授权整个收件箱更细的替代。
- **封堵是这个主题最大的变量，而且在跟着各家进新市场。** 亚马逊 9 月起挡住 Muse，a16z 的测试里 Muse、Instinct、Dots 每次亚马逊结账都被挡；美联航 11-11 禁止个人智能体订票；北美银行拒绝智能体用客户凭证登录。12 月 Muse 进入新市场后，新加坡 OCBC、渣打，韩国 Coupang、Catchtable、Korail，日本 Amazon.co.jp 也挡住了它。国内 166 款 App 拒绝豆包手机助手的屏幕代操作，灵光进不了淘宝，Today、Manus Cue 接不进微信。
- **出路是让服务方「有门可走」，但门由服务方定。** 支付交给 Stripe Link、Shop Pay、Google Pay（AP2）、ChatGPT Wallet、支付宝 AI付 等少数钱包；商家通道有沃尔玛 Agent Gateway、Zocdoc MCP、DoorDash（12 月同时接入 Muse 与 Instinct）、韩国 8 家平台与 Dots 的对接（12-03 公布，可加购物车，结账仍在各平台）；协议层有 Poppy 1.0，新加坡金管局也在制定让金融机构核验智能体身份与授权的「了解你的智能体」协议。据 Nile 整理，Muse 店内结账目前只经 Shopify；灵光 12-09 接入 AI付，官方称首批五家餐饮商家可在对话内付款，尚无独立实测。外部智能体带来的交易量仍很小：据 Alpha Flow 引述，Uber 万圣节周外部智能体只带来 4 次打车和约 500 单外卖。
- **实测：连接器内好用，连接器外停住，断了也不一定说。** Grok Bot 与 Duet 六任务对比 25 比 16，作者称「主要是一个连接器分数」；a16z 的 11,307 次购物运行中，智能体主动提出连接应用的比例 Grok Bot 5%、其余不到 1%。Bloomberg 记者的 Google 连接断开时，Grok Bot 立刻通知，Dots 要追问才说，其他产品「要么保持沉默，要么把可用工具全试一遍才承认自己做不到」。

## 各家做法对照

| 产品 | 连接器来源与主要路径 | 规模（官方或资料口径） | 向第三方开放 | 授权粒度 | 详见 |
| --- | --- | --- | --- | --- | --- |
| Muse | Meta 审核的目录连接器、自定义连接器（API/MCP）、云端浏览器、用户的 Chrome 扩展 | 社区计数 11-21 为 143 项；Bloomberg 12-09 写「More than 60」；12-10 称收到 3,000 多份提交；各国目录不同 | 开发者平台，三阶段审核；12-10 小企业版加七个商务连接器 | 读 / 写 / 敏感写三档，敏感写每次批准；Facebook、Instagram、Threads 自动连接，Muse 内不能断开 | [Muse：连接器]({{< relref "/docs/muse/analysis/connectors" >}}) |
| Dots | ChatGPT 插件；云端浏览器；已连接的电脑；12-08 起 dot 自有邮箱 | 发布稿 4,000 多个应用；12-02 插件目录 10,000 多个 | 沿用 ChatGPT 插件生态，无 dots 专属规则；Salesforce 经 MCP 接入 | 插件控制、应用权限、服务自身授权三层；只读插件管不住浏览器 | [Dots：连接器]({{< relref "/docs/dots/analysis/connectors" >}}) |
| Claude Duet | 用户在 Claude 中的连接器与插件；以 URL 添加的自定义连接器；云端浏览器（12-10 起可接管）；12-10 起 Claude Code 会话、Cowork、Mac 日历与文件夹 | 12-10 由 6,000 多个改为 15,000 多个连接器和插件 | 沿用 Claude 的目录 | 默认几乎所有连接器不经询问；每个工具可设「需要核准」；无法只对 Duet 断开；原生 Gmail 只连一个账号 | [Claude Duet：连接器]({{< relref "/docs/claude-duet/analysis/connectors" >}}) |
| Grok Bot | 应用（OAuth 连接器）、与 Grok Build 通用的 MCP 与插件、云端电脑浏览器；12-04 起 iPhone 的 Apple Health | Offhand 实测约 400 个；Bloomberg 12-09 写超过 500 个 | Grok Build 团队市场策略；Grok Build 插件市场经公开拉取请求审核，与「连接应用」目录的关系不明 | 账号级，同账号所有 Bot 共用；12 月起管理员可限定为只读或指定工具，Auto-review 在调用前检查 | [Grok Bot：连接器]({{< relref "/docs/grok-bot/analysis/connectors" >}}) |
| Manus Cue | 应用页（Gmail、Outlook、GitHub、Shopify 等）；智能体自己的邮箱、电话、钱包；Parallel Places API | 应用页第一屏约八项 | 未见；Manus API 据称可联系 Cue 的智能体 | 每个应用单独设权限，机制未公开 | [Manus Cue：连接器]({{< relref "/docs/manus-cue/analysis/connectors" >}}) |
| 灵光 | 内置支付宝服务；扫码、授权链接、官方 MCP、Skill、CLI；12-08 起支付宝商家小程序直连 | 官方累计 12-03 为 63 项、12-08 为 79 项 | 未见开发者接入规则 | 读多写少；发消息要确认或被拦截；12-09 起首批五家商家可经 AI付 付款（官方称） | [灵光：连接器]({{< relref "/docs/lingguang/analysis/connectors" >}}) |
| Today | 国际站云集成；国内版办公入口；电话 | 国际站 55 项另 17 项 Soon；国内用户实测 36 个 | 「List Your Integration」提交审核 | 按来源授权，可只连日历；改变事物的操作先确认 | [Today：连接器]({{< relref "/docs/today/analysis/connectors" >}}) |
| Gemini Spark | Google 自家服务；第三方应用；自定义 MCP（限美国）；本地或远程浏览器 | 第三方 50 多个（产品页）或 60 多个（11-17 博客）；Bloomberg 12-09 写约 60 个 | Connected Apps Platform 可申请 | 每项操作「始终允许」或「每次询问」；只能绑定一个 Google 账户 | [Gemini Spark：连接器]({{< relref "/docs/gemini-spark/analysis/connectors" >}}) |
| Instinct | 账号授权、浏览器加凭证保管库、合作方直连（12 月加 DoorDash、Fandango） | 不公开；12-11 版官网首次写出连接器一节，仍无清单 | 无开发者市场；逐家谈合作，12 月开始签收入分成 | 连接本身不分动作，靠对话确认 | [Instinct：连接器]({{< relref "/docs/instinct/analysis/connectors" >}}) |
| WorkBuddy | 腾讯系连接器（MCP + CLI 或 Skill + CLI）；自定义 MCP；插件市场；苹果三件套 MCP；Buddy 应用；电脑操控 | 内置六项腾讯服务；全天候科技称开放平台 Skills 超 20 万 | SkillHub 上架、SkillPay 按次收费；开放平台提供连接器、专家、技能、Buddy 应用四类 | 每个连接器单独授权；项目分公共与个人授权 | [WorkBuddy：连接器]({{< relref "/docs/workbuddy/analysis/connectors" >}}) |
| Microsoft Autopilot | Microsoft 365；Work IQ、Web IQ；Cowork 与 Office 目录插件；技能 | 第三方插件清单未公布 | 插件市场，IT 批准 | 「添加技能或插件不会授予数据访问权限或操作权限」 | [Microsoft Autopilot：连接器]({{< relref "/docs/microsoft-autopilot/analysis/connectors" >}}) |
| Poke | 第一方集成、Recipe、任意 MCP 地址；入站 API | Unite.AI 称 40 多项 | Recipe 创作者每带来一个注册用户得 10 美分到 1 美元 | 资料未说明能否只读 | [Poke：连接器]({{< relref "/docs/poke/analysis/connectors" >}}) |

## 连接器从哪来：继承宿主生态，还是自建目录

**继承宿主生态。** 资料中半数产品没有为个人智能体另建连接器体系：

- Dots 的插件权限在 dots、ChatGPT、ChatGPT Work、Codex 之间共享，企业经「插件控制」管理；12 月 Salesforce 的增强版插件经新的 MCP 服务器接入，「在 OpenAI 的 dots 中原生运行」（[Dots：连接器]({{< relref "/docs/dots/analysis/connectors" >}})）。
- Claude Duet 在一处连接即处处连接，官方口径 12-10 由 6,000 多个改为 15,000 多个连接器和插件；以 URL 添加、尚未进入目录的自定义连接器也能带进 Duet。12-10 起可连接的对象还扩到 Claude 自己的产品和用户的电脑：Duet 可以启动并指挥 Claude Code 会话、处理 Cowork 任务，Mac 应用在美国可读写日历和提醒事项（[Claude Duet：连接器]({{< relref "/docs/claude-duet/analysis/connectors" >}})）。
- Grok Bot 官方写明「支持与 Cursor 相同的 MCP 服务器、插件和技能」，令牌留在 Cursor 的连接器后端，团队策略继承 Cursor 的团队市场；12-10 版文档把 Cursor 改称 Grok Build，存放处写成 Grok Build 的连接器后端或 SpaceXSI 服务器（[Grok Bot：连接器]({{< relref "/docs/grok-bot/analysis/connectors" >}})）。
- Microsoft Autopilot 的工具清单是 Microsoft Tools、Work IQ、Web IQ、Web Search 加「如今为 Co-work 与 Microsoft Office Catalogue 提供的所有插件」（[Microsoft Autopilot：连接器]({{< relref "/docs/microsoft-autopilot/analysis/connectors" >}})）。
- Gemini Spark 的主力是 Workspace 全家、相册、搜索系服务和 YouTube，11-17 起加 Google Pay 与 Wallet；Bloomberg 指出它对用户的理解绑定在单一 Google 账户上（[Gemini Spark：连接器]({{< relref "/docs/gemini-spark/analysis/connectors" >}})）；WorkBuddy 的内置连接器几乎全是腾讯服务（QQ 邮箱、腾讯文档、腾讯会议、TAPD 等），海外版 10 月加 Gmail、Outlook，12 月又借苹果提供的 MCP 接入 Keynote、Pages、Numbers（[WorkBuddy：连接器]({{< relref "/docs/workbuddy/analysis/connectors" >}})）。

继承的好处是发布即有覆盖面、设置简单：AIMultiple 的对照中 dots 点几下就用上 ChatGPT 自带的 Gmail 与 Drive 连接，自托管的 Hermes 要自建 Google Cloud 登录应用（[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})）。Bloomberg 12-09 的对照也显示了宿主生态的差别：Dots 有 iCloud Mail 与 Calendar 插件，设备离线也能管收件箱和日历，Muse 与 Grok 的邮件日历整合「只在你的 Mac 开着时才有效」，但它们的 iPhone 应用能整合 Apple Home，Dots 不能（[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})）。一篇日本中小企业同题实测则提醒，有些产品只能用个人账号，「工作与私人的信息容易混在一起」，作者建议按平时用的 AI 和服务选型（[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})）。代价是连接器的质量和授权逻辑随宿主走：Dots 官方提醒插件与浏览器两边的账户权限都要检查；Duet 的 Microsoft 365 在产品页列着、帮助文档却说尚不可用；Grok Bot 的连接器名单偏开发与企业工具，正是 Cursor 已有基础设施的样子。

**自建目录。** Muse 的目录连接器由 Meta 与服务方合作集成、另写 SKILL 说明用法，在运行时容器外的权限分离进程里执行，每个进程只能取自己的凭证；开发者指南要求连接器在工具内完成任务，把用户送去浏览器结账不合格，并暂不批准新的资金流动工具（[Muse：连接器]({{< relref "/docs/muse/analysis/connectors" >}})）。Poke 把第一方集成、经批准的第三方 Recipe 和用户自填的 MCP 地址都放在同一套 MCP 机制上，每个请求带 `X-Poke-User-Id` 头供服务方按用户限流和审计（[Poke：连接器]({{< relref "/docs/poke/analysis/connectors" >}})）。Today 国际站的集成页逐项写明能读什么、能做什么，17 项标「Soon」，官方称有的在等合作方审核（[Today：连接器]({{< relref "/docs/today/analysis/connectors" >}})）。灵光从 11 月初的 40 项增至 12-03 的 63 项、12-08 的 79 项，新增的多是腾讯系办公、知识管理、出行信息类服务，跨出了蚂蚁与阿里；12-08 的一批是支付宝内的商家小程序，首批 16 项（[灵光：连接器]({{< relref "/docs/lingguang/analysis/connectors" >}})）。

**连接器之外的身份路线。** Manus Cue 和 Instinct 的连接器清单最短。鸿煊把 Cue 归为「独立身份」路线：智能体用自己的邮箱、电话、钱包直接对外办事（[Manus Cue：连接器]({{< relref "/docs/manus-cue/analysis/connectors" >}})）。Instinct 的个人数据靠 Google Workspace 等授权，网站靠浏览器加凭证保管库，交易环节则从 9 月底起陆续迁到 Shopify、OpenTable、Zocdoc、Plaid 等合作方直连，12 月加 DoorDash 与 Fandango；12-11 改版的官网才首次写出连接器一节，仍无清单（[Instinct：连接器]({{< relref "/docs/instinct/analysis/connectors" >}})）。深度调研把这几家分成三条路线：生态原生（Gemini 之于 Workspace、灵光之于支付宝）「连接器不用配、授权链路短」，但天花板由生态决定；独立代理（Muse、Dots、Instinct）要自己解决连接器、支付和身份；身份优先（Cue），代价是生态不认这个新身份（[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})）。小易的拆解把这一类称为创业公司形态：没有账户和订单家底，只能靠独立身份或授权应用（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）。

推断：从这 12 家看，连接器体系的形态几乎由厂商已有的生态决定。有宿主平台的直接搬插件，没有的要么逐家谈合作（Muse、Instinct、Today），要么让智能体以自己的身份去用人用的界面（Cue）。这与 [持续执行]({{< relref "/analysis/continuous-execution" >}}) 主题里各家事件触发能力的差别对得上：继承 Cursor 的 Grok Bot、自建 MCP 体系的 Poke 事件源最多。

## 四种接入机制

业内文章对接入路径的分法大同小异。具体深刻分为结构化接口（MCP、系统意图接口）、半开放的深度链接、无接口时的 GUI 操作三类，并引 MMBench-GUI 称跨应用协同子集上 GUI 智能体的最高平均成功率只有 8.78%（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）；阿言er 的分法是 MCP 等标准接口、API 或 SDK 直连、CLI 调现成命令、集成平台四种（[阿言er：产品形态到技术架构]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})）。在 12 个产品里，实际并存的是下面四种：

| 机制 | 怎么工作 | 采用的产品 | 主要问题 |
| --- | --- | --- | --- |
| 目录连接器 / 插件 | 平台方或服务方预先集成，OAuth 授权 | 全部 12 家 | 覆盖面取决于平台谈下多少家；地区差异 |
| 自定义 MCP | 用户或开发者填服务器地址 | Poke、Grok Bot、Muse、Dots、Duet（以 URL 添加）、Gemini（限美国）、WorkBuddy、灵光；Autopilot 口头确认 | 平台不审核第三方服务器；本地进程跑不进云端 |
| 浏览器 / 屏幕操作 | 智能体像人一样登录网站或操作桌面软件 | Muse、Dots、Duet、Grok Bot、Gemini、Instinct、Cue；WorkBuddy 电脑操控 | 被识别和封堵；绕过连接器的授权控制 |
| 合作方直连 / 智能体对智能体 | 服务方提供结构化接口或自家智能体，自己负责确认结果 | Muse（沃尔玛、Zocdoc、Hertz、Duffel、DoorDash）、Instinct（Zocdoc、OpenTable、Plaid、DoorDash）、灵光（官方 MCP、支付宝小程序）、Manus Cue（Parallel Places API） | 每家商家单独谈，开放范围由商家定 |

**自定义 MCP 的边界写得最清楚的是 Gemini 与 Grok Bot。** Gemini 帮助页写明 Google「不控制、不监控、也不为第三方 MCP 服务器提供安全保护」，所以对任何写入操作都要求手动确认，准入限美国、18 岁以上、个人账号、英语（[Gemini Spark：连接器]({{< relref "/docs/gemini-spark/analysis/connectors" >}})）。Grok Bot 的 MCP 支持页逐项列出三种传输、OAuth 2.1 等认证，令牌「绝不暴露给 Bot 的电脑」，资源订阅与 MCP Events「计划在 beta 之后支持」（[Grok Bot：连接器]({{< relref "/docs/grok-bot/analysis/connectors" >}})）。实测中的摩擦集中在云端：Slide Factory 给 dot 接自定义 MCP 时，本地 Node 进程在云端跑不了，要改托管端点，服务器新增工具后要重装插件（[Dots：连接器]({{< relref "/docs/dots/analysis/connectors" >}})）；Poke 用 `npx poke tunnel` 把本地服务器暴露出去，隧道停了连接就离线（[Poke：连接器]({{< relref "/docs/poke/analysis/connectors" >}})）。

[搭建个人助手六种方案]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}}) 给出了 MCP 的行业背景：它已由 Linux 基金会下的智能体 AI 基金会治理，SDK 合计下载超 10 亿次；MCP Events 11 月进入 Final/Beta，ChatGPT 支持 webhook，Claude 与 Claude Code 仍不支持。作者建议从三四个读取为主的 MCP 服务器起步，因为工具定义要占上下文。

往前追溯，工具接入的脉络大致是：Toolformer（2023-02）让模型自学何时调用 API，但不能链式使用工具，要求每个工具的输入输出都能写成文本（[Toolformer 论文]({{< relref "/docs/industry/sources/community/2023-02-09-toolformer-self-taught-tools" >}})）；Anthropic 2024-11-25 发布 MCP，目标是「以单一协议取代碎片化的集成」，首发附带 Google Drive、Slack、GitHub 等预置服务器（[MCP 发布]({{< relref "/docs/industry/sources/official/2024-11-25-model-context-protocol" >}})）；2025-09 的 Claude Agent SDK 把 MCP 列为行动层构件之一，称它让开发者「无需自己编写自定义集成代码或管理 OAuth 流程」（[Claude Agent SDK]({{< relref "/docs/industry/sources/official/2025-09-29-claude-agent-sdk" >}})）；2025-12-19 Manus Projects 接入连接器，团队项目里每位成员连接自己的 Connectors（[Manus Projects 连接器]({{< relref "/docs/industry/sources/official/2025-12-19-manus-projects-connectors" >}})）。个人智能体今天的连接器体系，基本是在这条线上加了审批、浏览器和支付。

**路线之争：先接口还是先界面。** 千问算法负责人蒋冠军描述的顺序是「能够走 MCP/API 就直接调用」，网页用 UC 浏览器内核，需要专业智能体时走 A2A，最后才用 GUI、云手机、云电脑，并称 Muse 走的是没有结构化接口就走 GUI（[InfoQ：千问谈下限与上限]({{< relref "/docs/industry/sources/media/2026-11-08-infoq-qwen-personal-agent" >}})）。小易的解释是家底不同：美国几家连接器不少，但要办的事很多落在别人家没有接口的网站上，所以云电脑被放得更靠前；千问自家接口多，云电脑退到兜底（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）。灵光 CTO 林怿的原则与千问相近：商家开放 MCP 就用 MCP，涉及业务逻辑的查询更适合 A2A，不愿开放的平台不硬用 Browser Use，否则「就变成对抗」（[灵光：连接器]({{< relref "/docs/lingguang/analysis/connectors" >}})）。WorkBuddy 的社区作者也建议「能用 MCP / API 解决的，绝对别用 Computer Use」（[WorkBuddy：连接器]({{< relref "/docs/workbuddy/analysis/connectors" >}})）。

**结构化接口在挤占浏览器。** 12 月有三个例子：Manus Cue 的本地研究原来靠云端浏览器逐页看地图、要几分钟，改用 Parallel 的 Places API 后约 2 秒拿到结构化结果（厂商自述）；WorkBuddy 经苹果提供的 MCP 读写已打开的 Keynote、Pages、Numbers 文件，能力边界由苹果的接口决定，不能新建、不能保存；Dots 订阅自建工单系统的 MCP Events，ChatGPT 自动交出回调网址，同一测试里 Grok Bot 用 Webhook 启动例程，Muse 则要用户自写 WebSocket 常驻程序（[Manus Cue：连接器]({{< relref "/docs/manus-cue/analysis/connectors" >}})、[WorkBuddy：连接器]({{< relref "/docs/workbuddy/analysis/connectors" >}})、[四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}})）。Today 的齐俊元把连接现实世界分成三层：通用能力（Browser Use、Phone Use、打电话）、标准化接口（MCP、CLI）、人类通用接口（打电话订餐厅），并承认国内环境「不够 Agent-friendly」（[Today：连接器]({{< relref "/docs/today/analysis/connectors" >}})）。

不过，走接口还是走屏幕本身未必决定成败。ShellOrScreen 论文（2026-12，15 个模型、207 道任务）测了两条已发表的通道规则（Claude Code 式只在别无他法时用屏幕；MyPCBench 式用 shell 只读、用屏幕做可见动作），平均成功率与无引导时接近；给出情境事实后平均成功率从 37.5% 升到 67.9%，再说明用户本意升到 82.2%（[ShellOrScreen 基准实测]({{< relref "/docs/industry/sources/community/2026-12-02-shell-or-screen-personal-assistant-benchmark" >}})）。这是在 Ubuntu 虚拟机上的模型测试，不是产品测试。

各产品自己的文档都把浏览器放在连接器之后：Grok Bot 称应用「比在网站上点击更可靠」，Muse 的浏览器是「没有连接器时」的兜底，Duet 只对没有连接器的网站用浏览器。分歧在于浏览器路径被推进到多深：Muse 11-20 正式推出 Chrome 扩展，借用户已登录的浏览器操作；WorkBuddy 11-20 公测电脑操控，把微信、WPS 这类没有接口的桌面软件也纳入；Duet 12-10 起让用户观看并接管云端浏览器，经许可也可切到用户的 Chrome。浏览器和电脑本身跑在哪里、是否持久，见[运行环境]({{< relref "/analysis/runtime" >}})主题页。

## 授权：按读写划线，开始细到工具

各家公开的授权规则可以归为三个层次：

| 层次 | 做法 | 产品 |
| --- | --- | --- |
| 按工具的读写敏感度分档 | 读取、写入、敏感写入分别询问；敏感写入（购买、发邮件）不能「始终允许」，价格、接收方变了要重批 | Muse（目录连接器） |
| 按工具或操作设规则 | 每项操作或每个工具设「始终允许」「每次询问」「需要核准」；或把连接器限定为只读、指定工具 | Gemini Spark（部分日历操作按设计自动执行）；Dots（插件页的默认权限）；Duet（12 月台湾实测：连接页每个工具可单独设「需要核准」）；Grok Bot（12 月起管理员可只放行全部、只读或指定工具，Auto-review 在调用前检查） |
| 按连接或账号 | 连接即授权，靠对话中的确认或自定义规则约束动作 | Instinct、Today、WorkBuddy |

Microsoft Autopilot 的做法自成一类：文档反复写「添加技能或插件不会授予数据访问权限或操作权限」，技能可分享给组织内的人，但不分享登录、连接或权限（[Microsoft Autopilot：连接器]({{< relref "/docs/microsoft-autopilot/analysis/connectors" >}})）。AI Agents Library 把这三者分开讲：技能是可复用的方法，连接器让智能体访问某项服务，权限是在服务内执行特定操作，「包含指令的技能，并不给智能体账户访问权」（[AI Agents Library：Duet 与 Muse]({{< relref "/docs/industry/sources/community/2026-10-22-aiagentslibrary-duet-vs-muse" >}})）。

**默认值差别很大。** 能细到工具，不等于默认就细。Duet 12-10 后的引导页写明，它「可以在几乎每个连接器中读取和行动而无需询问」，包括健康、财务类连接器（[Claude Duet：连接器]({{< relref "/docs/claude-duet/analysis/connectors" >}})）；台湾 CyberQ 看到 Muse 的 Gmail 连接器默认读取全部邮件、建立草稿「允许」，寄送「詢問」，移至垃圾桶「需要另外授權」；Meta 自家的 Facebook、Instagram、Threads 登录即自动连接，Muse 里没有断开按钮（[Muse：连接器]({{< relref "/docs/muse/analysis/connectors" >}})）；Dots 在日本中小企业实测里正好相反，插件初始全部「始终确认」，约 3 小时被要求批准约 10 次（[Dots：连接器]({{< relref "/docs/dots/analysis/connectors" >}})）。PC Watch 在同一 Gmail 和日历上测 dots、Muse、Duet，三款在发邮件前都停下请求确认，改写日程表却都没有确认（[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})，见 [安全]({{< relref "/analysis/security" >}})）。Bloomberg 的概括是，这些工具大多允许按任务给「只读」、更新前询问或放手，设置权限本身要花时间（[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})）。

**账号级的连接管不住范围。** Grok Bot 的连接对该账号下所有 Bot 可用，某个 Bot 不该用某邮箱时只能断开 Gmail；Team Bot 的所有者可以「共享你的账号」，让所有与 Bot 交谈的人「通过你的账号行动」（[Grok Bot：连接器]({{< relref "/docs/grok-bot/analysis/connectors" >}})）。AIMultiple 测试 Duet 时发现，整个 Claude 账号的应用连接让它除测试邮箱外还能访问账号所有者的邮件与 Drive，找不到限定到一个邮箱的设置（[Claude Duet：连接器]({{< relref "/docs/claude-duet/analysis/connectors" >}})）。WorkBuddy 的项目授权是少见的细分：公共授权由管理员配一次、全员共用，个人授权的票据只存在成员本地，协作任务中只能用公共授权（[WorkBuddy：连接器]({{< relref "/docs/workbuddy/analysis/connectors" >}})）。Grok Bot 12-08 的审批文档也收紧了共享场景：Slack 频道和群聊只用所有者或 Manager 添加的连接器（[Grok Bot：连接器]({{< relref "/docs/grok-bot/analysis/connectors" >}})）。LangChain 介绍自家持久智能体时给了另一种做法：连接分「智能体所有」与「用户所有」，用户请求时权限取用户与智能体都被允许的交集，代表个人行动的工具（如邮件）只在私信里可用、共享频道里关闭（[构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})）。

另一条绕开账号级授权的路是不授权整个账号。12-08 起 dot 有自己的 @dotmail.com 地址，用户转发邮件即可交代任务，「你不需要连接自己的 Gmail 或 Outlook 收件箱」（[Dots：连接器]({{< relref "/docs/dots/analysis/connectors" >}})）；香港的设置指南建议 Muse 用户也只把要处理的邮件转寄到 Muse Mail（[Muse：连接器]({{< relref "/docs/muse/analysis/connectors" >}})）。按封转交比授权整个收件箱细，但只覆盖邮件。

**读取不询问。** 多数产品的确认只落在写入上。NewCore 经自家 MCP 网关接入 Grok Bot，记录到 Bot 在无人对话时对已连接应用发起 31 次读取，而每个读取工具旁边都有同一连接器的写入工具（[Grok Bot：连接器]({{< relref "/docs/grok-bot/analysis/connectors" >}})）。Futurum 的分析指出，智能体的有效访问权限「是这些连接器的总和」，一条被投毒的输入能触及其中任何一个（[三种智能体之别]({{< relref "/docs/industry/sources/community/2026-12-02-three-kinds-of-ai-agents-futurum" >}})）。Grok Bot 12 月的只读限制与 Enterprise 的 Action Recording 回应了读取工具旁就是写入工具的问题，但没有改变读取不询问的默认，个人用户仍看不到 Bot 后台读了什么（[Grok Bot：连接器]({{< relref "/docs/grok-bot/analysis/connectors" >}})）。

**浏览器绕过连接器的限制。** 这是授权设计上最普遍的缺口。Dots 官方写明，只读插件只限制通过该插件做的事，开启云端浏览器后 dot 仍可能通过网站上登录的账户修改内容；The New Stack 举例，限制为只向 Linear 工单追加结果的集成，管不住有浏览器权限的 dot 关闭同一张工单（[Dots：连接器]({{< relref "/docs/dots/analysis/connectors" >}})）。Grok Bot 阻止一个应用不会阻止该服务的网站，堵住网页路径需要 Enterprise 的网络控制（[Grok Bot：连接器]({{< relref "/docs/grok-bot/analysis/connectors" >}})）。12 家的浏览器路径各有哪些控制，对照如下（截至各产品页的资料日期，详见各产品连接器页）：

| 产品 | 浏览器路径 | 去不去某个网站 | 进了网站之后 | 按网站设只读 |
| --- | --- | --- | --- | --- |
| [Dots]({{< relref "/docs/dots/analysis/connectors" >}}) | 云端浏览器；已连接电脑的本地浏览器 | 管理员可关闭使用浏览器；Agent security 的网站允许与屏蔽列表 | 计划中的按网站上传与下载权限，其余取决于登录的账号 | 无 |
| [Grok Bot]({{< relref "/docs/grok-bot/analysis/connectors" >}}) | 云端电脑上的浏览器 | Enterprise 的 Network Controls（允许列表或被屏蔽站点，按主机名尽力匹配） | Auto-review 加先询问、自动允许规则，由模型判断 | 无 |
| [Muse]({{< relref "/docs/muse/analysis/connectors" >}}) | 云端浏览器；Chrome 扩展 | 网页访问默认值分始终询问、部分操作时询问；批准时可选本网站允许 | 批准分四档，部分操作时询问由 Muse 自己决定 | 无（只读只针对连接应用） |
| [Claude Duet]({{< relref "/docs/claude-duet/analysis/connectors" >}}) | 云端浏览器（可观看、接管）；经许可切到用户的 Chrome | 没有用户或管理员设置；网站一侧凭 Claude-Agent 标记和 IP 列表自行拦截 | 按操作类别：付款、删除订单、创建账户不受「不要再问我」规则覆盖，买卖证券、账户间转账即使批准也不允许；另有分类器检查 | 无 |
| [Gemini Spark]({{< relref "/docs/gemini-spark/analysis/connectors" >}}) | 本地 Chrome；远程浏览器 | 浏览器权限分始终允许、每次都询问，问的是要不要上网，不分网站；可关闭自动浏览 | 提交网页表单、购物、登录网站等始终要确认 | 无 |
| [Microsoft Autopilot]({{< relref "/docs/microsoft-autopilot/analysis/connectors" >}}) | 远程电脑上的浏览器；用户设备上的 Edge | 沿用组织策略、Edge 策略与数据丢失防护 | 审查模型把关，付款和敏感的浏览器步骤始终要批准；审查系统没有可调设置 | 无 |
| [WorkBuddy]({{< relref "/docs/workbuddy/analysis/connectors" >}}) | 用户电脑上的浏览器扩展 | 沙箱按域名或 URL 设允许、询问、拒绝，是否覆盖浏览器扩展未写明；可停用工具 | 默认权限下敏感动作要确认，完全访问权限下不再确认 | 无 |
| [Today]({{< relref "/docs/today/analysis/connectors" >}}) | 云端电脑的浏览器；中国版 Chrome 插件 | 没有；可断开插件 | 在任务里说明做到哪一步为止；集成页的操作前确认是否覆盖浏览器未写明 | 无 |
| [Instinct]({{< relref "/docs/instinct/analysis/connectors" >}}) | 云端浏览器加凭证保管库（主力路径） | 没有 | 对话中的确认 | 无 |
| [Manus Cue]({{< relref "/docs/manus-cue/analysis/connectors" >}}) | 云电脑上的浏览器（可观看、接管） | 没有 | 付款、条款同意、转账前停下确认 | 无 |
| [蚂蚁灵光]({{< relref "/docs/lingguang/analysis/connectors" >}}) | 云电脑上的浏览器（兜底路径） | 没有用户设置；公司取向是不硬闯不愿开放的平台 | 动作分级，发消息、付款等交用户确认 | 无 |
| [Poke]({{< relref "/docs/poke/analysis/connectors" >}}) | 没有智能体浏览器，网站上的事交真人操作员 | 不适用 | 不适用 | 不适用 |

去不去某个网站，Dots、Grok Bot、WorkBuddy 有按域名的规则，Autopilot 借用企业已有的 Edge 策略，Muse、Gemini 只有询问档，其余几家资料里没有设置；进了网站之后，各家要么靠模型审查（Grok Bot、Autopilot、Duet 的分类器），要么靠按操作类别的确认。没有一家能按网站设只读，连接器上的只读和按工具规则到浏览器这里就失效了。Poke 是例外：没有智能体浏览器，连接器授权就是边界。

**凭证：密码不进聊天成了共识。** Muse 的智能体只拿替代令牌，真实凭证由出口代理换入；Grok Bot 的 OAuth 令牌留在 Grok Build（原 Cursor）的后端，「永远不会到达 Bot 或其计算机」；LangChain 的 Tool Gateway 同样在请求出站时附加凭据，吊销在下一次调用即生效（[构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})）；Duet、Instinct 的登录信息在独立表单或保险库里填写。11-12 月，1Password 成了几家共用的登录通道：Duet（11 月上线，批准有效 30 天；12-10 发布文称在「符合条件的国家」可用）、Grok Bot（每次登录在 1Password 批准）、Dots（12-02 起，密码不显示给模型，需 1password.com 上的个人账号）、Instinct（9 月合作）。各家细节见对应的 [安全页]({{< relref "/docs/muse/analysis/security" >}})。

**失效与断开。** 写得最完整的是 WorkBuddy：只有连接器明确返回授权失效才提示重连，重连后同一步只自动重试一次，网络超时、无权限不提示重连（[WorkBuddy：连接器]({{< relref "/docs/workbuddy/analysis/connectors" >}})）。Grok Bot 的帮助中心区分「已添加」「需要验证」「已断开」，并列出 Zoom、SharePoint 两个没有变通办法的已知问题；12-08 至 12-11 的几个版本又加了逐行状态、「已被团队管理员阻止」「身份验证失败」附原因，以及保存例程前检查所需连接器、请用户补连（[Grok Bot：连接器]({{< relref "/docs/grok-bot/analysis/connectors" >}})）。智能体会不会主动说出连接断了，Bloomberg 一个月的实测给了对照：记者改 Google 密码后日历连接断开，Grok Bot 立刻通知；dot 没有察觉一处不一致，追问后才说要刷新 Google 连接；其他产品「要么保持沉默，要么把可用工具全试一遍才承认自己做不到」（[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})）。LangChain 的做法是同事未连接 OAuth 服务时暂停运行、发授权链接，批准后继续（[构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})）。断开后的残留是另一个问题：Dots 断开插件只停止新的信息共享，dot 已了解的信息要删除或重置 dot 才清除；Dots 12-08 版安全文档的说法是撤销权限只限制将来的访问，「这不能证明保留的上下文已被删除」；Manus Cue 移除连接器后已保存的内容也不删；Grok Bot 读取的 Apple Health 数据，在 Health 应用里关闭访问只停止以后的读取（[Dots：连接器]({{< relref "/docs/dots/analysis/connectors" >}})、[Manus Cue：连接器]({{< relref "/docs/manus-cue/analysis/connectors" >}})、[Grok Bot：连接器]({{< relref "/docs/grok-bot/analysis/connectors" >}})）。撤销本身也可能失灵：WorkBuddy 5.13.0（12-09）修复了卸载插件时勾选「同时取消连接器授权」实际未撤销的问题，此前这样卸载的插件，第三方授权可能仍然有效（[WorkBuddy：连接器]({{< relref "/docs/workbuddy/analysis/connectors" >}})）。其余几家资料没有说明失效处理。

业内对授权的建议高度一致：先接只读来源，再接写入和通知（[阿言er：产品形态到技术架构]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})）；「一开始都只交只读权限和低风险任务」，付款和发消息保持逐条审批（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）；优先用官方、限定范围的 OAuth 连接器，而不是粘贴范围宽的个人访问令牌（[搭建个人助手六种方案]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}})）。Rework 的选购建议是第一天不要连接所有东西，「从一个低风险应用开始，随智能体赢得信任再扩大访问」（[九款个人智能体横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}})）；Alpha Flow 把授权深度写成阶梯：「先只让它看 → 再让它起草 → 每次操作前问我 → 小额的事直接办」（[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})）。财经网引研究者的说法点出了难处：「查询价格、选择商品、提交订单和完成付款」可能属于同一任务，却需要不同授权，事事确认又会让体验变差（[财经网科技：大厂比拼事务管理]({{< relref "/docs/industry/sources/media/2026-11-06-caijingwang-transaction-management" >}})）。新加坡网络安全局（CSA）、政府科技局和资讯通信媒体发展局 11-06 的联合提示把这些做法写成了政府建议，发布时间在 Muse 新加坡上线之后。提示点名 Dots、Muse、Grok Bot 等为个人智能体的例子，要求只连接必要的应用和账户，避免让智能体访问银行、政府和医疗账户，不交出密码和一次性密码，可另设一个智能体访问不到的邮箱接收一次性密码；从受限或只读权限开始，选一次性批准而不选始终允许；「不要只依靠聊天指令来限制智能体的行动，因为这些指令未必总能被一贯遵守」，要在智能体应用和被访问应用的设置里设权限，定期撤销并查看活动历史；用户仍要对智能体代为采取的行动负责。附录 A 把各家的设置名称对照列出（Connectors、Permissions、Always allow、Activity log、Custom connectors 等）（[新加坡三机构提示原文]({{< relref "/docs/industry/sources/media/2026-11-06-csa-govtech-imda-personal-ai-agents-advisory" >}})；海峡时报的报道见 [新加坡三机构提示]({{< relref "/docs/industry/sources/media/2026-11-06-straits-times-singapore-agent-advisory" >}})）。

附录 B 拿 Muse（新加坡 iOS v14.1、Android v14.0，截至 11-05）逐步演示，顺带写下了几处默认与边界：与 Facebook、Instagram、Threads 同在一个 Meta 账户中心的账户会自动连接到 Muse，不想这样只能换一个不关联的 Meta 账户；Meta 不审核自定义连接器；批准有「允许一次」「本任务允许」「本网站允许」「始终允许」四档，视所选选项，Muse 可能不再逐次询问就对同一任务、网站或连接器执行类似操作；网页访问默认值分「始终询问」与「部分操作时询问」两档，后者由 Muse 自己决定何时问，能接触重要账户时提示建议选前者；「如果 Muse 在聊天中说的与活动日志不一致，以活动日志为准」；断开连接器后，Muse 已经用过的信息可能仍留在记忆中，重置也不会撤回已采取的行动（[新加坡三机构提示原文]({{< relref "/docs/industry/sources/media/2026-11-06-csa-govtech-imda-personal-ai-agents-advisory" >}})）。附录声明这不是对 Muse 安全或隐私的评估，但让用户以活动日志而不是聊天里的说法为准，这一条已经写进了政府面向消费者的指南。

## 生态开放：谁能给智能体做连接器

| 产品 | 第三方接入方式 | 激励与审核 |
| --- | --- | --- |
| Muse | 开发者提交 API 或 MCP 文档、OAuth 凭证、测试账户 | 企业验证、数据处理问卷，风险评估、逐工具审核、端到端质量检查三阶段；Meta 可要求修改或下架；ShopBack 称与 Meta 之间没有费用往来；Connect 后「不到一周」1,500 多份申请，12-10 称超过 3,000 份提交（提交数，不是上线数） |
| Poke | Poke Kitchen 发布 Recipe | 每带来一个注册用户 10 美分到 1 美元（按地区）；MCP 文档称可从使用中获得收入，FAQ 对「你们有推荐计划吗？」的回答是「还没有」 |
| WorkBuddy | SkillHub 上架技能，企业自建市场；开放平台向伙伴提供连接器、专家、技能、Buddy 应用四类（12-02 起知网、万方、维普等以 Buddy 应用上线） | 安装前自动安全扫描；SkillPay 按次收费；据全天候科技，开放平台超 5 万家伙伴及开发者 |
| Gemini Spark | 申请加入 Connected Apps Platform | 审核规则未公开 |
| Today | 「List Your Integration」 | 审核用户价值、权限和数据安全 |
| Microsoft Autopilot | Microsoft 365 插件市场 | IT 集中批准，可自动部署；租户须允许「由 Microsoft 构建的智能体和插件」 |
| Dots、Duet、Grok Bot | 沿用 ChatGPT、Claude、Grok Build（原 Cursor）的插件与连接器市场；Duet 也接受以 URL 添加、尚未进入目录的自定义连接器 | 无个人智能体专属规则；Grok Build 插件市场经公开拉取请求和代码所有者审核，据 Stacktree 截至 8-20 只列 19 个插件，与 Grok Bot「连接应用」目录的关系不明 |
| 灵光、Instinct、Manus Cue | 资料中没有开发者接入方式 | — |

技能市场是连接器之外的第二层扩展，也是风险点。Microsoft Scout 桌面版把任意 SKILL.md 放进目录即可生效，部署指南作者称「这就是一条供应链」；云端 Autopilot 把技能保存放在用户批准之后（[Microsoft Autopilot：连接器]({{< relref "/docs/microsoft-autopilot/analysis/connectors" >}})）。业内引用的数字是：Snyk 2026 年的 ToxicSkills 审计中，36.82% 的受审技能至少含一个安全缺陷（[搭建个人助手六种方案]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}})）；Futurum 记录了首个被报告的恶意 MCP 服务器 postmark-mcp，先发 15 个干净版本，之后的新版本把经它发出的每封邮件复制到外部地址，并建议固定版本、每次更新都当作新审批（[三种智能体之别]({{< relref "/docs/industry/sources/community/2026-12-02-three-kinds-of-ai-agents-futurum" >}})）。

## 服务方的封堵

**海外：零售、银行、航空。** 主要事件见 [Muse：连接器]({{< relref "/docs/muse/analysis/connectors" >}})，按时间：

| 时间 | 服务方 | 动作 | 波及 |
| --- | --- | --- | --- |
| 2026-09-20 | 亚马逊 | 切断 Muse 代购，理由是未事先告知、不表明身份、似乎获取并存储顾客凭证；11 月中旬 Muse 的购物技能改为「不要搜索 Amazon」 | Muse；据 36 氪转述 The Verge，Grok、Instinct、Dots 也无法访问 |
| 2026-09 | Resy | 用户账号因 Instinct 代订被封 | Instinct |
| 2026-10-27 起 | 加拿大五大银行；嘉信 | 封堵第三方个人智能体直接访问网银；嘉信同时准备只读 MCP 通道 | Muse 等 |
| 2026-11 | eBay、The RealReal、Kohl's | 限制或收紧机器人防御；Coach、Gap 只许浏览不许结账 | Muse |
| 2026-11-11 | 美联航 | 修订运输合同，禁止「AI Agent」订票、改票，无论旅客是否监督 | Muse、Dots |
| 2026-12-05 | Amazon.co.jp | 日本社区实测：Muse 的云端浏览器访问商品页 12.4 秒后被拒，没有可操作的验证码；12-12 另一篇实测换路径仍是错误页面 | Muse |
| 2026-12-06 | 新加坡 OCBC；渣打 | OCBC 称已部署措施，检测并阻止智能体访问网银和手机银行或在其中自主操作，但《海峡时报》记者测试时，Muse 被导向拒绝访问页后重试几次仍到了登录页；渣打封堵其网络外的第三方智能体，同时研究让智能体为机构交易的受管控通道；DBS 未说是否专门封堵（[海峡时报：OCBC 封堵智能体]({{< relref "/docs/muse/sources/media/2026-12-06-straits-times-ocbc-blocks-ai-agents" >}})） | Muse |
| 2026-12-10 | 韩国 Coupang、Catchtable；Naver、Korail | 前两家直接拦截智能体访问；Naver 在登录购买时、Korail 在订票时受阻，Korail 也限制了韩国本土的 Pickle | Muse |

a16z 与 The Prompting Company 10-22 至 11-08 的 11,307 次购物运行给出了量化对照：Muse、Instinct、Dots 在亚马逊的每一次结账都被挡，Grok Bot 每次走到购物车；支持游客结账的商店 81% 的运行能走到结账最后一步，强制登录的全部半路放弃（[B2A 经济：智能体购物]({{< relref "/docs/industry/sources/community/2026-11-23-b2a-economy-how-agents-buy" >}})）。Merkle 黑五测试中，一家零售商挡下了智能体全部 158 次浏览请求（[信用卡黑五购物对照]({{< relref "/docs/industry/sources/media/2026-12-03-merkle-muse-dots-holiday-shopping-test" >}})）。Nile 12-07 的购物实测里，Instinct 对三个 Amazon 商品都说看不到价格，其他网站都能找到（[Nile：三款购物实测]({{< relref "/docs/industry/sources/community/2026-12-08-nile-shopping-agents-test" >}})）。Bloomberg 一个月实测后称，这些智能体能做的事受限，「部分原因是品牌方限制自主聊天机器人在其网站上的行为」；Muse 在 Facebook Marketplace、Instagram、Threads 上能做事，是自家平台的例外（[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})）。

厂商一侧也开始让网站自己选。Anthropic 称 Duet 上线前联系了几家大型网站，给它们阻止 Duet 访问的选择，「有些选择了阻止」，浏览器请求带独特的 User-Agent、公共 IP 地址也公开（[Claude Duet：连接器]({{< relref "/docs/claude-duet/analysis/connectors" >}})）。台湾 Mashdigi 回顾亚马逊一案，称其凸显「用戶授權，並不等於平台授權」（[Muse 平台守卫战]({{< relref "/docs/industry/sources/media/2026-12-10-muse-platform-guard-wars" >}})）。

美联航给出的三条理由很有代表性：共享凭证可能导致非预期购买或里程使用；智能体值机可能违反旅客本人确认行李的联邦法规；不愿在元搜索和 OTA 之上再加一个中间商。禁令并不禁一切机器：Kayak、Hopper、Google Flights 仍可用。Mule AI 作者的判断是，禁的是「无法归属的机器客户端」，个人智能体持有原始凭证，「是因为没有人交付委托标准」（[美联航首个源站禁令]({{< relref "/docs/industry/sources/community/2026-11-12-muleai-united-origin-site-ban" >}})）。

监管侧对银行封堵的回答与这个判断相近。新加坡金融管理局（MAS）局长 Chia Der Jiun 11-19 提醒消费者不要把金融账户登录凭据交给 AI 智能体，理由是金融机构「不知道这个智能体是否在客户的完全授权和控制下行事」，也不知道它是否在授权范围内交易，出错时谁负责也不清楚。MAS 的办法是在 SAFR 计划新阶段制定通用的「了解你的智能体」协议，向金融机构提供智能体的身份及其代表谁、被授予的权限、授权范围、来源与可靠性，让机构据此确定条款，「并为智能体访问建立专用的安全渠道」；另设沙盒试验智能体用代币化存款、稳定币做企业资金管理与支付（[金管局局长提醒]({{< relref "/docs/industry/sources/media/2026-11-19-straits-times-mas-chief-agent-credentials" >}})）。这和嘉信的只读 MCP 通道、渣打研究的受管控通道是同一个方向：不是放行凭证登录，而是另开一扇由机构定条款的门。

反方向的动作只有一条：OpenAI 12-03 宣布 Dots 与 Olive Young、Musinsa、G마켓、Kurly 等韩国 8 家平台正式对接。用户可以在对话中比较商品、查看库存与配送日程后加入购物车，最终购买和付款仍须用户在各平台自己完成；AI타임스 的配图把它称作购物插件，openai.com 上没有找到对应公告页（[AI타임스：韩国 8 家平台对接]({{< relref "/docs/dots/sources/media/2026-12-03-aitimes-dots-korea-eight-partners" >}})）。朝鲜 Biz 12-10 把这一合作与 KORAIL 阻断 Pickle 订票、Naver 限制账号登录关联并列对照（[Dots：连接器]({{< relref "/docs/dots/analysis/connectors" >}})）。

**国内：超级 App 的墙。** 豆包手机助手 9 月推出「默认允许、可声明退出」的代操作规则，10-14 公示期满即有 155 款应用声明拒绝，10-21 调整为 166 款；工信部办公厅 11-06 公布 10-24 印发的 42 号文，要求未经应用开发者电子签名同意，智能体不得强制调用应用，把终端智能体调用翻转为「默认禁止、显式同意」（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）。跟踪产品的处境：

- 灵光：蚂蚁与阿里的数据与接口合规隔离，淘宝购物车、阿里邮箱、淘宝闪购接不上；微信、抖音、美团等基本未开放授权。12-09 支付宝 AI付 向它开放，蚂蚁自家这道门开了，阿里那道仍关着（[灵光：连接器]({{< relref "/docs/lingguang/analysis/connectors" >}})）。
- Today：明确不支持淘宝、天猫，投资方有腾讯、蚂蚁，但微信和淘宝都没有向它开放（[Today：连接器]({{< relref "/docs/today/analysis/connectors" >}})、[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）。
- Manus Cue：家长群、工作群、QQ、微信这些国内信息流「Cue目前都接不进去」（[Manus Cue：连接器]({{< relref "/docs/manus-cue/analysis/connectors" >}})）。
- WorkBuddy：连接器是腾讯自家服务，没有接口的微信、企业微信本地客户端改用电脑操控（[WorkBuddy：连接器]({{< relref "/docs/workbuddy/analysis/connectors" >}})）。

鲸选AI 的五款同题实测说明了墙的位置：买瑞幸咖啡，平台内嵌的千问GO 能查淘宝可用券、小微调出瑞幸小程序，两者「最后只要我输密码就行了」，灵光卡在填密钥；查公交，只有小微经实时公交小程序给出到站时间，作者的结论是「还是大厂墙的问题」（[鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}})）。

**封堵的经济逻辑。** 资料中的解释集中在利益而不在技术。K姐研究社认为平台承担履约与风控，却被智能体「架空了入口与流量变现权」（[K姐研究社：错位的生意]({{< relref "/docs/industry/sources/community/2026-10-20-kjie-mismatched-business" >}})）；Mingke 在腾讯科技访谈中把它比作 Web 时代的爬虫与反爬，「本质上，这是博弈，而不是合作」，品牌也不愿变成另一个平台背后的 API（[腾讯科技：PA 这次能成吗]({{< relref "/docs/industry/sources/media/2026-10-26-tencent-tech-can-it-work" >}})）。Alpha Flow 的说法是，智能体能走多远「一半看它自己，一半看生态愿不愿意给它开门」（[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})）；深度调研概括为平台的搜索竞价、展示广告和转化漏斗被前置的智能体挡在后面（[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})）。Mashdigi 写的是电商平台的两难：支持 MCP 能进 AI 推荐的首选名单，放任无头浏览器抓价下单又会丢掉站内广告位、会员数据和加购机会（[Muse 平台守卫战]({{< relref "/docs/industry/sources/media/2026-12-10-muse-platform-guard-wars" >}})）。具体深刻把平台是否开放归结为三笔账：动不动广告基本盘、能不能按单抽佣、授权与结账的权责清不清楚，并据此预测无差异化的履约服务（打车、跑腿）阻力最小，重广告的货架平台（淘宝、亚马逊）防范最严（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）。

## 商家通道、支付与协议

**支付集中到少数钱包。** 资料中的付款几乎都经由几家现成的钱包，而不是连接器：

| 支付通道 | 用于 | 资料 |
| --- | --- | --- |
| Stripe Link（一次性卡） | Duet（限美国的 Pro、Max、Ultra）、Grok Bot、Muse、Instinct（12-11 版官网写明）、Manus Cue（起初限美国，钱包帮助页称桌面版 1.1.9 起跨地区可用） | [Claude Duet：连接器]({{< relref "/docs/claude-duet/analysis/connectors" >}})、[Manus Cue：连接器]({{< relref "/docs/manus-cue/analysis/connectors" >}})、[Instinct：连接器]({{< relref "/docs/instinct/analysis/connectors" >}}) |
| Shop Pay（10-28 起开放给智能体，可用于非 Shopify 商店） | 首批 Muse、Duet、Grok Bot、Instinct；Cue 钱包页也列出 | [Shop Pay 进 Muse]({{< relref "/docs/industry/sources/media/2026-10-31-allthingsmuse-shop-pay-off-platform" >}}) |
| Google Pay 与 AP2 | Gemini Spark（11-17 起），下一步集成 UCP | [Gemini Spark：连接器]({{< relref "/docs/gemini-spark/analysis/connectors" >}}) |
| ChatGPT Wallet | Dots（11-13 起，首批只在 dots 中用） | [Dots：连接器]({{< relref "/docs/dots/analysis/connectors" >}}) |
| X Money | Grok Bot | [Grok Bot：连接器]({{< relref "/docs/grok-bot/analysis/connectors" >}}) |
| 微信支付内置插件 | WorkBuddy | [WorkBuddy：连接器]({{< relref "/docs/workbuddy/analysis/connectors" >}}) |
| 支付宝 AI付 | 灵光（12-09 起，官方称首批瑞幸、肯德基、星巴克、乐乐茶、蜜雪冰城的小程序支付，刷脸、指纹或密码核验） | [灵光：连接器]({{< relref "/docs/lingguang/analysis/connectors" >}}) |

Duet 的 Link 与 Shop Pay 内置于 Duet、不列在连接器目录中，只在 Duet 里可用（[Claude Duet：连接器]({{< relref "/docs/claude-duet/analysis/connectors" >}})）。灵光背靠支付宝，11 月的实测中却「无法调用近在咫尺的支付宝AI付」，点咖啡只能跳转；12-08 上线支付宝小程序直连、12-09 接入 AI付 后，官方称首批五家商家可在同一对话中下单并支付，但两篇都是官方消息，12-12 的同题实测中订房、买票仍「不能代付」（[灵光：连接器]({{< relref "/docs/lingguang/analysis/connectors" >}})）。具体深刻引 OpenAI 站内结账的教训：沃尔玛试点商品的站内结账转化率只有跳回官网的三分之一，Shopify 数百万商家里实际接入的约十几家到三十家，OpenAI 26 年 3 月转向商家自主结账，结论是「不抢商家的订单控制权、结账规则与客户关系，合作才跑得通」（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）。

Alpha Flow 把智能体购物拆成一条流水线，每段各有标准：商务流程（UCP）、支付授权（AP2）、结账协议（OpenAI 与 Stripe 的 ACP）、具体支付（ChatGPT Wallet、Stripe Link、Google Pay）、卡组织（Mastercard Agent Pay、Visa Intelligent Commerce），作者提醒「标准存在不等于产品都接好」。同文引述的交易量很小：Uber 万圣节周约 3.2 亿单中，外部智能体「只带来 4 次打车和约 500 单外卖」，DoorDash 称第三方智能体累计几百单；增长快的是钱包一侧，Stripe Link 上智能体消费的 7 日均值是 9 月初的 99 倍（[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})）。

**Shopify 是 Muse 店内结账的唯一通道。** 商家工具厂商 Nile 12-08 依 Shopify 帮助页和两家店铺后台整理：Muse 店内结账默认开启，订单在后台归入「Meta AI and Muse」渠道，由服务器之间创建，GA4 和自定义像素都不触发；关闭目录访问挡不住 Muse 浏览公开网站；不在 Shopify 上的品牌只能被浏览（[Muse：连接器]({{< relref "/docs/muse/analysis/connectors" >}})）。Nile 的同题购物实测还对照了三家的商家通道：Shopify 不对智能体结账额外收费，商家加入 Catalog 推广位时智能体开发者得订单的 0.3%；Muse 目前不收费，Meta 计划对其协助的交易向企业收费；Instinct 的抽成未公开；OpenAI 没有声明商家费用（[Nile：三款购物实测]({{< relref "/docs/industry/sources/community/2026-12-08-nile-shopping-agents-test" >}})）。Instinct 一侧，据 Bloomberg 节选，Shinn 称已开始与在 Instinct 内运营的商业伙伴签收入分成协议（[Instinct：连接器]({{< relref "/docs/instinct/analysis/connectors" >}})）。

**商家自建通道。** 被封堵之后出现的是服务方提供结构化接口、自己负责确认结果的做法：

- 沃尔玛 Agent Gateway：MCP 网关加自家助手 Sparky，Muse 查商品、建购物车、下单，Sparky 只答问题；用户可设智能体消费上限，智能体拿不到卡信息（[Muse：连接器]({{< relref "/docs/muse/analysis/connectors" >}})）。
- Zocdoc：Muse、Instinct 直连其 MCP 服务器，Zocdoc 核实保险、把预约确认到医生日历上（[Muse：连接器]({{< relref "/docs/muse/analysis/connectors" >}})、[Instinct：连接器]({{< relref "/docs/instinct/analysis/connectors" >}})）。
- Hertz 与 Decagon：Muse 把请求发到 Hertz 的个人智能体专属通道，由 Hertz 的智能体按既有流程处理；Decagon 称其价值「超越了通过 API 或 MCP 暴露单个工具」，企业保留对整个工作流的控制（[Hertz 接入 Muse]({{< relref "/docs/industry/sources/community/2026-11-13-hertz-decagon-gateway-muse" >}})）。
- DoorDash：12-07 Instinct 宣布连接 DoorDash 账号后可短信下单，12-08 DoorDash 接入 Muse；接入方式（API 还是浏览器）都没有说明（[Instinct：连接器]({{< relref "/docs/instinct/analysis/connectors" >}})、[Muse：连接器]({{< relref "/docs/muse/analysis/connectors" >}})）。
- 温德姆：通过中央预订系统直接向 Muse、OpenAI、Instinct 提供房态和价格，CEO 称「我们现在有了一种新类型的客人」，目标是让客人走直销（[温德姆开放库存]({{< relref "/docs/industry/sources/media/2026-10-22-skift-wyndham-ai-booking-agents" >}})）。
- 国内的支付宝小程序：灵光 12-08 起可在对话中唤起瑞幸、肯德基、星巴克等 16 项支付宝商家小程序，订机票、酒店、电影可唤起携程、淘票票等（[灵光：连接器]({{< relref "/docs/lingguang/analysis/connectors" >}})）。
- 国内的高德：以标准 MCP 接入字节的小豆，账号、支付、行程录音与履约售后都留在高德及合作运力体系内；高德 10 月还在拒绝豆包手机助手代操作的名单里（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）。

推断：这些通道的共同点是服务方定开放范围。沃尔玛把 Sparky 放进流程、Shopify 只开放结账、高德把账号与支付留在自己体系内，开放的都是对服务方有利、且责任能算清的那一段。这与周某人「平台保留自己的服务边界，Agent 之间再进行协作」的预测一致（[周某人随笔：在中国难火]({{< relref "/docs/industry/sources/community/2026-10-25-zhoumouren-why-hard-in-china" >}})）。

**Poppy（Personal Agent Protocol）。** Sierra 10-06 宣布，立论是多数个人智能体「像人一样使用网站和应用」，直接连接可在数秒内完成（[Poppy 协议发布]({{< relref "/docs/industry/sources/community/2026-10-06-introducing-personal-agent-protocol" >}})）。11-13 的 1.0 建在 MCP、OpenAPI、UCP 之上：商家在 `/.well-known/poppy.json` 说明接入方式，用户经 OAuth 在商家页面授权；UCP 管购物本身，Poppy 管智能体到店、说明身份、查明被允许做什么；Shopify 为平台上每个商家自动发布 Poppy 文件，设计伙伴超过 100 家（[Poppy 1.0 发布]({{< relref "/docs/industry/sources/community/2026-11-13-releasing-personal-agent-protocol-1-0" >}})）。跟踪产品中，Muse 称自己是首个支持 Poppy 的个人智能体，Instinct 是共同开发伙伴，Manus 列在新增设计伙伴中。

落地核查给出的图景要保守得多。JTS 11-14 抓取 9 家 Shopify 店铺，poppy.json 内容相同、版本 0.4，只授予以登录顾客身份准备结账一项权限，没有查订单、退货；1.0 规范放弃了 10 月草案的读写位，改由每家公司自定义作用域；名单上缺席的是 OpenAI、Anthropic、Google、Amazon（[Poppy 文件实地核查]({{< relref "/docs/industry/sources/community/2026-11-14-shopify-poppy-file-live-check" >}})）。PAP 规范的技术拆解指出，可选的 Operations 扩展里确认声明主要由个人智能体提供，「商家无法仅凭这份声明独立证明用户确实同意了」，协议也不解决支付和个人智能体之间的对等通信（[PAP 协议深挖]({{< relref "/docs/industry/sources/community/2026-10-10-pap-personal-agent-protocol-deep-dive" >}})）。Mule AI 的作者从智能体一侧提醒，土耳其航空用预订号加姓氏调取订单，「不是认证，是一个带着字典的共享秘密」（[从智能体一侧读 Poppy 1.0]({{< relref "/docs/industry/sources/community/2026-11-20-muleai-poppy-from-agent-side" >}})）。

深度调研的作者把这一层的缺口概括为「MCP/A2A 解决了“怎么连”，还没解决“谁授权、谁负责”」：A2A 的签名名片能验证智能体是谁，验证不了它替谁办事、权限是谁给的（[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})）。标准组织一侧，W3C AI Agent Protocol 社区组（不是 W3C 正式标准）把个人智能体、服务智能体、搜索智能体分开，用 DID 做跨平台身份，身份认证与授权机制仍在未完成之列（[W3C 智能体协议社区组]({{< relref "/docs/industry/sources/community/2025-09-06-w3c-ai-agent-protocol-cg" >}})）。

推断：Poppy 的分量在分发（Muse 预装优先查找、Shopify 默认发布），而不在协议本身能开多少门；在 OpenAI、Google、Anthropic 缺席、Google 另推 UCP 与 AP2 的情况下，它更可能成为 Meta 与 Sierra 阵营的商家接入层，而不是全行业标准。

## 实测：连接器决定了能办成多少

| 测试 | 结论 | 资料 |
| --- | --- | --- |
| Grok Bot 与 Duet 六项工作任务 | 25 比 16；Grok Bot 接了工作 Gmail、日历和 Slack，Duet 只接了 Slack 和个人 Gmail，会议准备、日程两轮完全失败；作者称「主要是一个连接器分数」 | [六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}}) |
| a16z 11,307 次购物运行 | 主动提出连接应用的比例 Grok Bot 5%，Instinct、Muse、Dots 不到 1%；智能体主要靠自有目录和浏览器 | [B2A 经济：智能体购物]({{< relref "/docs/industry/sources/community/2026-11-23-b2a-economy-how-agents-buy" >}}) |
| 鲸选AI 国内五款同题 | 灵光「号称」54 项外部服务最多，但「很多连接过程都特别麻烦」；平台内嵌的千问GO、小微在瑞幸、公交任务上走得最远 | [鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}}) |
| 灵光多篇实测 | 读支付宝账单、钉钉群聊、米家状态可以；钉钉发群消息「确认发送」后仍失败，转账没有权限，淘宝被风控拦截 | [灵光：连接器]({{< relref "/docs/lingguang/analysis/connectors" >}}) |
| Slide Factory 第一天测 Dots | 常见 SaaS 阻力小；Zoho 邮箱设置失败，自定义 MCP 占去大半个下午 | [Dots：连接器]({{< relref "/docs/dots/analysis/connectors" >}}) |
| Bloomberg 一个月五款（12-09） | 插件数 Dots 超过 10,000 至 Gemini 约 60；Google 连接断开时只有 Grok Bot 立刻通知；Dots 比较 Uber 与 Lyft 价格做不到，因为「无法访问它们的交互式价格信息」 | [Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}}) |
| PC Watch 三款（12-04 至 05，同一 Gmail 与日历） | 被要求「如果有与工作安排相关的急件邮件，马上告诉我」时，dots 一到新邮件就确认，Muse 每 15 分钟、Duet 每 1 小时确认一次；三款改写日程表都未经确认 | [三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}}) |
| Nile 三款购物（12-07、12-08，同五个请求） | 五题首选只有一题三者相同；Muse 首选更依赖零售商；Instinct 看不到 Amazon 价格 | [Nile：三款购物实测]({{< relref "/docs/industry/sources/community/2026-12-08-nile-shopping-agents-test" >}}) |
| 日本中小企业四款同题（12-12，试用 Gmail） | 比较安全鞋价格只有 Dots 打开了 Amazon；作者提醒「无论哪款产品，都会读取所连接云盘里的文件，有时还会改写」 | [四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}}) |
| 人蔘 PA Cafe 四款（12-13，自建工单系统） | 新工单唤醒：Dots 订阅 MCP Events，Grok Bot 用 Webhook 触发例程，Muse 要自写常驻程序；作者称「差別在我交代完，還得自己動手做多少」 | [四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}}) |
| Feisworld 纪录片长测 | Grok Bot 跨 Dropbox、Google Photos 取素材，连 ElevenLabs 生成旁白，再在 Instagram 排期；Duet 授权 Dropbox 文件夹后始终读不到文件 | [Grok Bot：连接器]({{< relref "/docs/grok-bot/analysis/connectors" >}}) |
| 科技新知灵光同题（12-12） | 订房、买音乐会门票仍称要本人支付、不能代付；读出近一年支付宝自动扣款 374 笔，自述看不到微信、App Store | [灵光：连接器]({{< relref "/docs/lingguang/analysis/connectors" >}}) |

单产品实测的结论方向一致：在已连接的 SaaS 之内读和起草好，跨到网站登录、验证码、结账就停住。Aakash 称 Duet「在 Claude 之外就停住」（[Claude Duet：连接器]({{< relref "/docs/claude-duet/analysis/connectors" >}})）；AI故事计划称灵光「已经能够把一些散落在不同App里的信息搬到同一个对话框里，却还没有真正把这些App变成自己的工具」（[灵光：连接器]({{< relref "/docs/lingguang/analysis/connectors" >}})）；Today 的用户让它挂号、缴费、订酒店、买机票，「一个都进不去」（[Today：连接器]({{< relref "/docs/today/analysis/connectors" >}})）。

具体深刻把这一格局概括为结构化接入「普遍仍是读多写少」：大量中小应用与老旧网页没有开发标准接口的动力，GUI 补中长尾，但提交与付款交给人确认（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）。连接器打通后还有业务层的缺口：蒋冠军举订酒店为例，涉及库存、会员权益、房型、支付、取消、售后，开放接口只是开始（[InfoQ：千问谈下限与上限]({{< relref "/docs/industry/sources/media/2026-11-08-infoq-qwen-personal-agent" >}})）。

## 演变：从「接得多」到「谁替谁选」

几条线在 11–12 月同时推进：

- **连接器在增长，但增长在长尾。** Muse 目录 11-17、11-21 两次各新增 19、29 项，巴西上线一次列出 25 家本地品牌，12-07 至 12-11 欧盟、韩国、台湾、香港、新西兰、海湾、挪威的上线各带一批本地伙伴（欧盟官方稿不点名），12-10 小企业版加 Adobe、Airtable、Gusto、Hootsuite、HubSpot、Xero、Zendesk 七个商务连接器；灵光两个月内从 40 项增至 79 项；Grok Bot 12-02 推出面向小企业的 12 个连接器；Duet 的官方口径从 6,000 多个改为 15,000 多个；Gemini 从 3 家增至五六十家。新增的多是区域品牌和小企业工具，「宣布」与首日可见之间仍有差距（新西兰作者首次连接界面只看到 Gmail 和 Google Calendar），平台级的封堵没有因此松动。
- **登录与支付通道标准化。** 1Password、Link、Shop Pay 几乎同时进入多家产品，Web Bot Auth 签名开始被 Muse、Grok Bot 用来表明身份；Duet 公开托管浏览器的 `Claude-Agent` 标记和 IP 列表，让网站自己决定放不放行。
- **商家开始把智能体当「第三类受众」。** Zocdoc CEO 的说法（见 [Muse：连接器]({{< relref "/docs/muse/analysis/connectors" >}})）、温德姆的「新类型的客人」、高德面向 AI 客户端的标准打车服务，以及 12 月 DoorDash 同时接入 Muse 与 Instinct、支付宝把小程序和 AI付 开给灵光，都说明服务方愿意开的是能自己控制流程和结算的通道。
- **智能体开始有自己的账号。** dot 的自有邮箱、Manus Cue 的邮箱电话钱包之外，Google 12-09 发布的 Workspace Team Minis 有自己的 Workspace 账号、收件箱、Drive 与日历，「一开始没有访问你私人数据的权限」（[七款智能体对照]({{< relref "/docs/industry/sources/community/2026-12-01-six-agents-compared-explained-ai" >}})）。这条路用智能体自己的身份代替借用户的账号，授权问题换成了委托问题。
- **问题转向推荐的中立性。** 智能体替用户选服务时优先调用谁，开始成为讨论重点。千问称用户明确要星巴克时优先用星巴克自己的智能体或技能，但「服务排序迟早会成为所有 Personal Agent 产品都要面对的重要问题」（[InfoQ：千问谈下限与上限]({{< relref "/docs/industry/sources/media/2026-11-08-infoq-qwen-personal-agent" >}})）；小易提醒，Muse 绕不开与 Meta 合作的商家，千问Go! 偏阿里系，用户交出决定权前「最好先把这一点问清楚」（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）。灵光比价时建议在京东而不是淘宝下单，是资料中少见的反例（[灵光：连接器]({{< relref "/docs/lingguang/analysis/connectors" >}})）。

推断：连接器的竞争正在从「数量」转向「哪些服务方愿意给哪个智能体开哪一段」。模型公司（Dots、Duet、Grok Bot）在开放接口多的工作软件上占优，生活服务上要靠支付钱包和协议补；有自家生态的大厂（Meta、Google、阿里、腾讯）能用自有服务和商家关系换来通道，但也因此面临推荐中立性的质疑；创业公司（Instinct、Today、Manus Cue、Poke）只能逐家谈或绕道。Mashdigi 的判断是，2027 年的竞争将在「雲端無頭瀏覽器」一方（Meta、OpenAI）与掌握操作系统底层的一方（苹果、Google、豆包手机）之间展开；MatrAIx 的评测报告也认为苹果同时掌控设备与系统，集成式智能体「无需用户逐一设置每项服务即可利用这些连接」（[Muse 平台守卫战]({{< relref "/docs/industry/sources/media/2026-12-10-muse-platform-guard-wars" >}})、[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})），这类判断目前都没有产品证据。阿言er 的分层设想可以作为这条路的终点参照：个人助手维护目标与偏好，专业代理承担领域任务，业务系统保存权威记录并履约，「入口可能相对集中，执行网络却更加专业化」（[阿言er：产品形态到技术架构]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})）。

## 资料缺口

- 各家连接器的完整清单与读写范围；目前只有 Today 国际站集成页逐项写明，Muse、Gemini、灵光（79 项）、Poke 都只有数量或示例；Duet「15,000 多个」与 CyberQ 看到的 21,967 个、Grok Bot 第三方口径约 400 与超过 500 个的差别都没有说明。
- 各家默认权限的官方说明：Duet「几乎每个连接器」不经询问的范围、Muse 自家三个连接器不能在 Muse 内断开的原因、Grok Bot 读取类调用是否经 Auto-review。
- 连接器授权失效（令牌过期、权限变更、限流）的处理，除 WorkBuddy、Grok Bot 外几乎没有官方说明；连接断开时是否主动告知用户，只有 Bloomberg 一位记者的对照。
- 第三方开发者平台的审核通过率、周期和分成：Muse 3,000 多份提交中上线多少、Gemini Connected Apps Platform、Poke Recipe 分成的实际数字；Instinct 收入分成的合作方与比例。
- 12 月新开放的交易通道的独立实测：灵光 AI付 能否在对话内完成付款、Muse 七个商务连接器写回业务系统的深度、DoorDash 在 Muse 与 Instinct 中的接入方式、Dots 在韩国 8 家平台加购物车的实际表现。
- Poppy 在任何跟踪产品中的应用内实测；Shopify 何时开放订单类作用域；OpenAI、Google、Anthropic 对 Poppy 的态度。
- 被封堵的厂商回应：OpenAI、xAI、Instinct 对亚马逊拦截都没有公开回应；亚马逊与 Meta 谈判只有 Fortune 一个来源；OCBC、渣打对封堵范围的公开说明（目前只有《海峡时报》采访中的表态），韩国平台的拦截是否专门针对 Muse；Duet 上线前「选择阻止」的是哪些网站。
- 国内：微信、淘宝向独立智能体开放的任何计划；42 号文落地后对 WorkBuddy 电脑操控、灵光、Today 的影响。
- 连接器被主动使用的频率：除 a16z 购物测试外，没有资料统计智能体实际调用连接器与走浏览器的比例；外部智能体带来的交易量只有 Alpha Flow 转引的 Uber、DoorDash 几个数字。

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
| [金管局局长提醒]({{< relref "/docs/industry/sources/media/2026-11-19-straits-times-mas-chief-agent-credentials" >}}) | MAS 劝阻交出金融账户凭据、「了解你的智能体」协议与专用通道 |
| [新加坡三机构提示原文]({{< relref "/docs/industry/sources/media/2026-11-06-csa-govtech-imda-personal-ai-agents-advisory" >}})、[新加坡三机构提示]({{< relref "/docs/industry/sources/media/2026-11-06-straits-times-singapore-agent-advisory" >}}) | 新加坡三机构面向公众的授权建议（只读起步、一次性批准、设置里管权限）；附录 A 设置名称对照、附录 B Muse 批准四档与网页访问默认值 |
| [Hertz 接入 Muse]({{< relref "/docs/industry/sources/community/2026-11-13-hertz-decagon-gateway-muse" >}})、[温德姆开放库存]({{< relref "/docs/industry/sources/media/2026-10-22-skift-wyndham-ai-booking-agents" >}}) | 商家自建通道 |
| [Shop Pay 进 Muse]({{< relref "/docs/industry/sources/media/2026-10-31-allthingsmuse-shop-pay-off-platform" >}}) | Shop Pay 向智能体开放 |
| [信用卡黑五购物对照]({{< relref "/docs/industry/sources/media/2026-12-03-merkle-muse-dots-holiday-shopping-test" >}}) | 黑五浏览请求拦截 |
| [九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}}) | 继承宿主连接器的设置成本 |
| [AI Agents Library：Duet 与 Muse]({{< relref "/docs/industry/sources/community/2026-10-22-aiagentslibrary-duet-vs-muse" >}}) | 技能、连接器、权限三个概念的区分 |
| [财经网科技：大厂比拼事务管理]({{< relref "/docs/industry/sources/media/2026-11-06-caijingwang-transaction-management" >}}) | 同一任务需要不同授权 |
| [Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}}) | 五款插件数、宿主生态差别、连接断开时是否告知、品牌方限制 |
| [三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}}) | 三款同一 Gmail 与日历的检查频率、日程改写不确认 |
| [Nile：三款购物实测]({{< relref "/docs/industry/sources/community/2026-12-08-nile-shopping-agents-test" >}}) | 三款购物同题、Instinct 看不到 Amazon 价格、商家通道与费用对照 |
| [四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}}) | 个人账号混用、Amazon 比价、读写云盘文件 |
| [四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}}) | 四款的新工单唤醒方式（MCP Events、Webhook、常驻程序） |
| [ShellOrScreen 基准实测]({{< relref "/docs/industry/sources/community/2026-12-02-shell-or-screen-personal-assistant-benchmark" >}}) | 通道规则几乎不改变成功率 |
| [Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}}) | 购物协议流水线、外部智能体交易量、授权阶梯、「一半看生态」 |
| [Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}}) | 生态原生、独立代理、身份优先三条路线；「怎么连」与「谁授权」 |
| [Muse 平台守卫战]({{< relref "/docs/industry/sources/media/2026-12-10-muse-platform-guard-wars" >}}) | 「用戶授權，並不等於平台授權」、电商平台的两难、系统层竞争的判断 |
| [构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}}) | 智能体所有与用户所有的连接、凭据网关、权限交集、授权暂停 |
| [九款个人智能体横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}}) | 从一个低风险应用开始的建议 |
| [七款智能体对照]({{< relref "/docs/industry/sources/community/2026-12-01-six-agents-compared-explained-ai" >}}) | Workspace Team Minis 的自有账号 |
| [个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}}) | 集成式智能体与苹果的判断 |
| [W3C 智能体协议社区组]({{< relref "/docs/industry/sources/community/2025-09-06-w3c-ai-agent-protocol-cg" >}}) | 智能体协议社区组的身份与授权工作 |
| [Toolformer 论文]({{< relref "/docs/industry/sources/community/2023-02-09-toolformer-self-taught-tools" >}})、[MCP 发布]({{< relref "/docs/industry/sources/official/2024-11-25-model-context-protocol" >}})、[Claude Agent SDK]({{< relref "/docs/industry/sources/official/2025-09-29-claude-agent-sdk" >}})、[Manus Projects 连接器]({{< relref "/docs/industry/sources/official/2025-12-19-manus-projects-connectors" >}}) | 工具接入的前史：Toolformer、MCP 发布、Agent SDK、Manus Projects 连接器 |
| [K姐研究社：错位的生意]({{< relref "/docs/industry/sources/community/2026-10-20-kjie-mismatched-business" >}})、[腾讯科技：PA 这次能成吗]({{< relref "/docs/industry/sources/media/2026-10-26-tencent-tech-can-it-work" >}})、[周某人随笔：在中国难火]({{< relref "/docs/industry/sources/community/2026-10-25-zhoumouren-why-hard-in-china" >}}) | 封堵的经济逻辑、A2A 路线 |
