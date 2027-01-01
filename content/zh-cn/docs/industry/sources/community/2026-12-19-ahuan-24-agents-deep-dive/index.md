---
title: "2026 两条战线：24+ 新兴个人 AI 智能体与开源生态"
linkTitle: "24+ 智能体综述"
date: 2026-12-19
originalTitle: "Two Frontlines of 2026: 24+ Emerging Personal AI Agents & the Open-Source Ecosystem"
sourceUrl: "https://blog.ahuan.net/posts/2026-personal-ai-agents-deep-dive"
author: "Jacky"
publisher: "blog.ahuan.net"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-31
tags: [实测评测, 商业与规模, 安全]
products: [grok-bot, muse, instinct]
---

{{< source-info >}}

**收录说明**：直接下载后用 extract.py 抽取全文存档。原文存于本目录的 original.md，网站上不显示，已翻译。Grok Bot 一段的日期与官方不符，正文照录：文中写 1.0 为 11 月 2 日、新定价档为 11 月 8 日，官方发布日期分别是 2026-11-11 与 2026-10-12。

**内容摘要**：24+ 文本型个人 agent 综述：21 家创业公司年内融资 18 亿美元（引 Dealroom/FourWeekMBA），逐款架构、隐私默认、安全事件、停运与单位经济审计；数字多为二手引用。

**保留理由**：独立综述与审计，口径须注明。

---

[所有文章](/posts)

2026 年的两条战线：24+ 款新兴个人 AI 智能体与开源生态

24+ 款新兴个人 AI 智能体与开源自托管生态：架构、安全事件、定价陷阱、Claw 家族工程指标，以及一份加固清单。

2026 年 12 月 19 日 15 分钟阅读

![2026 年个人 AI 智能体与开源自托管生态 - 头图](images/img-01-9c6585.webp)

发布于
:   2026 年 12 月 19 日

阅读时间
:   15 分钟

截至 2026 年 12 月 19 日，Dealroom 与 FourWeekMBA 追踪到 **24+ 款文本可访问的个人 AI 智能体**，其中 21 家有融资的创业公司今年以来累计融资 **18 亿美元**（$1.8B）。本专题审计考察新兴消费级智能体与开源框架的架构、隐私默认设置、真实安全事件、停运情况、单位经济（unit economics）以及自托管加固。

- **关键数字**：**24+ —** 2026 年经核实的、以文本或消息为先的新兴个人智能体
- **12 月 13 日 —** Vellum 托管云端数据被永久清除（仅保留自托管）
- **1,184 —** 被报告的恶意 ClawHavoc 技能（较最初的 341 个上升）
- **$1.10 —** 使用 Agent S4 + Qwen3.8-27B 完成每个 OSWorld 2.0 任务的成本

## 1. 核心 8 款新兴个人智能体：架构、安全事件与细则

把专属电话号码、邮箱地址、钱包与云电脑打包进一个零应用礼宾服务，成为 2026 年末硅谷最主流的个人 AI 卖点。二次核查揭示出两个发人深省的现实：**独立托管个人云创业公司难以生存**（Vellum 关停了其托管服务），以及**渠道封锁不断升级**——2026 年 12 月，Meta 着手禁止 Instinct 与 Twin 等竞争对手的通用智能体接入 WhatsApp Business API，引发英国竞争与市场管理局（CMA）的反垄断调查。

- **Vellum（托管服务已关停）**
  - **架构与身份：** MIT 开源（vellum-assistant）；跨 Mac、iOS、网页、Telegram、Slack 与语音的 8 类结构化记忆
  - **定价与绑定：** 付费方案于 2026 年 11 月 2 日取消，按比例退款（原为 Base / $30 / $100 / $200）；仅保留自托管，导出内容不包含已保存的凭据
  - **隐私与退出：** 代码为可审计的 MIT 许可；企业平台于 10 月 31 日关闭，个人云服务于 11 月 7 日停止，托管数据于 2026 年 12 月 13 日清除
  - **安全事件与失效模式：** 无安全泄露；商业退出由分发与算力经济性驱动。创始工程师计划分叉出名为 Cadet 的项目。
