---
title: "模型"
linkTitle: "模型"
weight: 70
analyzedAt: 2026-12-05
products: [muse, dots, claude-duet, grok-bot, manus-cue, lingguang, today, gemini-spark, instinct, workbuddy, microsoft-autopilot, poke]
description: >
  模型公司和平台公司的 Personal Agent 都跑自家模型、不让用户选；用第三方模型的产品要么固定一个（Microsoft Autopilot），要么按任务路由（Grok Bot、Today、Poke），只有 WorkBuddy 和 Gemini Spark 让用户自选。模型更多被当作订阅分层和成本控制的手段；第三方基准显示模型之间差距很大，但从业者普遍认为产品的瓶颈已不在模型。
---

## 概要

- **模型来源跟着厂商身份走。** 有自家模型的厂商都只用自家模型：Muse（Meta 的 Muse Spark / Wonder）、Dots（GPT-6 系列）、Claude Duet（Claude Opus 5.5）、Gemini Spark（Gemini 4 系列）、灵光（百灵）。没有自家模型的产品用第三方：Microsoft Autopilot 固定用 OpenAI 的 GPT-6.1 Sol，Today、Poke 按任务编排，WorkBuddy 并列十几家模型。Grok Bot 是个例外，xAI 有自家模型，但官方写明会把任务交给第三方模型。Instinct、Manus Cue 没有披露模型。
- **用户基本选不了模型。** 12 个产品中只有 WorkBuddy（三档模式、自定义 API、本地 Ollama）和 Gemini Spark（付费档可切换模型与思考级别）让用户自选；Grok Bot、Muse、Dots、Claude Duet、Microsoft Autopilot 都明确没有模型选择器。不让选的理由各家都没有说明；Secmunch、Latent Space 的作者把「没有模型选择器」列为缺点。
- **模型是订阅分层的手段。** Gemini Spark 按档位放开 Hydrogen、Neon、Carbon；Muse 付费档据多方说法改用 Wonder；Dots 的 Plus 版主要由 GPT-6.2 Sol 驱动，与 Pro 是否同一模型成了问题；Poke 的 Ultra 每个动作都用前沿模型。按量计费的产品（WorkBuddy、Microsoft Autopilot）则把模型写进计费倍率。
- **为 Personal Agent 专门训练模型的只有少数几家。** Muse 按 100 多行的行为表训练和放行，灵光与百灵团队「强耦合」，Today 在做自己的交互模型；千问（未跟踪）称拆出 8000 多项原子能力要求做后训练。Dots 的适配体现在运行框架和审查策略上，系统卡写它「建立在现有模型和智能体能力之上」。
- **第三方基准里模型差距很大，产品横评却测不出模型的作用。** ShellBench 12 月版（19 个模型）中，同一框架内最好和最差模型的中位差距 47.9 个百分点，换框架只有 8.3 个百分点，但只看前五名模型时，模型间差距（7.9）反而小于框架间差距（9.6）；MiuLifeBench 的顶级模型「几乎能稳定解出每一道任务」，最好的中国模型只有约一半。可是产品层面的横评都没有控制底层模型，差异主要来自订票通路、工具和任务设计。
- **「瓶颈不在模型」是从业者的多数意见，但模型与框架绑定很深。** 灵光、千问、腾讯科技对谈的嘉宾都认为限制在环境、生态与平台规则；千问同时说，换掉底层模型而框架不变，整体能力会大幅变化。ShellBench 中 Muse Wonder Full 换框架相差 17.9 个百分点，也说明模型与框架难以拆开评价。
- **降本靠路由和小模型，自有模型厂商被认为有成本优势。** 行业资料一致把让便宜模型做后台检查、只在难题上唤醒前沿模型当作控制成本的主要办法；中金认为自有模型厂商不必承担 API 溢价、可把高频能力训练进专用模型。Instinct 以自建推理调度支撑免费，WorkBuddy 用自家混元 Hy4 flash 限免拉用量。

## 各家做法对照

截至各产品页 `sourcesUntil` 的资料（12-02 至 12-05）。

