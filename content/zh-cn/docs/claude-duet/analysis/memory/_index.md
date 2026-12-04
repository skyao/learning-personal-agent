---
title: "Claude Duet：记忆与上下文"
linkTitle: "记忆与上下文"
weight: 20
analyzedAt: 2026-12-04
sourcesUntil: 2026-12-03
description: >
  Claude Duet 直接沿用用户 Claude 账号的记忆、技能、连接器和历史聊天，频道共享一份记忆，规则可存进它自己的笔记；断开应用只停止新的访问，已了解的内容保留到用户重置记忆。继承来的上下文是评测者最称道的部分，但项目指令、本地技能和本地 Claude Code 会话带不过来。
---

## 概要

- Duet 的上下文来自用户已有的 Claude 账号：记忆、技能、已连接应用「从第一条消息起就已就位」，还能搜索用户在 Claude 中的历史聊天。设置时的「Already knows your setup」界面列出继承来的连接器，用户在普通 Claude 里搭的技能 Duet 会自己找来用。
- 官方 11 月底的教程补充了用法：Duet 可以保存关于用户偏好的笔记，建议写上理由，好让它判断以后的情况；接入后先问它「你了解我和我的工作哪些情况」，核对并纠正。用户的规则同样存进它自己的笔记，频道的常设指令要在每个频道各设一遍。
- 保留与删除的规则没有变：对话历史和记忆保留到用户删除或重置；断开某个应用只停止新的访问，已了解的内容保留到重置记忆；删除账号清除全部。第三方据厂商文档称记忆可以在 Claude 设置中查看和修改，官方 Duet 资料没有描述记忆何时写入、存在哪里。
- 继承的上下文让 Duet 起步快：The Verge 的作者看到它从共享文档推断出谁是上司，草稿模仿了作者的文风；有用户接上前一个智能体在 Slack 留下的半截工作。边界也更清楚：它不使用 Claude 里的项目指令，看不到本地 Claude Code 会话；导入账号上下文后，它仍要用户用自己的话描述工作。
- 被讨论的风险：记忆比连接活得更久，从不可信邮件读到的内容可能留在记忆里；The Verge 的作者明知是自己选择共享，仍觉得它读到每封邮件「挺怪的」。
- 凭证不进记忆：官方称 Duet 不能把密码、Cookie、登录令牌保存到记忆中。

## 沿用 Claude 账号的记忆、技能与连接器

发布稿称 Duet 沿用用户 Claude 账号中的记忆、技能和已连接应用，因此设置只需很少工作（[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})）。帮助文档写明这些「从第一条消息起就已就位」；Duet 可以搜索用户过去的聊天，包括 Duet 中的聊天和用户在项目之外的 Claude 聊天，删除的聊天会从搜索中移除；这与 Claude 的「搜索并引用聊天」是同一个设置，可在 设置 > 你的 Claude 中关闭（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。安全文章补充，Claude 从早先对话中记住的细节也可在 Duet 中使用（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）。

帮助文档还写明，Duet 给出数字或摘要时会说明出自哪封邮件、哪个文件或哪张电子表格（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。

官方资料没有说明 Duet 记忆何时写入、存在哪里；AIMultiple 据厂商文档称，记忆可以在 Claude 的设置中查看和修改（[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})），Chase Keating 的评分卡据此给「记忆与技能」A−，他评分时最看重记忆是否可读可改（[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})）。这一点与 Muse 形成对照：Muse 的记忆是用户可以查看和编辑的 Markdown 文件（见 [Muse：记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}})）。

## 保留、断开与重置

| 操作 | 结果 | 资料 |
| --- | --- | --- |
| 正常使用 | 保留对话历史及其记忆，在任务之间携带上下文，直到用户删除历史或重置 | [安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}}) |
| 断开某个应用 | 从那一刻起停止新的访问；Duet 已从中了解到的内容保留，直到用户重置其记忆 | [安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})、[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}}) |
| 重置记忆 | 在应用设置中随时可做 | [帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}}) |
| 删除账号 | 清除 Duet 存储的所有内容 | [安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}}) |

凭证不进入记忆：官方称 Duet 永远看不到用户的密码、Cookie 和登录令牌，也无法把它们保存到记忆中；网站代码和 Cookie 留在浏览器机器上（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）。

LaoZhang AI 的对照表把 Duet 列为「断开应用不删除已了解的内容」一类，并称其训练数据遵循 Claude 账户的训练设置、Anthropic 消费者政策排除原始连接器内容（[LaoZhang：入门成本对比]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}})，据厂商文档整理）。Duet 自己的官方资料没有谈训练；Freistyle AI 的对照表在这一栏写「Duet 页面未说明」（[Freistyle AI：小企业六款对比]({{< relref "/docs/industry/sources/community/2026-11-05-ai-agents-compared-small-business" >}})）。

