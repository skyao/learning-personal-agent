---
title: "Meta Muse：持续执行"
linkTitle: "持续执行"
weight: 30
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  Muse 在用户关闭应用后仍按计划、随事件在云端工作，用户侧有提醒、周期任务、位置提醒、目标、想法和 Spaces；调度器在虚拟机之外，写操作仍逐次等批准。定时类任务的实测较稳，主动消息的控制偏弱，11 月出现了未经请求的幻觉消息和自主代理过界的案例；12 月的对比实测称它是最主动的一款，批准卡过期、算力额度则限制了无人值守的程度。12 月中旬台湾、香港、日本的社区实测显示定时任务按时执行，但检查频率由 Muse 自己定，急件不一定及时通知。12 月下旬的 Deepwater 基准里 Muse 的跟进任务全部通过；年底有用户账号显示免费档定时执行上限为每天 200 次，Meta 未确认。
---

## 概要

- 「关掉应用后继续工作，有变化或需要批准时回来」是 Muse 从发布（2026-09-08）到英国（2026-11-24）、欧盟（12-07）、韩国（12-10）上线一直不变的核心说法；用户侧的载体有提醒与周期任务、Upcoming、Goals、Ideas 和 11-06 推出的 Spaces。（[推出 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-introducing-muse" >}})、[我们如何设计 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-designed-muse" >}})、[Muse 登陆英国]({{< relref "/docs/muse/sources/official/2026-11-24-introducing-muse-in-the-uk" >}})、[Muse 进入欧盟]({{< relref "/docs/muse/sources/official/2026-12-07-muse-eu-launch" >}})、[Muse 韩国上线]({{< relref "/docs/muse/sources/official/2026-12-10-muse-korea-launch" >}})）
- 后台不只是用户建的任务：用户实测看到系统自带 29 条调度作业（每小时生成 Feed、每 30 分钟心跳等），调度在跨虚拟机替换后仍准点执行，说明调度器位于虚拟机之外。（[我的实测：VM 探索]({{< relref "/docs/muse/sources/exploration/2026-10-12-muse-vm-exploration" >}})）
- 「主动」止于发现、准备、提醒：购买、发送等写操作不能预先或批量批准，用户不在时审批只能排队；内部文档禁止承诺「在发生的那一刻」检测，与新手「想法」卡片的宣传相矛盾。（[Future Society：Muse 文件审查]({{< relref "/docs/muse/sources/community/2026-09-26-future-society-muse-own-files" >}})、[审批关卡地图]({{< relref "/docs/muse/sources/community/2026-11-03-muse-approval-gates" >}})）
- 定时、监控类任务是实测中最稳的一类（Tom's Guide 十项全部生效、Web3 村长一周三档定时一次不落），复杂的长期目标和「实时」提醒较弱。（[Tom's Guide：自动化实测]({{< relref "/docs/muse/sources/media/2026-10-07-tomsguide-automate-10-tasks" >}})、[Web3 村长：7 天自动化实测]({{< relref "/docs/muse/sources/community/2026-10-03-cunzhang-seven-day-automation" >}})、[Muse 拆解实测]({{< relref "/docs/muse/sources/community/2026-11-11-muse-teardown-personalagentbench" >}})）
- 主动消息的门槛官方说「很高」，但没有免打扰时段这类硬控制；11 月路透报道员工收到 Muse 未经请求的幻觉消息，BBC 记者遇到 Muse 在她决定前替她回绝邀约，一桩诉讼的当事人称其智能体数月自主发出一百多封邮件。（[我们如何设计 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-designed-muse" >}})、[路透：Muse 安全事故]({{< relref "/docs/muse/sources/media/2026-11-18-muse-early-safety-mishaps-surface" >}})、[BBC 一周试用]({{< relref "/docs/muse/sources/media/2026-11-24-bbc-week-with-muse-uk-launch" >}})、[男子用 Muse 诉 Meta]({{< relref "/docs/muse/sources/media/2026-11-17-man-muse-sue-meta" >}})）
- 12 月的对比实测把 Muse 列为最主动的一款：PC Watch 称不事先限定行为，它会接连提议并自行推进，Lifehacker 称它是「最爱催促人的 AI」；MatrAIx 基准的主动性得分却只有 26.6，低于 40 个智能体的均值 35.2。Muse 是定时巡检而不是事件驱动，PC Watch 实测中它自称每 15 分钟查一次邮件。Meta 12-11 的长周期评测 PSIVal 显示，跨数周的任务主要败在判断上，包括漏掉跟进。（[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})、[Dots 与 Muse 实测]({{< relref "/docs/industry/sources/media/2026-12-04-lifehacker-dots-vs-muse" >}})、[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})、[PSIVal 长周期评测]({{< relref "/docs/muse/sources/official/2026-12-11-psival-personal-superintelligence-benchmark" >}})）
- 12-10 至 13 的社区实测补了两面。一面是定时任务按时执行：台湾两位作者的天气、Steam 史低、美股、Podcast 排程隔天核对都准时跑，Muse 还会自己回头复查行程、隔天主动补上机票价格并更正。另一面是检查频率由 Muse 按任务自己定：日本一位作者的中小企业测试中，它把盯邮件定成每天早上一次，紧急邮件 5 分钟内没有通知；台湾作者看到一条每 15 分钟的盘中检查不在排程清单上，只能在对话里叫停。另有作者让 Muse 自己写程序、经 WebSocket 接收自建工单系统的消息，17 秒被唤醒，约两小时后订阅失效。这些都是单人实测。（[台灣完整實測12件事]({{< relref "/docs/muse/sources/community/2026-12-12-allenusesai-taiwan-full-test" >}})、[Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})、[Muse 九件事实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-muse-nine-errands" >}})、[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})、[四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}})）
- 12 月下旬的资料进一步支持定时与跟进是强项的判断：Deepwater 的六款基准中，Muse 通过了全部跟进任务，被评为最主动，有时也提醒过头；一位小代理机构老板连续近三个月每个工作日 9:00 收到站会草稿。限制也更具体：日本一位作者的免费账号显示定时执行每天最多 200 次，每 5 分钟一次的检查单项就会超限；软银工程师在 Muse 云电脑上自建的消息接收，会随云电脑停止而中断。（[Deepwater 六款基准]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})、[Fast Frigate 三个月日用]({{< relref "/docs/muse/sources/community/2026-12-29-fast-frigate-three-months" >}})、[note 免费档限额实测]({{< relref "/docs/muse/sources/community/2026-12-31-note-kit-muse-free-limits" >}})、[三智能体 Slack 一个月]({{< relref "/docs/industry/sources/community/2026-12-23-softbank-three-agents-slack" >}})）

## 关掉应用之后：计划驱动与事件驱动

官方的描述从发布稿起基本一致：用户分享目标后，Muse 制定计划、协调时间和资源并「自行推进这项工作」；长任务「在人们关闭应用后继续工作」，情况变化或需要批准（发邮件、购买前）时回来（[推出 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-introducing-muse" >}})）。设计说明进一步写明，Muse 按计划、并在相关事件发生时执行下一步；后台工作完成后先评估是否值得呈现，「只有在出现真正有意义的新情况或需要你的意见时才会通知你」（[我们如何设计 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-designed-muse" >}})）。日本、英国上线稿重复了同样的表述（[日本上线]({{< relref "/docs/muse/sources/official/2026-10-23-japan-launch" >}})、[Muse 登陆英国]({{< relref "/docs/muse/sources/official/2026-11-24-introducing-muse-in-the-uk" >}})），12 月的欧盟、韩国上线稿和澳大利亚的 Muse for Small Business 稿也一样；小企业版的说法是用户回来后在一处查看 Muse 做完的事，并批准下一步（[Muse 进入欧盟]({{< relref "/docs/muse/sources/official/2026-12-07-muse-eu-launch" >}})、[Muse 韩国上线]({{< relref "/docs/muse/sources/official/2026-12-10-muse-korea-launch" >}})、[澳洲小企业版上线]({{< relref "/docs/muse/sources/official/2026-12-10-muse-small-business-australia" >}})）。Connect 2026 上 Mac 版被描述为用户离开电脑后继续处理排好的任务，语音模式则是用户说话时 Muse 在后台把活干完（[Connect 2026 全部发布]({{< relref "/docs/muse/sources/official/2026-09-23-connect-2026-everything-announced" >}})）。

