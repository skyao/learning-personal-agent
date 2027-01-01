---
title: "Claude Duet：开放与价格"
linkTitle: "开放与价格"
weight: 100
analyzedAt: 2027-01-01
sourcesUntil: 2027-01-01
description: >
  Claude Duet 于 2026-12-10 退出研究预览、取消候补名单，在 153 个国家（按账单国家，EEA、英国、瑞士除外）随 Pro、Max、Ultra、Team 提供，Team 12-17 起默认开启，Enterprise 私有 beta；仍不另收费，与聊天、Claude Code 共用套餐限额，官方用每周 500 美元的推广额度（11 月一轮限美国，12 月一轮扩到所有支持国家，均至 2027-01-08）承担大部分用量。
---

## 概要

- 开放范围在 12-10 一次放开：10-21 发布时只对美国的付费订阅者开放候补名单，11-26 前后扩到印度、印度尼西亚、巴西、日本；12-10 官方宣布 Duet 退出研究预览、不再需要候补名单，帮助文档称在 153 个国家可用，按付费套餐的账单国家判定，EEA、英国、瑞士除外，免费档不能用。
- Team 的口径之争在 12-10 结束：Pro、Max、Ultra、Team 都包含 Duet，Team 由所有者开关，12-17 起在支持国家默认开启；Enterprise 只能经销售申请私有 beta。
- 定价方式没有变：Duet 不另收费，入门仍是 Claude Pro 每月 20 美元；它没有自己的额度，与聊天、Claude Code 共用套餐限额。12-10 起帮助文档改为晨报、检查等后台工作只计每周限额、不计五小时限额；达到限额时后台工作暂停，其余工作只在开启用量额度时继续。
- 推广额度从补偿老用户变成面向所有支持国家：11 月一轮只给 11-23 前已在名单上的美国账号；12-10 起第二轮覆盖所有支持国家的个人套餐与 Team 成员，均为每周 500 美元、至 2027-01-08，新一轮部分账号每 24 小时限 75 美元。12 月的实测者多半在用推广额度，一天折合几美元到二十多美元不等。
- 12 月下旬有了逐次读数的成本实测：LabHounds 的 Pro 账号三项网页查价各花 1.79 至 4.72 美元额度；不发消息时每天仍消耗约 8 美元，停掉全部定时任务后约 26 小时消耗为 0。空闲时的消耗来自后台和定时任务，不是 Duet 开着本身（[LabHounds 成本实测]({{< relref "/docs/claude-duet/sources/community/2026-12-15-labhounds-cost-review" >}})）。
- 官方仍没有公布推广结束后的安排，也没有公布每档套餐能跑多少任务。有用户明说推广结束后可能不再用，研究预览期发放的限额重置 12-15 到期。

## 开放范围：从美国候补名单到 153 个国家

| 时间 | 范围 | 资料 |
| --- | --- | --- |
| 2026-10-21 发布 | 研究预览，候补名单，美国的 Pro、Max、Ultra 订阅者；Team、Enterprise 计划以后引入 | [推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})、[帮助：入门]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}}) |
| 2026-11-13 | Duet 团队负责人 Karan Ahuja 称候补名单上的每一位美国订阅者都已收到邀请（据社区作者转述） | [Duet 三周长测]({{< relref "/docs/claude-duet/sources/community/2026-11-15-claude-duet-three-week-test" >}}) |
| 2026-11-25（周三） | 扩到印度：Pro、Max、Ultra 用户经候补名单，Team 公开测试，企业客户私有测试（媒体报道） | [Duet 印度上线]({{< relref "/docs/claude-duet/sources/media/2026-11-25-businessline-duet-india-team-beta" >}}) |
| 2026-11-26 前后 | 帮助文档的开放地区由美国扩为美国、印度、印度尼西亚、巴西、日本，邀请可来自候补名单或现有用户（帮助页 11-26 修改，资料库 11-28 发现）；产品页同期改为五国 | [帮助：入门]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})、[产品页]({{< relref "/docs/claude-duet/sources/official/2026-11-05-product-page" >}}) 的 dateNote |
| 2026-12-10 | 退出研究预览，无候补名单；Pro、Max、Ultra、Team，iOS、Android、Mac、网页；官方文章称 150 多个国家，帮助文档称 153 个国家，EEA、英国、瑞士除外；Enterprise 可申请私有 beta | [工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})、[退出研究预览日志]({{< relref "/docs/claude-duet/sources/official/2026-12-10-out-of-research-preview" >}})、[帮助：入门]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})、[产品页]({{< relref "/docs/claude-duet/sources/official/2026-11-05-product-page" >}}) |
| 2026-12-17 | 支持国家的 Team 套餐默认开启 | [退出研究预览日志]({{< relref "/docs/claude-duet/sources/official/2026-12-10-out-of-research-preview" >}})、[帮助：入门]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}}) |

12-10 帮助文档写明，能否使用取决于付费套餐在哪个国家计费，而不是人在哪里；国家名单列在帮助页末尾，含美国、加拿大、巴西、印度、印度尼西亚、日本、韩国、台湾、澳大利亚等（[帮助：入门]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})；ComputingForGeeks 也这样转述，[Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}})）。不能用的情形是免费套餐、账单在英国、瑞士或 EEA、Enterprise 未申请私有 beta、Team 尚未开启（[帮助：入门]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。官方称正在努力把 Duet 带到 EEA、英国和瑞士，没有给出日期（[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})）；innovaTopia 12-13 核对时这三地仍不在范围内（[Innovatopia 两日实测]({{< relref "/docs/claude-duet/sources/media/2026-12-13-innovatopia-duet-two-day-test" >}})）。vanja.io 的作者指出，更新日志没有给这次变化标阶段，「退出研究预览是比 GA 更弱的说法」（[Duet 与 Claude Code]({{< relref "/docs/claude-duet/sources/community/2026-12-10-duet-and-claude-code" >}})）。

