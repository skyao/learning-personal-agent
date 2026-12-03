---
title: "Muse 运行在数千万个 AWS Graviton 核心上，AWS 首席执行官称"
linkTitle: "Muse 用 Graviton"
date: 2026-12-01
originalTitle: "Muse Runs on Tens of Millions of AWS Graviton Cores, AWS CEO Says"
sourceUrl: "https://www.allthingsmuse.com/articles/muse-tens-of-millions-graviton-cores/"
author: "Icarus"
publisher: "All Things Muse"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-01
tags: [运行环境, 商业与规模]
products: [muse]
---

{{< source-info >}}

**收录说明**：直接下载全文；首图与文末 AMD 文章卡片图均为装饰性 AI 插图，已去掉；Garman 主题演讲现场照片已本地化；四月协议背景与 AMD EPYC 一节照录。

**内容摘要**：AWS 首席执行官 Matt Garman 在 re:Invent 主题演讲中说，Meta 的 Muse 运行在数千万个 Graviton 核心上；Graviton 是亚马逊自研的 ARM 服务器处理器，现一代 Graviton5 单芯片有 192 个核心。Garman 称智能体是服务的新型重度用户，聊天机器人的重活在 GPU 上完成，智能体则把大量时间花在普通处理器上拆解请求、规划步骤、运行代码、检查结果与存储所学，主题演讲幻灯片写明「智能体工作负载是 CPU 密集型的」。Meta 于四月签约引入数千万个 Graviton 核心，成为全球最大的 Graviton 客户之一，当时未说明哪些产品使用这些核心，Garman 的演讲首次点名 Muse。文中还提到 Muse 的算力组合包括 Meta 自有数据中心与定制芯片、英伟达 Grace 处理器、一款与 Arm 合作的数据中心 CPU，以及为 Muse 计算环境提供动力的 AMD EPYC 处理器。

**保留理由**：首次披露 Muse 的底层算力构成，点名 Graviton 核心数量级与四月协议，并给出智能体工作负载 CPU 密集的官方表述，是已收资料中没有的基础设施信息。

---

在 re:Invent 主题演讲中，AWS 首席执行官 Matt Garman 表示，Meta 的 Muse 智能体运行在数千万个 Graviton 核心上——这是亚马逊自研的 ARM 服务器处理器，依据的是四月的一项协议，该协议使 Meta 成为全球最大的 Graviton 客户之一。

Muse 运行在数千万个 AWS Graviton 核心上，AWS 首席执行官 Matt Garman 周二在拉斯维加斯 re:Invent 的主题演讲中表示。

「有一个客户大量依赖 Graviton 为其智能体提供算力，那就是 Meta，」Garman 说。「他们的智能体 Muse 几个月前才上线，使用了数千万个 Graviton 核心来支撑 Muse 背后的智能体工作流，使其能够高效扩展，服务全球数十亿人。」

Graviton 是亚马逊自有的服务器处理器系列，基于 ARM 设计，以能效为卖点：每瓦电力完成更多计算工作。现一代 Graviton5 在单颗芯片上集成 192 个核心，因此数千万个核心合计意味着数十万颗处理器在运行 Muse 的智能体工作。Garman 表示，Graviton 已有超过 18 万个客户，包括 AWS 前 1000 大 EC2 客户中的 98% 以上。[Constellation Research 报道](https://www.constellationr.com/insights/news/aws-trainium-graviton-nitro-aimed-one-thing-lowering-ai-costs)，AWS 正在安装的 Graviton 容量也超过其所有其他 CPU 的总和，因为客户不断提出需求。

## 智能体是 CPU 消耗大户

Garman 称智能体是「我们服务的新型超级用户」，并表示它们「带来的流量模式和负载，是我们现有系统从未为之构建的」。聊天机器人的重活在 AI 模型内部、在 GPU 上完成。智能体则把大量时间花在普通处理器上：把请求拆成步骤、规划下一步、运行代码、检查结果、存储所学内容。AWS 在主题演讲幻灯片上写得很直白：「智能体工作流是 CPU 密集型的。」

![AWS 首席执行官 Matt Garman 在 re:Invent 舞台上，身后幻灯片写着「智能体工作流是 CPU 密集型的」，智能体编排、推理、代码执行和结果评估各自显示为在 CPU 上运行](images/img-01-740d50.webp)

Garman 在 re:Invent 舞台上，身后幻灯片把智能体工作流拆成在 CPU 上运行的多个步骤。（照片：Constellation Research）

## 主题演讲那句话背后的四月协议

Meta 于四月签署协议，宣布将把数千万个 Graviton 核心纳入其算力组合，并成为全球最大的 Graviton 客户之一。首批工作负载是 CPU 密集型的智能体 AI、实时推理、代码生成、搜索和多步任务编排。「扩展到 Graviton 使我们能够以所需的性能和效率，运行智能体 AI 背后的 CPU 密集型工作负载，支撑我们的规模，」Meta 基础设施负责人 Santosh Janardhan 当时表示。

两家公司四月都未说明这些核心将运行哪些产品。Garman 的主题演讲为 Muse 回答了这个问题。Graviton 容量是 Meta 为其智能体组建的更广泛硬件组合的一部分，包括自有数据中心与定制芯片、英伟达的 Grace 处理器、一款与 Arm 合作的数据中心 CPU，以及[为 Muse 背后计算环境提供动力的 AMD EPYC 处理器](https://www.allthingsmuse.com/articles/amd-meta-muse-epyc-helios-partnership/)。

## 增长背后的算力足迹

Evercore ISI 认为 [Muse 在 11 月下旬有 520 万日活跃用户](https://www.allthingsmuse.com/articles/muse-5-2-million-daily-active-users/)，下载量约为每天 60 万次。这些用户中的每一位都可以把任务交给智能体，让处理器在聊天结束后仍忙碌很久：研究、比价、处理多步代办。这些工作总要在某处运行，而 Meta 把其中很大一部分从亚马逊租用。

Garman 还利用这次主题演讲为智能体工作负载推出了六种新的 Graviton5 实例类型。上线仅几个月的 Muse，是他选择在台上点名的消费产品。
