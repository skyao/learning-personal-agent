---
name: collect-gemini-spark
description: 收集 Gemini Spark（Google，2026-10 起改称 Gemini 的 Task 模式）的资料时使用：官方渠道、抓取方法、收录范围与已知问题。与 collect-sources 配合使用，通用流程与页面规则见 collect-sources。
---

# 收集 Gemini Spark 资料

通用流程、页面模板与翻译规则见 `skills/collect-sources/SKILL.md`。本文件只记录 Gemini Spark 特有的内容；与通用规则冲突时，以本文件为准。

## 状态

| 项目 | 值 |
| --- | --- |
| 产品目录 | `content/zh-cn/docs/gemini-spark/` |
| 发布日期 | 2026-05-19（Google I/O；先给受信测试者，随后美国 AI Ultra Beta） |
| 改名 | 2026-10 起界面改称「Task」：网页版约 10-01（Chrome Unboxed），Android 约 10-12（9to5Google）；Google 没有发正式公告，产品页和 Spark 更新日志随后下线或跳转 |
| 最后收集日期 | 2027-01-01（11:16轮：新收3篇——Allen 12-29繁中任务与对话同题对照（社区）、AI Navigator 12-14日文任务长测（社区，12-27更新，窗口前漏收补收）、ZDNET 12-20 Gemini agent打电话实测（媒体，原文URL已定位、原站403经Wayback 12-23快照补收）；CNET 12-29实测原文URL仍未定位；官方无新Task条目）；2026-12-31（美东22:25轮，即UTC 01-01 03:25，晚于23:16轮：新收2篇——CNET 12-29、ZDNET 12-20 一手实测★（前两轮遗留）；定位办法：先找Yahoo Tech的完整转载，页内嵌数据里有原站地址，fidelity填转载全文；官方无新条目）；2026-12-31（23:16轮：无新收；CNET 12-29与ZDNET 12-20两篇一手实测标题作者日期已确认、原文URL仍未定位未收；官方12-29月度汇总仅复述不收）；2026-12-31（11:16轮：无新收；CNET 12-29与ZDNET 12-20两篇一手实测原文URL未定位到、取不到可信全文，记报告待定位；Gemini Live专文非Spark/Task范围不收）；2026-12-31（补齐 12-13 以来：新收 3 篇（新 Gemini agent、Helium 默认模型、帮助页仅链接））；2026-12-13（22:16 轮次：本轮无新资料；Keyword RSS 最新仍 12-10 connected apps（未提 Task），总发布说明最新 Task 条目仍 2026.11.19，产品页 190 国口径不变；YouTube 实测视频无官方文字稿不收）；2026-12-13（10:16 轮次：本轮无新资料；Keyword RSS 最新仍 12-10 connected apps（未提 Task），总发布说明最新 Task 条目仍 2026.11.19，产品页 190 国口径不变；15 篇帮助页本轮全量比对完成（浏览器标识逐页下载均获真实页面），无实质变化，遗留全量比对已补；stackbrook 12-11 AI 起草案头指南、aifreshsignal 12-11–13 简报、neoteo 12-11 Pichai 承诺解说均无一手实测不收；Medium Roy Van Eijsselsteijn 七产品对照（12-11 核对）属 industry，留待 industry 轮次）；2026-12-12（22:16 轮次：本轮无新资料；Keyword 最新仍 12-10 connected apps，总发布说明最新 Task 条目仍 2026.11.19，帮助页抽查 3 篇无变化、15 篇全量比对仍待补）；2026-12-12（10:16 轮次：本轮无新收；Keyword 最新仍 12-10 connected apps，vocus 方格子 Task 生成 30 秒影片单任务实测偏薄按先例放弃，15 篇帮助页全量比对仍待补）；2026-12-11（22:16 轮次：本轮无新资料；Keyword RSS 最新仍 12-10 connected apps，案头指南/复述不收）；2026-12-11（10:16 轮次：本轮无新资料；Keyword RSS 最新仍 12-10 connected apps（已判不收），发布说明无 12 月 Task 条目，产品页口径不变；帮助页 17094507 抽查 reCAPTCHA 拦截已解除、关键条款与存档一致，其余 14 页全量比对仍待补；案头指南与转述均不收）；2026-12-10（22:16 轮次：本轮无新资料；官方 12-10 三件（Keyword connected apps 新增 any.do/ReadAI 等累计 70+、Workspace Updates plugins、Gemini in Chrome 技能更新）均未提 Task 模式，按范围不收，plugins/技能若进入 Task 再判；总发布说明最新 Task 条目仍 11-17/11-19，产品页 190 国口径不变；帮助页本轮因 reCAPTCHA 未做 15 页全文比对（上轮已全量复核），下轮须补；放弃 mokhames 沙特单次定时任务记录（窗口外、无新信息）等）；2026-12-10（10:16 轮次：本轮无新资料，官方原文更新 1 处——帮助页 17094196「Keep Activity」改称「History」，原文与译文同步改此一词、保持已翻译；Keyword RSS 最新仍为 12-08 Nano Banana 3 文，总发布说明最新 Task 条目仍为 11-17/11-19，产品页 FAQ 14 题与 190 国口径不变，其余 14 篇帮助页无实质变化（相册/模型页为已知平台措辞差异）；payforgpt 12-09 云端电脑指南与 gemini-ai-agent.com 12-09 可用性整理均为案头指南、无一手执行证据，不收；YouTube AI Trial 12-08 五任务实测视频只有自动生成字幕、无官方文字稿，不收；企业版 Gemini agent/minis 是否另行跟踪、cg-method Windows 版 Task 开关观察、官方 12 月 Android Drop Tasks 一节、winzheng 转载 TechCrunch 05-30 实测文，仍待 Sky 决定）；2026-12-09（22:16 轮次：本轮无新资料；12-09 企业版 Gemini agent 全球上线与 minis（官方 CEO 博客）属 Workspace 企业产品、非消费级 Tasks，是否另行跟踪待 Sky 决定；cg-method Windows 版 Task 开关观察待决定）；2026-12-09（10:16 轮次：本轮无新资料；Keyword RSS 最新仍为 12-08 Nano Banana 3 文（图像模型，正文无 Task 提及）；总发布说明最新 Task 条目仍为 11-17/11-19，无 12 月条目；产品页 FAQ 14 题题目与答案与 12-02 存档一致（仍含 190 国口径，差异仅为抽取 artifact）；15 篇帮助页本轮全部复核无实质变化（reCAPTCHA 拦截已解除，浏览器标识逐页下载 8 秒间隔均获真实页面；相册页与模型页的 Android/Computer 平台措辞差异为客户端标识造成，属已知 artifact；任务总览页一处双空格差异为抽取 artifact）；The Verge 12 月 sitemap（329 篇）无 Tasks 新文；12-02 扩围转述又添 theagentlog、digialps、lazygadget、allangles、acp.dpdns.org 等，均不收；juejin 12-07 中文整理文无作者一手实测、云端配置说法引自未具名 Reddit 帖，不收；freshsynapse Dots 对照属 industry，留待 industry 轮次判断；Medium Tech Byte 11-28 文窗口外且无实测，不收；12-09 当日 Google 企业版 Gemini agent 全球上线与 minis 发布属 Workspace 企业产品（10-08 先例），不属 Task 资料，列入报告请 Sky 决定是否另行跟踪；官方 12 月 Android Drop Tasks 一节与 winzheng 转载 TechCrunch 05-30 实测文是否收录，仍待 Sky 决定）；2026-12-08（22:16 轮次：本轮无新资料；Keyword RSS 新增 12-08 Nano Banana 3 文（图像模型，正文无 Task 提及）；总发布说明最新 Task 条目仍为 11-17/11-19，无 12-02 扩围条目；产品页 FAQ 14 题题目与答案与 12-02 存档一致（仍含 190 国口径，差异仅为抽取 artifact）；15 篇帮助页本轮未能复核——浏览器标识逐页下载（8 秒间隔）全部返回 reCAPTCHA 验证页（约 3.3 KB），不得绕过，留待下轮，上次全量比对为 12-06 10:16 轮次无变化；The Verge 12 月 sitemap（320 篇）无 Tasks 新文；12-02 扩围转述又添 8digits、techorcoffee、openmead、allangles 等，均不收；Skills 聊天内全球上线系列报道（官方博客原文为 09-30 窗口外旧文）不讲 Task，不收；官方 12 月 Android Drop Tasks 一节与 winzheng 转载 TechCrunch 05-30 实测文是否收录，仍待 Sky 决定）；2026-12-08（10:16 轮次：新收 1 篇——社区 1 篇（Plain AI Daily 指南 12-02，Google 11-30–12-02 间删去 Tasks 帮助页付费计划要求，附 Wayback 证据与 Personal Intelligence 撤回记录）；9to5Google 12-02 190 国免费稿已在库；digiopedia、aibase、lab.athene.com.tw、aifreshsignal 均为改写/指南/简报，不收）；2026-12-07（22:16 轮次：本轮无新资料；Keyword RSS 最新仍为 12-03 两篇；发布说明最新 Task 条目仍为 11-17/11-19；产品页 FAQ 仍为 14 题；帮助页 17094507 可直接下载，比对无实质变化；mentornet 12-05 文为 YouTube 首测二手转述、datastudios 12-03 文为案头整理，均不收；geoweb.tw dots/Tasks 同日文留待 industry 判断）；2026-12-07（10:16 轮次：本轮无新资料；Keyword RSS 最新仍为 12-03 月度回顾与假日购物趋势文（均已判不收）；12-02 扩围转述又添 digiopedia、AIbase 12-04、alphasignal、vestra、dataconomy、investorunion，均不收；15 篇帮助页本轮未复核（22:16 轮次为 reCAPTCHA 拦截，留待下轮）；theaispotlight 12-02 四产品同题实测属 industry，本轮已收；官方 12 月 Android Drop Tasks 一节与 winzheng 转载 TechCrunch 05-30 实测文是否收录，仍待 Sky 决定）；2026-12-06（22:16 轮次：新收 1 篇——媒体 1 篇（How-To Geek 12-06 晨间简报与健身计划一手实测）；Keyword RSS 最新仍为 12-03 月度回顾与假日购物趋势文（均已判不收）；总发布说明最新 Task 条目仍为 11-17/11-19；产品页 FAQ 14 题与 12-02 存档一致（仍含 190 国口径）；15 篇帮助页本轮未能复核——浏览器标识与默认标识逐页下载均返回 reCAPTCHA 验证页（约 3.3 KB），不得绕过，留待下轮，10:16 轮次当日已全量比对无变化；12-02 扩围转述又添 Perplexity 汇总页、iThome 12-03、aihot.news，均不收；Medium 四产品对照与 freshsynapse Dots 对照属 industry，留待 industry 轮次判断；dailyjade 小企业指南为视频二手整理、无一手实测，不收；The Verge 12 月 sitemap（237 篇）无 Tasks 新文；官方 12 月 Android Drop Tasks 一节与 winzheng 转载 TechCrunch 05-30 实测文是否收录，仍待 Sky 决定）；2026-12-06（10:16 轮次：本轮无新资料；Keyword RSS 最新仍为 12-03 月度回顾与假日购物趋势文（均已判不收）；总发布说明最新 Task 条目仍为 11-17/11-19，无 12-02 扩围条目；产品页 FAQ 14 题题目与答案与 12-02 存档一致（仍含 190 国口径）；15 篇帮助页本轮全部复核无实质变化（reCAPTCHA 拦截已解除，浏览器标识逐页下载均获真实页面；相册页与模型页的 Android/Computer 平台措辞差异为客户端标识造成，默认标识复核与存档一致）；12-02 扩围转述又添 botgrades 评分页、news.ondevice-tools、aitechnews.digital 转载、chinaz，均不收；openlux.ai 12-01 档位对照（32k 上下文、Hydrogen/Neon/Carbon 模型表）为已收帮助页的案头整理且六国口径已过时，不收；theaispotlight.com 12-02 四产品同题实测属 industry，留待 industry 轮次判断；官方 12 月 Android Drop Tasks 一节与 winzheng 转载 TechCrunch 05-30 实测文是否收录，仍待 Sky 决定）；2026-12-05（22:16 轮次：新收 1 篇——官方 1 篇（Google MENA 博客 Tasks 中东北非免费开放 12-03）；Keyword RSS 最新仍为 12-03 月度回顾与假日购物趋势文（均已判不收）；总发布说明最新 Task 条目仍为 11-17/11-19；产品页 FAQ 14 题与 12-02 存档一致（仍含 190 国口径）；15 篇帮助页仍未能复核（reCAPTCHA）；The Verge 12 月 sitemap（219 篇）无 Tasks 新文；12-02 扩围与 MENA 转述一批均不收；官方 12 月 Android Drop Tasks 一节（唯一新信息 Android 9+ 要求）是否收录，待 Sky 决定；winzheng.com Gemini Spark 文经核实为 TechCrunch 2026-05-30 实测文转载，非 WIRED 文，TechCrunch 原文不在库中，是否补收原文待 Sky 决定，本轮不收）；2026-12-05（10:16 轮次：本轮无新资料；Keyword RSS 最新仍为 12-03 月度回顾与假日购物趋势文（均已判不收）；总发布说明最新 Task 条目仍为 11-17/11-19，无 12-02 扩围条目；产品页 FAQ 14 题题目与答案与 12-02 存档一致（仍含 190 国口径）；15 篇帮助页本轮仍未能复核——浏览器标识逐页下载（8 秒间隔）全部返回 reCAPTCHA 验证页（约 1.6 MB sorry 页），与 12-04 22:16 轮次相同，不得绕过，留待下轮；12-02 扩围转述又添 Android Authority 12-03 短讯、gwarket 12-04 指南、vestra.ai、itscai、toolclove、aiforregulars、120hertz、newsy-today，均不收；TechRadar「I tried Google's free AI agent for handling everyday chores」实为已收 11-20 五任务实测文的镜像改标题，不收；官方 12 月 Android Drop 的 Tasks 一节（12-01，支持论坛帖）唯一新信息为 Android 9+ 要求，列入报告请 Sky 决定是否收录，不擅自收；freshsynapse 12-03 Dots vs Tasks 对照属 industry，留待 industry 轮次判断；Dazzlecast 与 Upaya 视频均无文字稿，不收；The Verge 12 月 sitemap（222 篇）无 Tasks 新文）；2026-12-04（22:16 轮次：本轮无新资料；Keyword RSS 最新仍为 12-03 月度回顾与假日购物趋势文（均已判不收）；总发布说明最新 Task 条目仍为 11-17/11-19；产品页 FAQ 7 题题目与答案与 12-02 存档一致（Q1 答案差异仅为链接抽取形式）；15 篇帮助页本轮未能复核——Google 改为返回 reCAPTCHA 验证页，默认标识重试仍被导向 sorry 页，留待下轮，10:16 轮次当日已全量比对无变化；12-02 扩围转述又添 ryza.si、gwarket、dataconomy、securityonline.info、riglabs.ai、ai-oriens（英/日）、news.aibase、techandbusiness.org、ithome、aihot.news、academy.raphitherabbit，均不收；theaiagentindex 目录综述页（06-07 发布、12-04 更新）为案头综述、无一手实测且定价信息已过时，不收；dev.to mango7777 指南自述未实测，不收；The Verge 12 月 sitemap 仅 Gemini 4 发布直播（模型通稿），无 Tasks 新文）；2026-12-04（10:16 轮次：本轮无新资料；Keyword RSS 最新仍为 12-03 月度回顾与假日购物趋势文（均已判不收）；总发布说明最新 Task 条目仍为 11-17/11-19；产品页 FAQ 与 12-02 存档一致（JSON-LD 逐条比对，14 题全同）；15 篇帮助页本轮全部复核无实质变化（8 秒间隔逐页下载，未再触发 429；模型页与相册页的差异为客户端标识造成的 Android/Computer 平台措辞，默认标识复核与存档一致；Mac 页一行差异为空白字符）；12-02 扩围转述又添 skimwire、hangout-bridges、chromegeek、mobaeo、ondevice-tools、techloy、europesays、jetstream、alphasignal、新浪财经、Android Headlines，均不收；zeblio Day 33（11-29，窗口外）标题称实测但正文只有测试方案、无实际测试结果，不收；neoteo 仍为 Lifehacker 二手转述；Upaya 视频仍无文字稿；aiagentslibrary Skills 评测为 10-05–06 窗口外；agihunt 为 Reddit 帖二手汇总且为 11-17 窗口外；The Verge 12 月 sitemap 无 Tasks 新文（仅 Gemini 4 发布与 NVIDIA RTX Spark）；产品页繁中版为同一内容的不同语言版本，记入 altUrls）；2026-12-03（22:16 轮次：本轮无新资料；Keyword RSS 新增 12-03 月度回顾（11 月 AI 新闻汇总），其中 Tasks 一段仅复述已收 11-17 博客、无新事实，假日购物趋势文不讲 Task；总发布说明最新 Task 条目仍为 11-17/11-19；产品页 FAQ 与 12-02 存档一致（已含 190 国口径）；15 篇帮助页本轮未能复核——批量下载触发 Google 429 限流，两次重试（间隔 2 分钟、换默认标识）仍被导向 sorry 页，留待下轮，10:16 轮次当日已全量比对无变化；12-02 扩围转述又添 itechify、bytewider、techinkey、urdupoint、aheadline.io、aitechnews.digital（9to5Google 转载）、gregglestv 用法指南，均不收；Top5Apps Spark 单品页属 industry 已收的 12 月横评，spiritt.ai 自我推广，均不收；The Verge 12 月 sitemap 无 Tasks 新文）；2026-12-03（10:16 轮次：官方原文更新 1 处——帮助页 17094710 计划「What you need」可用地区改为 Gemini 应用支持的所有地区（欧洲经济区、尼日利亚、瑞士、英国除外），不再分免费六国与订阅地区两层，原文覆盖、旧译文删除待重译；其余 14 篇帮助页比对无实质变化（模型页与相册页的差异为客户端标识造成的 Android/Computer 平台措辞，默认标识复核与存档一致；任务总览页与 Mac 页仅为空白字符差异）；Keyword RSS 最新仍为 11-30 黑五购物趋势文（不讲 Task）；总发布说明最新 Task 条目仍为 11-17/11-19；产品页 FAQ 与 12-02 存档一致；12-02 扩围的各路转述均不收，见判断记录）；2026-12-02（22:16 轮次：新收媒体 1 篇 ★——9to5Google 12-02 Tasks 免费扩至 190 国（依据 @GeminiApp 官宣帖文与帮助页核对，★，大规模放量）；官方原文更新 2 处——帮助页 17094507「What you need」可用地区改为 Gemini 应用支持的所有地区（欧洲经济区、尼日利亚、瑞士、英国除外），产品页常见问题同步改写，两页均按原文更新规则覆盖、旧译文删除待重译；Keyword RSS 最新仍为 11-30 黑五购物趋势文（不讲 Task）；总发布说明最新 Task 条目仍为 11-17/11-19，12-02 扩围尚无发布说明条目；其余 14 篇帮助页本轮未逐页核实（curl 取 Google 支持页只返回同意页），留待下轮；Android Headlines、TechProlonged、Bytewider、The Droid Guy、新浪科技、ETtoday、Calcalist 等 12-02 扩围转述均不收，见判断记录）；2026-12-02（10:16 轮次：新收媒体 1 篇——數位時代 Gemini Tasks 實測（11-30，Google AI Pro 帳號兩情境一手實測）；圖片已下載、index.md 未及写完，22:16 轮次补写后提交）；2026-12-01（22:16 轮次：新收社区 1 篇——note.com AI実験室 11-29 日本免费账户实测（30–60 秒完成三日阅读计划、16 项清单、首页才有任务开关）；帮助页 17208717 Mac 页新增一句（远程可操作 Mac 桌面应用，需先开权限），原文覆盖、旧译文删除待重译；其余 14 篇帮助页比对无实质变化；Keyword RSS 最新仍为 11-30 黑五购物趋势文（不讲 Task）；总发布说明最新 Task 条目仍为 11-17/11-19；产品页无实质变化）；2026-12-01（10:16 轮次：无新资料；Keyword RSS 最新仍为 11-30 黑五购物趋势文（不讲 Task）；总发布说明最新 Task 条目仍为 11-17/11-19；15 篇帮助页逐页比对无实质变化；产品页无实质变化；Upaya Academy 视频仍无文字稿）；2026-11-30（22:16 轮次：新收媒体 2 篇——Android Authority 11-27 Gemini Live 拆包（Activity 页未发布）、easyaihowtos 11-28 免费版一手实测；官方无更新（The Keyword 最新仍为 11-30 黑五购物趋势文，不讲 Task；发布说明最新仍为 11-19））；2026-11-30（10:16 轮次：新收 2 篇——9to5Google 11-24 Messages 接入 Tasks 一手实测 ★、帮助页 18920874 任务记忆（新页）；任务总览帮助页新增「Memory in Gemini tasks」一节，原文覆盖、旧译文删除待重译；总发布说明最新 Task 条目仍为 11-17/11-19；Keyword RSS 11-24 前无 Task 新文；其余 13 篇帮助页比对无实质变化（模型页与相册页仅为 Android/Computer 平台措辞差异）；Stack Review 11-25、chengrang、layer3labs 等二手汇总不收；Upaya 视频仍无字幕；Gemini 4 Hydrogen 发布文不收（模型通稿、无 Task 专节））；2026-11-29（22:16 轮次：新收 1 篇——ZDNET 11-18 Tasks 免费开放文（Wayback 20261119124236 快照首次可读，补收；单次 5 小时、32k 上下文窗口为新信息）；Inc. 11-18 全文已可读，用法指南、复述官方博客，无实测，不收；Keyword RSS 11-24 前无 Task 新文，总发布说明最新 Task 条目仍为 11-17/11-19，帮助页 tasks-and-workflows 与 schedules 与存档比对无实质变化；Medium Vedant 用法整理、empirex 指南均不收）；2026-11-29（10:16 轮次：新收 2 篇——Techno360 11-19 印度实测（补收，上轮漏收）、heysidekick 11-25 Tasks 与 Google Tasks 辨析；官方无新内容：Keyword RSS 11-24 前无 Task 新文，总发布说明最新 Task 条目仍为 11-17/11-19，帮助页 tasks-and-workflows 与 11-28 存档比对无实质变化；ZDNET 11-18 仍无快照、Inc. 11-18 仍读不到，本轮不收；YouTube Upaya Academy 五任务实测视频无官方文字稿，不收）；2026-11-28（22:16 轮次：补收媒体 3 篇 ★ 2 篇——TechRadar 11-20 免费 Tasks 五任务实测 ★、Lifehacker 11-24 实测 ★（两篇原站 URL 均已通过转载页链接定位并按原文全文收）、TechRadar 08-05 Chrome 内 Spark 实测（补收）；ZDNET 11-18 无快照、二手规则需用户同意，本轮不收；YouTube Upaya Academy 视频（AI 生成旁白）不收）；2026-11-28（10:16 轮次：无新资料；Keyword RSS 11-20 后无 Task 新文章，总发布说明的 Task 条目仍为 11-17/11-19，11-20 Connected Apps 文只顺带提任务不收）；2026-11-28（美东；增量：11-17 Task 免费开放——官方新收 10 篇：博客 2 篇（免费开放、Mac computer use）、总发布说明 11-17/11-19 节选、新产品页 overview/productivity、新帮助页 6 篇（远程计算机、邮件、短信、购买与付款、权限、代打电话）；帮助页 5 篇原文更新（任务总览、计划、技能、自定义应用、模型与档位）；媒体只复述公告，未收）；2026-11-10（增量：博客 RSS 无 Spark/Task 新文章；帮助页 tasks 与 schedules 删去「选择加入 Personal Intelligence」一条，原文与译文同步删除；媒体未见新资料）；2026-11-05（美东；第一轮：官方 14 篇、媒体 5 篇、社区 1 篇，其中 12 篇是旧笔记 learning-ai-agent 的 Gemini Spark 资料索引引用过的） |
| 实测材料 | 没有：旧笔记的 `agents/personal/gemini-spark/` 是 2026-10-21 至 10-26 的资料阅读与验证方案，没有账号实测，不迁入 |

