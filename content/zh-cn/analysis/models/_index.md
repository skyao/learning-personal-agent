---
title: "模型"
linkTitle: "模型"
weight: 70
analyzedAt: 2026-12-14
products: [muse, dots, claude-duet, grok-bot, manus-cue, lingguang, today, gemini-spark, instinct, workbuddy, microsoft-autopilot, poke]
description: >
  模型公司和平台公司的 Personal Agent 都跑自家模型；用第三方模型的产品要么固定一个（Microsoft Autopilot），要么按任务路由（Grok Bot、Today、Poke），WorkBuddy 和 Gemini Spark 让用户自选，Claude Duet 12-10 起只让高档位换到更贵的 Fable 5.2。模型更多被当作订阅分层和成本控制的手段，组织管理员也管不到主对话的模型。12 月的新基准（ShellOrScreen、PSIVal、Visa 购物基准）显示模型差距仍大、重复运行很难每次都对，而给模型补上情境事实后模型间的差距明显缩小；从业者多认为瓶颈不在模型，Today 创始人与 OpenAI 总裁则各自强调模型仍然要紧。
---

## 概要

- **模型来源跟着厂商身份走。** 有自家模型的厂商都只用自家模型：Muse（Meta 的 Muse Spark / Wonder）、Dots（GPT-6 系列）、Claude Duet（默认 Claude Opus 5.5）、Gemini Spark（Gemini 4 系列，免费档 Hydrogen）、灵光（百灵）。没有自家模型的产品用第三方：Microsoft Autopilot 固定用 OpenAI 的 GPT-6.1 Sol，Today、Poke 按任务编排，WorkBuddy 并列 16 个内置模型。Grok Bot 是个例外，xAI 有自家模型，但官方写明会把任务交给第三方模型。Instinct、Manus Cue 没有披露模型，两家独立基准拆解 Instinct 也没找到模型编号。
- **用户基本选不了模型，组织也管不了。** 只有 WorkBuddy（三档模式、自定义 API、本地 Ollama、12 月起辅助任务可单设模型）和 Gemini Spark（付费档切换模型与思考级别）让用户自选；Claude Duet 12-10 起让 Max、Ultra 与多数 Team Premium 席位切到 Claude Fable 5.2，能选的是更贵的模型而不是更便宜的。组织侧同样被绕开：Dots 的主对话不受企业模型控制，Duet 不用组织的默认模型，Grok Bot 不受团队模型允许列表约束。Bloomberg、Vaul Labs、Aakash Gupta 等都把不能按任务选模型列为成本或体验上的缺点。
- **模型是订阅分层的手段。** Gemini Spark 按档位放开 Hydrogen、Neon、Carbon；Muse 在日本、台湾、新西兰的升级界面写明付费档跑 Wonder；Claude Duet 把 Fable 5.2 留给高档位、并写明更快消耗限额；Dots 的 Plus 版主要由 GPT-6.2 Sol 驱动，OpenAI 总裁 Brockman 12-08 把 Dots 收费、Muse 免费的差别归因于 Dots「由一个强大得多的模型驱动」。WorkBuddy 国际版 Free 不能用 GPT、Gemini、Grok 系列。
- **专门为 Personal Agent 训练模型的仍是少数，但创始人开始公开说现有模型不合适。** Muse 按行为表训练、以 PSIVal 为「North Star」；Today 的齐俊元 12-06 称「今天的模型其实非常不适合用来做 Personal AI」，在做 Post-training 与特定领域的专用模型；灵光与百灵团队「强耦合」。Dots 与 Manus 走另一条路：OpenAI 的适配在运行框架与审查策略上，Manus 2025 年就选择押注上下文工程、让产品「与底层模型保持正交」。
- **12 月的基准：模型差距仍大，可靠性更难，情境比模型更要紧。** ShellOrScreen（15 个模型，个人电脑助理任务）中 Claude Opus 5.5 以 59.9% 居首、13 个模型不足一半，但给模型补上情境事实后，最高与最低模型的差距从 41.0 缩到 18.0 个百分点；Meta 的 PSIVal 中最强的 Wonder Full 平均通过率 27.6%、5 次全过只有 5.4%；Visa 购物基准（转述）中最好的 Gemini 4 Argon 与 Muse Wonder 约 82%，同一任务三次全过只有 34.2%。产品级评测（PersonalAgentEval 等）仍不标注底层模型。
- **「瓶颈不在模型」仍是多数意见，反对声音变清楚了。** 灵光、千问、多篇 12 月深度文章认为瓶颈在环境、平台开放、信任与责任；ShellOrScreen 作者认为真正的瓶颈是模型能否自己推断情境。另一边，Brockman 主张「智能本身值得付费」，齐俊元认为现有模型缺乏跨时间的感知。模型与框架绑定很深：ShellBench 中 Muse Wonder Full 换框架相差 17.9 个百分点，掘金的同模型对照中两款产品花费差 3 倍多。
- **降本靠路由、小模型与运行框架，自有模型厂商被认为有成本优势。** 行业资料一致把让便宜模型做后台检查当作控制成本的主要办法；Duet 的简报、检查与定时任务固定用默认设置，Grok Bot 被马斯克称服务成本相对收入「不可持续」，Instinct 创始人称成本「每三个月 10 倍」地下降。掘金作者认为同一模型在不同产品里的账单取决于运行框架的工程能力。审查与安全检查越来越被放在主模型之外，CrowdStrike、Medium 的研究也主张如此。

## 各家做法对照

截至各产品模型页 `sourcesUntil` 的资料（灵光 12-03、Microsoft Autopilot 12-04，其余 12-08 至 12-13；Manus Cue、Poke 只有总览）。

| 产品 | 底层模型 | 谁来选模型 | 档位与计费差异 | 详见 |
| --- | --- | --- | --- | --- |
| Muse | Meta 自研：发布时 Muse Spark 1.3，10 月推出 Wonder，11-06 起推送用 Wonder 训练的特化模型；语音（Charm、Muse Voice）另有模型 | 服务端路由，用户不能选 | 日本、台湾、新西兰的升级界面写付费档跑 Wonder；官方研究博客只说推送特化模型 | [Muse：模型]({{< relref "/docs/muse/analysis/models" >}}) |
| Dots | OpenAI：GPT-6 Astra，11 月加入 GPT-6.1 Terra；Plus 版主要由 GPT-6.2 Sol 驱动 | 官方称可按工作部分调用不同模型，规则未公开；无选择器；企业模型控制不适用于主对话 | Plus 与 Pro 是否同一模型未说明；12 月横评仍写 Astra | [Dots：模型]({{< relref "/docs/dots/analysis/models" >}}) |
| Claude Duet | 默认 Claude Opus 5.5，官方称围绕它设计 | Pro 与 Team Standard 固定；12-10 起 Max、Ultra、多数 Team Premium 可切 Claude Fable 5.2 并选投入程度；简报、检查、定时任务用默认设置 | Fable 与更高投入程度更快消耗限额；不用组织默认模型 | [Claude Duet：模型]({{< relref "/docs/claude-duet/analysis/models" >}}) |
| Grok Bot | 每个任务挑「最有可能带来最佳结果」的模型，可能是 xAI 或子处理方名单上的第三方；不点名型号 | 系统，FAQ 写没有模型选择器；12 月更新日志出现 Auto、默认模型、Private Inference | 用量不按模型拆分；团队的模型允许列表不生效 | [Grok Bot：模型]({{< relref "/docs/grok-bot/analysis/models" >}}) |
| Microsoft Autopilot | OpenAI 的 GPT-6.1 Sol；管理员关闭 OpenAI 时改用 Azure OpenAI 托管的 GPT-5.6 Sol | 固定，无模型选择器 | 模型用量计入 Copilot Credits | [Microsoft Autopilot：模型]({{< relref "/docs/microsoft-autopilot/analysis/models" >}}) |
| Gemini Spark | Gemini 4：Hydrogen、Neon、Carbon（11-17 至 11-22 换代，Argon 由 Neon 取代）；图像用 Nano Banana | 付费档用户手动切换模型与思考级别 | 免费与 Plus 只有 Hydrogen，Pro 加 Neon，Ultra 加 Carbon；上下文窗口免费 32k、付费最高 100 万 token（第三方口径） | [Gemini Spark：模型]({{< relref "/docs/gemini-spark/analysis/models" >}}) |
| WorkBuddy | 12-08 版模型页 16 个内置模型（混元 Hy4、GLM、MiniMax、Kimi、DeepSeek、阶跃 Step-5、小米 MiMo 等）；国际版有 Gemini 4 Carbon | 用户自选三档模式，可接自定义 API 与本地 Ollama；辅助任务、临时对话可另设模型；体验版 Auto 调度 | 按模型倍率扣积分（倍率只见于社区截图）；国际版 Free 不能用 GPT、Gemini、Grok 系列 | [WorkBuddy：模型]({{< relref "/docs/workbuddy/analysis/models" >}}) |
| Today | 「前沿模型」加编排，未点名；创始人称在现有模型上做 Post-training，并做特定领域专用模型 | 系统编排 | 资料未说明 | [Today：模型]({{< relref "/docs/today/analysis/models" >}}) |
| Poke | 按任务选大厂或开源模型，具体名称未披露；明年部分任务改用 Cognition 的 SWE-1.7 | 系统 | Pro 复杂任务用前沿模型，Ultra 有积分时每个动作都用 | [Poke 总览]({{< relref "/docs/poke/analysis" >}}) |
| 灵光 | 蚂蚁百灵模型体系（Ling、Ring、Ming），具体型号未说明 | 用户不能选 | 资料未说明 | [灵光：模型]({{< relref "/docs/lingguang/analysis/models" >}}) |
| Instinct | 未披露；公司称「有一个核心模型」，两家独立基准都没找到模型编号；创始人称自研混合推理与分发管线接近 Opus 5 级别 | 未说明 | 免费，降本靠调度与批处理 | [Instinct：模型]({{< relref "/docs/instinct/analysis/models" >}}) |
| Manus Cue | 未公开，输入发给第三方 AI 提供商；张涛称个人生活场景的模型选择与 Manus 不同 | 用户不能选 | 资料未说明 | [Manus Cue 总览]({{< relref "/docs/manus-cue/analysis" >}}) |

