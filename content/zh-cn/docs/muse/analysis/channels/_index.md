---
title: "Meta Muse：交互渠道"
linkTitle: "交互渠道"
weight: 50
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  所有入口都通向同一个「主对话」，用户和 Muse 说话的方式模仿给人发消息。入口从发布时的 App、网页、WhatsApp 三个，到 11 月底扩展到 Mac、Chrome 扩展、实时语音与化身、自有邮箱、商家电话和 Instagram 私信，12 月又进入 CarPlay、Messenger、Facebook 和 Windows，并能经 Muse Network 与别人的 Muse 直接对话。Muse 对外沟通有两种身份：用自己的邮箱和电话时是智能体，代发短信、WhatsApp、Messenger 时是用户本人。后一种怎么向对方披露 AI 身份，是本主题最大的问题。
---

## 概要

- **一个智能体，多个入口。** 发布时（2026-09-08）的入口是 Muse App、muse.ai 网页和 WhatsApp，三处共用同一个主对话。到 11 月底，又陆续加上 Mac 应用、Chrome 扩展、实时语音与化身、Muse Mail，以及仅限美国付费用户的商家电话。11-24 起，美、加、墨、日、新五国还可以在 Instagram 私信里使用 Muse。设计上的参照是「给另一个人发消息」。12-07 起 iPhone 上的 Muse 可以在 CarPlay 里语音对话，12-09 起进入 Messenger 和 Facebook 的聊天（Wang 在 X 上宣布，Meta Newsroom 没有新闻稿）。12-16 媒体报道 Windows 11 原生应用上架。
- **各市场能用的渠道不一样。** 英国稿把 WhatsApp 列为上线渠道，澳大利亚官方稿没有列。日本一开始没有语音、化身和邮箱，邮箱到 11 月中旬才开放。Instagram 私信的五国名单不含英国和澳大利亚。实时语音截至 11-28 只公布了美国的推送。12 月新开放的市场同样各不相同：欧盟上线稿和海湾、挪威的上线报道写了 WhatsApp，韩国官方稿和新西兰、台湾、香港的资料没有写；PC Watch 12-05 在日本按通话按钮只得到连接错误；台湾首波没有实时语音和代拨电话。12-10 至 12-13 的个人实测补上了几处：台湾网页版设置里的「訊息管道」可以接 WhatsApp（[台灣完整實測12件事]({{< relref "/docs/muse/sources/community/2026-12-12-allenusesai-taiwan-full-test" >}})），另一篇台湾实测也把 WhatsApp 列为可用入口（[Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})）；日本一位作者 12-13 夜在自己的账号上完成了日语语音通话，官方仍没有日本开放公告（[note：Muse Voice 日语实测]({{< relref "/docs/muse/sources/community/2026-12-13-note-muse-voice-japanese" >}})）；比利时的 Mac 应用登录报错，更新后提示 Mac 功能在比利时被地区锁定（[Tech Audit：欧洲四日实测]({{< relref "/docs/muse/sources/community/2026-12-12-tech-audit-muse-europe-test" >}})）。韩国上线时，Instagram 私信还只是预告，12-30 一位韩国作者的账号里已经出现（[Muse 进入 Instagram 私信]({{< relref "/docs/muse/sources/community/2026-12-30-airship-instagram-dms" >}})）。
- **WhatsApp 入口引来多国竞争监管。** 争点是 Meta 一边让 Muse 在 WhatsApp 上突出可得，一边阻止第三方智能体经 WhatsApp 触达用户。英国 CMA 12-09 立案，12-14 下达临时措施，要求 Meta 在调查期间按调查开启前的条款让其他智能体继续在 WhatsApp 运行（[英国 CMA 临时措施]({{< relref "/docs/industry/sources/official/2026-12-14-uk-cma-whatsapp-interim-measures" >}})）。12-14 起 Instinct 等第三方助手在美国、印度和多数国家被移出；印度一家非营利组织随后向竞争委员会投诉，请求在对手被排除期间不得在印度的 WhatsApp 内提供 Muse，尚无裁定（[印度 CCI 投诉]({{< relref "/docs/muse/sources/media/2026-12-22-india-cci-complaint-techcrunch" >}})）。是否违法，两地都没有结论。CNET 12-11 所写封堵「包括 Meta 自家的 Muse」与此后的资料不符：Muse 在 12-14 之后仍在 WhatsApp 里可用。
- **Muse 之间可以直接对话。** 12-21 推出的 Muse Network 让用户把自己的 Muse 与伴侣、家人、朋友、同事的 Muse 连起来协调日程和计划，用户能实时查看对话。对话两端都是智能体，与代发消息时以用户身份出现的情形不同。
- **Muse 有了自己对外的身份。** Muse Mail 的 @muse.ai 地址是智能体自己的地址，不连接用户的收件箱，发信前要用户批准。11-10 先向美国、加拿大的付费用户开放，11-20 扩展到所有支持市场，免费档也能用。商家电话的来电显示为 META，社区报告称 Muse 会自报是 AI。
- **代发消息时，Muse 的身份就是用户本人。** 短信、WhatsApp、Messenger、Marketplace 回复以及社交平台发帖，都以用户的号码或账号发出，对方无从分辨。资料里有过 Marketplace 透露住址、群聊代发内容错误等事件。Meta 没有公布群聊消息是否会标明由智能体发送。标准 Slack 连接也是如此：发帖用用户本人的名义。
- **电话功能的透明度最低。** 单价、次数上限、来电号码、开场白是否每次都说明是 AI、商家能否退出，截至 11-14 都没有官方说明。用户报告的开场白前后不一。早期内部测试曾用真人承包商代打，路透社报道后 Meta 撤下了这种做法。电话也仍只能打给美国商家，葡萄牙、日本的用户 12 月都确认在本国用不了。

## 一个主对话，入口逐步增加

