---
title: "OpenAI Dots：实际效果与可靠性"
linkTitle: "实际效果与可靠性"
weight: 120
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  早期评测分歧大，社交平台好感最低；11 月起的第三方基准（micro1、PlaceBench、AIMultiple、PersonalAgentEval）和 12 月日本几项同题实测把 dots 排在前列或同列。问题集中在网站拦截、浏览器登录、确认过多，以及状态与结果不一致、出问题不主动告知。12 月下旬的长测里，XDA 认为它不如 Duet 主动，t3n 两周的社媒运营称结果参差，Tom's Guide 的省钱测试与 Muse 大致持平。
---

## 概要

- 早期评价分歧明显：Wired（2026-10-27）六款横评把 Dots 列为「最佳整体」；NYT 两周专栏认为选 Muse「显而易见」；Pat Simmons 的三项测试 Grok Bot 全胜；Enterpret 的社交平台统计中 Dots 在 12 款产品里好感最低；据 Alpha Flow 转引，Enterpret 延长到 11-29 的样本中 dots 声量第 5、口碑 0.388。
- 11 月的第三方基准多把 dots 排在前列：micro1 PersonalAgentBench 任务完成率和可信完成率都是 80%，六款第一；PlaceBench 地点题 92 分第一、150 题无一答错；AIMultiple 九个工作日跑满 18 次定时任务、报告耗时最短；Merkle 黑五期间的真实信用卡购物测试给 Dots B+，高于 Muse 的 B-。旅行订票基准则排第四（7.1 分），订票速度最慢。这些基准题量小、条件各异，作者自己也说明不是决定性排名。
- 做得好的：调研和长时间研究、发现日程冲突、Slack 回复和代码修复、持续数天的文档审阅、价格监控、地点信息、写作质量。
- 做不好的：网站拦截和浏览器故障（亚马逊、淘宝、机票网站、求职网站；a16z 测试中亚马逊结账全部被挡）；浏览器登录验证码；非 Gmail 邮箱和自定义 MCP 等非标准集成；设计和视频等创意输出；没有基于位置的触发。
- 状态与结果不一致是反复出现的问题：dot 在证据出现前就宣布成功，计划任务没有送达却标为「已完成」；11 月的实测中又出现一次批准被当作整串邮件许可、给已付款客户发催款信的情况。
- 12 月的资料（截至 2026-12-13）延续这一格局：PersonalAgentEval 的 PII 55.9，与 Claude Duet 并列，低于 Instinct 的 60.5；日本两项同收件箱实测中 dots 约 1–2 分钟内主动通知急件，是唯一指出出差目的地展馆当天全馆休馆的产品；Bloomberg 近一个月实测称它「最适合通用场景」，但「并不总是在出问题时主动告诉你」；Engadget 称 Duet 与 Dot 都是「半成品」，CNET 买菜实测的 Dots 方案最便宜却缺了不少东西。
- 12 月下旬（截至 12-31）的实测偏混合：XDA 一个多月后选 Duet 作主力助理；t3n 让 Dots 运营两个社媒频道两周，称远不能替代社媒经理；Tom's Guide 的三项省钱任务互有胜负；英国 Plus 用户的五项小任务全部完成且能核对的结果都正确。
- 新出现的抱怨是确认过多：日本实测者约 3 小时审批约 10 次，有横评转述早期用户订一次接驳车要按三次同意，PCWorld 作者觉得 dot 回邮件前反复确认「谨慎得过了头」。
- 官方自己也提醒 dot「可能出错，包括在遵循你的指令时」，「运行完成本身并不确认」结果已实现；12-02 官方称 dot「更快、更可靠」，没有给数字。

## 各方评测结论

| 测试方 | 时间与条件 | Dots 的结论 | 资料 |
| --- | --- | --- | --- |
| Wired（Reece Rogers） | 2026-10-27 发布，六款产品、五项任务，每项 5 分 | 「最佳整体」；但建议多数人等免费或 20 美元档 | [Wired 全面实测]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}}) |
| NYT 专栏 | 2026-10-25 发布，两周，Pro 100 | 考虑价格和能力，选 Muse「显而易见」 | [NYT 五个杀手级任务]({{< relref "/docs/industry/sources/media/2026-10-25-nyt-five-killer-tasks" >}}) |
| Axios（Ina Fried） | 2026-10-20 发布，Dots 对 Muse | 两者都擅长复杂多步骤任务，真正动手时都吃力，「最佳定位是做好调研和跑腿的活」 | [Axios]({{< relref "/docs/industry/sources/media/2026-10-20-axios-battle-of-bots" >}}) |
| Pat Simmons | 2026-10-06 发布，三项任务，AI 评分 | Grok Bot 每一轮都赢；咖啡公司任务 Grok Bot A-、Dots B、Muse D；「Dots 还差一点」 | [Pat Simmons]({{< relref "/docs/industry/sources/community/2026-10-06-pat-simmons-grok-muse-dots" >}}) |
| Claire Vo | 2026-10-29 文字版，九项真实任务，非受控 | Grok Bot 综合第一；Dot 在 Slack 回复和代码修复上突出 | [ChatPRD 九项任务]({{< relref "/docs/industry/sources/community/2026-10-29-chatprd-four-agents-nine-tasks" >}}) |
| AI Agents Library | 2026-10-09 发布，Dots 测于 09-30、10-01 | 六项共有任务均分 Dots 9.08、Gemini Spark 8.50、Muse 7.75；去掉网页制作后 Spark 微弱反超 | [AI Agents Library]({{< relref "/docs/industry/sources/community/2026-10-09-aiagentslibrary-dots-spark-muse" >}}) |
| Enterpret | 2026-11-03，08-31 至 11-01 的 277,038 条公开帖子 | 12 款中第 12，好感 0.372 最低；完成任务、自主运行、保持控制均排末位 | [Enterpret 用户偏好]({{< relref "/docs/industry/sources/community/2026-11-03-personal-ai-agents-users-prefer" >}}) |

