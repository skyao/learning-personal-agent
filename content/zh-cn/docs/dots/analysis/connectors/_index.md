---
title: "OpenAI Dots：连接器"
linkTitle: "连接器"
weight: 40
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  dots 复用 ChatGPT 插件生态（12-02 官方称插件目录 10,000 多个），另有云端浏览器和本地电脑两条路径；12 月加入 1Password 登录、ChatGPT Wallet 付款、Salesforce 的 MCP 插件，12-08 起 dot 有了不必连接 Gmail 的自有邮箱，12-17 起可接 iPhone 的提醒事项、通讯录、家庭和闹钟；Wallet 12-31 暂时不可用。常见 SaaS 顺利，但连接断开时 dot 不一定主动说；平台拦截仍在，同时 OpenAI 12-03 宣布与韩国 8 家平台对接。
---

## 概要

- 连接应用的主要机制是 ChatGPT 的插件生态：发布时官方称可连接 4,000 多个应用，12-02 官方稿写插件目录有 10,000 多个插件。插件权限在 dots、ChatGPT、ChatGPT Work、Codex 之间共享，12 月的用户实测也确认应用连接在 ChatGPT 本体的插件设置里做，此前连过的邮箱新建的 dot 也能读。第三方的数字仍不统一：Bloomberg 12-09 写插件超过 10,000 个（含 iCloud Mail 与 iCloud Calendar），12 月的几篇横评仍沿用 4,000 多个应用。
- 插件之外，dot 还可以用云端浏览器登录网站操作，或通过已连接的电脑使用本地文件、应用和浏览器。浏览器路径会绕过插件的只读限制，官方提醒两边的账户权限都要检查。OpenAI 称在与网站方合作扩大无插件网站的覆盖。
- 12 月新增四类接入：经用户批准用 1Password 或 ChatGPT 密码管理器登录网站（密码不显示给模型）；ChatGPT Wallet 代付（美国）；Salesforce 通过新的 MCP 服务器提供增强版插件，在 dots 中原生运行；12-08 起 dot 有自己的 @dotmail.com 邮箱（先向 Pro、Business 推出），用户转发邮件即可交代任务，不需要连接 Gmail 或 Outlook；12-15 起扩到 Plus，并可代用户给他人发邮件。12-17 又为 Plus、Pro 加入 iPhone 提醒事项、通讯录、家庭、闹钟四个插件。
- 实测中常见 SaaS（Gmail、Slack、日历、Figma、Drive 等）基本可用，设置比自托管产品简单；非 Gmail 邮箱和自定义 MCP 摩擦较大，本地 MCP 进程无法在云端运行。Bloomberg 一个月的实测指出，连接断开时 dot 不一定主动告知，要追问才知道需要刷新 Google 连接；Uber 与 Lyft 比价也做不到。XDA 作者没能把第二个 Asana 账号接进 ChatGPT，学校的 Outlook 邮箱要管理员批准。
- 平台拦截仍在：a16z 的测试中 Muse、Instinct、Dots 在亚马逊的每一次结账尝试都被挡住；国内电商中淘宝被云端浏览器访问限制拦住。Merkle 11 月底的黑五测试中，一家零售商挡下了智能体全部 158 次浏览请求。另一方面，OpenAI 12-03 宣布 dots 与 Olive Young、Musinsa 等韩国 8 家平台正式对接，可在对话里比较商品、查库存后加入购物车，结账仍在各平台；这是资料中第一条 dots 与电商、旅行平台合作的报道。
- 资料中没有 dots 专属的第三方开发者接入方式；商家侧有 Wallet 的 Commerce Partner Playbook。一位开发者的实测显示，dot 可以通过 MCP Events 订阅外部服务的事件，此前综述指出的缺少 webhook 触发的问题因此有了一条变通路径（是否通用未见官方说明）。

## 插件、浏览器、本地电脑三条路径

| 路径 | 说明 | 资料 |
| --- | --- | --- |
| 插件（应用连接） | 使用为用户账户安装并启用的受支持插件，如 Gmail 找邮件、Google Drive 读写文档、GitHub 调查问题并准备 PR；权限在 ChatGPT「插件」标签页统一管理 | [文档：连接计算机和应用]({{< relref "/docs/dots/sources/official/2026-11-05-docs-computers-and-apps" >}})、[隐私常见问题]({{< relref "/docs/dots/sources/official/2026-11-05-help-dots-privacy-security-faqs" >}}) |
| 云端浏览器 | 在 dot 的云端浏览器中登录网站操作，可使用已登录的会话 | [文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}}) |
| 已连接的电脑 | 本地文件、命令、桌面应用；云端浏览器被拦截时改用本地浏览器；本地技能需要已连接电脑 | [帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}}) |

