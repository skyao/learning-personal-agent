---
name: collect-grok-bot
description: 收集 Grok Bot（SpaceXAI / xAI，经 Cursor 交付）的资料时使用：Grok Bot 的官方渠道、抓取方法、收录范围与已知问题。与 collect-sources 配合使用，通用流程与页面规则见 collect-sources。
---

# 收集 Grok Bot 资料

通用流程、页面模板与翻译规则见 `skills/collect-sources/SKILL.md`。本文件只记录 Grok Bot 特有的内容；与通用规则冲突时，以本文件为准。

## 状态

| 项目 | 值 |
| --- | --- |
| 产品目录 | `content/zh-cn/docs/grok-bot/` |
| 发布日期 | 2026-08-11（beta） |
| 最后收集日期 | 2027-01-01（11:16轮：新收3篇★——官方Apps文档页（sitemap lastmod 12-31）、GrokShelf 12-31 Plus套餐放量与1.17.0 Mac computer use两篇社区核查；chat-and-collaboration原文更新至12-30版（电话改「一些国家」、Cursor账号改Grok Build，旧译文删除待重译）；NYT模型路由原文仍未定位；Grok 5模型稿按模型原则不收）；2026-12-31（美东22:25轮，即UTC 01-01 03:25，晚于23:16轮：窗口外补收2篇9to5Mac——12-18 CarPlay、12-22 iMessage群聊投票（官方仅X帖，此篇提供可读正文）；9to5mac正文用选择器 div.container.med.post-content，auto只得到推荐条目；NYT 12-30 称SpaceX用Claude训练Grok（TNW有转述）属模型类、仅顺带提Grok Bot，Sky 2027-01-01 定：不收，后续轮次不再列为遗留；官方更新日志仍v1.14.0，grok.com/news与guides 403）；2026-12-31（23:16轮：新收2篇社区实测——Kingy.ai 12-31三Bot团队赞助测试★、Notes from the Loop 12-29第三智能体使用记录；NYT 12-30模型路由报道原文URL仍未定位、付费墙未收；官方更新日志仍至v1.14.0，1.16/1.17仅用户帖提及）；2026-12-31（11:16轮：新收官方商家门户页★（12-30宣布）；更新日志更新至v1.14.0（12-20，桌面端条目，移动端12-12/13/15三条未收入待决定）；NYT 12-30模型路由报道原文URL未定位、付费墙，未收）；2026-12-31（补齐 12-13 以来：新收 5 篇（X 官方帖 4 篇仅链接占位、Marketer Matt 长测）；changelog 整页更新待下轮）；2026-12-13（22:16 轮次：新收 1 篇社区 ★（Feisworld Fei Wu 12-13 用 Grok Bot 一个周末做 13 分钟双语纪录片，含 Duet 同任务失败对照，作者明示与 ElevenLabs 合作）；Finance dashboard/iMessage Link phone/餐厅一键预订仍仅 X 帖，changelog 最新仍 1.11.1（12-11）、docs sitemap 无新、news 无新稿，任一进官方渠道即收并标 ★；Tesla North 与 AI for Mortals 等复述/拼合不收）；2026-12-13（10:16 轮次：本轮无新资料；changelog 最新仍 1.11.1（12-11）、RSS 首条同，docs sitemap 43 个 URL（含 x-subscription 2 页）lastmod 无一晚于 12-10，news 窗口内只有 Grok Build 稿（12-10 IDC MarketScape）；iMessage「Link phone」与餐厅实时空位一键预订（12-12 @bot X 帖）仍未入 changelog/docs/news，不收，下轮重点复查，入官方渠道则收并标 ★；Android 移动端条目与 release-notes 收录口径仍待 Sky 决定）；2026-12-12（22:16 轮次：本轮无新资料；changelog 最新仍 1.11.1（12-11），docs 无新页；iMessage「Link phone」渐进推送仅 X 帖与非官方汇总、未入 changelog/docs，不收，下轮重点复查，入官方渠道则收并标 ★；Google Play 下载量破 500 万为社交帖转述、非官方披露，不收；Android 移动端条目与 release-notes 收录口径仍待 Sky 决定）；2026-12-12（10:16 轮次：新收 2 篇社区（paintOS 过夜迁移 QuickBooks→HubSpot 一手实测；the5krunner Apple Watch 与 Health 数据隐私核查，原站 403 经页面文本抓取）；更新日志仍 v1.11.1，Android 移动端口径仍待 Sky 决定）；2026-12-11（22:16 轮次：原文更新 1 处——更新日志至 v1.11.1（Point and Chat、购买自动批准聊天开关 ★ 候选）与 v1.10.2，RSS 全文；Android 1.31.0 移动端口径仍待 Sky 决定；转述与故障聚合不收）；2026-12-11（10:16 轮次：新收 1 篇——媒体 1 篇（TestingCatalog 12-11 协作 Projects 隐藏界面与 Meeting accounts，未发布、未经官方宣布）；Sengi 四产品招聘同题测试与 Vaul Labs 四款并行体验放 industry；桌面 1.11.0 二进制已现 Cursor stable 渠道（GitHub issue）但官方更新日志未刊，下轮核对；Apple Watch 复述一批不收；Android 1.31.0 条目收录口径仍待 Sky 决定）；2026-12-10（22:16 轮次：新收 7 篇——官方 6 篇（security 子页：approvals-and-auto-review 12-08、bot-computers 12-10、data-and-privacy 12-08、logging-and-audit 12-08 ★、network-and-connectivity 12-04 漏网、recommended-configuration 12-04 漏网 ★，均取 .md 原文、日期据 sitemap lastmod）、媒体 1 篇（9to5Mac 12-10 Grok Bot 上 Apple Watch ★，官方更新日志未载）；原文更新 5 处均实质改写、旧译文移除待重译——security 总览重写、faq、private-networks、teams-and-enterprises、computers；security-faq 已并入总览（308 跳总览 FAQ），库中旧页处置待 Sky 决定；更新日志 Android 1.31.0（12-10 购物车/例程购买）移动端条目收录口径待 Sky 决定、本轮未更新存档；12-10 故障只有状态聚合站转述不收；新渠道口径：docs 以 sitemap.xml 的 grok-bot URL 清单（现 41 个）+lastmod 逐页核对，不只数侧边栏顶层）；2026-12-10（10:16 轮次：本轮无新资料；更新日志最新仍为 v1.10.0（12-09，页首 Updated Dec 9、71 releases，RSS 首条同为 1.10.0），移动端最新仍为 1.30.0（12-04），是否另收仍待 Sky 决定；grok.com/news 60 个 slug 无新 Grok Bot 稿（the-total-economic-impact-of-grok-build 为 Grok Build 研究稿，不收）；指南列表新见 4 个销售类 slug（ai-buying-signals-outbound、ai-lead-enrichment、ai-sales-email-automation、ai-sdr-agent-templates），均为按岗位指南，不收；docs.grok.com 侧边栏 36 个链接无新页，33 页词级比对无实质变化（仅 Cursor→Grok Build 改名、链接文字与缩写展开；overview 章节重排与预置 Bot 名单微调、dateModified 12-08，前轮已比对未更新，本轮维持）；grok.com/release-notes 仍为 Grok 4.7 一期，Grok Bot 小节收集方式仍待 Sky 决定；learn.grok.com 目录仍 JS 渲染、最佳实践文章页取不到全文；HN 窗口内无新帖（最新仍 12-09 Show HN: Lumbni，开源替代品不收）；媒体/社区新见均为 1.10.0 更新日志转述（teslanorth、grokshelf、botworksjapan、superintelligenceone、smfclearinghouse、agentbreakingchanges、emergent.fm、aicrier、grokbotwiki），无一手实测或新信息，不收；LangChain 12-08 白皮书 Building Persistent Agents 将 Grok Bot 与 Muse、Dots、Claude Duet 并列为 persistent agents 例子，属多产品/行业概念资料，转 industry 候选，未建页）；2026-12-09（22:16 轮次：原文更新 1 处——更新日志新增 v1.10.0（12-09，RSS 首条 pubDate Wed, 09 Dec 2026，标题「Hidden Bots, animated pictures, app connecting (1.10.0)」；新增 5、改进 9、修复 18、移除 3；Hidden Bots 分区本身非 v1.10.0 新出，新增的只是拖拽隐藏/恢复交互；页首仍标 71 releases；已用页面核对关键条目一致；译文覆盖到 v1.9.0，新增 v1.10.0 在 original.md 页首，待翻译）；docs.grok.com 12-09 的 4 页改动仅为 Cursor→Grok Build 改名，不更新；learn.grok.com 目录由 21 门增至 22 门，新增项无法确定是哪一项；grok-bot RSS 移动端条目是否另收仍待决定；Grok Bot 小节收集方式仍待 Sky 决定）；2026-12-09（10:16 轮次：本轮无新资料；更新日志最新仍为 v1.9.0（12-08），页首标 Updated Dec 8，RSS 亦无新桌面条目，页内 70 个版本与已收页一致；grok.com/news 60 个 slug 无新 Grok Bot 稿；指南列表 39 个链接无新 slug；docs.grok.com 侧边栏 36 个链接（已收 33 页 + 不收的 deep-links、mobile、troubleshooting，旧 docs-work 页已并入 bots），33 页词级比对无实质变化（仅链接文字、Cursor 旧称清理、缩写展开、proxies 标题与序号；tag-on-x 表格措辞改写 12-08 已判无新事实，不更新）；grok.com/release-notes 仍为 Grok 4.7 一期，Grok Bot 小节内容与 12-01 轮次所见相同，是否按小节收仍待 Sky 决定；learn.grok.com 最佳实践文章页仍为 JS 空壳、取不到全文；HN 窗口内无新帖（12-09 Show HN: Lumbni 为开源替代品，按收录范围不收；12-03「How do people feel about Grok bots」仍仅 1 条评论）；用量额度提升、模型选择、群聊只读、Android 默认助手、用量明细、Eight Sleep 连接器、用自己号码打电话、iOS 小组件等仍只有 X 帖与聚合站，未入更新日志与文档，继续不收；RSS 移动端 1.30.0（12-04，Apple Health 连接器等）条目是否另收仍待 Sky 决定）；2026-12-08（22:16 轮次：新收官方 2 篇——docs 新页 Pages 与制作并分享页面（dateModified 12-07）；原文更新 2 篇——更新日志更新至 v1.9.0（12-08，含 1.8.0：聊天内购物车与结账、航班行李与改签规则、Connect apps 改进、Outlook 邮件存 .eml、可信 CA 证书管理，65 条；译文覆盖到 v1.7.0，v1.9.0 待补译）、文件与结果页原文更新（dateModified 12-07：Pages 一节移出为独立两页，Library 一节改写；旧译文已移除待重译；sourceUrl 迁至 docs.grok.com，旧 docs.x.ai 地址记入 altUrls；注：该页 dateModified 12-07 早于 10:16 轮次，但该轮比对未见变化，本轮按当前 .md 更新）；其余 29 页词级比对无实质变化（仅链接文字、Cursor 旧称清理、缩写展开；tag-on-x 措辞改写亦无新事实）；grok.com/news 60 个 slug 无新 Grok Bot 稿；指南列表 39 个链接无新 slug（新增均为按岗位指南，不收）；grok.com/release-notes 仍为 Grok 4.7 一期；learn.grok.com 最佳实践文章页仍为 JS 空壳、取不到全文；HN 窗口内无新帖（12-03「How do people feel about Grok bots」仅 1 条评论，无实质内容）；用量额度提升、模型选择、群聊只读等仍未入更新日志与文档，继续不收；RSS 移动端 1.30.0（12-04，Apple Health 连接器等）条目是否另收与 grok.com/release-notes Grok Bot 小节收集方式仍待 Sky 决定）；2026-12-08（10:16 轮次：本轮无新资料；Cursor 改名 Grok Build 公告（11-30）与 12-07「Multiplayer Agents Everywhere you Work」更新日志均为 Grok Build 编码产品，超出收录范围，不收；更新日志 RSS 最新仍为桌面 1.7.0（12-03）与移动端 1.30.0（12-04），无新条目）；2026-12-07（22:16 轮次：docs initiative 页原文更新——新增“What does my Bot read during a check-in?”一节（dateModified 2026-12-03），已按原文更新规则覆盖 original.md、旧译文移除待重译；其余 30 页比对无实质变化；更新日志最新仍为桌面 1.7.0（12-03）与移动端 1.30.0（12-04），页首改称 Updated Dec 5；grok.com/news 60 个 slug、guides/bot 39 个链接均无新 Grok Bot 稿；release-notes Grok Bot 小节收集方式仍待 Sky 决定）；2026-12-07（10:16 轮次：本轮无新资料；变更日志 RSS 最新仍为 12-04 iPhone/Android 1.30.0、12-03 桌面 1.7.0，无新版本；grokshelf 1.4.0 已判不收；botworksjapan 1.8.0 为未证实传闻；Grok 4.8 相关为模型新闻，非 Grok Bot）；2026-12-06（22:16 轮次：本轮无新收；更新日志桌面端仍为 v1.7.0（12-03），页首仍标 Updated Dec 3，RSS 亦无新桌面条目；grok.com/news 60 个 slug 无新 Grok Bot 稿；指南列表 39 个链接无新 slug；docs.grok.com 侧边栏仍 34 页，34 页 dateModified 无一晚于 2026-12-01；grok.com/release-notes 仍为 Grok 4.7 一期（页内 Grok 4.20 为 2026-02/03 旧期内容）；learn.grok.com 最佳实践文章页仍为 JS 空壳、取不到全文；HN 窗口内无新帖；AgentMsgr 群聊文 12-06 更新仅为站内推广（HIVE 插入语与相关指南列表），无实质内容变化，不更新原文；新见 panke.app 12-05 日报（X 帖聚合 + 应用商店排名）不收；donotifys 评测 12-06 更新、top5apps 单品页 12-04 更新，均维持不收；用量额度提升、模型选择、Eight Sleep 连接器、用自己号码打电话、用量明细、Android 助手等仍只有 X 帖与聚合站，未入更新日志与文档，继续不收；grok.com/release-notes Grok Bot 小节收集方式与 RSS 移动端 1.30.0（12-04，Apple Health 连接器等）条目是否另收，待 Sky 决定）；2026-12-06（10:16 轮次：新收 2 篇——媒体 1 篇 ★（9to5Mac Apple Health 连接器，12-04，iPhone 1.30.0：首个健康数据连接器，只读，心率/活动/睡眠数据发给 Grok 作答）；社区 1 篇 ★（AgentMsgr 群聊事件时间线，11-30 发布、12-05 更新：12-02 团队决定保留群聊，"for the foreseeable future"，群聊只读悬案结案）；原文更新 1 篇——AgentMsgr 评测（12-05 更新，群聊只读说法修正为短暂只读后恢复，已按新版覆盖原文、删除旧译文待重译）；更新日志桌面端仍为 v1.7.0（12-03），页首仍标 Updated Dec 3，RSS 亦无新桌面条目；grok.com/news 60 个 slug 无新 Grok Bot 稿；指南列表 39 个链接无新 slug；docs.grok.com 侧边栏仍 34 页，31 页词级比对无实质变化（仅链接文字、Cursor 旧称清理、缩写展开与 proxies 页标题补入）；grok.com/release-notes 仍为 Grok 4.7 一期；learn.grok.com 最佳实践文章页仍为 JS 空壳、取不到全文；HN 窗口内无新帖；模型选择（Musk 12-01 X 回复 "Yes"）仍只有 X 帖与二手报道，未入更新日志与文档；用量额度提升仍未入更新日志与文档，继续不收；新见 Eight Sleep 官方连接器（12-04，@eightsleep X 帖宣布、@bot 转发）与「用自己号码打电话」（12-04，@bot X 帖）、用量明细、Android 助手等，仅见 X 帖与聚合站（swarm.school、panke.app 日报），未入更新日志与文档，不单独收；新见 botgrades（12-03 更新，自述非实测，维持不收）、thetechsignal 与 smfclearinghouse 的 1.7.0 更新日志巡览、grokbotwiki 1.7 汇总、botworksjapan 1.4.0–1.6.0 巡览、top5apps 单品页（12-04 更新，仍无新实测）、aliakbarfakhri 七日评测（维持不收）、letsdatascience 主题聚合页、memory.fit 自我推广，均不收；遗留：更新日志 RSS 移动端条目（现至 1.30.0，含 Apple Health 与航班搜索）是否另收仍待决定，grok.com/release-notes Grok Bot 小节收集方式仍待 Sky 决定）；2026-12-05（22:16 轮次：本轮无新收；更新日志桌面端仍为 v1.7.0（12-03）；grok.com/news 60 个 slug 无新稿；指南列表 39 个链接无新 slug；docs.grok.com 34 页无新页、35 页 dateModified 无一晚于 2026-12-01；release-notes 仍为 Grok 4.7 一期；learn.grok.com 仍为 JS 空壳；HN 窗口内无新帖；grok.com/release-notes Grok Bot 小节收集方式与 RSS 移动端 1.30.0（12-04，Apple Health 连接器等）条目是否另收，待 Sky 决定）；2026-12-05（10:16 轮次：新收社区 1 篇——Stacktree Grok Bot 详解（08-20 发布、10-02 更新，窗口外补收：两次一手测试——8-20 无集成发布页面、10-02 自定义 MCP 连接器接入，附服务器记录与审批卡细节；作者为 Stacktree 创始人，含自家推广）；更新日志桌面端仍为 v1.7.0（12-03），页首仍标 Updated Dec 3，RSS 亦无新桌面条目；grok.com/news 60 个 slug 无新 Grok Bot 稿；指南列表 39 个链接无新 slug；docs.grok.com 侧边栏仍 34 页，31 页词级比对无实质变化（仅链接文字、Cursor 旧称清理、缩写展开与 proxies 页标题补入）；grok.com/release-notes 仍为 Grok 4.7 一期，Grok Bot 小节内容不变；learn.grok.com 最佳实践文章页仍为 JS 空壳、取不到全文；HN 窗口内无新帖；模型选择（Musk 12-01 X 回复 "Yes"）仍只有 X 帖与二手报道（soundminds、cellcog、hellobro、botworksjapan、techcityauthority、aicrier 均不收），未入更新日志与文档；用量额度提升与群聊只读仍未入更新日志与文档，继续不收；遗留：更新日志 RSS 移动端条目（现至 1.30.0）是否另收仍待决定，grok.com/release-notes Grok Bot 小节收集方式仍待 Sky 决定）；2026-12-04（22:16 轮次：新收官方 1 篇——Best practices for building team Bots 指南（12-03，Eric Zakariasson，内部最热门 Team Bot 的五步复盘：MCP、onboarding、skills、dogfooding、支持频道飞轮）；社区 1 篇 ★——Latent Space 深挖 Grok Bot 1.0（12-03，63 分钟，Lauren Tan 与 Matt Palmer 访谈：会议 Bot、双 Bot 接力、SkillOpt、11,000 PRs）；指南已迁移至 grok.com/guides/bot（x.ai/bot/guides 301 跳转，39 个链接；另 8 个新 slug 均为按岗位指南，不收）；新发现官方学习站 learn.grok.com（Grok University，21 门课，11 项 Grok Bot 相关，多为按岗位网络研讨会与课程，Best Practices 文章页需 JS、暂未收）；更新日志桌面端仍为 v1.7.0（12-03），RSS 新增 iPhone／Android 1.30.0（12-04，Apple Health、航班搜索等，移动端条目仍待决定）；grok.com/news 60 个 slug 无新 Grok Bot 稿；docs.grok.com 31 页词级比对无实质变化（其余为分组标签、页标题、链接文字与缩写展开等站点级措辞）；grok.com/release-notes 仍为 Grok 4.7 一期；x.ai 新闻与指南 CDX 本轮临时离线（503），以 grok.com 列表页为准；HN 窗口内无新帖；用量额度提升与群聊只读仍未入更新日志与文档，继续不收；新见 digitalapplied、grokbotwiki、swarm.school、botworksjapan、grokati、grokbot.guru 等均不收，见本轮判断记录；遗留：更新日志 RSS 移动端条目（现至 1.30.0）是否另收仍待决定，grok.com/release-notes Grok Bot 小节收集方式仍待 Sky 决定）；2026-12-04（10:16 轮次：本轮无新资料；更新日志仍为 v1.7.0（12-03），页首 Updated Dec 3，无新版本；grok.com/news 窗口内无新 Grok Bot 稿（新 slug 均为 Grok／Grok Build：composer-2-5、cursor-is-now-grok-build、grok-4-5-everywhere；grok-1212 为 2024-12-12 旧文重抓；workflows 与 agent-dashboard 为 7 月／6 月 Grok Build 旧文，grok-automations 为 7 月 Grok 旧文）；docs.grok.com 侧边栏仍 34 页，32 页词级比对无实质变化（差异均为站点级措辞：分组标签、Cursor dashboard 改称 dashboard、链接文字 Plans and billing 改 How much does Grok Bot cost?、缩写展开、列表序号）；grok.com/release-notes 仍为 Grok 4.7 一期，无新一期；x.ai 新闻与指南 CDX 窗口内无新 slug；HN 窗口内无新帖；用量额度提升与群聊只读仍未入更新日志与文档，继续不收；新见 fluf.bot 竞品案头评测、cellcog.ai 竞品分析、grokshelf 1.4.0／1.6.0 更新日志转述、top5apps.ai 单品页均不收，见本轮判断记录；遗留：更新日志 RSS 移动端条目（iPhone／Android 1.28.0）是否另收仍待决定，grok.com/release-notes Grok Bot 小节收集方式仍待 Sky 决定）；2026-12-03（22:16 轮次：官方更新日志更新至 v1.7.0（12-03，例程对话框、个人 Bot 例程可用已保存登录、Team Bot 分析新增独立用户与新用户数等，50 条）；grok.com/news 无新 Grok Bot 稿（所列 Grok Bot 专稿均为已收旧稿，incident-sweep 与 data-bot 已核对在库）；docs.grok.com 32 页词级比对无实质变化（仅链接相对化与站点级措辞调整）；grok.com/release-notes 仍为 Grok 4.7 一期；x.ai 新闻与指南 CDX 窗口内无新 slug；HN 窗口内无新帖；用量额度提升与群聊只读仍未入更新日志与文档，继续不收；新见 donotifys、weuseapps、continuumcode.ai 三篇评测均不收，见本轮判断记录；遗留：更新日志 RSS 含 iPhone／Android 1.28.0 两条移动端条目，是否另收待决定）；2026-12-03（10:16 轮次：新收官方 1 篇 ★——小企业连接器公告（12-02，grok.com/news 新稿，新增 QuickBooks、Google Search Console、Google Analytics、Google Ads，12 个连接器覆盖财务、销售、网店、增长四类，附三个小企业用例）；x.ai 新闻已迁移至 grok.com/news，旧 x.ai 同名地址 308 跳 spacexsi.com（404），以 grok.com 为准；更新日志仍为 v1.6.0（12-01），新地址 grok.com/product/bot/changelog 可直接下载、页面标 Updated Dec 2；docs.grok.com 侧边栏仍 34 页（31 页已收 + 不收的 deep-links、mobile、troubleshooting），32 页词级比对（去大小写、分组标签、链接地址）全部无实质变化，仅「Cursor dashboard」改称「dashboard」、链接文字「Plans and billing」改「How much does Grok Bot cost?」等站点级措辞调整，dateModified 11-23/11-24 的一日之差为迁移重标时间戳、内容未变；grok.com/release-notes 最新仍为 Grok 4.7 一期，无新一期；x.ai 新闻 CDX 窗口内无新 slug，指南 CDX 无新 slug；HN 窗口内无新帖；用量额度提升仍未入更新日志与文档，继续不收；群聊只读仍等更新日志或文档确认）；2026-12-02（22:16 轮次：官方更新日志更新至 v1.6.0（12-01，含 1.5.0）与 v1.4.0（11-30）★——v1.4.0 例程可由事件触发（Slack、GitHub、Teams、Linear、Sentry、PagerDuty、Gmail、Bot 邮箱、webhook）、获准例程可在限额内自动结账、代用户向数据经纪商申请退订；原站地址已迁移至 grok.com/product/bot/changelog，旧 x.ai 地址记入 altUrls；本次取文依据官方 RSS 全文（已用 v1.3.0 条目核对与页面内容一致）；routine-triggers 与 skills-routines-and-automations 两页 Updated 仍为 12-01，已于上轮收录，本轮无新更新；其余文档页本轮未逐页核完，留待下轮；grok.com/release-notes 12-01 Grok Bot 1.6.0 条目不单独收（整页为 Grok 周报，是否按小节收仍待 Sky 决定）；群聊只读一事官方口径自相矛盾（论坛员工确认取消 vs 团队成员同日回撤），等更新日志或文档确认后再定；teslanorth 模型选择器文（唯一依据为 Musk 的 X 回复 "Yes"）不收；dev.to、grokshelf、grokbotwiki、agentbreakingchanges 等 1.4.0 二手详解均不收；用量额度提升仍只有 X 帖与二手报道，未入更新日志，继续不收）；2026-12-01（22:16 轮次：新收官方 1 篇——Routine triggers 新参考页（dateModified 12-01）；官方文档更新 4 页——computer-and-apps（Bot 邮箱触发器可按主题过滤）、initiative（Bot 自行把定时例程改到事件触发上）、skills-routines-and-automations（触发器细节移至新页）、teams-and-enterprises（Action Recording 增浏览器下载记录），4 页原文已覆盖、译文删去待重译；更新日志 Wayback 最新快照仍 11-26，最新仍 v1.3.0；docs.grok.com 侧边栏 34 页（31 页已收或新收 + 不收的 deep-links、mobile、troubleshooting），其余 30 页 dateModified 无变化；grok.com/release-notes 出新一期（Grok 4.7 一期），Grok Bot 小节称 grok.com 上 SuperGrok Plus 也可用、审批增 Always allow / Allow once / Deny，未收入（待 Sky 决定是否按小节收）；用量额度提升仍未入更新日志与文档，继续不收；社区 aliakbarfakhri 七日评测（12-01 更新）维持不收）；2026-12-01（10:16 轮次：新收社区 1 篇 ★——AgentMsgr Grok Bot 评测（11-10 发布、11-30 更新，11 月 6–9 日计时实测与 205 条 X 评测统计）；官方无更新（更新日志 Wayback 最新快照仍 11-26，最新仍 v1.3.0；docs.grok.com 30 页比对无实质变化）；群聊只读（11-30）同日回撤、未入更新日志，暂不收；Cursor 改名 Grok Build 公告中 Grok Bot 仅一句，不收；文档正批量把 cursor.com/dashboard 改为 grok.com/dashboard，skill 渠道描述已过时，本轮已修正）；2026-11-30（22:16 轮次：新收 5 篇——官方 4 篇（MCP support 新页 11-27；private-networks 更新 11-30，新增 Tailscale 整节；computer-and-apps 小更新 11-28，新增 MCP 指引句；指南 Giving Grok Bot a Voice，页面证据为 11-30，按页面证据记 11-30）、社区 1 篇（exsitu 11-15 一手实测补收，原文 429，依据搜索引擎抓取转录，图片未下载保留原链）；docs.x.ai 已全部 301 跳到 docs.grok.com，今后 sourceUrl 用新域名；cursor.com/help/grok-bot/* 已全部 308 到 docs.grok.com 对应锚点，帮助页比对就此结案；更新日志仍无新版本（最新仍 v1.3.0）；用量额度提升仍未入更新日志与官方文档，继续不收）；2026-11-30（10:16 轮次：无新资料；更新日志仍无新版本——原站仍 403，Wayback 最新快照仍为 11-26，v1.3.0（11-24）之后无新版本，搜索引擎缓存的更新日志页也显示最新 v1.3.0；docs.x.ai 侧边栏仍 32 个链接、无新页，29 页 .md 原文词级比对全部无实质变化（proxies 仅缩写展开、列表序号与代码块标注）；x.ai 新闻 CDX 11-26–11-30 无新稿；x.ai 指南 CDX 无新 slug；帮助页仍 308 跳 grok.com，Wayback 无 grok.com 帮助页快照、CDX 504；HN 窗口内无新帖；用量额度提升（11-26 X 帖）仍只有 X 帖与二手报道，未入更新日志与文档，继续不收；Musk 11-27 X 回复称更高用量套餐将推出，亦只有 X 回复，不收；新发现 grok.com/release-notes 有 Grok Bot 小节（9-19、9-26、10-03 三期），整页为 Grok 周报、未收，待 Sky 决定）；2026-11-29（22:16 轮次：无新资料；更新日志已核实——Wayback 11-26 快照最新仍为 v1.3.0（11-24），11-24 之后无新版本，此前「v1.3.0 之后未核实」项结案；docs.x.ai 侧边栏无新页，29 页原文词级比对全部无变化（proxies 仅缩写展开与标题行，无实质变化，不更新）；帮助页仍无法比对——cursor.com/help 现跳到 grok.com 首页，Wayback 本轮临时离线；x.ai 新闻 CDX 11-24–11-29 无新 Grok Bot 稿；HN 窗口内无新帖；用法额度提升（11-26，X 帖）只见二手报道，未收）；2026-11-29（10:16 轮次：新收 1 篇——YC Lightcone 核心团队访谈（11-14，窗口外补收，★）；docs.x.ai 侧边栏无新页，29 页原文词级比对全部无变化；更新日志仍未核实——原站改回 Cloudflare 验证页（403），Wayback 最新快照 11-22，早于已收 v1.3.0（11-24）；HN 窗口内无新帖；Timeline 六产品比较一篇报 industry 处理）；2026-11-28（22:16 轮次：窗口内无新资料；更新日志已核实——x.ai/changelog/bot 可直访，最新仍 v1.3.0（11-24），与已收页一致，无需更新，此前未核实项结案；industry 转入 Zoya Vasquez 六产品同题两周实测（11-13，★））；2026-11-28（10:16 轮次：无新资料；docs.x.ai 侧边栏无新页，HN 无新帖；更新日志未核实——x.ai/changelog/bot 现返回 Cloudflare 验证页，Wayback CDX 临时离线）；2026-11-28（美东；增量：官方新收 11 篇——新闻 3 篇（Grok Bot 1.0、会计团队用例、X Subscription 套餐）、指南 1 篇（multiple teams，原站可下载后补收）、docs.x.ai 新页 7 篇；社区 5 篇——NewCore 越权访问调查、Profero 安全研究、Timeline 作者 2 篇、Latent Space 五天实测；docs.x.ai 20 页原文更新、旧译文删去待重译；更新日志更新到 v1.3.0（11-24），保留旧译文待补译；帮助页迁到 grok.com 被 Cloudflare 拦截，本轮未比对）；2026-11-10（用户发来公众号文章 1 篇：未来已来AI物语「Grok Bot / Personal Agent 是什么？」11-09，收入 community）；2026-11-10（增量：更新日志更新到 v0.79.3（11-06），目录改为 2026-11-06-changelog，译文只覆盖到 v0.78.1、新增部分待补译；Cursor 文档 teams 与帮助页 shared-bots 原文更新，旧译文移除待重译；x.ai 新闻无新的 Grok Bot 稿件）；2026-11-06（第一轮 2026-11-05：官方 36 篇、媒体 3 篇、社区 5 篇；2026-11-06 对照旧笔记补收官方 11 篇：docs.x.ai 文档 10 篇、更新日志 1 篇） |
| 实测材料 | 用户确认没有（2026-11-05） |

从一开始就按新流程：原文存 `original.md`，资料页只写摘要与保留理由，不翻译。

## 背景

- xAI 于 2026-02 被 SpaceX 收购，资料中公司名先后写作 xAI、SpaceXAI、SpaceXSI（「Super Intelligence」部门），照录原文。
- Cursor 于 2026-08-14 并入 SpaceXSI。Grok Bot 的账号、下载、计费都走 Cursor 的基础设施，所以官方资料分在 x.ai 和 cursor.com 两处。
- 文档有两套：`cursor.com/docs/grok-bot` 与 `docs.x.ai/grok-bot`（「SpaceXSI Docs」）。两边同名页内容大致相同，docs.x.ai 另有一批讲用户操作与机制的页面，cursor.com 没有。第一轮只查了 cursor.com，漏掉了 docs.x.ai，2026-11-06 对照旧笔记时补上。

## 收录范围

收录范围由用户 2026-11-05 确定为「核心集」：

- 收：x.ai 新闻中所有 Grok Bot 专稿（含发布、套餐、企业版、设计、内部用例）；Cursor 上的 Grok Bot 文档全部；docs.x.ai 上 cursor.com 没有的文档页；更新日志 `x.ai/changelog/bot`（整页一篇，每轮更新）；帮助页中讲机制的（套餐、模型、密钥、例程、共享 Bot、连接应用、Bot 邮箱、群聊）；通用指南（101、for Work、模板）。
- 不收：按岗位的指南（营销、销售、SDR、法务、招聘、移动开发、绩效营销、售后、支持、设计、工程等）；账号操作类帮助页（登录、删除账号、移动端购买、获取帮助、onboarding、how-to、pages、edit-bot、computer-recovery、mobile）；产品页 `x.ai/bot`（FAQ 的问题和价格表由脚本加载取不到，剩下的信息文档和帮助页都有）。
- Grok 模型（Grok 4.6、4.7 等）、Grok Build（编码智能体）、Cursor Origin 不收，除非资料专门讲它们在 Grok Bot 中的用法。
- 开源的「类 Grok Bot」项目（Open Bot、Gawkbot、Linubot、OpenMausBot 等）不收。

## 官方渠道

| 渠道 | 地址 | 内容 | 抓取方法 |
| --- | --- | --- | --- |
| x.ai 新闻 | `x.ai/news/<slug>`；列表 `x.ai/news` | 发布、套餐、企业版、内部用例 | x.ai 对自动访问返回 403，用 Wayback 快照（`fidelity: 转载全文`）；列表页快照可列出全部文章与日期；也可用 CDX 接口 `url=x.ai/news/&matchType=prefix` 查新文章 |
| x.ai 指南 | `x.ai/bot/guides/<slug>`；列表 `x.ai/bot/guides` | 用法指南，多数按岗位 | 同上，用 Wayback；`/bot/guides/<分类>`（design、sales 等）是分类页，不是文章。2026-12-04 起已迁移至 `grok.com/guides/bot`（x.ai 地址 301 跳转），列表页可直接下载，单页有 `datePublished`；今后 sourceUrl 用 grok.com 地址 |
| Grok University（官方学习站） | `learn.grok.com`；目录 `learn.grok.com/catalog` | 课程、网络研讨会录像、文章（Grok Bot、Grok Build、AI 通识） | 2026-12-04 新发现：Thought Industries 托管，页面需 JS，目录页可用网页抓取工具读；21 门课中 11 项与 Grok Bot 相关，多为按岗位内容；Best Practices 文章页（`/courses/grok-bot-best-practices`）暂未取到全文，是否收录待定 |
| Grok Bot 文档（原 Cursor 文档） | `docs.grok.com/grok-bot/<page>`（原 `docs.x.ai/grok-bot/<page>`，2026-11-30 起全部 301 跳到 docs.grok.com；`cursor.com/docs/grok-bot/<page>` 亦 308 跳到此处） | 概览、开始、工作方式、安全、部署、身份、网络等 14 页 | 直接下载；不标日期，取收集日期 |
| docs.grok.com 文档 | `docs.grok.com/grok-bot/<page>`；目录见任一页侧栏 | 约 25 页，分 Start、Work with Grok Bot、Manage and protect、Help 四组 | 直接下载；每页有 Markdown 版本（地址加 `.md`），直接存原文；结构化数据有 `dateModified`，作为 `date` |
| 更新日志 | `x.ai/changelog/bot`（有 RSS：`/changelog/bot/rss.xml`） | 每个版本的 New、Improved、Fixed 条目 | 原站 403，用 Wayback 快照；快照是 gzip 压缩的，先解压；`extract.py <html> 'section.pb-24'` 取全部版本（auto 只取到最新一版）；行尾的「Teams」「Enterprise」角标和「Requires Grok Bot x.y or later」提示用 sed 整理 |
| Cursor 帮助（已关闭） | `cursor.com/help/grok-bot/<page>` 全部 308 到 docs.grok.com 对应锚点，独立帮助页已不存在，内容已并入文档页；2026-11-30 轮次结案，今后不再比对帮助页 | — | — |

**2026-11 起的渠道迁移（2026-11-28 发现）**：

- `cursor.com/docs/grok-bot/<page>` 全部 308 跳转到 docs.x.ai 的对应页（work→bots、teams→teams-and-enterprises、settings→settings-and-notifications、identity→identity-and-access 等），cursor.com 不再有独立的文档。已收的 cursor.com 文档页（2026-11-05-docs-*）的 `sourceUrl` 已改为 docs.x.ai 地址，cursor.com 地址移入 `altUrls`。今后文档只查 docs.x.ai：目录取任一页侧栏的 `/grok-bot/<page>` 链接，`dateModified` 比收集日期新的页面做比对。docs-work、docs-settings 两页的 cursor.com 地址现在跳到已另收的 xai-docs-bots、xai-docs-settings-and-notifications，这两页原文未更新、保留不动。
- docs.x.ai 的 `.md` 版本现在文首有分组标签（`#### Use Grok Bot` 等）、站内链接是相对路径、文末有「## Related pages」。存档时去掉分组标签和相关页面列表，相对链接补成 `https://docs.x.ai/...`。比对新旧原文要用词级比对并去掉链接地址（行级 diff 全是换行与链接噪声），缩写展开（doesn't→does not）不算实质变化。
- `cursor.com/help/grok-bot/<page>` 308 跳转到 `grok.com/help/grok-bot/<page>`，再跳到 grok.com 首页并返回 Cloudflare 验证页（403），换客户端标识也一样；Wayback 没有 grok.com 帮助页的快照（cursor.com 帮助页最晚的快照是 11-07 到 11-11）。2026-11-28 本轮未能比对帮助页，下轮再试 Wayback。**2026-11-30 轮次结案：cursor.com/help/grok-bot/* 现全部 308 到 docs.grok.com 对应锚点（已核对 8 页），独立帮助页已不存在，内容已并入文档页；今后不再比对帮助页。另：docs.x.ai 已全部 301 跳到 docs.grok.com，今后收录的 sourceUrl 用 docs.grok.com 域名。**
- 更新日志的目录名约定是 `<最新条目日期>-changelog`，但分析页已用 relref 引用 `2026-11-06-changelog`，收集一侧不能改分析页，所以目录名固定不再改，只更新 `date`、标题和内容。

**2026-12-03 发现的渠道迁移**：x.ai 新闻已迁移至 grok.com/news（列表页可直接下载；旧 x.ai/news 列表页现 403，单篇 308 跳 spacexsi.com 且返回 404，今后 sourceUrl 用 grok.com/news 地址，x.ai 地址记入 altUrls）。更新日志已迁移至 grok.com/product/bot/changelog（可直接下载 200，页面含 Grok Bot、Grok Build 与 Grok API 三栏，页首标 Updated 日期；RSS 在 `/product/bot/changelog/rss.xml`），旧 x.ai 地址仍 403，Wayback 最新快照仍为 2026-11-26。

- `grok.com/release-notes`（2026-11-30 发现）：Grok 的周报页面，9-19、9-26、10-03 三期有 Grok Bot 小节（grok.com 网页版可用，先限 SuperGrok Heavy、10-03 扩到 SuperGrok Plus，及侧栏、审批、通话等细节）；整页主体是 Grok，Grok Bot 只占小节，本轮未收入，待 Sky 决定是否按小节收。页面为 Next.js 内嵌数据，直接下载后从 RSC 数据中提取；本轮所见最新一期为 10-03。

- x.ai 新闻页的正文从 H1 之后开始，到「## Try Grok Bot today」为止；去掉「Back to news」、下载与联系销售按钮，视频占位 `[](….mp4)` 改为链接行。脚本加载的交互组件（如发布文中按团队展开的示例）静态页面里没有，标「（以下内容无法获取）」。
- Cursor 文档与帮助页的正文到「## Related…」或「## Was this article helpful?」为止。折叠式 FAQ 的问题文字在标题里的 `<button>` 中，`extract.py` 已在 2026-11-05 改为保留这类按钮的文字。
- 部分内部用例文章的截图是 4K 以上的 PNG（单张 5–10 MB），下载后必须用 `shrink_images.py` 缩小。

## 媒体与社区检索

- 英文检索词：`"Grok Bot"`、`Grok Bot xAI agent`、`Grok Bot review`
- 「Grok」「bot」都是常见词，Grok 聊天机器人本身的评测很多，检索时要用带引号的「Grok Bot」。
- Hacker News 的 Algolia 接口是发现社区文章最有效的渠道：`hn.algolia.com/api/v1/search?query=%22Grok%20Bot%22&tags=story`。
- 检索结果里有大量「Grok Bot review」「explained」类 SEO 文章和工具站博客，不收。

## 媒体与社区的判断记录

已收的不再列出（以 `sourceUrl` 去重）。

| 资料 | 判断 |
| --- | --- |
| Techdirt「Whoops: Grok Bot Spills Tech CEO's Bank Data In Public Slack」（Karl Bode，2026-10-19） | 不收：评论文章，转述已收的 Cybernews 报道 |
| Forbes、The Next Web、GadgetReview 关于 Musk 称成本过高的报道（2026-11-02） | 不收：与已收的 TechCrunch 报道同一事件，未见新信息（据标题与 HN 列表判断，未逐篇打开） |
| x.ai 指南「How I run multiple teams of Grok Bots」 | 2026-11-28 原站可直接下载，已收（official/2026-08-27-guide-multiple-teams） |
| Lee Robinson 关于 Grok Bot 实现的演讲（视频） | 不收：没有官方文字稿；已收的 Peter Piekarczyk 文章依据该演讲整理 |
| botsinproduction、aliakbarfakhri.com、buildfastwithai、stork.ai、layer3labs 等的「review」 | 不收：SEO 或工具站博客 |
| Elon Musk 的 X 帖子（连接银行账户「we will make you whole」、Grok Bot 将使用 Opus 5.5 等） | 不单独收：已在收录的报道中引用 |

## 对照旧笔记的判断（2026-11-06）

旧笔记 learning-ai-agent 的 Grok Bot 部分引用而本笔记没有的来源，逐条判断如下：

| 资料 | 判断 |
| --- | --- |
| docs.x.ai 的 bots、chat-and-collaboration、computer-and-apps、files-and-results、skills-routines-and-automations、tag-on-x、vault、settings-and-notifications、approvals-security-and-privacy、faq | 收：cursor.com 没有对应页，或只有内容差别很大的旧版（settings 与 cursor.com 的 settings 重合约一半，vault 与帮助页 secrets 重合约一半，都另收一篇） |
| docs.x.ai 的 overview、get-started、use-cases、deployment、security、security-faq、teams-and-enterprises、shared-bots、proxies、private-networks、inference-hooks、identity-and-access、computers | 不另收：与已收的 cursor.com 页内容基本相同（词序列重合 69%–98%），地址补进对应页面的 `altUrls` |
| docs.x.ai 的 mobile、troubleshooting | 不收：移动端操作与故障排查，按收录范围属于操作类 |
| 更新日志 `x.ai/changelog/bot` | 收：Wayback 快照（2026-11-04），v0.17.0（08-12）至 v0.78.1（10-27） |
| iThome「五大科技巨頭主動型Agent大比較」（王宏仁，2026-10-02） | 收入 industry/media：比较 Spark、Autopilot、dots、Grok Bot、Muse 五款 |
| Dash Security「Dash Launches Runtime Protection for Grok Bot」（2026-10-19） | 不收：安全厂商推广自家产品，Grok Bot 一侧的机制在已收的 inference hooks 文档中 |
| Stripe 与 Anthropic 的新闻稿 | 讲 Claude Duet，收在 claude-duet 目录 |

## 2026-11-10 增量收集

12 个产品在同一会话里一次跑完（用户 2026-11-10 要求；「一个产品一个会话」的规则保留）。

| 资料 | 判断 |
| --- | --- |
| x.ai 直接下载 | 2026-11-10 起 `x.ai/news`、`x.ai/changelog/bot` 与 RSS 用浏览器标识可以直接下载（200），不再需要 Wayback。更新日志抽取后要整理：日期行「November 6, 2026Nov 6, 2026」去重；条目末尾的「Teams」「Enterprise」角标改为「[Teams]」；「0.75.2+Requires Grok Bot 0.75.2 or later」改为「(Requires Grok Bot 0.75.2 or later)」 |
- 2026-11-28 10:16 轮次：`x.ai/changelog/bot` 与 RSS 改回 Cloudflare 验证页，直接下载失败；Wayback CDX 当时临时离线，更新日志 v1.3.0（11-24）之后未核实。
| Cursor 文档 teams | 原文更新：新增管理员的 Bot sharing 设置（Everyone / Admins only），以及 Slack 中未关联账号的成员使用共享 Bot |
| 帮助页 shared-bots | 原文更新：共享范围扩到组织，新增发布草稿、复制链接、浏览共享 Bot、学到的内容需审核、共享连接器 |
| 其余 Cursor 文档与帮助页 | 比对只差页尾链接，未覆盖 |
| ryandoser.com「Best Personal AI Agent: Grok Bot vs Muse vs Dots vs Duet」（10-28，更新 11-09） | 不收：在已收的 Claire Vo 基准测试上整理，无自己的实测 |

## 2026-11-28 增量收集

| 资料 | 判断 |
| --- | --- |
| x.ai 新闻 grok-bot-1-0（11-11）、grok-bot-accounting（11-16） | 收 |
| x.ai 新闻 x-subscription（10-12，Grok、Grok Bot、Cursor、X Premium 合并为一个套餐） | 收：上一轮漏判，属套餐类 |
| x.ai 新闻 partnernetworkannouncement（10-22） | 不收：合作伙伴网络公告，Grok Bot 只出现在伙伴引语里 |
| x.ai 指南 designing-grok-bot-with-grok-bot（08-24）、grok-bot-for-clay（10-20）、grok-bot-for-linear（11-02）、grok-bot-for-gtm、for-pms、for-founder-led-sales、for-engineering | 不收：设计团队、按岗位或按单个第三方工具的指南；`/bot/guides/getting-started` 是分类页 |
| docs.x.ai 新页 how-grok-bot-works、initiative、meetings、microsoft-teams、team-bots、create-a-team-bot、okta-fastpass | 收 |
| docs.x.ai deep-links | 不收：快捷链接格式说明，属操作类 |
| docs.x.ai 已收页的原文更新 | 20 页有实质变化（Shared Bots 改称 Team Bots、主动 check-in、会议、Microsoft Teams、Vault 存卡等），按 source-page.md 覆盖原文、删旧译文、改回待翻译；proxies 只有缩写展开和页尾链接、tag-on-x 无变化，未覆盖 |
| 更新日志 v1.0.1–v1.3.0（11-11 至 11-24） | 页首新增 6 个版本；另外 v0.77.0、v0.78.4、v0.78.5、v0.79.2、v0.79.3 的少量条目被补写或改写（约 13 处）。整页 1,900 行，为几处旧条目整页重译不划算，保留旧译文，在收录说明里写明待补译的新增版本和需按原文核对的旧版本 |
| NewCore「Grok Bot Made 31 Unattended Data Requests」（Ido Hoorvitch，11-17） | 收入 community：安全厂商的一手调查，含披露时间线和 xAI 支持的答复 |
| Ars Technica（Dan Goodin，11-17）、The Next Web（11-17）、eWeek、SC World 等关于同一事件的报道 | 不收：转述 NewCore；Ars 只多了「SpaceXSI 未回复邮件询问」 |
| inclinq.medium.com「Grok Bot Said It Hadn't Accessed Anything…」（11-19） | 不收：Medium 返回 403，Wayback 无快照，看标题是同一事件 |
| Profero「The Rootkit Built Into Grok Bot」（Omri Segev Moyal，11-08） | 收入 community：第三方安全研究与披露时间线 |
| Timeline 作者 Marcel Marais 的「Grok Bot symbiosis」（11-21）、「How footsteps cut my Grok Bot quota burn by 50%」（11-23） | 收入 community：作者在推广自家应用，但有一个月的实际使用记录和后台运行次数、额度消耗数据；用户 2026-11-28 确认保留 |
| Latent Space「Five Days With Grok Bot」（Dan McAteer，09-05） | 收入 community：上一轮漏掉的五天实测 |
| agentconnect.md「How always-on agents split routing, execution, and permissions」（11-23） | 不收：开源平台厂商依据公开资料比较 dsh-superagent、Grok Bot、Claude Duet，没有新信息 |
| flaviocopes「What's new in Grok Bot 1.0」（11-11） | 不收：作者说明团队功能按文档整理，截图取自官方 |
| ryanperry.io「Grok Bot Taught My Jev Agent to Play Smash Bros」（11-23） | 不收：正文由脚本加载取不到，Wayback 无快照 |
| 开源替代品（Pots、Rakazo、NerdBot 等）、X 帖子 | 不收：按收录范围 |
| 多 Bot 协作类资料（如 multiple teams 指南）的标签 | 词表没有「多 Bot 协作」，用「持续执行」「连接器」；用户 2026-11-28 决定不加新标签 |

## 2026-11-29 增量收集

| 资料 | 判断 |
| --- | --- |
| YC Lightcone「The Rise Of AI Coworkers」（Lauren Tan、Roman Ugarte，11-14） | 收（★）：核心团队第一手长篇访谈，页面内嵌 JSON 有完整文字稿；窗口外补收，此前轮次漏收。11,000 PRs/月数字出自 Tan 同周的 AIE 演讲，不在本次访谈中 |
| 更新日志 `x.ai/changelog/bot` | 未核实：原站改回 Cloudflare 验证页（403，直接下载与 RSS 均然）；Wayback 最新快照 2026-11-22，早于已收 v1.3.0（11-24），11-24 之后无快照；v1.3.0 之后是否有新版本仍未知，下轮再试 |
| docs.x.ai 侧边栏 | 无新页：32 个链接 = 已收 29 页 + 不收的 deep-links、mobile、troubleshooting；29 页 `.md` 原文词级比对（去链接地址）全部无变化 |
| `cursor.com/help/grok-bot` 帮助页 | 未比对：仍 308 跳 grok.com 并返回 Cloudflare 验证页；Wayback 无 grok.com 帮助页快照，下轮再试 |
| x.ai 新闻 | 窗口内无新稿：原站 403；CDX 查 11-24–11-29 无新文章快照（CDX 索引可能滞后） |
| explainx.ai「Grok Bot Proactive Messages Off? NewCore Findings」 | 不收：转述已收 NewCore 报告，无新信息 |
| PR Newswire NewCore 通稿（11-17） | 不收：NewCore 报告的通稿版，已收报告原文 |
| Crypto Briefing 同事件报道 | 不收：转述 NewCore，无新信息 |
| i10x.ai「Grok Bot Team: 11,000 Pull Requests in a Month」（约 11-15） | 不收：依据 Tan 的 AIE 演讲录像与 YC 访谈整理的二手分析，无自己的实测 |
| ailetter.ai.kr 同题韩文通讯（11-18） | 不收：二手汇总 |
| tailkits.com Grok Bot 工具目录页 | 不收：工具站目录，无自己的实测 |
| techpilot.ai、top5apps.ai、efficient.app 的 Grok Bot 评测 | 不收：工具站/聚合站评测，无独立实测（efficient.app 称仍在 beta、价格已过时） |
| windowsforum、squadronrobot、enghyu、taskade、keywordseverywhere 的 1.0 相关文章 | 不收：已收 1.0 官方稿的二手转述/汇总，无新信息 |
| Timeline「How to build a personal AI assistant (late 2026)」（11-22 发布，11-26 更新） | 多产品比较，属 industry 范围，已报主对话由 industry 轮次处理；文中提到 OpenClaw、Hermes 等未跟踪产品 |
| Zoya Vasquez Medium 六产品实测（11-13） | 已收于 industry，本轮核实去重基线中有该地址 |
| HN Algolia「Grok Bot」 | 窗口内无新帖；11-25 的 agentconnect.md 一文已于 11-28 判不收 |

## 2026-11-29（22:16 轮次）

| 资料 | 判断 |
| --- | --- |
| 更新日志 `x.ai/changelog/bot` | 已核实：Wayback 11-26 快照最新仍为 v1.3.0（11-24），无新版本；原站仍 403；此前「v1.3.0 之后未核实」项结案，已收页不更新 |
| docs.x.ai 29 页原文 | 词级比对（去链接地址）全部无变化；proxies 只有缩写展开、标题行与代码块格式，无实质变化，不更新 |
| `cursor.com/help/grok-bot` 帮助页 | 未比对：现 308 跳到 grok.com 首页（200，不再是 Cloudflare 验证页），帮助内容已不可达；Wayback 本轮临时离线（503），下轮再试 |
| x.ai 新闻 | 窗口内无新稿：CDX 查 11-24–11-29 的 Grok Bot 稿只有已收的 5 篇（accounting、and-x、customer-support、introducing、team-bots） |
| x.ai 指南 | 未核实：Wayback CDX 本轮两次返回 504/503（IA 临时离线），下轮再试；上轮（11-28）已查无新指南 |
| 用法额度提升（Sam Sokolin X 帖，11-26：套餐用量 +11%、例程最多 +50%） | 不收：只见 X 帖与二手报道（i10x.ai、superchargeddaily、botworksjapan、thedaily.fm 均转述该帖），无官方更新日志或文档条目；X 帖不单独收；若之后进入更新日志再收 |
| explainx.ai「Grok Bot Tailscale: OAuth MCP on Private Networks」（约 11-16） | 不收：转述 11-04 更新日志条目与 Tailscale 11-09 文章的二手分析，无自己的实测 |
| taskade.dev「What Is Grok Bot? Features, Pricing and How It Works」（staging） | 不收：竞品厂商依据官方文档整理的指南，无自己的实测，且为 staging 地址 |
| superchargeddaily「Grok Bot 1.3.0 can watch a sold-out item…」（11-27） | 不收：转述已收更新日志 v1.3.0 与 X 帖的二手分析 |
| grokbotwiki、soundminds.ai、agentbreakingchanges.com、lovelaceloom 的 1.3.0 总结 | 不收：更新日志的逐条转述或摘要，已收更新日志为准 |
| TNGlobal 转发的 NewCore 通稿（11-17） | 不收：PR Newswire 通稿的转载，已收 NewCore 报告原文 |
| botworksjapan.com「Grok Bot news」 | 不收：X 帖传闻聚合页， self 标注 Rumor、未证实 |
| thedaily.fm「Grok Bot Daily」播客 | 不收：依据 X 帖做的 AI 日播，无自己的实测或新事实 |
| statusgator.com、gamequant.io 状态/排名页 | 不收：服务状态与应用商店排名数据页，不是文章 |
| HN Algolia「Grok Bot」 | 窗口内无新帖；11-25 的 agentconnect.md 一文已于 11-28 判不收 |

## 2026-11-30（10:16 轮次）

| 资料 | 判断 |
| --- | --- |
| 更新日志 `x.ai/changelog/bot` | 无新版本：原站仍 Cloudflare 验证页（403）；Wayback 最新快照仍为 2026-11-26（与上轮相同）；搜索引擎缓存的更新日志页亦显示最新 v1.3.0（11-24） |
| docs.x.ai 29 页原文 | 词级比对（去链接地址、分组标签、相关页面）全部无实质变化；proxies 只有缩写展开（doesn't→does not）、列表序号与代码块语言标注的改动，不更新 |
| docs.x.ai 侧边栏 | 仍 32 个链接 = 已收 29 页 + 不收的 deep-links、mobile、troubleshooting，无新页 |
| x.ai 新闻 | 窗口内无新稿：CDX 查 11-26–11-30 无新文章快照（CDX 索引可能滞后） |
| x.ai 指南 | CDX 查 11-26–11-30 无新 slug；所列均为已知指南或按岗位分类页 |
| `cursor.com/help/grok-bot` 帮助页 | 仍 308 跳转；Wayback 无 grok.com 帮助页快照，CDX 本轮 504；未比对，下轮再试 |
| 用量额度提升（Sam Sokolin X 帖，11-26）与 Musk 11-27 X 回复（更高用量套餐将推出） | 不收：仍只有 X 帖与二手报道（i10x.ai、teslanorth、superchargeddaily、elonosphere、appfor.ai、cellcog.ai 均转述 X 帖）；未入更新日志与文档；X 帖不单独收；若之后进入更新日志或文档再收 |
| grok.com/release-notes（Grok 周报，9-19、9-26、10-03 三期有 Grok Bot 小节：grok.com 网页版可用，先限 SuperGrok Heavy、10-03 扩到 SuperGrok Plus，及侧栏、审批、通话等细节） | 不收整页：页面主体是 Grok 的周报，Grok Bot 只占小节，整页收进 grok-bot 目录会失真，且三期均在 9–10 月；已记为新发现渠道，待 Sky 决定是否按小节收 |
| superchargeddaily 1.3.0 一文（11-27 更新版，新增用量提升内容） | 不收：转述已收更新日志 v1.3.0 与 X 帖的二手分析 |
| teslanorth 两篇（11-26 用量提升、11-27 更高用量套餐） | 不收：转述 X 帖的二手报道 |
| i10x.ai 用量提升分析（11-27） | 不收：依据 Sokolin 两条 X 帖做的二手分析与自行换算，无自己的实测 |
| elonosphere、appfor.ai、cellcog.ai 用量/定价文 | 不收：转述 X 帖的二手报道（cellcog.ai 为定价聚合页） |
| thedaily.fm「Grok Bot Daily」播客（11-27、11-29、11-30 三期） | 不收：依据 X 帖做的 AI 日播，无自己的实测或新事实 |
| grokmag.com Grok 新闻月志 | 不收：Grok 全线新闻聚合；所列 Grok Bot 条目均为已收或已判过的内容（NewCore、1.0、用量限制）；Grok 4.8 属模型新闻，按模型原则不收 |
| allgrokbot.com 更新追踪页 | 不收：更新日志聚合站，最新只到 v0.79.3（11-06），已过时 |
| jonathanmontoya.com 十月更新汇总（11-09 核对） | 不收：依据更新日志整理的二手汇总，且称最新仍为 v0.78.1，已过时 |
| tsnmedia.org Grok Bot 1.0 一文（约 11-12） | 不收：已收 1.0 官方稿与更新日志的二手转述，无新信息 |
| HN Algolia「Grok Bot」 | 窗口内无新帖；11-25 的 agentconnect.md 一文已于 11-28 判不收 |

## 2026-12-01（22:16 轮次）

| 资料 | 判断 |
| --- | --- |
| 更新日志 `x.ai/changelog/bot` | 无新版本：原站仍 Cloudflare 验证页（403）；Wayback 最新快照仍为 2026-11-26；v1.3.0（11-24）之后无新版本 |
| docs.grok.com 侧边栏 34 页 | 新增 routine-triggers（dateModified 2026-12-01），已收；computer-and-apps、initiative、skills-routines-and-automations、teams-and-enterprises 四页 dateModified 2026-12-01，原文更新已覆盖、译文删去待重译；其余 26 页 dateModified 无变化；另有不收的 deep-links、mobile、troubleshooting |
| grok.com/release-notes 新一期（Grok 4.7 一期，约 11-30–12-01 发布，页面未标期号日期） | 不收整页：Grok Bot 小节称 grok.com 上 SuperGrok Plus 订阅也可使用（此前仅 SuperGrok Heavy）、Bots 侧栏可分区整理、审批新增 Always allow / Allow once / Deny、Cursor Project 徽章等；整页主体是 Grok 周报，是否按小节收仍待 Sky 决定（2026-11-30 已记） |
| 用量额度提升（Sam Sokolin X 帖，11-26：套餐用量 +11%、例程最多 +50%） | 不收：仍未入更新日志（最新仍 v1.3.0）与文档；X 帖与二手报道不单独收 |
| aliakbarfakhri.com「Grok Bot Review: xAI's Always-On AI Agents Tested for 7 Days」（10-08 发布，12-01 更新） | 不收：维持原判。站内夹带自家产品 Zernio 推广与 /go/ 导流链接，含关键词难度等 SEO 笔法；所谓七日实测无 dated 会话截图、用量数字或任务时间线等可核实证据，评测数值为自述；另含二手转述（Tech With Tim 等） |
| chengrang.com Grok Bot 工具页（11-12） | 不收：工具站聚合页，依据官方资料整理的概述与价格，无自己的实测 |
| sortwell.net「GrokBot Review 2026」（09-18） | 不收：工具站评测，无可核实的实测过程；所引 Brock Mesarich 视频为二手 |
| minds-at-work.com「Grok Bot Review」（Dr. Sanju Abraham，11-11，系列第 6 篇） | 不收：二手整理，作者自述只找到一篇详细实测与一篇从业者文章、其余为发布稿复述，无自己的实测 |
| sorank.com「Grok Bot：xAI 常驻智能体是什么，以及如何使用」（中文） | 不收：依据官方文档整理的指南，逐节引 xAI 文档，无自己的实测 |
| 36kr 转载 APPSO「马斯克造了个 AI 牛马：登录账号替你干活，但也是最没边界感的 AI」 | 不收：8 月发布期的旧文转载，无新信息；价格信息已过时（仍称 SuperGrok Heavy $300 等，X Subscription 已改为 $30/$100/$200） |
| x.ai 新闻 | 窗口内无新稿：CDX 查 11-28–12-01 无新 slug（agent-dashboard 为 6 月旧稿） |
| x.ai 指南 | 窗口内无新 slug：CDX 查 11-28–12-01 只有已知指南与分类页 |
| HN Algolia「Grok Bot」 | 窗口内无新帖 |

## 2026-12-03（10:16 轮次）

| 资料 | 判断 |
| --- | --- |
| 官方新闻「Introducing Grok Bot connectors for small businesses」（12-02，grok.com/news） | 收（★）：新接入 QuickBooks、Google Search Console、Google Analytics、Google Ads，12 个连接器覆盖财务、销售、网店、增长四类，附 FitManager、Blackridge Film、IodinePure/Nutarniq 三个小企业用例；x.ai 新闻已迁移至 grok.com/news，旧 x.ai 同名地址 308 跳 spacexsi.com（404），以 grok.com 为准 |
| 更新日志 `grok.com/product/bot/changelog`（原 `x.ai/changelog/bot`） | 无新版本：新地址可直接下载（200），最新仍为 v1.6.0（12-01，68 个版本），页面标 Updated Dec 2；v1.6.0 条目内容与已收页核对一致；旧 x.ai 地址仍 403，Wayback 最新快照仍为 2026-11-26 |
| docs.grok.com 32 页原文 | 词级比对（去大小写、分组标签、链接地址）全部无实质变化；仅站点级措辞调整：「Cursor dashboard」改称「dashboard」，链接文字「Plans and billing」/「How does Grok Bot usage work?」改「How much does Grok Bot cost?」，faq 删去两处跨页链接句；dateModified 11-23/11-24 的一日之差为 docs.x.ai→docs.grok.com 迁移重标时间戳，内容未变，不更新 |
| docs.grok.com 侧边栏 | 仍 34 个链接 = 已收 31 页（含 proxies，sourceUrl 为 cursor.com 旧地址）+ 不收的 deep-links、mobile、troubleshooting，无新页 |
| grok.com/release-notes | 无新一期：页首仍为 Grok 4.7 一期（Grok Bot 小节内容与 12-01 轮次所见相同），是否按小节收仍待 Sky 决定 |
| x.ai 新闻 | 窗口内无新稿：CDX 查 11-29–12-03 只有已收旧稿的重新抓取；新闻列表页已迁至 grok.com/news，x.ai/news 现 403 |
| x.ai 指南 | 窗口内无新 slug：CDX 查 11-29–12-03 只有已知指南与分类页 |
| 用量额度提升（Sam Sokolin X 帖，11-26） | 不收：仍未入更新日志（最新仍 v1.6.0）与文档；X 帖与二手报道不单独收 |
| 群聊只读 | 仍等更新日志或文档确认：论坛员工确认取消 vs 团队成员同日回撤，官方口径仍自相矛盾 |
| teslanorth「Grok Bot Connects to QuickBooks, Shopify and Google Ads」（12-02） | 不收：已收官方稿的二手转述，无新信息；其引用的官方出处即本轮新收的 grok.com 新闻 |
| techritual「Grok Bot 擴展小型企業服務」（12-03）、borncity 同题德文报道（12-02）、undercodenews 同题文（12-02） | 不收：官方稿的改写/转述，无新信息；undercodenews 为 AI 生成（含 TRUE/CAUTION 标注）；techritual 与 undercodenews 把 11-12 的 Mac 苹果应用整合误作 12-02 新闻的一部分 |
| Mac 苹果应用整合（Mail、Messages、Notes、Reminders、Calendar、Contacts、Location，11-12 @bot X 帖宣布，9to5Mac 等报道） | 不收：窗口外（11-12），且只有 X 帖与二手报道、未入更新日志与文档；此前轮次未见，原因同上 |
| grokshelf「Grok Bot 1.4.0 update」（约 12-01） | 不收：更新日志的逐条转述与详解，11-29 已判过同类（grokshelf 1.3.0 总结） |
| i10x.ai「Grok Bot Event Triggers: Which Routines to Switch」 | 不收：依据更新日志与 X 帖的二手分析与自行换算，无自己的实测 |
| grokati.com「Grok Bot now acts on events instead of schedules」（12-01） | 不收：X 帖聚合，自述来源仅为官方 @bot 帖与员工帖 |
| dev.to「Grok Bot 1.4.0: Your Bot Now Acts When Things Happen」（manlybeachlabs，12-02） | 不收：更新日志巡览，无自己的实测 |
| top5apps.ai Grok Bot 单品页（12 月更新） | 不收：案头整理，引 Claire Vo 等二手评测，无自己的实测；其五款横评属 industry，已收 |
| ailyre 事件触发器简报（12-02） | 不收：AI 聚合简报，依据 X 帖 |
| crosswalk.to Grok Bot 目录页、apidir.dev 更新聚合 | 不收：工具目录/更新聚合页，无自己的实测 |
| synaptic-plunge 播客「Can Your Grok Bot Work While You're Away?」（12-02） | 不收：AI 生成播客，无文字稿 |
| omniakey、aiprimetech Grok 4.8 文（12-02–12-03） | 不收：模型新闻，按模型原则不收；Grok 4.8 仍无官方发布 |
| HN Algolia「Grok Bot」 | 窗口内无新帖；11-25 的 agentconnect.md 一文已于 11-28 判不收 |

## 2026-12-05（10:16 轮次）

| 资料 | 判断 |
| --- | --- |
| Stacktree「Grok Bot explained: what it is, what it costs, and what it can reach」（Steve Smith，08-20 发布、10-02 更新） | 收：窗口外补收。两次一手测试：8-20 无插件、无密钥、无集成发布页面（服务器记录确认 6.6 KB 文件、24 小时过期，成品页仍可访问）；10-02 自定义 MCP 连接器接入（OAuth 登录、"29 tools, Added" 审批卡、8787 端口回调）；作者为 Stacktree 创始人，文中含自家产品推广，收录说明已注明；插件市场一节讲 Grok Build，不属 Grok Bot |
| 更新日志 v1.7.0（12-03） | 无新版本：新地址页首仍标 Updated Dec 3，最新仍为 v1.7.0；RSS 亦无新桌面条目 |
| grok.com/news | 窗口内无新 Grok Bot 稿：60 个 slug 核对，Grok Bot 专稿均为已收旧稿 |
| grok.com/guides/bot | 无新 slug：39 个链接核对，best-practices 已收，其余为按岗位指南或分类页 |
| docs.grok.com 31 页原文 | 词级比对无实质变化：差异仅为链接文字（"Plans and billing" 改 "How much does Grok Bot cost?"）、Cursor 旧称清理（faq、computers、files-and-results、identity-and-access、okta-fastpass 各删一处）、缩写展开；proxies 页首多出的 "# Configure TLS-inspecting proxies" 为页面标题，旧存档未收标题，非内容变化；chat-and-collaboration 的 "much cost" 为新链接文字所致；不更新原文 |
| docs.grok.com 侧边栏 | 仍 34 个链接 = 已收 31 页 + 不收的 deep-links、mobile、troubleshooting，无新页 |
| grok.com/release-notes | 无新一期：页首仍为 Grok 4.7 一期，Grok Bot 小节内容与 12-01 轮次所见相同，是否按小节收仍待 Sky 决定 |
| learn.grok.com 最佳实践文章页 | 仍取不到全文：静态 HTML 为 JS 空壳，"Best Practices" 出现 0 次，本轮未收 |
| 更新日志 RSS 移动端条目 | 遗留待决定：最新仍为 iPhone／Android 1.30.0（12-04），是否另收仍待 Sky 决定 |
| 模型选择（Musk 12-01 X 回复 "Yes"） | 不收：仍只有 X 回复与二手报道，未入更新日志（最新仍 v1.7.0）与文档（faq 仍称无模型选择器）；soundminds.ai FAQ 页、cellcog.ai 路由分析、hellobro.ai 更新汇总、botworksjapan X 帖聚合、techcityauthority、aicrier 均不收 |
| 用量额度提升（Sam Sokolin X 帖，11-26） | 不收：仍未入更新日志与文档；X 帖与二手报道不单独收 |
| 群聊只读 | 仍等更新日志或文档确认：官方口径仍自相矛盾 |
| botgrades.com Grok Bot 评测（12-03 更新） | 不收：自述 "not hands-on lab testing"，依据官方规格、第三方报道与应用商店反馈打分，无自己的实测 |
| continuumcode.ai Grok Bot 详解（11-30 更新） | 不收（维持 12-03 判断）：依据官方文档整理的案头介绍，无自己的实测 |
| vellum.ai、agentatlas.org、i-scoop.eu Grok Bot 详解 | 不收：依据官方文档整理的案头介绍，无自己的实测；i-scoop 为 86 天前旧文，窗口外 |
| aliakbarfakhri.com 七日评测、sortwell.net 评测 | 不收（维持 12-01 判断）：前者夹带自家产品推广、无可核实证据；后者工具站评测、无可核实的实测过程 |
| grokbotschool.com Grokbot 评测（12-01 更新） | 不收（维持 12-03 10:16 判断）：粉丝站依据 Reddit 帖子整理的问答，无自己的实测 |
| HN Algolia「Grok Bot」 | 窗口内无新帖；最新仍为 11-25 的 agentconnect.md 一文（已判不收） |

## 2026-12-04 增量收集

| 资料 | 判断 |
| --- | --- |
| 更新日志 v1.7.0（12-03） | 无新版本：新地址 `grok.com/product/bot/changelog` 页首仍标 Updated Dec 3，最新仍为 v1.7.0；RSS 最新条目亦为 1.7.0（「Routine dialog, saved logins, and easier updates」），其后无新条目 |
| grok.com/news | 窗口内无新 Grok Bot 稿：列表页 59 个 slug 中 Grok Bot 专稿均为已收旧稿；CDX 查 12-01–12-04 的新 slug 为 composer-2-5、cursor-is-now-grok-build（Grok Build）、grok-4-5-everywhere（模型新闻）、grok-1212（实为 2024-12-12「Bringing Grok to Everyone」旧文重抓，非 Grok Bot）；workflows（2026-07-23）、agent-dashboard（2026-06-15）为 Grok Build 旧文，grok-automations（2026-07-16）为 Grok 旧文，均不收 |
| docs.grok.com 32 页原文 | 词级比对（去大小写、分组标签、链接地址）无实质变化：17 页有差异，均为站点级措辞——分组标签插入（「teams and enterprises」「reference」）、「Cursor dashboard」改称「dashboard」、链接文字「Plans and billing」改「How much does Grok Bot cost?」、缩写展开（doesn't→does not）、列表序号与代码块标注；faq 删去「See Plans and billing」跨页链接句（上轮已记）；不更新原文 |
| docs.grok.com 侧边栏 | 仍 34 个链接 = 已收 31 页 + 不收的 deep-links、mobile、troubleshooting，无新页；旧 cursor.com「work」页已并入 bots，不另处理 |
| grok.com/release-notes | 无新一期：页首仍为 Grok 4.7 一期，无 Grok 4.8 内容，Grok Bot 小节内容与 12-01 轮次所见相同，是否按小节收仍待 Sky 决定 |
| x.ai 新闻与指南 | 窗口内无新 slug（CDX 12-01–12-04；x.ai/news 现 308 跳转，指南 CDX 本轮返回空结果） |
| 更新日志 RSS 移动端条目 | 遗留待决定：RSS 仍含 iPhone 1.28.0（11-29）与 Android 1.28.0（11-30）两条移动端条目，已收页只覆盖桌面端版本；是否另收、如何与桌面页分开，待 Sky 决定 |
| 用量额度提升（Sam Sokolin X 帖，11-26） | 不收：仍未入更新日志（最新仍 v1.7.0）与文档；X 帖与二手报道不单独收。附带注意：cellcog.ai 称「builders have posted two usage increases」，未见第二起的官方出处，仍只按 X 帖处理 |
| 群聊只读 | 仍等更新日志或文档确认：官方口径仍自相矛盾。附带注意：fluf.bot 称 11-12 上线了关闭后台 check-in 的设置（默认开启），该说法未见于更新日志与文档，不单独收，列为核查线索 |
| fluf.bot「Grok Bot review (2026): what works, what doesn't」（11-27 核查） | 不收：竞品厂商（Fluf，自营本地智能体）的案头评测，自述「checked 27 November 2026 against xAI's public pages and docs」，无自己的实测；全文以官方文档、TechCrunch 与 The Next Web（NewCore 事件）为据，结尾为自家产品下载引导；所引事实均已被已收资料覆盖 |
| cellcog.ai「Is Grok Bot Worth It? The Verdict After Grok Bot 1.0」（12-02 更新） | 不收：竞品厂商（自承在做 CellCog）的分析，依据公开记录与论坛帖整理，无自己的实测；12-02 更新只补了已覆盖的 1.0、事件触发器与用量变化 |
| grokshelf.com「Grok Bot 1.4.0 update」（约 12-01）、「Grok Bot 1.5.0 and 1.6.0 update」（约 12-02） | 不收：更新日志的逐条转述与详解，11-29 已判过同类（grokshelf 1.3.0 总结）；所引 @bot 帖与 HR 例程 94% 节省 tokens 的例子未入更新日志，不另收 |
| top5apps.ai Grok Bot 单品页（12 月更新） | 不收（维持 12-03 10:16 判断）：案头整理，引 Claire Vo 等二手评测，无自己的实测；其五款横评属 industry，已收 |
| aliakbarfakhri.com 七日评测（10-08 发布，12-01 更新） | 不收（维持 12-01 判断）：站内夹带自家产品推广与导流链接，所谓七日实测无可核实证据 |
| weuseapps.com「Grok Bot Review: How We Use It」 | 不收（维持 12-03 22:16 判断）：应用目录站评测页（商店数据），无可核实的实测过程 |
| HN Algolia「Grok Bot」 | 窗口内无新帖；最新仍为 11-21 的 Timeline 一文（已收，community） |

## 2026-12-04（22:16 轮次）

| 资料 | 判断 |
| --- | --- |
| 官方指南「Best practices for building team Bots」（Eric Zakariasson，12-03） | 收：团队成员的一手搭建复盘，内部最热门 Team Bot（为各部门开通账号与订阅）的五步做法（MCP 防护、onboarding skill、行为 skills、dogfooding、Slack 支持频道飞轮）；5 张动图超限改链接行，流程图 PNG 已下载 |
| Latent Space「Deep Dive on Grok Bot 1.0」（12-03，63 分钟） | 收（★）：核心团队第一手长篇访谈（Lauren Tan、Matt Palmer），会议 Bot、双 Bot 接力、SkillOpt 与技能评估、11,000 PRs；节目说明全文存档，VTT 文字稿与音频未一并存档 |
| 指南迁移 grok.com/guides/bot | x.ai/bot/guides 现 301 跳 grok.com/guides/bot，列表 39 个链接；新 slug 中 best-practices 已收，其余 8 个（admins、granola、managing-a-medical-editing-portal、seo-and-aeo、video-editing、hiring-team-bots-for-marketing、how-to-use-ai-for-sales-prospecting-to-scale-gtm-outbound、founders，11-30／12-03）均为按岗位指南，不收；templates-for-grok-bot 已在库（2026-09-08） |
| learn.grok.com（Grok University） | 新发现官方学习站（Thought Industries，21 门课，11 项 Grok Bot 相关：Best Practices 文章、Admins／Support／Enterprise／Financial Services／GTM 网络研讨会、Marketing 与 Intro 课程等）；课程页需 JS、内容多为按岗位，Best Practices 文章页暂未取到全文，本轮未收，记为新渠道 |
| 更新日志 RSS iPhone／Android 1.30.0（12-04） | 不收（维持待决定）：移动端条目是否另收仍待 Sky 决定；内容为 Apple Health 接入、航班搜索、购物车、资金卡片、全屏消息编辑等 |
| 更新日志桌面端 | 无新版本：最新仍为 v1.7.0（12-03），页首仍标 Updated Dec 3 |
| grok.com/news | 窗口内无新 Grok Bot 稿：60 个 slug 核对，Grok Bot 专稿均为已收旧稿 |
| docs.grok.com 31 页原文 | 词级比对无实质变化：12 页完全相同，其余差异均为分组标签、页标题、链接文字（cursor.com/dashboard 改 grok.com/dashboard）、缩写展开与列表序号；faq 删去的「Plans and billing」跨页链接与「see link SuperGrok for Grok Bot」句为上轮已记的链接清理；proxies 初查的 +144 词为比对脚本 bug（先去 URL 再去链接，残留 `[text](` 吞掉了存档首段），修正顺序后差异仅为分组标签与缩写展开，不更新；今后比对先去链接再去 URL |
| grok.com/release-notes | 无新一期：仍为 Grok 4.7 一期，Grok Bot 小节内容不变，是否按小节收仍待 Sky 决定 |
| x.ai 新闻与指南 CDX | 本轮临时离线（503）；新闻以 grok.com/news 列表页为准，指南以 grok.com/guides/bot 列表页为准 |
| digitalapplied「Grok Bot Connects to Shopify, Google Ads and Your Books」（12-03） | 不收：已收官方小企业连接器稿的二手改写，无新信息 |
| grokbotwiki「What's new in Grok Bot 1.7」（12-03 更新） | 不收：更新日志的逐条转述与详解，无自己的实测 |
| swarm.school「Grok Bot Updates December 2026」 | 不收：更新日志聚合页，12-04 条目均出自 RSS 移动端 1.30.0 与已收 1.7.0，无自己的实测 |
| botworksjapan 1.4.0–1.6.0 一文（12-01） | 不收：更新日志与 X 帖的整理，已收更新日志为准 |
| grokati 事件触发器文（12-01） | 不收：X 帖聚合（12-03 已判） |
| grokbot.guru「Grok Bot Q&A answered」（Matt Palmer 与 Lauren Tan 11-20 直播整理） | 不收：独立粉丝站依据 YouTube 字幕改写的问答指南，非文字稿，页面无发布日期，自承只覆盖 86 分钟直播的一部分且无自己的实测；与本轮新收的 Latent Space 访谈内容多有重叠 |
| aiwire.ai 免费微课、Brock Mesarich 油管全课程 | 不收：第三方课程整理，无一手实测 |
| 用量额度提升（Sam Sokolin X 帖，11-26） | 不收：仍未入更新日志（最新仍 v1.7.0）与文档；X 帖与二手报道不单独收 |
| 群聊只读 | 仍等更新日志或文档确认：官方口径仍自相矛盾 |
| HN Algolia「Grok Bot」 | 窗口内无新帖；最新仍为 11-21 的 Timeline 一文（已收，community） |

## 2026-12-03（22:16 轮次）

| 资料 | 判断 |
| --- | --- |
| 更新日志 v1.7.0（12-03） | 更新已收页：例程对话框（标题为例程名、页脚 Delete／Pause 或 Resume／Edit）、个人 Bot 的例程可用已保存的登录信息、Team Bot 分析新增 Unique users 与 New users 卡片；改进含结账流程（订单卡先定必填项与总额、按 Pay 指定方式付款、银行核查失败后等用户再点 Pay）、酒店与租车最多三项对比、Tailscale 连接先检查再给连接卡等；另有约 30 条修复。取文依据官方 RSS 全文（已用 v1.6.0 条目核对与页面内容一致）；页首改为 Latest v1.7.0；译文覆盖到 v1.6.0，v1.7.0 待补译 |
| grok.com/news | 窗口内无新 Grok Bot 稿：逐个核对 25 个候选 slug 的 datePublished，Grok Bot 专稿 incident-sweep（10-20）、data-bot（11-02）均已在库，其余为 Grok／Grok Build 旧稿；CDX 查 12-01–12-03 无新 slug（grok-1212、composer-2-5 等均为旧稿重新抓取） |
| docs.grok.com 32 页原文 | 词级比对（去链接地址）无实质变化：chat-and-collaboration 与 computer-and-apps 的差异仅为链接绝对地址改相对地址与标题大小写；faq 一处跨页链接被删（“See Plans and billing”句）；computers、files-and-results、get-started、identity-and-access、okta-fastpass、settings-and-notifications 的差异仅为 Cursor 旧称残留与链接文字改动（“Plans and billing”→“How much does Grok Bot cost?”）；proxies 仅缩写展开与列表序号。另：.md 版本现统一用相对链接，属站点迁移后的格式变化，不更新原文 |
| grok.com/release-notes | 无新一期：页首仍为 Grok 4.7 一期，Grok Bot 小节内容与 12-01 轮次所见相同，是否按小节收仍待 Sky 决定 |
| x.ai 新闻与指南 | 窗口内无新 slug（CDX 12-01–12-03）；指南 CDX 无新 slug |
| 更新日志 RSS 移动端条目 | 遗留待决定：RSS 含 iPhone 1.28.0（11-29）与 Android 1.28.0（11-30）两条移动端条目（语音通话、试穿、Vault 购买等），已收页只覆盖桌面端版本（69 个版本）；移动端条目是否另收、如何与桌面页分开，待 Sky 决定 |
| 用量额度提升（Sam Sokolin X 帖，11-26） | 不收：仍未入更新日志（最新 v1.7.0）与文档；X 帖与二手报道不单独收 |
| 群聊只读 | 仍等更新日志或文档确认：官方口径仍自相矛盾 |
| donotifys.com「Grok Bot Review 2026」（11-30 发布、12-04 更新） | 不收：自承做 DoNotify（Grok Bot 电话提醒插件）故“not neutral”，其余内容自述依据官方文档、Lenny／ChatPRD／Nate 的评测与论坛用户反馈整理，无自己的实测；属二手综合 + 自家产品推广 |
| weuseapps.com「Grok Bot Review: How We Use It」 | 不收：应用目录站评测页（版本 1.19.1、1,400 条评论等商店数据），无可核实的实测过程 |
| continuumcode.ai「Grok Bot review 2026: what 1.0 is like to use」（08-22 发布、11-30 更新） | 不收：作者自述“written from the public record”（官方文档、发布稿、HN 帖、他人拆解），无自己的实测，且自承在做竞品；11-30 更新只补了已覆盖的 1.0 与套餐事实 |
| aliakbarfakhri.com 七日评测（10-08 发布，12-01 更新） | 不收（维持 12-01 判断）：站内夹带自家产品推广与导流链接，所谓七日实测无可核实证据 |
| HN Algolia「Grok Bot」 | 窗口内无新帖；11-25 的 agentconnect.md 一文已于 11-28 判不收 |
| rebbel.ai「Best Grok Bot Guide for Small Businesses」（12-04） | 不收：依据官方资料整理的指南，无自己的实测 |
| ai-best-search.com Grok Bot 工具站页 | 不收：工具目录站页面，无实测与新信息 |
| neurobober.com 12-02/12-03 Grok Bot 汇总 | 不收：二手汇总（1.7.0 与连接器等），无新信息 |
| everpod.ai Grok Bot 指南 | 不收：依据官方资料整理的指南，无自己的实测 |
| aibotplay.com 四产品比较（Grok Bot / dots / Claude Duet / Meta Muse） | 多产品比较，属 industry 范畴，已报主对话 |
| HN Algolia「Grok Bot」（12-08 轮次） | 窗口内无新帖；12-03「How do people feel about Grok bots」仅 1 条评论，无实质内容；11-30 Show HN: Prism（开源替代品）按收录范围不收 |

## 2026-12-09（10:16 轮次）

| 资料 | 判断 |
| --- | --- |
| 更新日志 v1.9.0（12-08） | 无新版本：新地址 `grok.com/product/bot/changelog` 页首标 Updated Dec 8，最新仍为 v1.9.0；RSS 最新条目亦为 1.9.0（「In-chat cart, flight details, and Connect apps」）；页内 70 个版本与已收页一致 |
| grok.com/news | 窗口内无新 Grok Bot 稿：60 个 slug 核对，Grok Bot 专稿均为已收旧稿 |
| grok.com/guides/bot | 无新 slug：39 个链接核对，best-practices 已收，其余为按岗位指南或分类页 |
| docs.grok.com 33 页原文 | 词级比对无实质变化：差异仅为链接文字（"Plans and billing" 改 "How much does Grok Bot cost?"）、Cursor 旧称清理（computers、identity-and-access、okta-fastpass 各删一处）、缩写展开、proxies 页首标题与列表序号；tag-on-x 表格措辞改写（未连 Bot 时的回复文案与下载地址改 grok.com/product/bot）12-08 已判无新事实，不更新原文 |
| docs.grok.com 侧边栏 | 36 个链接 = 已收 33 页 + 不收的 deep-links、mobile、troubleshooting，无新页；旧 docs-work 页已并入 bots，不再单列；mcp 页即已收的 docs-mcp-support（sourceUrl 为 /grok-bot/mcp） |
| grok.com/release-notes | 无新一期：页首仍为 Grok 4.7 一期，Grok Bot 小节内容与 12-01 轮次所见相同（SuperGrok Plus 可用、侧栏分区整理、审批 Always allow / Allow once / Deny、Cursor Project 徽章），是否按小节收仍待 Sky 决定 |
| learn.grok.com 最佳实践文章页 | 仍取不到全文：静态 HTML 为 JS 空壳，"Best Practices" 出现 0 次，本轮未收 |
| presencedigital.io「Our Review of Grok Bot: One Assistant, a Whole Team of Bots」（2026-12-05） | 不收：代理公司自述日常使用（博客草稿、每周买菜、找食谱、比价、订假），无可核实的测试过程（无日期、用量数字、任务时间线或截图），内容为通用感受与任务列举 |
| rebbel.ai「Grok Bot for small business」（12-04，12-08 复核） | 不收（维持 12-03 22:16 判断）：依据官方资料整理的指南，无自己的实测；所引事实均已被已收官方稿覆盖 |
| neurobober「Grok Bot 1.7 and Business Connectors」（12-06） | 不收：1.7.0 与小企业连接器官方稿的二手汇总，无新信息 |
| iacompa 小企业连接器文（12-02） | 不收：官方稿的改写/转述，无新信息 |
| grokshelf「Grok Bot 1.4.0 update」 | 不收（维持既往判断）：更新日志的逐条转述与详解 |
| softpyramid Grok Bot 更新页 | 不收：X 帖聚合页（Android 默认助手、Apple Health、用自己号码打电话、用量明细、Eight Sleep 连接器、iOS 小组件均为 12-04 @bot 或厂商 X 帖），未入更新日志与文档；其自述「截至 12-07 未入文档」的核对与本轮一致 |
| aliakbarfakhri 七日评测、top5apps.ai 单品页、techpilot.ai 评测 | 不收（维持既往判断）：前者夹带自家产品推广、无可核实证据；后两者工具站/聚合站评测，无自己的实测过程 |
| AgentMsgr 评测（12-05 更新） | 已收：12-06 轮次已按 12-05 新版覆盖原文、删除旧译文待重译；本轮核实页面仍为 12-05 版，无进一步更新 |
| HN Algolia「Grok Bot」 | 窗口内无新帖；12-09 Show HN: Lumbni（免费 Grok Bot 替代品）为开源替代品，按收录范围不收；12-08 Show HN: Hotline（手机接 Claude Code/Codex）与 Grok Bot 无关；12-03「How do people feel about Grok bots」仍仅 1 条评论，无实质内容 |
| 用量额度提升、模型选择、群聊只读等 | 不收：仍只有 X 帖与二手报道，未入更新日志与文档；新增线索（Android 默认助手、用量明细、iOS 小组件）同为 X 帖，继续不收 |
| 更新日志 RSS 移动端条目 | 遗留待决定：最新仍为 iPhone／Android 1.30.0（12-04），是否另收仍待 Sky 决定 |

## 2026-12-10（10:16 轮次）

| 资料 | 判断 |
| --- | --- |
| 更新日志 v1.10.0（12-09） | 无新版本：页首标 Updated Dec 9、Latest 1.10.0、71 releases，RSS 首条仍为 1.10.0（pubDate Wed, 09 Dec 2026），与已收页一致；移动端最新仍为 iPhone／Android 1.30.0（12-04），是否另收仍待 Sky 决定 |
| grok.com/news | 窗口内无新 Grok Bot 稿：60 个 slug 核对，Grok Bot 专稿均为已收旧稿；the-total-economic-impact-of-grok-build（12-07）为 Grok Build 研究稿，不收 |
| grok.com/guides/bot | 新见 4 个销售类 slug（ai-buying-signals-outbound、ai-lead-enrichment、ai-sales-email-automation、ai-sdr-agent-templates），均为按岗位指南，按收录范围不收；其余无新通用指南 |
| docs.grok.com 33 页原文 | 词级比对无实质变化：差异仅为 Cursor→Grok Build 改名、链接文字、缩写展开与分组标签；overview 章节重排、预置 Bot 名单微调（dateModified 12-08）前轮已比对、未更新，本轮维持；侧边栏 36 个链接 = 已收 33 页 + 不收的 deep-links、mobile、troubleshooting，无新页 |
| grok.com/release-notes | 无新一期：仍为 Grok 4.7 一期，Grok Bot 小节内容不变，是否按小节收仍待 Sky 决定 |
| learn.grok.com | 目录页仍为 JS 渲染，最佳实践文章页取不到全文，本轮未收 |
| teslanorth、grokshelf、botworksjapan、superintelligenceone、smfclearinghouse、agentbreakingchanges、emergent.fm、aicrier、grokbotwiki 的 1.10.0 文（12-09/12-10） | 不收：均为已收更新日志 v1.10.0 的转述/汇总，自述未实测或无新信息（teslanorth 引 Eric Zakariasson 的 X 帖称 12-09 开始推送，与更新日志日期一致，无新事实） |
| i10x.ai「Grok Bot Persistent Agents: Bot Teams After 1.9.0」（12-09） | 不收：以 LangChain 白皮书清单对照已收更新日志条目，自述未实测 20 条消息上限，无新信息 |
| LangChain「Building Persistent Agents」白皮书（12-08） | 转 industry 候选：多产品概念资料（将 Grok Bot 与 Muse、Dots、Claude Duet、Instinct 等并列为 persistent agents 例子，提出四特征与治理问题），不属 grok-bot 单产品目录，本轮未建页，报主对话由 industry 轮次判断 |
| HN Algolia「Grok Bot」 | 窗口内无新帖；最新仍为 12-09 Show HN: Lumbni（开源替代品，按收录范围不收） |
| 用量额度提升、模型选择、Android 默认助手、用量明细、Eight Sleep 连接器、用自己号码打电话、iOS 小组件等 | 不收（维持既往判断）：仍只有 X 帖与聚合站，未入更新日志与文档 |

## 2026-12-13（10:16 轮次）

| 资料 | 判断 |
| --- | --- |
| 更新日志 v1.11.1（12-11） | 无新版本：RSS 首条仍为 1.11.1（Fri, 11 Dec 2026），其后为 1.10.2 与 Android 1.31.0（均 12-10）；页内 iMessage／Link phone 出现 0 次 |
| grok.com/news | 窗口内无新 Grok Bot 稿：列表 publishDate 最新为 12-10 IDC MarketScape（product=build）、12-07 与 12-04 亦为 Grok Build 稿；Grok Bot 专稿最新仍为 12-02 小企业连接器（已收） |
| docs.grok.com sitemap | 43 个 URL（grok-bot 41 页 + x-subscription 2 页），lastmod 无一晚于 2026-12-10，无新页、无原文更新 |
| grok.com/guides/bot | 无新通用指南：所列新增 slug 均为销售类按岗位指南（account-research、ai-competitive-intelligence、ai-inbound-lead-scoring、ai-sales-coaching 等），按收录范围不收 |
| grok.com/release-notes | 无新一期：仍为 Grok 4.7 一期，Grok Bot 小节内容不变，是否按小节收仍待 Sky 决定 |
| learn.grok.com | 目录页仍为 JS 渲染，Best Practices 出现 0 次，取不到全文，本轮未收 |
| iMessage「Link phone」渐进推送（12-12 X 帖，botworksjapan／aicrier 汇总） | 不收（维持上轮判断）：本轮复查 changelog、docs sitemap、news、guides 均无 iMessage／Link phone，未入官方渠道；入 changelog／docs／news 则收并标 ★ |
| 餐厅实时空位与一键预订（12-12 @bot 官方 X 帖，teslanorth 同日报道，elonnn／botworksjapan／allgrokbot 转述） | 不收：只有官方 X 帖与二手报道，未入 changelog／docs／news（1.10.2／1.11.1 仅有餐厅预订相关的改进／修复条目，已在已收更新日志内）；与 iMessage 同为下轮重点复查，入官方渠道则收并标 ★ |
| Google Play 下载量破 500 万（社交帖转述，tickline 12-12 简报） | 不收（维持上轮判断）：非官方披露，无官方用户规模数据 |
| 12-12 Bot computer 故障（00:28–03:22，tcping 状态聚合转述官方状态页） | 不收：故障状态聚合，无一手分析（同 12-10 故障口径） |
| studygrokbot 12-12 期（Point and Chat 汇总）、agentready 12-12 插件目录、skribe Bot Takes 12-13 播客 | 不收：前两者为更新日志／X 帖汇总与插件目录聚合，无一手实测；播客无官方文字稿 |
| purist.online「Claude Duet vs Grok Bot」（12-11 核查） | 多产品案头对比（自述依据官方页面整理，无实测），属 industry 范围，报主对话，不建 grok-bot 页 |
| 9to5Mac 12-12 Apple Watch 应用盘点、12-09 Mac 应用盘点 | 不收：已收 Apple Watch 报道（12-10）的盘点复述，无新信息 |
| basenor Tesla Holiday Update 文（12-13 更新，称车内 Grok Bots 可发短信） | 不收：配件商店博客的二手转述，且车内 Grok 与 Grok Bot 产品的关系未见官方 Grok Bot 渠道确认 |
| top5apps 单品页、agentmsgr 评测、neurobober、hokai、mrtech、gaodong、seo.whoops、research.sorrycc 等 | 不收（维持既往判断）：案头整理／更新日志转述／SEO 指南，无新的可核实一手实测 |
| HN Algolia「Grok Bot」（search_by_date） | 窗口内无新帖；最新仍为 12-09 Show HN: Lumbni（开源替代品，按收录范围不收） |
| 更新日志 RSS 移动端条目 | 遗留待决定：最新仍为 Android 1.31.0（12-10），是否另收仍待 Sky 决定 |

## 命名约定

- x.ai 新闻：`<日期>-<slug>`；指南：`<日期>-guide-<关键词>`；Cursor 文档：`<收集日期>-docs-<页名>`；docs.x.ai 文档：`<dateModified 日期>-xai-docs-<页名>`；更新日志：`<最新条目日期>-changelog`；帮助页：`<收集日期>-help-<页名>`。
