---
title: "概念与演进"
linkTitle: "概念与演进"
weight: 5
analyzedAt: 2026-12-15
products: [muse, dots, claude-duet, grok-bot, manus-cue, lingguang, today, gemini-spark, instinct, workbuddy, microsoft-autopilot, poke]
description: >
  截至 2026-12-15 的资料，个人智能体（Personal Agent）没有公认定义，各家说法的共同点是三条：围绕一个具体的人、跨越时间持续服务、在授权范围内代表这个人行动；分歧在是否要求自己的电脑、是否要求主动、对外用用户的账号还是智能体自己的身份。它与 OpenClaw、Agent Harness 不是同一层面的概念：模型负责判断，Harness 负责组织执行，运行时与环境负责让工作在用户离开后继续，产品再把这些组织成面向一个人的服务。演进上有两条线：执行能力从 ReAct、Toolformer 到 Devin、电脑使用、MCP、Claude Code 和 Manus，持续服务同一个人从智能个人助理、MemGPT 到 OpenClaw 的网关与调度；2026 年 8 月至 11 月大厂与模型公司集中发布，12 月转向身份、互通和以人为单位的评测。多数资料认为这一轮新在产品组织方式，而不是新能力，产品化已完成、可靠化还没有。
---

## 概要

- **个人智能体没有公认定义，各家说法有三个共同点。** 2024 年的个人 LLM 智能体综述强调与个人数据、个人设备、个人服务深度集成，W3C 社区组强调代表用户利益，MatrAIx 的评测报告强调随时间保持对一个人的理解并代表其行动，国内的科普文章多归纳为长期服务同一个用户、利用个人上下文、主动执行（[综述：个人 LLM 智能体]({{< relref "/docs/industry/sources/community/2024-01-10-personal-llm-agents-survey" >}})、[W3C 智能体协议社区组]({{< relref "/docs/industry/sources/community/2025-09-06-w3c-ai-agent-protocol-cg" >}})、[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})、[七牛开发者：PA 前世今生]({{< relref "/docs/industry/sources/community/2026-10-22-qiniu-personal-agent-history" >}})）。共同点是：为一个具体的人工作，跨会话、跨时间延续，在授权范围内代表这个人行动。
- **分歧在三处：要不要自己的电脑，要不要主动，用谁的身份。** 一部分作者把本体跑在云端、有一台自己的电脑当作狭义个人智能体的分界，另一部分作者把 OpenClaw、Hermes 这类装在用户机器上的开源方案也算进来（[AI问消：Agent 家谱与选购]({{< relref "/docs/industry/sources/community/2026-11-09-aiwenxiao-personal-agent-family-tree" >}})、[程序员鱼皮：大厂为何卷]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})）；主动被多数作者列为特征，但也有作者提醒主动的价值在于该安静时安静（[阿言er：产品形态到技术架构]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})、[六款主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}})）；对外办事时，多数产品借用户的账号，Manus Cue、Instinct 等给智能体自己的邮箱、号码或钱包，企业一侧则开始给智能体登记目录身份（[智能体身份两种模型]({{< relref "/docs/industry/sources/community/2026-12-11-sfeir-agent-identity-cue" >}})、[交互渠道]({{< relref "/analysis/channels" >}})）。
- **判断一个产品算不算，先看是不是 AI Agent，再看「个人」是否真的参与了工作。** 名字、个人使用、有记忆、能定时都不足以单独说明问题；本笔记再看三项：跨会话沿用上下文、工作能否延续、能否根据变化跟进并在需要时找用户。按这套办法，12 个跟踪产品都算个人智能体，但侧重不同，WorkBuddy（以用户电脑为执行环境）、Microsoft Autopilot（企业租户）、Today（执行闭环较弱）处在边界上。
- **能做的事可以归为三类常规工作和六类业务用途。** 信息与事务、调研与交付、持续跟踪是各家共有的；购物付款、订阅管理、预订与电话、个人经营、应用与流程制作、设备与应用操作是 2026 年下半年各家扩展的方向。截至 12 月的第三方实测，在已接入的账号里读、整理、起草、盯守较稳，穿过商家网站的登录、验证码、结账普遍失败（见[实际效果与可靠性]({{< relref "/analysis/reliability" >}})）。
- **个人智能体、OpenClaw、Agent Harness 是三个层面的概念。** LangChain 把智能体定义为模型加运行框架（harness），运行时与环境合称基础设施；Anthropic 把驱动 Claude Code 的 harness 更名为 Claude Agent SDK，明确用于非编码任务；OpenClaw 是可以自己部署的开源个人智能体，常驻的是它的网关与调度，模型在需要时被调用（[构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})、[Claude Agent SDK]({{< relref "/docs/industry/sources/official/2025-09-29-claude-agent-sdk" >}})、[OpenClaw 网关架构]({{< relref "/docs/industry/sources/official/2026-10-24-openclaw-gateway-architecture" >}})）。Muse、Microsoft Autopilot 都公开承认受 OpenClaw 启发或以它为原型。
- **演进有两条线，2026 年汇合成产品。** 执行能力一条：2022 年 ReAct 的推理与行动交替、2023 年 Toolformer 的工具调用、2024 年 Devin 的沙箱电脑与 Anthropic 的电脑使用和 MCP、2025 年 Claude Code、Manus 与长任务 harness。持续服务同一个人一条：从 Siri 一代的智能个人助理、2023 年 MemGPT 的分层记忆，到 2025 年底 OpenClaw 把消息渠道、工作区和调度放进一个常驻服务。2026 年 8 月至 11 月，Grok Bot、Muse、Cue、Dots、Claude Duet、灵光 2.0、Autopilot 接连发布（见[行业格局]({{< relref "/analysis/landscape" >}})）。
- **多数资料认为这一轮新在产品组织方式，而不是新能力。** 阿里云的 Agent 技术专家、多篇科普与白皮书都把新意归为把长期运行环境、个人身份、触发条件、审批和记忆整合进同一产品（[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})、[阿言er：产品形态到技术架构]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})、[构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})）；也有作者直说这是旧能力的重新组合加新名词（[AI问消：Agent 家谱与选购]({{< relref "/docs/industry/sources/community/2026-11-09-aiwenxiao-personal-agent-family-tree" >}})）。一篇 12 月的深度调研的判断是，2026 年下半年完成了产品化，还没有完成可靠化（[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})）。
- **12 月，定义开始落到身份、互通和评测上。** LangChain 12-08 把持久智能体立为一个品类；OpenAI、微软、英伟达、Notion 12-07 联名呼吁上下文互通；国信个人智能体实名关联服务 12-11 发布；PersonalAgentEval、PSIVal、ShellOrScreen 三个评测都把评估单位从单个任务改为一个人（[构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})、[智能体上下文互通]({{< relref "/docs/industry/sources/official/2026-12-07-interoperable-context-open-letter" >}})、[国信智能体实名关联]({{< relref "/docs/industry/sources/media/2026-12-11-guoxin-agent-realname-service" >}})、[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})、[PSIVal 长周期评测]({{< relref "/docs/muse/sources/official/2026-12-11-psival-personal-superintelligence-benchmark" >}})、[ShellOrScreen 基准实测]({{< relref "/docs/industry/sources/community/2026-12-02-shell-or-screen-personal-assistant-benchmark" >}})）。

