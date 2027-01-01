---
title: "Claude Duet：隐私"
linkTitle: "隐私"
weight: 90
analyzedAt: 2027-01-01
sourcesUntil: 2027-01-01
description: >
  Claude Duet 的对话与记忆保留到用户删除或重置，12-10 起帮助页给出个人与 Team 组织的删除流程；Team 所有者可以读 Duet 的笔记，Duet 聊天尚不在 Compliance API 中。是否用于训练，官方 Duet 资料仍未单独说明，只有引导页一句话说适用 Claude 的模型训练设置。2027-01-01 Anthropic 公布，曾误把聊天标题等发给反欺诈供应商 Sift，Duet 网页版与 Claude Desktop 在列。
---

## 概要

- 2027-01-01 官方首次确认 Duet 的数据外发失误：2026 年 9 月至 12 月，网页版与 Claude Desktop 中 Duet 的聊天标题被误发给反欺诈供应商 Sift。官方称完整对话没有共享，但标题可能逐字引用提示词；问题覆盖多款 Claude 产品，不是 Duet 独有（[帮助：标题误发 Sift]({{< relref "/docs/claude-duet/sources/official/2027-01-01-help-chat-titles-sift" >}})）。
- 训练：截至 2026-12-13，官方 Duet 文章、帮助页和产品页都没有单独谈训练。据 CyberQ 记录的引导页，Duet 学习用户的工作偏好时「適用您的 Claude 模型訓練設定」（[CyberQ 台湾注入实测]({{< relref "/docs/claude-duet/sources/media/2026-12-11-cyberq-taiwan-prompt-injection-test" >}})）；第三方对照表的写法是「取决于你的 Claude 设置」或「页面未说明」（[Offhand：五款并排]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}})、[Freistyle AI：小企业六款对比]({{< relref "/docs/industry/sources/community/2026-11-05-ai-agents-compared-small-business" >}})）。
- 保存与删除：官方称对话历史和记忆保留到用户删除或重置，删除账号抹除 Duet 存储的一切（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）。12-10 版帮助页补上了个人和 Team 组织的删除流程：个人删除不动其他连接器和账号记忆，「有些工件和文件可能被保留」；组织删除在七天后开始、不可撤销，Duet 须保持关闭 30 天（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。
- Team 上的对话对组织不私密：引导页写明所有者可以读 Claude 的笔记，也可能看到其他 Duet 数据（[Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}})、[Duet联动Claude Code实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-developersio-duet-claude-code" >}})）。所有者还决定 Duet 能否处理每个成员自己的聊天、项目、Claude Code 会话和 Cowork 任务（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。
- 12-10 推出的 Mac 应用把本机数据带进了对话：computer use 工作时即使 Mac 锁定也会截图并随对话保存，文件在 Anthropic 服务器上处理；Duet 聊天（含截图和文件文本）尚不在 Compliance API 中（[帮助：Mac 版安装使用]({{< relref "/docs/claude-duet/sources/official/2026-12-10-help-install-use-mac" >}})）。
- 他人的信息由独立于主模型的安全分类器在消息发出前检查（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）；通话中旁人的话也可能被保存，官方建议先告知对方（[帮助：Mac 版安装使用]({{< relref "/docs/claude-duet/sources/official/2026-12-10-help-install-use-mac" >}})）。用户侧的普遍建议是只连接必要的账号（[Duet 三周长测]({{< relref "/docs/claude-duet/sources/community/2026-11-15-claude-duet-three-week-test" >}})）。

## 2027-01-01 披露：聊天标题误发给 Sift

Anthropic 在帮助中心称，近期发现无意中把聊天、项目和 artifact 的标题发给了用于检测假账号和欺诈的供应商 Sift，「我们本不该发送」（[帮助：标题误发 Sift]({{< relref "/docs/claude-duet/sources/official/2027-01-01-help-chat-titles-sift" >}})）。与 Duet 有关的内容：

| 项目 | 官方说法 |
| --- | --- |
| Duet 受影响的范围 | 「网页版与 Claude Desktop 中的 Claude Duet：2026 年 9 月至 12 月」；没有把 Duet 手机应用列入标题一项 |
| 同时受影响的其他入口 | Claude 网页版与 Desktop（所有套餐，2024 年 6 月起）、网页版和 Desktop 上的 Claude Code |
| 共享了什么 | 标题，多为 Claude 自动生成的摘要，「也可能逐字引用提示词」；带预填提示词的页面地址；少数情况下的移动端位置（Claude 移动应用，2025 年 9 月至 2026 年 7 月发布的版本） |
| 没有共享什么 | 完整对话；Claude API 和几家云平台、终端里的 Claude Code、政府版的标题 |
| 处置 | 正在修复，Sift 配合删除；Sift 保证不用标题训练模型；正在审计与所有其他供应商共享的数据 |
| 用户要做的 | 刷新网页标签页、重启 Claude Desktop，手机应用升到 1.260709 或更高 |

公告没有给出受影响的人数、发现时间，也没有说明是否逐一通知用户。起始时间写 9 月，早于 Duet 10-21 的公开发布，官方没有解释。

推断：Duet 的标题比普通聊天的标题更容易带出敏感内容，因为它的任务来自邮件、日历和工作文件，任务名常直接写明对象和事项；但公告没有说 Duet 的任务标题是否算在聊天标题内。这件事也说明，Duet 的隐私边界取决于整个 Claude 账号所用的供应链，Duet 自己的分类器和凭证隔离管不到这一层。

## 训练：Duet 资料仍未单独说明

已收的官方 Duet 资料（发布文、安全文章、入门帮助、产品页、Mac 帮助、12-10 发布文）都没有训练数据的条款（[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})、[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})、[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})、[产品页]({{< relref "/docs/claude-duet/sources/official/2026-11-05-product-page" >}})、[帮助：Mac 版安装使用]({{< relref "/docs/claude-duet/sources/official/2026-12-10-help-install-use-mac" >}})、[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})）。唯一出自产品界面的说法来自引导流程第三页：据 CyberQ 在台湾开放首日的记录，这一页写 Duet 会读取对话、项目和编码会话，学习工作偏好时「適用您的 Claude 模型訓練設定」（[CyberQ 台湾注入实测]({{< relref "/docs/claude-duet/sources/media/2026-12-11-cyberq-taiwan-prompt-injection-test" >}})）。ComputingForGeeks 与 DevelopersIO 记录同一页时只提到读取范围和所有者可见，没有提训练（[Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}})、[Duet联动Claude Code实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-developersio-duet-claude-code" >}})）。

第三方的写法：

| 资料 | 对 Duet 训练政策的写法 |
| --- | --- |
| [LaoZhang：入门成本对比]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}}) | 「遵循你 Claude 账户的训练设置；Anthropic 的消费者政策排除原始连接器内容」 |
| [Freistyle AI：小企业六款对比]({{< relref "/docs/industry/sources/community/2026-11-05-ai-agents-compared-small-business" >}}) | 「Duet 页面未说明」，面向消费者的 Claude 套餐让用户选择聊天是否用于训练 |
| [Offhand：五款并排]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}}) | 「取决于你的 Claude 设置」（据厂商页面，核对于 11-28） |
| [13 款助手对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}}) | 「该页面未涉及训练」 |
| [Duet 与 Claude Code]({{< relref "/docs/claude-duet/sources/community/2026-12-10-duet-and-claude-code" >}}) | 作者没有找到 Duet 专属的训练说明，假设 Pro、Max、Ultra 适用消费者条款，Team 适用商业条款 |

