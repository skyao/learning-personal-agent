---
name: collect-manus-cue
description: 收集 Manus Cue（Manus / Butterfly Effect）的资料时使用：Cue 的官方渠道、抓取方法、收录范围与已知问题。与 collect-sources 配合使用，通用流程与页面规则见 collect-sources。
---

# 收集 Manus Cue 资料

通用流程、页面模板与翻译规则见 `skills/collect-sources/SKILL.md`。本文件只记录 Manus Cue 特有的内容；与通用规则冲突时，以本文件为准。

## 状态

| 项目 | 值 |
| --- | --- |
| 产品目录 | `content/zh-cn/docs/manus-cue/` |
| 发布日期 | 2026-09-28（与 Manus 2.0 同日，抢先体验，凭邀请码） |
| 最后收集日期 | 2027-01-01（11:16轮：无新收；邀请码帮助页原文更新至12-21版（注册/促销Plus/重置币分离）、Wallet帮助页更新至12-24版（移动App加卡步骤），两页旧译文删除待重译；help.cue.im最新更新12-24，Manus博客最新仍12-28模型评测文不涉Cue）；2026-12-31（美东22:25轮，即UTC 01-01 03:25，晚于23:16轮：无新收；官方博客与帮助中心无新条目）；2026-12-31（23:16轮：无新资料；Manus博客12-28模型评测文非Cue不收，help.cue.im最新仍12-21）；2026-12-31（11:16轮：套餐与价格帮助页原文更新至12-21版★（注册不自动附带免费Plus的官方确认，旧译文移除待重译）；窗口内无新公告）；2026-12-31（补齐 12-13 以来：新收官方帮助 2 篇（通话录音、验证失败）；赠送 Plus 收尾信号见报告）；2026-12-13（22:16 轮次：窗口内无新资料，补收 help.cue.im 机制页 5 篇官方（Memory/Dream/Instructions 三层、消息连接明确 Slack 已不在 Messaging 提供 ★、电话号码新购 9.99 美元/月定版、Wallet 支付授权、数据与隐私含 Memory 账号级共享不保证隔离 ★，页面最后修改 11-18 至 12-01）；其余帮助页多为操作步骤暂不收，Sky 若要全量补齐再收；博客最新仍 12-07 非 Cue 稿，帮助中心仍 39 篇无 12-11 后更新，App Store 仍 26.19.14）；2026-12-13（10:16 轮次：新收 6 篇——官方 4 篇（help.cue.im 独立帮助中心本轮发现已上线、共 39 篇，12-11 更新的注册/邀请码两篇写明新用户无需邀请码 ★，套餐与价格、用量额度两篇）、媒体 1 篇（Founder Park 张涛对话 12-07 节选补收 ★）、社区 1 篇（Parallel 12-10 发布文 Cue 案例节选 ★）；原文更新 2 处——App Store（26.19.14，介绍删免费 Plus 句、日本号码下线、Cloud Computer 39 美元重新列出、317.2 MB，两次下载一致）与 Google Play（Updated Dec 12，改名、介绍删免费 Plus 句、100K+）旧译文移除待重译；博客最新仍 12-07 DesignArena 非 Cue，Manus 帮助中心仍 131 篇、最新仍 12-09 Slides 非 Cue，Homebrew cask 1.2.11（12-12）只有版本号，@CueAgents 未见 12 月新帖；help.cue.im 12-01 批量更新的 14 篇与 11 月文章未逐篇收，留待后续判断）；2026-12-12（22:16 轮次：本轮无新资料；博客最新仍 12-07 非 Cue，帮助中心无新 Cue 文，App Store 升至 26.19.14、Google Play 26.19.15 均无实质变化不更新存档）；2026-12-12（10:16 轮次：本轮无新资料；博客最新仍 12-07 非 Cue，App Store 仍 26.19.13，Google Play 升至 26.19.15（12-12）正文无实质变化不更新存档）；2026-12-11（22:16 轮次：本轮无新资料；App Store 仍 26.19.13，博客无 12-07 后新 Cue 文）；2026-12-11（10:16 轮次：本轮无新资料；Manus 博客最新仍 12-07 DesignArena（非 Cue），帮助中心 131 篇无新 Cue 文，App Store 仍 26.19.13，Google Play 26.19.14 介绍正文与已收页一致、只改日期版本号不更新；SEO 对照与目录站均不收）；2026-12-10（22:16 轮次：本轮无新资料；Manus 博客最新仍 12-07 DesignArena（非 Cue），帮助中心 131 篇无新 Cue 文，App Store 仍 26.19.13 与存档一致，Google Play 仍 Dec 9；Homebrew cask 升至 1.2.10（12-10）只有版本号不收；放弃 stringers.io 应用情报估算（80K 安装/收入估计无一手来源）、nmbr.ai 多产品格局文（属 industry、主体为自家未建成计划，nmbr 作候选线索待 Sky 决定）、榜单与已判目录站）；2026-12-10（10:16 轮次：无新收资料，App Store 页原文更新 1 篇——版本 26.19.13（12-10，仅 Bug Fixes）：内购新增加拿大电话号码 9.99 美元，Cloud Computer 39 美元一档不再列出，美国电话号码仍出现三次，当日两次下载结果一致；应用介绍正文、语言（23 种）无变化，安装包 313.7 MB→313.9 MB；已覆盖 original.md、旧译文移除待重译；Google Play Updated Dec 9，介绍文字与已收页一致，只改日期不更新；博客 createdAt/updatedAt 最大均为 12-07（DesignArena 幻灯片文，非 Cue）；帮助中心全量核对仍为 131 篇，最新仍为 12-09 Slides 优惠（不提 Cue）；Homebrew cask 仍为 1.2.9（12-08）只有版本号；@CueAgents 12-01–12-10 未见新帖（检索无结果、Wayback CDX 无快照），最新仍为 11-30「Introducing Cue's phone」（已判不收）；检索命中均为已判过资料——openassistant.us 三篇对照、SpeakerDeck 十产品简报、hail.so 榜单属 industry，RedReplier 连接器指南、integrated.social、ClawdBytes、toolworthy、nearfi、apkcube 均不收）；2026-12-09（22:16 轮次：原文更新 1 处——App Store 页更新（版本 26.19.11→26.19.12，页面显示 2h ago，约 2026-12-09 美东晚间发布；应用名由 Cue by Manus 改为 Cue: Your Personal AI Agent，旧地址 301 跳转至新 slug，已记入 altUrls；安装包 315.1 MB→313.7 MB；内购列表逐项一致，美国电话号码仍出现三次；旧译文已移除，待重新翻译）；Google Play Updated on 变为 Dec 9 但介绍文字逐字一致，按惯例不更新）；2026-12-09（10:16 轮次：本轮无新资料；App Store 仍为 26.19.11（12-08，仅 Bug Fixes），内购列表与 12-08 存档逐项一致（US Phone Number 三次、香港/日本/新加坡号码 9.99 美元、Cue Plus 20 美元、Cue Pro 100 美元、Cue Max 200 美元、Cloud Computer 39 美元），当日两次下载结果一致，安装包仍为 315.1 MB，不更新页面；Google Play Updated Dec 8，介绍文字与已收页逐字一致，只改日期，不更新页面；博客最新仍为 12-07 DesignArena 幻灯片文（讲 Manus 2.0、非 Cue，不收），列表页 createdAt/updatedAt 最大均为 12-07；帮助中心全量核对由 130 篇变为 131 篇，新增 1 篇为 12-09 的 18947375 限时免费 Slides 优惠（Manus 本体功能，正文 0 次提到 Cue，不收），12-01 之后其余更新仍为 12-01 两篇与 12-07 一篇（11985189 每日刷新积分，正文不提 Cue），无新增；Homebrew cask 仍为 1.2.9（12-08）只有版本号；@CueAgents 12-01–12-09 未见新帖（检索与 doomers.ai 核对，doomers.ai 仍返回 404，Wayback CDX 12-01–12-09 无 x.com/CueAgents 快照），最新仍为 11-30「Introducing Cue's phone」（已判不收）；aitooltier Manus AI Review（12-07 更新）为工具目录页，不收；openassistant.us「Cue vs Claude Cowork」对照、PAEval 12-04 更新的 Grok Bot/Cue 对照均属 industry，已报主对话）；2026-12-08（22:16 轮次：无新收资料，App Store 页原文更新 1 篇——版本 26.19.11（12-08，版本说明仍为「Performance improvements and stability fixes.」）：内购列表变化（以色列、英国号码不再列出，新增新加坡号码 9.99 美元，US Phone Number 出现三次（原两次），当日两次下载结果一致；应用介绍正文、语言（23 种）无变化；安装包由 314 MB 变为 315.1 MB；已按原文更新规则覆盖 original.md、旧译文移除待重译；Google Play Updated Dec 8，介绍文字与已收页逐字一致，只改日期，不更新页面；博客最新仍为 12-07 DesignArena 幻灯片文（讲 Manus 2.0、非 Cue，不收）；帮助中心全量核对仍为 130 篇，12-01 之后仅 12-07 一篇（11985189 每日刷新积分，正文不提 Cue），无新增；Homebrew cask 升至 1.2.9（12-08）只有版本号；@CueAgents 12-01–12-08 未见新帖（doomers.ai 本轮返回 404，改以检索核对），最新仍为 11-30「Introducing Cue's phone」（已判不收）；openassistant.us 两篇对照、RedReplier 连接器指南、hail.so 榜单等均不收，见判断记录）；2026-12-08（10:16 轮次：本轮无新资料；Manus 博客 12-07 DesignArena 幻灯片文讲 Manus 2.0、非 Cue，不收；usefuturestack Cue 评测、aitooltier Manus 评测均为工具目录页；quantlogix IPO 传闻；aivora 为 2025-12 收购旧闻重发；apkcube 证实 Cue 仍为 26.19.10（12-04 仅修 bug））；2026-12-07（22:16 轮次：本轮无新资料；App Store 仍为 26.19.10；Manus 博客最新仍为 11-20 三篇；帮助中心 Manus 2.0 分类仍为 2 篇；@CueAgents 最新仍为 11-25 Explore 与 11-30 phone 帖；RedReplier 两篇连接器指南、agenttipsheet 等案头整理均不收）；2026-12-07（10:16 轮次：本轮无新资料；App Store 版本仍为 26.19.10（12-05）；ClawdBytes 12-01 文已判不收；OPPO-Manus 合作属 Manus 本体集成，非 Cue；@CueAgents 最新仍为 11-30「Introducing Cue's phone」，已判不收）；2026-12-06（22:16 轮次：本轮无新收资料；App Store 仍为 26.19.10（12-05，仅 Bug Fixes），内购列表与 10:16 轮次更新后的 original.md 集合一致（US Phone Number 仍出现两次），当日两次下载结果一致，不更新页面；Google Play Updated Dec 4，介绍文字与已收页逐字一致，只改日期，不更新页面；博客最新仍为 11-20 三篇游戏类文章；帮助中心全量核对仍为 130 篇，12-01 之后无新增修改，最新仍为 12-01 的两篇（15595111 客服邮箱、13936453 网站被屏蔽，正文均不提 Cue）；Homebrew cask 仍为 1.2.8（12-03）只有版本号；@CueAgents 12-01–12-06 未见新帖（检索与 doomers.ai 核对，Wayback CDX 12-01–12-06 无快照，nitter 镜像无数据），最新帖仍为 11-30「Introducing Cue's phone」（已判不收）；zentor.ai 仍为 11-30 刷新，不收；其余检索命中均为已判过或已收的资料——Toolcolumn、SpeakerDeck、Vestra、RankAgents、aiengineerinsights、automataai、agentmsgr 属 industry，integrated.social、ClawdBytes、crewmark、headsupai 已判不收，36氪文为已收奇点研究社实测的转载）；2026-12-06（10:16 轮次：无新收资料，App Store 页原文更新 1 篇——内购列表变化（版本仍为 26.19.10，12-05）：新加坡电话号码不再列出，新增日本电话号码 9.99 美元，US Phone Number 仍出现两次（原两次），两次下载结果一致；应用介绍正文、语言（23 种）、安装包（314 MB）无变化；已按原文更新规则覆盖 original.md、旧译文移除待重译；博客最新仍为 11-20 三篇游戏类文章（11-13 另有三篇游戏类文章，亦为 Game Dev 内容，不收）；帮助中心全量核对仍为 130 篇，12-01 之后无新增修改，最新仍为 12-01 的两篇（15595111 客服邮箱、13936453 网站被屏蔽，正文均不提 Cue）；Google Play Updated Dec 4，介绍文字与已收页逐字一致，只改日期，不更新页面；Homebrew cask 仍为 1.2.8（12-03）只有版本号；@CueAgents 12-01–12-06 未见新帖（检索与 doomers.ai 核对，最新收录仍为 11-25 Explore 上线帖），最新帖仍为 11-30「Introducing Cue's phone」（已判不收）；zentor.ai 11-30 刷新仍不收，omnisocials、headsupai、cellcog 12 月版、saner.ai 均不收，见判断记录）；2026-12-05（22:16 轮次：本轮无新收；App Store 仍为 26.19.10（12-05，仅 Bug Fixes），内购列表与 10:16 轮次更新后的 original.md 逐项一致，不更新页面；Google Play Updated Dec 4，介绍文字逐字一致，只改日期；博客最新仍为 11-20 三篇游戏类文章；帮助中心仍为 130 篇；Homebrew cask 仍为 1.2.8；@CueAgents 12-01–12-05 未见新帖）；2026-12-05（10:16 轮次：无新收资料，App Store 页原文更新 1 篇——版本 26.19.10（12-05，仅 Bug Fixes）：内购列表变化（Cue Max 200 美元一档重新列出，Cloud Computer 65 美元一档不再列出，新增英国电话号码 9.99 美元，US Phone Number 出现两次（原三次）），应用介绍末尾的隐私政策与使用条款链接由 manus.im 改为 cue.im，安装包由 310.3 MB 变为 314 MB；应用介绍正文、语言（23 种）无变化；已按原文更新规则覆盖 original.md、旧译文移除待重译；当日两次下载结果一致；博客最新仍为 11-20 三篇游戏类文章（另见 11-16 Godot 基金会赞助文，正文不提 Cue，不收）；帮助中心全量核对仍为 130 篇，12-01 之后无新增修改，最新仍为 12-01 的两篇（15595111 客服邮箱、13936453 网站被屏蔽，正文均不提 Cue；13936453 仍在分类 JSON 的文章列表中）；Google Play Updated Dec 4，介绍文字与已收页逐字一致，只改日期，不更新页面；Homebrew cask 仍为 1.2.8（12-03）只有版本号；@CueAgents 12-01–12-05 未见新帖，最新仍为 11-30「Introducing Cue's phone」（已判不收），doomers.ai 12-04 更新的最新收录仍为 11-25 Explore 上线帖（该站只追踪上线帖）；aiwithghost.com 12-01 英文综述、zerotwo.ai、siteglade.com、nearfi.co 均不收，见判断记录；Wayback 本轮查询时服务暂时离线（Temporarily Offline），CDX 未能核查博客新帖，博客结论以列表页内嵌数据为准）；2026-12-04（22:16 轮次：无新收资料，App Store 页更新 1 篇——内购列表变化（版本仍为 26.19.9）：英国、泰国号码不再列出，以色列号码重新列出，US Phone Number 出现三次（原两次），两次下载结果一致；应用介绍正文、语言（23 种）、安装包（310 MB）无变化；已按原文更新规则覆盖 original.md、旧译文移除待重译；博客最新仍为 11-20 三篇游戏类文章（另见 11-16 Godot 基金会赞助文，正文不提 Cue，不收）；帮助中心全量核对仍为 130 篇，12-01 之后无新增修改，最新仍为 12-01 的两篇（15595111 客服邮箱、13936453 网站被屏蔽，正文均不提 Cue；13936453 本轮又出现在分类 JSON 中）；Google Play Updated Dec 2，介绍文字与已收页逐字一致，只改日期，不更新页面；Homebrew cask 仍为 1.2.8（12-03）只有版本号；@CueAgents 12-01–12-04 未见新帖，最新仍为 11-30「Introducing Cue's phone」（已判不收），Phemex/Gate/PANews 11-30 同题短讯亦不收；crewmark.ai、seowebtoolkits、agentcomparison.net、Pandaily 9-29 均不收，见判断记录；Vestra dots 对照（12-03）、SpeakerDeck 十产品简报（12-04）、automataai Claude Code 对照均属 industry，已报主对话）；2026-12-04（10:16 轮次：无新资料；博客最新仍为 11-20 三篇游戏类文章；帮助中心全量核对仍为 130 篇，12-01 之后无新增修改，最新仍为 12-01 的 15595111 客服邮箱文（正文不提 Cue）；13936453 一文已不在分类 JSON 的文章列表中，总数仍为 130 篇；App Store 仍为 26.19.9（12-03），内购列表与上轮一致（Cue Max 已无、Cloud Computer 39 与 65 美元两档、香港号码 9.99 美元、加拿大与以色列号码不再列出）；Google Play Updated Dec 2，介绍文字与已收页逐字一致，只改日期，不更新页面；Homebrew cask 仍为 1.2.8（12-03）只有版本号；@CueAgents 12-01–12-04 未见新帖，最新仍为 11-30「Introducing Cue's phone」（已判不收）；aireport.net 12-04 刷新仍不收，aistify、thepromptinsider、seektool、davidwei-app、unhosted.ai 均不收，见判断记录）；2026-12-03（22:16 轮次：无新资料；博客最新仍为 11-20 三篇游戏类文章；帮助中心全量核对仍为 130 篇，12-01 两篇（15595111 客服邮箱、13936453 网站被屏蔽）正文均不提 Cue，无新增；App Store 仍为 26.19.9（12-03），内购列表与上午轮次一致（Cue Max 已无、Cloud Computer 39 与 65 美元两档、香港与泰国号码 9.99 美元）；Google Play Updated Dec 2，介绍文字与已收页逐字一致；Homebrew cask 仍为 1.2.8 只有版本号；@CueAgents 12-01–12-03 未见新帖，最新仍为 11-30「Introducing Cue's phone」（已判不收）；OPPO 与 Manus 合作（12-03）为 Manus 本体集成，不涉 Cue）；2026-12-03（10:16 轮次：无新收资料；App Store 页原文更新——26.19.9（12-03，仅 Bug Fixes），内购列表变化：Cue Max 200 美元一档不再列出，Cloud Computer 新增 65 美元一档（与 39 美元并存），新增香港、泰国电话号码 9.99 美元，加拿大、以色列号码不再列出；应用介绍正文、23 种语言、310 MB 无变化；已按原文更新规则覆盖 original.md、旧译文移除待重译；博客最新仍为 11-20 三篇游戏类文章；帮助中心仍为 130 篇，12-01 两篇（15595111 客服邮箱、13936453 网站被屏蔽）正文均 0 次提到 Cue；Google Play Updated Dec 2，介绍文字逐词一致，只改日期，不更新页面；Homebrew cask 升至 1.2.8（12-03）只有版本号，不收；会员定价页最新修改仍为 11-10）；2026-12-02（22:16 轮次：本轮无新资料）；2026-12-02（10:16 轮次：新收 1 篇——社区：小墨同学 Cue 上手指南（X 原文 9-29，jxxy.net 转载发布 11-06，补收，此前轮次未发现）；博客最新仍为 11-20 三篇游戏类文章；帮助中心仍为 130 篇，12-01 两篇（15595111 客服邮箱、13936453 网站被屏蔽）正文均 0 次提到 Cue；App Store 仍为 26.19.8（12-01）仅 Bug Fixes，介绍文字无变化；Google Play Updated Nov 30，介绍文字与已收页一致；Homebrew cask 仍为 1.2.7 只有版本号）；2026-12-01（22:16 轮次：新收 1 篇——官方 Explore 上线帖（11-25，X 官方账号，★，此前轮次未发现、本轮补收）；博客最新仍为 11-20 三篇游戏类文章；帮助中心仍为 130 篇，11-24 之后新增 12-01 两篇与 Cue 无关的文章（15595111 客服邮箱、13936453 网站被屏蔽，均不提 Cue）；App Store 仍为 26.19.8（12-01）仅 Bug Fixes，介绍文字无变化；Google Play Updated Nov 30，介绍文字无变化；Homebrew cask 仍为 1.2.7 只有版本号）；2026-12-01（10:16 轮次：无新资料；博客最新仍为 11-20 三篇游戏类文章；帮助中心仍为 130 篇，11-24 之后仅 Black Friday 优惠与 12-01 两篇与 Cue 无关的文章；App Store 26.19.8（12-01）仅 Bug Fixes，内购列表无变化；Google Play Updated Nov 30，介绍文字无变化；Homebrew cask 1.2.7 只有版本号；PANews 11-30 Cue 电话功能快讯未提供新事实（功能已由 11-29 收入的 ★ 日文实测覆盖），不收）；2026-11-30（22:16 轮次：无新资料；博客最新仍为 11-20 三篇游戏类文章；帮助中心仍为 130 篇，11-24 起无新增修改；App Store 仍为 26.19.7；yeyhome 注册教程因含绕过手机号验证的灰色操作不收）；2026-11-30（10:16 轮次：无新资料；博客最新仍为 11-20 三篇游戏类文章，createdAt/updatedAt 最大均为 11-20；帮助中心 JSON 全量核对仍为 130 篇，11-10 之后更新的 8 篇与上轮一致、无新增；App Store 26.19.7（11-30）仅 Bug Fixes，内购列表与 11-28 版一致，不更新页面；Google Play Updated Nov 29，与上轮一致，介绍文字无变化；Homebrew cask 仍为 1.2.6）；2026-11-29（22:16 轮次：无新资料；博客最新仍为 11-20 游戏类文章；帮助中心 130 篇全量核对，11-10 之后更新的 7 篇（Black Friday、礼品卡、积分与支付类）正文均不提 Cue，会员定价页最新修改仍为 11-10；App Store 仍为 26.19.6（11-28，仅 Bug Fixes），介绍文字无变化，不更新页面；Google Play Updated Nov 29，介绍文字与已收页逐词一致，只改日期，不更新页面；Mac 桌面版 Homebrew cask 到 1.2.6，只有版本号，不收）；2026-11-29（新收 3 篇：社区 2——jxxy 韩章 Cue 上手教程（9-29 X 长文转载）、Rank Agents 文档型评测（11-20，★）；媒体 1——innovaTopia 日文实测（11-28，★）；博客最新仍为 11-20 游戏类文章；帮助中心 130 篇中提到 Cue 的最新修改仍为 11-10 会员定价；App Store 26.19.6（11-28）仅 Bug Fixes，不更新页面；Google Play Updated Nov 27，介绍文字无变化）；2026-11-28（22:16 轮次：无新资料；已收奇点研究社实测页补 36氪转载 altUrls；App Store 26.19.6（约 11-28）仅 Bug Fixes，不更新页面；Google Play Updated Nov 27，与上轮一致）；2026-11-28（10:16 轮次：无新资料；博客最新仍为 11-20 游戏类文章，帮助中心 130 篇中提到 Cue 的最新修改仍为 11-10 会员定价页）；2026-11-28（美东；增量：App Store 原文更新——内购新增 Cue Plus 20 美元、Cue Max 2000 美元一档不再列出、语言新增 Hebrew，旧译文移除待重译；补收 9–10 月实测 3 篇——社区：网易号念洲「第一轮实测」（原腾讯云版有反爬未收）、奇点研究社「Cue一周实测」（10-19，虎嗅转载）；媒体：极果（凤凰网大风号，节选 Cue 部分）；博客、帮助中心无 Cue 新文；Google Play 11-27 更新只改日期；11 月未见媒体新报道）；2026-11-10（增量：博客 sitemap 与帮助中心无新 Cue 资料；App Store 26.18.14（11-08）只是修复；媒体未见 11 月新报道）；2026-11-05（第一轮：官方 7 篇、媒体 2 篇、社区 1 篇；其中 5 篇是对照旧笔记 learning-ai-agent 的 Cue 资料索引补收的） |
| 实测材料 | 没有：旧笔记 learning-ai-agent 的 `agents/personal/cue/` 是 2026-10-21 至 10-26 的资料阅读与实验方案，作者注明没有账号实测，不迁入 |