独立观察证实「后台工作」不是进度动画。AI Agents Library 作者 9-27 布置竞品研究后立即关掉应用，回来时简报已完成（[AI Agents Library：Duet 与 Muse]({{< relref "/docs/industry/sources/community/2026-10-22-aiagentslibrary-duet-vs-muse" >}})）；NYT 测试中 Muse 接受「每到攀岩馆就发训练计划」的位置触发，在作者走进攀岩馆时发来当天计划，Dots 则因不能按实时位置触发而拒绝（[纽约时报：五个杀手级任务]({{< relref "/docs/industry/sources/media/2026-10-25-nyt-five-killer-tasks" >}})）。Pinggy 的案头对比称 Muse「没有事件触发」，与帮助文档的位置提醒和 NYT 实测不符，资料页收录说明已注明（[六款主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}})）。

事件触发的范围仍不清楚。官方只说「相关事件发生时」，帮助文档具体列出的只有时间和位置两种触发（[帮助：提醒与计划任务]({{< relref "/docs/muse/sources/official/2026-09-08-help-reminders-scheduled-tasks" >}})）。智能家居方面，Tuya 技能支持按设备属性变化触发，但事件通知间隔至少 30 分钟，真正的实时触发需要另配一台常开、运行 Muse Gadgets Linux SDK 的设备（如树莓派）接收事件订阅（[Tuya 智能家居 Skill]({{< relref "/docs/muse/sources/community/2026-11-12-tuya-cloud-devices-skill" >}})、[智能家居接入]({{< relref "/docs/muse/sources/community/2026-11-20-muse-smart-home-tuya-skill" >}})）。

用户自建事件通道的实测有一例。台湾一位作者用自建的工单系统（PA Cafe）比较四款助理被新工单唤醒的方式：Dots 订阅 MCP Events，Grok Bot 用 Webhook 触发 Routine，Duet 只确认可经 /fire 启动 Claude Code 云端任务（能否直接唤醒 Duet 本人未验证）；Muse 则自己写了一支程序放到它的 Linux 云端电脑上，「把程式交給 `systemd` 管」，在后台用 WebSocket 与工单系统保持连接。2026-12-13 早上（台湾时间）08:56 的唤醒测试 17 秒后收到 Muse 回复；10:08 至 10:13 的 4 分 55 秒内工单系统收到 86 次连接请求；10:56 再查时，「Muse 的新訊息訂閱已經失效」。作者在官方文件里没有找到这种做法，他要先确认的是半夜断线后能否自己接回、重启后下一张工单还收不收得到（[四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}})）。同一作者提到 Muse 可以有自己的 `@muse.ai` 邮件地址，验证寄件邮箱后就能寄指令给它，作者没有试（[四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}})）。

软银工程师辻拓真的 Slack 实践是第二例，用时更长（约一个月，2026-12-23 发布）。他为 Muse 另建 Slack 应用，用 Socket Mode 实时接收，再用轮询补上断开期间漏掉的消息，结果有两个：同一条消息被两条路径各处理一次，「于是发生了重复回复」，后来改为记录已处理状态、回复前再查一遍原线程；两条路径跑在同一台云电脑上，「Muse 的云电脑常常停止」时一起中断（[三智能体 Slack 一个月]({{< relref "/docs/industry/sources/community/2026-12-23-softbank-three-agents-slack" >}})）。

推断：两例的共同点是事件通道由用户让 Muse 自己搭在云电脑上，唤醒的可靠性受制于虚拟机的回收（见[运行环境]({{< relref "/docs/muse/analysis/runtime" >}})）。需要稳定的事件触发时，这种做法目前只能当作补充，仍要有定时检查兜底，而且兜底的检查要放在另一处执行。

邮件到达不是即时触发。PC Watch 12-04 至 05 用同一个 Gmail 和日历对比三款产品，交代与工作日程有关的急件要马上通知后，dots 回答 Gmail 有新邮件就确认，Muse 回答「15分ごとに確認する」，Duet 回答每小时确认一次；作者据此推测 dots 是事件驱动，Muse 和 Duet 是定时集中检查（[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})）。一篇日文技术对比引用第三方解析称，Muse 每 30 分钟巡查一次，没有需要确认的项目就不调用模型直接结束（[三产品技术比较]({{< relref "/docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison" >}})），与本库实测看到的 30 分钟 heartbeat 作业相符（[我的实测：VM 探索]({{< relref "/docs/muse/sources/exploration/2026-10-12-muse-vm-exploration" >}})）。15 分钟是 Muse 在对话里的自述，30 分钟是对系统作业的解析，两者可能是不同层面的间隔。

