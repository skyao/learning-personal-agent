---
title: "Grok Bot 与 Claude Duet 六项真实工作任务实测：25 比 16"
linkTitle: "六任务实测：25 比 16"
date: 2026-11-28
originalTitle: "I Tested Grok Bot and Claude Duet on 6 Real Work Tasks. The Winner Depends on the Job."
sourceUrl: "https://medium.com/@raghavendran_c/i-tested-grok-bot-and-claude-duet-on-6-real-work-tasks-the-winner-depends-on-the-job-22b1a84578a0"
author: "DiapersAndDeploys"
publisher: "Medium"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-03
tags: [实测评测, 持续执行, 安全]
products: [grok-bot, claude-duet]
---

{{< source-info >}}

**收录说明**：原站直接下载返回 403、Wayback 无快照，改用 Medium RSS（`feed/@raghavendran_c`）取得全文并用 extract.py 抽取；标题层级按正文规则降级（h3→h2，副标题改为普通文本），删去文末统计像素；15 张截图已本地化到 `images/`（单张均 ≤600 KB），Grok Bot 一侧为作者重绘的干净版本、Duet 一侧为真实截图，原文如此。作者署名为 DiapersAndDeploys（Medium 显示名），账号为 @raghavendran_c。

**内容摘要**：作者（东京 Japan AI 技术负责人）于 2026 年 11 月 28 日星期六晚给 Grok Bot 与 Claude Duet 下达相同的六项技术负责人晨间任务——晨间简报、收件箱分拣与两封草稿、会议准备、下周日程与 1:1 约时间、Hacker News 前五 AI 智能体新闻、每日 9 点静默值守——只读不发送，每项按 1–5 分打分并附双方截图，总分 Grok Bot 25/30、Duet 16/30，分轮为 4–3、4–2、4–2、5–2、4–4、4–3。作者明确指出分差主要是接线差别而非智力：Grok Bot 接入了工作 Gmail、日历与 Slack，Duet 只有 Slack 与个人 Gmail，因而会议准备与日程两轮完全无法完成；仅算 Duet 能真正尝试的四轮，均分 3.0 对 4.0，差距缩小但仍存在。两处值得注意的对照：Duet 在无人提示下主动推送了 8:47 的待办清单并抓住了 Grok Bot 漏掉的仓库权限 Slack 消息，但它未经确认就真实创建了定时任务；Grok Bot 的值守方案只停留在设计层面，作者认为“先设计再确认”更适合需要审核的常驻任务。

**保留理由**：这是六项真实工作任务的一手同题实测，逐轮给分并坦白了接线不均、Grok Bot 协助跑测试等全部不利条件，是已收资料中少有的带方法论自觉的社区长测；Duet 未经确认创建定时任务一事是权限设计的一手证据。
