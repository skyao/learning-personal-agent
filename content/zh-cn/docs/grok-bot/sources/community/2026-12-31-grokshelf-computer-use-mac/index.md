---
title: "Grok Bot 在 Mac 上的 computer use：它能做什么、如何保持控制"
linkTitle: "GrokShelf：Mac 本地控制"
date: 2026-12-31
originalTitle: "Grok Bot computer use on Mac: what it does and how to stay in control"
sourceUrl: "https://grokshelf.com/news/grok-bot-computer-use-mac"
author: "Adam Shaw"
publisher: "GrokShelf"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-31
tags: [功能更新, 设备, 安全, 运行环境]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：直接下载全文；图片已本地化。官方 changelog 与文档在 12 月 31 日核查时均未载此功能。已翻译。

**内容摘要**：作者打开自有 Mac 上的 1.17.0 应用核实：Bot 新增「Control this computer」，可看屏幕、移鼠标、打字，与既有云电脑、本地命令执行（Execution on this computer）是三种不同方式。功能由账号开关渐进放量，仅有 1.17.0 不保证开通，需 macOS 屏幕录制等权限。授权分四档：每次点击或按键都问、单轮、2 小时 idle、免询问，Stop 立即收回。作者明示尚未做完整实测、不是评测；Windows 有开关但未见开通。

**保留理由**：本地 computer use 是运行环境与权限模型的实质变化，目前只有此一手应用内核查记录。

---

## Grok Bot 在 Mac 上的 computer use：它能做什么、如何保持控制

Grok Bot 1.17.0 能看到你 Mac 的屏幕，替你移动鼠标和打字。权限如何运作、如何检查自己有没有开通，以及应该让它远离哪些东西。

**简言之：** Grok Bot 现在可以使用你的 Mac 本身，而不只是它自己的云电脑 · 它能看到你的屏幕、移动鼠标和打字 · 该功能位于 Mac 应用 1.17.0 版本中，似乎正在逐步放量 · 你可以选择让它每次询问、获得两小时授权，或完全不询问 · Stop 会把控制权交还给你 · xAI 尚未把它写进 changelog 或文档

在此之前，Grok Bot 一直在别处点击。它在云端的一台电脑上工作，而你自己的 Mac 基本不在其可及范围内。1.17.0 版本改变了这一点。在你的许可下，Bot 现在可以打开你 Mac 上的应用，并以你的方式使用它们。