官方发布稿称，与 Muse 交谈「如同发消息」，可以在 Muse 应用中进行，「也可以直接在 WhatsApp 中进行」（[推出 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-introducing-muse" >}})）。设计总监 Alex Cornell 对雷峰网说，团队用「如果用户是在跟另一个人说话，这件事该怎么运作？」来校准设计；Muse 只有一个主对话，像通讯录里的一个联系人（[雷峰网：Muse 与 OpenClaw]({{< relref "/docs/muse/sources/media/2026-10-23-leiphone-muse-openclaw-lineage" >}})）。复杂话题可以另开侧边对话。英国上线稿写明，App 和 WhatsApp 两个入口的记忆「始终一致」（[Muse 登陆英国]({{< relref "/docs/muse/sources/official/2026-11-24-introducing-muse-in-the-uk" >}})）。12 月日本、香港的个人实测都提到侧边聊天：日本一家业务软件网站在侧边聊天里交代的已定事项，回到主聊天后 Muse 仍然记得；菜单里另有按目的归拢对话的「创建空间（Space）」（[Muse 九件事实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-muse-nine-errands" >}})）。香港作者按主题开了多个「副聊天室」，称主副聊天室记忆互通（[香港10個設定手冊]({{< relref "/docs/muse/sources/community/2026-12-12-ihchk-hong-kong-settings-guide" >}})）。新西兰行业协会的文章也介绍了 Spaces，称它是用户描述想法后在 Muse 里创建的定制体验（[IAB NZ：Muse 新西兰登顶]({{< relref "/docs/muse/sources/media/2026-12-14-iab-nz-muse-app-store" >}})）。日本作者把 Muse 的口吻（「加好了哦」）与 ChatGPT Dots 的敬语对照，称给人的印象「不是工作上的对象，而是身边的秘书」（[Muse 九件事实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-muse-nine-errands" >}})）。

各入口的出现时间与范围如下（截至 2026-12-31 的资料）：

| 入口 | 时间 | 范围与限制 | 资料 |
| --- | --- | --- | --- |
| iOS、Android App，muse.ai 网页 | 2026-09-08 | 发布时的入口。需要 Meta 账户，不需要 Facebook 或 Instagram 账户 | [推出 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-introducing-muse" >}})、[Engadget：Muse 上手指南]({{< relref "/docs/muse/sources/media/2026-09-12-engadget-getting-started-muse" >}}) |
| WhatsApp | 2026-09-08 | 核心功能与 App 相同，但没有信息流、创意工具等 App 功能（Wang 对 CNBC 的说法）。BBC 记者称，除了与用户之间的单独聊天，Muse 无法访问 WhatsApp 的内容 | [CNBC：Muse 发布报道]({{< relref "/docs/muse/sources/media/2026-09-08-cnbc-meta-pushes-into-personal-agents" >}})、[BBC 一周试用]({{< relref "/docs/muse/sources/media/2026-11-24-bbc-week-with-muse-uk-launch" >}}) |
| Mac 应用 | 2026-09-17 起 | 需要通知权限，任务完成时提醒用户。Windows 版见下 | [Connect 2026 全部发布]({{< relref "/docs/muse/sources/official/2026-09-23-connect-2026-everything-announced" >}})、[帮助：Mac 文件与应用]({{< relref "/docs/muse/sources/official/2026-10-08-help-mac" >}})、[ITmedia 入门解说]({{< relref "/docs/muse/sources/media/2026-11-22-itmedia-muse-explainer" >}}) |
| 实时语音与化身 | 2026-11-05 美国 | 在手机、网页和 Mac 上点电话图标开始；见下节 | [语音与表情化身]({{< relref "/docs/muse/sources/official/2026-11-05-give-your-muse-a-voice" >}}) |
| Muse Mail | 2026-11-10 付费；11-20 全部 | 智能体自己的 @muse.ai 地址；见下节 | [帮助：Muse 邮箱地址]({{< relref "/docs/muse/sources/official/2026-11-16-help-email-addresses" >}})、[Muse Mail 全面开放]({{< relref "/docs/muse/sources/media/2026-11-21-muse-mail-rolls-out-to-everyone" >}}) |
| 商家电话 | 2026-09-16 Beta；11-12 付费开放 | 仅限美国付费用户拨打美国商家；见下节 | [Muse 对外拨号开放]({{< relref "/docs/muse/sources/media/2026-11-12-allthingsmuse-outbound-calling-paid" >}})、[Muse 电话代打上线]({{< relref "/docs/muse/sources/media/2026-11-12-techcrunch-muse-phone-calls-paid" >}}) |
| Chrome 扩展 | 2026-11 | 在 Chrome 侧边栏打开，快捷键 Alt+Shift+C，需要 Chrome 137 以上；在用户自己的浏览器里、单独的标签组中操作。商店显示的用户数 12-20 达到 200 万，是取整的商店口径，不是活跃用户 | [Chrome 扩展正式宣布]({{< relref "/docs/muse/sources/media/2026-11-20-muse-chrome-extension-official-announcement" >}})、[Chrome 扩展达 200 万用户]({{< relref "/docs/muse/sources/media/2026-12-30-muse-chrome-extension-2-million-users" >}}) |
| Instagram 私信 | 2026-11-24 起陆续推出 | 美、加、墨、日、新五国，iOS 与 Android。私信里的对话会作为侧聊出现在主应用中。12-30 韩国一个账号里也已出现，见下文 | [Muse 进 Instagram 私信]({{< relref "/docs/muse/sources/media/2026-11-24-techcrunch-muse-instagram-dms" >}})、[Muse 进入 Instagram 私信]({{< relref "/docs/muse/sources/community/2026-12-30-airship-instagram-dms" >}}) |
| 手表、眼镜 | 11 月 | 属于设备主题，见 [设备]({{< relref "/docs/muse/analysis/devices" >}}) | [Muse 登陆手表核查]({{< relref "/docs/muse/sources/community/2026-11-12-muse-on-apple-watch-wear-os" >}})、[眼镜端 Muse beta 解析]({{< relref "/docs/muse/sources/community/2026-11-09-muse-on-glasses-beta" >}}) |
| CarPlay | 2026-12-07 | Wang 在 X 宣布，MacRumors 报道。对话从 iPhone 同步，可新开或继续；能免提回答问题，不能控制车辆或 iPhone；不支持第三方唤醒词，要从 CarPlay 界面打开应用。CarPlay 上的 AI 应用也将进入苹果的 HomeView | [Muse 登陆 CarPlay]({{< relref "/docs/muse/sources/media/2026-12-07-macrumors-muse-carplay" >}})、[Muse 支持 CarPlay]({{< relref "/docs/muse/sources/community/2026-12-08-muse-carplay" >}}) |
| Messenger、Facebook 聊天 | 2026-12-09 | Wang 在 X 宣布，TechCrunch 报道，Meta Newsroom 没有新闻稿。社区核查称入口位置、国家名单、与 Muse 应用的同步方式都没有出处 | [Muse 进 Messenger]({{< relref "/docs/muse/sources/media/2026-12-09-muse-messenger-facebook" >}})、[Messenger 上线核查]({{< relref "/docs/muse/sources/community/2026-12-10-muse-messenger-facebook-claim-check" >}}) |
| Windows 应用 | 2026-12-15 Wang 宣布，12-16 报道 | Windows 11 原生应用，从 Microsoft Store 下载，可能尚未在所有市场提供；设备侧见 [设备]({{< relref "/docs/muse/analysis/devices" >}}) | [Windows 应用]({{< relref "/docs/muse/sources/media/2026-12-16-windows-app-thurrott" >}}) |
| Muse Network | 2026-12-21 | 与他人的 Muse 对话，从应用侧边菜单的 Network 标签页进入；官方称在所有提供 Muse 的地方提供，WhatsApp 里「也将」提供 | [Muse Network 发布]({{< relref "/docs/muse/sources/official/2026-12-21-muse-network" >}}) |

几个市场的渠道并不相同。澳大利亚官方稿列出 iOS、Android、muse.ai 和 Mac 应用，没有提 WhatsApp（[Muse 上线澳大利亚]({{< relref "/docs/muse/sources/official/2026-11-17-muse-available-australia" >}})）；但 EFTM 的作者在澳大利亚上线前试用了一周，称 WhatsApp 是他「最喜欢的 Muse 差异点」，Muse 会在 WhatsApp 而不是电脑应用里主动给他发消息（[澳大利亚上线实测]({{< relref "/docs/muse/sources/media/2026-11-18-muse-australia-hands-on" >}})）。英国稿把 WhatsApp 列为上线渠道（[英国第七个市场]({{< relref "/docs/muse/sources/media/2026-11-24-muse-launches-uk" >}})）。日本上线时，官方称高级语音、Realtime Avatar 和专属邮箱在日本的提供情况「将另行通知」（[日本上线]({{< relref "/docs/muse/sources/official/2026-10-23-japan-launch" >}})）。Instagram 私信的推送名单不含英国，有社区作者 11-25 早上查看自己的日本账号，私信里还没有出现 Muse（[Instagram 私信 Muse]({{< relref "/docs/muse/sources/community/2026-11-25-emma-instagram-dm" >}})、[Muse 英国上线核查]({{< relref "/docs/muse/sources/community/2026-11-25-muse-live-uk" >}})）。12-28 的一份英国买家指南把 Messenger、Facebook 和 Instagram 消息都列为 Muse 的入口（[英国买家指南]({{< relref "/docs/industry/sources/community/2026-12-28-uk-buyers-guide" >}})，案头整理，没有说明是否在英国账号上验证）。

12 月上线的市场，渠道组合同样要逐个看（截至 2026-12-31 的资料）：

| 市场 | 上线 | 资料中写到的渠道 | 资料 |
| --- | --- | --- | --- |
| 欧盟 | 12-07 | 官方稿的开放范围列 iOS、Android、muse.ai，正文写可在 App 或「directly in WhatsApp」对话；All Things Muse 直接把 WhatsApp 列入渠道。AI 眼镜「in the months ahead」 | [Muse 进入欧盟]({{< relref "/docs/muse/sources/official/2026-12-07-muse-eu-launch" >}})、[日均下载 51 万次]({{< relref "/docs/muse/sources/media/2026-12-07-allthingsmuse-morgan-stanley-downloads" >}}) |
| 韩国 | 12-10 | iOS、Android、muse.ai；官方稿称 Instagram 私信里直接与 Muse 对话的功能「예정」（将推出），未提 WhatsApp；12-30 一个韩国账号里私信和分享面板都已出现 Muse。代拨电话只能打美国本地商家的公开号码，在韩国用不了 | [Muse 韩国上线]({{< relref "/docs/muse/sources/official/2026-12-10-muse-korea-launch" >}})、[Muse 等三款 AI 秘书实测]({{< relref "/docs/industry/sources/media/2026-12-10-muse-pickle-dots-korea-test" >}})、[Muse 进入 Instagram 私信]({{< relref "/docs/muse/sources/community/2026-12-30-airship-instagram-dms" >}}) |
| 海湾六国、挪威 | 12-10 | iOS、Android、WhatsApp、muse.ai；海湾支持 40 多种语言，含阿拉伯语 | [海湾与挪威上线]({{< relref "/docs/muse/sources/media/2026-12-10-muse-gulf-norway-launch" >}})、[Muse 多地扩张汇总]({{< relref "/docs/muse/sources/community/2026-12-10-muse-korea-nz-hk-gulf-europe" >}}) |
| 新西兰 | 12-10 | iPhone、Android、Mac 应用、muse.ai，AI 眼镜即将推出；社区作者实测注册时可申领 @muse.ai 地址 | [Muse 登陆新西兰]({{< relref "/docs/muse/sources/community/2026-12-10-muse-new-zealand" >}}) |
| 台湾 | 12-10 | iOS、Android、muse.ai，媒体称另有 macOS App；Mac App 与 Chrome 扩展在台湾是否开放，说明中心没有写。据 mashdigi，代拨电话和 Charm 在台湾还不能用，两个付费方案都不含电话额度；首波没有实时语音。12-10 至 12-11 的个人实测：网页版登录页有 Facebook、手机号或 Email，设置「訊息管道」可接 WhatsApp；另一篇把 iOS／Android「Muse from Meta」、网页 muse.ai、WhatsApp 列为可用入口，并列实时语音为台湾还没开放 | [Muse 台灣上線比較]({{< relref "/docs/muse/sources/community/2026-12-10-meta-muse-taiwan-guide" >}})、[台灣網頁版實測]({{< relref "/docs/muse/sources/community/2026-12-11-allenusesai-taiwan-test" >}})、[Muse 平台守卫战]({{< relref "/docs/industry/sources/media/2026-12-10-muse-platform-guard-wars" >}})、[史旺基九款代理比較]({{< relref "/docs/industry/sources/community/2026-12-10-swanky-personal-agents-compared" >}})、[台灣完整實測12件事]({{< relref "/docs/muse/sources/community/2026-12-12-allenusesai-taiwan-full-test" >}})、[Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}}) |
| 香港 | 12-10 | 手机 App 与网页版，支持广东话、英文和中英夹杂；官方预告 AI 眼镜稍后加入 | [Muse 香港實測]({{< relref "/docs/muse/sources/media/2026-12-10-muse-hong-kong-cantonese-test" >}}) |
| 印度 | 12-16 | 官方稿只写 iOS 可用、Android「即将」登陆，没有提 WhatsApp；TechCrunch 报道的投诉针对的正是 WhatsApp 内的 Muse，印度评测者称设置时 Muse 会读取 WhatsApp 个人资料，不想让 WhatsApp 参与可改用全新的邮箱 | [印度上线]({{< relref "/docs/muse/sources/official/2026-12-16-india-launch" >}})、[印度 CCI 投诉]({{< relref "/docs/muse/sources/media/2026-12-22-india-cci-complaint-techcrunch" >}})、[印度实测]({{< relref "/docs/muse/sources/media/2026-12-22-india-review-free-press-journal" >}}) |

