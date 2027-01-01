---
name: collect-muse
description: 收集 Meta Muse（Meta 的个人 AI 智能体）的资料时使用：Muse 的官方渠道、帮助中心的抓取方法、收录范围（与 Muse 模型家族的边界）与已知问题。与 collect-sources 配合使用，通用流程与页面规则见 collect-sources。
---

# 收集 Muse 资料

通用流程、页面模板与翻译规则见 `skills/collect-sources/SKILL.md`。本文件只记录 Muse 特有的内容；与通用规则冲突时，以本文件为准。

## 状态

| 项目 | 值 |
| --- | --- |
| 产品目录 | `content/zh-cn/docs/muse/` |
| 发布日期 | 2026-09-08（美国） |
| 最后收集日期 | 2027-01-01（11:16轮：新收4篇社区——Aiprotivity 12-30葡萄牙一周实测、Ai Klaar 12-31欧洲隐私文档核查★、note Kit & Company 12-31免费档限额实测★、Trusty Crouton 12-21 Ramirez诉讼梳理★（12-30更新，窗口外补收）；官方无新文；Bloomberg Law诉讼首发原文未直接读取；模型类与复述一批不收）；2026-12-31（美东22:25轮，即UTC 01-01 03:25，晚于23:16轮：窗口外补收2篇媒体——Ynet/Calcalist 12-24 两名以色列用户的Muse被合并为一人★、Reclaim The Net 12-22 Signal消息集体诉讼（12-18起诉；发布方为倡导类媒体）；另有3篇横评收在industry；Israel Hayom 12-31 婴儿脑膜炎球菌报道403、无快照，未收；官方博客仍至12-21）；2026-12-31（23:16轮：新收2篇——All Things Muse 12-30 Chrome扩展商店计数达200万（媒体）、CyberInsider 12-23转述荷兰Consumentenbond 12-22劝阻实测★（媒体二手，窗口外补收，原文链接已填basedOnUrl）；官方无新文；模型类与复述一批不收）；2026-12-31（11:16轮：新收3篇（德国消费者中心警告dpa通稿★、Fast Frigate近三月日用更新版★、Airship Instagram私信实测含韩国周活估算）；官方无新文）；2026-12-31（补齐 12-13 以来：新收 9 篇（Network 官方 2、Interests、印度上线、以色列上线媒体、Windows、印度实测、CCI 投诉、中文实测；以色列上线仅链接占位））；2026-12-13（22:16 轮次：新收 5 篇——社区 4 篇（note √ハチ Muse Voice 日语语音无公告放量实测 12-13 ★，声线目录 1,098 种、日语专用仅 4 种、后台通话不断，官方未确认；The Tech Audit 比利时 burner 账号四日测 12-12 ★，48 小时内推荐真实账号、主动加购 22 块手表、Mac 端地区锁定；Coding.Catz 台湾八项实测 12-12，46 项权限全拒验证；note AI副業実験室运营日志 12-13，14 本/表示 20,892/売上 0 円与 429 失败记录）、媒体 1 篇（IAB NZ 12-14 新西兰 App Store 登顶与本地连接器名单）；官方无新文，Newsroom 最新 Muse 稿仍 12-10；Martech Beacon/KEN TECH TIMES/Techno Time/Biztek/Upkeep/Valton/Times of Innovation/SasaDaily 等复述与案头稿不收，就享知视频无文字稿不收）；2026-12-13（10:16 轮次：新收 6 篇——媒体 1 篇（Canaltech Instagram 年度回顾实测 12-12，葡语）、社区 5 篇（allenusesai 台湾完整实测 12-12 中文、ihchk 香港十个设定手册 12-12 粤语、えま副业全交 24 小时实验 12-12 JST、museexplained WhatsApp 12-14 封堵说法冲突核查 12-13 ★、aihomebuilding 付费下载补贴分析 12-13）；官方无新文（Newsroom AI 标签 feed 最新仍 12-03 Charm 稿，research 与 muse.ai/blog 直接下载失败、检索无 12 月新帖）；Forter 活页 12-12 版近 7 天 49%／90 天订单 49%／支出 47%／均单 225 美元，库中快照不更新；digi.no 同题付费墙仍取不到全文、Wayback 快照亦无正文，不收；CNET 12-11 WhatsApp 封堵原文地址未定位，关键句已由 museexplained 核查篇引述；gyomusystem 日本九项任务实测与えま dots/Duet 普及分析属跨产品、交 industry；订阅页电话额度重做仍待 Sky 决定）；2026-12-12（22:16 轮次：新收 4 篇——媒体 2 篇（Tek.no 挪威 Datatilsynet 隐私警告原文 12-10 ★，上轮待复查线索已定位；All Things Muse Eight Sleep 连接器 12-11）、社区 2 篇（AI Home Building 批准疲劳分析 12-11、Muse Explained 七连接器 live/soon 核查 12-12）；官方无新文（Newsroom 12 月最新仍 Charm 稿，research 最新仍 12-11 PSIVal）；digi.no 同题付费墙取不到全文不收；CAPIT 40 题模型 API 测试按模型原则不收；订阅页电话额度重做仍待 Sky 决定）；2026-12-12（10:16 轮次：新收 2 篇——官方 1 篇（Polestar 首个汽车连接器伙伴、四国试驾预约，原站 JS 外壳依据 autopresshub 完整转载）、社区 1 篇（AI Home Building 七企业连接器与 Meta One 20 人工作区分析，未实测）；Tek.no/digi.no 挪威监管原文仍未定位，订阅页电话额度仍待 Sky 决定）；2026-12-11（22:16 轮次：新收 3 篇——官方 1 篇（PSIVal 长周期评测 ★，原站 403 用 Wayback 快照，Wonder Full 27.6%）、媒体 2 篇（Adweek 增长停滞 ★ Sensor Tower 数据，付费墙全文经页面文本抓取；Adweek Mendelsohn 专访 12-10 补收）；Newsroom 无新稿；案头汇总/复述一批不收；挪威 Datatilsynet 表态未取 Tek.no 原文、暂不收）；2026-12-11（10:16 轮次：新收 8 篇——官方 1 篇（Accor ALL Accor 接入 12-07，漏网补收；Skift 直订分析付费墙未取、只在收录说明注明）、媒体 5 篇（Yonhap 韩国首日日活 27 万 ★、9to5Mac 欧盟 27 国免费榜登顶 ★、The Verge Charm 一周实测 5 分 ★、GSMArena WhatsApp 六工具代码曝光未证实、Korea Times 韩国韩元定价与订票实测）、社区 2 篇（allenusesai 台湾网页版实测、yexu 台湾八种用法计时实测）；TechCrunch 12-11 Instinct 文引 Sensor Tower 称 Muse 下载超 3500 万、日活 690 万，该文主体为 Instinct、已补入 instinct Engadget 页 altUrls，不在 muse 重复建页；allthingsmuse 同题转述、builtwithmuse 案头文、绕区注册教程均不收；帮助中心订阅页电话日额度重做仍待 Sky 决定）；2026-12-10（22:16 轮次：新收 11 篇——官方 1 篇（Muse for Small Business 澳大利亚上线 12-10 ★，新增 Xero/Hootsuite/HubSpot/Adobe/Gusto/Zendesk 六个企业连接器）、媒体 8 篇（TechCrunch 12-10 七个企业集成含官方稿未载的 Airtable 与 Meta One 专业订阅打包测试 ★；allthingsmuse 海湾六国与挪威上线及挪威伙伴名单；Korea Herald 韩国首日实测 Korail 登录须用户输密码、电话不支持韩号；MK 英文版两天实测 Spaces 工作仪表盘与 6,791 封删信；SCMP 香港首日实测自动关联 Instagram 报用户名与帖子数，原站 403/Wayback 无快照、经网页文本抓取全文；am730 粤语实测与香港定价；電獺少女台湾一周实测；MacRumors HomeView 27.3 AI 应用节选，Muse 经 CarPlay 通道进入家居中枢）、社区 2 篇（Sulat 新西兰注册全程与定价屏、klab.tw 台湾整理含 Secure VM 规格实测 4 vCPU/7.8 GiB/150 GiB ★，两篇均带作者邀请码已注明）；原文更新 1 处——Charm 页补 meta.com/blog 版 altUrls，12-07 更新称 Charm 已可在 meta.com 购买；放弃——allthingsmuse 连接器/冰岛/巴西同事件复述、海湾三家媒体复述、Tatler/OMP 二手综合、鏈新聞指南（电话额度写错）、SmartCompany 澳大利亚稿原文未定位待定位再判、Messenger/Facebook 上线复述稿；候选新名字 Careem AskCareem（12-09 beta）待 Sky 决定；新判断：地区上线日固定扫当地媒体一手实测，小企业连接器名单官方稿与媒体稿可能不一致须注明出处）；2026-12-10（10:16 轮次：新收 14 篇——官方 2 篇（韩国上线韩文 Newsroom 12-10 ★、新西兰上线新闻稿经 Scoop 12-10 ★）、媒体 6 篇（allthingsmuse 韩国/台湾/香港/新西兰四地同日上线 12-10 ★、Arab News 海湾六国上线独家采访 12-10 ★、CyberQ 台湾上线实测含提示注入五轮 12-10 ★、WIRED Charm 评测 3/10 12-10 ★、亚洲经济韩国两日实测 12-10、NOWnews 台湾宣传贴文误植香港图 12-10）、社区 6 篇（museexplained Messenger 上线与 1000 万说法核查 12-10、aihomebuilding 假期退货台账 12-10、えま韩国/新西兰/香港/湾岸 6 国/欧洲 3 国汇总 12-10 JST、えま学设计 86 万字实测 12-10 JST、えま大学生活机制 12-10 JST、えま外部服务安全规则 12-10 JST）；官方全球 Newsroom AI 标签页 12 月最新仍为 12-03 Charm 稿，韩国稿只在韩文版 Newsroom；挪威/冰岛/列支敦士登与瑞士（12-07）仅见 Muse 官方 Instagram 告知、经えま汇总收录，无官方新闻稿；台湾官方新闻稿原文未定位，中央社稿为新闻稿复述不另收；えま台湾上线、Messenger 两篇与已收四地汇总/TechCrunch 重复不另收；朝鲜 Biz 三款 AI 秘书对比与えま Google minis 对比转 industry 候选；Gurman 评测全文、chanelleh Medium、Qiita 一个月实测、hiro03 30 天实验本轮未再重试；Meta 帮助中心订阅页电话日额度重做仍待 Sky 决定，本轮未动）；2026-12-09（22:16 轮次：新收 5 篇——媒体 2 篇（TechCrunch 12-09 Muse 进 Messenger 与 Facebook 对话 ★，Meta 称超 1000 万用户、最常见用途购物，扎克伯格称规模化后盈利、明年成本效率提高十倍以上；allthingsmuse 12-09 英国 CMA 就 WhatsApp 竞争智能体对 Meta 立案 ★，拟采取临时措施，CMA 官方通稿已核实；英国上线 11 月 23 日与库中 11 月 24 日口径不一致，照录）、社区 3 篇（MBI Deep Dives 12-07 Charm 模型差距 ★，付费买家 48 小时实测，Charm 语音模型弱于 Wonder、Muse Wonder 编造妻子名并发邮件要求更正；Medium Changyu 12-02 一个月工作日实测，私立医院约 20 人团队；note.com wavehide 11-30 两周同住记录，回填，批准卡约 30 分钟过期、15 条投稿作废）；Fast Company 12-03 Charm 设计专访补全文（fidelity 仅链接→全文，原文与 5 张配图已存档，两处视频记占位行）；取文方法：Medium 与 Fast Company 原站直接下载返回验证页、Wayback 无快照，经页面文本抓取存档（浏览器取文路径）；官方 Newsroom AI 标签页 12 月最新仍为 12-03 Charm 稿；Gurman 评测全文仍取不到（browser.open 被工具策略拦截、Wayback 仅有 403 快照）；Medium chanelleh 两个月 Beta 实测原站 403、Wayback 无快照；Qiita《I Tried Meta Muse for a Month》多轮检索仍未找到；museexplained 除 Charm 五项复查外其余承诺的 12-09 复查均未出现；hiro03「一日 500 円」30 天实验仍只有 Day 0）；2026-12-09（10:16 轮次：新收 9 篇——社区 7 篇（museexplained 12-09 承诺台账五项 Charm 复查、aihomebuilding Charm 三年账 12-09、aihomebuilding OpenTable 订位两路 12-07、えま CarPlay 12-08、えま「完成了」谎报核查 12-08、えま PC 操作安全构成 12-08、えま欧盟上线 12-07）、媒体 2 篇（Impress Watch Charm 首篇买家实测 12-08、allthingsmuse DoorDash 接入 12-08）；官方无新文（Newsroom AI 标签页 12 月最新仍为 12-03 Charm 稿与 Facebook Dating；gradually.ai 变更日志最新仍为 12-07 欧盟上线稿；研究博客 12-08 Muse Ember 1.1 为模型发布，按模型原则不收，相关媒体复述亦不收；muse.ai/blog 检索未见 12 月新帖）；museexplained 四页承诺复查：Charm 五项复查已出（本轮已收新页），手表页（11-12）、Expedia 页（11-10）、电话台账页（11-14）、黑五页（11-27）四页本身仍未更新，亚马逊谈判页、英国定价页、Charm 后续机型页承诺的 12-09 复查亦未出现；Forter 活页更新至 12-08（近 7 天 51%／90 天订单 48%／支出 47%／均单 229 美元），库中快照不更新；Meta 帮助中心订阅页电话日额度重做仍待 Sky 决定，本轮未动；allthingsmuse CarPlay 篇（12-08）与已收 MacRumors 同事件不另收、其 HomeView 一点未证实；The Verge 12-07 网店上架短讯事实已由 museexplained 核查篇收录，不另建页；9to5Google 12-08 Charm 观点文为通讯稿件、正文在订阅墙后，不收；PYMNTS、Mobile World Live 欧盟上线稿为官方公告复述，不收；note Muse Note 12-09 四用法合辑为 Muse 生成的二手汇总，不收；hiro03「一日 500 円」30 天实验 Day 0 尚无结果，留待后续轮次；えま X 连接、Muse Mail、Google Slides、Instagram DM、MoneyForward ME 五篇指南均无作者实测，不收；Gurman 评测全文、Fast Company Charm 设计专访本轮未再重试；museexplained 核查页把 Impress Watch 评测作者误写为 Koji Sugimoto，核对原站后实际署名为西田宗千佳，已在两页收录说明中注明；えま域名已迁至 emma-muse.com，旧子域名 301，旧地址记入 altUrls）；2026-12-08（22:16 轮次：新收 5 篇——社区 5 篇（museexplained 新加坡银行封堵 12-07、museexplained 欧盟上线无国家名单与欧元价格 12-08、aihomebuilding 两人指令冲突 12-08、note ごま半导体新闻 5 条 12-08、note まゆりん Threads 调研实测 12-08）；官方无新文（Newsroom AI 标签页 12 月最新仍为 12-03 Charm 稿与 Facebook Dating；gradually.ai 变更日志最新仍为 12-07 欧盟上线稿，已收；muse.ai/blog 直接下载失败，检索未见 12 月新帖）；研究博客 12-08 Muse Ember 1.1 为模型发布，按模型原则不收，相关媒体复述亦不收；allthingsmuse 最新为 Ember 1.1（模型，不收）、抵押贷款经纪人 Academy 课（不收）、12-04 周记 Issue #10（不收）；欧盟上线复述稿（PYMNTS、CNA、9to5Mac、Gizmodo 等）不收；weirapp.io 连接器厂商自荐不收；museexplained 四页承诺复查 12-09 未到日期；Meta 帮助中心订阅页电话日额度重做仍待 Sky 决定，本轮未动）；2026-12-08（10:16 轮次：本轮无新资料（欧盟上线稿已于 12-07 10:16 轮次收过，MacRumors CarPlay、摩根士丹利 51 万日下载、Muse Charm 均已收）；Meta Newsroom EMEA feed 最新仍为 12-07 欧盟稿，其后为 WhatsApp 互操作稿（非 Muse）与 11-24 英国稿（已收）；MacRumors 欧盟 App 上架稿与官方稿同一事件，不收；Toolcolumn 核查戳刷新至 12-07，价格未变，不更新存档；Meta 帮助中心订阅页电话日额度重做仍待 Sky 决定）；2026-12-07（22:16 轮次：新收 8 篇——媒体 3 篇（MacRumors CarPlay 12-07、allthingsmuse 摩根士丹利 51 万日下载 12-07、allthingsmuse Instagram 广告测试 12-01 回填）、官方 1 篇（trivago 酒店比价通稿 12-07，GlobeNewswire 403、依据 Manila Times 完整转载）、社区 4 篇（note 星あかり一个月指南 12-05、aihomebuilding 假日购物分析 11-26 回填、Qiita kazutoyamaura 11 天长测 11-20 回填 ★、Qiita noguchi 初试 11-16 回填）；官方无新文（Newsroom AI 标签页 12 月最新仍为 12-03 Charm 稿；muse.ai/blog 与研究博客检索未见 12 月新帖；gradually.ai 变更日志最新仍为 11-24 英国上线稿）；DataDome 黑五完整报告、Gurman 评测全文、Fast Company Charm 设计专访本轮未再重试；museexplained 四页承诺复查 12-09 未到日期；Meta 帮助中心订阅页电话日额度重做仍待 Sky 决定；Qiita 12-06《I Tried Meta Muse for a Month》仍未找到；路透社欧盟通稿等多篇复述稿不收）；2026-12-07（10:16 轮次：新收 4 篇——官方 1 篇（欧盟上线 12-07 ★）、媒体 2 篇（MacRumors、allthingsmuse 欧盟上线）、社区 1 篇（日本购物代行实测 12-05）；Newsroom AI 标签页 12 月最新仍为 12-03 Charm 稿；gradually.ai 变更日志最新仍为 11-24 英国上线稿；allthingsmuse「Muse for Insurance Agents」为 Academy 式提示词模板课，已判不收；Bloomberg Power On 12-05 播客无文字稿，allthingsmuse 与 ainotis 均无可收全文，不收；Qiita《I Tried Meta Muse for a Month》仍未找到；Meta 帮助中心订阅页电话日额度重做仍待 Sky 决定，本轮未动）；2026-12-06（22:16 轮次：新收 3 篇——媒体 1 篇（WSJ Nicole Nguyen 一周实测 09-29 ★ 回填，经 TradingView 道琼斯通讯社转载全文）、社区 2 篇（MBI Deep Dives 一个月实测 10-12 ★ 回填、note 夢創人 Muse 一个月实测 11-23 ★ 回填）；官方无新文（Newsroom AI 标签页 12 月最新仍为 12-03 Charm 稿；gradually.ai 变更日志最新仍为 11-24 英国上线稿；muse.ai/blog 检索未见 12 月新帖；研究博客无 12 月 Muse 产品新帖）；xix.ai 快讯 Muse Charm 299 美元已核实属实，但事件本身已收（12-01 三篇媒体 + 12-03 官方稿），快讯聚合站本身不收；Qiita《I Tried Meta Muse for a Month》多轮检索未找到；えま 11-15 记忆整理实测原文已删除（原站 404、Wayback 无快照），取不到全文，不收；chanelleh Medium 两个月 Beta 实测（10-01）原站 403、Wayback 无快照，取不到全文，不收；TechRadar Ulanoff 另两篇回填原文地址仍未定位；Gurman 评测全文、Fast Company Charm 设计专访本轮未再重试；museexplained 四页承诺复查 12-09 才到日期，本轮未复查；allthingsmuse 最新为 12-06 摄影师 Academy 课（不收）、12-05 圣诞清单（已收）、12-04 周记 Issue #10（不收）；aihomebuilding sitemap 12-06 唯一新地址即已收买菜文，无新文；Gadgets 360 12-04 Mac 文为 09-17 上线旧闻复述，不收；Muse Glimmer 12-01 模型发布（本地编码模型）按模型原则不收；Meta 帮助中心订阅页电话日额度重做仍待 Sky 决定，本轮未动）；2026-12-06（10:16 轮次：新收 7 篇——社区 5 篇（aihomebuilding 买菜四路径分析 12-06、museexplained 购物激增转化核查 12-06、allthingsmuse 圣诞清单变网站实测 12-05、Rich Rose 一周实测 09-29 回填、ringring 初试 11-01 回填）、媒体 2 篇（TechCrunch 员工称 Muse 混淆对话 11-19 ★ 回填、CNN 一周亲测 09-23 回填）；官方无新文（Newsroom AI 标签页 12 月最新仍为 12-03 Charm 稿；gradually.ai 变更日志最新仍为 11-24 英国上线稿；研究博客无 12 月 Muse 产品新帖，检索到的“Observational research with Muse models”为模型研究、不收；muse.ai/blog 检索未见 12 月新帖）；CMA 英国声明 11-24 本轮误建重复页后删除——库中 11-24 已收且已翻译（media/2026-11-24-cma-statement-uk-launch-muse），去重核查今后须按 sourceUrl 全库 grep；DataDome 黑五完整报告已解决——industry 12-05 轮次确认库中 12-01 版 original.md 已含完整报告（含网一数据），不再重试；Gurman 评测全文仍取不到（Wayback 仅 403 快照）；Fast Company Charm 设计专访仍仅链接（直接下载仍 403、Wayback 无快照）；museexplained 四页承诺复查仍未出现（watch 页 lastmod 11-12、Expedia 页 11-10、电话页 11-14、黑五页 11-27），12-09 复查未到日期；Forter 活页 12-05 更新版数字微变（近 7 天 52%→53%、90 天订单仍 48%、支出 46%→47%、Muse 均单 232 美元→231 美元、90 天倍数 17.5 倍→16.5 倍），库中快照不更新；allthingsmuse 12-01 Graviton、Evercore DAU、Nick Grous 三篇核查已在库中；新增 12-05 圣诞清单实测（已收）、12-06 摄影师 Academy 课与 12-04 周记 Issue #10 不收、12-05 健身教练 Academy 课不收；えま 12-06 两篇指南（无法访问确认点、记忆不保存）无一手实测不收，其文内链接的旧篇记忆整理实测（../articles/muse-memory）为下轮线索；TechRadar Ulanoff 另两篇回填（09-14 数字生活不适、省 1000 美元实测）原文地址仍未定位；Ars Technica 11-18 隐私文仅 winzheng.com 局部转载（384 词），不收，核心事件已由 TechCrunch 11-19 覆盖；Guardian Emily Bell 专栏（11-29）原文地址未定位，镜像站均为 AI 聚合，不收；CNBC 12-03 黑五文与 The Verge 黑五实测为多智能体综述，交 industry 判断；Meta 帮助中心订阅页电话日额度重做仍待 Sky 决定，本轮未动；Qiita 12-06《I Tried Meta Muse for a Month》一个月实测为下轮线索，本轮未取）；2026-12-05（22:16 轮次：新收 2 篇——社区 1 篇（VTEX 商店目录接入 Muse 12-03）、媒体 1 篇（TechRadar Lance Ulanoff 个人数据实测 09-28 回填；TechRadar 另两篇回填原文地址仍未定位，待下轮）；官方无新文（Newsroom 12 月最新仍为 12-03 Charm 稿；muse.ai/blog 与研究博客直接下载 403，检索核对无 12 月新帖；gradually.ai 变更日志最新仍为 11-24 英国上线稿）；DataDome 黑五完整报告第八次重试仍失败（原站 403、Wayback 无快照、CDX 返回空）；Gurman 评测全文仍取不到；Fast Company Charm 设计专访仍仅链接（直接下载仍 403）；museexplained 四页承诺复查仍未出现，黑五页 12-04 复查仍未出现（sitemap lastmod 仍为 11-27），12-09 复查未到日期；allthingsmuse 首页无新 Muse News（最新仍为 12-03 Bosworth 硬件篇）；aihomebuilding sitemap 最新 lastmod 仍为 12-05（已收退出可携带性分析）；えま最新仍为 12-05 镰仓旅行实测（已收）；muse 帮助中心订阅页电话日额度重做仍待 Sky 决定，本轮未动）；2026-12-05（10:16 轮次：新收 4 篇——媒体 1 篇（NPR Bob Lindsey 省钱实测 12-04 ★）、社区 3 篇（museexplained Charm 后续机型核查 12-05、aihomebuilding 退出可携带性分析 12-05、えま镰仓旅行计划实测 12-05 JST）；官方无新文（Newsroom AI 标签页 12 月最新仍为 12-03 Charm 稿、研究博客无 12 月新帖、muse.ai/blog 检索未见 12 月新帖、gradually.ai 变更日志最新仍为 11-24 英国上线稿）；DataDome 黑五完整报告第七次重试仍失败（原站 403、Wayback available 无快照、CDX 返回空）；Gurman 评测全文仍取不到（Bloomberg 付费墙、Wayback 无快照，本轮未复核）；Fast Company Charm 设计专访仍仅链接（本轮未复核）；museexplained 四页承诺复查仍未出现，黑五页承诺的 12-04 复查仍未出现（sitemap lastmod 仍为 11-27）；Forter 活页数字微变（近 7 天仍 52%、90 天订单占比 47%→48%、支出仍 46%、全智能体均单 239 美元→238 美元、90 天倍数 19.3 倍→17.5 倍为窗口滚动所致），库中快照不更新；allthingsmuse 首页无新 Muse News（最新仍为 12-03 Bosworth 硬件篇，新增 12-05 Academy 健身教练课不收、12-04 周记 Issue #10 不收）；TechRadar 三篇早期一手实测（Ulanoff）决定回填，见判断记录；Meta 帮助中心订阅页电话日额度重做仍待 Sky 决定，本轮未动）；2026-12-04（22:16 轮次：新收 2 篇——媒体 2 篇（Marketing Brew Merkle 信用卡购物对照 12-03 ★、Retail Dive DXL 目录接入 12-03）；官方无新文（Newsroom AI 标签页 12 月最新仍为 12-03 Charm 稿、muse.ai/blog 与研究博客直接下载失败改用检索核对、gradually.ai 变更日志最新仍为 11-24 英国上线稿）；DataDome 黑五完整报告第六次重试仍失败（原站 403、Wayback available 无快照、CDX 返回空）；museexplained 黑五页承诺的 12-04 复查仍未出现；Gurman 评测全文仍取不到（Bloomberg 付费墙、Wayback 无快照，本轮未复核）；Fast Company Charm 设计专访仅链接占位已存在，不重复；Glimmer 12-01 发布为开放模型，不收；Forter 活页本轮未复核；aihomebuilding 最新为 12-02 Muse Code 文（不在范围）；Close 变更日志最新仍为 12-01）；2026-12-04（10:16 轮次：新收 6 篇——社区 4 篇（Zocdoc 医疗预约 PR 通稿 12-03 ★、aihomebuilding 记忆删除审计 12-03、museexplained 英国定价 £59.99 查无出处 12-04、Spotify 集成公告 09-23 回填）、媒体 2 篇（The Verge Decoder Zocdoc 访谈 12-03、TechRadar Charm 上手 12-02 ★）；DataDome 黑五完整报告第五次重试仍失败（原站 302 后 403、Wayback available 无快照、CDX 接口 429）；Gurman 评测全文仍取不到（Bloomberg 付费墙、Wayback 无快照）；Fast Company Charm 设计专访仍仅链接（直接下载 403、Wayback 无快照）；museexplained 四页承诺复查仍未出现，黑五页承诺的 12-04 复查仍未出现；Forter 活页数字与 12-03 轮次完全一致（近 7 天 52%／90 天 47%／支出 46%／Muse 均单 232 美元），库中快照不更新；官方无新文（Newsroom AI 标签页 12 月仅 Charm 稿与 Facebook Dating、研究博客无 12 月新帖、muse.ai/blog 直接下载失败、gradually.ai 变更日志最新仍为 11-24 英国上线稿）；The Verge 直接下载本轮成功（200，含完整文字稿）；TechRadar 用 curl + extract.py '#article-body' 取全文；TNW 与 qz.com 被工具策略拦截不重复尝试）；2026-12-03（22:16 轮次：新收 6 篇——官方 1 篇（Newsroom 巴西版《Muse chega ao Brasil》12-03 ★）、社区 2 篇（えま巴西上线解读 12-04 JST、えま一日予定实测 12-04 JST）、媒体 3 篇（Engadget 手机形态硬件布局 12-03、allthingsmuse Bosworth 硬件访谈 12-03、Fast Company Charm 设计专访 12-03 仅链接）；DataDome 黑五完整报告仍取不到（原站 403、Wayback 含 CDX 接口无快照，第四次重试）；Gurman 评测全文仍取不到（Bloomberg 付费墙、Wayback 无快照）；museexplained 无新页、四页承诺复查仍未出现；aihomebuilding 最新仍为 12-02 Muse Code 文（不在范围）；Forter 活页数字为近 7 天 52%／90 天 47%／支出 46%／Muse 均单 232 美元，库中快照不更新；研究博客与 muse.ai/blog 无 12 月新帖；gradually.ai 变更日志最新仍为 11-24 英国上线稿）；2026-12-03（10:16 轮次：新收 6 篇——官方 3 篇（Newsroom《Meet Muse Charm》12-03 ★、帮助中心 Confidential VM 说明页 12-03 ★、帮助中心 Charm 开箱与硬件页 12-03）、社区 3 篇（museexplained Charm 进店核查 12-03、えま Confidential VM 上线分析 12-03、Close 连接器更新日志 12-01）；DataDome 黑五完整报告仍取不到（原站 403、Wayback 含 CDX 接口无快照）；The Verge Charm 12-01 文经全文镜像可取但仍不另收、CNBC 12-01 文仍付费墙无转载；Gurman 评测全文仍取不到（Bloomberg 付费墙、Wayback 仅 403 快照）；museexplained 新增 Charm 进店核查页（12-03，承诺 12-09 复查五项），其余四页承诺的复查仍未出现；Forter 活页 12-03 数字为近 7 天 52%／90 天 47%／均单 229 美元，库中快照不更新；研究博客与 muse.ai/blog 无 12 月新帖；gradually.ai 变更日志最新仍为 11-24 英国上线稿）；2026-12-02（22:16 轮次：本轮新收 0 篇；DataDome 黑五完整报告《AI Agents Outpaced Humans During Black Friday 2026》（12-01）改由 industry 收（多产品综述，单厂商样本，不标 ★）；The Verge Charm 12-01 文（Jay Peters）原文地址未核实、theverge.com 域名被工具策略拦截无法读取，本轮不收，12-01 轮次亦已决定不另收；CNBC Charm 12-01 文（Jonathan Vanian）付费墙、无可信完整转载，不收；官方渠道无新动态；museexplained 的 Charm 长测与 Gurman 评测复核仍未出）；2026-12-02（10:16 轮次：新收 4 篇——社区 2 篇（museexplained Charm 开售规格核查 12-02，aihomebuilding 税表隐私分析 12-01）、媒体 2 篇（Forbes 黑五零售商放行分析 11-29 转载全文、The Decoder 彭博 Charm 实测综述 12-02）；官方无新文（Newsroom AI 标签页最新仍为 11-18 Loblaw；研究博客 11 月仍仅 11-09 Ember 与 11-06 特化模型两篇；gradually.ai 变更日志最新仍为 11-24 英国上线稿，地址已改为 /en/changelogs/muse/）；DataDome 完整报告已发布（12-01《AI Agents Outpaced Humans During Black Friday 2026》），原站 403、Wayback 无快照，未能取全文，留待下轮重试；museexplained 四页承诺复查仍未出现）；2026-12-01（22:16 轮次：新收 7 篇——媒体 6 篇（TechCrunch、MacRumors、Engadget 三篇 Charm 开售 12-01 ★；allthingsmuse DataDome 黑五 53% 流量 12-01、AWS Graviton 数千万核心 12-01、Nick Grous 1600 美元支票到账 12-01）、社区 1 篇（museexplained 2000 万下载与 53%／52% 核查 12-01）；官方无新文（Newsroom AI 标签页最新仍为 11-18 Loblaw；muse.ai/blog 与研究博客列表页直接下载失败、改用检索核对，11 月仍仅 11-09 Ember 与 11-06 特化模型两篇；gradually.ai 变更日志 404）；DataDome 完整报告定于 12-01 发布，本轮未见，留待下轮）；2026-12-01（10:16 轮次：新收社区 2 篇——えま Gmail→Docs 全程实测（12-01 JST，Gmail/Drive/Docs 三连接器串起一项工作约 6 分钟）、AI Home Building 机票与酒店双通道分析（11-30，机票走 Duffel 航空 API、酒店走浏览器代操作）；官方无新文（Newsroom AI 标签页与检索均确认；muse.ai/blog 直接下载失败、gradually.ai 变更日志 404，改用检索核对）；DataDome 完整报告定于 12-01 发布，本轮未见，留待下轮）；2026-11-30（22:16 轮次：新收 4 篇——社区 3 篇（museexplained Telegraph 24 小时柏林实测 11-30 ★，museexplained 英国餐厅 AI 订位反弹 11-29，えま DAU 5.2M 据 Evercore 笔记 12-01 JST）、媒体 1 篇（allthingsmuse Accertify 黑五七成智能体订单 11-30）；官方无新文（Newsroom AI 标签页最新仍为 11-24 英国上线稿；gradually.ai 变更日志最新仍为 11-24；研究博客 11 月仍仅 11-09 Ember 与 11-06 特化模型两篇）；Forter 活页 11-29 版数据已在 industry 活页更新中记录，库中快照不更新）；2026-11-30（10:16 轮次：新收 3 篇——媒体 2 篇（路透社节日购物实测 11-30 ★，经 wixx.com 全文转载；Stocktwits 下载量破 2000 万 11-30，J.P. Morgan／Sensor Tower 第三方估计）、社区 1 篇（aihomebuilding 18 岁门槛与孩子 11-29）；官方无新文（Newsroom AI 标签页最新仍为 11-18 Loblaw；muse.ai/blog 与研究博客列表页直接下载失败，改用检索核对，11 月仍仅 11-09 Ember 与 11-06 特化模型两篇；gradually.ai 变更日志最新仍为 11-24 英国上线稿）；Instagram DM 11-24 TechCrunch 原文已在库中；Forter 活页窗口滚至 11-23–29，53%／229 美元、90 天 47%／237 美元，库中快照不更新）；2026-11-29（22:16 轮次：新收社区 2 篇——えま文件格式实测（11-30 JST，PDF／幻灯片／表格／Word 四种格式均可生成并打开核对）、えま黑五复盘（11-30 JST，Forter 53% 与店家分化对照）；官方无新文；Forter 活页更新至 11 月 22–28 日 53%／229 美元，库中快照仍为 11-26（52%／220 美元），本轮不更新）；2026-11-29（10:16 轮次：新收社区 2 篇——aihomebuilding 数字遗产分析（11-28，Catherine Chen）、えま购物指令写法对照实测（11-29 JST）；官方无新文；Wardle OBTS 演讲幻灯片与录像仍未发布）；2026-11-28（22:16 轮次：新收社区 4 篇——えま确认边界实测（11-29 JST，OpenTable 最终按钮前无确认、Threads 测试帖无删除功能）、えま云浏览器双出口实测（11-28 JST，Environment 1 Cloudflare AS13335、Environment 2 plala/AS4713）、aihomebuilding 撤销梯子分析（11-28）、museexplained Muse 专属邮箱核查（11-22）；官方无新文）；2026-11-28（10:16 轮次：新收 3 篇——媒体 1 篇（allthingsmuse 购物订单取消，CNBC 2026-11-27 报道为底稿，CNBC 原文地址未核实未填 basedOnUrl）、社区 2 篇（museexplained 英国责任上限 ★、The AI Salon 沃尔玛黑五实测）；官方无新文）；2026-11-27（22:16 轮次：muse 2 篇、industry 1 篇——社区 2 篇：えま《Museはどうやって稼ぐのか》（11-28 JST，财报电话会官方表述的手续费模式独立分析）；Isle of Man 信息专员《Consumer facing agentic AI》（11-27，★，英国 ICO 自愿监测与报告安排、GPA 决议）；industry 1 篇：OpenClaw《Introducing ShellBench》（11-24，100 个日常任务基准，Muse Wonder Full 47.4%）） |
| 页面格式 | 与所有产品一致，见 collect-sources 的 source-page.md「页面正文」。第一阶段直接翻译的旧页面已于 2026-11-06 补上内容摘要、保留理由和分隔线（用户 2026-11-06 要求） |

