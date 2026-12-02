---
title: "预览中的 Copilot Autopilot 与 Frontier 中的 Workspaces"
linkTitle: "Autopilot 预览与治理缺口"
date: 2026-11-21
originalTitle: "Copilot Autopilot in preview and Workspaces in Frontier"
sourceUrl: "https://maxime.hiez.ca/en/blog/2026-11-21-copilot-autopilot-workspaces-frontier/"
altUrls: []
author: "Maxime Hiez"
publisher: "Maxime Hiez"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-11-30
tags: [安全, 开放与价格]
products: [microsoft-autopilot]
---

{{< source-info >}}

**收录说明**：微软 365 顾问 Maxime Hiez 的个人博客文章，对照 Tech Community 博文、Ignite 2026 Book of News 与 Microsoft Learn 写成。直接下载；删去了文末的标签与分享区块，题图收入 images/。文章后半部分讲 Workspaces（Copilot Notebooks 的新名），摘要只写 Autopilot 相关部分。

**内容摘要**：文章称 Autopilot 是在云端持续运行的常驻 Copilot 智能体，预览仅限 Frontier 计划，首批面向美国符合条件的客户、针对英语优化，默认关闭，按 Copilot Credits 用量计费，另需 Microsoft 365 Copilot 许可；未公布 Autopilot 专属价格，唯一参照为 1 个 Copilot Credit 值 0.01 美元。每人可有一个 Autopilot，拥有自己的 Entra 身份、记忆、邮箱、日历与工作站；开通须依次完成 Frontier 加入、许可、支出策略与在管理中心激活 Autopilot（Frontier），只开 Frontier 并不足够，额度用完时 Autopilot 会无提示地停止工作。作者列出本版缺失的管控：Autopilot 对话不在 eDiscovery、保留与法律保留范围内，也不出现在 DSPM for AI 与活动浏览器中；记忆无法关闭，管理员只能导出、不能删除；没有自动复核操作的设置；面向全部用户的条件访问策略不覆盖智能体用户。作者还指出一处来源分歧：微软博客与 Book of News 称可在群聊与频道中提及同事的 Autopilot，Learn 文档只写与负责人的私人一对一对话，该点在 Learn 定稿前未有定论。

**保留理由**：独立指出 Autopilot 预览版治理缺口与 Teams 场景的来源分歧，缺失管控清单比已收的启用核查文更完整；Workspaces 部分与 Autopilot 无关，未收入摘要。

---

预览中的 Copilot Autopilot 与 Frontier 中的 Workspaces

![预览中的 Copilot Autopilot 与 Frontier 中的 Workspaces](images/img-01-thumbnail.webp)

##### 引言

微软推出了 *Autopilot*，一个在云中持续工作的常驻 *Copilot* 智能体；与此同时，*Copilot Notebooks* 的新名字 *Copilot Workspaces* 也获得了新功能。Autopilot 是预览版，仅限 *Frontier* 计划，最先在美国提供、针对英语优化、默认关闭，并在 Copilot 许可之外按 *Copilot Credits* 计费。

