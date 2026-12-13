---
title: "Today AI：持续执行"
linkTitle: "持续执行"
weight: 30
analyzedAt: 2026-12-13
sourcesUntil: 2026-12-08
description: >
  主动性是 Today 最被强调、也最被实测认可的能力：官方把主动开口限定在早晚两份简报，另有单次与周期任务；实测中提前提醒考试报名、模型发布、展会等案例较多。团队自评主动性「只有二三十分」，也有作者嫌它主动得「烦」。
---

## 概要

- 官方设计是「克制的主动」：只在早晨和傍晚两个锚点主动开口，其余默认折叠；主动不等于自主，未经确认不发邮件、不改日历、不给任何人发消息。
- 团队按用户是否回复、是否阅读主动消息调整推送频次，两种正向信号都没有就判断为骚扰并降频。
- 支持单次与周期任务，符合条件的任务在云端继续，完成后返回结果、需要输入时再找用户。长期目标（学语言、健身）是团队重点描述的场景。
- 实测中主动提醒的成功案例较多：考试报名、新模型发布、Suno 下载政策变化、周末活动、行业大会。品玩作者也称主动程度有时让人「烦」；小易的拆解文转述一位用户的反馈，称每天推送 3 到 5 条、没有关闭选项，与官方「只在两个锚点开口」的说法不一致。
- 12 月鲸选AI 的五款国内产品同题实测中，作者认为 Today 的早晚报是开启即有的「结构」，内容按作者工作领域自主组织，区别于其他产品由用户设定的日报任务。
- 晚点访谈中团队称主动化是个人 AI 助理最重要的价值来源，并自评当前主动性「只有二三十分」；产品经理 Suki 称团队是「做主动性策略比较激进的团队之一」。
- 11 月的同题实测中，主动推送和每日查优惠有效，但「每天早上检查邮箱」这类口头的定时要求只执行了一次，要用户提醒才设成定时任务（光锥智能）。
- 齐俊元 12-06 称 Personal AI 的两个核心是主动性与 always-on，「always-on 的前提则是低成本」；2027 年想做到的是长程执行有结果，「你让它帮你减肥，3 个月以后你真的瘦了」（[极客公园：对话齐俊元]({{< relref "/docs/today/sources/media/2026-12-08-geekpark-qi-junyuan-dialogue" >}})）。

## 早晚两份简报

官方称 Today 只在一天的两个锚点先开口：晨间简报只讲少数会塑造这一天的事，晚间收尾把滑过去的事往前滚并问一个去向问题；其余默认折叠，除非自上次查看后有变化且关系到还来得及做的决定；每条主动消息都得是用户愿意让人特地来告诉的事（[官方：What is Today]({{< relref "/docs/today/sources/official/2026-08-03-what-is-today" >}})）。官方定义文称误报侵蚀信任快过漏报（[官方定义文]({{< relref "/docs/today/sources/official/2026-08-04-what-is-ai-personal-agent" >}})）。

实测印证了这一形态。Founder Park 称早间简报挑出当天的日程和变化，晚间回顾推进了什么，内容大多放在右侧面板，不频繁弹窗（[Founder Park]({{< relref "/docs/today/sources/media/2026-10-01-founderpark-today-china-launch" >}})）。产品笔记称国内版新增了简报时间偏好设置，简报「不是总结」，基本可以当待办用（[产品笔记]({{< relref "/docs/today/sources/community/2026-10-22-chanpinbiji-today-funding" >}})）。

鲸选AI 12-04 的五款国内产品同题实测（未写测试日期）中，作者只让 Today AI「结合我的工作领域，关注行业新动态及对我的影响」，早报分为新品、端侧、成本、选题、素材、测评几栏，做成网页；作者前一天想了解的案例被放进次日早报的素材栏，作者称每天的新早报比前几天更详细。作者认为别的产品的晚报是用户设定出来的任务，「而Today AI是一个结构」，开启即可；同一实测中灵光的提醒由作者设置，被作者判为被动执行（[鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}})）。

## 主动性的频率控制

团队自述：根据用户反馈调整主动推送频次，一看用户是否回复了主动消息，二看是否至少读了；正向信号都没有，就认为确实在做骚扰（[智能涌现]({{< relref "/docs/today/sources/media/2026-10-24-zhinengyongxian-today-ten-questions" >}})）。官方评测框架设有「主动克制」维度，考察无话可说时是否保持沉默（[官方评测框架]({{< relref "/docs/today/sources/official/2026-09-20-today-assistant-benchmark" >}})）。

