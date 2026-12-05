---
title: "OpenAI Dots：记忆与上下文"
linkTitle: "记忆与上下文"
weight: 20
analyzedAt: 2026-12-05
sourcesUntil: 2026-12-04
description: >
  dot 的上下文分为当前任务、ChatGPT 记忆和 dot 自己的笔记三层，会主动从已连接应用形成记忆；11 月起可设自定义指令，可用 Health、Finances 插件的信息；用户仍不能逐条查看或删除 dot 的记忆，第三方横评普遍把这一点列为短板。
---

## 概要

- 官方把 dot 的上下文分为三层：当前对话或任务、相关的 ChatGPT 记忆、dot 自己保存的笔记。笔记独立于 ChatGPT 记忆，「不是你所说的一切的完整记录」。
- 个人数据主要通过插件接入（邮件、日历、文件、Slack 等），插件权限与 ChatGPT、Work、Codex 共享。dot 默认会在后台查看已连接的信息并形成记忆，即使用户没有提问。12-02 官方举例时又加入了 Health、Finances 等 ChatGPT 插件的信息。
- 2026-11-09 那周起可以给 dot 设自定义指令，在对话中更新或在「自定义 → 行为」里编辑。这是用户能直接编辑的唯一一层。
- 用户目前不能查看、编辑或删除单条 dot 记忆；断开插件只停止新的访问，不删除已获得的信息；唯一的清除办法是删除或重置 dot。关闭 ChatGPT 记忆只停止新记忆在两者间共享，dot 仍会使用已知信息。11 月的第三方横评普遍把这一点列为 dots 相对 Muse、Claude Duet 的短板。12-02 OpenAI 向 The New Stack 确认仍没有删除单条记忆的机制，要求 dot「停止引用」某些信息不等于删除。
- 同一个 dot 跨设备、跨渠道共享记忆，但各渠道的可见对话分开；把私人信息带到团队频道需要所有者许可。委派出去的任务只拿到 dot 给它的上下文。
- 依托 ChatGPT 是 dots 的记忆优势：实测用户提到 dot 会翻出 ChatGPT 历史里的待办，记者实测中 dot 自己从旧邮件里发现会计没有确认报税；但国内用户的上下文主要在微信，dots 接不到。

## 三层上下文：任务、ChatGPT 记忆、dot 的笔记

官方文档给出的上下文来源是：当前对话或任务的上下文、相关的 ChatGPT 记忆，以及 dot 自己保存的笔记（偏好、决定、进行中的工作）；这些笔记「独立于 ChatGPT 保存的记忆」，改变 ChatGPT 记忆设置「并不一定会改变你的 dot 已经做的笔记」。检索到的过往 ChatGPT 对话只是「这项工作的上下文」，不等同于持久记忆；语音通话使用挑选后的对话上下文，可能与后台任务获得的不同（[文档：任务与记忆]({{< relref "/docs/dots/sources/official/2026-11-05-docs-tasks-and-memory" >}})）。

帮助中心的说法侧重共享：dot 可以接收 ChatGPT 记忆和近期对话上下文，与 dot 的对话也可能为 ChatGPT 记忆提供内容；在 ChatGPT 中关闭「记忆」会停止这种共享，但不删除 dot 已接收的信息（[隐私常见问题]({{< relref "/docs/dots/sources/official/2026-11-05-help-dots-privacy-security-faqs" >}})）。dot 也「可以创建它自己的记忆，包括来自已连接应用的记忆」（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})）。

2026-10-05 至 10-09 那一周的更新让 dot 可以搜索 ChatGPT 对话，并利用已有 Codex 会话线程和自动化中的上下文（[移动端创建 dot]({{< relref "/docs/dots/sources/official/2026-10-09-docs-whats-new-dots-mobile" >}})）。发布稿称 dot「会随着时间推移从反馈中学习」，「一起工作得越多，就越了解你的偏好」（[推出 dots]({{< relref "/docs/dots/sources/official/2026-09-29-introducing-dots" >}})）。

两处官方文档的侧重并不矛盾：dot 从 ChatGPT 记忆起步并可能回写，同时另有一套自己的笔记。但文档没有说明双向同步的规则，例如哪些内容会写回 ChatGPT 记忆。

## 主动从已连接应用形成记忆

