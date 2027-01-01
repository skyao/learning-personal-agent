---
name: collect-instinct
description: 收集 Instinct（Spear Street Technology，创始人 Noah Shinn）的资料时使用：Instinct 的官方渠道、抓取方法、收录范围与已知问题。与 collect-sources 配合使用，通用流程与页面规则见 collect-sources。
---

# 收集 Instinct 资料

通用流程、页面模板与翻译规则见 `skills/collect-sources/SKILL.md`。本文件只记录 Instinct 特有的内容；与通用规则冲突时，以本文件为准。

## 状态

| 项目 | 值 |
| --- | --- |
| 产品目录 | `content/zh-cn/docs/instinct/` |
| 时间线 | 2025 年创立；2026-02 起私人测试（邀请制，至 2026-11 仍未公开开放）；2026-08 下旬在湾区走红，08-27 前后 2.5 亿美元 B 轮（25 亿美元估值）；09-28 宣布 10 亿美元 C 轮（100 亿美元估值） |
| 最后收集日期 | 2027-01-01（11:16轮：无新资料；官网博客仍空，TechCrunch最新仍12-21 Amazon合作；Amazon复述、Google收购预测、SEO指南一批不收）；2026-12-31（美东22:25轮，即UTC 01-01 03:25，晚于23:16轮：无新收；官网博客仍为空，隐私政策12-30改版属法律类不收）；2026-12-31（23:16轮：新收WPlaybook 12-29 waitlist状态一手实测（社区，韩国号码注册）；Amazon合作复述一批不收；官网博客仍空，隐私政策12-30修订为法律类不收）；2026-12-31（11:16轮：无新资料（官网/媒体/合作方均无12-28后一手新报道））；2026-12-31（补齐 12-13 以来：新收 4 篇（以色列临时禁令、恢复 WhatsApp、Amazon 合作、GeekWire））；2026-12-13（22:16 轮次：新收 1 篇媒体 ★（TV10 Global 12-13 以色列竞争专员已正式提交紧急临时禁令申请，被申请人 WhatsApp/Meta/Facebook Israel，数十起投诉，开启深入审查，依据竞争法 50A，法庭未裁定）；官网 /blog 仍无帖、sitemap 仍 6 个 URL，Ctech 原文未更新；Times of India 等 App 复述稿不收；12-14 封堵生效与法庭裁定下轮重点复查）；2026-12-13（10:16 轮次：新收 1 篇媒体 ★（Ctech 12-13 以色列竞争管理局拟申请临时禁令、阻止 Meta 12-14 把 Instinct 移出 WhatsApp，申请预计生效前提交、法院未裁定）；官网仍 12-11 改版版，/blog 仍无帖，sitemap 仍 6 个 URL；12-12 至 12-13 App/WhatsApp 复述一批（Inc42、Adgully、Notebookcheck、Seeking Alpha 等）无新事实不收，monid.ai、Olivia Moore、kblip、Reddit 25 天、Refractal/Avanti 均无新进展）；2026-12-12（22:16 轮次：本轮无新资料；官网仍 12-11 改版版，博客仍无帖，sitemap 仍 6 个 URL；12-10 App/WhatsApp 事件复述一批无新事实不收，monid.ai 等待复查线索无新可靠报道）；2026-12-12（10:16 轮次：新收 1 篇社区 ★（Haroon K.M 六周 WhatsApp 长测，印度用户、审批与钓鱼邮件处置、渠道关闭分析）；官网与上轮改版存档一致，隐私政策 12-01 修订为法律文档不收）；2026-12-11（22:16 轮次：本轮无新资料；PYMNTS 等 WhatsApp 移除同事件复述不收，官网 sitemap 无新增）；2026-12-11（10:16 轮次：无新收，原文更新 1 处、补注 2 处——官网首页整体改版覆盖存档（首次提 App、Signal/Telegram/RCS、隐私与连接器三节，旧译文删除待重译，skill 背景「没有独立 App」表述已过时）；TechCrunch 12-11 App 稿与已收 Engadget/Bloomberg 同事件、补入 Engadget 页 altUrls（另引 Sensor Tower Muse 下载超 3500 万、日活 690 万，提 Twin 30 天期限与英国 CMA）；Bloomberg 节选页补注 TC 转述 20%–30% 分成；MacRumors、CNBC TV18 等复述均不收；/blog 仍 No posts yet；monid.ai、Olivia Moore、kblip 等待定事项不变）；2026-12-10（22:16 轮次：新收 3 篇均 ★——媒体 2 篇（Bloomberg 12-10 独立 App 与 Fandango、收入分成，付费墙全文未取到、节选存档 Techmeme 摘录原文开头，20%–30% 只见 Techmeme 标题转述已注明；Engadget 12-10 Meta 12-14 起限制 WhatsApp、仅欧洲/巴西/土耳其保留，Meta 发言人回应通用 AI 助理不得用 WhatsApp Business API）、社区 1 篇（Sources Alex Heath 访 Noah Shinn 12-10，订阅墙只取开头节选，数百万活跃用户、App 补充原生消息、意图市场说法据节目摘要注明）；已收 Android Authority 页补 TechCrunch 与 The Verge 同公告地址入 altUrls；官网首页仍未提 App、/blog 仍无帖；背景「没有独立 App」表述已过时；Olivia Moore X 帖、monid.ai 仍待 Sky 决定）；2026-12-10（10:16 轮次：新收 1 篇——媒体 1 篇（Android Authority 12-10 Instinct 经 RCS for Business 进入 Google Messages ★，12-09 Shinn 宣布与 Google 合作、美国上线、全球即将推出，工作区 Contact Instinct 同时列 WhatsApp、Telegram、Signal）；LinkedIn 公司页无新帖，最新仍为 11-18 Plaid 帖，关注者约 33,224（12-09 10:16 轮次时约 33,089），DoorDash 与 Google 合作均未见 LinkedIn 帖；官网首页无变化（仍为「Text Instinct」入口），/blog 仍「No posts yet」；TechCrunch 标签页本轮直接下载被 Cloudflare 拦截、未取得，检索未见 12-07 DoorDash 文之后的新 TC 稿；Verge、WIRED 12 月 sitemap grep instinct 均为 0 条（Verge 12-10 Google Messages 短讯未进 sitemap，未另收）；dev.to 隐性代价文 JSON-LD 修改日仍为 2026-11-26；bestpersonalagents 12-09 更新的短信助手榜单与 brightcoding 12-09 五产品对照留给 industry；Emiliano Moretti WhatsApp 使用短文（11-30 发、12-09 更新）内容单薄不收；Olivia Moore 11-27 X 帖与 monid.ai 两事仍只据 X 帖，待 Sky 决定；kblip Reddit 原帖仍未找到；Reddit 25 天实测仍取不到全文；未见官方对 Refractal、Avanti 事件的回应）；2026-12-09（22:16 轮次：新收 2 篇——社区 2 篇（PersonalAgentBench 10-27 Instinct 拆解，漏网补收，工具 43 家族/571 动作自称、作者清点 39 家族/569 动作，E2B Firecracker 微型虚拟机，记忆三处，审批卡三选项绑定确切文本；AssistantAnalysis 09-23 基准聚焦，漏网补收，abench 9 月 19 日 49 次运行、33 次计分、79.3 分、95% CI 65–94、六款中排第 4、中位回复 78 秒；页首注明 Spotlights 为已发布数据的编辑摘要，非独立评估；取文：AssistantAnalysis 为 JavaScript 渲染单页应用，直接下载拿不到正文、Wayback 无快照，经页面文本抓取存档）；monid.ai 无实证说法是否跟进核实仍待 Sky 决定）；2026-12-09（10:16 轮次：新收 1 篇——媒体 1 篇（ET Now 12-08 Jefferies 印度实测 ★）；TechCrunch 标签最新仍为 12-07 DoorDash 文（已收），其余结果均为该文改写（gadgetreview、digitalinfluence、mezha、ainu.se、aidirectory、dev.to 等）；LinkedIn 公司页无新帖，最新仍为 11-18 Plaid 帖，关注者约 33,089（12-08 22:16 轮次时约 33,002），DoorDash 合作未见 LinkedIn 帖；官网首页抽取文字与 11-28 存档完全一致，/blog 仍「No posts yet」；Verge、WIRED 12 月 sitemap 无新文；dev.to 隐性代价文 JSON-LD 修改日仍为 2026-11-26；Olivia Moore 11-27 X 帖与 monid.ai 两事仍只据 X 帖，待 Sky 决定；kblip Reddit 原帖仍未找到；Reddit 25 天实测仍取不到全文；未见官方对 Refractal、Avanti 事件的回应）；2026-12-08（22:16 轮次：本轮无新资料；TechCrunch 12-07 Instinct×DoorDash 合作已于 12-07 轮次收过（★），其余结果均为该文改写（adgully、gptonline、tokenpost、unite.ai、webvisiblity、dataist、newsfilter、askabout.si、i10x.ai 等）；LinkedIn 公司页无新帖，最新仍为 11-18 Plaid 帖，关注者约 33,002（12-06 22:16 轮次时约 32,598），DoorDash 合作未见 LinkedIn 帖；官网首页抽取文字与 11-28 存档完全一致，/blog 仍「No posts yet」；TechCrunch 标签最新仍为 12-07 DoorDash 文（已收）；Verge、WIRED 12 月 sitemap 无新文；dev.to 隐性代价文 JSON-LD 修改日仍为 2026-11-26；PersonalAgentEval 榜单（benchmarkalmanac 转载，Instinct 60.5% 居首）为多产品基准，留给 industry；Olivia Moore 11-27 X 帖仍只有 i10x.ai 与 agihunt 聚合报道，暂不收；monid.ai 两事仍只据 X 帖，待 Sky 决定；kblip Reddit 原帖仍未找到；Reddit 25 天实测仍取不到全文；未见官方对 Refractal、Avanti 事件的回应）；2026-12-08（10:16 轮次：本轮无新资料；TechCrunch 12-07 Instinct×DoorDash 合作已于 12-07 轮次收过（★），其余结果均为该文改写）；2026-12-07（22:16 轮次：新收 1 篇——媒体 1 篇（TechCrunch 12-07 Instinct 与 DoorDash 合作 ★）；官网首页与 /blog 无变化；monid.ai 两事仍只据 X 帖，待 Sky 决定；kblip Reddit 原帖仍未找到；Reddit 25 天实测仍取不到全文）；2026-12-07（10:16 轮次：本轮无新资料；官网首页与 11-28 存档一致；12-02 David Senra 采访的各路转述（astanahub、finance.biggo、realalpha、reducer.xgoose）均已判不收；monid.ai 两项仍只有 X 帖，待 Sky 决定是否跟进核实）；2026-12-06（22:16 轮次：本轮无新资料；LinkedIn 公司页无新帖，最新仍为 11-18 Plaid 帖（「2w Edited」），关注者约 32,598（12-06 10:16 轮次时约 32,497）；官网首页抽取文字与 11-28 存档完全一致，/blog 仍「No posts yet」；TechCrunch 标签最新仍为 11-21 短信合集（已在 industry）；Verge、WIRED 12 月 sitemap 无新文；dev.to 隐性代价文 JSON-LD 修改日仍为 2026-11-26；Forbes 2027 美国 30 Under 30（AI 类，11-30 起公布）入选 Noah Shinn，榜单简介仅为融资历程复述、无产品新信息，不收；tzedek.me 解说文 12-06 更新戳疑似刷新、内容仍引 8-26 条款修订，不收；wireisrael 12-02、dujian 12-04 早报均为已收 Senra 访谈的衍生/摘要，不另收；Senra 访谈衍生又添 successtitan 身家推测文、layer3labs 与 holyprofweb 创始人小传，均不另收；Primitive Labs 同名企业级行为模拟产品「Instinct」12-01 登陆 AWS Marketplace，与本产品无关、非候选；Top5Apps Instinct 单品页留给 industry；eesel、cellcog、minds-at-work、horusvalley 案头解说/评测均不收；Olivia Moore 11-27 X 帖仍只有聚合报道，暂不收；monid.ai 两事仍只据 X 帖、无可靠媒体报道，暂不收，仍待 Sky 决定是否跟进核实；kblip Reddit 原帖仍未找到；Reddit 25 天实测仍取不到可信全文；未见官方对 Refractal、Avanti 事件的回应）；2026-12-06（10:16 轮次：本轮无新收；官网首页与 11-28 存档比对无实质变化（仍为「Text Instinct」入口），/blog 仍「No posts yet」；LinkedIn 公司页无新帖，最新仍为 11-18 Plaid 帖（「2w Edited」），关注者约 32,497（12-05 10:16 轮次时约 32,364）；TechCrunch 标签最新仍为 11-21 短信合集（已在 industry）；Verge、WIRED 12 月 sitemap 无新文；dev.to 隐性代价文 JSON-LD 修改日仍为 2026-11-26；Zocdoc 12-03 宣布 Muse 直连订诊（The Verge 12-03）为多产品稿、Instinct 仅顺带提及，留给 industry；Top5Apps Instinct 单品页标 Dec 2026 更新，与 industry 已收的五款横评 12-04 版疑似同源，留给 industry 核对；xavixai 阿语 Instinct vs My Hyv 17 任务对照（12-03）留给 industry，My Hyv 为新名字；Greg Isenberg YouTube 实测视频与德语一周实测视频均无文字稿，不收；cellcog 解说文 12-02 更新版仍为案头整理，不收；evermx 隐私稿仍为 8 月 TC 文的 AI 摘要，不收；Medium「Best Proactive AI」12-04 版仍为多产品榜单、不收；siftwire 解说文仍不收，其提及的 9-21 静默事件为单方说法、无可靠来源佐证；Olivia Moore 11-27 X 帖仍只有 i10x.ai、techtwitter、agihunt 聚合报道，暂不收；monid.ai 两事仍只据 X 帖、无可靠媒体报道，暂不收，仍待 Sky 决定是否跟进核实；kblip Reddit 原帖仍未找到；Reddit 25 天实测仍取不到可信全文；未见官方对 Refractal、Avanti 事件的回应）；2026-12-05（22:16 轮次：本轮无新收；官网首页与 11-28 存档比对无实质变化，/blog 仍「No posts yet」；TechCrunch 标签最新仍为 11-21 短信合集；Verge、WIRED 12 月 sitemap 无新文；dev.to 隐性代价文 JSON-LD 修改日仍为 2026-11-26；LinkedIn 公司页快照滞后约 10 天未取得新鲜数据（快照内最新仍为 11-18 Plaid 帖，关注者数无法更新）；monid.ai 两事是否跟进核实，待 Sky 决定）；2026-12-05（10:16 轮次：本轮无新资料；LinkedIn 公司页无新帖，最新仍为 11-18 Plaid 帖，关注者约 32,364（12-04 22:16 轮次时约 32,286）；官网首页与 11-28 存档比对无实质变化，/blog 仍「No posts yet」；TechCrunch 标签最新仍为 11-21 短信合集（已在 industry）；Verge、WIRED 12 月 sitemap 无新文；dev.to 隐性代价文 JSON-LD 修改日仍为 11-26；Senra 访谈衍生又添 finance.biggo 韩文编译（12-03）、reducer.xgoose 与 realalpha 的 AI 摘要及 murmurcast、ulisten 播客摘要，均不另收；KED Global 12-04 Pickle 一文附带的 Naver 投资 Instinct 短讯实为 10-20 旧闻边栏，融资快讯、窗口外，不收；Medium「Best Proactive AI」（Ethan Vale，12-04）多产品榜单、无一手实测，不收；evermx 隐私稿为 8 月 TC 文的 AI 摘要，nabamart 争议文为 AI 生成聚合、个别说法存疑，均不收；layer3labs 与 eesel 替代品对照为 SEO 案头整理，不收；higoodie 品牌优化指南（11-11）为厂商营销文、窗口外，不收；FullStory「A Tale of Three Agents」（Muse/Duet/Instinct 三产品 20 余任务对照）留给 industry；Profound Personal Agent Experience（12-03）、sanbi.ai 与 geroundtable 黑五数据稿、Hindustan Times 多产品稿（约 10-21）均留给 industry；KED 12-04 文主角 Pickle 为韩国 AI 智能体新名字，列入报告候选观察；Olivia Moore 11-27 X 帖仍只有 i10x.ai 聚合报道，暂不收；monid.ai 感恩节主动推送与断开银行后仍收消息两事仍只据 X 帖、无可靠媒体报道，暂不收，仍待 Sky 决定是否跟进核实；kblip Reddit 原帖仍未找到；Reddit 25 天实测仍取不到可信全文；未见官方对 Refractal、Avanti 事件的回应）；2026-12-04（22:16 轮次：新收 1 篇——媒体 1 篇（ANTI/HYPE 巴西 WhatsApp 实测，12-04，编辑部以巴西号码实测确认巴西可用，邀请为多人共用链接、有效期至 2027 年 11 月，12 月 1 日隐私政策未提巴西与 LGPD，另提及未上架的手机应用迹象）；LinkedIn 公司页无新帖，最新仍为 11-18 Plaid 帖（关注者约 32,286）；官网首页与 11-28 存档比对无实质变化，/blog 仍「No posts yet」；TechCrunch 标签最新仍为 11-21 短信合集（已在 industry）；Verge、WIRED 12 月 sitemap 无新文；dev.to 隐性代价文 JSON-LD 修改日仍为 11-26，正文与存档比对仅抽取残留差异；winzheng.com「I Think I Found an AI Agent Worth the Risk」为已收 WIRED 9-24 实测文的作者转载（9-25 发布，12-05 修改戳为站点更新），不另收；Reddit 25 天实测原帖（r/AI_Agents，1wak4is）取不到可信全文——原站 403、old.reddit 返回落地页、Wayback 快照无法访问，仅有无署名无日期的 bittide 镜像，暂不收；siftwire、cellcog、tooldirectory 案头解说/目录站不收；eurisko、rankagents 案头综述不收（后者自承未建账号实测）；Medium「Best Proactive AI」多产品榜单文不收；Olivia Moore 11-27 X 帖仍只有 i10x.ai 聚合报道，暂不收；monid.ai 感恩节主动推送与断开银行后仍收消息两事仍只据 X 帖、无可靠媒体报道，暂不收，见判断记录；Forbes Korea「Agentic 20」（12-02，Instinct 入选）与 Zocdoc 各复述稿留给 industry / 已判过；kblip Reddit 原帖仍未找到；未见官方对 Refractal、Avanti 事件的回应）；2026-12-04（10:16 轮次：本轮无新资料；LinkedIn 公司页无新帖，最新仍为 11-18 Plaid 帖，关注者 32,177（12-03 为 32,057）；官网首页与 11-28 存档比对无实质变化，/blog 仍「No posts yet」；TechCrunch 标签最新仍为 11-21 短信合集（已在 industry）；Verge、WIRED 12 月 sitemap 无新文；dev.to 隐性代价文 JSON-LD 修改日仍为 11-26，正文无实质变化，页面 12-04 更新戳为渲染时间；Senra 访谈 12-02 已收，其 wqu.guru 中文版与 astanahub、finance.biggo 编译均为衍生，不另收；siftwire、cellcog、tooldirectory 案头解说/目录站不收；Olivia Moore 11-27 X 帖仍只有 i10x.ai 聚合报道，暂不收；monid.ai 感恩节主动推送与断开银行后仍收消息两事仍只据 X 帖、无可靠媒体报道，暂不收，见判断记录；kblip Reddit 原帖仍未找到（本轮直接打开 kblip 汇总页核对，仍为聚合摘要、未给出原帖链接与各产品结果）；未见官方对 Refractal、Avanti 事件的回应）；2026-12-03（22:16 轮次：本轮无新资料；LinkedIn 公司页新查无新帖（最新仍为 11-18 Plaid 帖，关注者 32,057），Plaid 帖与已收 Plaid 博客同内容、不另收；官网首页与 11-28 存档一致，/blog 仍「No posts yet」；TechCrunch 标签最新仍为 11-21 短信合集（已在 industry）；Verge、WIRED 12 月 sitemap 无新文；dev.to 隐性代价文 JSON-LD 修改日仍为 11-26；Olivia Moore 11-27 X 帖仍只有 i10x.ai 聚合报道，暂不收；kblip Reddit 原帖仍未找到；monid.ai 指南新提感恩节主动推送黑五消息争议与一名用户称断开银行后仍收到相关消息，均据 X 帖、无可靠媒体报道，暂不收，见判断记录；AIVO 黑五实测留给 industry（10:16 轮次已提）；未见官方对 Refractal、Avanti 事件的回应）；2026-12-03（10:16 轮次：新收 3 篇——官方 3 篇（Shopify 合作 9-28 ★、群聊全面开放 10-27、OpenTable 合作 10-30，均为 Instinct LinkedIn 公司页官方帖子漏网补收）；官网首页与 11-28 存档比对无变化，/blog 仍「No posts yet」；TechCrunch 标签最新仍为 11-21 短信合集（已在 industry）；Verge、WIRED 12 月 sitemap 无新文；dev.to 隐性代价文 JSON-LD 修改日仍为 11-26，无实质变化；Olivia Moore 11-27 X 帖仍只有 i10x.ai 聚合报道，暂不收；kblip Reddit 原帖仍未找到）；2026-12-02（22:16 轮次：本轮无新资料；kblip Reddit 原帖仍未找到，Medium 六任务对比文仍无法取回）；2026-12-02（10:16 轮次：新收 2 篇——社区 1 篇（Supermemory 记忆拆解，9-20，窗口外补收）、媒体 1 篇（David Senra Noah Shinn 访谈，12-02，创始人长访谈、完整文字稿）；Supermemory 页当时只存了 original.md 与封面图，22:16 轮次补写 index.md 后提交）；2026-12-01（22:16 轮次：无新资料；官网首页与 11-05 收录版比对无变化，/blog 仍「No posts yet」；TechCrunch 标签最新仍为 11-21 短信合集（已在 industry）；Verge、WIRED 12 月 sitemap 无新文；dev.to 隐性代价文与 11-28 存档比对无实质变化；未见官方对 Refractal、Avanti 事件的回应；Olivia Moore 11-27 X 帖仍只有 i10x.ai 聚合报道，暂不收；Atlantic 假日购物稿、Quartz 假日购物稿与 PlaceBench 六智能体基准属多产品，留给 industry）；2026-12-01（10:16 轮次：无新资料；官网 /blog 仍「No posts yet」；TechCrunch 标签最新仍为 11-21 短信合集（已在 industry）；Verge、WIRED 12 月 sitemap 无新文；未见官方对 Refractal、Avanti 事件的回应；Olivia Moore 11-27 X 帖仍只有聚合报道，暂不收）；2026-11-30（22:16 轮次：窗口内无新收；补收漏网一手实测 3 篇——Gadgets Now 茂宜岛实测 9-27 ★（原站 Akamai 拒访，Wayback 快照转载全文）、britbrief 伦敦订位实测 11-17、AI by Aakash 一周实测 9-18；官方无更新（官网 /blog 仍为 No posts yet））；2026-11-30（10:16 轮次：新收 1 篇——Women + AI Club Kylee Hayden 30 天实测（11-05，社区）；官网首页与 11-05 收录版比对无变化，/blog 仍「No posts yet」；TechCrunch 标签最新仍为 11-21 短信合集（已在 industry）；Verge、WIRED 11 月 sitemap 无新文；dev.to 隐性代价文页面元数据 11-30 有更新戳但 JSON-LD 修改日仍为 11-26，正文与 11-28 存档比对无实质变化；未见官方对 Refractal、Avanti 事件的回应；Olivia Moore 11-27 X 帖仍只有 i10x.ai 聚合报道，暂不收）；2026-11-29（22:16 轮次：无新资料；官网首页与 11-05 收录版比对无变化，/blog 仍「No posts yet」；TechCrunch 标签最新仍为 11-21 短信合集（已在 industry）；Verge、WIRED 11 月 sitemap 无新文；未见官方对 Refractal、Avanti 事件的回应；getleadwave 公司档案、Instagram/YouTube 造势短视频均不收）；2026-11-29（10:16 轮次：新收 2 篇 ★ 2 篇——Greg Taieb 75 天长测（11-04，★）、CNN Resy 订餐封号报道（09-23，★，9 月漏网补收）；dev.to 隐性代价文 11-26 更新已在 11-28 轮收录，无需改动；官网首页与博客无变化；未见官方对 Refractal、Avanti 事件的回应）；2026-11-28（22:16 轮次：补收 5 篇 ★ 3 篇——Refractal 安全实测（11-10，★）、Gérouville-Farrell Avanti 密码重置事故（11-09，★）、dev.to 隐性代价条款对照（11-24，★）、BusinessNext 中文实测（10-02）、quidproquo 条款对照（11-20）；均为此前漏网；未见官方回应）；2026-11-28（10:16 轮次：无新资料；TechCrunch 标签最新仍为 11-21 短信合集（已在 industry 更新），Verge 10/11 月 sitemap 无新文，官网博客仍无帖子）；2026-11-28（美东；增量：媒体 3 篇——TechCrunch 专属邮箱（09-09）、Instinct Selections 商品推荐（09-30）、The Verge Allison Johnson 上手实测（10-09），都是此前检索漏掉的；官网首页原文更新（入口改为「Text Instinct」）；补查 11 月：合作方公告 2 篇——Zocdoc 预约挂号合作新闻稿（10-29，Wayback 快照）、Plaid 金融账户连接博客（11-18））；2026-11-10（增量：补收媒体 1 篇——TechCrunch 群聊上线（10-05）；社区 1 篇——Z Finance 的 Noah Shinn 访谈中文整理（09-30），两篇都是第一轮检索漏掉的）；2026-11-05（美东；第一轮：官方 1 篇、媒体 5 篇） |
| 实测材料 | 没有：旧笔记 learning-ai-agent 没有 Instinct 目录 |

