---
title: "深入解析 Grok Bot 1.0：Lauren Tan 与 Matt Palmer 谈话"
linkTitle: "深挖 Grok Bot 1.0"
date: 2026-12-03
originalTitle: "Deep Dive on Grok Bot 1.0 — Lauren Tan & Matt Palmer, SpaceXSI"
sourceUrl: "https://latent.space/p/deep_dive_on_grok_bot_1_0_lauren_tan_matt_palmer_spacexsi/"
author: "Latent Space"
publisher: "Latent Space"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-04
dateNote: "日期取页面元数据 datePublished（2026-12-03T20:16:07-08:00，美东同日 23:16）"
tags: [发布, 持续执行]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：Latent Space 播客节目页，2026-12-03 发布，音频 63 分钟；直接下载页面刊登的节目说明全文存档，删去了赞助广告段落与赞助致谢行。页面另链有完整文字稿（VTT）与 YouTube 标注视频，未一并存档。原文全文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：Latent Space 在 AI Engineer CODE 活动上采访了 Grok Bot 工程负责人 Lauren Tan 与团队成员 Matt Palmer，深挖 Grok Bot 1.0。Palmer 入职 Cursor 时给自己定了一个小挑战：不问经理 Lee Robinson，而是让早期 Grok Bot 接入团队知识库来回答本该问同事的问题，结果 Slack 里已有大量答案。Tan 举例说，Bot 可以列席会议、捕捉与某人工作相关的想法并带回来；Palmer 则展示了一个 Bot 在 X 上收集反馈、交给另一个 Bot 再触发 Cursor Projects 云端编码智能体的接力。两人还谈到技能写法（先复述任务再动手）、用 SkillOpt 优化技能、盲测比较与评分标准、专属计算机对常驻智能体的意义，以及 Tan 的团队 10 月合并约 11,000 个 PR、其中新功能不到五分之一。节目 63 分钟，附会议演示的标注视频与 Tan 演讲中的原始图表链接。

**保留理由**：Grok Bot 核心团队成员的一手长篇访谈，包含会议 Bot、双 Bot 接力、技能评估方法等已收文档与公告中没有的细节；与 11 月 YC Lightcone 核心团队访谈同类。

---

当 [Matt Palmer（@mattyp）](https://x.com/mattyp) 加入 Cursor 时，他给自己定了一个小小的入职挑战：不去 Slack 上问新经理 Lee Robinson，他能学到多少？他让早期 Grok Bot 接入团队的知识库，开始向它提问那些他本来会问同事的问题。令人惊讶的是，大量答案原来已经在 Slack 里了。

这是进入本期节目最容易的切入点。更有意思的问题是：同一个 bot 加入你和同事的 Slack 对话串、参加会议、然后还能接手后续工作时，会发生什么。我们在 AI Engineer CODE 活动上与 Matt 和 [Lauren Tan（@poteto）](https://x.com/poteto) 坐下来聊了聊，看看他们在 [Grok Bot 1.0](https://grok.com/news/grok-bot-1-0) 中把这个想法推进到了什么程度。

如果可以观看，[请在 YouTube 上看这段标注视频](https://youtu.be/wyM8cSv85hk)，其中有会议演示、Matt 的更新日志片段，以及 Lauren 演讲中的原始图表。

**bot 在会议中有了一席之地**

Lauren 举了一个客户端工程（client engineering，译注：原文为 "client engineering"，此处按「客户端工程」理解）的例子。假设她正在做性能方面的工作，错过了一场有人提出提速方案的会议。列席这通电话的 bot 可以捕捉到这个想法，认出它为何与她的工作相关，再把它带回来给她。最后这一步正是会议演示值得一看的原因。一旦你知道一个人在做什么，你就有了在 45 分钟的会议里留意某一句话的理由。

Matt 又进了一步：一个 bot 可以在 X 上寻找反馈，再交给第二个 bot，由后者启动 Cursor Projects 中的云端编码智能体。这次交接之所以重要，是因为 bot 可以从回答问题进而在团队已在使用的工具里分派一项工作。

**11,000 个拉取请求（pull request）能做什么？**

Lauren 的团队 10 月合并了约 11,000 个 PR。她估计其中不到五分之一用于新功能，大部分工作投入了缺陷修复、打磨、可靠性和速度。她的 [CODE 演讲](https://youtu.be/O_zcc6Xl12g?t=812)在展示数量的同时也展示了回滚率与应用性能指标。在仅凭 PR 数量感到兴奋之前，我想先看到这些数字。

**本期内容**

- 一个月合并 11,000 个 PR 及其背后的回滚率
- bot 加入你的 Slack 对话串或团队通话后能做什么
- 技能为何应在动手前先复述任务
- 盲测比较与智能体技能评分标准
- 模型越来越强之后，编排框架（harness）还负责什么
- 专属计算机给常驻智能体带来什么
- 真实工作流如何变成 Grok Bot 更新日志视频

[Grok Bot 1.0](https://grok.com/news/grok-bot-1-0) · [Lauren 的 AI Engineer CODE 演讲](https://youtu.be/O_zcc6Xl12g) · [Matt 与 Sarah 谈开发者视频](https://dx.tips/video)

0:00 冷开场  
0:20 Grok Bot 通往 1.0 之路  
4:30 认识 Lauren Tan 与 Matt Palmer  
7:20 Slack 中的团队 Bot  
11:32 Grok Bot 更新日志  
13:57 bot 加入通话  
15:27 11,000 个拉取请求与回滚率  
17:22 让技能复述任务  
24:20 用 SkillOpt 优化技能  
26:56 盲测比较与技能评估  
31:32 编排框架负责什么  
34:25 两个 bot 与一个拉取请求  
44:00 拥有自己计算机的 bot  
58:08 在 Dune 上重建 Cursor  
1:01:10 反馈如何传达给团队
