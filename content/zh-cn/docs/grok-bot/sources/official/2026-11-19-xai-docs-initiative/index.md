---
title: "文档（docs.x.ai）：Bot 主动提出做事"
linkTitle: "docs.x.ai：主动性"
date: 2026-11-19
originalTitle: "When Your Bot Takes Initiative"
sourceUrl: "https://docs.grok.com/grok-bot/initiative"
altUrls: ["https://docs.x.ai/grok-bot/initiative"]
author: "未署名"
publisher: "SpaceXSI（Grok Bot 文档，docs.grok.com）"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-07
updatedAt: 2026-12-03
dateNote: "文档不标发布日期；日期取页面结构化数据中的最后修改时间（2026-11-19）；2026-12-01 发现原文更新：新增 Bot 自行把定时例程改到事件触发上的说明，以及建议例程的 Suggested routine 卡片；标题改句首大写，列表项改写；2026-12-07 发现原文更新：新增“What does my Bot read during a check-in?”一节（主 Bot 不定期自行 check-in，读取已连接应用、对话、记忆与例程）；链接由相对地址改为绝对地址，内容不变"
tags: [持续执行, 功能更新]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：Grok Bot 的文档现以 docs.grok.com（SpaceXSI Docs，原 docs.x.ai，现 301 跳转）为准，cursor.com 的文档地址已 308 跳转到这里。直接下载站点提供的 Markdown 版本，去掉了文首的分组标签，以及文末的相关页面列表。原文全文存于本目录的 original.md，网站上不显示，已翻译。2026-12-01 发现原文更新：新增 Bot 自行把定时例程改到事件触发上的说明，以及建议例程的 Suggested routine 卡片。**2026-12-07 发现原文更新**：新增“What does my Bot read during a check-in?”一节；已按新版覆盖 original.md，旧译文移除，待重新翻译。

**内容摘要**：文档说明 Bot 不只等待指令，会发现可代劳的工作并主动提出，也会提醒用户需要注意的事：主 Bot 主动提出接手任务，Gmail 等应用被登出时在聊天中提示并提出重新连接，在 X Chat 中以自己的话跟进对话。Bot 不会自行建立例程，只会建议，桌面端以 Suggested routine 卡片呈现，可接受或忽略。新增内容：主 Bot 还会把定时例程改到事件触发上——当定时例程检查的是触发器能捕捉到的事（如仓库新 PR、Gmail 新邮件）时，例程改为事件发生时运行，只动自己的、开启的、且只汇报发现的例程，不发帖、不发邮件、不改动其他应用，并在聊天中告知改了哪个例程与新的触发条件；这一改动不需事先同意，改完才告知，若用户改回则不再重复移动。主动联系用户的是在侧边栏标星的主 Bot，Team Bot 不能成为主 Bot，但可在需要时在 Slack 线程中请求用户；Bot 先提出、经用户同意后才做，风险操作前仍会询问。关闭该 Bot 的 Notifications 可减少提醒，但不会关闭主动的检查，需要的话联系支持。新增内容：主 Bot 会不定期自行 check-in，在未被要求时读取已连接应用（如 Google Calendar）及对话、记忆与例程，以判断有无值得汇报的事，无事则保持安静；check-in 只能读取已连接应用本就能触及的内容；要把某应用排除在 check-in 之外须断开该应用，且应用为账号级，断开后其他 Bot 也失去该应用。

**保留理由**：1.0 发布文章只概括了主动性，这篇补充了哪个 Bot 会主动联系用户、主动行为的范围以及通知开关的边界；2026-12-01 的更新又补上了 Bot 自行把定时例程改到事件触发上的机制；2026-12-07 的更新补上了 Bot 自行 check-in 时读取哪些内容。

