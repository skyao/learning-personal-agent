---
title: "Dotmail 权限模型分析：你的助手刚有了自己的邮箱"
linkTitle: "Dotmail 权限模型"
date: 2026-12-08
originalTitle: "Your Assistant Just Got a Mailbox"
sourceUrl: "https://kartalio.com/kartaworld/pulse/openai-dotmail-email-address-agents-2026"
altUrls: ["https://dev.to/kartalioai/openai-gave-chatgpt-dots-their-own-email-the-permission-model-is-the-product-1nmn"]
author: "Kartalio"
publisher: "Kartalio"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-08
dateNote: "Kartalio 页面的发布日期为 2026-12-08（23:50 UTC）；dev.to 转载标题为《OpenAI Gave ChatGPT Dots Their Own Email. The Permission Model Is the Product》"
tags: [交互渠道, 安全]
products: [dots]
---

{{< source-info >}}

**收录说明**：直接下载 Kartalio 原文后用仓库脚本 extract.py 抽取；文内两张配图已下载到 images/；dev.to 同文转载的标题不同，记入 altUrls；原文全文存于本目录的 original.md，网站上不显示。作者为智能体工具开发者，文末附有来源清单。

**内容摘要**：12 月 8 日起，OpenAI 开始给 ChatGPT 的 dots 配发 @dotmail.com 地址：个人账号为 name@dotmail.com，工作区账号为 name@acme.dotmail.com，名称 1–30 个字符、每个 dot 只有一个且事后不可更改，关闭邮箱后地址仍为该 dot 保留。作者认为这次上线的关键不是能力变化，而是权限模型：只有拥有该 dot 的账号才能通过邮件下达指令，他人的回复不会被 dot 读取；dot 的回复则发给 To 与 Cc 中的所有人，发出前经过内容与收件人的自动检查。团队 dot 与仅在本地电脑运行的 dot 没有邮箱；Enterprise 默认关闭、处于无明确结束日期的预览中，欧盟境内每封邮件都带有不可去掉的 AI 说明行。作者指出，地址一旦公开，供应商或客户随时可以写信，而转发的邮件可能夹带陌生人写的文字，这正是间接提示词注入的形态；OpenAI 的应对是结构性的，即仅账号主人可下指令、不接入用户收件箱、收件人匹配与 AI 说明行。

**保留理由**：这是 Dotmail 上线当日少见的独立权限模型分析，把地址规则、指令权限与收件范围拆开讨论，并点出转发邮件带来的间接提示词注入风险；已收的官方发布说明与帮助页未从这一角度展开。