X 账号 Tesla Hype [在 12 月 31 日发帖提到此事](https://x.com/TeslaHype/status/2138655528003702891)，称 1.17.0「正在推出」（译注：原文为 "rolling out now"）。xAI 尚未发布我们能找到的书面公告。因此我们打开了自己 Mac 上的 1.17.0 应用，阅读它告诉用户的内容。下面的权限细节来自那里。我们还没有对该功能做正式测试，所以这不是一篇评测。

## Grok Bot 现在能在你的 Mac 上做什么？

应用自己的描述很短：「Grok Bot 在工作时会看到你的屏幕并移动你的鼠标和键盘。按 Stop 即可收回控制权。」

Tesla Hype 帖子里的视频展示了这个想法。有人输入「Make a flyer for Saturday's cookie sale in Pages」（译注：意为「为周六的饼干义卖在 Pages 里做一张传单」）。一个带有 Grok Bot 脸的第二个指针出现了，加上标题、放入一张照片、把背景改成绿色，并输入日期和地点。然后 Bot 在聊天中回复传单已准备好。这是一段精心剪辑的片段，所以现实生活会更慢、更乱。

这一功能之所以有用，是因为有些东西只存在于你的 Mac 上：没有网页版的桌面应用、从未上传到云端的文件，或者你已经登录的程序。

## 这和以前有什么不同？

Grok Bot 以前已经能在 Mac 上做几件事，这让情况容易混淆。它有三种彼此独立的工作方式。

![Grok Bot 的三种工作方式。它自己的云电脑：浏览、运行应用并生成文件（不会触碰你的 Mac）。在你 Mac 上执行命令：运行命令并处理文件（看不到你的屏幕）。控制你的 Mac：看到屏幕、点击并打字（1.17.0 新增）。](images/img-01-28efa3.svg)

第三种就是新增的部分。

**它自己的电脑。** 默认情况下，Bot 在云端的一台电脑上工作。那台电脑在你合上笔记本电脑时仍会继续运行，对于长时间任务来说仍是更好的选择。

**在你 Mac 上执行命令。** 名为 Execution on this computer 的设置允许 Bot 在你的机器上运行命令并处理文件。[xAI 的文档](https://docs.grok.com/grok-bot/approvals-security-and-privacy) 说默认情况下它每次都会询问你。这种方式下它看不到也点不了任何东西。

**控制你的 Mac。** 这是新增的。Bot 查看屏幕，并使用指针和键盘。

还有两个相邻功能也值得了解。11 月，Grok Bot 学会了与 [Messages、Mail、Notes 及其他 Apple 应用](https://grokshelf.com/news/grok-bot-mac-apple-messages-mail-notes) 协作，每个应用都有自己的开关。而 [1.11.1 版本加入了 Point and Chat](https://grokshelf.com/news/grok-bot-1-11-1-update)，你可以指向屏幕上的某个东西并向它提问。在那个功能里，负责指的是你。

## 如何检查自己有没有开通？

**1. 更新应用。** 你需要 Mac 上的 Grok Bot 1.17.0。如果你的版本更旧，使用应用里的更新按钮，或从 [xAI 的下载页面](https://grok.com/bot/download) 获取。我们的 [Grok Bot 下载指南](https://grokshelf.com/guides/grok-bot-download) 里有直接链接。

**2. 查看 Settings。** 打开 Settings，在 Permissions 下和 Computer 下查找关于控制这台电脑的条目。应用的文字指向「Settings > Permissions > Control this computer」。

**3. 读它写了什么。** 如果它写着「Not available on this computer」，说明该功能还没推送到你这里。仅仅拥有 1.17.0 并不够：应用内含有一个该功能的开与关的开关，除非 xAI 为你的账号打开，否则它是关闭的。

**4. 在 macOS 中允许它。** 你的 Mac 有它自己的决定权。应用会请求屏幕录制（Screen Recording），以便看到屏幕，还会请求第二项权限，以便在你的应用中点击和打字。它还警告「an admin of this Mac will need to approve」。在工作用 Mac 上，那可能是你的 IT 团队。

## 你给它多大控制权？

由你决定，而且各选项之间差别很大。这些是我们在应用里找到的选项。

![你可以交出的控制权范围。每次询问：每次点击或按键前都会询问（最慢、最安全）。单轮：可以在该次回复中控制 Mac（适合首次尝试）。2 小时：空闲 2 小时后失效，Stop 可立即结束（适合一个项目）。不询问：在你于 Settings 中关闭之前不会提示（需要最高信任）。](images/img-02-051a86.svg)

从最谨慎到最不谨慎排列。简称是我们的，行为来自应用。

在最谨慎的一端，「Grok Bot asks before each click or keystroke on this computer」。这很安全，但对超过几步的任务会很累人。

在中间，你可以让它工作两小时。应用称之为「2 hours idle」，我们将其理解为无使用两小时后权限失效。它还补充说「Stop ends access right away」。

在另一端，它可以「without asking」地使用你的电脑。你可以随时在 Settings 中关闭它。

我们的建议：先从无害的事情开始，用单次批准，比如整理文件夹或填写文档。看过它工作后，再改用两小时选项。对于存放着你无法承受丢失的东西的任何 Mac，我们都会关掉「without asking」。

**Enjoying this?** 每周一次在收件箱里获取类似的 Grok 新闻。免费，随时可退订。

## 让 Grok Bot 使用你的 Mac 安全吗？

这比让它使用云电脑是更大的一步。云电脑一开始是空的。你的 Mac 则装满了你的生活：打开着的邮箱、保存的密码、照片，也许还有一个银行标签页。当 Bot 能看到屏幕时，它就能看到屏幕上的任何东西。

几个习惯会有很大帮助：

**关闭它不需要的东西。** 开始前，关掉你的银行、密码管理器和任何私人聊天。

**待在旁边。** 从头到尾看它完成头几项工作，一旦看起来不对就按 Stop。应用还说你可以在聊天中叫它停下。

**小心网页和邮件。** 页面上的文字可能被写成用来诱骗 AI 做你没要求的事。xAI 的文档说这类文字不算你的请求，但没有过滤器能拦住一切。

**钱和发送留给自己操作。** 让 Bot 准备好订单或消息，最后由你亲自按下按钮。

**使用单独的用户账号。** 如果想严格些，创建一个没有任何私人内容的第二个 macOS 用户，并在那里运行 Grok Bot。

我们的 [安全使用 Grok Bot 指南](https://grokshelf.com/guides/using-grok-bots-safely) 进一步介绍了批准与限制。

## 为什么花了这么久

人们从 10 月起就一直在要求这个功能。11 月初，[Cursor 论坛](https://forum.cursor.com/t/grok-bot-macos-local-computer-use-screen-click-in-my-own-chrome-worked-late-oct-now-disabled-local-computer-use-gate-ison-false-while-shell-always-allow-still-works/177041) 上的一位用户以为该功能被从自己手里拿掉了。一名工作人员回答说，让 Bot 查看并点击你 Mac 上的应用「isn't available in Grok Bot right now」。

同月晚些时候，[TestingCatalog](https://www.testingcatalog.com/grok-bot-to-get-local-computer-use-and-dictation-in-any-app/) 发现了一个名为 Grok Bot Computer Use 的新 Settings 区块，标记为不可用。它还发现了一个可在任何应用中听写的工具。我们尚未确认听写是否已经上线。

## 人们在问的问题

**Grok Bot 能使用我的电脑吗？** 在 Mac 上可以，前提是你有 1.17.0 版本、该功能已推送到你的账号并且你允许它。否则它使用自己的云电脑。

**它能在 Windows 上运行吗？** 我们还没有发现它已经可以的迹象。应用有一个单独的 Windows 开关，除非 xAI 打开，否则它是关闭的。那表明它在计划中，但并不是承诺。

**我的 Mac 必须开机吗？** 是的。Bot 正在使用你实际的屏幕，所以 Mac 必须处于唤醒状态并打开 Grok Bot。对于整夜运行的任务，让它使用云电脑。

**它工作时我能使用 Mac 吗？** 我们还没有测试过这一点。应用说 Bot 会移动你的鼠标和键盘，所以预计你们会互相妨碍。

**我如何停止它？** 按 Stop，或在聊天中叫它停下。要彻底移除访问权限，请在 Grok Bot 的 Settings 中关闭它，并在你的 Mac 的 System Settings 中，在 Privacy and Security 下关闭它的 Screen Recording。

**我需要哪个套餐？** 据我们所知，任何包含 Grok Bot 的套餐都可以。我们没有发现单独的价格。30 美元的 Premium 是通常的起点，而 [Grok Bot 正在缓慢进入 8 美元的 Plus 套餐](https://grokshelf.com/news/grok-bot-plus-plan)。

**为什么它不在 changelog 里？** 我们不知道。[xAI 的 changelog](https://grok.com/product/bot/changelog) 停在 12 月 20 日的 1.14.0 版本。之后的版本到目前为止都是没有说明就发布了。

当 xAI 发布帮助页面或发布说明时，我们会更新这篇文章。每个版本都在我们的 [Grok 时间线](https://grokshelf.com/grok-timeline) 上。对这一切都不熟悉？从 [什么是 Grok Bot](https://grokshelf.com/guides/what-is-a-grok-bot) 开始，或者浏览人们正在分享的 [Grok Bots](https://grokshelf.com/bots)。

## 来源

- [Tesla Hype 在 X 上：Grok Bot 1.17.0 能使用你的电脑（2026 年 12 月 31 日）↗](https://x.com/TeslaHype/status/2138655528003702891)
- [Grok Bot 下载页面：1.17.0 版本，2026 年 12 月 31 日核查 ↗](https://grok.com/bot/download)
- [xAI 文档：批准、安全与隐私，2026 年 12 月 31 日核查 ↗](https://docs.grok.com/grok-bot/approvals-security-and-privacy)
- [xAI 文档：Settings，2026 年 12 月 31 日核查 ↗](https://docs.grok.com/grok-bot/settings-and-notifications)
- [xAI 文档：Grok Bot FAQ，2026 年 12 月 31 日核查 ↗](https://docs.grok.com/grok-bot/faq)
- [Grok Bot changelog，2026 年 12 月 31 日核查 ↗](https://grok.com/product/bot/changelog)
- [TestingCatalog：本地 Computer Use 开发中（2026 年 11 月 23 日）↗](https://www.testingcatalog.com/grok-bot-to-get-local-computer-use-and-dictation-in-any-app/)
- [Cursor 社区论坛：关于本地 computer use 的员工回复（2026 年 11 月 2 日）↗](https://forum.cursor.com/t/grok-bot-macos-local-computer-use-screen-click-in-my-own-chrome-worked-late-oct-now-disabled-local-computer-use-gate-ison-false-while-shell-always-allow-still-works/177041)