从一开始就按新流程：外文原文存 `original.md`，资料页只写摘要与保留理由，不翻译。

## 背景

- Manus 的运营公司是新加坡的 Butterfly Effect Pte. Ltd.。Meta 于 2025-12 宣布收购 Manus，2026 年被中国监管叫停，Manus 于 2026-09-01 宣布恢复独立运营。报道中常把 Cue 定位为与 Meta Muse 竞争的产品。
- Cue 与 Manus 共用基础设施，但是独立应用、独立域名（`cue.im`），与 Manus Studio（原 Manus 桌面版）分开。Manus 侧边栏的「Agents (Cue!)」标签是现有 Manus 用户的入口。

## 收录范围

- 收：Cue 本身的发布、帮助、应用商店说明，以及专门写 Cue 的报道和实测。
- Manus 2.0 的综合资料（发布文、帮助页）只节选 Cue 部分；Cascade、Manus Studio、Video Editor、Game Dev、Cloud Computer、Remote Control 等 Manus 本体功能不收。
- 早于 Cue 的「Manus Agents」（Telegram、Slack、LINE 中的 Manus 智能体，帮助中心 2026-02 至 04 的文章）不算 Cue 资料，不收。
- Manus 的安全漏洞报道（Salt Labs 的邮件提示注入、Aurascape 的 SilentBridge、CodeAnt 的共享项目注入等）针对的是 Manus 本体，不提 Cue，不收；以后若有针对 Cue 的安全报道再收。
- Manus 融资、与 Meta 的交易等公司新闻不单独收。

