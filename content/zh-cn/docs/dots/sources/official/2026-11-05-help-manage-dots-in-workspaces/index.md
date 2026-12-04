---
title: "在 ChatGPT 工作区中管理 dots"
linkTitle: "帮助：工作区管理"
date: 2026-11-05
originalTitle: "Manage dots in ChatGPT workspaces"
sourceUrl: "https://help.openai.com/en/articles/20001554-manage-dots-in-chatgpt-workspaces"
publisher: "OpenAI 帮助中心"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-01
updatedAt: 2026-12-01
dateNote: "2026-11-30 直接下载原文（此前 help.openai.com 对自动访问返回 403，本轮可直接下载）；页面显示「Updated: 9 days ago」，据此推算更新日期约为 2026-11-21。2026-11-30 发现原文更新：（1）新增个人 dot 管理：工作区所有者与管理员可查看全部个人 dot（创建者、启用或暂停状态、已保存费用档位、服务账号身份或 dot ID、Slack 连接状态），可暂停或恢复单个 dot，管理员暂停时停止计费、恢复后继续计费，可删除个人 dot，删除后暂停计费；（2）新增用量与审计：工作区分析展示活跃 dot 用户总数与已启用 dot 数，审计日志记录暂停、恢复、删除等管理操作；（3）启用流程新增 Agent Security 策略要求（审批策略须含 on-request，审批人须含 auto-review）；（4）管理员预览截至 2026-11-18，之后默认开放（管理员可退出）；（5）移除成员访问的流程扩写：撤销全部授权会隐藏并暂停 dot、标记为停用，恢复权限回到此前暂停状态，撤销时停止计费、恢复后继续计费，并新增离职检查清单；（6）权限表改写：「Use dots (Beta)」改为「Use dots」，Slack 权限改为仅 Slack；（7）云端计算机新增 Agent security 网站允许与屏蔽列表适用 dot 云端浏览器，更广的网络策略支持仍在开发中；（8）新增「Residency and data controls」一节。旧版依据 2026-10-27 的 Internet Archive 快照直接翻译、无 original.md 存档，本次比对以旧版译文为准。另注：11-10 轮次收录的 What's new 称 Enterprise「11-18 起计费」，与 20001530 现文「免费至 2027-01-13、2027-01-14 起计费」不一致，收录以官方帮助文章现文为准。2026-12-01 发现原文更新：删除两处「saved cost tier」——个人 dot 清单不再列出已保存费用档位，审计日志不再记录费用档位变更；页面显示「Updated: 7 hours ago」，据此推算更新日期约为 2026-12-01。"
tags: [开放与价格]
products: [dots]
---

{{< source-info >}}

**收录说明**：帮助中心文章会持续更新，本页对应 2026-12-01 直接下载的版本（页面显示「Updated: 7 hours ago」）。2026-12-01 原文更新后旧译文已删除，translation 改回「待翻译」，现已重新翻译，原文全文存于本目录的 original.md，网站上不显示。设置项名称保留英文原文，以便与界面对照。

**内容摘要**：面向 ChatGPT Enterprise、Edu 与 Healthcare 工作区所有者，说明 dots 在测试期间及之后的管理设置。dots 访问默认关闭，需在权限与角色里开启「Use dots」，Slack、本地计算机访问和自定义规则各有单独权限，且启用还须满足 Agent Security 策略要求（审批策略含 on-request、审批人含 auto-review）；管理员预览截至 2026-11-18，之后默认开放，管理员可选择退出。新增的个人 dot 管理允许工作区所有者与管理员查看全部个人 dot、暂停或恢复单个 dot、删除个人 dot，管理员暂停、删除与撤销成员访问时停止计费，恢复后继续计费。工作区分析展示活跃 dot 用户总数与已启用 dot 数，审计日志记录暂停、恢复、删除等管理操作；移除成员访问时要检查所有授予过权限的角色，并按离职清单复查应用、网站登录、本地计算机与 Slack 身份。Enterprise 的模型控制不适用于 dots，发布时 Enterprise 不支持通过 iMessage、RCS 或 WhatsApp 发手机消息。2026-12-01 的原文更新删除了两处「已保存费用档位」：个人 dot 清单不再列出该项，审计日志也不再记录费用档位变更。

**保留理由**：这篇给出 Enterprise 下 dots 各项权限的名称、默认状态、计费启停规则与审计方式，设置项保留了英文原文，可以直接和管理界面对照；个人 dot 管理与用量审计是 2026-11-30 更新新增、旧版没有的内容。

---

了解如何在符合条件的 ChatGPT 工作区中管理 dots 访问权限、个人 dot、计算机功能、已连接应用和消息。

更新于 7 小时前

## 概览

### 工作区控制

工作区所有者可以控制哪些人可以使用 dots，以及他们可以使用哪些功能。这些设置适用于符合条件的 ChatGPT Enterprise、Edu 和 Healthcare 工作区。没有单独的管理员设置可以关闭主动研究（proactive research）。具有阿联酋推理驻留（UAE inference residency）的工作区无法使用 dots。

## 访问与权限

### 为成员启用 dots