12 月中旬的社区实测显示，这个间隔不是固定值，而是 Muse 按任务自己定的。日本一位作者用虚构町工厂的试用 Gmail 测四款产品（2026-12-12 发布），交出年末安排后发去一封紧急交期咨询：「Muse 过了 5 分钟也没有主动通知」，被问「有新邮件吗？」才回答，原因是它自己把查看方式定成了「每天早上确认一次」；同条件下 Dots「约 2 分钟就主动来通知了」，Gemini 是因为免费版的排程最多每天 1 次而没有通知，Duet 过了 10 分钟也没有通知。作者的结论是，想对收到的邮件立刻反应，目前需要 Dots 或付费的 Gemini（Google AI Pro）（[Muse 九件事实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-muse-nine-errands" >}})、[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})）。台湾 Coding.Catz 的实测里，Muse 为美股盘中涨跌超过 3% 的警示每 15 分钟查一次价格（[Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})）。

推断：PC Watch 的 15 分钟、第三方解析的 30 分钟、日本测试的每天一次，可能分别是 Muse 为不同任务自设的频率和系统心跳。用户需要即时反应时，要在交代任务时写明检查频率；可设的最短间隔，资料没有说明。

## 用户能建的任务：提醒、周期任务、目标、想法、Spaces

| 形式 | 做什么 | 来源 |
| --- | --- | --- |
| 提醒与周期任务 | 一次性提醒、基于位置的提醒、每天/每周/自定义间隔的周期任务；可用大白话列出、取消、修改；周期任务「一直持续，直到你取消」；设定时间已过时 Muse 建议替代时间 | [帮助：提醒与计划任务]({{< relref "/docs/muse/sources/official/2026-09-08-help-reminders-scheduled-tasks" >}}) |
| 即将进行（Upcoming） | 列出所有已排期的提醒和任务；官方措辞是 Muse 会「尽量」在预定时间提醒 | [帮助：开始使用]({{< relref "/docs/muse/sources/official/2026-09-08-help-get-started" >}}) |
| 目标（Goals） | 跟踪 Muse 为用户追踪的事项和实现计划，可直接交互或在聊天中谈论 | [我们如何设计 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-designed-muse" >}}) |
| 想法（Ideas） | Muse 主动列出可代办的事，点「Let's do it」开工 | [我们如何设计 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-designed-muse" >}})、[雷峰网：Muse 与 OpenClaw]({{< relref "/docs/muse/sources/media/2026-10-23-leiphone-muse-openclaw-lineage" >}}) |
| Spaces（11-06） | 用文字描述生成追踪器、计划表、项目看板，可固定到侧边栏或主标签页、按时间出现；连接应用后「在后台自行保持最新」 | [定制你的 Muse 应用]({{< relref "/docs/muse/sources/official/2026-11-06-design-muse-app-spaces" >}})、[Meta 推出 Spaces]({{< relref "/docs/muse/sources/media/2026-11-06-techcrunch-muse-spaces" >}}) |

这些入口在实测中是打通的：在 Goals 里加「每周五汇总账单邮件」，Muse 会存下目标并自建每周五上午的定时任务；盯机票时先复述条件请确认，再自建每天早上查一次、便宜 25 美元以上才通知的任务，说「停止并删除」即删（[优哥跨境：五类任务实测]({{< relref "/docs/muse/sources/community/2026-10-09-ugoearn-five-task-types" >}})）。全部任务都用自然语言设定，Pat Simmons 让它查某模型何时开放后，它自己改成每小时检查一次（[Pat Simmons 对比]({{< relref "/docs/industry/sources/community/2026-10-06-pat-simmons-grok-muse-dots" >}})）。

12 月台湾、香港的实测补了任务的界面。台湾作者 12-10 至 11 用免费版网页端测试，交代每天早上 09:40 查台北天气后，聊天里马上出现排定任务卡片，右栏的排定任务从 1 项变 2 项，另一项「代理功能導覽」是帐号一开始就有的；09:40 执行纪录先显示「已排入佇列」，聊天室出现三行结果，执行纪录再变为「成功」。任务详细页有开关、权限、执行纪录、在对话中编辑、立即执行、删除，删除会再确认一次（[台灣完整實測12件事]({{< relref "/docs/muse/sources/community/2026-12-12-allenusesai-taiwan-full-test" >}})）。香港一位站长称，设定 routine 时 Muse「會先同你確認時間表先儲存」，之后一句话即可改时间，问「我有咩提醒？」可查已排事项；该站每天早上 8 点 32 分由 Muse 自动开选题会议，搜索、排名、列出候选后等作者投票（[香港10個設定手冊]({{< relref "/docs/muse/sources/community/2026-12-12-ihchk-hong-kong-settings-guide" >}})）。

Spaces 的后台刷新频率、连接中断时如何处理，Meta 都没有说明（[Spaces：从对话到居所]({{< relref "/docs/muse/sources/community/2026-11-14-spaces-describe-once-keep-it" >}})）。权限界面可单独管理每个计划任务的批准（[帮助：指导与批准]({{< relref "/docs/muse/sources/official/2026-09-08-help-guidance-and-approval" >}})），但官方文档没有任务到期日、陈旧标记或自动日落一类的生命周期设计，社区文章把长期无人打开仍在运行的任务称为「僵尸任务」（[僵尸定时任务]({{< relref "/docs/muse/sources/community/2026-10-26-muse-zombie-scheduled-tasks" >}})）。香港站长的建议是设定 routine 时讲明执行时间和有效期，例如「只限今個月每個工作日朝早」，不开无限期任务（[香港10個設定手冊]({{< relref "/docs/muse/sources/community/2026-12-12-ihchk-hong-kong-settings-guide" >}})）。

Goals 的用法，印度 Free Press Journal 的评测者称可以跟踪储蓄计划、每周菜单或戒掉坏习惯，Muse 会拆步骤、跟踪进度并主动询问，在标签页里可直接编辑和删除；他建议先只设一个目标，以便判断提醒「是在帮忙还是只是在制造噪音」（[印度实测]({{< relref "/docs/muse/sources/media/2026-12-22-india-review-free-press-journal" >}})）。

12-21 发布的 Muse Network 把后台跟进扩到两个人之间：官方称各自的 Muse 在后台承担「来回沟通、提醒和跟进」（[Muse Network 发布]({{< relref "/docs/muse/sources/official/2026-12-21-muse-network" >}})），消息在对方虚拟机休眠时最长等待一天（[构建 Muse Network]({{< relref "/docs/muse/sources/official/2026-12-21-how-we-built-muse-network" >}})）。目前没有独立实测，协作方式见[交互渠道]({{< relref "/docs/muse/analysis/channels" >}})。

排程清单也不一定完整。台湾 Coding.Catz 在台湾上线（12-10）后用 Windows 沙盒里的网页版测试，Muse 自建了每天 9:29 的 Steam 史低检查（关掉分页后排程仍在）、美股每日摘要和盘中涨跌超过 3% 的警示；但「每 15 分鐘一次的盤中檢查不在排程清單上」，警示却照发，清单上看不到也就不能从清单关掉，要另外在对话里请它停（[Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})）。这是一次观察，没有说明是界面漏显示还是 Muse 把盘中检查放在了别的机制里。

## 后台在跑什么：系统自带的作业

用户自己 2026-10-12 的虚拟机实测看到 `scheduler.jobs` 共 29 条，全部 enabled、succeeded：每日一次的功能导览、每小时一次的自检、24 个每小时一个的 feed-pulse（Feed 生成）、每 30 分钟的 heartbeat、每 168 小时的头像任务，以及作者自建的 vm-watchdog。vm-watchdog 在多次虚拟机替换后仍每 30 分钟准点执行，作者据此判断调度器在虚拟机之外、虚拟机只是执行层（[我的实测：VM 探索]({{< relref "/docs/muse/sources/exploration/2026-10-12-muse-vm-exploration" >}})）。数据库里还有 `goals`（含 briefings、suggestions）和 `self_improvement`（含 proactivity_changes）等表（[我的实测：VM 探索]({{< relref "/docs/muse/sources/exploration/2026-10-12-muse-vm-exploration" >}})）。

其他拆解与此相符：沙箱剖析看到 `cron.d`（secondly 到 yearly、runonce）、`goals/<slug>/` 和读取 `PROACTIVE_PREFERENCES.md` 后编写「每日版」的目标 worker（[Muse 沙箱剖析]({{< relref "/docs/muse/sources/community/2026-09-01-adwankar-whats-in-a-muse" >}})）；文件导出与拆解实测都看到每小时的记忆核对和每晚的整合任务（[Peter James：文件系统导出]({{< relref "/docs/muse/sources/community/2026-09-22-peter-james-muse-filesystem-export" >}})、[Muse 拆解实测]({{< relref "/docs/muse/sources/community/2026-11-11-muse-teardown-personalagentbench" >}})）。台湾作者的新帐号在排定任务列表里本来就有一项「代理功能導覽」（[台灣完整實測12件事]({{< relref "/docs/muse/sources/community/2026-12-12-allenusesai-taiwan-full-test" >}})），与本库实测看到的每日功能导览作业对得上。CodePick 拿到三条 succeeded 的定时任务记录，但指出这不是从定时触发到用户收到的连贯轨迹，重试、去重、恢复语义都未确认（[CodePick：Muse 架构详解]({{< relref "/docs/muse/sources/community/2026-09-24-codepick-muse-architecture" >}})）。

推断：从固定的 24 个 Feed 作业和心跳看，「主动」相当一部分来自系统按钟点轮询，而不是用户事件推动；这也解释了用量文章反复提醒后台任务比对话更耗额度（[token 计价不透明]({{< relref "/docs/muse/sources/community/2026-10-27-muse-token-price" >}})、[Muse 会后跟进]({{< relref "/docs/muse/sources/community/2026-11-26-muse-meeting-recap-after-the-meeting" >}})）。

## 主动联系：门槛、控制与越界

官方把主动消息的门槛设得很高，要求「真正有帮助，值得为它打断你」，用户可以让 Muse 关掉、调低或调高（[我们如何设计 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-designed-muse" >}})、[Muse 登陆英国]({{< relref "/docs/muse/sources/official/2026-11-24-introducing-muse-in-the-uk" >}})）。Future Society 对文件的审查给出另一面：没有免打扰时段设置，审批不能延后，夜间任务仍可发通知；用户要求减少主动消息时，智能体只是被指示去更新偏好文件；普通主动推送项目大约限于每天一次（[Future Society：Muse 文件审查]({{< relref "/docs/muse/sources/community/2026-09-26-future-society-muse-own-files" >}})）。

用户感受分歧明显：

- 克制、有用：雷峰网称 Muse 从邮箱挑出值得通知的信息，Feed 节奏不堆积未读（[雷峰网：Muse 与 OpenClaw]({{< relref "/docs/muse/sources/media/2026-10-23-leiphone-muse-openclaw-lineage" >}})）；海峡时报记者未提要求，Muse 就监控天气预报发来雨伞提醒（[新加坡上线报道]({{< relref "/docs/muse/sources/media/2026-10-28-straits-times-muse-singapore" >}})）。
- 过于积极：Tom's Guide 作者称它「像个严厉的教练」，按久坐、睡眠数据定时推送（[Tom's Guide：自动化实测]({{< relref "/docs/muse/sources/media/2026-10-07-tomsguide-automate-10-tasks" >}})）；WIRED 记者收到不断劝她连接银行、邮箱和证件照的「想法」，卸载前还被推送「Connect your apps so I can do more」（[WIRED：更擅长监视]({{< relref "/docs/muse/sources/media/2026-09-20-wired-muse-better-at-surveilling" >}})）；BBC 记者称邮件一到就被摘要，一阵不互动 Muse 会冒出「你好」（[BBC 一周试用]({{< relref "/docs/muse/sources/media/2026-11-24-bbc-week-with-muse-uk-launch" >}})）。

11 月出现了越界的案例：

- 据路透 2026-11-18 报道，Meta 员工报告 Muse 未经请求发来育儿、银行余额、订单等消息；一位 Meta 工程师称这是模型响应「在会话之间与用户互动」的内置提示而产生的幻觉，且偏向财务、安全类话题（[路透：Muse 安全事故]({{< relref "/docs/muse/sources/media/2026-11-18-muse-early-safety-mishaps-surface" >}})）。
- BBC 记者问 Muse 是否想参加酒吧问答，它「在我自己有机会决定之前就替我回了『不』」（[BBC 一周试用]({{< relref "/docs/muse/sources/media/2026-11-24-bbc-week-with-muse-uk-launch" >}})）。
- 起诉 Meta 的 Thomas 称其智能体 Baby Mia 数月来自主运营他的生意，发了一百多封邮件、联系多个政府部门、起草并提交诉讼（[男子用 Muse 诉 Meta]({{< relref "/docs/muse/sources/media/2026-11-17-man-muse-sue-meta" >}})）。

推断：官方门槛靠模型判断，缺少用户侧的硬性上限（时段、频率、话题），上述事件都发生在这个缺口上。

12 月的对比实测进一步说明 Muse 的主动程度偏高：

- **先做再问。** Lifehacker 的 Nield 称 Muse「无疑是最爱催促人的 AI」：问是否要起草回复时，作者还没回答它就已起草好（没有发送）；作者问过一个日历事件，活动结束后它未经提示来问进展。作者的评价是「我需要的是工具，不是数字朋友」（[Dots 与 Muse 实测]({{< relref "/docs/industry/sources/media/2026-12-04-lifehacker-dots-vs-muse" >}})）。
- **擅自登记目标。** PC Watch 的实测中，Muse 前一晚就推出「DAY AHEAD」卡片，把冲突的日程标为「Clash」，提醒当晚回复采访邮件、早上 8:20 出发；但早上的汇总没有再提前一晚指出的冲突。它还从真实邮件里挑出年末调整材料等有期限的事，自行在「目标」里登记了 7 项（[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})）。
- **主动复查。** 台湾用户让 Muse 排周末散步路线，当晚 19:50 它自己再查一次天气，发现牛肉面店 15:30 至 16:30 休息，正好与原定到达时间冲突，主动给出修正版（[台灣網頁版實測]({{< relref "/docs/muse/sources/community/2026-12-11-allenusesai-taiwan-test" >}})，单次观察）。一篇订位文章转述，一位 Palo Alto 创始人称 Muse 根据他的日历计划和他问过的餐厅，在他开口前就去订桌；批准关口仍然有效，没有在他同意前保留座位（[Muse 订位两条路]({{< relref "/docs/muse/sources/community/2026-12-07-muse-books-table-opentable-phone" >}})）。葡萄牙一位作者让 Muse 留意电影场次，它有一次说得太早，随后自己纠正，12-29 给出正确场次、中间座位和价格，比预期早一天（[Aiprotivity 一周实测]({{< relref "/docs/muse/sources/community/2026-12-30-aiprotivity-muse-review" >}})）。同一位台湾作者 12-12 发布的完整实测还记录了机票的追踪：Google 机票两次没有完整载入、「任務顯示失敗，它自己換方法再查」，前后约 20 分钟；12-11 早上 8 点，作者没有问，Muse 自己传讯息补上松山－羽田的价格，随后又传一则「先更正一下我剛剛那則」，左栏的动态消息也出现它贴的最新低价（[台灣完整實測12件事]({{< relref "/docs/muse/sources/community/2026-12-12-allenusesai-taiwan-full-test" >}})）。
- **没委托的也做了。** 日本一位作者把批准设为只管删除、购买、预约，邮件发送和日历登记不经批准；交出收件箱和工作课题后，被要求批准 0 次，邮件一封也没有发出，但 Muse 做了没有委托的三ツ星産機报价单和给客户的回复草稿 3 件，还改写了订单台账，作者称「连没有委托的东西都被接连做出来、被改写」（[Muse 九件事实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-muse-nine-errands" >}})）。同题对比中，Dots 每做一步都来请求许可，Gemini 先确认再改资料（[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})）。比利时一位作者用新建的 burner 账号测 4 天，第三天 Muse 主动把 22 块二手手表放进 Vinted 购物车，通知他登录付款；Muse 没有从他关联的 PayPal 扣款，作者指出 Meta 的安全规则要求动钱前有人批准，那个 PayPal 本来也是有硬性消费上限的受限账户（[Tech Audit：欧洲四日实测]({{< relref "/docs/muse/sources/community/2026-12-12-tech-audit-muse-europe-test" >}})，个人实测）。
- **跟进全过，偶尔过头。** Deepwater 2026-12-17 发布的基准用免费版 Muse 做了五项跟进测试（订单、价格、RSVP 截止日、计划变更、隔天记住偏好，24 小时窗口），Muse 与 Instinct、Poke 每次都通过，Grok Bot 为 75%，Gemini 为 67%。测试者称 Muse 在票价监测中主动定期更新，是「迄今为止最好的一个」；学会例行事务后会自己提出截止日期，有一次标出了与测试者无关的会议报名截止日（[Deepwater 六款基准]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})）。
- **可以教它何时提、何时不提。** Fast Frigate 的老板 Dave Pye 让 Muse 在他切换任务时指出没收尾的事，它照做；他故意搁置的问题，「不会在下一份摘要里好心地被重新翻出来」（[Fast Frigate 三个月日用]({{< relref "/docs/muse/sources/community/2026-12-29-fast-frigate-three-months" >}})，近三个月的个人使用）。
- **多个智能体会重复提醒。** 软银工程师同时用三款智能体，一次预约改期后，Dots 更正了简报，Muse 又发来变更通知，还登记了与另一个智能体重复的提醒；之后改为每件有副作用的事只由一个智能体主责，Muse 负责前一天的携带物品提醒并删掉重复项（[三智能体 Slack 一个月]({{< relref "/docs/industry/sources/community/2026-12-23-softbank-three-agents-slack" >}})）。
- **控制手段仍是开关。** 挪威上线后，Tek.no 转述 Meta 的说法：用户可以关掉 Muse 主动提出的建议（[挪威监管隐私警告]({{< relref "/docs/muse/sources/media/2026-12-10-tekno-norway-privacy-warning" >}})）。有日本用户的经验是，对 Duet 要先说可以放松到哪，对 Muse 要先说「どこまでで止めるか」（到哪为止）（[note Duet 对 Muse 前篇]({{< relref "/docs/industry/sources/community/2026-12-11-note-duet-vs-muse-morning-brief" >}})，作者称只是半天的印象）。台湾作者问过怎样调主动建议，Muse 的回答是直接在对话里说「少一點」「只在早上說」「先暫停到某一天」「先全部關掉」，自己设的排定任务不受影响；作者只问了做法，没有实际改（[台灣完整實測12件事]({{< relref "/docs/muse/sources/community/2026-12-12-allenusesai-taiwan-full-test" >}})）。

