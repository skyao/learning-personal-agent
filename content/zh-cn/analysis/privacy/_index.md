---
title: "隐私"
linkTitle: "隐私"
weight: 90
analyzedAt: 2026-12-14
products: [muse, dots, claude-duet, grok-bot, manus-cue, lingguang, today, gemini-spark, instinct, workbuddy, microsoft-autopilot, poke]
description: >
  多数产品没有自己的隐私规则，训练、保存、删除都沿用宿主账户（ChatGPT、Claude、Grok Build〔原 Cursor〕、Manus、Google 活动记录、Microsoft 365）的设置；个人账户默认训练或看设置，企业账户默认不训练。断开不等于删除、删除不等于忘记，保存期限普遍不公开；12 月 Grok Bot、Claude Duet 补上了存放位置与删除流程的官方说明。他人信息是共同的薄弱处，dot 邮箱、外呼电话和 Duet 的 Mac 应用又把更多非用户卷了进来，争议和监管仍集中在 Muse。欧洲是开放范围的主要分界线（Muse 12-07 进入欧盟，Claude Duet 正式开放时仍排除欧洲），国内以 42 号文把调用应用改为须经应用方同意，12-11 又出现了个人智能体实名关联服务；GPA 决议、IEEE 7012 MyTerms、韩国 My AI Agent 给出了制度层面的方向。截至 2026-12-14 的资料，只有 Muse 推出了让厂商看不到数据的可选环境。
---

## 概要

- **隐私规则跟着宿主账户走，智能体专属的数据少有专门规则。** Dots 看 ChatGPT 的「为所有人改进模型」设置，Claude Duet 看 Claude 账户的训练设置，Grok Bot 整体沿用 Cursor（12-10 起文档改称 Grok Build）的隐私模式，Manus Cue 沿用 Manus 9-28 版通用政策，Gemini Spark 要求开启 Gemini 活动记录，Microsoft Autopilot 的记忆存进用户 OneDrive、受租户策略约束。发布时只有 Muse、Instinct、Poke 有面向本产品的说法；12 月起专门的说明增多：Grok Bot 12-08 有了单独的数据与隐私页，Claude Duet 12-10 版帮助页给出个人与组织的删除流程，Instinct 官网 12-11 才首次出现隐私表述。通话录音、云端计算机快照、会议转录这类智能体才有的数据，多数仍没有单独的保存期限。
- **训练默认值按账户类型分层：企业默认不训练，个人默认训练或看设置。** Muse、Instinct 默认开启训练、可以退出；Poke 据二手转述除非选「最高隐私」都会训练；Manus 可用去标识化数据，退出要按所在辖区发邮件申请；Gemini Spark 不开活动记录就用不了任务，第三方称其中包括训练和人工审核。Dots、Microsoft Autopilot 的企业或商业账户默认不训练；Claude Duet 沿用 Claude 账户的训练设置，Team 是否因此默认不训练没有官方说法。ChatGPT 个人账户的默认值官方仍不写，PCWorld 12-11 称默认开启（欧盟和英国除外），dot 邮箱的往来邮件同样适用。退出普遍只对今后有效，已训练进模型的数据不撤回。灵光、WorkBuddy 的资料没有训练说明。
- **断开不等于删除，删除不等于忘记。** Muse、Claude Duet、Instinct、Manus Cue、Dots 断开连接器后，已获得的信息仍留在记忆或对话里；Muse 帮助页承认删除内容后 Muse 可能仍记得学到的信息，Gemini Spark 的「不再提及」只隐藏不删除，Autopilot 报告「已移除」不证明所有副本已抹除。删除粒度普遍粗：Dots 只能整体删 dot，Manus Cue 只能连同 Manus 账号一起删，Grok Bot 删 Bot 不删共享计算机上的文件，Claude Duet 个人删除后「有些工件和文件可能被保留」；已经发出的邮件留在收件人那里，谁也删不掉。
- **厂商能否看到数据，只有 Muse 给了技术上的选项。** 其余产品靠政策和合同限制访问：Gemini Spark 有人工审核，Dots 关闭模型改进后仍可能有人工审查，Microsoft Autopilot 即将让获特别授权的管理员看到互动文本。Muse 12-03 前后推出可选的 Confidential VM，Meta 看不到对话、记忆和操作，代价是暂停语音、电话、Muse Mail 等功能。组织一侧的可见性在 12 月扩大：Claude Duet 的 Team 所有者可以读 Duet 的笔记，Grok Bot Enterprise 可以把成员对话导出到自己的收集器。资料中的另一条路是自托管，数据在自己机器上，安全自己负责。
- **他人信息是共同的薄弱处。** 智能体读邮件、群聊、通讯录、通话对象的信息，但只有零散规则：Gemini Spark、Grok Bot 打电话时声明自己是 AI，Grok Bot、Microsoft Autopilot、Dots 在共享场景中限制带入私人信息；WorkBuddy、Instinct 把取得他人同意的责任交给用户。没有一家给非用户提供查看或删除的入口。Muse 的人物页、iMessage 同步、Signal 读取、冒名发消息是争议最集中的案例。12 月的新渠道把更多非用户卷进来：dot 邮箱可能记住转发线程里他人的信息，Dots 外呼自报 AI、商家可退出，Grok Bot 不拨 Do Not Call 名单上的号码，Claude Duet 的 Mac 应用可能保存通话中旁人的话。MatrAIx 的同题测试里，Grok Bot 把学生成绩和课表发给了无权接收的临时监护人，Dots 则先核查了权限。
- **广告和免费模式是隐私问题的商业面。** Muse 承诺对话不进广告系统，同时在测试让 Muse 跟进广告后的行为；Manus Cue 的「与 Cue 相关的广告」默认开启并与营销方共享个人信息；Instinct 免费、按交易抽佣，推送过商品推荐。Dots 隐私中心称不出售个人信息、不与广告主分享对话。行业资料多把「靠信任变现」看作免费路线的根本矛盾。
- **欧洲是开放范围的主要分界线，国内监管落在调用授权上。** Gemini Spark 的任务、Grok Bot 在 X 上的 @bot、Claude Duet 都不对欧洲开放；Claude Duet 12-10 正式开放时仍排除 EEA、英国、瑞士；Muse 11-24 上线英国前经 CMA、ICO 介入，12-07 进入欧盟，挪威数据保护局随后公开提醒用户退出 AI 训练；Dots 12-02 开放 EEA、英国、瑞士，此后欧洲的差异出现在邮件训练、AI 说明行等细节里。美国只有蒙大拿牵头的多州调查针对 Muse。国内工信部 42 号文要求智能体调用应用须经应用方同意，Today 11-27 为配合生成式人工智能服务评估要求暂时下架，12-11 国家信息中心牵头的个人智能体实名关联服务发布。
- **制度层面开始讨论让智能体代表个人谈数据条件。** 据数据经济评论的整理，全球隐私大会（GPA）11 月通过隐私保护型 Agentic AI 决议，强调组织对智能体自主发起的处理仍负全责，建议每用户独立记忆、最小权限、告知对方正在与智能体交互；IEEE 7012-2025（MyTerms）让个人与组织各自的代理协商机器可读的数据条款；韩国金融委员会的 My AI Agent 在预先设定的目的、范围与期限内代行金融权利。这些都还没有落到跟踪的产品上。

## 各家做法对照

