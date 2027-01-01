---
title: "Instinct：隐私"
linkTitle: "隐私"
weight: 90
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  Instinct 默认用用户数据训练模型、退出只对之后有效，断开 Google Workspace 会立即删除全部账号数据并重置账号，断开其他服务则不删除已收集的数据；内测期「永久且不可撤销」的许可和采集键盘输入的条款已改写，但群聊成员许可、地区差异仍把负担放在用户身上。
---

## 概要

- **训练默认开启。** 自 2026-08-26 版条款起到 11-17 版，用户数据默认用于训练，可在设置中关闭，只对之后的数据有效；已训练的模型不变，被标记为「安全审查」的数据退出后仍可用于训练。保险库（Vault）内容与 Google Workspace 数据不用于训练。
- **内测期条款引发争议后被改写。** TechCrunch 2026-08-24 报道条款授予「永久且不可撤销」的许可，并写明从设备接收屏幕截图、光标移动和键盘输入；据 11-20 的条款解读，11-17 版中这一措辞只适用于用户提交的反馈。
- **12-01 修订的隐私政策没有巴西章节。** 据 ANTI/HYPE，政策分设欧盟、英国、美国、印度居民章节，未提巴西与 LGPD；美国以外用户的数据转到美国或其他国家处理；删除账号最长需 90 天，已转为匿名训练数据的内容可能保留。
- **断开的后果两极。** 据 WPlaybook 12-28 查阅的 12-23 版隐私政策，断开 Google Workspace 会立即删除该账号的全部 Instinct 数据（含非 Google 数据）并重置账号，想留副本须先下载；据 11-17 版条款的解读，断开其他服务，已收集的内容仍保留，要另行请求删除。
- **他人数据的许可由用户承担。** 官方称群聊 Instinct 不访问任何人的账户，但条款要求把它拉进群的用户自行取得群成员许可，Instinct 只是「可能」告知自己是 AI。
- **官网 12-11 才有隐私表述，只讲用户可控的一面。** 改版后的官网称「你的信息仍然属于你」，只看用户连接的内容、购买前确认、可随时移除访问；训练默认开启、断开不等于删除等条款内容不在其中。官网列出的接入范围也从早期的「屏幕、音频和位置」变为邮箱、日历、文档和购物应用。
- **免费的代价是数据与保管权。** 社区作者指出，邮箱钥匙、验证码和卡都存在 Instinct 的服务器上，「我们不出售你的个人信息」只出现在美国各州法律的章节；创始人则称佣金模式不需要出售数据。

## 内测期条款：永久许可与设备输入

TechCrunch 2026-08-24 的报道是 Instinct 隐私争议的起点（[TechCrunch：隐私与安全担忧]({{< relref "/docs/instinct/sources/media/2026-08-24-techcrunch-privacy-security" >}})）：

- 服务条款授予 Instinct「永久且不可撤销」的许可，可访问、使用、存储、复制、修改用户提交的任何材料，包括用于训练其模型。
- 条款写明 Instinct 会从用户设备接收屏幕截图、光标移动和键盘输入。
- 测试者 Claire Vo 上午 11 点断开 Google，下午 2 点仍收到收件箱摘要，Instinct 称邮件以纯文本保存以备搜索；Peter Yang 要求删除 Gmail 记录被拒，团队之后在设置里增加了删除外部数据的工具。

WIRED 的长期试用文章也称条款宽泛，允许公司「至少使用你的部分对话」训练模型（[WIRED：值得冒险的智能体]({{< relref "/docs/instinct/sources/media/2026-09-24-wired-agent-worth-the-risk" >}})）。AgentMsgr 的对照表把 Instinct 的隐私描述为起步不顺、TechCrunch 报道后重写条款（[Poke 替代品对照]({{< relref "/docs/industry/sources/community/2026-11-25-poke-alternatives-ai-assistants-text" >}})）。

## 训练：默认开启，只能向后退出

各资料对现行条款的描述一致：

