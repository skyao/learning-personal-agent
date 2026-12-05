---
title: "隐私"
linkTitle: "隐私"
weight: 90
analyzedAt: 2026-12-05
products: [muse, dots, claude-duet, grok-bot, manus-cue, lingguang, today, gemini-spark, instinct, workbuddy, microsoft-autopilot, poke]
description: >
  多数产品没有自己的隐私规则，训练、保存、删除都沿用宿主账户（ChatGPT、Claude、Cursor、Manus、Google 活动记录、Microsoft 365）的设置；个人账户默认训练或看设置，企业账户默认不训练。断开不等于删除、删除不等于忘记，保存期限普遍不公开。他人信息是共同的薄弱处，争议和监管集中在 Muse；欧洲是开放范围的主要分界线，国内则以 42 号文把调用应用改为须经应用方同意。截至 2026-12-05 的资料，只有 Muse 推出了让厂商看不到数据的可选环境。
---

## 概要

- **隐私规则跟着宿主账户走，智能体专属的数据少有专门规则。** Dots 看 ChatGPT 的「为所有人改进模型」设置，Claude Duet 看 Claude 账户的训练设置，Grok Bot 整体沿用 Cursor 的隐私模式，Manus Cue 沿用 Manus 9-28 版通用政策，Gemini Spark 要求开启 Gemini 活动记录，Microsoft Autopilot 的记忆存进用户 OneDrive、受租户策略约束。只有 Muse、Instinct、Poke 有面向本产品的说法。通话录音、云端计算机快照、会议转录这类智能体才有的数据，多数没有单独的保存期限。
- **训练默认值按账户类型分层：企业默认不训练，个人默认训练或看设置。** Muse、Instinct 默认开启训练、可以退出；Poke 据二手转述除非选「最高隐私」都会训练；Manus 可用去标识化数据，个人账号没有书面退出方式；Gemini Spark 不开活动记录就用不了任务，第三方称其中包括训练和人工审核。Dots、Claude Duet、Microsoft Autopilot 的企业或商业账户默认不训练。退出普遍只对今后有效，已训练进模型的数据不撤回。灵光、WorkBuddy 的资料没有训练说明。
- **断开不等于删除，删除不等于忘记。** Muse、Claude Duet、Instinct、Manus Cue、Dots 断开连接器后，已获得的信息仍留在记忆或对话里；Muse 帮助页承认删除内容后 Muse 可能仍记得学到的信息，Gemini Spark 的「不再提及」只隐藏不删除，Autopilot 报告「已移除」不证明所有副本已抹除。删除粒度普遍粗：Dots 只能整体删 dot，Manus Cue 只能连同 Manus 账号一起删，Grok Bot 删 Bot 不删共享计算机上的文件。
- **厂商能否看到数据，只有 Muse 给了技术上的选项。** 其余产品靠政策和合同限制访问：Gemini Spark 有人工审核，Dots 关闭模型改进后仍可能有人工审查，Microsoft Autopilot 即将让获特别授权的管理员看到互动文本。Muse 12-03 前后推出可选的 Confidential VM，Meta 看不到对话、记忆和操作，代价是暂停语音、电话、Muse Mail 等功能。资料中的另一条路是自托管，数据在自己机器上，安全自己负责。
- **他人信息是共同的薄弱处。** 智能体读邮件、群聊、通讯录、通话对象的信息，但只有零散规则：Gemini Spark、Grok Bot 打电话时声明自己是 AI，Grok Bot、Microsoft Autopilot、Dots 在共享场景中限制带入私人信息；WorkBuddy、Instinct 把取得他人同意的责任交给用户。没有一家给非用户提供查看或删除的入口。Muse 的人物页、iMessage 同步、Signal 读取、冒名发消息是争议最集中的案例。
- **广告和免费模式是隐私问题的商业面。** Muse 承诺对话不进广告系统，同时在测试让 Muse 跟进广告后的行为；Manus Cue 的「关于 Cue 的广告」默认开启并与营销方共享个人信息；Instinct 免费、按交易抽佣，推送过商品推荐。Dots 隐私中心称不出售个人信息、不与广告主分享对话。行业资料多把「靠信任变现」看作免费路线的根本矛盾。
- **欧洲是开放范围的主要分界线，国内监管落在调用授权上。** Gemini Spark 的任务、Grok Bot 在 X 上的 @bot、Claude Duet 都不对欧洲开放；Muse 11-24 上线英国前经 CMA、ICO 介入，欧盟仍未上线；Dots 12-02 才开放 EEA、英国、瑞士。美国只有蒙大拿牵头的多州调查针对 Muse。国内工信部 42 号文要求智能体调用应用须经应用方同意，Today 11-27 为配合生成式人工智能服务评估要求暂时下架。

## 各家做法对照

