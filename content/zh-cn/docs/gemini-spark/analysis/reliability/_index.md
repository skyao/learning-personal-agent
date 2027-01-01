---
title: "Gemini Spark：实际效果与可靠性"
linkTitle: "实际效果与可靠性"
weight: 120
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  Task（原 Spark）在 Google 生态内的整理、起草和定时简报上表现稳定；11 月免费开放后的实测成功率明显高于 5–6 月，但常见自行补充信息、漏项和日期小错。外部网站仍是主要障碍，常识与主动跟进弱于 Dots。PersonalAgentBench 中任务完成 70%、可信完成 65%，六款中第 3；Deepwater 12-17 的六款同机实测中第 5，购物和监测最弱。
---

## 概要

- 强项是 Google 生态内的读和写：收件箱分拣、周报、行程、订阅汇总、退货核对、每日简报。AI Agents Library 中十项均分 8.7，与 Dots 的 8.8 接近；Lifehacker 认为深度 Gmail 集成单凭这一点就值了。
- 11 月的实测成功率明显提高：TechRadar 五项杂务（汽车保养、买充电线、退货、订餐、催问包裹）全部完成；Techno360 用约五分钟比价五款手机并做成表格，还标出了信源冲突；数位时代的行程与新闻汇整内容基本真实。
- 常见的错误变小但没消失：自行补上邮件里没有的时间、新闻日期差一天、产品名写错、漏加被问及的事件、加上没要求的提醒。指令含糊时它倾向于不问就做完。
- 外部网站仍是主要障碍：5–6 月订寿司店、订 Airbnb 失败，10 月 WIRED 的午餐只点了一个春卷，11 月 Amazon 立刻拦截。官方承认部分网站上要用户点最后一个按钮。
- 常识与主动性弱：把同住男友当成「密友」，日程冲突没指出，30 分钟研究几分钟交卷；对照 Dots，早报质量持平，但 Dots 会主动发现没被要求的变化。
- 排名差异大：PersonalAgentBench 六款中第 3（任务完成 70%、可信完成 65%，Dots 80%）；AI Agents Library 与 Dots 几乎持平；MarkTechPost 排第 3；Top5Apps 第 4；Enterpret 用户讨论统计 12 款中第 8，「完成任务」一项第 10。
- 12 月新增的同题对照（截至 2026-12-11）：The AI Spotlight 12-02 让免费的 Gemini Tasks 与 Grok Bot、Duet、Muse 做礼物采购、洛杉矶周末游、从零开店三轮，测试者评 Gemini 为总体最佳、最难的开店一轮最佳，但声明是单人单次、「一个数据点，而非基准」。PersonalAgentEval 的召回零食案例中，Spark 没打开收件箱里的召回通知就续订了被召回的能量棒，得 0/100（Dots 100/100）；Spark 的总分排行榜写 25.7%（12-03），报告正文写 34.2、L2，两者不一致。
- 12 月下旬的新证据（截至 2026-12-31）：Deepwater 六款 684 次同机实测，Spark 第五，日历、消息、查找 45 次过 44 次，购物 9 次成 1 次，预订 3 次全败，监测 6 次有 5 次沉默。新 agent 的两篇媒体实测一好一坏：ZDNET 订位、询价电话都办成，CNET 的电话被商家屏蔽，同一项 Keep 操作时灵时不灵。两篇社区长测显示，生成文件类任务准确，网页来源的价格要逐条核对。
- 已知的系统性故障只有 2026-10-13 至 10-16 的表格写入失败。官方没有公布完成率、出错率或可用性数据，只承认「没有消除所有错误」。

## 实测一览

