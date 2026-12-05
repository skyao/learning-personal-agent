---
title: "Claude Duet：实际效果与可靠性"
linkTitle: "实际效果与可靠性"
weight: 120
analyzedAt: 2026-12-05
sourcesUntil: 2026-12-05
description: >
  截至 2026-12-03，Claude Duet 有二十多份实测，含一篇主流媒体的一周实测、三份多产品同题测试和一份设陷打分；评价一致的是读、找遗漏、起草和发现问题强，遇到缺口会直说而不编造，问题集中在网站上的多步操作、把事做完、紧急程度判断和通知类邮件的识别。
---

## 概要

- 资料从 11 月起明显增多：The Verge 的一周实测是第一篇以 Duet 为主题的主流媒体报道；AIMultiple 九日定时任务、PlaceBench 地点题、Grok Bot 对 Duet 六任务三份同题测试给出了数字；note.com 的作者自设陷阱按正解表打分。仍没有官方完成率、错误率或可用性数据。
- 做得好的：读邮件、会议记录、文档并找出遗漏（未兑现的许诺、日程冲突、休假前排不完的稿子）；起草邮件和 Slack 消息，能模仿用户文风；从深层文件里找数字；首日接管已有工作（Slack 里留下的半截任务、拆成小 PR 的数据库迁移）；以测试收尾的编程工作。
- 做得差的：经过网站的多步操作（登录、上传、验证码、结账）；把事做完；判断紧急程度和语气（The Verge 称它「有点神经质」）；区分通知类和需要行动的邮件；日期类检查。
- 一个被多份实测印证的特点：缺信息时直说而不是编造。六任务实测中 Duet 看不到日历就说看不到；note.com 测试中未确认的项保持「需确认」。这与 10 月 Aakash 报告的「上下文稀薄时以用户口吻编造」不同。
- 同题测试的数字都不高：AIMultiple 定时监测抓取率 0.26，四款最低；PlaceBench 79 分，与 Muse、Instinct、Grok Bot 在误差范围内，低于 Dots 的 92；六任务实测 16 比 Grok Bot 25，作者明说主要是连接器差别。note.com 的设陷验证 17 分得 14 分，丢分都与日期有关。
- 评测者的使用结论分化：Susan Sly 称四天节省约 83 小时，note.com 作者把它用于日常事务；Kushal Banda 称用了一周以上的人最后都交得更少；Chase Keating 把它评为 B 级，排在 Dots 之后。

## 实测清单

10 月底的早期体验（资料均在 10-26 至 10-31）：

