---
title: "OpenAI Dots 资料分析和总结"
linkTitle: "分析总结"
weight: 20
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  OpenAI Dots 是内置在 ChatGPT 中、每个都有自己云端计算机的常驻智能体；发布时面向 100 美元起的 Pro 和企业，2026-12-02 起下放到 20 美元的 Plus 并开放欧洲，12-08 起可有自己的邮箱，12 月中下旬又加入 Apple Watch、iPhone 系统应用插件和会议跟随。分析覆盖截至 2026-12-31 收集的资料，共引用 72 篇 Dots 资料和 99 篇行业及其他产品目录下的相关资料。
---

## 概要

- dots 是 ChatGPT 内置的常驻智能体，每个 dot 有一台 OpenAI 托管的持久云端计算机，可以选择连接用户的电脑（11-28 起可连多台），也能把任务委派给 Codex 和 ChatGPT Work。它更像一个调度层，执行环境与 OpenAI 已有的产品共用。12 月开放给 Plus 时形态没有变。（[运行环境]({{< relref "/docs/dots/analysis/runtime" >}})）
- 「主动」的设计分成两段：只读的主动研究可以自动查看已连接的应用、形成记忆；发送、修改、购买等写操作要经过独立模型的自动审查（Auto-review）和用户批准。12-02 起有活动视图，可看它在做什么、在盯什么。（[持续执行]({{< relref "/docs/dots/analysis/continuous-execution" >}})、[安全]({{< relref "/docs/dots/analysis/security" >}})）
- 门槛在两个月里从 100 美元降到 20 美元：12-02 起 Plus 全球可用，EEA、英国、瑞士同时开放；Free、Go 仍不可用，用量写作「暂时延长」，固定额度没有公布；Enterprise 计费从 11-18 推迟到 2027-01-14。（[开放与价格]({{< relref "/docs/dots/analysis/access-pricing" >}})、[商业与规模]({{< relref "/docs/dots/analysis/business" >}})）
- 能力向购物和企业应用延伸：11-13 的 ChatGPT Wallet 让 dot 用支付令牌代付、每笔生物识别批准；12-02 加入 1Password 登录和 Salesforce 的 MCP 插件。平台拦截仍在，a16z 测试中亚马逊结账全部被挡；Wallet 帮助页 12-31 写暂时不可用，原因未说明。（[连接器]({{< relref "/docs/dots/analysis/connectors" >}})、[安全]({{< relref "/docs/dots/analysis/security" >}})）
- 记忆依托 ChatGPT，这是优势；但用户看不到、也不能逐条删除 dot 自己的记忆，只能重置整个 dot，11 月的第三方横评普遍把这一点列为短板。（[记忆与上下文]({{< relref "/docs/dots/analysis/memory" >}})、[隐私]({{< relref "/docs/dots/analysis/privacy" >}})）
- 安全说明和评估数据在同类产品中最详细，Plus 系统卡称主力模型为 GPT-6.2 Sol；仍没有第三方独立审计，实测中出现一次批准被当作整串邮件许可的问题。（[安全]({{< relref "/docs/dots/analysis/security" >}})、[模型]({{< relref "/docs/dots/analysis/models" >}})）
- 评价从分歧转向偏正面：10 月 Wired 评为最佳而社交平台好感垫底；11 月的 micro1、PlaceBench、AIMultiple 等小规模基准多把 dots 排第一，订票、订餐等要过网站登录的任务仍落后；Merkle 黑五的真实信用卡购物测试给 Dots B+、Muse B-，但银行风控和零售商拦截仍要人工处理。（[实际效果与可靠性]({{< relref "/docs/dots/analysis/reliability" >}})）
- 12 月上旬对外的接口继续增加：12-08 起 dot 可有自己的 @dotmail.com 邮箱（先向 Pro、Business 推出，12-15 到 Plus，Enterprise 预览期默认关闭），只有账号主人能用邮件派任务，经自动审查后可直接回复收件人，12-15 起还能代主人给他人发邮件、读回复；12-09 前后官方帮助页披露小范围测试 dot 代用户给商家打电话，商家可登记退出；同期 Codex CLI 的开发中代码出现 Dot 支持，OpenAI 未宣布。（[交互渠道]({{< relref "/docs/dots/analysis/channels" >}})、[安全]({{< relref "/docs/dots/analysis/security" >}})、[运行环境]({{< relref "/docs/dots/analysis/runtime" >}})）
- 12 月的第三方同题实测更多，结论仍随任务而变：PersonalAgentEval 12-03 把 Dots 与 Claude Duet 并列 55.9（L3），低于 Instinct 的 60.5；PC Watch 实测中只有 dot 能接手电脑上已开始的工作；日本、韩国的中小企业实测把 Dots 列为工作首选，同时普遍反映确认次数多；CNET 的买菜实测认为 Muse 与 Dots 都还没到位。（[实际效果与可靠性]({{< relref "/docs/dots/analysis/reliability" >}})）
- 12 月中下旬叠加了三类入口：Apple Watch 应用与 iPhone 提醒事项、通讯录、家庭、闹钟插件（12-17），不入会、用电脑音频的会议跟随（12-22，Business 与 Enterprise）。（[设备]({{< relref "/docs/dots/analysis/devices" >}})、[交互渠道]({{< relref "/docs/dots/analysis/channels" >}})、[持续执行]({{< relref "/docs/dots/analysis/continuous-execution" >}})）
- 12 月下旬的长测偏混合：XDA 一个多月后认为 Claude Duet 更主动，t3n 两周社媒运营称结果参差，个人小任务实测则大多正确；Plus 用户开始撞到每日上限，有的连聊天也停了，等待约 1 至 21 小时。（[实际效果与可靠性]({{< relref "/docs/dots/analysis/reliability" >}})、[开放与价格]({{< relref "/docs/dots/analysis/access-pricing" >}})）
- 说法不一致之处：11-28 起官方文档删去 Microsoft Teams，第三方对照到 12 月仍列入；Plus 用量官方称 dot 有自己的每日上限，日本用户在用量页看到的是与 Codex 共用的 5 小时与每周额度；官方称触限后仍可聊天，几位用户触限后不能；文档写暂停不取消计划运行，一次实测中暂停期间的任务没有留下记录；Dotmail 的 Enterprise 范围，官方写预览期默认关闭，MacRumors 写已向 Enterprise 提供；外呼，官方称在测试，韩国 12-10 的实测文章称没有拨出功能。（[交互渠道]({{< relref "/docs/dots/analysis/channels" >}})、[开放与价格]({{< relref "/docs/dots/analysis/access-pricing" >}})）

