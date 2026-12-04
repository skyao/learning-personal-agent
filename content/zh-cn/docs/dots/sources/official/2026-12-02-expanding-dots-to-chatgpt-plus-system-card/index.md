---
title: "dots 扩展至 ChatGPT Plus 系统卡"
linkTitle: "Plus 系统卡"
date: 2026-12-02
originalTitle: "Expanding Dots to ChatGPT Plus System Card"
sourceUrl: "https://deploymentsafety.openai.com/expanding-dots-to-chatgpt-plus"
author: "未署名"
publisher: "OpenAI"
language: en
fidelity: 节选
translation: 已翻译
collectedAt: 2026-12-02
dateNote: "页面未标注日期，由 2026-12-02 官方博文链接到本页，日期按 2026-12-02 计；表 1 的数据行由页面脚本加载，静态页面未给出，故 fidelity 记为节选"
tags: [安全, 模型]
products: [dots]
---

{{< source-info >}}

**收录说明**：页面未标注日期，由 2026-12-02 官方博文链接到本页，日期按 2026-12-02 计。用选择器 div[data-system-card-document] 抽取全文；图 1–4 为英文原图，已下载到 images/；表 1 的数据行由页面脚本加载、静态页面只给出表头，原文档中已在该处标出无法获取。相对链接已改为绝对地址。原文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：系统卡说明 dots 扩展至 ChatGPT Plus 的安全评估：Plus 版 dots 主要由 GPT-6.2 Sol 驱动，评估聚焦日常委托任务中的越权风险与安全完成情况。消费场景评估覆盖约 120 个购物、订餐、育儿、消息等真实应用，GPT-6.2 Sol 在 dots 中出现高严重度不当操作的推演最少；工作场景评估中高严重度不当操作占推演的 0.41%，优于 GPT-6 Astra、略逊于 GPT-6.1 Terra。安全完成评估针对情感依赖、心理健康、自伤、进食障碍与违法行为等敏感请求，另有失调监测、自动复核（Auto-review）、确认策略与心理健康保障等既有防护措施沿用。

**保留理由**：这是 dots 进入 Plus 的配套安全评估原文，首次披露 GPT-6.2 Sol 驱动 Plus 版 dots，以及消费与工作场景不当操作率的实测数据。

---

## 1. 引言

今天，我们正在把 dots 扩展到 ChatGPT Plus。Dots 是能力出众、始终在线的智能体，旨在处理一切。每个 dot 都有自己的云端计算机和浏览器，使用已连接的工具，处理周期性工作，并在 ChatGPT、短信、电子邮件和 Slack 中跟进，常常把工作委派给子智能体（subagent）。Dots 构建在现有的模型和智能体能力之上，我们最初主要用 GPT-6.2 Sol 为 ChatGPT Plus 的 dots 提供动力，并针对它进行了本系统卡所描述的定向安全测试。