| 资料 | 时间与条件 | 主要结论 |
| --- | --- | --- |
| [WIRED：六款智能体]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})（媒体一手） | 发布约一天后，同日测六款 | 午餐订购 3/5、日程冲突 4/5、旅行规划 3/5、开放式检查 2/5、新闻选题 4/5；「大多数测试中得分处于中游」；最佳界面 |
| [Claire Vo 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-26-chatprd-claire-vo-duet-review" >}}) | TestFlight 早期版本 | 界面出众；分诊「还行，而非出色」；买球票没下文；线程常要 10 分钟以上 |
| [ChatPRD：九项任务]({{< relref "/docs/industry/sources/community/2026-10-29-chatprd-four-agents-nine-tasks" >}}) | 四个智能体同题九项 | 修 Sentry bug 与 Dots 并列最好、发布视频最好；剪视频失败、买鞋选错；Grok 93%、Duet 79% |
| [aiagentslibrary：Duet 与 Muse]({{< relref "/docs/industry/sources/community/2026-10-22-aiagentslibrary-duet-vs-muse" >}}) | 10-27 至 10-28，Max 5x | 业务简报、会议准备 10/10，收件箱分诊 9.3/10 |
| [Alarcon：第一天]({{< relref "/docs/claude-duet/sources/community/2026-10-29-chris-alarcon-first-day" >}})、[fig.blue]({{< relref "/docs/claude-duet/sources/community/2026-10-29-figblue-duet-is-the-future" >}})、[Aakash 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-31-aakash-claude-duet-review" >}}) | 第一天至约一周 | 保险跟进没推进；「有用多于繁琐」；会议准备好，Claude 之外基本做不了事，以作者口吻编造 |

11 月以后的实测：

| 资料 | 时间与条件 | 主要结论 |
| --- | --- | --- |
| [The Verge 一周实测]({{< relref "/docs/claude-duet/sources/media/2026-11-13-theverge-claude-duet-hands-on" >}})（媒体一手） | 约一周，工作邮箱、日历、Google Docs、Slack | 「不错的帮手，只是有时一惊一乍」；能把会议纪要邮件与 Slack 私信联系起来，从共享文档推断出上司是谁；误判紧急程度；建议当兜底而非替代 |
| [Zapier 上手实测]({{< relref "/docs/claude-duet/sources/community/2026-11-04-zapier-what-is-claude-duet" >}}) | TestFlight 提前访问，数日 | 设置快、主动提醒准确、会建议可接管的工作；很快用光限额、Gmail 只能接一个账号、会误判紧急度 |
| [automateherlife：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-11-claude-duet-first-day" >}}) | 11-10 第一天 | 3 胜 2 负：查明 llms.txt 缺文章是 Vercel 缓存问题并修复、上线后自查；给 YouTube 标题打分只改 3 个；失误是删除了一行而不是关闭、3 行只写 Done 没标日期 |
| [No Code MBA：初次设置]({{< relref "/docs/claude-duet/sources/community/2026-11-11-nocode-mba-duet-review" >}}) | 初次设置，未连接账号 | 第一印象「做得很扎实」；只看了设置和任务审阅，作者声明不是长期可靠性测试 |
| [Taylor 拆解]({{< relref "/docs/claude-duet/sources/community/2026-11-13-claude-duet-teardown-blind-developer" >}}) | 一天，盲人开发者，Max | 夜间清理邮箱、晨报好用；网页端无障碍问题、与 Claude 分成两个应用、指令要逐频道设置 |
| [Natalie Walls：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-13-natalie-walls-first-day" >}}) | 首日 | 接上原 OpenClaw 智能体在 Slack 留下的工作；数据库迁移拆成小 PR、等检查通过才报完成；曾自信地说旧数据库正常，被指出后直说并更正；看不到线上页面，购物止步结账 |
| [Zoya Vasquez：同题三智能体]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}}) | 两周，同三项工作，与 Grok Bot、Dots 对照 | Duet 与 Grok Bot 留下，Duet 负责早上收件箱；有些任务十多分钟才有结果 |
| [九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}}) | 九个工作日，定时监测与事实核查 | 抓到 12 条新内容（22 项），抓取率 0.26，四款最低；六天无人回复后暂停，11-11 两项任务没跑；拒绝接受邮件发来的指令 |
| [地点题基准实测]({{< relref "/docs/industry/sources/community/2026-11-18-placebench-six-assistants" >}}) | 150 道地点题，11-15 至 11-21 | 79 分（95% 区间 71–86），完全正确 71%，答错 6 题，中位用时 43 秒；Dots 92、Muse 83、Instinct 76、Grok Bot 73 |
| [4Spot：Duet 评测]({{< relref "/docs/claude-duet/sources/community/2026-11-18-claude-duet-review-4spot" >}}) | 4 分 22 秒录屏，演示账号 | 日历冲突、发邮件、收件箱汇总、对话中纠正、转交电脑、设提醒六项完成，Dropbox 找文件未完成 |
| [找找AI：一周邮箱]({{< relref "/docs/claude-duet/sources/community/2026-11-20-zhaozhaoai-duet-email-week" >}}) | 约 72 小时邮箱值守，Pro | 三次提醒 1 次真有用、1 次需重写、1 次误判；读懂字面内容，没读懂「意图结构」 |
| [Mike Murphy：设置指南]({{< relref "/docs/claude-duet/sources/community/2026-11-25-claude-duet-setup-guide" >}}) | 设置与首周 | 主动发现未动笔的通讯并起草；定时任务能改时间、识别时区；未评估稳定性 |
| [Susan Sly：三款对比]({{< relref "/docs/claude-duet/sources/community/2026-11-27-claude-duet-review-muse-grok" >}}) | 四天七项工作 | AEO 审计发现其他智能体漏掉的问题；作者与 Duet 共同估算手工约 90 小时、Duet 约 7 小时，不含作者的指导审阅时间 |
| [六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}}) | 周六一次，六项工作任务 | Grok Bot 25 比 Duet 16；Duet 只接了 Slack 和个人 Gmail，会议准备、日程两轮做不了；Duet 能尝试的四轮均分 3.0 对 4.0；对每个盲点坦言相告，不编造 |
| [Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}}) | 约一周，开发者，Pro | 以测试收尾的工作做得好（LiteLLM 无障碍修复的单元测试）；不能发 PR 评论、被拒绝访问的仓库无法重试；转述他人：发票重做 5 秒提出 30 秒检查，求职申请 10 小时只发出一份 |
| [note.com：语音实务 14/17]({{< relref "/docs/claude-duet/sources/community/2026-12-01-duet-voice-office-test-14-17" >}}) | 12-01 实务加当晚设陷重现，Max | 17 分得 14 分（耐震化调查 12 得 10，邮件盘点 5 得 4），丢分都与日期有关；层数、面积、年份全部正确，未确认项保持「需确认」，一封邮件都没有发送 |
| [长途开车实测]({{< relref "/docs/claude-duet/sources/community/2026-12-01-streamlined-duet-long-drive" >}}) | 车载，CarPlay | 节目名说得不准仍找到正确一期，到达时有可编辑的速查表；「有点过于积极」 |

