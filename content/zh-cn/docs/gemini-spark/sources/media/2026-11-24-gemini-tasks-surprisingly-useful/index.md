---
title: "Gemini 的新 AI 智能体出人意料地好用（如果你什么都用 Google 的话）"
linkTitle: "Lifehacker：Task 实测"
date: 2026-11-24
originalTitle: "Gemini's New AI Agent Is Surprisingly Useful (If You Use Google for Everything)"
sourceUrl: "https://lifehacker.com/tech/geminis-new-ai-agent-is-surprisingly-useful-if-you-use-google-for-everything"
altUrls: ["https://khanlist.com/story/geminis-new-ai-agent-is-surprisingly-useful-if-you-use-5874fa9f"]
author: "Khamosh Pathak"
publisher: "Lifehacker"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-11-28
tags: [实测评测, 持续执行, 记忆与上下文]
products: [gemini-spark]
---

{{< source-info >}}

**收录说明**：直接下载 Lifehacker 原文全文；原站地址由转载页（khanlist.com）的“Read the full article at Lifehacker”链接定位；正文中的邮箱地址在原页面经 Cloudflare 混淆，已按页面脚本解码还原为 gemini@google.com；头图与 5 张配图已本地化到 images/，站标与“You May Also Like”区块未收入。

**内容摘要**：Lifehacker 2026-11-24 的实测称，Spark 已改名 Task 并并入 Gemini 界面，作者认为它是受控版 AI 智能体，可在后台做不少事，尤其适合已深度使用 Google 生态的用户。收件箱管理方面，作者让 Task 找过去一周的营销邮件并代为退订、生成报告，但退订须经本人同意，且无法逐封取消勾选想保留的通讯，作者跳过了一组含银行邮件的 10 封邮件，最终在 Google Sheets 收到格式规范的报告；每日晨间简报则汇总重要邮件、日历约会和任务，提醒了文章截稿日、待审约稿、将到期的信用卡账单和临近假期。订阅管理方面，Task 先把当月咖啡订单汇总进 Google Sheets，又把付费订阅整理成一份清单，兼顾美元与印度卢比的币种差异、以卢比汇总，并给出平均月度成本等数据。价格监控与免费限制方面，作者让 Task 每日监控 Sony WH-1000XM5 的价格，Task 申请远程浏览器权限后打开亚马逊即被拦截，打开印度零售商 Croma 成功，但花了近一分钟才确认价格未跌破目标价；免费档每天只能运行一次、不能精确指定时间，同时最多 10 个任务，AI Pro 为 50 个，免费开放国家为印度、美国、加拿大、澳大利亚、日本、韩国。

**保留理由**：这是已收资料中唯一同时记录 Task 的 Gmail 自动化短板（退订须同意、不能逐封保留）、开放网站被拦截（亚马逊即时拦截、Croma 近一分钟）与免费档精确用量上限（每日一次、同时 10 个、Pro 50 个）的实测。

---

Gemini 的新 AI 智能体出人意料地好用（如果你什么都用 Google 的话）

![Gemini 的新 AI 智能体出人意料地好用（如果你什么都用 Google 的话）](images/img-01-286571.webp)

图片来源：René Ramos/Lifehacker/Google/Getty Images