## 定位

官方的分工是：ChatGPT 聊天用于问答和想法，Work 用于委派任务，Codex 用于构建和调试软件，dot 用于「持续跟进一项长期责任，随着情况变化确定下一步」，并可以把任务交给 Work 或 Codex（[文档：认识 dots]({{< relref "/docs/dots/sources/official/2026-11-05-docs-meet-dots" >}})）。dot 住在 ChatGPT 里：插件权限在 dots、ChatGPT、Work、Codex 之间共享，记忆与 ChatGPT 记忆相通，云端权限与 Work Cloud 共用。

面向的用户发布时分两类：个人（Pro）和组织（Business Premium、Enterprise、Edu、Healthcare），场景偏工作（[推出 dots]({{< relref "/docs/dots/sources/official/2026-09-29-introducing-dots" >}})）。Tom's Guide 当时的判断是 Dots 面向专业人士和开发者团队，Muse 面向普通消费者（[Tom's Guide]({{< relref "/docs/industry/sources/media/2026-09-30-tomsguide-muse-vs-dots" >}})）。12-02 开放给 Plus 时，官方叙事分成生活（省钱、购物、找房、活动协调）与工作两条线，把 dot 称为「能力出众、主动型的个人助手，可以承担持续性的职责」（[dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}})）；The Verge 称它是「Codex，但面向普通人」，与 Muse 的主张相近，只是 Muse 对所有人免费（[dots 降价 80 美元]({{< relref "/docs/dots/sources/media/2026-12-02-the-verge-dots-plus-80-dollars" >}})）。

