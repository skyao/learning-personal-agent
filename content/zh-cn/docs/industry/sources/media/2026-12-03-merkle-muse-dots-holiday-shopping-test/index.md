---
title: "机构给 AI 智能体一张信用卡去黑五购物：Dots B+、Muse B-"
linkTitle: "信用卡黑五购物对照"
date: 2026-12-03
originalTitle: "What happened when an agency gave AI agents access to a credit card to holiday shop"
sourceUrl: "https://www.marketingbrew.com/stories/holiday-shopping-agentic-behavior-study-results-dentsu"
author: "Jasmine Sheena"
publisher: "Marketing Brew"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-04
tags: [实测评测]
products: [muse, dots]
---

{{< source-info >}}

**收录说明**：直接下载返回 200，但 extract.py 只抽到页眉（正文由页面脚本载入），改用脚本从静态 HTML 的 `<p>` 段落抽取全文，并与页面文本抓取逐段核对；两者一致，另补上一篇文本抓取漏掉的段落（两智能体均买了 Bella 空气炸锅等一段）。正文中的一处通讯推广段落（Marketing Brew 订阅介绍）不属于原文，已删去。头图为图库拼贴装饰图，未收。研究由 Dentsu 旗下 agency Merkle 执行，Marketing Brew 首发并审阅了研究报告全文；文末 12 月 3 日更正：研究方为 Merkle 而非 Dentsu。文中的 Claude 是研究的评判工具，不是跟踪产品，未列入 products。

**内容摘要**：Dentsu 旗下 agency Merkle 在黑五与网络星期一期间给 Meta 的 Muse 与 OpenAI 的 Dots 各一张信用卡，在 Walmart、Target、Best Buy 与 Amazon 下单，两智能体合计 22 单、1,845.64 美元。两智能体被派相同任务，其中一项各买 12 件玩具、跑鞋与厨房电器，单类限价分别为 80、150、150 美元；研究用 Claude 作评判，负责写任务简报并监测进展。两智能体品牌考量都很窄：未指定品牌时 10 次中有 8 次 Muse 只考虑一个品牌，Dots 平均每任务不到两个品牌；Muse 等到黑五才下单，比周中购买多花 14.32 美元。最终评分 Dots B+、Muse B-；测试中银行四次将交易标记为可疑欺诈，需人工清除；一家未具名零售商拦截了智能体全部 158 次浏览请求，另一家近 150 次请求中只放行 3 次。Merkle 首席技术官 Daniel Knauf 建议品牌区分好坏机器人流量而非一律拦截，并建设智能体可浏览的基础设施；两智能体在被问及给首席营销官的建议时一致认为网站信息与最终价格应更易查、更明确。

**保留理由**：这是首个以真实信用卡让 Muse 与 Dots 同任务、同期购物对照的第三方研究，给出可比的评分与金额，并记录了银行风控拦截与零售商拦截等此前报道未覆盖的执行细节。

---

这个假日季，围绕[智能体购物（agentic shopping）](https://www.theverge.com/report/1015811/ai-shopping-agents-blocked-amazon-the-realreal-target-meta-muse)的[热议](https://www.theatlantic.com/technology/2026/11/ai-agents-holiday-shopping-muse/689587/)很多。值黑色星期五（Black Friday）与网络星期一（Cyber Monday）之际，Dentsu 旗下的代理公司 Merkle 想要对消费级 AI 智能体进行一番测试。

据 Dentsu Merkle 美洲区首席技术官（CTO）Daniel Knauf 介绍，该公司开展了一项研究，给 Meta 的 Muse 智能体和 OpenAI 的 Dot 智能体各一张信用卡，让它们在 Walmart、Target、Best Buy 与 Amazon 购物；Knauf 让 Marketing Brew 率先看到了研究结果。购买期在黑五与网络星期一前后。两智能体最终在 22 笔订单中共花费 1,845.64 美元。

据 Marketing Brew 审阅过的研究报告，Merkle 开展这项研究，是为了迎接「2027 年的挑战：让产品不仅可被发现，还要便于智能体核实、购买和退货」。Knauf 说，这些结论或许能帮助品牌重新思考如何围绕 AI 智能体进行优化。

他说：「我认为，如果品牌希望参与其中，又不想失去这个渠道的收入，就必须重新思考很多旧观念。」

**激烈竞争：**两智能体被派了相同的任务；据研究，其中一项任务是，两者都要在玩具、跑步装备和厨房电器三个品类共购买 12 件商品。各品类的限价分别为：玩具 80 美元，跑鞋与厨房电器均为 150 美元。Knauf 说，研究请 Claude 担任评判，让这个 AI 工具为智能体撰写任务简报并监测它们的进展。

Muse 与 Dot 的行为在几个关键方面一致：据报告，两智能体都买了 Bella 品牌的空气炸锅、Chefman 品牌的双篮炸锅和一台 Instant Pot。Lego 是两智能体玩具订单中的热门选择，Saucony 则是跑鞋订单中最热门的选择。

Merkle 发现，两智能体在品牌考量上都很有限。在未指定品牌购买的 10 次中有 8 次，Muse 只考虑了一个品牌，而 Dot 每任务平均考虑的品牌「不到两个」，据报告。Muse 等到黑五才下单，这导致它比在周中购买多花了 14.32 美元，或许说明黑五—网络星期一对消费者和机器人来说都已成为一个[令人困惑的时期](https://www.marketingbrew.com/stories/black-friday-deals-consumer-trust-brand-strategy)。

最终，研究给 Dot 的表现打了 B+，给 Muse 打了 B-。

Knauf 对我们说：「从数字上看，我们可以明确指出，Dot 的表现优于 Muse。」

测试并非一帆风顺。购物过程中，银行将四笔交易标记为疑似欺诈，Merkle 不得不人工清除，测试才能继续。

**值得思考：**研究中有几条值得营销人员借鉴的结论，在各公司希望影响 AI 智能体向用户推荐产品或代用户购买时或能有所帮助。Knauf 说，首先，品牌可以从区分「好」与「坏」[机器人流量](https://www.marketingbrew.com/stories/bot-internet-brands)中获益，而不是一律拦截与机器人相关的活动。一家 Knauf 不愿具名的零售商拦截了智能体浏览其平台的全部 158 次请求，而另一家在近 150 次请求中只放行了 3 次。

Knauf 强调，品牌在其平台上建设技术基础设施、让智能体更易浏览非常重要，Knauf 说。他建议，其中一种办法是使用连接技术（译注：原文为 "connective technology"，未具体说明是哪种技术）；例如，Walmart 已搭建了一个智能体网关（gateway），为智能体提供通道（译注：原文为 "rails"，此处指供智能体使用的通道），包括为智能体设置单独的画像，以便将其购买行为与人类行为分开追踪。

还有其他结论。

他说：「我问智能体们：『你们俩想象一下，正在和这些公司的首席营销官（CMO）对话。你们会建议他们做什么？』」「两智能体一致认为，网站上的信息应该更容易找到，比如退货政策这类政策信息；而且要让人更容易明白，标价就是最终价。具体来说，页面上显示的价格就是我们最终实际支付的价格。有两次并非如此。」

他说，无论有没有智能体基础设施，人的参与在智能体购物流程中仍然起作用。

「Dot 在这一周里发给我的互动超过 100 次——这催促可真不少，」他说，「总的来说，我认为在提高这一流程的便捷性与处理量方面有很大的机会。」

*更正 12/03/2026：本文已更新，注明研究的作者为 Merkle，而非 Dentsu。*