## 收录范围

- 收：Spark / Task 本身的发布、更新、帮助页、产品页，专门写 Spark / Task 的报道和实测，以及用户对 Spark / Task 的一手问题记录。
- Gemini 应用的综合发布文只节选 Spark 部分（例如 I/O 发布文不收 Neural Expressive、Omni、Daily Brief）。Daily Brief 是另一个智能体功能，暂不收，以后若与 Task 合并再判断。
- 帮助中心：收专讲任务（tasks / task mode）的页面；技能、自定义 MCP 应用、相册工作流这类同时用于聊天和任务、但最早随 Spark 推出的页面也收。Personal Intelligence、过去聊天记忆、Connected Apps 总览等 Gemini 通用页不收（页面里没有任务小节）。
- 模型：按 tracking.md 的原则，只收说明模型用于 Spark / Task 的部分（例如 Gemini 3.7 Flash 发布文的「Improving Gemini Spark」一节，帮助页里任务模式按档位可用的模型表）。
- Chrome 的 auto browse 帮助页、Chrome 智能体安全设计文（2025-12-08）、Android 的 Gemini Task Automation（2026-02 起，Samsung 设备上的应用内自动化）不是 Spark 资料，不收。
- 只顺带提到 Spark 的 Google 博客文章（Windows 应用上线、技能进入聊天、新一批 Connected Apps 等）不收。
- Muse Spark（Meta 的模型）、NVIDIA RTX Spark 等同名事物与本产品无关，检索时排除。

