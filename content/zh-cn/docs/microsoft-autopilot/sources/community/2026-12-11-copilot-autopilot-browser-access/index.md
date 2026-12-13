---
title: "Copilot Autopilot 首发就该有浏览器，我的至今打不开网页"
linkTitle: "Autopilot 浏览器打不开"
date: 2026-12-11
originalTitle: "Copilot Autopilot should have had a browser on day one. Mine still cannot open a web page"
sourceUrl: "https://nz365guy.com/blog/copilot-autopilot-browser-access"
author: "Mark Smith"
publisher: "nz365guy.com"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-10
tags: [实测评测, 运行环境, 持续执行]
products: [microsoft-autopilot]
dateNote: "作者 Mark Smith 在新西兰，页面标 11 December 2026，JSON-LD 的 datePublished 为 2026-12-11T00:00:00+13:00（新西兰时间）；按网站所标日期记 2026-12-11，收集日期为美东 2026-12-10"
---

{{< source-info >}}

**收录说明**：作者 Mark Smith 为 Microsoft Copilot MVP，在新西兰；直接下载全文，依据 extract.py 抽取并对照原页核对；删去页首作者信息、分类标签、标题卡、截断的导语与 Share，以及文末作者卡片、评论区与相关文章；5 张截图已本地化至 images/；原文存档于 original.md，已翻译。

**内容摘要**：作者让自己的 Copilot Autopilot（Ray）用 Edge 打开 example.com 并报出页面标题与第一句，Ray 做不到，而同一 Edge 窗口、同一工作账号、相隔一分钟，Copilot Cowork 六秒就打开并给出答案；两处设置均已开启（Microsoft 365 管理中心「Browser use in Microsoft Copilot」对全部用户开启、Edge「Allow Copilot to use your Edge browser」在工作配置文件中开启），Edge 与 Copilot 同账号登录、Edge 为最新版、Ray 有支出策略。12 月 8 日首次问 Ray 即称无 Edge 连接，12 月 11 日并排复测 Cowork 工作区面板显示所用 Local browser 插件与已打开页面，Ray 搜索本地浏览器工具后回报被阻断（截图原文「Blocked: no Edge connection is available to me in this chat. Title and first sentence unverified. Nothing was opened, signed into or submitted.」），作者肯定它没有猜测内容、也没有改用其他方式抓取；作者又让 Cowork 去 cloverbase.com 找联系页列表单字段，Cowork 自行找到名为 Talk to us 的页面，列全 6 个字段的顺序、必填项与下拉框 3 个选项（含已选中的一项），对照线上页面核对无误且未按发送。作者判断 Autopilot 浏览器功能尚未推送到自己（官方称预览期间仍在滚动推出），并指出 12 月 10 日微软通知管理员 Cowork 浏览器使用将默认开启、Frontier 租户自 12 月 15 日起、其余自 1 月下旬起，该通知未提 Autopilot。作者列时间表对照：2025 年 8 月 Anthropic Claude for Chrome、2026 年 1 月 Claude Cowork 首发即可用浏览器、4 月 OpenAI Codex 内置浏览器与电脑操控、6 月微软 Copilot Cowork 在 Frontier 用本地 Edge、11 月 Copilot Autopilot 浏览器仍在滚动推出，并指出 Autopilot 基于 OpenClaw、OpenClaw 本有可开标签页读页点击输入的浏览器工具。作者还提醒开启后 Autopilot 只看该对话所用标签页、所读页面内容会送往云端模型、密码与 cookie 留在 Edge、付款改账号永久删除或向外部站点发送个人信息与消息前会先询问，且必须由用户本人在 Copilot 或 Teams 私聊中提出，routines（例行任务）不能用浏览器、无法按计划定时查门户，作者计划自 12 月 15 日起每天重试。

