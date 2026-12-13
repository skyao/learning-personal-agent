---
title: "Microsoft Autopilot：实际效果与可靠性"
linkTitle: "实际效果与可靠性"
weight: 120
analyzedAt: 2026-12-13
sourcesUntil: 2026-12-12
description: >
  截至 2026-12-04 的资料，Autopilot 云端预览仍没有独立实测、用户反馈或完成率数据；新增的证据都来自微软：12-03 的官方已知问题文档列出 6 条设置与运行问题（多为激活、可见性、静默停止）和 7 项当前限制，Ignite 专场披露逐项审批时约四分之一的请求过期无人回答、Autopilot 之间对话失控、实习生说服 Autopilot 订错会等内部经历，一位微软 IT 经理称省时只是估算。应用卡不公布通过率；额度用完时静默停止仍是文档明说的失败方式。12-08 至 12-11 出现第一份微软以外的实测（新西兰一位 MVP 的租户）：浏览器连不上、同一问题在两个对话里答案不同。
---

## 概要

- 第一份微软以外的云端预览实测出现在 12-08 至 12-11：新西兰的 Microsoft MVP Mark Smith 在自己的租户里用了三天，写了三篇（[认识 Ray：上手记]({{< relref "/docs/microsoft-autopilot/sources/community/2026-12-08-set-up-copilot-autopilot-meet-ray" >}})、[Autopilot 背后有什么]({{< relref "/docs/microsoft-autopilot/sources/community/2026-12-09-what-is-behind-copilot-autopilot" >}})、[Autopilot 浏览器打不开]({{< relref "/docs/microsoft-autopilot/sources/community/2026-12-11-copilot-autopilot-browser-access" >}})）。最明显的问题是浏览器用不了：12-11 在同一个 Edge 窗口里，Cowork 六秒内答出页面内容，Autopilot 只回「Blocked」；另一个问题是同一个问题在两个对话里答案不同。仍没有完成率数据；在此之前的使用证据全部是微软员工或官方渠道的自述，加上 2026-06 对前身 Scout 桌面预览 0.22 版的试用。
- 12-03 的官方已知问题文档列出 6 条问题：激活向导卡在支出策略一步、在插件或智能体页创建失败、激活后一两天仍看不到、额度用完时停止响应且无提示、全组织设置无法完成（需检查 SharePoint 的个人网站创建权限）、界面卡在「正在设置…」；另列 7 项当前限制。12-12 的更新又加了一条：管理员在支出策略里看不到 Autopilot 复选框，原因是管理员账号本身没有加入 Frontier（[文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}})）。问题集中在开通与计费，没有涉及任务质量。
- Ignite 专场披露的内部经历：逐项审批时用户 99% 选允许，但约四分之一的请求过期无人回答、工作因此停下，这是引入自动复核（CrossCheck）的原因；Autopilot 之间对话「没完没了」，多人协作因此暂不推出；一名实习生说服 Autopilot 在主讲人休假时订了早上 7:00 的会。
- 应用卡列出评估领域，「不公布定量通过率」；评估中的次优结果包括收件人错误、缺乏依据的说法、工作未完成、遵循被注入的指令。
- 文档把「做了」与「做成了」分开：审批不证明已执行，停止不证明已回滚，工作区里的文件不等于已保存的交付物。
- 微软 IT 经理 Desmond Lam 称通讯制作由约四天降到约半天，但明说没有做过前后对照测量；Ars Technica 认为微软护栏在防范错误和失控行为上的有效性「仍有待证明」。

## 只有官方的评估说明

应用卡说明评估是内部场景评测，覆盖任务完成、连贯性、抗提示注入、动作授权、信息泄露等领域，评估为文本场景；结果受用例、测试夹具、模型和配置限制，「不保证生产行为」，也不构成合规认证；「本卡片不公布定量通过率」（[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})）。评估中出现的次优结果包括收件人错误、缺乏依据的说法、工作未完成和遵循被注入的指令（[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})）。

官方列出的局限（[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})、[Autopilot 要求]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-requirements" >}})、[Autopilot 常见问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-faq" >}})）：

- 可能误解含糊或过于宽泛的指令；可能把请求解释得比本意更宽，如清理旧文件（[Autopilot 审查操作]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-approval" >}})）。
- 对高度复杂、相互依赖很多的多步工作，性能可能下降。
- 自动审查可能出错。
- 后台工作依赖已授权访问和可用服务，待处理审批、缺失权限或服务问题都可能阻塞计划运行；不保证不中断或在特定时间完成。

## 「做了」不等于「做成了」

