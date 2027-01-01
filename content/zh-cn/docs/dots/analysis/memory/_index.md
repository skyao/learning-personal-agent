---
title: "OpenAI Dots：记忆与上下文"
linkTitle: "记忆与上下文"
weight: 20
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  dot 的上下文分为当前任务、ChatGPT 记忆和 dot 自己的笔记三层，会主动从已连接应用形成记忆；11 月起可设自定义指令，可用 Health、Finances 插件的信息；用户仍不能逐条查看或删除 dot 的记忆，第三方横评普遍把这一点列为短板。12 月的 Plus 实测显示，新建的 dot 一开始就会用上 ChatGPT 历史；12-08 起发给 dot 邮箱的邮件也按对话处理，可能被记住。
---

## 概要

- 官方把 dot 的上下文分为三层：当前对话或任务、相关的 ChatGPT 记忆、dot 自己保存的笔记。笔记独立于 ChatGPT 记忆，也「不是你说过的所有内容的完整记录」（[文档：任务与记忆]({{< relref "/docs/dots/sources/official/2026-11-05-docs-tasks-and-memory" >}})）。
- 个人数据主要通过插件接入（邮件、日历、文件、Slack 等），插件权限与 ChatGPT、Work、Codex 共享。dot 默认会在后台查看已连接的信息并形成记忆，即使用户没有提问。12-02 官方举例时又加入了 Health、Finances 等 ChatGPT 插件的信息。
- 2026-11-09 那周起可以给 dot 设自定义指令，在对话中更新或在「自定义 → 行为」里编辑。这是用户能直接编辑的唯一一层。
- 用户目前不能查看、编辑或删除单条 dot 记忆；断开插件只停止新的访问，不删除已获得的信息；唯一的清除办法是删除或重置 dot。关闭 ChatGPT 记忆只停止新记忆在两者间共享，dot 仍会使用已知信息。11 月的第三方横评普遍把这一点列为 dots 相对 Muse、Claude Duet 的短板。12-02 OpenAI 向 The New Stack 确认仍没有删除单条记忆的机制，要求 dot「停止引用」某些信息不等于删除。12-08 版企业安全文档写明删除 dot 后 30 天内删除其上下文与研究笔记，但云端计算机快照、缓存的 Space 文件副本另有例外。
- 同一个 dot 跨设备、跨渠道共享记忆，但各渠道的可见对话分开；把私人信息带到团队频道需要所有者许可。委派出去的任务只拿到 dot 给它的上下文。
- 依托 ChatGPT 是 dots 的记忆优势：实测用户提到 dot 会翻出 ChatGPT 历史里的待办，记者实测中 dot 自己从旧邮件里发现会计没有确认报税；12 月 Plus 全面开放后的几篇实测里，新建的 dot 第一条消息就引用了 ChatGPT 历史（月度财务快照、前一天的订单读取测试）。但国内用户的上下文主要在微信，dots 接不到；也有实测者把会带入平时 ChatGPT 的信息列为缺点，因为工作和私人信息混在同一账号里。
- APPSO 的 Plus 多日实测显示，dot 能跨历史 Chat 与 Work 窗口读取对话原文，把几天里散落的语音对话捞回来整理后写进 Notion；对 Chat、Work、Codex 都只读，不能代发消息，也碰不到 Codex 对话。
- 12-08 起 dot 有自己的邮箱，官方写明与 dot 往来的邮件视同 ChatGPT 对话，取决于记忆设置，可能记住转发线程里关于其他人的信息；PCWorld 担心 dot 回邮件时会用到此前所有对话里的细节。
- 第三方评测中，PersonalAgentEval（MatrAIx，12-03）给 Dots 的「记忆维护」打 74.5 分，40 个智能体的平均为 53.7；一位日本作者让 dot 记住三条业务规矩，后续报价、台账中都遵守了。

## 三层上下文：任务、ChatGPT 记忆、dot 的笔记

官方文档给出的上下文来源是：当前对话或任务的上下文、相关的 ChatGPT 记忆，以及 dot 自己保存的笔记（偏好、决定、进行中的工作）；「这些笔记与 ChatGPT 保存的记忆是分开的」，更改 ChatGPT 的已保存记忆设置「不一定改变 dot 已经做好的笔记」。检索到的过往 ChatGPT 对话只是「这项工作的上下文」，不等同于持久记忆；语音通话使用挑选后的对话上下文，可能与后台任务获得的不同（[文档：任务与记忆]({{< relref "/docs/dots/sources/official/2026-11-05-docs-tasks-and-memory" >}})）。

