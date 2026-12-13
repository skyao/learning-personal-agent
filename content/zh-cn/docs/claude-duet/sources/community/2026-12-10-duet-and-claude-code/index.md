---
title: "Claude Duet 与 Claude Code 如何协同"
linkTitle: "Duet 与 Claude Code"
date: 2026-12-10
originalTitle: "Claude Duet and Claude Code: how they work together"
sourceUrl: "https://vanja.io/claude-duet/"
author: "Vanja"
publisher: "vanja.io"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-10
dateNote: "页面主标题为「The Agent That Speaks First」，结构化数据 headline 为「Claude Duet and Claude Code: how they work together」，originalTitle 按后者记"
tags: [连接器, 安全, 实测评测]
products: [claude-duet]
---

{{< source-info >}}

**收录说明**：直接下载后用仓库脚本 extract.py 抽取；头图已下载到 images/，内嵌的 Anthropic 发布影片改为视频链接行，删去文末相关阅读与订阅区，去掉链接中的 ref 跟踪参数。作者明确写明未跑过 Duet 会话（「I haven't run a Duet session」、给出的提示词未在 Duet 中测试，Duet 行为部分来自 Anthropic 页面），只在本机核查了 Claude Code 与桌面应用；文中额度表为 11 月旧口径（每周 500 美元、总额最高 3,500 美元、仅限 11 月 23 日前已有 Duet 与付费套餐的部分美国账号），未反映 12 月 10 日新推出的 12 月优惠。原文全文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：作者梳理 2026-12-10 Duet 退出研究预览后的开放情况（Pro、Max、Ultra、Team，153 个国家，EEA、英国和瑞士除外，Team 通常 12 月 17 日自动开启，默认 Opus 5.5，与 Claude、Claude Code 共用额度池、后台工作计入每周而非五小时限额），并给出一个首次会话的八步流程，其中具体提示词为作者自拟、未在 Duet 中跑过。Duet 可启动云端 Claude Code 会话，也可经 Remote Control 给本机已运行会话发消息；作者指出 Anthropic 两处对审批的描述不一致（发布文称无需每次权限卡、由 Auto mode 逐条检查，帮助文档称设计为先问、除非选择始终允许），且 Claude Code 的更新日志与文档从未提及 Duet，没有 Duet 命令、标志、设置、hook 或插件，也无文档说明 Duet 会加载本地 MCP 服务器、技能或 hooks。作者在本机核查：Claude Code 2.1.341 的帮助无 Duet 命令、缓存的更新日志零次提及 Duet，Claude 桌面应用则有 Duet 邀请与密码管理器路由。结论是让 Duet 负责在邮件、日历和聊天中发现工作、让带 hooks 与评审门的 Claude Code 做事，并给出围栏建议（只给一个具名 Remote Control 会话、不用 bypass 权限模式、保留审批卡等）；文末附三项带概率的猜测（Claude Code 文档 2027-03-31 前提及 Duet 65%、EEA 等地 2027-06-30 前开放 55%、2027-12-31 前推出公开 API 或 SDK 25%）。

**保留理由**：已收资料中对 Duet 与 Claude Code 协同关系最系统的独立梳理，含审批口径矛盾、Claude Code 侧零文档的核查和提示注入围栏建议；作者未实跑 Duet，结论属基于官方文档的分析。

---

先开口的 agent

Claude Duet 今天退出了研究预览（research preview），现在可以把工作交给 Claude Code 了。一个可以跟着走的首次会话、Claude Code 联动如何运作、Anthropic 自家文档在哪些地方自相矛盾，以及在一套自建 harness 里该在哪里给它围栏。

![夜晚昏暗书桌上的一台笔记本，屏幕上是发光的代码；旁边悬浮着一台云电脑，核心呈琥珀色，四周环绕着邮件、日历和聊天图标，正向前送出一个发光的消息气泡。](images/img-01-4633c7.webp)