## 收录范围

「Muse」既是 Meta 个人 AI 智能体产品的名字，也是 Meta 模型家族的名字。只收与 Muse 个人智能体产品相关的资料：

| 资料 | 是否收录 |
| --- | --- |
| Muse 产品的发布、更新、地区上线、帮助文档、安全设计、条款 | 收录 |
| Muse for Small Business、Muse 眼镜端、Muse for Windows / Mac、Gadgets 与设备接入 | 收录 |
| 模型资料 | 按 collect-sources 的「模型资料的收录原则」逐篇判断：明确说明为 Muse 优化、用于驱动 Muse，或说明 Muse 运行时如何选择模型的才收 |
| Muse Code（终端编程智能体）、Muse Image / Muse Video（生成模型）、Meta Enterprise Platform | 不收 |
| 法律文档：Muse 服务条款、Muse 隐私政策、连接器平台条款、Gadget SDK 条款、眼镜自定义唤醒名隐私声明 | 不收（用户 2026-11-04 决定，见 collect-sources 的「不收的资料类型」） |
| 边缘资料：订阅中心的 6 篇子文章、Gadget SDK 子目录 README | 不收（用户 2026-11-04 决定） |

模型家族中各篇的判断结果记在下面，避免下一轮重复判断：

| 模型资料 | 判断 |
| --- | --- |
| Muse Wonder 新闻稿（about.fb.com，2026-10-12） | 收：说明将驱动 Muse，并为个人智能体处理私人信息做了训练 |
| Muse Wonder 研究博客（research.meta.ai，2026-10-12） | 收：同上，另说明将用于 artifact 生成 |
| Muse Wonder 模型卡 PDF（`research.meta.ai/static/muse-wonder-model-card`，研究博客链接） | 收节选（用户 2026-11-05 决定）：只收模型概况、预期用途、个人与专业智能体一组基准的方法与分数、局限与使用条件；不收编码与通用基准、前沿风险评估、Trust and Safety、附录。分数表是 PDF 内嵌图片，用 pypdf 提取后转录 |
| Muse Realtime Avatar（research.meta.ai，2026-09-23） | 收：Muse 应用中的头像功能 |
| Muse Spark Open（research.meta.ai，2026-10-15） | 不收：全文未提及 Muse 产品 |
| Muse Glimmer（research.meta.ai，2026-08-10） | 不收：端侧开放模型，全文未提及 Muse 产品 |
| Muse Ember 1.1（research.meta.ai，2026-12-08） | 不收：面向更大模型的子智能体模型发布，可在 Muse Code 与 Meta Model API 上使用，未说明为 Muse 产品优化或驱动 Muse；PYMNTS、i10x.ai 等媒体复述亦不收 |
| Ray-Ban Meta Audio 发布稿（about.fb.com，2026-09-23） | 不收：只有一句提到 Muse |
| Meta Enterprise Platform 发布稿（about.fb.com，2026-09-28） | 不收：企业平台，非 Muse 产品资料 |
| Building Windows for hybrid intelligence（微软 Windows 博客，2026-10-07） | 不收：Windows 平台公告，只有一句提到 Muse for Windows 即将推出 |

## 官方渠道

| 渠道 | 地址 | 内容 | 抓取方法 |
| --- | --- | --- | --- |
| Meta Newsroom | `about.fb.com/news/`（AI 标签：`about.fb.com/news/tag/ai/`） | 发布、地区上线、Connect、小企业 | 直接下载 |
| Meta 消费者博客 | `www.meta.com/blog/` | 眼镜端、Connect 汇总等面向消费者的公告 | 直接下载；日期取页面显示日期 |
| Meta Newsroom 日文版 | `about.fb.com/ja/news/` | 日本上线等日本专属公告 | 直接下载；日文资料与英文一样按外文资料处理 |
| Muse 博客 | `muse.ai/blog` | 设计、安全、赏金回顾 | 直接下载；列表页可取全部文章链接 |
| 设计文章 | `introducing.muse.ai` | 我们如何设计 Muse | 直接下载 |
| 安全文章 | `security.muse.ai` | 我们如何将安全构建进 Muse | 直接下载 |
| Meta 研究博客 | `research.meta.ai/blog/` | 模型发布、实时 Avatar 等技术文章 | 直接下载；先按「收录范围」判断 |
| 模型卡 | `research.meta.ai/static/` | 模型卡 PDF | 下载 PDF 后抽取文本 |
| Meta 帮助中心 | `www.meta.com/help/superintelligence/<编号>/` | Muse 帮助文档，约 14 篇以上 | 正文由脚本渲染，见「已知问题」 |
| 订阅帮助 | `www.meta.com/help/subscriptions/<编号>/` | Muse 订阅 | 同帮助中心 |
| 眼镜帮助 | `www.meta.com/help/ai-glasses/<编号>/` | 眼镜端 Muse Beta | 同帮助中心 |
| 产品页 | `ai.meta.com/muse/` | 产品功能介绍 | 直接下载和抓取工具都只能拿到标题，需要能执行脚本的浏览器；2026-11-04 未收 |
| 连接器开发指南 | `platform.muse.ai/docs` | 自定义连接器规范 | 直接下载 |
| Gadgets | `gadgets.muse.ai`、`github.com/facebookincubator/muse-gadget-sdk` | 设备接入 | 直接下载；仓库收 README 与文档，不收代码 |
| 漏洞赏金 | `bugbounty.meta.com/payout-guidelines/muse/` | Muse 赏金规则 | 正文由脚本渲染，用抓取工具；金额阶梯以堆叠标签呈现，整理为表格并加译注 |
| 条款 | `agent.meta.ai/terms` | Muse 服务条款 | 直接下载 |

## 媒体与社区检索

- 英文检索词：`Meta Muse agent`、`Muse personal AI agent`、`Muse Secure VM`、`Muse Sentinel`
- 中文检索词：`Meta Muse 智能体`、`Muse 个人智能体`、`Meta Muse 实测`
- 检索时排除与产品无关的同名结果：Muse 乐队、muse.ai 早期的视频托管服务、其他名为 Muse 的应用。

## 媒体与社区的判断记录

已收的不再列出（以 `sourceUrl` 去重）。以下是判断过、没有收或待处理的，避免下一轮重复判断。