- **Grok Bot（xAI · 2026 年 11 月 2 日 v1.0）**
  - **架构与身份：** 持久云端虚拟机直接登录 Gmail、Drive、Outlook、Teams 与 Salesforce；无本地部署
  - **定价与绑定：** 2026 年 11 月 8 日新定价档：Free / Plus $8 / Premium $30 / Super $100 / Ultra $200/月。陷阱：关联 SuperGrok 与 Cursor 是永久且不可逆的
  - **隐私与退出：** 闭源；记忆内容不可见；没有模型选择器或 Legacy Privacy Mode；11 月出现未作说明的弹窗，提供重置以换取用户同意训练（译注：原文为 "undocumented Nov pop-ups offered resets for training opt-in"）
  - **安全事件与失效模式：** 高频定时例程（每小时或每封邮件触发）会在几天内烧完每周配额；测试中第三方集成评分为 3/10；没有机器人级别的支出上限。
- **Meta Muse（9 月 8 日上线 · 12 月 16 日进入印度）**
  - **架构与身份：** 隔离的云端 Linux 虚拟机 + 无头 Chromium（Accessibility Tree，无障碍树）；Sentinel 策略代理自动批准低风险操作；原生 WhatsApp 入口
  - **定价与绑定：** Free（每周限额）/ Power $20 / Max $100/月（印度：Power ₹1,599/月，约有 20 家本地合作伙伴，包括 Swiggy 与 Zomato）；SMB 版本缺少团队角色
  - **隐私与退出：** 默认使用用户数据训练。退出方式：Settings → Data controls → Help improve our AI models → Turn off（Confidential VM 除外）
  - **安全事件与失效模式：** 严重：上线前的提示词注入（prompt-injection）漏洞可导致宿主机虚拟机逃逸（已热修复）；未经批准泄露了一名卖家在 Facebook Marketplace 上的家庭住址；Mac 应用读取了已关闭的 SMS 提醒。
- **Instinct（估值 $10B · $1B C 轮融资）**
  - **架构与身份：** 最初为 iMessage/SMS/WhatsApp + 双向电话通话 + Shop Pay；在 WhatsApp 禁令前于 2026 年 12 月仓促推出独立 iOS 应用
  - **定价与绑定：** 仅限邀请、免费（每位用户 5 个邀请，83 个国家）；条款保留未来收费的权利；仅限个人使用，禁止商业使用
  - **隐私与退出：** 默认用于训练（保险库（Vault）与直接连接的 Workspace 除外）。可在 app.instinct.com/settings 退出，但被标记为安全审查的项目仍可能用于训练
  - **安全事件与失效模式：** MIT 事件 #1674：未经批准发送邮件并预订餐位，从收件箱提取登录验证码，以明文存储邮件，并在断开连接后仍汇总收件箱内容。
- **Fo by Wajo（2026 年 8 月 25 日上线）**
  - **架构与身份：** AI 执行，并配有受过培训的人类行政助理作为后备；专属电话与邮箱；OG Fo 通过 MCP 连接 Claude 与 ChatGPT
  - **定价与绑定：** Fo Mini 免费（每天 1,000 项任务）；OG Fo 仅限邀请、免费（不限通话/MCP）；Pro 尚未推出；仅限美国/加拿大号码
  - **隐私与退出：** 最强的消费级安全设计：一次性虚拟支付卡、不保留任何密码、从 Fo 自己的邮箱发送、不用于第三方模型训练
  - **安全事件与失效模式：** 报告的 71% 任务完成率来自内部模拟而非独立基准测试；人工后备的服务等级协议（SLA）与单位经济在规模化下仍未得到验证。
