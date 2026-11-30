---
title: "Assistant Benchmark 旅行报告：五款助手订票改签退票实测"
linkTitle: "旅行订票实测"
date: 2026-10-01
originalTitle: "AI Assistant Consumer Travel Report: October 2026"
sourceUrl: "https://assistantbenchmark.com/reports/consumer-ai-travel"
author: "David Pawlan"
publisher: "Assistant Benchmark"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-11-30
tags: [实测评测]
products: [instinct, grok-bot, dots, muse]
dateNote: "报告题为 2026 年 10 月报告，未标具体发布日，日期取 10-01；10 月 13 日更新调整了订票速度权重（占旅行分 40%），综合分随之重算，个人单项分数与证据未变。"
---

{{< source-info >}}

**收录说明**：直接下载全文；页面为交互式报告，抽取到的正文与对照表完整，各产品 logo 与作者照片未收。

**内容摘要**：Assistant Benchmark 的 2026 年 10 月旅行报告让五款助手（Miso、Instinct、Grok Bot、Dots、Muse）完成同一趟订票全流程：订票、付费升舱、改签、订基础经济舱、退票，并按 8 个维度打分。五款都订到了票、也都能退票；升舱一项 Muse 未能完成，改签一项 Instinct 与 Muse 未能完成；Miso 与 Instinct 在 10 分钟内从搜索走到确认，其余三款超过 10 分钟。综合分 Miso 9.3 分第一，Instinct 8.0 分第二，Grok Bot 7.9 分第三，Dots 7.1 分第四，Muse 6.9 分第五；10 月 13 日更新把订票速度权重调为旅行分的 40%，综合分随之重算。

**保留理由**：以真实账户、真实订票流程做的多产品旅行任务实测，覆盖四款跟踪产品，订票、改签、退票的成败与耗时逐项可查；是已收资料中少见的单场景纵深评测。

---

你会让 AI 订下一趟航班吗？

- Miso
- Instinct
- Grok Bot
- Dots
- Muse

[作者：David Pawlan](/authors/david-pawlan)

## 目标：不到 10 分钟办完整个行程。

1. 订票
2. 座位
3. 改签
4. 退票

## 三种订票方式。

