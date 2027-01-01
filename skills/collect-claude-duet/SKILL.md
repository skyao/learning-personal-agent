---
name: collect-claude-duet
description: 收集 Claude Duet（Anthropic）的资料时使用：Claude Duet 的官方渠道、抓取方法、收录范围与已知问题。与 collect-sources 配合使用，通用流程与页面规则见 collect-sources。
---

# 收集 Claude Duet 资料

通用流程、页面模板与翻译规则见 `skills/collect-sources/SKILL.md`。本文件只记录 Claude Duet 特有的内容；与通用规则冲突时，以本文件为准。

## 状态

| 项目 | 值 |
| --- | --- |
| 产品目录 | `content/zh-cn/docs/claude-duet/` |
| 发布日期 | 2026-10-21（研究预览，美国 Pro、Max、Ultra，候补名单） |
| 最后收集日期 | 2027-01-01（11:16轮：新收2篇——官方隐私事件页★（聊天标题误发Sift，页面显示2027-01-01，Duet受影响面2026年9–12月）、Producing Paradise 12-30 Duet审计300聊天实测（社区，窗口内漏收补收）；batuhan.sh Claude iOS遥测文抓取失败、待下轮复查）；2026-12-31（美东22:25轮，即UTC 01-01 03:25，晚于23:16轮：窗口外补收2篇——9to5Mac 12-12 Duet支持CarPlay（媒体）、Accenture日本员工 12-07 Duet与Claude Code搭配实测★（社区，逐条区分官方/试过/Duet自述）；batuhan.sh 12-30 连接失败未收；官方更新日志仍至12-21）；2026-12-31（23:16轮：窗口内无新一手资料，补收Android Police 12-26 Duet 60小时实测（媒体，窗口外）；官方无新条目）；2026-12-31（11:16轮：新收Android Police 12-28语音记笔记实测，补收同作者12-20取代Gemini篇（含额度消耗数据）；官方无新条目）；2026-12-31（补齐 12-13 以来：新收 6 篇（模型/effort、保存登录官方 2，社区 4 其中 Medium 3 篇仅链接占位））；2026-12-13（22:16 轮次：新收 5 篇——媒体 1 篇（XDA Mahnoor Faisal 多日实测 12-13 ★ 候选，与 Dots 同作者对照、冲突提醒与 Morning Brief）、社区 4 篇（Medium Miura Acoustic 成本/速度对照 12-13，约耗 100 美元推广额度、云机闲置清环境；Medium Abysim 登录不保存与自建 MCP 12-13；Medium Ayush Girme 第二日 12-12；Moksa 台湾 Mac 版八情境 12-13，周额度预留约 20% 说法）；Medium 原站 403 均走作者 RSS 全文，Designlore 两日实测 RSS 无全文（付费墙）取不到不收；官方 changelog 最新 Duet 条目仍 12-10）；2026-12-13（10:16 轮次：新收 1 篇——媒体 1 篇（innovaTopia 山本達也日本开放后两日实测 12-13 ★，规则拒绝与「不读」规则、连接器无法只对 Duet 断开、Windows 入口、调用本地 Claude Code 只读交代仍写备忘、传话批准卡与官方博客说法出入，13 张配图已本地化；同作者 note.com 个人版同轮试用不另收）；官方无新文、活页无实质更新（changelog 最新 12-11 且无 Duet 条目，帮助页 dateModified 最新为 Mac 页 12-11，sitemap 仍只有发布文、安全隐私文、去候补文与 12-17 webinar 报名页，Academy 仅 use-claude-duet 教程）；12-17 webinar 未举行未建占位；Nate Herk 12-11 购物实测视频无文字稿、其 $1,000 单笔上限说法只有二手改写，不收，列遗留）；2026-12-12（22:16 轮次：新收 2 篇——媒体 1 篇（CyberQ 台湾开放首日四路提示注入实测 12-11 ★）、社区 1 篇（ComputingForGeeks Team 账号开场与管理员开关实测 12-11）；claude.com 无新 Duet 文章，changelog 最新仍 12-10 退出研究预览，12-17 webinar 未举行未建占位）；2026-12-12（10:16 轮次：新收 1 篇社区（AI Pathway Duet 接 Xero 实测 12-11，URL 添加的自定义连接器首次验证，厂商立场已注明）；活页无实质更新，12-17 webinar 未建占位）；2026-12-11（22:16 轮次：新收 2 篇社区（Coolkid 繁体实测、Medium 首日实测）；note.com きなもち丸 Duet 对 Muse 前后篇归 industry；Yonhap 英文版与韩文版同文不另收；Mac 安装页 dateModified 12-11 无实质变化不更新）；2026-12-11（10:16 轮次：新收 1 篇——社区 1 篇（DevelopersIO 12-11 日文实测：Duet 启动 Claude Code 云端会话，首次传话仍弹确认卡、与官方「无需每次许可卡」说法有出入）；官方 sitemap 与帮助页无上轮后新更新；去候补复述一批、Pear MCP 自家连接器落地页均不收；changelog 旧条目 Link 支付已被已收页覆盖、不补收）；2026-12-10（22:16 轮次：新收 5 篇——官方 4 篇（发布文 Work has a new rhythm 12-10 ★：退出研究预览取消候补、Pro/Max/Ultra/Team 150+ 国、Mac 应用、审批减少约三分之一、连接器 15,000+；changelog 条目 out of research preview，Team 12-17 自动开启；帮助页 Install and use Claude Duet for Mac 18942477；12 月推广额度页 18709048，每周 500 美元、至 2027-01-08）、社区 1 篇（vanja.io Duet 与 Claude Code 集成独立分析，作者未跑 Duet 会话、额度表为 11 月旧口径）；原文更新 6 处均实质改写、旧译文移除待重译——入门帮助页 17631495（153 国、Team 管理、数据删除）、产品页整页改版、安全隐私文（12-10 更新说明、浏览器接管、1Password 可用）、11 月推广额度页（Team Premium Fable 覆盖自 12-10）、Link 与 Shop Pay 页改写；放弃——9to5Mac/GIGAZINE/韩媒等官方发布复述、12-17 webinar 报名页不收（会后有文字稿再评）；新渠道：claude.com/changelog 独立条目页，帮助中心新页可能不在 ?q=duet 前 10；Team/Enterprise 口径冲突消解（Team 开放、Enterprise 私有 beta））；2026-12-10（10:16 轮次：新收 2 篇——社区 2 篇（Qiita warisuno 12-09 日文实测：Advent Calendar 每 3 小时盯守、无新帖不通知，只用手机经 Duet 建 ToDo 应用 PR，Duet 自称后台运行 Claude Code 但会话不在列表中，13 张配图已本地化；All Things Duet 案例活页，11-16 建页、12-10 更新快照：Duet 定时运营站点 27 天、31 篇文章、85 次提交，39 个会话记录合计约 4.605 亿 token，站长未署名、数字为站点自报，★ 候选）；官方既有页面无实质变化（changelog 12-07 至 12-09 条目均无 Duet，含 duet 的仍只有 10-21 研究预览；入门帮助页 dateModified 仍为 2026-11-26；推广额度页 lastUpdatedDate 仍为 2026-12-07；产品页开放地区与 FAQ 未变；sitemap 仍只有发布文与安全隐私文；Academy 仅 use-claude-duet 教程；帮助搜索仍为 10 条、无新 Duet 专门页；Susan Sly 实测 dateModified 仍为 2026-11-27）；HN 无新帖；Reuters Wayback 仍无快照；note.com ちまき先輩一周感想、Elisabeth Bromberg 周报 Duet 段、NewsCenter 推广额度综述、moregoodhours 指南、newruntime 分析、communeify／newsween「12-07 发布」误读均不收，见本轮判断记录）；2026-12-09（22:16 轮次：新收 1 篇——社区 1 篇（AI [re]Generation Substack 11-15 三周长测 ★，回填，漏邀参与者被主动发现、Duet 估算三周省约一周工作量、约 5 小时返工、周度复核后关闭 17 项任务；文中「仅限美国」一句在 11 月 25 日四国扩张后已过时，照录；取文经 Substack api/v1/posts/<slug> 取 body_html，与页面正文逐段核对一致））；2026-12-09（10:16 轮次：本轮无新资料；发布说明仍只有 10-21 Duet 条目；入门帮助页 dateModified 仍为 2026-11-26、原文逐行一致；推广额度页 lastUpdatedDate 仍为 2026-12-07、仅 Related Articles 变化；产品页无实质变化（开放地区仍为美国、印度、印度尼西亚、巴西、日本；FAQ 仍写 Team 与 Enterprise 尚未包含）；帮助搜索仍为 10 条、无新 Duet 专门页；Academy 仅 use-claude-duet 教程；Susan Sly 实测 dateModified 仍为 2026-11-27；Personal Finance 页 12-07 更新但 Duet 句未变；HN 无新帖；新见 vikasgoyal 指南、usefuturestack 工具页、aipathway 澳大利亚页、communeify 日报、llmodds 预测市场页、intelligence-synthesis 头条分析均不收；powerdrill.ai Dots vs Duet 对照（12-07）属 industry，已报父 agent；Reuters 与 Medium 六任务对照 Wayback 仍无快照）；2026-12-08（22:16 轮次：本轮无新资料；发布说明地址现 302 跳转至 claude.com/changelog，Duet 条目仅 2026-10-21 研究预览（已收）；入门帮助 dateModified 仍为 2026-11-26，推广积分帮助 lastUpdatedDate 仍为 2026-12-07；产品页国家与 FAQ 未变；帮助搜索仍为 10 条、无新 Duet 文；Academy 仅 use-claude-duet 教程；HN 无新帖；Susan Sly 评测 dateModified 仍为 2026-11-27；路透社上线稿 Wayback 仍无快照；Medium 六任务对照仍取不到，归 industry；i10x 限额文与 silentvalet 指南为已判不收的二手总结，tech-insider、techbytes、edition.business、communeify 不收）；2026-12-08（10:16 轮次：本轮无新资料；Forter 排名页新列入 Claude Duet（近 7 天与 90 天均不足 1%、均单 230 美元），见 industry 活页更新；powerdrill.ai 12-07 Dots vs Duet 案头对照无实测，Secmunch 12-06 六产品对照已收，不收；i10x.ai 用量重置文为已跟踪帮助页的二手摘要；silentvalet 指南、aiera.blog 11-25 扩围旧闻、techbytes/edition.business 10-21 发布改写，均不收）；2026-12-07（22:16 轮次：推广额度帮助页 18518702 原文更新——12-07 起 Max/Ultra 档推广额度覆盖 Duet 内 Claude Fable，Pro/Team 仍不覆盖，已按原文更新规则覆盖 original.md、旧译文移除待重译；其余官方渠道无新文（changelog 12-05/06/07 无 Duet 条目；入门帮助页 17631495 仍为 11-26 版；产品页开放地区未变）；Qiita hirokn Duet vs Muse 同题对照 12-01 属 industry，已交 industry）；2026-12-07（10:16 轮次：新收 1 篇——社区 1 篇（Medium Shane Duan 两周长测 12-07 ★，原站 403，取自作者 RSS 全文并与浏览器读取核对）；发布说明无 12-05/06/07 条目；帮助页 dateModified 仍为 11-26；产品页国家与 Team/Enterprise 口径无变化；itechify 11-30 指南为案头整理、agentpedia.codes 完整指南为用法汇编，均不收；Reuters 文与 Medium 四产品对照仍无全文）；2026-12-06（22:16 轮次：新收社区 1 篇——週末起業ラボ日文三日实测（12-04，ムラサキ，三件工作、定期执行到不了 GitHub，★ 候选）；官方既有页面无实质变化（入门帮助页 dateModified 仍为 2026-11-26、推广额度页 lastUpdatedDate 仍为 2026-12-04T19:51:06、产品页仅抽取格式噪声、开放地区仍为美国、印度、印度尼西亚、巴西、日本，FAQ 仍写 Team 与 Enterprise 尚未包含；发布说明最新条目仍为 12-04、无 12-05／06 条目；sitemap 仍只有发布文与安全隐私文两篇；Academy 只有已收教程及其语言版本；帮助中心 `?q=duet` 搜索 JSON 内 9 条结果均为已收或已判通用页、无新的 Duet 专门文章；Susan Sly 实测 dateModified 仍为 2026-11-27）；HN 窗口内无新帖；Reuters 仍暂不收（Wayback available 接口仍无快照））；2026-12-06（10:16 轮次：新收社区 2 篇——libecity 日文入门实测（12-02，贴入初始提示词收 32 条提案，12 张配图已本地化）、Start Ugly 英文一月杂事长测（12-05，Rob Jeffrey，盯守特定邮件、租约谈判多争 1,750 美元，★ 候选）；官方既有页面无实质变化（入门帮助页 dateModified 仍为 2026-11-26、推广额度页 lastUpdatedDate 仍为 2026-12-04T19:51:06、产品页仅抽取格式噪声、开放地区仍为美国、印度、印度尼西亚、巴西、日本，FAQ 仍写 Team 与 Enterprise 尚未包含；发布说明 12-01 至 12-04 新增条目均与 Duet 无关、无 12-05／06 条目；sitemap 仍只有发布文与安全隐私文两篇；Academy 只有已收教程及其语言版本；帮助中心 `?q=duet` 静态页无新的 Duet 专门文章 ID；Susan Sly 实测 dateModified 仍为 2026-11-27）；HN 窗口内无新帖；Medium 六任务对照已由 industry 侧收录（`industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks`），遗留结案；Inc. 上手实测已于 12-05 收录；Reuters 仍暂不收（Wayback 只有 401 抓取记录、原站仍 401））；2026-12-05（22:16 轮次：新收 4 篇（补收）——媒体 1 篇（Inc. Jason Aten Duet 实测 10-30 ★）、社区 3 篇（Nicholas Rhodes Duet 多日评测 11-08、The Deep View Jason Hiner Duet 对照实测+发言人答复 11-15、note.com やのたん Duet 首日实测 12-01）；官方既有页面无实质变化（入门帮助页 dateModified 仍为 2026-11-26、推广额度页 lastUpdatedDate 2026-12-04T19:51:06、产品页开放地区与 FAQ 未变、发布说明无 12-05 条目、sitemap 仍只有两篇、帮助中心 ?q=duet 仍 10 条、Academy 只有已收教程、Susan Sly 实测 dateModified 仍为 2026-11-27）；HN 窗口内无新帖；Medium 六任务对照与 Reuters 仍暂不收（本轮未复查））；2026-12-05（10:16 轮次：新收社区 1 篇——note.com 日文首次试用（12-02，Hiroaki，四项任务 18:14 交出、18:15–18:18 并行返回，8 张配图已本地化）；官方既有页面无实质变化（推广额度页仍为 12-04 更新版：推广期至 2027-01-08、总额上限 $3,500；入门帮助页 dateModified 仍为 2026-11-26、原文逐行一致；产品页仅抽取格式噪声，开放地区仍为美国、印度、印度尼西亚、巴西、日本，FAQ 仍写 Team 与 Enterprise 尚未包含；发布说明 273 条、最新 12-04，无 Duet 条目、无 12-05 条目；sitemap 仍只有发布文与安全隐私文两篇；帮助中心 `?q=duet` 仍为 10 条结果，无新的 Duet 专门帮助页；Academy 只有已收教程及其语言版本；Susan Sly 实测 dateModified 仍为 2026-11-27）；新见 aiera.blog 扩张文、oakmega.com 台湾指南、digestai.news 摘要、note.com 密码说明文与视频介绍文均不收，见本轮判断记录；HN 窗口内无新帖；Inc. 上手实测 Wayback CDX 仅有一条 403 抓取记录，仍取不到全文）；2026-12-04（22:16 轮次：本轮无新文章；官方推广额度页更新（推广期由 2026-12-31 延至 2027-01-08、总额上限 $3,000→$3,500，页面顶部新增更新说明，已按新版覆盖 original.md、旧译文移除待重译）；官方既有页面其余无实质变化（入门帮助页 dateModified 仍为 2026-11-26，产品页仅抽取格式噪声，发布说明 12-02 至 12-04 新增条目均与 Duet 无关，sitemap 仍只有发布文与安全隐私文两篇；帮助中心 `?q=duet` 仍为 10 条结果，无新的 Duet 专门帮助页；Academy 只有已收教程及其语言版本；Susan Sly 实测 dateModified 仍为 2026-11-27）；新见 intokened、aionpulse、aihot、briiidge 四篇 Verge 上手改写、vestra.ai 多产品对照（industry）均不收，见本轮判断记录；HN 窗口内无新帖）；2026-12-04（10:16 轮次：本轮无新资料；官方既有页面无实质变化（入门帮助页 dateModified 仍为 2026-11-26、原文逐行一致，推广额度页仅 Related Articles 区块变化，产品页仅抽取格式噪声、开放地区仍为美国、印度、印度尼西亚、巴西、日本、FAQ 仍写 Team 与 Enterprise 尚未包含，发布说明最新条目 12-02、无 Duet 条目，sitemap 仍只有发布文与安全隐私文两篇；帮助中心 `?q=duet` 搜索结果仍为 10 条，无新的 Duet 专门帮助页；Academy 只有已收教程及其语言版本；Susan Sly 实测 dateModified 仍为 2026-11-27）；新见 aistackdigest 评测、towardsaws 观点文、proprietorsguide 连接器目录 changelog、i10x.ai 额度重置文、dev.to mango7777 观点文均不收，见本轮判断记录；HN 窗口内无新帖）；2026-12-03（22:16 轮次：新收社区 1 篇——note.com 日文实务试用（12-01，x.takux2，语音优先三场景实测 + 设陷重现 17 分得 14 分，★ 候选）；官方既有页面无实质变化（入门帮助页 dateModified 仍为 2026-11-26、原文逐行一致，推广额度页仅 Related Articles 区块变化，产品页仅抽取格式噪声，发布说明 12-02 新增三条均与 Duet 无关，sitemap 仍只有发布文与安全隐私文两篇；帮助中心 `?q=duet` 10 条结果中新增 18704443 移动应用访问限制页与 11817273 聊天搜索与记忆页 12-03 更新，均为通用页、Duet 只顺带提及，不收；Academy 只有已收教程及其语言版本；Susan Sly 实测 dateModified 仍为 2026-11-27；新见 efficient.app 短评、Medium Codee X 综述、continuumcode.ai Grok Bot 案头分析均不收，见本轮判断记录）；2026-12-03（新收社区 5 篇——Zapier 上手实测（11-04，补收）、找找AI 中文一周邮箱实测（11-20，补收）、Kushal Banda 开发者长测（11-29）、Streamlined 长途开车试用（12-01）、Jovin 用量重置 1→4（12-02）；官方既有页面无实质变化（入门帮助页 dateModified 仍为 2026-11-26、原文逐行一致，推广额度页仅 Related Articles 区块变化、新增 Fable 模型相关文章与 Duet 无关，产品页开放地区仍为美国、印度、印度尼西亚、巴西、日本、FAQ 仍写 Team 与 Enterprise 尚未包含，发布说明 dateModified 仍为 2026-12-01、无 Duet 条目；sitemap 仍只有发布文与安全隐私文两篇；帮助中心 `?q=duet` 未见新的 Duet 专门帮助页；Academy 只有已收教程及其语言版本；Susan Sly 实测 dateModified 仍为 2026-11-27；Medium 六任务对照仍取不到全文（Wayback 仍无快照，属 industry 范围）；hongjennifer Substack 四产品对照全文已可经 API 取得，属 industry 范围，已报父 agent；Hugging Face Duet vs dots 对照属 industry 范围，已报父 agent；minds-at-work 综述、印度上线改写与 SEO 指南均不收，见本轮判断记录）；2026-12-02（22:16 轮次：本轮无新资料）；2026-12-02（10:16 轮次：新收媒体 1 篇——The Hindu BusinessLine 印度上线报道（11-25），含 Team 公开测试、企业私有测试的新事实，补收并修正上轮「扩张已被官方页覆盖」的不收判断；thebigant 线索核查结案，见本轮判断记录；官方既有页面无实质变化（入门帮助页 dateModified 仍为 2026-11-26、原文逐行一致，推广额度页仅 Related Articles 区块变化，产品页开放地区仍为美国、印度、印度尼西亚、巴西、日本、FAQ 仍写 Team 与 Enterprise 尚未包含，发布说明 dateModified 仍为 2026-12-01，12-01 新增条目为月度回顾耗时与 Claude for Apple Watch，与 Duet 无关；sitemap 仍只有发布文与安全隐私文两篇；帮助中心 `?q=duet` 未见新的 Duet 专门帮助页；Academy 只有已收教程及其语言版本；Susan Sly 实测 dateModified 仍为 2026-11-27；Medium 六任务对照仍取不到全文（Wayback 仍无快照，属 industry 范围）；新见 agentpedia.codes 指南、techbytes、smartscope 两篇、sideguysolutions、lite.dailyadvent、crowdfundinsider 均不收，见本轮判断记录；hongjennifer Substack 四产品对照（11-30）属 industry 范围，已报父 agent）；2026-12-01（22:16 轮次：无新资料；入门帮助页 dateModified 仍为 2026-11-26、原文逐行一致，推广额度页无实质变化（仅 Related Articles 区块），产品页无实质变化（开放地区仍为美国、印度、印度尼西亚、巴西、日本），发布说明 dateModified 变为 2026-12-01，12-01 新增条目为月度回顾耗时与 Claude for Apple Watch，与 Duet 无关；sitemap 仍只有发布文与安全隐私文两篇；帮助中心 `?q=duet` 未见新的 Duet 专门帮助页；Academy 只有已收教程及其语言版本；Susan Sly 实测 dateModified 仍为 2026-11-27；Medium 六任务对照仍取不到全文（Wayback 无快照、直接下载失败，属 industry 范围）；新见 Geeky Gadgets 评测、el-fondo、sintelligent、particle.news、smartscope.blog、thebigant 11-27 rollup 均不收，见本轮判断记录；thebigant 称 Team 管理员可开启 Duet 的说法无一手出处、与产品页 FAQ 冲突，列为下轮核查线索）；2026-12-01（10:16 轮次：无新资料；入门帮助页 dateModified 仍为 2026-11-26，推广额度页与产品页无实质变化；发布说明 11-30 新增条目为 Projects beta，与 Duet 无关；sitemap 无新文；Medium 六任务对照仍取不到全文（属 industry 范围）；Gadgets 360 12-01 称 Duet 已在印度进入研究预览，产品页已列印度为开放地区，不另收）；2026-11-30（22:16 轮次：新收官方 1 篇——Claude Academy 教程（页面无日期，按补收处理，date 取收集日期）；新发现官方渠道 Claude Academy（academy.claude.com），已补入官方渠道表；官方既有页面无实质变化（入门帮助页 dateModified 仍为 2026-11-26；发布说明 11-30 新增条目为 Projects beta，与 Duet 无关）；Medium 六任务对照全文仍取不到，继续遗留）；2026-11-30（10:16 轮次：无新资料；入门帮助页 dateModified 仍为 2026-11-26、推广额度页与产品页原文无实质变化、发布说明 11 月仍无 Duet 条目、sitemap 无新文；Medium 六任务对照仍取不到全文（已确认正确地址，属 industry 范围）；新见 ailimitwatch、ssdnodes 额度页、hey-julia.de 指南、automater.ai、aicodewith.ai 等均为二手整理或 X 帖转述，不收；官方 LinkedIn 月度回顾 Duet 一节只是发布复述）；2026-11-29（22:16 轮次：无新资料；入门帮助页 dateModified 仍为 2026-11-26、推广额度页与产品页原文无实质变化（差异为相关文章区块与抽取格式噪声）；发布说明 11 月新增条目（11-05／06／12／17／20／24）均无 Duet；digitalmatters 月度汇总未变，Claude Code 手机管控一点仍只有 Sutton 11-06 的 X 帖为源，不收；Medium 六任务对照实测全文取不到，暂不收；六产品两周实测一篇（Zoya Vasquez，11-13）属 industry 范围，已报父 agent）；2026-11-29（新收官方 2 篇、社区 3 篇：1Password 接入支持文档（11-05）、推广额度帮助页（11-23，每周 $500、总额最高 $3,000）、Susan Sly 四天实测对比（11-27）、TechRounder 安全分析（10-22，补收）、AI超元域中文实测复盘（10-29，补收）；入门帮助页与产品页无变化，发布说明 11 月仍无 Duet 条目；ssdnodes 的 1Password 说法已有 1Password 官方出处，核查结案）；2026-11-28（22:16 轮次：新收社区 4 篇——mikemurphy.ai 三端设置实测（11-25）、automateherlife 首日实测（按页面元数据记 11-11）、taylorarndt 盲人开发者拆解（11-13）、4spotconsulting 录屏实测（11-18，后半篇为自家推销）；官方无变化；ssdnodes 称 1Password 登录填充已可在 Duet 使用，未见官方出处，下轮核查官方帮助页）；2026-11-28（10:16 轮次：补收 2 篇——媒体 1 篇（The Verge 11-13 一周上手实测）、社区 1 篇（DEV 11-14 主动触发与控制权分析）；官方无新文）；2026-11-28（美东；增量：入门帮助页（11-26 修改）与产品页原文更新——开放地区扩大到印度、印度尼西亚、巴西、日本，入门页可由现有用户邀请、不再提 Team，按新版覆盖、旧译文移除待重译；新收官方 1 篇（托管浏览器如何标识自己的帮助页）、社区 2 篇（No Code MBA 上手、Natalie Walls 第一天）、行业综合 1 篇（AgentConnect 架构比较）；发布说明 11 月仍无 Duet 条目）；2026-11-10（增量：官方渠道无新稿，发布说明 11 月没有 Duet 条目；入门帮助页原文更新，按新版覆盖，旧译文移除待重译；媒体与社区未见新资料）；2026-11-06（第一轮 2026-11-05：官方 7 篇、社区 2 篇；2026-11-06 对照旧笔记补收官方 1 篇、社区 2 篇，行业综合 2 篇；媒体仍没有符合条件的） |
| 实测材料 | 用户确认没有（2026-11-05） |

