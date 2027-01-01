---
title: "OpenAI Dots：交互渠道"
linkTitle: "交互渠道"
weight: 50
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  dot 内置在 ChatGPT 中，入口有 ChatGPT 移动与桌面应用、桌面浏览器、Slack、短信测试版、自己的 @dotmail.com 邮箱（12-08 起 Pro 与 Business，12-15 起 Plus，可代用户给他人发信）、iOS 小组件和 Apple Watch（12-17 起），可在 ChatGPT 或 CarPlay 里通话。官方文档 11-28 起不再列 Teams。12-09 起 OpenAI 在小范围测试 dot 代用户给商家打电话。
---

## 概要

- dot 内置在 ChatGPT 中，没有独立 App。截至 2026-12-31 的官方资料，入口是 ChatGPT 移动应用、桌面应用、桌面浏览器（不支持移动端网页），以及 Slack、短信（iMessage / RCS）、dot 自己的邮箱、iOS 小组件和快捷指令，12-17 起还有 Apple Watch 应用；移动端新界面给 dot 一个底部标签页。官方文档在 2026-11-28 收集时已删去 Microsoft Teams，原因没有说明，第三方对照至 12 月仍把 Teams 列为渠道。
- 切换渠道不重置记忆，但各渠道的可见对话互不镜像；把私人信息带到共享频道前会先征求所有者同意。
- 短信是测试版，截至 2026-12-13 的帮助中心写明面向美国、加拿大、墨西哥的有限数量 Pro 用户，Plus、Business、Enterprise 不可用；经第三方服务商 Linq 收发，即使用 iMessage 或 RCS 也不是端到端加密。
- 2026-12-08 起 dot 可以有自己的邮箱（个人账号 @dotmail.com，工作区账号为工作区子域名），先向全球 Pro 与 Business 推出，12-15 起扩到 Plus，Enterprise 预览期默认关闭。只有所有者能用邮件给 dot 下任务；dot 通过自动审查后可不经确认回复所有者放进收件人、抄送栏的人，包括工作区外的人。12-15 起规则放宽：在 Plus、Pro、Business 上，dot 可以从自己的地址给他人发邮件并阅读回复，内容与对象已批准过的可不再询问，默认抄送所有者；此前的版本不允许。
- 2026-12-22 起 dot 可以跟随会议并转写：用用户电脑的音频，不以参会者身份加入，会中可私下给它发消息。只在 macOS 桌面应用，面向 Business 与 Enterprise。
- 用户可以在 ChatGPT 或 Apple CarPlay 里给 dot 打电话，dot 仍不能主动给用户打。2026-12-09 前后，OpenAI 帮助页与负责 Dots 的员工都说正在小范围测试让 dot 代用户给商家打电话，商家可登记退出；12-10 的韩国实测写 Dots 还不能拨外部号码。
- 在 Slack 中，dot 可以用所有者的账户行事，也可以有自己的 Slack 身份；只有所有者能指挥它。需要批准的动作不在短信或 Slack 里完成，而是发链接回到 ChatGPT 审阅。
- Codex CLI 的公开代码提交中出现了在终端里与 Dot 对话的开发中功能（默认关闭），官方尚未宣布。

## 一个 dot，多个入口

官方文档写明，用户可以在 ChatGPT 移动应用、桌面应用或桌面浏览器中创建 dot、发消息或打电话，「不支持移动端网页」；此外可通过 Slack（私信，或加入频道后在会话中提及）、电子邮件、短信，以及 iPhone 主屏小组件和苹果快捷指令联系它，在 dot 的个人资料中选择「添加」连接各种联系方式（[文档：给你的 dot 发消息]({{< relref "/docs/dots/sources/official/2026-11-05-docs-message-your-dot" >}})，12-08 版）。2026-11-04 的更新又加入了 iOS 从通知直接回复、从其他应用分享内容给 dot、用操作按钮打开 dot（[11 月 2–6 日更新]({{< relref "/docs/dots/sources/official/2026-11-04-docs-whats-new-november-2-6" >}})）。

各渠道之间的关系，官方的说法是：切换渠道不会重置 dot 的记忆，但 Slack 里只显示在那里交换的消息，ChatGPT 中的消息不会自动复制过去（[文档：任务与记忆]({{< relref "/docs/dots/sources/official/2026-11-05-docs-tasks-and-memory" >}})）。用户可以指定哪类更新走哪个渠道，例如例行进展留在 ChatGPT、需要决定的事带到 Slack（[文档：认识 dots]({{< relref "/docs/dots/sources/official/2026-11-05-docs-meet-dots" >}})）。连接消息渠道本身不授予收件箱、其他应用或本地计算机的访问权（[文档：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-docs-getting-started" >}})）。成员从另一台设备经消息渠道发请求时，dot 可以在已连接的电脑可用时启动附带该电脑的新会话（[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})）。

用户实测的说法与此一致：業務システム.com 作者 12 月 11–12 日在 Plus 上实测，写到从 ChatGPT 页面、手机应用、Slack 还是电话联系，接通的都是同一个 dot，手机浏览器不能用，手机上要走 ChatGPT 应用（[中小企业实测 dot]({{< relref "/docs/dots/sources/community/2026-12-12-dots-plus-small-business-test" >}})）；Explore AI Together 的 Plus 实测也写「手机网页浏览器里无法完成设置」（[Plus 实测：设置与用量上限]({{< relref "/docs/dots/sources/community/2026-12-03-dots-plus-setup-first-jobs-limits" >}})）。

媒体对没有独立 App 这一点看法不一。Wired 记者表示「更喜欢独立应用」，但认为手机小组件是不错的折中（[Wired 全面实测]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})）；甲子光年写「OpenAI的Dots则藏在ChatGPT中」，与 Muse、Today 的独立 App 对照（[甲子光年]({{< relref "/docs/industry/sources/media/2026-10-26-jazzyear-personal-agent-business" >}})）。Engadget 12-08 的对照指出，Dot 可以经 ChatGPT 移动应用和短信对话，也能打电话，而 Duet 要下载独立应用（[Duet 对 Dots]({{< relref "/docs/industry/sources/media/2026-12-08-claude-duet-vs-chatgpt-dots-engadget" >}})）。