## 自家模型与第三方模型

### 有模型的厂商只用自家模型

模型公司和平台公司把 Personal Agent 当作自家模型的出口。Muse 只跑 Meta Superintelligence Labs 训练的模型，沙箱镜像里出现的其他厂商模型名没有证据显示被使用（[Muse：模型]({{< relref "/docs/muse/analysis/models" >}})）；Dots 从发布时的 GPT-6 Astra 扩展到「模型家族」；Claude Duet 官方称围绕 Opus 5.5 设计，12-10 的发布文与产品页改写为「默认」运行 Opus 5.5（[Claude Duet：模型]({{< relref "/docs/claude-duet/analysis/models" >}})）；Gemini Spark 的模型随 Gemini 版本更替了四次（[Gemini Spark：模型]({{< relref "/docs/gemini-spark/analysis/models" >}})）；灵光以蚂蚁百灵为底座（[灵光：模型]({{< relref "/docs/lingguang/analysis/models" >}})）。

行业资料把这种绑定看成交换：程序员鱼皮认为，大厂把 Personal Agent 做成「精装房」，代价是数据和记忆放在厂商的云上，「模型也由厂商说了算」（[程序员鱼皮：大厂为何卷]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})）；湾区OPC指南提醒，绑定自家模型的产品在别家模型大跃进时换不了（[湾区OPC指南：怎么选]({{< relref "/docs/industry/sources/community/2026-10-23-wanqu-opc-how-to-choose" >}})）。腾讯科技对谈中，李彪认为模型公司推出 Agent 有「让更多用户使用模型和Token」的直接商业逻辑（[腾讯科技：PA 这次能成吗]({{< relref "/docs/industry/sources/media/2026-10-26-tencent-tech-can-it-work" >}})）。据听众整理的极客公园 PA 专场实录，投资人严宽认为 PA 离模型厂太近，「本质上还是模型调用工具」，留下的调用轨迹又反过来帮模型厂迭代模型（[平平平松：极客公园 PA 实录]({{< relref "/docs/industry/sources/community/2026-12-08-geekpark-2027-personal-ai-notes" >}})）。

12 月，模型来源开始被厂商直接拿来讲定价。Fortune 报道 OpenAI 总裁 Brockman 12-08 在 Brainstorm AI 大会上回应 Muse 免费时说「我想说 Dots 是由一个强大得多的模型驱动的」，论点是智能本身值得付费；他没有点名模型，记者补充 Dots 发布时运行于 GPT-6 Astra，并认为 Meta 有广告收入可以把智能体免费送出、OpenAI 没有（[Brockman 谈 Dots 与 Muse]({{< relref "/docs/industry/sources/media/2026-12-08-brockman-dots-vs-free-muse" >}})）。这与 Dots 系统卡所说 Plus 版主要由 GPT-6.2 Sol 驱动放在一起，「强大得多的模型」指哪一个仍不清楚（[Dots：模型]({{< relref "/docs/dots/analysis/models" >}})）。

### 没有模型的厂商：固定一个，或按任务路由

- **固定单一模型。** Microsoft Autopilot 在 Copilot 整体多模型路由（OpenAI、Anthropic，另有 xAI）的背景下固定用 GPT-6.1 Sol，给管理员留了一个改用 Azure OpenAI 托管 GPT-5.6 Sol 的退路（[Microsoft Autopilot：模型]({{< relref "/docs/microsoft-autopilot/analysis/models" >}})）。早期 Scout 预览曾继承 GitHub Copilot 的模型目录、可逐条切换，11 月的 Autopilot 文档不再提模型选择。
- **按任务路由。** Grok Bot 官方文档写明「不绑定单一模型」，第一方和第三方都可能被选中（[Grok Bot：模型]({{< relref "/docs/grok-bot/analysis/models" >}})）；Today 称「把前沿智能与每项任务最合适的模型结合起来」（[Today：模型]({{< relref "/docs/today/analysis/models" >}})）；Poke 创始人把多模型当作主要优势，称「Meta AI 永远只能使用 Meta 的模型」（[Poke 总览]({{< relref "/docs/poke/analysis" >}})）。
- **并列给用户选。** WorkBuddy 把国内主要模型都放进选择器，新模型上线当天接入（[WorkBuddy：模型]({{< relref "/docs/workbuddy/analysis/models" >}})）。

Grok Bot 的情况说明，有自家模型并不等于只用自家模型。第三方资料对它用哪个模型说法不一：Pat Simmons 写 Grok 4.7（[Pat Simmons：三方对照]({{< relref "/docs/industry/sources/community/2026-10-06-pat-simmons-grok-muse-dots" >}})），程序员鱼皮转述团队成员说是 Claude Opus 5.5，Offhand、AIMultiple、Chase Keating 都只写由系统选择模型（[AIMultiple：九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})、[Chase Keating：八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})）；12 月的维络曲线对照表写「自動選擇，介面不顯示模型」（[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})）。Top5Apps 记 SpaceXAI 只说 Grok 4.7 经过训练、能原生理解 Grok Bot 的框架，没有说 Bot 是否运行它（[5 款智能体 12 月评测]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})）。12 月的更新日志又出现了「Auto」、所有者的模型、默认模型和 Private Inference 等说法，提示内部存在按用户或团队指定模型的状态，与 FAQ「没有模型选择器」的关系资料没有说明（[Grok Bot：模型]({{< relref "/docs/grok-bot/analysis/models" >}})）。

### 不披露模型

Instinct 和 Manus Cue 都没有公开底层模型。Instinct 的创始人把自研推理管线当作核心壁垒，社区拆解推测回答模型「很可能是开源权重模型」；两家第三方基准都没拿到模型编号，Assistant Analysis 的运行日志里没有，公司只称有一个核心模型，Personal Agent Bench 称客户端上找不到任何线索（[Instinct：模型]({{< relref "/docs/instinct/analysis/models" >}})）。Manus Cue 只知道输入会发给第三方 AI 提供商；张涛称个人生活场景在上下文管理、优化方向、模型选择上与商务场景不同，所以从 Manus 拆出来做，没有说具体模型（[Manus Cue 总览]({{< relref "/docs/manus-cue/analysis" >}})）。Today 只说「前沿模型」，资料中唯一的型号来自极客公园实测截图（[Today：模型]({{< relref "/docs/today/analysis/models" >}})）。

推断：不披露模型的都是没有自家模型的创业公司。从 Instinct 的说法看，模型来源与成本结构直接挂钩，公开模型等于公开成本底牌；这只是对现有资料的推测，厂商没有说明理由。

## 用户能不能选模型

让用户选的只有三家，做法也不同：

| | WorkBuddy | Gemini Spark | Claude Duet（12-10 起） |
| --- | --- | --- | --- |
| 选什么 | 快速、均衡、极致三档，加思考强度与上下文档位；具体模型可选；辅助任务（提示词增强、标题、摘要、记忆筛选）与临时对话可另设模型 | 模型（Hydrogen、Neon、Carbon）与思考级别 | 在 Opus 5.5 与 Fable 5.2 之间切换，并选投入程度 |
| 谁能选 | 付费版全模型可选，体验版为 Auto 调度；国际版 Free 只能用部分模型 | 有订阅的用户；免费用户只有 Hydrogen | Max、Ultra 与多数 Team Premium 席位；Pro 与 Team Standard 固定 Opus 5.5 |
| 代价 | 档位越高单轮积分越多，各模型按倍率扣积分 | 更高的模型和思考级别消耗更多用量 | Fable 与更高投入程度更快消耗限额 |
| 不受选择影响的部分 | 「仅问答」与自主工作两种模式的模型设置相互隔离 | — | 简报、定期检查和定时任务用 Duet 的默认设置 |
| 外接模型 | 腾讯云、智谱、Kimi 的 Coding Plan，本地 Ollama，自定义 URL | 无 | 无 |

出处：[WorkBuddy：模型]({{< relref "/docs/workbuddy/analysis/models" >}})、[Gemini Spark：模型]({{< relref "/docs/gemini-spark/analysis/models" >}})、[Claude Duet：模型]({{< relref "/docs/claude-duet/analysis/models" >}})。Duet 能选的是更贵的模型而不是更便宜的；研究预览期间 Aakash Gupta 就认为没有模型和投入程度选择器，对习惯用 Sonnet 跑大量任务的人是一项成本。