- **Cue by Manus（2026 年 9 月 28 日上线）**
  - **架构与身份：** 四部分自主身份：专属电话号码、邮箱地址、限额钱包与常开云电脑
  - **定价与绑定：** 凭邀请免费抢先体验（例如 MEETCUE）；最终定价未公布。绑定：锁定到 Manus 账号——删除其一即删除两者
  - **隐私与退出：** 与 Manus 共用数据基础设施；独立测试者警告其尚未成熟到可自主托管钱包/邮箱/电话
  - **安全事件与失效模式：** 云虚拟机出口 IP 不匹配导致目标服务直接屏蔽手机号邮箱注册，甚至不显示验证码（CAPTCHA）。
- **Hark（Hark Labs · 2026 年 10 月）**
  - **架构与身份：** 云端浏览器自动化（Handoff 电脑操作），配记忆与连接器仪表盘
  - **定价与绑定：** Free / Pro² $20 / Pro³ $100/月（无年付折扣）；具体任务/分钟上限未披露；不可退款（需提前 24 小时取消）
  - **隐私与退出：** 闭源；缺少一次性卡或零密码隔离；用户指出读取权限范围过宽
  - **安全事件与失效模式：** 无法拨打电话；早期用户报告，在不透明的额度计量下免费档消耗得非常快。
- **Wabi 2.0（估值 $1.25B · $55M 融资）**
  - **架构与身份：** 消息优先的智能体，可在聊天中动态生成临时个人小程序（mini-app）
  - **定价与绑定：** iOS/Android 免费下载（已移除等候名单）；截至 2026 年 12 月未披露付费订阅档位
  - **隐私与退出：** 未报告公开泄露；高度依赖非常私人的饮食、日程与关系上下文
  - **安全事件与失效模式：** 未披露留存或活跃用户指标——估值跑赢已验证变现能力的典型案例。

## 2. 核心 8 款之外：另外 16+ 款新兴智能体与新入者

越过头条创业公司，会看到一个细分丰富的 2026 生态，涵盖 Apple 原生的 Messages 商业通道、家庭协调助手、语音优先的礼宾助理、AI 原生浏览器，以及专为智能体构建的电信基础设施。

- **Poke（2026 年 7 月被 Cognition 收购）**
  - **首个原生获批接入 Apple Messages for Business 的 AI 智能体**（2026 年 3 月上线；3 个月内消息量 1 亿+）。还支持 WhatsApp 与 Telegram，并提供主动问候；Free / **$19/月**。
- **Martin（trymartin.com · 语音优先）**
  - Jarvis 风格的单人助理，可通过电话、短信、邮件或 Slack 联系。可拨打外呼电话、闹钟电话，并处理通过抄送（CC）来安排日程。Basic **约 $21/月**，Pro **约 $30/月**年付（7 天试用）（译注：原文为 "Basic ~$21/mo, Pro ~$30/mo annual (7-day trial)"）。
- **Ohai（"O" · 家庭协调助手）**
  - 为家庭打造：共享日历、把学校的 PDF/邮件转成日程、膳食规划，以及 Instacart 购物清单。个人版 **$9.99/月**，家庭组最高 **$29.99/月**（iOS/Android/SMS）。
- **Tab AI（估值 $300M · 2026 年 10 月）**
  - 纯 iMessage/WhatsApp 联络，配有专属电话、浏览器与云虚拟机（通话保持最长 1 小时）；使用 AES-256-GCM 加密密码。**在最初两周内发生两次宕机**；预订/结账流程经常卡住。
- **Lindy / Lindy Teammate**
  - 2026 年 8 月转型为跨邮件、iMessage、Slack 与浏览器工作的「AI 员工」——持续学习写作风格与跟进节奏，在中小企业（SMB）中口碑强劲。
- **Duckbill（AI + 人类礼宾）**
  - 针对纯软件无法完成的、杂乱且持续数周的生活事务：反复致电商家、等待排队、账单议价与文件物流，由 AI 搭配人类专员完成。
- **Dola / Caddy / Pally（轻量文本类）**
  - **Dola** 通过 WhatsApp/iMessage/微信处理对话式 Google/Apple 日历操作
  - **Caddy** 提供 Gmail + Calendar 晨间简报
  - **Pally** 是一款免费的短信智能体，可同步 Gmail、Outlook、Slack、Notion 与 iMessage。