判断：Plus 开放、EEA 开放没有改变产品形态。运行环境仍是每个 dot 一台云端计算机，定价仍是含在订阅里、没有 dots 单独的价格，变化在于覆盖的人群从高付费用户扩到 20 美元档（依据 [dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}})、[Plus 系统卡]({{< relref "/docs/dots/sources/official/2026-12-02-expanding-dots-to-chatgpt-plus-system-card" >}})、[dots 降价 80 美元]({{< relref "/docs/dots/sources/media/2026-12-02-the-verge-dots-plus-80-dollars" >}})）。

与其他跟踪产品相比，媒体和社区资料中的主要差异是：

| 对比对象 | 差异 | 资料 |
| --- | --- | --- |
| Meta Muse | Muse 有免费档、独立 App，用 Sentinel 守网络出口，记忆文件可查看编辑；dots 内置 ChatGPT，用自动审查和私密登录，记忆不可见；12 月后两者都有 20 美元档 | [Tom's Guide]({{< relref "/docs/industry/sources/media/2026-09-30-tomsguide-muse-vs-dots" >}})、[最佳个人智能体对照]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})、[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}}) |
| Grok Bot | 一个 dot 是单个智能体、只回应所有者；Grok Bot 是几个有名字的 Bot 共用一台云电脑，有共享的 Team Bot | [入门成本对比]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}})、[AgentConnect：路由与权限]({{< relref "/docs/industry/sources/community/2026-11-23-agentconnect-always-on-routing" >}}) |
| Claude Duet | 形态最接近（一个智能体、云电脑、已有记忆）；dot 的电脑可以打开和接管，Duet 不能；12-02 后两者都在 20 美元档，Dots 无需候补 | [入门成本对比]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}})、[七款智能体套餐对照]({{< relref "/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan" >}}) |
| Gemini Spark / Tasks | Spark 原生整合 Google Workspace；Tasks 在六国免费，一篇实测称晨间简报效果与 dots 相当 | [AI Agents Library]({{< relref "/docs/industry/sources/community/2026-10-09-aiagentslibrary-dots-spark-muse" >}})、[Dots 与 Tasks 实测]({{< relref "/docs/industry/sources/community/2026-11-24-dots-vs-gemini-tasks-real-world-test" >}}) |

10 月的专家评价多把 dots 放在工作一侧。据 UseWhichTool 汇总，Peter Yang 9-30 称 dots、Grok Bot 与 Muse「这其实是两场截然不同的竞赛」，前两者在工作赛道、Muse 在个人赛道，并称把 Codex、Work、dots 都塞进 ChatGPT让人应接不暇；Allie K. Miller 称 Dots「最适合 OpenAI 用户」，又因为「Dots 没有原生购买能力」，认为购物上 Muse 和 Instinct 胜出；Dan Shipper 称 Claude Duet 起草的邮件比 dots 的差（[UseWhichTool 13 款助手对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}})）。这些评价早于 11-13 的 ChatGPT Wallet 和 12-02 的 Plus 开放。

社区也有批评：OpenAI 的 Chat、Work、Dots 三者各自独立、没有完全打通，「用起来割裂」（[智消前沿：家谱]({{< relref "/docs/industry/sources/community/2026-11-09-aiwenxiao-personal-agent-family-tree" >}})）。