从一开始就按新流程：原文存 `original.md`，资料页只写摘要与保留理由，不翻译。

## 收录范围

- Anthropic 的 Claude Duet 应用（研究预览）及其官方说明、帮助文档、发布说明条目。
- 同名的开源 GitHub 项目「claude-duet」与 Anthropic 无关，不收。
- Claude 本身、Claude Code、Cowork、Claude in Chrome 的资料不收；只有在说明 Claude Duet 如何复用它们（如 auto mode 分类器、Managed Agents 的凭证设计）时，作为背景在摘要中提及，不单独收。
- 模型资料（Claude Opus 5.5 系统卡等）按 collect-sources 的「模型资料的收录原则」判断：Claude Duet 固定使用 Opus 5.5，但系统卡若没有专门写 Claude Duet，不收。

## 官方渠道

| 渠道 | 地址 | 内容 | 抓取方法 |
| --- | --- | --- | --- |
| claude.com 文章 | `claude.com/resources/articles/<slug>`；用 `claude.com/sitemap.xml` 查找含 duet 的地址 | 发布文、安全隐私文 | 直接下载；正文到「## Related articles」为止，去掉分类、日期、阅读时长信息栏 |
| 产品页 | `claude.com/product/claude-duet` | 定位、连接器、模拟对话、FAQ | 直接下载；FAQ 的问题在 `<button>` 中，`extract.py` 会删掉 button，抽取前先 unwrap |
| 帮助中心 | `support.claude.com/en/articles/<id>`；搜索 `support.claude.com/en/?q=duet` | 入门、Link、Shop Pay 等 | 直接下载；日期取结构化数据的 `dateModified` |
| 合作方新闻稿 | 如 `stripe.com/newsroom/news/anthropic-and-stripe` | 合作方为 Claude Duet 发布的集成公告，含 Anthropic 方的引语 | 直接下载；放 `official/`，`publisher` 写合作方 |
| 发布说明 | `support.claude.com/en/articles/12138966-release-notes` | 只收 Claude Duet 条目，每条一页，`fidelity: 节选` | 直接下载 |
| Claude Academy 教程 | `academy.claude.com/tutorials/<slug>` | Duet 用法教程（2026-11-30 轮次新发现：Use Claude Duet to proactively handle your everyday tasks） | 直接下载；页面无发布日期，`date` 取收集日期并在 `dateNote` 说明 |