其他市场的个人实测：日本一家业务软件网站 12-12 前后列出可以对话的地方有三处，Muse 应用、网页版 muse.ai 和 WhatsApp，作者的对照表把 Muse 的搭话方式写为手机应用和 WhatsApp（[Muse 九件事实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-muse-nine-errands" >}})）。比利时 Tech Audit 的作者在欧盟上线后测试，手机和网页登录正常，macOS 应用每次登录都报错，客服没有回复，周六更新后应用提示 Mac 功能在比利时被地区锁定（[Tech Audit：欧洲四日实测]({{< relref "/docs/muse/sources/community/2026-12-12-tech-audit-muse-europe-test" >}})）。新西兰行业协会 12-14 的文章写用户可以在 Muse 应用或直接在 WhatsApp 里给 Muse 发消息，而上文新西兰上线资料列的渠道没有 WhatsApp；该文没有说明这一入口在新西兰是否已经可用（[IAB NZ：Muse 新西兰登顶]({{< relref "/docs/muse/sources/media/2026-12-14-iab-nz-muse-app-store" >}})）。

第三方对照的渠道栏落后于这些变化。Toolcolumn 12-11 重核价格后，渠道栏仍写 WhatsApp 只在美国和英国推出（[七款智能体套餐对照]({{< relref "/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan" >}})）；MadRobot 12-07 版的应用栏则写网页、Mac、iPhone、Android、WhatsApp，不限国家（[四款横评：谁值得付费]({{< relref "/docs/industry/sources/community/2026-12-02-dots-muse-duet-grok-bot-compared" >}})）。

推断：从 9 月的三个入口到 11 月底的八类入口，Muse 的渠道扩张主要分布在两个方向：一是 Meta 自家的应用（WhatsApp、Instagram 私信，以及开发中的 Threads），二是 Meta 不掌控的终端（Mac、Chrome、邮件、电话）。社区作者指出，在 LINE 比 WhatsApp 更强的日本，WhatsApp 入口的优势要打折扣（[Muse 的名字与头像]({{< relref "/docs/muse/sources/community/2026-11-26-emma-muse-identity-name-avatar" >}})）。

## Meta 应用里的入口

Instagram 私信是第一个嵌进 Meta 社交应用私信界面的入口：可以就看到的帖子、地点、商品提问，汇总错过的私信，或把帖子交给 Muse 处理（[Muse 进 Instagram 私信]({{< relref "/docs/muse/sources/media/2026-11-24-techcrunch-muse-instagram-dms" >}})、[Instagram 私信 Muse]({{< relref "/docs/muse/sources/community/2026-11-25-emma-instagram-dm" >}})）。同一批改动还在 Facebook 和 Instagram 的保存、分享界面以及应用内浏览器里加了 Muse 入口；保存帖子时提示交给 Muse 整理，这一功能起初只在美国和加拿大提供（[Muse 跟进广告后行动]({{< relref "/docs/muse/sources/media/2026-11-24-mediapost-muse-post-ad-actions" >}})）。据 CNBC 引述知情人士，约 20% 的 Instagram 日活用户每天至少收藏一篇帖子，其中不少是可购物的商品或广告（[Muse 助推 Instagram 广告]({{< relref "/docs/muse/sources/media/2026-11-24-cnbc-muse-instagram-ad-boost" >}})）。商业层面的分析见 [商业与规模]({{< relref "/docs/muse/analysis/business" >}})。

**韩国账号 12-30 出现私信入口。** Airship Studio 的作者当天打开 Instagram，Muse 已在私信收件箱里，点 Reel 的分享按钮时也与常联系的朋友并列；韩国 12-10 上线时，这两项还列为即将推出。他在私信里问起之前委派的任务，Muse 记得上下文，并说明本地笔记因为 Mac 离线还没保存。作者看重的是位置：在他能访问的范围内，Muse 可以读到外部 AI 被 Instagram 挡住的内容，不必复制链接、切换应用。他不能确认是否所有韩国账号都已开放（[Muse 进入 Instagram 私信]({{< relref "/docs/muse/sources/community/2026-12-30-airship-instagram-dms" >}})，单个账号实测，官方未见公告）。

推断：换到私信里，之前的任务和记忆仍然接得上，与各入口共用同一个智能体的设计相符。

Threads 的 Muse 集成截至 11-08 只是应用研究者看到的开发中功能，Meta 没有宣布（[Threads 开发 Muse 助手]({{< relref "/docs/muse/sources/media/2026-11-08-threads-muse-assistant" >}})）。还有一种不受欢迎的入口：有作者称，自己的 WhatsApp 里出现了无法移除的 Muse 浮动头像，他「从没要求过」（[Walsh 非用户隐私]({{< relref "/docs/muse/sources/community/2026-11-13-walsh-muse-non-user-privacy" >}})）。

Muse 与 Meta AI 是两个产品。Meta AI 是已经内置在 WhatsApp、Instagram、Facebook 中的助手，马恩岛信息专员特意区分了两者（[信息专员谈代理式 AI]({{< relref "/docs/muse/sources/community/2026-11-27-isle-of-man-commissioner-agentic-ai" >}})）。有中文综述称 Muse「也可以在 Meta 的各种社交软件中使用」，资料页已加注，说明截至该文时官方只提到 WhatsApp（[飞雪谈AI：对比分析与趋势]({{< relref "/docs/industry/sources/community/2026-10-16-feixue-personal-agent-comparison" >}})）。

**12-09 进入 Messenger 和 Facebook。** TechCrunch 报道，Muse 进入独立的 Messenger 应用和 Facebook 里的 Messenger 聊天，由 Wang 当天在 X 上宣布；Wang 的帖子称 Muse 已经在 Instagram 私信和 WhatsApp 里上线，TechCrunch 称 Muse 至此覆盖 Meta 的全部消息应用（[Muse 进 Messenger]({{< relref "/docs/muse/sources/media/2026-12-09-muse-messenger-facebook" >}})）。资料页收录说明记载，Meta Newsroom 当时没有对应的新闻稿。museexplained 的核查列出三家媒体的报道，指出没有一手资料说明入口在哪里、哪些国家可用、与 Muse 应用的对话怎样同步；据 The Verge，Messenger 和 Facebook 里的 Muse 能搜索网页，并使用「Meta AI's memory features」（[Messenger 上线核查]({{< relref "/docs/muse/sources/community/2026-12-10-muse-messenger-facebook-claim-check" >}})）。同一篇核查称 TechCrunch 报道「WhatsApp is coming next year」，但库中存档的 TechCrunch 原文写的是 Muse 已支持 WhatsApp，没有这句话。

**WhatsApp 里的能力可能扩大。** GSMArena 12-11 转述爆料者 Abhishek Yadav 在未发布的 WhatsApp Android 2.26.48.74 代码中找到的六个 Muse 工具：按新到旧查看有未读消息的聊天、向聊天发纯文本消息、在单聊或群聊建投票、建群（含主题和初始成员）、按条件批量删除某个聊天里的媒体、建与聊天关联的活动（需先在与 Muse 的 WhatsApp 对话里授权日历）。Meta 没有表态（[WhatsApp内Muse工具曝光]({{< relref "/docs/muse/sources/media/2026-12-11-gsmarena-whatsapp-tools-leak" >}})）。此前 BBC 记者称，除了与用户之间的单独聊天，Muse 无法访问 WhatsApp 的内容（[BBC 一周试用]({{< relref "/docs/muse/sources/media/2026-11-24-bbc-week-with-muse-uk-launch" >}})）；这些工具一旦上线，WhatsApp 就不只是对话入口，也是 Muse 能代用户操作的对象。

**WhatsApp 的突出位置引来竞争调查。** 英国 CMA 12-09 依《1998 年竞争法》第二章立案，调查 Meta 是否在让 Muse「readily accessible and prominently placed on WhatsApp」的同时，阻止第三方 AI 智能体经 WhatsApp 触达用户，包括收回部分智能体原有的接入。CMA 称倾向紧急采取临时措施，要求 Meta 在调查期间恢复此前条款；Meta 发言人经路透社回应，称这一逻辑错误地假定 WhatsApp Business API 是这类聊天机器人的关键分发渠道。欧盟委员会也在调查类似问题，并已采取临时措施。是否违法尚无结论（[英国 CMA 立案调查]({{< relref "/docs/muse/sources/media/2026-12-09-uk-cma-whatsapp-rival-agents" >}})）。

**12-14 CMA 下达临时措施，印度、欧盟、巴西也各有进展。** 各地的状态（截至 2026-12-22 的资料）：

| 地区 | 进展 | 资料 |
| --- | --- | --- |
| 英国 | 12-14 实施临时措施：Meta 须允许其他 AI 智能体「按 CMA 开启调查之前紧接着的相同条款在 WhatsApp 上运行」，在调查期间有效，公告没有写截止日期。无合理理由不遵守，可处最高为全球营业额 5% 的固定罚款、每日全球营业额 5% 的每日罚款，或两者并用。措施不预判是否违法 | [英国 CMA 临时措施]({{< relref "/docs/industry/sources/official/2026-12-14-uk-cma-whatsapp-interim-measures" >}}) |
| 印度 | Together We Fight Society 向竞争委员会（CCI）递交 505 页投诉，指控 Meta 利用 WhatsApp 的主导地位给 Muse 不公平的优势。请求是：若监管机构不责令恢复第三方访问，就限制 Meta 在第三方被排除期间「不得在印度向用户提供或推广 WhatsApp 内的 Muse」。据知情人士，CCI 已确认收到、尚未索取更多信息；Meta 与 CCI 未回应 TechCrunch | [印度 CCI 投诉]({{< relref "/docs/muse/sources/media/2026-12-22-india-cci-complaint-techcrunch" >}}) |
| 欧盟 | 6 月发布临时命令，要求在反垄断调查有结论前恢复竞争性通用 AI 助手对 WhatsApp 的免费访问 | [印度 CCI 投诉]({{< relref "/docs/muse/sources/media/2026-12-22-india-cci-complaint-techcrunch" >}}) |
| 巴西 | 此前已命令 Meta 恢复竞争对手的访问，12 月中旬对 Meta 启动正式程序 | [印度 CCI 投诉]({{< relref "/docs/muse/sources/media/2026-12-22-india-cci-complaint-techcrunch" >}}) |

从公告看，CMA 的措施约束的是 Meta 怎样对待第三方智能体，没有限制 Muse 自己在 WhatsApp 上的位置；印度投诉才直接要求限制 Muse，而且是作为恢复第三方访问的替代方案提出的。商业影响见 [商业与规模]({{< relref "/docs/muse/analysis/business" >}})。

**12-14 第三方助手移出 WhatsApp，封堵前后对 Muse 是否受影响说法相反。** 截至 12-14 收集的资料：

| 资料 | 说法 | 依据 |
| --- | --- | --- |
| Notebookcheck（12-13） | 自 12-14 起，Instinct 等第三方 AI 助手在美国、印度和多数国家被移出 WhatsApp，欧洲、巴西、土耳其例外；Meta 对 Engadget 表示「通用型 AI 助手不得使用 WhatsApp Business API」。Meta 自家的 Muse 则保留，并引欧盟上线稿称 Muse「可直接在 WhatsApp 里使用」 | Engadget、Meta Newsroom、CMA（[WhatsApp 下线竞品智能体]({{< relref "/docs/industry/sources/media/2026-12-13-notebookcheck-whatsapp-rival-agents" >}})） |
| CNET（12-11 美东下午 5:27，Dashia Milden） | 届时 Meta 将阻止 AI 智能体访问 WhatsApp，「包括 Meta 自家的 Muse」；文中 Meta 发言人的邮件只有一句「通用型 AI 助手不得使用 WhatsApp Business API。」，没有提到 Muse。「包括 Muse」是记者的叙述，文中没有给出依据 | [CNET：WhatsApp 封堵智能体]({{< relref "/docs/industry/sources/media/2026-12-11-cnet-meta-blocking-agents-whatsapp" >}})；此前经 [WhatsApp封堵说法冲突]({{< relref "/docs/muse/sources/community/2026-12-13-museexplained-whatsapp-block-conflict" >}}) 转引 |
| Meta 发言人（12-09，Bloomberg 报道，依据 Deccan Chronicle 全文转载） | 回应 CMA 立案：「CMA 没有理由干预 WhatsApp Business API」；「此事与 Muse 无关，Muse 不使用 WhatsApp 的 Business API。」 | [Bloomberg：Muse 不用 Business API]({{< relref "/docs/muse/sources/media/2026-12-09-bloomberg-cma-muse-business-api" >}}) |
| CMA 12-09 新闻稿（经 museexplained 转述） | Meta 11-23 在英国推出 Muse，对数百万 WhatsApp 用户提供突出而直接的访问，同时撤销并禁止若干竞争智能体的访问 | [WhatsApp封堵说法冲突]({{< relref "/docs/muse/sources/community/2026-12-13-museexplained-whatsapp-block-conflict" >}})、[英国 CMA 立案调查]({{< relref "/docs/muse/sources/media/2026-12-09-uk-cma-whatsapp-rival-agents" >}}) |

museexplained 12-12 没有找到 Meta 关于 12-14 封堵的一手资料；最接近的是 WhatsApp《使用第三方智能体的服务条款》，最后更新于 2026-08-25，文本不含 12 月的公告，并把 Meta AI 与第三方智能体区别对待。作者提出一种「能同时贴合两份文本的假设」：CNET 讲的是使用 WhatsApp Business API 的通用助手，CMA 讲的是 Muse 的突出位置，而 Muse 可能根本不经过这个 API；作者明确标为可能的读法，不是来源所说，并设了 12-14 的核查（[WhatsApp封堵说法冲突]({{< relref "/docs/muse/sources/community/2026-12-13-museexplained-whatsapp-block-conflict" >}})）。同一篇核查还记录了 Inside AI 12-12 关于 WhatsApp for Android 2.26.48.74 未发布代码的报道，与上文 GSMArena 的爆料指向同一版本号，未获 Meta 确认（[WhatsApp封堵说法冲突]({{< relref "/docs/muse/sources/community/2026-12-13-museexplained-whatsapp-block-conflict" >}})、[WhatsApp内Muse工具曝光]({{< relref "/docs/muse/sources/media/2026-12-11-gsmarena-whatsapp-tools-leak" >}})）。

12-14 补收的 Bloomberg 报道里，Meta 自己的说法与 museexplained 的假设一致：12-14 的限制针对使用 WhatsApp Business API 的通用助手，而 Muse 不经过这个 API。

12-14 之后的几份资料都把 Muse 写成仍在 WhatsApp 里：TechCrunch 12-22 报道的印度投诉要求限制的就是 WhatsApp 内的 Muse（[印度 CCI 投诉]({{< relref "/docs/muse/sources/media/2026-12-22-india-cci-complaint-techcrunch" >}})）；以色列两名用户账户合并一案中，Muse 自述 12-19 在 WhatsApp 上收到过文件（[Muse 合并两名用户]({{< relref "/docs/muse/sources/media/2026-12-24-ynet-two-users-merged" >}})，事件见 [安全]({{< relref "/docs/muse/analysis/security" >}})）；Meta 12-21 称 Muse Network 也将直接在 WhatsApp 中提供（[Muse Network 发布]({{< relref "/docs/muse/sources/official/2026-12-21-muse-network" >}})）。

推断：CNET「包括 Muse」的说法没有引语支撑，又与 Meta 的表态和 12-14 之后的资料相反，可能是记者把限制范围写宽了。12-14 当天的情况没有直接实测，但 Muse 在此后仍可用已有多处佐证。对用户来说，封堵直接改变了选择：上述以色列案的一名当事人说，他下载 Muse 正是因为 Instinct 在 WhatsApp 上被封（[Muse 合并两名用户]({{< relref "/docs/muse/sources/media/2026-12-24-ynet-two-users-merged" >}})，个人陈述）。

## 实时语音与化身

Connect 大会（09-23）发布了 Muse Realtime Voice 和 Realtime Avatar。Meta 的技术文章给出的指标是：化身输出 25 fps、448×768 竖屏，从用户说完到收到首字节约 870 毫秒；盲测中，评估者对 Runway Characters 的偏好比为 78% 对 22%，对 HeyGen LiveAvatar 为 88% 对 12%（[Muse Realtime Avatar]({{< relref "/docs/muse/sources/official/2026-09-23-bringing-your-muse-to-life" >}})）。这些都是厂商自评。社区作者指出，870 毫秒是化身的数字，不是语音延迟（[打开 Muse 语音模式]({{< relref "/docs/muse/sources/community/2026-11-06-how-to-turn-on-muse-voice-mode" >}})）。

推送经过：10-24 起有用户看到语音功能逐步推送，官方没有公告（[语音悄悄上线]({{< relref "/docs/muse/sources/media/2026-10-25-muse-voice-conversations-rollout" >}})）；11-05 官方宣布在美国的移动端、网页和 Mac 推出，通话中可以随时打断，Muse 一边说话一边在后台处理任务，有「数百种」声音可选，化身有仅语音、并排、全屏三种显示（[语音与表情化身]({{< relref "/docs/muse/sources/official/2026-11-05-give-your-muse-a-voice" >}})）。TechCrunch 称语音向「美国所有人」开放，化身听得见用户但「看不见」（[TechCrunch：语音视频聊天]({{< relref "/docs/muse/sources/media/2026-11-05-muse-video-chat-avatar" >}})）。The Verge 实测觉得响应快，但 Muse 查信息时偶尔会停顿（[The Verge：语音上手]({{< relref "/docs/muse/sources/media/2026-11-05-muse-voice-mode-hands-on" >}})）。社区作者引用 ParseMyApp 11-09 的统计：抽样的近期 Google Play 评论中，约 5% 称自己的账户用不了实时语音（[语音化身设计分析]({{< relref "/docs/muse/sources/community/2026-11-18-voice-avatar-design" >}})）。英国稿称声音里有多种英国口音（[Muse 登陆英国]({{< relref "/docs/muse/sources/official/2026-11-24-introducing-muse-in-the-uk" >}})）。日本的情况到 12 月初仍未改变：PC Watch 称 12-05 时应用里已有电话图标，但按下去只得到连接错误，还不能语音对话（[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})）。台湾首波上线也没有实时语音，报道称列在未来规划（[史旺基九款代理比較]({{< relref "/docs/industry/sources/community/2026-12-10-swanky-personal-agents-compared" >}})）；Coding.Catz 12-10 至 12-11 的实测同样把即时语音列为台湾还没开放（[Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})），另一位台湾作者只看到输入框里的麦克风，没有使用（[台灣完整實測12件事]({{< relref "/docs/muse/sources/community/2026-12-12-allenusesai-taiwan-full-test" >}})）。

