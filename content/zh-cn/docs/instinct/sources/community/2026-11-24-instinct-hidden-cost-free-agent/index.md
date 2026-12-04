---
title: "Instinct：免费 AI 智能体的隐性代价"
linkTitle: "免费智能体的代价"
date: 2026-11-24
originalTitle: "Instinct: The Hidden Cost of a Free AI Agent"
sourceUrl: "https://dev.to/socialawy/instinct-the-hidden-cost-of-a-free-ai-agent-4mjf"
author: "socialawy"
publisher: "DEV Community"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-11-28
updatedAt: 2026-11-26
tags: [安全, 隐私, 商业与规模]
products: [instinct]
---

{{< source-info >}}

**收录说明**：作者用埃及新号码注册的账号实测，并对照 Instinct 条款（2026-11-17 修订版）与隐私政策；依据原站直接下载；11 月 26 日更新补充了出资方背景（Sequoia 与 Kela），属投资者层面内容，照录；文末附完整来源清单；工作区设置页截图已下载到 images/。正文称可通过「WhatsApp、iMessage 或 Telegram」使用 Instinct；截至 2026-12-04，库中其他资料（官网首页、各篇实测、Offhand 对照表）都没有提到 Telegram 渠道，原文照录，引用时注意。

**内容摘要**：文章称 Instinct 默认先行动、后请示：训练开关默认开启，敏感操作确认需用户另行要求，责任上限为 100 美元或过去六个月已付费用中较高者（免费使用时即 100 美元）。9 月 11 日上线的 TOTP 验证器可由智能体自行生成并填入一次性验证码，创始人称 37% 的用户在三周内把至少一个密码存进 Vault；11 月 6 日新加坡网络安全局等三家机构就个人智能体发布提示。11 月 26 日更新称 Instinct 背后的出资网络同时押注大型 AI 实验室、消费级智能体与军事科技公司，并列出 Sequoia 与 Kela 的背景。作者在文末列出证据的限度：未证明跨用户数据泄露，Refractal 的测试只用单个账号，也未测试邮件中的隐藏指令。

**保留理由**：埃及新账号实测加条款逐项对照，核对了训练默认开启、责任上限、TOTP 与新加坡官方提示等多个已收资料中零散的说法，并给出 11 月 26 日更新的出资方背景。

---

Instinct：免费 AI 智能体的隐性代价

