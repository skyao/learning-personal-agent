---
title: "在 ChatGPT 工作区中管理 dots"
linkTitle: "帮助：工作区管理"
date: 2026-11-05
originalTitle: "Managing dots in ChatGPT workspaces"
sourceUrl: "https://help.openai.com/en/articles/20001554-manage-dots-in-chatgpt-workspaces"
publisher: "OpenAI 帮助中心"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-10
updatedAt: 2026-12-10
dateNote: "2026-11-30 直接下载原文（此前 help.openai.com 对自动访问返回 403，本轮可直接下载）；页面显示「Updated: 9 days ago」，据此推算更新日期约为 2026-11-21。2026-11-30 发现原文更新：（1）新增个人 dot 管理：工作区所有者与管理员可查看全部个人 dot（创建者、启用或暂停状态、已保存费用档位、服务账号身份或 dot ID、Slack 连接状态），可暂停或恢复单个 dot，管理员暂停时停止计费、恢复后继续计费，可删除个人 dot，删除后暂停计费；（2）新增用量与审计：工作区分析展示活跃 dot 用户总数与已启用 dot 数，审计日志记录暂停、恢复、删除等管理操作；（3）启用流程新增 Agent Security 策略要求（审批策略须含 on-request，审批人须含 auto-review）；（4）管理员预览截至 2026-11-18，之后默认开放（管理员可退出）；（5）移除成员访问的流程扩写：撤销全部授权会隐藏并暂停 dot、标记为停用，恢复权限回到此前暂停状态，撤销时停止计费、恢复后继续计费，并新增离职检查清单；（6）权限表改写：「Use dots (Beta)」改为「Use dots」，Slack 权限改为仅 Slack；（7）云端计算机新增 Agent security 网站允许与屏蔽列表适用 dot 云端浏览器，更广的网络策略支持仍在开发中；（8）新增「Residency and data controls」一节。旧版依据 2026-10-27 的 Internet Archive 快照直接翻译、无 original.md 存档，本次比对以旧版译文为准。另注：11-10 轮次收录的 What's new 称 Enterprise「11-18 起计费」，与 20001530 现文「免费至 2027-01-13、2027-01-14 起计费」不一致，收录以官方帮助文章现文为准。2026-12-01 发现原文更新：删除两处「saved cost tier」——个人 dot 清单不再列出已保存费用档位，审计日志不再记录费用档位变更；页面显示「Updated: 7 hours ago」，据此推算更新日期约为 2026-12-01。2026-12-10 发现原文更新：删除管理员预览期（截至 2026-11-18、预览期默认关闭、之后默认开放、管理员可在预览期启用、转换前后复查权限）的整段时限表述，权限表「Use dots」说明改为「Allows members to use dots in this workspace」，并写明其余权限仅适用于已有 dots 访问权限的成员、启用访问不会自动为成员创建 dots、每位成员自行设置自己的 dot；页面标题由「Manage dots in ChatGPT workspaces」改为「Managing dots in ChatGPT workspaces」。页面显示「Updated: 11 hours ago」，据此推算更新日期约为 2026-12-10。旧译文已删除，已重新翻译"
tags: [开放与价格]
products: [dots]
---

{{< source-info >}}

**收录说明**：帮助中心文章会持续更新，本页对应 2026-12-10 直接下载的版本（页面显示「Updated: 11 hours ago」）。2026-12-10 原文更新后旧译文已删除，已重新翻译，原文全文存于本目录的 original.md，网站上不显示。设置项名称保留英文原文，以便与界面对照。

