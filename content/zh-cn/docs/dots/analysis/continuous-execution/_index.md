---
title: "OpenAI Dots：持续执行"
linkTitle: "持续执行"
weight: 30
analyzedAt: 2026-12-05
sourcesUntil: 2026-12-04
description: >
  dot 在对话之间持续工作，自主醒来、定时、按事件触发，并做只读的主动研究；12 月新增活动视图，可看进行中与后台盯着的事项。第三方九日测试中 dots 跑满全部定时任务，但也有一次批准被当作整串邮件许可的实测。
---

## 概要

- dot 定位为「始终在线」：在对话之间持续工作，可以自己决定何时暂停、何时醒来，不需要为每次跟进设固定时间表；也支持指定时间的定时任务和受支持服务的事件监控。
- 主动研究是 dots 的特色机制：后台智能体只读地查看已连接来源、记私人笔记，有发现时由 dot 带来建议或问题；只读限制「在代码中强制执行」。
- 任务可以分给并行的后台智能体、云端会话线程或本地 Work/Codex 任务；暂停 dot 只停止当前主要任务，不停止委派任务，也不取消未来的计划运行。
- 2026-12-02 起推出活动视图（Activity view）：点 dot 的头像可看 ChatGPT、Slack、短信中进行中的任务和后台盯着的事项，查看近期结果，删除不再需要的任务。官方同时称 dot 更会判断何时继续、何时询问，较少重复索要已给过的许可。The New Stack 同日却称该视图是「计划中的」，OpenAI 没有说明它能否在 Enterprise 试用期结束前上线，两种说法并存。
- 主动联系的渠道是 ChatGPT、Slack、Teams 和短信（测试版）；dot 不能主动打电话。打扰频率由用户的指示控制，官方没有频率上限或免打扰机制。官方预告 dot 将能在会议中实时协助。
- 实测结果比 11 月初好：AIMultiple 九个工作日的测试中 dots 跑满全部 18 次定时任务，报告耗时最短；印度记者的晨间简报只迟到过一次。但也有一次批准被 dot 当作整串邮件许可、给已付款客户发催款信的报告；早期还有定时任务没有运行、到期任务标为「已完成」的报告。没有 webhook 和基于实时位置的触发。

## 自己决定何时醒来，也可以定时或按事件

官方文档写明，dot 可以同时跟踪多项职责，「可以自己决定何时暂停、何时醒来继续工作，所以你不需要把每一次跟进都放进固定的时间表」（[文档：任务与记忆]({{< relref "/docs/dots/sources/official/2026-11-05-docs-tasks-and-memory" >}})）。需要固定时间的任务，官方建议在请求中写明查什么、何时（含时区和结束日期）、哪些变化值得通知、结果送到哪里，并让 dot 确认保存了什么。事件触发只在已连接服务支持事件监控时可用（例如 Slack 频道出现新的错误报告），仅连接 Slack 或把 dot 加入频道不会建立监控。2026-10-09 那一周起，dot 还可以读取和编辑 ChatGPT Work 的自动化（[移动端创建 dot]({{< relref "/docs/dots/sources/official/2026-10-09-docs-whats-new-dots-mobile" >}})）。

任务的执行位置分四类：新的本地 Work/Codex 任务（电脑要在线并打开 ChatGPT 应用）、已有的本地 Codex 任务、新的云端编程任务（电脑可以离线）、dot 自己创建的任务。dot 可以把工作分给并行运行、向它汇报的后台智能体，用户同时继续对话（[文档：任务与记忆]({{< relref "/docs/dots/sources/official/2026-11-05-docs-tasks-and-memory" >}})）。执行环境见[运行环境]({{< relref "/docs/dots/analysis/runtime" >}})。

一篇第三方对比（作者 2026-10-31 核实）指出，OpenAI 的文档没有提到 webhook 触发，新的 GitHub issue 不会立即唤醒 dot，要等下次检查（[主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}})）。《纽约时报》实测中，dot 无法根据实时位置触发动作，拒绝了「到健身房时推送训练计划」，Muse 可以（[NYT 五个杀手级任务]({{< relref "/docs/industry/sources/media/2026-10-25-nyt-five-killer-tasks" >}})）。

