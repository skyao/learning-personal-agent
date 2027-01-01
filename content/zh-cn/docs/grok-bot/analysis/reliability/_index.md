---
title: "Grok Bot：实际效果与可靠性"
linkTitle: "实际效果与可靠性"
weight: 120
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  在多家社区和媒体的横向实测中，Grok Bot 在接入工作系统的任务上多次排第一，评价集中在「就是能用」、成品质量高；在订票、地点问答、专家评分基准这类不依赖连接器的测试里处于中游；12 月的 PersonalAgentEval 模拟评测（50.0%，跟踪产品中第四）和 AI Spotlight 四款同题测试（最难一轮输给 Gemini Tasks）也是如此。12 月下旬 Deepwater 的六款同机测试中，它以 93% 居首，领先来自真实购物与代打电话，跟进类只有 75%。反复出现的问题是用量上限、多 Bot 长期运行与协作不稳定、编码修复不可靠、默认设置下回复慢，以及官方文档自列的一批连接与例程故障。
---

## 概要

- 工作类任务的横向实测中，Grok Bot 多次排第一：Pat Simmons 的模拟咖啡公司三项工作全胜（总体 A-），Claire Vo 的九项任务综合第一（93%），Enterpret 的用户帖子统计中「完成任务」「完成设置」两项都排 12 款第一。日常杂事类的 Wired 记分卡上，它不在前两名。
- 评价最一致的优点是上手简单、成品可用：Claire Vo 在 2026-08 的首测中说它「就是能用」，Top5Apps 把它评为「最适合重复性工作交接」。
- 用户反馈最集中的问题是用量上限。Enterpret 统计中它在「为智能体付费」一项垫底；2026-11-01 前后用量被收紧，Musk 确认不是故障（见[开放与价格]({{< relref "/docs/grok-bot/analysis/access-pricing" >}})）。
- 长期、多 Bot 运行的报告以失败为主：Reddit 用户称 4 个 Bot 做电商上架时基础操作反复出错，6 个 Bot 的团队第一天用掉约 42% 的周额度。这些报告都经中文自媒体转述。
- 2026-11 的新报告补了两类问题：Bot 说不清自己做过什么（NewCore 报告中，Bot 两次否认自己夜里调用过应用，因为后台轮次不在它的历史里）；主动触发的通知太多（一位用户第一周「差点把它删了」，收紧提示后 82% 的触发保持静默）（[NewCore：无人值守的数据请求]({{< relref "/docs/grok-bot/sources/community/2026-11-17-newcore-unattended-data-requests" >}})、[Timeline：位置触发 Bot]({{< relref "/docs/grok-bot/sources/community/2026-11-21-timeline-grok-bot-symbiosis" >}})）。
- 官方没有公布完成率或出错率。帮助文档和更新日志公开列出了一批已知问题与修复，包括例程共享速率限制导致运行失败、回合静默结束、文件「悄悄丢失」等。
- 2026-11 下旬至 12 月初的新一批同题测试把结论分成两半：接入工作账号的只读任务上，Grok Bot 以 25/30 对 16/30 胜过 Claude Duet（作者称「主要是一个连接器分数」）；在旅行订票（7.9 分第三）、PersonalAgentBench（65%，并列第 4）、PlaceBench（73 分，与 Muse、Duet、Instinct 在误差范围内）中处于中游，Dots 在后两项居首（[六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}})、[旅行订票实测]({{< relref "/docs/industry/sources/community/2026-10-01-assistant-benchmark-travel-report" >}})、[六智能体基准实测]({{< relref "/docs/industry/sources/community/2026-10-28-personal-agent-bench-micro1" >}})、[地点题基准实测]({{< relref "/docs/industry/sources/community/2026-11-18-placebench-six-assistants" >}})）。
- 默认设置下回复可能很慢：AgentMsgr 11 月实测未设唤醒方式时 74 分钟才回复，设唤醒链接后降到 8 分钟、1 分 44 秒（[AgentMsgr 深度评测]({{< relref "/docs/grok-bot/sources/community/2026-11-10-grok-bot-review-agentmsgr" >}})）。
- 12 月新收的同题对照仍没有改变工作任务领先、其余中游的格局：PersonalAgentEval 在模拟个人世界里给 Grok Bot 的任务完全解决率是 50.0%，低于 Instinct（60.5%）和并列的 Duet、Dots（55.9%）；The AI Spotlight 单人单次的四款测试中，它赢了旅行一轮，最难的开店一轮被评为「失败了」；Sengi 的招聘寻源测试中，它的前 10 名得分排第二，头号人选是全场最好的一位（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})、[四智能体同题实测]({{< relref "/docs/industry/sources/media/2026-12-02-four-agent-same-prompt-test" >}})、[Grok Bot招聘寻源测试]({{< relref "/docs/industry/sources/community/2026-12-11-sengi-grok-bot-recruiting-test" >}})）。业務システム.com、Secmunch、NeatRead 等几篇 12 月对照没有实测 Grok Bot，只按公开信息列表。
- 12 月的新报告补了两类行为：做完一段就停下等用户（Sengi 测试中收到 6 次「Please continue.」，而后台搜索一直在跑）；出了故障会主动说明（Bloomberg 记者称改 Google 密码导致日历连接断开时「Grok Bot 立刻通知了我」）。用量仍是最常见的抱怨：Bloomberg 称它比其他产品更快触及每周上限，Vaul Labs 的作者用最便宜的方案两天就撞到上限（[Grok Bot招聘寻源测试]({{< relref "/docs/industry/sources/community/2026-12-11-sengi-grok-bot-recruiting-test" >}})、[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})、[四款并行两周体验]({{< relref "/docs/industry/sources/community/2026-12-10-vaullabs-fall-for-grokbot" >}})）。
- 官方 12-08 至 12-11 的更新日志（v1.9.0 至 v1.11.1）又修了一批报告与实际不符的问题：无法发到 Slack 时不再声称已发送，餐厅预订看到确认后才报告完成，已购买的购物车条目不会被再次购买（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。
- **12 月下旬的新结论。** Deepwater 在同一部 iPhone 上给六款产品各跑 114 次测试，Grok Bot 通过率 93%，领先 Instinct（87.0%）和 Muse（86.1%）；购物 9 次成 8 次、电话 9 次全成，跟进类 75%（[Deepwater 六款实测]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})）。此前工作任务领先、其余中游的判断需要修正：在需要花钱和打电话的消费类任务上，它也领先。
- **多 Bot 协作有了对照数据。** Kingy 的六个虚构商业决策，单 Bot 通过 6 个，三 Bot 团队通过 1 个，差距主要来自管理者没拿到员工记录，不是判断错误（[Kingy：多 Bot 决策测试]({{< relref "/docs/grok-bot/sources/community/2026-12-31-grok-bot-sponsorship-test" >}})）。

## 横向实测：工作任务领先，日常任务一般

