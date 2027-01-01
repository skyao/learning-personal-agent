---
title: "Claude Duet：记忆与上下文"
linkTitle: "记忆与上下文"
weight: 20
analyzedAt: 2027-01-01
sourcesUntil: 2027-01-01
description: >
  Claude Duet 直接沿用用户 Claude 账号的记忆、技能、插件、连接器和历史聊天，12-10 退出研究预览后还能读取和处理用户的项目、Claude Code 会话与 Cowork 任务（引导页默认开启项目访问）；频道共享一份记忆，规则可设为长期规则。断开应用或删除 Duet 数据都不会清除已经进入记忆、聊天和 Claude 账号的内容。继承来的上下文仍是评测者最称道的部分。
---

## 概要

- Duet 的上下文来自用户已有的 Claude 账号：帮助页称记忆、技能和连接器「从你的第一条消息起就在那里」，产品页称 Duet 与 Claude 应用使用相同的记忆、技能、连接器和成果物；它还能搜索用户在 Duet 和 Claude 中的历史聊天。
- 12-10 起上下文的范围扩到项目、Claude Code 会话和 Cowork 任务：帮助页写明 Duet 可以处理它们，用户可选择让它看哪些项目；台湾媒体看到引导页的项目访问开关默认开启。11 月用户报告的不使用项目指令、够不到本地 Claude Code 已不再是官方口径，但本地会话可能要先把聊天限定在受信任设备上。
- 保留与删除：对话历史和记忆保留到用户删除或重置；断开某个应用只停止新的访问，已读到的内容可以留在聊天、任务和记忆中；删除 Duet 数据不会删除保存到 Claude 账号的记忆，部分成果物和文件可能保留。学习工作偏好遵循用户 Claude 账号的模型训练设置（据引导页）。
- 继承的上下文让 Duet 起步快：多名评测者看到它从共享文档推断出上司、从前一天的对话里找回计划、在晨报里记住几天前的通知；也有日本用户对照发现，刚开始用的 Duet 与已有一个月记忆的 Muse 结果差别不大。
- 规则与偏好：官方建议给 Duet 留带理由的偏好笔记，12-10 版帮助页把不用问就能做的步骤做成可在设置里修改的长期规则；有实测者的「只读」规则让它拒绝了越界请求，也有实测者发现它在巡查时违反了「邮件只在简报时看」的约定、被问后承认。
- 凭证不进记忆：12-10 改写的安全文章称 Duet 设计为看不到密码、Cookie、登录令牌，也不能把它们保存到记忆中。

## 沿用 Claude 账号的记忆、技能与连接器

发布稿称 Duet 沿用用户 Claude 账号中的记忆、技能和已连接应用，因此设置只需很少工作（[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})）。12-10 版帮助页写明，这些「从你的第一条消息起就在那里」（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）；同日的官方文章把插件也列进来（[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})），改版后的产品页称两个界面「使用相同的记忆、技能、连接器和成果物」，并称凭借持久记忆，Claude 会把用户的反馈记到下一次对话、用到下一个成果物上（[产品页]({{< relref "/docs/claude-duet/sources/official/2026-11-05-product-page" >}})）。安全文章补充，Claude 从早先对话中记住的细节在 Duet 中可见（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）。

搜索历史聊天：Duet 可以搜索用户的 Duet 聊天和 Claude 中的聊天，删除的聊天会从搜索中移除；这与 Claude 的「搜索和引用聊天」是同一个设置，可在 设置 > 你的 Claude 中关闭（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。三周长测的作者 11 月称搜索范围不含项目里的聊天（[Duet 三周长测]({{< relref "/docs/claude-duet/sources/community/2026-11-15-claude-duet-three-week-test" >}})），12-10 版帮助页没有这一限定。有日本用户 12-11 测试时找不到当天另一个聊天，推测历史对话要几天后才进入搜索（[note Duet 一天后篇]({{< relref "/docs/industry/sources/community/2026-12-11-note-duet-one-day-projects" >}})，作者推断）。

帮助文档还写明，Duet 给出数字或摘要时，认为有帮助就会说明出自哪封邮件、哪个文件或哪张电子表格（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。