| 说法 | 来源 |
| --- | --- |
| 审批授权了一项操作，但不证明该操作已完成 | [Autopilot 常见问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-faq" >}}) |
| 停止请求不证明已开始的操作已被取消或回退 | [Autopilot 常见问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-faq" >}})、[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}}) |
| 位于 Autopilot 工作环境中的文件未必已上传或共享；报告部分完成时重试前需复核 | [使用 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-use" >}}) |
| 查看收件箱、跟踪承诺得到的清单不是完整记录；中间文件不能证明存在可访问的交付物 | [Autopilot 场景]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-scenarios" >}}) |
| 在 Edge 中操作后，依赖结果前到该站点核实 | [Edge 浏览器]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-edge" >}}) |

Tech Community 博文作者也写「可靠性与能力同样重要」：准备回复与发送是两回事，找到时间与确认会议是两回事；他的示例中，清空日历时 Autopilot 保留了重复系列而不是永久取消；Autopilot 还为 Teams 中未回复的对话准备了 40 份回复草稿，放进私有可编辑队列（[Tech Community 博文]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-trusted-personal-teammate" >}})）。这些是官方博文作者的自述，不是独立测试。

## 静默失败

用户不在支出策略覆盖内或策略达上限时，Autopilot 停止自动化和监控、不响应新请求，且不向用户显示说明；界面不显示剩余额度（[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})、[使用 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-use" >}})、[Autopilot 常见问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-faq" >}})）。12-03 的已知问题文档仍写「Autopilot 目前不会为此显示消息」（[文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}})）。提示词 DLP 阻止时只显示通用错误（[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})）。管理员文档建议排查访问时不要让用户反复创建代理（[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})）。

推断：文档对失败方式写得细，说明预览期预期的主要风险是「静默不做」和「做了但没送达」；任务层面的成功率仍无从判断。The Neuron 关心的正是它需要多少照看、积累几周上下文后的表现（[The Neuron 11-17]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-17-neuron-ignite-autopilot-today" >}})）。

## 前身的实测

2026-06 Copilot at Work 对 Scout 桌面预览 0.22 版的试用中，跨租户安排会议、CRM 管道检查、十分钟生成每周 AI 新闻摘要都端到端完成，文中没有失败记录；同时记下重装后部分记忆和自动化不保留等问题（[Copilot at Work]({{< relref "/docs/microsoft-autopilot/sources/community/2026-06-06-copilotatwork-scout-not-just-assistant" >}})）。The Neuron 的「设置毫无摩擦」来自 Shahine 亲自操作的演示（[The Neuron 06-08]({{< relref "/docs/microsoft-autopilot/sources/media/2026-06-08-neuron-scout-openclaw-moment" >}})）。这些针对的是桌面应用，不能直接推到云端 Autopilot。Forrester 的 Pollard 认为 LLM 智能体仍在目标对齐、多步推理漂移和工具误用上吃力（[Computerworld]({{< relref "/docs/microsoft-autopilot/sources/media/2026-06-02-computerworld-scout-autonomous-agent" >}})）。

## 官方的已知问题清单

「Autopilot 已知问题与限制」（Learn，12-03）是官方第一次集中列出问题（[文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}})）：

| 现象 | 文档给出的原因或处理 |
| --- | --- |
| 激活向导在支出策略一步无法继续，或不识别已有策略 | 由全局管理员完成激活 |
| 在插件或智能体页创建 Autopilot 失败 | 改在 Copilot 主页创建 |
| 已激活并加入支出策略，用户仍看不到 Autopilot | 变更可能需要一两天生效；检查用户是否同时在激活组和支出策略中 |
| Autopilot 停止响应或停止运行例程 | 支出策略额度可能已用完，「Autopilot 目前不会为此显示消息」；检查用量并设提醒 |
| 设置对组织中任何用户都无法完成 | 每个 Autopilot 有自己的账户和 OneDrive，需在 SharePoint 中允许「创建个人网站」并检查 OneDrive 根站点的默认访问 |
| 界面停在「正在设置…」「正在重新连接到你的工作区…」「我们目前无法确认你的 Autopilot」 | 关闭重开；一天后仍卡，按「设置无法完成」处理 |

同一页列出的当前限制：群组场景未完全支持（为所有者的一对一对话设计）、初期仅面向美国并针对英语优化、无法访问本地文件夹或应用、没有模型选择器、记忆无法关闭、eDiscovery 与保留不覆盖 Autopilot 对话、额度用完时没有应用内消息（[文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}})）。文档自称为预发布内容，预览功能「未必会正式发布」（[文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}})）。