- Gadgets Now 读的是 8 月 26 日修订的条款：训练默认开启，退出只从退出时起生效，已训练的模型保留训练结果，被标记为需安全审查的数据仍可用于训练；保险库项目与 Google Workspace 数据不用于训练（[Gadgets Now：毛伊岛之行]({{< relref "/docs/instinct/sources/media/2026-09-27-instinct-maui-trip-whatsapp" >}})）。
- 11-20 的条款解读按 2026-11-17 版写：训练开关在 `app.instinct.com/settings`，只对今后有效，密码库内容不用于训练（[授权改写四条规则]({{< relref "/docs/instinct/sources/community/2026-11-20-instinct-terms-authorization-rules" >}})）。
- 11-24 的作者用埃及号码新注册账号，「这个开关从一开始就是打开的」（[免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}})）。Offhand、dev.to 的对照表也写「需选择退出」或默认训练（[五款智能体并排对照]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}})、[六款主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}})）。
- Personal Agent Bench 的账号拆解（页面标注更新于 2026-10-27）直接引用隐私政策，称它使用信息「以评估、微调和训练为我们的产品与技术提供动力的 AI 模型」，可在设置中退出，但政策仍保留对标记为安全审查的材料训练，条款豁免了放入凭证保险库的内容（[Instinct 拆解]({{< relref "/docs/instinct/sources/community/2026-10-27-instinct-teardown-personal-agent-bench" >}})）。
- ANTI/HYPE 12-04 按 12-01 修订的隐私政策写：训练默认开启，在 app.instinct.com/settings 关闭，只对之后生效，被标记为安全复审的内容仍可能被使用；来自 Gmail 的内容与 Vault 内容不在训练范围（[巴西 WhatsApp 可用]({{< relref "/docs/instinct/sources/media/2026-12-04-antihype-brazil-whatsapp" >}})）。OpenAssistant 12-02 复核的对照同样写默认训练、可选择退出（[十五款个人助理对照]({{< relref "/docs/industry/sources/community/2026-10-03-15-personal-assistants-openassistant" >}})）。

WPlaybook 查阅的 12-23 版写法相同：Vault 内容不用于训练，一般使用数据可在设置中退出、只对未来生效，被标记为安全审查的数据仍可能用于训练；Google Workspace 数据遵守 Google 的 Limited Use 政策，不用于训练模型或投放广告（[Instinct AI 指南]({{< relref "/docs/instinct/sources/community/2026-12-29-instinct-waitlist-hands-on" >}})）。

因此，从 2026-08 到 12 月下旬，默认训练、可退出、只向后生效这三点没有变化。变化的是许可范围：据 [授权改写四条规则]({{< relref "/docs/instinct/sources/community/2026-11-20-instinct-terms-authorization-rules" >}})，11-17 版中「永久且不可撤销」只覆盖用户提交的反馈，而条款仍保留对已连接服务「访问、复制、收集和索引数据」的权利（[免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}})）。ANTI/HYPE 对同一变化的写法略有不同：11-17 版仍允许使用用户材料、包括用于训练，但「不再有永久许可」，并且可以选择关闭（[巴西 WhatsApp 可用]({{< relref "/docs/instinct/sources/media/2026-12-04-antihype-brazil-whatsapp" >}})）；它没有提只覆盖反馈这一层。

## 数据范围、保留与删除

Instinct 要的数据多：Android Authority 作者需交出 Gmail、日历、信用卡和生日，「对于一个重视隐私的人来说，这是件大事」（[Android Authority：一个月使用]({{< relref "/docs/instinct/sources/media/2026-10-17-androidauthority-one-month" >}})）；75 天长测的作者列出它掌握的邮件、日历、旅行、文档、职业关系，有时还有孩子的信息，并问谁能访问、保留多久、能否精确删除（[75 天长测]({{< relref "/docs/instinct/sources/community/2026-11-04-gregtaieb-75-day-test" >}})）。Top5Apps 称它除邮箱、消息、日历外还接入设备的屏幕、音频和位置，作者用了「不同寻常地」一词（[5 款智能体 12 月评测]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})）；Android Authority 12-10 报道 Instinct 进入 Google Messages 时，提到同刊作者用了一个月「也对它需要的访问权限有所保留」，并写明「目前尚不清楚 Instinct 能否访问它自己对话之外的你的其他 Google Messages 会话」（[Instinct 进入 Google Messages]({{< relref "/docs/instinct/sources/media/2026-12-10-androidauthority-google-messages" >}})）。接入范围及官网说法的变化详见 [记忆与上下文]({{< relref "/docs/instinct/analysis/memory" >}})。

