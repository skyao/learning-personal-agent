---
title: "蚂蚁灵光：模型"
linkTitle: "模型"
weight: 70
analyzedAt: 2026-12-04
sourcesUntil: 2026-12-03
description: >
  灵光以蚂蚁自研的百灵模型体系为底座，晚点聊节目附录称两支团队从预训练到后训练「保持强耦合」，围绕工具调用和任务规划共同优化。具体用哪一个模型、如何在大小模型之间调度、用户能否自选，资料都没有说明。灵光负责人一致认为瓶颈在环境与供给而不在模型。
---

## 概要

- 截至 2026-12-03 的资料，唯一明确写出灵光模型底座的是晚点聊节目页的附录：百灵（Ling、Ring、Ming 三个系列）是「灵光背后的模型底座」，两支团队从预训练、中期训练到后训练保持强耦合。附录由节目编辑撰写，不是访谈原话。
- 灵光 2.0 具体用哪个型号、参数规模多大，资料没有说明。OFweek 等称百灵「跻身万亿参数阵营」，说的是模型体系，不是灵光的线上配置。
- CTO 林怿称，100B 模型在关键榜单上的得分可能已高于过去的 1T 模型，不少任务小模型即可完成，按任务在大小模型间调度「理论上」可行，灵光「还有不少优化空间」。
- 灵光负责人和评测者的共同判断是：模型不是瓶颈。林怿说「不是模型能力不行，而是环境限制了它」；蔡伟说「智能迟早会同质化」，中长期看供给和安全。
- 用户不能自选模型，资料中也没有按档位切换模型的说法。

## 百灵是模型底座

上一轮分析（2026-11-13）时，资料都没有提到灵光 2.0 用什么模型，只有 AI故事计划提到蚂蚁有百灵（[AI故事计划：二线厂]({{< relref "/docs/industry/sources/media/2026-11-05-aigushijihua-second-tier-personal-agent" >}})）。

晚点聊 190 期节目页的附录写明：百灵是蚂蚁自研的基础模型体系，「也是灵光背后的模型底座」；蔡伟在节目中提到，灵光团队与百灵团队从预训练、中期训练到后训练「保持强耦合」，以便围绕 Personal Agent 的工具调用、任务规划、效果、性能和成本共同优化。附录同时介绍了百灵的三条产品线：Ling（MoE 架构的通用大语言模型，覆盖从轻量到万亿参数）、Ring（思考模型）、Ming（多模态）（[晚点聊：蔡伟]({{< relref "/docs/lingguang/sources/media/2026-11-23-latetalk-190-caiwei" >}})）。资料页只收了节目页的时间轴和附录，没有访谈正文，附录是编辑的解释，不能当作蔡伟原话。

其他资料的说法：OFweek 称自研的蚂蚁百灵大模型「跻身万亿参数阵营」（[OFweek]({{< relref "/docs/lingguang/sources/media/2026-11-11-ofweek-lingguang-hands-on" >}})）；数智奔流写到，2025 年春节 DeepSeek 走红后，蚂蚁 CTO 何征宇称百灵在部分模型技术上与 DeepSeek 起点相近，却因计算资源等原因晚了一步（[数智奔流]({{< relref "/docs/lingguang/sources/media/2026-11-04-shuzhibenliu-lingguang-pa-push" >}})）。这些说的都是百灵体系，与灵光线上用哪个模型无关。

## 大小模型调度：方向而非现状

林怿在硅谷101 访谈中把模型进步称为「最大的动力」：在一些关键榜单上，现在 100B 模型的得分可能比过去 1T 模型还高，模型能干活、消耗却大幅下降。他认为不少任务小模型就能完成，理论上可以按任务在大小模型之间调度，但灵光在这方面「还有不少优化空间」，并称在百灵上看到了很大进展（[硅谷101：林怿访谈]({{< relref "/docs/lingguang/sources/media/2026-11-12-guigu101-linyi-interview" >}})）。21世纪经济报道把削峰填谷和大小模型调度列为降低成本的手段，同时称常驻智能体的成本仍远高于聊天机器人（[21世纪经济报道]({{< relref "/docs/lingguang/sources/media/2026-12-02-21jingji-lingguang-vs-muse" >}})）。

