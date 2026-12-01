---
title: "Copilot Autopilot：当 AI 决定什么需要你批准"
linkTitle: "Autopilot 审批三档"
date: 2026-11-21
originalTitle: "Copilot Autopilot: when AI decides what needs your approval"
sourceUrl: "https://platformforgelabs.com/blog/copilot-autopilot-approval-model"
author: "Sebastian Sochacki"
publisher: "PlatformForge Labs"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-11-30
tags: [安全]
products: [microsoft-autopilot]
dateNote: "日期按文中状态栏「Status, 21 November 2026」记；JSON-LD 的 datePublished 与 dateModified 均为 2026-11-21"
---

{{< source-info >}}

**收录说明**：本轮检索新发现，日期在窗口外边缘，按补收处理；直接下载全文，依据 extract.py 抽取并对照原页核对，删去页首导航、订阅提示、文章目录、文末作者卡片、相关文章与评论区，保留封面图并本地化至 images/；文末列出 8 篇微软官方来源。

**内容摘要**：Autopilot 是微软 9 月发布、11 月 17 日起向 Frontier 客户推出的常驻智能体，用户设定名称、角色与目标后，它在后台持续工作数日乃至数周，无需每次提示。文章指出其审批模型是「AI 审查 AI」：第二个模型在每个有后果的操作执行前对照用户目标审查，只有不匹配或无法核查时才弹出审批卡，分为读、搜、起草直接运行，发送与修改等由审查模型决定，支付等敏感浏览器操作一律须人工批准三档，且本版本中用户与管理员均无法配置该审查。文中肯定三项设计：没有「始终允许」、邮件或文档中注入的指令不构成授权、支付始终由人决定；同时提醒中间档的关键在于目标措辞是否与操作「匹配」，未读先发的对外消息是该档位的实际风险。IT 目前可控的包括 Frontier 准入、Entra Agent ID 与具名经理、用量与预算、Agent 365 可见性，尚不可控或不可靠的包括审查模型设置、完整审计记录、标签与 DLP 覆盖，以及 Frontier 体验不含 HIPAA 商业伙伴协议。文末给出四周试点方案：选 3–5 名从事内部协调工作的志愿者，先设预算与目标写法约定并做过度共享检查，四周内量度审批卡与未弹卡操作、用户本想审批的操作、每项操作所用身份、生成文件的标签，并用合成数据做注入测试。

**保留理由**：首篇专写 Autopilot 审批三档机制的独立分析，把「无常驻批准、注入指令不授权、支付必人工」等要点提炼为可核查的四周试点方案，是已收官方审批文档之外唯一系统讨论审查模型不可配置这一限制的资料。

---