## 背景

- 旧金山初创公司，正式名称 Spear Street Technology, Inc.；创始人兼 CEO Noah Shinn，前 Sierra 研究科学家（Reflexion 论文第一作者、τ-bench 合著者）。
- 产品没有独立 App：用户通过短信、iMessage、WhatsApp 或电话交互，网页工作区在 `app.instinct.com`；智能体使用自己的虚拟手机和电脑执行任务。
- 2026-09 起陆续宣布的功能：专属邮箱（09-08，`mail.instinct.com` 领取）、Instinct Selections 人工策展的商品推荐（09-29 前后，引起部分用户反感）、电话礼宾（Concierge，09-16 前后）、Instinct-to-Instinct 信任网络与 iMessage 位置共享（09-28 C 轮公告）、群聊（10-05 早期访问，10-27 起对所有 iMessage 用户开放，据二手报道）。这些公告多发在 X 上，原帖取不到时以可靠媒体的转述为准。
- 合作接入：Stripe 支付（2026-08）、1Password 登录（2026-09）、Zocdoc 预约挂号（10-29 公告，经 Zocdoc 的 MCP server；Instinct 方署名为首席商务官 Ben Schwerin）、Plaid 只读金融账户（11-18）。
- 2026-11-01 WhatsApp 渠道中断约半天，Noah Shinn 11-02 解释为己方配置错误导致向某服务商的付款中断；只见到聚合站报道（analyticsinsight、newsbytes、officechai、theoutpost 等），未收。

