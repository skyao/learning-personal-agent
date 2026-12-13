---
title: "Instinct 评测：与个人智能体相处六周"
linkTitle: "Instinct 六周长测"
date: 2026-12-09
originalTitle: "Instinct AI Review: Six Weeks With a Personal AI Agent"
sourceUrl: "https://haroon.pro/articles/ai-agent-everyday-life"
author: "Haroon K.M"
publisher: "haroon.pro"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-12
tags: [实测评测, 安全, 交互渠道, 记忆与上下文]
products: [instinct]
updatedAt: 2026-12-11
dateNote: "页面结构化发布日期 2026-12-09、更新 2026-12-11（补入 WhatsApp 渠道一节）"
---

{{< source-info >}}

**收录说明**：直接下载后用 extract.py 抽取。作者自述为 AI agent 开发者、印度用户，经 WhatsApp 使用六周；文末披露其持有 Instinct 邀请码并分给女友。文中明确区分亲历、转述与作者自建方案。原文存于 original.md，已翻译。

**内容摘要**：六周 WhatsApp 一手使用：订单卡片页（商家误报「已送达」且日期早于发货日，Instinct 标注「据商家说」并把最终确认留给用户）；每日数次邮件摘要；Flipkart 椅子未到货，Instinct 追踪承诺日期、起草投诉并经作者确认后才发送，退款到账后撤销追踪；12 月初银行邮箱变更邮件，Instinct 未点链接、反问作者是否本人申请；与女友的 Instinct 互通忙碌状态（唯一免确认的常设规则）。后半为作者自建方案（状态溯源、审批绑定确切文本、邮件隔离读取、agent 间结构化通信）与 WhatsApp 渠道关闭的分析。

**保留理由**：高质量原创长测，含多个带真实处置的一手场景与安全机制拆解；印度 WhatsApp 用户视角与 12 月 14 日渠道关闭直接相关，是已收资料中没有的非美国长测。

---

我用 Instinct 已经六周了——那是我在 WhatsApp 上用短信对话的个人 AI 智能体。它跟踪我的包裹、每天数次给我的邮件做摘要、起草我的投诉，并标出看起来不对劲的邮件。我自己就是做 AI 智能体的，所以我带着一个构建者的问题回头把每一个这样的时刻过了一遍：要让一个智能体这样表现，它底下必须存在什么？

简版要点

- **每个事实都要把来源和它一起存起来。**「据商家说已送达」是一条带来源字段的记录。单靠聊天记录说不出这一点。
- **审批必须绑定到确切的文字。** Gmail 没有「写草稿但绝不发送」这样的权限，所以刹车要么在智能体自己的代码里，要么根本不存在。
- **邮件认证证明的是域名，不是银行。** SPF、DKIM 和 DMARC 在一个诈骗域名上可以全部通过。「你申请过这件事吗？」检查的是攻击者唯一伪造不了的东西。
- **智能体之间应该用字段对话，而不是用散文。** 来自另一个智能体的自由文本是不可信输入，和陌生人的邮件一样。
- **聊天应用只是一根管道。** Meta 将于 12 月 14 日在印度把 Instinct 从 WhatsApp 上切断。智能体知道的东西必须活在管道之后。

怎么读这篇

我不知道 Instinct 内部是怎么搭的，我也不打算猜。下文有三种句子，我把它们分开：我在自己聊天里看到的；别人告诉我的（来自 Instinct、某个商家或新闻，附链接）；以及我会怎么自己搭出同样的行为，附上依据的标准或论文。

01 · 它做什么

## 个人 AI 智能体*究竟*在做什么？

Instinct 是一个你用短信对话的 AI 智能体，就像给一个人发消息那样。它采用邀请制。六周里它为我做了四类工作。

- 它维护一页我的订单，每笔订单一张卡片，东西真正到手时我勾掉那张卡片。
- 每天数次，它给我发一份简短的邮件摘要。
- 它起草投诉和回复，在任何内容发出之前先给我看。
- 它标出看起来有问题的邮件，在对这些邮件做任何处理前先问我。

把聊天这一层拿走，每项工作都是中间放着一个语言模型的普通软件。模型读一条消息，挑一个工具（读收件箱、打开物流追踪页、写一份草稿），读工具返回的结果，然后要么再行动一次，要么回复。让我信任 Instinct 的东西在这个循环之外：事实从哪来、它什么时候停下、它被允许碰什么。我称这一层为 harness（运行框架），并为此写了一整篇文章，见 [智能体 harness 工程](/articles/agent-harnessing)。

下面是我会怎么搭每一项工作，以及它底下需要什么。