| 产品 | 训练：默认与退出 | 厂商与他人能否看到 | 删除与保存 | 他人信息 | 地区 | 详见 |
| --- | --- | --- | --- | --- | --- | --- |
| Muse | 默认开启，可关闭，关闭也适用于此前互动；不能从权重撤回；英国稿称不用含私人消息的交互训练 | 默认 Secure VM 靠运营政策，「必要时」可访问；12-03 起可选 Confidential VM | 可逐项删除或 Reset，但删后可能仍记得；保存期限、备份期限未公开 | 人物页、iMessage 同步、Signal 读取、冒名发消息；非用户信息称不关联账户 | 欧盟未上线；英国上线前 CMA、ICO 介入；美国多州调查 | [Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}}) |
| Dots | 个人看「为所有人改进模型」设置（默认值未说明）；企业默认不用；后台研究线程不直接训练 | 关闭模型改进后有限情形仍可能人工审查；不出售、不与广告主分享对话 | 只能整体删 dot，30 天内删除；活跃 dot 的快照没有最长保留期限 | Slack 中只对所有者负责，带入频道前确认 | 12-02 起开放 EEA、英国、瑞士；数据驻留两份文档说法不一 | [Dots：隐私]({{< relref "/docs/dots/analysis/privacy" >}}) |
| Claude Duet | 随 Claude 账户训练设置；据第三方转述，消费者政策排除原始连接器内容 | 资料无 | 对话与记忆保留到用户删除或重置；断开应用后已了解的内容保留 | 资料无专门说明；使用整个账号的应用连接 | 美国、印度、印度尼西亚、巴西、日本 | [Claude Duet 总览]({{< relref "/docs/claude-duet/analysis" >}}) |
| Grok Bot | 沿用 Cursor 隐私模式；电话无论设置都不训练 | Enterprise 有零数据保留、推理钩子不在 Cursor 侧留存内容 | 删账号即删 Cursor 账号，30 天清除；Enterprise 保留期 30–365 天、删除前不通知；共享计算机文件不随 Bot 删除 | 同一用户的 Bot 共用一台计算机，发生过银行数据外流；会议转录 | 计算机在美国；X 上 @bot 不含欧盟、英国、澳大利亚等 | [Grok Bot：隐私]({{< relref "/docs/grok-bot/analysis/privacy" >}}) |
| Manus Cue | 沿用 Manus 政策，可用去标识化数据；个人账号没有书面退出 | 共享对象含营销与衡量供应商、未来买家；「关于 Cue 的广告」默认开启 | 不能只删 Cue；账号删除后 30 天，沙箱免费 7 天、付费 21 天 | 独立号码与邮箱，条款只有禁止未经授权录音等使用限制 | 所有权几经变更 | [Manus Cue：隐私]({{< relref "/docs/manus-cue/analysis/privacy" >}}) |
| 灵光 | 资料无 | 官方称 APASS 把隐私保护嵌入执行过程 | 官方称授权可随时撤销 | 资料无 | 国内 | [灵光 总览]({{< relref "/docs/lingguang/analysis" >}}) |
| Today | 官方称连接数据不训练；对话未说明 | 资料无 | 记忆可查看、修改、删除，团队称删除后底层数据库不保留；保存期限无 | 录音须手动开始；他人同意未说明 | 国内外服务分开运营；11-27 暂时下架 | [Today：隐私]({{< relref "/docs/today/analysis/privacy" >}}) |
| Gemini Spark | 必须开启活动记录（History）；第三方称包括训练与人工审核，被审核的聊天最多保留 3 年 | 人工审核；任务中向网站、MCP 应用、被呼叫商家分享信息 | 删除分散在多个入口；「不再提及」不删除记忆 | 实测中大量使用家人信息；电话开头声明是 AI，商家可退出 | 不含 EEA、英国、瑞士、尼日利亚 | [Gemini Spark：隐私]({{< relref "/docs/gemini-spark/analysis/privacy" >}}) |
| Instinct | 默认开启，只对今后有效；被标记为安全审查的数据退出后仍可用 | 邮箱钥匙、验证码、卡存在厂商服务器 | 断开 Google 停止保留，其他服务不删；删账号最长 90 天，匿名训练数据可能保留 | 群成员许可由拉它进群的用户负责 | 12-01 政策设欧盟、英国、美国、印度章节，未设巴西 | [Instinct：隐私]({{< relref "/docs/instinct/analysis/privacy" >}}) |
| WorkBuddy | 资料无 | 自定义模型称不读不存，本地模型不出本机 | 记忆可关可删，已生成输出不撤回；海外版 PC 端 11-23 起可注销 | 提交前由用户确认已获授权；企业微信聊天记录由独立 Agent 保护 | 国内版、海外版分开 | [WorkBuddy：隐私]({{< relref "/docs/workbuddy/analysis/privacy" >}}) |
| Microsoft Autopilot | 官方称不用于训练基础模型 | 默认由 OpenAI 作为子处理方处理；Purview 即将显示互动文本（需特别授权） | 存用户 OneDrive；管理员不能代删；eDiscovery、保留不覆盖其对话 | 共享对话只用该场景的上下文 | 只在美国、只用工作账户；EU Data Boundary 由管理员确认 | [Microsoft Autopilot：隐私]({{< relref "/docs/microsoft-autopilot/analysis/privacy" >}}) |
| Poke | 据二手转述，除非选「最高隐私」都会训练 | 据 TechCrunch 转述，默认团队看不到 token 内容 | 删除账户最多 24 小时，备份不一定立即清除 | 资料无 | 资料无 | [Poke 总览]({{< relref "/docs/poke/analysis" >}}) |

## 隐私规则跟着宿主账户走

12 个产品中，大多数在发布时没有写自己的隐私规则，而是指向所属平台的账户设置：

