---
title: "dots 隐私中心"
linkTitle: "dots 隐私中心"
date: 2026-12-02
originalTitle: "dots Privacy Center"
sourceUrl: "https://openai.com/security-and-privacy/dots-privacy/"
author: "OpenAI"
publisher: "OpenAI"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-03
dateNote: "页面不标日期；2026-12-02 官方发布文《Bringing dots to more people in ChatGPT》宣布新设该页面，按宣布日期记"
tags: [安全, 隐私]
products: [dots]
---

{{< source-info >}}

**收录说明**：直接下载取文；页面不标日期，按宣布日期记。「Protections are built in」一节的六张卡片是点击展开的详情，原文从页面内嵌数据中还原，卡片内链按内嵌数据补上（「Learn more about these protections」一处未找到链接地址，保留文字）；页首头图已下载到 images/。原文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：OpenAI 新设 dots 隐私中心，集中说明 dot 能访问什么、用户如何控制、信息如何使用与内置保护。页面写道 dot 只能使用已连接的应用与已授予的权限，后台研究为只读，不能发邮件、改应用或控制电脑与浏览器；用户可用自定义指令、审批与 Activity 视图管理 dot 的行为。信息使用方面，用户可选择是否让数据用于改进模型，后台研究记录与笔记默认不直接用于训练，记忆可关闭、dot 与记忆可随时删除。内置保护包括 dot 自有的云端计算机、Auto-review 安全检查、加密与访问限制、密码与支付信息不经过 dot，以及防范网站诱导 dot 分享私密文档的检查；另可开启多重验证。

**保留理由**：这是 12 月 2 日与 Plus 开放同步推出的 dots 隐私集中说明页，首次系统汇总访问控制、数据使用与内置保护，并披露后台研究不用于训练等细节；已收的隐私 FAQ 与安全设计文未以同一结构覆盖这些内容。

---

你的 dot，按你的方式来

你的 dot 帮你掌握各种事务，在 ChatGPT 中完成更多工作，并内置了隐私选择与保护。了解如何管理你的 dot 可以访问和做什么，以及你的信息如何被使用。