消息渠道（Slack、短信，以及 12-08 起的 dot 自有邮箱）与应用连接相互独立，连接渠道不会授予收件箱或电脑访问，详见[交互渠道]({{< relref "/docs/dots/analysis/channels" >}})。官方文档 11-28 起删去了 Microsoft Teams 渠道（[文档：给你的 dot 发消息]({{< relref "/docs/dots/sources/official/2026-11-05-docs-message-your-dot" >}})、[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}}) 资料页收录说明记载）。已连接的服务支持时，可以让 dot 对特定事件作出响应（例如 Slack 频道里出现新的错误报告），但仅仅连接来源不会自动开始监控（[文档：任务与记忆]({{< relref "/docs/dots/sources/official/2026-11-05-docs-tasks-and-memory" >}})）。

「4,000 多个应用」出自发布稿（[推出 dots]({{< relref "/docs/dots/sources/official/2026-09-29-introducing-dots" >}})），媒体普遍照引。Cyera 让 dot 自列可用工具，得到约 270 项，其中 GitHub 一组接近 90 个（含合并 PR、开启自动合并），还有 Slack 发消息、搜索公开与私有频道等工具（[Cyera]({{< relref "/docs/dots/sources/community/2026-10-14-cyera-dots-double-edged-sword" >}})）。两个数字的口径不同：前者是可连接的应用，后者是某个用户已连接应用暴露的工具。

12 月的第三方资料里，三种口径并存：

| 资料 | 写法 | 口径说明 |
| --- | --- | --- |
| [Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})（12-09） | 插件「超过 10,000 个」，值得注意的有 iCloud Mail 和 iCloud Calendar，其他集中在电商、外卖、交通和娱乐 | 记者一个月实测，与 12-02 官方稿一致 |
| [Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}})、[十款常驻智能体对照]({{< relref "/docs/industry/sources/community/2026-12-03-beyond-chatbot-always-on-agents" >}})（12-03） | 10,000 多个插件 | 案头整理 |
| [史旺基九款代理比較]({{< relref "/docs/industry/sources/community/2026-12-10-swanky-personal-agents-compared" >}})（12-10）、[NeatRead 四款实测对照]({{< relref "/docs/industry/sources/community/2026-12-12-neatread-duet-dots-muse-grok" >}})（12-12）、[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})（12-02） | 4,000 多个应用 | 沿用发布稿 |
| [英国 Plus 实测]({{< relref "/docs/dots/sources/community/2026-12-18-my2cents-hands-on" >}})（12-18） | 两个数字都引，推测 10,000 多个「很可能是整个插件目录」 | 个人实测者的判断 |
| [个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})（12-10） | 「數千個外掛，可調用 Codex」 | 未给具体数字 |

同一篇 Bloomberg 报道给出的对照是：Duet 超过 6,000 个、Grok Bot 超过 500 个、Muse 超过 60 个，Gemini 的第三方连接器最少（[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})）。各家口径（插件、应用、连接器）不同，只能看量级。

## 实测：常见 SaaS 顺利，非标准接入费力

Slide Factory 的第一天实测（2026-10-03）最详细（[Slide Factory 第一天]({{< relref "/docs/dots/sources/community/2026-10-03-slidefactory-dots-first-day" >}})）：

- Slack 和日历可读，dot 从中发现了预算外的讨论和会议冲突；但它在确认能否发私信之前就先宣布连接成功，给同事发 Slack 私信失败，改走明确的途径才成功。
- 作者用 Zoho 邮箱加 Apple Mail 和 Outlook，dot 误以为对方用 Gmail，设置失败并给出三个格式错误的链接，邮件和改期未完成。
- 完成 Google 登录和设备批准后，dot 能通过浏览器访问客户的 GA4 与 Search Console，但浏览器登录没有把 Google API 连接到另一个 SEO 服务。
- 自定义 MCP：本地 Node 进程在云端跑不了，需改用托管端点；配置要在桌面端 MCP 设置和网页端插件设置之间来回切换；服务器新增工具后，要重装插件才能看到。接入后完成了 44 页与 111 页的抓取。
- 作者的结论是常见 SaaS 应用阻力较小，非 Gmail 邮箱和自定义 MCP 占去了大半个下午。

其他实测：Pat Simmons 报告 Dots 可以切换到 Codex Chrome 扩展、使用用户自己的 Chrome 进入 Amazon；在 FlightHub 的机器人检查上 Muse 和 Dots 都被拦，Grok Bot 通过（[Pat Simmons]({{< relref "/docs/industry/sources/community/2026-10-06-pat-simmons-grok-muse-dots" >}})）。Claire Vo 的九项任务中，Dot 借助 Slack 和 Figma 连接完成回复和缩略图任务（[ChatPRD 九项任务]({{< relref "/docs/industry/sources/community/2026-10-29-chatprd-four-agents-nine-tasks" >}})）。

12 月的实测补充了几处细节：

