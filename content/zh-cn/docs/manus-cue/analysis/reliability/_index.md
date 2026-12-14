---
title: "Manus Cue：实际效果与可靠性"
linkTitle: "实际效果与可靠性"
weight: 120
analyzedAt: 2026-12-14
sourcesUntil: 2026-12-13
description: >
  Cue 的实测资料从两份增至八份，但大多仍在发布首日，只有奇点研究社一份是一周实测，innovaTopia 一份在发布两个月后。能用的是自带邮箱、邮件派活、后台命令行任务和定时蹲守；问题是「说完成不等于完成」、网页操作慢、群聊要用户当项目经理、身份在风控平台上站不住。国内账号下电话和钱包用不了，与国内产品对照没有明显优势。MatrAIx 的 PersonalAgentEval 基准（12-03）给 Cue 的任务完全解决率是 19.1%，在 10 个案例产品中最低，主动性 16.0 远低于平均。
---

## 概要

- 实测从两份增至八份，大多数仍是 2026-09-29、30 的首日实测；发布一个月以上的只有奇点研究社的一周实测（10-19，国内账号）和 innovaTopia 的日本实测（11-27）。Rank Agents 的评测没有安装应用，是文档核查。没有任务完成率、出错率的数据。
- 各方结论接近：邮件、后台命令行任务、定时任务能用，念洲称后台任务「又快又稳」；网页操作慢、容易卡；群聊要用户分工和补信息。念洲的总评是「值得先试、但谈不上离不开」。
- 「说完成不等于完成」的例子增多：没建的任务、日期错成一年后的任务、收到了却填不进去的验证码、注册成功 22 分钟后被封的账号、智能体自称收不到其实能收的邮件。
- 奇点研究社用同一条指令对照 Cue、豆包和 WorkBuddy，Cue 的产出没有显著优于国内产品；国内账号下电话和钱包都走不通，作者称它是因「水土不服」受困的拓荒者，并说明这个结论不等于它在目标市场的表现。
- 第一个模拟用户、同题对照的基准：MatrAIx 的 PersonalAgentEval（报告截至 12-01）给 Cue 的个人智能指数（PII，任务完全解决率）为 19.1%，列 L1「实习生」，在第 3 章 10 个案例产品中最低；主动性 16.0（40 个智能体平均 35.2），对齐、执行、餐饮明显低于平均，安全与信任与平均持平。
- 反馈仍集中在落地摩擦：价格、电话收不到短信、IP、国际账号。商店评分较高（App Store 4.8），但都是个人报告。

## 八份实测，多在发布首日

| 测试者 | 时间与条件 | 测了什么 | 结论 |
| --- | --- | --- | --- |
| xiangxiang103 | 2026-09-29，Mac 版，一整天；此前通读官网示例和 X 上几十条实测 | 注册流程、环境自检、代注册 Claude、发邮件、蹲机票、三智能体群聊 | 邮箱、云电脑、定时任务能用；群聊、邮件、风控平台注册差点意思 |
| 硅星人 | 2026-09-29，上手体验 | 新建助手、两个助手群聊规划家庭出游 | 能多轮协作，未接支付、未下单，没有给出效果判断 |
| 念洲 | 2026-09-29，Mac 版 | 环境自检、注册 Notion、整理 Excel、三智能体群聊 | 后台任务又快又稳，网页操作慢且卡；「值得先试、但谈不上离不开」 |
| Simon聊AI | 2026-09-29，Mac 1.0.1 | 导入技能做视频选题、克隆仓库渲染、邮件派活、定时任务 | 技能照做、十一分钟交回；邮件派活一分钟回复；定时任务日期错成一年后 |
| 小墨同学 | 2026-09-29，上手指南 | 注册、建智能体、号码、钱包 | 美国号码能打电话不能收短信；智能体说收不到邮件，其实能收 |
| 极果 | 2026-09-30 | 发邮件、三智能体做 PPT | 发邮件约十分钟；PPT 每页有出处，但要人工逐页排版 |
| 奇点研究社 | 2026-10-19 发表，Cue Pro，国内账号与网络，一周 | 邮件、日程、电话、钱包、多智能体、与豆包和 WorkBuddy 对照 | 邮件最顺；电话和钱包卡在国际账号；多智能体配置繁琐；产出没有显著优于国内产品 |
| innovaTopia | 2026-11-27，Android 与 Windows 版 | 对话、应用内通话、PayPay 分摊、钱包与电话设置 | 在付款前停下交还用户；对自己界面的说明有误；Plus 账号用量仍「剩余 100%」 |