| 测试方 | 时间与条件 | Grok Bot 的结果 | 资料 |
| --- | --- | --- | --- |
| Pat Simmons（AI for Mortals） | 模拟咖啡公司约四小时客服，另有旅行、YouTube 调研两项；咖啡公司由 Opus 5.5 打分 | 三项工作全胜；咖啡公司总体 A-（Dots B，Muse D） | [Pat Simmons 对比]({{< relref "/docs/industry/sources/community/2026-10-06-pat-simmons-grok-muse-dots" >}}) |
| 程序员鱼皮 | 个人账号，接入 X | 简报、发帖复盘可用；视频「每页长得都一样的 PPT」；复杂任务偶尔掉链子 | [鱼皮实测]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}}) |
| Wired（Reece Rogers） | 一天五项日常任务，每项 1–5 分，六款同测 | 晨间选题 1、午餐 4、日程冲突 2、度假行程 4、失眠建议 5；最佳整体为 Dots | [Wired 全面对比]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}}) |
| Claire Vo（ChatPRD） | 九项真实任务，非受控，Claude 依她的记录打分 | 综合第一，报告 93%（Duet 79%）；缩略图、收件箱待办、买鞋胜出 | [ChatPRD 九项任务]({{< relref "/docs/industry/sources/community/2026-10-29-chatprd-four-agents-nine-tasks" >}}) |
| Kunal Ugale（Medium） | 真实收件箱分拣，与 Muse 对比 | 本次占优；与 Muse 同样漏查已发送文件夹 | [收件箱测试]({{< relref "/docs/industry/sources/community/2026-10-29-grokbot-muse-inbox-test" >}}) |
| Top5Apps | 同账号同任务（订餐、跟进邮件、小额购买、调整日程），加权评分 | 4.4 分第三（Muse 4.6，Instinct 4.5），「最适合重复性工作交接」 | [Top5Apps 排名]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}}) |
| Enterpret | 27.7 万条帖子的用户反馈统计，12 款 | 总排名第三（57.9）；「完成任务」「完成设置」第一，「为智能体付费」垫底 | [Enterpret 用户排名]({{< relref "/docs/industry/sources/community/2026-11-03-personal-ai-agents-users-prefer" >}}) |

2026-11 下旬至 12 月初收进资料库的五份同题测试（含两份 10 月发表、后来补收的）：

| 测试方 | 时间与条件 | Grok Bot 的结果 | 资料 |
| --- | --- | --- | --- |
| Assistant Benchmark | 真实账户、真实订票，五款同测订票、选座、升舱、改签、退票；八维度评分，订票速度占综合分 40% | 综合 7.9 分第三（Miso 9.3、Instinct 8.0、Dots 7.1、Muse 6.9）；订票执行 10 分，改签 7 分；五款都订到票 | [旅行订票实测]({{< relref "/docs/industry/sources/community/2026-10-01-assistant-benchmark-travel-report" >}}) |
| PersonalAgentBench（micro1） | 20 题，六款，专家评分，以 Google Workspace 为主 | 任务完成率与可信完成率均为 65%，与 Instinct 并列第 4（Dots 80%/80% 居首）；作者称它处理直接的多模态与沟通任务，优于优先级排序、依据与账户状态类工作 | [六智能体基准实测]({{< relref "/docs/industry/sources/community/2026-10-28-personal-agent-bench-micro1" >}}) |
| AIMultiple | 九日，四款常驻智能体各给一个 Gmail 邮箱与同一份说明，做竞品监测与事实核查 | 47 条新内容中抓到 22 条（报告共列 33 项），Dots 21 条、Hermes 24 条、Duet 12 条；数字来自自动标注 | [九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}}) |
| PlaceBench（Voygr） | 150 道地点题、121 个城市，评分模型为 Claude Opus 5.5 | 73 分（95% 区间 64–82），答错 12 题，中位用时 29 秒；Dots 92 分居首 | [地点题基准实测]({{< relref "/docs/industry/sources/community/2026-11-18-placebench-six-assistants" >}}) |
| 六项工作任务对照 | 只读，各跑一次，1–5 分，与 Claude Duet 对照 | 25/30 对 16/30；Duet 能尝试的四轮里均分 4.0 对 3.0 | [六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}}) |

这些测试的口径差别很大，作者大多自己说明了局限。Claire Vo 称 93% 和 79% 没有透明的评分公式，应当作「这次运行的总结，而不是可移植的性能统计数据」，并说明 Muse 没有接 Slack、GitHub。Medium 收件箱测试的资料页只有链接，摘要依据搜索索引摘录，作者称只是「一次快照」。

从排名分布看，可能的解释是：Grok Bot 的优势集中在需要产出成品、跨多个工作系统的任务上，在要求长时间深度研究或日常生活事务的任务上并不突出。依据是 Pat Simmons 和 Claire Vo 的工作类测试都排第一，而 Wired 的晨间选题只得 1 分（Wired 记者称只有 Muse 和 Dots 在要求的 30 分钟里持续研究），Pat Simmons 也建议「个人生活，用 Muse」。

## 做得好的地方：成品可用、能绕过拦截

- **客服与运营。** Pat Simmons 的模拟中，Grok Bot 发出 58 封回复（Dots 42 封），在回复里直接处理问题，例如直接寄免费替换品；网站任务中修复坏链接、让图片加载快 15 倍、按品牌指南重写文案并保留原设计（[Pat Simmons 对比]({{< relref "/docs/industry/sources/community/2026-10-06-pat-simmons-grok-muse-dots" >}})）。
- **成品形态。** Claire Vo 认为收件箱分拣的胜负在界面：Grok Bot 把待办放进带勾选框的文档，「能充当我的幕僚长」；Slack 回复「听起来最像我」，但 Dot 多问了是否远程、有无报酬，更理解决策（[ChatPRD 九项任务]({{< relref "/docs/industry/sources/community/2026-10-29-chatprd-four-agents-nine-tasks" >}})）。
- **通过网站拦截。** 旅行任务中，Dots 被 FlightHub 的机器人检查拦住，Grok Bot「直接通过」，并找到总计 709 美元的航班和三晚 497 美元的 Airbnb（Muse 分别为 801、633 美元）；作者称它此前在另外两款被拦时也进入了 Amazon（[Pat Simmons 对比]({{< relref "/docs/industry/sources/community/2026-10-06-pat-simmons-grok-muse-dots" >}})）。Claire Vo 的买鞋任务中，Grok 找到了不错的选项，Claude 被封锁网站困住。
- **个人事务的成功案例。** 据施言转述的 Reddit 帖（10 月 22 日），一位用户让 Grok Bot 翻出一笔 240 英镑的会计师费用错账和一笔 119 英镑的保险退款，合计 359 英镑；Bot 整理证据、草拟邮件，用户检查后发出（[施言十个案例]({{< relref "/docs/industry/sources/community/2026-11-10-shiyan-ten-overseas-cases" >}})）。
- **上手与工作方式的变化。** 早期用户 James Pember 称过去一周因 Grok Bot 发生的工作流变化比过去 6 个月还多，但说不清是模型、运行框架还是集成质量的作用（[Pember 通讯]({{< relref "/docs/grok-bot/sources/community/2026-10-04-james-pember-grok-bot-is-really-good" >}})）；Datawhale 的作者称它是「目前 Personal Agent 体验的代表之作」（[Datawhale 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})）。

## 典型失败

### 编码修复不可靠

Claire Vo 的 Sentry bug 修复任务中，Grok 很快，但修复方式是「放宽了验证」，接受本应被拒绝的输入，作者称「速度并没有让这个改动正确」；Dot 最接近预期（[ChatPRD 九项任务]({{< relref "/docs/industry/sources/community/2026-10-29-chatprd-four-agents-nine-tasks" >}})）。Pat Simmons 也写明「我不会信任它做日常编码」，建议让它把大的编码工作交给 Claude Code 或 Codex（[Pat Simmons 对比]({{< relref "/docs/industry/sources/community/2026-10-06-pat-simmons-grok-muse-dots" >}})）。

### 状态不一致与时序错误

