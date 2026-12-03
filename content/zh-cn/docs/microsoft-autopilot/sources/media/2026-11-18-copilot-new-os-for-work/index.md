---
title: "Ars Technica：Copilot 是“工作的新操作系统”，Office 搬进其中"
linkTitle: "Ars Technica 11-18"
date: 2026-11-18
originalTitle: "Copilot is “the new OS for work,” and now Office runs inside of it"
sourceUrl: "https://arstechnica.com/gadgets/2026/11/microsoft-calls-copilot-the-new-os-for-work-at-ignite-keynote/"
author: "Nick Indge"
publisher: "Ars Technica"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-02
tags: [发布, 安全]
products: [microsoft-autopilot]
updatedAt: "2026-11-18"
dateNote: "页面显示的发表时间为 11 月 17 日（美国时间），元数据 datePublished 为 2026-11-18；日期取元数据。同日 14:00 有过一次修改。"
---

{{< source-info >}}

**收录说明**：Ars Technica 记者 Nick Indge 在 Ignite 2026 主题演讲现场的报道。直接下载，取全文（浏览器标识；curl 默认标识返回 403，此前数轮因屏蔽未能取文，本轮确认已可直接取文）；删去了网站导航、订阅提示、作者署名行、评论数与文末作者简介，五张配图已本地化。文中称 Autopilot 最终定价尚未公布，此说法发表于 11 月 18 日，此后微软许可指南已公布 Autopilot 定价（本仓库 11 月 28 日已收 Copilot Credits Guide）。全文还写 Office in Copilot、Microsoft IQ、Workspaces 与 Agent 365，Autopilot 是其中一部分；窗口外回填（发表于 11 月 18 日，此前因原站屏蔽未能取文）。

**内容摘要**：纳德拉在 Ignite 主题演讲上宣布 Word、Excel 与 PowerPoint 在 Copilot 内正式可用，并称 Copilot 是“工作的新操作系统”；Autopilot 被描述为微软的常驻个人生产力智能体，可被授予整块职责而非单个任务，能跨邮件与日历工作，按 Copilot Credits 用量计费。文中写道，纳德拉承认“从定义上说，你无法信任”这类技术，解决办法是把“智能的供给”与授予的权限在架构上分开；每个 Autopilot 有独立身份，管理员可限制或封禁其权限，活动记入日志，部分操作前会请求人工批准。作者指出，护栏的有效性仍有待证明，企业需要决定授予智能体多大的自主权。文末还提到微软承认 Agent 365 业务分析中的工时节省估算是模型推算而非直接测量，以及纳德拉对上周全球服务中断的简短回应。

**保留理由**：首家主流科技媒体对 Ignite 主题演讲的一手报道，提供了已收官方资料中没有的内容：纳德拉关于无法信任 AI 技术的原话、Althoff 关于 Copilot 与 Claude、ChatGPT 比较的引语，以及作者对护栏有效性尚未得到证明的独立观察。

---

Copilot 是「工作的新操作系统」，Office 如今在其中运行

Word、Excel 和 PowerPoint 如今都已进入 Copilot；常驻智能体（always-on agents）即将到来。

![](images/img-01.png)

\*

\* 仅限订阅者

在 Ignite 大会上发表主题演讲时，微软 CEO Satya Nadella 阐述了公司对新的「前沿（frontier）生态系统」的愿景，并于周二宣布 Word、Excel 和 PowerPoint 在 Copilot 内正式可用，他称 Copilot 是「工作的新操作系统」。