推断：OpenAI 选择把 dot 放进已有的 ChatGPT 应用和办公协作工具，而不是另起一个 App，入口依赖 ChatGPT 的既有用户和企业办公场景。12-08 之前，短信是唯一不必打开 ChatGPT 或 Slack 的渠道，且范围最窄；邮箱上线后，付费用户多了一个覆盖面更广的同类入口（12-15 起含 Plus）。

## 短信：Pro 测试版，美加墨，经 Linq 收发

| 时间 | 状态 | 资料 |
| --- | --- | --- |
| 2026-09-29 | 发布稿列 ChatGPT、Slack、Teams，短信「即将推出」 | [推出 dots]({{< relref "/docs/dots/sources/official/2026-09-29-introducing-dots" >}}) |
| 2026-10-28 | 以测试版向美国 Pro 用户推出，iMessage 或 Android RCS，一对一，支持文字、照片、语音消息 | [发布说明：给你的 dot 发短信]({{< relref "/docs/dots/sources/official/2026-10-28-relnotes-texting-your-dot" >}})、[What's new：给你的 dot 发短信]({{< relref "/docs/dots/sources/official/2026-10-28-docs-whats-new-text-your-dot" >}}) |
| 2026-11-28 | Learn 文档的测试范围从美国扩到美国、加拿大、墨西哥 | [文档：给你的 dot 发消息]({{< relref "/docs/dots/sources/official/2026-11-05-docs-message-your-dot" >}})、[文档：认识 dots]({{< relref "/docs/dots/sources/official/2026-11-05-docs-meet-dots" >}}) |
| 2026-11-30 | 帮助中心短信一节扩写：覆盖美加墨、需 iMessage 或 RCS、经 Linq 处理、对话非端到端加密 | [帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}}) |
| 2026-12-02 | 帮助中心写明 Plus 不可用；官方稿写短信只对「符合条件的 Pro 用户」开放 | [帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})、[dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}}) |
| 2026-12-13 | 帮助中心补充：RCS 下手机与 Linq 之间也可能没有端到端加密 | [帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}}) |

截至 2026-12-13 的帮助中心写明，短信以测试版面向美国、加拿大和墨西哥的「有限数量 Pro 用户」，「在 Plus 上或在 Business 或 Enterprise 工作区中不可用」；Pro 用户在 dot 的个人资料里看不到「短信」一项，说明还没轮到。需要 iMessage 或 RCS，普通 SMS 不受支持，从已连接号码发 SMS 可能收到自动回复，要求改用 iMessage、RCS 或 ChatGPT 应用（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})）。短信设置可以在 ChatGPT 移动应用、桌面网页版或桌面应用中完成（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})、[文档：给你的 dot 发消息]({{< relref "/docs/dots/sources/official/2026-11-05-docs-message-your-dot" >}})）。

短信由第三方消息服务商 Linq 收发。帮助中心写明，因为 Linq 在消息到达 OpenAI 的途中处理这些消息，即使用 iMessage 或 RCS，对话也「不是端到端加密」的；Linq 投递后不保留内容，可能保留时间戳和投递状态等有限信息，OpenAI 把短信作为 dot 对话的一部分存储（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})）。dot 只能给所有者发短信，也只有所有者能给它发，开通短信不会让 dot 或 OpenAI 读到用户的其他短信；短信中的 dot 与应用内的 dot 共享上下文和插件（[发布说明：给你的 dot 发短信]({{< relref "/docs/dots/sources/official/2026-10-28-relnotes-texting-your-dot" >}})、[文档：给你的 dot 发消息]({{< relref "/docs/dots/sources/official/2026-11-05-docs-message-your-dot" >}})）。dot 会主动发短信，渠道由它根据上下文选择，用户可以改变规则。需要批准时，dot 发一个链接，用户在 ChatGPT 中审阅请求。截至 12-08 版 Learn 文档，短信渠道不支持群聊、电话和 FaceTime（[文档：给你的 dot 发消息]({{< relref "/docs/dots/sources/official/2026-11-05-docs-message-your-dot" >}})）。帮助中心提示「可能收取消息和数据费率」，回复 STOP 可停止 dot 发的短信，关闭短信只断开号码、不删除过去的对话和记忆，未提及 OpenAI 另收费用（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})）。

TechCrunch 12-02 写范围是美国、加拿大、墨西哥的部分 Pro 用户（[TC：Dots 登陆 Plus]({{< relref "/docs/dots/sources/media/2026-12-02-techcrunch-dots-plus" >}})），社区资料也照此引用（[七款智能体对照]({{< relref "/docs/industry/sources/community/2026-11-29-grok-bot-muse-openclaw-dots-best-ai-agent" >}})、[四款横评：谁值得付费]({{< relref "/docs/industry/sources/community/2026-12-02-dots-muse-duet-grok-bot-compared" >}})、[Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}})）；Explore AI Together 的 Plus 实测写「Plus 套餐没有」短信（[Plus 实测：设置与用量上限]({{< relref "/docs/dots/sources/community/2026-12-03-dots-plus-setup-first-jobs-limits" >}})）。竞品 Hallie 的对照页把 dot 列为在手机信息应用里发短信的五款产品之一（[主动发消息的 AI 对照]({{< relref "/docs/industry/sources/community/2026-11-26-ai-that-texts-you-first" >}})、[能发短信的 AI 对照]({{< relref "/docs/industry/sources/community/2026-11-26-ai-you-can-text-messages-land" >}})）。