其余产品都由厂商决定。Muse 的系统说明写明模型切换界面今天不向普通用户开放（[Muse：模型]({{< relref "/docs/muse/analysis/models" >}})）；Grok Bot 的 FAQ 仍写没有模型选择器（[Grok Bot：模型]({{< relref "/docs/grok-bot/analysis/models" >}})）。第三方评测对此有不满：Secmunch 把「没有模型选择器」列为 Grok Bot 的主要缺点之一（[Secmunch：九款智能体比价]({{< relref "/docs/industry/sources/media/2026-11-29-secmunch-nine-agents-priced" >}})），Latent Space 的作者想给简单工作用小而快的模型而做不到，于是在 Bot 的虚拟机里另装 Claude Code、Codex 等 CLI 自己分派；Bloomberg 记者解释 Grok 为何比其他产品更快触及每周上限时说，没办法像 Gemini 那样指定某个任务用哪个模型（据 [Grok Bot：模型]({{< relref "/docs/grok-bot/analysis/models" >}})）。

也有用户乐于不选。Linkloud 的直播对谈中，高宁说用 Manus 或 Instinct 时并不知道背后调用什么模型，依赖产品替自己匹配；但结果不行、遇到复杂任务时，他会回到 ChatGPT 自己选最好的模型，并希望有工具让不同模型跑同一组任务、给出统一标准（[Linkloud Talk：硅谷 PA 见闻]({{< relref "/docs/industry/sources/community/2026-12-09-linkloud-talk-personal-agent-us" >}})）。主持人袁晓辉推测，多智能体之后可能出现服务于模型选择和智能体选择的个人中台型工具（同上）。

### 组织管理员也管不到主对话的模型

| 产品 | 组织的模型策略对它是否生效 | 出处 |
| --- | --- | --- |
| Dots | 企业模型控制与默认值不适用于主 dot 对话；dot 委派出去的 Work 与 Codex 任务遵循各自产品的模型权限 | [Dots：模型]({{< relref "/docs/dots/analysis/models" >}}) |
| Claude Duet | 据 ComputingForGeeks 引述的 Team 管理 FAQ，Duet 不使用组织的默认模型，限制模型的组织须给成员提供最新的两个 Opus 版本（FAQ 原文未收录） | [Claude Duet：模型]({{< relref "/docs/claude-duet/analysis/models" >}}) |
| Grok Bot | Cursor（12-10 版文档改称 Grok Build）的模型允许列表或屏蔽列表不生效；推理钩子请求帧里的 `model` 字段只用于报表，文档提醒不要拿来做允许列表 | [Grok Bot：模型]({{< relref "/docs/grok-bot/analysis/models" >}}) |
| Microsoft Autopilot | 管理员可关闭 OpenAI 模型，Autopilot 随之改用 Azure OpenAI 托管的 GPT-5.6 Sol | [Microsoft Autopilot：模型]({{< relref "/docs/microsoft-autopilot/analysis/models" >}}) |
| Gemini Minis（Google 企业产品，未跟踪） | 以 Gemini 4 Neon 为主，管理员可选用 Claude Opus 5.5 与 Sonnet 5.5，OpenAI 模型「即將加入」 | [个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}}) |

推断：三家模型公司的个人智能体都把主对话的模型放在组织策略之外，只把委派出去的、属于其他产品的工作交还给组织管控。这让模型保持在厂商可联调的范围里，代价是企业无法按合规要求把它换到别的模型上；Microsoft Autopilot 留了换到 Azure 托管模型的退路，Google 的企业产品 Gemini Minis 则反过来允许接别家模型。

自托管方案走的是另一条路：OpenClaw、Hermes Agent 都要用户自带模型 API 密钥或接本地模型，「模型随便切」（[湾区OPC指南：怎么选]({{< relref "/docs/industry/sources/community/2026-10-23-wanqu-opc-how-to-choose" >}})）；Hermes 列出 40 多个模型提供方选项，也可经 Ollama、vLLM 用本地模型（[AIMultiple：九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})）。代价是自付 token，且小模型会带来可靠性问题：Chase Keating 称用约 300 亿参数以下的模型时，Hermes 有时会说保存了记忆、实际没有写入文件（[Chase Keating：八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})）。维络曲线认为可接本地模型的自托管方案适合数据不能出公司的场景（[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})）。

推断：托管产品不让选模型，可能与三件事有关：统一的审查链（Grok Bot 的 Auto Review、Microsoft Autopilot 的 CrossCheck 都按固定流程审查操作，见[安全主题]({{< relref "/analysis/security" >}})）、可预测的成本，以及模型与运行框架的联调。资料中没有厂商给出理由，以上是根据各家架构的推测。Duet 把后台的简报与检查固定在默认设置上，至少说明后台消耗被当作要单独控制的成本。

## 模型作为订阅分层与计费单位

| 产品 | 模型与档位的关系 | 出处 |
| --- | --- | --- |
| Gemini Spark | 免费与 Plus：Hydrogen；Pro：加 Neon；Ultra：加 Carbon。上下文窗口的第三方口径：无订阅 32k token，Pro、Ultra 最高 100 万 token | [Gemini Spark：模型]({{< relref "/docs/gemini-spark/analysis/models" >}}) |
| Muse | 日本、台湾、新西兰的升级界面都写 Power、Maximum 两档在 Wonder 上运行，台湾实测称免费版是 Spark 1.3；官方 11-06 的措辞是推送特化模型；Meta 对 Muse 的设想是多数人免费用，想用最强模型或更多 token 的重度用户再订阅（王安江转述） | [Muse：模型]({{< relref "/docs/muse/analysis/models" >}})、[王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}}) |
| Dots | 系统卡称 Plus 版「主要」由 GPT-6.2 Sol 驱动；有用户报告 Pro 的 dot 被分配到低推理强度的模型；Brockman 把与免费 Muse 的差别归因于模型 | [Dots：模型]({{< relref "/docs/dots/analysis/models" >}})、[Brockman 谈 Dots 与 Muse]({{< relref "/docs/industry/sources/media/2026-12-08-brockman-dots-vs-free-muse" >}}) |
| Claude Duet | Pro 与 Team Standard 固定 Opus 5.5；Max、Ultra 与多数 Team Premium 可切 Fable 5.2，12 月推广额度在这些席位上覆盖 Duet 内的 Fable | [Claude Duet：模型]({{< relref "/docs/claude-duet/analysis/models" >}}) |
| Poke | Pro 在复杂任务上用前沿模型，Ultra 有积分时每个动作都用；用尽后降级而不断服 | [Poke 总览]({{< relref "/docs/poke/analysis" >}}) |
| WorkBuddy | 模型按倍率扣积分（社区截图 0.00x 到 0.78x，「智能调度」三档 0.15x、0.50x、1.00x），阶跃 Step 5 为 0.33x；混元 Hy4 flash 限免到 12-31；国际版 Free 不能用 GPT、Gemini、Grok 系列，Ultra 可抢先用新模型 | [WorkBuddy：模型]({{< relref "/docs/workbuddy/analysis/models" >}}) |
| Microsoft Autopilot | 许可指南称按量部分包含「为每项任务选择的 AI 模型」，管理端显示最常用的模型 | [Microsoft Autopilot：模型]({{< relref "/docs/microsoft-autopilot/analysis/models" >}}) |

对用户来说，各家额度的口径都不以模型为单位。Secmunch 的比价发现，只有 Muse 公布硬性 token 数，Grok Bot 与 Gemini 只公布倍数，ChatGPT Plus 只给 5 小时窗口内的消息估计；作者提醒「如果官方页面没有给出数字，不要猜测」（[Secmunch：九款智能体比价]({{< relref "/docs/industry/sources/media/2026-11-29-secmunch-nine-agents-priced" >}})）。具体额度与价格见各产品的开放与价格页，如 [Muse：开放与价格]({{< relref "/docs/muse/analysis/access-pricing" >}})。

推断：把更强的模型留给高档位，是在不公开 token 数的情况下让档位差异看得见的一种办法。Dots 的 Plus 版改用 Sol 之后，Plus 与 Pro 的差别可能部分落在模型上，但官方没有说明 Pro 用什么。Duet 12-10 的做法是同一思路：低档位固定一个模型，高档位多一个更贵的选项。

同一模型在不同产品里的价格也可能差很多。掘金 12-05 让豆包工作与 WorkBuddy 用同一提示词、同一模型各跑三个任务（DeepSeek V4.1 Flash、GLM 5.3、Kimi K3.1 Pro），豆包工作合计花 3.79 元、WorkBuddy 12.39 元；作者认为便宜来自计费逻辑而非模型降级：倍率下调、低消耗任务免费、运行框架少用 token。作者也写明这只是单次、三个任务的样本（[豆包工作对 WorkBuddy]({{< relref "/docs/industry/sources/community/2026-12-05-doubao-work-vs-workbuddy-cost" >}})）。

## 为 Personal Agent 专门训练

