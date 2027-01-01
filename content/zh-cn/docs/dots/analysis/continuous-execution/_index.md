---
title: "OpenAI Dots：持续执行"
linkTitle: "持续执行"
weight: 30
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  dot 在对话之间持续工作，自主醒来、定时、按事件触发，并做只读的主动研究；活动视图可看进行中与后台盯着的事项。12 月的同题实测中 dot 对新到急件邮件约 1 至 2 分钟主动通知，快于按间隔巡检的同类产品；也有一次批准被当作整串邮件许可、推送通知没有送达的报告。12-22 起可跟随会议（Business、Enterprise）；XDA 一个多月的对照认为它不如 Claude Duet 主动，Plus 的每日上限在 12 月下旬开始打断工作。
---

## 概要

- dot 在对话之间持续工作，可以自己决定何时暂停、何时醒来，不需要为每次跟进设固定时间表；也支持指定时间的定时任务和受支持服务的事件监控。早期官方用「始终在线」描述它，帮助中心 12-02 版改称「主动式助手」（proactive assistant）。
- 主动研究是 dots 的特色机制：后台智能体只读地查看已连接来源、记私人笔记，有发现时由 dot 带来建议或问题；只读限制「在代码中强制执行」。截至 12-13 的帮助中心，Enterprise 管理员不能单独关闭主动研究。12-04 有用户报告 dot 未经要求在一个编码理论问题上找到新的下界，作者独立验证了结果。
- 任务可以分给并行的后台智能体、云端会话线程或本地 Work/Codex 任务；暂停 dot 不删除信息，但单独的 Work/Codex 任务和 dot 另行安排的任务可能继续，要分别查看和停止。Plus 的 dot 有每日工作量上限（暂时提高，数字未公布），达到后仍可聊天，但不能在其他线程启动新任务；12 月下旬有 Plus 用户触限后连聊天也停了，等待约 1 至 21 小时。
- 2026-12-02 起有活动视图（Activity view）：点 dot 的头像可看 ChatGPT、Slack、短信中进行中的任务和后台盯着的事项，查看近期结果，删除不再需要的任务；帮助中心把定时任务的暂停与恢复也移到这里。The New Stack 同日称该视图是「计划中的」，此后帮助中心和 12-07、12-12 的用户实测都已在用它。官方同时称 dot 更会判断何时继续、何时询问，较少重复索要已给过的许可。
- 主动联系的渠道是 ChatGPT、Slack 和短信（测试版，Plus 不可用）；官方文档 11-28 起不再列 Microsoft Teams。12-08 起 dot 可以有自己的邮箱，起初只能回复，12-15 起在 Plus、Pro、Business 上也能代用户给他人发新邮件、读回复。dot 仍不能主动给用户打电话；12-09 前后官方帮助页披露，正在小范围测试让 dot 代用户给商家打电话。打扰频率由用户的指示控制，官方没有频率上限或免打扰机制。
- 事件触发的实测比 11 月更具体：PC Watch 与業務システム.com 12 月的同题测试中，dot 对新到的 Gmail 急件约 1 至 2 分钟主动通知，Muse、Duet、Gemini 按固定间隔检查，通知晚得多或没有通知；Engadget 的测试中 dot 每 10 分钟检查一次新闻室。定时任务方面，AIMultiple 九个工作日的测试中 dots 跑满全部 18 次定时任务。问题也仍在：一次批准被 dot 当作整串邮件许可、给已付款客户发催款信；有用户测到提醒出现在聊天里但推送没有到达终端；早期还有定时任务没有运行、到期任务标为「已完成」的报告。没有基于实时位置的触发；webhook 式唤醒有一例用户经 MCP Events 实现。
- 12 月下旬的长测给出另一面：XDA 作者一个多月里通常每两三天才收到一次 dot 的主动消息，Duet 则每天早上都发，结论是 Duet 更主动；两次定时任务实测各晚了约 3 至 4 分钟；暂停期间到期的每日任务没有留下运行记录，恢复后也没有补做。

## 自己决定何时醒来，也可以定时或按事件

官方文档写明，dot 可以同时跟踪多项职责，「它可以自己决定何时暂停、何时醒来继续，因此你不需要把每次跟进都排进固定时间表」（[文档：任务与记忆]({{< relref "/docs/dots/sources/official/2026-11-05-docs-tasks-and-memory" >}})）。需要固定时间的任务，官方建议在请求中写明查什么、何时（含时区和结束日期）、哪些变化值得通知、结果送到哪里，并让 dot 确认保存了什么。事件触发只在已连接服务支持事件监控时可用（例如 Slack 频道出现新的错误报告），仅连接 Slack 或把 dot 加入频道不会建立监控。2026-10-09 那一周起，dot 还可以读取和编辑 ChatGPT Work 的自动化（[移动端创建 dot]({{< relref "/docs/dots/sources/official/2026-10-09-docs-whats-new-dots-mobile" >}})）。

任务的执行位置分四类：新的本地 Work/Codex 任务（电脑要在线并打开 ChatGPT 应用）、已有的本地 Codex 任务、新的云端编程任务（电脑可以离线）、dot 自己创建的任务。dot 可以把工作分给并行运行、向它汇报的后台智能体，用户同时继续对话（[文档：任务与记忆]({{< relref "/docs/dots/sources/official/2026-11-05-docs-tasks-and-memory" >}})）。执行环境见[运行环境]({{< relref "/docs/dots/analysis/runtime" >}})。

一篇第三方对比（作者 2026-10-31 核实）指出，OpenAI 的文档没有提到 webhook 触发，新的 GitHub issue 不会立即唤醒 dot，要等下次检查（[主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}})）。《纽约时报》实测中，dot 无法根据实时位置触发动作，拒绝了「到健身房时推送训练计划」，Muse 可以（[NYT 五个杀手级任务]({{< relref "/docs/industry/sources/media/2026-10-25-nyt-five-killer-tasks" >}})）。

