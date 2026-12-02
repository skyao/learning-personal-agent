---
title: "在租户中一步步启用 Copilot Autopilot"
linkTitle: "CIAOPS：启用指南"
date: 2026-11-24
originalTitle: "How to Enable Copilot Autopilot in Your Tenant, Step by Step"
sourceUrl: "https://blog.ciaops.com/2026/11/24/how-to-enable-copilot-autopilot-in-your-tenant-step-by-step/"
altUrls: []
author: "directorcia"
publisher: "CIAOPS"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-11-30
tags: [安全, 开放与价格, 模型]
products: [microsoft-autopilot]
dateNote: "页面元数据 published_time 为 2026-11-23T20:41:30Z，页面显示与地址均为 2026-11-24，日期取地址与页面显示"
---

{{< source-info >}}

**收录说明**：面向 MSP 与中小企业的个人技术博客 CIAOPS 的管理员启用指南，作者署名 directorcia，是其 10 月 27 日 Autopilot 解析文的续篇。直接下载；逐条对照 2026 年 11 月 24 日查阅的 Microsoft Learn 文档写成，删去了分享按钮、相关推荐与作者卡片，题图收入 images/。文中明确标出未能核实之处。

**内容摘要**：作者按顺序给出在租户中启用 Autopilot 的十一步：核查负责人资格与用量计费、配齐管理员角色、先修补过度共享、为试点组加入 Frontier、设支出策略、激活 Autopilot（Frontier）、试点用户创建、复核治理设置、验证、监控用量与活动、停用流程。文中称 Autopilot 由 GPT-6.1 Sol（OpenAI 作为微软分处理方运行）驱动，关闭 OpenAI 后回退到 Azure OpenAI 托管的 GPT-5.6 Sol；每位已启用用户只能创建一个 Autopilot，置备需 10 到 30 分钟。合规覆盖并不完整：Autopilot 对话不在 eDiscovery、保留与法律保留范围内，也不出现在 DSPM for AI 与活动浏览器中；记忆没有关闭开关，管理员只能导出、不能删除用户的 Autopilot 数据；已标注的内容不会被排除在 Autopilot 可读范围之外。停用也不是立即生效：把用户移出激活范围不会删除已有的 Autopilot，还须移出支出策略再屏蔽或删除实例，屏蔽约一小时才生效；额度用完时 Autopilot 会停止运行且不向用户显示原因。

**保留理由**：首篇按 Learn 文档逐项核对的 Autopilot 启用全流程指南，模型来源与回退、合规缺口与停用时滞等细节在已收官方文档页中分散或未被点出，管理员视角的核对清单在其他资料中没有。

---

如何在租户中一步步启用 Copilot Autopilot

![黄金时刻的沿海港口小镇移轴微缩景观，一艘渡轮正穿过平静的水面](images/img-01-d33c77.png)

