---
title: "如何在 Claude Duet 中使用 Link by Stripe"
linkTitle: "帮助：Link 付款"
date: 2026-11-04
originalTitle: "How to use Link by Stripe with Claude Duet"
sourceUrl: "https://support.claude.com/en/articles/17666484-how-to-use-link-by-stripe-with-claude-duet"
author: "未署名"
publisher: "Anthropic"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-10
updatedAt: 2026-12-10
dateNote: "帮助文档不标发布日期；日期取页面结构化数据中的最后修改时间（2026-11-04T20:42:32Z）；2026-12-10 发现原文更新：删去「研究预览」表述；连接与断开步骤由头像菜单改为账户旁的 Plugins 图标（或账户下 Connections/Plugins）再选 Payments；一次性卡改述为只可用一次、限于批准金额（旧为只对该笔购买有效，付款步骤旧为限定商户和金额）；Duet 可见的付款信息删去有效期，只剩后四位与账单地址（结构化数据 dateModified 2026-12-10T17:50:06Z）"
tags: [安全, 连接器]
products: [claude-duet]
---

{{< source-info >}}

**收录说明**：直接下载。原文全文存于本目录的 original.md，网站上不显示。**2026-12-10 发现原文更新**：删去研究预览表述，连接步骤改走 Plugins 图标，一次性卡与可见付款信息范围改述（详见 dateNote）；已按新版覆盖 original.md，旧译文移除，已翻译。

**内容摘要**：文档说明如何把 Stripe 的数字钱包 Link 连接到 Claude Duet 并用它付款。Link 只在 Claude Duet 中可用（Claude、Cowork、Claude Code 中不可用），要求美国的 Pro、Max 或 Ultra 套餐和美国的付款方式，与让 Claude 操作 Stripe 账户的 Stripe 连接器是两回事。连接在 Claude Duet 内完成（账户旁的 Plugins 图标，或账户下的 Connections/Plugins，再选 Payments 里的 Link），不在连接器目录里。每次购买前 Claude Duet 设计为先询问，用户批准最高金额前不会提交付款，每笔购买使用只可用一次、限于批准金额的一次性卡；Claude Duet 能看到已保存付款方式的后四位和账单地址，看不到完整卡号或银行账号。文档还说明了订单、扣款、选错商品等问题分别找谁处理。

**保留理由**：说明了 Claude Duet 代付款的具体机制（一次性卡、最高金额批准、可见的支付信息范围），是分析其支付设计的一手资料。
---

把 Link（Stripe 的数字钱包（digital wallet））连接到 Claude Duet，让它能为你批准的购买付款。

Link 在美国的 Pro、Max 和 Ultra 套餐中可用于 Claude Duet，且需要美国的付款方式。目前它在 Claude、Cowork 或 Claude Code 中不可用。

Link 与 Stripe 连接器（connector）是两回事，后者让 Claude 在你的 Stripe 账户中工作。你可以只用其中一个而不用另一个。

## 你可以做什么

- **批准每一笔购买。** Claude Duet 设计为在每次购买前先询问你，在你批准最高金额之前不会提交 Link 付款。你批准后，Link 可能会在你选定的付款方式上放置一笔临时授权（temporary authorization）。只有商家完成购买后，最终扣款才会完成。
- **用一次性卡（one-time card）付款。** 每笔购买使用一张只可用一次、金额不超过你批准金额的一次性卡。

## 如何连接

Link 没有列在连接器目录（connectors directory）中。你在 Claude Duet 中连接它。

1. 在 Claude Duet 中，选择你账户旁的 **Plugins** 图标。如果你没有看到它，选择你的账户，然后选择 **Connections** 或 **Plugins**。
2. 滚动到底部，选择 **Payments**，然后选择 **Link**。
3. 登录你的 Link 账户并批准访问。

当你提出需要付款的请求时，Claude Duet 也会建议连接 Link。

Claude Duet 能看到你已保存付款方式的后四位数字和你的账单地址。它无法访问你的完整卡号或银行账号。

## 如何用 Link 付款

1. 向 Claude Duet 提出你的需求，例如「为办公室打印机重新订购墨水。」
2. Claude Duet 找到商品，并请你批准购买。
3. 使用 Link 移动应用或 app.link.com 创建或登录你的 Link 账户，然后批准你的支出请求（Spend Request）。
4. Claude Duet 用一张限于你批准金额的一次性卡付款。

## 当前局限

- Link 仅在 Claude Duet 中可用，面向美国的 Pro、Max 和 Ultra 套餐。
- 需要美国的付款方式。
- 在你在 Link 应用中批准金额之前，Claude Duet 无法用 Link 付款。
- 在你批准支出请求后，商家可能会拒绝或阻止结账。
- 失败的购买可能会在选定的资金方式上暂时显示为待处理。
- Claude Duet 无法用 Link 进行周期性付款。
- 一些站点可以阻止 Claude Duet 付款。如果发生这种情况，你可能需要自行完成购买。

---

## 常见问题

### Claude Duet 能不问我就买东西吗？

Claude Duet 设计为在每次购买前先询问，而且在你在 Link 应用中批准金额之前，它无法用 Link 付款。

### 为什么我在连接器目录中找不到 Link？

Link 内置于 Claude Duet 中，所以你在那里连接它。

### Link 与 Stripe 连接器是同一回事吗？

不是。Stripe 连接器让 Claude 在你的 Stripe 账户中工作，例如检查未付发票。Link 为购买付款。你分别连接它们。

### 关于扣款、退款或购买问题，我该联系谁？

- 关于订单状态、配送、取消、退货、损坏或错误的商品，以及商品退款，联系商店。
- 关于 Link 账户问题、批准问题、付款方式问题、重复或不正确的付款金额、无法识别的 Link 付款，或购买失败后仍处于待处理状态的付款授权，联系 **[Link 支持](https://support.link.com/topics/link-agent-wallet)**。
- 如果 Claude Duet 选择了与你请求的不同的商品、商店、数量或选项，或者 Claude Duet 本身没有正常工作，联系 **[我们的支持团队](https://support.claude.com/en/articles/9015913-how-to-get-support)**。你可以直接在聊天中告诉 Claude Duet 发生了什么，它会把你的报告转交给我们的团队。
- 如果你无法识别一笔购买，拒绝任何待处理的批准请求，断开 Link 与 Claude Duet 的连接，并及时联系 Link 支持。

### 如何断开 Link 的连接？

1. 在 Claude Duet 中，选择你账户旁的 **Plugins** 图标。如果你没有看到它，选择你的账户，然后选择 **Connections** 或 **Plugins**。
2. 选择「Payments」，然后选择「Link」。
3. 选择「Disconnect」。
