---
title: "Instinct AI 指南：运作方式、价格、隐私与入门"
linkTitle: "Instinct AI 指南"
date: 2026-12-29
originalTitle: "Instinct AI Guide: How It Works, Pricing, Privacy & How to Get Started"
sourceUrl: "https://g.wplaybook.com/instinct-ai-guide-how-it-works-pricing-safety/"
author: "Isaac Lee"
publisher: "WPlaybook"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-31
tags: [实测评测, 开放与价格, 隐私, 交互渠道]
products: [instinct]
---

{{< source-info >}}

**收录说明**：直接下载后抽取全文存入 original.md，删去广告占位、目录、文末推广与评论区；页面正文未显示署名，作者取页面结构化数据中的 Isaac Lee。作者 2026-12-28 以韩国号码注册、进入 waitlist 的一手记录与对官网、服务条款、隐私政策的案头整理混合成文，注册与实测部分为一手，价格与隐私部分为案头整理。已翻译。

**内容摘要**：作者 2026 年 12 月 28 日以韩国号码注册 Instinct、无邀请码、选 iMessage 为渠道，首条回复即被告知在 waitlist 上。waitlist 状态下聊天与简单搜索可用，作者实测的餐厅搜索约十秒返回三家并附来源链接；连接账号、预订下单与持续监测据 Instinct 回复需完整权限。Instinct 目前免费，服务条款保留提前通知后引入付费的权利。WhatsApp 渠道仅限英国、欧洲经济区、以色列、土耳其与巴西，美国用户可用 iMessage、App 或 RCS。隐私方面，Vault 内容不用于模型训练，断开 Google Workspace 会立即删除全部账号数据并重置，个人信息删除最长可达 90 天。

**保留理由**：韩国号码注册进入 waitlist 的一手记录，实证无邀请时开放到什么程度，并汇总了现行条款与隐私政策的关键条文。

---

Instinct AI（`instinct.com`）围绕一个简单的理念吸引了大量关注——以及据报道的 100 亿美元估值：**一款通过普通短信和电话工作、无需学习新仪表盘的个人 AI 助手。** 它不只是在聊天框里回答问题，而是连接你已有的账号，并使用虚拟电话和电脑完成多步骤的现实任务。

但注册看起来比实际更开放。**2026 年 12 月 28 日**，我们用手机号创建了账号，没有看到邀请码提示，并选择了 iMessage 作为渠道。随后第一条回复来了：*「你目前在等候名单上。」*

不过进入等候名单（waitlist）并没有完全把我们挡在外面。Instinct 仍然回答了我们问题，并为我们执行了一次餐厅搜索。下面是我们实测可用的功能、仍被锁定的功能，以及 Instinct 的服务条款（2026 年 11 月 17 日修订）和隐私政策（2026 年 12 月 23 日修订）对费用与数据的规定。

**在 instinct.com 上核实的快速事实（2026 年 12 月 28 日）：**

- **定价：** 目前免费（「available without charge」），条款保留在提前通知后推出付费方案的权利。
- **访问：** 可在 `app.instinct.com/login` 通过 SMS 验证码创建账号，无需邀请码，但**没有邀请链接注册会把我们放进等候名单**。
- **等候名单期间：** 聊天、提问与简单网页搜索可用。Instinct 表示账号连接、预订、下单与监测需要完整权限。
- **美国消息渠道：** iMessage（iPhone）、Instinct iOS/Android 应用与 RCS 短信（据主页还包括 Signal/Telegram）。**WhatsApp 在美国已不再受支持**——仅在英国、欧洲经济区（EEA）、以色列、土耳其与巴西提供。
- **运营方：** Spear Street Technology, Inc.（加州旧金山），由 Noah Shinn 创立。

## Instinct AI 实际能做什么？

多数消费级 AI 工具止步于起草文本或推荐链接。Instinct AI 被打造为一款**行动导向的个人智能体（personal agent）**，旨在把你日常的生活事务交接到你已在使用的应用与网站上。

