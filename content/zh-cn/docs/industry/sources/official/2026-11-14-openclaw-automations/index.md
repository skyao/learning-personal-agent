---
title: "OpenClaw 自动化"
linkTitle: "OpenClaw 自动化"
date: 2026-11-14
originalTitle: "Automations"
sourceUrl: "https://docs.openclaw.ai/automation/cron-jobs"
altUrls: ["https://github.com/openclaw/openclaw/blob/main/docs/automation/cron-jobs.md"]
author: "未署名"
publisher: "OpenClaw"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-06
updatedAt: "2026-11-14"
dateNote: "文档页不标日期；取 GitHub 仓库中该文件最后一次提交的日期（2026-11-14）"
tags: [概念与演进, 持续执行]
products: []
---

{{< source-info >}}

**收录说明**：用户 2026-12-06 决定为「概念与演进」主题（第三阶段总览篇的前置任务）收录；旧仓库 learning-ai-agent 总览篇的演进与定义部分引用过此文。取自文档站为每页提供的 Markdown 版（页面地址加 `.md`），删去文件头的文档元数据（doc-schema-version、summary、read_when）；原地址 cron-jobs 现在的标题是 Automations，内容包括定时任务、webhook 与 Gmail PubSub 触发。OpenClaw 不在跟踪清单中，作为参照对象收录官方文档，`products` 留空。文档会持续修改，按原文更新规则处理。

**内容摘要**：OpenClaw 文档站的 Automations（原 cron）页：Automations 是内置调度器，持久化任务、在合适时间唤醒 agent，并可把输出送到聊天渠道、webhook 或不送出；用 `openclaw automations` CLI 管理，`openclaw cron` 是别名。页面本身是索引，把各部分指向子页面：运行模型、调度类型（含事件触发、动态节奏、/loop 快捷方式）、负载与执行方式（主会话、隔离会话等）、投递、管理、入站 webhook、Gmail Pub/Sub 触发和排错。末尾还有「每任务访问」（Per-job Access）一节：agent-turn 任务可设可选的 cyberAccessProgram（standard、daybreak_blue、daybreak_red），并说明保存该选择不会授予访问权限。

**保留理由**：常驻助手定时与事件触发机制的官方说明：调度器持久化任务、唤醒 agent，并支持 webhook 与 Gmail 触发。

---

自动化（Automations）是 OpenClaw 的内置调度器（scheduler）。调度器持久化任务、在合适的时间唤醒 agent，并可将输出投递到聊天渠道、webhook 或不投递。

使用 `openclaw automations` CLI 管理自动化；`openclaw cron` 仍是同一组命令的别名。

## 快速上手

<Steps>
  <Step title="添加一次性提醒">
    ```bash
    openclaw automations create "2027-02-01T16:00:00Z" \
      --name "Reminder" \
      --session main \
      --system-event "Reminder: check the automations docs draft" \
      --wake now \
      --delete-after-run
    ```
  </Step>
  <Step title="查看任务">
    ```bash
    openclaw automations list
    openclaw automations get <job-id>
    openclaw automations show <job-id>
    ```
  </Step>
  <Step title="查看运行历史">
    ```bash
    openclaw automations runs <job-id>
    ```
  </Step>
</Steps>

## 各节移至何处

本页是索引。下面各节已移至子页面，单页版的每个锚点仍可在此解析。

### 运行模型与任务提升

[自动化如何工作](/automation/cron-jobs/how-it-works)——运行模型、运行生命周期与任务提升。