## 收录范围

- 收：Instinct 的官方页面与公告、专门写 Instinct 的报道和实测、创始人的访谈（有文字稿或节目页文字时）。
- 法律文档（`/privacy-policy`、`/terms`）按 tracking.md 不收；报道中引用的条款内容照常保留。
- 只报融资数字的快讯不收；C 轮公告原文取不到，暂以 SiliconANGLE 的转述为准（它保留了公告中的产品信息）。
- 中文资料多为编译和评论（见判断记录），没有一手实测时不收。

## 官方渠道

| 渠道 | 地址 | 内容 | 抓取方法 |
| --- | --- | --- | --- |
| 官网 | `instinct.com`（早期为 `instinct.co`） | 首页一段介绍 | 直接下载，首页文字在静态 HTML 中；`/blog`、`/faq` 返回空的应用壳，`sitemap.xml` 只有首页，`docs.`、`help.` 子域不存在（2026-11-05）。2026-11-28：sitemap 增加 `/blog`（「No posts yet」）、`/status`（脚本渲染，静态 HTML 只有「Checking Instinct's status…」）、`/acceptable-use-policy`（法律文档，不收）；以后先看 `/blog` 有没有文章。首页比对时，新抽取结果的一级标题带粗体、示例旁有图标，与存档写法不同，不算实质变化 |
| Business Wire | `businesswire.com/news/home/20260928153437/en/...`（C 轮公告） | 融资与新功能 | businesswire.com 返回 403；北欧分发平台（via.tt.se 等）站内检索不可用，Wayback 查询当时返回 429，以后再试 |
| X | 公司与 Noah Shinn（@noahrshinn）的帖子 | 功能公告 | 不能直接抓取；只在可靠媒体转述或嵌入时引用 |
| 合作方公告 | Plaid 博客 `plaid.com/blog/`、Zocdoc 新闻室 `zocdoc.com/about/news/` 等 | 接入合作的一手公告，常带合作方披露的使用数据 | 按第三方公司博客的先例（Sierra、DataDome）放 `community/`。Plaid 可直接下载；Zocdoc 原站返回 403，用 Wayback 快照（转载全文） |
| 播客 | Colossus「Invest Like the Best」第 493 期 `colossus.com/episode/instinct-the-personal-agent/` | 创始人长访谈 | 节目页可直接下载；完整文字稿需要登录，只公开开头一段，按节目页文字收（节选）。Colossus 的节目地址可从 `colossus.com/podcast_episode-sitemap*.xml` 查 |

## 媒体与社区检索

- 英文检索词：`Instinct AI agent`、`Instinct Noah Shinn`、`Instinct personal assistant iMessage`
- **11 月以后 Instinct 自己几乎不发公告，新动态多由合作方发布**：检索要加 `Instinct partnership`、`Instinct Plaid`、`Instinct Zocdoc` 这类词，并看行业媒体（医疗的 Fierce Healthcare、HLTH，金融的 PYMNTS、FF News）。2026-11-28 第一遍只按产品名检索，漏掉了 Zocdoc 和 Plaid 两篇，用户追问后补查才找到。
- 「Instinct」是常见词，检索时要带 AI、agent 或 Noah Shinn。
- **TechCrunch 标签 RSS** `techcrunch.com/tag/instinct/feed/` 一次列出全部 Instinct 稿件的标题与日期（2026-11-28 用它发现了两篇漏收；尾部混有 2008–2009 年同名手机的旧稿，忽略）。
- The Verge 月度 sitemap `theverge.com/sitemaps/entries/<年>/<月>` 可直接下载，`grep instinct` 找稿件地址。
- WIRED 文章地址可从月度 sitemap 查：`wired.com/sitemap-<年>-<月>.xml`，`grep instinct` 或标题关键词。
- 检索结果中大量是 SEO 与聚合站（eesel、vellum、usecarly、layer3labs、aisuperior、andrew.ooo、runtimewire、letsdatascience、aiweekly 等），不收。

## 媒体与社区的判断记录

已收的不再列出。

| 资料 | 判断 |
| --- | --- |
| WSJ「The latest viral AI assistant rocketing across Silicon Valley」（2026-08） | 暂不收：付费墙；TechCrunch 已转述其中 Instinct 的回应 |
| Business Insider 对 Noah Shinn 的人物报道、The Information 的融资报道 | 暂不收：付费墙 |
| Fortune「Noah Shinn Instinct…」（2026-09-30，转述播客：年交易额接近 10 亿美元、旅行占约一半） | 暂不收：返回 403；播客节目页已收 |
| SiliconANGLE「Instinct reportedly raising $250M」（Maria Deutscher，08-27） | 不收：融资快讯，转述 WSJ |
| t3n「KI-Agent mit Kreditkarte」（Marvin Fuhrmann，09-20，德文） | 不收：两分钟短文，转述测试者在 X 上的说法 |
| WIRED「Uncanny Valley」播客（含 Instinct 一段） | 不收：多话题节目，Instinct 部分已有 Zoë Schiffer 的文字稿件 |
| 人人都是产品经理「Instinct，硅谷突然爆火的 AI 私人助理」（09-04）、新浪/澎湃「00后做的Instinct，凭什么33天估值破百亿」（10-11）、虎嗅（10-10）、人人都是产品经理「当 AI 真的开始懂你」（10-02） | 不收：编译与评论，没有一手实测 |
| 凤凰网「阑夕」对 Invest Like the Best 节目的要点整理（09-30） | 不收：二手转述；节目页已收 |
| runtimewire 关于群聊、Mac 应用、专属号码的短讯 | 不收：聚合站；以后找到官方或可靠媒体的一手报道再收 |

## 已知问题

- 融资数字各家说法不一（例如 Dealroom 写 64.7 亿美元估值），以公司公告和可靠媒体为准。
- C 轮公告原文待补：取得后收为官方资料，SiliconANGLE 一篇保留。

## 2026-11-10 增量收集

12 个产品在同一会话里一次跑完（用户 2026-11-10 要求；「一个产品一个会话」的规则保留）。

| 资料 | 判断 |
| --- | --- |
| TechCrunch「Instinct brings its AI agent to group chats」（Sarah Perez，10-05） | 收：群聊功能的一手报道，含 Noah Shinn 关于授权与隔离的说明 |
| Z Finance「对话 Instinct 创始人」（人人都是产品经理，09-30） | 收：Colossus 访谈的中文整理，是能读到的最完整文字版本 |
| Skift「A Viral AI Bot Just Showed Travel What Frictionless Actually Means」（09-04） | 不收：旅游业评论，约 400 词 |
| Built In「What Is Instinct AI?」（10-21） | 不收：解说文，复述公开资料 |
| Cybernews「Instinct AI agent invites hit eBay」（09-30） | 不收：邀请码在 eBay 卖 93 至 200 多美元，其余是对隐私问题的转述 |
| the-ai-corner「Instinct Went From $2.5B to $10B in a Month」（10-09） | 不收：增长评论 |
| runtimewire 的 Mac 应用、共享文件稿，aiweekly 的 BI 人物报道转述 | 不收：聚合站 |
| App Store id6761189540（检索结果中与 Instinct 同列） | 未核实：美区 iTunes 查询为空 |

