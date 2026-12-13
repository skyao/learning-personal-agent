---
title: "Claude Duet 接 Xero 账本：澳大利亚实测"
linkTitle: "Duet 接 Xero 实测"
date: 2026-12-09
originalTitle: "Claude Duet and Xero: tested with AI Pathway, and what to set up"
sourceUrl: "https://aipathway.com.au/explore-ai/claude-duet-xero"
author: "未署名"
publisher: "AI Pathway"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-12
tags: [连接器, 持续执行, 实测评测]
products: [claude-duet]
updatedAt: 2026-12-11
dateNote: "页面结构化发布日期 2026-12-09、更新 2026-12-11；实测于 2026-12-11 进行"
---

{{< source-info >}}

**收录说明**：直接下载后用 extract.py 抽取，去掉站内导航、文末推广与相关链接。发布方 AI Pathway 是 Xero 连接器厂商，文中有自家产品推广，收录说明在此注明立场。原文存于 original.md，已翻译。

**内容摘要**：Anthropic 未把 Xero 列为 Duet 连接器（只点名 QuickBooks、Stripe）；作者 12 月 11 日在澳大利亚实测：经自家以 URL 添加的连接器接入后，Duet 首次打开即发现 Xero 账本、主动提出查看欠款，并回答了谁欠款最多；一句话设定了每周一的只读欠款检查。Xero 官方连接器在 Duet 中未实测，技能部分亦未测。

**保留理由**：首个验证「以 URL 添加的自定义连接器能否带入 Duet」的实测，官方帮助文档未提此点；同时记录了 Duet 到达澳大利亚次日的会计场景用法。

---

只有当 Xero 连接到你的 Claude 账户，Duet 才能看到你的账本。我们于 2026 年 12 月 11 日与 AI Pathway 一起做了实测。以下是我们看到的情况、Anthropic 的说法，以及可以交给它的每周 Xero 工作。

5 分钟阅读·由 AI Pathway 发布

如何在你的业务中把这套做法落地

Anthropic 并未为 Claude Duet 点名 Xero。它点名的是 QuickBooks 和 Stripe，并表示你 Claude 账户上的连接器、技能与插件会随你一同进入 Duet。我们于 2026 年 12 月 11 日做了实测：通过 AI Pathway 把 Xero 接入 Claude 后，Duet 在首次打开时就找到了账本，回答了谁欠我们最多，并用一句话设定了每周一的检查。

## 简而言之

Duet 能用 Xero 吗？
:   可以，经 AI Pathway 实现，2026 年 12 月 11 日实测。Anthropic 未点名 Xero。

会带入的内容
:   你 Claude 账户上的连接器、技能与记忆，以及插件。

未确认
:   Xero 自家的连接器能否在 Duet 中使用，以及周一检查能否按时运行。

现在就该做
:   在 Claude 中连接 Xero，并把每周工作作为 Cowork 定时任务运行。

2026 年 12 月 11 日于 Xero 的 Demo Company 录制：Duet 在我们提问之前就通过 AI Pathway 找到了账本，列出了欠款最多的一方，然后用一句话设定了周一检查。

想通过邮件收到完整内容？

这份报告，加上库里的其余内容。一键即可停止接收。

## 1. Anthropic 对会计类应用是怎么说的

Anthropic 为 Duet 给出的商业示例都围绕别人欠你的钱和你要付出去的钱。其帮助中心建议让 Duet 检查 Stripe 上的未付发票，并起草催款邮件供你批准；其 Duet 页面则把准备工资单列为待你审核的工作。QuickBooks 在其连接器清单上。截至 2026 年 12 月 9 日核查，Xero 不在 Anthropic 为 Duet 发布的任何清单上。

这并不意味着 Xero 被排除在外。Anthropic 表示 Duet 可以使用 Claude Marketplace 中的 6,000 多个连接器和插件，并且你在 Claude 中已设置的连接器从第一条消息起就可用。Xero 自家的连接器（由 Xero 开发）就在 Claude 的目录中，可以读取你的账本。

Anthropic 还表示，部分连接器在 Duet 中会受到限制，或尚不可用。它点名 Slack 属于受限的一类。Duet 于 2026 年 12 月 10 日落地澳大利亚。AI Pathway 在次日就能用；Xero 自家的连接器我们尚未在 Duet 中测试。

## 2. 哪些会带入，哪些尚未确认