12 月的资料多从已经在用什么来定位 Dots。LangChain 12-08 的白皮书把 Claude Duet、OpenAI Dots、Grok Bot 列为面向知识工作的「职场队友」，与消费级的 Muse、Instinct 分开（[构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})）；Lifehacker 实测认为 Dots 与 Muse 能力大体同级，选 Dots 的理由是在 ChatGPT 里已存了大量信息（[Dots 与 Muse 实测]({{< relref "/docs/industry/sources/media/2026-12-04-lifehacker-dots-vs-muse" >}})）；日本的中小企业实测按公司日常用的 AI 选型，ChatGPT 用户选 Dots（[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})）。Engadget 称 12-05 更广推出的 ChatGPT 手机应用改版「以 Dots 为中心」，Dot 有了独立标签页（[新版ChatGPT如何开启]({{< relref "/docs/dots/sources/media/2026-12-05-engadget-redesigned-chatgpt-app" >}})）。在价格上，OpenAI 联合创始人 Brockman 12-08 在 Fortune 的活动上回应 Muse 免费时说「我想说 Dots 是由一个强大得多的模型驱动的」（[Brockman 谈 Dots 与 Muse]({{< relref "/docs/industry/sources/media/2026-12-08-brockman-dots-vs-free-muse" >}})）。XDA 作者并用一个多月后把两者分开：ChatGPT 是首选聊天机器人，Claude Duet 是首选助手（[XDA 一个月对比长测]({{< relref "/docs/industry/sources/media/2026-12-30-xda-duet-dots-month" >}})）；软银工程师在三个智能体里让 dot 负责技术调查、开发和核对（[三智能体 Slack 一个月]({{< relref "/docs/industry/sources/community/2026-12-23-softbank-three-agents-slack" >}})）。

判断：12 月的邮箱、外呼测试、Codex CLI 线索都是在原有形态上加入口，运行环境（每个 dot 一台云端计算机）、定价（含在订阅里）和面向对象都没有改变，按增量处理。12 月中下旬的 Apple Watch、iPhone 插件、会议跟随同样如此；变化较大的是邮箱，dot 从只回复主人圈定的人变成可以代主人联系陌生人并读他们的来信（[发布说明：邮箱扩 Plus]({{< relref "/docs/dots/sources/official/2026-12-15-relnotes-email-plus" >}})）。

## 时间线