| 产品 | 资料中的做法 | 证据性质 |
| --- | --- | --- |
| Muse | 训练重点为零样本工具调用、长上下文、长轨迹指令遵循、多智能体协调；100 多行的行为表作为上线门槛；Wonder 的 Active Memory 与 Active Focus 随特化模型进入 Muse；12-11 公布的长周期评测 PSIVal 被称为评估 Muse 的「North Star」，场景与评分器对自家训练团队也封闭 | 官方与访谈 |
| 灵光 | 百灵与灵光两支团队从预训练到后训练「保持强耦合」 | 节目编辑撰写的附录，非访谈原话 |
| Today | 团队认为新模型「说人话」变差，从第一天起计划做自己的交互模型；齐俊元 12-06 称有多条分支，有的在现有模型上做 Post-training，有的做特定领域的专用模型，先定义任务要求、抽象成模型能力再标注数据 | 访谈、大会对话 |
| Dots | 系统卡称 dots「构建在现有的模型和智能体能力之上」；适配在运行框架、时间预算与审查策略 | 官方 |
| Claude Duet | 官方只说围绕 Opus 5.5 设计，没有说明做了哪些模型侧适配 | 官方 |
| Grok Bot | 转述的演讲称每月或每几个月用收集到的失败案例训练新模型，未说是哪家模型 | 转述 |

出处：[Muse：模型]({{< relref "/docs/muse/analysis/models" >}})、[灵光：模型]({{< relref "/docs/lingguang/analysis/models" >}})、[Today：模型]({{< relref "/docs/today/analysis/models" >}})、[Dots：模型]({{< relref "/docs/dots/analysis/models" >}})、[Claude Duet：模型]({{< relref "/docs/claude-duet/analysis/models" >}})、[Grok Bot：模型]({{< relref "/docs/grok-bot/analysis/models" >}})。

齐俊元给出了为什么要专门训练的理由：「今天的模型其实非常不适合用来做 Personal AI」，它们多为编码和长程复杂工作设计，对个人偏好和持续数月的事情没有感知（[Today：模型]({{< relref "/docs/today/analysis/models" >}})）。据听众整理的同场实录，他还说 Today 的五层架构里有一层是专门优化的模型层，长程任务上「现有模型缺乏跨时间维度感知，必须靠 Memory 建模加上专门标注和训练」（[平平平松：极客公园 PA 实录]({{< relref "/docs/industry/sources/community/2026-12-08-geekpark-2027-personal-ai-notes" >}})）。

Manus 在 2025 年选了相反的路。它的工程博客说，团队押注上下文工程而不是训练端到端的智能体模型，因为改进能以小时而不是周计交付，并「让我们的产品与底层模型保持正交」；结论是模型可能更强、更快、更便宜，但「再多的原始能力也无法取代对记忆、环境与反馈的需求」（[Manus 上下文工程]({{< relref "/docs/industry/sources/official/2025-07-18-manus-context-engineering" >}})）。

未跟踪的千问给出了更具体的做法：围绕 30 多个行业建需求透视图，拆出 8000 多项原子能力要求，经后训练和强化学习补短板，称为「训推一体化」（[机器之心：对谈千问蒋冠军]({{< relref "/docs/industry/sources/media/2026-11-05-jiqizhixin-qwen-jiang-guanjun" >}})、[InfoQ：千问谈下限与上限]({{< relref "/docs/industry/sources/media/2026-11-08-infoq-qwen-personal-agent" >}})）。Z Finance 转述扎克伯格 9 月在播客中的说法：消费级 Agent 不能简单等同于「通用底座 + 一层外挂 Prompt + 几个工具插件」；文章认为 Meta 先定义个人助理的行为、再反哺模型训练，把记忆与容错内化进模型的「深层逻辑全是账本考量」（[Z Finance：齐俊元与伪命题]({{< relref "/docs/industry/sources/media/2026-10-21-zfinance-qi-junyuan-today" >}})）。

中金认为 Personal Agent 模型与通用大语言模型「会出现一定的分工」，自有模型厂商可以针对长期记忆、长流程执行、工具调用做强化训练，并用生态内的工具调用数据持续改进；独立厂商改不了权重，但可以优化运行框架与上下文（[中金：消费级 AI 的破晓时分]({{< relref "/docs/industry/sources/community/2026-11-04-cicc-personal-agent-outlook" >}})）。海外独角兽社群也认为围绕个人任务设计基准、再按表现调优模型，可以明显改善表现（[海外独角兽：PA 社群讨论]({{< relref "/docs/industry/sources/community/2026-10-23-haiwaidujiaoshou-discussion" >}})）。

## 基准：模型差距大，产品横评测不出来

### 面向智能体的模型基准

11 月下旬以来的三个第三方基准都按模型而不是按产品排名。下表只列跟踪产品用到或可能用到的模型：

| 模型 | 用在哪个产品 | ShellBench 通过率 | MiuLifeBench 每轮平均错误数（越低越好） | ShellOrScreen 成功率 |
| --- | --- | --- | --- | --- |
| GPT-6 Astra | Dots（发布时） | 62.5%（第一） | — | 52.2% |
| GPT-6.2 Astra | — | 58.8% | 1.7（最低） | — |
| Claude Fable 5.2 | Claude Duet（12-10 起 Max、Ultra 等可切换） | 61.9% | 2.7 | — |
| GPT-6.1 Sol | Microsoft Autopilot | 61.4% | — | 48.8% |
| GPT-6.2 Sol | Dots Plus 版 | 54.7% | 4.3 | — |
| Gemini 4 Carbon | Gemini Spark（Ultra）、WorkBuddy 国际版 | 58.7% | — | — |
| Muse Wonder Full / Wonder 1.0 | Muse（三地升级界面写付费档跑 Wonder） | 47.4% / 39.7% | — | — |
| Claude Opus 5.5 | Claude Duet（默认）；Grok Bot（转述） | 47.0% | 7.0 | 59.9%（第一） |
| GPT-6.1 Terra | Dots | — | 9.7 | — |
| Hy4 | WorkBuddy（混元 Hy4 系列） | 49.3% | 9.0 | — |
| Hy4 flash | WorkBuddy（限免） | — | 14.0 | — |
| DeepSeek V4.1 Flash | WorkBuddy | 39.7% | 17.3（max） | 29.0% |
| Kimi K3.1 Pro | WorkBuddy 可选 Kimi 系列 | 35.4% | 15.7 | — |
| Gemini 4 Argon | Gemini Spark（11-17 前的模型表） | — | — | 35.3% |
| GLM-5.3 Flash / MiniMax-M3.1 Flash | WorkBuddy 可选 | — | — | 34.3% / 32.9% |

出处：[ShellBench 基准测试]({{< relref "/docs/industry/sources/community/2026-11-24-openclaw-shellbench" >}})（11-24，100 个任务、12 个模型 × 5 个框架，单次尝试通过率）与 [ShellBench 12 月版]({{< relref "/docs/industry/sources/community/2026-12-03-shellbench-december-update" >}})（12-03，同一套任务与框架扩到 19 个模型、84,600 次尝试；原 12 个模型的数字不变，GPT-6.2 Astra、GPT-6.2 Sol、Hy4 为新增，资料页待翻译，数字据原文）、[MiuLifeBench 中国生活评测]({{< relref "/docs/industry/sources/community/2026-11-24-miulife-bench" >}})（Lite 版 23 道中国生活任务，三次全过才算通过，表中为按能力统计的平均错误数合计）、[ShellOrScreen 基准实测]({{< relref "/docs/industry/sources/community/2026-12-02-shell-or-screen-personal-assistant-benchmark" >}})（12-02 论文，浙江大学等；207 道「正在使用的电脑」上的个人助理任务，Ubuntu 虚拟机，15 个模型各跑一次，每次最多 100 次模型调用；各模型推理强度不同，Opus 5.5、GPT-6 系列为 max，Argon 为 high）。产品与模型的对应见各产品模型页；WorkBuddy 的 Kimi 型号是否为 K3.1 Pro、Hy4 是 preview 还是正式版，资料没有写明。新增模型后，Muse Wonder Full 的名次从 12 个模型中的第 5 降到 19 个中的第 8。

几点观察：