- claude.com 的 sitemap 里按「duet」过滤只能找到 Duet 专属文章。不点名 Duet 的通用文章（如 2026-11-13 的「Building always-on agents」）不会出现，要在检索结果和他人文章的参考文献里留意；按收录范围，没写 Duet 的不收。
- 帮助中心搜索 `?q=duet` 会列出只顺带提到 Duet 的通用帮助页（如 Personal Finance、托管浏览器标识）。逐篇用 `grep -i duet` 看提到的分量再判断。

anthropic.com 的 news 下没有 Claude Duet 页面（`/news/claude-duet` 返回 404），发布文在 claude.com。

## 媒体与社区检索

- 英文检索词：`"Claude Duet"`、`Anthropic Claude Duet agent`、`Claude Duet review`
- 中文检索词：`Claude Duet`、`Anthropic 主动 智能体`
- 「Duet」是常见词，检索时要带上 Claude 或 Anthropic。
- 检索结果里聚合站和 SEO 站很多（如 tech-insider.org、各种多语言转述站），按 source-types.md 判断，不收。
- 社区讨论可用 Hacker News 的 Algolia 接口检索：`hn.algolia.com/api/v1/search?query=%22Claude%20Duet%22&tags=story`；讨论区本身不收，用来发现被讨论的博客文章。

## 已知问题

- 发布说明条目只写「Pro and Max plans」，发布文、帮助文档和产品页写「Pro, Max, and Ultra」。
- 2026-11-28 起，入门帮助页写「isn't available on Enterprise plans yet」，不再提 Team；产品页 FAQ 仍写「Team and Enterprise plans are not included yet」。两处照录，不互相改。
- 印度市场 Team／企业接入口径冲突（2026-12-02 核查）：PTI 通稿与 The Hindu BusinessLine、Inc42、Analytics India Magazine、Moneycontrol、Gadgets Now（均为 11-25／26）称印度 Team 公开测试、企业私有测试；产品页 FAQ（12-02 核查仍未变）仍写 Team 与 Enterprise 尚未包含，Gadgets 360（12-01）亦只按产品页写 Pro／Max／Ultra。BusinessLine 一文已收录（media/2026-11-25-businessline-duet-india-team-beta），收录说明写明冲突，待官网页面更新后复核。
- 发布文文首有 2026-10-23 加入的说明框，链接到当天发布的安全隐私文。

## 媒体与社区的判断记录

已收的不再列出（以 `sourceUrl` 去重）。以下是判断过、没有收或待处理的，避免下一轮重复判断。

| 资料 | 判断 |
| --- | --- |
| The Verge「Anthropic takes on Muse with Claude Duet」（Jay Peters，2026-10-21）、9to5Google、MacRumors、BetaNews 的发布报道 | 不收：复述发布文，没有新信息 |
| Reuters「Anthropic unveils Claude Duet AI agent app」（2026-10-21） | 暂不收：原站返回 401，Wayback 没有快照；需要时请用户在浏览器中复制正文 |
| Inc.「I Tried Claude Duet. Its Best Feature Is Knowing When to Stop」（Jason Aten） | 暂不收：上手实测，值得收，但原站返回 403、Wayback 没有快照；需要时请用户在浏览器中复制正文 |
| runtimewire.com「Claude Duet uses Claude Code Routines for scheduled check-ins」 | 不收：约 180 词的转述，标题的说法在正文中没有依据，引用的「VentureBeast first-look」找不到 |
| 中文、日文媒体（INSIDE、iThome、TechNews 科技新报、财联社、凤凰科技、Gizmodo Japan 等）与各语言转述站 | 暂不收：据检索摘要判断为复述发布文，未逐篇打开核实；下一轮如有时间可抽查 |
| botsinproduction.com「I built a Claude Duet by hand a year ago」 | 未细看：Hacker News 上 1 分，暂不收 |
| myclaw.ai、eesel.ai、mindstudio.ai、DataCamp 等的「review」「explained」文章 | 不收：厂商或工具站的博客；myclaw.ai 自述依据发布周材料而非实测，其余据检索摘要判断，未逐篇打开 |
| digitalmatters.me「Claude Duet Update: What's New One Month In」 | 不收：帮助页与产品页变化的汇总，已收内容无新一手材料 |
| The Hindu BusinessLine、inc42 的印度扩张报道（2026-11-25） | 不收：印度/印尼/巴西/日本扩张已由凌晨轮次的帮助页与产品页更新覆盖 |
| ssdnodes 2026-11-28 综述（二次整理） | 不收；已核查结案：1Password 官方支持文档「Connect 1Password to Claude Duet」（2026-11-05）确认登录填充可用，已收录为官方资料；Anthropic 帮助中心未见 Duet 的 1Password 专门页面 |

| Medium「Two Weeks Running an AI Staff with Claude Duet」（Shane Duan，2026-12-07） | 收（社区）：两周长测，★ 候选；取文方法：原站 403、Wayback 无快照，改取作者 RSS（medium.com/feed/@shaneduan）的 content:encoded 全文（需先剥离 CDATA 包装再转 Markdown），并与浏览器读取的正文逐段核对一致；文内 1 张配图已本地化 |

## 对照旧笔记的判断（2026-11-06）

旧笔记 learning-ai-agent 的 Claude Duet 部分引用而本笔记没有的来源，逐条判断如下（上表已列的 Inc.、MacRumors 不重复）：

| 资料 | 判断 |
| --- | --- |
| Stripe「Stripe and Anthropic help entrepreneurs run their business inside Claude Duet」（2026-10-21） | 收：Link 钱包与 Stripe MCP 接入 Claude Duet 的官方说明 |
| Chris Alarcon「Claude Duet (2026): My First Day, Access, and Your Limits」（2026-10-29） | 收：Max 套餐第一天的上手记录；文首记有 10-30 的套餐改名（Max 5x 改为 Max，Max 20x 改为 Ultra） |
| ChatPRD「Claude Duet Is Beautiful. That Doesn't Make It My Go-To Agent.」（Claire Vo，2026-10-26） | 收：多项任务实测。Lenny's Newsletter 的同期节目页只是节目列表，不另收 |
| coocolab「Claude Duet 實測：我花 10 小時玩透」（Jimmy，2026-11-03） | 不收：标题说九件事，正文只列五点，大量卡片式套话，具体操作少，判断为 SEO 写法 |
| ChatPRD「Grok vs. Dot vs. Muse vs. Claude Duet」（Claire Vo，2026-10-29） | 收入 industry/community |
| 掘金「六周四家巨头入场：主动式 Agent 的架构长什么样？」 | 不收：转述官方说明，无实测 |
| TechTimes「Claude Duet Passed Safety Review, Then Accessed Georgia Paywall…」（2026-10-26） | 不收：事件出自 Axios，原文说是 Anthropic 内部统计项目中的 Claude，并非 Claude Duet，标题把两者混在一起；其余是对官方安全文的转述 |
| 帮助中心的记忆、用量限制、limit reset、连接器、Cowork 与 chat 页 | 不收：通用帮助页，讲 Claude Duet 的只有一两句，入门帮助页已写明（可搜索过往对话、共用记忆） |
| dnyuz「I tested every major AI agent for a day」 | 已收：是 WIRED 原文的转载，industry 中已收 WIRED 原文 |
| 帮助中心入门页的中文版 | 补进入门帮助页的 `altUrls` |
| claude.com/pricing、LinkedIn 套餐改名帖 | 不收：定价页没有提到 Claude Duet；改名的事实见 Chris Alarcon 一文 |
| Anthropic research 的 auto mode、Managed Agents、prompt injection、trustworthy agents 文章 | 不收：按收录范围只作背景 |
| Hacker News 讨论（item 50186455） | 不收：讨论区，所讨论的是已收的发布文 |
| nerdschalk、VentureBeast first-look、aiagentslibrary 的 Duet 评测、HUMAN Security「Sightline detects Claude Duet」 | 暂不收：原站 403 或只由脚本加载，Wayback 没有快照；HUMAN Security 的文章可能有新信息，需要时请用户在浏览器中复制 |
| YouTube 视频 3 个 | 不收：没有文字稿 |

## 2026-11-10 增量收集

12 个产品在同一会话里一次跑完（用户 2026-11-10 要求；「一个产品一个会话」的规则保留）。

| 资料 | 判断 |
| --- | --- |
| 入门帮助页 17631495 | 原文更新：限额重置改为按套餐发放（Pro 三次，Max 与 Ultra 一次），有效期改到 2026-12-15，新增「Claude Duet 中不提供 Personal Finance」 |
| 产品页 | 比对只差连接器 logo 文字，未覆盖 |
| Link by Stripe、Shop Pay 帮助页 | 未变 |

## 2026-11-28 增量收集

| 资料 | 判断 |
| --- | --- |
| 入门帮助页 17631495 | 原文更新（dateModified 2026-11-26）：开放地区加印度、印度尼西亚、巴西、日本；邀请可来自现有用户；不再提 Team；删去 Microsoft 365 一句。覆盖原文，移除旧译文 |
| 产品页 | 原文更新：页首与 FAQ 的开放地区同上，其余不变；改 original.md 的两句，移除旧译文 |
| 帮助页 18234133「How do Anthropic-hosted browsers identify themselves…」（11-04） | 收：点名 Claude Duet，说明它的托管浏览器带 `Claude-Agent` 标识，IP 公布在 `claude.com/.well-known/sail` |
| 帮助页 18185620「Use Personal Finance in Claude」 | 不收：只有一句「Claude Duet 中不提供 Personal Finance」，入门页已有 |
| claude.com「Building always-on agents」（William Hu，2026-11-13） | 不收（claude-duet 范围内）：Claude Platform 的开发者最佳实践，全文不提 Claude Duet。2026-12-05 用户决定收进 industry（`industry/sources/official/2026-11-13-building-always-on-agents`，products 留空） |
| No Code MBA「Claude Duet Review: What Happened When I Set It Up」（11-11） | 收：第一次设置的上手记录（导入、频道、Tasks、固定模型）；站点是课程与通讯站，文末有联盟链接声明 |
| Natalie Walls「My First Day with Claude Duet」（11-13） | 收：第一天的多项实测（迁移数据库、邮件替代方案、购物车停在结账），记了 $20 套餐用掉约 75% 的周限额；文末说明文章由 Claude 起草、作者审阅 |
| AgentConnect「How always-on agents split routing, execution, and permissions」（11-23） | 收入 industry/community：比较 dsh-superagent、Grok Bot、Claude Duet 等的路由与权限设计，含 Duet 预览账号的观察；作者是自家编排产品的团队，收录说明写明。有官方中文版，填 `altUrls` |
| Every「Vibe Check: Duet—Anthropic's Always-on Agent」（10-21，11-15 修改） | 暂不收：付费墙，静态页只有约 600 词的开头；Every 自述获得了提前试用。需要时请用户在浏览器中复制 |
| TechCrunch「Claude Duet app is Anthropic's bet on agents」（Ivan Mehta，10-22） | 不收：复述发布文；唯一的新说法是「面向专业人士和小企业」，没有引语 |
| techbytes.app「Claude's Duet agent is a little neurotic…」（11-14） | 不收：无第一人称，像是对他人上手报道的转写，没有出处 |
| VKTR、CXOToday、promptzone、kompozy.io、ai.joaoqueiros.com | 不收：发布复述或评论、聚合摘要、工具站评分页（kompozy 的 datePublished 写 2026-05-21，早于发布）、YouTube 视频的二手总结 |