帮助中心的说法侧重共享：dot 可以接收 ChatGPT 记忆和近期对话上下文，与 dot 的对话也可能为 ChatGPT 记忆提供内容；在 ChatGPT 中关闭「记忆」会停止这种共享，但不删除 dot 已接收的信息（[隐私常见问题]({{< relref "/docs/dots/sources/official/2026-11-05-help-dots-privacy-security-faqs" >}})）。12-13 版入门帮助页的说法是：dot 从 ChatGPT 接收记忆，「并可以创建自己的记忆，包括从已连接的应用中创建」（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})）。

2026-10-05 至 10-09 那一周的更新让 dot 可以搜索 ChatGPT 对话，并利用已有 Codex 会话线程和自动化中的上下文（[移动端创建 dot]({{< relref "/docs/dots/sources/official/2026-10-09-docs-whats-new-dots-mobile" >}})）。发布稿称 dot「会随着时间推移从反馈中学习」，「你们一起工作得越多，你的 dot 就越了解你的偏好」（[推出 dots]({{< relref "/docs/dots/sources/official/2026-09-29-introducing-dots" >}})）。

两处官方文档的侧重并不矛盾：dot 从 ChatGPT 记忆起步并可能回写，同时另有一套自己的笔记。但文档没有说明双向同步的规则，例如哪些内容会写回 ChatGPT 记忆。

## 主动从已连接应用形成记忆

帮助中心写明，已连接的应用让 dot 能访问任务所需的信息，dot「还可以主动查看该信息并从中形成记忆，即使你没有就该信息提出具体问题」（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})，12-13 版；11 月版的说法相同，写法略异）。这一机制叫主动研究：后台智能体读取被允许的已连接来源，为 dot 保存私人笔记，工具只读（[安全博客]({{< relref "/docs/dots/sources/official/2026-09-29-how-we-build-safety-into-dots" >}})，详见[持续执行]({{< relref "/docs/dots/analysis/continuous-execution" >}})）。

接入的数据以插件为主，官方举例有 Gmail、Google Drive、GitHub、Slack、日历；插件权限在 dots、ChatGPT、ChatGPT Work 和 Codex 之间共享，在 ChatGPT「插件」标签页管理（[隐私常见问题]({{< relref "/docs/dots/sources/official/2026-11-05-help-dots-privacy-security-faqs" >}})）。电脑、应用、消息渠道三类连接互相独立；访问摄像头、麦克风、屏幕要先连接电脑并在系统设置中授权；开通短信不会让 dot 或 OpenAI 读到用户的其他短信。连接机制见[连接器]({{< relref "/docs/dots/analysis/connectors" >}})。资料中没有相册、购物记录等数据的 dot 专属说明。

用户实测：一位国内用户授权 Google 系产品后，dot「自己读取了ChatGPT过往对话栏里的任务」，随后主动发来待办和邮箱优惠提醒；作者认为能拿到 ChatGPT 和 Codex 的交互资料是优势，但国内大部分上下文在微信里，难以接入（[靖轩：深度体验 11 天]({{< relref "/docs/industry/sources/community/2026-10-10-jingxuan-dots-11-days" >}})）。Slide Factory 的 dot 则误以为作者用 Gmail，实际是 Zoho 加 Apple Mail 和 Outlook，邮件任务没有完成（[Slide Factory 第一天]({{< relref "/docs/dots/sources/community/2026-10-03-slidefactory-dots-first-day" >}})）。

## 看不到、改不了，只能整体重置