## 主动研究：只读，发现后再问

安全博客描述了主动研究：dot 不等新请求，读取被允许的已连接来源，为自己保存私人笔记；这些工具只读，不能发消息、修改应用内容或控制浏览器和计算机，「我们在代码中强制执行这些限制」。官方举的例子是发现旅行计划有变，或某个发布决定与上周的草稿冲突（[安全博客]({{< relref "/docs/dots/sources/official/2026-09-29-how-we-build-safety-into-dots" >}})）。发现由后台智能体汇报给 dot，再由 dot「带给你一条建议或一个问题」，后续操作遵守相应的权限和批准。

发布稿的场景包括：Slack 里出现错误时立即调查；测试者的 dot 发现他忘了开发票，备好发票并在他批准后发出（[推出 dots]({{< relref "/docs/dots/sources/official/2026-09-29-introducing-dots" >}})）。CNBC 转引 OpenAI CFO Sarah Friar 的说法，dots 是「可以拍拍你肩膀」的智能体（[CNBC DevDay]({{< relref "/docs/dots/sources/media/2026-09-29-cnbc-devday-dots" >}})）。

推断：主动研究把「主动」拆成两段，读和记可以自动进行，写和发必须回到用户。这让 dots 可以默认开启后台查看，而把风险集中在批准环节（见[安全]({{< relref "/docs/dots/analysis/security" >}})）。代价是记忆在用户不知情时形成（见[记忆与上下文]({{< relref "/docs/dots/analysis/memory" >}})）。

## 暂停、停止、取消是三件事

| 操作 | 效果 | 资料 |
| --- | --- | --- |
| 暂停 dot | 停止当前主要任务；不停止每个委派任务，也不取消将来的计划运行；「继续」恢复 | [文档：控制你的 dot]({{< relref "/docs/dots/sources/official/2026-11-05-docs-controls" >}}) |
| 停止委派任务 | 在「活动」中逐个停止；停止不撤销已完成的操作 | 同上 |
| 取消周期任务 | 在「已安排」中禁用或删除 | 同上 |
| 结束对话或通话 | 不一定停止已分配的工作 | [文档：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-docs-getting-started" >}}) |
| 安全监控介入 | 可暂停或停止进行中的工作并显示警告 | [安全博客]({{< relref "/docs/dots/sources/official/2026-09-29-how-we-build-safety-into-dots" >}}) |
| 管理员暂停 | 成员不能自行恢复，暂停期间停止计费 | [管理员指南]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-admin-guide" >}}) |

官方提醒「一次运行完成，本身并不能确认所请求的结果已经实现或交付」，要检查输出和报告的错误（[文档：任务与记忆]({{< relref "/docs/dots/sources/official/2026-11-05-docs-tasks-and-memory" >}})）。帮助中心对暂停的描述更宽，写成让 dot 停下直到恢复（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})）。

官方没有给出定时任务的数量上限、最短间隔、单任务最长时间和重试策略。系统卡的评估使用了 4 分钟、30 分钟、4 小时和一年的模拟「时间预算」，并说明 dots 用时间预算设置引导工作时长；这是评估设定，不是产品限制（[系统卡附录]({{< relref "/docs/dots/sources/official/2026-09-29-gpt-6-astra-system-card-dots" >}})）。

## 实测：能跑数天，也会漏跑

**能持续推进的例子。** Reddit 用户让 dot 审阅数百份 PDF，工作持续数天，dot 记得进度，中途插问后能回到原任务；遇到需要许可的步骤时，它继续做已授权的部分。没有原生队列，dot 会记住被阻塞的任务、定期重试（[Reddit：拿棍子戳 Dots]({{< relref "/docs/dots/sources/community/2026-10-01-reddit-poking-dots-with-sticks" >}})）。国内用户让 dot 持续监控京东上的 Mac 价格和敦煌到北京的机票，每次降价都收到消息（[靖轩：深度体验 11 天]({{< relref "/docs/industry/sources/community/2026-10-10-jingxuan-dots-11-days" >}})）。Wired 2026-10-27 的横评中，要求研究 30 分钟时，只有 Muse 和 Dots 在大部分规定时间里持续研究；只有 Dots 和 Claude Duet 发现了邮件提醒与日历的冲突（[Wired 全面实测]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})）。

