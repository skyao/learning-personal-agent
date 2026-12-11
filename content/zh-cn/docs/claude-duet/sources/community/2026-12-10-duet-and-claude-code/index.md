---
title: "Claude Duet 与 Claude Code 如何协同"
linkTitle: "Duet 与 Claude Code"
date: 2026-12-10
originalTitle: "Claude Duet and Claude Code: how they work together"
sourceUrl: "https://vanja.io/claude-duet/"
author: "Vanja"
publisher: "vanja.io"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-10
dateNote: "页面主标题为「The Agent That Speaks First」，结构化数据 headline 为「Claude Duet and Claude Code: how they work together」，originalTitle 按后者记"
tags: [连接器, 安全, 实测评测]
products: [claude-duet]
---

{{< source-info >}}

**收录说明**：直接下载后用仓库脚本 extract.py 抽取；头图已下载到 images/，内嵌的 Anthropic 发布影片改为视频链接行，删去文末相关阅读与订阅区，去掉链接中的 ref 跟踪参数。作者明确写明未跑过 Duet 会话（「I haven't run a Duet session」、给出的提示词未在 Duet 中测试，Duet 行为部分来自 Anthropic 页面），只在本机核查了 Claude Code 与桌面应用；文中额度表为 11 月旧口径（每周 500 美元、总额最高 3,500 美元、仅限 11 月 23 日前已有 Duet 与付费套餐的部分美国账号），未反映 12 月 10 日新推出的 12 月优惠。原文全文存于本目录的 original.md，网站上不显示，待翻译。

**内容摘要**：作者梳理 2026-12-10 Duet 退出研究预览后的开放情况（Pro、Max、Ultra、Team，153 个国家，EEA、英国和瑞士除外，Team 通常 12 月 17 日自动开启，默认 Opus 5.5，与 Claude、Claude Code 共用额度池、后台工作计入每周而非五小时限额），并给出一个首次会话的八步流程，其中具体提示词为作者自拟、未在 Duet 中跑过。Duet 可启动云端 Claude Code 会话，也可经 Remote Control 给本机已运行会话发消息；作者指出 Anthropic 两处对审批的描述不一致（发布文称无需每次权限卡、由 Auto mode 逐条检查，帮助文档称设计为先问、除非选择始终允许），且 Claude Code 的更新日志与文档从未提及 Duet，没有 Duet 命令、标志、设置、hook 或插件，也无文档说明 Duet 会加载本地 MCP 服务器、技能或 hooks。作者在本机核查：Claude Code 2.1.341 的帮助无 Duet 命令、缓存的更新日志零次提及 Duet，Claude 桌面应用则有 Duet 邀请与密码管理器路由。结论是让 Duet 负责在邮件、日历和聊天中发现工作、让带 hooks 与评审门的 Claude Code 做事，并给出围栏建议（只给一个具名 Remote Control 会话、不用 bypass 权限模式、保留审批卡等）；文末附三项带概率的猜测（Claude Code 文档 2027-03-31 前提及 Duet 65%、EEA 等地 2027-06-30 前开放 55%、2027-12-31 前推出公开 API 或 SDK 25%）。

**保留理由**：已收资料中对 Duet 与 Claude Code 协同关系最系统的独立梳理，含审批口径矛盾、Claude Code 侧零文档的核查和提示注入围栏建议；作者未实跑 Duet，结论属基于官方文档的分析。
