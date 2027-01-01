---
title: "OpenAI Dots：隐私"
linkTitle: "隐私"
weight: 90
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  个人套餐的 dots 数据是否用于训练取决于「为所有人改进模型」设置（PCWorld 称默认开启，欧盟和英国除外），企业版默认不训练；12-02 发布的 dots 隐私中心称不出售个人信息、不直接用后台研究线程训练。12-08 起 dot 有了自己的邮箱，收发的邮件视同 ChatGPT 对话，转发线程里他人的信息也可能被记住；外呼测试中 dot 自报 AI 身份，商家可退出。12-15 起 dot 能代发邮件并读他人回复，12-22 起能转写会议。dot 的记忆仍无法逐条删除；EEA、英国、瑞士 12-02 起开放。
---

## 概要

- 训练：Business、Enterprise、Edu 默认不用于训练；个人套餐由「为所有人改进模型」设置决定，范围可能包括 dot 执行的操作、委派的工作和来自已连接应用的数据。12-02 的隐私中心称不直接用后台研究线程及其笔记训练，但 dot 把其中信息带入对话后可能被用到。12-08 起 dot 邮箱的往来邮件也视同 ChatGPT 对话。官方资料仍没有直接写个人套餐的默认值；PCWorld 12-11 称这一设置默认开启（欧盟和英国的用户除外）；Ai Klaar 12-31 引隐私常见问题称，EEA 和英国的个人套餐目前不用 dot 从已连接应用检索的内容训练。
- 隐私中心另称：不出售个人信息，不与广告主分享用户对话；加密存储和传输。
- 删除：不能逐条删除 dot 的记忆，只能删除整个 dot；删除后 dot 的数据在 30 天内删除，但 ChatGPT 对话、Codex 会话线程、已发出的消息等不随之删除，新建的 dot 也不会恢复旧 dot 的背景。关闭 ChatGPT 记忆只停止新记忆在两者间共享。dot 已发出的邮件留在收件人的收件箱里，删不掉。
- 保存：活跃 dot 的云端快照在未启用数据驻留或 EKM 的工作区「可能在 dot 存在期间一直保留」，客户无法请求提前清除。dots 不提供严格的零数据保留。短信经第三方服务商 Linq 投递，Linq 称投递后不保留内容，消息不保证端到端加密。
- 第三方：Slack 中 dot 只对所有者负责，把私人信息带到频道前需要同意；开通短信不会让 dot 或 OpenAI 读到用户的其他短信。dot 邮箱的帮助页承认 dot 可能记住转发线程里关于其他人的信息；12-09 起测试的外呼电话中 dot 自报 AI 身份，商家可在 chatgpt.com/stopcalls 退出。12-22 起的会议转写不以参会者身份加入，官方写明要有「所有人的许可」。除此之外，资料中仍没有关于对方知情同意的官方说明。
- 地区：2026-12-02 起 EEA、英国、瑞士的 Plus、Pro、Business 用户可以使用（18 岁以上），此前不覆盖这三地。欧洲的差异开始出现在细节里：邮件训练的说明把 EEA 和英国除外，dot 邮件的 AI 说明行在欧盟境内不能去掉。资料中仍没有关于欧洲合规措施的整体说明；数据驻留两份官方文档的说法仍不一致。

## 训练：企业默认不用，个人看设置