## 2026-11-28 增量收集

| 资料 | 判断 |
| --- | --- |
| TechCrunch「Viral AI assistant Instinct now has its own email address」（Sarah Perez，09-09） | 收：专属邮箱功能的一手报道，含 Shinn 的 X 帖与 1Password、Stripe 合作 |
| TechCrunch「Instinct's new product recommendations are giving some users the ick」（Sarah Perez，09-30） | 收：Instinct Selections 上线与用户反应 |
| The Verge「Instinct was the buzziest AI agent around — can it survive Muse?」（Allison Johnson，10-09） | 收：一手实测，含 Shinn 的邮件回答（免费期、无 App 的考虑） |
| TechCrunch「Viral AI agent Instinct raises $1B Series C at a $10B valuation」（Sarah Perez，09-28） | 不收：融资稿；公告里的产品信息 SiliconANGLE 一篇已有 |
| TechCrunch「Viral AI startup Instinct has raised $350M at a $2.5B valuation」（08-27） | 不收：融资快讯 |
| TechCrunch「Instinct founder said more than 50% of transactions on the platform are travel-related」（Ivan Mehta，09-29） | 不收：转述 Colossus 播客，节目页与中文整理已收 |
| TechCrunch「The ugly economics of consumer AI」（Russell Brandom，09-30） | 不收：行业评论，Instinct 只是例子之一 |
| TechCrunch「Meta and Instinct are racing to build your AI assistant. Wabi has a different idea.」（10-22） | 不收：写 Wabi |
| The Verge「Zuck accelerated Muse launch in response to Instinct.」（Thomas Ricker，10-09，短讯）、Vergecast「How much should you tell your AI agent?」（10-06） | 不收：短讯转述；多话题播客 |
| WhatsApp 中断（11-01/02）各稿 | 不收：只有聚合站 |
| every.to 多产品横评、Business Insider Japan「2610-ai-agents-muse-dot-instinct-test-review」、HackerNoon 两篇多产品比较 | 属行业综合，留给行业综合检索判断 |
| 补查：Zocdoc 新闻稿「Zocdoc Brings Seamless, Real-Time Appointment Booking to Instinct」（10-29） | 收（community）：合作方一手公告；原站 403，按 Wayback 20261116 快照收 |
| 补查：Plaid 博客「Instinct gets the full financial picture with Plaid」（Kathleen McGuirk，11-18） | 收（community）：合作方一手公告，含接入后的使用数据 |
| Fierce Healthcare「Zocdoc opens infrastructure to AI agents, launches partnership with Instinct」（11-02） | 不收：主要写 Zocdoc 向所有智能体开放，Instinct 部分复述新闻稿；Healthcare Dive、MobiHealthNews 返回 403，HLTH 是短讯 |
| PYMNTS、FF News、artiverse 等 Plaid 合作稿 | 不收：复述 Plaid 博客 |
| Instinct 使用条款 11-17 修订（据 katteb、myclaw 转述：目前免费，保留以后收费的权利） | 不收：法律文档；有可靠媒体报道条款变化时再收 |
| 新加坡 CSA 等机构关于个人 AI 智能体的提示（11-06） | 属行业综合，留给行业综合检索 |
| letsdatascience、progressiverobot、runtimewire、dapta、cellcog、hundredlabs、myclaw、eesel 等 | 不收：聚合站与 SEO 站 |

## 2026-11-29 增量收集

| 资料 | 判断 |
| --- | --- |
| Greg Taieb「I entrusted part of my daily life to an AI for 75 days」（11-04，gregtaieb.com） | 收（community，★）：75 天一手长测，约十场 padel 全程代办与多起带真实代价的失误 |
| CNN「Now AI is trying to gobble up dinner reservations」（T.M. Brown，09-23） | 收（media，★）：9 月漏网补收；Resy 订餐封号事件的一手报道，含当事人引语与 Resy 表态，另记 Jason Yeh 东京订位 200 美元取消费 |
| dev.to 隐性代价文 11-26 更新（新增「谁出钱」一节） | 已收：11-28 轮存档的 original.md 已含该节，与原站现版比对仅抽取残留差异，无需改动 |
| TechCrunch 标签最新 11-21 短信合集 | 已在 industry，不重复 |
| The Verge、WIRED 11 月 sitemap | 无新文 |
| 官网首页、/blog | 无变化（首页仍为「Text Instinct」入口，博客仍「No posts yet」） |
| 美联航 11-11 禁止未授权智能体订票（TechCrunch 11-12、USA Today 等） | 留给 industry：针对全部个人智能体，点名 Muse 与 Dots，未点名 Instinct |
| Forter「Agentic BFCM 2026」（Instinct 占订单 6%） | 留给 industry：多产品购物数据 |
| NTx Ventures Stripe Link 黑五数据（11-29） | 留给 industry：多产品支付数据 |
| Instagram 三智能体黑五购物实测视频（Jennifer Kattula McGuinness，11-24） | 留给 industry：多产品视频对比，难取全文 |
| Olivia Moore 11-27 X 帖（家庭节日购物、Trusted Connections） | 暂不收：单条 X 帖无法直接取文；唯一报道 i10x.ai 为 AI 生成聚合站；等可靠媒体报道后再收 |
| i10x.ai 家庭购物条款解读 | 不收：AI 生成聚合站 |
| ecorpit.com 条款修订分析（11-23 更新） | 不收：不知名条款解读站，非可靠媒体；条款变化等可靠媒体报道后再收（沿用 11-28 规则） |
| katteb.com Instinct 指南（事实核查 11-22） | 不收：AI 生成指南站，二手汇总；其提到的 CNN Resy 事件属实，已按 CNN 原文补收 |
| tzedek.me 解说文、top5apps.ai 榜单评测、aiassistantlist.com 繁中评测页 | 不收：二手汇总 / SEO 榜单站 / 产品目录式汇总，无一手实测 |
| thenextgentechinsider、evermx、AIReport.NET C 轮旧闻翻新 | 不收：AI 生成搬运或聚合站，复述 8–9 月旧闻，无新信息 |
| rogueagentswatch 事件索引、OECD.AI 事件条目 | 不收：二手索引/汇总，无新信息 |
| ACLSS《Who funds Instinct?》报告（11-25，阿语） | 不收：政治倡导报告，非产品资料；dev.to 已收篇已核查其主张 |
| Asharq、EgyIn、Elwatan 阿语报道（11-22） | 暂不收：未取原文；据 dev.to 转述为简短产品介绍与一般安全提醒，无一手实测 |
| Zocdoc 复述稿（digitalhealthnews、ramaonhealthcare、medspark、ravenclip、healthitanswers） | 不收：复述 10-29 新闻稿，无新信息 |
| Fierce Healthcare Zocdoc 稿、WhatsApp 中断各稿（moneycontrol、indianexpress、digit、martechai） | 已判过（11-28），不收 |

## 2026-11-30 增量收集

| 资料 | 判断 |
| --- | --- |
| Women + AI Club「I gave Instinct my credit card 30 days ago. I'm not taking it back」（Kylee Hayden，11-05，womenandaiclub.substack.com） | 收（community）：30 天一手实测，含 Esme 订餐、Oura 退货、购物审批、取消试用、双人 Instinct 协调等具体场景与对话截图；文末提示词清单在免费订阅墙后未取得，标「节选」 |
| Smash Notes 的 Colossus 访谈按问题拆分的文字稿摘录（11-06） | 不收：同一访谈已有 Colossus 节目页与 Z Finance 中文整理两篇收录，Smash Notes 为二手摘录站，40% 绑卡、80% 留存等数字 Z Finance 已有 |
| TechSifted「Instinct Review 2026」（Priya Sundaram，11-04 更新） | 不收：案头整理，无一手实测痕迹（无「I tested」、无截图），带联盟链接 |
| techwhoknows.com「Instinct can now read your bank accounts through Plaid」 | 不收：复述 Plaid 博客（已收），无新信息 |
| i10x.ai 家庭购物条款解读（11-28 更新） | 不收：AI 生成聚合站（沿用 11-29 判断）；其称 Zocdoc 订诊 11-11 上线、Plaid 一周后上线，未见可靠来源佐证 |
| Olivia Moore 11-27 X 帖（家庭节日购物、Trusted Connections） | 仍暂不收：除 i10x.ai 外仍无可靠媒体报道（沿用 11-29 判断） |
| daneeco Substack 黑五 AI 智能体工作坊回放（11-29） | 留给 industry：多产品（Instinct、Dot、Grokbot、Claude Duet、Muse）使用技巧分享，视频回放无文字稿 |
| Instagram 三智能体黑五购物实测视频（Jennifer Kattula McGuinness，11-24） | 留给 industry：多产品视频对比（沿用 11-29 判断） |
| Forter「Agentic BFCM 2026」活页（Instinct 占订单 6%） | 留给 industry：多产品购物数据，industry 轮已在跟进更新 |
| open-instinct 开源复刻项目（Maria Gorskikh，GitHub，10-03 建库，467 stars） | 不收资料：Medium 随笔只写作者认错两个 Instinct 的经过，非产品资料；开源复刻项目本身是否观察，待 Sky 决定 |
| nextbig.io 搜索趋势页、agilebrandguide.com 每日 AI 新闻 digest | 不收：趋势聚合站 / AI 生成新闻 digest，复述 Forter 数据 |
| Instagram @instiinct_official（11-30，4 粉丝） | 不收：冒名小号，转贴 AWS 新闻，与 Instinct 无关 |
| dev.to 隐性代价文 | 页面元数据 11-30 有更新戳，但 JSON-LD 修改日仍为 11-26，正文与 11-28 存档比对无实质变化，无需改动 |
| 官网首页、/blog | 无变化（首页仍为「Text Instinct」入口，博客仍「No posts yet」） |
| TechCrunch 标签最新 11-21 短信合集 | 已在 industry，不重复 |
| The Verge、WIRED 11 月 sitemap | 无新文 |
| 未见官方对 Refractal、Avanti 事件的回应 | 继续观察 |

## 2026-12-03 增量收集（10:16 轮次）