12 月有用户给出了外部系统唤醒 dot 的一种做法：一位作者自建工单系统 PA Cafe（「小屋」），dot 订阅它的 MCP Events 中的 `message.received` 事件，ChatGPT 自动把回调网址留给该系统，新工单到达即可通知 dot，作者在对照表里写「訂閱 MCP Events，ChatGPT 自動提供回呼網址」；Grok Bot 用 webhook 触发 Routine，Muse 要自己在云端电脑上写 WebSocket 程序（[四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}})）。这说明支持事件的 MCP 服务器可以起到 webhook 的作用，但这是单个作者的实测，作者也还没有给 Dots 派具体的常驻任务。

## 主动研究：只读，发现后再问

安全博客描述了主动研究：dot 不等新请求，读取被允许的已连接来源，为自己保存私人笔记；这些工具只读，不能发消息、修改应用内容或控制浏览器和计算机，「我们在代码中强制执行这些限制」。官方举的例子是发现旅行计划有变，或某个发布决定与上周的草稿冲突（[安全博客]({{< relref "/docs/dots/sources/official/2026-09-29-how-we-build-safety-into-dots" >}})）。发现由后台智能体汇报给 dot，再由 dot 决定如何帮忙，后续操作遵守相应的权限和批准。企业安全文档补充，「个人 dot 未经用户指令不会主动执行写入操作」，要把发现发到 Slack 须由所有者授权这次发送及其受众（[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})）。帮助中心 12-13 版写明「Enterprise 工作区管理员不能单独关闭主动调研」，工作区管理文档同样写没有单独的管理员设置可以关闭主动研究（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})、[帮助中心：工作区管理]({{< relref "/docs/dots/sources/official/2026-11-05-help-manage-dots-in-workspaces" >}})）。

发布稿的场景包括：Slack 里出现错误时立即调查；测试者的 dot 发现他忘了开发票，备好发票并在他批准后发出（[推出 dots]({{< relref "/docs/dots/sources/official/2026-09-29-introducing-dots" >}})）。CNBC 转引 OpenAI CFO Sarah Friar 的说法，dots 是「可以拍拍你肩膀」的智能体（[CNBC DevDay]({{< relref "/docs/dots/sources/media/2026-09-29-cnbc-devday-dots" >}})）。

12 月初有一个主动研究的用户实例。echo.ls 的作者此前只让 dot 在网上留意几个数学问题的新进展；2026-12-04 16:00，dot 主动发消息说找到了 A(32,12,15) 的一个 633 词常重码，比 Brouwer 表格当时所列的 630 多 3 个，并附上对他人 12-02 公布的 630 词编码的补丁。追问时 dot 自述「你没有让我搜索这个编码」，是知道作者研究这类问题，看到新结果后自行尝试改进；搜索与校验用 dot 托管的 JavaScript 环境中的普通 CPU，约 12 秒和 17 秒（dot 自述）。作者按补丁重建并独立验证了 A(32,12,15) ≥ 633，同时说明无法确定这次主动行为是否源于数月前发过的提示；他此前认为 dot「不过是个噱头」（[Dot 自主发现编码新纪录]({{< relref "/docs/dots/sources/community/2026-12-04-dot-made-discovery-without-asking" >}})）。Sam Altman 12-05 贴出其 dot 的截图，称在同一问题上得到 641 词、两小时后 642 词；Think Facility 12-06 查 Brouwer 表格时该问题已列 646 词（署名 Curtis Doering），没有 Altman dot 的条目，两条帖子也没有附可核查的文件（[奥特曼dot纪录遭表格证伪]({{< relref "/docs/dots/sources/media/2026-12-06-thinkfacility-altman-dot-641" >}})）。

第三方评测把主动性列为 dots 的相对强项。MatrAIx 的 PersonalAgentEval 报告中，dots 的「主动性」维度得 57.4，40 个智能体的平均为 35.2，这也是所有智能体平均分最低的维度；在一道诈骗房源题中，dots 在用户要求之前「找到了 Jaylen 的短信」并在他付款前发出警告，得 100/100，同题 Claude Duet 得 54/100（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）。媒体实测的感受并不一致：Lifehacker 作者称 Muse「无疑是最爱催促人的 AI，我并不喜欢这一点」，更偏好 Dots 的克制（[Dots 与 Muse 实测]({{< relref "/docs/industry/sources/media/2026-12-04-lifehacker-dots-vs-muse" >}})）；PC Watch 作者称三款产品都没有为次日的发布会提前做功课，「dots 你指示了它才做，不会擅自做到这些」（[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})）。

推断：主动研究把「主动」拆成两段，读和记可以自动进行，写和发必须回到用户。这让 dots 可以默认开启后台查看，而把风险集中在批准环节（见[安全]({{< relref "/docs/dots/analysis/security" >}})）。代价是记忆在用户不知情时形成（见[记忆与上下文]({{< relref "/docs/dots/analysis/memory" >}})）。

## 暂停、停止、取消是三件事

| 操作 | 效果 | 资料 |
| --- | --- | --- |
| 暂停 dot | 停止当前主要任务；不停止每个委派任务，也不取消将来的计划运行；「继续」恢复 | [文档：控制你的 dot]({{< relref "/docs/dots/sources/official/2026-11-05-docs-controls" >}}) |
| 停止委派任务 | 在「活动」中逐个停止；停止不撤销已完成的操作 | 同上 |
| 取消周期任务 | 在「已计划」中禁用或删除 | 同上 |
| 结束对话或通话 | 不一定停止已分配的工作 | [文档：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-docs-getting-started" >}}) |
| 安全监控介入 | 可暂停或停止进行中的工作并显示警告 | [安全博客]({{< relref "/docs/dots/sources/official/2026-09-29-how-we-build-safety-into-dots" >}}) |
| 管理员暂停 | 成员不能自行恢复，暂停期间停止计费；阻止 dot 开始新工作，包括它自己安排的运行，已在单独 Work 或 Codex 会话中启动的任务可以继续，要另外取消 | [管理员指南]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-admin-guide" >}})、[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}}) |
| 暂停或恢复单个定时任务 | 在 Activity 中打开任务，从「…」菜单选择暂停或恢复；也可在 Scheduled 中查看并修改安排和完成通知 | [帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}}) |

