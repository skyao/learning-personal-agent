---
title: "文档（docs.grok.com）：日志与审计"
linkTitle: "docs：日志与审计"
date: 2026-12-08
originalTitle: "Logging and audit"
sourceUrl: "https://docs.grok.com/grok-bot/security/logging-and-audit"
author: "未署名"
publisher: "SpaceXSI（Grok Bot 文档，docs.grok.com）"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-10
dateNote: "文档不标发布日期；日期取站点 sitemap 的 lastmod（2026-12-08）"
tags: [安全, 隐私, 持续执行]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：docs.grok.com 安全文档拆分后新增的子页（站点 sitemap 的 lastmod 为 2026-12-08），承接原安全总览页中的日志审计部分。直接下载站点提供的 Markdown 版本，去掉了文首的分组标签与文末的相关页面列表，相对链接补为绝对地址。原文全文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：两份记录分工明确：审计日志记人做的变更（设置、访问、Bot、例程、连接器、计算机），对所有团队始终开启，但只有 Enterprise 能在仪表盘、CSV 导出或 SIEM 中读取，不含提示词、Bot 输出与凭证；Action Recording 记 Bot 的动作（工具调用、批准、命令、页面访问、发出的消息），默认关闭、Enterprise 开启，经 OpenTelemetry Export 送到客户收集器，SpaceXSI 内部另存 90 天，不含工具参数与结果、文件路径、消息正文与凭证。审计事件按访问与设置、连接器与账号、Bot 与例程、计算机、推理钩子、语音通话与保留逐表列出事件名与触发条件；Bot 在所有者回合中行动时 actor 显示为 Bot: 加所有者邮箱，无 actor 时显示 System，流式导出到 SIEM 需联系 hi@cursor.com。Action Recording 事件逐项列明（工具结果与裁决、MCP 调用、shell 命令、浏览器导航与下载、计算机使用会话、文件传输、消息投递、例程运行、护栏、委派、语音通话、技能激活），只带元数据：shell 命令文本经秘密清洗、上限 8 KiB，浏览器 URL 保留协议、主机、路径与页面标题，去掉查询串、片段与凭证，路径中的令牌打码。每个事件标注来源可信度：server 为 SpaceXSI 服务器观察、Bot 无法遗漏，client 为运行时自报、被篡改的计算机可遗漏或伪造，属尽力而为；事件可用 conversation、turn、tool_call、decision 四个 ID 关联，同一回合按 sequence 而非时间戳排序。Enterprise 还可另行导出对话内容（成员与 Bot 消息各上限 32 KiB、托管 MCP 工具输入输出每侧上限 8 KiB，均经秘密清洗，默认关闭，Privacy Mode (Legacy) 团队不能开启），文末给出九条建议告警，如网络控制放宽、组级强制解除、推理钩子未检查、批量删除与拒绝激增。

**保留理由**：事件名全表、server 与 client 两种来源的可信度区分、关联 ID 与建议告警都是总览页没有的，是评估可观测性与取证能力的直接材料。

---

日志与审计

Grok Bot 保留两份记录：审计日志显示人做了哪些变更，**操作记录（Action Recording）**显示 Bot 做了什么。本页列出两者各自记录的事件、它们遗漏了什么，以及值得设置的告警。

## 审计日志与操作记录

| 方面 | 审计日志 | 操作记录（Action Recording） |
| --- | --- | --- |
| 记录什么 | 人做的变更：设置、访问权限、Bot、例程、连接器与计算机 | Bot 做了什么：工具调用、审批、命令、页面访问与发出的消息 |
| 如何开启 | 始终开启，每个团队都如此 | 默认关闭。在 Enterprise 套餐上，在 Grok Bot 页面开启 **Action Recording** |
| 在哪里读取 | 仅 Enterprise：仪表盘中的审计日志页面、CSV 导出，或你的 SIEM | 仅 Enterprise：你自己的收集器，通过 **OpenTelemetry Export** 接收 |
| 遗漏什么 | 提示词、Bot 输出与凭证 | 工具参数与结果、文件路径、消息正文与凭证 |