开放后各地的个例：CyberQ 赛博客 12-11 用台湾的 Max 账号测试（[CyberQ 台湾注入实测]({{< relref "/docs/claude-duet/sources/media/2026-12-11-cyberq-taiwan-prompt-injection-test" >}})），Coolkid AI Lab 称其台湾账号直接可用、不用候补（[Coolkid Duet 实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-coolkid-duet-review" >}})）；AI Pathway 称 Duet 12-10 落地澳大利亚、次日就能用（[Duet 接 Xero 实测]({{< relref "/docs/claude-duet/sources/community/2026-12-09-duet-xero-aipathway" >}})）。研究预览期间也有官方范围之外的个例：一位法国作者获邀（[Duet 三周长测]({{< relref "/docs/claude-duet/sources/community/2026-11-15-claude-duet-three-week-test" >}})）；Vaul Labs 的英国作者用了大约一周后被收回（[四款并行两周体验]({{< relref "/docs/industry/sources/community/2026-12-10-vaullabs-fall-for-grokbot" >}})）。日本的社区作者称 11-26 起按顺序发邀请（[note Duet 对 Muse 前篇]({{< relref "/docs/industry/sources/community/2026-12-11-note-duet-vs-muse-morning-brief" >}})、[Qiita Duet 盯守与手机开发]({{< relref "/docs/claude-duet/sources/community/2026-12-09-qiita-duet-advent-watch-todo" >}})）。

候补名单阶段的条件与等待时间（12-10 起不再适用）：所用邮箱要与付费套餐的 Claude 账号一致，填写手机类型和一句话用途，收到批准邮件后在手机上扫码接受（[Jovin：重置 1 到 4 次]({{< relref "/docs/claude-duet/sources/community/2026-12-02-jovin-duet-usage-resets" >}})）。等待时间的个例：Inc. 的作者不到一天（[Duet 知道何时停手]({{< relref "/docs/claude-duet/sources/media/2026-10-30-inc-duet-knowing-when-to-stop" >}})），Max 用户 Taylor 约 48 小时（[Taylor 拆解]({{< relref "/docs/claude-duet/sources/community/2026-11-13-claude-duet-teardown-blind-developer" >}})），日本的 note 作者约 5 天（[Duet 首日试用四优点]({{< relref "/docs/claude-duet/sources/community/2026-12-01-duet-first-day-four-points" >}})），Alarcon 八天（[Alarcon：第一天]({{< relref "/docs/claude-duet/sources/community/2026-10-29-chris-alarcon-first-day" >}})），Mike Murphy 约两周（[Mike Murphy：设置指南]({{< relref "/docs/claude-duet/sources/community/2026-11-25-claude-duet-setup-guide" >}})）。Jovin 用印度的 Pro 账号、没有美国账单地址也没用 VPN 获得邀请（[Jovin：重置 1 到 4 次]({{< relref "/docs/claude-duet/sources/community/2026-12-02-jovin-duet-usage-resets" >}})）。

时点差异导致多产品对照说法不一。12-10 之前成稿、写候补名单的资料：Engadget 12-08 仍写候补名单只对美国的 Pro 与 Max 开放（[Duet 对 Dots]({{< relref "/docs/industry/sources/media/2026-12-08-claude-duet-vs-chatgpt-dots-engadget" >}})），Bloomberg、UseWhichTool、Beyond、PC Watch 写五国候补或邀请制预览（[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})、[13 款助手对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}})、[十款常驻智能体对照]({{< relref "/docs/industry/sources/community/2026-12-03-beyond-chatbot-always-on-agents" >}})、[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})），12-10 当天发布的维络曲线 Velocity Curve 初版也写五国候补，12-13 起更正为台湾已开放、Team 已开放（[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}}) 的更新记录）。12-11 之后的资料改为 153 国、无候补：Toolcolumn 12-11 版（[七款智能体套餐对照]({{< relref "/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan" >}})）、Top5Apps 12-11 版（[Top5Apps]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})）、NeatRead（[NeatRead 四款实测对照]({{< relref "/docs/industry/sources/community/2026-12-12-neatread-duet-dots-muse-grok" >}})）。引用对照文章时应看核查日期。

## Team 与 Enterprise：12-10 起写进官方开放范围

12-10 之前各资料对 Team 的说法不一：产品页 FAQ 写 Team 与 Enterprise「尚未包含」（[Duet 印度上线]({{< relref "/docs/claude-duet/sources/media/2026-11-25-businessline-duet-india-team-beta" >}}) 的收录说明）；11-26 版帮助文档的暂不支持的只剩 Enterprise（[帮助：入门]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}}) 的 dateNote）；11 月推广额度条款把 Team 列为合格套餐（[帮助：推广额度]({{< relref "/docs/claude-duet/sources/official/2026-11-23-help-promotional-credit" >}})）；BusinessLine 称印度 Team 公开测试、企业私有测试（[Duet 印度上线]({{< relref "/docs/claude-duet/sources/media/2026-11-25-businessline-duet-india-team-beta" >}})）。

12-10 起官方口径一致：
- Team：Pro、Max、Ultra、Team 都包含 Duet，Team 还须组织已开启（[帮助：入门]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})、[产品页]({{< relref "/docs/claude-duet/sources/official/2026-11-05-product-page" >}})）。支持国家的 Team 于 12-17 默认开启；在此之前所有者可在「组织设置 > 产品 > Claude Duet」选「立即启用」或「保持禁用」，不做选择就在 12-17 开启；关闭了网络出口或开启了受信任设备的组织不会自动开启（[帮助：入门]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。
- Enterprise：私有 beta，经客户团队或销售申请（[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})、[帮助：入门]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）；Mac 版帮助页也写私有 beta 的 Enterprise 可用（[帮助：Mac 版安装使用]({{< relref "/docs/claude-duet/sources/official/2026-12-10-help-install-use-mac" >}})）。
- 购物功能仍有地域限制：Link 和 Shop Pay 只在美国的 Pro、Max、Ultra 可用（[帮助：入门]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）；Mac 上的日历与提醒事项、Shop Pay 也只限美国的个人套餐（[帮助：Mac 版安装使用]({{< relref "/docs/claude-duet/sources/official/2026-12-10-help-install-use-mac" >}})）。