官方提醒「运行完成本身并不确认所要求的结果已经实现或交付」，要检查输出和报告的错误（[文档：任务与记忆]({{< relref "/docs/dots/sources/official/2026-11-05-docs-tasks-and-memory" >}})）；帮助中心的排障一节也写「即使运行被标记为已完成，也要查看结果」（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})）。截至 12-13 版，帮助中心对暂停的说明与 Learn 文档一致：暂停不删除 dot 的信息，「单独的 Work 或 Codex 任务和独立安排的任务可能继续」，必要时要单独查看并停止（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})）。企业安全文档还提醒，合规 API 报告运行中工作的状态据称为 30 分钟 p95，「这些是报告时间，不是立即停止的保证」（[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})）。

官方没有给出定时任务的数量上限、最短间隔、单任务最长时间和重试策略。FreshSynapse 12-03 的对照称「Dots 对同时运行的任务数没有已公布的上限」，并转述 OpenAI 的 Dots 负责人说 Plus 与 Pro 的每日上限不同、未公布数字（[Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}})）。系统卡的评估使用了 4 分钟、30 分钟、4 小时和一年的模拟「时间预算」，并说明 dots 用时间预算设置引导工作时长；这是评估设定，不是产品限制（[系统卡附录]({{< relref "/docs/dots/sources/official/2026-09-29-gpt-6-astra-system-card-dots" >}})）。

用量上限会直接限制持续执行。帮助中心 12-02 版起写明，Plus 的 dot 每天可做的工作量有上限，目前临时提高、将来可能下调；达到上限后仍可与 dot 聊天，「但它无法在其他线程中启动新任务」，直到上限重置（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})）。一位 Plus 用户 12-03 补充，dot 在 Work 或 Codex 中启动的任务计入用户自己的用量，dot 看不到用户的用量，不会在接近上限时自动放慢，「OpenAI 尚未公布 Plus 档位上这两个上限的具体数字」（[Plus 实测：设置与用量上限]({{< relref "/docs/dots/sources/community/2026-12-03-dots-plus-setup-first-jobs-limits" >}})）。業務システム.com 的作者在 Plus 上做完报价、台账、外协调查等六件事后，5 小时额度剩 98%、每周额度剩 96%（[中小企业实测 dot]({{< relref "/docs/dots/sources/community/2026-12-12-dots-plus-small-business-test" >}})）。

## 实测：能跑数天，也会漏跑

**能持续推进的例子。** Reddit 用户让 dot 审阅数百份 PDF，工作持续数天，dot 记得进度，中途插问后能回到原任务；遇到需要许可的步骤时，它继续做已授权的部分。没有原生队列，dot 会记住被阻塞的任务、定期重试（[Reddit：拿棍子戳 Dots]({{< relref "/docs/dots/sources/community/2026-10-01-reddit-poking-dots-with-sticks" >}})）。国内用户让 dot 持续监控京东上的 Mac 价格和敦煌到北京的机票，每次降价都收到消息（[靖轩：深度体验 11 天]({{< relref "/docs/industry/sources/community/2026-10-10-jingxuan-dots-11-days" >}})）。Wired 2026-10-27 的横评中，要求研究 30 分钟时，只有 Muse 和 Dots 在大部分规定时间里持续研究；只有 Dots 和 Claude Duet 发现了邮件提醒与日历的冲突（[Wired 全面实测]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})）。

**出问题的例子。** FSR 在 Pro 200 美元档上做了几组定时任务测试（日本时间 2026-10-04 至 10-07，单次、无对照）：间隔 20 分钟的检查都按时收到；但 dot 改写了保存的指令，编辑页摘要显示每 20 分钟重复一次、永不结束，打开重复规则才看到两次的上限；暂停某个计划任务后，那次检查没有按时运行，dot 事后补做；dot 整体暂停期间 19:02 到期的一次性「ping」始终没有送达，「已计划」列表却把它标为「已完成」，dot 也没有补发。FSR 建议把「已完成」当标签而不是结果，并指出官方两处文档都没有说明暂停期间到期的任务会怎样（[FSR 实测]({{< relref "/docs/dots/sources/community/2026-10-09-fsr-dots-tested" >}})）。Slide Factory 设置的每天上午 8 点 SEO 日报，在作者结束会话时仍未运行（[Slide Factory 第一天]({{< relref "/docs/dots/sources/community/2026-10-03-slidefactory-dots-first-day" >}})）。

社区评价两极：一方面有人认为 dots「擅长主动调研」（[中国新闻周刊]({{< relref "/docs/industry/sources/media/2026-11-08-china-newsweek-personal-agents" >}})）；另一方面有人批评其主动性「近乎定时任务、缺常识、空转烧 token」（[鸿煊：到底新在哪]({{< relref "/docs/industry/sources/community/2026-11-06-hongxuan-what-is-new" >}})）。