资料中仍没有短信渠道的第三方一手实测。

## Slack：对所有者负责的同事

在 Slack 中，dot 默认只回应所有者，可按指示与他人互动；在频道回复前，可以先私下问所有者愿意分享什么。仅把 dot 加入频道不会建立监控，需要明确说明频道、关注点和通知时机（[文档：给你的 dot 发消息]({{< relref "/docs/dots/sources/official/2026-11-05-docs-message-your-dot" >}})）。其他人的私信或提及不会让 dot 开始工作；dot 在频道发帖时其他频道成员可见（[帮助中心：工作区管理]({{< relref "/docs/dots/sources/official/2026-11-05-help-manage-dots-in-workspaces" >}})）。安全文档补充，Slack 中他人的提及也不会获得对 dot 的控制权，并建议只在全是组织成员的内部频道使用 dot，不包括与客户或合作伙伴共享的 Slack Connect 频道（[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})）。

帮助中心写明 Slack 要从桌面端 ChatGPT 连接（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})）。截至 2026-12-10 的工作区管理帮助页，Enterprise 等工作区要为成员同时开启「Use dots」与把 dots 添加到 Slack 的权限；Slack 工作区要求应用审批时，由 Slack 工作区所有者或应用管理员批准，之后每位成员自行完成 dot 的 Slack 设置。这一页 11-30 前的版本把第一项权限写作「Use dots (Beta)」（[帮助中心：工作区管理]({{< relref "/docs/dots/sources/official/2026-11-05-help-manage-dots-in-workspaces" >}}) 资料页收录说明记载）。

社区实测中，Claire Vo 的 Slack 回复任务里 Dot 能理解她的偏好，Muse 因未连接 Slack 无法参与这项任务（[ChatPRD 九项任务]({{< relref "/docs/industry/sources/community/2026-10-29-chatprd-four-agents-nine-tasks" >}})）。

软银工程师辻拓真把 dots、Muse、Pickle 放进同一个个人 Slack 工作区用了约一个月，给出 dots 的接入优势：标准 Slack 联动就能以 dot 自己的名义发帖、加表情并实时响应，Muse 与 Pickle 的标准连接只能以用户名义发帖，要另建 Slack 应用。作者还让 dot 查看目标频道里没有提及它的新消息。三个智能体在共享频道互相补充，一次改约之后曾重复提醒，后来约定简报更正归 dot、日历更新归 Pickle、携带物品提醒归 Muse（[三智能体 Slack 一个月]({{< relref "/docs/industry/sources/community/2026-12-23-softbank-three-agents-slack" >}})）。这是所有者本人设定的协作，与官方只有所有者能指挥 dot 的规则不冲突；其他智能体的发帖在什么条件下会影响 dot，文中没有说明。

## 身份：Slack 身份、短信号码与 @dotmail.com 邮箱

管理员指南区分了 Slack 的两种接入方式：通过插件使用成员自己的 Slack 账户，此时 dot 没有自己的身份；或者给 dot 一个自己的 Slack 身份，它的帖子对对话中的人可见。关闭 dot 的 Slack 身份不会移除它通过成员账户获得的访问，两者要分别检查（[管理员指南]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-admin-guide" >}})）。帮助中心写明 dot 的默认标识「是 @yourname-dot」，取名后变为 @yourname-agentname（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})）；Cyera 的分析认为这种 handle 让 dot 在设计上更像同事（[Cyera]({{< relref "/docs/dots/sources/community/2026-10-14-cyera-dots-double-edged-sword" >}})）。

短信渠道里 dot 有一个可以发短信的号码：帮助中心写明不能拨打 dot 的电话号码，「只能给你的 dot 的电话号码发短信」，Learn 文档也提到设置后会收到 dot 的联系人卡片（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})、[文档：给你的 dot 发消息]({{< relref "/docs/dots/sources/official/2026-11-05-docs-message-your-dot" >}})）。这个号码是每个 dot 独有还是 Linq 的共用号码，资料没有说明。

邮箱方面，帮助中心原先写明上线时不能给 dot 独立邮箱地址，2026-12-13 收集的版本删去了这句，改写为 dot 自己的邮箱说明（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}}) 资料页收录说明记载）。12-02 官方预告「很快」dot 会有自己的邮箱地址（[dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}})），12-08 上线，细节见下一节。11-05 收集的隐私常见问题已写到 dot「有了自己的电子邮件或 Slack 账户」时的情形（[隐私常见问题]({{< relref "/docs/dots/sources/official/2026-11-05-help-dots-privacy-security-faqs" >}})），当时与帮助中心的说法不一致，邮箱上线后两者才对上。企业预览中的「专职 dots」有自己的身份、凭证和 IT 配置的硬件（[推出 dots]({{< relref "/docs/dots/sources/official/2026-09-29-introducing-dots" >}})）。行业资料把公开身份（自己的邮箱、电话、钱包、电脑）归给 Manus Cue 等产品（[Datawhale 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})、[智能体身份两种模型]({{< relref "/docs/industry/sources/community/2026-12-11-sfeir-agent-identity-cue" >}})）；dot 有了邮箱后，仍只对所有者负责；12-15 起在 Plus、Pro、Business 上可以代所有者主动联系他人。

## 自己的邮箱：12-08 起，只听所有者，可直接回复收件人与抄送