| 操作 | 效果 | 资料 |
| --- | --- | --- |
| 查看、编辑、删除单条 dot 记忆 | 目前不支持，包括从插件进入上下文的细节 | [隐私常见问题]({{< relref "/docs/dots/sources/official/2026-11-05-help-dots-privacy-security-faqs" >}}) |
| 移动端 Customize > 记忆（Memory） | 显示 ChatGPT 记住的内容，使用共享的 ChatGPT 记忆设置；dot 自己保存的记忆是分开的，改这些设置不一定改变 dot 已保存的笔记 | [帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}}) |
| 断开插件 | 停止新的信息共享，已纳入上下文的信息保留 | [安全博客]({{< relref "/docs/dots/sources/official/2026-09-29-how-we-build-safety-into-dots" >}}) |
| 关闭 ChatGPT 记忆 | 停止 ChatGPT 与 dot 之间的共享，不删除 dot 已接收的信息 | [隐私常见问题]({{< relref "/docs/dots/sources/official/2026-11-05-help-dots-privacy-security-faqs" >}}) |
| 重置或删除 dot | 结束对该 dot 的访问，并开始删除它自己保存的记忆；主对话归档，不可撤销；单独的定时任务要自己查看并停止，它创建的 Work 或 Codex 聊天保留（12-13 版帮助页）；不删除 ChatGPT 记忆，也不删除 dot 创建的文件、Codex 会话线程和 ChatGPT 对话 | [帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})、[隐私常见问题]({{< relref "/docs/dots/sources/official/2026-11-05-help-dots-privacy-security-faqs" >}}) |
| 删除后的期限（工作区） | dot 的聊天、子智能体历史、计划任务、私人研究笔记、后台研究会话、云端计算机数据与 dot 拥有的备份在删除后 30 天内删除；Space 文件、已委派的 Work 与 Codex 会话、ChatGPT 记忆、本地与已连接应用中的副本不随 dot 删除 | [文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}}) |

官方还说明「你的 dot 的上下文不会保留凭证、图片或屏幕截图」（[隐私常见问题]({{< relref "/docs/dots/sources/official/2026-11-05-help-dots-privacy-security-faqs" >}})）；委派工作时，其他智能体被指示只保留任务所需的信息。Cyera 的评价是，断开应用后 dot 保留已学到的一切，只有完全重置才能清除（[Cyera]({{< relref "/docs/dots/sources/community/2026-10-14-cyera-dots-double-edged-sword" >}})）。

12-08 版面向企业的安全文档把保留与删除写得更细：成员在保留 dot 的同时，无法删除某条特定的 dot 记忆或源自来源的研究笔记；「单个 dot 记忆无法删除」，要删除全部上下文只能删除 dot；撤销来源权限只限制将来的访问，「这不能证明保留的上下文已被删除」。文档还列出两处删不干净的地方：云端计算机快照在设有数据驻留或 EKM 的工作区是短期的，在其他工作区「可能在 dot 存在期间一直保留」；dot 聊天里缓存的 Space 文件副本，删除 Space 文件不会触发删除，也没有确认的单独自助删除流程（[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})）。记忆用于训练的规则见[隐私]({{< relref "/docs/dots/analysis/privacy" >}})。

社区综述把这种设计与 Today 对照：Today 允许用户查看、编辑和删除记忆（[Datawhale 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})）。

The New Stack 2026-12-02 向 OpenAI 求证后的说法与帮助文档一致，并补了两点：关闭 ChatGPT Memory 后，dot 仍可使用已积累的上下文，并继续从后续对话和已授权的应用中学习；用户可以要求 dot 停止引用某些信息，但 OpenAI 称「这些信息可能仍保留在其记忆中」。OpenAI 没有删除单条 dot 记忆的机制，要清除只能删除 dot 本身，并分别管理相关的聊天记录、文件与 ChatGPT 记忆（[Enterprise 默认开启 dots]({{< relref "/docs/dots/sources/media/2026-12-02-the-new-stack-dots-plus-enterprise" >}})）。