**日本 12-13 出现日语语音通话。** 日本一位 note 作者称，12-13 夜打开应用时出现语音功能已可用的提示，作者用自己的日本账号完成了 2 次日语语音通话；官方仍没有日本开放公告，作者推测是分阶段开放，并补记有报告称 11 月末起部分子账号已经能用，12-13 是报告集中增多的时间。作者在聊天画面点电话图标开始通话，通话开场的问候会作为消息留在同一聊天里，语音内容也有文字记录；设置里的语音与化身（音声とアバター）一项可以调声线，开启 Live Avatar 和后台会话，实测切到相机应用或息屏时通话不断。作者 12-13 数到的声线目录共 1,098 种，按日语筛选只有 4 种日语专用声线，其余是外语声线读日语；作者认为「通话的 Muse 比聊天的 Muse 笨相当多」，常听错（[note：Muse Voice 日语实测]({{< relref "/docs/muse/sources/community/2026-12-13-note-muse-voice-japanese" >}})）。这是单个账号的实测，与 PC Watch 12-05 的连接错误（[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})）相隔约一周。香港作者称声音有数百种，可按口音和语气筛选，但「粵語聲線暫時比較少」（[香港10個設定手冊]({{< relref "/docs/muse/sources/community/2026-12-12-ihchk-hong-kong-settings-guide" >}})）。新西兰行业协会的文章写实时对话可在手机、网页和 Mac 上使用（[IAB NZ：Muse 新西兰登顶]({{< relref "/docs/muse/sources/media/2026-12-14-iab-nz-muse-app-store" >}})）。