## 读、找遗漏与起草较强

- 跨来源联系：The Verge 的作者看到 Duet 把双周会议纪要邮件里的内容与 Slack 私信联系起来（[The Verge 一周实测]({{< relref "/docs/claude-duet/sources/media/2026-11-13-theverge-claude-duet-hands-on" >}})）；Kushal Banda 转述的例子里，Duet 读会议记录并核对已发送邮件，发现许诺的链接没发，或把会员来信与刚发布的改动关联起来（[Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}})，转述 X 上的帖子）。
- 发现问题：Susan Sly 的 AEO 审计发现演讲费在不同页面不一致（[Susan Sly：三款对比]({{< relref "/docs/claude-duet/sources/community/2026-11-27-claude-duet-review-muse-grok" >}})）；automateherlife 中 Duet 查出 llms.txt 缺文章的原因不是代码而是 Vercel 缓存（[automateherlife：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-11-claude-duet-first-day" >}})）；WIRED 测试中只有 Dots 和 Duet 主动发现了日程冲突（[WIRED：六款智能体]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})）。
- 起草：起草的 Slack 消息模仿了 The Verge 作者全小写的习惯和内部缩写（[The Verge 一周实测]({{< relref "/docs/claude-duet/sources/media/2026-11-13-theverge-claude-duet-hands-on" >}})）；Kushal Banda 的邮件草稿从他已发送的 9 封邮件学文风（[Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}})）。
- 从文件找数字：note.com 测试中，4 个网点的层数、面积、建筑年份全部正确，面积无法辨认的从另一份申报文件找到（[note.com：语音实务 14/17]({{< relref "/docs/claude-duet/sources/community/2026-12-01-duet-voice-office-test-14-17" >}})）。
- 编程：Natalie Walls 的数据库迁移拆成一系列小 PR，等 GitHub 检查通过后才报完成（[Natalie Walls：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-13-natalie-walls-first-day" >}})）；Kushal Banda 称 Duet 唯一能稳定做完的是「以它能运行的检查收尾的工作」（[Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}})）。

## 缺口直说，不再编造

10 月 Aakash 报告上下文稀薄时 Duet 会以他的口吻编造（[Aakash 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-31-aakash-claude-duet-review" >}})）。11 月的几份实测观察到的是相反的行为：

- 六任务实测中，Duet 看不到工作日历时回答「我还看不到你的日历，所以无法判断下一次工作会议是哪一场」，并显示连接按钮；作者称它「对每一个盲点都坦言相告」（[六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}})）。
- note.com 测试中，未做抗震诊断的项保持「需确认」并问「可以填『无』吗」，关联公司的网点放进「请让我确认」，没有默默排除（[note.com：语音实务 14/17]({{< relref "/docs/claude-duet/sources/community/2026-12-01-duet-voice-office-test-14-17" >}})）。
- automateherlife 测试中，planner 文件在作者电脑上，Duet 记下待在笔记本上处理而不是猜（[automateherlife：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-11-claude-duet-first-day" >}})）；4Spot 录屏中 Duet 回答「看不到 4Spot 提案模板」（[4Spot：Duet 评测]({{< relref "/docs/claude-duet/sources/community/2026-11-18-claude-duet-review-4spot" >}})）。
- Natalie Walls 的例外：Duet 曾自信地说旧数据库「看起来是好的」，实际不是；被指出后直说并更正（[Natalie Walls：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-13-natalie-walls-first-day" >}})）。

推断：两种行为可能取决于任务类型：替用户写东西时（Aakash 的草稿）容易补全不存在的内容，查找、核对类任务里更倾向于标出缺口。资料不足以判断 Opus 5.5 或产品在 10 月底到 11 月之间有没有更新。

## 网站操作、把事做完与判断较弱

- 网站上的多步操作：Kushal Banda 把「经过网站的工作（登录、上传、验证码、表单）」列为主要失败面；转述的例子是 10 小时的求职申请只发出一份（[Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}})）。Natalie Walls 的购物止步于购物车（[Natalie Walls：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-13-natalie-walls-first-day" >}})）；ChatPRD 的买鞋任务反复遇到封锁（[ChatPRD：九项任务]({{< relref "/docs/industry/sources/community/2026-10-29-chatprd-four-agents-nine-tasks" >}})）。浏览器看不到、不能接管，卡住时用户无法介入（[Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}})，转述官方）。
- 把事做完：Kushal Banda 的总结是「非常善于发现问题，不擅长把事情做完」（[Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}})）；Ahad Amdani 十项任务「没能从头做到尾，但提醒真的很擅长」（同上，转述）。
- 紧急程度与语气：The Verge 中 Duet 9 点前催稿，没读出那不是硬截止，也没注意编辑那边才 7 点；反复主动提出替作者写稿，包括写这篇评测（[The Verge 一周实测]({{< relref "/docs/claude-duet/sources/media/2026-11-13-theverge-claude-duet-hands-on" >}})）。Zapier 称它会提醒低优先级事项、错过细微的紧急事项（[Zapier 上手实测]({{< relref "/docs/claude-duet/sources/community/2026-11-04-zapier-what-is-claude-duet" >}})）。官方称仍在「测试它关于何时给你发消息的判断力」（[The Verge 一周实测]({{< relref "/docs/claude-duet/sources/media/2026-11-13-theverge-claude-duet-hands-on" >}})、[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})）。
- 通知类与行动类邮件：找找AI 的三次提醒里，信用卡可疑交易的自动通知被标为需回复，客服给了两个选项的邮件草稿只复述了问题（[找找AI：一周邮箱]({{< relref "/docs/claude-duet/sources/community/2026-11-20-zhaozhaoai-duet-email-week" >}})）。同文转引他人称，Duet 把不认识的人的邮件标为需要关注、把 PR 推销邮件当紧急事项（来源未标明）。
- 日期：note.com 的三处丢分都与日期有关：没有列出各自治体的截止日期，没有指出「12 月 11 日（周四）」星期错位，没有指出「12 月中旬之前」的模糊期限（[note.com：语音实务 14/17]({{< relref "/docs/claude-duet/sources/community/2026-12-01-duet-voice-office-test-14-17" >}})）。
- 速度：Zoya Vasquez 称有些任务十多分钟才有结果（[Zoya Vasquez：同题三智能体]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})）；AIMultiple 的监测耗时中位数 11 分钟（Dots 4 分钟）（[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})）。六任务实测中对话响应约 30 秒至 1.5 分钟（[六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}})）。

