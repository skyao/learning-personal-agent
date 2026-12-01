---
title: "开启个人智能体时代：微软内部如何推广 Autopilot"
linkTitle: "内部推广 Autopilot"
date: 2026-11-19
originalTitle: "Launching the personal agent era: How we're rolling out Autopilot at Microsoft"
sourceUrl: "https://www.microsoft.com/insidetrack/blog/launching-the-personal-agent-era-how-were-rolling-out-autopilot-at-microsoft/"
altUrls: []
author: "Alex Fleck"
publisher: "Microsoft"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-11-28
tags: [发布, 安全]
products: [microsoft-autopilot]
---

{{< source-info >}}

**收录说明**：微软 Inside Track 博客，直接下载，取全文；删去了页首导航、日期与作者行、文末标签与相关文章、专家互动区块；头图、三张示意图与五张受访者照片已本地化。

**内容摘要**：微软 IT 部门（Microsoft Digital）披露 Autopilot 在内部的推广：先向一小批员工自愿试点，再分阶段扩大；每个 Autopilot 是 Entra 中的真实 agent user 身份，有自己的 Outlook 邮箱与 Teams 入口。关键在于访问模型：智能体初始权限为零，不自动继承发起人的群组与权限，由发起人或管理员按需逐项授予；一对一场景可用发起人上下文，群组场景仅限共享空间上下文与较窄工具集。试点用途包括排程、收件箱分类、会议准备、状态报告、费用准备、bug 提交与持续监控；管理上按员工身份的同等 rigor 治理，覆盖模板治理、每个实例的生命周期、权限评审、停用与退休。部分管控仍在成型中，试点期间用临时内部方案填补了缺口。

**保留理由**：官方首次披露内部部署细节与访问模型，「零权限起步」纠正了此前「继承用户权限」的说法，并给出试点用途与规模化前的治理清单。

---

![](images/img-01-1757a8.jpg)

我们正在分阶段向全微软推广 Autopilot，让员工拥有一个始终在线的个人智能体：它有自己的身份，即使员工离线也能让工作继续推进。

先是 Microsoft Copilot，接着是智能体。如今，我们要让微软的员工拥有属于自己的个人智能体。

Autopilot 于今年秋季发布，是首批面向企业的个人智能体之一。它不是一个打开用完就关掉的工具，而是一个始终在线、有自己身份和生命周期的个人智能体，即使发起人离线也能继续工作。员工可以像联系同事一样联系 Autopilot——通过 Microsoft Teams 和 Outlook，也可以在 Copilot 应用中使用。

几个月前，我们在微软开启了 Autopilot 之旅，先向一小批员工自愿部署。此后，我们正分阶段在全公司扩大覆盖范围，让各级负责人可以根据各自的计划、日程和预算，灵活决定何时在自己的组织内部署。

对我们 Microsoft Digital（公司的 IT 组织）来说，个人智能体是一项新的挑战。每个 Autopilot 都是我们租户中的一个真实身份，拥有自己的 Microsoft Entra Agent ID（Entra 中的智能体用户，即 agent user）、自己的 Outlook 邮箱和自己的 OneDrive 存储空间。每个 Autopilot 都会把为其提供支持的员工列为自己的经理，因此它会显示为该员工的一名直属下属。

这意味着，我们必须以管理员工身份的同样严格程度来管理它们，而不是把它们当作短命的工具。

![Saraf 的照片。](images/img-02-27aa87.png)
> “几十年来，我们一直在管理人和设备的身份。智能体是下一个身份，而且它们已经在微软各地承担实际工作。作为 Customer Zero，我们正在亲自探索这一新领域，以便把学到的经验分享给客户。”
>
> Tal Saraf，微软公司副总裁兼首席技术与人工智能官

规模化才是难点所在。

在试点规模下，临时的内部方案就能维持运转。到了全公司规模，每个 Autopilot 都是一个需要开通、保护、审计、评审并最终注销的身份，而且很快可能每位员工都会拥有一个。这正是我们测试身份数量对 Microsoft Exchange、OneDrive、SharePoint 和 Teams 有何影响的原因，也是我们希望这些管控长在产品里、而不是靠定制的 IT 变通方案的原因。

要在整个员工队伍中运行个人智能体，目前还没有现成的操作手册，所以我们正在边写边分享我们自己的手册。

“几十年来，我们一直在管理人和设备的身份。智能体是下一个身份，而且它们已经在微软各地承担实际工作，”微软公司副总裁兼首席技术与人工智能官 Tal Saraf 说，“作为 Customer Zero，我们正在亲自探索这一新领域，以便把学到的经验分享给客户。”

## 为 Autopilot 做好准备