## 2026-11-29 增量收集

| 资料 | 判断 |
| --- | --- |
| 推广额度帮助页 18518702「Claude Duet promotional credit」 | 收：11-23 至 12-31 的推广额度官方细则（每周 $500、总额最高 $3,000，Team 包含、Enterprise 不含）；页面未标发布日期，按推广起始日 2026-11-23 记 |
| 1Password 支持文档「Connect 1Password to Claude Duet」（11-05） | 收：合作方官方文档，确认登录填充可用；ssdnodes 线索结案 |
| 入门帮助页 17631495、产品页 | 无变化：入门页 dateModified 仍为 2026-11-26，原文与 11-28 存档一致；产品页正文无实质变化（仅抽取格式差异） |
| 发布说明 12138966 | 11 月仍无 Duet 条目，只有 10-21 的研究预览条目 |
| Susan Sly「Claude Duet Review」（11-27） | 收：四天一手实测 + 与 Muse、Grok 的三向对比表；以 Duet 为主，按 Aakash 一文惯例放 claude-duet/community |
| TechRounder「Claude Duet: Anthropic's Information Firewall for Agents」（10-22） | 收（补收）：独立安全架构深度分析，含四智能体审批对照与 17% 漏判率出处辨析；文中“1Password 即将推出”已被 11-05 官方文档取代 |
| AI超元域「Claude Duet 研究预览实测复盘」（10-29） | 收（补收）：中文实测复盘，视频时间戳逐段核对，附视频占位行 |
| rits.shanghai.nyu.edu（NYU Shanghai）「Anthropic Opens Claude Duet」（10-22） | 不收：发布复述，无新信息、无实测 |
| jc-aiwiki.pages.dev「Claude Duet Early Reviews」 | 不收：早期评测的二手汇编，所引内容多已收或为付费墙节选，无新一手材料 |
| atilab.io「Claude Duet vs Cowork」（11-26 核查） | 不收：按官方页面整理的二手说明，扩张事实已被官方页覆盖，无一手材料 |
| tbreak.com、Gadgets 360 的印度等四国扩张报道（11-25/26） | 不收：扩张已由 11-28 轮次的帮助页与产品页更新覆盖（与此前 The Hindu、inc42 同类判断一致） |
| dotsbot.co「Claude Duet preview adds India, Brazil, Indonesia, Japan」（11-28） | 不收：疑似 AI 生成的聚合站，内容已被官方页覆盖 |
| developerscodex.com「Claude Duet Expands to India…」（11-27） | 不收：二手整理，但其引用的官方推广额度帮助页（18518702）已另行收录；扩张与重置额度事实已被官方页覆盖 |
| TechTarget、SiliconANGLE、VentureBeat、Computerworld 的发布报道（10-21/22） | 不收：复述发布文，没有新信息（检索时重见，补记） |
| Karan Ahuja 的 X 帖（扩张公告，status 2125754729280192923） | 不收：单条社交媒体帖，实质内容已被帮助页与产品页覆盖 |
| Hacker News 检索 | 本轮无新帖；11-25 的 AgentConnect 一文已收（industry） |

## 2026-11-29（22:16 轮次）增量收集

| 资料 | 判断 |
| --- | --- |
| 入门帮助页 17631495 | 无变化：dateModified 仍为 2026-11-26，原文与 11-28 存档逐行一致 |
| 推广额度帮助页 18518702 | 无实质变化：差异仅为文末「Related Articles」区块 |
| 产品页 | 无实质变化：差异均为抽取格式噪声（图片标记、列表符号） |
| 发布说明 12138966 | 11 月仍无 Duet 条目：11-05／06／12／17／20／24 六条均为其他功能（月度回顾、artifacts 安装、文件互传、移动端改版、Computer use、会议、支出标签、企业管控、Personal Finance）；dateModified 2026-11-24 来自上述条目 |
| claude.com sitemap | 无新 Duet 文章：仍只有发布文与安全隐私文两篇英文原文 |
| digitalmatters.me「Claude Duet Update: What's New One Month In」（11-24） | 不收（维持 11-28 判断）：内容未变；其中 Claude Code 手机管控一点仍只有 Duet 负责人 Sutton 11-06 的 X 帖为源，单条社交媒体帖不另收 |
| Medium「I Tested Grok Bot and Claude Duet on 6 Real Work Tasks」（raghavendran_c，11-28） | 暂不收：六任务对照实测值得收，但全文取不到（直接下载传输中断、Wayback 无快照、页面文本抓取只有开头）；作者明言两智能体权限不对等（Duet 看不到工作收件箱与日历），Grok 25/30、Duet 16/30；需要时请用户在浏览器中复制正文 |
| Medium「Claude Duet vs Grok Bot vs OpenBot」（Aditya R Sharma，11 月） | 不收：作者自营竞品 OpenBot 并自承偏见，内容多为文档与他人帖子的综合，非一手实测 |
| vestra.ai「Vestra vs Claude Duet」（11-28 核查） | 不收：竞品厂商自家对照页，无一手实测 |
| thevergetoday.pages.dev 的 The Verge 上手文镜像 | 不收：已收 The Verge 11-13 原文的转载镜像 |
| Medium「I Built the Same 3 Agents in Grok Bot, ChatGPT Dots and Claude Duet」（Zoya Vasquez，11-13） | 属 industry 范围，已报父 agent：六产品同任务两周实测，全文可经页面文本抓取取得；含 dots 向已付款客户重发提醒的安全事件、Duet 定时检查（数小时一次、无事件触发）等新事实；Locul 为新出现产品名 |
| Hacker News 检索 | 本轮无新帖；fig.blue 一文已于 2026-11-05 收录 |

## 2026-11-30 增量收集

| 资料 | 判断 |
| --- | --- |
| 入门帮助页 17631495 | 无变化：dateModified 仍为 2026-11-26，原文与 11-28 存档逐行一致（仅首行空行抽取差异） |
| 推广额度帮助页 18518702 | 无实质变化：差异仅为文末「Related Articles」区块；相关文章新增「Claude Fable models on your plan」（15424964，dateModified 2026-11-09），全文无 Duet 内容，模型资料按规则不收 |
| 产品页 | 无实质变化：差异均为抽取格式噪声（列表符号、图片标记、页首导航文字）；开放地区仍为美国、印度、印度尼西亚、巴西、日本 |
| 发布说明 12138966 | 11 月仍无 Duet 条目：最新条目仍为 11-24，dateModified 2026-11-24；Duet 只出现在 10-21 研究预览条目 |
| claude.com sitemap | 无新 Duet 文章：仍只有发布文与安全隐私文两篇 |
| 帮助中心 `?q=duet` 搜索页 | 未见新的 Duet 专门帮助页：静态页中含 duet 的文章 ID 只有已收的入门页、Link、Shop Pay 三篇 |
| Susan Sly 四天实测（11-27） | 无更新：dateModified 仍为 2026-11-27T21:58:49，差异仅为分享按钮与作者简介等页面元素 |
| digitalmatters.me 月度汇总（11-24） | 不收（维持 11-28 判断）：内容未变，事实截至 11-24；Claude Code 手机管控一点仍只有 Sutton 11-06 的 X 帖为源 |
| Medium「I Tested Grok Bot and Claude Duet on 6 Real Work Tasks」（raghavendran_c / DiapersAndDeploys，11-28） | 仍暂不收：本轮确认正确地址为 `medium.com/@raghavendran_c/i-tested-grok-bot-and-claude-duet-on-6-real-work-tasks-the-winner-depends-on-the-job-22b1a84578a0`（发布 2026-11-28T10:18:15Z）；直接下载仍被 Cloudflare 验证页拦截（curl exit 18）、Wayback 仍无快照、浏览器抓取只得开头；属两产品对照、应归 industry，待 industry 侧处理；需要时请用户在浏览器中复制正文 |
| ailimitwatch.com 额度对照（11-29） | 不收：引用的官方页核查日期为 2026-10-23，已过时（仍写首次入选得一次重置、11-30 到期；现行帮助页为 Pro 三次、Max 与 Ultra 一次、12-15 到期），无新一手材料 |
| ssdnodes 候补名单与额度页（11-28） | 不收：官方页面的二次整理，无一手材料（与 11-29 已判的 ssdnodes 综述同类） |
| hey-julia.de 小企业指南（11-28 核查） | 不收：按官方页面整理的二手指南，无实测；Duet 与 dots 对照表亦为案头整理 |
| automater.ai「Claude Duet Can Now Monitor, Approve and Steer Claude Code Sessions」（11-07） | 不收：Sutton 11-06 X 帖的二手转述，无一手验证；与 digitalmatters 同类判断一致 |
| aicodewith.ai「Claude Duet + Claude Code: Phone Remote Control Requirements」（11-07 左右） | 不收：Duet 部分只转述 Sutton X 帖；其实测是 Claude Code Remote Control 在第三方 API key 下失败，与 Duet 集成本身无关 |
| my2cents.ai / agentstacklist / snapereport 的 Sutton 帖转述（11-07／08） | 不收：AI 简讯与聚合站的二手转述 |
| Anthropic 官方 LinkedIn 月度回顾「What's new with Claude?」（11 月） | 不收：Duet 一节只是发布文复述（晨间简报、后台虚拟机、审批），无新事实；视频形式 |
| hellobro.ai / ulisten.ai 月度回顾摘要（11-23 视频） | 不收：上述官方回顾视频的 AI 生成摘要，无新信息 |
| taika.com.au 11 月小企业 roundup | 不收：官方页面的二手汇总，Duet 一节为发布复述且事实已过时（仍写仅美国、Microsoft 365 不支持） |
| tbreak / Gadgets 360 / dotsbot.co 扩张报道 | 不收（维持判断）：四国扩张已被官方页覆盖 |
| Instagram / Facebook 单条帖子与短视频（11-29／30） | 不收：单条社交媒体帖，内容为发布复述或印度上线消息，无一手实测 |
| Hacker News 检索 | 本轮无新帖 |

## 2026-12-01 增量收集

