---
title: "DevelopersIO 实测：从 Claude Duet 启动 Claude Code 会话"
linkTitle: "Duet联动Claude Code实测"
date: 2026-12-11
originalTitle: "Claude Code v2.1.345 の主要アップデート - Claude Duet と Claude Code の連携"
sourceUrl: "https://dev.classmethod.jp/articles/20261211-cc-updates-v2-1-345/"
author: "石川覚"
publisher: "DevelopersIO（Classmethod）"
language: "ja"
fidelity: "全文"
translation: "已翻译"
collectedAt: 2026-12-11
tags: [实测评测, 连接器, 持续执行]
products: [claude-duet]
---

{{< source-info >}}

**收录说明**：直接下载全文存档。前半为 Claude Code v2.1.345 更新汇总与 Duet 去候补的官方复述，后半为作者本人实测；整篇照录，判断时以后半为准。

**内容摘要**：作者在 Web 版 Duet 中新建 Claude Code 云端会话、选仓库下指令，再在 Duet 主聊天里让其给该会话传话。官方称 Duet 可无需每次许可卡给 Claude Code 会话发消息，实测第一次发送仍弹出确认卡，含「总是允许」开关与上下文共享说明。选「仅本次允许」后，Duet 先用会话已有记录抢答、再转报正式回复；claude.ai/code 侧可见该会话及跨会话消息记录。

**保留理由**：去候补后首篇 Duet 与 Claude Code 联动的一手实测，确认卡与官方说法出入一处为已收资料所无。

---

## Claude Code v2.1.345 的主要更新——Claude Duet 与 Claude Code 的联动

本文解说 Claude Code v2.1.345 的主要更新。今天，刚结束研究预览（research preview）的 Claude Duet 可以从里面启动 Claude Code 会话，我试着做了一遍从启动会话到发送消息的流程。此外还汇总了工作流（workflow）的恢复、auto mode 审批的重新审视，以及更新前需要确认的破坏性变更（breaking change）。

[Claude](/tags/claude/)[Claude Code](/tags/claude-code/)[更新](/tags/updates/)

[![](images/img-01-0b4845.webp)石川覚](/author/ishikawa-satoru/)

2026.12.11

我是云事业统括本部的石川。Claude Code 的 v2.1.345（2026-12-10 发布）已经发布。同一天 Claude Duet 结束了研究预览，可以从 Duet 启动 Claude Code 会话了，所以这次也实际试了一下。

上一次的更新文章在这里。

<https://dev.classmethod.jp/articles/20261210-cc-updates-v2-1-341/>

### 更新摘要

v2.1.345 共包含 105 项变更。细分为新增（Added）16 项、修复（Fixed）52 项、改进（Improved）11 项、变更（Changed）26 项。CHANGELOG 中明确标注 breaking 的变更共有 6 项，其中 5 项面向自托管运行器（self-hosted runner）。面向 VS Code 扩展的变更 10 项，面向 Claude Code on the web 的变更 7 项。

另外，v2.1.342〜v2.1.344 在 npm 和 CHANGELOG 中都不存在。此外，截至 2026-12-11，v2.1.345 发布在 npm 的 dist-tag `next` 上，`latest` 是 v2.1.341。

### 相关话题：Claude Duet 结束研究预览

以下内容是 Claude Code 的 CHANGELOG 中没有记载的、claude.com 同日（2026-12-10）的发布。

<https://x.com/ClaudeDevs/status/2131092474659541373>

Claude Duet 结束了研究预览。发布内容如下。

- 对象为 Pro・Max・Ultra・Team 套餐，可在 iOS・Android・Mac・Web 上使用。EEA・英国・瑞士不在范围内
- 在 Team 套餐中将于 2026-12-17 生效。所有者也可以让它提前生效，或保持关闭
- Enterprise 套餐可以申请私有测试版（private beta）
- 默认模型为 Claude Opus 5.5
- 在 Claude Duet 中的工作，适用与 Claude、Claude Code 相同的套餐用量上限

关于与 Claude Code 的联动，说明了以下两点。

- 可以从应用启动 Claude Code 的会话或项目，并选择它能读取什么、能操作什么
- Claude Duet 可以向 Claude Code 的会话或项目发送消息，而无需每次弹出许可卡（permission card）。每条消息由自动模式（Auto mode）检查，对于重要的请求会向用户确认

### 值得关注的更新

#### 新功能：在 /workflows 中恢复失败、停止的工作流