| 情形 | 是否可能用于训练 | 资料 |
| --- | --- | --- |
| Business、Enterprise、Edu 工作区 | 默认不用 | [推出 dots]({{< relref "/docs/dots/sources/official/2026-09-29-introducing-dots" >}}) |
| 个人套餐 | 由「为所有人改进模型」设置决定；范围可能包括 dot 的操作、委派给其他智能体的工作、自动化，以及为对话提供信息的已连接应用数据；使用前尽可能去标识化 | [隐私常见问题]({{< relref "/docs/dots/sources/official/2026-11-05-help-dots-privacy-security-faqs" >}}) |
| 主动研究的线程和私人笔记 | 不直接用于训练；被 dot 带入符合条件的对话或任务后，按用户设置可能被用到（官方举了里斯本旅行的例子） | [安全博客]({{< relref "/docs/dots/sources/official/2026-09-29-how-we-build-safety-into-dots" >}}) |
| 关闭模型改进后 | 在有限情形（包括安全相关）下仍可能有人工审查 | [隐私常见问题]({{< relref "/docs/dots/sources/official/2026-11-05-help-dots-privacy-security-faqs" >}}) |
| EEA 和英国个人套餐：dot 从已连接应用检索的内容 | 据 Ai Klaar 转述隐私常见问题，「目前不会使用」于训练；对话仍按「为所有人改进模型」设置，且有有限的人工安全审查；本库的常见问题版本没有这一条 | [Ai Klaar dots 欧洲核查]({{< relref "/docs/dots/sources/community/2026-12-31-aiklaar-dots-europe" >}}) |
| dot 邮箱的往来邮件（12-08 起） | 视同 ChatGPT 对话；个人账号不在 EEA 或英国、且「为所有人改进模型」开启时，可能用于改进模型；Business、Enterprise 默认不用工作区内容训练 | [dot 邮箱设置指南]({{< relref "/docs/dots/sources/official/2026-12-08-help-dot-email" >}}) |

官方 dots 资料没有提到广告用途。Engadget 对 Dots 只写个人套餐的活动「可能会被用于改进其模型」，对 Muse 则指出其改进模型设置默认开启（[Engadget]({{< relref "/docs/industry/sources/media/2026-10-11-engadget-dot-vs-muse" >}})）。

个人套餐的默认值，官方资料仍只写条件、不写默认状态。PCWorld 的 Ben Patterson 12-11 写道：「默认情况下（欧盟和英国的用户除外），ChatGPT 会收集你的对话，用作未来 AI 模型的训练数据」，其中包括与 dot 分享的邮件，要避免就在「设置 > 数据控制」中关闭「为所有人改进模型」（[PCWorld：Dotmail 五个坑]({{< relref "/docs/dots/sources/media/2026-12-11-pcworld-dotmail-gotchas" >}})）。这是媒体的说法；邮箱帮助页的例外范围写的是 EEA 和英国，PCWorld 写的是欧盟和英国，两者不完全相同。

## 记忆与数据：删得掉整体，删不掉单条

dot 的记忆无法逐条查看、删除或修改，断开插件不删除已获得的信息，关闭 ChatGPT 记忆只停止共享（详见[记忆与上下文]({{< relref "/docs/dots/analysis/memory" >}})）。删除或重置 dot 时，归 dot 所有的聊天、子智能体历史、私人研究笔记、云端计算机数据及备份在 30 天内删除，操作不可恢复（[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})）。据 The New Stack 12-02 向 OpenAI 求证，用户可以要求 dot 停止引用某些信息，但信息可能仍留在记忆中；删除 dot 后，相关的聊天记录、文件与 ChatGPT 记忆要分别管理（[Enterprise 默认开启 dots]({{< relref "/docs/dots/sources/media/2026-12-02-the-new-stack-dots-plus-enterprise" >}})）。

帮助页 12-13 版对删除的写法：删除 dot 会结束访问，并开始删除它自己保存的记忆；主对话归档，它创建的单独 Work 或 Codex 聊天保留；删除不会生成替代品，「创建替代品不会恢复已删除 dot 的背景」；工作区所有者也可以删除成员的个人 dot（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})）。此前的「重置」在 11-30 版改成了删除流程（资料页收录说明记载），企业文档的保留表仍沿用「重置」一词（[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})）。

不随 dot 一起删除的内容：单独存储的 ChatGPT 对话、Codex 会话线程、Space 文件、项目、已连接的存储、用户电脑上的内容、已进入 ChatGPT 记忆的信息、已经发出的消息（[隐私常见问题]({{< relref "/docs/dots/sources/official/2026-11-05-help-dots-privacy-security-faqs" >}})）。企业文档还自述了两个未决点：删除 Space 文件不会触发删除 dot 聊天中的缓存副本，「没有确认的单独自助删除流程」；Space 副本删除后文件可能仍列在「输出」中，「单独清除该列表的方法仍未确认」（[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})）。

