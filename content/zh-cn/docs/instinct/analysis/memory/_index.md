---
title: "Instinct：记忆与上下文"
linkTitle: "记忆与上下文"
weight: 20
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  Instinct 接入邮件、日历、位置、金融账户和购物记录，记忆是一套按日整理、用 git 管理、靠关键词检索的文本文件；显式回忆表现尚可，隐式个性化和遗忘是短板，断开 Google 以外的服务不等于删除数据，断开 Google 则会清空整个账号。
---

## 概要

- **接入的数据面很宽。** 上手时授予 Google Workspace 权限，之后可接其他工具、信用卡和登录凭证，另有位置共享、Plaid 金融账户、购物记录；它读不到用户与他人的 iMessage、WhatsApp 对话。
- **记忆是文本文件，不是向量库。** 据 Supermemory 创始人的黑盒拆解：人物、组织、偏好、决策等存成带别名的 Markdown 式文件，用 git 管理；检索只做关键词匹配，没有向量索引；智能体对记忆只读，由后台进程约每 24 小时整理一次。InfoQ 访谈中千问负责人的描述、Personal Agent Bench 对一个账号的拆解都与此一致；后者还指出记忆分三处：git 跟踪的文件、可查询的连接器数据索引、只填不读的凭证保险库。
- **显式回忆强，隐式个性化弱，记住不等于办成。** 实测中能凭模糊描述从购买记录里找出商品、记住试用到期日并提前取消、复用旅客档案；MatrAIx 评测中「记忆维护」75.5 分，高于 40 个智能体平均的 53.7。但拆解作者认为「自然个性化不一致」，PersonalAgentBench 称它在持久个人上下文上较弱，也有记者遇到它把旧区号当成所在地；MatrAIx 的一条故事线里它记住了用户的忌口餐厅，却没有完成预订。
- **遗忘没有保障。** 拆解作者称没有自动遗忘，旧信息留在 git 历史；断开 Google 以外的服务后，已收集的数据仍保留，删除要另行请求；断开 Google Workspace 则相反，据 12-28 查阅的隐私政策，会立即删除全部账号数据并重置。
- **上下文跨渠道、跨用户延伸。** iMessage 与 WhatsApp 共用一份记忆；2026-12 WhatsApp 在多数国家下线前后，创始人称记忆、已连接账号和进行中的任务会随用户迁到 RCS、Signal、Telegram 和自有应用，尚无实测。可信网络让家人朋友的 Instinct 之间互通，群聊里的 Instinct 则不碰个人账户。

## 接入哪些个人数据

上手只有三步：拿邀请、授予 Google Workspace 权限、设置 iMessage 或 WhatsApp；之后可在网页控制台连接其他工具、信用卡或登录凭证（[AI by Aakash：一周实测]({{< relref "/docs/instinct/sources/community/2026-09-18-instinct-ai-review-testing" >}})）。数位時代的实测中，它接入了 Gmail、Google 日历（含写入权限）、生日和信用卡（[數位時代实测]({{< relref "/docs/instinct/sources/media/2026-10-02-instinct-hands-on-businessnext" >}})）；britbrief 记者试用时，它主动提出接入 Google Drive 与支付服务（[britbrief：伦敦订位实测]({{< relref "/docs/instinct/sources/media/2026-11-17-instinct-book-table-london" >}})）。

官方对接入范围的说法在变。2026-09 前后，公司称它连接邮件、消息、屏幕、音频和位置（据 Assistant Analysis 9-19 的转述，[Instinct 基准聚焦]({{< relref "/docs/instinct/sources/community/2026-09-23-instinct-assistant-analysis" >}})；Top5Apps 也称这是该领域「最深的触达」，[5 款智能体 12 月评测]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})）；11-05 版官网（资料页收录说明记载）只有三段介绍，不提接入哪些数据；12-11 改版后的官网写「Instinct 连接你的邮箱、日历、文档和你已经在上面购物的应用」，并称用户「始终掌控它能看到什么、能做什么」（[官网首页]({{< relref "/docs/instinct/sources/official/2026-11-05-instinct-homepage" >}})），不再提屏幕、音频和位置。