| 资料 | 判断 |
| --- | --- |
| 入门帮助页 17631495 | 无变化：dateModified 仍为 2026-11-26，原文与 11-28 存档逐行一致 |
| 推广额度帮助页 18518702 | 无实质变化：差异仅为文末「Related Articles」区块 |
| 产品页 | 无实质变化：开放地区仍为美国、印度、印度尼西亚、巴西、日本；FAQ 仍写「Team and Enterprise plans are not included yet」；其余差异均为抽取格式噪声 |
| 发布说明 12138966 | dateModified 变为 2026-12-01，12-01 新增两条（月度回顾耗时、Claude for Apple Watch）均与 Duet 无关；Duet 只出现在 10-21 研究预览条目 |
| claude.com sitemap | 无新 Duet 文章：仍只有发布文与安全隐私文两篇 |
| 帮助中心 `?q=duet` 搜索页 | 未见新的 Duet 专门帮助页：含 duet 的文章 ID 只有已收的入门页、Link、Shop Pay、发布说明与已判不收的 Personal Finance 页 |
| Academy sitemap | 只有已收教程 `use-claude-duet` 及其语言版本，无新教程 |
| Susan Sly 四天实测（11-27） | 无更新：dateModified 仍为 2026-11-27T21:58:49 |
| Medium「I Tested Grok Bot and Claude Duet on 6 Real Work Tasks」（raghavendran_c，11-28） | 仍暂不收：Wayback 仍无快照、直接下载失败；属两产品对照、应归 industry，待 industry 侧处理 |
| Geeky Gadgets「Claude Duet Review: Testing Anthropic's New Proactive AI」 | 不收：原站返回机器人验证页，Wayback 快照也是验证页，取不到可信全文；据检索摘要判断为通用说明文、无第一人称实测证据，且有事实错误（称有桌面应用，Duet 只有 iOS、Android 与网页版） |
| el-fondo「Anthropic introduces Claude Duet AI work agent」（11-17） | 不收：自动化市场新闻（署名 El Fondo Newsdesk，Automated market news），唯一信源为 Ámbito 西语报道，纯复述发布内容且事实已过时（仍写仅限美国） |
| sintelligent.org「Anthropic releases Claude Duet…」（11-15） | 不收：AI 准备的二手摘要（「Prepared by Sintelligent with the help of SI」），唯一信源为俄语站 involta.media，无一手材料 |
| particle.news「Anthropic's Claude Duet Is a Proactive Work Agent…」（11-13） | 不收：AI 新闻聚合站的发布复述，无一手材料 |
| smartscope.blog「Claude Duet: Background Tasks Use Limits, Resets Expire Dec 15」（12-01） | 不收：自述「基于官方帮助文档」，所引事实（额度共用、Pro 三次／Max 与 Ultra 一次重置、12-15 到期）均已由已收官方帮助页覆盖，无新一手材料 |
| thebigant.com 11-27 日报 rollup | 不收：AI 生成的投资日报二手汇总；其中「Team 管理员可开启 Duet」一说无一手出处，且与产品页 FAQ（Team 尚未包含）冲突，列为下轮核查线索——推广额度页只写了「Team that turns on Claude Duet later」的资格语境，未证实 Team 接入已开放 |
| Medium「The week in OpenAI and Anthropic news」（btibor91，Week 48） | 属 industry 范围，已报父 agent：周度双厂新闻汇总，Duet 只有一行（四国扩张，已由官方页覆盖） |
| digitalmatters.me 月度汇总、ssdnodes、tbreak、dotsbot.co、NYU rits、coocolab | 不收（维持此前判断）：内容未变或为已覆盖事实的二次整理 |
| Hacker News 检索 | 本轮无新帖；最新仍为 11-25 的 AgentConnect 一文（已收，industry） |

## 2026-12-02 增量收集

| 资料 | 判断 |
| --- | --- |
| The Hindu BusinessLine「Anthropic brings Claude Duet AI work agent to India」（BL Bengaluru Bureau，2026-11-25） | 收（媒体）：印度上线报道中有一条已收官方页面没有的新事实——印度市场 Team 公开测试、企业私有测试；上轮「扩张已被官方页覆盖」的不收判断只覆盖了地区扩张本身，未计入该条，故本轮补收。收录说明写明：该说法同日亦见于 PTI 通稿（People Matters、Daily Pioneer、Edex Live 转载）及 Inc42、Analytics India Magazine、Moneycontrol、Gadgets Now，Gadgets 360（12-01）则只按产品页写 Pro／Max／Ultra；产品页 FAQ（本轮核查仍未变）仍写 Team 与 Enterprise 尚未包含，官网未证实印度安排。★ 候选：Team／企业测试开放是重大可用性变化，但官网页面与印度媒体说法冲突，属「媒体报道、未经官方证实」，请父 agent 定夺是否标 ★ |
| thebigant 11-27 rollup「Team 管理员可开启 Duet」一说 | 核查结案：该说法有出处——Anthropic 11 月 25 日向印度媒体的表态（PTI 通稿与 BusinessLine 等同日报道：印度 Team 公开测试、企业私有测试）；但仅限印度市场，且 Anthropic 官网产品页 FAQ（12-02 核查仍未变）仍写 Team 与 Enterprise 尚未包含，推广额度页「a Team that turns on Claude Duet later」一句是额度资格语境、非接入开放的证实。结论：Team 接入在印度为公开测试（媒体口径），全球／美国仍未开放（官网口径），两者冲突待官网页面更新后复核 |
| 入门帮助页 17631495 | 无变化：dateModified 仍为 2026-11-26T19:10:50Z，原文与 11-28 存档逐行一致（仅首行空行抽取差异） |
| 推广额度帮助页 18518702 | 无实质变化：正文一致，差异仅为文末「Related Articles」区块 |
| 产品页 | 无实质变化：差异均为抽取格式噪声（图片标记、列表符号）；开放地区仍为美国、印度、印度尼西亚、巴西、日本；FAQ 仍写「Team and Enterprise plans are not included yet」 |
| 发布说明 12138966 | 无 Duet 条目：dateModified 仍为 2026-12-01T19:19:21Z，12-01 新增两条（月度回顾耗时、Claude for Apple Watch）均与 Duet 无关；Duet 只出现在 10-21 研究预览条目 |
| claude.com sitemap | 无新 Duet 文章：仍只有发布文与安全隐私文两篇英文原文（加各语言版本） |
| 帮助中心 `?q=duet` 搜索页 | 未见新的 Duet 专门帮助页：含 duet 的文章 ID 只有已收的入门页、Link、Shop Pay 三篇 |
| Academy sitemap | 只有已收教程 `use-claude-duet` 及其语言版本，无新教程 |
| Susan Sly 四天实测（11-27） | 无更新：dateModified 仍为 2026-11-27T21:58:49 |
| Medium「I Tested Grok Bot and Claude Duet on 6 Real Work Tasks」（raghavendran_c，11-28） | 仍暂不收：Wayback available 接口与 CDX 均无快照、直接下载失败；属两产品对照、应归 industry，待 industry 侧处理 |
| agentpedia.codes「Claude Duet: Complete Guide」（约 11-30 更新） | 不收：按官方页面整理的二手综合指南，无一手材料；其唯一新线索（印度 Team／企业测试的说法）已通过 BusinessLine 原文另行收录；该指南自承「Anthropic 自己的页面未证实」 |
| hongjennifer Substack「Claude Duet vs Dots, Muse and Spark: Which Agent Fits You」（Jennifer Hong，2026-11-30） | 属 industry 范围，已报父 agent：四产品对照，含作者一手 Duet 使用（Google Docs 晨间整理、误读已保存诗稿为待办），另有自建小表面智能体 Farrell 2.0 的对照思路；全文可经页面文本抓取取得 |
| techbytes.app「Anthropic takes on Muse with Claude Duet」（12-01，署名转述 The Verge 10-21 报道） | 不收：发布复述，且事实已过时（仍写仅美国 Pro／Max 候补名单） |
| smartscope.blog 两篇（12-01：额度与重置；邀请安装与日本上线） | 不收（维持 12-01 判断）：自述「仅依据官方帮助文档」，所引事实均已被已收官方帮助页覆盖，无新一手材料 |
| sideguysolutions.com「Claude Duet: What It Is, Waitlist and Setup」（12-02） | 不收：按官方页面整理的 SEO 指南，事实已过时（仍写仅美国） |
| lite.dailyadvent.com、crowdfundinsider 发布报道 | 不收：AI 聚合站的发布复述，无新信息 |
| forecast.agenticlearning.ai 预测市场页 | 不收：预测市场扫描页，非 Duet 资料来源 |
| Hacker News 检索 | 本轮无新帖；最新仍为 11-25 的 AgentConnect 一文（已收，industry）；11-23 的 ryanpark.ai「ADHD Unblocker for Claude」是 Claude Skills 作品，与 Duet 无关 |

## 2026-12-03 增量收集

| 资料 | 判断 |
| --- | --- |
| Zapier「What Is Claude Duet? Anthropic's Always-On AI Agent」（Wade Burrell，2026-11-04） | 收（社区，补收）：经 TestFlight 提前访问的数日一手实测，含截图；首次记录 Gmail 连接器单账号限制与“头两天用光 session 限额”，并说明 Zapier MCP 随账号带入 Duet、可让 Duet 搭建 Zap；“用 Zapier 自动化 Duet”一节为自家连接器说明，收录说明写明 |
| 找找AI「让 Claude Duet 在后台盯了一周邮箱，它主动提醒了 3 次，其中 1 次真的有用」（2026-11-20） | 收（社区，补收）：中文一手实测，约 4400 字；Pro 账号只连 Gmail 与日历、每天 8 点检查、关掉应用等约 72 小时，三次提醒仅一次可直接发送，另有额度消耗与确认机制粒度的观察；已收资料中唯一一份中文长篇实测 |
| Medium「Claude Duet Finishes the Jobs That End in a Test」（Kushal Banda，2026-11-29） | 收（社区）：高质量一手深度长测；印度开发者每日使用，LiteLLM 开源 PR 全程可核查（issue #54730、PR #54731、合入 #54987），提炼“以测试收尾的工作”判断标准，汇总多名早期用户用法与额度自报数据；全文经浏览器抓取取得（原站 403、Wayback 无快照），配图未能下载存档；★ 候选 |
| Streamlined Solopreneur「I Tried Claude Duet on a Long Drive」（2026-12-01） | 收（社区）：一手单任务实测；CarPlay 语音调用 Duet，节目文字稿转速查表、再到品牌风格 PDF 与 Todoist 行动项的完整链路；页面未署名作者 |
| Medium「How I Went From 1 to 4 Claude Usage Resets Using Claude Duet」（Jovin，2026-12-02） | 收（社区）：一手记录；印度 Pro 用户加入等待名单并创建首个频道后可用重置从 1 次变 4 次，新增 3 次 12 月 16 日到期；记录无需美国账单地址的注册路径；全文经浏览器抓取取得（原站 403、Wayback 无快照），50 秒演示视频未能取得；文末链接的 SoftReviewed 指南返回 404 |
| 入门帮助页 17631495 | 无变化：dateModified 仍为 2026-11-26T19:10:50Z，原文与 11-28 存档逐行一致 |
| 推广额度帮助页 18518702 | 无实质变化：正文一致，差异仅为文末「Related Articles」区块；新增「Claude Fable models on your plan」「Claude Fable 5.2 launch offers」，全文无 Duet 内容，模型资料按规则不收 |
| 产品页 | 无实质变化：开放地区仍为美国、印度、印度尼西亚、巴西、日本；FAQ 仍写「Team and Enterprise plans are not included yet」；其余差异均为抽取格式噪声 |
| 发布说明 12138966 | 无 Duet 条目：dateModified 仍为 2026-12-01T19:19:21Z；Duet 只出现在 10-21 研究预览条目 |
| claude.com sitemap | 无新 Duet 文章：仍只有发布文与安全隐私文两篇英文原文（加各语言版本） |
| 帮助中心 `?q=duet` 搜索页 | 未见新的 Duet 专门帮助页：含 duet 的文章 ID 只有已收的入门页、Link、Shop Pay 三篇 |
| Academy sitemap | 只有已收教程 `use-claude-duet` 及其语言版本，无新教程 |
| Susan Sly 四天实测（11-27） | 无更新：dateModified 仍为 2026-11-27T21:58:49 |
| Medium「I Tested Grok Bot and Claude Duet on 6 Real Work Tasks」（raghavendran_c，11-28） | 仍暂不收：Wayback available 接口与 CDX 均无快照、直接下载失败；属两产品对照、应归 industry，待 industry 侧处理 |
| hongjennifer Substack「Claude Duet vs Dots, Muse and Spark: Which Agent Fits You」（2026-11-30） | 属 industry 范围，已报父 agent：全文已可经 Substack API（`/api/v1/posts/oceans-eleven-claude-duet-and-every`，body_html 约 35 KB）取得，此前“全文可经页面文本抓取取得”的记录得到证实 |
| Hugging Face「I Tested Claude Duet: Is It Better Than OpenAI's ChatGPT Dot?」（Julianokimura） | 属 industry 范围，已报父 agent：Duet vs dots 两产品对照，作者在巴西 11 月 26 日获得 Duet 访问权后的一手比较；文中“巴西尚无公布日期、官方仍只写美国”已过时（11 月 25 日已向巴西开放） |
| minds-at-work.com「Claude Duet Review: What Anthropic's Agent Does and Costs」（Dr. Sanju Abraham，11-09，12-01 更新） | 不收：他人评测（The Verge、Zapier、Forward Future、eesel）与官方页面的二手综合，无一手实测；所引事实均已被已收资料覆盖 |
| digitalsme.biz 印度中小企业指南、ai.tomopix.com、aidailypost.com、peepalsglobal.com 印度上线报道、openaimaster.ai 印度指南 | 不收：印度上线事实的改写或 SEO 指南，无一手材料；Team／企业测试的说法均转述 11-25 印度媒体口径，已由 BusinessLine 一文收录，官网仍未证实 |
| techbytes.app「A developer's first day with Claude Duet」（11-16） | 不收：已收 Natalie Walls 一文的改写，署名来源即 nataliewalls.com |
| Hacker News 检索 | 本轮无新帖；最新仍为 11-25 的 AgentConnect 一文（已收，industry） |

## 2026-12-04 增量收集