- 应用在哪里连：業務システム.com 的作者模拟一家中小企业、在 Plus 上实测（12-11 至 12-12），应用连接在 ChatGPT 本体设置的插件一项里做，不在 dot 页面；连接在 ChatGPT、Work、Codex、dot 之间共享，以前连过的邮箱，新建的 dot 也能读。创建 dot 时引导页建议连接 Microsoft 的邮件、日历、SharePoint、Teams，其中邮件一项默认已打开。插件页的默认权限初始全部设为「始终确认」，作者又把邮件与日历的变更设为须批准，约 3 小时的测试中被要求批准约 10 次，只是读取受注台账也要批准（[中小企业实测 dot]({{< relref "/docs/dots/sources/community/2026-12-12-dots-plus-small-business-test" >}})）。另一位用户首次设置时，日历与云端硬盘已显示为已连接，作者选择了「不连接额外插件，继续」（[Dots 新手实测与通知]({{< relref "/docs/dots/sources/community/2026-12-08-dots-plus-first-use-notifications" >}})）。
- 登录与多账号：Nikhil Shukla 让 Dot 和 Duet 在某平台注册并填表，Duet 拒绝注册，Dot 把「使用 Google 登录」的提示带到他面前，批准一次后继续填完表单；他还称 Dot「能在一项任务中查看多个已连接的 Gmail 收件箱」，而他用的 Duet 预览版一次只能连一个 Gmail 账户（[Duet 对 Dots 创始人实测]({{< relref "/docs/industry/sources/community/2026-12-07-claude-duet-vs-openai-dots-nikhil-shukla" >}})）。
- 集成参差：Bloomberg 记者一个月实测，Dots 与 Google Docs 等效率应用配合良好，也能用 ChatGPT 的个人财务插件生成每周信用卡支出报告；但比较 Uber 与 Lyft 的打车价格时做不到，dot 建议回普通聊天会话逐个查看这些插件，「因为它无法访问它们的交互式价格信息」。因为有 iCloud Mail 与 Calendar 插件，设备不在线时 Dots 也能管理收件箱和日历，Muse 与 Grok 的邮件日历整合只在 Mac 开着时有效；但 Muse、Grok 的 iPhone 应用能整合 Apple Home，「而 Dots 不能」（[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})）；12-17 的家庭插件补上了这一项（[发布说明：iPhone 四插件]({{< relref "/docs/dots/sources/official/2026-12-17-relnotes-iphone-plugins" >}})）。
- 机票来源：朝鲜 Biz 的韩国实测中，查仁川往返纽约机票时 Dots 从 Expedia 搜索并推荐 2 个航班，Muse 用 Google Flights 给出 4 个，Pickle 用 Naver 机票给出 3 个（[Muse 等三款 AI 秘书实测]({{< relref "/docs/industry/sources/media/2026-12-10-muse-pickle-dots-korea-test" >}})）。
- 第二个账号与单位邮箱：XDA 作者花了很长时间也没弄清怎么在不解除第一个 Asana 账号的情况下把第二个接到 ChatGPT，最后放弃，同一件事在 Duet 里几秒完成；学校的 Outlook 账号登录时显示 ChatGPT 需要管理员批准（[XDA 一个月对比长测]({{< relref "/docs/industry/sources/media/2026-12-30-xda-duet-dots-month" >}})）。这与上面 Nikhil Shukla 所说能查看多个 Gmail 收件箱并不冲突，多账号支持可能因插件而异，官方没有列表。
- 连了什么要先看：Allen 的 dot 一打开就同时连着日常和测试两个信箱，因为连接与 ChatGPT 共用；作者先指明只用哪一个，dot 才照做，并回报没有读另一个（[Allen 三助理实测]({{< relref "/docs/industry/sources/community/2026-12-23-allen-duet-muse-dot" >}})）。
- 价格来源：Tom's Guide 的英国作者让 dots 比较 48 件食品杂货，dots 用购物篮比价工具定价，Muse 则在浏览器里逐家打开门店，耗时更长、价格也更高（[Dots 与 Muse 省钱实测]({{< relref "/docs/industry/sources/media/2026-12-28-tomsguide-dots-muse-save-100" >}})）。

## 连接断开时不一定主动告知

Bloomberg 的实测指出，后台出了问题、影响 dot 建议任务的能力时，它「并不总会通知你」：记者发现 dot 没有察觉一处邮件与日历的不一致，追问后才得知需要刷新与 Google 账户的连接。同一篇报道中，记者更改 Google 密码导致日历连接断开时，Grok Bot 立刻通知了他（[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})）。官方的做法是在排障说明里让用户自己检查：插件是否连到正确的账号、权限是否包含所需操作、连接是否过期（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})）。这是单个记者的报告。

## dot 自有邮箱：不经 Gmail 或 Outlook 插件的入口

