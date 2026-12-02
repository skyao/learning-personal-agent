---
title: "2026 年最佳个人智能体：记忆、安全与成本对照"
linkTitle: "最佳个人智能体对照"
date: 2026-11-22
originalTitle: "Best Personal AI Agents in 2026"
sourceUrl: "https://www.marktechpost.com/2026/11/22/best-personal-ai-agents-2026/"
author: "Asif Razzaq"
publisher: "MarkTechPost"
language: en
fidelity: 转载全文
reprintUrl: "https://itsthecoin.com/best-personal-ai-agents-in-2026-openclaw-hermes-agent-gemini-spark-and-more-compared-on-memory-security-and-cost/"
translation: 已翻译
collectedAt: 2026-11-28
tags: [实测评测, 安全, 记忆与上下文, 开放与价格]
products: [gemini-spark, dots, muse]
---

{{< source-info >}}

**收录说明**：原站对直接下载返回 Cloudflare 验证页，改用 itsthecoin.com 的完整转载（reprintUrl），经核对含全部关键句；转载页无原站的来源链接清单，仅有作者简介与「Originally published by marktechpost.com」一行；转载页 ld:datePublished 为 2026-11-23（转载日期），原文日期仍用 2026-11-22；无图片。

**内容摘要**：该文按记忆、安全、成本三轴对照 7 款产品，价格为截至 2026 年 11 月 21 日的美国标价，排名分别为 Hermes Agent、OpenClaw、Gemini Spark、OpenAI dots、Meta Muse、Perplexity Personal Computer，以及 NanoClaw、IronClaw、ZeroClaw 三个开源分支。Hermes Agent 的记忆为持久化的 MEMORY.md 与 USER.md 文件，配 SQLite FTS5 会话搜索与自写技能，未回应的审批提示在 300 秒后被拒绝；OpenClaw 默认给予完整主机访问权限、沙箱为可选项，CVE-2026-25253 可通过 WebSocket 来源绕过实现一键远程代码执行，Koi Security 审计 2,857 个 ClawHub 技能发现 341 个恶意条目、其中 335 个属于同一活动（现称 ClawHavoc），Antiy CERT 随后统计恶意技能为 1,184 个。Gemini Spark 于 2026 年 5 月 19 日在 I/O 发布，运行于 Gemini 3.5 Flash 与 Antigravity 框架，购物走 Google 的 Agent Payments Protocol；dots 于 2026 年 9 月 29 日在 DevDay 发布，每 dot 运行于 GPT-6 Astra，插件连接 4,000 多个应用。Muse 于 2026 年 9 月 8 日发布，运行于 Muse Spark 模型，Mac 应用于 9 月 19 日推出，其隔离设计为 Muse Secure VM，Sentinel 智能体在同一虚拟机内以系统级隔离把关联网访问；Perplexity Personal Computer 的 Pro 为每月 17 美元、Max 为每月 167 美元（年付价），多智能体模式最多运行 16 个互相核查的智能体。

**保留理由**：提供了已收资料中没有的 OpenClaw 安全事件量化出处：CVE-2026-25253 与 Koi Security 对 2,857 个 ClawHub 技能的审计（341 个恶意条目、335 个属同一活动）；还给出了 Muse Sentinel 隔离设计的描述与 Gemini Spark Agent Payments Protocol 的出处，以及 Hermes Agent 审批 300 秒超时拒绝与 OpenClaw 2.0 由 933 名贡献者构建、于 2026 年 8 月 31 日发布等细节。

---

个人 AI 智能体持续运行、跨会话保留记忆，并在你的应用里行动。你在聊天应用、邮件或语音里和它说话。你关掉窗口后，它仍在工作。

这个品类起步时很小。OpenClaw 在 2025 年 11 月以 Clawdbot 之名诞生，是 Peter Steinberger 的一个周末项目。十二个月后，Google、OpenAI、Meta 与 Perplexity 都推出了各自的版本。

产品分成两个阵营。自托管智能体跑在你的机器或服务器上，用你选的任何模型。托管智能体跑在厂商的云 VM 上，随订阅打包提供。

## 我们如何排名

我们按三个轴给每个智能体打分，这三轴在智能体掌握你的收件箱和凭据之后才真正要紧。

记忆：什么被保留下来、存在哪里，以及你能否读取、编辑或删除。

安全：默认权限、隔离边界、审批关卡，以及公开的事故记录。

成本：订阅价格，或自托管的 token 支出加托管费用。

事实来自厂商文档、发布文章与独立安全研究。价格为截至 2026 年 11 月 21 日的美国标价。排名反映的是对个人用户的整体适合度，而非原始能力。