用户感受并不一致。品玩作者称 Today 主动程度有时让人「烦」（[品玩]({{< relref "/docs/today/sources/media/2026-09-09-pingwest-today-demo" >}})）。Founder Park 认为 Today 比 Muse 更积极（Muse 为主动消息设了较高门槛），是否会被习惯性忽略待观察（[Founder Park]({{< relref "/docs/today/sources/media/2026-10-01-founderpark-today-china-launch" >}})）。小易的拆解文（11-29）转述一位用户的反馈：注册后每天推送 3 到 5 条早晚报，「没有关闭选项」，新用户赠送的 1 亿 token 两三天就用完；作者认为主动推送停不下来就成了打扰，额度也跟着被花掉，并建议新用户先只接一两个办公软件（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})，未注明来源）。这与团队所说按回复和阅读降频的机制没有直接对照，资料不足以判断降频是否对这位用户生效。

## 定时任务、事件跟进与长期目标

能力页称支持单次和周期任务，可设定时间，符合条件的任务在云端继续，完成后返回结果，需要输入时再找用户；生成建议和发送通知是两个独立环节，部分预先授权或已安排的任务可以自动运行（[能力页]({{< relref "/docs/today/sources/official/2026-11-05-capabilities" >}})）。

官方称目标是按「月」推进健身、学习、储蓄这类人生弧线，长期任务跨天存活（[官方：Meet Today]({{< relref "/docs/today/sources/official/2026-08-03-meet-today" >}})）。团队举例：把学语言委托给 Today 后，它每天中午发一个课程并在交互中改进（[智能涌现]({{< relref "/docs/today/sources/media/2026-10-24-zhinengyongxian-today-ten-questions" >}})）。

实测案例：

| 来源 | 案例 |
| --- | --- |
| [品玩]({{< relref "/docs/today/sources/media/2026-09-09-pingwest-today-demo" >}}) | 9 月 2 日主动推送 GPT-6「Astra」即将发布，次日 OpenAI 发布；提前提醒 Suno 下载政策收紧；约采访对方回信后主动接上任务 |
| [极客公园]({{< relref "/docs/today/sources/media/2026-10-08-geekpark-today-ten-days" >}}) | 连飞书后每天 9 点推送选题，并主动追问稿件进度 |
| [二阶变量]({{< relref "/docs/today/sources/media/2026-11-06-erjiebianliang-today-hands-on" >}}) | 考试报名公告一出即提醒；常在周五推荐周末展览；从飞书读到选题和截稿日后，建议去腾讯全球数字生态大会现场 |
| [产品笔记]({{< relref "/docs/today/sources/community/2026-10-22-chanpinbiji-today-funding" >}}) | 简报给出的选题「都是我写过的或计划写的」 |
| [鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}}) | 按作者工作领域生成分栏早报，前一天关心的案例进入次日素材栏（12-04 发表，未写测试日期） |

Today Recording 的会前提醒也属主动行为：连上日历后在锁屏以 Live Activity 问是否录音，不点就不录；官方说明尚不会从会议自动生成行动建议或自动建任务（[官方：Today Recording]({{< relref "/docs/today/sources/official/2026-09-18-introducing-today-recording" >}})）。

小易的拆解文（11-29）以「据报道」转述约采访与飞书 10 天两个案例，分别对应品玩与极客公园的实测，不是新的实测（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）。

品玩作者区分了「定时任务式主动」和「基于记忆判断状态变化再行动」，认为 Today 的案例属于后者（[品玩]({{< relref "/docs/today/sources/media/2026-09-09-pingwest-today-demo" >}})）。

### 11 月的同题实测

光锥智能与灵光同题测试（[光锥智能实测]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}})）：

- 让 Today「每天早上检查邮箱和消息」，它只执行了一次，第二天没有继续，用户提醒后才设成定时任务；灵光直接整理成定时任务。
- 话费场景中 Today 设定每天查询优惠活动，找到 App 首页没有的「秋日活动」，作者领到 8.6 折充话费券。
- 主动推送：认为作者追剧就推荐新剧，知道作者在 AI 行业就告知 Anthropic 新模型曝光、推荐北京线下 AI 论坛。

霞光AI实验室记录任务模块提供今日邮件速览、今日会议准备、订阅扣费检查、每周健康训练等定时任务模板；每天早晚主动发问候和简报，作者认为多少像早安晚安打卡（[霞光AI实验室实测]({{< relref "/docs/industry/sources/media/2026-11-04-xiaguang-lingguang-today-alice" >}})）。K姐研究社记录长假后第一天的晨间简报挑了两条与作者创作方向相关的动态，订阅续费邮件同步成待办，可选「现在处理」或「明早再提醒」（[K姐研究社]({{< relref "/docs/today/sources/community/2026-09-30-kjie-today-hands-on" >}})）。11 月改版的首页定时任务示例为邮件分拣每 2 小时、工作日 9:00 整理资料、每周二周四 20:30 练西班牙语（[国际版首页]({{< relref "/docs/today/sources/official/2026-11-28-homepage-intl" >}})、[国内版首页]({{< relref "/docs/today/sources/official/2026-11-28-homepage-china" >}})）。

## 团队的自我评估