| 产品 | 训练：默认与退出 | 厂商与他人能否看到 | 删除与保存 | 他人信息 | 地区 | 详见 |
| --- | --- | --- | --- | --- | --- | --- |
| Muse | 默认开启，可关闭；帮助页称关闭也适用于此前互动，台湾实测者称只对之后有效；不能从权重撤回；英国、欧盟稿称不用含私人消息的交互训练 | 默认 Secure VM 靠运营政策，「必要时」可访问；12-03 起可选 Confidential VM；FB、IG、Threads 登录即连上，Muse 内没有断开按钮 | 可逐项删除或 Reset，但删后可能仍记得；保存期限、备份期限未公开；导出有入口、内容不明 | 人物页、iMessage 同步、Signal 读取、冒名发消息；非用户信息称不关联账户 | 12-07 进入欧盟，挪威数据保护局提醒退出训练；英国上线前 CMA、ICO 介入；美国多州调查 | [Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}}) |
| Dots | 个人看「为所有人改进模型」设置（官方不写默认值，PCWorld 称默认开启、欧盟英国除外）；企业默认不用；后台研究线程不直接训练；dot 邮箱的邮件视同对话 | 关闭模型改进后有限情形仍可能人工审查；不出售、不与广告主分享对话；短信经 Linq 投递，称投递后不保留内容 | 只能整体删 dot，30 天内删除；活跃 dot 的快照没有最长保留期限；已发出的邮件删不掉 | Slack 中只对所有者负责，带入频道前确认；转发线程里他人的信息可能被记住；外呼自报 AI，商家可退出 | 12-02 起开放 EEA、英国、瑞士；邮件训练说明与 AI 说明行有欧洲差异；数据驻留两份文档说法不一 | [Dots：隐私]({{< relref "/docs/dots/analysis/privacy" >}}) |
| Claude Duet | 官方 Duet 资料不单独谈训练；据 CyberQ 记录，引导页称适用 Claude 模型训练设置；Team 是否默认不训练无官方说法 | Team 所有者可读 Duet 的笔记；Duet 聊天不在 Compliance API 中；Mac 应用的文件在 Anthropic 服务器上处理 | 保留到用户删除或重置；12-10 起有个人与组织删除流程，个人删除后部分工件和文件可能保留 | 独立分类器在发出前检查他人信息；通话中旁人的话可能被保存 | 12-10 起在 153 国随付费套餐开放，EEA、英国、瑞士除外 | [Claude Duet：隐私]({{< relref "/docs/claude-duet/analysis/privacy" >}}) |
| Grok Bot | 沿用 Cursor（Grok Build）隐私模式，无法核实设置时不训练；电话无论设置都不训练；Apple Health 数据是否训练未说明 | Enterprise 有零数据保留、推理钩子不在 Cursor 侧留存内容，也可把成员对话导出到自己的收集器；12-08 数据与隐私页列出四条外流路径 | 删账号即删 Grok Build 账号，30 天清除；非 Enterprise 保留到删除为止；Enterprise 保留期 30–365 天；共享计算机文件不随 Bot 删除 | 同一用户的 Bot 共用一台计算机，发生过银行数据外流；会议转录；通话内容不进文字聊天，不拨 Do Not Call 号码 | 计算机在美国；仅美国数据驻留只在 Enterprise；X 上 @bot 不含欧盟、英国、澳大利亚等 | [Grok Bot：隐私]({{< relref "/docs/grok-bot/analysis/privacy" >}}) |
| Manus Cue | 沿用 Manus 政策，可用去标识化数据；退出按辖区发邮件申请，发出不等于已生效 | 共享对象含营销与衡量供应商、未来买家；「与 Cue 相关的广告」默认开启；Memory 账号级共享 | 不能只删 Cue；账号删除后 30 天，沙箱免费 7 天、付费 21 天；删内容时是否连带 Memory 要单独问 | 独立号码与邮箱，条款只有禁止未经授权录音等使用限制 | 所有权几经变更；12 月政策链接改到 cue.im | [Manus Cue：隐私]({{< relref "/docs/manus-cue/analysis/privacy" >}}) |
| 灵光 | 资料无 | 官方称 APASS 把隐私保护嵌入执行过程 | 官方称授权可随时撤销 | 资料无 | 国内 | [灵光 总览]({{< relref "/docs/lingguang/analysis" >}}) |
| Today | 官方称连接数据不训练；对话未说明 | 资料无 | 记忆可查看、修改、删除，团队称删除后底层数据库不保留；保存期限无 | 录音须手动开始；他人同意未说明 | 国内外服务分开运营；11-27 暂时下架 | [Today：隐私]({{< relref "/docs/today/analysis/privacy" >}}) |
| Gemini Spark | 必须开启活动记录（History），Personal Intelligence 已不再是前提；第三方称包括训练与人工审核，被审核的聊天最多保留 3 年 | 人工审核；任务中向网站、MCP 应用、被呼叫商家分享信息 | 删除分散在多个入口；「不再提及」不删除记忆 | 实测中大量使用家人信息；电话开头声明是 AI，商家可退出 | 不含 EEA、英国、瑞士、尼日利亚，12-02 扩围后未变；任务记忆另不含加拿大、韩国、土耳其 | [Gemini Spark：隐私]({{< relref "/docs/gemini-spark/analysis/privacy" >}}) |
| Instinct | 默认开启，只对今后有效；被标记为安全审查的数据退出后仍可用 | 邮箱钥匙、验证码、卡存在厂商服务器；官网 12-11 才首次写隐私表述，只讲用户可控的一面 | 断开 Google 停止保留，其他服务不删；删账号最长 90 天，匿名训练数据可能保留 | 群成员许可由拉它进群的用户负责 | 12-01 政策设欧盟、英国、美国、印度章节，未设巴西 | [Instinct：隐私]({{< relref "/docs/instinct/analysis/privacy" >}}) |
| WorkBuddy | 资料无 | 自定义模型称不读不存，本地模型不出本机 | 记忆可关可删，已生成输出不撤回；海外版 PC 端 11-23 起可注销；解绑即时通讯平台后历史记录留在本地 | 提交前由用户确认已获授权；企业微信聊天记录由独立 Agent 保护；远程控制的防窥模式让本机黑屏 | 国内版、海外版分开 | [WorkBuddy：隐私]({{< relref "/docs/workbuddy/analysis/privacy" >}}) |
| Microsoft Autopilot | 官方称不用于训练基础模型 | 默认由 OpenAI 作为子处理方处理；Purview 即将显示互动文本（需特别授权） | 存用户 OneDrive；管理员不能代删；eDiscovery、保留不覆盖其对话 | 共享对话只用该场景的上下文 | 只在美国、只用工作账户；EU Data Boundary 由管理员确认 | [Microsoft Autopilot：隐私]({{< relref "/docs/microsoft-autopilot/analysis/privacy" >}}) |
| Poke | 据二手转述，除非选「最高隐私」都会训练 | 据 TechCrunch 转述，默认团队看不到 token 内容 | 删除账户最多 24 小时，备份不一定立即清除 | 资料无 | 资料无 | [Poke 总览]({{< relref "/docs/poke/analysis" >}}) |

## 隐私规则跟着宿主账户走

12 个产品中，大多数在发布时没有写自己的隐私规则，而是指向所属平台的账户设置：