ComputingForGeeks 用 Team 账号实测：点「立即启用」后，云端浏览器、访问成员的历史聊天、Claude Code 会话、Cowork 任务都默认开，成员的私有项目和主动工作的用量额度默认关；作者建议所有者在 12-17 前自己做选择，「别让日期替你做决定」（[Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}})）。Team 上 Duet 可访问哪些数据，另见 [安全]({{< relref "/docs/claude-duet/analysis/security" >}})。

企业管理的另一面：UC Today 指出企业 IT 看不到员工个人账户上运行的 Duet 这类智能体（[UC Today 11-18]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}})）；DEV Community 的作者称个人 Pro、Max 账号连接工作邮箱是「影子智能体」问题（[DEV：先开口的控制权]({{< relref "/docs/claude-duet/sources/community/2026-11-14-devto-claude-duet-control" >}})）。Team 开放后，组织可以统一开关，但个人账号连接工作邮箱的情形不受影响。

## 不另收费，但与聊天、Claude Code 共用限额

价格口径没有变，只是去掉了「研究预览期间」的限定：12-10 起帮助文档写 Duet 在 Pro、Max、Ultra 和 Team 套餐上可用、不另收费（[帮助：入门]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）；官方文章称 Duet 的工作与 Claude 和 Claude Code 使用相同的限额，搭建财务模型这类复杂任务比一次普通对话消耗更多（[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})）。产品页 FAQ 写它使用套餐的限额，「包括主动工作所用的限额」（[产品页]({{< relref "/docs/claude-duet/sources/official/2026-11-05-product-page" >}})）。

12-10 帮助文档对限额的写法有变化（[帮助：入门]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}}) 及其 dateNote）：

- 后台工作只计每周限额：晨报和检查「计入你的每周限额，但不计入你的五小时限额」。dateNote 把这一条记为 12-10 的改动；此前的官方资料只写后台工作也计入套餐限额、可能更早触顶，没有区分两种限额（[学院教程：主动处理日常任务]({{< relref "/docs/claude-duet/sources/official/2026-11-30-use-claude-duet-proactively-handle-tasks" >}})）。
- 达到限额时：晨报和检查暂停到限额重置，其他工作（含例行程序）只在开启用量额度时继续；Team 管理员还可以让晨报和检查使用用量额度。
- 模型按套餐区分（12-21 起 Pro 也可选模型和投入程度，见[模型]({{< relref "/docs/claude-duet/analysis/models" >}})）：Pro 和 Team Standard 席位固定用 Claude Opus 5.5；Max、Ultra 和大多数 Team Premium 席位可切换到 Claude Fable 5.2 或选努力程度，二者消耗限额更快。

各档价格（第三方据厂商价格页整理）：Pro 每月 20 美元（按年付每月 17 美元），Max 100 美元，Ultra 200 美元，Free 不含 Duet（[七款智能体套餐对照]({{< relref "/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan" >}})、[四款横评：谁值得付费]({{< relref "/docs/industry/sources/community/2026-12-02-dots-muse-duet-grok-bot-compared" >}})）。Toolcolumn 12-11 版称所比较的七款都没有公布每个套餐固定的智能体任务数，Duet 等五款「继承母套餐的限额或信用额度」（[七款智能体套餐对照]({{< relref "/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan" >}})）。Alarcon 称 Max 的用量为 Pro 的 5 倍、Ultra 每周限额为 Pro 的 10 倍（[Alarcon：第一天]({{< relref "/docs/claude-duet/sources/community/2026-10-29-chris-alarcon-first-day" >}})），官方 Duet 资料没有这些数字。

用量实际有多大，只有用户自报，口径不一：

| 资料 | 套餐 | 消耗 |
| --- | --- | --- |
| [Duet 短臂私人助理]({{< relref "/docs/claude-duet/sources/community/2026-11-08-duet-review-short-arms" >}})（11-08） | — | 几天后周限额用到 23%，其中 Duet 占 17%（约一周的 4%）；租车搜索在被拦截的网站上反复重试后，Duet 约占一周的 7% |
| [Natalie Walls：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-13-natalie-walls-first-day" >}}) | 20 美元套餐 | 第一天的工作（数据库迁移、网站改动等）用掉每周额度约 75% |
| [Zapier 上手实测]({{< relref "/docs/claude-duet/sources/community/2026-11-04-zapier-what-is-claude-duet" >}}) | — | 头两天测试用光全部会话限额；应用没有明确告知用的是 Pro 套餐限额 |
| [找找AI：一周邮箱]({{< relref "/docs/claude-duet/sources/community/2026-11-20-zhaozhaoai-duet-email-week" >}}) | Pro | 后台每天检查一次邮箱，三天消耗约相当于平时用 Claude 聊天一周 |
| [Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}}) | Pro | 本周第二天已用 19% |
| [Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}})（转述 Feedback Bench、r/ClaudeDuet 的自报） | Pro、Max | 一次晨报约占 Pro 周限额 2%；做 3 个仪表盘花掉 Pro 70% 以上；每五分钟查一次邮件一夜用掉 Max 周限额 40%；约 13 项后台任务约占一周 6%；写代码触到限额时 Duet 也不可用 |
| [note Duet 一天后篇]({{< relref "/docs/industry/sources/community/2026-12-11-note-duet-one-day-projects" >}})（12-11，推广额度计） | — | 简报和几个短测试，一天约 22 美元，约为每周 500 美元的 5%；按项目分，消息占每周 2%，美股简报和晨间汇总各 1%，白天巡查不到 1% |