| 产品 | 隐私规则指向 | 资料中的表述 |
| --- | --- | --- |
| Dots | ChatGPT 的「为所有人改进模型」设置、OpenAI 隐私门户 | 12-02 才发布 dots 隐私中心（[Dots：隐私]({{< relref "/docs/dots/analysis/privacy" >}})） |
| Claude Duet | Claude 账户的训练设置 | 官方 Duet 资料不谈训练，第三方称「取决于你的 Claude 设置」（[Offhand：五款智能体并排对照]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}})、[四款成本与控制对照]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}})） |
| Grok Bot | Cursor 的隐私模式与条款 | 退出训练「遵循适用的 Cursor 账户和隐私设置」（[Grok Bot：隐私]({{< relref "/docs/grok-bot/analysis/privacy" >}})） |
| Manus Cue | Manus 2026-09-28 版隐私政策与条款 | 没有 Cue 专属条款，账号与数据共用（[Manus Cue：隐私]({{< relref "/docs/manus-cue/analysis/privacy" >}})） |
| Gemini Spark | Gemini 活动记录（History） | 不开启就用不了任务（[Gemini Spark：隐私]({{< relref "/docs/gemini-spark/analysis/privacy" >}})） |
| Microsoft Autopilot | Microsoft 365 租户与 Microsoft Copilot 隐私指南 | 记忆存用户 OneDrive，租户的地理位置与 DLP 策略同样适用（[Microsoft Autopilot：隐私]({{< relref "/docs/microsoft-autopilot/analysis/privacy" >}})） |

社区对照因此常常只能写取决于某项设置或未说明。UseWhichTool 12 月初核查官方页面时，Alexa+、Copilot Cowork、Gemini 的产品页和帮助页都没有写训练政策（[UseWhichTool 13 款对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}})）；Freistyle AI 称 xAI 的 Bot 页面「完全没有数据说明」，但这只是说明放在 Cursor 的文档里（[Freistyle AI：小企业六款对比]({{< relref "/docs/industry/sources/community/2026-11-05-ai-agents-compared-small-business" >}})、[Grok Bot：隐私]({{< relref "/docs/grok-bot/analysis/privacy" >}})）。

推断：沿用宿主账户的好处是用户只需管一个开关，代价是智能体新产生的数据没有对应规则。资料中能看到的缺口包括：Grok Bot 的通话录音和会议转录、Dots 云端计算机快照、Gemini Spark 的远程计算机数据、Manus Cue 的通话录音和第三方网站密码，保存期限都没写或只在企业文档里写。少数单独写明的规则反而出现在新功能上：Grok Bot 11-30 起写明电话「无论你的隐私设置如何」都不用于训练（[Grok Bot：隐私]({{< relref "/docs/grok-bot/analysis/privacy" >}})），Dots 写明后台研究线程不直接用于训练（[Dots：隐私]({{< relref "/docs/dots/analysis/privacy" >}})）。

## 训练：企业默认不用，个人默认用或看设置

| 口径 | 产品 | 退出方式 |
| --- | --- | --- |
| 默认用于训练，可以退出 | Muse、Instinct；Poke（除非选「最高隐私」，二手转述） | Muse 在「设置 > 数据控制」关闭，也适用于此前互动；Instinct 在 app.instinct.com/settings 关闭，只对今后有效 |
| 可能用于训练，个人账号无书面退出 | Manus Cue | 只有 Team 套餐有书面退出方式 |
| 使用前提包含训练（第三方称） | Gemini Spark | 关闭活动记录就不能用任务 |
| 看账户设置，企业默认不用 | Dots、Claude Duet、Grok Bot | ChatGPT、Claude、Cursor 各自的设置 |
| 官方称不用于训练 | Microsoft Autopilot（基础模型）；Today（连接数据）；Grok Bot（电话） | — |
| 资料没有说明 | 灵光、WorkBuddy；Today 的对话内容 | — |

各家的细节见产品页。横向看有三点共性。

**一是企业与个人分层。** OpenAssistant 的对照称 Anthropic 与 OpenAI 的商业套餐默认不训练，Muse 与 Instinct 默认训练、可选择退出（[OpenAssistant：十五款个人助理对照]({{< relref "/docs/industry/sources/community/2026-10-03-15-personal-assistants-openassistant" >}})）；UseWhichTool 记录 Claude 的 Team 套餐默认不训练，Free、Pro、Max、Ultra 可退出（[UseWhichTool 13 款对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}})）。Freistyle AI 据此建议小企业优先用企业账号（[Freistyle AI：小企业六款对比]({{< relref "/docs/industry/sources/community/2026-11-05-ai-agents-compared-small-business" >}})），DataCamp 认为受监管或敏感的工作以 OpenAI 工作区的默认设置为更安全的起点（[DataCamp：Dots 与 Muse 横评]({{< relref "/docs/industry/sources/media/2026-10-27-datacamp-dots-vs-muse" >}})）。

**二是退出只向后生效。** Muse 的设置虽然也适用于此前互动，但已训练进权重的数据无法抽出；Instinct 条款写明已训练的模型不变，被标为安全审查的数据退出后仍可用（[Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}})、[Instinct：隐私]({{< relref "/docs/instinct/analysis/privacy" >}})）。