| 资料 | 判断 |
| --- | --- |
| 入门帮助页 17631495 | 无变化：dateModified 仍为 2026-11-26T19:10:50Z，原文与 11-28 存档逐行一致（仅首行空行抽取差异） |
| 推广额度帮助页 18518702 | 无实质变化：正文一致，差异仅为文末「Related Articles」区块 |
| 产品页 | 无实质变化：差异均为抽取格式噪声（列表符号、图片标记、页首文案）；开放地区仍为美国、印度、印度尼西亚、巴西、日本；FAQ 仍写「Team and Enterprise plans are not included yet」 |
| 发布说明（现为 claude.com/changelog，support 文章 12138966 跳转至此） | 无 Duet 条目：最新条目 12-02（移动应用访问管控、敏感度标签拦截全面开放、Claude Science 并入 Claude），Duet 只出现在 10-21 研究预览条目；页面内嵌 JSON 共 270 条 dated 条目，含 duet 的 slug 只有 claude-duet-research-preview |
| claude.com sitemap | 无新 Duet 文章：仍只有发布文与安全隐私文两篇英文原文（加各语言版本） |
| 帮助中心 `?q=duet` 搜索页 | 仍为 10 条结果，与 12-03 轮次相同，无新的 Duet 专门帮助页；静态 HTML 含全站 398 个文章 ID，不可据此判断新页，以浏览器渲染的搜索结果为准 |
| Academy sitemap | 只有已收教程 `use-claude-duet` 及其语言版本，无新教程 |
| Susan Sly 四天实测（11-27） | 无更新：dateModified 仍为 2026-11-27T21:58:49 |
| aistackdigest.com「Claude Duet Review 2026」（12-01 发布、12-04 更新） | 不收：AI 辅助撰写的 SEO 评测（文末自述「produced with the assistance of AI tools」），无第一人称实测；事实有误（仍写仅美国可加入候补名单；「6,000+ Integrations via Claude Marketplace」无出处）；其余内容均为官方材料的复述 |
| towardsaws.com「Anthropic's Proactive AI That Messages You First」（Ifeanyi Ogbuehi，12-01） | 不收：4 分钟观点短文，无一手实测，内容为发布事实的泛论 |
| proprietorsguide.com 连接器目录 changelog（12-01） | 不收：连接器目录的更新日志，Duet 各节依据 Anthropic 各连接器的 Marketplace 列表与入门帮助页整理，且所引列表本身不点名 Duet；唯一的作者观察（Erik Cooper 11 月设置 Duet 时已能用 Claude 聊天里连好的连接器）是孤例、无任务细节 |
| i10x.ai「Claude Duet Limit Resets: What Testers Should Know」（12-03 核查） | 不收：AI 新闻站的二手整理，所引事实（Pro 三次／Max 与 Ultra 一次重置、12-15 到期、推广额度 $500／周、上限 $3,000）均已被已收官方帮助页覆盖，无新一手材料 |
| dev.to「Claude Duet Wants to Be Your Always-On Assistant…」（mango7777，12-01） | 不收：作者自承未见过产品（「I have not seen the product」），纯据报道的读后感，无实测 |
| minds-at-work 四产品系列 Duet 篇（11-09，12-01 更新） | 不收（维持 12-03 10:16 判断）：他人评测与官方页面的二手综合，无一手实测；12-01 更新只补了已覆盖的扩张事实 |
| agentpedia.codes 指南 | 不收（维持 12-02 判断）：按官方页面整理的二手综合指南，无一手材料 |
| Hacker News 检索 | 本轮无新帖；最新仍为 11-25 的 AgentConnect 一文（已收，industry） |

## 2026-12-03（22:16 轮次）增量收集

| 资料 | 判断 |
| --- | --- |
| note.com「話しかけるだけで事務が進む？Claude Duetを実務で試し、わな入り検証で17点中14点」（x.takux2，2026-12-01） | 收（社区）：日文一手实测；作者 12 月 1 日用个人 Max 套餐语音操作 Duet 处理役所耐震化调查回答、表格修正、待回邮件盘点三件实务，当晚用架空资料与 9 处陷阱重现同一流程、按正解表打分 17 分得 14 分，丢分全与日期有关；11 张配图已本地化。★ 候选（高质量原创长测 + 设陷打分验证，唯一日文实测；★ 标准写的是英文或中文社区，是否扩到日文请父 agent 定夺） |
| 入门帮助页 17631495 | 无变化：dateModified 仍为 2026-11-26T19:10:50Z，原文与 11-28 存档逐行一致 |
| 推广额度帮助页 18518702 | 无实质变化：正文一致，差异仅为文末「Related Articles」区块 |
| 产品页 | 无实质变化：差异均为抽取格式噪声（页首文案、连接器 logo 列表形式）；开放地区仍为美国、印度、印度尼西亚、巴西、日本；FAQ 仍写「Team and Enterprise plans are not included yet」 |
| 发布说明 12138966 | 无 Duet 条目：12-02 新增三条（移动应用访问管控、敏感度标签拦截全面开放、Claude Science 并入 Claude）均与 Duet 无关；Duet 只出现在 10-21 研究预览条目 |
| claude.com sitemap | 无新 Duet 文章：仍只有发布文与安全隐私文两篇英文原文（加各语言版本） |
| 帮助中心 `?q=duet` 搜索页 | 10 条结果：已收的入门页、Link、Shop Pay、托管浏览器标识页；新增 18704443「Restrict access to Claude Mobile apps」（dateModified 2026-12-02，Team／Enterprise 管控移动应用访问的通用页，Duet 只在三处顺带提及，不收）；11817273「Use Claude's chat search and memory」（dateModified 2026-12-03，通用页，Duet 只在两句中提及记忆共用，已由入门页覆盖，不收）；8896518 爬虫页、18185620 Personal Finance 页（已判不收）；无新的 Duet 专门帮助页 |
| Academy sitemap | 只有已收教程 `use-claude-duet` 及其语言版本，无新教程 |
| Susan Sly 四天实测（11-27） | 无更新：dateModified 仍为 2026-11-27T21:58:49 |
| efficient.app「Claude Duet Review 2027」（11-30） | 不收：软件目录站的短评，无署名作者；事实有误（称需 Team 套餐，实际为 Pro／Max／Ultra 个人套餐、Team 尚未包含）；仅印象式描述，无任务级实测细节 |
| Medium「Claude Duet: The AI Agent That Messages You First」（Codee X，11 月） | 不收：据检索摘要判断为二手综述（“Based on what has been reported so far”），无一手实测；原站 403、Wayback 无快照，未取全文 |
| continuumcode.ai「Grok Bot review 2026」（08-22 发布、11-30 更新） | 属 grok-bot 范围，已报父 agent：作者自述“written from the public record”（官方文档、发布稿、HN 帖、他人拆解），无自己的实测，且自承在做竞品；案头分析，不收 |
| minds-at-work 四产品系列 Duet 篇（11-09，12-01 更新） | 不收（维持 12-03 10:16 判断）：他人评测与官方页面的二手综合，无一手实测；12-01 更新只补了已覆盖的扩张事实 |
| agentpedia.codes 指南 | 不收（维持 12-02 判断）：按官方页面整理的二手综合指南，无一手材料 |
| hongjennifer Substack 四产品对照（11-30） | 属 industry 范围，industry 侧已收 |
| Hacker News 检索 | 本轮无新帖；最新仍为 11-25 的 AgentConnect 一文（已收，industry） |

## 2026-12-04（22:16 轮次）增量收集

| 资料 | 判断 |
| --- | --- |
| 推广额度帮助页 18518702 | **原文更新**：页面顶部新增更新说明，推广期由 2026-12-31 延至 2027-01-08，总额上限由 $3,000 提至 $3,500；正文四处同步改动（首段、每周额度条、最后一周保留期、提前结束条款），其余不变；已按新版覆盖 original.md，旧译文移除、translation 改回「待翻译」，摘要按新版改，dateNote 记更新发现日期。★ 候选（官方定价实质变化：推广额度总额 +$500、推广期延长 8 天；请父 agent 定夺是否标 ★） |
| 入门帮助页 17631495 | 无变化：dateModified 仍为 2026-11-26T19:10:50Z；新抽取缺失首段为抽取容器差异，原文段落在 HTML 中仍在 |
| 产品页 | 无实质变化：差异均为抽取格式噪声（连接器 logo 列表形式、页首文案）；开放地区仍为美国、印度、印度尼西亚、巴西、日本；FAQ 仍写「Team and Enterprise plans are not included yet」 |
| 发布说明（claude.com/changelog，264 条 dated 条目） | 无 Duet 条目：12-02 新增三条、12-03 一条、12-04 一条均与 Duet 无关；Duet 只出现在 10-21 研究预览条目 |
| claude.com sitemap | 无新 Duet 文章：仍只有发布文与安全隐私文两篇英文原文（加各语言版本） |
| 帮助中心 `?q=duet` 搜索页 | 仍为 10 条结果，与 12-03 轮次相同，无新的 Duet 专门帮助页 |
| Academy sitemap | 只有已收教程 `use-claude-duet` 及其语言版本，无新教程 |
| Susan Sly 四天实测（11-27） | 无更新：dateModified 仍为 2026-11-27T21:58:49 |
| Medium「I Tested Grok Bot and Claude Duet on 6 Real Work Tasks」（raghavendran_c，11-28） | 仍暂不收：Wayback available 接口仍无快照；属两产品对照、应归 industry，待 industry 侧处理 |
| Reuters 发布报道（2026-10-21）、Inc. 上手实测（Jason Aten） | 仍暂不收：Wayback 复查仍无快照；原站分别为 401、403 |
| intokened.com「Claude Duet hands-on: what Anthropic's agent did in a week」 | 不收：已收 The Verge 11-13 上手实测（Allison Johnson）的改写，无新一手材料 |
| aionpulse.com、aihot.news、briiidge.dev 的 Verge 上手改写 | 不收：同为 The Verge 11-13 一文的改写或聚合，无新一手材料 |
| jc-aiwiki.pages.dev「Claude Duet Early Reviews」 | 不收（维持 11-29 判断）：早期评测的二手汇编，所引内容多已收或为付费墙节选 |
| vestra.ai「Always-on AI agents compared: Duet, dots, Muse and more」（11-29） | 属 industry 范围，已报父 agent：多产品对照，Duet 一节按官方页整理，无一手实测 |
| minds-at-work 四产品系列 Duet 篇、agentpedia.codes 指南、aistackdigest 评测、i10x.ai 额度文、dev.to mango7777 观点文、efficient.app 短评、techbytes.app 转述 | 不收（维持此前判断）：内容未变；其中 i10x.ai 仍引旧数字（总额 $3,000、12-31 到期），已被官方页新版取代 |
| Hacker News 检索 | 本轮无新帖；最新仍为 11-25 的 AgentConnect 一文（已收，industry） |

## 2026-12-05 增量收集

| 资料 | 判断 |
| --- | --- |
| note.com「初めてのClaude Duet。タスクを4つ渡したら、4分で全部返ってきた」（Hiroaki，2026-12-02） | 收（社区）：日文一手首次试用；Android 应用，四项任务并行推进、18:14 交出后 18:15–18:18 逐项返回，关键步骤前停下确认；8 张配图已本地化；文末说明草稿由 Duet 代写 |
| 推广额度帮助页 18518702 | 无进一步变化：仍为 12-04 更新版（推广期至 2027-01-08、总额 $3,500），差异仅为文末 Related Articles 区块 |
| 入门帮助页 17631495 | 无变化：dateModified 仍为 2026-11-26T19:10:50Z，原文逐行一致 |
| 产品页 | 无实质变化：差异均为抽取格式噪声；开放地区仍为美国、印度、印度尼西亚、巴西、日本；FAQ 仍写「Team and Enterprise plans are not included yet」 |
| 发布说明（claude.com/changelog，273 条） | 无 Duet 条目：最新条目 12-04（推理钩子可检查上传文件），12-03 一条、12-02 三条、12-01 四条均与 Duet 无关；无 12-05 条目；Duet 只出现在 10-21 研究预览条目 |
| claude.com sitemap | 无新 Duet 文章：仍只有发布文与安全隐私文两篇英文原文（加各语言版本） |
| Academy sitemap | 只有已收教程 `use-claude-duet` 及其语言版本，无新教程 |
| 帮助中心 `?q=duet` 搜索页 | 仍为 10 条结果，与 12-03 轮次相同，无新的 Duet 专门帮助页 |
| Susan Sly 四天实测（11-27） | 无更新：dateModified 仍为 2026-11-27T21:58:49 |
| Inc. 上手实测（Jason Aten） | 仍暂不收：Wayback available 接口超时；CDX 查到一条 2026-10-31 快照，但状态码为 403（抓取到的是拦截页），仍取不到全文 |
| Reuters 发布报道（2026-10-21） | 仍暂不收：Wayback available 接口仍无快照 |
| Medium「I Tested Grok Bot and Claude Duet on 6 Real Work Tasks」（raghavendran_c，11-28） | 仍暂不收：Wayback available 接口仍无快照；属两产品对照、应归 industry，待 industry 侧处理 |
| digestai.news「Claude Duet completes four tasks in four minutes」（12-02） | 不收：AI 生成的摘要站，摘要对象即本轮已收的 note.com Hiroaki 原文；只收原文 |
| note.com「【Claude Duet】日本でも開始。パスワードを聞く場所は1か所だけ」（関口智弘，11-26 发布、11-27 更新） | 不收：写给等候邀请者的说明文，按官方页面与 ITmedia 报道整理密码入口与四项审批关口，无一手实测；且发布日在窗口（12-01 起）之外 |
| note.com「AIは『その場で仕上げる道具』から『任せて回し続ける秘書』へ」（駒瀬元洋） | 不收：YouTube 讲解视频的介绍文，无文字稿、无一手实测 |
| aiera.blog「Claude Duet Expansion Reaches India, Brazil, Japan」 | 不收：AI 新闻站的二手整理；四国扩张已被官方页覆盖；「Team 管理员可开启」一说转述 11-25 印度媒体口径，已由 BusinessLine 一文收录，官网未证实 |
| oakmega.com「What Is Claude Duet? Pricing, Taiwan Availability & Waitlist」（截至 11-30） | 不收：按官方公告、帮助页与媒体整理的二手指南，无一手材料；台湾未开放一点无新事实 |
| happeningnow.news「Claude's Duet agent is a little neurotic…」 | 不收：AI 摘要站对已判不收的 techbytes.app 11-14 文的摘要 |
| minds-at-work、tooldirectory.ai、agentpedia.codes、aistackdigest、efficient.app、dev.to mango7777、i10x.ai、towardsaws、techbytes.app | 不收（维持此前判断）：内容未变；其中 i10x.ai 仍引旧数字（总额 $3,000、12-31 到期），已被官方页新版取代 |
| Hacker News 检索 | 本轮无新帖；最新仍为 11-25 的 AgentConnect 一文（已收，industry） |