**出问题的例子。** FSR 在 Pro 200 美元档上做了几组定时任务测试（日本时间 2026-10-04 至 10-07，单次、无对照）：间隔 20 分钟的检查都按时收到；但 dot 改写了保存的指令，编辑页摘要显示「每 20 分钟、永不结束」，打开重复规则才看到两次的上限；暂停某个计划任务后，那次检查没有按时运行，dot 事后补做；dot 整体暂停期间 19:02 到期的一次性「ping」始终没有送达，「已计划」列表却把它标为「已完成」，dot 也没有补发。FSR 建议把「已完成」当标签而不是结果，并指出官方两处文档都没有说明暂停期间到期的任务会怎样（[FSR 实测]({{< relref "/docs/dots/sources/community/2026-10-09-fsr-dots-tested" >}})）。Slide Factory 设置的每天上午 8 点 SEO 日报，在作者结束会话时仍未运行（[Slide Factory 第一天]({{< relref "/docs/dots/sources/community/2026-10-03-slidefactory-dots-first-day" >}})）。

社区评价两极：一方面有人认为 dots「擅长主动调研」（[中国新闻周刊]({{< relref "/docs/industry/sources/media/2026-11-08-china-newsweek-personal-agents" >}})）；另一方面有人批评其主动性「近乎定时任务、缺常识、空转烧 token」（[鸿煊：到底新在哪]({{< relref "/docs/industry/sources/community/2026-11-06-hongxuan-what-is-new" >}})）。

## 打扰的边界由用户的指示决定

官方建议用户告诉 dot 把更新发到哪里、什么时候打断自己，例如例行进展留在 ChatGPT，需要决定的事带到 Slack 或短信，「只有在截止日期面临风险或你需要我做决定时才发消息」（[文档：任务与记忆]({{< relref "/docs/dots/sources/official/2026-11-05-docs-tasks-and-memory" >}})）。2026-10-28 起，短信测试版中的 dot「也会主动给你发短信」，回复 STOP 可停止（[发布说明：给你的 dot 发短信]({{< relref "/docs/dots/sources/official/2026-10-28-relnotes-texting-your-dot" >}})）。由 dot 发起的通话计划在发布之后推出（[文档：给你的 dot 发消息]({{< relref "/docs/dots/sources/official/2026-11-05-docs-message-your-dot" >}})）。

对外联系要单独批准：批准一条消息「并不意味着你的 dot 获得了代表你联系他人的持续许可」；可以预先批准「每周五在团队频道发更新」这类定期消息，但要写明对象、内容和时间（[隐私常见问题]({{< relref "/docs/dots/sources/official/2026-11-05-help-dots-privacy-security-faqs" >}})）。官方没有给出主动联系的频率上限或免打扰时段设置。

## 活动视图：看到它在做什么、在盯什么

12-02 官方宣布活动视图：点 dot 的头像可以看到它在 ChatGPT、Slack、短信上进行中的任务和后台盯着的事项，查看近期结果，删除不想再让它处理的任务（[dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}})）。发布说明称「正在推出」，The Verge 称「即将上线」，隐私中心写在桌面应用中（[发布说明：Plus 与欧洲]({{< relref "/docs/dots/sources/official/2026-12-02-relnotes-dots-plus-eea" >}})、[dots 降价 80 美元]({{< relref "/docs/dots/sources/media/2026-12-02-the-verge-dots-plus-80-dollars" >}})、[dots 隐私中心]({{< relref "/docs/dots/sources/official/2026-12-02-dots-privacy-center" >}})）。TechCrunch 称用户可以通过活动视图停止任务（[TC：Dots 登陆 Plus]({{< relref "/docs/dots/sources/media/2026-12-02-techcrunch-dots-plus" >}})）。社区文章描述的界面是把任务分为进行中、已排期、已完成的列表，每个任务一个独立线程，与 Muse 一样是「一个主聊天加一个状态视图」（[AgentConnect：路由与权限]({{< relref "/docs/industry/sources/community/2026-11-23-agentconnect-always-on-routing" >}})）。