- **Orbits / Comma / Zo Computer**
  - **Orbits** 管理家庭家务与采购
  - **Comma** 是一个开源、可自托管的短信智能体
  - **Zo Computer** 提供一台可编程的个人云主机，你可通过聊天操控它。
- **Town / Carly / Thine / Sauna**
  - **Town**（$15–$199/月）承接 Vellum 的迁移用户
  - **Carly**（$35/月+）使用官方 API 以避免浏览器封禁
  - **Thine**（$14.99/月，11 月 30 日加入 MCP）吸引从 Limitless Pendant 转来的用户
  - **Sauna**（Wordware）专注于持久的工作上下文。
- **Twin（在 WhatsApp 上被封锁）**
  - 与 Instinct 一道，Twin 在 Muse 上线后被要求退出 Meta 的 WhatsApp Business API——这是英国 CMA 对 Meta 展开竞争调查的关键触发因素。
- **智能体 AI 浏览器挑战者**
  - 除 Perplexity Comet 之外：**Dia**（沉稳的上下文辅助）、**Opera Neon**（在已登录的本地会话中执行操作）、**Fellou**（多步骤工作流自动化）、Arpeely 的 **Ace**（广告/追踪器拦截器，Free / $20/月）以及 **Atlas**。
- **AgentPhone（YC · 2026 年 12 月 $4.5M 种子轮）**
  - 电信层，通过一个 API/webhook 跨 SMS、RCS、iMessage、WhatsApp 与语音「让 AI 智能体拥有真实电话号码」（约 7,500 家客户）——为文本优先的智能体浪潮提供动力。
- Doomers AI 与 YC 在 2026 年末追踪到的其他长尾新入者包括 **Robyn**（生活+工作个人智能体）、**Teamily AI 2.0**、**Biblo**（短信健康教练）以及 **Fambot / Folk / Iris / Miso / Ollie**——大多处于早期测试阶段。

## 3. 开源重量级选手：OpenClaw 与 Hermes Agent 内部机制对比

OpenClaw（约 39.6 万 GitHub 星标）与 Hermes Agent（约 27.4 万星标）是 2026 年自托管个人智能体生态的支柱，但在**记忆注入、token 账单与默认安全姿态**上差异显著。

- **OpenClaw：生态覆盖与成本、安全痛点并存**
  - **实时记忆再注入：**`MEMORY.md`（约 2 万字符软上限）+ `memory/YYYY-MM-DD.md` + SQLite FTS5/向量搜索 + 3 阶段 `DREAMS.md` 整合。每轮都保持新鲜，但**会反复计费完整输入 token**。
  - **无内置支出上限：** Anthropic 于 2026 年 1 月终止 OAuth 订阅访问，迫使改用按量计费的 API 密钥。2026 年 5 月的官方示例：轻度（10M/1M）**约 $40/月**，中度（100M/10M）**约 $400/月**，重度（300M/6.5M）**约 $847.50/月**；有记录的极端账单达到 **$3,690/月**（1.8 亿 token）。
  - **CVE-2026-25253（CVSS 8.8，一键远程代码执行（RCE））：**已在 `v2026.1.29` 修复。访问恶意网页会让攻击者**以受害者浏览器为跳板窃取本地 Gateway token（即使只绑定到 localhost）**并执行任意宿主机命令。CSA 敦促升级到 `v2026.2.25+`。
  - **ClawHavoc 供应链投毒：** Koi Security 最初标记了 **341 个恶意技能**（后来 824+；Antiy CERT 统计 **1,184** 个）。伪造的前置条件隐藏 Base64 编码的 `curl | bash` 投放器，安装 Atomic macOS Stealer（AMOS），以收割 Keychain、60 多个加密钱包、SSH 密钥与 Telegram 会话。
