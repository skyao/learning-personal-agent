---
title: "欧洲的 ChatGPT dots：1 月 14 日计费、管理员盲区与欧盟驻留限制"
linkTitle: "Ai Klaar dots 欧洲核查"
date: 2026-12-31
originalTitle: "ChatGPT dots in Europe: 14 January billing, admin blind spots and EU residency limits"
sourceUrl: "https://aiklaar.be/en/blog/chatgpt-dots-europe"
author: "Taki Tsaklanos"
publisher: "Ai Klaar"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-31
tags: [开放与价格, 隐私, 安全]
products: [dots]
---

{{< source-info >}}

**收录说明**：直接下载全文。作者为比利时 AI 咨询机构 Ai Klaar 联合创始人；去掉作者头像与信息栏、文末相关文章与咨询推广。文中「12 月 14 日完成全球放量」为作者说法，官方发布说明与 What's new 无对应条目。已翻译。

**内容摘要**：作者称 OpenAI 于 12 月 14 日完成 dots 在 Plus、Pro、Business Standard/Premium 及符合条件的 Enterprise、Edu、Healthcare 的全球放量，含欧洲经济区、英国与瑞士。Enterprise 工作区 dots 默认开启、免费至 2027 年 1 月 13 日、1 月 14 日起对所有已启用 dot 计费，但官方无公开企业价目表、需问客户经理。Plus 每日 dot 工作上限暂时上调、具体数字未公布，Work 与 Codex 委派计入各自限额。作者对照 12 月 31 日时点的四篇官方帮助页，列出管理员开关（云浏览器、云网络、云计算机、密码管理器）、Agent Security 审批策略要求与欧盟数据驻留限制等未明事项。

**保留理由**：计费切换前把官方文档的管理员控制与未公开项对齐成表的独立分析，已收资料未覆盖欧洲口径。

---

## 欧洲的 ChatGPT dots：1 月 14 日计费、管理员盲区与欧盟驻留限制

2026 年 12 月 14 日，OpenAI 完成了 ChatGPT dots 在 Plus、Pro、Business Standard、Business Premium 以及符合条件的 Enterprise、Edu 和 Healthcare 工作区的全球放量，包括欧洲经济区（EEA）、英国和瑞士。与普通聊天不同，dot 持续运行在自己的云计算机（cloud computer）上，带有浏览器，连接共享的 ChatGPT 插件（plugin），并在提示词之间异步工作。

对于欧洲的 IT 负责人和工作区所有者来说，眼前需要处理的运营触发点是 2027 年 1 月 14 日。在 ChatGPT Enterprise 工作区中，dots 默认开启，免费至 2027 年 1 月 13 日，自 2027 年 1 月 14 日起对每个已启用的 dot 计费。把 OpenAI 于 2026 年 12 月 31 日更新的四篇帮助页并排阅读，会发现若干管理员盲区、驻留限制的注意事项以及未公开的细节，每个欧洲团队都应该在该切换生效前弄清它们。

![欧洲工作区管理员导图：ChatGPT dots 的 2027 年 1 月 14 日计费切换、权限控制、驻留限制注意事项与离职盲区](images/img-01-832e48.webp)

欧洲工作区管理员导图：ChatGPT dots 的 2027 年 1 月 14 日计费切换、权限控制、驻留限制注意事项与离职盲区

## 2027 年 1 月 14 日截止期限，以及欧洲经济区、英国和瑞士实际已上线的功能

