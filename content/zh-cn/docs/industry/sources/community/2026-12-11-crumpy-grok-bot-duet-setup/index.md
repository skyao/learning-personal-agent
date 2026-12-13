---
title: "Grok Bot 对 Claude Duet：是同一套配置吗？"
linkTitle: "Grok Bot 与 Duet 配置"
date: 2026-12-11
originalTitle: "Grok Bot vs Claude Duet: Is It the Same Setup?"
sourceUrl: "https://crumpy.net/news/grok-bot-vs-claude-duet-is-it-the-same-setup/"
author: "John Crump"
publisher: "Crumpy.net"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-13
tags: [实测评测, 安全, 运行环境]
products: [grok-bot, claude-duet]
---

{{< source-info >}}

**收录说明**：直接下载后用 extract.py 抽取；删去分享按钮与评论区，图片已下载到 images/。原文全文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：作者长期把 Grok Bot 用作其 homelab AI 团队的 NOC，Duet 12 月 10 日结束研究预览后开始日常使用，比较两者多智能体形态：Grok Bot 由用户创建具名 Bots、共享一台云端电脑并可互相触发，Duet 只对话一个 Claude、由其在后台起 helper 并在 Tasks 页呈现。审批上 Grok Bot 用独立审查智能体执行用户以自然语言写的 allow/block 规则，Duet 在发送、购买前询问且部分动作即使批准也禁止。用量上 Grok Bot 有独立额度（作者 Cursor 方案每周重置），Duet 与 Claude 方案共享额度、后台 check-in 也计入。

**保留理由**：同一用户长期用 Grok Bot、Duet 上线即日常使用的对照，把「谁管理智能体团队」与审批模型差异落到实际配置上。

---

Grok Bot 对 Claude Duet：是同一套配置吗？

2026 年 12 月 11 日 ·
7 分钟阅读 ·
John Crump

![对比 Grok Bot 与 Claude Duet 的霓虹风格示意图：左侧，你与一个幕僚长 Bot（Chief of Staff Bot）对话，它管理共享一台云端电脑的收件箱（Inbox）、研究（Research）和费用（Expenses）Bot；右侧，你在一个对话中与一个 Claude 交谈，它会启动任务帮手和频道，任何发送、发布或付款的动作都要等你点头](images/img-01-92c6ca.webp)