Google 喜欢改名。最初的「Spark」现在在 Gemini 里叫「Task」，别和待办应用 Google Tasks 搞混。Google 把原本住在一个独立标签页里的 Spark AI 智能体并入了 Gemini 界面。Gemini Task 已在全球可用，对一些人来说完全免费。不过，有些功能仅限美国，而且当然，还要受相当严格的用量限制。它虽然不是 [ChatGPT Dots](https://lifehacker.com/tech/openai-just-announced-dots-its-take-on-metas-muse) 或 [Meta Muse](https://www.cnet.com/tech/services-and-software/metas-muse-mascot-agentic-ai-privacy-violations-security-data/ "open in a new window") 的替代品，但你可以把 Gemini Task 看作一个受控版的 AI 智能体，它在后台能做成不少事。

## 如何开始使用 Task

![Gemini Task 界面。](images/img-02-b65123.webp)

图片来源：Khamosh Pathak

要使用 Task，打开 Gemini 并新建一个聊天。你会看到「Chat」旁边有一个「Task」标签。切过去，然后开始写提示词。（这里还会出现一些建议选项。）输入你的任务或操作，按「发送（Send）」。如果你已经在 Google 账号里启用了个人智能（Personal Intelligence），并且连接了 Gmail、Google Drive 和 Photos 这类服务，这个功能的效果最好。之后你可以用「@Gmail」标记来使用你的 Gmail 账号，甚至使用第三方连接器。Task 原生支持自动化，所以你可以说「每天运行一次这个任务」，AI 就会把它加入你的「定时任务（Scheduled Tasks）」区块。

## Gemini Task 是管理收件箱的好办法

![确认退订邮件通讯。](images/img-03-f2e335.png)

图片来源：Khamosh Pathak

也许并不意外，Gemini Task 与 Gmail 配合得很好，不过即便在这里也有些古怪之处。我创建了好几个自动化来整理、管理和自动删除垃圾邮件。首先，我处理了营销垃圾邮件的问题。我让 Gemini 找出过去一周的营销邮件，代我退订，然后生成一份关于所有操作的报告。没有我的同意，它无法退订邮件，无论 Gemini 想退订的是一封还是十封。此外，也没有办法逐封取消勾选我想保留的邮件通讯。它建议的某些批次我同意了退订，另一些我跳过了，比如一组 10 封邮件，其中包含两封来自我银行的消息。任务完成后，我在 Google Sheets 里收到了一份格式规范的报告。

![Gemini 中的晨间简报。](images/img-04-49bcef.webp)

图片来源：Khamosh Pathak

当然，我做了每个 AI 演示都想让你做的那件事：我让 Gemini 为我生成一份每日晨间简报，突出所有重要邮件、日历约会和任务。以我的体验来说，它确实运行得很好。它提醒了我这篇文章的截稿日、收件箱里有几份待审的约稿、一张信用卡账单即将到期，以及附近有几天假期。

## 用 Gemini Task 替代第三方订阅管理工具

![Gemini Task 创建的 Google 表格。](images/img-05-3e858e.webp)

图片来源：Khamosh Pathak

Gemini 非常擅长从邮件中检索信息并采取行动。例如，我创建了一个自动化，收集我这个月的所有咖啡订单并把数据呈现在 Google Sheets 里。随后我让 Task 为我做一个订阅管理工具。不必为第三方应用付费，它花了几分钟就把我付费的服务汇总成一份清单。它甚至处理了币种差异（有些订阅以美元计，有些以印度卢比计），用卢比给我一份总计，还给出了平均月度成本之类的信息。

## Gemini Task 在开放网络上吃力

![Gemini 打不开亚马逊。](images/img-06-f9829b.webp)

图片来源：Khamosh Pathak

虽然 Gemini 能连接开放网络，但如今对 AI 机器人来说那是个相当不友好的地方。[网站在阻止智能体访问它们的页面](https://www.engadget.com/2300357/websites-blocking-ai-agents-from-web/ "open in a new window")，这削弱了它们的效力。我让 Gemini 创建一个任务，每天监控 Sony WH-1000XM5 耳机的价格。为此，它请求我允许它启动一个远程浏览器，然后打开了亚马逊，结果立刻被拦截。它倒是成功打开了 Croma（印度的一家全国性零售商），但花了将近一分钟才弄清楚价格并没有跌到我设定的目标价以下。如果我自己做，会不会更快、更省资源？会的，但 Gemini 能每天傍晚像钟表一样做这件事，才是真正的优势——前提是网站配合。

## Gemini 的免费方案有一些限制

如果你打算免费试用 Gemini 里的 Task，有一些限制需要知道。免费方案只允许你每天运行一次任务，而且你无法精确指定具体时间。（付费的 Gemini 方案没有这类限制。）你最多只能同时运行 10 个任务，而 AI Pro 用户的上限是 50 个。此外还会根据你的方案适用基于算力的用量限制。免费开放目前覆盖印度、美国、加拿大、澳大利亚、日本和韩国。

不过，有些功能只对美国用户开放。Gemini 那个能代你给商家打电话的功能仅限美国，把邮件转发到 gemini@google.com 从而自动把邮件内容变成任务（比如把一份大学课程表加入你的日历）的能力也一样。美国用户还可以连接自己的 Google Wallet 账号，在支持的商店设置支付。

## 最好还是待在 Google 的世界里

Gemini Task 不是一个主动型智能体，它也没打算成为那样。你仍然要检查它的工作。你必须批准任何重要步骤，而如果某个网站阻止 AI 模型，Gemini 也没有太多办法。对我这样全面投入 Google 生态的人来说，我确实看到了 Gemini Task 的价值。单是那套深入而扎实的 Gmail 集成，就已经值了。如果你用的是免费方案，就设置几个与 Gmail、Google Drive 或后台调研有关的后台任务，让它们每天早上运行，然后就这样吧。如果你为 AI Pro 付费，你能完成的事情会多得多。