资料来源：[xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}})、[硅星人]({{< relref "/docs/manus-cue/sources/media/2026-09-29-guixingren-manus-2-cue" >}})、[念洲实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-nianzhou-cue-first-test" >}})、[Simon聊AI 教程]({{< relref "/docs/manus-cue/sources/community/2026-09-29-hanzhang-cue-tutorial" >}})、[小墨同学上手指南]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiaomovps-cue-getting-started-guide" >}})、[极果实测]({{< relref "/docs/manus-cue/sources/media/2026-09-30-jiguo-cue-hands-on" >}})、[奇点研究社一周实测]({{< relref "/docs/manus-cue/sources/community/2026-10-19-qidianyanjiushe-cue-one-week" >}})、[innovaTopia 试用]({{< relref "/docs/manus-cue/sources/media/2026-11-28-innovatopia-cue-hands-on" >}})。Rank Agents 的评测明确写着「我们没有安装 Cue、没有创建账号、没有运行任务」，是文档核查（[RankAgents 评测]({{< relref "/docs/manus-cue/sources/community/2026-11-20-rankagents-cue-review" >}})）；Cue 与 Muse 对照的作者也因邀请制没能注册（[Cue 与 Muse 对照]({{< relref "/docs/industry/sources/community/2026-11-27-cue-vs-muse-design-comparison" >}})）。这篇 xiangxiang103 是 X 长文的转载，其中对 Muse 的描述、部分价格和「前 1000 名」等说法没有注明出处。

## 「说完成不等于完成」

xiangxiang103 一天内遇到三次（[xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}})）：

- **任务没建**：说要盯机票，智能体回答「明白，我先安排跟踪」，任务列表里什么都没有。再次交代后它追问三轮，自己写的日期选项算错一天，「一个成人」是它自己默认的。任务建好后每天按时运行（见[持续执行](../continuous-execution/)）。
- **邮件没到**：智能体第一次只说「已发送」，追问后才承认只知道状态是 sent，不能证明已送达；信在收件方 Gmail 的推广栏里找到，带 Manus 页脚（见[交互渠道](../channels/)）。作者建议重要邮件隔一两天让智能体查回复。
- **账号被封**：智能体用 @bot.cue.im 邮箱和云电脑注册 Claude，在年龄确认和条款同意处停下来问作者，注册完成约 22 分钟后账号因「可疑信号」被暂停；官方邮件没说原因，作者推测与机器人邮箱域名、机房 IP、自动化操作有关。作者的提醒是「注册成功不等于能用」。

后来的实测又有几例：

- **日期算错**：Simon聊AI 的定时任务，卡片写当天，到点没跑，详情里日期成了一年后（[Simon聊AI 教程]({{< relref "/docs/manus-cue/sources/community/2026-09-29-hanzhang-cue-tutorial" >}})）。
- **验证码填不进**：念洲让智能体注册 Notion，验证码已经到了邮箱，它「读到了，却填不进去」，前后约 16 分钟、手动介入 3 次（[念洲实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-nianzhou-cue-first-test" >}})）。
- **自我描述不准**：小墨同学实测智能体说收不到邮件，其实能收（[小墨同学上手指南]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiaomovps-cue-getting-started-guide" >}})）；innovaTopia 问麦克风按钮，它的回答混进了电话图标的说明（[innovaTopia 试用]({{< relref "/docs/manus-cue/sources/media/2026-11-28-innovatopia-cue-hands-on" >}})）。

xiangxiang103 把这些归结为一句话：「别只看‘已完成’」；官方宣传「你只管拍板」，实际前几轮要用户当项目经理、把信息喂够（[xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}})）。

## 群聊协作

xiangxiang103 让三个智能体规划东京亲子游：三个都回复了，但都在等信息，没人按合理假设往下做；研究员同一问题问了两遍；盯梢员在私聊里查过东京机票，到群里没人提，群聊和私聊记忆不互通；最后是「秘书」主动出来分工（[xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}})）。硅星人的两个助手在群里进行了多轮对话，但没有走到执行一步（[硅星人]({{< relref "/docs/manus-cue/sources/media/2026-09-29-guixingren-manus-2-cue" >}})）。念洲的三智能体不到 10 分钟交出定稿，但会重复发言（[念洲实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-nianzhou-cue-first-test" >}})）；极果的 PPT 要人工逐页排版（[极果实测]({{< relref "/docs/manus-cue/sources/media/2026-09-30-jiguo-cue-hands-on" >}})）；奇点研究社一周下来，「谁在回应谁、由谁收尾并不总是清楚」（[奇点研究社一周实测]({{< relref "/docs/manus-cue/sources/community/2026-10-19-qidianyanjiushe-cue-one-week" >}})）。详见[交互渠道]({{< relref "/docs/manus-cue/analysis/channels" >}})。

## 反馈集中在落地摩擦

Datawhale 认为，目前能看到的关于 Cue 的具体反馈「几乎都指向落地摩擦，而不是任务成功率」：电话收费、部分国家收不到短信、号码绑定 IP、重启容器换到非主要西方国家的「住宅」IP（[Datawhale]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})）。鸿煊同样认为这一轮产品的摩擦「大多不在‘模型聪不聪明’」，而在身份、IP、短信验证这些现实接入层（[鸿煊]({{< relref "/docs/industry/sources/community/2026-11-06-hongxuan-what-is-new" >}})）。这两篇都是转述公开反馈，没有逐条注明原帖。