## 官方渠道

| 渠道 | 地址 | 内容 | 抓取方法 |
| --- | --- | --- | --- |
| The Keyword 博客 | `blog.google/innovation-and-ai/products/gemini-app/...`；RSS `.../gemini-app/rss/`；sitemap `blog.google/en-us/sitemap.xml` | 发布与月度更新 | 直接下载，`extract.py auto`；正文在「Summaries were generated by Google AI」（或「This content is generated by Google AI」）之后、「Get the latest news from Google」之前，页首的分享按钮、音频播放器和 AI 摘要都要去掉。截至 2026-11-05，Spark 专题更新只有 6 月、7 月两篇 |
| Gemini Apps 帮助中心 | `support.google.com/gemini/answer/<id>?hl=en` | 任务、计划、Mac、技能、MCP、模型、相册 | 直接下载，选择器 `.cc`；页面不带日期，取收集日期。界面小图标是协议相对地址 `//lh3.googleusercontent.com/...`，改写站内链接时不能把它当成相对链接 |
| Spark 更新日志 | `support.google.com/gemini/answer/17171264` | 5–7 月逐日更新 | 现在跳转到 Gemini 总发布说明（`gemini.google/us/release-notes/`），用 Wayback 20260930003151 快照 |
| 产品页 | `gemini.google/overview/agent/spark/` | 定位、示例、常见问题 | 旧 Spark 产品页用 Wayback 20261011114836 快照（2026-11-28 起 `overview/agent/` 与 `overview/agent/spark/` 都跳转到新产品页 `gemini.google/overview/productivity/`，含 Tasks、Skills、Connected Apps 三部分，已另收为 `2026-11-28-tasks-product-page`；新页常见问题的题目在 `_accordionItemTrigger_` 按钮里，抽取前先把按钮换成 `<h3>`，Tasks 部分的示例提示词同样重复两次）；示例提示词在静态 HTML 中重复两次，常见问题的题目在折叠按钮里，要从 HTML 补回 |
| Gemini 总发布说明 | `gemini.google/us/release-notes/` | 全部 Gemini 功能 | 只在出现新的 Task 条目时节选 |

- 帮助中心有中文版（`?hl=zh-Hans`），按同一内容的不同语言版本记入 `altUrls`。
- 以后检查：The Keyword 博客 RSS 和 sitemap 中带 `spark` / `task` 的新文章，帮助中心任务页的「What you need」和限制是否变化（并发 15；计划 Pro/Ultra 50、Plus 与免费 10，2026-11-28 起），总发布说明里的 Task 条目。

## 媒体与社区检索

- 英文检索词：`"Gemini Spark"`、`Gemini "Task mode"`、`Gemini Spark hands-on`
- The Verge 不允许检索工具访问，但可以直接下载；文章地址从 sitemap 找：`theverge.com/sitemaps/entries/<年>/<月>`，`grep` 文章路径中的 `spark`、`gemini-task`。
- 检索结果里大量是聚合站和 AI 改写站（aitoolly、pulse.bot、aiflow、tokenfeed 等），只用来找原文标题和作者，不收。
- 中文：IT之家的发布稿只转述 I/O 公告，不收；中文横评已收在 industry（iThome 五大巨头比较）。