官方资料没有说明 Duet 记忆何时写入、存在哪里；AIMultiple 据厂商文档称，记忆可以在 Claude 的设置中查看和修改（[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})），Chase Keating 的评分卡据此给「记忆与技能」A−，他评分时最看重记忆是否可读可改（[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})）。Qiita 的作者实测，Duet 会回答它记住了什么，并能应要求删除，删除粒度比 Dots 细（[三产品技术比较]({{< relref "/docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison" >}})）。CyberQ 截图里的账户隐私区有从对话生成记忆、记忆管理等项（[CyberQ 台湾注入实测]({{< relref "/docs/claude-duet/sources/media/2026-12-11-cyberq-taiwan-prompt-injection-test" >}})）。这一点与 Muse 形成对照：Muse 的记忆是用户可以查看和编辑的 Markdown 文件（见 [Muse：记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}})）。

## 项目、Claude Code 会话与 Cowork 任务

12-10 版帮助页写明，Duet 可以处理用户的项目、Claude Code 会话和 Cowork 任务，例如启动一个 Claude Code 会话或在项目中发一条更新；给会话、任务或项目发消息前设计为先问，除非用户选择始终允许；对用户电脑上的会话，它可能先要求把聊天限定在受信任设备上；它不能给经典项目发消息。用户可以在「更改 Claude 的访问权」里选择它读取和处理什么；Team 套餐的所有者可以决定 Duet 能否处理成员各自的聊天、项目、Claude Code 会话和 Cowork 任务（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。

用户看到的情况：

- CyberQ 12-11 在台湾开放首日实测：引导第二页称 Duet 会「跨您的對話、專案和程式設計工作階段進行協調」，同时显示「已搜尋對話」「已使用專案」「正在檢查 Claude Code」，登录后侧栏列出了测试机上运行中的 Claude Code 会话；第三页的「允許 Claude 存取您的專案」开关默认开启，可以「選擇特定專案」缩小范围（[CyberQ 台湾注入实测]({{< relref "/docs/claude-duet/sources/media/2026-12-11-cyberq-taiwan-prompt-injection-test" >}})）。innovaTopia 的作者在 9 个项目里选了 5 个，开关显示随之变成「关」，觉得界面难读（[Innovatopia 两日实测]({{< relref "/docs/claude-duet/sources/media/2026-12-13-innovatopia-duet-two-day-test" >}})）。
- note.com 的作者 12-11 实测，Duet 能读 Claude 项目里的指示和资料，把要点整理进 Drive 文件夹，再让另一个项目的 Claude 读取；他认为「能不能去读 Claude 项目里的内容」这一点「只有 Duet 能做到」（[note Duet 一天后篇]({{< relref "/docs/industry/sources/community/2026-12-11-note-duet-one-day-projects" >}})）。
- Vaul Labs 的作者为每个客户建一个频道，每个频道都与已有的 Claude 项目相连，因此一开始就知道在做什么（[四款并行两周体验]({{< relref "/docs/industry/sources/community/2026-12-10-vaullabs-fall-for-grokbot" >}})）。
- DevelopersIO 的实测者让 Duet 向 Claude Code 会话传话，确认卡注明：Duet 聊天的上下文有时会与会话共享，「即使删除 Duet 的聊天，该上下文也不会从会话中删除」（[Duet联动Claude Code实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-developersio-duet-claude-code" >}})）。

这推翻了 11 月的几条边界报告，变化发生在 11 月到 12-10 之间：automateherlife 的作者 11-11 发现 Duet 不使用 Claude 里设置好的项目指令，规则要在主聊天里另说一遍（[automateherlife：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-11-claude-duet-first-day" >}})）；Aakash 认为它对本地 Claude Code 会话的回忆做得不好（[Aakash 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-31-aakash-claude-duet-review" >}})）；有评测者 11-08 认为 Duet 建立在 Chat 和 Cowork 之上，「够不到只存在于你本地 Code 配置里的东西」，几小时后 Duet 推送更新，可以查看他的 Claude Code 会话和 Cowork 任务并给它们发消息（[Duet 短臂私人助理]({{< relref "/docs/claude-duet/sources/community/2026-11-08-duet-review-short-arms" >}})）。

推断：Duet 的记忆策略仍是把 Claude 账号当作上下文的来源，自身不另建个人数据档案；12-10 的变化是把「账号」的范围从聊天、记忆、连接器扩到项目和编码会话。代价是默认读得很宽，用户要自己收窄（项目开关、Team 所有者的开关）。本地文件仍要靠附加、放入或用 Mac 应用打开（见[运行环境]({{< relref "/docs/claude-duet/analysis/runtime" >}})）。

## 保留、断开与重置