保留规则据 11-17 版条款的两篇解读（[授权改写四条规则]({{< relref "/docs/instinct/sources/community/2026-11-20-instinct-terms-authorization-rules" >}})、[免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}})），另注明出处的除外：

| 情形 | 处理 |
| --- | --- |
| 断开 Google Workspace | 11-17 版条款：停止保留或使用该账号数据（法律要求保留的除外）。12-23 版隐私政策：立即删除全部 Instinct 账号数据，包括非 Google 数据，并重置账号（据 [Instinct AI 指南]({{< relref "/docs/instinct/sources/community/2026-12-29-instinct-waitlist-hands-on" >}})） |
| 断开其他服务 | 断开前收集的数据（含对话记录）保留 |
| 停止使用 | 不自动删除，须明确请求删除账号或数据 |
| 删除账号 | 最长需 90 天；已转为匿名训练数据的内容可能继续保留（12-01 隐私政策，据 [巴西 WhatsApp 可用]({{< relref "/docs/instinct/sources/media/2026-12-04-antihype-brazil-whatsapp" >}})）；12-23 版仍写最长 90 天，部分记录因法律、防欺诈、安全或财务原因保留更久（据 [Instinct AI 指南]({{< relref "/docs/instinct/sources/community/2026-12-29-instinct-waitlist-hands-on" >}})） |

[免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}}) 把「现在断开 Google 会停止保留」看作相对 8 月的变化。创始人称「数据的主权永远属于用户自己」，权限可以一键收回（[Z Finance：Noah Shinn 访谈整理]({{< relref "/docs/instinct/sources/community/2026-09-30-zfinance-noah-shinn-interview" >}})）；按上表，收回 Google 以外的权限不等于删除已有数据，收回 Google 权限则会连其他数据一起清空。据 ANTI/HYPE，切断 Gmail 等服务的访问在 app.instinct.com/workspace 操作（[巴西 WhatsApp 可用]({{< relref "/docs/instinct/sources/media/2026-12-04-antihype-brazil-whatsapp" >}})）。Personal Agent Bench 称账号里「删除有成文的说明，覆盖存储、训练、位置与桌面索引」，但没有引用说明正文；同文指出记忆文件受 git 版本控制，纠正后的旧信息仍留在历史中（[Instinct 拆解]({{< relref "/docs/instinct/sources/community/2026-10-27-instinct-teardown-personal-agent-bench" >}})），删除说明是否覆盖这部分不明。

## 第三方数据：群聊与可信网络

- **群聊。** 官方称群聊里的 Instinct「只知道群聊里的内容，不知道任何人的账户或数据」，需要个人信息时经个人 Instinct 并先确认（[群聊全面开放]({{< relref "/docs/instinct/sources/official/2026-10-27-instinct-group-chats-everyone" >}})）；TechCrunch 也写明群组 Instinct 无法访问个人账户（[TechCrunch：群聊上线]({{< relref "/docs/instinct/sources/media/2026-10-05-techcrunch-group-chats" >}})）。但据 [免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}}) 对条款的解读，把 Instinct 拉进群就等于授权它处理群成员写的内容，「取得必要许可的负担放在你身上」，Instinct 只是「可能」通知群成员它是 AI。
- **可信网络。** 创始人称他人可通过可信网络把日历、邮件片段开放给用户的 Instinct，权限按关系区分（[Z Finance：Noah Shinn 访谈整理]({{< relref "/docs/instinct/sources/community/2026-09-30-zfinance-noah-shinn-interview" >}})）；资料没有说明对方如何同意。六周长测中，作者把邀请码给了女友，让自己的 Instinct 在他开会时自动告诉她的 Instinct 他在忙，范围限定为「一个人、一类信息、我的会议和安排」；作者说不知道两个智能体之间传的是什么，他若自建会只传字段、单向、可撤销（[Instinct 六周长测]({{< relref "/docs/instinct/sources/community/2026-12-09-haroon-six-weeks" >}})）。
- **对外沟通中的身份。** TechCrunch 认为专属邮箱让用户不必把自己的邮箱、电话交给商家，但也模糊了商家「在和谁打交道」（[TechCrunch：专属邮箱]({{< relref "/docs/instinct/sources/media/2026-09-09-techcrunch-email-address" >}})）。