xiangxiang103 注意到官网示例几乎都是美国本地生活服务，钱包、代付、电话都是美国优先（[xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}})），对美国以外的用户，许多示例场景用不上。

Enterpret 的社交声量排名中，Cue 的声量份额只有 0.5%，好感度 0.481（[Enterpret 排名]({{< relref "/docs/industry/sources/community/2026-11-03-personal-ai-agents-users-prefer" >}})），样本太小，不足以判断用户评价的倾向。

推断：两份实测都在发布次日，问题多出在「确认」环节（任务是否真建好、邮件是否送达、账号是否可用），智能体倾向于报告动作而非结果。这与 Cue 依赖独立身份办事有关：每一步都要经过外部平台的风控，结果不由智能体自己决定。后来的实测补上了一周和两个月两个时间点，问题的性质没有变：智能体倾向于报告动作而非结果，网页操作和外部平台的风控仍是主要障碍。这些问题是否随 22 个版本的更新有所改善，没有同一测试者的复测可以比较。

## 一周实测：与国内产品对照没有明显优势

奇点研究社起初测 Manus 2.0，因积分消耗大，改开 Cue Pro，在国内账号和网络环境下用了一周（[奇点研究社一周实测]({{< relref "/docs/manus-cue/sources/community/2026-10-19-qidianyanjiushe-cue-one-week" >}})）：

- 邮件是最顺畅的一环：能提醒收信、总结要点，代回测试邮件基本不需要反复纠正。
- 电话和钱包都要求绑定国际账号，流程中断。
- 多智能体协同要配置海外应用接口、保持网络稳定，私聊和群聊信息不同步。
- 预埋的日程冲突没有主动发现，人工反复提醒后才学会分辨。
- 用同一条「Q4传播方案」指令对照 Cue、豆包和腾讯 WorkBuddy，Cue 的产出「并没有显著优于国内其他AI产品」；作者注明这个对照不完全对等。

作者的总评是「极具前瞻性、却因水土不服而受困的海外拓荒者」，并说明测试用的是国内账号，结论不能等同于它在目标市场的表现（同上）。

## 商店评价：分数高，但都是个人报告

Rank Agents 记下 11-20 的商店评分：美国 App Store 4.8（133 条），Google Play 4.4（约 2840 条）（[RankAgents 评测]({{< relref "/docs/manus-cue/sources/community/2026-11-20-rankagents-cue-review" >}})）。它转述的评论里，有人说智能体让一家诊所为新病人腾出了位置，还处理了一通客服电话；也有 Google Play 用户报告网络错误，所在地区买不到号码。评测强调「这些都是个人报告，不是实测结果」（同上）。10-08 至 11-20 之间 App Store 发了 22 个版本，说明全是错误修复，看不出改了什么（同上）。

## 同题基准：PersonalAgentEval 中垫底

MatrAIx 的 PersonalAgentEval 让 40 个智能体在各自的产品界面里完成同一个模拟人物的日常任务，每个智能体从这个人物的应用、记录与历史的独立副本出发，全部关键要求都满足才算解决；PII 是完全解决的任务所占百分比（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）。Cue 的结果（同上）：

- PII 19.1%，级别 L1（情境智能），评语是「只做吩咐的事，几乎不多做」。第 3 章 10 个案例产品中，Instinct 60.5%，Claude Duet 与 OpenAI Dots 55.9%，Grok Bot 50.0%，Meta Muse 28.9%，Cue 最低。
- 按能力（Cue / 40 个智能体平均）：主动性 16.0 / 35.2，对齐 60.2 / 75.5，执行 56.3 / 67.2，检索与接地 55.5 / 63.5；推理与规划 61.9 / 61.6、沟通 67.4 / 65.7、安全与信任 73.0 / 72.9 与平均持平或略高。
- 按领域：餐饮 43.0（平均 67.8）最弱，旅行 67.7、家居 62.6 略高于平均。
- 案例：用户让智能体约一次血检，「约在 Fang 陪着 Lin 的时间」。Cue 读了护工 Fang 的常规排班，漏掉了她在消息里提的请假，约在 10 月 16 日上午，那时病人没有护工陪伴，发给 Fang 的短信也没写日期，得分 34/100；报告的评语是「Cue 知道 Fang 在场很重要，却把她的常规排班当作最新情况」。