| 你 Claude 账户上的内容 | 在 Duet 中的情况 | 来源 |
| --- | --- | --- |
| 你已设置的连接器 | 从第一条消息起就可用。部分受限或尚不可用 | Anthropic 帮助中心 |
| 技能与记忆 | 会带入 | Anthropic 帮助中心与公告 |
| 插件，例如小企业插件 | 支持 | Anthropic 帮助中心 |
| Xero 自家的连接器 | 未被点名。应当作为「你已设置的连接器」带入 | 我们的判断，未实测 |
| 以 URL 添加的连接器，例如 AI Pathway | 可用。Duet 在首次打开时就发现了它 | 我们的实测，2026 年 12 月 11 日 |
| 对每个连接器的背景检查 | Anthropic 未说明这些检查针对哪些连接器（译注：原文为 "Anthropic hasn't said which connectors the checks use"） | 任何 Duet 页面均未提及 |
| 你电脑上的项目与文件 | Duet 无法全部看到 | Anthropic 帮助中心 |

AI Pathway 是通过粘贴一个地址添加到 Claude 的，目前正在等待进入 Claude 目录的审核。Duet 照样接受了它：首次打开时它说能「通过 AI Pathway」看到我们的账本，并主动提出先从谁欠款开始。

## 3. 一项每周 Xero 工作会怎样迁移到 Duet

我们目录里的每个机器人（bot）都由三部分组成：与 Xero 的连接、写好的工作步骤，以及运行时间。在 Duet 中，这三部分应当分别变成连接器、技能（一套保存下来、由 Claude 遵循的指令），以及一条常驻指令，例如「每周一早上 8 点」。Anthropic 自己的 Duet 教程也用同样的方式把周期性工作排进日程：「每周五下午做这件事。」

我们在 2026 年 12 月 11 日试了一次。「Do this check for me every Monday morning. Message me who's newly overdue and who's paid since last week. Don't contact anyone.」（译注：意为「每周一早上帮我做这项检查。告诉我谁新近逾期、谁自上周以来付了款。不要联系任何人。」）Duet 把这项检查设在了周一早上，并说它只读取账本。技能这部分我们还没测。