**三是「去标识化」是普遍的说法，但没有独立审查。** Muse 称训练前移除姓名、邮箱、电话等类别的个人身份信息，Dots 称尽可能去标识化，Manus 称用去标识化数据（[Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}})、[Dots：隐私]({{< relref "/docs/dots/analysis/privacy" >}})、[Manus Cue：隐私]({{< relref "/docs/manus-cue/analysis/privacy" >}})）。DataCamp 指出 Dots 与 Muse「都没有经过独立审计」（[DataCamp：Dots 与 Muse 横评]({{< relref "/docs/industry/sources/media/2026-10-27-datacamp-dots-vs-muse" >}})）。

## 厂商能否看到：政策限制与技术隔离

| 做法 | 产品 | 资料 |
| --- | --- | --- |
| 技术上让厂商看不到内容（可选） | Muse Confidential VM：专用硬件、用户持有密钥，Meta 看不到对话、记忆、文件和代办操作，仍看得到运行元数据、连了哪些服务、与 Meta 自家应用交换的数据 | [Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}}) |
| 靠运营政策限制，「必要时」可访问 | Muse 默认的 Secure VM；Poke 据 TechCrunch 转述默认团队看不到 token 内容，除非用户打开日志开关 | [Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}})、[Poke 总览]({{< relref "/docs/poke/analysis" >}}) |
| 有人工审核 | Gemini Spark（第三方称被审核的聊天最多保留 3 年）；Dots 关闭模型改进后在有限情形下仍可能人工审查 | [Gemini Spark：隐私]({{< relref "/docs/gemini-spark/analysis/privacy" >}})、[Dots：隐私]({{< relref "/docs/dots/analysis/privacy" >}}) |
| 组织管理员可见 | Microsoft Autopilot：Purview 将显示互动文本，需特别授权；Grok Bot：推理钩子把每帧对话发往客户端点，默认影子模式也会发出 | [Microsoft Autopilot：隐私]({{< relref "/docs/microsoft-autopilot/analysis/privacy" >}})、[Grok Bot：隐私]({{< relref "/docs/grok-bot/analysis/privacy" >}}) |
| 数据经第三方模型提供方 | Microsoft Autopilot 默认由 OpenAI 作子处理方；Grok Bot 可能调用子处理方名单上的第三方模型；WorkBuddy 的自定义模型直达第三方 | [Microsoft Autopilot：隐私]({{< relref "/docs/microsoft-autopilot/analysis/privacy" >}})、[Grok Bot：隐私]({{< relref "/docs/grok-bot/analysis/privacy" >}})、[WorkBuddy：隐私]({{< relref "/docs/workbuddy/analysis/privacy" >}}) |

Muse 的 Confidential VM 被排除的功能（语音、图像视频生成、电话、眼镜、共享空间、Muse Mail）正好是要与外部实时交换数据的渠道（[Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}})）。推断：在 Muse 的设计里，厂商看不到数据与能打电话、收发邮件暂时只能二选一。

托管与自托管的取舍是行业资料讨论最多的框架。DEV Community 的对比称，托管型智能体把数据放在别人的基础设施上，「即使传输过程有强加密，提供商如果愿意仍可访问你的内容」，自托管则要用户自己保护机器和密钥（[DEV：六款主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}})）。Rework 把九款产品分成自托管、托管云、混合三条路线（[Rework：九款个人智能体横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}})）；Chase Keating 的评分卡看「谁的电脑保存着你的东西」，自托管的 Hermes 评 S，Dots 评 A，Claude Duet、Gemini Spark、Grok Bot 评 B，Muse 评 C（[Chase Keating：八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})）。资料中唯一的折中做法是未跟踪的 Perplexity Personal Computer：Mac 上的「隐私闸门」可以遮蔽敏感细节、把某一步留在本地处理或先征求同意（[Rework：九款个人智能体横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}})、[MarkTechPost：最佳个人智能体对照]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})）。跟踪的产品里，只有 WorkBuddy 能接本地模型让内容不出本机（[WorkBuddy：隐私]({{< relref "/docs/workbuddy/analysis/privacy" >}})）。

## 保存与删除：断开不等于删除，删除不等于忘记

**断开连接器只停止今后的访问。** 这一点在五个产品的资料里一致：

- Muse：断开只停止新的数据交换，已用过的信息可能留在记忆和对话历史（[Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}})）；
- Claude Duet：断开一个应用停止未来访问，过往信息的记忆保留（[四款成本与控制对照]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}})）；
- Dots：断开插件不删除已获得的信息（[Dots：记忆与上下文]({{< relref "/docs/dots/analysis/memory" >}})）；
- Instinct：现在断开 Google 会停止保留其数据，断开其他服务则已收集内容仍保留（[Instinct：隐私]({{< relref "/docs/instinct/analysis/privacy" >}})）；
- Manus Cue：移除连接器后不再访问，已保存的内容可能留在对话、任务文件或记忆（[Manus Cue：隐私]({{< relref "/docs/manus-cue/analysis/privacy" >}})）。

**删除了原始数据，提炼出的记忆可能还在。** Muse 帮助页承认删除内容后 Muse 可能仍记得从中学到的信息；Gemini Spark 的「不再提及」只隐藏不删除；WorkBuddy 关闭或删除记忆后，已生成的输出不追溯撤回；Microsoft Autopilot 报告「已移除」不证明受保留策略管理的记录和备份已抹除（[Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}})、[Gemini Spark：隐私]({{< relref "/docs/gemini-spark/analysis/privacy" >}})、[WorkBuddy：隐私]({{< relref "/docs/workbuddy/analysis/privacy" >}})、[Microsoft Autopilot：隐私]({{< relref "/docs/microsoft-autopilot/analysis/privacy" >}})）。记忆机制本身的比较见 [记忆与上下文]({{< relref "/analysis/memory" >}})。