其他数据来源：

- **位置。** TechCrunch 报道，用户共享位置后可查附近商家、规划路线，也可查位置历史，如车停在哪里、上个月去过哪家餐厅（[TechCrunch：专属邮箱]({{< relref "/docs/instinct/sources/media/2026-09-09-techcrunch-email-address" >}})）；有用户经 iMessage 共享位置让它订披萨（[AI by Aakash：一周实测]({{< relref "/docs/instinct/sources/community/2026-09-18-instinct-ai-review-testing" >}})）。
- **金融账户。** 合作方 Plaid 称，Instinct 经 Plaid 读取余额和交易，结合邮件、日历发现规律、给建议（[Plaid：金融账户连接]({{< relref "/docs/instinct/sources/community/2026-11-18-plaid-instinct-financial" >}})）。
- **购物记录。** 官方称它了解用户的尺码、喜欢的品牌、买过和退掉的商品（[与 Shopify 合作]({{< relref "/docs/instinct/sources/official/2026-09-28-instinct-shopify-partnership" >}})）。
- **从别处取下单所需的细节。** 2026-12-07 公布 DoorDash 合作时，Shinn 称让它给朋友的派对送酒，「它会从邀请里取出日期和地址」，购物清单或食谱截图也能直接变成购物车（[Instinct短信下单送货]({{< relref "/docs/instinct/sources/media/2026-12-07-techcrunch-instinct-doordash" >}})）；据 ET Now 报道的 Jefferies 印度实测，用户没给清单，「智能体想起了收货地址」并自行列出食材清单（[Jefferies 印度实测]({{< relref "/docs/instinct/sources/media/2026-12-08-jefferies-india-food-delivery-test" >}})）。

边界：Gadgets Now 记者发现它只能读与用户自己的对话，埋在其他 WhatsApp、iMessage 聊天里的事项要截图发给它（[Gadgets Now：毛伊岛之行]({{< relref "/docs/instinct/sources/media/2026-09-27-instinct-maui-trip-whatsapp" >}})）；数位時代也写明它看不到记者与他人的 iMessage（[數位時代实测]({{< relref "/docs/instinct/sources/media/2026-10-02-instinct-hands-on-businessnext" >}})）。服务条款授予它对已连接服务「访问、复制、收集和索引数据」的权利（[免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}})），条款与隐私问题见 [隐私]({{< relref "/docs/instinct/analysis/privacy" >}})。

## 记忆的结构：文本文件加关键词检索

最详细的资料是 Supermemory 创始人 Dhravya Shah 的拆解（[Supermemory 拆解 Instinct 记忆]({{< relref "/docs/instinct/sources/community/2026-09-20-supermemory-instinct-memory-teardown" >}})）。他通过让 Instinct 读出自己的记忆文件、反复提问还原机制，并声明没见过代码、「有些地方可能有误」。作者经营同类记忆产品，文末的复现代码是自家产品演示，作者自己说明「不是 Instinct 内部实现的证据」。

据该文：

- **每轮注入的上下文**：当前对话、用户身份画像、记忆单页（memory one-pager，约 4,250 token，含生活背景、自主性校准、各渠道沟通风格）、压缩回顾（compaction recap，本例约 8,750 token）、待办看板。画像带有可用内容的索引，智能体再用工具查找更多。
- **文件目录**：`entities/people`、`entities/orgs`、`knowledge/preferences`、`knowledge/decisions`、`timeline/daily`、`workstreams/active` 等；每个文件以 id、type、aliases 开头，后接事实列表，用双方括号链接互联，形成类似图的结构。
- **检索**：「没有向量索引，也没有 BM25 搜索」，只做关键词匹配，所以每个文件带别名。实测 pasta、takeout 能命中餐饮偏好文件，「Italian noodles I enjoy」和拼错的「pazta」都不命中。
- **写入**：记忆对智能体只读，整理由后台进程完成。一条偏好从发出到提交约 23 小时 16 分钟，作者据此推断每日运行一次。整理不只追加，会把临时细节移入工作流、泛化具体例子、用带日期的更正替换错误事实。