这份清单都是开通、可见性和计费层面的问题，没有涉及任务完成质量、误操作或提示注入。社区作者此前对 Scout 桌面版也报告过类似的开通摩擦：缺少某个管理员关卡时「登录会失败，且产品内没有任何明确的原因提示」，多数 Learn 文章停在 8 月 21 日的版本（[Scout 企业部署治理]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-18-microsoft-scout-enterprise-deployment-governance" >}})）。

## 微软内部的经历

Ignite 专场「跟进到底」（11-17）的讲者讲了几件内部经历（[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})）：

- **逐项审批行不通。** Adam Sheppard 称最初每个动作都先征求许可，用户 99% 的时间说可以，但「大约四分之一的时间，请求过期无人回答，于是工作就停了下来」；由此引入第二模型自动复核（CrossCheck），见[安全]({{< relref "/docs/microsoft-autopilot/analysis/security" >}})。
- **Autopilot 之间对话失控。** Omar Shahine 说让 Autopilot 互相交谈「刚开始时简直一团糟」；Karl Moukarzel 称多人协作「今天不推出是有原因的」，它们有时「没完没了地说个不停」。
- **被他人说服。** 一名实习生说服 Shahine 的 Autopilot 在他休假期间的周二早上 7:00 订了会；Shahine 反馈后，它记住了 8:00 前不订会。他称 Autopilot 会忽略其他人说的大部分内容，对别人能让它做什么有严格规定。

微软 IT 经理 Desmond Lam 的经验（[五条智能体工作流建议]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-five-tips-building-ai-agent-workflows" >}})）：同样的错误会反复出现，要把经核实的纠正固化为规则；「一个行为可预测、会暴露不确定性、在出问题时能安全停止的工作流才有用」；智能体曾指出事后事件文档中一处未解决的不一致。他估计 IT 贴士通讯的制作由约四天降到约半天，但「我还没有做过带测量的前后对照研究」，不给头条数字。

这些是讲者和员工的自述，场景、样本和失败率都无从核对，不能替代独立实测。Windows Forum 的综述也提醒，TestingCatalog 转述的示例「应视为演示素材，而非有保障的行为」（[向 Frontier 推出]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-17-autopilot-frontier-rollout-windowsforum" >}})）。

## 外部的质疑

Ars Technica 11-18 的 Ignite 报道认为，微软要求企业转而信任它的护栏，「尽管这些护栏在防范错误、失控行为或数据泄露方面的有效性仍有待证明」；报道还提到上一周影响 Exchange Online 和 Teams 的全球服务中断，Nadella 只简短回应「我知道我们还有工作要做」（[Ars Technica 11-18]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-18-copilot-new-os-for-work" >}})）。Autopilot 的后台运行依赖这些服务的可用性（[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})）。

## 第一份外部实测：新西兰租户的三天

Mark Smith（nz365guy.com，Microsoft MVP）12-08 在自己的租户里拿到 Autopilot，给它起名 Ray，三天里写了三篇。这是资料库中第一份微软以外的云端预览实测，单人、单租户，测试内容以设置和探查为主，没有跑长期任务。

| 日期 | 测了什么 | 结果 | 资料 |
| --- | --- | --- | --- |
| 12-08 | 创建与入职 | 设置 10 到 30 分钟，可以离开页面，完成后发邮件和 Teams 通知；随后 Ray 读日历、邮件和 Teams 消息，列出推断的人员、职责和周期性承诺，供用户确认或更正；自动建好邮箱、用户账号和 Entra 代理身份 | [认识 Ray：上手记]({{< relref "/docs/microsoft-autopilot/sources/community/2026-12-08-set-up-copilot-autopilot-meet-ray" >}}) |
| 12-08 | 浏览器 | 让 Ray 用 Edge 打开 example.com，回答没有 Edge 连接 | [Autopilot 浏览器打不开]({{< relref "/docs/microsoft-autopilot/sources/community/2026-12-11-copilot-autopilot-browser-access" >}}) |
| 12-09 | 问它有哪些文件 | 主聊天里 Ray 说无法确认内部文件名；在右侧面板新开对话，同一个问题列出 12 个文件。作者写「I do not know why the answers differ.」，建议遇到「做不到」时从面板新开对话再问一次 | [Autopilot 背后有什么]({{< relref "/docs/microsoft-autopilot/sources/community/2026-12-09-what-is-behind-copilot-autopilot" >}}) |
| 12-09 | 跨对话记忆 | 在一个对话里让 Ray 往 USER.md 写一行，新对话能读回；作者没有亲自打开文件核对 | [Autopilot 背后有什么]({{< relref "/docs/microsoft-autopilot/sources/community/2026-12-09-what-is-behind-copilot-autopilot" >}}) |
| 12-11 | 浏览器并排对比 | 管理中心的「Browser use in Microsoft Copilot」与 Edge 中允许 Copilot 使用浏览器的设置都已打开；同一个 Edge 窗口里 Cowork 六秒内答出页面标题和首句，还在另一个网站找到联系表单、正确列出字段与必填项（没有提交），Ray 返回「Blocked: no Edge connection is available to me in this chat.」 | [Autopilot 浏览器打不开]({{< relref "/docs/microsoft-autopilot/sources/community/2026-12-11-copilot-autopilot-browser-access" >}}) |