在 `/workflows` 中按 `p`，现在可以恢复失败的工作流或停止的工作流了。已完成的 agent 不会重新执行。

中途停止或失败的工作流，也能在不重新执行已完成 agent 的情况下从断点继续，因此 agent 数量越多的工作流，越能节省等待时间与用量。

#### 新功能：VS Code 扩展新增引用终端与标签页的工具

VS Code 扩展新增了两个工具：让 Claude 引用最近的终端命令及其输出的工具，以及列出已打开标签页的工具。可以通过许可规则（allow rule）让它们每次都请求确认，或将其禁用。

这样一来，把终端错误输出粘贴到聊天里的麻烦就减少了；但输出中也可能含有秘密信息，所以建议先决定好是否在许可规则中设为请求确认。

#### 新功能：/login 新增 Workforce Identity 与 Microsoft Entra ID 登录

面向由 Anthropic 的 Enterprise Admin Console 管理的组织，现在可以在 `/login` 中通过 Workforce Identity（Vertex AI）和 Microsoft Entra ID（Foundry）登录了。这会替代通过 gcloud 或 az 登录。Workforce Identity 的管理员需要在用户更新之前，把重定向地址注册到身份提供商处（参见后文「破坏性变更与需应对事项」）。

对于使用 Workforce Identity 登录的组织，如果管理员没有在用户更新前完成注册，用户将无法登录，因此请注意更新的顺序。

#### 问题修复：修复 Node.js 18・20 下 npm install 装入旧版本的问题

修复了在 Node.js 18 和 20 下执行 `npm install` 时会安装 6 月发布的 2.1.197 的问题。如果没有固定版本，则会装入当前版本。

在 Node.js 18・20 环境下用 npm 安装且没有固定版本的朋友，不妨用 `claude --version` 确认一次，看看自己是否无意中一直在用旧版本，这样比较安心。

#### 安全：重新审视自动模式的审批路径

在自动模式中，通过技能（skill）、命令（command）、agent 的 hook 进行的审批现在会被忽略。配置文件与插件的 hook 仍然可以作为审批。此外，被沙箱化（sandbox）的 Bash 命令也和其他命令一样会被检查，不再能通过 `sandbox.autoAllowBashIfSandboxed` 获得批准（配置示例见后文）。

在自动模式与沙箱的组合下让 Bash 自动获得批准的朋友，以及通过技能 hook 进行审批的朋友，更新后可能会遇到更多确认，因此需要重新审视许可规则。

#### 安全：托管设置（managed settings）新增 WebFetch 与沙箱的管理项

managed settings 新增了以下 2 项。

- `permissions.webFetchAllowRulesSkipAsk`：即使存在对其他所有站点请求确认的规则，已获许可的站点也会在无需确认的情况下获取
- `sandbox.allowManagedExcludedCommandsOnly`：只有管理员才能把命令排除在沙箱之外

对于分发 managed settings 的管理员来说，现在可以在管理员一侧决定 WebFetch 的许可站点和沙箱的排除命令，这一点很有用。

### 更新内容

#### 新功能

- 在 `/workflows` 中按 `p`，现在可以恢复失败或停止的工作流了。已完成的 agent 不会重新执行
- 在全屏模式（fullscreen mode）下，现在可以不拖动，而用 Shift-click 选择文本。点击起始位置，然后 Shift-click 结束位置。在会把 Shift-click 传给 Claude Code 的终端中可用
- 面向订阅用户，新增了通知，告知 fast mode 会消耗使用额度（usage credits）。在 fast mode 开启时的启动过程中以及通过 `/fast` 时显示
- 新增了一套机制：对于 safeguards 判定为密码分析（cryptanalysis）的消息，自动切换模型。Fable 5.2 切换为 Fable 5.1，Opus 5.5 切换为 Opus 5
- 面向由 Anthropic 的 Enterprise Admin Console 管理的组织，在 `/login` 中新增了 Workforce Identity（Vertex AI）与 Microsoft Entra ID（Foundry）登录。它们会替代通过 gcloud 或 az 登录
- 在 managed settings 中新增了 `permissions.webFetchAllowRulesSkipAsk`。设置后，即使存在对其他所有站点请求确认的规则，已获许可的站点也会在无需确认的情况下获取
- 在 managed settings 中新增了 `sandbox.allowManagedExcludedCommandsOnly`。设置后，只有管理员才能把命令排除在沙箱之外
- 在 tool・permission・Stop 各类 hook 接收的信息中新增了 `model` 与 `context_window.context_window_size`
- 在 OpenTelemetry 中新增了：在任何提供商下都用相同名称表示模型的 `canonical_model`、每个请求的成本与上下文窗口大小，以及未能加载的插件的事件
- 在 Bedrock 与 Vertex 中，当区域（region）设置与模型不匹配，或模型设置中只有一部分带有 `[1m]` 时，现在会显示警告
- [VS Code] 新增了让 Claude 引用最近终端命令及其输出的工具，以及列出已打开标签页的工具。可以通过许可规则让它们每次都请求确认，或将其禁用
- [Claude Code on the web] 在大多数新的云会话与 Remote Control 会话中，为正在运行的子 agent（subagent）面板新增了消息输入框（Remote Control 需要 Claude Code v2.1.339 或更高版本）
- [Claude Code on the web] 在自托管环境中，当排队等待的会话已经被从已失败的运行器中移除时，为管理员新增了「Retry on any runner」选项
- [Remote Control] 在 claude.ai/code 的模型菜单中新增了 Fast mode 开关。会在可使用 fast mode 的会话中显示（需要 Claude Code v2.1.340 或更高版本）
- [Claude Tag] Slack 的 Claude Tag 在 Team 套餐和 Enterprise 套餐中从 beta 转为一般提供（GA）

