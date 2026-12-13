---
title: "Claude Duet Team 账号实测：开场、管理员开关与限额"
linkTitle: "Team 账号设置实测"
date: 2026-12-11
originalTitle: "How to Use Claude Duet: Setup, Rules and Limits"
sourceUrl: "https://computingforgeeks.com/claude-duet/"
author: "Josphat Mutai"
publisher: "ComputingForGeeks"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-12
tags: [实测评测, 开放与价格, 安全]
products: [claude-duet]
---

{{< source-info >}}

**收录说明**：直接下载后用 extract.py 抽取，删去作者卡与「Keep reading」推荐，截图已本地化。作者在 Duet 退出研究预览次日用真实 Team 账号实测。原文存于 original.md，已翻译。

**内容摘要**：作者走完六屏开场，称 Duet 在一分钟内总结了邮箱并给出三条源自真实邮件的建议任务。文中记录 Team 管理员开关（12 月 17 日自动开启，Enable now 与 Keep disabled 两按钮）、第三屏数据使用说明（组织所有者可读 Duet 的笔记）、继承既有连接器与批准卡，并记录从 Duet 启动 Claude Code 会话时遇 GitHub 连接错误且误报的经过。文末给出常设规则、晨间简报与周限额的设置方法，以及暂停与删除 Duet 数据的位置。

**保留理由**：这是已收资料中首篇用真实 Team 账号完整走完开场与管理员设置的实测，含组织所有者可见笔记、Claude Code 会话报错等一手细节。

---

Claude Duet 在你敲下一个字之前就已经读过你的收件箱。我们登录后点过六个引导屏（onboarding screens），不到一分钟它就把这个邮箱大体在讲什么总结了出来。它还留下三项根据真实邮件串（threads）生成的建议任务，其中一项是供应商发来的更正，我们还没处理到。这就是 Anthropic 这个主动型智能体（proactive agent）的宣传卖点，也是应当有意去设置 Duet、而不是让它自己打开的原因。

本文涵盖 Team 套餐的管理员开关、引导屏、审批卡，以及从 Duet 启动的 Claude Code 会话，包括它遇到后又误报的一次 GitHub 错误。下文每一步都在 2026 年 12 月、Duet 退出研究预览（research preview）的次日，用 Duet 网页应用中的 Claude Team 账号实测过。

## 先确认套餐与所在地区