## 对照表

| 排名 | 智能体 | 开发方 | 运行于 | 记忆 | 默认安全 | 起步成本 | 最适合 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Hermes Agent | Nous Research | 你的机器或服务器；Docker、Modal、Daytona 后端 | MEMORY.md、USER.md、SQLite FTS5 会话搜索、自写技能 | 手动审批，超时即拒绝；硬性拒绝名单 | 免费（MIT）+ 模型 token | 想要一个会学习的智能体的开发者 |
| 2 | OpenClaw | OpenClaw Foundation | 你的机器或服务器；沙箱可选 | 可编辑的 Markdown 工作区文件；2.0 起会话存 SQLite | 除非开启沙箱，否则给予完整主机访问权限 | 免费（MIT）+ token；托管主机约每月 12 至 49 美元 | 聊天渠道覆盖最广 |
| 3 | Gemini Spark | Google | 专用 Google Cloud VM | 通过已连接应用读取 Google 账号上下文 | 花钱或发邮件前会询问 | 每月 19.99 美元 AI Pro（美国） | Google Workspace 用户 |
| 4 | OpenAI dots | OpenAI | OpenAI 云电脑；可选连接你自己的电脑 | 会话、ChatGPT 记忆与该 dot 自己的笔记 | 主动研究为只读；密码对模型隐藏 | 含在符合条件的 ChatGPT Pro 与 Business Premium 套餐内 | ChatGPT 与 Codex 重度用户 |
| 5 | Meta Muse | Meta | Meta 云中的 Muse Secure VM | 学习偏好；可要求忘记 | Sentinel 智能体把关联网；发邮件与购买需审批 | 免费；20 美元与 100 美元档 | 用免费档办日常差事的人 |
| 6 | Perplexity Personal Computer | Perplexity | 你的 Mac 加 Perplexity 云 | 未公开详述 | 设备端授权、2FA、审计记录 | Pro 或 Max 订阅 | 需要访问本地文件的 Mac 用户 |
| 7 | NanoClaw、IronClaw、ZeroClaw | 开源项目 | 容器、WebAssembly 或小型 Rust 二进制 | 因项目而异 | 默认开启隔离 | 免费 + token | 安全优先的自托管者 |

### 1. Hermes Agent（Nous Research）

它是什么：Hermes Agent 是 Nous Research 的开源智能体。

它可以从终端 UI、原生桌面应用、本地网页面板和消息网关运行。据 Parallel 统计，截至 2026 年 10 月支持约 25 个平台，包括 Telegram、Slack、WhatsApp、Signal、Teams 和邮件。原生 iMessage 于 2026 年 6 月加入。

记忆：记忆是选择 Hermes 的主要理由。它维护持久的 MEMORY.md 与 USER.md 文件，并通过周期性提醒来整理。会话历史存放在 SQLite 里，带 FTS5 全文搜索与 LLM 摘要。可插拔的提供方包括 Honcho 用户建模，以及 8 个以上社区后端。

Hermes 还会写自己的技能。它把完成的复杂任务转成可复用的技能，并随时间不断完善。技能遵循 agentskills.io 标准。/learn 命令可以把一个工作流捕获为斜杠命令，而无需手写 SKILL.md。

安全：文档描述了一个 7 层纵深防御模型。各层包括用户允许名单、私信配对，以及对破坏性命令的人工审批。审批模式可以是手动、智能（由辅助 LLM 评估风险）或关闭。

默认是失败即拒绝。未获回应的审批提示在 300 秒后被拒绝。即使在 YOLO 模式下，你自己的拒绝规则也依然生效。

Nous 对局限说得很明确。其文档称拒绝名单并不能把敌对或被攻陷的智能体关进沙箱。项目的 SECURITY.md 把操作系统级隔离列为唯一承重的边界。若要广泛的工具访问，请使用 Docker、Modal、Daytona 或 Vercel Sandbox 这类容器后端。

成本：智能体本身免费。你为任意提供方的模型 token 付费：OpenRouter、OpenAI、Anthropic，或 Ollama、vLLM 这类本地运行时。Nous Portal 可选，有免费、20 美元、100 美元和 200 美元月档。本地模型可把 token 支出降到零；参见一键本地模型配置。

评论：对多数开发者来说，Hermes 是最好的开源选择。它把最深的记忆栈与失败即拒绝的默认设置配在一起。搭建仍是终端优先，而本地后端对被攻陷的智能体不提供任何保护。

### 2. OpenClaw（OpenClaw Foundation）