## 保管权与商业利益

11-24 的作者认为 Instinct 在自己服务器上保管用户的邮箱钥匙、验证码和卡，而自托管方案的保管权在用户，「保管权是一种设计选择，不是技术上的必然」；「我们不出售你的个人信息」只出现在涉及美国各州法律的章节（[免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}})）。同文提到 9 月下旬的「精选（Selections）」功能依据邮件和行程推送未经请求的商品推荐，作者认为存在利益冲突，但承认没有证据显示推荐卖给出价最高的商家；创始人的说法是商家为交易付佣金，所以不需要出售个人数据（[免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}})）。The Verge 也转述 TechCrunch 称 Instinct 已试过推送「推荐产品」（[The Verge：对比 Muse 实测]({{< relref "/docs/instinct/sources/media/2026-10-09-verge-hands-on-muse" >}})）。商业模式见 [商业与规模]({{< relref "/docs/instinct/analysis/business" >}})。

社区的态度分两派：一派看重便利，一派认为访问权限和数据留存「代价过高」（[Instinct 安全实测]({{< relref "/docs/instinct/sources/community/2026-11-10-instinct-security-test-refractal" >}})）。WIRED 的横测记者提到有人称 Instinct 好到不在乎隐私，本人不接受（[WIRED：六个智能体一日横测]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})）。12-02 一篇个人博客的深度调研在对照表「明显边界」一栏给 Instinct 写「条款把责任压给用户，赔偿上限 100 美元；隐私争议大」（[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})）。30 天实测的用户建议连接收件箱或存卡前先读条款，可用虚拟卡（[Instinct 30 天实测]({{< relref "/docs/instinct/sources/community/2026-11-05-women-ai-club-30-day-review" >}})）；[免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}}) 的作者建议首次对话前关掉训练开关，不接银行、不放密码、不给验证码。

## 地区与法律

- 2026-12-01 修订的隐私政策设有欧盟、英国、美国、印度居民章节，未提巴西，也未提巴西《通用数据保护法》（LGPD）；美国以外用户的数据会转移到美国或其他国家存储和处理（[巴西 WhatsApp 可用]({{< relref "/docs/instinct/sources/media/2026-12-04-antihype-brazil-whatsapp" >}})）。ANTI/HYPE 12-04 已确认巴西用户可经 WhatsApp 使用，见 [开放与价格]({{< relref "/docs/instinct/analysis/access-pricing" >}})；据 Shinn 12-10 的说法，Meta 的限制自 12-14 起生效后，Instinct 只在欧洲、巴西和土耳其保留 WhatsApp（[Meta 限制 Instinct 用 WhatsApp]({{< relref "/docs/instinct/sources/media/2026-12-10-engadget-whatsapp-ban" >}})；以色列 12-23 恢复，[以色列恢复 WhatsApp]({{< relref "/docs/instinct/sources/media/2026-12-23-israel-whatsapp-restored" >}})），政策缺少巴西章节的问题并未因渠道变化而消失。
- 12-23 版隐私政策称 Instinct 位于美国，其他地区用户的数据可能在美国或其他国家存储与处理；手机应用的 Face ID、Touch ID 认证只在设备上进行，Instinct 不接收、不存储生物识别数据（[Instinct AI 指南]({{< relref "/docs/instinct/sources/community/2026-12-29-instinct-waitlist-hands-on" >}})）。该文没有写这一版是否仍按地区分章节。
- 欧盟和英国消费者不受 100 美元责任上限和仲裁条款约束；埃及用户拿到默认版本，埃及 2020 年第 151 号个人数据保护法是否适用「仍然悬而未决」（[免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}})）。
- 争议走个人仲裁、放弃集体诉讼，注册后 30 天内可书面退出（[授权改写四条规则]({{< relref "/docs/instinct/sources/community/2026-11-20-instinct-terms-authorization-rules" >}})、[免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}})）。条款还指定 Instinct 作为用户的代理人签署协议和购买，对用户的约束力「如同用户亲自签署一样」（[Gadgets Now：毛伊岛之行]({{< relref "/docs/instinct/sources/media/2026-09-27-instinct-maui-trip-whatsapp" >}})）；授权与责任见 [安全]({{< relref "/docs/instinct/analysis/security" >}})。