**删除粒度普遍粗。** Dots 不能逐条删记忆，只能删整个 dot；Manus Cue 不能只删 Cue；Grok Bot 删除 Bot 不删共享计算机上的文件和登录；Gemini Spark 的任务线程、远程浏览器、远程计算机、短信、邮件各自删除（[Dots：隐私]({{< relref "/docs/dots/analysis/privacy" >}})、[Manus Cue：隐私]({{< relref "/docs/manus-cue/analysis/privacy" >}})、[Grok Bot：隐私]({{< relref "/docs/grok-bot/analysis/privacy" >}})、[Gemini Spark：隐私]({{< relref "/docs/gemini-spark/analysis/privacy" >}})）。

**保存期限普遍不公开。** 资料中写明的数字如下，大多是账号删除后的清除期，而不是正常使用中的保存期：

| 产品 | 数据 | 期限 |
| --- | --- | --- |
| Dots | 删除 dot 后 | 30 天内删除 |
| Dots | 活跃 dot 的云端计算机快照（未启用数据驻留或 EKM 的工作区） | 没有最长保留期限 |
| Grok Bot | 删除账号后 | 30 天内清除 |
| Grok Bot | Enterprise 计算机保留期 | 默认关闭，可设 30–365 天，删除前不通知 |
| Manus Cue | 删除账号后 / 云沙箱 | 30 天 / 免费 7 天、付费 21 天 |
| Instinct | 删除账号 | 最长 90 天，匿名训练数据可能保留 |
| Poke | 删除账户 | 最多 24 小时，备份不一定立即清除 |
| Gemini Spark | 被人工审核的聊天（第三方转述） / Mac 文件备份 | 最多 3 年 / 24 小时 |
| Muse | 眼镜误唤醒语音 | 90 天内删除 |

出处见各产品隐私页。Muse、Claude Duet、Today、灵光、WorkBuddy 都没有正常使用中对话与记忆的保存期限。

## 他人的信息

智能体读邮件、群聊、通讯录和日历，打电话、发消息，必然处理非用户的信息。资料中的处理方式分为以下几类：

| 做法 | 产品与资料 |
| --- | --- |
| 共享场景中限制带入私人信息 | Grok Bot 的 Team Bot 用自己的计算机，发帖前检查每条帖子对相应人员是否可见；Microsoft Autopilot 在共享对话中只用该会议、频道或群聊的上下文；Dots 在 Slack 中只对所有者负责，带入频道前确认（[Grok Bot：隐私]({{< relref "/docs/grok-bot/analysis/privacy" >}})、[Microsoft Autopilot：隐私]({{< relref "/docs/microsoft-autopilot/analysis/privacy" >}})、[Dots：隐私]({{< relref "/docs/dots/analysis/privacy" >}})） |
| 通话对象知情 | Gemini Spark 开头声明是 AI、在录音线路上通话，商家可退出；Grok Bot 官方语音指南称接电话的人应该知道是谁在打、为什么打（[Gemini Spark：隐私]({{< relref "/docs/gemini-spark/analysis/privacy" >}})、[Grok Bot：隐私]({{< relref "/docs/grok-bot/analysis/privacy" >}})） |
| 同意的责任交给用户 | WorkBuddy 要求用户提交前确认已获授权；Instinct 条款把取得群成员许可的负担放在拉它进群的用户身上（[WorkBuddy：隐私]({{< relref "/docs/workbuddy/analysis/privacy" >}})、[Instinct：隐私]({{< relref "/docs/instinct/analysis/privacy" >}})） |
| 只有使用限制 | Manus Cue 条款禁止未经授权录音、冒充他人（[Manus Cue：隐私]({{< relref "/docs/manus-cue/analysis/privacy" >}})） |
| 资料没有说明 | Claude Duet、灵光、Poke；Today 录音中其他参与者的同意（[Today：隐私]({{< relref "/docs/today/analysis/privacy" >}})） |

Muse 是唯一被监管介入的案例：人物页、Mac 应用同步约 18.7 万行 iMessage、经通知权限读取 Signal 消息、以用户身份发出且对方不知道是 AI 的消息和电话。Meta 11-24 补充说明非用户信息不与 Meta 账户关联，但非用户仍没有查看或删除的入口（[Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}})）。

对外沟通的身份也影响他人信息的去向。Muse、Gemini Spark 以用户的账号发消息、用用户邮件里的家人信息；Manus Cue、Instinct 让智能体用自己的号码和邮箱，用户少交出自己的账号，但 TechCrunch 认为这也模糊了商家「在和谁打交道」（[Instinct：隐私]({{< relref "/docs/instinct/analysis/privacy" >}})、[交互渠道]({{< relref "/analysis/channels" >}})）。