推断：引导页的说法与第三方的整理一致，Duet 沿用用户 Claude 账号的训练设置，没有单独的开关；Team 是否因商业条款而默认不用于训练，只是 vanja.io 作者的假设，资料中没有官方确认。

## 保存与删除

**保留规则。** 安全文章称 Duet 保留对话历史和记忆，以便在任务之间携带上下文，直到用户删除历史或重置它；删除账号会抹除 Duet 存储的一切（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）。12-10 发布文重申可以删除历史记录、重置它记住的内容，并称学习写作风格之前会先询问（[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})）。断开应用后已了解的内容保留到重置记忆，Duet 还使用 Claude 账号的记忆，详见[记忆与上下文]({{< relref "/docs/claude-duet/analysis/memory" >}})。

**个人删除（12-10 版帮助页）。** 路径为网页「设置 > 账号 > 关闭 Claude Duet」、手机「设置 > 关闭 Claude Duet」、Mac「设置 > 隐私与数据」，选择「删除数据」；在多个组织中使用时须逐个组织操作。删除后 Duet 的计划任务停止，但项目中的计划任务继续运行，「1Password、Link 和 Shop Pay 被断开」；其他连接器和保存到 Claude 账号的记忆不会被删除，「有些工件和文件可能被保留」。只想停下后台工作可以选「暂停所有计划任务」，这会保留数据（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。ComputingForGeeks 实测确认「删除数据」清的是 Duet 自己的数据，「你的 Claude 账号保留」（[Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}})）。

