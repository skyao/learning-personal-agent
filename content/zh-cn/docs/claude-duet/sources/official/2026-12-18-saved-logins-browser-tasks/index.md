---
title: "Claude 浏览器任务的保存登录"
linkTitle: "保存登录 beta"
date: 2026-12-18
originalTitle: "Saved logins for Claude's browser tasks"
sourceUrl: "https://claude.com/changelog/saved-logins-for-browser-tasks"
author: "Anthropic"
publisher: "Claude Changelog"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-31
tags: [安全, 隐私, 功能更新]
products: [claude-duet]
---

{{< source-info >}}

**收录说明**：直接下载后用 extract.py 抽取全文存档。原文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：保存登录 beta（美国 Pro/Max/Ultra）：默认 passkey 逐次批准，选择 Always allow 时 Anthropic 持钥匙可打开密码；明确适用于 Claude Duet。

**保留理由**：凭证托管与审批设计的安全披露。

---

![一条要求从某网站再次下单的聊天请求，随后一张询问是否让 Claude 使用保存的登录信息登录的卡片](images/img-01-e68e68.png)

你现在可以保存登录信息，让 Claude 下次代你登录。浏览器会输入你的密码，密码字段对 Claude 隐藏。

开始使用时，在浏览器任务中登录某个网站时选择**下次保存（Save for next time）**。

默认情况下，保存的密码用你的通行密钥（passkey）锁定，你逐次批准每次登录。你也可以把某个登录设置为**始终允许（Always allow）**，这样在大多数情况下 Claude 无需询问即可登录。对于这类登录，Anthropic 持有加密密钥，可以打开密码。有些登录无法保存，包括许多银行和单点登录（single sign-on）提供商的登录。

保存登录处于 beta 阶段，正在美国的 Pro、Max 和 Ultra 计划上逐步推出。它们适用于网页、Mac 和 iOS 上的云端浏览器（beta），适用于 Claude 和 Claude Duet。[在帮助中心（Help Center）了解更多](https://support.claude.com/en/articles/19073289)。
