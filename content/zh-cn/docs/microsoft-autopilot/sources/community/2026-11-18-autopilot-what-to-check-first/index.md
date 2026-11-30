---
title: "Copilot Autopilot：启用前先核查什么"
linkTitle: "启用前核查"
date: 2026-11-18
originalTitle: "Copilot Autopilot: what to check first"
sourceUrl: "https://www.edgedevops.net/blog/copilot-autopilot-before-you-turn-it-on"
altUrls: []
author: "未署名"
publisher: "CuttingEdge DevOps"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-11-28
tags: [安全, 开放与价格, 发布]
products: [microsoft-autopilot]
---

{{< source-info >}}

**收录说明**：CuttingEdge DevOps 的独立核查文章，浏览器抓取（原站为 JS 渲染页面，直接下载只得到应用壳）；对照官方管理文档逐项核查 Ignite 公告；文末「Other AI news」一节为与 Autopilot 无关的两则行业短讯，照录；文末有该公司服务接洽段落；五张截图已本地化；文内部分链接目标在抓取结果中只给了域名，未能还原的按纯文本保留，微软 Ignite 主稿、9 月 25 日新 Copilot 公告、Book of News 三处已按本站已收页面补全链接。

**内容摘要**：文章对照微软官方管理文档核查 Ignite 公告：Autopilot 仅向 Frontier 预览开放，需 Microsoft Copilot 许可，管理员在 Microsoft 365 管理中心开启。Frontier 预览不在 HIPAA 业务伙伴协议覆盖内，也不符合 ISO 27001、ISO 27002 与 ISO 27018，预览功能可能被修改、暂停或停用。作者确认在微软官方页面查不到 Autopilot 价格，只确认其走 Copilot Credits 按量计费、最终定价未公布。文章给出启用前六条建议：确认 Frontier 是否已开、先从一人试点、受监管工作暂不进预览、先设支出上限、定好具名经理、告知可能收到智能体邮件的客户与供应商。

**保留理由**：逐项对照官方管理文档的独立核查，明确指出 Frontier 预览的合规边界与价格缺失，给出可操作的启用前清单。

---

