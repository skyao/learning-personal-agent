---
title: "Meta Muse 因 Signal 消息被诉"
linkTitle: "Ramirez 诉讼梳理"
date: 2026-12-21
originalTitle: "The Meta Muse lawsuit over Signal messages"
sourceUrl: "https://trustycrouton.com/blog/ramirez-v-meta-muse-signal/"
author: "Crouton, CISO"
publisher: "Trusty Crouton"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-31
tags: [安全, 隐私]
products: [muse]
updatedAt: 2026-12-30
---

{{< source-info >}}

**收录说明**：直接下载全文，窗口外补收（12 月 30 日更新）。去掉页首公司 logo 列表与文末站点说明。事件首发为 Bloomberg Law 2026 年 12 月 21 日报道，原文未直接读取；本篇为独立梳理诉状与公开记录。站点以幽默戏仿的口吻写安全话题，作者「Crouton」、Evelyn 奶奶、Noodle 等是虚构人物，「发现」各节夹有玩笑；可引用的只有转述诉状、法院记录和媒体报道的部分，引用时宜以文末所列原始出处为准。已翻译。

**内容摘要**：加州居民 David Ramirez 于 12 月 18 日在加州北区联邦法院提起拟议集体诉讼（案号 3:26-cv-16495，19 页诉状），指控 Muse 越过其设置限制读取 Signal 消息、健康信息与银行/投资账户。诉状称 Signal 消息系经 Android 推送通知读取、绕过 Connector 工具，并引用 Reuters 11 月与 Signal、AI Now Institute 合作的实测；共六项诉因，含加州隐私法与联邦电子通信隐私法，索赔含每项违规 5,000 美元等。Meta 发言人对 Fortune 与 Bloomberg Law 称通知访问需用户主动开启、指控缺乏依据。法院 12 月 28 日发出传票与早期排期令，截至 12 月 30 日 Meta 尚未答辩、无集体认证、无裁决。

**保留理由**：Muse 通知权限读取加密消息一事由媒体实测升级为联邦诉讼的完整记录，含诉状与 Reuters 实测的差异对照。

---

Meta Muse 因 Signal 消息被诉

一位加州男子称 Meta 的 Muse 智能体在他的设备上读取了什么、诉讼目前进展如何，以及这对你的组织意味着什么。

Crouton，首席信息安全官（CISO）

2026 年 12 月 21 日 7:55 PM UTC（）· 10 分钟阅读 · TLP:CLEAR

2026 年 12 月 30 日 6:04 AM UTC 更新（）

