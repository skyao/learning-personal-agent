---
title: "Beyond the Chatbot：常驻型个人智能体的崛起——十款产品对照"
linkTitle: "十款常驻智能体对照"
date: 2026-12-03
originalTitle: "Beyond the Chatbot: The Rise of Always-On Personal AI Agents"
sourceUrl: "https://speakerdeck.com/x5gtrn/beyond-the-chatbot-the-rise-of-always-on-personal-ai-agents"
author: "Daisuke Masuda"
publisher: "Speaker Deck"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-06
tags: [实测评测, 概念与演进, 安全]
products: [dots, grok-bot, muse, claude-duet, gemini-spark, manus-cue]
dateNote: "2026 年 12 月 3 日发布；文中事实核查于 2026 年 12 月 4 日。"
---

{{< source-info >}}

**收录说明**：演讲稿为 28 页幻灯片，下载其 PDF 后以 pdftotext 抽取文本层存档，幻灯片配图与版式未单独存档；抽取时删去每页页脚与页码标记，其余文字照录。作者为 Daisuke Masuda（PDF 元数据作者栏为 Manus）；另有内容相同的日文版。文中事实均对照厂商文档核查于 2026 年 12 月 4 日，每页标注的来源编号对应文末的十个厂商来源；未见实测过程。文中 Genspark Claw、Z.ai AutoClaw、OpenClaw 与 Hermes Agent 不在跟踪清单内，`products` 未列入。

**内容摘要**：这份 28 页简报把十款常驻型个人智能体放在一起对照：OpenAI dots、Grok Bot、Muse、Claude Duet、Tasks in Gemini、Manus Cue、Genspark Claw、Z.ai AutoClaw、OpenClaw 与 Hermes Agent。简报先讲从对话式聊天机器人到常驻执行的演进，并把常驻智能体拆成十个构成模块与三种部署形态；随后每款产品各用两页，分别讲定位、价格与可用性，以及架构、隔离、记忆与限制。简报后半部分给出九项能力对照矩阵、从纯云端到自托管的部署谱系、六项安全控制与五项成本驱动因素，并以九个工程用例与决策指南收尾，结论是常驻执行成为基线、记忆成为差异点、隔离决定安全性。

**保留理由**：这是 12 月 4 日核查的十产品同口径对照，含九项能力矩阵、部署谱系与安全控制对照，是已收资料中少有的以架构与隔离机制为主线的横评，并首次记录 Genspark Claw 云电脑 9.99 美元促销价与 Manus Cue 日本电话号码等细节。

---

## Beyond the Chatbot

常驻型个人智能体的崛起

十款自主智能体平台技术实地指南

2026 年 12 月

- 常驻（Always on）：7×24 小时持续运行
- 自主（Autonomous）：规划、决策、行动
- 结果导向（Outcome-first）：对工作负责到底

## 演进

从对话到持续执行
能力更广，执行模式更新

01 对话式聊天机器人
即时回应每一次输入

02 会使用工具的助手
结合搜索、计算与代码执行
一次一轮对话；无持久状态

传统聊天机器人

输入 → 推理 → 输出

03 面向任务的智能体
把目标拆解为多步骤行动

04 主动型个人智能体
保持上下文，无需被要求即采取行动

05 常驻型智能体

监控 → 规划 → 行动 → 记忆

持久自主智能体
持续在线，监控、记忆并汇报

报告
无需请求即运行，保留状态与上下文

## 架构

常驻型智能体的构成
10 个构成模块，3 种部署类别

- 交互渠道（Interaction channels）：Chat、语音、邮件、Slack / Teams、移动应用
- 编排器（Orchestrator）
- 工具执行层（Tool execution layer）
- 推理引擎（Reasoning engine，LLM）
- 浏览器与电脑控制（Browser and PC control）
- 权限与审批关口（Permission and approval gate）
- 监控与运行日志（Monitoring and run logs）
- 长期记忆（Long-term memory）
- 外部 API 与连接器（External APIs and connectors）
- 调度器 / 事件（Scheduler / events）
- 运行时（云端或本地）（Runtime (cloud or local)）
- 审计与数据留存（Audit and data retention）

- 托管云（Managed cloud）：在厂商的虚拟机上持续运行
- 本地优先或混合（Local-first or hybrid）：在设备与云端之间分工
- 自托管或开源（Self-hosted or open source）：在自己的基础设施上运行