关于 Copilot 的定价模式与 credits，见[这篇文章](https://maxime.hiez.ca/en/blog/2026-10-05-copilot-pricing-model-evolution-credits)。

##### Autopilot：要求、计费与激活

每个人可以有一个 Autopilot，拥有自己的 *Microsoft Entra* 身份、记忆、邮箱、日历和工作站。访问要求层层叠加：

- Frontier：用户必须加入该计划，入口为 *Copilot* > *设置* > *Copilot Frontier*。
- 许可：负责人需要 *Microsoft 365 Copilot* 许可，而该许可不含 Autopilot 的使用。
- 计费：按用量计费（pay-as-you-go）和支出策略覆盖 Autopilot，以 Copilot Credits 计价。
- 激活：在 *Microsoft 365 管理中心* 的 *智能体* > *所有智能体* 下开启 *Autopilot (Frontier)* 智能体。
- 安全：需要审核日志、隔离执行（*Microsoft Intune Plan 1* 或 *Microsoft 365 E3*）以及 *Entra Agent ID*。

没有任何单一步骤足够：只开启 Frontier 并不会让 Autopilot 可用。如果用户不在支出策略覆盖范围内，或者 credits 已用完，Autopilot 会在不显示任何说明的情况下停止工作。微软没有公布 Autopilot 专属价格；唯一的参照是上面链接的文章：1 个 Copilot credit 值 0.01 美元。

**提示**

初始可用范围限于美国部分符合条件的 Frontier 客户，新的 Frontier 租户会逐步跟进。微软尚未公布正式可用（general availability）日期，Learn 页面为预览文档，可能变更。

##### Autopilot：管理员看到什么、控制什么

调控手段是有的：*Autopilot (Frontier)* 中的 *实例* 列表显示组织内已创建的 Autopilot，激活、支出策略和 AI 提供程序设置仍由管理员掌控。
但可见性只是部分的。Autopilot 以自己身份做的事，比如给同事发一条 Teams 消息，会以其名称出现在统一审核日志中。以所有者名义进行的文件和邮件读取则记在所有者名下，没有智能体标识，日志也不保证记录完整。Autopilot 不会扩大用户对 Microsoft 365 数据的访问范围。

本版本缺少若干管控：

- Autopilot 对话不在 *eDiscovery*、保留和法律保留的范围内，也不出现在 *DSPM for AI* 或 *活动浏览器* 中。
- 记忆无法关闭，Copilot 的个性化设置对它不适用，管理员可以导出但不能删除。
- 没有任何管理员或用户设置可用于自动复核操作。
- 面向 *所有用户* 的条件访问策略不包含智能体用户。

停止一个 Autopilot 不是立刻生效的：把用户移出激活范围并不会删除已存在的实例。你还必须把用户移出支出策略，然后阻止或删除该实例。阻止可能需要约一小时才能到达 Autopilot，而以所有者名义进行的工作可能持续更久。微软建议不要为受法律保留或严格保留要求约束的用户开启 Autopilot。

在 Teams 方面，各来源说法不一。微软博客和 *Ignite 2026 Book of News* 谈到群聊和频道，你可以在其中提及或呼叫同事的 Autopilot；Learn 只描述了与负责人的私密一对一对话，并说明 Teams 中的 *@Copilot* 是另一回事。在 Learn 定稿之前，这一点尚无定论。

##### Copilot Workspaces：Notebooks 的新名字

现有笔记本会自动变成工作区。*Workspaces* 面向群体工作，*Projects* 则涵盖个人工作。无需管理员操作。

2026 年 11 月 18 日发布的条目 *MC1559638* 和 *MC1559632* 增加了活动信息流、推荐工作区、团队在线状态、群组所有权、把 Project 添加为参考文件的能力，以及工作区记忆。由于这些条目是在消息中心的一份副本中读到的，下列日期在对外传达之前必须在管理中心确认。

我们查阅的所有来源都没有提到 Workspaces 专属的许可或价格。

|  | Autopilot | Workspaces | Workspaces 记忆 |
| --- | --- | --- | --- |
| 状态 | Frontier 预览 | 先 Frontier，后正式可用 | 公开预览 |
| 时间 | 自 2026 年 11 月 17 日起逐步推出 | 预计 2026 年 12 月正式可用 | 预计自 2026 年 12 月起、至 2027 年初正式可用 |

##### 结论

Autopilot 不会意外被部署：需要三个步骤、一份 credit 预算和一份 Copilot 许可。真正的问题在于缺了什么：eDiscovery、保留、既不能关闭也不能删除的记忆、不完整的审计。让一小群不受法律保留约束的用户做试点是合理的，前提是支出策略设有上限。用于生产环境，最好等正式可用以及能把 Teams 问题定下来的文档。至于 Workspaces，无需采取行动，但微软建议告知用户新的记忆行为。

##### 来源

[Microsoft - Techcommunity](https://techcommunity.microsoft.com/t5/microsoft-copilot-blog/autopilot-meet-your-trusted-personal-teammate/ba-p/4572611)

[Microsoft Learn - Autopilot (Frontier) 概览](https://learn.microsoft.com/en-us/copilot/autopilot/overview)

[Microsoft Learn - Autopilot (Frontier) 要求](https://learn.microsoft.com/en-us/copilot/autopilot/requirements)

[Microsoft Learn - 为组织配置 Autopilot (Frontier)](https://learn.microsoft.com/en-us/copilot/autopilot/admin-configure)

[Microsoft Learn - 使用 Autopilot (Frontier)](https://learn.microsoft.com/en-us/copilot/autopilot/using)

[Microsoft Learn - Microsoft Frontier 计划入门](https://learn.microsoft.com/en-us/microsoft-365/admin/manage/get-started-frontier)

[Microsoft - Ignite 2026 Book of News](https://news.microsoft.com/events/ignite/2026/book-of-news)