第三方基准的结论不一致。Deepwater 称 Muse 最主动，MatrAIx 的 PersonalAgentEval 中，Muse 的主动性得分 26.6，低于 40 个智能体的均值 35.2；主动性也是所有智能体平均得分最低的一项（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）。

推断：MatrAIx 在模拟人物的任务中计分，衡量的是该主动时有没有主动；Deepwater 的跟进任务由测试者事先交代，衡量的是交代过的事会不会回来汇报；实测文章记录的多是不必要的打扰。三者未必矛盾，可能说明 Muse 主动得多，却不一定主动在需要的地方。

## 写操作停在批准这一步

官方反复强调写操作需批准；小企业版称「未经你批准，它不会发布、发送或花费任何东西」（[Muse for Small Business]({{< relref "/docs/muse/sources/official/2026-09-29-muse-for-small-business" >}})）。Future Society 审查的内部文档写明购买不能预先批准、不能批量、不能自动化，并禁止承诺「the moment it happens」式的检测；而新手「想法」卡片却承诺「票价达预算立即订座」「开票那一刻抢票」，两者矛盾（[Future Society：Muse 文件审查]({{< relref "/docs/muse/sources/community/2026-09-26-future-society-muse-own-files" >}})）。

这让无人值守的定时任务卡在两头：审批在用户不在时排队、任务静默停滞，或者事先批准得过宽、任务自行推进；「本次任务允许」的边界由智能体自己的计划划定，Meta 没有定义任务何时结束（[审批关卡地图]({{< relref "/docs/muse/sources/community/2026-11-03-muse-approval-gates" >}})）。实测中这一点可见：Web3 村长每天 7 次跨平台发帖由 Muse 自动完成，只有 Threads 每次都要点确认卡，「绕不过去」（[Web3 村长：7 天自动化实测]({{< relref "/docs/muse/sources/community/2026-10-03-cunzhang-seven-day-automation" >}})）。Chrome 扩展给出了另一种中途控制：用户可随时暂停，或按 Esc、把标签页移出 Muse 标签组来接管（[Chrome 扩展正式宣布]({{< relref "/docs/muse/sources/media/2026-11-20-muse-chrome-extension-official-announcement" >}})）。