## 官方渠道

| 渠道 | 地址 | 内容 | 抓取方法 |
| --- | --- | --- | --- |
| Manus 博客 | `manus.im/blog/<slug>`；sitemap `manus.im/sitemap.xml` | 发布文 | 直接下载。页面是 Next.js，正文以 Markdown 形式内嵌在 RSC 数据（`self.__next_f.push`）中，比静态 HTML 完整（静态 HTML 缺文末 Availability 一段）；发布与修改时间取内嵌数据的 `createdAt` / `updatedAt` 秒数 |
| Manus 帮助中心 | `help.manus.im/en/`（Intercom）；分类「Manus 2.0」`/en/collections/19763651-manus-2-0` | Cue 说明 | 直接下载，`ld:dateModified` 作日期；截图是带签名参数的 Intercom 地址，要立即下载 |
| Cue 帮助中心 | `help.cue.im/en/`（Intercom，2026-12-13 发现已上线，共 39 篇、7 个分类；文章多在 2026-11-16/17 与 12-01 批量更新） | Cue 专用说明：注册、套餐、用量、渠道、权限 | 直接下载，`ld:dateModified` 作日期；分类 JSON 接口同 Manus 帮助中心（`https://help.cue.im/en/collections/<id>-<slug>.json`，只给 id 会返回 redirect JSON，要带 slug）；截图是带签名参数的 Intercom 地址，要立即下载 |
| Cue 官网 | `cue.im` | 首页、下载、反馈 | 首页是 Vite 单页应用，文字和六十多个示例任务都在 `/assets/home-*.js` 包里，没有浏览器无法按页面原样取文，2026-11-05 未收；sitemap 只有首页和 `/feedback` |
| Google Play | `play.google.com/store/apps/details?id=ai.manus.agents&hl=en` | 应用介绍 | 直接下载，取 `[data-g-id=description]`；页面随版本更新，日期取「Updated on」 |
| App Store | `apps.apple.com/us/app/cue-by-manus/id6808613358` | 应用介绍、内购价格 | 直接下载；内购列表（各国号码、Cue Pro、Cue Max、Cloud Computer）是目前唯一的官方标价，页面不写计费周期；版本号几乎每天更新 |

