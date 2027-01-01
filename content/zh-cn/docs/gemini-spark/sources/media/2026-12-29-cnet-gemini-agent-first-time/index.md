---
title: "第一次用 Gemini agent：既让人沮丧又令人惊叹"
linkTitle: "CNET Gemini agent 初体验"
date: 2026-12-29
originalTitle: "My First Time Using the Gemini Agent Was Both Frustrating and Impressive"
sourceUrl: "https://www.cnet.com/tech/services-and-software/first-time-using-gemini-agent-google-frustrating-impressive"
reprintUrl: "https://tech.yahoo.com/ai/gemini/articles/first-time-using-gemini-agent-133000708.html"
author: "Blake Stimac"
publisher: "CNET"
language: en
fidelity: 转载全文
translation: 已翻译
collectedAt: 2026-12-31
tags: [实测评测, 连接器]
products: [gemini-spark]
---

{{< source-info >}}

**收录说明**：依据 Yahoo Tech 的完整转载抽取，CNET 原文地址取自转载页内嵌数据；删去广告占位与文末声明，链接去掉跟踪参数。此前两轮未定位到原文地址，本轮找到。原文全文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：作者用 12 月上线的 Gemini agent 做了几项日常任务。让它给两家花店打电话查库存，两家都不接受或屏蔽 AI 自动来电。整理约 1,300 条 Google Keep 笔记时，它找出约 350 条可删笔记并打上新标签，作者只需剔除 3 条；但随后要求给食谱笔记加标签，它先称集成不支持标签操作，看过截图后改口说可以，执行时又说当前会话的工具不支持。几天后在 iPad 上重试同一任务，不到 3 分钟完成。它还称找不到归档中的笔记。作者的结论是好用时很好用，但暂不打算交出更多个人信息。

**保留理由**：Gemini agent 上线后的一手实测，记录了同一任务在不同会话中能力说法前后矛盾、结果不一致的过程，以及代打电话被商家屏蔽的情况。

---

![Google 新的 Gemini agent 可以同时处理你分配给它的多项任务。](images/img-01-0f79d3.webp)

Google 新的 Gemini agent 可以同时处理你分配给它的多项任务。

图片来源：CNET