- <a id="how-automations-work"></a>[自动化如何工作](/automation/cron-jobs/how-it-works#how-automations-work)
- <a id="isolated-run-hardening"></a>[隔离运行加固](/automation/cron-jobs/how-it-works#isolated-run-hardening)
- <a id="task-reconciliation"></a>[运行对账](/automation/cron-jobs/how-it-works#task-reconciliation)（译注：原文为 "Run reconciliation"）
- <a id="promoting-a-repeated-job-into-an-automation"></a>[把重复任务提升为自动化](/automation/cron-jobs/how-it-works#promoting-a-repeated-job-into-an-automation)

### 调度与触发相关章节

[自动化调度](/automation/cron-jobs/schedules)——调度类型、cron 规则、节奏与条件观察器。

- <a id="schedule-types"></a>[调度类型](/automation/cron-jobs/schedules#schedule-types)
- <a id="heartbeat-task-migration"></a>[心跳任务迁移](/automation/cron-jobs/schedules#heartbeat-task-migration)
- <a id="monitoring-policies"></a>[监控策略](/automation/cron-jobs/schedules#monitoring-policies)
- <a id="job-scratch-and-quiet-results"></a>[任务暂存与静默结果](/automation/cron-jobs/payloads#job-scratch-and-quiet-results)（译注：原文为 "Job scratch and quiet results"，"scratch" 按字面译为暂存）
- <a id="stream-sources"></a>[流来源](/automation/cron-jobs/schedules#stream-sources)
- <a id="dynamic-cadence-pacing"></a><a id="dynamic-cadence-(pacing)"></a>[动态节奏（pacing）](/automation/cron-jobs/schedules#dynamic-cadence-pacing)
- <a id="%2Floop-chat-shortcut"></a><a id="/loop-chat-shortcut"></a>[`/loop` 聊天快捷方式](/automation/cron-jobs/schedules#%2Floop-chat-shortcut)
- <a id="day-of-month-and-day-of-week-use-or-logic"></a>[按月日期与按星期几采用或逻辑](/automation/cron-jobs/schedules#day-of-month-and-day-of-week-use-or-logic)
- <a id="event-triggers-condition-watchers"></a><a id="event-triggers-(condition-watchers)"></a>[事件触发（条件观察器）](/automation/cron-jobs/schedules#event-triggers-condition-watchers)

### 负载与执行相关章节

[自动化负载](/automation/cron-jobs/payloads)——负载（payload）种类、agent 回合标志与会话执行方式。

- <a id="payloads"></a>[负载](/automation/cron-jobs/payloads#payloads)
- <a id="agent-turn-options"></a>[agent 回合选项](/automation/cron-jobs/payloads#agent-turn-options)
- <a id="param-message"></a>[`--message`](/automation/cron-jobs/payloads#param-message)
- <a id="param-model"></a>[`--model`](/automation/cron-jobs/payloads#param-model)
- <a id="param-fallbacks"></a>[`--fallbacks`](/automation/cron-jobs/payloads#param-fallbacks)
- <a id="param-clear-fallbacks"></a>[`--clear-fallbacks`](/automation/cron-jobs/payloads#param-clear-fallbacks)
- <a id="param-clear-model"></a>[`--clear-model`](/automation/cron-jobs/payloads#param-clear-model)
- <a id="param-thinking"></a>[`--thinking`](/automation/cron-jobs/payloads#param-thinking)
- <a id="param-clear-thinking"></a>[`--clear-thinking`](/automation/cron-jobs/payloads#param-clear-thinking)
- <a id="param-light-context"></a>[`--light-context`](/automation/cron-jobs/payloads#param-light-context)
- <a id="param-tools"></a>[`--tools`](/automation/cron-jobs/payloads#param-tools)
- <a id="command-payloads"></a>[命令负载](/automation/cron-jobs/payloads#command-payloads)
- <a id="script-payloads"></a>[脚本负载](/automation/cron-jobs/payloads#script-payloads)
- <a id="execution-styles"></a>[执行方式](/automation/cron-jobs/payloads#execution-styles)
- <a id="codex-apps-in-scheduled-automations"></a>[定时自动化中的 Codex 应用](/automation/cron-jobs/payloads#codex-apps-in-scheduled-automations)
- <a id="main-session-vs-current-vs-isolated-vs-custom"></a>[主会话与当前会话、隔离会话、自定义会话的对比](/automation/cron-jobs/payloads#main-session-vs-current-vs-isolated-vs-custom)
- <a id="what-fresh-session-means-for-isolated-jobs"></a>[「全新会话」对隔离任务意味着什么](/automation/cron-jobs/payloads#what-fresh-session-means-for-isolated-jobs)
- <a id="unattended-run-contract"></a>[无人值守运行约定](/automation/cron-jobs/payloads#unattended-run-contract)
- <a id="subagent-and-discord-delivery"></a>[子 agent 与 Discord 投递](/automation/cron-jobs/payloads#subagent-and-discord-delivery)

### 投递相关章节

[自动化投递](/automation/cron-jobs/delivery)——投递方式、失败通知与输出语言。

- <a id="delivery-and-output"></a>[投递与输出](/automation/cron-jobs/delivery#delivery-and-output)
- <a id="failure-notifications"></a>[失败通知](/automation/cron-jobs/delivery#failure-notifications)
- <a id="output-language"></a>[输出语言](/automation/cron-jobs/delivery#output-language)

### 管理与配置相关章节

[管理自动化](/automation/cron-jobs/managing-jobs)——CLI 示例、管理命令、运行历史与配置键。

- <a id="cli-examples"></a>[CLI 示例](/automation/cron-jobs/managing-jobs#cli-examples)
- <a id="one-shot-reminder"></a>[一次性提醒](/automation/cron-jobs/managing-jobs#one-shot-reminder)
- <a id="recurring-isolated-job"></a>[周期性隔离任务](/automation/cron-jobs/managing-jobs#recurring-isolated-job)
- <a id="model-and-thinking-override"></a>[模型与思考覆盖](/automation/cron-jobs/managing-jobs#model-and-thinking-override)
- <a id="webhook-output"></a>[Webhook 输出](/automation/cron-jobs/managing-jobs#webhook-output)
- <a id="command-output"></a>[命令输出](/automation/cron-jobs/managing-jobs#command-output)
- <a id="managing-jobs"></a>[管理任务](/automation/cron-jobs/managing-jobs#managing-jobs)
- <a id="conversational-management"></a>[对话式管理](/automation/cron-jobs/managing-jobs#conversational-management)
- <a id="cli-management"></a>[CLI 管理](/automation/cron-jobs/managing-jobs#cli-management)
- <a id="configuration"></a>[配置](/automation/cron-jobs/managing-jobs#configuration)
- <a id="retry-behavior"></a>[重试行为](/automation/cron-jobs/managing-jobs#retry-behavior)
- <a id="maintenance"></a>[维护](/automation/cron-jobs/managing-jobs#maintenance)
- <a id="legacy-store-migration"></a>[旧版存储迁移](/automation/cron-jobs/managing-jobs#legacy-store-migration)

### 入站 webhook 相关章节

[入站 webhook](/automation/cron-jobs/webhooks)——面向外部调用者的网关 HTTP hook。

- <a id="webhooks"></a>[Webhook](/automation/cron-jobs/webhooks#webhooks)
- <a id="enable-and-test-an-agent-hook"></a>[启用并测试 agent hook](/automation/cron-jobs/webhooks#enable-and-test-an-agent-hook)
- <a id="authentication"></a>[身份验证](/automation/cron-jobs/webhooks#authentication)
- <a id="post-hooks-wake"></a>[POST /hooks/wake](/automation/cron-jobs/webhooks#post-hooks-wake)
- <a id="post-hooks-agent"></a>[POST /hooks/agent](/automation/cron-jobs/webhooks#post-hooks-agent)
- <a id="mapped"></a>[映射 hook（POST /hooks/<name>）](/automation/cron-jobs/webhooks#mapped-hooks-post-hooks-name)
- <a id="verify-and-troubleshoot-hook-requests"></a>[验证并排查 hook 请求](/automation/cron-jobs/webhooks#verify-and-troubleshoot-hook-requests)

### Gmail 相关章节

[Gmail PubSub 触发](/automation/cron-jobs/gmail)——通过 Google Pub/Sub 的 Gmail 收件箱触发。

- <a id="gmail-pubsub-integration"></a>[Gmail PubSub 集成](/automation/cron-jobs/gmail#gmail-pubsub-integration)
- <a id="configure-a-restricted-gmail-reader-recommended"></a><a id="configure-a-restricted-gmail-reader-(recommended)"></a>[配置受限 Gmail 阅读器（推荐）](/automation/cron-jobs/gmail#configure-a-restricted-gmail-reader-recommended)
- <a id="authenticate-the-reader-model"></a>[验证阅读器模型身份](/automation/cron-jobs/gmail#authenticate-the-reader-model)
- <a id="connect-gmail-transport"></a>[连接 Gmail 传输](/automation/cron-jobs/gmail#connect-gmail-transport)
- <a id="verify-the-reader-boundary"></a>[验证阅读器边界](/automation/cron-jobs/gmail#verify-the-reader-boundary)
- <a id="gateway-auto-start"></a>[网关自动启动](/automation/cron-jobs/gmail#gateway-auto-start)
- <a id="manual-one-time-setup"></a>[手动一次性设置](/automation/cron-jobs/gmail#manual-one-time-setup)
- <a id="select-the-gcp-project"></a>[选择 GCP 项目](/automation/cron-jobs/gmail#select-the-gcp-project)
- <a id="create-topic-and-grant-gmail-push-access"></a>[创建主题并授予 Gmail 推送访问权限](/automation/cron-jobs/gmail#create-topic-and-grant-gmail-push-access)
- <a id="start-the-watch"></a>[启动监听](/automation/cron-jobs/gmail#start-the-watch)
- <a id="gmail-model-override"></a>[Gmail 模型覆盖](/automation/cron-jobs/gmail#gmail-model-override)

### 排错相关章节

[自动化排错](/automation/cron-jobs/troubleshooting)——命令阶梯与常见自动化故障形态。

- <a id="troubleshooting"></a>[排错](/automation/cron-jobs/troubleshooting#troubleshooting)
- <a id="command-ladder"></a>[命令阶梯](/automation/cron-jobs/troubleshooting#command-ladder)（译注：原文为 "Command ladder"）
- <a id="automations-not-firing"></a>[自动化未触发](/automation/cron-jobs/troubleshooting#automations-not-firing)
- <a id="job-fired-but-no-delivery"></a>[任务已触发但未投递](/automation/cron-jobs/troubleshooting#job-fired-but-no-delivery)
- <a id="automations-or-heartbeat-appear-to-prevent-new-style-rollover"></a>[自动化或心跳疑似阻止 /new 风格的切换](/automation/cron-jobs/troubleshooting#automations-or-heartbeat-appear-to-prevent-new-style-rollover)（译注：原文为 "Automations or heartbeat appear to prevent /new-style rollover"，"rollover" 按字面译为切换）
- <a id="timezone-gotchas"></a>[时区注意事项](/automation/cron-jobs/troubleshooting#timezone-gotchas)

## 相关内容

- [自动化](/automation)——所有自动化机制一览
- [心跳迁移](/gateway/heartbeat)——将周期性监控迁移为可编辑任务
- [常驻意图](/concepts/standing-intents)——以事件触发的工作代替定时
- [常驻指令](/automation/standing-orders)——定时运行所依据的操作授权
- [时区](/concepts/timezone)——时区配置

### 每任务访问（Per-job Access）

agent 回合任务接受可选的 `cyberAccessProgram`：`standard`、`daybreak_blue` 或 `daybreak_red`。使用 `openclaw automations add --access standard` 可将任务固定为 Standard，或使用 `openclaw automations edit <jobId> --access daybreak_blue`。`--clear-access`（或 `cyberAccessProgram: null` 的更新补丁）会移除该覆盖。没有该字段的任务保持现有的选择行为。该选择会在完整与精简的任务读取中报告，不会改变对话已保存的 Access。任务运行时，当前的角色、账号、模型与运行时授权仍然适用；保存选择并不会授予访问权限。OpenAI CLI 运行时会拒绝显式的 Daybreak，因为它们无法兑现该选择；请选择 Standard，或使用 OpenClaw 或原生 Codex 运行时。

带有显式 Access 的任务以私有的 `accessAgentTurn` 负载类型持久保存。该功能之前的读取器会拒绝这种未知类型，并将任务隔离，而不是悄悄继承另一个 Access 选择。清除覆盖后会重新写回普通的 `agentTurn` 形式。没有 Access 的任务保持其存储形态。这遵循现有的命令调度信封（译注：原文为 "command-schedule envelope"），不新增 SQL 迁移。

降级后，恢复一个支持该功能的版本以取回被隔离的定义；旧版本无法将其作为普通 agent 回合来运行或编辑。该防护覆盖由此版本写入的存储。它无法保护被手动改写为 `agentTurn` 的导出定义，也无法保护在引入该防护之前写入的副本。
