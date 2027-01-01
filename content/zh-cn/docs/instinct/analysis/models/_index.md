---
title: "Instinct：模型"
linkTitle: "模型"
weight: 70
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  截至 2026-12-31，Instinct 没有披露底层模型，两家独立基准也未拿到模型编号；创始人称自研的混合推理与分发管线以远低于前沿模型 API 的成本接近 Opus 5 级别，这是免费策略的前提，未见独立验证。
---

## 概要

- 底层模型未披露：媒体实测、条款解读和第三方对照表都写「未说明」，隐私政策只提「第三方 AI 模型提供商」，智能体本身也拒绝回答。两家独立基准也没有拿到模型编号：Assistant Analysis 的运行日志里没有，公司只称「有一个核心模型」；Personal Agent Bench 称客户端上找不到任何线索。
- 创始人称核心壁垒是一套「综合效能极其逼近 Opus 5 级别」的混合推理与分发管线，成本远低于直接调用前沿模型 API。这是创始人自述，资料中没有独立评测。
- 降本靠调度而非单一模型：后台任务批处理、自研推理架构调度、端到端蒸馏与剪枝。创始人把这套做法与免费模式直接挂钩。
- 社区拆解推测回答模型「很可能是开源权重模型」；GeekWire 12-21 转述 The Information 称，夏末时它在很大程度上依赖开源模型。公司没有确认，具体型号仍不明。

## 底层模型没有披露

數位時代实测时写明官方「並未透露」所用模型，背后的技术细节不透明（[數位時代实测]({{< relref "/docs/instinct/sources/media/2026-10-02-instinct-hands-on-businessnext" >}})）。11-24 的条款解读文章称：隐私政策写明信息会与「第三方 AI 模型提供商」共享，但没有点名；作者用新账号直接问智能体，它回答不能披露内部模型、基础设施和硬件的身份（[免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}})）。Offhand 的五款对照表在 Instinct 的模型一栏写「未说明」，而 Muse、Dots、Duet 都列出了模型名（[五款智能体并排对照]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}})）。

两家第三方基准的结果相同。Assistant Analysis 9-19 的基准会话把底层模型一栏写为未记录，原话是「公司称有一个核心模型；运行日志中没有模型编号」（[Instinct 基准聚焦]({{< relref "/docs/instinct/sources/community/2026-09-23-instinct-assistant-analysis" >}})）。Personal Agent Bench 拆解一个实际账号后，把生产模型编号列为未能确定的事，「客户端上没有任何东西提到它」（[Instinct 拆解]({{< relref "/docs/instinct/sources/community/2026-10-27-instinct-teardown-personal-agent-bench" >}})）。该站给出的 40%、52%、43% 完成率，是在「为考试重建的产品运行时，其中一个模型被替换」的条件下测得，不反映 Instinct 生产模型的能力（[Instinct 拆解]({{< relref "/docs/instinct/sources/community/2026-10-27-instinct-teardown-personal-agent-bench" >}})）；Assistant Analysis 也注明其 79.3 分是端到端运行结果，「这不是模型排行榜分数」（[Instinct 基准聚焦]({{< relref "/docs/instinct/sources/community/2026-09-23-instinct-assistant-analysis" >}})）。

Supermemory 拆解记忆系统时推测，Instinct 的回答模型「很可能是开源权重模型」，负责画像生成和后台整理的模型未知（[Supermemory 拆解 Instinct 记忆]({{< relref "/docs/instinct/sources/community/2026-09-20-supermemory-instinct-memory-teardown" >}})）。这是社区推断。12 月有了一个方向一致的媒体说法：GeekWire 转述 The Information 的报道，称夏末时这家公司租用 AI 服务器，「在很大程度上依赖开源模型」（[GeekWire 解读 Amazon 交易]({{< relref "/docs/instinct/sources/media/2026-12-21-geekwire-amazon-deal" >}})）；这是当时的情况，没有点名模型，也不能说明 12 月仍是如此。

创始人 Noah Shinn 是 Reflexion 论文第一作者（NeurIPS 2023 收录），數位時代和潮涌AI 都提到这一背景（[數位時代实测]({{< relref "/docs/instinct/sources/media/2026-10-02-instinct-hands-on-businessnext" >}})、[潮涌AI：全球 Top15]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}})）；Personal Agent Bench 转引 Eesel 的指南，称他自述是 Sierra 最早的员工之一、智能体基准 Tau-bench 的合著者（[Instinct 拆解]({{< relref "/docs/instinct/sources/community/2026-10-27-instinct-teardown-personal-agent-bench" >}})）。资料没有把这些背景与产品当前用的模型联系起来。

## 创始人所说的混合推理管线

据 Z Finance 整理的 Colossus 访谈，创始人称「最核心的技术壁垒之一」是一套成本极低、「综合效能极其逼近 Opus 5 级别顶尖模型」的混合推理与分发管线，内部对抗评测和真实留存指标上都能以远低于直接调用前沿模型 API 的成本跑出接近顶级的表现（[Z Finance：Noah Shinn 访谈整理]({{< relref "/docs/instinct/sources/community/2026-09-30-zfinance-noah-shinn-interview" >}})）。11-24 的文章转述同一说法时指出，他「没有说明那是什么」（[免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}})）。

他给出的降本做法有三层（[Z Finance：Noah Shinn 访谈整理]({{< relref "/docs/instinct/sources/community/2026-09-30-zfinance-noah-shinn-interview" >}})）：

| 做法 | 创始人所说的效果 |
| --- | --- |
| 不需 200 毫秒内返回的后台任务，用空闲集群批处理异步运行 | — |
| 批处理与自研推理架构的调度优化 | 单点吞吐提升 3 到 8 倍 |
| 针对专有场景的端到端蒸馏与剪枝 | 各环节省出 30% 到 50% 的冗余 |