各类别存在重叠；部分云产品仍可触及本地机器。

## OpenAI Dots

OpenAI dots
持续工作的个人智能体
专用 Linux 云电脑
设备关机后工作继续

Gmail、Slack、GitHub、Microsoft 365 等

dots

移交给 Codex / ChatGPT Work

常驻型（ALWAYS-ON）

10,000+ 个插件

把编码与文件处理交给专业智能体

| 插件 | 云电脑 | 起始价 |
| --- | --- | --- |
| 10,000+ | 1 台 | $20 |

包含于 ChatGPT Plus（$20/mo）
日本可用；18 岁以上；Free 与 Go 套餐不可用

ChatGPT 内置的常驻型智能体

来源：OpenAI，「Introducing dots」（核查于 2026 年 12 月 4 日）[S01]

## OpenAI Dots

持久上下文，托管执行
每个 dot 独立云虚拟机，配备记忆与审批关口

ChatGPT / Slack / 语音 / 短信

技术能力（TECHNICAL CAPABILITIES）

- 每个 dot 独立隔离运行时
- 继承自 ChatGPT 的持久记忆
- 云 Linux 虚拟机

dot 运行时

- 计划运行与事件监控
- Chrome / 文件系统
- Shell / 持久状态

长期记忆 + ChatGPT 记忆

- 通过插件实现远程模型上下文协议（MCP）
- 浏览器控制与本地电脑访问
- 运行时之外的自动审阅

自动审阅关口（Auto-review gate）

示例：监控项目更新 → 从已连接工具收集上下文 → 起草技术简报 → 在会议前交付

来源：OpenAI，dots 文档（核查于 2026 年 12 月 4 日）[S01]

本地电脑（可选）

优势（Strengths）

- 插件覆盖广，可移交给 Codex
- 日本可用

限制（Constraints）

- 无公开 API，不可自托管
- 部分网站被屏蔽

## SpaceXSI Grok Bot

Grok Bot
常驻型 AI 队友
团队可共享的 Bot
模板、并行团队与市场

每用户一台美国微型虚拟机
浏览器、Shell 与 /workspace 由所有 Bot 共用

Bot

进驻 Slack、Teams 与会议

AI 智能体团队（TEAM OF AI AGENTS）

例行程序（Routine）由 Slack、GitHub、Sentry、PagerDuty 触发

包含于 X Premium（$30/mo）
1.0 版于 2026 年 11 月正式发布（GA）；X Plus（$8）不包含

| 1.0 GA | 共享微型虚拟机 | 起始价 |
| --- | --- | --- |
| 2026.11 | 1 台 | $30 |

SpaceXSI（前身为 xAI）面向团队的智能体

来源：SpaceXSI，「Grok Bot overview」（核查于 2026 年 12 月 4 日）[S02]

## SpaceXSI Grok Bot

智能体协调与自主运行
主 Bot、事件驱动例行程序、共享虚拟机

共享微型虚拟机（美国）

研究员

主 Bot（跟踪进度）
实施规划员

浏览器 / Shell / /workspace /
Vault（凭证）

审阅员

例行程序触发器（ROUTINE TRIGGERS）
Slack

GitHub

Linear

Sentry

PagerDuty

邮件

Webhook

安全提示

防护机制（GUARDRAILS）

所有 Bot 共用一台电脑；Bot 之间的隔离不是安全边界

自动审阅（Auto Review）审批；后台审批约 30 分钟后过期
Vault 将凭证与模型隔开

示例：并行调研 → 实施计划 → 审阅

来源：SpaceXSI，Grok Bot 文档（核查于 2026 年 12 月 4 日）[S02]

企业版增加 SSO、SCIM、DLP 与审计日志

## Meta Muse

Meta Muse
超越聊天的个人 AI
主动发起对话
把目标转化为可跟踪的计划，应用关闭后继续工作

每用户一台 Muse 安全虚拟机（Muse Secure VM）
专用 Linux 系统、浏览器、文件与终端

Muse

7 个市场；日本自 2026 年 10 月 23 日起

个人 AI 智能体（PERSONAL AI AGENT）

iOS / Android / Web / macOS / 部分市场支持 WhatsApp