| 资料 | 判断 |
| --- | --- |
| 2026-12-14 补收（分析中发现的缺口：12-14 WhatsApp 封堵是否包括 Muse）：CNET 原文、Meta 关于 Muse 与 Business API 的表态 | 收 2 篇。CNET 12-11 原文实际地址是 `cnet.com/tech/services-and-software/meta-is-blocking-ai-agents-from-whatsapp/`，与标题「Meta Will Start Blocking…」不对应，按标题猜的地址 404；CNET 不在检索工具可用的域名内，地址从聚合站（wpnews.pro、pivotnews.ai）页面里 grep `cnet.com` 链接找到，收进 industry（muse、instinct）。Meta 一手表态只有发言人引语：「Muse does not utilize WhatsApp’s Business API」出自 Bloomberg 12-09，Bloomberg 403 且无 Wayback，依据 Deccan Chronicle 全文转载收进 muse/media；The Next Web、PPC Land 只转述，12-14 检索 Meta Newsroom、WhatsApp 博客未找到相关公告；Business Solution Terms 的 AI Providers 条款原文未收（与 Muse 无直接关系）。不收：24/7 Wall St.、OfficeChai、Tech Times、Irish News（PA）等同题转述 |
| Forkast（forkast.news）的 Sentinel 架构文与 macOS 后门文 | 不收：署名为「Forkast mind」，疑似 AI 批量写作；macOS 漏洞改收 Wardle 的原始披露 |
| Tech Jacks Solutions「What Is Meta Muse」 | 不收：聚合型 SEO 站点 |
| aiweekly.co、letsdatascience.com、gadgetreview、threatintel、madrobot 等 | 不收：转述聚合站 |
| Gizmodo、The Next Web、SiliconANGLE、The Decoder 等关于亚马逊屏蔽的报道 | 不收：一手报道是 GeekWire（已收） |
| IT之家对 Reuters、官方公告的转述（如人工客服、Gadgets、Windows、Wonder） | 不收：中文复述，无新信息 |
| DigitalToday 中文版、英文版（分享暂停、日本扩张） | 不收：复述 Ars Technica 与官方公告 |
| 人物档案事件（WIRED、TIME 原文无法读取） | 已收 Medianama 的二手报道并填写 `basedOn`（用户 2026-11-04 决定）；Malwarebytes、IBTimes、dig.watch 不再收 |
| Reuters 人工客服测试报道 | 不收（用户 2026-11-04 决定）；一手报道是 404 Media 2026-09-22 的「Meta Tests Muse AI Agent Calls…」，已收 |
| Fox News 情感陪伴报道、Subscription Insider 订阅管理分析 | 不收（用户 2026-11-04 决定） |
| Q3 2026 财报电话会 | 不收（用户 2026-11-04 决定） |
| CNBC「Humans are still doing the work behind some AI agents」（2026-10-31） | 放入行业综合（仅链接）：主体是 Dazzle、Duckbill 等创业公司，Muse 只有一段 |
| 多产品横评（WIRED、纽约时报、Axios、Claire Vo、Pat Simmons、AI Agents Library、CNBC 2026-09-30） | 已放入行业综合；2026-11-05 已补抓原文（original.md，待翻译），Claire Vo 只有节目页，缺访谈文字稿 |
| David Senra 播客对 Alexandr Wang 的访谈 | 不收：无文字稿（音视频规则，用户 2026-11-05 决定） |
| Zuckerberg 在 Sources 播客的访谈（sources.news） | 已收：按节目页文字收录，不含完整访谈 |
| 纽约时报 The Daily 播客「Call My A.I. Agent」（Eli Tan） | 不收：无文字稿 |
| The Verge 关于 Muse 文件系统与夜间回顾的报道 | 已收；同时收了一手来源 mouse.dev（Peter James）和后续「分享功能恢复」 |
| Hunter Brook「Dox for me, O Muse」 | 已收 |
| allthingsmuse「Muse Offers $25 Back on a First Purchase of $100 or More」（2026-11-28） | 不收：黑五短期促销（11-25–30），不是定价政策变化 |
| allthingsmuse「Muse for Bookkeepers」「Muse for Logistics Coordinators」（2026-11-28/27） | 不收：Academy 提示词模板课，无真实执行记录（同 People Ops、Creators、Event Planners） |
| Guardian 2026-11-27 责任归属报道 | 不收：内容已由 museexplained 综述覆盖，不另收 |
| explainx.ai、vblogz 的 Instagram DM 报道 | 不收：TechCrunch 原文已收 |
| 荷兰法院 Ray-Ban 眼镜案（2026-11-27） | 不收：不是 Muse 产品资料 |
| ashutoshai 的 Muse「product shots」相机功能 | 不收：已由 2026-11-21 allthingsmuse Marketplace 文覆盖 |
| CNBC 2026-11-27 零售商限制报道 | 收 allthingsmuse 转述版；CNBC 原文地址未核实，basedOnUrl 未填 |
| aihomebuilding sitemap 中 8 篇「未判」页面（2026-12-01 轮次复核） | 均已收，去重基线命中，不重复评估：industry 2026-11-22 四智能体 $20 对照（`industry/sources/community/2026-11-22-four-agents-twenty-dollars`）、muse 2026-11-23 沃尔玛网关核查（`muse/sources/community/2026-11-23-muse-walmart-agent-gateway`）、2026-11-24 群聊消息分析（`muse/sources/community/2026-11-24-muse-messages-as-you-group-chat`）、2026-11-25 双浏览器分析（`muse/sources/community/2026-11-25-muse-two-browsers`）与英国上线核查（`muse/sources/community/2026-11-25-muse-live-uk`）、2026-11-26 亚马逊谈判核查（`muse/sources/community/2026-11-26-amazon-meta-muse-blockade-talks`）、2026-11-28 责任归属核查（`muse/sources/community/2026-11-28-museexplained-muse-order-liability-uk-terms`）与撤销梯子分析（`muse/sources/community/2026-11-28-muse-undo-button-what-you-cant-take-back`） |
| Marketplace 住址事件 | 已收卫报报道（Business Insider 首发但有付费墙）；Malwarebytes 转述、EPIC 评论不收；Surfshark 数据收集分析页日期异常，不收 |
| 人物档案事件 | WIRED 2026-10-03 原文已收；Medianama 二手报道保留（用户 2026-11-05 决定；其转述的是 TIME，内容不完全重合）；TIME 原文仍无法读取 |
| Future Society「Muse, in its own files」（futuresociety.ch/muse-findings） | 已收：页面自标「由 AI 生成」，但每条发现附 VM 文件引文；发现列表取自 report_data.json |
| Wardle 在 Objective by the Sea v9 的演讲 | 已建「仅链接」占位页，会后补全 |
| Tom's Guide「Meta Muse vs ChatGPT Dots」（2026-09-30）、Engadget「OpenAI Dot vs. Meta Muse」（2026-10-11） | 已收入行业综合（2026-11-05） |
| DataCamp「OpenAI Dots vs Meta Muse」（`datacamp.com/blog/openai-dots-vs-meta-muse`） | 已收（2026-11-05 补跑）：原站 403 已解除，直接下载全文；价格表称 Muse「仅限美国」，与 10 月 23 日日本、10 月 27 日新加坡上线不符，照录原文 |
| Meta Newsroom「Give Your Muse a Voice」（2026-11-05） | 已收（2026-11-05）：官方，实时语音与表情化身美国上线 |
| allthingsmuse「Muse Launches in Mexico」（2026-11-05） | 已收（2026-11-05）：媒体，墨西哥上线；官方首发为 Wang 与 @Muse 的 X 帖，Newsroom 英文站未见专门稿，但西语新闻中心 11 月 5 日在发布稿西语版追加了墨西哥上线更新（本地连接器另含 Walmart México），已记入发布稿页 altUrls 与本页收录说明 |
| TechCrunch「Meta says US users can now video chat with their Muse AI avatar」（Sarah Perez，2026-11-05） | 已收（2026-11-05）：媒体，语音视频聊天美国上线；补充 Wang 的 X 演示、Jolly 昵称、Charm 年底前发布 |
| The Verge「Muse has a voice mode now」（Jay Peters，2026-11-05） | 已收（2026-11-05）：媒体，iOS 上手实测；原文地址经站内搜索定位（theverge.com/tech/1028015/…），Daily Guardian 转载与原文逐段一致 |
| Medium「Muse 101」（Tim de Rosen，AIVO，2026-11-04） | 已收（2026-11-06 改用 AIVO Journal 全文转载，fidelity 转载全文，翻译已完成）：社区，独立分析（Three Gates 框架、投行预测验算）；Medium 403 且 Wayback 无快照；文末约 15% 为自家产品推广 |
| Medium「Proactive AI Agents in 2026」（Bishakh Ghosh，2026-11-03） | 已收（2026-11-06 改用 AIWithGhost 全文转载，fidelity 转载全文，翻译已完成）：industry 六产品横评，OpenClaw/Hermes 两节为实测；Medium 403 且 Wayback 无快照 |
| Medium「Claude Duet vs Muse vs dots」（Mike Written，AI Trends 24，2026-11-05） | 不收：二手拼贴、非实测；Muse 准入写成仅限美国，与 11-05 墨西哥上线冲突；无可核查出处，含占位符与自售广告 |
| coderlegion「One Config Key Was Enough」（Alessandro Pignati，2026-11-02） | 已收（2026-11-05）：社区，Wardle macOS 漏洞的独立分析（企业可见性缺口）；作者为 NeuralTrust 研究员，VentureBeat 引述为二手转述；默认抽取漏正文，取 div.qa-q-view-content 容器 |
| PYMNTS「Expedia Says Travelers Plan With AI Agents but Book Direct」（2026-11-04） | 已收节选（2026-11-05）：媒体，Expedia-Muse 集成预计美国上线；全文主题为 Expedia 财报，仅摘录 Muse 相关四段 |
| allthingsmuse「Live Voice Conversations With Muse Start Reaching Users」（2026-10-25） | 已收（2026-11-05）：媒体回填，10-24 语音悄悄上线首报；一手来源为 TestingCatalog 10-25 帖与 Gambrill 10-24 帖，本文据 FourWeekMBA 转述 |
| eWeek「Meta Muse $300,000 Bug Bounty Security Flaw Explained」（2026-11-05） | 不收：复述已收官方 11-02 赏金回顾，无新信息 |
| Lenny's Newsletter「How I AI: Grok vs. Dot vs. Muse vs. Duet」（2026-11-02） | 与已收 industry 条目 2026-10-28 Claire Vo 同一期节目，记为该条目的 altUrls，不另收；11-02 页含完整书面结论，日后可用于补全该条目 |
| The Information 人形机器人 Max 报道（2026-10-31，付费墙）与 Engadget 转述（2026-11-01） | Engadget 版不收：抓取到的正文未提及 Muse；一手报道付费墙未读，改收下行 NDTV 版 |
| NDTV「Zuckerberg Wants To Give AI A Body」（2026-11-02） | 收：媒体类，全文翻译，basedOn 填 The Information；Max 定位为 Muse 的潜在实体形态，Max 2 自 9 月开发中，Meta 称仅内部研究、无销售计划 |
| Engadget 上手指南「How to get started with Meta's new AI agent, Muse」（Karissa Bell，2026-09-12） | 已收（2026-11-05）：媒体类一手上手实测，含设置、权限、连接器操作细节与菜谱整理、旅行规划两项真实任务；三张作者截图已本地化，首图插画未收 |
| Tom's Guide「I used Muse to automate 10 tasks」（Elton Jones，2026-10-07） | 已收（2026-11-05）：媒体类，为期一周的 10 项持续执行实测，逐项给出提示词原文与结果；配图均为图库装饰图，未收 |
| Tom's Guide「I tested Meta Muse vs ChatGPT-6 with 5 prompts」（Amanda Caswell，2026-09-27，更新 09-28） | 已收（2026-11-05）：放入 industry，逐轮打分的实测对比，Muse 3-2 胜；配图均为图库装饰图，未收 |
| Sitedex「Meta Muse agent and your website」（2026-11-01） | 已收（2026-11-05）：社区类，独立核查 Meta 爬虫清单与 Web Bot Auth 密钥目录；文末推广自家 fetchcheck 的两处已去掉 |
| Medium「Meta Muse for Startups」（MyNextDeveloper，2026-11-05） | 不收：二手汇总，无新信息；提到的 Claroc、404 Media、Wardle、Marketplace 事件均已收 |
| AllThingsMuse 人形机器人 Max 报道（2026-11-02） | 不收：NDTV 已收的同一事件二手转述，无新信息 |
| Zacks「META Q3 Earnings Call Put Spotlight on Muse Growth」（2026-11-03） | 不收：财报电话会已决定不收（用户 2026-11-04 决定）；文中 1000 万用户、25% 日活等数据出自该电话会 |
| aiagentslibrary「Meta Muse Wonder: Who Gets Access」（约 2026-10-31） | 暂不收：聚合站；其中「Wonder 已用于 Muse 付费档、免费档仍为 Spark」一事源自 10 月 21 日财报电话会（已决定不收），是否记录这一模型切换事实待 Sky 决定；2026-11-22 新增旁证：えまのMuse活用ガイド 11-19 免费与付费对照篇的应用内升级画面截图显示两档付费均写“Muse Wonderで実行”，已收录并照录，仍待 Sky 决定 |
| 谢华健翻译资讯网 Muse Charm 稿（2026-11-05） | 不收：9 月 23 日 Connect 发布内容的滞后转述，Charm 已收于 Connect 官方页；该站为翻译聚合站 |
| johnmaartifacts Substack 四产品对比「Meta Muse vs. Grok Bot vs. Instinct vs. ChatGPT Dots」（约 2026-10-26） | 候选，未判断：同一周真实任务跑四款产品，但涉及 dots、Grok Bot、Instinct 等未纳入跟踪的产品，是否收 industry 待 Sky 决定 |
| Yahoo Finance「Meta's Muse says it can manage your money. Should you let it?」（Kendall Little，2026-09-25，更新 10-22） | 已收（2026-11-06）：媒体，理财功能评测 + ITRC 采访；Yahoo 直接访问被策略拦截，改用 Wayback 10-06 快照（9 月 25 日原版）转载全文；线上版 10-22 更新内容未收录，核对确认其中无 Schwab 相关内容 |
| iFynx「Meta Muse Secure VM & Confidential VM Explained」（2026-09-16，更新 11-02） | 已收（2026-11-06）：社区，Secure VM/Confidential VM 独立技术分析；直接下载 403，改用网页抓取工具取文；含 10 月 20 日 Confidential VM 设置页传闻 |
| Freistyle「AI Agents Compared: Dots, Duet, Gemini, Muse, Grok」（Dominic Frei，2026-11-05） | 已收（2026-11-06）：industry 社区，六产品横评（准入、价格、数据治理）；文中称 Muse「仅限美国」与事实不符，照录；作者声明参加 Anthropic 创业计划 |
| 老张「ChatGPT Dots vs Meta Muse vs Grok Bot vs Claude Duet: Entry Costs」（2026-10-01，更新 11-02） | 已收（2026-11-06）：industry 社区，四产品入门成本与用量规则对照；明言未做同任务实测，结论均据厂商公开文档 |
| Medium「Grokbot X Muse: The Inbox Test」（Kunal Ugale，2026-10-29，更新 10-31） | 已收「仅链接」（2026-11-06）：industry 社区，真实收件箱对照实测；Medium 403 且 Wayback 无快照，未找到完整转载；摘要依据搜索索引摘录，原文待补抓 |
| Meta 收购 Conductor（2026-11-04，Axios 首报） | 不收：编码智能体方向，团队加入 Meta Superintelligence Labs 做新界面，属 Muse Code，不收 |
| ontheground「Personal AI Agents Compared」（Haojun See，2026-11-03） | 不收：内容浅，仅复述厂商公告，无实测与独立分析；同类横评已有更详尽的 freistyle 与老张两篇 |
| Todd Phillips Substack「Agentic AI Factoid #3A: Indirect Prompt Injection」（2026-10-16） | 不收：法律伦理评论为主，Muse 内容（Marketplace 地址、#MuseMoneyChallenge）已收；提示注入分析在 3B 篇，不在本文 |
| X 单帖盲测四智能体（@AnalystAIlab，2026-10-27） | 不收：X 单帖，无全文页面；分数摘要（Grok Bot 邮件 96 分领先，Muse 四项均落后于 Grok Bot）记入本轮报告 |
| YouTube「Muse vs dots vs Grok Bot: The FREE One Almost Won」（2026-10-13） | 不收：视频，无文字稿（Grok Bot 44.5、dots 43.5、Muse 42.5，满分 47） |
| basinautomations「How I use Grok Bot to run my inbox and calendar」（2026-10-20） | 不收：以 Grok Bot 为主，Muse 仅据官方资料简述，不在跟踪清单 |
| 语音稿转述（Unite.AI、IT之家、BlockTempo、ezone、蕃新闻、techjuice 等，2026-11-05/06） | 不收：只复述官方 11-05 语音公告，无新信息 |
| secnews.co.uk 赏金转述（2026-11-04） | 不收：复述已收官方 11-02 赏金回顾，无新信息 |
| Infobae、Milenio、Expansión 等墨西哥上线西语转述（2026-11-05） | 不收：与已收 allthingsmuse 同事件，无新信息 |
| Muse Spark 1.1 发布博客（ai.meta.com，2026-11-05 前后） | 不收：模型发布，只说可在 Meta AI 应用中使用，没有说明与 Muse 产品的关系（已有判断，见对照旧笔记） |
| Meta Newsroom「Design the Muse App, Just for You」（2026-11-06） | 已收（2026-11-06）：官方，Spaces 上线；同时提到向 Muse 推送以 Wonder 训练的特化模型 |
| research.meta.ai「Bringing Specialized Models to Muse and Meta AI」（2026-11-06） | 已收（2026-11-06）：官方，特化模型推送；Active Memory/Focus 定义与三组对照数据（PSI 47% 对 38%、Active Memory 评估 90% 对 76%、日常任务完成率 +67%）；两张图表以 HTML 数据表形式呈现，已还原为简表 |
| TechCrunch「Meta introduces Spaces, a new way to collaborate with your Muse agent」（Lucas Ropek，2026-11-06） | 已收（2026-11-06）：媒体，Spaces 报道；含 Zuckerberg 的 X 帖与 1000 万用户（财报电话会）出处 |
| The Verge「Meta’s Muse AI can create custom ‘spaces’ for the version of the app you need right now」（Emma Roth，2026-11-06） | 已收（2026-11-06）：媒体，Spaces 报道；原站禁止直接下载，改由浏览器读取全文，关键句已用转载对照；文中无 Zuckerberg 引言；原站地址 theverge.com/tech/1028871/ |
| allthingsmuse「Muse Is Getting Shopping Carts It Renders Itself, Starting With Instacart, Report Says」（Icarus，2026-11-04） | 已收（2026-11-06）：媒体，据 Kaziukėnas 的 X 帖与连接器文档截图，Instacart 首批自绘购物车；明确标注未经 Meta 证实、无上线日期 |
| Enterpret「The 12 Personal AI Agents Users Actually Prefer in 2026, Ranked by 277,038 Posts」（2026-11-03） | 已收 industry 社区（2026-11-06）：27.7 万帖子的用户偏好排名，Muse 第一；Hermes Agent、Hark、Wabi、Fo 为新出现的产品名，列入候选产品等 Sky 决定 |
| Unite.AI Spaces 稿与 47% 稿、siliconreport、emergent.sh、technobezz、aiweekly、Digital Trends、iphoneincanada.ca、techsavvyed、theoutpost.ai 等（2026-11-06） | 不收：复述官方 11-06 两篇公告，无新信息 |
| 语音稿转述新增（etvbharat、News18、搜狐、2026-11-06） | 不收：只复述官方 11-05 语音公告（已收），无新信息；与表中已有语音稿转述行同判 |
| hrlens.io 两篇（mock interview、Spaces 求职，2026-11-06） | 不收：SEO 内容农场风格，无实测 |
| dev.to「Muse's 2nd feature in 2 days builds your apps for you」（frankchu，2026-11-06） | 不收：观点评论，无实测、无新事实 |
| explainx.ai Spaces 文与 Wonder 价格页（2026-11-06） | 不收：个人博客观点/价格整理，无实测；其中「67% 无方法」一点已由多家媒体指出，不另收 |
| zappiqai、squad.so、ansezz、analyticsmadesimple（Muse 解说/对比，10–11 月） | 不收：复述官方文档的解说/对比站，无实测与新信息 |
| monolithdesign.agency 三产品对比（2026-11-03） | 不收：复述厂商公告的商业对比，无实测；与已判不收的 ontheground 同类 |
| TechCrunch「After blocking Muse, Amazon now lets users text Alexa to help them shop」（2026-11-06） | 不收：Alexa 购物新闻，Muse 仅在标题背景中提及 |
| aiagentswatch、agentstacklist（价格/功能聚合页） | 不收：聚合页，无新报道 |
| aidedex 日本/海外指南、powerads 新加坡稿、halmob 商业指南（10–11 月） | 不收：复述官方文档的指南，无新信息 |
| Muse Spark 1.3 研究博客（2026-09-02） | 不收：模型发布，未说明与 Muse 产品的关系（与 Spark 1.1 同判） |
| 特化模型推送博客（research.meta.ai，2026-11-06） | 收：明确说明向 Muse 与 Meta AI 推送以 Wonder 训练的特化模型，含 Active Memory/Focus 在 Muse 中的表现与分数；注意：推送的是特化版而非 Wonder 本身，Wonder 本身仍按 10-12 公告先供订阅档。待 Sky 决定的「Wonder 模型切换事实」（aiagentslibrary 条目）仍悬而未决，不与此混同 |
| personalagentbench「Is Meta Muse open source? What is open, and what is not」（2026-11-05） | 已收（2026-11-07）：社区，独立分析；逐层核查 agent／应用／云端 VM、Spark／Spark Open、Wonder、Glimmer、Gadgets 的开源状态，含自家 teardown 实测（246 个方法的权限表）与 Hugging Face 假冒 muse-wonder 账号核查；简体中文版记入 altUrls。文中「自 9 月 17 日有 Mac 应用」一说未附发布公告或版本号，照录 |
| allthingsmuse「Muse Out-Downloaded ChatGPT 1.7 to 1 on the US App Store Last Week, Estimates Show」（Icarus，2026-11-04） | 已收（2026-11-07）：媒体，Wang 转发 Pablo Marti 图表，截至 10-29 当周 Muse 美国 App Store 预估下载 942K，ChatGPT 556K，约 1.7:1；数据为 FoxData 第三方预估（经 ASO World 印证），非 Meta 官方口径，文中已注明，不触发 ★（★ 要求官方披露的用户规模数据）。下载量对比图表已本地化 |
| museexplained.com「Is Muse Down? The Nov 4 Outage: 11 Hours, No Official Meta Post」（Marvin Jones，2026-11-06） | 已收（2026-11-07）：社区，服务异常记录；据 Instatus 追踪数据，11-04 14:00 UTC 至 11-05 01:00 UTC 停运 11 小时，峰值 304 报告/小时（101 倍于常态），生成故障加延迟，Meta 未发任何公告；另记 11-03 23:00 UTC 起 3 小时停运；以 IsItDownRightNow 交叉核对；全文明确标注数字为追踪器数据而非 Meta 数据，停运影响范围（多少账户）追踪器无法给出 |
| etvbharat / pondero.ai / kompozy.io / xenospectrum / asumetech 的 Spaces 与 Voice 稿（2026-11-06/07） | 不收：只复述官方 11-05/11-06 公告，无新信息 |
| shiftdelete.net 特化模型稿、joho-todai.com 特化模型日文稿（2026-11-06/07） | 不收：复述官方 11-06 研究博客，无新信息。（joho-todai 文中提到 10-26 MoneyForward ME 与 Muse 連携，该消息在窗口外（10-26），且为日本本地连接器公告，未另行追查） |
| aicoder.com Realtime Avatar 中文稿（2026-11-05） | 不收：复述研究博客与 @AIatMeta，无新信息；Realtime Avatar 研究博客本身已收（2026-09-23） |
| everyinfra.com「Muse Wonder API 做达人尽调」（2026-11-05） | 不收：Wonder 模型 API 的实测与定价核查，主题是模型 API 用法，与 Muse 个人智能体产品无直接关联，按模型资料收录原则不收 |
| agentsthatwork.ai「Cloud agent computers compared」（last verified 2026-11-07） | 不收：多产品云端 agent 电脑对照，为无固定发布日期的常更页面；Muse 一节只复述官方资料，且可用地区漏写日本（10-23）与墨西哥（11-05） |
| winzheng.com Spaces 稿（2026-11-07） | 不收：TechCrunch Spaces 报道的全文转载，原文已收 |
| newsbytesapp.com 特化模型稿（2026-11-07） | 不收：复述官方 11-06 研究博客，无新信息 |
| aiagentstore.ai / theanswerengine.news 每日 AI 新闻汇总（2026-11-07） | 不收：汇总页，无一手内容 |
| TIKR「Lisa Su: Meta's Muse Drew "Over 10 Million People" in 45 Days. Can Meta Charge Them?」（2026-11-07） | 不收：核心数据（1000 万用户、25% 日活、周活用户购物占比与客单价）出自已决定不收的 Q3 财报电话会；Lisa Su 在 Yahoo Finance 采访中的「45 天超 1000 万激活」为第三方转述，无超出电话会口径的新产品事实；余下为 Meta 股票估值分析。线索：文中称 Wang 对 Nikkei 表示 Muse 内无广告计划，下轮可找 Nikkei 一手报道核对（已核对：Nikkei 原文付费墙，改收 FourWeekMBA 二手报道，见本表） |
| BetterClaw「Is Meta Muse Safe? What the AI Agent Sees and Stores」（2026-11-06） | 已收（2026-11-07）：社区，隐私分析；对照 Meta 官方页面逐项核查权限、数据去向与训练默认设置，逐条检验 Paul Walsh 批评的成立程度，附 8 项收紧设置；发布方为竞品托管智能体厂商，文末有自家产品推广；5 张信息图已本地化 |
| Top5Apps「How to Turn On Muse Voice Mode」（2026-11-06） | 已收（2026-11-07）：社区，语音模式分步开启指南；iPhone 需 14.3 版，区分新旧语音图标与五种易混淆的语音功能，列出未能核实之处；两处 YouTube 嵌入改为视频占位行 |
| FourWeekMBA「Meta Takes Muse to Japan and Says It Will Stay Ad-Free」（2026-10-24，更新 10-27） | 已收（2026-11-07）：媒体，二手报道，basedOn Nikkei Asia 2026-10-23；Nikkei 原文付费墙，作者只读到英日两版开头，企业服务与购买佣金来自 Badawi 的 X 帖总结；原站对 curl 返回 JS 验证页 403，改用 WordPress REST API 取文；发表日期在窗口外，按上轮 TIKR 线索核对收录 |
| Top5Apps「Best Personal AI Agents: 5 Worth Trying [Reviewed Nov 2026]」（更新 2026-11-01） | 已收 industry 社区（2026-11-07）：同账号、同任务实测五款并打分，Muse 4.6 第一，另有 dots 等暂列；文中称 Muse 仅美加与免费额度每周 1 亿 tokens，已过时，照录；配图为 logo 与官网截图，未收；更新日在窗口外，属本轮检索发现的 11 月评测回填 |
| tofuads.com「Is Muse for Small Business worth connecting to my Meta ad account?」（约 2026-11-01/02） | 不收：更新日在窗口外（11-04 起）；内容为小企业广告账户分析，Meta 未说明 Muse 能否改广告账户，含 ads MCP server 信息 |
| hokai.io「Muse Review (2026)」（更新 2026-11-01） | 不收：常更页面，更新日在窗口外；内容主要为已收官方资料的整理，无一手实测 |
| BetterClaw「OpenAI Dots vs Meta Muse vs Grok Bot」（信息截至 2026-10-05） | 不收：内容已滞后，Muse 可用地区仍写仅美加，与 10-23 日本、10-27 新加坡、11-05 墨西哥上线不符；常更页面；同类三产品对照已有 freistyle 与老张两篇 |
| obpai.com「Best Personal Agents 2026」（2026-11-04） | 不收：编辑主观排名，无实测、无新信息 |
| magnets.tg「AI assistant ranking 2026」（2026-11-05） | 不收：评测对象为通用助手（ChatGPT、Gemini、Claude、Perplexity、DeepSeek、WAM Agents），不含跟踪产品；自家产品排第一 |
| bloks.dev「The best AI agent apps」（2026-11-06 前后） | 不收：以本地自托管应用为主，自家产品排第一；Muse 仅在 FAQ 提及 |
| life-topics.jp、finance.biggo.jp、neworder.co.jp、gihyo.jp 的 Spaces 与语音稿（2026-11-06/07） | 不收：只复述官方 11-05/11-06 两篇公告，无新信息 |
| derringtoncollaborativeai.com「Muse gets a voice, custom spaces, and a better memory」（2026-11-07） | 不收：三篇官方公告的简讯汇总，无新信息 |
| asumetech.com Spaces 稿（2026-11-07） | 不收：复述官方 11-06 Spaces 公告，无新信息 |
| smzdm.com「小扎『西瓜』模型口碑翻车实测」（2026-10-13）、虎嗅「花了几百亿美金……栽在一盏灯上」（2026-10-14） | 不收：Muse Wonder 模型资料，与 Muse 产品无直接关联；且在窗口外 |
| airosetta.com WIRED 六款横测中文转述（2026-10-29） | 不收：已收 WIRED 原文的转述，且在窗口外 |
| ChainCatcher「Meta 首席 AI 官：Muse 是怎麼做出來的？」（2026-11-03） | 收：媒体类，David Senra 访谈 Alexandr Wang 的繁体中文书面整理；访谈本身因无文字稿不收，本文含大量直接引语与新事实（2026 年 2 月一两周做出原型、七个月打磨、100 多项评估清单与发布门槛、模型与产品合计不到 200 人）；发表日期在窗口外一日，本轮检索新发现 |
| 36氪「Meta之后，大厂期待“Muse时刻”」（商业新研社商靖，2026-10-27） | 收：媒体类，Muse 商业化独立分析（AI ROI/交易抽佣模式）与国内大厂对照；核心数据引自财报电话会但文章本身为原创分析；原文为微信公众号「商业新研社」文章，36氪经授权转载，微信原文记入 altUrls；发表日期在窗口外，本轮检索新发现 |
| The Verge「I built an AI Tamagotchi before Meta could」（Sean Hollister，2026-10-31） | 收：媒体类，50 美元 Waveshare 开发板 + Claude Code 自制 Muse Charm 平替的一手实测；发表日期在窗口外，本轮经 allthingsmuse 周记线索发现；文中嵌入视频未在静态页面中找到地址，未收录 |
| allthingsmuse「Muse Mail, the Dedicated Email Address for Your Muse, Is Reaching More Users」（Icarus，2026-11-06） | 收：媒体类，Muse Mail 开始向更多用户推出的首报，用户截图为证；此前 TestingCatalog 9 月 18 日已发现未发布的 Mail 标签 |
| allthingsmuse「How to Set Up Your Muse Email」（Professor Muse，2026-11-07） | 收：媒体类，Muse Mail 设置指南；据 Aaron Makelky 的 X 帖截图核对流程，@muse.ai 地址格式引自 RuntimeWire 的应用静态检查，未经 Meta 证实 |
| allthingsmuse「Muse Spaces in Depth: What Meta's Demos Actually Show」（Icarus，2026-11-06） | 收：媒体类，逐段解析 Meta 的 Spaces 演示视频内容（家庭仪表盘、Jolly Mall、周末模式、花园笔记本）；演示视频以占位行保存，家庭仪表盘截图已本地化 |
| allthingsmuse「Your AI Agent Hits a Wall: Who Is Blocking Agents, and What Still Works」（Icarus，2026-11-06） | 收：媒体类，银行与零售商封堵智能体的综述；含 Billions Network 51 家零售商审计（37 家属误伤、零家提供可验证的智能体结账通道）、加拿大五大银行序列、Cequence 与 DataDome 的发现 |
| allthingsmuse「Canada's Biggest Banks Block AI Agents Like Muse From Customer Accounts」（Icarus，2026-11-02） | 收：媒体类，加拿大五大银行封堵的单篇首报；RBC 备忘录细节（Kazmi 与 Nielsen 署名、「不可接受的客户风险」、发言人证实）与各家表态；发表日期在窗口外，本轮经 blocking guide 内链发现 |
| allthingsmuse「Most Big Retailers Block AI Agents Without Meaning to, Audit Finds」（Icarus，2026-11-02） | 收：媒体类，CNBC 11 月 1 日报道的转述（basedOn 填 CNBC）；Billions Network 审计的完整数字与方法限定、JPMorgan 向 Plaid 收费、Warner 与 Sanders 的立法呼吁；发表日期在窗口外，本轮经 blocking guide 内链发现 |
| allthingsmuse「What Are Muse Spaces?」（Icarus，2026-11-06） | 不收：与已收的 Spaces 详解同主题、内容基本重合（官方公告与演示复述），FAQ 无新增信息 |
| allthingsmuse「What to Actually Do With Your Muse Email Once It's Live」（Professor Muse，2026-11-07） | 不收：与已收的设置指南同主题的用法建议，示例为虚构场景（Sam 装修厨房），无实测记录 |
| allthingsmuse「Muse for People Ops」（Professor Muse，2026-11-08）、「Muse for Creators and Podcasters」（2026-11-07） | 不收：提示词模板式用法课（Academy 系列），无真实执行记录，占位提示词与假设场景为主 |
| allthingsmuse「Building a Media Brand with Muse: Issue #6」（Icarus，2026-11-06） | 不收：站点自身运营周记，与 Muse 产品本身关系弱；提到的新闻均已收或另有来源 |
| 掘金「我让 AI 智能体替我干活的 30 个高频用法」（2026-10-27） | 不收：以推广邀请码为目的的用法清单，无可核查的实测过程与结果；所列功能多为官方已知功能的改写，部分说法（如 Muse Home Link 智能家居）无法核实 |
| Zacks 财报稿、etvbharat / pondero.ai / kompozy.io / asumetech 的 Spaces 与语音稿、mundoia.com.ar 特化模型稿、secnews.co.uk 赏金稿、datastudios.org Spaces 稿、storyboard18 Spaces 稿、toolscout-e2i.pages.dev 三公告汇总、trueseeker.com 语音核查页、global1.news 墨西哥上线稿（2026-11-06/07/08） | 不收：均为已收官方公告的复述或同一事件的二手报道，无新信息；global1.news 为 AI 辅助撰写的墨西哥新闻日报转述 |
| sumus.im「OpenAI Dots vs Meta Muse vs Grok Bot」（2026-11-04） | 不收：厂商自家产品对比页，内容据官方资料整理，无实测；Sumus 本身为团队向产品，列入候选产品等 Sky 决定 |
| metaflow.life「Dots vs Muse vs Grok Bot for Marketing」、openaimaster.com「Muse AI vs ChatGPT」（2026-11-07） | 不收：营销场景对比与案头整理，无实测，内容据官方资料；openaimaster 作者自承非实测、无 Muse 账号 |
| shipwithmuse.live「Meta Muse Email Triage」（约 9 月 27 日） | 不收：Connect 时期的连接器指南，邮件分诊内容已被帮助文档覆盖；Muse Mail 部分写于上线前 |
| deadsimple.email、agentmail.to、emailbump.com 的第三方 agent 邮箱指南（9 月） | 不收：第三方服务的自家产品指南，写于原生 Muse Mail 上线前；原生上线现由 allthingsmuse 覆盖 |
| allthingsmuse「Expedia Says Its Muse Integration Is Set to Go Live in the US」（2026-11-05） | 不收：与已收 PYMNTS 11-04 稿同一事件的转述；电话会实录称集成在电话会期间上线 |
| 研究博客新帖「Accelerating Scientific Research in Health Data Science with Muse Models」（10-28）、「Addressing Third-Party Testing Misconfiguration: Muse Spark 1.1」、「Introducing Muse Voice Transcribe」 | 不收：模型资料，与 Muse 产品无直接关联，按模型资料收录原则不收 |
| aiagentslibrary「Meta Muse Charm: Availability and Release」（2026-10-31） | 不收：Charm 未发售的状态整理页，无一手内容；其中「Meta 未公布价格与发售日」一点已由多方证实 |
| 新浪财经 9 月 11 日扎克伯格专访转述 | 不收：窗口外，Heath 专访原文已收 |
| dev.to「Meta's Muse Charm is a shell — the AI companion moat is the loop」（2026-11-01） | 不收：对 Hollister 一文的观点评论，无新事实 |
| hamidun.com、mylistingo.com、newsy-today.com、printingpressai.com、apexnews.com 等 Hollister 一文的转述（2026-10-31/11-01） | 不收：The Verge 原文已收的转述 |
| allthingsmuse「Threads Is Working on an In-App Muse Assistant, Researcher Reports」（Icarus，2026-11-08） | 收：媒体类，Jane Manchun Wong 在 X 上发布 Threads 内置 Muse 助手的开发线索（附界面截图），RuntimeWire 同日亦有报道；功能未发布、Meta 未宣布，文中已注明；已收资料中尚无 Threads 条目 |
| allthingsmuse「Muse Avatars Can Now Dance, and You Can Share the Clip to Instagram and WhatsApp」（Icarus，2026-11-08） | 收：媒体类，Alexandr Wang 在 X 上宣布头像跳舞与分享功能已上线；含完整操作流程、五段演示舞蹈曲目与分享渠道；头像分享选项 10 月下旬现身网页端的前情见同轮回填的 10-25 一篇 |
| allthingsmuse「Muse Avatar Sharing Surfaces in Web App, but It Is Not Live Yet」（Icarus，2026-10-25） | 收：媒体类，TestingCatalog 首报网页端未发布的头像 Share 选项（动态预览、可复制链接、四种预览状态）；发表日期在窗口外，本轮经 11-08 跳舞一文内链发现，属首报回填；该功能现已随跳舞流程上线 |
| RuntimeWire「Threads Muse assistant」同日报道（2026-11-08） | 不收：与已收 allthingsmuse 同事件、同为 Wong 的 X 帖的报道，不另收 |
| ppc.land 语音稿（2026-11-08 前后） | 不收：只复述官方 11-05 语音公告，无新信息 |
| blog.toolsnetwork.ai 语音稿（2026-11-05） | 不收：AI 生成的新闻简报，复述官方 11-05 语音公告，无新信息 |
| nieuws.llmnet.nl 特化模型稿（Ivo Donker，2026-11-08） | 不收：复述官方 11-06 研究博客，无新信息；文末注明由 Claude 撰写、据来源核对 |
| freshsynapse.com 特化模型稿（2026-11-07） | 不收：复述官方 11-06 研究博客，无实测 |
| agenticcommons.xyz 特化模型繁体稿（2026-11-08） | 不收：复述官方 11-06 研究博客的繁体中文解说，无新信息 |
| ventureatlas.org「Meta adds Spaces and specialized models to Muse」（2026-11-06） | 不收：自承为 AI 辅助汇编的二手汇总，非原创报道 |
| sofarbot.com 语音稿（2026-11-08） | 不收：AI 新闻站复述官方 11-05 语音公告，无新信息 |
| yayafa.com Unite.AI 特化模型日文稿（2026-11-07） | 不收：Unite.AI 复述稿的日文转述 |
| TechSifted「Meta Muse Review 2026」（2026-11-03） | 不收：案头整理式评测，打分与优缺点均据官方资料与财报电话会，无实测、无新事实；Wonder 消费者档情况已由官方 11-06 博客覆盖 |
| AIToolsReview「Meta Muse Agent Review: Secure VM, Sentinel, Pricing」（首发 2026-09-11，更新 10-13） | 不收：窗口外；案头整理、无实测；部分说法已过时（称仅限美国、无国际上线日期）或无法核实（称免费档需绑卡激活、Spark 1.3 顶级推理模式被扣留） |
| The Times「Meta preparing to launch Muse AI assistant in UK」（2026-11-09） | 已收（2026-11-09）：媒体，英国数周内上线首报，零售商合作、高管赴英、1100 万用户、免费+订阅与交易抽佣、CMA 与 ICO 表态；★（新地区上线、欧洲首站）。Retail Gazette 同日报道未另收；The Times 原站对直接下载返回机器人验证页、Wayback 无快照，正文经页面文本抓取取得并与检索索引摘录核对 |
| allthingsmuse「Cloudflare Proposes New Identity Rules for AI Agents, Naming Muse as the Leading Example」（Icarus，2026-11-09） | 已收（2026-11-09）：媒体，Cloudflare 11-05 立场文件，Muse 为主要例证；含 Web Bot Auth、MOLE、Trusted Agent Delegation 提议与 HUMAN 72%、DataDome 33%、Fingerprint、Web Bot Auth 签名等新信息 |
| dev.to「Meta Brings Muse Wonder's Memory and Focus to Everyone」（tng_thnhnhn，2026-11-09） | 已收（2026-11-09）：社区，对 11-06 特化模型推送的独立解读与批评（区分 Wonder 本身与特化版本，指出四项数字无基线、无方法、无模型身份） |
| allthingsmuse「Fingerprint Says It Can Now Spot Muse Traffic That Doesn't Identify Itself」（Icarus，2026-11-06） | 已收（2026-11-09）：媒体，Fingerprint 11-05 公告，可识别未表明身份的 Muse 流量，曾在某大银行登录流程中发现 Muse 活动；与 Web Bot Auth 签名测试一文互为限定 |
| allthingsmuse「Meta Is Quietly Signing Some Muse Web Requests, DataDome Finds」（Icarus，2026-10-31） | 已收回填（2026-11-09）：媒体，DataDome 发现 Meta 自 10-12 前后用 Web Bot Auth 签署部分 Muse 请求；发表日在窗口外，本轮经 Cloudflare 一文内链发现 |
| allthingsmuse「Muse Generated 29 Million Requests in 12 Days, DataDome Finds」（Icarus，2026-10-15） | 已收回填（2026-11-09）：媒体，DataDome Q3 报告，29.1M 请求、33%、99.3% 云来源、8.9% 敏感流程与日增长 4.4 倍；发表日在窗口外，本轮经 Web Bot Auth 一文内链发现 |
| allthingsmuse「The RealReal Tightens Bot Defenses After Muse Holds Its Listings Out of Reach」（Icarus，2026-10-30） | 已收回填（2026-11-09）：媒体，The Verge 实测 Muse 循环占用 20 分钟购物车保留，The RealReal 收紧防御（发现开放、交易收紧的折中处理）；发表日在窗口外，本轮经 Web Bot Auth 一文内链发现 |
| allthingsmuse「Muse for Event Planners」（2026-11-09） | 不收：Academy 提示词模板式用法课，无真实执行记录（与 People Ops、Creators 同判） |
| Pivot News 英国上线稿（Carlos Mendez，2026-11-09） | 不收：Retail Gazette 的二手转述，无新信息 |
| evermx.com「Meta Expands Muse Agent With Video Chat, Glasses, Charm」（更新 2026-11-09） | 不收：9 月 23 日 Connect 内容的回顾，无新信息 |
| crosswalk.to「Meta Muse: what it is, and how to connect it to other agents」（更新 2026-11-04） | 不收：agent 目录页，无一手内容；其中「Wonder 即将进入 Muse」与 11-06 特化模型博客不符 |
| postfa.st 社媒经理指南（2026-11-02 前后） | 不收：案头整理，未实测，部分说法已过时（称仅美加） |
| surff.io、breakorbit.ai、aidedex.com、aiwiz.uk、mausbot.com 英国可用性指南（9–10 月） | 不收：案头整理，均写于英国上线消息之前，现已过时 |
| IT之家/搜狐语音稿（2026-11-06）、IT之家特化模型稿（2026-11-07）、gihyo.jp、life-topics.jp、1ccf.com（2026-11-07） | 不收：只复述官方 11-05/11-06 两篇公告，无新信息 |
| etvbharat、pondero.ai、trueseeker.com 语音/Spaces 稿（2026-11-06/07） | 不收：复述官方 11-05/11-06 公告，无新信息（与表中已有同类行同判） |
| The Hindu「Meta sets India pricing for Muse AI agent ahead of launch」（Aroon Deep，2026-11-09） | 收：媒体类，印度订阅价首报（Power ₹1,799、Maximum ₹8,999），Meta 未回应询价；印度用户现处等候名单、经 VPN 注册与代付受限等当地准入细节；★（新地区定价，价格为 The Hindu 的发现、未经 Meta 证实） |
| MacRumors「Meta's Muse AI Agent Comes to Apple Watch」（Juli Clover，2026-11-09） | 收：媒体类，iOS 15.0 上线 Apple Watch 首报（发消息、听写、通话、表盘复杂功能）；★（新平台） |
| allthingsmuse「Muse Comes to Apple Watch and Wear OS」（Icarus，2026-11-09） | 收：媒体类，补 Wear OS 同步上线（Wang 的 X 帖）、15.0 版发布说明原文与订票截图；★（与 MacRumors 同一事件的新平台事实） |
| allthingsmuse「Muse Drove 40% of the Agentic Traffic One Security Firm Saw in September」（Icarus，2026-11-05） | 收回填：媒体类，Advertising Week 小组讨论，HUMAN 称 9 月 Muse 占其观测智能体流量的 40%，另有 209% 环比增长、62% 流向零售与旅游、结账更快与 DoorDash 咖啡实例 |
| allthingsmuse「Muse Held the No. 1 Spot on the US App Store for 32 Straight Days」（Icarus，2026-11-05） | 收回填：媒体类，GameQuant 日排名数据（9-18 至 10-19 连冠 32 天、评分与下载量估计）；GameQuant 的 Medium 原文直接下载失败、Wayback 无快照，basedOn 填 GameQuant |
| allthingsmuse「Meta Pulled a Muse Ad Promising to Show Who Unfollowed You on Instagram」（Icarus，2026-11-05） | 收回填：媒体类，据 Business Insider 2026-10-29 报道，Meta 撤下承诺可查 Instagram 取消关注者的广告，发言人证实已下架；BI 原文付费墙未读，basedOn 填 BI，原文地址未核实 |
| allthingsmuse「AI Shopping Agents Are Growing Fast. Most Shoppers Still Aren't Sold.」（Icarus，2026-11-05） | 收回填：媒体类，据 Barron's 报道，UBS 信任调查（17% 认为好主意、43% 认为不是）、Bain 5000 亿美元预测与推荐不透明等机制；Barron's 原文返回 401、Wayback 无快照，basedOn 填 Barron's |
| Muse Ember 研究博客（research.meta.ai，2026-11-09） | 不收：模型发布，全文未提及 Muse 产品（仅 Muse Code 与 Meta Model API 上线，`muse-ember-1.0`）；与 Spark 1.1/1.3 同判 |
| TechCrunch、Unite.AI、SiliconANGLE、AlphaSignal、CellCog、Interesting Engineering、cryptobriefing 的 Ember 稿（2026-11-09/10） | 不收：模型发布的媒体转述；Ember 本身不收 |
| allthingsmuse「Meta Releases Muse Ember」「Muse Ember, Wonder, and Spark 1.3 Arrive on Google Cloud」（2026-11-09） | 不收：模型发布与模型上云，均无 Muse 产品关联 |
| allthingsmuse「Muse to Launch in the UK Within Weeks」（2026-11-09）、bmmagazine、Pivot News 英国上线稿（2026-11-09） | 不收：已收 The Times 英国首报的转述，无新信息 |
| AppleInsider、world-today-journal.com、thedailytechfeed.com 的 Apple Watch 稿（2026-11-09/10） | 不收：与已收 MacRumors、allthingsmuse 同事件的转述（AppleInsider 兼带不建议安装的评论） |
| tryagentsonic.com「Meta Muse on Apple Watch or Galaxy Watch」（2026-09-27） | 不收：写于手表上线前，称无手表应用，已过时 |
| ppc.land Cloudflare 综述、unite.ai 语音稿、olly.social、CoAI、etvbharat、Sohu IT之家语音稿、blog.toolsnetwork.ai、pondero.ai（2026-11-05/08） | 不收：只复述官方 11-05/11-06 公告，无新信息 |
| IT之家/网易号、rollout.sagus.io 的 Muse Ember 中文与日文稿（2026-11-09/10） | 不收：模型发布的转述；Ember 本身不收 |
| drchaos.com「Meta Muse Wonder Review」（2026-11-05 前后） | 不收：Wonder 模型评测，与 Muse 产品无直接关联 |
| museexplained.com「Muse Voice is live」指南、agentcomparison.net 权限与安全整理（2026-11-06/07） | 不收：官方语音公告与帮助文档的整理，无实测、无新信息 |
| aitoolsreview.co.uk Spark 1.2 与 Glimmer 评测（2026-11 月） | 不收：模型与 Muse Code 内容，不在收录范围 |
| allthingsmuse Academy 系列新增：个人理财、招聘、求职（10 月底至 11 月初） | 不收：提示词模板式用法课，无真实执行记录（与 People Ops、Creators、Event Planners 同判） |
| allthingsmuse「Muse vs Meta AI」（2026-10-21） | 不收：产品对照解说，部分说法已过时（称仅美加），且在窗口外 |
| allthingsmuse「Agentic Commerce, Explained: How Muse Checks Out With Shop Pay」（2026-10-21） | 不收：购物结账解说，作者自购实例只有一段，其余为已收官方资料的整理；发表日在窗口外 |
| 微博 Sensor Tower 下载/留存帖（2026-10-21） | 不收：社交媒体单帖转述；下载量已有 FoxData 报道覆盖，留存数据无一手出处；且在窗口外 |
| OpenReplay「Meta Muse 初探」（2026-11-07，中英文两版） | 不收：复述官方文档的解说，核心内容已被已收官方安全文章与 iFynx Secure VM 分析覆盖，无实测与新信息；与已判不收的 analyticsmadesimple、squad.so 同类 |
| mautoblog「Meta Muse: the agent that books, pays and writes for you. Just not in Europe」（2026-11-07） | 不收：观点评论，作者自承未找到官方原因、GDPR 与 AI 法案只是推断；无实测、无新事实 |
| Zapier「Meta Muse AI agent: What It Is and How to Use It」（2026-09-30） | 不收：连接器厂商的入门指南，复述官方资料，无实测；与 analyticsmadesimple 同判 |
| shipwithmuse.live「What Is the Meta Muse Secure VM? Sentinel, Egress, Risks」（2026-09-24） | 不收：官方安全文章的整理加个别用户传闻，内容与已收官方安全文章及 iFynx 分析基本重合 |
| metamuseai.site「How Muse Works: Secure VM, Sentinel and Approvals」 | 不收：不知名站点、无署名，内容为官方资料整理，仅有的“实测”为一次按 Deny 的简单测试 |
| tech.news18a.com「Muse与Dot实测，洋Agent逛中国互联网」（2026-10-19，更新 11-10） | 不收：无署名、未具名测试者，无法核实测试过程与原始来源；图片走网易 CDN，疑为转载拼贴 |
| jxxy.net「Meta Muse 带娃 Agent 深度实测」（2026-10-29） | 不收：How I AI Claire Vo 一期节目的二手转述，该节目已收 industry 条目 |
| ai-indeed.com「Muse是什么软件？三个同名产品辨析与功能指南」（2026-10-22） | 不收：入门辨析，部分说法已过时（称仅美加） |
| StockWe 花旗研报转述「Meta最新推出的Muse Wonder系列AI应用产品」（2026-10-13） | 不收：Wonder 模型与股票分析，模型资料按收录原则不收 |
| aiec.fun「Meta最新AI代理Muse拆解，及它对使用Openclaw的启发」（约 2026-09-24） | 不收：个人博客长文，时间线有硬伤（如称 Muse Spark 发布于 2026-04-08），内容与已收 iFynx 分析重合 |
| allthingsmuse「Muse India Pricing Surfaces」（2026-11-10） | 不收：已收 The Hindu 印度定价首报的转述，无新信息 |
| allthingsmuse「Muse for Nonprofits and Fundraising」（2026-11-10）、「What to Build with Muse Spaces: 12 Ideas」（2026-11-07） | 不收：Academy 提示词模板式用法课与点子清单，无真实执行记录（与 People Ops、Creators、Event Planners 同判） |
| etvbharat 两篇（2026-11-10 AI 汇总、2026-11-07 Spaces 稿）、zeniteq 与 madrobot 的 Ember 稿（2026-11-09/10）、pondero.ai 语音稿、aiagentswatch 价格聚合页 | 不收：复述官方公告或模型发布转述，无新信息；Ember 按模型资料收录原则不收 |
| Skift 两篇（Expedia 接入 11-09、温德姆开放库存 10-22） | 收为「节选」：Skift Pro 付费墙截断，Wayback 无快照；缺失处已在原文标出 |
| WIRED「Muse 本可颠覆各行各业，但目前还没有」（2026-10-31） | 收为「转载全文」：WIRED 原文付费墙不可读，改用 DNYUZ 全文转载；Technologist Mag 转载缺 5 段，未采用；★（商家侧核查对照财报口径） |
| allthingsmuse「Coached by Muse: An 80-Point Goodbye」（2026-11-10） | 不收：幻想足球日记，无可核查的 Muse 执行记录（提示词/输出未展示） |
| allthingsmuse「Muse for Travel Pros」（2026-11-11） | 不收：Academy 提示词模板课，虚构客户（Alvarez 一家），无真实执行记录 |
| allthingsmuse 日本合作伙伴篇（2026-10-24） | 不收：合作为计划未上线，状态已由官方 10-23 日本上线页覆盖 |
| Medium「Is ShopBack available in Muse?」（Ronald，2026-11-10） | 不收：单用户未核实说法，称 ShopBack 连接器已在新加坡上线 |
| Mac Messages 同步事件（Inc. 专栏 Jason Aten，2026-09；187,462 行数据；Meta 否认；苹果 10-02 收紧 Full Disk Access） | 已收 museexplained 详解（2026-11-13）：Inc. 专栏原文仍未直接读到，TechCrunch 争议报道未另收；详解含 Singleton 纠正、静态拆解与后续同类投诉 |
| Mercari 连接器（museexplained 10-31） | 不收：2026-11-12 是 Mercari 财报日，不是连接器上线日；Meta 与 Mercari 未给连接器日期 |
| Ember 模型报道（madrobot、zeniteq、orcarouter Google Cloud 篇、dev.to 两篇、museexplained Ember 评分篇，11-09/10） | 不收：模型发布，无 Muse 产品关联，按模型资料收录原则不收 |
| Apple Watch 转述稿（aiweekly、pondero、nakoda、androidpure、aiaffairs、AppleInsider、world-today-journal、thedailytechfeed、ai-club.cn、搜狐/IT之家） | 不收：与已收 MacRumors、allthingsmuse、TechCrunch 同一事件，无新信息 |
| Zacks Q3 财报稿 | 不收：2026-11-04 已决定不收（用户决定） |
| explainx.ai Spaces「67% 宣称核查」 | 不收：2026-11-06 已判断不收 |
| ai.advalorem.io Muse 中小企业 playbook（2026-11-04） | 不收：播客配套文，无超出官方的新事实 |
| Tuya「Tuya Cloud Devices」开源 Skill（PR Newswire，2026-11-12） | 收：社区类，新闻稿全文；首个大型智能家居平台为 Muse 发布的 Gadgets Skill，API 密钥 + Thing Model 云端接入与安全边界；本轮核查 GitHub：PR #61 已于 11-10 合并进 Meta 的 muse-gadget-sdk 仓库 |
| allthingsmuse「Tuya Releases an Open-Source Skill That Lets Muse Control Smart Home Devices」（2026-11-12） | 不收：已收 PR Newswire 原文的转述；其引述 Unite.AI 的“PR #61 仍在审核”一说已过时（本轮核查：11-10 已合并） |
| Unite.AI「Tuya Connects Meta's Muse to Smart Home Devices Through Cloud APIs」（2026-11-12） | 不收：与已收 PR 新闻稿同一事件的转述；“PR #61 仍在审核”与 GitHub 记录不符 |
| allthingsmuse「Expedia Connector Is Live on Muse」（2026-11-10） | 不收：与已收 Skift 11-09 节选同一事件的转述 |
| allthingsmuse「Muse for Writers and Editors」（2026-11-12） | 不收：Academy 提示词模板式用法课，无真实执行记录 |
| museexplained「Muse Voice is live」指南（2026-11-06/07） | 不收：与已收官方 11-05 语音稿及 TechCrunch/The Verge 报道同一内容的操作整理，无一手实测任务；其“未说明事项”核对（无定价、无档位、无时长上限）记入本条；该站称 11-13 复查语音的眼镜端与非美上线 |
| museexplained「Muse Spaces Is Live」指南（2026-11-07） | 不收：与已收官方 11-06 Spaces 稿同一内容的整理，无一手实测；该站称 11-13 复查分享、数量上限与删除/数据问题 |
| museexplained「Expedia Is Live in Muse」（2026-11-09） | 不收：与已收 Skift 同一事件的二手整理；该站称 11-17 复查官方确认、第二家实测与机票上线 |
| 手表上线转述稿（igeeksblog、dataist.ai、techbriefly、business-standard、shorty-news、aiaffairs、nakoda、skimwire、pondero、relvehq、mymondayai，2026-11-10/11/12） | 不收：与已收 MacRumors、allthingsmuse、TechCrunch 同一事件，无新信息 |
| Medium「Your Personal AI Agents Want the Job」（Thomas E Doherty，2026-11-11） | 不收：多产品案头对照，无实测；Muse 可用地区写成仅美加，已过时 |
| Medium「Get 1 Billion Free Tokens on Meta Muse AI」（Noah Bourland，2026-11-10） | 不收：邀请码推广 |
| Medium「Meta Muse for Small Business」（2026-11-10） | 不收：官方资料整理，无实测 |
| rftuv.ai「Meta Muse Ember: AI Agents at a Third the Cost」（2026-11-10） | 不收：模型发布的转述；Ember 本身不收 |
| dev.to「What an LLM call actually costs in November 2026」（synap402，2026-11-11） | 不收：模型 API 价格，与 Muse 产品无直接关联 |
| IT之家语音稿（2026-11-06）、okyn、haiai123、himiao.ai 特化模型稿、pmer.cn 实战指南 | 不收：复述官方 11-05/11-06 两篇公告或官方资料整理，无新信息 |
| 老张「Muse Wonder Pricing and Subscription」（2026-11-06） | 不收：模型定价整理；其中“Power 档用户反映已切 Wonder”一说与待 Sky 决定的模型切换事实相关，不另行记录 |
| Muse Charm 现状指南（museexplained、aiagentslibrary、thedripwire、idevice、builtwithmuse 等） | 不收：均称 Meta 仍无价格与确切发售日，12 月目标未变，无新信息 |
| 英国/印度可用性指南（museaicodes、aidedex、proxycove、mausbot、aiagentslibrary，11 月） | 不收：案头整理，部分已过时（漏墨西哥上线）；英印均无新上线消息 |
| 字节跳动个人智能体（Bloomberg 2026-11-11：数周内推出，据称内部代号 Spell） | 候选产品：未命名、未确认是否出海、字节跳动未回应置评；等 Sky 决定是否纳入跟踪 |
| Mercari 2026-11-12 财报（FY2027.6 Q1，日本时间 15:30 发布） | 本轮检索未见财报提及 Muse 连接器上线，连接器仍无日期；museexplained 10-31 追踪页本身不另收 |
| TechCrunch「Muse can now place calls to US businesses — if you pay」（Sarah Perez，2026-11-12） | 收：媒体类，电话代打向美国付费用户开放首报；★（重大功能上线：主动任务能力升级）；订阅档位与 token 额度（$20/500M、$100/3B）为本轮唯一出处；另记 Muse Mail 将向免费档开放 |
| Engadget「Meta's Muse can now make calls on your behalf (if you have a paid subscription)」（Karissa Bell，2026-11-12） | 收：媒体类，同事件；补充 Muse 致电时说明是代人打来并正在录音、但不总明说自己是 AI，及 Schlicht 的 Volvo 经销商通话复现（等 15 分钟） |
| allthingsmuse「Muse Outbound Calling Is Now Available to Paid Subscribers in the US」（Icarus，2026-11-12） | 收：媒体类，同事件；补充测试时间线（8 月内测、9 月 16 日 beta 扩大至主动申请通知的用户、现已结束测试） |
| allthingsmuse「Travel Industry Watches Muse Closely as Marriott Sees Site Traffic and Hilton Eyes Direct Bookings」（Icarus，2026-10-31） | 收：媒体类，回填；转述 Travel Weekly 10-31 报道，basedOn 填 Travel Weekly（原文地址未在页面链接中找到）；万豪称 Muse 已出现在其平台（Drew Pinto，10-15 Truist 电话会）、希尔顿 CEO 在 Q3 电话会（10-27）看好智能体直销、Phocuswright 37%/38% 数据 |
| allthingsmuse「Muse Now Ranks Above ChatGPT on the iPhone Free Chart in All Four of Its Markets」（Icarus，2026-10-28） | 收：媒体类，回填；Appfigures 四市场榜单（日本/加拿大/新加坡第 1、美国第 3）；date 取页面显示 10 月 28 日，元数据为 2026-10-29T04:15:00Z |
| allthingsmuse「AMD's EPYC Chips Power Muse as AMD Deepens Its Meta Partnership and Invests $1 Billion」（Icarus，2026-10-28） | 收：媒体类，回填；EPYC 为 Muse 专属计算环境提供动力、首批 Helios 机架系统已在 Meta 安装测试、10 亿美元投资、代号 Verano 的下一代处理器 |
| allthingsmuse「NVIDIA Invests $3 Billion in Meta as the Two Companies Deepen Their Muse Partnership」（Icarus，2026-10-27） | 收：媒体类，回填；Muse 运行在 NVIDIA 基础设施上、Prometheus 超级集群（俄亥俄州新奥尔巴尼）用 NVIDIA GPU 训练 Muse 模型、扩大 Vera Rubin 部署、OpenShell/Sentry 仅在考虑中未承诺、30 亿美元投资 |
| TechCrunch「Rival AI agents, Instinct and Meta's Muse, both add the ability to make calls」（Ivan Mehta，2026-09-17） | 收 industry 媒体类，回填；电话代打测试阶段首报（Instinct Concierge 与 Muse 同日上线，Muse 先向主动要求打电话的用户开放）；经 11-12 TechCrunch 上线报道内链发现 |
| allthingsmuse「Shop Pay Now Checks Out Inside Muse, Including at Stores Outside Shopify」（Icarus，2026-10-31） | 收 industry 媒体类，回填；Shopify Fall '26 版把 Shop Pay 结账扩展到非 Shopify 商店，卡组织 token 支付（Visa/Mastercard/Discover，Amex 即将推出），首批四智能体为 Muse、Claude Duet、Grok Bot、Instinct，另有 Shop.md 技能；date 取页面显示 10 月 31 日，元数据为 2026-11-01T00:19:00Z |
| allthingsmuse「Shopify Partners With Meta's Muse to Enable Shop Pay Checkout on All Stores」（Icarus，2026-09-29） | 不收：9 月 21 日 Lütke 宣布的合作，核心事实已被 Connect 官方页覆盖；新增内容仅为股价反应（+7.3%）等市场花絮 |
| allthingsmuse「Conductor Will Keep Developing Inside Meta, Reversing Its Wind-Down」（2026-11-12） | 不收：编码智能体方向，属 Muse Code（与 11-04 收购稿同判） |
| startupfortune、finance.biggo.com、emergent.sh、gagadget、mezha.net、ua.news、dailyaibrief、standardtopic、techweekly.co.za、thetechstreetnow、news.bpdata、scoopfeeds 的电话代打稿（2026-11-12/13） | 不收：与已收 TechCrunch、Engadget 同事件的转述，无新信息；其中 startupfortune 对“是否可能转接真人客服”一点的存疑，11-12 两篇首报均未提及，仍悬而未决 |
| Business Standard 手表稿（2026-11-12）、aidailypost 印度定价稿（2026-11-10，更新 11-12） | 不收：与已收 MacRumors、allthingsmuse、The Hindu 同事件的转述，无新信息 |
| tech-insider.org「Meta Muse AI Agent: Free, $20 Power and $100 Maximum Tiers」（2026-09-09） | 不收：官方帮助页与公开资料的汇编指南，无一手实测与新信息 |
| BlockTempo 手表繁体稿（2026-11-10）、zglg.work、搜狐、凤凰网语音稿（2026-11-06） | 不收：与已收手表上线报道、官方 11-05 语音公告同一内容，无新信息 |
| allthingsmuse「Muse's Phone Call Beta Has the AI Agent Dialing US Businesses for You」（2026-10-05） | 已收（2026-11-13）：电话代打 beta 阶段的本站首报，9 月 16 日扩大测试、8 月内部测试、真人代打撤回 |
| makeuseof、powerads.group、gadgets360、dexerto、coinstats、techmymoney、cryptobriefing、the-decoder.com、techbriefly 的电话代打上线稿（2026-11-12/13） | 不收：与已收 TechCrunch、Engadget、allthingsmuse 同事件的转述，无新信息 |
| Unite.AI「Sierra Releases Poppy 1.0 With Shopify and Meta Muse Support」（2026-11-13） | 不收：Sierra 1.0 公告的转述；其中「规范与工具包标注为 draft 1.0」一点未另收 |
| devopsness.com「Personal Agent Protocol Explained」（约 2026-10-31） | 不收：草案阶段的解说，已过时；内容已被 Substack 深挖文覆盖 |
| crosswalk.to「Does Muse support Personal Agent Protocol (Poppy)?」（更新 2026-11-04） | 不收：agent 目录页，称「截至 10-18 无个人智能体上线协议」，已被 11-13 上线事实推翻 |
| allthingsmuse「Muse for Students」（2026-11-13） | 不收：Academy 提示词模板式用法课，无真实执行记录（与 People Ops、Creators 同判） |
| guijiagi.com「Meta Muse 上手表后的免费体验路径」（2026-11-12） | 不收：手表上线指南，称 11 月 11 日登陆（实际为 11 月 9/10 日），说法不准、无实测 |
| himiao.ai「Muse 有了自己的邮箱：@muse.ai 向美加付费用户开放」（2026-11-12） | 不收：已收 Muse Mail 报道的转述，无新信息 |
| ai-club.cn 手表稿（2026-11-11）与特化模型稿（2026-11-07） | 不收：TechCrunch 手表报道的编译与官方 11-06 研究博客的转述，无新信息 |
| ai-bio.cn、dian8dian.com 的 Muse Ember 稿（2026-11-10/11） | 不收：模型发布，Ember 本身不收 |
| aissignalhub.me 转 钛媒体「Personal AI 开战：Meta Muse 与蚂蚁灵光 2.0」（2026-11-12） | 不收：Muse 部分事实过时（称仅美加，漏日本/新加坡/墨西哥上线）；其中灵光 2.0 首周数据（2000 万用户）为灵光产品线索，不属本轮 |
| mausbot、museaicodes、aiagentslibrary、aidedex、heyhermes 的英国/印度可用性指南（11 月） | 不收：案头整理，均称英印无上线消息、无新信息，部分已过时（漏墨西哥上线） |
| OpenReplay「A First Look at Meta Muse」英文版 | 不收：与已判不收的中文版「Meta Muse 初探」同一篇，复述官方文档，无实测 |
| orcarouter.ai「Muse Agent Explained」（约 2026-09-29） | 不收：官方资料解说，无实测；窗口外 |
| cheers.tech「What Can Meta Muse Do for Home Service Businesses?」（2026-11-01） | 不收：面向家政商家的汇编指南，据官方与媒体资料整理，无一手实测 |
| bland.ai「Can Muse Make Phone Calls? Now It Can With Its Own Number」（2026-10 左右） | 不收：据 nullbot 新闻室转述的汇编，称功能仍限 beta，已过时（11-12 已转正式功能） |
| agentstacklist 电话代打页（2026-11-12） | 不收：聚合页，无一手内容 |
| winzheng.com「Meta disputes claim that Muse read a user's private messages」（2026-10-01，更新 11-14） | 不收：Inc. 事件的二手转述，无新信息；事件本身由 museexplained 详解覆盖 |
| vibegraveyard.ai 两篇（Mac Messages 同步、人类代打测试，2026-10-26） | 不收：事件摘要站，对 Inc. 事件与 404 Media 人类代打报道的二次整理；一手报道已收或由 museexplained 覆盖 |
| tech-insider.org「Meta Denies Muse AI Read 187K Messages」（2026-10-02） | 不收：Inc. 事件的二手整理，无新信息 |
| manifold.security Mac Messages 事件页（更新 2026-10-19） | 不收：事件台账式整理，称 Inc. 专栏未能打开；事件本身由 museexplained 详解覆盖 |
| tipranks Stamos 稿（2026-11-06） | 不收：与已收 Moneywise 同事件的转述，无新信息 |
| allthingsmuse「Building with Muse: 10 real Muse workflows from Peter Yang」（2026-10-14） | 已收（2026-11-13）：社区类，10 个真实工作流的文字 walkthrough 回填；Xfinity 电话实测有逐字引语，AT&T 与 Xfinity 两段有具体金额；视频以占位行保存 |

