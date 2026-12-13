---
title: "ChatGPT 智能体有了邮箱：五个注意事项"
linkTitle: "PCWorld：Dotmail 五个坑"
date: 2026-12-11
originalTitle: "ChatGPT agents have email now. Watch out for these 5 gotchas"
sourceUrl: "https://www.pcworld.com/article/3310794/chatgpt-agents-have-email-now-watch-out-for-these-5-gotchas.html"
author: "Ben Patterson"
publisher: "PCWorld"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-12
tags: [交互渠道, 安全, 隐私, 实测评测]
products: [dots]
dateNote: "页面显示 2026-12-11，结构化发布时间为 2026-12-10T17:22:36-05:00"
---

{{< source-info >}}

**收录说明**：直接下载后用 extract.py 抽取，去掉模板残留行与文末通讯订阅提示。作者为 PCWorld 高级作者（Prompt Mode 专栏），含其本人 dot 的有限实测。原文存于 original.md，已翻译。

**内容摘要**：作者指出 dot 邮箱的五点风险：通过自动审查后可不经草稿确认直接回复 To/Cc 全体；回复时会参考全部既往对话，可能带出敏感细节；已发出的邮件不随对话删除而消失；欧盟与英国外，邮件默认可能用于模型训练；转发邮件带来 prompt injection 风险。作者用自己的「BenBit」dot 做了有限实测，称其每次被诱导回复线程时都反复向作者确认、谨慎过头。

**保留理由**：Dotmail 事件已收官方帮助页与发布说明；本篇是首个带作者本人 dot 实测的媒体风险分析，训练数据默认开启与「回复参考全部对话」两点为既有存档未展开的角度。

---

## 在把你的 ChatGPT dot 加入邮件线程之前，有充分的理由再想想。

 endif; ?

![ChatGPT 邮箱](images/img-01-31103b.jpg)

图片来源：Ben Patterson/Foundry

个人 AI 助手有邮箱账号？这事其实已经存在好几个月了，现在 ChatGPT 的「dot」智能体也加入了收件箱大军。

有了自己的邮箱地址（你通过智能体的偏好菜单选择开启）之后，ChatGPT dot 可以读取并回复你发给它的邮件，包括带有抄送或密送收件人的邮件。

可能的用法之一（例如）是把会议邀请或议程转发给你的 dot，让它准备一份会前简报。你也可以发给它一份通讯邮件，让它逐条总结，或者对一封工作邮件回复全部，让你的 dot 给抄送的同事分配任务。

*欢迎阅读新一期 Prompt Mode，你的每周 AI 通讯。*

*我是你的主持人 Ben Patterson。每周在* Prompt Mode *上，我会奉上对我和你这样普通用户真正重要的 AI 趋势分析。请期待实用的 AI 技巧、对最新 AI 工具的亲身体验，以及——你猜到了——帮你充分发挥 AI 助手作用的提示词。*