| 日期 | 事件 | 资料 |
| --- | --- | --- |
| 2026-09-29 | DevDay 发布 dots：GPT-6 Astra 驱动，自有云端计算机，插件可连 4,000 多个应用，ChatGPT、Slack、Teams 可联系，短信「即将推出」；向 Pro 和 Business Premium 逐步推出，Enterprise 测试版默认关闭 | [推出 dots]({{< relref "/docs/dots/sources/official/2026-09-29-introducing-dots" >}})、[发布说明：认识你的 dot]({{< relref "/docs/dots/sources/official/2026-09-29-relnotes-meet-your-dot" >}}) |
| 2026-09-29 | GPT-6 Astra 系统卡新增「附录：dots」；安全博客发布 | [系统卡附录]({{< relref "/docs/dots/sources/official/2026-09-29-gpt-6-astra-system-card-dots" >}})、[安全博客]({{< relref "/docs/dots/sources/official/2026-09-29-how-we-build-safety-into-dots" >}}) |
| 2026-10-05 至 10-09 | 可在移动应用创建 dot；dot 可在 Codex 中开始和跟进会话线程、搜索 ChatGPT 对话、读写 Work 自动化 | [移动端创建 dot]({{< relref "/docs/dots/sources/official/2026-10-09-docs-whats-new-dots-mobile" >}}) |
| 2026-10-07 | 据社区文章引 OpenAI 状态页，Dot 轮次失败、响应延迟的性能事件 | [八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}}) |
| 2026-10-11 | 据转述，OpenAI 高管称已有 100 万个 dots 在运行 | [黑咖啡：全景解读]({{< relref "/docs/industry/sources/community/2026-11-01-heikafei-personal-agent-panorama" >}}) |
| 2026-10-12 那周 | iOS 小组件、快捷指令、操作按钮 | [What's new：iOS 小组件]({{< relref "/docs/dots/sources/official/2026-10-12-docs-whats-new-ios-widgets" >}}) |
| 2026-10-28 | 短信测试版向美国 Pro 用户推出（iMessage、RCS，经 Linq） | [发布说明：给你的 dot 发短信]({{< relref "/docs/dots/sources/official/2026-10-28-relnotes-texting-your-dot" >}}) |
| 2026-11-04 | GPT-6.1 Terra 成为驱动 dots 的模型之一；Enterprise、Edu、Healthcare 可开启（当时称 11-18 起计费） | [11 月 2–6 日更新]({{< relref "/docs/dots/sources/official/2026-11-04-docs-whats-new-november-2-6" >}}) |
| 2026-11-09 那周 | 可为 dot 设置自定义指令 | [What's new：自定义指令]({{< relref "/docs/dots/sources/official/2026-11-09-docs-whats-new-custom-instructions" >}}) |
| 2026-11-13 | ChatGPT Wallet 推出，首批为美国 Pro 用户，通过 dots 使用 | [推出 ChatGPT Wallet]({{< relref "/docs/dots/sources/official/2026-11-13-introducing-chatgpt-wallet" >}}) |
| 2026-11-18 | 符合条件的企业工作区默认开启 dots（预览免费） | [管理员指南]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-admin-guide" >}})、[UC Today 11-18]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}}) |
| 2026-11-19 | 开始向少量 Plus 用户测试，向 Business Standard 推出；Health 扩展到 dots；移动端新界面给 dot 独立标签页 | [dots 向 Plus 用户测试]({{< relref "/docs/dots/sources/media/2026-11-19-openai-dots-plus-testing-business-access" >}})、[发布说明：Health]({{< relref "/docs/dots/sources/official/2026-11-19-relnotes-health-android-desktop-dots-sites" >}})、[发布说明：移动端新体验]({{< relref "/docs/dots/sources/official/2026-11-19-relnotes-new-mobile-experience" >}}) |
| 2026-11-28 前后 | 收集时发现「认识 dots」等四份官方文档删去 Microsoft Teams，联系渠道只剩 Slack | [文档：认识 dots]({{< relref "/docs/dots/sources/official/2026-11-05-docs-meet-dots" >}})、[文档：给你的 dot 发消息]({{< relref "/docs/dots/sources/official/2026-11-05-docs-message-your-dot" >}}) |
| 2026-12-02 | Plus 全球推出，EEA、英国、瑞士开放；活动视图、1Password 登录、Wallet 扩到美国 Plus；Plus 系统卡（主要由 GPT-6.2 Sol 驱动）和 dots 隐私中心发布；Salesforce 合作 | [dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}})、[发布说明：Plus 与欧洲]({{< relref "/docs/dots/sources/official/2026-12-02-relnotes-dots-plus-eea" >}})、[Plus 系统卡]({{< relref "/docs/dots/sources/official/2026-12-02-expanding-dots-to-chatgpt-plus-system-card" >}})、[dots 隐私中心]({{< relref "/docs/dots/sources/official/2026-12-02-dots-privacy-center" >}})、[ChatGPTforce 发布]({{< relref "/docs/dots/sources/official/2026-12-02-chatgptforce" >}}) |
| 2026-12-03 | 据朝鲜 Biz，Dots 扩大到韩国 Plus 订阅者 | [Muse 等三款 AI 秘书实测]({{< relref "/docs/industry/sources/media/2026-12-10-muse-pickle-dots-korea-test" >}}) |
| 2026-12-05 | 新版 ChatGPT 手机应用向 Pro 与 Plus 更广推出，Dot 有独立标签页（需手动开启新设计） | [新版ChatGPT如何开启]({{< relref "/docs/dots/sources/media/2026-12-05-engadget-redesigned-chatgpt-app" >}}) |
| 2026-12-08 | dot 自有邮箱（@dotmail.com）向 Pro 与 Business 全球推出，Enterprise 预览期默认关闭；安全与消息文档同步新增「Email your dot」 | [发布说明：dot 邮箱]({{< relref "/docs/dots/sources/official/2026-12-08-relnotes-email-your-dot" >}})、[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})、[文档：给你的 dot 发消息]({{< relref "/docs/dots/sources/official/2026-11-05-docs-message-your-dot" >}}) |
| 2026-12-08 | Brockman 在 Fortune 活动上对比 Dots 付费与 Muse 免费 | [Brockman 谈 Dots 与 Muse]({{< relref "/docs/industry/sources/media/2026-12-08-brockman-dots-vs-free-muse" >}}) |
| 2026-12-09 前后 | 官方帮助页披露小范围测试 dot 给商家外呼，商家可登记退出；Bloomberg 报道 OpenAI 员工称在一小群人中测试 | [dot外呼与商家退出]({{< relref "/docs/dots/sources/official/2026-12-09-dot-call-business-opt-out" >}})、[Dots 外呼电话测试]({{< relref "/docs/dots/sources/media/2026-12-09-dots-outbound-calls-test" >}}) |
| 2026-12-09 | 据 TestingCatalog，Codex CLI 开发中代码出现 Dot 支持（标志默认关闭，OpenAI 未宣布） | [Dots 进 Codex CLI]({{< relref "/docs/dots/sources/media/2026-12-09-dots-support-codex-cli" >}}) |
| 2026-12-10 | 帮助中心与工作区管理页删去管理员预览期的时限表述，Plus 排查一节扩写 | [帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})、[帮助中心：工作区管理]({{< relref "/docs/dots/sources/official/2026-11-05-help-manage-dots-in-workspaces" >}}) |
| 2026-12-13 | 帮助中心改写邮箱一节：Pro、Business 先用，Plus 随后，dot 可不经确认回复 To、Cc 中的人 | [帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}}) |
| 2026-12-14 | 据 EPOGRAPH，ChatGPT 与 Codex 额度合并并逐步推给 Plus、Pro、Business，dot 自己的工作目前不扣共享额度 | [Dots 不占 Codex 额度]({{< relref "/docs/dots/sources/community/2026-12-30-dots-codex-allowance-limit" >}}) |
| 2026-12-15 | dot 邮箱向 Plus 推出；Plus、Pro、Business 的 dot 可代主人给他人发邮件并读回复 | [发布说明：邮箱扩 Plus]({{< relref "/docs/dots/sources/official/2026-12-15-relnotes-email-plus" >}}) |
| 2026-12-17 | Apple Watch 上新的 ChatGPT 应用可与 dot 收发消息、通话；iPhone 提醒事项、通讯录、家庭、闹钟插件 | [发布说明：Apple Watch]({{< relref "/docs/dots/sources/official/2026-12-17-relnotes-apple-watch" >}})、[发布说明：iPhone 四插件]({{< relref "/docs/dots/sources/official/2026-12-17-relnotes-iphone-plugins" >}}) |
| 2026-12-22 | dot 可跟随会议并转写（macOS 桌面应用，Business 与 Enterprise） | [发布说明：会议跟随]({{< relref "/docs/dots/sources/official/2026-12-22-relnotes-meeting-follow" >}}) |
| 2026-12-31 | Wallet 帮助页写「ChatGPT Wallet 暂时不可用」 | [帮助：ChatGPT Wallet]({{< relref "/docs/dots/sources/official/2026-11-13-help-chatgpt-wallet" >}}) |
| 2027-01-14 | Enterprise 开始计费（预告） | [dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}}) |