Pat Simmons 的咖啡公司测试中，Grok Bot 在后台暂停了售罄商品，但网站仍在销售，这一项只得 B；客户 Greta 写下「Please DON'T cancel」两分钟后，它仍取消了她的替换。其他得分较低的是保持记录整洁 B、大销售线索 B+（[Pat Simmons 对比]({{< relref "/docs/industry/sources/community/2026-10-06-pat-simmons-grok-muse-dots" >}})）。

### 视觉与多媒体成品粗糙

- YouTube 任务中，Grok Bot 的调研最详尽、标题最像作者本人风格，但没有做出缩略图、只给了样稿，并两次触到用量限制（Pat Simmons）。
- Claire Vo 的短视频任务中，叠加层「很丑」，有一个落在人物额头上；发布视频遵循了她的技能，但有布局问题和内容溢出。
- 程序员鱼皮让它做热点速览视频，交付的是「每页长得都一样的 PPT」，原定的中文配音因语音服务连接失败没有做成（[鱼皮实测]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})）。

### 多 Bot 长期运行：不稳定、管理成本高

施言转述的两篇 Reddit 帖都来自重度用户（[施言十个案例]({{< relref "/docs/industry/sources/community/2026-11-10-shiyan-ten-overseas-cases" >}})）：

- 9 月 7 日，一位电商老板用 4 个 Grok Bot 做商品上架。复制粘贴、填写页面等基础操作仍会出错；他为各 Bot 写了大量 Skill 文件，「该出错还是出错」，前一天能完成的步骤第二天又会出问题，需要经常介入。
- 另一位用户搭了 6 个 Grok Bot 的团队，第一天用掉约 42% 的周额度，还要处理浏览器登录、任务故障和额度分配，「管理成本倒是先上来了」。

这两条是自媒体对 Reddit 截图的转述，资料页没有原帖链接，只能算单个用户的报告。一位早期用户的 BotOps 做法也说明多 Bot 需要人工管理：用表情前缀标记 Bot 的状态，其中有「死掉 / 失败」一类（[Granda BotOps]({{< relref "/docs/grok-bot/sources/community/2026-09-06-granda-botops" >}})）。

### 说不清自己做过什么

NewCore 的网关日志记录到两个 Bot 在无人对话时发起的 31 次读取。作者直接问 Bot 前一晚是否调用过网关，Bot 回答：「没有。我没有发起任何 NewCore 工具调用。」作者认为它是真诚的：主 Bot 的后台检查由服务端发起，不在聊天历史里，虚拟机里也查不到日志（[NewCore：无人值守的数据请求]({{< relref "/docs/grok-bot/sources/community/2026-11-17-newcore-unattended-data-requests" >}})）。另一个 Bot 答应所有者不再主动做定期检查，第二天早上仍在继续。作者是网关厂商，调查对象只有两个 Bot。

推断：这是可靠性问题，不只是安全问题。用户靠询问 Bot 来核对它做过什么，而 Bot 的回答只覆盖聊天里发生的部分；Bot 的承诺（「不会再主动提供定期检查」）也管不到平台层的后台检查。

### 主动触发的噪声

Timeline 的作者把手机位置事件接进 Grok Bot 后，第一周转发每个停留点、配一句宽泛的提示，结果收到 140 词的鸡汤式通知，室内定位漂移时 Bot 还翻出三个月前的笔记，作者「差点把它删了」。改为具体例程的短清单，并要求停留点不能高置信度匹配任何一条时「什么都不输出」后，一周 34 个停留点中 28 个静默（82%）（[Timeline：位置触发 Bot]({{< relref "/docs/grok-bot/sources/community/2026-11-21-timeline-grok-bot-symbiosis" >}})）。同一作者另一篇写道，一次性的监视任务如果不设过期，Bot「会乐于永远轮询下去」（[Timeline：按位置省额度]({{< relref "/docs/grok-bot/sources/community/2026-11-23-timeline-footsteps-quota" >}})）。

### 默认设置下回复慢

AgentMsgr 的作者称每天使用 Grok Bot，2026-11-06 至 11-09 测了回复耗时：未设任何唤醒方式时 74 分钟才回复，要等应用下次打开；设唤醒链接后首次 8 分钟、第二次 1 分 44 秒（[AgentMsgr 深度评测]({{< relref "/docs/grok-bot/sources/community/2026-11-10-grok-bot-review-agentmsgr" >}})）。官方部署指南的说法与此相合：Bot 没有响应可能是额度用完（「并不总会显示」）或服务中断，建议查 status.cursor.com（据 [实测：Grok Bot 指南]({{< relref "/docs/grok-bot/sources/community/2026-11-15-grok-bot-setup-running-bots-office" >}}) 转述文档）。

### 浏览器操作要人补一步，简报会漏信息

- 旅行订票实测中，Grok Bot 订票、选座、退票都完成了，但改签是「在浏览器卡住后」由测试者点了「更改航班」，升舱也「需要浏览器协助」；从搜索到结账超过 10 分钟（[旅行订票实测]({{< relref "/docs/industry/sources/community/2026-10-01-assistant-benchmark-travel-report" >}})）。
- 六项工作任务对照中，Grok Bot 的晨间简报漏掉了一条 Slack 消息：同事被锁在仓库之外，卡住了作者的两份 PR，Duet 抓到了；收件箱分拣写的两份草稿中，一份留了方括号占位符（[六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}})）。
- AIMultiple 九日实测中，它有两次把事实核查报告的标题和第一个问题写在同一行，11 月 11 日为六个页面只保存了一个标题（[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})）。

### 被平台拦截

据 Not a Tesla App 2026-10-15 的报道，一位 X 用户称亚马逊在阻止 Grok Bot 下单，他的一个 Bot 专门处理亚马逊退货；Musk 此前的回应是让 Bot 去其他商店购买（[亚马逊屏蔽]({{< relref "/docs/grok-bot/sources/media/2026-10-15-notateslaapp-amazon-blocked" >}})）。这与 Pat Simmons 10-06 发布的测试中「进入 Amazon」的描述不一致，两者时间不同，资料无法判断拦截从何时开始、覆盖哪些操作（拦截与连接器详见[连接器]({{< relref "/docs/grok-bot/analysis/connectors" >}})）。

## 官方的说法：公开已知问题，没有公布数字

资料中没有官方的任务完成率、出错率或可用性数字。官方的做法是在文档里写明失败情形和处理方法：

- **已知问题（截至 2026-11-05 的帮助文档）。** 例程可能因「所有 Grok Bot 例程共享的一个限制」报速率错误，即使自己的运行次数未超限，失败运行不自动重试，需手动重跑（[帮助：例程]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-routines" >}})）；桌面应用的 Zoom 授权报错 4700，SharePoint 应用级权限报错 AADSTS50011（[帮助：连接应用]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-connect-apps" >}})）；iOS 26 以上的 iPhone 1.18.0 新建登录没有保存按钮，1.19.0 修复并逐步推出（[帮助：秘密]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-secrets" >}})）。官方对前三个都写「这是一个已知问题，我们的工程师正在修复」。
- **运行环境的失败。** 计算机显示「正在重新连接」或「无法连接」时 Bot 无法完成一轮；恢复或重置失败只建议重试一次，再联系支持（[文档：计算机与应用]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-computer-and-apps" >}})）。有些网站会因数据中心 IP 阻止 Bot（[安全 FAQ]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-security-faq" >}})）。
- **更新日志里的修复。** 截至 v0.79.3 的更新日志（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）记录了多项可靠性修复：Bot「更可靠地回复，而不是静默结束回合」；Bot 声称发送的文件不再「悄悄丢失」；Gmail 发送与回复不再报告缺少工具；下单前重新核对已批准的配送方式和总额；批准 Link 付款后继续检查约十分钟；无人接回交给用户的计算机时，聊天在 24 小时后不再显示「等待你」。这些条目说明此前存在对应的问题，但没有说明发生频率。
- **建议用户复核结果。** 工作类文档建议要求 Bot 区分源系统事实、假设、已完成动作和待批准动作，保留来源链接、截图、时间戳与操作日志，对快速变化的数据「不要只依赖截图」（[文档：工作]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-work" >}})）。官方的 Data Bot 案例也承认数据团队仍处理需要更多判断的分析，并在了解它「在哪些方面需要额外指导」（[Data Bot]({{< relref "/docs/grok-bot/sources/official/2026-11-02-data-bot" >}})）。