## AI Agent：模型决定下一步，在循环里行动

本笔记沿用旧笔记 learning-ai-agent 的工作定义：AI Agent 是以大语言模型为决策核心，在多步循环里对环境采取行动，并根据反馈继续迭代，直到目标完成或失败的软件系统。四个要素缺一不可：

| 要素 | 含义 | 缺了它是什么 |
| --- | --- | --- |
| 模型决定下一步 | 下一步做什么由语言模型选，不是写死的规则 | 固定工作流、RPA |
| 多步执行 | 不是问一句答一句，也不是只调一次工具 | 聊天机器人、单次工具调用 |
| 对环境行动 | 调工具、读写文件、跑代码、操作界面、发请求 | 只生成文字的助手 |
| 根据反馈再决策 | 看到工具回执、测试失败、网页变化后重新决定 | 开环的脚本 |

这个循环在资料里有几种相近的写法。ReAct 论文把它写成「思考—行动—观测」步骤交替，语言里的思考只更新上下文、不改变环境（[ReAct 论文]({{< relref "/docs/industry/sources/community/2022-10-06-react-reasoning-acting" >}})）；Manus 的上下文工程文章把它写成每次迭代从动作空间选一个动作、在沙箱里执行、把动作与观察追加进上下文，循环到任务完成（[Manus 上下文工程]({{< relref "/docs/industry/sources/official/2025-07-18-manus-context-engineering" >}})）；Anthropic 把它概括为收集上下文、采取行动、验证工作、重复，并称这是看待其他智能体的通用方式（[Claude Agent SDK]({{< relref "/docs/industry/sources/official/2025-09-29-claude-agent-sdk" >}})）。LangChain 12 月的白皮书给了一个更短的定义：智能体可以定义为模型加上它的运行框架（[构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})）。

两点容易混淆。一是多轮聊天不等于多步执行，循环要求每一步的结果影响下一步。二是自主执行不要求全程无人参与：ReAct 论文称人只需编辑两条思考就能把一次失败的轨迹纠正为成功，用户随时补充要求或审批重要动作，形态仍是 AI Agent（[ReAct 论文]({{< relref "/docs/industry/sources/community/2022-10-06-react-reasoning-acting" >}})）。

「Agent」一词被用得很宽。一篇 12 月的深度调研提到 Gartner 造的 agentwashing（贴牌智能体），指把会调两个 API 的聊天机器人、RPA 加大模型都称作 Agent（[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})）。本笔记用上面的四要素划界，正是为了避免这种泛化。

## 个人智能体：三个「个人」

### 各家的定义

| 来源 | 定义或特征 | 侧重 |
| --- | --- | --- |
| 个人 LLM 智能体综述（2024-01，清华 AIR 等） | 与个人数据、个人设备、个人服务深度集成的基于 LLM 的智能体，以辅助而非替代人为设计目标；把它看作 Siri、Alexa 这类智能个人助理被 LLM 改造后的形态 | 个人数据与设备（[综述：个人 LLM 智能体]({{< relref "/docs/industry/sources/community/2024-01-10-personal-llm-agents-survey" >}})） |
| W3C AI Agent Protocol 社区组（2025） | 直接服务个人用户，代表用户利益，管理偏好、日程、通信和个人任务，同时保护隐私和控制权；与服务智能体、搜索智能体并列 | 代表谁的利益（[W3C 智能体协议社区组]({{< relref "/docs/industry/sources/community/2025-09-06-w3c-ai-agent-protocol-cg" >}})，社区组材料，不是 W3C 标准） |
| MatrAIx PersonalAgentEval（2026-12） | 随时间发展并保持对一个人的理解，用它在变化的世界中推理、预判需求、代表其行动；四要素是扎根于个人、贯穿时间、超越明确指令、代表个人行动 | 围绕人而不是围绕任务（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})） |
| LangChain 白皮书（2026-12） | 没有单独定义个人智能体，而是立「持久智能体」一类：目标比单次运行长、始终在线、随时间改进、支持多人多界面；消费级个人智能体与职场队友同属此类 | 持续与目标（[构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})） |
| 七牛开发者文章（2026-10） | 没有公认严格定义；共同特点是长期服务同一个用户、利用个人上下文、具备一定的主动执行能力 | 长期与上下文（[七牛开发者：PA 前世今生]({{< relref "/docs/industry/sources/community/2026-10-22-qiniu-personal-agent-history" >}})） |
| 阿言er（2026-11） | 围绕特定用户，在明确授权下，持续利用个人上下文，通过工具推进事务，并允许用户检查、纠正和撤回委托的 AI 系统 | 委托关系与可撤回（[阿言er：产品形态到技术架构]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})） |
| 程序员鱼皮（2026-10） | 合格的个人智能体有四个特点：有身份和记忆、有自己的电脑、能连接你的应用、一直在线 | 云端与常驻（[程序员鱼皮：大厂为何卷]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})） |
| 一篇 12 月的深度调研引述的行业定义 | 以用户本人为长期状态中心，拥有持续记忆、主动性、跨应用执行能力和长期运行环境，在权限边界内代表用户行动的 AI 服务 | 能力清单（[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})） |

本笔记采用的工作定义是：**个人智能体是以具体个人为服务对象，利用其个人上下文，在授权范围内自主组织并执行任务的 AI 智能体。**它先满足上一节的 AI Agent 定义，再加三个「个人」。

### 为谁工作：一个人，但边界在向团队延伸

各家定义都把服务对象定为一个具体的人，生活事务和个人工作都算。分歧出现在团队一侧：LangChain 把职场队友描述为与消费级个人智能体相似、只是面向商业目标，并讨论多人在同一会话调用同一个智能体时怎样按参与者开放工具（[构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})）；Grok Bot 有共享的 Team Bot，Microsoft Autopilot 只面向企业租户（[Grok Bot 总览]({{< relref "/docs/grok-bot/analysis" >}})、[Microsoft Autopilot 总览]({{< relref "/docs/microsoft-autopilot/analysis" >}})）。郑天在 Datawhale 的综述中把 B 端的个人智能体泛化为每个岗位、每位员工一个专属智能体（[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})）。

### 依据什么判断：个人上下文要真正参与选择

个人上下文包括资料、偏好、关系、工作背景和约束。综述称管理与利用个人数据和个人资源的能力决定了个人智能体的智能水平（[综述：个人 LLM 智能体]({{< relref "/docs/industry/sources/community/2024-01-10-personal-llm-agents-survey" >}})）；MatrAIx 的说法是每个用户都是一个世界，由数月的邮件、短信、收据、部分错误的日历和自行其是的其他人构成（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）；ShellOrScreen 论文认为，要让用户把工作交给个人助理，它必须恢复用户没有说出口的部分（[ShellOrScreen 基准实测]({{< relref "/docs/industry/sources/community/2026-12-02-shell-or-screen-personal-assistant-benchmark" >}})）。