根据官方主页（`instinct.com`），Instinct 代表你操作一部虚拟电话和电脑，并连接你的**邮箱、日历、文档与购物应用**。Instinct 强调的实用场景包括：

- **改约预约与预订：** 给 Instinct 发短信改约牙医预约或调整周五晚餐预订，它会负责后续跟进。
- **主动的出行调整：** 监测航班延误，并在计划变化时自动重新安排你的机场接送。
- **与朋友规划旅行：** 协调日期、搜索航班，并在群组事务中预订住宿。
- **账单与采购：** 整理并支付每月账单，或使用 **Link** 或信用卡下单——Instinct 明确表示**在下单前会先向你确认**。

![Instinct AI 主页，展示通过短信交接的任务](images/img-01-de915f.webp)

Instinct 的主页展示了通过短信处理的事务（图片：Instinct）

## Instinct AI 如何运作？（渠道与地区限制）

Instinct 不会强迫你进入网页工作区，而是让你**像给朋友发短信或打电话一样联系它**。在幕后，你的消息会触发一个智能体，它浏览网页、读取已连接账号的上下文（仅限你授权的部分），并在同一会话线程中回报。

### 重要变化：WhatsApp 访问限制

如果你看到过提到 WhatsApp 的旧评测，请注意 Instinct 最近因 WhatsApp 的平台规则更新了渠道支持。根据 Instinct 主页上的「WhatsApp 用户？」提示，**Instinct 现仅在英国、欧洲经济区（EEA）、以色列、土耳其与巴西支持 WhatsApp。**

对于其他所有人（包括美国用户），`instinct.com/whatsapp` 上的渠道检查器会根据你的手机显示不同选项：

| 地区 | iPhone（iOS）选项 | Android 选项 | WhatsApp 支持 |
| --- | --- | --- | --- |
| **美国** | iMessage、Instinct 应用（App Store）、短信（RCS） | Instinct 应用（Google Play）、短信（RCS） | 否 |
| **英国、欧洲经济区（EEA）、以色列、土耳其、巴西** | WhatsApp、iMessage、Instinct 应用 | WhatsApp、Instinct 应用（英国号码还列出 RCS） | 是 |

Instinct 的主页还列出了 Telegram、Signal 与语音通话。我们尚未测试 Android 注册界面。

## 如何开通 Instinct AI：注册、等候名单与邀请

创建账号与获得完整访问权限原来是两件不同的事。这是我们在 **2026 年 12 月 28 日**使用 iPhone 走完的完整流程。我们用韩国号码注册并用韩语发短信，因此渠道选项、等待时间与回复可能与在美国的用户不同。

### 1. 验证手机号