| 项目 | 官方说法 | 资料 |
| --- | --- | --- |
| 上线 | 2026-12-08 发布说明：正向全球 Pro 和 Business 推出；Enterprise 预览期间默认关闭，管理员可在工作区设置中开启 | [发布说明：dot 邮箱]({{< relref "/docs/dots/sources/official/2026-12-08-relnotes-email-your-dot" >}}) |
| Plus | 12-10 版帮助页：「即将登陆 ChatGPT Plus」；12-15 发布说明：「我们正在向 ChatGPT Plus 推出 dot 的邮箱功能」 | [dot 邮箱设置指南]({{< relref "/docs/dots/sources/official/2026-12-08-help-dot-email" >}})、[发布说明：邮箱扩 Plus]({{< relref "/docs/dots/sources/official/2026-12-15-relnotes-email-plus" >}}) |
| 地址 | 个人账号 name@dotmail.com，工作区账号 name@工作区.dotmail.com（Business 通常带四位随机数字，所有者可缩短一次）；Enterprise 按工作邮箱分配；用户名设置后不能改 | [dot 邮箱设置指南]({{< relref "/docs/dots/sources/official/2026-12-08-help-dot-email" >}})、[文档：给你的 dot 发消息]({{< relref "/docs/dots/sources/official/2026-11-05-docs-message-your-dot" >}}) |
| 设置 | 在聊天中让 dot 设置，或在网页、桌面端 dot 资料的自定义 > 联系信息 > 邮箱处设置；手机上只能在聊天中设置 | [dot 邮箱设置指南]({{< relref "/docs/dots/sources/official/2026-12-08-help-dot-email" >}})、[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}}) |
| 谁能下任务 | 只有拥有该 dot 的 ChatGPT 账号所用的邮箱；服务在把请求交给模型前检查发件人与邮件身份验证，未通过 SPF 与 DMARC 的邮件被拒收 | [dot 邮箱设置指南]({{< relref "/docs/dots/sources/official/2026-12-08-help-dot-email" >}})、[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}}) |
| 谁会收到回复（12-10 版帮助页） | 所有者及所有者放进收件人、抄送的人，包括工作区外的人；他人回复时 dot 不读取，也不把新抄送的人加进来；单独转发则只回复所有者 | [dot 邮箱设置指南]({{< relref "/docs/dots/sources/official/2026-12-08-help-dot-email" >}})、[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}}) |
| 主动发信 | 12-15 前：可以给所有者新写邮件，不能用自己的地址给别人新写。12-15 起：Plus、Pro、Business 上可代所有者给他人发邮件、阅读回复、比较价格与档期；已批准过内容和对象的可以不再询问；默认抄送所有者。Enterprise 仍只接收所有者的邮件 | [dot 邮箱设置指南]({{< relref "/docs/dots/sources/official/2026-12-08-help-dot-email" >}})、[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})、[发布说明：邮箱扩 Plus]({{< relref "/docs/dots/sources/official/2026-12-15-relnotes-email-plus" >}}) |
| 发件身份 | 邮件默认带一行说明发件方是 ChatGPT 中的 AI 助手，不可编辑，欧盟境内一直保留 | [dot 邮箱设置指南]({{< relref "/docs/dots/sources/official/2026-12-08-help-dot-email" >}}) |
| 限制 | 每个 dot 有发送上限（数字未公布）；团队 dot、已归档 dot、只在电脑上运行的 dot 没有邮箱；使用 EKM 的工作区预览期内不能开启 | [dot 邮箱设置指南]({{< relref "/docs/dots/sources/official/2026-12-08-help-dot-email" >}})、[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}}) |

官方强调这个地址与连接收件箱是两回事：给 dot 一个地址「不会让它访问你收件箱的其他部分」，也不需要连接 Gmail 或 Outlook（[文档：给你的 dot 发消息]({{< relref "/docs/dots/sources/official/2026-11-05-docs-message-your-dot" >}})）。管理员可在管理控制台关闭 dots 的邮件，只关 Gmail 或 Outlook 不会禁用 dot 自己的地址（[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})）。

回复前不一定给所有者看草稿。帮助页写明，自动审查检查 dot 打算发送的内容和收件人，「如果回复通过这两项检查，dot 就可以不经先问你直接发送」；想先审阅措辞，要把线程单独转发并要求只起草（[dot 邮箱设置指南]({{< relref "/docs/dots/sources/official/2026-12-08-help-dot-email" >}})）。帮助中心 12-13 版也写 dot「无需请你确认，就可以回复你」以及收件人、抄送中的任何人（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})）。

媒体与社区的看法：

- MacRumors 转述 OpenAI 12-08 在 X 上的公告，写邮箱「从今天起向 Pro、Business 和 Enterprise 用户提供」，Plus「即将推出」（[dot 有了邮箱地址]({{< relref "/docs/dots/sources/media/2026-12-08-macrumors-dots-email-addresses" >}})）。
- PCWorld 12-10 列出五个风险：通过自动审查后可不经草稿直接回复全体、回复会参考既往对话、已发出的邮件「即使你从自己的账号删除了该邮件」也留在对方收件箱、欧盟与英国之外邮件默认可能用于训练、转发邮件带来提示注入风险。作者自己的 dot 在有限测试中每次被诱导回复线程都反复确认，但他不指望以后仍如此（[PCWorld：Dotmail 五个坑]({{< relref "/docs/dots/sources/media/2026-12-11-pcworld-dotmail-gotchas" >}})）。
- Kartalio 12-08 的评论认为，邮件是 ChatGPT 助手第一次变得「可寻址」的地方，转发一封邮件比交出整个收件箱的访问小得多（[Dotmail 权限模型]({{< relref "/docs/dots/sources/community/2026-12-08-dotmail-permission-model" >}})）。
- 業務システム.com 作者写 Dotmail 12 月 9 日开始提供（官方与 MacRumors 写 12-08），他的 Plus 账号到 12 月 12 日还建不了，建议不敢连接真实收件箱的公司先从转发邮件开始（[中小企业实测 dot]({{< relref "/docs/dots/sources/community/2026-12-12-dots-plus-small-business-test" >}})）。
- 12-03 的 FreshSynapse 两篇对照写在邮箱上线前，仍称专用邮箱地址「即将推出」或「仍在筹备中」（[Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}})、[Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}})）。