帮助中心写明，dot 默认会「在后台主动查看已连接信息，并从中形成记忆，即使你并没有就此提出具体问题」（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})）。这一机制叫主动研究：后台智能体读取被允许的已连接来源，为 dot 保存私人笔记，工具只读（[安全博客]({{< relref "/docs/dots/sources/official/2026-09-29-how-we-build-safety-into-dots" >}})，详见[持续执行]({{< relref "/docs/dots/analysis/continuous-execution" >}})）。

接入的数据以插件为主，官方举例有 Gmail、Google Drive、GitHub、Slack、日历；插件权限在 dots、ChatGPT、ChatGPT Work 和 Codex 之间共享，在 ChatGPT「插件」标签页管理（[隐私常见问题]({{< relref "/docs/dots/sources/official/2026-11-05-help-dots-privacy-security-faqs" >}})）。电脑、应用、消息渠道三类连接互相独立；访问摄像头、麦克风、屏幕要先连接电脑并在系统设置中授权；开通短信不会让 dot 或 OpenAI 读到用户的其他短信。连接机制见[连接器]({{< relref "/docs/dots/analysis/connectors" >}})。资料中没有相册、购物记录等数据的 dot 专属说明。

用户实测：一位国内用户授权 Google 系产品后，dot「自己读取了 ChatGPT 过往对话栏里的任务」，随后主动发来待办和邮箱优惠提醒；作者认为能拿到 ChatGPT 和 Codex 的交互资料是优势，但国内大部分上下文在微信里，难以接入（[靖轩：深度体验 11 天]({{< relref "/docs/industry/sources/community/2026-10-10-jingxuan-dots-11-days" >}})）。Slide Factory 的 dot 则误以为作者用 Gmail，实际是 Zoho 加 Apple Mail 和 Outlook，邮件任务没有完成（[Slide Factory 第一天]({{< relref "/docs/dots/sources/community/2026-10-03-slidefactory-dots-first-day" >}})）。

## 看不到、改不了，只能整体重置

| 操作 | 效果 | 资料 |
| --- | --- | --- |
| 查看、编辑、删除单条 dot 记忆 | 目前不支持，包括从插件进入上下文的细节 | [隐私常见问题]({{< relref "/docs/dots/sources/official/2026-11-05-help-dots-privacy-security-faqs" >}}) |
| 移动端「自定义 > 记忆」 | 显示的是 ChatGPT 记住的内容，不是 dot 的笔记 | [帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}}) |
| 断开插件 | 停止新的信息共享，已纳入上下文的信息保留 | [安全博客]({{< relref "/docs/dots/sources/official/2026-09-29-how-we-build-safety-into-dots" >}}) |
| 关闭 ChatGPT 记忆 | 停止 ChatGPT 与 dot 之间的共享，不删除 dot 已接收的信息 | [隐私常见问题]({{< relref "/docs/dots/sources/official/2026-11-05-help-dots-privacy-security-faqs" >}}) |
| 重置或删除 dot | 删除 dot 的对话、已保存的记忆和计划任务，不可撤销；不删除 ChatGPT 记忆，也不删除 dot 创建的文件、Codex 会话线程和 ChatGPT 对话 | [帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})、[隐私常见问题]({{< relref "/docs/dots/sources/official/2026-11-05-help-dots-privacy-security-faqs" >}}) |

官方还说明 dot 的上下文不保留凭证、图片或屏幕截图；委派工作时，其他智能体被指示只保留任务所需的信息。Cyera 的评价是，断开应用后 dot 保留已学到的一切，「只有完全重置才能清除」（[Cyera]({{< relref "/docs/dots/sources/community/2026-10-14-cyera-dots-double-edged-sword" >}})）。记忆用于训练的规则见[隐私]({{< relref "/docs/dots/analysis/privacy" >}})。

社区综述把这种设计与 Today 对照：Today 允许用户查看、编辑和删除记忆（[Datawhale 综述]({{< relref "/docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview" >}})）。

The New Stack 2026-12-02 向 OpenAI 求证后的说法与帮助文档一致，并补了两点：关闭 ChatGPT Memory 后，dot 仍可使用已积累的上下文，并继续从后续对话和已授权的应用中学习；用户可以要求 dot 停止引用某些信息，但 OpenAI 称「这些信息可能仍保留在其记忆中」。OpenAI 没有删除单条 dot 记忆的机制，要清除只能删除 dot 本身，并分别管理相关的聊天记录、文件与 ChatGPT 记忆（[Enterprise 默认开启 dots]({{< relref "/docs/dots/sources/media/2026-12-02-the-new-stack-dots-plus-enterprise" >}})）。