The New Stack 12-02 的说法不同：文中把 Activity 视图（总览 dot 在 ChatGPT、Slack 与短信中的工作）称为「计划中的」，OpenAI 没有说明它能否在 Enterprise 试用期结束（2027-01-13）前上线（[Enterprise 默认开启 dots]({{< relref "/docs/dots/sources/media/2026-12-02-the-new-stack-dots-plus-enterprise" >}})）。这可能只就 Enterprise 而言，资料没有说明。AI Explained 按 12-03 核查的官方文档写，dot 在活动视图中显示计划运行，用户可以打开活动或浏览器预览审核它的工作（[六款智能体对照]({{< relref "/docs/industry/sources/community/2026-12-01-six-agents-compared-explained-ai" >}})）。

同日官方称 dot 现在更懂得何时继续、何时询问，「不太会再索要你已经给过的许可」，但重要动作前仍会确认（[dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}})）。据 9to5Mac 转述，OpenAI 的 Thibault Sottiaux 在 11-19 称主动性经多次改进「已经变得非常出色」（[dots 向 Plus 用户测试]({{< relref "/docs/dots/sources/media/2026-11-19-openai-dots-plus-testing-business-access" >}})）。

官方给 Plus 用户的例子偏生活：发现网费意外上涨并找更优方案；发现几周前买的电视降价 300 美元，查价格保护政策并在用户批准后发起退款；跨网站盯符合预算的公寓；发现志愿活动排班冲突（[dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}})）。工作场景的例子包括夜间发现销售线索、标出沉默的交易并起草跟进；Salesforce 的新闻稿称 dot 可以带着 Salesforce 的实时数据 24/7 盯重点账户，客户问题升级时更新简报并在 Slack 通知（[ChatGPTforce 发布]({{< relref "/docs/dots/sources/official/2026-12-02-chatgptforce" >}})、[发布说明：Salesforce 工作流]({{< relref "/docs/dots/sources/official/2026-12-02-relnotes-salesforce-workflows" >}})）。官方预告 dot 将能在会议中做笔记、私下回答问题、实时提示问题，并在会议还在进行时开始处理后续（[dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}})）。据 The New Stack 转述 OpenAI 公告，工程团队在缺陷排查活动（bug bash）期间用 dots 分流报告、运行测试并更新 Linear 工单；文章指出公告没有说明哪些任务交给了 Codex，也没有说明 dot 何时可以不经进一步批准就开启 Codex 对话串（[Enterprise 默认开启 dots]({{< relref "/docs/dots/sources/media/2026-12-02-the-new-stack-dots-plus-enterprise" >}})）。

## 11 月的实测：定时任务跑满，批准范围出问题

| 测试 | 条件 | dots 的表现 | 资料 |
| --- | --- | --- | --- |
| AIMultiple | 2026-11 起连续九个工作日不干预，每天 06:00 UTC 监测六个 AI 基准网站、10:00 UTC 事实核查 | 与 Grok Bot 一起跑满全部 18 次定时任务（Hermes、Duet 各漏一些）；页面读不全时在报告中说明而不跳过；有一次在开始两个半小时后重写已保存的报告，推翻两条结论中的一条 | [九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}}) |
| Zoya Vasquez（Medium） | 2026-11 前两周，Business Premium 席位，收件箱分拣、竞品监控、催款三项 | dot 能对已连接应用中的事件作出反应；第 4 天批准第一封催款提醒后，dot 自行发送后续提醒，两天后给当天早上已付款的客户发了第二封，发送前没有再查看账单 | [同题三智能体实测]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}}) |
| 印度记者（个人 Pro） | 晨间简报，每天 7 点 | 按要求每天送达；有一次 7 点的简报 10 点才到，此后未再发生；主动跟进作者关注的公司条款更新和产品降价，作者称这是最受欣赏的功能 | [Dots 与 Tasks 实测]({{< relref "/docs/industry/sources/community/2026-11-24-dots-vs-gemini-tasks-real-world-test" >}}) |