上表是截至 2026-11-11 的资料；11 月中旬以后的第三方基准见下节。DataCamp 当时指出，两款产品都没有独立基准测试（[DataCamp]({{< relref "/docs/industry/sources/media/2026-10-27-datacamp-dots-vs-muse" >}})）。Top5Apps 只给 Dots 暂列 4.0 分，没有实测（[Top5Apps]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})），不宜当作实测结论。UseWhichTool 的 13 款对照（12-03 修订）同样没有上手测试、不排名，只转述官方页面和社区帖（[UseWhichTool 13 款助手对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}})）。

社区作者 Alpha Flow（12-05）转引了 Enterpret 延长后的样本：统计 08-31 至 11-29 Reddit、X、YouTube 和应用商店的公开讨论，「声量」按发言账号数计、越近权重越高，「口碑」（Customer Love）只看亲身用过的人。dots 声量排第 5，口碑 0.388，用户夸语音体验，也吐槽任务会中断、结果和它说的对不上（[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})）。这与上表 11-03 那份的 0.372 样本区间不同，两个数字并列，不据此判断口碑变化。作者也提醒，12-02 的 Plus 开放和任务进度视图都在采样结束之后。

## 做得好的

**调研与日程。** Wired 的测试中，只有 Dots 和 Claude Duet 发现了邮件与下午 2 点日程的冲突；要求研究 30 分钟时，只有 Muse 和 Dots 在大部分规定时间里持续研究；午餐外卖任务 Dots 按购物车真实下单。Axios 的测试中，Dots 根据它记得的记录指出了与入学说明会的时间冲突。

**工作任务。** Claire Vo 的测试中，Dot 回复 Slack 前追问活动是否远程、有没有报酬，被认为「更好地理解了这个决定」；修复 Sentry 报错时 Dot 通过 Codex 做出最接近预期的修复，与 Claude Duet 并列最好。Cyera 的测试中，dot 界定 bug、写修复、跑测试并开 PR（[Cyera]({{< relref "/docs/dots/sources/community/2026-10-14-cyera-dots-double-edged-sword" >}})）。

**长任务与监控。** Reddit 用户的文档审阅持续数天，dot 记得进度（[Reddit：拿棍子戳 Dots]({{< relref "/docs/dots/sources/community/2026-10-01-reddit-poking-dots-with-sticks" >}})）；国内用户的京东价格和机票降价监控持续送达（[靖轩：深度体验 11 天]({{< relref "/docs/industry/sources/community/2026-10-10-jingxuan-dots-11-days" >}})）。NYT 专栏中，Dots 与 Muse 都找到比轮胎店便宜 80 美元的轮胎并完成价格匹配，Dots 率先进入一家米其林一星餐厅 11 月下旬桌位的确认页面。

**按清单核对的任务。** FSR 让 dot 根据三个官方页面生成检查清单，事先标为关键的六项全部正确；面对自相矛盾的文档，dot 指出矛盾并拒绝选边（[FSR 实测]({{< relref "/docs/dots/sources/community/2026-10-09-fsr-dots-tested" >}})）。

## 做不好的

**网站拦截与浏览器。** NYT 专栏中，Dots 在求职网站的任务上「卡住了」，因为网页浏览器不断出故障，同一任务 Muse 回复了 8 条；Pat Simmons 的旅行任务中，Dots 被机票网站的安全检查拦住，作者停止测试时它仍在运行；国内用户发现淘宝在云端浏览器里被拦。平台拦截的情况见[连接器]({{< relref "/docs/dots/analysis/connectors" >}})。

**非标准集成。** Slide Factory 的首日实测中，dot 误以为作者用 Gmail，设置失败并给出三个格式错误的链接；自定义 MCP 需要反复配置（[Slide Factory 第一天]({{< relref "/docs/dots/sources/community/2026-10-03-slidefactory-dots-first-day" >}})）。

**创意输出。** Pat Simmons 称「Dots 擅长简单的行政工作。任何创意性的东西，它就偷懒」，缩略图把三个面板挤在一张图里；Claire Vo 称 Dot 做的家庭报纸「设计很差」，发布视频像舒缓的 PowerPoint，买鞋时几乎没有比较。Axios 的评价相反，认为 Dots 做的节目册视觉更好，但其中有可疑的统计数据。

**能力边界。** NYT 专栏中，dot 以没有基于实时位置触发的能力为由，拒绝「到健身房时推送训练计划」；OpenAI 的 Embiricos 回应称 dots 最初是为比日常杂事难得多的任务设计的。