## 官网的隐私表述：12-11 改版才出现

11-05 版官网（资料页收录说明记载）只有三段产品介绍，没有任何隐私或安全表述。2026-12-11 发现的改版首页新增「设计上注重隐私与安全」一节：「你的信息仍然属于你。Instinct 只看你连接的内容，在购买前会与你确认，你也可以随时移除它的访问权限。」连接器一节还说用户「始终掌控它能看到什么、能做什么」（[官网首页]({{< relref "/docs/instinct/sources/official/2026-11-05-instinct-homepage" >}})）。改版与 12-10 宣布的独立 App 和多渠道扩张同步。

这几句与条款并不冲突，但只覆盖用户可控的一面。对照前文：「只看你连接的内容」之下，条款仍保留对已连接服务「访问、复制、收集和索引数据」的权利（[免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}})）；「随时移除访问」之下，断开 Google 以外的服务不删除已收集的数据，断开 Google 则会清空整个账号；训练默认开启、只能向后退出，官网没有提。官网列出的连接对象也只有邮箱、日历、文档和购物应用，早期公司自述中的屏幕、音频和位置（据 [Instinct 基准聚焦]({{< relref "/docs/instinct/sources/community/2026-09-23-instinct-assistant-analysis" >}}) 9-19 的转述）不再出现；这是宣传口径的变化，资料没有显示接入能力本身是否收窄。

## 资料缺口

- 隐私政策与服务条款原文没有收进资料库，现有描述都来自转述（8-26 版经 Gadgets Now，11-17 版经两篇社区文章与 ANTI/HYPE，12-01 版隐私政策只经 ANTI/HYPE，12-23 版只经 WPlaybook；Personal Agent Bench 10 月的拆解引了隐私政策的一句原文）；官网 12-11 的隐私表述是唯一收进资料库的官方隐私文字。
- 数据保存期限、删除是否覆盖 git 历史中的旧记忆（删除账号「最长需要 90 天」只有 ANTI/HYPE 对 12-01 隐私政策的转述；[Instinct 拆解]({{< relref "/docs/instinct/sources/community/2026-10-27-instinct-teardown-personal-agent-bench" >}}) 只说账号里有覆盖存储、训练、位置与桌面索引的删除说明，未引正文）。
- 断开 Google Workspace 即清空账号的规则何时写入、是否包括 Vault 与 git 历史；12-23 版相对 12-01 版的全部改动。
- 巴西等隐私政策未设章节的地区适用哪一版规则。
- 经 Google Messages（RCS）使用时，Instinct 能否读到用户与他人的其他会话；之前资料只确认它读不到 iMessage、WhatsApp 里的他人对话。
- 官网不再提屏幕、音频和位置，是宣传口径变化还是接入能力收窄。
- 屏幕截图、键盘输入的采集条款在 11-17 版是否仍在。
- 欧盟、英国以外地区（如印度、埃及）的监管反应；公司对 8 月 TechCrunch 报道的正式回应。

## 主要资料

**官方**
- [群聊全面开放]({{< relref "/docs/instinct/sources/official/2026-10-27-instinct-group-chats-everyone" >}})：群聊 Instinct 的数据边界。
- [官网首页]({{< relref "/docs/instinct/sources/official/2026-11-05-instinct-homepage" >}})：12-11 改版官网新增的隐私与安全表述、连接范围。