- `help.cue.im` 2026-11-05 时不存在，2026-12-13 发现已上线（39 篇）；`docs.cue.im` 仍未见。
- 帮助中心里讲 Cue 的内容大多不在分类列表中，而是散在通用文章里的「Cue」小节（会员定价、Skills、取消订阅、退款、Mail Manus、账号删除、数据保留），另有专讲 Cue 的「Can I connect multiple messaging agents at once in Cue?」。分类列表找不到时，用网页检索 `site:help.manus.im Cue`，或对照旧笔记 learning-ai-agent 的 `agents/personal/cue/references/`。
- 帮助中心各分类页有 JSON 接口：`https://help.manus.im/en/collections/<id>.json`，返回 `articleCount` 与 `articleSummaries`（含 `lastUpdatedDate`、`url`）；billing 与 feature 两个分类下有子分类，需再拉子分类 JSON 才能全量。2026-11-29 轮次用此法全量核对为 130 篇，与帮助中心首页一致；11-10 之后更新的文章逐篇下载正文核对是否提到 Cue。
- 帮助中心和博客有中文版（`help.manus.im/zh-CN/…`、`manus.im/zh-cn/blog/…`），按同一内容的不同语言版本处理，记入 `altUrls`。
- 以后检查新官方资料：Manus 博客列表与 Wayback CDX（`url=manus.im/blog/&matchType=prefix`），帮助中心各分类中带「Cue」的文章。
- 博客列表页 `manus.im/blog` 的内嵌数据里，每篇有 `recordUid`（slug）和 `createdAt` / `updatedAt`（`"seconds":"$n<Unix 秒>"`），用正则一次列出按日期排序的文章，比逐篇下载省事。`manus.im/sitemap.xml` 没有 lastmod。博客每页导航都有指向 cue.im 的链接，按「Cue」计数时每页至少 2 次，不能当作提到 Cue 的依据（2026-11-28）。
- 帮助中心：首页 `help.manus.im/en/` 列出 8 个分类，各分类页列出文章链接（2026-11-28 共 130 篇）；逐篇下载后取 `"dateModified"` 和正文里「Cue」的次数，就能一次筛出有修改、提到 Cue 的文章。
- Homebrew cask `manus-cue`（`github.com/Homebrew/homebrew-cask` 的自动版本 PR）记录 Mac 桌面版版本号（2026-11 为 1.2.0 至 1.2.3），只有版本号，不收。

## 媒体与社区检索

- 英文检索词：`"Manus Cue"`、`"Cue by Manus"`、`Cue app Manus agents phone number wallet`
- 中文检索词：`Manus Cue 实测`、`Cue 个人Agent 体验`、`Manus 2.0 Cue`
- Hacker News 上几乎没有讨论（2026-11-05 只有 cue.im 和发布文的两三条低分帖）。
- 中文实测多发在微信公众号和 X 长文，原文通常取不到，要找完整转载（投资界、新浪财经、觉醒AI知识库等）并填 `reprintUrl` 或在 `dateNote` 说明。
- 「Cue」是常见词，检索时要带 Manus。

## 媒体与社区的判断记录

已收的不再列出（以 `sourceUrl` 去重）。