[![一幅图展示了新的微软前沿生态系统的构成](images/img-02.png)](https://cdn.arstechnica.net/wp-content/uploads/2026/11/MS_New_Ecosystem_Stack_AI.png)

这一宣布彻底颠覆了我们以往使用软件的方式。过去，Word 这样的应用才是主角，[Clippy 助手](https://en.wikipedia.org/wiki/Office_Assistant)只是帮你使用它的助手；而微软设想，新的 Copilot 集成将由智能体来主导，软件包则坐在副驾驶的位置上。应用将成为智能体工作的插件组件，背后是组织知识层，从邮件、会议、日历、聊天和文件中汲取上下文。用户现在可以直接在 Copilot 中创建文档、电子表格和演示文稿，生成的文件仍可在各自的 Office 应用中编辑。

此次发布是朝着[公司于 9 月首次宣布的 Copilot 改版](https://blogs.microsoft.com/blog/2026/09/25/introducing-the-new-copilot-with-home-code-and-autopilot/)迈出的重要一步。用 Nadella 的话说，该愿景的部分内容如今已「正式可用（generally available）」，自主智能体和新的治理工具也随之到来。

## 一切都与智能体有关

据微软介绍，Copilot Autopilot（不要与 Windows Autopilot 混淆）是「个人生产力的持久、主动智能体（persistent, proactive agent for personal productivity）」。简而言之，Autopilot 是一种基于云的自主 AI 智能体，用户可以向它授予职责，而不只是单个任务。Autopilot 可以获得授权，跨邮件和日历等服务工作，完成作为其职责一部分而分配给它的任务。Autopilot 将通过 Copilot Credits 按用量计费，但在正式可用之前，最终定价尚未公布。

在主题演讲上同时宣布正式可用的还有 [Microsoft IQ](https://www.microsoft.com/en-us/ai/microsoft-iq)，这是一个智能平台，内含 [Work IQ](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/)，一个帮助智能体理解公司的沟通、关系和正在进行的工作的上下文层。Nadella 称 Work IQ 可能是公司最有价值的数据库：「它深入理解人、人与人之间的关系，以及构成工作全部肌理的邮件、会议、聊天和项目。」至于企业是否希望自主智能体访问内部文档和消息数据，则要由各自的内部 IT 审查来决定。

Copilot Workspaces 是一个协作环境，目前通过微软的 Frontier 早期访问计划（Frontier early-access program）提供，不过很快将能够把个人的 Autopilot 智能体带入 Workspaces。Nadella 在主题演讲开始时说：「到目前为止，AI 交互大多是单人模式。Workspaces 让它成为真正的多人体验，人们和智能体朝着共同目标努力，共享上下文。」

## 治理重于信任

信任是微软新前沿生态系统的第三大支柱，Nadella 在演讲中不断回到这个话题，而且方式可能出乎一些人的意料。「我们发现自己处在一个难以实现对齐的境地。对这些模型的机理理解也是难以企及的。问题是：你怎么能信任所有这些强大的技术？现实是，按定义，你不能，」他说。

与「AI 是魔法」式的企业宣传常态不同，Nadella 承认，AI 思维过程的内部运作仍然难以理解，而且无论其答案是否准确，模型都不能被信任来自我治理。Nadella 将解决办法描述为一项「架构上的必然要求：把智能的供给与授予它的权限分开」。微软表示，每个 Autopilot 智能体将拥有唯一 ID，管理员可以限制其权限或将其完全封禁。所有智能体活动都会记录在日志中以供人工审查，Autopilot 可以在执行某些操作前请求人工批准。

[![Satya Nadella 向观众讲述前沿生态系统的三大支柱](images/img-03.png)](https://cdn.arstechnica.net/wp-content/uploads/2026/11/Screenshot_20261117_121339.png)

据称，人类雄心、智能与信任是前沿生态系统的三大支柱。

据称，人类雄心、智能与信任是前沿生态系统的三大支柱。

承诺的智能体控制措施，以及承认 AI 系统并非总是可以信任，都是有意义的，但微软要求企业和用户转而信任公司自身的护栏，尽管这些护栏在防范错误、失控行为或数据泄露方面的有效性仍有待证明。在微软看来，解决不可信智能的办法不是让 AI 智能体变得可信，而是控制它们被允许做的事情。企业需要决定向智能体授予多大的自主权。

除了护栏，微软还宣布了它所称的「[AI 透明度倡议（AI Transparency Initiative）](https://news.microsoft.com/source/2026/11/17/microsoft-and-organizations-across-industries-launch-ai-transparency-initiative-to-strengthen-enterprise-trust-in-ai-models-and-agents/)」。该倡议已与包括 Adobe 和 MasterCard 在内的 40 多家大公司合作，制定开放的、全行业通用的 AI 治理与安全标准。Nadella 将该倡议描述为行业「帮助建立开放标准，使 AI 更安全、更透明、更易获得」的一种方式。

[![Ignite 上展示的微软 AI 透明度倡议一瞥](images/img-04.png)](https://cdn.arstechnica.net/wp-content/uploads/2026/11/MS_Ignite_Transparency_Initiative.png)

## 关注并衡量 token 花费

除了其他已宣布的新增内容，微软还宣布扩展 [Agent 365](https://www.microsoft.com/en-us/microsoft-agent-365) 的功能，这是其现有的、用于在企业环境中管理 AI 智能体的控制平面。新的智能体「警长（agent sheriff）」把现有的身份、安全与管理系统扩展到 AI 智能体。微软将目标描述为提供「堆栈每一层的可观测性」。Agent 365 对智能体行为提供治理控制，用微软的话说就是「执行上自主，但受约束并受监督」。

Agent 365 还带来了 [Agent 365 Business Analytics](https://techcommunity.microsoft.com/blog/ai-finops-blog/introducing-microsoft-agent-365-business-analytics-turn-ai-investment-into-busin/4574149)：「你可以简单地把它看作 AI 使用的 ERP 系统。你可以清楚地看到是什么在推动开销，并把开销与驱动业务价值的结果联系起来，」Nadella 说。客户将能够看到与 AI token 花费相关的实际成本，并将这些指标与已完成工作的价值进行比较。微软承认，获得协助的[工时估算是通过模型推算的](https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/whats-new-in-copilot-cowork-at-ignite-2026/4572242)，而不是对可能节省的时间的直接测量。微软做出这一让步颇具意味，因为企业正在评估 AI 实施是否会带来投资回报，但据微软商业业务 CEO Judson Althoff 称，「用 Claude 或 ChatGPT 能做的任何事，用 Copilot 都能做得更好，[而且更便宜](https://www.microsoft.com/en-us/copilot/blog/2026/11/16/what-ai-at-work-really-costs/)。」

## 房间里的服务中断

Nadella 只是简短地提及了[上周的服务中断](https://arstechnica.com/gadgets/2026/11/microsoft-details-how-three-problems-combined-for-a-global-outage/)，那次中断影响了全球用户对 Exchange Online 和 Teams 等服务的访问。「上周提醒了我们，数字基础设施作为世界的拨号音是多么关键，」他说。「我们知道你们对我们的服务寄予信任，并极其严肃地对待这份责任，在此背景下，我知道我们还有工作要做。」

[![微软的社区优先 AI 基础设施计划](images/img-05.png)](https://cdn.arstechnica.net/wp-content/uploads/2026/11/MS_Ignite_Our_Community_First_AI_Plan.png)

一些宏大的承诺。

一些宏大的承诺。

这番表态就是房间里的大象所得到的全部时间，但微软似乎确实承认了公众对数据中心项目日益增长的担忧，着重介绍了此前已讨论过的「[社区优先 AI 基础设施计划（community-first AI infrastructure plan）](https://blogs.microsoft.com/on-the-issues/2026/01/13/community-first-ai-infrastructure/)」。在一场要求组织向软件智能体授予更多自主权的演讲中，这并不令人意外，而此时微软现有的基础设施正受到越来越多的审视。

Nick Indge 是 Ars Technica 的高级技术记者（Senior Technology Reporter），报道硬件、嵌入式系统和自托管基础设施。他曾是一名安全调查员，后转为技术写作者，致力于帮助读者摆脱订阅陷阱、重新掌控自己的数字生活。他与家人和一只傻乎乎的哈士奇住在芝加哥地区（Chicagoland）。