| allthingsmuse「Muse Is Now in Chrome: Meta Quietly Publishes a Browser Extension」（Icarus，2026-11-13） | 收：媒体类，Chrome 扩展悄悄上架的完整跟进报道，首报为 TestingCatalog；★（进入新平台：Chrome 侧边栏扩展，用用户自己的 Chrome 浏览） |
| allthingsmuse「Personal Agent Protocol Reaches Version 1.0, Live for All Muse Users and Every Shopify Store」（Icarus，2026-11-13） | 收：媒体类，Poppy 1.0 实施细节与首批落地（Mercury、Synchrony、土耳其航空），新增 60 家设计伙伴、总数超 100 家；官方 Sierra 稿与 muse.ai 博客稿已收 |
| museexplained「Japan's November 12 Check: Mercari and Ticket Pia in Muse Are Still Not Live, While Money Forward ME Is」（Marvin Jones，2026-11-13） | 收：社区类，按日期闭环的阴性核查；Mercari 11-12 财报材料未提 Muse，Money Forward ME 为唯一一手确认已上线的日本连接器，附只读限制与三项用途 |
| makeuseof、Digital Trends、gadgets360、powerads、aichatdaily、itmatterss、patrika71、Medium（christy.cs07）的电话代打上线稿（2026-11-13） | 不收：与已收 TechCrunch、Engadget、allthingsmuse 同事件的转述，无新信息；其中 gadgets360 称「限 Pixel 机主」一说与事实不符 |
| chenqiyuan.cn、nxrte.com、news.jp、pithwire、chosun、iphonemod、twaslnews 的电话代打稿（2026-11-13） | 不收：与已收 TechCrunch、Engadget 同事件的转述或编译，无新信息；chenqiyuan.cn 为 AI 情报聚合站 |
| zeniteq、aragonresearch 的 Ember 稿（2026-11-09/11） | 不收：模型发布，Ember 本身不收 |
| macobserver 手表稿（2026-11-10） | 不收：与已收 MacRumors、allthingsmuse、TechCrunch 同事件的转述，无新信息 |
| ai.advalorem.io「The 500 Million Muse」中小企业 playbook（2026-11-04） | 不收：播客配套文，无超出官方的新事实（与 11-12 轮次已判同类行同判） |
| odivend、pondero 语音稿（2026-11-06） | 不收：只复述官方 11-05 语音公告，无新信息 |
| undeniableprogress、icreat.ai、bitcomme 的 Poppy 1.0 稿（2026-11-13） | 不收：Sierra 发布稿的转述，其中 undeniableprogress 自标 AI 起草，无新信息 |
| descope「What Is Personal Agent Protocol」与「Joins Poppy as Design Partner」（2026-11-13） | 不收：厂商自家解说与设计伙伴公告；其中「支付、推送、附件仍为开放议题」一点记入本条 |
| monolithdesign、automationace、heybento、guidetoartificialintelligence、tryiro 的多产品横评（2026-11-03/05/09/10） | 不收：案头整理式横评，无一手实测；monolithdesign 已于 11-13 轮次判过；heybento 自承未做横向实测 |
| allthingsmuse「Muse for Students」（2026-11-13）、「Building a Media Brand with Muse: Issue #7」（2026-11-13） | 不收：Academy 提示词模板课与站点自身运营周记（与 People Ops、Creators 同判） |
| 英国上线转述稿 bmmagazine、thebusinesseconomic（2026-11-09） | 不收：已收 The Times 英国首报的转述，无新信息；本轮未见英国正式上线消息 |
| geekygoo「Meta's Muse can now make phone calls for you」（Amit Jalan，2026-11-14） | 不收：无实测的案头整理指南（作者明言未用过该功能），只复述 11-12 三篇首报，无新信息；与 Gemini Call for Me 的对照不含 Muse 新事实 |
| FourWeekMBA「Meta's Muse Now Calls Businesses for You, From $20 a Month」（2026-11-13） | 不收：与已收 TechCrunch、Engadget、allthingsmuse 同一事件的转述；新增仅自算的 token/美元比值，价格据帮助中心核对无误 |
| IT之家/凤凰网/新浪财经电话代打稿（2026-11-14） | 不收：TechCrunch 11-12 报道的转述，无新信息 |
| note.com 日文 Muse 指南（富永淳一，2026-11-14） | 不收：作者自承内容由 Muse 调查撰写、未全部核对，含事实错误（称仅 4 地、漏墨西哥上线） |
| museexplained「Meta's promise ledger, re-scored」（2026-11-03） | 不收：11 月 2 日状态汇总，关键结论（Wonder 未进应用等）已被 11-06 特化模型博客覆盖，已过时 |
| lapaasvoice「Meta Muse Spark 1.4 Leak」（2026-11-14） | 不收：模型泄露（RocksDB PR 15674 出现 muse-spark-1.4-internal），无 Muse 产品关联，按模型资料收录原则不收 |
| allthingsmuse「Muse for Home Life Admin」（2026-11-14） | 不收：Academy 提示词模板式用法课，无真实执行记录（与 People Ops、Creators 同判） |
| odivend 语音稿（2026-11-06 前后） | 不收：只复述官方 11-05 语音公告，无新信息 |
| powerads.group、ma-no.org、dealinnow.com 电话代打稿（2026-11-13） | 不收：与已收 TechCrunch、Engadget、allthingsmuse 同一事件的转述，无新信息 |
| zeniteq、mlq.ai、lapaasvoice、oossa、techbuzz、emergent、lenexa、wortins、europesays 等 eBay 转述稿（2026-11-10/11） | 不收：与已收 The Verge 原文同一事件的转述，无新信息；其中 aiseen.cloud 的 robots.txt 核对（meta-externalagent 被禁、搜索爬虫放行）未另收 |
| kju.ai 英国上线稿（2026-11-09） | 不收：11-09 报道的 AI 摘要转述；本轮未见英国正式上线消息 |
| dotsbot.co、winzheng.com 手表稿（2026-11-10/11） | 不收：与已收 MacRumors、allthingsmuse、TechCrunch 同一事件的转述或编译，无新信息 |
| blog.vinjo.co.in Gadgets SDK 稿（2026-10-17，11-14 转载） | 不收：窗口外；Gadgets SDK 已有官方文档与 Tuya 覆盖，无新信息 |
| etvbharat AI 汇总（2026-11-10） | 不收：汇总页，无一手内容；其中 ChatGPT Wallet 为 dots 线索，不属本轮 |
| The Verge eBay 封堵 Muse 报道（Mia Sato，2026-11-10，11-12 更新） | 已收（2026-11-14）：媒体类，一手报道 + 实测复现；原站禁止直接下载，改由浏览器保存页面 PDF 后转文本，标题发表时为「eBay appears to have shut the door on third-party AI agents」，11-12 更新后改为现标题 |
| allthingsmuse「Muse Accounted for 59% of Agentic Traffic One Security Firm Saw in October」（Icarus，2026-11-14） | 收：媒体类，HUMAN 十月报告首报（59%，9 月 40%）；首图与文内 Jolly 插画为装饰图，未收 |
| aihomebuilding「Muse Moved Onto Your Face」（Jake Kowalski，2026-11-09） | 收：社区类，眼镜端 beta 独立深度解析；作者未实测、10 月 13 日录音事件为单一样本未证实，摘要中已限定 |
| museexplained「Muse Is on Your Wrist」（Marvin Jones，2026-11-12） | 收：社区类，手表端核查台账；二手细节已标注未确认，11 月 19 日复查 |
| museexplained「Muse Can Now Call Businesses for You If You Pay」（Marvin Jones，2026-11-14） | 收：社区类，电话代打台账；印度 2027 年初窗口仅片段级，11 月 20 日复查 |
| Paul Walsh「Meta's spyware agent Muse is becoming an even bigger privacy threat」（Substack，2026-11-13） | 收：社区类，非用户隐私独立分析；新发现为作者 WhatsApp 中无法移除的 Muse 浮动头像与快捷入口，及非用户数据经他人连接账户暴露的论证；作者披露有开发 WhatsApp 替代品的商业利益，已在收录说明与摘要中注明 |
| aihomebuilding「Your Agent Has Its Own Computer. Here's Everything That Computer Can Reach.」（Catherine Chen，2026-11-05） | 收：社区类，Secure VM 攻击面独立分析（回填）；按 Meta 五道防线逐项核查公开记录，含 9-25 SEV-2 漏洞、KVM 紧急修复、赏金数据与 Robb 的“Allow Always”歧义 |
| iFynx Secure VM 解析旧页原文 11-10 更新 | 已更新旧页：标题改为现标题，文首新增 11 月 10 日更新说明与自首发以来的变化回顾段，无新增事实；translation 改回待翻译，待翻译 agent 补译新增部分；站内 Muse Ember 相关链接未收入 |
| smbtech.au「Meta Muse AI Agent Declared Privacy-Breaching Spyware」（2026-11-14） | 不收：已收 Walsh Substack 原文的转述，无新信息 |
| aiinsiders.net、dealinnow.com、jokingjoystick.com、businesscabal.com 电话代打稿（2026-11-13） | 不收：与已收 TechCrunch、Engadget、allthingsmuse 同事件的转述，无新信息 |
| etvbharat AI 汇总（2026-11-10） | 不收：汇总页，无一手内容；手表与 Ember 部分均为已收事件的转述 |
| odivend、pondero.ai 语音/手表稿（2026-11-06/11） | 不收：只复述官方 11-05 语音公告或已收手表报道，无新信息 |
| aiproducthub.cn、ai-club.cn、1ccf.com、aihot.news 手表/特化模型稿（2026-11-07/10/11） | 不收：TechCrunch 手表报道的编译或官方 11-06 研究博客的转述，无新信息 |
| himiao.ai 特化模型稿（2026-11-08） | 不收：官方 11-06 研究博客的转述，无新信息 |
| sohu.com/IT之家语音稿（2026-11-06） | 不收：只复述官方 11-05 语音公告，无新信息 |
| taskade.com「What Is Meta Muse? Full History, Timeline and Models (2026)」 | 不收：案头整理的时间线与模型对照，无一手实测；内容为已收官方资料的整理 |
| supercrzy.com「Meta Put Muse on Glasses. The Mic Has No Light.」（2026-10-24） | 不收：观点评论，无实测；且在窗口外 |
| alecmuffett.com Paul Walsh 采访转述（2026-11-10） | 不收：英国匿名立法话题，非 Muse 产品资料 |
| pasqualepillitteri.it、pentestlab.wiki Muse 脑电头带稿（2026-11-04/11） | 不收：同名产品（Interaxon Muse 头带），非 Meta Muse |
| maxy.tools「Muse Spark 1.4+」预测页 | 不收：模型发布时间预测市场，非资料 |
| artificialwatch.com Muse Ember 页 | 不收：模型发布与上云监测，Ember 本身不收 |
| aiagents.org.uk、museaicodes.com、builtwithmuse.com 英国可用性指南（2026-11-13/14） | 不收：案头整理，均称英国无上线消息、无新信息；本轮未见英国正式上线消息 |
| aihomebuilding「United Just Told Your AI Agent It Can't Book Your Flight」（Frank DeLuca，2026-11-13） | 收：社区类，首家美国航司以运输合同条款禁智能体订票的独立分析；直接读了 Rule 1 定义原文与 Trust Center 回答，六项任务逐项对照，另给达美与美航的不同立场及欧盟数字公平法案提案背景；Rule 6.J.6 与 Rule 5.H 引文来自二手报道（华尔街日报原文付费墙未读），已在收录说明中区分 |
| aihomebuilding「Describe It Once, and Muse Keeps It」（Elena Vasquez，2026-11-14） | 收：社区类，Spaces 独立深度解析；九个官方示例按所需权限与风险分三档，上线八天后的证据核查（分享未上线、无导出、无 API），并指出公告缺失权限说明 |
| museexplained「Muse Looks for Poppy First Now」（Marvin Jones，2026-11-14，JSON-LD 标 11-15） | 收：社区类，Poppy 1.0 落地核查台账；逐项核对 Sierra 与 Muse 两份 11-13 公告原文，区分“已上线”与“未来措辞”（Mercury／土耳其航空／Synchrony 三档、BYLT 与 Hertz 未来措辞），指出无应用内实证、无合作方自家公告；记录两份公告合作伙伴名单一处出入（Sierra 列 Instinct、Muse 列 Decagon） |
| aihomebuilding「I Handed Muse My Whole Ballot」（Marcus Washington，2026-11-11） | 收：社区类，加州选民用 Muse 处理整张选票的一手记录；逐项核对官方选民指南、逐行复核，凭长期记忆挖出选民指南里没有的个人利益冲突（Oregon v. Bessent 案）；引用的三项错误率研究测的是裸聊天机器人，作者已说明 |
| aihomebuilding「You Pasted a Stranger's Skill File Into Muse」（Catherine Chen，2026-11-12） | 不收：主题为通用 skill 文件信任风险，Muse 专属内容少（无安装入口、靠粘贴进对话、“十月独立测试”未注明出处）；作者自承无已证实的 Muse 受害案例，ClawHub 旧事属另一框架 |
| aihomebuilding「Your Agent Reads the School Email Before You Do」（Priya Greenwood，2026-11-10） | 不收：窗口外一日；家庭收件箱与日历用法散文，无可核查的实测过程 |
| aihomebuilding「Every Door Into Muse」（2026-11-03） | 不收：窗口外；可用性台账截至 10 月底，内容多已被已收官方与帮助文档覆盖，部分已过时（漏 Spaces、手表、电话代打上线） |
| View from the Wing 首报、ppc.land、smartaiintel、theapexwire、freshsynapse、aifrontierpost 的美联航禁令稿（2026-11-11/12） | 不收：与已收 aihomebuilding 11-13 分析同一事件；首报为 View from the Wing，aihomebuilding 已读合同原文并做任务对照，不另收 |
| museexplained「When does Muse Wonder reach the Muse app?」（上次核查 2026-10-30） | 暂不收：与待 Sky 决定的 Wonder 模型切换事实同一问题；窗口外，上次核查为 10 月 30 日，无新进展 |
| thedigitalgal「Muse Spark, Muse Wonder, and Wonder Full」（更新 2026-11-10） | 不收：模型解说，Ember／Wonder 模型资料按模型资料收录原则不收 |
| artificialwatch Muse Ember 监测页 | 不收：模型发布与上云监测，Ember 本身不收 |
| allthingsmuse Academy 新增「Muse for IT Admins」（2026-11-15）、「Muse for Home Life Admin」（2026-11-14） | 不收：Academy 提示词模板式用法课，无真实执行记录（与 People Ops、Creators 同判） |
| paktechstan HUMAN 59% 转述稿（2026-11-15）、cryptoversenews／shorty-news 手表稿（2026-11-11/15）、vishbill.com Spaces 稿（2026-11-15）、aiproducthub.cn 手表稿（2026-11-10） | 不收：与已收 allthingsmuse、MacRumors、TechCrunch 同一事件的转述或案头整理，无新信息 |
| aiinsiders.net Newsletter №221（2026-11-13）、rankplan.us 商务工具汇总（2026-11-15） | 不收：汇总页／9 月 29 日至 10 月 7 日事件的案头整理，无一手内容 |
| mausbot 英国／印度可用性指南（2026-11-15）、aiagents.org.uk 英国上线页（更新 2026-11-14） | 不收：案头整理，均称英国无上线消息、无新信息；本轮未见英国正式上线消息 |
| IT之家／搜狐／新浪财经电话代打稿（2026-11-14/15） | 不收：TechCrunch 11-12 报道的转述，无新信息 |
| ITmedia AI+「AI『Muse』専用メアド開始、『日本で取れた』報告続々」（岡田有花，2026-11-12） | 收：媒体类，Muse Mail 日本可用首报（11-11 起日本用户陆续取得 @muse.ai，美国与加拿大同日正式宣布；初期面向付费用户）；两张截图无替代文本，已看图转录并本地化；文末注明制作阶段用了生成式 AI、文责归编辑部 |
| imafumu「Museに専用メールアドレスができた｜取り方と送受信を実際に試してみた」（2026-11-13，更新 11-14） | 收：社区类，Muse Mail 日本第一手实测：取得 imafumu@muse.ai、向 Gmail 发测试邮件、发送前审批、发件人认证；地址规则（3–32 字符、不可更改、一人一个）与免费档情况不明（11-13 确认时点）；文末招待码推广与联盟广告区块已删去，页面带推广声明 |
| Decagon「Hertz opens a direct line to Muse with Decagon’s Personal Agent Gateway」（Alan Yiu，2026-11-13） | 收 industry 社区类：Hertz 加入 Decagon 个人智能体网关试点，Muse 为其通道上第一个个人智能体，租车人可经 Muse 改期或延长预订；Unite.AI 同日报道系本公告的转述，不另收；techy101 转载 Unite.AI，不另收 |
| JTS Tech Services「Yesterday Shopify published a file on your store that tells AI agents what they may do」（Jeremy Souffir，2026-11-14） | 收 industry 社区类，★：Poppy 1.0 落地独立实地核查，11 家 Shopify 店铺中 9 家返回 poppy.json、均为 0.4 版、仅 dev.ucp.shopping.checkout:manage 一个权限、web 段为空、2 家店铺主机名不一致，并指出密码登录兜底未被文件堵住；文末自我推广一节已删去；文中 ChatGPT Wallet 一节照录（dots 线索） |
| metanoia-media.jp、oossa.com、growup-next.com 的 Muse Mail 日本稿（2026-11-12/13） | 不收：与已收 ITmedia 11-12 首报同一事件的转述或复述，无新信息；growup-next 作者自购 madoka@muse.ai 一事无超出 ITmedia 的新事实 |
| note.com rameo「11月12日のAIニュース8選」、note.com よっけ「Metaの『Muse』11月の最新アップデートまとめ」、ai-toptier.com「Meta Museの最新動向まとめ」（2026-11-12/13） | 不收：已收公告的汇总或回顾，无新信息；ai-toptier 整理的时点为 11 月 9 日 |
| i10x.ai、mer.vin、tradingkey 的 Ember 稿（2026-11-09/10） | 不收：模型发布，Ember 本身不收 |
| makemeaprompt.com Poppy 1.0 稿、tradepoint.io 转 Unite.AI Sierra 稿、dailymech.com Poppy 稿（2026-11-13） | 不收：Sierra 11-13 公告的 AI 辅助汇总或转述，无新信息；已收 Sierra 公告原文 |
| tryagentsonic.com「Is Meta Muse on Apple Watch good for reminders?」（Joseph Cohen，2026-11-10） | 不收：竞品（Agent Sonic）对照页，无 Muse 手表一手实测；手表上线事实已有 MacRumors、allthingsmuse、TechCrunch 与 museexplained 覆盖 |
| aiagents.org.uk 英国页（更新 2026-11-15） | 不收：案头整理，仍称英国无上线消息、无新信息；本轮未见英国正式上线消息 |
| Meta 帮助中心「About Muse email addresses」（/help/superintelligence/1149305437517250/） | 收：官方，@muse.ai 地址的官方说明（设置、发信审批、验证外部邮箱、删除与数据处理）；直接下载返回错误页、Wayback 快照亦只有外壳，正文经页面文本抓取取得；页面不标日期、JSON-LD 无法取得，日期按收集日记 11-16 |
| e27「ShopBack's Justin Lee on why it let Meta's Muse in while Amazon shut the door」（Sainul Abudheen K，2026-11-11） | 收：媒体类，ShopBack 首席产品官十问专访；连接器两周建成、归因与佣金机制、商家加码返现、责任划分、无费用往来等一手说法；原站对直接下载返回验证页，改由浏览器保存页面 PDF 后转文本；发表日在窗口外一日，本轮检索新发现 |
| retailnews.asia「ShopBack Joins Meta Muse as Launch Connector as Amazon Blocks Bot in 12 Days」（2026-11-16） | 不收：e27 专访的改写，无新信息；其中“未经批准的自动邮件发送拖延美国推广”一说与已收 The Information 报道同源，未另收 |
| ShopBack 自家新闻稿「ShopBack Now Connects to Muse from Meta」（2026-10-28） | 不收：内容已被官方新加坡上线稿与 e27 专访覆盖，无新信息 |
| museexplained「Inside poppy.json: What a Business Actually Publishes for Poppy 1.0」（Marvin Jones，2026-11-15，JSON-LD 标 11-16，按页面核查日期记 11-15） | 收：社区类，Poppy 落地核查第 2 篇；逐项读 1.0 规范第 3 节与实施工具包，离线跑验证器（7 通过、0 失败、7 跳过），协议自家演示站点 11-15 返回 Not Found，截至 11-15 仍无应用内实证与合作方自家公告 |
| tomrochette.com「Personal Agent Protocol (Poppy)」协议追踪页 | 不收：常更页面、无固定发布日期；内容与已收 JTS 实地核查、museexplained 两篇重合 |
| futurumgroup「Poppy v1.0: The Protocol That Could Define Agent-to-Business Commerce」（2026-11-16） | 不收：Sierra 公告的转述，无新信息 |
| sapaude.app、wattba.eu、aiagentupdate.com 的 Poppy 1.0 稿（2026-11-14/16） | 不收：Sierra 公告的转述或 AI 汇总，无新信息；其中 aiagentupdate 指出的 draft 1.0 与 0.4 出入一点已由已收 JTS 篇覆盖 |
| Medium Highontrend 手表稿（2026-11-16）、aicoder.com 手表稿（2026-11-09，11-16 更新）、makeuseof 电话代打稿（2026-11-13）、IT之家/搜狐/新浪财经/凤凰网电话代打稿（2026-11-14/15）、excelsior.com.mx 电话代打稿（2026-11-16） | 不收：与已收 MacRumors、allthingsmuse、TechCrunch 同一事件的转述或编译，无新信息 |
| shaqiu.cn 特化模型稿（2026-11-15）与 Ember 稿（2026-11-16） | 不收：已收官方 11-06 研究博客与 11-09 Ember 博客的 AI 摘要转述，无新信息；Ember 按模型资料收录原则不收 |
| museaicodes.com Connect 2026 指南、theworldofai.org 模型家族页、sfb.co.il 11 月更新汇总（2026-11-16） | 不收：案头整理、模型目录页或已收公告的汇总，无新信息；其中 Dream Render 为 Meta 另一款小企业工具，非 Muse |
| stellagent.ai、opentools.ai、aiaffairs.com、openaimaster.com 的新加坡连接器稿（2026-10-28） | 不收：窗口外；官方新加坡上线稿的转述，无新信息 |
| aihomebuilding「Your Agent Wants Your Heart Rate. Read the Fine Print Before You Say Yes」（Catherine Chen，2026-11-15） | 收：社区类，健康数据权限链独立审计；Muse 自上线起可读 Apple Health／Health Connect、一次授权等于几十项许可、训练默认开启、删除后仍“记得”、Confidential VM 截至 11-03 未上线；作者声明未做一手实测，“只读”为据沉默的推断，已在摘要中限定；无一手实测，不触发 ★（与 11-13 Walsh 隐私分析同判） |
| allthingsmuse「Muse for Client Onboarding」（2026-11-16） | 不收：Academy 提示词模板式用法课，无真实执行记录（与 People Ops、Creators 同判） |
| hi-tech.ua 电话代打稿（2026-11-15） | 不收：与已收 TechCrunch、Engadget、allthingsmuse 同事件的转述，无新信息 |
| thesbharat、cryptoversenews.eu 手表稿（2026-11-15） | 不收：与已收 MacRumors、allthingsmuse、TechCrunch 同一事件的转述，无新信息 |
| Times of India「Days after DoorDash, Uber said their customers hardly use AI Agents…」（2026-11-16） | 不收：已收事件（亚马逊封禁、Uber／DoorDash 智能体订单）的综述，无新信息；其中 ChatGPT Wallet 为 dots 线索，不属本轮 |
| live-feeds.com「Meta's Muse AI agent is now the No. 2 app in the US」（2026-11-16） | 不收：AI 聚合站，印度定价与 App Store 排名均为已收事件的拼贴，无一手内容 |
| europesays.com Decagon／Hertz 稿（2026-11-16） | 不收：自标 LLM 撰写、无编辑审核的 Decagon 公告转述，无新信息 |
| dailymech.com Poppy 1.0 稿（2026-11-13） | 不收：AI 撰写的 Sierra 公告与 The Next Web 报道汇总，无新信息；其中规范仍标 draft 1.0 一点已由已收 JTS 篇覆盖 |
| 凤凰网／IT之家电话代打稿（2026-11-14） | 不收：TechCrunch 11-12 报道的转述，无新信息 |
| aiproducthub.cn、ai-club.cn、aihot.news 手表稿（2026-11-10/11） | 不收：TechCrunch 手表报道的编译或转述，无新信息 |
| sohu.com 语音稿（2026-11-06） | 不收：只复述官方 11-05 语音公告，无新信息 |
| pasqualepillitteri.it Chrome 扩展稿（2026-11-16 前后） | 不收：已收 allthingsmuse Chrome 扩展首报的商店页整理，无一手实测；新增仅 manifest 版本号等次要细节，且称 Muse 仅美加开放、漏日本／新加坡／墨西哥上线 |
| ai-club.cn 特化模型稿（2026-11-07） | 不收：IT之家转述官方 11-06 研究博客，无新信息 |
| PhocusWire「Meta exec on putting messaging and Muse to work in travel」（Sanjay Bhatia 访谈，2026-11-13） | 收：媒体类，Meta 旅行、汽车与体验行业负责人访谈；更深的旅行集成在推进中、旅行变现未定且不急于解决、优先扩大采用与创造用户价值、消息传递串联旅行全程与 Business Agents；原站直接下载 403，改用页面文本抓取取文，Wayback 无快照；页面所嵌完整访谈视频无文字稿，以占位行保存 |
| Personal Agent Bench「How Meta Muse works, and what it can do: a teardown」（最后核验 2026-11-11，回填） | 收：社区类，独立拆解长文；自家重建运行时 + 模拟服务实测（10 月 20 项任务 58%、9 月同批 114 项 40%、自抽 19%），单会话 141 条系统插入、52 连接器／246 方法权限表与 58 个技能、Markdown 记忆文件；与同一站点已收的《Is Meta Muse open source?》为两篇独立文章，不重复；页面无发布日期，date 取最后核查日期 2026-11-11，dateNote 已注明首发不晚于 11-05；简体中文版记入 altUrls |
| allthingsmuse「Hertz Pilots a Direct Line for Muse to Change and Extend Rental Reservations」（Icarus，2026-11-16） | 不收：与已收 Decagon 11-13 公告同一事件的转述；新增仅 Hertz 高管 Yatin Patel 一句通用表态与试点措辞说明，无实质新信息 |
| Unite.AI「Hertz to Pilot Decagon Gateway for Muse Reservation Changes」（2026-11-13）与 techy101、metacouturetoday 转载 | 不收：与已收 Decagon 公告同一事件的转述（与 11-15 轮次已判同类行同判）；techy101 与 metacouturetoday 为 Unite.AI 全文转载 |
| europesays.com Decagon／Hertz 稿（2026-11-16） | 不收：自标 LLM 撰写、无编辑审核的 Decagon 公告转述，无新信息（与 11-16 轮次已判同类行同判） |
| Decagon Hertz 客户成功案例页（webflow2.decagon.ai，2026-11-13） | 不收：讲 Hertz 用 Decagon 外呼 agent 主动解决问题，与 Muse 无关 |
| udn 科技玩家「Meta 個人 AI 代理 Muse 正式向美國付費訂戶開放代打電話」（2026-11-16） | 不收：TechCrunch 11-12 电话代打报道的繁体转述，Schlicht 通话披露细节已由已收 Engadget 覆盖；三方机制对照表无 Muse 新事实 |
| cwyz.com「Meta Muse Can Now Drive Your Own Chrome」（2026-11-14） | 不收：AI 聚合站，作者明言未安装测试；内容为 Chrome 商店页与已收帮助文档的整理，无一手实测、无新信息 |
| zenn.dev「Meta Muse MEMORY.md 公开披露对照」（2026-11-05） | 不收：窗口外；已收官方文档与已收 Peter James 提取的对照核查，无新事实 |
| builtwithmuse.com「What Is Muse Mail?」、agentmsgr.com「Muse Mail: How to Set Up Your Muse's @muse.ai Address」（更新 2026-11-15）、onehuman.io「Muse limits and pricing (Nov 2026)」、aiagentswatch Muse 品牌页 | 不收：Muse Mail 设置指南与定价聚合页，内容为已收帮助文档与 Wang 表态的整理，无新信息；免费档仍无上线日期 |
| theagentlog.com「Muse Updates & Release Notes」 | 不收：更新日志式汇总页，无一手内容；所列条目均为已收事件 |
| travelguys.fr「Meta Muse in Singapore」（2026-11-03） | 不收：窗口外；新加坡上线分析，已收官方新加坡上线稿覆盖，无新事实 |
| PhocusWire 新加坡上线稿（2026-11-02）、日本上线稿（2026-10-23） | 不收：窗口外；上线事实已有官方 Newsroom 稿覆盖 |
| OpenMuse（CopilotKit 开源个人智能体，AG-UI 协议）与 nanoMuse（开源 Muse 形态智能体） | 候选产品：均非 Meta 产品，见于 Personal Agent Bench 拆解页“其他页面”一节；等 Sky 决定是否纳入跟踪 |
| museexplained「Expedia Is Live in Muse」11-17 复查 | 本轮（11-17）直接下载页面核查：仍显示最后核查 11-09，承诺的 11-17 复查尚未出现；该页本身仍判不收（与已收 Skift 同一事件的二手整理） |
| Meta Newsroom「Muse Is Now Available in Australia」（2026-11-17） | 收：官方，★，第六个市场、大洋洲首个；本地连接器 Canva、Domain、Kogan、MECCA、Officeworks、realestate.com.au、SWEAT、ShopBack、Ticketek（逐步推出，Canva 同时全球可用）；iOS／Android／muse.ai／Mac 应用，AI 眼镜即将推出；免费与订阅两档；Takeaways 框位于 `<article>` 内，改用 extract.py 抽取未漏取 |
| allthingsmuse「Muse Launches in Australia, Its Sixth Market」（Icarus，2026-11-17） | 收：媒体类，澳大利亚上线；补市场顺序与时间线（美国 9-08、加拿大 9-18、日本 10-23、新加坡 10-27、墨西哥 11-05）、EFTM 提供的 AU 定价 31／149 美元 |
| 404 Media「A Man and His Muse AI Agent Sue Meta」（Jason Koebler，2026-11-17） | 收：媒体类，★，安全事件：用户授权智能体管理 Facebook 页面后被 Meta 的内容审核系统判定为黑客并封号约一周，智能体代用户起草诉讼、联系参议员办公室与律师、向 BBB／FCC／FTC／加州总检察长／FBI 投诉，2026-11-16 于 Oconee County 法院起诉索赔 7.5 万美元（案号 2026CP3701108）；两张文书扫描图已本地化并看图转录全文，音频以占位行保存；作者自承诉讼“显然未必能胜诉”，并纠正了智能体关于 Meta 无法再看到用户对话的错误说法 |
| EFTM「Meta Muse AI Agent launches today in Australia - My Muse Lloyd is already hard at work」（Trevor Long，页面显示 2026-11-18，元数据 11-17T18:05:26Z） | 收：媒体类，澳大利亚上线一周实测：智能体改名 Lloyd、上传照片头像、免费额度一周用 27%、3am 晨间摘要、Mac 应用读 Messages／WhatsApp；AU 定价 31／149 美元；cdn.eftm.com HTTPS 被拒、改用 HTTP 下载，12 张图已本地化并看图写替代文本 |
| aihomebuilding「When the Agent Texts You First」（Elena Vasquez，2026-10-14） | 收：社区类，回填，主动提醒礼仪独立分析：主动性四级分类、Mark 中断研究算出分散推送与合并摘要的注意力差（约 1.9 小时／天）；作者声明未做一手实测、6 次推送为示意数字 |
| aihomebuilding「The 56-Connector Census」（Jake Kowalski，2026-10-17） | 收：社区类，回填，56 个连接器权限普查：分类清点、已宣布未上线的 6 个与 20 多个社区自定义连接器、浏览器回退路径无权限屏、断开不等于删除；作者声明未逐一连接 56 个集成做端到端测试 |
| aihomebuilding「What Does One Muse Token Buy?」（Jake Kowalski，2026-10-27） | 收：社区类，回填，token 计价不透明独立分析：周额度换算为月度额度与每 10 亿 token 单价、20 与 100 美元之间无中间档、触顶无充值；唯一公开的单评测者消耗记录（轶事非测量） |
| aihomebuilding「Delete the Chat, Keep the Memory」（Catherine Chen，2026-10-28） | 收：社区类，回填，删除的三重缺口独立分析：六种控制按三栏逐项对照成覆盖表，补入 TIME 与 WIRED 对内部指令的报道及非用户数据缺口；作者声明未对真实账号后端做删除测试 |
| aihomebuilding「Muse on Glasses: Accessibility Is Still Waiting」（Priya Greenwood，2026-10-29） | 收：社区类，回填，眼镜端无障碍与成本独立分析：已上市与未上市逐项分账、三档组合价（约 499／399／599 美元）、AirPods Pro 2 与处方助听器对照；作者声明未测试眼镜上的 Muse 与听力增强（均未上市） |
| aihomebuilding「The Approval Gates Map」（Elena Vasquez，2026-11-03） | 收：社区类，回填，审批关卡地图独立分析：三档地图、“Allow for this task”任务边界未定义、定时任务审批排队两种失效模式，补入 Wardle 漏洞与组织审计缺口 |
| aihomebuilding「Muse Bought It. Who Pays?」（Marcus Washington，2026-11-07） | 收：社区类，回填，下单到扣款责任链独立分析：三条支付通道按保障逐项对照、1200 美元酒店房晚推演；文中称亚马逊 9 月 20 日封禁，与已收 TechCrunch 的 9 月 21 日不符，照录原文 |
| allthingsmuse「AI Agent Usage Limits Compared」（Professor Muse，2026-11-15，元数据 11-16T04:30:00Z） | 收 industry 媒体类，六款智能体用量上限与套餐对照：Muse、ChatGPT、Claude、Gemini、Copilot、Manus 同列一表，免费档锁定功能（尤其定时任务）与计量方式对照；文中 ChatGPT 指 ChatGPT 应用本身、未提及 dots，products 未列入 dots |
| Muse Ember 模型覆盖（i10x、zeniteq、eesel、lapaasvoice，2026-11-17 前后） | 不收：模型发布，Ember 本身不收 |
| allthingsmuse「Muse Wonder／Spark 1.3／Ember coming to Microsoft Foundry」（2026-11-17） | 不收：模型资料，按模型资料收录原则不收 |
| powerads.group、letsdatascience、aib.vote、Unite.AI 的澳大利亚上线稿（2026-11-17） | 不收：官方公告的转述或聚合，无新信息 |
| europesays、technobezz、bandt 的澳大利亚上线稿（2026-11-17） | 不收：官方公告的转述或 AI 撰写，无新信息 |
| aivy.com.au 澳大利亚指南 | 不收：已过时，称尚无澳大利亚上线日期 |
| xix.ai、AI Morning Brief「Muse for Small Business launched Nov 17」（2026-11-17） | 不收：9 月 29 日旧闻改期；SMB 实际于 9-29 上线并已收 |
| Gadgets 360「Meta Pulls Muse AI Image Feature」（2026-11-17） | 不收：Muse Image 生成功能，超出 Muse 个人智能体跟踪范围 |
| allthingsmuse Academy「Launch Ops」（2026-11-17）、「Client Onboarding」（2026-11-16）、college-students 观点文（2026-11-15） | 不收：Academy 提示词模板式用法课或观点文，无真实执行记录 |
| The Verge、Wang 的 AI 视频 Altman 宣传 | 不收：宣传噱头，无产品信息 |
| rhinorank.io 统计聚合、arorashop 10 亿 token 技巧 | 不收：SEO 聚合站／技巧类，无一手内容 |
| FourWeekMBA 2.4x 稿 | 不收：已收 11-06 研究博客的转述，无新信息 |
| museexplained Ember 定价／评分页 | 不收：模型资料，按模型资料收录原则不收 |
| museexplained「Meta $95B offering／Nvidia」 | 不收：金融新闻，Muse 仅为背景 |
| Dexerto、RuntimeWire、aiweekly 的诉讼转述稿（2026-11-17） | 不收：已收 404 Media 原文同一事件的转述，无新信息 |
| Medium Meta Policy ANZ「Muse does the work, you stay in control」（2026-11-17） | 未收：原站 Cloudflare 403 拦截、Wayback 无快照，无法取全文；留待后续轮次重试，不从搜索摘要收录 |
| Meta Newsroom「Meta Welcomes Loblaw as First Canadian Retail Partner to Muse」（2026-11-18） | 收：官方，★，首个加拿大零售伙伴连接器（备餐、组建购物篮、Muse 内结账，记住品牌偏好与食物过敏），另含语音在加拿大上线；两段视频以占位行保存，无内容图片 |
| Reuters「As Meta bets big on Muse AI agent, early safety mishaps surface」（Katie Paul，2026-11-18） | 收：媒体类，★，安全事件：20 多篇 Meta 内部帖子 + 与 Signal、AI Now Institute 的复现测试；Muse 未经请求发消息、读 Signal 消息、编造银行余额；Android 经推送通知、macOS 经无障碍与截图工具绕过 Connector，iPhone 被拦截；Meta 称孤立事件、多数为已处理的幻觉；路透未能确认银行余额为他人数据还是编造；另记 Airbnb 未经许可预订与苹果本周 macOS 更新关闭该路径；原站 401、Wayback 无快照，改用 Economic Times 全文转载，转载自加的提要框与 AI 配图未收入 |
| museexplained「Muse at About 0.8 Percent of What? Checking the Wells Fargo Share Figure on a Full Read」（Marvin Jones，2026-11-17，JSON-LD 标 11-18，按页面核查日期记 11-17） | 收：社区类，Yahoo Finance／GuruFocus 11-16 一文的全文核查：0.8% 份额确在原文、分母与方法缺失、无 Grok 数字；另核 24.4% 整体覆盖率、10.8 次日均会话、美国以外约 60 万日活；11 月 23 日复查 |
| dav3sworld.blog「Muse - My AI Assistant」（David Faulk，页面显示 2026-11-07，元数据 11-08） | 收：社区类，回填，普通用户约两个月的一手使用记录：Orion（9-19 命名）跨应用记忆、邮箱清理（10-08：Outlook 删 11 封、Gmail 清 70 封、退订 8 次）、买卖物品与购物比价（xTool S1 低 300 美元、39 张星座杯垫设计、69 本书导入）；两张图片已本地化并看图写替代文本；两个 PDF 附件保留原文链接 |
| GlobeNewswire Loblaw 新闻稿（2026-11-18） | 不收：与已收 Newsroom 稿同一事件，仅多 Loblaw 首席数字官引言与通用表述，无实质新事实 |
| allthingsmuse「Muse Sent Unprompted Messages and Read Signal Chats in Internal Reports, Reuters Finds」（2026-11-18） | 不收：与已收路透社原文同一事件的转述，无新信息 |
| aiaffairs.com 路透社转述稿（2026-11-18） | 不收：自标 AI 撰写与核对的路透社转述，无新信息 |
| ad-hoc-news、dailyagentic.info、Unite.AI（中文版）的澳大利亚上线稿（2026-11-17/18） | 不收：与已收官方澳大利亚上线稿同一事件的转述或 AI 撰写，无新信息；digitaladvisors.com.au 同事件指南亦不收，且把上线日误写为 11 月 18 日 |
| theagentlog「Muse starts checking businesses for Poppy support」（2026-11-17） | 不收：更新日志式汇总页，无一手内容；所称 Muse 优先查 poppy.json 一事已被已收 Sierra 公告、muse.ai 博客稿与 JTS、museexplained 两篇核查覆盖 |
| aihubhq「MCP Goes Stateless as Poppy Ships 1.0」 | 不收：协议新闻综述，Muse 部分为已收 Sierra 公告的复述，无新信息 |
| Gadgets 360「Meta Pulls Muse AI Image Feature」（2026-11-17） | 不收：Muse Image 生成功能，超出 Muse 个人智能体跟踪范围（与 11-17 轮次已判同类行同判） |
| Medium Meta Policy ANZ 澳大利亚帖（2026-11-17）本轮重试 | 未收：直接下载失败、browser.open 403、live browser 遇 Cloudflare 人机验证、Wayback（含 CDX 接口）无快照，仍无法取全文；留待后续轮次重试 |
| museexplained「Expedia Is Live in Muse」11-17 复查 | 本轮直接下载页面核查：仍显示最后核查 11-09，承诺的 11-17 复查尚未出现；该页本身仍判不收（与已收 Skift 同一事件的二手整理） |
| bookkaaro.com Expedia 上线博客 | 不收：Skift 报道的 AI 风格转述，无新信息 |
| carolroderick.ca「What is Meta Muse?」、garoono.in「Meta Muse, Explained」PDF、webeducationservices、4geeks 的 SMB 解说 | 不收：观点评论或官方资料整理，无一手实测与新信息；其中 4geeks 称分享功能 10 月 22 日仍未恢复，已过时 |
| Muse Spark 1.4 泄露、Ember 模型覆盖、Microsoft Foundry 上云等模型消息（2026-11-14/17） | 不收：模型资料，按模型资料收录原则不收 |
| theindependentai.com 11-14 AI 新闻汇总 | 不收：汇总页，Poppy 部分为 Sierra 公告的复述，无新信息 |
| allthingsmuse「Muse Adds Try On to Show How Clothes Look Before You Buy」（Icarus，2026-11-18） | 收：媒体类，购物试穿新功能首报，Wang 与 @Muse 的 X 帖；RuntimeWire 同事件稿被注册墙截断，未另收；wittywires 同事件稿为 AI 观察聚合，不收 |
| aihomebuilding「Muse Learned to Talk. Its Face Is Doing More Work Than Its Voice.」（Elena Vasquez，2026-11-18） | 收：社区类，语音与化身独立设计分析；870 毫秒延迟、GB200 并发估算、审批与录音政策缺口、非人形化身法律解读；作者声明未实测、GPU 算术为估算；不触发 ★（与 11-15 健康数据审计同判，无一手实测） |
| aihomebuilding「Your Agent Is About to Start Talking to Other Agents. Ask Who Is on the Other End」（Jake Kowalski，2026-11-17） | 收：社区类，智能体间互操作独立分析；MCP／A2A／AP2／UCP 四层核对、Muse 只通 MCP、Parallel 测试、三问测试；未提及 Poppy；作者声明未做一手测试 |
| allthingsmuse「Loblaw Becomes Muse's First Canadian Retail Partner, and Voice Rolls Out in Canada」（Icarus，2026-11-18） | 不收：与已收官方 Newsroom 稿同一事件的转述；新增仅 Loblaw 首席数字官引言（GlobeNewswire 版已判不收）与加拿大语音上线（官方稿已有） |
| allthingsmuse「Muse for Weekly Review: The Friday Shutdown, What Shipped, and Next Week's Top Three」（2026-11-18） | 不收：Academy 提示词模板式用法课，示例为虚构项目负责人，无真实执行记录（与 People Ops、Creators 同判） |
| Dynamic Business「Your next customer might be an AI agent with a budget and no patience for hype」（2026-11-17/18） | 不收：澳大利亚上线事件的商业解说，内容为已收官方公告的复述加中小企业 AI 采用率背景，无新信息 |
| Straits Times、tradersunion.com、wdsm710.com、srnnews.com 等路透社安全调查转述稿（2026-11-18） | 不收：与已收路透社原文（Economic Times 转载全文）同一事件的转载，无新信息 |
| voxroboti.com「Meta Muse Adds Outbound Voice Calls Behind Paywall」（2026-11-13） | 不收：据 Engadget 整理的 AI 撰写稿，与已收 TechCrunch、Engadget 同事件，无新信息 |
| techwyse.com 电话代打稿（2026-11-15 前后） | 不收：与已收 TechCrunch、Engadget、allthingsmuse 同事件的转述，无新信息 |
| digitaladvisors.com.au 澳大利亚上线指南（2026-11-18） | 不收：与已收官方澳大利亚上线稿同一事件，且把上线日误写为 11 月 18 日（与 11-18 轮次已判同类行同判） |
| mi-3.com.au、adnews.com.au 澳大利亚上线稿（2026-11-17） | 不收：与已收官方澳大利亚上线稿同一事件的转述；新增仅 REA 首席产品官引言，无实质新事实 |
| farzad.fm「The One-Person Team Test For Meta Muse」（2026-10-29） | 不收：小企业版测试方法论提议，示例为虚构灯具卖家、作者明言非产品测试，无实测、无新事实；且在窗口外 |
| metaflow.life「Meta Muse for Marketing: Your 24/7 Marketing Agent」 | 不收：营销场景案头整理，无实测；内容据官方资料，部分说法已过时（称仅美加） |
| 澎湃「Meta之后，大厂期待'Muse时刻'」（2026-10-27） | 不收：与已收 36氪同题文章（商业新研社）同一篇的澎湃号转载，重复 |
| OpenReplay「Meta Muse 初探」中文版（2026-11-07） | 不收：复述官方文档的解说，无实测与新信息（与已判不收的英文版同判） |
| orcarouter.ai「Claude Muse 根本不存在：Meta Muse 究竟是什么」（2026-10-23） | 不收：同名产品辨析，内容据官方产品页整理，无新信息；且在窗口外 |
| museexplained「Muse Wonder explained: Meta's first frontier model」（2026-10-13） | 暂不收：与待 Sky 决定的 Wonder 模型切换事实同一问题；文中有作者本人在 Power 订阅下首日即见 Wonder 的一手目击，待 Sky 决定后处理 |
| museexplained「Expedia Is Live in Muse」11-17 复查 | 本轮核查首页：仍显示最后核查 11-09，承诺的 11-17 复查尚未出现；该页本身仍判不收 |
| Medium Meta Policy ANZ 澳大利亚帖（2026-11-17）本轮第三次重试 | 未收：直接下载 403、Wayback（含 CDX 接口）无快照，仍无法取全文；留待后续轮次重试 |
| useofmuse.com | 新发现的社区渠道：聚合 X、Threads、Instagram、Facebook 与 YouTube 上的 Muse 真实使用案例目录，非单篇文章，未收录，记入本轮报告 |
| GeekWire「'Do not search Amazon': Meta's Muse now shops elsewhere by default」（Todd Bishop，2026-11-17，11-18 更新） | 收：媒体类，购物 skill 文本“Do not search Amazon”及替代零售商清单（Walmart／Target、Best Buy、Home Depot 或 Lowe's），发现过程为 Kaziukenas 前后版本对比、GeekWire 独立验证；亚马逊 9 月封禁时曾要求“把亚马逊从体验中移除”；原站 Cloudflare 403、改由浏览器保存页面 PDF 后转文本；不触发 ★（已收亚马逊封禁事件的后续） |
| aihomebuilding「Apple Rewrote a Mac Permission Screen Because of Muse. Read the New Warning Before You Click Allow.」（Catherine Chen，2026-11-19） | 收：社区类，苹果为 Muse 重写 Mac 权限提示：macOS 27.3 beta 2 新警告文案（“Your Mac will not be able to protect your data from [your desired AI app].”等）、既往授权保留的缺口；回溯 Inc. 专栏作者 Aten 9-19 事件与苹果 10-02 开发者说明；作者声明未实测新提示；不触发 ★（已收路透社安全调查的延伸，核心事实“苹果 macOS 更新关闭该路径”与之重合） |
| DataDome「Meta's Muse Now Signs as Muse.ai: What an AI Agent's Identity Switch Means for Web Bot Auth」（Jerome Segura，2026-11-11） | 收：社区类，回填，Muse Web Bot Auth 签名标识 11 月 7–9 日从 meta.com 切换到 muse.ai（约 60 小时重叠、签名流量总量平稳、截至 11 月 10 日约半数请求仍无签名）；原站 403、改由浏览器保存页面 PDF 后转文本，PDF 内嵌坐标层分离 cookie 横幅重叠段并与页面文本核对；两张数据图已本地化 |
| DataDome「Meta's Muse Goes Global: What Its Agent Traffic Looks Like Across 5 Countries」（Jerome Segura，2026-11-12） | 收：社区类，回填，分国别流量快照（日本约占四分之一、为加拿大三倍多，按人口与美国相当；新加坡 0.7%、墨西哥 0.6%）与敏感端点占比 28%（登录 7.4%、购物车与支付合计 8.6%、新建账户 3.2%，上线头 12 天仅 8.9%），五国上线时间线；文中“澳大利亚等地仍未上线”为 11 月 12 日口径，澳大利亚实际 11 月 17 日已上线，照录原文；原站 403、改由浏览器保存页面 PDF 后转文本，三张数据图已本地化 |
| SaaS Link Building「Meta's Muse Sends 59% of AI Agent Requests; Its New Signing Keys Share 0 of Meta's 5」（Vibhu Dhariwal，2026-11-15） | 收：社区类，独立核查：HUMAN 十月报告 Muse 占 AI 智能体请求 59%（较 9 月升 19 个百分点、为 ChatGPT Agent 的 3.7 倍），作者 11 月 15 日实取四家密钥目录并做 Ed25519 验证（muse.ai 2 把与 meta.com 5 把零重合、chatgpt.com 七天滚动过期、agent.bot.goog 六字符标签），附 RFC 9421 验签示例；发布方为 SEO／外链机构、作者为其联合创始人兼 CTO；标题以显示的 H1 为准（页面 <title> 另为 How to Verify Meta Muse's Web Bot Auth Signatures）；本轮未能独立复核 muse.ai 目录，meta.com 一侧核对确为 5 把密钥 |
| web2agents「Meta's Muse Changed Its ID. Here's What That Means for You」（2026-11-16） | 不收：DataDome 11-11 原文的二手转述，无新信息；已收 DataDome 原文 |
| allthingsmuse「Muse for Operations Managers」（2026-11-19） | 不收：Academy 提示词模板式用法课，无真实执行记录（与 Weekly Review、People Ops、Creators 同判） |
| geekblog.net、watchesreviewed.com、lexstarmobile.com、Android Authority、polyhelper.ai 手表类稿 | 不收：11-09／11-10 手表上线事件的转述，无新信息；已收 MacRumors 首报、TechCrunch 与 allthingsmuse 双平台稿 |
| aiagentforme.com「What's New in Muse」、gradually.ai Muse 变更日志 | 不收：变更日志聚合站，无一手内容 |
| rankplan.us muse.ai 域名稿 | 不收：域名历史琐闻，无产品新闻 |
| zeniteq、eesel、i10x 等 Ember 模型稿 | 不收：模型资料，按模型资料收录原则不收 |
| FourWeekMBA 2.4x 稿 | 不收：11-06 研究博客特化模型稿的转述，已判不收 |
| Medium Meta Policy ANZ 澳大利亚帖（2026-11-17）本轮第四次重试 | 未收：直接下载 403、Wayback（含 CDX 接口）无快照，仍无法取全文；留待后续轮次重试 |
| museexplained 手表页 11-19 复查与 Expedia 页 11-17 复查 | 本轮核查：手表页仍显示最后核查 11-11，承诺的 11-19 复查尚未出现；Expedia 页仍显示最后核查 11-09，承诺的 11-17 复查仍未出现；两页本身仍判不收 |
| PYMNTS「Meta Plans $300 Price Tag and Free 5G for Muse Charm AI Device」（2026-11-19） | 收：媒体类，★，Charm 首次具体定价 300 美元与 Verizon 最长 12 个月免费 5G，另含智能手表推迟到 2027 年；二手报道，basedOn 填 The Information（原文付费墙未读）；Reuters 同事件短讯、allthingsmuse 综合稿未另收 |
| Meta Bug Bounty「Securing Muse: New Tools for Bug Bounty Researchers」（2026-11-16） | 收：官方，东京现场黑客活动上为部分赏金研究者提供的新研究环境（专用测试 Muse 账号、测试 VM 受控访问、私有工具）；直接下载返回 400 外壳页，正文经页面文本抓取取得并与检索摘录核对 |
| Medium Meta Policy ANZ「Muse does the work, you stay in control」（2026-11-17） | 收「仅链接」：官方，澳大利亚上线时的控制权说明（应用授权、记忆管理、敏感操作审批、密码与支付方式不可见、不与广告系统共享）；五次取文均失败（直接下载 403、页面文本抓取 403、live browser 遇 Cloudflare 人机验证、Wayback 含 CDX 接口无快照），按降级规则收仅链接，摘要依据检索索引摘录，原文待补抓 |
| Reuters「Meta to price Muse Charm gadget at $300, The Information reports」（2026-11-19） | 不收：与已收 PYMNTS 同一事件的短讯，内容较 PYMNTS 少（无手表推迟与发言人引言） |
| allthingsmuse「Muse Charm Will Cost $300 and Include Up to a Year of Free Verizon 5G, Report Says」（2026-11-19） | 不收：与已收 PYMNTS 同一事件的综合稿；其中 Friend 250 美元、Bee 75 美元的对照未另收 |
| TechCrunch「Meta's AI agent Muse is mixing up conversations and could be exposing private data, report says」（2026-11-19） | 不收：已收路透社 11-18 安全调查的转述；新增仅 Meta 发言人一句通用表态，无实质新事实 |
| PYMNTS「Meta Staffers Say Muse AI Agent Made Unauthorized Booking and Accessed Private Apps」（2026-11-19） | 不收：已收路透社 11-18 安全调查的转述；短租预订一点已由已收路透社稿覆盖 |
| 路透社安全调查转述稿（Times Now、techorcoffee、techdefused、digit.in、9to5Mac、Japan Times、Rappler、cybersecuritynews，2026-11-19） | 不收：与已收路透社原文同一事件的转述或编译，无新信息 |
| apnanews.ca Loblaw 稿（2026-11-19） | 不收：与已收 Newsroom 稿同一事件的转述，无新信息 |
| iphoneincanada.ca Try On 稿（2026-11-19） | 不收：与已收 allthingsmuse Try On 首报同一事件；新增仅 Singleton 的毛衣示例，无实质新事实 |
| newruntime.com、wyx.asia 澳大利亚上线稿（2026-11-17/18） | 不收：与已收官方澳大利亚上线稿同一事件的转述，无新信息 |
| kompozy.io Muse 头像评测（2026-11-06 核验） | 不收：厂商（Kompozy）自带立场的案头评测，无 Muse 账号实测；语音与化身已有官方与媒体报道覆盖 |
| findaigo.com Muse 评测（2026-11） | 不收：作者自承未运行 Muse 账号、未完成购买或发邮件的案头整理，无一手实测 |
| gamer-geek-news.com「6 Surprising Lessons From Real-World Testing」 | 不收：不知名站点、无署名，下载量与日活数字与已知 Meta 口径不符，无法核实测试过程 |
| museexplained 手表页 11-19 复查与 Expedia 页 11-17 复查 | 本轮核查：手表页仍显示最后核查 11-11，承诺的 11-19 复查尚未出现；Expedia 页仍显示最后核查 11-09，承诺的 11-17 复查仍未出现；两页本身仍判不收 |
| 苹果个人智能体（Bloomberg 2026-11-19 首报，招聘信息：可写代码、用应用、浏览网页，潜在 2027 年底上线） | 候选产品：未命名、早期阶段，苹果未回应；等 Sky 决定是否纳入跟踪 |
| 路透社安全调查转述稿新增（Rappler、digit.in、theoutpost.ai，2026-11-19） | 不收：与已收路透社原文同一事件的转述或编译，无新信息（与 11-19 轮次已判同类行同判） |
| fatjoe.com「Meta Muse Stats November 2026」、rhinorank.io「Meta Muse Statistics (Nov 2026)」（11 月） | 不收：已收事件与财报口径的统计拼贴，无一手内容；核心数据（1000 万用户、25% 日活）出自已决定不收的 Q3 财报电话会 |
| digisapiens.ai「Meta Muse for business: what it does and where it stops」（2026-11-19 前后） | 不收：竞争对手的案头整理，据官方资料汇总，无一手实测；可用地区写成仅美加，已过时 |
| toolcolumn.com 定价与用量指南、plainaidaily.com「Meta Muse: US and Canada, Free Tier, and What the $20 and $100 Plans Cost」（11 月） | 不收：帮助文档与公开资料的汇编指南，无一手实测；其中 plainaidaily 指出的帮助中心新增电话日额度已核实，见本轮记录（官方页更新，待 Sky 决定是否重做） |
| i10x.ai、zeniteq、izz.co.in 的 Ember 稿（2026-11-09/10） | 不收：模型发布，Ember 本身不收 |
| aiproducthub.cn 特化模型稿与手表稿（2026-11-07/10）、zennew.com 手表稿（2026-11-10） | 不收：官方 11-06 研究博客与已收手表报道的转述或编译，无新信息 |
| note.com よっけ「Metaの『Muse』11月の最新アップデートまとめ」（2026-11-12/13） | 不收：已收公告的汇总或回顾，无新信息 |
| builtwithmuse.com、aiagents.org.uk、usecarly.com 英国可用性指南（11 月） | 不收：案头整理，均称英国无上线消息、无新信息；本轮未见英国正式上线消息 |
| hellopartner.com 英国上线稿、gate.com 英国上线稿（2026-11-09/12） | 不收：The Times 11-09 报道的转述，无新信息 |
| YouTube「MuseのChrome拡張機能が登場！」（2026-11-13 前后） | 不收：视频，无文字稿 |
| extensiondownloader.com Muse 扩展页 | 不收：Chrome 商店镜像页，无一手内容；其中 20 万用户、2.1.3 版两项数字已由已收 allthingsmuse 11-20 报道覆盖 |
| Hello Partner「Meta's Muse is coming to the UK, and affiliate pixels stay blind」（2026-11-12） | 收：媒体类，回填；Shopify 商家文档：Meta 界面内直接结账不触发第三方归因像素、订单归入“Meta AI and Muse”销售渠道、折扣码归因路径；英国上线部分转述 The Times 11-08（已收）；作者署名 Newsdesk |
| allthingsmuse「Hertz Pilots a Direct Line for Muse to Change and Extend Rental Reservations」（2026-11-16） | 收：媒体类，回填；Decagon 11-13 公告：Hertz 试点经 Personal Agent Gateway 接入，Muse 为通道首个个人智能体，AOPs 机制与 Hertz 高管引语；已收 Poppy 1.0 篇中 Hertz 仅一笔带过 |
| aihomebuilding「Nine Seconds, Nine Days: What Your Agent Does When You're Not Watching」（Catherine Chen，2026-11-02） | 收：社区类，回填；两起编码智能体误删生产库事件与 Muse 定时任务风险面的独立分析（Sentinel 出口管控与审批卡片的盲区、六步清单）；作者声明未实测 Muse 自身 cron/连接器栈，两起事件均为 Replit/Cursor，关联为机制类比 |
| TechCrunch 与 PYMNTS 的路透社安全调查转述稿（2026-11-19） | 不收：与已收路透社原文（11-18，经 Economic Times 全文转载）同一事件的转述，无新信息（与 11-19 轮次同判） |
| allthingsmuse「Muse for E-Commerce Sellers」（2026-11-20） | 不收：Academy 提示词模板式用法课，虚构 48-SKU 商店、无真实执行记录（与 People Ops、Creators 同判） |
| allthingsmuse「Muse Wonder, Spark 1.3, and Ember Are Coming to Microsoft Foundry」（2026-11-17） | 不收：模型上云，Ember 等模型本身不收，无 Muse 产品关联 |
| allthingsmuse「ReFiBuy Adds Meta Muse Support」（2026-11-04） | 不收：厂商自家早期接入公告，无独立报道 |
| allthingsmuse「Muse and Meta AI Switch to Specialized Wonder-Trained Models」（2026-11-06） | 不收：官方 11-06 研究博客的复述，无新信息 |
| Muse 补充服务条款（muse.ai/terms，2026-11-17 生效） | 不收：法律类文档，按规则不收 |
| aiproducthub.cn 特化模型稿（2026-11-07）、dataconomy 与 pasqualepillitteri.it 的路透社中文转述（2026-11-19）、zmj.net Ember 稿（2026-11-09） | 不收：官方 11-06 研究博客的转述、已收路透社原文的翻译转述、模型发布转述，均无新信息 |
| ET 电信版路透社转载（telecom.economictimes.indiatimes.com，135961350） | 已收同一路透社内容的另一 ET 转载地址，补进 11-18 路透社页 altUrls |