推断：dot 会主动从应用中形成记忆，用户却不能逐条审查，这使得连接哪些应用成为唯一真正有效的控制点。官方入门文档允许创建时跳过插件、以后再加（[文档：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-docs-getting-started" >}})），Cyera 则明确建议少连应用、用完撤销。

12 月下旬的资料没有改变这一点。my2cents.ai 作者在 Plus 上能找到的唯一清除手段是删除 dot，删除对话框写「这将归档你与此 dot 的对话，并删除其记忆和计划任务。它创建的聊天将被保留。这无法撤销」（[英国 Plus 实测]({{< relref "/docs/dots/sources/community/2026-12-18-my2cents-hands-on" >}})）；Ai Klaar 12-31 核对的帮助页仍写用户无法查看、编辑或删除单个 dot 的记忆（[Ai Klaar dots 欧洲核查]({{< relref "/docs/dots/sources/community/2026-12-31-aiklaar-dots-europe" >}})）。Allen 引官方说明提醒，即使没有提问，dot 也会主动去看已连接的资料并自己记下来，其 dot 一开始就连着日常信箱（[Allen 三助理实测]({{< relref "/docs/industry/sources/community/2026-12-23-allen-duet-muse-dot" >}})）。

## 跨设备、跨渠道、跨任务

同一个 dot 在 ChatGPT 和 Slack 之间切换，不会新建 dot，也不会重置它保存的笔记；但各渠道的可见对话彼此独立，dot 能用某条信息不代表有权向另一批人披露，在团队频道中分享私密细节仍需许可（[文档：任务与记忆]({{< relref "/docs/dots/sources/official/2026-11-05-docs-tasks-and-memory" >}})）。渠道文档的说法相同：通过每种联系方式联系到的都是同一个 dot，「切换渠道不会重置它的记忆」，分享私人对话中的信息之前它会检查用户是否允许（[文档：给你的 dot 发消息]({{< relref "/docs/dots/sources/official/2026-11-05-docs-message-your-dot" >}})）。这两份文档 11-28 起删去了 Teams（资料页收录说明记载），此前的版本写的是 ChatGPT、Slack 和 Teams。短信中的 dot 与应用内的 dot「共享同样的记忆和插件」（[发布说明：给你的 dot 发短信]({{< relref "/docs/dots/sources/official/2026-10-28-relnotes-texting-your-dot" >}})）。

新任务只获得 dot 给它的指示和上下文，有自己的对话，「它不会自动收到你与 dot 的每一段对话」（[文档：任务与记忆]({{< relref "/docs/dots/sources/official/2026-11-05-docs-tasks-and-memory" >}})）；12-13 版帮助页补充，更正要直接在受影响的任务里给出（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})）。发布稿的说法更宽：dots「在每个渠道之间携带上下文」，「都掌握完整的上下文」（[推出 dots]({{< relref "/docs/dots/sources/official/2026-09-29-introducing-dots" >}})）；之后的文档说法更具体，以文档为准。

实测反馈不一。Reddit 用户在持续多天的文档审阅中发现「Dot 一直记得自己做到了哪里」，中途插问后能回到原任务（[Reddit：拿棍子戳 Dots]({{< relref "/docs/dots/sources/community/2026-10-01-reddit-poking-dots-with-sticks" >}})）；另有用户（经公众号文章转述 Reddit 帖子）称 10 月 19 日那个周末连续任务没接上，要重新唤起 dot 并解释前情（[十个海外案例]({{< relref "/docs/industry/sources/community/2026-11-10-shiyan-ten-overseas-cases" >}})）。国内用户指出 dot 只有一个持续对话、没有分栏，长上下文没有任务分区，不利于管理大项目（[靖轩：深度体验 11 天]({{< relref "/docs/industry/sources/community/2026-10-10-jingxuan-dots-11-days" >}})）。三条都是单个用户的报告。

12 月的实测多次提到只有一条对话带来的两面。業務システム.com 作者模拟中小企业的 Plus 实测（12-11 至 12-12）中，作者在手机上只说「刚才那份」，dot 就接上了电脑上进行中的报价，电脑上也显示同一串往来（[中小企业实测 dot]({{< relref "/docs/dots/sources/community/2026-12-12-dots-plus-small-business-test" >}})）。Vaul Labs 的作者则称一切都发生在一段长长的对话里，几件活同时在跑时，只能请 dot 替他记着，「然后祈祷它没被上下文淹死」（[四款并行两周体验]({{< relref "/docs/industry/sources/community/2026-12-10-vaullabs-fall-for-grokbot" >}})）。同一作者的 Muse 实测作为对照：Muse 可以按话题另开侧边聊天（Side chat），「在侧边聊天里交代的已定事项，回到主聊天后它仍然记得」（[Muse 九件事实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-muse-nine-errands" >}})）。另一位长期用户指出，由于 dots 使用持久的聊天界面，很难判断 dot 的某次主动行为是不是几个月前某条提示的结果（[Dot 自主发现编码新纪录]({{< relref "/docs/dots/sources/community/2026-12-04-dot-made-discovery-without-asking" >}})）。

## 自定义指令与更多插件数据

2026-11-09 那周的更新允许为 dot 设置自定义指令：可以让 dot 在对话中更新，也可以在「自定义 → 行为」中编辑（[What's new：自定义指令]({{< relref "/docs/dots/sources/official/2026-11-09-docs-whats-new-custom-instructions" >}})）。社区横评提到，用户可以在自定义指令里规定 dot 何时可以独自行动、何时要先确认（[四款横评：谁值得付费]({{< relref "/docs/industry/sources/community/2026-12-02-dots-muse-duet-grok-bot-compared" >}})）。

12-02 的官方稿列出的个人数据来源是 Google、Microsoft 或 iCloud 的邮件与日历、Google Drive，以及用户通过 Health、Finances 等 ChatGPT 插件分享的信息，举例是日程变化时建议跑步时间、标出悄悄涨价的订阅（[dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}})）。Health 在 11-19 扩展到 dots，dot 可以据此在会议冲突时调整锻炼时间，或按已连接的医疗记录提醒预防性护理（[发布说明：Health]({{< relref "/docs/dots/sources/official/2026-11-19-relnotes-health-android-desktop-dots-sites" >}})）。TechCrunch 写 dot 能用与 ChatGPT 和 Codex 之前对话的上下文记住偏好（[TC：Dots 登陆 Plus]({{< relref "/docs/dots/sources/media/2026-12-02-techcrunch-dots-plus" >}})）。

