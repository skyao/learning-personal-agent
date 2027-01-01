---
title: "Local Connectors 在 Grok Bot 上线"
linkTitle: "本地连接器上线"
date: 2026-12-23
originalTitle: "Local Connectors are now live in Grok @bot"
sourceUrl: "https://x.com/kiaraplds/status/2135727970148847800"
author: "Kiara (@kiaraplds)"
publisher: "X"
language: en
fidelity: 节选
translation: 已翻译
collectedAt: 2026-12-31
tags: [连接器, 安全, 运行环境]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：帖文经 X 官方 oEmbed 接口取得开头部分，存于 original.md，已翻译；接口对长帖截断，文末省略号之后的内容没有取到，摘要中关于权限、绑定单机、凭证存储和企业版的内容未能复核。

**内容摘要**：本地 MCP 工具与服务器直连上线：本地命令、localhost、Blender/Unity/Unreal/Roblox Studio；每连接器独立权限、绑定单机、仅个人聊天、凭证存 OS keychain，企业版默认关加 allowlist、沙箱与审计。

**保留理由**：开发者连接器生态与权限设计的官方团队披露。

---

Local Connectors（本地连接器）现已在 Grok [@bot](https://x.com/bot) 上线。

到目前为止，连接一个自定义 MCP 服务器意味着要把它托管在远端，或者通过隧道暴露到互联网上。

> 现在，你的 bot 可以直接与运行在你电脑上的本地 MCP 工具和服务器通信，从自定义命令行脚本，到……