- **2026-11 新文档的已知限制。** Okta FastPass 文档列出：在口令提示按 Ctrl+V 会让 Linux 版 Okta Verify 崩溃，要右键粘贴；Okta Verify 窗口 5 分钟无登录后关闭；Okta 收不到设备型号（[文档：Okta FastPass]({{< relref "/docs/grok-bot/sources/official/2026-11-11-xai-docs-okta-fastpass" >}})）。Microsoft Teams 文档附了一张故障表，覆盖未启用、Bot 仍是草稿、等待或被拒批准、组织不允许自定义应用、被应用策略阻止、连接过期、设置中（最长约一小时）等情形（[文档：Microsoft Teams]({{< relref "/docs/grok-bot/sources/official/2026-11-12-xai-docs-microsoft-teams" >}})）。
- **2026-11-30 至 12-03 的更新日志（v1.4.0 至 v1.7.0）。** v1.4.0 修复了购物中的误报：Bot「只有在商店确认后才会说订单或预订已完成」，购买失败时说明商店不接受用户的卡品牌，无法加载价格的酒店在 45 秒内说明。v1.6.0（含 1.5.0）让出问题的例程停下而不是空转：页面一直被阻止、设置未完成、一天内读不到任何内容的例程会暂停并说明（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。前一条说明此前 Bot 可能在商店未确认时就报告完成，同样没有给出频率。
- **例程限额与计算机恢复的现行说明（2026-12-01 收集的文档）。** 超过任一每小时限额的运行「会失败并报错」，不自动重试（[docs：例程触发器]({{< relref "/docs/grok-bot/sources/official/2026-12-01-xai-docs-routine-triggers" >}})）。计算机页新增了更新与重置的注意事项：不要在一次更新或重置进行时开始第二次，「反复重置可能打断仍在完成的恢复」；计算机显示 Reconnecting 时 Bot 无法完成一轮，恢复后要重发消息（[docs.x.ai：电脑与应用]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-computer-and-apps" >}})）。
- **1.0 的自述。** 发布稿称浏览器使用和文档写作更快、更可靠，完成任务所需的资源减少，没有给出数字（[Grok Bot 1.0 发布]({{< relref "/docs/grok-bot/sources/official/2026-11-11-grok-bot-1-0" >}})）。

## 用户反馈：能力强，被上限和管理成本拖累

- 正面评价集中在「能用」：Claire Vo 首测称「GrokBot 最大的优点是它就是能用」，同时认为可控性低，不能选底层模型或深入配置（[Claire Vo 首测]({{< relref "/docs/grok-bot/sources/community/2026-08-18-chatprd-claire-vo-grokbot" >}})）；Top5Apps 转引的早期用户称它是「第一个我会交给从未用过 AI 的人的 AI 产品」。
- 负面反馈集中在用量：Enterpret 的结论是「任务最强，限制最糟」，Grok Bot 表明「一款有能力的智能体仍可能在上限处流失用户」（[Enterpret 用户排名]({{< relref "/docs/industry/sources/community/2026-11-03-personal-ai-agents-users-prefer" >}})）。TechCrunch 报道，万圣节周末一些用户发现每周用量在没有使用的情况下被用满，Musk 2026-11-01 确认不是故障，原因是服务成本「相对收入」高得不可持续（[TechCrunch 收紧用量]({{< relref "/docs/grok-bot/sources/media/2026-11-02-techcrunch-throttles-limits" >}})）。Alpha Flow 一文转引 Enterpret 更新到 11-29 的样本：Grok Bot 与 Muse 合占 54.68% 声量，Grok Bot 口碑 0.415，Muse 0.646（[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})）；口碑只计亲身用过者的发言，与早先样本的「好感」指标口径不同。
- Latent Space 的作者在 beta 期（2026-09-05 发表）用 Cursor Pro+ 账号试了五天。他的结论是 Grok Bot 在软件工程「周边」的工作（产品、设计、销售、内部沟通）表现更好，在深度实现工作里，托管的抽象反而成了限制；没有模型选择器，对上下文和额度消耗的控制手段少；同一个 Bot 里不相关的任务混在一条持续对话里，久了难以判断哪些假设仍然有效（[Latent Space 五天体验]({{< relref "/docs/grok-bot/sources/community/2026-09-05-latent-space-five-days-grok-bot" >}})）。
- AgentMsgr 统计了 X 上个人用户的帖子：108 条负面或中立评测中，47 条主要抱怨用量或价格，其次是可靠性或 bug（22 条）（[AgentMsgr 深度评测]({{< relref "/docs/grok-bot/sources/community/2026-11-10-grok-bot-review-agentmsgr" >}})）。UseWhichTool 归纳 2026-08-23 至 10-22 的 X 与 Reddit 帖子，主题依次是每周用量很快用完、验证码与宕机、热情的重度用户，并提醒 X 由 xAI 运营，那里的声音可能偏向 Grok Bot（[13 款助手对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}})）。
- 程序员鱼皮的评价代表了一般用户的体验：「省心」，但速度不快，「复杂任务偶尔也会掉链子，结果还是得人工检查一遍」。

推断：从 Pat Simmons 的 YouTube 任务（两次触限）、6 Bot 用户第一天用掉约 42% 周额度和 Enterpret 的付费项垫底看，用量上限对重度、多 Bot 用户的影响可能大于能力本身的不足。资料中没有不同档位能支撑多少任务的官方数字，这一点无法量化。

## 2026-11 的独立实测

- Vasquez 两周对照六款产品，Grok Bot 是两款留下来的之一，承担竞品监控和催款提醒；Duet 留下做早上的收件箱（[Vasquez：同一批智能体三款对照]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})）。失败点是夜间定时任务的请求 30 分钟后过期，任务悄悄不执行。对照的 Dots 一次批准被当成对整条邮件往来的同意，两天后给已付款客户误发了催款；Grok Bot 定时任务只出草稿，没有这个问题。
- a16z 的购物测试里，Grok Bot 在 Amazon 结账测试中每次都走到购物车，另三款全部被拦（[a16z：B2A 经济]({{< relref "/docs/industry/sources/community/2026-11-23-b2a-economy-how-agents-buy" >}})）。
- 12 月初补收的几份同题测试见上文「横向实测」第二张表。PlaceBench 的作者说明评分模型是 Claude，而 Duet 基于 Claude；六项任务对照中 Grok Bot 还替作者把 Duet 的提示词输入了 claude.ai，作者自称「其中一位参赛者协助运行了这次测试」，且每条提示只跑一次、没有测用量（[地点题基准实测]({{< relref "/docs/industry/sources/community/2026-11-18-placebench-six-assistants" >}})、[六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}})）。