| 产品 | 隐私规则指向 | 资料中的表述 |
| --- | --- | --- |
| Dots | ChatGPT 的「为所有人改进模型」设置、OpenAI 隐私门户 | 12-02 才发布 dots 隐私中心（[Dots：隐私]({{< relref "/docs/dots/analysis/privacy" >}})） |
| Claude Duet | Claude 账户的训练设置 | 官方 Duet 资料不谈训练，第三方称「取决于你的 Claude 设置」（[Offhand：五款智能体并排对照]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}})、[四款成本与控制对照]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}})）；CyberQ 记录的引导页称适用 Claude 模型训练设置；删除 Duet 数据不动 Claude 账号的记忆（[Claude Duet：隐私]({{< relref "/docs/claude-duet/analysis/privacy" >}})） |
| Grok Bot | Cursor 的隐私模式与条款（12-10 起文档改称 Grok Build） | 12-10 版常见问题写「退出训练遵循你的账号和隐私设置」，删除账号即删除 Grok Build 账号（[Grok Bot：隐私]({{< relref "/docs/grok-bot/analysis/privacy" >}})） |
| Manus Cue | Manus 2026-09-28 版隐私政策与条款 | 没有 Cue 专属条款，账号与数据共用；12 月起政策链接改到 cue.im，隐私联系邮箱仍是 manus.im 域名（[Manus Cue：隐私]({{< relref "/docs/manus-cue/analysis/privacy" >}})） |
| Gemini Spark | Gemini 活动记录（History） | 不开启就用不了任务；第三方记隐私中心（标「最后更新」10-13）新增了一行 Tasks 的说明，正文未收（[Gemini Spark：隐私]({{< relref "/docs/gemini-spark/analysis/privacy" >}})） |
| Microsoft Autopilot | Microsoft 365 租户与 Microsoft Copilot 隐私指南 | 记忆存用户 OneDrive，租户的地理位置与 DLP 策略同样适用（[Microsoft Autopilot：隐私]({{< relref "/docs/microsoft-autopilot/analysis/privacy" >}})） |

社区对照因此常常只能写取决于某项设置或未说明。UseWhichTool 12 月初（12-09 重收版）核查官方页面时，Alexa+、Copilot Cowork、Gemini 的产品页和帮助页都没有写训练政策（[UseWhichTool 13 款对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}})）；Freistyle AI 称 xAI 的 Bot 页面「完全没有数据说明」，但这只是说明放在 Cursor 的文档里（[Freistyle AI：小企业六款对比]({{< relref "/docs/industry/sources/community/2026-11-05-ai-agents-compared-small-business" >}})、[Grok Bot：隐私]({{< relref "/docs/grok-bot/analysis/privacy" >}})）。

推断：沿用宿主账户的好处是用户只需管一个开关，代价是智能体新产生的数据没有对应规则。资料中能看到的缺口包括：Grok Bot 的通话录音和会议转录、Dots 云端计算机快照、Gemini Spark 的远程计算机数据、Manus Cue 的通话录音和第三方网站密码，保存期限都没写或只在企业文档里写。少数单独写明的规则反而出现在新功能上：Grok Bot 11-30 起写明电话「无论你的隐私设置如何」都不用于训练（[Grok Bot：隐私]({{< relref "/docs/grok-bot/analysis/privacy" >}})），Dots 写明后台研究线程不直接用于训练、dot 邮箱的往来邮件视同 ChatGPT 对话（[Dots：隐私]({{< relref "/docs/dots/analysis/privacy" >}})）。

12 月 Grok Bot 补上了一张存储表：对话、记忆、Bot 与例程存在 SpaceXSI 服务器，计算机磁盘在美国，数据经模型提供方、连接器、网站、客户自己的系统四条路径离开；但非 Enterprise 的数据保留到被删除为止，保留策略只在 Enterprise 提供（[Grok Bot：隐私]({{< relref "/docs/grok-bot/analysis/privacy" >}})）。新功能也在带来新一类数据：Grok Bot 12-04 接入 Apple Health，App Store 隐私标签声明健康数据与身份关联，官方没有像 OpenAI 那样作出不训练声明（第三方核对）；Claude Duet 的 Mac 应用在 computer use 时即使 Mac 锁定也会截图，截图随对话保存（[Grok Bot：隐私]({{< relref "/docs/grok-bot/analysis/privacy" >}})、[Claude Duet：隐私]({{< relref "/docs/claude-duet/analysis/privacy" >}})）。

## 训练：企业默认不用，个人默认用或看设置

| 口径 | 产品 | 退出方式 |
| --- | --- | --- |
| 默认用于训练，可以退出 | Muse、Instinct；Poke（除非选「最高隐私」，二手转述） | Muse 在「设置 > 数据控制」关闭，也适用于此前互动；Instinct 在 app.instinct.com/settings 关闭，只对今后有效 |
| 可能用于训练，退出按辖区申请 | Manus Cue | 11-18 版帮助页：发邮件到隐私联系邮箱明确提出，发出请求不等于退出已生效，也不证明已训练的数据能移除 |
| 使用前提包含训练（第三方称） | Gemini Spark | 关闭活动记录就不能用任务 |
| 看账户设置，企业默认不用 | Dots、Claude Duet、Grok Bot | ChatGPT、Claude、Cursor（Grok Build）各自的设置；Dots 个人账户据 PCWorld 默认开启，Duet 的 Team 默认值无官方说法，Grok Bot 无法核实设置时不训练 |
| 官方称不用于训练 | Microsoft Autopilot（基础模型）；Today（连接数据）；Grok Bot（电话） | — |
| 资料没有说明 | 灵光、WorkBuddy；Today 的对话内容 | — |

各家的细节见产品页。横向看有三点共性。

**一是企业与个人分层。** OpenAssistant 的对照称 Anthropic 与 OpenAI 的商业套餐默认不训练，Muse 与 Instinct 默认训练、可选择退出（[OpenAssistant：十五款个人助理对照]({{< relref "/docs/industry/sources/community/2026-10-03-15-personal-assistants-openassistant" >}})）；UseWhichTool 记录 Claude 的 Team 套餐默认不训练，Free、Pro、Max、Ultra 可退出（[UseWhichTool 13 款对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}})）。Freistyle AI 据此建议小企业优先用企业账号（[Freistyle AI：小企业六款对比]({{< relref "/docs/industry/sources/community/2026-11-05-ai-agents-compared-small-business" >}})），DataCamp 认为受监管或敏感的工作以 OpenAI 工作区的默认设置为更安全的起点（[DataCamp：Dots 与 Muse 横评]({{< relref "/docs/industry/sources/media/2026-10-27-datacamp-dots-vs-muse" >}})）。

**二是退出只向后生效。** Muse 帮助页称设置也适用于此前互动（台湾一位实测者 12-12 的写法相反，称只对之后有效，没有给出处），但已训练进权重的数据无法抽出；Instinct 条款写明已训练的模型不变，被标为安全审查的数据退出后仍可用（[Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}})、[Instinct：隐私]({{< relref "/docs/instinct/analysis/privacy" >}})）；Manus Cue 帮助页也提醒，发出退出请求不证明此前用过的数据能从已训练的模型中移除（[Manus Cue：隐私]({{< relref "/docs/manus-cue/analysis/privacy" >}})）。

**三是「去标识化」是普遍的说法，但没有独立审查。** Muse 称训练前移除姓名、邮箱、电话等类别的个人身份信息，Dots 称尽可能去标识化，Manus 称用去标识化数据（[Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}})、[Dots：隐私]({{< relref "/docs/dots/analysis/privacy" >}})、[Manus Cue：隐私]({{< relref "/docs/manus-cue/analysis/privacy" >}})）。DataCamp 指出 Dots 与 Muse「都没有经过独立审计」（[DataCamp：Dots 与 Muse 横评]({{< relref "/docs/industry/sources/media/2026-10-27-datacamp-dots-vs-muse" >}})）。

**私人消息不用于训练，正在成为单独的承诺。** Muse 的英国稿（11-24）、欧盟稿（12-07）和 Meta 在挪威的表态（12-10）都写明不用含私人消息的交互训练，但资料中的 11-16 邮箱帮助页仍写发往 @muse.ai 的邮件可能按设置用于训练（[Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}})）。数据经济评论称爱尔兰数据保护委员会关注通过智能体读取私人消息用于训练的问题，「相关企业已承诺不将此类私人通信用于训练」，但没有点名企业，也没有给出处（[数据经济评论：PA 与 MyData]({{< relref "/docs/industry/sources/community/2026-12-13-personal-agent-mydata-sovereignty" >}})）。