## 媒体与社区的判断记录

已收的不再列出。

| 资料 | 判断 |
| --- | --- |
| The Verge「Google Gemini Spark, Antigravity at I/O 2026」（Emma Roth，05-19）、Tom's Guide 发布稿（05-19）、IT之家（05-20） | 不收：复述发布文 |
| The Verge 短讯：Spark on Mac（07-01）、扩大开放给 Pro（07-23）、改用 3.7 Flash（08-13）、Google Photos 接入（09-04） | 不收：各自对应的官方博客、更新日志或帮助页已收 |
| The Verge「As AI gets better, it reveals an empty promise」（TC Sottek，06-03） | 不收：评论文，只顺带提到 Spark |
| The Verge「Gemini Task Automation is rolling out for real」（07-22） | 不收：Android 的应用内任务自动化，不是 Spark |
| The Verge「Google Gemini AI agent enterprise」（10-08） | 不收：Gemini Enterprise 的企业智能体 |
| The Vergecast 播客（944058） | 不收：没有文字稿 |
| dev.to「Testing Google's 24/7 AI Assistant Gemini Spark」 | 不收：页面已 404 |
| Layer3 Labs、FindSkill「Where did Gemini Spark go」等 | 不收：SEO 指南，改名信息已有 9to5Google 与 Chrome Unboxed 两篇一手观察 |

## 已知问题

- 2026-10 改名后，帮助页的用词从「Gemini Spark」改为「tasks / task mode」，旧链接中的锚点（如 `#gs_spark`）可能失效；收集时以当前页面为准，在 `dateNote` 注明改名。
- 价格说法不一：WIRED 写 AI Ultra「起价每月 100 美元」，The Verge 写「99.99 美元」，照录。
- 9to5Google 正文中有「Advertisement - scroll for more content」行，要删。

## 2026-11-10 增量收集

12 个产品在同一会话里一次跑完（用户 2026-11-10 要求；「一个产品一个会话」的规则保留）。

| 资料 | 判断 |
| --- | --- |
| 帮助页 tasks-and-workflows、schedules | 原文更新：「What you need」删去「Opt in to Personal Intelligence」 |
| 帮助页 gemini-models 等 | 未变。注意：帮助中心按客户端标识返回不同平台的步骤（curl 默认标识得到 Android 版，浏览器标识得到 Computer 版），比对时要用与第一次相同的标识 |
| android.com.pl「Gemini łączy Sparka z głównym czatem」（2026-10-13，波兰文） | 不收：改名观察，已有 9to5Google 与 Chrome Unboxed 两篇一手报道 |
| layer3labs、findskill、scaler 的改名解说 | 不收：SEO 指南 |

## 2026-11-28 增量收集

11-17 Task 对美国、日本、韩国、加拿大、澳大利亚、印度的免费用户开放（Gemini 4 Hydrogen），同时推出短信、邮件、Google Pay、代打电话。

| 资料 | 判断 |
| --- | --- |
| 博客「Put Gemini to work for you」（11-17）、「Let Gemini tackle repetitive chores on your Mac」（11-19） | 收。Mac 的 computer use 博客没写 Task，但帮助页 18766567 把它的权限放在任务线程里讲，并链到 tasks-on-mac，按 Task 资料收 |
| 总发布说明 2026.11.17、2026.11.19 条目 | 收为节选：比博客多了 Google Pay 虚拟卡、短信渠道的地址与运营商条件等 |
| 帮助页 18789153、18745518、18941404、18891937、18766567、18961634 | 收：都是讲任务的新页面 |
| 帮助页 17102773「Write effective skills」、18977944「Transfer skills from other platforms」 | 不收：技能写法与导入指南，不讲任务；主技能页已收 |
| 帮助页 tasks-and-workflows、schedules、skills、custom-apps、gemini-models | 原文更新，覆盖存档、改回待翻译。`Keep Activity` 改名 `History`；免费档的计划只能每天一次、按大致时段运行；模型表换成 Hydrogen / Neon / Carbon |
| 博客 Connected Apps 年末（11-20）、Canvas 四个用法（11-23） | 不收：不讲任务 |
| The Verge「Google’s Spark AI agent becomes ‘Tasks’」（Emma Roth，11-17）、「Gemini on Mac can now use your computer」（11-19） | 不收：复述官方博客 |
| 9to5Google 两篇（11-17）、Android Central（11-18）、Digital Trends（11-18） | 不收：复述公告，没有实测；Inc.（Aaron Mok）返回 403，标题看是用法指南 |
| The Verge「AI chatbots are recommending fake retail websites」（11-12） | 不收：聊天搜索的研究，不是 Task |
| Android Authority「Gemini's next desktop upgrade」（09-24） | 不收：泄露爆料，已被 11-19 正式发布取代 |
| online-tech-tips、letsdatascience、findskill、toolnavs、aitoolranked、technobezz、ppc.land 等 | 不收：聚合站与 SEO 改写 |

- 帮助中心按客户端标识返回不同平台步骤的情况因页而异：本轮比对时，google-photos-workflows 和 gemini-models 用 curl 默认标识与旧存档一致，其余页面浏览器标识与默认标识结果相同。比对时两种都下载，选与旧存档差异少的。新页面一律用浏览器标识（Computer 视图）。

## 2026-11-29 增量收集

| 资料 | 判断 |
| --- | --- |
| Techno360「Gemini Tasks Free in India & US」（Ramakanth Reddy，11-19） | 收（补收，上轮漏收）：两项一手实测（手机比价成表、每日新闻定时），附印度免费版与美国专属功能对照表；图片懒加载，抽取前把 `data-src` 换回 `src` |
| heysidekick「Tasks in Gemini vs Google Tasks」（Mandeep Singh，11-25） | 收：独立分析，辨析智能体与待办清单，指出批量删除无需确认的帮助页细节；作者开发 Google Tasks 应用 Sidekick，文末推广已略去 |
| Keyword RSS 11-24 金州勇士、11-23 Canvas、11-18 低内存 Android、11-19 迁移历史 | 不收：均不讲任务 |
| 总发布说明 | 无 11-19 之后的新 Task 条目；帮助页 tasks-and-workflows 与 11-28 存档比对，去链接形式差异后无实质变化 |
| 9to5Google（11-17）、Android Central（11-18）、Android Police（11-17）、PhoneArena（11-18）、TechCrunch（11-17）、Thurrott（11-18） | 不收：复述 11-17 公告，无实测 |
| ZDNET 11-18 | 仍不收：Wayback available 接口查两个可能地址均无快照，CDX 查询 504；一手全文仍不可读 |
| Inc.（Aaron Mok，11-18） | 不收：只下载到 769 字节验证页，仍读不到；标题与摘要看是用法规指南，无实测迹象 |
| YouTube Upaya Academy「Gemini Tasks Tested: Only 3 of 5 Jobs Got Done」（实测 11-23，约 11-27 发布） | 不收：无官方文字稿；timedtext 接口未返回字幕轨道，视频描述页的章节摘要不是完整文字稿 |
| explainx.ai（11-17）、thedeveloperstory（11-22）、dev.to（haroonch）、emergent.sh、ainu.se、asiadaily.org、howtoai.com | 不收：公告复述或聚合改写，无一手实测 |
| neoteo.com（11-24 实测述评） | 不收：二手汇总已收的 Lifehacker 原文，无新信息 |
| welpmagazine（11-18） | 不收：自述基于 9to5Google 与 Android Central 的二手整理 |
| threatcluster.io | 不收：新闻聚类页 |
| seoml.com（11-19，中文）、vibefix.work（中文） | 不收：整理或复述官方博客，无一手实测、无新事实 |

## 2026-11-29 增量收集（22:16 轮次）

| 资料 | 判断 |
| --- | --- |
| ZDNET「You can use Google's Spark AI agent, renamed Tasks, for free now – with limits」（Radhika Rajkumar，11-18） | 收（补收）：Wayback 20261119124236 快照首次可读；单次 5 小时、32k 上下文窗口为已收资料中没有的新信息，另附 Gewirtz 10 月实测 Spark 时的用量数据（4 项测试只用 20% 额度） |
| Inc.「Google Just Made Gemini's Personal Assistant Free. Use It to Handle These Everyday Tasks」（Aaron Mok，11-18） | 不收：全文已可读，系官方博客的复述加设置步骤的用法指南，无作者实测、无新事实 |
| Medium「Gemini Tasks Is Now Free: How to Hand Off Your Busywork」（Vedant Chhajed，11 月） | 不收：按帮助页整理的用法指南，无一手实测 |
| empirex.org「What Is Gemini Tasks?」（11 月） | 不收：SEO 指南，整理官方博客与帮助页，无一手实测 |
| explainx.ai（11-17） | 不收：已判过（11-29 10:16 轮次） |
| Keyword RSS、总发布说明、帮助页 tasks-and-workflows 与 schedules | 无新内容（见状态） |

## 2026-11-30 增量收集