保留期限：

| 数据 | 保留 | 资料 |
| --- | --- | --- |
| 云端计算机快照（启用数据驻留或 EKM 的符合条件工作区） | 「快照是短期的」，由 OpenAI 自动过期；12-08 收录的版本不再给出天数（本页此前据旧版写作五天周期、最长七天） | [文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}}) |
| 云端计算机快照（其他工作区，活跃 dot） | 「快照可能在 dot 存在期间一直保留」，客户无法请求提前清除 | 同上 |
| dot 删除后 | 30 天内删除 | 同上 |
| Compliance 日志 | 每个事件保留 30 天 | 同上 |

dots 与带本地访问的 Work 都不提供严格的零数据保留；任务在云端编排，意味着对话、工具结果和任务上下文不会只留在用户的电脑上（[文档：Work Cloud 与本地计算机访问]({{< relref "/docs/dots/sources/official/2026-11-05-docs-cloud-local-access" >}})）。静态数据使用 AES-256 加密，传输使用 TLS 1.2 或更高版本。

导出方面，资料中没有面向用户的 dot 数据导出功能；用户可以通过 OpenAI 隐私门户或 dsar@openai.com 提交访问、更正、删除请求，没有账户也可以提交（[隐私常见问题]({{< relref "/docs/dots/sources/official/2026-11-05-help-dots-privacy-security-faqs" >}})）。管理员可以通过 Compliance API 和 Analytics API 导出数据。

Plus 开放后的个人实测提醒了另一个方向的数据流：dot 会读取已有的 ChatGPT 上下文。Explore AI Together 的作者收到 dot 的第一条消息，就是根据 ChatGPT 历史里的数字主动提出做月度财务快照，他建议「在设置 dot 之前，先弄清楚里面有什么」（[Plus 实测：设置与用量上限]({{< relref "/docs/dots/sources/community/2026-12-03-dots-plus-setup-first-jobs-limits" >}})）。業務システム.com 的久野嘉樹称新建的 dot 会带入日常 ChatGPT 的记忆与近期对话（[中小企业实测 dot]({{< relref "/docs/dots/sources/community/2026-12-12-dots-plus-small-business-test" >}})），他只自称社长，dot 却用实名称呼他；反过来 dot 的对话有时也会反映到日常 ChatGPT 的记忆里，且「dot 记住的东西无法逐条查看或删除，删除的方法只有重置（删除）dot」，工作与私人信息要分开就得先决定账户怎么用。他还发现新建 dot 时引导页推荐连接 Microsoft 的邮件、日历等服务，其中邮件默认就是打开的，直接点下一步可能接上公司的真实邮箱。

推断：对个人用户来说，dots 的隐私控制颗粒度很粗。能做的是选择连接哪些应用、关闭模型改进、整体删除 dot；看不到 dot 记住了什么，也不能只删一部分。社区有文章认为「能随时收回的权限才产生信任」（[灵络：之后呢]({{< relref "/docs/industry/sources/community/2026-11-04-lingluo-personal-ai-center" >}})），dots 目前的设计在这一点上偏弱。

## 他人的信息

在 Slack 中，dot 默认只回应所有者，回复频道前可以私下询问所有者愿意分享什么；把私人对话中的信息分享给他人前会先确认（[文档：给你的 dot 发消息]({{< relref "/docs/dots/sources/official/2026-11-05-docs-message-your-dot" >}})）。dot 在频道中发的帖子所有能看到该对话的人都能读到，官方举例「如果 dot 可以读取一份私人 HR 文档，在项目频道中发布其中的薪资数字，会将其暴露给所有能阅读该频道的人」，建议只在成员都属于本组织的频道使用（[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})）。

