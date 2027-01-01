---
title: "Grok Bot 好用吗？我的评测与是否值得付费"
linkTitle: "Marketer Matt 长测"
date: 2026-11-05
updatedAt: 2026-12-22
originalTitle: "Is Grok Bot Good? My Review and If It's Worth Paying For"
sourceUrl: "https://marketermatt.com/blog/grok-bot-review"
author: "Marketer Matt"
publisher: "marketermatt.com"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-31
tags: [实测评测, 开放与价格]
products: [grok-bot]
dateNote: "页面署 2026-11-05 发表；价格核于 2026-12-22，updatedAt 取此日。作者 10-29 开始使用，配置与用量多为 11 月初的情况。目录名沿用收录时的 12-22。"
---

{{< source-info >}}

**收录说明**：直接下载后用 extract.py 抽取全文存档。原文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：长期重度使用一手记录（约 50 个 Bot）：Ultra 额度约 30 小时烧完、与 Claude Duet/Dots 对照、1Password 连接器当时损坏需装 CLI。

**保留理由**：独立长测与正面对比，结论与官方叙事有张力。

---

Grok Bot 好用吗？我的评测以及它是否值得付费

[← 返回博客](/blog)

2026 年 11 月 5 日 8 分钟阅读（译注：原文为 "November 5, 20268 min read"，日期与阅读时长连写在一起）

[AI](/blog?tag=ai)[Grok Bot](/blog?tag=grok-bot)[Claude](/blog?tag=claude)[自动化](/blog?tag=automation)

Grok Bot 好用吗？对于快速的重复性任务，好用。要用它运营我的整个业务，它大约 30 小时就烧光了我的 Ultra 套餐。以下是我的评测，附价格。

**Grok Bot 好用吗？我测试后的快速回答（价格核于 2026 年 12 月 22 日）：**

- **Grok Bot 好用吗？** 好用。最明显的用例似乎是极快速、极简单地设置重复任务或检查，以及问答系统。
- **Grok Bot 值不值得？** 值得用。尽管它能做大多数事情，但让它做所有事情并不实际。我试着用它运营整个业务，大约 30 小时就把整个 Ultra 套餐用光了。
- **如果你已经为 Claude 付费，它还值得吗？** 我两个都用。设置新任务比用 Claude 简单得多，而且 Grok 会登录 Claude 不会登录的网站。所有重活仍然由 Claude 完成。
- **它是最好的 AI 智能体吗？** 对我来说，到目前为止是的，在我测试过的三个里面：Grok Bot、ChatGPT Dots 和 Claude Duet。
- **它要多少钱？** The X Subscription 附带 Premium（每月 30 美元）、Super（100 美元）或 Ultra（200 美元）。

下面其余内容是我第一周的 Grok Bot 评测。我现在大约有 50 个 bot，我如何运行它们写在[如何使用 Grok Bot](/blog/how-to-use-grok-bot)里。

所以我在 10 月 29 日星期四开始使用 Grok Bot，立刻就喜欢上了。在我看来，就分块方式和每件事用不同的智能体而言，它的用户界面是与人对话的 AI 智能体中最出色、最直观的。它让人想起 OpenClaw，不过我从未用过 OpenClaw。

![2026 年 11 月 3 日我的 Grok Bot 应用：bot 按公司分组，我的协调员 Q 处于打开状态。消息预览和顶部一行的头像已打码。](images/img-01-fb13f1.webp)

2026 年 11 月 3 日我的 Grok Bot 应用：bot 按公司分组，我的协调员 Q 处于打开状态。消息预览和顶部一行的头像已打码。

## Grok Bot 擅长什么？

最明显的用例似乎是极快速、极简单地设置重复任务或检查，以及问答系统。

我以前主要用 Claude 做过这类事情。有些工作得放到服务器上，然后跑 cron 任务，然后还得有东西监控这个 cron 任务。我还得在某种程度上操心服务器的规格、服务器的权限以及所有这类事情。