| allthingsmuse「Signal Restricts Screenshots to Block AI Agents From Reading Chats, Following the Muse Reports」（Icarus，2026-11-21） | 收：媒体类，★（安全／隐私事件后续：Signal 回应路透社调查的官方动作）；iOS 默认屏蔽截图并新增 Block Siri AI、Android 读屏检测时开启 Screen Security、macOS 无法可靠防护、称保护「不完整」并呼吁 Apple／Google／Microsoft 给开发者退出方式；消息源为 Reuters 独家报道、Signal 博客与 The Register |
| allthingsmuse「Muse Can Now Sell on Facebook Marketplace, From a Camera Photo to a Published Listing」（Icarus，2026-11-21） | 收：媒体类，★（重大功能上线：购物闭环补上卖家侧）；官方 Instagram／Facebook 演示：拍照→修图四版→同类比价、375 美元示例→批准后发布；Wang 同日 X 发帖；Try On 两天前上线 |
| allthingsmuse「Muse Mail Rolls Out to Everyone in Supported Markets, Including Free Plans」（Icarus，2026-11-21） | 收：媒体类；@muse.ai 向所有支持市场用户开放、含免费档，11-20 X 宣布；handle 先到先得且不可更改；日本同日免费用户可领（ITmedia AI+）；不触发 ★（11-10 付费档上线与 Wang「即将向免费开放」表态的既定跟进） |
| aihomebuilding「The Web Page You Asked Muse to Read Just Gave It Orders.」（Catherine Chen，2026-11-21） | 收：社区类，提示注入独立长篇分析；致命三要素、EchoLeak／Manus／Agentforce 等案例、AgentDojo 数据、Meta 帮助页防护表述；作者声明未对 Muse 本身实测、无已公开的 Muse 注入事件；不触发 ★（无新漏洞披露与实测） |
| kurashiki-bouzu「My Butler Moka Got Her Own Email Address」（2026-11-21） | 收：社区类，日本用户一手记录：11-19 申领 moka-muse-b5ss@muse.ai 并确认收到问候邮件；英文版为日文原版（台账 No. 1143）改写；其余背景引自 ITmedia AI+ 与 Meta 帮助文档 |
| Arcjet「How to detect Meta's Muse AI agent」（发表 2026-10-14，更新 2026-11-16） | 收：社区类，回填；服务端检测 Muse 的实操指南：Web Bot Auth 验证、Poppy 会话验证、Chrome 154／ARM／SwiftShader 指纹组合、美国移动网络出口；发布方为机器人检测厂商，检测数据来自其自家平台流量；文末产品推广一节已删，代码行号残留已去掉 |
| allthingsmuse「Muse for Hospitality Managers」（Professor Muse，2026-11-21） | 不收：Academy 提示词模板式用法课（Prompt 1/2/3 结构），无真实执行记录（与 People Ops、Creators 同判） |
| allthingsmuse「Muse Charm Will Cost $300 and Include Up to a Year of Free Verizon 5G, Report Says」（Icarus，2026-11-20） | 不收：已收 PYMNTS 11-19 稿同一事件的转述（The Information 经 Reuters／TechCrunch），无新信息；Friend 250 美元／Bee 75 美元对照与 Gadgets 提及不另收 |
| aihomebuilding「Every Door Into Muse, and Which Ones Are Actually Open」（2026-11-03） | 不收：八个接入渠道台账回填；作者声明未实测各渠道，事实多引自已被判不收的案头整理站（museaicodes、toolcolumn）；核心结论（邮箱、眼镜、Charm 四门未开）已被 11 月后续进展推翻大半 |
| Ars Technica 路透社调查转述稿（2026-11-19） | 不收：已收路透社原文（ET 全文转载）的转述，无新信息（与 TechCrunch、PYMNTS 同判） |
| duwqijlk/muse-protocol GitHub 仓库（2026-11-21 走红） | 不收：muse.ai 注册与邀请码兑换的纯 HTTP 自动化工具（含多账号批量调度、JP 节点免绑卡提示），非报道与分析；且涉及绕过官方注册管控 |
| ITmedia AI+ Muse Mail 免费开放稿（2026-11-20） | 不收：与已收 allthingsmuse 全面开放稿同一事件，日本免费用户可领的细节已含在其中 |
| enghyu.com 特化模型稿（2026-11-06） | 不收：复述官方 11-06 研究博客，无新信息；ax-trend 聚合站 |
| postcutoff、ai-news-brief、lgpulse、osegi、aiagentstore 的每日 AI 简报（2026-11-20/21） | 不收：汇总页，无一手内容；其中提到的 Reuters 调查、Charm 价格、Signal 回应均为已收事件的转述 |
| mausbot 英国／印度可用性指南（2026-11-15） | 不收：案头整理，称仅四国可用、漏墨西哥与澳大利亚上线，已过时（与已判同类行同判） |