在[《从 Scout 到 Autopilot：微软的常驻智能体究竟如何工作》](https://blog.ciaops.com/2026/10/27/scout-now-autopilot-how-microsofts-always-on-agent-really-works/)一文中，我解释了 Autopilot 是什么，以及 MSP 为什么应该在某个人开始找下载链接之前就了解它。本文是配套的实操篇：管理员在租户里启用它所要走的步骤，按我会采用的顺序排列。

下面每一步我都在 2026 年 11 月 24 日对照 Microsoft Learn 核对过。先说三件事。Autopilot 是 Frontier 计划中的预览功能。微软表示，可用范围最初仅限于美国符合条件的客户，并针对英语做了优化，新的 Frontier 租户会陆续开放。另外，自我 10 月那篇文章以来，文档已经有了变化。微软现在把 Autopilot 描述为运行在 Microsoft Copilot 内部的云端智能体，其要求页面说明，不要把早期桌面预览版的说明当作云端体验的安装要求。桌面版 Scout 应用有它自己的预发布管理页面（Frontier、一项 Intune 策略、一份证明和一份 GitHub Copilot 许可证）。本文不涉及那条路径。

在微软没有公布某一步骤的地方，我会直接说明，而不是把空白补上。菜单名称沿用 Learn 文章里的写法。预览期间菜单经常变动，所以请把它们当作参考。

## 第 1 步：确认你符合条件，以及运行要花多少钱

微软对 Autopilot 负责人（称为「责任用户（accountable user）」）的要求是：

- 一个 Microsoft 365 工作或学校账号。不支持个人 Microsoft 账号。
- 为该用户分配一个 Microsoft 365 Copilot 许可证。
- 加入 Frontier 计划，并为其本人或其所在的某个组激活 Autopilot（Frontier）。Autopilot 默认关闭。
- 打开用量计费，并让该用户处于包含 Autopilot 的支出策略覆盖之下。微软表示，Copilot 许可证不包含 Autopilot 用量。

每位已启用的用户只能创建一个 Autopilot。计费以 Copilot Credits 为单位。我没有引用价格，因为在这些文章里没有找到已公布的每积分单价。

### 必需与推荐的安全能力

微软还列出了用户使用 Autopilot 之前组织必须具备的安全能力，以及它强烈推荐的其他能力。这份指导适用于 Frontier 公开预览，正式可用时可能会变化。

| 能力 | 微软方案 | 许可（据微软） |
| --- | --- | --- |
| 必需：身份 | Microsoft Entra Agent ID | 自动置备 |
| 必需：隔离执行 | Microsoft local（MXC） | Microsoft Intune Plan 1 或 Microsoft 365 E3 |
| 必需：审计与成本管理 | Microsoft 365 审计日志 | 任一 Microsoft 365 商业许可证 |
| 强烈推荐：访问治理 | Entra ID Governance、Global Secure Access、条件访问 | Microsoft Entra Suite |
| 强烈推荐：数据安全 | Purview 数据丢失防护与内部风险管理 | Microsoft Purview Suite 或 Microsoft 365 E5 |
| 强烈推荐：威胁防护 | Microsoft Defender XDR | Microsoft Defender Suite 或 Microsoft 365 E5 |

对于使用 Business Premium 的小企业来说，这张表值得在开始之前先谈一谈。我不会去猜你的客户已经持有其中哪些许可证。请核对他们实际的订阅。

## 第 2 步：配齐管理员角色

微软那篇 Autopilot 管理员文章说，要使用带有与你所改设置相匹配的管理员角色的组织账号。我能从 Learn 确认的角色有：

- Frontier 计划：AI Administrator、Security Administrator 或 Office Apps Administrator。
- 创建支出策略和选择计费方式：Global Administrator 或 Billing Administrator。AI Administrator 和 License Administrator 可以编辑策略、限额和警报，但不能创建它们。
- 只读查看消费情况：AI Reader、Global Reader、License Administrator 及其他只读角色。

Autopilot 那篇文章没有点名「智能体注册表（Agent Registry）」中「激活（Activate）」这一步所需的确切角色。微软的智能体治理文章说，激活需要 AI 管理员批准，而 AI Administrator 不能配置条件访问策略。我会使用 AI Administrator，并在你的租户里确认它可用。微软还说，应使用权限最少的角色，并把 Global Administrator 限制在紧急情况下使用。

## 第 3 步：在打开任何开关之前先修补过度共享

Autopilot 使用用户已有的访问权，所以你存在的每一个过度共享问题都会更快地暴露出来。微软在这一点上很直白。它自己的合规表就说，带标签的邮件和文件不会被排除在 Autopilot 可读的范围之外，并建议权限和加密才是能可靠地把内容挡在它之外的控制手段。

微软为 Copilot 和智能体记录的准备工作，写在它的 SharePoint Advanced Management 指南里：

1. 在 SharePoint 管理中心转到「策略（Policies）」，然后「共享（Sharing）」，检查共享设置。微软指出 SharePoint 的默认设置是最宽松的。
2. 转到「报告（Reports）」，然后「数据访问治理（Data access governance）」，从站点权限基线报告开始。「除外部用户外的所有人（Everyone except external users）」报告和共享链接报告会显示内容在哪些地方被广泛共享。
3. 对高风险站点，使用受限内容发现（Restricted Content Discovery，位于「站点（Sites）」→「活动站点（Active sites）」→ 该站点的「设置（Settings）」选项卡）来阻止内容在 Copilot 和智能体中出现，或使用受限访问控制（Restricted Access Control，位于「策略（Policies）」→「访问控制（Access control）」）把访问限制在某个组内。
4. 使用站点生命周期管理和 Purview 数据生命周期管理，归档或删除你不需要的内容。

微软表示 SharePoint Advanced Management 包含在 Microsoft Copilot 许可证中。有些报告（例如敏感度标签）需要 E5 或 G5。

## 第 4 步：把试点组加入 Frontier

Frontier 在租户级别管理，微软表示生产租户可以为其用户注册。管理员文章给出了 Microsoft 365 管理中心里的这些步骤：

1. 转到「Copilot」，然后「设置（Settings）」，然后「查看全部（View all）」。
2. 在「搜索所有 Copilot 设置（Search all Copilot settings）」中输入 Frontier，选择「Copilot Frontier」。
3. 打开 Frontier，然后选择「所有用户（All users）」或「特定用户和组（Specific users and groups）」，保存。

微软的 Frontier 文章还描述了一种统一的「发布首选项（Release preferences）」体验（设置 → 组织设置 → 组织配置文件 → 发布首选项 → 打开 Frontier），并称它从 2026 年 11 月中旬起逐步推出，所以你可能还看不到。Frontier 的变更需要时间。微软说 Frontier 功能和智能体最长可能需要三小时才可用。

请选择「特定用户和组」，并使用一个 Microsoft Entra 安全组。微软推荐这种做法，以便在全面铺开之前先在一小组人里验证。还有两项设置必须允许该体验。在管理中心里，转到「智能体（Agent）」→「设置（Settings）」→「智能体和插件访问（Agent and plugin access）」，必须勾选「允许由 Microsoft 构建的智能体和插件（Allow agents and plugins built by Microsoft）」。另外，Frontier 从不替你打开 AI 提供商，所以要检查「Copilot」→「设置」→「以微软分处理方身份运行的 AI 提供商（AI providers operating as Microsoft subprocessors）」（见第 8 步）。

## 第 5 步：设置支出策略

每一个创建 Autopilot 的用户，都必须处于包含 Autopilot 的支出策略覆盖之下。没有覆盖，或者额度用完时，Autopilot 就会停止运行，而且用微软的话说，不会向用户显示任何解释。我会在激活之前就把这个设好。

1. 在 Microsoft 365 管理中心转到「Copilot」，然后「成本管理（Cost management）」，然后「配置（Configuration）」，然后「支出策略（Spending policies）」，选择「添加支出策略（Add spending policy）」。
2. 起个名字，选择「身份（Identity）」，选中试点组。
3. 在「Microsoft Copilot」下，确认已选中 Autopilot。
4. 设置月度限额、每用户限额，或两者都设，并添加警报。
5. 选择计费方式，例如按用量付费的 Azure 订阅或预付的 Copilot Credits，然后检查并保存。

如果这是你第一次使用用量计费，微软的计费设置文章从「成本管理」和「开始使用（Get Started）」讲起，并说明由 Global Administrator 或 Billing Administrator 来操作。它建议设置每用户限额，以免一个人花掉所有可用积分。如果某个用户同时属于多个策略，则适用支出限额最高的那个。

## 第 6 步：激活 Autopilot（Frontier）

1. 在 Microsoft 365 管理中心转到「智能体（Agents）」，然后「所有智能体（All agents）」。
2. 搜索 Autopilot，选择「Autopilot (Frontier)」，然后选择「激活（Activate）」。
3. 走完激活向导：选择用户（选择与支出策略相同的试点组）、支出策略、安全策略、接受权限、记忆与个性化，然后检查并激活。

请仔细看「安全策略」这一步。它列出了 Microsoft Entra、Purview 和 Defender 为该智能体提供的默认保护，微软警告说这些保护是在各产品中管理的、可能并未开启，所以要在那里检查它们的状态。「接受权限」这一步包含一条提示：Autopilot 可以在没有逐步确认的情况下采取行动。请认真对待。微软表示，在这个页面上不需要分配许可证。

## 第 7 步：试点用户要做什么

1. 用工作账号登录 copilot.cloud.microsoft，或打开 Microsoft Copilot 桌面应用。
2. 选择「主页（Home）」，然后在左侧导航中选择「Autopilot」。
3. 选择「创建你的 Autopilot（Create your Autopilot）」，取一个名称并选择外观，接受或拒绝建议的入门例程。
4. 等待。置备需要 10 到 30 分钟，就绪后用户会收到一封邮件和一条 Teams 通知。
5. 查看 Autopilot 根据近期工作构建的档案，然后选择「看起来不错（Looks good）」或修正有误的地方。

微软对第一项任务的建议是，从一个有边界的请求开始，不要发消息、不要改动共享信息。比如总结本周的讨论并起草一份议程，并明确指示不要发送或更改任何内容。Autopilot 还通过 Teams 中私人的一对一聊天来处理更新和审批，也通过 Microsoft 365 Copilot、Teams 和 Outlook 移动应用工作。在浏览器中工作需要有已连接到 Autopilot 的 Microsoft Edge（在已启用的地方）。

## 第 8 步：要复核的治理设置

以下是微软管理员文章中、我会在试点开始前带客户逐条过一遍的要点。

### 身份与审批

Autopilot 有自己的 Microsoft Entra 身份。有些操作使用它，另一些则代表用户使用已获授权的访问，它不会扩大用户对 Microsoft 365 数据的访问范围。行动由第二个 AI 模型检查。读取、搜索和起草会不中断地进行。发送、共享、删除或更改内容由审查系统决定，而付款和敏感的浏览器步骤始终需要用户批准。只有所有者本人的消息才算作请求，所以邮件或网页里的指令不能授权任何事情。微软表示，本版本中这套审查系统没有管理员或用户设置，审批卡片只提供「允许（Allow）」或「拒绝（Deny）」，没有「始终允许」选项。

### 模型与数据处理

微软表示，Autopilot 运行在 OpenAI 的 GPT-6.1 Sol 上，OpenAI 以微软分处理方的身份运行；如果你关闭 OpenAI，它会回退到 Azure OpenAI 中托管的 GPT-5.6 Sol。你可以在「Copilot」→「设置」→「以微软分处理方身份运行的 AI 提供商」中查看这一点。在全面铺开之前，请核对数据驻留和欧盟数据边界（EU Data Boundary）的要求。

### 合规覆盖并不完整

| 能力 | 状态（据微软，预览版） |
| --- | --- |
| 审计 | 记录在统一审计日志中。使用其自身身份的行动显示在 Autopilot 名下。代表所有者读取文件和邮件显示在所有者名下。 |
| 提示词 DLP | 正在部分租户中测试。用户看到的是通用错误，而不是策略通知。 |
| 敏感度标签 | 带标签的内容不会被排除。Autopilot 可以读取它。 |
| eDiscovery、保留与法律保留 | 不适用于 Autopilot 对话。 |
| DSPM for AI 与活动浏览器 | Autopilot 不会出现。 |
| Entra 与 Defender | 条件访问、ID Protection 和访问评审适用于该智能体身份。面向「所有用户」的策略不包含智能体用户。 |

这带来两个后果。第一，如果你依赖某条条件访问策略，请确保它明确覆盖智能体身份。第二，微软建议考虑不要为处于法律保留或严格保留要求之下的用户启用 Autopilot。本版本中 Autopilot 的记忆也没有开关。用户在 Autopilot 面板的「查看 [名称] 知道什么（Review what [name] knows）」中查看它。

## 第 9 步：验证它可用

让一位试点用户登录，确认 Autopilot 出现在「主页」下。微软表示，它只对已激活、并且处于包含 Autopilot 的支出策略覆盖之下的用户显示。如果它缺失或停止响应，微软的核对清单是：用户的 Frontier 分配、其 Copilot 许可证、激活范围、支出策略覆盖与剩余积分，以及允许的智能体和 AI 提供商设置。给变更留出时间，不要让用户反复创建智能体来排查问题。

## 第 10 步：监控用量与活动

- 实例：在「智能体」→「所有智能体」中选择「Autopilot (Frontier)」，然后「实例（Instances）」，查看用户已创建的 Autopilot。
- 积分：「Copilot」→「成本管理」，跟踪 Copilot Credit 的使用情况。为支出策略添加警报。
- 审计：统一审计日志，注意事项见第 8 步。
- 用户会看到一个「使用中的积分（Credits in use）」指示器，但微软表示 Autopilot 不会向他们显示已用或剩余积分的数量。他们得问你。

微软的推广建议是，从有边界的工作流和有限的受众开始，然后检查自动化结果、审批、失败或不确定的行动，以及最终的文件或消息，再扩大范围。

## 第 11 步：停用它

微软在这一点上很谨慎，你也应该如此。把用户移出激活范围，并不会移除他们已经拥有的 Autopilot。要停掉一个已存在的实例，还要把该用户移出支出策略，然后屏蔽或删除该实例。屏蔽某个用户大约需要一小时才能传到 Autopilot，而代表所有者进行的操作可能持续更久，所以微软说不要把它当作立即停止的手段。

微软的智能体治理文章把「屏蔽（Block）」和「删除（Delete）」描述为智能体注册表中的智能体操作。屏蔽在全组织范围内生效，被删除的智能体会被软删除，有 30 天的恢复窗口。除了 Autopilot 文章所说的内容之外，我未能确认这些通用操作对单个 Autopilot 实例的具体行为，所以请在一个试点账号上测试。

数据是另一回事。用户管理自己的记忆和对话。管理员不能删除用户的 Autopilot 数据。对于经批准的隐私或合规请求，管理员可以用微软的导出脚本导出它，该脚本需要临时访问用户的 OneDrive。批量删除或离职用户的数据删除，要通过微软支持完成。

## 给中小企业与 MSP 的建议

- 从三到五个人和一个 Entra 安全组开始。Frontier、激活和支出策略都用同一个组。
- 第一天就设置每用户支出限额和警报。
- 先做过共享方面的处理。这是整篇指南里最便宜的风险降低措施。
- 把处于法律保留或严格保留要求之下的用户排除在试点之外。
- 告诉用户 Autopilot 能在不询问的情况下做什么，并提醒他们复核收件人和目的地，因为它可以在没有逐步确认的情况下行动。
- 先核查资格。如果你的客户在美国以外，微软表示可用范围最初有限，所以在做出任何承诺之前先在他们的租户里确认。
- 不要仅凭本文就为客户租户启用它。它是预览版，微软表示文档可能会变。

## 我未能核实的内容

- 「激活」这一步的确切管理员角色，如第 2 步所述。
- 正式可用的日期，或 Copilot Credits 的价格。在我读过的页面里，微软没有说明。
- 消息中心（Message Center）和 Tech Community 的帖子。我核对的是 Microsoft Learn，不是那些来源。
- 除 Autopilot 文章所述之外，「屏蔽」和「删除」对单个 Autopilot 实例的行为。
- 统一的「发布首选项」页面在你的租户里是否已经上线。

### 来源（Microsoft Learn，2026 年 11 月 24 日核对）

- [为组织配置 Autopilot (Frontier)](https://learn.microsoft.com/copilot/autopilot/admin-configure)
- [Autopilot (Frontier) 要求](https://learn.microsoft.com/copilot/autopilot/requirements)
- [Autopilot (Frontier) 入门](https://learn.microsoft.com/copilot/autopilot/get-started)
- [使用 Autopilot (Frontier)](https://learn.microsoft.com/copilot/autopilot/using)
- [Autopilot 如何审查行动](https://learn.microsoft.com/copilot/autopilot/approval)
- [Autopilot (Frontier) 常见问题](https://learn.microsoft.com/copilot/autopilot/faq)
- [Microsoft Frontier 计划入门](https://learn.microsoft.com/microsoft-365/admin/manage/get-started-frontier)
- [智能体的治理与生命周期操作](https://learn.microsoft.com/microsoft-365/admin/manage/agent-actions)
- [为 Copilot Credits 设置用量计费](https://learn.microsoft.com/copilot/implement/usage-based-billing-copilot-credits-setup)
- [用 SharePoint Advanced Management 为 Microsoft 365 Copilot 和智能体做好准备](https://learn.microsoft.com/microsoft-365/copilot/get-ready-copilot-sharepoint-advanced-management)
- [Copilot 的安全与治理控制](https://learn.microsoft.com/copilot/implement/copilot-controls-security-governance)