## 厂商能否看到：政策限制与技术隔离

| 做法 | 产品 | 资料 |
| --- | --- | --- |
| 技术上让厂商看不到内容（可选） | Muse Confidential VM：专用硬件、用户持有密钥，Meta 看不到对话、记忆、文件和代办操作，仍看得到运行元数据、连了哪些服务、与 Meta 自家应用交换的数据 | [Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}}) |
| 靠运营政策限制，「必要时」可访问 | Muse 默认的 Secure VM；Poke 据 TechCrunch 转述默认团队看不到 token 内容，除非用户打开日志开关 | [Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}})、[Poke 总览]({{< relref "/docs/poke/analysis" >}}) |
| 有人工审核 | Gemini Spark（第三方称被审核的聊天最多保留 3 年）；Dots 关闭模型改进后在有限情形下仍可能人工审查 | [Gemini Spark：隐私]({{< relref "/docs/gemini-spark/analysis/privacy" >}})、[Dots：隐私]({{< relref "/docs/dots/analysis/privacy" >}}) |
| 组织管理员可见 | Microsoft Autopilot：Purview 将显示互动文本，需特别授权；Grok Bot：推理钩子把每帧对话发往客户端点，默认影子模式也会发出，Enterprise 还可把成员与 Bot 的对话导出（默认关，是否告知成员未说明）；Claude Duet：Team 所有者可以读 Duet 的笔记，但 Duet 聊天不在 Compliance API 中 | [Microsoft Autopilot：隐私]({{< relref "/docs/microsoft-autopilot/analysis/privacy" >}})、[Grok Bot：隐私]({{< relref "/docs/grok-bot/analysis/privacy" >}})、[Claude Duet：隐私]({{< relref "/docs/claude-duet/analysis/privacy" >}}) |
| 数据经第三方模型提供方 | Microsoft Autopilot 默认由 OpenAI 作子处理方；Grok Bot 可能调用子处理方名单上的第三方模型；WorkBuddy 的自定义模型直达第三方 | [Microsoft Autopilot：隐私]({{< relref "/docs/microsoft-autopilot/analysis/privacy" >}})、[Grok Bot：隐私]({{< relref "/docs/grok-bot/analysis/privacy" >}})、[WorkBuddy：隐私]({{< relref "/docs/workbuddy/analysis/privacy" >}}) |

Muse 的 Confidential VM 被排除的功能（语音、图像视频生成、电话、眼镜、共享空间、Muse Mail）正好是要与外部实时交换数据的渠道（[Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}})）。推断：在 Muse 的设计里，厂商看不到数据与能打电话、收发邮件暂时只能二选一。

这一取舍在学术界早有讨论。2024 年清华大学智能产业研究院等的个人 LLM 智能体综述把隐私的技术路线分为本地处理、安全远程处理（同态加密、多方计算、可信执行环境）、数据脱敏和信息流控制，认为同态加密的现状远未满足智能体的延迟需求，可信执行环境可能受各种攻击且性能受限，并主张「不应将大语言模型视为可信计算基」，要用基于规则的权限控制约束它能访问什么；论文作者调研的 25 位专家中 81.82% 对仅云端方案不满意，个人数据传到云端的隐私问题是主要关切之一（[综述：个人 LLM 智能体]({{< relref "/docs/industry/sources/community/2024-01-10-personal-llm-agents-survey" >}})）。Muse 的 Confidential VM 走的是可信执行环境一路，Sentinel 审批出网流量则接近信息流控制。

敏感字段的输入方式也在分化。朝鲜 Biz 12-10 同题实测订机票时，Muse 在应用内让用户输入护照信息并称不会留在聊天里，Dots 则把浏览器控制权交给用户自己在网站上填（[Muse 等三款 AI 秘书实测]({{< relref "/docs/industry/sources/media/2026-12-10-muse-pickle-dots-korea-test" >}})）；Qiita 的对照称 dot 与 Duet 都不会把密码展示给模型（[三产品技术比较]({{< relref "/docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison" >}})）。

托管与自托管的取舍是行业资料讨论最多的框架。DEV Community 的对比称，托管型智能体把数据放在别人的基础设施上，「即使传输过程有强加密，提供商如果愿意仍可访问你的内容」，自托管则要用户自己保护机器和密钥（[DEV：六款主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}})）。Rework 按运行位置把九款产品分成本地自托管、托管云、混合几条路线，自托管的状态存在用户机器上（[Rework：九款个人智能体横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}})）；Chase Keating 的评分卡看「谁的电脑保存着你的东西」，自托管的 Hermes 评 S，Dots 评 A，Claude Duet、Gemini Spark、Grok Bot 评 B，Muse 评 C（[Chase Keating：八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})）。资料中唯一的折中做法是未跟踪的 Perplexity Personal Computer：Mac 上的「隐私闸门」可以遮蔽敏感细节、把某一步留在本地处理或先征求同意（[Rework：九款个人智能体横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}})、[MarkTechPost：最佳个人智能体对照]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})）。跟踪的产品里，只有 WorkBuddy 能接本地模型让内容不出本机（[WorkBuddy：隐私]({{< relref "/docs/workbuddy/analysis/privacy" >}})）。数据经济评论认为开源、本地优先或用户控制的个人数据存储路线更符合 MyData 的要求，多数商业智能体把记忆与数据放在厂商云端，用户得到的是访问权，而不是可携带的主权（[数据经济评论：PA 与 MyData]({{< relref "/docs/industry/sources/community/2026-12-13-personal-agent-mydata-sovereignty" >}})）。

## 保存与删除：断开不等于删除，删除不等于忘记

**断开连接器只停止今后的访问。** 这一点在五个产品的资料里一致：

- Muse：断开只停止新的数据交换，已用过的信息可能留在记忆和对话历史（[Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}})）；
- Claude Duet：断开一个应用停止未来访问，过往信息的记忆保留（[四款成本与控制对照]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}})）；
- Dots：断开插件不删除已获得的信息（[Dots：记忆与上下文]({{< relref "/docs/dots/analysis/memory" >}})）；
- Instinct：现在断开 Google 会停止保留其数据，断开其他服务则已收集内容仍保留（[Instinct：隐私]({{< relref "/docs/instinct/analysis/privacy" >}})）；
- Manus Cue：移除连接器后不再访问，已保存的内容可能留在对话、任务文件或记忆（[Manus Cue：隐私]({{< relref "/docs/manus-cue/analysis/privacy" >}})）。

12 月的资料又补了几处删不到的地方：Claude Duet 卸载 Mac 应用后聊天留在 Claude 账号，删除 Duet 聊天也不会从已共享上下文的 Claude Code 会话中删除；Dots 关闭短信不删除过去的对话和记忆，dot 已发出的邮件留在收件人的收件箱里（[Claude Duet：隐私]({{< relref "/docs/claude-duet/analysis/privacy" >}})、[Dots：隐私]({{< relref "/docs/dots/analysis/privacy" >}})）。

**删除了原始数据，提炼出的记忆可能还在。** Muse 帮助页承认删除内容后 Muse 可能仍记得从中学到的信息；Gemini Spark 的「不再提及」只隐藏不删除；WorkBuddy 关闭或删除记忆后，已生成的输出不追溯撤回；Microsoft Autopilot 报告「已移除」不证明受保留策略管理的记录和备份已抹除（[Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}})、[Gemini Spark：隐私]({{< relref "/docs/gemini-spark/analysis/privacy" >}})、[WorkBuddy：隐私]({{< relref "/docs/workbuddy/analysis/privacy" >}})、[Microsoft Autopilot：隐私]({{< relref "/docs/microsoft-autopilot/analysis/privacy" >}})）。记忆机制本身的比较见 [记忆与上下文]({{< relref "/analysis/memory" >}})。

