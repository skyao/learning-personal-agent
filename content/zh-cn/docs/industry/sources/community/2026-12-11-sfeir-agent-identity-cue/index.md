---
title: "AI 智能体身份：Agent 365、Entra Agent ID 与 Cue"
linkTitle: "智能体身份两种模型"
date: 2026-12-11
originalTitle: "Identité des agents IA : Agent 365, Entra Agent ID, Cue"
sourceUrl: "https://www.sfeir.com/articles/identite-agents-ia-agent-365/"
author: "未署名"
publisher: "SFEIR"
language: fr
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-13
tags: [安全, 隐私, 概念与演进]
products: [microsoft-autopilot, manus-cue, dots, muse]
dateNote: "页面 article:published_time 为 2026-12-11；价格核查日文中标为 2026-12-11"
---

{{< source-info >}}

**收录说明**：法文，SFEIR 为法国技术咨询公司，文末有其业务招揽段落已删去。直接下载后用 extract.py 抽取，站内相对链接已改为绝对地址；抽取未带标题，已按页面标题补回。原文全文存于本目录的 original.md，网站上不显示，已翻译。同站 concepts 与 technologies 两页为同一内容的条目版，未重复收。

**内容摘要**：文章对照两种智能体身份模型：Microsoft Agent 365 与 Entra Agent ID 把智能体登记进企业目录、每只智能体必须有 sponsor（担保人）负责，Agent 365 2026 年 5 月 1 日开放、每用户每月 15 美元或含于 Microsoft 365 E7 的 99 美元，Autopilot 为登记在册的例子；Manus Cue 则给每只智能体自己的邮箱、电话、钱包与电脑，是目录之外的公开身份、无指定负责人。作者提出企业可先立一条规则：没有登记身份与具名担保人的智能体不得访问企业工具，并指出 OpenAI dot、Muse 等外部智能体不会自动出现在 Agent 365 中、需额外登记步骤。

**保留理由**：把 Autopilot 的 Entra 身份与 Cue 的公开身份放在同一治理框架下对照，是已收资料中少见的跨厂商身份架构分析。

---

AI 智能体的身份：Agent 365、Entra Agent ID 与 Cue

