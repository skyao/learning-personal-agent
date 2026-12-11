---
title: "文档（docs.grok.com）：安全总览"
linkTitle: "文档：安全总览"
date: 2026-11-05
originalTitle: "Security overview"
sourceUrl: "https://docs.x.ai/grok-bot/security"
altUrls: ["https://cursor.com/docs/grok-bot/security", "https://docs.grok.com/grok-bot/security"]
author: "未署名"
publisher: "SpaceXSI（Grok Bot 文档，docs.grok.com）"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-10
updatedAt: 2026-12-10
dateNote: "文档不标日期，取收集日期；2026-11-28 发现原文更新：网络策略增为四种模式，新增 Allow All Sites Except These（至多 50 个站点）；应用聊天中 Bot 可见 Vault 已存卡的号码和安全码；Shared Bot 改称 Team Bot；2026-12-10 发现原文更新：页面改题 Security overview 并大幅精简为总览，原网络、审批、日志、数据等细节拆至 security/ 下六个子页（本轮另收）；新增安全模型简述、四条信任边界、共同责任与 FAQ（原 security-faq 并入此处，旧地址 308 跳转至本页 #faq）；专用出口 IP 写明可经客户团队申请"
tags: [安全, 隐私, 运行环境, 模型]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：2026-11 起 cursor.com 的 Grok Bot 文档地址 308 跳转到 docs.x.ai 的同名页，2026-11-28 起改按 docs.x.ai 的 Markdown 版本存档，去掉了文首的分组标签和文末的相关页面列表。以下为首次收录时的说明：Grok Bot 的产品文档与帮助页由 Cursor 托管（Cursor 于 2026-08-14 并入 SpaceXSI）。直接下载；去掉了文末的相关页面列表与反馈按钮；折叠式 FAQ 的问题文字原在按钮中，抽取时已保留。原文全文存于本目录的 original.md，网站上不显示，已翻译。2026-12-10 发现原文更新，已按 docs.grok.com 的 Markdown 版本覆盖原文存档，删去旧译文，已重新翻译。

**内容摘要**：页面改题 Security overview，成为安全文档的总览：安全模型简述为每位成员一台隔离的云端计算机、Bot 除邮箱外无自有账号而继承用户授予的连接器与登录（模型不见密码与令牌）、不依赖大模型的硬限制（隔离、网络规则、连接器策略、推理钩子）加 Auto-review 与批准、管理员控制、Enterprise 的审计与 Action Recording、计算机与数据在美国。运作方式按四条信任边界说明：用户设备、SpaceXSI 服务器（运行智能体、调用连接器、存对话与令牌）、Bot 的 microVM 计算机、外部服务（零数据保留的模型提供方、允许的连接器、网络策略内的网站）；例程由 SpaceXSI 服务器按计划或事件运行，空闲计算机休眠、下次工具调用唤醒。各节概述隔离（每用户一台 Firecracker microVM，Slack 与群聊中的 Team Bot 共用一台，智能体框架在计算机之外运行，不支持本地部署与自带镜像）、身份与访问（连接器令牌不达 Bot 与其计算机，Vault、1Password 与 Secure Form 按引用填入，Team Bot 例外可让队友够到其本无权用的连接器）、行动与批准、网络与数据外流（默认可达任何目的地，Enterprise 用 Network Controls 限于允许列表，专用 IP 可经客户团队申请）、数据与隐私、可见性与审计，并新增 SpaceXSI、管理员、用户三方共同责任。合规一节称 Trust Center 为准绳，Grok Bot 有 SOC 2 Type 1 报告并在 ISO/IEC 27001 与 ISO/IEC 42001 范围内。文末 FAQ 并入原 security-faq 的问题：Bot 能否超出用户权限、屏蔽连接器后能否经浏览器到达、能否限制模型、能否本地部署、自有安全工具检查、提示注入、数据如何删除。

**保留理由**：这是安全文档的总览与入口，新增的安全模型简述、信任边界与共同责任是理解整套控制的框架；细节已拆至六个子页，本页与子页配合才完整。

---

安全总览