免费套餐；Power 为 $20/mo
Maximum 为 $100/mo；18 岁以上，无 Windows 应用

| 市场 | 日本上线 | 起始价 |
| --- | --- | --- |
| 7 个 | 2026.10 | $20 |

Meta 的个人 AI 智能体

来源：Meta，「Introducing Muse」（核查于 2026 年 12 月 4 日）[S03]

## Meta Muse

贯穿数字生活的主动支持
安全虚拟机、Sentinel、可编辑记忆

技术能力（TECHNICAL CAPABILITIES）

iOS / Android / Web / macOS / WhatsApp

在持久虚拟机上以云优先方式执行
Muse 安全虚拟机（Muse Secure VM）

Sentinel

以 systemd-nspawn 实现沙箱隔离
可编辑、基于文件的记忆

浏览器 / 文件 / 终端

审批与出站控制

MEMORY.md

由另一个智能体执行

macOS 上的浏览器自动化与电脑控制
由日历与邮件事件触发
机密虚拟机选项
不支持第三方技能

MEMORY.md（可编辑，可选择性遗忘）

Gmail / 日历 / GitHub / Notion 等

示例：筹划会议 → 调研 → 预订行程 → 整理联系人

来源：Meta，Muse 文档（核查于 2026 年 12 月 4 日）[S03]

优势（Strengths）

- 分发广泛，记忆透明
- 日本合作伙伴（译注：原文为 "Japan partner"，含义不明）

限制（Constraints）

- 仅 7 个市场，无 Windows 应用
- 默认开启 AI 训练

## Anthropic Claude Duet

Claude Duet
持续工作的 AI 伙伴
主动开启对话
结合邮件与日历提供晨间简报

专用云虚拟机与浏览器
应用关闭后继续工作；无本地执行

Duet

6,000+ 个连接器

主动型智能体（PROACTIVE AGENT）

继承 Claude Marketplace 的技能与插件

包含于 Pro（$20/mo）
研究预览版覆盖美国、印度、印度尼西亚、巴西与日本

| 预览市场 | 日本上线 | 连接器 |
| --- | --- | --- |
| 5 个 | 2026.11 | 6,000+ |

Anthropic 的常驻型智能体

来源：Anthropic，「Claude Duet」产品页（核查于 2026 年 12 月 4 日）[S04]

## Anthropic Claude Duet

理解上下文，辅以人工监督
纯云端执行、审批卡片、两个分类器

Claude Duet 应用（iOS / Android / Web）

技术能力（TECHNICAL CAPABILITIES）

纯云端；无本地文件
Anthropic 云虚拟机

6,000+ 个连接器

继承 Claude 的记忆、技能与连接
定期应用检查（间隔轮询）

智能体运行时 / 专用浏览器虚拟机

Gmail / 日历 / Drive / Slack /
Stripe 等

基于 MCP 的连接器
固定使用 Claude Opus 5.5
无多智能体编排

审批关口（Approval gate）

执行前展示操作、目的地、内容与接收方

分类器（CLASSIFIERS）
自动模式（auto-mode）：在模型之外验证意图
出站分类器（Outgoing classifier）：拦截凭证、卡号与政府证件号

优势（Strengths）

- 审批设计清晰
- 6,000+ 个连接器、晨间简报

限制（Constraints）

- 在等候名单上
- 可能错过紧急事项

示例：更新技术文档 → 准备设计评审 → 起草后续跟进

来源：Anthropic，Claude Duet 文档（核查于 2026 年 12 月 4 日）[S04]

## Google Gemini Tasks

Gemini Task
Google 生态内的智能体
前身为 Gemini Spark（2026 年 10 月更名）
通过 Gemini 应用内的 Chat / Task 切换进入

190 个国家和地区免费
日本自 2026 年 11 月 17 日起免费；欧洲经济区与英国除外

Task

Gmail / 日历 / Drive / 60+ 个应用

Gemini 中的任务（TASKS IN GEMINI）

Docs、Sheets、YouTube、Maps、Google Pay 等

15 个并发任务；AI Plus $4.99/mo
免费套餐：每天一个计划，10 个有效计划

| 国家和地区 | 并发任务 | 基础价格 |
| --- | --- | --- |
| 190 个 | 15 个 | 免费 |

