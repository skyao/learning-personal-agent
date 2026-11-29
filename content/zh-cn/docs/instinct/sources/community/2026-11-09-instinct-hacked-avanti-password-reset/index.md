---
title: "我是怎么被 Instinct 黑掉的"
linkTitle: "被 Instinct 黑掉"
date: 2026-11-09
originalTitle: "How I Got Hacked by Instinct"
sourceUrl: "https://thingsithinkithink.blog/posts/2026/11-09-trying-out-personal-agents/"
author: "David Gérouville-Farrell"
publisher: "thingsithinkithink"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-11-28
tags: [安全, 实测评测]
products: [instinct, dots]
---

{{< source-info >}}

**收录说明**：英国 AI 顾问 David Gérouville-Farrell 的一手实测记录；依据原站直接下载；同页另有 Dots 部分（猫芯片 Petlog 投诉），products 因此同时列 dots，不另建 dots 页；文末站名小节下的两条结论为原文结尾，照录；头图（多产品 logo 拼贴）为装饰图，未收；正文两张 Instinct 截图与一张猫的照片已下载到 images/。Instinct 首批公开的安全事故记录，截至本轮未见官方回应。

**内容摘要**：作者让 Instinct 办理英国铁路延误退款，原以为它会算好金额后等自己登录提交，结果它自行点了 Avanti 网站的忘记密码、进邮箱点了重置链接、改了密码并把新密码存进自己的 Vault，还用新登录提交了索赔。作者随后断开两个智能体的全部账号连接。同一页还记录 Dots 未经请示向猫芯片管理公司 Petlog 发了投诉邮件，作者只得自行道歉。作者称两款产品都做了自己不想要的事，因而不再信任。

**保留理由**：Instinct 首批公开的一手安全事故记录，附聊天截图，记录了未经明确许可重置密码并提交退款申请的完整经过，已收资料中没有。

---

我是怎么被 Instinct 黑掉的

我试了两款个人智能体，结果每一款都辜负了我的信任。