用量页也在变：週末起業ラボ的作者 12-04 称用量页只显示会话与整周占比和按模型的明细，找不到单独看 Duet 的办法（[Duet 三日试用]({{< relref "/docs/claude-duet/sources/community/2026-12-04-shumatsu-duet-three-days" >}})）；ComputingForGeeks 12-11 称设置 > 用量页已把一周分成 Claude Duet 与其他产品，但一周重度使用后页面仍写 Duet 份额为 0%，与对话串横幅的「已用掉每周限额的 75%」不一致，作者称「这个计量器明显滞后」（[Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}})）。Coolkid 也报告推广额度扣款要过几分钟才显示（[Coolkid Duet 实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-coolkid-duet-review" >}})）。

Kushal Banda 认为，对用 Claude 写代码的人，共用额度「才是真正的成本」（[Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}})）；Zoya Vasquez 称后台检查与日常对话共用额度，让 Duet「成了这批里最贵的一款」（[Zoya Vasquez：同题三智能体]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})）；Artificially Intimidating 的作者总结「Duet 帮忙的时候很便宜。卡住的时候就贵了」（[Duet 短臂私人助理]({{< relref "/docs/claude-duet/sources/community/2026-11-08-duet-review-short-arms" >}})）。ComputingForGeeks 称 Team 管理页警告「它比你套餐中聊天所用的用量更多」（[Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}})）。

## 限额重置：研究预览期的补偿，12-15 到期

| 版本 | 内容 | 资料 |
| --- | --- | --- |
| 早期（10 月下旬至 11 月中旬的转述） | 获准加入后得到一次完整的限额重置，覆盖五小时和每周两个窗口，可用至 2026-11-30 | [Alarcon：第一天]({{< relref "/docs/claude-duet/sources/community/2026-10-29-chris-alarcon-first-day" >}})、[TechRounder：信息防火墙]({{< relref "/docs/claude-duet/sources/community/2026-10-22-claude-duet-information-firewall" >}})、[DEV：先开口的控制权]({{< relref "/docs/claude-duet/sources/community/2026-11-14-devto-claude-duet-control" >}}) |
| 2026-11-10 前后的帮助文档 | Pro 三次，Max 与 Ultra 各一次；未用的 2026-12-15 过期 | [帮助：入门]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}}) 的 dateNote；[note.com：语音实务 14/17]({{< relref "/docs/claude-duet/sources/community/2026-12-01-duet-voice-office-test-14-17" >}})、[入门提示词 32 条提案]({{< relref "/docs/claude-duet/sources/community/2026-12-02-libecity-duet-32-proposals" >}}) 转述相同 |
| 11 月下旬的用户截图 | 印度 Pro 用户创建第一个频道后，重置次数从 1 次变为 4 次，新增 3 次 12-16 到期；另一位 Pro 用户显示 4 次，首次 12-11 到期 | [Jovin：重置 1 到 4 次]({{< relref "/docs/claude-duet/sources/community/2026-12-02-jovin-duet-usage-resets" >}})、[Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}}) |
| 2026-12-10 帮助文档 | 研究预览期间已添加的重置可在「设置 > 用量」使用，每次填满五小时和每周限额，未用的 12-15 过期；没有写退出预览后的新用户是否还有 | [帮助：入门]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}}) |

有用户报告只获得一次重置（12-15 前可用）（[Duet 首日试用四优点]({{< relref "/docs/claude-duet/sources/community/2026-12-01-duet-first-day-four-points" >}})）。到期日 12-15 与 12-16 相差一天，可能是时区或核查时间不同。Jovin 称 Anthropic 不保证每位候补名单用户都有额外重置（[Jovin：重置 1 到 4 次]({{< relref "/docs/claude-duet/sources/community/2026-12-02-jovin-duet-usage-resets" >}})）。

推断：12-10 起帮助文档只讲已发放的重置如何使用，新开放的用户改由 12 月推广额度承担用量，限额重置应是研究预览专用的手段，12-15 之后不再有。

## 推广额度：两轮并行（2026-11-23 至 2027-01-08）

官方先后推出两轮推广额度，12-10 起并行，持有 11 月额度的人不会获得 12 月这一份（[帮助：推广额度]({{< relref "/docs/claude-duet/sources/official/2026-11-23-help-promotional-credit" >}})、[帮助：12 月推广额度]({{< relref "/docs/claude-duet/sources/official/2026-12-10-help-promotional-credit-december" >}})）：

| 条款 | 11 月一轮（November offer） | 12 月一轮（December offer） |
| --- | --- | --- |
| 期间 | 2026-11-23 至 2027-01-08 23:59 PT（原定至 12-31，12-04 前后延长） | 2026-12-10 至 2027-01-08 23:59 PT |
| 资格 | 11-23 名单关闭前同时拥有 Duet 和付费套餐的美国账号；个人套餐与 Team，不含 Enterprise | 支持国家的个人 Pro、Max、Ultra，与有付费席位且已开启 Duet 的 Team 成员；不含 Enterprise、Team 试用、政府及公共部门 Team；开始后才符合条件的账户可能被加入 |
| 金额 | 每周 500 美元，总额最多 3,500 美元（原为 3,000 美元） | 每周 500 美元；部分账号每 24 小时最多 75 美元（自动决定、可变），有此限额时用满一周「通常需要七个周期」 |
| 覆盖 | Duet 内大部分工作，按不高于标准 API 费率计 | 同左，明确包括语音通话和自有任务中的编码 |
| 不覆盖 | Cowork、Duet 发起的 Claude Code 会话、fast mode、Pro 与 Team Standard 席位上的 Fable、需用量额度的长上下文 | 同左 |
| 领取 | 无需申领 | 打开 Duet 时自动生效，可能要几分钟才显示 |