资料没有说明灵光是否已经按任务路由模型，也没有档位差别：灵光目前对所有用户免费，没有会员档（见[开放与价格]({{< relref "/docs/lingguang/analysis/access-pricing" >}})）。

## 瓶颈不在模型

| 说法 | 出处 |
| --- | --- |
| 模型的行动和长程规划能力都很强，只给一台虚拟机能做的事就限于虚拟世界，「不是模型能力不行，而是环境限制了它」 | 林怿，[硅谷101：林怿访谈]({{< relref "/docs/lingguang/sources/media/2026-11-12-guigu101-linyi-interview" >}}) |
| 模型是概率模型，不能保证百分之百正确，须由 harness（运行框架）的工程手段兜底 | 林怿，[硅谷101：林怿访谈]({{< relref "/docs/lingguang/sources/media/2026-11-12-guigu101-linyi-interview" >}}) |
| 短期看智能，中长期看供给和安全，「智能迟早会同质化」 | 蔡伟，[华尔街见闻]({{< relref "/docs/lingguang/sources/media/2026-11-29-wallstreetcn-lingguang-domestic-pa" >}}) |
| 团队以「站在模型能力的边缘做创新」为原则，因此产品大概率不稳定 | 蔡伟，[21世纪经济报道]({{< relref "/docs/lingguang/sources/media/2026-12-02-21jingji-lingguang-vs-muse" >}}) |
| 好的个人智能体要做好智能、场景、生态，智能「基本达标」，生态还有很长的路 | 产品经理寺二，[晚点：托管量]({{< relref "/docs/lingguang/sources/media/2026-11-13-latepost-tuoguanliang-metric" >}}) |
| 灵光与 Today AI 的执行差异「根源根本不在底层基座模型聪明程度」，而在能合法推开几扇门 | 光锥智能，[光锥智能]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}}) |
| 真正的瓶颈「已经不再是模型的推理能力」，而是权限、责任与利益 | 极客公园，[极客公园]({{< relref "/docs/lingguang/sources/media/2026-10-31-geekpark-lingguang-2-hands-on" >}}) |

推断：从这些说法看，灵光团队把模型当作已基本够用的部件，投入集中在调度框架（自研 Agent Runtime，见[运行环境]({{< relref "/docs/lingguang/analysis/runtime" >}})）和连接器（见[连接器]({{< relref "/docs/lingguang/analysis/connectors" >}})）。与百灵「强耦合」的说法如果属实，意味着灵光的工具调用能力是在蚂蚁自己的模型上训练出来的，而不是接第三方模型；但资料只有附录一句，没有训练细节。

## 资料缺口

- 灵光 2.0 线上使用的具体型号与参数规模；是否按任务路由到不同模型。
- 为 Personal Agent 专门做的训练（工具调用、长程规划）的细节与评测结果。
- 晚点聊 190 期访谈正文（资料页只有时间轴与附录）。

## 主要资料

- 媒体：[晚点聊：蔡伟]({{< relref "/docs/lingguang/sources/media/2026-11-23-latetalk-190-caiwei" >}})，节目附录写明百灵是灵光的模型底座；[硅谷101：林怿访谈]({{< relref "/docs/lingguang/sources/media/2026-11-12-guigu101-linyi-interview" >}})，林怿谈 100B 与 1T、大小模型调度、环境限制；[华尔街见闻]({{< relref "/docs/lingguang/sources/media/2026-11-29-wallstreetcn-lingguang-domestic-pa" >}})、[21世纪经济报道]({{< relref "/docs/lingguang/sources/media/2026-12-02-21jingji-lingguang-vs-muse" >}})、[晚点：托管量]({{< relref "/docs/lingguang/sources/media/2026-11-13-latepost-tuoguanliang-metric" >}})，蔡伟、寺二对智能与供给的判断；[OFweek]({{< relref "/docs/lingguang/sources/media/2026-11-11-ofweek-lingguang-hands-on" >}})、[数智奔流]({{< relref "/docs/lingguang/sources/media/2026-11-04-shuzhibenliu-lingguang-pa-push" >}})，百灵体系背景。
- 行业：[光锥智能]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}})，执行差异不在模型的判断；[AI故事计划：二线厂]({{< relref "/docs/industry/sources/media/2026-11-05-aigushijihua-second-tier-personal-agent" >}})，上一轮唯一提到百灵的资料。