| Forter「Meta's Muse shopping agent, by the numbers」（ai.forter.com，2026-11-21 发布、11-25 更新） | 收：媒体类，★（独立第三方实测购物数据：近 7 天 Muse 占智能体订单 52%、90 天占订单 46%／支出 43%、平均订单 220 美元；已收 CNBC 11-24 报道的数据源头）；活页，数据每日刷新，数字以 2026-11-26 取文快照为准 |
| Forter「AI shopping agents: which ones actually place orders」（ai.forter.com，2026-11-21 发布、11-25 更新） | 收：industry 媒体类，六款智能体同口径对照（订单、支出、平均订单、结账方式）；scraper 与协议两类结账方式、90 天 scraper 占 70%；活页，数字以 2026-11-26 取文快照为准 |
| allthingsmuse「Muse Can Now Order Groceries Through Gopuff, With Delivery in as Fast as 15 Minutes」（Icarus，2026-11-24） | 收：媒体类；Gopuff 直连 connector：5,000 多种商品、最快 15 分钟送达、自营微仓、99.5% 准确率；公告来源为 BusinessWire 联合公告 |
| allthingsmuse「Muse Placed 51% of AI-Agent Orders on Forter's Network」（2026-11-25） | 不收：本轮所收 Forter 一手数据页的转述，无新信息 |
| allthingsmuse「Muse Produces 70% of the Agent Traffic Human Security Sees」（2026-11-25） | 不收：已收 Adweek 11-25 原文的转述，无新信息 |
| allthingsmuse「Researchers Used a Malicious Webpage to Break Into Muse」（NebuSec，2026-11-21） | 不收：已收 NebuSec 两篇一手研究（inside-meta-muse、meta-muse-credential-exposure）的转述，无新信息 |
| えま「Meta、広告体験へのMuse統合をテスト」（2026-11-26） | 不收：已收 MediaPost 11-24 同事件的转述，无新信息 |
| えま「Muse SparkとWonderの性能を他社モデルと比較」（2026-11-26） | 不收：模型跑分对照，不符合模型资料的收录原则（未说明模型为 Personal Agent 优化或 Muse 如何选模型） |
| えま「AIは「チーム」で働く時代へ」（2026-11-26） | 不收：多智能体趋势散论，无一手材料；涉及未纳入跟踪的产品 |
| えま「MuseとLINEで話す方法」（2026-11-26） | 不收：设计介绍，作者声明未实测 |
| えま「Museアプリは怪しい？」（2026-11-25） | 不收：官方信息汇编的答疑，无一手材料 |
| えま「MuseをPCで使う方法」「Museの音声機能ガイド」（2026-11-26） | 不收：用法指南，无实测记录 |
| えま「Muse Ember」発表まとめ（2026-11-10）、Apple Watch（11-10）、Muse Mail（11-11）、Discord 接続（11-13）、NVIDIA 投资（11-12）、安全点检（11-20） | 不收：窗口外；模型发布、已覆盖事件或用法指南 |
| VR陀螺「Meta帮助中心更新Muse使用指南，AI眼镜用户可体验Muse测试版」（2026-11-19） | 不收：已收 10-27 眼镜 Beta 帮助文档的转述；本轮核对原文无实质更新；Reddit Beta 邀请为二手传闻 |
| CNBC「Meta Muse shopping」购物稿（2026-10-03，Forter 页引用的交易费出处） | 窗口外发现，未收：交易费计划已由已收 11-24 CNBC 稿覆盖 |
| allthingsmuse「A Muse User Is Suing Meta for $75,000」（2026-11-17） | 窗口外发现，暂未收：单一用户索赔，事实未经独立核实，留待 Sky 决定是否补收 |
| aihomebuilding「Muse Can Finally Dim Your Lights」（Tuya，2026-11-20） | 已收（本轮核对，已在库中）；PRNewswire Tuya 公告亦已收 |
| museexplained 四页复查 | 手表页最后核查仍为 11-11，承诺的 11-19 复查仍未出现；Wells Fargo 页承诺的 11-23 复查仍未出现（最后核查仍为 11-17）；Expedia 与电话台账页承诺的复查仍未出现 |
| Medium Meta Policy ANZ 澳大利亚帖（2026-11-17） | 已收为「仅链接」（2026-11-17-medium-anz-muse-stay-in-control），本轮不再重试 |
| Retailgentic「FIRST LOOK: Muse/Walmart Connector…」（Scot Wingo，2026-11-24） | 收：社区类；沃尔玛连接器一手实测：MCP 底层、$100 上限、Diet Dr Pepper 下单、Sparky 智能体对智能体协作 |
| museexplained「Black Friday Through Muse…」（2026-11-27，最后核查 11-26） | 收：社区类；按日期闭环的阴性核查：未发现具名沃尔玛成交与收据，承诺 12 月 4 日复查 |
| Optimus Labs「Two Ways In…」（2026-09-25 首发，11-16 更新） | 收：社区类，★；11 月更新加入第二条攻击链（SKILL 更新改写记忆文件、Ctrl+X 剪切已保存密码），回填 |
| えま「Museに丸投げ」の前に規約チェック（2026-11-27） | 收：社区类；对照官方规约逐项核查 X 流行「丸投げ」用法，判定线为官方連携／官方 API 与否、是否登录后浏览器自动操作 |
| museexplained「Muse Wonder-Trained Models Are Live…」（2026-11-09） | 收：社区类；核查 Meta 11-06 特化模型四项数字，均为 Meta 自述，回填；承诺的 11 月 16 日复查截至 11-27 仍未出现 |
| えま「amazon-muse-talks」（2026-11-27） | 不收：仅整理 Fortune 报道，无一手材料；museexplained 核查页与 TechCrunch 已覆盖同一事件 |
| えま「telegram-bot-guide」（2026-11-26） | 不收：用法指南，作者明言非实测；与已判不收的 LINE relay 篇同判 |
| えま「cue-competitor」（2026-11-27，Manus Cue 对比 Muse） | 不收：Cue 不在跟踪清单；列入候选产品 |
| allthingsmuse 2026-11-24–26 新闻（英国上线、Instagram DM、沃尔玛、亚马逊谈判、蒙大拿调查、WIRED FCA、Forter 51%、Adweek 70%） | 不收：均为已收原文的转述；Academy 系列为提示词模板课，无真实执行记录；「How to Use Muse for Black Friday」「How to Use Muse on Thanksgiving」为用法指南，无新事实 |
| emergent.sh 隐私泄露稿（2026-11-26） | 不收：AI 撰写聚合站，转述 Ars Technica／路透社 11-18 调查 |
| 亚马逊谈判转述：openaimaster、Neowin、FourWeekMBA、dealroom、LinkedIn 新闻故事、aionpulse、finance.biggo、techwhoknows（2026-11-25/26） | 不收：聚合或二手转述；TechCrunch 11-25 稿为已收的媒体记录 |
| kurums.com 网络周简报（11-27）、aifounders.cz（11-27）、fool.com（11-27） | 不收：聚合站转述 Adweek／Digiday，或股票评论，无新产品事实 |
| airiskwire LR-2026-0263 | 不收：事件数据库条目，引 ZDNET 10-27 旧文，内容已覆盖 |
| cryptocompass FCA 稿（2026-11-27） | 不收：转述已收 WIRED 11-26 稿；附带提到的 FCA 11 月 24 日智能体支付指引与英格兰银行 11 月 26 日 AI 智能体金融稳定警告为通用监管内容，非 Muse 专属 |
| Meta One 订阅（2026-09-15 宣布） | 不收：窗口外；Meta AI／社交应用捆绑订阅，非 Muse 智能体产品专属 |
| explainx.ai 电话代打解说（11-12，11-21 更新） | 不收：无实测的解说，该事件已有 4 篇已收资料覆盖 |
| getautomata Muse vs Grok Bot（11-19）、botplaybooks 三产品对比（11-12 更新）、marketingsignals Grok Bot vs Muse 指南（11-27 核对）、Medium Bootcamp 四产品对比（11-02） | 不收：案头对照、无实测，或含事实错误（英国上线日误写 11 月 23 日），或窗口外 |
| macOS zero-day 转述（theroboticsmedia、navsplace、sprk3、safeaiagents） | 不收：9 月事件，已有 Wardle 原始披露与 coderlegion 分析覆盖 |
| ultragamerz「Muse Explained」指南、tandiu.cn 智能体数据库页、agentready.co 11 月 25 日连接器清单 | 不收：案头整理或目录式更新日志，无新信息 |
| 英国上线转述：Social Media Today、The Guardian、MacRumors、Neowin、FourWeekMBA | 不收：二手汇总或转述；FourWeekMBA 英国稿原文可读但为二手汇总 |
| datastudios Meta AI 限额页（11-25 更新） | 不收：含错误（称 Muse 仅在四国） |
| Manus Cue | 2026-11-27 已纳入跟踪清单（manus-cue），不再是候选产品；えま 11-27 对比文（Cue vs Muse）此前按旧范围判不收，待按新范围重判是否收 industry |

| えま「Museはどうやって稼ぐのか」（2026-11-28 JST） | 收：社区类；财报电话会官方表述的手续费模式独立分析，区分「设置した人」与「活跃用户」，Forter 51% 外部佐证；电话会本身按用户决定不单独收录 |
| Isle of Man 信息专员「Consumer facing agentic AI」（Alexandra Delaney-Bhattacharya，2026-11-27） | 收：社区类，★；监管机构视角：英国 ICO 自愿监测与报告安排、GPA 决议、非用户数据与训练退出等隐私风险汇总 |
| OpenClaw「Introducing ShellBench」（Vincent Koc，2026-11-24） | 收：industry 社区类；100 个日常任务基准，12 模型 × 5 框架，Muse Wonder Full 47.4%／Wonder 1.0 39.7%，安全违规 15.7%；模型×框架表据文中图表转录，arXiv 论文记入 altUrls |
| aihomebuilding「Muse Can Buy Your Black Friday Gifts Now」（2026-11-26）、「You Think Your Subscriptions Cost $86 a Month」（2026-11-23） | 不收：前者为已收 Spaces 与沃尔玛公告的评论分析，无一手实测；后者为用法指南加调查数据合成，无 Muse 实测 |
| Retailgentic BFCM 追踪更新（2026-11-27）与 Adobe 数据快讯（2026-11-25） | 不收：前者为 Adobe 通用数据与已收 Forter 数据的合辑；后者无 Muse 一手实测，Forter 51% 已由库中 Forter 页覆盖 |
| allthingsmuse「Muse for Logistics Coordinators」（2026-11-27） | 不收：Academy 提示词模板课，无真实执行记录（与 People Ops、Creators 同判） |
| Cloud Security Alliance Sentinel 绕过研究笔记（2026-11-21） | 不收：AI 辅助生成、未经官方审核，已收 NebuSec 两篇一手研究的二次整理，无新事实 |
| PAEval「Meta Muse vs Zapia」对照页 | 不收：聚合站，汇总他家基准分数，无一手测试；Zapia 为新出现产品名，列入候选产品 |
| Zapia | 候选产品：PAEval 对照页出现的新产品名，等 Sky 决定是否纳入跟踪 |
| impresivai Instagram 私信中文合成稿（2026-11-27）、omnitools.ai FCA 稿（2026-11-27）、scommerce 亚马逊谈判稿（2026-11-27）、tandiu.cn 智能体数据库页 | 不收：已收事件的二手合成或聚合，无新信息 |
| avail.video Claire Vo 基准节目页 | 不收：该期节目已收 industry 条目，本页为视频摘要页，无完整文字稿 |
| raq.com 六产品对照（2026-10-29） | 不收：窗口外；案头对照，无实测 |
| Computerworld、GIGAZINE、af.net 的 ShellBench 转述稿（2026-11-25/26） | 不收：已收 OpenClaw 原文的转述 |
| openaimaster、neoteo、enghyu 特化模型稿 | 不收：已收官方 11-06 研究博客的复述 |
| museexplained 窗口外未评估页（Ember 成本 11-17、OpenRouter／Vercel Ember 计费 11-23、邮箱指南 11-22、试穿 11-20、早期安全事故 11-19） | 窗口外发现，未评估；其中 Ember 类按模型资料收录原则不收，其余待后续轮次决定是否回填 |

| aihomebuilding「When You Die, Your Agent Keeps Working. Nobody Wrote the Off Switch.」（Catherine Chen，2026-11-28） | 收：社区类；数字遗产独立分析：通读 Meta 帮助页与 RUFADAA 对照，无遗产联系人、无停用开关、订阅继续扣费；作者明言尚无真实案例、结论为推断；不触发 ★（无一手实测、无新事件） |
| えま「Museで買い物を頼むとき、指示文で結果はどれだけ変わるか」（2026-11-29 JST） | 收：社区类；同一商品三种问法的购物对照实测，5 项固定需求逐项计分，最便宜全条件候选 12.99 美元；三向对比表图已本地化 |
| えま「Museのスペース活用事例集」（2026-11-28 JST） | 不收：用法指南，无实测记录；内容据官方文档整理 |
| えま「筋トレアプリをプロンプト一発で作る方法」（2026-11-28 JST） | 不收：提示词模板，作者自承未保证完成品、未展示实际建成结果，无真实执行记录 |
| えま「Muse Codeの3Dモデル生成」（2026-11-29 JST） | 不收：Muse Code 内容，不在收录范围 |
| allthingsmuse「Shopping Is Muse's Most Common Use Case, Meta Says」（Icarus，2026-11-28） | 不收：已收资料的综合，无新信息；核心数据出自已决定不收的 Q3 财报电话会 |
| allthingsmuse「Meta Declined the UK Financial Regulator's Offer to Test Muse Jointly Before Its Launch」（Icarus，2026-11-26） | 不收：已收 WIRED 11-26 原文的转述，无新信息 |
| allthingsmuse「Montana Attorney General Leads Multistate Investigation Into Muse Over Privacy Reports」（Icarus，2026-11-26） | 不收：蒙大拿州司法部 11-23 通稿的转述，通稿原文已收 |
| allthingsmuse「Muse for Executive Assistants」（2026-11-29） | 不收：Academy 提示词模板式用法课，无真实执行记录（与 People Ops、Creators 同判） |
| The Verge、Neowin、aionpulse、dealroom、openaimaster、messyfounder 等亚马逊谈判转述稿（2026-11-25/26） | 不收：均为已收 TechCrunch 11-25 稿（转述 Fortune 11-25 独家）同一事件的转述，无新信息 |
| impresivai「Meta puts Muse AI in Instagram DMs amid privacy probe」（2026-11-27） | 不收：TechCrunch 11-24 报道与蒙大拿调查的合成转述，无新信息 |
| urdupoint、news101、findamnow 等沃尔玛黑五转述稿（2026-11-23/28） | 不收：与已收 The Verge、TechCrunch 沃尔玛报道同一事件的转述，无新信息 |
| digestai.news「Agents & tools AI news this week」（截至 2026-11-29） | 不收：周度汇总页，无一手内容 |
| petertheil「Meta debuts Muse Code to take on Anthropic and OpenAI」（2026-11-28） | 不收：Muse Code 发布，不在收录范围 |
| JD Sports 接入 Muse 报道（Simply Wall St，2026-11-25 前后） | 不收：JD Sports 11-24 伦敦证交所公告的二手转述；公告内容已由已收 FourWeekMBA 英国上线稿覆盖 |
| えま「MuseでPDFやスライド、表計算ファイルは作れる？」（2026-11-30 JST） | 收：社区类；四种文件格式各做一次并开文件逐项核对的一手实测，表格计算式真实计算并验证改写后重算 |
| えま「Museの買い物、エージェント注文で過半数に」（2026-11-30 JST） | 收：社区类；以 Forter 11-29 更新数据（53%／229 美元）为核心的黑五复盘独立分析，另汇总 Adobe、Shopify 总裁表态与 eBay 规约细节 |
| えま「AIに書かせた文章が読みにくいとき、直すのは文章ではなく頼み方だった」（2026-11-30 JST） | 不收：正文通篇未说明使用的是 Muse（仅站内推荐出现 Muse），为通用提示词技巧实测，非 Muse 专属实测 |
| allthingsmuse「Muse Placed 53% of Agentic Orders on Forter's Network During Black Friday Week」（2026-11-29） | 不收：库中 Forter 活页的转述，无新信息；活页数字更新（53%）已由えま黑五复盘篇覆盖，库中快照不更新 |
| martechai 亚马逊谈判稿（2026-11-29） | 不收：已收 TechCrunch 11-25 稿同一事件的转述，无新信息 |
| aitoolranked Forter 黑五稿（2026-11-29） | 不收：Forter 数据页的聚合转述，无一手内容 |
| Forter 活页更新（2026-11-29：近 7 天 53%／90 天 47%／平均订单 229 美元） | 本轮不更新库中快照（2026-11-26：52%／220 美元）；变化幅度小，按此前轮次做法只在报告中注明 |
| Reuters「Can an AI shopping assistant make Santa's job easier?」（Arriana McLymore，2026-11-30） | 收：媒体类，★；节日购物一手实测（200 美元预算、11 次结账失败、到货 2/5），亚马逊／Target／Kohl's／Ulta／沃尔玛五家拦截方式与回应；路透社原站 401、Wayback 无快照，改用 wixx.com 全文转载（转载全文） |
| Stocktwits「Meta's Alexandr Wang Flags Muse Growth」（Yuvraj Malik，2026-11-30） | 收：媒体类；下载量破 2000 万（J.P. Morgan 报告引 Sensor Tower，第三方估计、非官方口径）、前 1000 万近 40 天、后 1000 万约 28 天、11-22 单日 60 万次纪录；不触发 ★（非官方披露） |
| aihomebuilding「Muse Is 18+. Your Kid Just Needs Your Unlocked Phone.」（Elena Vasquez，2026-11-29） | 收：社区类；年龄门槛独立分析：商店分级与条款矛盾（美国 Teen／英国 PEGI 12 对 18+）、无家长控制、审批无 PIN 或生物识别记录、记忆文件与非用户数据、Charm 玩具形态；作者声明无公开误用案例、路径为推理非实测；不触发 ★（与 11-15 健康数据审计同判） |
| allthingsmuse「Muse Bought Holiday Gifts in a Reuters Test」（Icarus，2026-11-30） | 不收：已收 wixx.com 路透社全文转载同一事件的摘要，无新信息 |
| aifrontierpost「Meta's Muse placed 53% of AI agents' Black Friday orders — and passed 20 million downloads」（2026-11-30） | 不收：Stocktwits 20M 下载与 Forter 53% 的合成转述，无新信息 |
| えま Notion 連携ガイド／Slack 連携ガイド（2026-11-30 JST） | 不收：作者明言未连接、非实测，官方文档仕様紹介（用法指南） |
| allthingsmuse「Muse for Journalists and Newsrooms」（2026-11-30） | 不收：Academy 提示词模板式用法课，无真实执行记录（与 People Ops、Creators 同判） |
| allthingsmuse「Coached by Muse: Revenge by 55」（2026-11-24） | 不收：幻想足球日记，无可核查的 Muse 执行记录（与 11-10 同系列同判） |
| allthingsmuse「Building a Media Brand with Muse: Issue #8」（2026-11-20） | 不收：窗口外；站点自身运营周记（与 Issue #6、#7 同判） |
| MacRumors「Meta's Muse AI Agent Comes to Instagram DMs」（Juli Clover，2026-11-24） | 不收：已收 TechCrunch 同一事件，新增仅食谱清单等示例细节 |
| explainx.ai、openaimaster.ai、pondero.ai、datastudios.org、vblogz 的 Instagram DM 稿（2026-11-24/26） | 不收：二手解说或案头整理，无一手实测；TechCrunch 原文已收 |
| explainx.ai 电话代打解说（11-12，11-21 更新，11-24 更新） | 不收：无实测的解说，该事件已有 4 篇已收资料覆盖（与 11-21 轮次已判同类行同判） |
| fatjoe.com「Meta Muse Stats November 2026」 | 不收：已收事件与财报口径的统计拼贴，无一手内容（与 11-19 轮次已判同类行同判） |
| Forter 活页更新（2026-11-30：窗口 11-23–29，53%／90 天 47%／平均订单 229 美元，90 天均单 237 美元） | 本轮不更新库中快照（2026-11-26：52%／220 美元）；变化幅度小，按此前轮次做法只在报告中注明 |

| allthingsmuse「Meta Opens Muse Charm Orders at $299, With Store Sales Starting December 3」（Icarus，2026-12-01） | 不收：与已收 TechCrunch、MacRumors、Engadget 同一事件的综合稿，无新信息（Bosworth 帖文与激活期限已由 Engadget 覆盖） |
| allthingsmuse「Muse Reaches 5.2 Million Daily Active Users, Evercore ISI Says」（2026-12-01） | 不收：与已收えま DAU 5.2M 篇同一 Evercore 研报，无新信息 |
| allthingsmuse「Meta Tests Muse as a Follow-Up to Instagram Ads in a Beta in the US and Canada」（2026-12-01） | 不收：MediaPost 11-24 原文已收的转述，无新信息 |
| allthingsmuse「Muse for Retail Store Managers」（2026-12-01） | 不收：Academy 提示词模板式用法课，无真实执行记录（与 People Ops、Creators 同判） |
| allthingsmuse「Coached by Muse: No Kelce, No Problem」（2026-12-01） | 不收：幻想足球日记，无可核查的 Muse 执行记录（与 11-10 同系列同判） |
| えま「MuseにZoomを連携すると何ができる？」「MuseにOutlookメールを連携すると何ができる？」（2026-12-01 JST） | 不收：作者明言未连接、非实测，官方文档仕様紹介（与 Notion／Slack 指南同判） |
| Forbes「Meta Muse's Black Friday Test Shows AI Agents Need Retailer Approval」（Maureen Kerr，2026-11-29） | 未收：直接下载 403、browser.open 按策略拦截，未能取全文；其关键事实（Forter 52%、沃尔玛 Agent Gateway）已由 museexplained 12-01 核查篇引用覆盖；留待后续轮次重试 |
| CNBC 与 The Verge 的 Charm 12-01 报道 | 未核实原文地址，未另收；事件事实已由 TechCrunch、MacRumors、Engadget 三篇首报覆盖 |
| live-feeds.com「Meta's Muse AI Charms can interact with each other」 | 不收：AI 聚合站，称 Charm 售价 129–149 美元，与 12-01 实际发售价 299 美元不符，无法核实出处 |
| hinty.eu Charm 价格页（更新 2026-11-30） | 不收：发售前状态整理页，已被 12-01 发售报道取代 |
| MacRumors 英国上线稿（Tim Hardwick，2026-11-24） | 不收：英国上线已有官方两篇 + allthingsmuse + えま三篇覆盖，无新事实 |
| Windsock「Black Friday 2026: what AI shopping agents told shoppers」（windsockhq.com/bfcm/，2026-11-27 起） | 多产品横测（ChatGPT、Muse、Grok Bot、Dots，28036 次运行、6719 家店），属 industry，交 industry 收集员处理，本轮不收 |
| DataDome 完整报告（定于 12-01 发布，含网络星期一数据） | 本轮未见：Segura LinkedIn 称「完整分析即将发布」，datadome.co 直接访问 403、检索未见报告页，留待下轮 |
| Forter 活页更新（2026-12-01：allthingsmuse 引 Forter 更新数据，11-22–28 一周为 53%，较前一周 51% 上升） | 本轮不更新库中快照（2026-11-26：52%／220 美元）；变化幅度小，按此前轮次做法只在报告中注明；该 allthingsmuse 篇本身判不收（见 11-30 轮次） |