它是什么：OpenClaw 定义了这个品类。它于 2025 年 11 月以 Clawdbot 起步，2026 年 1 月爆红。

OpenClaw 2.0 以 v2026.8.1 于 2026 年 8 月 31 日发布，由 933 名贡献者构建。我们覆盖到的最新版本是 2026.9.5，带原子更新与插件热重载。

一个中心化的 Gateway 进程负责路由消息、运行 cron 任务并托管 Control UI。截至 v2026.6，OpenClaw 已支持 26 个渠道，包括 WhatsApp、Telegram、iMessage、Teams、Matrix 和 Signal。支持的模型包括 OpenAI、Anthropic、Google、DeepSeek、xAI、Kimi、Ollama 和 OpenRouter。

记忆：OpenClaw 把行为存在人可编辑的 Markdown 文件里。SOUL.md 存人格，TOOLS.md 存工具规则，USER.md 存智能体对你的了解。2.0 版把会话与记录存储移入 SQLite，以获得更好的持久性。

这个设计是透明的。你可以用普通工具打开、比对差异并备份每一个记忆文件。

安全：这是 OpenClaw 的弱点。默认模式给予完整主机访问权限，WIRED 称其风险极高。可选沙箱会在每会话的 Docker 容器里运行会话。它默认无网络出口、根文件系统只读，并丢弃全部能力。

事故记录很长。CVE-2026-25253 可通过 WebSocket 来源绕过实现一键远程代码执行。访问一个恶意页面就足以窃取认证令牌。该问题很快被修补。

技能注册表是更大的问题。Koi Security 审计了 2,857 个 ClawHub 技能，发现 341 个恶意条目。其中 335 个追溯到同一场活动，现被追踪为 ClawHavoc。随着注册表扩张，Antiy CERT 后来统计恶意技能为 1,184 个。

OpenClaw 做出了回应。它现在用 VirusTotal 扫描每个上传的技能，并每日重扫。2.0 版加入了受保护的凭据请求和按团队划分的 Secret Store。即便如此，仍应把 ClawHub 当作不可信代码。

成本：OpenClaw 在 MIT 许可下免费。对托管主机的调查发现套餐从约每月 12 美元到约 49 美元。注意心跳检查。配上昂贵的模型，它会带来可观的 token 支出。

评论：选 OpenClaw 是为了渠道广度和最大的生态。打开沙箱，跳过未经审查的技能，并把网关留在回环地址上。更深入的对比见我们的 OpenClaw 与 Hermes Agent 比较。

### 3. Gemini Spark（Google）

它是什么：Google 于 2026 年 5 月 19 日在 I/O 上发布 Spark。它运行在 Gemini 3.5 Flash 上，配 Google 的 Antigravity 框架。每位用户在 Google Cloud 获得专用 VM，所以任务在你的设备关闭时也能继续。

Spark 在 Gmail、日历、Drive、Docs、Sheets、Slides、YouTube 和 Google Maps 中原生可用。MCP 连接把它扩展到第三方应用。你可以用短信和邮件给它发消息，macOS 应用已于 6 月推出。

记忆：Spark 的记忆就是你的 Google 账号。它通过 Personal Intelligence 从你连接的应用中提取上下文。Google 没有记录像 Hermes 或 OpenClaw 那样独立、可编辑的记忆存储。

安全：你选择 Spark 能看到哪些服务。Google 说它在花钱或发邮件这类高风险行动前会先确认。购买走 Google 的 Agent Payments Protocol，带商家与交易限额以及用户批准。

有两点保留。产品页告诉用户要密切监督，必要时打断。一份泄露的早期引导界面曾警告，Spark 可能不经询问就分享你的信息或进行购买。

有一个结构性的好处。Spark 无法直接访问你本地系统上的文件。这限制了你自身机器上的影响半径。

成本：Spark 最初随每月 99.99 美元的 AI Ultra 套餐推出。自 2026 年 7 月起，它被纳入美国每月 20 美元的 AI Pro 套餐。Ultra 的全球推广不含 EEA、瑞士、英国和尼日利亚。

评论：如果你的生活已经跑在 Google Workspace 上，Spark 是最容易的选择。它也是这里最便宜的托管智能体。你交换出去的是可迁移性：记忆与行动都留在 Google 生态内。

### 4. OpenAI dots（OpenAI）

它是什么：OpenAI 于 2026 年 9 月 29 日的 DevDay 上发布 dots。每个 dot 运行在 GPT-6 Astra 上，拥有自己的云电脑和浏览器。插件把它连接到 4,000 多个应用。