推断：dot 会主动从应用中形成记忆，用户却不能逐条审查，这使得「连接哪些应用」成为唯一真正有效的控制点。官方入门文档允许创建时跳过插件、以后再加（[文档：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-docs-getting-started" >}})），Cyera 则明确建议少连应用、用完撤销。

## 跨设备、跨渠道、跨任务

同一个 dot 在 ChatGPT 各端、Slack、Teams、通话、短信之间切换，不会新建 dot，也不重置笔记；但各渠道的可见对话彼此独立，dot 能用某条信息不代表有权向另一批人披露，把私人对话中的信息分享到团队频道需要许可（[文档：任务与记忆]({{< relref "/docs/dots/sources/official/2026-11-05-docs-tasks-and-memory" >}})）。短信中的 dot 与应用内的 dot「共享同样的记忆和插件」（[发布说明：给你的 dot 发短信]({{< relref "/docs/dots/sources/official/2026-10-28-relnotes-texting-your-dot" >}})）。

新任务只获得 dot 给它的指示和上下文，有自己的对话，「不会自动获得你与你的 dot 之间的每一段对话」。发布稿的说法更宽：dots「在每个渠道之间携带上下文」，「都掌握完整的上下文」（[推出 dots]({{< relref "/docs/dots/sources/official/2026-09-29-introducing-dots" >}})）；之后的文档说法更具体，以文档为准。

实测反馈不一。Reddit 用户在持续多天的文档审阅中发现「Dot 一直记得自己做到了哪里」，中途插问后能回到原任务（[Reddit：拿棍子戳 Dots]({{< relref "/docs/dots/sources/community/2026-10-01-reddit-poking-dots-with-sticks" >}})）；另有用户（经公众号文章转述 Reddit 帖子）称 10 月 19 日那个周末连续任务没接上，要重新唤起 dot 并解释前情（[十个海外案例]({{< relref "/docs/industry/sources/community/2026-11-10-shiyan-ten-overseas-cases" >}})）。国内用户指出 dot 只有一个持续对话、没有分栏，长上下文没有任务分区，不利于管理大项目（[靖轩：深度体验 11 天]({{< relref "/docs/industry/sources/community/2026-10-10-jingxuan-dots-11-days" >}})）。三条都是单个用户的报告。

## 自定义指令与更多插件数据

2026-11-09 那周的更新允许为 dot 设置自定义指令：可以让 dot 在对话中更新，也可以在「自定义 → 行为」中编辑（[What's new：自定义指令]({{< relref "/docs/dots/sources/official/2026-11-09-docs-whats-new-custom-instructions" >}})）。社区横评提到，用户可以在自定义指令里规定 dot 何时可以独自行动、何时要先确认（[四款横评：谁值得付费]({{< relref "/docs/industry/sources/community/2026-12-02-dots-muse-duet-grok-bot-compared" >}})）。

12-02 的官方稿列出的个人数据来源是 Google、Microsoft 或 iCloud 的邮件与日历、Google Drive，以及用户通过 Health、Finances 等 ChatGPT 插件分享的信息，举例是日程变化时建议跑步时间、标出悄悄涨价的订阅（[dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}})）。Health 在 11-19 扩展到 dots，dot 可以据此在会议冲突时调整锻炼时间，或按已连接的医疗记录提醒预防性护理（[发布说明：Health]({{< relref "/docs/dots/sources/official/2026-11-19-relnotes-health-android-desktop-dots-sites" >}})）。TechCrunch 写 dot 能用与 ChatGPT 和 Codex 之前对话的上下文记住偏好（[TC：Dots 登陆 Plus]({{< relref "/docs/dots/sources/media/2026-12-02-techcrunch-dots-plus" >}})）。

隐私中心的说法：dot 从对话和 ChatGPT 已知的信息中学习偏好，例如饮食限制；用户可以问它记得什么、告诉它变化、或让它不要使用某些信息；记忆保留到用户删除 dot 为止；关闭 ChatGPT 记忆会停止新记忆在 ChatGPT 与 dot 之间共享，但 dot 仍可使用已知信息，并从与它的对话中学习（[dots 隐私中心]({{< relref "/docs/dots/sources/official/2026-12-02-dots-privacy-center" >}})）。