| 产品 | 底层模型 | 谁来选模型 | 档位与计费差异 | 详见 |
| --- | --- | --- | --- | --- |
| Muse | Meta 自研：发布时 Muse Spark 1.3，11-06 起推送「用 Wonder 训练的特化模型」 | 服务端路由，用户不能选 | 付费档是否由 Wonder 运行，官方与第三方说法不一 | [Muse：模型]({{< relref "/docs/muse/analysis/models" >}}) |
| Dots | OpenAI：GPT-6 Astra，11 月加入 GPT-6.1 Terra；Plus 版主要由 GPT-6.2 Sol 驱动 | 官方称可按工作部分调用不同模型，规则未公开；无选择器 | Plus 与 Pro 是否同一模型未说明 | [Dots：模型]({{< relref "/docs/dots/analysis/models" >}}) |
| Claude Duet | Claude Opus 5.5，官方称围绕它设计 | 固定，模型和投入程度都不能选 | 用量计入 Claude 套餐；推广额度不覆盖 Fable 与 fast mode | [Claude Duet 总览]({{< relref "/docs/claude-duet/analysis" >}}) |
| Grok Bot | 每个任务挑「最有可能带来最佳结果」的模型，可能是 xAI 或子处理方名单上的第三方；第三方说法有 Grok 4.7、Opus 5.5 | 系统，用户不能查看、指定、屏蔽 | 用量不按模型拆分；团队的模型允许列表不生效 | [Grok Bot：模型]({{< relref "/docs/grok-bot/analysis/models" >}}) |
| Microsoft Autopilot | OpenAI 的 GPT-6.1 Sol；管理员关闭 OpenAI 时改用 Azure OpenAI 托管的 GPT-5.6 Sol | 固定，无模型选择器 | 模型用量计入 Copilot Credits | [Microsoft Autopilot：模型]({{< relref "/docs/microsoft-autopilot/analysis/models" >}}) |
| Gemini Spark | Gemini 4：Hydrogen、Neon、Carbon | 付费档用户手动切换模型与思考级别（默认低） | 免费与 Plus 只有 Hydrogen，Pro 加 Neon，Ultra 加 Carbon；高档消耗更多用量 | [Gemini Spark：模型]({{< relref "/docs/gemini-spark/analysis/models" >}}) |
| WorkBuddy | 内置混元、GLM、MiniMax、Kimi、DeepSeek 等 14 个模型；国际版有 Gemini 4 Carbon | 用户自选三档模式，可接自定义 API 与本地 Ollama；体验版 Auto 调度 | 档位越高单轮积分越多；新模型常配折扣或限免 | [WorkBuddy：模型]({{< relref "/docs/workbuddy/analysis/models" >}}) |
| Today | 「前沿模型」加编排，未点名；实测截图中调用 Claude Opus 5；自研交互模型在早期实验 | 系统编排 | 资料未说明 | [Today：模型]({{< relref "/docs/today/analysis/models" >}}) |
| Poke | 按任务选大厂或开源模型，具体名称未披露；明年部分任务改用 Cognition 的 SWE-1.7 | 系统 | Pro 复杂任务用前沿模型，Ultra 有积分时每个动作都用 | [Poke 总览]({{< relref "/docs/poke/analysis" >}}) |
| 灵光 | 蚂蚁百灵模型体系（Ling、Ring、Ming），具体型号未说明 | 用户不能选 | 资料未说明 | [灵光：模型]({{< relref "/docs/lingguang/analysis/models" >}}) |
| Instinct | 未披露；创始人称自研混合推理与分发管线接近 Opus 5 级别 | 未说明 | 免费，降本靠调度 | [Instinct：模型]({{< relref "/docs/instinct/analysis/models" >}}) |
| Manus Cue | 未公开，输入发给第三方 AI 提供商 | 用户不能选 | 资料未说明 | [Manus Cue 总览]({{< relref "/docs/manus-cue/analysis" >}}) |

## 自家模型与第三方模型

### 有模型的厂商只用自家模型

模型公司和平台公司把 Personal Agent 当作自家模型的出口。Muse 只跑 Meta Superintelligence Labs 训练的模型，沙箱镜像里出现的其他厂商模型名没有证据显示被使用（[Muse：模型]({{< relref "/docs/muse/analysis/models" >}})）；Dots 从发布时的 GPT-6 Astra 扩展到「模型家族」；Claude Duet 官方称由 Opus 5.5 驱动、围绕它设计（[Claude Duet 总览]({{< relref "/docs/claude-duet/analysis" >}})）；Gemini Spark 的模型随 Gemini 版本更替了四次（[Gemini Spark：模型]({{< relref "/docs/gemini-spark/analysis/models" >}})）；灵光以蚂蚁百灵为底座（[灵光：模型]({{< relref "/docs/lingguang/analysis/models" >}})）。

行业资料把这种绑定看成交换：程序员鱼皮认为，大厂把 Personal Agent 做成「精装房」，代价是数据和记忆放在厂商的云上，「模型也由厂商说了算」（[程序员鱼皮：大厂为何卷]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})）；湾区OPC指南提醒，绑定自家模型的产品在别家模型大跃进时换不了（[湾区OPC指南：怎么选]({{< relref "/docs/industry/sources/community/2026-10-23-wanqu-opc-how-to-choose" >}})）。腾讯科技对谈中，李彪认为模型公司推出 Agent 有「让更多用户使用模型和Token」的直接商业逻辑（[腾讯科技：PA 这次能成吗]({{< relref "/docs/industry/sources/media/2026-10-26-tencent-tech-can-it-work" >}})）。

### 没有模型的厂商：固定一个，或按任务路由

- **固定单一模型。** Microsoft Autopilot 在 Copilot 整体多模型路由（OpenAI、Anthropic，另有 xAI）的背景下固定用 GPT-6.1 Sol，给管理员留了一个改用 Azure OpenAI 托管 GPT-5.6 Sol 的退路（[Microsoft Autopilot：模型]({{< relref "/docs/microsoft-autopilot/analysis/models" >}})）。早期 Scout 预览曾继承 GitHub Copilot 的模型目录、可逐条切换，11 月的 Autopilot 文档不再提模型选择。
- **按任务路由。** Grok Bot 官方文档写明「不绑定单一模型」，第一方和第三方都可能被选中（[Grok Bot：模型]({{< relref "/docs/grok-bot/analysis/models" >}})）；Today 称「把前沿智能与每项任务最合适的模型匹配」（[Today：模型]({{< relref "/docs/today/analysis/models" >}})）；Poke 创始人把多模型当作主要优势，称「Meta AI 永远只能使用 Meta 的模型」（[Poke 总览]({{< relref "/docs/poke/analysis" >}})）。
- **并列给用户选。** WorkBuddy 把国内主要模型都放进选择器，新模型上线当天接入（[WorkBuddy：模型]({{< relref "/docs/workbuddy/analysis/models" >}})）。