你可以在 ChatGPT、Slack、Microsoft Teams 或一通语音电话里找到同一个 dot。短信是一些美国 Pro 用户的限量 beta。处理重活时，dot 会把任务交给 ChatGPT Work 或 Codex。OpenAI 说驱动 dots 的 Codex 框架是开源的。

记忆：dot 会调用对话、相关的 ChatGPT 记忆以及它自己保存的笔记。这些笔记覆盖你的偏好、决定和进行中的工作。切换渠道不会开启新的 dot，也不会重置其记忆。

安全：两次请求之间，dot 会在已连接的应用里做主动研究。该研究是只读的；后续行动需要相应权限。除非你主动连接，你的电脑保持分离。

对于网站登录，dots 使用已保存的密码而不向模型暴露。你可以随时打开 dot 的电脑并按下「接管」（Take over）。

成本：你的第一个 dot 已包含在内。与它聊天不计入 ChatGPT 限额，但它的 Codex 与 Work 任务计入。关于入门套餐的说法不一。BGR 称 dots 需要 Pro 200 或 Business Premium，而非 100 美元的 Pro 档。购买前请核对 OpenAI 的套餐页。Pro 的推广不含 EEA、瑞士和英国。

评论：dots 适合已经生活在 ChatGPT 和 Codex 里的人。记忆能干净地跨渠道延续，只读研究的默认设置也合理。它是进入这个品类最贵的方式。

### 5. Meta Muse（Meta）

它是什么：Meta 于 2026 年 9 月 8 日发布 Muse。它由 Meta 的 Muse Spark 模型驱动。你可以通过 iOS 与 Android 应用、muse.ai 和 WhatsApp 使用它。Mac 应用于 9 月 19 日跟进推出。

记忆：Muse 记得你在意的事，并主动给出建议。你可以让它忘记已学到的特定内容。

安全：在托管型智能体中，Muse 公布了最详细的隔离设计。它运行在 Muse Secure VM 上，这是一台同时存放智能体与你的数据的专用机器。独立的 Sentinel 智能体坐落在同一台 VM 上，在系统层面隔离。

除非 Sentinel 批准，Muse 无法访问互联网。Sentinel 需要时会向你请求许可。Muse 在发邮件或购买前也会询问，并保留审计记录。

凭据存入安全存储，Muse 可以使用但看不到。结账走 Link by Stripe，由它签发一次性卡。Meta 说它计划推出 Muse Confidential VM，用只有你持有的密钥加密。

成本：Muse 有免费档，另有每月 20 美元和 100 美元的套餐。它先在美国上线，随后扩展到新加坡和澳大利亚。

评论：对于差事、购物和日程安排，Muse 是最好的免费起点。它的 Sentinel 设计是对提示注入的一个真正的架构性回答。在机密 VM 推出之前，你的数据仍存放在 Meta 的云上。

### 6. Perplexity Personal Computer（Perplexity）

它是什么：Personal Computer 把 Perplexity 的云端智能体与你的本地 Mac 合在一起。它需要 macOS 14 Sonoma 或更高版本，Perplexity 建议用 Mac mini 做 24/7 工作。你可以从 iPhone 上启动并批准任务。

该智能体能处理本地文件、原生 Mac 应用和网页。近期更新加入了混合计算，把敏感步骤路由到本地模型。多智能体模式最多运行 16 个互相核查的智能体。

记忆：Perplexity 没有为 Personal Computer 公布详细的记忆模型。

安全：在 Mac 上，隐私闸门和本地模型在隔离沙箱内处理敏感步骤。桌面上的远程任务使用 2FA。Perplexity 还会记录智能体行动的完整审计轨迹。

成本：Personal Computer 需要 Pro 或 Max 订阅。Rework 列出 Pro 为每月 17 美元，Max 为每月 167 美元（按年计费）。云端工作消耗额度。

评论：对于想在本地文件和应用里使用智能体的 Mac 用户，这是最强的选项。它没有聊天应用渠道，所以你从 Perplexity 自己的应用里控制它。

### 7. 加固版 OpenClaw 替代品：NanoClaw、IronClaw、ZeroClaw

OpenClaw 的安全记录催生了一批更小、更严格的衍生分支。NeuralTrust 2026 年 10 月的评测把 Hermes、NanoClaw、ZeroClaw 和 IronClaw 列为主要开源选项。

这些项目用生态规模换取安全。当你处理受监管数据，或运行不是你写的工具时，选其中之一。NVIDIA 的 OpenShell 沙箱工作也值得一看，可用于加固现有的 OpenClaw 配置。

## 也值得关注

Claude（Anthropic）：Rework 列出按文件夹限定范围的访问，以及删除前的审批，含在 Claude Pro 及更高套餐中。