| 资料 | 判断 |
| --- | --- |
| 9to5Google「Google Messages replacing old Gemini with new ‘tasks’ chat」（Abner Li，11-24） | 收 ★：一手实测，Messages 测试版 20261120_01_RC00 把 Gemini 按钮改为打开 Channels 设置页，作者试用数日，Tasks 每天早上主动发来日程、降价、订阅、旅行与包裹提醒；正文用 `.post-content` 抽取，页脚推广与广告已删 |
| 帮助页 18920874「Manage Memory in Gemini tasks」 | 收（新页）：由任务总览页新增的「Memory in Gemini tasks」一节链接发现；要求 Pro/Ultra 订阅，韩国不在可用地区；「How to use memory in Gemini Tasks」小节下只有平台选择器、无静态正文 |
| 帮助页 17094507 任务总览 | 原文更新：新增「Memory in Gemini tasks」一节（开启记忆后保存任务相关信息以个性化后续回复）；原文存档已覆盖，旧译文删除，translation 改回待翻译 |
| 帮助页其余 13 篇（查找与管理任务、计划、技能、自定义应用、相册、模型、Mac、邮件、短信、电话、购买与付款、远程计算机、权限） | 与存档比对无实质变化；模型页与相册页的差异仅为 Android/Computer 平台措辞（客户端标识造成），不是原文更新。比对时须按各页存档的 sourceUrl 逐一配对，不要凭记忆排 answer ID |
| Keyword RSS、总发布说明 | RSS 11-24 前无 Task 新文（11-23 Canvas、11-20 Connected Apps 均不讲任务）；总发布说明最新 Task 条目仍为 11-17/11-19 |
| Stack Review「Is Google Tasks AI worth it?」（Owen Marsh，11-25） | 不收：案头综述，无作者一手实测，事实均引自已收的 ZDNET 与 TechRadar；定价对照（Dots、Claude Duet、Muse）为二手整理 |
| chengrang.com「Gemini Tasks - AI Tool Review」 | 不收：工具目录页的 AI 综述，无一手实测；原站对直接下载返回空页面，取不到全文 |
| layer3labs「Gemini Spark Explained」 | 不收：SEO 指南，整理官方博客与帮助页（已判过，更新后仍是整理） |
| juliangoldie.com「Hermes vs Gemini Spark」 | 不收：案头整理、无实测，且对照方 Hermes 不在跟踪内 |
| gadgets360、gadgethacks、androidheadlines、techprolonged、dijitaliyidir、ainu.se、threatcluster、santaclaritatimes 等 | 不收：均为 9to5Google 11-24 文的二手转述 |
| Thurrott 11-18、TechCrunch 11-17 | 不收：复述 11-17 公告，无实测 |
| siliconainews 11-18 | 不收：AI 生成的新闻摘要站 |
| Android Police「用 Gemini 建 Google Tasks 竞品」（11-29） | 不收：讲 Gemini 4 在 Antigravity 里写代码、做的是待办清单应用，不是 Task 模式 |
| neoteo「Gemini vs Claude 应用搭建」 | 不收：不是 Task |
| 9to5Google「New Gemini setting lets you keep chat history, but turn off AI training」 | 不收：Gemini 通用隐私设置，不讲任务 |
| 博客「Introducing Gemini 4 Hydrogen」（11-12） | 不收：模型通稿，讲编码、Antigravity 编排与跑分，无 Task 专节；Hydrogen 驱动 Tasks 的事实已在 11-17 博客与模型帮助页中 |
| YouTube Upaya Academy「Gemini Tasks Tested: Only 3 of 5 Jobs Got Done」 | 仍不收：timedtext 接口仍无字幕轨道，无文字稿 |

## 2026-12-01 增量收集（22:16 轮次）

| 资料 | 判断 |
| --- | --- |
| note.com「無料で『任せっぱなし』ができるか｜Geminiの新機能『タスク』に1件頼んでみた」（AI実験室，11-29，日文） | 收：日本免费账户一手实测，网页版交办三日阅读计划，09:24 发出、09:25 完成（约 30–60 秒），全程无确认提问，免费额度内完成、未出现付费提示；成果为带标签页的 HTML 报告、16 个检查项；首次使用的两段式说明对话框有一次点击失败、任务开关只在新建对话首页可见为新细节；正文无截图，头图与头像为装饰已略去 |
| 帮助页 17208717（Mac 上的任务） | 原文更新：「远程控制 Mac 上的 Gemini 应用」一节新增一句，远程也可让 Gemini 操作 Mac 上的桌面应用，需先开启相应权限；原文存档已覆盖，旧译文删除，translation 改回待翻译，摘要已按新版改 |
| 帮助页其余 14 篇 | 与存档比对无实质变化；模型页与任务总览页的残留差异仅为链接形式的抽取 artifact（相对/绝对地址、`?` 后缀），不是原文更新 |
| Keyword RSS、总发布说明、产品页 | RSS 最新仍为 11-30 黑五购物趋势文，不讲任务；总发布说明最新 Task 条目仍为 11-17/11-19；产品页比对无实质变化（示例提示词重复两次为已知抽取现象，FAQ 折叠按钮未转标题所致的标题层级差异不算更新） |
| note.com「Geminiの『タスク』が日本でも無料に」（暮らしの余白研究室，约 11-19，日文） | 不收：整理官方博客、发布说明与帮助页，作者自述未验证实际画面，无一手实测 |
| digestai.news「Gemini rolls out Tasks feature to free plans」（11-29） | 不收：AI 摘要站，二手转述 note.com AI実験室的实测文 |
| powerdrill.ai「Gemini Tasks: What's New, Free Access in Six Countries, and Alternatives」 | 不收：案头指南，整理官方博客与帮助页，无一手实测 |
| plainaidaily、promptline.net 的改名/免费指南 | 不收：SEO 指南，整理官方博客与帮助页；其中 Personal Intelligence 要求取消的时间线考证与已收记录无出入、无新事实 |
| layer3labs「Gemini Spark Disappeared」 | 不收：SEO 指南（已判过） |
| incbusiness.in、brandimpact.com.ng、contentbuffer.com | 不收：11-17 公告的复述或改写，无实测 |
| enjoy.dev「Google hints at Gemini plans in other agent apps from December 2」 | 不收：讲 Antigravity 条款变化与 Gemini 订阅用于其他 agent 应用、12 月 2 日未公布的动作，不是 Task 资料 |
| vibefix.work 中文整理文 | 不收：整理/复述官方博客（已判过） |
| neoteo 11-24、Stack Review 11-25 | 不收：二手汇总（已判过） |
| YouTube Upaya Academy「Gemini Tasks Tested: Only 3 of 5 Jobs Got Done」 | 仍不收：无文字稿 |

## 2026-12-03 增量收集

| 资料 | 判断 |
| --- | --- |
| 帮助页 17094710「Create & manage schedules for tasks in Gemini」 | 原文更新：「What you need」可用地区由免费六国 + 其他地区订阅用户两层，改为 Gemini 应用支持的所有地区（欧洲经济区、尼日利亚、瑞士、英国除外），不再要求订阅；原文存档已覆盖，旧译文删除，translation 改回待翻译，摘要已按新版改 |
| 帮助页其余 14 篇 | 与存档比对无实质变化；17094507 任务总览页与 17208717 Mac 页的差异仅为空白字符；18116629 相册页与 18648722 模型页的差异为客户端标识造成的 Android/Computer 平台措辞，用 curl 默认标识复核与存档一致 |
| Keyword RSS、总发布说明、产品页 | RSS 最新仍为 11-30 黑五购物趋势文，不讲任务；总发布说明最新 Task 条目仍为 11-17/11-19；产品页 FAQ（JSON-LD 逐条比对）与 12-02 存档一致 |
| 12-02 扩围转述：itechify、itscai、techinkey、infobae（EFE 通稿西文版）、新浪科技、unwire.hk、baudrate.tw、markenote.jp（AB通信）、jetstream.blog、teknoblog（土耳其文）、Android Headlines、indivisiblevision.org | 不收：均为 12-02 @GeminiApp 官宣与帮助页的复述/整理，无一手实测、无新事实；其中 markenote.jp 考证较细（指出博客与发布说明尚未更新 190 国），仍是二手整理 |
| neoteo.com「Gemini Tasks review」（11-27） | 不收：转述已收的 Lifehacker 11-24 实测文，无作者一手实测 |
| digestai.news 11-29 摘要 | 不收：AI 摘要站，转述已收的 note.com AI実験室实测文 |
| evermx.com「Gemini Tasks Goes Free」 | 不收：整理官方博客与媒体报道的案头文，无一手实测 |
| YouTube Upaya Academy「Gemini Tasks Tested: Only 3 of 5 Jobs Got Done」 | 仍不收：无文字稿 |
| Android Police「用 Gemini 建 Google Tasks 竞品」（11-29） | 不收：已判过，讲 Gemini 4 在 Antigravity 里写代码、做待办清单应用，不是 Task 模式 |
| The Verge 12 月 sitemap | 无 Gemini Tasks 新文；命中一篇 NVIDIA RTX Spark 笔记本，与本产品无关 |

## 2026-12-03 增量收集（22:16 轮次）

| 资料 | 判断 |
| --- | --- |
| Keyword RSS 新增 12-03「The latest AI news we announced in November 2026」（月度回顾） | 不收：Tasks 一段仅复述已收 11-17 博客（六国免费、美国代打电话与 Google Pay），无新事实；其余内容为 Search、Gemini 4 Neon、Ask Maps 等，不讲 Task |
| Keyword RSS 12-03「3 Gemini holiday trends」 | 不收：假日购物趋势与提示词，不讲 Task |
| 总发布说明 | 最新 Task 条目仍为 11-17/11-19，无新增 |
| 产品页 `gemini.google/overview/productivity/` | FAQ 与 12-02 存档一致（已含 190 国口径：欧洲经济区、瑞士、英国、尼日利亚除外），无实质变化 |
| 15 篇帮助页 | 本轮未能复核：批量下载触发 Google 429，两次重试（间隔 2 分钟、换默认标识）仍被导向 sorry 页；10:16 轮次当日已全量比对无变化，留待下轮 |
| 12-02 扩围转述新增：itechify、bytewider、techinkey、urdupoint（12-03）、aheadline.io（瑞典文 AI 摘要）、aitechnews.digital（9to5Google 12-02 文转载） | 不收：均为 @GeminiApp 官宣与帮助页的复述/整理，无一手实测、无新事实 |
| gregglestv.com「How to Use Gemini Tasks, Now Free in 190 Countries」（12-03） | 不收：按帮助页整理的分步用法指南，无作者一手实测 |
| Top5Apps Gemini Spark 单品页（12 月更新） | 不收（本产品口径）：属 industry 已收的 Top5Apps 五款横评 12 月更新，单品页无新增一手内容 |
| spiritt.ai「Gemini Spark vs Claude Duet vs OpenAI dots」 | 不收：自家产品 SPIRITT 的推广对照，自排第一 |
| The Verge 12 月 sitemap | 无 Gemini Tasks 新文；Gemini 4 发布文（12-02）属模型通稿、按模型收录原则不收 |