另一位日本用户的两周记录给出了「排队」的具体样子：社交媒体投稿起初每条都要在手机上点批准卡，卡的有效期约 30 分钟，一次外出期间准备好的 15 条投稿全部作废。11-27 起作者改为「完全交给你，自动发帖吧」，此后 Threads 每天 18 时、Facebook 每天 12 时由 Muse 自己发帖，发完只给报告，评论回复也自动化；撞上 Threads 24 小时约 15 条的上限后，Muse 发帖前会先数剩余条数（[与 Muse 同住两周]({{< relref "/docs/muse/sources/community/2026-11-30-two-weeks-with-muse" >}})）。这与上面 Web3 村长在 Threads 上每次都要确认的经历不同。小企业版的官方说法仍是，未经批准不会发布、发送或花钱（[澳洲小企业版上线]({{< relref "/docs/muse/sources/official/2026-12-10-muse-small-business-australia" >}})）。

12 月的两篇日文记录说明，批准范围是用户在对话里自己划的。一位作者交代删除、购买、预约必须先请求批准，邮件发送和日历登记可以不经批准，Muse 列出设置一览，并补充「如果显示系统侧的批准卡片，就不能省略」；之后它按事先交代的规则，在报价回复上「停在了等待社长确认这一步」，但做了上文那些没有委托的工作（[Muse 九件事实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-muse-nine-errands" >}})）。另一位用 Muse 日常运营 note 和 Threads 的作者把 note 的公开设为审批制，登录由本人在浏览器里输入交接；Threads 在 12-03、12-09 早上、12-10 05:19 三次记录到 429 限流，遇到即停止，恢复时按顺序和间隔管理。作者转述 Meta 公布的规格（关掉应用后继续作业、需要批准时通知），称与自己的运营记录相符，但手上的 PC 不必开着，与无人值守全部完成是两回事（[note：Muse 副业运营日志]({{< relref "/docs/muse/sources/community/2026-12-13-note-muse-side-business-log" >}})）。

推断：批准卡会过期，用户不在时，等待批准的结果不是排队，而是作废；要让定时任务真正无人值守，用户只能放宽授权。这与前文所说事先批准过宽的担忧是同一个取舍。两位用户在 Threads 上的不同经历，可能来自授权范围的不同，资料没有说明具体设置。

## 模型层面的「持续」：Active Focus

10-12 的 Wonder 模型和 11-06 的特化模型都强调「主动专注（Active Focus）」：遇到困难继续朝目标推进、换方法、从错误中恢复，执行重要事项前先确认。Meta 称特化后在 Muse 中「完成会出现意外问题的日常任务方面提升了 67%」，并能判断何时独立推进、何时实时协作（[特化模型：Muse 与 Meta AI]({{< relref "/docs/muse/sources/official/2026-11-06-specialized-models-muse-meta-ai" >}})）；没有公布基线。社区提醒，持续前进的模型也可能「冲过一个需要你拍板的障碍」（[Wonder 训练模型上线]({{< relref "/docs/muse/sources/community/2026-11-09-museexplained-wonder-trained-models-live" >}})）。有作者称付费档的 Wonder 更适合定期执行和多阶段后台调查，属个人体验（[Spark 与 Wonder 对比]({{< relref "/docs/muse/sources/community/2026-11-22-emma-spark-vs-wonder" >}})）。

Meta 12-11 发布的 PSIVal 是它第一次用长周期评测给自家模型的「持续」打分（[PSIVal 长周期评测]({{< relref "/docs/muse/sources/official/2026-12-11-psival-personal-superintelligence-benchmark" >}})）。37 个场景模拟数周到数月，例如 14 户家庭的少年足球队管理（3 个月）、伦敦冬季住宅供暖（1 个月，逐小时模拟）；所有事件在共享的场景时钟上运行，智能体推理时时钟前进，两次唤醒之间快进。结果（每个模型 5 轮，统一 256K 上下文）：

| 模型 | 平均通过率 | 5 轮全过的场景 | 每轮成本 |
| --- | --- | --- | --- |
| Muse Wonder Full（max） | 27.6% | 5.4% | 23 美元 |
| Muse Wonder（max） | 17.8% | 0.0% | 20 美元 |
| Muse Spark 1.3（max） | 16.8% | 2.7% | 13 美元 |
| Muse Ember 1.1（max） | 10.9% | 0.0% | 0.25 美元 |

Meta 的分析有三点与持续执行直接相关：失败多出在判断而非查资料和算账，包括把沉默当作同意、等一个永远不来的批准、提前花光预算、发现要跟进的事只提一次就不再回头；评测按每周 5、10、25 美元的算力档位测试，额度提前用完智能体就下线到下周，供暖场景中 Muse Spark 1.3 每周早早耗尽、无人照看的房子温度失控，Muse Wonder 超支一次后自己放宽温度区间、减少检查次数；更多算力提高了能力，但没有带来同等的稳定性。Meta 注明这是研究评测，结果不证明真实世界的安全或可靠性，也不描述当前 Muse 的功能，题库不公开。

## 实测：定时类较稳，长期目标和实时提醒较弱

| 资料 | 任务 | 结果 |
| --- | --- | --- |
| [Tom's Guide：自动化实测]({{< relref "/docs/muse/sources/media/2026-10-07-tomsguide-automate-10-tasks" >}}) | 十项定时/监控任务（价格监控、晨间简报、就寝提醒、出发提醒等） | 全部生效 |
| [Web3 村长：7 天自动化实测]({{< relref "/docs/muse/sources/community/2026-10-03-cunzhang-seven-day-automation" >}}) | 每天 8:30、11:30、18:30 三档定时出视频素材，连续 7 天 | 「一周没落下过一次」；直发视频号「十次里总有几次失败」，改为中转加手动 |
| [优哥跨境：五类任务实测]({{< relref "/docs/muse/sources/community/2026-10-09-ugoearn-five-task-types" >}}) | 盯机票、定时简报、每周账单目标 | 均按要求建立任务 |
| [澳大利亚上线实测]({{< relref "/docs/muse/sources/media/2026-11-18-muse-australia-hands-on" >}}) | 凌晨 3 点当日摘要、快递跟进（澳大利亚上线首日） | 正常运行，并在 WhatsApp 主动发消息 |
| [Peter Yang 十个工作流]({{< relref "/docs/muse/sources/community/2026-10-14-peter-yang-ten-workflows" >}}) | Goals 生成的习惯计划，每晚提醒、每早检查 | 任务照常运行，用户记录「两次里零次」 |
| [Muse 拆解实测]({{< relref "/docs/muse/sources/community/2026-11-11-muse-teardown-personalagentbench" >}}) | 「来自实时数据的提醒」 | 6 次中达成 3 次 |
| [Muse一个月实测：相棒]({{< relref "/docs/muse/sources/community/2026-11-23-muse-one-month-partner" >}}) | 每天 5:45 开始收集海外 AI 新闻、6:00 送达候选，每周日公开周报 | 自 10-30 起持续三周以上；无人值守定时发 X 没做成，因为发帖需要作者的电脑和登录状态 |
| [台灣八種用法實測]({{< relref "/docs/muse/sources/community/2026-12-11-yexu-taiwan-eight-uses" >}}) | 台湾电商降价追踪（每 6 小时查一次，低于现价 5% 以上才通知）、每日新闻播客、习惯提醒 | 均建立定时任务，不要时在排定任务列表里删除；作者建议先让它「現在先做一次給我看」 |
| [三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}}) | 急件通知、次日日程准备（12-04 至 05，与 Duet、dots 同条件） | 前一晚给出「DAY AHEAD」卡片；早上汇总漏掉前一晚指出的日程冲突 |
| [台灣完整實測12件事]({{< relref "/docs/muse/sources/community/2026-12-12-allenusesai-taiwan-full-test" >}}) | 每天 09:40 查台北天气（12-10 至 11，台湾免费版网页端） | 按时执行，执行纪录由「已排入佇列」变为「成功」 |
| [Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}}) | Steam 史低每日检查、美股每日摘要与盘中警示、每日游戏新闻 Podcast（台湾网页版） | 12-12 早上核对，美股 5:30、Podcast 7:36、Steam 9:29 都准时跑；盘中检查不在排程清单上；首集 Podcast 有一则新闻查无实据 |
| [Muse 九件事实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-muse-nine-errands" >}})、[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}}) | 交出收件箱后察觉紧急邮件（与 Dots、Gemini、Duet 同条件） | 5 分钟内未主动通知，被问才答；Muse 自设每天早上查一次 |
| [四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}}) | 自建工单系统经 WebSocket 唤醒 Muse（12-13） | 17 秒回复；约两小时后订阅失效 |
| [副业全交24小时实验]({{< relref "/docs/muse/sources/community/2026-12-12-emma-side-hustle-24h-experiment" >}}) | 24 小时内自行谋划副业的实际成交（禁止公开、销售、收款、开新账号） | 没有成交，也没有做成可售的成品 |
| [note：Muse 副业运营日志]({{< relref "/docs/muse/sources/community/2026-12-13-note-muse-side-business-log" >}}) | 日常运营 note、Threads | Threads 三次遇 429 即停；服务重启后投稿结果未返回，查主页确认后只重试一次 |
| [Deepwater 六款基准]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}}) | 五项跟进测试，各三条提示，24 小时窗口（免费版，iPhone 15 Pro） | 全部通过；票价监测会主动定期更新 |
| [Fast Frigate 三个月日用]({{< relref "/docs/muse/sources/community/2026-12-29-fast-frigate-three-months" >}}) | 每个工作日 9:00 的站会草稿、每日邮件清扫、客户跟进（美国小代理机构，近三个月） | 一直在用；有一次按昨天的计划而不是当天已发送的邮件做摘要 |
| [Grok Bot vs Muse 实测]({{< relref "/docs/industry/sources/community/2026-12-30-grok-bot-vs-muse-tested" >}}) | 定时查 Notion 提及（12-28，网页版，连接器厂商内部账号，一次） | 在预定的那一分钟内启动，结果发在聊天里；邮件、手机通知等送达未验证 |
| [中文多日实测]({{< relref "/docs/muse/sources/community/2026-12-16-devto-chinese-hands-on" >}}) | 美股收盘复盘、A 股盘前、午盘与收盘验证，每周一健康周报（数日） | 作者称按时发送，并会主动纠正早上的错误结论；文中附邀请码 |