Manus：按额度计费，2026 年经历不同寻常：它曾并入 Meta，随后于 9 月 1 日恢复独立运营。

Lindy：团队版每月 29.99 美元起，含 3,000 额度；定位为工作队友。

Poke：免费、19 美元和 199 美元档，通过信息、WhatsApp 和 Telegram 使用。

Kimi Work：Moonshot AI 的本地桌面智能体，据报道运行着 300 个子智能体的集群。

## 记忆对比

这些智能体分为 3 种记忆设计：

你自己拥有的文件：Hermes 与 OpenClaw 把记忆以 Markdown 存在你的磁盘上。你可以读取、编辑、比对差异并备份。

厂商笔记加账号上下文：dots 与 Muse 保存自己的笔记和学到的偏好。你可以要求它们忘记，但无法直接打开存储。

账号即记忆：Spark 依赖你的 Google 数据，而不是单独的记忆文件。

如果可迁移性重要，就选你自己拥有的文件。Hermes 与 OpenClaw 的记忆在换模型或搬到新硬件后依然存在。迁移机器之前先备份 Hermes 的数据目录。

## 安全对比

关键问题是隔离边界在哪里：

托管型智能体（Spark、dots、Muse）跑在厂商的 VM 上，远离你的笔记本。Muse 额外加了一个把关联网的智能体。

Hermes 在高风险命令前放审批提示，并失败即拒绝。真正的隔离需要容器后端。

OpenClaw 默认给予完整主机访问权限。它的沙箱一旦启用很强，但你必须打开它。

NanoClaw 和 IronClaw 这类分支把隔离设为默认。

无论选哪个，都执行 5 条规则：

1. 在容器、VM 或专用机器里运行自托管智能体。
2. 先只授予读取权限；之后再添加发送与购买权限。
3. 只从你审查过的来源安装技能。
4. 对邮件、支付和删除保持审批关卡开启。
5. 第一个月每周检查一次审计轨迹。

隔离方案可参见我们对最佳智能体沙箱的排名。

## 成本对比

两个阵营的成本逻辑不同：

自托管（Hermes、OpenClaw、各分支）：软件免费。你付模型 token 加托管费；如果跑本地模型，除硬件外不花钱。

托管（Spark、dots、Muse、Perplexity）：一笔固定订阅涵盖算力与模型，受用量限制约束。

常驻智能体即使空闲也在烧 token。心跳检查、排定任务和主动研究都会调用模型。在前沿 API 上，这个后台负载可能超过你的聊天用量。

要控制自托管智能体的支出，就把后台工作路由到便宜或本地模型。我们关于本地 LLM 的开源智能体框架排名覆盖了这种配置。

## 该选哪一个？

你想把数据放在自己磁盘上、用任意模型：Hermes Agent，配容器后端。

你需要 WhatsApp、iMessage 和最多的集成：OpenClaw，开启沙箱。

你生活在 Gmail 和 Google Docs 里：Gemini Spark，用 AI Pro。

你已经在付 ChatGPT Pro：OpenAI dots。

你想要一个办差事和购物的免费档：Meta Muse。

你在 Mac 上处理本地文件：Perplexity Personal Computer。

你运行不可信工具或受监管数据：NanoClaw 或 IronClaw。

## 常见问题

2026 年最好的个人 AI 智能体是什么？对开发者来说，Hermes Agent 提供了记忆与安全默认值的最佳组合。对非技术用户来说，Gemini Spark 和 Meta Muse 最容易上手。

OpenClaw 用起来安全吗？加固之后可以。启用沙箱，把网关留在回环地址上，避开未经审查的 ClawHub 技能。

哪款个人 AI 智能体免费？Hermes Agent、OpenClaw 和各加固分支是免费软件；你为模型 token 付费。Meta Muse 有免费档。

我的电脑关着时个人智能体还能运行吗？托管型可以，因为它们跑在云 VM 上。自托管智能体需要一台常开的机器，比如家用服务器或 Mac mini。

### 来源

Asif Razzaq 是 Marktechpost AI Media Inc. 的首席执行官。作为一位有远见的企业家和工程师，Asif 致力于把人工智能的潜力用于社会公益。他最近的尝试是推出人工智能媒体平台 Marktechpost，该平台以深入报道机器学习和深度学习新闻而著称，内容既有技术可靠性，又便于广大读者理解。该平台月浏览量超过 200 万，显示出它在受众中的受欢迎程度。

最初由 [marktechpost.com 发表 →](https://www.marktechpost.com/2026/11/22/best-personal-ai-agents-2026/)