| 操作 | 结果 | 资料 |
| --- | --- | --- |
| 正常使用 | 保留对话历史及其记忆，在任务之间携带上下文，直到用户删除历史或重置 | [安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}}) |
| 断开某个应用 | 从那一刻起停止新的访问；已读取的信息可以留在聊天、任务和记忆中，直到用户重置记忆 | [安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})、[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}}) |
| 重置记忆 | 可以随时从应用设置中重置 | [安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})、[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}}) |
| 学习写作风格 | 12-10 起官方称学习前会先询问 | [工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}}) |
| 删除 Duet 数据 | Duet 的计划任务停止、1Password 与付款钱包断开；其他连接器和保存到 Claude 账号的记忆不删除，部分成果物和文件可能保留 | [帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}}) |
| 删除账号 | 清除 Duet 存储的所有内容 | [安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}}) |

其他与保留有关的说法：Mac 版的通话内容，包括附近的人说的话，可能保存在聊天中（[帮助：Mac 版安装使用]({{< relref "/docs/claude-duet/sources/official/2026-12-10-help-install-use-mac" >}})）；CyberQ 截图里导出数据的说明写着副本中可能尚未包含 Duet 的数据（[CyberQ 台湾注入实测]({{< relref "/docs/claude-duet/sources/media/2026-12-11-cyberq-taiwan-prompt-injection-test" >}})）；DevelopersIO 看到的引导页写明，组织的所有者可能可以读取 Claude 的笔记或查看 Duet 的其他数据（[Duet联动Claude Code实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-developersio-duet-claude-code" >}})）。有用户为了把与 Duet 的对话留在自己的知识库里，让 Duet 每晚 23:47 把对话写进一份 Claude Doc，再由电脑上的脚本导入（[Duet 三日试用]({{< relref "/docs/claude-duet/sources/community/2026-12-04-shumatsu-duet-three-days" >}})）。

凭证不进入记忆：12-10 改写的安全文章称，Duet 设计为看不到用户在其登录表单中输入的密码、浏览器 Cookie 和已连接应用的登录令牌，并且不能把它们保存到记忆中；网站代码和 Cookie 不会到达 Duet 的记忆（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）。10 月版的说法是「永远看不到」，12-10 改为「设计为看不到」（据资料页收录说明）。

训练：CyberQ 看到的引导第三页写明，Duet 学习用户的工作偏好时「適用您的 Claude 模型訓練設定」（[CyberQ 台湾注入实测]({{< relref "/docs/claude-duet/sources/media/2026-12-11-cyberq-taiwan-prompt-injection-test" >}})）。LaoZhang AI 的对照表此前也称其训练数据遵循 Claude 账户的训练设置（[LaoZhang：入门成本对比]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}})，据厂商文档整理）；Freistyle AI 的对照表在这一栏写「Duet 页面未说明」（[Freistyle AI：小企业六款对比]({{< relref "/docs/industry/sources/community/2026-11-05-ai-agents-compared-small-business" >}})）。Duet 的官方文章和帮助页仍没有单独谈训练。

## 主线程与频道共享一份记忆