Grok Bot 的情况说明，有自家模型并不等于只用自家模型。第三方资料对它用哪个模型说法不一：Pat Simmons 写 Grok 4.7（[Pat Simmons：三方对照]({{< relref "/docs/industry/sources/community/2026-10-06-pat-simmons-grok-muse-dots" >}})），程序员鱼皮转述团队成员说是 Claude Opus 5.5，Offhand、AIMultiple、Chase Keating 都只写由系统选择模型（[AIMultiple：九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})、[Chase Keating：八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})）。

### 不披露模型

Instinct 和 Manus Cue 都没有公开底层模型。Instinct 的创始人把自研推理管线当作核心壁垒，社区拆解推测回答模型「很可能是开源权重模型」（[Instinct：模型]({{< relref "/docs/instinct/analysis/models" >}})）；Manus Cue 只知道输入会发给第三方 AI 提供商（[Manus Cue 总览]({{< relref "/docs/manus-cue/analysis" >}})）。Today 只说「前沿模型」，资料中唯一的型号来自极客公园实测截图（[Today：模型]({{< relref "/docs/today/analysis/models" >}})）。

推断：不披露模型的都是没有自家模型的创业公司。从 Instinct 的说法看，模型来源与成本结构直接挂钩，公开模型等于公开成本底牌；这只是对现有资料的推测，厂商没有说明理由。

## 用户能不能选模型

只有两家让用户选，做法也不同：

| | WorkBuddy | Gemini Spark |
| --- | --- | --- |
| 选什么 | 快速、均衡、极致三档，加思考强度与上下文档位；具体模型可选 | 模型（Hydrogen、Neon、Carbon）与思考级别（低、中、高） |
| 谁能选 | 付费版全模型可选，体验版为 Auto 调度 | 有订阅的用户；免费用户只有 Hydrogen |
| 代价 | 档位越高单轮积分越多 | 更高的模型和思考级别消耗更多用量 |
| 外接模型 | 腾讯云、智谱、Kimi 的 Coding Plan，本地 Ollama，自定义 URL | 无 |

出处：[WorkBuddy：模型]({{< relref "/docs/workbuddy/analysis/models" >}})、[Gemini Spark：模型]({{< relref "/docs/gemini-spark/analysis/models" >}})。

其余产品都由厂商决定。Muse 的系统说明写明模型切换界面「今天不向普通用户开放」（[Muse：模型]({{< relref "/docs/muse/analysis/models" >}})）；Claude Duet 既不能选模型也不能选投入程度；Grok Bot 连团队管理员在 Cursor 里设的模型允许列表都不生效（[Grok Bot：模型]({{< relref "/docs/grok-bot/analysis/models" >}})）。第三方评测对此有不满：Secmunch 把「没有模型选择器」列为 Grok Bot 的主要缺点之一（[Secmunch：九款智能体比价]({{< relref "/docs/industry/sources/media/2026-11-29-secmunch-nine-agents-priced" >}})），Latent Space 的作者想给简单工作用小而快的模型而做不到，于是在 Bot 的虚拟机里另装 Claude Code、Codex 等 CLI 自己分派（据 [Grok Bot：模型]({{< relref "/docs/grok-bot/analysis/models" >}})）。

自托管方案走的是另一条路：OpenClaw、Hermes Agent 都要用户自带模型 API 密钥或接本地模型，「模型随便切」（[湾区OPC指南：怎么选]({{< relref "/docs/industry/sources/community/2026-10-23-wanqu-opc-how-to-choose" >}})）；Hermes 列出 40 多个模型提供方选项，也可经 Ollama、vLLM 用本地模型（[AIMultiple：九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})）。代价是自付 token，且小模型会带来可靠性问题：Chase Keating 称用约 300 亿参数以下的模型时，Hermes 有时会说保存了记忆、实际没有写入文件（[Chase Keating：八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})）。

推断：托管产品不让选模型，可能与三件事有关：统一的审查链（Grok Bot 的 Auto Review、Microsoft Autopilot 的 CrossCheck 都按固定流程审查操作，见[安全主题]({{< relref "/analysis/security" >}})）、可预测的成本，以及模型与运行框架的联调。资料中没有厂商给出理由，以上是根据各家架构的推测。

## 模型作为订阅分层与计费单位

| 产品 | 模型与档位的关系 | 出处 |
| --- | --- | --- |
| Gemini Spark | 免费与 Plus：Hydrogen；Pro：加 Neon；Ultra：加 Carbon | [Gemini Spark：模型]({{< relref "/docs/gemini-spark/analysis/models" >}}) |
| Muse | 日本用户与 ITmedia 称付费档由 Wonder 运行、免费档用 Spark；官方 11-06 的措辞是推送特化模型；DataCamp 称发布时最高推理模式未开放 | [Muse：模型]({{< relref "/docs/muse/analysis/models" >}})、[DataCamp：Dots 与 Muse 横评]({{< relref "/docs/industry/sources/media/2026-10-27-datacamp-dots-vs-muse" >}}) |
| Dots | 系统卡称 Plus 版「主要」由 GPT-6.2 Sol 驱动；有用户报告 Pro 的 dot 被分配到低推理强度的模型 | [Dots：模型]({{< relref "/docs/dots/analysis/models" >}}) |
| Poke | Pro 在复杂任务上用前沿模型，Ultra 有积分时每个动作都用；用尽后降级而不断服 | [Poke 总览]({{< relref "/docs/poke/analysis" >}}) |
| WorkBuddy | 模型按倍率扣积分，阶跃 Step 5 为 0.33x；混元 Hy4 flash 限免到 12-31 | [WorkBuddy：模型]({{< relref "/docs/workbuddy/analysis/models" >}}) |
| Microsoft Autopilot | 许可指南称按量部分包含「为每项任务选择的 AI 模型」，管理端显示最常用的模型 | [Microsoft Autopilot：模型]({{< relref "/docs/microsoft-autopilot/analysis/models" >}}) |