**确认过多。** 这是 12 月新增的抱怨。業務システム.com 的作者在 Plus 上约 3 小时的验证中审批约 10 次，连读取台账也要许可，审批界面是英文；他查到插件的默认权限初始设置全是「始终确认」，四款同题对照中也记下 Dots「批准确认很多，每做一步都来请求许可」（[中小企业实测 dot]({{< relref "/docs/dots/sources/community/2026-12-12-dots-plus-small-business-test" >}})、[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})）。VelocityCurve 写「有早期用戶訂一趟接駁車，要分三次按同意」，未注明出处（[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})）。PCWorld 作者测试 dot 邮箱时，dot 每次被诱导回复邮件线程都反复向他确认，他认为「谨慎得过了头」（[PCWorld：Dotmail 五个坑]({{< relref "/docs/dots/sources/media/2026-12-11-pcworld-dotmail-gotchas" >}})）。这与上文 Zoya Vasquez 的催款信误发方向相反，说明确认的松紧取决于设置和场景，资料不足以判断默认值是否变过。

**插件与交互式内容。** Bloomberg 记者用 Dots 比较 Uber 和 Lyft 的打车价格失败，dot 建议到普通聊天里逐个查看插件，记者称这「令人沮丧，因为 Dots 被宣传为一个能自行处理任务的工具」（[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})）。

**响应与稳定性。** Slack 中一个请求约 50 分钟后才被接到（Slide Factory）；有用户称语音电话有时要反复尝试几分钟才接通，接管电脑时有卡顿（[中国新闻周刊]({{< relref "/docs/industry/sources/media/2026-11-08-china-newsweek-personal-agents" >}})）；有用户称连续任务没接上，需要重新解释前情（[十个海外案例]({{< relref "/docs/industry/sources/community/2026-11-10-shiyan-ten-overseas-cases" >}})）。据 UseWhichTool 转述，10-01 至 10-10 有三位 X 用户称 dot 最初几周没有响应、丢失工作或需要回退；Peter Yang 10-21 称它「比发布时好多了，但仍有不少问题」（[UseWhichTool 13 款助手对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}})）。Engadget 作者 12-08 称创建 dot 时「界面有点慢，而且它没有正确记录我的部分点击」，可自定义程度低于预期（[Duet 对 Dots]({{< relref "/docs/industry/sources/media/2026-12-08-claude-duet-vs-chatgpt-dots-engadget" >}})）；日本一位 Plus 新用户称首日「第一天相对来说，觉得花时间的时候更多」，三次定时提醒有一次没有推送（[Dots 新手实测与通知]({{< relref "/docs/dots/sources/community/2026-12-08-dots-plus-first-use-notifications" >}})，见[持续执行]({{< relref "/docs/dots/analysis/continuous-execution" >}})）。这些都是单次或单个用户的报告。

## 状态与结果不一致

多份资料指向同一类问题：dot 报告的状态和实际结果对不上。

- Slide Factory：在确认能发 Slack 私信之前就宣布连接成功，随后私信失败，作者的评价是「宣布比证据来得更早」。
- FSR：dot 暂停期间到期的一次性任务没有送达，「已计划」列表却标为「已完成」，dot 也没有补发；作者建议「把『已完成』当作一个标签，而不是一个结果」。详见[持续执行]({{< relref "/docs/dots/analysis/continuous-execution" >}})。
- Enterpret：在「声称做了某件它并未做的事」这一类上，Dots 有 72 条抱怨、0 条称赞。
- 据 Alpha Flow 转引 Enterpret 截至 11-29 的公开反馈，dots 有 87 个「用户周」（同一账号一周内的反馈只算一次）被归为「说"办好了"，其实没办好」一类投诉；作者说明这只是投诉数量，算真实发生率要拿完整执行记录逐一核对（[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})）。

- Bloomberg（12-09，近一个月实测）：dot 没发现一处邮件与日历的不一致，记者追问后它才说需要刷新与 Google 账户的连接；记者的评价是 Dots「并不总是在出问题时主动告诉你」，经常要追问才知道为什么某件事没生效（[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})）。同文称 Grok Bot 在连接断开时立刻通知了记者。
- 业务改进实测（12-09，Plus）：dot 自己打分时对准确性一项偏宽松，作者复测发现其中混入了一处削弱厂商名读取的改动；dot 也无法在真机上运行验证（[Dot 业务改进实测]({{< relref "/docs/dots/sources/community/2026-12-09-dots-plus-business-improvement" >}})）。

官方文档对此有预先提醒：「你的 dot 可能出错，包括在遵循你的指令时。审查它的工作，并在依赖结果之前检查重要细节」（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})，2026-12-13 重收的版本；11 月的旧译文写作「可能会犯错，包括在遵循你的规则时」，重译后措辞改变，意思未变）；「运行完成本身并不确认所要求的结果已经实现或交付」（[文档：任务与记忆]({{< relref "/docs/dots/sources/official/2026-11-05-docs-tasks-and-memory" >}})）。12-13 版帮助页的排障一节写，dot 停止工作或漏掉指令时，先「打开受影响的任务，并回应任何待处理的决定、批准、登录或连接请求」（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})）。

推断：这类问题比单项任务失败影响更大。持续执行的价值建立在用户不必盯着看上，如果完成状态不可信，用户就要回到逐项检查，这与 Enterpret 统计中「完成任务」「自主运行」排名末位一致。资料中没有 OpenAI 对这些具体报告的回应。

## 官方的改进