## 怎么读这些评测

多数实测是单人、单次、自选任务，作者自己声明了局限：

- 接线差别决定分数：六任务实测的作者称「25 比 16 主要是一个连接器分数」，Duet 没接工作邮箱和日历，而且测试由 Grok Bot 协助运行，「可能让天平倾斜」（[六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}})）；ChatPRD 的作者也提醒「表面上智能的差异实际上可能是访问权限的差异」（[ChatPRD：九项任务]({{< relref "/docs/industry/sources/community/2026-10-29-chatprd-four-agents-nine-tasks" >}})）。
- 评分者与被测者同源：PlaceBench 的评分模型是 Claude Opus 5.5，与 Duet 同源，作者用 GPT-6.1-Sol 抽查 60 题，48 题一致（[地点题基准实测]({{< relref "/docs/industry/sources/community/2026-11-18-placebench-six-assistants" >}})）。
- 自动标注：AIMultiple 的抓取数字来自自动标注，人工核查可能使数字上升（[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})）。
- 作者估算：Susan Sly 的 83 小时是她与 Duet 共同估算，不含她自己的指导和审阅时间（[Susan Sly：三款对比]({{< relref "/docs/claude-duet/sources/community/2026-11-27-claude-duet-review-muse-grok" >}})）。
- 利益相关与 AI 起草：Zapier、4Spot 在文中推广自家产品；automateherlife 署名「Written by AI」，Natalie Walls 的文章由 Claude 起草（[Zapier 上手实测]({{< relref "/docs/claude-duet/sources/community/2026-11-04-zapier-what-is-claude-duet" >}})、[4Spot：Duet 评测]({{< relref "/docs/claude-duet/sources/community/2026-11-18-claude-duet-review-4spot" >}})、[automateherlife：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-11-claude-duet-first-day" >}})、[Natalie Walls：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-13-natalie-walls-first-day" >}})）。
- 转述：Kushal Banda 引用的用户案例都是 X、Feedback Bench 上的自报，「没有一项是受控测试」（[Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}})）。