作者的评价分两面：Ray 回答浏览器不可用时「It did not guess what was on the page」，没有编造页面内容，也没有换别的办法抓取（[Autopilot 浏览器打不开]({{< relref "/docs/microsoft-autopilot/sources/community/2026-12-11-copilot-autopilot-browser-access" >}})）；但他认为浏览器在 Anthropic、OpenAI 和微软自己的 Cowork 里都早已有了，Autopilot 依托的 OpenClaw 本身也有浏览器工具，「Microsoft is not a start-up.」，已经在其他产品里能用的能力应该随首个版本到来（同上）。12-10 微软通知管理员，Cowork 的浏览器使用将默认开启，Frontier 租户从 12-15 起，其他租户从 1 月下旬起；作者指出「That notice does not mention Autopilot.」（同上）。官方已知问题页对此的说法是：在组织启用时，Edge 浏览器使用在预览期间逐步推出（[文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}})）。

推断：这三篇与已知问题页指向同一类问题：能力按租户、按功能分批开放，用户界面不告诉用户某项能力是否已经到达，答案还会随对话不同而变。这与本页关于「做了」不等于「做成了」的那一节一致，只是这次的不一致发生在智能体描述自己的时候。

## 资料缺口

- 除 Mark Smith 单租户三天实测外的独立实测与用户反馈；任何口径的完成率、出错率。
- 数周以上的独立长期使用报告（现有只有微软员工的自述）。
- 应用卡评估的定量结果；CrossCheck 上线后审批过期率的变化。
- 已知问题清单之外的任务层面缺陷（误发、误删、注入）有无官方记录。
- 浏览器使用到达 Autopilot 的时间；两个对话答案不一致的原因。

## 主要资料

- 官方：[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})（评估与局限）；[文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}})（已知问题与限制）；[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})（内部经历）；[五条智能体工作流建议]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-five-tips-building-ai-agent-workflows" >}})（员工经验）；[Autopilot 要求]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-requirements" >}})、[Autopilot 常见问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-faq" >}})、[使用 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-use" >}})、[Autopilot 场景]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-scenarios" >}})、[Edge 浏览器]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-edge" >}})、[Autopilot 审查操作]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-approval" >}})（结果核实）；[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})（静默失败）；[Tech Community 博文]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-trusted-personal-teammate" >}})（作者自述）。
- 媒体：[Ars Technica 11-18]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-18-copilot-new-os-for-work" >}})、[The Neuron 11-17]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-17-neuron-ignite-autopilot-today" >}})、[The Neuron 06-08]({{< relref "/docs/microsoft-autopilot/sources/media/2026-06-08-neuron-scout-openclaw-moment" >}})、[Computerworld]({{< relref "/docs/microsoft-autopilot/sources/media/2026-06-02-computerworld-scout-autonomous-agent" >}})。
- 社区：[Copilot at Work]({{< relref "/docs/microsoft-autopilot/sources/community/2026-06-06-copilotatwork-scout-not-just-assistant" >}})（前身实测）；[向 Frontier 推出]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-17-autopilot-frontier-rollout-windowsforum" >}})（演示边界）；[Scout 企业部署治理]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-18-microsoft-scout-enterprise-deployment-governance" >}})（Scout 开通摩擦）；[认识 Ray：上手记]({{< relref "/docs/microsoft-autopilot/sources/community/2026-12-08-set-up-copilot-autopilot-meet-ray" >}})、[Autopilot 背后有什么]({{< relref "/docs/microsoft-autopilot/sources/community/2026-12-09-what-is-behind-copilot-autopilot" >}})、[Autopilot 浏览器打不开]({{< relref "/docs/microsoft-autopilot/sources/community/2026-12-11-copilot-autopilot-browser-access" >}})（新西兰租户三天实测）。