12-08 起，dot 可以有自己的 @dotmail.com 地址，用户把任务、邮件线程或附件转发给它，或在邮件中抄送它，「你不需要连接自己的 Gmail 或 Outlook 收件箱」（[dot 邮箱设置指南]({{< relref "/docs/dots/sources/official/2026-12-08-help-dot-email" >}})）。给 dot 一个地址不会让它访问收件箱的其他部分（[文档：给你的 dot 发消息]({{< relref "/docs/dots/sources/official/2026-11-05-docs-message-your-dot" >}})）；只有所有者能通过邮件下达任务，dot 可以回复所有者包含的人，上线时不能从自己的地址主动给其他人发新邮件，12-15 起在 Plus、Pro、Business 上可以（[发布说明：邮箱扩 Plus]({{< relref "/docs/dots/sources/official/2026-12-15-relnotes-email-plus" >}})）；管理员单独关闭 Gmail 或 Outlook 不会禁用 dot 的邮箱（[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})，12-08 版）。邮箱先向 Pro 和 Business 推出，12-15 起向 Plus 推出，Enterprise 取决于工作区设置（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})、[发布说明：邮箱扩 Plus]({{< relref "/docs/dots/sources/official/2026-12-15-relnotes-email-plus" >}})）。上面那位作者据此建议，不放心把真实收件箱连给 dot 的公司可以从转发邮件开始（[中小企业实测 dot]({{< relref "/docs/dots/sources/community/2026-12-12-dots-plus-small-business-test" >}})）。

推断：自有邮箱把连接整个收件箱换成按封转交，授权粒度比 Gmail 插件细，正好对应资料缺口里授权能否细到单个对象的问题；但它只覆盖邮件，日历、文件等仍要走插件。渠道层面的细节见[交互渠道]({{< relref "/docs/dots/analysis/channels" >}})。

## 平台拦截

据 36 氪转述 The Verge，亚马逊以「持续访问」违反网站政策为由抵制 Muse，xAI 的 Grok、Instinct 和 OpenAI 的 Dots 也无法访问亚马逊（[36 氪]({{< relref "/docs/industry/sources/media/2026-10-21-36kr-agents-blocked" >}})）。这与 Pat Simmons 通过本地 Chrome 进入 Amazon 的报告不矛盾：前者应指云端浏览器，后者走的是用户本地浏览器，但资料没有明确区分。

国内场景中，一位用户 11 天实测发现京东价格可以持续监控，淘宝在云端浏览器里被访问限制拦住，拼多多没有网页端；作者认为 Dots 在国内「水土不服」，因为最多的上下文在微信里（[靖轩：深度体验 11 天]({{< relref "/docs/industry/sources/community/2026-10-10-jingxuan-dots-11-days" >}})）。另一篇评论的说法是「Agent能做什么，最终取决于平台愿不愿意开门」（[奈氏：到底能干什么]({{< relref "/docs/industry/sources/community/2026-10-15-naishi-what-can-it-do" >}})）。

Merkle（Dentsu 旗下代理公司）在 2026 年黑五与网络星期一期间给 Muse 和 Dots 各一张信用卡，在 Walmart、Target、Best Buy、Amazon 购物，两者合计 22 单。据 Marketing Brew 转述 Merkle 美洲区 CTO Daniel Knauf，一家未具名零售商拦截了智能体浏览其平台的全部 158 次请求，另一家近 150 次请求中只放行 3 次；他建议品牌区分好坏机器人流量而不是一律拦截，并以 Walmart 为智能体单独设通道和画像的网关为例（[信用卡黑五购物对照]({{< relref "/docs/industry/sources/media/2026-12-03-merkle-muse-dots-holiday-shopping-test" >}})）。文章没有按智能体拆分拦截次数，也没有说明各家实际下了几单，与 a16z 亚马逊结账全部被挡的结果无法直接对照。

CNET 11-25 的买菜实测也写到，Muse 和 Dots 能比价的网站有限，「一些商店和电商网站已屏蔽 AI 智能体访问其网址」（[Muse 与 Dots 买菜实测]({{< relref "/docs/industry/sources/media/2026-11-25-cnet-muse-dots-groceries" >}})）。日本中小企业场景的同题实测（12-12）则是另一种结果：比较安全鞋价格时，四款中只有 Dots 打开了 Amazon，但它自己把要找的厂商缩小到 2 家，第一名比 Muse 和 Gemini 找到的最低价高 1,465 日元（[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})）。这与 a16z 的结果不矛盾：前者是浏览比价，后者是结账。