Grok 把这些全都抽象掉了，让一切变简单。所以设置一个新任务比用 Claude 简单得多，对非技术人员尤其如此。对非技术人员来说，他们做得非常出色。

## Grok Bot 对比 Claude：谁会替你登录网站？

用 Grok 立刻能看出的另一件事是，它在权限上远没有 Claude 那么挑剔。当你试着让 Claude 在 Chrome 里替你登录一个网站时，它会拒绝，因为它不愿碰你的密码。Grok 则直接要密码，然后登录网站。它保存密码的方式和 Google Chrome 一样，你可以决定以后是否继续使用它，还是只用这一次。

同样，如果你让它买东西，它会要信用卡，然后给你一个一键批准。你批准后，它就继续完成购买。

另一件我原以为自己不会喜欢的事是，它在后台完成一切，我看不到过程。起初这有点让人不安，因为我习惯了看着 Claude 用扩展在浏览器里做一切，一路导航确认它有没有按我说的做。但另一方面，能用自己的电脑而不必盯着每一步其实相当不错，尤其是我同时还在忙一堆别的事情时。所以这一点也非常好。

在密码或信用卡及其使用上，Grok 比 Claude 宽容得多。

## 用 Grok Bot 运营整个业务值不值得？

然而，当要用 Grok 运营我的整个业务时——这差不多是我一开始就着手做的事——我大约 30 小时就烧光了整个 Ultra 套餐。我开始给它派活，然后创建其他智能体并给它们派活，如此往复。之后我开始为用量付费，很容易一天就花掉 100 美元。

![11 月 3 日的用量页面：每周 Ultra 用量池已用 100%，2 天后重置。本月的附加消费已打码。](images/img-02-f8c02d.webp)

11 月 3 日的用量页面：每周 Ultra 用量池已用 100%，2 天后重置。本月的附加消费已打码。

我很快发现，虽然进行长时间对话很方便，但在优化上下文或妥善记住我说过的话方面，它未必比任何其他系统——ChatGPT、Claude 或其他什么——更好。我在 Claude 里不得不逐一解决的所有同样的问题，让它把东西保存到正确的位置、用持久的方式跟踪任务、记忆和项目，全都不会因为界面更漂亮、更新、更闪亮就自动消失。

我在 11 月试用时，Grok 里的 1Password 连接器也是坏的，所以我不得不在虚拟机上安装 1Password 命令行工具，好让智能体能使用它。（1Password 自己的帮助页面当时说，Grok Bot 连接器只能填充网站登录信息，像我这样的商业账户不受支持。）

## 如果你已经为 Claude 付费，Grok Bot 还值得吗？

值得用，而且我把它与 Claude 集成的方式，我认为大体运行良好。完整设置写在[我如何把 Grok Bot 与 Claude 一起使用](/blog/how-to-use-grok-bot-with-claude)里。下面是它最初的样貌。

我在 Claude 里一直在做的一件事，是我称之为响应引擎的东西。在我的几家公司里，我们有需要在支持台回答的支持问题，有需要回复的潜在客户或客户邮件，还有必须请求团队成员批准才能做的事，比如在客户网站上做某些操作。我一直在 Claude 里搭建这个响应引擎。

到这一步，我们基本上打算让 Grok Bot 成为它的前台界面。它能轮询，或被 Slack 等来源的 webhook 唤醒，这一点非常好，而且比让 Claude 来做更容易即插即用。

所以当前计划和实现是让 Grok Bot 负责实际与团队成员和客户沟通，无论是在 Slack、电子邮件、WhatsApp 还是我们的支持台，诸如此类。然后所有重活由 Claude 完成。

有一些视频讲如何在 Grok Bot 的虚拟电脑——不管它叫什么——上安装 Claude。所以我照做了。但这样做并不能让 Grok Bot 遵循我早已在 Claude 里费尽心力搭建的所有流程。所以我们要撤回这一步，基本上搭建了一个队列。