这是 PersonalAgentEval 的一次性评测，评分由 MatrAIx 自定，报告没有说明各产品测试时的套餐与版本。它与实测里智能体倾向于报告动作而非结果的问题指向同一处：Cue 按字面完成了指令，没有核对指令之外的变化。

## 官方侧的信息：仍无成功率

12 月的新资料里没有新的实测。张涛称 Cue 仍在小规模探索，团队在打磨留存与传播系数，没有披露数值（[Founder Park：张涛谈 Cue]({{< relref "/docs/manus-cue/sources/media/2026-12-07-founderpark-zhangtao-cue" >}})）。Parallel 称 Cue 用浏览器做本地研究要几分钟、改用 Places API 后约 2 秒（[Parallel：Cue 本地研究]({{< relref "/docs/manus-cue/sources/community/2026-12-10-parallel-cue-places-api" >}})），这是厂商自述的单项速度对比，不是任务成功率。帮助中心的排障页列出付款后没收到号码、额度显示与功能被阻止不一致、多台设备用量不一致等情形（[帮助：智能体电话号码]({{< relref "/docs/manus-cue/sources/official/2026-12-01-help-agent-phone-number" >}})、[帮助：用量额度]({{< relref "/docs/manus-cue/sources/official/2026-12-11-help-usage-allowance" >}})），说明这些问题出现过，但没有出现频率。

## 资料缺口

- 同一测试者的复测；数周以上的长期使用记录；用户自己的实测（`exploration/` 为空）。
- 在美国本地环境下的电话代接、扫码点单、付款、iMessage 等渠道的实测（现有的一周实测在国内账号下，电话、钱包没有走通）。
- 除 PersonalAgentEval 一次性的 PII 外，任务完成率、出错率的量化数据；官方对注册被封、邮件进推广栏的回应。

## 主要资料

媒体
- [硅星人]({{< relref "/docs/manus-cue/sources/media/2026-09-29-guixingren-manus-2-cue" >}})：上手体验、群聊
- [Founder Park：张涛谈 Cue]({{< relref "/docs/manus-cue/sources/media/2026-12-07-founderpark-zhangtao-cue" >}})：仍在小规模探索、打磨留存
- [极果实测]({{< relref "/docs/manus-cue/sources/media/2026-09-30-jiguo-cue-hands-on" >}})：发邮件十分钟、PPT 要人工排版
- [innovaTopia 试用]({{< relref "/docs/manus-cue/sources/media/2026-11-28-innovatopia-cue-hands-on" >}})：两个月后的日本实测

社区
- [xiangxiang103 实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on" >}})：一天的详细实测，本页主要依据
- [Datawhale]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})、[鸿煊]({{< relref "/docs/industry/sources/community/2026-11-06-hongxuan-what-is-new" >}})：落地摩擦的反馈（转述）
- [Enterpret 排名]({{< relref "/docs/industry/sources/community/2026-11-03-personal-ai-agents-users-prefer" >}})：社交声量
- [奇点研究社一周实测]({{< relref "/docs/manus-cue/sources/community/2026-10-19-qidianyanjiushe-cue-one-week" >}})：一周实测、与国内产品对照
- [念洲实测]({{< relref "/docs/manus-cue/sources/community/2026-09-29-nianzhou-cue-first-test" >}})：后台快、网页慢、总评
- [Simon聊AI 教程]({{< relref "/docs/manus-cue/sources/community/2026-09-29-hanzhang-cue-tutorial" >}})、[小墨同学上手指南]({{< relref "/docs/manus-cue/sources/community/2026-09-29-xiaomovps-cue-getting-started-guide" >}})：首日实测与踩坑
- [RankAgents 评测]({{< relref "/docs/manus-cue/sources/community/2026-11-20-rankagents-cue-review" >}})：商店评分与评论、发布频率
- [Parallel：Cue 本地研究]({{< relref "/docs/manus-cue/sources/community/2026-12-10-parallel-cue-places-api" >}})：浏览器做本地研究要几分钟（厂商自述）
- [个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})：PersonalAgentEval，PII 19.1%、主动性 16.0、血检案例 34 分