**2026 年 5 月 1 日，[Microsoft](https://www.sfeir.com/technologies/microsoft/) 开放了 Agent 365，价格为每用户每月 15 美元，或包含在 99 美元的 Microsoft 365 E7 中。其产品页面建议为「所有与 Agent 365 管理的智能体互动、拥有、管理或担保这些智能体的用户」购买许可证。9 月 28 日，Manus 以另一种选择推出了 Cue：「每个智能体都有自己的电子邮件、电话号码、钱包和电脑」。两种情况下，智能体都有自己的身份；两种模型的区别在于由谁为它负责。如果信息系统部门（DSI）不为其信息系统（SI）回答这个问题，就会让员工逐个智能体地来回答。**

## 模型 1：目录中的身份，一个为它负责的担保人

[Microsoft Agent 365](https://www.sfeir.com/technologies/microsoft-agent-365/) 是一个控制平面（plan de contrôle）：它治理智能体，不执行任何智能体。Microsoft 为它指定三项功能：观察、治理和保护，它们基于：

- 一份**注册表（registre）**，清点 Microsoft 的智能体和其他厂商的智能体；
- 每个智能体的**身份**，由 Microsoft Entra Agent ID 提供；
- Microsoft Defender 的**保护**；
- Microsoft Purview 的**数据合规**。

Entra Agent ID 对所有 Microsoft Entra 客户可用，Microsoft 说明，所有智能体的清单视图只需要一个管理角色，无需特定许可证。对智能体应用控制（条件访问、身份治理）需要 Agent 365 许可证，并至少关联 Entra P1 或 Microsoft 365 E3，或 Microsoft 365 E7。

在 Entra 中登记的智能体以自己的身份进行身份验证，而不是以员工的身份，代表用户或自主地进行，这是 Microsoft 区分的两种场景。但它不能因此单独存在：「每个智能体身份和智能体身份蓝图都至少需要一名担保人。」担保人（*sponsor*）代表业务部门，决定智能体的生命周期、访问权限及其撤下，不拥有技术管理权利。Microsoft Autopilot 遵循这一模型：据 Microsoft 称，每个 Autopilot 都有「自己的 Microsoft Entra Agent ID 和一名具名经理」（[我们的文章](https://www.sfeir.com/articles/microsoft-autopilot-openclaw-ignite-2026/)）。

Agent 365 许可证把这一规则转置到合同中：Microsoft 向为智能体负责的人收取智能体的费用。于是，每项操作都可以追溯到一个智能体身份，再追溯到其担保人。困难出现在担保人离职时。Microsoft 设有一个离职工作流任务「将智能体身份担保关系转移给经理」（Transfer agent identity sponsorships to manager），它把受担保的智能体交给离职者的经理（使用 Microsoft 365 E7，或 Agent 365 至少关联 Entra P1 或 Microsoft 365 E3 时）。对于团队智能体，最好以一个组作为担保人：Entra 接受这种做法，成员离职便不再影响智能体。

## 模型 2：公开身份，没有目录

[Cue](https://www.sfeir.com/technologies/manus-cue/) 赋予智能体一个完整对话者的属性。它接收电子邮件、拨打和接听电话、付款，Manus 还提出把多个智能体汇集到一个群组对话中，让它们在其中交接工作。对用户而言，智能体处理其往来沟通，无需经过用户的邮箱。Cue 处于早期访问阶段，凭邀请码免费；公告没有说明在哪些国家提供号码。

这一身份不出现在任何企业目录中，也没有指定任何人为它负责。一家有员工为工作使用 Cue 的企业，会继承其身份工具无法处理的问题：

- 当智能体的用户离职时，谁收回智能体的号码和地址；
- 曾给它写信的客户和供应商是否知道他们是在与智能体交谈；
- 谁控制钱包，上限是多少。

关于最后一点，其他厂商已经给出了答案：Cloudflare 通过一笔分配额度、一份商家名单和每笔交易的最高金额来约束智能体的钱包（[Cloudflare Wallets](https://www.sfeir.com/articles/cloudflare-wallets-identite-permissions-agents/)）。

## 两种模型并排对照

|  | 目录中的身份 | 自己的公开身份 |
| --- | --- | --- |
| 示例 | 在 Entra 和 Agent 365 中登记的智能体，包括 Autopilot | Cue（Manus） |
| 身份 | Entra Agent ID，以智能体名义记录的日志 | 智能体的电子邮件、电话号码、钱包和电脑 |
| 谁负责 | 一名强制性的担保人，个人或组 | 没有指定的人 |
| 员工离职时 | 转移担保关系，或停用身份 | 收回或关闭智能体的每个渠道 |
| 截至 2026 年 12 月 11 日的价格 | 每用户每月 15 美元，年度承诺，或 99 美元的 E7；清单无需特定许可证 | 早期访问免费，凭邀请 |

## 信息系统部门现在就可以制定的一条规则

Agent 365 覆盖 Microsoft 环境。[OpenAI](https://www.sfeir.com/technologies/openai/) 的一个 dot、一个 Muse 智能体或一个 OpenClaw 安装并不会自动出现在其中：Microsoft 指出，在其他地方构建的智能体需要额外的登记步骤。因此，智能体身份政策可以从一条简短规则开始，无论厂商是谁都适用：**没有在注册表中登记的身份和具名担保人，任何智能体都不得访问企业工具**。

这条规则采用了 SFEIR 和 WEnvision 的 [2026 年技术趋势（Tendances Tech 2026）](https://www.sfeir.com/technologies/tendances-tech-2026/) 中的「Know Your Agent」原则（[智能体护照](https://www.sfeir.com/articles/know-your-agent-passeport-identite/)）。它与每个智能体自己的凭证相结合，而不是共享密钥，这正是 Anthropic 的 Workload Authorization Grant 所提出的（[我们的分析](https://www.sfeir.com/articles/workload-authorization-grant-anthropic-identite-agents/)）。[离职清单](https://www.sfeir.com/articles/offboarding-agents-ia/)展示了在员工离职那天，它能让你省去什么。

对于团队智能体，也就是那些在人员离开后仍留下的智能体，担保人是一个组，而不是个人。并非所有组都合适：Entra 接受动态成员组（安全组或 Microsoft 365 组）和成员已分配的 Microsoft 365 组，但拒绝已分配的安全组和可分配角色的组。我们关于[团队智能体](https://www.sfeir.com/articles/agents-ia-equipe-jardiniers/)的文章和我们的[支柱文章](https://www.sfeir.com/articles/agent-ia-personnel-ou-agent-equipe/)展开论述了[幕僚长（directeur de cabinet）](https://www.sfeir.com/concepts/directeur-de-cabinet-ia/)与[秘书长（secrétaire général）](https://www.sfeir.com/concepts/secretaire-general-ia/)之间的这种分工。这一概念本身在[智能体身份](https://www.sfeir.com/concepts/identite-agent/)条目中定义。

## 常见问题

### Microsoft Agent 365 是 AI 智能体吗？

不是。Agent 365 是智能体的控制平面：注册表、Entra Agent ID 身份、Defender 保护、Purview 合规。它清点智能体，不执行任何智能体。

### Microsoft Agent 365 多少钱？

每用户每月 15 美元，年度承诺，或包含在 99 美元的 Microsoft 365 E7 中。Microsoft 建议为每个使用、拥有、管理或担保由 Agent 365 管理的智能体的用户购买许可证。智能体清单视图只需要一个管理角色。

### Entra Agent ID 是什么？

Microsoft Entra 中创建和管理 AI 智能体身份的服务。每个智能体身份至少有一名担保人，即一个为其使用和生命周期负责的个人或组。

### AI 智能体可以有自己的电话号码吗？

可以。Manus 的智能体 Cue 为每个智能体提供电子邮件、电话号码、钱包和电脑。Manus 没有公布提供号码的国家名单。

## 来源

1. [Microsoft 365 E7 and Agent 365 are now generally available](https://techcommunity.microsoft.com/blog/microsoft_365blog/microsoft-365-e7-and-agent-365-are-now-generally-available/4516295)，Microsoft Tech Community，2026 年 5 月 1 日：正式可用，每用户每月 15 美元，E7 为 99 美元
2. [Microsoft Agent 365](https://www.microsoft.com/en-us/microsoft-agent-365)，Microsoft 产品页面，2026 年 12 月 11 日查阅：年度承诺、按用户许可、注册表、Entra、Defender、Purview
3. [Microsoft Entra licensing](https://learn.microsoft.com/en-us/entra/fundamentals/licensing)，Microsoft Learn，2026 年 11 月 17 日更新：Agent ID 向所有 Entra 客户开放，智能体控制所需的许可证
4. [Agent Registry convergence with Microsoft Agent 365](https://learn.microsoft.com/en-us/entra/agent-id/agent-registry-convergence)，Microsoft Learn，2026 年 12 月 8 日更新：Agent 365 中的单一注册表，清单视图无需特定许可证
5. [Administrative relationships in Microsoft Entra Agent ID](https://learn.microsoft.com/en-us/entra/agent-id/agent-owners-sponsors-managers)，Microsoft Learn，2026 年 12 月 8 日更新：强制性担保人、担保人的角色、组担保人
6. [What's new in Microsoft Entra Agent ID](https://learn.microsoft.com/en-us/entra/agent-id/whats-new-agent-id)，Microsoft Learn，2026 年 12 月 9 日更新：正式可用，代表用户和自主两种场景
7. [Agent identity sponsor tasks in Lifecycle Workflows](https://learn.microsoft.com/en-us/entra/id-governance/agent-sponsor-tasks)，Microsoft Learn，2026 年 12 月 8 日更新：离职时转移担保关系、许可证
8. [Introducing Manus 2.0](https://manus.im/blog/introducing-manus-2-0)，Manus，2026 年 9 月 28 日：Cue、每个智能体自己的身份、凭邀请免费早期访问、群组对话

采取行动