| 资料 | 判断 |
| --- | --- |
| Instinct LinkedIn「Instinct + Shopify」（2026-09-28） | 收（official，★）：购物与支付闭环的官方公告，35% 用户网购、Shop Pay 结账；此前只在二手处顺带提到，属漏网补收。帖子无单独地址，sourceUrl 填 LinkedIn 公司页，日期据多家二手转述核对 |
| Instinct LinkedIn 群聊全面开放（2026-10-27） | 收（official）：iMessage 群聊向全部用户开放的官方确认，此前 10-27 只有二手报道；与 10-05 早期访问报道合起来构成上线时间线 |
| Instinct LinkedIn「Instinct + OpenTable」（2026-10-30） | 收（official）：首家餐厅预订合作伙伴的官方公告；同日 Noah Shinn X 帖（FourWeekMBA 逐字引用）一并存档 |
| 官网首页、/blog | 无变化（首页仍为「Text Instinct」入口，博客仍「No posts yet」；首页抽取文字与 11-28 存档完全一致） |
| TechCrunch 标签最新 11-21 短信合集 | 已在 industry，不重复 |
| The Verge、WIRED 12 月 sitemap | 无新文 |
| dev.to 隐性代价文 | JSON-LD 修改日仍为 11-26，正文无实质变化，无需改动 |
| Olivia Moore 11-27 X 帖（家庭节日购物、Trusted Connections） | 仍暂不收：除 i10x.ai 外仍无可靠媒体报道（沿用 11-29 判断）；i10x.ai 更新版仍为 AI 生成聚合 |
| kblip Reddit 原帖 | 仍未找到：本轮检索 kblip 的 Reddit 摘要均为通用智能体讨论，无一篇提到 Instinct |
| Link balance（10-26，Stripe Link 余额 + 单笔限额，X 公告） | 已知、暂不收：只有 X 原帖与 fourweekmba、insights4vc（Substack）、theagentlog 等二手转述，无可靠媒体报道；等可靠媒体转述或取得原文链接后再收 |
| Shop Pay 站外结账扩展（10-28，X 公告） | 留给 industry：Shopify Fall ’26 Edition（10-28）多产品公告已在 industry 口径内 |
| 1Password 合作正式公告（10-29，X 公告，LinkedIn 转发） | 不另收：1Password 登录集成已在 TC 09-09 报道中收录，10-29 帖子无实质新信息 |
| Sierra / Decagon 原生客服对接（10-07，创始人 X 公告，据 eesel 转述）、创始人 10-31 面向商家帖子 | 已知、暂不收：只有 X 原帖与 SEO 站转述，无可靠媒体报道 |
| a16z B2A 购物实测（11-23，11,307 次运行，Grok Bot / Muse / Instinct / Dots） | 留给 industry：四产品横评，Dealroom 转述 |
| AIVO 黑五实测（11-30，Instinct vs ChatGPT Agent，30 场真实店铺购物） | 留给 industry：双产品对照 |
| dailysynapse、Expedite OpenTable 合作稿 | 留给 industry：多产品稿（Instinct + Muse），复述 10-30 公告 |
| Retail Brew Shop Pay 稿、Constellation Shopify 财报稿 | 留给 industry：多产品稿，Shopify 侧一手信息 |
| PYMNTS Plaid 稿（11-18） | 不收：复述已收的 Plaid 博客，无新信息 |
| Adweek、Built In、digitalhealthnews、worldnl Zocdoc 稿 | 不收：复述已收的 Zocdoc 新闻稿，无新信息（worldnl 为聚合站） |
| aimojo.io Instinct 评测、cellcog.ai「What Is Instinct AI?」 | 不收：SEO 评测站 / 案头整理（cellcog 已判过） |
| articlesaboutai.com 购物 / 订餐指南两篇、theagentlog Link balance 简讯 | 不收：AI 生成指南站 / 资讯聚合站；仅用作日期与引文核对 |
| minds-at-work Instinct 评测（11-13） | 不收：已判过（12-01），案头综述 |
| Top5Apps Instinct 单品页 | 留给 industry：Top5Apps 五款横评已在 industry 收录 |
| astanahub 俄文编译（12-02）、aireport.net C 轮旧闻翻新、moneycontrol WhatsApp 中断稿、techwhoknows Plaid 复述稿、alwaysdivinedesigns B 轮旧闻 | 不收：已判过或 AI 生成搬运，复述 8–9 月旧闻，无新信息 |
| 未见官方对 Refractal、Avanti 事件的回应 | 继续观察 |
| **新发现：LinkedIn 公司页是官方公告渠道** | 此前各轮只查了官网、X 与合作方博客，漏掉了 LinkedIn 公司页上的 Shopify（9-28）、群聊全面开放（10-27）、OpenTable（10-30）三篇官方帖子；以后每轮加查 linkedin.com/company/instinct-team 的 Updates |

## 2026-12-01 增量收集（22:16 轮次）

| 资料 | 判断 |
| --- | --- |
| 官网首页、/blog | 无变化（首页仍为「Text Instinct」入口，博客仍「No posts yet」） |
| TechCrunch 标签最新 11-21 短信合集 | 已在 industry，不重复 |
| The Verge、WIRED 12 月 sitemap | 无新文 |
| dev.to 隐性代价文 | 与 11-28 存档全文比对：仅抽取残留差异（作者卡片、图片链接形式、评论区尾），正文无实质变化；页面 updated 戳仍为 11-30 15:23 UTC，JSON-LD 修改日仍为 11-26，无需改动 |
| Olivia Moore 11-27 X 帖（家庭节日购物、Trusted Connections） | 仍暂不收：除 i10x.ai 外仍无可靠媒体报道（沿用 11-29 判断）；i10x.ai 11-28 更新版仍为 AI 生成聚合 |
| The Atlantic「Here Comes Santa Claude」（11 月，假日购物） | 留给 industry：多产品稿（主写 Grok Bot「Mrs. Claus」、兼写 Muse 与 Instinct）；含 Instinct 一手引语——用户 Rohit Bakshi 购 Tin Can 经历、首席商务官 Ben Schwerin 邮件称整单礼物清单代购量上升 |
| Quartz「Holiday shoppers let AI agents find gifts」（11-24，经 widthness 转载） | 留给 industry：多产品稿；含 Instinct 用户 Amando Komoda 的一次卡使用经历 |
| PlaceBench 六智能体 150 题实测（voygr-tech，11 月，a8q9.cn 转载） | 留给 industry：多产品基准（Instinct 76 分）；方法与原始数据在 GitHub 公开 |
| minds-at-work.com「Instinct AI Agent Review」（Dr. Sanju Abraham，11-13，系列第 8 篇） | 不收：案头综述，全文无一手实测痕迹（无「I tested」类表述），转述 The Verge、TechCrunch、Fortune 的已有结论 |
| techbook-magazine「New AI Instinct Operates by Invitation or Waitlist」（11-24，德文杂志英文版） | 不收：案头介绍文，复述 8–9 月旧闻，无一手实测；个别说法与已知事实不符（如 WhatsApp 接入时间） |
| explained-ai.com「What is Instinct AI and how does it work?」（标注 12-02 更新） | 不收：SEO 解说文；原站返回 403 取不到全文，且无实测痕迹 |
| astanahub.com 俄文编译「23 岁 Noah Shinn 与 14 人获 100 亿美元估值」（12-02） | 不收：自动翻译的二手复述，复述 8–9 月融资旧闻，无新信息 |
| airiskwire 事件索引 LR-2026-0813（WhatsApp 中断，11-27 发布） | 不收：AI 生成事件索引，注明「未经人工逐项核查」，依据 analyticsinsight 聚合报道；中断事件本身已判过不收 |
| theindependentai.com「AI news, 4 November 2026」 | 不收：AI 生成新闻 digest，自承「未实测」，且披露使用竞争产品 Grok Bot |
| wisevoter.com WhatsApp 中断短讯（11-02） | 不收：聚合站，复述 11-02 中断事件，无新信息 |
| inforeader.com「Black Friday Is Becoming a Battle of the Bots」（11-25） | 不收：对 Atlantic 一文的抽取式摘要，二手汇总 |
| Fambot「Fambot vs. Instinct: Which AI fits family life?」（landing.fambot.com） | 不收资料：竞品厂商自家比较页，营销性质，无一手实测；Fambot 本身为家庭场景 AI 助手，列入本轮报告候选产品，等 Sky 决定是否纳入跟踪 |
| Medium「AI Shopping Agents on Black Friday」安全指南（11 月） | 不收（instinct 口径）：通用多产品安全指南，Instinct 非主角；是否收 industry 由 industry 轮判断 |
| Zocdoc、Plaid 合作复述稿（medspark、ravenclip、digitalhealthnews、worldnl、onebn、windsordrake、agihunt、digestai） | 不收：复述 10-29 / 11-18 合作公告，无新信息（沿用 11-28 判断） |
| getleadwave.io「Instinct in 2026」公司档案 | 不收：已判过（11-29）；AI 生成公司档案站 |
| 未见官方对 Refractal、Avanti 事件的回应 | 继续观察 |

## 2026-11-29 增量收集（22:16 轮次）

| 资料 | 判断 |
| --- | --- |
| 官网首页、/blog | 无变化（首页仍为「Text Instinct」入口，博客仍「No posts yet」） |
| TechCrunch 标签最新 11-21 短信合集 | 已在 industry，不重复 |
| The Verge、WIRED 11 月 sitemap | 无新文 |
| 未见官方对 Refractal、Avanti 事件的回应 | 继续观察 |
| getleadwave.io「Instinct in 2026」公司档案 | 不收：AI 生成的公司档案站，二手汇总，无一手信息 |
| katteb.com Instinct 指南（事实核查 11-22）、aiassistantlist.com 繁中评测页 | 不收：已判过（11-29 10:16 轮次） |
| Instagram、YouTube 造势短视频（SparX、jonathan.mischke 等，11-25–29） | 不收：hype 剪辑/口播，无一手实测 |
| Olivia Moore 11-27 X 帖后续 | 仍无可靠媒体报道，暂不收（沿用 11-29 10:16 轮次判断） |
| dev.to 隐性代价文 | 11-26 更新已在 11-28 轮收录，无需改动 |

## 2026-12-03 增量收集（22:16 轮次）

| 资料 | 判断 |
| --- | --- |
| LinkedIn 公司页 | 无新帖：最新仍为 11-18 Plaid 帖（「2w Edited」，关注者 32,057，10:16 轮次时为 29,560），其下依次为 OpenTable、群聊全面开放、Shopify、1Password 转发；Plaid 帖与已收 Plaid 博客同为 11-18 合作公告、不另收 |
| 官网首页、/blog | 无变化（首页文字与 11-28 存档一致，博客仍「No posts yet」） |
| TechCrunch 标签最新 11-21 短信合集 | 已在 industry，不重复 |
| The Verge、WIRED 12 月 sitemap | 无新文 |
| dev.to 隐性代价文 | JSON-LD 修改日仍为 11-26，无实质变化 |
| Olivia Moore 11-27 X 帖（家庭节日购物、Trusted Connections） | 仍暂不收：除 i10x.ai 外仍无可靠媒体报道（沿用 11-29 判断）；techtwitter.com 仅为 X 帖聚合页 |
| monid.ai「How to Build an Always-On Personal AI Agent: The Full Guide」 | 不收：建智能体指南，Instinct 只作例子；其中新提的两件事均据 X 帖、无可靠媒体报道——感恩节（11-26）Instinct 主动推送黑五购物消息、Mark Pincus 发帖质疑「Is Instinct getting desperate?」；Alex Kehr 称已要求断开银行后仍收到相关消息。按 tracking.md 无实证说法规则暂不收，列入轮次报告供判断 |
| AIVO「When Two AI Buying Agents Shop a Live AI-Run Store」（11-30，Instinct vs ChatGPT Agent，30 场真实店铺购物） | 留给 industry：双产品对照（10:16 轮次已提） |
| astanahub 俄文编译（12-02）、finance.biggo.com 韩文编译、aireport.net C 轮旧闻翻新 | 不收：已判过或 AI 生成搬运，复述 8–9 月融资旧闻与已收的 Senra 访谈，无新信息 |
| podwire.ai Senra 访谈摘要（12-02） | 不收：已收 Senra 访谈原文的播客摘要衍生 |
| moneycontrol WhatsApp 中断稿（11-02） | 不收：已判过，窗口外 |
| minds-at-work Instinct 评测（11-13）、Top5Apps Instinct 单品页、Greg Taieb 75 天长测 | 不收（本产品口径）：前者已判过（12-01），Top5Apps 属 industry 已收的五款横评 12 月更新，Greg Taieb 已收过 |
| eesel.ai「Instinct AI review 2026」 | 不收：竞品厂商（eesel 自家 AI 队友）的案头评测，带自家产品推广 |
| notis.ai「Instinct vs Muse vs OpenAI Dots」对照 | 不收资料：自家产品 Notis 排第一的自我推广对照；Notis 本身（WhatsApp/iMessage/Telegram/Slack/邮件 + MCP 的个人助理）列入轮次报告候选产品，等 Sky 决定 |
| talkwithtech.com、geekchamp.com 三产品对照 | 不收：前者为 SEO 案头对照、无实测；后者为已收 BI Notopoulos 对照的改写 |
| kblip Reddit 原帖 | 仍未找到：本轮检索到的均为已收横评的改写与 SEO 对照，无一篇提到 Instinct 的 kblip 原帖 |
| 未见官方对 Refractal、Avanti 事件的回应 | 继续观察 |