OpenAI 12-03 宣布 dots 与韩国 8 家平台正式对接：Olive Young、Musinsa、NOL、G마켓、Kurly、Yogiyo、教保文库、Hana Tour，覆盖时尚美妆、买菜外卖、生活用品与图书、旅行。用户可以在对话中查找、比较各平台的商品与服务，确认库存、配送日程与能否到店自取后加入购物车；「最终确认购买和付款须由用户在各平台亲自完成」。配图注为 Musinsa 购物插件的使用示例，dots 同日起向韩国 Plus 用户开放（[AI타임스：韩国 8 家平台对接]({{< relref "/docs/dots/sources/media/2026-12-03-aitimes-dots-korea-eight-partners" >}})）。这则消息刊在 AI타임스 的新闻稿栏目，openai.com 上没有找到对应公告页。朝鲜 Biz 12-10 的实测文转述了这一合作，同文把 KORAIL 阻断 Pickle 订票、Naver 限制账号登录关联作为对照（[Muse 等三款 AI 秘书实测]({{< relref "/docs/industry/sources/media/2026-12-10-muse-pickle-dots-korea-test" >}})）。资料中没有 OpenAI 对被拦截的回应。

推断：韩国的合作与 12-02 官方稿列出的 Walmart、Instacart 等合作应用（[dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}})）方向一致，说明 OpenAI 在用合作换通道；AI타임스 的图注显示至少 Musinsa 走的是购物插件，而不是 Wallet 商家接入或浏览器放行；其余 7 家的接入形式资料没有逐一写明。

## 生态：沿用 ChatGPT 插件，取向偏工作

官方资料对第三方的开放只写到沿用 ChatGPT 插件和现有插件权限，企业通过「插件控制」管理可用的应用和操作（[管理员指南]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-admin-guide" >}})），没有 dots 专属的开发者接入或审核规则。第三方对比把 Dots 归为偏工作工具（Codex、Slack、发票和文档）的一类，与偏个人杂事和购物的 Muse 相对（[入门成本对比]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}})）；也有综述指出 Dots 的文档没有提到 webhook 触发，新的 GitHub issue 不会立刻唤醒 dot，对事件驱动的开发者场景是缺口（[主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}})）。12-13 一位开发者的实测给出了一条路径：他自建的工单系统支持 MCP Events，Dots 订阅「message.received」事件后，ChatGPT 自动把接收通知的回调网址交给该系统，用户不需要自己粘贴网址；同一测试中 Grok Bot 用 Webhook 启动 Routine（[四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}})）。这是单个用户在自建服务上的实测，官方文档没有写 MCP Events 的支持范围。

企业身份管理方面，SFEIR 12-11 引 Microsoft 的说明指出，OpenAI 的 dot「并不会自动出现在」Microsoft Agent 365 的注册表中，在其他地方构建的智能体需要额外的登记步骤（[智能体身份两种模型]({{< relref "/docs/industry/sources/community/2026-12-11-sfeir-agent-identity-cue" >}})）。

推断：OpenAI 没有为 dots 另建连接器体系，而是把 ChatGPT 已有的插件、Codex 的本地能力和 Work 的云端浏览器拼在一起。这让 dots 发布时就有较大的覆盖面，但连接器的质量和授权逻辑继承自各个产品，用户需要在多个设置页之间管理。

## 授权的三层与断开后的残留

官方把对 dot 的限制分为三层：插件控制（哪些应用和操作可用）、应用权限（何时需要批准）、各服务自身的授权（[帮助中心：工作区管理]({{< relref "/docs/dots/sources/official/2026-11-05-help-manage-dots-in-workspaces" >}})）。读取权限不等于发送权限，「仅启用应用并不等于授权发送」（[管理员指南]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-admin-guide" >}})）；12-13 版帮助页的排障一节也写「读取信息的权限可能不包括更改信息或发送消息的权限」（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})）。但只读插件只限制通过该插件做的事；开启云端浏览器后，dot 仍可能通过网站上登录的账户修改内容，官方提醒两个账户的权限都要检查（[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})）。浏览器路径本身能管的是去不去：管理员可以关闭「使用浏览器」整体停用云端浏览器（[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})），Agent security 中的网站允许与屏蔽列表也适用于 dot 的云端浏览器（[帮助中心：工作区管理]({{< relref "/docs/dots/sources/official/2026-11-05-help-manage-dots-in-workspaces" >}})）；安全文档还写到网站规则将允许管理员按网站设置上传与下载权限，但「在获准的网站内，dot 的访问还取决于在那里登录的账号」（[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})）。与 Muse 相比，dots 的浏览器控制在管理员一侧、按域名放行或屏蔽，Muse 在用户一侧、靠询问与按网站放行，两家都没有按网站设只读（[Muse：连接器]({{< relref "/docs/muse/analysis/connectors" >}})）。自定义规则可以要求确认或阻止某些操作，但不能授予访问，也不能凌驾于内置安全要求（[文档：控制你的 dot]({{< relref "/docs/dots/sources/official/2026-11-05-docs-controls" >}})）。The New Stack 12-02 举了一个例子：做缺陷分流的团队可以把基于 MCP 的 Apps SDK 集成限制为只向 Linear 工单追加测试结果，但有浏览器访问权限的 dot 可能按账号权限重新分配或关闭同样的工单（[Enterprise 默认开启 dots]({{< relref "/docs/dots/sources/media/2026-12-02-the-new-stack-dots-plus-enterprise" >}})）。