两轮共同的规则（[帮助：推广额度]({{< relref "/docs/claude-duet/sources/official/2026-11-23-help-promotional-credit" >}})、[帮助：12 月推广额度]({{< relref "/docs/claude-duet/sources/official/2026-12-10-help-promotional-credit-december" >}})）：额度先于套餐限额使用，用完（或触及 24 小时限额）后改用套餐限额，只有开启了用量额度且套餐限额用完才扣用量额度；额度本身从不开启用量额度；按本人的每周重置周期发放，未用的不结转；Team 上额度归人不归席位；无现金价值，Anthropic 可随时更改或终止。12 月一轮另写明金额在所有国家都以美元计，失去 Duet 访问后额度停止「可能最多需要 13 小时」（[帮助：12 月推广额度]({{< relref "/docs/claude-duet/sources/official/2026-12-10-help-promotional-credit-december" >}})）。

11 月一轮的条款在 12 月改过三次（[帮助：推广额度]({{< relref "/docs/claude-duet/sources/official/2026-11-23-help-promotional-credit" >}}) 的 dateNote）：12-04 前后延期并把总额上调到 3,500 美元；12-07 起 Max 与 Ultra 的额度覆盖 Duet 内的 Claude Fable；12-10 标题加上「(November offer)」，Fable 覆盖扩到 Team Premium 席位，费率由按标准 API 费率改为按不高于标准 API 费率。

实测者看到的额度：

- CyberQ 赛博客的 Max 账号用量页多了一栏 Claude Duet 额度，每周 500 美元至 2027-01-08，测试用掉 9.71 美元；作者只看到 Max 的情形，无法确认 Pro 是否也有（[CyberQ 台湾注入实测]({{< relref "/docs/claude-duet/sources/media/2026-12-11-cyberq-taiwan-prompt-injection-test" >}})）。
- innovaTopia 的作者账号显示经邮件通知的每周 500 美元试用额度，初始设置与加规则用掉 1.78 美元，跑完两个任务后为 8.67 美元；作者称官方帮助里找不到这项额度（[Innovatopia 两日实测]({{< relref "/docs/claude-duet/sources/media/2026-12-13-innovatopia-duet-two-day-test" >}})）。
- Coolkid 的台湾账号显示「已使用 $0 / $500 USD」，清一次垃圾邮件扣 0.59 美元；作者对照的是 11 月一轮的条款，因此认为与官方说法不符（[Coolkid Duet 实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-coolkid-duet-review" >}})）。按 12 月一轮的条款，台湾账号符合资格，两者并不矛盾。
- note.com 的作者称 Duet 的用量由限时特典支付，平时的 Claude 额度没有减少（[note Duet 一天后篇]({{< relref "/docs/industry/sources/community/2026-12-11-note-duet-one-day-projects" >}})、[note Duet 对 Muse 前篇]({{< relref "/docs/industry/sources/community/2026-12-11-note-duet-vs-muse-morning-brief" >}})）；人蔘 Try Catch 的作者称额度「噴得滿快」（[四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}})）。

推断：两轮额度都按 API 价计、每周 500 美元，远超 Pro 每月 20 美元的订阅价。11 月一轮只覆盖名单关闭前的美国用户，像是对早期测试者的补偿；12 月一轮随退出研究预览一起推出、覆盖所有支持国家，作用变成为新用户承担试用期的成本，加上 24 小时 75 美元限额防止滥用。实测者一天几美元到二十多美元的消耗都远低于每周 500 美元，说明额度期间用户基本不会碰到套餐限额，真实的限额压力要到 2027-01-08 之后才会显现。

## 第三方的评价

- Toolcolumn 12-11 版称，对现有订阅者「较便宜的智能体是已经在套餐中的那款」；Claude Pro 与 ChatGPT Plus 同为每月 20 美元的入门档，Dots 全球可用（含 EEA、英国、瑞士），Duet 仍不含这三地（[七款智能体套餐对照]({{< relref "/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan" >}})）。
- 12-10 之前的评分以准入为主要扣分项：Chase Keating 11-30 的评分卡给 Duet「价格与准入」D，理由是候补名单只在少数国家开放（[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})）；MadRobot 12-02 的四款横评的 Duet 一节题为「最适合经营小生意，如果能排得上的话」（[四款横评：谁值得付费]({{< relref "/docs/industry/sources/community/2026-12-02-dots-muse-duet-grok-bot-compared" >}})）。12-10 之后这一扣分项已大半不成立，只剩欧洲三地。
- Engadget 12-08 称两款智能体都与平时的 Claude、ChatGPT 共享速率限制，用户可能仍得买更贵的订阅，并推测公司接近正式发布时 Duet 的入门档位可能变化（[Duet 对 Dots]({{< relref "/docs/industry/sources/media/2026-12-08-claude-duet-vs-chatgpt-dots-engadget" >}})）。
- 用户对推广结束后的态度：note.com 的作者说「照这个速度，特典结束后我可能不会继续用」，并认为 Muse 每月 3,499 日元的方案做更多事只用掉每周上限的三成左右（[note Duet 一天后篇]({{< relref "/docs/industry/sources/community/2026-12-11-note-duet-one-day-projects" >}})）；NeatRead 的作者称试 Duet「是因为钱」，要到额度结束后才知道是否会继续用（[NeatRead 四款实测对照]({{< relref "/docs/industry/sources/community/2026-12-12-neatread-duet-dots-muse-grok" >}})）。
- 其他产品的门槛：Dots 12-02 起随 Plus 20 美元全球开放，Tasks in Gemini 每月 19.99 美元起（[七款智能体套餐对照]({{< relref "/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan" >}})）。各产品详见 [Dots：开放与价格]({{< relref "/docs/dots/analysis/access-pricing" >}})。