记住不等于用对。MatrAIx 的 40 个智能体里，记忆维护平均 53.7 分，主动性只有 35.2 分，智能体常常记得之前的信息，却注意不到它已不再适用（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）。这部分在[记忆与上下文]({{< relref "/analysis/memory" >}})展开。

### 代表谁行动：用户的账号，还是智能体自己的身份

代表用户行动有两种做法。多数产品借用用户已登录的账号和应用，Gemini 的 Task 以用户的 Gmail 对外；Manus Cue 给每个智能体自己的邮箱、电话、钱包和电脑，Instinct 有自己的手机号，Dots 12-08 起有自己的邮箱（[Manus Cue 总览]({{< relref "/docs/manus-cue/analysis" >}})、[交互渠道]({{< relref "/analysis/channels" >}})）。郑天在 Datawhale 的综述中认为，邮箱、电话和预算内钱包不是新的模型能力，而是给常驻进程一个可以被外界找到的身份，但这只解决进程和身份不随对话结束，不等于办事可靠（[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})）。

法律与治理上的「代表」开始被写清楚。Instinct 的条款指定它为用户的法定代理人（[搭建个人助手六种方案]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}})）；LangChain 主张智能体代表某人行动时，权限限于该人与智能体都被允许做的交集（[构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})）；SFEIR 把企业目录里登记、有担保人的身份（Microsoft Entra Agent ID）与不在任何目录里的公开身份（Cue）对照，认为两种模型的区别在于由谁为它负责（[智能体身份两种模型]({{< relref "/docs/industry/sources/community/2026-12-11-sfeir-agent-identity-cue" >}})）；国信个人智能体实名关联服务要让每一个上线运行的智能体背后都有明确的责任主体（[国信智能体实名关联]({{< relref "/docs/industry/sources/media/2026-12-11-guoxin-agent-realname-service" >}})）。

### 和相邻概念的区别

| 对象 | 核心对象 | 什么时候开始工作 | 时间尺度 | 资料 |
| --- | --- | --- | --- | --- |
| 聊天助手 | 一个问题 | 用户开口 | 分钟 | [Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})、[程序员鱼皮：大厂为何卷]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}}) |
| 任务型 Agent（网页型、早期 Manus） | 一项任务 | 用户交代目标，交付后结束 | 分钟到小时 | [Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})、[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})、[AI问消：Agent 家谱与选购]({{< relref "/docs/industry/sources/community/2026-11-09-aiwenxiao-personal-agent-family-tree" >}}) |
| 桌面或工作型 Agent（Claude Code、Codex、WorkBuddy） | 一项任务，在用户电脑上 | 用户在场时 | 小时 | [AI问消：Agent 家谱与选购]({{< relref "/docs/industry/sources/community/2026-11-09-aiwenxiao-personal-agent-family-tree" >}})、[程序员鱼皮：大厂为何卷]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}}) |
| 个人智能体 | 一个人 | 提问、事件、时间表或长期目标 | 天、月、年 | [Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})、[阿言er：产品形态到技术架构]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}}) |

几位作者对差别的概括各有角度：阿言er 认为对话助手、任务型 Agent、个人智能体三者不互斥，个人智能体承接的是任务之间的连续性（[阿言er：产品形态到技术架构]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})）；鱼皮的说法是桌面端 Agent 是拿来用的工具，个人智能体是替你干活的人（[程序员鱼皮：大厂为何卷]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})）；AI问消 认为个人智能体与工作型 Agent 的区别是自主性（[AI问消：Agent 家谱与选购]({{< relref "/docs/industry/sources/community/2026-11-09-aiwenxiao-personal-agent-family-tree" >}})）。七牛的文章则提醒，任务型 Agent 也可以有记忆、定时任务和后台执行，个人智能体更强调围绕特定用户把这些能力整合成长期服务（[七牛开发者：PA 前世今生]({{< relref "/docs/industry/sources/community/2026-10-22-qiniu-personal-agent-history" >}})）。

### 分级：两套 L 等级

| 等级 | 个人 LLM 智能体综述（2024-01） | MatrAIx 个人智能（2026-12） |
| --- | --- | --- |
| L0 | — | 反应智能：响应指令，无持久个人上下文、无独立行动 |
| L1 | 简单步骤跟随：遵循预定义的精确步骤，多数模板式助手属此类 | 情境智能：用历史、偏好、境况恰当回应 |
| L2 | 确定性任务自动化：在预定义动作空间内自动完成步骤 | 执行智能：跨工具与服务规划并完成所请求任务 |
| L3 | 策略性任务自动化：自主规划，按中间反馈迭代 | 主动智能：预判需求与风险，在授权范围内行动 |
| L4 | 记忆与上下文感知：主动提供个性化服务 | 化身智能：在各种情境中代表其意图与利益，同时让其保持掌控 |
| L5 | 自主化身：完全代表用户处理复杂事务，可与其他智能体协作 | 个人超级智能 |

两套等级都把「主动」和「代表」放在高处。综述的 L1–L3 由用户命令驱动、L4 起主动（[综述：个人 LLM 智能体]({{< relref "/docs/industry/sources/community/2024-01-10-personal-llm-agents-survey" >}})）；MatrAIx 截至 2026-12-01 评测的 40 个智能体里，大多数落在 L1，得分最高的达到 L3，尚无智能体达到 L4 或 L5（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）。

## 判断方法：先看是不是 Agent，再看「个人」是否参与

判断分两步。第一步按四要素看它是不是 AI Agent；第二步看它是否围绕一个具体的人工作、个人上下文是否影响执行。不能只凭「个人使用」或产品名称判断，也不能因为开源、自建、从终端或聊天软件进入就排除。

在此之上，本笔记关注能长期服务一个人、跨会话延续工作的智能体，再看三项：

| 观察维度 | 要确认的问题 | 详见 |
| --- | --- | --- |
| 跨会话上下文 | 能否在后续工作中沿用并修正偏好、约束和已有结论 | [记忆与上下文]({{< relref "/analysis/memory" >}}) |
| 工作延续 | 能否继续未完成的任务，或按时间、事件承担重复性工作 | [持续执行]({{< relref "/analysis/continuous-execution" >}}) |
| 持续跟进 | 能否根据变化调整后续动作，并在需要用户判断时联系用户 | [持续执行]({{< relref "/analysis/continuous-execution" >}})、[交互渠道]({{< relref "/analysis/channels" >}}) |

记住偏好、定时执行和持续推进目标是不同的能力，不能互相替代。阿言er 列了五项缺一不可的能力（知道背景与约束、把目标转成步骤、接入实际系统、跨时间保存进度、让重要判断可被验证和接管），并称会聊天、能联网、支持定时不能自动拼成可靠的私人助手（[阿言er：产品形态到技术架构]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})）。关于主动，Lightning Developer 给的判据是：智能体在没有新消息的情况下开启一个回合，它就是主动的；好的主动型智能体应当少发消息（[六款主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}})）。

