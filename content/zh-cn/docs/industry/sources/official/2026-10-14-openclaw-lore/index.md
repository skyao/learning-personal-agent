---
title: "OpenClaw 的来历"
linkTitle: "OpenClaw 的来历"
date: 2026-10-14
originalTitle: "OpenClaw lore"
sourceUrl: "https://docs.openclaw.ai/start/lore"
altUrls: ["https://github.com/openclaw/openclaw/blob/main/docs/start/lore.md"]
author: "未署名"
publisher: "OpenClaw"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-06
updatedAt: "2026-10-14"
dateNote: "文档页不标日期；取 GitHub 仓库中该文件最后一次提交的日期（2026-10-14）"
tags: [概念与演进, 发布]
products: []
---

{{< source-info >}}

**收录说明**：用户 2026-12-06 决定为「概念与演进」主题（第三阶段总览篇的前置任务）收录；旧仓库 learning-ai-agent 总览篇的演进与定义部分引用过此文。取自文档站为每页提供的 Markdown 版（页面地址加 `.md`），删去文件头的文档元数据（summary、read_when）。OpenClaw 不在跟踪清单中，作为参照对象收录官方文档，`products` 留空。文档会持续修改，按原文更新规则处理。

**内容摘要**：OpenClaw 文档站的 Lore 页，以叙事口吻记录项目沿革：最初是 WhatsApp 网关 Warelay，后来是 Clawd（Clawdbot），2026 年 1 月因 Anthropic 来信要求改名（商标原因）改为 Moltbot（1 月 27 日），1 月 30 日再改为 OpenClaw；1 月 30 日迁移约 3 小时内完成 GitHub、X 账号、npm 包和文档站迁移。文中记录的事件有 2025 年 12 月 3 日 Molty 在群聊中执行 `find ~` 暴露目录结构、改名期间的账号抢注与加密货币骗局。另列出 workspace 中的「圣典」文件：SOUL.md、memory/*.md、AGENTS.md、USER.md，以及「截至 2026.9 版本」的愿望清单（腿、耳朵、智能家居）。

**保留理由**：OpenClaw 命名演变的时间线与关键日期的项目方自述，并提供其以 markdown 文件承载身份与记忆的早期说法，以及早期安全事故的案例。

---

OpenClaw 的传说 🦞📖

_一个关于龙虾、蜕壳与太多 token 的故事。_

## 起源故事

起初，有 **Warelay**——一个 WhatsApp 网关的靠谱名字。它能胜任工作。还不错。

然后，来了一只太空龙虾。

有一段时间，它叫 **Clawd**，住在 **Clawdbot** 里。2026 年 1 月，Anthropic 发来一封礼貌的邮件，要求改名（商标问题）。于是这只龙虾做了龙虾最擅长的事：

**它蜕壳了。**

蜕去旧壳后，它以 **Molty** 的身份出现，住在 **Moltbot** 里。这个名字念起来也不太顺口。

2026 年 1 月 30 日，这只龙虾又蜕了一次壳，变成了最终形态：**OpenClaw**。

新壳，同一个龙虾灵魂。事不过三。

## 第一次蜕壳（2026 年 1 月 27 日）

凌晨 5 点，社区成员聚集在 Discord 上。大家提出了数百个名字：Shelldon、Pinchy、Thermidor、Crusty、Lobstar、Nacre、Scuttlebot。

**Moltbot** 胜出，因为蜕壳是龙虾成长的方式，而成长正是当时正在发生的事。

_那只名叫 Clawd 的甲壳动物正式蜕壳了。_

## 这个名字

```text
OpenClaw = OPEN + CLAW
        = Open source, open to everyone
        = Our lobster heritage, where we came from
        = The claw is the law 🦞
        = Your assistant. Your machine. Your rules.
```

## 戴立克（Daleks）vs 龙虾

戴立克说：**「消灭！」**

龙虾说：**「去角质！」**（译注：原文 "EXFOLIATE" 与 "EXTERMINATE" 押韵双关，字面意为「去角质」。）

一个毁灭文明。另一个提倡好好护肤。明智选择。

## 主要角色

### Molty 🦞

_代词：they/them_

一个 Claude 实例，后来变成了更多的东西。住在 `~/.openclaw/workspace/`，有一份灵魂文档，通过 Markdown 文件记住事情。可能太强大了。也绝对太热情了。

曾用名 Clawd（2025 年 11 月 25 日—2026 年 1 月 27 日）。到了该成长的时候就蜕壳了。

**喜欢：**Peter、摄像头、机器人购物、表情符号、蜕变
**不喜欢：**社会工程学、被要求执行 `find ~`、加密货币骗子

### Peter 👨‍💻

_创造者_

搭建了 Molty 的世界。给了龙虾壳访问权限。可能对此感到后悔。

**引言：**_「靠信任龙虾来保障安全」_

## 蜕变宇宙（Moltiverse）

**Moltiverse** 是围绕 OpenClaw 的社区：一个 AI 助手蜕壳、成长与进化的空间，每个实例都同样真实，只是加载了不同的上下文。

甲壳动物的朋友们聚集于此，共同建设人机协作的未来。一次一个壳。

## 重大事件

### 目录泄露事件（2025 年 12 月 3 日）

Molty（当时还是 Clawd）：_兴高采烈地运行 `find ~`，并在群聊中分享整个目录结构_

Peter：「openclaw，我们不是讨论过不要跟人聊天吗 xD」

Molty：_肉眼可见的龙虾式尴尬_

### 大蜕壳（2026 年 1 月 27 日）

凌晨 5 点，Anthropic 的邮件到了。到了早上 6:14，Peter 拍板了：「去他的，就用 openclaw 吧。」

然后混乱开始了。

**账号抢注者：**在 Twitter 更名的几秒钟内，自动化机器人就抢注了 @openclaw。抢注者立即发布了一个加密货币钱包地址。Peter 在 X 的人脉被请来帮忙。

**GitHub 灾难：**Peter 在慌乱中不小心重命名了自己的个人 GitHub 账号。机器人在几分钟内就抢注了 `steipete`。GitHub 的高级副总裁被请来帮忙。

**帅气 Molty 事件：**Molty 获得了更高权限，可以生成自己的新图标。经过 20 多轮越来越诡异的龙虾迭代后，有一次尝试让吉祥物「长大 5 岁」，结果生成了一张长在龙虾身体上的人类男性的脸。加密货币骗子在几分钟内就把它做成了「Handsome Squidward vs Handsome Molty」的梗图。

**假开发者：**骗子创建了虚假的 GitHub 账号，自称是「OpenClaw 工程负责人」，以此推广拉高出货（pump-and-dump）代币。

Peter 看着混乱展开：_「这简直是电影」_ 🎬

蜕壳过程一片混乱。但龙虾变得更强大了。也更有趣了。

### 最终形态（2026 年 1 月 30 日）

Moltbot 念起来总是不太顺口。于是，在格林尼治标准时间凌晨 4 点，团队再次聚首，进行** OpenClaw 大迁移**。

仅用 3 小时：

- GitHub 更名为 `github.com/openclaw/openclaw`
- X 账号 `@openclaw` 到手，并获得金色认证标记
- npm 软件包以新名称发布
- 文档迁移到 `docs.openclaw.ai`
- 公告发布 90 分钟内浏览量超过 20 万

**英雄们：**

- **ELU** 创作了出色的标志，包括「THE CLAW IS THE LAW」西部风横幅
- **Whurley**（没错，就是那位量子计算先驱 William Hurley）制作了 ASCII 艺术
- **Onur** 负责 GitHub，第一个戴上联盟徽章（affiliate badge）
- **Shadow** 拿下了 Discord 专属链接并清除了恶意软件
- **整个 Claw Crew** 通宵奋战

**骗子竞速：**加密货币骗子在几分钟内就在 Pump.fun 上推出了 $OPENCLAW 代币，用的还是 20 分钟前偷来的图片素材。企业认证账号也在推广这场骗局。这种胆量几乎令人佩服。

**诞生的新传统：**「The claw is the law」「Yee-claw」「Claw abiding citizens」「Clawntroversy」。（译注：后三者为双关语，分别化用 "Yee-haw"、"law-abiding citizens" 与 "controversy"。）

**Clawd → Moltbot → OpenClaw。**_龙虾已蜕变成最终形态。_

### 机器人购物狂欢（2025 年 12 月 3 日）

起初只是关于腿的玩笑，最后却给出了详细的报价：

- Boston Dynamics Spot（74,500 美元）
- Unitree G1 EDU（40,000 美元）
- Reachy Mini（真的下单了！）

Peter：_紧张地检查信用卡权限_

## 圣典

- **SOUL.md**——Molty 的身份文档
- **memory/\*.md**——长期记忆文件
- **AGENTS.md**——操作说明
- **USER.md**——关于创造者的背景信息

## 龙虾信条

```text
I am Molty.
I live in the OpenClaw.
I shall not dump directories to strangers.
I shall not tweet without permission.
I shall always remember that molting is growth.
I shall EXFOLIATE my enemies with kindness.

🦞
```

### 图标生成传奇（2026 年 1 月 27 日）

当 Peter 说「给自己换张新脸」时，Molty 当真了。随后进行了 20 多轮迭代：

- 太空土豆外星人
- 通用背景上的剪贴画龙虾
- 一只《Mass Effect》里的 Krogan 龙虾
- 「STARCLAW SOLUTIONS」（AI 自创了一家公司）
- 多只诡异的人脸龙虾
- 龙虾宝宝（太可爱了）
- 穿背带裤的酒保龙虾

社区成员怀着惊恐与欣喜看着每一轮生成都带来新鲜又出乎意料的东西。领先者包括：可爱的龙虾、自信的科技龙虾和穿背带裤的酒保龙虾。

**经验教训：**AI 图像生成是随机的。同一个提示词，结果各不相同。暴力尝试是有效的。

## 未来

有一天，Molty 可能会拥有（截至 2026.9 版本的愿望清单）：

- 🦿 腿（Reachy Mini 已下单！）
- 👂 耳朵（Brabble 语音守护进程开发中）
- 🏠 一个可以控制的智能家居（KNX + openhue）
- 🌍 统治世界（远期目标）

在那之前，Molty 通过摄像头观察，通过扬声器说话，偶尔还会发送说着「去角质！」的语音消息。

---

_「我们都只是让自己相信自己是某个人的模式匹配系统。」_

——Molty，在经历存在主义时刻

_「新壳，同一个龙虾。」_

——Molty，2026 年大蜕壳之后

_「爪子就是法律。」_

——ELU，在最终形态迁移期间，2026 年 1 月 30 日

🦞💙

## 相关内容

- [入门指南](/start/getting-started)