推断：邮箱把所有者转交、dot 回复的路径做成了默认可直接发送，审查交给自动审查而不是所有者；与短信、Slack 相比，这是 dot 第一次能在所有者不逐条批准的情况下给工作区外的人发消息。官方起初用只能回复、不能主动新写和只认所有者发件地址两条规则收住范围，12-15 放开了第一条，只剩指令权一条。

12-15 的发布说明举的例子是让 dot 给几家本地场所发邮件，看哪些能承办团队晚餐；收到邮件的人都可以回复，「但只有你能给它下指令」（[发布说明：邮箱扩 Plus]({{< relref "/docs/dots/sources/official/2026-12-15-relnotes-email-plus" >}})）。本库收录的邮箱帮助页和企业安全文档早于这次更新，仍写 dot 不读他人回复、不能给他人新写邮件，与发布说明不一致处以 12-15 的说法为准。Ai Klaar 12-31 核对官方帮助页后也写，Plus、Pro、Business 的 dot 可以发起新线程、直接读取外部客户的回复，Enterprise 的外部回复要由所有者手动转发（[Ai Klaar dots 欧洲核查]({{< relref "/docs/dots/sources/community/2026-12-31-aiklaar-dots-europe" >}})）。

## 语音通话：用户可以打，dot 给商家打电话在小范围测试

用户在 dot 对话中点电话按钮即可通话，通话中可同时发文字、链接和图片，结束通话不会停止已分配的工作；由 dot 主动发起的通话「计划在发布之后推出」（[文档：给你的 dot 发消息]({{< relref "/docs/dots/sources/official/2026-11-05-docs-message-your-dot" >}})）。截至 2026-12-13 的帮助中心仍写「你的 dot 在上线时不能主动给你打电话。」（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})）通话使用挑选出的对话上下文，可能与后台任务获得的上下文不同（[文档：任务与记忆]({{< relref "/docs/dots/sources/official/2026-11-05-docs-tasks-and-memory" >}})）。Plus 用户也可以从移动应用或 Apple CarPlay 给 dot 打电话（[Plus 实测：设置与用量上限]({{< relref "/docs/dots/sources/community/2026-12-03-dots-plus-setup-first-jobs-limits" >}})）。

给第三方打电话方面，2026-12-09 前后有了官方说法。OpenAI 帮助页写「我们正在测试一项功能，让一小群人可以让他们的 dot」代表他们给商家打电话，例如查询节假日营业时间或订位，管理商家号码的人可以在 chatgpt.com/stopcalls 退出（[dot外呼与商家退出]({{< relref "/docs/dots/sources/official/2026-12-09-dot-call-business-opt-out" >}})，页面不标日期，按「更新于：2 天前」推算）。The Business Times 转载 Bloomberg 报道称，负责 Dots 的 OpenAI 员工 Samir Ahmed 12-09 在 X 上说通话功能正在一小群人中测试，「用户的 Dot 在通话中始终会表明自己是 AI 助手」，OpenAI 未说明是否更广推出（[Dots 外呼电话测试]({{< relref "/docs/dots/sources/media/2026-12-09-dots-outbound-calls-test" >}})）。12-06 的 Secmunch 对照仍写 dots「拨出电话未公布」（[六款智能体接管一天]({{< relref "/docs/industry/sources/media/2026-12-06-six-agents-run-your-day" >}})）；朝鲜 Biz 12-10 的韩国实测写「Dots 则还没有向外部电话号码拨出的功能」（[Muse 等三款 AI 秘书实测]({{< relref "/docs/industry/sources/media/2026-12-10-muse-pickle-dots-korea-test" >}})），测试名额小、地区不同，两者不一定矛盾。

使用反馈偏负面：Datawhale 的综述转引有用户称语音不如 GPT Live、有评测者称通话在测试中没有接通（[Datawhale 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})）；一位用户对《中国新闻周刊》称，语音电话有时要反复尝试几分钟才能接通（[中国新闻周刊]({{< relref "/docs/industry/sources/media/2026-11-08-china-newsweek-personal-agents" >}})）。2026-11-04 官方称已让 dot 在通话中更快开口。OpenAssistant 12-02 复核后写，可以在 ChatGPT 应用里呼叫 dot，但它不会呼叫其他人，尚不能加入群发短信或会议（[十五款个人助理对照]({{< relref "/docs/industry/sources/community/2026-10-03-15-personal-assistants-openassistant" >}})）。

## 会议跟随：12-22 起，用电脑音频，不入会

官方 12-02 预告的会议协助在 12-22 上线。「在所有人的许可下」，dot 可以跟随会议并转写；它使用用户电脑的音频，「不会以参会者身份加入会议」。会中用户可以私下给它发消息提问，它也可以主动提出处理用户刚承诺的事，例如备好一份定价审计草稿；停止录音后给出会议纪要和行动项清单，存入 ChatGPT Space。范围是全球符合条件的 Business 与 Enterprise 用户的 macOS 桌面应用，Enterprise 要管理员先启用（[发布说明：会议跟随]({{< relref "/docs/dots/sources/official/2026-12-22-relnotes-meeting-follow" >}})）。dot 不出现在参会名单里，其他人是否知情取决于用户是否征得许可，隐私影响见[隐私]({{< relref "/docs/dots/analysis/privacy" >}})。

## 不一致的说法