两篇资料与此相印。数位時代转述 Shah 的推论：把对用户的了解「存成一份份文字筆記，靠關鍵字搜尋找出來」（[數位時代实测]({{< relref "/docs/instinct/sources/media/2026-10-02-instinct-hands-on-businessnext" >}})）。InfoQ 访谈中，阿里千问的蒋冠军称 Instinct 的记忆「统一通过后台批处理写入，采用 Git 管理，支持 Diff 和回滚」，检索以关键词和别名为主（[InfoQ：千问谈下限与上限]({{< relref "/docs/industry/sources/media/2026-11-08-infoq-qwen-personal-agent" >}})）；这是行业人士的描述，未说明出处。

另一份独立拆解来自 Personal Agent Bench 编辑部，从一个实际账号和产品自带的帮助索引出发（页面标注更新于 2026-10-27，[Instinct 拆解]({{< relref "/docs/instinct/sources/community/2026-10-27-instinct-teardown-personal-agent-bench" >}})）。它称「记忆是三个独立的存储，各做不同的工作」：一组受 git 跟踪的 Markdown 文件；一层位于查询接口之后的索引化连接器数据；一个只填不读的凭证保险库（见 [安全]({{< relref "/docs/instinct/analysis/security" >}})）。前者的版本控制意味着「旧信息在事实被纠正后不会消失，而是留在历史中」，有人去找还能找回来，作者认为这有两面性。该文也引用 Shah 的拆解，称两个团队从不同角度得出了同样的结构。

推断：Shah 只拆到记忆文件一层；[Instinct 拆解]({{< relref "/docs/instinct/sources/community/2026-10-27-instinct-teardown-personal-agent-bench" >}}) 补出的连接器数据层说明，邮件、日历等原始数据不必写进记忆文件，而是按需查询（该文工具一节提到一个「可运行 SQL 查询的索引数据存储」，但没有说明它就是这层连接器数据）。记忆文件的关键词检索局限未必同样适用于这一层，资料没有测过它的检索方式。

创始人的说法更偏效果：用户「只要你告诉过它一次」偏好，它就会一直复用，并据整体品味推理其他偏好，他称之为数据飞轮（[Z Finance：Noah Shinn 访谈整理]({{< relref "/docs/instinct/sources/community/2026-09-30-zfinance-noah-shinn-interview" >}})）；他还称主动预测能力来自对用户生活多个领域的访问（[播客：Noah Shinn 谈 Instinct]({{< relref "/docs/instinct/sources/media/2026-12-02-david-senra-noah-shinn-interview" >}})）。LangChain 2026-12-08 的白皮书把 Instinct 与 Muse 列为消费级个人智能体，称它们「依赖持久记忆系统，能随着时间快速学习用户的品味与偏好」（[构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})）；这是对品类的概括，没有给出 Instinct 的具体依据。

推断：每日批处理意味着当天说过的偏好在次日整理前只存在于对话上下文和压缩回顾中，拆解中「画像滞后了 2 天」的观察也说明画像更新不实时。依据是 [Supermemory 拆解 Instinct 记忆]({{< relref "/docs/instinct/sources/community/2026-09-20-supermemory-instinct-memory-teardown" >}}) 的时间测量，样本只有作者一个账号。

## 实测中的表现

做得好的：