**删不到的地方。** DevelopersIO 实测给 Claude Code 会话发消息时，确认卡注明 Duet 聊天的上下文有时会与会话共享，删除 Duet 聊天也不会从会话中删除（[Duet联动Claude Code实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-developersio-duet-claude-code" >}})）。Mac 帮助写明，卸载应用后「你的聊天会留在你的 Claude 账号中」；文件夹被移除后，Duet 已找到的内容仍留在对话中（[帮助：Mac 版安装使用]({{< relref "/docs/claude-duet/sources/official/2026-12-10-help-install-use-mac" >}})）。

**Team 组织删除。** 所有者可以删除组织的 Duet 数据，但有些受监管的组织没有这个选项。步骤是先为组织关闭 Duet，再在「组织设置 > 数据与隐私」中删除；「删除在七天后开始且无法撤销」，Duet 须保持关闭 30 天，取消须在邮件所列日期前联系支持（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。

保存多久、存在哪个区域，官方资料没有写。

## Team：所有者能看到什么

引导流程第三页「Claude Duet 如何使用你的数据」写明：「所有者可以读取 Claude 的笔记，也可能看到你的其他 Claude Duet 数据。」ComputingForGeeks 据此指出，Team 成员与 Duet 的对话串对运营组织的人并不私密，建议所有者在成员连接个人收件箱之前告知这一点（[Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}})）。DevelopersIO 记录的同一页措辞相同（[Duet联动Claude Code实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-developersio-duet-claude-code" >}})）。

所有者还可以选择 Duet 是否能处理每个用户自己的聊天、项目、Claude Code 会话和 Cowork 任务；Duet 于 12-17 为 Team 自动开启，但关闭了网络出口或开启了受信任设备的组织不会自动开启（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。对成员自己而言，引导页的项目访问开关默认开启，CyberQ 建议 Claude 项目里有客户资料的人在这一页改成「選擇特定專案」（[CyberQ 台湾注入实测]({{< relref "/docs/claude-duet/sources/media/2026-12-11-cyberq-taiwan-prompt-injection-test" >}})）。Team 开启与管理开关的完整规则见[开放与价格]({{< relref "/docs/claude-duet/analysis/access-pricing" >}})。

## Mac 应用：截图、文件与通话

12-10 的 Mac 帮助页给出了 Duet 在本机采集数据的几条规则（[帮助：Mac 版安装使用]({{< relref "/docs/claude-duet/sources/official/2026-12-10-help-install-use-mac" >}})）：

- **截图**：应用与文件夹访问（beta，默认关闭）开启后，Claude 工作时会截图，「即使你的 Mac 已锁定」，并把截图与对话一起保存；拥有完全控制时可以看见整个屏幕。
- **文件**：Claude 可读取用户在设置中添加的文件夹，「Claude 使用的文件在 Anthropic 的服务器上处理」，找到的内容在移除文件夹后仍留在对话中；不能添加系统文件夹或源代码文件夹。
- **通话**：通话中说的话，包括附近的人说的话，可能保存在聊天中。
- **组织限制**：采用 HIPAA-ready 配置、对 Claude Code 启用零数据保留、使用客户管理的加密密钥、设置自定义数据保留期限，或采用 FERPA、K-12 设置的组织，无法使用 computer use 和文件夹。
- 用户须年满 18 岁，macOS 可能先要求共享年龄范围。

Mac 应用的运行方式见[运行环境]({{< relref "/docs/claude-duet/analysis/runtime" >}})。

推断：受零数据保留或自定义保留期约束的组织被排除在 computer use 和文件夹之外，说明截图与文件内容随对话保存的方式与这些保留承诺不兼容；资料没有给出原因。

## 合规：Duet 聊天不在 Compliance API 中

Mac 帮助页写明：「Claude Duet 的聊天，包括截图和文件中的文本，目前还不在 Compliance API 中。」并提醒不要依赖 Cowork 监控来获得这些聊天的记录；为组织关闭 Cowork 或自动模式不会影响 Duet（[帮助：Mac 版安装使用]({{< relref "/docs/claude-duet/sources/official/2026-12-10-help-install-use-mac" >}})）。vanja.io 的作者把这一条与训练声明一起列在「Anthropic 没有说的」一节（[Duet 与 Claude Code]({{< relref "/docs/claude-duet/sources/community/2026-12-10-duet-and-claude-code" >}})）。

推断：Team 所有者能读 Duet 的笔记，组织却拿不到可供合规审计的聊天记录，可见性与可审计性在 12-10 时并不配套。

## 他人的信息

安全文章的三条原则之一是：用户的信息，以及他人在已连接应用中分享的内容，以审慎方式处理，由一个独立于主模型的新分类器在消息发出前检查。文中举例说，给团队发的每周回顾应只含团队成员已有权访问的内容，「永远不包含私人细节」，如绩效评估对话；健康、财务等信息须经用户明确批准才分享，但「你自己的请求即算同意」（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）。分类器的分级与漏检见[安全]({{< relref "/docs/claude-duet/analysis/security" >}})。

产品之外的提醒：Mac 帮助页说通话中旁人的话可能被保存，「所以开始前先告诉他们」（[帮助：Mac 版安装使用]({{< relref "/docs/claude-duet/sources/official/2026-12-10-help-install-use-mac" >}})）；note.com 的作者提醒，语音交互可能让周围的人听到客户信息，涉及客户姓名的内容应在无人处说或改用文字（[note.com：语音实务 14/17]({{< relref "/docs/claude-duet/sources/community/2026-12-01-duet-voice-office-test-14-17" >}})）。有评测者报告 Duet 只保存通话中用户一侧的内容，无法回看完整通话记录（[Duet 短臂私人助理]({{< relref "/docs/claude-duet/sources/community/2026-11-08-duet-review-short-arms" >}})，11-08 的研究预览期实测）。

付款信息方面，Shop Pay 帮助页称 Duet 只能看到已保存付款方式的后四位数字和账单地址，无法访问完整卡号或银行账号（[帮助：Shop Pay 付款]({{< relref "/docs/claude-duet/sources/official/2026-11-04-help-shop-pay-with-claude-duet" >}})）。

## 用户的顾虑与做法

- **连接范围**：Duet 使用整个 Claude 账号的应用连接，AIMultiple 没找到把它限定到一个邮箱的设置（[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})）。CyberQ 提醒，连接邮箱的那一刻 Duet 就读完近期往来并给出摘要（[CyberQ 台湾注入实测]({{< relref "/docs/claude-duet/sources/media/2026-12-11-cyberq-taiwan-prompt-injection-test" >}})）。
- **不安**：The Verge 的评测者称，知道 Duet 能读每封邮件、每份草稿、每条 Slack，「还是挺怪的」，尽管这是她自己选择分享的（[The Verge 一周实测]({{< relref "/docs/claude-duet/sources/media/2026-11-13-theverge-claude-duet-hands-on" >}})）。
- **最小权限**：三周长测的作者认为 Duet 的价值来自接触其工具和文档，这就是隐私代价，建议只连接完成委派工作所需的账号、移除不用的连接器（[Duet 三周长测]({{< relref "/docs/claude-duet/sources/community/2026-11-15-claude-duet-three-week-test" >}})）。
- **工作账号**：日文实测者提醒用公司账号连接前先确认公司的 AI 使用规则（[入门提示词 32 条提案]({{< relref "/docs/claude-duet/sources/community/2026-12-02-libecity-duet-32-proposals" >}})）。
- **不交出邮箱**：Producing Paradise 的作者没有给 Duet 邮箱和日历权限，只用 Claude 聊天和 Notion 任务板完成审计，说明不连邮箱也能用（[Duet 审计聊天实测]({{< relref "/docs/claude-duet/sources/community/2026-12-30-producing-paradise-duet-audit" >}})）。
- **没告诉过也知道**：LabHounds 的作者没向 Duet 提过自己的网站，它却据此建议任务；作者推测来自历史对话或账号记忆，没有核实，并提醒在 Claude 对话里存放客户或私密材料的人「假定 Duet 能用得到它们」（[LabHounds 成本实测]({{< relref "/docs/claude-duet/sources/community/2026-12-15-labhounds-cost-review" >}})）。
- **断开不等于忘记**：CyberCloud 提醒，取消授权还要在对方服务的设置里移除 Claude，并在 Duet 的浏览器里退出各站点（[CyberCloud 审批清单核查]({{< relref "/docs/industry/sources/community/2026-12-27-cybercloud-personal-agents-access" >}})，转述官方）。
- **试用账号**：有作者建议用试用专用账户和假资料测试（[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})）；Bloomberg 的作者建议不愿连接个人账户的人新建账号作试验场（[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})）。
- 有用户出于对 Meta 的顾虑没有把私人信箱接给 Muse，却已接给 Duet（[四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}})）。这是单个用户的选择，不代表普遍判断。