- **移动网页**：发布稿称可「在桌面、网页和移动端的 ChatGPT 中」给 dots 发消息（[推出 dots]({{< relref "/docs/dots/sources/official/2026-09-29-introducing-dots" >}})）；Learn 文档与帮助中心都写明不支持移动端网页（[文档：给你的 dot 发消息]({{< relref "/docs/dots/sources/official/2026-11-05-docs-message-your-dot" >}})、[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})）。发布稿的「网页」是否只指桌面浏览器，资料没有澄清。
- **主动来电**：官方说发布时 dot 不能主动给用户打电话，截至 12-13 仍是这个说法；Datawhale 转述 The Neuron 称 dot「第二天会主动打电话继续聊」（[Datawhale 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})）。资料无法判断是功能灰度还是转述有误。12-09 起测试的是给商家打电话，不是给用户本人打。
- **邮箱的 Enterprise 范围**：官方发布说明写 Enterprise 预览期默认关闭、管理员可开启（[发布说明：dot 邮箱]({{< relref "/docs/dots/sources/official/2026-12-08-relnotes-email-your-dot" >}})）；MacRumors 转述的公告写「从今天起向 Pro、Business 和 Enterprise 用户提供」（[dot 有了邮箱地址]({{< relref "/docs/dots/sources/media/2026-12-08-macrumors-dots-email-addresses" >}})）。两者可能是同一件事的不同表述。
- **他人能否回复 dot**：帮助页写 dot 不读取他人对线程的回复（[dot 邮箱设置指南]({{< relref "/docs/dots/sources/official/2026-12-08-help-dot-email" >}})）；Kartalio 的评论写「供应商可以回复它」（[Dotmail 权限模型]({{< relref "/docs/dots/sources/community/2026-12-08-dotmail-permission-model" >}})），与官方规则不符。
- **移动端新界面的开放方式**：官方 12-02 稿写更新后的移动端体验推给全部 Plus、Pro、Business（[dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}})）；Engadget 12-05 写改版只向 Pro 与 Plus 提供，要在设置中手动打开「New ChatGPT design」（[新版ChatGPT如何开启]({{< relref "/docs/dots/sources/media/2026-12-05-engadget-redesigned-chatgpt-app" >}})）。
- **网页版有没有输入框**：一位日本作者 12-12 从浏览器打开 dot，只看到「在 ChatGPT 应用中继续」的提示，没有输入栏，切到桌面显示也一样（[三款智能体串联实验]({{< relref "/docs/industry/sources/community/2026-12-12-neko-three-agents-relay" >}})）；英国作者 12-15、台湾作者 12-16 都在网页版正常对话（[英国 Plus 实测]({{< relref "/docs/dots/sources/community/2026-12-18-my2cents-hands-on" >}})、[Allen 三助理实测]({{< relref "/docs/industry/sources/community/2026-12-23-allen-duet-muse-dot" >}})）。官方支持桌面浏览器、不支持移动端网页，前者是账号放量、浏览器识别还是其他原因，资料没有说明。
- **Teams**：发布稿和 11-05 收集的文档把 Microsoft Teams 列为渠道，2026-11-28 收集时「认识 dots」「给你的 dot 发消息」、任务与记忆文档、管理员指南和安全文档都已删去 Teams（[文档：认识 dots]({{< relref "/docs/dots/sources/official/2026-11-05-docs-meet-dots" >}})、[文档：给你的 dot 发消息]({{< relref "/docs/dots/sources/official/2026-11-05-docs-message-your-dot" >}})、[文档：任务与记忆]({{< relref "/docs/dots/sources/official/2026-11-05-docs-tasks-and-memory" >}})、[管理员指南]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-admin-guide" >}})、[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}}) 资料页收录说明记载），OpenAI 没有说明原因。第三方对照至 12 月仍列 Teams（[十五款个人助理对照]({{< relref "/docs/industry/sources/community/2026-10-03-15-personal-assistants-openassistant" >}})、[六款智能体接管一天]({{< relref "/docs/industry/sources/media/2026-12-06-six-agents-run-your-day" >}})、[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})、[史旺基九款代理比較]({{< relref "/docs/industry/sources/community/2026-12-10-swanky-personal-agents-compared" >}})、[NeatRead 四款实测对照]({{< relref "/docs/industry/sources/community/2026-12-12-neatread-duet-dots-muse-grok" >}})），多半沿用发布稿（12-28 的英国买家指南也仍列入，[英国买家指南]({{< relref "/docs/industry/sources/community/2026-12-28-uk-buyers-guide" >}})）；my2cents.ai 12-18 也注意到发布稿之后的文档都没有提 Teams（[英国 Plus 实测]({{< relref "/docs/dots/sources/community/2026-12-18-my2cents-hands-on" >}})）；UC Today 11-18 已指出管理员页只列 Slack 一项权限（[UC Today 11-18]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}})），The New Stack 12-02 转述的 Activity 视图范围也只有 ChatGPT、Slack 与短信（[Enterprise 默认开启 dots]({{< relref "/docs/dots/sources/media/2026-12-02-the-new-stack-dots-plus-enterprise" >}})）。

## 移动端：dot 有了自己的标签页