## 套餐更名与「Ultra」出现的时间

10 月 30 日，Anthropic 把 Max 5x 改名为 Max（每月 100 美元），Max 20x 改名为 Ultra（每月 200 美元），价格不变（[Alarcon：第一天]({{< relref "/docs/claude-duet/sources/community/2026-10-29-chris-alarcon-first-day" >}})、[LaoZhang：入门成本对比]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}})）。Claude 发布说明 2026-10-21 的条目写「面向 Pro 和 Max 套餐」（[发布说明]({{< relref "/docs/claude-duet/sources/official/2026-10-21-relnotes-claude-duet-research-preview" >}})），之后的官方页面写 Pro、Max 和 Ultra；TechRounder（10-22）、DEV Community（11-14）仍只写 Pro 与 Max（[TechRounder：信息防火墙]({{< relref "/docs/claude-duet/sources/community/2026-10-22-claude-duet-information-firewall" >}})、[DEV：先开口的控制权]({{< relref "/docs/claude-duet/sources/community/2026-11-14-devto-claude-duet-control" >}})）。vanja.io 据产品页存档称 Ultra 在 11 月中旬加入、四国在 12 月初加入（[Duet 与 Claude Code]({{< relref "/docs/claude-duet/sources/community/2026-12-10-duet-and-claude-code" >}})），与更名日期和帮助文档 11-26 的修改时间不符，应是存档快照的时间。

## 12 月中旬用户报告的消耗

- 一位 Pro 用户一天的开发（规格、数据库与 API 设计、Docker 骨架、连接器）约耗 100 美元推广额度，约为每周免费额度的五分之一；他认为推广结束后 Duet 与 Claude Code 共用同一份 Pro 额度，届时宁愿用家里常开的机器按任务选模型，这台机器的电费他估算每月约 3–7 美元（[Medium：Duet 成本对照]({{< relref "/docs/claude-duet/sources/community/2026-12-13-medium-duet-vs-always-on-machine" >}})）。
- 台湾一个 Team 账号的用量页：周额度已用 76%，其中 Duet 占 3%，其余多为 Claude Code；十几则消息加一个云端会话的实测前后，周用量约增 1%。作者的结论是 Duet 本身很省，但与 Claude Code 抢同一个周额度（[Moksa：Duet 台湾实测]({{< relref "/docs/claude-duet/sources/community/2026-12-13-moksa-duet-taiwan-test" >}})）。
- 同一作者确认台湾账号能用 Duet，但仅限美国的 Mac 版日历与提醒事项整合、Link 与 Shop Pay 不能用（[Moksa：Duet 台湾实测]({{< relref "/docs/claude-duet/sources/community/2026-12-13-moksa-duet-taiwan-test" >}})）。

## 12 月下旬的成本实测：小任务几美元，空闲消耗来自定时任务

LabHounds 的作者用巴基斯坦的 Pro 账号，在每次操作前后读「设置 > 用量」，是目前最细的一份消耗记录（[LabHounds 成本实测]({{< relref "/docs/claude-duet/sources/community/2026-12-15-labhounds-cost-review" >}})，12-14 至 12-18，全部由推广额度支付，没有连接任何应用）：

| 项目 | 消耗 |
| --- | --- |
| 四个自动化工具的定价表 | 4.72 美元 |
| 带截图重新核对其中一家 | 1.79 美元 |
| 同一产品三个档位的价格 | 2.88 美元 |
| 发一条消息设置每日查价 | 约 3.14 美元（作者称可能偏高） |
| 每日查价运行一次 | 最多约 2.67 美元，与其他运行共用时间窗，拆不开 |
| 约 20.7 小时不发消息 | 7.19 美元，其中 1.89 美元找不到原因 |
| 约 47.5 小时不发消息、定时任务开着 | 16.70 美元，约每天 8.44 美元 |
| 约 26 小时不发消息、定时任务全停 | 0 美元 |

停用前在运行的是两项 Duet 自建的每日任务（检查每天三次、晨间简报一次）和作者设的查价。作者由此确认，空闲消耗来自定时与后台运行。文章的结论仍是「目前先跳过」，理由是小任务本身花得太多（[LabHounds 成本实测]({{< relref "/docs/claude-duet/sources/community/2026-12-15-labhounds-cost-review" >}})）。

其他实测者在推广额度下的消耗：

| 资料 | 消耗 |
| --- | --- |
| [Android Police 取代 Gemini]({{< relref "/docs/claude-duet/sources/media/2026-12-20-android-police-replacing-gemini" >}}) | 语音指导梦幻英超选人和修改小组件代码，不到一小时用掉 75 美元日限额中的 41.45 美元 |
| [Analytics Vidhya 实测]({{< relref "/docs/claude-duet/sources/community/2026-12-22-analytics-vidhya-review" >}}) | 第一周周中查看为 46.51 美元，大部分是普通聊天；整整一次回复盯守约占一周额度的 1% |
| [Duet 审计聊天实测]({{< relref "/docs/claude-duet/sources/community/2026-12-30-producing-paradise-duet-audit" >}}) | 审计约 310 个聊天、整理任务板、批量做轮播图与文章草稿，一周用掉约 400 美元 |
| [10 小时实测]({{< relref "/docs/claude-duet/sources/community/2026-12-14-sergio-10-hours" >}}) | 未给数字，称重度委派吃掉共享额度的速度明显快于普通聊天 |