对用户来说，各家额度的口径都不以模型为单位。Secmunch 的比价发现，只有 Muse 公布硬性 token 数，Grok Bot 与 Gemini 只公布倍数，ChatGPT Plus 只给 5 小时窗口内的消息估计；作者提醒「如果官方页面没有给出数字，不要猜测」（[Secmunch：九款智能体比价]({{< relref "/docs/industry/sources/media/2026-11-29-secmunch-nine-agents-priced" >}})）。具体额度与价格见各产品的开放与价格页，如 [Muse：开放与价格]({{< relref "/docs/muse/analysis/access-pricing" >}})。

推断：把更强的模型留给高档位，是在不公开 token 数的情况下让档位差异看得见的一种办法。Dots 的 Plus 版改用 Sol 之后，Plus 与 Pro 的差别可能部分落在模型上，但官方没有说明 Pro 用什么。

## 为 Personal Agent 专门训练

| 产品 | 资料中的做法 | 证据性质 |
| --- | --- | --- |
| Muse | 训练重点为零样本工具调用、长上下文、长轨迹指令遵循、多智能体协调；100 多行的行为表作为上线门槛；Wonder 的 Active Memory 与 Active Focus 随特化模型进入 Muse | 官方与访谈 |
| 灵光 | 百灵与灵光两支团队从预训练到后训练「保持强耦合」 | 节目编辑撰写的附录，非访谈原话 |
| Today | 团队认为新模型「说人话」变差，从第一天起计划做自己的交互模型，已有早期实验版本 | 访谈 |
| Dots | 系统卡称 dots「建立在现有模型和智能体能力之上」；适配在运行框架、时间预算与审查策略 | 官方 |
| Grok Bot | 转述的演讲称每月或每几个月用收集到的失败案例训练新模型，未说是哪家模型 | 转述 |

出处：[Muse：模型]({{< relref "/docs/muse/analysis/models" >}})、[灵光：模型]({{< relref "/docs/lingguang/analysis/models" >}})、[Today：模型]({{< relref "/docs/today/analysis/models" >}})、[Dots：模型]({{< relref "/docs/dots/analysis/models" >}})、[Grok Bot：模型]({{< relref "/docs/grok-bot/analysis/models" >}})。

未跟踪的千问给出了更具体的做法：围绕 30 多个行业建需求透视图，拆出 8000 多项原子能力要求，经后训练和强化学习补短板，称为「训推一体化」（[机器之心：对谈千问蒋冠军]({{< relref "/docs/industry/sources/media/2026-11-05-jiqizhixin-qwen-jiang-guanjun" >}})、[InfoQ：千问谈下限与上限]({{< relref "/docs/industry/sources/media/2026-11-08-infoq-qwen-personal-agent" >}})）。Z Finance 转述扎克伯格 9 月在播客中的说法：消费级 Agent 不能简单等同于「通用底座 + 一层外挂 Prompt + 几个工具插件」；文章认为 Meta 先定义个人助理的行为、再反哺模型训练，把记忆与容错内化进模型的「深层逻辑全是账本考量」（[Z Finance：齐俊元与伪命题]({{< relref "/docs/industry/sources/media/2026-10-21-zfinance-qi-junyuan-today" >}})）。

中金认为 Personal Agent 模型与通用大语言模型「会出现一定的分工」，自有模型厂商可以针对长期记忆、长流程执行、工具调用做强化训练，并用生态内的工具调用数据持续改进；独立厂商改不了权重，但可以优化运行框架与上下文（[中金：消费级 AI 的破晓时分]({{< relref "/docs/industry/sources/community/2026-11-04-cicc-personal-agent-outlook" >}})）。海外独角兽社群也认为围绕个人任务设计基准、再按表现调优模型，可以明显改善表现（[海外独角兽：PA 社群讨论]({{< relref "/docs/industry/sources/community/2026-10-23-haiwaidujiaoshou-discussion" >}})）。

## 基准：模型差距大，产品横评测不出来

### 面向智能体的模型基准

两个 11-24 发布的第三方基准都按模型而不是按产品排名。下表只列跟踪产品用到或可能用到的模型：