## 12 月中旬的实测补充

- 台湾的实测者在 Mac 版设置的「隱私權與資料」里看到两个删除按钮：「刪除 Claude Duet 資料」只删 Duet 的对话与记忆、保留 Claude 账户；「刪除帳戶」删除整个账户。作者建议先想好要连哪些账号，或先在 Claude 的连接器设置里断开不想让它看的（[Moksa：Duet 台湾实测]({{< relref "/docs/claude-duet/sources/community/2026-12-13-moksa-duet-taiwan-test" >}})）。

## 资料缺口

- 官方 Duet 专属的训练说明：引导页上适用 Claude 模型训练设置的说法只见于 CyberQ 的记录，帮助页和安全文章都没写；Team 是否默认不用于训练没有官方说法。
- Sift 事件：受影响人数、是否逐一通知、Duet 任务标题是否在内、供应商审计的结果。
- 保存登录设为始终允许后，Anthropic 所持密钥的保管、访问与保存期限（见[安全]({{< relref "/docs/claude-duet/analysis/security" >}})）。
- 保存期限与数据区域：对话、记忆、截图、云端浏览器 Cookie 各保存多久、存在哪里。
- 个人删除后可能被保留的工件和文件具体是什么、保留多久。
- Team 所有者能看到的其他 Duet 数据的范围，Team 管理 FAQ 原文未收录。
- Compliance API 何时纳入 Duet 聊天；Enterprise 私有 beta 的数据条款。
- EEA、英国、瑞士暂不开放是否与隐私监管有关，官方只说正在努力把 Duet 带到这些地区。
- 哪些受监管的组织不能删除组织数据的条件。