- The Verge 记者用「它是竖着的、白色的，好像有些像枝条一样伸出来的东西」描述，它从 Ikea 购买记录中找出了对应商品；还翻出一封 2024 年眼科医生的确认邮件，主动指出日历冲突（[The Verge：对比 Muse 实测]({{< relref "/docs/instinct/sources/media/2026-10-09-verge-hands-on-muse" >}})）。
- 30 天实测的用户称它记得免费试用的到期日，在续费前取消了 Notion、Zoom Pro 等订阅（[Instinct 30 天实测]({{< relref "/docs/instinct/sources/community/2026-11-05-women-ai-club-30-day-review" >}})）。
- 旅行订票基准中，它索要一次旅客信息后复用档案，「旅行档案」一项 10.0 分（[旅行订票实测]({{< relref "/docs/industry/sources/community/2026-10-01-assistant-benchmark-travel-report" >}})）。
- 数位時代记者说一次「說中文」后全程中文，要求外币换算台币后每次日圆报价都附台币（[數位時代实测]({{< relref "/docs/instinct/sources/media/2026-10-02-instinct-hands-on-businessnext" >}})）。
- MatrAIx 的 PersonalAgentEval（模拟用户与模拟个人环境，截至 2026-12-01）中，Instinct「记忆维护」75.5 分，40 个受评智能体平均 53.7（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）。Assistant Analysis 9-19 的基准运行也把「记忆与偏好」列为在其测试框架中验证过的能力，但邮件、日历和商店都是基准自带的，未接真实账户（[Instinct 基准聚焦]({{< relref "/docs/instinct/sources/community/2026-09-23-instinct-assistant-analysis" >}})）。
- 印度用户 Haroon 经 WhatsApp 用了六周（文章 2026-12-09 发布）：它为每笔订单维护一张卡片，商家邮件称已送达、日期却早于发货日，它没有采用，而是标为「据商家说已送达」，把最终确认留给用户；作者说退款已到账，它就撤掉退款监视，并说明自己只有作者的一句话（[Instinct 六周长测]({{< relref "/docs/instinct/sources/community/2026-12-09-haroon-six-weeks" >}})）。作者据此认为它会分清每条状态是谁说的，但也声明不知道其内部实现。

做得不好的：

- Shah 的体感评分：单事实回忆、时效、更新与矛盾处理、显式个性化表现好；跨会话多跳推理弱，程序性记忆、隐式个性化（买显示器时不考虑用户背景）、多模态记忆不行，总体是「显式检索指令下表现尚可，自然个性化不一致，遗忘保障尚未解决」（[Supermemory 拆解 Instinct 记忆]({{< relref "/docs/instinct/sources/community/2026-09-20-supermemory-instinct-memory-teardown" >}})）。
- PersonalAgentBench 称 Instinct「在持久个人上下文的处理上较弱」（[六智能体基准实测]({{< relref "/docs/industry/sources/community/2026-10-28-personal-agent-bench-micro1" >}})）。
- The Verge 记者已搬家，它起初仍按辛辛那提区号判断她的所在地，纠正后答「记下了——从现在起我会记住」（[The Verge：对比 Muse 实测]({{< relref "/docs/instinct/sources/media/2026-10-09-verge-hands-on-muse" >}})）。
- MatrAIx 的一条故事线里，模拟用户两场对话前说过在 Casa Ofelia 吃坏过肚子，后来请它按母亲的提议订家庭晚餐；Instinct 排除了这家餐厅，却什么也没订，得 0 分，Grok Bot 改订另一家得 0.90 分。报告的结论是「记住此前的对话只是任务的一部分」（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）。

75 天长测的作者认为，了解背景的助手可能比更聪明却一无所知的模型更有用，但「错误的记忆比没有记忆更糟」（[75 天长测]({{< relref "/docs/instinct/sources/community/2026-11-04-gregtaieb-75-day-test" >}})）。

## 遗忘与删除