## 命名约定

- 博客：`<日期>-<slug 关键词>`，例如 `2026-06-30-spark-updates-june`；帮助页：`<收集日期>-help-<主题>`；产品页快照：`<快照日期>-spark-product-page`。
- 媒体：`<日期>-<媒体>-<关键词>`；社区：`<日期>-<平台>-<关键词>`。

## 2026-12-04 增量收集

| 资料 | 判断 |
| --- | --- |
| Keyword RSS | 无新 Task 文：最新仍为 12-03 月度回顾与假日购物趋势文（均已判不收） |
| 总发布说明 | 最新 Task 条目仍为 11-17/11-19，无新增；12-02 扩围尚无发布说明条目 |
| 产品页 `gemini.google/overview/productivity/` | FAQ 与 12-02 存档一致：14 题题目全同，答案经 JSON-LD 逐条比对一致（仍含 190 国口径）；示例提示词重复两次为已知抽取现象；繁中版 `gemini.google/tw/overview/productivity/?hl=zh-TW` 为同一内容的不同语言版本，记入已收页 altUrls |
| 帮助页 15 篇 | 本轮全部复核，无实质变化：标题列表全部一致；模型页（18648722）与相册页（18116629）的差异为客户端标识造成的 Android/Computer 平台措辞，默认标识复核与存档一致；Mac 页（17208717）一行差异为空白字符；其余各页差异仅为空白字符与链接形式。本轮 8 秒间隔逐页下载，未再触发 429（上轮批量下载触发 429 的教训：帮助页下载须逐页放慢节奏） |
| 12-02 扩围转述新增：skimwire（免费档与 Pro 对照指南）、hangout-bridges（用法指南）、chromegeek、mobaeo（9to5Google 转述）、news.ondevice-tools.com（9to5Google 转述）、techloy（AI 简报）、europesays（MLQ.ai AI 新闻）、jetstream.blog（日文整理）、alphasignal.ai（AI 摘要）、新浪财经（12-03）、Android Headlines | 不收：均为 12-02 @GeminiApp 官宣与帮助页的复述/整理，无一手实测、无新事实；其中 hangout-bridges 转引 Josh Woodward X 帖「希望接下来为欧洲启用」（无日期），仍是二手转述 |
| zeblio.com「Gemini Tasks Errand Test: What Google Says (Day 33)」（Niwas S，11-29） | 不收：标题称实测，但正文只有测试方案（选一件琐事、设支出上限、截屏记录每次停顿）与官方说法的复述，无实际执行的测试结果，且为推广免费 PDF 与 Instagram 短视频的营销文；日期亦在窗口外（11-29） |
| neoteo.com「Gemini Tasks review: useful workflows, human checks」 | 不收：仍为已收 Lifehacker 11-24 实测文的二手转述，无作者一手实测 |
| gregglestv.com「How to Use Gemini Tasks, Now Free in 190 Countries」 | 不收：已判过（12-03 22:16 轮次），按帮助页整理的分步用法指南 |
| bytewider.com「Gemini Tasks Free in 190 Countries」 | 不收：已判过（12-03 22:16 轮次），案头整理 |
| aiagentslibrary.com「Gemini Skills Review: I Tested 10 Real Work Tasks」（10-05–06） | 不收：窗口外（10 月）；且测的是 Spark 桌面应用中的 Skills 迁移，非 Task 模式本身；作者自营 Skills 库，评分系事后编辑评分 |
| agihunt.info「Gemini desktop app review: task feature fails…」（转述 Reddit Paradox-Of-Life 11-17 帖） | 不收：Reddit 帖的二手汇总，且日期在窗口外（11-17）；原帖为 Mac 桌面应用单次对比观察，未见一手验证 |
| YouTube Upaya Academy「Gemini Tasks Tested: Only 3 of 5 Jobs Got Done」 | 仍不收：无文字稿；视频描述页的章节摘要与测试说明不是完整文字稿 |
| The Verge 12 月 sitemap（108 篇） | 无 Gemini Tasks 新文；仅 Gemini 4 发布直播（模型通稿、按模型收录原则不收）与 NVIDIA RTX Spark 笔记本（同名无关产品） |
| flockbay.com「Gemini 3.1 Pro Preview for Godot 4」 | 不收：模型编码跑分，非 Task 模式 |

## 2026-12-04 增量收集（22:16 轮次）

| 资料 | 判断 |
| --- | --- |
| Keyword RSS、总发布说明、产品页 | RSS 最新仍为 12-03 月度回顾与假日购物趋势文（均已判不收）；总发布说明最新 Task 条目仍为 11-17/11-19；产品页 FAQ 7 题题目全同、答案逐条比对一致（Q1「here」链接为抽取形式差异，不是原文更新） |
| 帮助页 15 篇 | 本轮未能复核：15 篇全部返回 reCAPTCHA 验证页（3.3 KB），浏览器标识与默认标识均被导向 google.com/sorry（与 12-03 22:16 轮次的 429 不同，本轮为验证码拦截；不得绕过）；10:16 轮次当日已全量比对无变化，留待下轮 |
| 12-02 扩围转述新增：ryza.si、gwarket.com、dataconomy、securityonline.info、riglabs.ai、ai-oriens（英/日双语）、news.aibase、techandbusiness.org、ithome（12-03）、aihot.news、academy.raphitherabbit.com（繁中指南） | 不收：均为 12-02 @GeminiApp 官宣与帮助页的复述/整理，无一手实测、无新事实；其中 ryza.si、gwarket.com、academy.raphitherabbit 均自述未实测，aihot.news 为 AI 聚合简报 |
| theaiagentindex.com「Tasks in Gemini Review (2026)」（2026-06-07 发布、2026-12-04 更新） | 不收：产品目录式案头综述，无署名、无一手实测；定价一节已过时（仍写 190 国以外需 Pro/Ultra，与 12-02 扩围矛盾） |
| dev.to mango7777「How to Assign Free Gemini Tasks and Text Gemini in Google Messages」（约 11-27） | 不收：自述未实测（"We haven't tested this ourselves"），按官方博客与 9to5Google 整理的用法指南 |
| YouTube Upaya Academy「Gemini Tasks Tested: Only 3 of 5 Jobs Got Done」 | 仍不收：无文字稿 |
| The Verge 12 月 sitemap | 无 Gemini Tasks 新文；仅 Gemini 4 发布直播（模型通稿、按模型收录原则不收） |
| Gemini Discord 11-20 Tasks 直播演示（aihot.news 提及） | 无可收录的文字记录或回放文字稿，aihot.news 本身为聚合简报，不收 |

## 2026-12-05 增量收集（10:16 轮次）

| 资料 | 判断 |
| --- | --- |
| Keyword RSS、总发布说明、产品页 | RSS 最新仍为 12-03 月度回顾与假日购物趋势文（均已判不收）；总发布说明最新 Task 条目仍为 11-17/11-19，无 12-02 扩围条目；产品页 FAQ 14 题题目与答案与 12-02 存档一致（仍含 190 国口径，Q1 答案逐条比对一致） |
| 帮助页 15 篇 | 本轮仍未能复核：浏览器标识逐页下载（8 秒间隔）15 篇全部返回 reCAPTCHA 验证页（约 1.6 MB sorry 页），与 12-04 22:16 轮次相同（12-03 22:16 轮次为 429）；不得绕过，留待下轮；10:16 轮次当日（12-04）已全量比对无变化 |
| Android Authority「Gemini Tasks is now going global, but Europe has to wait」（12-03） | 不收：仅据 Josh Woodward X 帖的短讯复述（约 300 词），无实测；唯一新增为 Woodward 跟帖「We're hoping to enable it for Europe next… stay tuned!」，无日期、无承诺，不足以单独成篇 |
| gwarket.com「Gemini Tasks Free Plan: Schedule Limits and Missing Button」（12-04） | 不收：自述未实测（"we did not test it"），按帮助页整理的用法指南 |
| vestra.ai「What is Gemini Tasks? Where it's free and what it can do」（12-02） | 不收：自述未实测；定价一节已过时（仍写仅六国免费，与 12-02 扩围矛盾） |
| itscai.com「Gemini Tasks Is Now Free in 190 Countries」（12-03） | 不收：案头整理，无一手实测 |
| toolclove.com「Gemini Tasks Free: How to Turn It On (2026 Guide)」（约 12-04） | 不收：按官方与 Android Headlines 整理的用法指南，无一手实测 |
| aiforregulars.com「Gemini Tasks Free in 190 Countries: What to Know」 | 不收：案头整理，无一手实测 |
| 120hertz.com「Gemini Tasks goes free in 190 countries, Europe left out」（12-03） | 不收：12-02 官宣的短讯复述，无实测 |
| newsy-today.com「Google Expands Free Gemini Tasks to 190 Countries, Excludes Europe」 | 不收：据 TecheNet 的二手转述 |
| theaiagentindex.com「Tasks in Gemini Review (2026)」 | 不收：12-04 更新已判过（案头综述、定价过时），本轮内容无变化 |
| TechRadar 镜像：a8q9.cn、huelv.com、thefoxdaily.com「I tried Google's free AI agent for handling everyday chores」 | 不收：实为已收 11-20 五任务实测文（Eric Hal Schwartz，换机油、充电线、毛衣退货三段测试均在已收原文中），镜像改标题 |
| 官方 12 月 Android Drop 的 Tasks 一节（support.google.com/android/thread/479830019，12-01） | 不收本轮，列入报告请 Sky 决定：11 项功能合集中的一段，其余内容与已收 12-02 扩围报道重复；唯一新信息为 Android 9+ 要求 |
| freshsynapse.com「ChatGPT Dots vs Gemini Tasks」（12-03） | 属 industry（两产品对照，自称有实测），不属本产品目录，留待 industry 轮次判断 |
| YouTube Dazzlecast「Free Gemini Tasks: I Tested 3 Marketing Jobs」（约 11-25） | 不收：无官方文字稿，视频描述不是完整文字稿 |
| YouTube Upaya Academy「Gemini Tasks Tested: Only 3 of 5 Jobs Got Done」 | 仍不收：无文字稿 |
| The Verge 12 月 sitemap（222 篇） | 无 Gemini Tasks 新文；仅 Gemini 4 发布直播（模型通稿、按模型收录原则不收）与 NVIDIA RTX Spark 笔记本（同名无关产品） |
| 12-02 扩围转述其余已判过：chromegeek、itechify、bytewider、mobaeo、hangout-bridges、ryza.si、riglabs.ai、techandbusiness.org、alphasignal、infobae、news.aibase、europesays、Android Headlines | 均不收：复述/整理，无一手实测 |

