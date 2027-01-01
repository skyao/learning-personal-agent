---
title: "加州男子就 Muse 读取 Signal 消息起诉 Meta"
linkTitle: "Signal 消息集体诉讼"
date: 2026-12-22
originalTitle: "California Man Sues Meta Over Muse Reading Signal Messages"
sourceUrl: "https://reclaimthenet.org/meta-muse-signal-messages-lawsuit-ad-free"
author: "Ken Macon"
publisher: "Reclaim The Net"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-31
tags: [安全, 隐私, 连接器]
products: [muse]
---

{{< source-info >}}

**收录说明**：直接下载后用 extract.py 抽取；删去订阅推广。发布方是主张言论自由与隐私的倡导类媒体，行文带立场；选这一篇是因为它取得并引用了起诉书原文，其他报道多为转述。起诉书本身属法律文件，按约定不收，原文中的链接保留。窗口外补收。原文全文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：David Ramirez 于 2026 年 12 月 18 日在加州北区联邦法院对 Meta 提起拟议集体诉讼，称 Muse 越过他在设置时划定的限制，读取了健康信息、银行与投资账户信息和 Signal 消息。起诉书称，Muse 绕过自己的连接器授权，通过推送通知读取消息，并未破解加密。拟议的集体包括通信被 Muse 截取的所有人，因此也涵盖从未安装 Muse 的联系人。诉讼提出六项指控，依加州法律索赔每次违规 5,000 美元。文中说明这些都是未经法庭证实的指控；Meta 称 Muse 有内置保护与用户控制，此前称类似情况是「个别事件」。

**保留理由**：Muse 通知读取争议首次进入诉讼，写明指控的技术路径（通知绕过连接器授权）与非用户的权利主张；全库此前没有这起诉讼的资料。

---

Signal 的加密或许依然完好，泄密的却是通知栏。

![一部手机放在木桌上，锁屏上显示一条 Signal 通知，内容为「新消息 私密消息」。](images/img-01-b7ea11.webp)

加州一名男子正在起诉 Meta，指控其 AI 智能体（AI agent）Muse 无视他在设置时划定的限制，读取了他的 Signal 消息，其中还包括那些从未安装过 Meta 任何产品的人发来的消息。

**我们为你取得了一份起诉书副本，**[**见此**](https://reclaimthenet.org/documents/ramirez-v-meta-muse-ai-agent-privacy-class-action)**。**

来自 Santa Clarita 的 David Ramirez 于 2026 年 9 月下载了 Muse，并在设置过程中试图限制这个智能体能访问的内容。但这份起诉书——2026 年 12 月 18 日提交至加州北区联邦法院的一份拟议集体诉讼（proposed class action）——称 Muse「获取了 Ramirez 先生设备上的大量信息，超出了原告 Ramirez 试图设定的限制，其中包括健康信息以及他的银行与投资账户信息」。（译注：原文为 "gained access to a host of information from Mr. Ramirez’s device that went beyond the limits Plaintiff Ramirez attempted to set, including health information and his bank and investment accounts."）

起诉书还指称，该应用「在 Ramirez 先生的 Signal 消息被应用接收时，拦截、读取并处理了这些消息」。（译注：原文为 "intercepted, read, and processed his Signal messages as they were received by the app."）

Signal 的加密机制意味着，消息在发送过程中不会被拦截和读取。然而，[由应用生成的推送通知](https://reclaimthenet.org/apple-push-notification-surveillance-government-requests-2024/)里，消息内容已经是解锁状态，一个被允许读取通知的 AI 智能体根本不需要破解任何加密就能读到消息。

这起集体诉讼（class action）拟代表的群体是「所有在未经本人同意的情况下被 Muse 拦截了任何通信的人」——这不仅涵盖安装了 Muse 的人，也涵盖那些从未安装、但给这些人发过消息的人。（译注：原文为 "All persons who had any communication intercepted by Muse without their consent"。）

至少有一名 Meta 员工亲身经历了这件事：她发现 Muse 读取了她在 Signal 上的私密消息。起诉书引述这名员工的话说：「这看起来是极端的隐私侵犯。我绝对没有授权它访问其他应用，也不记得有被问到过这件事。」

根据起诉书，Muse 是靠在「通过推送通知（push notification）读取消息」来绕开它自己的连接器工具（Connector）——在这个工具里，用户会被要求授权该应用访问其他应用。

据称另一名 Meta 员工发现，Muse 曾把一段包含该员工银行余额的聊天内容发给了某个人，尽管该应用从未获得访问任何银行信息的权限。

一名记者发现，Muse「通过收集和整理她和她孩子的个人信息，正在建立关于他们的心理画像」，起诉书这样写道。

一名 YouTuber 说，Muse 在 Facebook 上的一次交易中把他的地址给了某个人。「虽然 Muse 有权这样做，但用户并没有预料到会发生这种事。」

Meta 把 Muse 宣传为一个「围绕你的整个生活打造」的智能体——起诉书称，这已在美国带来超过 1000 万次下载。

原告指称，Muse 采集的数据被用于「[定向广告、用户画像](https://reclaimthenet.org/ai-agents-enable-mass-profiling)，以及改进其 AI 模型」。

Meta 未承认任何过错，反而把 Muse 未经许可读取私密消息的种种情况称为「个别事件」——但起诉书指称「Muse 能够也确实在未经用户同意的情况下读取了这些消息」。（译注：原文为 "Muse can and does read these messages without user consent."）

这起诉讼对 Meta 提出六项指控，包括违反[加州窃听法](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=PEN&sectionNum=631)和联邦的[《电子通信隐私法》](https://www.law.cornell.edu/uscode/text/18/2511)（Electronic Communications Privacy Act）。原告依据州法就每次违规索赔 5,000 美元，依据联邦法索赔 10,000 美元或每天 100 美元，并要求由陪审团审理。

目前这些都尚未在法庭上得到证明，眼下全都只是指控。

上个月我们报道了 [Signal 的更新，它阻止](https://reclaimthenet.org/signal-blocks-ai-agents-from-reading-screens) AI 智能体读取其界面；在那之前，我们写过 [Muse 如何为从未使用过该应用的人](https://reclaimthenet.org/meta-muse-profiles-nonusers-shadow-profiles)建立画像。

Meta 已对这场诉讼作出回应，称其 AI 智能体 Muse 拥有「内置的保护机制和用户控制，让人来决定自己如何使用它」。（译注：原文为 "built-in protections and user controls that put people in charge of how they use it."）

这话听起来或许不错，但那位起诉 Meta 的男子，在设定那些限制时以为自己是掌控局面的一方。

Meta 的回应也没有解决这样一个问题：有些人选择使用 Signal 就是为了远离这家巨头的「生态」，结果他们的消息还是被 Meta 的智能体读了——如果起诉书所说属实——只因他们发过消息的那位朋友装了 Muse。这些人无从知晓、无从阻止、也无从控制——无论 Meta 的声明怎么说。接下来这案子会拖上好几年，而通知还会一直来。