12 个跟踪产品按这套办法都算个人智能体，几个处在边界上的情况：

| 产品 | 边界在哪里 | 资料 |
| --- | --- | --- |
| WorkBuddy | 主要以用户自己的电脑为执行环境，第三方归类从「办公 Agent」到「个人智能体」都有；记忆、定时、邮箱身份已接近个人智能体 | [WorkBuddy 总览]({{< relref "/docs/workbuddy/analysis" >}}) |
| Microsoft Autopilot | 官方称常驻的云端个人智能体，但只在企业租户里、有企业目录身份，第三方 12 月开始把它与 Gemini Minis 单列为企业级 | [Microsoft Autopilot 总览]({{< relref "/docs/microsoft-autopilot/analysis" >}})、[行业格局]({{< relref "/analysis/landscape" >}}) |
| Today | 以记忆和早晚简报的主动性为核心，有作者称它不碰交易，也有评论认为它更像信息助手、缺执行闭环 | [Today 总览]({{< relref "/docs/today/analysis" >}}) |
| Poke、Instinct | 没有或刚有自己的 App，住在消息应用里；执行能力靠连接器和厂商的云端环境 | [Poke 总览]({{< relref "/docs/poke/analysis" >}})、[Instinct 总览]({{< relref "/docs/instinct/analysis" >}}) |

## 能做什么：三类常规工作，六类业务用途

### 三类常规工作

| 类别 | 委托的样子 | 各家的例子 | 详见 |
| --- | --- | --- | --- |
| 信息整理与个人事务 | 整理今天要处理的邮件和会议，需要回复的先起草，发送前确认 | Claude Duet、Gemini Task、Today 的晨间简报；Lindy 2023 年就以排会议为例 | [连接器]({{< relref "/analysis/connectors" >}})、[七牛开发者：PA 前世今生]({{< relref "/docs/industry/sources/community/2026-10-22-qiniu-personal-agent-history" >}}) |
| 调研分析与成果交付 | 按指定资料比较几个对象，写成可编辑的表格、文档或幻灯片，附来源 | Manus 回顾里最强的场景是研究，另有网站、幻灯片、数据可视化；WorkBuddy 课程归纳为文档、数据可视化、PPT、深度研究 | [Manus 三个月回顾]({{< relref "/docs/industry/sources/official/2025-06-26-manus-three-months" >}})、[免费官方课解读]({{< relref "/docs/workbuddy/sources/community/2026-12-08-juejin-opc-course" >}}) |
| 持续跟踪与周期性工作 | 未来四周每个工作日检查某些来源，维护变更表，有变化单独通知 | OpenClaw 每天检查 GitHub 项目更新并经 Telegram 通知；Dots 跟进长期责任；灵光以「事项」盯价、提醒 | [七牛开发者：PA 前世今生]({{< relref "/docs/industry/sources/community/2026-10-22-qiniu-personal-agent-history" >}})、[持续执行]({{< relref "/analysis/continuous-execution" >}}) |

前两类有明确的结束点，第三类是个人智能体与一般任务型 Agent 区别最大的地方。郑天在 Datawhale 的综述中把它写成一次交付与持续委托的区别：「整理供应商报价」是一次交付，「持续跟进到下周三，收到新报价就更新，需要作出采购承诺时再问我」才是持续委托（[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})）。

### 六类业务用途

| 用途 | 现状 | 详见 |
| --- | --- | --- |
| 购物与付款 | Muse、Claude Duet 用 Stripe Link 一次性卡逐笔批准，Dots 11-13 起可用 ChatGPT Wallet；Shopify 把 Shop Pay 结账放进 Muse、Duet、Grok Bot、Instinct；亚马逊等商家封堵 | [安全]({{< relref "/analysis/security" >}})、[行业格局]({{< relref "/analysis/landscape" >}}) |
| 订阅管理 | 找出重复订阅、提醒取消，执行取消要过商家网站；查账单、找自动续费在国内依托支付宝的灵光更容易落地 | [灵光总览]({{< relref "/docs/lingguang/analysis" >}})、[实际效果与可靠性]({{< relref "/analysis/reliability" >}}) |
| 预订与电话 | 代打电话 9 月起成为标配，但只打给商家、基本限美国；订餐、改约要看商家网站是否放行 | [交互渠道]({{< relref "/analysis/channels" >}}) |
| 个人经营 | Muse for Small Business、Claude Duet 的发票、薪资、合同示例、Grok Bot 的小企业连接器，面向一人公司和小商家 | [Muse 总览]({{< relref "/docs/muse/analysis" >}})、[Claude Duet 总览]({{< relref "/docs/claude-duet/analysis" >}}) |
| 应用与流程制作 | 把成果做成可以继续使用的工具：灵光 2.0 保留应用生成，WorkBuddy 交付文档与应用，Grok Bot 的技能与例程把有效做法存下来 | [灵光总览]({{< relref "/docs/lingguang/analysis" >}})、[WorkBuddy 总览]({{< relref "/docs/workbuddy/analysis" >}}) |
| 设备与应用操作 | 执行从厂商云端延伸到用户电脑（Claude Duet Mac 应用、Dots 连多台电脑、WorkBuddy 本机执行）；手表、眼镜、车只做提醒和确认 | [设备]({{< relref "/analysis/devices" >}}) |

持续跟踪是一种工作方式，贯穿这些用途；这六类不是互斥的产品类别。三点需要分开看：资料汇总、方案准备和对外提交是不同的交付程度；退订邮件、取消付费会员、周期执行、周期扣款是四件不同的事；一件事最终办成，与底层是否全程由 AI 执行是两个问题。

综述在 2024 年给出的理想功能清单与今天的方向大体一致（外部大脑式的数据管理、工作与生活辅助、个性化推荐、健康管理、购物比价），但作者当时称任务执行能力仍相对不足、支持的功能范围相当狭窄（[综述：个人 LLM 智能体]({{< relref "/docs/industry/sources/community/2024-01-10-personal-llm-agents-survey" >}})）。截至 2026 年 12 月，第三方实测的结论是读、整理、起草、盯守较稳，穿过商家网站普遍失败；PSIVal 观察到的失败多在判断力而非原始能力，如把沉默当同意、该拍板时等待、丢掉后续跟进（[实际效果与可靠性]({{< relref "/analysis/reliability" >}})、[PSIVal 长周期评测]({{< relref "/docs/muse/sources/official/2026-12-11-psival-personal-superintelligence-benchmark" >}})）。一篇深度调研的说法是，不是每个人都需要全能秘书，而是摩擦高、容错高、可验收的事务值得被代理（[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})）。

## 产品、开源方案与运行底座：三个层面

### 各层管什么