| 模型 | 用在哪个产品 | ShellBench 通过率 | MiuLifeBench 每轮平均错误数（越低越好） |
| --- | --- | --- | --- |
| GPT-6 Astra | Dots（发布时） | 62.5%（第一） | — |
| GPT-6.2 Astra | — | 58.8% | 1.7（最低） |
| Claude Fable 5.2 | — | 61.9% | 2.7 |
| GPT-6.1 Sol | Microsoft Autopilot | 61.4% | — |
| GPT-6.2 Sol | Dots Plus 版 | 54.7% | 4.3 |
| Gemini 4 Carbon | Gemini Spark（Ultra）、WorkBuddy 国际版 | 58.7% | — |
| Muse Wonder Full / Wonder 1.0 | Muse（付费档是否使用说法不一） | 47.4% / 39.7% | — |
| Claude Opus 5.5 | Claude Duet；Grok Bot（转述） | 47.0% | 7.0 |
| GPT-6.1 Terra | Dots | — | 9.7 |
| Hy4 | WorkBuddy（混元 Hy4 系列） | 49.3% | 9.0 |
| Hy4 flash | WorkBuddy（限免） | — | 14.0 |
| DeepSeek V4.1 Flash | WorkBuddy | 39.7% | 17.3（max） |
| Kimi K3.1 Pro | WorkBuddy 可选 Kimi 系列 | 35.4% | 15.7 |

出处：[ShellBench 基准测试]({{< relref "/docs/industry/sources/community/2026-11-24-openclaw-shellbench" >}})（11-24，100 个任务、12 个模型 × 5 个框架，单次尝试通过率）与 [ShellBench 12 月版]({{< relref "/docs/industry/sources/community/2026-12-03-shellbench-december-update" >}})（12-03，同一套任务与框架扩到 19 个模型、84,600 次尝试；原 12 个模型的数字不变，GPT-6.2 Astra、GPT-6.2 Sol、Hy4 为新增，资料页待翻译，数字据原文）、[MiuLifeBench 中国生活评测]({{< relref "/docs/industry/sources/community/2026-11-24-miulife-bench" >}})（Lite 版 23 道中国生活任务，三次全过才算通过，表中为按能力统计的平均错误数合计）。产品与模型的对应见各产品模型页；WorkBuddy 的 Kimi 型号是否为 K3.1 Pro、Hy4 是 preview 还是正式版，资料没有写明。新增模型后，Muse Wonder Full 的名次从 12 个模型中的第 5 降到 19 个中的第 8。

几点观察：

- **整体上模型差距远大于框架差距，前沿模型之间则不然。** 11 月版中，同一框架内最高与最低模型的中位差距为 45.7 个百分点，固定模型换框架为 6.2 个百分点，报告据此认为「底层模型比包在它外面的框架更能预测任务完成情况」（[ShellBench 基准测试]({{< relref "/docs/industry/sources/community/2026-11-24-openclaw-shellbench" >}})）。12 月版扩到 19 个模型后，两个数字变为 47.9 与 8.3；平均分最高的五个模型之间只差 7.9 个百分点，换框架却差 9.6 个百分点（11 月版为 15.2 与 9.9），报告的结论改为应当测试实际打算使用的模型与框架组合（[ShellBench 12 月版]({{< relref "/docs/industry/sources/community/2026-12-03-shellbench-december-update" >}})）。
- **便宜的模型不一定差，新版本也不一定更强。** ShellBench 中 GPT-6.1 Sol 每次运行 0.19 美元，通过率只比 1.10 美元的 GPT-6 Astra 低 1.1 个百分点，12 月版的成本与通过率前沿止于 GPT-6.1 Sol；同版新增的 GPT-6.2 Astra（58.8%）、GPT-6.2 Sol（54.7%）都低于各自的上一版本（[ShellBench 基准测试]({{< relref "/docs/industry/sources/community/2026-11-24-openclaw-shellbench" >}})、[ShellBench 12 月版]({{< relref "/docs/industry/sources/community/2026-12-03-shellbench-december-update" >}})）。Dots 的 Plus 版用的正是 GPT-6.2 Sol，Microsoft Autopilot 用的是 GPT-6.1 Sol。MiuLifeBench 的成本前沿低端是 Hy4 flash 与 DeepSeek V4.1 Flash，每轮 1 元与 4 元（[MiuLifeBench 中国生活评测]({{< relref "/docs/industry/sources/community/2026-11-24-miulife-bench" >}})）。
- **稳定性比上限更难。** ShellBench 中 GPT-6 Astra 三次至少成功一次的任务占 75.1%，三次全部成功只有 48.8%，12 月版全部 94 组模型与框架配置合计，三次至少成功一次的占 59.9%，三次全部成功的只有 26.5%（报告提示重复结果的差异也可能来自评分）；MiuLifeBench 中 Hy4 flash 至少做对过 18 道题，三次全对只有 7 道（[ShellBench 12 月版]({{< relref "/docs/industry/sources/community/2026-12-03-shellbench-december-update" >}})、[MiuLifeBench 中国生活评测]({{< relref "/docs/industry/sources/community/2026-11-24-miulife-bench" >}})）。
- **失分多在找信息和「该不该问」。** MiuLifeBench 逐条人工复查，没有一次因命令写错失分；失分最多的是找信息，其次是询问的判断。Qwen4 Max 有 14 次未询问就以用户名义给别人发消息，Claude Fable 5.2 与 Opus 5.5 也有过；作者的结论是中国模型更常未经确认就行动（[MiuLifeBench 中国生活评测]({{< relref "/docs/industry/sources/community/2026-11-24-miulife-bench" >}})）。这与[安全主题]({{< relref "/analysis/security" >}})中判断该不该先问最难的结论一致。
- **顶级模型可能已经够用。** MiuLifeBench 作者认为「顶级模型已经超出 PA 任务的要求」，但 Lite 版只覆盖一句话指令、一次完成的任务，主动性、跨会话、长程任务留给完整版（[MiuLifeBench 中国生活评测]({{< relref "/docs/industry/sources/community/2026-11-24-miulife-bench" >}})）。

