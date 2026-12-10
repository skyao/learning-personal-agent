---
title: "设置与使用 dot 的邮箱"
linkTitle: "dot 邮箱设置指南"
date: 2026-12-08
originalTitle: "Set up and use your dot's email"
sourceUrl: "https://help.openai.com/en/articles/20001732-set-up-and-use-your-dots-email"
publisher: "OpenAI 帮助中心"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-10
updatedAt: 2026-12-10
dateNote: "页面不标发布日期，只显示相对更新时间（取文时为「Updated: 4 hours ago」）；按 2026-12-08 发布说明与官方公告的宣布日期记。2026-12-10 发现原文更新：新增 Business 地址数字后缀的说明——ChatGPT 通常在工作区名后加四位随机数字组成唯一地址，地址 @ 后共享部分称 organization slug；工作区所有者可经 Workspace Settings 把 slug 缩短（如 acme-0042 改为 acme），确认后不可再改，新地址生效需时、原地址继续可用，成员由此多得一个指向同一 dot 的地址；同时把「一个 dot 只有一个地址且不可更改」改写为设置后不可更改 @ 前的 handle，步骤按钮由「Connect email」改为设置流程表述。页面显示「Updated: 15 hours ago」，据此推算更新日期约为 2026-12-10；本页尚未翻译，translation 保持「待翻译」"
tags: [功能更新, 交互渠道, 安全]
products: [dots]
---

{{< source-info >}}

**收录说明**：直接下载后用仓库脚本 extract.py 抽取，本页对应 2026-12-10 直接下载的版本（页面显示「Updated: 15 hours ago」）；页面标题已由 frontmatter 给出，正文标题相应降级；原文全文存于本目录的 original.md，网站上不显示。

**内容摘要**：每个 dot 可以有一个自己的邮箱地址：个人账号为 @dotmail.com，工作区账号为 @<公司>.dotmail.com；地址由用户在 dot 资料页的 Customize > Contact info 中设置，名称部分为 1–30 个小写字母、数字、连字符或句点，设置后 @ 前的 handle 不可更改，关闭后地址仍为该 dot 保留；Business 地址 @ 后共享部分称 organization slug，ChatGPT 通常在工作区名后加四位随机数字，工作区所有者可把 slug 缩短一次且原地址继续可用。邮件只在 ChatGPT Pro 与 Business 上提供，Plus 即将推出，Enterprise 在管理员预览期间默认关闭；团队 dot、已归档 dot 与仅在本地电脑运行的 dot 没有邮箱。只有拥有该 dot 的 ChatGPT 账号所用的邮箱地址才能通过邮件给 dot 下达任务，他人回复不会被 dot 读取、也不会扩大收件人范围；dot 回复给发件人及 To、Cc 中的所有人，Auto-review 会先检查拟发送内容与收件人，通过后可直接发送。邮件末尾默认带一行表明发件方为 ChatGPT 中 AI 助手的说明，欧盟境内不可去掉；另有查看与删除往来邮件、屏蔽发件人、改发件名与签名、关闭邮箱等设置，以及 SPF 与 DMARC 未通过时邮件会被拒收的说明。

**保留理由**：这是 Dotmail 功能的官方完整操作指南，写明了地址规则、套餐范围、仅账号主人可下指令的权限模型与 Auto-review 检查，是发布说明条目的操作细节来源；已收的 dots 文档中尚无邮箱渠道的说明。