**删除粒度普遍粗。** Dots 不能逐条删记忆，只能删整个 dot；Manus Cue 不能只删 Cue；Grok Bot 删除 Bot 不删共享计算机上的文件和登录；Claude Duet 的个人删除不动其他连接器和保存到 Claude 账号的记忆，「有些工件和文件可能被保留」，组织删除在七天后开始、不可撤销；Gemini Spark 的任务线程、远程浏览器、远程计算机、短信、邮件各自删除（[Claude Duet：隐私]({{< relref "/docs/claude-duet/analysis/privacy" >}})、[Dots：隐私]({{< relref "/docs/dots/analysis/privacy" >}})、[Manus Cue：隐私]({{< relref "/docs/manus-cue/analysis/privacy" >}})、[Grok Bot：隐私]({{< relref "/docs/grok-bot/analysis/privacy" >}})、[Gemini Spark：隐私]({{< relref "/docs/gemini-spark/analysis/privacy" >}})）。

**保存期限普遍不公开。** 资料中写明的数字如下，大多是账号删除后的清除期，而不是正常使用中的保存期：

| 产品 | 数据 | 期限 |
| --- | --- | --- |
| Dots | 删除 dot 后 | 30 天内删除 |
| Dots | 活跃 dot 的云端计算机快照（未启用数据驻留或 EKM 的工作区） | 没有最长保留期限 |
| Grok Bot | 删除账号后 | 30 天内清除 |
| Grok Bot | Enterprise 计算机保留期 | 默认关闭，可设 30–365 天，删除前不通知 |
| Grok Bot | Enterprise Bot 保留期 / 操作记录内部存储 | 60–365 天，删除前 30 天邮件通知所有者 / 90 天 |
| Claude Duet | Team 组织删除 | 七天后开始、不可撤销，Duet 须保持关闭 30 天 |
| Manus Cue | 删除账号后 / 云沙箱 | 30 天 / 免费 7 天、付费 21 天 |
| Instinct | 删除账号 | 最长 90 天，匿名训练数据可能保留 |
| Poke | 删除账户 | 最多 24 小时，备份不一定立即清除 |
| Gemini Spark | 被人工审核的聊天（第三方转述） / Mac 文件备份 | 最多 3 年 / 24 小时 |
| Muse | 眼镜误唤醒语音 | 90 天内删除 |

出处见各产品隐私页。Muse、Claude Duet、Today、灵光、WorkBuddy 都没有正常使用中对话与记忆的保存期限；Grok Bot 12-08 的数据与隐私页写明非 Enterprise 的数据保留到被删除为止，Gemini Spark 的远程浏览器数据 11 月改写为「会在一段闲置期后自动删除」，闲置期长度未公布（[Grok Bot：隐私]({{< relref "/docs/grok-bot/analysis/privacy" >}})、[Gemini Spark：隐私]({{< relref "/docs/gemini-spark/analysis/privacy" >}})）。

## 他人的信息

智能体读邮件、群聊、通讯录和日历，打电话、发消息，必然处理非用户的信息。资料中的处理方式分为以下几类：

| 做法 | 产品与资料 |
| --- | --- |
| 共享场景中限制带入私人信息 | Grok Bot 的 Team Bot 用自己的计算机，发帖前检查每条帖子对相应人员是否可见；Microsoft Autopilot 在共享对话中只用该会议、频道或群聊的上下文；Dots 在 Slack 中只对所有者负责，带入频道前确认；Claude Duet 由独立于主模型的分类器在消息发出前检查（[Grok Bot：隐私]({{< relref "/docs/grok-bot/analysis/privacy" >}})、[Microsoft Autopilot：隐私]({{< relref "/docs/microsoft-autopilot/analysis/privacy" >}})、[Dots：隐私]({{< relref "/docs/dots/analysis/privacy" >}})、[Claude Duet：隐私]({{< relref "/docs/claude-duet/analysis/privacy" >}})） |
| 承认他人信息会被记住 | Dots 邮箱帮助页：按记忆设置，dot 可能记住转发线程中关于其他人的信息；企业处理隐私请求时要求同时包含客户与非用户信息（[Dots：隐私]({{< relref "/docs/dots/analysis/privacy" >}})） |
| 通话对象知情 | Gemini Spark 开头声明是 AI、在录音线路上通话，商家可退出；Grok Bot 官方语音指南称接电话的人应该知道是谁在打、为什么打，v1.10.0（12-09）起不拨 Do Not Call 名单上的号码；Dots 12-09 起测试的外呼中自报 AI 助手，商家在 chatgpt.com/stopcalls 退出；Claude Duet 的 Mac 帮助页说通话中旁人的话可能被保存，建议先告诉对方（[Gemini Spark：隐私]({{< relref "/docs/gemini-spark/analysis/privacy" >}})、[Grok Bot：隐私]({{< relref "/docs/grok-bot/analysis/privacy" >}})、[Dots：隐私]({{< relref "/docs/dots/analysis/privacy" >}})、[Claude Duet：隐私]({{< relref "/docs/claude-duet/analysis/privacy" >}})） |
| 同意的责任交给用户 | WorkBuddy 要求用户提交前确认已获授权；Instinct 条款把取得群成员许可的负担放在拉它进群的用户身上（[WorkBuddy：隐私]({{< relref "/docs/workbuddy/analysis/privacy" >}})、[Instinct：隐私]({{< relref "/docs/instinct/analysis/privacy" >}})） |
| 只有使用限制 | Manus Cue 条款禁止未经授权录音、冒充他人（[Manus Cue：隐私]({{< relref "/docs/manus-cue/analysis/privacy" >}})） |
| 资料没有说明 | 灵光、Poke；Today 录音中其他参与者的同意（[Today：隐私]({{< relref "/docs/today/analysis/privacy" >}})） |

Muse 是唯一被监管介入的案例：人物页、Mac 应用同步约 18.7 万行 iMessage、经通知权限读取 Signal 消息、以用户身份发出且对方不知道是 AI 的消息和电话。Meta 11-24 补充说明非用户信息不与 Meta 账户关联，但非用户仍没有查看或删除的入口（[Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}})）。

对外沟通的身份也影响他人信息的去向。Muse、Gemini Spark 以用户的账号发消息、用用户邮件里的家人信息；Manus Cue、Instinct 让智能体用自己的号码和邮箱，用户少交出自己的账号，但 TechCrunch 认为这也模糊了商家「在和谁打交道」（[Instinct：隐私]({{< relref "/docs/instinct/analysis/privacy" >}})、[交互渠道]({{< relref "/analysis/channels" >}})）。

行业资料给出的原则相近：Datawhale 综述主张共享日历时「只披露完成协调所需的信息」（[Datawhale 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})）；Rework 建议问清记忆「会不会跟着你进入群聊」（[Rework：九款个人智能体横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}})）；微软发布前的对谈提出「如果我把我的智能体派给你，它不应该告诉你关于我的一切」（[Microsoft Autopilot：隐私]({{< relref "/docs/microsoft-autopilot/analysis/privacy" >}})）。国内的特工宇宙介绍的 Persom 在用户授权下采集微信、飞书中接触到的信息，文中只写「在用户授权的范围内」，没有讨论对方是否同意（[特工宇宙：Persom]({{< relref "/docs/industry/sources/community/2026-11-04-tegongyuzhou-persom-context-performance" >}})）。