- **没有自动遗忘。** Shah 观察到，明确说「不会发生」的事会被删掉，但「这周末要考试」这类过期信息会一直留着，除非模型注意到；旧信息保留在 git 历史中（[Supermemory 拆解 Instinct 记忆]({{< relref "/docs/instinct/sources/community/2026-09-20-supermemory-instinct-memory-teardown" >}})）。
- **断开不等于删除。** 2026-08 内测期，Claire Vo 断开 Google 三小时后仍收到收件箱摘要，Instinct 称邮件以纯文本保存供日后搜索；Peter Yang 要求删除 Gmail 记录被拒，团队之后在设置里加了删除外部数据的工具（[TechCrunch：隐私与安全担忧]({{< relref "/docs/instinct/sources/media/2026-08-24-techcrunch-privacy-security" >}})）。据两篇转述 2026-11-17 版条款的文章，现在断开 Google 会停止保留其数据，断开其他服务则已收集的内容（含对话记录）仍保留，要另行请求删除（[授权改写四条规则]({{< relref "/docs/instinct/sources/community/2026-11-20-instinct-terms-authorization-rules" >}})、[免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}})）。Android Authority 与 Timeline 也写明断开 Gmail 不会自动删除已存数据（[Android Authority：一个月使用]({{< relref "/docs/instinct/sources/media/2026-10-17-androidauthority-one-month" >}})、[搭建个人助手六种方案]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}})）。
- **断开 Google 等于清空。** WPlaybook 12-28 查阅 12-23 版隐私政策：在 app.instinct.com/workspace 断开 Google Workspace，Google 与非 Google 的全部 Instinct 账号数据立即删除，账号重置，要留副本须先下载（[Instinct AI 指南]({{< relref "/docs/instinct/sources/community/2026-12-29-instinct-waitlist-hands-on" >}})）。这比 11-17 版条款解读中的「停止保留」更彻底，也意味着用户无法只撤回 Google 而保留已积累的记忆。作者没有实际操作验证。
- **删除有成文说明，范围未及 git 历史。** Personal Agent Bench 称在账号里看到「删除有成文的说明，覆盖存储、训练、位置与桌面索引」（[Instinct 拆解]({{< relref "/docs/instinct/sources/community/2026-10-27-instinct-teardown-personal-agent-bench" >}})），但没有引用说明正文，也没有说删除是否覆盖记忆文件的 git 历史；同文认为版本控制让纠正前的旧信息可以找回。
- **官网的新说法。** 12-11 改版的官网称用户「可以随时移除它的访问权限」（[官网首页]({{< relref "/docs/instinct/sources/official/2026-11-05-instinct-homepage" >}})）；移除访问与删除已存数据的关系，官网没有说明。

条款中的训练与保留细节见 [隐私]({{< relref "/docs/instinct/analysis/privacy" >}})。

## 跨渠道与跨用户的上下文

- **跨渠道。** 数位時代实测，iMessage 与 WhatsApp「兩邊共用同一份記憶」（[數位時代实测]({{< relref "/docs/instinct/sources/media/2026-10-02-instinct-hands-on-businessnext" >}})）；作者按「四项测试」判断，一切都在同一个连续对话串里（[授权改写四条规则]({{< relref "/docs/instinct/sources/community/2026-11-20-instinct-terms-authorization-rules" >}})）。2026-12 Meta 限制 WhatsApp 上的通用 AI 助手后，Instinct 自 12-14 起只在欧洲、巴西和土耳其保留 WhatsApp（以色列 12-23 恢复，[以色列恢复 WhatsApp]({{< relref "/docs/instinct/sources/media/2026-12-23-israel-whatsapp-restored" >}})）；Shinn 在 X 上称用户换到其他渠道，「你的记忆、已连接账号和进行中的任务都会随你迁移」（[Meta 限制 Instinct 用 WhatsApp]({{< relref "/docs/instinct/sources/media/2026-12-10-engadget-whatsapp-ban" >}})），进入 Google Messages 时也说「无论你在哪里用它，都是同一个 Instinct」（[Instinct 进入 Google Messages]({{< relref "/docs/instinct/sources/media/2026-12-10-androidauthority-google-messages" >}})），Ctech、Notebookcheck 的转述相同（[以色列拟申请临时禁令]({{< relref "/docs/instinct/sources/media/2026-12-13-ctech-israel-whatsapp-injunction" >}})、[WhatsApp 下线竞品智能体]({{< relref "/docs/industry/sources/media/2026-12-13-notebookcheck-whatsapp-rival-agents" >}})）。这些都是创始人的说法；六周长测的作者写明「我还没有实测过这次迁移」（[Instinct 六周长测]({{< relref "/docs/instinct/sources/community/2026-12-09-haroon-six-weeks" >}})）。
- **跨用户。** 创始人称可信网络（Trusted Person）让他人把日历、邮件片段按关系开放给用户的 Instinct，带「信任权重与细粒度访问边界」（[Z Finance：Noah Shinn 访谈整理]({{< relref "/docs/instinct/sources/community/2026-09-30-zfinance-noah-shinn-interview" >}})）；30 天实测的用户称她的 Instinct 能与丈夫的 Instinct 协调（[Instinct 30 天实测]({{< relref "/docs/instinct/sources/community/2026-11-05-women-ai-club-30-day-review" >}})）；一位中文用户称借两人互联的 Instinct 问到了同事的近况（[山泥菌：用 Instinct 与 Muse]({{< relref "/docs/industry/sources/community/2026-12-05-four-years-with-ai-personal-agent" >}})）。六周长测的作者设了一条常设规则：他开会或被安排占住时，他的 Instinct 自动告诉女友的 Instinct，这是全文唯一不先问他的动作，范围由他限定为「一个人、一类信息、我的会议和安排」（[Instinct 六周长测]({{< relref "/docs/instinct/sources/community/2026-12-09-haroon-six-weeks" >}})）；两个智能体之间传的是什么格式，作者也不知道。
- **群聊。** 官方称群聊里的 Instinct「只知道群聊里的内容」，不知道任何人的账户，需要个人信息时经个人 Instinct 并先确认（[群聊全面开放]({{< relref "/docs/instinct/sources/official/2026-10-27-instinct-group-chats-everyone" >}})）。详见 [交互渠道]({{< relref "/docs/instinct/analysis/channels" >}})。