## 2026-12-06 增量收集（10:16 轮次）

| 资料 | 判断 |
| --- | --- |
| Keyword RSS、总发布说明、产品页 | RSS 最新仍为 12-03 月度回顾与假日购物趋势文（均已判不收）；总发布说明最新 Task 条目仍为 11-17/11-19，无 12-02 扩围条目；产品页 FAQ 14 题题目与答案与 12-02 存档一致（仍含 190 国口径，Q1 答案逐条比对一致，差异仅为 HTML 实体与链接抽取形式） |
| 帮助页 15 篇 | 本轮全部复核，无实质变化：reCAPTCHA 拦截已解除，浏览器标识逐页下载（8 秒间隔）均获真实页面（约 1.6 MB）；13 篇与存档逐字一致；相册页（18116629）与模型页（18648722）浏览器标识版为 Computer 平台措辞，curl 默认标识复核与存档一致，属已知客户端标识差异，不是原文更新 |
| 12-02 扩围转述新增：botgrades.com 评分页（12-03 更新，B 级）、news.ondevice-tools.com（12-02，9to5Google 转述）、aitechnews.digital（12-02，9to5Google 转载）、chinaz.com（12-02） | 不收：均为 12-02 @GeminiApp 官宣与帮助页的复述/整理，无一手实测、无新事实；botgrades 自述非实测实验室测试（"not hands-on lab testing"），按已收资料与第三方报道打分 |
| openlux.ai「Free Gemini Tasks on Hydrogen: 32K Context vs 1M on Pro」（约 12-01） | 不收：窗口外（12-01）；按已收帮助页（模型页、用量页）整理的案头对照，32k 上下文与 Hydrogen/Neon/Carbon 模型表库内已有；「六国免费未变」一节与 12-02 扩围矛盾，已过时 |
| bytewider.com、hangout-bridges.com、itscai.com、vestra.ai、chromegeek、itechify、ryza.si、Android Headlines、news.aibase | 不收：12-02 扩围复述/整理，已判过，本轮内容无变化 |
| theaispotlight.com「Gemini Tasks vs Grok Bot vs Claude Duet vs Meta Muse: Same-Prompt Test Results」（12-02） | 属 industry（四产品同题实测：黑五购物、洛杉矶周末游、从零开店，单人单次测试、作者自述仅作一个数据点，结论为免费 Gemini Tasks 暂列第一），不属本产品目录，留待 industry 轮次判断 |
| freshsynapse.com「ChatGPT Dots vs Gemini Tasks」（12-03） | 属 industry，留待 industry 轮次判断（12-05 轮次已记） |
| YouTube Dazzlecast「Free Gemini Tasks: I Tested 3 Marketing Jobs」、Upaya Academy「Gemini Tasks Tested: Only 3 of 5 Jobs Got Done」 | 仍不收：无官方文字稿 |
| The Verge 12 月 sitemap（228 篇） | 无 Gemini Tasks 新文；仅 Gemini 4 发布直播（模型通稿、按模型收录原则不收）与 NVIDIA RTX Spark 笔记本（同名无关产品） |
| 官方 12 月 Android Drop 的 Tasks 一节（support.google.com/android/thread/479830019，12-01） | 仍待 Sky 决定是否收录（唯一新信息 Android 9+ 要求） |
| winzheng.com 转载的 TechCrunch 2026-05-30 实测文 | TechCrunch 原文是否补收仍待 Sky 决定，本轮不收 |

## 2026-12-06 增量收集（22:16 轮次）

| 资料 | 判断 |
| --- | --- |
| How-To Geek「My morning routine now runs on one Gemini prompt instead of five apps」（Vishwamoorthy Ramakrishnan，12-06） | 收：媒体一手实测，晨间简报（日历、预报、新闻、邮件）与五日健身计划（Apps Script 每晚 9 点检查、未完成自动顺延）两项日常自动化；轮播图组在静态页中重复四次，已去重保留一套；封面图、演示动画与 8 张截图已本地化 |
| Keyword RSS、总发布说明、产品页 | RSS 最新仍为 12-03 月度回顾与假日购物趋势文（均已判不收）；总发布说明最新 Task 条目仍为 11-17/11-19；产品页 FAQ 14 题题目与答案与 12-02 存档一致（仍含 190 国口径） |
| 帮助页 15 篇 | 本轮未能复核：浏览器标识逐页下载（8 秒间隔）15 篇全部返回 reCAPTCHA 验证页（约 3.3 KB），默认标识重试一页同样被拦截；不得绕过，留待下轮；10:16 轮次当日已全量比对无变化 |
| 12-02 扩围转述新增：Perplexity 汇总页、iThome（12-03）、aihot.news | 不收：均为 12-02 @GeminiApp 官宣与帮助页的复述/整理，无一手实测、无新事实；Perplexity 页为 AI 生成汇总，aihot.news 为 AI 聚合简报 |
| academy.raphitherabbit.com「Gemini『任務』免費開放，媒體報導台灣也能用」（12-04） | 不收：自述未实测（"本文尚未親自實測"），按帮助页与媒体报道整理的繁中指南 |
| dailyjade.com「Gemini Tasks for Small Business: What the Free Agent Can Do」 | 不收：看视频写成的二手整理（据 The Tech Girl 11-25 视频核对帮助页），无作者一手实测 |
| Medium「4 Always-On AI Agents Compared: One Free, and a $25 Way Into Dots」（Abdul Hadi，Field Tested，12 月） | 属 industry（四产品对照：Tasks、Duet、Grok Bot、Dots，称 11-26 核对、12-02 复核），不属本产品目录，留待 industry 轮次判断 |
| freshsynapse.com「ChatGPT Dots vs Gemini Tasks」（12-03） | 属 industry，留待 industry 轮次判断（12-05 轮次已记） |
| YouTube Dazzlecast「Free Gemini Tasks: I Tested 3 Marketing Jobs」、Upaya Academy「Gemini Tasks Tested: Only 3 of 5 Jobs Got Done」 | 仍不收：无官方文字稿 |
| The Verge 12 月 sitemap（237 篇） | 无 Gemini Tasks 新文；仅 Gemini 4 发布直播（模型通稿、按模型收录原则不收）与 NVIDIA RTX Spark 笔记本（同名无关产品） |
| 官方 12 月 Android Drop 的 Tasks 一节（support.google.com/android/thread/479830019，12-01） | 仍待 Sky 决定是否收录（唯一新信息 Android 9+ 要求） |
| winzheng.com 转载的 TechCrunch 2026-05-30 实测文 | TechCrunch 原文是否补收仍待 Sky 决定，本轮不收 |

## 2026-12-08 增量收集（22:16 轮次）