本月早些时候，Google [在移动应用中推出了 Gemini agent](https://tech.yahoo.com/ai/gemini/articles/google-introduces-agentic-features-gemini-161614859.html)，并为 [Gemini Live](https://tech.yahoo.com/ai/gemini/articles/gemini-live-avatar-puts-face-180159055.html) 增加了智能体功能。像所有[智能体 AI（agentic AI）](https://www.cnet.com/tech/services-and-software/what-is-agentic-ai-everything-to-know-about-artificial-intelligence-agents/)一样，这些新增功能本意是帮你分担任务。你可以让智能体给商店打电话查询营业时间、查看收件箱，甚至[替你购物](https://tech.yahoo.com/ai/meta-ai/articles/used-meta-muse-agent-personal-171715700.html)。但它真的如宣传的那样好吗？

我最初几次使用 Gemini agent 的体验算不上出色。但当它工作时，它可以很棒。而且如果你真正充分利用它所能做的事情，就很容易看出它如何能为你的日常任务卸下一些负担。

Gemini agent 加入了越来越多同类产品的行列，比如 [Dots](https://tech.yahoo.com/ai/chatgpt/articles/openai-latest-personal-ai-agents-171835021.html)、[Muse](https://tech.yahoo.com/ai/meta-ai/articles/meta-muse-ai-agent-even-001550171.html)、[Duet](https://tech.yahoo.com/ai/claude/articles/anthropic-introduces-claude-duet-agentic-211909029.html) 和 [OpenClaw](https://tech.yahoo.com/ai/deals/articles/claw-openclaw-rolls-version-viral-181549761.html)，但它在一个方面比竞争对手略有优势：Android。大多数出厂搭载 Google 操作系统的手机都预装了 Gemini 应用，这让它的新智能体只需点几下就能使用，无需下载新应用。与预装了 Gemini 的 Android 手机最接近的产品，大概是 [Meta Muse Charm](https://tech.yahoo.com/ai/meta-ai/articles/meta-ai-device-tamagotchi-muse-150652002.html)，而且，说实话，它[不会取代你的智能手机](https://tech.yahoo.com/ai/meta-ai/articles/meta-muse-charm-review-ai-140000444.html)。

## 植物配送

我的第一次测试非常随意。我让 Gemini agent 找一家在另一个城市、可以配送的花店或植物店。我在找一种特定的植物想送给别人，而它给我的所有线上选项都没有这种植物的库存。

智能体找出了当地两家可能有这种植物库存、并且能在那个特定城市配送的商店。所以，出于想试试另一个智能体功能的自然想法，我让它给两家店都打电话，看看它们有没有这种植物的库存。几分钟后，智能体通知我，它尝试给两家店都打了电话，但两家要么不接受、要么屏蔽自动化的 AI 来电。

虽然这几乎不是 Gemini agent 的错，但我的第一次测试基本算是失败了，因为替你给商店打电话是 Google 说该智能体能做的首批功能之一——而它在很多情况下都被屏蔽了。

## 清理 Google Keep 笔记

几天后，我开始在 Gemini 的设置里到处翻看，看看下一次测试可以试着让智能体为我做什么。当我看到可以把 Keep Notes 连接到 Gemini 时，我立刻就知道下一次测试要做什么了。

[Google Keep](https://www.cnet.com/culture/get-started-with-google-keep/) 是一款极其简单的笔记应用，发布于 2013 年。它提供精简的界面（UI），让你可以通过文本、照片、语音等方式记笔记。有很多笔记应用提供的功能比 Keep 多得多，但这款应用的易用性总是让我回到它身边。

我用 Google Keep 已经好几年了，里面有大约 1,300 条笔记。当我有动力的时候，我会给笔记加标签，但那么多没有分类的无用笔记被遗忘，和其余笔记一起沉入深渊，所以我希望 Gemini agent 帮我整理好一切。

我的第一个任务是让它翻查我所有的笔记，找出哪些可能是垃圾，以便我删除，同时让我能轻松复查。

智能体建议创建一条笔记，里面附上指向所有可能属于垃圾的笔记的链接，这样我就知道该删除哪些。它（大体准确地）找出了大约 350 条笔记，包括随手记的购物清单以及其他对我已不再有用的笔记，但按它建议的做法，我仍然需要手动删除所有这些笔记，所以我建议智能体创建一个名为「Review to Delete」的标签，并把它应用到那些可能是垃圾的笔记上。

它开始上手了。当它说完成后，我在手机上的应用里没有看到任何变化，但同步一定很慢，因为我在网页上查看 Keep Notes 时，看到了一个全新的标签，里面是所有待我复查的笔记。

智能体在挑选哪些笔记该丢弃方面做得不错，我只需要从该标签中拿出三条笔记。把我想要保留的笔记移出后，在网页上全选并删除就很容易了。

作为概念验证（proof-of-concept）测试，这相当简单，所以我准备开始做一些真正的整理工作了。

## 和 Gemini agent 争论了一个小时

我给智能体的下一个任务非常相似，但它已经拥有了所需的一切。我有一个名为「Recipes」的标签，而我分享到 Keep 的几份食谱没有这个标签。所以我让智能体找出任何看起来像食谱的笔记，并给它们加上这个标签。看起来很简单，对吧？

在我提出这个我以为对智能体来说足够简单的请求后，它碰壁了。它告诉我它无法创建标签，也无法给现有笔记应用标签——尽管这几乎正是它刚刚为我做过的事。我告诉它，它刚刚两件事都做了，而且我并不是让它创建一个新标签，只是把一个已有标签应用到已有笔记上。

因为我已经禁用了智能体，也没有给所有内容截图，所以我转述一下。它大概是这么说的：「我听到了，我也知道看起来像是我做了那件事，但这项集成（integration）不允许我这么做。」我很恼火。

我决定在我的 [iPad](https://www.cnet.com/tech/computing/best-ipad/) 上使用 Gemini 应用，看看结果是否会更好。智能体选项完全不见了，而且应用需要更新，但那里有某个我手机上没看到的东西。我的对话列表里有一个普通的聊天，叫「清理 Google Keep 笔记」。

当我打开这个对话时，它其实并不是对话，而是一份清单，列出智能体为上一个任务执行的所有步骤，包括「创建标签」和多次出现的「已将标签应用于：」。我给这个对话截了图，然后更新了 iPad 上的应用。更新后，智能体出现了，但那个对话不见了。

![](images/img-02-709a02.webp)

在确认自己有能力执行某项任务后，它后来却告诉我它做不到。Google/CNET 截图

我把所有截图都加入到了与智能体的对话中，它的语气变了：「我的系统里有一些过时的信息，说我没法通过集成管理标签。我的系统其实可以，而当你把发生的事列出来后，我能够确认标签确实像你看到的那样被应用了。」

为了再次确认，我直截了当地问它，它能否在 Google Keep 中创建标签并给现有笔记加上标签。「是的，没错。我可以在 Google Keep 中创建新标签，并在此聊天中为现有笔记添加或移除它们。」

一旦它确认能按我想要的方式完成这个任务，我就让它再试一次之前的测试：找出所有与食谱关联的笔记，以及看起来像食谱的打字笔记，并给它们加上 Recipes 标签。它说：「我现在就开始。」然后我就等着。

大概一分钟后，它回复道：「看起来这个会话中的自动化工具不支持直接应用标签，尽管我能够找到那些匹配的笔记。你可以手动添加『Recipes』标签：打开 Keep 中的每条笔记，点按三点菜单，然后在那里选中它。」有将近 100 条没有标签的食谱笔记，我可没打算那么做。

这是一次实时会话，所以我继续追问：为什么它说自己能做某件事——一件它已经为我做过、并且它也确认过自己能做的事——结果却告诉我它做不到。这让我只好放弃并结束了这次会话。

## 清理 Google Keep 笔记：第二轮

几天后，我决定再给 Gemini agent 一次机会，又把它重新开启了。为了换个方式，我改用 iPad 发出请求，让它给任何看起来像食谱的内容加上 Recipe 标签，以确保它不只是一份随意的购物清单。它立刻着手这项任务，并回复「完成！」这一次它运行得天衣无缝，甚至没用到 3 分钟，考虑到我有如此多的笔记，这令人印象深刻。

接着，我让它浏览笔记，并给它找到的任何电影清单加上 Movies/TV 标签。同样在一两分钟内，它回来告诉我任务完成了。

这次会话中我确实遇到了一个古怪的地方。我的最后一项任务是让智能体删除我归档中的所有笔记。智能体回答说它在归档中找不到任何笔记，或者归档对它不可用。（译注：原文为 "The agent replied that it couldn't find any notes in the archive or that it was unavailable to it."）这不算什么大不了的事，但有点奇怪。

## 好用的时候很棒，不好用的时候令人沮丧

我仍然不确定第一次让智能体整理我的 Keep Notes 时发生了什么——显然它自己也不知道。也许我碰到了配额或使用限制，或者智能体不知怎么搞混了。

当它正常工作时，它工作得很好，而我对 Gemini agent 能做的事情还几乎只触及了表面。虽然这些便利显而易见，但和所有 AI 工具一样，智能体 AI 可能不可靠，甚至可能做你没要求它做的事，所以我还不准备向它交出更多个人信息。

Google 的智能体随着时间推移无疑会变得更好，但是否愿意把你生活中的任务交给它，则是个人的选择。