#### 改进

- 改进了启动速度，提示符最多可以提前 2 秒显示
- 在屏幕阅读器模式（screen reader mode）下，MCP 的提问与表单、标签页、`/diff` 现在会朗读选中的项目。在提示符中可以用 Ctrl+C 清空文本栏
- 在屏幕阅读器模式下，现在可以用上下键在 `/` 和 `@` 的候选中移动。只有在用方向键选择或输入完整名称时，按 Enter 才会执行命令
- 自动生成的会话标题现在能体现工作的目的
- 经 `ANTHROPIC_BASE_URL` 代理时，子 agent 状态行使用的 token 大幅减少
- 更改了计划模式（plan mode）的行为。由 Claude 判断是否使用 Explore agent 与 Plan agent，只有在合适的推进方式不明确时才会提议 plan mode
- 更改了 Claude 提问之后的行为。同一回复中原本计划的其他动作不会被执行，Claude 会根据回答重新判断
- 更改了自动记忆（auto memory），把行为改了回去：基于像「提交后就一定要 push」这样被记住的许可，可以不每次都确认就行动
- 把 `/release-notes` 改为 `/changelog`。它会显示上次更新以来的变更，也可以搜索。旧名称仍然可用
- `claude login` 和 `claude logout` 现在不再启动会话，而是提示使用 `claude auth login` 和 `claude auth logout`
- 在 Bedrock 与 Vertex 的 `/model` 中，改为也会在列表中显示比通过 `ANTHROPIC_DEFAULT_OPUS_MODEL` 等设置固定的版本更旧的版本。要自定义列表，请使用 `modelPicker`
- 在 macOS 的 managed preferences 配置文件中，`Settings` 下的 `cleanupPeriodDays` 与 `desktopSessionCleanupPeriodDays` 再次像 2.1.341 之前那样被忽略。这些需要设置在 `Settings` 之外
- 在 macOS 的 computer use 中，输入新提示词时，可以再次使用过去 24 小时内已许可的应用
- 沙箱改为会在 PATH 中查找 `@anthropic-ai/sandbox-runtime`。如果 Java 工具无法连接网络，请加上 `--prefix ~/.npm-global` 重新安装
- 这是面向 Claude Desktop 管理员的变更。当仅通过 `allowedWorkspaceFolders` 启用沙箱时，Code 标签页中经沙箱化的命令又可以读取已保存的 SSH 或云登录信息了
- 在 Windows 上，当 `~/.claude` 链接到网络共享等某些配置下，`claude purge` 改为保留数据并以退出状态 1 结束。应当删除的内容会在输出中列出
- [VS Code] 改进了 Claude 回复过程中的 CPU 使用率，以及打开长的、已压缩会话的速度
- [VS Code] 在狭窄的聊天面板中，许可提示和提问的 No 与 Submit 更不容易跑到屏幕外了
- [Claude Code on the web] 通过 /autocompact 设置的大小，现在会在使用同一模型的后续大多数云会话中保存（在终端和 VS Code 中需要 v2.1.340 或更高版本）
- [Claude Code on the web] 在单次、Run now、API 触发的计划任务执行中，启动时的大多数临时问题现在会重试，而不是失败
- [Claude Code on the web] 云会话无法访问目标仓库时显示的卡片，现在可以显示仓库名称，并且通过「See how to fix」可以打开 GitHub 访问检查
- [Claude Code on the web] 在 GitHub 邮箱未验证、无法读取仓库或分支时显示的消息中，新增了前往 GitHub 邮箱设置的链接