隐私中心的说法：dot 从对话和 ChatGPT 已知的信息中学习偏好，例如饮食限制；用户可以问它记得什么、告诉它变化、或让它不要使用某些信息；记忆保留到用户删除 dot 为止；关闭 ChatGPT 记忆会停止新记忆在 ChatGPT 与 dot 之间共享，但 dot 仍可使用已知信息，并从与它的对话中学习（[dots 隐私中心]({{< relref "/docs/dots/sources/official/2026-12-02-dots-privacy-center" >}})）。

实测中的记忆表现：Business Insider 记者让三款智能体整理邮件，Dot 自己注意到上月与报税会计的往来（已申请延期、10 月到期），发现会计从未确认已报税，记者称这是「需要很多上下文」的有用之事（[BI 三智能体实测]({{< relref "/docs/industry/sources/media/2026-10-22-muse-dot-instinct-test-business-insider" >}})）。一位印度记者称 dot 跟进了她约三个月前写过的公司的条款更新，而她从未把作者页指给它（[Dots 与 Tasks 实测]({{< relref "/docs/industry/sources/community/2026-11-24-dots-vs-gemini-tasks-real-world-test" >}})）。

## 新建的 dot 一开始就用上 ChatGPT 历史

12-02 Plus 全面开放后，几篇 Plus 用户的实测都记录了同一现象：dot 刚建好、还没交代任何工作，就引用了 ChatGPT 里已有的信息。

| 资料 | 观察 |
| --- | --- |
| [Plus 实测：设置与用量上限]({{< relref "/docs/dots/sources/community/2026-12-03-dots-plus-setup-first-jobs-limits" >}}) | 在提出任何要求之前，第一条消息就提出用 ChatGPT 历史记录里已有的数字做月度财务快照；作者提醒「你的 dot 会读取你现有的 ChatGPT 上下文」 |
| [中小企业实测 dot]({{< relref "/docs/dots/sources/community/2026-12-12-dots-plus-small-business-test" >}}) | 新建的 dot 第一次问候就用真名称呼作者，并提议接着做前一天在普通 ChatGPT 里做的订单读取测试；作者只自称社长，dot 也用实名称呼 |
| [Dots 新手实测与通知]({{< relref "/docs/dots/sources/community/2026-12-08-dots-plus-first-use-notifications" >}}) | 还在给 dot 起名时，dot 就提出帮忙准备当晚要发布文章的社交媒体告知；dot 自述依据过去的 ChatGPT 对话与记忆和公开的 note 个人页，作者注明「这只是 dot 自己的说明」 |
| [三产品技术比较]({{< relref "/docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison" >}}) | 问 dot「你对我是如何了解的」，它以此前 ChatGPT 中的讨论为依据作答，但「回答说对最近的日程并不了解」；作者无法判断是共享范围所限，还是 ChatGPT 一侧也没有 |
| [四款并行两周体验]({{< relref "/docs/industry/sources/community/2026-12-10-vaullabs-fall-for-grokbot" >}}) | 「它已经知道我的 ChatGPT 历史和连接的应用，所以一开始就有用」 |

这与官方说法一致：dot 从 ChatGPT 记忆起步，可以搜索过去的对话（[文档：任务与记忆]({{< relref "/docs/dots/sources/official/2026-11-05-docs-tasks-and-memory" >}})）。同一现象也有人列为缺点：日本中小企业场景的四款同题实测把「会带进平时 ChatGPT 的信息」列在 Dots 的顾虑里（[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})）；上面那位作者建议，不想把工作和私人信息混在同一账号里的，要先决定怎么分开使用（[中小企业实测 dot]({{< relref "/docs/dots/sources/community/2026-12-12-dots-plus-small-business-test" >}})）。

