---
title: "文档（docs.grok.com）：推荐配置"
linkTitle: "docs：推荐配置"
date: 2026-12-04
originalTitle: "Recommended configuration"
sourceUrl: "https://docs.grok.com/grok-bot/security/recommended-configuration"
author: "未署名"
publisher: "SpaceXSI（Grok Bot 文档，docs.grok.com）"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-10
dateNote: "文档不标发布日期；日期取站点 sitemap 的 lastmod（2026-12-04）"
tags: [安全, 隐私, 概念与演进]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：docs.grok.com 安全文档拆分后新增的子页，站点 sitemap 的 lastmod 为 2026-12-04，早于本轮窗口，属此前轮次漏网，本轮补收。直接下载站点提供的 Markdown 版本，去掉了文首的分组标签与文末的相关页面列表，相对链接补为绝对地址。原文全文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：面向安全敏感团队的上线清单，按顺序十步：先备网络与登录（TLS 检查网关放行 *.cursor.sh、*.cursorvm.com 与 *.*.cursorvm.com 并免检，移出 Privacy Mode (Legacy)，强制 SSO，身份提供方加设备感知策略，SCIM 供删），再以小范围试点组开始（Enterprise 默认关闭、按组开启；Teams 全员开启且不能关，Privacy Mode (Legacy) 与旧按请求计费套餐除外）。连接器只放行已评审的、加远程 MCP 允许列表、只查不改的设为只读；网络设 Team Allowlist Only（浏览广泛时 Defaults + Team Allowlist），加连接器主机后开启 Apply to MCP servers，锁定全部组策略，并从非管理员账号验证名单外站点确实失败，称允许列表是最强的单项防外流控制，因为不依赖模型判断。Enterprise 强制 Auto-review 并加 Ask first 规则（对外发邮件、经连接器分享或改权限、部署或改生产系统、接受条款或合同、经连接器删记录），Allow automatically 规则保持窄，组级解除强制须有书面理由并对 grok_bot_group_settings 告警；本地执行设 Never allow，Local Egress Routing 设 Always off。关掉不用的能力：Allow Sudo（变更须重建计算机才生效，用 Restart all VMs）、Cloud Agents、Agent Email，Template sharing 设 Team only 或 Off，Page sharing 设 Specific teammates 或关；逐个审查 Team Bot 的 Access 与 Auto-add 列及其连接器与秘密。监控上把审计日志流到 SIEM、开启 Action Recording 并经 OpenTelemetry Export 送出、决定是否导出对话内容、推理钩子先 Shadow 再转 Allow 或 Block、设建议告警；保留期设 Bot 60 至 365 天、计算机 30 至 365 天、消息 30 至 365 天，均默认关闭。文末以提示注入的三要素（私有数据访问、攻击者控制的内容、外送通道）解释各步如何封堵外送通道，并区分不依赖模型的硬限制与行动前审查，说明只能降低不能消除风险。

**保留理由**：官方给出的完整上线顺序与每步的验证动作（非管理员账号实测、批准卡实测、审计日志核对）集中在一页，是对照检查部署是否合规的清单。

---

推荐配置