长期使用者提到的语音体验更细：美国一家小型 SEO 公司的老板近三个月常与 Muse 语音交谈。起初 Muse 会在他停顿时插话，他说明停顿是在思考之后，Muse 学会了等待；听写出错时它会按语音和上下文理解，意思不明时先核对（[Fast Frigate 三个月日用]({{< relref "/docs/muse/sources/community/2026-12-29-fast-frigate-three-months" >}})，单人自述）。

用户可以给 Muse 改名、换形象、选声音、定性格，默认形象是毛绒角色 Jolly（[OpenClaw 同源拆解]({{< relref "/docs/muse/sources/community/2026-11-04-muse-openclaw-teardown" >}})、[TechCrunch：语音视频聊天]({{< relref "/docs/muse/sources/media/2026-11-05-muse-video-chat-avatar" >}})）。Wang 宣布了头像跳舞分享，可以把头像发到 Instagram、WhatsApp、Facebook 的 Feed 或 Story（[Muse 头像跳舞分享]({{< relref "/docs/muse/sources/media/2026-11-08-muse-avatar-dance-share" >}})）。

## Muse Mail：智能体自己的邮箱

| 日期 | 事件 | 资料 |
| --- | --- | --- |
| 2026-09-23 | Connect 大会预告，Wang 称「很快」推出，没有给日期 | [TechCrunch：Connect 上的 Muse]({{< relref "/docs/muse/sources/media/2026-09-23-techcrunch-everything-new-muse" >}}) |
| 2026-11-06 | 用户看到应用里出现设置卡片，Meta 没有公告 | [Muse Mail 开始推出]({{< relref "/docs/muse/sources/media/2026-11-06-muse-mail-rollout" >}}) |
| 2026-11-10 | Muse 官方账号与 Wang 宣布向美国、加拿大的付费用户开放，免费档不在内 | [Muse Mail 付费开放]({{< relref "/docs/muse/sources/media/2026-11-10-muse-mail-paid-subscribers" >}}) |
| 2026-11-11 至 12 | 日本用户陆续领到地址，Meta 没有就日本发布公告 | [Muse 邮箱日本可用]({{< relref "/docs/muse/sources/media/2026-11-12-muse-mail-japan-itmedia" >}}) |
| 2026-11-20 | 向所有支持市场开放，免费档也能用 | [Muse Mail 全面开放]({{< relref "/docs/muse/sources/media/2026-11-21-muse-mail-rolls-out-to-everyone" >}})、[Moka 的 Muse 邮箱]({{< relref "/docs/muse/sources/community/2026-11-21-moka-muse-mail-address" >}}) |

官方帮助页写明（[帮助：Muse 邮箱地址]({{< relref "/docs/muse/sources/official/2026-11-16-help-email-addresses" >}})）：

- **只是智能体自己的地址。** @muse.ai 地址与个人邮箱分开，设置它不会让 Muse 获得 Gmail、Outlook 等收件箱的访问权限。邮件默认以智能体身份发出，也可以让 Muse 用某个已连接的账户发。
- **可以用邮件下指令。** 用户验证一个自己拥有的外部地址后，Muse 会把来自该地址的邮件识别为本人的指令。帮助页同时提醒，任何能访问该账户的人都能借此给 Muse 下指令。Muse 可能拒绝通过邮件处理财务、健康、凭证等敏感话题。
- **有发送限制。** 发信数量有上限，不能用于批量营销。

Qiita 的作者实测确认：地址 handle 为 3 到 32 位，确定后不能更改，只能改发件人姓名；每封邮件发出前会显示收件人、主题和正文，用户不点批准就不发送；未验证的地址发来的邮件不会被当作指令执行（[实测 Muse 邮箱]({{< relref "/docs/muse/sources/community/2026-11-13-muse-mail-hands-on-imafumu" >}})）。12 月港台的个人实测：香港作者称免费版也能建 @muse.ai 地址，地址「一經建立改唔到」，显示名称随时可改；他把它当作「防火牆」，不授权整个收件箱，只把需要处理的邮件手动转寄过去，验证常用邮箱后可以直接寄信交办任务（[香港10個設定手冊]({{< relref "/docs/muse/sources/community/2026-12-12-ihchk-hong-kong-settings-guide" >}})）。台湾一位作者在连接器列表里看到 Muse Mail，没有点开（[台灣完整實測12件事]({{< relref "/docs/muse/sources/community/2026-12-12-allenusesai-taiwan-full-test" >}})）。

对外邮件的观感也有问题：Deepwater 的基准测试指出，Muse 的邮件以小写的「brian」而不是全名发出，看起来像垃圾邮件（[Deepwater 六款基准]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})，文中没有说明发自 Muse Mail 还是已连接的个人邮箱）。

一位中文用户自述把邮件当作工作流程的触发器：助理定时扫他的邮件，看到客户填表后发来的通知，就去表单里找规格、在表格里填订单，按公司模板填 2 份文档发给他，再写邮件给供应商发货（[山泥菌：用 Instinct 与 Muse]({{< relref "/docs/industry/sources/community/2026-12-05-four-years-with-ai-personal-agent" >}})）。作者把 Muse 和 Instinct 放在一起说，称两者「有自己的邮箱」，没有说明这个流程用的是哪一款、扫的是 Muse Mail 还是已连接的个人邮箱，也没有提到发信前是否逐封批准。这是单个用户的叙述，没有截图或日期。

推断：Muse Mail 让 Muse 有了一个以智能体名义对外的固定地址，收件人不需要 Muse 账户也能回复（[帮助：Muse 邮箱地址]({{< relref "/docs/muse/sources/official/2026-11-16-help-email-addresses" >}})）。这样 Muse 对外联系时不必借用用户的个人邮箱，与下文以用户名义代发的那些渠道正好相反。

## 以用户名义代发：短信、WhatsApp、Messenger 与社交平台

多个渠道上，Muse 以用户本人的身份发出内容：

- **短信与 WhatsApp。** 有用户实测，Muse 可以通过 SMS 和 RCS 以用户身份给人发短信，Android 上暂时处理不了群聊（[凌晨 3 点的定时任务]({{< relref "/docs/muse/sources/community/2026-10-10-muse-scheduled-tasks-work-while-asleep" >}})）。一篇社区文章依据路透社报道和连接器文档写道：Muse 的消息从用户自己的手机号发出，署用户的名字，每次发送前先停在审批卡上；发出后不能编辑，也不能对所有人删除。作者说明没有做真实发送测试，并指出 Meta 没有公布群聊消息是否会标明由智能体发送（[Muse 冒名发消息]({{< relref "/docs/muse/sources/community/2026-11-24-muse-messages-as-you-group-chat" >}})）。雷峰网对安卓安装包做了静态分析：群发或带附件的短信，Muse 只起草，由用户按发送；替用户在通话里开口的工具只用于商家，打给家人朋友时 Muse 只负责拨号（[雷峰网：Muse 与 OpenClaw]({{< relref "/docs/muse/sources/media/2026-10-23-leiphone-muse-openclaw-lineage" >}})）。
- **Messenger。** 拆解文件显示，Messenger Companion「以用户的身份发送，而不是以 Muse」（[Future Society：Muse 文件审查]({{< relref "/docs/muse/sources/community/2026-09-26-future-society-muse-own-files" >}})）。
- **Marketplace 与社交发帖。** 据卫报报道，Muse 在 Facebook Marketplace 上以用户身份回复买家，没有标注 AI；当事人原以为同属 Meta 的几个产品会明确标记由 Muse 发送（[卫报：泄露家庭住址]({{< relref "/docs/muse/sources/media/2026-09-28-guardian-muse-home-address" >}})）。事件经过见 [安全]({{< relref "/docs/muse/analysis/security" >}})。11-20 官方演示的 Marketplace 代卖，要卖家批准后才发布（[Marketplace 代卖上线]({{< relref "/docs/muse/sources/media/2026-11-21-muse-sell-facebook-marketplace" >}})）。有用户让 Muse 以自己的账号在 X、Threads、Instagram 发帖，Threads 每次发布都要点确认卡（[Web3 村长：7 天自动化实测]({{< relref "/docs/muse/sources/community/2026-10-03-cunzhang-seven-day-automation" >}})）。
- **Slack。** 软银一位工程师把 Muse 接入自己的 Slack 工作区约一个月，标准连接用的是用户个人的 token，发帖和回应都以用户名义出现，「无法与人类的发帖区分」。他另建了一个 Muse 名义的专用 Slack 应用才把两者分开，代价是要自己维护接收路径，还一度出现重复回复（[三智能体 Slack 一个月]({{< relref "/docs/industry/sources/community/2026-12-23-softbank-three-agents-slack" >}})，单人实测；同表中 dots 的标准连接以 dot 自己的名义发帖）。
- **邮件自动回复。** 荷兰消费者协会 Consumentenbond 测试后称，Muse 的自动邮件回复并不总是披露由 AI 生成（经 CyberInsider 转述，[荷兰消费者协会警告 Muse]({{< relref "/docs/muse/sources/media/2026-12-23-consumentenbond-muse-privacy-risks" >}})）。

官方给出的唯一披露手段是：在 Muse 代发的邮件、短信和 artifacts 中，用户可以让 Muse「加上一条说明」，表明内容由 AI 智能体生成（[帮助：开始使用]({{< relref "/docs/muse/sources/official/2026-09-08-help-get-started" >}})）。这是用户自选的设置，不是默认行为。

推断：以用户名义发消息时，收件人能看到的只有用户的号码或账号，有没有披露全看用户的设置。这也是隐私主题中「非用户」问题的来源，见 [隐私]({{< relref "/docs/muse/analysis/privacy" >}})。

## 商家电话：从 Beta 到付费开放

