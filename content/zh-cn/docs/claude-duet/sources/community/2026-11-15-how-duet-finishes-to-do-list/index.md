---
title: "Claude Duet 想帮你完成待办清单"
linkTitle: "Duet 帮你完成待办"
date: 2026-11-15
originalTitle: "How Claude Duet wants to finish your to-do list"
sourceUrl: "https://www.thedeepview.com/articles/how-claude-duet-wants-to-finish-your-to-do-list"
altUrls: ["https://www.thedeepview.com/newsletter/how-claude-duet-wants-to-finish-your-to-do-list"]
author: "Jason Hiner"
publisher: "The Deep View"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-05
tags: [实测评测, 安全]
products: [claude-duet]
---

{{< source-info >}}

**收录说明**：The Deep View 作者 Jason Hiner 2026-11-15 发布于独立文章页的 Duet 对照实测，内含 Anthropic 发言人答复；同题通讯刊于 11 月 16 日（标题为「Why Claude Duet trades alerts for action」），地址记入 altUrls。直接下载全文存档。原文全文存于本目录的 original.md，网站上不显示。

**内容摘要**：作者让 Duet、Muse 与 Dots 各自处理同一批待办，比较三款产品谁更能把事情做完而非只给提醒。Duet 在后台持续运行，主动推进多步骤任务，必要时才向用户确认；作者认为它与 Muse、Dots 的关键差别在于它把「完成」放在「提醒」之前。Anthropic 发言人答复称，Duet 的安全分类器会在执行前评估请求的紧急度与风险，审批校准仍在持续调整中。Duet 目前面向 Pro、Max、Ultra 用户开放候补，作者认为它的定位是「能自己干活的助手」，而非「会说话的待办清单」。

**保留理由**：这是 Duet 发布后较早的同题对照实测，且内含 Anthropic 发言人对安全分类器与审批校准的一手答复，可作为对照官方文档与既有实测的依据。

---

Claude Duet 想如何完成你的待办清单

持久智能体（Persistent agents）正在成为人工智能的下一个演进方向，但这家站在 2026 年人工智能革命最前沿的公司才刚刚入局。

Claude Duet 是 Anthropic 对 Meta Muse、ChatGPT Dots 和 GrokBot 的回应，上个月以「研究预览版（research preview）」的形式推出，从那时起我就有机会使用它，并向 Anthropic 团队提了几个问题。我也有机会把 Duet 与 Dots 和 Muse 作比较，这两款我也一直在测试。

持久智能体在云端计算机上于后台运行，拥有自己的网络浏览器，连接你授权访问的应用和服务，执行多步骤工作流，监控你的文件和消息以发现重要更新，并在有需要你注意的高优先级事项时主动提醒你。

在我的测试中，我给了 Claude Duet 与 OpenAI 的 Dots 相同的 Slack 和 Google Workspace 账户访问权限。正如我[上周所写](https://www.thedeepview.com/articles/why-openai-s-dots-leads-the-proactive-agent-race)，Dots 已被证明比 Duet 更有用、更主动。但过去几年里我也给了 ChatGPT 更多关于我工作的背景信息，所以我意识到这可能是造成差异的部分原因。我给 Muse 的访问权限和背景信息要少得多，所以它主要在购物和非常具体的任务上有所帮助。

Duet 的突出之处在于它极度以任务为导向。Dots 只会把信息作为提醒呈现出来，比如冲突的会议时间或项目细节的变化，而 Duet 呈现的几乎所有内容都包含一个执行任务的提议——通常是它能为你做或帮你解决的事——然后立即给你一个按钮，点击「开始（Start）」或「编辑（Edit）」。

「Claude Duet 最大的差异化优势在于它的判断力，」一位 Anthropic 发言人告诉 The Deep View，「它应当是一个足智多谋的智能体，能判断哪些事需要你处理、哪些事可以等等，以及何时需要先向你确认。」（译注：原文为 "Claude Duet's biggest differentiator is its judgment. It is meant to be a resourceful agent that decides what needs you, what can wait, and when to check with you first."）

在回答我关于 Duet 的问题时，Anthropic 还澄清了几件事：

- Duet 会沿用你 Claude 账户中的记忆（memory）、技能（skills）和已连接应用
- Anthropic 正根据早期体验测试者的反馈微调 Duet 的判断力
- Claude Duet 起草的每一条消息和上传的每一个文件，都会经过一个安全分类器（safety classifier）检查敏感信息
- Anthropic 团队花了大量时间校准 Claude Duet 请求审批的频率，因为审批疲劳（approval fatigue）是一个始终高度关注的问题
- 何谓紧急因人而异，因此 Anthropic 发现为此构建评估（eval）并不完美，但颇有帮助，这也是团队正根据早期测试者的反馈不断改进的另一件事

目前，Claude Duet 仅面向加入[候补名单](https://claude.com/product/claude-duet)的 Pro、Max 和 Ultra 付费订阅用户开放。在移动端，Claude Duet 是一个独立于 Claude 的单独应用，但在网页版和桌面版中，Duet 是左侧导航栏中的一个选项。

## 我们的深度视角

我使用 Claude Duet 的体验是，它在主动提示我方面比 Dots 或 Muse 稍微不那么积极。但它也更注重行动，随时准备执行能预判我需求的任务。例如，当有人发来邮件说让我们把接下来的步骤定为 A、B、C 时，Duet 会立刻跟进，并提议开始起草一份文件来推动这件事。又如，当时效性很强的邮件到达时，它不仅会提醒我，还会起草一份我可以直接发送或编辑的回复。过去几年里，我们很多人一直在手动提示 AI 做这类事情。AI 变得主动、反过来提示你，是下一个阶段。Dots 和 Duet 只是开始，它们是能覆盖你整个生活的通用智能体。对于专业人士和组织来说，可以留意来自你们的记录系统（systems of record）的企业平台开始提供类似的持久智能体，以安全合规的方式处理它们所管理的数据。再往后，下一步将是那些智能体与你的个人智能体对话。