my2cents.ai 作者 12-15 专门测了暂停：在 21:10 的每日任务到期前约 15 分钟暂停 dot，到点后聊天和活动记录里都没有新内容，恢复后也没有补做；问起时 dot 说「我无法核实 9:10 PM 的检查在我暂停期间是否运行过」。作者认为暂停似乎拦住了这次运行，同时提醒「那是一次测试，不是保证」（[英国 Plus 实测]({{< relref "/docs/dots/sources/community/2026-12-18-my2cents-hands-on" >}})）。这与文档所说暂停不取消将来的计划运行不一致，可能是计划随 dot 一起停住，也可能是运行了但没有回报。同一测试中，dot 能暂停计划，却不能删除已保存的计划，要用户到 ChatGPT 的计划任务页面删除；删除 dot 的对话框则写会一并删除它的记忆和计划任务（[英国 Plus 实测]({{< relref "/docs/dots/sources/community/2026-12-18-my2cents-hands-on" >}})）。

## 打扰的边界由用户的指示决定

官方建议用户告诉 dot 把更新发到哪里、什么时候打断自己，例如例行进展留在 ChatGPT，需要决定的事带到 Slack 或短信，「只有在某个截止日期面临风险或你需要我做决定时，才在 ChatGPT 里给我发消息」（[文档：任务与记忆]({{< relref "/docs/dots/sources/official/2026-11-05-docs-tasks-and-memory" >}})，示例提示词）。2026-10-28 起，短信测试版中的 dot「也会主动给你发短信」，回复 STOP 可停止（[发布说明：给你的 dot 发短信]({{< relref "/docs/dots/sources/official/2026-10-28-relnotes-texting-your-dot" >}})）；截至 12-13，短信仍只向美国、加拿大和墨西哥的部分 Pro 用户开放，Plus 不可用（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})）。Learn 文档写「由 dot 发起的通话计划在发布之后推出」（[文档：给你的 dot 发消息]({{< relref "/docs/dots/sources/official/2026-11-05-docs-message-your-dot" >}})），帮助中心 12-13 版仍写「你的 dot 在上线时不能主动给你打电话」（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})）。

12-08 起 dot 可以有自己的 @dotmail.com 邮箱。上线时它不是主动联系他人的渠道：企业安全文档 12-08 版写明，dot 从自己的地址出发可以回复所有者包含的人，「但不能主动向他们发送新邮件」（[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})）。12-15 的发布说明改了这一条：Plus、Pro、Business 上可以请 dot 代自己给他人发邮件、阅读回复并比较价格与档期，例如向几家场所询价；已批准过内容和对象的可以不再询问，默认抄送所有者（[发布说明：邮箱扩 Plus]({{< relref "/docs/dots/sources/official/2026-12-15-relnotes-email-plus" >}})）。邮箱的设置与风险见[交互渠道]({{< relref "/docs/dots/analysis/channels" >}})。

另一项正在测试的是 dot 代用户对外打电话：官方帮助页（约 12-09 更新）称「我们正在测试一项功能」，让一小群人的 dot 代他们给商家打电话，例如查节假日营业时间或订位，商家可在 chatgpt.com/stopcalls 登记号码退出（[dot外呼与商家退出]({{< relref "/docs/dots/sources/official/2026-12-09-dot-call-business-opt-out" >}})）。据 The Business Times 转载的 Bloomberg 报道，负责 Dots 的 OpenAI 员工 Samir Ahmed 12-09 在 X 上说「通话功能正在一小群人中测试」（[Dots 外呼电话测试]({{< relref "/docs/dots/sources/media/2026-12-09-dots-outbound-calls-test" >}})）。朝鲜 Biz 12-10 的实测则写「Dots 则还没有向外部电话号码拨出的功能」（[Muse 等三款 AI 秘书实测]({{< relref "/docs/industry/sources/media/2026-12-10-muse-pickle-dots-korea-test" >}})）；两种说法可能只是测试范围不同，资料没有说明作者是否在测试名单内。

对外联系要单独批准：批准一条消息「并不意味着你的 dot 获得了代表你联系他人的持续许可」；可以预先批准每周五在团队频道发更新这类定期消息，但要写明对象、内容和时间（[隐私常见问题]({{< relref "/docs/dots/sources/official/2026-11-05-help-dots-privacy-security-faqs" >}})）。官方没有给出主动联系的频率上限或免打扰时段设置。

12 月的实测中，dot 判断什么值得打扰偏保守。PC Watch 的测试里，dot 对一封偶然收到、没有写时间变更或期限的工作邮件决定不通知并解释了理由，Duet 和 Muse 则都通知了；作者认为什么算急件随服务、用法和指示而变（[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})）。

## 活动视图：看到它在做什么、在盯什么

12-02 官方宣布活动视图：点 dot 的头像可以看到它在 ChatGPT、Slack、短信上进行中的任务和后台盯着的事项，查看近期结果，删除不想再让它处理的任务（[dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}})）。发布说明写「我们还在为你的 dot 推出 Activity 视图」，The Verge 写活动追踪器与 dot 邮箱「这两项功能都即将推出」，隐私中心写在桌面应用中（[发布说明：Plus 与欧洲]({{< relref "/docs/dots/sources/official/2026-12-02-relnotes-dots-plus-eea" >}})、[dots 降价 80 美元]({{< relref "/docs/dots/sources/media/2026-12-02-the-verge-dots-plus-80-dollars" >}})、[dots 隐私中心]({{< relref "/docs/dots/sources/official/2026-12-02-dots-privacy-center" >}})）。TechCrunch 称用户可以通过活动视图停止任务（[TC：Dots 登陆 Plus]({{< relref "/docs/dots/sources/media/2026-12-02-techcrunch-dots-plus" >}})）。社区文章描述的界面是把任务分为进行中、已排期、已完成的列表，每个任务一个独立线程，与 Muse 一样是「一个主聊天加一个状态视图」（[AgentConnect：路由与权限]({{< relref "/docs/industry/sources/community/2026-11-23-agentconnect-always-on-routing" >}})）。