行业资料给出的原则相近：Datawhale 综述主张共享日历时「只披露完成协调所需的信息」（[Datawhale 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})）；Rework 建议问清记忆「会不会跟着你进入群聊」（[Rework：九款个人智能体横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}})）；微软发布前的对谈提出「如果我把我的智能体派给你，它不应该告诉你关于我的一切」（[Microsoft Autopilot：隐私]({{< relref "/docs/microsoft-autopilot/analysis/privacy" >}})）。国内的特工宇宙介绍的 Persom 在用户授权下采集微信、飞书中接触到的信息，文中只写「在用户授权的范围内」，没有讨论对方是否同意（[特工宇宙：Persom]({{< relref "/docs/industry/sources/community/2026-11-04-tegongyuzhou-persom-context-performance" >}})）。

推断：各家的规则保护的是用户的私人信息不流到他人面前，很少反过来处理他人的信息进入用户的智能体之后怎么办。后者目前只有 Muse 一家在监管压力下作了表态。

## 广告与免费：隐私的商业面

| 产品 | 与广告、变现的关系 | 资料 |
| --- | --- | --- |
| Muse | 对话和虚拟机数据不进广告系统，但购物、浏览会「间接影响」广告；11 月下旬在美加测试让 Muse 跟进用户看到广告后的行为 | [Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}}) |
| Manus Cue | 「关于 Cue 的广告」默认开启，开启后与营销方共享个人信息 | [Manus Cue：隐私]({{< relref "/docs/manus-cue/analysis/privacy" >}}) |
| Instinct | 免费，商家为交易付佣金；「精选」依据邮件和行程推送商品推荐 | [Instinct：隐私]({{< relref "/docs/instinct/analysis/privacy" >}}) |
| Dots | 隐私中心称不出售个人信息，不与广告主分享对话 | [Dots：隐私]({{< relref "/docs/dots/analysis/privacy" >}}) |
| 灵光 | 负责人林怿认为广告会损害用户信任 | [灵光 总览]({{< relref "/docs/lingguang/analysis" >}}) |

行业资料多把这看作个人智能体商业模式的核心矛盾：

- 潮涌AI 转述投资人 Khosla 的话：「做广告生意的巨头天然和用户隐私冲突」（[潮涌AI：全球 Top15]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}})）。
- Datawhale 综述称免费路线的本质是「用用户的信任换规模，再用规模和交易数据变现」，并称「信任是脆弱资产」（[Datawhale 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})）。
- 具体深刻把「强行塞入竞价广告、私利导流」列为拉低信任的因素，认为「对话流里又不能硬塞传统广告」（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）。
- 腾讯科技的对谈中，Mingke 认为「主权和隐私并不是完全相同的问题」：有人愿意用隐私换便宜和方便，真正的问题是靠订阅、广告或佣金盈利时用户无法决定 Agent 的最高目标（[腾讯科技：PA 这次能成吗]({{< relref "/docs/industry/sources/media/2026-10-26-tencent-tech-can-it-work" >}})）。

## 监管与地区

**欧洲是开放范围的分界线。**

| 产品 | 欧洲（EEA、英国、瑞士） | 资料 |
| --- | --- | --- |
| Gemini Spark | 任务不可用（另含尼日利亚），官方未说明原因 | [Gemini Spark：隐私]({{< relref "/docs/gemini-spark/analysis/privacy" >}}) |
| Grok Bot | X 上 @bot 不可用（另含澳大利亚、冰岛、列支敦士登、挪威） | [Grok Bot：隐私]({{< relref "/docs/grok-bot/analysis/privacy" >}}) |
| Claude Duet | 不可用 | [四款成本与控制对照]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}})、[UseWhichTool 13 款对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}}) |
| Muse | 11-24 上线英国，欧盟未上线 | [Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}}) |
| Dots | 12-02 起 Plus、Pro、Business 开放，此前个人 Pro 不覆盖 | [Dots：隐私]({{< relref "/docs/dots/analysis/privacy" >}}) |
| Instinct | 隐私政策设欧盟、英国章节，欧盟和英国消费者不受 100 美元责任上限和仲裁条款约束 | [Instinct：隐私]({{< relref "/docs/instinct/analysis/privacy" >}}) |
| Microsoft Autopilot | 初期只在美国；OpenAI 子处理是否符合 EU Data Boundary 由管理员确认 | [Microsoft Autopilot：隐私]({{< relref "/docs/microsoft-autopilot/analysis/privacy" >}}) |

据 DataDome 转述财报电话会，Zuckerberg 称英国和欧盟预计耗时更长，因为 Muse 处理的个人数据比聊天机器人更多（[Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}})）。Freistyle AI 认为读邮件、代表用户行动的智能体「正是欧盟关于 AI 透明度与数据保护的规则最常触及的对象」，并称六家厂商中有三家选择等待（[Freistyle AI：小企业六款对比]({{< relref "/docs/industry/sources/community/2026-11-05-ai-agents-compared-small-business" >}})）。Dots 开放欧洲时，公告和隐私中心都没有提到额外的合规措施（[Dots：隐私]({{< relref "/docs/dots/analysis/privacy" >}})）。

**英国与美国的监管已针对 Muse。** 英国上线前，CMA 促成条款修改，ICO 与 Meta 达成自愿监测与报告安排，FCA 称 Meta 拒绝了联合沙盒测试；美国蒙大拿州总检察长 11-23 牵头多州调查，要求 Meta 提交数据用途、为他人建档、未成年人使用等材料（[Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}})）。其他产品没有监管调查的记录。