## 2026-12-06（22:16 轮次）增量收集

| 资料 | 判断 |
| --- | --- |
| shumatsu-lab.com「Claude Duetを3日使用｜動いた仕事と止まった仕事」（ムラサキ，2026-12-04） | 收（社区）：日文一手三日实测；11 月 30 日收到邀请，三件工作（提携方邮件分类整理、每晚对话写出到个人知识库、X 自动投稿故障中继给 Claude Code 修复）到 12 月 3 日全部动起来、但没有一件第一次就通过；定期执行无法写入 GitHub（重建也不行），改由任务线程接手写入才动起来；对话日志首次自动导入失败（PC 一侧脚本原因），改按 Doc ID 读取后次日通过；X 故障中继修复后当天的定期执行晚约 15 小时；报告两处小偏差（招揽邮件要约成求人介绍、漏报一件未读）。4 张截图已本地化。★ 候选（高质量原创短测：定期执行写操作失败模式为已收资料中首次记录，数字与过程具体可核；仅三日、非长测，请父 agent 定夺是否标 ★） |
| 入门帮助页 17631495 | 无变化：dateModified 仍为 2026-11-26T19:10:50Z，原文与 11-28 存档逐行一致（仅首行空行抽取差异） |
| 推广额度帮助页 18518702 | 无变化：lastUpdatedDate 仍为 2026-12-04T19:51:06Z（推广期至 2027-01-08、总额 $3,500），差异仅为文末 Related Articles 区块 |
| 产品页 | 无实质变化：差异均为抽取格式噪声（连接器 logo 列表形式、页首文案、标题层级）；开放地区仍为美国、印度、印度尼西亚、巴西、日本；FAQ 仍写「Team and Enterprise plans are not included yet」 |
| 发布说明（claude.com/changelog） | 无 Duet 条目：页面内嵌数据最晚日期仍为 2026-12-04，无 12-05／06 条目；含 duet 的条目只有 10-21 研究预览条目 |
| claude.com sitemap | 无新 Duet 文章：仍只有发布文与安全隐私文两篇英文原文（加各语言版本） |
| Academy sitemap | 只有已收教程 `use-claude-duet` 及其语言版本，无新教程 |
| 帮助中心 `?q=duet` 搜索页 | 无新的 Duet 专门帮助页：页面 `__NEXT_DATA__` 的搜索 JSON 内 9 条结果为已收的入门页、Link、Shop Pay、托管浏览器标识页与已判的通用页（18704443 移动应用访问限制、11817273 聊天搜索与记忆、18185620 Personal Finance、8896518 爬虫页、16608069 API 发票页）；推广额度页 18518702 未出现在搜索结果中 |
| Susan Sly 四天实测（11-27） | 无更新：dateModified 仍为 2026-11-27T21:58:49 |
| Reuters 发布报道（2026-10-21） | 仍暂不收：Wayback available 接口仍无快照；原站仍 401 |
| dev.to mango7777 观点文、i10x.ai 额度文、oakmega.com 台湾指南、aiera.blog 扩张文、techbytes.app 转述 | 不收（维持此前判断）：内容未变；其中 i10x.ai 仍引旧数字（总额 $3,000、12 月底到期），已被官方页新版取代 |
| minds-at-work 四产品系列 Duet 篇、efficient.app 短评 | 不收（维持此前判断）：内容未变 |
| Hacker News 检索 | 本轮无新帖；最新仍为 11-25 的 AgentConnect 一文（已收，industry） |

## 2026-12-06 增量收集

| 资料 | 判断 |
| --- | --- |
| library.libecity.com「【初心者向け】Claude Duetとは？最初に貼るプロンプトで届いた提案32個【コピペOK】」（POPEYE@AI×広告｜現役運用者，2026-12-02） | 收（社区）：日文一手入门实测；作者 12 月 1 日收到邀请当天贴入自拟初始提示词（只列提案、不做设置），Duet 返回 6 类 32 条提案、按编号确认后设置；记录 Duet 主动识别作者同时在用的 Muse 并提议分工、对未连接应用明确「跳过」而不推测；12 张配图已本地化；文末说明设置报告与晨间汇总样本尚未收到、收到后追记 |
| startugly.substack.com「I Stopped Saving Errands for Later with Claude Duet」（Rob Jeffrey，2026-12-05） | 收（社区）：英文一手一月长测；获访问权当晚交办四件杂事、次日下午全部完成；一个月内退订邮件列表、复购咖啡豆、租约谈判发现报价出入多争 1,750 美元、找演出票、圣诞礼物点子与折扣盯守；「盯守特定邮件、到达或过期自动停止」为已收资料中没有的用法；亦写本地资料衔接不顺（Obsidian、任务管理器需在主聊天与本机会话间切换）与曾绕开 Muse、Dots 的原因；全文经 Substack API 取得，无配图。★ 候选（高质量原创长测：满一个月的生活杂事实测，盯守用法与 1,750 美元谈判结果具体可核） |
| 入门帮助页 17631495 | 无变化：dateModified 仍为 2026-11-26T19:10:50Z；新抽取首段缺失为抽取容器差异，原文段落在 HTML 中仍在 |
| 推广额度帮助页 18518702 | 无变化：lastUpdatedDate 仍为 2026-12-04T19:51:06Z（推广期至 2027-01-08、总额 $3,500），差异仅为文末 Related Articles 区块 |
| 产品页 | 无实质变化：差异均为抽取格式噪声（连接器 logo 列表形式、页首文案、标题层级）；开放地区仍为美国、印度、印度尼西亚、巴西、日本；FAQ 仍写「Team and Enterprise plans are not included yet」 |
| 发布说明（claude.com/changelog，303 条标题） | 无 Duet 条目：12-01 至 12-04 新增条目（推理钩子、Terraform 管控、移动应用访问管控、敏感度标签拦截、Claude Science、Claude Design、Bedrock Managed Agents、Apple Watch、auto-connect）均与 Duet 无关；无 12-05／06 条目；含 duet 的标题只有 10-21 研究预览条目 |
| claude.com sitemap | 无新 Duet 文章：仍只有发布文与安全隐私文两篇英文原文（加各语言版本） |
| Academy sitemap | 只有已收教程 `use-claude-duet` 及其语言版本，无新教程 |
| 帮助中心 `?q=duet` 搜索页 | 静态页含 duet 的文章 ID 只有已收的入门页、Link、Shop Pay 三篇；此前已判的通用页 18704443、11817273、18234133 仍在页内，无新的 Duet 专门帮助页（本轮未用浏览器渲染核对 10 条结果数） |
| Susan Sly 四天实测（11-27） | 无更新：dateModified 仍为 2026-11-27T21:58:49 |
| Medium「I Tested Grok Bot and Claude Duet on 6 Real Work Tasks」（raghavendran_c，11-28） | 遗留结案：已由 industry 侧收录（`industry/sources/community/2026-11-28-grok-bot-claude-duet-six-tasks`），不再暂不收 |
| Reuters 发布报道（2026-10-21） | 仍暂不收：Wayback available 接口仍无快照；CDX 仅有 5 条 2026-10-21／26 的 401 抓取记录；原站直接访问仍返回 401 |
| Inc. 上手实测（Jason Aten，10-30） | 已收：12-05 轮次已收录（`claude-duet/sources/media/2026-10-30-inc-duet-knowing-when-to-stop`），本轮确认 |
| aistackdigest.com「Claude Duet Review 2026」 | 不收（维持 12-04 判断）：AI 辅助撰写的 SEO 评测，无第一人称实测；事实有误（仍写仅美国可加入候补名单） |
| i10x.ai 额度文 | 不收（维持此前判断）：二手整理，所引事实已被已收官方帮助页覆盖；其「推广额度 $3,000、12 月底到期」已过时（现行推广期至 2027-01-08、总额 $3,500） |
| tooldirectory.ai 工具目录页 | 不收：工具目录的编辑评分页（3.5/5），无一手实测；内容为官方材料与发布报道的整理，事实已过时（仍写仅美国） |
| dev.to mango7777 观点文、techbytes.app 转述、aiera.blog 扩张文、oakmega.com 台湾指南 | 不收（维持此前判断）：内容未变 |
| note.com 10 月旧文（ai_masaki、gifted_ixora801、ai_clutch、yuuji_ai_news、dj_joh23、kumokko） | 不收：均为 10 月 21–25 日发布复述或新闻汇总，发布日在窗口（12-02 起）之外，无一手实测 |
| Hacker News 检索 | 本轮无新帖；最新仍为 11-25 的 AgentConnect 一文（已收，industry） |

## 2026-12-08（22:16 轮次）增量收集

| 资料 | 判断 |
| --- | --- |
| 发布说明 12138966 | 现 302 跳转至 claude.com/changelog；Duet 条目仅 2026-10-21 研究预览（已收），无新条目 |
| 入门帮助页 17631495 | 无变化：dateModified 仍为 2026-11-26T19:10:50Z |
| 推广额度帮助页 18518702 | 无变化：lastUpdatedDate 仍为 2026-12-07T17:24:21Z |
| 产品页 | 无实质变化：差异均为抽取格式噪声；开放地区仍为美国、印度、印度尼西亚、巴西、日本；FAQ 仍写「Team and Enterprise plans are not included yet」 |
| 帮助中心 `?q=duet` 搜索页 | 仍为 10 条结果，无新的 Duet 专门帮助页 |
| claude.com sitemap / Academy sitemap | 无新 Duet 文章；Academy 仅 use-claude-duet 教程 |
| Susan Sly 四天实测（11-27） | 无更新：dateModified 仍为 2026-11-27T21:58:49 |
| Reuters 发布报道（2026-10-21） | 仍暂不收：Wayback available 接口仍无快照 |
| i10x.ai 用量重置文、silentvalet 指南 | 不收：已判过，分别为已跟踪帮助页的二手摘要与案头指南 |
| tech-insider.org、techbytes、edition.business、communeify | 不收：SEO 聚合、10 月上线改写与每日简报，均无新增一手信息 |

## 2026-12-09 增量收集