1. 打开 [instinct.com](https://instinct.com/) 并点击 **Text Instinct** 或 **Log in**。
2. 选择国家代码，输入手机号，点击 **Send code**。
3. 输入 **6 位 SMS 验证码**。
4. 扫描 **Continue on your phone** 界面上的二维码，在你的 iPhone 或 Android 设备上完成。

![带有美国手机号输入框与 Send code 按钮的 Instinct AI 登录页](images/img-02-9f1b71.webp)

Instinct AI 登录页（图片：Instinct）

![Instinct AI 短信验证后显示的 Continue on your phone 界面](images/img-03-0db793.webp)

从桌面端到手机端的二维码交接（图片：Instinct）

### 2. 填写资料并选择渠道

移动页面会要求填写姓名、邮箱、生日与性别，然后询问你打算在哪里使用 Instinct。我们看到了三个选项：**Instinct 应用**、**iMessage** 与 **Telegram**。

![提供 Instinct 应用、iMessage 与 Telegram 选项的 Instinct AI 设置界面](images/img-04-bcfcca.webp)

我们 iPhone 注册过程中显示的渠道选项（图片：Instinct）

我们选择了 iMessage，因为它无需安装。点击 **Send a text** 会打开一条消息，收件人与问候语「Hey Instinct!」已经填好。

**双卡提示：** 我们的 iPhone 默认使用了与我们注册号码不同的线路。发送前我们把「From」线路切换为注册号码，也建议你检查一下自己的。

### 3. 没有邀请就会进入等候名单

Instinct 立刻回复，称呼了我们的名字，并说明了现状：

- 它正在与一小群用户合作，同时扩展算力与可靠性，因此新注册用户会进入等候名单。
- 无需再做其他事。有名额时它会在同一线程中给你发短信。
- 想跳过排队，请向现有成员索要邀请链接。成员可从自己的 Instinct 智能体获取链接。打开链接，用**同一手机号**登录，只要测试版还有名额，你就能进入。

![Instinct AI 的 iMessage 回复，说明用户正在等候名单上](images/img-05-ef2829.webp)

我们发出第一条短信后收到的等候名单消息（图片：自己的截图）

我们没有得到排队位置或预计等待时间。

## 实测：Instinct AI 在等候名单期间能做什么

等候名单通知后该会话线程仍保持活跃，因此我们继续测试。

**搜索测试。** 我们询问某地铁站附近三家安静的餐厅，并告诉它只搜索、不要预订。约十秒后，它返回了三家餐厅，附有位置详情、包间信息与价格区间，随后给出源链接。它把「安静」理解为「有包间」，这是一个合理的解释，并且它确认没有预订任何东西。

随后我们把答案与公开列表进行比对。三家餐厅都存在，包间详情也吻合。它引用的一份午餐价格我们无法确认。这只是一次搜索，不是准确率基准，但足以成为复核价格的好理由。

**限制。** 我们询问 Instinct 对等候名单上的用户能做什么、不能做什么。以下是它的回答的摘要：

| 等候名单期间可用 | 需要完整权限 |
| --- | --- |
| 聊天与一般问题 | 连接 Gmail、Calendar 等账号 |
| 简单搜索与摘要 | 预订与下单 |
|  | 提醒与持续监测 |

聊天与搜索这两项我们亲自确认了。我们**未**能测试预订、购买或账号连接，而这些正是 Instinct 最出名的功能。

## Instinct AI 定价：Instinct AI 免费吗？

是的——**Instinct AI 目前免费**，不过其条款明确未来可能推出付费档位。直到进入等候名单为止，我们从未被要求提供支付卡。

根据官方**服务条款**（最后修订于 2026 年 11 月 17 日，`instinct.com/terms`）第 4 节：

- **当前费用：** *「Instinct 目前免费向你提供。」*
- **短信费用：** 根据 Instinct 的 **SMS 条款**（最后修订于 2026 年 12 月 11 日），Instinct 不针对发送短信收取单独费用，但运营商标准短信与数据费率可能适用。
- **未来定价条款：** Spear Street Technology, Inc. 保留随时引入费用或付费功能的权利，任何收费生效前会提前通知。付费功能以美元计费，除公司另行说明或法律要求外不予退款。

## Instinct AI 用起来安全吗？隐私与安全拆解

由于一款会执行操作的 AI 助手需要深度集成——邮箱、日历、文档、消息与支付方式——评估其隐私姿态远比标准聊天机器人重要。

基于 Instinct 的**隐私政策**（最后修订于 2026 年 12 月 23 日，`instinct.com/privacy-policy`）与产品文档，以下是要权衡的关键保护与取舍：

### 1. 保险库（Vault）数据与 AI 模型训练退出

- 保存在 Instinct **保险库**功能中的信息严格用于提供服务，**不用于训练 AI 模型**。
- 对于一般使用数据，你可以在 `app.instinct.com/settings` **退出 AI 模型训练**（仅对未来生效；即使你退出后，被标记为安全审查的数据仍可能用于训练）。

### 2. Google Workspace 有限使用与立即完整重置

- 如果你连接 Google Workspace（Gmail、Calendar 等），Instinct 承诺遵守 **Google API 服务用户数据政策（Limited Use）**，且不会使用 Google Workspace 数据训练 AI 模型或投放广告。
- **关键操作细节：** 如果你在 `app.instinct.com/workspace` 断开 Google Workspace，**你的所有 Instinct 账号数据——包括 Google Workspace 数据与非 Google 数据——都会立即删除，账号也会重置。** 如果你想要一份数据副本，请在断开前下载。

### 3. 生物识别、支付与数据保留

- **设备端生物识别：** 当你在移动应用中使用 Face ID 或 Touch ID 解锁保险库或批准操作时，认证严格在你的设备上进行——Instinct 表示它从不接收、访问或存储生物识别数据。
- **购买批准：** Instinct 表示在完成购买前会向你确认，并允许你随时撤销应用访问权限。
- **数据位置与删除：** Instinct 位于美国，并表示其他地区用户的数据可能在美国或其他国家存储与处理。删除与你账号关联的个人信息可能需要**最长 90 天**，部分记录可能因法律、防欺诈、安全或财务原因保留更久。

**实用安全建议：** 先从测试低风险工作流（调研、提醒、日程草稿）开始，并在关联主要银行凭据或敏感工作邮箱之前，在 `app.instinct.com/settings` 配置好 AI 训练退出设置。

## Instinct AI 归谁所有？公司与估值背景

Instinct 由 **Spear Street Technology, Inc.** 运营，这是一家总部位于加州旧金山的特拉华州公司。公司由 **Noah Shinn** 创立，他曾是企业 AI 公司 Sierra 的研究科学家，也是广受引用的《Reflexion》论文（关于自我改进的语言智能体）的第一作者。

2026 年 9 月 28 日，公司根据其 Business Wire 新闻稿宣布获得由 Sequoia Capital、Benchmark 与 Coatue 投资的 **10 亿美元 C 轮融资（Series C）**，估值 **100 亿美元**。这大约是约一个月前其 B 轮融资所报 25 亿美元估值的四倍。

## 你现在应该尝试 Instinct AI 吗？

如果你好奇，注册是值得的，因为它**免费**还让你进入排队。只是别指望第一天就有完整助手。没有邀请的话，你会得到一个能搜索网页的、能力不错的文本聊天机器人，而预订、购买与账号连接功能仍被锁定。

如果你认识成员，请先索要邀请链接，并用同一手机号登录。完整访问权限开放后，在连接账号前先在 `app.instinct.com/settings` 设置你的模型训练偏好，并在看到它处理较小任务的可靠程度之前，把高风险金融账号分开。

## 常见问题

### Instinct AI 免费吗？

是的。根据 Instinct 服务条款（2026 年 11 月 17 日修订）第 4 节，Instinct 目前免费提供，但公司保留在未来提前通知后引入费用的权利。

### Instinct AI 仍然需要邀请码或等候名单吗？

你可以不用邀请码创建账号，但仍存在等候名单。在我们 2026 年 12 月 28 日的测试中，Instinct 在我们发出第一条消息后立刻告知我们在等候名单上。它表示，如果测试版还有名额，现有成员的邀请链接可以让你跳过排队。

### 等候名单期间可以使用 Instinct AI 吗？

部分可以。聊天与简单网页搜索对我们可用。据 Instinct 称，连接 Gmail 或 Calendar、进行预订或下单，以及持续监测都需要完整权限。

### Instinct AI 在美国能通过 WhatsApp 使用吗？

不能。根据 Instinct 主页上的通知，WhatsApp 访问目前仅限英国、欧洲经济区（EEA）、以色列、土耳其与巴西。美国用户可通过 iMessage（iPhone）、Instinct iOS/Android 应用或 RCS 短信连接。

### 将 Instinct AI 与 Gmail 及个人账号一起使用安全吗？

Instinct 表示，它遵守 Google 针对 Google Workspace 数据的 Limited Use 政策，保险库条目不用于 AI 模型训练，Face ID/Touch ID 保留在设备端，并在 `app.instinct.com/settings` 提供模型训练退出选项。不过，授予任何自主智能体访问邮箱与支付的权限都带有固有风险，因此建议从有限权限开始。