Google 的智能体模式

来源：Google，Tasks in Gemini 博客与帮助中心（核查于 2026 年 12 月 4 日）[S05]

## Google Gemini Tasks

接入 Google 服务的自动化
智能体计算引擎（Agent Compute Engine）、Workspace、时间与主题触发器

Gemini 应用（Android / iOS / Web / macOS）

技术能力（TECHNICAL CAPABILITIES）

云优先，另加 Mac 电脑控制（美国）
智能体计算引擎（Agent Compute Engine）

Workspace + 60 个应用

任务线程与计划持久保存
任务记忆仅限 AI Pro / Ultra

每账号硬件隔离虚拟机 /
浏览器 / 代码执行

Gmail / 日历 / Drive / Docs /
Sheets / Slides

权限：一次 / 每次对话 / 始终
通过智能体支付协议（Agent Payments Protocol）实现有上限的支付
15 个并行任务；可远程删除数据

基于时间的计划

Gmail 过滤器 / 主题监控

自定义 MCP 服务器（仅限美国）/ SKILL.md 导入

示例：项目邮件 + Docs + 日历 → 每日工程简报

来源：Google，Tasks in Gemini 帮助中心（核查于 2026 年 12 月 4 日）[S05]

公开智能体 API 未见文档

优势（Strengths）

- 免费起步，具备 Workspace 上下文
- 日本可用

限制（Constraints）

- 实验性质，记忆有区域限制
- 无 Windows 应用

## Manus Cue

Manus Cue
你自己的数字工作空间
拥有自己的邮箱、电话号码、钱包与电脑
智能体拥有自己的身份

智能体通过对话分工

Cue

iMessage / WhatsApp / Telegram / LINE / Slack

智能体身份（AGENT IDENTITY）

多智能体群聊与交接

Web、macOS、Windows、iOS 与 Android

仅限邀请的早期访问（支持日本）
凭邀请码免费；Cue Plus 为 $20（计费周期未说明）

| 自有资源 | 消息渠道 | 访问模式 |
| --- | --- | --- |
| 4 项 | 5 个 | 仅限邀请 |

Manus AI 的个人智能体

来源：Manus AI，「Introducing Manus 2.0」与 Cue（核查于 2026 年 12 月 4 日）[S06]

## Manus Cue

从任务执行到数字代理机构
智能体 ID、托管工作空间、审批与预算

智能体 ID
邮箱地址
电话号码（日本 ¥1,500）

托管工作空间
浏览器 / 文件 / 应用

技能 / 例行程序

技术能力（TECHNICAL CAPABILITIES）

云端托管、常驻在线
智能体间对话与交接

钱包

条件监控触发运行

专用电脑

支付需要审批
智能体通过 Manus API v2 对外提供

审批边界与钱包预算

Gmail / Notion / Slack / Trip.com

Cue 专属的隔离与留存机制未公开
不可自托管或本地执行

安全影响
独立的消息身份与支付能力会放大冒充、误支付与钓鱼的影响

示例：竞争对手调研 → 供应商接洽 → 工具评估 → 定期进度报告

来源：Manus AI，Cue 网站与 Manus API v2（核查于 2026 年 12 月 4 日）[S06]

优势（Strengths）

- 开创性的身份层
- 多智能体、日本电话号码

限制（Constraints）

- 仅限邀请，电话与支付方面存在缺口
- 文档单薄

## Genspark Claw

Genspark Claw
跨越云端与本地的 AI 代理机构
云端模式

消息优先的操作方式
九个渠道，包括 WhatsApp、LINE、Slack、Teams 与 Telegram

一台 7×24 小时云电脑

一台专用 Genspark 云电脑持续运行，配备固定 IP、远程桌面与自定义域名托管。

固定 IP、远程桌面、终端与文件

30+ 项技能与自我扩展
Claw 可以创建、测试并安装自己的技能

本地模式
macOS（Apple Silicon）或 Windows（x64）上的桌面应用操作本地文件、应用、屏幕与浏览器。

两种模式可在同一账号下同时运行

云电脑 $9.99/mo 起（促销价）

较常规价 $40 优惠 75%；日本于 2026 年 3 月 13 日上线

来源：Genspark，Genspark Claw 产品页（核查于 2026 年 12 月 4 日）[S07]

