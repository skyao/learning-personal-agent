---
title: "OpenClaw 智能体运行时"
linkTitle: "OpenClaw 运行时"
date: 2026-10-03
originalTitle: "Agent runtime"
sourceUrl: "https://docs.openclaw.ai/concepts/agent"
altUrls: ["https://github.com/openclaw/openclaw/blob/main/docs/concepts/agent.md"]
author: "未署名"
publisher: "OpenClaw"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-06
updatedAt: "2026-10-03"
dateNote: "文档页不标日期；取 GitHub 仓库中该文件最后一次提交的日期（2026-10-03）"
tags: [概念与演进, 运行环境, 记忆与上下文]
products: []
---

{{< source-info >}}

**收录说明**：用户 2026-12-06 决定为「概念与演进」主题（第三阶段总览篇的前置任务）收录；旧仓库 learning-ai-agent 总览篇的演进与定义部分引用过此文。取自文档站为每页提供的 Markdown 版（页面地址加 `.md`），删去文件头的文档元数据（summary、read_when）。OpenClaw 不在跟踪清单中，作为参照对象收录官方文档，`products` 留空。文档会持续修改，按原文更新规则处理。

**内容摘要**：OpenClaw 文档站的 agent 运行时页：OpenClaw 自带一个嵌入式 agent 运行时（embedded agent runtime），包含内置 agent 循环、工具接线和提示词组装，而非把回合委托给外部 harness 进程。每个 agent 有单一 workspace 目录作为工具与上下文的唯一工作目录，并有自己的 bootstrap 文件和会话存储。工作区中的 AGENTS.md、SOUL.md、IDENTITY.md、USER.md、BOOTSTRAP.md、MEMORY.md 在新会话首回合注入系统提示词。技能（skills）从工作区、`~/.agents/skills`、`~/.openclaw/skills` 等位置按优先级加载；会话记录存于 SQLite；运行中到达的消息默认被「引导」（steer）进当前运行，并可用 /queue 命令改变行为。

**保留理由**：个人智能体运行时的官方说明：以工作区文件承载人设与记忆、技能加载优先级、会话存储与运行中插话的处理。

---

OpenClaw 提供一个**嵌入式 agent 运行时（embedded agent runtime）**：内置的 agent 循环、工具接线和提示词组装，不同于把回合委托给外部 harness 进程。每个已配置的 agent（运行多个 agent 见[多 agent 路由（Multi-agent routing）](/concepts/multi-agent)）都有自己的工作区（workspace）、bootstrap 文件和会话存储。本页介绍该运行时约定：工作区必须包含什么、哪些文件会被注入，以及会话如何基于它完成 bootstrap。

## 工作区（必需）

每个 agent 使用单一工作区目录（`agents.defaults.workspace`，或每个 agent 的 `agents.entries.*.workspace`）作为其工具与上下文的**唯一**工作目录（`cwd`）。

推荐：如缺少 `~/.openclaw/openclaw.json`，使用 `openclaw setup` 创建它并初始化工作区文件。

完整工作区布局 + 备份指南：[Agent 工作区（Agent workspace）](/concepts/agent-workspace)

如果启用了 `agents.defaults.sandbox`，非 main 会话可用 `agents.defaults.sandbox.workspaceRoot` 下的每会话工作区覆盖它（见[网关配置（Gateway configuration）](/gateway/configuration)）。

## Bootstrap 文件（注入）

在工作区内，OpenClaw 期望有这些用户可编辑文件：

| 文件 | 用途 |
| -------------- | ---------------------------------------------------- |
| `AGENTS.md`    | 操作指令 +「记忆」 |
| `SOUL.md`      | 人设、边界、语气 |
| `IDENTITY.md`  | Agent 名称/氛围/表情符号 |
| `USER.md`      | 用户资料 + 首选称呼 |
| `BOOTSTRAP.md` | 一次性首次运行仪式（完成后删除） |
| `MEMORY.md`    | 根目录的长期记忆文件，如存在 |

新会话的首个回合，OpenClaw 把这些文件的内容注入系统提示词的项目上下文（Project Context）。`MEMORY.md` 仅在它存在于工作区根目录时才注入。

空文件会被跳过。大文件会被裁剪和截断，并带一个标记，以使提示词保持精简（读取文件可获得完整内容）。缺失的文件（`MEMORY.md` 除外）则注入一行「missing file」标记。`openclaw setup` 会为它创建一个安全的默认模板。

`BOOTSTRAP.md` 只为**全新的工作区**创建（不存在其他 bootstrap 文件）。在它待处理期间，OpenClaw 把它保留在 Project Context 中。OpenClaw 为初始仪式添加系统提示词中的 bootstrap 指导，而不是把文件复制到用户消息中。如果你在完成仪式后删除它，之后重启时不会重新创建它。

工作区被观察到之后，OpenClaw 把其设置状态和证明（attestation）存储在共享 SQLite 数据库 `~/.openclaw/state/openclaw.sqlite` 中。如果最近已证明的工作区消失或被清空，启动时会拒绝静默地重新播种（reseed）`BOOTSTRAP.md`。请恢复工作区，或使用完整的 onboard 重置，以便工作区与其数据库状态一起被清除。