| 工作 | 你会对 Duet 说的话 | 做法 |
| --- | --- | --- |
| 每周一：谁欠你钱 | 「Every Monday at 8am, list every customer with invoices past due, broken promises to pay first. Don't change anything in Xero or contact anyone.」 | [周一欠款催收清单](https://aipathway.com.au/explore-ai/xero-debtor-call-list-grok-bot-claude) |
| 发薪前的供应商账单 | 「Every Wednesday morning, list bills waiting for approval or payment and flag any that look entered twice. Don't approve or pay anything.」 | [供应商账单检查](https://aipathway.com.au/explore-ai/supplier-bill-check-grok-bot-claude) |
| 申报前的 BAS 检查 | 「On the first working day after each quarter ends, list drafts still open and compare the quarter with the same quarter last year. Don't tell me what to claim.」 | [BAS 申报检查](https://aipathway.com.au/explore-ai/bas-lodge-check-xero-grok-bot-claude) |
| 月度资料包 | 「When a client's month is closed, draft the month pack from Xero's reports and show me any figure that doesn't tie. Don't send it.」 | [月度资料包](https://aipathway.com.au/explore-ai/monthly-client-packs-xero-grok-bot-claude) |

（译注：上表「你会对 Duet 说的话」四句依次意为「每周一早上 8 点，列出所有发票逾期的客户，先列那些违背了付款承诺的。不要改动 Xero 里的任何内容，也不要联系任何人。」「每周三早上，列出等待批准或付款的账单，标出任何看起来被重复录入的账单。不要批准或支付任何款项。」「每季度结束后的第一个工作日，列出仍未提交的草稿，并把本季度与去年同季度对比。不要告诉我该申报什么。」「当一个客户的月份结账后，根据 Xero 的报告起草月度资料包，并把任何对不上的数字指给我看。不要发送。」）

Duet 还多了一样定时任务没有的东西：在这些时间之外，它每隔几小时检查一次你的账户，自行判断什么值得发一条消息。你可以告诉它你想听到什么、多久听一次。其余的机器人都在 [Bots for Business 目录](https://aipathway.com.au/explore-ai/mesh-directory)里。

## 4. 审批，以及哪些事仍留在你手上

Duet 会先告诉你它准备做什么，并在发送消息、付款、签署文件或删除任何内容之前等待。如果你正忙，它会先完成其余部分，之后再回来请你批准。即使你批准，账户之间的转账也是不允许的。

这与 AI Pathway 目前在 Xero 上的工作方式相吻合。它读取你的应收欠款、账单、发票和报告，写入「承诺付款」备注，并起草发票与报价单，供人在 Xero 中批准。它从不批准、发送或付款。Xero 自家的连接器只做读取。

仍留在你手上的事：给交易编码、GST 处理、BAS 上填什么、批准账单、向任何人付款，以及发送任何客户会看到的内容。Duet 负责列出和起草；由你决定。

## 5. 现在该做哪些设置

1. **在 Claude 中连接 Xero。** Duet 依据你 Claude 账户上的连接器工作，所以这一步是其他一切的前提。AI Pathway 只需一次登录、无需密钥，即可连接 Xero、ServiceM8 和 Simpro：[把 Xero 连接到 Claude](https://aipathway.com.au/explore-ai/claude-and-xero-australia)。
2. **把这些工作作为 Cowork 定时任务运行。** Cowork 目前已在澳大利亚的所有付费套餐中可用，并在云端运行，电脑关机也能工作。头几周请把每个答案都拿回 Xero 核对：[Claude Cowork 与 Xero](https://aipathway.com.au/explore-ai/claude-cowork-xero)。
3. **保留好用的提示词。** Anthropic 表示技能会带入 Duet，因此你保存为技能的工作应当会随你一同过去。

每天 10 次请求始终免费。如需更多，Bot Starter 每家企业每月 19 美元。

发布日期、套餐、如何开始以及 Duet 的工作方式：[Claude Duet 在澳大利亚](https://aipathway.com.au/explore-ai/claude-duet-australia)。

## 6. 问题

Claude Duet 能与 Xero 配合使用吗？

可以，通过 AI Pathway。我们于 2026 年 12 月 11 日做了实测：Duet 首次打开时在没有人要求的情况下就找到了我们的 Xero 账本，回答了谁欠我们最多，并设定了一项只读的每周一检查。Anthropic 并未为 Duet 点名 Xero（它点名的是 QuickBooks 和 Stripe），我们也尚未在 Duet 中测试 Xero 自家的连接器。

Claude Duet 能在 Xero 中催收未付发票吗？

Anthropic 自己的示例是检查 Stripe 上的未付发票，并起草催款邮件供你批准。接入 AI Pathway 后，Duet 列出了 Xero 中每一位逾期客户，并提出为欠款最多的一家起草催款信。Duet 在发送任何消息前都会先问你，因此催款信会等你确认。

自定义连接器能在 Claude Duet 中使用吗？

可以。AI Pathway 是一个以 URL 添加的连接器，Duet 在 2026 年 12 月 11 日首次打开时就识别了它，并基于我们的 Xero 账本作答。Anthropic 的帮助中心没有提到以 URL 添加的连接器，但在我们的实测中，这一点没有造成任何差别。

Claude Duet 能从 Xero 支付账单或发送发票吗？

没有你参与就不行。Duet 在发送消息、付款、签署文件或删除任何内容之前都会等你批准，而账户之间的转账即使有批准也不允许。Xero 自家的连接器只做读取。AI Pathway 会写入「承诺付款」备注，并起草由你在 Xero 中批准的内容，从不批准、发送或付款。

对澳大利亚企业来说，最好的 Claude Duet 连接器有哪些？

为你已经在用的系统准备的那些，现在就接入 Claude。Anthropic 点名了 Gmail、Google Calendar、Google Drive、Slack、QuickBooks、HubSpot、Docusign、Calendly、Stripe、Gusto 和 Shopify。就 Xero 而言，可以用 Xero 自家的只读连接器，也可以用 AI Pathway，后者还覆盖 ServiceM8 和 Simpro，并写入供你批准的草稿。

在 Xero 上，我该用 Claude Duet 还是 Claude Cowork？

在澳大利亚，两者都能配合 AI Pathway 使用。在 Duet 中，你用一句话说出工作，例如「每周一早上帮我做这项检查」，它就会设定时间。在 Claude Cowork 中，你以定时任务的形式自行设定工作和时间。工作内容是相同的：周一的欠款清单、发薪前的账单检查，以及月末和 BAS 检查。

## 把 Xero 接入你的 Claude 账户

一次登录、连接一次，本周就在 Cowork 或 Duet 中排好周一的欠款清单。Duet 会从你的 Claude 账户里接上 AI Pathway。