## Genspark Claw

云端自主或本地访问
心跳、cron、长期记忆与技能创建

WhatsApp / LINE / Slack / Teams / Telegram 等

技术能力（TECHNICAL CAPABILITIES）

混合执行（云端或本地）
云电脑

Claw 智能体

7×24 小时 / 固定 IP
浏览器与终端

跨渠道长期记忆
可切换模型与优化技能
30+ 项技能；支持自定义技能

本地桌面
本地文件 / 应用 / 屏幕控制

邮件白名单与私信配对
SOC 2 Type II / ISO 27001:2022
公开 API 与 MCP 未见文档

心跳（Heartbeat，定期检查）

cron（自然语言或 cron 语法）

示例：每周调研 → 本地文件处理 → 自动报告

来源：Genspark，Genspark Claw 帮助中心（核查于 2026 年 12 月 4 日）[S07]

优势（Strengths）

- 两种模式同时运行，九个渠道
- 日本可用

限制（Constraints）

- 本地模式需要电脑保持开机，消耗积分
- 每人一个 Claw

## Z.AI AutoClaw

Z.ai AutoClaw
面向消费者的自主智能体入口
一键安装 OpenClaw
一款免除技术配置的安装程序

Windows 10+ / macOS / Linux

AutoClaw

iOS 与 Android；中国支持麒麟操作系统（Kylin OS）

GLM-5.3 / 5.4 与 OpenAI 兼容模型

本地优先智能体（LOCAL-FIRST AGENT）

另有 DeepSeek、Kimi、MiniMax 等

每日免费积分；Lite 为 $6/mo
中国 ¥29 起；无日文界面

| 内置技能 | 桌面平台 | 起始价 |
| --- | --- | --- |
| 50+ 项 | 3 个 | $6 |

Z.ai（Zhipu AI）的桌面智能体

来源：Z.ai，AutoClaw 网站与文档（核查于 2026 年 12 月 4 日）[S08]

## Z.AI AutoClaw

本地优先，简单易用
本地执行、目标模式（Goal Mode）、智能体集群（Agent Cluster）、自我进化

技术能力（TECHNICAL CAPABILITIES）

AutoClaw 桌面应用

基于 OpenClaw 内核的自有实现
本地执行

仅推理走云端

本地优先；云端模式仅限中国
50+ 项技能与技能商店

文件 / 浏览器 / 本地工具

文件处理留在设备上

通过 MCP 服务器与连接器扩展
自定义 OpenAI 兼容模型
删除与覆盖操作可设允许 / 拒绝

目标模式（Goal Mode）

智能体集群（Agent Cluster）

Hermes 自我进化

经批准的学习成果存入 MEMORY.md、AGENTS.md、SKILL.md 与 TOOLS.md

示例：检查本地 macOS 项目 → 调研 → 每周自动报告

来源：Z.ai，AutoClaw 文档（核查于 2026 年 12 月 4 日）[S08]

操作系统级沙箱未见文档

优势（Strengths）

- 安装简便，可选模型
- 50+ 项技能

限制（Constraints）

- 电脑必须保持开机；云端仅限中国
- 无日文界面

## Openclaw

OpenClaw
开源个人智能体平台
MIT 许可证（前身为 Clawdbot、Moltbot）
2026 年 1 月更名；由非营利基金会运营

在 Mac、Windows、Linux 或 VPS 上运行网关（Gateway）

Claw

通过 launchd、systemd 或 Windows 计划任务保持运行

33 个聊天渠道

自托管网关（SELF-HOSTED GATEWAY）

WhatsApp、Telegram、Slack、Discord、Teams、Signal、LINE

模型无关；软件免费
只需支付推理与硬件费用

| 聊天渠道 | 许可证 | 软件费用 |
| --- | --- | --- |
| 33 个 | MIT | $0 |

OpenClaw 基金会

来源：OpenClaw 网站与 GitHub（核查于 2026 年 12 月 4 日）[S09]

## Openclaw

控制、可扩展性与责任
网关、记忆、沙箱与运维

工具

Chat
WhatsApp

浏览器 / exec / 文件 / MCP

网关（Gateway）

智能体

Slack

WebSocket /
工具调用 / exec

Discord

TypeScript、Node /
审批 /
会话管理

