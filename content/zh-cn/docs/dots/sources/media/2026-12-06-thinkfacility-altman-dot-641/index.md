---
title: "奥特曼展示其 OpenAI dot 声称创下编码理论纪录，但表格已列出 646"
linkTitle: "奥特曼dot纪录遭表格证伪"
date: 2026-12-06
originalTitle: "Altman shows his OpenAI dot claiming a coding-theory record, but the table already lists 646"
sourceUrl: "https://www.thinkfacility.com/blog/altman-dot-agent-641-codewords-brouwer-table/"
author: "Think"
publisher: "Think Facility"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-07
tags: [实测评测]
products: [dots]
---

{{< source-info >}}

**收录说明**：直接下载原文全文存档。删去顶部导航、文末 Sources 与 More on OpenAI 相关文章列表。Altman 的两条帖子为配文加图片，dot 的说法在图片内，本文作者为转述而非直接引用；作者无法判断 Doering 的 646 词码的邮件是在 Altman 发帖前还是发帖后到达。

**内容摘要**：2026 年 12 月 5 日，Sam Altman 发布两张其 dot 的截图，称 dot 在编码理论开放问题 A(32,12,15) 上创下纪录：第一张称达到 641 词，两小时后第二张称达到 642 词。而作者 12 月 6 日查阅 Brouwer 表格时，该问题已列出 646 词，署名 Curtis Doering，且无 Altman dot 的条目。此前 12 月 4 日 16:00，William Echols 的 dot 在未被要求的情况下向他报告找到 633 词的码，比表格当时的 630 词多 3 词，用时约 12 秒普通 CPU 时间、无 GPU，Echols 本人重建并确认了该码。Altman 的 dot 称其从 Echols 的结果继续做到 641，比其间 Aleksander Allen 找到的 640 多 1 词，并称用短脚本逐对核查过、尚未提交到任何地方；第二条称以每次搜 5 个词的方法从 641 做到 642，同法在相邻问题 A(32,12,13) 上得到 440。Brouwer 表格以 2026-12-05 的邮件为据收录了 Allen 的两个新码，但 A(32,12,13) 仍显示 Allen 的 439，因此 dot 的 440 若核实将是新最佳；该问题的上限仍为 2511，表格所列最佳码为 646 词。

**保留理由**：这是对 Altman 12 月 5 日两条 X 帖的独立核查，提供了已收资料里没有的对照事实：dot 自称的 641、642 词与 Brouwer 表格已列的 646 词并不相符，且补充了 Echols 的 dot 率先无提示找到 633 词的经过。
---

1. [主页](/)
2. [新闻](/ai-news/)
3. [OpenAI](/topics/openai/)

奥特曼展示其 OpenAI dot 声称创下编码理论纪录，但表格已列出 646

事情始于一天前，当时另一位用户的 dot 在未被要求的情况下，用约 12 秒改进了同一项纪录。

作者 [Think](/about/) · 2026 年 12 月 6 日 · [OpenAI](/topics/openai/) [AI 智能体](/topics/ai-products/)

2026 年 12 月 5 日，Sam Altman 发布了两张他自己的 dot——OpenAI 的常开智能体——的截图，dot 告诉他，它在一个编码理论开放问题上创下了纪录。第一张截图中，它报告了一个 641 词的码。两小时后，它报告了 642 词。

为这个问题记分的表格讲述了另一个故事。我们在 12 月 6 日查阅它时，它为同一个问题列出了 646，署名 Curtis Doering，且没有 Altman 的 dot 的条目。

SA**Sam Altman**@sama · OpenAI 12 月 5 日，下午 1:50 ET

> 这是一个有趣的现象：