推断：控制了接线后，Duet 的表现主要取决于两点：任务能否在 Claude 连接器内完成，以及完成与否能否被机器检查。两点都满足时（邮件、日历、GitHub 内的读、找、起草、跑测试），各家实测评价一致地高；需要网站操作、需要判断语气和紧急程度时，评价一致地低。这与[连接器]({{< relref "/docs/claude-duet/analysis/connectors" >}})、[持续执行]({{< relref "/docs/claude-duet/analysis/continuous-execution" >}})两页的结论一致。

## 第三方评分与选型

- Chase Keating 的评分卡：Duet 总评 B（无需操心 B+、记忆与技能 A−、你的数据 B+、设置 A、价格与准入 D）；他承认 Duet 的各项评分更好，用了 Dots 几周后仍把 Dots（A）排在 Duet 之前，B 级的还有 Tasks in Gemini 和 Grok Bot（[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})）。评分卡只存了等级，没有各格理由。
- 六任务实测的选型：工作邮箱、日历、会议准备选 Grok Bot；以 Slack 为中心、要「你没要的提醒」选 Duet（[六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}})）。
- Susan Sly：Duet 负责搭建，Muse 帮日常任务如购物，Grok 负责监测（[Susan Sly：三款对比]({{< relref "/docs/claude-duet/sources/community/2026-11-27-claude-duet-review-muse-grok" >}})）。
- 找找AI：适合有明确选项的邮件、周期性摘要、起草不发送；不适合客服沟通、通知类处理、高邮件量收件箱和需要实时响应的场景（[找找AI：一周邮箱]({{< relref "/docs/claude-duet/sources/community/2026-11-20-zhaozhaoai-duet-email-week" >}})）。
- Enterpret 用户声量（据 Alpha Flow 一文转引，2026-08-31 至 11-29 的 Reddit、X、YouTube 与应用商店公开讨论）：Duet 声量 3.24%，综合第 6；有用户喜欢每个任务一个独立对话、主动翻出被遗漏的待办，投诉主要集中在账户接入和交付结果（[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})）。这与上文「读、找遗漏强，把事做完弱」的实测结论方向一致。
- 发布当天的专家评价（据 UseWhichTool 汇总）：Every 的 Dan Shipper 称它是「第一个我会称为专业工具的个人智能体」，但「还不是幕僚长」，起草的邮件比 dots 的差，其团队在发布前测试了两周；Peter Yang 称研究预览缺少一些功能，如操控它的浏览器（[UseWhichTool 13 款助手对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}})）。