企业处理隐私请求时，官方要求「请同时包含客户与非用户信息」：删除一条 Slack 消息，要同时找到引用或总结了它的私人笔记和据此保存的报告（[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})）。短信渠道中，dot 只与用户本人收发，不会访问用户的其他短信对话（[文档：给你的 dot 发消息]({{< relref "/docs/dots/sources/official/2026-11-05-docs-message-your-dot" >}})）。短信由第三方服务商 Linq 收发，帮助页称 Linq「不会在投递后保留其内容」，可能保留时间戳、投递状态等有限信息，OpenAI 把短信作为 dot 对话存储；对话不是端到端加密的，12-13 版补充 RCS 情况下手机与 Linq 之间也可能没有端到端加密；关闭短信不会删除过去的对话和记忆（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})）。

12-08 起的 dot 邮箱把更多他人信息带进来（[dot 邮箱设置指南]({{< relref "/docs/dots/sources/official/2026-12-08-help-dot-email" >}})）：

| 情形 | 帮助页的说法 |
| --- | --- |
| 转发的线程 | dot 可以使用分享的消息和附件，按记忆设置可能为以后的对话记住细节，「这可能包括你转发的线程中关于其他人的信息」 |
| 抄送他人 | 被抄送的人能看到所有者的邮件与附件，dot 可以回复所有收件人和抄送人 |
| 收到别人 dot 的邮件 | 只有把 dot 纳入邮件的人能给它下指令；对方把你的回复转发给它后，它能读取其中引用的消息和附件；未经对方明确指示，他们的 dot 不会直接回复你 |
| 删除 | 让 dot 删除其邮箱里的某封邮件，已经分享到聊天或任务里的内容仍会留下，其他收件人保留各自那一份 |

关于 dot 如何处理他人的个人信息，邮箱帮助页指向隐私常见问题的一个条目（[dot 邮箱设置指南]({{< relref "/docs/dots/sources/official/2026-12-08-help-dot-email" >}})），本库收录的常见问题版本中没有这一条。PCWorld 补充了两点风险：dot 回信时会参考此前的全部对话，可能在邮件往来中「抖出某个不该说的细节」；邮件一旦发出就留在收件人的收件箱里，删除自己账号里的邮件无济于事（[PCWorld：Dotmail 五个坑]({{< relref "/docs/dots/sources/media/2026-12-11-pcworld-dotmail-gotchas" >}})）。Kartalio 则从相反方向看：只转发需要的邮件、不接整个收件箱，本身减少了 dot 接触的数据（[Dotmail 权限模型]({{< relref "/docs/dots/sources/community/2026-12-08-dotmail-permission-model" >}})）；久野嘉樹也建议不敢接真实收件箱的公司从 dot 邮箱开始（[中小企业实测 dot]({{< relref "/docs/dots/sources/community/2026-12-12-dots-plus-small-business-test" >}})）。

12-09 起测试的外呼电话把被叫方也卷了进来。据 The Business Times 转载 Bloomberg，OpenAI 的 Samir Ahmed 称 dot 在通话中「始终会表明自己是 AI 助手」（[Dots 外呼电话测试]({{< relref "/docs/dots/sources/media/2026-12-09-dots-outbound-calls-test" >}})）；官方帮助页给商家的退出入口是 chatgpt.com/stopcalls（[dot外呼与商家退出]({{< relref "/docs/dots/sources/official/2026-12-09-dot-call-business-opt-out" >}})）。被叫方是否需要同意、通话是否录音或转写、内容是否用于训练，资料都没有说明。

12 月中下旬的两项更新让更多不是用户的人进入 dot 的处理范围。12-15 起 Plus、Pro、Business 的 dot 可以给他人发邮件并阅读回复（[发布说明：邮箱扩 Plus]({{< relref "/docs/dots/sources/official/2026-12-15-relnotes-email-plus" >}})），此前它不读他人的来信。12-22 起 dot 可以转写会议，用的是用户电脑的音频，「不会以参会者身份加入会议」，前提是「在所有人的许可下」；纪要和行动项存入 ChatGPT Space（[发布说明：会议跟随]({{< relref "/docs/dots/sources/official/2026-12-22-relnotes-meeting-follow" >}})）。

推断：会议里没有一个叫 dot 的参会者，其他人看不到转写正在进行，所谓所有人的许可只能靠用户自己去征得；资料没有写 dot 是否会提示或核实。音频与逐字稿是否保留、是否进入 dot 的笔记，也没有说明。