晚点访谈中受访者称主动化是个人 AI 助理最重要的特质和价值来源，个性化、模型、Infra 降本都是为它铺路；自评「今天的主动性仍只有二三十分」，如果还得主要靠用户自己学怎么用，普及会很慢（[晚点]({{< relref "/docs/today/sources/media/2026-10-16-latepost-today-ai-interview" >}})）。

主动与商业利益的冲突：Today 研发负责人高策称，交易分成「一定会让产品设计更倾向于提高成交率」，进而影响用户体验（[智能涌现：中国版 Muse 有多远]({{< relref "/docs/industry/sources/media/2026-11-01-china-muse-how-far-163" >}})）。

## always-on 与长程：2027 年的目标（2026-12-06）

齐俊元在极客公园创新大会上给出的说法（[极客公园：对话齐俊元]({{< relref "/docs/today/sources/media/2026-12-08-geekpark-qi-junyuan-dialogue" >}})）：

- 两个核心要素是「一个是主动性，一个是 always-on」。always-on 的理由是重要的事情什么时候发生无法预期，比如会上冒出的想法、突然开抢的演唱会票，做不到 always-on 就在第一步错过；而「always-on 的前提则是低成本」，系统要 24×7 运行，成本结构必须先优化。
- 长程指一件事在一个人身上持续一个月到三个月，例如减重、增肌：现在 50 分钟能做出计划，但拿不到结果。2027 年希望长程执行显著提升，例子是「你让它帮你减肥，3 个月以后你真的瘦了」，或者把一个 side project 做成真正起飞的新项目。

这与本页「团队的自我评估」一节的说法一致：主动性和长期目标是团队自认还没做好的部分。

## 资料缺口

- 任务数量、周期任务频率、单任务时长的上限；失败重试与通知机制。
- 主动消息降频的具体阈值，用户能否手动调节主动程度（除简报时间外）。
- 长期目标（数周以上）跟进效果的实测。
- 口头的周期要求何时会被识别成定时任务；识别失败是否已改进。

## 主要资料

- 官方：[What is Today]({{< relref "/docs/today/sources/official/2026-08-03-what-is-today" >}})、[Meet Today]({{< relref "/docs/today/sources/official/2026-08-03-meet-today" >}})、[官方定义文]({{< relref "/docs/today/sources/official/2026-08-04-what-is-ai-personal-agent" >}})（简报设计与克制原则）；[能力页]({{< relref "/docs/today/sources/official/2026-11-05-capabilities" >}})（任务机制）；[Today Recording]({{< relref "/docs/today/sources/official/2026-09-18-introducing-today-recording" >}})；[官方评测框架]({{< relref "/docs/today/sources/official/2026-09-20-today-assistant-benchmark" >}})。
- 媒体：[智能涌现]({{< relref "/docs/today/sources/media/2026-10-24-zhinengyongxian-today-ten-questions" >}})（频率控制、长期目标）；[晚点]({{< relref "/docs/today/sources/media/2026-10-16-latepost-today-ai-interview" >}})（自评）；[品玩]({{< relref "/docs/today/sources/media/2026-09-09-pingwest-today-demo" >}})、[极客公园]({{< relref "/docs/today/sources/media/2026-10-08-geekpark-today-ten-days" >}})、[二阶变量]({{< relref "/docs/today/sources/media/2026-11-06-erjiebianliang-today-hands-on" >}})、[Founder Park]({{< relref "/docs/today/sources/media/2026-10-01-founderpark-today-china-launch" >}})（实测）。
- 媒体（11 月）：[光锥智能实测]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}})（定时识别、主动推送）；[霞光AI实验室实测]({{< relref "/docs/industry/sources/media/2026-11-04-xiaguang-lingguang-today-alice" >}})（任务模板）；[智能涌现：中国版 Muse 有多远]({{< relref "/docs/industry/sources/media/2026-11-01-china-muse-how-far-163" >}})（Suki）。
- 官方（11 月）：[国际版首页]({{< relref "/docs/today/sources/official/2026-11-28-homepage-intl" >}})、[国内版首页]({{< relref "/docs/today/sources/official/2026-11-28-homepage-china" >}})（定时任务示例）；[App Store 页]({{< relref "/docs/today/sources/official/2026-11-26-app-store-listing" >}})。
- 社区：[K姐研究社]({{< relref "/docs/today/sources/community/2026-09-30-kjie-today-hands-on" >}})（晨间简报）；[产品笔记]({{< relref "/docs/today/sources/community/2026-10-22-chanpinbiji-today-funding" >}})。
- 社区（12 月）：[鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}})（早报结构实测）；[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})（推送无关闭选项的用户反馈，转述）。
- 媒体（12 月）：[极客公园：对话齐俊元]({{< relref "/docs/today/sources/media/2026-12-08-geekpark-qi-junyuan-dialogue" >}})（always-on、低成本、长程目标）。