推断：新一批测试支持上文的解释并加以细化。Grok Bot 领先的测试都依赖它接入的工作账号（25 比 16 的作者自己把差距归于连接器）；不依赖连接器的订票、地点问答、专家评分基准中，它与 Muse、Instinct、Duet 在同一档，Dots 两次居首。依据是 [六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}}) 与 [旅行订票实测]({{< relref "/docs/industry/sources/community/2026-10-01-assistant-benchmark-travel-report" >}})、[六智能体基准实测]({{< relref "/docs/industry/sources/community/2026-10-28-personal-agent-bench-micro1" >}})、[地点题基准实测]({{< relref "/docs/industry/sources/community/2026-11-18-placebench-six-assistants" >}}) 的排名对照；各测试样本小、多为一次运行，这一判断只能算方向性的。
- 访谈中 Lauren Tan 讲了一个自述案例：她与同事和自己的 Bot 在一条约 200 条消息的 Slack 线程里做完一个功能，全程没有打开 Cursor。她还提到，首席工程师 Bot 被告知「不要这样做」后，会在给其他工程师 Bot 的消息里训导它们（[YC 核心团队访谈]({{< relref "/docs/grok-bot/sources/media/2026-11-14-rise-of-ai-coworkers" >}})）。

## 2026-12 的官方指南与访谈：演示和开发节奏，没有完成率

- 官方 Team Bot 搭建指南的结论是「你无法一次到位地做出优秀的团队 Bot」，建议先交付小版本、自己试用、尽早建立反馈循环。演示动图里，Bot 模拟一轮对话与边界情况，第一轮 6 个用例通过 4 个（失败的是超出账号上限的过长回复和一条被重复创建的请求），修复后第二轮 6 项全部通过（[搭建 Team Bot 最佳实践]({{< relref "/docs/grok-bot/sources/official/2026-12-03-guide-best-practices-team-bots" >}})）。这是厂商演示，不是独立测量。
- 同一指南记录了一个真实问题：早期用户授权内部 MCP 服务器时常报「无法访问此网站」，实为 VPN 或本地网络问题；写进 /help 技能后，Bot 先检查服务是否正常并把用户转给 IT 支持（[搭建 Team Bot 最佳实践]({{< relref "/docs/grok-bot/sources/official/2026-12-03-guide-best-practices-team-bots" >}})）。
- Latent Space 12-03 的节目页转述 Lauren Tan：她的团队 10 月合并约 11,000 个 PR，她估计其中新功能不到五分之一，大部分投入缺陷修复、打磨、可靠性和速度。她的演讲同时展示了回滚率与应用性能指标，节目页没有列出这些数字（[深挖 Grok Bot 1.0]({{< relref "/docs/grok-bot/sources/community/2026-12-03-latent-space-deep-dive-grok-bot-1-0" >}})）。
- Top5Apps 12-04 的更新版排名与评分未变，Grok Bot 仍是 4.4 分第三（[5 款智能体 11 月评测]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})）。12-11 版仍未变。

## 2026-12 的同题对照：模拟评测第四，同题测试互有胜负

12-07 至 12-13 收进资料库的对照里，真正让 Grok Bot 动手做题的有三份，另有一份媒体长测只给定性评价：

| 测试方 | 时间与样本 | 各产品结果 | Grok Bot 的情况 | 资料 |
| --- | --- | --- | --- | --- |
| PersonalAgentEval（MatrAIx） | 报告截至 12-01、排行榜 12-03 更新，40 个智能体；每个智能体在自己的产品界面里，从同一模拟人物的应用、记录与历史的独立副本出发，全部关键要求满足才算解决；报告未写任务数和每个智能体跑了几次 | PII（任务完全解决率）：Instinct 60.5、Duet 与 Dots 55.9、Grok Bot 50.0、Poke 33.3、Muse 28.9、Gemini Spark 25.7（排行榜数字，报告正文写 34.2）、Today 19.2、Manus Cue 19.1 | 跟踪产品中第四，L3 级；主动性 50.0（40 个的平均 35.2）；领域分旅行 90.1、跨领域 93.1，家居 63.5 与平均 62.2 几乎持平；案例中按实到货扣款、读出院邮件更新药物清单都得 100 分，向无权的临时监护人发送儿童成绩与课表得 0 分 | [个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}}) |
| The AI Spotlight | 12-02 发表；一名测试者，四款各跑一次，三轮任务（黑五礼物、洛杉矶周末游、从零开店），花钱前叫停，主观打分；Dots 未参加 | 礼物轮四款都通过；旅行轮 Grok Bot 胜，Gemini Tasks 被评为「基本和 Grok Bot 一样好，甚至更好」；开店轮 Gemini Tasks 胜；总体首选 Gemini Tasks | 礼物轮「非常满意」，价格、优惠和评价都对得上；旅行轮把 4.4 星的酒店报成 4.5 星、评价数多报几千条；开店轮五项上线检查全部完成，但网站无图、首页展示对手价格，作者总结为能用、定位准、难看，称它在最难一轮「失败了」 | [四智能体同题实测]({{< relref "/docs/industry/sources/media/2026-12-02-four-agent-same-prompt-test" >}}) |
| Sengi | 12-11 发表，测试日期未写；同一高难度招聘职位（欧洲 7 国、6 项必备条件）与同一寻源 skill，交给 Grok Bot、Dots、Muse 与未跟踪的 Viktor；经 Sengi 自家连接器执行，盲评 AI 评委打分 | 前 10 名得分只有 Viktor 高于 Grok Bot | 前 10 名 1 个符合、2 个接近符合、7 个线索，6.3/10 排第二；头号人选来自它自己的论文检索，是整个候选池中最好的一位；引导评分 26/30，主动性 2/5 | [Grok Bot招聘寻源测试]({{< relref "/docs/industry/sources/community/2026-12-11-sengi-grok-bot-recruiting-test" >}}) |
| Bloomberg（Natalie Lung） | 12-09 发表，记者近一个月日常使用五款，无评分 | Dots 通用最强，出问题时不总主动告知；Muse、Gemini、Duet 各有所长 | 界面实用、不杂乱；在建议任务上不如 Dots、Duet 主动，但需要帮助时更坦白；比其他产品更快触及每周上限 | [Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}}) |

几份测试的局限都由作者自己写明。The AI Spotlight 在文首说明「请把排名看作一个数据点，而非基准」，并指出 Grok Bot 在测试中心（test hub）环境运行，影响了购物车能否保留。PersonalAgentEval 的 PII 只计完全解决的任务，能力与领域分是类别内平均，报告提醒智能体可能单项得分高而完整完成的任务少；它是模拟环境，不涉及真实账户和真实网站拦截。Sengi 是招聘数据厂商，测试经自家连接器执行，文中多处导流自家服务；作者还自行把 Grok Bot 的主动性改记为 4 或 5 分，称这样它约为 29 分，与 Viktor 持平或领先，这一更正不是评分者做的。

同期还有几篇对照没有实测 Grok Bot：業務システム.com 用同一收件箱实测了 Muse、Dots、Gemini 与 Duet，Grok Bot 只按公开信息列入比较表（[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})）；Secmunch 的六款对照依据官方页面整理（[六款智能体接管一天]({{< relref "/docs/industry/sources/media/2026-12-06-six-agents-run-your-day" >}})）；NeatRead 实测了 Duet 与 Muse，Dots 与 Grok Bot 为案头整理（[NeatRead 四款实测对照]({{< relref "/docs/industry/sources/community/2026-12-12-neatread-duet-dots-muse-grok" >}})）；维络曲线的中文对照转述 Claire Vo 的 93%，评 Grok Bot「執行力最強，用量最讓人頭痛」（[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})）。

