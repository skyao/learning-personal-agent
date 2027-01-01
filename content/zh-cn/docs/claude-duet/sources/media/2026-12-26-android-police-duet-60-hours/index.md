---
title: "用错 Claude Duet 60 小时：不要这样用"
linkTitle: "用错 Duet 的 60 小时"
date: 2026-12-26
originalTitle: "I used Claude Duet wrongly for 60 hours; here's what not to do"
sourceUrl: "https://www.androidpolice.com/claude-duet-wrong-use-60-hours-what-not-to-do/"
author: "Jamaluddeen Adamu"
publisher: "Android Police"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-31
tags: [实测评测, 持续执行, 连接器]
products: [claude-duet]
---

{{< source-info >}}

**收录说明**：窗口外补收（2026-12-26 发布，2026-12-31 补收）。直接下载全文，作者经页面署名核实为 Jamaluddeen Adamu。去掉了作者卡与简介、登录/关注/分享元素、Google 新闻推广、两处 Related 卡片及文末标签与推荐；8 张图片已本地化。已翻译。

**内容摘要**：作者自 Duet 全面可用起五天约 60 小时里把它当作第二个 Claude app 使用，提问、追问与通话全部塞进主频道。其语音通话约 3 小时后中断，Duet 还频频回查 15 至 30 分钟前说过的内容，作者推测与一切堆在单个频道有关。改法是连接 Calendar、Gmail 及 Asana、Slack 等工作工具，交给它持续性工作：每几小时检查并提醒、搜集感兴趣主题的新闻、把没看的存入 Notion。结论是 Duet 是主动助手而非常规聊天工具；文中还提到普通 Claude app 正在推出自有云浏览器。

**保留理由**：60 小时一手误用记录给出了单频道堆积的具体失效表现（通话中断、回查近事）与转用持续任务后的对照，是使用方式层面的实测证据。

---

## 我把 Claude Duet 用错了 60 小时；以下是不要做的事

![一只手持着一部 Android 手机，屏幕显示某学习规划频道里的 Claude Duet 聊天，后面是一台笔记本电脑](images/img-01-b41144.avif)

当你用某个 app 用了很久，开发者又发布了另一个，你往往会用以前用旧的那个的方式去用新的那个。