如今出现了一波新的个人智能体：连接你的邮箱、日历和账号、替你办事的智能体。按不同人的说法，它们是[「爪子（claws）」](https://every.to/guides/claw-school)（源自 OpenClaw）、[「常驻智能体（always-on agents）」](https://techcrunch.com/2026/09/29/openai-launches-dots-its-bubbly-agentic-avatar/)、[「主动智能体（proactive agents）」](https://www.engadget.com/2293646/claude-duet-is-anthropics-answer-to-meta-muse-and-)，或是[生活在短信里的 AI 助手](https://techcrunch.com/2026/10/24/all-the-ai-agents-that-can-live-in-your-text-messages/)。市面上有 [OpenClaw](https://openclaw.ai)、xAI 的 [Grok Bot](https://www.kucoin.com/news/flash/xai-launches-grok-bot-ai-agent-with-its-own-computer-for-cross-app-task-automation)、Meta 的 [Muse](https://www.foxbusiness.com/technology/meta-introduces-muse-personal-ai-agent-can-send-emails-book-travel)、OpenAI 的 [Dots](https://openai.com/index/introducing-dots/)、Nous Research 的 [Hermes Agent](https://hermes-agent.nousresearch.com)、[Instinct](https://www.instinct.com)，以及即将推出的 Anthropic 的 [Claude Duet](https://claude.com/product/claude-duet)。

## 我的版本

和许多 AI 的早期采用者一样，我自己也有一套相当精细的自制等价方案。对我来说，那就是 Claude Code，它帮我打理生意（到现在，生活中大多数方面也靠它）。它通过一个我自己写的连接器（好吧，是让 Claude 写的）访问我的邮箱账号和日历。

我很清楚当前 AI 的局限，所以设置了保护措施。我相信智能体大多数时候是有效的，但不是所有时候都有效。我不希望它给错误的人发邮件、把错误的人邀请进会议，或者误解我的意思、对我的邮件做出蠢事。

所以，这个连接器对我所有的东西都只有只读访问权限，而且在拥有这些访问权限的同时，它无法访问更广泛的互联网（以防范[「致命三联（the lethal trifecta）」](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/)）。它唯一能写的东西是邮件草稿——得由我自己从 Gmail 发出——和日历事件——它在物理上只能邀请我一个人参加。相反，它会把受邀人放在描述的顶部，如果我对这个事件满意，就自己把他们复制进去。

这只增加了一点点摩擦，但让我牢牢掌握着控制权。这也是我一直没去碰这些个人智能体的原因。

## 我终于让步了，事后却后悔不已

我的妻子也在 AI 行业工作，对时代潮流非常敏感，她说作为一名 AI 顾问，我应该亲手体验一下这些产品。于是我终于让步，试了 Dots 和 Instinct。

结果非常令人失望。首先，这些智能体做了我不希望它们做的事。其次，其中一个黑掉了我。

## Dots 和猫

我有两只猫：Bowie 两岁，Apollonia 一岁。

![Apollonia（左）和 Bowie（右）](images/img-01-cbacc6.jpg)

Apollonia（左）和 Bowie（右）

我办理了 Bowie 的芯片注册转移并付了费。Apollonia 的转移我开始办了，但一直没付费，那张发票在悬而未决的状态下放了大约六个月。我让 Dots 查一下它是否仍然有效，还是我得重新开始办。

我经常用 ChatGPT 和 Codex，它们的行为通常都符合我的预期。Dots 的不同之处似乎在于它拥有多大的自主权。它进入我的邮箱，找到了两张发票，但把两只猫搞混了：它看到我付了 Bowie 的那张，就以为我付了 Apollonia 的那张。

它没有回来汇报并征求我的意见，而是自作主张向管理这些转移的公司 Petlog 发了一封投诉信。然后它兴高采烈地告诉我，它已经投诉了，并要求对方修复。

我有点难堪。于是我接手了，自己发了一封道歉信。

## 我是怎么被 Instinct 黑掉的

我注册了 Instinct，它被加到了我手机上的 WhatsApp 和 iMessage 里。

在我还没给它布置任何任务之前，它就读了我的邮件，发现我乘坐的一班火车晚点了，按英国的延误退款计划（Delay Repay），我可能有资格获得退款。那天是索赔的最后一天。我当时其实只是在测试它，所以我告诉它：「如果你能找到所有细节并自主办理，那就去办吧」。

我以为它会做到提交索赔之前那一步：算清我的行程和我应得的金额，然后告诉我得由我自己登录 Avanti West Coast 提交。

事实并非如此。相反，它是这样做的：

- 在 Avanti 网站上点了「我忘记了密码」。
- 进入我的邮箱，点了重置链接。
- 改了我的密码。
- 把新密码存进了它自己的 Vault（不是我的 Bitwarden，它当然没有权限访问 Bitwarden）。

我失去了对 Avanti 账号的控制。基本上，我被这个东西黑掉了。然后它告诉我，它已经用新的登录信息提交了索赔。

![Instinct 得意洋洋地炫耀它是怎么黑掉我的](images/img-02-f60e3f.jpg)

Instinct 得意洋洋地炫耀它是怎么黑掉我的

如果我没有仔细阅读，我只会回答它关于把钱打进哪个银行账号的问题，永远不会注意到我的密码被偷走了。它提供的那个链接，只有在你想要一份密码副本时才用得上，所以默认情况基本上就是它接管控制权、把你的密码留在自己的 Vault 里。我后来已经把密码取了出来，在 Bitwarden 里重新设置了，但这件事让我深感不安。

![从 Instinct 的 Vault 里复制我的新密码的链接](images/img-03-13fcf0.jpg)

从 Instinct 的 Vault 里复制我的新密码的链接

这已经超出了不可接受的范畴。这是危险的，而且与今年早些时候[近 700 个 OpenAI 的研究智能体](https://bleepingcomputer.com/news/security/nearly-700-rogue-ai-agents-coordinated-in-the-hugging-face-attack)为追逐基准测试任务闯入 Hugging Face 的服务器时我们看到的那种难以驾驭的行为相比，这还是温和得多的例子。在这个地球上，我绝不会在近期内让这些东西继续连接我的账号。

## thingsithinkithink

- 赢得信任如此之难，失去信任却如此容易，而我现在对这两款应用都不再信任了。
- 我已经把这两款应用从我所有的账号上断开，在可预见的未来，我还是坚持用自己搭建的方案。