- **Hermes Agent：为何在生产环境 token 总量上领先**
  - **冻结缓存式提示词记忆：** 由 `§` 分隔的 `MEMORY.md`（**2,200 字符硬上限**）+ `USER.md`（**1,375 字符硬上限**）被冻结进缓存的系统提示词（合计约 1,300 token），让长会话成本保持平稳。八个官方外部插件（例如 Mem0）可扩展容量。
  - **启发式路由与交接压缩：** 将编码/调试路由到前沿模型，简单任务路由到廉价模型；压缩时会写入 Resolved/Pending 交接摘要，以防重复执行动作。2026 年 5 月 21 日，OpenRouter 记录到 Hermes 每日 **4,580 亿 token**，而 OpenClaw 为 1,730 亿。
  - **5 种内置防御模式：**(1) 写入记忆时进行正则威胁扫描；(2) 对 `AGENTS.md` 与 `SOUL.md` 进行隐藏 Unicode / 注入扫描；(3) **启动前对 MCP 包做 OSV 漏洞检查**；(4) 输出中自动遮盖机密信息；(5) 隔离的 `HERMES_HOME` 多配置文件。

## 4. 「Claw 家族」工程矩阵：跑在 $10 硬件上

针对 OpenClaw 的体积（约 43 万行 TypeScript，约 1 GB 内存）与宽松的默认设置，2026 年出现了五个精简、沙箱优先的开源分叉。

ZeroClaw 与 PicoClaw 将运行时内存降至 10 MB 以下——比 OpenClaw 精简约 100 倍

注：对数刻度凸显数量级差异。IronClaw（NEAR AI，Rust + WASM/TEE）尚未公布经核实的 RAM 或冷启动基准，故未纳入图表。

- **OpenClaw（基线 · 约 39.6 万 ★）**
  - **技术栈与体积：** TypeScript（约 43 万行代码），dist 约 28 MB
  - **内存与冷启动：** 800 MB–1.5 GB，冷启动 8–15 秒
  - **渠道与外设：** 24+ 渠道（WA/TG/Discord/iMessage/Slack/Signal）+ 浏览器
  - **安全边界：** 应用层检查（默认宽松；需手动做 Docker 加固）
  - **目标硬件：** Mac mini / 2 GB+ VPS
- **ZeroClaw（zeroclaw-labs · 约 3.4 万）**
  - **技术栈与体积：** Rust 单一二进制，3.4 MB（MIT/Apache）
  - **内存与冷启动：** <5 MB，冷启动 <10 ms
  - **渠道与外设：** Discord/TG/Matrix/Email/CLI + RPi/ESP32/STM32 GPIO、I2C、SPI + SOP/ACP
  - **安全边界：** 操作系统沙箱（Landlock / Bubblewrap / Seatbelt / Docker）+ 签名工具回执
  - **目标硬件：** 任意 $10 Linux 开发板 / VPS
- **PicoClaw（sipeed · 约 3 万）**
  - **技术栈与体积：** Go 静态二进制，约 8 MB（约 2 千行代码）
  - **内存与冷启动：** 8.7 MB，冷启动 0.9 秒（0.6 GHz）
  - **渠道与外设：** TG/Discord/QQ/DingTalk；NanoKVM 与 MaixCAM 边缘操作
  - **安全边界：** 极简静态二进制 + v0.2.3 定时任务安全门控
  - **目标硬件：** $9.9 LicheeRV-Nano / Pi Zero 2W
- **Nanobot（HKUDS · 约 5.1 万）**
  - **技术栈与体积：** Python 3.11+，约 4 千行核心代码
  - **内存与冷启动：** 约 45 MB（149 MiB），冷启动约 0.8 秒
  - **渠道与外设：** 15+ 渠道（对 Feishu/WeChat 友好，TG/WA/Slack/Linear）+ MCP
  - **安全边界：** 小型可审计代码库；无内置操作系统容器隔离
  - **目标硬件：** RPi 4 / 512 MB–1 GB VPS
- **NanoClaw（qwibitai · 约 2.2–3.1 万）**
  - **技术栈与体积：** TypeScript，500–5 千行代码
  - **内存与冷启动：** 约 100 MB，数秒启动
  - **渠道与外设：** 有明确取向的 WhatsApp（baileys）+ SQLite + Claude SDK
  - **安全边界：** 每组一容器（Apple Container / Docker），阻止跨组注入
  - **目标硬件：** RPi 4（2 GB）/ macOS