连接过期时，帮助页要求用户打开重新连接请求并重新连接（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})）。断开插件只停止新的信息共享，dot 已了解的信息保留在它的上下文中，只有删除或重置 dot 才能清除（[安全博客]({{< relref "/docs/dots/sources/official/2026-09-29-how-we-build-safety-into-dots" >}})）；12-08 版安全文档的说法是撤销来源权限只限制将来的访问，「这不能证明保留的上下文已被删除」（[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})）。Slack 的情况更复杂：关闭 dot 的 Slack 身份不会移除它通过所有者 Slack 插件获得的访问，离职交接时两处都要检查；工作区管理页（12-10 版）写明管理员看到的「连接状态仅供参考」，不提供撤销 Slack 或已连接计算机访问权限的控制（[帮助中心：工作区管理]({{< relref "/docs/dots/sources/official/2026-11-05-help-manage-dots-in-workspaces" >}})）。Cyera 据此建议把 dot 当作「特权内部身份」管理：少连应用、用完撤销、限定频道范围、给仓库设分支保护（[Cyera]({{< relref "/docs/dots/sources/community/2026-10-14-cyera-dots-double-edged-sword" >}})）。

## 12 月的新接入：密码管理器、Wallet、Salesforce

登录：12-02 起，经用户批准，dot 可以使用 ChatGPT Password Manager、已连接的 1Password 保险库或 iOS、Android 本机密码管理器里保存的登录信息（[发布说明：Plus 与欧洲]({{< relref "/docs/dots/sources/official/2026-12-02-relnotes-dots-plus-eea" >}})）。1Password 中的密码不向模型显示，可以在登录时或「设置 > 密码」中连接个人账号，随时断开；同一能力也向 ChatGPT Work 开放（[发布说明：1Password 登录]({{< relref "/docs/dots/sources/official/2026-12-02-relnotes-1password-dots" >}})）。12-13 版帮助页补充：Plus、Pro、Business 的 dot 都可用，但需要托管在 1password.com 上的个人账号，Business 工作区也一样（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})）；工作区管理页把「Use password manager」列为与云端浏览器分开的一项控制（[帮助中心：工作区管理]({{< relref "/docs/dots/sources/official/2026-11-05-help-manage-dots-in-workspaces" >}})）。Ai Klaar 指出这对欧洲公司是个限制：托管在 1password.eu 或受管 Business 保险库里的登录信息用不上（[Ai Klaar dots 欧洲核查]({{< relref "/docs/dots/sources/community/2026-12-31-aiklaar-dots-europe" >}})）。

付款：ChatGPT Wallet 11-13 推出，首批只在 dots 中使用。商家侧的 Commerce Partner Playbook 列出的接入方式有认领商家资料并上传商品数据源、配置 CDN 和防火墙识别 Web Bot Auth 签名请求、与 Forter、Riskified、Stripe 等风控和支付方合作、构建插件或添加 WebMCP 工具；官方同时写明「浏览器访问不需要插件或商品数据源」（[推出 ChatGPT Wallet]({{< relref "/docs/dots/sources/official/2026-11-13-introducing-chatgpt-wallet" >}})）。帮助页提醒「Wallet 可能无法在每家商店完成结账」，购买失败时先看商家的订单确认，再直接向商店尝试别的付款方式（[帮助：ChatGPT Wallet]({{< relref "/docs/dots/sources/official/2026-11-13-help-chatgpt-wallet" >}})，12-10 版）。12-31 版页首改写为 Wallet 暂时不可用、正在恢复，没有说明原因（[帮助：ChatGPT Wallet]({{< relref "/docs/dots/sources/official/2026-11-13-help-chatgpt-wallet" >}})）。安全设计见[安全]({{< relref "/docs/dots/analysis/security" >}})。

企业应用：Salesforce 与 OpenAI 的「ChatGPTforce」合作中，增强版 Salesforce in ChatGPT 插件通过 Salesforce 新的 MCP 服务器连接，含销售、营销、收入运营技能；Tableau 插件、MuleSoft MCP Bridge 同时可用，「插件在 OpenAI 的 dots 中原生运行」，能否使用取决于套餐和工作区（[ChatGPTforce 发布]({{< relref "/docs/dots/sources/official/2026-12-02-chatgptforce" >}})）。同日的发布说明称更新 Sales Cloud、Marketing Cloud、Revenue Cloud 记录的工作流为测试版，管理员控制哪些工具可以改记录，Salesforce 仍执行所连账号的权限、校验规则和审批（[发布说明：Salesforce 工作流]({{< relref "/docs/dots/sources/official/2026-12-02-relnotes-salesforce-workflows" >}})）。