*感谢阅读，如果你喜欢看到的内容，*[*就在这里订阅*](https://www.pcworld.com/newsletters/signup)*。*

ChatGPT 的 dot 邮箱（现已向 Pro 和 Business 用户提供，即将面向 Plus 账号推出）[带有一项关键保护措施](https://go.skimresources.com?id=111346X1569483&xs=1&url=https://help.openai.com/en/articles/20001732-set-up-and-use-your-dots-email&xcust=2-0-3310794-1-0-0-0-0&sref=https://www.pcworld.com/article/3310794/chatgpt-agents-have-email-now-watch-out-for-these-5-gotchas.html)：dot 只能接收来自其主人的消息。这意味着，如果你把 dot 加入一个邮件线程，而线程中有人回复了所有人，你的 dot 收不到这条消息。这也意味着 dot 不会收到垃圾邮件或其他乱七八糟的邮件（当然，前提是你自己的账号没被黑）。

即便有这道护栏，给你的 dot 开一个邮箱账号仍然有不少坑——再说一次，这个选项你完全可以跳过。

## 它可能不先问就回复所有人

如果你把 ChatGPT dot 加入一个邮件线程并向它提问，dot 可能不先给你看草稿就直接回复。

在文档中，OpenAI 说其自动审查功能要等到批准了 dot「打算发送」的内容、并核实了「收件人」和「抄送」栏中的收件人之后，才会让回复通过。但如果回复「通过了这些检查」，dot 的消息可能会立刻发出。

在我有限的测试中（ChatGPT dot 邮箱几天前才宣布），我自己的「BenBit」dot 谨慎得过了头，每次我试着诱导它回复某个邮件线程，它都要反复确认。但我不指望在将来的邮件往来中还能有这种程度的谨慎。

## 它可能回复出私人、敏感或意外的细节

当你的 dot 回复邮件时，它不只看线程本身，还会看你之前的所有对话，寻找任何相关的内容。

当你和 dot（或一般而言的 ChatGPT）一对一聊天时这没问题，但如果你的智能体在一串邮件往来中抖出某个不该说的细节，场面可能会很尴尬。

目前，ChatGPT 的自动审查功能——但愿如此——会在 dot 的邮件回复中留意私人或其他敏感细节。不过，我还是会再三考虑要不要让我的 dot 出现在一封全部门的消息里。

## 删除一封邮件不等于删除一段 ChatGPT 对话

当你在 ChatGPT 的线程里删除一个对话线程，噗——它就没了。但邮件一旦发出，它就在外面了，而 dot 发出的消息更是如此。

如果你的 dot 回复了一个邮件线程，它的回复会留在「收件人」或「抄送」栏中任何人的收件箱里，即使你从自己的账号删除了该邮件。

## 你的邮件可能被用作训练数据

默认情况下（欧盟和英国的用户除外），ChatGPT 会收集你的对话，用作未来 AI 模型的训练数据，其中也包括你与 ChatGPT dot 分享的任何邮件。

要避免 dot 收到的邮件被用于模型训练，务必在 ChatGPT 应用中关闭「为所有人改进模型」设置（设置 > 数据控制）。（译注：原文为 "To keep emails received by your dot being used for model training"，按上下文意为「为了避免 dot 收到的邮件被用于模型训练」。）

## 当心提示词注入

ChatGPT、Claude、Gemini 及其他 AI 模型都容易受到提示词注入（prompt injection）攻击：恶意指令（例如诱使你的智能体泄露个人信息的指令）被藏在文档、网页和其他文件里。

虽然最新的模型在检测和阻止提示词注入攻击方面有所改善，但恶意行为者也在用越来越精巧的提示词回应，包括藏在邮件消息里的提示词。除非发件人是你信任的，否则把邮件转发给你的 dot 时务必非常小心。

## 本周 AI 的其他消息

- 我用 AI 把一台 Kindle 改造成了天气显示屏，并[从中得到 6 个深刻教训](https://www.pcworld.com/article/3296181/i-turned-a-kindle-into-a-weather-display-with-ai-and-learned-6-hard-lessons-along-the-way.html)。（PCWorld）
- AI 有了一个新而令人担忧的把戏：用[我们无法理解的语言](https://www.pcworld.com/article/3309053/microsoft-says-ai-is-starting-to-think-in-a-language-we-cant-comprehend.html)思考。（PCWorld）
- 结果上周关于 AI 破解加密的虚惊并不是虚惊。但一些专家认为，[AI 去探查加密的弱点](https://www.pcworld.com/article/3306962/forget-copilot-breaking-encryption-is-exactly-what-i-want-ai-to-do.html)正是时候。（PCWorld）
- 一位业余天文学家借助一句简单的 Claude 提示词[发现了一颗新的矮行星](https://go.skimresources.com?id=111346X1569483&xs=1&url=https://www.scientificamerican.com/article/astronomer-discovers-new-dwarf-planet-with-anthropics-claude/&xcust=2-0-3310794-1-0-0-0-0&sref=https://www.pcworld.com/article/3310794/chatgpt-agents-have-email-now-watch-out-for-these-5-gotchas.html)。（Scientific American）
- 我的同事 Mark Hachman 试了又试，*又试*，想让一个本地 AI 模型[在他电脑上安装一款 Steam 游戏](https://www.pcworld.com/article/3307829/what-i-learned-from-12-hours-of-teaching-ai-to-click-install.html)。让 AI 点下「安装」按钮被证明是一项艰巨无比的任务。（PCWorld）

## 本周提示词：「你在忙什么」提示词

对于 ChatGPT dots、Claude Duet 和 Meta Muse 这类个人 AI 助手，我最大的抱怨是它们对自己在做什么缺乏透明度。说我控制欲强也行，但我就是想知道我的 AI 智能体在忙什么。

这就是为什么（在 Claude Code 和 Codex 的帮助下）我想出了[「你在忙什么」提示词](https://www.pcworld.com/article/3307821/i-asked-my-chatgpt-agent-what-it-does-when-im-not-looking-its-been-busy.html)，它要求你的 ChatGPT dot 或其他智能体详细列出它们所有的自动化任务，包括它们自己设置的。我在自己的 AI 助手上试了，得到了一些令人惊讶的结果。

## 这次就到这里！