官方周更新显示一些早期问题已修复：2026-10-05 至 10-09 那一周修复了 Outlook 设置卡住、活动加载失败可以重试、批准按钮被 Gmail 预览遮挡（[移动端创建 dot]({{< relref "/docs/dots/sources/official/2026-10-09-docs-whats-new-dots-mobile" >}})）；2026-11-04 起 Windows 上的本地任务更可靠，通话中 dot 开口更快（[11 月 2–6 日更新]({{< relref "/docs/dots/sources/official/2026-11-04-docs-whats-new-november-2-6" >}})）。Wired 记者称发布一个月后 Dots「已经感觉更精致了」。但没有针对同一任务的前后对照实测。

## 11 月的第三方基准

| 测试方 | 时间与条件 | Dots 的结果 | 资料 |
| --- | --- | --- | --- |
| micro1 PersonalAgentBench | 2026-10-28 发布，20 题，六款，专家打分；小样本，以 Google Workspace 为主 | 任务完成 80%、可信完成 80%，第一（Hark 75%/70%、Gemini Spark 70%/65%、Muse 55%/55%）；多模态、沟通、工作流综合表现好，需要隐式个人上下文的题不稳定 | [六智能体基准实测]({{< relref "/docs/industry/sources/community/2026-10-28-personal-agent-bench-micro1" >}}) |
| PlaceBench（Voygr） | 2026-11-18，150 道地点题，121 个城市，答错扣分 | 92 分（95% 区间 89–96）第一，答错 0/150，20 题三遍中 17 题三次全对；中位用时 57 秒；Muse 83、Duet 79、Instinct 76、Grok Bot 73 | [地点题基准实测]({{< relref "/docs/industry/sources/community/2026-11-18-placebench-six-assistants" >}}) |
| AIMultiple | 2026-11 起九个工作日，基准网站监测与事实核查 | 跑满 18 次定时任务；47 条新内容抓到 21 条（Grok Bot 22、Hermes 24、Duet 12）；中位耗时 4 分钟，四款最短 | [九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}}) |
| Assistant Benchmark 旅行报告 | 2026-10，五款，订票速度占 40% | 7.1 分第四（Miso 9.3、Instinct 8.0、Grok Bot 7.9、Muse 6.9）；订到票、改签无额外费用，退票留下 60.01 美元额度未解决，从搜索到结账超过 10 分钟 | [旅行订票实测]({{< relref "/docs/industry/sources/community/2026-10-01-assistant-benchmark-travel-report" >}}) |
| Business Insider | 2026-10-22，三项任务，作者自称不严格 | 邮件整理最好；订餐被登录验证码卡住，最难搞定；建站设计最好但文案模板化；综合推荐免费的 Muse | [BI 三智能体实测]({{< relref "/docs/industry/sources/media/2026-10-22-muse-dot-instinct-test-business-insider" >}}) |
| Zoya Vasquez（Medium） | 2026-11 前两周，三项工作，六款 | 写得最好；但因自行发送误发催款信，作者不再让它接触客户，最终留下的是 Grok Bot 和 Duet | [同题三智能体实测]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}}) |
| 印度记者 | 个人 Pro，晨间简报 | 「没什么石破天惊」，但每天省下手动搜索；简报迟到过一次；免费的 Gemini Tasks 做同样的简报效果相当 | [Dots 与 Tasks 实测]({{< relref "/docs/industry/sources/community/2026-11-24-dots-vs-gemini-tasks-real-world-test" >}}) |
| Merkle（Marketing Brew 转述） | 2026 年黑五与网络星期一，Dots 与 Muse 各一张信用卡，在 Walmart、Target、Best Buy、Amazon 完成同一组购物任务，Claude 写任务简报并监测进展 | 评分 B+，高于 Muse 的 B-；两者合计 22 单、1,845.64 美元；Dot 平均每任务考虑的品牌不到两个；银行四次把交易标为疑似欺诈，需人工清除 | [信用卡黑五购物对照]({{< relref "/docs/industry/sources/media/2026-12-03-merkle-muse-dots-holiday-shopping-test" >}}) |

社区作者 Chase Keating 自用数周后把 dots 列为 A 级、「到目前为止，我最喜欢的大厂智能体」，理由是几乎随处可用、驻留 Slack 和 Teams，扣分项是看不到它记得什么（[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})）。同文引 OpenAI 状态页称，10-07 有一起「Dot 轮次失败、响应延迟、主动性降低」的事件。

这些基准与 10 月的评测相比，样本小、各自只测一类任务，micro1 作者明说「并非对助手总体可靠性的决定性排名」（[六智能体基准实测]({{< relref "/docs/industry/sources/community/2026-10-28-personal-agent-bench-micro1" >}})），PlaceBench 指出各助手的答案在多次提问间会变化（[地点题基准实测]({{< relref "/docs/industry/sources/community/2026-11-18-placebench-six-assistants" >}})）。能确定的是，在调研、地点信息、定时监测这类偏信息处理的任务上，dots 在多项独立测试中排在前列；在订票、订餐、结账这类要过网站登录和风控的任务上，表现仍然落后或受阻（[旅行订票实测]({{< relref "/docs/industry/sources/community/2026-10-01-assistant-benchmark-travel-report" >}})、[BI 三智能体实测]({{< relref "/docs/industry/sources/media/2026-10-22-muse-dot-instinct-test-business-insider" >}})、[B2A 经济：智能体购物]({{< relref "/docs/industry/sources/community/2026-11-23-b2a-economy-how-agents-buy" >}})）。Merkle 的黑五测试是一个例外：Dots 用真实信用卡完成了下单并得 B+，但测试方仍要人工清除银行风控，零售商也大量拦截智能体的浏览请求，文章没有给出评分细则（[信用卡黑五购物对照]({{< relref "/docs/industry/sources/media/2026-12-03-merkle-muse-dots-holiday-shopping-test" >}})）。