| 资料 | 判断 |
| --- | --- |
| The Next Web（Ana Maria Constantin，2026-09-29） | 不收：Cue 部分只复述发布文 |
| InfoWorld「Meta's ex launches agent rival to Meta's Muse」（2026-09-29） | 不收：Cue 部分只复述发布文，分析师评论针对 Manus 2.0 的企业用途；Computerworld 同文 |
| Siècle Digital（2026-09-30，法文） | 不收：复述发布文 |
| implicator.ai（2026-09-28） | 不收：付费墙，只取到导语 |
| 爱范儿（2026-09-29，36氪欧洲站转载） | 不收：大部分写 Manus 与 Meta 的资本经过，Cue 部分复述发布文（另提到首批限 1000 人） |
| 36氪「Manus回来了，可Agent的战场已经挤满对手」（李炤锋，2026-09-30，投资界转载） | 不收：Cue 只有一两句体验，主体是国内竞争格局 |
| 特工宇宙「Manus 团队新产品发布，Cue 一手体验！」（2026-09-29，53AI 转载） | 不收：转载被截断（需登录看剩余 30%），体验只有一个发票整理的例子 |
| 「Muse 之后又来新选手？Manus 新产品 Cue 的第一轮实测」（腾讯云开发者社区） | 暂不收：页面有反爬脚本，Wayback 没有快照；原文若在微信公众号可另找转载 |
| 腾讯新闻「Manus 2.0发布，亮点是能替你接电话的个人Agent “Cue”」、搜狐两篇 | 暂不收：腾讯新闻返回 501，搜狐返回 403 |
| 53AI「Manus 2.0发布：Agent有独立电脑和钱包」（博主「哈基米的AI进化史」） | 不收：转述，号码价格无出处 |
| zentor.ai「What Is Manus Cue?」（2026-10-02） | 不收：工具站博客，带自家产品推广；有一个很小的群聊交接测试（Mac 版，10-01），同类观察已收在 xiangxiang103 的实测中 |
| cellcog.ai「Cue by Manus: What It Is, Invite Code and Price」（2026-10-09） | 不收：卖 AI 员工产品的厂商博客，只汇总官方页面；其中 Google Play 旧版文字的引用已记入 Google Play 页的 `dateNote` |
| myclaw.ai「Cue by Manus Review」（2026-10-10） | 不收：标题称「Tested」但没有自测，汇总二手说法，带 OpenClaw 托管广告；号码 9.99 美元/月的说法无出处，与 xiangxiang103 实测的 0.99 美元/月冲突 |
| nerdheadz、buildfastwithai、aitoolsreview、toolworthy、tooldirectory、aiidelist、rzlt、bazaarlink、bit.fan、ai-tldr、stable-learn、today.ai 等 | 不收：SEO 或工具站博客，复述发布文 |
| Product Hunt「Cue by Manus」 | 暂不收：返回 403 |
| Bloomberg 关于 Manus 估值与中国团队的报道 | 不收：公司新闻，不专门写 Cue |
| 字母AI「Manus这次，直接冲着“人”去了」（袁心玥，2026-09-29，36氪授权发布） | 不收：复述发布文和肖弘的说法（已收在财经涂鸦一篇中），其余是评论 |
| Manus 博客「Context Engineering for AI Agents: Lessons from Building Manus」（2025-07-18） | 不收：讲 Manus 本体的智能体工程，早于 Cue，不提 Cue |
| 「Muse 之后又来新选手？Manus 新产品 Cue 的第一轮实测」 | 2026-11-28 收入 community：网易号「念洲」有完整版（09-29 18:34），知乎 `p/2088322253465428928` 返回登录验证 |
| 极果「Manus 独立后首次大更新！实测全新个人智能体 Cue」（凤凰网大风号，2026-09-30） | 2026-11-28 收入 media，只节选导语与 Cue 相关的 05–07 节 |
| 火猫网 firecat-web「Manus推出个人AI助理Cue：……生态隔离致国内实测受限」（2026-10-19） | 不收：AI 资讯站的短摘要（约 1600 字），据虎嗅同日文章改写 |
| 虎嗅「Cue一周实测｜给AI配了身份证，却还做不到“随时可用”」（`huxiu.com/article/4898743`，2026-10-19） | 2026-11-28 收入 community：是公众号「奇点研究社」原文（`mp.weixin.qq.com/s/XWTrF1z1tr8vHGP2xDusaw`）的授权转载，按公众号原文收，虎嗅地址记入 `altUrls` |
| 人人都是产品经理 `woshipm.com/ai/6471988`（2026-09-29） | 不另收：硅星人Pro 授权转载的硅星人实测，已收；地址补进该页 `altUrls`。硅星人页以前 5 张截图下载失败、只留原图地址，2026-11-28 已从这个转载补上，连同投资界转载没有的第 6 张 |
| sumus.im、hokai.io、heycue.io、catdoes.com、cognitivetoday、digitalapplied 对照文等 | 不收：SEO 或工具站博客、复述官方说明；cognitivetoday 的「CUE by Manus」是另一款手势控制设备；digitalapplied 多产品对照属行业综合，由行业综合一侧判断 |
| GitHub agent-tincan PR #270「add Manus Cue setup and Catch Hook guidance」 | 不收：第三方项目的接入代码改动，不是关于 Cue 的文章 |
| 帮助中心：取消订阅、退款、Mail Manus、账号删除、数据保留中的 Cue 小节 | 不收：账号与计费操作类内容。要点：取消号码订阅与退款是两个步骤；发布初期已用和未用的号码都可退款；智能体邮箱在 Manus 的 Settings > Email 中删除；Cue 与 Manus 共用同一账号和数据，不能只删除 Cue 账号 |
| zentor.ai「What Is Manus Cue?」（2026-10-02，2026-11-13 更新） | 仍不收：11-13 只是刷新，内容仍是 10-01 Mac 小测试与场馆短名单，同类观察已收在 xiangxiang103 的实测中；厂商博客带自家产品推广 |
| DGF Corporations「Cue Audit」（2026-11-08） | 不收：自称 tabletop audit，未建账号、未跑任务；前后矛盾（既称未部署，又称已在自家业务中用过）；多为发布文复述加观点判断，带获客 CTA |
| spke.com「Replaced Before You Learn It ①」（2026-09-29） | 不收：复述发布文 |
| worthview.com「Manus Cue Explained」（2026-09-29） | 不收：复述发布文，无实测 |
| paragraph.com「Manus Cue Explained」（LeverUp，2026-09-29） | 不收：复述发布文 |
| theoutpost.ai「Manus 2.0 Launches AI Agent Platform With Cue App」（2026-09-29） | 不收：复述发布文 |
| aireport.net「Manus 2.0 and Cue Explained」（更新于 2026-11-29） | 不收：AI 生成聚合，主体是 Cascade 与融资新闻，Cue 只有一节复述 |
| 新浪财经「Meta事件后Manus创始人首次亮相」（2026-11-10，Web Summit 采访张涛） | 不收：Cue 只有几句复述，主体是公司与组织变化 |
| 36氪「Manus新功能一手实测，10分钟8页PPT」（量子位，2026-11-28） | 不收：测的是 Manus 本体幻灯片功能，不提 Cue |
| veridrop.org「manus.ai OpenAI 中转站 gpt-6-luna 实测」（2026-10-29） | 不收：测的是 Manus API 中转站，不是 Cue |
| appbrain.com「Cue by Manus」 | 不收：应用数据聚合页，只有评分与下载量 |
| 36氪「Manus回来了，更新2.0并发布全天候智能体Cue」（机器之心转载，2026-09-29） | 不收：只复述 9-28 发布文，Cue 一节无新信息 |
| 36氪「出走、回购与Cue，Manus的Personal AI“本土化”大考」（奇点研究社授权转载，`36kr.com/p/4032555073771393`） | 已收：与已收 10-19 奇点研究社实测页内容逐段一致，该地址已在该页 altUrls 中；检索显示的“6 天前更新”只是抓取刷新，不另收 |
| @CueAgents「Introducing Explore」（X，2026-11-25） | 2026-12-01 22:16 轮次收入 official：Cue 新功能 Explore 上线公告；正文取自 Wayback 的 X API 快照，视频未转录以占位行表示；此前轮次未发现，本轮补收（发布日期 11-25，早于本轮窗口起点 11-28） |
| Phemex / Gate / coincamps.ai / PANews（0xzx 转）关于 Explore 上线的短讯（2026-11-25） | 不收：只复述 @CueAgents 的 X 帖，无新信息；官方帖已另行收入 |
| launchvideo.com / doomers.ai 的 Explore 上线数据页 | 不收：上线传播数据追踪页，不是关于产品本身的资料；仅用于定位官方 X 帖地址 |
| creatorstoolbox.com「Cue by Manus」产品页（更新于 2026-11-27） | 不收：工具目录页，依据官方资料整理，提到 Explore 但无实测 |
| withai.top「Cue by Manus」产品页 | 不收：工具目录页，依据官方资料与 cue.im 示例整理，无实测 |
| cxgn.cn「Cue｜Manus个人AI智能体」（约 11 月中下旬） | 不收：AI 生成的产品数据库页，依据官方资料与第三方资料拼贴，无实测 |
| @CueAgents「Now you can call your agent to get things done」（X，2026-11-27） | 不收：三句话短帖配演示视频，无文字新事实；电话功能已由 11-28 日文实测（innovaTopia）覆盖，与上轮 PANews 11-30 快讯的判断一致 |
| @CueAgents 邀请码帖「KDC33」（X，2026-11-26，两帖） | 不收：邀请码发放帖，无产品新信息；邀请码有时效性 |
| chasingnext.com「Manus Updates」 | 不收：Manus 本体更新聚合，Cue 部分只复述发布文 |
| thebestsi.co「Manus 2.0 Explained」（约 11 月） | 不收：Manus 本体（Cascade、Studio、Flex）为主，Cue 一节复述发布文 |
| filecart.com「Cue by Manus 26.19.7」 | 不收：应用下载镜像站，只复制 App Store 介绍文字 |
| cuevoice.ai / getsmartcue.com「Cue」「SmartCue」 | 不收：同名无关产品（听写/展示工具），不是 Manus Cue |
| toolworthy.ai「Cue by Manus Review」（2026-11-28 更新） | 仍不收：SEO 工具站，复述发布文与官方页面，无实测（与既有判断一致） |
| 帮助中心新增：Pro 礼品卡（18529982，11-20）、Black Friday 优惠（18542127，11-24） | 不收：Manus 本体促销，不提 Cue |
| Manus 博客 11-20 三篇游戏类文章（多人游戏、3D 游戏、AI 角色生成器） | 不收：Game Dev（Manus 本体功能），与 Cue 无关 |
| 帮助中心 11-16/11-17 更新的积分与支付类文章 4 篇（13570051、11711097、12268225、11813630、11711089） | 不收：Manus 本体计费内容，正文均不提 Cue（2026-11-29 22:16 轮次逐篇下载核对） |
| 柴亮太のAI最前線「ManusのCueに何を任せる？」（ai.ros.co.jp，2026-11-29，日文） | 不收：评论文章，作者明确未登录 Cue、未实测；依据已收的官方资料、隐私政策与 innovaTopia 实测展开委任边界的讨论，无新事实；兼带自家 MyCall 产品引流 |
| digitaledgelab2026.blogspot.com「Manus Cue: The AI Agent With Its Own Phone, Email and Wallet」（11 月） | 不收：依据官方资料整理的二手指南，无自己的实测 |
| vestra.ai「Always-on AI agents compared」（11-29）、「Can an AI agent have its own phone number and email?」（11-23） | 不收：竞品厂商的多产品对照，属 industry 范围，已报主对话由 industry 轮次判断 |
| rankagents.app「Grok Bot alternatives, November 2026」（11-23） | 不收：Grok Bot 替代品指南，Cue 只占一节，转述官方页面；属多产品对照，已报主对话 |
| 10ex.ai「Every Personal AI Agent That Launched in 2026」 | 不收：多产品上线时间线汇总，属 industry 范围，已报主对话 |
| mausbot.com「Cue by Manus alternative: open source, no invite code」 | 不收：开源竞品 MausBot 的推广对照页 |
| pkgstory.dev manus-cue（Homebrew cask，1.2.6，11-29） | 不收：只有版本号（2026-11-29 22:16 轮次核对：1.2.4–1.2.6 为 11-27–11-29 的三次更新） |
| aitube.vip「实测：Manus 都有什么变化」（2026-11-16） | 不收：AI 资源站的 2.0 汇总，Cue 一节复述发布文；实测的是 Manus 本体游戏开发 |
| instantmaxai.com Manus Studio 实测（电脑王阿達，11-27） | 不收：测的是 Manus Studio（Manus 本体），不提 Cue |
| agentmsgr.com「Cue by Manus: What It Is, What It Does and How to Get In」（2026-11-13 更新） | 不收：官方资料汇总，无实测；带自家 AgentMsgr 群聊产品引流 |
| 80aj.com「Manus双线产品实测对比：Muse与Cue……」（2026-11-27） | 不收：AI 内容站对 Linux.do 短帖的改写，无原文链接、无一手证据；原帖（linux.do/t/topic/3257346）只有几行印象（节点分布、休眠、多 Agent 开会），无实质实测过程 |
| Linux.do 11-23 起多帖讨论 Cue（「测试了下 Manus 的 Cue」「佬们cue 怎么样」等） | 不收：论坛短帖与问答，无完整实测文章；其中把云电脑改作代理节点的帖子涉及滥用服务，不收 |
| Threads BarryChow（@hashflowdefi，2026-11-26） | 不收：单条社交帖，智能体自述的云电脑配置，未核实，带邀请码引流 |
| 36氪「OpenAI营收预期缩水，Manus却融资5亿美元」（约 2026-11-29） | 不收：公司新闻（Manus 新一轮融资超 5 亿美元、估值约 40 亿美元），Cue 只有几句复述 |
| tandiu.cn「Cue(Manus) review」（数据更新 2026-11-30） | 不收：AI 生成的产品数据库页，价格数据与 App Store 官方不符（Cue Max 写 2000 美元/月、Pro 写 1000 美元/月、Cloud Computer 写 65 美元/月） |
| appbrain.com「Cue by Manus」（更新 2026-11-26） | 不收：应用数据聚合页，只有评分与下载量（与既有判断一致；注：其显示 Google Play 4.37 分、2820 条评价、10 万+安装，11-26 更新） |
| @CueAgents「Introducing Cue's phone」（X，2026-11-30） | 不收：两句话短帖配演示视频，无文字新事实；电话外呼功能已由 11-28 innovaTopia 日文实测（★）覆盖，包括免费额度细节；仅新增官方命名 "Cue's phone"。Phemex 11-30 同题短讯（「Cue Agent Adds Phone-Calling Feature Free for Users」）亦不收：全文两句，只复述该 X 帖 |
| 小墨同学「Manus 新品 Cue 上手指南，从注册到拥有自己的 AI 助手」（X 原文 2026-09-29，jxxy.net 转载发布 2026-11-06） | 2026-12-02 收入 community：第三篇完整中文上手实测，补收（此前轮次未发现）；美国号码能打电话但不能收短信、钱包仅在美国提供、Pro/Max 月付价格截图等一手观察 |
| integrated.social「What Is Cue by Manus? Personal AI Agent Teams Explained」（Modi Elnadi） | 不收：咨询公司博客，复述官方资料加通用治理建议，无实测、无新事实，带自家服务引流 |
| DEV Community「14 Personal AI Agents in 2026: A Technical Guide」（约 11-26） | 不收（本产品侧）：14 产品技术对照，Cue 只占一节，属 industry 范围，已报主对话由 industry 轮次判断 |
| aiengineerinsights.com「Meta Muse Alternatives (2026)」（约 11-25） | 不收（本产品侧）：多产品对照，Cue 只占一节，属 industry 范围，已报主对话由 industry 轮次判断 |
| YouToCoin / TokenPost（韩文/繁中）Explore 上线短讯（2026-11-25） | 不收：只复述 @CueAgents 的 X 帖，无新信息；官方帖已另行收入 |
| appshunter.io「Open Minis vs Cue by Manus」 | 不收：应用数据对照页，无实测 |
| ClawdBytes「Cue Agents Get Identities but Hit Wall of Web Forms」（2026-12-01） | 不收：观点评论，无自己实测；引用的念洲 Notion 注册受阻、Claude 账号被封等细节出自已收的念洲「第一轮实测」，电话 0.99→9.99 美元、钱包仅限美国等均为已知事实；无新事实 |
| yeyhome「Cue 上手：Manus 个人 AI Agent 注册与使用全攻略」（2026-11-30） | 不收（本轮复核 11-30 轮次判断）：教用接码平台（hero-sms 巴西号）绕过外国手机号验证，属绕过验证的灰色操作 |
| toolworthy.ai「Cue by Manus Review」（2026-11-28 更新） | 仍不收：SEO 工具站，复述发布文与官方页面，无实测（与既有判断一致；注：页面标注 Last verified 2026-09-29） |
| aireport.net「Manus 2.0 and Cue Explained」（更新于 2026-12-03） | 仍不收：AI 生成聚合，主体是 Cascade 与融资新闻，Cue 只有一节复述；12-03 更新只是刷新 |
| navs.site「Cue by Manus」产品页 | 不收：工具目录页，依据官方资料整理，无实测 |
| OPPO 与 Manus 合作（2026-12-03，OPPO Find X10 系列 AI Mind Pilot 引入 Manus 能力） | 不收：Manus 本体集成，不涉 Cue |
| dailycited.com Manus 时间线 12-02「Manus adds Microsoft Execution Containers」 | 不收：Manus 本体 Windows 沙箱能力，不涉 Cue |
| openassistant.us「Instinct vs Cue by Manus」（事实核实于 2026-12-02） | 不收（本产品侧）：两产品对照，属 industry 范围，已报主对话由 industry 轮次判断 |
| mausbot.com「Muse vs Grok Bot vs Dots vs Cue」（11-15 核对） | 不收（本产品侧）：多产品对照，属 industry 范围，已报主对话；另 mausbot 为竞品推广页 |
| construct.computer「Manus alternatives」（2026-11-19 核对） | 不收（本产品侧）：Manus 本体替代品对照，Cue 只占一节，属 industry 范围，已报主对话 |
| Phemex / Gate 关于 Cue's phone 上线的短讯（2026-11-30） | 不收：全文两句，只复述 @CueAgents 11-30 X 帖（与既有判断一致） |
| @CueAgents 12-01–12-03 未见新帖 | nitter 镜像停留在 11-20，Wayback 无 x.com/CueAgents 快照，检索未见 12 月新帖；最新仍为 11-30「Introducing Cue's phone」（已判不收） |
| newlyshipped.com「Manus Cue: AI Agents With Their Own Phone and Wallet」（截至 10-13 核查） | 不收：发布说明整理，无自己的实测、无新事实 |
| tryagentsonic.com「Manus Cue Explained: AI Agents With a Phone and Wallet (2026)」（2026-09-29） | 不收：发布说明整理，带自家 Agent Sonic 引流，无实测 |
| aistify.com「Manus Launches Cue AI Agents With Phone Numbers, Email and Wallets」 | 不收：发布文复述，无实测 |
| unboxdiaries.com「OPPO Partners with Manus to Bring Agentic AI Experiences to Smartphones」（12-03） | 不收：Manus 本体集成进 OPPO Find X10 系列 AI Mind Pilot，不涉 Cue（与表中 OPPO 条目同一消息） |
| aireport.net「Manus 2.0 and Cue Explained」（更新于 2026-12-04） | 仍不收：AI 生成聚合，主体是 Cascade 与融资新闻，Cue 只有一节复述；12-04 更新只是刷新 |
| thepromptinsider.com「AI Agents Now Have Phone Numbers」（2026-09-29） | 不收：发布说明整理，无自己的实测 |
| seektool.ai「Cue personal task agents」产品页 | 不收：工具目录页，依据官方资料整理，无实测 |
| davidwei-app.com「Manus 是什麼？免費每天 300 點能做什麼……」（2026-12-01，繁中） | 不收：写 Manus 本体（免费 300 点、LINE 接入），不提 Cue |
| unhosted.ai「Cue Agents (CUE.IM)」代币行情页 | 不收：同名加密货币代币（Robinhood Chain）行情页，与 Manus Cue 无关 |
| doomers.ai「Cue Agents Explore launch」数据页 | 不收：上线传播数据追踪页，不是关于产品本身的资料；仅用于确认 @CueAgents 最新帖仍为 11-25 Explore 上线帖 |
| Manus 博客「Manus Joins the Godot Foundation as a Platinum Sponsor」（2026-11-16） | 不收：Game Dev / Godot 赞助（Manus 本体），正文除导航链接外不提 Cue（2026-12-04 22:16 轮次核对；博客列表页首屏此前轮次未列出此文） |
| crewmark.ai「Manus Cue: Invite Code, How to Use It and Pricing」（核对 2026-11-10，抓取 2026-11-30） | 不收：依据发布文与帮助中心整理的指南页，无实测、无新事实；价格一节称“之后未公布”，已落后于 App Store 内购列表；带自家 Crewmark 产品引流 |
| seowebtoolkits.com「Manus AI: Reviews, Pricing & Details」 | 不收：SEO 工具站目录页，复述发布文；称“Manus 未公布 Cue 价目表”，与 App Store 内购列表不符 |
| agentcomparison.net「Cue by Manus: what it is, invitation code access」（核对 2026-11-03） | 不收：仅依据官方文档整理的产品页，明确未实测，无新事实 |
| Pandaily「Manus 2.0 Debuts Cascade Agent Harness and Cue App for Personal Agents」（2026-09-29） | 不收：发布日媒体稿，Cue 部分只复述发布文；新增信息是中国版在筹备（Manus 本体公司新闻），不涉 Cue |
| vestra.ai「OpenAI dots alternatives in 2026: 9 options compared」（2026-12-03） | 不收（本产品侧）：多产品对照，Cue 只占一节，明确未实测；属 industry 范围，已报主对话由 industry 轮次判断 |
| SpeakerDeck「Beyond the Chatbot: The Rise of Always-On Personal AI Agents」（2026-12-04，日文版同日） | 不收（本产品侧）：28 页简报，对照 10 款常驻个人智能体（含 Cue），属 industry 范围，已报主对话由 industry 轮次判断 |
| aiwithghost.com「An Agent With an ID Card, and the Doors It Still Can't Open」（2026-12-01，英文，无署名） | 不收：已收实测的英文综述改写（念洲、奇点研究社、innovaTopia、硅星人、极果五篇一手实测的综合复述加评论），作者无自己的实测；新增内容只有未经核实的社交帖传闻（Watcha 用户邮件误发、另一用户的云电脑配置）与 11-20 应用商店评分快照（App Store 4.8 分/133 条、Google Play 4.4 分/约 2840 条）；与柴亮太评论文的判断一致；其中 Cue vs Muse 对照一节为评论性对照，如需 industry 判断另报 |
| zerotwo.ai「ZeroTwo vs Cue」（核对 2026-12-02） | 不收（本产品侧）：竞品 ZeroTwo 的自我推广对照页，无 Cue 实测；属多产品对照，已报主对话由 industry 轮次判断 |
| siteglade.com「Best AI Bot Apps」「Grok Bot Alternatives」（11-28 核查） | 不收（本产品侧）：自家产品 NuboBot 排第一的推广榜单，Cue 只占一节；属多产品对照，已报主对话由 industry 轮次判断 |
| nearfi.co「Cue (Manus)」产品页（核查 2026-11-23） | 不收：智能体索引目录页，依据官方资料整理，无实测 |
| automataai.com.au「Claude Code vs Manus Cue: Agent Identity Isn't the Job」 | 不收（本产品侧）：两产品对照，明确未实测 Cue，细节引自发布文与 The Next Web；属 industry 范围，已报主对话由 industry 轮次判断 |
| zentor.ai「What Is Manus Cue?」（2026-10-02，更新于 2026-11-30） | 仍不收：11-30 只是刷新，内容仍是 10-01 Mac 小测试（Nara 与 Cue 群聊交接、场馆短名单），同类观察已收在 xiangxiang103 的实测中；厂商博客带自家产品（Nara）推广 |
| omnisocials.com「Cue by Manus for Social Media」（更新于 2026-11-29） | 不收：第三方厂商 OmniSocials 自家的 MCP 接入营销页，介绍如何把自家社媒工具接进 Cue，无自己对 Cue 的实测；其中「Cue 支持自定义 MCP 连接器（对话中口头添加）」的说法未见官方来源佐证，只记入本轮报告，不另建占位页 |
| headsupai.io Manus 更新聚合页 | 不收：AI 生成的 Manus 更新聚合，12-02 一条为 Manus 本体 Windows 沙箱（Microsoft Execution Containers），不涉 Cue |
| cellcog.ai「Best Multi-Agent Platforms, Ranked With Receipts」（2026-12-01 12 月版） | 不收（本产品侧）：厂商 CellCog 自家产品排第一的多产品排名，Cue 只占一节，转述官方页面；属 industry 范围，已报主对话由 industry 轮次判断 |
| blog.saner.ai「I Tested +16 AI Personal Assistants」（2026-11-02） | 不收（本产品侧）：多产品横评，作者任职于被评产品 Saner.ai，自家产品在列；Cue 只占一节，转述官方页面；属 industry 范围，已报主对话由 industry 轮次判断 |
| university-365.com「Manus AI Review」（2026-09-25 测试） | 不收：评的是 Manus 本体，不提 Cue |
| thebestsuperintelligence.io 工具目录与指南页 | 不收：AI 生成的工具目录与指南聚合，无实测 |
| primo.ai Manus 词条修订页 | 不收：维基式词条的版本差异页，非关于 Cue 的资料 |
| openassistant.us「Grok Bot vs Cue」「Muse vs Cue」两篇对照 | 多产品对照，属 industry 范畴，已报主对话 |
| RedReplier 两篇连接器指南 | 不收：厂商自推广，连接器指南无独立实测 |
| SpeakerDeck 十产品简报 | 属 industry 范畴，已报主对话 |
| hail.so「Muse 替代品」榜单 | 不收：工具榜单页，无 Cue 专属实测 |
| bestgeneralaiagents.com Cue 词条 | 不收：工具目录站词条，无实测 |
| integrated.social「What Is Cue by Manus?」 | 不收：依据官方资料与媒体报道整理的案头综述，无自己的实测（2026-12-08 检索命中） |
| ClawdBytes「Cue Agents Get Identities but Hit Wall of Web Forms」（12-01） | 不收：评论文章，无实测；电话 0.99/9.99 美元价差一事已由已收 App Store 页覆盖 |
| launchvideo.com Cue Agents Explore 上线数据页 | 不收：上线帖数据统计页，非关于 Cue 功能的资料 |
| PAEval 评估站 | 不收：评估站首页，非产品本身的资料 |
| spke/worthview/openaimaster/aistify 等发布期复述文 | 不收：9 月发布期复述，无新信息 |
| 帮助中心新增 18947375「How does the limited-time free Slides offer work?」（2026-12-09） | 不收：Manus 本体 Slides 限时免费优惠说明，正文 0 次提到 Cue；帮助中心总数因此由 130 篇变为 131 篇 |
| aitooltier.com「Manus AI Review 2026」（更新于 2026-12-07） | 不收：工具目录页，Cue 只占一节复述发布文与官方页面，无实测（与 12-08 轮次 aitooltier 判断一致） |
| openassistant.us「Cue by Manus vs Claude Cowork」（约 12 月） | 不收（本产品侧）：两产品对照，属 industry 范围，已报主对话由 industry 轮次判断 |
| PAEval 12-04 更新 Grok Bot / Cue 对照（区分 Manus 2.0 / Studio 与 Cue） | 不收（本产品侧）：多产品对照，属 industry 范围，已报主对话由 industry 轮次判断 |
| apkcube.com「Cue: Your Personal AI Agent」（26.19.12，12-09） | 不收：应用下载镜像站，只复制应用商店介绍与版本说明 |
| hail.so「The 11 best Meta Muse alternatives in 2027」（12-09 更新） | 不收（本产品侧）：多产品榜单，Cue/Manus 只占一节；属 industry 范围，已报主对话 |
| fireworks.ai PersonalAgentEval 榜单（12-03 更新，Manus Cue 19.1%） | 不收（本产品侧）：多产品评估榜单，属 industry 范围，已报主对话 |
| help.cue.im 12-11 更新另两篇：改密码/绑定手机号（18457256）、Skills 使用与排障（18457311） | 不收：账号操作与操作指南，无新机制；Skills 页仅一点新信息——自定义 Skill 与内置同名时自定义优先，记入本轮报告 |
| help.cue.im 12-01 批量更新 14 篇（设备语言、Memory/Dream、WhatsApp、Apple Messages、Telegram/LINE、电话号码、定时自动化、邮箱/Gmail、钱包、电脑、连接应用、管理智能体、消息连接等）与 11-16/17 文章 | 本轮未逐篇收：窗口外批量上线内容，留待后续轮次或 Sky 决定是否补收；其中消息连接页称 Slack 已不在 Messaging 中提供，与已收 Manus 帮助页（iMessage/Telegram/LINE/Slack 四种）不一致，待核 |
| wandabuilds.ai「Manus Cue review」（Wanda Oyola，2026-09-29） | 不收：SEO 型个人站（大量「AI for X 职业」页面），一晚实测只有 Marketplace 接电话与披萨询价两则轶事、无自测截图（配图均为官方图），其余复述发布文加 FAQ，无可核对细节 |
| sfeir.com 法文三篇（12-11，智能体身份/Agent 365/Entra 对照、免费智能体） | 不收（本产品侧）：案头分析，Cue 只占一节、无实测；属多产品对照，已报主对话由 industry 判断 |
| kevinmind.com 四产品比较（11-29，12-12 更新 Muse 一节） | 不收（本产品侧）：Cue/dots/Grok/Muse 对照，含作者巴厘岛行李电话一则个人体验；属 industry 范围，已报主对话 |
| tooldirectory.ai Cue 词条（12-12 刷新）、giverefer.com 邀请码站、technoa5bar 榜单、inite.ai 替代品榜单、virlo.ai 营销页 | 不收：工具目录/邀请码聚合/榜单/厂商营销页，无实测；giverefer 称已核 help.cue.im 是本轮发现该站的线索 |
| stringers.io 80K 安装文（12 月刷新） | 仍不收：应用情报估算无一手来源（与 12-10 判断一致） |
## 已知问题