**国内监管落在调用应用须经应用方同意。** 据具体深刻整理，豆包手机助手 9 月推出「默认允许、可声明退出」的规则，公示期满即有 155 款应用声明拒绝；工信部办公厅 11-06 公布 42 号文，规定「未经应用开发者通过电子签名声明同意，智能体不得强制调用调取应用」，作者认为这把终端智能体调用翻转为默认禁止、显式同意（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）。这条规则保护的是应用方的数据和入口，也间接约束了智能体能拿到的用户数据。国内产品的隐私资料都很少：Today 中国服务由国内主体单独运营，国内外账号、插件分开，11-27 为配合「生成式人工智能服务相关评估流程的最新要求」暂时下架；灵光只有官方的原则性说法（[Today：隐私]({{< relref "/docs/today/analysis/privacy" >}})、[灵光 总览]({{< relref "/docs/lingguang/analysis" >}})）。

**所有权变更也是隐私问题。** Meta 收购 Manus 被国内审查叫停后，Manus 回归独立并删除了一段时间内为部分用户生成的数据；Rank Agents 的编辑因「谁能访问我的数据、在什么规则下」说不清而撤回了对 Cue 的推荐（[Manus Cue：隐私]({{< relref "/docs/manus-cue/analysis/privacy" >}})）。潮涌AI 称这是《外商投资安全审查办法》实施以来「首例公开叫停的AI领域外资收购案」（[潮涌AI：全球 Top15]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}})）。Poke 被 Cognition 收购后，Rework 建议连接敏感账户前先读它的隐私政策，因为产品和政策会有变化（[Rework：九款个人智能体横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}})）。

## 用户的态度与取舍

实测者对隐私的反应多是不安，但仍在使用：WIRED 作者授权 Gemini Spark 后写「隐私，再见」，The Verge 作者称它把数据当作需要挖掘的东西（[Gemini Spark：隐私]({{< relref "/docs/gemini-spark/analysis/privacy" >}})）；光锥智能的作者看到 Today 画像里有自己的姓名和住址，「忍不住吓一跳」，并对照称灵光取信息更克制（[光锥智能：灵光与 Today 实测]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}})）；The Verge 作者对 Claude Duet 能读到每封邮件感到不安（[Claude Duet 总览]({{< relref "/docs/claude-duet/analysis" >}})）。

中国新闻周刊引受访者吴双的说法，用户觉得便利值得付出个人信息就会买单，「前提是用户信任厂商捍卫个人信息安全的能力」，并转述 The Verge 称「保护用户隐私正在变成各家竞相叫卖的卖点」（[中国新闻周刊：巨头押注个人智能体]({{< relref "/docs/industry/sources/media/2026-11-08-china-newsweek-personal-agents" >}})）。鸿煊则把「隐私与信任是最大争议点」列在首位（[鸿煊：PA 到底新在哪]({{< relref "/docs/industry/sources/community/2026-11-06-hongxuan-what-is-new" >}})）。

评测者给出的做法高度一致：只给一个应用、先设只读（[Freistyle AI：小企业六款对比]({{< relref "/docs/industry/sources/community/2026-11-05-ai-agents-compared-small-business" >}})、[Chase Keating：八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})），从一项有边界的周期任务开始（[DataCamp：Dots 与 Muse 横评]({{< relref "/docs/industry/sources/media/2026-10-27-datacamp-dots-vs-muse" >}})），首次对话前关掉训练开关（[Instinct：隐私]({{< relref "/docs/instinct/analysis/privacy" >}})），客户个人信息、密码、合同不交给智能体（[Freistyle AI：小企业六款对比]({{< relref "/docs/industry/sources/community/2026-11-05-ai-agents-compared-small-business" >}})）。

另一种回应是让个人拥有自己的上下文。AI站姐主张个人应有「知情权、授权权、撤销权和迁移权」，否则个人记忆会成为新的平台锁定（[AI站姐：数字生命操作系统]({{< relref "/docs/industry/sources/community/2026-11-05-aizhanjie-digital-life-os" >}})）；腾讯科技对谈中李彪设想独立的可信上下文系统，「授权和记忆也要分开」（[腾讯科技：PA 这次能成吗]({{< relref "/docs/industry/sources/media/2026-10-26-tencent-tech-can-it-work" >}})）；MarkTechPost 把记忆分为自己拥有的文件、厂商笔记、账号即记忆三种，「如果可迁移性重要，就选你自己拥有的文件」（[MarkTechPost：最佳个人智能体对照]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})）。在跟踪的产品中，Microsoft Autopilot 的记忆以 Git 仓库存在用户 OneDrive 并可导出，最接近这一设想（[Microsoft Autopilot：隐私]({{< relref "/docs/microsoft-autopilot/analysis/privacy" >}})）。

## 演变