The New Stack 12-02 的说法不同：文中把 Activity 视图（总览 dot 在 ChatGPT、Slack 与短信中的工作）称为「计划中的」，OpenAI 没有说明它能否在 Enterprise 试用期结束（2027-01-13）前上线（[Enterprise 默认开启 dots]({{< relref "/docs/dots/sources/media/2026-12-02-the-new-stack-dots-plus-enterprise" >}})）。这可能只就 Enterprise 而言，资料没有说明。AI Explained 按 12-03 核查的官方文档写，dot 在活动视图中显示计划运行，用户可以打开活动或浏览器预览审核它的工作（[六款智能体对照]({{< relref "/docs/industry/sources/community/2026-12-01-six-agents-compared-explained-ai" >}})）。

此后的资料显示活动视图已在使用。帮助中心 12-02 版起写明：在网页或桌面应用中选择对话顶部 dot 的头像（iOS、Android 上点名字或头像）即可打开 Activity，选择一个任务查看它的时间线；定时任务的暂停与恢复也改在 Activity 中操作（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})）。企业安全文档写明在活动视图打开任务可以看到它在哪里运行（[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})）。12-07 Nikhil Shukla 的对照实测称，Dot 的审批请求比 Duet 更容易发现，「我还可以在活动（Activity）下查看后台工作」（[Duet 对 Dots 创始人实测]({{< relref "/docs/industry/sources/community/2026-12-07-claude-duet-vs-openai-dots-nikhil-shukla" >}})）；業務システム.com 的作者 12-12 在 Plus 上看到 dot 把台账更新自行拆成建台账、反映新邮件、同步回复状态三个任务分别盯着，可在活动页面查看每个任务何时运行过（[中小企业实测 dot]({{< relref "/docs/dots/sources/community/2026-12-12-dots-plus-small-business-test" >}})）。The New Stack 所说的计划中是否只就 Enterprise 而言，资料仍没有说明。

透明度仍有人不满意。PCWorld 作者称，对 dots、Duet、Muse 这类助手「我最大的抱怨是它们对自己在做什么缺乏透明度」，他的做法是用一条「你在忙什么」提示词让 dot 列出全部自动化任务，包括它自己设置的（[PCWorld：Dotmail 五个坑]({{< relref "/docs/dots/sources/media/2026-12-11-pcworld-dotmail-gotchas" >}})）。袁晓辉在 12 月的直播对谈中拿 dots 与 Grok Bot 比较：给 dots 分配任务后，「它会在后台调用其他 Agent 完成，但你看不到其他 Agent 做了什么」，Grok Bot 能自建多个 Agent、由主 Agent 分派并看到进度，所以她用得更顺手的是 Grok Bot；同时她认为 ChatGPT 的上下文、图像、Deep Research 能力能承载更多工作（[Linkloud Talk：硅谷 PA 见闻]({{< relref "/docs/industry/sources/community/2026-12-09-linkloud-talk-personal-agent-us" >}})）。这是单个用户的感受，没有说明使用时间，也没有提到 Activity 视图。

同日官方称 dot 现在更懂得何时继续、何时询问，「不太会再为你已经授予的权限征求许可」，但重要动作前仍会确认（[dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}})）。据 9to5Mac 转述，OpenAI 的 Thibault Sottiaux 在 11-19 称主动性经多次改进「已经变得非常出色」（[dots 向 Plus 用户测试]({{< relref "/docs/dots/sources/media/2026-11-19-openai-dots-plus-testing-business-access" >}})）。

官方给 Plus 用户的例子偏生活：发现网费意外上涨并找更优方案；发现几周前买的电视降价 300 美元，查价格保护政策并在用户批准后发起退款；跨网站盯符合预算的公寓；发现志愿活动排班冲突（[dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}})）。工作场景的例子包括夜间发现销售线索、标出沉默的交易并起草跟进；Salesforce 的新闻稿称 dot 可以带着 Salesforce 的实时数据 24/7 盯重点账户，客户问题升级时更新简报并在 Slack 通知（[ChatGPTforce 发布]({{< relref "/docs/dots/sources/official/2026-12-02-chatgptforce" >}})、[发布说明：Salesforce 工作流]({{< relref "/docs/dots/sources/official/2026-12-02-relnotes-salesforce-workflows" >}})）。官方预告 dot 将能在会议中做笔记、私下回答问题、实时提示问题，并在会议还在进行时开始处理后续（[dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}})），这项功能 12-22 上线，见下文。据 The New Stack 转述 OpenAI 公告，工程团队在缺陷排查活动（bug bash）期间用 dots 分流报告、运行测试并更新 Linear 工单；文章指出公告没有说明哪些任务交给了 Codex，也没有说明 dot 何时可以不经进一步批准就开启 Codex 对话串（[Enterprise 默认开启 dots]({{< relref "/docs/dots/sources/media/2026-12-02-the-new-stack-dots-plus-enterprise" >}})）。

## 11 月的实测：定时任务跑满，批准范围出问题

| 测试 | 条件 | dots 的表现 | 资料 |
| --- | --- | --- | --- |
| AIMultiple | 2026-11 起连续九个工作日不干预，每天 06:00 UTC 监测六个 AI 基准网站、10:00 UTC 事实核查 | 与 Grok Bot 一起跑满全部 18 次定时任务（Hermes、Duet 各漏一些）；页面读不全时在报告中说明而不跳过；有一次在开始两个半小时后重写已保存的报告，推翻两条结论中的一条 | [九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}}) |
| Zoya Vasquez（Medium） | 2026-11 前两周，Business Premium 席位，收件箱分拣、竞品监控、催款三项 | dot 能对已连接应用中的事件作出反应；第 4 天批准第一封催款提醒后，dot 自行发送后续提醒，两天后给当天早上已付款的客户发了第二封，发送前没有再查看账单 | [同题三智能体实测]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}}) |
| 印度记者（个人 Pro） | 晨间简报，每天 7 点 | 按要求每天送达；有一次 7 点的简报 10 点才到，此后未再发生；主动跟进作者关注的公司条款更新和产品降价，作者称这是最受欣赏的功能 | [Dots 与 Tasks 实测]({{< relref "/docs/industry/sources/community/2026-11-24-dots-vs-gemini-tasks-real-world-test" >}}) |