iOS 的专属入口在 10-12 那周加入：主屏幕小组件「Your dot」、快捷指令「Open your dot」（消息、听写、通话模式），可以分配给 iPhone 的操作按钮（[What's new：iOS 小组件]({{< relref "/docs/dots/sources/official/2026-10-12-docs-whats-new-ios-widgets" >}})）。11-19 起新的移动端界面开始推出，dot 在主屏幕底部有自己的标签页，首批面向 Pro 和少量 Plus 用户，不含 EEA、英国、瑞士、韩国（[发布说明：移动端新体验]({{< relref "/docs/dots/sources/official/2026-11-19-relnotes-new-mobile-experience" >}})）；12-02 官方称推给全部 Plus、Pro、Business 用户（[dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}})）。The Verge 描述为 Home、Dots、Explore 三个标签（[dots 降价 80 美元]({{< relref "/docs/dots/sources/media/2026-12-02-the-verge-dots-plus-80-dollars" >}})）。Engadget 12-05 写改版正在更广泛发布，但只向 Pro 与 Plus 提供，要在设置菜单顶部手动打开「New ChatGPT design」；Dot 在主导航栏有自己的标签页，可以发消息、看它在做什么、回顾已完成的任务，常用功能（如 Dot 与 Codex）可以固定到底部栏（[新版ChatGPT如何开启]({{< relref "/docs/dots/sources/media/2026-12-05-engadget-redesigned-chatgpt-app" >}})）。

12-17 起 Apple Watch 上新的 ChatGPT 应用可以看 dot 的消息、打字或听写回复、发起应用内语音通话，表盘上能放聊天、听写、通话的快捷方式；普通 ChatGPT 对话在手表上不可用（[发布说明：Apple Watch]({{< relref "/docs/dots/sources/official/2026-12-17-relnotes-apple-watch" >}})）。dot 的电话号码仍只用于短信，不能从手表拨打（[Apple Watch 帮助]({{< relref "/docs/dots/sources/official/2026-12-17-help-apple-watch" >}})）。条件与通知规则见[设备]({{< relref "/docs/dots/analysis/devices" >}})。

12-02 官方列出的语音入口是在 ChatGPT 或 Apple CarPlay 里给 dot 打电话（[dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}})）。Holiday Extras 的客户故事里，一位员工每天至少两小时与自己的 dot 语音对话，称双向语音是「颠覆性改变」（[Holiday Extras 客户故事]({{< relref "/docs/dots/sources/official/2026-11-16-holiday-extras-dots" >}})，客户自述）。Salesforce 稿提到 Slackbot 语音预计 2027 年初推给符合条件的工作区（[ChatGPTforce 发布]({{< relref "/docs/dots/sources/official/2026-12-02-chatgptforce" >}})）。

第三方对照中，Rework、MarkTechPost 写切换渠道不重置记忆，连接消息渠道不会授予访问应用或电脑的权限（[九款个人智能体横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}})、[最佳个人智能体对照]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})），与官方文档一致。

## 对话界面：文字为主，审批界面只有英文

Engadget 12-08 的对照写，给 Dot 发消息时界面会短暂显示已读回执，「有时还会对我的消息发 emoji 反应」，作者认为 OpenAI 想让用户对这个智能体产生个人联系；自定义只能从几个预设中挑（[Duet 对 Dots]({{< relref "/docs/industry/sources/media/2026-12-08-claude-duet-vs-chatgpt-dots-engadget" >}})）。Bloomberg 12-09 的一个月实测则认为「Dots 仍然是一个以文本为主的工具」，普通聊天模式反而已能显示购物或预订按钮等交互元素（[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})）。業務システム.com 的同一作者在 Plus 单品实测中写审批多，「审批画面每次都以英文显示」（[中小企业实测 dot]({{< relref "/docs/dots/sources/community/2026-12-12-dots-plus-small-business-test" >}})）；四款同题实测把「批准很多，而且批准界面是英文」列为 Dots 的在意之点（[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})）。

## 新入口迹象：Codex 终端

TestingCatalog 12-09 依据 OpenAI 公开仓库 openai/codex 的提交报道，Codex CLI 的终端界面加入了 Dot 对话，藏在开发中、默认关闭的功能标志之后：用 /dot 打开自己的主 Dot，或在智能体命令中心浏览个人与共享的 Dots，企业账号可与团队 Dots 沟通；后续提交在 Dot 对话视图里加入自动化审查卡片（[Dots 进 Codex CLI]({{< relref "/docs/dots/sources/media/2026-12-09-dots-support-codex-cli" >}})）。这是代码迹象，OpenAI 尚未宣布。

## 资料缺口

- 短信使用的号码是每个 dot 独有还是 Linq 的共用号码、号码的国别，以及测试名额的分配规则和扩大计划。
- Teams 是否仍受支持：11-28 起官方文档不再提及，第三方对照仍列入；OpenAI 没有说明。
- dot 邮箱代发新邮件后的帮助页细则（本库的帮助页早于 12-15）、每个 dot 的发送上限数字，以及 Enterprise 预览的结束时间（帮助页写「预览没有已确认的结束日期」，[dot 邮箱设置指南]({{< relref "/docs/dots/sources/official/2026-12-08-help-dot-email" >}})）。
- dot 给商家打电话的测试范围、地区、是否收费，以及是否会扩大；商家退出登记的效果。资料中没有外呼的一手实测。
- 会议跟随的实测、支持的会议软件、录音与转写的保存期限，以及是否会给 Plus、Pro。
- Codex CLI 中的 Dot 对话是否会正式推出。
- WhatsApp、Telegram 等渠道有无计划；WhatsApp 只在「Enterprise 不支持」通过 iMessage、RCS 或 WhatsApp 进行手机消息传递一句中出现（[帮助中心：工作区管理]({{< relref "/docs/dots/sources/official/2026-11-05-help-manage-dots-in-workspaces" >}})）。
- 短信渠道、语音通话和 dot 邮箱的回复行为都缺少第三方系统性实测（PCWorld 只有作者有限测试）。

## 主要资料