请为工作区设置权限，或使用自定义角色为特定成员或群组授予不同的访问权限。dots 还需要兼容的 [Agent Security 策略](https://learn.chatgpt.com/docs/enterprise/agent-security)。请让您的工作区安全管理员检查 Admin Console > Agent Security > Global > Requirements。Allowed approval policies 必须包含 on-request，Allowed approval reviewers 必须包含 [auto-review](https://learn.chatgpt.com/docs/sandboxing/auto-review)。保存更改前，请保留其他允许值和现有默认值，并检查其他已保存的策略是否存在冲突。

1. 打开 **Workspace settings > Permissions & roles**。
2. 选择 **Permissions**，然后选择 **Workspace** **default**。
3. 打开 **Workspace capabilities**。
4. 找到 **Use** **dots**，然后查看下面的 dots 权限和计算机功能。
5. 保存设置。检查适用于您要启用的成员的所有自定义角色。

在管理员预览期间，dots 默认关闭。预览持续到 2026 年 11 月 18 日，届时 dots 将默认可用，除非工作区管理员选择退出。工作区管理员可以在预览期间启用访问权限。启用访问权限不会自动为成员创建 dot。成员通过入职引导自行创建 dot。请在过渡前后检查实际生效的工作区权限和角色权限。下面的其他 dots 权限仅在成员拥有 dots 访问权限时生效。

### dots 权限

| **设置** | **控制内容** |
| --- | --- |
| **Use dots** | 允许成员使用 dots。管理员在管理员预览期间和默认启用后控制访问权限。 |
| Permission to add dots to Slack | 允许 dot 加入支持的 Slack 工作区，并以自己的身份发帖（在可用情况下）。启用权限后，成员必须完成设置。 |
| **Allow local computer access** | 允许 dot 使用成员的本地文件并在其电脑上运行命令。成员还必须连接电脑、保持电脑在线，并保持 ChatGPT 应用处于打开状态。Enterprise 默认关闭。 |
| **Use custom rules for dots** | 允许成员添加或编辑用于指导 dot 操作和确认的规则。Enterprise 默认关闭。 |

在具有针对特定操作系统的 Codex 或 ChatGPT Work 策略的工作区中，无法使用本地计算机访问。启用相关云端功能后，dots 仍可在云端计算机上工作。

自定义规则不可用时，默认操作规则仍然适用。自定义规则不能覆盖内置保障措施，禁用自定义规则并不意味着每个操作都需要批准。

## 云端计算机与密码管理器

### 云端计算机设置

在 **Workspace capabilities** 下，找到 **Cloud computer capabilities** 中的三项云端控制。**Use password manager** 显示为单独的控制项。

| **设置** | **控制内容** |
| --- | --- |
| **Cloud browser use** | 允许 dots 和 Work Cloud 任务使用浏览器打开网站并与之交互。 |
| **Cloud network access** | 允许 dots 和 Work Cloud 任务在云端计算机上运行的代码和 shell 命令访问互联网。 |
| **Cloud computer use** | 允许 dots 和 Work Cloud 任务与云端计算机上的桌面和应用交互。 |
| **Use password manager** | 允许成员将密码管理器与 dots 和 Work Cloud 配合使用。此设置与 Cloud browser use 是分开的。 |

这些控制同时适用于 dots 和 Work Cloud 中的任务。即使 Work 或 Work Cloud 已禁用，它们仍适用于 dots。浏览器和网络访问的现有工作区默认值和自定义角色设置会延续。Agent security 中的网站允许与屏蔽列表适用于 dot 的云端浏览器。将 Agent security 更广泛的网络策略应用于 dot 云端任务的支持仍在开发中。

dot 的云端计算机不会自动继承成员的本地 VPN、浏览器登录或设备策略。访问网站时，也可能需要成员在云端计算机上登录。

## 已连接应用

### 应用访问与审批

启用 dots 并不意味着可以访问每个应用或网站。成员已在 ChatGPT 中使用的、受支持的应用连接可能可供其 dot 使用。

- 插件控制（Plugin controls）决定哪些应用可用，以及它们可以执行哪些操作。
- 应用权限（App permissions）决定应用操作何时需要批准。
- 每个已连接服务的授权也限制了 dot 可以访问或执行的内容。

请单独于 dots 访问权限检查这些设置。有关设置详情，请见[管理应用功能（Manage app capabilities）](https://learn.chatgpt.com/docs/enterprise/apps-and-connectors#step-2-manage-capabilities)。

## 消息

### 在 Slack 中使用 dots

成员可以在启用了所需权限的情况下将 dot 连接到 Slack。开启权限不会安装 Slack 应用，也不会连接成员的 dot。

对于 Slack，成员必须同时启用使用 dots 的权限和将 dots 添加到 Slack 的权限。如果 Slack 工作区要求审批应用，Slack 工作区所有者或应用管理员必须批准安装和权限。然后每个成员完成其 dot 的 Slack 设置。

只有 dot 的所有者才能指挥它。其他人的私信或提及不会让该 dot 开始工作。当 dot 在频道中发帖时，频道中的其他成员可以看到它的消息。

Enterprise 不支持通过 iMessage、RCS 或 WhatsApp 发手机消息。

## 管理个人 dot

工作区所有者与管理员可以查看在其工作区中创建的全部个人 dot。每个 dot 的详情包括创建者、启用或暂停状态，以及服务账号身份或 dot ID。清单还会显示 Slack 连接状态。在显示已连接计算机列表的情况下，该列表不表示这些计算机当前是否在线。

### 暂停与恢复个人 dot

工作区所有者与管理员可以暂停或恢复个人 dot。管理员暂停 dot 后，在管理员解除暂停之前，其所有者无法恢复它。

恢复 dot 会还原其所有者此前的暂停状态。如果所有者此前已将其暂停，dot 会保持暂停状态，直到所有者恢复它。在适用 dot 计费的情况下，管理员暂停会停止该 dot 的计费；dot 恢复到启用状态后，计费随之恢复。

暂停 dot 不会删除其已存储的信息，也不会撤销已完成的操作。单独的 Work 或 Codex 任务以及独立排定的任务可能继续运行。请在需要时单独检查并停止这些任务。

这些针对单个 dot 的管理控制适用于个人 dot。连接状态仅供参考，不提供撤销 Slack 或已连接计算机访问权限的控制。不包括共享 dot 的管理。

## 删除个人 dot

工作区所有者可以删除个人 dot。删除会将其从工作区清单中移除，并暂停该 dot 的计费。删除完成后，成员可以在拥有访问权限的情况下创建新的 dot。新建的 dot 不会恢复已删除 dot 的上下文。移除成员或取消其配置会撤销其访问权限，但不会自动删除其 dot。如果工作区所有者无法删除已离职成员的 dot，请联系支持团队。

删除 dot 会启动对其自身信息的删除；不会删除单独存储的文件或对话。详情请见 [Dots 隐私、安全与保障常见问题（Dots privacy, security, and safety FAQs）](https://help.openai.com/articles/20001529)。

## 查看用量与管理员活动

工作区分析展示活跃 dot 用户总数与已启用 dot 数。已启用 dot 是指未暂停的 dot；已启用 dot 数不同于活跃用户数。对于日活跃用户（daily active users，DAU），成员当天必须至少向其 dot 发送一条消息。没有用户消息的后台工作不计入。

工作区审计日志记录管理员操作，包括暂停、恢复、删除等管理操作。要调查管理员暂停操作，可用 dot 详情中显示的 dot ID 查找对应的审计事件。如需授权访问工作区合规日志，请见 [OpenAI 合规平台（面向](https://help.openai.com/articles/9261474) [Enterprise](https://help.openai.com/articles/9261474) [和 Edu](https://help.openai.com/articles/9261474)）。

## 管理访问权限

### 移除成员的 dots 访问权限

要移除成员的访问权限，请检查工作区默认值以及直接分配给该成员或通过群组分配的所有角色中的 **Use dots**，然后移除每一项适用的授权。即使另一个角色关闭了该权限，授予访问权限的角色仍可让成员使用 dots。

撤销全部适用的 dots 授权后，该 dot 会对成员隐藏、被暂停并标记为停用。停用的 dot 不会出现在当前清单筛选结果中。在权限恢复之前，成员无法恢复它。恢复权限后，它会回到此前的暂停状态。在适用 dot 计费的情况下，撤销会停止计费，恢复访问权限后，启用的 dot 会恢复计费。移除访问权限不会删除 dot 的信息。

应用授权与网站会话另行管理。如需帮助检查成员的角色与权限，请见[通过基于角色的访问控制在 ChatGPT 中管理功能访问（Managing feature access with role-based access control in ChatGPT）](https://help.openai.com/articles/11750701)。

离职需要单独检查成员的连接、工作和数据：

- 检查应用和插件、网站登录、本地计算机以及 dot 的 Slack 身份。禁用该身份不会撤销通过成员已连接 Slack 账号进行的访问。
- 检查可见的活跃任务、日程以及已委派的 Work 或 Codex 任务。决定哪些需要停止或移交。
- 单独于存储在其他位置的文件和任务，检查 dot 上下文的删除。

成员可以为自己的 dot 使用 Pause、Activity 和 Scheduled。工作区管理员无法访问这些个人视图。如果成员无法联系，移除访问权限或删除 dot 并不能确认所有已委派或已排定的工作都已停止。

支持团队可以说明可用的控制措施，但无法操作工作区的 dot，也无法独立核实哪些工作已经停止、哪些仍在运行。

### 工作区模型设置

Enterprise 模型控制与默认模型设置不适用于 dots。

## 驻留与数据控制

dots 访问权限与工作区数据控制是分开的。如需了解支持 dots 的地区以及存储与推理驻留的范围，请见 [ChatGPT 的数据驻留与推理驻留（Data residency and inference residency for ChatGPT）](https://help.openai.com/articles/9903489)。如需了解记忆、删除与模型训练设置，请见 [Dots 隐私、安全与保障常见问题（Dots privacy, security, and safety FAQs）](https://help.openai.com/articles/20001529)。
