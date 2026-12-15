---
title: "安全放心地使用个人 AI 智能体：消费者须知（新加坡 CSA、GovTech、IMDA 联合提示）"
linkTitle: "新加坡三机构提示原文"
date: 2026-11-06
originalTitle: "Using Personal AI Agents Safely and Securely: What Consumers Should Know"
sourceUrl: "https://www.csa.gov.sg/alerts-and-advisories/advisories/ad-2026-015/"
altUrls: ["https://isomer-user-content.by.gov.sg/36/b21d4369-83bc-4a8c-bbd7-4875c2b07e6c/Using%20Personal%20AI%20Agents%20Safely%20and%20Securely.pdf"]
author: "Cyber Security Agency of Singapore, Government Technology Agency of Singapore, Infocomm Media Development Authority"
publisher: "Cyber Security Agency of Singapore"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-15
tags: [安全, 隐私, 连接器]
products: [muse]
dateNote: "CSA 公告页 AD-2026-015 标注 6 November 2026（页面 dateModified 2026-11-06T08:06Z）；PDF 元数据创建于 2026-11-04；附录 B 的 Muse 界面说明注明截至 2026-11-05。"
---

{{< source-info >}}

**收录说明**：新加坡网络安全局（CSA）公告页 AD-2026-015 只有一句说明和 PDF 下载链接，正文全在 8 页 PDF 里；PDF 直接下载后用 pdftotext -layout 抽取，再用脚本整理成 Markdown：标题、列表、附录 A 的表格和附录 B 的分节按版式还原，脚注 1 改为 Markdown 脚注，五处链接按 PDF 的链接注释补回；附录 B 里几个界面图标是图标字形，抽取后为空白括号，原样保留。脚注所链的 ad-2026-005 是 CSA 另一份 OpenClaw 提示，不是本篇。正文开头把 Dots、Hermes、Muse、Grok Bot、OpenClaw 列为个人智能体的例子，只有 Muse 在附录 B 中具体讨论，所以 products 只列 muse。海峡时报对本提示的报道见 /docs/industry/sources/media/2026-11-06-straits-times-singapore-agent-advisory。政府机构的发布按来源类型规则归 media。原文全文存于本目录的 original.md，待翻译。

**内容摘要**：CSA、GovTech、IMDA 11 月 6 日联合发布面向消费者的个人 AI 智能体使用提示。提示称智能体可代用户连接应用和账户、浏览网站、管理邮件和预订，也可能泄露敏感信息、犯错、做出用户没有想要的操作，还可能在后台持续工作、被恶意网站或消息诱骗；用户仍要对自己如何使用 AI 智能体负责，视情况和法律也可能承担法律责任。五个步骤：一、限制访问范围（只连接必要的应用和账户，先从低风险的备用邮箱开始，避开银行、政府、医疗账户，不交出用户名、密码、OTP 等凭据，Singpass 认证自己完成，可用单独邮箱接收 OTP，限定到特定文件夹，不分享信用卡，记录给出过的所有访问权限）；二、掌控重要操作（从受限或只读权限开始，有重大影响的操作先请求许可，选一次性批准而不是 always-allow，用应用层设置管权限而不只靠聊天指令，定期撤销、查看活动记录）；三、了解信息如何使用和存储（收集什么、分享给谁、保留多久，断开账户或停用后怎样，训练与广告设置，持久记忆形成的画像）；四、防范诈骗者与恶意行为者（盯着智能体浏览、只让自己能下指令、不拉进不可信的群聊、强认证、只用官方来源与可信插件；出事时停止、断开、检查改动、清理记忆与插件并撤销凭据、上报），附求助渠道；五、顾及他人（尊重他人信息、标明消息由智能体发出、不让智能体绕过付费墙或登录限制）。附录 A 列出各家智能体中常见的设置名称（Connectors、Permissions、Always allow、Activity log、Memory、Reset、Skills/Plugins/Custom connectors 等）。附录 B 以新加坡 iOS v14.1、Android v14.0 的 Muse 为例逐步演示：Connectors 的开关；同一 Meta 账户中心的 Facebook、Instagram、Threads 会自动连接到 Muse；Meta 称不审核自定义连接器；连接时可选只读或读写删除；网页访问默认值有「Always ask」「Ask for some actions」两档，能接触重要账户时应选前者；批准选项有 Allow once、Allow for this task、Allow for this site、Always allow，选后者后同一任务、网站或连接器的类似操作可不再询问；聊天说法与 Activity log 不一致时以 Activity log 为准；默认会用互动训练模型，可在 Data controls 关闭；/memory 文件夹与 MEMORY.md 存有关于用户的事实与偏好；重置不可撤销，也不会撤回已做的操作和已分享的信息。附录注明不构成对 Muse 或 Meta 的认可，也不是对其安全或隐私的评估。

**保留理由**：这是政府机构就消费级个人智能体发布的使用提示原文，比海峡时报的报道多出附录 A 的设置名称对照和附录 B 的 Muse 逐项演示（自动连接 Meta 账户、自定义连接器不审核、四档批准范围、网页访问默认值、Activity log 优先），可直接用于各产品授权设计与默认值的对照。