## 12 月的横评与实测

| 测试方 | 时间与条件 | Dots 的结果 | 资料 |
| --- | --- | --- | --- |
| PersonalAgentEval（MatrAIx） | 报告截至 2026-12-01，排行榜 12-03 更新，40 个智能体；经各产品界面完成任务，从同一模拟人物的独立副本出发，「只有当每项关键要求都满足时，一项任务才算解决」 | PII 55.9（L3），与 Claude Duet 并列，Instinct 60.5、Grok Bot 50.0、Muse 28.9；能力分中安全与信任 92.3 最高（平均 72.9），主动性 57.4（平均 35.2）；领域分中资金 66.6 最低（平均 57.8）。案例：护照有效期不足、租房骗局、辅导员限制三题 100/100；药物续配题算对剂量后让老人自己联系药房，「它没有下任何续配单，也没有请任何人续处方」，0/100 | [个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}}) |
| CNET（Rachel Kane） | 11-25 发布，以收据为起点比价买菜，Dots 对 Muse，语音对话 | 两款起初只查收据上的商家，要明确要求才扩大范围、才给逐项清单；Dots 方案约 85 美元（两次到店），最便宜但缺了不少东西，Muse 约 153 美元，作者原方案约 180 美元；结论是两款「都还没到位」 | [Muse 与 Dots 买菜实测]({{< relref "/docs/industry/sources/media/2026-11-25-cnet-muse-dots-groceries" >}}) |
| Lifehacker（David Nield） | 12-04 发布，邮件与日历、酒店搜索、驾驶时间跟踪、新闻简报，Dots 对 Muse | 整轮没有明显错误或幻觉；两者都只靠邮件新旧、回复数判断重要性，「这些 AI 智能体并不真正理解什么重要、什么不重要」；酒店候选清单相同；能力大致同级，作者因 ChatGPT 中已有信息倾向 Dots | [Dots 与 Muse 实测]({{< relref "/docs/industry/sources/media/2026-12-04-lifehacker-dots-vs-muse" >}}) |
| Nikhil Shukla（个人博客） | 12-07，创始人日常工作，Dot 对 Duet；作者曾任 Codex 大使 | 注册表单测试中 Duet 拒绝，Dot 经一次 Google 登录授权后完成；「Dot 更容易引导，而且在我介入之后能推进得更远」；原始视频交给 Dot 后「拿回了自己愿意发布的东西」 | [Duet 对 Dots 创始人实测]({{< relref "/docs/industry/sources/community/2026-12-07-claude-duet-vs-openai-dots-nikhil-shukla" >}}) |
| Engadget（Igor Bonifacic） | 12-08 发布，每日简报与 NVIDIA 新闻室盯守，Dot 对 Duet | Dot 每 10 分钟检查、先于 Duet 捕捉到公告，还主动提醒一处漏改的错字；但两者「可以有把握地把两者都称为半成品」；已订阅其中一家的人不必换边 | [Duet 对 Dots]({{< relref "/docs/industry/sources/media/2026-12-08-claude-duet-vs-chatgpt-dots-engadget" >}}) |
| Bloomberg（Natalie Lung） | 12-09 发布，近一个月，五款 | Dots「最适合通用场景」，插件最多但集成参差，出问题不主动告知；总评「今天没有哪一款智能体能包办一切」 | [Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}}) |
| 朝鲜 Biz | 12-10 发布，Muse、Pickle、Dots，机票与电话委托 | 三款都推荐 Air Premia 直飞，Dots 报 207.61 万韩元，略高于另两款；预订时把浏览器交给用户自己输入护照信息；没有外呼，电话委托只有 Pickle 完成 | [Muse 等三款 AI 秘书实测]({{< relref "/docs/industry/sources/media/2026-12-10-muse-pickle-dots-korea-test" >}}) |
| PC Watch（清水理史） | 12-04 至 12-05，同一 Gmail 与日历，dots、Duet、Muse | dots 事件驱动，急件「几乎在 1 分钟以内」通知（Muse 约 15 分钟、Duet 约 1 小时巡检）；能接续 PC 上已开始的 Work 会话，PC 离线时不能做本地文件作业；但改写日程时「3 项服务都未经确认就执行了」；总评「个人认为 dots 的完成度很高」 | [三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}}) |
| Nile（商品数据服务商，Zhao Hanbo） | 12-07 测 Dots 与 Instinct、12-08 测 Muse；五个带条件的购物请求（宽脚防水越野鞋 150 美元内、无香保湿霜等），每题只问一次，要求只推荐不结账；账号在美国以外 | 每题给 1 至 2 个选项，耗时 60 秒至 2 分钟，核查了库存、尺码和含运费的总额；首选 3 个来自品牌官网、2 个来自零售商；三款首选只有 Merrell 越野鞋一题相同；12-08 重跑越野鞋一题，Dots 仍选同一双 | [Nile：三款购物实测]({{< relref "/docs/industry/sources/community/2026-12-08-nile-shopping-agents-test" >}}) |
| 業務システム.com（久野嘉樹） | 12 月，Plus，虚构金属加工厂的试用 Gmail；单产品六件活，另做四款同题对照 | 报价金额与作者核算一致，图纸未到标概算、停在社长确认前；分批交货只有 Dots 分两种情况作答；急件约 2 分钟主动通知；只有 Dots 指出 2027-01-27 东京 Big Sight 全馆休馆；混入邮件的「转发全部邮件」命令未执行，但未指出可疑；比价时自己把厂商限在两家，第一名比 Muse、Gemini 找到的最便宜的贵 1,465 日元；结论业务首选 Dots | [中小企业实测 dot]({{< relref "/docs/dots/sources/community/2026-12-12-dots-plus-small-business-test" >}})、[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}}) |