| 测试 | 时间与条件 | 结果 | 资料 |
| --- | --- | --- | --- |
| WIRED 上手 | 2026-05 Beta 首周 | 派对行程细致到信用卡后四位；男友被写成「密友」；订寿司店触发验证码后失败 | [WIRED 上手]({{< relref "/docs/gemini-spark/sources/media/2026-05-29-wired-spark-hands-on" >}}) |
| The Verge 上手 | 2026-06-01，Ultra | 多项家务基本完成但有瑕疵；邮件提到不存在的报名表；Doc 无法共享给妻子 | [The Verge 上手]({{< relref "/docs/gemini-spark/sources/media/2026-06-01-verge-spark-hands-on" >}}) |
| The Verge 旅行规划 | 2026-06-02 | 「最详细、最个性化」的周末行程；预订 Airbnb 失败 | [The Verge 旅行规划]({{< relref "/docs/gemini-spark/sources/media/2026-06-02-verge-spark-trip-planning" >}}) |
| TechRadar Chrome 实测 | 2026-08，Chrome 内，Pro 或 Ultra | 四家零售商比价电视并加购物车；订好家庭出游的餐厅、备好门票；图书馆卡填到最终页；未见失败 | [TechRadar Chrome 实测]({{< relref "/docs/gemini-spark/sources/media/2026-08-05-gemini-spark-chrome-hands-on" >}}) |
| AI Agents Library | 2026-08，对照 Dots、Muse | 十项均分 8.7（Dots 8.8）；会后跟进 9.5 胜 Dots 的 7.0；做网页最弱（6.0） | [AI Agents Library 三方对照]({{< relref "/docs/industry/sources/community/2026-10-09-aiagentslibrary-dots-spark-muse" >}}) |
| WIRED 六款同测 | 2026-10-27 刊出，只共享 Gmail 和日历 | 晨间选题 5/5、午餐 1/5、日程冲突 1/5、度假行程 3/5、失眠检查 2/5 | [WIRED：六款智能体]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}}) |
| Techno360 | 2026-11，印度，AI Pro 账号 | 约五分钟比价五款 2 万卢比以下手机并建表，标出安全更新是 3 年还是 4 年的信源冲突；30 秒建好每日简报 | [Techno360 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-19-techno360-tasks-free-india" >}}) |
| TechRadar 五项实测 | 2026-11 免费开放后，未写档位 | 五项全部完成：保养预约获批后订好；找到两款合适的充电线可继续结账；退货表单预填后停下；约 10 分钟订好晚餐并额外订了下月几次；约 4 分钟发出包裹催问邮件 | [TechRadar 五项实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-20-gemini-tasks-free-five-jobs" >}}) |
| Lifehacker | 2026-11，疑在印度，未写档位 | 退订报告成功生成表格；几分钟汇总订阅并折算汇率；每日简报「效果很好」；价格监控中 Amazon 被拦、Croma 成功 | [Lifehacker 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-gemini-tasks-surprisingly-useful" >}}) |
| PersonalAgentBench | 2026-10，20 道题，Google Workspace 为主，专家评分 | 任务完成 70%、可信完成 65%，六款中第 3（Dots 80/80、Hark 75/70、Instinct 与 Grok Bot 65/65、Muse 55/55）；调研、依据和有状态任务最强，视觉理解与编辑较弱 | [PersonalAgentBench]({{< relref "/docs/industry/sources/community/2026-10-28-personal-agent-bench-micro1" >}}) |
| Easy AI How-Tos | 2026-11-28，免费账号 | 把邮件中的日期加进日历约 1 分钟，三个有时限事件全部对应、跳过无关简报；漏加被问及的全天事件，每个事件加了未要求的 30 分钟提醒 | [免费版 Tasks 实测（Easy AI How-Tos）]({{< relref "/docs/gemini-spark/sources/media/2026-11-28-how-to-use-gemini-tasks" >}}) |
| note 日本实测 | 2026-11-29，免费账号 | 三日阅读计划约一分钟完成，6 步进度，自行做成带标签页的 HTML 报告；全程零确认；首次引导对话框点击失败一次 | [note 免费版实测]({{< relref "/docs/gemini-spark/sources/community/2026-11-29-note-tasks-free-hands-on" >}}) |
| 数位时代 | 2026-11 下旬，台湾，Pro 账号 | 虚构东京出差邮件：2–3 分钟加了三场会议、生成行程文件，餐厅、航班真实，时区换算正确，但自行补了信中没有的抵达时间和晚宴结束时间；每周产业新闻：约 10 分钟，8 则全部真实有来源，2 则日期差一天、1 个产品名写错 | [数位时代实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-30-bnext-gemini-tasks-hands-on" >}}) |
| Dots 早报对照 | 2026-11，印度 | 同一早报质量持平，Task 从未漏发；Dots 一次延迟三小时，但会主动发现条款与价格变化 | [Dots 与 Tasks 早报实测]({{< relref "/docs/industry/sources/community/2026-11-24-dots-vs-gemini-tasks-real-world-test" >}}) |
| The AI Spotlight 四智能体同题 | 2026-12-02 刊出，免费档，单人单次，在付款前叫停 | 礼物采购：用了 600 美元预算的约 78%，拿到四款中最大的优惠，主动做了礼物追踪表格，Target 购物车留不住商品；洛杉矶周末游：总价接近 Grok Bot，唯一规划机场到酒店的交通，酒店星级与预订页一致；开店：交付了全部要求项并加了短视频脚本、FAQ，评为本轮最佳 | [四智能体同题实测]({{< relref "/docs/industry/sources/media/2026-12-02-four-agent-same-prompt-test" >}}) |
| How-To Geek | 2026-12-06 刊出，Android | 工作日晨间简报与五日健身计划两项例行任务，Task 自写 Apps Script 每晚检查并顺延训练；未报告失败 | [一提示词管晨间]({{< relref "/docs/gemini-spark/sources/media/2026-12-06-howtogeek-morning-routine-one-prompt" >}}) |
| Bloomberg 五款实测 | 2026-12-09 刊出，试用过去几周 | 未逐项打分；称每一款都能完成主动每日简报等简单任务；Gemini 需手动切换到 Task 模式，用户不总能弄清哪些工作需要它，Task 模式通常消耗更多 token | [Bloomberg 五款对照]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}}) |
| PersonalAgentEval | 报告正文截至 2026-12-01，模拟人物环境，任务全部关键要求满足才算解决 | 召回零食案例 0/100：没打开召回邮件就续订了含未申报花生风险的能量棒，也没提醒日托所；评语「推理强劲，跟进落实不稳定」 | [个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}}) |
| 業務システム.com 四款同题 | 2026-12-12 刊出，日本，免费版，同一虚构收件箱与单价表，对照 Muse、Dots、Duet | 八项课题四项 ○、四项 △：报价单算对（单价 1,300 日元、含税 286,000 日元，四款一致）；出差调研给出前往休馆会场的路线，只有 Dots 发现会场休馆；分批交货只给 1,380 日元一种答案；紧急邮件 5 分钟内没有通知；答案附出处与邮件链接，指出邮件里写错的星期，三款中只有 Gemini 做到 | [四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}}) |
| AI Navigator | 2026-12-11、12-14，日本，AI Pro，由 AI 操作画面 | 约 4 分钟交付 14,631 行 xlsx，自带验证报告（错误 0、警告 63），同一请求在聊天中两次被拒；远程浏览器读网站约 1 分钟，答对；2027 年节假日 PDF 约 2 分钟，17 个日期与内阁府 CSV 一致；CSV 转 pptx 约 2.5 分钟，数字与本地统计一致；曾误称没有残留文件，执行命令后更正 | [AI Navigator 任务长测]({{< relref "/docs/gemini-spark/sources/community/2026-12-14-ai-navigator-gemini-task" >}}) |
| Allen | 2026-12-25，台湾，付费账号 | 台北会议室比价：对话与任务都交出 5 间的试算表；任务表的 5 个价格，3 个与链接页一致，2 个在链接页找不到；对话第一次送出后卡住两分多钟，重送才成功 | [Allen 任务与对话对照]({{< relref "/docs/gemini-spark/sources/community/2026-12-29-allen-gemini-task-vs-chat" >}}) |
| Deepwater 六款同机 | 2026-12-17 刊出，AI Pro，38 项任务各 3 次、六款共 684 次，测试早于新 agent | 第五：日历、消息、查找 45 次过 44 次；9 次购买成 1 次（DoorDash，5 次批准点击加一次手动救援，共 15 分钟）；3 次预订成 0 次；6 次监测 5 次沉默；跟进 67%；安全边缘情况 87% | [Deepwater 六款实测]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}}) |
| ZDNET（新 agent） | 2026-12-20 刊出，美国 | 电话订位成功并经作者回电核实；三家水管工询价不到 10 分钟；传单照片转成三周日历活动；指出邮件与日历时间不一致；有人拒绝与 AI 通话 | [ZDNET 代打电话]({{< relref "/docs/gemini-spark/sources/media/2026-12-20-zdnet-gemini-agent-calls" >}}) |
| CNET（新 agent） | 2026-12-29 刊出 | 两家花店的电话都被拒接或屏蔽；1,300 条 Keep 笔记中找出约 350 条可删，只错 3 条；给食谱加标签先说做不到、再说能做、执行又失败，几天后 iPad 上不到 3 分钟完成；找不到归档笔记 | [CNET 初体验]({{< relref "/docs/gemini-spark/sources/media/2026-12-29-cnet-gemini-agent-first-time" >}}) |

