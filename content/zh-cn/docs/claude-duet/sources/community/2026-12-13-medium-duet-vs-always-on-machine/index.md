---
title: "Claude Duet 与常开 Claude Code 机器对照：价格、速度与成本"
linkTitle: "Medium：Duet 成本对照"
date: 2026-12-13
originalTitle: "Claude Duet vs. an Always-On Claude Code Machine: Price, Speed and Cost"
sourceUrl: "https://medium.com/@miu.aco.software/claude-duet-vs-an-always-on-claude-code-machine-price-speed-and-cost-9782ea87d8d1"
author: "Miura Acoustic"
publisher: "Medium"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-13
dateNote: "作者 RSS 发布时间 2026-12-14T01:05:57Z，美东 12-13 晚"
tags: [实测评测, 开放与价格, 运行环境, 模型]
products: [claude-duet]
---

{{< source-info >}}

**收录说明**：原站直接下载返回 403，取文依据作者 Medium RSS 全文（content:encoded）；删去文末统计像素。原文存于 original.md，已翻译。

**内容摘要**：Pro 用户首日用 Duet 数小时内完成自有营销数据服务的规格、数据库与 API 设计、Docker 骨架与真实数据连接器，并跑在自家 Ubuntu 机上，约耗 100 美元推广额度（周额度五分之一）。速度为体感对照（未计时）：自家常开机器约 20 分钟的活 Duet 约 30 分钟，骨架 31 测试约 35 分钟、连接器 64 测试约 36 分钟。文中称 Pro 与 Team Standard 固定 Opus 5.5、不能选模型与 effort（据官方帮助页）；Duet 云机可跑 Docker 但无法从自家浏览器打开应用，闲置后工作环境会被清（作者让 Duet 自测确认）。Duet 发起的 Claude Code 与 Cowork 会话不走推广额度、走套餐额度。

**保留理由**：首篇带真实额度消耗与速度记录的成本对照实测，云机环境闲置清除、Docker 应用不可外访为新细节。

---

![](images/img-01-ac7cd4.png)

### 引言

我是 Shu，一名做网站和应用的开发者。我主要写 Flutter 和 Java。

起因是我决定为自己的一款应用 Memotori 做一个营销工具。当时，Claude Duet 包含在我的 Pro 套餐里，不额外收费，还附带免费额度。既然可以免费试用，我就想看看它和我放在家里常开的机器相比如何，于是用 Duet 做了这个工具。