## 资料缺口

- 官方从未说明记忆的结构、保存期限和整理频率；12-11 改版的官网只说连接哪些数据、用户可移除访问。现有描述来自两篇独立拆解和一段行业访谈。
- 用户能否查看、编辑记忆文件；删除说明的正文（[Instinct 拆解]({{< relref "/docs/instinct/sources/community/2026-10-27-instinct-teardown-personal-agent-bench" >}}) 只说覆盖存储、训练、位置与桌面索引），删除是否覆盖 git 历史中的旧记忆，删除工具是按单条记忆还是整个数据源。断开 Google 触发的清空是否包括 git 历史与 Vault。
- 连接器数据索引层的检索方式；记忆规模增长后（数月使用、超过百万 token）的检索表现，两篇拆解都未测。
- 可信网络中对方如何授权、能否撤回。
- 12-14 起从 WhatsApp 迁到其他渠道后，记忆与进行中的任务是否完整带过去，只有创始人的说法，未见实测。

## 主要资料

**官方**
- [与 Shopify 合作]({{< relref "/docs/instinct/sources/official/2026-09-28-instinct-shopify-partnership" >}})：购物记录与尺码偏好。
- [群聊全面开放]({{< relref "/docs/instinct/sources/official/2026-10-27-instinct-group-chats-everyone" >}})：群聊 Instinct 不访问个人账户。
- [官网首页]({{< relref "/docs/instinct/sources/official/2026-11-05-instinct-homepage" >}})：12-11 改版官网的接入范围与「可随时移除访问」。
- [构建持久智能体]({{< relref "/docs/industry/sources/official/2026-12-08-building-persistent-agents" >}})：LangChain 白皮书对消费级个人智能体持久记忆的概括。

