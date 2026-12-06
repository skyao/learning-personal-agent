---
title: "BabyAGI 的诞生"
linkTitle: "BabyAGI 的诞生"
date: 2023-04-01
originalTitle: "Birth of BabyAGI"
sourceUrl: "https://yoheinakajima.com/birth-of-babyagi/"
author: "Yohei Nakajima"
publisher: "yoheinakajima.com（个人博客）"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-06
dateNote: "页面显示 Posted April 1, 2023"
tags: [概念与演进, 持续执行]
products: []
---

{{< source-info >}}

**收录说明**：用户 2026-12-06 决定为「概念与演进」主题（第三阶段总览篇的前置任务）收录；旧仓库 learning-ai-agent 总览篇的演进与定义部分引用过此文。直接下载，删去文末的发布信息、标签与评论区，6 张插图已下载。作者 Yohei Nakajima 是 BabyAGI 的作者，个人博客，放 community，`products` 留空。

**内容摘要**：作者受 #HustleGPT 运动启发，想做一个能自主经营公司的「AI founder」，约 50 个提示后分享了可运行的原型，并发现它可接受任意目标。随后以「Task-Driven Autonomous Agent」介绍其结构：用户给出初始目标和任务，执行智能体完成任务，任务创建智能体依结果产生后续任务，优先级智能体调整任务列表；任务与结果以向量形式存入 Pinecone，取最相关者作为上下文。初版只有搜索能力，后来加入 Zapier NLA 连接多个应用；待改进项包括安全措施、任务序列化跟踪、并行任务、检查邮件与短信的实时更新模块。整个项目（代码、论文、流程图、推文）用约 3 小时、两天完成，代码由 ChatGPT（GPT-4）写成；作者认为这并不是 AGI。

**保留理由**：任务驱动的自主循环（执行、创建任务、排序）的早期公开出处，是 2023 年上半年自主智能体热潮的一手说明。作者自述的改进方向里已出现工具连接与实时消息输入。

---

**背景**

受 #HustleGPT 运动的启发——人们把 ChatGPT 当作联合创始人来用——我问自己，我们能否打造一个能自主经营公司的「AI 创始人（AI founder）」。我设计了一个基础架构，把它描述给 ChatGPT，然后开始搭建。约 50 个提示之后，我分享了[这个可运行的原型](https://untapped.us8.list-manage.com/track/click?u=c13e63263a3831f6570cdd541&id=e97b50e85b&e=1666b938f5)。

有意思的是，我发现你可以给出任意目标（而不只是创办公司）。你可以在[这里](https://untapped.us8.list-manage.com/track/click?u=c13e63263a3831f6570cdd541&id=968c497282&e=1666b938f5)看到它在研究让世界变得更美好的各种方式。

**最初的反响**

反响非常热烈。先是一位朋友称它是 AGI，接着另一位称它是 Skynet，然后 AI 末日论者们也找上门来。我开玩笑地让这个自主智能体[尽可能多地制造回形针](https://untapped.us8.list-manage.com/track/click?u=c13e63263a3831f6570cdd541&id=a1aba5e054&e=1666b938f5)——有意思的是，它了解 AI 回形针末日，于是先生成了一份安全协议。这被这一理论的作者本人[注意到了](https://untapped.us8.list-manage.com/track/click?u=c13e63263a3831f6570cdd541&id=199b5f7452&e=1666b938f5)，他很喜欢 AI 对待安全问题的做法。

[![](images/img-01-a8a34b.png)](https://yoheinakajima.com/wp-content/uploads/2023/05/image.png)

**任务驱动的自主智能体（Task-Driven Autonomous Agent）**

读了一些 AI 安全方面的资料，又和一些人聊过之后，我决定分享它的搭建方式，把它介绍为「[任务驱动的自主智能体](https://untapped.us8.list-manage.com/track/click?u=c13e63263a3831f6570cdd541&id=9da0e1ffef&e=1666b938f5)」。

上面的推文串里有详细说明，不过它的工作原理是这样的：用户给出初始目标和任务。执行智能体完成任务，任务创建智能体根据结果产生后续任务，优先级智能体在把下一个任务交给执行智能体之前调整任务列表。我们把任务与结果以向量形式存入 Pinecone，并取出最相关的作为任务执行与创建的上下文。这是一个简单的架构，让 AI 智能体可以不断创建并执行任务。

[![](images/img-02-e00d7e.png)](https://yoheinakajima.com/wp-content/uploads/2023/05/image-1.png)

**未来的改进**

最初的版本只用了搜索能力，不过我们后来加入了 Zapier NLA，它让智能体可以连接多个应用——我们已经测试了它从 Airtable CRM 中查找信息、创建和更新 Google Drive 文件，以及在需要帮助时给我们发短信的能力。在这些功能无缝协作之前，仍有大量工作要做。

[![](images/img-03-9c375b.png)](https://yoheinakajima.com/wp-content/uploads/2023/05/image-2.png)

还有一些核心改进要做，包括增加安全措施、跟踪任务序列化、运行并行任务，以及增加一个模块来收集实时更新，例如检查邮件与短信以获取新任务和信息。

[![](images/img-04-a7ca7d.png)](https://yoheinakajima.com/wp-content/uploads/2023/05/image-3.png)

**趣闻：全是 ChatGPT**

整件事最让人着迷的是，整个项目，包括代码、研究论文、流程图和推文串，只花了约 3 小时，分布在两天里。

ChatGPT（GPT-4）写了代码（约 50 个提示）。我把代码交给 ChatGPT，让它写研究论文。代码还被用来生成论文中三张流程图里的两张（带颜色的那张是我生成的）。最后，研究论文又被用来生成推文。

[![](images/img-05-9c9e96.png)](https://yoheinakajima.com/wp-content/uploads/2023/05/image-4.png)

**我们造出 AGI 了吗？**

没有，我不这么认为。不过，我们确实分享了最早公开的流程之一，说明如何用现有技术构建一个持续自主运行的智能体。这引发了非常精彩的对话与见解，也带来了一件新鲜有趣的工作。有些人似乎认为这就是 AGI，把我们的智能体与 Yann LeCun 的 AGI 方案[作比较](https://untapped.us8.list-manage.com/track/click?u=c13e63263a3831f6570cdd541&id=c44e09432a&e=1666b938f5)也很有意思。

[![](images/img-06-c5c669.png)](https://yoheinakajima.com/wp-content/uploads/2023/05/image-5.png)