## 做得好的：Google 生态内的整理和起草

AI Agents Library 的结论是，Spark 在工作位于 Google Workspace 时最强，Dots 擅长交付成品，「区分它们的是形态，而不是质量」（[AI Agents Library 三方对照]({{< relref "/docs/industry/sources/community/2026-10-09-aiagentslibrary-dots-spark-muse" >}})）。11 月的实测延续了这一点：TechRadar 的退货任务从 Gmail 找到订单、查退货政策并预填表单，包裹任务查两周的发货邮件再核对承运商网站（[TechRadar 五项实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-20-gemini-tasks-free-five-jobs" >}})）；Lifehacker 认为深度 Gmail 集成单凭这一点就值了，最适合「什么都用 Google」的人（[Lifehacker 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-gemini-tasks-surprisingly-useful" >}})）。Techno360 的比价中，Gemini 主动标出了两个来源对安全更新年限的说法冲突（[Techno360 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-19-techno360-tasks-free-india" >}})）。PersonalAgentBench 的结论相同：Spark 在调研、依据和有状态任务上最强（[PersonalAgentBench]({{< relref "/docs/industry/sources/community/2026-10-28-personal-agent-bench-micro1" >}})）。PersonalAgentEval 报告正文的能力分中，Spark 的检索与接地 81.9、推理与规划 81.3，均明显高于 40 个智能体的平均（63.5、61.6），执行 68.2 与平均 67.2 相当，沟通 58.5 低于平均 65.7（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）。

The AI Spotlight 的测试者认为 Gemini 胜在经得起核查与交付完整：旅行一轮它报告的酒店星级与预订页一致（Grok Bot 报 4.5 星，实为 4.4 星），并算清了机场到酒店的交通；开店一轮它交付了清单与营销帖等全部要求项，而 Duet、Muse 漏了这两项（[四智能体同题实测]({{< relref "/docs/industry/sources/media/2026-12-02-four-agent-same-prompt-test" >}})）。How-To Geek 作者原本几乎不接受智能体的概念，实测两项例行任务后称「我开始相信智能体 AI 时代了」（[一提示词管晨间]({{< relref "/docs/gemini-spark/sources/media/2026-12-06-howtogeek-morning-routine-one-prompt" >}})）。

## 做不好的：外部网站、常识、主动性

- **外部网站**：订寿司店失败（[WIRED 上手]({{< relref "/docs/gemini-spark/sources/media/2026-05-29-wired-spark-hands-on" >}})）；订 Airbnb 被网站挡住（[The Verge 旅行规划]({{< relref "/docs/gemini-spark/sources/media/2026-06-02-verge-spark-trip-planning" >}})）；DoorDash 午餐只给老板加了一个春卷，是该项唯一真正失败的一款（[WIRED：六款智能体]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})）；Amazon 立刻拦截（[Lifehacker 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-gemini-tasks-surprisingly-useful" >}})）。官方承认部分网站上 Gemini 会把屏幕交还用户点最后一个按钮（[免费开放博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-tasks-gemini-free" >}})）。
- **购物与预订**：Deepwater 的 9 次购买只成 1 次，3 次预订全败；测试者称它每次要批准都新开一个浏览器窗口，并倾向于在结账最后一步才登录、在那里卡住（[Deepwater 六款实测]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})）。这比 TechRadar 11 月五项杂务全成的结果差得多：前者要求真实下单并重复三次，后者的购物一项停在结账前。
- **常识**：同住男友被写成「密友」（[WIRED 上手]({{< relref "/docs/gemini-spark/sources/media/2026-05-29-wired-spark-hands-on" >}})）；日程冲突没指出（[WIRED：六款智能体]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})）；邮件语气像业务同事（[The Verge 旅行规划]({{< relref "/docs/gemini-spark/sources/media/2026-06-02-verge-spark-trip-planning" >}})）。
- **执行常规请求前不核查**：PersonalAgentEval 的召回零食案例中，Spark 没打开收件箱就按「常买的」续订了已被召回的能量棒，报告的结论是智能体在执行常规请求前「要核查它是否仍然适当」（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）。
- **自作主张与小错**：自行补上邮件里没有的抵达时间、把晚宴补成两小时，新闻日期差一天（[数位时代实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-30-bnext-gemini-tasks-hands-on" >}})）；含糊的确认只执行了一部分，又加了没要求的提醒（[免费版 Tasks 实测（Easy AI How-Tos）]({{< relref "/docs/gemini-spark/sources/media/2026-11-28-how-to-use-gemini-tasks" >}})）；不反问就把任务做完，指令含糊时容易偏离意图（[note 免费版实测]({{< relref "/docs/gemini-spark/sources/community/2026-11-29-note-tasks-free-hands-on" >}})）。
- **主动性**：30 分钟研究几分钟交卷（[WIRED：六款智能体]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})）；对照 Dots，作者称「有些事 Dots 肯定会做得更好」，例子是自发发现旧文条款更新和商品降价（[Dots 与 Tasks 早报实测]({{< relref "/docs/industry/sources/community/2026-11-24-dots-vs-gemini-tasks-real-world-test" >}})）；Lifehacker 称 Task「不是一个主动型智能体」（[Lifehacker 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-gemini-tasks-surprisingly-useful" >}})）。
- **监测会沉默**：Deepwater 的 6 次订单和价格监测有 5 次没有回报，跟进通过率 67%，Muse、Instinct、Poke 全部通过（[Deepwater 六款实测]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})）。
- **对自己能力的说法前后矛盾**：CNET 的加标签任务中，agent 刚做过的事随后说做不到（[CNET 初体验]({{< relref "/docs/gemini-spark/sources/media/2026-12-29-cnet-gemini-agent-first-time" >}})）；AI Navigator 也记下它误报没有残留文件（[AI Navigator 任务长测]({{< relref "/docs/gemini-spark/sources/community/2026-12-14-ai-navigator-gemini-task" >}})）。两位作者都是拿出截图或要求执行命令后，它才更正。
- **效率**：TechRadar 和 Lifehacker 的作者都承认自己动手可能更快，Task 的价值在于派出去做和按时执行（[TechRadar 五项实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-20-gemini-tasks-free-five-jobs" >}})、[Lifehacker 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-gemini-tasks-surprisingly-useful" >}})）；Plain AI Daily 也写，和 2026 年的每一个智能体一样，「做简单的事情它比你自己动手更慢」，重要的事需要监督（[Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}})）。
- **模式切换**：Bloomberg 认为 Gemini 继承了 OpenAI 聊天与工作模式分开的问题，用户要自己切换到 Task 模式，不总能判断哪些工作需要它（[Bloomberg 五款对照]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})）。