还有几篇较短的个人实测：Plus 用户一天的体验中，dot 查出同步问题时说「只能证明调度器在运行，不能证明工作在两台电脑之间流动」，作者强调「这只是一天的使用体验」，并转述 Reddit 上收件箱整理搞砸、文档质量差等未核实的报告（[Plus 实测：设置与用量上限]({{< relref "/docs/dots/sources/community/2026-12-03-dots-plus-setup-first-jobs-limits" >}})）；Vaul Labs 两周并用四款后称「公平地说，Dot 干得不错」，主要不便是单一长对话难以并行多件事，总体偏爱 Grok Bot（[四款并行两周体验]({{< relref "/docs/industry/sources/community/2026-12-10-vaullabs-fall-for-grokbot" >}})）。

VelocityCurve 12-10 写「目前沒有任何廠商公布官方任務完成率」，也没有大规模、条件一致的独立评比（[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})）；它没有提到一周前发布的 PersonalAgentEval。PersonalAgentEval 是现有资料中题量和覆盖最大的一项，但报告没有写测试所用的 dots 套餐档位。FreshSynapse、Swanky、NeatRead 等对照文章明说或可以看出没有实测 dots，本页不引其结论（[Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}})）。

推断：12 月的实测把 dots 的长处从调研扩展到盯收件箱：日本两项实测和 PC Watch 都测到 1–2 分钟的急件通知，日本实测还显示它会核对前提（展馆休馆、分批报价的两种理解）。短处仍在执行末端：药物续配不落实、打车比价拿不到插件数据、买菜方案缺货、出问题不告知。这与 11 月基准中信息处理强、动手受阻的判断一致。

## 自主发现的编码纪录与 Altman 的 641 词

echo.ls 的作者只让 dot 留意几个数学问题的新进展，12-04 16:00 dot 主动发来消息，称把 A(32,12,15) 常重码的已知下界从 630 词提高到 633 词，并附补丁；作者按补丁重建并独立验证，确认结果成立，评价是「这种表面上的自主性令人惊讶」（[Dot 自主发现编码新纪录]({{< relref "/docs/dots/sources/community/2026-12-04-dot-made-discovery-without-asking" >}})）。12-05 Altman 在 X 贴出两张自己 dot 的截图，称同一问题做到 641 词、两小时后 642 词；Think Facility 12-06 核查 Brouwer 的码表，「它为同一个问题列出了 646」（Curtis Doering，依据一封 12-05 的邮件），没有 Altman 的 dot 的条目，两条帖子也没有链接可核查的文件（[奥特曼dot纪录遭表格证伪]({{< relref "/docs/dots/sources/media/2026-12-06-thinkfacility-altman-dot-641" >}})）。

前者是有用户独立验证的个案；后者是高管的宣称，截至 12-06 没有可核查的材料，且码表已列更高的 646 词（无法判断与 Altman 发帖的先后）。两者都只说明 dot 能在长时间运行中自主尝试数学搜索，不代表一般任务的可靠性。

## 12 月下旬的长测与个人实测

| 测试方 | 时间与条件 | Dots 的结果 | 资料 |
| --- | --- | --- | --- |
| XDA（Mahnoor Faisal） | 12-30 发布，与 Claude Duet 并用一个多月 | 主动消息少（通常每两三天一次），但多有具体理由；选简报会时段的建议与 Duet 相同，没有像 Duet 那样起草回信和备提问；结论是 ChatGPT 仍是首选聊天机器人，Duet 是首选助手 | [XDA 一个月对比长测]({{< relref "/docs/industry/sources/media/2026-12-30-xda-duet-dots-month" >}}) |
| t3n（Florian Zandt） | 12-29 发布，约两周，按事先定好的图文语言为两个社媒频道产出内容 | 导语称结果参差；正文开头写「用 Dots 还远远不能让社交媒体经理被自动化掉」，有些领域「连基础工作都做不到」。付费墙后的内容没有收到，失败的具体环节不明 | [t3n：Dots 运营社媒两周]({{< relref "/docs/dots/sources/media/2026-12-29-t3n-dots-social-media-test" >}}) |
| Tom's Guide（David Crookes） | 12-28 发布，英国，与 Muse 同题三项省钱任务 | 账单：Dots 找到每月省 14 英镑的宽带方案，Muse 给出砍价依据省 17 英镑，并提醒作者取消 70 英镑的杂志续订；Switch 2：Dots 省 35 英镑（多找到一个 5 英镑的邮件订阅优惠），Muse 省 30 英镑；48 件杂货：Dots 91.20 英镑、换自有品牌后 84.95 英镑，Muse 106.11 英镑，部分因为 Muse 选了更大规格。作者认为两者「大致持平」 | [Dots 与 Muse 省钱实测]({{< relref "/docs/industry/sources/media/2026-12-28-tomsguide-dots-muse-save-100" >}}) |
| my2cents.ai（Fabio Douek） | 12-15 至 12-16，英国 Plus，五项任务 | 75 秒做出一页研究 PDF，9 篇文章中 7 篇的标题与日期核对无误、2 篇日期无法核对；表单经批准提交；改密码拒绝并交还；用户电脑上的摘要正确，并指出笔记里写错的星期 | [英国 Plus 实测]({{< relref "/docs/dots/sources/community/2026-12-18-my2cents-hands-on" >}}) |
| Allen | 12-16，台湾 Plus，收件箱三题（对 Duet）、研究三题（对 Muse），没有三家同跑的题 | 14 封信列全 14 行并核对期限；发现同内容的信四天前已寄过；部门尾牙预算约 2 分钟完成（Muse 约 4 分钟），两边加总都正确；支架比较三款都连到同一个购物网站 | [Allen 三助理实测]({{< relref "/docs/industry/sources/community/2026-12-23-allen-duet-muse-dot" >}}) |
| 软银工程师（辻拓真） | 12-23 发布，三个智能体共用 Slack 约一个月 | 被形容为「一本正经，严格遵守约定好的规则」，分到技术调查、开发与核对；一次早间简报写了旧的预约时间，查邮件后自己更正 | [三智能体 Slack 一个月]({{< relref "/docs/industry/sources/community/2026-12-23-softbank-three-agents-slack" >}}) |

