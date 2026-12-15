---
title: "Gemini 里的 Tasks 与 Google Tasks：哪个才是你的待办清单"
linkTitle: "Tasks 与待办清单之辨"
date: 2026-11-25
originalTitle: "Tasks in Gemini vs Google Tasks: which one is your to-do list"
sourceUrl: "https://heysidekick.app/guides/gemini-tasks-vs-google-tasks/"
author: "Mandeep Singh"
publisher: "Sidekick"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-11-29
tags: [安全, 记忆与上下文, 连接器, 开放与价格]
products: [gemini-spark]
---

{{< source-info >}}

**收录说明**：直接下载原文全文；文末 Sidekick for AI 的产品推广与站内相关链接未收入，页眉的更新日期与作者行未收入（已记入 frontmatter）；3 张配图已本地化到 images/。作者 Mandeep Singh 开发 Google Tasks 的 Mac 应用 Sidekick，文章据此给出与官方做法不同的删除流程建议。

**内容摘要**：作者 Mandeep Singh 2026-11-25 发文辨析容易混淆的两个“Tasks”：Gemini 里的 Tasks 是 2026 年 5 月以 Spark 之名推出的 AI 智能体，11 月 17 日起在六国免费开放，任务以对话串形式保存在 Gemini 侧边栏；Google Tasks 则是 Gmail、日历与 Tasks 应用里的待办清单，只能由用户逐条勾选完成。文章按三个场景说明用法：在 Chat 一侧用 @Google Tasks 把待办写进清单，确认框带撤销按钮与清单链接；把每周收件箱回顾交给 Task 一侧执行，并可在请求末尾指定把结果写进某清单；删除多条待办则建议走 Chat 一侧或手动删除，因为帮助页写明智能体可以不经确认对私人任务做批量操作。文章还指出，Gemini 帮助页给出的“提醒我某日某时做某事”在 Google Tasks 里可以带具体时间，而 Claude 与 ChatGPT 经 API 只能写日期、写不了时间。

**保留理由**：已收资料中唯一系统辨析 Tasks 智能体与 Google Tasks 待办清单的独立分析，指出批量删除无需确认这一帮助页细节及其风险，并给出两边各自适用的操作建议。

---

Gemini 里的 Tasks 不是 Google Tasks

Gemini 里的 Tasks 是一个替你干活的 AI 智能体，例如整理收件箱或预约服务，它把工作保存在 Gemini 的侧边栏里。Google Tasks 则是 Gmail、日历与 Tasks 应用里的待办清单。要从 Gemini 往清单里加东西，留在聊天（Chat）一侧，在请求里写上 @Google Tasks；这个智能体也能添加、修改和删除 Google Tasks，而 Google 说它可以不经先问就批量操作。

假设你把待办放在 Google Tasks 里，周一打开 Gemini，发现提示框下面多了一个开关：一边是 Chat，另一边是 Task。你有三件事要交出去。「续车险」必须在周五之前办完。你希望每周一早上回顾一次收件箱。上个月出差在清单里留下了十几条可以清掉的任务。