推断：对已经长期使用 ChatGPT 的用户，dot 不需要冷启动；代价是用户难以预先知道 dot 会带入哪些旧信息，而 ChatGPT 记忆可以查看、dot 自己的笔记不能，两边的可控程度不对称。

## 记住规矩：实测与评测

業務システム.com 作者的实测先让 dot 记住三条业务规矩（某客户最优先、报价答复须社长确认后再发、向某外协厂商每月 25 日付款），之后的报价、年末年初安排中 dot 不用提醒也照做，例如报价回复停在草稿等社长确认、年末安排把该客户放在最优先；验证最后与第二天（12-12）两次让它复述，三条都一字不差。作者同时说明，对话只有一条，之前的回答还留在同一画面上，「仅凭笔记能记住多少，本次验证没能确认」（[中小企业实测 dot]({{< relref "/docs/dots/sources/community/2026-12-12-dots-plus-small-business-test" >}})）。同一作者的四款同题实测中，Dots、Muse、Gemini 的规矩复述都记为通过，Duet 未测（[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})）。

PersonalAgentEval（MatrAIx，排行榜 12-03 更新）的分项中，Dots 的「记忆维护」为 74.5 分，40 个智能体的平均为 53.7 分（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）。这是第三方基准，方法见资料页。

## dot 邮箱里的邮件按对话处理

12-08 推出的 dot 自有邮箱带来一个新的记忆入口。官方帮助页写明，与 dot 往来的邮件「视同你在 ChatGPT 中与它的对话」，dot 可以用你分享的消息和附件，取决于记忆设置可能为将来记住细节，「这可能包括你转发的线程中关于其他人的信息」；删除邮件只删 dot 邮箱里的那份，已分享到聊天或任务里的内容仍留在那里（[dot 邮箱设置指南]({{< relref "/docs/dots/sources/official/2026-12-08-help-dot-email" >}})）。PCWorld 12-11 指出，dot 回复邮件时「它不只看线程本身，还会看你之前的所有对话」，作者担心它在邮件往来中说出不该说的细节（[PCWorld：Dotmail 五个坑]({{< relref "/docs/dots/sources/media/2026-12-11-pcworld-dotmail-gotchas" >}})）。邮箱的权限与渠道细节见[交互渠道]({{< relref "/docs/dots/analysis/channels" >}})。

## 上下文能给多少：连接的难易影响记忆

XDA 作者用 dots 的时间比 Duet 长，ChatGPT 也是其首选工具，但一个多月后认为自己给 Duet 的生活图景更完整，原因在接入：第二个 Asana 账号在 ChatGPT 里始终没接成，大学的 Outlook 邮箱在 ChatGPT 一侧显示需要管理员批准；Duet 接第二个 Asana 账号只花了几秒。文中也举了 dot 记得旧事的例子：查不到某篇文章的切入角度后，隔了几条无关消息，dot 又主动提出去翻最初讨论它的 Slack 讨论串（[XDA 一个月对比长测]({{< relref "/docs/industry/sources/media/2026-12-30-xda-duet-dots-month" >}})）。

软银工程师把 dots、Muse、Pickle 放在同一个 Slack 工作区，用频道里的对话充当三者共享的上下文，同时说明这不是同步内部记忆，也不共享邮件、日历的访问权；文中提醒三者说法一致不等于正确，因为它们可能引用同一份过时的日程（[三智能体 Slack 一个月]({{< relref "/docs/industry/sources/community/2026-12-23-softbank-three-agents-slack" >}})）。

推断：这两篇说明 dots 依托 ChatGPT 历史的起步优势不是决定性的；能否接上用户的第二个账号和单位邮箱，对上下文完整程度的影响可能更大。

## 第三方对照：记忆看不见是 dots 的短板

11 月以来的横评几乎都把记忆的可见性单列一项，dots 在这一项上排在后面：