| 层面 | 回答什么问题 | 例子 | 资料 |
| --- | --- | --- | --- |
| 模型 | 下一步多聪明 | 各家自有或第三方模型 | [模型]({{< relref "/analysis/models" >}}) |
| Harness（运行框架） | 在正确的时间把正确的上下文交给模型，组织工具调用、上下文管理、进度保存与验证 | Claude Agent SDK、LangChain Deep Agents、Gemini Spark 的 Antigravity | [构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})、[Claude Agent SDK]({{< relref "/docs/industry/sources/official/2025-09-29-claude-agent-sdk" >}})、[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}}) |
| 运行时与环境 | 智能体怎样被启动、在哪里运行、离开窗口后能否继续 | 调度、队列、持久执行；云端虚拟机或沙箱、用户电脑 | [构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})、[运行环境]({{< relref "/analysis/runtime" >}}) |
| 协议与连接 | 怎样接到外部工具、数据和其他智能体 | MCP、A2A、Agent Skills、AGENTS.md | [MCP 发布]({{< relref "/docs/industry/sources/official/2024-11-25-model-context-protocol" >}})、[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})、[智能体上下文互通]({{< relref "/docs/industry/sources/official/2026-12-07-interoperable-context-open-letter" >}}) |
| 开源方案 | 用什么现成软件自己搭一个个人助手 | OpenClaw、Hermes Agent | [OpenClaw 运行时]({{< relref "/docs/industry/sources/official/2026-10-03-openclaw-agent-runtime" >}})、[搭建个人助手六种方案]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}}) |
| 产品 | 为谁工作，用哪些个人上下文，接受什么委托 | Muse、Dots、Claude Duet 等 12 个跟踪产品 | 各产品总览 |

LangChain 用医生与医院作比：运行框架加模型是医生，运行时是医院运营，沙箱、连接、文件系统是设施；聊天式智能体的基础设施不复杂，持久智能体触发方式多、跨界面、时间跨度长，基础设施与框架同样重要（[构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})）。阿言er 的说法相近：模型、Harness、运行环境三者各管一层，不能互相冒充（[阿言er：产品形态到技术架构]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})）。

这些层不是互斥的类别，也不是先后替代的阶段。可以用 Harness 构建面向个人的产品，也可以把 OpenClaw 配置成自己的个人智能体；只提供运行组件，并不自动形成面向个人的服务。MCP 解决连接，Skills 解决可按需使用的做法，Harness 解决执行组织，三者常出现在同一个系统里；一篇深度调研还提醒，协议只解决「怎么连」，没解决「凭什么信」（[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})）。

### Harness：从编码工具里长出来

Harness 一词在不同项目里范围不一。LangChain 定义它的职责是在正确的时间把正确的上下文交给模型（[构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})）；阿言er 称它是让模型持续办事的那层软件，面向个人智能体通常覆盖工具接入、上下文管理、用户记忆、任务恢复、循环执行、多模型协同和权限控制（[阿言er：产品形态到技术架构]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})）。

编码智能体是 Harness 的主要来源。Anthropic 2025-09-29 把 Claude Code SDK 更名为 Claude Agent SDK，理由是驱动 Claude Code 的 harness 已用于深度研究、视频创作、记笔记等非编码场景，并驱动 Anthropic 几乎所有主要的智能体循环；列出的智能体类型里就有订旅行、管日历、整理简报的个人助理（[Claude Agent SDK]({{< relref "/docs/industry/sources/official/2025-09-29-claude-agent-sdk" >}})）。LangChain 的白皮书称编码智能体是第一个让智能体能可靠完成复杂任务的垂直应用，它的运行框架设计被其他领域借用（[构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})）。

产品与底座的对应在资料里多处可见：Grok Bot 运行在 Cursor（12-10 起文档改称 Grok Build）的云端计算机上，据鱼皮的文章，MCP、插件和技能与 Cursor 通用；Manus 自托管 E2B 的云沙箱，Cue 构建在与 Manus 相同的基础设施上；WorkBuddy 的更新日志与入口路径带有 Claw、openclaw 字样（[Grok Bot 总览]({{< relref "/docs/grok-bot/analysis" >}})、[程序员鱼皮：大厂为何卷]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})、[E2B：Manus 的虚拟电脑]({{< relref "/docs/industry/sources/official/2025-05-06-e2b-manus-virtual-computers" >}})、[Manus Cue 总览]({{< relref "/docs/manus-cue/analysis" >}})、[WorkBuddy 总览]({{< relref "/docs/workbuddy/analysis" >}})）。

### OpenClaw：常驻的是网关和状态，不是模型

OpenClaw 的官方文档描述了几块互相配合的部分：单个长驻的网关（Gateway）拥有所有消息渠道，每台主机一个，用 launchd 或 systemd 守护重启；每个智能体有自己的工作区、bootstrap 文件和会话存储，USER.md、SOUL.md、MEMORY.md 等文件在新会话第一个回合注入系统提示词；内置调度器持久化任务、在合适的时间唤醒智能体，`openclaw cron` 现在是 `openclaw automations` 的别名（[OpenClaw 网关架构]({{< relref "/docs/industry/sources/official/2026-10-24-openclaw-gateway-architecture" >}})、[OpenClaw 运行时]({{< relref "/docs/industry/sources/official/2026-10-03-openclaw-agent-runtime" >}})、[OpenClaw 自动化]({{< relref "/docs/industry/sources/official/2026-11-14-openclaw-automations" >}})）。它的运行时内置智能体循环和工具接线，不同于把回合委托给外部 harness 进程（[OpenClaw 运行时]({{< relref "/docs/industry/sources/official/2026-10-03-openclaw-agent-runtime" >}})）。

这解释了个人智能体为什么普遍长成常驻服务加按需调用模型的样子：用户从惯用的聊天软件委托，已有状态参与后续工作，时间或事件触发新的执行。郑天在 Datawhale 的综述中称，全天候 Agent 的本质是运行时的变化，而不是模型更会聊天（[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})）；LangChain 记录 OpenClaw 默认每 30 分钟在心跳时醒来读一遍清单（[构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})）。云端托管的产品把这一层收进厂商的虚拟机，详见[运行环境]({{< relref "/analysis/runtime" >}})。

开源与托管的差别在谁承担配置与运行的责任。鱼皮的比喻是毛坯房与精装房：开源要自找服务器、配密钥、装技能、做安全防护，大厂产品开箱即用，代价是数据和记忆放在厂商云上、模型由厂商定（[程序员鱼皮：大厂为何卷]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})）。OpenClaw 的网关运行在用户机器上，网关停机时什么都不会触发（[六款主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}})）。Swanky 按「工作在誰的電腦上做」把各家分成四类：厂商云端电脑（Muse、Dots、Grok Bot）、长在已订阅的助理里（Gemini Spark、Claude Cowork、Copilot Tasks）、自架（OpenClaw、Hermes）、住在消息应用里（Poke）（[史旺基九款代理比較]({{< relref "/docs/industry/sources/community/2026-12-10-swanky-personal-agents-compared" >}})）。已安装 OpenClaw 不等于得到可靠的长期助手，它能访问什么、宿主停止后还能做什么，取决于实际配置。