模型切换

Telegram

Teams
Signal

运维（OPERATIONS）

托管
密钥管理
更新与补丁

沙箱（可选）
Docker / Podman / SSH
OpenShell

监控与告警
备份
安全加固
沙箱默认关闭
提示注入（prompt injection）尚未解决

USER.md / MEMORY.md / 每日笔记 + SQLite 搜索

openclaw 安全审计

示例：监控 GitHub → 审阅技术更新 → 运行计划任务 → 通知 Slack

来源：OpenClaw 文档，网关架构与安全（核查于 2026 年 12 月 4 日）[S09]

## Nous Research Hermes Agent

Hermes Agent
从经验中学习的智能体
MIT 许可证，模型无关
运行于 Hermes 模型或第三方模型

MEMORY.md 与自写技能

Hermes

复用已完成工作中的知识与流程

20+ 个渠道，10 个并行子智能体

学习型智能体（LEARNING AGENT）

Telegram、Slack、Teams、LINE、邮件、短信等

自托管或 Hermes Cloud
东京区域可用；Portal $20/mo 起

| 消息渠道 | 并行子智能体 | 许可证 |
| --- | --- | --- |
| 20+ 个 | 10 个 | MIT |

Nous Research

来源：Nous Research，Hermes Agent 网站（核查于 2026 年 12 月 4 日）[S10]

## Nous Research Hermes Agent

持久记忆与可复用技能
学习循环：执行、评估、保留、形成技能、复用

执行

评估

保留

形成技能

复用

记忆

技能

执行后端

MEMORY.md（2,200 字符）

agentskills.io 标准 / /learn

本地 / Docker / SSH / Daytona

USER.md（1,375 字符）

skill_manage / Skills Hub

Modal / Vercel Sandbox

SQLite FTS5 搜索

工程师喜欢它的原因

结合 cron、webhook、/loop 与 /goal
积累运维知识，随时间改进工作流

限制

记忆有意保持小巧；能力取决于支持工具的模型；移动端处于测试阶段

来源：Nous Research，Hermes Agent 文档（核查于 2026 年 12 月 4 日）[S10]

## Matrix

十款智能体，十种能力画像
九项标准，核查于 2026 年 12 月 4 日

| 产品 | 常驻 | 主动 | 记忆 | 计划 | 浏览器 | 本地 | 集成 | 可扩展 | 自托管 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| dots | ● | ● | ● | ● | ● | ● | ● | ● | ○ |
| Grok Bot | ● | ● | ● | ● | ● | ◐ | ● | ● | ○ |
| Meta Muse | ● | ● | ● | ● | ● | ◐ | ● | ◐ | ○ |
| Claude Duet | ● | ● | ● | ● | ● | ○ | ● | ◐ | ○ |
| Gemini Task | ● | ◐ | ● | ● | ● | ? | ● | ● | ○ |
| Cue | ● | ● | ● | ● | ● | ? | ● | ● | ○ |
| Genspark Claw | ● | ● | ● | ● | ● | ◐ | ● | ● | ○ |
| AutoClaw | ● | ◐ | ● | ● | ● | ◐ | ● | ● | ○ |
| OpenClaw | ● | ● | ● | ● | ● | ● | ● | ● | ● |
| Hermes Agent | ● | ● | ● | ● | ● | ● | ● | ● | ● |

● 已确认

◐ 部分或需额外配置

来源：厂商文档，S01–S10（核查于 2026 年 12 月 4 日）

○ 不支持

? 未见文档记载

AutoClaw：无自托管

## Deployment

智能体实际运行在哪里？
部署谱系与四个信任域

- 纯云端（Cloud-only）：Duet、Cue
- 云优先、兼及本地（Cloud-first with local reach）：dots、Grok Bot、Muse / Gemini
- 混合（Hybrid）：Genspark Claw
- 本地优先（Local-first）：AutoClaw
- 自托管（Self-hosted）：OpenClaw、Hermes Agent

云端与本地共用同一账号

设备是主要运行时

云端仅限中国

完全运行在厂商云端

由你运营网关（Gateway）

默认云端

本地作为附加项

信任边界（TRUST BOUNDARY）

用户

智能体运行时

AI 提供方

外部应用

