---
name: collect-today
description: 收集 Today AI（齐俊元创办的初创公司）的资料时使用：Today 的官方渠道、抓取方法、收录范围与已知问题。与 collect-sources 配合使用，通用流程与页面规则见 collect-sources。
---

# 收集 Today AI 资料

通用流程、页面模板与翻译规则见 `skills/collect-sources/SKILL.md`。本文件只记录 Today 特有的内容；与通用规则冲突时，以本文件为准。

## 状态

| 项目 | 值 |
| --- | --- |
| 产品目录 | `content/zh-cn/docs/today/` |
| 发布日期 | 国际版（today.ai）2026-09 初开始公测（品玩 09-09 的体验稿；官方博客 2026-08-03 起已发文）；国内版（todayai.cn）2026-09 下旬上线（报道有 09-24、09-25 两种说法） |
| 最后收集日期 | 2027-01-01（11:16轮：无新资料；today.ai/articles仍404，App Store美区仍1.32.1，HandsFree相关均为已收智东西实测的转载改写）；2026-12-31（美东22:25轮，即UTC 01-01 03:25，晚于23:16轮：补全1篇——智东西 12-29 HandsFree实测由仅链接改为全文，原站 zhidx.com/p/624565.html 可直接下载（图片主机并发高会断开，用2路加重试）；App Store仍1.32.1，today.ai/articles仍404）；2026-12-31（23:16轮：无新收；HandsFree改写一批不收，today.ai/articles仍404，App Store美区仍1.32.1，国内桌面1.32.2仅版本索引）；2026-12-31（11:16轮：App Store页原文更新至1.32.1（12-29，美区）；HandsFree转载/改写一批不收）；2026-12-31（补齐 12-13 以来：新收 5 篇 HandsFree/Tango（产品页仅链接、Tango 页节选、团队访谈、智东西仅链接、苏米客实测））；2026-12-13（22:16 轮次：本轮无新资料；today.ai/articles 与 /articles/blog 仍 404，App Store 美区仍 1.30.0（12-11）；窗口内只有已判读材料，张小珺 160 期官方文字版仍未找到）；2026-12-13（10:16 轮次：本轮无新资料；today.ai/articles 与 /articles/blog 仍 404，Wayback 最近快照仍为 2026-10-09；两版首页标语与 11-28 收录版一致、原始 HTML 内「下架」0 处、「评估」各 3 处仍为非可见 boilerplate，支持页 200；App Store 美区仍 1.30.0（2026-12-11，更新说明与已存档一致，评分 22 个）；Google Play 已升至 1.30.0（Dec 10, 2026，更新说明为聊天壁纸、头像大小与动画修复，无 Read Aloud 一项，按惯例不单独收、不改 App Store 页）；Chrome 扩展中国版仍为 2026.11.24.26；张小珺 160 期仍只有第三方机器转写/AI 摘要（aivideotranscript、thefabulous、zjai、wav.pub、BidClub），公众号官方文字版仍未找到，不收；人人都是产品经理 12-10 编译评论（碳硅纪等转载）无自有实测、融资类，不收；2ai.tools 目录页 12-13 更新为 SEO 聚合，不收；下架事件无后续，官方通知原文与「科技资讯」11-27 文仍未找到；《乱翻书》277 期、aitube.vip DEMO 文仍待原文/Sky 决定）；2026-12-12（22:16 轮次：本轮无新资料；App Store 美区仍 1.30.0，博客段仍 404；人人都是产品经理编译评论无自有实测不收，张小珺 160 期第三方转写不收、公众号官方文字版仍未找到）；2026-12-12（10:16 轮次：本轮无新资料；App Store 美区仍 1.30.0，张小珺 160 期第三方转写不收、公众号官方文字版仍未找到）；2026-12-11（22:16 轮次：无新收，原文状态更新 1 处——App Store 美区已升至 1.30.0（说明与已存档一致）；张小珺 160 期第三方机器转写不收，未找到公众号官方文字版）；2026-12-11（10:16 轮次：新收 1 篇——社区 1 篇（张小珺 160 期齐俊元 4 小时访谈小宇宙原页 ★，只有 shownotes 与 7 段时间轴、无官方文字稿，节选存档待补全；第三方机器转写中的融资额等未核实、不写入摘要）；App Store 页更新 1.30.0（台/港/日/英区 12-11，美区当时仍 1.29.1；聊天壁纸、朗读、头像大小）；today.ai/articles 仍 404；下架事件无后续）；2026-12-10（22:16 轮次：本轮无新收资料；张小珺商业访谈录约第 160 期齐俊元访谈（2026-12-11，272 分钟）★ 级一手长访谈已发现，但小宇宙/Apple Podcasts 原节目页未找到、只有 BidClub 第三方整理，按先例不收 BidClub，待原文/shownotes/公众号文字版；App Store 仍 1.29.1；today.ai/articles curl 复核仍 308 后 404、/articles/blog 404，未恢复；放弃人人都是产品经理融资综述（案头复述、融资类不收）、jxxy 窗口外推介实测；乱翻书 277 期等仍待 Sky 决定）；2026-12-10（10:16 轮次：本轮无新资料；极客公园齐俊元对话找到原文 geekpark.net/news/375093（网站页标 2026/12/09，转载 12-08 已出现），已改以原文为 sourceUrl、fidelity 改全文、日期由推断的 12-07 改为 12-08 并改目录名，数科网等转载入 altUrls，补原文页首摘要与头图来源行，原文头图下载超时未取得；today.ai/articles/ 与 /articles/blog 仍 404，Wayback 最近快照仍为 2026-10-09；两版首页与 11-28 收录版比对可见文字无实质变化，原始 HTML 内「评估」各 3 处、「下架/备案」0 处，仍为非可见 boilerplate；支持页 200；App Store 仍为 1.29.1（12-06，117.6 MB，评分 19 个、平均约 3.32，未收评分故不改页）；Google Play 仍为 1.29.1；Chrome 扩展中国版仍为 2026.11.24.26；下架事件无后续进展，官方通知原文与「科技资讯」11-27 文仍未找到；《乱翻书》277 期是否补收仍待决定；aitube.vip DEMO 文本轮检索重现、仍不完整，未重复核查）；2026-12-09（22:16 轮次：本轮无新资料；极客公园对话页补 2 条 altUrls（搜狐转载与智源社区转载，与已收页逐段一致）；today.ai/articles/ 仍 404（Wayback 最近快照仍为 2026-10-09））；2026-12-09（10:16 轮次：本轮无新资料；today.ai/articles/ 仍 404（直接 404，final URL 为 /articles，无 308 跳转），Wayback 最近快照仍为 10-09；两版首页与 11-28 收录版逐行比对可见文字无变化（国际版抽取行数与收录版一致 141 行，差异仅为收录版正文是已翻译的中文；国内版 0 行差异）；两首页原始 HTML 内「下架/评估/备案」仍只见于服务条款 boilerplate、调试开关文案与健康隐私文字，非可见内容（国际版「评估」3 处、国内版 3 处，「下架」「备案」0 处）；支持页 200 正常；App Store 仍为 1.29.1（12-06，更新说明与 1.29.0 逐字相同，大小 117.6 MB）；Google Play 仍为 1.29.1（12 月 4 日）；Chrome 扩展中国版仍为 2026.11.24.26；下架事件无后续进展：官方通知原文仍未找到，「科技资讯」11-27 文仍未找到；《乱翻书》277 期是否补收仍待决定；aitube.vip DEMO 文今晨未重复核查；极客公园齐俊元对话新增 aitntnews 同文转载，已补进已收页面 altUrls；bingqiangzhou.github.io 的同对话学习笔记为二手整理加个人观察，不收；jxxy.net「Personal Agent 生态笔记」为 8 产品行业综述，转 industry 候选；AIReport.NET 融资文本轮检索未见新更新）；2026-12-08（22:16 轮次：新收 1 篇 ★——极客公园创新大会 2027 齐俊元对话（推断 2026-12-07，数科网转载全文，极客公园原文地址未找到）；today.ai/articles/ 仍 404（经 308 跳转后 404），Wayback 最近快照仍为 10-09；两版首页与 11-28 收录版逐行比对可见文字无变化；两首页原始 HTML 内「下架/评估/备案」仍只见于服务条款 boilerplate、调试开关文案与健康隐私文字，非可见内容；支持页 200 正常；App Store 仍为 1.29.1（12-06，更新说明与 1.29.0 逐字相同，大小 117.6 MB）；Google Play 仍为 1.29.1（12 月 4 日）；Chrome 扩展中国版仍为 2026.11.24.26；掘金 12-06 Today 卷文重现，已判过不收；下架事件无后续进展：官方通知原文仍未找到，「科技资讯」11-27 文仍未找到；《乱翻书》277 期是否补收仍待决定；aitube.vip DEMO 文本轮未重复核查）；2026-12-08（10:16 轮次：本轮无新资料；检索无 Today 专属新闻；today.ai/articles/ 经 curl -L 核实仍 404（308 跳转后 404））；2026-12-07（22:16 轮次：本轮无新资料；today.ai/articles/ 仍 404；两版首页与 11-28 收录版比对无实质变化；App Store 仍为 1.29.1；掘金 12-06 Today 卷文为官网复述加泛化描述、无一手实测，不收）；2026-12-07（10:16 轮次：本轮无新资料；App Store US 版本仍为 1.29.1（12-06）；today.ai/articles/ 仍 404）；2026-12-06（22:16 轮次：本轮无新资料；App Store 美国区仍为 1.29.1（12-06，更新说明与 1.29.0 逐字相同，应用大小 117.6 MB），10:16 轮次已覆盖原页面，本轮无变化；Google Play 仍为 1.29.1（12 月 4 日），更新说明仍为 "New version is back!"；today.ai/articles/ 仍 404（经 308 跳转至 /articles 后 404），Wayback 最近快照仍为 10-09；两版首页与 11-28 收录版逐行比对可见文字无变化（抽取差异仅为图片链接、导航与一级标题标记）；两首页原始 HTML 内「下架/评估/备案」仍只见于服务条款 boilerplate、调试开关文案与健康隐私文字，非可见内容；支持页 200 正常；Chrome 扩展中国版仍为 2026.11.24.26；下架事件无后续进展：官方通知原文仍未找到，「科技资讯」11-27 文仍未找到；《乱翻书》277 期是否补收仍待决定；aitube.vip DEMO 文今晨 10:16 轮次已再查仍不完整，本轮不重复核查；AIReport.NET 融资文 12-06 更新今晨已判为仅日期刷新、无新内容；中文视讯转载的网易 11-04 三产品实测与已列 industry 候选同一篇，转载无新增内容）；2026-12-06（10:16 轮次：官方更新 1 篇——App Store 应用更新到 1.29.1（2026-12-06，更新说明与 1.29.0 逐字相同，应用大小 117.5 MB→117.6 MB，应用介绍、内购价格与评分未变），已按原文更新规则覆盖原页面（1.29.1 条目中文按 1.29.0 条目照录）；Google Play 仍为 1.29.1（12 月 4 日），更新说明仍为 "New version is back!"；today.ai/articles/ 仍 404（经 308 跳转至 /articles 后 404），Wayback 最近快照仍为 10-09；两版首页与 11-28 收录版逐行比对可见文字无变化（抽取差异仅为图片链接与一级标题标记）；两首页与支持页原始 HTML 内「下架/评估/备案」仍只见于服务条款 boilerplate 与调试开关文案，非可见内容；Chrome 扩展中国版仍为 2026.11.24.26，国际版商店页读不到版本串；下架事件无后续进展：官方通知原文仍未找到，「科技资讯」11-27 文仍未找到；《乱翻书》277 期是否补收仍待决定；aitube.vip DEMO 文 12-06 再查仍不完整（页标「登录后查看剩余 30% 内容」，正文断在句中），首发公众号原文仍未找到，维持待找到原文后补收；AIReport.NET 融资文 12-06 再更新，仍仅日期刷新、无新内容）；2026-12-05（22:16 轮次：本轮无新收；today.ai/articles/ 现为 308 跳转至 /articles 后 404（此前为直接 404），/articles/blog 仍 404，Wayback 最近快照仍为 10-09；两版首页与 11-28 收录版逐行比对可见文字无变化；支持页 200 正常；App Store 美国区仍为 1.29.0（12-03）；Google Play 仍为 1.29.1（12 月 4 日），更新说明仍为 "New version is back!"；Chrome 扩展中国版商店页读不到版本串，国际版第三方审计站显示 2026.11.24.25（11-25 更新）；下架事件无后续进展；《乱翻书》277 期是否补收，待 Sky 决定；下架文网易号地址已在库中 today 2026-11-29-ifeng 页 altUrls 内，无需再补）；2026-12-05（10:16 轮次：本轮无新资料；today.ai/articles/ 仍 404（现为直接 404，12-03 轮次记为经 308 跳转后 404），Wayback 最近快照仍为 10-09；两版首页与 11-28 收录版逐行比对可见文字无变化（抽取差异仅为一级标题标记）；两首页原始 HTML 内「下架/评估/备案」仍只见于服务条款 boilerplate、调试开关文案与健康隐私文字，非可见内容；支持页亦无下架相关内容；App Store 美国区仍为 1.29.0（12-03）；Google Play 版更新到 1.29.1（12 月 4 日），更新说明仍为 "New version is back!"，按惯例不单独收、不改 App Store 页；Chrome 扩展中国版仍为 2026.11.24.26；下架事件无后续进展：官方通知原文仍未找到，「科技资讯」11-27 文仍未找到；《乱翻书》277 期是否补收仍待决定；新见 ifetchora 软件目录页、hqwc.cn 掘金横评转载、unwire 高德文仅一句提及 Today，均不收；AIReport.NET 12-05 更新本轮再见，仍仅日期刷新、无新内容）；2026-12-04（22:16 轮次：本轮无新资料；today.ai/articles/* 仍全部 404（Next.js「Page not found」），Wayback 最近快照仍为 10-09；两版首页与 11-28 收录版逐行比对可见文字无变化；两首页原始 HTML 内「下架/评估/备案」仍只见于服务条款 boilerplate 与调试开关文案，非可见内容；App Store 美国区仍为 1.29.0（12-03）；Google Play 版核实亦为 1.29.0（12 月 3 日），更新说明为 "New version is back!"；Chrome 扩展中国版仍为 2026.11.24.26；下架事件无后续进展：官方通知原文仍未找到，「科技资讯」11-27 文仍未找到；《乱翻书》277 期是否补收仍待决定；新发现：钛媒体 12-02 赛道综述转 industry 候选，京东 JoyAI（12-01 公测）为新候选产品；中文视讯转载的网易 11-04 三产品实测与已列 industry 候选同一篇）；2026-12-04（10:16 轮次：官方更新 1 篇——App Store 应用更新到 1.29.0（2026-12-03，新增「Ask Today」分享入口、多图滑动叠放、更快的按住说话语音输入与实时状态更新，应用大小 109.1 MB→117.5 MB，内购价格未变），已按原文更新规则覆盖原页面；today.ai/articles/* 仍全部 404（Next.js「Page not found」），Wayback 最近快照仍为 10-09；两版首页与 11-28 收录版逐行比对文字无变化（抽取差异仅为一级标题降级方式）；两首页原始 HTML 内「下架/评估/备案」仍只见于服务条款 boilerplate，非可见内容；Chrome 扩展中国版仍为 2026.11.24.26；下架事件无后续进展：官方通知原文仍未找到，「科技资讯」11-27 文仍未找到；《乱翻书》277 期是否补收仍待决定）；2026-12-03（22:16 轮次：本轮无新资料；today.ai/articles/* 仍全部 404，Wayback 最近快照仍为 10-09；两版首页与 11-28 收录版逐行比对可见文字无变化（抽取差异仅为标题标记与导航链接）；两首页原始 HTML 内「下架/评估/备案」仍只见于服务条款 boilerplate，非可见内容；App Store 仍为 1.28.0（11-26）；Chrome 扩展中国版仍为 2026.11.24.26；下架事件无后续进展：官方通知原文仍未找到，「科技资讯」11-27 文仍未找到；《乱翻书》277 期是否补收仍待决定）；2026-12-03（10:16 轮次：本轮无新资料；today.ai/articles/* 仍全部 404（Next.js「Page not found」），Wayback 最近快照仍为 10-09；两版首页与 11-28 收录版逐行比对文字无变化（抽取差异仅为标题标记与已删的导航链接）；两首页原始 HTML 内「下架/评估/备案」各仅 1 处，与此前轮次相同的服务条款 boilerplate，非可见内容；App Store 仍为 1.28.0（11-26）；Chrome 扩展中国版仍为 2026.11.24.26；下架事件无后续进展：官方通知原文仍未找到，「科技资讯」11-27 文仍未找到；新浪转载的晚点访谈（10-16）已补进已收页面 altUrls；窗口外发现《乱翻书》第 277 期（09-24）Today 团队访谈全文稿（neodrop.ai），是否补收待决定）；2026-12-02（22:16 轮次：本轮无新资料；today.ai/articles/ 现为 404（此前 409），仍无可收内容）；2026-12-02（10:16 轮次：无新资料；today.ai/articles/* 状态有变：此前 409（Cloudflare Error 1001 / DEPLOYMENT_NOT_FOUND）现为 Next.js「Page not found」404，正文「The page you're looking for doesn't exist or may have moved」，Wayback 最近快照仍为 10-09；两版首页与 11-28 收录版逐行比对文字无变化（抽取差异仅为标题标记），两首页与支持页可见文字均无「下架/评估/备案」字样（原始 HTML 内嵌的服务条款 boilerplate 含 suspend/评估字样，非可见内容）；App Store 仍为 1.28.0（11-26）；Chrome 扩展中国版仍为 2026.11.24.26；下架事件无后续进展：官方通知原文仍未找到，「科技资讯」11-27 文仍未找到）；2026-12-01（22:16 轮次：无新资料；today.ai/articles/* 仍全部 409，Wayback 最近快照仍为 10-09；两版首页与 11-28 收录版逐行比对文字无变化、两首页与支持页正文均无「下架/评估/备案」字样；App Store 仍为 1.28.0（11-26）；Chrome 扩展中国版仍为 2026.11.24.26；下架事件无后续进展：网易号 11-29 鞭牛士稿与已收凤凰网稿逐字相同，已补进已收页面 altUrls；官方通知原文仍未找到，「科技资讯」11-27 文仍未找到）；2026-12-01（10:16 轮次：无新资料；today.ai/articles/* 仍全部 409，Wayback 最近快照仍为 10-09；两版首页与 11-28 收录版逐行比对无变化；App Store 仍为 1.28.0（11-26）；下架后续无新进展、官方通知原文仍未找到）；2026-11-30（22:16 轮次：无新资料；today.ai/articles/* 仍全部 409，下架事件无后续进展；today.ai 与 todayai.cn 首页文字无变化；App Store 仍为 1.28.0（11-26）；Wayback 自 11-01 起无新快照）；2026-11-30（10:16 轮次：无新资料；/articles/blog、能力页、集成页仍全部 409，Wayback 最近快照仍为 10-09；国际版与国内版首页与 11-28 收录版比对文字无变化；App Store 美国区仍为 1.28.0（11-26）；Chrome 扩展中国版仍为 2026.11.24.26；下架后续只有两篇：bianews 与已收凤凰网大风号稿逐字相同，不收；zennew 投稿文复述鞭牛士稿并自行添加「存量用户可继续使用、数据保留」等无来源说法，不收，其引用的「科技资讯」11-27 文未找到；官方通知原文仍只见到凤凰网稿中的截图，未找到官方原文；两首页与支持页正文均无「下架/评估/备案」字样）；2026-11-29（22:16 轮次：新收 1 篇 ★——凤凰网大风号 11-29 下架报道（Today AI 11-27 通知：配合生成式 AI 服务评估流程，即日起陆续从主要应用商店暂时下架）；/articles/blog、能力页、集成页仍 409（Wayback 最近快照仍为 10-09）；国际版与国内版首页与 11-28 收录版比对文字无变化；App Store 美国区仍为 1.28.0（11-26）；Chrome 扩展中国版未核实到版本号（商店页读不到）；光锥智能 11-04 灵光 vs Today 双产品实测转 industry 候选）；2026-11-29（10:16 轮次：无新资料；/articles/blog、能力页、集成页仍全部 409（11-28 部分恢复的缓存已失效，Wayback 上 articles/blog* 在 10-27 后无新快照、最近仍为 10-09）；国际版与国内版首页与 11-28 收录版比对无实质变化；App Store 仍为 1.28.0（11-26）；Chrome 扩展中国版仍为 2026.11.24.26；掘金 11-28 三产品横评与网易 11-04 三产品实测转 industry 候选）；2026-11-28（22:16 轮次：无新资料；/articles/blog 部分恢复可读（缓存 11-27），最新仍为 10-27，集成页仍 409；industry 收 tmtpost 灵光 vs Today 实测（11-03，★）与 163.com 中国版 Muse 访谈（11-01））；2026-11-28（10:16 轮次：无新资料；/articles/blog 仍返回 409，App Store 仍为 1.28.0（11-26））；2026-11-28（美东；增量：官方 3 篇——国际版首页、国内版首页（均为 11 月改版后的新首页）、美国区 App Store 页（含 Pro/Pro+/Ultra 内购价格）；社区 1 篇——K姐研究社 09-30 上手文（此前漏收，经 AI工具集 转载页找到原文）；智能涌现「十个核心问题」补 36氪英文版 altUrls，晚点访谈补网易转载 altUrls；`today.ai/articles/` 整段失效（博客、能力页、集成页均返回 409），本轮无法检查博客新文章；Chrome 扩展中国版 11-25 更新到 2026.11.24.26，说明文字未变，不更新页面）；2026-11-10（增量：博客列表最新仍为 10-27；能力页、集成页用 auto 抽取失败，本轮未比对）；2026-11-06（美东；补收用户发来的公众号文章：媒体 2 篇、社区 1 篇）；2026-11-05（美东；第一轮：官方 8 篇、媒体 4 篇，其中 9 篇是旧笔记 learning-ai-agent 的 Today 资料索引引用过的） |
| 实测材料 | 没有：旧笔记的 `agents/personal/today/` 是 2026-11-02 的资料阅读与验证方案，作者注明没有注册、订阅或安装，不迁入 |

## 背景

- 创始人齐俊元（英文署名 Junyuan），曾创办 Teambition，之后在阿里（阿里云盘）、飞书和字节（豆包 PC 端）负责产品。报道称他 2014 年就买下 today.ai 域名。
- 据虎嗅 2026-10-28 的融资报道，Today AI 是上海徐汇的汇翮智能旗下产品，Chrome 扩展的开发者署名为 TODAY AI PTE. LTD.（新加坡）。2026-10-21 宣布首轮融资超过 2 亿美元（IDG、腾讯、五源、蚂蚁、红杉中国、传音等）。
- 两套服务分开：国际站 today.ai 与国内站 todayai.cn 的账号、插件、连接器、套餐都不同，资料要分别标明是哪一边的。

## 收录范围

- 收：Today 的产品说明、功能发布、能力与集成页、浏览器插件和应用商店说明，以及专门写 Today 的报道、实测和团队访谈。
- 官方博客中讲 Today 本身的文章收；占博客多数的 SEO 指南不收，包括介绍竞品的「What is Claude Duet / Grok Bot / Instinct / Manus Cue / Meta Muse / OpenAI Dots / Town AI」、通用指南（best AI personal assistants、how to use AI as personal assistant、AI daily briefing、meeting notes、email calendar privacy、what should AI agent remember、why AI agents need cloud computers、personal agent landscape、personal AI agent use cases、benchmarks explained、Gemini personal assistant、assistant vs agent、personal agent vs work agent 等）。这些文章是厂商写的竞品或品类科普，不是 Today 的一手资料；以后若出现讲 Today 自身机制的段落再个别判断。
- 法律文档（中国服务协议、国际服务条款、两份隐私政策）按 tracking.md 不收。
- 融资快讯、公司新闻（新浪「累计完成超2亿美元融资」、智东西「腾讯联手蚂蚁…」及搜狐转载、格隆汇、融中财经「豆包天才90后，融了13亿」、EqualOcean 英文稿、虎嗅「上海徐汇两家个人Agent公司完成天使轮融资」、36氪「传音投资Today AI」）不收；融资信息已在智能涌现的团队访谈中。

## 官方渠道

| 渠道 | 地址 | 内容 | 抓取方法 |
| --- | --- | --- | --- |
| 首页 | 国际版 `today.ai/`，国内版 `todayai.cn/` | 产品定位、记忆与主动服务、能力概述；国内版顶部有新用户福利 | 直接下载，`extract.py <html> body`；删页首「Log in / Download」导航，唯一的一级标题降为正文；图片把 `_next/image` 的 `w=3840` 改成 `w=1080` 再下载，基准地址写 `https://today.ai`（结尾不带斜杠，否则拼出 `//today.ai/...` 下载失败）。2026-11-28 起收 |
| App Store（美国区） | `apps.apple.com/us/app/id6760608312`（Today: Personal AI Assistant，开发者 Today AI PTE. LTD.） | 应用介绍、内购价格、版本记录 | 简介用 `itunes.apple.com/lookup?id=6760608312&country=us` 的 `description`；信息栏、内购、版本记录从页面内嵌数据取（`"$kind":"Annotation"`、`textPair`、`TitledParagraph`）。2026-11-26 版 1.28.0 |
| Google Play | `play.google.com/store/apps/details?id=ai.today.android.app` | 应用介绍 | 与 App Store 介绍基本相同，只多几处 SEO 措辞（「daily planner」等），记入 App Store 页的 `altUrls`，不单独收 |
| 支持页 | `today.ai/support`、`todayai.cn/support?language=zh` | 联系方式与常见问题 | 2026-11-28 未收：只有联系邮箱、登录与删号说明、「目前支持 iOS 和 macOS 与 Web」一句，按边缘资料不收 |
| 博客 | `today.ai/articles/blog/<slug>`，中文版 `today.ai/articles/zh-Hans/blog/<slug>`；列表 `/articles/blog` | 产品说明、功能发布、SEO 指南 | 直接下载，`extract.py auto` 可用；JSON-LD 有 `datePublished`、`dateModified`。没有 sitemap |
| 能力页、集成页 | `today.ai/articles/zh-Hans/capabilities`、`/integrations` | 能力与连接器清单 | `auto` 只抽到一小块，用选择器 `body` 再删页首导航和页尾行动号召；集成页中文版的条目说明是英文，几十个 logo 不下载 |
| 场景页 | `/articles/recording`、`/finance`、`/healthcare` 及子页 | 落地页 | 2026-11-05 未收：营销页，内容与能力页、博客重复 |
| Chrome 扩展 | 中国版 `chromewebstore.google.com/detail/edkhmdfegifiidpkfifcoiafjgbopggj`；国际版另有「Today AI」 | 插件说明、隐私披露 | 直接下载，`extract.py auto`，按「概述」「详情」「隐私权」三节取；国际版扩展 2026-11-05 未收 |
| 国内站 | `todayai.cn/landing` | 首页 | 单页应用，静态 HTML 几乎没有文字，未收；`todayai.cn/sitemap.xml` 不存在 |
| 下载页 | `today.ai/downloads` | 桌面安装包（`releases.today.ai`） | 只有下载链接，不收 |

- App Store：应用名是「Today: Personal AI Assistant」，按「Today AI」检索找不到（2026-11-05），按「Today AI personal」能找到（2026-11-28）。Product Hunt 返回 403。
- **`today.ai/articles/` 整段失效（2026-11-28 发现）**：博客列表、文章、能力页、集成页都返回 409，正文是 Cloudflare「Error code: 1001」和 Vercel「DEPLOYMENT_NOT_FOUND」，`sitemap.xml` 也一样；首页、`/downloads`、`/support` 正常。Wayback 上 `today.ai/articles*` 最近的快照是 2026-10-10。已收的博客、能力页、集成页保持原样。下一轮先看这些地址是否恢复或搬到了新路径；首页改版后的能力介绍已收为首页一篇。**2026-12-02 更新**：上述地址现返回 404，页面为 Next.js 原生「Page not found」（「The page you're looking for doesn't exist or may have moved」），不再是 Cloudflare 409；Wayback 最近快照仍为 2026-10-09，仍无可读新内容。
- 中英文博客同日发布、内容相同，按同一内容的不同语言版本处理：以中文版为 `sourceUrl`，英文版记入 `altUrls`，`language: zh`，不需要翻译。中文版读来像由英文译出，但页面不说明原文语言，在收录说明里注明。

## 媒体与社区检索

- 中文检索词：`Today AI 齐俊元`、`Today AI 实测`、`todayai.cn`、`Today 个人智能体`
- 英文检索词：`"Today.ai" personal agent`、`Today AI Junyuan Qi`
- 「Today」是常见词，检索时要带「AI」「齐俊元」或域名。
- 中文报道多发在微信公众号（极客公园、Founder Park、智能涌现、量子位），再由虎嗅、36氪、智源社区、新浪转载；按惯例取转载并填 `reprintUrl`。智源社区（hub.baai.ac.cn）的转载页把 Founder Park 的文章标成「极客公园」，以文末署名为准。

## 媒体与社区的判断记录

已收的不再列出（以 `sourceUrl`、`reprintUrl`、`altUrls` 去重）。

| 资料 | 判断 |
| --- | --- |
| 量子位「豆包PC端前负责人，创业Agent操作系统」（闻乐，2026-09-25，智源社区转载） | 不收：上线快讯，以创始人经历和官网介绍为主，没有实测 |
| 人人都是产品经理「豆包前负责人，又做了个AI」（怪哥，2026-09-25） | 不收：评论文，实测例子转述自品玩的体验稿 |
| aicoin「Dialogue Today AI」（2026-09-23） | 不收：聚合站上的机翻文章，原文（某人拜访 Today 团队的中文帖子）未找到 |
| 融资与公司新闻（见收录范围） | 不收 |
| 什么值得买「AI助理还没学会干活，先学会了管人：实测融资2亿的Today」（2026-11-20） | 不收：约 2000 字，内容是转述小红书、知乎上的用户吐槽（推送不能关、连接器调不动、Token 消耗快），没有作者自己的实测，也没有附原帖链接 |
| 前途科技 accesspath.com「实测国产个人AI助手Today」（2026-10-09） | 不收：页面写明「编译自 极客公园」，是已收极客公园十天实测的改写 |
| AI工具集 ai-bot.cn「Today AI 实测」（2026-10-08） | 不收转载：文末注明原文是公众号「K姐研究社」09-30 的文章，已收原文 |
| MarkTechPost「Best Personal AI Agents in 2026」（2026-11-22） | 不收：横评，Today 只出现两次，没有独立信息 |
| aitube.vip「DEMO｜齐俊元重启 12 年前的 Today.ai」（樊雅婷，2026-11-11） | 不收：转载站全文不完整（页标「登录后查看剩余 30% 内容」），首发公众号原文未找到，无法取到可信全文；一周实测加团队访谈，质量高，待找到原文后补收 |
| 掘金「2026年AI智能体深测：当“执行密度”取代“对话质量”」（杭州趣猿人工智能，2026-11-28） | 未在本产品收：AionClaw、WorkBuddy、Today AI 三产品横评，归 industry；转 industry 候选；Today 部分疑似转述 11-03 钛媒体实测 |
| 网易「个人Agent上桌，谁先露了怯？」（2026-11-04） | 未在本产品收：灵光 2.0、Today AI、Alice 三产品实测，归 industry；此前漏收，转 industry 候选 |
| AIReport.NET「Today AI tops $200 million in cumulative funding」（2026-11-29 更新） | 不收：融资快讯复述 10-21 旧闻，融资类不收；且为 AI 聚合站 |
| coincamps.ai 快讯「刘芳玮加入 Today AI 任联合创始人」（约 2026-11-18，源 theblockbeats 快讯） | 不收：公司人事新闻，融资与公司新闻不收；另有 bibibi.cc 称其未加入，口径冲突 |
| banyannote.cc「Why Did an All-Star Investor Lineup Bet on a ByteDance Prodigy?」（2026-11-03） | 不收：融资分析，融资类不收；且在检索窗口外 |
| 凤凰网大风号「Today AI从主要应用商店暂时下架」（鞭牛士，2026-11-29） | 收（★）：Today AI 11-27 官方通知的转述与通知截图，应用商店下架为重大可用性变化；美国区 App Store 同日仍可查到 1.28.0，说明下架针对国内主要应用商店、陆续进行 |
| bianews「Today AI从主要应用商店暂时下架」（2026-11-29） | 不收：与已收凤凰网大风号鞭牛士稿逐字相同，无新信息 |
| 环球科技潮 zennew「Today AI从主要应用商店暂时下架」（元核侦台投稿，2026-11-29） | 不收：投稿站复述鞭牛士稿，并自行添加「存量用户可继续使用、原有对话与账号数据保留」「下架范围含安卓与苹果 App Store」等无来源说法，无法核实；其引用的「科技资讯」11-27 文未找到（无链接，检索不到）；阅读量仅 1，作者 33 篇投稿、1 粉丝，可信度低 |
| 钜亨网「12年前投資齊俊元，如今一起創業：劉方未加入Today AI擔任聯創」（2026-11-18 前后） | 不收：公司人事新闻，融资与公司新闻不收；与 coincamps 条目同一消息，另有 bibibi.cc 称其未加入，口径冲突；且在检索窗口外 |
| 光锥智能「实测：灵光和Today AI，谁才是中国版Muse？」（魏琳华，2026-11-04，潮起网转载） | 未在本产品收：灵光与 Today 双产品实测，归 industry；转 industry 候选 |
| 36氪「个人Agent火了，上海徐汇两个新秀拿下大融资」（2026-11-29） | 不收：融资快讯，融资类不收 |
| saibodan.com「Today AI：注册领 3 亿 Tokens＋3 个月 Pro」（核验 2026-11-29） | 不收：福利聚合站，复述官网首屏，无新信息 |
| 网易号「Today AI从主要应用商店暂时下架」（鞭牛士，2026-11-29，https://www.163.com/dy/article/LCTGFS8N0511A6N9.html） | 不收：与已收凤凰网大风号鞭牛士稿逐字相同（同两句正文、同一张通知截图），同一内容的不同地址；已补进已收页面的 `altUrls` |
| eastfrontier.com「Tencent and Ant Back Ex-ByteDance Executive's AI Assistant Start-Up as Funding Tops US$200 Million」（2026-10-22） | 不收：融资类，复述 10-21 旧闻；且在检索窗口外 |
| finance.biggo.com「Tencent and Ant Group Bet on the Same Horse as Shanghai AI Startup Today AI's Cumulative Funding Tops $200 Million」（约 2026-10-22） | 不收：融资类，复述 10-21 旧闻；且在检索窗口外 |
| toolin.ai / openaitools.app / aitopic.com 的 Today AI 工具目录页 | 不收：SEO/工具目录聚合页，复述官网与媒体旧信息，无一手内容 |
| SegmentFault「人工智能 - AI 日报」（2026-11-02、11-06） | 不收：综合 AI 日报，无 Today 专门内容 |
| AGI Hunt「AI 资讯日报 2026-11-28」 | 不收：综合 AI 日报，无 Today 专门内容 |
| AIReport.NET「Today AI tops $200 million in cumulative funding」（2026-11-29 更新，2026-12-02 再更新） | 不收：融资快讯复述 10-21 旧闻，融资类不收；且为 AI 聚合站；12-02 的更新未见新内容 |
| 潮起网 ichaoqi.com 转载光锥智能「实测：灵光和Today AI，谁才是中国版Muse？」（2026-11-04 原文） | 不收转载：与已列 industry 候选的光锥智能 11-04 原文同一篇，转载无新增内容 |
| 「科技资讯」11-27 下架文（zennew 投稿文引用） | 仍未找到：检索不到该文，无链接，2026-12-02 轮次再次检索仍无结果；2026-12-03 轮次再检索仍无结果 |
| 新浪「与 Today AI 聊个人 agent：它就是 "the next big thing"」（finance.sina.cn，2026-10-16） | 不收转载：晚点 LatePost 同日访谈（程曼祺）的转载，已收公众号原文；新地址已补进已收页面 `altUrls` |
| AIReport.NET「Today AI tops $200 million in cumulative funding」（2026-11-29 更新，2026-12-03 再更新） | 不收：融资快讯复述 10-21 旧闻，融资类不收；且为 AI 聚合站；12-03 的更新未见新内容（仅日期刷新） |
| AIReport.NET「Today AI tops $200 million in cumulative funding」（2026-11-29 更新，2026-12-04 再更新） | 不收：融资快讯复述 10-21 旧闻，融资类不收；且为 AI 聚合站；12-04 的更新未见新内容（仅日期刷新） |
| jackqiu.co「Seven months old, $200 million raised. Personal agents in China.」（约 2026-10-27） | 不收：融资分析（Today 与 Manus 对照），融资类不收；且在检索窗口外 |
| App Store 应用 1.29.0（2026-12-03） | 官方更新：已按原文更新规则覆盖已收 App Store 页（新增 1.29.0 条目，应用大小 109.1 MB→117.5 MB，内购价格未变，应用介绍未变）；Google Play 版未核实 |
| 《乱翻书》第 277 期「先记住你，再替你开口：Today 团队谈个人助理的记忆与主动」（2026-09-24，neodrop.ai 全文稿） | 窗口外发现：Today 技术负责人高策与 founding member Suki 的 99 分 41 秒访谈全文（约 1184 行），讲记忆、主动、Harness、身份消解与模型选型（DeepSeek、Kimi K3、GLM 5.3）；发表于 09-24，在本轮检索窗口（11-29 起）之外，是否补收待决定 |
| toolin.ai / openaitools.app 的 Today AI 工具目录页 | 不收：已判过（SEO/工具目录聚合页），本轮检索重现，无新内容 |
| MiniMax Talkie 下架报道（2026-11-26–27，中央社等多家） | 与 Today 无关：另一家公司的 AI 伴侣产品因涉未成年人内容被苹果下架，不属本产品；同期检索噪音 |
| 钛媒体「Personal Agent"热"退潮了吗？」（TechHorizon，2026-12-02，腾讯新闻 12-04 转载） | 未在本产品收：赛道综述（京东 JoyAI 12-01 公测、字节 Spell、阿里千问Go、灵光、Muse、Instinct），Today AI 仅出现一次融资旧闻（一句），归 industry；转 industry 候选；京东 JoyAI 为新候选产品 |
| 中文视讯 tvcn.com.cn 转载「个人Agent上桌，谁先露了怯？」（霞光AI实验室 子墨，图片路径为 2026-11-06） | 不收转载：与已列 industry 候选的网易 11-04 同一篇（同作者、同标题、同文），转载无新增内容 |
| AIReport.NET「Today AI tops $200 million in cumulative funding」（2026-11-29 更新，2026-12-05 再更新） | 不收：融资快讯复述 10-21 旧闻，融资类不收；且为 AI 聚合站；12-05 的更新未见新内容（仅日期刷新） |
| geekfan.net「国产 AI 一周密集静默升级性能大幅提升，瞄准前沿智能体赛道」（约 2026-11-30） | 不收：讲 GLM、DeepSeek、Kimi、千问、豆包模型升级，无 Today 内容 |
| 高德地图 App Store 下架回应报道（gdgz.link，约 2026-12-01） | 不收：讲高德地图因审核材料问题下架，Today 下架仅在文中作为对比背景提及一句，非 Today 专门内容 |
| 36氪「腾讯下架未伴，AI伴侣在国内是伪需求？」（约 2026-12-01） | 不收：讲腾讯 AI 伴侣产品未伴下架，与 Today 无关；同期检索噪音 |
| 「科技资讯」11-27 下架文（zennew 投稿文引用） | 仍未找到：检索不到该文，无链接，2026-12-04 轮次再次检索仍无结果；2026-12-05 轮次再次检索仍无结果 |
| Google Play 应用 1.29.1（2026-12-04） | 官方小版本：Play 商店页显示 1.29.1、更新于 12 月 4 日，更新说明仍为 "New version is back!"，与 1.29.0 相同；iOS App Store 仍为 1.29.0（12-03）。按惯例 Play 不单独收，App Store 页不改，只记入状态 |
| hqwc.cn「2026年AI智能体深测：当“执行密度”取代“对话质量”」（2026-12-05 转载） | 不收转载：与已列 industry 候选的掘金 11-28 三产品横评（AionClaw、WorkBuddy、Today AI）同一篇，转载无新增内容 |
| ifetchora.com「Today: Honest Review, Comparisons & Free Alternatives (2026)」（2026-12-02） | 不收：软件下载目录/SEO 页，无一手实测；文案通用（称「本地离线」、与 Today 的云端执行不符），所称 Windows 版 1.28.1 无法核实 |
| unwire.hk「高德地圖回應 App Store 下架」（2026-12-01） | 不收：讲高德地图因审核资料问题短暂下架，Today 仅在文中作为背景提及一句（开发者自行撤下、与被平台下架不同），非 Today 专门内容 |
| geekxiao.com「AI 日报 · 2026-11-27」 | 不收：综合 AI 日报，无 Today 专门内容 |
| qingyuntop.ai「国产个人智能体实测：Today AI与蚂蚁灵光谁更像Muse？」（约 11-24） | 本轮检索重现：industry 2026-12-04 轮次已评估（窗口外、无日期署名、疑似今日头条衍生），无新判断 |
| aitube.vip「DEMO｜齐俊元重启 12 年前的 Today.ai」（樊雅婷，2026-11-11） | 本轮检索重现：仍为转载站不完整全文，首发公众号原文仍未找到，维持待找到原文后补收；2026-12-06 再查：页面仍标「登录后查看剩余 30% 内容」，正文断在句中（「Today 只有获得足够多的数据，才能表现得足够懂用」），仍取不到可信全文 |
| AIReport.NET「Today AI tops $200 million in cumulative funding」（2026-11-29 更新，2026-12-05 再更新） | 本轮再见：仍为 12-05 的日期刷新，无新内容，与表中上一条目为同一更新；融资类不收、AI 聚合站 |
| AIReport.NET「Today AI tops $200 million in cumulative funding」（2026-11-29 更新，2026-12-06 再更新） | 不收：融资快讯复述 10-21 旧闻，融资类不收；且为 AI 聚合站；12-06 的更新未见新内容（仅日期刷新） |
| tokenheart.ai / recodex.pro / aistartupsnews.com / aidailyinsights.cn / thecranechina（Substack）融资文（约 2026-10-23–25） | 不收：均为 10-21 融资旧闻的复述/改写，融资类不收；且在检索窗口外 |
| 掘金「国产版Muse Today 也太卷了：基础版永久免费，新号直接白给3亿Token」（2026-12-06） | 不收：官网复述加泛化描述、无一手实测；12-07 22:16 轮次已判，本轮检索重现，无新判断 |
| aiezz.com「Today AI」工具目录页 | 不收：SEO/工具目录聚合页，复述官网与媒体旧信息，无一手内容；与已判的 toolin.ai、openaitools.app 同类 |
| global.eefocus.com「Today AI Secures Over $200M Cumulative Funding for Its Proactive Personal AI Agent」（约 2026-10-22） | 不收：融资类，复述 10-21 旧闻；且在检索窗口外 |
| 极客公园「对话齐俊元：大厂都在做的 Personal AI，创业公司还有「两线生机」」（推断 2026-12-07，极客公园创新大会 2027 对话） | 收（★）：2026-12-08 22:16 轮次新收，数科网转载全文；极客公园原文地址未找到，日期按转载时间推断，待找到原文后核对 |
| 极客公园「对话齐俊元：大厂都在做的 Personal AI，创业公司还有「两线生机」」原文（geekpark.net/news/375093，网站页标 2026/12/09） | 原文更新：2026-12-10 找到原文，逐段比对与已收转载版一致；改 sourceUrl 为原文、fidelity 改全文、publisher 改极客公园，日期改 2026-12-08（转载 12-08 已出现），目录改名，转载地址入 altUrls |
| coincamps.ai 英文快讯「Qi Junyuan on Personal AI…」（约 2026-12-08） | 不收：极客公园对话的英文摘要快讯，无新信息，已收原文 |
| geekfan.net「齐俊元谈 Personal AI 赛道大厂扎堆入场…」（2026-12-08） | 不收：极客公园对话的改写整理，无一手信息；其引文标注极客公园 2026-12-08 发布，用作日期旁证 |
| jia.baoyu2023.top「对话齐俊元：Personal AI 的两线生机」（2026-12-09） | 不收：极客公园对话的摘要加转载整理，无新信息 |
| bingqiangzhou.github.io 学习笔记（2026-12-09 更新） | 不收：二手整理加个人观察（此前已判）；其标注对话 12-06 上午举行、极客公园 12-08 发布，用作日期旁证 |
| 新浪财经「17 年，IF 依然是创新者的主场：极客公园创新大会 2027 现场高光」（2026-12-09） | 未在本产品收：大会多嘉宾综述，Today 仅一段，归 industry；转 industry 候选 |
| saibodan.com 赛博鸡蛋 12-09 期 Today AI 福利条目 | 不收：福利聚合站复述注册赠送，无新信息（此前已判同类） |
| everydev.ai Today AI 工具目录页 | 不收：SEO/工具目录聚合页，无一手内容 |
| zyetor.com 同题转载（news/9735） | 未补 altUrls：检索摘要与已收对话同题同文，但直接下载与文本抓取均失败，未能逐段核实 |

| 张小珺 160 期第三方转写/摘要站（aivideotranscript、thefabulous、zjai.club、wav.pub，2026-12-11–12） | 不收：均为第三方机器转写或 AI 摘要/翻译，非官方文字稿；已收小宇宙 shownotes 节选页，待公众号官方文字版后补全 |
| 2ai.tools「Today AI」工具目录页（2026-12-13 更新） | 不收：SEO/工具目录聚合页，复述官网与媒体旧信息，无一手内容 |
| Google Play 应用 1.30.0（2026-12-10） | 官方小版本：更新说明为聊天壁纸/主题/气泡、头像大小、动画与修复（无 iOS 版的 Read Aloud）；按惯例 Play 不单独收，App Store 页不改，只记入状态 |
| Founder Park 公众号「对话齐俊元：大厂都在做的 Personal AI，创业公司还有「两线生机」」（2026-12-07 20:39，用户 2026-12-14 发来） | 不另收：极客公园旗下号，正文与已收极客公园对谈约 94% 相同；短地址与长地址补进该页 altUrls，按 Founder Park 的发布时间把日期与目录改为 2026-12-07，today 分析页 9 页的引用同步更新（用户 2026-12-14 要求） |

## 已知问题

- 博客文章的 `dateModified` 多为 2026-09-15（批量修改），按 `updatedAt` 记录。
- 能力页与集成页没有日期，取收集日期；内容会变（旧笔记 11-02 记录集成 55 项，11-05 仍为 55 项），发现变化时覆盖原页面。
- 虎嗅转载中的动图可能超过 600 KB，按规则改为链接。

## 命名约定

- 博客：`<datePublished>-<英文 slug>`；能力页、集成页：`<收集日期>-capabilities` / `-integrations`；扩展：`<更新日期>-chrome-extension-<china|intl>`。
- 中文媒体：`<日期>-<媒体拼音/英文>-<关键词>`，例如 `2026-10-08-geekpark-today-ten-days`。
