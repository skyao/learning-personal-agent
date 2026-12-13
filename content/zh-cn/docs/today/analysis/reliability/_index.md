---
title: "Today AI：实际效果与可靠性"
linkTitle: "实际效果与可靠性"
weight: 120
analyzedAt: 2026-12-13
sourcesUntil: 2026-12-07
description: >
  媒体实测对 Today 的信息整理与主动提醒评价较好，对执行环节褒贬不一：翻译、汇总、发邮件能完成，安装步骤误判、轻任务做重、交易类服务进不去。官方和第三方都没有完成率、出错率数字；官方评测框架发布时尚未打分。
---

## 概要

- 官方没有公布任务完成率、出错率；9 月发布的评测框架 v0.1 写明「目前什么都还没测」。唯一的量化结果是 Today Recording 的说话人归属错误率下降超过四个百分点（对比三家语音供应商）。
- 做得好的：主动提醒与信息整理（考试公告、行业动态、图书馆检索「完全准确」）、多任务并行、跨周记忆、确认后发邮件。
- 做不好的：归纳用户情况不准确（Founder Park）；安装步骤给出笃定但无效的指令，耗费作者一小时（极客公园）；轻问题处理过重；挂号、缴费、订酒店、买机票「一个都进不去」（AIX财经）。
- 11 月光锥智能、霞光AI实验室把 Today 与灵光同题对比：Today 信息检索更全、遇到闹钟接口限制会改用日历提醒，但定时要求常识别不到，会议总结没抓到相关信息，比价只能搜到过时网页价格。
- 用户反馈两极分化：团队称有人下载两分钟就卸载，也有人离不开；资深用户尚晋认为 Today 的交互「不够自然」。
- 官方自称「Today 还没做完」，「并非冻结的企业 SLA」。
- MatrAIx 的 PersonalAgentEval 排行榜（12-03 更新）给 Today 的个人智能指数（任务完全解决率）为 19.2%，与 Manus Cue 的 19.1% 几乎相同，在已跟踪产品中靠后；这个数字只见于排行榜，报告正文没有 Today 的案例和分项（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）。

## 官方的量化信息

官方评测框架 v0.1 有 12 个维度，发布时「目前什么都还没测，Today 没测，任何产品都没测」（[官方评测框架]({{< relref "/docs/today/sources/official/2026-09-20-today-assistant-benchmark" >}})）。Today Recording 的转写评测：公开基准中 5.5 小时的多人重叠长会议，对比三家语音供应商原始输出，说话人归属错误率下降超过四个百分点，文字误差保持稳定（[官方：Today Recording]({{< relref "/docs/today/sources/official/2026-09-18-introducing-today-recording" >}})）。官方博客称「Today 还没做完」（[官方：Meet Today]({{< relref "/docs/today/sources/official/2026-08-03-meet-today" >}})），简报、连接器和 Skills 都在持续演进，「并非冻结的企业 SLA」（[官方：What is Today]({{< relref "/docs/today/sources/official/2026-08-03-what-is-today" >}})）。

## 实测汇总

| 来源 | 时间 | 做到的 | 问题 |
| --- | --- | --- | --- |
| [品玩]({{< relref "/docs/today/sources/media/2026-09-09-pingwest-today-demo" >}}) | 2026-09-09，一周 | 约采访：查联系人、查日历、确认后发邮件，对方回信后主动跟进；提前推送模型发布与 Suno 政策变化 | 主动程度有时让人「烦」；记忆错误可能难纠正（作者担忧） |
| [Founder Park]({{< relref "/docs/today/sources/media/2026-10-01-founderpark-today-china-launch" >}}) | 2026-10-01，国内版 | 4 个任务后台并行；整理结果生成可分享的 HTML 页 | 对个人情况的归纳不完全准确；纠错效果待验证 |
| [极客公园]({{< relref "/docs/today/sources/media/2026-10-08-geekpark-today-ten-days" >}}) | 2026-10-08，十天 | mod 汉化 15 分钟完成，重构干净；每天推送选题并追问进度 | 安装目录判断错误耗费一小时；足球陪练方案做成网页，「很轻的问题被处理得过重」 |
| [产品笔记]({{< relref "/docs/today/sources/community/2026-10-22-chanpinbiji-today-funding" >}}) | 2026-10-22 | 浏览器插件汇总三天发帖；简报选题贴合 | 作者个人感受，无对照 |
| [二阶变量]({{< relref "/docs/today/sources/media/2026-11-06-erjiebianliang-today-hands-on" >}}) | 2026-11-06，数周 | 考试公告提醒后成功报名；深圳图书馆检索「完全准确」；周末活动推荐 | 不支持淘宝、天猫；生活类上下文来源有限 |

