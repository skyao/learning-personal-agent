---
title: "免费却用不完！试了试 Meta 的 AI 智能体“Muse”"
linkTitle: "免费却用不完的 Muse 初体验"
date: 2026-11-16
originalTitle: "無料なのに使い切れない!MetaのAIエージェント「Muse」を触ってみた"
sourceUrl: "https://qiita.com/noguchi_offgrid/items/247799bae3c4a286b87e"
author: "noguchi_offgrid"
publisher: "Qiita"
language: ja
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-07
tags: [实测评测, 开放与价格]
products: [muse]
---

{{< source-info >}}

**收录说明**：直接下载 Qiita 原文。删去文末的点赞数、评论区入口、“注册 Qiita 更方便使用”等站点推广残留。本文为“まるっと业务改善・AI 活用 Advent Calendar 2026”系列 2 的第 1 天文章；作者在文中声明内容基于 2026 年 11 月时点的官方信息；文末含招待码一节，称注册后 48 小时内输入朋友的招待码可得 10 亿代币，原文照录。

**内容摘要**：Muse 是 Meta 提供的个人 AI 智能体，2026 年 9 月在北美先行提供，日本自 10 月 23 日起可用，作者称日本是北美以外首个提供地区；除智能手机应用外还有 Web 版（muse.ai），作者主要使用 Web 版。Muse 在每位用户专属的“Muse Secure VM”虚拟机上运行，官方网站称其为配备浏览器的 Linux 电脑，由用户与 Muse 共同使用。它可与 Gmail、Google 日历、Instagram 等服务连接，日本方面还宣布将推进与 Mercari（メルカリ）、MoneyForward ME（マネーフォワード ME）、Ticket Pia（チケットぴあ）的连接。费用方面，Muse 按周设用量上限、免费使用；Power 套餐为每月 20 美元、每周 5 亿 Muse 代币，Maximum 套餐为每月 100 美元、每周 30 亿 Muse 代币。作者经朋友介绍开始使用，在注册后约 48 小时内输入朋友的招待码，获得了无期限的 10 亿代币，相当于 Power 套餐 2 周的量。作者试用了普通聊天、编码智能体与 Feed 功能：编码时在 Muse 的虚拟机内搭建开发环境并开发可通过浏览器查看与操作的 Lore Web 工具；Feed 则会推送其感兴趣的新闻，例如 Unity Hub 4.0.0 的发布消息。作者最惊讶的是免费额度完全用不完，招待码所得的 10 亿代币至今未动；与 Google Antigravity 对比，Antigravity 在 3–4 次对话后就达到上限、需等一周，因此作者打算把编码智能体换成 Muse。

**保留理由**：这是日本上线后最早的一手初次使用记录之一，提供了已收资料里没有的日本视角基础信息：日本 10 月 23 日上线且为北美以外首个地区、Mercari 等日本本地服务的连接计划、Power/Maximum 两档套餐的具体价格与每周代币量，以及招待码 10 亿代币与免费额度用不完的亲身对照。

---

免费却用不完！试了试 Meta 的 AI 智能体“Muse”

[第 1 天 まるっと业务改善・AI 活用 Advent Calendar 2026](/advent-calendar/2026/offgrid1)

@noguchi_offgrid](/noguchi_offgrid)[加入 Advent Calendar](/advent-calendar/2026)

- [meta](/tags/meta)
- [Muse](/tags/muse)
- [AI 智能体](/tags/ai%e3%82%a8%e3%83%bc%e3%82%b8%e3%82%a7%e3%83%b3%e3%83%88)

5

发布于 2026-11-16