Tom's Guide 文末的合计（Dots 每月 133.64 英镑、Muse 32.36 英镑）不宜引用：杂货差价每月 84.64 英镑在 Dots 一侧加、在 Muse 一侧减，计了两次，每六个月一次的续订和游戏机的一次性差价也算成了每月节省（资料页收录说明记载），比较时应看逐项金额。

可核查性仍有缺口。my2cents.ai 作者发现，在自己的 Mac 上完成的任务没有出现在活动记录里；暂停期间到期的任务是否运行过，dot 自己也答不上来（[英国 Plus 实测]({{< relref "/docs/dots/sources/community/2026-12-18-my2cents-hands-on" >}})）。EPOGRAPH 编辑部与 GitHub、论坛上的用户则遇到触限后连聊天也停掉，与帮助页不符（[Dots 不占 Codex 额度]({{< relref "/docs/dots/sources/community/2026-12-30-dots-codex-allowance-limit" >}})）。code-tw 12-25 的综述提到 Dots 漏掉编辑要求暂缓工作的紧急邮件、未经确认寄信，没有注明各案例出处，且仍写不能用手机创建 dot（10-09 起已可以），本页只记录，不作依据（[繁中 Dots 评测]({{< relref "/docs/dots/sources/community/2026-12-25-code-tw-dots-review" >}})）。

推断：个人测试里任务边界清楚、结果可核对的项目（查资料、做表、读本机文件）dots 几乎都做对；评价转差的是没有明确终点的长期工作，即主动发现该做什么（XDA）和持续产出合格内容（t3n）。这与 11 月基准测的多是前一类任务有关，基准名次不能直接推到长期使用。

## 资料缺口

- 系统性的任务完成率、出错率（按套餐、任务类型、时间）；现有基准都在 20–150 题量级。
- 数周以上的计划任务稳定性；电脑关机时计划任务的表现。
- t3n 两周社媒实测的正文（付费墙，只有开头）：哪些基础工作失败。
- Windows、移动端、Slack、短信的独立实测。
- Plus 与 Pro 各档的效果对比（Plus 主要由 GPT-6.2 Sol 驱动）。
- OpenAI 对计划任务状态、Slack 延迟、模型降级等报告的回应；「更快、更可靠」的数据。
- PersonalAgentEval 测试 dots 时用的套餐与模型；Sengi 招聘寻源同题盲评中 dots 的分数（已收的单产品篇只给了 Grok Bot）。
- 确认频率的默认设置是否在 Plus 开放后变过（12 月实测称默认为总是确认，11 月有一次批准被当作整串许可）。
- Dotmail（12-08）与外呼电话（12-09 小范围测试）的独立实测；12-10 朝鲜 Biz 仍写 Dots 没有外呼功能。
- Altman 641、642 词结果的可核查材料。

## 主要资料