**媒体**
- [TechCrunch：隐私与安全担忧]({{< relref "/docs/instinct/sources/media/2026-08-24-techcrunch-privacy-security" >}})：内测期断开 Google 后仍保存邮件、删除请求被拒。
- [TechCrunch：专属邮箱]({{< relref "/docs/instinct/sources/media/2026-09-09-techcrunch-email-address" >}})：位置共享与位置历史。
- [數位時代实测]({{< relref "/docs/instinct/sources/media/2026-10-02-instinct-hands-on-businessnext" >}})：接入的数据、跨渠道共用记忆、转述 Shah 的推论。
- [The Verge：对比 Muse 实测]({{< relref "/docs/instinct/sources/media/2026-10-09-verge-hands-on-muse" >}})：模糊描述找商品与区号误判。
- [Gadgets Now：毛伊岛之行]({{< relref "/docs/instinct/sources/media/2026-09-27-instinct-maui-trip-whatsapp" >}})、[Android Authority：一个月使用]({{< relref "/docs/instinct/sources/media/2026-10-17-androidauthority-one-month" >}})、[britbrief：伦敦订位实测]({{< relref "/docs/instinct/sources/media/2026-11-17-instinct-book-table-london" >}})：接入范围与断开后不删除。
- [播客：Noah Shinn 谈 Instinct]({{< relref "/docs/instinct/sources/media/2026-12-02-david-senra-noah-shinn-interview" >}})：创始人谈访问面与预测能力。
- [InfoQ：千问谈下限与上限]({{< relref "/docs/industry/sources/media/2026-11-08-infoq-qwen-personal-agent" >}})：行业人士对 Instinct 记忆机制的描述。
- [Instinct短信下单送货]({{< relref "/docs/instinct/sources/media/2026-12-07-techcrunch-instinct-doordash" >}})、[Jefferies 印度实测]({{< relref "/docs/instinct/sources/media/2026-12-08-jefferies-india-food-delivery-test" >}})：下单时从邀请、截图和已知地址取细节。
- [Instinct 进入 Google Messages]({{< relref "/docs/instinct/sources/media/2026-12-10-androidauthority-google-messages" >}})、[Meta 限制 Instinct 用 WhatsApp]({{< relref "/docs/instinct/sources/media/2026-12-10-engadget-whatsapp-ban" >}})、[以色列拟申请临时禁令]({{< relref "/docs/instinct/sources/media/2026-12-13-ctech-israel-whatsapp-injunction" >}})、[WhatsApp 下线竞品智能体]({{< relref "/docs/industry/sources/media/2026-12-13-notebookcheck-whatsapp-rival-agents" >}})：渠道迁移时记忆随用户迁移的说法。

**社区**
- [Supermemory 拆解 Instinct 记忆]({{< relref "/docs/instinct/sources/community/2026-09-20-supermemory-instinct-memory-teardown" >}})：记忆结构、检索、整理频率与遗忘的黑盒拆解。
- [Instinct 拆解]({{< relref "/docs/instinct/sources/community/2026-10-27-instinct-teardown-personal-agent-bench" >}})：账号拆解中的三处存储、git 历史与删除说明。
- [Instinct 六周长测]({{< relref "/docs/instinct/sources/community/2026-12-09-haroon-six-weeks" >}})：六周长测中的订单卡片、按来源区分状态、两个 Instinct 互通忙碌状态。
- [Instinct 基准聚焦]({{< relref "/docs/instinct/sources/community/2026-09-23-instinct-assistant-analysis" >}})、[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})：基准中的记忆得分，与记住了提醒却没有订位的案例。
- [Z Finance：Noah Shinn 访谈整理]({{< relref "/docs/instinct/sources/community/2026-09-30-zfinance-noah-shinn-interview" >}})：创始人谈偏好复用与可信网络。
- [AI by Aakash：一周实测]({{< relref "/docs/instinct/sources/community/2026-09-18-instinct-ai-review-testing" >}})、[Instinct 30 天实测]({{< relref "/docs/instinct/sources/community/2026-11-05-women-ai-club-30-day-review" >}})、[75 天长测]({{< relref "/docs/instinct/sources/community/2026-11-04-gregtaieb-75-day-test" >}})：长短期使用者的记忆体验。
- [授权改写四条规则]({{< relref "/docs/instinct/sources/community/2026-11-20-instinct-terms-authorization-rules" >}})、[免费智能体的代价]({{< relref "/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent" >}})、[搭建个人助手六种方案]({{< relref "/docs/industry/sources/community/2026-11-22-timeline-build-personal-ai-assistant" >}})：条款中的数据保留与删除。
- [Plaid：金融账户连接]({{< relref "/docs/instinct/sources/community/2026-11-18-plaid-instinct-financial" >}})：Plaid 金融数据接入。
- [旅行订票实测]({{< relref "/docs/industry/sources/community/2026-10-01-assistant-benchmark-travel-report" >}})、[六智能体基准实测]({{< relref "/docs/industry/sources/community/2026-10-28-personal-agent-bench-micro1" >}})：基准测试中的档案复用与持久上下文。
- [山泥菌：用 Instinct 与 Muse]({{< relref "/docs/industry/sources/community/2026-12-05-four-years-with-ai-personal-agent" >}})：互联的 Instinct 之间传递他人近况。