## 资料缺口

- 官方的任务完成率、错误率、可用性数据或状态页。
- 数周以上的长期使用记录（note.com 作者计划一周巡查记录，尚无结果）。
- 控制了连接器和上下文的同题横评。
- Opus 5.5 与 Duet 在 10 月底至 11 月之间是否更新（编造行为的变化）。
- Claire Vo 四智能体节目的评分与结论（目前只有任务清单）。

## 主要资料

- 官方：[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})、[学院教程：主动处理日常任务]({{< relref "/docs/claude-duet/sources/official/2026-11-30-use-claude-duet-proactively-handle-tasks" >}})（自承局限）
- 媒体：[The Verge 一周实测]({{< relref "/docs/claude-duet/sources/media/2026-11-13-theverge-claude-duet-hands-on" >}})（一周实测）、[WIRED：六款智能体]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})（同日横评）
- 社区：[note.com：语音实务 14/17]({{< relref "/docs/claude-duet/sources/community/2026-12-01-duet-voice-office-test-14-17" >}})（设陷打分）、[六任务实测：25 比 16]({{< relref "/docs/industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks" >}})（六任务对照）、[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})（九日定时任务）、[地点题基准实测]({{< relref "/docs/industry/sources/community/2026-11-18-placebench-six-assistants" >}})（地点题）、[Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}})、[找找AI：一周邮箱]({{< relref "/docs/claude-duet/sources/community/2026-11-20-zhaozhaoai-duet-email-week" >}})、[Susan Sly：三款对比]({{< relref "/docs/claude-duet/sources/community/2026-11-27-claude-duet-review-muse-grok" >}})、[Natalie Walls：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-13-natalie-walls-first-day" >}})、[automateherlife：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-11-claude-duet-first-day" >}})、[Zapier 上手实测]({{< relref "/docs/claude-duet/sources/community/2026-11-04-zapier-what-is-claude-duet" >}})、[4Spot：Duet 评测]({{< relref "/docs/claude-duet/sources/community/2026-11-18-claude-duet-review-4spot" >}})、[Taylor 拆解]({{< relref "/docs/claude-duet/sources/community/2026-11-13-claude-duet-teardown-blind-developer" >}})、[No Code MBA：初次设置]({{< relref "/docs/claude-duet/sources/community/2026-11-11-nocode-mba-duet-review" >}})、[Mike Murphy：设置指南]({{< relref "/docs/claude-duet/sources/community/2026-11-25-claude-duet-setup-guide" >}})、[长途开车实测]({{< relref "/docs/claude-duet/sources/community/2026-12-01-streamlined-duet-long-drive" >}})、[Zoya Vasquez：同题三智能体]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})、[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})（评分卡）、[ChatPRD：九项任务]({{< relref "/docs/industry/sources/community/2026-10-29-chatprd-four-agents-nine-tasks" >}})、[aiagentslibrary：Duet 与 Muse]({{< relref "/docs/industry/sources/community/2026-10-22-aiagentslibrary-duet-vs-muse" >}})、[Claire Vo 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-26-chatprd-claire-vo-duet-review" >}})、[Alarcon：第一天]({{< relref "/docs/claude-duet/sources/community/2026-10-29-chris-alarcon-first-day" >}})、[fig.blue]({{< relref "/docs/claude-duet/sources/community/2026-10-29-figblue-duet-is-the-future" >}})、[Aakash 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-31-aakash-claude-duet-review" >}})、[Claire Vo：四个智能体]({{< relref "/docs/industry/sources/community/2026-10-28-claire-vo-four-agents" >}})（无结果）
- 2026-12-05 补充：[UseWhichTool 13 款助手对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}})（发布当天的专家评价）。
- 2026-12-05 补充：[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})（Enterpret 声量与投诉方向，转引）。