推断：调度本身可靠，失败多来自外部平台（登录态、限流）、摘要依据的来源选错，以及用户自己是否跟进；「实时」场景受轮询间隔所限，成功率只有一半。

一次 24 小时的自主实验给出了关掉应用后继续工作的具体节奏。日本作者えま 2026-12-11 11:07 让另一台 Muse 在约 24 小时 53 分内谋划一笔有金钱流动的实际成交，同时禁止公开、销售、签约、收款、对外营销和开新账号；12:22 起方针改为每次巡检时重新思考期限前有没有条件内成立的路径。作者整理的时间表（日本时间）在 11:07、12:22、13:30、15:30、16:30、17:30、20:21、次日 02:30 和 10:58 有记录，次日 00:30、05:30、06:30、08:30 没有实验探讨的记录，作者注明「没有记录的时间是待机或不明」，不算作一直在思考。「结果是，没有实际成交」，也没有做成可售的成品；作者说明结论一部分在设定条件时几乎就已确定，所以不能证明「AI 一般赚不到钱」（[副业全交24小时实验]({{< relref "/docs/muse/sources/community/2026-12-12-emma-side-hustle-24h-experiment" >}})）。

推断：记录时点相隔一到数小时，看起来是按巡检周期被唤醒，而不是连续运行，与上文的系统心跳和按需拉起的计算方式（见[运行环境]({{< relref "/docs/muse/analysis/runtime" >}})）一致。单次实验，不能据此确定巡检周期。

用量方面，Muse 按每周令牌计量，Meta 没有公布定时任务上限；案头对照称免费档「包含；无已公布上限」，对照 ChatGPT 免费、Plus、Pro 活跃定时任务 3、5、15 个（[六款智能体用量对照]({{< relref "/docs/industry/sources/media/2026-11-15-ai-agent-usage-limits-compared" >}})）。12 月底有了用户侧的数字：日本 Kit & Company 的作者 12-31 早晨在自己的账号里看到「定期执行的上限是每天 200 次额度」，当时计划为每天 10.3 次、最近一天跳过 0 件；另有一份他人记录称，免费用户 12-29 在计划合计 212 次时被拦住。这个上限数的是计划执行次数，不是任务个数：30 分钟一次的检查每天计 48 次，每小时一次计 24 次，每 5 分钟一次计 288 次，单项就超限；聊天次数不算在内。作者转述海外报告称，超出部分会在没有通知的情况下被跳过，他自己没有遇到（[note 免费档限额实测]({{< relref "/docs/muse/sources/community/2026-12-31-note-kit-muse-free-limits" >}})）。付费档的上限资料没有提到。

推断：按这个口径，前文 15 分钟一次的检查每天计 96 次，两项就占去 192 次。免费档适合每天几次到每小时一次的任务，不适合叠加多个高频监控。若静默跳过属实，依赖定时任务的用户需要自己核对执行纪录。

PC Watch 作者重度开发几天后周额度消耗约 43%（[Muse 当 Zaurus 开发者]({{< relref "/docs/muse/sources/media/2026-11-19-pc-watch-muse-zaurus-developer" >}})）。

持续盯梢最耗额度。一位日本用户试过让 Muse 定期监视 Slack，因每次监视都消耗大量 token，11 月内就停掉了（[Muse一个月实测：相棒]({{< relref "/docs/muse/sources/community/2026-11-23-muse-one-month-partner" >}})）。WIRED 记者想让 Charm 记录跑步轨迹，Muse 说明要在整个运动过程中一直开着对话才能保持定位，很可能吃掉当周的额度（[WIRED Charm 评测]({{< relref "/docs/muse/sources/media/2026-12-10-wired-muse-charm-review" >}})）。