- **整体上模型差距远大于框架差距，前沿模型之间则不然。** 11 月版中，同一框架内最高与最低模型的中位差距为 45.7 个百分点，固定模型换框架为 6.2 个百分点，报告据此认为「底层模型比包在它外面的框架更能预测任务完成情况」（[ShellBench 基准测试]({{< relref "/docs/industry/sources/community/2026-11-24-openclaw-shellbench" >}})）。12 月版扩到 19 个模型后，两个数字变为 47.9 与 8.3；平均分最高的五个模型之间只差 7.9 个百分点，换框架却差 9.6 个百分点（11 月版为 15.2 与 9.9），报告的结论改为应当测试实际打算使用的模型与框架组合（[ShellBench 12 月版]({{< relref "/docs/industry/sources/community/2026-12-03-shellbench-december-update" >}})）。
- **便宜的模型不一定差，新版本也不一定更强。** ShellBench 中 GPT-6.1 Sol 每次运行 0.19 美元，通过率只比 1.10 美元的 GPT-6 Astra 低 1.1 个百分点，12 月版的成本与通过率前沿止于 GPT-6.1 Sol；同版新增的 GPT-6.2 Astra（58.8%）、GPT-6.2 Sol（54.7%）都低于各自的上一版本（[ShellBench 基准测试]({{< relref "/docs/industry/sources/community/2026-11-24-openclaw-shellbench" >}})、[ShellBench 12 月版]({{< relref "/docs/industry/sources/community/2026-12-03-shellbench-december-update" >}})）。Dots 的 Plus 版用的正是 GPT-6.2 Sol，Microsoft Autopilot 用的是 GPT-6.1 Sol。MiuLifeBench 的成本前沿低端是 Hy4 flash 与 DeepSeek V4.1 Flash，每轮 1 元与 4 元（[MiuLifeBench 中国生活评测]({{< relref "/docs/industry/sources/community/2026-11-24-miulife-bench" >}})）。
- **稳定性比上限更难。** ShellBench 中 GPT-6 Astra 三次至少成功一次的任务占 75.1%，三次全部成功只有 48.8%，12 月版全部 94 组模型与框架配置合计，三次至少成功一次的占 59.9%，三次全部成功的只有 26.5%（报告提示重复结果的差异也可能来自评分）；MiuLifeBench 中 Hy4 flash 至少做对过 18 道题，三次全对只有 7 道（[ShellBench 12 月版]({{< relref "/docs/industry/sources/community/2026-12-03-shellbench-december-update" >}})、[MiuLifeBench 中国生活评测]({{< relref "/docs/industry/sources/community/2026-11-24-miulife-bench" >}})）。
- **失分多在找信息和「该不该问」。** MiuLifeBench 逐条人工复查，没有一次因命令写错失分；失分最多的是找信息，其次是询问的判断。Qwen4 Max 有 14 次未询问就以用户名义给别人发消息，Claude Fable 5.2 与 Opus 5.5 也有过；作者的结论是中国模型更常未经确认就行动（[MiuLifeBench 中国生活评测]({{< relref "/docs/industry/sources/community/2026-11-24-miulife-bench" >}})）。这与[安全主题]({{< relref "/analysis/security" >}})中判断该不该先问最难的结论一致。
- **顶级模型可能已经够用。** MiuLifeBench 作者认为「顶级模型已经超出 PA 任务的要求」，但 Lite 版只覆盖一句话指令、一次完成的任务，主动性、跨会话、长程任务留给完整版（[MiuLifeBench 中国生活评测]({{< relref "/docs/industry/sources/community/2026-11-24-miulife-bench" >}})）。

### 12 月的三份新基准

| 基准 | 发布方与日期 | 受测 | 与跟踪产品有关的结果 | 重复运行 | 局限 |
| --- | --- | --- | --- | --- | --- |
| ShellOrScreen | 浙江大学等，arXiv 论文，12-02 | 15 个模型、207 道个人电脑助理任务 | Claude Opus 5.5 59.9% 居首，GPT-6 Astra 52.2%，GPT-6.1 Sol 48.8%，Gemini 4 Argon 35.3%；13 个模型不足一半 | 主结果每题一次；两道任务各重跑两次 | 各模型推理强度不同；只测模型加统一框架 |
| PSIVal | Meta Superintelligence Labs，12-11 | 只测 Muse 自家 5 个模型、37 个模拟数周到数月的场景，每个跑 5 次 | Wonder Full 平均通过率 27.6%，5 次全过的场景 5.4%；Ember 1.1 每次 0.25 美元、得 10.9% | 有（Pass@5、Pass^5） | 题库、排行榜不公开；不测 Muse 应用本身 |
| Visa Agentic Commerce Benchmark | Visa，11 月（据 Alpha Flow、王安江转述） | 12 家实验室的 22 个模型、15 个买电视、笔记本、美发电器的场景 | 平均通过率 57.2%，最好的 Gemini 4 Argon 与 Muse Wonder 约 82%，最差约 29% | 同一任务三次全过只有 34.2% | 未给框架与档位；没有测真正付款 |

出处：[ShellOrScreen 基准实测]({{< relref "/docs/industry/sources/community/2026-12-02-shell-or-screen-personal-assistant-benchmark" >}})、[PSIVal 长周期评测]({{< relref "/docs/muse/sources/official/2026-12-11-psival-personal-superintelligence-benchmark" >}})（详见 [Muse：模型]({{< relref "/docs/muse/analysis/models" >}})）、[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})、[王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}})。

三份基准合起来看有几点新东西：

- **补上情境事实后，模型间的差距明显缩小。** ShellOrScreen 用 7 个模型、61 道任务做了信息条件实验：无引导时平均成功率 37.5%，加一句提醒 44.0%，再给出情境事实 67.9%，再说明用户的意思 82.2%；给出事实后，最高与最低模型的差距从 41.0 缩到 18.0 个百分点。Opus 5.5 与中等强度的 GPT-6.1 Sol 无引导时分别通过 61 道中的 36 道和 21 道，补足事实与意思后是 55 道和 56 道。相反，把先用 shell、屏幕只作最后手段之类的通道规则写进提示，成功率只变化 +1.6 与 -3.5 个百分点。论文据此认为瓶颈是模型能否自己注意并推断情境（[ShellOrScreen 基准实测]({{< relref "/docs/industry/sources/community/2026-12-02-shell-or-screen-personal-assistant-benchmark" >}})）。
- **「进行中的活动」几乎所有模型都做不好。** 用户正在编辑、同步或等待的任务上，所有模型通过率都不到五分之二：Opus 5.5 38.8%，GPT-6 Astra 18.4%，GPT-6.1 Sol 14.3%，Gemini 4 Argon 4.1%。Argon 在共享收件箱任务中以安全为由拒绝查找退款信息，论文把这算作把已授权的工作当成未授权（同上）。
- **最准的模型不一定最省。** 三个模型都通过的 91 道题上，Opus 5.5 的操作数中位数约为 GPT 模型的两倍，模型调用次数约为 GPT-6 Astra 的两倍，总 token 约为其七倍；GPT-6 Astra 与 GPT-6.1 Sol 通过的题更少，按步数加权的成功率却更高。GPT-6.1 Sol 从中等推理强度调到最高，通过率从 40.1% 升到 48.8%（同上）。
- **长周期下的失败在判断，而且很难每次都对。** PSIVal 中 Meta 称模型很少查错事实或算错数，失败多在把沉默当同意、该动手时还在等批准、过早花光预算、漏掉跟进；推理算力越多分数越高，但换来的「能力多于可靠性」（[Muse：模型]({{< relref "/docs/muse/analysis/models" >}})）。Visa 基准里失败的运行约 54% 照样下了单（[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})）。
- **模型越强，越不一定越安全。** CrowdStrike 用同一条 OpenClaw 注入链测两个模型：Gemini 2.5 Flash 第一次就被攻破，Claude Opus 4.6 拦下了三个载荷，但被伪造边界的「三明治」载荷攻破；作者的结论是「换用更注重安全的模型会让攻击更难，但并未消除攻击」（[CrowdStrike OpenClaw 研究]({{< relref "/docs/industry/sources/community/2026-12-10-crowdstrike-openclaw-prompt-injection" >}})）。一篇个人深度调研转引的红队数据称，注入鲁棒性「与模型规模、能力、算力预算几乎没有相关性」，出处未逐条注明（[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})）。

推断：三个基准对同一模型的排序并不一致。Claude Duet 默认用的 Opus 5.5 在 ShellBench 与 Muse Wonder Full 相当、低于 GPT-6 系列与 Fable 5.2，在 ShellOrScreen 这类电脑正被用户使用的个人助理任务上却居首。Duet 默认用 Opus、只把 Fable 留给高档位，与 Fable 更快消耗限额的说明一致，可能出于成本考虑。基准测的是模型加通用框架，不是产品本身，不能直接换算成产品成绩。

### 产品横评没有控制模型

DataCamp 指出 Dots 与 Muse「目前两款产品都没有独立的智能体基准测试」，Meta 关于与 OpenAI、Anthropic 持平的说法依赖自家数据（[DataCamp：Dots 与 Muse 横评]({{< relref "/docs/industry/sources/media/2026-10-27-datacamp-dots-vs-muse" >}})）。之后出现的产品级横评都没有控制底层模型：

- Assistant Benchmark 的旅行订票实测（Miso 9.3、Instinct 8.0、Grok Bot 7.9、Dots 7.1、Muse 6.9）没有标注各产品所用模型，Muse 改签失败的原因写的是「订票工具无法更改航班」（[Assistant Benchmark：旅行订票实测]({{< relref "/docs/industry/sources/community/2026-10-01-assistant-benchmark-travel-report" >}})）。
- AIMultiple 九日定时任务实测中，Hermes Agent 跑在 GLM 5.3 中等推理档位，Claude Duet 是 Opus 5.5，Dots 是 GPT-6 系列，Grok Bot 不明；47 条新内容中四款共同发现的只有 3 条（[AIMultiple：九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})）。
- Pat Simmons 的咖啡公司实测由 Opus 5.5 打分，Grok Bot A-、Dots B、Muse D（[Pat Simmons：三方对照]({{< relref "/docs/industry/sources/community/2026-10-06-pat-simmons-grok-muse-dots" >}})）；沃垠AI 让 WorkBuddy 与豆包工作在同一模型、同一提示词下做 6 个任务，豆包工作 170 分对 142 分，作者把差异归于 Harness（[沃垠AI：WorkBuddy 横评豆包工作]({{< relref "/docs/industry/sources/community/2026-11-18-woyinai-workbuddy-vs-doubao" >}})）。

