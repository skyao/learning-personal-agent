---
title: "Claude Duet 记不住我的登录，于是我的网站有了 MCP 服务器"
linkTitle: "Medium：Duet 登录与 MCP"
date: 2026-12-13
originalTitle: "Claude Duet Couldn't Keep My Login, So My Site Got an MCP Server"
sourceUrl: "https://abysim.medium.com/claude-duet-couldnt-keep-my-login-so-my-site-got-an-mcp-server-68eeade86489"
author: "Abysim"
publisher: "Medium"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-13
tags: [实测评测, 安全, 连接器]
products: [claude-duet]
---

{{< source-info >}}

**收录说明**：原站直接下载返回 403，取文依据作者 Medium RSS 全文（content:encoded）；删去文末统计像素。文内 Grok Bot、Dots、OpenClaw 凭证机制对照为文档案头部分。原文存于 original.md，待翻译。

**内容摘要**：作者想让 Duet 处理其乌克兰大型猫科项目网站的照片与新闻：Duet 浏览器登录不保存凭证、每次须本人输入，尚无内置密码管理器（作者用 Proton Pass，不愿迁 1Password），API token 无专用存储亦不安全。改走自建 MCP：用乌克兰语经 Duet 下任务、转交自家 PC 的 Claude Code 会话写代码，一天建成 Laravel 内 25 个工具的 MCP 服务器。安全设计包括 dry-run、Telegram 通知、返回字段标 untrusted_* 并替换密钥；共享主机防火墙过滤 Claude 请求，改在小 VPS 放 OAuth 网关（不含工具代码），并因 OAuth 长 URL 触发 nginx header 上限做过排查。

**保留理由**：凭证存储缺口的一手实测加绕行方案，安全设计细节具体。