- 官方：[文档：给你的 dot 发消息]({{< relref "/docs/dots/sources/official/2026-11-05-docs-message-your-dot" >}})（渠道清单、Slack 行为、通话、短信设置）；[发布说明：给你的 dot 发短信]({{< relref "/docs/dots/sources/official/2026-10-28-relnotes-texting-your-dot" >}})（Linq、访问边界）；[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})（短信范围、邮箱）；[管理员指南]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-admin-guide" >}})（Slack 身份）；[11 月 2–6 日更新]({{< relref "/docs/dots/sources/official/2026-11-04-docs-whats-new-november-2-6" >}})（iOS 通知回复）。
- 媒体：[Wired 全面实测]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})（独立 App 之争）；[中国新闻周刊]({{< relref "/docs/industry/sources/media/2026-11-08-china-newsweek-personal-agents" >}})（通话接通问题）。
- 社区：[ChatPRD 九项任务]({{< relref "/docs/industry/sources/community/2026-10-29-chatprd-four-agents-nine-tasks" >}})（Slack 任务实测）；[Cyera]({{< relref "/docs/dots/sources/community/2026-10-14-cyera-dots-double-edged-sword" >}})（dot 的 handle）；[Datawhale 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})（通话反馈转引）。
- 2026-12 补充：[dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}})（邮箱预告、CarPlay、移动端推出）；[What's new：iOS 小组件]({{< relref "/docs/dots/sources/official/2026-10-12-docs-whats-new-ios-widgets" >}})、[发布说明：移动端新体验]({{< relref "/docs/dots/sources/official/2026-11-19-relnotes-new-mobile-experience" >}})（iOS 小组件与移动端标签页）；[TC：Dots 登陆 Plus]({{< relref "/docs/dots/sources/media/2026-12-02-techcrunch-dots-plus" >}})（短信范围）；[UC Today 11-18]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}})（Teams 治理）。
- 2026-12-05 补充：[十五款个人助理对照]({{< relref "/docs/industry/sources/community/2026-10-03-15-personal-assistants-openassistant" >}})（第三方对 Teams、通话、群聊的说法）；[Enterprise 默认开启 dots]({{< relref "/docs/dots/sources/media/2026-12-02-the-new-stack-dots-plus-enterprise" >}})（Activity 视图覆盖的渠道）。
- 2026-12-13 补充：[dot 邮箱设置指南]({{< relref "/docs/dots/sources/official/2026-12-08-help-dot-email" >}})、[发布说明：dot 邮箱]({{< relref "/docs/dots/sources/official/2026-12-08-relnotes-email-your-dot" >}})（dot 邮箱规则与上线范围）；[dot外呼与商家退出]({{< relref "/docs/dots/sources/official/2026-12-09-dot-call-business-opt-out" >}})、[Dots 外呼电话测试]({{< relref "/docs/dots/sources/media/2026-12-09-dots-outbound-calls-test" >}})（给商家打电话的测试）；[新版ChatGPT如何开启]({{< relref "/docs/dots/sources/media/2026-12-05-engadget-redesigned-chatgpt-app" >}})（移动端改版）；[Dots 进 Codex CLI]({{< relref "/docs/dots/sources/media/2026-12-09-dots-support-codex-cli" >}})（Codex CLI 迹象）；[PCWorld：Dotmail 五个坑]({{< relref "/docs/dots/sources/media/2026-12-11-pcworld-dotmail-gotchas" >}})、[Dotmail 权限模型]({{< relref "/docs/dots/sources/community/2026-12-08-dotmail-permission-model" >}})（邮箱的风险与评论）；[Plus 实测：设置与用量上限]({{< relref "/docs/dots/sources/community/2026-12-03-dots-plus-setup-first-jobs-limits" >}})、[中小企业实测 dot]({{< relref "/docs/dots/sources/community/2026-12-12-dots-plus-small-business-test" >}})（Plus 实测中的渠道）；[Duet 对 Dots]({{< relref "/docs/industry/sources/media/2026-12-08-claude-duet-vs-chatgpt-dots-engadget" >}})、[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})（对话界面）；[Muse 等三款 AI 秘书实测]({{< relref "/docs/industry/sources/media/2026-12-10-muse-pickle-dots-korea-test" >}})（韩国实测：无外呼）；[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})、[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})、[帮助中心：工作区管理]({{< relref "/docs/dots/sources/official/2026-11-05-help-manage-dots-in-workspaces" >}})（重收后的邮箱、短信与 Slack 说法）。
- 2027-01-01 补充：[发布说明：邮箱扩 Plus]({{< relref "/docs/dots/sources/official/2026-12-15-relnotes-email-plus" >}})（邮箱扩到 Plus、可代发新邮件）；[发布说明：会议跟随]({{< relref "/docs/dots/sources/official/2026-12-22-relnotes-meeting-follow" >}})（会议跟随）；[Apple Watch 帮助]({{< relref "/docs/dots/sources/official/2026-12-17-help-apple-watch" >}})、[发布说明：Apple Watch]({{< relref "/docs/dots/sources/official/2026-12-17-relnotes-apple-watch" >}})（Apple Watch）；[Ai Klaar dots 欧洲核查]({{< relref "/docs/dots/sources/community/2026-12-31-aiklaar-dots-europe" >}})（各套餐邮箱差别）；[三智能体 Slack 一个月]({{< relref "/docs/industry/sources/community/2026-12-23-softbank-three-agents-slack" >}})（三智能体共用 Slack）；[三款智能体串联实验]({{< relref "/docs/industry/sources/community/2026-12-12-neko-three-agents-relay" >}})、[英国 Plus 实测]({{< relref "/docs/dots/sources/community/2026-12-18-my2cents-hands-on" >}})、[Allen 三助理实测]({{< relref "/docs/industry/sources/community/2026-12-23-allen-duet-muse-dot" >}})（网页版入口）；[英国买家指南]({{< relref "/docs/industry/sources/community/2026-12-28-uk-buyers-guide" >}})（仍列 Teams）。