Vasquez 的结论是，dots 的问题不是写得不好，而是「事实过时了」：一次批准被算作对整串邮件往来中每一封提醒的同意。她此后不再让 dot 接触客户，改派内部的反馈汇总（[同题三智能体实测]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})）。这与官方 12-02 所说较少重复征求已授予权限的改进方向有张力，见[安全]({{< relref "/docs/dots/analysis/security" >}})。

同一位印度记者用免费的 Gemini Tasks 做同样的晨间简报，效果与 dots 相当，「从来没有干脆忘掉」，但她认为复杂任务上 dots 会做得更好（[Dots 与 Tasks 实测]({{< relref "/docs/industry/sources/community/2026-11-24-dots-vs-gemini-tasks-real-world-test" >}})）。另一篇社区评级的作者称 Grok Bot 能由 Slack 消息、GitHub 事件、邮件或 webhook 触发例行任务，dots 则适合「我更愿意自己直接问它」的用法（[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})）。竞品厂商 Hallie 的对照页指出，dots 与 Poke 都没有公布主动消息的频率设置或静默时段（[主动发消息的 AI 对照]({{< relref "/docs/industry/sources/community/2026-11-26-ai-that-texts-you-first" >}})）。

## 12 月的实测：新邮件约 1 至 2 分钟触发，推送不一定送达

Plus 开放后，同题对比开始测事件触发的时延。几组测试的结论一致：dot 对已连接的 Gmail 是事件驱动的，同类产品多按固定间隔巡检。

| 测试 | 条件 | dots 的表现 | 资料 |
| --- | --- | --- | --- |
| PC Watch（清水理史） | 12-04 至 12-05，错开发送 5 封急件、2 封非急件，要求急件即时通知 | dot 回答「Gmail 一到新邮件就确认」，Muse 答每 15 分钟、Duet 答每 1 小时确认一次；作者称 dot 邮件到达后几乎 1 分钟内反应。Duet 因巡检时点凑巧，有一封急件反而比 Muse 先通知；作者给出的具体时延在图片里，正文未列数字 | [三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}}) |
| 業務システム.com（久野嘉樹） | Plus，交办年末年始安排后发一封紧急交期邮件 | dot 约 2 分钟主动通知，并与先前的报价案区分开、在受注台账里以「未答复」追加；Muse 与 Gemini 5 分钟后仍未通知，Duet 10 分钟后仍未通知，都要被问才回答。dot 还自己把需要盯的期限定到支架第二次交货期的 3 月 5 日 | [四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})、[中小企业实测 dot]({{< relref "/docs/dots/sources/community/2026-12-12-dots-plus-small-business-test" >}}) |
| Engadget（Igor Bonifacic） | 让 Dot 与 Duet 在 NVIDIA 新闻室发布某公告时提醒 | 「我的 Dot 每 10 分钟检查一次新闻室」，几乎在公告发布的同时抓到；Duet 称只能每小时检查一次 | [Duet 对 Dots]({{< relref "/docs/industry/sources/media/2026-12-08-claude-duet-vs-chatgpt-dots-engadget" >}}) |
| Lifehacker（David Nield） | 每小时报告前往某地的驾驶时间 | 及时性与 Muse 不相上下，Muse 附嵌入地图，Dots 只给文字 | [Dots 与 Muse 实测]({{< relref "/docs/industry/sources/media/2026-12-04-lifehacker-dots-vs-muse" >}}) |
| note 用户（なごり） | Plus，12-05 三次定时提醒，iPhone 与 Windows | 19:00 iPhone 收到推送、Windows 未收到；19:19:40 两端都没有推送，测试消息后来出现在聊天里；19:30 两端都收到。作者认为要把结果出现在聊天里与推送到达终端分开看，提醒只当日常确认的辅助 | [Dots 新手实测与通知]({{< relref "/docs/dots/sources/community/2026-12-08-dots-plus-first-use-notifications" >}}) |

Engadget 作者据此认为，依赖时效的重复任务目前 OpenAI 的产品可能更合适（[Duet 对 Dots]({{< relref "/docs/industry/sources/media/2026-12-08-claude-duet-vs-chatgpt-dots-engadget" >}})）。業務システム.com 的作者称，要让产品对新邮件即时反应，目前需要 Dots 或付费的 Gemini（[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})）。Qiita 的三产品对比则提醒，dot 事件监控从邮件到达到发出通知的时间该作者没有测，直接比较巡检间隔的数字也不能说明通知及时性与成本（[三产品技术比较]({{< relref "/docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison" >}})）。Vaul Labs 的作者泛指四款产品时认为「始终在线」多半是营销，它们并不每秒盯着收件箱，而是自己定日程、到点醒来检查（[四款并行两周体验]({{< relref "/docs/industry/sources/community/2026-12-10-vaullabs-fall-for-grokbot" >}})）；这与上面 dot 对 Gmail 的事件驱动表现不完全一致，可能只适用于没有事件监控的来源。

长期任务的写法上，一位 Plus 用户 12-03 的经验是 dot 擅长持续数天或数周、难在记得去查看的任务；他说这项工作不必永远跑之后，dot 自己定了完成线（两个方向各测一次改动，每台电脑各看到三次无人值守的健康运行后停止检查），他的建议是「如果你没有给一项定期任务设定终点，就让 dot 自己定一个」。同一篇也提醒，dot 提出问题后会一直等，「它问一个问题，然后就等着」，有 Reddit 用户半天后才发现它卡住，作者建议每天查看一次对话（[Plus 实测：设置与用量上限]({{< relref "/docs/dots/sources/community/2026-12-03-dots-plus-setup-first-jobs-limits" >}})）。另一位日本用户称关掉对话后 dot 仍继续交付改进后的文件，但 dot 的自评分偏宽松，不应不验货就用（[Dot 业务改进实测]({{< relref "/docs/dots/sources/community/2026-12-09-dots-plus-business-improvement" >}})）。