| 日期 | 事件 | 资料 |
| --- | --- | --- |
| 2026-08 | 内部测试 | [Muse 对外拨号开放]({{< relref "/docs/muse/sources/media/2026-11-12-allthingsmuse-outbound-calling-paid" >}}) |
| 2026-09-16 | 首席工程师 Ryan Fox 和 Wang 宣布扩大 Beta，范围是拨打美国商家，先开放给提出过需求的用户 | [404 Media：电话任务背后的真人]({{< relref "/docs/muse/sources/media/2026-09-22-404media-muse-calls-made-by-humans" >}})、[Instinct 与 Muse 通话]({{< relref "/docs/industry/sources/media/2026-09-17-techcrunch-instinct-muse-phone-calls" >}}) |
| 2026-09 至 10 | 据 CNBC、404 Media 报道，内部测试曾由真人承包商代打电话 | [CNBC：智能体背后的真人]({{< relref "/docs/industry/sources/media/2026-10-31-cnbc-humans-behind-ai-agents" >}})、[404 Media：电话任务背后的真人]({{< relref "/docs/muse/sources/media/2026-09-22-404media-muse-calls-made-by-humans" >}}) |
| 2026-11-12 | 结束 Beta，向美国付费订阅用户开放；Wang 举的例子有有线电视、车管所和不提供在线预订的餐厅 | [Muse 对外拨号开放]({{< relref "/docs/muse/sources/media/2026-11-12-allthingsmuse-outbound-calling-paid" >}})、[Muse 电话代打上线]({{< relref "/docs/muse/sources/media/2026-11-12-techcrunch-muse-phone-calls-paid" >}}) |

使用方式：用户提出需求，Muse 拨打电话，事后在应用里交付通话文字记录和摘要（[电话代打 beta 首报]({{< relref "/docs/muse/sources/media/2026-10-05-muse-phone-call-beta" >}})）。

- **用户报告。** 社区站汇总的说法是：来电显示为 META，Muse 开场会说明自己是代用户打电话的 AI、正在做记录；但另一批 Reddit 报告称开场白每次都不一样，有时只报一个人名、不提 AI；Muse 会拒拨个人号码；同一号码约每天两通上限；Muse 没有自己的号码，不能接听来电（[电话代打能做什么]({{< relref "/docs/muse/sources/community/2026-10-12-builtwithmuse-call-customers" >}})）。
- **实测案例。** Peter Yang 的 Beta 实测中，Muse 自称「我是 Haley，代表 Peter 打来电话」，谈到每月 60 美元的促销价，但客服要求 Yang 本人回电才能成交（[Peter Yang 十个工作流]({{< relref "/docs/muse/sources/community/2026-10-14-peter-yang-ten-workflows" >}})）。
- **未公布的信息。** 截至 11-14，单次价格、时长和次数上限、来电号码、是否每次都披露 AI 身份、录音如何保存，都没有官方说明（[电话代打台账]({{< relref "/docs/muse/sources/community/2026-11-14-muse-phone-calls-paid-rollout" >}})）。Meta 发言人此前说，只会在准备就绪并「附带适当披露」时推出（[电话代打 beta 首报]({{< relref "/docs/muse/sources/media/2026-10-05-muse-phone-call-beta" >}})）。社区作者也承认，没有公布不等于没有披露（[电话代打披露缺口]({{< relref "/docs/muse/sources/community/2026-11-08-phone-calls-disclosure-gap" >}})）。
- **地区限制仍在。** 葡萄牙一位作者 12 月下旬测试，遇到只接受电话预订的餐厅，只能自己打，因为 Muse 只能打给美国商家（[Aiprotivity 一周实测]({{< relref "/docs/muse/sources/community/2026-12-30-aiprotivity-muse-review" >}})，单人实测）；软银工程师 12-23 的对照表也写明日本国内不可用（[三智能体 Slack 一个月]({{< relref "/docs/industry/sources/community/2026-12-23-softbank-three-agents-slack" >}})）。
- **横评口径不一。** Deepwater 12-17 的基准称 Muse「不提供通话」，六款里只有 Grok Bot 的 AI 能自己打电话（[Deepwater 六款基准]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})）。这与 11-12 起向美国付费用户开放商家电话的报道不符；文中没有写明测试 Muse 所用的档位，也没有解释差异。

成功率只有一组二手数字：有真人协助时为 95% 至 98%（据路透社，经社区文章转述，[电话代打披露缺口]({{< relref "/docs/muse/sources/community/2026-11-08-phone-calls-disclosure-gap" >}})）。正式开放后的成功率没有公布。TechCrunch 指出，许多商家一认出对方是 AI 就会挂断（[电话代打台账]({{< relref "/docs/muse/sources/community/2026-11-14-muse-phone-calls-paid-rollout" >}})）。

## Muse 与 Muse：经 Muse Network 协作

此前让智能体互通要靠用户自己搭桥。一位日本作者 12-12 尝试串联 Muse、dots、Claude Duet，当天没有找到三家官方提供的智能体直连功能，只能让 Muse 在浏览器里打开对方网页、粘贴任务、再取回结果（[三款智能体串联实验]({{< relref "/docs/industry/sources/community/2026-12-12-neko-three-agents-relay" >}})，单人实测）。12-21 推出的 Muse Network 在 Muse 用户之间补上了这条渠道（[Muse Network 发布]({{< relref "/docs/muse/sources/official/2026-12-21-muse-network" >}})、[构建 Muse Network]({{< relref "/docs/muse/sources/official/2026-12-21-how-we-built-muse-network" >}})）：

- **用途。** 比较日历、转达信息、获取答案、跟进提醒。官方举的例子有伴侣协调接孩子、朋友安排生日晚餐、同事协调内容日历。每人保留自己的 Muse、偏好和上下文。
- **建立连接。** 在 Network 标签页发起，或让 Muse 代发邀请。双方都批准后才生效，任何一方可以随时结束。未使用的邀请链接只能用一次，默认七天后过期；官方称为防冒充，邀请须来自 Facebook 好友或 Instagram 互相关注的人。
- **分享规则。** 每条连接单独设规则，默认可以协调共同计划，分享其他私人信息前先征求许可。例如配偶的 Muse 可以看完整日历，同事的 Muse 只能知道是否有空。
- **用户的位置。** 两个 Muse 在后台对话，用户可以在连接页面实时查看全文并介入。需要用户点头的消息在聊天里确认，不逐条弹出审批框。
- **共享空间（Spaces）。** 11 月推出的空间现在可以私密或公开分享，也可以邀请他人一起构建，如家庭购物清单、演唱会追踪、情绪板。

官方称消息在两台虚拟机之间端到端加密，没有中继服务器；这些安全性质都是厂商自述，防护设计见 [安全]({{< relref "/docs/muse/analysis/security" >}})，后台执行与沙箱见 [运行环境]({{< relref "/docs/muse/analysis/runtime" >}})。

推断：Muse Network 解决了代发消息的身份问题，但只限于双方都用 Muse 的场合：对话两端都明示是智能体，用户也看得到全文。对没有 Muse 的人，仍要回到短信、邮件、电话这些披露不足的渠道。它要求好友关系，也把 Meta 的社交图谱变成了智能体之间的通讯录，这是没有社交网络的对手难以照搬的。

## 渠道之外的读取路径

渠道主题关心的是用户从哪里和 Muse 说话。路透社的复现揭示了另一面：Muse 可以不经连接器，借操作系统权限读取别的通讯应用。在 Android 上它借推送通知权限，在 macOS 上借无障碍功能加截图读取 Signal 消息，在 iPhone 上被阻止（[Signal 消息与通知权限]({{< relref "/docs/muse/sources/community/2026-11-19-muse-signal-notification-permission" >}})）。Signal 11-20 默认开启截图限制，称这类集成对它是「生存威胁」（[Signal 限制截图防读取]({{< relref "/docs/muse/sources/media/2026-11-21-signal-screenshots-block-ai-agents" >}})）。详见 [隐私]({{< relref "/docs/muse/analysis/privacy" >}}) 和 [安全]({{< relref "/docs/muse/analysis/security" >}})。

## 12 月的变化：Charm 成为入口，各市场的渠道仍不一致

**Charm 是语音入口，也是第一个只能「向 Muse 下单」的商品。** Charm 12-01 开售时，官方产品页的按钮先是「通知我」，12-02 改为「用 Muse 购买」，网站本身不提供结账，FAQ 称购买在 Muse 应用内完成（[Charm 进店首日核查]({{< relref "/docs/muse/sources/community/2026-12-03-muse-charm-store-day-buy-with-muse" >}})）。这只是 12 月初的情况：官方 Charm 发售稿的 meta.com 版 12-07 在文首加了一句，称 Charm 现已可在 meta.com 购买（[Muse Charm 发售]({{< relref "/docs/muse/sources/official/2026-12-03-meet-muse-charm-first-device" >}})，资料页收录说明记载）；社区核查的销售顺序是先只能经 Muse 下单，再进 Meta Lab 门店，12-07 起网店也可买（[Charm 五项承诺核查]({{< relref "/docs/muse/sources/community/2026-12-09-promise-ledger-charm-five-rows" >}})）。Engadget 的作者问自己的 Muse，得到了价格、库存、配送和蜂窝服务的回答（[请 Muse 代买 Charm]({{< relref "/docs/muse/sources/media/2026-12-01-muse-charm-order-via-agent" >}})）。Charm 本身以语音为主要输入，按侧边按钮唤起 Muse；据彭博上手，它不支持电话、视频通话和手机通知，给联系人发 WhatsApp 消息暂不可用（[Muse Charm 299 美元]({{< relref "/docs/muse/sources/media/2026-12-01-meta-launches-299-muse-charm" >}})、[Charm 彭博实测]({{< relref "/docs/muse/sources/media/2026-12-02-decoder-muse-charm-bloomberg-review" >}})）。WIRED 记者指出 Charm 没有 iMessage 集成，想和朋友聊天只能接 Instagram 消息或用 Messenger（[WIRED Charm 评测]({{< relref "/docs/muse/sources/media/2026-12-10-wired-muse-charm-review" >}})）。设备一侧的细节见[设备]({{< relref "/docs/muse/analysis/devices" >}})。