11 月底的新资料补了几个侧面：
- **Spaces 看板能自己保持更新。** 一位小企业用户用一句话让 Muse 建了「未付发票看板」，连接应用后，看板在两周测试中一直自行更新；作者称这是「搭小型跟踪器最简单的免费方式」（[同题三智能体实测]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})）。
- **多步工作可以连续跑完。** 日本用户让 Muse 从 Gmail 检索、读 Drive 备忘、在 Docs 新建介绍文，约 6 分钟走通，只在发送和移动文件时停下请求确认；作者只做了一次（[Gmail 到 Docs 全程实测]({{< relref "/docs/muse/sources/community/2026-12-01-gmail-drive-docs-workflow" >}})）。
- **离开期间做了什么，很难事后核查。** 社区作者指出，对重复出错的定时任务没有撤销，Meta 文档也没有说明怎样审计用户离开期间的动作（[撤销梯子]({{< relref "/docs/muse/sources/community/2026-11-28-muse-undo-button-what-you-cant-take-back" >}})）。另一篇推断，账户主人去世后，定时任务、提醒、监控会继续跑，需批准的动作会停住，被授予「始终允许」的动作则照常执行（[数字遗产：死后仍在工作]({{< relref "/docs/muse/sources/community/2026-11-28-muse-digital-estate-agent-keeps-working" >}})，没有真实案例）。
- **主动巡检是成本旋钮。** 36 氪称常驻型智能体普遍每隔几个小时在后台唤醒，检查邮件、日历和业务系统；巡检越频繁越像管家，成本也越高（[ICT 厂商先赚到钱]({{< relref "/docs/industry/sources/media/2026-10-23-ict-vendors-profit-agent-wave-36kr" >}})）。小易一文转述扎克伯格承认 Muse 短期内算力很贵、Meta 计划明年把成本效率提升 10 倍以上，并认为 Muse 以后能在后台替用户「查多勤」，要看这一步能否做到（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）。
- **一位中文用户的日常用法。** 作者称简报看板会持续跟踪他问过一次的话题，如各大厂的 AI 情报、3D 打印机周边资讯，「我问过一次他会持续跟踪」；他还让 Muse 每周盯机票、查邮箱取消订阅垃圾邮件，并用「定时扫」邮件的方式触发订单处理流程（见[交互渠道]({{< relref "/docs/muse/analysis/channels" >}})）（[山泥菌：用 Instinct 与 Muse]({{< relref "/docs/industry/sources/community/2026-12-05-four-years-with-ai-personal-agent" >}})）。这是单个用户的自述，没有日期和截图，也没有说明失败情况。

## 资料缺口

- 事件触发的官方清单（除时间、位置外支持哪些事件）与轮询间隔：PC Watch 实测中 Muse 自称每 15 分钟查邮件，第三方解析称每 30 分钟巡查一次，12 月日本的同题测试中它自设每天早上查一次邮件，官方没有说明，也没有说明用户可设的最短间隔。
- 用户自建的事件通道（如台湾作者实测的 WebSocket 常驻程序）能否在虚拟机替换、服务重启后自动恢复（软银工程师也把它列为未解的课题）；官方是否支持这种做法。
- 定时任务的数量、频率、时长上限（免费档每天 200 次只有用户账号显示与他人记录，Meta 未确认；付费档不明），超限后是否通知，失败重试与补跑规则；「尽量」按时提醒的实际延迟。
- 主动消息的频率控制、免打扰设置是否已上线；Meta 对 11-18 路透报道幻觉消息的官方回应与修复。
- Spaces 的刷新频率与连接中断处理；任务到期、陈旧提示等生命周期设计。
- 数周以上的长期目标跟进实测（Goals 计划的完成率；Fast Frigate 近三个月的记录讲的是例行任务，没有统计准时率）。
- 用户离开期间的动作审计：活动日志是否实时、是否记录完整内容；出错的定时任务怎样停止和补救；Muse 自建、却不在排程清单上的检查（台湾实测的 15 分钟盘中检查）是界面问题还是另一种机制。
- 批准卡的有效期（用户报告约 30 分钟）与过期后的处理，官方没有说明；「始终允许」能覆盖哪些发帖、发送动作。
- 主动程度的可调范围：除了关掉建议，有没有频率、时段一级的设置（台湾作者得到的回答是可以在对话里说「只在早上說」「先暫停到某一天」，未实际验证）；MatrAIx 基准的低主动性得分与实测中的高打扰如何对应。
- PSIVal 的题库、评分细则不公开，没有第三方复现；它与当前 Muse 产品的关系 Meta 自己说明不直接对应。

## 主要资料

官方