**内容摘要**：面向 ChatGPT Enterprise、Edu 与 Healthcare 工作区所有者，说明 dots 的管理设置（推理驻留在阿联酋的工作区不可用）。成员能否使用由工作区默认值或自定义角色中的「Use dots」权限决定，启用访问不会自动创建 dot，由成员自行设置；Slack、本地计算机访问（Enterprise 默认关闭）和自定义规则（Enterprise 默认关闭）各有单独权限，且启用还须满足 Agent Security 策略要求（审批策略含 on-request、审批人含 auto-review）；2026-12-10 的更新已删除管理员预览时限表述，改为其余权限仅适用于已有 dots 访问权限的成员、每位成员自行设置自己的 dot。新增的个人 dot 管理允许工作区所有者与管理员查看全部个人 dot、暂停或恢复单个 dot、删除个人 dot，管理员暂停、删除与撤销成员访问时停止计费，恢复后继续计费。工作区分析展示活跃 dot 用户总数与已启用 dot 数，审计日志记录暂停、恢复、删除等管理操作；移除成员访问时要检查所有授予过权限的角色，并按离职清单复查应用、网站登录、本地计算机与 Slack 身份。Enterprise 的模型控制不适用于 dots，发布时 Enterprise 不支持通过 iMessage、RCS 或 WhatsApp 发手机消息。2026-12-01 的原文更新删除了两处「已保存费用档位」：个人 dot 清单不再列出该项，审计日志也不再记录费用档位变更。

**保留理由**：这篇给出 Enterprise 下 dots 各项权限的名称、默认状态、计费启停规则与审计方式，设置项保留了英文原文，可以直接和管理界面对照；个人 dot 管理与用量审计是 2026-11-30 更新新增、旧版没有的内容。

---

了解如何为你符合条件的 ChatGPT 工作区管理 dots 访问权限、个人 dots、计算机功能、已连接的应用和消息传递。

更新于：11 小时前

## 概述

### 工作区控制

工作区所有者可以控制谁能使用 dots，以及他们可以使用哪些功能。这些设置适用于符合条件的 ChatGPT Enterprise、Edu 和 Healthcare 工作区。没有单独的管理员设置可以关闭主动研究（proactive research）。对于推理驻留（inference residency）位于 UAE 的工作区，dots 不可用。

## 访问与权限

### 为成员启用 dots

