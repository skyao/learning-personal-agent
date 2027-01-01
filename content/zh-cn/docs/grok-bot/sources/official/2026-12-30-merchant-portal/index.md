---
title: "商家门户：让 Grok Bot 为商家带来顾客"
linkTitle: "商家门户与购物伙伴"
date: 2026-12-30
originalTitle: "Merchants · Grok Bot"
sourceUrl: "https://grok.com/bot-shopping-partner"
dateNote: "页面本身不标日期；据 @bot 官方 X 帖 2026-12-30 宣布（经二手转述所见），date 取宣布日"
altUrls: ["https://x.com/bot/status/2138395103580532913"]
author: "未署名"
publisher: "SpaceXAI（Grok）"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-30
tags: [连接器, 商业与规模, 安全]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：官方商家页全文，页面很短。宣布帖为 @bot 官方 X 账号 2026-12-30 的帖子（地址经二手汇总转述所见，记入 altUrls，未直接读取 X 原文）。去掉了页首导航。

**内容摘要**：页面邀请商家用工作邮箱登录商家门户（portal.merchants.x.ai）认领站点并添加商品目录，让 Grok Bot 能向购物者推荐其商品并走商家自有结账。页面说明 Grok Bot 的请求以 Web Bot Auth 签名发出，签名代理为 cursorusercontent.com，并给出密钥目录地址，商家可在 CDN 或 bot 管理工具中放行已签名请求。

**保留理由**：这是 Grok Bot 购物生态向商家开放的官方页面，披露了商家认领、商品目录与请求签名机制，是连接器/购物闭环的机制证据。

---

## 让 Grok Bot 为你带来顾客。

人们会让 Grok Bot 为他们寻找、推荐并购买商品。帮助 Grok Bot 了解你的产品，并将它们推荐给购物者。

[在商家门户中连接（在新标签页中打开）](https://portal.merchants.x.ai/accounts)[了解方式](#allow)

- 顾客的请求得到完成。

  Grok Bot 会顺畅且安全地走完你的结账流程。
- 你知道这是 Grok Bot。

  Bot 的请求经过签名，因此你可以正确识别流量。
- 展示你的产品。

  添加你的商品目录，Grok Bot 就会把你的产品展示给新顾客。

## 将 Grok Bot 的标头加入你的允许列表。

把这个交给负责你网站的人，或者交给一个编程智能体。

Grok Bot 使用 Web Bot Auth 为其请求签名。在你的 CDN 或 bot 管理器（bot manager）中允许这个智能体。

Signature-Agent
:   https://cursorusercontent.com

密钥目录（Key directory）
:   https://cursorusercontent.com/.well-known/http-message-signatures-directory

## 认领你的网站。

使用工作邮箱登录商家门户并认领你的网站。如果你在线提供产品，请添加你的商品目录，以便 Grok Bot 能更频繁地展示它们。

[在商家门户中连接（在新标签页中打开）](https://portal.merchants.x.ai/accounts)