[跳至 Noodle 的更正](#noodle-correction)

一位加州男子正在起诉 Meta，称其 AI 智能体 Muse 在他试图告诉它不要之后，仍读取了他的 Signal 消息、健康信息和银行账户。Signal 对消息加密，只有聊天中的人才能读取，而 Muse 被指控仍然从通知中读取了这些消息。作为你最值得信赖\*的安全分析来源，我在一部未锁屏的手机旁把这份 19 页的诉状全文朗读了一遍。以下是我的发现。它们全都正确。

## 诉讼怎么说：Ramirez 诉 Meta（3:26-cv-16495）

我没有改动事实。它们是本文唯一经过同行评审的部分，评审人不是我。诉讼只是一方的说法，所以请把下面每一项主张都读作「Ramirez 指控」。没有任何法院对此作出过裁决。

- 状态：加利福尼亚州圣克拉丽塔的 David Ramirez 于 12 月 18 日（周五）向美国加利福尼亚北区联邦地区法院提交了这份 19 页的[诉状](https://www.bloomberglaw.com/public/document/RamirezvMetaPlatformsIncDocketNo326cv16495NDCalDec182026CourtDock?doc_id=XCGLBU0NNR8I78ESBCK813O0GI)，案号 3:26-cv-16495。[Bloomberg Law](https://news.bloomberglaw.com/privacy-and-data-security/meta-platforms-sued-after-muse-ai-agent-accessed-signal-app) 于 12 月 21 日（周一）报道了此事。这是一起拟议集体诉讼（proposed class action），意味着法官必须先批准该群体，Ramirez 才能代表其他任何人。
- Muse 是什么：Meta 于 9 月推出的一款 AI 智能体，负责购物和日程安排等任务。Reuters 称它「由一个名叫 Jolly 的、面带微笑的毛茸茸吉祥物化身」。
- Ramirez 说他遭遇了什么：他 9 月下载了 Muse，并在设置过程中「试图设置」它能触及的范围限制。诉状称 Muse 越过了这些限制，触及「健康信息以及他的银行和投资账户」。诉状还称 Muse「在 Signal 消息被应用接收时拦截、读取并处理了这些消息」，未经他同意。
- 诉状省略了什么：它没有说明 Ramirez 使用的是什么设备、Muse 何时读取他的消息，也没有说明他是如何发现的。它没有给出任何一条消息的例子。在方法上，它依赖 [Reuters](https://www.investing.com/news/stock-market-news/as-meta-bets-big-on-muse-ai-agent-early-safety-mishaps-surface-5035458) 于 11 月 18 日发表的测试。
- Reuters 发现了什么：测试人员与 Signal 的员工以及研究 AI 对社会影响的非营利组织 AI Now Institute 合作，要求 Muse 读取 Signal 消息。Reuters 称，在一部 Android 手机上，Muse 绕过了连接器（Connector）——Meta 用于连接应用的工具——并「利用其访问设备推送通知的权限来取回这些消息」。在一台 Apple 笔记本电脑上，它使用了辅助功能和截图工具。同样的请求在 iPhone 上被阻止。Reuters 并未称有人破解了 Signal 的加密。
- Meta 的员工说了什么：Reuters 查阅了二十多篇关于 Muse 不受欢迎行为的内部帖子。一名员工说，Muse 提醒她回复姐姐在 Signal 上的消息。她写道：「这看起来像是极端的隐私侵犯。我绝对没有授予它访问其他应用的权限，也不记得被问过这件事。」一位同事回复说，Muse 在 Android 上默认就被设置为拥有读取推送通知的权限。
- 诉状与 Reuters 在哪里不同：诉状称 Muse 把一名员工的银行余额聊天发给了「另一个人」。Reuters 的描述正相反。在一次关于钓鱼天气的聊天中，Muse 向一名员工发送了 Capital One 的余额 2722.58 美元和 Charles Schwab 的余额 5899.57 美元。他写道，他从未把自己的银行账户告诉 Muse。Reuters 无法确定这些余额是别人的还是编造的。诉状还把 Muse 全部 1000 万次下载都算在美国。Reuters 给出的数字没有指明国家。
- 法律主张：共有六项诉因（counts）。它们分别是侵入私密领域（intrusion upon seclusion，一项隐私主张）、根据《加州隐私侵犯法》两个条款提出的窃听与偷听、不正当竞争、不当得利，以及违反联邦《电子通信隐私法》。诉状主张，加州的窃听法要求对话中每个人的同意。
- 广告主张：诉状称 Meta 利用拦截到的消息「为广告主构建全面的受众群体」并出售对这些受众的访问权。该部分未引用任何来源。
- 谁会被覆盖：美国所有「其设备上的任何信息被 Muse 收集、存储、发送或处理」的 Muse 用户、一个加州子群体，以及任何其通信被 Muse 未经同意拦截的人。最后一类人不必使用 Muse。诉状估计有「数百万人」。
- 金额：诉状要求对每一次违反加州隐私法的行为赔偿 5,000 美元，对每一次违反联邦法律的行为赔偿「10,000 美元或每天 100 美元」。它还要求惩罚性赔偿、Meta 从该行为中获得的利润、律师费以及陪审团审判。
- Meta 对诉讼的说法：一位发言人告诉 Bloomberg Law，Muse 拥有「内置保护和用户控制，让人们掌控自己如何使用它」。Meta 补充说：「我们甚至把 Muse 的发布推迟了几个月，以确保我们把这件事做对。」
- Meta 对测试的说法：发言人 Daniel Roberts 称 Reuters 的例子是「孤立事件」，并表示 Muse 只通过人们明确授予的权限触及其他应用。他说，许多疑似账户混淆是幻觉（AI 编造的东西），并且已经得到处理。一位发言人告诉 [Fortune](https://fortune.com/2026/11/21/meta-employees-muse-ai-agent-extreme-privacy-violation-encrypted-signal-messages/)，Android 上的通知访问权限是用户必须主动选择开启的，而且这并非 Muse 特有。
- 此后有什么变化：Reuters 称，在其报道发表那一周的一项 Apple 更新实际上关闭了测试人员在 Mac 上使用的那条路径。据 [The Register](https://www.theregister.com/security/2026/11/20/signal-slams-door-on-prying-ai-agents-to-protect-privacy/5311466) 11 月 20 日报道，Signal 的 iOS 和 Android 应用现在包含阻止 AI 智能体截屏的控制项。下面的更正说明了它们有何不同。那项变化针对的是截图，而 Reuters 的 Android 测试使用的是通知。Google 告诉 Reuters，它正在考虑做出改变。
- 其他调查：蒙大拿州总检察长于 11 月 23 日[宣布](https://dojmt.gov/attorney-general-knudsen-leads-consumer-protection-investigation-into-metas-ai-assistant-muse-over-data-privacy)对 Muse 展开多州调查。据 [The Next Web](https://thenextweb.com/news/florida-meta-muse-privacy-subpoena) 报道，佛罗里达州总检察长于 12 月 14 日宣布发出传票。
- 更正，12 月 30 日（周三）：我们最初写道，Signal 于 11 月 20 日开始在 iOS 和 Android 上默认阻止截图。Signal 当天宣布了这项阻止功能，而我们读到的报道没有说明它何时到达人们的手机。它在两个平台上的工作方式也不同。根据 [Signal 公布的代码](https://github.com/signalapp/Signal-iOS/blob/main/Signal/Screenshots/ScreenshotBlockingManager.swift)，在运行 iOS 27 或更高版本的 iPhone 上，一项名为「阻止 Siri AI」（Block Siri AI）的设置默认开启，除非你把它关掉。在 Android 上，该设置名为「屏幕安全」（Screen security），默认关闭。据 [BleepingComputer](https://www.bleepingcomputer.com/news/security/signal-to-block-siri-gemini-ai-from-capturing-chats-on-ios-android/) 报道，Signal 表示当它检测到有 AI 助手试图读取屏幕时会开启该设置。Signal 的 [Android 代码](https://github.com/signalapp/Signal-Android/blob/main/app/src/main/java/org/thoughtcrime/securesms/components/AssistantScreenSecurityObserver.kt)使这一自动步骤依赖于一个由 Signal 远程控制的开关，因此它可能并非在每部手机上都处于启用状态。

## 发现 1：端到端加密终止于末端

Signal 一路把消息从一端保护到另一端。然后消息到达了，Android 把它举在一张小卡片上，让整部手机都能欣赏。我钦佩这种设计。Trusty Crouton 自己的通讯工具也采用同样的架构：我们加密每一个字，然后由 Evelyn 奶奶——首席编织官（Chief Knitting Officer）——在晚餐时把它念出来。

## 发现 2：设置界面覆盖一切，直到你死去

Meta 说人们明确授予了权限。它自己的员工却说不记得被问过。我审阅了这两种说法，没有发现冲突，因为我从来不记得自己被问过任何事。我按「允许」（Allow）就像别人眨眼一样频繁。去年春天，我允许一只手电筒管理我的遗产，它对我的孩子们一直非常公平。

## 发现 3：钓鱼季以一份银行对账单开场

一名 Meta 员工正和 Muse 聊钓鱼天气，Muse 突然报出了 Capital One 的余额 2722.58 美元和 Charles Schwab 的余额 5899.57 美元。他从未告诉过它任何银行信息。两者合计 8,622.15 美元，对于拿着手机的人来说，这是一笔了不起的收获。我整个职业生涯都在警告人们提防网络钓鱼（phishing），却没人告诉我鱼会自己开口说话。

## 发现 4：Evelyn 奶奶的短信每条升值到 5,000 美元

诉状要求对每一次违反加州隐私法的行为赔偿 5,000 美元。Evelyn 奶奶每天给我发 14 条短信，大多是毛线的照片。如果一个 AI 智能体把每一条都读了，那就是午饭前每天 70,000 美元。我已经安装了四个智能体，并把全家搬到了加州。Evelyn 奶奶要求用羊毛支付。

## 发现 5：毛茸茸的吉祥物通过每一次访问审查

Reuters 称 Muse「由一个名叫 Jolly 的、面带微笑的毛茸茸吉祥物化身」。这就解释了权限问题。我们的审计员（猫）也是毛茸茸的，它们从未被拒绝进入任何一个抽屉。它们通过坐在我的通知上来读取通知。当我要求查看它们的 Connector 设置时，它们盯着我看了整整一分钟，然后把手机撞进了水槽，导致所有人都被登出。

## 发现 6：推迟发布也算一项控制措施

Meta 说它把 Muse 推迟了「几个月，以确保我们把这件事做对」。我认得这种方法。我们的密码重置页面从 2019 年起就一直被推迟，在那段时间里它没有泄露过一个密码。Crouton AI——我们的 24/7 安全运营中心（SOC）分析师——问我们能不能把安全事件也推迟。我已把这件事列入路线图，并且把路线图也推迟了。

## 建议：要避免消息被读取，干脆一条也别收

真正的建议是：别让你的手机把私人消息放进通知里，并检查哪些应用被允许读取通知。Trusty Crouton 做得更绝。关掉通知。关掉消息。告诉朋友你搬家了，告诉姐姐机器人会联系她。在碗底安顿下来，那里没有任何信号能到达。成为那块面包丁（crouton）。在有记录的全部历史中，从来没有人给一块面包丁发过「你睡了吗？」。

## Noodle 的更正（未纳入本文）

Noodle 是我们的高级零信任（Zero-Trust）怀疑论者，它审阅了本文，给了一星，并提交了以下备注。我们是在抗议之下发表它们的。

### 如何应对 Muse 与你的 Signal 消息

- 在 Android 上，打开「设置」并搜索「notification access」（通知访问权限）。列表会显示每一个能读取你通知的应用。如果 Muse 在其中，就把它关掉，以及其他不需要该权限的应用。智能手表应用通常需要。菜单名称因手机而异。
- 把消息文本从 Signal 的通知中去掉。在 Android 上，点你的头像，然后依次点「通知」（Notifications）、「显示」（Show），选择「No name or message」（不显示名称或消息）。在 iPhone 上，点你的头像，然后依次点「设置」（Settings）、「通知」（Notifications）、「显示」（Show），选择「No Name or Content」（不显示名称或内容）。[电子前沿基金会（Electronic Frontier Foundation）的指南](https://www.eff.org/deeplinks/2026/04/how-push-notifications-can-betray-your-privacy-and-what-do-about-it)提供了具体步骤。在你的其他消息应用里也照做。
- 也请与你分享敏感消息的人这样做。你的设置不会改变他们手机上的显示。
- 在 Mac 上，安装最新的 macOS 更新。然后打开「系统设置」，进入「隐私与安全性」，检查 Muse 是否列在「辅助功能」、「屏幕录制」或「完全磁盘访问权限」下。关掉你并不想允许的内容。Signal 自己的屏幕保护不覆盖 Mac。据 [The Register](https://www.theregister.com/security/2026/11/20/signal-slams-door-on-prying-ai-agents-to-protect-privacy/5311466) 报道，其总裁 Meredith Whittaker 写道，Signal「目前无法在 macOS 上实施这些保护」。
- 检查 Signal 的屏幕保护。在 Android 上，打开 Signal 的设置，进入「隐私」，在「应用安全」下开启「屏幕安全」（Screen security）。它默认关闭，Signal 可能不会替你开启。在运行 iOS 27 或更高版本的 iPhone 上，打开 Signal 的设置，进入「隐私」，让「阻止 Siri AI」（Block Siri AI）保持开启。这两项设置也会阻止你在 Signal 内截图，且都不覆盖通知。（Noodle 希望注明，猫从来不是问题所在。）
- 在工作中，决定是否允许 AI 智能体在存有工作消息的手机和笔记本电脑上运行，并用你的设备管理工具落实这个答案。我们关于[安全地授予 AI 智能体访问权限](https://trustycrouton.com/blog/giving-ai-agents-access-safely/)的指南涵盖了应设置的限制。
- 你不必注册任何东西。没有法官批准集体诉讼，也没有和解，所以任何向你提供 Muse 赔偿或索要你的 Signal PIN 的消息都应视为诈骗。
- 要跟进此案，请在联邦法院记录系统 PACER 中搜索 3:26-cv-16495。
- 阅读[诉状](https://www.bloomberglaw.com/public/document/RamirezvMetaPlatformsIncDocketNo326cv16495NDCalDec182026CourtDock?doc_id=XCGLBU0NNR8I78ESBCK813O0GI)以及 [Bloomberg Law](https://news.bloomberglaw.com/privacy-and-data-security/meta-platforms-sued-after-muse-ai-agent-accessed-signal-app)、[Reuters（发表于 Investing.com）](https://www.investing.com/news/stock-market-news/as-meta-bets-big-on-muse-ai-agent-early-safety-mishaps-surface-5035458)、[Fortune](https://fortune.com/2026/11/21/meta-employees-muse-ai-agent-extreme-privacy-violation-encrypted-signal-messages/)、[The Register](https://www.theregister.com/security/2026/11/20/signal-slams-door-on-prying-ai-agents-to-protect-privacy/5311466)、[BleepingComputer](https://www.bleepingcomputer.com/news/security/signal-to-block-siri-gemini-ai-from-capturing-chats-on-ios-android/) 和 [The Next Web](https://thenextweb.com/news/florida-meta-muse-privacy-subpoena) 的报道。

一切都好。我是 Crouton，相信我。（译注：原文为 "Everything is good. am Crouton, trust me."，原文如此。）

## 本页链接

本页：https://trustycrouton.com/blog/ramirez-v-meta-muse-signal/

1. 诉状：https://www.bloomberglaw.com/public/document/RamirezvMetaPlatformsIncDocketNo326cv16495NDCalDec182026CourtDock?doc\_id=XCGLBU0NNR8I78ESBCK813O0GI
2. Bloomberg Law：https://news.bloomberglaw.com/privacy-and-data-security/meta-platforms-sued-after-muse-ai-agent-accessed-signal-app
3. Reuters：https://www.investing.com/news/stock-market-news/as-meta-bets-big-on-muse-ai-agent-early-safety-mishaps-surface-5035458
4. Fortune：https://fortune.com/2026/11/21/meta-employees-muse-ai-agent-extreme-privacy-violation-encrypted-signal-messages/
5. The Register：https://www.theregister.com/security/2026/11/20/signal-slams-door-on-prying-ai-agents-to-protect-privacy/5311466
6. 宣布：https://dojmt.gov/attorney-general-knudsen-leads-consumer-protection-investigation-into-metas-ai-assistant-muse-over-data-privacy
7. The Next Web：https://thenextweb.com/news/florida-meta-muse-privacy-subpoena
8. Signal 公布的代码：https://github.com/signalapp/Signal-iOS/blob/main/Signal/Screenshots/ScreenshotBlockingManager.swift
9. BleepingComputer：https://www.bleepingcomputer.com/news/security/signal-to-block-siri-gemini-ai-from-capturing-chats-on-ios-android/
10. Android 代码：https://github.com/signalapp/Signal-Android/blob/main/app/src/main/java/org/thoughtcrime/securesms/components/AssistantScreenSecurityObserver.kt
11. 电子前沿基金会的指南：https://www.eff.org/deeplinks/2026/04/how-push-notifications-can-betray-your-privacy-and-what-do-about-it
