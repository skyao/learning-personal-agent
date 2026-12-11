---
title: "Claude Duet 入门"
linkTitle: "帮助：入门"
date: 2026-10-30
originalTitle: "Get started with Claude Duet"
sourceUrl: "https://support.claude.com/en/articles/17631495-get-started-with-claude-duet"
altUrls: ["https://support.claude.com/zh-CN/articles/17631495-开始使用-claude-duet"]
author: "未署名"
publisher: "Anthropic"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-10
updatedAt: 2026-12-10
dateNote: "帮助文档不标发布日期；日期取页面结构化数据中的最后修改时间（2026-10-30T17:08:13Z）；2026-11-10 发现原文更新，按新版覆盖原文存档：每个新用户的额度重置次数改为按套餐区分（Pro 三次，Max 与 Ultra 一次），有效期改到 2026-12-15，另说明 Claude Duet 中不提供 Personal Finance；旧译文对应 11-05 版，已移除，2026-11-10 按新版重新翻译；2026-11-28 发现原文更新（结构化数据 dateModified 为 2026-11-26T19:10:50Z），按新版覆盖原文存档：开放地区由美国扩大到美国、印度、印度尼西亚、巴西和日本，邀请可来自候补名单或现有 Claude Duet 用户，「暂不支持」只剩 Enterprise（不再提 Team），删去「Microsoft 365 暂不可用」一句；旧译文对应 11-10 版，已移除，已重新翻译；2026-12-10 发现原文更新：退出研究预览后的大改：开放改为 Pro、Max、Ultra、Team 共 153 个国家（按付费套餐账单国家判定，EEA、英国、瑞士除外），删去候补名单流程，新增 Team 12 月 17 日开启与组织管理、与项目/Claude Code/Cowork 协同、审批卡与长期规则、接管云端浏览器时 Claude 可见内容、暂停后台工作、删除个人与组织数据、Link/Shop Pay 购买一节和 153 国名单；模型改为 Pro 与 Team Standard 固定 Opus 5.5、Max/Ultra 与多数 Team Premium 可切 Fable 5.2 或选努力程度，后台主动工作只计每周限额不计五小时限额，额度重置改为研究预览期已发放者可用、未用 2026-12-15 过期（结构化数据 dateModified 2026-12-10T19:23:25Z）"
tags: [开放与价格, 持续执行, 记忆与上下文, 安全]
products: [claude-duet]
---

{{< source-info >}}

**收录说明**：直接下载。原文全文存于本目录的 original.md，网站上不显示。**2026-12-10 发现原文更新**：退出研究预览后的大改（开放范围、Team 管理、与 Claude Code 协同、审批与长期规则、浏览器接管可见性、暂停与删除数据、153 国名单等，详见 dateNote）；已按新版覆盖 original.md，旧译文移除，待翻译。

**内容摘要**：帮助中心的入门文档，覆盖使用条件、工作方式、获取应用、Team 管理、连接应用、与项目/Claude Code/Cowork 协同、局限、价格与用量、隐私安全与审批、浏览器接管、暂停与删除数据、Link/Shop Pay 购买和开放国家名单。使用条件为 Pro、Max、Ultra 或 Team 套餐（Team 还须组织已开启）和 153 个支持国家之一的 Claude 账号（按付费套餐账单国家判定，EEA、英国、瑞士除外），Enterprise 可申请私有 beta；Team 于 2026-12-17 自动开启，所有者可提前开启或保持关闭，并可决定 Duet 能否使用成员各自的聊天、项目、Claude Code 会话和 Cowork 任务。它每隔几小时检查已连接应用、早上发简报，任务统一在 Tasks 标签页，可搜索过去聊天，并可启动 Claude Code 会话或给项目发更新，设计为给会话、任务或项目发消息前先问、除非选择始终允许，本机机会话可能先要求把聊天限定于受信任设备。局限包括：Pro 与 Team Standard 不能选模型（固定 Opus 5.5），Max、Ultra 与多数 Team Premium 可切 Claude Fable 5.2 或选努力程度（消耗限额更快）；按间隔检查可能错过紧急事项；部分连接器如 Slack 功能受限；不提供 Personal Finance；证券交易、账户间转账、访问他人账户等即使批准也不允许。价格为包含在套餐内不另收费，后台主动工作（晨报、检查）计入每周限额但不计五小时限额，达到限额时晨报与检查暂停、例行程序等仅在开启用量额度时继续，研究预览期已发放的额度重置未用者于 2026-12-15 过期。审批方面，决策卡附推荐，可选 Allow once 或设长期规则，小改动可不问，例行程序不会总是先问但 auto mode 检查重要操作，付款即使在例行程序或有规则时也设计为先问；接管云端浏览器期间 Claude 不观看，交回后它能读页面上未提交的内容并使用已保存的登录等站点数据，浏览器会尝试隐藏其识别出的密码、卡号等字段但可能漏检。

**保留理由**：列出了发布文中没有的具体限制（模型选择按套餐区分、后台工作计入每周而非五小时限额、浏览器交回后的可见性）和 Team 管理、删除数据等规则，是 Claude Duet 当前能力边界的官方依据。