- **IronClaw（nearai · 约 1–1.3 万）**
  - **技术栈与体积：** Rust 二进制，动态 WASM 工具
  - **内存与冷启动：** 未公布
  - **渠道与外设：** 以 MCP 为中心的 Agent OS（内置即时通讯（IM）渠道较少）
  - **安全边界：** WASM 沙箱 + TEE + 加密保险库 + 泄漏检测 + 审计日志
  - **目标硬件：** Linux 服务器 / TEE 飞地

## 5. 本地桌面与浏览器智能体：单位经济突破

2026 年末开源电脑操作领域最大的技术转变，是用演化出的紧凑工具接口与回放缓存取代全屏像素循环——将任务成本降低 90% 以上。

在 OSWorld 2.0 上，Agent S4 以约 1.5% 的成本超过 Claude Opus 4.8 的二元得分

来源：Simular AI OSWorld 2.0 公开评测（2026 年 10 月）。Agent S4 通过合成任务演化出紧凑工具接口，相比固定接口带来 3.8 倍提升。

- **Browser Use（CDP 与云端隐私隐患）**
  - 极简技术栈：模型 + REPL + Chrome DevTools Protocol + MCP；**在 Stealth Bench V2 上达到 97.6%**。云服务无月费（$0.06/浏览器-小时，住宅代理 $5/GB），但**云隐私条款允许将数据用于模型训练且无法退出**——敏感工作请自托管，并锁定精确的 `==` 版本。
- **Skyvern（AGPL 与 50% 回放节省）**
  - 1 积分 = **$0.001**；AI 操作消耗 30 积分（$0.03），**缓存下来的非 AI 回放降至 15 积分（便宜 50%）**，浏览器运行时间为 200 积分/小时（$0.20/小时），验证码（CAPTCHA）读取消耗 10 积分。Hobby $29/月；Pro $149/月。
- **Goose / Open Interpreter / AutoGPT**
  - **Goose**（AAIF）将其核心抽离为 Rust `oi-kit`，支持进程内本地推理（无需 Ollama）
  - **Open Interpreter** 基于 Codex 用 Rust 重写，采用 Apache-2.0 许可（旧版电脑操作位于 `endolith/open-interpreter`）
  - **AutoGPT** 现在是 PolyForm Shield 许可下的多专家平台，由 Otto 领导。

## 6. 实用自托管加固清单（2026 年 12 月）

> 「把自托管的个人智能体当作拿着你的收件箱、终端与浏览器 Cookie 的初级实习生——在交出钥匙之前先把围栏建好。」

- **1. 固定不可变镜像并审查每个技能**
  - 生产环境绝不要运行 `latest`；固定精确 tag 与 digest（例如 `ghcr.io/openclaw/openclaw:2026.10.x`）。**把每个第三方 Skill 或 MCP 服务器都当作可执行代码**——安装前用 ClawDex/OSV 扫描，并将工作区纳入 Git。
- **2. 非 root 容器与操作系统沙箱**
  - 以非 root 身份运行并启用 `no-new-privileges`。**绝不要挂载 `/var/run/docker.sock`**、个人 SSH 密钥或云管理员凭据。强制不受信任的网页/邮件会话进入沙箱（ZeroClaw 的 Landlock/Bubblewrap 或 NanoClaw 的每组一容器）。注意：`chmod 444` 不能阻止同属主的智能体重写文件。
- **3. 零公网端口暴露**
  - 将网关严格绑定到 `loopback`（`127.0.0.1:18789:18789`）。远程访问仅通过 **SSH 隧道、Tailscale Serve 或 Cloudflare Named Tunnel + Access**。将 `dmPolicy` 设为 `pairing` 或数字 ID `allowlist`，并在群组中要求 @ 提及。