官方 12-02 预告的 dot 独立邮箱和会议协助已分别在 12-08、12-22 上线；2027 年初的 Slackbot 语音仍是预告（[dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}})、[ChatGPTforce 发布]({{< relref "/docs/dots/sources/official/2026-12-02-chatgptforce" >}})）。

## 整体架构

一个 dot 在 OpenAI 托管的云端计算机上运行（Linux、Chrome、终端，会话之间保留快照）。它的上下文来自当前任务、ChatGPT 记忆、自定义指令和自己的笔记；数据通过 ChatGPT 插件接入，也可以用云端浏览器登录网站（可调用 1Password 或 ChatGPT 密码管理器），或通过用户连接的电脑使用本地文件和浏览器；12-08 起还可以有自己的 @dotmail.com 邮箱收发邮件，12-22 起可以经用户电脑的音频跟随会议。

工作由三种方式触发：用户在 ChatGPT、Slack、短信、语音中下达请求，或从自己的邮箱给 dot 的 @dotmail.com 地址发邮件；定时任务或受支持的事件；dot 自己决定醒来，或主动研究发现了值得报告的事。执行时，dot 可以自己做，也可以分给并行的后台智能体、云端会话线程，或委派给 Work 和 Codex。活动视图列出进行中和后台盯着的事项。