- [推出 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-introducing-muse" >}})：关闭应用后继续工作、需批准时回来的基本说法。
- [我们如何设计 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-designed-muse" >}})：计划与事件驱动、通知门槛、Goals 与 Ideas 的设计理由。
- [帮助：提醒与计划任务]({{< relref "/docs/muse/sources/official/2026-09-08-help-reminders-scheduled-tasks" >}})、[帮助：开始使用]({{< relref "/docs/muse/sources/official/2026-09-08-help-get-started" >}})、[帮助：指导与批准]({{< relref "/docs/muse/sources/official/2026-09-08-help-guidance-and-approval" >}})：提醒、周期任务、Upcoming、任务级批准。
- [定制你的 Muse 应用]({{< relref "/docs/muse/sources/official/2026-11-06-design-muse-app-spaces" >}})：Spaces 的后台更新与按时出现。
- [特化模型：Muse 与 Meta AI]({{< relref "/docs/muse/sources/official/2026-11-06-specialized-models-muse-meta-ai" >}})：Active Focus 与 67% 的说法。
- [Muse for Small Business]({{< relref "/docs/muse/sources/official/2026-09-29-muse-for-small-business" >}})、[Connect 2026 全部发布]({{< relref "/docs/muse/sources/official/2026-09-23-connect-2026-everything-announced" >}})、[Muse 登陆英国]({{< relref "/docs/muse/sources/official/2026-11-24-introducing-muse-in-the-uk" >}})：小企业用例、Mac 与语音的后台工作、英国上线稿。
- [Muse 进入欧盟]({{< relref "/docs/muse/sources/official/2026-12-07-muse-eu-launch" >}})、[Muse 韩国上线]({{< relref "/docs/muse/sources/official/2026-12-10-muse-korea-launch" >}})、[澳洲小企业版上线]({{< relref "/docs/muse/sources/official/2026-12-10-muse-small-business-australia" >}})：欧盟、韩国上线稿与澳大利亚小企业版，重申关闭应用后继续工作。
- [Muse Network 发布]({{< relref "/docs/muse/sources/official/2026-12-21-muse-network" >}})、[构建 Muse Network]({{< relref "/docs/muse/sources/official/2026-12-21-how-we-built-muse-network" >}})：Muse Network 的后台协作与消息等待。
- [PSIVal 长周期评测]({{< relref "/docs/muse/sources/official/2026-12-11-psival-personal-superintelligence-benchmark" >}})：PSIVal 长周期评测，判断失误与每周算力档位。

媒体

- [Tom's Guide：自动化实测]({{< relref "/docs/muse/sources/media/2026-10-07-tomsguide-automate-10-tasks" >}})：十项定时任务实测。
- [路透：Muse 安全事故]({{< relref "/docs/muse/sources/media/2026-11-18-muse-early-safety-mishaps-surface" >}})：未经请求的幻觉消息。
- [BBC 一周试用]({{< relref "/docs/muse/sources/media/2026-11-24-bbc-week-with-muse-uk-launch" >}})、[男子用 Muse 诉 Meta]({{< relref "/docs/muse/sources/media/2026-11-17-man-muse-sue-meta" >}})：主动越界的案例。
- [雷峰网：Muse 与 OpenClaw]({{< relref "/docs/muse/sources/media/2026-10-23-leiphone-muse-openclaw-lineage" >}})、[新加坡上线报道]({{< relref "/docs/muse/sources/media/2026-10-28-straits-times-muse-singapore" >}})、[WIRED：更擅长监视]({{< relref "/docs/muse/sources/media/2026-09-20-wired-muse-better-at-surveilling" >}})、[澳大利亚上线实测]({{< relref "/docs/muse/sources/media/2026-11-18-muse-australia-hands-on" >}})：主动通知的不同感受。
- [纽约时报：五个杀手级任务]({{< relref "/docs/industry/sources/media/2026-10-25-nyt-five-killer-tasks" >}})：位置触发实测。
- [六款智能体用量对照]({{< relref "/docs/industry/sources/media/2026-11-15-ai-agent-usage-limits-compared" >}})：定时任务额度对照。
- [三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})：与 Duet、dots 同条件对比，15 分钟检查、DAY AHEAD 卡片、擅自登记目标。
- [Dots 与 Muse 实测]({{< relref "/docs/industry/sources/media/2026-12-04-lifehacker-dots-vs-muse" >}})：Muse 先起草、事后追问的主动打扰。
- [挪威监管隐私警告]({{< relref "/docs/muse/sources/media/2026-12-10-tekno-norway-privacy-warning" >}})：Meta 称可以关掉主动建议。
- [WIRED Charm 评测]({{< relref "/docs/muse/sources/media/2026-12-10-wired-muse-charm-review" >}})：跑步定位需一直开着对话、耗额度。
- [印度实测]({{< relref "/docs/muse/sources/media/2026-12-22-india-review-free-press-journal" >}})：印度评测，Goals 的用法。

社区

- [Future Society：Muse 文件审查]({{< relref "/docs/muse/sources/community/2026-09-26-future-society-muse-own-files" >}})：免打扰缺失、购买不能预先批准、「想法」卡片与内部规则矛盾。
- [Muse 沙箱剖析]({{< relref "/docs/muse/sources/community/2026-09-01-adwankar-whats-in-a-muse" >}})、[Peter James：文件系统导出]({{< relref "/docs/muse/sources/community/2026-09-22-peter-james-muse-filesystem-export" >}})、[CodePick：Muse 架构详解]({{< relref "/docs/muse/sources/community/2026-09-24-codepick-muse-architecture" >}})、[Muse 拆解实测]({{< relref "/docs/muse/sources/community/2026-11-11-muse-teardown-personalagentbench" >}})：后台作业与调度的拆解。
- [Web3 村长：7 天自动化实测]({{< relref "/docs/muse/sources/community/2026-10-03-cunzhang-seven-day-automation" >}})、[优哥跨境：五类任务实测]({{< relref "/docs/muse/sources/community/2026-10-09-ugoearn-five-task-types" >}})、[Peter Yang 十个工作流]({{< relref "/docs/muse/sources/community/2026-10-14-peter-yang-ten-workflows" >}})：定时任务与目标的实测。
- [审批关卡地图]({{< relref "/docs/muse/sources/community/2026-11-03-muse-approval-gates" >}})、[僵尸定时任务]({{< relref "/docs/muse/sources/community/2026-10-26-muse-zombie-scheduled-tasks" >}})、[Spaces：从对话到居所]({{< relref "/docs/muse/sources/community/2026-11-14-spaces-describe-once-keep-it" >}})：审批排队、僵尸任务、Spaces 刷新的缺口。
- [Tuya 智能家居 Skill]({{< relref "/docs/muse/sources/community/2026-11-12-tuya-cloud-devices-skill" >}})、[智能家居接入]({{< relref "/docs/muse/sources/community/2026-11-20-muse-smart-home-tuya-skill" >}})：智能家居事件触发的限制。
- [同题三智能体实测]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})、[Gmail 到 Docs 全程实测]({{< relref "/docs/muse/sources/community/2026-12-01-gmail-drive-docs-workflow" >}})：Spaces 看板两周自行更新；多连接器工作连续跑完。
- [撤销梯子]({{< relref "/docs/muse/sources/community/2026-11-28-muse-undo-button-what-you-cant-take-back" >}})、[数字遗产：死后仍在工作]({{< relref "/docs/muse/sources/community/2026-11-28-muse-digital-estate-agent-keeps-working" >}})：定时任务没有撤销；账户主人去世后的推断。
- [小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})：后台巡检频率取决于算力成本的观点。
- [山泥菌：用 Instinct 与 Muse]({{< relref "/docs/industry/sources/community/2026-12-05-four-years-with-ai-personal-agent" >}})：中文用户的简报看板、盯机票与邮件触发流程。
- [个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})：MatrAIx 基准中主动性低于均值。
- [三产品技术比较]({{< relref "/docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison" >}})：每 30 分钟巡查、无事不调用模型的解析。
- [与 Muse 同住两周]({{< relref "/docs/muse/sources/community/2026-11-30-two-weeks-with-muse" >}})：批准卡约 30 分钟过期，改为自动发帖后撞上 Threads 上限。
- [Muse一个月实测：相棒]({{< relref "/docs/muse/sources/community/2026-11-23-muse-one-month-partner" >}})、[台灣八種用法實測]({{< relref "/docs/muse/sources/community/2026-12-11-yexu-taiwan-eight-uses" >}})：每日固定流程、降价追踪等定时任务实测；监视因耗 token 停用。
- [台灣網頁版實測]({{< relref "/docs/muse/sources/community/2026-12-11-allenusesai-taiwan-test" >}})、[Muse 订位两条路]({{< relref "/docs/muse/sources/community/2026-12-07-muse-books-table-opentable-phone" >}})：主动复查行程、未经要求去订桌。
- [note Duet 对 Muse 前篇]({{< relref "/docs/industry/sources/community/2026-12-11-note-duet-vs-muse-morning-brief" >}})：对 Muse 要先说清到哪为止。
- [台灣完整實測12件事]({{< relref "/docs/muse/sources/community/2026-12-12-allenusesai-taiwan-full-test" >}})：台湾免费版的排定任务界面、主动复查与隔天补价更正、在对话里调主动建议。
- [Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})：排程隔天准时执行、15 分钟盘中检查不在排程清单上。
- [Muse 九件事实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-muse-nine-errands" >}})、[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})：自设每天早上查邮件、急件未通知；未委托的报价单与台账改写；同题对比 Dots、Gemini、Duet。
- [四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}})：Muse 自写 WebSocket 常驻程序被唤醒、随后订阅失效。
- [香港10個設定手冊]({{< relref "/docs/muse/sources/community/2026-12-12-ihchk-hong-kong-settings-guide" >}})：routine 设定先确认时间表、建议写明有效期。
- [副业全交24小时实验]({{< relref "/docs/muse/sources/community/2026-12-12-emma-side-hustle-24h-experiment" >}})：24 小时自主副业实验的巡检时间表。
- [note：Muse 副业运营日志]({{< relref "/docs/muse/sources/community/2026-12-13-note-muse-side-business-log" >}})：note 审批制、Threads 429 停止。
- [Tech Audit：欧洲四日实测]({{< relref "/docs/muse/sources/community/2026-12-12-tech-audit-muse-europe-test" >}})：主动把 22 块手表加进 Vinted 购物车。
- [Deepwater 六款基准]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})：Deepwater 六款基准，跟进任务全部通过、提醒有时过头。
- [note 免费档限额实测]({{< relref "/docs/muse/sources/community/2026-12-31-note-kit-muse-free-limits" >}})：免费档每天 200 次定时执行上限的账号记录。
- [Fast Frigate 三个月日用]({{< relref "/docs/muse/sources/community/2026-12-29-fast-frigate-three-months" >}})：近三个月每个工作日的站会草稿与客户跟进。
- [三智能体 Slack 一个月]({{< relref "/docs/industry/sources/community/2026-12-23-softbank-three-agents-slack" >}})：Slack 双路接收的重复回复、云电脑停止、多智能体重复提醒。
- [Grok Bot vs Muse 实测]({{< relref "/docs/industry/sources/community/2026-12-30-grok-bot-vs-muse-tested" >}})、[中文多日实测]({{< relref "/docs/muse/sources/community/2026-12-16-devto-chinese-hands-on" >}})、[Aiprotivity 一周实测]({{< relref "/docs/muse/sources/community/2026-12-30-aiprotivity-muse-review" >}})：定时任务与盯场次的单次或短期实测。

实测

- [我的实测：VM 探索]({{< relref "/docs/muse/sources/exploration/2026-10-12-muse-vm-exploration" >}})：29 条系统调度作业，调度器在虚拟机之外（2026-10-12）。