## 审计日志

审计日志在 Enterprise 套餐上提供。每个事件都记录时间。请求携带这些信息时，它还会写明操作者（actor）、客户端 IP 与应用程序。把 **Application** 筛为 **Grok Bot**，就只显示 Grok Bot 的行。当 Bot 在其所有者的回合中行动时，操作者显示为 `Bot:` 加所有者的邮箱。没有识别出操作者时，Grok Bot 事件显示 `System`。要把日志流式传输到你的 SIEM，请联系 `hi@cursor.com`。

下面的表格列出 Grok Bot 的事件。各事件的字段见[合规与监控](https://docs.grok.com/build/agents-window/enterprise/compliance-and-monitoring)。

### 访问与设置

| 事件 | 触发时机 |
| --- | --- |
| `sand_onboarding` | 为团队开启或关闭 Grok Bot |
| `grok_bot_access_changed` | 组访问在全部成员与选定组之间切换，或组列表发生变化 |
| `team_settings` | 团队设置变更。[**Network Controls**](https://docs.grok.com/grok-bot/security/network-and-connectivity#network-access)（网络控制）的变更使用设置名 `sand_network_egress_mode`、`sand_network_allowlist`、`sand_network_locked` 与 `sand_network_apply_allowlist_to_mcp`。其他 Grok Bot 设置，例如 **Enforce Auto-review**、**Allow Sudo** 与 **Action Recording**，记录在 `team_admin_settings` 下，并带变更前后的值 |
| `grok_bot_group_settings` | 某个组的 Grok Bot 设置变更，包括该组的 **Don't enforce（不强制）** |
| `grok_bot_group_resource` | 创建、更新或删除 **Group Rule（组规则）**，或保存、删除 **Group Setup Script（组安装脚本）** |
| `grok_bot_team_setup_manifest` | 保存或删除 [**Team Setup Scripts**](https://docs.grok.com/grok-bot/security/bot-computers#team-setup-scripts)（团队安装脚本） |
| `sand_trusted_ca_certificates` | Bot 计算机额外[信任的证书颁发机构](https://docs.grok.com/grok-bot/security/bot-computers#trusted-ca-certificates)（trusted certificate authorities）发生变更 |

### 连接器与账号

| 事件 | 触发时机 |
| --- | --- |
| `team_marketplace` | 管理员变更 Team Marketplace（团队市场），它保存你的连接器策略 |
| `mcp_server_config` | 成员或管理员添加、修改或移除 MCP 服务器 |
| `mcp_authentication` | 成员登录连接器、断开连接器，或移除账号 |
| `slack_account_link` | 成员关联或重新关联其 Slack 账号 |
| `grok_bot_delegated_credential` | 管理者（Manager）在 Team Bot 上分享自己的连接器登录，让没有登录的成员也能通过该 Bot 使用它，或该登录被移除 |

### Bot 与例程

| 事件 | 触发时机 |
| --- | --- |
| `grok_bot_created` | Bot 被创建 |
| `grok_bot_lifecycle` | Bot 的资料、可见性或主要状态变更，它被发布到团队或从团队取消发布，或被删除 |
| `grok_bot_skill` | 技能被添加到团队的某个 Bot、在该 Bot 上更新，或从该 Bot 上移除（Team Bot 与成员的个人 Bot 都算） |
| `grok_bot_resource` | 创建、发布或删除 Bot 模板、房间（room）或安装文件（`setup_file`），或其可见性、成员关系变更 |
| `grok_bot_routine` | 例程被创建、更新、开启或关闭，或被删除 |
| `grok_bot_transfer` | Team Bot 移动到组织内的另一个团队。两个团队各得到一行记录 |
| `grok_bot_bulk_transfer` | 一次移动多个 Team Bot 的请求完成 |
| `grok_bot_off_team_owner_action` | 不在该 Bot 所在团队的 Team Bot 所有者删除它，或把它移到另一个团队 |

### 计算机

| 事件 | 触发时机 |
| --- | --- |
| `grok_bot_vm` | 成员的计算机被重置、重建、升级或停止。管理员操作时，该行写明该成员 |
| `grok_bot_vm_bulk` | 批量重建、终止、删除或 **Delete All Grok Bot Data（删除全部 Grok Bot 数据）**操作完成 |
| `grok_bot_machine` | 成员注册、重命名或移除一台用于本地执行的本地计算机 |

### 推理钩子

| 事件 | 触发时机 |
| --- | --- |
| `inference_hooks_config_updated` | 管理员更改推理钩子设置，或熔断器（circuit breaker）重置 |
| `inference_hooks_signing_secret_generated` | 签名密钥被创建或轮换 |
| `inference_hooks_request_denied` | 你的服务器拒绝了模型请求，也包括在**影子模式（Shadow mode）**下 |
| `inference_hooks_request_failed_open` | 请求在没有裁决的情况下继续 |
| `inference_hooks_request_failed_closed` | 在**拦截模式（Block mode）**下检查失败，因此请求被拦截 |
| `inference_hooks_circuit_breaker_tripped` | 反复失败触发了熔断器，因此 SpaceXSI 停止发送检查 |

了解关于[推理钩子](https://docs.grok.com/grok-bot/inference-hooks)的更多信息。

### 语音通话与保留

| 事件 | 触发时机 |
| --- | --- |
| `grok_bot_voice_call` | 语音通话获得凭证、开始或结束 |
| `retention_policy_changed` | 管理员开启、关闭或更改 Bot、计算机或消息的[保留期](https://docs.grok.com/grok-bot/security/data-and-privacy#retention)（retention period） |
| `retention_notice_sent` | Bot 的所有者收到保留策略将删除它的警告 |
| `retention_deleted` | 保留策略删除了 Bot、计算机或消息 |

## 操作记录

在 Enterprise 套餐上，管理员从 Grok Bot 页面开启 **Action Recording**。它默认关闭，**Privacy Mode (Legacy)** 会强制关闭它。这些事件不会出现在审计日志页面上。

要接收它们，请在 **Team Settings（团队设置）**下配置 **OpenTelemetry Export**。每个事件以 `grok_bot_agent_actions` 系列中的一条日志到达你的收集器，标记为 `cursor.surface=grok_bot`。SpaceXSI 还会把这些事件在内部存储中保留 90 天。

| 事件 | 记录什么 |
| --- | --- |
| `cursor.grok_bot.tool_result` | 每次内置工具调用以及它的结束方式 |
| `cursor.grok_bot.tool_decision` | 谁允许或拒绝了工具调用：成员、自动审查（Auto-review）、钩子（hook），或没有检查 |
| `cursor.grok_bot.mcp_tool_call` | 一次连接器调用：服务器、工具、结果与时长 |
| `cursor.grok_bot.shell_command` | 一条 shell 命令，含清除秘密后的文本、退出码与时长 |
| `cursor.grok_bot.browser_navigation` | Bot 的浏览器打开的页面 |
| `cursor.grok_bot.browser_download` | 在 Bot 的浏览器中下载的文件 |
| `cursor.grok_bot.computer_use_session` | 一次计算机使用会话：动作与截图数量，以及时长 |
| `cursor.grok_bot.file_transfer` | 在 Bot 的计算机与成员的机器或云账号之间移动的文件 |
| `cursor.grok_bot.message_delivery` | Bot 发出的消息、目的地类型，以及是否送达 |
| `cursor.grok_bot.routine_run` | 一次已完成的例程运行：触发方式、结果与时长 |
| `cursor.grok_bot.guardrail` | 检测到循环、站点拦截 Bot、一次审批请求及其等待，或推理钩子拒绝某个回合 |
| `cursor.grok_bot.delegation` | Bot 交给子智能体或 Cloud Agent 的工作，以及结果 |
| `cursor.grok_bot.voice_call` | 语音通话开始、结束，或向 Bot 请求工具 |
| `cursor.skill.activated` | Bot 读取过的技能 |

操作记录事件携带元数据，而不是内容。工具参数与结果、文件路径与名称、消息正文与收件人、凭证，从不落在这类事件上；要发送内容，见[对话内容](#conversation-content)。shell 命令文本会包含在内，经秘密清洗，上限为 8 KiB。

浏览器 URL 保留协议、主机与路径，另加页面标题。它们去掉查询字符串、片段与凭证，路径中的令牌会被打码。有些站点操作只记录主机名。

### 各事件的可信程度

每个事件都在 `cursor.grok_bot.provenance` 中说明它来自哪里：

* **server：**SpaceXSI 服务器观察到了它，所以 Bot 无法遗漏它。SpaceXSI 服务器运行的连接器调用、例程运行与语音通话属于服务器事件。
* **client：**Grok Bot 运行时报告的。把这些当作尽力而为，因为被篡改的计算机可以遗漏事件，也可以添加虚假事件。

### 关联事件

* **同一个 Bot：**`cursor.conversation.id`
* **同一个回合，包括它的模型请求：**`cursor.grok_bot.turn.id`
* **一次工具调用产生的每一行：**`cursor.grok_bot.tool_call.id`
* **一次审批请求、等待与回答：**`cursor.grok_bot.decision.id`

对一个回合的事件按 `cursor.grok_bot.event.sequence` 排序，而不是按时间戳。了解关联事件的更多信息，见 [OpenTelemetry Export](https://docs.grok.com/build/agents-window/enterprise/opentelemetry-export)。

## 对话内容

在 Enterprise 套餐上，**OpenTelemetry Export** 还可以发送成员与 Bot 说过的话。它默认关闭，处于 **Privacy Mode (Legacy)** 的团队不能开启它。要开启它，先为团队选择加入（opt in），然后在目的地上开启 **Conversation content（对话内容）**。**Tool I/O（工具输入输出）**是第三个开关。在 Grok Bot 上，它只覆盖托管的 MCP 调用，不包括计算机上的 MCP 服务器或内置工具。

| 事件 | 记录什么 |
| --- | --- |
| `cursor.conversation.user_message` | 成员的消息，经秘密清洗，上限 32 KiB |
| `cursor.conversation.assistant_message` | Bot 的回复，经秘密清洗，上限 32 KiB |
| `cursor.conversation.tool_io` | 连接器调用的参数或结果，经秘密清洗，每侧上限 8 KiB |

开启这些会在审计日志中写入 `customer_telemetry_content_opt_in` 与 `customer_telemetry_destination` 事件。

## 建议告警

在你的 SIEM 或收集器中设置这些：

* **网络控制被放宽：**`sand_network_egress_mode` 或 `sand_network_locked` 发生变更的 `team_settings`。
* **Grok Bot 设置变更：**设置为 `team_admin_settings` 的 `team_settings`。比较变更前后的值，看是否有 Allow Sudo 被开启、Action Recording 被关闭这类变化。
* **某个组的强制被解除：**`grok_bot_group_settings`。
* **访问范围被放宽：**新模式为全部成员的 `grok_bot_access_changed`。
* **推理钩子未在检查：**`inference_hooks_request_failed_open` 与 `inference_hooks_circuit_breaker_tripped`。
* **内容被拦截：**`inference_hooks_request_denied`，或 kind 为 `inference_hook` 的 `cursor.grok_bot.guardrail`。
* **Team Bot 离开团队：**`grok_bot_off_team_owner_action` 与 `grok_bot_transfer`。
* **批量删除：**`grok_bot_vm_bulk`。
* **反复拒绝：**结果为 `denied` 的 `cursor.grok_bot.tool_decision` 行激增。