Vasquez 的结论是，dots 的问题不是写得不好，而是「事实过时了」：一次批准被算作对整串邮件往来中每一封提醒的同意。她此后不再让 dot 接触客户，改派内部的反馈汇总（[同题三智能体实测]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})）。这与官方「批准一次后不再重复索要许可」的改进方向有张力，见[安全]({{< relref "/docs/dots/analysis/security" >}})。

同一位印度记者用免费的 Gemini Tasks 做同样的晨间简报，效果与 dots 相当，「从来没有干脆忘掉」，但她认为复杂任务上 dots 会做得更好（[Dots 与 Tasks 实测]({{< relref "/docs/industry/sources/community/2026-11-24-dots-vs-gemini-tasks-real-world-test" >}})）。另一篇社区评级的作者称 Grok Bot 能由 Slack 消息、GitHub 事件、邮件或 webhook 触发例行任务，dots 则更适合「我自己直接问它」的用法（[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})）。竞品厂商 Hallie 的对照页指出，dots 与 Poke 都没有公布主动消息的频率设置或静默时段（[主动发消息的 AI 对照]({{< relref "/docs/industry/sources/community/2026-11-26-ai-that-texts-you-first" >}})）。

## 资料缺口

- 定时任务的数量上限、最短间隔、单任务时长、失败重试与失败通知。
- 主动研究多久运行一次，什么程度的发现会推送给用户。
- 哪些服务支持事件监控，延迟多少。
- 电脑关机时本地任务和定时任务的行为；FSR 测试时电脑一直开着。
- 后台智能体和主动研究是否计入用量（Plus 的额度也未公布）。
- 「批准一次」覆盖的范围：同一邮件往来、同一任务还是同一类动作，官方没有说明。

## 主要资料

- 官方：[文档：任务与记忆]({{< relref "/docs/dots/sources/official/2026-11-05-docs-tasks-and-memory" >}})（任务类型、定时与事件、打扰控制）；[文档：控制你的 dot]({{< relref "/docs/dots/sources/official/2026-11-05-docs-controls" >}})（暂停、停止、取消）；[安全博客]({{< relref "/docs/dots/sources/official/2026-09-29-how-we-build-safety-into-dots" >}})（主动研究只读）；[系统卡附录]({{< relref "/docs/dots/sources/official/2026-09-29-gpt-6-astra-system-card-dots" >}})（时间预算）。
- 媒体：[Wired 全面实测]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})（持续研究对比）；[NYT 五个杀手级任务]({{< relref "/docs/industry/sources/media/2026-10-25-nyt-five-killer-tasks" >}})（无位置触发）。
- 社区：[FSR 实测]({{< relref "/docs/dots/sources/community/2026-10-09-fsr-dots-tested" >}})（定时与暂停测试）；[Reddit：拿棍子戳 Dots]({{< relref "/docs/dots/sources/community/2026-10-01-reddit-poking-dots-with-sticks" >}})（多日长任务）；[主动型智能体对比]({{< relref "/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared" >}})（无 webhook）。
- 2026-12 补充：[dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}})（活动视图、Plus 示例、会议协助预告）；[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})（九日定时任务测试）；[同题三智能体实测]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})（批准范围问题）；[Dots 与 Tasks 实测]({{< relref "/docs/industry/sources/community/2026-11-24-dots-vs-gemini-tasks-real-world-test" >}})（晨间简报实测）。
- 2026-12-05 补充：[Enterprise 默认开启 dots]({{< relref "/docs/dots/sources/media/2026-12-02-the-new-stack-dots-plus-enterprise" >}})（Activity 视图「计划中」的说法、缺陷分流示例）；[六款智能体对照]({{< relref "/docs/industry/sources/community/2026-12-01-six-agents-compared-explained-ai" >}})（活动视图中的计划运行）。
