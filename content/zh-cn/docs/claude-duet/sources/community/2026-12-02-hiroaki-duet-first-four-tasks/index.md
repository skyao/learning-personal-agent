---
title: "第一次用 Claude Duet：交出 4 个任务，4 分钟后全部返回"
linkTitle: "首次试用：四任务四分钟"
date: 2026-12-02
originalTitle: "初めてのClaude Duet。タスクを4つ渡したら、4分で全部返ってきた"
sourceUrl: "https://note.com/major_elk2890/n/nbc4f1db6b567"
author: "Hiroaki"
publisher: "note.com"
language: ja
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-05
tags: [实测评测, 持续执行]
products: [claude-duet]
---

{{< source-info >}}

**收录说明**：直接下载后抽取；原文照录，删去作者头像卡片、文末致谢与话题标签，唯一的一级标题按规则降为普通文本；8 张配图已下载到本目录 images/。作者在日本用 Android 应用首次使用 Duet；文末说明本文草稿由 Duet 代写。原文全文存于本目录的 original.md，网站上不显示。

**内容摘要**：作者 12 月 2 日在日本首次使用 Claude Duet（Android 应用），Duet 先根据已连接的 Google Drive 与日历给出对作者工作方式的判断，并列出三项建议任务。作者加上自拟的一项，共交出四项任务（Gemini API 预算提醒核查、自研 AI 集成系统 C4 的改进方案、Cloudflare Pages 与 Vercel 对比文章收尾、今日汇总页制作），18:14 交出后四项结果分别于 18:15 至 18:18 返回，四项任务并行推进、进度在 Tasks 标签页逐行显示。任务执行中，Duet 在登录 note、进入下一任务等关键步骤前会停下征求确认；作者另记下两点注意：研究预览阶段功能可能变化，晨间汇总等后台工作同样计入用量额度。作者认为使用直观迅速，像是现有 Claude 聊天功能的升级版；文末说明本文草稿亦由 Duet 代写。

**保留理由**：已收资料中第二份日文一手实测，也是首份记录 Duet 多任务并行推进与逐项返回时间的首次使用记录；四项任务在 4 分钟内并行完成、关键步骤前停下确认的观察，在已收资料中没有同类记录。

---

[![头图](images/img-01-d2b83d.webp)](https://assets.st-note.com/production/uploads/images/343813058/rectangle_large_type_2_303634b7c0abc7a206279b0ed1654c38.png?width=1200)

第一次用 Claude Duet。交出 4 个任务，4 分钟后全部返回

傍晚交出 4 个任务，4 分钟后全部结果都回来了。这是 2026 年 12 月 2 日，第一次使用 Claude Duet 当天的记录。

Claude Duet 是可以用消息向 Claude 交代工作的 Anthropic 应用。2026 年 10 月 21 日作为研究预览版（试用公开版）上线，面向 Pro、Max、Ultra 套餐。日本也能用（12 月 2 日在官方帮助中确认）。在我的聊天里，我把 Claude 叫做「クロ」（译注：日文「クロ」意为「黑」，为作者对 Claude 的称呼）。

---

## 安装 Claude Duet 应用

Claude Duet 是与 Claude 不同的专用应用（iPhone、Android）。Android 的话从 Google Play 下载。

[![图片](images/img-02-6517e9.webp)](https://assets.st-note.com/img/1796209933-RU7XOH3Z60uNIaswhqln9SFd.png?width=1200)

主屏幕。Claude 与 Claude Duet 是不同的应用

打开后，首先是这个画面。

[![图片](images/img-03-6ad030.webp)](https://assets.st-note.com/img/1796209947-rGtly3NAdmpzhHcsPDwMObgK.png?width=1200)

最初的画面。带有「研究预览版」的标识

说明是「向 Claude 发送消息交代任务后，关于下一步会收到回电」。用 Claude 账号登录即可开始。

## 最初收到的「我的判断」与建议

[![图片](images/img-04-06118b.webp)](https://assets.st-note.com/img/1796209961-DnOqPhGIMXFkjVSY5pRLKEvH.png?width=1200)

「我的判断」与三项建议的卡片

最先收到的是クロ对我的分析。

> 我认为你的做事方式是手很快、但确认环节绝不马虎。

这是从已连接的 Google Drive 与日历中读取的，附有依据链接。接着，并排出现了三项任务建议。

- 确认 Gemini API 的预算提醒
- 提出自研 AI 集成机制（C4）的改进方案
- 完成 Cloudflare Pages 与 Vercel 的对比文章

这些都是我一直惦记的事。在此基础上，我又加了一项「制作今日汇总页（Daily todo）」，一共交代了四项。

## 交出 4 项，同时推进

[![图片](images/img-05-5b65d4.webp)](https://assets.st-note.com/img/1796209974-Ym2qpw1PEgZhD9aoW6ct7rul.png?width=1200)

18 点 14 分交出，结果返回的时间如下。

- **预算提醒**：18 点 15 分
- **Daily todo**：18 点 16 分
- **C4 改进方案**：18 点 16 分
- **对比文章**：18 点 18 分

[![图片](images/img-06-f4b707.webp)](https://assets.st-note.com/img/1796209985-KcP8heugftQUO9V3bTwINCy1.png?width=1200)

任务标签页。现在进行的工作逐行显示

四项分别同步推进，在任务标签页中可以看到各自的进度逐行显示。聊天里收到的只是摘要，详细内容在各自的任务页面中。

## 关键之处会停下来询问

[![图片](images/img-07-8d9931.webp)](https://assets.st-note.com/img/1796209997-mMVF0KUjBCtuneSG5I6Ez2xL.png?width=1200)

工作很快，但在登录 note、进入下一项工作之前会问一句「可以吗？」。官方帮助中也有说明，发送、支付、签署、删除之前会先询问的设计。

有两点需要注意。一是研究预览版，功能可能会变化；二是晨间汇总等后台工作，同样计入使用上限。

## 使用感受

凭直觉就能顺畅使用。回复也很快。感觉上，像是至今为止的 Claude 应用聊天功能的上位版本。

## 总结

[![图片](images/img-08-65e13f.webp)](https://assets.st-note.com/img/1796210010-3nHIMrcv7YQtsGdWyqk5hjZE.png?width=1200)

Claude Duet 不是回答问题的 AI，而是**接收工作的同事**。它会找到要做的事，同时推进，并在关键之处询问。

细小的确认事项，我已经是交给它处理的那一派了。顺便一提，本文的草稿也是请 Claude Duet 写的。

你会最先把什么交给它呢？