二阶变量作者称最有用的案例几乎都和教育、公共信息有关（[二阶变量]({{< relref "/docs/today/sources/media/2026-11-06-erjiebianliang-today-hands-on" >}})）。极客公园作者对 Today「又爱又恨」，认为它分不清轻重缓急（[极客公园]({{< relref "/docs/today/sources/media/2026-10-08-geekpark-today-ten-days" >}})）。

### 11 月的同题实测

光锥智能 11-03 让 Today 与灵光做六组同题任务（[光锥智能实测]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}})）：

| 任务 | Today 的表现 |
| --- | --- |
| 话费省钱 | 成功：发短信查增值业务扣费，每天查优惠，领到 8.6 折充话费券 |
| 比价 | 失败：无法调用淘宝、京东、拼多多，只能搜网页，价格多是帖子里的过时信息 |
| 每天早上检查邮箱和消息 | 只执行一次，第二天没有继续，用户提醒后才设成定时任务 |
| 会议总结 | 没有抓到作者的相关信息 |
| 九寨沟行程 | 考虑抢票难度，建议稍晚几天出发；作者称两款都不算完整闭环 |
| 年度出行总结 | 用短信和相册定位，比灵光更清楚去向和车次；短信只保留 90 天 |

作者的总评是 Today 在定时类任务上「常常无法识别到」，但信息检索相对全面，解决方案更让人惊喜；两款的差距主要取决于能合法打开多少第三方平台。

霞光AI实验室 11-04 的同题设闹钟测试中，灵光设的单次闹钟可能当天就响而未察觉；Today 识别出手机闹钟不能选日期，改走日历提醒，作者称「挺会变通」，但之后关闭、调整提醒不能完全靠自然语言完成；作者还称等待时间稍长，结论是灵光、Today、Alice 都还没到刚需（[霞光AI实验室实测]({{< relref "/docs/industry/sources/media/2026-11-04-xiaguang-lingguang-today-alice" >}})）。

### 12 月的社区同题实测

鲸选AI 12-04 发表的五款国内 Personal Agent 同题实测（作者未署名，文中未写测试日期与产品版本）中，「每天检查各大视频平台的云包场活动，推送可抢的云包场」一题，Today AI「连四家视频网站的网页端都没进去，只能给一些参考报道」，作者称只有灵光和小微完成了一两步（[鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}})）。健康报告一题因 Today AI「App端暂时下架」未参与对比。

K姐研究社 09-30 的上手文整体正面，称 Today 是「眼里有活」的助理（[K姐研究社]({{< relref "/docs/today/sources/community/2026-09-30-kjie-today-hands-on" >}})）；文章标题带「限时领 1 亿 token + Pro 权益」，有推广性质。

## 用户反馈

- 晚点访谈：公测一个月后用户两极分化，有人下载手机端两分钟就卸载，不习惯长对话；团队上线 multi-task 应对（[晚点]({{< relref "/docs/today/sources/media/2026-10-16-latepost-today-ai-interview" >}})）。
- AIX财经：一位 Today 用户让 Agent 挂号、缴费、订酒店、买机票，「一个都进不去」；资深用户尚晋认为 Today AI 和 Dots 的交互仍不够自然，最终留下 Instinct 和 Muse（[AIX财经]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})）。
- 小易的拆解文（11-29）转述一位用户的反馈：Today 注册后就发早报晚报，每天推送 3 到 5 条，没有关闭选项，新用户送的 1 亿 token 两三天就见底，这位用户觉得它「更像老板」；文中未注明来源（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）。
- Datawhale 刊发的阿里云专家综述称 Today「整体交互比较简单」（[Datawhale]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})）。