本页说明 Grok Bot 如何构建、如何保障安全。它面向正在决定如何推广 Grok Bot 的安全团队和管理员。它涵盖一个代表他人行事的智能体（agent）所带来的风险、Grok Bot 如何围绕这些风险设计，以及你能控制什么。

## 安全模型简述

* **隔离：**每位成员都有一台独立的云端计算机，位于其自己的隔离虚拟机中。
* **继承的访问权限：**Bot 除一个邮箱地址外没有自己的账号。它通过其用户授予的连接器（connector）和登录信息工作；模型永远看不到密码或令牌。
* **不依赖大语言模型（LLM）的限制：**由于 AI 模型可能被误导，平台直接强制执行隔离、[网络规则](https://docs.grok.com/grok-bot/security/network-and-connectivity#network-access)、[连接器策略](https://docs.grok.com/grok-bot/security/network-and-connectivity#connector-policy)和[推理钩子（inference hooks）](https://docs.grok.com/grok-bot/inference-hooks)。[Auto-review](https://docs.grok.com/grok-bot/security/approvals-and-auto-review#auto-review)和[批准](https://docs.grok.com/grok-bot/security/approvals-and-auto-review#approvals)在此基础上增加审核和人的判断。
* **管理员控制：**在所有套餐上，管理员决定 Bot 可以访问哪些连接器、哪些操作需要批准；在 Enterprise 套餐上，管理员还决定谁可以使用 Grok Bot、Bot 可以访问哪些网络目的地。
* **活动记录：**在 Enterprise 套餐上，[审计日志](https://docs.grok.com/grok-bot/security/logging-and-audit#audit-log)记录管理员的更改，[**Action Recording**](https://docs.grok.com/grok-bot/security/logging-and-audit#action-recording)可以把 Bot 的操作发送到你的收集器。
* **数据在美国：**Bot 计算机在美国运行。启用[仅限美国的数据驻留](https://docs.grok.com/grok-bot/security/data-and-privacy#data-residency)后，推理、处理和存储都留在美国。启用 [**Privacy Mode**](https://docs.grok.com/grok-bot/security/data-and-privacy#training-and-privacy-mode) 时，数据不用于训练。

## Grok Bot 如何运作

Grok Bot 在 SpaceXSI 云中为每位成员提供称为 Bot 的 AI 智能体，用于日常工作，跨越四条信任边界：

* **用户设备：**用户在此与 Bot 聊天并批准操作。管理员可以禁用[本地文件、应用和 shell 执行](https://docs.grok.com/grok-bot/security/approvals-and-auto-review#local-execution)。
* **SpaceXSI 服务器：**运行智能体、调用连接器，并存储对话、上传的文件、记忆、例程（routine）和连接器令牌。
* **Bot 的计算机：**每位用户一台专用 microVM，用于使用浏览器、运行 shell 命令和处理文件。[**Network Controls**](https://docs.grok.com/grok-bot/security/network-and-connectivity#network-access) 管控其出口流量。
* **外部服务：**零数据保留（zero data retention）下的模型提供方、允许的连接器 MCP 服务器，以及你的网络策略范围内的网站。

[例程](https://docs.grok.com/grok-bot/skills-routines-and-automations#create-a-routine)从 SpaceXSI 服务器按计划或事件运行，不涉及任何设备。空闲的计算机休眠，在下一次工具调用时唤醒。

## 隔离

每位成员都有自己的云端计算机，智能体框架（agent harness）在这台计算机之外运行。

* **每位用户一台计算机：**每位成员都有一台专用的 Firecracker microVM，带持久存储，用于使用浏览器、运行 shell 命令和处理文件。一位成员无法访问另一位成员的计算机。Slack 频道和群聊中的 [Team Bot](https://docs.grok.com/grok-bot/team-bots) 在一台共享计算机上运行。
* **独立的智能体框架：**智能体框架在 SpaceXSI 服务器上运行，有独立的存储，用于存放对话、记忆、例程和上传的文件。
* **由 SpaceXSI 托管，位于美国：**智能体框架和 Bot 计算机在美国运行。Enterprise 管理员可以用 [**Team Setup Scripts**](https://docs.grok.com/grok-bot/security/bot-computers#team-setup-scripts) 在每台计算机上安装安全工具。不支持本地部署（on-premises）和自定义镜像。

自定义细节见 [Bot 计算机](https://docs.grok.com/grok-bot/security/bot-computers)。

## 身份与访问

Bot 在应用中工作时继承用户的权限。它所做的一切都通过一位成员连接的账号运行，受你管理的登录和连接器策略约束。个人 Bot 无法访问其所有者无法访问的任何东西。

* **登录：**成员用其 Cursor 账号登录，因此你的 [SSO](https://docs.grok.com/grok-bot/identity-and-access) 适用，Enterprise 团队可以用 [SCIM](https://docs.grok.com/grok-bot/identity-and-access) 配置用户。在 Enterprise 套餐上，Grok Bot 处于关闭状态，直到管理员为整个团队或选定的组开启它。在 Teams 套餐上，每位用户默认都有 Grok Bot 的访问权限，你无法禁用它。
* **连接器：**Bot 通过连接器在 Gmail 和 GitHub 等应用中工作，连接器是 [MCP 服务器](https://docs.grok.com/grok-bot/mcp)。成员只能添加[你的团队允许的连接器](https://docs.grok.com/grok-bot/security/network-and-connectivity#connector-policy)，你可以把每个连接器限制为只读工具。Bot 从 SpaceXSI 服务器调用它们，OAuth 令牌永远不会到达 Bot 或其计算机。
* **凭据：**当 Bot 需要登录时，Grok Bot 按引用从 [Vault](https://docs.grok.com/grok-bot/vault)、[1Password](https://docs.grok.com/grok-bot/computer-and-apps#connect-1password) 或 [Secure Form](https://docs.grok.com/grok-bot/vault#secure-forms) 填入登录信息。模型能看到保存了哪些登录信息，但永远看不到其值。API 密钥和令牌放入[密钥卡片](https://docs.grok.com/grok-bot/vault#api-keys-and-other-secrets)，使值不出现在对话中。单点登录（single sign-on）和通行密钥（passkey）交回给成员处理。

[Team Bot](https://docs.grok.com/grok-bot/team-bots) 是例外：它们可以与队友共享。Team Bot 能访问什么，取决于它在哪里使用：

* **在队友自己的聊天中：**队友自己的账号（经其许可），加上所有者或 Manager 添加的连接器和密钥。
* **在 Slack 频道和群聊中：**只有所有者或 Manager 添加的连接器和密钥，在一台共享计算机上运行。

[Vault](https://docs.grok.com/grok-bot/vault) 在 Team Bot 上不可用。Team Bot 可以让队友访问他们自己无法使用的连接器，因此由管理员控制谁可以使用每个连接器。

## 操作与批准

Bot 可以通过 MCP 服务器进行工具调用、运行 shell 命令和浏览网络。**Auto-review** 是一个独立的模型，在有风险的操作运行之前检查它们，有些操作需要人批准。除非 Enterprise 管理员强制启用，成员可以关闭 **Auto-review**。

* **Auto-review：**第二个模型在有风险的操作运行之前检查它们，包括 shell 命令、连接器调用、计算机使用、例程更改和启动 Cloud Agent。它让操作通过、询问用户，或阻止它。
* **批准：**当操作需要人工批准时，用户看到 Bot 想做什么、用什么输入，并允许或拒绝它。
* **规则：****Ask first** 和 **Allow automatically** 规则指导 **Auto-review** 在何处停下来等待人工批准。在 Enterprise 套餐上，管理员可以设置团队规则并强制启用 **Auto-review**。
* **无人值守的工作：**[例程](https://docs.grok.com/grok-bot/skills-routines-and-automations#create-a-routine)可以在无人值守时触发 Bot。强制启用 **Auto-review** 能让它们的操作受到检查。Bot 自行撰写的邮件作为草稿等待用户发送。
* **成员自己的机器：**默认情况下，Bot 在用户的笔记本电脑上运行每条命令之前都会询问，管理员可以为团队关闭[本地执行](https://docs.grok.com/grok-bot/security/approvals-and-auto-review#local-execution)。

更多内容见[批准与 Auto-review](https://docs.grok.com/grok-bot/security/approvals-and-auto-review)。

## 网络与数据外流

数据离开 Bot 计算机的途径不止浏览器：还有连接器、邮件、共享的 [Pages](https://docs.grok.com/grok-bot/pages)，以及 Bot 启动的 Cloud Agent。每条路径都有自己的设置，因此你可以关闭团队不需要的路径。

* **互联网访问：**计算机默认可以访问任何目的地。在 Enterprise 套餐上，[**Network Controls**](https://docs.grok.com/grok-bot/security/network-and-connectivity#network-access) 把它们限制在管理员设置的允许列表内。
* **连接器：**Bot 从 SpaceXSI 服务器通过连接器调用 MCP 服务器，而不是从用户的本地计算机调用。
* **出口地址：**Bot 计算机和连接器使用静态 IP 范围。专用 IP 地址可通过你的客户团队（account team）申请获得。
* **模型请求：**启用 **Privacy Mode** 时，提供方不保留提示词或输出，被滥用检查标记的内容除外。启用 **Enforce Verdicts**（Enterprise）时，[推理钩子](https://docs.grok.com/grok-bot/inference-hooks)把每个受覆盖的 Grok Bot 请求发送到你的安全服务器。在 **Allow** 或 **Block** 模式下，你的服务器可以在模型看到它之前阻止它；**Shadow** 模式只记录裁定结果。
* **私有系统：**Grok Bot 不打开通往你的网络的路径。在 Enterprise 套餐上，要访问[内部服务](https://docs.grok.com/grok-bot/private-networks)，用 [**Team Setup Scripts**](https://docs.grok.com/grok-bot/security/bot-computers#team-setup-scripts) 在每台计算机上安装你自己的联网客户端，例如 Tailscale。

每条路径的更多内容见[网络与连接](https://docs.grok.com/grok-bot/security/network-and-connectivity)。

## 数据与隐私

* **存储：**对话、记忆、Bot 和例程存储在美国的 SpaceXSI 服务器上。每位成员的文件和浏览器会话位于其计算机的加密磁盘上。Bot 计算机在美国运行。启用[仅限美国的数据驻留](https://docs.grok.com/grok-bot/security/data-and-privacy#data-residency)（由你的客户团队开启）后，推理、处理和存储也留在美国。
* **模型提供方：**请求发送到 SpaceXSI 的第一方模型，或[子处理方名单](https://trust.cursor.com/subprocessors)上的提供方，受零数据保留协议约束。你的团队的模型允许列表不适用于 Grok Bot。
* **训练：**启用 [**Privacy Mode**](https://docs.grok.com/grok-bot/security/data-and-privacy#training-and-privacy-mode) 时，Grok Bot 数据不用于训练。
* **加密：**数据在传输中和静态时都加密。在 Enterprise 套餐上，客户管理的密钥可通过你的客户团队获得。
* **保留与删除：**在 Enterprise 套餐上，管理员可以为 Bot、计算机和消息设置[保留期](https://docs.grok.com/grok-bot/security/data-and-privacy#retention)，并从仪表盘（dashboard）删除一位成员的 Grok Bot 数据。每个保留期都保持关闭，直到管理员开启它。在组织清理开启的情况下，把成员从组织中移除会在 48 小时后删除其 Grok Bot 数据，除非他们处于法律保留（legal hold）状态。

存储什么、它去哪里、保留和删除如何运作，更多内容见[数据与隐私](https://docs.grok.com/grok-bot/security/data-and-privacy)。

## 可见性与审计

安全团队需要两份记录：管理员改了什么，以及 Bot 做了什么。

* **审计日志：**在 Enterprise 套餐上，审计日志记录管理员、安全和 Grok Bot 事件，例如 Bot 创建、访问更改和例程更改。联系 `hi@cursor.com` 把它流式传输到你的 SIEM。
* **Action Recording：**在 Enterprise 套餐上，记录 Bot 的工具调用、shell 命令、页面访问和批准决定，并通过 [**OpenTelemetry Export**](https://docs.grok.com/build/agents-window/enterprise/opentelemetry-export) 把它们发送到你的收集器。Shell 命令会清除密钥，URL 会去掉查询字符串和凭据，工具参数会被省略。默认关闭；**Privacy Mode (Legacy)** 强制关闭它。
* **对话与 MCP 工具调用：**在 Enterprise 套餐上，**OpenTelemetry Export** 还可以把消息、Bot 回复和托管 MCP 工具的输入/输出发送到你的收集器。默认关闭；在 **Privacy Mode (Legacy)** 上不可用。

事件细节见[日志与审计](https://docs.grok.com/grok-bot/security/logging-and-audit)。

## 共同责任

Grok Bot 安全由 SpaceXSI、你的管理员和你的成员共同承担。

* **SpaceXSI：**运行计算机并保持它们隔离，运行智能体和 Auto-review，存储令牌和密钥，持有与模型提供方的协议，并强制执行你的设置。
* **你的管理员：**决定谁使用 Grok Bot（在 Enterprise 套餐上）、Bot 可以访问哪些连接器和站点、哪些操作需要批准，以及监控什么。
* **你的用户：**决定他们连接什么、批准什么，以及运行哪些例程。

## 合规

[Trust Center](https://trust.cursor.com) 是 Grok Bot 合规的准绳。Grok Bot 有一份 SOC 2 Type 1 报告，并在 ISO/IEC 27001 和 ISO/IEC 42001 的范围内。Trust Center 有现行的认证和审计报告、子处理方名单和 DPA。

## 推荐配置

对于注重安全的部署，[推荐配置](https://docs.grok.com/grok-bot/security/recommended-configuration)按顺序讲解推广设置：访问、连接器、网络、批准和监控。

## FAQ

### Bot 能访问比其用户更多的东西吗？

个人 Bot 不能。[Team Bot](https://docs.grok.com/grok-bot/team-bots) 可以使用其所有者添加的连接器，因此使用它的队友可以访问比他们自己能访问的更多的东西。

### 如果我们屏蔽一个连接器，Bot 还能在浏览器中访问那个服务吗？

能。屏蔽连接器并不屏蔽该服务的网站。用 [**Network Controls**](https://docs.grok.com/grok-bot/security/network-and-connectivity#network-access) 限制该网站。

### 我们能限制 Grok Bot 使用哪些模型吗？

不能。你的模型允许列表不适用于 Grok Bot。如果你的合同限制子处理方，请联系你的客户团队。

### 我们能在本地或我们自己的镜像上运行 Grok Bot 吗？

不能。Grok Bot 只在 SpaceXSI 托管的计算机上运行。

### 我们自己的安全工具能检查 Grok Bot 发送给模型的内容吗？

能，在 Enterprise 套餐上。[推理钩子](https://docs.grok.com/grok-bot/inference-hooks)把每个模型请求发送到你的安全服务器，它可以在模型看到它之前允许或阻止它。

### Grok Bot 如何处理提示注入？

它假定 Bot 读取的某些内容会试图操纵它，因此硬性限制（隔离、网络规则、连接器策略和推理钩子）不依赖模型，Auto-review 在此基础上检查有风险的操作。这些措施降低风险；它们不消除风险。限制提示注入的措施的更多内容见[推荐配置](https://docs.grok.com/grok-bot/security/recommended-configuration#how-these-steps-limit-prompt-injection)。

### 数据如何删除？

成员可以在应用中删除他们的 Bot。在 Enterprise 套餐上，管理员可以删除一位成员的计算机或其全部 Grok Bot 数据，并为 Bot、计算机和消息设置保留期（默认关闭）。移除成员会移除访问权限而不删除数据，除非组织清理开启，在这种情况下数据在从组织移除 48 小时后删除（处于法律保留状态的成员除外）。见[数据与隐私](https://docs.grok.com/grok-bot/security/data-and-privacy#deletion)。