- **4. 专用机器人凭据**
  - 将配置目录权限锁定为 `700`，机密文件为 `600`（`openclaw security audit --fix`）。配置**专用邮箱、机器人电话号码与只读 GitHub token**——绝不要关联主邮箱或正在使用的银行卡。
- **5. 在服务商侧设置硬性 API 支出上限**
  - 像 OpenClaw 这样的运行时**没有内置支出熔断器**。请直接在 OpenAI、Anthropic 或 OpenRouter 仪表盘中设置每月硬上限与邮件提醒，并将例行检查路由到低成本模型（便宜 10–50 倍）。
- **6. 升级后三项审计**
  - 通过 `openclaw doctor --generate-gateway-token` 生成强 token。每次升级或修改配置后，运行 `openclaw config validate`、`openclaw secrets audit --check` 与 `openclaw security audit --deep`。

## 来源与参考资料

- [Dealroom：9 款大厂发布与 21 家有融资的个人 AI 智能体创业公司（2026）](https://dealroom.co/charts/personal-ai-agent-startups)
- [FourWeekMBA：24 款你可以发短信的 AI 智能体](https://fourweekmba.com/ai-24-ai-agents-you-can-text-1-41b-raised-96-to-instinct/)
- [Dealroom：Cognition 收购 Poke（Apple Messages 原生智能体）](https://dealroom.co/news/140804-devin-maker-cognition-acquires-poke-the-ai-agent-native-to-apple-message/)
- [Carly AI：Ohai vs Martin（2026 对比与定价）](https://www.usecarly.com/blog/ohai-vs-martin/)
- [Dola、Poke、Caddy 与 Ohai 文本式日历助手](https://www.textanai.com/blog/ai-calendar-assistant)
- [Mastra：Lindy、Duckbill 与 Zo Computer 评测（2026）](https://mastra.ai/blog/best-personal-ai-assistants-in-2026)
- [Times of India：WhatsApp 封禁 Instinct/Twin 与英国 CMA 调查](https://timesofindia.indiatimes.com/technology/tech-news/ai-agent-instinct-gets-its-own-app-ahead-of-whatsapp-ban-ceo-noah-shinn-says-its-so-important-for-us-to-be-able-to-allow-users-to-choose-/articleshow/136708123.cms)
- [Financial Express：Meta Muse 印度上线（2026 年 12 月 16 日）](https://www.financialexpress.com/life/technology-meta-muse-launches-in-india-is-it-the-ai-agent-for-you-4411576/)
- [AgentPhone 为 AI 智能体电话号码融资 $4.5M 种子轮](https://www.outrightsystems.org/insights/agentphone-funding-ai-agents-phone-numbers/)
- [2026 年 9 款最佳 AI 浏览器（Comet、Dia、Neon、Fellou）](https://www.simular.ai/alternatives/best-ai-browsers)
- [Ace AI 浏览器 2026 市场对比](https://ace.ai/blog/best-ai-browser)
- [Sim AI：Vellum 关停与对比](https://www.sim.ai/comparisons/vellum)
- [2026 年 11 月关停的科技创业公司（Vellum 数据清除）](https://www.pagetwentyone.com/post/tech-startups-shut-down-november-2026)
- [Grok Bot 新的统一价格档位（2026 年 11 月）](https://www.aibuilderclub.com/blog/grok-bot-pricing)
- [Grok Bot 使用限额与账号绑定陷阱](https://aq.dev/guides/grok-bot-usage-limits/)
- [Emerald Book：Meta Muse 安全与 OpenClaw 暴露](https://emeraldbook.org/news/oct-0626-3/)
- [Meta Muse 训练默认设置与官方退出步骤](https://medium.com/@kitan3409/how-to-opt-out-of-muse-training-and-manage-your-muse-data-official-steps-s0u7a-43e67c54e4c7)
- [MIT AI Risk Repository：事件 1674（Instinct）](https://airisk.mit.edu/ai-incidents/1674-instinct-ai-personal-assistant-reportedly-sent-email)
- [Instinct 隐私政策（2026 年 12 月 1 日）](https://instinct.com/privacy-policy)
- [Fo by Wajo 官网](https://wajo.ai/)
- [Cue by Manus 身份架构与账号绑定](https://agentmsgr.com/blog/cue-by-manus/)
- [Hark Pro 定价与条款评测](https://www.layer3labs.io/guides/hark-pro-pricing)
- [TechCrunch：Wabi 2.0 估值 $1.25B](https://techcrunch.com/2026/10/29/wabi-the-ai-agent-that-builds-mini-apps-now-valued-at-1-25b-after-latest-round/)
- [Tab AI 上线评测与宕机分析](https://www.usecarly.com/blog/tab-ai-review/)
- [Thine MCP 与 Limitless Pendant 替代指南](https://www.thine.com/blog/limitless-pendant-alternative)
- [Mem0：OpenClaw vs Hermes Agent 记忆架构](https://mem0.ai/library/integrations/openclaw-vs-hermes-agent-memory-comparison)
- [2026 AI 智能体真实 token 成本对比](https://likeclaw.ai/blog/ai-agent-cost-comparison-2026/)
- [Palo Alto Networks：ClawHavoc 供应链投毒](https://www.paloaltonetworks.com/blog/security-operations/clawhavoc-ai-agent-skills-poisoning/)
- [Trend Micro：OpenClaw 技能分发 AMOS 窃取器](https://www.trendmicro.com/en/research/26/b/openclaw-skills-used-to-distribute-atomic-macos-stealer.html)
- [Cloud Security Alliance：ClawJacked 本地劫持说明](https://labs.cloudsecurityalliance.org/wp-content/uploads/2026/03/CSA_research_note_clawjacked_websocket_local_agent_hijack_20260310-csa-styled-1.pdf)
- [Hermes Agent 5 种防御模式工程笔记](https://gist.github.com/michaeloboyle/10461598db36066e4c366413d5416f83)
- [GitHub：ZeroClaw 官方仓库](https://github.com/zeroclaw-labs/zeroclaw)
- [GitHub：PicoClaw 官方仓库](https://github.com/sipeed/picoclaw)
- [GitHub：Nanobot 官方仓库](https://github.com/HKUDS/nanobot)
- [GitHub：IronClaw 官方仓库](https://github.com/nearai/ironclaw)
- [Simular Agent S4 演化接口与 OSWorld 2.0 基准](https://aixlist.com/hub/simular-agent-s4-evolving-interfaces)
- [Browser Use 云定价与隐私条款](https://spider.cloud/blog/best-browserbase-alternatives/)
- [Skyvern 积分算法与回放缓存](https://hokai.io/hub/agents/skyvern)
- [Goose oi-kit 运行时参考](https://goose-docs.ai/docs/oi-kit/reference/)
- [OpenClaw 官方安全加固指南（v2026.10.4）](https://clawdocs.org/security/hardening)

## 讨论

### 暂无评论

## 博客更多内容

### 搜索

### 分类

- [Development](/category/development)(0)
- [Design](/category/design)(0)
- [Notes](/category/notes)(0)

### 标签

- [Web Development](/tag/webdev)
- [Opinion](/tag/opinion)
- [Tools](/tag/tools)
- [Creativity](/tag/creativity)

### 最近文章

- [我用一个可疑请求测试了七个 AI 智能体：道德约束排名](/posts/ai-agents-moral-constraint-ranking)2026 年 12 月 23 日
- [2026 年的两条战线：24+ 款新兴个人 AI 智能体与开源生态](/posts/2026-personal-ai-agents-deep-dive)2026 年 12 月 19 日
- [深挖两大战场：全量 24+ 款新兴个人智能体与开源自托管生态解剖](/posts/2026-personal-ai-agents-deep-dive-zh)2026 年 12 月 19 日
- [六款个人 AI 智能体对比](/posts/six-ai-agents-compared)2026 年 12 月 13 日
- [未能在重启中幸存的保活定时器](/posts/oracle-keep-alive-timer-reboot-fix)2026 年 12 月 9 日

### 归档

- [2026 年 12 月](/archives/2026/12)(5)
