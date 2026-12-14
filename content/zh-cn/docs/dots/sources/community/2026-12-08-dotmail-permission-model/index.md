---
title: "Dotmail 权限模型分析：你的助手刚有了自己的邮箱"
linkTitle: "Dotmail 权限模型"
date: 2026-12-08
originalTitle: "Your Assistant Just Got a Mailbox"
sourceUrl: "https://kartalio.com/kartaworld/pulse/openai-dotmail-email-address-agents-2026"
altUrls: ["https://dev.to/kartalioai/openai-gave-chatgpt-dots-their-own-email-the-permission-model-is-the-product-1nmn"]
author: "Kartalio"
publisher: "Kartalio"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-08
dateNote: "Kartalio 页面的发布日期为 2026-12-08（23:50 UTC）；dev.to 转载标题为《OpenAI Gave ChatGPT Dots Their Own Email. The Permission Model Is the Product》"
tags: [交互渠道, 安全]
products: [dots]
---

{{< source-info >}}

**收录说明**：直接下载 Kartalio 原文后用仓库脚本 extract.py 抽取；文内两张配图已下载到 images/；dev.to 同文转载的标题不同，记入 altUrls；原文全文存于本目录的 original.md，网站上不显示。作者为智能体工具开发者，文末附有来源清单。2026-12-14 补抽：「The Address Itself」一节正文含 Cloudflare 邮箱混淆链接，初次清理时被一并删去，按 2026-12-14 重新下载的页面还原邮箱地址后补回原文与译文；「Sending is the default, review is the exception」引用块中混入第 2 节「Why Email, and Why Now」的正文和截断的「:::compare」标记，原页面 HTML 即如此（页面发布缺陷），照录。

**内容摘要**：12 月 8 日起，OpenAI 开始给 ChatGPT 的 dots 配发 @dotmail.com 地址：个人账号为 name@dotmail.com，工作区账号为 name@acme.dotmail.com，名称 1–30 个字符、每个 dot 只有一个且事后不可更改，关闭邮箱后地址仍为该 dot 保留。作者认为这次上线的关键不是能力变化，而是权限模型：只有拥有该 dot 的账号才能通过邮件下达指令，他人的回复不会被 dot 读取；dot 的回复则发给 To 与 Cc 中的所有人，发出前经过内容与收件人的自动检查。团队 dot 与仅在本地电脑运行的 dot 没有邮箱；Enterprise 默认关闭、处于无明确结束日期的预览中，欧盟境内每封邮件都带有不可去掉的 AI 说明行。作者指出，地址一旦公开，供应商或客户随时可以写信，而转发的邮件可能夹带陌生人写的文字，这正是间接提示词注入的形态；OpenAI 的应对是结构性的，即仅账号主人可下指令、不接入用户收件箱、收件人匹配与 AI 说明行。

**保留理由**：这是 Dotmail 上线当日少见的独立权限模型分析，把地址规则、指令权限与收件范围拆开讨论，并点出转发邮件带来的间接提示词注入风险；已收的官方发布说明与帮助页未从这一角度展开。

---

OpenAI 于 12 月 8 日给 ChatGPT 的 dots 配上了自己的 dotmail.com 地址。邮件把助手变成一种可以异步交付工作的对象，而且规则只允许它的主人下指令。

![你的助手刚有了邮箱](images/img-01-6813ef.jpg)

**邮箱地址不是又一个集成，而是一个投递工作的地方。**

12 月 8 日，OpenAI 开始向 dots 配发邮箱地址。dots 是 ChatGPT 内常驻的助手，会在对话间隙、在你的笔记本电脑合上时，仍在自己的云端电脑上继续工作。你拥有的 dot 现在可以通过你在 dotmail.com 上选定的用户名（handle）联系到，并从该地址回信。Pro 与 Business 账号先获得，Plus 排在它们后面，Enterprise 管理员可以在预览期间开启。

容易得出的解读是「又多了一个接触面」。更有用的解读是：邮件是 ChatGPT 助手第一次变得「可寻址」的地方——同事可以在一个线程里抄送它，供应商可以回复它，费用收据可以转发进去，而你不用打开任何应用。这一周助手的本领几乎没有变化，工作交给它的方式变化很大。

![OpenAI 自己的演示：一个名叫 Felipe 的 dot 领取了 felipe@dotmail.com，随后检查一张转发的装修发票，并标出一笔重复收费。](images/img-01-6813ef.jpg)


