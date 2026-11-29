---
title: "把 1Password 连接到 Claude Duet"
linkTitle: "1Password 接入"
date: 2026-11-05
originalTitle: "Connect 1Password to Claude Duet"
sourceUrl: "https://support.1password.com/1password-claude-duet/"
author: "未署名"
publisher: "1Password"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-11-29
tags: [连接器, 安全]
products: [claude-duet]
---

{{< source-info >}}

**收录说明**：上轮 ssdnodes 综述称 1Password 登录填充已可在 Duet 使用、未见官方出处，本轮经检索找到 1Password 官方支持文档；直接下载全文，删去文末反馈区块。原文全文存于本目录的 original.md，网站上不显示，待翻译。

**内容摘要**：1Password for Agents 让 Duet 在需要登录时请 1Password 填写账号密码，密码不交给智能体。使用条件为 1Password 个人或家庭账户、1Password 应用 8.12.42 或更高版本、Pro、Max 或 Ultra 的 Duet 权限，以及 Duet iOS 1.261107.0、Android 1.261103.17 或更高版本或网页版。连接路径为 Duet 设置中的 Connections（移动端）或 Credentials（网页端），再到 1Password.com 上授权。Duet 需要登录时会提示使用 1Password，由 1Password 弹出包含请求来源与推荐登录项的批准提示，用户批准后由 1Password 填写并提交，批准有效期 30 天。目前只支持 Personal 或 Private 保险库中 Login 项的用户名、密码与一次性密码，通行密钥、依赖第三方登录的账号与其他保险库暂不支持。

**保留理由**：1Password 官方对 Duet 集成的完整说明，确认登录填充已可用并给出版本、授权与 30 天有效期等细节；上轮待核查的 ssdnodes 说法至此有了官方出处。