这就是 Anthropic 发布 [Claude Duet](https://www.androidpolice.com/claude-duet-is-replacing-google-gemini-on-my-android/) 时发生在我身上的事。

从我第一次对所有人可用的那天起，在五天里约 60 小时里，我把它当作第二个 Claude app 来用。而且我得到的结果很差，直到我意识到它是一个完全不同的工具。

## Claude 的调研曾在一场演示上给了我错误答案

### 它凭一份读不了的 PDF 给出了回答

![一个白色机器人，眼睛是红色螺旋，周围漂浮着提示框](images/img-02-3c31d8.avif)

图片来源：Lucas Gouveia / Android Police，tete\_escape / Shutterstock

要解释 Duet 为什么吸引我，我得回到它存在之前。

我曾经在一家天然气厂实习，需要为一场演示调研这个厂。我问 Claude 这个厂归谁所有。它自信地回答了，但它的答案和我在厂里员工那里了解到的不一致。

所以我向 Claude 要它的来源。我核对之后，发现那些来源里含有正确答案。

当我质问 Claude 时，它承认它只读了网页，读不了包含相关信息的附件 PDF。

我不介意 Claude 访问不了 PDF。问题在于，它在没有事实的情况下也照答不误。

我不想让这个问题重演，所以创建了一个技能，让 Claude 每次都报告它的调研局限。这就像是使用[自定义提示来抓住 AI 幻觉](https://www.androidpolice.com/ai-hallucinations-ruining-workflow-until-using-these-custom-prompts/)。

随后，Claude 几乎每次都开始报告盲区。我需要更好的解决办法。

## 我开始使用 Claude in Chrome

### 它修好了我的调研，但我的 PC 必须保持唤醒

Claude 自己调研时会用网页抓取（web fetch）。据我理解，是另一个智能体去读页面并发回摘要，所以 Claude 从未看到完整页面。

有了 Claude in Chrome，Claude 能看到整个页面并打开 PDF。

但即便是这个设置也有问题。我大多数事情都在手机上做，而 Claude in Chrome 不能直接在移动端运行。

它只在我的 PC 唤醒并连接时才能工作，就像[从手机远程控制笔记本](https://www.androidpolice.com/swapped-claude-code-desktop-app-for-mobile-not-going-back/)那样。所以我仍然需要更好的解决方案。

## Duet 的云浏览器看起来像是我一直在等的修复

### 于是我用它就像我用手机上的 Claude 一样

![Claude Duet 主线程里一条很长的口述消息](images/img-03-fcdd5f.avif)

![Claude Duet 主线程里一段关于复习一门工程课程的语音对话。](images/img-04-0e6a27.avif)

当 Claude Duet 出现时，我几乎确定它就是我需要的修复。

它运行在自己的云电脑上，有自己的浏览器，所以它能从我的手机上读取整个页面，而不必让我的 PC 参与。

对我的调研问题来说，它看起来像改变游戏规则的东西。我终于可以从手机上把一项很长的调研任务交给 Claude，而它会完整地读完每个页面。

但我用它就像用普通的 Claude app：我提问、发追问，在打字变慢时发起通话。从早到晚所有东西都进了主频道。

## 一场没有尽头的对话让 Duet 每天都更难用

### 我的通话不断结束，它还不断回查我刚说过的话

![一个在 Android 锁屏上运行的 Claude Duet 语音通话](images/img-05-9d4925.avif)

![Claude Duet 回复说它还在翻之前的笔记](images/img-06-f4744a.avif)

麻烦的第一个迹象是我的通话总在大约三小时后就结束。

Anthropic 的 Claude Duet 帮助页没有提到限制，而我的调研显示只要你有 token，就可以使用语音模式。所以肯定有什么不对劲。

但问题不断累积：Duet 开始忘事。它不断说「让我查一下」，然后在聊天里搜索我 15 到 30 分钟前说过的话。打字消息里也会这样，不只是语音聊天。

我无法确定它为什么总在忘事，但我的猜测是所有东西都堆在了一个频道里。

随着对话变长，事情越来越令人沮丧。我花在提醒 Duet 上的时间越来越多，用来完成工作的时间越来越少。

## 我现在以它被设计的方式使用 Duet

### 我交给它任务，而不是对话

![Claude Duet 已连接的插件，包括 Gmail、Slack、Asana 和 Notion](images/img-07-046363.avif)

![Claude Duet 的早间简报，列出当天三项任务](images/img-08-e0b7e8.avif)

Duet 不是 Claude 的复制品。它是一个主动型助手。当你给它持续的任务并让它自己去做时，它表现最好。所以我改变了用法。

首先，我[连接了我的 Calendar、Gmail 以及 Asana 和 Slack 等工作工具](https://www.androidpolice.com/connected-claude-with-these-apps-my-android-phone-became-smarter-overnight/)。它每隔几小时检查这些 app，并在某事需要我注意时提醒我，比如即将到来的截止日期或一个需要紧急审阅的任务。

它还会在网上搜索我感兴趣的话题的最新消息，在我没那么忙的时候把报道带给我。我顾不上的那些会被存到我的 Notion 看板上。

## Duet 是助手，不是又一个 Claude 聊天

在以错误的方式用了 Claude Duet 60 小时之后，我的建议很简单：按它被设计的方式来用。给它任务，连接那些任务需要的 app，然后看它工作。

幸好，普通 Claude app 正在获得自己的云浏览器。它还在逐步推出，但我拿到之后，就不必再在 Duet 上跑长调研任务了。而我能够把它留作我的助手。

如果你做很多深入的网页调研，[Claude Projects 也值得一看](https://www.androidpolice.com/claudes-web-search-finally-became-my-replacement-for-gemini-notebook/)。