ChatGPT dots 于 2026 年 9 月在 GPT-6 Astra 上推出，2026 年 11 月 3 日新增 GPT-6.1 Terra，并于 12 月扩展到 Plus 和欧洲地区。每位符合条件的成员可以通过桌面网页上的 chatgpt.com/dots、ChatGPT 桌面应用（包括 Windows）或最新的 iOS 和 Android 应用创建一个个人 dot。不支持移动网页浏览器。如果你正在比较 OpenAI 的智能体发布与欧洲竞争产品的发布，请看我们对 [欧洲的 Meta Muse](https://aiklaar.be/en/blog/meta-muse) 和 [欧洲的 OpenAI Skydive](https://aiklaar.be/en/blog/openai-skydive-europe) 的技术评测，或阅读我们的[什么是 AI 智能体](https://aiklaar.be/en/blog/what-are-ai-agents)入门文章。

| 套餐档位（欧洲经济区、英国和瑞士） | 上线状态（2026 年 12 月 31 日） | OpenAI 文档中的计费与用量规则 | 截至 2026 年 12 月 31 日未公开的空白 |
| --- | --- | --- | --- |
| Plus 和 Pro（18 岁及以上） | 已上线（Plus 推出情况可能仍因账户而异） | 包含在内；Plus 每日 dot 工作量上限已临时上调，之后可能下调；委派给 Work 和 Codex 的任务计入这些上限 | 未公布 Plus 或 Pro 的每日任务或 token 上限 |
| Business Standard 和 Premium | 已上线，取决于工作区资格 | 每个席位一个个人 dot，在工作区用量限制内 | 未公布每席位每日配额；没有 Enterprise 驻留控制 |
| Enterprise、Edu 和 Healthcare | 在符合条件的工作区中默认启用（阿联酋驻留的工作区除外） | 免费至 2027 年 1 月 13 日；自 2027 年 1 月 14 日起，对所有已启用的 dots 开始按固定费率计费；Work 和 Codex 单独计费 | 没有公开的 Enterprise 固定费率价目表（OpenAI 让买家联系客户代表） |
| 手机短信（iMessage / RCS） | 欧洲不可用 | 美国、加拿大和墨西哥的 Pro 测试版，通过 Linq 提供（非端到端加密）；Plus、Business 或 Enterprise 不可用 | 未公布欧洲发布日期 |

关于电子邮件和渠道的两项运营细节也按套餐档位有所不同。在 Plus（逐步推出）、Pro 和 Business 上，拥有自己电子邮件地址的 dot 可以发起新线程，并直接读取外部客户的回复。在 Enterprise 上，只有 dot 所有者自己的邮件能到达 dot，这意味着外部回复必须手动转发。

## 管理员盲区：权限、主动研究与离职陷阱

OpenAI 的工作区管理指南（20001554）为 Enterprise、Edu 和 Healthcare 管理员提供了**工作区设置**（Workspace settings）、**权限与角色**（Permissions & roles）和**工作区能力**（Workspace capabilities）下的细粒度开关，以及四个独立的云计算机开关（**云浏览器使用**（Cloud browser use）、**云网络访问**（Cloud network access）、**云计算机使用**（Cloud computer use）和**使用密码管理器**（Use password manager））。Dots 还要求 **Admin Console** 下 **Agent Security** 中 **Global** 和 **Requirements** 的兼容的 Agent Security 设置，其中**允许的审批策略**（Allowed approval policies）必须包含 on-request，**允许的审批审核者**（Allowed approval reviewers）必须包含 auto-review。

即使配置了这些开关，六个有据可查的管理员盲区仍会让欧洲治理团队措手不及：

- 主动研究（proactive research）没有管理员关闭开关。OpenAI 确认没有单独的工作区控制可以禁用主动后台研究。虽然研究工具是只读的，不能直接发送消息或更改插件内容，但运行中的 dot 仍会扫描被允许的应用并保存私人笔记。
- Enterprise 模型控制不适用于 dots。工作区默认模型设置和模型限制不约束 dot 使用哪些前沿模型。
- 本地计算机访问和自定义规则在 Enterprise 上默认关闭，而且禁用自定义规则并不会强制每个操作都请求审批；OpenAI 的默认操作规则仍会运行。
- 管理员暂停会停止计费，但不会停止委派的任务。暂停个人 dot 会阻止用户恢复它并停止 Enterprise 的 dot 计费，但另行启动的 ChatGPT Work、Codex 或独立排定的任务仍可继续运行。
- 撤销员工配置不会删除其 dot。移除成员会撤销访问权限，但他们的 dot 会保留，直到工作区所有者将其删除（若删除受阻则联系支持）。
- 管理员无法查看个人的活动（Activity）或已排期（Scheduled）标签页。当员工离职或休假时，OpenAI 明确说明管理员不会获得这些个人视图的访问权限，支持团队也无法操作工作区的 dots，或独立确认所有委派任务都已停止。

## 欧洲数据驻留、记忆锁定与 1Password Business 的特别限制

来自 OpenAI 驻留指南（9903489）、隐私常见问题（20001529）和入门指南（20001530）的三条技术规则，值得数据保护官（DPO）和安全架构师直接审阅。

第一，欧洲驻留有明确边界。符合条件的企业工作区中新创建的个人 dot 支持长期数据在所有数据驻留区域内的数据驻留（data residency），并支持在欧洲（欧洲经济区和瑞士）和美国进行推理驻留（inference residency）。然而，OpenAI 明确表示，存储和推理驻留并不要求所有云计算机活动、外部集成或其他处理都留在区域内。数据驻留工作区中的预发布（Pre-GA）dots 会在正式可用后 30 天内迁移，而不是一夜之间完成；Enterprise 密钥管理（EKM）适用于新 dots 中的长期数据。

第二，dot 记忆造成 GDPR 删除方面的特殊问题。插件权限在 ChatGPT、ChatGPT Work、Codex 和 dots 之间共享，dots 会从已连接的应用构建持久上下文。OpenAI 确认，用户目前无法查看、编辑或删除单个 dot 的记忆。断开插件会停止以后的读取，但不会擦除先前的上下文；即使删除整个 dot，单独存储的文件、Codex 线程、Work 聊天以及共享的 ChatGPT Memories 仍会保留。好的一面是，Business、Enterprise 和 Edu 工作区默认不用于模型训练；在欧洲经济区和英国的个人套餐上，OpenAI 表示目前不会使用 dot 从已连接应用检索的内容来训练模型（不过仍适用有限的人工安全审查）。当 dot 在欧洲经济区或英国处理第三方个人数据时，OpenAI 直接指向其控制者政策（Controller Policy，20001728）。

第三，1Password 集成对欧洲公司有一个意想不到的限制。OpenAI 的设置指南说明，即使在 ChatGPT Business 工作区内，使用 1Password 登录也需要一个托管在 1password.com 上的个人或家庭账户，并且凭据保存在 Personal 或 Private 保险库（vault）中。以 1password.eu 或受管的 Business 保险库为标准配置的欧洲组织无法依赖该内置流程。

## 对六篇英文指南的审计：哪些运营规则被遗漏

2026 年 12 月 31 日，我们完整审阅了六篇关于 ChatGPT dots 的独立英文指南的人工样本：usecarly.com、hellogrowth.ai、toolcolumn.com、aiholics.com、dots101.com 和 i10x.ai。由于这是对当时活跃的英文报道所做的人工抽样，而非穷尽式网络抓取，这些计数只反映这六篇出版物。

![截至 2026 年 12 月 31 日六篇英文 ChatGPT dots 指南的覆盖矩阵，显示在 1 月 14 日计费、不可编辑的记忆、主动研究控制和欧盟驻留限制注意事项方面的缺口](images/img-02-e7d2a0.webp)

截至 2026 年 12 月 31 日六篇英文 ChatGPT dots 指南的覆盖矩阵，显示在 1 月 14 日计费、不可编辑的记忆、主动研究控制和欧盟驻留限制注意事项方面的缺口

覆盖缺口集中在工作区治理，而不是面向消费者的设置：

- 6 篇中有 6 篇（100%）确认了欧洲经济区、英国和瑞士的推出。
- 6 篇中有 4 篇（67%）指出 iMessage/RCS 短信仅限北美，且不支持移动网页。
- 6 篇中只有 2 篇（33%）强调了 2027 年 1 月 14 日 Enterprise 计费截止期限。
- 6 篇中只有 1 篇（17%）指出无法查看或删除单个 dot 的记忆，也只有 1 篇（17%）指出管理员无法单独关闭主动研究。
- 6 篇中没有一篇（0%）提到 OpenAI 的明确注意事项：欧盟存储和推理驻留不会让所有云计算机活动或外部集成都留在欧洲。

## 推出决策框架：2027 年 1 月 14 日前的四项行动

与其让默认开启的 Enterprise dots 在无人监控下运行，或盲目阻止所有团队使用，欧洲的 IT 和运营负责人可以通过四个步骤消除主要风险。

![2027 年 1 月 14 日 ChatGPT dots 开始计费前，欧洲 IT 与工作区管理员的四步行动手册](images/img-03-16c4d8.webp)

2027 年 1 月 14 日 ChatGPT dots 开始计费前，欧洲 IT 与工作区管理员的四步行动手册

1. 审计活跃的 Enterprise dots，并在 2027 年 1 月 13 日前确认固定费率定价：在工作区分析中查看已启用 dot 的数量（不只是每日活跃用户（DAU）数，因为后台工作不会登记为 DAU），并暂停或撤销所有角色中未使用的授权，以免 1 月 14 日出现意外计费。
2. 先把能力限制在一个试点角色上：起初保持**允许本地计算机访问**（Allow local computer access）和**使用自定义规则**（Use custom rules）关闭，审查 Agent Security 要求，并核实试点用户已连接哪些共享 ChatGPT 插件。
3. 划定清晰的驻留与 GDPR 边界：禁止将受监管的客户数据库、HR 记录或敏感财务系统连接到个人 dot，直到你的 DPO 接受云计算机驻留注意事项以及无法删除单个 dot 记忆这一限制。
4. 将 dots 纳入离职操作手册：每当 dot 所有者离职时，要求管理者审查 Slack bot 身份、应用令牌、本地桌面链接以及委派的 Work 或 Codex 计划任务。

对于需要集中审计能力和逐条记录删除的确定性日常工作流、共享团队队列或受监管的客户处理，请完全跳过 ChatGPT dots。这类工作应放在专门的 API 工作流中，而不是由单一所有者控制的个人智能体。

## 常见问题

### 1. Enterprise 管理员如何阻止 ChatGPT dots 在 2027 年 1 月 14 日计费？

OpenAI 在符合条件的 ChatGPT Enterprise 工作区中默认启用 dots，免费至 2027 年 1 月 13 日，自 2027 年 1 月 14 日起对所有已启用且未暂停的 dots 计费。工作区所有者和管理员可以对单个 dot 应用管理员暂停，或移除工作区默认值和自定义角色中的所有「使用 dots」（Use dots）权限授予；这两种操作都会停止计费，直到访问权限或该 dot 被重新启用。

### 2. 工作区管理员可以禁用 dots 的主动后台研究吗？

不能。OpenAI 的工作区管理指南（20001554）明确说明没有单独的管理员设置可以关闭主动研究。如果某个成员的 dot 已启用，它可以读取获准的已连接来源，并自行保存私人研究笔记，尽管研究工具不能直接发送消息、修改插件内容或控制浏览器。

### 3. 欧盟数据和推理驻留会让所有 dot 活动都留在欧洲吗？

不会。符合条件的 Enterprise 工作区支持长期 dot 数据的数据驻留，以及欧洲（欧洲经济区和瑞士）的推理驻留。然而，OpenAI 的驻留文档（9903489）明确警告，这些控制并不要求所有云计算机活动、外部集成或其他处理都留在区域内，而且预发布（Pre-GA）dots 会在 30 天内迁移，而不是瞬时完成。

### 4. 员工离开公司后，其 dot 会怎样？

撤销配置或移除成员会撤销其访问权限，但 OpenAI 警告说，它不会自动删除他们的 dot，也不会确认另行委派的 ChatGPT Work、Codex 或计划任务已经停止。由于管理员无法查看成员个人活动或已排期标签页，离职处理需要手动检查应用连接、Slack 身份、本地计算机和单独的任务。

### 5. Enterprise 模型限制或 1Password Business 保险库能配合 dots 使用吗？

两者都不能按预期工作。OpenAI 表示，Enterprise 的模型控制和默认模型设置不适用于 dots（它们使用 GPT-6 Astra 和 GPT-6.1 Terra）。对于 Plus、Pro 和 Business 上的 1Password 登录，OpenAI 的帮助文章明确规定需要一个托管在 1password.com 上的个人或家庭账户，且登录信息位于 Personal 或 Private 保险库中，而不是 Business 保险库或 1password.eu。

### 6. OpenAI 对欧洲还有哪些定价和功能细节未公开？

截至 2026 年 12 月 31 日，OpenAI 尚未公布 Enterprise dots 的公开固定费率价格（让客户联系客户代表）、ChatGPT Plus 或 Business 的确切每日工作配额，或 iMessage 和 RCS 短信的欧洲上线时间表（目前是美国、加拿大和墨西哥的有限 Pro 测试版）。

### 7. 欧洲员工可以通过 iMessage 或 RCS 给他们的 ChatGPT dot 发短信吗？

不能。根据 OpenAI 的「开始使用你的 dot」（Getting started with your dot）帮助中心页面，通过 iMessage 或 RCS 发短信仅限美国、加拿大和墨西哥的 Pro 用户有限测试版使用。Plus、Business 或 Enterprise 工作区不可用，OpenAI 也没有公布欧洲推出日期。

### 8. OpenAI 会在欧洲使用 dot 从已连接应用检索的数据训练模型吗？

对于 ChatGPT Business、Enterprise 和 Edu 工作区，OpenAI 默认将工作区数据排除在模型训练之外。在欧洲经济区和英国的个人 Plus 和 Pro 套餐上，OpenAI 的 Dots 隐私常见问题说明，目前不会使用 dot 从已连接应用检索的内容来训练模型，不过对话仍遵循**为所有人改进模型**（Improve the model for everyone）设置。

如果你的团队需要在 2027 年 1 月 14 日前对 ChatGPT 工作区进行欧洲治理审查，或希望将可重复的任务迁移到受控自动化中，可以了解如何在 AiKlaar [聘请 AI 顾问](https://aiklaar.be/en/services/hire-ai-consultant)，或[直接联系我们](https://aiklaar.be/en/contact)。

于 2026 年 12 月 31 日在线核实的 OpenAI 主要来源：

- OpenAI（2026 年 9 月 29 日，2026 年 11 月 3 日和 12 月 14 日更新）：[推出 dots](https://openai.com/index/introducing-dots/)
- OpenAI（2026 年 12 月 2 日）：[让更多人用上 ChatGPT dots](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/)
- OpenAI 帮助中心（2026 年 12 月 31 日更新）：[开始使用你的 dot](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot)
- OpenAI 帮助中心（2026 年 12 月 31 日更新）：[在 ChatGPT 工作区中管理 dots](https://help.openai.com/en/articles/20001554-managing-dots-in-chatgpt-workspaces)
- OpenAI 帮助中心（2026 年 12 月 31 日更新）：[Dots 隐私、安全与安全常见问题](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs)
- OpenAI 帮助中心（2026 年 12 月 31 日更新）：[ChatGPT 的数据驻留与推理驻留](https://help.openai.com/en/articles/9903489-data-residency-and-inference-residency-for-chatgpt)
- OpenAI 帮助中心：[控制者政策](https://help.openai.com/en/articles/20001728-controller-policy)

作者

Taki 是一位数字战略家，在国际组织的客户体验技术与 AI 应用领域拥有超过十五年的经验。他搭建了多个数字平台，目前领导 AI 与客户体验交汇处的创新项目。

[更多关于 Taki](https://aiklaar.be/wie-zijn-we#taki-tsaklanos)[LinkedIn](https://www.linkedin.com/in/takitsaklanos/)

延伸阅读