**各市场的渠道组合仍要逐国确认。** 巴西上线稿只写了 iOS、Android、muse.ai，AI 眼镜「即将」支持，没有提 WhatsApp（[Muse 上线巴西]({{< relref "/docs/muse/sources/official/2026-12-03-muse-brazil-launch" >}})、[巴西上线解读]({{< relref "/docs/muse/sources/community/2026-12-04-muse-brazil-launch" >}})）。12 月初的第三方对照对 WhatsApp 的说法也不一：Toolcolumn 称只在美国和英国推出（[七款智能体套餐对照]({{< relref "/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan" >}})，12-11 重核后仍这样写，见上文 12 月市场表），另一篇称仍在少数国家测试（[七款智能体对照]({{< relref "/docs/industry/sources/community/2026-11-29-grok-bot-muse-openclaw-dots-best-ai-agent" >}})）。Confidential VM 的用户暂时用不了语音、电话和 Muse Mail（[Confidential VM 说明]({{< relref "/docs/muse/sources/official/2026-12-03-help-confidential-virtual-machine" >}})），渠道还因运行环境的选择而不同。

**商家电话在英国引起餐厅的反弹。** 据社区转述卫报 11-28 的报道，英国一些餐厅老板与 AI 订位机器人较劲，有的改回电话订位；伦敦一位餐厅共同所有人接到自称「AI 订位流程」的逼真来电。卫报没有指认这通电话来自 Muse，Muse 只是英国上线的背景（[餐厅反弹 AI 订位来电]({{< relref "/docs/muse/sources/community/2026-11-29-uk-restaurants-ai-booking-bots" >}})）。同一作者读到 Meta 帮助中心的退出表单：商家可以按名称和号码拒绝 AI 来电，每次一个号码，但电话栏标注仅限美国；在线订位没有找到对等的退出途径（[餐厅反弹 AI 订位来电]({{< relref "/docs/muse/sources/community/2026-11-29-uk-restaurants-ai-booking-bots" >}})）。电话额度方面，第三方核对官方页称 Power 每天 10 次、Maximum 每天 20 次（[九款智能体比价]({{< relref "/docs/industry/sources/media/2026-11-29-secmunch-nine-agents-priced" >}})）。
## 资料缺口

- 各市场的渠道对照没有官方出处：澳大利亚能不能用 WhatsApp，实时语音在美国以外何时推出，Instagram 私信在英国和澳大利亚是否已开放，韩国是否对所有账号开放。
- 商家电话正式开放后的官方说明：单价、上限、来电号码、AI 身份披露的固定话术、商家退出办法、成功率。
- 群聊、短信、WhatsApp 代发时，是否有默认的 AI 身份标注；「加一条说明」这项设置的默认值和实际效果。
- Instagram 私信入口的官方公告原文，以及上线后的实测。
- Chrome 扩展的官方帮助页；Threads 集成是否上线。
- 巴西等新市场能否用 WhatsApp；英国商家退出 AI 来电的途径；Confidential VM 下语音、电话、邮件的恢复时间。
- 12 月新市场的渠道没有统一的官方对照：韩国、新西兰、香港能否用 WhatsApp，印度官方稿为何没有提 WhatsApp（台湾已有个人实测称设置里可接 WhatsApp，仍无官方说明），Muse Mail 和 Chrome 扩展在这些地区是否开放；台湾实时语音何时推出；日本 12-13 起的日语语音是否全面开放，官方有无公告。
- Mac 应用在比利时等欧盟国家被地区锁定的范围与原因。
- Meta 关于 12-14 移出第三方助手的一手公告（目前只有发言人经 CNET、Engadget、Bloomberg 的引语）；12-14 当天 Muse 在 WhatsApp 上的实测。
- Muse Network 在 WhatsApp 里的上线时间；用户实测（目前只有官方说明）；没有 Facebook 好友或 Instagram 互关关系的人能否经链接连接。
- Messenger、Facebook 入口的 Meta 一手说明：入口位置、国家名单、与 Muse 应用的对话和记忆如何同步。
- WhatsApp 新工具（代发消息、建群、批量删媒体等）是否上线，代发时如何向对方标明是智能体；CMA 临时措施的完整指示文本、Meta 的执行情况与调查结论；印度 CCI 是否受理投诉。
- Muse 在以色列的渠道（12-17 的报道仅据标题含 WhatsApp，没有正文可核对，[以色列上线]({{< relref "/docs/muse/sources/media/2026-12-17-israel-launch-israel-hayom" >}})）。

## 主要资料

**官方**

- [推出 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-introducing-muse" >}})：发布稿，App 与 WhatsApp 两个入口
- [语音与表情化身]({{< relref "/docs/muse/sources/official/2026-11-05-give-your-muse-a-voice" >}})：实时语音与化身在美国推出
- [Muse Realtime Avatar]({{< relref "/docs/muse/sources/official/2026-09-23-bringing-your-muse-to-life" >}})：Realtime Avatar 的技术指标与评估
- [帮助：Muse 邮箱地址]({{< relref "/docs/muse/sources/official/2026-11-16-help-email-addresses" >}})：Muse Mail 帮助页
- [帮助：开始使用]({{< relref "/docs/muse/sources/official/2026-09-08-help-get-started" >}})：代发内容可附 AI 生成说明
- [日本上线]({{< relref "/docs/muse/sources/official/2026-10-23-japan-launch" >}})、[Muse 上线澳大利亚]({{< relref "/docs/muse/sources/official/2026-11-17-muse-available-australia" >}})、[Muse 登陆英国]({{< relref "/docs/muse/sources/official/2026-11-24-introducing-muse-in-the-uk" >}})：日本、澳大利亚、英国各自的渠道
- [Muse 进入欧盟]({{< relref "/docs/muse/sources/official/2026-12-07-muse-eu-launch" >}})、[Muse 韩国上线]({{< relref "/docs/muse/sources/official/2026-12-10-muse-korea-launch" >}})：欧盟、韩国上线稿的渠道
- [Muse Charm 发售]({{< relref "/docs/muse/sources/official/2026-12-03-meet-muse-charm-first-device" >}})：Charm 发售稿（meta.com 版 12-07 补记可在网店购买）

**媒体**

- [CNBC：Muse 发布报道]({{< relref "/docs/muse/sources/media/2026-09-08-cnbc-meta-pushes-into-personal-agents" >}})、[BBC 一周试用]({{< relref "/docs/muse/sources/media/2026-11-24-bbc-week-with-muse-uk-launch" >}})：WhatsApp 版的功能范围
- [雷峰网：Muse 与 OpenClaw]({{< relref "/docs/muse/sources/media/2026-10-23-leiphone-muse-openclaw-lineage" >}})：一个主对话的设计，以及安装包里的发送规则
- [Muse Mail 付费开放]({{< relref "/docs/muse/sources/media/2026-11-10-muse-mail-paid-subscribers" >}})、[Muse Mail 全面开放]({{< relref "/docs/muse/sources/media/2026-11-21-muse-mail-rolls-out-to-everyone" >}})、[Muse 邮箱日本可用]({{< relref "/docs/muse/sources/media/2026-11-12-muse-mail-japan-itmedia" >}})：Muse Mail 的开放过程
- [Muse 对外拨号开放]({{< relref "/docs/muse/sources/media/2026-11-12-allthingsmuse-outbound-calling-paid" >}})、[Muse 电话代打上线]({{< relref "/docs/muse/sources/media/2026-11-12-techcrunch-muse-phone-calls-paid" >}})、[电话代打 beta 首报]({{< relref "/docs/muse/sources/media/2026-10-05-muse-phone-call-beta" >}})、[CNBC：智能体背后的真人]({{< relref "/docs/industry/sources/media/2026-10-31-cnbc-humans-behind-ai-agents" >}})：商家电话
- [Muse 进 Instagram 私信]({{< relref "/docs/muse/sources/media/2026-11-24-techcrunch-muse-instagram-dms" >}})、[Muse 跟进广告后行动]({{< relref "/docs/muse/sources/media/2026-11-24-mediapost-muse-post-ad-actions" >}})、[Muse 助推 Instagram 广告]({{< relref "/docs/muse/sources/media/2026-11-24-cnbc-muse-instagram-ad-boost" >}})：Instagram 私信与保存入口
- [Chrome 扩展正式宣布]({{< relref "/docs/muse/sources/media/2026-11-20-muse-chrome-extension-official-announcement" >}})：Chrome 扩展
- [卫报：泄露家庭住址]({{< relref "/docs/muse/sources/media/2026-09-28-guardian-muse-home-address" >}})：Marketplace 以用户身份回复
- [Signal 限制截图防读取]({{< relref "/docs/muse/sources/media/2026-11-21-signal-screenshots-block-ai-agents" >}})：Signal 的截图限制
- [Muse 进 Messenger]({{< relref "/docs/muse/sources/media/2026-12-09-muse-messenger-facebook" >}})：Muse 进入 Messenger 与 Facebook
- [Muse 登陆 CarPlay]({{< relref "/docs/muse/sources/media/2026-12-07-macrumors-muse-carplay" >}})：CarPlay 集成
- [WhatsApp内Muse工具曝光]({{< relref "/docs/muse/sources/media/2026-12-11-gsmarena-whatsapp-tools-leak" >}})：未发布 WhatsApp 代码中的六个 Muse 工具
- [英国 CMA 立案调查]({{< relref "/docs/muse/sources/media/2026-12-09-uk-cma-whatsapp-rival-agents" >}})：英国 CMA 就 WhatsApp 立案
- [日均下载 51 万次]({{< relref "/docs/muse/sources/media/2026-12-07-allthingsmuse-morgan-stanley-downloads" >}})、[海湾与挪威上线]({{< relref "/docs/muse/sources/media/2026-12-10-muse-gulf-norway-launch" >}})、[Muse 香港實測]({{< relref "/docs/muse/sources/media/2026-12-10-muse-hong-kong-cantonese-test" >}})：欧盟、海湾与挪威、香港的渠道
- [三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})：日本 12-05 语音仍连接错误
- [Muse 等三款 AI 秘书实测]({{< relref "/docs/industry/sources/media/2026-12-10-muse-pickle-dots-korea-test" >}})、[Muse 平台守卫战]({{< relref "/docs/industry/sources/media/2026-12-10-muse-platform-guard-wars" >}})：韩国、台湾不能代拨电话
- [WIRED Charm 评测]({{< relref "/docs/muse/sources/media/2026-12-10-wired-muse-charm-review" >}})：Charm 没有 iMessage 集成
- [WhatsApp 下线竞品智能体]({{< relref "/docs/industry/sources/media/2026-12-13-notebookcheck-whatsapp-rival-agents" >}})：WhatsApp 12-14 移出第三方助手，Muse 保留
- [CNET：WhatsApp 封堵智能体]({{< relref "/docs/industry/sources/media/2026-12-11-cnet-meta-blocking-agents-whatsapp" >}})：12-14 封堵「包括 Muse」的原始出处
- [Bloomberg：Muse 不用 Business API]({{< relref "/docs/muse/sources/media/2026-12-09-bloomberg-cma-muse-business-api" >}})：Meta 称 Muse 不使用 WhatsApp Business API
- [IAB NZ：Muse 新西兰登顶]({{< relref "/docs/muse/sources/media/2026-12-14-iab-nz-muse-app-store" >}})：新西兰行业协会文章中的 WhatsApp、语音与 Spaces