| 资料 | 判断 |
| --- | --- |
| Keyword RSS 新增 12-08「Introducing Nano Banana 3 and a fresh new image experience in Gemini」 | 不收：图像模型发布文，正文无 Task 提及（grep "task" 为 0）；其余最新仍为已判不收的 12-03 月度回顾与假日购物趋势文 |
| 总发布说明 | 最新 Task 条目仍为 11-17/11-19；页面内日期最大为 2026.11.19，无 12 月条目，12-02 扩围尚无发布说明条目 |
| 产品页 `gemini.google/overview/productivity/` | FAQ 14 题题目与 12-02 存档一致；答案逐条比对一致（仍含 190 国口径），5 处差异均为抽取 artifact（JSON-LD 答案末尾链接前多一空格；存档版末题多一段页脚免责声明，非答案正文） |
| 帮助页 15 篇 | 本轮未能复核：浏览器标识逐页下载（8 秒间隔）15 篇全部返回 reCAPTCHA 验证页（约 3.3 KB），与 12-06 22:16 轮次相同，不得绕过，留待下轮；上次全量比对为 12-06 10:16 轮次，无实质变化 |
| 12-02 扩围转述新增：8digits.net「Gemini Tasks expands free access globally」（12-05 简报）、techorcoffee.com「Gemini Tasks Free in 190 Countries, But Not in Europe」（12-06）、openmead.com 繁中指南（约 12-05）、allangles.news「expands to 184 more markets」（12-03，AI 自动生成、引 Android Authority）、reelaitools.blogspot.com 创作者周报（12-07）、aimagnetworld.com 每日简报（12-07） | 不收：均为 12-02 @GeminiApp 官宣与帮助页的复述/整理，无一手实测、无新事实；openmead 的大陆/香港可用性分析为作者自行推断 |
| Skills 聊天内全球上线系列：archynetys.com 趋势页（12-05）、finance.biggo.com、siagentnews.com、digitaltrends.com 报道 | 不收：讲 Skills 进入 Gemini 聊天与 Workspace（取代 Gems），不讲 Task；所引官方博客「Automate repetitive tasks with Skills」原文发表于 2026-09-30（窗口外），其中只一句提及 Skills 已在 Gemini Spark 中可用 |
| thenextgentechinsider.com「Google Gemini AI Auto-Generates Skills From Chat History」 | 不收：Google 应用 17.80.13 拆包爆料，聊天记录自动生成技能的功能未发布，且不讲 Task |
| datastudios.org「Gemini Tasks free in 190 countries」（12-03） | 不收：已判过（12-07 22:16 轮次），案头整理 |
| top5apps.ai Gemini Spark 单品页（12-04 更新） | 不收：已判过（12-03 22:16 轮次），目录式横评 12 月更新，无新增一手内容；本次更新仅把 190 国免费事实写入评述 |
| Perplexity 汇总页、chromegeek、itechify、news.aibase | 不收：12-02 扩围复述/整理，已判过，本轮内容无变化 |
| YouTube Upaya Academy、Dazzlecast 实测视频 | 仍不收：无官方文字稿 |
| neoteo.com「Gemini Tasks review」（11-27）、zeblio.com Day 33、digestai.news 11-29 摘要 | 不收：已判过（二手转述/测试方案/ AI 摘要），本轮内容无变化 |
| tldr.tech「Gemini task automation lands on Pixel 10」（11-27） | 不收：讲 Pixel 10 上的 Android 应用内任务自动化，不是 Task 模式 |
| The Verge 12 月 sitemap（320 篇） | 无 Gemini Tasks 新文；仅 Nano Banana 3 与 Gemini 4 Live 两篇模型文（按模型收录原则不收）与 NVIDIA RTX Spark 笔记本（同名无关产品） |
| 官方 12 月 Android Drop 的 Tasks 一节（support.google.com/android/thread/479830019，12-01） | 仍待 Sky 决定是否收录（唯一新信息 Android 9+ 要求） |
| winzheng.com 转载的 TechCrunch 2026-05-30 实测文 | TechCrunch 原文是否补收仍待 Sky 决定，本轮不收 |

## 2026-12-09 增量收集

| 资料 | 判断 |
| --- | --- |
| Keyword RSS、总发布说明、产品页 | RSS 最新仍为 12-08 Nano Banana 3 文（图像模型，正文无 Task 提及）；总发布说明最新 Task 条目仍为 11-17/11-19，无 12 月条目；产品页 FAQ 14 题题目与答案与 12-02 存档一致（仍含 190 国口径；本轮静态抽取未取到折叠按钮内的题目标题与 JSON-LD，答案逐条比对一致，差异仅为链接形式、utm 参数与示例提示词重复） |
| 帮助页 15 篇 | 本轮全部复核，无实质变化：reCAPTCHA 拦截已解除，浏览器标识逐页下载（8 秒间隔）均获真实页面（约 1.6 MB）；13 篇与存档逐字一致（去链接形式差异后）；相册页（18116629）与模型页（18648722）的差异为客户端标识造成的 Android/Computer 平台措辞，属已知 artifact；任务总览页（17094507）一处双空格差异为抽取 artifact |
| juejin.cn「绝了，Gemini 可以免费白嫖了」（cxuanAI，12-07） | 不收：12-02 扩围的整理与用法指南；作者自述未实际体验（「至于实际体验到底如何，大家可以尝试下」），无 Task 交办与执行结果的一手实测；云端主机配置、ACE 微虚拟机架构等说法引自未具名 Reddit 帖，无一手证据与可核对来源，按 tracking.md「没有实证的说法」不收；模型档位对照与已收帮助页内容重复 |
| 12-02 扩围转述新增：theagentlog.com（12-04）、digialps.com（12-05）、lazygadget.com、allangles.news（12-03，AI 自动生成）、acp.dpdns.org 工具评分页 | 不收：均为 12-02 @GeminiApp 官宣与帮助页的复述/整理，无一手实测、无新事实；acp.dpdns.org 自述引自第三方报道 |
| top5apps.ai Gemini Spark 单品页（12-04 更新） | 不收：已判过（12-03/12-08 轮次），目录式横评 12 月更新，无新增一手内容；本次更新仅把 190 国免费事实写入评述 |
| freshsynapse.com「ChatGPT Dots vs Gemini Tasks」（12-03） | 属 industry（两产品对照），留待 industry 轮次判断（12-05 轮次已记） |
| Medium「You Ask AI a Question.」（Tech Byte，11-28 更新） | 不收：窗口外（11-28）；Tasks 可用地区缺口的评论解说，无作者一手实测 |
| Google 企业版 Gemini agent 全球上线与 minis（12-09，Android Authority、Thurrott、The Verge） | 不收本产品口径：Workspace 企业智能体（10 月已发布，12-09 全球上线并新增 minis），与消费级 Tasks in Gemini 为不同产品；10-08 企业智能体文已有不收先例。是否作为新产品/industry 另行跟踪，列入报告请 Sky 决定 |
| The Verge 12 月 sitemap（329 篇） | 无 Gemini Tasks 新文；仅 Nano Banana 3 与 Gemini 4 Live 两篇模型文（按模型收录原则不收）、NVIDIA RTX Spark 笔记本（同名无关产品）、Canva Cora 等其他厂商智能体文 |
| YouTube Upaya Academy、Dazzlecast 实测视频 | 仍不收：无官方文字稿 |
| 官方 12 月 Android Drop 的 Tasks 一节（support.google.com/android/thread/479830019，12-01） | 仍待 Sky 决定是否收录（唯一新信息 Android 9+ 要求） |
| winzheng.com 转载的 TechCrunch 2026-05-30 实测文 | TechCrunch 原文是否补收仍待 Sky 决定，本轮不收 |

## 2026-12-10 增量收集

| 资料 | 判断 |
| --- | --- |
| 帮助页 17094196「Find & manage your tasks in Gemini Apps」 | 原文更新：侧栏列出任务的条件中「Keep Activity」改称「History」（与 11-28 其他帮助页的改名一致，本页此前未改）；其余与存档比对无变化。原文存档与译文同步改此一词，translation 保持「已翻译」，collectedAt/updatedAt 更新为 2026-12-10 |
| 帮助页其余 14 篇 | 本轮全部复核，无实质变化：浏览器标识逐页下载（8 秒间隔）均获真实页面（约 1.6 MB）；12 篇词集与存档完全一致；相册页（18116629）与模型页（18648722）的差异为客户端标识造成的 Android/Computer 平台措辞，属已知 artifact |
| Keyword RSS、总发布说明、产品页 | RSS 最新仍为 12-08 Nano Banana 3 文（图像模型，正文无 Task 提及）；总发布说明最新 Task 条目仍为 11-17/11-19，无 12 月条目；产品页 FAQ 14 题题目不变，190 国口径答案不变 |
| payforgpt.com「Gemini Tasks 云端电脑与远程浏览器怎么开启？」（PayForGPT 主编团队，12-09） | 不收：订阅代充站的案头指南；自述结合「界面机制与社区实测观察」，云端电脑规格（2 vCPU、5–8 GiB、Debian 预装工具）引自未具名社区观测，无作者交办任务与执行结果的一手证据，按 tracking.md「没有实证的说法」不收 |
| gemini-ai-agent.com「Gemini Tasks, what the agent does and where it works」（12-09） | 不收：无署名案头整理，逐条引官方帮助页、产品页与媒体报道，无一手实测、无新事实；法国订阅价格表与欧洲未开放的核对为二手整理 |
| aitopmix.com「December 2026 in AI so far」（12-09） | 不收：月度 AI 新闻汇总，Tasks 一节复述 12-02 扩围与帮助页，无新信息 |
| YouTube AI Trial「Gemini Tasks Is Free Now. I Gave It 5 Real Chores.」（12-08） | 不收：五项家务一手实测视频（收件箱清理、机票追踪、研究成 PDF 等，描述页有结果摘要），但只有 YouTube 自动生成字幕（kind=asr）、无官方文字稿，按 tracking.md 音视频规则不收，不自行转写 |
| Google 企业版 Gemini agent 全球上线与 minis（12-09 官方 CEO 博客及 TechCrunch、9to5Google 等报道） | 不收本产品口径：Workspace 企业产品，与消费级 Tasks 为不同产品（10-08 先例）；TechCrunch 文以 Dots、Muse 作对照，是否作候选产品/industry 另行跟踪，仍待 Sky 决定 |
| The Verge 12 月 sitemap（285 篇） | 无 Gemini Tasks 新文；仅 Gemini 4 Live 模型文与 NVIDIA RTX Spark 笔记本（同名无关产品） |
| botgrades、acp.dpdns.org、news.aibase、goremy.ai、riglabs.ai、openmead、techorcoffee 等 12-02 扩围整理 | 不收：已判过或同类案头整理，本轮内容无新事实 |
| 官方 12 月 Android Drop 的 Tasks 一节、winzheng.com 转载 TechCrunch 2026-05-30 实测文、cg-method Windows 版 Task 开关观察 | 仍待 Sky 决定，本轮不收 |