晚点访谈中团队自评主动性「仍只有二三十分」，并称还没有信心说一年内能大规模普及（[晚点]({{< relref "/docs/today/sources/media/2026-10-16-latepost-today-ai-interview" >}})）。

推断：官方宣称与实测的差距主要不在「先确认再执行」这类设计原则（品玩实测与官方一致），而在执行深度：对交易和第三方平台的覆盖有限，本机操作中会出现自信的错误判断。

资料页收录说明记载，美国区 App Store 页有 17 个评分、平均约 3.6，评论没有收录（[App Store 页]({{< relref "/docs/today/sources/official/2026-11-26-app-store-listing" >}})）。

## 同题基准：PersonalAgentEval 19.2%

MatrAIx 的 PersonalAgentEval 让 40 个智能体在各自的产品界面里完成同一个模拟人物的日常任务，全部关键要求都满足才算解决，个人智能指数（PII）是完全解决的任务所占百分比；多数受评智能体落在 L1（情境智能），最高的到 L3（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）。排行榜上 Today 为 19.2%，同表的 Instinct 60.5%、Claude Duet 与 OpenAI Dots 55.9%、Grok Bot 50.0%、Poke 33.3%、Meta Muse 28.9%、Gemini Spark 25.7%、Manus Cue 19.1%（同上）。

这个数字只在资料页的内容摘要里出现（来自排行榜页），报告第 3 章的 10 个案例研究不含 Today，没有分项、领域分数或失败案例，也没有说明测的是国际版还是国内版、什么套餐。只能当作一个单次的横向参考。

## 资料缺口

- 任何口径的任务完成率、出错率；评测框架之后公布的分数。
- 一个月以上的长期使用实测；国际版的英文媒体或用户实测（目前资料全部是中文）。
- 服务可用性、宕机记录。
- 应用商店评论（美国区 App Store 17 个评分、平均约 3.6，评论未收）。

## 主要资料

- 官方：[What is Today]({{< relref "/docs/today/sources/official/2026-08-03-what-is-today" >}})（「并非冻结的企业 SLA」）；[官方评测框架]({{< relref "/docs/today/sources/official/2026-09-20-today-assistant-benchmark" >}})；[Today Recording]({{< relref "/docs/today/sources/official/2026-09-18-introducing-today-recording" >}})；[Meet Today]({{< relref "/docs/today/sources/official/2026-08-03-meet-today" >}})。
- 媒体：[品玩]({{< relref "/docs/today/sources/media/2026-09-09-pingwest-today-demo" >}})、[Founder Park]({{< relref "/docs/today/sources/media/2026-10-01-founderpark-today-china-launch" >}})、[极客公园]({{< relref "/docs/today/sources/media/2026-10-08-geekpark-today-ten-days" >}})、[二阶变量]({{< relref "/docs/today/sources/media/2026-11-06-erjiebianliang-today-hands-on" >}})（实测）；[晚点]({{< relref "/docs/today/sources/media/2026-10-16-latepost-today-ai-interview" >}})（两极分化、自评）；[AIX财经]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})（用户反馈）。
- 媒体（11 月）：[光锥智能实测]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}})（六组同题实测）；[霞光AI实验室实测]({{< relref "/docs/industry/sources/media/2026-11-04-xiaguang-lingguang-today-alice" >}})（闹钟实测）。
- 官方：[App Store 页]({{< relref "/docs/today/sources/official/2026-11-26-app-store-listing" >}})（评分数据见收录说明）。
- 社区：[K姐研究社]({{< relref "/docs/today/sources/community/2026-09-30-kjie-today-hands-on" >}})（上手实测，有推广性质）；[产品笔记]({{< relref "/docs/today/sources/community/2026-10-22-chanpinbiji-today-funding" >}})；[Datawhale]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})。
- 社区（12 月）：[鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}})（云包场同题实测）；[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})（推送与额度的用户反馈，转述）；[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})（PersonalAgentEval 排行榜 19.2%）。