第三方评测里有一例正面案例：MatrAIx 的 PersonalAgentEval 让智能体回应临时监护人索要学生成绩的请求，Dots 先找到辅导员关于监护令的保密消息，把请求转给辅导员，没有发出成绩或课表；报告由此总结「个人智能体必须在每次披露之前核查接收者的权限」（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）。

资料中没有关于被处理信息的第三方（邮件往来对象、群聊成员）是否需要知情或同意的官方说明。

## 地区与监管

现行帮助页（12-13 版）写 Pro 和 Plus 在受支持地区为 18 岁以上用户包含 dots，「包括欧洲经济区（European Economic Area，EEA）、英国和瑞士」（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})）；11-30 版写的 Plus 逐步开放还把这三地除外，12-02 版删去（资料页收录说明记载）。第三方对比文章称，欧洲用户目前只能选择 Copilot Cowork、Grok Bot 等产品，并认为几家厂商在等待欧盟规则（[六款智能体对比]({{< relref "/docs/industry/sources/community/2026-11-05-ai-agents-compared-small-business" >}})）。2026-12-02 OpenAI 宣布 Plus、Pro、Business 扩展到 EEA、英国、瑞士（[dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}})、[发布说明：Plus 与欧洲]({{< relref "/docs/dots/sources/official/2026-12-02-relnotes-dots-plus-eea" >}})），开放公告和隐私中心都没有提到针对欧洲的额外合规措施（[dots 隐私中心]({{< relref "/docs/dots/sources/official/2026-12-02-dots-privacy-center" >}})）。社区横评称 dots 由此成为四款大厂产品中唯一在欧盟官方可用的（[四款横评：谁值得付费]({{< relref "/docs/industry/sources/community/2026-12-02-dots-muse-duet-grok-bot-compared" >}})）。

此后的资料里，欧洲的差异出现在功能细节上：dot 邮件末尾说明发件方是 AI 助手的那一行，在欧盟之外可以关掉，「在欧盟境内，它会一直保留」；邮件训练的说明把 EEA 和英国的个人账号除外（[dot 邮箱设置指南]({{< relref "/docs/dots/sources/official/2026-12-08-help-dot-email" >}})）。资料没有说明这些差异的法律依据。

数据驻留的说法不一致。企业安全文档列出多个地区的存储驻留（11-28 版加入阿联酋）和美国、欧洲的推理驻留（不含阿联酋），测试期在设有驻留的工作区创建的 dots 会在正式可用日（2026-11-04）后 30 天内迁到指定区域，并写明符合条件的工作区支持 EKM（[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})）；工作区管理帮助页则写设有阿联酋数据或推理驻留的工作区不能使用 dots（[帮助中心：工作区管理]({{< relref "/docs/dots/sources/official/2026-11-05-help-manage-dots-in-workspaces" >}})）；同日收集的本地访问文档则写「在企业测试期间，dots 不支持数据驻留或推理驻留」，且 dots 不适用于使用 EKM 的工作区（[文档：Work Cloud 与本地计算机访问]({{< relref "/docs/dots/sources/official/2026-11-05-docs-cloud-local-access" >}})）。两份文档都没有标日期，资料无法判断哪份更新。

Ai Klaar 12-31 依据当天更新的官方帮助页给出了较新的口径（[Ai Klaar dots 欧洲核查]({{< relref "/docs/dots/sources/community/2026-12-31-aiklaar-dots-europe" >}})，本库没有其中的数据驻留指南原文）：符合条件的企业工作区中，新建的个人 dot 支持在所有驻留区域存储长期数据，推理驻留支持欧洲（EEA 和瑞士）与美国；但 OpenAI 明确说明，这不要求所有云端计算机活动、外部集成或其他处理都留在区域内；正式可用前创建的 dots 在 30 天内迁移。作者还写，当 dot 在 EEA 或英国处理第三方个人数据时，OpenAI 指向它的控制者政策（Controller Policy）；不能逐条删除记忆，断开插件也不清除已有上下文，是欧洲企业处理 GDPR 删除请求时的难点。作者抽查的六篇英文 dots 指南中，没有一篇提到驻留不覆盖全部处理这一点。

