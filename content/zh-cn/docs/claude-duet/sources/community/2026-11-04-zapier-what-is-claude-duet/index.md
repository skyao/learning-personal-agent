---
title: "Claude Duet 是什么：Zapier 的上手实测与优缺点"
linkTitle: "Zapier 上手实测"
date: 2026-11-04
originalTitle: "What Is Claude Duet? Anthropic's Always-On AI Agent"
sourceUrl: "https://zapier.com/blog/claude-duet/"
author: "Wade Burrell"
publisher: "Zapier"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-03
tags: [实测评测, 开放与价格]
products: [claude-duet]
---

{{< source-info >}}

**收录说明**：直接下载全文；删去页首推广区块、目录与文末相关阅读，相对链接改为绝对地址；图片 8 张下载到本目录 images/。Zapier 是自动化工具厂商，文中“用 Zapier 自动化 Duet”一节是其自家连接器的说明，但同时记录了 Duet 可让其搭建 Zap 这一真实能力；作者经 TestFlight 提前获得访问权并在手机上实测数日。原文全文存于本目录的 original.md，网站上不显示。

**内容摘要**：作者连接 Gmail、日历与 Google Drive 后未下任何指令，次日早晨 Duet 已自行查看收件箱，汇总了 Google 的安全提醒邮件。优点是设置快（已有连接器自动带入）、主动提醒准确、Tasks 标签会建议可接管的工作、敏感操作前会征求批准。缺点是头两天测试就用光了 session 限额（与 Claude 套餐共用限额），原生 Gmail 连接器只支持一个账号。Zapier MCP 会随 Claude 账号带入 Duet，可让 Duet 搭建 Zap，把固定流程交给确定性自动化执行。

**保留理由**：早期第一手实测，含截图，首次记录 Gmail 连接器单账号限制与“头两天用光 session 限额”的具体表现，并说明 Zapier MCP 在 Duet 中的接入方式；已收资料中唯一一份工具厂商的实测。

---

