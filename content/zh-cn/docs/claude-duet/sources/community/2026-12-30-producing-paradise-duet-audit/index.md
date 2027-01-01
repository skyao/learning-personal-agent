---
title: "我如何用 Claude Duet 审计 300 个 Claude 聊天"
linkTitle: "Duet 审计聊天实测"
date: 2026-12-30
originalTitle: "How I audited 300 Claude chats with Claude Duet"
sourceUrl: "https://www.producingparadise.com/articles/audit-claude-chats-claude-duet"
author: "Jess Allison"
publisher: "Producing Paradise"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-31
tags: [实测评测, 记忆与上下文, 持续执行]
products: [claude-duet]
---

{{< source-info >}}

**收录说明**：直接下载全文，窗口内漏收补收。去掉分类与作者信息栏、文末作者简介与下一篇链接；图片已本地化。已翻译。

**内容摘要**：作者未给 Duet 邮箱与日历权限，用其审计约 310 个跨 16 个项目的 Claude 聊天（多按标题）与 Notion 任务板 154 张开放卡；发现约 60 个近两月聊天建在项目外、项目指令间事实漂移，Duet 对卡片重排 46 张、改写 13 张、关闭 12 张。作者本周用掉 500 美元推广额度中的约 400 美元。数字摘要 routine 在 12 月 17 日、12 月 24 日两次运行均无新行动项；另记 routines 约两周不开 Duet 会暂停，check-in 设为每天 5 次只产出一条帖子。

**保留理由**：一手实测给出跨项目聊天审计的具体规模、结果与额度消耗数据。

---

## 我如何用 Claude Duet 审计 300 个 Claude 聊天

12 月 30 日

![](images/img-01-a2de8e.webp)

Claude 的聊天搜索只停留在一个项目内。以下是我如何用 Claude Duet 审计 300 个聊天和我的任务板，以及它发现了什么。

---

**摘要：** AI 聊天有助于推动工作，但会留下许多未了结的线头，因为下一步仍然留在你也许不会再打开的某个对话线程里。我在每周推广额度（promotional credit）有效期间（将于 2027 年 1 月 8 日结束），用 Claude Duet 从我的聊天和 Notion 任务板中汇集上下文并帮我排定优先级。从这个审计开始，把重复性的活儿交出去，先完成你已经做出来的东西再要更多，然后停掉你不再使用的例程（routines）。

---

![](images/img-02-ecb3e9.png)