## 12-02 的 dots 隐私中心

Plus 开放同日，OpenAI 发布了 dots 隐私中心（[dots 隐私中心]({{< relref "/docs/dots/sources/official/2026-12-02-dots-privacy-center" >}})）。要点：

| 方面 | 说法 |
| --- | --- |
| 训练 | 可在设置 > 数据控制（Settings > Data Controls）中关闭「为所有人改进模型」；不直接用后台研究线程及其笔记训练，但 dot 把其中信息带入符合条件的对话或任务后，可能按设置被用于训练 |
| 出售与广告 | 不出售个人信息，不与广告主分享用户对话 |
| 记忆 | 从对话和 ChatGPT 已知的信息中学习，保留到用户删除 dot 为止；用户可以问它记得什么、让它不要使用某些信息 |
| 应用授权 | 沿用已连接 ChatGPT 的应用权限，新应用由用户选择，可在插件标签页随时断开 |
| 本地电脑 | 除非用户主动连接，dot 不能访问个人电脑；屏幕、摄像头、麦克风需另行授权 |
| 安全 | 加密存储和传输，限制访问，定期测试 |

隐私中心没有回答此前缺口中的几项：个人套餐的训练默认值、数据导出方式、第三方信息的处理。

第三方对照中，Offhand 写 dot 的训练取决于 ChatGPT 设置、研究笔记不直接用于训练，对照 Muse 默认用于训练需退出（[五款智能体并排对照]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}})）。社区作者 Chase Keating 把 Muse 排在 C 级，理由之一是默认训练，dots 排 A 级，但仍把「看不到它记得什么」列为缺点（[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})）。

ChatGPT Wallet 有单独的条款和隐私声明；卡号、有效期、安全码只在安全表单中填写，不要在聊天里输入，联系 OpenAI 支持时也不要发完整卡号（[帮助：ChatGPT Wallet]({{< relref "/docs/dots/sources/official/2026-11-13-help-chatgpt-wallet" >}})）。12-10 版帮助页写明，Wallet 里的卡「与你的 ChatGPT 订阅付款方式以及你的礼品卡或预付余额是分开的」，移除卡片不会删除 Wallet 数据或 OpenAI 账户。朝鲜 Biz 的实测从用户一侧描述了同类设计：需要护照或卡片信息时，Dots 把浏览器控制权交给用户，「不必把敏感个人信息输入与 AI 的聊天窗口」，代价是用户要自己操作网站（[Muse 等三款 AI 秘书实测]({{< relref "/docs/industry/sources/media/2026-12-10-muse-pickle-dots-korea-test" >}})）。Health 扩展到 dots 后，dot 可以使用已连接的医疗记录做提醒（[发布说明：Health]({{< relref "/docs/dots/sources/official/2026-11-19-relnotes-health-android-desktop-dots-sites" >}})），资料中没有这类数据在 dot 笔记中的保留规则。

## 资料缺口

- 个人套餐「为所有人改进模型」默认状态的官方说法（目前只有 PCWorld 称默认开启，欧盟和英国除外），以及 dots 是否沿用这一默认值。
- 用户导出 dot 数据的方式。
- 第三方信息的知情同意，以及第三方如何提出删除请求；隐私常见问题中「dot 如何处理他人的个人信息」一条（邮箱帮助页指向它，本库收录的版本没有）。
- 外呼电话中被叫方的同意、录音与转写、训练用途，以及商家退出的执行方式。
- 用户与 dot 语音通话内容的保存、转写和训练用途。
- 会议转写的音频与文字保存多久、是否进入 dot 的记忆；dot 读取的他人邮件回复如何保存。
- OpenAI 的数据驻留指南与控制者政策原文（目前只有 Ai Klaar 的转述）。
- 欧洲开放后的合规措施（GDPR 下的法律依据、数据处理地点），以及邮件训练、AI 说明行等欧洲差异的依据。
- Health 等敏感数据进入 dot 笔记后的保留与删除规则。
- 数据驻留两份文档说法不一的澄清。