## 主线程与频道共享一份记忆

帮助文档称主线程保持在一处，用户可以为不同主题建立独立频道，频道共享同一份记忆（[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})）。用户描述的用法更进一步：Duet 可以自己创建和管理频道，频道之间能互相看到和引用（[fig.blue]({{< relref "/docs/claude-duet/sources/community/2026-10-29-figblue-duet-is-the-future" >}})）；每个频道保留自己的常设指令，用户可以让一个频道改写自己的指令，去读取其他每个频道并汇报状态，这是用户自己搭的「幕僚长」频道，不是内置功能（[Aakash 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-31-aakash-claude-duet-review" >}})）。

## 继承的上下文：最被称道，也有边界

多名评测者把 Duet 的长处归于继承来的 Claude 上下文。Aakash 称，因为 Duet 从他长期使用的 Claude 那里获得了上下文，会议准备和晨报明显优于 Dots、Grok Bot、Muse、Instinct，邮件草稿也更好，第一条消息就给出了他这一周的画像（[Aakash 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-31-aakash-claude-duet-review" >}})）。aiagentslibrary 的测试里，点名让 Duet 使用作者的 Website Builder 技能时页面得 10/10，普通请求 8.9/10，作者说明只测了一个技能、一份简报（[aiagentslibrary：Duet 与 Muse]({{< relref "/docs/industry/sources/community/2026-10-22-aiagentslibrary-duet-vs-muse" >}})）。

边界也被反复提到：

- Claire Vo 发现 Duet 继承了 Claude 的插件和连接器，能读取她账号里的产物（artifacts），但她的本地技能没有带过来；她怀疑需要先发布为 Claude 插件，没有验证。她的看法是，已有产物、已连接服务和本地技能是不同类型的上下文，「访问同一个账号并不意味着可以访问让原工作流运转的每一种要素」（[Claire Vo 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-26-chatprd-claire-vo-duet-review" >}})）。
- Aakash 认为 Duet「还没有把回忆做得很好」，尤其是对本地 Claude Code 会话；上下文稀薄时它以作者口吻编造内容，上下文丰富（有代码仓库）时则改为追问（[Aakash 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-31-aakash-claude-duet-review" >}})）。
- ChatPRD 的家庭报纸任务中，Duet 只拿到工作日历，发现缺少相关日历权限后只交出 Markdown 大纲；作者提醒，表面上的智能差异可能只是访问权限的差异（[ChatPRD：九项任务]({{< relref "/docs/industry/sources/community/2026-10-29-chatprd-four-agents-nine-tasks" >}})）。

推断：Duet 的记忆策略是把 Claude 账号当作上下文的来源，自身不另建个人数据档案。好处是老用户零设置就有上下文，代价是它的上限取决于用户在 Claude 里积累了多少、放在哪里；放在本机（本地技能、Claude Code 会话、本地文件）的部分目前够不到。这与它看不到本机文件的运行环境一致（见[运行环境]({{< relref "/docs/claude-duet/analysis/runtime" >}})）。

## 偏好笔记与规则

官方教程建议给 Duet 留下关于偏好的笔记，并写上理由和上下文，这样它在没见过的情况下也能判断；接入后先问它「你了解我本人和我的工作哪些情况」「你认为我的优先级是什么」，核对并纠正它掌握的背景（[学院教程：主动处理日常任务]({{< relref "/docs/claude-duet/sources/official/2026-11-30-use-claude-duet-proactively-handle-tasks" >}})）。

用户的做法与此一致：

- automateherlife 的作者用一条消息立了三条规则（关闭而不删除、标 Done 时加日期、署名 Claude Duet），Duet 复述时把其中一条存得比作者写的更谨慎：做好并记录，但等同意后才发布（[automateherlife：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-11-claude-duet-first-day" >}})）。作者还发现 Duet 不使用 Claude 里设置好的项目指令，规则要在主聊天里另说一遍（同上）。
- Taylor 发现频道指令（如回复开头先写标题）会存进记忆，但要在每个频道各设一遍（[Taylor 拆解]({{< relref "/docs/claude-duet/sources/community/2026-11-13-claude-duet-teardown-blind-developer" >}})）。
- Kushal Banda 转述的用户习惯是重复自己两三次之后才写成规则（[Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}})）。

## 继承的上下文：11 月的实测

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

## 记忆比连接活得更久

断开某个应用后，已经从中提取进记忆的事实不会自动删除，要手动重置（[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})）。DEV Community 的作者据此推断，从不可信邮件读到的内容可能塑造智能体的记忆，而记忆「比连接活得更久」，建议断开账号时同时重置记忆并定期检查（[DEV：先开口的控制权]({{< relref "/docs/claude-duet/sources/community/2026-11-14-devto-claude-duet-control" >}})，资料作者观点）。AgentConnect 把这一点称为「撤销权限不清除已有记忆」的边界问题（[AgentConnect：路由与权限]({{< relref "/docs/industry/sources/community/2026-11-23-agentconnect-always-on-routing" >}})）。TechRounder 提醒，完全撤销要在 Claude 设置、记忆设置、Duet 钱包三处分别操作（[TechRounder：信息防火墙]({{< relref "/docs/claude-duet/sources/community/2026-10-22-claude-duet-information-firewall" >}})）。

The Verge 的作者写道，明知 Duet 能读到她发的每封邮件、草稿和 Slack 消息，「还是挺怪的」，尽管是她自己选择共享（[The Verge 一周实测]({{< relref "/docs/claude-duet/sources/media/2026-11-13-theverge-claude-duet-hands-on" >}})）。

## 资料缺口

- Duet 记忆的形成方式与存放形态的官方说明；在 Duet 中查看、逐条编辑、删除记忆的方式（目前只有第三方转述）。
- Duet 记忆与 Claude 主应用记忆的关系：Duet 中形成的记忆和偏好笔记是否回写到 Claude 账号。
- 项目指令、本地技能、本地 Claude Code 会话能否、如何进入 Duet。
- Duet 数据是否用于训练的官方说明（隐私资料不足，未单独成页，见产品总览的主题分析表）。

## 主要资料

- 官方：[推出 Claude Duet]({{< relref "/docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet" >}})（沿用记忆、技能、连接器）、[帮助：开始使用]({{< relref "/docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet" >}})（搜索历史聊天、频道共享记忆、断开与重置）、[安全、隐私与安全性]({{< relref "/docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security" >}})（保留与删除、凭证不进记忆）、[学院教程：主动处理日常任务]({{< relref "/docs/claude-duet/sources/official/2026-11-30-use-claude-duet-proactively-handle-tasks" >}})（偏好笔记、核对它知道什么）
- 媒体：[The Verge 一周实测]({{< relref "/docs/claude-duet/sources/media/2026-11-13-theverge-claude-duet-hands-on" >}})（推断上司、模仿文风、「挺怪的」）
- 社区：[automateherlife：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-11-claude-duet-first-day" >}})（规则与项目指令）、[Taylor 拆解]({{< relref "/docs/claude-duet/sources/community/2026-11-13-claude-duet-teardown-blind-developer" >}})（频道指令）、[Natalie Walls：第一天]({{< relref "/docs/claude-duet/sources/community/2026-11-13-natalie-walls-first-day" >}})、[Mike Murphy：设置指南]({{< relref "/docs/claude-duet/sources/community/2026-11-25-claude-duet-setup-guide" >}})、[Kushal Banda：以测试收尾]({{< relref "/docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs" >}})、[No Code MBA：初次设置]({{< relref "/docs/claude-duet/sources/community/2026-11-11-nocode-mba-duet-review" >}})、[4Spot：Duet 评测]({{< relref "/docs/claude-duet/sources/community/2026-11-18-claude-duet-review-4spot" >}})、[AI超元域：实测复盘]({{< relref "/docs/claude-duet/sources/community/2026-10-29-claude-duet-workflow-review" >}})（继承上下文的实测）、[DEV：先开口的控制权]({{< relref "/docs/claude-duet/sources/community/2026-11-14-devto-claude-duet-control" >}})、[AgentConnect：路由与权限]({{< relref "/docs/industry/sources/community/2026-11-23-agentconnect-always-on-routing" >}})、[TechRounder：信息防火墙]({{< relref "/docs/claude-duet/sources/community/2026-10-22-claude-duet-information-firewall" >}})（记忆与撤销）、[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})、[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})（查看与修改）、[Aakash 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-31-aakash-claude-duet-review" >}})（上下文带来的优势、编造、频道指令）、[Claire Vo 评测]({{< relref "/docs/claude-duet/sources/community/2026-10-26-chatprd-claire-vo-duet-review" >}})（本地技能未继承）、[fig.blue]({{< relref "/docs/claude-duet/sources/community/2026-10-29-figblue-duet-is-the-future" >}})（频道管理）、[aiagentslibrary：Duet 与 Muse]({{< relref "/docs/industry/sources/community/2026-10-22-aiagentslibrary-duet-vs-muse" >}})（技能测试）、[ChatPRD：九项任务]({{< relref "/docs/industry/sources/community/2026-10-29-chatprd-four-agents-nine-tasks" >}})（权限差异）、[LaoZhang：入门成本对比]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}})、[Freistyle AI：小企业六款对比]({{< relref "/docs/industry/sources/community/2026-11-05-ai-agents-compared-small-business" >}})（训练条款）