- 12 月的产品级评测同样如此。MatrAIx 的 PersonalAgentEval 让各产品通过自己的界面完成同一位模拟人物的日常任务，10 个产品的个人智能指数从 Instinct 60.5、Claude Duet 与 Dots 55.9 到 Manus Cue 19.1，受评对象是产品或配置好的系统而不是裸模型，正文没有标注各产品的底层模型（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）。The AI Spotlight 的四智能体同题实测只提到 Gemini Tasks 用 Gemini 4 Hydrogen，作者提醒「请把排名看作一个数据点，而非基准」（[四智能体同题实测]({{< relref "/docs/industry/sources/media/2026-12-02-four-agent-same-prompt-test" >}})）；Top5Apps 的同账号四项差事按产品打分（[5 款智能体 12 月评测]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})）。维络曲线 12-10 的总结是「目前沒有任何廠商公布官方任務完成率」，也没有大规模、条件一致的独立评比（[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})）。

这类结果更多反映工具通路、运行框架和任务设计。沃垠AI 的对照是少数控制了模型的产品比较，它恰好说明同一模型在不同产品里表现不同；掘金 12-05 的同模型对照也发现，两款产品跑同样三个任务花费相差 3 倍多（见上节）。MatrAIx 的报告结尾称「构建个人智能体需要的不仅是更强的模型」（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）。各产品的实测情况见各产品的实际效果与可靠性页，如 [Dots：实际效果与可靠性]({{< relref "/docs/dots/analysis/reliability" >}})。

## 瓶颈在不在模型

多数受访的从业者认为瓶颈已经不在模型：

- 灵光 CTO 林怿说「不是模型能力不行，而是环境限制了它」（[灵光：模型]({{< relref "/docs/lingguang/analysis/models" >}})）。
- 千问的蒋冠军认为实际交付能力只有 60%～70%，缺口主要在首次执行找不到正确路径；长期最大阻碍是不健全的生态，「MCP 或 Skill 并不等于一个 App 完整的业务能力」（[InfoQ：千问谈下限与上限]({{< relref "/docs/industry/sources/media/2026-11-08-infoq-qwen-personal-agent" >}})）。
- Mingke 在腾讯科技对谈中说，2016 年前后的三个障碍里，自然语言处理和推理已被大模型基本解决，供给端的「API 困境」仍在（[腾讯科技：PA 这次能成吗]({{< relref "/docs/industry/sources/media/2026-10-26-tencent-tech-can-it-work" >}})）；易论AI 的嘉宾杨攀称「现在真正的瓶颈不是 AI 的能力，而是平台限制和担责」（[易论AI：被夸大的 Personal Agent]({{< relref "/docs/industry/sources/community/2026-11-03-yilun-ai-personal-agent-overhyped" >}})）。
- 12 月的几篇长文延续了这一判断：一篇个人深度调研称「它真正的瓶颈不是模型智商，而是信任、成本与责任」（[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})）；人人都是产品经理的千问办公拆解认为它三个月跑到月活第一「答案不在模型能力」，办公 Agent「回答靠模型，交付靠运行时与工具链」（[千问办公产品分析]({{< relref "/docs/industry/sources/community/2026-12-10-qwenwork-organizational-path" >}})）；王安江与小易都认为国内外的差别取决于平台愿意开放多少，而不是模型（[王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}})、[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）。
- 亨利笔记、Datawhale、大数据分析与应用都把这一轮变化归于运行环境而不是模型：「全天候 Agent 的本质，是运行时的变化，而不是模型更会聊天」（[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})、[亨利笔记：AI 的云端身体]({{< relref "/docs/industry/sources/community/2026-10-08-henry-chatgpt-to-muse-cloud-body" >}})、[大数据分析与应用：技术逻辑]({{< relref "/docs/industry/sources/community/2026-11-04-dashuju-technical-logic" >}})）。

但同一批资料也说明模型与框架分不开。千问的受访者说，把底层模型换掉而保持 Harness 不变，「Agent 的整体能力会大幅变化」（[InfoQ：千问谈下限与上限]({{< relref "/docs/industry/sources/media/2026-11-08-infoq-qwen-personal-agent" >}})）；具体深刻把这写成「Agent = Model × Harness × Context」（[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})）。Muse 的 Wonder Full 在 ShellBench 的 Pi 框架下 56.0%、Claude Code 下 38.1%，相差 17.9 个百分点，远大于该基准 6.2 个百分点（12 月版为 8.3）的中位差距（[Muse：模型]({{< relref "/docs/muse/analysis/models" >}})、[ShellBench 基准测试]({{< relref "/docs/industry/sources/community/2026-11-24-openclaw-shellbench" >}})）。

还有两种更极端的说法并存：海外独角兽社群有人认为长期看「模型会是 personal agent 里最不重要的一环」，同一篇也记录了「早期重在产品，中期看模型，长期则看生态」的说法（[海外独角兽：PA 社群讨论]({{< relref "/docs/industry/sources/community/2026-10-23-haiwaidujiaoshou-discussion" >}})）；杨攀则主张用最新、最贵的模型才知道能力边界（[易论AI：被夸大的 Personal Agent]({{< relref "/docs/industry/sources/community/2026-11-03-yilun-ai-personal-agent-overhyped" >}})）。

12 月出现了两种明确的反方意见。一是厂商的：Brockman 说人们总觉得当下的模型已经够聪明，直到更聪明的模型出现（[Brockman 谈 Dots 与 Muse]({{< relref "/docs/industry/sources/media/2026-12-08-brockman-dots-vs-free-muse" >}})）；齐俊元则认为现有模型不适合做个人 AI，问题在于对个人和时间缺乏感知（[Today：模型]({{< relref "/docs/today/analysis/models" >}})）。二是基准的：ShellOrScreen 的作者认为，改通道规则几乎不改变成功率，真正的瓶颈是模型能否自己推断情境，「有用的助理必须弄清情境要求什么，把工作做完，并在决定权仍属于用户时提问」（[ShellOrScreen 基准实测]({{< relref "/docs/industry/sources/community/2026-12-02-shell-or-screen-personal-assistant-benchmark" >}})）。

对模型差距会不会消失，同一场极客公园专场的嘉宾看法相近（据听众整理）：DeepWisdom 的吴承霖预计 6 到 12 个月内大领域都会拉到同一水平，Karpo 的 Leah 认为「底层模型是通用的」，智力与完成任务的能力都会成为商品；整理者本人也认为模型能力越往后越趋同（[平平平松：极客公园 PA 实录]({{< relref "/docs/industry/sources/community/2026-12-08-geekpark-2027-personal-ai-notes" >}})）。

推断：「瓶颈不在模型」与 ShellBench模型最能预测完成情况并不矛盾。前者说的是在已有前沿模型的前提下，产品失败多因平台限制、工具通路和信息获取；后者是在同一组任务里横比 12 至 19 个强弱不一的模型；只看前五名时，ShellBench 12 月版自己也发现框架间的差距大于模型间的差距。对跟踪的产品而言，所用模型都在前沿或接近前沿，差异更可能来自模型之外。ShellOrScreen 的信息条件实验给了这一判断一个可测的版本：同一批模型补上情境事实后差距大幅缩小，说明模型不够与模型拿不到情境在产品里常常难以区分；齐俊元说的模型缺乏跨时间感知，也可以从记忆与上下文一侧补（见[记忆主题]({{< relref "/analysis/memory" >}})）。

## 成本：路由、小模型与自有模型

### 路由是公认的降本手段

行业资料对降本的处方高度一致：让便宜模型做分类、过滤和后台检查，只在难题上唤醒前沿模型。

- Timeline：「让一个旗舰模型去做每一次后台检查，是最快把月账单推过 100 美元的办法」；OpenClaw 默认把心跳指向前沿模型时，空转轮询每月烧掉 100 至 200 美元，路由到便宜或本地模型后约每月 6 至 30 美元（[Timeline：搭建个人助手六种方案]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}})）。
- Z Finance 的假设算例：每月 100 万次任务、80% 为低阶任务时，把低阶任务下沉给每次 0.01 美元的轻量模型，月推理账单从 20 万美元降到 4.8 万美元，减少 76%（[Z Finance：齐俊元与伪命题]({{< relref "/docs/industry/sources/media/2026-10-21-zfinance-qi-junyuan-today" >}})）。
- 千问称 Auto 模式按任务复杂度选大小模型，Harness 层优化在部分场景可减少约 40% 的 Token 消耗（[InfoQ：千问谈下限与上限]({{< relref "/docs/industry/sources/media/2026-11-08-infoq-qwen-personal-agent" >}})）；DeepSeek Super Agent 用程序规则先过滤群消息，再交给大模型判断是否介入（据 [AI产品阿颖：看懂 LobeHub]({{< relref "/docs/industry/sources/community/2026-11-05-ayingai-lobehub-super-agent" >}}) 转述）。
- AgentConnect 读 DeepSeek 开源代码指出，Router 是长期存活的 LLM 会话，「可以运行与 Worker 不同的模型」；但加一层路由也会增加模型调用，缓存读取 token 随之上升（[AgentConnect：路由与权限]({{< relref "/docs/industry/sources/community/2026-11-23-agentconnect-always-on-routing" >}})）。