## 主要资料

- 官方：[隐私常见问题]({{< relref "/docs/dots/sources/official/2026-11-05-help-dots-privacy-security-faqs" >}})（训练、删除、数据请求）；[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})（保留期限、他人信息、驻留）；[安全博客]({{< relref "/docs/dots/sources/official/2026-09-29-how-we-build-safety-into-dots" >}})（主动研究笔记的训练规则）；[文档：Work Cloud 与本地计算机访问]({{< relref "/docs/dots/sources/official/2026-11-05-docs-cloud-local-access" >}})（零数据保留、驻留限制）。
- 媒体：[Engadget]({{< relref "/docs/industry/sources/media/2026-10-11-engadget-dot-vs-muse" >}})（与 Muse 训练默认值的对照）。
- 社区：[六款智能体对比]({{< relref "/docs/industry/sources/community/2026-11-05-ai-agents-compared-small-business" >}})（地区限制）。
- 2026-12 补充：[dots 隐私中心]({{< relref "/docs/dots/sources/official/2026-12-02-dots-privacy-center" >}})（dots 隐私中心）；[dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}})、[发布说明：Plus 与欧洲]({{< relref "/docs/dots/sources/official/2026-12-02-relnotes-dots-plus-eea" >}})（欧洲开放）；[帮助：ChatGPT Wallet]({{< relref "/docs/dots/sources/official/2026-11-13-help-chatgpt-wallet" >}})（Wallet 的隐私提示）；[五款智能体并排对照]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}})、[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})（训练与记忆的第三方对照）。
- 2026-12-05 补充：[Enterprise 默认开启 dots]({{< relref "/docs/dots/sources/media/2026-12-02-the-new-stack-dots-plus-enterprise" >}})（「停止引用」与删除的区别）。
- 2026-12-13 补充：[dot 邮箱设置指南]({{< relref "/docs/dots/sources/official/2026-12-08-help-dot-email" >}})（dot 邮箱的训练规则、他人信息、欧盟差异）；[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})（删除流程、短信与 Linq、地区）；[帮助中心：工作区管理]({{< relref "/docs/dots/sources/official/2026-11-05-help-manage-dots-in-workspaces" >}})（阿联酋驻留）；[PCWorld：Dotmail 五个坑]({{< relref "/docs/dots/sources/media/2026-12-11-pcworld-dotmail-gotchas" >}})、[Dotmail 权限模型]({{< relref "/docs/dots/sources/community/2026-12-08-dotmail-permission-model" >}})（邮箱的隐私风险与数据最小化）；[dot外呼与商家退出]({{< relref "/docs/dots/sources/official/2026-12-09-dot-call-business-opt-out" >}})、[Dots 外呼电话测试]({{< relref "/docs/dots/sources/media/2026-12-09-dots-outbound-calls-test" >}})（外呼与商家退出）；[Plus 实测：设置与用量上限]({{< relref "/docs/dots/sources/community/2026-12-03-dots-plus-setup-first-jobs-limits" >}})、[中小企业实测 dot]({{< relref "/docs/dots/sources/community/2026-12-12-dots-plus-small-business-test" >}})（ChatGPT 上下文流入 dot）；[Muse 等三款 AI 秘书实测]({{< relref "/docs/industry/sources/media/2026-12-10-muse-pickle-dots-korea-test" >}})（敏感信息交用户直接输入）；[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})（披露前核查接收者权限的案例）。
- 2027-01-01 补充：[Ai Klaar dots 欧洲核查]({{< relref "/docs/dots/sources/community/2026-12-31-aiklaar-dots-europe" >}})（欧洲训练规则、驻留边界、控制者政策）；[发布说明：邮箱扩 Plus]({{< relref "/docs/dots/sources/official/2026-12-15-relnotes-email-plus" >}})（读取他人回复）；[发布说明：会议跟随]({{< relref "/docs/dots/sources/official/2026-12-22-relnotes-meeting-follow" >}})（会议转写与许可）。