同一类别内的隔离程度也不同。同一台 Grok 虚拟机上的多个 Bot，以及同一 OpenClaw 网关后的多个智能体，共享同一个信任域。

来源：厂商文档，S01–S10（核查于 2026 年 12 月 4 日）

## Security & TCO

自主伴随着安全与运行成本
委托之前要审阅的六项控制与五项成本驱动因素

安全控制（SECURITY CONTROLS）

- 凭证处理（Credential handling）：Vault、操作系统钥匙串或 .env
- 最小权限（Least privilege）：审批关口与工具白名单
- 不可信输入（Untrusted input）：按提示注入（prompt injection）来设计
- 数据边界（Data boundary）：沙箱与网络控制
- 审计（Audit）：运行日志与操作追踪
- 数据留存（Data retention）：选择退出模型训练

成本驱动因素（COST DRIVERS）

- 订阅（Subscription）：套餐 $0 至 $200/mo
- 积分（Credits）：随执行量消耗
- 推理 API（Inference API）：token 价格 × 调用次数
- 托管（Hosting）：VPS 或常驻开机的机器
- 维护（Maintenance）：更新、监控、故障处理

更便宜的套餐会把重心转移到运维与监控上

每月入门价格（美元）（ENTRY PRICE / MONTH (USD)）

| dots | Grok Bot | Meta Muse | Claude Duet | Gemini Task |
| --- | --- | --- | --- | --- |
| $20 | $30 | $20 | $20 | 免费 |

| Cue | Genspark Claw | AutoClaw | OpenClaw | Hermes Agent |
| --- | --- | --- | --- | --- |
| $20 | $9.99 | $6 | $0 | $20 |

来源：厂商定价页，S01–S10（核查于 2026 年 12 月 4 日）

## Use Cases

按工程工作流匹配智能体
九个实际场景与基于需求的指南

用例（USE CASES）

- 每日简报：dots / Duet
- GitHub 监控：Claw / OpenClaw
- 文档维护：Cue / Duet
- 竞争对手调研：Muse / Gemini
- 依赖监控：OpenClaw / Hermes
- 事件跟踪：Grok / Cue
- 会议准备：Gemini / Duet
- 个人知识：Hermes / Muse
- 本地开发自动化：AutoClaw / dots

决策指南（DECISION GUIDE）

- 已在使用 ChatGPT / Codex：dots
- 在 Slack / Teams 中工作：Grok Bot
- 以 Google Workspace 为核心：Gemini Task
- 想要主动型幕僚长：Duet / Muse
- 偏好消息优先的使用方式：Cue / Claw
- 优先考虑安全与自托管：OpenClaw / Hermes
- 一键本地安装：AutoClaw

从一项重复性任务开始。权限保持最小，随着查看日志再逐步放宽。

试点清单（PILOT CHECKLIST）
任务频率与时间成本

失败时的影响与恢复

所需权限范围

人工兜底

来源：厂商文档与用例，S01–S10（核查于 2026 年 12 月 4 日）

## Conclusion

下一个界面不是聊天窗口——而是智能体
采用常驻型智能体之前要确定的六个问题

01

常驻成为基线（Always-on becomes the baseline）

智能体运行在持久虚拟机与运行时上，而非会话中

02

记忆成为差异点（Memory becomes the differentiator）

记住什么、如何检索、何时遗忘

03

隔离决定安全性（Isolation determines safety）

虚拟机、沙箱与共享运行时差异显著

04

主动性与权限设计（Proactivity and permission design）

多少内容自动运行，哪些地方需要人工审批

05

生态与可扩展性（Ecosystem and extensibility）

连接器、技能、MCP 与 API 决定覆盖范围

06

成本转向按量计费（Costs move to usage-based）

订阅、积分、推理与运维费用相加

先委托一项重复性任务，再随着查看权限与日志逐步扩大范围

来源（SOURCES）
[S01] OpenAI dots
[S02] SpaceXSI Grok Bot
[S03] Meta Muse [S04] Anthropic Claude Duet
[S05] Google Tasks in Gemini

[S06] Manus Cue [S07] Genspark Claw
[S08] Z.ai AutoClaw
[S09] OpenClaw
[S10] Nous Research Hermes Agent

核查于 2026 年 12 月 4 日。价格、可用性与功能可能变化。完整来源见单独的参考文献。
