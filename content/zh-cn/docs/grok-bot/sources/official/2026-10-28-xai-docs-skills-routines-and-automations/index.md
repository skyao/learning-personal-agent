---
title: "文档（docs.x.ai）：技能与例程"
linkTitle: "docs.x.ai：技能与例程"
date: 2026-10-28
originalTitle: "Skills and routines"
sourceUrl: "https://docs.grok.com/grok-bot/skills-routines-and-automations"
altUrls: ["https://docs.x.ai/grok-bot/skills-routines-and-automations"]
author: "未署名"
publisher: "SpaceXSI（Grok Bot 文档，docs.grok.com）"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-01
updatedAt: 2026-12-01
dateNote: "文档不标发布日期；日期取页面结构化数据中的最后修改时间（2026-10-28T00:00:00Z）；2026-11-28 发现原文更新：新增两点：团队成员可让 Bot 把技能只存给自己（Bot 日后被共享时技能随之共享）；Team Bot 的例程菜单新增 Who can use this routine?，可选 Only me 或 Everyone with access；2026-12-01 发现原文更新：触发器细节（种类、收窄条件、webhook、限额）移至新参考页 Routine triggers，本页改为讲如何让 Bot 选定触发器并保存例程；手机端例程入口改为指向 Grok Bot for Mobile；「Design routines for trust」改称「Best practices」；Plans and billing 改为指向 FAQ 的 How much does Grok Bot cost?"
tags: [持续执行, 功能更新]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：Grok Bot 有两套官方文档：cursor.com 上的一套已在 2026-11-05 收入，这一页属于 docs.grok.com 上的另一套（SpaceXSI Docs，原 docs.x.ai，现 301 跳转）。直接下载站点提供的 Markdown 版本，去掉了文首的分组标签。旧笔记 learning-ai-agent 引用过这一页，2026-11-06 复核后收入。帮助页「例程」和 cursor.com 文档「Work」与这页部分重合。原文全文存于本目录的 original.md，网站上不显示，待翻译。2026-12-01 发现原文更新：触发器细节（种类、收窄条件、webhook、限额）移至新参考页 Routine triggers，本页改为讲如何让 Bot 选定触发器并保存例程。

**内容摘要**：技能是跨 Bot 共享的私有库，可以发布给团队；团队成员也可以让 Bot 把技能只存给它自己，该 Bot 日后被共享时技能随之共享。Teach a task 可以录屏演示一个流程（最长 10 分钟、不录麦克风），生成技能草稿。例程可以按定时触发，也可以在应用中发生某件事时触发；触发器的完整列表、每种触发的收窄条件与限额数字已移至新参考页 Routine triggers，本页只讲如何让 Bot 选定触发器并保存例程：告诉负责的 Bot 事件与期望的回应，由 Bot 挑选触发器。在 Team Bot 上，例程菜单还可选 Only me 或 Everyone with access，决定例程只为自己运行还是为所有能使用该 Bot 的人运行。新建例程不会立即运行，用 Test 试跑会真实执行并消耗用量；文档提醒高频例程一天就可能耗尽一周用量，例程每小时运行次数的上限见 Routine triggers 的 Limits 表；主 Bot 还可能自行把自己的定时例程改到事件触发上，见 When your Bot takes initiative。

**保留理由**：给出了 Grok Bot 持续执行的触发方式，可以和其他产品的定时、事件机制对照；触发器的种类、收窄条件与限额数字现见新参考页 Routine triggers。