Claude Duet 是 Anthropic 对 [Meta 的 Muse](https://zapier.com/blog/muse-ai/) 和 [OpenAI 的 dots](https://zapier.com/blog/chatgpt-dots/) 的回应。它是一个常驻（always-on）[AI 智能体（AI agent）](https://zapier.com/blog/ai-agent/)，这意味着它不会等你输入提示词，而是会向你发送晨间简报，检查你已连接的应用，看看哪里能帮上忙，并在后台处理任务。吓人吗？有点。但在它发送、付款、签署或删除任何东西之前，它会先征求你的同意。

它目前仍处于研究预览（research preview）阶段，不过我提前获得了访问权，并在手机上用了一段时间。下面介绍 Claude Duet 是什么、它如何工作，以及我实测的发现。

## 什么是 Claude Duet？

Claude Duet 是 Anthropic 推出的主动型智能体，基于 [Claude 的最新模型](https://zapier.com/blog/claude-ai/)构建。你可以用现有的 Claude 账号登录，不过它是一个独立的应用。

普通聊天机器人会等你提问，而 Duet 会查看你已连接的应用里正在发生的事，并告诉你哪些需要注意。你可以在同一个连续对话中用文字或语音与它交流，它基本上能做你允许它做的任何事。至少它会去尝试。

![Claude Duet 欢迎界面及设置步骤](images/img-01.jpg)

应用有三个标签页：

- **对话（Chat）：** 在这里提问或用文字或语音告诉它要做什么。已连接的应用会在对话中以卡片形式出现。
- **任务（Tasks）：** Duet 在后台运行的全部工作，无需你输入（除非它需要你的许可）。
- **制作（Make）：** 在这里搭建项目。它自带每日待办清单和邮件分拣等模板。

![Claude Duet 制作（Make）标签页及项目模板](images/img-02.jpg)

## Claude Duet 如何工作？

Duet 运行在自己的虚拟机上，配有浏览器，因此它工作时你的手机或笔记本电脑无需保持开机。实际运作方式如下：

- **晨间简报。** 每天早晨，Duet 可以发送一份简短摘要，汇总你已连接应用中最重要的事项。
- **定期检查。** 它每隔几小时检查一次你的账号，只在有需要你注意的事情时才发消息。你可以设置想听到哪些内容以及频率。
- **来自 Claude 账号的上下文。** 你的工具、项目、对话、记忆和技能都会带过来。设置过程中，Duet 会显示一个“已了解你的设置（Already knows your setup）”界面，列出你在 Claude 中已使用的连接器。

![Claude Duet 界面，列出从 Claude 带过来的连接器](images/img-03.jpg)

- **连接器。** Duet 可以连接 Claude 能连接的所有应用。应用有数千个，但其中大多数未经 Anthropic 验证。要充分利用 [Claude 连接器（Claude connectors）](https://zapier.com/blog/claude-connectors/)，你需要安装 [Zapier](https://zapier.com/)，它能让你安全地接入 10,000+ 个应用。
- **它自己的浏览器。** Duet 可以在它自己的电脑上打开网站并填写表单，因此也能在没有连接器的网站上完成工作。

我在引导设置过程中连接了 Gmail、日历和 Google Drive，之后没有再让它做任何事。第二天早晨回来时，Duet 已经查看了我的收件箱，找到了 Google 关于新连接的安全提醒，把它们与我刚完成的设置对应起来，并做了汇总。它告诉我，如果那是我本人操作就无需处理，如果不是，则告诉我去哪里核查。

![Claude Duet 对话，汇总 Google 安全提醒](images/img-04.jpg)

没什么开创性的，但考虑到我什么都没让它做，这已经相当令人印象深刻了。

## Claude Duet 的优缺点（基于实测）

我只用了 Duet 几天，而且它还是研究预览版，所以请把以下内容都当作第一印象。

### Claude Duet 的优点

- **设置很快。** 已连接到我的 Claude 账号的所有内容都带了过来，第一方连接（Gmail、Slack、日历和 Google Drive）各只需点一下。
- **主动提醒确实有用。** 隔夜的安全汇总只是件小事，但我并没有要求它做，而且它很准确。
- **任务从建议开始。***任务（Tasks）*标签页一开始是空的，会主动扫描你的工具，找出它可以接管的工作。当天上午晚些时候，我已经有两个任务在运行了。

![Claude Duet 任务（Tasks）标签页，显示两个进行中的任务](images/img-05.jpg)

- **行动前会先征求意见。** Duet 在做任何我不希望它未经我许可就做的事之前，都会先向我确认。

### Claude Duet 的缺点

- **很快就用光了我的用量限额。** Duet 与你的 Claude 套餐共用限额，而我头两天的测试就用光了全部 session 限额。对于一个本应在后台运行的智能体来说，这可不太理想。

  ![Claude 用量限额已用完](images/img-06.png)
- **原生 Gmail 连接器只能看到一个账号。** 用 Zapier 可以解决这个问题，但刚开始使用时值得知道这一点。
- **它会出错。** 我希望这不用多说？任何常驻 AI 智能体都很容易误判某件事的紧急程度。它可能会提醒你低优先级的事情，同时错过一些细微但紧急的事。

## Claude Duet 安全吗？

据 Anthropic 介绍，Duet 很乐意在不征求你的情况下阅读、起草和准备工作。但在它发送消息、付款、签署文件或删除任何东西之前，它会准确展示它打算做什么，并等待你的确认。（有些操作，如交易证券或在账号之间转移资金，即使获得批准也仍然不允许。）

它使用 OAuth，因此 Duet 永远看不到你的密码或登录令牌，而且你可以随时断开任何应用的连接。

![Claude Duet 安全与权限引导界面](images/img-07.jpg)

Anthropic 还表示，它会筛查提示词注入（prompt injection），使用分类器在敏感信息泄露前将其捕获，并且已经过内部红队和一家外部公司的测试。但与任何能在你的账号里采取行动的智能体一样，Duet 也会犯错，所以要留意它在做什么，尤其是在刚开始使用的时候。

## Claude Duet 定价

在研究预览期间，Claude Duet 包含在 Pro、Max 和 Ultra 套餐中。它与 Claude 的其余部分共用用量限额，但消耗方式与普通聊天不同。例如，后台检查会计入你的限额，较大的任务也会很快耗尽你的限额。

我以为 Duet 用的是我的 Pro 套餐限额，但应用并没有向我明确说明这一点，所以在测试期间值得留意你的用量。我的体验是，Duet 很快就耗尽了我的 session 限额。

如果你也遇到同样的问题，值得考虑一下[确定性（deterministic）](https://zapier.com/blog/deterministic-ai/)自动化是否更适合你的使用场景。如果你的任务每次都以同样的方式运行，那就让 Duet 帮你在 Zapier 上搭建它——从那以后，它将使用 Zapier 任务而不是 token 来运行。

## 如何使用 Claude Duet

Claude Duet 处于研究预览阶段，美国的 Pro、Max 和 Ultra 订阅用户可通过候补名单获得访问权。它以独立的 iOS 和 Android 应用形式提供，也可在 claude.ai 上使用。（我是通过 TestFlight 邀请进入的。）

获得访问权后，开始使用的方法如下：

1. **用你的 Claude 账号登录。** 你可以继续使用 Google 或 Apple 登录。你的工具、项目、记忆和技能都会带过来。
2. **连接你的应用。** 引导设置会推送四个第一方连接：Gmail、Slack、日历和 Google Drive 套件。

   ![Claude Duet 界面，连接 Gmail、Slack、日历和 Drive](images/img-08.jpg)
3. **通过 Zapier 添加应用。** 如果你已经在 Claude 中使用 [Zapier](https://zapier.com/mcp)，它无需额外设置就会出现在 Duet 中。Zapier 让 Duet 可以安全地接入它所连接的数千个应用。你决定连接哪些应用，你的凭证不会进入模型的上下文，你可以在一个地方撤销任何连接。你还可以搭建在后台可靠运行的自动化流程。如果你还没有在 Claude 中使用 Zapier，请把 Zapier 添加为连接器，这样你就可以安全地连接到整个技术栈中的每一个应用。
4. **开启通知。** 任务完成或需要你输入时，Duet 会通知你。
5. **给它安排点事做。** 用文字或语音告诉它一项任务，或在*制作（Make）*标签页中描述一个页面。

## 用 Zapier 自动化 Claude Duet

Duet 善于发现事情并一次性处理。但它不太适合在接下来的一年里每天早晨做同样的任务，尤其因为后台检查会计入你的 Claude 套餐用量限额。Zapier 接手重复性的工作，让 Duet 可以专注于需要判断力的工作。

一旦 Zapier 连接到 Duet，你就可以让它搭建一个 [Zap](https://zapier.com/workflows)。（新一代 Zap（Next Gen Zaps）处于早期体验（Early Access）阶段，因此可用性取决于你的 Zapier 套餐和账号。）假设 Duet 的邮件分拣一直标记同一供应商的发票。告诉它搭建这样一个流程：当来自该供应商的新邮件到达 Gmail 时，提取金额和到期日，在 Google 表格中添加一行，并在 Slack 中发布一条备注。Zapier 会接手后续工作，无论 Duet 或聊天窗口是否打开，工作流都会持续运行。

工作流每次都以同样的方式运行，在可行的地方使用常规自动化步骤，只在某个步骤需要判断力时才使用 AI，例如从一张杂乱的发票上读取金额。这样可以让每次运行都可预测，避免每次运行都为智能体推理整个任务付费。

如果某次运行失败，智能体会诊断问题并准备修复方案。你决定它可以自行更改哪些内容、哪些需要你的批准，每次修复都会作为一个新版本出现，供你审核。你还可以打开任何一次运行，逐步查看发生了什么，因此不必只听工作流的一面之词。

它搭建的工作流会集中显示在一个地方，你可以在那里审核、调整或关闭它们。Zapier 还连接了 10,000+ 个应用，因此工作流可以远远超出 Duet 起步时自带的 Gmail、Slack、日历和 Drive 连接，覆盖原生连接器看不到的额外 Gmail 账号。

## Claude Duet 常见问题

### 什么是 Claude Duet？

Claude Duet 是 Anthropic 的常驻 AI 智能体。它会发送晨间简报，每隔几小时检查你已连接的应用，并在后台处理任务。

### Claude Duet 多少钱？

没有单独的价格。在研究预览期间，它包含在 Claude Pro、Max 和 Ultra 套餐中，并使用你套餐的用量限额。

### 谁可以使用 Claude Duet？

目前，美国的 Pro、Max 和 Ultra 订阅用户可通过候补名单使用。它以 iOS 和 Android 应用形式提供，也可在 claude.ai 上使用。

### Claude Duet 支持 Zapier 吗？

支持。Zapier MCP 会随你的 Claude 账号带过来，因此如果你已经连接过它，它会在设置过程中出现在 Duet 中。如果没有，你可以选择 Zapier 作为连接器，以这种方式连接。