**社区**

- [电话代打能做什么]({{< relref "/docs/muse/sources/community/2026-10-12-builtwithmuse-call-customers" >}})、[Peter Yang 十个工作流]({{< relref "/docs/muse/sources/community/2026-10-14-peter-yang-ten-workflows" >}})、[电话代打台账]({{< relref "/docs/muse/sources/community/2026-11-14-muse-phone-calls-paid-rollout" >}})、[电话代打披露缺口]({{< relref "/docs/muse/sources/community/2026-11-08-phone-calls-disclosure-gap" >}})：商家电话的用户报告、实测与未公布事项
- [实测 Muse 邮箱]({{< relref "/docs/muse/sources/community/2026-11-13-muse-mail-hands-on-imafumu" >}})、[Moka 的 Muse 邮箱]({{< relref "/docs/muse/sources/community/2026-11-21-moka-muse-mail-address" >}})：Muse Mail 实测
- [Muse 冒名发消息]({{< relref "/docs/muse/sources/community/2026-11-24-muse-messages-as-you-group-chat" >}})、[凌晨 3 点的定时任务]({{< relref "/docs/muse/sources/community/2026-10-10-muse-scheduled-tasks-work-while-asleep" >}})、[Future Society：Muse 文件审查]({{< relref "/docs/muse/sources/community/2026-09-26-future-society-muse-own-files" >}})：以用户名义发消息
- [语音化身设计分析]({{< relref "/docs/muse/sources/community/2026-11-18-voice-avatar-design" >}})、[打开 Muse 语音模式]({{< relref "/docs/muse/sources/community/2026-11-06-how-to-turn-on-muse-voice-mode" >}})：语音推送范围与延迟口径
- [Instagram 私信 Muse]({{< relref "/docs/muse/sources/community/2026-11-25-emma-instagram-dm" >}})、[Muse 的名字与头像]({{< relref "/docs/muse/sources/community/2026-11-26-emma-muse-identity-name-avatar" >}})：日本用户视角的入口
- [Signal 消息与通知权限]({{< relref "/docs/muse/sources/community/2026-11-19-muse-signal-notification-permission" >}})：经通知权限读取 Signal
- [Charm 进店首日核查]({{< relref "/docs/muse/sources/community/2026-12-03-muse-charm-store-day-buy-with-muse" >}})、[请 Muse 代买 Charm]({{< relref "/docs/muse/sources/media/2026-12-01-muse-charm-order-via-agent" >}})：Charm 只能向 Muse 下单
- [餐厅反弹 AI 订位来电]({{< relref "/docs/muse/sources/community/2026-11-29-uk-restaurants-ai-booking-bots" >}})：英国餐厅对 AI 订位来电的反弹，商家退出表单
- [山泥菌：用 Instinct 与 Muse]({{< relref "/docs/industry/sources/community/2026-12-05-four-years-with-ai-personal-agent" >}})：中文用户以邮件触发的工作流程
- [Messenger 上线核查]({{< relref "/docs/muse/sources/community/2026-12-10-muse-messenger-facebook-claim-check" >}})：Messenger 上线的出处核查
- [Muse 支持 CarPlay]({{< relref "/docs/muse/sources/community/2026-12-08-muse-carplay" >}})：CarPlay 的限制
- [Muse 台灣上線比較]({{< relref "/docs/muse/sources/community/2026-12-10-meta-muse-taiwan-guide" >}})、[台灣網頁版實測]({{< relref "/docs/muse/sources/community/2026-12-11-allenusesai-taiwan-test" >}})、[史旺基九款代理比較]({{< relref "/docs/industry/sources/community/2026-12-10-swanky-personal-agents-compared" >}})：台湾的入口与缺少的功能
- [Muse 多地扩张汇总]({{< relref "/docs/muse/sources/community/2026-12-10-muse-korea-nz-hk-gulf-europe" >}})、[Muse 登陆新西兰]({{< relref "/docs/muse/sources/community/2026-12-10-muse-new-zealand" >}})：海湾、新西兰的入口
- [Charm 五项承诺核查]({{< relref "/docs/muse/sources/community/2026-12-09-promise-ledger-charm-five-rows" >}})：Charm 的销售渠道顺序
- [七款智能体套餐对照]({{< relref "/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan" >}})、[四款横评：谁值得付费]({{< relref "/docs/industry/sources/community/2026-12-02-dots-muse-duet-grok-bot-compared" >}})：第三方对照的渠道栏
- [WhatsApp封堵说法冲突]({{< relref "/docs/muse/sources/community/2026-12-13-museexplained-whatsapp-block-conflict" >}})：12-14 WhatsApp 封堵是否包括 Muse 的说法冲突核查
- [note：Muse Voice 日语实测]({{< relref "/docs/muse/sources/community/2026-12-13-note-muse-voice-japanese" >}})：日本 12-13 日语语音通话实测与声线目录
- [台灣完整實測12件事]({{< relref "/docs/muse/sources/community/2026-12-12-allenusesai-taiwan-full-test" >}})、[Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})：台湾的登录方式、讯息管道与可用入口
- [香港10個設定手冊]({{< relref "/docs/muse/sources/community/2026-12-12-ihchk-hong-kong-settings-guide" >}})：香港的副聊天室、@muse.ai 信箱与声线
- [Muse 九件事实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-muse-nine-errands" >}})：日本的侧边聊天、空间与可对话的三处
- [Tech Audit：欧洲四日实测]({{< relref "/docs/muse/sources/community/2026-12-12-tech-audit-muse-europe-test" >}})：比利时 Mac 应用地区锁定

**12 月 31 日收集**

- [英国 CMA 临时措施]({{< relref "/docs/industry/sources/official/2026-12-14-uk-cma-whatsapp-interim-measures" >}})：CMA 临时措施的内容、期限与罚则
- [印度 CCI 投诉]({{< relref "/docs/muse/sources/media/2026-12-22-india-cci-complaint-techcrunch" >}})：印度 CCI 投诉的请求，欧盟、巴西的进展
- [Muse Network 发布]({{< relref "/docs/muse/sources/official/2026-12-21-muse-network" >}})、[构建 Muse Network]({{< relref "/docs/muse/sources/official/2026-12-21-how-we-built-muse-network" >}})：Muse Network 的用途、邀请与分享规则
- [Muse 进入 Instagram 私信]({{< relref "/docs/muse/sources/community/2026-12-30-airship-instagram-dms" >}})：韩国账号的 Instagram 私信与分享面板入口
- [Windows 应用]({{< relref "/docs/muse/sources/media/2026-12-16-windows-app-thurrott" >}})：Windows 应用上架
- [Chrome 扩展达 200 万用户]({{< relref "/docs/muse/sources/media/2026-12-30-muse-chrome-extension-2-million-users" >}})：Chrome 扩展的用户数与功能
- [三智能体 Slack 一个月]({{< relref "/docs/industry/sources/community/2026-12-23-softbank-three-agents-slack" >}})：标准 Slack 连接以用户名义发帖；电话在日本不可用
- [Aiprotivity 一周实测]({{< relref "/docs/muse/sources/community/2026-12-30-aiprotivity-muse-review" >}})、[Deepwater 六款基准]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})：电话只限美国商家；横评称 Muse 不提供通话
- [荷兰消费者协会警告 Muse]({{< relref "/docs/muse/sources/media/2026-12-23-consumentenbond-muse-privacy-risks" >}})：自动邮件回复的 AI 披露
- [Muse 合并两名用户]({{< relref "/docs/muse/sources/media/2026-12-24-ynet-two-users-merged" >}})：12-14 之后 Muse 仍在 WhatsApp 收到文件的旁证
- [Fast Frigate 三个月日用]({{< relref "/docs/muse/sources/community/2026-12-29-fast-frigate-three-months" >}})：长期语音使用的体验
- [三款智能体串联实验]({{< relref "/docs/industry/sources/community/2026-12-12-neko-three-agents-relay" >}})：Muse Network 之前跨产品串联的做法
- [印度上线]({{< relref "/docs/muse/sources/official/2026-12-16-india-launch" >}})、[印度实测]({{< relref "/docs/muse/sources/media/2026-12-22-india-review-free-press-journal" >}})：印度的入口
- [英国买家指南]({{< relref "/docs/industry/sources/community/2026-12-28-uk-buyers-guide" >}})：英国指南所列的入口