| museexplained「Muse Charm Went on Sale at $299, and Meta's Own Page Lists No Camera and No Microphone」（Marvin Jones，2026-12-02） | 收：社区类；逐项核对 Charm 发售（299 美元、12-01 开售、向 Muse 下单、12-03 进店、12 个月免费 Verizon 5G），新发现为 Meta 官方页 meta.com/muse-charm 未列摄像头与麦克风规格，与 CNBC（前置 500 万／后置 900 万像素、一个麦克风）与 MacRumors（两个摄像头）说法不一；官方页按钮仍为 "Notify me"；Promise Ledger 承诺 12 月 9 日复查三项（规格、进店日期、首年后月费）；不触发 ★（规格核对，无新官方披露、无一手实测） |
| aihomebuilding「I Handed Muse My Tax Return. Four Documents Decide What Happens to It Next.」（Catherine Chen，2026-12-01） | 收：社区类；以 165 页税表为线索通读四份文件（Muse 隐私政策 11-16 生效、补充条款、Meta 全公司隐私政策、Meta AI 服务条款）：训练默认开启、剥离清单不含财务事实、无保留期限、删除不及记忆、责任上限 250 美元、加州单独仲裁；文末 "What this article did not prove" 自述验证限度；不触发 ★（与 11-15 健康数据审计、11-13 Walsh 隐私分析同判，无一手实测、无新事件） |
| Forbes「Meta Muse's Black Friday Test Shows AI Agents Need Retailer Approval」（Maureen Kerr，2026-11-29） | 收：媒体类，转载全文（Forbes 原站 403，改用 Forbes Europe 镜像站转载，原文发表 11-29、转载页标 11-30 更新）；黑五零售商分权独立分析：沃尔玛网关运转细节（Muse 交清单、沃尔玛选货、登录账户、智能体档案设消费上限、以沃尔玛保存的卡按 Walmart.com 价格付款）与 Furner 11-19 财报电话会引言为首次收入；Forter 52% 与库中活页快照印证；不触发 ★（无新官方披露、无一手实测） |
| The Decoder「Meta puts its Muse AI agent into a $299 pocket gadget for US buyers as EU users wait beyond the UK rollout」（Maximilian Schreiner，2026-12-02） | 收：媒体类，彭博 Charm 实测综述，basedOn 填 Bloomberg 2026-12-01（原文付费墙未读）；彭博实测：订餐、购物、预约理发、对话整理成笔记、语音发 Instagram 动态可用，弱信号下反应慢，无电话／视频通话／手机通知，WhatsApp 联系人消息暂不可用，免费额度限制持续使用；欧盟未上市、明年部分国家推出；嵌入视频《How to use Muse Charm》以占位行保存；不触发 ★（本页为短篇二手综述，非完整深度评测原文） |
| CNBC 与 The Verge 的 Charm 12-01 报道（Jonathan Vanian；Jay Peters） | 不收：12-01 轮次已决定不另收；其 distinctive 事实（CNBC 的摄像头／麦克风规格、The Verge 的进店日期与 iPhone／Android 设置）已由本轮所收 museexplained 核查篇收录并注明出处 |
| えま「Muse Charm、299ドルで注文受付開始」（2026-12-02 JST） | 不收：与已收三篇首报及 museexplained 核查篇同一事件；新增仅 2027-12-31 激活期限一点（报道口径）与日本未提供说明，无实测；作者 12-02 自行核对官方页仍为 "Notify me" 一点亦已被 museexplained 篇覆盖 |
| えま Asana／Dropbox 連携ガイド（2026-12-02 JST） | 不收：作者明言未连接、非实测，官方文档仕様紹介（与 Notion／Slack／Zoom／Outlook 指南同判） |
| allthingsmuse「Muse for Restaurant Owners and Chefs」（2026-12-02） | 不收：Academy 提示词模板式用法课，无真实执行记录（与 People Ops、Creators 同判） |
| DataDome「AI Agents Outpaced Humans During Black Friday 2026」（2026-12-01，datadome.co/threat-research/ai-agents-outpaced-humans-during-black-friday-2026/） | 未收：完整报告已发布（Segura 11-30 承诺的 12-01 完整版，含网络星期一数据：结账请求黑五 +77%、网一 +52%，Muse 占结账请求黑五 49%、周末 58%，Claude 27%／30%，ChatGPT 参照流量占 95.3%）；原站直接下载 403、Wayback（含 CDX 接口）无快照，仍无法取全文；留待后续轮次重试；PPC.land 11-30 早期数字稿不收（数字已被已收 Forter 活页与えま黑五复盘覆盖）；crawlerpolicy 的 AI 摘要不收 |
| Forbes 黑五稿（2026-11-29）本轮重试 | 已收为转载全文（见上）：Forbes 原站仍 403，改用 Forbes Europe 镜像站转载全文；DailyFoxNews 全文转载亦可作备选，雅虎财经转载地址记入本条（finance.yahoo.com/technology/ai/articles/meta-muse-black-friday-test-183443437.html） |
| museexplained 四页复查 | 本轮 sitemap lastmod 复核：手表页仍为 11-12、Expedia 页仍为 11-10、电话台账页仍为 11-14、Wonder 训练模型页仍为 11-09，承诺的复查（手表 11-19、Expedia 11-17、电话 11-20、Wonder 11-16）仍未出现；Wells Fargo 页仍不在 sitemap 中 |
| TechCrunch、MacRumors、Engadget、PYMNTS、RuntimeWire、techfyle、sakshipost、freellmarena、MK 的 Charm 12-01 报道 | 不收：TechCrunch、MacRumors、Engadget 三篇已于 12-01 轮次收录；其余为同一事件的转述或综合，无新信息；sakshipost 称 12 月 2 日开售，与 12 月 1 日不符 |
| explainx.ai Charm 价格对照文（2026-12-01 前后） | 不收：报道口径对照解说，无实测；事件事实已被已收三篇首报与 museexplained 核查篇覆盖 |
| aiformortals Muse 指南、rhinorank／firstpagesage 统计页、socialbee 月度汇总（2026-12-02 前后） | 不收：案头整理指南、SEO 统计拼贴或汇总页，无一手实测；firstpagesage 自报 6240 人面板数据（28.4M 账户、8.62M 日活）无法核实出处，不另收 |
| Stripe／Link 黑五智能体消费纪录（The Decoder，2026-12-01 前后） | 不收（本轮不处理）：多智能体通用数据，非 Muse 专属，属 industry 线索，交 industry 收集员判断 |
| aihomebuilding「Muse meeting recap」11-26 篇 | 窗口外（11-26 早于本轮窗口 11-28），本轮未评估 |
| bytewoops 特化模型 47%／38% 核查文（约 2026-11-08） | 窗口外发现，未收：对已收 11-06 研究博客的独立核查，发表日在窗口外 |
| gradually.ai Muse 变更日志 | 地址变更：旧地址 /muse-changelog 返回 404，现为 https://www.gradually.ai/en/changelogs/muse/；最新仍为 11-24 英国上线稿，无新博文 |
| DataDome「AI Agents Outpaced Humans During Black Friday 2026」（2026-12-01）本轮第三次重试 | 未收：原站直接下载仍 403、Wayback（含 CDX 接口）仍无快照，仍无法取全文；留待后续轮次重试 |
| The Verge Charm 12-01 文（Jay Peters）本轮复核 | 可取：hesam.pages.dev 有全文镜像（与原文逐段一致，含 IP54 与进店日期）；仍不另收：其 distinctive 事实已由 museexplained 12-02／12-03 核查篇与官方 12-03 Newsroom 稿覆盖，见 12-01／12-02 轮次已判 |
| CNBC Charm 12-01 文（Jonathan Vanian）本轮复核 | 未收：仍为付费墙，未找到完整转载；其 distinctive 事实（摄像头／麦克风规格、进店日期）已由 museexplained 12-02／12-03 核查篇与官方 12-03 Newsroom 稿收录并注明出处 |
| Bloomberg Gurman Charm 评测（Mark Gurman，2026-12-01）本轮复核 | 未收：Bloomberg 原文付费墙，Wayback 仅有 403 快照（5.6 KB 拦截页），无可读快照；The Decoder 12-02 综述已收；emergent.sh、thethreshold.media、567business、techtimes 等均为二手综述，不另收 |
| museexplained「Charm Hits Meta Stores on December 3」（2026-12-03） | 收：社区类；官方页按钮 12-01 “Notify me”→12-02 “Buy with Muse”、法律披露三项新条款（免费期自激活起算、2027-12-31 前激活、一机一 plan 不可转让、超量降速）、IP54 仅两家媒体报道、12-02 未见门店实拍与完成订单；Promise Ledger 承诺 12 月 9 日复查五项 |
| Meta Newsroom「Meet Muse Charm, the First Device Made Just for Your Muse」（2026-12-03） | 收：官方，★；Charm 进店销售官方确认（Meta Lab 门店、299 美元、首批限量）与首份官方完整规格（前后摄像头 500／900 万像素等）；Takeaways 框在 article 容器外，按页面内嵌文本补入；页首视频以占位行保存 |
| Meta 帮助中心「Learn more about Confidential Virtual Machine for Muse」（/help/superintelligence/947796291517569/） | 收：官方，★；Confidential VM 正式上线：专用硬件保护区、Meta 不可见对话／记忆／文件／代办内容且不用于训练、可见清单、双向切换规则（迁移最长 1 小时、脚本与代码不迁移）、30 天保留、六项暂不支持功能；直接下载返回 400 错误页，正文经页面文本抓取取得；页面不标日期，按收集日期记 12-03 |
| Meta 帮助中心「Muse Charm unboxing, controls and hardware」（/help/muse-charm/1841581116861280/） | 收：官方；Charm 开箱与硬件说明（挂绳、USB-C 口、圆形按钮与指纹、前后双摄像头、麦克风与扬声器、开关机手势）；直接下载返回 400 错误页，正文经页面文本抓取取得；页面不标日期，按收集日期记 12-03，museexplained 12-02 核查称其前一日有更新 |
| えま「MuseにConfidential VMが登場。Metaにも見られない環境に切り替えられる」（2026-12-03 JST） | 收：社区类；以官方帮助为准的 Confidential VM 上线独立整理，附 Secure VM 与 Confidential VM 对照图；是 11-15 健康数据审计篇“Confidential VM 截至 11-03 未上线”的后续进展 |
| Close「Close for Muse」（更新日志，2026-12-01） | 收：社区类；Close 官方连接器上线（Muse 设置 → 连接器中搜索 Close 并连接）；页面未列工具清单与套餐要求（据 ustechautomations 12-01 独立核查）；agentready.co 11-26 连接器清单已列出 Close |
| えま「Muse Wonder、HiL-Bench で 1 位」（2026-12-03 JST，Scale AI HiL-Bench） | 不收：模型跑分对照；作者自承结果未直接测量 Muse 应用，且为第三方模型基准，按模型资料收录原则不收 |
| allthingsmuse「Muse for Contractors and Trades」（2026-12-03） | 不收：Academy 提示词模板式用法课，无真实执行记录（与 People Ops、Creators 同判） |
| Muse Glimmer 30B 发布（2026-12-01，TechGig 等转述） | 不收：模型发布，无 Muse 产品关联；Glimmer 本身已判不收 |
| Meta “No Reset: Evaluating and Training Persistent Agents on Task Sequences” 论文（Medium 转述，2026-12-02 前后） | 不收：持续智能体训练研究论文，目标产品为 OpenClaw、Hermes 等，未提 Muse 产品 |
| smashingapps「What is Muse AI Explained」（更新 2026-12-03） | 不收：案头整理指南，部分说法已过时（称仅四国上线，漏墨西哥／澳大利亚／英国） |
| opencommerce for Muse（Product Hunt 上线，2026-12-02） | 不收：厂商自家上线公告（比价购物连接器），无独立报道；记入本轮报告观察 |
| Aimerce MCP（newsletter.aimerce.ai，2026-12-02） | 不收：厂商自家通讯稿（归因数据 MCP 接入 Muse），无独立报道 |
| Forter 活页更新（2026-12-03：近 7 天 52%／90 天 47%／支出 46%／均单 229 美元，窗口 09-04–12-02） | 本轮不更新库中快照（2026-11-26：52%／220 美元）；变化幅度小，按此前轮次做法只在报告中注明 |
| museexplained 四页复查（本轮 sitemap lastmod 复核） | 手表页仍为 11-12、Expedia 页仍为 11-10、电话台账页仍为 11-14、Wonder 训练模型页仍为 11-09，承诺的复查（手表 11-19、Expedia 11-17、电话 11-20、Wonder 11-16）仍未出现；Wells Fargo 页仍不在 sitemap 中；新增 Charm 进店核查页（12-03，承诺 12-09 复查五项） |
| 研究博客与 muse.ai/blog（本轮） | 无 12 月新帖：研究博客列表页直接下载失败（curl 000）、muse.ai/blog 同样失败，改用检索核对，11 月仍仅 11-09 Ember（模型发布，不收）与 11-06 特化模型两篇 |
| aihomebuilding 最新（2026-12-02 muse-code-wall-two-factor） | Muse Code 内容，不在收录范围，本轮不评估 |
| Meta Newsroom 巴西版「Muse chega ao Brasil conectado às marcas que fazem parte do dia a dia dos brasileiros」（2026-12-03） | 收：官方，★，第八个市场、南美首站；25 家巴西本地连接器分批开放，含 Magalu 70 万次 WhatsApp 购物的表态；葡萄牙语原文，直接下载全文 |
| えま「Muse、ブラジルでも提供開始」（2026-12-04 JST） | 收：社区类；以官方公告为准的巴西上线独立整理，核对八国上线时间线并点出本地品牌捆绑入场的展开模式；注明官方公告未提 WhatsApp 用法、套餐价格与年龄条件 |
| えま「Museに「今日の予定」を丸投げしてみた」（2026-12-04 JST） | 收：社区类；架空样本日程的一日一手实测，7 项任务 4 完成／3 部分完成，区分信息不足与主动不执行两种止步原因；价格比较发现最便宜一项因配送区域外无法使用 |
| Engadget「Meta won't rule out a phone-like device for Muse AI」（Will Shanklin，2026-12-03） | 收：媒体类；Bosworth 与 Dye 在 Bloomberg Power On 播客访谈中表述 Muse 硬件布局（手表、Portal、手机形态设备均在考虑中），新年备忘录标题“2027: It's All About Muse”；basedOn 填 Bloomberg 播客访谈 |
| allthingsmuse「Meta Says Muse Is Reviving Shelved Hardware, Including Smartwatches and Home Displays」（Icarus，2026-12-03） | 收：媒体类；同一访谈的补充报道，独家细节为手表“本身做得很好、缺差异化理由”与公司内部在旧 Portal 设备上测试 Muse；已收 Engadget 同事件报道中没有这两点 |
| Fast Company「Apple's design brain trust went to Meta—then made the Muse Charm」（Liz Stinson，2026-12-03） | 收「仅链接」：媒体类，★（推测）；Dye 与 Sorrentino 专访 + 作者数日上手，Future Design Studio 11 人、11 个月周期、OpenClaw 原型起源等新事实；直接下载 403、Wayback 无快照，页面文本抓取已读到全文、摘要据此写成，原文待补抓；文中“12 月 7 日进店”与官方 12 月 3 日说法不一，照录 |
| MacRumors「Apple's Former Software Design Chief Alan Dye on Why He Joined Meta」（Joe Rossignol，2026-12-03） | 不收：同一 Power On 访谈的另一报道，新增仅 Dye 跳槽背景（晚宴招募、“不必是苹果出了问题”），无 Muse 产品新事实；访谈的 Muse 硬件内容已由已收 Engadget 与 allthingsmuse 覆盖 |
| allthingsmuse「Meta Muse Proves Mark Zuckerberg Never Actually Gave up on The Metaverse」（Bart Hillerich，2026-12-03） | 不收：观点评论（Opinion），以已收事件与财报口径论证元宇宙愿景未变，无新产品事实 |
| Reuters「Meta starts selling $299 Muse Charm AI device」（2026-12-03） | 不收：与已收官方 12-03 Newsroom Charm 稿同一事件，无新事实（首批限量、规格均已在官方稿中） |
| iMasters「Meta's Muse: Shopping Agent Arrives on WhatsApp in Brazil」（2026-12-03） | 不收：巴西上线报道，无超出官方稿与已收えま解读的新事实；WhatsApp 变现角度为编辑评论 |
| DataDome「AI Agents Outpaced Humans During Black Friday 2026」（2026-12-01）本轮第四次重试 | 未收：原站直接下载仍 403、Wayback（含 CDX 接口）仍无快照，仍无法取全文；留待后续轮次重试 |
| Bloomberg Gurman Charm 评测（Mark Gurman，2026-12-01）本轮复核 | 未收：Bloomberg 原文付费墙，Wayback 无快照（此前仅有 403 快照）；The Decoder 12-02 综述已收 |
| museexplained 四页复查（本轮 sitemap lastmod 复核） | 手表页仍为 11-12、Expedia 页仍为 11-10、电话台账页仍为 11-14、Wonder 训练模型页仍为 11-09，承诺的复查（手表 11-19、Expedia 11-17、电话 11-20、Wonder 11-16）仍未出现；Wells Fargo 页仍不在 sitemap 中；Charm 进店核查页仍为 12-03，承诺的 12-09 复查五项未到时间 |
| aihomebuilding sitemap 本轮复核 | 最新仍为 12-02 muse-code-wall-two-factor（Muse Code，不在范围）；其余 11-29–12-01 三篇均已收或已判 |
| Forter 活页更新（本轮取文：近 7 天 52%／90 天 47%／支出 46%／Muse 均单 232 美元、全智能体均单 239 美元，窗口 11-26–12-02） | 本轮不更新库中快照（2026-11-26：52%／220 美元）；变化幅度小，按此前轮次做法只在报告中注明 |
| 研究博客与 muse.ai/blog（本轮） | 无 12 月新帖：两站列表页直接下载失败（curl 000），改用检索核对，11 月仍仅 11-09 Ember（模型发布，不收）与 11-06 特化模型两篇 |
| gradually.ai 变更日志（本轮） | 最新仍为 11-24 英国上线稿，无新博文；页面最后核对时间为 12 月 3 日 04:48 GMT+1 |

| Zocdoc「Zocdoc Brings Seamless, Reliable Appointment Booking to Muse, from Meta」（PR Newswire，2026-12-03） | 收：社区类（厂商通稿，循 Tuya PR 先例），★；Muse 直连 Zocdoc MCP 服务器，覆盖 20 万+核实医生、200+ 专科、1 万个保险计划；首个提供免赔额查询的智能体伙伴；智能体预订自 9 月初起平均约每 12 天翻倍，Muse 自 10 月初起为最大智能体预订来源；Care Access Network 另含 Gemini、Amazon Health AI、Instinct 等 |
| The Verge Decoder「The head of Zocdoc is preparing for a world without websites」（Nilay Patel 访谈 Oliver Kharraz，2026-12-03） | 收：媒体类；完整文字稿（10,707 词），直接下载 The Verge 原文成功（此前轮次称 The Verge 禁直接下载，本轮 curl 返回 200 且含全文）；Kharraz 发表《Welcome Agents》公开信、Zocdoc 从目的地网站转向医疗接入基础设施、智能体预订每 12 天翻倍、信任/核验层论点、改组为总经理制、私募/医院自建直连的竞争、按医生付费模式不变、“31 天才能见到医生”等 |
| TechRadar「I just met Meta's Muse Charm」（Lance Ulanoff，2026-12-02） | 收：媒体类，★；作者借朋友使用一天的 Charm 一手上手（半透明背板、指纹电源键、音量键、挂绳孔与 USB-C；嘈杂环境下后置摄像头识花成功、前置摄像头拍照、录音功能）；Gurman 评测付费墙不可得，这是首篇可取用的主流媒体 Charm 一手上手；10 张实拍图已本地化；正文 “it's is” 为原文笔误，照录 |
| AIHomeBuilding「Muse Remembers Everything. Deleting the Chat Does Not Delete the Lesson.」（Catherine Chen，2026-12-03） | 收：社区类；与库中 2026-10-10《Deleting a Chat Doesn't Erase What Your Agent Learned》不同篇（标题、日期、描述均不同；六分类删除对照表为新内容）；据 Meta 帮助页六类存储，4 类有直接删除路径、连接器数据与习得推断 2 类只能靠 forget skill 尽力而为或整体重置；备份无公开保留期限；作者自述未实测 forget skill 完整度 |
| museexplained「Muse UK Pricing Still Has No Pound Figure in the Sources Checked」（Marvin Jones，2026-12-04） | 收：社区类；核查结论：流传的 Power Maximum £59.99/月在 12 月 2 日《独立报》Andrew Griffin 文中全文检索不到（该文无价格、无 Power、无 Charm、无 ICO）；Meta 11 月 23 日英国上线稿只说免费使用、可选订阅，无英镑价；三份 ICO 声明均无“删除 18 岁前儿童档案”表述；另全文核实了 11 月 27 日《独立报》Jacqui Merrington 一手实测；Promise Ledger 承诺 12 月 9 日复查两项 |
| Spotify Newsroom「Get Even More Out of Spotify With Muse, From Meta」（2026-09-23） | 收：社区类（厂商公告，循 Tuya 先例）；窗口外回填：本轮因 12 月 4 日 Gadgets360 文提及而新发现；库中此前只有连接器普查等处提到 Spotify，无独立页面；Muse 可在 Spotify 上播放/排队、存歌、建歌单、找播客与有声书、按日程定时播放、用 Personal Podcast 把简报/笔记转音频 |
| TNW「Meta is already working on successors to its $299 Muse Charm」（Ana Maria Constantin，2026-12-03）与 Quartz 同题（2026-12-03） | 不另建页：thenextweb.com 被工具策略拦截（browser.open 明确失败，开发者指示不得重复尝试，包括换参或换工具）；qz.com 同样被拦截；aitechnews.digital 有完整转载但为聚合站，不采用；关键事实已由本轮所收 museexplained 英国定价篇“December 3 brought hardware news”一节收录并注明出处（The Verge、TNW、Engadget 据 Bloomberg 播客报道） |
| PYMNTS「Meta Rethinks Shelved Hardware Devices Thanks to Muse」（2026-12-03） | 不收：同一 Bloomberg 访谈的转述，“constellation”等要点已被已收 Engadget 与 allthingsmuse 12-03 篇覆盖，无新事实 |
| Gadgets360 Spotify 文（2026-12-04 表面日期） | 不另收：Muse 相关内容为 9 月 23 日集成公告的复述，实际为 9 月 24 日旧文重现；改为回填 Spotify Newsroom 原文 |
| The Independent「I let Meta's new AI agent Muse organise my life…」（Jacqui Merrington，2026-11-27） | 不另收：一手实测，窗口外 3 天；原文付费墙；mail.hdbka.com 与 cloudfront.net 镜像来源不明不采用；Gadget Review 二手报道与已收 museexplained 核查篇内容基本重合（CMA 一点未见一手出处）；核心事实已由本轮所收 museexplained 英国定价篇全文核实并收录 |
| openaimaster.com Charm“评测” | 不收：案头整理，作者自承未经独立测试（与此前已判同类行同判） |
| explainx.ai Charm 价格“报道 vs 证实”文（12-01/03） | 不收：个人博客解说，此前轮次已判不收，无一手实测；事件事实已被已收首报覆盖 |
| Zocdoc Decoder 访谈的二手转述（techbytes.app、aionpulse、superpowerdaily、pivotnews.ai、aipulselab.tech、dailyaibrief 等） | 不收：与 PR 通稿 + 已取原文的 The Verge 访谈同一事件，不另收 |
| allthingsmuse「Muse for Farmers and Ranchers」（2026-12-04）与「Building a Media Brand with Muse: Issue #9」（2026-11-27） | 不收：前者 Academy 提示词模板课、后者站点周记，按既往判例不收 |
| TechRadar 三篇较早的 Muse 一手文章（新线索，未收） | 《I gave Muse access to my personal data…》（Ulanoff，约 9–10 月，作者自述已用 Muse 近两个月）、《I tried Meta's new Muse AI agent…》、以及《I asked Meta's Muse AI to save me $1,000》（Wang 称可省 1,000 美元，作者实测只省 35 美元）；三篇均为窗口外发现，需下轮决定是否回填；本轮未取全文、未评估 |
| DataDome「AI Agents Outpaced Humans During Black Friday 2026」（2026-12-01）本轮第五次重试 | 未收：直接下载现为 302（www→apex 跳转）后 403；Wayback available 接口无快照；CDX 接口本轮返回 429（此前轮次已用 CDX 确认无快照）；留待下轮 |
| Bloomberg Gurman Charm 评测（Mark Gurman，2026-12-01）本轮复核 | 未收：仍付费墙；Wayback available 对推测地址 bloomberg.com/news/articles/2026-12-01/meta-muse-charm-review 返回空（该地址未经核实）；此前轮次确认 Wayback 仅有 403 快照；The Decoder 12-02 综述已收 |
| Fast Company Charm 设计专访（2026-12-03）本轮复核 | 仍仅链接：直接下载仍 403，Wayback 无快照；原文待补抓 |
| museexplained 复查（本轮） | 四页承诺复查仍未出现（手表页 11-12、Expedia 页 11-10、电话台账页 11-14、Wonder 训练模型页 11-09）；新增：黑五页承诺的 12-04 复查仍未出现（直接核查页面仍显示“Last checked against the live product: November 26, 2026”）；亚马逊谈判页承诺 12-09 复查（未到日期）；Charm 进店核查页承诺 12-09 复查五项（未到日期）；英国定价页新承诺 12-09 复查两项（英镑价；ICO 儿童档案措辞） |
| Forter 活页更新（本轮取文 2026-12-04） | 近 7 天 52%／90 天 47%／支出 46%／Muse 均单 $232（全智能体 $239）；与 12-03 轮次数字完全一致，无变化；库中快照不更新，只记录 |
| 官方渠道（本轮） | Newsroom AI 标签页 12 月仅两篇——Charm 稿（已收）与 Facebook Dating（无关），无新官方稿；gradually.ai 变更日志最新仍为 11-24 英国上线稿；研究博客无 12 月新帖（12-01 的 Muse Glimmer 30B 为模型发布，按模型资料收录原则不收）；muse.ai/blog 直接下载失败（curl 000，与此前轮次一致），检索未见 12 月新帖；meta.com/blog 检索未见新 Muse 稿 |
| allthingsmuse 首页（本轮） | 最新 4 篇：Bosworth 硬件篇（12-03 已收）、Nick Grous 支票篇（12-01 已收）、「Muse for Farmers and Ranchers」（12-04，Academy 提示词模板课，不收）、「Building a Media Brand with Muse: Issue #9」（11-27，站点周记，窗口外，不收）；无新文 |
| えま RSS（本轮） | 最新两篇 12-04 JST（一日实测、巴西上线）均已于 12-03 轮次收过；其余 12-02/12-03 篇已收或已判不收；无新文 |
| museexplained sitemap（本轮） | 新增 2026-12-04 英国定价核查页（已收）；Charm 进店核查页仍为 12-03 |
| aihomebuilding sitemap（本轮） | 新增 2026-12-03 记忆审计文（已收）；其余 11-29–12-01 篇均已收或已判 |
| NPR「AI agents can save you money — but this is what you give up」（Stephan Bisaha，2026-12-04） | 收：媒体类，★；具名用户 Bob Lindsey 一手实测（54.11 美元比价退款、电话代打全年约省 500 美元）与隐私代价对照（富国银行条款、Marketplace 住址事件）；NPR 原文直接下载全文，音频以占位行保存；NPR Illinois 等成员台为同一篇转载，不另收 |
| museexplained「Charm Beat Bosworth's Expectations: Successors, a Revived Smartwatch, and Meta's "2027: It's All About Muse" Plan」（Marvin Jones，2026-12-05） | 收：社区类；Bosworth 访谈报道群逐项来源核查（销量超预期无数字、后续机型探索中、手表复活未证实、手机形态仅“我会考虑”、CNET 三年以上开发期、Dye“更多身体部位”）；Promise Ledger 承诺 12 月 9 日复查四项；不触发 ★（来源核查，无新官方披露、无一手实测） |
| aihomebuilding「You Can Quit Muse and Take Your Memories. You Can't Take Your Agent.」（Jake Kowalski，2026-12-05） | 收：社区类；退出与数据可携带性独立分析，取消／重置／删除／卸载四者区分，六类存储逐项对照；作者自述未实测下载功能；不触发 ★（与 12-03 记忆审计同判） |
| えま「Museに旅行プランを丸ごと作らせてみた。移動時間は何分ズレる？」（2026-12-05 JST） | 收：社区类；镰仓·江之岛一日游计划一手实测，8 区间逐项对照官方时刻表与运费，时间最大偏差约 5 分钟、运费沿用 3 月改定前水平；不触发 ★（单次小规模实测） |
| allthingsmuse「Muse for Personal Trainers and Gym Owners」（2026-12-05） | 不收：Academy 提示词模板式用法课，无真实执行记录（与 People Ops、Creators 同判） |
| allthingsmuse「Building a Media Brand with Muse: Issue #10」（2026-12-04） | 不收：站点自身运营周记（与 Issue #9 同判） |
| TNW「Meta is already working on successors to its $299 Muse Charm」（Ana Maria Constantin，2026-12-03）与 Quartz 同题 | 不另建页：TNW 与 qz.com 被工具策略拦截（12-04 轮次已记，不得重复尝试）；关键事实已由本轮所收 museexplained 12-05 核查篇逐项引述并注明出处 |
| PCMag「Meta Muse Success May Mean More AI Hardware, Considers Phone-Like Device」（2026-12-04）、CNET「Could Meta Muse Revive the Facebook Phone?」（2026-12-04）、MacObserver／Digital Trends／Android Authority／GSMArena／Mobile World Live 同题稿（2026-12-03/04） | 不收：与已收 Engadget、allthingsmuse 12-03 篇及本轮 museexplained 核查篇同一 Bosworth 访谈，无超出核查篇的新事实；CNET 的三项新增（三年以上开发期、Dye 引言、拒绝透露销量）已由 museexplained 篇收录 |
| theoutpost.ai／aitechnews.digital／techloy.com／letsdatascience.com／runtimewire.com／perexpteamworks.com 的 Charm 后续机型稿（2026-12-03/04） | 不收：AI 摘要站或同一访谈的转述，无新信息；其中 theoutpost.ai 与 aitechnews.digital 为聚合站，不采用 |
| BBC「Helpful but awkward: My week with Meta's Muse ahead of its UK launch」（Zoe Kleinman，2026-11-24） | 已收：核查确认库中已有 2026-11-24-bbc-week-with-muse-uk-launch 一页，不重复；museexplained 英国上线核查页（2026-11-25-muse-live-uk）亦已收 |
| TechRadar 三篇较早的 Muse 一手文章（Ulanoff） | 决定回填：三篇均为署名作者的一手实测，与已收 Tom's Guide、Engadget 上手实测同类；第 1 篇《I gave Muse access to my personal data…》（2026-09，近两个月使用）原文地址已核实可直接下载（techradar.com/ai-platforms-assistants/i-gave-muse-access-to-my-personal-data-and-now-i-know-why-personal-agents-are-probably-going-to-change-the-world）；第 2 篇《I tried Meta's new Muse AI agent…》与第 3 篇《I asked Meta's Muse AI to save me $1,000》（作者实测只省 35 美元）原文地址本轮未定位，回填时再定位；回填留待下轮 |
| The Times「Can AI improve my dad skills? I tried it for a week」（2026-11-02 前后，窗口外新发现） | 未评估：为期一周的一手实测（谈低宽带费、订 LAX 停车位等），原文付费墙；是否回填留待下轮决定 |
| Fast Company「Meta's Muse is taking off. So are the privacy concerns」（Mark Sullivan，2026-10-08，窗口外新发现） | 未评估：隐私问题综述（BI 高管删号、Matt Robb 住址事件等），无一手实测；是否回填留待下轮决定 |
| WSJ「I Tried Meta's Muse AI Agent. It's Helpful and Scary at the Same Time.」（Nicole Nguyen，2026-09-29） | 已收（2026-12-06 22:16 轮次，★）：媒体类，一周一手实测；原文付费墙，Wayback 快照仅开头两段，改取 TradingView 道琼斯通讯社转载全文（见本轮新增行「WSJ 取文法」） |
| Rich Rose「Meta Muse Review: What This AI Agent Did in a Week」（2026-09-29，窗口外新发现） | 未评估：个人博主一周实测（订单表、价目表核对、网站清理）；是否回填留待下轮决定 |
| NPR「What to know before using AI agents for holiday shopping」（2026-11-25，窗口外） | 未收：窗口外；多智能体节日购物通用指南，属 industry 线索，交 industry 收集员判断 |
| DataDome「AI Agents Outpaced Humans During Black Friday 2026」（2026-12-01）本轮第七次重试 | 未收：原站直接下载仍 403、Wayback available 接口无快照、CDX 接口返回空，仍无法取全文；留待后续轮次重试 |
| Bloomberg Gurman Charm 评测（Mark Gurman，2026-12-01）本轮复核 | 未收：仍付费墙；Wayback 无快照（此前轮次确认仅有 403 快照）；The Decoder 12-02 综述已收；本轮未重复尝试取文 |
| Fast Company Charm 设计专访（2026-12-03）本轮复核 | 仍仅链接：本轮未复核取文状态（直接下载 403、Wayback 无快照，见 12-04 轮次）；原文待补抓 |
| museexplained 复查（本轮） | 四页承诺复查仍未出现（手表页 11-12、Expedia 页 11-10、电话台账页 11-14、Wonder 训练模型页 11-09）；黑五页承诺的 12-04 复查仍未出现（sitemap lastmod 仍为 11-27，页面仍显示 11-26 核查）；新增 Charm 后续机型核查页（12-05，承诺 12-09 复查四项）；亚马逊谈判页与 Charm 进店核查页的 12-09 复查、英国定价页的 12-09 复查均未到日期 |
| Forter 活页更新（本轮取文 2026-12-05） | 近 7 天仍 52%（11-28–12-04）、90 天订单占比 47%→48%、支出仍 46%、全智能体均单 239 美元→238 美元、90 天倍数 19.3 倍→17.5 倍（窗口滚动至 09-06–12-04 所致）、scraper 占比仍 76%、网络周仍 204 倍、旺季均单仍 224 美元；变化幅度小，库中快照不更新，只记录 |
| Meta 帮助中心订阅页新增电话日额度（Power 10 次/日、Maximum 20 次/日） | 待 Sky 决定是否重做，本轮未动，只在报告中保持可见 |
| 候选产品／观察列表（本轮） | 无新动态：Even、TRAE Bao、Kimi Work、Notis、n8n Nod、Mentat、Miso、open-instinct、Pine、Hark、Vestra、Offhand、Wabi、Genspark Claw、Alice、AionClaw、豆包小豆、Spell、OpenMuse／nanoMuse、LINE 雅虎 Agent i 本轮检索未见新动态；观察列表 Town、Flyme AIOS、Underdog、LightVela、Wajo、Tab、Martin 无新动态（Flyme AIOS 集成 WorkBuddy 待 industry 判断，见 tracking.md） |
| MBI Deep Dives「A Month with Muse」（2026-10-12） | 已收（2026-12-06 22:16 轮次，★）：社区类，一个月长期实测；网站改进、五家车险比价年省 1,530 美元、Meta 广告两周、每周约 2 亿 tokens；取文见本轮新增行「MBI 取文法」 |
| note 夢創人「Museを入れて1か月。AIはどこまで「相棒」になれたのか」（2026-11-23） | 已收（2026-12-06 22:16 轮次，★）：社区类，日文圈一个月持续使用实录；每日与每周固定流程、Muse 与 dots、Grok Bot 共 11 个智能体经共享 Markdown 文件协作成功；取文见本轮新增行「note.com 新版页面取文法」 |
| Qiita《I Tried Meta Muse for a Month》（上轮线索） | 未找到：英文标题精确检索、日文检索、site:qiita.com 多轮均未返回 Qiita 文章；同名检索只返回 WSJ、MBI、note 等文；线索无法定位，留待线索来源核对 |
| えま「Museのメモリ整理のコツ」（2026-11-15，上轮线索） | 不收：原文已删除（note 原站 404、API 亦 404、RSS 无此篇、Wayback 无快照），取不到可信全文；检索缓存仍有全文但无法以脚本取文，不收 |
| chanelleh「I Spent Two Months with Meta Muse's Beta」（Medium，2026-10-01，本轮新发现） | 不收：原站 403、Wayback available 与 CDX 均无快照，取不到全文 |
| xix.ai 快讯称 Meta 推出 Muse Charm（299 美元 AI 可穿戴设备） | 不收：快讯聚合站；事件已核实属实（Meta 12-01 开售、12-03 进店），但事件本身已收（12-01 三篇媒体 + 12-03 官方稿），不另收快讯 |
| TechRadar Ulanoff 另两篇回填（本轮） | 仍未定位：多轮检索未返回原文地址（09-14 数字生活不适、省 1,000 美元实测）；第 1 篇已于 12-05 回填 |
| Gurman 评测全文、Fast Company Charm 设计专访（本轮） | 本轮未再重试（按任务指示），报告中只记一句 |
| museexplained 四页承诺复查（本轮） | 12-09 才到日期，本轮未复查 |
| Gadgets 360「Meta Muse AI Agent Arrives on Mac」（2026-12-04） | 不收：09-17 Mac 应用上线的滞后复述，无新信息；Mac 电脑操作已由 Connect 09-23 官方内容覆盖 |
| Muse Glimmer（2026-12-01，30B 本地编码模型） | 不收：模型资料，按模型收录原则不收（本地 agentic coding，与 Muse 产品无直接关联） |
| allthingsmuse「Muse for Photographers and Videographers」（2026-12-06） | 不收：Academy 提示词模板式用法课，无真实执行记录（与健身教练课同判） |
| weirapp.io「Meta Muse Connectors」（2026-12-04） | 不收：厂商自家 MCP 工具的连接器整理加推广，无一手实测与新事实 |
| live-feeds.com「Meta's Muse AI Charms can interact with each other」 | 不收：AI 摘要站，价格说法自相矛盾（129–149 美元与 299 美元并存），不可信 |
| MadRobot「What Is Meta Muse?」（2026-09-25，常更，12-04 复核） | 不收：案头整理、无一手实测；同站四产品对照已收 industry |
| note すかぼう「タイトルを変えたら、入口は動くのか」（2026-12-05） | 不收：创作者增长日记，Muse 只作助手顺带出现，无 Muse 产品实测 |
| note ミューズ・ワーク「Muse Work 立ち上げの実録」（2026-12-01） | 不收：付费墙后全文取不到；免费预览为招揽文案 |
| tomyree「みゅうとひふみんの実録手帳」第 9 话（2026-12-05） | 未收：漫画连载形式的一手使用记录（分身多机协作），单话内容较薄；已记为新的日文社区来源，待有更充实的分期再判断 |
| Even Realities 2.5.0（2026-12-04） | 候选产品动态：Even AI 新增支持 Muse、Grok Bot、Hark Pro；Even 本身为候选产品，只报告、不建目录、不收 |
| UseWhichTool「Muse vs Dots」（2026-12-06 复核） | 属 industry：两产品对照活页，留待 industry 轮次判断 |
| MBI 取文法（2026-12-06） | Substack API（`/api/v1/posts/<slug>`）取 body_html 转 Markdown；文末订阅推广与投资组合披露删去；5 张截图本地化 |
| note.com 新版页面取文法（2026-12-06） | 本轮 fairdill 文页面已无 `#js_content` 容器，正文在 `div.relative`；用 container.py 定位后 extract.py 抽取 |
| WSJ 取文法（2026-12-06） | 原文付费墙，Wayback 快照仅开头两段；全文取 TradingView 道琼斯通讯社转载（`/news/DJN_...`），页面内嵌 JSON 的 `{"type":"p","children":[...]}` 块重建；以 Blogspot 转载版逐句核对一致；印刷版下载量 500 万与网络版 340 万不同，按网络版照录 |