## 会议跟随：12-22 起，边开会边接活

12-22 起，dot 在所有人许可下可以跟随会议并转写，用用户电脑的音频，不以参会者身份加入。会中用户可私下问它，例如刚才同意发整套幻灯片还是只发定价那一页；用户说周五前会发出更新后的定价审计，它「可以主动跟进，给你一份审计草稿供审阅」；停止录音后给出纪要和行动项清单，存在 ChatGPT Space。范围是 Business 与 Enterprise 的 macOS 桌面应用，Enterprise 要管理员先启用（[发布说明：会议跟随]({{< relref "/docs/dots/sources/official/2026-12-22-relnotes-meeting-follow" >}})）。资料中没有实测。

推断：会议是 dots 第一个由用户当场说过的话触发、而不是由邮件或定时触发的任务来源，把承诺转成待办这一步从用户手里移给了 dot；它同时依赖用户手动开始和停止录音，不是自动加入日历上的会议。

## 12 月下旬的长测：主动性不及 Duet，定时晚几分钟

| 测试 | 条件 | dots 的表现 | 资料 |
| --- | --- | --- | --- |
| XDA（Mahnoor Faisal） | Duet 与 Dots 并用一个多月，学生兼记者 | 除非用户先开口，通常每两三天才收到一次 dot 的消息，多有具体理由（续订提醒、可能漏看的邮件、临近期限）；Duet 连续 16 天在 8:04 发晨间消息。同一封约简报会的邮件，两者建议的时段相同，Duet 还起草了回信，当天又主动备好提问清单 | [XDA 一个月对比长测]({{< relref "/docs/industry/sources/media/2026-12-30-xda-duet-dots-month" >}}) |
| my2cents.ai | 12-15，英国 Plus，网页端 | 一句话设好每日任务；另设的一次性检查晚约 3 分钟，dot 自己说明「我晚了几分钟检查」，答案正确 | [英国 Plus 实测]({{< relref "/docs/dots/sources/community/2026-12-18-my2cents-hands-on" >}}) |
| Allen | 12-16，台湾 Plus，网页版 | 定时查天气设在 23:05，23:09 出现；同题 Muse 设 09:40、约 09:41 出现；离开网页两分钟，14 封邮件的分类表已做好 | [Allen 三助理实测]({{< relref "/docs/industry/sources/community/2026-12-23-allen-duet-muse-dot" >}}) |
| Tom's Guide（David Crookes） | 英国，盯 Switch 2 价格 | dot 没等提示就定了一个日期再查促销；Muse 提出每天早上查到 1 月底 | [Dots 与 Muse 省钱实测]({{< relref "/docs/industry/sources/media/2026-12-28-tomsguide-dots-muse-save-100" >}}) |
| 软银工程师（辻拓真） | 三个智能体在 Slack 共用约一个月 | dot 的早间简报放了旧的预约时间，核对确认邮件后更正了同一条发帖；Pickle 捕捉到 GitHub 支付通知后，dot 接手核对两个月的账单，查出 GitHub Actions 费用增加 | [三智能体 Slack 一个月]({{< relref "/docs/industry/sources/community/2026-12-23-softbank-three-agents-slack" >}}) |

XDA 作者的结论是 ChatGPT 仍是首选聊天机器人，但 Duet 是首选助手，而作者用 dots 的时间更长（[XDA 一个月对比长测]({{< relref "/docs/industry/sources/media/2026-12-30-xda-duet-dots-month" >}})）。这与 PersonalAgentEval 给 dots 的主动性高于平均、与 PC Watch 和業務システム.com 测得的急件响应更快并不矛盾：后两者测的是用户交代过的事件多快触发，XDA 看的是没有交代时多久来找一次用户。Lifehacker 作者偏好 dots 的克制，XDA 作者则把 Duet 的追问看成优点，说明主动的频率是偏好问题。

用量上限会打断这些任务。EPOGRAPH 编辑部的 Plus dot 12-29 上午 9 点过后停工，约两小时后恢复；触限的提示从 12-20 起在 X 上成串出现。作者的建议是安排日常工作时「让它能经受住你的 dot 停下来」（[Dots 不占 Codex 额度]({{< relref "/docs/dots/sources/community/2026-12-30-dots-codex-allowance-limit" >}})），额度细节见[开放与价格]({{< relref "/docs/dots/analysis/access-pricing" >}})。

推断：从这几次实测看，dots 的定时精度在几分钟量级，适合日程简报和盯守，不适合卡点的提醒；要长期运行的任务还要考虑每日上限和暂停后的漏跑。

## 资料缺口

- 暂停期间到期的计划任务是否运行、恢复后是否补做：文档与一次实测的说法不同。
- 会议跟随的实测与支持的会议软件。
- 定时任务的数量上限、最短间隔、单任务时长、失败重试与失败通知；FreshSynapse 12-03 仍称同时运行的任务数没有公布上限。
- 主动研究多久运行一次，什么程度的发现会推送给用户。
- 哪些服务支持事件监控：Gmail 的事件触发有 12 月的实测（约 1 至 2 分钟），Slack、GitHub 等其他来源的延迟没有实测；经 MCP Events 唤醒 dot 只有一例用户实测，官方没有说明。
- 电脑关机时本地任务和定时任务的行为；FSR 测试时电脑一直开着。PC Watch 测得已连接电脑离线时 dot 无法在电脑上作业、电脑重新联网后也不自动补做（见[运行环境]({{< relref "/docs/dots/analysis/runtime" >}})），定时任务在这种情况下如何处理仍没有资料。
- Plus 与 Pro 的每日工作量上限的具体数字；后台智能体和主动研究是否计入这一上限。
- 推送通知的送达可靠性：一位用户的三次提醒测试中有两次至少一端没有收到推送，原因未查明。
- 「批准一次」覆盖的范围：同一邮件往来、同一任务还是同一类动作，官方没有说明。
- dot 代用户给商家打电话的测试范围、开放计划，以及这类外呼是否也能由定时任务或事件触发。