[加入我们的 Frontier program，即可在包括 Autopilot 在内的新 Copilot 功能推出时抢先体验。](https://www.microsoft.com/en-us/microsoft-365-copilot/frontier-program?OCID=InsideTrack_Product_10953)

### 企业中的一种新型参与者

在向员工介绍 Autopilot 时，了解它在企业 AI 工作流中的位置很重要。最容易理解这种区别的方式，是看每种体验——Copilot Chat、Cowork 和 Autopilot——各自负责的工作。

![](images/img-03-9d078f.png)

**Copilot Chat**

与你协作

- 交互式推理
- 在日常工作的流程中与你并肩工作

![](images/img-04-421f52.png)

**Cowork**

为你工作

- 执行你委派的任务
- 承接你委派的有范围、多步骤的工作

![](images/img-05-09bc89.png)

**Autopilot**

像队友一样工作

- 负责持续性的工作
- 以自己的身份和生命周期开展工作，由你发起

Copilot Chat 在日常工作的流程中提供协助。Cowork 可以把一项复杂的任务跨多个步骤、多个应用推进到底。Autopilot 则增加了一个新的层次——它可以处理在数天、数周内展开的持续性工作：监控优先级、协调日程、跟踪承诺、准备定期更新、推动停滞的任务。

![Weingart 的照片。](images/img-06-326d42.png)
> “你在 Teams 或 Outlook 中与你的 Autopilot 对话，像对真人一样把工作交给它。你不需要使用或学习一种新的交互范式。”
>
> Alex Weingart，Microsoft Teams 首席产品经理

就像一位与你在重要项目上密切合作的同事，Autopilot 是个人化的、主动的、始终在线的。

这种熟悉的交互模式很重要，因为员工不需要再学习一套单独的协作与委派方式。他们可以像给同事发消息一样，给 Autopilot 发消息或 @ 它。

“你在 Teams 或 Outlook 中与你的 Autopilot 对话，像对真人一样把工作交给它，”Microsoft Teams 首席产品经理 Alex Weingart 说，“你不需要使用或学习一种新的交互范式。”

当委派工作变得像发消息一样简单，员工开始交出更多工作——尤其是那些占据信息工作者大量时间的重复性协调工作。久而久之，Autopilot 不再让员工觉得是自己在用的某个东西，而是开始像一位与他们共事的人。

![Sheppard 的照片。](images/img-07-e8de16.png)
> “这是人类员工与其智能体之间一种新关系的开始。有了 Autopilot，关键在于把手工劳动从信息工作中去除。”
>
> Adam Sheppard，Autopilot 首席产品经理

这种转变正是 Autopilot 产品团队瞄准并为之设计的目标。Autopilot 不再等提示，而是主动掌握承诺的进展、催促停滞的任务、按自己的日程准备好定期更新——这些工作过去都依赖有人记得去做。员工仍然决定委派什么、给 Autopilot 多大的自主空间，但不再需要亲自扛起每一个未了事项。

“这是人类员工与其智能体之间一种新关系的开始，”Autopilot 首席产品经理 Adam Sheppard 说，“有了 Autopilot，关键在于把手工劳动从信息工作中去除。”

但让 Autopilot 这样的个人智能体变得有用的那些特质，也带来了一项新的管理要求。组织不能像管理一个应用那样，去管理一个拥有邮箱、存储、记忆和工作资源访问权限的始终在线的智能体。

为了支持并保护它们的工作，组织需要在体验背后施加身份、安全、合规和生命周期管控。这就是每个 Autopilot 都拥有一个类似用户的身份、一位明确负责的人类发起人和一个明确的业务用途的原因。

在这种熟悉的体验背后，是一个有意为之、与众不同的身份模型。在一对一交互中，Autopilot 可以使用发起人的上下文。在群组场景中，它以自己的身份运行，并且仅限于使用该共享空间中可用的上下文与工具。

这种区隔有助于防止私人信息流入多人对话，同时保留人们在个人交流中所期待的便利。

## 在身份中内置问责机制

对我们的身份团队来说，一个智能体用户为回答一些基本的企业问题提供了一个管控点：这个智能体是什么？谁对它负责？它能访问什么？它做什么？它何时应当停止运行？

这些问题的每一个答案，都可以追溯到一位具名的人类发起人。

![Hariharan 的照片。](images/img-08-8f6540.png)
> “我们不希望自主权取代责任。每个智能体用户都需要对一位人类负责。”
>
> Ramanan Hariharan，Agentic Identity and Access Management 首席工程经理

独立的身份还使区分员工行为与智能体行为、保留审计记录、在不封禁员工的情况下封禁智能体、以及把注销与发起人的角色或雇佣状态变化挂钩成为可能。随着试点扩大，我们还在围绕闲置、归属、开通与注销开发监控与执行机制。

“我们不希望自主权取代责任，”微软 Agentic Identity and Access Management 首席工程经理 Ramanan Hariharan 说，“每个智能体用户都需要对一位人类负责。”

## 管理模板及其创建的每个智能体用户

在试验 Autopilot 的过程中，我们也需要校准两个层面的管理。产品或智能体模板是一个治理对象。每位员工的 Autopilot 则是一个独立的运行实例，有自己的身份和生命周期。

在企业规模下，管理员需要在两个层面都看得见：我们批准了哪些模板、存在多少实例、活跃还是非活跃状态、谁是发起人、它们拥有什么访问权限，以及我们是否应当暂停、恢复或移除它们。

这正是 Microsoft Agent 365 与更广泛的 Microsoft 365 管控环境协同发挥作用的地方：

- AI 管理员拥有统一的清单，并能立即采取行动。
- 身份管理员在 Microsoft Entra 中管理开通与生命周期管控。
- Microsoft Purview 支持审计与数据保护。
- Microsoft Defender 提供安全监控。

这种运营模式在设计上就是协作式的，因为没有任何一个单一的管理职能拥有整个智能体用户的生命周期。

## 从最小权限（least privilege）起步，逐步赢得自主权

在试点期间，我们把访问权限看作一项需要决定的事项，而不是继承而来的东西。

因为 Autopilot 有自己的身份，它起步时没有任何访问权限。它不会自动加入发起人所在的群组，也不会自动获得发起人拥有的权限。这是一项安全优势，但也意味着必须有人逐项授予它工作所需的每个资源的访问权限，就像对待一位新团队成员一样。

由发起人或管理员授予 Autopilot 工作所需的访问权限，组织也可以适用优先级更高的租户策略。在共享对话中，Autopilot 仅限于使用会议、频道或群聊的上下文，以及范围更窄的一组工具。

![Johnson 的照片。](images/img-09-83b8a8.png)
> “人仍然掌控一切。这位助手正在帮助员工取得成功。”
>
> David Johnson，Microsoft Digital 治理与架构负责人

这种做法支持一种渐进式的自主权模型。员工可以从审核检查点和较窄的权限开始，随着智能体展现出可靠的行为再逐步扩大边界。同时，管理员保留在必要时观察活动、暂停或移除某个实例的能力。

“人仍然掌控一切，”在 Microsoft Digital 负责个人智能体治理与架构工作的 David Johnson 说，“这位助手正在帮助员工取得成功。”

实际目标不是为自主而自主，而是在可理解的边界内提供可靠的帮助。这些边界既要对指挥 Autopilot 的员工有效，也要对负责身份、数据、安全、成本与服务健康的团队有效。

## 把管控做到产品里

这些边界中有很多依赖于仍在成型中的管控。在试点期间，我们用临时的内部方案填补了一些缺口。这足以让试点安全运行，但不是我们想推广到每位员工、或要求客户自己重建的东西。

![Zhou 的照片。](images/img-10-f23b3b.png)
> “我们不希望客户不得不自己拼凑 IT 胶水（译注：原文为 "IT glue"，意指为打通系统而自行编写的临时集成代码）。我们的经验正在帮助我们明确哪些东西要做到产品里、哪些地方客户需要灵活性。”
>
> Eileen Zhou，Microsoft Digital 首席产品经理

把这件事为每位员工都做对，是我们现在的重点：在规模上管理 Autopilot 的整个生命周期，从开通、发起、访问，到合规与注销。这正是身为 Customer Zero 的价值所在。当我们在自己的环境中发现一个缺口时，问题不仅在于如何堵上它，还在于这个修复是应当做到产品里、让每位客户都受益，还是应当留给各个组织自行制定政策。

“我们不希望客户不得不自己拼凑 IT 胶水，”Microsoft Digital 首席产品经理 Eileen Zhou 说，“我们的经验正在帮助我们明确哪些东西要做到产品里、哪些地方客户需要灵活性。”

## 员工如何使用 Autopilot

试点期间的采用是自愿的，需求已经超过了可提供的名额。早期用户把它用于排程、收件箱分类、会议准备、状态报告、费用准备、提交 bug 与持续监控。共同点是：Autopilot 承担的是那些重复出现、打断专注、或需要长期关注的工作。

我们在微软看到的用例分为三个工作领域：

**1. 日常节奏：**通过按需准备、排序与响应，让你始终掌握自己的日程。

- **晨间简报：**突出当天的会议及会前准备链接、需要关注的夜间邮件、文档变更与即将到来的截止日期。
- **下班小结：**回顾你当天计划要做的事，指出尚未完成的部分，并整理出明天的三件优先事项。
- **日历整理：**标记重复预订、没有议程的会议和没有间隙的背靠背会议，然后提出修正建议。

**2. 沟通流转：**让你的收件箱与消息无需持续人工分类也能顺畅流转。

- **按固定节奏进行收件箱优先级排序：**只呈现需要你回复或决策的消息，其余按类别归组，并突出紧急事项。
- **用你的语气回复：**Autopilot 以你的语气起草消息供你批准，并在你委派的范围内以它自己的身份回复（署名 Autopilot）。
- **跟进追踪：**识别未回复的讨论串、被遗漏的请求与未兑现的承诺，然后直接以你的 Autopilot 的身份催促负责人，使请求的归属清晰明确。

**3. 推进工作：**跨会议、消息与任务，把工作推动到完成。

- **文档准备：**主动准备定期文档，例如按触发条件或日程生成的会前阅读材料或统计报告。
- **多步骤工作流：**管理可重复的流程，例如端到端地分类升级事项与协调评审。
- **跨团队协调：**引入合适的人员、共享上下文，让工作无需人工编排也能持续推进。

因为每个 Autopilot 都有自己的身份，它还能做到普通工具做不到的事。以下是三个例子：

- **Autopilot 自己的 Outlook 邮箱与 Teams 身份：**其他员工可以直接给 Autopilot 发邮件、@ 它或与它聊天。例如，一位同事可以发消息说「问问 Eileen 的 Autopilot，了解最新进展」，Autopilot 无需经过发起人转达即可直接回答。
- **在员工不在办公室时代班：**Autopilot 留在讨论串中，在委派范围内回答常规问题。
- **作为参会者加入会议：**Autopilot 以自己的身份参会、做笔记，或在站会上代表发起人汇报进展。

## 为个人智能体时代做准备

向微软更多员工部署 Autopilot，标志着个人智能体开始成为我们整个公司工作方式的一部分。这也是每个企业未来图景的一次预演。

随着个人智能体成为企业系统中的常规参与者，组织不仅需要管理它们能做什么，还需要管理谁是它们的发起人、如何为它们的访问权限划定边界、如何审计它们的工作，以及它们在使命结束时如何离开环境。

[我们的 Customer Zero 经验](https://www.microsoft.com/insidetrack/blog/customer-zero/)可以让你提前了解扩大覆盖范围所伴随的决策。请把这看作我们的 Autopilot 操作手册的头几页。我们会一边写一边继续分享，包括一份将于 2027 年初发布的部署指南。

### 关键要点

在为你自己的环境中的始终在线个人智能体做准备时，请记住以下行动：

- **为每个个人智能体指定一位人类发起人**和明确的业务用途。
- **把模板治理**与每个运行中智能体实例的生命周期分开。
- **从最小权限访问起步**，仅在场景需要时才扩大。
- 在扩大规模之前，**协调** AI、身份、数据、安全、服务与财务管理员。
- 在扩大规模之前**模拟身份数量**。为每位员工一个智能体身份对你的目录、邮箱、存储与协作服务意味着什么做好规划。
- **做好规划**，覆盖开通、闲置评审、发起人变更、封禁、恢复与注销。
- **利用试点**来确定哪些管控属于产品、哪些需要组织层面的专门政策。

### 试试看

- 了解 Microsoft Frontier program，获取 Autopilot 及其他早期 Copilot 功能的访问信息。[立即开始。](https://www.microsoft.com/en-us/microsoft-365-copilot/frontier-program?OCID=InsideTrack_Product_10953)

### 相关链接

- [了解我们如何在 Microsoft 365 Copilot、Copilot Studio 和 Foundry 中支持智能体创建。](https://www.microsoft.com/insidetrack/blog/our-customer-zero-guide-enabling-agent-creation-across-microsoft-365-copilot-copilot-studio-and-foundry/)
- [通过这份 Inside Track 操作手册，了解我们在微软治理与管理 AI 智能体的方式。](https://www.microsoft.com/insidetrack/blog/implementing-agent-365-how-were-governing-and-managing-ai-agents-at-microsoft/)
- [了解 Copilot Cowork 如何改变我们在微软的工作方式。](https://www.microsoft.com/insidetrack/blog/from-ai-assistant-to-capable-teammate-how-copilot-cowork-is-changing-the-way-we-work-at-microsoft/)
- [了解 AI 智能体如何重塑微软的网络运维。](https://www.microsoft.com/insidetrack/blog/from-alerts-to-action-how-ai-agents-are-reshaping-network-operations-at-microsoft/)
- [阅读我们如何借助 Autonet AI Agent，把微软的网络配置管理变成一场对话。](https://www.microsoft.com/insidetrack/blog/turning-network-configuration-management-into-a-conversation-at-microsoft-with-autonet-ai-agent/)
- [了解我们如何借助 Smart DRI Agent，在微软实现工程运维自动化。](https://www.microsoft.com/insidetrack/blog/automating-engineering-operations-at-microsoft-with-a-smart-dri-agent/)