推断：按这两个基准，Claude Duet 用的 Opus 5.5 在 ShellBench 与 Muse Wonder Full 相当、低于 GPT-6 系列与 Fable 5.2；Duet 固定用 Opus 而不是 Fable，可能出于成本考虑（推广额度也不覆盖 Fable）。基准测的是模型加通用框架，不是产品本身，不能直接换算成产品成绩。

### 产品横评没有控制模型

DataCamp 指出 Dots 与 Muse「目前两款产品都没有独立的智能体基准测试」，Meta 关于与 OpenAI、Anthropic 持平的说法依赖自家数据（[DataCamp：Dots 与 Muse 横评]({{< relref "/docs/industry/sources/media/2026-10-27-datacamp-dots-vs-muse" >}})）。之后出现的产品级横评都没有控制底层模型：

- Assistant Benchmark 的旅行订票实测（Miso 9.3、Instinct 8.0、Grok Bot 7.9、Dots 7.1、Muse 6.9）没有标注各产品所用模型，Muse 改签失败的原因写的是「订票工具无法更改航班」（[Assistant Benchmark：旅行订票实测]({{< relref "/docs/industry/sources/community/2026-10-01-assistant-benchmark-travel-report" >}})）。
- AIMultiple 九日定时任务实测中，Hermes Agent 跑在 GLM 5.3 中等推理档位，Claude Duet 是 Opus 5.5，Dots 是 GPT-6 系列，Grok Bot 不明；47 条新内容中四款共同发现的只有 3 条（[AIMultiple：九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})）。
- Pat Simmons 的咖啡公司实测由 Opus 5.5 打分，Grok Bot A-、Dots B、Muse D（[Pat Simmons：三方对照]({{< relref "/docs/industry/sources/community/2026-10-06-pat-simmons-grok-muse-dots" >}})）；沃垠AI 让 WorkBuddy 与豆包工作在同一模型、同一提示词下做 6 个任务，豆包工作 170 分对 142 分，作者把差异归于 Harness（[沃垠AI：WorkBuddy 横评豆包工作]({{< relref "/docs/industry/sources/community/2026-11-18-woyinai-workbuddy-vs-doubao" >}})）。

这类结果更多反映工具通路、运行框架和任务设计。沃垠AI 的对照是少数控制了模型的产品比较，它恰好说明同一模型在不同产品里表现不同。各产品的实测情况见各产品的实际效果与可靠性页，如 [Dots：实际效果与可靠性]({{< relref "/docs/dots/analysis/reliability" >}})。

## 瓶颈在不在模型

多数受访的从业者认为瓶颈已经不在模型：

- 灵光 CTO 林怿说「不是模型能力不行，而是环境限制了它」（[灵光：模型]({{< relref "/docs/lingguang/analysis/models" >}})）。
- 千问的蒋冠军认为实际交付能力只有 60%～70%，缺口主要在首次执行找不到正确路径；长期最大阻碍是不健全的生态，「MCP 或 Skill 并不等于一个 App 完整的业务能力」（[InfoQ：千问谈下限与上限]({{< relref "/docs/industry/sources/media/2026-11-08-infoq-qwen-personal-agent" >}})）。
- Mingke 在腾讯科技对谈中说，2016 年前后的三个障碍里，自然语言处理和推理已被大模型基本解决，供给端的「API 困境」仍在（[腾讯科技：PA 这次能成吗]({{< relref "/docs/industry/sources/media/2026-10-26-tencent-tech-can-it-work" >}})）；易论AI 的嘉宾杨攀称「现在真正的瓶颈不是 AI 的能力，而是平台限制和担责」（[易论AI：被夸大的 Personal Agent]({{< relref "/docs/industry/sources/community/2026-11-03-yilun-ai-personal-agent-overhyped" >}})）。
- 亨利笔记、Datawhale、大数据分析与应用都把这一轮变化归于运行环境而不是模型：「全天候 Agent 的本质，是运行时的变化，而不是模型更会聊天」（[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})、[亨利笔记：AI 的云端身体]({{< relref "/docs/industry/sources/community/2026-10-08-henry-chatgpt-to-muse-cloud-body" >}})、[大数据分析与应用：技术逻辑]({{< relref "/docs/industry/sources/community/2026-11-04-dashuju-technical-logic" >}})）。

但同一批资料也说明模型与框架分不开。千问的受访者说，把底层模型换掉而保持 Harness 不变，「Agent 的整体能力会大幅变化」（[InfoQ：千问谈下限与上限]({{< relref "/docs/industry/sources/media/2026-11-08-infoq-qwen-personal-agent" >}})）；具体深刻把这写成「Agent = Model × Harness × Context」（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）。Muse 的 Wonder Full 在 ShellBench 的 Pi 框架下 56.0%、Claude Code 下 38.1%，相差 17.9 个百分点，远大于该基准 6.2 个百分点（12 月版为 8.3）的中位差距（[Muse：模型]({{< relref "/docs/muse/analysis/models" >}})、[ShellBench 基准测试]({{< relref "/docs/industry/sources/community/2026-11-24-openclaw-shellbench" >}})）。