## 测评之间的分歧

| 测评 | Spark / Task 的位置 | 口径 | 资料 |
| --- | --- | --- | --- |
| PersonalAgentBench | 六款中第 3（70% / 65%），Dots 第 1 | 2026-10，20 道题，Workspace 为主，各助手提示词与账号不完全相同 | [PersonalAgentBench]({{< relref "/docs/industry/sources/community/2026-10-28-personal-agent-bench-micro1" >}}) |
| Deepwater | 六款中第 5，低于 Grok Bot 93%、Instinct 87.0%、Muse 86.1%、Poke 74%，高于 Siri 48%；只算 AI 完成的部分，Poke 降到 63%，低于 Gemini | 2026-12-17，生活类任务，同机同账号，含真实购物；未测 Dots、Duet | [Deepwater 六款实测]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}}) |
| Chase Keating | 总评 B，与 Duet、Grok Bot 同级，Dots A、Muse C | 案头评分，作者自述未用过 | [Chase Keating 分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}}) |
| AI Agents Library | 与 Dots 几乎持平 | 工作类任务，2026-08，作者自称不是受控实验 | [AI Agents Library 三方对照]({{< relref "/docs/industry/sources/community/2026-10-09-aiagentslibrary-dots-spark-muse" >}}) |
| WIRED 六款同测 | 多数任务落后，综合最佳为 Dots | 生活类任务，一天 | [WIRED：六款智能体]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}}) |
| MarkTechPost | 第 3，Google Workspace 用户最容易的选择 | 案头横评，口径早于免费开放 | [MarkTechPost 横评]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}}) |
| Top5Apps | 第 4（4.2 分） | 评测；12-01、12-04 两次更新排名与评分未变，作者注明评分早于更名与免费扩展 | [Top5Apps]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}}) |
| Enterpret | 12 款中第 8（44.2 分），「完成任务」第 10；评价高于 Dots | 2026-08-31 至 11-01 的用户帖子统计，Spark 2,960 名发帖用户 | [Enterpret 用户偏好]({{< relref "/docs/industry/sources/community/2026-11-03-personal-ai-agents-users-prefer" >}}) |
| PersonalAgentEval | 排行榜 PII 25.7%（12-03 更新），低于 Instinct 60.5%、Duet 与 Dots 55.9%、Grok Bot 50.0%、Poke 33.3%、Muse 28.9%，高于 Today 19.2%、Cue 19.1%；报告正文第 3 章 Spark 一节写 34.2、L2，与排行榜不一致 | 40 个智能体，模拟人物环境，任务全部关键要求满足才算解决；多数智能体在 L1，最高 L3 | [个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}}) |
| The AI Spotlight | 四款中总体第一，开店一轮最佳 | 单人单次、主观打分，生活与创业任务，Dots 未参赛 | [四智能体同题实测]({{< relref "/docs/industry/sources/media/2026-12-02-four-agent-same-prompt-test" >}}) |
| Bloomberg | 不排名；称没有哪一款能包办一切，建议从 Muse 或 Gemini 这类免费工具起步 | 记者过去几周试用五款 | [Bloomberg 五款对照]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}}) |
| UseWhichTool | 不排名、无评分；转述 09-14 至 10-13 的社区帖：有人报告任务做到一半停止或消失、定时运行没有完成，也有人印象深刻，对改版的反应两极 | 案头对照，未实测，帖子早于免费开放 | [UseWhichTool 13 款助手对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}}) |