每个写操作在执行前都要经过自动审查，按任务授权、自定义规则和确认策略检查；需要批准时，用户在 ChatGPT 中确认，付款通过 ChatGPT Wallet 用生物识别批准，改密码、转账等操作必须由用户接管。

费用含在 Plus、Pro 和 Business 订阅中，用量「暂时延长」但有未公布数字的每日上限，对话不计限额，委派出去的任务计入 Work 和 Codex 的额度；Enterprise 2027-01-14 起计费。

```mermaid
flowchart LR
  U[用户] -- ChatGPT / Slack / 短信 / 语音 / 邮件 --> D[dot]
  D -- 只读 --> R[主动研究]
  R --> M[(dot 笔记)]
  CM[(ChatGPT 记忆与自定义指令)] --> D
  M --> D
  D --> CC[自己的云端计算机]
  D --> PC[已连接的电脑]
  D --> WC[Work / Codex 任务]
  D --> BG[后台智能体]
  D -- 写操作 --> AR{自动审查}
  AR -- 需批准 --> U
  AR -- 通过 --> APP[插件 / 网站 / 本地应用]
  D -- 付款 --> W[ChatGPT Wallet] -- 生物识别 --> U
```

## 主题分析

| 主题 | 要点 |
| --- | --- |
| [运行环境]({{< relref "/docs/dots/analysis/runtime" >}}) | 每个 dot 一台持久的云端计算机，可选连接用户电脑（11-28 起可连多台），可委派给 Work 和 Codex；官方仍未公开规格，两次用户观测都是 9 个 CPU、9.7 GiB 内存，其中一次测得 Kata 虚拟机、20 GB 可写空间 |
| [记忆与上下文]({{< relref "/docs/dots/analysis/memory" >}}) | 任务、ChatGPT 记忆、dot 笔记三层，另有自定义指令；新建的 dot 一开始就用上 ChatGPT 历史；仍不能逐条查看或删除，横评普遍列为短板；dot 邮箱的邮件按对话处理；第二个账号、单位邮箱接不上时上下文不完整 |
| [持续执行]({{< relref "/docs/dots/analysis/continuous-execution" >}}) | 自主唤醒、定时、事件监控、只读主动研究；活动视图；12 月实测新急件约 1 至 2 分钟通知，定时任务晚约 3 至 4 分钟；也有推送未送达、一次批准被当作整串许可的报告；12-22 起可跟随会议；XDA 长测认为不如 Duet 主动 |
| [连接器]({{< relref "/docs/dots/analysis/connectors" >}}) | ChatGPT 插件（官方称 10,000 多个）加浏览器和本地电脑；12 月新增 1Password、Salesforce MCP、自有邮箱和 iPhone 四个系统应用插件；Wallet 12-31 暂时不可用；连接断开时不一定主动告知；亚马逊拦截仍在 |
| [交互渠道]({{< relref "/docs/dots/analysis/channels" >}}) | ChatGPT、Slack、短信测试版、12-08 起的 @dotmail.com 邮箱（12-15 起含 Plus、可代发）、CarPlay 通话、12-17 起的 Apple Watch；官方文档 11-28 起不再列 Teams；12-09 起小范围测试代用户给商家打电话 |
| [设备]({{< relref "/docs/dots/analysis/devices" >}}) | 云端执行，手机指挥，桌面连接本地电脑（可连多台）；移动端改版给 dot 独立标签页；12-17 起有 Apple Watch 应用；Android 与 Codex 终端只有代码线索；没有专用硬件 |
| [模型]({{< relref "/docs/dots/analysis/models" >}}) | GPT-6 Astra、GPT-6.1 Terra，Plus 版主要由 GPT-6.2 Sol 驱动；选择规则未公开；12 月第三方口径仍停在 Astra 与 Terra；有用户称 GPT-6.3 Astra 12-18 起在 dots 中停用 |
| [安全]({{< relref "/docs/dots/analysis/security" >}}) | 授权绑定任务、自动审查、私密登录、Wallet 支付令牌；dot 邮箱只认所有者的指令，经自动审查后可直接发出，12-15 起会读他人来信；两位 Plus 用户找不到自定义规则界面；外呼自报 AI 身份；无独立审计 |
| [隐私]({{< relref "/docs/dots/analysis/privacy" >}}) | 个人套餐按设置决定是否训练（PCWorld 称默认开启，欧盟和英国除外）；隐私中心称不出售个人信息；只能整体删除；邮箱、外呼、会议转写带来更多他人信息；据 Ai Klaar，欧盟驻留不覆盖全部处理 |
| [开放与价格]({{< relref "/docs/dots/analysis/access-pricing" >}}) | 12-02 起 Plus 20 美元全球可用，欧洲开放；Plus 每日上限「临时提高」，数字未公布，12 月下旬触限报告增多；邮箱 12-15 起含 Plus，会议跟随限 Business 与 Enterprise；Enterprise 免费至 2027-01-13，之后按固定费率计费 |
| [商业与规模]({{< relref "/docs/dots/analysis/business" >}}) | 订阅捆绑下放到 Plus；Wallet、Salesforce 与外呼测试指向交易、商家和企业 CRM；Brockman 以模型差距回应 Muse 免费；Wallet 12-31 暂时不可用；仍无 dots 用户数 |
| [实际效果与可靠性]({{< relref "/docs/dots/analysis/reliability" >}}) | 11 月起多项第三方基准排在前列，PersonalAgentEval 与 Duet 并列 55.9；12 月日韩中小企业实测列为工作首选；下旬长测偏混合（XDA 选 Duet，t3n 称参差）；问题集中在网站拦截、确认过多、出问题不主动告知 |