- 会员定价帮助页（11711111）2026-11-10 修改后，「Cue phone-number subscriptions」一节下面多了 Plan (Monthly)、Plan (Annually) 两个小标题和 4 张截图，截图内容是「Upgrade to Manus Pro」的 20/40/200 美元月付与 17/34/167 美元年付价格表，属于 Manus 本体套餐，不是 Cue 号码价格；Cue 一节的文字没变，已收页面不改（2026-11-28）。
- App Store 内购列表 2026-11-28 版本：Cue Plus 20 美元、Cue Pro 100 美元、Cue Max 200 美元、Cloud Computer 39 美元、各国号码 9.99 美元；11-05 版本没有 Cue Plus，Cue Max 还有 2000 美元一档。
- App Store 内购列表在版本号不变时也会变：2026-12-04 两次下载结果一致，但与 12-03 存档相比英国、泰国号码不再列出，以色列号码重新列出，US Phone Number 由两次变为三次，版本仍为 26.19.9。内购列表是服务端随时可变的，核对时以当日两次下载为准（2026-12-04 22:16 轮次）。

- 电话号码价格：App Store 内购列表（2026-11-05）各国号码均为 9.99 美元；xiangxiang103 在发布次日看到美国号码 0.99 美元/月，53AI 博主称首批 0.99 美元、之后 9.99 美元，可能是早期优惠。App Store 还列出 Cue Pro 100 美元、Cue Max 200 美元与 2000 美元、Cloud Computer 39 美元，不写计费周期；应用介绍说获得资格后免费附带 Plus。
- 电话号码价格的第三个数字：硅星人实测（`media/2026-09-29-guixingren-manus-2-cue`）第 1 张截图是 Cue 注册引导的「Choose my number」界面，新加坡 +65 号码标「USD 3.99 / month」（文章发于 2026-09-29，截图时间未写明）。与 App Store 内购的 9.99 美元、xiangxiang103 看到的美国号码 0.99 美元/月都不同，可能因国家或时期而异；截图里的价格没有写进该页摘要，分析时对照（2026-11-28 补图时发现）。
- Google Play 介绍文字会随版本改动（例如 10-08 版写「depending on availability」，11-04 版已删）。
- 电话分两种（innovaTopia 2026-11-28 日文实测）：标准「Cue の電話」是各智能体共用的外呼专线，每周额度内最多 125 分钟、不另收费；要接听、回拨或在对应地区收发短信，需另按月租用「専用電話」号码。此前 App Store 内购只列出 9.99 美元的号码价格，未区分两种。
- Cue 设置里「Cue に関する広告」默认开启，开启后会与营销方共享个人信息用于站外广告（innovaTopia 2026-11-28 实测）。

## 命名约定

- Manus 博客：`<日期>-<slug>`；帮助页：`<修改日期>-help-<slug>`；应用商店：`<更新日期>-google-play-listing`。
- 中文媒体与社区：`<日期>-<媒体或作者拼音/账号>-<关键词>`。