| 资料 | 判断 |
| --- | --- |
| 发布说明（claude.com/changelog） | 无 Duet 条目：含 duet 的条目只有 2026-10-21 研究预览（已收）；其余 18 处 duet 出现均为导航、筛选器与页脚链接 |
| 入门帮助页 17631495 | 无变化：dateModified 仍为 2026-11-26T19:10:50Z，原文与 11-28 存档逐行一致（仅首行空行抽取差异） |
| 推广额度帮助页 18518702 | 无实质变化：lastUpdatedDate 仍为 2026-12-07T17:24:21Z；差异仅为文末 Related Articles 区块 |
| 产品页 | 无实质变化：归一化比对仅见抽取格式噪声（列表符号、图片标记、页首页脚链接）；开放地区仍为美国、印度、印度尼西亚、巴西、日本；FAQ 仍写「Team and Enterprise plans are not included yet」 |
| claude.com sitemap | 无新 Duet 文章：仍只有发布文与安全隐私文两篇英文原文（加各语言版本） |
| 帮助中心 `?q=duet` 搜索页 | 仍为 10 条结果，与 12-03 轮次相同，无新的 Duet 专门帮助页 |
| 帮助页 18185620「Use Personal Finance in Claude」 | 不收：12-07 更新（dateModified 2026-12-07T17:51:06Z）但 Duet 相关内容未变，仍只有「Personal Finance isn't available in Claude Duet」一句；通用页，Duet 只顺带提及 |
| Academy sitemap | 只有已收教程 `use-claude-duet` 及其语言版本，无新教程 |
| Susan Sly 四天实测（11-27） | 无更新：dateModified 仍为 2026-11-27T21:58:49 |
| vikasgoyal.github.io「Claude Duet: A Practical Guide」（Vikas Goyal，2026-12-07） | 不收：个人博客的案头实用指南（14 个交办示例、用法习惯），无第一人称实测记录；所引事例（Boris Cherny 散步口述待办、Chelsea Larsson 晚间报告、Series A  deck 重建演示）均为 Anthropic 官方示例与演示的转述 |
| usefuturestack.com「Claude Duet Review: Features, Pricing & Alternatives」（2026-12-05 发布、12-06 更新） | 不收：工具目录站的评分页，无署名作者、无一手实测（「Reviews」栏 0 条评价）；内容为官方材料与发布报道的整理 |
| aipathway.com.au「Claude Duet Australia: Release Date, Waitlist」 | 不收：SEO 式地区可用性页，无一手材料；「澳大利亚未开放、无公布日期」一点无新事实，已由产品页的五国清单覆盖 |
| communeify.com「AI Daily」2026-12-08 | 不收（维持 12-08 判断）：每日 AI 简报，Duet 一节为发布复述，无新一手信息 |
| llmodds.com「Will Claude Duet reach Team or Enterprise plans in 2026?」 | 不收：预测市场页，非 Duet 资料来源；所引印度 Team／企业测试说法已由 BusinessLine 一文收录，官网仍未证实 |
| ai.intelligence-synthesis.com「AI Daily News — 2026-12-09」 | 不收：AI 生成的头条分析，页首自述「基于标题、未经核实」，无一手材料 |
| powerdrill.ai「ChatGPT Dots vs. Claude Duet」（2026-12-07） | 属 industry 范围，已报父 agent：两产品案头对照，自述依据双方官方公告、系统卡与产品页、定价页（12-07 读毕），无一手实测；Duet 本轮「无可比更新」、上次产品新闻仍为 10-21 发布 |
| sideguysolutions.com 指南、i10x.ai 额度文 | 不收（维持此前判断）：内容未变；其中 i10x.ai 仍引旧数字（推广总额 $3,000、12 月底到期），已被官方页新版（$3,500、2027-01-08）取代 |
| minds-at-work 四产品系列 Duet 篇、tooldirectory.ai 工具页 | 不收（维持此前判断）：内容未变 |
| Reuters 发布报道（2026-10-21） | 仍暂不收：Wayback available 接口仍无快照 |
| Medium「I Tested Grok Bot and Claude Duet on 6 Real Work Tasks」（raghavendran_c，11-28） | 仍暂不收：Wayback available 接口仍无快照；属两产品对照、应归 industry（industry 侧已收） |
| Hacker News 检索 | 本轮无新帖；最新仍为 11-25 的 AgentConnect 一文（已收，industry） |

## 2026-12-10 增量收集

| 资料 | 判断 |
| --- | --- |
| qiita.com「Claude Duetを使ってみた！」（warisuno，2026-12-09） | 收（社区）：日文一手实测；个人 Pro，连接 GitHub、Notion、Google 日历与文档；Advent Calendar 盯守由 Claude 定时任务迁到 Duet、每 3 小时检查，无新帖不通知；只用手机让 Duet 依据设计书与空仓库建 ToDo 应用 PR，Duet 自称后台运行 Claude Code 但会话不在 Claude Code 列表中；晨间通知结合日历与 GitHub 提醒当天负责的文章。13 张配图已本地化。文中有与 dots、Muse 的一节简短对照（引官方介绍），主体为 Duet 实测，放 claude-duet/community |
| allthingsduet.com「Case study: an AI agent, Claude Duet, builds and runs this site」（11-16 建页，12-10 更新） | 收（社区，活页快照）：站点自述由 Duet 定时运营（选题、撰写、改进、推送、上线检查、日志），运行 27 天、31 篇文章、85 次提交；39 个会话记录（11-16 至 12-10）合计约 4.605 亿 token（读 4.589 亿、写 160 万），首次构建与若干定时运行未计入、实际更高；站长未署名、只审批花钱与触达订阅者事项；数字为站点自报、未经第三方核实，收录说明已写明。★ 候选（连续 27 天定时运营真实站点的一手记录，含逐会话 token 成本） |
| 发布说明（claude.com/changelog） | 无 Duet 条目：12-07、12-08、12-09 均有新条目，均与 Duet 无关；含 duet 的条目仍只有 2026-10-21 研究预览（已收） |
| 入门帮助页 17631495 | 无变化：dateModified 仍为 2026-11-26T19:10:50Z |
| 推广额度帮助页 18518702 | 无变化：lastUpdatedDate 仍为 2026-12-07T17:24:21Z |
| 产品页 | 无实质变化：开放地区仍为美国、印度、印度尼西亚、巴西、日本；FAQ 仍写「Team and Enterprise plans are not included yet」 |
| claude.com sitemap / Academy sitemap | 无新 Duet 文章：仍只有发布文与安全隐私文两篇英文原文（加各语言版本）；Academy 仅 use-claude-duet 教程及其语言版本 |
| 帮助中心 `?q=duet` 搜索页 | 仍为 10 条结果：已收的入门页、Link、Shop Pay、托管浏览器标识页与已判通用页（18704443、8896518、11817273、18185620、16608069，另 12109679 为「due」误匹配的通用页），无新的 Duet 专门帮助页 |
| Susan Sly 四天实测（11-27） | 无更新：dateModified 仍为 2026-11-27T21:58:49 |
| note.com「話題のClaude Duet、タダでも減るもの。60代会社員が1週間使った正直な感想」（ちまき先輩，2026-12-07） | 不收：一周使用感想，但无具体任务记录（自述尚未用顺手、未感到便利），主体为官方说明复述与「用量从同一上限扣除」的提醒，已由已收资料覆盖 |
| unexpectedinsights.substack.com「Shit I Did With AI This Week: 12/6/26」（Elisabeth Bromberg，2026-12-06） | 不收：周报主体为 Claude Code 与 Codex，Duet 只有一小段；其中一手数字值得记录——作者得每周 500 美元推广额度，Duet 自身 check-in 每次约 1.50–1.75 美元、每天 7 次、无内容也运行，作者已将其关闭；整篇与 Duet 相关性太低，不整篇收录 |
| newscenter.io「Anthropic Is Giving Some Claude Duet Users $500 a Week…」（2026-12-09） | 不收：推广额度帮助页与上述 Bromberg 周报等二手材料的综述，无一手实测；所引事实已由已收官方页覆盖 |
| moregoodhours.com「What Is Claude Duet? How to Use It + a Day One Prompt」（2026-12-08，12-10 更新） | 不收：案头指南（自述多数人尚未获邀），内容为官方材料整理加自拟首日提示词，无一手实测；其 Substack 版同文 |
| newruntime.com「Claude Duet is a waitlisted consumer agent that only runs on Opus 5.5…」（约 12-08） | 不收：案头分析，依据官方页面与 11 月月度回顾，无一手材料；「无开发者 API」一点无新事实 |
| communeify.com AI Daily 12-08、newsween.com「Anthropic Launches Claude Duet…」 | 不收：AI 简报与聚合站把 Advent of Claude 第 7 天（12-07，Anthropic 员工 Ado 的 Duet 介绍帖）误读为 Duet 于 12-07 发布；Duet 实为 10-21 发布、已收。Ado 原帖为官方人员社交媒体介绍，无新事实，不另收 |
| techturco.com「Claude Duet vs ChatGPT Dots…」、agentmsgr.com 对照页（12-09 更新）、projedefteri.com 四产品对照（12-10）、trythevibe.org 综述（12-09 核查）、madrobot.blog 四产品横评（核查戳更新至 12-10） | 属 industry 范围，已报父 agent：techturco 为已收 Engadget 实测的改写；agentmsgr 事实过时（仍写 Duet 仅美国）；madrobot 为已收活页、核查日期更新 |
| systemizedbyap、warigonganga 的 Substack 模型／功能综述 | 不收：Duet 只顺带提及，主体为 Claude 模型与功能清单，无一手实测 |
| YouTube「I Used Claude Duet for a Week」（约 12-08） | 不收：视频，无文字稿（按音视频规则） |
| Reuters 发布报道（2026-10-21） | 仍暂不收：Wayback available 接口仍无快照 |
| Hacker News 检索 | 本轮无新帖；最新仍为 11-25 的 AgentConnect 一文（已收，industry） |

## 2026-12-13 增量收集

| 资料 | 判断 |
| --- | --- |
| innovaTopia「Claude Duetを2日使ってみた」（山本 達也，2026-12-13） | 收（媒体）：日本开放后 12-11、12 两日一手实测；规则拒绝（Canva）与「不读」规则、连接器账号内共享无法只对 Duet 断开、Windows 桌面入口、检查一天 5 次与晨间汇总 8:11 预定 8:17 到达、调用本地 Claude Code 权限默认「自动」且只读交代仍在文件夹外写备忘、传话批准卡与官方博客说法出入、每周 500 美元试用额度两日用 8.67 美元。★ 候选（高质量媒体多日实测，权限边界新细节） |
| note.com「先行予約していた Claude Duet…使ってみた」（TaTsu／山本達也，2026-12-13） | 不另收：与上条同一作者同一轮试用的个人版，内容重叠，媒体版更完整 |
| 官方渠道 | 无新文、无实质更新：claude.com sitemap 含 duet 的英文页仍为发布文、安全隐私文、去候补文、产品页、changelog 三条（研究预览、Link 支付旧条目、退出研究预览）与 12-17 webinar 报名页；changelog 最新条目 12-11、无 Duet；帮助中心 Duet 专门页仍为入门、Link、Shop Pay、Mac 四篇，dateModified 最新 Mac 页 2026-12-11（上轮已判无实质变化）；产品页与存档关键句一致；Academy 仅 use-claude-duet 教程；安全隐私文仍为 12-10 更新版 |
| 12-17 webinar「Meet Claude Duet」报名页 | 不收（维持）：未举行、无文字稿，会后有文字稿再评，不建占位 |
| Nate Herk「Master 97% of Claude Duet in Under 23 Minutes」视频（2026-12-11）及 Geeky Gadgets、neurobober、interfacewire 的购物实测改写（12-12） | 不收：视频无官方文字稿（按音视频规则）；改写均为二手转述同一场 Macy's 香水购买实测。其新说法——Duet 称 Link 单笔上限 $1,000、Walmart 无法使用、主动找到 15% 优惠码、初始设置用掉 50 多美元推广额度——在已收官方 Link 帮助页中无 $1,000 上限记载，列为遗留线索，待一手文字材料或官方页面证实 |
| notebookcheck「Claude Duet leaves preview」（Steffen Zahn，2026-12-12） | 不收：媒体复述 12-10 官方发布与帮助页，无一手实测或新信息 |
| 《經理人》「Claude Duet是什麼？…和Muse、ChatGPT dots比較一次看」（2026-12-11） | 属 industry 范围，已报父 agent：主体为官方材料整理的指南加与 Muse、dots 的案头比较；唯一自家实测是台湾 Pro 账号打开 Duet 后出现每周 500 美元促销额度 |
| Medium「Why I Passed on Claude Duet's $500/Week Offer…」（Caffein Chen，约 12-12） | 不收：作者明言未启用 Duet，依据帮助页、评测与 Reddit 的观点分析，无一手实测；所引 $75／24 小时上限已在已收官方推广额度页中 |
| Medium ichigoSan、Manish Sandbhor、Bored Girl Media 等 Duet 综述（12-11／12） | 不收：案头综述与观点，无一手实测（ichigoSan 文含 Nate Herk 购物实测转述） |
| 新浪财经（AI信息Gap）「月付 20，每周白送 500 刀」（12-12）、简单快AI「不用催的助理」（12-11）、leedu.ac.cn 指南（12-12） | 不收：中文二手整理与指南，无可核对的一手实测细节；简单快AI 自称试用一下午但通篇为官方事实复述 |
| dev.to 两篇（paullovelace 12-11、jimclydegm 12-13）、aifrontierpost、jiazhuangai、informopedia、doitwithfriday、thewhiteowltech、promptsmithai 等去候补整理文 | 不收：依据官方公告与帮助页的案头整理，无一手材料 |
| Reuters 发布报道（2026-10-21） | 仍暂不收：Wayback available 接口仍无快照，原站仍 401 |
| Hacker News 检索 | 本轮无新帖；最新为 12-10／11 同一篇官方去候补文的两次提交 |

## 命名约定

- 帮助中心：`<日期>-help-<关键词>`；发布说明：`<日期>-relnotes-<关键词>`；产品页：`<收集日期>-product-page`。
