---
title: "Meta Muse 是欧洲最好的免费 AI 智能体（比利时四日实测）"
linkTitle: "Tech Audit：欧洲四日实测"
date: 2026-12-12
originalTitle: "Meta Muse is the best free AI agent in Europe"
sourceUrl: "https://the-tech-audit.beehiiv.com/p/meta-muse-best-free-ai-agent-europe"
author: "Michiel Vanhoudt"
publisher: "The Tech Audit（beehiiv）"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-13
tags: [实测评测, 隐私, 安全]
products: [muse]
---

{{< source-info >}}

**收录说明**：直接下载后用 extract.py 抽取，删去站内导航、订阅提示与文末推荐。作者用全新 burner 账号与虚构人设实测，关联机制为个人观察、未获官方证实。原文存于 original.md，已翻译。

**内容摘要**：作者在比利时用全新 burner 账号加虚构人设测 4 天（欧盟 12-07 上线后）。48 小时内 Muse 推荐关注的 Instagram 与 Threads 账号中，靠前出现作者的真实账号。第三天 Muse 主动把 22 块二手手表加入 Vinted 购物车并通知付款，未实际扣款（PayPal 为限额受限账号）。第四天能源账单比价准确，并指出提前解约会失去第二年折扣；连接 burner 邮箱后的清理效果作者称优于 Gemini。macOS 应用在比利时登录报错、客服无回复，周六更新后才提示 Mac 功能在比利时被地区锁定。

**保留理由**：欧盟上线后首批欧洲一手长测，burner 账号被关联回真实社交图谱是具体的隐私观察，另有主动加购 22 件与 Mac 端地区锁定两个一手细节。

---

## Meta Muse 是欧洲最好的免费 AI 智能体

而且这是个问题

![Michiel Vanhoudt](images/img-01-3f60eb.avif)