帮助文档称主线程保持在一处，用户可以为不同主题建立独立频道，频道共享同一份记忆（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。三周长测的作者提醒，频道共享记忆，但各有自己的对话，一个频道里的 Duet 未必知道另一个频道刚讨论过什么（[Duet 三周长测]({{< relref "/docs/claude-duet/sources/community/2026-11-15-claude-duet-three-week-test" >}})）。用户描述的用法更进一步：Duet 可以自己创建和管理频道，频道之间能互相看到和引用（[fig.blue]({{< relref "/docs/claude-duet/sources/community/2026-10-29-figblue-duet-is-the-future" >}})）；每个频道保留自己的常设指令，用户可以让一个频道改写自己的指令，去读取其他每个频道并汇报状态，这是用户自己搭的「幕僚长」频道，不是内置功能（[Aakash 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-31-aakash-claude-duet-review" >}})）。两周长测的作者也把「Everything」频道改成幕僚长，并把相当多内容从 Claude 记忆移到幕僚长使用的规则文件里（[两周使用 Duet：幕僚长频道]({{< relref "/docs/claude-duet/sources/community/2026-12-07-duet-two-week-test" >}})）。

## 继承的上下文：最被称道，也有边界

多名评测者把 Duet 的长处归于继承来的 Claude 上下文。Aakash 称，因为 Duet 从他长期使用的 Claude 那里获得了上下文，会议准备和晨报明显优于 Dots、Grok Bot、Muse、Instinct，邮件草稿也更好，第一条消息就给出了他这一周的画像（[Aakash 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-31-aakash-claude-duet-review" >}})）。aiagentslibrary 的测试里，点名让 Duet 使用作者的 Website Builder 技能时页面得 10/10，普通请求 8.9/10，作者说明只测了一个技能、一份简报（[aiagentslibrary：Duet 与 Muse]({{< relref "/docs/industry/sources/community/2026-10-22-aiagentslibrary-duet-vs-muse" >}})）。

边界也被反复提到：

- Claire Vo 发现 Duet 继承了 Claude 的插件和连接器，能读取她账号里的产物（artifacts），但她的本地技能没有带过来；她怀疑需要先发布为 Claude 插件，没有验证。她的看法是，已有产物、已连接服务和本地技能是不同类型的上下文，「访问同一个账号并不意味着可以访问让原工作流运转的每一种要素」（[Claire Vo 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-26-chatprd-claire-vo-duet-review" >}})）。
- Aakash 观察到，上下文稀薄时它以作者口吻编造内容，上下文丰富（有代码仓库）时则改为追问（[Aakash 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-31-aakash-claude-duet-review" >}})）。
- ChatPRD 的家庭报纸任务中，Duet 只拿到工作日历，发现缺少相关日历权限后只交出 Markdown 大纲；作者提醒，表面上的智能差异可能只是访问权限的差异（[ChatPRD：九项任务]({{< relref "/docs/industry/sources/community/2026-10-29-chatprd-four-agents-nine-tasks" >}})）。
- Qiita 的作者对照刚开始用、没有积累记忆的 Duet 和已用约一个月的 Muse，结果「并没有那么大的差别」，计划等记忆积累后重测（[双智能体同题对照实测]({{< relref "/docs/industry/sources/community/2026-12-01-qiita-duet-vs-muse-comparison" >}})）。

## 偏好笔记与规则

官方教程建议给 Duet 留下关于偏好的笔记，并写上理由和上下文，这样它在没见过的情况下也能判断；接入后先问它「你了解我本人和我的工作哪些情况」「你认为我的优先级是什么」，核对并纠正它掌握的背景（[学院教程：主动处理日常任务]({{< relref "/docs/claude-duet/sources/official/2026-11-30-use-claude-duet-proactively-handle-tasks" >}})）。12-10 版帮助页把审批上的偏好做成长期规则：告诉 Duet 哪些步骤可以不问，之后可以在设置 > 规则里修改（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。

用户的做法与观察：

- automateherlife 的作者用一条消息立了三条规则（关闭而不删除、标 Done 时加日期、署名 Claude Duet），Duet 复述时把其中一条存得比作者写的更谨慎：做好并记录，但等同意后才发布（[automateherlife：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-11-claude-duet-first-day" >}})）。
- Taylor 发现频道指令（如回复开头先写标题）会存进记忆，但要在每个频道各设一遍（[Taylor 拆解]({{< relref "/docs/claude-duet/sources/community/2026-11-13-claude-duet-teardown-blind-developer" >}})）。
- Kushal Banda 转述的用户习惯是重复自己两三次之后才写成规则（[Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}})）。
- innovaTopia 的作者设的「设计服务只读」规则生效，故意让它用 Canva 做图时它引用规则拒绝；检查和晨报不读 XServer 的规则让次日晨报不再提这个服务，但作者无法从界面确认后台是否仍去读。作者问 Duet 时得到的说明是：Claude 账号的记忆关闭时，称呼等偏好不会留到下一次对话，但批准过的规则和作业记录会保留，作者没有跨对话验证（[Innovatopia 两日实测]({{< relref "/docs/claude-duet/sources/media/2026-12-13-innovatopia-duet-two-day-test" >}})）。
- note.com 的作者定下「邮件只在简报时看」，午间测试里 5 封邮件都保持未读；但 Duet 在巡查时也读了邮件，被问到后主动承认，只读未改（[note Duet 一天后篇]({{< relref "/docs/industry/sources/community/2026-12-11-note-duet-one-day-projects" >}})）。

## 继承的上下文：实测记录

| 观察 | 资料 |
| --- | --- |
| 把 Gemini 汇总的会议纪要邮件与 Slack 私信联系起来，从每周一对一的共享 Google Doc 推断出谁是上司；起草的 Slack 消息模仿了作者全小写的习惯和内部缩写 | [The Verge 一周实测]({{< relref "/docs/claude-duet/sources/media/2026-11-13-theverge-claude-duet-hands-on" >}}) |
| 连接 Slack 后接上作者原 OpenClaw 智能体留下的做了一半的工作，不用重新解释 | [Natalie Walls：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-13-natalie-walls-first-day" >}}) |
| 找到作者在普通 Claude 里搭好的通讯技能，未经提示就用它起草 | [Mike Murphy：设置指南]({{< relref "/docs/claude-duet/sources/community/2026-11-25-claude-duet-setup-guide" >}}) |
| 从作者已发送的 9 封邮件学文风起草 | [Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}}) |
| 把以前在 Claude 里写的视频 Prompt 整理进 Notion，带标题、描述和索引；作者没有核查完整性 | [AI超元域：实测复盘]({{< relref "/docs/claude-duet/sources/community/2026-10-29-claude-duet-workflow-review" >}}) |
| 导入账号上下文后仍说信息太少，请作者描述自己的工作 | [No Code MBA：初次设置]({{< relref "/docs/claude-duet/sources/community/2026-11-11-nocode-mba-duet-review" >}}) |
| 「你把什么接给 Duet，它就知道什么」：看不到没接入的提案模板 | [4Spot：Duet 评测]({{< relref "/docs/claude-duet/sources/community/2026-11-18-claude-duet-review-4spot" >}}) |
| 设置界面显示「Already knows your setup」，作者推断它不是一张白纸 | [找找AI：一周邮箱]({{< relref "/docs/claude-duet/sources/community/2026-11-20-zhaozhaoai-duet-email-week" >}})、[Zapier 上手实测]({{< relref "/docs/claude-duet/sources/community/2026-11-04-zapier-what-is-claude-duet" >}}) |
| 要某人的邮箱时说没有，知道这个人在另一处出现过，却没有那处的访问权限 | [Duet 短臂私人助理]({{< relref "/docs/claude-duet/sources/community/2026-11-08-duet-review-short-arms" >}}) |
| 登录后平时让 Claude 记住的内容、连接和技能原样继承，Duet 还据平时对话写了一句对作者工作的分析 | [Duet 首日试用四优点]({{< relref "/docs/claude-duet/sources/community/2026-12-01-duet-first-day-four-points" >}}) |
| 根据已连接的日历、GitHub 和此前的对话历史，把次日轮到作者写的 Advent Calendar 文章列为当天事项 | [Qiita Duet 盯守与手机开发]({{< relref "/docs/claude-duet/sources/community/2026-12-09-qiita-duet-advent-watch-todo" >}}) |
| 问 LinkedIn 计划的下一步时，它在前一天的另一个 Claude 对话里找到了这份计划 | [Medium Duet 首日实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-medium-first-day-duet" >}}) |
| 晨报记住了 Google 几天前告知的索引问题，提示修复后仍有页面未收录 | [NeatRead 四款实测对照]({{< relref "/docs/industry/sources/community/2026-12-12-neatread-duet-dots-muse-grok" >}}) |
| 对作者忘了标记完成或已改主意的事每天跟进，作者认为可能反而增加工作量 | [Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}}) |

## 记忆比连接活得更久

断开某个应用后，已经读到的信息可以留在聊天、任务和记忆中，要手动重置（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})、[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）；删除 Duet 数据也不会删除保存到 Claude 账号的记忆（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。DEV Community 的作者据此推断，从不可信邮件读到的内容可能塑造智能体的记忆，而记忆「比连接活得更久」，建议断开账号时同时重置记忆并定期检查（[DEV：先开口的控制权]({{< relref "/docs/claude-duet/sources/community/2026-11-14-devto-claude-duet-control" >}})，资料作者观点）。AgentConnect 把这一点归为与「撤销权限不清除已有上下文或记忆是同一类边界问题」（[AgentConnect：路由与权限]({{< relref "/docs/industry/sources/community/2026-11-23-agentconnect-always-on-routing" >}})）。TechRounder 提醒，完全撤销要在 Claude 设置、记忆设置、Duet 钱包三处分别操作（[TechRounder：信息防火墙]({{< relref "/docs/claude-duet/sources/community/2026-10-22-claude-duet-information-firewall" >}})）。12-10 起又多了一处：与 Claude Code 会话共享过的上下文，删除 Duet 聊天后仍留在会话里（[Duet联动Claude Code实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-developersio-duet-claude-code" >}})）。

推断：12-10 之后 Duet 读取的范围更宽（项目、编码会话默认可读），而删除的范围仍分散在 Duet 数据、Claude 账号记忆、各个会话三处，读到的内容留在哪里比 11 月更难掌握。

有日本用户在未被委托时看到 Duet 打开了他与 Muse、Claude 联络用的共享文件夹，Duet 主动报告内容没有用到任何地方；作者建议连接 AI 专用账号，事先定好连什么、读什么（[note Duet 对 Muse 前篇]({{< relref "/docs/industry/sources/community/2026-12-11-note-duet-vs-muse-morning-brief" >}})）。The Verge 的作者写道，明知 Duet 能读到她发的每封邮件、草稿和 Slack 消息，「还是挺怪的」，尽管是她自己选择共享（[The Verge 一周实测]({{< relref "/docs/claude-duet/sources/media/2026-11-13-theverge-claude-duet-hands-on" >}})）。

## 12 月中旬的实测补充

- XDA 的作者连上 Slack、Asana 等应用后，Duet 几分钟内交叉比对，拼出作者学生与科技记者两条工作线和答应过的事，作者称「我不必自我介绍」；频道可以分隔对话，但共用 Claude 对用户的了解（[XDA：Duet 多日实测]({{< relref "/docs/claude-duet/sources/media/2026-12-13-xda-duet-manage-my-life" >}})）。
- 台湾的实测者在设置页看到「连接」所列全部从 Claude 账号沿用，装好那一刻 Duet 能看的范围就是在 Claude 里连过的全部（[Moksa：Duet 台湾实测]({{< relref "/docs/claude-duet/sources/community/2026-12-13-moksa-duet-taiwan-test" >}})）。
- 有用户拒绝 Duet 推荐的 n8n 后，Duet 表示不再推荐，并记住了将来要用也是本地 Docker（[Medium：Duet 第二日实测]({{< relref "/docs/claude-duet/sources/community/2026-12-12-medium-second-day-duet" >}})）。

## 12 月下旬：跨项目检索是长处，长对话是短处

- **跨项目审计**：Producing Paradise 的作者让 Duet 浏览 16 个项目里的约 310 个聊天（主要看标题），找出约 60 个建在项目之外的聊天，并发现同一信息在各项目指令之间已经不一致。普通 Claude 聊天只能搜当前项目，或搜不属于任何项目的聊天；Duet 需要打开「搜索并引用聊天」设置（[Duet 审计聊天实测]({{< relref "/docs/claude-duet/sources/community/2026-12-30-producing-paradise-duet-audit" >}})）。这是 Duet 相对 Claude 应用的一项具体能力差别。
- **同一作者的任务板**：154 张开放卡片中重排 46 张、改写 13 张、关闭 12 张，依据是标题和下一步，没有读完每张卡（[Duet 审计聊天实测]({{< relref "/docs/claude-duet/sources/community/2026-12-30-producing-paradise-duet-audit" >}})）。
- **单频道堆积**：Android Police 的作者把五天的内容都放在主频道，Duet 不断回查 15 到 30 分钟前说过的话，作者要反复提醒；原因是作者的推测（[用错 Duet 的 60 小时]({{< relref "/docs/claude-duet/sources/media/2026-12-26-android-police-duet-60-hours" >}})）。
- **不同来源互相校正**：Duet 比对自己的记忆和邮件，指出另一款智能体 Muse 长期沿用的一个日期前提有误，作者确认 Duet 是对的；它同时也带来了未经确认的说法（[三款智能体串联实验]({{< relref "/docs/industry/sources/community/2026-12-12-neko-three-agents-relay" >}})）。
- **不用自我介绍**：多名作者再次报告，首次打开就知道在办项目和写作风格（[10 小时实测]({{< relref "/docs/claude-duet/sources/community/2026-12-14-sergio-10-hours" >}})），能把人名对应到项目（[Android Police 取代 Gemini]({{< relref "/docs/claude-duet/sources/media/2026-12-20-android-police-replacing-gemini" >}})）。LabHounds 的作者则为此不安，因为他从没告诉 Duet 自己的网站，而它给的建议还是过时的（[LabHounds 成本实测]({{< relref "/docs/claude-duet/sources/community/2026-12-15-labhounds-cost-review" >}})）。
- **另存一份长期上下文**：Android Police 的作者让 Duet 把内容同步进 Obsidian，以防清单变长后出现幻觉和上下文漂移（[Android Police 语音记笔记]({{< relref "/docs/claude-duet/sources/media/2026-12-28-android-police-note-taking" >}})）。

推断：继承账号上下文的优势在 12 月的实测里更明确，可以落到跨项目检索这样具体的能力；短处在单个对话过长之后的近期记忆。官方没有说明主对话如何压缩或检索旧内容。

## 资料缺口

- Duet 记忆的形成方式与存放形态的官方说明；在 Duet 中查看、逐条编辑、删除记忆的方式（目前只有第三方转述和截图）。
- Duet 记忆与 Claude 主应用记忆的关系：Duet 中形成的记忆、偏好笔记、长期规则是否回写到 Claude 账号；Claude 账号记忆关闭时 Duet 保留什么（目前只有 Duet 自己的回答）。
- 本地 Claude Code 会话、本地技能进入 Duet 的具体条件（受信任设备的要求、Team 默认值）；12-10 之后是否仍有项目指令不生效的情况。
- 历史聊天多久后可被 Duet 搜索到；主对话变长后如何压缩、检索旧内容。
- Duet 数据是否用于训练的官方说明：目前只有引导页一句适用 Claude 模型训练设置（据 CyberQ 截图），官方文章与帮助页未谈。
- 数据导出何时包含 Duet 数据。

## 主要资料

- 官方：[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})（沿用记忆、技能、连接器）、[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})（12-10 版：搜索历史聊天、频道共享记忆、项目与 Claude Code、断开与删除数据、长期规则）、[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})（12-10 版：保留与删除、凭证不进记忆）、[学院教程：主动处理日常任务]({{< relref "/docs/claude-duet/sources/official/2026-11-30-use-claude-duet-proactively-handle-tasks" >}})（偏好笔记、核对它知道什么）
- 媒体：[The Verge 一周实测]({{< relref "/docs/claude-duet/sources/media/2026-11-13-theverge-claude-duet-hands-on" >}})（推断上司、模仿文风、「挺怪的」）、[XDA：Duet 多日实测]({{< relref "/docs/claude-duet/sources/media/2026-12-13-xda-duet-manage-my-life" >}})（几分钟拼出两条工作线、频道共用记忆）
- 社区：[automateherlife：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-11-claude-duet-first-day" >}})（规则与项目指令）、[Taylor 拆解]({{< relref "/docs/claude-duet/sources/community/2026-11-13-claude-duet-teardown-blind-developer" >}})（频道指令）、[Natalie Walls：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-13-natalie-walls-first-day" >}})、[Mike Murphy：设置指南]({{< relref "/docs/claude-duet/sources/community/2026-11-25-claude-duet-setup-guide" >}})、[Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}})、[No Code MBA：初次设置]({{< relref "/docs/claude-duet/sources/community/2026-11-11-nocode-mba-duet-review" >}})、[4Spot：Duet 评测]({{< relref "/docs/claude-duet/sources/community/2026-11-18-claude-duet-review-4spot" >}})、[AI超元域：实测复盘]({{< relref "/docs/claude-duet/sources/community/2026-10-29-claude-duet-workflow-review" >}})（继承上下文的实测）、[DEV：先开口的控制权]({{< relref "/docs/claude-duet/sources/community/2026-11-14-devto-claude-duet-control" >}})、[AgentConnect：路由与权限]({{< relref "/docs/industry/sources/community/2026-11-23-agentconnect-always-on-routing" >}})、[TechRounder：信息防火墙]({{< relref "/docs/claude-duet/sources/community/2026-10-22-claude-duet-information-firewall" >}})（记忆与撤销）、[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})、[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})（查看与修改）、[Aakash 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-31-aakash-claude-duet-review" >}})（上下文带来的优势、编造、频道指令）、[Claire Vo 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-26-chatprd-claire-vo-duet-review" >}})（本地技能未继承）、[fig.blue]({{< relref "/docs/claude-duet/sources/community/2026-10-29-figblue-duet-is-the-future" >}})（频道管理）、[aiagentslibrary：Duet 与 Muse]({{< relref "/docs/industry/sources/community/2026-10-22-aiagentslibrary-duet-vs-muse" >}})（技能测试）、[ChatPRD：九项任务]({{< relref "/docs/industry/sources/community/2026-10-29-chatprd-four-agents-nine-tasks" >}})（权限差异）、[LaoZhang：入门成本对比]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}})、[Freistyle AI：小企业六款对比]({{< relref "/docs/industry/sources/community/2026-11-05-ai-agents-compared-small-business" >}})（训练条款）、[Moksa：Duet 台湾实测]({{< relref "/docs/claude-duet/sources/community/2026-12-13-moksa-duet-taiwan-test" >}})（连接全部沿用）、[Medium：Duet 第二日实测]({{< relref "/docs/claude-duet/sources/community/2026-12-12-medium-second-day-duet" >}})（记住偏好）
- 2026-12-13 补充：
  - 官方：[产品页]({{< relref "/docs/claude-duet/sources/official/2026-11-05-product-page" >}})（两个界面共用记忆与成果物）、[工作的新节奏]({{< relref "/docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet" >}})（插件、学写作风格前先问）、[帮助：Mac 版安装使用]({{< relref "/docs/claude-duet/sources/official/2026-12-10-help-install-use-mac" >}})（Mac 通话内容保存）
  - 媒体：[CyberQ 台湾注入实测]({{< relref "/docs/claude-duet/sources/media/2026-12-11-cyberq-taiwan-prompt-injection-test" >}})（引导页的项目访问、训练设置、导出说明）、[Innovatopia 两日实测]({{< relref "/docs/claude-duet/sources/media/2026-12-13-innovatopia-duet-two-day-test" >}})（项目选择、规则生效、记忆关闭时保留什么）、[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})（每天跟进）
  - 社区：[note Duet 一天后篇]({{< relref "/docs/industry/sources/community/2026-12-11-note-duet-one-day-projects" >}})（读 Claude 项目、违反约定、历史聊天搜索）、[Duet联动Claude Code实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-developersio-duet-claude-code" >}})（与 Claude Code 会话共享上下文、所有者可读笔记）、[Duet 短臂私人助理]({{< relref "/docs/claude-duet/sources/community/2026-11-08-duet-review-short-arms" >}})（够不到本地 Code、11-08 更新）、[Duet 三周长测]({{< relref "/docs/claude-duet/sources/community/2026-11-15-claude-duet-three-week-test" >}})（频道各有对话、搜索不含项目聊天）、[四款并行两周体验]({{< relref "/docs/industry/sources/community/2026-12-10-vaullabs-fall-for-grokbot" >}})（频道连 Claude 项目）、[两周使用 Duet：幕僚长频道]({{< relref "/docs/claude-duet/sources/community/2026-12-07-duet-two-week-test" >}})（幕僚长规则文件）、[三产品技术比较]({{< relref "/docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison" >}})（应要求删除）、[双智能体同题对照实测]({{< relref "/docs/industry/sources/community/2026-12-01-qiita-duet-vs-muse-comparison" >}})（无积累记忆的对照）、[note Duet 对 Muse 前篇]({{< relref "/docs/industry/sources/community/2026-12-11-note-duet-vs-muse-morning-brief" >}})（打开共享文件夹）、[Duet 首日试用四优点]({{< relref "/docs/claude-duet/sources/community/2026-12-01-duet-first-day-four-points" >}})、[Qiita Duet 盯守与手机开发]({{< relref "/docs/claude-duet/sources/community/2026-12-09-qiita-duet-advent-watch-todo" >}})、[Medium Duet 首日实测]({{< relref "/docs/claude-duet/sources/community/2026-12-11-medium-first-day-duet" >}})、[NeatRead 四款实测对照]({{< relref "/docs/industry/sources/community/2026-12-12-neatread-duet-dots-muse-grok" >}})（继承上下文的实测）、[Duet 三日试用]({{< relref "/docs/claude-duet/sources/community/2026-12-04-shumatsu-duet-three-days" >}})（自建对话导出）
- 2027-01-01 补充：媒体 [用错 Duet 的 60 小时]({{< relref "/docs/claude-duet/sources/media/2026-12-26-android-police-duet-60-hours" >}})（单频道回查）、[Android Police 取代 Gemini]({{< relref "/docs/claude-duet/sources/media/2026-12-20-android-police-replacing-gemini" >}})、[Android Police 语音记笔记]({{< relref "/docs/claude-duet/sources/media/2026-12-28-android-police-note-taking" >}})（Obsidian）；社区 [Duet 审计聊天实测]({{< relref "/docs/claude-duet/sources/community/2026-12-30-producing-paradise-duet-audit" >}})（跨项目审计）、[三款智能体串联实验]({{< relref "/docs/industry/sources/community/2026-12-12-neko-three-agents-relay" >}})（纠正另一智能体的前提）、[10 小时实测]({{< relref "/docs/claude-duet/sources/community/2026-12-14-sergio-10-hours" >}})、[LabHounds 成本实测]({{< relref "/docs/claude-duet/sources/community/2026-12-15-labhounds-cost-review" >}})（继承上下文）。