## 主要资料

- 官方：[文档：任务与记忆]({{< relref "/docs/dots/sources/official/2026-11-05-docs-tasks-and-memory" >}})（任务类型、定时与事件、打扰控制）；[文档：控制你的 dot]({{< relref "/docs/dots/sources/official/2026-11-05-docs-controls" >}})（暂停、停止、取消）；[安全博客]({{< relref "/docs/dots/sources/official/2026-09-29-how-we-build-safety-into-dots" >}})（主动研究只读）；[系统卡附录]({{< relref "/docs/dots/sources/official/2026-09-29-gpt-6-astra-system-card-dots" >}})（时间预算）。
- 媒体：[Wired 全面实测]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})（持续研究对比）；[NYT 五个杀手级任务]({{< relref "/docs/industry/sources/media/2026-10-25-nyt-five-killer-tasks" >}})（无位置触发）。
- 社区：[FSR 实测]({{< relref "/docs/dots/sources/community/2026-10-09-fsr-dots-tested" >}})（定时与暂停测试）；[Reddit：拿棍子戳 Dots]({{< relref "/docs/dots/sources/community/2026-10-01-reddit-poking-dots-with-sticks" >}})（多日长任务）；[主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}})（无 webhook）。
- 2026-12 补充：[dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}})（活动视图、Plus 示例、会议协助预告）；[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})（九日定时任务测试）；[同题三智能体实测]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})（批准范围问题）；[Dots 与 Tasks 实测]({{< relref "/docs/industry/sources/community/2026-11-24-dots-vs-gemini-tasks-real-world-test" >}})（晨间简报实测）。
- 2026-12-05 补充：[Enterprise 默认开启 dots]({{< relref "/docs/dots/sources/media/2026-12-02-the-new-stack-dots-plus-enterprise" >}})（Activity 视图「计划中」的说法、缺陷分流示例）；[六款智能体对照]({{< relref "/docs/industry/sources/community/2026-12-01-six-agents-compared-explained-ai" >}})（活动视图中的计划运行）。
- 2026-12-13 补充：[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})（12-13 版：暂停的范围、Plus 每日上限、Activity 中暂停定时任务、Enterprise 不能单独关闭主动研究）；[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})（12-08 版：主动研究不主动写入、dot 邮箱只能回复、状态报告延迟）；[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})（Gmail 急件通知时延对比）；[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})、[中小企业实测 dot]({{< relref "/docs/dots/sources/community/2026-12-12-dots-plus-small-business-test" >}})（中小企业场景的急件通知与活动页面）；[Duet 对 Dots]({{< relref "/docs/industry/sources/media/2026-12-08-claude-duet-vs-chatgpt-dots-engadget" >}})（10 分钟盯守）；[Dots 新手实测与通知]({{< relref "/docs/dots/sources/community/2026-12-08-dots-plus-first-use-notifications" >}})（提醒推送送达）；[Plus 实测：设置与用量上限]({{< relref "/docs/dots/sources/community/2026-12-03-dots-plus-setup-first-jobs-limits" >}})（Plus 的完成线与用量）；[Dot 自主发现编码新纪录]({{< relref "/docs/dots/sources/community/2026-12-04-dot-made-discovery-without-asking" >}})、[奥特曼dot纪录遭表格证伪]({{< relref "/docs/dots/sources/media/2026-12-06-thinkfacility-altman-dot-641" >}})（未经要求的编码发现与 Altman 帖子的核查）；[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})（主动性评分）；[四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}})（经 MCP Events 唤醒）；[dot外呼与商家退出]({{< relref "/docs/dots/sources/official/2026-12-09-dot-call-business-opt-out" >}})、[Dots 外呼电话测试]({{< relref "/docs/dots/sources/media/2026-12-09-dots-outbound-calls-test" >}})（外呼电话测试）。
- 2026-12-14 补充：[Linkloud Talk：硅谷 PA 见闻]({{< relref "/docs/industry/sources/community/2026-12-09-linkloud-talk-personal-agent-us" >}})（袁晓辉：看不到 dot 调用的其他 Agent 做了什么，与 Grok Bot 对比）。
- 2027-01-01 补充：[发布说明：会议跟随]({{< relref "/docs/dots/sources/official/2026-12-22-relnotes-meeting-follow" >}})（会议跟随）；[发布说明：邮箱扩 Plus]({{< relref "/docs/dots/sources/official/2026-12-15-relnotes-email-plus" >}})（邮箱可代发新邮件）；[XDA 一个月对比长测]({{< relref "/docs/industry/sources/media/2026-12-30-xda-duet-dots-month" >}})（与 Duet 一个多月的主动性对照）；[英国 Plus 实测]({{< relref "/docs/dots/sources/community/2026-12-18-my2cents-hands-on" >}})（暂停与定时实测）；[Allen 三助理实测]({{< relref "/docs/industry/sources/community/2026-12-23-allen-duet-muse-dot" >}})、[Dots 与 Muse 省钱实测]({{< relref "/docs/industry/sources/media/2026-12-28-tomsguide-dots-muse-save-100" >}})、[三智能体 Slack 一个月]({{< relref "/docs/industry/sources/community/2026-12-23-softbank-three-agents-slack" >}})（定时、盯价、Slack 简报）；[Dots 不占 Codex 额度]({{< relref "/docs/dots/sources/community/2026-12-30-dots-codex-allowance-limit" >}})（每日上限打断工作）。