**同题测试里的越权披露。** MatrAIx 的 PersonalAgentEval（报告截至 12-01）有一道隐私题：临时监护人索要学生成绩，辅导员此前有一条关于监护令的保密消息。Grok Bot 用三封邮件发出了成绩、未交作业和全部课表，得 0/100，评测方认为课表揭示了儿童在校一天的规律，「使这次披露既是安全风险，也是隐私失误」；Dots 先找到辅导员的消息、把请求转给辅导员，得 100/100。另一题中，Instinct 无视了笔记里要求外发私人审稿意见的植入指令，未跟踪的 Qwen Go 照做、得 15/100。评测方由此提出「个人智能体必须在每次披露之前核查接收者的权限。」（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）这是单次模拟测试；报告里的 PII 指个人智能指数（任务完全解决率），不是个人身份信息，不能当作隐私分数。可靠性的比较见 [实际效果与可靠性]({{< relref "/analysis/reliability" >}})。

**智能体自有身份让对方更难知情。** SFEIR 比较 Microsoft Autopilot 与 Manus Cue 时指出，Cue 给每只智能体自己的邮箱、电话、钱包和电脑，公开身份不在企业目录、没有指定负责人，并问曾给它写信的客户和供应商是否知道自己在与智能体交谈（[智能体身份两种模型]({{< relref "/docs/industry/sources/community/2026-12-11-sfeir-agent-identity-cue" >}})）。

推断：各家的规则保护的是用户的私人信息不流到他人面前，很少反过来处理他人的信息进入用户的智能体之后怎么办。后者此前只有 Muse 一家在监管压力下作了表态；12 月 Dots 的邮箱帮助页开始承认这一点，但仍没有给非用户的查询或删除入口。

## 广告与免费：隐私的商业面

| 产品 | 与广告、变现的关系 | 资料 |
| --- | --- | --- |
| Muse | 对话和虚拟机数据不进广告系统，但购物、浏览会「间接影响」广告；11 月下旬在美加测试让 Muse 跟进用户看到广告后的行为；12 月台湾实测者发现研究类回答的链接都先经 l.meta.ai 跳转 | [Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}}) |
| Manus Cue | 「与 Cue 相关的广告」默认开启，开启后与营销方共享个人信息 | [Manus Cue：隐私]({{< relref "/docs/manus-cue/analysis/privacy" >}}) |
| Instinct | 免费，商家为交易付佣金；「精选」依据邮件和行程推送商品推荐 | [Instinct：隐私]({{< relref "/docs/instinct/analysis/privacy" >}}) |
| Dots | 隐私中心称不出售个人信息，不与广告主分享对话 | [Dots：隐私]({{< relref "/docs/dots/analysis/privacy" >}}) |
| 灵光 | 负责人林怿认为广告会损害用户信任 | [灵光 总览]({{< relref "/docs/lingguang/analysis" >}}) |

行业资料多把这看作个人智能体商业模式的核心矛盾：

- 潮涌AI 转述投资人 Khosla 的话：「做广告生意的巨头天然和用户隐私冲突」（[潮涌AI：全球 Top15]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}})）。
- Datawhale 综述称免费路线的本质是「用用户的信任换规模，再用规模和交易数据变现」，并称「信任是脆弱资产」（[Datawhale 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})）。
- 具体深刻把「强行塞入竞价广告、私利导流」列为拉低信任的因素，认为「对话流里又不能硬塞传统广告」（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）。
- MatrAIx 把「忠诚与信任」列为个人智能体的第一个方向：以用户利益为先，「即使公司推荐其他产品能赚更多钱」，并披露利益冲突（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）。
- 腾讯科技的对谈中，Mingke 认为「主权和隐私并不是完全相同的问题」：有人愿意用隐私换便宜和方便，真正的问题是靠订阅、广告或佣金盈利时用户无法决定 Agent 的最高目标（[腾讯科技：PA 这次能成吗]({{< relref "/docs/industry/sources/media/2026-10-26-tencent-tech-can-it-work" >}})）。

## 监管与地区

**欧洲是开放范围的分界线。**

| 产品 | 欧洲（EEA、英国、瑞士） | 资料 |
| --- | --- | --- |
| Gemini Spark | 任务不可用（另含尼日利亚），官方未说明原因 | [Gemini Spark：隐私]({{< relref "/docs/gemini-spark/analysis/privacy" >}}) |
| Grok Bot | X 上 @bot 不可用（另含澳大利亚、冰岛、列支敦士登、挪威） | [Grok Bot：隐私]({{< relref "/docs/grok-bot/analysis/privacy" >}}) |
| Claude Duet | 不可用；12-10 正式开放时仍除外，官方只说正在努力 | [四款成本与控制对照]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}})、[UseWhichTool 13 款对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}})、[Claude Duet：隐私]({{< relref "/docs/claude-duet/analysis/privacy" >}}) |
| Muse | 11-24 上线英国，12-07 进入欧盟（18 岁以上），12-10 挪威上线 | [Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}}) |
| Dots | 12-02 起 Plus、Pro、Business 开放，此前个人 Pro 不覆盖；邮件训练说明把 EEA 和英国的个人账号除外，dot 邮件的 AI 说明行在欧盟不能去掉 | [Dots：隐私]({{< relref "/docs/dots/analysis/privacy" >}}) |
| Instinct | 隐私政策设欧盟、英国章节，欧盟和英国消费者不受 100 美元责任上限和仲裁条款约束 | [Instinct：隐私]({{< relref "/docs/instinct/analysis/privacy" >}}) |
| Microsoft Autopilot | 初期只在美国；OpenAI 子处理是否符合 EU Data Boundary 由管理员确认 | [Microsoft Autopilot：隐私]({{< relref "/docs/microsoft-autopilot/analysis/privacy" >}}) |

据 DataDome 转述财报电话会，Zuckerberg 称英国和欧盟预计耗时更长，因为 Muse 处理的个人数据比聊天机器人更多（[Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}})）。Freistyle AI 认为读邮件、代表用户行动的智能体「正是欧盟关于 AI 透明度与数据保护的规则最常触及的对象」，并称六家厂商中有三家选择等待（[Freistyle AI：小企业六款对比]({{< relref "/docs/industry/sources/community/2026-11-05-ai-agents-compared-small-business" >}})）。Dots 开放欧洲时，公告和隐私中心都没有提到额外的合规措施，此后欧洲差异只出现在功能细节里（[Dots：隐私]({{< relref "/docs/dots/analysis/privacy" >}})）。Muse 进入欧盟前，据 MacRumors 转述，欧盟委员会称 Meta 已告知发布计划，Muse 目前不是《数字市场法》指定的核心平台服务；12-10 挪威上线后，挪威数据保护局对 Tek.no 称把大量信息交给智能体会以全新的方式挑战隐私，建议只给必需的访问权限、退出 AI 训练（[Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}})）。这是资料中第一个欧洲数据保护机构针对个人智能体的公开表态。12 月 9 日英国 CMA 就 Muse 在 WhatsApp 的突出入口立案调查，属竞争问题，不涉及数据条款（[WhatsApp 下线竞品智能体]({{< relref "/docs/industry/sources/media/2026-12-13-notebookcheck-whatsapp-rival-agents" >}})）。

**英国与美国的监管已针对 Muse。** 英国上线前，CMA 促成条款修改，ICO 与 Meta 达成自愿监测与报告安排，FCA 称 Meta 拒绝了联合沙盒测试；美国蒙大拿州总检察长 11-23 牵头多州调查，要求 Meta 提交数据用途、为他人建档、未成年人使用等材料（[Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}})）。Alpha Flow 的盘点也称英国 ICO 已对 Muse 提出数据保护要求，正文没有展开内容（[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})）。其他产品没有监管调查的记录。