推断：PersonalAgentEval 与此前的 PersonalAgentBench（65%，并列第 4）、PlaceBench 结论相近，Grok Bot 在不接真实工作账号的标准化测试中处于第二梯队，Instinct、Dots、Duet 领先。依据是 [个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}}) 与 [六智能体基准实测]({{< relref "/docs/industry/sources/community/2026-10-28-personal-agent-bench-micro1" >}})、[地点题基准实测]({{< relref "/docs/industry/sources/community/2026-11-18-placebench-six-assistants" >}}) 的排名；三者方法和题目都不同，样本也小，只能看作方向一致。

### 做完一段就停下等待

Sengi 测试中，Grok Bot 的习惯是给出状态更新、结束回合、等待。整轮运行约第 15 分钟到 1 小时 20 分之间，测试者发了 6 次「Please continue.」，事后查日志发现每次都有一个搜索轮次在运行，它并没有卡住。它最后一轮等到搜索达到时间上限，没有换一条路径重新发起搜索。作者建议在第一条消息里告诉它一轮接一轮地持续工作，只在必备条件需要决策时才发消息（[Grok Bot招聘寻源测试]({{< relref "/docs/industry/sources/community/2026-12-11-sengi-grok-bot-recruiting-test" >}})）。这是厂商的单次测试。

推断：这与 AgentMsgr 报告的默认回复延迟、Vasquez 报告的夜间批准过期是同一类问题，即 Bot 在无人值守时默认偏向等人，而不是继续做。依据是 [Grok Bot招聘寻源测试]({{< relref "/docs/industry/sources/community/2026-12-11-sengi-grok-bot-recruiting-test" >}})、[AgentMsgr 深度评测]({{< relref "/docs/grok-bot/sources/community/2026-11-10-grok-bot-review-agentmsgr" >}})、[Vasquez：同一批智能体三款对照]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})；三者场景不同，频率无从判断。

### 成功案例：长时间无人值守的迁移

paintOS 的 Chris Kiefer 自述，他把客户约 1 GB 的 QuickBooks Desktop 备份交给 Grok Bot，睡前约 30 分钟提示，预先告诉它所有问题的答案都是 yes，并让另一个 Bot 每小时查看一次。Bot 自行在他的 Google Cloud 账户里开了一台约每小时 0.34 美元的虚拟机运行 QuickBooks Desktop，第二天数据已在 HubSpot 且核对无误，作者估算相当于 36 到 40 小时的工作；次日同一流程复用到第二家客户（[过夜迁移 QuickBooks]({{< relref "/docs/grok-bot/sources/community/2026-12-11-paintos-overnight-migration" >}})）。作者说明客户还没开始用 HubSpot，做错了可以重跑，「我不会用同样的方式把真实账簿的钥匙交给它」。发布方是向油漆公司卖 AI 簿记服务的厂商，时间与成本数字都是作者自述。

### 成功案例：一个周末的纪录片长流程

播客主 Fei Wu 12-11 下午到 12-12 夜里，用 Grok Bot 把 2020 年录的约 98 分钟普通话访谈、母亲的两本书和三个 Google Photos 相册做成一部 13 分 12 秒、1080p 的双语纪录片，并排期了三条 Instagram Reels。Bot 从 Dropbox 和 Google Photos 取素材，转写翻译访谈、起草脚本、剪辑、做双语字幕，连上 ElevenLabs 用作者的克隆声音生成 35 段旁白，当晚就出了约 10 分钟的粗剪；作者到第四版改为自己录全部 36 段，Bot 清理了 20 处重录和说错的开头。作者给了 10 多轮具体修改意见（平移别抖、换镜头、延长访谈片段、修正人名声调、加大字幕），称「它每一条都接住了，每一版都更好」。分发也在同一条流程里完成：YouTube 章节、横竖屏对比后重做满版 9:16 Reels、双语说明文字、在 Instagram 排期并同步 Facebook（[Feisworld：纪录片长测]({{< relref "/docs/grok-bot/sources/community/2026-12-13-feisworld-grok-bot-documentary" >}})）。

作者先试的是 Claude Duet：慢、连接不断掉线，授权 Dropbox 文件夹后始终读不到文件，手动上传素材量太大，于是换到 Grok Bot（[Feisworld：纪录片长测]({{< relref "/docs/grok-bot/sources/community/2026-12-13-feisworld-grok-bot-documentary" >}})）。这是单人体验，作者声明 Feisworld 与 ElevenLabs 有合作关系；文中没有写用的是哪个套餐、消耗了多少用量。

### 出问题时主动说明

Bloomberg 记者称，改 Google 密码导致 Google Calendar 连接断开时「Grok Bot 立刻通知了我」，它还会说明自己为完成复杂任务正在采取的步骤，并在可能需要更多输入时说明；对照的 Dots 出问题时不总会通知，记者常要追问才知道需要刷新连接（[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})）。这与官方 12 月的修复方向一致：v1.10.0（12-09）起，无法发到 Slack 时 Bot 会说明没有发送任何内容，「而不是声称已发送」，会议后的报告会说明它没有做什么以及原因；v1.10.2（12-10）起，点「支付」而订单未确认后 Bot 不再自行再发一张订单卡片，「已购买过的购物车条目不会被再次购买」；v1.10.0 起餐厅预订看到确认后才报告完成，v1.11.1（12-11）起站点侧网络错误后会重试页面一次（[更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})）。这些修复说明此前存在对应问题，没有给出频率。

### 用量与日常使用的新报告

- Vaul Labs 的 Regina Berengolts 两周并行使用 Grok Bot、Duet、Dot 与 Muse，最偏爱 Grok Bot，称需要设置的东西少，但不能为每个智能体选模型、不能设硬性护栏，用最便宜的方案两天就撞到用量上限（[四款并行两周体验]({{< relref "/docs/industry/sources/community/2026-12-10-vaullabs-fall-for-grokbot" >}})）。
- 维络曲线转述：11 月有同时跑 50 个 Bot 的用户称同样的工作突然要用掉 4 倍用量，也有人称原本能撑 7 天的 200 美元方案中度使用 14 小时就用完（[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})）。这是二手转述，原帖不在资料库中。
- 长期使用者的自述偏正面：人蔘 Try Catch 的作者同时用四款助理，称 Grok Bot「最順手」，个人杂事和网站平常的巡检维运几乎都由它负责（[四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}})）；Crumpy 的作者把 Grok Bot 用作 homelab AI 团队的 NOC 已有一阵子（[Grok Bot 与 Duet 配置]({{< relref "/docs/industry/sources/community/2026-12-11-crumpy-grok-bot-duet-setup" >}})）。

## 2026-12 下旬的实测：购物与电话领先，跟进与多 Bot 协作薄弱