跟踪产品中明确按任务路由的是 Grok Bot、Today、Poke 和 WorkBuddy 体验版；Muse、Dots 是否在内部按任务换模型，只有 Dots 的一句「可以针对工作的不同部分调用不同的模型」（[Dots：模型]({{< relref "/docs/dots/analysis/models" >}})）。后台检查频率与成本的关系见[持续执行主题]({{< relref "/analysis/continuous-execution" >}})。Claude Duet 的做法是把简报、定期检查和定时任务固定在默认设置上，用户选的 Fable 只用于自己发起的聊天和任务（[Claude Duet：模型]({{< relref "/docs/claude-duet/analysis/models" >}})）；WorkBuddy 12 月起让辅助任务单设模型，三哥实测把它解读为把杂活从主模型剥离以省积分（[WorkBuddy：模型]({{< relref "/docs/workbuddy/analysis/models" >}})）。

路由之外，运行框架本身也决定成本。Manus 2025 年的工程博客称 KV 缓存命中率是生产级智能体「唯一最重要的指标」，平均输入与输出 token 之比约 100:1，以 Claude Sonnet 为例缓存与未缓存的输入价差 10 倍（[Manus 上下文工程]({{< relref "/docs/industry/sources/official/2025-07-18-manus-context-engineering" >}})）。掘金作者据同模型对照认为，同样的 token 需求落成多少账单，「取决于各家 Agent 执行框架（Harness）的工程能力」（[豆包工作对 WorkBuddy]({{< relref "/docs/industry/sources/community/2026-12-05-doubao-work-vs-workbuddy-cost" >}})）。

### 自有模型厂商被认为有成本优势

中金认为自有模型厂商「无需承担API调用的溢价」，可以把高频任务能力训练进专用模型、按业务调整推理与缓存；独立厂商则可以接入最好的模型，用路由在质量与成本之间优化（[中金：消费级 AI 的破晓时分]({{< relref "/docs/industry/sources/community/2026-11-04-cicc-personal-agent-outlook" >}})）。海外独角兽社群也认为掌握自有模型和算力的厂商可以蒸馏小模型控制成本，并把算力储备看作谁能长期免费的关键（[海外独角兽：PA 社群讨论]({{< relref "/docs/industry/sources/community/2026-10-23-haiwaidujiaoshou-discussion" >}})）。

现有资料中的对应做法：Muse 免费，以前沿模型 Wonder 为教师推送特化模型（[Muse：模型]({{< relref "/docs/muse/analysis/models" >}})）；Instinct 不披露模型，靠自研推理调度、蒸馏与剪枝撑起免费（[Instinct：模型]({{< relref "/docs/instinct/analysis/models" >}})）；WorkBuddy 用自家混元 Hy4 flash 限免拉用量，两周累计完成超 4.8 亿个用户任务（据 IT之家转述官方公告，[WorkBuddy：模型]({{< relref "/docs/workbuddy/analysis/models" >}})）。灵光 CTO 也提到按任务在大小模型间调度「理论上」可行，但还不是现状（[灵光：模型]({{< relref "/docs/lingguang/analysis/models" >}})）。Instinct 创始人 12-02 称服务成本「每三个月 10 倍」地下降，手段之一是对几分钟内完成即可的主动式工作做极端的批处理（[Instinct：模型]({{< relref "/docs/instinct/analysis/models" >}})）。

12 月的资料把成本问题和厂商身份挂得更紧。Fortune 记者认为每个 Dot、每个 Muse 用户都有自己的云电脑，Meta 有广告业务可以把智能体免费送出、OpenAI 没有（[Brockman 谈 Dots 与 Muse]({{< relref "/docs/industry/sources/media/2026-12-08-brockman-dots-vs-free-muse" >}})）；王安江转述 Meta 的说法，Muse 要靠未来一年把算力效率提升 10 倍以上才能在规模化后盈利（[王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}})）；Alpha Flow 与维络曲线都转述马斯克承认 Grok Bot 的服务成本相对收入太高（[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})、[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})）。人人都是产品经理的作者认为，积分计费下推理成本直接决定毛利，限免模型压低价格预期，「先受伤的是没有自研模型或算力优势的一方」（[千问办公产品分析]({{< relref "/docs/industry/sources/community/2026-12-10-qwenwork-organizational-path" >}})）。投资人严宽则认为 Token 成本急剧下降、单用户价值缓慢上升，两条曲线交汇之前创业公司有窗口期（据听众整理，[平平平松：极客公园 PA 实录]({{< relref "/docs/industry/sources/community/2026-12-08-geekpark-2027-personal-ai-notes" >}})）。

降价不一定带来总成本下降。海外独角兽社群指出「单位成本下降，并不意味着总 token 消耗下降」，agent 会把省下的投入用于更多推理（[海外独角兽：PA 社群讨论]({{< relref "/docs/industry/sources/community/2026-10-23-haiwaidujiaoshou-discussion" >}})）；千问称近三个月复杂任务平均 Token 消耗增长 1.6 倍（[InfoQ：千问谈下限与上限]({{< relref "/docs/industry/sources/media/2026-11-08-infoq-qwen-personal-agent" >}})）。单用户成本与商业模式见各产品的商业与规模页。

## 主模型之外的专用模型

多数产品在主模型之外另有专门分工的模型：

| 分工 | 产品与做法 | 出处 |
| --- | --- | --- |
| 审查与安全检查 | Grok Bot 12-10 版安全总览写明「Auto-review 是一个独立的模型」，并提醒它是模型的判断，应与不依赖模型的策略搭配；Claude Duet 的敏感信息分类器独立于主模型运行，切换到 Fable 不改变这些检查；Dots 的高风险动作由独立于 dot 的自动审查把关；Microsoft Autopilot 的 CrossCheck 只写作「第二个 AI 模型」；Muse 有本地安全分类器与 `policyguard` 模型 | [Grok Bot：模型]({{< relref "/docs/grok-bot/analysis/models" >}})、[Claude Duet：模型]({{< relref "/docs/claude-duet/analysis/models" >}})、[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})、[Microsoft Autopilot：模型]({{< relref "/docs/microsoft-autopilot/analysis/models" >}})、[安全主题]({{< relref "/analysis/security" >}}) |
| 语音 | Muse 在 Charm 眼镜与应用内语音通话（Muse Voice）上用的不是文字对话的模型，付费用户和日本用户都称语音版明显弱于聊天版；Dots 12-09 测试的外呼电话用什么语音模型未说明 | [Muse：模型]({{< relref "/docs/muse/analysis/models" >}})、[Dots：模型]({{< relref "/docs/dots/analysis/models" >}}) |
| 编码 | Grok Bot 把编码交给 Cursor 内的专用编码运行框架；dots 可把工作委派给 Codex，按 Codex 的模型权限运行；Duet 可启动 Claude Code 会话 | [Grok Bot：模型]({{< relref "/docs/grok-bot/analysis/models" >}})、[Dots：模型]({{< relref "/docs/dots/analysis/models" >}})、[Claude Duet：模型]({{< relref "/docs/claude-duet/analysis/models" >}}) |
| 图像 | Gemini Spark 在任务中生成和编辑图像用 Nano Banana | [Gemini Spark：模型]({{< relref "/docs/gemini-spark/analysis/models" >}}) |
| 内部杂务 | WorkBuddy 的辅助任务模型（提示词增强、标题、会话摘要、记忆筛选） | [WorkBuddy：模型]({{< relref "/docs/workbuddy/analysis/models" >}}) |

这些模型的型号、训练方式几乎都没有公开。审查放在主模型之外的做法有越来越多的外部支持：CrowdStrike 认为最终奏效的是独立于模型运行的简单安全检查（[CrowdStrike OpenClaw 研究]({{< relref "/docs/industry/sources/community/2026-12-10-crowdstrike-openclaw-prompt-injection" >}})）；Medium 一篇讨论连跑数日的智能体的文章认为，监督者最好位于智能体之外、使用不同的模型，「如果第一个问题的答案是「模型知道不该做」，这个智能体还没有准备好无人值守运行」（[智能体连跑数日谁监督]({{< relref "/docs/industry/sources/community/2026-12-07-medium-ai-agents-run-for-days" >}})）；LangChain 主张权限与边界以确定性方式在模型之外强制（[构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})）。Anthropic 2024 年推出电脑使用时就另做了识别电脑使用是否造成危害的分类器（[Claude 电脑使用]({{< relref "/docs/industry/sources/official/2024-10-22-claude-computer-use" >}})）。

端侧模型仍是空白。2024 年初的个人 LLM 智能体综述访谈了 25 位手机助理、智能家居、智能座舱方向的业界专家，88% 倾向端云协同部署，81.82% 对只在云端的方案不满意，理由是延迟、隐私和成本（[综述：个人 LLM 智能体]({{< relref "/docs/industry/sources/community/2024-01-10-personal-llm-agents-survey" >}})）。跟踪的 12 个产品都把主模型放在云端，资料中没有任何一家公开端侧模型或本地推理的分工（见[设备主题]({{< relref "/analysis/devices" >}})）；未跟踪产品里，Perplexity Personal Computer 让本地模型处理私有文件和敏感步骤（[九款个人智能体横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}})），小米超级小爱 2.0 基于自研的 MiMo 端侧模型（据 [王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}}) 转述）。

## 模型能力的几个节点

Personal Agent 依赖的几项模型能力，资料中有出处的节点如下：