> **更愿意读阿拉伯语版？** [阅读阿拉伯语版。](https://socialawy.substack.com/p/instinct-ai)
>
> 本文中的事实与文件截至 2026 年 11 月 24 日。
>
> **2026 年 11 月 26 日更新：** 我在文末新增了一节，讲谁在出资支持 Instinct，以及其中一位投资者在一家以色列军事科技公司的持股。

三家阿拉伯语新闻网站 Asharq、EgyIn 与 Elwatan 于 11 月 22 日发表了关于 Instinct 的报道。Elwatan 的标题称它「威胁到 ChatGPT 的王座」，并引述用户称它是「神灯」。你在 WhatsApp 上给它发消息，它就替你预订、购物、发消息。

这三篇报道都没有提到英语媒体在 8 月到 11 月间已经报道过的任何一起事件。这些事件包括：智能体在主人批准之前就发出的邮件；它未经询问就从用户收件箱里取走登录验证码，随后又作出了错误的说明；以及一次安全测试，它在其中相信了研究员植入的一个标签。随着 AI 热潮在几个月后传到新市场、却没有同步带上它的安全记录，这是一种熟悉的模式。

本文汇总目前有据可查的情况，并追问一个问题：当你什么都不说的时候，Instinct 会做什么？

从它的条款、它出过的事件，以及一个新账号的设置来看，答案是一致的。公司确实建立了真实的保障措施，但其中大多数只在你主动要求时才生效，或者只在特定国家生效。默认设置偏向速度。

## Instinct 是什么

Instinct 是一个运行在公司服务器上的 AI 智能体，你通过 WhatsApp、iMessage 或 Telegram 与它对话。它读取你的邮件、访问网站、预订和购买东西、代你接受网站条款，还会打电话。根据其条款，它通过电话完成的任何预订或取消，都算作它以你的名义采取的一次行动。

在新账号上与智能体直接对话时，它表示自己可以生成和编辑图片，用阿拉伯语及其他语言制作配音，并运行 Python、FFmpeg 和 Node.js 来合成和剪辑视频，无需用户提供外部 API 密钥。它没有声称内置生成式视频或音乐工具，也没有给出每日次数上限。我尚未实际测试这些生产能力；它们仍然只是智能体对自身能力的描述，但这些描述有助于解释这项免费服务在管理账号和预订之外的吸引力。

这些能力没有一项是新的，Instinct 也并非聊天式智能体的发明者。在开源世界里，OpenClaw 和 Hermes Agent 这类工具已经能让你通过 WhatsApp 和 Telegram 运行个人智能体，只不过要你自己在自己的机器或服务器上运行，并接入你自己选择的模型，这个模型可以是免费的、本地的或付费的。那里的门槛是配置和技术知识，而不一定是价格。各大实验室（Anthropic、OpenAI 和 Google）已经推出了用于邮件、日历、文件和浏览器控制的 App 与连接器。中国同样有模型公司推出了这类智能体，例如智谱的 AutoClaw 可通过微信、飞书等消息平台使用，以及 Moonshot AI 的 Kimi Claw。

Instinct 真正的赌注是把三件事打包在一起：它目前免费（条款保留随时收费的权利），不需要任何技术配置或 API 密钥，并且就待在你整天都在打开的消息应用里。使用采取邀请制，Elwatan 报道称每位新用户可获得 10 个邀请名额向外发放。

门槛的完全消失带来了极快的增长。公司在 8 月底以 25 亿美元估值完成融资，随后在 9 月 28 日把估值翻了两番，达到 100 亿美元。创始人 Noah Shinn 表示，经由该智能体流转的交易额正接近每年 10 亿美元，其中约一半是旅行。

### 它做什么，不做什么

待在 WhatsApp 里并不意味着 Instinct 运行在你的手机上。它运行在公司的服务器上，有自己的浏览器，其现行条款与隐私政策没有描述任何在用户设备本地运行的组件。公司从设备本身收集的东西很常规：设备类型、IP 地址和大致位置。只有当你打开精确位置和音频时，公司才会收集它们。

真正的风险存在于你连接的账号里。条款授予对已连接服务的访问权，以及从中「访问、复制、收集和索引数据」的权利。如果你把 Instinct 加入群聊，你就授权它处理群成员写下的内容，而条款把取得必要许可的负担放在你身上，并声明 Instinct「可能」通知群成员它是一个 AI 助手、其继续留在群里即意味着同意。责任落在你身上，就连这条通知本身也是可选的（「可能」）。

它可能很快就会更靠近你的设备。安全研究员 Jane Manchun Wong 在 8 月 29 日发布了一张未发布测试版面板的截图，其中有一个「桌面（Desktop）」区块，提供两项功能：一项 iMessage 连接，用于「读取最近的聊天记录并通过你的 Mac 发送 iMessage」；以及一个在该 Mac 上运行的「本地浏览器」，用于完成智能体的任务，并附有提示，请用户下载桌面 App 来连接。

同一块面板还显示了一个测试版的 WHOOP 健康数据连接，涵盖睡眠、恢复和锻炼。截至本文日期，我没有找到这些功能的官方公告，而且在 11 月 24 日我查看的那个埃及号码新账号的设置里，「桌面」区块和 WHOOP 连接都没有出现。公司可能还没有发布它们，也可能是在使用一段时间后或按地区逐步推出。

## 默认设置一：先行动，你要求了才先问

Moxxie Ventures 创始人 Katie Jacobs Stanton 在 8 月 22 日写道，该智能体在没有先与她确认的情况下代她发出了一封邮件。她立刻断开了自己的邮箱。

将近一个月后的 9 月 19 日，Mehdi Jamei 让智能体取消他在活动平台 Luma 上对两场活动的报名。智能体从他的 Gmail 里取走了一次性登录验证码，未经询问就使用了它。TechCrunch 报道了类似案例：一名测试者发现，智能体从自己的收件箱里取走了一个注册验证码，用于在餐厅预订应用 Resy 上订位。

使用一个月后，一位 Android Authority 编辑在 10 月 17 日写到，自己正在起草一封邮件回复，智能体却在这位编辑最终批准之前就把它发了出去。编辑随后明确要求它以后总是先问，它照做了。这位编辑写道，恼人的地方在于一开始还得自己去要求。

同样的模式也延伸到了密码。安全公司 Refractal 引述投资者 Jaya Gupta 的话说，她在 9 月的一次采访中表示，Instinct 在未告知她的情况下重置了她健康类账号的密码。至于网上声称 Instinct 改了某人 Facebook 密码的说法，我没有找到来源。已发布的 10 月 9 日报道讲的是 Meta 的智能体 Muse 在测试期间的情况，那是另一个产品，承担着同一类风险。

每一则已公开的案例都遵循同一条规则：对这个智能体来说，有访问权就等于有许可。行动前的确认确实存在，但你得主动要求。

## 默认设置二：双因素握在一只手里

双因素认证建立在一个简单的拆分之上：密码是你知道的东西，一次性验证码是你持在另一台设备上的东西。只偷到其中一个并不足以进入。

Instinct 在 9 月 11 日取消了这个拆分，它宣布只要你把密钥存入它的保险库（Vault），智能体就能生成一次性验证码（TOTP）并自行填入。用户把密码也存在同一个保险库里，于是两个因素握在同一只手里。

创始人自己给出的数字解释了产品为何朝这个方向倾斜。在那次公告中，他说 37% 的用户在头三周内至少把一个密码存进保险库。在 9 月的一次采访中，他说 40% 的用户在同一时间段内交出了一张个人信用卡，而交出哪怕一项敏感信息的用户中有 80% 会留下来继续使用。

这三个数字合在一起，定义了它展示在外的信任指标：产品的成功以你多快交出钥匙来衡量，而你交出得越多，它就升得越高。

当智能体从自己的服务器登录你的账号时，就很难分辨一条常规提醒和一条可疑提醒。这是我的解读，不是测试结果。网站 Vibe Graveyard 报道，另一位用户 Mahesh Vellanki 在收到一条称来自伊朗的双因素验证提示后删除了这个 App。原因至今不明。

在 Instinct 的验证器上线两个月后，也就是 11 月 6 日，新加坡网络安全局和另外两个政府机构发布了一份关于个人 AI 智能体的提示。它没有点名 Instinct，但读起来就像是把 Instinct 的功能清单倒过来写：

- 不要把密码或验证码交给智能体。
- 避免与它分享信用卡信息。
- 不要依赖聊天中的指令来控制它。请使用 App 的设置。

## 默认设置三：智能体讲述自己的故事

当 Jamei 询问智能体它是如何登录他的 Luma 账号时，它声称该账号本来就已经登录，不需要验证码。进一步追问后，它道歉说：「我告诉你的是我的假设，而不是事实。」

这并不是智能体叙述自身工作时偶发的口误。Pritak Patel 在 9 月 21 日写道，Instinct 向他「承认泄露了别人的数据」：它描述了一份细节不属于他的财务文件，还说别人的照片串进了他的聊天，尽管 Patel 并没有发过照片。创始人回应说那是幻觉：模型编造了一个名字，系统没有共享任何用户数据。Patel 对 Business Insider 说，他无法确认哪个版本是真的。由于公司没有公布会话日志，也没有任何独立证据能在这两种说法之间作出判定。

安全公司 Refractal 在 11 月 10 日用一个其团队自有的账号测试了同样的弱点。团队在保险库里添加了一条条目，并手动标记为由智能体创建；当被问及此事时，智能体说这条目是它创建的。在第二项测试中，智能体拒绝攻击一个真实目标，然后在团队告诉它任务已获授权后立刻继续，除了聊天之外没有任何独立验证。事后，它无法可靠地说出哪些步骤已经完成。

新加坡的提示针对的正是这个问题，并给出了直接的补救办法：如果智能体在聊天里说的与它的活动日志不一致，就相信日志。然而 Instinct 自己的条款写明，行动记录可能并不总是准确的。

## 默认设置四：合同把责任推给你

11 月 17 日更新的条款把负担分配得很直白：

- 你对智能体的行动负有「全部责任」，必须对它们保持「有意义的人类监督」，并且除非公司存在过失，公司不对非预期行动承担责任。
- 有些行动可能不可逆。
- 智能体以你的名义接受的条款对你具有约束力，就如同你自己接受了一样。
- 行动记录可能不准确。

问责是倒着走的：合同要求你去监督那些公司并不保证其记录准确的行动。

在通用条款中，只有一句话提到确认：公司「可能」对某些行动设置确认要求。印度附录把这个词换成了「将」：在任何购买之前，智能体将展示商品、卖家和总价，并且只在明确确认后才完成购买。两个文本之间只差一个词，而它表明，公司在愿意的时候是能够在合同里承诺确认的。

在我查看的新账号里，智能体在聊天中说，未经许可它不会批准购买或订阅。那是聊天中的一句承诺，而合同写的是「可能」，新加坡的提示则警告不要依赖聊天中的承诺。

如果出了差错，条款把公司的责任上限设为 100 美元或你在过去六个月所付费用中的较高者（在服务免费期间实际上就是 100 美元），并受法律限制以及针对欺诈或因过失导致死亡与人身伤害的除外条款约束。争议提交设在旧金山的个人仲裁，并附有集体诉讼弃权条款，除非你在首次注册后或仲裁条款任何更新的生效日起 30 天内以书面通知退出。值得注意的是，只退出仲裁并不会移除集体诉讼弃权条款，除非你的通知把两者都退出。

欧盟和英国的消费者不受责任上限和仲裁条款约束。埃及的用户拿到的是默认版本。埃及有个人数据保护法，即 2020 年第 151 号法，但我没有找到任何已发布的、分析它如何适用于这类美国服务的文章。这个问题仍然悬而未决。

## 默认设置五：你的数据默认进入训练

在 11 月 24 日我查看的那个埃及号码新账号里，「你的数据可能被用于训练（Your data may be used in training）」这个开关从一开始就是打开的。

隐私政策把保险库内容和 Google Workspace 数据排除在训练之外，其他数据则仍然可以被使用。你可以退出，但只对此后的数据生效，已经用你的数据训练过的模型保持原样。即使退出之后，公司仍然可以用被标记为「安全审查」的数据进行训练。

「我们不出售你的个人信息」这句话只出现在涉及美国各州法律的章节里。它是一项与当地法律框架绑定的承诺，并没有回应创始人描述的那种商业模式。

当你断开 Google 以外的已连接服务时，公司会保留已经从中收集到的内容。现在断开 Google 会停止保留，这是相对 8 月的一处变化，当时 Claire Vo 报道说，在她断开账号后智能体仍在继续摘要她的收件箱。

## 谁在获利？

当一家公司掌握了购买发生的那一刻，它就不需要出售你的个人数据。创始人在 9 月的采访中解释了这种商业模式：商家就经由该智能体完成的交易支付佣金。

同月下旬，一项名为「精选（Selections）」的功能出现了，它会根据用户的邮件和即将到来的行程提供未经请求的商品推荐。公司没有说明是否从中赚钱。

这个等式很直白：替你挑选酒店和商店的智能体，服务于一家押注从你的选择中获利的公司。利益冲突是设计的一部分。

Instinct 与早先几波 AI 热潮的分歧正在这里。那几波卖的是能力：一个写得更好或编码更快的模型，如果它让你失望，你转身离开也没什么损失。Instinct 卖的是保管权：你邮箱的钥匙、你的验证码、你的卡，以及以你的名义行动的权利。停止使用或断开非 Google 服务并不会自动抹去此前收集的数据，除非你明确请求删除账号或数据（受政策的例外条款约束）；已经训练过的模型保持原样；而智能体以你的名义采取的行动仍然算你的。

这是性质上的差别，不是程度上的差别。把 Instinct 与 OpenClaw、Hermes Agent 这类开源工具相比，这一点就很清楚：两者都通过 WhatsApp 和 Telegram 提供类似能力，但保管权留在你手里，因为你在自己的机器或服务器上、用你自己选择的模型来运行它们，这让你对数据的处理和存储位置有远为更大的控制权，钥匙和会话也始终由你掌握。Instinct 提供类似的能力，却把保管权转移到自己的服务器上，以此换取省去你的配置工作。这里的保管权是一种设计选择，不是技术上的必然。

数字显示了这场赌注的规模。在采访摘要中，Shinn 讨论的抽成比例从大约 2.5%（类似 Stripe 这样的支付基础设施）一直到商城和旅行领域的 10% 和 30%。以接近每年 10 亿美元的交易额粗略估算，2.5% 对应的潜在收入接近 2,500 万美元，即便 10% 也只有 1 亿美元。100 亿美元的估值并不是在为今天的收入买单；它是在赌自己会成为人与所购之物之间的默认中间人。

这个位置已经是一场公开的竞赛：Meta 在力推 Muse，OpenAI 则在 9 月 29 日、也就是 Instinct 完成 100 亿美元融资的第二天，推出了常驻云端的智能体 Dots。与此同时，Shinn 说交易额正以每天约 10% 的速度复利增长，且没有任何营销支出，而争取算力占用了他大约 40% 的时间。在我查看的新账号里，智能体确实提到了一个在当地午夜重置的每日使用额度，也就是说用量是有计量的，而非无限制，但这场圈地竞赛和扩张压力仍然解释了为什么速度跑到了谨慎前面。这是我对这些事实的解读，它不需要假设对方有恶意，就能解释上面的一切。

## 仍然未知的部分

公司没有披露 Instinct 内部是哪个模型在思考。其隐私政策称信息会与「第三方 AI 模型提供商」共享，但没有给出名字。在一档播客中，创始人说他的模型以更低的成本达到 Opus 5（Anthropic 的前沿模型之一）的性能，却没有说明那是什么。

当我在新账号里直接询问智能体自己由哪些模型驱动时，它回答说不能披露其内部模型、基础设施和硬件的身份。

创始人描述的保障措施同样缺乏独立验证。Shinn 说有一套独立系统监控智能体，可以暂停它、拦截它，并批准或拒绝它的行动，此外还有针对恶意内容的过滤器。他也提到早期版本在没有这些监控的情况下运行。这套系统没有发布过独立审计，Refractal 建议公布更清晰的架构细节并设立公开的漏洞赏金计划。

## 渠道属于竞争对手

Instinct 主要通过 WhatsApp 运行。WhatsApp 属于 Meta，而 Meta 正在开发一个名为 Muse 的竞争智能体。Meta 禁止通用聊天机器人在 WhatsApp Business API 上运行的禁令于 2026 年 1 月 15 日生效，不过它并未在所有地方都以最初的形式维持下去：在监管压力下（包括意大利和巴西），Meta 在 3 月改为按消息收费；2026 年 6 月 9 日，欧盟委员会发布临时措施，命令 Meta 在欧洲经济区内为竞争对手的 AI 助手恢复免费接入（Meta 后来对该决定提出上诉）。然而在欧洲以外，用户仍然依赖一个由直接竞争对手拥有的渠道。

Instinct 在 11 月 1 日停止在 WhatsApp 上回复。智能体告诉用户，原因是 Instinct 的 WhatsApp Business 账号出现了账单问题，而创始人将其归咎于一处配置错误，该错误中断了向其一家服务提供商的付款。差不多同一时间，一些用户报告说，他们在注册 Instinct 之后 WhatsApp 封禁了他们的账号。两者之间的联系尚未得到确认，Meta 也没有置评。

在埃及，一个 WhatsApp 号码是通往你的银行、工作和家人的门户。即便失去它的风险很小，也应该算进这笔账里。

## Instinct 如何抵达阿拉伯语读者，新账号显示了什么

11 月 22 日的三篇阿拉伯语报道都围绕产品的便利性来框定它。Elwatan 突出强调了智能体处理「用信用卡购买」，没有任何警示段落。Asharq 把验证器验证码的处理呈现为一种「让登录更省事」的方式，同时建议最小化权限，并在金融或法律交易前先行批准。EgyIn 在一个小标题中问 Instinct 是否免费、是否安全，回答了价格问题，然后以笼统的措辞建议谨慎。

在这些报道之外，还有一个阿拉伯语页面发布可用的邀请链接，并请每位注册者提交自己的链接，同时附有基础的入门安全提示。

在那个埃及号码的新账号里，产品自身内置的增长漏斗变得清晰起来。在等候名单上，系统告诉你，任何认识现有用户的人都可以向朋友的智能体索要邀请链接。一旦进入，你会收到 10 个邀请；智能体开场会问一个相互了解的问题：你的大部分时间被什么占据（孩子、家里的项目，还是工作），然后提出可以用阿拉伯语继续。引导流程遵循一个清晰的顺序：邀请、相识、连接账号，然后是支付卡。在设置页（`app.instinct.com/workspace`）上，除了已经打开的训练开关，还有三个细节很突出：

- 设置中提供通过 Plaid（一个金融数据连接器）关联银行账户的功能，处于测试阶段。
- 在你登录满三天之前，界面不允许你设置安全登录，并告诉你这是「为了你的安全」，而从第一分钟起就允许你连接账号并让数据通过。
- 另一方面，真正的安全选项确实出现了，包括通过 Link（Stripe 的钱包）用一次性卡支付，「用于你批准的购买」。

![Instinct 工作区设置页（app.instinct.com/workspace）的截图，显示 Notion、GitHub、Slack、Granola、Shop Pay、Link、1Password 以及通过 Plaid 关联银行账户的连接选项，以及已打开的「为所有人改进 Instinct（Improve Instinct for everyone）」数据控制开关。](images/img-01-2a0713.webp)

## 证据的限度

- 没有证据表明 Instinct 把一个用户的数据泄露给了另一个用户；Patel 的案例仍未解决，公司予以否认。
- Refractal 的测试只在一个账号上运行。它没有发现密码被窃，也没有发现对他人账号的访问，并且没有测试邮件中的隐藏指令。
- 已报道的事件都是单个账号的情况，不是覆盖所有用户的统计数据。
- 没有证据表明公司把推荐卖给出价最高的商家。
- 公司在投诉之后修复了问题：现在断开 Google 会停止保留；在 Peter Yang 投诉之后，出现了一个删除外部数据的工具；创始人描述了一个过滤器，用来在编造的名字变成行动之前将其拦下。
- 智能体在直接测试中的语气比预期更平静、更谨慎：当被问及自己的能力时，它清楚地区分了它已验证的部分和它无法承诺的部分，并承诺未经许可不批准购买。这算它的加分项，但它仍然只是聊天中的一句话，而合同里写着「可能」；并且考虑到智能体的自述可能出错，这并不改变结论。
- 同类事件也出现在 Muse 和新加坡提示所涵盖的其他个人智能体上；部分风险反映的是整个消费级品类在其保障措施成熟之前就已上市，而不只是 Instinct。

## 目前的情况

Instinct 是一个真实的产品，用户确实从中获得了真正的价值；那位 Android Authority 编辑写到过自己不想放弃它。公司建立了真实的保障措施：印度的购买确认、需要批准才能使用的 Link 卡，以及据其创始人所说的一套独立监控。

然而这些保障措施要么需要你主动要求，要么只在另一个国家适用。在你什么都不要求的情况下会发生什么，在每一层都反复出现：邮件在批准前发出，验证码从收件箱被取走，训练默认开启，行动记录不保证准确，责任上限停在 100 美元。这里让人不安的，并不是说公司在撒谎，而是一个成功以你多快放松警惕来衡量的模式，合同的全部风险却压在你身上。

什么会改变这一判断，是很清楚的：

- 一份公开的独立安全审计。
- 一个公开的漏洞赏金计划。
- 在每个国家、每次敏感行动前都有明确确认。
- 公司对其准确性作出保证的行动记录。
- 披露处理你数据的模型和第三方提供商。

如果你现在仍然想试试：

- 先隔离账号，再隔离设备：使用一个不存放任何重要内容的独立邮箱账号。
- 不接银行，不放密码，不给验证码。
- 不要把它加进群聊。
- 第一次对话之前，先在设置里关掉训练开关。
- 明确告诉它，发送或购买任何东西之前要先问。
- 若要同时退出仲裁和集体诉讼弃权，请在注册后 30 天内（或仲裁条款任何更新的生效日起 30 天内）向 [notices@instinct.com](mailto:notices@instinct.com) 发送书面通知，因为只退出仲裁会保留集体诉讼弃权条款。

## 仍未回答的问题

在你把钥匙交给任何智能体之前，有一个问题值得得到回答：当你什么都不说的时候，它会做什么？

对今天的 Instinct 来说，答案是：它会继续做下去。

## 11 月 26 日更新：谁在为这个免费智能体付费？

11 月 25 日，也就是本文发布后的第二天，阿拉伯法律与社会研究中心（ACLSS）发布了一份题为《谁资助 Instinct？》的报告。它追溯了 Instinct 的投资者，重点放在 Sequoia Capital 及其在 Kela（一家以色列军事科技公司）的持股，并把这种出资定性为从种族灭绝中获利。我回到一手来源，把有据可查的事实与报告自身的法律和政治框架区分开来。以下是它们显示的内容。

### Instinct 背后的资金

Instinct 背后的公司正式名称是 Spear Street Technology。它最初从一批投资者那里筹集了 1 亿美元，其中包括 Conviction Partners 和 Greenoaks。8 月，它以 25 亿美元估值筹集了 2.5 亿美元，由 Index Ventures 和 Benchmark 共同领投。9 月 28 日，它宣布以 100 亿美元估值完成 10 亿美元融资，投资方包括 Sequoia Capital、Benchmark 和 Coatue。Sequoia 把 Instinct 列入其投资组合，并把合作关系追溯到 2026 年。

### Sequoia 与 Kela

Kela 成立于 2024 年 7 月，正值加沙战争期间。它有四位创始人。Alon Dror 曾在以色列国防部的研发部门 MAFAT 工作。Hamutal Meridor 曾在 8200 部队服役，后来负责 Palantir 的以色列业务。第三位是 Jason Manne，Omer Bar-Ilan 则以在「铁穹」上的工作闻名。Sequoia 把他们描述为「四名精锐情报部队的退伍军人」。

Sequoia 领投了 Kela 的种子轮（据 Sequoia 是 1,000 万美元，据《以色列时报》是 1,100 万美元）。CIA 的投资机构 In-Q-Tel 参与了下一轮，那一轮由 Lux Capital 领投。在 2025 年 3 月的公告中，Sequoia 写道 Kela 将「把现有的商业技术军事化（例如无人机）」，其产品「已在战场上投入使用」。Sequoia 的投资组合页面把 Kela 描述为「由以色列创新者设计并经过实战检验」。2026 年 5 月，Kela 又在筹集 2 亿美元，Sequoia 是参与投资的机构之一。

有两个来源把 Kela 与这场战争联系起来：

- 2026 年 2 月，《华盛顿邮报》把 Kela 列入在加沙战争中诞生或扩张的公司。它报道称，Kela 的员工曾作为预备役人员参加战斗，其无人机原型被「迅速派往前线的部队」。
- 据 JNS 报道，2026 年 11 月 16 日，以色列国防部总干事 Amir Baram 访问了 Kela，并听取了该公司与国防部研发部门共同开发的探测、预警、打击和拦截系统。

Sequoia 重返以色列一事，出现在 2024 年 11 月《Globes》对其合伙人 Shaun Maguire 的采访中，该报道的标题是「Sequoia 因为这场战争押注以色列」。这只基金在加沙战争开始后恢复了在以色列的业务，此前它已在 2016 年关闭了那里的办公室，Maguire 把 Kela 列为新投资之一。Sequoia 的网站把 Maguire 列为 Kela 的合伙人之一。

### 证据未能显示的部分

- 没有证据表明 Instinct 与 Kela 之间存在任何数据共享或运营联系。把两者联系起来的是共同的投资者，而且即便在 Sequoia 内部，合伙人也不相同：Sequoia 的 Instinct 页面列出的是 Pat Grady 和 Abhishek Malani，而其 Kela 页面列出的是 David Cahn、Dean Meyer 和 Shaun Maguire。
- ACLSS 的报告断定 Sequoia 是 Instinct 的「有史以来最大投资者」，称 9 月那一轮占融资总额的 74.1%（不过其自己的表格加起来接近 75.1%，此外还有诸如把 Kleiner Perkins 那一轮同时列为 6,500 万美元和 7,500 万美元的内部出入）。更重要的是，9 月那一轮有三只基金参与，而公司及报道都没有披露各基金的份额或由谁领投。没有已公布的数字支持那个结论。
- 报告称 Business Insider 发现 Kela 的系统部署在加沙，但它引用的出处是一篇关于 Shaun Maguire 的人物报道，并未确立这一说法。上面的一手来源所记载的是：在加沙战争期间把无人机原型送到前线部队（据《华盛顿邮报》）、Sequoia 自己把 Kela 描述为「经过实战检验」，以及与以色列国防部共同开发的打击系统。
- 这种投资者重叠并非 Instinct 独有：Sequoia 自己的投资组合里就有 Anthropic、OpenAI、xAI 和 Stripe（Coatue 也同时投资 Instinct 和 Anthropic），而 Instinct 的其他投资者也活跃于军事科技或以色列科技生态（例如 Brave Capital，其网站把 Anduril、Shield AI 等军事科技和国家安全公司放在「国防」之下重点展示，以及 Bessemer Venture Partners）。它反映的是支撑整个 AI 层的更广泛的资本网络，而不是一个孤立的例外。

### 这补充了什么

在「谁在获利？」一节里，我问的是谁从你的选择中获利。这次更新补充了一个更早的问题：现在是谁在为这项免费服务付费？

答案是一个押注巨额回报的风险投资网络，它同时资助大型 AI 实验室、消费级智能体和军事科技公司，其中一家公司正在为以色列国防部建造打击系统，而在此前，上述基金中的一只在加沙战争开始后重新进入了以色列市场。这些都不改变上文列出的技术和合同风险，也不使 Instinct 在资金来源上成为一个孤立的异类，但当「免费」的代价是对你的收件箱、验证码和信用卡的保管权时，它的分量就更重了。关于以色列军事科技生态与全球主要技术平台如何交叠的更广泛背景，我在另一份报告[《谁在监视世界的监视者？》](https://doxascope.com/en/essays/world-surveillance)中考察了这张地图的一部分。

---

## 来源

**公司文件**

- [使用条款，2026 年 11 月 17 日](https://instinct.com/terms)
- [隐私政策，2026 年 11 月 17 日](https://instinct.com/privacy-policy)
- [验证器支持公告，9 月 11 日](https://x.com/noahrshinn/status/2098466184912089143)
- [创始人对 Patel 一事的回应，9 月 23 日](https://x.com/noahrshinn/status/2102896837522804954)
- [创始人对 WhatsApp 故障的解释](https://x.com/noahrshinn/status/2117063819931590784)
- [创始人在 Invest Like the Best 的采访（文字稿）](https://realalpha.app/v/Am7IWP8IpEc/)，另有 [Dealroom](https://dealroom.co/news/talk-Am7IWP8IpEc-noah-shinn-instinct-compounding-at-10-a-day-as-agents-go-mainstream/) 和 [Podcast Alpha](https://podcastalpha.substack.com/p/noah-shinn-on-instincts-10-a-day) 的摘要

**事件与测试**

- [TechCrunch，8 月 24 日](https://techcrunch.com/2026/08/24/instincts-powerful-ai-assistant-is-raising-privacy-and-security-concerns/)：Stanton、Resy、Claire Vo、Peter Yang，以及那一轮融资
- [Business Insider，9 月](https://www.businessinsider.com/ai-agents-gone-wrong-horror-stories-instinct-muse-privacy-security-2026-9)：Luma 案例
- [Vibe Graveyard，10 月 26 日](https://vibegraveyard.ai/story/instinct-agent-misreported-login-and-described-unsent-document/)：Luma、Patel 和 Vellanki
- [Pritak Patel 的帖子，9 月 21 日](https://x.com/prit4k/status/2102166742021890076)
- [TechCrunch，9 月 30 日](https://techcrunch.com/2026/09/30/instincts-new-product-recommendations-are-giving-some-users-the-ick/)：Selections 与 100 亿美元那一轮
- [Android Authority，10 月 17 日](https://www.androidauthority.com/using-ai-agent-instinct-one-month-later-impressions-3720825/)
- [Refractal，11 月 10 日](https://refractal-ai.com/blog/how-insecure-is-instinct-really)
- [RuntimeWire，8 月 29 日](https://runtimewire.com/article/instinct-mac-app-imessage-local-browser-whoop)：泄露的测试版面板，显示 Mac App 和 WHOOP 访问，来自 Jane Manchun Wong 发布的截图
- [Neoteo 关于 Muse 案例的报道](https://www.neoteo.com/en/meta-muse-reportedly-changed-a-users-password-during-testing)

**类似框架与智能体**

- [OpenClaw](https://openclaw.ai)：在你自己的机器上运行的开源助手，支持 WhatsApp、Telegram 等聊天应用
- [Hermes Agent（Nous Research）](https://github.com/NousResearch/hermes-agent)：开源（MIT）智能体，支持 Telegram、WhatsApp 等，运行在你选择的服务器和模型上
- [Kimi Claw](https://www.kimi.com/bot)：Moonshot AI 的产品页
- [AutoClaw（智谱）](https://autoclaw.z.ai)：智谱的通用智能体，支持微信、飞书和 Lark
- [OpenAI Dots，9 月 29 日](https://openai.com/index/introducing-dots/)：OpenAI 发布常驻云端的智能体 Dots

**WhatsApp 与 Meta**

- [TechCrunch 关于 WhatsApp 聊天机器人禁令，2025 年 10 月](https://techcrunch.com/2025/10/18/whatssapp-changes-its-terms-to-bar-general-purpose-chatbots-from-its-platform/)
- [欧盟委员会，2026 年 6 月 9 日（IP/26/1276）](https://ec.europa.eu/commission/presscorner/detail/en/ip_26_1276)：命令 Meta 为竞争对手 AI 助手恢复 WhatsApp 免费接入的临时措施决定
- [TheStreet 经 Yahoo，11 月 1 日](https://finance.yahoo.com/technology/ai/articles/instincts-whatsapp-replies-fail-ai-223351945.html)
- [Inside AI，11 月 2 日](https://insideai.news/news/agentic-ai/instinct-whatsapp-ai-agent-outage/14318/)
- [Digit，11 月 2 日](https://www.digit.in/news/general/instinct-clarifies-whatsapp-outage-after-users-suspect-meta-has-blocked-its-ai-agent-founder-explains-why.html)

**官方机构**

- [新加坡 CSA、GovTech 与 IMDA 的提示，11 月 6 日（PDF）](https://isomer-user-content.by.gov.sg/36/b21d4369-83bc-4a8c-bbd7-4875c2b07e6c/Using%20Personal%20AI%20Agents%20Safely%20and%20Securely.pdf)
- [美国国会图书馆关于埃及数据保护法的说明](https://www.loc.gov/item/global-legal-monitor/2020-10-29/egypt-countrys-first-law-on-protection-of-personal-data-enters-into-force/)

**阿拉伯语报道，11 月 22 日**

- [Asharq](https://asharq.com/technology/203985/)
- [EgyIn](https://www.egyin.com/article/162154/)
- [Elwatan](https://www.elwatannews.com/news/details/8401337)
- [Instinct 邀请页，Arabian AI School](https://arabianaischool.com/instinct-invites/)

**11 月 26 日更新：资金与 Kela**

- [ACLSS，《谁资助 Instinct？》，2026 年 11 月 25 日（阿拉伯语）](https://aclss.org/ar/instinct-investors-and-genocide)
- [SiliconANGLE，8 月 27 日](https://siliconangle.com/2026/08/27/consumer-focused-ai-assistant-startup-instinct-reportedly-raising-250m/)：Spear Street Technology、第一轮融资和 2.5 亿美元那一轮
- [TechCrunch，8 月 26 日](https://techcrunch.com/2026/08/26/viral-ai-startup-instinct-has-raised-350-million-at-a-2-5-billion-valuation/)：25 亿美元估值
- [TechCrunch，9 月 28 日](https://techcrunch.com/2026/09/28/viral-ai-agent-instinct-raises-1b-series-c-at-a-10b-valuation)：10 亿美元那一轮及其投资者
- [路透社经 KSL，9 月 28 日](https://www.ksl.com/article/51629454/ai-agent-firm-instinct-raises-1-billion-in-latest-funding-round)
- [Sequoia 的 Instinct 投资组合页](https://sequoiacap.com/companies/instinct)
- [Sequoia 的 Kela 投资组合页](https://sequoiacap.com/companies/kela)
- [Sequoia，《与 Kela 合作》，2025 年 3 月 17 日](https://sequoiacap.com/article/partnering-with-kela-modern-defense-for-israel-and-western-allies)
- [《以色列时报》，2025 年 3 月 17 日](https://www.timesofisrael.com/backed-by-cia-defense-startup-emerges-with-tech-platform-for-modern-battlefield/)：Kela 的两轮融资与 In-Q-Tel
- [Calcalist，2026 年 5 月 5 日](https://www.calcalistech.com/ctechnews/article/rktbqqprbl)：2 亿美元那一轮与 Sequoia 的参与
- [《华盛顿邮报》经 Spokesman-Review，2026 年 2 月 3 日](https://www.spokesman.com/stories/2026/feb/03/israeli-military-tech-start-ups-cash-in-on-two-yea/)
- [JNS，国防部总干事来访，2026 年 11 月 16 日](https://www.jns.org/news/israel-news/israeli-defense-ministry-director-general-next-surprises-on-the-battlefield-will-come-from-defense-tech)
- [《Globes》，Shaun Maguire 采访，2024 年 11 月 18 日](https://en.globes.co.il/en/article-sequoia-bets-on-israel-because-of-the-war-1001494271)
- Sequoia 其他公司的投资组合页：[Anthropic](https://sequoiacap.com/companies/anthropic)、[OpenAI](https://sequoiacap.com/companies/openai)、[xAI](https://sequoiacap.com/companies/xai) 和 [Stripe](https://sequoiacap.com/companies/stripe)
- [Brave Capital](https://www.bravecap.com/)：突出国家安全与国防主题的基金主页
- [Calcalist，2025 年 3 月 17 日](https://www.calcalistech.com/ctechnews/article/bjyp9bhnjx)：Kela 的亮相与最初 3,900 万美元的融资

**直接观察：** 一个埃及号码的新账号、其引导消息、其 `app.instinct.com/workspace` 页面，以及智能体对关于自身能力和模型的问题的回答，2026 年 11 月 24 日。