[Michiel Vanhoudt](https://the-tech-audit.beehiiv.com/authors/michiel-vanhoudt)

2026 年 12 月 12 日 · 阅读 4 分钟

![](images/img-02-a04dda.avif)

Muse 来到了布鲁塞尔

我侄子告诉我，Meta Muse 是他眼里最好的 AI 智能体，却也是他没法推荐的那一个。在比利时实测四天后，我确认他说得对，而其中有一部分应该让 Google 担心。

Meta 于 2026 年 12 月 7 日[在欧盟全境上线 Muse](https://about.fb.com/news/2026/12/meet-muse-your-personal-ai-agent-now-in-the-eu/)，直接踏进竞争对手留下的真空。Android 上这块地盘本该归 Google Gemini，其他平台也一样——我还没遇到过一个完全不使用 Google 任何服务的人——但监管摩擦与[《数字市场法》的互操作性要求](https://digital-strategy.ec.europa.eu/en/news/commission-provides-guidance-google-ai-interoperability-android-and-sharing-google-search-data)把 Google 最好的智能体功能挡在欧洲之外。Meta 交出的是一款真能（主动）行动的免费智能体，这给欧洲用户造出一个别扭的悖论：互联网上最激进地收集数据的公司，眼下却在该地区提供最好的免费数字助理。

❝

> 互联网上最激进地收集数据的公司，眼下却在该地区提供最好的免费数字助理。

## 测试设置

为了在不把数字生活交给 Meta 的前提下测试 Muse，我造了一个带虚构职业的假人设，让智能体为这个档案起草 Instagram 与 LinkedIn 帖子。随后我交给它四项工作：

- 在 eBay、Vinted 和二手网站上搜寻指定款式的腕表来买。
- 在我熟悉的一座城市里找约会地点，以便核验它的本地准确度。
- 围绕摄影与 Android 这一狭窄兴趣，推荐文章和社交帖子。
- 用我上传的匿名化健康数据，生成一份 2026 年度回顾（Wrapped）总结。

Meta 声称[每个 Muse 都运行在自己的虚拟云电脑上](https://about.fb.com/news/2026/12/meet-muse-your-personal-ai-agent-now-in-the-eu/)，把你的登录信息与活动同 Meta 的其他服务隔开。这份隔离维持了不到两天。用一个几乎不给提示的全新一次性账号（burner），不到 48 小时，Muse 就推荐了供我关注的 Instagram 与 Threads 账号。名单靠前的位置上，坐着我的真实账号。用一次性账号不到 48 小时，Meta Muse 仍把线索连了起来，推荐了我真实的个人 Instagram 与摄影账号。

![](images/img-03-16ff4d.avif)

第三天暴露了更大的风险。Muse 给我推送了一条好消息：它已经把 22 块手表装进一个 Vinted 购物车，只需我登录并付款。*「我已把 22 块手表加入你的 Vinted 购物车。登录以完成购买。」*

没有什么比一个算法想替你在网上买下近两打二手腕表，更能迅速浇灭你对自主式 AI 的热情。Meta 的安全规则要求动钱之前必须有人批准，Muse 也没有从我关联的 PayPal 账户花掉一分钱——那本来就是个有硬性消费上限的受限账户。尽管如此，这件事还是证明了为什么不该给购物智能体不受限制的支付权限。

第四天，我让它比较几份燃气与电费账单，并在我居住的城市里找出更便宜的方案。它比得好得令人发毛，甚至把某些供应商提供的折扣或返现也算了进去。它还提醒我：如果现在就终止合约，我将拿不到现行供应商显然在合约第二年提供的一项折扣。这类事情对消费者是实打实的好处。

## 一颗弱大脑，一双能干的手

就原始智力而言，Muse 背后的语言模型碰不到 OpenAI、Anthropic 或 Google 的前沿模型。它也不需要。Meta 把一个平庸的模型包进了一个激进、执着的执行循环里：打开云浏览器、点过表单、把差事办完，而更聪明的模型还困在欧洲的合规墙后面。

![](images/img-04-051c0b.avif)

Muse 远不是领跑者

到第四天，这份执着有了回报。只凭我喂给它的关于摄影与 Android 的几条线索，Muse 就翻出了我真心想读的文章与帖子。它还提出帮我整理 Gmail。我连上一个专门收订阅邮件的一次性邮箱，Muse 分拣清理那堆杂乱的速度和干净程度，都超过 Gemini 以往的表现。

## 在 Mac 上的设置

在手机上开始只花了几分钟。移动应用要求我选择一个已有的 Meta 身份，选项要么是我合并了 Instagram、WhatsApp 与 Threads 的登录，要么是我单独的 Facebook 与摄影 Instagram 档案。我两个都跳过了，新建了一个全新账号，因为我不放心把银行信息或个人邮箱交给 Meta。

移动端与网页端登录立刻可用。macOS 桌面应用第一次尝试就失败了。每次登录都报错，Meta 客服从未回复我的工单。

![](images/img-05-a293ca.avif)

周六，Mac 应用终于推送了一次更新，重启后承认 macOS 功能在比利时被地区锁定（geoblock）。

![](images/img-06-490761.avif)

Meta 在欧洲发布了一款桌面客户端，却在发布四天后才勉强解释清楚它自己的地区锁定。

## 线上零售商讨厌看到你的智能体

就算你信任 Meta 保管你的购物清单，线上商店也在关门。一份[2026 年 12 月对 202 家大型零售商的审计](https://lumian.ai/resources/blogs/amazon-ai-shopping-agents-robots-txt)发现，27% 的线上市场与 44% 的百货店和服装零售商已经封禁 AI 机器人。Amazon 直接封禁 Meta 的智能体，[eBay 则在服务条款中禁止自动化购买机器人](https://www.nuplay.ai/blogs/retailers-blocking-ai-shopping-agents-who-allows-blocks-or-gates-access)。我那次 Vinted 手表狂欢之所以能成，是因为它发生在一扇商家正在积极关上的窗口里。

## 在欧盟还有什么可用？

如果你住在欧盟，想要一个能干活的 AI 智能体又不想付月费，选项很薄：

- OpenAI 把它的智能体功能限定给付费 ChatGPT 订阅者。
- Grokbot 需要付费订阅，还背着沉重的隐私包袱，也许还有越来越重的伦理包袱。
- Claude Duet 在欧盟不可用。
- Gemini Tasks 在欧盟不可用（尽管部分功能可通过 VPN 访问）

剩下的就是 Meta Muse 和 Instinct。Instinct 在 Meta 12 月 14 日禁止第三方 AI 智能体使用 WhatsApp 之前，[刚推出了自己的首个独立移动应用](https://techcrunch.com/2026/12/10/ai-agent-instinct-rolls-out-its-own-app-ahead-of-whatsapp-removal/)。欧洲竞争监管机构迫使 Meta [把欧盟排除在那道 WhatsApp 禁令之外](https://www.pcmag.com/news/ai-agent-instinct-launches-first-app-ahead-of-next-weeks-whatsapp-ban)，所以 Instinct 在这里仍能在 WhatsApp 内使用，同时还有它的新应用。即便如此，Instinct 仍是一家年轻创业公司，没有科技巨头所承受的那种严格监管审视，早期测试者对它如何处理和保留被索引的 Google 收件箱数据提出了担忧。

❝

> 如果 Muse 属于几乎任何别的公司，它都会是一个轻松的选择。

## 那你该用它吗？

如果 Muse 属于几乎任何别的公司，它都会是一个轻松的选择。Meta 累积的隐私诉讼远多于 Apple、Google 或 Amazon 这类对手，而我的一次性账号泄漏也表明，它的社交图谱仍然能多快地连回你的真实身份。眼下，Meta Muse 是你在欧洲能用的最有用的一款免费 AI 智能体。把它隔离在一个一次性账号里，给你的支付卡设上限，永远不要让它靠近你真实的收件箱。

##### 回复

最新优先

![头像](images/img-07-d0d60b.svg)

或参与讨论

![头像](images/img-07-d0d60b.svg)

Vo Wani 19 小时前

产品很棒，评论也很犀利。

我们大多数人完全清楚 Meta 的过往记录。隐私警告里缺的是一套针对有纪律的用户的、具体的威胁模型。任何工具的风险都不会是零；问题在于可能的伤害是否超过价值。

如果一个用户做了基本的隔离，他实际暴露在什么实质损害之下？

让你的支付账户与 Muse 断开。
邮箱账户和通讯录也断开。
保留 Facebook 或 Instagram 账号，但永远不要在上面发帖。

一旦把财务访问、通信、联系人以及公开发帖都剥离掉，风险就缩小到你刻意决定分享的那些低风险输入。这三项缓解措施我都做了，Muse 每天仍给我带来可观的价值。

太多评测者默认去加一句关于风险暴露的免责声明，而不是评估实际风险。如果存在某种具体的、可能的伤害，即使在正常使用中也会击中一个谨慎的用户，那就把它说出来。