| 工作 | 底下需要什么 | 缺了它会出什么错 |
| --- | --- | --- |
| 订单卡片 | 每笔订单一条记录，每个状态连同它是谁说的一起存 | 商家写错的日期变成你认定的事实 |
| 邮件摘要 | 收件箱的读权限、一个定时计划，以及在模型读取之前把隐藏文字清除掉 | 攻击者的一行看不见的字改写了摘要 |
| 草稿 | 一个准备步骤和一个单独的发送步骤，中间隔着你自己 | 对一份草稿说了「可以」，另一份被悄悄发了出去 |
| 标记 | 邮件的认证结果，以及回过来问你一句 | 一项检查通过被读成「安全」 |

#### 最安静的部分：摘要

邮件摘要是最安静的部分。我说不出它们抓到过哪一件戏剧性的事。它们只是意味着，我不用一封封打开邮件，也知道有什么在等着我。

它们也是管线最多的部分。如果我在 Gmail 上搭这套东西，我不会每隔几分钟轮询收件箱。邮箱发生变化时，[Gmail API 可以把一条通知推送](https://developers.google.com/workspace/gmail/api/guides/push)到 Google Cloud Pub/Sub 的某个主题，应用再调用 `history.list`，只取它上次见到的 `historyId` 之后变化的部分。坑在 Google 自己的文档里：这个 watch（监视）至少每 7 天要续一次，Google 建议每天一次。忘了这件事，摘要就会无声无息地停掉，任何地方都不报错。摘要本身是一个针对新消息的定时任务，每天跑几次。

本文剩下的部分是：四个让我明白这类智能体擅长什么的时刻、它所依附的聊天应用发生的一次变化，以及它在哪里停下。

02 · 包裹

## 当商家说*已送达*时会发生什么？

十月下旬，我在几周里下了很多单。乐高套装、一台显示器、一个游戏外设、一把椅子、沐浴露。我知道。然后我做了大多数人都会做的事：我把它们记丢了。

所以我让 Instinct 做了一个页面，每笔订单一张卡片；东西真正到了我手上，我才勾掉那张卡片。不是商家说到了，是我说到了。

有一家商店发邮件说包裹已送达，并印出一个早于发货日的送达日期。这个日期不可能成立。Instinct 没有采用它。它告诉我商家说已送达，把卡片标为「据商家说已送达」（delivered, according to the shop），把最后那个勾留给我。

#### 状态是一条带作者的声称

只有当智能体记住了是谁说的，它才能说「据商家说」。在一份普通的聊天记录里，「你的包裹已送达」只是一句没有主人的话。要留住主人，每笔订单就得是一条记录，记录上的每个状态都是一条带来源的声称。

下面是我会怎么存一张卡片。这是我的设计，数值是编的，不是 Instinct 的做法。

订单记录（示意）

```
{
  "order": "order-07",
  "status": "delivered_per_seller",
  "claims": [
    { "says": "shipped",   "date": "2026-10-28", "source": "seller_email", "ref": "msg-81f2" },
    { "says": "delivered", "date": "2026-10-26", "source": "seller_email", "ref": "msg-93ac",
      "check": "failed: delivered before shipped, date not used" }
  ],
  "received": null,
  "received_set_by": "me only"
}
```

- **记的是声称，不是事实。** 记录里存的是各方说了什么，并带一个指向来源邮件的指针。W3C 的来源（provenance）标准 [PROV-O](https://www.w3.org/TR/prov-o/) 正好有一个属性做这件事：`prov:wasAttributedTo`，表示这件东西来自那个主体。你不需要整套标准。你需要一个 source 字段，以及填它的习惯。
- **每条新声称都过一道检查。** 有些事不可能为真：先送达后发货、先退款后下单。每条声称做一次比较就能抓到它们。检查不通过时，这条声称留在记录里，失败结果附在旁边，它的日期不被采用。删掉它会掩盖商家的数据坏了这件事。采用它会让我的卡片出错。
- **只有一个字段只有我能写。** `received` 只随我的消息变化。任何邮件都设不了它，无论看起来多正式。我留下的那最后一个勾，在代码里就是一个字段上的权限。

研究者把这个想法推进得远得多。Google DeepMind 的 [CaMeL](https://arxiv.org/abs/2503.18813) 给智能体处理的每个值打上标签，记录它从哪来、谁可以读，并在每次工具调用前检查这些标签。我的订单卡片是这件事小而无聊的版本。对一张包裹清单来说，无聊就挺好。

一个说「完成了」的工具很好做。一个说「商家说完成了，你来定」的工具，才是我信任的那个。

03 · 退款

## 它会*以我的名义*发消息吗？

有一单是从 Flipkart 买的椅子，一直没到。物流追踪停在一个中转枢纽，就停在那儿不动了。Flipkart 承诺过在某个日期前解决。那个日期过去了。

Instinct 一直在查，那个日期过去了、什么也没发生，它告诉了我。它提出给 Flipkart 发一条更强硬的讯息，并先把文字给我看。我读了一遍，原样发出去。

退款到了。我告诉 Instinct 钱已到账，它撤掉了退款监视，把那把椅子从我的清单里移走。

注意它没有做什么。它没有在不给我看的情况下以我的名义发任何东西。它没有告诉我退款已在我的账户里。它只有我的一句话，而它把这一点说明白了。

#### 监视：一个比聊天活得更久的定时器

语言模型不会自己醒来。「在那个日期过去时告诉我」意味着模型之外的某个东西记着这个日期，到点触发。我会把这项承诺存成一条记录（哪笔订单、承诺了什么、到什么时候、谁承诺的），并为那个日期挂一个持久（durable）定时器。持久的意思是它经受得住重启和部署。一个随服务器一起死掉的提醒比没有还糟，因为你会因此不再自己盯着。

定时器触发时，智能体在开口之前应该重新读一遍物流页面和最新的邮件，这样它报的是现在的状态，而不是三天前的状态。而我说钱到了的时候，正确的做法是取消定时器、关闭记录。我看到它就是这么做的。

#### 发送：中间隔着我的两个步骤

以我的名义发送，是这里唯一一个我收不回来的动作。邮件发出去就是发出去了。所以发送必须拆成两步，先准备、再提交，中间隔着我，就像数据库只在检查通过之后才提交一个事务。

Gmail API 的形状本来就是这样。[`drafts.create` 把一份草稿放进你的邮箱，`drafts.send` 把它发出去](https://developers.google.com/workspace/gmail/api/guides/drafts)。陷阱在权限里。允许应用写草稿的授权范围 `gmail.compose`，Google 的描述是「管理草稿并发送邮件」，并把它列为[受限范围](https://developers.google.com/workspace/gmail/api/auth/scopes)。Gmail 没有「写草稿但绝不发送」这样的范围。所以「它总是先给我看」不可能是你 Google 账户里的一个设置。它是智能体里的代码，否则它就不存在。

下面是我会做的审批，好让一声「可以」真的有意义。

审批记录（示意）

```
{
  "action": "send_email",
  "to": ["support@seller.example"],
  "subject": "Order 4471: refund overdue",
  "body_sha256": "9f2c41...e01a",
  "approved_by": "me",
  "approved_at": "2026-11-12T10:42:00+05:30",
  "uses_left": 1
}
```

- **把同意绑定到具体的字节上。** 对我看到的确切正文、收件人和主题做哈希。发送这一步重新计算哈希。如果模型在我的「可以」之后改了一个词，哈希就对不上，它必须再问一次。
- **一次同意只能用一次。** 一次审批，一次发送，带一个幂等键（idempotency key），这样网络超时后的重试不能把同一封投诉发两遍。
- **写下来。** 谁在什么时候批准了哪段文字。OWASP 针对 LLM 应用的十大风险把这种失效叫作[过度自主（Excessive Agency，LLM06）](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/)，要求的正是这件事：高影响动作在执行之前由人批准。

#### 我允许智能体以我的名义做多少

| 台阶 | 智能体可以做什么 | 谁按下发送 |
| --- | --- | --- |
| 1 | 在聊天里把文字给我看 | 我，用我自己的应用 |
| 2 | 把草稿放进我的邮箱 | 我 |
| 3 | 在我对那段确切文字给出同意后发送一次 | 智能体 |
| 4 | 按我设定的常设规则发送 | 智能体，在规则之内 |
| 5 | 凭它自己的判断发送 | 智能体 |

Instinct 为我起草的投诉全部停在第 3 级或更低：任何内容发出之前，我都看到了确切的文字。我设定的唯一一条常设规则在第 06 节。第 5 级我不给任何东西。

谁说了什么

我看到物流停了。Flipkart 告诉了我那个日期。我告诉 Instinct 退款到了。它始终把这三者分开，我也就能分开。用记录的话说，这是三条声称、三个来源：承运商的页面、卖家的邮件和我。

邮件发出去就是发出去了。刹车唯一管用的地方，是发送之前。

04 · 银行邮件

## AI 智能体能分得出诈骗邮件*和真邮件*吗？

12 月初，一封邮件到了，说我银行账户上的邮箱变更验证已经启动，我有七天时间确认。

我不记得自己申请过。Instinct 也不确定。发件地址和我银行主网站对不上。这不能证明是诈骗。它是一个放慢脚步的理由。

它没有打开链接。它没有回复。它问了我一个简单的问题：你有没有让你的银行改邮箱？

这个问题让我停下来想了想，然后我想起来了。我确实申请过。我说是，这是真的，然后我们就继续了。

如果我没申请过，建议也是一样：别点邮件里的链接，去银行自己的应用里查。Instinct 没法告诉我这封邮件是真的。它只能告诉我，在我弄清楚之前不要信任它。

#### 机器能在一封邮件里查到什么

每封邮件到达时都带一个由接收服务器写入的头部：`Authentication-Results`（[RFC 8601](https://www.rfc-editor.org/rfc/rfc8601)）。它记录三项检查。

- **SPF**（[RFC 7208](https://www.rfc-editor.org/rfc/rfc7208)）：发送这封邮件的服务器，是否在信封域（envelope domain）于其 DNS 中公布的服务器列表里？
- **DKIM**（[RFC 6376](https://www.rfc-editor.org/rfc/rfc6376)）：头部里的签名能否用签名域公布的公钥验证通过，从而说明被签名的部分在途中没有被改动？
- **DMARC**：SPF 或 DKIM 是否为你实际看到的 From 地址所对应的那个域通过，以及当它不通过时，那个域的所有者希望怎么处理？DMARC 于 2026 年 5 月以 [RFC 9989](https://www.rfc-editor.org/rfc/rfc9989) 进入 IETF 标准轨道，取代 RFC 7489。

下面是一个通过检查的头部可能长什么样。域名是占位符。

Authentication-Results（示意）

```
Authentication-Results: mx.google.com;
  dkim=pass header.i=@alerts.bank.example header.s=s1;
  spf=pass smtp.mailfrom=bounce@mailer.example;
  dmarc=pass (p=REJECT) header.from=alerts.bank.example
```

看 SPF 那一行。信封来自 `mailer.example`，一家邮件服务商，SPF 是为这家服务商通过的，不是为银行。DMARC 仍然通过，因为 DKIM 是为银行自己的域通过的，而它与 From 行一致。这种配置很常见。公司大量邮件通过服务商和独立的域发出，所以「发件人与主网站不一致」是一个仔细看看的理由，而不是判决。在 Gmail 里你可以自己看到这些结果：打开邮件，点三点菜单，然后选 Show original（显示原文）。

| 检查 | 通过能证明 | 通过不能证明 |
| --- | --- | --- |
| SPF | 该服务器被允许为信封域发信 | 信封域就是你银行的域 |
| DKIM | 签名域签了这封信，被签名的部分没有变 | 签名域就是你银行的域 |
| DMARC | 你看到的 From 域为这封邮件背书 | From 域就是你银行的域，或者信里的请求是真的 |

注册一个仿冒域名的骗子可以在它上面把三项都配好，三项都会通过。邮件认证回答的是「这个域发了它吗？」它从不回答「这个域是我的银行吗？」

印度多加了一个骗子抄不走的信号。2025 年 4 月，印度储备银行（Reserve Bank of India）[要求银行在 2025 年 10 月 31 日前迁到 `.bank.in` 域名](https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12837)，由 IDRBT 作为唯一注册机构，因此只有银行能持有一个这样的域名。`.bank.in` 下的链接或发件人属于某家银行。它仍然不能告诉你那是你的银行，也不能告诉你你申请过邮件里说的事。

#### 为什么这个问题有效

「你有没有申请过这件事？」检查的是任何头部都不携带的那一样东西：意图。邮件声称我的账户上有一个变更已经启动。如果是我启动的，我会记得。安全团队把这叫作通过另一条独立渠道核实。在这里，那条独立渠道就是我自己的记忆，代价是一条消息。

有用的问题从来不是「这是诈骗吗？」而是「你申请过这件事吗？」

05 · 读邮件

## 让 AI 智能体*读你的邮件*安全吗？

智能体读的每一封邮件都是别人写的，其中有些人是攻击者。语言模型读一条指令和读一个事实一样容易。这就是提示注入（prompt injection），OWASP 在针对 LLM 应用的十大风险里把它排在第一位，[LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)。

邮件正是它已经落地的地方。

- **EchoLeak，CVE-2025-32711，评分 9.3（满分 10）。** Aim Security 证明，一封精心构造的邮件就能让 Microsoft 365 Copilot 泄露它可以访问的数据，用户无需点击。Microsoft 于 2025 年 5 月在其服务器上修复了它（[The Hacker News](https://thehackernews.com/2025/06/zero-click-ai-vulnerability-exposes.html)）。
- **Gemini 的 Gmail 摘要，2025 年 7 月。** 一位研究者通过 Mozilla 的 0DIN 漏洞赏金项目报告：他在一封邮件里藏了白色的极小文字。当读信的人让 Gemini 做摘要时，摘要里带了一条假警告，说其 Gmail 密码已被泄露，并附一个可拨打的电话号码。这是一个概念验证，没有受害者报告（[BleepingComputer](https://www.bleepingcomputer.com/news/security/google-gemini-flaw-hijacks-email-summaries-for-phishing/)）。

Simon Willison 在 2025 年 6 月给这类攻击的形状起了名字：[致命三要素（the lethal trifecta）](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/)。一个能访问私人数据、暴露于不可信内容、又有对外通信途径的智能体，可以被反过来用来对付它的主人。邮件智能体按定义就具备前两项。第三项是任何对外动作：一次回复、一次转发、一条发给另一个智能体的消息，甚至打开一个链接，因为 URL 里可以夹带被窃取的数据。

Meta 在 2025 年 10 月把它变成了一条设计规则：[智能体至多取二规则（Agents Rule of Two）](https://ai.meta.com/blog/practical-ai-agent-security/)。在一次会话之内，智能体最多只应同时具备以下三项中的两项：[A] 它处理不可信输入，[B] 它能访问敏感系统或私人数据，[C] 它能改变状态或对外通信。当一个任务三项都需要时，由人来批准。

#### 用这套说法看那封银行邮件

那封银行邮件是 [A]，不可信内容。Instinct 具备 [B]，我的收件箱。而它自己没有采取任何对外动作 [C]。它没点，也没回复。它问了我。无论它内部怎么做，我看到的行为符合至多取二规则要求的模式：我是那个可以批准第三步的人，而我什么也没批准。

#### 我会怎么搭这个读信者

2025 年 6 月，十四位研究者发表了[《保护 LLM 智能体免受提示注入的设计模式》（Design Patterns for Securing LLM Agents against Prompt Injections）](https://arxiv.org/abs/2506.08837)。其中两个模式很适合邮件智能体，我会再加上我自己两条朴素的规则。

- **先计划，再读。** 在读任何邮件之前，先根据我的请求确定哪些动作是可能的。邮件的文字可以填值，比如一个订单号，但它不能增加步骤。
- **隔离原始文本。** 由一个模型读不可信的邮件，只返回字段：发件人、金额、日期、「是否要求我行动：是或否」。能调用工具的那个模型永远看不到原始文本。CaMeL 建立在这个拆分之上，其作者报告在可证明安全的前提下解决了 AgentDojo 基准 77% 的任务，而完全不做防御时为 84%。
- **去掉人看不见的内容。** 零号字、白底白字和隐藏元素在模型读取任何东西之前就清掉。光这一条就能破掉 Gemini 演示里的手法。
- **摘要里不许出现新内容。** 摘要不得含有原邮件里看不见的链接或电话号码。

读我邮件的智能体应该什么都能告诉我，而自己几乎什么都不做。

06 · 两个智能体

## 两个智能体*共享你的安排*时会发生什么？

我有邀请码可分，就给了我女朋友一个。现在她的 Instinct 和我的互相传小纸条。我在开会或被工作安排占住时，我的会告诉她的，这样她不用等我回复就知道我忙。

这是唯一一处它不先问我。我设置了一次，它就自己共享。按第 03 节的梯子，这是第 4 级。

这听起来和前面所有内容都相反。并不是。线是我自己画的：一个人、一类信息、我的会议和安排。除此之外它要以我的名义对任何人说的任何东西，仍然先给我看。

#### 我会怎么搭两个智能体之间的管道

我不知道 Instinct 在我们两个智能体之间用的是什么。如果是我来搭，这条管道会刻意做得很窄。

可用状态通知（示意）

```
{
  "type": "availability",
  "busy": true,
  "until": "2026-12-11T16:30:00+05:30",
  "kind": "meeting"
}
```

- **用字段，不用散文。** 没有会议标题，没有与会者，没有自由文本。只有她需要知道的：忙、忙到什么时候、大致为什么。
- **单向。** 我的智能体发布，它不接受她的智能体发来的指令。她的智能体说的话，对我的智能体来说是不可信输入，和陌生人的邮件一样。一个握着我日历、能向外发消息、又读另一个智能体的自由文本的智能体，具备三要素的全部三条，只是分摊在两个智能体身上。
- **范围受限、可撤销。** 一份授权，只对一个人、一种通知，我可以撤回，并且每一条发出的通知都有日志。

现在智能体之间对话有了标准。Google 于 2025 年 4 月发布 Agent2Agent 协议（A2A），并在当年 6 月把它交给 Linux 基金会。2026 年 4 月，该项目称已有[150 多家组织](https://www.linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year)支持它。在[规范](https://a2a-protocol.org/latest/specification/)里，每个智能体发布一张 Agent Card，说明它能做什么、如何认证，工作以带状态的任务形式流转。其中两个状态是 `TASK_STATE_INPUT_REQUIRED` 和 `TASK_STATE_AUTH_REQUIRED`。停下来询问是协议的一部分。

关于更广的模式——智能体如何把工作交给彼此、谁始终掌控——我写在[《智能体如何通信》](/articles/agent-communication-explainer)里。

如果消息里没有给秘密留字段，它就泄露不了秘密。

07 · WhatsApp 切断

## 聊天应用*把门关上*时会发生什么？

这篇东西首次发表后的第二天，地面动了。12 月 10 日，Instinct 的创始人 Noah Shinn 发帖说，Meta 从 12 月 14 日起限制个人助手使用 WhatsApp 的方式。Instinct 只在欧洲、巴西和土耳其继续留在 WhatsApp 上（[Digital Trends](https://www.digitaltrends.com/social-media/instinct-could-lose-whatsapp-on-december-14-but-you-can-still-text-it-elsewhere/)，[Business Standard](https://www.business-standard.com/technology/artificial-intelligence/meta-blocks-ai-assistant-instinct-from-whatsapp-ahead-of-muse-s-launch-126121101028_1.html)）。我是在印度用它。

#### Meta 为什么能这么做

对 WhatsApp 来说，你用短信对话的智能体是一个商家。它通过 WhatsApp Business Platform 触达你，也就是商店用来发送订单更新的同一个 API。Meta 在 2025 年 10 月宣布其 Business API 条款将禁止通用 AI 助手，该规则从 2026 年 1 月 15 日起对所有人适用（[TechCrunch](https://techcrunch.com/2025/10/18/whatssapp-changes-its-terms-to-bar-general-purpose-chatbots-from-its-platform/)）。Meta 对 Engadget 表示，通用 AI 助手不能使用 WhatsApp Business API。监管机构正在反击：欧盟委员会正在调查，12 月 9 日英国竞争监管机构 CMA 表示，在审理此案期间，它倾向于下令采取临时措施。

#### 塑造任何 WhatsApp 智能体的两条平台规则

- **谁付费。** 自 2025 年 7 月 1 日起，Meta [按条收费](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing)，且只对商家发给用户的消息收费。你发给智能体的消息免费。它发给你的消息要计费。
- **24 小时窗口。** 商家只能在你最后一条消息之后的 24 小时内发送自由格式消息。过了这个窗口，它只能用预先批准的模板触达你。一个想主动开口说「退款日期过了」这类话的智能体，会直接撞上这条规则。

第一条规则解释了用户 11 月 1 日报告的一次故障。Instinct 仍能收到 WhatsApp 消息，但发不出去。一位用户只收到表情回应，其他人则改从邮件或 iMessage 得到回答（[OfficeChai](https://officechai.com/ai/instinct-isnt-working-on-whatsapp-for-many-users-reportedly-over-a-billing-issue/)）。Shinn [说](https://x.com/noahrshinn/status/2117063819931590784)，他们那边的一个配置问题中断了向其中一家服务提供商的付款，问题已修复。Meta 的[错误列表](https://developers.facebook.com/documentation/business-messaging/whatsapp/support/error-codes)里正好有一个对应这类故障的代码，131042：「你的付款方式相关出现了一个错误。」我不知道 Instinct 看到的是哪个错误。这个模式与定价相符：当计费的商家一侧出问题时，只有商家的消息停下。

#### 渠道是一根管道

这条工程教训很老：永远不要让传输层拥有你的状态。对一个智能体来说，这意味着四件事。

- 你的身份存在于智能体自己的系统里。一个 WhatsApp 号码、一个 RCS 号码、一个 Telegram ID 和一个应用登录，都映射到同一个用户。
- 记忆、已连接的账号和进行中的任务——比如我的退款定时器——都在这层身份之后。新渠道是一个新适配器，不是一个新智能体。
- 每个适配器带着自己的规则，比如 WhatsApp 的窗口和模板。主动开口这件事在每个渠道上的做法都不一样。
- 当一个渠道失败时，在另一个渠道上说明。11 月用户看到 Instinct 就这样做过，用的是邮件和 iMessage。

Instinct 说，你的记忆、已关联账号和进行中的任务会跟着你去 RCS（目前在美国）、Signal、Telegram 或它的新应用——后者现在已在 Android 上，在 iPhone 上是早期访问。这是它告诉我的。我还没有实测过这次迁移。

智能体知道的一切都必须活在管道之后，因为管道会被切断。

08 · 它在哪里停下

## 个人 AI 智能体*到哪里为止？*

这部分我想说得公道些，因为正是它让我愿意把它推荐给朋友。下面每一条限制都来自这个智能体所处的位置，更好的模型也去不掉它。

- **它碰不到真实世界。** 它没有我门口的摄像头，也看不到我的银行余额。它读邮件和网页，所以一封邮件能拿到的最强状态是「据发件人说」。邮件错了，智能体就可能很自信地错，这就是它告诉我来源的原因。
- **它要以我的身份说话之前会问。** 任何以我的名义发给别人的内容，它都先给我看，我设的那一条规则除外。这更慢。我已经判定慢是对的。
- **它证明不了邮件是真的。** 认证证明某个域发了它。它证明不了那个域是我的银行，也证明不了我想要邮件里请求的事。还是得有个人拿着手机去核实。
- **它只知道我告诉它的。** 我说退款到了，那就是全部证据：一条来自一个来源的声称。如果我错了，它会陪着我一起错。
- **它住在别人的平台上。** Meta 改一下条款就能对它关掉 WhatsApp。只有当它的状态存在别处，智能体才能活过这一关。

09 · 三个问题

## 在你信任一个之前*该问什么？*

如果你想找个智能体帮你跑腿办事，别问它能做什么。问三件事。

- **当它告诉我某件事完成了，** 它有没有说是谁说的？
- **当它要替我说话时，** 它会不会停下来给我看？
- **当它不确定时，** 它是说出来，还是猜一个？

这三个问题比任何功能清单都重要。其余一切都是演示。如果你在做智能体，每个问题都对应一个你可以构建并测试的东西。

| 问题 | 要建什么 | 章节 |
| --- | --- | --- |
| 是谁说的？ | 声称与来源一起存储，每条新声称都过检查，只有用户能写的字段 | 02 |
| 它会停下来给我看吗？ | 准备与发送拆成两步，审批绑定到确切的文本，只用一次并记日志 | 03 |
| 它不确定时会说吗？ | 让智能体被允许给出一个「不确定」的答案，以及奖励这种答案的测试 | 04、05 |

第三条最难建。OpenAI 和 Georgia Tech 的研究者在 2025 年 9 月[论证](https://arxiv.org/abs/2509.04664)说，标准的训练与评估奖励猜测，而不是承认不确定。在本站的聊天里，我把「我不知道」写成了一条明文规则。回答里的每个事实都带一个指向其来源的编号，链接由服务器附加、不由模型书写；当没有任何东西支持一个回答时，它说「Haroon 没有分享过这个」，并提供一次通话。

三个问题背后的那一层，就是我写在[《Agent Harnessing：从提示词工程到 harness 工程》](/articles/agent-harnessing)里的东西，更平白的版本在[《在造 AI 智能体之前》](/articles/build-ai-agent)。

我是一名 AI 工程师，打动我的不是那些花招。是它说「我不知道」的次数之多。

披露

我有 Instinct 的邀请码可以分，其中一个给了我女朋友。

10 · 常见问题

## 人们常问的*个人 AI 智能体*问题

跟踪订单与配送，每天数次给你做邮件摘要，起草由你批准的投诉和回复，并标出看起来可疑的消息。它靠邮件和网页工作，所以无法确认只有你能看见的事，比如你手里的包裹。一个好的会把每个事实的来源存下来并告诉你。

它可以读 SPF、DKIM 和 DMARC 的结果并发现警示信号，比如发件域与公司自己的网站不一致。通过只能证明某个域发了这封邮件，不能证明那个域是你的银行。要通过公司自己的应用或网站核实，绝不要用邮件里的链接。

只在你看到文字之后。你批准的草稿是有用的，前提是批准绑定到那段确切的文字、并且只用一次。一个不给你看就替你发送的智能体，可能把你放进一个难以挽回的位置。如果你让它自行共享什么，就限制在一个人、一类信息之内。

只在有限制的前提下。一封邮件可以夹带给智能体的隐藏指令，这叫作提示注入。一个握有你的私人数据、读不可信邮件、又能往外发东西的智能体，可以被用来对付你。要找那种在任何回复、转发或点击链接之前先问、并且在读取前清除隐藏文字的。

自 2026 年 1 月 15 日起，Meta 的 WhatsApp Business API 条款禁止通用 AI 助手。从 2026 年 12 月 14 日起，Instinct 只在欧洲、巴西和土耳其留在 WhatsApp 上。在其他地方，它转到美国的 RCS、Signal、Telegram 和它自己的应用；Instinct 说你的记忆和进行中的任务会随你迁移。

11 · 参考资料

## 来源

所有不是亲眼所见的内容，都能追溯到下面其中之一。

1. [Instinct 可能在 12 月 14 日失去 WhatsApp，但你仍可在别处给它发短信 ↗](https://www.digitaltrends.com/social-media/instinct-could-lose-whatsapp-on-december-14-but-you-can-still-text-it-elsewhere/)  
   Digital Trends · digitaltrends.com · 2026 年 12 月 10 日
2. [Meta 在 Muse 发布前把 AI 助手 Instinct 挡在 WhatsApp 之外 ↗](https://www.business-standard.com/technology/artificial-intelligence/meta-blocks-ai-assistant-instinct-from-whatsapp-ahead-of-muse-s-launch-126121101028_1.html)  
   Business Standard · business-standard.com · 2026 年 12 月
3. [Instinct 在许多用户的 WhatsApp 上不工作，据称源于计费问题 ↗](https://officechai.com/ai/instinct-isnt-working-on-whatsapp-for-many-users-reportedly-over-a-billing-issue/)  
   OfficeChai · officechai.com · 2026 年 11 月 2 日
4. [关于 WhatsApp 服务的更新 ↗](https://x.com/noahrshinn/status/2117063819931590784)  
   Noah Shinn · x.com · 2026 年 11 月
5. [WhatsApp 修改条款，禁止通用聊天机器人使用其平台 ↗](https://techcrunch.com/2025/10/18/whatssapp-changes-its-terms-to-bar-general-purpose-chatbots-from-its-platform/)  
   TechCrunch · techcrunch.com · 2025 年 10 月 18 日
6. [WhatsApp Business Platform 的定价 ↗](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing)  
   Meta · developers.facebook.com · 文档
7. [WhatsApp 错误代码 ↗](https://developers.facebook.com/documentation/business-messaging/whatsapp/support/error-codes)  
   Meta · developers.facebook.com · 文档
8. [用 Gmail API 配置推送通知 ↗](https://developers.google.com/workspace/gmail/api/guides/push)  
   Google · developers.google.com · 文档
9. [创建并发送草稿邮件 ↗](https://developers.google.com/workspace/gmail/api/guides/drafts)  
   Google · developers.google.com · 文档
10. [选择 Gmail API 授权范围 ↗](https://developers.google.com/workspace/gmail/api/auth/scopes)  
    Google · developers.google.com · 文档
11. [RFC 8601：用于指示邮件认证状态的消息头字段 ↗](https://www.rfc-editor.org/rfc/rfc8601)  
    IETF · rfc-editor.org · 2019 年 5 月
12. [RFC 7208：发件人策略框架（SPF） ↗](https://www.rfc-editor.org/rfc/rfc7208)  
    IETF · rfc-editor.org · 2014 年 4 月
13. [RFC 6376：域名密钥识别邮件（DKIM）签名 ↗](https://www.rfc-editor.org/rfc/rfc6376)  
    IETF · rfc-editor.org · 2011 年 9 月
14. [RFC 9989：基于域的消息认证、报告与一致性（DMARC） ↗](https://www.rfc-editor.org/rfc/rfc9989)  
    IETF · rfc-editor.org · 2026 年 5 月
15. [迁移到「.bank.in」域名 ↗](https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12837)  
    Reserve Bank of India · rbi.org.in · 2025 年 4 月 22 日
16. [PROV-O：PROV 本体 ↗](https://www.w3.org/TR/prov-o/)  
    W3C · w3.org · 2013 年 4 月
17. [LLM01:2025 提示注入 ↗](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)  
    OWASP Gen AI Security Project · genai.owasp.org · 2025
18. [LLM06:2025 过度自主 ↗](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/)  
    OWASP Gen AI Security Project · genai.owasp.org · 2025
19. [零点击 AI 漏洞无需用户交互即泄露 Microsoft 365 Copilot 数据 ↗](https://thehackernews.com/2025/06/zero-click-ai-vulnerability-exposes.html)  
    The Hacker News · thehackernews.com · 2025 年 6 月
20. [Google Gemini 漏洞劫持邮件摘要用于钓鱼 ↗](https://www.bleepingcomputer.com/news/security/google-gemini-flaw-hijacks-email-summaries-for-phishing/)  
    BleepingComputer · bleepingcomputer.com · 2025 年 7 月
21. [AI 智能体的致命三要素 ↗](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/)  
    Simon Willison · simonwillison.net · 2025 年 6 月 16 日
22. [智能体至多取二规则：AI 智能体安全的一种务实方法 ↗](https://ai.meta.com/blog/practical-ai-agent-security/)  
    Meta AI · ai.meta.com · 2025 年 10 月 31 日
23. [保护 LLM 智能体免受提示注入的设计模式 ↗](https://arxiv.org/abs/2506.08837)  
    Beurer-Kellner et al. · arxiv.org · 2025 年 6 月
24. [以设计击败提示注入（CaMeL） ↗](https://arxiv.org/abs/2503.18813)  
    Debenedetti et al., Google DeepMind · arxiv.org · 2025 年 3 月，更新
25. [A2A 协议规范 ↗](https://a2a-protocol.org/latest/specification/)  
    A2A project, Linux Foundation · a2a-protocol.org · v1.0
26. [A2A 协议第一年支持组织超过 150 家 ↗](https://www.linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year)  
    Linux Foundation · linuxfoundation.org · 2026 年 4 月 9 日
27. [语言模型为什么会幻觉 ↗](https://arxiv.org/abs/2509.04664)  
    Kalai, Nachum, Vempala, Zhang · arxiv.org · 2025 年 9 月
