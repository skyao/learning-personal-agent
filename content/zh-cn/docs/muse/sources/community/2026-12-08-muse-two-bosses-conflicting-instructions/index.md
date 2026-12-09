---
title: "两个人给 Muse 下了相反的指令：谁说了算，Meta 没公布规则"
linkTitle: "两人指令冲突谁说了算"
date: 2026-12-08
originalTitle: "Your Wife Told Muse One Thing. You Told It Another. Meta Never Said Who Wins."
sourceUrl: "https://aihomebuilding.com/stories/muse-two-bosses-conflicting-instructions-2026.html"
author: "Catherine Chen"
publisher: "AI Home Building"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-08
tags: [安全, 记忆与上下文]
products: [muse]
---

{{< source-info >}}

**收录说明**：直接下载后用仓库脚本 extract.py 抽取；无内容图片（头图为装饰图未收）；原文全文存于本目录的 original.md，网站上不显示。作者在文末声明未用 Muse 账号做冲突实测，文中四种冲突类型引自 Meta 官方文档与已有用户报道。

**内容摘要**：文章指出 Muse 的设计默认只有一个“老板”，但家庭、收件箱、日历与群聊里有多个能下指令的人，而 Meta 公布的安全架构只规定了 Sentinel 如何判断一个动作是否被允许，没有公布当两条指令冲突时哪一条胜出的规则。作者列出四种常见冲突：长期记忆指令与当下指令相抵、同一住户中另一个人经群聊或邮件下指令、已设定的定时任务与当日的新指令相抵、网页或转发内容中夹带的指令与用户本人的指令相抵。文中引用了 9 月 Inc. 专栏作者称 Muse 读取其 iMessage 的争议与 11 月路透社报道的员工个案，并写明这些个案均有争议、部分属于模型幻觉，不能证明发生了跨用户数据泄露。作者建议把长期指令写清“谁有权改动”、把共享连接器设为只读、把批准授权收窄，并每月清理仍在运行的定时任务。

**保留理由**：这是已收资料中首篇系统讨论多主体指令冲突与 Sentinel 审批边界的独立分析，把“动作是否被允许”与“哪条指令胜出”区分开来；文中对争议个案的限定与“未证明事项”一节写明了证据边界。