[视频：Claude Duet 发布影片（1 分 36 秒）](https://storage.ghost.io/c/fc/64/fc6494bc-dca3-43d9-aa38-8924d76cc047/content/media/2026/12/claude-duet-97c197cb19b2.mp4)

《Claude Duet: Work has a new rhythm》，Anthropic（2026）。与 Claude Duet 共度的一个工作日：一份晨间简报、一份它未经要求就起草好的每周更新、去办公室路上的语音脑暴，以及一个它在后台持续构建的原型。

我运行的每个 agent 都在等我。我打开终端，输入提示词，一个 Claude Code 会话就开始干活。Claude Duet 反过来：它在云端用自己的电脑读你的邮件、日历和聊天，判断哪些事需要你，然后先开口。上面的发布影片正是从这一点开场——早晨的一条手机通知。

12 月 10 日，Anthropic 把 Duet 带出了研究预览。它开放了，没有候补名单，在 150 多个国家的 Pro、Max、Ultra 和 Team 套餐中可用。同一次发布还让 Duet 能启动 Claude Code 会话，并给已在运行的会话发消息，无论是在云端，还是通过 Remote Control 在你自己的机器上。这才是笔者关心的部分。我运行的是一套围绕 Claude Code 搭起来的 harness，问题不在于 Duet 是否聪明，而在于一个先开口的 agent 是否该站在一个干活的 agent 前面。

## 太长不看（TL;DR）

- **一个有自己的电脑、会主动行动的 agent。** Duet 运行在一台云机器上，有自己的浏览器，每隔几小时检查一次已连接的应用，发送晨间简报，并在你笔记本合上时继续工作。默认使用 Opus 5.5。
- **退出了预览，但不是「一般可用」。** Anthropic 的页面不用这个说法。Enterprise 仍是私有测试版，Mac 的 computer use 是 beta 且默认关闭，EEA、英国和瑞士仍被排除在外。
- **没有额外价格，同一个额度池。** Duet 使用与 Claude 和 Claude Code 相同的限额。它的后台检查计入每周限额，而不是五小时限额。
- **它能驱动 Claude Code，但只有 Duet 这么说。** 它会启动云会话，并给正在运行的会话发消息，包括你电脑上的 Remote Control 会话。Claude Code 的更新日志和文档从未提到 Duet，而 Anthropic 对审批环节的两处描述互相矛盾。
- **你的 harness 不会跟着过去。** 没有任何文档说明 Duet 会加载你本地的 MCP 服务器、技能或 hooks。它只能通过给拥有这些工具的会话发消息，才够得到你的 Claude Code 工具。
- **我的判断：** 让 Duet 去发现邮件、日历和聊天里的工作；让带着 hooks 和评审门（review gate）的 Claude Code 去做这些工作。

## 从这里开始

**你的第一次 Claude Duet 会话。** 两个应用、一个任务、一个 Claude Code 会话。

1. **确认你能不能拿到它。** 你需要 Pro、Max、Ultra 或 Team，且计费地在 153 个支持国家之一（不含 EEA、英国或瑞士）。在 Team 上，由所有者在 Organization settings > Products > Claude Duet 中开启；否则它通常会在 12 月 17 日自行开启。在 Team 和 Enterprise 上，Remote Control 是 Claude Code 的一项设置，默认关闭，所以要问你的管理员。
2. **打开它。** 从 Duet 产品页获取 iPhone、Android 或 Mac 应用，或在浏览器中使用 claude.ai/duet。Mac 应用需要 Apple 芯片和 macOS 26.5 或更高版本。用你的 Claude 账户登录。
3. **连接两个应用就够了。** 邮件和日历已经足够。你已连接到 Claude 的应用会一并带过来，所以在添加更多之前先读一遍列表：在一处关闭某个应用，两处都会关闭。
4. **给它一个边界明确的任务。** Anthropic 自己的例子就管用：「在我下午 2 点的会议之前，整理一份关于这家公司的简报。」在执行敏感操作前，它会显示一张卡片，写明操作、目的地和内容。选「仅本次允许」。先不要设置常驻规则。
5. **让它看到 Claude Code。** 打开 Change Claude's access（Web：Settings > General；Mac：Settings > Connections > Other Claude apps），允许它与你的 Claude Code 会话协作。
6. **为它开一个会话。** 在终端里，在一个你愿意让同事碰的仓库中，运行 `claude remote-control --name duet-inbox --permission-mode default`。
7. **交给它一个只读任务。** 在 Duet 中输入：「让我的 Claude Code 会话 duet-inbox 跑测试，并总结哪些失败了。不要编辑。」预计 Duet 在给会话发消息前会先问你，也可能要求你把聊天限制在受信任的设备上。批准一次，然后看终端：会话照常工作，Duet 在它的会话串（thread）里回报。
8. **收尾，并知道刹车在哪。** 在终端里停止 Remote Control。要停止它按计划运行的东西，用「Pause all scheduled tasks」。计划任务并不总是在行动前先问。

没有终端？跳过第 6 步，输入：「在我的仓库上启动一个 Claude Code 会话，来做 [任务]。」它会在 Anthropic 的云端运行。

这些步骤依据 Anthropic 的帮助文章 [Get started with Claude Duet](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet) 和 [Install and use Claude Duet for Mac](https://support.claude.com/en/articles/18942477-install-and-use-claude-duet-for-mac)，两篇均于 12 月 10 日更新。`claude remote-control` 的选项来自 Claude Code 2.1.341 中 CLI 自身的帮助。确切的提示词是笔者自拟的：我没有在 Duet 中运行过它们（详见下文）。

## 发布了什么，何时发布

Duet 于 10 月 21 日作为候补名单制的研究预览[发布](https://claude.com/resources/articles/claude-duet)，「从美国 Pro 和 Max 订阅者开始」。从产品页的存档副本看，Ultra 在 11 月中旬加入，印度、印度尼西亚、巴西和日本在 12 月初加入。今天的[公告](https://claude.com/resources/articles/claude-duet-waitlist-lifted)称，它「已退出研究预览，在 150 多个国家面向 Pro、Max、Ultra 和 Team 套餐提供，无需候补名单」。

读一读措辞。Anthropic 的页面没有称 Duet 为「一般可用」。那条[更新日志条目](https://claude.com/changelog/claude-duet-out-of-research-preview)根本没有阶段标签，而 10 月的条目都标了 Beta。退出研究预览是比 GA 更弱的说法，有些报道会把两者混为一谈。

| 问题 | 回答 |
| --- | --- |
| 套餐 | Pro、Max、Ultra 和 Team，「不额外收费」。不含 Free。Enterprise 可申请私有测试版。 |
| 地区 | 153 个国家，按你套餐的计费国家计。尚不含 EEA、英国或瑞士。 |
| 应用 | iPhone、Android、Mac（Apple 芯片，macOS 26.5+）和 claude.ai/duet。未提及 Windows 应用。 |
| 模型 | Opus 5.5。在 Pro 和 Team Standard 上无法更改。Max、Ultra 和大多数 Team Premium 席位可以切换到 Fable 5.2，或选择投入档位（effort level）。 |
| 限额 | 与 Claude 和 Claude Code 同一个池。后台工作计入每周限额，而非五小时限额。 |
| 达到限额时 | 晨间简报和检查暂停。只有开启使用额度（usage credits）时，例行任务（Routines）才会继续。 |
| Team | 通常会在 12 月 17 日自行开启，除非所有者保持关闭。 |
| 促销额度 | 每周 500 美元，最高 3,500 美元，至 2027 年 1 月 8 日，仅限 11 月 23 日之前已拥有 Duet 与付费套餐的部分美国账号。不覆盖 Duet 启动的 Claude Code 会话。 |

## 它如何工作

**它有自己的电脑。**「Claude Duet 在云端有自己的电脑和浏览器，因此在你离开时也能继续工作。」你现在可以观看那个浏览器、接管它，并在完成登录或付款这类步骤后交还给它。在 Mac 上，你还可以让它使用应用（beta，默认关闭），或读取你选定的文件夹。经你许可，它可以切换到你自己的 Chrome。

**它是检查，不是监视。** 它「每隔几小时检查一次已连接的应用，推进工作，并跟进已经安静下来的会话串」。10 月的文章给出了原因：不停地检查「会快得多地耗掉你套餐的限额」。代价是，紧急消息可能要等到下一次检查。

**它先开口，在一个会话串里。** 每天早上它会发送「一份简短简报，可能包含你的优先事项、隔夜更新，以及当天会议的准备」。影片展示了一份：一个需要你表态的会话串、已经起草好邀请的面试跟进、一个它提议改期的下午会议，以及一份它发现遗漏、经语音批准后的每周更新。这是一个产品经理的一天，不是工程师的。其他一切都活在一个连续的会话串里，此外还有共享同一记忆的频道、用于进行中、已保存和过去工作的 Tasks 标签页，以及用于已完成产出的 Make 标签页。

**它使用你的 Claude 账户。** 记忆、技能、插件和已连接的应用都会带过来。Anthropic 统计「Claude Marketplace 中有超过 15,000 个连接器和插件」，高于 10 月的 6,000 个。有些连接器（其中包括 Slack）在 Duet 中功能有限。

**它主要会先问。** 在发送敏感消息、付款或删除之前，它被设计为先显示「操作、目的地和内容，包括每一位收件人」，然后等待。在重要操作旁边还会运行一道单独的检查，「基于 Claude Code 的 auto mode 分类器构建，并为 Claude Duet 做了扩展」。你可以批准一次，或一次性告诉它哪些步骤可以不问就做。付款、转账、删除订单和创建账户永远不适用这类规则。10 月时，Duet 承诺在发送、付款、登录或删除之前等待批准。同一篇文章现在说「它不总是先问，例如当它运行你安排的任务时」，而今天的发布在邮件、日历和文档工作前请求确认的频率「减少了约三分之一」。

**有些事始终被禁止。** 交易证券、在账户之间转移资金、访问他人的账户，即使你批准也会被拒绝。密码通过单独的登录表单处理，agent 机器之外的一个代理只在请求发出时插入令牌，因此模型被设计为永远看不到它们。

**它也会出错。** Anthropic 自己的告诫：它「可能误读一个会话串，或误判什么紧急」，而面对提示注入（prompt injection），「没有完美的防御」。

## Duet 与 Claude Code

摘自今天的公告：「你现在可以从应用启动一个项目或 Claude Code 会话，并选择它可以读取和操作什么。」Anthropic 的开发者账号 [@ClaudeDevs](https://x.com/ClaudeDevs/status/2131092474659541373) 说得更直接：Duet「可以启动新会话，并给已在运行的会话发消息，无论是在云端，还是通过 Remote Control 在本地。只要告诉它把一份缺陷报告交给 Claude Code，或查看你的重构进展如何」。

这给出两条官方路径：

- **云端。** Duet 在 Anthropic 的机器上启动一个 Claude Code 会话。你的笔记本可以一直合着。
- **你的机器。** 你在一个仓库中启动 Remote Control，Duet 给那个会话发消息。代码在本地运行，在你的权限和 hooks 之下。

**Anthropic 用两种说法描述审批环节。** 公告说 Duet「可以给你的 Claude Code 会话和项目发消息，而无需每次都弹权限卡，并且 Auto mode 会检查每一条」。而[帮助文章](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet)说它「被设计为在给会话、任务或项目发消息之前先询问，除非你选择始终允许」。我的理解是：它默认会问，而「始终允许」会去掉卡片，同时分类器继续检查。Anthropic 没有这样说过，所以第一次要按会弹卡片来准备。在 Team 上，由管理员决定 Duet 是否可以与每个用户的聊天、项目、Claude Code 会话和 Cowork 任务协作。

**这是单向的。** 关于这一集成的每一个官方说法都来自 Claude Code 文档之外：claude.com、帮助中心和 @ClaudeDevs。Claude Code 的更新日志和文档中不含「Duet」一词。Claude Code 中没有 Duet 的命令、标志、设置、hook 或插件，也没有哪个版本加入过支持。有几项 Claude Code 的改动与之相邻，却没有点名它。自 2.1.166 起，从其他 Claude 会话转发的消息「不再携带用户权限」，接收方会拒绝转发的权限请求。自 2.1.326 起，当「你的会话在已保存的 claude.ai 登录之外还使用了 API key、auth token、profile 或 workload identity」时，Claude 发往另一台机器上会话的消息会被拒绝。Duet 的消息是否走这条跨会话路径、是否遵守其 `crossSessionInbound` 设置，没有文档说明。如果你用 API key 运行会话，先测试再依赖它。

**Duet 本身够不到的东西。** 它使用你 claude.ai 账户的连接器、技能和插件；没有任何文档说明它会加载你本地的 MCP 服务器、技能或 hooks。在 Mac 上，添加的文件夹是只读的，而且「你不能添加系统或源代码文件夹」。hooks 在那里也围不住它：「不支持用 hooks 限制 computer use 或文件夹。」为组织关闭 auto mode 或 Cowork 并不会关闭 Duet。

**今天之前的社区路径。** 一个第三方中继 [Crosswalk](https://crosswalk.to/agents/claude-duet-and-claude-code) 从 11 月起就让两个 agent 向一个共享的 MCP 会话串发帖，每条消息都经过那个第三方。12 月 4 日的一篇 [note.com 日文指南](https://note.com/df_bayesian3761/n/nc5c8de5a7fd6)在 Claude Code 中启动 Remote Control，让 Duet 与那个会话对话，每条消息都用「仅本次允许」批准。它比官方路径早了六天。有一个坑：npm 上的 `claude-duet` 包与它无关，它是在两个开发者之间共享一个 Claude Code 会话。

## 给工程师的四条提示词

这些是笔者的建议，不是 Anthropic 的，也尚未在 Duet 中测试。前两条基于 Anthropic 自己的例子。

**来自频道的一份缺陷报告。** Duet 会跟进你所在的频道，标出有时效性的事，「即使你没有被打上标记」。Slack 支持有限，所以把请求保持得窄一些。

```
Read today's thread in
the bugs channel. Sum up
the report in five lines.
Then ask my duet-inbox
session to reproduce it
and write a failing test.
No commits, no pushes.
```

（译注：意为「读一下 bugs 频道里今天的讨论串。用五行总结这份报告。然后让我的 duet-inbox 会话复现它，并写一个会失败的测试。不要提交，不要 push。」）

**隔夜检查。**

```
Check my Claude Code session
on the auth refactor. Tell
me what changed, what
failed and what it needs
from me. Ask before you
reply to it.
```

（译注：意为「检查我正在做认证相关重构的 Claude Code 会话。告诉我改了什么、什么失败了、它需要我做什么。回复它之前先问我。」）

**安静的评审。** Duet 会跟进已经安静下来的会话串。

```
Check my inbox for review
comments on my open PRs.
If I haven't answered one
in a day, remind me and
draft the reply. Don't
send it.
```

（译注：意为「检查我的收件箱里关于我未合并 PR 的评审评论。如果有一条我一天没回，提醒我并起草回复。不要发送。」）

**散步。** 影片展示了去办公室路上的脑暴如何变成一个任务。同样的动作也适用于代码：

```
Turn what I just said into
a plan for a cloud Claude
Code session. Send me the
plan before it starts.
```

（译注：意为「把我刚说的内容变成一个云端 Claude Code 会话的计划。计划开始前先发给我。」）

## 它适合自建的 Claude Code harness 吗？

我的设置：一个启动每个会话的包装命令、许多并行会话、技能、守护 git 并记录每个会话做了什么的 hooks、运行到验证器通过为止的无头 `claude -p` 循环，以及任何东西发布之前的隔离评审门。每个交互式会话都已经[从 Remote Control 启动](https://vanja.io/the-phone-is-just-another-tab/)，所以 Duet 第一天就能触到它们全部，这是我会首先改掉的一点。

**Duet 真正加分的地方。** harness 非常擅长你已定义好的工作。它对还没走到终端的工作是盲的：埋在频道里的缺陷、安静下来的评审人、我答应过又忘掉的更新。恰好检查这些输入，从一台不需要我打开笔记本的机器上做，正是 Duet 的全部目的。晨间简报和语音脑暴可能成为比手机上的终端更好的前门。

**重叠的地方。** 启动云会话或操纵 Remote Control 会话，是 Claude 应用的 [Code 标签页](https://vanja.io/claude-code-mobile-tabs/)已经能做的事。Duet 的例行任务与计划循环重叠，它自己的云端编码任务与云端 Claude Code 会话重叠。每一种情况下，带我的 hooks 和评审门的都是 harness 那一版。Duet 的编码任务两者都没有，所以任何触及仓库的事都留在 Claude Code 里。

**代价在哪。** Duet 用的是同一个池，帮助中心警告说后台工作可能让每周限额更早到来。一套本已在限额附近跑循环的 harness，现在要与一个自己会来检查的 agent 共享它。我没有找到设置检查频率的选项；我找到的最接近的刹车是「Pause all scheduled tasks」。

**需要在哪围栏。** Duet 整天读不可信的文本，来自邮件、聊天和文档，然后可以往我机器上的会话里打字。这是教科书式的提示注入路径。Anthropic 对这些消息运行它的分类器，而 Claude Code 不信任转发的权限请求，如果 Duet 的消息确实以转发消息的形式到达的话。我不会只依赖其中任何一个。在 Claude Code 里，我用自己写的 hooks 和权限来围住行为；在 Duet 里，我得到的是卡片、常驻规则和一个分类器。这对邮件够用，但替代不了我的评审门。

我会这样组合它们：

- **只开一扇门，而不是全部。** 给 Duet 一个具名的 Remote Control 会话，放在它自己的 worktree 里，并在 Duet 有访问权期间，让其他会话不运行 Remote Control：Anthropic 没有记录按会话授权的方式。
- **绝不绕过。** 用 `--permission-mode default` 或 `acceptEdits` 启动那个会话。它是一个普通的本地会话，所以你的 hooks 会生效；保持 git 守卫开启。
- **Duet 提要求，harness 做决定。** 每条 Duet 发往会话的消息都应只要求摘要、失败的测试或草稿，绝不要求合并或发布。评审门留在原处。
- **一个时间表只归一个所有者。** 不要运行与你循环重复的 Duet 例行任务。
- **保持审批卡开启**，直到你观察了一周它发给 Claude Code 的东西。然后写出明确列出允许内容的常驻规则。

**我的判断。** Duet 不替代 Claude Code harness 的任何部分，也不该去运行一套 harness。如果你的瓶颈是注意到工作而不是做工作，如果你的积压大量始于邮件和聊天而不是仓库，它就值得一个位置。如果你的每周限额已经是约束，或者你的套餐计费地在 EEA、英国或瑞士，那就暂时跳过。

## 我能测什么，不能测什么

我没有跑过 Duet 会话。今天我在自己的 Mac 上核查的是：

- **Claude Code 没有任何 Duet 界面。** `claude --version` 报告 2.1.341。它的帮助中没有列出 Duet 命令，其缓存的更新日志零次提到 Duet。对二进制做字节搜索，只找到一个匹配名为「Claude Duet」的应用的模式。
- **桌面应用知道它。** Mac 版 Claude 桌面应用带有 Duet 邀请的路由和一个 Duet 密码管理器页面，以及连接器登录回调中对「ClaudeDuet」用户代理的检查。我的推断：Duet 是一个自己的客户端，共享 Claude 的连接器登录。
- **没有亲手跑会话。** 没有安装 Duet 应用，我也没有为这篇文章登录，所以这里关于 Duet 行为的一切都来自 Anthropic 的页面。

## Anthropic 没有说的

- **Duet 的训练声明。** 我没有找到 Duet 专属的模型训练说明。我的假设：适用你套餐的常规条款，Pro、Max 和 Ultra 适用消费者条款（Consumer Terms），Team 适用商业条款（Commercial Terms）。
- **它如何够到 Claude Code。** 没有文档说明 Duet 的消息走哪个通道、由哪些 Claude Code 设置管控，或哪个版本首次支持。
- **API。** 没有 Duet API 或 SDK，也没有公布计划。它的凭据设计「沿用我们为 Claude Managed Agents 使用的设计」，那是一条设计说明，不是接口。
- **合规。**「Claude Duet 的聊天，包括截图和来自文件的文本，尚未进入 Compliance API。」

## 三个猜测

这些是我的猜测，标注日期以便日后核对：

- **Claude Code 的文档或更新日志在 2027 年 3 月 31 日前会点名提到 Duet（65%）。** 只在一边记录的集成很难获得支持，而 Anthropic 12 月 17 日的网络研讨会承诺指导如何「与其他 Claude 产品一起」使用 Duet。
- **Duet 在 2027 年 6 月 30 日前进入 EEA、英国或瑞士（55%）。** Anthropic 说正在推进，未给日期。
- **Anthropic 在 2027 年 12 月 31 日前推出公开的 Duet API 或 SDK（25%）。** Duet 是为专业人士和小企业主打造的，Anthropic 公布的内容没有任何迹象指向开发者接口。

## 最后的话

Claude Code 让做工作变得便宜。剩下的是注意到工作：你扫过的那条消息、你欠下的那次评审、隔夜变红的那个测试。Duet 是对此的一个严肃回答，来自一台在你离开时仍在工作的机器。把它当调度器用。在 Claude Code 记录下它这一侧的对话之前，把 Duet 发给会话的每条消息都当作一个不可信的请求，仍需由你的 harness 审批。