| 资料 | 对 dots 的描述 | 对照 |
| --- | --- | --- |
| [最佳个人智能体对照]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}}) | 厂商笔记加账号上下文，可以要求忘记，但无法直接打开存储 | Hermes、OpenClaw 是用户自有的文件 |
| [九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}}) | 记忆存在 OpenAI 一侧，清除记忆意味着删除这个 dot | Hermes、OpenClaw、Muse 是可编辑的文本文件；Duet 可在设置中查看修改；Grok Bot 没有记忆界面 |
| [同题三智能体实测]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}}) | 无法逐条查看或修正，唯一彻底重置的办法是删除 dot | Locul 的记忆是可编辑的笔记 |
| [八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}}) | 引 OpenAI 帮助页：目前无法查看、删除或直接修改单个 dot 记忆；作者称「你看不到它记得什么」 | Muse「大厂中最好的记忆控制」 |
| [三产品技术比较]({{< relref "/docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison" >}})（12-03） | dot 拥有的上下文（对话、从插件获得的信息、自己的笔记）「无法逐条查看、修改或删除」；关闭记忆后已接收的仍保留 | Duet 继承 claude.ai 记忆，会回答记住的内容并应要求删除；作者称「删除的粒度 dot 更粗」 |
| [个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})（12-10） | 转述早期用户反馈：「個別記憶也無法查看或修改，想重設只能整個 Dot 刪掉」 | 未就记忆单独对照 |

micro1 的基准观察到的问题不限于 dots：撤回偏好不等于删除记忆，重置后早期上下文有时重新出现；dots 在需要隐式个人上下文来选择的题目上表现不稳定（[六智能体基准实测]({{< relref "/docs/industry/sources/community/2026-10-28-personal-agent-bench-micro1" >}})）。

## 跨窗口读取对话原文：只读

APPSO 在 Plus 开放后连续实测数日，最看重的一点是 dot 能跨进过往的 Chat 和 Work 窗口，把对话「原文」提取出来作为素材（[APPSO：Dot 跨窗口实测]({{< relref "/docs/dots/sources/media/2026-12-13-appso-dot-cross-window-test" >}})）。

- **短链路。** 作者在一次见面后用手机语音在 Chat 里复盘，此后几天又陆续追加碎片对话；让 dot 整理时，它跨过几天的日期，收集了不同时间点围绕同一主题的语音对话原文，梳理后经 MCP 写进 Notion，「我完全不需要在中间做任何转交动作」。
- **长链路。** 作者想让 dot 把 Chat 里生成的学习计划直接发进对应的 Codex 对话，结果是：「无论是面对 Chat、Work 还是 Codex，Dot 目前拥有的都是「只读权限」」，不能代替用户在这些窗口里发送消息，Codex 对话「目前更是无法直接触达」。dot 改为把两周里相关的对话连同学习计划原文提取成一份 Markdown，由作者手动交给 Codex 对话。作者认为不让智能体往进行中的对话里插话是合理的，否则容易把原有上下文搞乱。

作者把「提取原文」与「摘要总结」分开：总结是一次二次生成，会抹掉措辞和推导过程，还可能添进原文没有的东西；提取直接用 Chat 里留下的文本。作者据此认为 dot 走的路线与小豆、Muse 不同：后两者从行为数据里提炼「偏好标签」，dot 面向把 Chat 当草稿本的知识工作者。

这与官方「你的 dot 可以搜索你过去的 ChatGPT 对话以获取相关上下文」的说法一致（[文档：任务与记忆]({{< relref "/docs/dots/sources/official/2026-11-05-docs-tasks-and-memory" >}})），实测补上了边界：能读、能跨天检索，不能写回其他窗口。这是单人数日的体验，资料中没有其他实测核对 Codex 对话是否一律读不到。

## 资料缺口

- dot 读取 Chat、Work、Codex 历史的范围：Codex 对话读不到是普遍限制还是个例，以后是否开放写入其他窗口。
- 笔记的存放位置、容量、保留期限，以及如何整合、压缩和遗忘。
- 是否会提供查看和编辑单条记忆的功能（截至 2026-12-13 的资料仍没有；12-02 OpenAI 向 The New Stack 确认没有删除单条记忆的机制，12-08 版安全文档仍写「单个 dot 记忆无法删除」）。
- 「停止引用」的指示如何生效、是否长期有效，被要求不再引用的信息何时真正清除。
- dot 笔记与 ChatGPT 记忆双向同步的具体规则。
- 个人账号删除 dot 后笔记多久真正清除（工作区安全文档写 30 天内，个人账号的帮助页只写「开始删除」）。
- 邮件经 dot 邮箱进入记忆的规则：转发线程中他人的信息是否另有限制，删除邮件后已形成的记忆如何处理。
- 新建 dot 从 ChatGPT 历史中带入哪些信息、用户能否在创建前限定范围。
- 将来有多个 dot 时记忆如何共享。
- Health、Finances 等敏感插件的数据如何进入 dot 的笔记，是否另有保留规则。

## 主要资料