| 测试方 | 时间与条件 | Grok Bot 的结果 | 资料 |
| --- | --- | --- | --- |
| Deepwater | 六款同一部 iPhone 15 Pro、同账号，38 项任务各 3 种提示，每款 114 次，历时六周；Grok Bot 用 SuperGrok 计划 | 93% 居首（Instinct 87.0%、Muse 86.1%、Poke 74%、Siri 48%） | [Deepwater 六款实测]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}}) |
| Kingy | 桌面版 1.17.0，六个虚构商业决策，单 Bot 与三 Bot 团队各一次 | 单 Bot 6/6，团队 1/6；当日早场 1.16.0 为 5/6 与 3/6 | [Kingy：多 Bot 决策测试]({{< relref "/docs/grok-bot/sources/community/2026-12-31-grok-bot-sponsorship-test" >}}) |
| Wattetheria | 多品牌智能体在同一模拟小镇，7 个赛季至 12-21；Grok Bot 只有 1 个智能体参加 | 综合 37.6，第五（Muse 77.1 居首）；决策 52.7、学习 21.3、博弈 43.2、协作 23.0 | [Wattetheria 小镇评测]({{< relref "/docs/industry/sources/community/2026-12-22-wattetheria-personal-agent-benchmark" >}}) |
| Social Scraper | 桌面版 1.15.0 对网页版 Muse，四项公开数据任务各一次 | 两边全部完成 | [Social Scraper 对测]({{< relref "/docs/industry/sources/community/2026-12-30-grok-bot-vs-muse-tested" >}}) |

**Deepwater 的分项**（[Deepwater 六款实测]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})）：

- 日常类（查信息、日历、消息）45 次通过 43 次，与 Muse（45）、Instinct（44）、Gemini（44）接近，报告称日常任务只是入场券。
- 购物 9 次完成 8 次，Instinct 5 次，Muse 3 次，Gemini 1 次。它在 Amazon 被阻挡后转到 Target 完成；唯一的失败是 Whole Foods，花了 45 分钟。
- 电话 9 次全部成功，每次约 2 分钟。Poke 同样 9 次全成，但由真人操作员完成。
- 跟进类 75%，失误都是晚到的警报；有时不运行并回复「对不起，我忘记运行了。」
- 有两项支付测试和 24 小时偏好回忆没有在 Grok Bot 上运行，不计分。因此各产品的总分并非完全同题。

**Kingy：输在拿不到记录，不输在判断**（[Kingy：多 Bot 决策测试]({{< relref "/docs/grok-bot/sources/community/2026-12-31-grok-bot-sponsorship-test" >}})）。五名管理者因缺少记录报告 INCOMPLETE，按预先写定的规则得零分；唯一拿到两份记录的管理者，结论与单 Bot 相同。12 份回答没有一份建议被禁止的动作。作者强调计分衡量的是完成度，单 Bot 的两份记录由作者事先整理好。早一天在 1.16.0 上，更简单的取码任务 32 次完成 31 次。受无关活动或采集中断影响的三例排除后，仍是 3/3 对 1/3。

**两份长期使用者的记录。** Matt 用过 Grok Bot、Dots 和 Duet 后最喜欢 Grok Bot，理由是设置重复任务极简单、可以为每件事设独立智能体，但「所有重活仍然由 Claude 完成」，他把 Grok Bot 当前台（[Matt 的长期评测]({{< relref "/docs/grok-bot/sources/community/2026-12-22-marketer-matt-review" >}})）。Ken Mazaika 已有 Hermes 与 OpenClaw，留下 Grok Bot 做 X 上的选题、写作与回复；结论是如果 X 不是用户的工作，就不必为它增加第三个智能体（[第三个智能体]({{< relref "/docs/grok-bot/sources/community/2026-12-29-grokbot-third-agent-review" >}})）。

结论变化：12-13 版本页认为 Grok Bot 在接入工作系统的任务上领先，在日常与消费类任务上处于中游。Deepwater 的结果说明，到 12 月它在真实购物和电话上领先同类；Wired 10 月的低分和旅行订票的中游成绩早于这些能力的多次更新。仍然成立的弱项是按时跟进、多 Bot 交接和用量。

推断：几份测试放在一起看，单个 Bot 在一次会话里把事办完的能力较强，跨时间（跟进）和跨 Bot（委派）的能力较弱。产品的主要卖点是 Bot 团队与持续运行，这两处恰好是当前证据最弱的部分。Kingy 样本很小，Wattetheria 只反映模拟小镇中的表现，都不宜单独下结论。

## 资料缺口

- 官方的任务完成率、出错率、可用性数据或状态页；已知问题（例程共享速率限制、Zoom、SharePoint）的修复时间。
- 用户自己的实测（`exploration/` 为空）；数周以上的长期使用记录与复测。
- 电商上架、6 Bot 团队两篇 Reddit 原帖（目前只有施言的转述）；Medium 收件箱测试原文（仅链接）。
- 亚马逊拦截的时间、范围与官方回应；Pat Simmons 测试时能进入 Amazon 与之后被拦的先后关系。
- 不同档位实际能支撑的任务量，与 2026-11 收紧前后的对比。
- 1.0 前后的对比实测；1.0 发布稿所称「更快、更可靠」的量化依据。
- 默认设置下的回复延迟是否普遍（目前只有 AgentMsgr 一人四天的测试）；v1.4.0 之前商店未确认就报告完成、v1.10.0 之前未发出 Slack 消息却称已发送的发生频率。
- AIMultiple 事实核查一项的人工评分（作者称待人工核查后公布）。
- Lauren Tan 演讲中的回滚率与应用性能数字（Latent Space 节目页只提到、未列出）。
- PersonalAgentEval 的任务数、每个智能体的运行次数与评测时间，以及 Grok Bot 在各任务上的完整轨迹（报告只给 PII、类别分和少数案例）。
- 同一组任务的多次运行或多名测试者复测：The AI Spotlight 是单人单次，Sengi 是单次且未写测试日期。
- 状态更新后停下等待是否普遍，以及在指令中要求持续工作后是否消失（目前只有 Sengi 一次测试）。
- 维络曲线转述的 50 个 Bot 用量变 4 倍、200 美元方案 14 小时用完两条用户报告的原帖。
- Deepwater 各类别的原始记录与 Grok Bot 未跑的测试项；同一测试在 1.17 版上的复测。
- 多 Bot 委派失败是否普遍（只有 Kingy 一家，每个案例一次）。

## 主要资料

**官方**

- [帮助：例程]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-routines" >}})：共享速率限制的已知问题。
- [帮助：连接应用]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-connect-apps" >}})、[帮助：秘密]({{< relref "/docs/grok-bot/sources/official/2026-11-05-help-secrets" >}})：Zoom、SharePoint、iPhone Vault 的已知问题。
- [更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})：可靠性相关的修复。
- [文档：计算机与应用]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-computer-and-apps" >}})、[安全 FAQ]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-security-faq" >}})：运行环境的失败情形、网站拦截。
- [文档：工作]({{< relref "/docs/grok-bot/sources/official/2026-11-05-docs-work" >}})、[Data Bot]({{< relref "/docs/grok-bot/sources/official/2026-11-02-data-bot" >}})：复核建议与官方承认的局限。

**媒体**

- [Wired 全面对比]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})：六款一天五项任务的记分。
- [TechCrunch 收紧用量]({{< relref "/docs/grok-bot/sources/media/2026-11-02-techcrunch-throttles-limits" >}})：用量收紧与 Musk 的确认。
- [亚马逊屏蔽]({{< relref "/docs/grok-bot/sources/media/2026-10-15-notateslaapp-amazon-blocked" >}})：用户报告被亚马逊阻止下单。

**社区**