## 主要资料

- 官方：[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})（个人与组织删除、暂停、所有者的访问开关）、[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})（保留规则、他人信息、分类器）、[帮助：Mac 版安装使用]({{< relref "/docs/claude-duet/sources/official/2026-12-10-help-install-use-mac" >}})（截图、文件、通话、Compliance API、组织限制）、[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})（删除与重置、学习写作风格前先问）、[帮助：Shop Pay 付款]({{< relref "/docs/claude-duet/sources/official/2026-11-04-help-shop-pay-with-claude-duet" >}})（付款信息可见范围）、[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})、[产品页]({{< relref "/docs/claude-duet/sources/official/2026-11-05-product-page" >}})（未涉及训练）
- 媒体：[CyberQ 台湾注入实测]({{< relref "/docs/claude-duet/sources/media/2026-12-11-cyberq-taiwan-prompt-injection-test" >}})（引导页的训练与项目访问说明）、[The Verge 一周实测]({{< relref "/docs/claude-duet/sources/media/2026-11-13-theverge-claude-duet-hands-on" >}})（读邮件的不安）、[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})（试验账号建议）
- 社区：[Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}})（所有者可读笔记、删除实测）、[Duet联动Claude Code实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-developersio-duet-claude-code" >}})（引导页、删除不到的会话上下文）、[Duet 与 Claude Code]({{< relref "/docs/claude-duet/sources/community/2026-12-10-duet-and-claude-code" >}})（训练条款的假设、Compliance API）、[LaoZhang：入门成本对比]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}})、[Freistyle AI：小企业六款对比]({{< relref "/docs/industry/sources/community/2026-11-05-ai-agents-compared-small-business" >}})、[Offhand：五款并排]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}})、[13 款助手对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}})（第三方对训练政策的整理）、[note.com：语音实务 14/17]({{< relref "/docs/claude-duet/sources/community/2026-12-01-duet-voice-office-test-14-17" >}})、[Duet 短臂私人助理]({{< relref "/docs/claude-duet/sources/community/2026-11-08-duet-review-short-arms" >}})（通话与他人信息）、[Duet 三周长测]({{< relref "/docs/claude-duet/sources/community/2026-11-15-claude-duet-three-week-test" >}})、[入门提示词 32 条提案]({{< relref "/docs/claude-duet/sources/community/2026-12-02-libecity-duet-32-proposals" >}})、[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})、[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})、[四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}})（用户的顾虑与做法）、[Moksa：Duet 台湾实测]({{< relref "/docs/claude-duet/sources/community/2026-12-13-moksa-duet-taiwan-test" >}})（Mac 版删除选项）
- 2027-01-01 补充：官方 [帮助：标题误发 Sift]({{< relref "/docs/claude-duet/sources/official/2027-01-01-help-chat-titles-sift" >}})（标题误发）、[保存登录 beta]({{< relref "/docs/claude-duet/sources/official/2026-12-18-saved-logins-browser-tasks" >}})；社区 [Duet 审计聊天实测]({{< relref "/docs/claude-duet/sources/community/2026-12-30-producing-paradise-duet-audit" >}})、[LabHounds 成本实测]({{< relref "/docs/claude-duet/sources/community/2026-12-15-labhounds-cost-review" >}})、[CyberCloud 审批清单核查]({{< relref "/docs/industry/sources/community/2026-12-27-cybercloud-personal-agents-access" >}})（用户的顾虑与做法）。