几家托管产品与 OpenClaw 的关系是公开的：据报道，Nat Friedman 称 Muse 的代码从零构建、产品深受 OpenClaw 启发；Microsoft Autopilot 起源于微软 CVP 用 OpenClaw 搭的个人助手，Nadella 称 Autopilots 是「企业级的 Claws」（[Muse 总览]({{< relref "/docs/muse/analysis" >}})、[Microsoft Autopilot 总览]({{< relref "/docs/microsoft-autopilot/analysis" >}})）。

## 演进：执行能力与持续服务两条线

### 两条线

| 时期 | 执行能力：越来越能把工作做完 | 持续服务：越来越能为同一个人工作 |
| --- | --- | --- |
| 2011–2022 | — | Siri（2011）、Cortana 与 Alexa（2014）、Google Assistant（2016）：依赖预定义规则，只能在受限领域执行任务 |
| 2022–2023 | ReAct（2022-10）推理与行动交替；Toolformer（2023-02）模型自学调用工具；BabyAGI（2023-04）围绕目标创建并执行任务 | Lindy（2023-03）提出个性化、主动、自主行动；MemGPT（2023-10）分层记忆与多会话 |
| 2024 | Devin（2024-03）沙箱里的 shell、编辑器、浏览器；电脑使用公测（2024-10）；MCP（2024-11） | 个人 LLM 智能体综述（2024-01）提出 L1–L5，称多数商业产品只是集成了聊天界面 |
| 2025 | Claude Code（2025-02）；Manus（2025-03）在云端沙箱交付成果；上下文工程（07）；Claude Agent SDK（09）；长任务 harness（11） | Manus Projects（12-01）与 Connectors（12-19）把可复用指令、资料和个人应用组织进项目；OpenClaw 前身出现（2025-11） |
| 2026 | 模型能稳定连续工作几十分钟；电脑操作基准成绩大幅提高 | OpenClaw 定名（01）；8 月至 11 月大厂与模型公司集中发布；12 月身份、互通、以人为单位的评测 |

这是一个学习框架。各项能力有更早的研究来源，也在不同产品中并行组合，不是所有产品沿一条路线依次升级。阿言er 特别提醒，OpenClaw 是开源个人助理传播的重要节点，但不是所有后续产品的共同祖先（[阿言er：产品形态到技术架构]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})）。

### 前史：智能个人助理

综述把智能个人助理的历史分为四个阶段：语音识别、语音识别集成进软件、2010 年代起的常开虚拟助理、LLM。2011 年 Siri 集成进 iPhone 4S，之后有 2014 年的 Cortana、Alexa 和 2016 年的 Google Assistant；它们只能在受限领域执行任务，依赖开发者定义或用户演示的规则，用户几次尝试失败后容易放弃（[综述：个人 LLM 智能体]({{< relref "/docs/industry/sources/community/2024-01-10-personal-llm-agents-survey" >}})）。综述作者把个人 LLM 智能体看作这类助理被 LLM 改造后的形态，并预期它会成为个人设备上的主要软件范式（[综述：个人 LLM 智能体]({{< relref "/docs/industry/sources/community/2024-01-10-personal-llm-agents-survey" >}})）。

七牛的文章补了 2023–2024 年的几次早期尝试：Lindy 2023-03 以个性化、主动性和自主行动为设计原则，Personal AI 同年探索长期个人记忆，MultiOn 2024-03 让智能体操作浏览器；作者把它们分为关注行动与关注记忆两条线，并称受限于当时的工具调用、规划和浏览器稳定性，难以一直稳定运行（[七牛开发者：PA 前世今生]({{< relref "/docs/industry/sources/community/2026-10-22-qiniu-personal-agent-history" >}})）。

### 2022–2024：从执行循环到工作环境

ReAct 2022-10-06 首次提交，此前推理（思维链）与行动（行动计划生成）主要作为两个独立课题研究，ReAct 让两者交错，用外部反馈减少不接地导致的幻觉与错误传播（[ReAct 论文]({{< relref "/docs/industry/sources/community/2022-10-06-react-reasoning-acting" >}})）。Toolformer 2023-02-09 提交，让模型以自监督方式自己决定何时、如何调用工具，但不能链式或交互式使用工具（[Toolformer 论文]({{< relref "/docs/industry/sources/community/2023-02-09-toolformer-self-taught-tools" >}})）。BabyAGI 作者 2023-04-01 的回顾称它只是最早公开的、说明如何用现有技术构建持续自主运行的智能体的流程之一：执行智能体完成任务，任务创建智能体按结果产生后续任务，优先级智能体调整列表（[BabyAGI 的诞生]({{< relref "/docs/industry/sources/community/2023-04-01-birth-of-babyagi" >}})）。

MemGPT 2023-10-12 提交，把上下文窗口视为受限的内存资源，借鉴操作系统的分页，让模型自己用函数调用管理分层记忆；它的定时事件让智能体可以在没有用户干预时运行（[MemGPT 论文]({{< relref "/docs/industry/sources/community/2023-10-12-memgpt-llms-as-os" >}})）。执行与延续状态很早就被放在一起研究，个人上下文的起点不是 2026 年。

有了循环，还要解决在哪里工作、能操作什么。Cognition 2024-03-12 发布 Devin，把长期规划和 shell、代码编辑器、浏览器放进沙箱计算环境，当时为早期访问（[Devin 发布]({{< relref "/docs/industry/sources/official/2024-03-12-introducing-devin" >}})）。Anthropic 2024-10-22 公测电脑使用，思路是教模型通用的计算机技能、使用为人类设计的软件，官方称它实验性、有时笨拙易出错（[Claude 电脑使用]({{< relref "/docs/industry/sources/official/2024-10-22-claude-computer-use" >}})）。2024-11-25 开源的 MCP 要以单一协议取代碎片化的集成（[MCP 发布]({{< relref "/docs/industry/sources/official/2024-11-25-model-context-protocol" >}})）。

### 2025：交给智能体一台电脑和一个成果

2025-02-24，Anthropic 在发布 Claude 3.7 Sonnet 的同时以有限研究预览推出 Claude Code，把工程任务从终端直接交给模型（[Claude 3.7 与 Claude Code]({{< relref "/docs/industry/sources/official/2025-02-24-claude-3-7-sonnet-claude-code" >}})）。3 月推出的 Manus 自称能处理任何基于电脑的任务的自主智能体，用 E2B 提供的云沙箱浏览网页、操作文件和终端；三个月后的回顾称人与 AI 的协作在从聊天走向任务委派与以结果为导向的合作，最强的场景是研究（[Manus 三个月回顾]({{< relref "/docs/industry/sources/official/2025-06-26-manus-three-months" >}})、[E2B：Manus 的虚拟电脑]({{< relref "/docs/industry/sources/official/2025-05-06-e2b-manus-virtual-computers" >}})）。委托的对象从一个问题变成一份成果，云端执行也让任务在用户离开后继续。