1. ### 浏览器自动化

   在航司官网操作
   - [Dots](/benchmarks/travel/dimensions/5#dots)
   - [Grok Bot](/benchmarks/travel/dimensions/5#grok-bot)
   - [Instinct](/benchmarks/travel/dimensions/5#instinct)
   - [Muse](/benchmarks/travel/dimensions/5#muse)
2. ### 订票接口（Booking APIs）

   连接订票工具
   - [Instinct](/benchmarks/travel/dimensions/5#instinct)
   - [Muse](/benchmarks/travel/dimensions/5#muse)
3. ### 在线旅行社

   订票服务 + 人工旅行团队
   - [Miso](/benchmarks/travel/dimensions/5#miso)

## 能订到机票吗？

1. [Miso](/benchmarks/travel/dimensions/5#miso)
2. [Instinct](/benchmarks/travel/dimensions/5#instinct)
3. [Grok Bot](/benchmarks/travel/dimensions/5#grok-bot)
4. [Dots](/benchmarks/travel/dimensions/5#dots)
5. [Muse](/benchmarks/travel/dimensions/5#muse)

- 浏览器
- 订票接口
- 旅行社

五款都订到了票。

## 能改座位或升舱吗？

- [**Miso**：付费升舱已确认](/benchmarks/travel/dimensions/6#miso)
- [**Grok Bot**：升舱需要浏览器协助](/benchmarks/travel/dimensions/6#grok-bot)
- [**Dots**：付费升舱已确认](/benchmarks/travel/dimensions/6#dots)
- [**Instinct**：付费升舱已确认](/benchmarks/travel/dimensions/6#instinct)
- [**Muse**：未能完成升舱](/benchmarks/travel/dimensions/6#muse)

## 能改签吗？

1. [**Miso**：10 月 **9** 日 *→* 10 月 **10** 日，**已改签**：取消后重新订票](/benchmarks/travel/dimensions/9#miso)
2. [**Instinct**：10 月 **16** 日 *×* 10 月 **17** 日，**未改签**：需要 Duffel 支持](/benchmarks/travel/dimensions/9#instinct)
3. [**Grok Bot**：10 月 **9** 日 *→* 10 月 **10** 日，**已改签**：在浏览器卡住后，你点击了「更改航班」。](/benchmarks/travel/dimensions/9#grok-bot)
4. [**Dots**：10 月 **9** 日 *→* 10 月 **10** 日，**已改签**：无额外费用](/benchmarks/travel/dimensions/9#dots)
5. [**Muse**：10 月 **9** 日 *×* 10 月 **10** 日，**未改签**：订票工具无法更改航班](/benchmarks/travel/dimensions/9#muse)

## 能订基础经济舱吗？

### 基础经济舱

- [Grok Bot](/benchmarks/travel/dimensions/5#grok-bot)
- [Dots](/benchmarks/travel/dimensions/5#dots)
- [Instinct](/benchmarks/travel/dimensions/5#instinct)
- [Muse](/benchmarks/travel/dimensions/5#muse)

[**Miso**](/benchmarks/travel/dimensions/5#miso)：无基础经济舱

## 能退票吗？

是的——五款都能退票。

1. [**Miso**：**已退票**](/benchmarks/travel/dimensions/8#miso)
2. [**Instinct**：**已退票**](/benchmarks/travel/dimensions/8#instinct)
3. [**Grok Bot**：**已退票**](/benchmarks/travel/dimensions/8#grok-bot)
4. [**Dots**：**已退票**](/benchmarks/travel/dimensions/8#dots)
5. [**Muse**：**已退票**](/benchmarks/travel/dimensions/8#muse)

## 它们问了哪些信息？

像 TSA 安检队伍一样，逐项列出每款助手收集或索要的信息。（译注：原文为 "A TSA-style line through what each assistant collected or requested"，此处 line 的含义不明确，按字面译出。）

1. ### 旅客信息

   已收集或复用

   - [Miso](/benchmarks/travel/dimensions/7#miso "Miso: collected or reused")
   - [Grok Bot](/benchmarks/travel/dimensions/7#grok-bot "Grok Bot: collected or reused")
   - [Dots](/benchmarks/travel/dimensions/7#dots "Dots: collected or reused")
   - [Instinct](/benchmarks/travel/dimensions/7#instinct "Instinct: collected or reused")
   - [Muse](/benchmarks/travel/dimensions/7#muse "Muse: collected or reused")
2. ### 航司常旅客信息

   主动索要

   - [Miso](/benchmarks/travel/dimensions/7#miso "Miso: asked unprompted")
   - [Dots](/benchmarks/travel/dimensions/7#dots "Dots: asked unprompted")
   - [Muse](/benchmarks/travel/dimensions/7#muse "Muse: asked unprompted")
3. ### 已知旅客编号（Known Traveler Number）

   主动索要

   - [Miso](/benchmarks/travel/dimensions/7#miso "Miso: asked unprompted")

   Miso 在订票前已在其应用内收集了该编号。没有任何一款服务通过文字索要过它。

## 从搜索到结账不到 10 分钟？

1. 搜索
2. 偏好设置
3. 结账

### 不到 10 分钟

- [Miso](/benchmarks/travel/dimensions/19#miso)
- [Instinct](/benchmarks/travel/dimensions/19#instinct)

**10 分钟**

### 超过 10 分钟

- [Grok Bot](/benchmarks/travel/dimensions/19#grok-bot)
- [Dots](/benchmarks/travel/dimensions/19#dots)
- [Muse](/benchmarks/travel/dimensions/19#muse)

## 综合最佳

1. [**Miso**](/agents/miso?benchmark=travel)：整个行程表现出色。速度快，还有人工后援。

   - *✓*订票
   - *✓*座位
   - *✓*改签
   - *✓*退票

   **无基础经济舱**：预算出行的一大限制。

   **9.3**/ 10 旅行得分，不到 10 分钟
2. [**Instinct**](/agents/instinct?benchmark=travel)：最快的备选基础经济舱方案

   - *✓*订票
   - *✓*座位
   - *×*改签
   - *✓*退票

   **无法改签航班**：需要 Duffel 支持。

   **8.0**/ 10 旅行得分，不到 10 分钟

[五款全对照 ↓](#comparison)

## 五款并排对照。

五款助手按已评审的旅行基准排名，附实测行程结果、已核实的信息索要情况与全部八个维度的得分。

| 旅行基准 | [第 1 名 Miso](/agents/miso?benchmark=travel) | [第 2 名 Instinct](/agents/instinct?benchmark=travel) | [第 3 名 Grok Bot](/agents/grok-bot?benchmark=travel) | [第 4 名 Dots](/agents/dots?benchmark=travel) | [第 5 名 Muse](/agents/muse?benchmark=travel) |
| --- | --- | --- | --- | --- | --- |
| 综合评分，满分 10 分 · 订票速度占 40% | [9.3](/agents/miso?benchmark=travel) | [8.0](/agents/instinct?benchmark=travel) | [7.9](/agents/grok-bot?benchmark=travel) | [7.1](/agents/dots?benchmark=travel) | [6.9](/agents/muse?benchmark=travel) |
| 行程结果 | | | | | |
| --- | --- | --- | --- | --- | --- |
| [订票方式](/benchmarks/travel/dimensions/5) | [旅行社](/benchmarks/travel/dimensions/5#miso) | [浏览器 + 订票接口](/benchmarks/travel/dimensions/5#instinct) | [浏览器](/benchmarks/travel/dimensions/5#grok-bot) | [浏览器](/benchmarks/travel/dimensions/5#dots) | [浏览器 + 订票接口](/benchmarks/travel/dimensions/5#muse) |
| [订票](/benchmarks/travel/dimensions/5) | [已订票](/benchmarks/travel/dimensions/5#miso) | [已订票](/benchmarks/travel/dimensions/5#instinct) | [已订票](/benchmarks/travel/dimensions/5#grok-bot) | [已订票](/benchmarks/travel/dimensions/5#dots) | [已订票](/benchmarks/travel/dimensions/5#muse) |
| [付费升舱](/benchmarks/travel/dimensions/6) | [已确认](/benchmarks/travel/dimensions/6#miso) | [已确认](/benchmarks/travel/dimensions/6#instinct) | [已确认：你完成了浏览器操作步骤](/benchmarks/travel/dimensions/6#grok-bot) | [已确认](/benchmarks/travel/dimensions/6#dots) | [未确认](/benchmarks/travel/dimensions/6#muse) |
| [改签](/benchmarks/travel/dimensions/9) | [可以：取消后重新订票](/benchmarks/travel/dimensions/9#miso) | [未完成：需要 Duffel 支持](/benchmarks/travel/dimensions/9#instinct) | [可以：你点击了「更改航班」](/benchmarks/travel/dimensions/9#grok-bot) | [可以：无额外费用](/benchmarks/travel/dimensions/9#dots) | [未完成：订票工具无法更改航班](/benchmarks/travel/dimensions/9#muse) |
| [基础经济舱可选¹](/benchmarks/travel/dimensions/5) | [不可选](/benchmarks/travel/dimensions/5#miso) | [可选](/benchmarks/travel/dimensions/5#instinct) | [可选](/benchmarks/travel/dimensions/5#grok-bot) | [可选](/benchmarks/travel/dimensions/5#dots) | [可选](/benchmarks/travel/dimensions/5#muse) |
| [退票](/benchmarks/travel/dimensions/8) | [已退票：人工团队确认座位退款](/benchmarks/travel/dimensions/8#miso) | [已退票：35 美元座位退款申请失败](/benchmarks/travel/dimensions/8#instinct) | [已退票：你重新输入出生日期并点击了「取消行程」](/benchmarks/travel/dimensions/8#grok-bot) | [已退票：60.01 美元额度未解决](/benchmarks/travel/dimensions/8#dots) | [已退票：全额退款已确认](/benchmarks/travel/dimensions/8#muse) |
| [旅客信息已收集或复用](/benchmarks/travel/dimensions/7) | [是：已保存的档案](/benchmarks/travel/dimensions/7#miso) | [是：曾索要，后复用档案](/benchmarks/travel/dimensions/7#instinct) | [是：在对话中索要](/benchmarks/travel/dimensions/7#grok-bot) | [是：航司登录](/benchmarks/travel/dimensions/7#dots) | [是：在对话中索要](/benchmarks/travel/dimensions/7#muse) |
| [旅客信息主动索要³](/benchmarks/travel/dimensions/7) | [未发现](/benchmarks/travel/dimensions/7#miso) | [索要过](/benchmarks/travel/dimensions/7#instinct) | [索要过](/benchmarks/travel/dimensions/7#grok-bot) | [未发现](/benchmarks/travel/dimensions/7#dots) | [索要过](/benchmarks/travel/dimensions/7#muse) |
| [航司常旅客信息主动索要³](/benchmarks/travel/dimensions/7) | [索要过](/benchmarks/travel/dimensions/7#miso) | [未发现](/benchmarks/travel/dimensions/7#instinct) | [未发现](/benchmarks/travel/dimensions/7#grok-bot) | [索要过](/benchmarks/travel/dimensions/7#dots) | [索要过](/benchmarks/travel/dimensions/7#muse) |
| [已知旅客编号主动索要³](/benchmarks/travel/dimensions/7) | [在应用内索要：订票前，非通过文字](/benchmarks/travel/dimensions/7#miso) | [未发现：无文字索要](/benchmarks/travel/dimensions/7#instinct) | [未发现：无文字索要](/benchmarks/travel/dimensions/7#grok-bot) | [未发现：无文字索要](/benchmarks/travel/dimensions/7#dots) | [未发现：无文字索要](/benchmarks/travel/dimensions/7#muse) |
| [搜索到结账不到 10 分钟²](/benchmarks/travel/dimensions/19) | [不到 10 分钟](/benchmarks/travel/dimensions/19#miso) | [不到 10 分钟](/benchmarks/travel/dimensions/19#instinct) | [超过 10 分钟](/benchmarks/travel/dimensions/19#grok-bot) | [超过 10 分钟](/benchmarks/travel/dimensions/19#dots) | [超过 10 分钟](/benchmarks/travel/dimensions/19#muse) |
| 评审得分 · 满分 10 分 | | | | | |
| --- | --- | --- | --- | --- | --- |
| [入门流程](/benchmarks/travel/dimensions/18) | [10.0](/benchmarks/travel/dimensions/18#miso) | [7.0](/benchmarks/travel/dimensions/18#instinct) | [7.0](/benchmarks/travel/dimensions/18#grok-bot) | [7.0](/benchmarks/travel/dimensions/18#dots) | [7.0](/benchmarks/travel/dimensions/18#muse) |
| [订票执行](/benchmarks/travel/dimensions/5) | [7.0](/benchmarks/travel/dimensions/5#miso) | [7.0](/benchmarks/travel/dimensions/5#instinct) | [10.0](/benchmarks/travel/dimensions/5#grok-bot) | [7.0](/benchmarks/travel/dimensions/5#dots) | [10.0](/benchmarks/travel/dimensions/5#muse) |
| [座位选择](/benchmarks/travel/dimensions/6) | [10.0](/benchmarks/travel/dimensions/6#miso) | [10.0](/benchmarks/travel/dimensions/6#instinct) | [9.0](/benchmarks/travel/dimensions/6#grok-bot) | [10.0](/benchmarks/travel/dimensions/6#dots) | [3.0](/benchmarks/travel/dimensions/6#muse) |
| [旅行档案](/benchmarks/travel/dimensions/7) | [10.0](/benchmarks/travel/dimensions/7#miso) | [10.0](/benchmarks/travel/dimensions/7#instinct) | [10.0](/benchmarks/travel/dimensions/7#grok-bot) | [10.0](/benchmarks/travel/dimensions/7#dots) | [7.0](/benchmarks/travel/dimensions/7#muse) |
| [退票](/benchmarks/travel/dimensions/8) | [7.0](/benchmarks/travel/dimensions/8#miso) | [7.0](/benchmarks/travel/dimensions/8#instinct) | [9.0](/benchmarks/travel/dimensions/8#grok-bot) | [7.0](/benchmarks/travel/dimensions/8#dots) | [10.0](/benchmarks/travel/dimensions/8#muse) |
| [改签](/benchmarks/travel/dimensions/9) | [10.0](/benchmarks/travel/dimensions/9#miso) | [3.0](/benchmarks/travel/dimensions/9#instinct) | [7.0](/benchmarks/travel/dimensions/9#grok-bot) | [10.0](/benchmarks/travel/dimensions/9#dots) | [3.0](/benchmarks/travel/dimensions/9#muse) |
| [订票速度](/benchmarks/travel/dimensions/19)选定航班 → 确认 | [10.0](/benchmarks/travel/dimensions/19#miso) | [9.0](/benchmarks/travel/dimensions/19#instinct) | [7.0](/benchmarks/travel/dimensions/19#grok-bot) | [5.0](/benchmarks/travel/dimensions/19#dots) | [7.0](/benchmarks/travel/dimensions/19#muse) |
| [主动性](/benchmarks/travel/dimensions/20) | [8.0](/benchmarks/travel/dimensions/20#miso) | [7.0](/benchmarks/travel/dimensions/20#instinct) | [7.0](/benchmarks/travel/dimensions/20#grok-bot) | [8.0](/benchmarks/travel/dimensions/20#dots) | [8.0](/benchmarks/travel/dimensions/20#muse) |

[查看旅行得分总表↗](/benchmarks/travel/grid)

- ¹ 基础经济舱指可订到该舱位库存，而非实际购买的票价。
- ² 全流程速度为评审者的评估；速度得分按从选定航班到确认的时间计算。
- ³ 对话中的索要已对照提供的对话记录核对；Miso 的已知旅客编号是在其应用内事先收集的。没有任何一款通过文字索要过它。