## 2026-12-04 增量收集（10:16 轮次）

| 资料 | 判断 |
| --- | --- |
| LinkedIn 公司页 | 无新帖：最新仍为 11-18 Plaid 帖（「2w Edited」，关注者 32,177，较 12-03 的 32,057 增加 120）；其下依次为 OpenTable、群聊全面开放、Shopify、1Password 转发 |
| 官网首页、/blog | 无变化（首页抽取文字与 11-28 存档比对仅粗体与图标抽取残留差异，博客仍「No posts yet」） |
| TechCrunch 标签最新 11-21 短信合集 | 已在 industry，不重复 |
| The Verge、WIRED 12 月 sitemap | 无新文 |
| dev.to 隐性代价文 | JSON-LD 修改日仍为 11-26，正文与存档比对仅抽取残留差异（封面/作者卡片形式、图片链接形式、评论区尾），无实质变化；页面显示的 12-04 更新戳为渲染时间，不作更新 |
| David Senra Noah Shinn 访谈（12-02） | 已收（2026-12-02-david-senra-noah-shinn-interview）；wqu.guru 中文编译、astanahub 俄文编译（12-02）、finance.biggo 韩文编译（12-03）均为该访谈的衍生/转载，不另收；murmurcast、ulisten、signalcast 为播客摘要站衍生，不收 |
| siftwire「What Is Instinct AI?」（标注 12-02 更新）、cellcog 解说文 12-02 更新版、tooldirectory.ai Instinct 页 | 不收：案头解说文 / 目录站，无一手实测；cellcog 12-02 更新版只是把已收的 Plaid 合作（11-18）补进旧文 |
| Olivia Moore 11-27 X 帖（家庭节日购物、Trusted Connections） | 仍暂不收：除 i10x.ai 外仍无可靠媒体报道（沿用 11-29 判断）；i10x.ai 家庭购物条款解读仍为 AI 生成聚合 |
| monid.ai「How to Build an Always-On Personal AI Agent」 | 不收：建智能体指南，Instinct 只作例子；其中新提的两件事（感恩节 11-26 主动推送黑五购物消息、Alex Kehr 称断开银行后仍收到相关消息）仍只据 X 帖、无可靠媒体报道，按 tracking.md 无实证说法规则暂不收，仍待 Sky 决定是否跟进核实 |
| kblip Reddit 原帖 | 仍未找到：本轮直接打开 kblip 汇总页核对，仍为聚合摘要、只列 1 个来源，未给出 Reddit 原帖链接与各产品结果（4/8 通过、Instinct 是否通过未写明） |
| Goodie / NoGood 黑五实测（11-27，Muse 与 Instinct 双产品，12 家零售商、48 次尝试成交 20 次，五大零售商零成交） | 留给 industry：双产品对照；sayeric.com 为该实测的转载/时间线页 |
| Forter BFCM 活页（Instinct 近 7 天份额 10%、90 天 10%、均单 240 美元）、DataDome 黑五数据（Instinct 占结账请求 13%）、Zocdoc 12-03 宣布 Muse 直连订诊（Instinct 仅顺带提及 booking volume） | 留给 industry：多产品数据/公告 |
| kamumedya、briefs.co、dart-studio.com、finwire.io 黑五购物稿，geroundtable DataDome 稿，dyrect Substack a16z 购物实测解读 | 留给 industry：多产品稿或二手解读；i10x.ai 以外未见 Instinct 单产品新报道 |
| Prio vs Instinct 对照页（prio.sh，12-02 更新） | 不收资料：Prio 厂商自家对照页，Instinct 部分为已收资料复述；Prio 本身（创始人 chief of staff 产品，€29/月起，支持 iMessage/Telegram/Slack 等）列入轮次报告候选产品，等 Sky 决定 |
| mokhames.com Instinct 介绍（11-21 X 帖整理）、varindia 旧闻（11-28，融资数字已过时） | 不收：X 帖整理 / 旧闻翻新，无新信息 |
| 未见官方对 Refractal、Avanti 事件的回应 | 继续观察 |

## 2026-12-04 增量收集（22:16 轮次）

| 资料 | 判断 |
| --- | --- |
| ANTI/HYPE「Instinct, a IA de US$ 10 bilhões, já responde em português no WhatsApp」（Gustavo Bonato Abrão，12-04） | 收（media）：巴西媒体署名报道，编辑部以巴西号码实测确认巴西 WhatsApp 葡萄牙语可用；邀请为多人共用链接、有效期至 2027 年 11 月、当时剩 29 个名额；12 月 1 日隐私政策未提巴西与 LGPD；隐私政策提及未上架的手机应用（Face ID、Vault），公司未说明发布时间；网站声明 AI 协助起草、最终决定由人作出 |
| LinkedIn 公司页 | 无新帖：最新仍为 11-18 Plaid 帖，关注者约 32,286（10:16 轮次时为 32,177） |
| 官网首页、/blog | 无变化（首页抽取文字与 11-28 存档一致，博客仍「No posts yet」） |
| TechCrunch 标签最新 11-21 短信合集 | 已在 industry，不重复 |
| The Verge、WIRED 12 月 sitemap | 无新文 |
| dev.to 隐性代价文 | JSON-LD 修改日仍为 11-26，正文与存档比对仅抽取残留差异（封面/作者卡片形式、图片链接形式、评论区尾），无实质变化 |
| winzheng.com「I Think I Found an AI Agent Worth the Risk」（Win Zheng，9-25 发布，12-05 修改） | 不另收：已收 WIRED 9-24 实测文（2026-09-24-wired-agent-worth-the-risk）的作者个人站转载，12-05 修改戳为站点更新，非内容更新 |
| Reddit 25 天实测（r/AI_Agents，1wak4is，siftwire 引用的「最详细公开实测记录」） | 暂不收：取不到可信全文——原站 JSON 接口 403、old.reddit 返回落地页、Wayback 20260916 快照无法访问（curl 连接失败、browser.open 403）；仅有 bittide.aicompass.dev 镜像，无署名、无日期，无法核实完整度；与 kblip 原帖同类情况，继续观察 |
| siftwire「Instinct AI: Safety, Alternatives & Common Questions」（标注 12-02 更新）、cellcog、tooldirectory | 不收：案头解说文 / 目录站，无一手实测（沿用 12-04 10:16 判断） |
| eurisko.com.br Instinct 介绍、rankagents.app Instinct 评测 | 不收：案头综述，无一手实测；rankagents 自承未建账号、未执行任务 |
| Medium「Best Proactive AI」（Ethan Vale，12-04） | 不收：多产品榜单文，无一手实测 |
| Forbes Korea「Agentic 20」（12-02，Instinct 入选，14 人、约 10 亿美元年交易额） | 留给 industry：20 家公司榜单，非单产品报道 |
| Zocdoc 各复述稿（digitalhealthnews、adweek、builtin、webull、onebn、fairsonline、ravenclip、patreon 访谈） | 不收：复述已收的 10-29 Zocdoc 新闻稿，无新信息（沿用 11-28/12-03 判断）；其中 Zocdoc 12-03 宣布 Muse 直连订诊已留给 industry |
| i10x.ai 家庭购物条款解读 | 不收：AI 生成聚合站（沿用 11-29 判断） |
| Olivia Moore 11-27 X 帖（家庭节日购物、Trusted Connections） | 仍暂不收：除 i10x.ai 外仍无可靠媒体报道（沿用 11-29 判断） |
| monid.ai「How to Build an Always-On Personal AI Agent」 | 不收：建智能体指南，Instinct 只作例子；其中新提的两件事（感恩节 11-26 主动推送黑五购物消息、Alex Kehr 称断开银行后仍收到相关消息）仍只据 X 帖、无可靠媒体报道，按 tracking.md 无实证说法规则暂不收，仍待 Sky 决定是否跟进核实 |
| kblip Reddit 原帖 | 仍未找到 |
| 未见官方对 Refractal、Avanti 事件的回应 | 继续观察 |

## 2026-12-05 增量收集（10:16 轮次）

| 资料 | 判断 |
| --- | --- |
| LinkedIn 公司页 | 无新帖：最新仍为 11-18 Plaid 帖，关注者约 32,364（12-04 22:16 轮次时约 32,286）；其下依次为 OpenTable、群聊全面开放、Shopify、1Password 转发 |
| 官网首页、/blog | 无变化（首页抽取文字与 11-28 存档一致，仍为「Text Instinct」入口，博客仍「No posts yet」） |
| TechCrunch 标签最新 11-21 短信合集 | 已在 industry，不重复 |
| The Verge、WIRED 12 月 sitemap | 无新文 |
| dev.to 隐性代价文 | JSON-LD 修改日仍为 11-26，无实质变化 |
| Senra 访谈衍生：finance.biggo 韩文编译（12-03）、reducer.xgoose AI 摘要、realalpha AI 摘要、murmurcast 与 ulisten 播客摘要 | 不另收：均为已收 Senra 访谈（12-02）的衍生/摘要（沿用 12-04 判断） |
| KED Global 12-04 Pickle 一文附带的「Naver 投资 Instinct」短讯 | 不收：实为 10-20 旧闻的边栏链接（配图为 10-20 图），融资快讯、窗口外；12-04 主文写韩国智能体 Pickle |
| Medium「Best Proactive AI」（Ethan Vale，12-04） | 不收：多产品榜单文，无一手实测（同名榜单 12-04 22:16 轮次已判过） |
| evermx「Testers Praise Instinct AI Agent but Flag Privacy Risks」 | 不收：8 月 TC 隐私文的 AI 生成摘要，无新信息 |
| nabamart「AI agent 'Instinct' sparks controversy but where is the truth?」（12-02） | 不收：AI 生成聚合，个别说法存疑（如称可在 WhatsApp 内生成视频），无一手实测 |
| layer3labs 替代品对照、eesel 替代品文 | 不收：SEO 案头整理，无一手实测（eesel 已判过） |
| higoodie「Instinct AI Optimization」（Goodie，11-11） | 不收：厂商营销指南（教品牌如何被 Instinct 选中），窗口外，无一手实测 |
| FullStory「A Tale of Three Agents」（Logan Thomas，Muse/Duet/Instinct，20 余任务对照，Fullcapture 行为指纹） | 留给 industry：三产品对照；页面未标发布日期（提及感恩节任务与 11-13 Poppy 1.0，约为 11 月底至 12 月初） |
| Profound Personal Agent Experience（12-03，GlobeNewswire 通稿，Muse/Instinct/Grok Bot 检测） | 留给 industry：多产品工具发布 |
| sanbi.ai 黑五数据稿、geroundtable DataDome 稿、Hindustan Times 多产品稿（约 10-21，Economist 文转载） | 留给 industry：多产品数据/综述 |
| Pickle（韩国 AI 智能体，KED Global 12-04 主文） | Sky 2027-01-01 定：先列为候选，不建目录 |
| Olivia Moore 11-27 X 帖（家庭节日购物、Trusted Connections） | 仍暂不收：除 i10x.ai 外仍无可靠媒体报道（沿用 11-29 判断） |
| monid.ai「How to Build an Always-On Personal AI Agent」 | 不收：建智能体指南，Instinct 只作例子；其中新提的两件事（感恩节 11-26 主动推送黑五购物消息、Alex Kehr 称断开银行后仍收到相关消息）仍只据 X 帖、无可靠媒体报道，按 tracking.md 无实证说法规则暂不收，仍待 Sky 决定是否跟进核实；本轮未擅自跟进核实 |
| kblip Reddit 原帖 | 仍未找到：本轮检索到的均为替代品对照与 SEO 文，无 kblip 原帖 |
| Reddit 25 天实测（r/AI_Agents，1wak4is） | 仍取不到可信全文（沿用 12-04 22:16 判断） |
| 未见官方对 Refractal、Avanti 事件的回应 | 继续观察 |