Z Finance 的另一篇文章转述同一播客，补充后台任务被推迟到低谷时段、用价格极低的点存算力批处理，并认为若全量依赖上游商业大模型的实时接口，免费模式「几个月内就会被算力账单击穿」（资料作者观点，[Z Finance：齐俊元与伪命题]({{< relref "/docs/industry/sources/media/2026-10-21-zfinance-qi-junyuan-today" >}})）。创始人在访谈中给出的理由是：主动式智能体 90% 以上的 Token 消耗在后台，算力需求比被动式 AI 高两到三个数量级（[Z Finance：Noah Shinn 访谈整理]({{< relref "/docs/instinct/sources/community/2026-09-30-zfinance-noah-shinn-interview" >}})）。12-02 的播客中他称服务成本「每三个月 10 倍」地下降，手段之一是对几分钟内完成即可的主动式工作做极端的批处理（[播客：Noah Shinn 谈 Instinct]({{< relref "/docs/instinct/sources/media/2026-12-02-david-senra-noah-shinn-interview" >}})）。12-10 接受 Bloomberg 采访时他再次称，随着用量增长，交付服务的成本已大幅下降（据节选，[Instinct 扩张到 Android 与自有应用]({{< relref "/docs/instinct/sources/media/2026-12-10-bloomberg-expands-android-app" >}})）。运行环境一侧的成本与限制见 [运行环境]({{< relref "/docs/instinct/analysis/runtime" >}})。

推断：从「蒸馏与剪枝」「针对专有场景」的说法和社区、媒体关于开源模型的说法看，Instinct 可能是在开源或第三方模型上做了任务专用的蒸馏，再按任务紧急程度分流到不同的推理路径；「接近 Opus 5」的口径、测试集和对照条件都没有公开，不能当作模型能力的证据。

## 第三方比较

Assistant Analysis 的六款端到端基准中，Instinct 按胜场排第 4，领先 Grok Bot 和 OpenClaw、落后于 Claude Cowork、Hermes 和 Muse，但置信区间（65–94）与其余五款全部重叠，作者把每场对决都标为差距过小、无法判定（[Instinct 基准聚焦]({{< relref "/docs/instinct/sources/community/2026-09-23-instinct-assistant-analysis" >}})）。由于底层模型未知，这类结果比较的是整套产品，不能归因于模型。

明义价值观称 Dots 依托 GPT-6 Astra，任务成功率与稳定性比 Muse、Instinct「更胜一筹」，未给出实测数据（社区观点，[明义价值观：穿透 AI 产业链]({{< relref "/docs/industry/sources/community/2026-10-31-mingyi-personal-agent-industry-chain" >}})）。资料中没有把 Instinct 的模型本身与其他产品放在同一评测下比较的内容；实测表现见 [实际效果与可靠性]({{< relref "/docs/instinct/analysis/reliability" >}})。

## 资料缺口

- 底层模型的名称、来源（自研、开源权重、第三方 API）与按任务切换的方式；公司所说的「一个核心模型」与创始人所说的混合推理管线如何对应。The Information 关于算力与开源模型的原文不在资料库里。
- 「接近 Opus 5 级别」的评测口径与结果。
- 隐私政策所说「第三方 AI 模型提供商」是哪些公司，数据如何共享。

## 主要资料

媒体

- [數位時代实测]({{< relref "/docs/instinct/sources/media/2026-10-02-instinct-hands-on-businessnext" >}})：官方未透露模型、创始人学术背景。
- [播客：Noah Shinn 谈 Instinct]({{< relref "/docs/instinct/sources/media/2026-12-02-david-senra-noah-shinn-interview" >}})：12-02 创始人谈降本速度与批处理。
- [Z Finance：齐俊元与伪命题]({{< relref "/docs/industry/sources/media/2026-10-21-zfinance-qi-junyuan-today" >}})：点存算力批处理与「算力账单击穿」观点。
- [Instinct 扩张到 Android 与自有应用]({{< relref "/docs/instinct/sources/media/2026-12-10-bloomberg-expands-android-app" >}})：12-10 创始人称交付成本大幅下降（节选）。
- [GeekWire 解读 Amazon 交易]({{< relref "/docs/instinct/sources/media/2026-12-21-geekwire-amazon-deal" >}})：夏末在很大程度上依赖开源模型的转述。

社区

- [Z Finance：Noah Shinn 访谈整理]({{< relref "/docs/instinct/sources/community/2026-09-30-zfinance-noah-shinn-interview" >}})：混合推理管线、降本三层做法、后台 Token 占比。
- [免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}})：隐私政策的第三方模型提供商、智能体拒答模型。
- [Supermemory 拆解 Instinct 记忆]({{< relref "/docs/instinct/sources/community/2026-09-20-supermemory-instinct-memory-teardown" >}})：开源权重模型的推测。
- [Instinct 基准聚焦]({{< relref "/docs/instinct/sources/community/2026-09-23-instinct-assistant-analysis" >}})：运行日志无模型编号、「一个核心模型」、基准排名。
- [Instinct 拆解]({{< relref "/docs/instinct/sources/community/2026-10-27-instinct-teardown-personal-agent-bench" >}})：客户端无模型线索、替换考试模型的完成率、创始人 Sierra 与 Tau-bench 背景。
- [五款智能体并排对照]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}})：对照表模型栏「未说明」。
- [潮涌AI：全球 Top15]({{< relref "/docs/industry/sources/community/2026-10-19-chaoyong-top15" >}})、[明义价值观：穿透 AI 产业链]({{< relref "/docs/industry/sources/community/2026-10-31-mingyi-personal-agent-industry-chain" >}})：创始人背景、第三方比较观点。