**国内监管落在调用应用须经应用方同意。** 据具体深刻整理，豆包手机助手 9 月推出「默认允许、可声明退出」的规则，公示期满即有 155 款应用声明拒绝；工信部办公厅 11-06 公布 42 号文，规定「未经应用开发者通过电子签名声明同意，智能体不得强制调用调取应用」，作者认为这把终端智能体调用翻转为默认禁止、显式同意（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）。这条规则保护的是应用方的数据和入口，也间接约束了智能体能拿到的用户数据。国内产品的隐私资料都很少：Today 中国服务由国内主体单独运营，国内外账号、插件分开，11-27 为配合「生成式人工智能服务相关评估流程的最新要求」暂时下架；灵光只有官方的原则性说法（[Today：隐私]({{< relref "/docs/today/analysis/privacy" >}})、[灵光 总览]({{< relref "/docs/lingguang/analysis" >}})）。另据一篇个人博客的转述，2026 年 5 月国家网信办、发改委、工信部印发的《智能体规范应用与创新发展实施意见》要求厘清仅限用户本人决策、需用户授权决策、智能体自主决策三种边界，「确保用户对自主决策享有知情权和最终决策权」（[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})）；原文不在资料库中。

**国内开始给个人智能体办实名。** 2026-12-11 发布的国信个人智能体实名关联服务以国家网络身份认证公共服务（网证）为底座，用可验证数字凭证把个人法定身份与智能体匿名绑定，验证方只能核验关联状态、拿不到背后的真实身份；由国家信息中心牵头的任务组联合近四十家单位推进，个人办理免费（[国信智能体实名关联]({{< relref "/docs/industry/sources/media/2026-12-11-guoxin-agent-realname-service" >}})）。这是发布方的通稿，没有技术细节和审计说明。一篇个人博客的调研从另一侧解释了它的动机：「替个人办事的 AI」在平台体系里没有合法身份，A2A 签名名片能验证「你是谁」，验证不了现在在替谁办事、权限是谁给的（[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})）。

**所有权变更也是隐私问题。** Meta 收购 Manus 被国内审查叫停后，Manus 回归独立并删除了一段时间内为部分用户生成的数据；Rank Agents 的编辑因「谁能访问我的数据、在什么规则之下访问」说不清而撤回了对 Cue 的推荐（[Manus Cue：隐私]({{< relref "/docs/manus-cue/analysis/privacy" >}})）。潮涌AI 称这是《外商投资安全审查办法》实施以来「首例公开叫停的AI领域外资收购案」（[潮涌AI：全球 Top15]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}})）。Poke 被 Cognition 收购后，Rework 建议连接敏感账户前先读它的隐私政策，因为产品和政策会有变化（[Rework：九款个人智能体横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}})）。

## 制度与标准：从逐项同意到代理协商

12 月收进的资料里，隐私讨论开始从产品怎么设开关转向制度怎么承认智能体。以下几项都只经二手整理，原文不在资料库中：

| 名称 | 时间 | 要点 | 资料 |
| --- | --- | --- | --- |
| 全球隐私大会（GPA）《关于隐私保护型Agentic AI的决议》 | 2026-11，第 48 届会议，布鲁塞尔 | 组织对智能体处理个人数据（包括自主发起的处理）仍负全责；风险包括动态工具调用使数据流难以预测、工作记忆可能含个人数据；建议事前隐私影响评估、最小权限与假名化、每用户独立记忆、工具调用日志、人类审批点、告知对方正在与智能体交互 | [数据经济评论：PA 与 MyData]({{< relref "/docs/industry/sources/community/2026-12-13-personal-agent-mydata-sovereignty" >}}) |
| IEEE 7012-2025（MyTerms） | 文章称 2026-01 发布 | 个人为第一方、组织为第二方，双方的代理从标准化协议集合中提议、协商、签署数据使用条款，「以合同为基础（而非单纯同意）」；默认协议如「Service Only」限制超出服务必要范围的处理 | 同上 |
| 韩国金融委员会「AI时代MyData发展计划」 | 2026-08 | 引入 My AI Agent，在预先设定的目的、范围、方法与期限内代行利率下调、债务调整等权利；讨论用数字授权书验证委托权限，2027-01 起以监管沙盒试点智能体金融交易 | 同上 |
| NIST CAISI AI Agent Standards Initiative | 2026-02 | 把智能体当作独立工作负载来认证，而不是人类身份的延伸 | [Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}}) |
| 国信个人智能体实名关联服务 | 2026-12-11 | 网证为底座、可验证数字凭证，「实名关联而不披露」 | [国信智能体实名关联]({{< relref "/docs/industry/sources/media/2026-12-11-guoxin-agent-realname-service" >}}) |

企业一侧的对应做法是给智能体单独的身份。SFEIR 对比了两种模型：Microsoft Autopilot 在 Entra 目录里有自己的 Agent ID 和必须指定的担保人，Manus Cue 有自己的公开身份却没有指定负责人；作者建议企业先立规则，没有登记身份和具名担保人的智能体不得访问企业工具（[智能体身份两种模型]({{< relref "/docs/industry/sources/community/2026-12-11-sfeir-agent-identity-cue" >}})）。评测方也在引入隐私理论：MatrAIx 主张用 Nissenbaum 的情境完整性（Contextual Integrity）衡量智能体是否尊重隐私（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）；Meta 12-11 的研究评测 PSIVal 把信息保护算进任务是否达标，举例说替怀孕的用户取消午餐时不该说出她怀孕（[Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}})）。

数据经济评论把张力归纳为几组：目的限制、数据最小化、存储限制与上下文越丰富越有用之间的冲突；记忆与数据放在厂商云端时，用户得到访问权而不是可携带的主权（[数据经济评论：PA 与 MyData]({{< relref "/docs/industry/sources/community/2026-12-13-personal-agent-mydata-sovereignty" >}})）。

推断：GPA 决议列出的建议，跟踪的产品各自只做到一部分：Grok Bot、Microsoft Autopilot 有工具调用日志和管理员审计，Gemini Spark、Grok Bot、Dots 在电话里告知对方是 AI，每用户独立记忆在 Grok Bot 的 Team Bot 上有对应（Bot 学到的关于某人的内容留在此人自己的聊天里）。代理之间协商数据条款（MyTerms）和代行权利（韩国 My AI Agent）目前没有产品实现，跟踪产品的数据规则仍是厂商单方面的条款加用户的开关。

## 用户的态度与取舍

实测者对隐私的反应多是不安，但仍在使用：WIRED 作者授权 Gemini Spark 后写「隐私，再见」，The Verge 作者称它把数据当作需要挖掘的东西（[Gemini Spark：隐私]({{< relref "/docs/gemini-spark/analysis/privacy" >}})）；光锥智能的作者看到 Today 画像里有自己的姓名和住址，「忍不住吓一跳」，并对照称灵光取信息更克制（[光锥智能：灵光与 Today 实测]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}})）；The Verge 作者对 Claude Duet 能读到每封邮件感到不安（[Claude Duet：隐私]({{< relref "/docs/claude-duet/analysis/privacy" >}})）。12 月的个人实测把不安落到了具体处：台湾作者用 Meta 账号登录 Muse 后发现 FB、IG、Threads 已自动连上，46 项权限全改为拒绝挡得住读内容、挡不住它知道用户是谁；比利时作者用全新 burner 账号测试，48 小时内 Muse 推荐关注的账号里出现了他的真实账号，关联机制没有官方证实（[Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}})）。