| 日期 | 事件 | 详见 |
| --- | --- | --- |
| 2026-08-24 | TechCrunch 报道 Instinct 内测条款的「永久且不可撤销」许可与设备输入采集 | [Instinct：隐私]({{< relref "/docs/instinct/analysis/privacy" >}}) |
| 2026-09-08 | Muse 发布，训练默认开启；Confidential VM 预告「今年晚些时候」 | [Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}}) |
| 2026-09-28 | Manus 隐私政策与条款更新，Cue 同日发布 | [Manus Cue：隐私]({{< relref "/docs/manus-cue/analysis/privacy" >}}) |
| 2026-10-20 | Muse 分享链接经被动 DNS 泄露，Meta 暂停分享功能 | [Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}}) |
| 2026-11-06 | 工信部公布 42 号文 | [具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}}) |
| 2026-11-17 | Instinct 条款改写，「永久且不可撤销」只覆盖反馈 | [Instinct：隐私]({{< relref "/docs/instinct/analysis/privacy" >}}) |
| 2026-11-18 至 11-24 | 路透社报道 Muse 读取 Signal 消息；蒙大拿牵头多州调查；Muse 上线英国，Meta 承诺非用户信息不关联账户、不用私人消息训练 | [Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}}) |
| 2026-11-27 | Today 为配合评估要求暂时下架 | [Today：隐私]({{< relref "/docs/today/analysis/privacy" >}}) |
| 2026-11-30 | Grok Bot 写明电话不用于训练，加入数据经纪商退订 | [Grok Bot：隐私]({{< relref "/docs/grok-bot/analysis/privacy" >}}) |
| 2026-12-01 至 12-03 | Instinct 修订隐私政策；Dots 发布隐私中心并开放欧洲；Muse Confidential VM 上线 | [Instinct：隐私]({{< relref "/docs/instinct/analysis/privacy" >}})、[Dots：隐私]({{< relref "/docs/dots/analysis/privacy" >}})、[Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}}) |

推断：9–10 月各家主要靠宿主账户的现成设置应付隐私问题；11 月下旬起，监管（英国、美国多州、国内 42 号文）和事件报道推动了几项专门措施：Muse 的非用户承诺与 Confidential VM、Dots 隐私中心、Grok Bot 的电话训练规则、Instinct 的条款改写。改动集中在训练用途和厂商访问上，保存期限和他人信息仍少有进展。Grok Bot 的数据经纪商退订是资料中第一个以保护用户个人信息为目的的功能。

## 资料缺口

- 多数产品的隐私政策原文不在资料库：Muse（9-17 生效版及各地区版本）、Instinct、Manus、Today（国际版与中国区）、WorkBuddy、灵光、Gemini（History 说明）、Cursor（Grok Bot）；Poke 的隐私政策按收录规则不收。现有说法多来自第三方转述。
- 个人账户训练开关的默认值：Dots、Claude Duet、Grok Bot（Cursor 个人用户）都没有一手说明。
- 正常使用中对话、记忆、云端计算机数据的保存期限；删除后备份的处理。只有 Dots、Grok Bot 的企业文档较完整。
- 非用户（通话对象、邮件往来人、群聊成员）的知情、同意与删除途径；除 Muse 外没有一家有说明，也没有第三方提出请求的实际结果。
- 欧洲排除的原因：Gemini Spark、Grok Bot、Claude Duet 都没有说明；Dots 开放欧洲后的 GDPR 法律依据与处理地点。
- 国内产品在《个人信息保护法》与 42 号文下的具体做法；Today 下架所涉评估的内容。
- Muse Confidential VM 的外部审计结果与开放档位；其他厂商是否有类似计划。

## 主要资料

各产品的资料见对应的产品隐私页或产品总览。本页直接引用的 industry 资料：

| 资料 | 用途 |
| --- | --- |
| [UseWhichTool 13 款对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}})、[OpenAssistant：十五款个人助理对照]({{< relref "/docs/industry/sources/community/2026-10-03-15-personal-assistants-openassistant" >}})、[Offhand：五款智能体并排对照]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}})、[四款成本与控制对照]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}}) | 训练政策、地区的多产品对照 |
| [Freistyle AI：小企业六款对比]({{< relref "/docs/industry/sources/community/2026-11-05-ai-agents-compared-small-business" >}}) | 六家厂商数据说明的清晰度、欧盟规则、小企业建议 |
| [DEV：六款主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}})、[Rework：九款个人智能体横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}})、[Chase Keating：八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})、[MarkTechPost：最佳个人智能体对照]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}}) | 托管与自托管的取舍、记忆归属、选购建议 |
| [DataCamp：Dots 与 Muse 横评]({{< relref "/docs/industry/sources/media/2026-10-27-datacamp-dots-vs-muse" >}})、[Engadget：Dot 与 Muse]({{< relref "/docs/industry/sources/media/2026-10-11-engadget-dot-vs-muse" >}}) | Dots 与 Muse 的训练默认值对照、独立审计 |
| [中国新闻周刊：巨头押注个人智能体]({{< relref "/docs/industry/sources/media/2026-11-08-china-newsweek-personal-agents" >}})、[光锥智能：灵光与 Today 实测]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}})、[鸿煊：PA 到底新在哪]({{< relref "/docs/industry/sources/community/2026-11-06-hongxuan-what-is-new" >}}) | 便利与个人信息的取舍、实测者的反应 |
| [腾讯科技：PA 这次能成吗]({{< relref "/docs/industry/sources/media/2026-10-26-tencent-tech-can-it-work" >}})、[AI站姐：数字生命操作系统]({{< relref "/docs/industry/sources/community/2026-11-05-aizhanjie-digital-life-os" >}})、[特工宇宙：Persom]({{< relref "/docs/industry/sources/community/2026-11-04-tegongyuzhou-persom-context-performance" >}}) | 数据主权、个人上下文、授权与记忆分离 |
| [Datawhale 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})、[潮涌AI：全球 Top15]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}})、[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}}) | 免费模式与信任、广告与隐私冲突、42 号文与 SAEP、Manus 收购叫停 |
