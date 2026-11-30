---
title: "PlaceBench：150 道地点题实测六款助手，Dots 92 分居首"
linkTitle: "地点题基准实测"
date: 2026-11-18
originalTitle: "PlaceBench: we tested six AI assistants on 150 questions about real places"
sourceUrl: "https://dev.to/voygr/placebench-we-tested-six-ai-assistants-on-150-questions-about-real-places-4gik"
altUrls: ["https://root.benhalpern.com/voygr/placebench-we-tested-six-ai-assistants-on-150-questions-about-real-places-4gik"]
author: "VOYGR"
publisher: "DEV Community"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-11-30
tags: [实测评测]
products: [dots, muse, claude-duet, instinct, grok-bot]
---

{{< source-info >}}

**收录说明**：直接下载全文；删去作者头像与文末评论区。原文发于 dev.to，同一内容另见作者博客 root.benhalpern.com（11-24 转贴），以 dev.to 版为准。无配图。评分模型为 Claude，与被测的 Claude Duet 同源，原文已在局限中说明。

**内容摘要**：Voygr 的 PlaceBench 用 150 道关于真实地点的日常问题实测六款助手，问题覆盖 121 个城市，答案以地点自家网站、运营方时刻表等来源逐条核对，46 道用当地语言写成，多数指定 2026 年 11 月 15–21 日之间的某日某时。Dots 得 92 分居首、且 150 题无一答错；Muse 83 分、Claude Duet 79 分、Instinct 76 分、Grok Bot 73 分，四款在误差范围内接近；对照组 Ask Maps 49 分垫底、答错 30 题。20 道题各问三遍，Dots 三次全对 17 道，Instinct 仅 5 道；另有 12 个答案把人引向已关门、搬迁或改名的地方。全部题目、答案、来源与评分已在 GitHub 以 CC BY 4.0 公开，并附重算分数的脚本。

**保留理由**：以开放数据与置信区间做的地点事实核查基准，覆盖五款跟踪产品；评分由 Claude Opus 5.5 判定、并用 GPT-6.1-Sol 抽查 60 题复核，方法透明。

---

PlaceBench：我们用 150 道关于真实地点的问题实测了六款 AI 助手

问 AI 助手一句「周一凌晨 2 点，Slussen 附近还有哪里在供应热食？」，你会得到一个自信满满的答案。它对吗？我们搭建了 PlaceBench 来衡量这一点：150 道关于 121 座城市中真实地点的日常问题，每道题都有答案要点，并对照地点自家来源逐条核对。

我们让六款助手回答了每一道题。满分 100 分，得分从 49 到 92 不等。

## 结果（2026 年 11 月）

| Assistant | Score | 95% interval | Fully right | Right 3 of 3 | Wrong, of 150 | Median time |
| --- | --- | --- | --- | --- | --- | --- |
| Dots | **92** | 89–96 | 87% | 17 of 20 | 0 | 57 s |
| Muse | 83 | 76–90 | 78% | 12 of 20 | 6 | 81 s |
| Claude Duet | 79 | 71–86 | 71% | 13 of 20 | 6 | 43 s |
| Instinct | 76 | 67–84 | 75% | 5 of 20 | 12 | 64 s |
| Grok Bot | 73 | 64–82 | 71% | 8 of 20 | 12 | 29 s\* |
| Ask Maps (Google Maps) | 49 | 36–61 | 61% | 12 of 20 | 30 | 8 s |

＊Grok Bot 的用时来自 53 个计时答案。

每道题的首次回答，答对得 1 分，小错误得 0.75 分，部分正确得 0.25 分，不作答得 0 分，答错得 −1 分。因此，答错的代价比不作答更大。

## 我们的发现

- **Dots 领先。**它得了 92 分，在 95% 置信水平下领先于其他所有助手，且没有答错的答案。
- **四款助手不相上下。**Muse、Claude Duet、Instinct 和 Grok Bot 均在彼此的误差范围之内。
- **Ask Maps 最快，也最不准确。**它的中位回答时间为 8 秒，150 道题中答错了 30 道。
- **答案在多次提问间会变化。**我们把 20 道题各问了三遍。Dots 在 17 道题上三次全对，Instinct 仅 5 道。
- **已关门的地方仍会被推荐。**12 个答案把人引向了公开来源显示已经关门、搬迁或改名的地方。

## 问题

五类请求：查找附近的地点（54 道）、地点详情（41 道）、规划路线或时间（33 道）、预订与联系方式（11 道）、与朋友分享（11 道）。46 道用该城市当地语言写成。多数题指定了 2026 年 11 月 15–21 日之间的某日某时，因此每个答案都可以对照当时的实际情况核对。

一个来自墨西哥城的例子：「距离独立天使纪念柱（Ángel de la Independencia）最近、且在 11 月 17 日周二晚上 10:30 仍在营业的 Sanborns 是哪一家？」答案要点是没有一家符合：天使纪念柱附近的门店晚上 10 点就关门了。

## 我们如何判定什么是真实的

每道题的答案要点都注明了来源，优先级依次为：地点自家网站与公告、公交运营方的时刻表、地点没有自家页面时用其 Google Maps 列表，然后是 OpenStreetMap、官方登记信息与注明日期的新闻报道。来源不一致时，以地点自家页面为准。每道题的答案要点都独立起草了两次。

Claude Opus 5.5 对照答案要点为每个答案评分。作为交叉核对，OpenAI 的 gpt-6.1-sol 在不知道评分的情况下重新评了 60 个答案，其中 48 个一致。

## 局限

这只是一次运行，时间为 2026 年 11 月，助手还会变化。答案要点只在题目所指的那一周内成立。评分者是 Claude 模型，而其中一款助手 Claude Duet 正是基于 Claude 构建的。27 道题的答案要点引用了 Google Maps；去掉这些题，Dots 仍然第一，Ask Maps 仍然垫底。

## 数据

全部 150 道题、答案要点、来源与评分均已在 GitHub 以 CC BY 4.0 公开，并附有重算分数的脚本：[github.com/voygr-tech/placebench](https://github.com/voygr-tech/placebench)。含图表的完整报告见：[voygr.tech/placebench](https://voygr.tech/placebench/)。

如果你在开发一款回答地点问题的助手或智能体，希望用同样的问题对它进行测试，[请联系我们](https://voygr.tech/#contacts)。