实测中的记忆表现：Business Insider 记者让三款智能体整理邮件，Dot 自己注意到上月与报税会计的往来（已申请延期、10 月到期），发现会计从未确认已报税，记者称这是「需要很多上下文」的有用之事（[BI 三智能体实测]({{< relref "/docs/industry/sources/media/2026-10-22-muse-dot-instinct-test-business-insider" >}})）。一位印度记者称 dot 跟进了她约三个月前写过的公司的条款更新，而她从未把作者页指给它（[Dots 与 Tasks 实测]({{< relref "/docs/industry/sources/community/2026-11-24-dots-vs-gemini-tasks-real-world-test" >}})）。

## 第三方对照：记忆看不见是 dots 的短板

11 月的横评几乎都把记忆的可见性单列一项，dots 在这一项上排在后面：

| 资料 | 对 dots 的描述 | 对照 |
| --- | --- | --- |
| [最佳个人智能体对照]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}}) | 厂商笔记加账号上下文，可以要求忘记，但无法直接打开存储 | Hermes、OpenClaw 是用户自有的文件 |
| [九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}}) | 记忆存在 OpenAI 一侧，清除记忆意味着删除这个 dot | Hermes、OpenClaw、Muse 是可编辑的文本文件；Duet 可在设置中查看修改；Grok Bot 没有记忆界面 |
| [同题三智能体实测]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}}) | 无法逐条查看或修正，唯一彻底重置的办法是删除 dot | Locul 的记忆是可编辑的笔记 |
| [八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}}) | 引 OpenAI 帮助页：目前无法查看、删除或直接修改单个 dot 记忆；作者称「你看不到它记得什么」 | Muse「大厂中最好的记忆控制」 |

micro1 的基准观察到的问题不限于 dots：撤回偏好不等于删除记忆，重置后早期上下文有时重新出现；dots 在需要隐式个人上下文来选择的题目上表现不稳定（[六智能体基准实测]({{< relref "/docs/industry/sources/community/2026-10-28-personal-agent-bench-micro1" >}})）。

## 资料缺口

- 笔记的存放位置、容量、保留期限，以及如何整合、压缩和遗忘。
- 是否会提供查看和编辑单条记忆的功能（截至 2026-12-03 的资料仍没有；12-02 OpenAI 向 The New Stack 确认没有删除单条记忆的机制）。
- 「停止引用」的指示如何生效、是否长期有效，被要求不再引用的信息何时真正清除。
- dot 笔记与 ChatGPT 记忆双向同步的具体规则。
- 删除 dot 后笔记多久真正清除。
- 将来有多个 dot 时记忆如何共享。
- Health、Finances 等敏感插件的数据如何进入 dot 的笔记，是否另有保留规则。

## 主要资料

- 官方：[文档：任务与记忆]({{< relref "/docs/dots/sources/official/2026-11-05-docs-tasks-and-memory" >}})（三层上下文、跨渠道规则）；[隐私常见问题]({{< relref "/docs/dots/sources/official/2026-11-05-help-dots-privacy-security-faqs" >}})（与 ChatGPT 记忆的关系、不能逐条删除）；[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})（主动形成记忆、重置）；[安全博客]({{< relref "/docs/dots/sources/official/2026-09-29-how-we-build-safety-into-dots" >}})（主动研究笔记、断开后的残留）。
- 社区：[靖轩：深度体验 11 天]({{< relref "/docs/industry/sources/community/2026-10-10-jingxuan-dots-11-days" >}})（读取 ChatGPT 历史、国内上下文）；[Reddit：拿棍子戳 Dots]({{< relref "/docs/dots/sources/community/2026-10-01-reddit-poking-dots-with-sticks" >}})（长任务记忆）；[Cyera]({{< relref "/docs/dots/sources/community/2026-10-14-cyera-dots-double-edged-sword" >}})（只能重置清除）。
- 2026-12 补充：[What's new：自定义指令]({{< relref "/docs/dots/sources/official/2026-11-09-docs-whats-new-custom-instructions" >}})（自定义指令）；[dots 隐私中心]({{< relref "/docs/dots/sources/official/2026-12-02-dots-privacy-center" >}})（隐私中心对记忆的说明）；[发布说明：Health]({{< relref "/docs/dots/sources/official/2026-11-19-relnotes-health-android-desktop-dots-sites" >}})（Health 进入 dots）；[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})、[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})（记忆可见性对照）。
- 2026-12-05 补充：[Enterprise 默认开启 dots]({{< relref "/docs/dots/sources/media/2026-12-02-the-new-stack-dots-plus-enterprise" >}})（关闭记忆后的行为、「停止引用」不等于删除）。