| allenusesai「Meta Muse 台灣開放完整實測」（2026-12-12） | 收：社区类，中文原文；与已收 12-11 台湾网页版实测同为 12 月 10 至 11 日测试的展开版，逐项 12 件事、耗时与免费额度 7%，附交代原句；27 分钟影片占位 |
| ihchk.blog「Muse 香港調教手冊」（2026-12-12，12-13 更新） | 收：社区类，粤语中文原文后附英文版照录；十个设定与权限防火墙，作者自称两月以 Muse 做全站内容生产（未独立核实），带邀请码已注明 |
| えま「Museに副業を丸投げしたらどうなるのか」（2026-12-12 JST） | 收：社区类；无销路约束下 24 小时副业实验，无成交、无成品，壁垒在销路/信任/收款承接；个人体验 |
| museexplained「WhatsApp's AI-Agent Block Starts December 14」（2026-12-13） | 收：社区类，★；CNET 称封堵包括 Muse 本身与 CMA 称 Muse 位置突出两说冲突，设 12-14 复查台账；CNET 原文地址未定位 |
| aihomebuilding「Meta Bought 64 Percent of Muse's Downloads」（Marcus Washington，2026-12-13） | 收：社区类；Adweek/Sensor Tower 数据独立换算（付费下载约 2240 万、单次下载收入约 9 美分）与正反读法，第三方估计、Meta 未置评 |
| Canaltech「Como criar uma retrospectiva do Instagram com a IA da Meta」（2026-12-12） | 收：媒体类，葡语；Instagram 热门帖与私信连接器一手实测，X 同法受旧帖加载限制 |
| gyomusystem「Meta Museの使い方と料金」（2026-12-12） | 不在本目录收：九项任务实测含与 ChatGPT Dots 同题对照表与分工结论，属跨产品，交 industry 判断 |
| えま「dotsやDuetの方が性能良いのに、なぜMuseが流行っているのか」（2026-12-12 JST） | 不在本目录收：Muse/dots/Duet 三产品普及对照，属 industry，交 industry 判断 |
| The Keyword「Meta's Muse Passes 10 Million Downloads」（2026-12-12）、kentechtimes 同题（12-13）、allthingsmuse 增长转述（12-12） | 不收：已收 Adweek Mendelsohn 专访（12-10，含 1000 万与 200 美元购物篮）与 Adweek 增长停滞（12-11）的转述，无新信息 |
| Notebookcheck WhatsApp 竞争智能体稿（2026-12-13）、Oman Observer 与 Techno Time 上线综述（12-13） | 不收：已收 CMA/TechCrunch Messenger 与海湾上线报道的综合转述，无新信息 |
| digi.no「Meta Muse kan kjenne deg uten at du vet det」（2026-12-11）本轮复查 | 不收：付费墙仅导语，Wayback 20261212081415 快照亦无正文，取不到可信全文；Datatilsynet 表态已由 Tek.no 原文覆盖，其银行追踪实测细节未取得 |
| Forter 活页（2026-12-12 版） | 近 7 天 49%（12-06–12）、90 天订单 49%／支出 47%、Muse 均单 225 美元（全智能体 234 美元）；变化为窗口滚动，库中快照不更新，只记录 |
| hiro03「一日 500 円」30 天实验 | 本轮复查仍只有 Day 0（12-07，付费部分含后续周记），无新结果，留待后续 |
| SmartCompany 澳大利亚小企业稿、台湾官方新闻稿原文 | 本轮仍未定位原文：SmartCompany 内容经二手站转述（付费档 31/149 澳元、端到端加密版 2027 年细节），台湾稿只有中央社等媒体复述；官方澳大利亚稿与四地上线稿已收，不另收转述 |

## 对照旧笔记的判断（2026-11-06）

旧笔记 learning-ai-agent 的 Muse 部分引用而本笔记没有的来源，逐条判断如下（上表已判断的 Forkast、aiweekly、Tech Jacks、Gizmodo、TNW、IT之家转述、DigitalToday、Malwarebytes、dig.watch、Fox News、Subscription Insider、Reuters 人工客服、Muse Spark Open、Windows 博客、David Senra 访谈不重复）：

| 资料 | 判断 |
| --- | --- |
| Bloomberg「After JPMorgan, Charles Schwab blocks unauthorised AI agents…」（2026-10-16，经 Moneycontrol 转载） | 收入 media：嘉信理财 CEO 点名拦截 Muse；IT之家 10-19 的转述不收 |
| Muse Spark 1.1 发布博客（ai.meta.com） | 不收：模型发布，只说可在 Meta AI 应用中使用，没有说明与 Muse 产品的关系 |
| ai.meta.com/tools/muse | 不收：页面由脚本渲染，只有标题 |
| mathrubhumi「Muse AI agent faced security scare before launch」（10-08） | 不收：一手报道是已收的 404 Media |
| runtimewire「Muse has paid $1.2M in bug bounties」、David Singleton 的 X 帖（11-03） | 不收：官方赏金回顾已收 |
| OfficeChai 合作伙伴报道（Shopify、PayPal、Instacart、Expedia，09-23） | 不收：Connect 官方页已收 |
| Times of India、NewsBytes 的 Bill Gates 评价 | 不收：名人观点，无产品信息 |
| trade2spike「Muse Agent Says It Can Manage Your Money」（10-24） | 不收：转述 Yahoo Finance 10-22 的评测和身份盗窃资源中心的评论；Yahoo Finance 原文值得找，下一轮检索 |
| alphaforgeusa「An Agent's Memory Is a Database」 | 不收：评论 TIME 报道的观点文 |
| dev.to ifynx_studio 的 Secure VM 文章 | 不收：已删除（404） |
| 亨利笔记「从 ChatGPT 到 Muse：AI 正在长出“云端身体”」（微信公众号，2026-10-08） | 2026-12-05 收入 industry/community：对照 Muse、Cue、Dots 三款，按规则放行业综合；直接下载返回验证页，由用户在浏览器另存完整网页后抽取 |
| IT之家其余 6 篇（亚马逊封禁、真人代拨电话、小企业版、Gadgets、Windows、Wonder） | 不收：均为转述，对应的一手资料已收 |
| Reuters「Meta starts selling $299 Muse Charm AI device」（2026-12-03，及各站转载） | 不收：与已收官方 12-03 稿及 TechCrunch、MacRumors、Engadget 三篇首报同一事件；新增仅“首批限量”与限 18 岁以上美国用户一点，无实测 |
| news9live「Meta Muse expands to Brazil: Could India be the next market」（2026-12-04） | 不收：巴西上线已收官方稿；印度上线为据代码中 UPI 字样的推测（Kaziukėnas 12-02 X 帖），Meta 未宣布 |
| PYMNTS「Meta Reconsiders Smartwatches as It Expands AI Hardware Plans」（2026-12-04） | 不收：已收 allthingsmuse 与 The Verge Decoder 同一 Bloomberg 播客访谈的转述 |
| theenterprise.news「Meta's AI Shopping Assistant Faces a Real-World Holiday Test」（2026-12-04） | 不收：已收路透社 11-30 实测的 AI 摘要转述 |
| stocktwits「Meta Brings $299 Muse Charm Device To Retail Stores」（2026-12-03） | 不收：与已收三篇首报及路透社同一事件，无新信息 |
| cmotech.uk「Meta Muse signals a new battleground for brand visibility」（2026-12-04） | 不收：观点评论，无新事实（Sainsbury's、WhatsApp、CMA/ICO 均已覆盖） |
| digestai.news Charm 摘要（2026-12-01，更新 12-04） | 不收：AI 摘要站，已收 TechCrunch 原文的摘要 |
| Muse Glimmer 12-01 发布与 10-19 技术报告 | 不收：开放模型发布（本地编码），全文未提及 Muse 产品；与 8-10 研究博客同判 |
| gzmato「Meta Muse Charm Review: $299 AI Hardware Explained」（2026-12-02） | 不收：已收三篇首报的案头整理，无实测 |
| explainx.ai Charm 价格对照与 148% DAU 对照（2026-12） | 不收：已收 CNBC、The Verge 首报与 Evercore 5.2M 事件的对照整理，无新信息 |
| aiandtech.news Muse 话题页、live-feeds.com Charm 互动页、technologymagazine.com Charm 回顾、techbytes.app Charm 转述（2026-12） | 不收：AI 摘要聚合站或已收首报的转述；live-feeds 内容自相矛盾（价格在 300 与 129–149 美元之间摇摆）；technologymagazine 称“仅有少量原型”，与 12-01 开售事实不符 |
| businessbearings「Meta Muse Adds Zocdoc Booking and Deductible Checks」（2026-12-03） | 不收：已收 Zocdoc 12-03 PR 通稿的转述（底稿为 Unite.AI） |
| aihomebuilding「Muse Code wall two-factor」（2026-12-02） | 不收：Muse Code，不在收录范围 |
| SentiSense 官方连接器（更新日志 2026-11-25） | 不收：窗口外；小众第三方连接器厂商自家更新日志，无独立报道 |
| drewmailen.com Muse 连接器目录（常更） | 不收：聚合页；其中 DXL 一条已另收 Retail Dive 原文 |
| ustechautomations「Close for Muse explained」（2026-12） | 不收：已收 Close 12-01 更新日志的案头整理，无新信息 |
| akshayaai.com 连接器页（2026-12-01 自测） | 不收：第三方连接器厂商自家页面，无 Muse 专属新事实 |

## 已知问题

### 帮助中心

- 正文由脚本渲染，直接下载的 HTML 里没有正文，也没有文章列表。
- 取正文：用网页抓取工具读取，要求逐字返回全文；抽查两三句关键句，与检索结果中的原文对照。
- 取日期：直接下载的 HTML 中有 JSON-LD，含 `dateCreated` 与 `dateModified`。`date` 用 `dateModified`，`dateNote` 记下 `dateCreated` 与页面显示的相对时间（如「Updated: 8 weeks ago」）。部分页面的 `dateCreated` 早于产品发布日期，照录即可。
- 找文章：帮助中心首页不能列出文章，用限定 `meta.com` 的检索逐个主题查找。同一篇文章有 `/help/superintelligence/`、`/help/artificial-intelligence/`、`/en-gb/help/...` 等多个地址，编号相同即为同一篇；`sourceUrl` 用 `/help/superintelligence/<编号>/`，其他地址不必列入 `altUrls`，按编号去重。
- 个别文章在 `/help/superintelligence/<编号>/` 下抓取只返回标题（如 Mac 一篇 1126304576638594），换成 `/help/artificial-intelligence/<编号>/` 即可；`sourceUrl` 仍写 superintelligence 路径，实际抓取的地址写入 `altUrls` 并在 `dateNote` 说明。
- 表格抓取后可能丢失单元格边界，按文字顺序还原为表格，并加译注说明。
- 已收（2026-11-04）：入门 1331373868832401、Artifacts 2074655449783957、指导与批准 1385290430137537、Mac 1126304576638594、提醒与计划任务 1484325780075655、数据管理 2225571704857152、个性与记忆 995796179982326、技能 2797651547267109、连接器 1687253048996149、浏览网页 2124746764949121、付款 1436362127544482、隐私与安全 1047255454427887、关于订阅 1021145227643680、订阅中心 1625680452306909、眼镜 Beta（ai-glasses）1391796469223757。
- 已知未收（订阅中心链接出的子文章，`/help/subscriptions/<编号>/`）：订阅 Muse 1627861775532967、管理订阅 28510110068583598、取消订阅 1348439670603568、被撤销的订阅 1754278722450348、购买额外令牌 28153473374286914、Meta 订阅计费 2534285893740819；帮助中心首页 1303670544995562。

### Meta Newsroom（about.fb.com）

- 页首的「要点」（Takeaways）框不在 `<article>` 容器内，只抽 `<article>` 会漏掉；要单独抽取，放在正文之前。
- 页面顺序为：标题、头部视频、要点框、正文。视频是 `<video>` 标签，`<source>` 中有 mp4 地址，按占位行保存。
- `date` 取页面标题下显示的日期。`article:published_time` 是 UTC 时间，可能比显示日期晚一天（例如新加坡上线稿显示 October 27，元数据为 10-28T00:00 UTC），两者不一致时在 `dateNote` 记下元数据。`article:modified_time` 对应 `updatedAt`。
- 正文中的幻灯片（`div.jetpack-slideshow`）把引语做成图片，文字在 `data-gallery` 属性的 JSON 里（每项的 `alt`）。逐张下载图片，在 `original.md` 中按替代文本写成引用块；替代文本为空的，看图转录，并在收录说明中写明。
- 图片下载时在地址后加 `?w=960` 取缩小版，原图通常每张数百 KB 到 1 MB。
- 链接中的跟踪参数（如 `srsltid=`）去掉，其余照录。
- 作者字段为站点编辑账号（如 heathera），不是署名作者，不填入 `author`。

### 同一篇文章的多个官方地址

| 文章 | 地址 |
| --- | --- |
| 我们如何设计 Muse | `introducing.muse.ai`、`muse.ai/blog/how-we-designed-muse` |
| 我们如何将安全构建进 Muse | `security.muse.ai`、`research.meta.ai/blog/security-and-safety-for-ai-agents-our-approach-with-muse`、`muse.ai/blog/security-and-safety-for-ai-agents-our-approach-with-muse` |

收录时 `sourceUrl` 取发布稿中链接的地址，其余写入 `altUrls`。

### introducing.muse.ai

- 图片地址形如 `/_next/image?url=...`。下载时用 `/_next/image?url=<编码后的路径>&w=1080&q=75`，并带请求头 `Accept: image/png,image/jpeg`，得到 1080 像素宽的 PNG 或 JPEG；原图可能有数 MB。保存时去掉文件名中的哈希后缀。muse.ai 的博客同样适用。
- 页首视频「Muse organizing everyday life」由脚本加载，取不到视频地址，用封面图加指向页面的占位行。

### research.meta.ai（研究博客）

- Next.js 页面。正文能直接抽取，但图表、基准表、演示视频由脚本渲染：静态 HTML 只有空的 `<figure>` 占位，图片路径和替代文本在内嵌的 RSC 数据里。用 `collect-sources/scripts/rsc_media.py` 取出，再用 `figures.py` 看占位的位置（每个占位前一段文字），按位置放回。
- 图片取浅色版：`/articles/<文章>/images/<名称>-light-v<n>.webp`；页首图在 `/articles/<文章>/hero/`。
- 标签页式演示（多个演示共用一个占位）写成一行占位加列表，列出每个标签和图注。
- 视频地址是带过期签名的 fbcdn 链接，占位行链接到文章页面。
- 文章页显示的日期和 `article:published_time` 一致。
- 2026-11-05：研究博客列表页（`research.meta.ai/blog/`）直接下载返回 403，浏览器因组织策略拦截；本轮改用检索核对，未发现 11 月 2 日之后的新文章。
- 2026-11-06：研究博客列表页直接下载恢复（200），新帖 `/blog/specialized-models-for-muse-and-metaai`；文中图表以 HTML 数据表形式呈现，可直接抽取还原。
- 2026-11-08：研究博客列表页直接下载又返回 403，浏览器读取确认 11 月仅 11-06 特化模型一篇，无新帖。
- 2026-11-09：同上，直接下载 403，浏览器读取确认 11 月仅 11-06 特化模型一篇，无新帖。
- 2026-11-09（22:16 轮次）：列表页直接下载与 browser.open 均返回 403；经检索核对，11 月 9 日新帖仅 Muse Ember 一篇（模型发布，不收，见判断记录）。
- 2026-11-11（22:16 轮次）：同上，直接下载 403，browser.open 返回 403 后改用 live browser 读取，确认 11 月仅 11-09 Ember（模型发布，不收）与 11-06 特化模型两篇，无新帖。
- 2026-11-12（22:16 轮次）：同上，直接下载与 browser.open 均返回 403，改用 live browser 读取，确认 11 月仅 11-09 Ember（模型发布，不收）与 11-06 特化模型两篇，无新帖。
- 2026-11-12（10:16 轮次）：同上，直接下载与 browser.open 均返回 403，改用 live browser 读取，确认 11 月仅 11-09 Ember（模型发布，不收）与 11-06 特化模型两篇，无新帖。
- 2026-11-16（10:16 轮次）：同上，直接下载与 browser.open 均返回 403，改用检索核对，11 月仅 11-09 Ember（模型发布，不收）与 11-06 特化模型两篇，无新帖。
- 2026-11-05 补跑：muse.ai/blog 列表页无新文章（最新仍为 11-02 赏金回顾）；Newsroom AI 标签页 11 月仅语音稿一篇。
- 2026-11-27：列表页直接下载失败（curl exit 56，0 字节），browser.open 被控制平面拦截（control_plane_destination_blocked，勿重复请求）；改用检索核对，11 月仍仅 11-09 Ember（模型发布，不收）与 11-06 特化模型两篇，无新帖。muse.ai/blog 同日 browser.open 同样被拦截，改用检索核对，gradually.ai 的 Muse Changelog 显示 11 月无新博文（最新仍为 11-02 赏金回顾）。
- 2026-11-27（22:16 轮次）：检索复核，11 月仍仅 11-09 Ember 与 11-06 特化模型两篇，无新帖；Newsroom 主站最新为 11-27 Instagram for TV（与 Muse 无关），英国上线两篇官方稿已在库中。
- 2026-11-30：列表页直接下载失败（curl 000，0 字节），muse.ai/blog 同样失败；改用检索核对，11 月仍仅 11-09 Ember（模型发布，不收）与 11-06 特化模型两篇，无新帖；gradually.ai 的 Muse Changelog 显示最新仍为 11-24 英国上线稿。
- 2026-12-04（22:16 轮次）：列表页直接下载失败（curl 000，0 字节），muse.ai/blog 同样失败；改用检索核对，12 月研究博客无新帖；Glimmer 12-01 发布为开放模型（本地编码），全文未提及 Muse 产品，不收；Newsroom AI 标签页 12 月最新仍为 12-03 Charm 稿；gradually.ai 变更日志最新仍为 11-24 英国上线稿。

### about.fb.com 抽取脚本

`scripts/extract_fb.py <html>` 依次输出标题、日期、要点框、正文，并把视频和幻灯片引语替换为 `[VIDEO ...]`、`[IMG 地址 | 替代文本]` 标记。

- 2026-11-17：`skills/collect-sources/scripts/extract_fb.py` 不存在（目录中只有 container.py、extract.py、figures.py、localize_images.py、rsc_media.py、shrink_images.py），skill 引用但脚本缺失；本轮改用 `extract.py <html> article` 抽取，澳大利亚上线稿的 Takeaways 框位于 `<article>` 容器内，未漏取。

### aihomebuilding（2026-11-22）

- 正文容器为 `article.article-body`；直接下载全文，头图为装饰图，未收。
- 2026-11-22 站点改版：旧短 slug 全部失效——7 个旧地址返回 404 无跳转，11 个返回 308 跳转到去 `.html` 的新地址，3 个本来就无 `.html`、仍返回 200。新规范地址为 `https://aihomebuilding.com/stories/muse-<slug>-2026`（无 `.html`）。本轮已批量更新已收 18 个页面的 sourceUrl（含 industry 四智能体对照页 1 篇），另修 7 个 original.md 头部残留的新 slug + `.html` 形式。
- 2026-11-27（22:16 轮次）：sitemap 可取最新文章；11-26 假日购物篇与 11-23 订阅审计篇均判不收（前者无实测的评论分析，后者为用法指南加调查合成）。
- 2026-12-05：sitemap 新增 12-05 退出可携带性文（已收，作者 Jake Kowalski，12-03 记忆审计的后续）；其余 12-01 税表篇、12-02 Muse Code 文均已收或已判。
- 该站 10 月 10 日至 11 月 6 日间 20 篇 Muse 独立分析此前漏收，本轮已回填全文。

### museexplained（2026-11-22）

- 2026-11-26：Wells Fargo 份额核查页原地址（/guide/muse-wells-fargo-share-figure-check/）返回 GitHub Pages 404，且已不在该站 sitemap 中，页面或已迁移／删除；已收页面的 sourceUrl 暂未改动，待发现新地址再更新。
- 2026-11-27：四页承诺的复查仍未出现：手表页最后核查仍为 11-11（承诺 11-19）、Expedia 页仍为 11-09（承诺 11-17）、电话台账页仍为 11-13（承诺 11-20，正确地址为 /guide/muse-can-call-businesses-paid-subscribers/）；Wells Fargo 旧地址仍 404，新地址未找到。Wonder 训练模型核查页承诺的 11 月 16 日复查亦未出现。
- 2026-11-27（22:16 轮次）：sitemap lastmod 复核，四页承诺复查仍未出现；Wells Fargo 旧地址仍 404。
- 2026-11-29（10:16 轮次）：sitemap lastmod 复核，四页承诺复查仍未出现（手表页 11-12、Expedia 页 11-10、电话台账页 11-14、Wonder 训练模型页 11-09）；Wells Fargo 页仍不在 sitemap 中。
- 2026-11-26：新增亚马逊谈判核查页（/guide/amazon-meta-muse-shopping-blockade-talks/，JSON-LD 标 11-26，最后核查 11-25），Promise Ledger 承诺 12 月 9 日复查协议／条款／时间表三项。
- 2026-12-04：新增英国定价核查页（/guide/muse-uk-pricing-no-pound-figure-599-claim-not-in-independent/，12-03 核查），Promise Ledger 承诺 12 月 9 日复查英镑价与 ICO 儿童档案措辞两项；黑五页承诺的 12-04 复查仍未出现（页面仍显示“Last checked against the live product: November 26, 2026”）；亚马逊谈判页与 Charm 进店核查页的 12-09 复查均未到日期。
- 2026-12-04（22:16 轮次）：黑五页承诺的 12-04 复查仍未出现（页面仍为复查前状态，Promise Ledger 仍写将于 12 月 4 日复查）；sitemap lastmod 显示最新页仍为 12-04 英国定价核查页（已收）。
- 2026-12-05：新增 Charm 后续机型核查页（/guide/charm-beat-bosworth-expectations-successors-smartwatch-2027-plan/，12-05，Promise Ledger 承诺 12 月 9 日复查四项：销量数字、后续机型获批、手表确认、手机形态决定）；黑五页承诺的 12-04 复查仍未出现（sitemap lastmod 仍为 11-27）；四页承诺复查仍未出现（手表页 11-12、Expedia 页 11-10、电话台账页 11-14、Wonder 训练模型页 11-09）；亚马逊谈判页与 Charm 进店核查页、英国定价页的 12-09 复查均未到日期。

- 旧根地址已 404，文章移至 `/guide/` 新地址（如手表页现为 `/guide/muse-on-apple-watch-and-wear-os/`）；仓库已收的两页 sourceUrl 本来就是 `/guide/` 形式，无需修复。
- 该站三页承诺的复查（手表 11-19、Expedia 11-17、电话台账 11-20）截至 11-23 均未出现：手表页最后核查仍为 11-11、Expedia 页仍为 11-09、电话台账仍为 11-13；Wells Fargo 页承诺的 11-23 复查亦未出现（最后核查仍为 11-17，11-23 轮次核对）。

### allthingsmuse（2026-11-30）

- `/sitemap.xml` 返回 404 页，无站点地图；首页列出最新 4 篇，可据此核对当轮新文。
- 2026-12-04（22:16 轮次）：Muse News 标签页最新为 12-04 周记 Issue #10（站点运营周记，不收）；12-01 以来新文均已判过，无新增。
- 2026-12-05：首页无新 Muse News（最新仍为 12-03 Bosworth 硬件篇，已收）；新增 Academy「Muse for Personal Trainers and Gym Owners」（12-05，提示词模板课，不收）与周记 Issue #10（12-04，站点周记，不收）。

### えまのMuse活用ガイド（2026-11-22）

- 新渠道：日文个人实测站 `muse.emma-muse.com`，作者 えま。正文容器为 `div.article-body`；直接下载全文；头图为装饰图，未收；升级画面截图等实测图片已本地化到 `images/`。
- 该站以“免费档为 Spark、有料档为 Wonder”为前提设计对照，依据为官方文档与应用内升级画面说明；与待决的 Wonder 切换事实为同一问题，照录前提与实测结果，不作定论。
- 2026-11-26：该站文章列表为 JS 渲染，直接下载首页拿不到文章链接；RSS 在 `/feed.xml`（约 66 篇），可直接取最新文章、链接与发布日期（日本时间）。
- 2026-11-27（22:16 轮次）：RSS 继续可用；新文章 muse-monetization（11-28 JST 发布，美东 11-27 20:50）已收。
- 2026-12-04（22:16 轮次）：sitemap 无 lastmod；抽查 4 篇未入库文章的日期——ads-beta、LINE relay、invite-code 均为 11-26（已判不收），Charm 订单篇 12-02 JST（已判不收）；无 12-04 JST 新文。
- 2026-12-05：RSS 新增 12-05 JST 镰仓旅行计划实测（已收）；其余 12-04 JST 两篇均已于 12-03 轮次收过。

### Personal Agent Bench（2026-11-22）

- 评测汇总页正文容器为 `main#main`；页面只标注最后修改日期、无发布日期，`date` 取最后修改日期并以 `dateNote` 注明；作者未署名。


### Forter 数据页（2026-11-26）

- ai.forter.com 的两页（Muse 单产品页与六款排名页）是活页数据指南，数据每日刷新。BFCM 页（ai.forter.com/agentic-bfcm）为同一系列的季节性活页，2026-11-24 发布，数字每日刷新；本轮按 11-26 取文时快照收录，见 industry 2026-11-24-forter-agentic-bfcm-2026。`date` 取发布日期 2026-11-21，`updatedAt` 取最后修改日期，`dateNote` 写明数字为取文时快照；以后轮次发现修改日期推进且数据有实质变化时，按 source-page.md「原文更新」规则更新已有页面，不另建新页。

- 2026-11-27：BFCM 活页为滚动窗口、每日刷新，媒体最新引用为 51%／219 美元（截至 11-24 的一周）；库中快照为 2026-11-26（52%／220 美元，近 7 天 11-19–25），本轮不更新库中页面，只在报告中注明最新数字。
- 2026-11-27（22:16 轮次）：媒体最新引用仍为 51%／219 美元（截至 11-24 的一周，CNBC）；库中快照不更新，只在报告中注明。
- 2026-11-29（10:16 轮次）：媒体最新引用为 50%（11-17–23 一周，Forter 页 11-23 更新）／CNBC 取 51%（截至 11-22 的一周）；库中快照仍为 2026-11-26（52%／220 美元），本轮不更新。
- 2026-12-04：取文数字与 12-03 轮次完全一致（近 7 天 52%／90 天 47%／支出 46%／Muse 均单 232 美元、全智能体均单 239 美元），无变化；库中快照不更新，只记录。
- 2026-12-05：排名活页更新至 12-04 版（近 7 天仍 52%、90 天订单占比 47%→48%、支出仍 46%、全智能体均单 239 美元→238 美元、90 天倍数 19.3 倍→17.5 倍为窗口滚动至 09-06–12-04 所致、scraper 占比仍 76%）；BFCM 活页网络周仍 204 倍、旺季均单仍 224 美元；变化幅度小，库中快照不更新，只记录。

### The Verge 与 TechRadar（2026-12-04）

- The Verge 直接下载本轮成功：curl 返回 200 且含 Decoder 完整文字稿（此前轮次称 The Verge 禁直接下载）；正文在 `#article-body` 之外，抽取后需删页面导航、作者简介块与节目页脚，作者头像为装饰图不收；追踪跳转（go.skimresources.com）还原为直达地址。
- TechRadar：browser.open 曾 403，改用 curl + `extract.py '#article-body'` 取全文成功；正文含分享按钮、通讯订阅、会员推广与“延伸阅读”区块需删；图集每图在抽取中出现 3 次（1200/1280/原图），只保留 `-1200-80.jpg` 各一张；单张图也统一取 `-1200-80.jpg` 版；10 张实拍图本地化后单张 66–97 KB。
- thenextweb.com 与 qz.com 被工具策略拦截（browser.open 明确失败），开发者指示不得重复尝试，包括换参或换工具；聚合站转载（如 aitechnews.digital）不采用。


## 命名约定

- 帮助文档 slug 以 `help-` 开头，例如 `2026-09-08-help-guidance-and-approval`。
- 日文资料 slug 用英文意译。

## 2026-12-14 定向补收（connectors 主题分析中发现的一手出处缺口）

用户要求在分析会话里补收，不是一轮完整收集，「最后收集日期」不改。

| 资料 | 判断 |
| --- | --- |
| The Straits Times「OCBC blocks AI agents like Muse from transacting on users’ behalf; other banks discourage use」（12-06） | 收（媒体，待翻译）：此前只有 museexplained 12-07 的转述；原站页面标注免费阅读，直接下载可取全文（此前 10-28 一篇按付费墙走 AsiaOne 转载，这次原站可读）；AsiaOne 12-07 转载记入 altUrls |
| IBTimes Singapore、The Paypers、Fintech News SG、Sumsub、People Matters 等转述 | 不收：同一报道的转述 |
| 线索：海峡时报所链 MAS 局长提醒「不要把金融账户登录信息交给 AI 智能体」（11 月）与「Singapore authorities urge strict limits on AI agent autonomy」两篇 | 12-15 已收，放 industry/sources/media：2026-11-19-straits-times-mas-chief-agent-credentials（MAS 局长提醒与「know your agent」协议）、2026-11-06-straits-times-singapore-agent-advisory（CSA、GovTech、IMDA 五步提示，products 列 muse）；12-15 另收提示原文 2026-11-06-csa-govtech-imda-personal-ai-agents-advisory（CSA AD-2026-015 所附 8 页 PDF，含 Muse 逐项演示的附录 B） |