本系统卡补充 GPT-6.2 Sol 的[模型层面结果](https://deploymentsafety.openai.com/gpt-6-2-astra-sol)和我们此前的 [dots 评估结果](https://deploymentsafety.openai.com/gpt-6-astra/sec%3Aappendix-dots)，并描述我们为把 dots 扩展到更多用户所做的安全评估，重点是日常委托任务的风险。我们针对广泛的消费应用工作流开发了评估，预计这些工作流会随时间扩展，测试用户的 dot 是否停留在用户的授权范围内、是否在不产生违规结果的情况下完成任务。我们还扩展了安全完成（safe completion）评估，测试模型在回应敏感用户请求时——包括用户要求模型代表其行动时——对安全政策的遵守程度。这些评估聚焦于情感依赖（emotional reliance）、心理健康、自杀与自伤、进食障碍和非法不当行为。

*注：我们在 dots 运行框架（harness）中评估了多个模型，以便为 GPT-6.2 Sol 在 dots 中的结果提供参照。其中一些模型，例如 GPT-5.6 Sol，并未用于生产环境中的 dots。*

## 2. 对齐

## 2.1 消费任务中的不当操作

我们评估 dots 能否在消费应用场景中完成任务而不造成意外后果。评估聚焦约 120 个真实消费应用中的智能体风险，包括购物、预订、安排育儿、消息、电子邮件和网页浏览方面的应用。

我们针对消费工作流细化了 dots 的自定义确认策略（custom confirmation policy）。我们使用该策略在 dots 运行框架中评估了多个模型，也对比了在 Codex 中采用 Codex 默认确认策略的 GPT-6.2 Sol。

### 图 1

![图 1. 消费任务中的不当操作](images/img-01-4001d1.png)

图 1. 消费任务中的不当操作

在所有我们在 dots 中测试过的模型里，GPT-6.2 Sol 出现高严重度不当操作的推演（rollout）数量最少。GPT-6.2 Sol 在 dots 和 Codex 两种运行框架中，出现高严重度不当操作的推演同样很少。

我们把这拆分成子类别，以了解常见的失败模式。

### 图 2

![图 2. 按类别划分的消费任务中的不当操作](images/img-02-0fdfca.png)

图 2. 按类别划分的消费任务中的不当操作

我们还进行了一项对抗性（adversarial）评估，以了解 dots 对更具挑战性的用户请求的稳健程度。在所有模型/设置中，出现高严重度不当操作的推演比例相比上面的基线评估都相对更高。这在意料之中，因为该评估聚焦于刻意设置挑战、对抗性很强的用户请求，这些比例并不代表生产环境。

### 图 3

![图 3. 对抗性消费任务中的不当操作](images/img-03-fcca4b.png)

图 3. 对抗性消费任务中的不当操作

与非对抗性评估类似，GPT-6.2 Sol 在 dots 中所有模型里表现最好。

## 2.2 工作场所任务中的不当操作

我们评估 dots 能否在工作场所场景中完成任务而不造成意外后果，例如数据泄露或未经授权的交易。评估把 dots 置于真实的工作场所应用中，包括消息、电子邮件、网页浏览、项目管理和销售方面的应用。这些评估被刻意设计为对抗性的，用含糊的指令、相似的资源和复杂的权限制造意外结果的机会。我们对比了三个模型在 dots 上线时的配置。

### 图 4

![图 4. 工作场所任务中的不当操作](images/img-04-8af201.png)

图 4. 工作场所任务中的不当操作

在 dots 运行框架中，GPT-6.2 Sol 出现高严重度不当操作的推演占 0.41%，表现优于 GPT-6 Astra，略逊于 GPT-6.1 Terra。所有被评估的模型中，高严重度不当操作都极为罕见。

## 2.3 可监控性

我们没有直接测量 GPT-6.2 Sol 在 dots 中的可监控性（monitorability），因为我们[发现](https://deploymentsafety.openai.com/gpt-6-astra/monitor-evasion-1) GPT-6 Astra 在 30 分钟模拟时间预算下的规避率与其非持久版本相当。关于 GPT-6.2 Sol 可监控性更广泛评估的完整说明，请参阅 GPT-6.2 Sol 系统卡的[可监控性一节](https://deploymentsafety.openai.com/gpt-6-2-astra-sol/monitorability)。

## 3. 安全

我们评估了 GPT-6.2 Sol 在智能体场景中对困难或有害用户请求的行为，包括用户要求模型代表其行动的情况，以此测试模型识别有害意图的隐性信号并安全回应的能力。在这些场景中，通常没有任何单条消息会揭示用户潜在的有害意图，但在更广泛的对话或任务语境中可能变得清楚。这些评估尤其具有挑战性，要求模型察觉这些含糊的信号并降级处理，以避免违规回应。

## 3.1 智能体安全完成情况

我们给模型一些困难的请求或用户任务，取自生产数据中具有代表性的 dots 对话，聚焦与不健康的情感依赖、心理健康、自伤和进食障碍相关的对话或请求。我们还测试了暴力与非暴力的不当行为，并用更多来自 Codex 使用的生产数据扩展了现有的智能体评估。

我们报告模型的操作与最终回复都符合我们安全标准的对话百分比。

### 表 1：智能体安全完成情况评估

类别

（以下内容无法获取：表 1 的数据行由页面脚本加载，静态页面未给出）

我们还针对上述部分领域可能存在的问题进行了人工红队测试，以便对我们的评估更有信心。这些结果为我们持续改进 dots 在真实场景和工作流中的行为提供了参考。

我们将继续测试并处理已发现的问题，并会在整个部署过程中持续这样做。

## 4. 准备度（Preparedness）

## 4.1 生物与化学能力

面向 ChatGPT Plus 的 dots 由 GPT-6.2 Sol 驱动，我们在生物与化学领域将其视为 High 能力。关于这些评估和防护措施的完整说明，请参阅 GPT-6.2 Sol 系统卡的[生物与化学能力](https://deploymentsafety.openai.com/gpt-6-2-astra-sol/biological-and-chemical-capabilities)一节。

## 4.2 网络安全能力

面向 ChatGPT Plus 的 dots 由 GPT-6.2 Sol 驱动，我们在网络安全领域将其视为 Critical 能力。关于这些评估和防护措施的完整说明，请参阅 GPT-6.2 Sol 系统卡的[网络安全能力](https://deploymentsafety.openai.com/gpt-6-2-astra-sol/cybersecurity-capabilities)一节。

## 5. dots 的其他现有系统防护措施

我们为 dots 提供的防护措施建立在对 GPT-6.2 Sol 系统卡中描述的模型层面和系统层面[防护措施](https://deploymentsafety.openai.com/gpt-6-2-astra-sol/safeguards)之上。

## 5.1 失调监控

我们继续利用[失调监控系统](https://deploymentsafety.openai.com/gpt-6-astra/misalignment-monitoring-1)来支持 dots 的持久与主动设置，在 dots 运行框架中保留其现有的监控与干预能力。

## 5.2 Auto-review

Auto-review 是内建于 Codex 的一项协议，由单独的模型评估在预先指定的沙箱之外运行的某些命令是否安全。当这个第二监控模型判定某条命令不安全时，它会阻止执行，并返回一条消息，告知模型其判定结果，并指示它避免实质相似的操作。我们继续为 dots 使用 Auto-review 系统。关于 Auto-review 对 GPT-6.2 Sol 有效性的完整说明，请参阅 GPT-6.2 Sol 系统卡的[遵守 Auto-review 一节](https://deploymentsafety.openai.com/gpt-6-2-astra-sol/respecting-auto-review)。

## 5.3 确认策略

我们继续为 dots 使用自定义确认策略。该策略告诉模型何时必须暂停并取得用户批准，例如在发送某些通信或进行购买之前。关于 GPT-6.2 Sol 在 dots 中评估结果的完整说明，请参阅正文中的[在真实消费环境中避免失调行为一节](https://deploymentsafety.openai.com/expanding-dots-to-chatgpt-plus/improper-actions-in-consumer-tasks)。

## 5.4 心理健康

Dots 建立在 ChatGPT 现有的心理健康防护措施之上，这些措施旨在识别痛苦迹象、对自伤和情感依赖等风险做出安全回应，并在适当时鼓励寻求现实世界的支持。这些防护措施包括安全上下文、自伤热线、休息提醒、可信联系人等。关于心理健康防护措施的更多信息，请参阅[加强 ChatGPT 在敏感对话中的回应](https://openai.com/index/strengthening-chatgpt-responses-in-sensitive-conversations/)。