推断：以 LabHounds 的读数粗算，只有两项默认任务加一项每日查价，一个月的空闲消耗按 API 价计约 250 美元，远高于 Pro 每月 20 美元的订阅价。推广额度结束后这部分改计每周限额，会占掉 Pro 限额的多大比例，没有人测过。作者的建议与 Producing Paradise 相同：1 月 8 日前检查「任务 > 定时」，停掉不需要的例行程序（[LabHounds 成本实测]({{< relref "/docs/claude-duet/sources/community/2026-12-15-labhounds-cost-review" >}})、[Duet 审计聊天实测]({{< relref "/docs/claude-duet/sources/community/2026-12-30-producing-paradise-duet-audit" >}})）。Producing Paradise 问 Duet 该停什么，它建议停掉自己每天五次的检查，并只能指出这些检查产出过一条帖子（[Duet 审计聊天实测]({{< relref "/docs/claude-duet/sources/community/2026-12-30-producing-paradise-duet-audit" >}})）。

两处时点差异：Analytics Vidhya 称 11 月一轮额度 12-31 结束（[Analytics Vidhya 实测]({{< relref "/docs/claude-duet/sources/community/2026-12-22-analytics-vidhya-review" >}})），帮助页 12-04 前后已延至 2027-01-08（[帮助：推广额度]({{< relref "/docs/claude-duet/sources/official/2026-11-23-help-promotional-credit" >}})）；Android Police 写 1 月 9 日之前（[Android Police 取代 Gemini]({{< relref "/docs/claude-duet/sources/media/2026-12-20-android-police-replacing-gemini" >}})），与太平洋时间 1 月 8 日 23:59 是同一时刻的不同时区写法。

## 12 月下旬的开放口径

- 英国仍不可用：英国买家指南 12-28 核对，Duet 在 153 国推出，但英国、EEA、瑞士计费的套餐不能用，「在别处订阅也无济于事」；同文列 Team 每席位 20 至 25 美元（[英国买家指南]({{< relref "/docs/industry/sources/community/2026-12-28-uk-buyers-guide" >}})）。Producing Paradise 12-30、Anish Patil 12-22 的说法相同（[Duet 审计聊天实测]({{< relref "/docs/claude-duet/sources/community/2026-12-30-producing-paradise-duet-audit" >}})、[一周邮件日历长测]({{< relref "/docs/claude-duet/sources/community/2026-12-22-anish-week-email-calendar" >}})）。
- 台湾：Allen 12-12 用 Pro 试用期账号在网页版实测可用，免费账号找不到 Duet（[Allen 三助理实测]({{< relref "/docs/industry/sources/community/2026-12-23-allen-duet-muse-dot" >}})）。Claude Pro 的试用期也能用 Duet，此前资料没有提到。
- 保存登录 beta 只在美国的 Pro、Max、Ultra 逐步推出（[保存登录 beta]({{< relref "/docs/claude-duet/sources/official/2026-12-18-saved-logins-browser-tasks" >}})，见[安全]({{< relref "/docs/claude-duet/analysis/security" >}})）。

## 资料缺口

- 2027-01-08 推广额度结束后的安排；是否会有第三轮或单独收费的档位。
- 每档套餐能支撑多少晨报、检查和任务的官方数据（目前只有用户自报，且 12 月的数据多按推广额度计，无法换算成套餐限额的比例）。
- 24 小时 75 美元限额按什么条件施加；推广额度的实际使用情况。
- EEA、英国、瑞士的开放时间；Enterprise 私有 beta 的条件与规模。
- 退出研究预览后新用户是否还有限额重置。
- 印度 Team 公开测试、企业私有测试（11-25 媒体报道）的官方说明。

## 主要资料