![我们的用量耗尽时，我让 Q 暂停所有 bot 直到重置。Claude 在此期间继续处理队列。](images/img-03-57763b.webp)

我们的用量耗尽时，我让 Q 暂停所有 bot 直到重置。Claude 在此期间继续处理队列。

Jarvis 是我们对自己 Claude 设置的称呼。并不是说 Jarvis 不能在这些智能体背后支撑，而是 Jarvis 不会推动这些事情向前，也不会汇报它们。Grok 的 bot 做这些，Jarvis 完成它们排入队列的工作。

## 截至 11 月 3 日我的 Grok Bot 设置

- Grok Bot 应用里有 22 个 bot，各自有各自的职责。其中几个：Donna 负责我的收件箱（电子邮件、Slack 和 WhatsApp）、通话和通话记录。Alfred 负责我们代理公司的潜在客户、每次已预约通话前的简报，以及提案。Pepper 负责社交媒体。Felix 观察其他搭建者在做什么，并把信息转给负责那项工作的 bot。Q 负责整个系统如何运转，并设置新的 bot。
- 11 月 3 日，Grok 的 bot 负责我们 106 个在线重复流程中的 101 个。Jarvis 负责 3 个，我的 ChatGPT Dot 负责 2 个。
- 当晚的计划：Grok 的 bot 负责每一个流程，从检查到推动其向前并汇报，Jarvis 一个都不负责。
- 已计划、尚未上线：每个客户一个客户经理 bot，向它汇报的专家 bot，以及我们自己每个产品一个 bot。Q 将在 11 月 5 日星期四设置新的 bot，它们的名字尚未最终确定。
- 一份共享的工作清单。两台 PC 和一台 Linux 云服务器上的 Claude 工作进程从清单中领取工作，并通过我们自己的流程运行。另一个方向——清单把工作交给 Grok 的 bot——正在接通。
- Grok 的代码和规则变更以拉取请求（pull request）形式提交。自 11 月 2 日起，另一个 AI 会在每次变更落地前审查。在一次数据清理变更中，该审查发现了 3 个阻断性问题，包括一个原本会删除账单历史的错误。3 个问题都在上线前修复了。
- 自 11 月 3 日起，每个 bot 的规则都要求把聊天中重要的内容保存到我们自己的表里，外加一份每日摘要。
- 我们的 Grok 用量在 11 月 2 日耗尽，所以 bot 被暂停，直到 11 月 5 日每周重置。

![谁负责我们的 106 个重复流程，来自我们 2026 年 11 月 3 日的流程表：Grok 的 bot 101 个，Jarvis（我们的 Claude）3 个，我的 ChatGPT Dot 2 个。按计划，Jarvis 一个都不负责，而是在 bot 背后完成工作。](images/img-04-86e592.webp)

谁负责我们的 106 个重复流程，来自我们 2026 年 11 月 3 日的流程表：Grok 的 bot 101 个，Jarvis（我们的 Claude）3 个，我的 ChatGPT Dot 2 个。按计划，Jarvis 一个都不负责，而是在 bot 背后完成工作。

## Grok Bot 比 ChatGPT Dots 或 Claude Duet 更好吗？

对我来说，到目前为止是的。Grok 的好处在于，我可以为业务所需的每件事设一个独立智能体，也为每家公司设独立智能体。Dot 是一个很长的聊天会话，这似乎并不比 ChatGPT 本身更高效。

我也一直在测试 ChatGPT 的 Dot 和 Claude Duet。Dot 我用过，但就像我爱说的那样，它就是没有 Grok Bot 那么丝滑。用 Grok Bot，你甚至可以叫它更新自己的头像，而 Dot 连上传头像的地方都没有。

Duet 我在不到 24 小时内就获批了，我对此很感激，但它确实感觉不够成熟，与 Grok Bot 相比尤其明显。

