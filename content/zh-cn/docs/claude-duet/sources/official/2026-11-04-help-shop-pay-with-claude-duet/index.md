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
translation: 已翻译
collectedAt: 2026-12-10
updatedAt: 2026-12-10
dateNote: "帮助文档不标发布日期；日期取页面结构化数据中的最后修改时间（2026-11-04T20:42:36Z）；2026-12-10 发现原文更新：删去「研究预览」表述；连接与断开步骤由头像菜单改为账户旁的 Plugins 图标（或账户下 Connections/Plugins）再选 Payments，删去移动端推荐连接器列表一句；一次性卡改述为只可用一次、限于批准金额；Duet 可见的付款信息删去有效期，只剩后四位与账单地址；局限新增四条（需美国付款方式、未在 Shop Pay 批准前不能付款、商家可在批准后拒绝或阻止结账、不能做周期性付款），「能否不问就买」改述为设计为先问且未批准不能付款（结构化数据 dateModified 2026-12-10T17:50:20Z）"
tags: [安全, 连接器]
products: [claude-duet]
---

{{< source-info >}}

**收录说明**：直接下载。原文全文存于本目录的 original.md，网站上不显示。**2026-12-10 发现原文更新**：删去研究预览表述，连接步骤改走 Plugins 图标，一次性卡与可见付款信息范围改述，局限新增四条（详见 dateNote）；已按新版覆盖 original.md，旧译文移除，已翻译。

**内容摘要**：文档说明如何把 Shopify 的钱包 Shop Pay 连接到 Claude Duet 并用它付款，结构与 Link 一文相同。Shop Pay 只在 Claude Duet 中可用，面向美国的 Pro、Max 和 Ultra 套餐且需美国付款方式，与让 Claude 操作 Shopify 店铺的 Shopify 连接器是两回事；在 Claude Duet 内经账户旁的 Plugins 图标（或账户下的 Connections/Plugins）选 Payments 里的 Shop Pay 连接。每次购买前设计为先询问，未在 Shop Pay 中批准前不能付款，每笔购买使用只可用一次、限于批准金额的一次性卡，Claude Duet 只能看到付款方式的后四位和账单地址。局限新增：商家可在批准后拒绝或阻止结账、不能做周期性付款，部分站点可阻止 Duet 付款、可能需用户自行完成。

**保留理由**：与 Link 一文共同说明 Claude Duet 的第二种支付渠道，可对照两种钱包在条件和流程上的差异。
---

把 Shop Pay（Shopify 的钱包）连接到 Claude Duet，让它能为你批准的购买付款。

Shop Pay 在美国的 Pro、Max 和 Ultra 套餐中可用于 Claude Duet。目前它在 Claude、Cowork 或 Claude Code 中不可用。

Shop Pay 与 Shopify 连接器（connector）是两回事，后者让 Claude 在你的 Shopify 店铺中工作。你可以只用其中一个而不用另一个。

## 你可以做什么

- **批准每一笔购买。** Claude Duet 设计为在每次购买前先询问。
- **用一次性卡（one-time card）付款。** 每笔购买使用一张只可用一次、金额不超过你批准金额的一次性卡。

## 如何连接

Shop Pay 没有列在连接器目录（connectors directory）中。你在 Claude Duet 中连接它。

1. 在 Claude Duet 中，选择你账户旁的 **Plugins** 图标。如果你没有看到它，选择你的账户，然后选择 **Connections** 或 **Plugins**。
2. 滚动到底部，选择 **Payments**，然后选择 **Shop Pay**。
3. 登录你的 Shop Pay 账户并批准访问。

当你提出需要付款的请求时，Claude Duet 也会建议连接 Shop Pay。

Claude Duet 能看到你已保存付款方式的后四位数字和你的账单地址。它无法访问你的完整卡号或银行账号。

## 如何用 Shop Pay 付款

1. 向 Claude Duet 提出你的需求，例如「再订购一些运输标签，和上次一样。」
2. Claude Duet 找到商品，并请你批准购买。
3. 点击「Review in Shop Pay」，然后批准购买。
4. Claude Duet 使用一张范围限于批准金额的一次性卡，通过 Shop Pay 付款。

## 当前局限

- Shop Pay 仅在 Claude Duet 中可用，面向美国的 Pro、Max 和 Ultra 套餐。
- 需要美国的付款方式。
- 在你在 Shop Pay 中批准购买之前，Claude Duet 无法用 Shop Pay 付款。
- 在你批准购买后，商家可能会拒绝或阻止结账。
- Claude Duet 无法用 Shop Pay 进行周期性付款。
- 一些站点可以阻止 Claude Duet 付款。如果发生这种情况，你可能需要自行完成购买。

## 常见问题

### Claude Duet 能不问我就买东西吗？

Claude Duet 设计为在每次购买前先询问，而且在你在 Shop Pay 中批准购买之前，它无法用 Shop Pay 付款。

### 为什么我在连接器目录中找不到 Shop Pay？

Shop Pay 内置于 Claude Duet 中，所以你在那里连接它。

### Shop Pay 与 Shopify 连接器是同一回事吗？

不是。Shopify 连接器让 Claude 在你的 Shopify 店铺中工作，例如管理商品和订单。Shop Pay 为购买付款。你分别连接它们。

### 关于扣款、退款或购买问题，我该联系谁？

你购买商品的商店负责处理退款、退货和订单问题。直接联系商店。关于你的 Shop Pay 账户或一笔扣款的问题，联系 **[Shop 支持](https://help.shop.app/en/shop/report-issue/contact-the-shop-support-team)**。关于 Claude Duet 本身的问题，在聊天中告诉 Claude Duet 发生了什么，它会把你的报告转交给我们的团队。

### 如何断开 Shop Pay 的连接？

1. 在 Claude Duet 中，选择你账户旁的 **Plugins** 图标。如果你没有看到它，选择你的账户，然后选择 **Connections** 或 **Plugins**。
2. 选择「Payments」，然后选择「Shop Pay」。
3. 选择「Disconnect」。