为工作区设置权限，或使用自定义角色（custom roles）为特定成员或群组提供不同的访问权限。dots 还需要兼容的 [Agent Security 策略](https://learn.chatgpt.com/docs/enterprise/agent-security)。请让你的工作区安全管理员查看 Admin Console > Agent Security > Global > Requirements。允许的审批策略（Allowed approval policies）必须包含 on-request，允许的审批审核者（Allowed approval reviewers）必须包含 [auto-review](https://learn.chatgpt.com/docs/sandboxing/auto-review)。保存更改之前，保留你其他允许的值和现有默认值，并检查其他已保存的策略是否存在冲突。

1. 打开 **Workspace settings > Permissions & roles**。
2. 选择 **Permissions**，然后选择 **Workspace** **default**。
3. 打开 **Workspace capabilities**。
4. 找到 **Use** **dots**，然后查看下面的 dots 权限和计算机功能。
5. 保存你的设置。查看适用于你想启用的成员的任何自定义角色。

启用访问不会自动为成员创建 dots。每位成员设置自己的 dot。下面的其他权限仅适用于已有 dots 访问权限的成员。

### dots 权限

| **设置** | **它控制什么** |
| --- | --- |
| **Use dots** | 允许成员在此工作区中使用 dots。 |
| Permission to add dots to Slack | 允许 dot 在可用的情况下加入受支持的 Slack 工作区，并以自己的身份发帖。权限启用后，成员必须完成设置。 |
| **Allow local computer access** | 允许 dot 使用成员的本地文件，并在其计算机上运行命令。成员还必须连接其计算机、保持计算机在线，并保持 ChatGPT 应用打开。Enterprise 默认关闭。 |
| **Use custom rules for dots** | 允许成员添加或编辑指导其 dot 的操作与确认的规则。Enterprise 默认关闭。 |

在 Codex 或 ChatGPT Work 策略以特定操作系统为目标的工作区中，本地计算机访问不可用。当相关云端功能启用时，dots 仍可在其云端计算机上工作。

当自定义规则不可用时，默认操作规则仍然适用。自定义规则不能凌驾于内置安全防护（built-in safeguards）之上，禁用自定义规则也不会使每个操作都需要审批。

## 云端计算机与密码管理器

### 云端计算机设置

在 **Workspace capabilities** 下，在 **Cloud computer capabilities** 中找到三项云端控制。**Use password manager** 作为一项单独的控制出现。

| **设置** | **它控制什么** |
| --- | --- |
| **Cloud browser use** | 允许 dots 和 Work Cloud 任务使用浏览器打开网站并与之交互。 |
| **Cloud network access** | 允许 dots 和 Work Cloud 任务在云端计算机上运行的代码和 shell 命令访问互联网。 |
| **Cloud computer use** | 允许 dots 和 Work Cloud 任务与云端计算机上的桌面和应用程序交互。 |
| **Use password manager** | 允许成员将密码管理器与 dots 和 Work Cloud 一起使用。此设置与 Cloud browser use 分开。 |

这些控制适用于 dots 和 Work Cloud 中的任务。即使 Work 或 Work Cloud 已禁用，它们也适用于 dots。浏览器和网络访问的现有工作区默认值和自定义角色设置会延续下来。Agent security 中的网站允许与屏蔽列表适用于 dot 的云端浏览器。将 Agent security 更广泛的网络策略应用于 dot 云端任务的支持仍在开发中。

dot 的云端计算机不会自动继承成员的本地 VPN、浏览器登录状态或设备策略。访问某个网站也可能要求成员在云端计算机上登录。

## 已连接的应用

### 应用访问与审批

启用 dots 并不授予对每个应用或网站的访问权限。成员已在 ChatGPT 中使用的受支持应用连接可能可供其 dot 使用。

- 插件控制（Plugin controls）决定哪些应用可用，以及它们可以执行哪些操作。
- 应用权限（App permissions）决定应用操作何时需要审批。
- 每个已连接服务的授权也会限制 dot 可以访问或执行的内容。

将这些设置与 dots 访问分开查看。有关设置详情，请参阅[管理应用功能](https://learn.chatgpt.com/docs/enterprise/apps-and-connectors#step-2-manage-capabilities)。

## 消息传递

### 允许 dots 使用 Slack

在启用了所需权限的情况下，成员可以将自己的 dots 连接到 Slack。打开该权限不会安装 Slack 应用，也不会连接成员的 dot。

对于 Slack，必须为成员同时启用使用 dots 的权限和将 dots 添加到 Slack 的权限。如果 Slack 工作区要求应用审批，Slack 工作区所有者或应用管理员必须批准安装和权限。然后，每位成员完成其 dot 的 Slack 设置。

只有 dot 的所有者才能指挥它。其他人的私信或提及不会为该 dot 启动工作。当 dot 在频道中发帖时，其他频道成员可以看到它的消息。

Enterprise 不支持通过 iMessage、RCS 或 WhatsApp 进行手机消息传递。

## 管理个人 dots

工作区所有者和管理员可以查看在其工作区中创建的全部个人 dots。每个 dot 的详情包括其创建者、启用或暂停状态，以及服务账号身份或 dot ID。清单还显示 Slack 连接状态。在显示已连接计算机列表的情况下，该列表并不表明那些计算机当前是否在线。

### 暂停和恢复个人 dot

工作区所有者和管理员可以暂停或恢复个人 dot。当管理员暂停某个 dot 时，其所有者在管理员解除该暂停之前无法恢复它。

恢复某个 dot 会恢复其所有者之前的暂停状态。如果所有者已经暂停了它，该 dot 会保持暂停，直到所有者恢复它。在 dot 计费适用的情况下，管理员暂停会停止对该 dot 的计费；当 dot 返回启用状态时，计费恢复。

暂停 dot 不会删除其存储的信息，也不会撤销已完成的操作。单独的 Work 或 Codex 任务以及独立安排的任务可能继续。需要时，单独查看并停止那些任务。

这些针对单个 dot 的管理控制适用于个人 dots。连接状态仅供参考；它不提供撤销 Slack 或已连接计算机访问权限的控制。不包括共享 dot 的管理。

## 删除个人 dot

工作区所有者可以删除个人 dot。删除会将其从工作区清单中移除，并暂停对该 dot 的计费。删除完成后，成员可以在其有访问权限的情况下创建一个新 dot。替代的 dot 不会恢复已删除 dot 的上下文。移除成员或取消其配置（deprovisioning）会撤销其访问权限，但不会自动删除其 dot。如果工作区所有者无法删除前成员的 dot，请联系 Support。

删除 dot 会启动对其自身信息的删除；它不会删除单独存储的文件或对话。详情请参阅 [dots 隐私、安全与安保常见问题](https://help.openai.com/articles/20001529)。

## 查看用量与管理员活动

工作区分析显示活跃 dot 用户总数和已启用 dot 的数量。已启用的 dots 是未暂停的 dots；已启用 dot 的数量不同于活跃用户数量。对于日活跃用户（daily active users，DAU），成员必须在当天至少向其 dot 发送一条消息。没有用户消息的后台工作不计入。

工作区审计日志记录管理员操作，包括暂停、恢复、删除和管理操作。要调查管理员暂停，请使用 dot 详情中显示的 dot ID 查找匹配的审计事件。有关经授权访问工作区合规日志的信息，请参阅[面向 Enterprise 和 Edu 的 OpenAI 合规平台](https://help.openai.com/articles/9261474)。

## 管理访问

### 移除成员对 dots 的访问权限

要移除成员的访问权限，请查看工作区默认值中的 **Use dots** 以及直接分配给该成员或通过群组分配的所有角色，然后移除每一项适用的授权。即使另一个角色已关闭该权限，授予访问权限的角色仍可允许该成员使用 dots。

移除每一项适用的 dots 授权会向该成员隐藏该 dot、暂停它，并将其标记为停用。停用的 dots 被排除在当前清单筛选之外。成员在权限恢复之前无法恢复它。恢复权限会使其返回之前的暂停状态。在 dot 计费适用的情况下，撤销会停止计费，启用状态的 dot 会在访问恢复后恢复计费。移除访问权限不会删除该 dot 的信息。

应用授权和网站会话是单独管理的。有关查看成员角色和权限的帮助，请参阅[在 ChatGPT 中通过基于角色的访问控制管理功能访问](https://help.openai.com/articles/11750701)。

离职处理（Offboarding）需要单独查看该成员的连接、工作和数据：

- 查看应用和插件、网站登录、本地计算机，以及该 dot 的 Slack 身份。停用该身份不会撤销通过该成员已连接的 Slack 账号的访问。
- 检查可见的活跃任务、安排，以及委托的 Work 或 Codex 任务。决定哪些需要停止或转移。
- 将 dot 上下文的删除与存储在其他位置的文件和任务分开查看。

成员可以为自己的 dots 使用 Pause、Activity 和 Scheduled。工作区管理员不会获得对那些个人视图的访问权限。如果该成员无法联系，移除访问权限或删除 dot 并不能确认所有委托或安排的工作已经停止。

Support 可以说明可用的控制，但无法操作工作区 dots，也无法独立核实哪些工作已经停止或仍在进行。

### 工作区模型设置

Enterprise 模型控制和默认模型设置不适用于 dots。

## 驻留与数据控制

dots 访问与工作区数据控制是分开的。有关受支持的 dot 地区以及存储和推理驻留的范围，请参阅 [ChatGPT 的数据驻留与推理驻留](https://help.openai.com/articles/9903489)。有关记忆、删除和模型训练设置，请参阅 [dots 隐私、安全与安保常见问题](https://help.openai.com/articles/20001529)。