还有两种更极端的说法并存：海外独角兽社群有人认为长期看「模型会是 personal agent 里最不重要的一环」，同一篇也记录了「早期重在产品，中期看模型，长期则看生态」的说法（[海外独角兽：PA 社群讨论]({{< relref "/docs/industry/sources/community/2026-10-23-haiwaidujiaoshou-discussion" >}})）；杨攀则主张用最新、最贵的模型才知道能力边界（[易论AI：被夸大的 Personal Agent]({{< relref "/docs/industry/sources/community/2026-11-03-yilun-ai-personal-agent-overhyped" >}})）。

推断：「瓶颈不在模型」与 ShellBench模型最能预测完成情况并不矛盾。前者说的是在已有前沿模型的前提下，产品失败多因平台限制、工具通路和信息获取；后者是在同一组任务里横比 12 至 19 个强弱不一的模型；只看前五名时，ShellBench 12 月版自己也发现框架间的差距大于模型间的差距。对跟踪的产品而言，所用模型都在前沿或接近前沿，差异更可能来自模型之外。

## 成本：路由、小模型与自有模型

### 路由是公认的降本手段

行业资料对降本的处方高度一致：让便宜模型做分类、过滤和后台检查，只在难题上唤醒前沿模型。

- Timeline：「让一个旗舰模型去做每一次后台检查，是最快把月账单推过 100 美元的办法」；OpenClaw 默认把心跳指向前沿模型时，空转轮询每月烧掉 100 至 200 美元，路由到便宜或本地模型后约每月 6 至 30 美元（[Timeline：搭建个人助手六种方案]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}})）。
- Z Finance 的假设算例：每月 100 万次任务、80% 为低阶任务时，把低阶任务下沉给每次 0.01 美元的轻量模型，月推理账单从 20 万美元降到 4.8 万美元，减少 76%（[Z Finance：齐俊元与伪命题]({{< relref "/docs/industry/sources/media/2026-10-21-zfinance-qi-junyuan-today" >}})）。
- 千问称 Auto 模式按任务复杂度选大小模型，Harness 层优化在部分场景可减少约 40% 的 Token 消耗（[InfoQ：千问谈下限与上限]({{< relref "/docs/industry/sources/media/2026-11-08-infoq-qwen-personal-agent" >}})）；DeepSeek Super Agent 用程序规则先过滤群消息，再交给大模型判断是否介入（据 [AI产品阿颖：看懂 LobeHub]({{< relref "/docs/industry/sources/community/2026-11-05-ayingai-lobehub-super-agent" >}}) 转述）。
- AgentConnect 读 DeepSeek 开源代码指出，Router 是长期存活的 LLM 会话，「可以运行与 Worker 不同的模型」；但加一层路由也会增加模型调用，缓存读取 token 随之上升（[AgentConnect：路由与权限]({{< relref "/docs/industry/sources/community/2026-11-23-agentconnect-always-on-routing" >}})）。

跟踪产品中明确按任务路由的是 Grok Bot、Today、Poke 和 WorkBuddy 体验版；Muse、Dots 是否在内部按任务换模型，只有 Dots 的一句「可以在工作的不同部分调用不同的模型」（[Dots：模型]({{< relref "/docs/dots/analysis/models" >}})）。后台检查频率与成本的关系见[持续执行主题]({{< relref "/analysis/continuous-execution" >}})。

### 自有模型厂商被认为有成本优势

中金认为自有模型厂商「无需承担API调用的溢价」，可以把高频任务能力训练进专用模型、按业务调整推理与缓存；独立厂商则可以接入最好的模型，用路由在质量与成本之间优化（[中金：消费级 AI 的破晓时分]({{< relref "/docs/industry/sources/community/2026-11-04-cicc-personal-agent-outlook" >}})）。海外独角兽社群也认为掌握自有模型和算力的厂商可以蒸馏小模型控制成本，并把算力储备看作谁能长期免费的关键（[海外独角兽：PA 社群讨论]({{< relref "/docs/industry/sources/community/2026-10-23-haiwaidujiaoshou-discussion" >}})）。

现有资料中的对应做法：Muse 免费，以前沿模型 Wonder 为教师推送特化模型（[Muse：模型]({{< relref "/docs/muse/analysis/models" >}})）；Instinct 不披露模型，靠自研推理调度、蒸馏与剪枝撑起免费（[Instinct：模型]({{< relref "/docs/instinct/analysis/models" >}})）；WorkBuddy 用自家混元 Hy4 flash 限免拉用量，两周累计完成超 4.8 亿个用户任务（据 IT之家转述官方公告，[WorkBuddy：模型]({{< relref "/docs/workbuddy/analysis/models" >}})）。灵光 CTO 也提到按任务在大小模型间调度「理论上」可行，但还不是现状（[灵光：模型]({{< relref "/docs/lingguang/analysis/models" >}})）。

降价不一定带来总成本下降。海外独角兽社群指出「单位成本下降，并不意味着总 token 消耗下降」，agent 会把省下的投入用于更多推理（[海外独角兽：PA 社群讨论]({{< relref "/docs/industry/sources/community/2026-10-23-haiwaidujiaoshou-discussion" >}})）；千问称近三个月复杂任务平均 Token 消耗增长 1.6 倍（[InfoQ：千问谈下限与上限]({{< relref "/docs/industry/sources/media/2026-11-08-infoq-qwen-personal-agent" >}})）。单用户成本与商业模式见各产品的商业与规模页。