**媒体**
- [TechCrunch：隐私与安全担忧]({{< relref "/docs/instinct/sources/media/2026-08-24-techcrunch-privacy-security" >}})：内测期条款、设备输入、删除争议。
- [Gadgets Now：毛伊岛之行]({{< relref "/docs/instinct/sources/media/2026-09-27-instinct-maui-trip-whatsapp" >}})：8-26 版条款的训练、代理人、责任条款。
- [WIRED：值得冒险的智能体]({{< relref "/docs/instinct/sources/media/2026-09-24-wired-agent-worth-the-risk" >}})、[Android Authority：一个月使用]({{< relref "/docs/instinct/sources/media/2026-10-17-androidauthority-one-month" >}})：试用者对条款与数据范围的看法。
- [TechCrunch：群聊上线]({{< relref "/docs/instinct/sources/media/2026-10-05-techcrunch-group-chats" >}})、[TechCrunch：专属邮箱]({{< relref "/docs/instinct/sources/media/2026-09-09-techcrunch-email-address" >}})、[The Verge：对比 Muse 实测]({{< relref "/docs/instinct/sources/media/2026-10-09-verge-hands-on-muse" >}})：群聊、邮箱身份、推荐产品。
- [WIRED：六个智能体一日横测]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})：横测记者对隐私取舍的态度。
- [巴西 WhatsApp 可用]({{< relref "/docs/instinct/sources/media/2026-12-04-antihype-brazil-whatsapp" >}})：12-01 隐私政策的地区章节、训练开关与 90 天删除，11-17 版去掉永久许可。
- [Instinct 进入 Google Messages]({{< relref "/docs/instinct/sources/media/2026-12-10-androidauthority-google-messages" >}})：对访问权限的保留、Google Messages 会话访问不明。
- [Meta 限制 Instinct 用 WhatsApp]({{< relref "/docs/instinct/sources/media/2026-12-10-engadget-whatsapp-ban" >}})：12-14 起保留 WhatsApp 的地区。

**社区**
- [授权改写四条规则]({{< relref "/docs/instinct/sources/community/2026-11-20-instinct-terms-authorization-rules" >}})、[免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}})：11-17 版条款解读、新账号的默认设置、地区差异。
- [Z Finance：Noah Shinn 访谈整理]({{< relref "/docs/instinct/sources/community/2026-09-30-zfinance-noah-shinn-interview" >}})：创始人谈数据主权与可信网络。
- [Instinct AI 指南]({{< relref "/docs/instinct/sources/community/2026-12-29-instinct-waitlist-hands-on" >}})：12-23 版隐私政策的训练、断开 Google、删除期限与生物识别条款。
- [75 天长测]({{< relref "/docs/instinct/sources/community/2026-11-04-gregtaieb-75-day-test" >}})、[Instinct 30 天实测]({{< relref "/docs/instinct/sources/community/2026-11-05-women-ai-club-30-day-review" >}})、[Instinct 安全实测]({{< relref "/docs/instinct/sources/community/2026-11-10-instinct-security-test-refractal" >}})：使用者的担忧与建议。
- [六款主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}})、[Poke 替代品对照]({{< relref "/docs/industry/sources/community/2026-11-25-poke-alternatives-ai-assistants-text" >}})、[五款智能体并排对照]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}})：对照表中的训练默认设置。
- [十五款个人助理对照]({{< relref "/docs/industry/sources/community/2026-10-03-15-personal-assistants-openassistant" >}})：12-02 复核的对照，默认训练、可退出。
- [Instinct 拆解]({{< relref "/docs/instinct/sources/community/2026-10-27-instinct-teardown-personal-agent-bench" >}})：引隐私政策的训练条款、删除说明与 git 历史。
- [Instinct 基准聚焦]({{< relref "/docs/instinct/sources/community/2026-09-23-instinct-assistant-analysis" >}})：9 月公司自述的接入范围（屏幕、音频、位置）。
- [Instinct 六周长测]({{< relref "/docs/instinct/sources/community/2026-12-09-haroon-six-weeks" >}})：两个 Instinct 之间共享忙碌状态的范围。
- [5 款智能体 12 月评测]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})、[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})：接入面「不同寻常」与「隐私争议大」的评价。
