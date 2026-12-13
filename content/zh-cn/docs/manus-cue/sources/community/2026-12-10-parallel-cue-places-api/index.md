---
title: "Parallel 发布个人智能体搜索：Cue 用 Places API 做本地研究"
linkTitle: "Parallel：Cue 本地研究"
date: 2026-12-10
originalTitle: "Announcing Parallel for Personal Agents"
sourceUrl: "https://parallel.ai/blog/personal-agents"
author: "未署名"
publisher: "Parallel"
language: en
fidelity: 节选
translation: 已翻译
collectedAt: 2026-12-13
dateNote: "发布时间取页面结构化数据（2026-12-10T15:00:00Z）；只节选与 Cue 相关的部分"
tags: [连接器, 功能更新]
products: [manus-cue]
---

{{< source-info >}}

**收录说明**：Parallel 自家博客的发布文，Cue 是其 Places API 的客户案例，文中引 Manus 联合创始人、首席产品官张涛（Tao Zhang）的原话。只收导语、14 倍性能说法、Cue 案例一节与四类结构化结果清单；Tomo 案例、Monitor API 与代码示例未收。演示视频以占位行表示，Cue Trip Planner 配图已下载到 images/。原文存于本目录的 original.md，网站上不显示，已翻译。性能数字为厂商自述，未经独立验证。

**内容摘要**：Parallel 发布面向个人智能体的结构化搜索，覆盖购物、地点、机票与酒店，称在同题对照测试中比浏览器操作快 14 倍、每个正确答案成本低 4 倍。Cue 案例一节标题称 Manus 用 Parallel 做地点研究快 300 倍：张涛说本地信息是用户最常让 Cue 查的事，过去要花数分钟浏览地图和逐页研究，改用 Places API 后可直接拿到结构化结果；正文称 Cue 把结构化本地选项拉进 Trip Planner 约需 2 秒。

**保留理由**：这是首次披露 Cue 后端接入了第三方结构化搜索 API（Parallel Places）替代部分浏览器检索，并给出官方负责人原话与 2 秒量级的耗时说法，此前已收资料只写 Cue 在云电脑里操作浏览器。

---

[视频：Parallel for Personal Agents 演示](https://parallel.ai/blog/personal-agents)

个人智能体（personal agents）的采用正在快速增长。人们让它们规划旅行、比较产品、找吃饭的地方，并留意合适的购买时机。这些任务需要精确到分钟的最新信息：实时票价、产品库存、营业时间。

通用网络搜索（general web search）无法可靠地提供这类数据。所以今天的智能体会在云端启动浏览器，直接去源头：预订门户、商店页面、地图条目。这能用，但很慢。消费者，以及由此他们的智能体，期待快速可靠的响应。而且，一旦这些应用增长到有一定规模的用户群，每一次点击、滚动和页面渲染在词元（tokens）上的成本就会变得不合理。智能体需要专门的工具，既提供消费者要求的时效性和可靠性，也帮助个人智能体提供方最大化其词元效率（token-efficiency）。

今天我们发布 **Parallel Search** 的下一代演进，专为这些任务而建。我们的网络索引现在覆盖产品、机票、酒店和地点，并提供实时、结构化的数据。智能体一次调用就能得到答案。无需渲染、无需点击、无需解析。

**Parallel** 直接给智能体答案。在相同研究任务的并排测试中，与计算机操作（computer use）相比，**Parallel** 每个正确答案**快 14 倍、便宜 4 倍**，准确率与之持平或更高。

## Manus 用 Parallel 研究地点快 300 倍

![手机上的 Cue by Manus Trip Planner，显示 Itinerary Assistant、Packing Assistant 和 Booking Assistant 正在协作规划一次为期 3 天的京都之旅，包含寺庙、购物和本地美食。](images/img-01-7d09b0.webp)

> 「查找本地信息是我们的用户最常让 Cue——我们的个人智能体——做的事情之一，过去这意味着由使用浏览器的智能体花数分钟浏览地图、逐页研究。有了 Parallel 的 Places API，Cue 能切穿这一过程（译注：原文为 "cuts through that process"），快速呈现有用的本地选项，并提供它可以立即使用的结构化结果——让用户更容易找到合适的地点。」
>
> Tao Zhang，Manus 联合创始人兼首席产品官

**Cue by Manus** 使用 **Parallel 的 Places API**，在约 2 秒内把结构化的本地选项拉进其 Trip Planner。

**Parallel for Personal Agents** 在人们最常询问的类别上返回结构化的实时结果：

- **购物（Shopping）：**带价格、库存情况和图片的产品条目，并附商店产品页面的链接
- **地点（Places）：**带营业时间、联系方式和位置的餐厅与商家
- **机票（Flights）：**实时票价和时刻表，并附可直接前往预订的链接
- **酒店（Hotels）：**可订情况、每晚价格和总价，以及照片，并附直接预订链接

每个结果都是为机器而建的。智能体在一次调用中获得干净、结构化的数据，无需页面渲染、点击或解析。