中国新闻周刊引受访者吴双的说法，用户觉得便利值得付出个人信息就会买单，「前提是用户信任厂商捍卫个人信息安全的能力」，并转述 The Verge 称「保护用户隐私正在变成各家竞相叫卖的卖点」（[中国新闻周刊：巨头押注个人智能体]({{< relref "/docs/industry/sources/media/2026-11-08-china-newsweek-personal-agents" >}})）。鸿煊则把「隐私与信任是最大争议点」列在首位（[鸿煊：PA 到底新在哪]({{< relref "/docs/industry/sources/community/2026-11-06-hongxuan-what-is-new" >}})）。

评测者给出的做法高度一致：只给一个应用、先设只读（[Freistyle AI：小企业六款对比]({{< relref "/docs/industry/sources/community/2026-11-05-ai-agents-compared-small-business" >}})、[Chase Keating：八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})），从一项有边界的周期任务开始（[DataCamp：Dots 与 Muse 横评]({{< relref "/docs/industry/sources/media/2026-10-27-datacamp-dots-vs-muse" >}})），首次对话前关掉训练开关（[Instinct：隐私]({{< relref "/docs/instinct/analysis/privacy" >}})），客户个人信息、密码、合同不交给智能体（[Freistyle AI：小企业六款对比]({{< relref "/docs/industry/sources/community/2026-11-05-ai-agents-compared-small-business" >}})）。12 月的资料又加了几条：用试用专用账号或新建账号作试验场（[Claude Duet：隐私]({{< relref "/docs/claude-duet/analysis/privacy" >}})）；不交出常用的主邮箱，改用单独邮箱和一次性卡，权限默认「必须问我」（[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})）；先想清楚哪些账号不想绑在一起，已订阅哪家就先用哪家，免得把资料再交给另一家公司（[史旺基九款代理比較]({{< relref "/docs/industry/sources/community/2026-12-10-swanky-personal-agents-compared" >}})）；香港作者建议不授权公司或私人 Gmail，只把需要处理的邮件转寄到 @muse.ai 信箱（[Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}})）。Dots 的邮箱和 Muse 的 @muse.ai 信箱客观上提供了这种只转发需要的用法。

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
| 2026-12-04 | Grok Bot iPhone 应用接入 Apple Health | [Grok Bot：隐私]({{< relref "/docs/grok-bot/analysis/privacy" >}}) |
| 2026-12-07 | Muse 进入欧盟，欧盟稿重申不用私人消息训练 | [Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}}) |
| 2026-12-08 至 12-09 | Grok Bot 发布数据与隐私页；dot 邮箱上线，往来邮件视同 ChatGPT 对话；Dots 测试外呼，商家可退出；Grok Bot 不拨 Do Not Call 号码 | [Grok Bot：隐私]({{< relref "/docs/grok-bot/analysis/privacy" >}})、[Dots：隐私]({{< relref "/docs/dots/analysis/privacy" >}}) |
| 2026-12-10 | Claude Duet 结束研究预览，帮助页给出删除流程，Mac 应用写明截图、文件与通话规则；挪威数据保护局就 Muse 提醒用户 | [Claude Duet：隐私]({{< relref "/docs/claude-duet/analysis/privacy" >}})、[Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}}) |
| 2026-12-11 | Instinct 官网首次写隐私表述；国信个人智能体实名关联服务发布；Meta 发布 PSIVal 评测 | [Instinct：隐私]({{< relref "/docs/instinct/analysis/privacy" >}})、[国信智能体实名关联]({{< relref "/docs/industry/sources/media/2026-12-11-guoxin-agent-realname-service" >}})、[Muse：隐私]({{< relref "/docs/muse/analysis/privacy" >}}) |

推断：9–10 月各家主要靠宿主账户的现成设置应付隐私问题；11 月下旬起，监管（英国、美国多州、国内 42 号文）和事件报道推动了几项专门措施：Muse 的非用户承诺与 Confidential VM、Dots 隐私中心、Grok Bot 的电话训练规则、Instinct 的条款改写。改动集中在训练用途和厂商访问上，保存期限和他人信息仍少有进展。Grok Bot 的数据经纪商退订是资料中第一个以保护用户个人信息为目的的功能。12 月的变化主要是补文档：Grok Bot、Claude Duet 都把存放位置、删除流程写成了单独的官方页面，但写给管理员的多、写给个人用户的少；与此同时，邮箱、外呼、健康数据、Mac 截图这些新功能先上线，相应的保存与训练规则落在后面。

## 资料缺口

- 多数产品的隐私政策原文不在资料库：Muse（9-17 生效版及各地区版本）、Instinct、Manus、Today（国际版与中国区）、WorkBuddy、灵光、Gemini（History 说明）、Cursor（Grok Bot）；Poke 的隐私政策按收录规则不收。现有说法多来自第三方转述。
- 个人账户训练开关的默认值：Dots（只有 PCWorld 称默认开启）、Claude Duet（引导页说法只见于 CyberQ 记录）、Grok Bot（Grok Build 个人用户）都没有一手说明；Grok Bot 的 Apple Health 数据适用哪一套政策。
- 正常使用中对话、记忆、云端计算机数据的保存期限；删除后备份的处理。只有 Dots、Grok Bot 的企业文档较完整；Claude Duet 个人删除后可能保留的工件和文件是什么。
- 非用户（通话对象、邮件往来人、群聊成员）的知情、同意与删除途径；Muse 有官方表态，Dots 邮箱帮助页指向的「dot 如何处理他人的个人信息」条目未收，外呼被叫方的录音与训练用途没有说明，也没有第三方提出请求的实际结果。
- 欧洲排除的原因：Gemini Spark、Grok Bot、Claude Duet 都没有说明；Dots 开放欧洲后的 GDPR 法律依据与处理地点；Muse 欧盟版的数据处理与美英版有无差异，挪威以外的欧洲数据保护机构表态。
- 国内产品在《个人信息保护法》与 42 号文下的具体做法；Today 下架所涉评估的内容；2026-05 三部门实施意见原文；国信实名关联服务的技术说明与接入的智能体。
- GPA 决议、IEEE 7012-2025、韩国 FSC 计划的原文，以及爱尔兰数据保护委员会 12 月表态的出处（目前只经数据经济评论整理）。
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
| [数据经济评论：PA 与 MyData]({{< relref "/docs/industry/sources/community/2026-12-13-personal-agent-mydata-sovereignty" >}})、[国信智能体实名关联]({{< relref "/docs/industry/sources/media/2026-12-11-guoxin-agent-realname-service" >}})、[智能体身份两种模型]({{< relref "/docs/industry/sources/community/2026-12-11-sfeir-agent-identity-cue" >}}) | GPA 决议、MyTerms、韩国 My AI Agent、爱尔兰 DPC；国内实名关联；智能体身份与担保人（2026-12-14 增量） |
| [个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}}) | 越权披露的同题案例、情境完整性、忠诚与信任（2026-12-14 增量） |
| [综述：个人 LLM 智能体]({{< relref "/docs/industry/sources/community/2024-01-10-personal-llm-agents-survey" >}}) | 隐私技术路线与专家调研（2026-12-14 增量） |
| [Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})、[史旺基九款代理比較]({{< relref "/docs/industry/sources/community/2026-12-10-swanky-personal-agents-compared" >}})、[三产品技术比较]({{< relref "/docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison" >}})、[Muse 等三款 AI 秘书实测]({{< relref "/docs/industry/sources/media/2026-12-10-muse-pickle-dots-korea-test" >}}) | 实施意见、CAISI、智能体身份缺口、使用建议；敏感字段的输入方式（2026-12-14 增量） |
| [Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})、[WhatsApp 下线竞品智能体]({{< relref "/docs/industry/sources/media/2026-12-13-notebookcheck-whatsapp-rival-agents" >}}) | ICO 对 Muse 的要求、CMA 竞争调查（2026-12-14 增量） |