[OpenAI 帮助中心：设置与使用 dot 的邮箱](https://help.openai.com/en/articles/20001732-set-up-and-use-your-dots-email)

## 1 · 实际发布了什么

剥掉发布文案，有三个决定定义了这个产品：地址的形态、谁可以下指令、谁可以看到答复。每一项看起来都是一个设置页，实际上都是政策——它决定了对方是有帮助的同事，还是一个能冒你的名写信的陌生人。

### 地址本身

个人账号拿到的是 name@dotmail.com；工作区账号拿到的是 name@acme.dotmail.com。在 Enterprise 上，名称由你的工作邮箱分配，而不是由你自己选。名称为 1–30 个字符，可用小写字母、数字、连字符和句点。每个 dot 只有一个地址，事后不能更改，这让最初敲下的那几个字比 ChatGPT 里的大多数东西都更不可逆。关闭邮箱并不会交还地址：它仍为那个 dot 保留着，等着它。

### 用大白话说权限模型

只有主人能把工作交给 dot。指令必须来自拥有该 dot 的 ChatGPT 账号上的邮箱地址；其他任何人写信都会得到礼貌的拒绝，dot 也不会读取或处理一个线程中其他参与者的回复。回复则是相反的情况：它们发给收件人与抄送中的所有人，包括你工作区之外的人。自动审查会检查 dot 打算说什么，以及收件人是否与你加入的地址一致。两项都通过，它就不经询问直接发送。

> **发送是默认，审查是例外**：| 如果某句话不该在客户见到之前先被你看到，就把线程单独转发给你的 dot，并写「起草一封回复，不要发送」。常规路径是先发送后记录：**最近的邮件**是事后展示发出去了什么。- 2 · 为什么是邮件，为什么是现在 | 每一个聊天产品都是为你「在场」的那一刻优化的。Dots 则是为相反的情形打造的——工作在你开会、睡觉或坐飞机时仍在继续——但在本周之前，联系到它的方式只有打开 ChatGPT，或者连接你的整个邮箱、让它以你的身份运作。邮件几乎不增加新的接触面就补上了这个缺口，因为路由这一层在世界上每家公司里都已经存在。- 缺的那一块是路由 | 让助手读取一个线程，过去意味着交出对收件箱的 OAuth 访问权：读取一切、以你的身份发送，然后一旦心里发毛就撤销一切并失去历史。转发一封邮件是远小得多的契约，而且它与工作本来的流动方式一致——某人发来一份 PDF，你加一行，再发出去。dot 只读你转发的内容，别的一概不读。这是真正站得住的安全理由，也是企业能对此说「可以」的原因。:::compare "Tw

### 风险究竟在哪里

地址按设计就是公开的：供应商或客户一旦拿到它，就可以随时写信过去。他们仍然无法给 dot 下指令，但转发的邮件里带着陌生人写的文字，而一个读取附件、随后发出回复的助手，正是间接提示词注入（indirect prompt-injection）问题的标准形态。OpenAI 的应对是结构性的，而不是取巧：仅主人可下指令、不接入收件箱、收件人匹配，以及钉在每封邮件上的 AI 说明行。在欧盟境内，这一行无法去掉；在其他地方，如果设置存在，就可以去掉。

![发布卡片：dot 得到自己的收件箱，而不是借用你的。](images/img-02-4f1237.jpg)

发布卡片：dot 得到自己的收件箱，而不是借用你的。

## 3 · 谁能用，以及如何铺开

套餐表是对 OpenAI 有多自信最诚实的表述。Pro 与 Business 已开放。12 月 2 日才获得 dots 的 Plus，排在下一个。Enterprise 最能说明问题：预览期间邮箱默认关闭，且没有说明结束日期，之后 OpenAI 计划对符合条件的工作区开启，除非管理员选择关闭——而这个「关闭」会放在大多数管理员从不打开的设置页上。

### 逐个套餐

有两个排除项比表里任何一行都重要：团队 dot 不能有邮箱，只在你的电脑上运行的 dot 也不能。已归档的 dot 会失去邮箱。用大白话说，这是面向个人、在云端运行的智能体的功能——也就是合上盖子后还继续工作的那些，也是唯一值得给一个地址的那些。

| 套餐 | 邮箱状态 | 设置 |
| --- | --- | --- |
| Pro | 现已上线 | 用户名由你自己选 |
| Business | 现已上线 | 用户名由你自己选 |
| Plus | 即将推出 | 尚不可用 |
| Enterprise | 管理员预览，关闭 | 用户名来自工作邮箱 |

### 领取用户名之前

选一个角色名而不是昵称：quotes@ 或 invoices@ 在这个特定的 dot 被删除之后仍然说得通。尽早领取，因为用户名先到先得且永久，而「alex」下周就不会空着了。在第一封外部线程到来之前决定你的审查姿态——凡是客户会读到的东西都私下转发，只在速度比打磨更重要时才抄送。然后用一周时间盯着**最近的邮件**，记住「已发送」意味着邮件服务器接受了消息，而不是有人打开了它。

## 4 · 真正的考验在后面

如果邮件站得住，接下来每一个接触面的理由都会自己写出来：智能体可以持有的日历、可以负责的工单队列、可以追的采购线程。这些都不需要更好的模型。它需要的是地址、权限和审计轨迹——那些不光鲜的管道工程，决定智能体是成为同事，还是停留为稀奇玩意儿。

### 没有人回答过的问题

当同事的 dot 给你的 dot 发邮件时会发生什么？今天，什么都不会发生。指令只从人类主人那里发出，所以两个智能体无法自己商量一个会议，dot 也不能与除你之外的任何人开启对话。正是这一限制让系统保持可读，也正是它让 dot 保持为一个出色的助手，而不是一个参与者。谁先放松它，谁就是在做一个比 OpenAI 本周所做的要大得多的决定。

### 主要来源

[OpenAI 的公告帖](https://x.com/ChatGPT/status/2130424188087533570)

[TestingCatalog 的报道，包含早期领取时的错误](https://x.com/testingcatalog/status/2130433146789490770)

[ChatGPT 发布说明，2026 年 12 月 8 日](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)

[9to5Mac：如何设置](https://9to5mac.com/2026/12/08/openai-rolls-out-dotmail-email-addresses-for-chatgpt-dots-heres-how-to-set-it-up/)

## 中文导读：你的 AI 助手，现在有自己的邮箱了

12 月 8 日，OpenAI 给 ChatGPT 的 dot 配上了 @dotmail.com 邮箱。邮件让助手从聊天窗口变成能被异步投递任务的智能体，但只有账号主人能下指令。

## Primary Sources & References

1. [x.com](https://x.com/ChatGPT/status/2130424188087533570)
2. [x.com](https://x.com/testingcatalog/status/2130433146789490770)
3. [help.openai.com](https://help.openai.com/en/articles/20001732-set-up-and-use-your-dots-email)
4. [help.openai.com](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)