## 主模型之外的专用模型

多数产品在主模型之外另有专门分工的模型，最常见的是审查模型：Grok Bot 的 Auto Review、Microsoft Autopilot 的 CrossCheck（型号未公开）、Claude Duet 的意图检查与外发分类器、Muse 沙箱中的本地安全分类器与 Sentinel 调用的 `policyguard` 模型（详见[安全主题]({{< relref "/analysis/security" >}})）。此外，Grok Bot 把编码交给 Cursor 内的专用编码运行框架，Muse 有独立的语音与化身模型（[Grok Bot：模型]({{< relref "/docs/grok-bot/analysis/models" >}})、[Muse：模型]({{< relref "/docs/muse/analysis/models" >}})）。

这些模型的型号、训练方式几乎都没有公开。Microsoft Autopilot 的审查模型只写作「第二个 AI 模型」（[Microsoft Autopilot：模型]({{< relref "/docs/microsoft-autopilot/analysis/models" >}})）。

## 资料缺口

- **模型分配规则：** Grok Bot、Today、Poke 按任务选模型的规则与比例；Dots 在 Astra、Terra、Sol 之间如何选择，Pro 用什么模型。
- **档位与模型：** Muse 付费档实际运行的模型；Gemini Spark 各模型在任务中的用量倍数。
- **不披露的产品：** Instinct、Manus Cue 的底层模型；Instinct「接近 Opus 5 级别」的说法没有独立评测。
- **产品级、控制模型的评测：** 现有产品横评都没有控制或标注底层模型；跟踪产品本身（而非其模型）在 ShellBench、MiuLifeBench 一类基准上的成绩没有。
- **专门训练：** 除 Muse 外，各家是否为 Personal Agent 训练或微调模型；Muse 特化模型的名称、规模与评测方法。
- **审查模型：** CrossCheck、Auto Review 等审查模型的型号、误判率。
- **不让用户选模型的理由：** 没有厂商正面说明。

## 主要资料

各产品的资料见上表链接的产品模型页（Claude Duet、Manus Cue、Poke 没有单独的模型页，见产品总览）。本页直接引用的 industry 资料：

- 基准与实测：[ShellBench 基准测试]({{< relref "/docs/industry/sources/community/2026-11-24-openclaw-shellbench" >}})、[ShellBench 12 月版]({{< relref "/docs/industry/sources/community/2026-12-03-shellbench-december-update" >}})、[MiuLifeBench 中国生活评测]({{< relref "/docs/industry/sources/community/2026-11-24-miulife-bench" >}})、[Assistant Benchmark：旅行订票实测]({{< relref "/docs/industry/sources/community/2026-10-01-assistant-benchmark-travel-report" >}})、[AIMultiple：九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})、[Pat Simmons：三方对照]({{< relref "/docs/industry/sources/community/2026-10-06-pat-simmons-grok-muse-dots" >}})、[沃垠AI：WorkBuddy 横评豆包工作]({{< relref "/docs/industry/sources/community/2026-11-18-woyinai-workbuddy-vs-doubao" >}})、[DataCamp：Dots 与 Muse 横评]({{< relref "/docs/industry/sources/media/2026-10-27-datacamp-dots-vs-muse" >}})
- 成本与路由：[Timeline：搭建个人助手六种方案]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}})、[Z Finance：齐俊元与伪命题]({{< relref "/docs/industry/sources/media/2026-10-21-zfinance-qi-junyuan-today" >}})、[AgentConnect：路由与权限]({{< relref "/docs/industry/sources/community/2026-11-23-agentconnect-always-on-routing" >}})、[AI产品阿颖：看懂 LobeHub]({{< relref "/docs/industry/sources/community/2026-11-05-ayingai-lobehub-super-agent" >}})、[Secmunch：九款智能体比价]({{< relref "/docs/industry/sources/media/2026-11-29-secmunch-nine-agents-priced" >}})、[中金：消费级 AI 的破晓时分]({{< relref "/docs/industry/sources/community/2026-11-04-cicc-personal-agent-outlook" >}})、[海外独角兽：PA 社群讨论]({{< relref "/docs/industry/sources/community/2026-10-23-haiwaidujiaoshou-discussion" >}})
- 从业者与分析：[InfoQ：千问谈下限与上限]({{< relref "/docs/industry/sources/media/2026-11-08-infoq-qwen-personal-agent" >}})、[机器之心：对谈千问蒋冠军]({{< relref "/docs/industry/sources/media/2026-11-05-jiqizhixin-qwen-jiang-guanjun" >}})、[腾讯科技：PA 这次能成吗]({{< relref "/docs/industry/sources/media/2026-10-26-tencent-tech-can-it-work" >}})、[易论AI：被夸大的 Personal Agent]({{< relref "/docs/industry/sources/community/2026-11-03-yilun-ai-personal-agent-overhyped" >}})、[程序员鱼皮：大厂为何卷]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})、[湾区OPC指南：怎么选]({{< relref "/docs/industry/sources/community/2026-10-23-wanqu-opc-how-to-choose" >}})、[Chase Keating：八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})、[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})、[亨利笔记：AI 的云端身体]({{< relref "/docs/industry/sources/community/2026-10-08-henry-chatgpt-to-muse-cloud-body" >}})、[大数据分析与应用：技术逻辑]({{< relref "/docs/industry/sources/community/2026-11-04-dashuju-technical-logic" >}})、[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})