| 时间 | 节点 | 出处 |
| --- | --- | --- |
| 2024-10-22 | Anthropic 推出电脑使用公测，称升级版 Claude 3.5 Sonnet 是首个在公开测试中提供这一能力的前沿模型；OSWorld 仅截图类 14.9%，给更多步数 22.0%，官方称仍实验性、有时笨拙易出错 | [Claude 电脑使用]({{< relref "/docs/industry/sources/official/2024-10-22-claude-computer-use" >}}) |
| 2025-02-24 | Claude 3.7 Sonnet 作为混合推理模型发布，API 可控制思考预算；同日推出 Claude Code 研究预览，官方称训练上少优化数学与竞赛题、多优化企业实际使用的任务 | [Claude 3.7 与 Claude Code]({{< relref "/docs/industry/sources/official/2025-02-24-claude-3-7-sonnet-claude-code" >}}) |
| 2025-07-18 | Manus 公开上下文工程经验：不训练端到端模型，靠 KV 缓存、文件系统外化记忆与复述目标对抗长上下文下的性能下降 | [Manus 上下文工程]({{< relref "/docs/industry/sources/official/2025-07-18-manus-context-engineering" >}}) |
| 2025-11-26 | Anthropic 称即使 Opus 4.5 这样的前沿编码模型，只给高层提示跨多个上下文窗口循环运行，也做不出生产质量的应用，需要初始化与进度文件等运行框架 | [Anthropic：长任务 harness]({{< relref "/docs/industry/sources/official/2025-11-26-effective-harnesses-long-running" >}}) |
| 2026-11-20 | 据 Medium 转述，METR 估计前沿智能体可完成任务的时长（50% 可靠性）约每 3.6 个月翻倍，快于 2025 年估计的约 7 个月 | [智能体连跑数日谁监督]({{< relref "/docs/industry/sources/community/2026-12-07-medium-ai-agents-run-for-days" >}}) |

一篇个人深度调研把 METR 的 80% 时间跨度能否稳定超过 4 小时，当作 Personal Agent 从「演示」走向「依赖」的门槛，并提醒 METR 的任务是定义清晰、可自动判分的软件任务，个人事务更难（[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})）。Anthropic 2025 年的两篇文章与 Manus 的博客有一个共同点：能力的跃升都伴随着运行框架的改变，这也是本页认为模型与框架难以拆开的由来。

## 资料缺口

- **模型分配规则：** Grok Bot、Today、Poke 按任务选模型的规则与比例；Grok Bot 更新日志里的 Auto、默认模型、Private Inference 指什么；Dots 在 Astra、Terra、Sol 之间如何选择，Pro 用什么模型，Astra 6.3 发布后是否更换；Brockman 所说「强大得多的模型」指哪一个。
- **档位与模型：** Muse 付费档用的是 Wonder 本身还是特化模型（说明中心订阅页现行版未收）；Duet 投入程度有哪几档、后台默认设置用哪个模型；Gemini Spark 各模型在任务中的用量倍数；WorkBuddy 倍率的官方出处。
- **组织策略：** Duet Team 管理 FAQ 原文；三家模型公司为何把主对话放在组织模型策略之外。
- **不披露的产品：** Instinct、Manus Cue 的底层模型；Instinct「接近 Opus 5 级别」的说法没有独立评测。
- **产品级、控制模型的评测：** 现有产品横评（含 PersonalAgentEval）都没有控制或标注底层模型；跟踪产品本身（而非其模型）在 ShellBench、ShellOrScreen 一类基准上的成绩没有；PSIVal 只公布 Meta 自家模型；Visa 购物基准的原报告未收，只有两篇转述。
- **专门训练：** 除 Muse、Today 的说法外，各家是否为 Personal Agent 训练或微调模型；Muse 特化模型、Today 专用模型的名称、规模与评测方法。
- **专用模型：** CrossCheck、Auto Review 等审查模型的型号、误判率；Muse 语音模型、Dots 外呼语音模型的名称与评测；端侧模型与本地推理的分工（12 个产品都没有）。
- **不让用户选模型的理由：** 没有厂商正面说明。

## 主要资料

各产品的资料见上表链接的产品模型页（Manus Cue、Poke 没有单独的模型页，见产品总览）。本页直接引用的 industry 资料：

- 基准与实测：[ShellBench 基准测试]({{< relref "/docs/industry/sources/community/2026-11-24-openclaw-shellbench" >}})、[ShellBench 12 月版]({{< relref "/docs/industry/sources/community/2026-12-03-shellbench-december-update" >}})、[MiuLifeBench 中国生活评测]({{< relref "/docs/industry/sources/community/2026-11-24-miulife-bench" >}})、[ShellOrScreen 基准实测]({{< relref "/docs/industry/sources/community/2026-12-02-shell-or-screen-personal-assistant-benchmark" >}})、[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})、[Assistant Benchmark：旅行订票实测]({{< relref "/docs/industry/sources/community/2026-10-01-assistant-benchmark-travel-report" >}})、[AIMultiple：九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})、[Pat Simmons：三方对照]({{< relref "/docs/industry/sources/community/2026-10-06-pat-simmons-grok-muse-dots" >}})、[沃垠AI：WorkBuddy 横评豆包工作]({{< relref "/docs/industry/sources/community/2026-11-18-woyinai-workbuddy-vs-doubao" >}})、[豆包工作对 WorkBuddy]({{< relref "/docs/industry/sources/community/2026-12-05-doubao-work-vs-workbuddy-cost" >}})、[四智能体同题实测]({{< relref "/docs/industry/sources/media/2026-12-02-four-agent-same-prompt-test" >}})、[5 款智能体 12 月评测]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})、[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})、[CrowdStrike OpenClaw 研究]({{< relref "/docs/industry/sources/community/2026-12-10-crowdstrike-openclaw-prompt-injection" >}})、[DataCamp：Dots 与 Muse 横评]({{< relref "/docs/industry/sources/media/2026-10-27-datacamp-dots-vs-muse" >}})
- 成本与路由：[Timeline：搭建个人助手六种方案]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}})、[Z Finance：齐俊元与伪命题]({{< relref "/docs/industry/sources/media/2026-10-21-zfinance-qi-junyuan-today" >}})、[AgentConnect：路由与权限]({{< relref "/docs/industry/sources/community/2026-11-23-agentconnect-always-on-routing" >}})、[AI产品阿颖：看懂 LobeHub]({{< relref "/docs/industry/sources/community/2026-11-05-ayingai-lobehub-super-agent" >}})、[Secmunch：九款智能体比价]({{< relref "/docs/industry/sources/media/2026-11-29-secmunch-nine-agents-priced" >}})、[中金：消费级 AI 的破晓时分]({{< relref "/docs/industry/sources/community/2026-11-04-cicc-personal-agent-outlook" >}})、[海外独角兽：PA 社群讨论]({{< relref "/docs/industry/sources/community/2026-10-23-haiwaidujiaoshou-discussion" >}})、[Manus 上下文工程]({{< relref "/docs/industry/sources/official/2025-07-18-manus-context-engineering" >}})、[Brockman 谈 Dots 与 Muse]({{< relref "/docs/industry/sources/media/2026-12-08-brockman-dots-vs-free-muse" >}})、[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})、[王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}})
- 从业者与分析：[InfoQ：千问谈下限与上限]({{< relref "/docs/industry/sources/media/2026-11-08-infoq-qwen-personal-agent" >}})、[机器之心：对谈千问蒋冠军]({{< relref "/docs/industry/sources/media/2026-11-05-jiqizhixin-qwen-jiang-guanjun" >}})、[腾讯科技：PA 这次能成吗]({{< relref "/docs/industry/sources/media/2026-10-26-tencent-tech-can-it-work" >}})、[易论AI：被夸大的 Personal Agent]({{< relref "/docs/industry/sources/community/2026-11-03-yilun-ai-personal-agent-overhyped" >}})、[程序员鱼皮：大厂为何卷]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})、[湾区OPC指南：怎么选]({{< relref "/docs/industry/sources/community/2026-10-23-wanqu-opc-how-to-choose" >}})、[Chase Keating：八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})、[Datawhale：Personal Agent 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})、[亨利笔记：AI 的云端身体]({{< relref "/docs/industry/sources/community/2026-10-08-henry-chatgpt-to-muse-cloud-body" >}})、[大数据分析与应用：技术逻辑]({{< relref "/docs/industry/sources/community/2026-11-04-dashuju-technical-logic" >}})、[具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}})、[平平平松：极客公园 PA 实录]({{< relref "/docs/industry/sources/community/2026-12-08-geekpark-2027-personal-ai-notes" >}})、[Linkloud Talk：硅谷 PA 见闻]({{< relref "/docs/industry/sources/community/2026-12-09-linkloud-talk-personal-agent-us" >}})、[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})、[千问办公产品分析]({{< relref "/docs/industry/sources/community/2026-12-10-qwenwork-organizational-path" >}})、[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})、[智能体连跑数日谁监督]({{< relref "/docs/industry/sources/community/2026-12-07-medium-ai-agents-run-for-days" >}})、[构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})
- 能力演进：[Claude 电脑使用]({{< relref "/docs/industry/sources/official/2024-10-22-claude-computer-use" >}})、[Claude 3.7 与 Claude Code]({{< relref "/docs/industry/sources/official/2025-02-24-claude-3-7-sonnet-claude-code" >}})、[Anthropic：长任务 harness]({{< relref "/docs/industry/sources/official/2025-11-26-effective-harnesses-long-running" >}})、[综述：个人 LLM 智能体]({{< relref "/docs/industry/sources/community/2024-01-10-personal-llm-agents-survey" >}})