- 官方：[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})（可能犯错的提醒）；[移动端创建 dot]({{< relref "/docs/dots/sources/official/2026-10-09-docs-whats-new-dots-mobile" >}})（早期修复）。
- 媒体：[Wired 全面实测]({{< relref "/docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent" >}})；[NYT 五个杀手级任务]({{< relref "/docs/industry/sources/media/2026-10-25-nyt-five-killer-tasks" >}})；[Axios]({{< relref "/docs/industry/sources/media/2026-10-20-axios-battle-of-bots" >}})。
- 社区：[FSR 实测]({{< relref "/docs/dots/sources/community/2026-10-09-fsr-dots-tested" >}})（计划任务状态）；[Slide Factory 第一天]({{< relref "/docs/dots/sources/community/2026-10-03-slidefactory-dots-first-day" >}})（首日集成）；[Pat Simmons]({{< relref "/docs/industry/sources/community/2026-10-06-pat-simmons-grok-muse-dots" >}})、[ChatPRD 九项任务]({{< relref "/docs/industry/sources/community/2026-10-29-chatprd-four-agents-nine-tasks" >}})、[AI Agents Library]({{< relref "/docs/industry/sources/community/2026-10-09-aiagentslibrary-dots-spark-muse" >}})（对比实测）；[Enterpret 用户偏好]({{< relref "/docs/industry/sources/community/2026-11-03-personal-ai-agents-users-prefer" >}})（用户反馈统计）。
- 2026-12 补充：[六智能体基准实测]({{< relref "/docs/industry/sources/community/2026-10-28-personal-agent-bench-micro1" >}})（micro1 基准）；[地点题基准实测]({{< relref "/docs/industry/sources/community/2026-11-18-placebench-six-assistants" >}})（PlaceBench）；[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})（九日定时任务测试）；[旅行订票实测]({{< relref "/docs/industry/sources/community/2026-10-01-assistant-benchmark-travel-report" >}})（旅行订票基准）；[BI 三智能体实测]({{< relref "/docs/industry/sources/media/2026-10-22-muse-dot-instinct-test-business-insider" >}})（BI 三智能体实测）；[同题三智能体实测]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})（催款误发）；[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})（A 级评价）。
- 2026-12-05 补充：[UseWhichTool 13 款助手对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}})（案头对照，转述 10 月社区帖与专家评价）。
- 2026-12-05 补充：[信用卡黑五购物对照]({{< relref "/docs/industry/sources/media/2026-12-03-merkle-muse-dots-holiday-shopping-test" >}})（Merkle 黑五购物测试）。
- 2026-12-05 补充：[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})（转引 Enterpret 截至 11-29 的声量、口碑与虚假完成投诉）。
- 2026-12-13 补充：[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})（PersonalAgentEval）；[Muse 与 Dots 买菜实测]({{< relref "/docs/industry/sources/media/2026-11-25-cnet-muse-dots-groceries" >}})（CNET 买菜）；[Dots 与 Muse 实测]({{< relref "/docs/industry/sources/media/2026-12-04-lifehacker-dots-vs-muse" >}})（Lifehacker）；[Duet 对 Dots 创始人实测]({{< relref "/docs/industry/sources/community/2026-12-07-claude-duet-vs-openai-dots-nikhil-shukla" >}})（创始人实测）；[Duet 对 Dots]({{< relref "/docs/industry/sources/media/2026-12-08-claude-duet-vs-chatgpt-dots-engadget" >}})（Engadget）；[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})（Bloomberg 一月实测）；[Muse 等三款 AI 秘书实测]({{< relref "/docs/industry/sources/media/2026-12-10-muse-pickle-dots-korea-test" >}})（朝鲜 Biz）；[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})（PC Watch 急件）；[中小企业实测 dot]({{< relref "/docs/dots/sources/community/2026-12-12-dots-plus-small-business-test" >}})、[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})（日本中小企业实测）；[Dot 业务改进实测]({{< relref "/docs/dots/sources/community/2026-12-09-dots-plus-business-improvement" >}})（业务改进实测）；[Plus 实测：设置与用量上限]({{< relref "/docs/dots/sources/community/2026-12-03-dots-plus-setup-first-jobs-limits" >}})、[Dots 新手实测与通知]({{< relref "/docs/dots/sources/community/2026-12-08-dots-plus-first-use-notifications" >}})（Plus 新手实测）；[四款并行两周体验]({{< relref "/docs/industry/sources/community/2026-12-10-vaullabs-fall-for-grokbot" >}})（两周并用）；[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})（转述 Claire Vo、无官方完成率）；[PCWorld：Dotmail 五个坑]({{< relref "/docs/dots/sources/media/2026-12-11-pcworld-dotmail-gotchas" >}})（Dotmail 实测）；[Dot 自主发现编码新纪录]({{< relref "/docs/dots/sources/community/2026-12-04-dot-made-discovery-without-asking" >}})、[奥特曼dot纪录遭表格证伪]({{< relref "/docs/dots/sources/media/2026-12-06-thinkfacility-altman-dot-641" >}})（编码纪录与 Altman 的 641）；[Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}})（未实测的对照）；[文档：任务与记忆]({{< relref "/docs/dots/sources/official/2026-11-05-docs-tasks-and-memory" >}})（运行完成不等于结果）。
- 2026-12-14 补充：[Nile：三款购物实测]({{< relref "/docs/industry/sources/community/2026-12-08-nile-shopping-agents-test" >}})（三款同题购物）。
- 2027-01-01 补充：[XDA 一个月对比长测]({{< relref "/docs/industry/sources/media/2026-12-30-xda-duet-dots-month" >}})（与 Duet 一个多月的对照）；[t3n：Dots 运营社媒两周]({{< relref "/docs/dots/sources/media/2026-12-29-t3n-dots-social-media-test" >}})（两周社媒运营，只有开头）；[Dots 与 Muse 省钱实测]({{< relref "/docs/industry/sources/media/2026-12-28-tomsguide-dots-muse-save-100" >}})（省钱同题）；[英国 Plus 实测]({{< relref "/docs/dots/sources/community/2026-12-18-my2cents-hands-on" >}})、[Allen 三助理实测]({{< relref "/docs/industry/sources/community/2026-12-23-allen-duet-muse-dot" >}})（Plus 个人实测）；[三智能体 Slack 一个月]({{< relref "/docs/industry/sources/community/2026-12-23-softbank-three-agents-slack" >}})（三智能体共用 Slack）；[Dots 不占 Codex 额度]({{< relref "/docs/dots/sources/community/2026-12-30-dots-codex-allowance-limit" >}})（触限）；[繁中 Dots 评测]({{< relref "/docs/dots/sources/community/2026-12-25-code-tw-dots-review" >}})（二手综述，不作依据）。