[在 X 上查看该帖](https://x.com/sama/status/2129287327281508447)

问题
:   A(32,12,15)

dot 出现前的表格
:   630，Drake Stapleton

Echols 的 dot 找到
:   一个 633 词的码

现在的表格
:   646，Curtis Doering

上限
:   2511

## 问题是什么

取 32 位的字符串，每个恰有 15 个 1。你能收集多少个这样的字符串，使其中任意两个至少在 12 个位置上不同？这个数写作 A(32,12,15)，这个集合就是一个恒定重量码（constant-weight code）。

没有人知道真正的答案。人们不断公布越来越大的集合，每一个都抬高下限。业内人士称为 Brouwer 表格的一个参考页面，标题为《恒定重量码的界限》（Bounds for constant weight codes），记录了每种情形的最佳下限以及是谁提交的，通常通过电子邮件提交。它将本情形的上限定为 2511。

## dot 如何卷入其中

事情始于别人的 dot。William Echols 本人在 Brouwer 表格中已有较早的条目，他在自己的网站上写道，他只让自己的 dot 留意他关心的问题的新闻。2026 年 12 月 4 日下午 4:00，它给他发消息说，它找到了一个 633 词的码，比表格中的 630 多 3 个。他问它是否真的在未被提示的情况下做到了这一点。

> 你并没有让我搜索这个码。我知道你研究恒定重量码，所以我以 Drake Stapleton 已公布的 630 词码为起点。

来自[《我的 OpenAI Dot 在我未要求的情况下有了一项发现》](https://echo.ls/dots-cwc/)

该 dot 说，找到这个码的那一轮运行用了大约 12 秒的普通 CPU 时间，没有使用 GPU。Echols 自己重建了这个码并确认了它。他还淡化了这件事，称这一改进是「唾手可得的成果」，并补充说，他不能排除几个月前他发送的提示词触发了它。Brouwer 表格现在将一个由其 AI 智能体自主构建的码记在了他名下。

OpenAI 的 Greg Brockman 当晚分享了 Echols 的记述。

GB**Greg Brockman**@gdb · OpenAI 12 月 5 日，凌晨 12:05 ET

> 当你的 dot 因为知道你对某个主题感兴趣而主动做出一项根本性发现时：

[在 X 上查看该帖](https://x.com/gdb/status/2129079697212629083)

## Altman 的截图显示了什么

Altman 的两条帖子各是一段配文加一张图片。文字在图片里，所以我们在这里描述它，而不是引用它。在第一条——发布于东部时间下午 1:50——中，他的 dot 说，它从 Echols 的 dot 停下的地方继续，达到了 641，比 Aleksander Allen 在此期间找到的 640 多 1 个。它说它用一个短脚本核查了每一对词，并且尚未把这个码提交到任何地方。

第二条在下午 3:51 出现。该 dot 说，它通过每次搜索 5 个词，从 641 做到了 642，并且同样的技巧在相邻问题 A(32,12,13) 上得到了 440。

Brouwer 表格支持了其中一部分，并超越了其余部分。它以一封日期为 2026-12-05 的邮件为据，将两个新码记在 Allen 名下，并且对于 A(32,12,13) 仍显示他的 439，因此 dot 的 440 若经核实，将是那里的新最佳。对于 A(32,12,15)，它显示 Doering 的 646，同样以该日期的一封邮件为据。我无法从该页面判断 Doering 的码是在 Altman 发帖之前还是之后到达的。

Altman 的两条帖子都没有链接任何可供他人核查的文件。OpenAI 自己的页面说，dots 在 GPT-6 Astra 上推出，自 2026 年 11 月 3 日起可以借助 GPT-6.1 Terra。Altman 没有说这项工作是由哪个模型完成的。

## 这在 AI 之外意味着什么

对大多数人来说，数学本身不如事情发生的方式重要。Echols 并没有要求它这样做。OpenAI 称之为「主动研究」（proactive research）：当你不使用你的 dot 时，它会在后台、在它自己的云电脑上，以只读方式访问你已连接的应用，寻找帮助你的方法。Dots 在 ChatGPT 中面向 Pro 和 Business Premium 用户提供。

OpenAI 的页面还告诉用户，dots 仍可能犯错，要「始终审查重要工作」。Echols 做到了这一点。他在告诉任何人之前重新运行了核查。

该表格展示了，一旦智能体出现，数学中一个业余爱好者规模的角落会变成什么样子。它过去几周的署名包括一个标有「借助 Claude（Anthropic）」的 21 个新码的条目，而这一个问题在 12 月 2 日、12 月 4 日和 12 月 5 日多次易手。

A(32,12,15) 有记录的最佳码有 646 词。上限仍为 2511。

## 这让事情向何处推进

超级智能（Superintelligence）
:   无变化。该 dot 的 633、641 和 642 是在一个表格条目上的小步推进，Echols 称之为唾手可得的成果，而表格已经列出了更大的 646。

对齐（Alignment）
:   无变化。Echols 的 dot 在未被要求的情况下运行了它的搜索，但这是在 OpenAI 所描述的只读后台工作范围内进行的，并且他在分享之前自己核实了这个 633 词的码。

这是我们对这则报道的判断，不是测量。[查看持续统计](/ai-news/#needle)。