#### 面向自托管运行器的变更

标注为 breaking 的变更汇总在后文「破坏性变更与需应对事项」中。

- 新增了关于会话启动各步骤耗时的日志行与指标，以及关于失败的 `PreToolUse` hook 未检查的工具调用的日志行与指标
- 新增了警告：当 Anthropic 停止尝试为某个会话启动运行器时，以及当 `--exec-path` 指定了无法执行的文件时
- 在保留的磁盘上恢复指定了 `--push-outcome-on-release` 的会话时，旧文件的副本可能导致在提交时撤销同事的工作。请为每个会话使用新的磁盘
- 使用 `--push-outcome-on-release` 时，如果 push 较慢，会话可能被保留最多 15 分钟。停止运行器至少要预留 110 秒
- 按需运行器会持续尝试注册，在此期间 `/healthz` 不会响应。请为 liveness probe 设置 2 分钟以上的宽限
- 主机 `settings.json` 中的后台 hook，即使项目中存在相同的 hook 也会被执行。如果没有集中到一处，可能会执行两次
- 更改了告警可能正在比对的日志行。运行器退出时请检查 `account workload drained`，此外还有 `RefreshToken call:` 与 `IssueSessionToken call:`

#### 修复（主要项）

主要摘录与稳定性、操作性相关的修复。

- **修复 npm install 会安装旧版本的问题**：修复了在 Node.js 18 和 20 下执行 `npm install` 时会安装 6 月发布的 2.1.197 的问题。如果没有固定版本，则会装入当前版本
- **修复在大型 MCP 工具下卡在「Prompt is too long」无法继续的问题**：修复了当 MCP 工具过大、无法容纳在一次请求中时，对话会一直停在「Prompt is too long」而无法继续的问题（anthropics/claude-code#102389）
- **修复 MCP 服务器在修正配置后仍被跳过的问题**：修复了 MCP 服务器的配置修正后仍会被跳过最多 15 分钟的问题，以及从睡眠恢复时对本地 MCP 服务器的长调用会超时的问题
- **修复停止本地 MCP 服务器时会终止无关程序的问题**：修复了在 macOS 与 Linux 上，Claude Code 停止本地 MCP 服务器时可能会终止无关程序的问题
- **修复 rewind 会覆盖用户自身修改的问题**：修复了在 Claude 的文件编辑被拒绝后，rewind 会覆盖用户对该文件所做修改的问题
- **修复后台 hook 的失败不显示的问题**：修复了后台 hook 在无通知的情况下失败的问题。现在会显示失败，并且以退出码 2 结束的 `async` hook 的消息会传给 Claude
- **修复在 worktree 中普通 Bash 命令被拒绝的问题**：修复了 worktree 的会话与子 agent 会拒绝循环、`source` 等普通 Bash 命令的问题
- **修复编辑大文件时内存使用量增大的问题**：修复了 Claude 编辑非常大的文件的会话中，每次提示时内存使用量都会增大的问题
- **意外令人高兴的修复**：在 Windows 上，修复了日文、中文、韩文命令输出乱码的问题，以及 PowerShell 中下载和 zip 命令较慢的问题。对于在日文环境的 Windows 上使用 Claude Code 的朋友，这是直接关系到显示可读性的修复
- 除此之外，还修复了插件与插件市场（marketplace）、Bedrock・Vertex・Foundry 下的 `/model`、子 agent 与 worktree、Remote Control 与云会话、VS Code 扩展、自托管运行器等大量细小的问题。

#### 破坏性变更与需应对事项

##### CHANGELOG 中明确标注 breaking 的变更（6 项）

**带有无效值的托管 `sandbox` 设置不再被忽略**（CHANGELOG 的表述为「breaking, since 2.1.283」）

带有无效值的托管 `sandbox` 设置不再被忽略，可能会限制命令或阻止启动。用 `claude doctor` 可以列出这类值的大部分。以下是 CHANGELOG 表述中 2.1.283 前后行为差异的示例。

更改前：

```
managed settings 的 sandbox 中有无效值 → 该值被忽略
```

更改后：

```
managed settings 的 sandbox 中有无效值 → 不再被忽略，可能会限制命令或阻止启动
确认：claude doctor（列出大部分无效值）
```