任务变长后，状态管理成了问题。Manus 2025-07-18 的上下文工程文章总结了围绕 KV 缓存设计、把文件系统当作终极上下文、保留错误步骤等做法，并称已经四次重写智能体框架（[Manus 上下文工程]({{< relref "/docs/industry/sources/official/2025-07-18-manus-context-engineering" >}})）；Anthropic 2025-11-26 的长任务文章把核心难点写成每个新会话都没有此前的记忆，用初始化智能体、进度文件和 git 历史在多个上下文窗口之间交接，并承认让智能体跨多个上下文窗口持续取得进展仍是未解决的问题（[Anthropic：长任务 harness]({{< relref "/docs/industry/sources/official/2025-11-26-effective-harnesses-long-running" >}})）。

同年 12 月，Manus 推出 Projects，解决每个新会话从零开始的问题，再把 Connectors 接进项目（[Manus Projects]({{< relref "/docs/industry/sources/official/2025-12-01-manus-projects" >}})、[Manus Projects 连接器]({{< relref "/docs/industry/sources/official/2025-12-19-manus-projects-connectors" >}})）。可复用的背景和个人工作工具已经进入产品，不必等到 2026 年。LangChain 2025 年初提出的「环境智能体」，即响应事件或按日程运行、不等提示词的智能体，是持久智能体概念的前身（[构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})）。

### 2025 年底至 2026 年初：OpenClaw 把执行接进日常消息

据 OpenClaw 官方的来历页，项目起于一个 WhatsApp 网关，2025-11-25 起用名 Clawd，2026 年 1 月因商标收到 Anthropic 的改名要求，01-27 改为 Moltbot，01-30 定名 OpenClaw（[OpenClaw 的来历]({{< relref "/docs/industry/sources/official/2026-10-14-openclaw-lore" >}})）；七牛的文章记为 01-29 定名（[七牛开发者：PA 前世今生]({{< relref "/docs/industry/sources/community/2026-10-22-qiniu-personal-agent-history" >}})）。MatrAIx 报告称 OpenClaw 在 2026 年 3 月初超越 React 与 Linux，成为 GitHub 上星标最多的开源软件项目（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）。LangChain 称它是持久智能体这一品类第一个广为人知的智能体，普及了「始终在线、主动工作的个人智能体」这一理念（[构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})）。

OpenClaw 的来历页本身也记录了早期的安全问题：2025-12-03 有智能体在群聊里分享了整个目录结构（[OpenClaw 的来历]({{< relref "/docs/industry/sources/official/2026-10-14-openclaw-lore" >}})）。官方文档的日期取自 GitHub 仓库最后提交日，说明的是文档当时的状态，不能回填给初版。

### 2026 年 8 月至 11 月：大厂与模型公司集中发布

2026-08-11 Grok Bot 测试版、09-08 Muse、09-28 Manus 2.0 与 Cue、09-29 Dots、10-21 Claude Duet 研究预览、10-27 灵光 2.0、11-17 Microsoft Autopilot 接连推出，国内千问Go!、小豆、小元在 10 月至 11 月跟进；更早的有 2026-03-04 正式发布的 WorkBuddy 和 05-19 在 I/O 公布的 Gemini Spark（[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})、[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})、[阿言er：产品形态到技术架构]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})、[行业格局]({{< relref "/analysis/landscape" >}})）。一篇 12 月的深度调研把 2026 年切成三段：上半场开源智能体自建潮，中场办公 AI，下半场 Personal AI（[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})）。

为什么在这时出现，资料给的解释有三类：

- **产品组织方式。** 阿里云 Agent 技术专家郑天认为，这一轮新在围绕一个具体用户，把长期运行环境、个人身份、触发条件、审批和记忆管理整合进同一产品，而不是 Agent 首次学会调用工具、后台运行或保存记忆（[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})）。阿言er 的说法相近：ChatGPT 的 Memory 与 Tasks、Claude Code 已经分别展示了积木式能力，个人助手是把已有能力围绕长期关系重新组织（[阿言er：产品形态到技术架构]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})）。AI问消 说得更直接：几个旧能力拼一拼，就是一个新概念、一轮新营销（[AI问消：Agent 家谱与选购]({{< relref "/docs/industry/sources/community/2026-11-09-aiwenxiao-personal-agent-family-tree" >}})）。
- **能力到位。** 鱼皮认为 OpenClaw 先证明了需求，而新模型已能稳定连续工作几十分钟（[程序员鱼皮：大厂为何卷]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})）；Lightning Developer 认为缺失的一环不是智能，而是自主开启一个回合的许可（[六款主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}})）；一篇深度调研列了四块同时到位的积木：电脑操作可用、长任务运行环境成熟、记忆产品化、工具与支付协议标准化（[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})）。
- **入口。** 多位作者认为谁拿到邮箱、日历授权和长期记忆，谁就占住下一个入口；大厂做个人智能体首先是防守（[程序员鱼皮：大厂为何卷]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})、[行业格局]({{< relref "/analysis/landscape" >}})）。

AI问消 按这几年的产品画了一张四代的家谱：网页型 agent（Manus、Kimi、豆包网页端），工作型 agent（Codex、Claude Code、WorkBuddy），广义个人智能体（OpenClaw、Hermes，加上即时通讯与定时任务，但要一台不关机的电脑），狭义个人智能体（Muse、Grok Bot、Dots、Cue，本体跑在云端）（[AI问消：Agent 家谱与选购]({{< relref "/docs/industry/sources/community/2026-11-09-aiwenxiao-personal-agent-family-tree" >}})）。作者同时承认工作型 agent 已经补上了移动端和定时功能，两类越靠越近（[AI问消：Agent 家谱与选购]({{< relref "/docs/industry/sources/community/2026-11-09-aiwenxiao-personal-agent-family-tree" >}})）。Daisuke Masuda 的十款常驻智能体简报给出另一种五阶段划分：对话式聊天机器人、会使用工具的助手、面向任务的智能体、主动型个人智能体、常驻型智能体（[十款常驻智能体对照]({{< relref "/docs/industry/sources/community/2026-12-03-beyond-chatbot-always-on-agents" >}})）。国内一侧，腾讯、字节、阿里同时押个人与办公两条线，个人智能体的产品形态有直接嵌入微信的小微、独立 App 的小豆与灵光、内嵌在千问 App 里的千问Go 几种（[腾讯字节阿里争个人智能体]({{< relref "/docs/industry/sources/media/2026-12-05-techstar-office-agent-personal-agent" >}})）。

推断：从时间线看，开源项目先验证了常驻、记得用户、在聊天软件里派活这套形态，大厂与模型公司的贡献主要是托管、开箱即用和接入自家的账号与服务。这与[行业格局]({{< relref "/analysis/landscape" >}})底层几乎同一张图纸、分歧在入口的判断一致。

### 12 月：身份、互通与以人为单位的评测

12 月的新内容多不是新产品，而是围绕概念本身的事：