## 2026-12-06 增量收集（10:16 轮次）

| 资料 | 判断 |
| --- | --- |
| LinkedIn 公司页 | 无新帖：最新仍为 11-18 Plaid 帖（「2w Edited」），关注者约 32,497（12-05 10:16 轮次时约 32,364）；其下依次为 OpenTable、群聊全面开放、Shopify、1Password 转发 |
| 官网首页、/blog | 无变化（首页抽取文字与 11-28 存档一致，仍为「Text Instinct」入口，博客仍「No posts yet」） |
| TechCrunch 标签最新 11-21 短信合集 | 已在 industry，不重复 |
| The Verge、WIRED 12 月 sitemap | 无新文 |
| dev.to 隐性代价文 | JSON-LD 修改日仍为 2026-11-26，无实质变化 |
| Zocdoc 12-03 宣布 Muse 直连订诊（The Verge 12-03，另有 superintelligencenews、23daily.ai、ai-digest-1.com 等转述与 realalpha 访谈摘要） | 留给 industry：多产品稿；主角为 Muse，Instinct 仅顺带提及（Kharraz 称多家智能体在订诊、用量约每 12 天翻倍）；Zocdoc 12-03 通稿本身亦以 Muse 为主角 |
| Top5Apps Instinct 单品页（标 Dec 2026 更新，4.5/5） | 留给 industry：与 industry 已收的五款横评 12-04 版疑似同源（同站、同口径、同批数据）；单品页是否含 12-04 版之外的新内容未单独核对，由 industry 轮次核对 |
| xavixai「Instinct vs My Hyv」（阿语，12-03，17 任务 + NEXUS-47 挑战对照） | 留给 industry：双产品对照；自陈结果以智能体自报 PASS/PARTIAL 为准、Instinct 末项交付记录自相矛盾，可信度存疑；My Hyv（Hyv）为新名字，列入轮次报告候选观察 |
| Greg Isenberg YouTube「Instinct AI is For Real」（Remy 实测聊天记录：哥本哈根理发、订餐、巴厘岛签证等） | 不收：视频无官方文字稿，按音视频规则不收（famelifter 仅为该视频的解析页） |
| 德语 YouTube「1 Woche mit dem gehypten KI Assistenten Instinct」（一周实测，REWE 购物、包裹追踪、客服邮件） | 不收：视频无文字稿，按音视频规则不收 |
| cellcog.ai「What Is Instinct AI?」（标注 12-02 更新） | 不收：案头解说文，无一手实测（沿用 12-04 判断；12-02 更新版只是把已收的 Plaid 合作补进旧文） |
| evermx「Testers Praise Instinct AI Agent but Flag Privacy Risks」 | 不收：8 月 TC 隐私文的 AI 生成摘要，无新信息（沿用 12-05 判断） |
| Medium「Best Proactive AI」（Ethan Vale，12-04；另见同名 @saguiselene78 版） | 不收：多产品榜单文，无一手实测（沿用 12-04/12-05 判断） |
| siftwire「Instinct AI: Safety, Alternatives & Common Questions」（标注 12-02 更新） | 不收：案头解说文 / 目录站，无一手实测（沿用 12-04 判断）；其提及的 9-21 静默事件（用户称 9-21 夜起无回应、无提醒）为该站单方说法，无可靠来源佐证，不另立事件 |
| Senra 访谈衍生：realalpha 访谈摘要（12-02）、reducer.xgoose AI 摘要、skim.plus 视频解析页、finance.biggo 韩文编译、astanahub 俄文编译（12-02） | 不另收：均为已收 Senra 访谈（12-02）的衍生/摘要（沿用 12-04/12-05 判断） |
| bittide.aicompass.dev The Verge 实测文镜像 | 不另收：已收 The Verge 10-09 实测文的无署名镜像 |
| Olivia Moore 11-27 X 帖（家庭节日购物、Trusted Connections） | 仍暂不收：除 i10x.ai 外仍无可靠媒体报道（沿用 11-29 判断）；本轮新增 techtwitter X 帖聚合页与 agihunt X 帖聚合条目，均为聚合、非报道 |
| monid.ai「How to Build an Always-On Personal AI Agent」 | 不收：建智能体指南，Instinct 只作例子；其中新提的两件事（感恩节 11-26 主动推送黑五购物消息、Alex Kehr 称断开银行后仍收到相关消息）仍只据 X 帖、无可靠媒体报道，按 tracking.md 无实证说法规则暂不收，仍待 Sky 决定是否跟进核实 |
| kblip Reddit 原帖 | 仍未找到：本轮检索到的 kblip 均为本地模型推理帖，无 Instinct 原帖 |
| Reddit 25 天实测（r/AI_Agents，1wak4is） | 仍取不到可信全文（沿用 12-04 22:16 判断） |
| 未见官方对 Refractal、Avanti 事件的回应 | 继续观察 |

## 2026-12-06 增量收集（22:16 轮次）

| 资料 | 判断 |
| --- | --- |
| LinkedIn 公司页 | 无新帖：最新仍为 11-18 Plaid 帖（「2w Edited」），关注者约 32,598（12-06 10:16 轮次时约 32,497）；其下依次为 OpenTable、群聊全面开放、Shopify、1Password 转发 |
| 官网首页、/blog | 无变化（首页抽取文字与 11-28 存档完全一致，仍为「Text Instinct」入口，博客仍「No posts yet」） |
| TechCrunch 标签最新 11-21 短信合集 | 已在 industry，不重复 |
| The Verge、WIRED 12 月 sitemap | 无新文 |
| dev.to 隐性代价文 | JSON-LD 修改日仍为 2026-11-26，无实质变化 |
| Forbes 2027 美国 30 Under 30（AI 类，11-30 起公布，Noah Shinn 入选） | 不收：榜单简介仅为融资历程复述（A 轮 7500 万美元、B 轮 2.5 亿美元、C 轮 10 亿美元），无产品新信息；Forbes 档案页地址未定位，现有报道为 thefuturemedia 二手稿与 successtitan 身家推测文（20–50 亿美元身家纯属推测） |
| tzedek.me「Instinct AI: What It Does and What the Risks Are」（标 12-06 更新） | 不收：案头解说文，无一手实测（沿用 11-29 判断）；12-06 更新戳疑似刷新，正文仍称条款 8-26 修订、未反映 11-17 修订，内容无实质新增 |
| wireisrael「Instinct AI Assistant Expands Access」（12-02） | 不收：聚合站改写，已收 Senra 访谈与 WSJ 报道的二手综合，无新信息 |
| dujian.net「读见早报 · 12-04」（Instinct 创始人谈用户信任） | 不收：中文 Newsletter 日报摘要，为已收 Senra 访谈的衍生解读 |
| Senra 访谈衍生：successtitan 身家推测文、layer3labs「Who Is Noah Shinn?」、holyprofweb 创始人小传、Polsia YouTube 短视频 | 不另收：均为已收 Senra 访谈（12-02）的衍生/摘要或案头小传；successtitan 的 20–50 亿美元身家为推测 |
| Primitive Labs「Instinct」登陆 AWS Marketplace（PRNewswire，12-01） | 非本产品：同名企业级人类行为模拟产品（Primitive Labs，a16z speedrun 支持），与 Spear Street 的 Instinct 无关；非个人智能体，不列入候选 |
| Top5Apps Instinct 单品页（标 Dec 2026 更新，4.5/5） | 留给 industry：与 industry 已收的五款横评 12-04 版疑似同源（沿用 12-06 10:16 判断） |
| eesel.ai「Instinct AI review 2026」（竞品厂商案头评测）、cellcog 解说文、minds-at-work 评测（11-13）、horusvalley 评测（11-21） | 不收：案头解说/评测，无一手实测（eesel、cellcog、minds-at-work 已判过；horusvalley 窗口外） |
| accessipos「Instinct Stock」页、autobound Instinct 新闻聚合页、teahose 创始人页、varindia 与 VnExpress 旧闻翻新 | 不收：二级市场投机页 / 聚合站改写 / 旧闻翻新，无新信息 |
| Olivia Moore 11-27 X 帖（家庭节日购物、Trusted Connections） | 仍暂不收：除 i10x.ai 外仍无可靠媒体报道（沿用 11-29 判断） |
| monid.ai「How to Build an Always-On Personal AI Agent」 | 不收：建智能体指南，Instinct 只作例子；其中新提的两件事（感恩节 11-26 主动推送黑五购物消息、Alex Kehr 称断开银行后仍收到相关消息）仍只据 X 帖、无可靠媒体报道，按 tracking.md 无实证说法规则暂不收，仍待 Sky 决定是否跟进核实 |
| kblip Reddit 原帖 | 仍未找到 |
| Reddit 25 天实测（r/AI_Agents，1wak4is） | 仍取不到可信全文（沿用 12-04 22:16 判断） |
| 未见官方对 Refractal、Avanti 事件的回应 | 继续观察 |

## 2026-12-08 增量收集（22:16 轮次）