Memotori 是一款转写与摘要应用，把录音、笔记、转写文本和摘要都放在一条笔记里，并且完全在你的设备上运行。你的音频和转写文本绝不会被发送到任何地方（我在[这篇文章](https://medium.com/@miu.aco.software/i-was-tired-of-switching-between-obsidian-and-my-transcription-app-so-i-rebuilt-it-as-a-notes-app-1c2c73b26500)里写过）。它已在 Microsoft Store 上面向 Windows 发布，也在 Mac App Store 上架，下载链接在本文末尾。

#### 我做了什么

在用 Claude Duet 的第一天，我跟它聊起了我自己一个用来收集营销数据的 Web 服务。那天下午的几个小时里，我们从敲定规格，走到数据库设计、API 设计、一个能在 Docker 里运行的骨架，以及能拉取真实数据的连接器，最后它跑在了我家的 Ubuntu 机器上。

这个服务把应用和网站的下载量、页面浏览量、社交媒体曝光量和广告效果汇集到一处，并由 AI 建议下一步动作。我先自己拿它给 Memotori 用，设计上也考虑到以后可以让别人使用。

本文先说结论，再说理由：价格、Duet 与我的常开机器相比如何、模型选择，以及速度。

### 结论：免费额度用完之前值得用，之后常开机器更好

- **价格：** 在免费额度有效期内（每周 500 美元，直到 2027 年 1 月 8 日太平洋时间晚上 11:59），Duet 不会消耗你的 Pro 额度。不过，一天开发花掉约 100 美元，还是让人觉得贵。
- **速度：** 我感觉它更慢。在我的 VC65 上大约 20 分钟的工作，在 Duet 上感觉要 30 分钟左右。
- **模型：** 在 Pro 套餐上，你不能选择模型，也不能选择投入强度（effort）。
- **额度用完之后：** Duet 和我 VC65 上的 Claude Code 将共用同一份 Pro 额度。所以我认为常开机器是更好的选择：我能自己选模型，感觉更快，还能在 Docker 里启动我的应用并检查它们。如果你手头有余钱，又不想在家里多放一台硬件，Duet 仍然值得用。

### 价格：包含在 Pro 里，目前还有免费额度

Claude Duet 包含在 Claude 的 Pro、Max、Ultra 和 Team 套餐里，不需要单独订阅。它也和网页版 Claude、桌面应用以及 Claude Code 共用同样的用量限制（截至 2026 年 12 月 13 日，据[官方定价页面](https://claude.com/pricing)）。

目前还有专门给 Duet 的免费额度（据[官方帮助文章](https://support.claude.com/en/articles/18709048)）：

- **金额：** 每周 500 美元。未用完的额度不结转，且每 24 小时可能有 75 美元的上限。
- **期限：** 2026 年 12 月 10 日至 2027 年 1 月 8 日太平洋时间晚上 11:59。企业套餐不包含在内。
- **使用顺序：** Duet 会先使用这笔额度，再用你套餐的限制，所以只要额度还有剩余，你的 Pro 份额就不会被动用。
- **不覆盖的部分：** Duet 发起的 Claude Code 会话（在我的情况下，是在家里 Ubuntu 机器上做测试）以及 Claude Cowork 会话，都要从你正常的套餐限制里扣。

我用的是 Pro 套餐（每月 20 美元）。让 Duet 为这个 Web 服务写规格和源代码，用掉了约 100 美元额度，大约是每周免费额度的五分之一。它产出的量如下（2026 年 12 月 14 日从仓库统计；行数不计空行）：

![](images/img-02-b82615.png)

不过，一天开发花掉约 100 美元，还是觉得贵。

### 它和常开的 AI 机器有什么不同

我已经在家里用一台装有 Ubuntu Desktop 的 ASUS VC65 迷你主机搭好了一台专用的常开 Claude Code 机器。上面跑着 Claude Code 的远程控制（Remote Control），所以即使我不在，也能让它干活。我在「[把一台闲置迷你主机变成常开的 Claude Code 机器](https://medium.com/@miu.aco.software/turning-a-spare-mini-pc-into-an-always-on-claude-code-machine-remote-control-tmux-cron-3fb71110e126)」里写过这套配置（也发在 [dev.to](https://dev.to/miura_acoustic_s1pro/turning-a-spare-mini-pc-into-an-always-on-claude-code-machine-remote-control-tmux-cron-2980)）。

两者都用过之后，我发现 Duet 与其说是那台机器的替代品，不如说是架在它之上的东西。以下是两者的对比。

![](images/img-03-b05651.png)

#### 成本

两者的 Claude 使用成本相同：Pro 套餐每月 20 美元。差别在于常开机器的电费和硬件。

- **电费：** 每月约 3–7 美元（估算；430–1,000 日元，按 1 美元兑 150 日元计）。VC65 系列是 35 W 级别的 CPU 和 90 W 电源（配置因型号而异）。每天开 24 小时，一个月就是 720 小时。按每千瓦时约 0.27 美元（40 日元）计（TEPCO 的 Meter-Rate Lighting B 第二档 36.45 日元，加上约 4 日元可再生能源附加费，不含燃料成本调整），平均 15 W 一个月约 3 美元（430 日元），恒定 35 W 则约 7 美元（1,000 日元）。
- **硬件：** 二手约 65–165 美元（10,000–25,000 日元）。过去 180 天 Yahoo! Auctions 上的平均成交价约为 87 美元（13,000 日元；13 笔成交），有一台加了内存和 SSD 的卖了约 253 美元（38,000 日元）（截至 2026 年 12 月 14 日）。

要留意的是免费额度结束之后会怎样。目前没有任何公告说 Duet 会变成付费附加项；它仍然包含在 Pro 里，但它的用量会从你的 Pro 份额里扣。这意味着 Duet 和 VC65 上的 Claude Code 将共用同一份份额。

这仍然让人觉得贵，所以额度结束后，我宁愿在常开机器上按任务匹配合适的模型来省钱。

#### 我怎么分工

实际工作中也确实是这样分工的：Duet 做设计，常开机器做测试。Duet 在云端处理设计、骨架和测试。当我让它把工作交给 VC65 做测试时，Duet 在 VC65 上建了一个 Claude Code 会话。它发现那里没装 Docker 时，先问了我才装。

卡住的地方也正在这条边界上。我重启 VC65 之后，Remote Control 停了，Duet 就连不上它。有一个时刻它显示为已连接，但那是过期的状态。最后我在 VC65 前的终端里重启了它，并让 Duet 把它设成 systemd 服务，这样重启后会自动启动。

对于在 Docker 里启动应用、再在我自己的浏览器里检查这类事情，常开机器更合适。Duet 的云电脑可以跑 Docker 容器，但没法从我家的浏览器打开应用，而且工作环境在一段时间不活动后会被清掉（我让 Duet 自己测试过这一点）。

所以在免费额度有效期间，我会用 Duet 来省下 Pro 份额，同时继续用常开机器做测试。

### 模型：在 Pro 上不能选

我在 Duet 的聊天里找不到切换模型的地方。原来能不能切换是由套餐决定的（截至 2026 年 12 月 13 日，据官方帮助文章「[开始使用 Claude Duet](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet)」）：

- **Pro、Team Standard：** 固定为 Claude Opus 5.5。Duet 根据任务决定推理投入强度。
- **Max、Ultra、多数 Team Premium：** 可以切换到 Claude Fable 5.2，并在设置里选择投入强度。选择 Fable 5.2 或更高的投入强度会更快耗尽你的限制。

不过，Duet 发起的 Claude Code 会话可以用 /model 或 --model 选择模型，就像普通的 Claude Code 一样（据 [Claude Code 文档](https://code.claude.com/docs/en/model-config)）。

我在 Pro 上，所以模型固定为 Opus 5.5。不能选，有时会觉得浪费。话虽如此，回答还算聪明，这方面我没什么可抱怨的。

### 速度：感觉比我的 VC65 慢一点

这部分只是我的印象。我没有计时对比。写源代码在 Duet 上感觉花了约 30 分钟，而在我的 VC65 上大约 20 分钟。

Duet 的记录显示，这个 Web 服务的骨架（31 个测试）花了约 35 分钟，数据连接器（64 个测试）约 36 分钟。对简短问题的回复花了约 10–20 秒。

我无法确定它为什么感觉更慢，但有两个可能的原因：

- **它在哪里运行，以及它的步骤：** 按官方帮助的说法，Duet 运行在云端的自己那台电脑上。我问 Duet 时，它提出可能是因为多了些步骤：长任务会被交给一个单独的线程，那个线程开始时要先重读自己的指令和记忆，回复前还要检查任务状态。（这一点没有官方确认。）
- **模型与投入强度：** 在 VC65 上，Claude Code 通常用低投入强度的 Opus 5.5 做规划，用中等投入强度的 Sonnet 做实现。Claude Code 文档说，对直接了当的任务，更低的投入强度更快。但我看不到 Duet 选的是哪一档，所以不能说这就是原因。

Duet 在你关掉应用后仍继续工作，这点很好。即便如此，等待还是显得长。

### 供参考：我用 Duet 一天里做了什么

我的第一条消息是「我想开发一个应用。用 Duet 能做到吗？」以下是这一天从那之后的经过。

![](images/img-04-8c4896.png)

#### 一次决定一件事，并给出选项

当我写「我想先敲定规格。我们一步一步来」时，Claude 真的一次只问一个问题。每次它给出 2 到 4 个选项，附上各自的优点和顾虑，再加上一个推荐。我只要回一个数字或者说「可以」就能往下走。

拿不准的时候，我可以绕个路。做数据库设计时，我说想和其他布局比较一下，它列出了三种：长表、宽表、按数据源分表。然后我提出自己的想法「原始数据保留长表、展示数据用宽表，两者分开」，它就围绕这个重做了设计。

#### 一起给它起名

我还让它为这个服务建议名字。对每个候选名，它都会搜索有没有同名的现有服务，被占用的我就放弃。最后我用的是我自己提的一个名字。它还加了一条提醒：商业化之前要查商标。

#### 陌生的技术，用我的说法解释

Python 和 PostgreSQL 的行级安全（row-level security，RLS）不在我平常的舒适区里。我请它简短解释 RLS 时，得到的回答是：「就像你在 PHP 里为了护住数据每次都要写的 WHERE org\_id = ?，只不过这次由数据库来强制执行。」这句话一下就通了。能够继续深挖——比如问「我不能用连接池吗？」「PostgreSQL 之外支持到什么程度？」——是只有对话才能给你的东西。

因为我只需要从选项里挑，从来没有卡在决定上，也省了我大量打字。

#### 一路做到把它建起来

设计定下来之后，一句「我想开始构建」就启动了骨架。在本地运行只要两条命令，它在我家的 Ubuntu 机器上也跑起来了。之后，它做了应用商店与 GA4 的连接器，以及一个用来输入凭证的设置界面。

### 总结：免费额度期间用 Duet，之后用常开机器

再重复一下我的结论：Claude Duet 在免费额度有效期内值得用。在不碰 Pro 份额的情况下，我从一场对话一口气做到了规格和源代码。

另一方面，它感觉比我的常开机器慢，而且在 Pro 套餐上不能选模型和投入强度。额度结束后，Duet 和 Claude Code 共用同一份 Pro 份额，所以那之后我打算主要依靠我的常开机器。

不过，在免费额度期间能把它和我的 Pro 份额分开用，确实帮了大忙。我的 Pro 份额最近消耗得很快，有一个单独的地方干活差别很大。

### Memotori

转写和摘要完全在你的设备上运行。在 2.0 里我重做了它，让备忘、录音、转写文本和摘要一起住在「笔记」里。

- Windows（Microsoft Store）：<https://apps.microsoft.com/detail/9N7KPTFRFX2M?cid=medium-duet-en>
- Mac（App Store）：<https://apps.apple.com/app/memotori/id6814051112?pt=359959&ct=medium-duet-en&mt=8>
- 问题、缺陷报告和需求请到 Discord：<https://discord.gg/rrH2DnJJjr>

往期开发日志：

- #7 我试着让 WebView2 的背景在 WinUI 3 里透明，结果需要一个自定义宿主：<https://medium.com/@miu.aco.software/i-tried-to-make-webview2s-background-transparent-in-winui-3-it-took-a-custom-host-761a8389e609>