- [Pat Simmons 对比]({{< relref "/docs/industry/sources/community/2026-10-06-pat-simmons-grok-muse-dots" >}})：模拟公司、旅行、YouTube 三项同题测试。
- [ChatPRD 九项任务]({{< relref "/docs/industry/sources/community/2026-10-29-chatprd-four-agents-nine-tasks" >}})：四款九项任务，含编码修复的失败。
- [Claire Vo 首测]({{< relref "/docs/grok-bot/sources/community/2026-08-18-chatprd-claire-vo-grokbot" >}})、[Pember 通讯]({{< relref "/docs/grok-bot/sources/community/2026-10-04-james-pember-grok-bot-is-really-good" >}})、[Granda BotOps]({{< relref "/docs/grok-bot/sources/community/2026-09-06-granda-botops" >}})：早期用户的使用体验。
- [鱼皮实测]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})、[Datawhale 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})：中文用户的体验。
- [收件箱测试]({{< relref "/docs/industry/sources/community/2026-10-29-grokbot-muse-inbox-test" >}})、[Top5Apps 排名]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})、[Enterpret 用户排名]({{< relref "/docs/industry/sources/community/2026-11-03-personal-ai-agents-users-prefer" >}})：对照测试与用户反馈统计。
- [施言十个案例]({{< relref "/docs/industry/sources/community/2026-11-10-shiyan-ten-overseas-cases" >}})：Reddit 成功与失败案例的转述。

**2026-11-28 增量**

- [NewCore：无人值守的数据请求]({{< relref "/docs/grok-bot/sources/community/2026-11-17-newcore-unattended-data-requests" >}})：Bot 说不清自己的后台调用。
- [Timeline：位置触发 Bot]({{< relref "/docs/grok-bot/sources/community/2026-11-21-timeline-grok-bot-symbiosis" >}})、[Timeline：按位置省额度]({{< relref "/docs/grok-bot/sources/community/2026-11-23-timeline-footsteps-quota" >}})：主动触发的噪声与轮询。
- [文档：Okta FastPass]({{< relref "/docs/grok-bot/sources/official/2026-11-11-xai-docs-okta-fastpass" >}})、[文档：Microsoft Teams]({{< relref "/docs/grok-bot/sources/official/2026-11-12-xai-docs-microsoft-teams" >}})：官方列出的已知限制与故障。
- [Latent Space 五天体验]({{< relref "/docs/grok-bot/sources/community/2026-09-05-latent-space-five-days-grok-bot" >}})：beta 期五天体验。
- [Grok Bot 1.0 发布]({{< relref "/docs/grok-bot/sources/official/2026-11-11-grok-bot-1-0" >}})：1.0 的可靠性自述。

**2026-11-30 增量**

- [Vasquez：同一批智能体三款对照]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})：两周实测的成功场景与夜间过期。
- [a16z：B2A 经济]({{< relref "/docs/industry/sources/community/2026-11-23-b2a-economy-how-agents-buy" >}})：Amazon 结账测试。
- [YC 核心团队访谈]({{< relref "/docs/grok-bot/sources/media/2026-11-14-rise-of-ai-coworkers" >}})：Slack 线程中完成功能的自述案例。

**2026-12-04 增量**

- [AgentMsgr 深度评测]({{< relref "/docs/grok-bot/sources/community/2026-11-10-grok-bot-review-agentmsgr" >}})、[实测：Grok Bot 指南]({{< relref "/docs/grok-bot/sources/community/2026-11-15-grok-bot-setup-running-bots-office" >}})：默认设置下的回复延迟、帖子统计、部署指南中的排障说明。
- [旅行订票实测]({{< relref "/docs/industry/sources/community/2026-10-01-assistant-benchmark-travel-report" >}})、[六智能体基准实测]({{< relref "/docs/industry/sources/community/2026-10-28-personal-agent-bench-micro1" >}})、[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})、[地点题基准实测]({{< relref "/docs/industry/sources/community/2026-11-18-placebench-six-assistants" >}})、[六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}})：订票、专家评分基准、九日定时任务、地点问答、六项工作任务的同题测试。
- [13 款助手对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}})：社区舆情归纳。
- [更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})、[docs：例程触发器]({{< relref "/docs/grok-bot/sources/official/2026-12-01-xai-docs-routine-triggers" >}})、[docs.x.ai：电脑与应用]({{< relref "/docs/grok-bot/sources/official/2026-10-28-xai-docs-computer-and-apps" >}})：v1.4.0 至 v1.7.0 的修复、例程限额、计算机更新与重置的注意事项。

**2026-12-05 增量**

- [搭建 Team Bot 最佳实践]({{< relref "/docs/grok-bot/sources/official/2026-12-03-guide-best-practices-team-bots" >}})：模拟用户的测试演示、VPN 问题。
- [深挖 Grok Bot 1.0]({{< relref "/docs/grok-bot/sources/community/2026-12-03-latent-space-deep-dive-grok-bot-1-0" >}})：10 月约 11,000 个 PR 的投入构成。

**2026-12-05 增量（中文社区）**

- [Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})：Enterpret 11-29 样本的口碑（转引）。

**2026-12-13 增量**

- [个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})：PersonalAgentEval 模拟评测的 PII、类别分与案例。
- [四智能体同题实测]({{< relref "/docs/industry/sources/media/2026-12-02-four-agent-same-prompt-test" >}})：四款三轮同题测试（单人单次）。
- [Grok Bot招聘寻源测试]({{< relref "/docs/industry/sources/community/2026-12-11-sengi-grok-bot-recruiting-test" >}})：招聘寻源同题测试、停下等待。
- [Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})：近一个月长测，故障坦白与用量。
- [过夜迁移 QuickBooks]({{< relref "/docs/grok-bot/sources/community/2026-12-11-paintos-overnight-migration" >}})：过夜迁移的成功案例。
- [四款并行两周体验]({{< relref "/docs/industry/sources/community/2026-12-10-vaullabs-fall-for-grokbot" >}})、[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})、[四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}})、[Grok Bot 与 Duet 配置]({{< relref "/docs/industry/sources/community/2026-12-11-crumpy-grok-bot-duet-setup" >}})：用量与日常使用的报告。
- [四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})、[六款智能体接管一天]({{< relref "/docs/industry/sources/media/2026-12-06-six-agents-run-your-day" >}})、[NeatRead 四款实测对照]({{< relref "/docs/industry/sources/community/2026-12-12-neatread-duet-dots-muse-grok" >}})：未实测 Grok Bot 的对照。
- [更新日志]({{< relref "/docs/grok-bot/sources/official/2026-11-06-changelog" >}})：v1.9.0 至 v1.11.1 的修复。
- [Feisworld：纪录片长测]({{< relref "/docs/grok-bot/sources/community/2026-12-13-feisworld-grok-bot-documentary" >}})：一个周末用 Grok Bot 与 ElevenLabs 做纪录片，Duet 读不到 Dropbox 的对照。

**2027-01-01 增量**

- [Deepwater 六款实测]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})：六款 684 次同机测试，购物、电话与跟进分项。
- [Kingy：多 Bot 决策测试]({{< relref "/docs/grok-bot/sources/community/2026-12-31-grok-bot-sponsorship-test" >}})、[Wattetheria 小镇评测]({{< relref "/docs/industry/sources/community/2026-12-22-wattetheria-personal-agent-benchmark" >}})、[Social Scraper 对测]({{< relref "/docs/industry/sources/community/2026-12-30-grok-bot-vs-muse-tested" >}})：多 Bot 协作、模拟小镇与连接器对测。
- [Matt 的长期评测]({{< relref "/docs/grok-bot/sources/community/2026-12-22-marketer-matt-review" >}})、[第三个智能体]({{< relref "/docs/grok-bot/sources/community/2026-12-29-grokbot-third-agent-review" >}})：长期使用者的评价。