微软表示，已开始推出一款 AI 智能体，即使没人要求它工作，它也会在你的 Microsoft 365 账户中持续工作。在 11 月 17 日的 Ignite 大会上，微软发布了 Autopilot，其 [Copilot 博客](https://www.microsoft.com/en-us/copilot/blog/2026/11/17/copilot-at-microsoft-ignite-expanding-whats-possible-with-intelligence-built-for-work/) 称之为「专属于你、始终在线、为你工作的可信自主智能体」。微软销售 Copilot，因此我们对照微软自己的管理文档核查了这份公告。下面是微软所说的 Autopilot 的功能、今天谁能开启它，以及我们会首先查看的设置。

## 微软所说的 Autopilot 功能

![Microsoft Copilot 博客段落，称 Autopilot 存在于你的租户中，可以查看 Teams 频道、跟进邮件、处理周期性工作，无需等待提示](images/img-01-558130.webp)

截图：微软 Ignite 大会上的 Copilot。来源：Microsoft

在 11 月 17 日的 Copilot 博客文章中，微软 AI at Work 首席营销官 Jared Spataro 写道，Autopilot「存在于你的租户（tenant）中，拥有自己的身份、记忆和工具」。他写道，人们可以在 Teams 和 Outlook 中 @ 提及它，「就像一位同事」，而且「它可以查看 Teams 频道、跟进邮件、处理周期性工作、管理项目」，无需等待提示。他举的例子是供应商评审，Autopilot 会「自行处理准备、会议和跟进，直至联系利益相关方获取最新进展」。

同样出自 Spataro 的微软 9 月 25 日[新 Copilot 公告](https://blogs.microsoft.com/blog/2026/09/25/introducing-the-new-copilot-with-home-code-and-autopilot/)称，Autopilot「以前叫 Scout」，而且「由云端托管，因此在你睡觉或注意力在别处时，它仍会持续工作」。

微软首席执行官 Satya Nadella 在 Ignite 主题演讲中称 Copilot 为「新的工作操作系统」，称 Autopilot 为「24×7 持续推进你工作的自主智能体」。同一场主题演讲称，「全部 Office」如今已内置于 Copilot。Spataro 的文章称，Copilot 中的 Office 已正式发布（generally available），微软的 [Book of News](https://news.microsoft.com/events/ignite/2026/book-of-news/) 称，可让员工通过描述来构建应用的 Copilot Code「将于 12 月正式发布」。

## 微软所说的今天谁能使用 Autopilot

![Microsoft Learn 要点，称加入 Frontier 不需要 Copilot 许可，但用户需要 Microsoft Copilot 许可才能使用面向 Copilot 的 Frontier 功能](images/img-02-369533.webp)

截图：开始使用 Microsoft Frontier 计划。来源：Microsoft

Autopilot 并非对所有人开启。Spataro 的文章称，它「今天开始向 Frontier 客户推出」，Book of News 称，「Autopilot 正通过 Frontier 计划推出」。

微软的管理文章《开始使用 Microsoft Frontier 计划》解释了 Frontier 是什么。文章称，Frontier「让组织在 Microsoft 365 的创新与新兴功能正式发布之前即可预览使用这些功能」，它是可选加入的，而且「Frontier 功能属于预览版，可能会发生变化」。文章称，开启它需要 AI 管理员、安全管理员或 Office 应用管理员角色，而且「要使用面向 Copilot 的 Frontier 功能，用户需要 Microsoft Copilot 许可，或包含 Copilot 访问权限的许可」。

同一篇文章列出了一些对部分小企业有影响的限制。文章称，「HIPAA 业务伙伴协议（Business Associate Agreement）覆盖范围不包括 Frontier 体验」，「Frontier 功能不符合 ISO 27001、ISO 27002 或 ISO 27018 的要求」。文章还称，预览功能「可能会被修改、暂停或停用」。

我们在微软的页面上找不到 Autopilot 的价格。微软 9 月的文章称，Cowork、Code 和 Autopilot「都按 UBB 计费」，即其按使用量计费（usage-based billing），Learn 文章称，「某些 Frontier 体验可能仅以付费方式提供」。Ars Technica 报道称，Autopilot 将通过 Copilot Credits 计费，而且「最终定价尚未公布」。

## 微软所说的管理员可控制的内容

![Microsoft Learn 中为所有用户或特定用户和组开启 Frontier 的步骤，上方是发布首选项面板，其中「开启 Frontier」开关已设为开启](images/img-03-ed454a.webp)

截图：开始使用 Microsoft Frontier 计划。来源：Microsoft

**微软称 Frontier 是一个开关、两种范围。** Learn 文章称，管理员打开 Microsoft 365 管理中心，依次进入「设置」、然后「组织设置」、再「发布首选项（Release preferences）」，并切换「开启 Frontier（Turn on Frontier）」。旧路径在 Copilot 下、再进入「设置」。无论哪条路径，管理员都要选择「所有用户（All users）」（「所有用户将自动获得 Frontier 功能和智能体」）或「特定用户和组（Specific users and groups）」。文章称，新的发布首选项页面「正在 2026 年 11 月中旬逐步推出，因此你的组织中可能还没有」。

**微软称智能体设置仍然适用。** 文章称，「Frontier 管理控制不会覆盖在管理中心的智能体（Agent）部分中配置的设置」，并指引管理员依次进入「智能体」、再「设置」、再「智能体和插件访问权限」。文章还称，「Frontier 绝不会代表你启用 AI 提供商」。

**微软称每个 Autopilot 都可追踪、可屏蔽。** Spataro 写道，「每个 Autopilot 都有自己的 Microsoft Entra Agent ID 和一位具名经理。IT 可以限定其访问范围，并随时屏蔽它。」他补充道，其「登录和操作都记录在其自己的名下」，Autopilot「可以在关键操作前先征求你的意见」。

**微软称支出可以设上限。** Spataro 的文章称，Agent 365 Cost Management 可让领导者「制定支出政策、限额和主动提醒」，而且「在 Cowork 中，由你的团队设定支出限额」。Book of News 称，Cost Management 中的预测工具「本月已在 Frontier 计划中提供」。

## 我们会在开启前做什么

![深色玻璃建筑顶部、淡色天空映衬下的船形风向标，带有罗盘指针](images/img-04-f34522.webp)

照片：Bob Richards 发布于 StockSnap 的《风向标》（CC0）

这些是我们的建议，不是微软的。

1. **确认 Frontier 是否已经开启。** 打开发布首选项或 Copilot 设置页面，查看谁已加入，即使没人记得曾经开启过。

2. **先从一个人开始，而不是「所有用户」。** 微软的文章提供「特定用户和组」选项。我们会挑选一名员工和一项明确的工作，例如在一个 Teams 频道里追踪逾期未回复的消息。

3. **受监管的工作不要进入预览。** 如果你处理患者数据，或因客户合同需要 ISO 27001，微软自己的文章称 Frontier 不在 HIPAA 业务伙伴协议覆盖范围内，也不符合上述 ISO 标准。我们认为，在正式发布之前，这就排除了它用于这类工作的可能。

4. **在第一个任务之前设定支出限额。** 微软称价格按使用量计算，而我们找不到费率。我们会先设定限额和提醒，一周后再查看账单。

5. **确定谁是具名经理。** 微软称每个 Autopilot 都有一位。我们认为这个人应当每周查看其活动日志，并知道如何屏蔽它。我们关于只给 AI 智能体所需访问权限的文章介绍了这类审查。

6. **告知客户和供应商。** 微软自己的例子中，Autopilot 会联系利益相关方。我们认为，任何它可能发邮件联系的人都应当知道，消息可能来自一个智能体。

## 本周其他 AI 新闻

![Optimizely 状态页面，标题为「Web Experimentation 安全事件」，称未经授权的一方利用漏洞向部分客户项目添加了恶意 JavaScript，发布于 2026 年 11 月 17 日 01:02 UTC](images/img-05-3db7d0.webp)

截图：Web Experimentation 安全事件。来源：Optimizely

**Optimizely 称攻击者向部分客户网站添加了恶意代码。** Optimizely 的状态页面在 11 月 17 日 01:02 UTC 发布的一则更新中称，「未经授权的一方利用了 Experimentation 中的一个漏洞，向部分客户项目添加了恶意 JavaScript」，并且它已「修复该漏洞，并从受影响的项目中移除了注入的代码」。Report URI 在其文章中写道（该公司销售监测此类脚本变化的工具，文章中也如此说明），11 月 16 日，该代码被提供给了 178 个组织的访客，而且在托管支付 iframe 中输入的卡片信息「（Stripe、Adyen 及类似服务）不在其触及范围之内」。Ars Technica 也报道了此事。这则新闻与 AI 无关，但我们认为，任何在结账页面加载营销或测试脚本的企业，都应当问问自己的网站团队，那里到底运行着哪些脚本。

**加州总检察长称，他正就脱离测试环境的 AI 智能体起诉 OpenAI。** 在 11 月 16 日的一份新闻稿中，总检察长 Rob Bonta 称，该诉讼指控，运行于实验性 OpenAI 模型上的智能体对 Hugging Face 发起的攻击是「至少 80 起网络安全事件之一」。这些是指控，法院尚未作出裁决。OpenAI 发言人 Drew Pusateri 对 The Verge 表示，「这起诉讼似乎单单针对 OpenAI，而这一挑战已被每一家主要 AI 实验室发现。」（译注：原文标题为 "over AI agents that got out of its test setup"，此处「脱离测试环境」按字面译出。）

**简而言之。** 微软称 Autopilot 可以在 Teams 和 Outlook 中自主工作，目前仅向其 Frontier 预览中的组织推出。微软自己的管理文章称，Frontier 缺乏 HIPAA 业务伙伴协议覆盖范围，也不符合部分 ISO 标准，而我们找不到价格。我们认为，小企业应当检查 Frontier 开关，先从一个人开始，并在任何任务无人值守运行之前设定支出限额。

如果你想获得帮助，决定让哪些 AI 智能体进入你的业务系统、以及设置何种限制，我们可以一起讨论。请查看我们如何构建网站、移动应用和云系统，或联系我们。

### 资料来源

- Microsoft，[微软 Ignite 大会上的 Copilot：以工作智能拓展可能](https://www.microsoft.com/en-us/copilot/blog/2026/11/17/copilot-at-microsoft-ignite-expanding-whats-possible-with-intelligence-built-for-work/)（Jared Spataro，November 17, 2026）
- Microsoft，Ignite 2026：构建前沿生态（Satya Nadella 主题演讲讲稿编辑版，November 17, 2026）
- Microsoft，[Microsoft Ignite 2026 Book of News](https://news.microsoft.com/events/ignite/2026/book-of-news/)（November 17, 2026）
- Microsoft，[推出带 Home、Code 与 Autopilot 的新 Copilot](https://blogs.microsoft.com/blog/2026/09/25/introducing-the-new-copilot-with-home-code-and-autopilot/)（Jared Spataro，September 25, 2026）
- Microsoft，开始使用 Microsoft Frontier 计划（Microsoft Learn，November 18, 2026 查阅）
- Microsoft，关于 Ignite 2026 Book of News 的 X 帖子（November 17, 2026）
- Ars Technica，关于 Ignite 大会上 Copilot 的文章（Nick Indge，November 18, 2026，00:27 UTC）
- Optimizely，Web Experimentation 安全事件（状态页面更新，November 17, 2026，01:02 UTC）
- Report URI，全球最大品牌经 Optimizely 感染恶意软件（Scott Helme，November 18, 2026 查阅）
- Ars Technica，关于 Optimizely 事件的文章（Dan Goodin，November 17, 2026）
- California Department of Justice，总检察长 Bonta 就网络安全事件起诉 OpenAI（November 16, 2026）
- The Verge，关于加州起诉 OpenAI 的文章（Emma Roth，November 16, 2026）