同名这件事已经被[狠狠调侃过](https://daringfireball.net/linked/2026/11/19/google-spark-is-now-google-tasks)，而它还是较小的问题。两者已经接上了，只是单向的。你交给 Gemini 的任务保存在 Gemini 的侧边栏，不在你的清单里。不过 Gemini 的智能体能往你的清单里添加、修改、删除，而且 Google 说它可以不问就批量操作。我开发 Sidekick，一个 Mac 上的 Google Tasks 应用，还有 Sidekick for AI，让 Claude 和 ChatGPT 进入同一份清单，所以最后这一点是我希望每一个清单很长的人都知道的。

## 一个开关后面的两样东西

Google 关于这个智能体的帮助从一句指示开始：[「在文本框下方，点击 Task。」](https://support.google.com/gemini/answer/17094507?hl=en) 之后你输入的内容，就是交给 Gemini 在后台执行的一项工作。

![Gemini 的起始界面，标题是 What can I get done for you?，提示框里写着 Describe a task，选中了 Hydrogen 模型，下方是一个开关，左边是 Chat，右边是选中状态的 Task。](images/img-01-dbc62e.jpg)

开关在提示框下方。选中 Task 后，输入框会请你描述一项任务。图片来源：Google。

这就是 Google 2026 年 5 月以 Spark 之名推出的那个智能体。2026 年 11 月 17 日，它在[六个国家免费开放](https://blog.google/innovation-and-ai/products/gemini-app/tasks-in-gemini-free-new-features/)：美国、加拿大、澳大利亚、印度、日本与韩国。Google 的公告里，它给两家汽车经销商打电话预约保养，并用 Google Pay 买了一个充电器。它需要个人 Google 账号、年满 18 岁，并在 Gemini 里开启历史记录。它在工作或学校账号上不可用。

Google Tasks 是那份清单。它是 Gmail 与日历右侧的面板，也是你手机上的 Tasks 应用，顶部是 My Tasks，下面是「Add a task」。

![Google 对 Google Tasks 的示意图：一份 My Tasks 清单，带一个 Add a task 按钮，三条未完成任务，其中一条日期为 Tue, Jun 4, 12:30PM，另有一个 Completed (4) 分区。](images/img-02-b5ac94.jpg)

Google Tasks 装的是你自己打勾的行。里面没有任何东西替你干活。图片来源：Google。

|  | Gemini 里的 Tasks | Google Tasks |
| --- | --- | --- |
| 它是什么 | 一个执行你所述工作的智能体 | 一份待办清单 |
| 它的东西放在哪 | Gemini 的侧边栏，以会话串形式 | Gmail、日历与 Tasks 应用里的清单 |
| 「任务」是什么 | 交给 Gemini 的一项工作，可按定时运行 | 一行带标题的内容，你给了日期就有日期 |
| 谁来做 | Gemini | 你 |
| 账号 | 仅个人账号，年满 18 岁 | 个人、工作与学校账号 |

Google 对这个名字的解释在同一帮助页的「Where did Spark go?」下：试用 Spark 的人「真的很想让 Gemini 帮他们完成『任务』。这个词不断出现，所以我们把它改名为 Task，让人更容易理解」。

## 保险这一件：待办属于 Chat 一侧

「续车险」是你自己要做的事，所以它属于 Google Tasks。把开关留在 Chat，输入：

> Add "Renew the car insurance" to my tasks for Friday @Google Tasks

「@Google Tasks」是 [Google 自己的提示](https://support.google.com/gemini/answer/15230285?hl=en)，用来告诉 Gemini 你指的是哪个应用。先要满足三个条件：你已登录、历史记录已开启、Google Workspace 已连接到 Gemini。这里的 Workspace 是 Gemini 对一项连接的叫法，这一项连接涵盖 Gmail、日历、Drive、Keep 与 Tasks，个人账号也一样。如果还没连接，你提出请求时 Gemini 会主动提出连接。

返回的答案确认信息里带一个撤销（Undo）按钮，回复下方还有一个指向清单的链接。打开那个链接。它显示任务在清单里的样子。Gemini 那句「已完成」的话不显示。

你在清单里会做的其余事情，Chat 也能接：「我接下来有哪些任务？」「把 [任务名] 在 Tasks 里标为完成」「把 [任务名] 的日期改到 [日期]」。

## 周一的收件箱回顾：Gemini 的任务，留在 Gemini 里

收件箱回顾是工作，而且会重复，所以它归 Task 一侧。Google 的[自家例子](https://gemini.google/overview/productivity/)和你想的很接近：

> Every Monday at 9.00 am, scan my inbox and review my emails from the past week. Give me a quick recap of the most important updates and provide a suggested, prioritised to-do list for this week.

把开关放在 Task 上发出，你就有了一个带定时的任务。它和你的聊天一起住在 [Gemini 的侧边栏](https://support.google.com/gemini/answer/17094196?hl=en)里，是一个标着「就绪」「需要注意」或「进行中」的会话串。在「全部」旁边有这三个状态的筛选。你最多可以同时运行 15 个。

Google 的例子以一份「待办清单」结尾。那条请求里没有任何地方提到 Google Tasks。它要的是一份回顾和一份清单，两者都在会话串里到达。

Google Tasks 是这个智能体[可以使用的应用](https://support.google.com/gemini/answer/17094507?hl=en)之一，其他还有 Gmail、日历、Drive、文档、表格、幻灯片与 Keep。所以在请求末尾说明结果该去哪里：「并把每一条加到我名为 This week 的 Google Tasks 清单里」。这样本周的待办就和其余的一起躺在你的 Gmail 旁边、你的日历上，会话串里留着那份回顾。

## 出差留下的任务：智能体不问就批量删除

出差留下的任务，是唯一一个一旦出错就有代价的请求。Gemini 的帮助自己给出了提示词：「Delete my tasks about [topic, activity, event]」。哪些任务算「关于」这次出差，由 Gemini 决定。

在 Chat 一侧，改动会带着撤销按钮出现在确认信息里。帮助页上有一个例外：在 Gemini Live 后台运行时做出的动作，Gemini 无法撤销。

在 Task 一侧，Google 的帮助在 Google Tasks 标题下这样说：

![Google Gemini 帮助页在 Google Tasks 标题下的一部分。文字为：Important: Gemini can perform bulk actions on private tasks in Google Tasks without your confirmation. Please review your request before you submit or manage directly in Google Tasks. 下面有两项：Find reminders and tasks，以及 Manage reminders and tasks: Add, update, and delete reminders and tasks in Google Tasks。](images/img-03-2edf16.jpg)

摘自 Google 关于 Gemini 里任务的帮助。批量删除的检查环节就是你——在发出请求之前读一遍。

同一个智能体被[设计成会停下来](https://blog.google/innovation-and-ai/products/gemini-app/tasks-in-gemini-free-new-features/)问一句，然后再点「购买」。对于十几条任务离开你的清单，Google 没有承诺这样的停顿。要撤销，帮助页说点击 Gemini 确认信息里的链接，自己去 Google Tasks 里改。

我在做 Sidekick for AI 时也得解决同一个问题，而我选了另一条路。那里的删除[分两步](/blog/letting-an-ai-delete-google-tasks/)：先给一个预览，点名每一条会消失的任务，然后一次只接受那份预览、且绝不超过 200 条的删除。这样更慢，但对任何要从我依赖的清单里移除东西的操作，我还是会选它。

至于出差留下的任务，要么自己在 Google Tasks 里手动删，要么在 Chat 一侧提，那里有撤销。

## 把两者分开

1. **从 Chat 往里加待办。** 在请求里加上「@Google Tasks」。会出现带撤销与清单链接的确认。
2. **把工作交给 Task，并说明结果去哪。** 如果这项工作产出待办，就在末尾写「把它们加到 Google Tasks」并点名清单。会话串出现在侧边栏，待办出现在清单里。
3. **删除走 Chat，或直接在 Google Tasks 里做。** 在发出任何删除或修改多条任务的请求之前，读一遍它还可能会匹配到什么。「我关于这次出差的任务」也可能匹配到明年的出差。
4. **不想要它就关掉。** 在网页版 Gemini 里：设置，再任务设置，再在「Use task mode to hand off work」下点关闭。定时停止运行，你的任务、会话串与定时都会保留。要彻底切断 Gemini 与你的清单的联系，在已连接应用里断开 Google Workspace，这样也会切断它与 Gmail、日历和 Drive 的连接。

## 会出错的地方

- **Gemini 说加上了，清单里却没有。** 2026 年 2 月，Google Gemini 帮助论坛里的人[报告](https://workalizer.com/insights/gemini/gemini-and-google-tasks-navigating-intermittent-issues-with-voice-reminders-in-google-workspace/)说，手机应用回答「我没有创建 Tasks 的能力」，或者确认了一个从未到达的任务，而同一条请求在网页版上却正常。如果答案下面没有指向清单的链接，先查 Google Tasks 再相信它，并改用 gemini.google.com 试试。
- **没有 Task 开关。** 工作或学校账号没有。六个国家之外的免费账号也没有；在其他地方需要 Google AI Pro 或 Ultra 订阅，且在欧洲经济区、英国、瑞士与尼日利亚不提供。从 Chat 往 Google Tasks 里加东西是另一个功能，不依赖这个开关。
- **名字一页一个样。** 开关上写的是 Task。产品页写的是「tasks in Gemini」，还有一个叫 Tasks 的标签页。PPC Land [统计过](https://ppc.land/googles-gemini-agent-now-shares-a-name-with-its-8-year-old-to-do-app/) Google 自己各篇帖子里的各种写法。在 Google 的帮助页上有一条成立：带 Google 的「Google Tasks」指的是那份清单。

## 其他 AI 应用能做到的：只有日期，没有时间

假设车险必须在周五下午 3 点打电话续。Google Tasks 里的任务[可以带时间](https://workspace.google.com/products/tasks/)，不只是日期，Gemini 的帮助给出了对应的提示词：「Remind me on [date] at [time] to [task]」。Claude 与 ChatGPT 设不了那个时间。

其他应用通过 Google Tasks 的 API——Google 给外部开发者开的那扇门——来访问，而那扇门更窄。Google 的[参考文档](https://developers.google.com/workspace/tasks/reference/rest/v1/tasks)在任务的 due 字段上写道：「只记录日期信息」，以及「无法通过 API 读写任务被安排在什么时间」。

所以当 Claude 把保险任务加到 Google Tasks 时——无论是通过我的连接器还是别人的——它能让任务在周五到期，却不能让它在下午 3 点到期。如果时间重要，就在 Chat 一侧问 Gemini，或者自己在 Google Tasks 里设。

## 问题

Gemini 里的 Tasks 与 Google Tasks 是一回事吗？

不是。Gemini 里的 Tasks 是一个 AI 智能体，2026 年 5 月推出时叫 Spark，执行你描述的工作。Google Tasks 是显示在 Gmail、Google 日历与 Tasks 应用里的待办清单。它们共享一个词，而 Gemini 能碰到那份清单。

我怎么从 Gemini 往 Google Tasks 里加任务？

把提示框下方的开关留在 Chat，让 Gemini 添加任务，并在请求里写上 @Google Tasks。Google Workspace 必须已连接到 Gemini，历史记录必须已开启。答案会带一个撤销按钮和一个指向任务所去清单的链接。

我交给 Gemini 的任务在哪？

在 Gemini 的侧边栏里，和你的聊天在一起。每一条都是标着「就绪」「需要注意」或「进行中」的会话串，你可以按这些筛选。它们不是 Google Tasks 里的条目。

Gemini 能删我的 Google Tasks 吗？

能，开关两边都能。在 Chat 里，删除会带一个撤销按钮。对于智能体，Google 的帮助说 Gemini 可以不经你确认就对 Google Tasks 里的私人任务做批量操作，并请你在发出请求前先审阅。

为什么我在 Gemini 里看不到 Task 开关？

这个智能体需要个人 Google 账号、年满 18 岁并开启历史记录，且在工作或学校账号上不可用。它在澳大利亚、加拿大、印度、日本、韩国与美国免费，在多数其他国家需要 Google AI Pro 或 Ultra 订阅。

Gemini Spark 怎么了？

Google 把它改名了。帮助页说，人们一直把想要的东西描述成完成任务，于是 Spark 变成了 Task，现在就在提示框旁的 Chat 与 Task 开关里。旧名字下创建的任务与定时仍在侧边栏里。