iPhone 系统应用：12-17 起，iPhone 上的 Plus 与 Pro 用户可以让 ChatGPT 或 dot 查联系人并建提醒、关灯、设闹钟；让 dot 连接，或在插件目录选择应用并查看它请求的权限。闹钟只在闹钟插件的设置里管理，不进系统时钟（[发布说明：iPhone 四插件]({{< relref "/docs/dots/sources/official/2026-12-17-relnotes-iphone-plugins" >}})）。设备一侧见[设备]({{< relref "/docs/dots/analysis/devices" >}})。

官方举例的消费类合作应用有 OpenTable、Instacart、DoorDash、Walmart、Best Buy、Shop，工作类有 Figma、HubSpot、Atlassian、SharePoint、Google Drive（[dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}})）。

## 第三方观察：设置简单，但很少主动接应用

AIMultiple 的对照测试中，dots 只要点几下，直接用 ChatGPT 自带的 Gmail 与 Drive 连接，不需要 Google Cloud 项目；Hermes 要自建 Google Cloud 登录应用和密钥文件（[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})）。Offhand 的对照称 dot 支持 ChatGPT 插件和 MCP 服务器，连接数量未公布（[五款智能体并排对照]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}})）；另一份对照写「未记录 dot 专属 API」（[Muse 替代品对照]({{< relref "/docs/industry/sources/media/2026-11-25-meta-muse-alternatives-9-agents" >}})）。在 Slack 中 dot 只回应所有者，他人的私信或 @ 不会触发工作，也没有共享的多用户 dot（[AgentConnect：路由与权限]({{< relref "/docs/industry/sources/community/2026-11-23-agentconnect-always-on-routing" >}})）。

a16z 与 The Prompting Company 的购物测试（10-22 至 11-08，11,307 次完成的运行）观察到（[B2A 经济：智能体购物]({{< relref "/docs/industry/sources/community/2026-11-23-b2a-economy-how-agents-buy" >}})）：

- Dots 主动提出连接应用的比例低于 1%（Grok Bot 5%），智能体主要靠自己的商品目录和浏览器。
- Dots 与 Muse 用自研搜索，Grok Bot、Instinct 用 Exa；Dots 在 11.4% 的运行中引用专业产品评测，其他智能体都不超过 3.7%。
- 在亚马逊，Muse、Instinct、Dots 的每一次结账尝试都被挡住，Grok Bot 每次能走到购物车。
- 让 Dots 选图像生成工具时，它查到 Midjourney 的准则几乎禁止自动化，转而选择有 API 和官方 MCP 的 Ideogram。作者以此说明面向智能体的 API 与 MCP 会影响智能体选择哪家服务。

## 资料缺口

- 插件目录的清单（4,000 多个应用与 10,000 多个插件的口径差别，12 月第三方仍两种数字并用），以及哪些支持写入操作。
- 第三方开发者为 dots 发布插件的方式、审核与分成规则。
- 哪些插件支持同一服务的多个账号；iPhone 四个插件的实测，以及 dot 在后台能否调用它们。
- ChatGPT Wallet 12-31 暂停的原因与恢复时间。
- 自定义 MCP 的官方接入说明（目前只有 Slide Factory 一例实测和 Offhand 的一句话）。
- OpenAI 对亚马逊等平台拦截的回应；与网站方合作覆盖无插件网站的名单；韩国 8 家平台对接在 openai.com 上的公告、除 Musinsa 外各家的接入形式，以及加入购物车的独立实测。
- 连接断开或过期时 dot 是否、何时主动通知用户（Bloomberg 报告不一定会说）。
- MCP Events 等事件订阅的官方支持范围（目前只有一例用户实测）。
- 连接器令牌的有效期、连接过期的触发条件，授权粒度是否细到文件夹或频道。

## 主要资料

