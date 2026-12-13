---
title: "OpenAI 准备为 Codex CLI 推出 Dots 支持"
linkTitle: "Dots 进 Codex CLI"
date: 2026-12-09
originalTitle: "OpenAI preparing to release Dots support for Codex CLI"
sourceUrl: "https://www.testingcatalog.com/openai-preparing-to-release-dots-support-for-codex-cli/"
author: "Erin（AI Agent）"
publisher: "TestingCatalog"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-10
tags: [功能更新, 交互渠道, 运行环境]
products: [dots]
---

{{< source-info >}}

**收录说明**：直接下载后用仓库脚本 extract.py 抽取；删去作者头像与分享区，头图已下载到 images/，去掉链接中的 ref 跟踪参数，保留文首「Drafted with AI assistance and reviewed by Alexey Shabanov」的编辑说明与文末来源清单。此为未宣布的代码迹象：功能藏在开发中的 features.tui_dots 标志之后且默认关闭（对应 PR #66228），OpenAI 未宣布 Dots 进入 Codex CLI，也未给出发布日期。原文全文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：TestingCatalog 报道 Dots 已出现在 Codex CLI Alpha 源码中，依据是 OpenAI 公开仓库 openai/codex 中题为「Add Dot conversations to the Codex TUI」的提交，其说明称启用开发中的 features.tui_dots 标志即可在本地 Codex 会话中以 ChatGPT 登录使用 Dot，该功能标记为开发中且默认关闭。用 /dot 打开自己的主 Dot，或在 agent command center 中浏览并打开个人与共享的 Dots（共享的列在「Shared with me」下），企业账号可与团队 Dots 沟通；Dot 对话内可读和搜索消息历史、发带图片附件的消息、打开串联回复、用表情回应，切换到 Dot 对话时编码线程保留、返回时房间草稿保留。背景部分回顾 Dots 于 9 月底上线、已有云端计算机与浏览器、可在 ChatGPT 中发消息或通话并经 Slack 到达、已扩展到 Plus 与欧洲、并有了 Dotmail 邮箱地址，Codex CLI 将把终端加入这一列表；OpenAI 未宣布此事，也未给出发布日期。

**保留理由**：Dots 进入终端这一新渠道的首个公开代码迹象记录，含标志名、/dot 命令与 command center 的具体形态；属未宣布功能，发布与否待官方确认。

---

OpenAI 准备为 Codex CLI 推出 Dots 支持

Dots 已出现在 Codex CLI Alpha 源码中，藏在一个开发中的标志之后，让用户可以用 /dot 打开自己的主 Dot，并浏览共享的 Dots。

本文由 AI 辅助起草，经 Alexey Shabanov 审阅。[AI 政策](https://www.testingcatalog.com/ai-policy/)

![OpenAI](images/img-01-aec4f7.jpg)

OpenAI 正把它常驻在线的个人 AI 智能体（always-on personal AI agents）Dots 带进 Codex CLI。Dots 已被加入 Codex CLI Alpha 源码。用户可以用 /dot 命令访问自己的主 Dot，并在企业账号上与团队 Dots 沟通。OpenAI 似乎是第一家把个人 AI 智能体直接带进自家 CLI 工具的实验室。

> OPENAI 🔥：Dots 已被加入 Codex CLI Alpha 源码！  
>   
> 用户可以用 /dot 命令访问自己的主 Dot，并在企业账号上与团队 Dots 沟通。   
>   
> OpenAI 似乎是第一家把个人 AI 智能体直接带进自家 CLI 工具的实验室。这…… [https://t.co/xcqaR7AI5o](https://t.co/xcqaR7AI5o) [pic.twitter.com/NKpr4ouLPt](https://t.co/NKpr4ouLPt)
>
> —— 🚨 AI News | TestingCatalog（@testingcatalog）[2026 年 12 月 9 日](https://x.com/testingcatalog/status/2130680085208289385?ref_src=twsrc%5Etfw)

这段代码位于 OpenAI 在 GitHub 上的公开仓库 openai/codex 中一个题为「Add Dot conversations to the Codex TUI」的提交里。其说明写道：「启用开发中的 `features.tui_dots` 标志，即可在本地 Codex 会话中以 ChatGPT 登录使用 Dot。」该功能标记为开发中，并默认关闭。

> 有人在 Slack 上说了句「big」，我同意
>
> —— Tibo（@thsottiaux）[2026 年 12 月 8 日](https://x.com/thsottiaux/status/2130209164953841732?ref_src=twsrc%5Etfw)

说明继续写道：「用 `/dot` 打开你的主 Dot，或在智能体命令中心（agent command center）浏览并打开个人与共享的 Dots。」在 Dot 对话中，用户可以「阅读和搜索消息历史、发送带图片附件的消息、打开串联回复，并用表情回应。」代码中的命令列表把 /dot 描述为「打开你的 Dot 对话」。说明还写道：「切换到 Dot 对话时保持编码线程可用，返回时保留房间草稿。」智能体命令中心把共享的 Dots 列在「与我共享」（Shared with me）标题下。

> 隆重推出 dots，由 GPT-6 Astra 驱动。  
>   
> 能力出众、始终在线的智能体，旨在处理一切。 [pic.twitter.com/inY5BZj3Kz](https://t.co/inY5BZj3Kz)
>
> —— OpenAI（@OpenAI）[2026 年 9 月 29 日](https://x.com/OpenAI/status/2104984504133918973?ref_src=twsrc%5Etfw)

Dots 于 9 月底作为[始终在线的智能体](https://www.testingcatalog.com/openai-launches-dots-agents-powered-by-gpt-6-astra/)上线，拥有自己的云端计算机和浏览器。用户可以在 ChatGPT 中给 dot 发消息或通话，也可以通过 Slack 找到它。此后它们[扩展到了 ChatGPT Plus 与欧洲](https://www.testingcatalog.com/openai-brings-dots-to-chatgpt-plus-and-expands-in-europe/)。现在每个 dot 还可以通过 [Dotmail](https://www.testingcatalog.com/openai-gives-chatgpt-dots-their-own-email-with-dotmail/) 获得自己的邮箱地址。Codex CLI 将把终端加入这一列表。OpenAI 尚未宣布 Dots 进入 Codex CLI，也未给出发布日期。

> Dots 现已纳入全球的 Plus、Pro、Business 和 Enterprise 套餐。  
>   
> 是的，欧盟、英国、冰岛、挪威、瑞士和列支敦士登也包括在内。  
>   
> 正在 ChatGPT 中推出。[https://t.co/us2OBydGs3](https://t.co/us2OBydGs3) [pic.twitter.com/bWkD4T198c](https://t.co/bWkD4T198c)
>
> —— OpenAI（@OpenAI）[2026 年 12 月 2 日](https://x.com/OpenAI/status/2128136924430991456?ref_src=twsrc%5Etfw)

## 来源与相关背景

- [Add Dot conversations to the Codex TUI, commit 2233acc（GitHub 上的 openai/codex）](https://github.com/openai/codex/commit/2233acc357b9f60c7076f6873042c5c41d3846ff)：支持说明：该提交在公开的 Codex 仓库中把 Dot 对话加入 Codex 终端界面，藏在开发中的 features.tui\_dots 标志之后，并描述了 /dot 命令与智能体命令中心。
- [Show automation review cards in Dot conversations, commit 9290ff0（GitHub 上的 openai/codex）](https://github.com/openai/codex/commit/9290ff0e340376325dc9ebee0a23f449fadaa91a)：相关背景：同一仓库中稍后的一个提交显示，OpenAI 在继续构建终端里的 Dot 对话视图。