**自托管运行器的 breaking 变更（5 项）**

| 对象 | 变更后的行为 | 受影响的条件・应对 |
| --- | --- | --- |
| Claude Code 传给 git 的内容 | 传给 git 的内容发生了变化 | 如果放置了自定义的 `git` 脚本代替 git，并阻止未知操作，会话或插件的安装可能会失败 |
| 运行器的 `--base-dir`（macOS・Linux） | 可以编辑该目录的会话的条件发生了变化 | 其他被沙箱化的会话需要在该目录内启动，或在用户设置或 managed settings 中获准 |
| `--hooks-dir` | 如果该文件夹的挂起或错误持续 60 秒，运行器或会话可能会启动失败 | 适用于指定了 `--hooks-dir` 的运行器 |
| 包装器的 `--system-prompt`・`--append-system-prompt`（breaking, in 2.1.283） | 文本会被追加到服务器的提示词中 | 要替换的话，请使用各标志的 `-file` 形式 |
| 位于检查 TLS 的代理之后的 Anthropic 管理的 git（breaking, since 2.1.283） | `GIT_SSL_NO_VERIFY` 可能不再够用 | 在 `GIT_SSL_CAINFO` 中指定代理的 CA 文件 |

关于 `--system-prompt` 的处理，以下是 2.1.283 前后行为差异的示例（`-file` 形式的标志名，已通过 v2.1.345 的 `claude --help` 中 `--system-prompt[-file]` 的表述确认）。

更改前（原本打算替换而指定的示例）：

```
--system-prompt "独自のシステムプロンプト"
```

更改后：

```
## 文本会被追加到服务器的提示词中
--system-prompt "独自のシステムプロンプト"
## 要替换的话使用 -file 形式
--system-prompt-file ./prompt.txt
```

在检查 TLS 的代理之后使用时的配置示例（CA 文件的路径为示例）。

更改前：

```
export GIT_SSL_NO_VERIFY=true
```

更改后：

```
export GIT_SSL_CAINFO=/path/to/proxy-ca.pem
```

##### 行为变更与更新前的应对（未标注 breaking）

以下 3 项在 CHANGELOG 中没有写 breaking，但会影响既有设置与运维，因此汇总在这里。

**自动模式现在会忽略技能・命令・agent 的 hook 审批**

|  | 更改前 | 更改后 |
| --- | --- | --- |
| 技能・命令・agent 的 hook 审批 | 在自动模式中也被视为审批 | 被忽略 |
| 配置文件与插件的 hook 审批 | 被视为审批 | 仍然被视为审批 |

**在自动模式中，被沙箱化的 Bash 命令现在也会被检查**

以下是配置示例。

```
{
  "sandbox": {
    "autoAllowBashIfSandboxed": true
  }
}
```

更改前，即使在自动模式中，该设置也会让被沙箱化的 Bash 命令获得批准。更改后，在自动模式中该设置不会带来自动批准，这些命令会与其他命令一样被检查。如果对 `Bash` 整体设有 ask 规则，这些命令也会请求确认。

**Workforce Identity 的管理员需要在用户更新前注册重定向地址**

使用 `/login` 的 Workforce Identity 登录时，需要在用户更新之前，把以 `/gateway-sign-in/callback` 结尾的重定向地址注册到身份提供商处。如果不注册，用户将无法登录。

### 试着从 Claude Duet 启动 Claude Code 会话

我从 claude.ai 的 Web 版 Claude Duet 启动了 Claude Code 的云会话，并试着从 Duet 向该会话发送消息。Duet 的界面操作由笔者手动完成，Claude Code 一侧的记录在 claude.ai/code（Claude Code on the web）中确认。没有使用 Claude Code 的 CLI。图片中的邮箱地址、组织名、仓库名、日程等均已涂黑。

本次操作的流程如下。

#### 打开 Duet

claude.ai 侧边栏的「其他」中有「Claude Duet」，点击后会在新标签页中打开。

![](images/img-02-262174.webp)

在 Web 上继续后，会显示 5 步引导（onboarding）。第 2 步说明，由于已连接到 Claude 账户，可以跨聊天、项目、编码会话进行联动，示例中包含「已确认 Claude Code」。画面底部显示会适用当前套餐的用量上限。

![](images/img-03-d151bd.webp)

第 3 步说明数据的处理方式。其中写到会读取聊天、项目、编码会话，并对其中的一部分进行操作；组织的所有者可能可以读取 Claude 的笔记，或查看 Claude Duet 的其他数据。