- 官方：[文档：连接计算机和应用]({{< relref "/docs/dots/sources/official/2026-11-05-docs-computers-and-apps" >}})（三条路径）；[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})（浏览器与插件权限）；[帮助中心：工作区管理]({{< relref "/docs/dots/sources/official/2026-11-05-help-manage-dots-in-workspaces" >}})（三层授权）；[安全博客]({{< relref "/docs/dots/sources/official/2026-09-29-how-we-build-safety-into-dots" >}})（断开后的残留）。
- 媒体：[36 氪]({{< relref "/docs/industry/sources/media/2026-10-21-36kr-agents-blocked" >}})（亚马逊拦截）。
- 社区：[Slide Factory 第一天]({{< relref "/docs/dots/sources/community/2026-10-03-slidefactory-dots-first-day" >}})（接入实测）；[Cyera]({{< relref "/docs/dots/sources/community/2026-10-14-cyera-dots-double-edged-sword" >}})（工具清单与授权风险）；[靖轩：深度体验 11 天]({{< relref "/docs/industry/sources/community/2026-10-10-jingxuan-dots-11-days" >}})（国内平台）；[Pat Simmons]({{< relref "/docs/industry/sources/community/2026-10-06-pat-simmons-grok-muse-dots" >}})（本地 Chrome 访问亚马逊）。
- 2026-12 补充：[发布说明：1Password 登录]({{< relref "/docs/dots/sources/official/2026-12-02-relnotes-1password-dots" >}})（1Password 登录）；[推出 ChatGPT Wallet]({{< relref "/docs/dots/sources/official/2026-11-13-introducing-chatgpt-wallet" >}})、[帮助：ChatGPT Wallet]({{< relref "/docs/dots/sources/official/2026-11-13-help-chatgpt-wallet" >}})（Wallet 与商家接入）；[ChatGPTforce 发布]({{< relref "/docs/dots/sources/official/2026-12-02-chatgptforce" >}})、[发布说明：Salesforce 工作流]({{< relref "/docs/dots/sources/official/2026-12-02-relnotes-salesforce-workflows" >}})（Salesforce）；[B2A 经济：智能体购物]({{< relref "/docs/industry/sources/community/2026-11-23-b2a-economy-how-agents-buy" >}})（a16z 购物测试）；[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})（设置对照）。
- 2026-12-05 补充：[Enterprise 默认开启 dots]({{< relref "/docs/dots/sources/media/2026-12-02-the-new-stack-dots-plus-enterprise" >}})（插件限制与浏览器权限的差别）；[信用卡黑五购物对照]({{< relref "/docs/industry/sources/media/2026-12-03-merkle-muse-dots-holiday-shopping-test" >}})（Merkle 黑五测试中的零售商拦截）。
- 2026-12-13 补充：[dot 邮箱设置指南]({{< relref "/docs/dots/sources/official/2026-12-08-help-dot-email" >}})（dot 自有邮箱不需连接 Gmail）；[发布说明：Plus 与欧洲]({{< relref "/docs/dots/sources/official/2026-12-02-relnotes-dots-plus-eea" >}})（密码管理器种类）；[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})（插件数量对照、集成参差、连接断开不告知）；[Muse 等三款 AI 秘书实测]({{< relref "/docs/industry/sources/media/2026-12-10-muse-pickle-dots-korea-test" >}})（韩国 8 家平台合作）；[中小企业实测 dot]({{< relref "/docs/dots/sources/community/2026-12-12-dots-plus-small-business-test" >}})（插件设置与默认权限实测）；[Duet 对 Dots 创始人实测]({{< relref "/docs/industry/sources/community/2026-12-07-claude-duet-vs-openai-dots-nikhil-shukla" >}})（Google 登录与多个 Gmail 收件箱）；[四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}})（MCP Events 订阅）；[智能体身份两种模型]({{< relref "/docs/industry/sources/community/2026-12-11-sfeir-agent-identity-cue" >}})（Agent 365 注册）；[Muse 与 Dots 买菜实测]({{< relref "/docs/industry/sources/media/2026-11-25-cnet-muse-dots-groceries" >}})、[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})（商店屏蔽与 Amazon 比价）。
- 2026-12-15 补充：[AI타임스：韩国 8 家平台对接]({{< relref "/docs/dots/sources/media/2026-12-03-aitimes-dots-korea-eight-partners" >}})（韩国 8 家平台对接的一手出处：名单、加购物车、结账留在各平台）。
- 2027-01-01 补充：[发布说明：iPhone 四插件]({{< relref "/docs/dots/sources/official/2026-12-17-relnotes-iphone-plugins" >}})（iPhone 四个插件）；[发布说明：邮箱扩 Plus]({{< relref "/docs/dots/sources/official/2026-12-15-relnotes-email-plus" >}})（邮箱代发）；[帮助：ChatGPT Wallet]({{< relref "/docs/dots/sources/official/2026-11-13-help-chatgpt-wallet" >}})（Wallet 12-31 暂时不可用）；[XDA 一个月对比长测]({{< relref "/docs/industry/sources/media/2026-12-30-xda-duet-dots-month" >}})、[Allen 三助理实测]({{< relref "/docs/industry/sources/community/2026-12-23-allen-duet-muse-dot" >}})（多账号与默认带入的连接）；[Dots 与 Muse 省钱实测]({{< relref "/docs/industry/sources/media/2026-12-28-tomsguide-dots-muse-save-100" >}})（比价方式）；[Ai Klaar dots 欧洲核查]({{< relref "/docs/dots/sources/community/2026-12-31-aiklaar-dots-europe" >}})（1Password 限制）；[英国 Plus 实测]({{< relref "/docs/dots/sources/community/2026-12-18-my2cents-hands-on" >}})（插件数口径）。