Claude Duet 昨天，也就是 12 月 10 日，结束了研究预览（research preview），我已经开始把它用作日常助手。Grok Bot 已经是我的配置的一部分有一阵子了：它是我[运行家庭实验室（homelab）的 AI 团队](https://crumpy.net/homelab/i-gave-my-homelab-an-ai-team-claude-code-antigravity-and-grok-bot-working-from-one-issue-inbox/)里的 NOC。所以我想先弄清楚的，是 Duet 是否与 Grok Bot 是同一套配置：多个 Bot，各自被分配自己的任务。

简短的回答是：想法相同，构建方式不同。用 Grok Bot，你构建并管理这个团队。用 Claude Duet，你与一个 Claude 交谈，工作需要时它会自己找帮手。

## 简短版

- **Grok Bot：**你为不同的工作创建 Bot。它们共享一台云端电脑，可以互相发消息、互相触发。一个「幕僚长」Bot 可以监督各个专长 Bot。
- **Claude Duet：**你在一个持续的对话中给一个 Claude 发消息。工作较大时，一个帮手（helper）会在后台接手，并显示在任务（Tasks）页面上。你从不需要设置或命名这些帮手。
- **两者的共同点：**两者都运行在自己的云端机器上，在你的笔记本电脑合上时继续工作，需要你做决定时回来找你。
- **审批：**Grok Bot 使用一个独立的审查智能体（review agent），遵循你用通俗英文写下的允许（allow）和阻止（block）规则。Claude Duet 被设计为在发送电子邮件或购买东西之前先询问，而且有些动作即使你点头也不允许。
- **方案：**Grok Bot 随 SuperGrok 和 Cursor 方案提供，有自己的用量额度。Claude Duet 随 Claude Pro、Max、Ultra 和 Team 方案提供，与 Claude 的其余部分共享你的方案用量。

## Grok Bot 是什么

Grok Bot 来自 SpaceXAI，该公司正在与 Cursor 合并，所以它随两家公司的方案一起销售。它于 2026 年 8 月 11 日进入测试版（beta），8 月 26 日被加入所有 SuperGrok、Cursor Pro 和 Cursor Teams 方案。SpaceXAI 把它描述为「你的全天候智能体团队」。

- **一台共享的云端电脑：**你的 Bot 共享一台持久的云端机器，带浏览器、文件系统和终端。它们记住文件、偏好和登录状态，所以你不必重新向它们交代。
- **无需 API 也能工作：**Bot 登录你已经在用的应用和网站，通过屏幕工作，所以没有 API 的网站也不是死路。它也支持 MCP 服务器和自定义 API。
- **Bot 团队：**你可以同时运行多个。一个可以拉取数据，另一个可以据此起草，第三个可以在送到你面前之前审查。Bot 可以互相发消息、互相触发，并共享一个群聊。
- **你教它的技能：**带一个 Bot 走一遍某项工作，它就会把步骤保存为一项技能。技能可以按时间表运行，也可以在某事发生时运行，比如一个新的 Slack 讨论串或一个 GitHub 拉取请求。
- **在哪里找到它：**macOS、Windows 和 Linux 上的桌面应用、iOS、Slack 和 X。你可以给它发消息、打电话或发语音留言。Android 标注为即将推出。
- **预置 Bot：**一个市场（marketplace）里有现成的 Bot，用于品牌监测、视频剪辑等工作。

有一点需要提前考虑：由于 Bot 共享一台电脑，SpaceXAI 自己的指南警告说，如果你用一个 Bot 登录某个网站，其他每个 Bot 也能访问那个网站。在让 Bot 登录任何敏感内容之前，先想一想这一点。

## Claude Duet 是什么

Anthropic 于 2026 年 10 月 21 日把 Claude Duet 作为研究预览开放，12 月 10 日结束预览，没有候补名单。它在 iOS、Android 和 claude.ai 上。Anthropic 把它描述为一款「Claude 在其中作为主动型智能体工作」的应用。

- **一个对话：**你在一个持续的讨论串中给 Claude 打字或说话，所以一个快速问题和一个持续数周的项目从同一个地方开始。
- **晨间简报（morning brief）和例行查看（check-ins）：**每天早上，它会发送一份简短简报，说明你连接的应用中什么重要。白天它每隔几小时查看那些账号，只在有事需要你时才给你发消息。
- **它自己的电脑：**它运行在自己的虚拟机上，带自己的浏览器，所以你的手机和笔记本电脑不必保持开机。
- **连接器（Connectors）：**它使用你连接到 Claude 的应用，比如 Gmail 和 Slack。Anthropic 说有超过 6,000 个连接器和插件（plugins）可用。我通过一个自定义连接器连接了这个 WordPress 网站，所以我可以从手机管理博客。
- **记忆：**你的 Claude 记忆、技能和连接的应用会从你的 Claude 账号带过来。
- **付款：**在美国，它可以通过 Link 和 Shop Pay 付款，你批准每一笔购买。

多智能体部分从我这边看是这样的，因为 Anthropic 的公告没有细说：

- **任务：**当我把一件需要花些时间的事交给 Claude 时，它会得到自己的任务，一个帮手在后台处理它。任务页面显示每个任务的进展，我可以打开任何任务查看进度或回答问题。
- **频道（Channels）：**一个长期运行的主题可以有自己的对话、自己的 Claude，这样它就不会挤占主对话。
- **没有要管理的团队：**我从不挑选、命名或配置这些帮手。我只与 Claude 交谈。

## 那么，是同一套配置吗？

部分是。两者都把工作交给运行在云端机器上的智能体，两者在你走开时都继续工作，两者都可以同时有多个智能体在工作。区别在于谁管理这个团队。

**用 Grok Bot，你是管理者。**你决定哪些 Bot 存在、每个 Bot 做什么，以及它们如何互相传递工作。这正是我在家庭实验室里想要的，那里每个智能体都有固定的角色和一条它守着的车道。

**用 Claude Duet，Claude 是管理者。**你与一个助手交谈，它决定一项工作何时需要自己的帮手。你对工作如何拆分的发言权更少，但没有什么需要设计或维护。

|  | Grok Bot | Claude Duet |
| --- | --- | --- |
| 你与谁交谈 | 你创建的每个 Bot | 一个 Claude |
| 多个智能体 | 你创建它们；它们互相发消息、互相触发 | Claude 为每项较大的任务启动一个帮手 |
| 在哪里运行 | 你所有 Bot 共享的一台持久云端电脑 | 它自己的虚拟机和浏览器 |
| 在哪里找到它 | 桌面应用、iOS、Slack、X | iOS、Android、claude.ai |
| 跟上进展 | 按时间表或触发条件运行的技能 | 晨间简报和每隔几小时的例行查看 |
| 审批 | 带通俗英文允许和阻止规则的审查智能体 | 发送或购买前先询问；有些动作即使点头也被阻止 |
| 方案 | SuperGrok 和 Cursor 方案，有自己的用量 | Claude Pro、Max、Ultra 和 Team，共享你的方案用量 |

## 审批是两者差异最大的地方

如果你要放手让一个智能体处理你的收件箱和账号，这是要读两遍的部分。

**Grok Bot** 让你在它的智能体设置下用通俗英文写下它的权限。一个独立的审查智能体检查一个 Bot 想做什么，可以允许它、阻止它，或把它带到你面前。SpaceXAI 自己的指南直言不讳：你是在信任模型会遵循你写下的规则。它的例子展示了留给你发送的草稿，比如 Gmail 回复。

**Claude Duet** 自己阅读、起草和准备工作，但它被设计为在发送电子邮件或购买等重要动作之前先与你确认。有些动作，例如交易证券或在账号之间转移资金，即使你批准也不允许。Anthropic 指出，对于你自己设置的定时任务，它可能跳过询问。在我的使用中，发布到这个博客也要等我点头。

## 用量和费用

两家公司都没有为其智能体列出单独的价格。两者都随你可能已经有的方案提供。

- **Grok Bot** 有自己的用量额度，与你的 Grok 和 Cursor 方案用量分开。在我的 Cursor 方案上，该额度每周重置。
- **Claude Duet** 共享你的 Claude 方案用量上限。它的后台例行查看计入其中，构建电子表格模型或幻灯片等较大的工作用得更多。

## 哪一个适合你

- **选 Grok Bot**，如果你喜欢构建系统、想要有固定工作的具名智能体，或需要住在 Slack 和 X 里、或在没有 API 的网站上工作的智能体。
- **选 Claude Duet**，如果你想要一个助手，把你的收件箱、日历和杂事交给它，而不必先设计一个团队。
- **两个都运行**，如果你像我一样，已经让 Grok Bot 做一项明确的工作，并想要一个单独的助手处理其他一切。

## 来源

- [SpaceXAI：介绍 Grok Bot](https://grok.com/news/introducing-grok-bot)
- [SpaceXAI：Grok Bot 进入更多方案](https://grok.com/news/grok-bot-more-plans)
- [SpaceXAI：Grok Bot 101 指南](https://grok.com/guides/bot/grok-bot-101)
- [Grok Bot 文档：概览](https://docs.grok.com/grok-bot/overview)
- [The Next Web：SpaceXAI 推出 Grok Bot](https://thenextweb.com/news/spacexai-grok-bot-ai-agents-cursor)
- [Anthropic：介绍 Claude Duet](https://claude.com/blog/claude-duet)
