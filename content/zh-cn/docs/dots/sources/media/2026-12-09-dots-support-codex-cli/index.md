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
translation: 待翻译
collectedAt: 2026-12-10
tags: [功能更新, 交互渠道, 运行环境]
products: [dots]
---

{{< source-info >}}

**收录说明**：直接下载后用仓库脚本 extract.py 抽取；删去作者头像与分享区，头图已下载到 images/，去掉链接中的 ref 跟踪参数，保留文首「Drafted with AI assistance and reviewed by Alexey Shabanov」的编辑说明与文末来源清单。此为未宣布的代码迹象：功能藏在开发中的 features.tui_dots 标志之后且默认关闭（对应 PR #66228），OpenAI 未宣布 Dots 进入 Codex CLI，也未给出发布日期。原文全文存于本目录的 original.md，网站上不显示，待翻译。

**内容摘要**：TestingCatalog 报道 Dots 已出现在 Codex CLI Alpha 源码中，依据是 OpenAI 公开仓库 openai/codex 中题为「Add Dot conversations to the Codex TUI」的提交，其说明称启用开发中的 features.tui_dots 标志即可在本地 Codex 会话中以 ChatGPT 登录使用 Dot，该功能标记为开发中且默认关闭。用 /dot 打开自己的主 Dot，或在 agent command center 中浏览并打开个人与共享的 Dots（共享的列在「Shared with me」下），企业账号可与团队 Dots 沟通；Dot 对话内可读和搜索消息历史、发带图片附件的消息、打开串联回复、用表情回应，切换到 Dot 对话时编码线程保留、返回时房间草稿保留。背景部分回顾 Dots 于 9 月底上线、已有云端计算机与浏览器、可在 ChatGPT 中发消息或通话并经 Slack 到达、已扩展到 Plus 与欧洲、并有了 Dotmail 邮箱地址，Codex CLI 将把终端加入这一列表；OpenAI 未宣布此事，也未给出发布日期。

**保留理由**：Dots 进入终端这一新渠道的首个公开代码迹象记录，含标志名、/dot 命令与 command center 的具体形态；属未宣布功能，发布与否待官方确认。
