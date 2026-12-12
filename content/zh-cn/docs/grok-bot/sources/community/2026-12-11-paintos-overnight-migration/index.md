---
title: "我去睡觉，一个 Bot 干了 40 小时的活"
linkTitle: "过夜迁移 QuickBooks"
date: 2026-12-11
originalTitle: "I went to bed. A bot did 40 hours of work."
sourceUrl: "https://www.paintos.com/blog/overnight-migration/"
author: "Chris Kiefer"
publisher: "paintOS"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-12
tags: [实测评测, 持续执行, 运行环境]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：直接下载后用 extract.py 抽取，去掉栏目名与文末获客推广。发布方为向油漆公司销售 AI 簿记服务的厂商，成本数字为作者自述、未经独立核实。原文存于 original.md，待翻译。

**内容摘要**：作者把一家客户约 1 GB 的 QuickBooks Desktop 公司文件备份交给 Grok Bot，目标是睡醒前迁入 HubSpot；Bot 自行判断需要运行 QuickBooks Desktop，在其 Google Cloud 账号里以约每小时 0.34 美元开了一台虚拟机。作者预先指示「所有问题的答案都是 yes」，并设第二个 Bot 每小时检查迁移 Bot（自述实际只检查一次、批准了一项等待事项）。次日数据已入 HubSpot 且核对无误；作者估算约 30 分钟提示换来 36–40 小时工作量，此前同类迁移外包价约每次 3000 美元，次日即把同一流程复用到第二家客户。作者同时说明该客户尚未启用 HubSpot、属低风险可重跑场景，不会以同样方式放手真实账簿。

**保留理由**：一手长时任务实测，披露了官方资料没有的执行细节——Bot 自行在用户云账号开通虚拟机、第二 Bot 监督/批准、预授权「全部 yes」的用法及作者的风险边界判断。