我渐渐被自己的 AI 聊天搞得不堪重负——它们正在变成数字废气（digital exhaust）和未了结的线头，以至于我甚至做了一套 [AI 分拣模板](https://www.producingparadise.com/articles/workflows/escape-ai-task-overwhelm-using-triage) 来应对：它给聊天交给你的任务打分，并为每个任务保留一条回到其来源聊天的链接。它一次只处理一个聊天，而且得你记得去运行它。AI 聊天一直在帮我完成工作，而我需要一种方法来闭环它们打开的回路——这些回路散落在 Claude 和 Notion 之间。

[Claude Duet](https://claude.com/product/claude-duet) 是 Anthropic 的智能体，可以在没有你的时候继续工作。我讨厌「改变游戏规则者」这个词，但感觉确实如此。它能从我的聊天和 Notion 任务板中收集上下文，汇总起来，并根据它所了解的关于我的信息排定优先级，包括普通 Claude 聊天中一直缺失的「闭环」那一环。我一直在推广额度期间用它干活，这周用掉了 400 美元（总共 500 美元免费额度中的一部分）。它独自能做的事之多令人大开眼界，而我的计划是在这次推广额度结束前弄清楚哪些是值得的、哪些不是。

## Duet 在你离开时工作

![](images/img-03-a417cf.png)

Claude Duet 晨间简报

[Claude Duet](https://support.claude.com/en/articles/17631495) 是一个与你平常的 Claude 聊天分开的应用，尽管它运行在同一个账户上，你给它发消息就像给一个人发消息一样。它在云端的独立电脑上工作，因此你关闭应用后它仍能继续一项工作，也能在你开口之前就开始做事。

实际上，这意味着每天早上有一份关于你这一天和头等要事的简报，每隔几小时检查一次你已连接的应用，以及你让它按计划重复的任何任务。它能与你连接的应用协作，例如 Gmail、Google Calendar 和 Slack；更大的工作会以你可查看和编辑的文件形式返回，比如研究简报或幻灯片。它被设计为在执行重要操作（例如发送电子邮件）之前先征求同意。

我用 Claude 处理自己生意的日常工作，所以它已经掌握了我的上下文，这也是我把 Duet 派上用场的原因。我确实会用 [Meta 的 Muse](https://muse.ai/) 做一些购物搜索，也还没怎么用过 [OpenAI 的 dots](https://openai.com/index/introducing-dots/) 或 [xAI 的 Grok Bot](https://grok.com/product/bot)；但如果你用的是 Claude 以外的其他工具，这几个是最接近的替代品，值得一看。

## 审计你的 Claude 聊天

![](images/img-04-a78f1c.png)

在普通的 Claude 聊天中，[搜索过往对话](https://support.claude.com/en/articles/11817273) 只停留在一个项目内，或者停留在不属于任何项目的聊天内。所以我把审计交给了 Duet——只要你的「搜索并引用聊天（Search and reference chats）」设置打开，它就能搜索过去的聊天——它做得特别好。Duet 浏览了十六个项目中的约 310 个聊天，主要按标题进行，发现前两个月约有 60 个聊天是在任何项目之外发起的，而且同样的信息在我的各项目指令之间出现了漂移。此后我已经把新指令粘贴进了其中四个项目。（如果你的项目也需要，这是我用的 [Claude 项目指令](https://www.producingparadise.com/articles/the-claude-project-instructions-i-use-with-a-copy-paste-template)。）

那个月晚些时候，它浏览了我 Notion 任务板上的 154 张开放卡片，重新排序了 46 张，改写了 13 张，关闭了 12 张。它是根据标题和下一步来排序的，并没有读完每张卡片，所以在你信任这个顺序之前先检查一下。

我一直不太放心让 Duet 访问我的电子邮件或日历，所以它两样都没有。我很用心地把任务放在 Notion 里作为唯一可信来源（source of truth），这让它除了我的聊天之外，还有可靠的东西可依据。

如果你用 Claude 已经有一段时间了，我会趁额度还在覆盖的时候做这件事，因为它能让你看到你反复在要求什么，而这是判断什么值得交出去的好线索。

**提示词：** "Look through my past chats and my task list in [app]. List the tasks that are still open, where each one lives, any duplicates, and any that look finished or out of date. Suggest what I should do first and why. Don't change, move or send anything."（译注：意为「翻看我过去的聊天和我在 [app] 中的任务清单。列出仍处于开放状态的任务、每项所在的位置、任何重复项，以及任何看起来已完成或已过时的任务。建议我先做什么以及为什么。不要更改、移动或发送任何东西。」）

## 把重复性的工作交给 Duet

我给自己做了一张速查表，用来检查是否把每项工作送到了对的地方。我的简版是：需要通盘思考的交给 Chat，修改文件的交给 Code，任何需要在我不在时发生的事情交给 Duet。

|  | Chat | Claude Code | Duet |
| --- | --- | --- | --- |
| 适合用来 | 提问、研究、起草 | 构建和修复软件、跨文件工作 | 重复性和后台工作、定时检查 |
| 我的例子 | 就 Producing Paradise 下一步走向进行切磋碰撞 | 我的小应用和 Notion 脚本 | 给 Producing Paradise 的数字摘要 |
| 我的建议 | 一个线程一项工作 | 如果步骤已知，让它写个脚本 | 例程要少 |

**活动：** 复制这张表，用你这一周里真实的一项工作为每一列填一个单元格（即新增一行）。

额度用完之后，这三者都消耗同一套套餐限额。至于如何在它们之间做选择，我写过一篇文章讲 [哪个 Claude 模型适合什么任务](https://www.producingparadise.com/articles/which-claude-model-should-i-use-for-what-task)。

## 先测试一项工作

选一件你已经在重复做的事，而且你知道好的结果是什么样。我的是给 Producing Paradise 的数字摘要，Duet 在 12 月 17 日和 24 日都发了，两次都没有新的待行动事项。一份安静的报告仍然可能有用，如果它盯的是你绝不想错过的东西；所以在评判它之前，先确定什么会让你采取行动。

这是一个供你自己上手的起点。

**提示词：** "Every [day and time], pull [the numbers or updates] from [app]. Give me a one-page summary of what changed since last time and anything I need to decide. Say where each number came from. Don't send or edit anything."（译注：意为「每个 [日期和时间]，从 [app] 拉取 [数字或更新]。给我一份一页纸的摘要，说明自上次以来发生了什么变化，以及任何需要我决定的事。说明每个数字的来源。不要发送或编辑任何东西。」）

趁额度还在覆盖时运行它，并认真读结果。如果它能告诉你的事情里没有任何一件会改变你的做法，就放弃这项工作。记下它用了多少额度，因为这是判断从 1 月 9 日起它会花多少钱的最佳线索。

如果步骤从不变化，问问用脚本是否能完成。脚本每次运行时不会额外消耗 AI 用量，除非它调用模型。

## 先完成，再要更多

![](images/img-05-865f57.png)

同一份额度把我的脚本变成了 14 组轮播图文（carousel），还产出了 7 篇文章草稿和一份包含 13 处对已发布文章修改意见的清单。其中一组轮播图文在 12 月 29 日前发布，另外 13 组留给了 1 月和 2 月；草稿大多仍有只有我能填补的空白，而 Duet 看不到那些修改是否有任何一处已经被粘贴进去。

我与 AI 协作的流程总是从我自己的想法和方法开始。然后我通过理解别人带来的东西来充实它们，AI 帮我组织我的想法，最后由我做审阅。无论草稿来得多快，最后一步都是我的；所以在你要下一批任何东西之前，先数数已经有多少在等着你。[每日现实检查（Daily Reality Check）](https://www.producingparadise.com/articles/daily-reality-check-how-to-build-a-day-plan-that-doesnt-fall-apart-by-10am) 是我用来确定一天能安排下多少事的方法。

## 额度 1 月 8 日结束

[推广额度](https://support.claude.com/en/articles/18709048) 为每周 500 美元，面向符合条件的 Pro、Max、Ultra 和 Team 用户，未用完的额度在每周重置时消失。它于太平洋时间 2027 年 1 月 8 日晚 11:59 结束，在墨尔本则是 1 月 9 日晚上。一些账户还有每天 75 美元的上限，且该额度不覆盖 Cowork 任务或 Claude Code 会话。一旦你用完了本周额度或达到每日上限，Duet 会继续消耗你的套餐限额，因此可能吃掉你为其他工作节省下来的用量。

在网页上的 Settings（设置）> Usage（用量）中查看你的额度。

## 在 1 月 8 日前削减例程

简报和定时检查（check-in）会计入你的每周限额，所以额度结束后，那些你匆匆略过的仍然会消耗它。当我问 Duet 该停掉什么时，它建议停掉它自己的定时检查——原本设为每天五次——而它从这些检查中也只能指出一篇帖子。问问你的 Duet 同样的问题，看看你是否同意。

也检查两项设置：

- 如果 Duet 请求给另一个会话或项目发消息，在批准之前先检查「始终允许（Always allow）」是否已打开。
- 如果你约两周没有打开 Duet，例程可能会暂停，所以不要以为你度假期间它们运行过。

额度会用完，而我还有十三组轮播图文要发。

---

### 常见问题

**谁可以使用 Claude Duet？**
付费 Claude 套餐的用户：Pro、Max、Ultra 或 Team；Team 上还需要所有者先将其开启。企业机构可以申请私有测试访问权限。免费套餐不符合条件；截至写作时，它在英国、瑞士或欧洲经济区计费的套餐上不可用。[Anthropic 的 Duet 帮助页面](https://support.claude.com/en/articles/17631495) 有当前名单。

**Claude Duet 多少钱？**
符合条件的套餐之外不额外收费；截至写作时，[Pro 起价为每月 20 美元](https://claude.com/pricing)，按月计费。Duet 使用你套餐的正常限额，包括其晨间简报和定时检查。当你达到限额时，这些会暂停；只有你开启用量额度（usage credits）后，其他工作才会继续。

**Claude Duet 值得吗？**
就审计而言，对我来说是值得的。我还没有在没有推广额度的情况下运行过它，所以仍在弄清楚哪些重复性工作值得花这些用量。如果你的未了结线头散布在许多聊天和一个任务清单里，我会从那里开始。如果你的工作都集中在一个项目里，而且没有什么重复做的事，你可能不需要它。

**Claude 能跨项目搜索聊天吗？**
普通的 Claude 聊天不能。它在当前所在项目内搜索，或者跨不属于任何项目的聊天搜索。在我的审计中，Claude Duet 浏览了来自十六个项目的聊天。

**我必须把电子邮件或日历给 Duet 吗？**
两样我都没给它，我的审计是基于 Claude 聊天和 Notion 任务板完成的。如果你确实连接了它们，它会在发送电子邮件之类的事情之前请求批准。（说我老派也好，但我就是更喜欢那一步自己做。）

---

新闻简报区块

这个新闻简报订阅表单需要设置存储选项。编辑该区块，并通过 **Storage**（存储）标签页输入存储位置。

[Claude](https://www.producingparadise.com/articles/tag/Claude)[AI](https://www.producingparadise.com/articles/tag/AI)[任务管理](https://www.producingparadise.com/articles/tag/Task%20management)[生产力](https://www.producingparadise.com/articles/tag/Productivity)

Jess Allison](/articles?author=6a6ab2b7eb26536bf0e9642a)

Jess Allison 是一位常驻澳大利亚墨尔本的运营与交付专家，拥有 20 多年在代理设计公司、SaaS 公司和咨询公司领导团队的经验。她是 Producing Paradise 的联合创始人、SPACE 框架的创建者、Notion 大使，以及《The Most Organised Person I Know》（2025）的作者。她目前在 Beacon Strategies 担任运营主管——这是一家以使命为基础的咨询公司，致力于打造更有影响力的社会目标领域。