- 官方：[文档：任务与记忆]({{< relref "/docs/dots/sources/official/2026-11-05-docs-tasks-and-memory" >}})（三层上下文、跨渠道规则）；[隐私常见问题]({{< relref "/docs/dots/sources/official/2026-11-05-help-dots-privacy-security-faqs" >}})（与 ChatGPT 记忆的关系、不能逐条删除）；[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})（主动形成记忆、重置）；[安全博客]({{< relref "/docs/dots/sources/official/2026-09-29-how-we-build-safety-into-dots" >}})（主动研究笔记、断开后的残留）。
- 社区：[靖轩：深度体验 11 天]({{< relref "/docs/industry/sources/community/2026-10-10-jingxuan-dots-11-days" >}})（读取 ChatGPT 历史、国内上下文）；[Reddit：拿棍子戳 Dots]({{< relref "/docs/dots/sources/community/2026-10-01-reddit-poking-dots-with-sticks" >}})（长任务记忆）；[Cyera]({{< relref "/docs/dots/sources/community/2026-10-14-cyera-dots-double-edged-sword" >}})（只能重置清除）。
- 2026-12 补充：[What's new：自定义指令]({{< relref "/docs/dots/sources/official/2026-11-09-docs-whats-new-custom-instructions" >}})（自定义指令）；[dots 隐私中心]({{< relref "/docs/dots/sources/official/2026-12-02-dots-privacy-center" >}})（隐私中心对记忆的说明）；[发布说明：Health]({{< relref "/docs/dots/sources/official/2026-11-19-relnotes-health-android-desktop-dots-sites" >}})（Health 进入 dots）；[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})、[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})（记忆可见性对照）。
- 2026-12-05 补充：[Enterprise 默认开启 dots]({{< relref "/docs/dots/sources/media/2026-12-02-the-new-stack-dots-plus-enterprise" >}})（关闭记忆后的行为、「停止引用」不等于删除）。
- 2026-12-13 补充：[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})（12-08 版保留与删除表）；[文档：给你的 dot 发消息]({{< relref "/docs/dots/sources/official/2026-11-05-docs-message-your-dot" >}})（切换渠道不重置记忆）；[dot 邮箱设置指南]({{< relref "/docs/dots/sources/official/2026-12-08-help-dot-email" >}})、[PCWorld：Dotmail 五个坑]({{< relref "/docs/dots/sources/media/2026-12-11-pcworld-dotmail-gotchas" >}})（邮件按对话处理）；[Plus 实测：设置与用量上限]({{< relref "/docs/dots/sources/community/2026-12-03-dots-plus-setup-first-jobs-limits" >}})、[中小企业实测 dot]({{< relref "/docs/dots/sources/community/2026-12-12-dots-plus-small-business-test" >}})、[Dots 新手实测与通知]({{< relref "/docs/dots/sources/community/2026-12-08-dots-plus-first-use-notifications" >}})、[三产品技术比较]({{< relref "/docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison" >}})、[四款并行两周体验]({{< relref "/docs/industry/sources/community/2026-12-10-vaullabs-fall-for-grokbot" >}})（新建 dot 带入 ChatGPT 历史）；[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})、[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})（记忆评测与规矩实测）；[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})（记忆可见性对照）；[Muse 九件事实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-muse-nine-errands" >}})、[Dot 自主发现编码新纪录]({{< relref "/docs/dots/sources/community/2026-12-04-dot-made-discovery-without-asking" >}})（单条对话的两面）。
- 2026-12-14 补充：[APPSO：Dot 跨窗口实测]({{< relref "/docs/dots/sources/media/2026-12-13-appso-dot-cross-window-test" >}})（跨 Chat、Work 窗口只读提取原文）。
- 2027-01-01 补充：[英国 Plus 实测]({{< relref "/docs/dots/sources/community/2026-12-18-my2cents-hands-on" >}})、[Ai Klaar dots 欧洲核查]({{< relref "/docs/dots/sources/community/2026-12-31-aiklaar-dots-europe" >}})（只能删除整个 dot）；[XDA 一个月对比长测]({{< relref "/docs/industry/sources/media/2026-12-30-xda-duet-dots-month" >}})（接入差异与上下文）；[Allen 三助理实测]({{< relref "/docs/industry/sources/community/2026-12-23-allen-duet-muse-dot" >}})（默认带入已连接信箱）；[三智能体 Slack 一个月]({{< relref "/docs/industry/sources/community/2026-12-23-softbank-three-agents-slack" >}})（以 Slack 共享上下文）。