| 资料 | 判断 |
| --- | --- |
| LinkedIn 公司页 | 无新帖：最新仍为 11-18 Plaid 帖（「2w Edited」），关注者约 33,002（12-06 22:16 轮次时约 32,598）；其下依次为 OpenTable、群聊全面开放、Shopify、1Password 转发；DoorDash 合作（12-07）未见 LinkedIn 公司页帖子 |
| 官网首页、/blog | 无变化（首页抽取文字与 11-28 存档完全一致，仍为「Text Instinct」入口，博客仍「No posts yet」） |
| TechCrunch 标签最新 12-07 DoorDash 文 | 已收（2026-12-07 轮次，★）；其余结果均为该文改写：adgully、gptonline.ai、tokenpost、unite.ai、webvisiblity、dataist.ai、newsfilter.io、askabout.si、htsyndication、aidailyinsights.cn 均只复述 TC 文与 Noah Shinn X 帖，无新信息，不另收；i10x.ai DoorDash 解读与 theagentlog 汇总页同为聚合/改写，不收 |
| The Verge、WIRED 12 月 sitemap | 无新文（grep instinct 均为 0 条） |
| dev.to 隐性代价文 | JSON-LD 修改日仍为 2026-11-26，无实质变化 |
| PersonalAgentEval 榜单（benchmarkalmanac.com 转载，12 月，40 条，Instinct 60.5% 居首，其次 Claude Duet 与 Dots 55.9%） | 留给 industry：多产品基准；benchmarkalmanac 为二手转载（榜单源自 PersonalAgentEval 官方榜单 / fireworks.ai），本产品口径不另收 |
| a16z B2A 购物实测（11-23，11,307 次运行）各路转述（dealroom、news.sulat、agentcommunity 新闻信） | 留给 industry：四产品横评（沿用 12-03 判断）；allthingspm.app 的 a16z Top 100 消费 AI 应用播客摘要亦为多产品内容，留给 industry 判断 |
| Olivia Moore 11-27 X 帖（家庭节日购物、Trusted Connections） | 仍暂不收：除 i10x.ai 家庭购物条款解读与 agihunt X 帖聚合条目外仍无可靠媒体报道（沿用 11-29 判断） |
| monid.ai「How to Build an Always-On Personal AI Agent」 | 不收：建智能体指南，Instinct 只作例子；其中新提的两件事（感恩节 11-26 主动推送黑五购物消息、Alex Kehr 称断开银行后仍收到相关消息）仍只据 X 帖、无可靠媒体报道，按 tracking.md 无实证说法规则暂不收，仍待 Sky 决定是否跟进核实 |
| kblip Reddit 原帖 | 仍未找到：本轮检索到的 kblip 均为本地模型推理帖，无 Instinct 原帖 |
| Reddit 25 天实测（r/AI_Agents，1wak4is） | 仍取不到可信全文（沿用 12-04 22:16 判断） |
| Top5Apps Instinct 单品页（标 Dec 2026 更新，4.5/5）、eesel.ai Instinct 评测、winzheng.com WIRED 实测转载、bellobot.app「Instinct vs Lindy」对照 | 不收 / 留给 industry：Top5Apps 单品页留给 industry（沿用 12-06 判断）；eesel 为竞品厂商案头评测（已判过）；winzheng 为已收 WIRED 9-24 实测文的作者转载（已判过）；bellobot 为 Bello Bot 厂商自家对照页（团队共享 AI 助手，非个人智能体），Bello Bot 不列入候选 |
| 未见官方对 Refractal、Avanti 事件的回应 | 继续观察 |

## 2026-12-09 增量收集（10:16 轮次）

| 资料 | 判断 |
| --- | --- |
| ET Now「From pav bhaji to cold coffee: Jefferies' food experiment tests whether AI can disrupt India's food delivery and quick-commerce market」（Namit Singh Sengar，12-08） | 收（media，★）：Jefferies 12-07 报告的印度一手实测，WhatsApp 上订 pav bhaji 食材（Blinkit/Zepto/Instamart 比价，Rs 481/495/406）与冷咖啡（Swiggy 支付失败、Zomato UPI 成功），含 UPI、OTP、应用内折扣等新细节；Jefferies 原报告未公开，本文为最完整版本 |
| TechCrunch 标签最新 12-07 DoorDash 文 | 已收（2026-12-07 轮次，★）；其余结果均为该文改写：gadgetreview（另提 DoorDash 2.739 亿条泄露，属 DoorDash 事件）、digitalinfluence、mezha、ainu.se、aidirectory、dev.to（deiaynguyen）、ai.info，不另收 |
| LinkedIn 公司页 | 无新帖：最新仍为 11-18 Plaid 帖（「3w Edited」），关注者约 33,089（12-08 22:16 轮次时约 33,002）；DoorDash 合作未见 LinkedIn 帖 |
| 官网首页、/blog | 无变化（首页抽取文字与 11-28 存档完全一致，博客仍「No posts yet」） |
| The Verge、WIRED 12 月 sitemap | 无新文（grep instinct 均为 0 条） |
| dev.to 隐性代价文 | JSON-LD 修改日仍为 2026-11-26，无实质变化 |
| btcwires「What Instinct AI Can Do in Day-to-Day Life Explained」（12-09） | 不收：无署名案头综述，复述已知事实、无一手实测；个别说法与已知事实不符（如创始人年龄） |
| toki.com「Why Investors Bet $1 Billion on Instinct」（12 月） | 不收资料：竞品厂商（Toki）自家博客的融资复述与自我推广对照；Toki 本身（带 Matters 功能的日程型个人助理，有独立应用）列入轮次报告候选产品，等 Sky 决定 |
| blog.technoa5bar.com「10 Best AI Agents in 2026」 | 留给 industry：多产品榜单 |
| atlas.haoli-agi.com Senra 访谈整理、podinsights.io 播客文字稿 | 不收：已收 Senra 访谈（12-02）的衍生/转录 |
| winzheng.com WIRED 实测转载 | 不另收：已收 WIRED 9-24 实测文的作者转载（沿用 12-04 22:16 判断） |
| Olivia Moore 11-27 X 帖（家庭节日购物、Trusted Connections） | 仍暂不收：除 i10x.ai 与 agihunt 聚合外仍无可靠媒体报道（沿用 11-29 判断）；monid.ai 指南仍只据 X 帖引述感恩节主动推送与 Alex Kehr 断开银行后仍收消息两事，待 Sky 决定 |
| kblip Reddit 原帖 | 仍未找到 |
| Reddit 25 天实测（r/AI_Agents，1wak4is） | 仍取不到可信全文（沿用 12-04 22:16 判断） |
| 未见官方对 Refractal、Avanti 事件的回应 | 继续观察 |

## 2026-12-10 增量收集（10:16 轮次）

| 资料 | 判断 |
| --- | --- |
| Android Authority「Google Messages adds Instinct as another AI assistant you can text in the US」（Aamir Siddiqui，12-10） | 收（media，★）：12-09 Shinn 在 X 宣布与 Google 合作，Instinct 经 RCS for Business 进入 Google Messages、美国上线、全球即将推出；工作区 Contact Instinct 同时列 WhatsApp、Telegram、Signal，跨渠道记忆/账号/任务迁移；原文完整引用 Shinn 帖子 |
| The Verge「You can now chat with Instinct in Google Messages.」（Dominic Preston，12-10 09:05 UTC） | 不另收：同一公告的短讯，无 Android Authority 之外的新信息；12 月 sitemap 未收录该文，原文地址未定位，仅见镜像转述 |
| Neowin Instinct Google Messages 稿（12-10） | 不另收：同一公告的复述，检索未定位原文地址 |
| Google Messages 公告各路改写（wisevoter、aitechnews.digital、theagentlog、bloggersminds 等，12-10） | 不收：复述 Shinn 帖子与已收报道，无新信息；bloggersminds 另有与公告不符的说法（官方博客、加密承诺等） |
| LinkedIn 公司页 | 无新帖：最新仍为 11-18 Plaid 帖（「3w Edited」），关注者约 33,224（12-09 10:16 轮次时约 33,089）；DoorDash（12-07）与 Google（12-09）合作均未见 LinkedIn 帖 |
| 官网首页、/blog | 无变化（首页仍为「Text Instinct」入口，博客仍「No posts yet」） |
| TechCrunch 标签 | 本轮直接下载标签 RSS 被 Cloudflare 拦截，未取得；检索结果中最新仍为 12-07 DoorDash 文（已收），其余为该文改写（adgully、pondero、thebrief、techrobust、innovation-village、techinasia 等） |
| The Verge、WIRED 12 月 sitemap | 无新文（grep instinct 均为 0 条；Verge Google Messages 短讯未进 sitemap） |
| dev.to 隐性代价文 | JSON-LD 修改日仍为 2026-11-26，无实质变化 |
| bestpersonalagents「Best AI Assistant You Can Text」（11-12 发、12-09 更新，19 款排名，Instinct 8.0 分列第 2） | 留给 industry：多产品榜单；Pally、Boski、Tomo、Ollie、Rene 等名字在榜单中出现 |
| prompts.brightcoding.dev「AI Agents Compared 2026: Instinct, Hyv, Muse, Gemini, Minis」（12-09 核对数据） | 留给 industry：五产品对照；Open Minis 为新名字 |
| blog.technoa5bar.com「10 Best AI Agents in 2026」（12-08 核对价格） | 留给 industry：多产品榜单（12-09 10:16 轮次已提） |
| Emiliano Moretti「Instinct AI on WhatsApp: what it is, how to use it, review」（11-30 发、12-09 更新） | 不收：约 2 分钟的个人使用短文，只列连接 Granola、Notion、Gmail 与语音留言用法，无具体任务结果或新细节 |
| makeanapplike.com Instinct 评测页（标 12-10 核对）、top5apps 单品页、evermx 隐私稿、siftwire 安全页（12-02 更新）、tooldirectory 页 | 不收：案头综述 / SEO 评测 / 已判过（evermx、siftwire、tooldirectory 沿用此前判断）；Top5Apps 单品页留给 industry |
| Olivia Moore 11-27 X 帖（家庭节日购物、Trusted Connections） | 仍暂不收：除 i10x.ai 与 agihunt 聚合外仍无可靠媒体报道（沿用 11-29 判断）；monid.ai 两事仍只据 X 帖，待 Sky 决定 |
| kblip Reddit 原帖 | 仍未找到 |
| Reddit 25 天实测（r/AI_Agents，1wak4is） | 仍取不到可信全文（沿用 12-04 22:16 判断） |
| 未见官方对 Refractal、Avanti 事件的回应 | 继续观察 |

## 2026-12-13 增量收集（10:16 轮次）

| 资料 | 判断 |
| --- | --- |
| Ctech「Israel moves to stop Meta from blocking Instinct's AI agent on WhatsApp」（Omer Kabir，12-13） | 收（media，★）：以色列竞争管理局确认拟申请临时禁令，申请预计 12-14 限制生效前提交、法院未裁定；新地区监管动作 |
| Inc42、Adgully、Notebookcheck、Seeking Alpha、Tech in Asia 等 12-12 至 12-13 App/WhatsApp 稿 | 不收：复述 12-10 Shinn 帖子与已收 Bloomberg/Engadget/TechCrunch，无新事实（Inc42 误写 2027-01-14） |
| thethreshold.media、enjoy.dev、freshsynapse WhatsApp 禁令综述（12-13） | 交 industry：多产品（Instinct、Twin、Muse）对照；以色列部分与已收 Ctech 同源 |
| Medium 多产品对照（Roy Van Eijsselsteijn，12-11 核对价格）、vxbe.space Instinct vs Buddy（12-12 核对） | 交 industry：多产品比较；Tab 在对照中出现（观察列表），Buddy 为厂商自荐式对照 |
| 网易订阅 Instinct 独立 App 与 Shinn 访谈编译（12-11 访谈） | 不收：中文编译，访谈即已收 Sources 节选，无一手实测 |
| 官网首页、/blog、sitemap | 无变化：仍 12-11 改版版，博客「No posts yet」，sitemap 6 个 URL |
| TechCrunch、The Verge、WIRED | 无新文：TC 最新仍 12-10 App/RCS 两篇（已收或补 altUrls），Verge/WIRED 检索无新 Instinct 稿 |
| Olivia Moore 11-27 X 帖、monid.ai | 无新可靠报道：monid.ai 指南仍只引 X 帖转述两事，待 Sky 决定，不自行扩大 |
| kblip Reddit 原帖、Reddit 25 天实测 | 仍未找到 / 仍取不到可信全文 |
| 未见官方对 Refractal、Avanti 事件的回应 | 继续观察 |

## 命名约定

- 官方：`<日期>-instinct-<页面>`；媒体：`<日期>-<媒体>-<关键词>`，例如 `2026-08-24-techcrunch-privacy-security`。