![](images/img-04-4bb1a7.webp)

第 4 步有注意事项：虽然设计上会在共享机密信息或进行重要操作前请求确认，但也可能有所疏漏。最后一步显示：在 claude.ai 中已连接的连接器（connector）会原样继承，并且包括健康、金融相关连接器在内，几乎所有连接器都可以在无需确认的情况下读取或操作。

![](images/img-05-e6b36f.webp)

#### Duet 的主页

结束引导后，Duet 根据已连接连接器（Gmail・日历・Slack）的内容总结了笔者的工作倾向，并以建议任务的形式显示「我已把 3 个想法放在任务页面上了」。

![](images/img-06-6f222b.webp)

#### 启动 Claude Code 会话

从侧边栏的「会话」创建新会话时，会打开「启动 Claude Code 会话」对话框。位置选择「云」后，会显示仓库选择栏和首条消息输入栏。要「在自己的电脑上」启动会话时，画面显示需要在该设备上进行本人确认。画面中权限模式选择的是「自动」。

![](images/img-07-2a8ea1.webp)

选择用于验证的仓库，输入「请讲解一下这个仓库」并启动会话。会话在 Duet 的画面内以「Repository overview」为标题打开，并显示「云・已解决」。返回的是读取了仓库内容（仅 `CLAUDE.md`）及其中所写规则后的解说。画面底部的输入栏为「向 Claude Code 发送消息」，权限模式为「自动」，模型为「Opus 5.5・中」。

![](images/img-08-4ea54e.webp)

#### 从 Duet 向会话发送消息

在 Duet 的主聊天中委托「告诉 Repository overview 会话，让它说说工作分支名」时，发送前弹出了确认卡。卡片上有：发送目标（Repository overview）、Duet 生成的文面（「请告诉我工作分支名。」）、以该会话的收发为对象的「始终允许消息」开关，以及「拒绝」「仅本次允许」按钮。同时注明：Duet 聊天的上下文有时会与会话共享，即使删除 Duet 的聊天，该上下文也不会从会话中删除。

官方发布中说明可以无需每次的许可卡发送消息，但本次第一次发送时弹出了确认卡。也可以开启「始终允许消息」。

![](images/img-09-6d03d4.webp)

选择「仅本次允许」后，Duet 回复说「已经传达了。有回音我会告诉您。」在等待回复期间，它先从会话此前的记录中把工作分支名告诉了我，之后又汇报了来自会话的回复：「Repository overview 回信了。工作分支是 claude/amazing-tesla-ohon5r。文件还没有修改，所以分支既没有创建也没有 push。」

![](images/img-10-2a61f8.webp)

#### Claude Code 一侧的记录

打开 claude.ai/code 后，从 Duet 启动的「Repository overview」排在会话列表中。会话中，从 Duet 收到的消息显示为「来自其他会话的消息　Project coordinator ("Claude")」，接着还留下了「已向其他会话发送消息」的回复记录。

![](images/img-11-b839c6.webp)

另外，如果从 Duet 画面内打开的会话的输入栏发送同样的委托，Claude Code 会判断「Repository overview」就是自己的会话，因此不发送消息，而是在原地回答。要通过 Duet 向会话传话时，请从 Duet 的主聊天委托。

Duet 会把委托换个说法发给 Claude Code 会话，再把回复汇总报告，一路推进到这里，所以在并行运行多个 Claude Code 会话时，似乎可以把状况确认交给 Duet。

### 最后

v2.1.345 的 105 项变更中有 52 项是修复，其中还包含自动模式与沙箱审批行为的变更、自托管运行器的破坏性变更等管理员在更新前应当确认的项目。同一天 Claude Duet 结束了研究预览，现在可以从 Duet 启动 Claude Code 会话并下达指示了。除了直接操作 Claude Code 的场景之外，从其他应用把工作委托给 Claude Code 的用法似乎也会增多。

使用自动模式、沙箱、自托管运行器的朋友，请在确认「破坏性变更与需应对事项」之后再更新试用。

### 参考文献

<https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md>

<https://code.claude.com/docs/en/changelog>

<https://www.npmjs.com/package/@anthropic-ai/claude-code>

<https://claude.com/changelog/claude-duet-out-of-research-preview>

<https://claude.com/resources/articles/claude-duet-waitlist-lifted>

<https://dev.classmethod.jp/articles/20261210-cc-updates-v2-1-341/>