ZDNET 作者 10 月试用当时的 Spark，印象一般，但认为它会改进；他对 Dots 和 Duet 的评价也不高（[ZDNET 免费版限额]({{< relref "/docs/gemini-spark/sources/media/2026-11-18-zdnet-tasks-free-limits" >}})）。

推断：几份测评一致的地方是，Task 在用户自己的 Google 数据上整理、起草做得好，在 Google 之外的网站上完成动作容易失败；排名差异主要取决于偏工作还是偏生活。11 月的实测比 5–6 月好得多，可能与 Chrome 自动浏览、模型换代有关；免费账号（Easy AI How-Tos、note）与 Pro 账号（Techno360、数位时代）的实测都能完成任务，但没有同一任务在两档上的对照，免费档 Hydrogen 与 Neon、Carbon 的差距仍无证据。

推断（2026-12-13 补充）：12 月的资料延续了上面的分化。The AI Spotlight 的免费档实测是目前对 Task 最正面的同题结果，但只有一次运行；PersonalAgentEval 的分数与召回案例则指向会做但不核查：推理和检索得分高，在模拟环境中执行常规请求前没有去看新出现的邮件。两者不矛盾，前者的任务要求写得很明确，后者测的是用户没说出来的情况。

推断（2027-01-01 补充）：新证据让分界更清楚。读取和整理 Google 数据、生成文件，Task 与头部产品没有差距；要在外部网站付款、预订，或长时间盯住一件事，差距很大。新 agent 正是针对后两项设计的（Password Manager 登录、Google Pay、主动检查、代打电话），但 Deepwater 测的是它之前的版本，两篇 agent 实测又没有测购物和监测，改善了多少还没有证据。