较旧版本使用工作区 JSON 和 `.attested` 附属文件（sidecar files）。运行时不读取这些文件。运行 `openclaw doctor --fix` 来校验它们、把其状态导入 SQLite，并在导入的行经验证后删除每个源文件。

要完全禁用 bootstrap 文件创建（适用于预先播种的工作区），设置：

```json5
{ agents: { defaults: { skipBootstrap: true } } }
```

## 内置工具

核心工具（read/exec/edit/write 及相关系统工具）始终可用，但受工具策略约束。`apply_patch` 对 OpenAI 模型默认开启，并由 `tools.exec.applyPatch`（`enabled`、`workspaceOnly`、`allowModels`）控制。`AGENTS.md` 的 `## Tools` 一节**不**控制哪些工具存在。它是关于*你*希望如何使用它们的指导。

## 技能

OpenClaw 从以下位置加载技能（skills）（优先级最高者在前）：

- 工作区：`<workspace>/skills`
- 项目 agent 技能：`<workspace>/.agents/skills`
- 个人 agent 技能：`~/.agents/skills`
- 托管/本地：`~/.openclaw/skills`
- 捆绑（随安装提供）
- 额外技能文件夹：`skills.load.extraDirs`

技能根目录可以包含分组文件夹，例如 `<workspace>/skills/personal/foo/SKILL.md`。该技能仍以其扁平的 frontmatter 名称对外提供，例如 `foo`。

技能可由配置/环境变量控制是否启用（见[网关配置](/gateway/configuration)中的 `skills`）。

## 运行时边界

嵌入式 agent 运行时由 OpenClaw 所有：模型发现、工具接线、提示词组装、会话管理和渠道投递共享一个集成的运行时表面。

## 会话

会话行存储在每个 agent 的 SQLite 数据库中：

- `~/.openclaw/agents/<agentId>/agent/openclaw-agent.sqlite`

转录 JSONL 文件仍可位于 `~/.openclaw/agents/<agentId>/sessions/` 下，作为旧版迁移输入、已删除或已重置的归档、导入、导出和支持工件。活跃的 agent 历史与会话行一起存储在 SQLite 中。会话 ID 是稳定的，由 OpenClaw 选择。OpenClaw 不读取其他工具的会话文件夹。

## 流式传输期间的引导

运行中途到达的入站提示词默认被引导（steer）进当前运行。OpenClaw 运行时会在引导能够跳过一条 assistant 消息尚未开始的顺序尾部之前，先启动该消息的第一个可执行工具调用。流式批次共享该消息的已启动状态。并行批次始终运行，不会因引导而跳过，正在运行的工具也会继续。每个批次安定下来后，在停止钩子（stop hooks）和下一次模型调用之前检查引导。被跳过的调用会收到合成的配对结果，已排空的引导消息跟在工具结果之后。

`/queue steer` 是默认的活跃运行行为。`/queue followup` 和 `/queue collect` 使消息等待后续回合，而不是进行引导。`/queue interrupt` 则中止活跃运行。有关队列和边界行为，见[队列（Queue）](/concepts/queue)和[引导队列（Steering queue）](/concepts/queue-steering)。

分块流式传输（Block streaming）在已完成的 assistant 块一完成就发送它们。它**默认关闭**（`agents.defaults.blockStreamingDefault: "off"`）。通过 `agents.defaults.blockStreamingBreak`（`text_end` 或 `message_end`，默认为 `text_end`）调整边界。用 `agents.defaults.blockStreamingChunk` 控制软分块（默认为 800-1200 个字符，并优先在段落分隔处，其次换行处，再其次句子处分块）。用 `agents.defaults.blockStreamingCoalesce` 合并流式块，以减少单行刷屏（发送前基于空闲的合并）。非 Telegram 渠道需要显式设置 `*.streaming.block.enabled: true` 才能启用分块回复（QQ Bot 则会流式发送分块回复，除非 `channels.qqbot.streaming.mode` 为 `"off"`）。详细的工具摘要在工具开始时发出，没有防抖（debounce）。Control UI 在可用时通过 agent 事件流式传输工具输出。更多详情：[流式传输 + 分块（Streaming + chunking）](/concepts/streaming)。

## 模型引用

配置中的模型引用（model refs）（例如 `agents.defaults.model` 和 `agents.defaults.models`）通过在**第一个** `/` 处拆分来解析。

- 配置模型时使用 `provider/model`。
- 如果模型 ID 本身包含 `/`（OpenRouter 风格），包含提供方前缀（例如：`openrouter/moonshotai/kimi-k2`）。
- 如果你省略提供方，OpenClaw 先尝试别名，然后尝试与该确切模型 id 唯一匹配的已配置提供方，最后才回退到已配置的默认提供方。如果该提供方不再提供已配置的默认模型，OpenClaw 回退到第一个已配置的 provider/model，而不是呈现一个过时的、已移除提供方的默认值。

## 配置（最小）

至少设置：

- `agents.defaults.workspace`
- 为你启用的每个渠道设置发送者允许列表（强烈推荐）——见[访问组（Access groups）](/channels/access-groups)

## 相关内容

- [Agent 工作区](/concepts/agent-workspace)
- [多 agent 路由](/concepts/multi-agent)
- [会话管理（Session management）](/concepts/session)
- [群聊（Group chats）](/channels/group-messages)
- [系统提示词（System prompt）](/concepts/system-prompt)