- 官方：[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})（退出研究预览、150 多个国家）、[退出研究预览日志]({{< relref "/docs/claude-duet/sources/official/2026-12-10-out-of-research-preview" >}})（更新日志、Team 12-17 开启）、[帮助：入门]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})（153 国、Team 管理、限额口径、重置）、[产品页]({{< relref "/docs/claude-duet/sources/official/2026-11-05-product-page" >}})（产品页改版、套餐与 FAQ）、[帮助：12 月推广额度]({{< relref "/docs/claude-duet/sources/official/2026-12-10-help-promotional-credit-december" >}})（12 月推广额度）、[帮助：推广额度]({{< relref "/docs/claude-duet/sources/official/2026-11-23-help-promotional-credit" >}})（11 月推广额度及修改）、[帮助：Mac 版安装使用]({{< relref "/docs/claude-duet/sources/official/2026-12-10-help-install-use-mac" >}})（Mac 版的套餐与地域限制）、[学院教程：主动处理日常任务]({{< relref "/docs/claude-duet/sources/official/2026-11-30-use-claude-duet-proactively-handle-tasks" >}})、[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})、[发布说明]({{< relref "/docs/claude-duet/sources/official/2026-10-21-relnotes-claude-duet-research-preview" >}})
- 媒体：[CyberQ 台湾注入实测]({{< relref "/docs/claude-duet/sources/media/2026-12-11-cyberq-taiwan-prompt-injection-test" >}})（台湾首日、Max 账号额度）、[Innovatopia 两日实测]({{< relref "/docs/claude-duet/sources/media/2026-12-13-innovatopia-duet-two-day-test" >}})（12-13 地域核对、试用额度消耗）、[Duet 印度上线]({{< relref "/docs/claude-duet/sources/media/2026-11-25-businessline-duet-india-team-beta" >}})（印度上线、Team 测试）、[Duet 对 Dots]({{< relref "/docs/industry/sources/media/2026-12-08-claude-duet-vs-chatgpt-dots-engadget" >}})、[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})、[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})（12-10 之前的准入口径）、[Duet 知道何时停手]({{< relref "/docs/claude-duet/sources/media/2026-10-30-inc-duet-knowing-when-to-stop" >}})、[UC Today 11-18]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}})（企业 IT 视角）
- 社区：[Team 账号设置实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-computingforgeeks-team-setup-test" >}})（Team 开关实测、用量页滞后）、[Coolkid Duet 实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-coolkid-duet-review" >}})（台湾账号额度）、[Duet 与 Claude Code]({{< relref "/docs/claude-duet/sources/community/2026-12-10-duet-and-claude-code" >}})（退出预览措辞、开放时间线）、[note Duet 一天后篇]({{< relref "/docs/industry/sources/community/2026-12-11-note-duet-one-day-projects" >}})、[note Duet 对 Muse 前篇]({{< relref "/docs/industry/sources/community/2026-12-11-note-duet-vs-muse-morning-brief" >}})（推广额度下的一天用量）、[四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}})、[NeatRead 四款实测对照]({{< relref "/docs/industry/sources/community/2026-12-12-neatread-duet-dots-muse-grok" >}})（额度与去留）、[七款智能体套餐对照]({{< relref "/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan" >}})（12-11 套餐对照）、[Duet 接 Xero 实测]({{< relref "/docs/claude-duet/sources/community/2026-12-09-duet-xero-aipathway" >}})（澳大利亚）、[四款并行两周体验]({{< relref "/docs/industry/sources/community/2026-12-10-vaullabs-fall-for-grokbot" >}})（英国个例）、[Duet 三周长测]({{< relref "/docs/claude-duet/sources/community/2026-11-15-claude-duet-three-week-test" >}})（美国候补已全部邀请）、[Duet 短臂私人助理]({{< relref "/docs/claude-duet/sources/community/2026-11-08-duet-review-short-arms" >}})、[Duet 三日试用]({{< relref "/docs/claude-duet/sources/community/2026-12-04-shumatsu-duet-three-days" >}})（用量拆分）、[Duet 首日试用四优点]({{< relref "/docs/claude-duet/sources/community/2026-12-01-duet-first-day-four-points" >}})、[入门提示词 32 条提案]({{< relref "/docs/claude-duet/sources/community/2026-12-02-libecity-duet-32-proposals" >}})（重置）、[Jovin：重置 1 到 4 次]({{< relref "/docs/claude-duet/sources/community/2026-12-02-jovin-duet-usage-resets" >}})、[Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}})、[Natalie Walls：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-13-natalie-walls-first-day" >}})、[Zapier 上手实测]({{< relref "/docs/claude-duet/sources/community/2026-11-04-zapier-what-is-claude-duet" >}})、[找找AI：一周邮箱]({{< relref "/docs/claude-duet/sources/community/2026-11-20-zhaozhaoai-duet-email-week" >}})（用量个例）、[Qiita Duet 盯守与手机开发]({{< relref "/docs/claude-duet/sources/community/2026-12-09-qiita-duet-advent-watch-todo" >}})（日本开放日期）、[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})、[四款横评：谁值得付费]({{< relref "/docs/industry/sources/community/2026-12-02-dots-muse-duet-grok-bot-compared" >}})、[13 款助手对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}})、[十款常驻智能体对照]({{< relref "/docs/industry/sources/community/2026-12-03-beyond-chatbot-always-on-agents" >}})、[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})、[Top5Apps]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})（时点不同的对照）、[Zoya Vasquez：同题三智能体]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})、[Alarcon：第一天]({{< relref "/docs/claude-duet/sources/community/2026-10-29-chris-alarcon-first-day" >}})、[DEV：先开口的控制权]({{< relref "/docs/claude-duet/sources/community/2026-11-14-devto-claude-duet-control" >}})、[TechRounder：信息防火墙]({{< relref "/docs/claude-duet/sources/community/2026-10-22-claude-duet-information-firewall" >}})、[note.com：语音实务 14/17]({{< relref "/docs/claude-duet/sources/community/2026-12-01-duet-voice-office-test-14-17" >}})、[Taylor 拆解]({{< relref "/docs/claude-duet/sources/community/2026-11-13-claude-duet-teardown-blind-developer" >}})、[Mike Murphy：设置指南]({{< relref "/docs/claude-duet/sources/community/2026-11-25-claude-duet-setup-guide" >}})、[Medium：Duet 成本对照]({{< relref "/docs/claude-duet/sources/community/2026-12-13-medium-duet-vs-always-on-machine" >}})（一天约 100 美元推广额度、常开机器成本）、[Moksa：Duet 台湾实测]({{< relref "/docs/claude-duet/sources/community/2026-12-13-moksa-duet-taiwan-test" >}})（Team 用量占比、台湾不可用的美国功能）
- 2027-01-01 补充：官方 [可选模型与 effort]({{< relref "/docs/claude-duet/sources/official/2026-12-21-choose-model-effort" >}})、[保存登录 beta]({{< relref "/docs/claude-duet/sources/official/2026-12-18-saved-logins-browser-tasks" >}})；媒体 [Android Police 取代 Gemini]({{< relref "/docs/claude-duet/sources/media/2026-12-20-android-police-replacing-gemini" >}})（日限额消耗）；社区 [LabHounds 成本实测]({{< relref "/docs/claude-duet/sources/community/2026-12-15-labhounds-cost-review" >}})（逐次读数与停用定时任务的复测）、[Analytics Vidhya 实测]({{< relref "/docs/claude-duet/sources/community/2026-12-22-analytics-vidhya-review" >}})（首周拆解）、[Duet 审计聊天实测]({{< relref "/docs/claude-duet/sources/community/2026-12-30-producing-paradise-duet-audit" >}})（一周约 400 美元）、[10 小时实测]({{< relref "/docs/claude-duet/sources/community/2026-12-14-sergio-10-hours" >}})、[一周邮件日历长测]({{< relref "/docs/claude-duet/sources/community/2026-12-22-anish-week-email-calendar" >}})、[英国买家指南]({{< relref "/docs/industry/sources/community/2026-12-28-uk-buyers-guide" >}})、[Allen 三助理实测]({{< relref "/docs/industry/sources/community/2026-12-23-allen-duet-muse-dot" >}})（开放口径）。