## Grok Bot 要多少钱？截至 2026 年 12 月 22 日的价格

Grok Bot 随 The X Subscription 提供，后者于 2026 年 10 月 12 日向新客户开放。价格来自官方定价页。

- Plus，每月 8 美元：不包含 Grok Bot。
- Premium，每月 30 美元或每年 300 美元：包含，用量是 Plus 的 4 倍。
- Super，每月 100 美元或每年 1,000 美元：包含，15 倍。
- Ultra，每月 200 美元或每年 2,000 美元：包含，50 倍。

Grok Bot、Grok 以及 Grok Build 中的 Grok 模型都从同一个共享池取用，该池每周重置。超出池后，你购买预付费充值额度。如果你不想在池外付费，就把自动充值（Auto Top-up）关掉，或设置月度上限。（在较旧的 Grok Build 套餐上，该设置叫按需用量（on-demand usage）。）关掉后，你的 bot 会在每周限额用完时停止，并在重置时恢复。xAI 并未公布每周池按 token 或美元计算有多大。

## 如何注册 Grok Bot

1. 在 The X Subscription 订阅 Premium、Super 或 Ultra：<https://docs.x.ai/x-subscription/pricing>
2. 从 <https://x.ai/bot> 下载应用（Windows、Mac 和 Linux，外加 iPhone 和 Android 应用）。
3. 在欢迎界面选择「登录」，然后在浏览器中完成。Grok Bot 使用 Grok Build 账户登录。
4. 应用会创建你的第一个 bot，名为「Grok Bot」。用侧边栏的「+」添加更多 bot。

## Grok Bot 评测：常见问题

### Grok Bot 要多少钱？

它随 The X Subscription 的 Premium（每月 30 美元）、Super（100 美元）或 Ultra（200 美元）提供。超出每周池后，你购买预付费充值额度。

### Grok Bot 比 Claude 更好吗？

就设置重复任务和检查而言，在我看来是的。设置新任务比用 Claude 简单得多，对非技术人员尤其如此。但所有重活仍然由 Claude 完成。

### Grok Bot 值不值得？

我试着用它运营整个业务，大约 30 小时就烧光了整个 Ultra 套餐，之后我很容易一天花掉 100 美元。所以我们把它当前端，让 Claude 做重活。

### Grok Bot 的 1Password 连接器能用于商业账户吗？

11 月我试用时不能。1Password 的帮助页面说商业账户尚不受支持，所以我在虚拟机上为智能体安装了 1Password 命令行工具。

## 我的更多测试文章

- [如何使用 Grok Bot：我实际如何运行我的 bot](/blog/how-to-use-grok-bot)
- [Grok Bot 对比 ChatGPT Dots 对比 Claude Duet](/blog/grok-bot-vs-chatgpt-dots-vs-claude-duet)
- [官方 Grok Bot 手册与我的 bot 实际发生了什么](/blog/grok-bot-best-practices)
- [Grok Bot 对比 Claude Code：先在 Grok 里起步，再写成脚本](/blog/grok-bot-vs-claude-code)
- [我的 Claude Duet 评测](/blog/claude-duet-review)
- [我的 ChatGPT Dots 评测](/blog/chatgpt-dots-review)
- [如果你不是开发者，如何使用 Claude Code](/blog/how-to-use-claude-code-not-a-developer)

如果我在使用 Grok Bot 过程中还有更多想说的，我会回来更新这篇。

如果你想跟进，[在 X 上关注我](https://x.com/marketermatt)，或通过电子邮件[获取我给我的 AI 智能体定的规则](#get-the-rules)。

-Matt

免费下载

## 我给我的 AI 智能体定的规则

这些就是我的 AI 智能体工作时遵循的规则：它们在做什么之前必须先问我什么、能花多少钱，以及在任何事情被称作完成之前要检查什么。它们是可以直接放进 Claude Code 或 Grok Bot 的文件。留下你的邮箱，就能在这里拿到。随时可退订。