本文是[まるっと业务改善・AI 活用 Advent Calendar 2026](https://qiita.com/advent-calendar/2026/offgrid1)系列 2 第 1 天的文章。

## 前言

大家好！我平时出于兴趣，用 Unity 制作游戏。

在系列 1 中，我试用过 Gemini Notebook、Google Antigravity、OpenCode 等各种 AI 工具。系列 2 的第一篇，是关于最近在日本也能使用的 Meta 的 AI 智能体 **Muse** 的试用体验。

我是经朋友介绍开始使用 Muse 的，没想到免费版就能用这么多，而且性能还很高。这对曾在[第 17 天的文章](https://qiita.com/noguchi_offgrid/items/e26d4ad69b194f5c8934)中为 Google Antigravity 的使用上限而烦恼的我来说，相当震撼。下面总结服务的概要和实际使用的感受。

## Muse 是什么（2026 年 11 月时点）

**Muse** 是 Meta 提供的个人 AI 智能体。2026 年 9 月在北美先行提供，日本自 **10 月 23 日**起可用。据说在北美以外，日本是首个提供地区。除了智能手机应用外，还有 Web 版（muse.ai），我主要使用 **Web 版**。

### 不只回答问题，还会实际动手干活

Muse 的特点是不只回答问题，还会**实际推进任务**。告诉它目标后，它会制定计划，自主打开浏览器、填写表单等推进工作。耗时的工作即使关闭应用也会继续，并在需要批准时通知你。

### 在专属的云端电脑上运行

Muse 在为每位用户准备的名为 **Muse Secure VM** 的虚拟机上运行。据官方网站介绍，这是一台配备浏览器的 Linux 电脑，由用户与 Muse 共同使用。

### 可与应用联动，还会记住重要的事

它可以与 Gmail、Google 日历、Instagram 等服务联动，日本方面还宣布将推进与 Mercari（メルカリ）、MoneyForward ME（マネーフォワード ME）、Ticket Pia（チケットぴあ）的联动。此外，它还会记住对用户重要的事，并结合过去的对话给出建议。

### 费用与代币

Muse **按周设用量上限、免费**使用。达到上限后，可以升级为付费套餐、追加购买代币，或者等到上限刷新。

| 套餐 | 费用 | 每周用量额度 |
| --- | --- | --- |
| 免费 | 0 日元 | 有用量上限 |
| Power | 每月 20 美元 | 每周 5 亿 Muse 代币 |
| Maximum | 每月 100 美元 | 每周 30 亿 Muse 代币 |

据官方帮助说明，付费套餐的每周用量额度即使没有用完也不会结转到下周。而与套餐分开追加购买的代币，以及通过推广活动获得的代币，则没有有效期限。

这里介绍的内容基于 2026 年 11 月时点的官方信息。由于更新频繁，请在[官方网站](https://muse.ai/)确认最新信息。

## 用招待码获得了 10 亿代币

我是经朋友介绍开始使用 Muse 的。注册后约 48 小时内，我在设置中输入了朋友的招待码，结果额外获得了**没有期限的 10 亿代币**。

10 亿代币相当于 Power 套餐（每周 5 亿代币）2 周的量。招待码的条件请查看应用内的说明。

## 试用体验

### ① 先作为普通聊天 AI 使用

一开始，我像使用普通聊天 AI 那样，问了些小问题。**回答很快，回应却很扎实**，这一点给我留下了好印象。

### ② 作为编码智能体使用

接着，我试了像 Google Antigravity 和 Claude Code 那样的编码智能体用法。题材是自[第 17 天的文章](https://qiita.com/noguchi_offgrid/items/e26d4ad69b194f5c8934)起一直在做的、能通过浏览器查看与操作 Epic Games 的开源版本管理系统 **Lore** 的 Web 工具。

使用 Muse 时，不是让它直接改动自己电脑里的文件，而是在 **Muse 可以使用的虚拟机内搭建开发环境，在那里进行开发**。感觉就像给同事下达指示、让对方开发、再接收成果物一样。

虚拟机内的文件也可以逐个访问。想把整个文件夹一起下载时，**让 Muse「zipにまとめて送って」最方便**。

免费版性能却很高，作为编码智能体完全够用。

顺便一提，据官方介绍，Muse 由 Meta 的模型 **Muse Spark** 驱动。10 月还发布了更高一级的模型 **Muse Wonder**，11 月又宣布「将把融入 Muse Wonder 经验的特化版模型逐步引入 Muse」。

### ③ 通过 Feed 功能收到感兴趣的新闻

聊着聊着，Muse 记住了我感兴趣的领域，开始通过**Feed 功能**为我搜集可能感兴趣的新闻。

比如最近收到的是 **Unity Hub 4.0.0** 发布的消息。据 Unity 官方论坛介绍，由于将 Unity Hub 作为原生应用从头重写，Unity 的测试显示启动速度约快 10 倍，内存使用量也有所减少。下载大小在 Windows 上也从 248MB 降至 58MB，约为原来的四分之一。作为用 Unity 做游戏的人，我很想尽快试试。

不用自己去找，感兴趣的新闻就会主动送上门，这相当方便。

## 试用感受

### 免费额度完全用不完

最让我惊讶的是**免费额度完全用不完**。平时正常使用都在免费额度之内，用招待码获得的 10 亿代币至今还没动过。

### 日语也完全没问题

日语的回应也很自然，没有出现混入其他语言的情况。

### 与 Google Antigravity 的比较

与同样在用免费额度的 Google Antigravity 相比，可用量简直天差地别。正如我在第 17 天的文章中写的，Antigravity 在 3–4 次对话后就达到上限，需要等一周。因此，我打算把编码智能体**换成 Muse**。

另外，Muse 还有像 **OpenClaw**（在自己的电脑上运行的开源个人 AI 助手）那样自主行动的功能，所以我也想把它用于查看邮件和社交媒体、撰写回信等日常固定工作。

## 在意的点与注意事项

### 输入信息的处理方式

据官方介绍，与 Muse 的对话**可以通过选择退出（opt-out），使其不被用于 Meta 的 AI 模型训练**。反过来说，如果不设置，就有可能被用于训练。另一方面，官方也写明，对话和虚拟机内的数据不会与 Meta 的广告系统共享。

正因为方便，才更要注意输入的信息。我觉得在意的人最好确认一下选择退出的设置。

### 让它代为购物时要谨慎

连接支付服务后，Muse 似乎连购物都能代劳。支付使用 Stripe 的 Link，在隐藏实际卡号信息的情况下完成结算，而且在购买商品等重要操作前一定会向本人确认。

不过，官方帮助中也写道「Muse 可能会出错或采取意料之外的行动」，据说实际上也会出错。涉及金钱的用法，我想谨慎尝试。

## 总结

试用 Meta 的 AI 智能体 Muse 后，我有以下感受：

- 免费额度非常大方，正常使用根本用不完
- 回答很快，回应却很扎实，日语也很自然
- 以在虚拟机内开发的形式，作为编码智能体也完全够用
- 会记住兴趣，通过 Feed 推送感兴趣的新闻
- 输入的信息和涉及金钱的操作需要注意

对曾为使用上限烦恼的我来说，它似乎会成为相当可靠的存在。今后我也想把查看邮件和社交媒体等日常工作交给它。

感兴趣的话，请一定试一试。

## 参考

- [Muse 官方网站](https://muse.ai/)
- [Meta 在日本开始提供个人 AI 智能体「Muse」（Meta 新闻中心）](https://about.fb.com/ja/news/2026/10/muse-personal-ai-agent-launches-in-japan/)
- [Muse 登场：为所有人打造的世界首款个人 AI 智能体（Meta 新闻中心）](https://about.fb.com/ja/news/2026/09/introducing-muse-personal-ai-agent/)
- [Muse Wonder 与 Muse Wonder Full 登场（Meta 新闻中心）](https://about.fb.com/ja/news/2026/10/introducing-muse-wonder-models/)
- [Design the Muse App, Just for You（Meta Newsroom）](https://about.fb.com/news/2026/11/introducing-spaces-customize-muse-app/)
- [开始使用 Muse 的方法（Meta 帮助中心）](https://www.meta.com/ja-jp/help/superintelligence/1331373868832401/)
- [关于 Muse 订阅（Meta 帮助中心）](https://www.meta.com/ja-jp/help/subscriptions/1021145227643680/)
- [追加购买 Muse 代币的方法（Meta 帮助中心）](https://www.meta.com/ja-jp/help/subscriptions/28153473374286914/)
- [Now Available: Unity Hub 4.0.0（Unity Discussions）](https://discussions.unity.com/t/now-available-unity-hub-4-0-0/1741866)
- [OpenClaw 官方网站](https://openclaw.ai/)