Claude Duet 需要付费套餐和支持的国家或地区，在套餐之外不额外收费。Anthropic [12 月 10 日的更新日志](https://claude.com/changelog/claude-duet-out-of-research-preview)宣布它在 iOS、Android、Mac 和网页端 claude.ai/duet 开放，无需候补名单。帮助文章称它覆盖 153 个国家，算数的是你的付费套餐的账单所在国，而不是你人坐在哪里。以下是哪些套餐能用、以及它如何开启：

| 套餐 | Claude Duet | 开启方式 |
| --- | --- | --- |
| Free | 否 | 不可用 |
| Pro、Max、Ultra | 可用，不额外收费 | 打开 claude.ai/duet 或应用 |
| Team | 可用，不额外收费 | 由所有者（Owner）开关；在支持的国家，除非保持关闭，2026 年 12 月 17 日自动开启 |
| Enterprise | 私有 beta | 通过客户团队或销售 |
| 账单地址在 EEA、英国或瑞士的套餐 | 尚不可用 | Anthropic 称支持工作正在进行 |

Duet 运行在 Claude Opus 上，并自行选择投入程度（effort level）。在 Pro 和 Team 的 Standard 席位（seats）上不能更换模型，而 Max、Ultra 和多数 Team Premium 席位可以把它们启动的聊天和任务切换到 Claude Fable，后者消耗限额更快。Team 管理页面的 FAQ 还补充说，Duet「不使用你所在组织的默认模型」，并且限制模型的组织必须给成员提供最新的两个 Opus 版本。Duet 自己的设置页说，简报、定期检查（check-ins）和定时任务使用 Duet 的默认设置，不过在你的聊天里发帖或在任务中工作的步骤可以使用你选定的模型。我们的 [Opus 发布说明](https://computingforgeeks.com/claude-opus-5-5-released-features-benchmarks/) 对模型本身有介绍。

**本套设置的硬件**要在自己的硬件上运行模型？比较我们 [2026 年最佳 LLM 显卡：按显存实测的本地 AI 之选](/best-gpu-for-llm/) 中的选项。我们那里的首选是 [NVIDIA RTX 3090 Founders Edition（24 GB，翻新）](https://www.amazon.com/dp/B09GWB753L?tag=29834000-20)。付费链接：我们可能赚取佣金，不会增加你的费用。[详情](https://computingforgeeks.com/affiliate-links-disclosure/)。

## 为 Team 组织开启 Claude Duet

在 Team 套餐上，所有者做决定之前没人能用 Duet，而这个决定有截止日期。用我们的所有者账号打开 claude.ai/duet，显示「Claude Duet 已对你的组织关闭。你可以在组织设置中开启它。」所有者的页面在**组织设置**（Organization settings）→ **产品**（Products）→ **Claude Duet**。上面写着 Duet「将于 2026 年 12 月 17 日自动启用」，并提供两个按钮：**立即启用**（Enable now）和**保持禁用**（Keep disabled）。

点击立即启用会翻动不止一个开关。以下是我们启用后页面上立刻呈现的设置：

- Claude Duet 中的云端浏览器：开
- 访问其他 Claude 应用（每位成员自己的历史聊天）：开
- Claude Code 会话（云端和成员电脑上的）：开
- Cowork 任务：开
- 项目（成员的私有项目）：关
- 主动工作的用量额度（usage credits）：关

Claude Code 那一行要读两遍。它允许 Duet「读取、发消息给、停止、重命名、归档和恢复每位组织成员自己的会话」，并警告「消息可以指示会话采取行动，比如运行代码」。如果你的团队把 Claude Code 指向生产仓库，在 12 月 17 日之前把这个开关定下来，不要拖到之后。

![Team 套餐在点击立即启用后的 Claude Duet 组织设置，其中 Claude Code 会话访问为开、主动工作的用量额度为关](images/img-01-51cdd4.png)

1. Claude Code 会话
2. 主动工作的用量额度

主动工作的用量额度默认保持关闭。当成员触到限额时，他的晨间简报和定期检查会暂停，直到限额重置。只有在设定了你认可的支出上限时才开启它，因为此后后台工作会动用组织的额度。

## 打开 Claude Duet 并完成引导

Duet 在 claude.ai/duet 打开，第一屏把你往手机上引（「Claude Duet 在手机上效果最好」），配有 iOS 和 Android 的二维码。在桌面上就点**或在网页上继续**（Or continue on the web）。接着是六屏，其中两屏值得多看一眼，而不只是点「下一步」。

第三屏「Claude Duet 如何使用你的数据」是诚实的一屏。Duet 在你离开时行动，读取你的聊天、项目和编码会话，并可能把你的信息发送给连接器、网站和人。它对组织也是可见的：「所有者可以读取 Claude 的笔记，也可能看到你的其他 Claude Duet 数据。」在 Team 套餐上这句话很要紧，因为你与 Duet 的对话串（thread）对运营这个组织的人来说并不私密。

![Claude Duet 的引导屏，说明它如何使用你的数据，包括在你离开时行动以及对组织所有者可见](images/img-02-5fac75.png)

第五屏列出已经连接到你的 Claude 账号的连接器，Duet 全部继承。我们的页面在我们还没在 Duet 里批准任何东西之前，就把 Gmail 列为已连接，并在旁边提供 Slack、Calendar 和 Drive。下面有这样一句：「Claude Duet 可以在几乎每个连接器中读取和行动而无需询问，包括你已连接的健康或财务类连接器。」在完成引导之前，把你不希望智能体按计划读取的东西断开。在 Claude 里关掉某个应用，在 Duet 里也会关掉。

最后一屏询问浏览器通知，然后主对话串打开。Duet 的第一条消息不到一分钟就到了。它用两句话正确描述了这个邮箱，并在任务页留下三个想法：应用供应商当天邮件发来的更正、回复一个未读的活动邀请，以及把承诺给合作伙伴的文章数据发过去。

![Claude Duet 的任务页显示由 Gmail 邮件串生成的三项建议任务，每项都有「开始」（Start）按钮](images/img-03-400f25.png)

三项都是真实且当下的，这在第一天既让人印象深刻，又有点让人不安。在你按下**开始**之前，它们都不会运行。在那之前，它们待在「已建议，还不在你的清单上」之下。

## 交给 Duet 一个任务，并读审批卡

任何离开你账号的东西都会作为一张你批准的卡片回来，而这张卡正是你检验 Duet 判断力的地方。我们让它写一封拒绝邀请并索要媒体资料包（press kit）的回复，并告诉它先不要发送或保存任何东西。草稿大约 20 秒后回来。它以一张邮件卡的形式到达，带上收件人、主题和正文，还有两个按钮：**编辑**（Edit）和**发送**（Send）。

![Claude Duet 的邮件草稿审批卡，带「编辑」与「发送」按钮，并注明在 Gmail 中没有发送或保存任何内容](images/img-04-22656e.png)

那张卡上有两个细节值得抄进你自己的习惯。Duet 确认「在 Gmail 中没有发送或保存任何东西」。它还注意到发件人的一位同事被抄送在原始邀请上，并问是否要把她包括进来，这正是匆忙的人会跳过的那种检查。我们把卡片留着没有发送。

不过并非每个动作都会得到一张卡。管理 FAQ 列出了在连接器工具的「始终允许」（Always allow）关闭时，Duet 可以自行做什么。这包括在 Claude Docs 中创建或编辑文档、保存邮件草稿、更改标签，以及添加没有宾客的日历活动。例行任务（routines）自行运行，不会总是先问，不过自动模式（auto mode）仍会检查重要动作，付款始终需要批准。成员还可以在一次任务的至多 4 小时内允许某些改动，对这类情况，FAQ 告诉所有者：「要让这些操作保持审批，把那个设置打开再关掉一次。」我们没有测试那个开关。

## 从 Duet 启动 Claude Code 会话

Duet 可以打开并驾驭 Claude Code 会话，这是多数开发者会在意的部分。我们让它在我们某个公开的 GitHub 仓库上启动一个云端会话，列出所有 TODO 和 FIXME 注释，只读。大约 30 秒后，它贴出一张标题为「在 ansible 中启动会话？」（Start a session in ansible?）的卡片，有三行可以在启动前更改：

- 位置（Where）：Cloud（云端），或你的电脑（用于本地会话）
- 仓库（Repository）：该 GitHub 仓库，或无仓库（No repository）
- 权限（Permission）：Auto（自动）、Accept edits（接受编辑）或 Plan（计划）

Duet 预选了**自动**（Auto），菜单把它描述为「运行它判断风险较低的部分，阻止其余的，很少询问」。对任何你说是只读的事，在按「启动会话」之前把它切到**计划**（Plan，「先探索并给出计划，再编辑」）。提示词里的一句话不是权限边界。[Claude Code 速查表](https://computingforgeeks.com/claude-code-cheat-sheet/) 介绍了会话运行后每种模式允许什么。

![Claude Duet 的卡片，请求在一个 GitHub 仓库上启动 Claude Code 云端会话，「权限」行与「启动会话」按钮已标出](images/img-05-d726b0.png)

1. 权限
2. 启动会话

我们把卡片切到计划，按下启动会话。Duet 确认「已在云端启动」，并给出「打开会话」链接，麻烦就是从这里开始的。

### 错误：「此会话的所有者没有可用的 GitHub 连接」

会话在克隆那一步几秒内就死了。Claude Code 页面显示「克隆仓库失败」，并附这条消息：`Authentication failed for the repository "c4geeks/ansible": This session's owner has no working GitHub connection. Connect or reconnect GitHub in Claude settings, then start a new session.`（译注：意为「仓库 "c4geeks/ansible" 认证失败：此会话的所有者没有可用的 GitHub 连接。在 Claude 设置中连接或重新连接 GitHub，然后启动新会话。」）Duet 在提供那张卡片时，并没有检查该账号是否已连接 GitHub。失败的会话无法恢复，所以你只能连接 GitHub 再启动一个新的。

![由 Claude Duet 启动的 Claude Code 云端会话在「克隆仓库」处失败，报 GitHub 认证错误](images/img-06-adf4b4.png)

更糟的部分在后面。我们问 Duet 会话进行得怎样，它回答「它还在启动中，所以还没有列表」，而它自己的侧边栏已经写着「无法完成」（Couldn't finish）。直到我们指出这一点，它才回复「你说得对，我看错了」，并解释了缺少 GitHub 连接。Duet 的限额说明警告它「可能误读一个对话串或误判什么紧急」。对它关于其他会话的状态报告也同样对待，在据此行动之前自己打开那个会话。

![Claude Duet 把一个失败的 Claude Code 会话报告为仍在启动，被指出后才自我纠正](images/img-07-6824ba.png)

一个不需要 GitHub 的会话第一次就成功了。我们要求一个无仓库、计划模式的云端会话，只打印操作系统发行版、CPU 数、空闲内存和 Python 版本。不到一分钟，Duet 就在对话串里贴出结果：Ubuntu 24.04.5 LTS、4 个 CPU、约 15 GiB 空闲内存且无 swap、Python 3.13.18。会话记录与之相符。计划模式仍然在会话自己的工作区里写了一个小的计划文件，所以「计划」意味着不编辑你的代码，而不是零写入。

本地的 Claude Code 会话会出现在 Duet 的侧边栏，标为「你的电脑」（Your computer），如果管理员开关允许，Duet 也可以给它们发消息。[Claude Desktop 与 Claude Code 安装指南](https://computingforgeeks.com/install-claude-desktop-claude-code-linux/) 覆盖了本地这一侧。

## 写常设规则

规则是你在默认值之外收紧 Duet 的方式，添加规则最快的办法是在聊天里说出来。我们输入「新规则：在你就任何活动邀请回复是否出席（RSVP）之前，总是先问我。」Duet 用一个「添加这条规则？」卡片回答，上面写着「Claude 先问你：对任何活动邀请回复是否出席」，并带**不添加**（Don't add）和**添加规则**（Add rule）。在你接受之前，什么都不会改。

![Claude Duet 的对话串显示一个已完成的 Claude Code 会话结果，后面跟着一张「添加这条规则」审批卡](images/img-08-24c1e1.png)

已接受的规则出现在**设置**（Settings）→ **规则**（Rules）下，那个页面说规则「告诉 Claude 不要做什么、以及什么时候问你」。页面还说明了顺序：「安全检查先于你的规则。」规则可以让 Duet 更频繁地询问，但没有规则能让它跳过 Anthropic 对付款和类似操作保留的检查。对工作邮箱来说，不错的头几条规则是：

- 在回复公司以外的任何人之前先问我
- 在拒绝或接受邀请之前先问我
- 永远不要给我电脑上的 Claude Code 会话发消息
- 周末不要给任何人发邮件

## 设置晨间简报与安静时段

Duet 的主动一侧是**设置**→**通知**（Notifications）下的三个开关，三个默认都开着。晨间简报在「每天早晨安静时段结束时」到达，说明当天需要你的是什么。定期检查在白天寻找任何不能等的事。安静时段默认为 23:00 到 08:00，Duet 从设备取时区，所以你出差时检查一下。

![Claude Duet 的通知设置，含晨间简报、定期检查、23:00 到 08:00 的安静时段与时区](images/img-09-346caa.png)

刚完成引导后，用量页列出了第二天早晨的头几次定时运行：定期检查在上午 8:13，晨间简报在上午 8:43。两者都落在安静时段结束后的第一个小时里。浏览器通知是另一个开关。在你点击「此浏览器中尚未开启通知」（Notifications aren't on in this browser yet）旁边的**开启**（Turn on）之前，简报会在对话串里等你，而不是通知你。

## 留意每周限额

Duet 没有自己的独立额度。它与聊天、Claude Code 和 Cowork 共用你套餐的限额，管理页面警告说「它比你套餐中聊天所用的用量更多」。**设置**→**用量**（Usage）把你的一周分成 Claude Duet 与其他产品，并列出将会动用它的定时任务。

![Claude Duet 的用量页显示每周限额还剩百分之三，分为 Claude Duet 与其他产品，并列有定时定期检查与晨间简报](images/img-10-9d5ff5.png)

经过一周繁重的 Claude Code 工作，我们的账号已经降到「你这周还剩 3%」。在引导、一封邮件草稿和两个 Claude Code 会话之后，页面仍写着「Claude Duet 还没有任何用量」（Nothing from Claude Duet yet），Duet 份额为 0%。这个计量器明显滞后，所以不要用它判断一个大任务。同一场会话里，对话串下方的横幅（「你已用掉每周限额的 75%」）也与用量页不一致。如果你接近每周上限，那么当 Duet 的后台检查分享同一个用量池之后，我们关于[削减 Claude Code token 用量](https://computingforgeeks.com/reduce-claude-code-token-usage-tools/)的笔记就更重要了。

## 暂停或删除 Duet 保存的东西

暂停和删除都在**设置**→**账户**（Account）→**关闭 Claude Duet**（Turn off Claude Duet）下。**暂停所有定时任务**（Pause all scheduled tasks）会停止定期检查、晨间简报和定时任务，直到你恢复它们。聊天继续工作，已经在运行的东西继续跑，一次性提醒仍会触发。页面还说「Claude Code 中的例行任务继续运行」，所以暂停 Duet 并不会停掉你在那边设置的定时工作。

![Claude Duet 的关闭页面，含「暂停所有定时任务」与「删除数据」选项](images/img-11-ff7d65.png)

**删除数据**（Delete data）会清空 Duet 自己的数据，而「你的 Claude 账号保留」。断开一个应用也不会移除 Duet 已经从它那里读到的东西。这些信息可能留在它的聊天、任务和记忆里，按 Anthropic 的 [Duet 帮助文章](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet)，你可以单独重置 Claude 记住的内容。同一个账户页面上还有**让 Claude 从网站登出**（Sign Claude out of websites），它会把 Duet 的云端浏览器从它登录过的每个网站登出，而不碰你自己的设备。

## 在团队拿到它之前先收紧

对 Team 所有者来说，12 月 17 日是需要围绕它安排的日子，因为「立即启用」授予的访问权限超过多数团队第一天所需。在那之前，在组织设置里把这份清单过一遍：

1. 自己选「立即启用」或「保持禁用」，别让日期替你做决定
2. 如果成员在生产仓库上运行 Claude Code，关掉 Claude Code 会话访问
3. 除非某个团队真的在那里协作工作，否则让项目访问保持关闭
4. 在有一周用量数据之前，让主动工作的用量额度保持关闭
5. 在成员连接个人收件箱之前，告诉他们所有者可以读 Duet 的笔记
6. 要知道删除组织的 Duet 数据需要先关闭 Duet，7 天后开始，无法撤销，且 Duet 必须保持关闭 30 天

对个人用户，建议短一些。在引导前修剪你的连接器，对任何只读的事把 Claude Code 卡片切到计划。为你希望 Duet 询问的事写规则，并在相信 Duet 对某个会话的总结之前自己打开那个会话。你加到 Claude 的插件也会出现在 Duet 里，所以在交给它更大的任务之前，读一读 [Claude Code 插件指南](https://computingforgeeks.com/claude-code-plugins-guide/)。
