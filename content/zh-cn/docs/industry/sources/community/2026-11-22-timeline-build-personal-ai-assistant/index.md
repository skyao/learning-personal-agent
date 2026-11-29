---
title: "如何搭建个人 AI 助手（2026 年末）"
linkTitle: "搭建个人助手六种方案"
date: 2026-11-22
originalTitle: "How to build a personal AI assistant (late 2026)"
sourceUrl: "https://timeline.place/guides/build-a-personal-ai-assistant"
author: "Marcel Marais"
publisher: "Timeline"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-11-29
updatedAt: 2026-11-26
dateNote: "2026-11-22 发布、11-26 更新"
tags: [运行环境, 连接器, 持续执行]
products: [grok-bot, muse, instinct]
---

{{< source-info >}}

**收录说明**：直接下载全文；作者为 Timeline iPhone 应用开发者，文中涉及其自家应用处已注明；删去页眉 logo、作者头像、两处应用推广与文末“更多指南”；“五层模型”一节为交互折叠内容，静态页面仅抓到 Triggers 一层，其余四层未收录；正文无内容图片（仅产品 logo，已去掉）。原文全文存于本目录的 original.md，网站上不显示，待翻译。

**内容摘要**：作者按“在哪里运行、愿花多少维护成本”把个人 AI 助手搭建方案分为六种：订阅制托管助手（Claude、ChatGPT、Gemini、Siri）、常驻云 VM 的托管智能体（Grok Bot、Meta Muse、Instinct）、自托管聊天网关（OpenClaw）、自托管操作员（Hermes Agent）、可视化工作流（n8n）与全本地离线（Ollama + Open WebUI），逐一列出触发方式、搭建耗时、月成本与最大短板。托管智能体一节写明 Grok Bot 按 X 订阅 Premium 起每月 30 美元、Muse 免费层与 Power 20 美元、Maximum 100 美元、Instinct 邀测免费，并提醒 Instinct 条款将其指定为用户的法定代理人。文末给出五层模型（触发、记忆、工具、执行、边界）与常见问题，并附一份可直接粘贴的克制指令模板。

**保留理由**：一份带有一手搭建经验的六方案对照：作者写明自己用 webhook 驱动的 Grok Bot 跑了一个月、用 Muse 位置做家庭例程，托管型三款（Grok Bot、Muse、Instinct）的触发、成本与权限短板均有具体数字；对自托管方案的心跳账单与隔离要求亦有可操作的提醒。