本页按更改顺序，逐一说明在把 Grok Bot 推广给一个对安全敏感的团队之前要更改的设置。大多数设置在管理员仪表盘（dashboard）的 Grok Bot 页面上。每一项为何重要，见[安全总览](https://docs.grok.com/grok-bot/security)。

## 1. 准备你的网络与登录

在任何人安装应用之前做这件事。成员需要从你的网络到达 Grok Bot，并以你的其他工具相同的方式登录。

* **企业网关与代理：**如果你的网络检查 TLS（例如用 Zscaler），在每个配置文件（profile）上允许 `*.cursor.sh`、`*.cursorvm.com` 与 `*.*.cursorvm.com`，并免除对它们的检查；见[配置 TLS 检查代理](https://docs.grok.com/grok-bot/proxies)。
* **Privacy Mode：**在 **Team Settings** 中，移出 **Privacy Mode (Legacy)**。它完全屏蔽 Grok Bot。见[训练与隐私模式](https://docs.grok.com/grok-bot/security/data-and-privacy#training-and-privacy-mode)。
* **SSO：**要求所有成员使用 [SSO](https://docs.grok.com/grok-bot/identity-and-access)，这样密码登录被屏蔽。
* **受管设备：**在你的身份提供方（identity provider）中添加设备感知（device-aware）的登录策略。Grok Bot 登录使用你的 SSO，因此该策略适用于它。
* **Bot 计算机上的公司应用：**成员从计算机的浏览器登录公司应用，该浏览器运行在 Linux 上。在你的[身份提供方的登录规则](https://docs.grok.com/grok-bot/identity-and-access#allow-sign-in-to-idp-apps-from-the-computer)中允许该浏览器，或用 [Okta Verify 与 FastPass](https://docs.grok.com/grok-bot/okta-fastpass) 安装 Okta Verify。
* **SCIM：**用 [SCIM](https://docs.grok.com/grok-bot/identity-and-access) 配置（provision）成员，这样在你的身份提供方中移除某人会移除其 Cursor 访问权限。它不删除他们的 Grok Bot 数据，除非你的组织开启了自动清理，自动清理在从组织移除 48 小时后删除他们的数据（处于法律保留（legal hold）的成员除外）。见[删除](https://docs.grok.com/grok-bot/security/data-and-privacy#deletion)。

## 2. 从一个小范围组开始

在 Enterprise 套餐上，Grok Bot 保持关闭，直到管理员开启它。开启它，打开 **Manage Group Access**，并挑选试点组。在 Teams 套餐上，Grok Bot 对每位成员开启且无法关闭，处于 **Privacy Mode (Legacy)** 或旧的按请求计费套餐的团队除外。

## 3. 决定 Bot 可以使用哪些连接器

连接器是 Bot 在 Gmail 与 GitHub 等应用中工作的方式，每个连接器都是一个 [MCP 服务器](https://docs.grok.com/grok-bot/mcp)。你的[连接器策略](https://docs.grok.com/grok-bot/security/network-and-connectivity#connector-policy)决定成员到底可以添加哪些连接器。你允许的每个连接器都可供一位成员的全部 Bot 使用，因此在成员开始连接账号之前评审它。

* 在仪表盘中打开 **Plugins & MCPs**，只允许你已评审的连接器。其他任何连接器都显示为 **Disabled by team admin**。
* 为你信任的远程 MCP 服务器添加 MCP 允许列表（allowlist）。
* 把 Bot 只需要在其中查东西的连接器，例如 CRM 或工单工具，设为只读。

## 4. 限制 Bot 可以把数据发送到哪里

默认情况下，一个 Bot 的计算机可以到达任何网络目的地。允许列表是针对数据离开的最强单项控制，因为它不依赖模型的判断。

* 在 Enterprise 套餐上，在 **Network** 下，把 **Grok Bot Network Access** 设为 **Team Allowlist Only**；如果 Bot 浏览广泛，设为 **Defaults + Team Allowlist**。见[网络访问](https://docs.grok.com/grok-bot/security/network-and-connectivity#network-access)。
* 添加 Bot 需要的域名与 IP 段，包括你自己的服务和你的[联网客户端的端点](https://docs.grok.com/grok-bot/private-networks#work-with-the-network-policy)。
* 添加你允许的每个连接器的主机，列在[网络与连接](https://docs.grok.com/grok-bot/security/network-and-connectivity#connectors-and-the-allowlist)中，然后打开 **Apply to MCP servers**。
* 打开 **Lock for all groups**，这样一个组无法放宽策略。
* 如果你的服务按 IP 加入允许列表，向你的客户团队（account team）索取专用出口（egress）IP 地址。
* 从一个非管理员账号检查：一个不在列表上的站点应当失败。

## 5. 让 Auto-review 成为强制

[**Auto-review**](https://docs.grok.com/grok-bot/security/approvals-and-auto-review#auto-review)在有风险的操作运行之前检查它们。成员可以关闭它，除非你强制执行它（仅在 Enterprise 上可用）。强制执行还覆盖无人能回答批准的聊天中的 [Team Bots](https://docs.grok.com/grok-bot/team-bots)。

规则指导评审者；它们不是硬性屏蔽。对于任何绝不能在没有人的情况下发生的事情，还要使用一个不依赖模型的限制，例如只读连接器工具或 [**Network Controls**](https://docs.grok.com/grok-bot/security/network-and-connectivity#network-access)。

* 在 Enterprise 套餐上，打开 **Enforce Auto-review**。
* 在 **Configure Rules** 下，为应当总是等待人的操作添加 **Ask first** 规则：
  * 向公司外部发送邮件
  * 经连接器分享或更改权限
  * 部署或更改生产系统
  * 接受服务条款或合同
  * 经连接器删除记录
* 让 **Allow automatically** 规则保持狭窄，并与一个已知操作绑定，例如在某个指定文件夹中运行 `git status`。规则冲突时，**Ask first** 获胜。
* **Don't enforce for this group** 只用于有书面理由的组，并对 `grok_bot_group_settings` 告警。
* 检查：
  * 在一次实时聊天中，让一个 Bot 给公司外部的某人发邮件，并确认出现批准卡。
  * 然后确认一位成员无法关闭 Auto-review。

## 6. 禁用本地计算机执行

[本地执行](https://docs.grok.com/grok-bot/security/approvals-and-auto-review#local-execution)让一个 Bot 在成员自己的笔记本电脑上运行命令和移动文件。大多数团队不需要它。

* 把 **Execution on Local Computer** 设为 **Never allow**。如果有些成员需要它，使用 **Ask every time**。
* 在 Enterprise 套餐上，把 [**Local Egress Routing**](https://docs.grok.com/grok-bot/security/network-and-connectivity#where-traffic-comes-from) 设为 **Always off**，除非成员需要站点看到他们的公司 IP 地址。
* **检查：**让一个 Bot 在你的笔记本电脑上运行一条命令，并确认它做不到。

## 7. 关闭你不用的东西

你关闭的每项能力，都是少一样要监控的东西。

* [**Allow Sudo on Bot Computers**](https://docs.grok.com/grok-bot/security/bot-computers#root-access)：在 Enterprise 套餐上，除非 Bot 需要 root 访问权限，否则关闭它。变更只在每台计算机被重建后才到达它。在 Grok Bot 页面上选择 **Restart all VMs**。
* **Cloud Agents：**除非 Bot 需要启动编码任务，否则关闭它。
* **Agent Email：**除非 Bot 需要自己的邮件地址，否则保持关闭。
* **Template sharing：**设为 **Team only** 或 **Off**，而不是 **Public**。
* **Page sharing：**对 [Pages](https://docs.grok.com/grok-bot/pages) 使用 **Specific teammates**。对于处理敏感数据的组，关闭它。
* **检查：**在审计日志中，确认每项变更都出现在 `team_admin_settings` 下。

## 8. 评审 Team Bots

一个 [Team Bot](https://docs.grok.com/grok-bot/team-bots) 可以使用其所有者添加的连接器与秘密，因此使用它的队友可能到达比他们自己能到达的更多的地方。

* 在你的连接器策略中，限制谁可以使用每个连接器，这样一个 Team Bot 无法把它向所有人打开。
* 打开 **Manage Shared Bots** 并检查每个 Bot 的 **Access** 列。把每个 Bot 限制为需要它的人。
* 检查 **Auto-add** 列，这样 Bot 只出现在它们所属的侧边栏中。
* 询问每位所有者他们添加了哪些连接器与秘密，并移除 Bot 不需要的东西。

## 9. 开启监控

在 Enterprise 套餐上，Grok Bot 保留两份记录：[审计日志](https://docs.grok.com/grok-bot/security/logging-and-audit#audit-log)，它显示管理员与安全变更；以及 [**Action Recording**](https://docs.grok.com/grok-bot/security/logging-and-audit#action-recording)，它显示 Bot 做什么。两者都不记录每个操作。

* **把审计日志流式传输到你的 SIEM。**联系 `hi@cursor.com` 来设置它。该日志覆盖管理员与安全变更，不覆盖 Bot 做了什么。
* **在 Grok Bot 页面上打开 Action Recording**，然后在 **Team Settings > OpenTelemetry Export** 下把它发送到你的收集器；见 [OpenTelemetry Export](https://docs.grok.com/build/agents-window/enterprise/opentelemetry-export)。它默认关闭，**Privacy Mode (Legacy)** 强制关闭它。
* **决定是否导出对话内容。**它是一个单独的导出，默认关闭，可以包括成员的消息、Bot 回复，以及托管 MCP 工具的输入与输出。它需要团队选择加入（opt-in），然后在目的地上的开关。一个处于 **Privacy Mode (Legacy)** 的团队无法打开它。导出的内容敏感，因此相应地保护你的收集器。
* **用你自己的安全服务器检查模型请求。**在 **Shadow mode** 中设置[推理钩子](https://docs.grok.com/grok-bot/inference-hooks)，评审结果，然后切换到 **Allow** 或 **Block mode**。
* **设置[日志与审计](https://docs.grok.com/grok-bot/security/logging-and-audit#suggested-alerts)中的建议告警。**
* **检查：**让一个 Bot 运行一条 shell 命令，并确认该事件到达你的收集器。

## 10. 设置数据保留

[保留](https://docs.grok.com/grok-bot/security/data-and-privacy#retention)仅限 Enterprise，在你开启它之前关闭。在 Grok Bot 页面的 **Data Retention** 下找到它。对于 Bot 与计算机，每当成员或队友发送一条消息，保留期就重新开始。Bot 自行启动的工作，例如例程（routine），不重新开始它。已删除的数据无法恢复，删除记录在审计日志中。

* **Bot 的保留期，60 至 365 天。**删除一个无人给它发过消息的 Bot，连同它的对话、记忆、技能与例程。所有者提前 30 天收到一封邮件，在该窗口内的一条消息保留该 Bot。
* **计算机的保留期，30 至 365 天。**一旦保留期过去且计算机处于休眠状态，删除计算机及其持久磁盘，包括文件与登录。Bot 与对话保留。无人收到警告。一位成员的计算机遵循其任何 Enterprise 团队设置的最短保留期。
* **消息的保留期，30 至 365 天。**删除超过该保留期的消息与附件。记忆保留。

空闲计算机自行休眠并保留其磁盘。计算机保留是唯一的自动清理，它删除磁盘。

## 这些步骤如何限制提示注入

Bot 读取的任何东西都可能含有敌意指令。要窃取数据，一次攻击需要这三样全部：对私有数据的访问、攻击者控制的内容，以及一种把数据发送出去的途径。一个有用的 Bot 拥有前两样，因此这些步骤大多封堵第三样。它们降低风险；它们不消除风险。

### 不依赖模型的限制

* **更少的出口：**带 **Apply to MCP servers** 的网络允许列表（第 4 步）、关闭不用的能力，例如 sudo 与本地执行（第 6 与第 7 步），以及计算机保留（第 10 步）。
* **更小的到达范围：**一份经过评审的连接器策略（第 3 步），以及把 Team Bots 限制为需要它们的人（第 8 步）。
* **确定性的请求门控（gating）：**[推理钩子](https://docs.grok.com/grok-bot/inference-hooks)把每个受覆盖的模型请求（以及启用时，工具调用在它们运行之前）发送到你自己的安全服务器，在模型之外强制执行它的 `allow` 或 `deny` 裁定（第 9 步）。
* **内置：**[Vault](https://docs.grok.com/grok-bot/vault) 与[秘密卡片](https://docs.grok.com/grok-bot/vault#api-keys-and-other-secrets)中的密码与秘密值按引用填入，因此模型永远看不到它们，并且网页、连接器结果与命令输出以标记为不受信任（untrusted）的形式到达模型。

### 在有风险的操作之前评审

* **模型辅助评审：**带 **Ask first** 规则的强制 **Auto-review**（第 5 步）。Auto-review 使用模型的判断，因此 **Ask first** 是给评审者的提示，不是硬性屏蔽。