**保留理由**：同一租户、同一设置下 Cowork 与 Autopilot 浏览器能力的对照实测，证明差距不在管理员或 Edge 设置而在 Autopilot 侧推送进度，并记录 12 月 10 日管理员通知的时间表未覆盖 Autopilot、routines 不能用浏览器等已收资料未有的边界。

---

Copilot Autopilot 首发那天就该有浏览器。我的至今打不开网页

我让 Ray（我的 Copilot Autopilot）打开 example.com，告诉我页面标题。这差不多是世上最简单的网页了。

Ray 做不到。然后我在同一个 Edge 窗口里，向 Copilot Cowork 提了同样的问题，它六秒就给出了答案。

我能找到的设置全都开着。我很失望，而且我要说出来，因为这不是一个难做的功能，也不是一个新功能。

## 浏览器任务

我希望 Ray 成为我的执行助理，而我的很多工作并不在 Microsoft 365 里，而在网站、门户和业务工具里。

想一想你会把什么交给一位助理。查一个门户有没有更新。从一个你已经在付费的服务里取出一些信息。填一张表格，然后留给你审阅。

这些都需要浏览器。没有浏览器，Ray 做一半就会把活交回给我。

Autopilot 本该做这件事。在启用它的地方，它可以在你自己的电脑上、在 [Microsoft Edge](https://learn.microsoft.com/en-us/copilot/autopilot/edge) 里工作，使用你已经登录的站点。

## 设置项

第一项是给管理员的。在 Microsoft 365 管理中心里，转到 **Copilot**，然后 **Settings（设置）**，打开 [Browser use in Microsoft Copilot](https://learn.microsoft.com/en-us/copilot/cowork/cowork-manage-local-browser)。我这里是面向所有用户开启的。

![Microsoft 365 管理中心里的「Browser use in Microsoft Copilot」设置。本地浏览器使用已勾选，并设为「所有用户」。](images/img-01-27a821.jpg)

第二项在 Edge 里。转到 **Settings（设置）**，然后 **Copilot and AI**，找到 **Allow Copilot to use your Edge browser（允许 Copilot 使用你的 Edge 浏览器）**。它在我工作配置文件中是开启的。

![Microsoft Edge 里的 Copilot 浏览器访问设置。「Allow Copilot to use your Edge browser」已打开。](images/img-02-7252f6.jpg)

Edge 和 Copilot 登录的是同一个工作账号，Edge 是最新版，Ray 也有支出策略。

## 测试

我选 example.com 是因为那里出不了什么错。没有登录，没有业务系统，也没有任何可改动的东西。你自己的第一次测试也可以用类似这样的东西：

输出

```
Use my Edge browser to open example.com. Tell me the page title and the first sentence. Do not sign in to anything or submit anything.
```

我第一次问 Ray 是在 12 月 8 日。它说它没有 Edge 连接。我把管理员设置又过了一遍，再试一次，得到同样的回答。

12 月 11 日，我又并排跑了一次测试。一个 Edge 窗口，用我的工作账号登录，网页上开着 Copilot。我先问 Cowork，隔一分钟再问 Ray。

Cowork 打开了页面，给了我标题和第一句。它的工作区面板显示了它使用的 **Local browser** 插件和它打开的页面。

![Copilot Cowork 的回答。它在浏览器里打开了 example.com，给出页面标题 Example Domain 和第一句，工作区面板显示了 Local browser 插件和 Example Domain 页面。](images/img-03-040116.jpg)

Ray 查找了它的本地浏览器工具，然后回报被阻断。

![Ray 对同一提示词的回答。「被阻断：此聊天中我没有可用的 Edge 连接。标题与第一句未经核实。未打开、登录或提交任何内容。」](images/img-04-f95934.jpg)

这个回答我要给 Ray 记一功。它没有去猜页面上有什么，也没有改用别的方式抓取这个页面。

Example.com 证明了连接是通的。它不能证明这个工具好用，所以我给了 Cowork 一件真实的工作。我让它去 cloverbase.com，找到联系页，把表单上每一个字段告诉我，什么也不要填。

它自己找到了那个页面，尽管它叫「Talk to us」而不是「Contact us」。它按顺序列出了全部六个字段、哪些是必填，以及下拉框里的三个选项，包括已经选中的那一个。我对着线上页面核对过。每个细节都对，而且它没有按发送。

![Copilot Cowork 关于 Cloverbase 联系页的报告。它给出网址、标题、一张六个表单字段及是否必填的表格、三个下拉选项，以及其他的联系方式。工作区面板显示 Local browser 插件正开着「Talk to us」页面。](images/img-05-ef3039.jpg)

这正是我希望 Ray 做的工作。

## 为什么用不了

我这边的设置看起来都没问题。Cowork 证明管理员设置、Edge 设置和登录都是好的。我最好的解释是，Autopilot 的浏览器使用还没有推送给我。

[Autopilot 的浏览器使用](https://learn.microsoft.com/en-us/copilot/autopilot/edge)在预览期间仍在滚动推出，可能还轮不到你。

接着，在 12 月 10 日，微软通知管理员：Cowork 里的浏览器使用将默认开启。Frontier 租户从 12 月 15 日起开始获得，其他所有人从 1 月下旬起。那份通知没有提到 Autopilot。

所以，如果你有 Autopilot、你的设置都对，而它仍然连不上你的浏览器，你也没有做错什么。你很可能也只是在等。

## 其他人都已经有了

我的失望就来自这里。浏览器使用并不是新东西。

| 时间 | 谁 | 他们发布了什么 |
| --- | --- | --- |
| 2025 年 8 月 | Anthropic | [Claude for Chrome](https://claude.com/blog/claude-for-chrome)，一个在你自己的 Chrome 里工作的智能体 |
| 2026 年 1 月 | Anthropic | Claude 桌面应用里的 [Cowork](https://claude.com/blog/cowork-research-preview)，从第一个版本起就能使用浏览器 |
| 2026 年 4 月 | OpenAI | 内置在 [Codex 应用](https://openai.com/index/codex-for-almost-everything/)里的浏览器与电脑操作 |
| 2026 年 6 月 | Microsoft | Frontier 中的 [Copilot Cowork](https://learn.microsoft.com/en-us/microsoft-365/copilot/cowork/whats-new)，使用你的本地 Edge |
| 2026 年 11 月 | Microsoft | Copilot Autopilot，浏览器使用仍在滚动推出 |

看 6 月那一行。微软自家的 Cowork 在 Autopilot 到来五个月前就能使用 Edge。在我的租户里，它现在仍然能。同一家公司，同一个管理员设置，同一个浏览器，相隔一分钟。

而 Autopilot 是[基于 OpenClaw 构建的](https://ignite.microsoft.com/en-US/sessions/BRK212)。OpenClaw 有自己的[浏览器工具](https://docs.openclaw.ai/tools/browser)，可以打开标签页、读页面、点击和输入。

微软不是一家初创公司。它应该在第一个版本里就包含浏览器使用。一项在它其他产品里已经能用的能力，应该在第一个构建版本里、在第一天，就随产品提供给每一个拿到它的人。

## 在你打开它之前

等浏览器使用真的推到你这里时，Autopilot 能[看到什么、能做什么](https://learn.microsoft.com/en-us/copilot/autopilot/edge)是这样：

- 它只在该对话所用的标签页里工作。它看不到你其他的标签页。
- 它读到的页面内容会送到它的云端模型。这包括你已经登录的页面上正显示的任何内容。
- 你的密码和 cookie 留在 Edge 里。
- 在付款、更改账号、永久删除某样东西，或者把个人信息或消息发到外部站点之前，它会先问你。
- 你必须自己在 Copilot 或 Teams 的私聊里向它提出。例程（routine）不会使用你的浏览器。

最后这一条很重要，如果你原本打算让它每天早上检查某个门户。它没法按计划做这件事。

## Ray 的下一步

从 12 月 15 日起，我每天都会再试一次。