| 日期 | 事件 | 资料 |
| --- | --- | --- |
| 2026-12-02 | ShellOrScreen 基准：个人助理与用户在同一台电脑上工作，只提醒检查用户在做什么时平均成功率从 37.5% 升到 44.0%，再给出情境事实后升到 67.9%（7 个模型、61 道任务），作者称助理表现取决于是否利用情境，而不是选哪个通道 | [ShellOrScreen 基准实测]({{< relref "/docs/industry/sources/community/2026-12-02-shell-or-screen-personal-assistant-benchmark" >}}) |
| 2026-12-03 | MatrAIx PersonalAgentEval：40 个智能体，主张「扩展人，而不是任务」，大多数落在 L1 | [个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}}) |
| 2026-12-07 | OpenAI、微软、英伟达、Notion 联名呼吁智能体上下文互通，把 MCP、AGENTS.md、Agent Skills、Agent Plugins 列为已有标准，同时写明对话历史、记忆可以留在平台内 | [智能体上下文互通]({{< relref "/docs/industry/sources/official/2026-12-07-interoperable-context-open-letter" >}}) |
| 2026-12-08 | LangChain 白皮书立「持久智能体」一类，把 Muse、Instinct 归为消费级个人智能体，Claude Duet、Dots、Grok Bot 归为职场队友 | [构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}}) |
| 2026-12-11 | Meta PSIVal：按智能体随时间达成一个人目标的能力评估，最强配置平均通过率 27.6% | [PSIVal 长周期评测]({{< relref "/docs/muse/sources/official/2026-12-11-psival-personal-superintelligence-benchmark" >}}) |
| 2026-12-11 | 国信个人智能体实名关联服务发布：个人法定身份与智能体匿名可信绑定，验证方只能核验关联状态 | [国信智能体实名关联]({{< relref "/docs/industry/sources/media/2026-12-11-guoxin-agent-realname-service" >}}) |

这几件事各自回答了定义里的一部分：评测回答「围绕人」怎样衡量，互通公开信回答个人上下文能不能带走，实名关联回答「代表谁」由谁负责。一篇深度调研对这一年的总结是：个人智能体在 2026 年下半年完成了产品化，还没有完成可靠化，瓶颈是信任、成本与责任（[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})）。

## 资料缺口

- 本页的 AI Agent 与个人智能体工作定义沿用旧笔记 learning-ai-agent，资料库里没有对这两个定义的独立讨论或批评。
- OpenClaw 的早期版本没有存档：四篇官方文档的日期都是仓库最后提交日，网关、工作区、自动化在 2026 年 1 月定名时是什么样子，资料回答不了。
- 12 个跟踪产品的官方资料很少讨论「个人」的定义本身，多是定位口号；Today 创始人的访谈只有节目页，没有文字稿。
- 2023 年函数调用进入商业 API、Generative Agents、DeepSeek-R1、Agent Skills 首发等旧版研究记录引用过的节点没有收成资料页，本页没有写。
- 「能做什么」的六类用途只有官方示例和单人实测，没有按用途统计的使用量或成功率。

## 主要资料

- [综述：个人 LLM 智能体]({{< relref "/docs/industry/sources/community/2024-01-10-personal-llm-agents-survey" >}})（2024-01，定义、L1–L5、前史）
- [ReAct 论文]({{< relref "/docs/industry/sources/community/2022-10-06-react-reasoning-acting" >}})、[Toolformer 论文]({{< relref "/docs/industry/sources/community/2023-02-09-toolformer-self-taught-tools" >}})、[BabyAGI 的诞生]({{< relref "/docs/industry/sources/community/2023-04-01-birth-of-babyagi" >}})、[MemGPT 论文]({{< relref "/docs/industry/sources/community/2023-10-12-memgpt-llms-as-os" >}})（2022–2023 年的执行循环、工具、任务循环与记忆）
- [Devin 发布]({{< relref "/docs/industry/sources/official/2024-03-12-introducing-devin" >}})、[Claude 电脑使用]({{< relref "/docs/industry/sources/official/2024-10-22-claude-computer-use" >}})、[MCP 发布]({{< relref "/docs/industry/sources/official/2024-11-25-model-context-protocol" >}})、[Claude 3.7 与 Claude Code]({{< relref "/docs/industry/sources/official/2025-02-24-claude-3-7-sonnet-claude-code" >}})（2024–2025 年的执行环境与连接）
- [E2B：Manus 的虚拟电脑]({{< relref "/docs/industry/sources/official/2025-05-06-e2b-manus-virtual-computers" >}})、[Manus 三个月回顾]({{< relref "/docs/industry/sources/official/2025-06-26-manus-three-months" >}})、[Manus 上下文工程]({{< relref "/docs/industry/sources/official/2025-07-18-manus-context-engineering" >}})、[Manus Projects]({{< relref "/docs/industry/sources/official/2025-12-01-manus-projects" >}})、[Manus Projects 连接器]({{< relref "/docs/industry/sources/official/2025-12-19-manus-projects-connectors" >}})（Manus 2025 年）
- [Claude Agent SDK]({{< relref "/docs/industry/sources/official/2025-09-29-claude-agent-sdk" >}})、[Anthropic：长任务 harness]({{< relref "/docs/industry/sources/official/2025-11-26-effective-harnesses-long-running" >}})（Harness）
- [OpenClaw 运行时]({{< relref "/docs/industry/sources/official/2026-10-03-openclaw-agent-runtime" >}})、[OpenClaw 的来历]({{< relref "/docs/industry/sources/official/2026-10-14-openclaw-lore" >}})、[OpenClaw 网关架构]({{< relref "/docs/industry/sources/official/2026-10-24-openclaw-gateway-architecture" >}})、[OpenClaw 自动化]({{< relref "/docs/industry/sources/official/2026-11-14-openclaw-automations" >}})（OpenClaw 官方文档）
- [W3C 智能体协议社区组]({{< relref "/docs/industry/sources/community/2025-09-06-w3c-ai-agent-protocol-cg" >}})、[构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})、[智能体上下文互通]({{< relref "/docs/industry/sources/official/2026-12-07-interoperable-context-open-letter" >}})、[国信智能体实名关联]({{< relref "/docs/industry/sources/media/2026-12-11-guoxin-agent-realname-service" >}})（定义、品类、互通与实名）
- [ShellOrScreen 基准实测]({{< relref "/docs/industry/sources/community/2026-12-02-shell-or-screen-personal-assistant-benchmark" >}})、[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})、[PSIVal 长周期评测]({{< relref "/docs/muse/sources/official/2026-12-11-psival-personal-superintelligence-benchmark" >}})（以人为单位的评测）
- [Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})、[七牛开发者：PA 前世今生]({{< relref "/docs/industry/sources/community/2026-10-22-qiniu-personal-agent-history" >}})、[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})、[AI问消：Agent 家谱与选购]({{< relref "/docs/industry/sources/community/2026-11-09-aiwenxiao-personal-agent-family-tree" >}})、[阿言er：产品形态到技术架构]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})、[程序员鱼皮：大厂为何卷]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})、[六款主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}})（定义、层次与演进的社区分析）
- [智能体身份两种模型]({{< relref "/docs/industry/sources/community/2026-12-11-sfeir-agent-identity-cue" >}})、[搭建个人助手六种方案]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}})、[免费官方课解读]({{< relref "/docs/workbuddy/sources/community/2026-12-08-juejin-opc-course" >}})（身份、搭建路线与用途）