[了解 dots](https://chatgpt.com/features/dots/)[不使用 dots？进一步了解你的隐私](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs)

![](images/img-01-cad4c0.webp)

## 选择你的 dot 可以访问什么

你的 dot 可以使用你已经连接到 ChatGPT 的应用，但仅限于你授予的权限。由你选择连接哪些新应用和设备，并且可以随时更改权限或断开连接。内置的防护措施会限制你的 dot 自行可以访问和做什么。

#### 决定连接哪些应用

连接应用可以帮助你的 dot 为你做更多事，例如注意到你的收件箱里有一张即将过期的优惠券。

你的 dot 可以使用你现有的 ChatGPT 应用连接。连接哪些新应用由你决定。

你可以随时在 [插件（Plugins）标签](https://chatgpt.com/plugins) 中管理或断开你的应用。

[了解如何连接和管理应用](https://help.openai.com/articles/20001494-connecting-and-managing-app-accounts-in-chatgpt)

#### 选择是否连接你的计算机

你的 dot 可以在云端的自己的计算机上完成工作。如果你希望它打开保存在你计算机上的文件，或在桌面应用中更新一份演示文稿，你需要先连接你的计算机。

如果你连接了它，只要你的计算机在线且 ChatGPT 桌面应用处于打开状态，你的 dot 就可以经你许可使用你的文件、工具和浏览器。

访问你的屏幕、摄像头或麦克风需要你在设备设置中授予权限。你可以随时断开你的计算机与 dot 的连接。

[了解如何连接或断开你的计算机](https://help.openai.com/articles/20001530-getting-started-with-your-dot)

#### 对 dot 自行操作的防护措施

你的 dot 可以在对话之间查找有用的信息，例如在 Gmail 中查找航班确认邮件，以提醒你航班延误。但当你的 dot 在后台做研究时，它不能发送电子邮件、在你的应用中做更改，或控制你的计算机或浏览器。

[了解如何管理进行中的和已排期的工作](https://help.openai.com/articles/20001530-getting-started-with-your-dot)

## 掌控你的 dot 做什么

为你的 dot 设定规则，选择它何时需要你的批准，并随时介入。

#### 设定你自己的规则

通过自定义指令（Custom Instructions），你可以告诉你的 dot 你希望它如何工作。例如，你可以让它起草邮件，但在发送前总是先与你确认。你可以随时更改你的规则。

请仔细检查重要或敏感的工作。内置的安全保护始终生效。

[了解如何设定和更新你的 dot 的指令](https://help.openai.com/articles/20001530-getting-started-with-your-dot)

#### 审阅并批准操作

由你选择你的 dot 可以自行处理哪些日常任务，例如更新日历事件。

你也可以为单个应用设置权限，例如允许你的 dot 读取你的邮件但不能发送。

对于敏感步骤，例如更改密码或转账，你的 dot 会把控制权交还给你。

[了解如何管理权限、审批和自定义指令](https://help.openai.com/articles/20001530-getting-started-with-your-dot)

#### 查看你的 dot 在做什么

在桌面应用的 Activity 视图（Activity View）中跟踪你的 dot 的工作。你可以看到它做完了什么、正在做什么，以及接下来要做什么。

你可以随时给你的 dot 新的指令、改变它的方向，或让它停止。

[了解如何审阅工作、管理已排期的任务并接手](https://help.openai.com/articles/20001530-getting-started-with-your-dot)

## 决定你的信息如何被使用

你选择你的数据是否帮助改进 ChatGPT，也可以引导你的 dot 记住什么。我们不会出售你的个人信息，也不会与广告商共享你的对话。

#### 选择你的数据是否帮助改进 ChatGPT

你决定你与 dot 的对话和工作是否帮助改进 ChatGPT。

你可以随时在**设置 > 数据控制**（Settings > Data Controls）中关闭「为所有人改进模型」（Improve the model for everyone）来选择退出。

我们的模型被设计为学习关于世界的知识，而不是了解私人个体。我们尽可能从训练数据中移除可能识别个人身份的信息。我们不会直接用后台研究线程或它们生成的笔记来训练我们的模型。如果 dot 把这些线程或笔记中的信息带入一段符合条件的对话或任务，这些信息可能会被用于训练，具体取决于你的设置。

[了解你的数据如何被用于改进我们的模型](https://help.openai.com/articles/5722486-how-your-data-is-used-to-improve-model-performance)

[查找并管理你的模型改进设置](https://help.openai.com/articles/7730893-data-controls-in-chatgpt)

#### 引导你的 dot 记住什么

你的 dot 会学习你的偏好和日常习惯，以便按你的方式把事情办成。它会从你的对话以及 ChatGPT 已经了解的关于你的信息中学习。例如，它可以在规划饮食时记住你的饮食限制。

你可以问你的 dot 它记住了什么，在事情发生变化时告诉它，或让它不要使用某些信息。

你可以在 ChatGPT 中关闭 Memory，以阻止新的记忆在 ChatGPT 和你的 dot 之间共享。你的 dot 仍然可以使用它已经知道的信息，并从与它的对话中学习。

[了解记忆如何与你的 dot 配合工作](https://help.openai.com/articles/20001529-dots-privacy-security-and-safety-faqs)

#### 删除你的 dot 及其记忆

你可以随时删除你的 dot。只要你保留你的 dot，它就可以记住你对话和已连接应用中的信息。

[了解删除你的 dot 后会发生什么](https://help.openai.com/articles/20001529-dots-privacy-security-and-safety-faqs)

## 内置保护

我们把你的 dot 设计成在为你工作时帮助保障你的信息安全与私密。

#### 你的 dot 在它自己的安全计算机上工作

你的 dot 在云端有自己的计算机，除非你选择连接，否则它无法访问你的个人计算机。内置的防护措施限制你的 dot 可以访问什么，并帮助降低错误造成的影响。

#### 安全检查帮助你的 dot 遵循你的指令

你的 dot 内置了检查，帮助它做你要求的事，并避免有害操作。一个名为 Auto-review 的独立安全系统会在某些操作发生前进行检查。例如，如果你让 dot 起草一封邮件但不要发送，这些检查会帮助阻止它把邮件发出去。

我们持续改进这些保护以降低风险，尽管它们无法完全消除风险。

#### 我们帮助保障你的信息安全

我们使用加密来帮助防止他人在未经许可的情况下读取你的信息，无论是存储时还是传输时。

我们还限制谁可以访问你的信息，定期测试我们的安全防护，并留意可疑活动，以帮助保障你的账户安全。

#### 你可以让密码和支付信息保持私密

当你的 dot 需要你登录一个受支持的网站时，它会暂停，让你私下输入密码，而你的 dot 看不到密码。你也可以把密码保存在 ChatGPT 的密码管理器中，这样就不必每次输入。

使用 ChatGPT Wallet，你的 dot 可以代你购买，而看不到你的卡号信息。每笔购买都由你在 dot 下单前审阅并批准。ChatGPT Wallet 目前在美国的 dots 中提供。

为了让密码和支付信息保持私密，请使用这些功能，而不要在聊天、文件或你的 dot 可以访问的应用中直接分享它们。

[了解你的 dot 如何处理密码](https://help.openai.com/articles/20001529-dots-privacy-security-and-safety-faqs)

[进一步了解 ChatGPT Wallet](https://help.openai.com/articles/20001654-making-purchases-with-chatgpt-wallet)

#### 我们帮助你的 dot 识别并避开网络威胁

内置的防护措施帮助保护你的私人信息免受网络威胁。

例如，如果某个网站试图诱骗你的 dot 分享一份私密文档，安全检查会帮助阻止它这样做。

进一步了解这些保护

#### 你可以为账户增加额外保护

除了我们内置的安全保护，你还可以开启多重验证（multi-factor authentication），增加一层安全保障。即使有人通过钓鱼骗局拿到了你的密码，这也能帮助保护你的账户。

[了解如何设置多重验证](https://help.openai.com/articles/7967234-managing-multi-factor-authentication-mfa)

## 对 dots 隐私还有更多问题？

进一步了解你的 dot 如何处理你的信息、你的隐私选择，以及内置的保护。

[阅读常见问题](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs)

## 更多隐私资源

[dots 隐私、安全与保障常见问题](https://help.openai.com/articles/20001529-dots-privacy-security-and-safety-faqs)

[我们如何把安全、保障与隐私构建进 dots](https://openai.com/index/how-we-build-safety-security-and-privacy-into-dots/)

[ChatGPT 隐私选择](https://openai.com/consumer-privacy/)

[隐私中心（Privacy Centre）](https://chatgpt.com/privacy-center?utm_source=chatgpt.com)

[OpenAI 隐私政策](https://openai.com/policies/privacy-policy/)