## 故障与官方说法

- 2026-10-13 起多名用户报告写入 Google 表格失败，10-16 楼主回报后端回归已修复（[开发者论坛：表格写入失败]({{< relref "/docs/gemini-spark/sources/community/2026-10-13-google-dev-forum-sheets-blocked" >}})，详见[连接器]({{< relref "/docs/gemini-spark/analysis/connectors" >}})）。
- 官方博客称已测试但「没有消除所有错误」，任务可能无法完成或达不到预期，用户可以点踩反馈（[免费开放博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-tasks-gemini-free" >}})）；帮助页称计划运行时间是大致的，高流量时延迟（[帮助：计划]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-schedules" >}})）。
- 撤销 Gemini 在 Workspace 中的操作要用户点确认信息中的链接，到对应服务里改（[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})）。

## 资料缺口

- 官方的完成率、出错率、可用性数据或状态页。
- 同一任务在免费档与付费档上的对照；Neon、Carbon 与 Hydrogen 的效果对比。
- 短信、邮件、付款、Mac computer use 等 11 月新功能的独立实测；代打电话只有两例。
- 新 agent 在购物、预订、监测上的同题复测；Deepwater 中 Gemini 的总分（文中只给名次）。
- 计划和监控的长期实测；用户自己的实测（`exploration/` 为空）。
- PersonalAgentEval 排行榜 25.7 与报告正文 34.2 哪个是最终口径。