## 资料缺口

- **官方数据**：dots 的用户数、活跃度、收入；Plus、Pro、Business 的固定用量额度，以及官方dot 每日上限与用户在用量页看到的 5 小时、每周额度的关系；云端计算机规格与任务限制；Enterprise 固定费率的档位与价格。
- **模型**：Astra、Terra、Sol 的分工规则，Pro 是否也改用 Sol，Astra 6.3 是否曾用于 dots、12-18 为何停用；对 GPT-6.1 Sol 报告的回应。
- **新功能**：dot 邮箱代发的细则与发送上限、Enterprise 预览何时结束；Wallet 暂停的原因与恢复时间；会议转写的保存与知情规则；外呼测试的范围、地区、被叫方同意与录音规则；Codex CLI 中的 Dot 是否正式推出。
- **独立验证**：第三方安全审计；大样本的任务完成率；数周以上的计划任务稳定性；Dotmail 代发、外呼、Apple Watch、会议跟随、Android 的实测；Wallet 的实际使用情况；推送通知送达不稳定的原因。
- **渠道与规则**：Teams 是否仍受支持；「批准一次」覆盖的范围；Plus 的自定义规则入口；触限后能否聊天；暂停时计划任务是否运行；欧洲开放后的合规措施；加州起诉 OpenAI 的一手资料。
- **资料本身**：CNBC DevDay 直播稿只收了两条，IPO 和融资部分未收；「100 万个 dots」的一手出处；FSR 实测只收了节选；t3n 两周实测只有开头；12-15 之后的邮箱帮助页、12-14 额度合并和数据驻留指南的官方原文未收。
