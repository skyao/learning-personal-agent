---
title: "OpenAI 默认开启 Enterprise 的 dots：它能接触到什么"
linkTitle: "Enterprise 默认开启 dots"
date: 2026-12-02
originalTitle: "OpenAI just turned on dots by default in ChatGPT Enterprise. Here’s what they can access."
sourceUrl: "https://thenewstack.io/openai-dots-plus-enterprise/"
author: "Amanda Caswell"
publisher: "The New Stack"
language: en
fidelity: 转载全文
translation: 已翻译
collectedAt: 2026-12-04
tags: [开放与价格, 安全, 记忆与上下文]
products: [dots]
reprintUrl: "https://web.archive.org/web/20261203123201/https://thenewstack.io/openai-dots-plus-enterprise/"
dateNote: "原站直接访问返回 403，依据 Wayback Machine 2026-12-03 12:32（UTC）快照存档"
---

{{< source-info >}}

**收录说明**：原站直接访问返回 403，改用 Wayback Machine 2026-12-03 12:32（UTC）快照取文；删去导航、推广卡片、作者简介与订阅区；三处重复引言框（正文句子的重复引用）已删去；题图已下载到 images/。另：The New Stack 页尾披露其所有者 Insight Partners 是 OpenAI 的投资方。原文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：OpenAI 自 12 月 2 日起在 ChatGPT Enterprise 默认开启 dots，并扩展到 Plus 与全部 Business 档位（含欧洲经济区、英国、瑞士）；dots 继承用户已授予 ChatGPT 的应用权限。Plus 与 Pro 的每日用量上限不同，Pro 更高，但 OpenAI 未公布具体数字；dots 现更能判断何时自行推进、何时请示，用户仍决定何时需要人工批准。文章写道，dot 可用 1Password 或 ChatGPT Password Manager 保存的登录信息代填登录网站，但每次购物仍需单独授权并经 Face ID 等安全检查后由 Wallet 结算，商户与 dot 都看不到真实卡号；美国 Plus 用户也可用 Wallet。作者指出间接提示词注入风险：即使关闭浏览器访问，外部缺陷报告也可能含有指令、操纵 dot 经集成发布的内容；OpenAI 称已对智能体行为做过独立检查，并将继续以人工红队与自动化测试评估。记忆方面，关闭 ChatGPT Memory 可阻止 ChatGPT 与 dot 之间交换新记忆，但 dot 仍可用已积累的上下文，且没有删除单条 dot 记忆的机制，要清除记忆须删除整个 dot；Enterprise 免费试用到 2027-01-13，01-14 起计费，Activity 视图能否在试用期结束前上线尚未确认。

**保留理由**：这是 12 月 2 日 Plus 开放事件的一手媒体报道，记者直接向 OpenAI 求证到已收资料没有的内容：Plus 与 Pro 每日用量上限不同（Pro 更高，具体数字未公布）、删除单条 dot 记忆没有机制、以及间接提示词注入的具体风险场景与 OpenAI 的回应；另确认 Activity 视图的上线时间未定。

---

OpenAI 已在 ChatGPT Enterprise 中默认开启 dots：它能接触到什么。

2026 年 12 月 2 日 9:29am，作者 [Amanda Caswell](https://thenewstack.io/author/amanda-caswell/ "Posts by Amanda Caswell")

![题图：OpenAI 已在 ChatGPT Enterprise 中默认开启 dots：它能接触到什么。](images/img-01-457889.png)

**周三，OpenAI 将在 ChatGPT Enterprise 中默认启用 dots**，并扩展到 Plus 订阅用户和全部 Business 席位，包括欧洲经济区、英国和瑞士符合条件的用户。这些后台智能体（background agents）继承用户已授予 ChatGPT 的应用权限。

自 9 月[在 Pro 上推出 dots](https://thenewstack.io/openai-dots-gpt6-agents/)以来，OpenAI 已扩展了为其提供动力的模型家族。Plus 与 Pro 订阅用户的每日用量上限不同，Pro 的额度更高，不过 OpenAI 尚未公布其中任何一个数字。

## 智能体权限与范围

OpenAI 表示，dots 现在「更清楚何时该自行推进、何时该请示」，对用户已授权的操作请求批准的可能性也更低。用户仍决定何时需要人工批准。

## Codex 与缺陷分流

据 OpenAI 介绍，工程团队已在缺陷排查活动（bug bash）期间使用 dots 来分流报告、运行测试并更新 Linear 工单。dot 还可以代表用户在 Codex 和 ChatGPT Work 中发起和管理对话串。

公告没有说明这些团队到底把哪些任务（如果有的话）交给了 Codex，也没有说明 dot 何时可以在无需进一步批准的情况下开启 Codex 对话串。

## 登录与结账

经用户批准，dot 可以使用保存在个人 1Password 保管库或 ChatGPT Password Manager 中的登录信息，从其云端计算机登录网站。登录之后，dot 通过 ChatGPT Wallet 进行的每笔购买仍需单独授权。

结账时，ChatGPT Wallet 要求用户在通过 Face ID 等安全检查授权每笔购买之前，先查看订单与付款详情。据 OpenAI 介绍，商户与 dot 都看不到真实的卡片信息。在美国，OpenAI 正在把 Wallet 的使用范围从 Pro 扩大到符合条件的 Plus 订阅用户。

## 超过 10,000 个插件与云端浏览器

据 OpenAI 介绍，ChatGPT 的插件目录现在已有超过 10,000 个条目，但 dots 还可以通过其云端计算机上的浏览器直接与受支持的网站交互。

一个使用[基于 MCP 的 OpenAI Apps SDK](https://thenewstack.io/openais-apps-sdk-a-developers-guide-to-getting-started/)做缺陷分流的团队，可以把集成限制为仅向 Linear 工单追加测试结果，但一个有浏览器访问权限的 dot 却可能根据账号权限重新分配或关闭这些同样的工单。

## 提示词注入风险

关闭浏览器访问也消除不了[间接提示词注入](https://thenewstack.io/securing-ai-agent-systems)的风险，因为外部缺陷报告中可能含有指令，会操纵 dot 通过集成发布的内容。

该公司表示，已对智能体行为做过独立检查，并将继续通过人工红队测试（red teaming）与自动化测试，结合模型的安全措施评估其有效性。

## dot 记住什么

OpenAI 告诉《The New Stack》：「关闭 ChatGPT Memory 可以阻止 ChatGPT 与 dot 之间交换新记忆。」dot 仍可利用已积累的上下文，并从后续对话与已授权应用中学习。

该公司没有删除单条 dot 记忆的机制，因此用户必须删除 dot 本身才能清除其保留的上下文，并分别管理相关的聊天记录、文件与 ChatGPT 记忆。OpenAI 告诉《The New Stack》：「用户可以要求 dot 停止引用某些信息，不过这些信息可能仍保留在其记忆中。」

## Enterprise 的时钟已经开始计时

Enterprise 团队可以在 2027 年 1 月 13 日之前免费评估 dots，计费从 1 月 14 日开始。试用期间，dot 在 Codex 或 ChatGPT Work 中发起的工作计入现有用量额度，并按组织的常规计费费率收费。

OpenAI 尚未说明，其计划中的 Activity 视图——让用户总览 dot 在 ChatGPT、Slack 与短信（译注：原文为 "text"，此处按短信理解）中的工作——是否会在试用期结束前上线。
