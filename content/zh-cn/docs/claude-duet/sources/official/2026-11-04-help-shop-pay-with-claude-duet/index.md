---
title: "如何在 Claude Duet 中使用 Shop Pay"
linkTitle: "帮助：Shop Pay 付款"
date: 2026-11-04
originalTitle: "How to use Shop Pay with Claude Duet"
sourceUrl: "https://support.claude.com/en/articles/17666489-how-to-use-shop-pay-with-claude-duet"
author: "未署名"
publisher: "Anthropic"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-10
updatedAt: 2026-12-10
dateNote: "帮助文档不标发布日期；日期取页面结构化数据中的最后修改时间（2026-11-04T20:42:36Z）；2026-12-10 发现原文更新：删去「研究预览」表述；连接与断开步骤由头像菜单改为账户旁的 Plugins 图标（或账户下 Connections/Plugins）再选 Payments，删去移动端推荐连接器列表一句；一次性卡改述为只可用一次、限于批准金额；Duet 可见的付款信息删去有效期，只剩后四位与账单地址；局限新增四条（需美国付款方式、未在 Shop Pay 批准前不能付款、商家可在批准后拒绝或阻止结账、不能做周期性付款），「能否不问就买」改述为设计为先问且未批准不能付款（结构化数据 dateModified 2026-12-10T17:50:20Z）"
tags: [安全, 连接器]
products: [claude-duet]
---

{{< source-info >}}

**收录说明**：直接下载。原文全文存于本目录的 original.md，网站上不显示。**2026-12-10 发现原文更新**：删去研究预览表述，连接步骤改走 Plugins 图标，一次性卡与可见付款信息范围改述，局限新增四条（详见 dateNote）；已按新版覆盖 original.md，旧译文移除，待翻译。

**内容摘要**：文档说明如何把 Shopify 的钱包 Shop Pay 连接到 Claude Duet 并用它付款，结构与 Link 一文相同。Shop Pay 只在 Claude Duet 中可用，面向美国的 Pro、Max 和 Ultra 套餐且需美国付款方式，与让 Claude 操作 Shopify 店铺的 Shopify 连接器是两回事；在 Claude Duet 内经账户旁的 Plugins 图标（或账户下的 Connections/Plugins）选 Payments 里的 Shop Pay 连接。每次购买前设计为先询问，未在 Shop Pay 中批准前不能付款，每笔购买使用只可用一次、限于批准金额的一次性卡，Claude Duet 只能看到付款方式的后四位和账单地址。局限新增：商家可在批准后拒绝或阻止结账、不能做周期性付款，部分站点可阻止 Duet 付款、可能需用户自行完成。

**保留理由**：与 Link 一文共同说明 Claude Duet 的第二种支付渠道，可对照两种钱包在条件和流程上的差异。