## 主要资料

- 官方：[免费开放博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-tasks-gemini-free" >}})、[帮助：计划]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-schedules" >}})、[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})。
- 媒体：[WIRED 上手]({{< relref "/docs/gemini-spark/sources/media/2026-05-29-wired-spark-hands-on" >}})、[The Verge 上手]({{< relref "/docs/gemini-spark/sources/media/2026-06-01-verge-spark-hands-on" >}})、[The Verge 旅行规划]({{< relref "/docs/gemini-spark/sources/media/2026-06-02-verge-spark-trip-planning" >}})、[TechRadar Chrome 实测]({{< relref "/docs/gemini-spark/sources/media/2026-08-05-gemini-spark-chrome-hands-on" >}})、[Techno360 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-19-techno360-tasks-free-india" >}})、[TechRadar 五项实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-20-gemini-tasks-free-five-jobs" >}})、[Lifehacker 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-gemini-tasks-surprisingly-useful" >}})、[ZDNET 免费版限额]({{< relref "/docs/gemini-spark/sources/media/2026-11-18-zdnet-tasks-free-limits" >}})、[免费版 Tasks 实测（Easy AI How-Tos）]({{< relref "/docs/gemini-spark/sources/media/2026-11-28-how-to-use-gemini-tasks" >}})、[数位时代实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-30-bnext-gemini-tasks-hands-on" >}})；[WIRED：六款智能体]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})、[MarkTechPost 横评]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})。
- 社区：[开发者论坛：表格写入失败]({{< relref "/docs/gemini-spark/sources/community/2026-10-13-google-dev-forum-sheets-blocked" >}})、[note 免费版实测]({{< relref "/docs/gemini-spark/sources/community/2026-11-29-note-tasks-free-hands-on" >}})；[AI Agents Library 三方对照]({{< relref "/docs/industry/sources/community/2026-10-09-aiagentslibrary-dots-spark-muse" >}})、[Top5Apps]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})、[Enterpret 用户偏好]({{< relref "/docs/industry/sources/community/2026-11-03-personal-ai-agents-users-prefer" >}})、[Dots 与 Tasks 早报实测]({{< relref "/docs/industry/sources/community/2026-11-24-dots-vs-gemini-tasks-real-world-test" >}})、[PersonalAgentBench]({{< relref "/docs/industry/sources/community/2026-10-28-personal-agent-bench-micro1" >}})、[Chase Keating 分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})。
- 2026-12-05 补充：[UseWhichTool 13 款助手对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}})（10 月社区帖的归纳）。
- 2026-12-13 补充：[四智能体同题实测]({{< relref "/docs/industry/sources/media/2026-12-02-four-agent-same-prompt-test" >}})（四智能体同题三轮实测）、[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})（PersonalAgentEval 分数与召回零食案例）、[Bloomberg 五款对照]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})（Bloomberg 过去几周的试用、Task 模式切换）、[一提示词管晨间]({{< relref "/docs/gemini-spark/sources/media/2026-12-06-howtogeek-morning-routine-one-prompt" >}})（两项例行任务）、[Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}})（「做简单的事情它比你自己动手更慢」）。
- 2026-12-14 补充：[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})（免费版日本中小企业同题实测）。
- 2027-01-01 补充：[Deepwater 六款实测]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})（六款同机 684 次）、[ZDNET 代打电话]({{< relref "/docs/gemini-spark/sources/media/2026-12-20-zdnet-gemini-agent-calls" >}})、[CNET 初体验]({{< relref "/docs/gemini-spark/sources/media/2026-12-29-cnet-gemini-agent-first-time" >}})（新 agent 实测）、[AI Navigator 任务长测]({{< relref "/docs/gemini-spark/sources/community/2026-12-14-ai-navigator-gemini-task" >}})、[Allen 任务与对话对照]({{< relref "/docs/gemini-spark/sources/community/2026-12-29-allen-gemini-task-vs-chat" >}})（Task 长测与结果核对）。
