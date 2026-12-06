---
name: collect-microsoft-autopilot
description: 收集 Microsoft Autopilot（原 Microsoft Scout，微软）的资料时使用：Microsoft Autopilot 的官方渠道、抓取方法、收录范围与已知问题。与 collect-sources 配合使用，通用流程与页面规则见 collect-sources。
---

# 收集 Microsoft Autopilot 资料

通用流程、页面模板与翻译规则见 `skills/collect-sources/SKILL.md`。本文件只记录 Microsoft Autopilot 特有的内容；与通用规则冲突时，以本文件为准。

## 状态

| 项目 | 值 |
| --- | --- |
| 产品目录 | `content/zh-cn/docs/microsoft-autopilot/`（2026-11-10 建立） |
| 时间线 | 2026-06-02 Build 2026 以 Microsoft Scout 之名发布，是微软首个「Autopilot」类智能体，经 Frontier 计划实验性提供；2026-09-25 微软博客称其为 Autopilot（formerly Scout），同月底扩大私有预览 |
| 最后收集日期 | 2026-12-06（10:16 轮次：本轮无新收；原文更新 0 处；Learn 两套文档集 25 页 updated_at 全部无变化，toc 无新增页面；Copilot Credits Guide 12 月版 PDF 与上轮逐字节相同（ModDate 仍为 2026-12-01 23:51:53 UTC）；产品页仅抽取差异（ratio 0.92，均为 Ignite 横幅、图片地址形式与页脚社交链接，dateModified 仍为 2026-11-17）；「Microsoft 365 Resources for Agents」updated_at 仍为 12-04T18:33:00Z；Inside Track 12-03 后无新文；Copilot 博客最新仍为 11-17 Ignite 主稿；Tech Community Copilot 博客最新仍为 12-01 独立购买短讯（第八轮已判不收）；十二月「What's New in Microsoft Copilot」汇总截至本轮未发布；MC1479277/MC1546354/MC1557730 存档文本与上轮一致、无新版；MC1557732/MC1560954 在 mc.merill.net 与 ChangePilot 新域仍 404；dsebastien 综述页 modified_time 仍 2026-11-27；Kesslernity dateModified 仍 11-18，PlatformForge 仍 11-21；见「第十四轮判断记录」）；2026-12-05（22:16 轮次：本轮无新收；原文更新 0 处；Learn 两套文档集 25 页 updated_at 全部无变化；Copilot Credits Guide 12 月版 PDF 内容无变化（ModDate 仍为 2026-12-01 23:51:53 UTC）；产品页 dateModified 仍为 2026-11-17；十二月「What's New in Microsoft Copilot」汇总截至本轮未发布；MC1479277/MC1546354/MC1557730 与 10:16 轮次副本逐字一致；MC1557732/MC1560954 仍 404）；2026-12-05（10:16 轮次：本轮无新资料；原文更新 0 处——Learn 两套文档集 25 页 updated_at 全部无变化，toc 无新增页面；Copilot Credits Guide 12 月版 PDF 内容无变化（归一化比对 ratio 0.972，仅页眉页脚与图片占位抽取差异；ModDate 仍为 2026-12-01 23:51:53 UTC）；产品页仅抽取差异（ratio 0.932，均为 META 头、桌面/移动重复块、图片地址形式与页脚社交链接，dateModified 仍为 2026-11-17）；「Microsoft 365 Resources for Agents」updated_at 仍为 12-04T18:33:00Z；Inside Track 12-03 后无新文；Copilot 博客最新仍为 11-17 Ignite 主稿；Tech Community Copilot 博客最新仍为 12-01 独立购买短讯；十二月「What's New in Microsoft Copilot」汇总截至本轮未发布；MC1479277 仍 11-09 第 4 版，MC1546354 仍 11-09 版（存档原文已含 12 月中旬自定义 URL 细节，无需更新），MC1557730 仍 11-17 版；MC1557732/MC1560954 在 mc.merill.net 与 ChangePilot 新域仍 404；dsebastien 综述页 modified_time 仍 2026-11-27；Kesslernity dateModified 仍 11-18，PlatformForge 仍 11-21；Ars Technica Ignite 报道已于 12-02 轮次收过（media/2026-11-18-copilot-new-os-for-work），industry 遗留项就此了结；见「第十三轮判断记录」）；2026-12-04（22:16 轮次：本轮无新资料；原文更新 0 处——Learn 两套文档集 25 页 updated_at 全部无变化，toc 无新增页面；Copilot Credits Guide 12 月版 PDF 内容无变化（Autopilot 一节归一化比对 ratio 0.997，仅项目符号抽取差异）；产品页仅抽取差异；「Microsoft 365 Resources for Agents」updated_at 变为 12-04T18:33:00Z，但 Autopilot 列 11-30 不变，仅销售开发与服务智能体两列 12-03→12-07，按先例不更新页面；Inside Track 12-03 后无新文；Copilot 博客最新仍为 11-17 Ignite 主稿；Tech Community Copilot 博客最新仍为 12-01 独立购买短讯；十二月「What's New in Microsoft Copilot」汇总截至本轮未发布；MC1479277 仍 11-09 第 4 版，MC1546354 仍 11-09 版，MC1557730 仍 11-17 版；MC1557732/MC1560954 在 mc.merill.net 与 ChangePilot 新域仍 404；dsebastien 综述页 modified_time 仍 2026-11-27；Kesslernity dateModified 仍 11-18，PlatformForge 仍 11-21；见「第十二轮判断记录」）；2026-12-04（10:16 轮次：无新收；原文更新 2 处——Copilot Credits Guide 12 月版（PDF 形式发布，网页版 404；Autopilot 一节删除月度用量估算表、MXC 改称 Microsoft Execution Containers、100 credits/智能体/月与 $0.01/credit 不变）、Holger Imbery 个人博客版（12 月修订扩充版，同标题同作者，新增 admin 文档细节、风险表、审计拆分、预算要素与离职交接细节）；Learn 两套文档集 25 页 updated_at 无变化，Inside Track、Tech Community、Copilot 博客、消息中心、产品页、Resources for Agents、dsebastien 综述页、Kesslernity 与 PlatformForge 均无实质更新；MC1557732/MC1560954 仍 404；见「第十一轮判断记录」）；2026-12-03（22:16 轮次：新收官方 3 篇 ★ 3 篇——Inside Track Desmond Lam 五条建议（12-03，★）、Ignite BRK202 专场文字稿（11-17，★）、Ignite BRK212 安全专场文字稿（11-18，★）；活页均无实质更新（Learn 两套文档集 25 页 updated_at 无变化；Credits Guide 定价数字不变；产品页、Resources for Agents、dsebastien 综述页、Kesslernity 与 PlatformForge 两篇社区页正文均无变化）；MC1557732/MC1560954 在 mc.merill.net 与 ChangePilot 仍 404；见「第十轮判断记录」）；2026-12-03（10:16 轮次：新收官方 1 篇——Learn 新文档「Autopilot known issues and limitations」（12-03，★，首次官方集中披露已知问题与限制）；原文更新 1 处——get-started 新增 OneDrive 创建前置要求，已按原文更新规则覆盖 original.md、旧译文已删、translation 改回待翻译；MC1557732/MC1560954 在 mc.merill.net 与 ChangePilot 均无存档，本轮不收；见「第九轮判断记录」）；2026-12-02（22:16 轮次：本轮无新资料；TechTimes 2026-09-28 OpenClaw CVE 文（窗口外）是否补收仍待 Sky 决定，研究员建议不收）；2026-12-02（10:16 轮次：新收媒体 1 篇——Ars Technica Ignite 报道（11-18）；12-01 轮次因原站屏蔽判不收，本轮确认原文已可直接取文，重新判断后收：纳德拉原话、Althoff 引语与护栏有效性质疑为已收官方资料没有的新信息；译文由翻译轮次同步写好，随本页一并提交）；2026-12-01（22:16 轮次：无新收；原文更新 1 处——Learn「Microsoft 365 Resources for Agents」updated_at 变为 12-01，Autopilot 公开预览日期 11-24→11-30、另两列 12-01→12-03，脚注 3 与数处措辞改动，已按原文更新规则覆盖 original.md、旧译文已删、translation 改回待翻译；Copilot Credits Guide 定价数字不变；产品页无实质变化；Learn 两套文档集 24 页 updated_at 全部无变化，toc 无新增页面；dsebastien 综述页 modified_time 仍 2026-11-27；MC1479277 仍 11-09 第 4 版，MC1546354、MC1557730 无新版；十一月「What's New in Microsoft Copilot」汇总已发布（11-30），全文 0 处出现 Autopilot，不收；12-01 Tech Community「无需 Microsoft 365 订阅即可购买 Copilot」短讯中 Autopilot 仅在清单中提及一次、无 Autopilot 专属信息，不收；见「第八轮判断记录」）；2026-12-01（10:16 轮次：无新资料；Copilot Credits Guide 定价数字不变；产品页无实质变化；Learn 两套文档集 25 页 updated_at 全部无变化；dsebastien 综述页 modified_time 仍 2026-11-27；MC1479277 仍 11-09 第 4 版；十一月「What's New in Microsoft Copilot」汇总已发布（11-24），全文 0 处出现 Autopilot，不收；「Microsoft 365 Resources for Agents」仅三处措辞改动，按先例不更新；Ars Technica Ignite 报道原文取文被屏蔽，转载交叉核对无超出已收官方资料的新事实，不收）；2026-11-30（22:16 轮次：新收社区 2 篇——PlatformForge 11-21 审批机制分析（作者 Sebastian Sochacki）、Kesslernity 11-18 Scout 部署治理指南（原标题为 Autopilot, previously called Scout）；官方无更新（Learn 各页 updated_at 未变；「Microsoft 365 Resources for Agents」11-25 仅措辞微调，不更新）；Tech Community 11 月汇总全文无 Autopilot）；2026-11-30（10:16 轮次：新收社区 2 篇——CIAOPS 启用指南（11-24）与 Maxime Hiez 预览分析（11-21），均为窗口外回填；Copilot Credits Guide、产品页、Learn 两套文档集、dsebastien 综述页均无实质更新；MC1479277/1546354/1557730 无新版；十一月「What's New in Microsoft Copilot」汇总仍未发布；见「第七轮判断记录」）；2026-11-29（22:16 轮次：无新收；dsebastien 综述页原文更新（导言补全，11-27 修改），其余正文与 11-10 存档一致，已按原文更新规则覆盖 original.md、译文改回待翻译；Copilot Credits Guide 活页无实质更新；Learn 两套文档集 25 页 updated_at 均无变化，toc 无新增页面；产品页无实质变化；MC1479277/1546354/1557730 无新版；十一月「What's New in Microsoft Copilot」汇总仍未发布；见「第六轮判断记录」）；2026-11-29（新收 1 篇——Holger Imbery Medium 治理分析（11-26）；Copilot Credits Guide 活页无实质更新；Learn 两套文档集 updated_at 无变化；MC1479277/1546354/1557730 无新版；MC1479273 存档直链同轮补收（ChangePilot 存档可读，见「第五轮判断记录」）；十一月「What's New in Microsoft Copilot」汇总未见发布；见「第五轮判断记录」）；2026-11-28（22:16 轮次：补收 7 篇 ★ 3 篇——Copilot Credits Guide 定价披露（★，11 月版，页面未标日期、按收集日期记）、Inside Track 内部推广（11-19，★）、Learn M365 Resources for Agents（11-17）、Mechanics 实机演示文字稿（11-20，★，字幕整理）、WindowsForum Frontier 综述（11-17）、CuttingEdge DevOps 启用前核查（11-18）、empowering.cloud 新 Copilot 详解（09-27，作者实为 Tom Arbuthnot）；MC1479273 存档直链仍未找到，本轮不收；见「第四轮判断记录」）；2026-11-28（10:16 轮次：无新资料；Learn 文档集各页 updated_at 仍为 11-24/11-17/11-20，Ignite 相关媒体稿均为 11-17 公告的复述，未见新 MC 公告）；2026-11-28（美东；Ignite 后增量：官方 17 篇——新 Autopilot Learn 文档集 12 篇、MC1557730、Tech Community Shahine 博文、Copilot 博客 Ignite 主稿、Book of News、产品页；媒体 3 篇，industry 1 篇；见「第三轮判断记录」；Scout 文档集与 MC1479277、MC1546354 无变化）；2026-11-14（按 analyze/progress.md 的资料缺口补收：官方 4 篇、媒体 2 篇，见「第二轮判断记录」；Ignite 11-17 至 20 尚未举行）；2026-11-10（增量复查：无新资料；Ignite 2026-11-17 至 20 举行，下一轮重点看 Autopilot 公告）；2026-11-10（美东；第一轮：官方 17 篇、媒体 6 篇、社区 4 篇；Learn 文档 12 篇全收，旧笔记 learning-ai-agent 的 copilot-autopilot 引用来源已逐条对照） |

## 背景

- 面向 Microsoft 365 企业用户的常驻个人智能体，运行在企业租户内，由 IT 管理；没有面向消费者的版本。
- 基于开源的 OpenClaw，上下文来自 Work IQ（后称 Microsoft IQ）；覆盖 Teams、Outlook、OneDrive、SharePoint，桌面应用（Windows、macOS）可访问浏览器、本地文件与 MCP 服务器。
- 每个智能体有独立的 Entra 身份；凭证按任务限定并在日志中脱敏；敏感操作可要求人工签核；Purview 敏感度标签与数据防泄漏在发送或写入前生效。
- 开通条件：加入 Frontier、配置 Intune 策略、签署 opt-in 声明，有 GitHub Copilot 许可证的用户才能安装。按用量计费（usage-based billing），具体价格未公布（2026-11-06）。

## 收录范围

- 收：Autopilot / Scout 的官方博客、Microsoft Learn 文档、Microsoft 365 消息中心公告（如 MC1332811）、Tech Community 官方帖，以及专门写它的报道和实测。
- 2026-09-25 的博客同时介绍新版 Copilot 的 Home、Code 等功能，收录时按全文存档，摘要只写 Autopilot 相关部分。
- 只讲 Microsoft 365 Copilot、Copilot Cowork 等其他功能、未涉及 Autopilot 的资料不收。
- **Windows Autopilot**（设备部署服务）与本产品无关，一律不收。

## 官方渠道

| 渠道 | 地址 | 内容 | 抓取方法 |
| --- | --- | --- | --- |
| Microsoft Copilot 博客 | `microsoft.com/en-us/copilot/blog/2026/06/02/introducing-microsoft-scout-your-always-on-personal-agent/` | 发布文章，页顶有改名横幅 | curl 加浏览器标识可直接下载；`microsoft-365/blog/2026/06/02/introducing-microsoft-scout/` 重定向到此（记 altUrls）。博客图片对 curl 返回 403，要带浏览器标识单独下载；题图是约 1 MB 的动图，改为链接 |
| The Official Microsoft Blog | `blogs.microsoft.com/blog/2026/09/25/introducing-the-new-copilot-with-home-code-and-autopilot/` | 改名后的介绍与私有预览扩大 | 直接下载；`extract.py` 把内嵌视频抽成「YouTube Video」，按 HTML 中 `youtube-nocookie.com/embed/<id>` 的顺序换成占位行。微软亚洲新闻中心 2026-09-29 的简体中文版是同文译本，记 altUrls |
| Microsoft Learn | `learn.microsoft.com/en-us/microsoft-scout/`（目录见 `toc.json`） | 产品文档，12 篇（另有一个只有链接的首页，不收） | 直接下载；`extract.py <html> main`，从 `# 标题` 起到 `## Feedback` 前止。日期取 `updated_at`（页面显示的 Last updated），`ms.date` 写进 dateNote。源仓库 `MicrosoftDocs/microsoft-scout-pr` 是私有仓库，读不到。增量收集时比对 toc.json 与各页 `updated_at`，有更新按「原文更新」覆盖 |
| Microsoft Learn（Autopilot） | `learn.microsoft.com/en-us/copilot/autopilot/`（目录见 `toc.json`；2026-11-17 前后出现） | 云端 Autopilot（Frontier）文档，12 篇：overview、get-started、using、edge、memory、plugins、approval、scenarios、faq、requirements、admin-configure、microsoft-autopilot-application-card（首页只有链接，不收） | 同 Scout 文档集：直接下载，`extract.py <html> main`，从 `# 标题` 起到 `## Feedback` 前止；站内链接是相对文件名（如 `](overview)`）和 `/en-us/...`，都要改成绝对地址；图片在 `media/` 下，先补成绝对地址再 `localize_images.py`。日期取 `updated_at`，增量收集时比对各页 `updated_at`（2026-11-28 时 overview、using、approval、faq 已更新到 11-24） |
| Microsoft Copilot 博客（Ignite） | `microsoft.com/en-us/copilot/blog/2026/11/17/copilot-at-microsoft-ignite-…`（aka.ms/MicrosoftIgnite26Blog） | Ignite 主稿（Jared Spataro） | 直接下载；正文图片对 curl 默认请求返回 403，带浏览器标识和 Referer 单独下载 |
| Ignite Book of News | `news.microsoft.com/events/ignite/2026/book-of-news/` | 官方新闻汇编，约 2 万词，Autopilot 只占少数条目 | 直接下载，`extract.py auto`，从「## Introduction」起存全文 |
| 产品页 | `microsoft.com/en-us/copilot/features/autopilot` | 卖点、FAQ（计费、Chat/Cowork/Autopilot 分工） | 直接下载；首屏桌面版与移动版重复，删去一份；图片是 Scene7 的 AVIF，过大的加 `?wid=1000&fmt=jpg&qlt=85` 取 JPEG。不标日期，取收集日期；以后比对内容变化按「原文更新」覆盖 |
| Microsoft 365 消息中心 | MC1332811「Introducing Microsoft Scout, an always-on personal agent」 | 管理员公告 | 需要登录；已依据 `mc.merill.net/message/MC1332811` 收为「转载全文」（handsontek 返回 Cloudflare 验证页）。该公告 2026-10-30 过期。以后的新 MC 公告同样到 mc.merill.net 按编号查 |
| Tech Community | `techcommunity.microsoft.com/blog/microsoft-copilot-blog/`（Microsoft Copilot Blog） | 官方博文：定价模型（09-25，aka.ms/Sept25/EvolvingModel 指向这里）、每月「What's New in Microsoft Copilot」汇总（10 月版有 Autopilot 一段，称云端、自有邮箱与远程计算机、11 月进 Frontier） | curl 加浏览器标识直接下载（HEAD 请求返回 400，GET 正常）；`extract.py <html> auto`，正文从日期行之后起，到「Updated <日期>」「Version」行前止；日期取 JSON-LD `datePublished`，`article:modified_time` 记 updatedAt。月度汇总每月看一次 |
| Microsoft 365 消息中心（Autopilot） | MC1479277「New ways to work across Microsoft Copilot and Microsoft 365」（09-25 发布，11-09 第 4 版）、MC1546354（11-09，UBB 体验默认可见、访问请求设置） | Autopilot 的 UBB 前提（Microsoft 365 Copilot 许可证 + 支出策略），称上线时间与管理控制「available 时更新」 | 同 MC1332811，从 mc.merill.net 取；页面有版本历史，增量收集时看 Last Updated 是否变化，有变化按「原文更新」覆盖。页内的 `](/message/…)` 是站内相对链接，存档后要改成 `https://mc.merill.net/message/…`，否则在本站成死链。aguidetocloud.com 的月度汇总会列出相关 MC 编号，可作线索（本身不收） |
| Build 2026 | `news.microsoft.com/build-2026-live-blog/` | 发布现场 | 有一条 Scout 条目（已收）。条目页直接访问返回 404，正文在直播页 HTML 内嵌的 WordPress 条目 JSON 里（按 `link` 定位，`content.rendered`） |
| Command Line | `commandline.microsoft.com` | 微软官方的人物与工程故事博客 | 直接下载；Project Lobster 一文已收（aka.ms/ProjectLobster-Blog） |
| Microsoft Ignite 专场 | `ignite.microsoft.com/en-US/sessions/<CODE>`（如 BRK202、BRK212） | 专场视频与官方文字稿 | 专场页 HTML 内嵌 `captionFileLink`（`medius.microsoft.com/video/asset/Transcript/<id>`），下载 DOCX 文字稿后转文本（word/document.xml 按段落抽取），`fidelity` 用「字幕整理」，视频以占位行链接专场页；专场日期取页内 `startDateTime` 换算美东日期记入 `dateNote`。专场页本身只有 AI 生成的带时间戳摘要，不是文字稿。2026-12-03 轮次新发现渠道，此前轮次未查 |
| Inside Track 清单 | `microsoft.com/insidetrack/blog/wp-json/wp/v2/posts?per_page=10&orderby=date&order=desc&_fields=date,link,title,slug` | 近期文章清单（含日期与链接） | WordPress REST API，可直接列出最新文章；2026-12-03 轮次由此找到 Desmond Lam 一文 |

## 媒体与社区检索

- 英文检索词：`Microsoft Autopilot agent`、`Microsoft Scout agent`、`Microsoft 365 Autopilot always-on agent`、`Scout OpenClaw Microsoft`
- 中文检索词：`微软 Scout 智能体`、`微软 Autopilot 智能体`、`Microsoft Scout 个人智能体`
- 「Autopilot」「Scout」都是常见词，检索时要带 Microsoft 和 agent，并排除 Windows Autopilot。
- 检索结果中有大量咨询公司与合作伙伴博客（bismart、powerapps911、innfactory、digitalapplied、robquickenden 等），第一轮逐个判断，只转述官方内容的不收。

## 第一轮判断记录（2026-11-10）

- 已收媒体：GeekWire（Mary Jo Foley，2026-05-04，发布前的 ClawPilot 报道）、Computerworld（Forrester 分析师评论）、Semafor（Shahine 采访，预览期计费）、TechRadar Pro（Nadella 主题演讲引语）、TestingCatalog（桌面客户端界面观察）、The Neuron（Shahine 采访与演示）。
- 已收社区：copilotatwork（Danny de Vries，上手使用）、OpenClaw 博客（微软上游贡献清单）、CIAOPS（模型调用经 GitHub Copilot 的数据边界分析）、dsebastien（时间线与参考来源汇总）。
- 放弃（只复述公告或文档、无新信息）：Decrypt、Help Net Security、The Register、PCWorld、Neowin、Gigazine、Office Watch、Redmond Magazine（9-25 改名稿）、IT之家（转述 TestingCatalog，经凤凰网转载）、The New Stack（6-07 评论，无一手来源；原站 403，Wayback 快照 20260608170812 可读）、Futurum、aicybr（SEO）、hubsite365（Shane Young 视频的 AI 摘要；原视频无文字稿）。
- 未收、可再看：Shane Young 的 YouTube 上手视频（有字幕时可按「字幕整理」收）；cgtech-au 的个人体验文章（站点返回「Web App - Unavailable」，Wayback 无快照）；Omar Shahine 个人的 Lobster 项目站 lobster.shahine.com（家用 OpenClaw 智能体，是 Scout 的前身而非产品本身，暂不收）。

## 第二轮判断记录（2026-11-14，按资料缺口补收）

- Learn：toc.json 与 12 篇的 `updated_at` 均无变化；`learn.microsoft.com/en-us/microsoft-autopilot/`、`/copilot/autopilot/` 返回 404，尚无 Autopilot 文档集。
- 已收官方：Tech Community 定价模型博文（09-25）、十月新功能汇总（10-30，11-13 更新）、MC1479277、MC1546354。
- 已收媒体：Fortune（Sebastian Herrera，09-25，Annie Pearl 采访：模型来源、安全护栏、「更受限的测试阶段」、UBB 范围）；The Register（Brandon Vigliarolo，06-03）。**The Register 第一轮因「只复述公告」放弃，这轮改为收录**：dSebastien 综述转述的「提示注入防御不明确、微软未回应」「盯着你一举一动」出自此文，文中写明向微软询问安全细节未获回复，并指出 Scout 需 GitHub Copilot 订阅，分析一侧需要原文。
- 未收：Gizmodo 09-25「Microsoft thinks it's finally figured out Copilot this time」原站对 curl 只返回约 6 KB 的空页；Wayback 有快照 20260926122815，但本机权限检查拦下了用 Wayback 取文的命令，未取到。用户 2026-11-19 决定跳过，不再收（其内容只是对 Copilot 反复改名的怀疑，dSebastien 综述已转述）。
- 放弃：Fortune 10-28 财报稿（没有 Autopilot，只有 UBB 积分消耗客户增长 75% 一句，属 Copilot 整体）；The Register 10-07「let Copilot loose on your file system」（Windows Copilot，不涉及 Autopilot）；ITPro「expands autonomy of Copilot agents ahead of public preview」（2024-10-21 的旧文，与本产品无关）；mindstudio.ai、eesel.ai、usecarly、pasqualepillitteri、kascade、techjacksolutions 等（厂商或 SEO 博客，转述公告，mindstudio 的「hands-on use suggests」无任何实测细节）；aguidetocloud 11 月汇总（个人汇总、作者自称未测试，只用作 MC 编号线索）。

## 第三轮判断记录（2026-11-28，Ignite 后增量）

- Learn：旧的 Scout 文档集 12 篇 `updated_at` 无变化（仍是 08-21 / 06-18 / 09-01）；新出现 `copilot/autopilot/` 文档集，12 篇全收。
- 消息中心：新收 MC1557730（11-17，Frontier Public 分阶段推出，启用前 24 小时通知）；handsontek 的 `?p=26391` 记 altUrls。MC1479277 仍是 11-09 第 4 版，MC1546354 无版本变化。
- 已收官方：Tech Community「Autopilot: meet your trusted personal teammate」（Omar Shahine，页面显示 11-17，文末写 Published Nov 13）；Copilot 博客 Ignite 主稿（Spataro，11-17）；Book of News；产品页。十一月「What's New in Microsoft Copilot」汇总截至 11-28 未见发布。
- 已收媒体：TestingCatalog（11-17，含 Shahine 推文：团队「7 个月 11 天前」从零起步）、The Neuron（11-17，Corey Noles 现场稿，Autopilot 与 Today 的分工）、Redmondmag（11-20，Chris Paoli，转述 Adam Sheppard 的 Microsoft Mechanics 演示与管理中心新设置）。industry：UC Today（11-18，Rob Scott，Autopilot 与 dots、Claude Duet、Gemini Tasks、Grok Bot 比较）。
- 放弃：SiliconANGLE 11-18（Ignite 整体报道，Autopilot 一段转述 Spataro，内容已在官方主稿中）；UC Today 的 Day 2 与 Ignite 汇总两篇（Autopilot 只有一两句）；Geeky Gadgets、AI Weekly（转述 SiliconANGLE）、explainx、powerdrill、openaimaster（SEO 或转述）；witivio、2-data、orchestry、plainconcepts、powerplatformengineer（合作伙伴博客，转述 Book of News）；computing.co.uk（09-25 改名稿，直接下载只得到约 6 KB 空页）。
- 未收、可再看：Digital Trends 的 Ignite 报道（检索摘要提到 Copilot Credits 计费，未取文）。

## 第四轮判断记录（2026-11-28 22:16 轮次）

- Microsoft Mechanics 演示视频已收（2026-11-20，Adam Sheppard）：页面内含完整官方文字稿，按「字幕整理」收；文字稿中无 Concur 与 $15 迷你吧（可能只在视频画面中），摘要按文字稿改写；「最常用 AI 模型」亦不在文字稿中。
- 新增官方资料源：Copilot Credits Guide（microsoft.com/licensing/guidance/CopilotCreditsGuide，2026 年 11 月版，首次公布 Autopilot 定价，页面未标日期、按收集日期记）与 Learn「Microsoft 365 Resources for Agents」服务描述页（11-17，Autopilot 公开预览日期 2026-11-24）。
- Inside Track 11-19 文核查：「发起人列为其经理」「部署指南计划 2027 年初分享」两点不在原文中，出自 WindowsForum 11-19 更新的转述，已从 Inside Track 摘要删去、保留在 WindowsForum 摘要中并注明出处。
- empowering.cloud「The New Copilot Explained」（09-27）作者实为 Tom Arbuthnot（非检索摘要所称 Steve Goodman），正文无亲赴现场的第一人称表述；原站返回 403，取自 Wayback 快照 20260928035135。
- 漏收 MC：MC1479273「Looking ahead: Microsoft Scout desktop app」（09-25），存档站 mc.merill.net 无检索入口、未找到存档页直链，本轮不收；内容实质已由 empowering.cloud 与 aguilera.ch 两处二手来源交叉证实（Autopilot 9/30 扩大私测、目标年底前广泛可用；Scout 桌面应用同日进入维护模式），下轮再核存档直链。

## 第五轮判断记录（2026-11-29 10:16 轮次）

- 新收社区 1 篇：Holger Imbery Medium 治理分析（11-26，11-28 更新），首篇针对 Autopilot 治理模式的独立深度分析（具名经理职责、审批点、记忆退役、权限关系）；原站对直接下载返回 403 且 Wayback 无快照，正文依据浏览器渲染版整理；不标 ★（无一手实测、无新披露，不符合 ★ 标准）。
- 活页核查均无实质更新：Copilot Credits Guide（归一化比对仅免责声明措辞与图片地址形式差异，定价数字不变）、产品页（仅图片地址与首屏桌面/移动重复块的抽取差异）、Learn 两套文档集（autopilot 集仍为 11-17/11-20/11-24，Scout 集无变化）、Learn「Microsoft 365 Resources for Agents」（updated_at 仍为 11-17）、WindowsForum 综述（11-20 更新版已在上一轮收录，本轮比对无新增内容）。
- 消息中心：MC1479277 仍为 11-09 第 4 版，MC1546354 仍为 11-09 版，MC1557730 仍为 11-17 版；MC1479273 在 mc.merill.net 仍返回 404，存档直链仍未找到。
- Copilot 博客 11-16「What AI at work really costs」与 11-05 Claude 模型进欧盟数据边界两篇正文均未提 Autopilot（仅站内导航与 Ignite 主稿推广中出现），不收；十一月「What's New in Microsoft Copilot」官方汇总截至本轮未见发布，下轮再看。
- 放弃（只复述 Ignite 公告、无新信息）：Digital Trends（第三轮遗留，今核查：Autopilot 一段转述官方主稿，且称「尚未公布最终定价」，已过时）、The Neuron 11-17 现场稿已收；pivotnews.ai（转述 The Neuron 的 AI 新闻站）、aiparabellum、saassentinel、dev.to、sherweb、plainconcepts、arvato-systems、mk.co.kr、163.com 智东西 Ignite 综述（Autopilot 一段为转述，主篇讲模型）、geeky-gadgets 11 月新功能稿（SEO 式转述，Autopilot 非主角）、aguidetocloud 11 月汇总（个人月度汇总，只作 MC 编号线索；其中 MC1535647、MC1511052 与 Autopilot 无关）、explainx（SEO，已在第三轮放弃）、trari.com（Mechanics 视频的 AI 流量点评站）、Rec Int 社交媒体短视频（单条传言式内容）。
- 重复不收：officegarageitpro.medium.com 的 Mechanics 演示文字稿转载（与已收 11-20 官方 Mechanics 演示同一文字稿，章节一致）。
- 窗口外漏收、可回填：TestingCatalog 9-25「Microsoft brings Home, Code and Autopilot to Copilot」（一手报道，Ignite 前 9-25 发布），不在本轮窗口内，未收，记此备查。
- 未收、可再看：vibes.jukkan.com「Mapping the Autopilots」（无日期、无署名，内容停留在 6 月口径：称 Scout 桌面应用、GA 目标 10 月、价格未公布，已过时）；theclarity.today 9-25 综述（AI 内容站的评分式改写）。
- 同轮补收 MC1479273「Looking ahead: Microsoft Scout desktop app」（09-25）：存档直链 https://portal.changepilot.cloud/MC1479273 可读（mc.merill.net 同编号仍 404）；官方消息中心原地址取自存档页内的「Open in the Microsoft 365 admin center」链接。原文按转载全文存档，存档站自带的 ChangePilot 摘要与影响解读未存入原文。内容与第四轮的二手交叉证实一致（Autopilot 9/30 扩大私测、目标年底前广泛可用；Scout 桌面应用同日进入维护模式）。不标 ★：无超出已收 9-25 官方博客的新披露，属可用性时间表确认，非正式版或大规模放量。

## 已知问题

- 改名：2026-06 的资料称 Scout，2026-09 起称 Autopilot。资料页标题按原文，摘要中注明是同一产品。
- 2026-11-17 前后 Learn 出现 Autopilot 文档集（`copilot/autopilot/`），云端形态、Edge 浏览器、记忆、审批卡、管理员配置都有专页；旧 Scout 文档集仍在线、未更新，两套并存。
- 截至 2026-11-10，Learn 文档与 MC 公告仍用 Scout 之名、仍描述桌面应用；9-25 起的 Autopilot 是云端托管，文档尚未跟上。增量收集时留意 Learn 是否出现 Autopilot 文档集或改名。截至 2026-11-14 仍是如此；更名后对 Autopilot 形态最具体的官方描述在 Tech Community 十月汇总（自有账号、邮箱、远程计算机），开通前提在 MC1479277（Microsoft 365 Copilot 许可证加支出策略，不再提 GitHub Copilot）。
- Autopilot 的 Frontier 上线时间，十月汇总写 11 月，MC1479277（11-09 版）仍写「available 时更新」，两处不一致，原文如此。
- 行业综合中有两篇比较涉及本产品（ithome 五款主动型 Agent、ai-agents-compared-small-business），已在 `products` 补上 `microsoft-autopilot`。

## 命名约定

- 目录名用 `microsoft-autopilot`，不用 `autopilot`，避免与 Windows Autopilot 混淆。

## 第六轮判断记录（2026-11-29 22:16 轮次）

- 原文更新：dsebastien 综述页（2026-11-04）页面修改时间为 2026-11-27；除导言外正文与 11-10 存档一致。11-10 存档的导言只存到「In short」摘要框的截断版（站内模板如此，原文断在 "runs recurring work and"），现按当前页面补全导言首段并补入其后三段（Scout 更名经过、OpenClaw 看点、适用对象），链接的 `?ref=` 跟踪参数已去掉；已按原文更新规则覆盖 original.md，旧译文保留、translation 改回待翻译，收录说明加粗注明导言待补译，updatedAt 记 2026-11-27。
- 活页核查均无实质更新：Copilot Credits Guide（归一化比对仅页眉页脚免责声明与标题层级、图片地址形式差异，定价数字不变）、产品页（仅顶部 Ignite 横幅、页脚社交链接与标题层级抽取差异）、Learn 两套文档集 25 页 updated_at 全部无变化（autopilot 集仍为 11-17/11-20/11-24，Scout 集无变化），toc.json 两套均无新增页面。
- 消息中心：MC1479277 仍为 11-09 第 4 版，MC1546354 仍为 11-09 版，MC1557730 仍为 11-17 版。
- Tech Community 博客列表核查：最新一篇仍为 11-20「GPT-6.2 Sol 与 Astra 上线」，其后无新博文；十一月「What's New in Microsoft Copilot」官方汇总截至本轮仍未发布，下轮再看。
- 放弃（只讲 Copilot 通用功能、未提及 Autopilot）：Tech Community「The End of Starting Over: Work IQ 记忆与上下文」（11-18，记忆跨应用、记忆引用、MCP 记忆工具均为 Copilot 通用功能）、「Copilot that understands your organization: people and org context in Work IQ」（11-16，面向 Copilot 与 Cowork）、「Plugins at Microsoft Ignite 2026」（11-12，插件生态与 Ignite 会议指南）；「Available today: GPT-6.2 Sol and Astra」（11-20，模型新闻，非 Autopilot 相关）；Frontier 功能页（microsoft.com/en-us/copilot/resources/frontier-features）的 Autopilot 一节只有三句、复述 11-17 Ignite 推出信息，无新披露。
- 放弃（转述 Ignite 公告、无新信息，或窗口外/过时）：explainx Autopilot 详解（SEO，第三轮已放弃）、geeky-gadgets Ignite 综述（SEO 式转述）、itdaily Ignite 报道（转述官方主稿）、msftunboxed Build 旧稿（6 月口径，称桌面应用与 GitHub Copilot 许可证，已过时）、bismart 合作伙伴博客（6 月口径转述）、st-hakky 手册页（6 月口径）、VentureBeat 9-25 报道（窗口外；复述 9-25 官方博客）、微软亚洲新闻中心 9-29 简体中文版（已收 9-25 官方博客的 altUrls，同文译本）。
- 重复不收：windowsforum 452839（与已收 11-17 WindowsForum 综述同一篇）、redmondmag 11-20（第三轮已收）、The Register 6-03（第二轮已收）。
- 窗口外漏收、仍备查：TestingCatalog 9-25「Microsoft brings Home, Code and Autopilot to Copilot」（第五轮已记；9-25 公告已有官方博客与多篇媒体覆盖，本轮仍未收）。

## 第七轮判断记录（2026-11-30 10:16 轮次）

- 新收社区 2 篇（均为窗口外回填：检索窗口自 11-26 起，两篇分别发表于 11-24 与 11-21，前两轮漏收）：CIAOPS「How to Enable Copilot Autopilot in Your Tenant, Step by Step」（11-24，作者 directorcia，10 月 27 日解析文的续篇，逐条对照 11-24 查阅的 Learn 文档写成；新披露：模型为 GPT-6.1 Sol、关闭 OpenAI 后回退 GPT-5.6 Sol，每人限建一个 Autopilot，置备 10–30 分钟，停用约一小时才生效、额度用完无提示停机）；Maxime Hiez「Copilot Autopilot in preview and Workspaces in Frontier」（11-21，治理缺口清单：eDiscovery/保留/法律保留缺失、记忆无法关闭且管理员只能导出不能删除、无自动复核设置、面向全部用户的条件访问策略不覆盖智能体用户；指出博客/Book of News 与 Learn 在 Teams 群聊提及场景上的分歧；后半篇讲 Workspaces，摘要只写 Autopilot 部分）。
- 活页核查均无实质更新：Copilot Credits Guide（归一化比对仅页眉页脚免责声明差异，定价数字不变）、产品页（仅 Ignite 横幅、移动版首屏图地址形式与页脚社交链接等抽取差异）、Learn 两套文档集 24 页 updated_at 全部无变化（autopilot 集仍为 11-17/11-20/11-24，Scout 集无变化），toc.json 两套均无新增页面；dsebastien 综述页 modified_time 仍为 11-27，除 `?ref=` 跟踪参数与「In short」摘要框重复、文末 Related 区块等模板差异外正文无变化。
- 消息中心：MC1479277 仍为 11-09 第 4 版，MC1546354 仍为 11-09 版，MC1557730 仍为 11-17 版。
- Tech Community Copilot 博客列表最新一篇仍为 11-20「GPT-6.2 Sol 与 Astra 上线」，其后无新博文；十一月「What's New in Microsoft Copilot」官方汇总截至本轮仍未发布（Kesslernity Copilot Weekly W48 亦确认窗口内无十一月汇总），下轮再看。
- 放弃（只复述 Ignite 公告、无新信息，或 Autopilot 非主角）：WindowsLatest 11-29 Nadella「slop」随笔评论（主篇讲 Nadella 三年言论演变，Autopilot 一节复述 9-25 博客与 FAQ）；dev.to Paul Lovelace Ignite 综述；163.com 智东西 Ignite 综述（第五轮已放弃）；sherweb 与 community.connection Ignite 合作伙伴综述；geeky-gadgets 11 月新功能稿（SEO 式转述，Autopilot 非主角）；explainx、powerdrill、aiweekly、aiparabellum（SEO/AI 内容站转述，第三、五轮已放弃同类）；freakyjolly 11 月 Copilot 更新（Autopilot 一段转述）；2tolead Autopilot 详解（合作伙伴博客，6-03 发布、11-13 修改，仍是 Ignite 前口径）；omidsaffari、ai-news.cz（SEO/聚合转述）；aguidetocloud 11 月汇总（个人月度汇总，只作 MC 编号线索；研究截止 11-11，Ignite 前）。
- 放弃（研究综述/评论，无实测、无新披露）：Dirty Static 11-18「Copilot Autopilot: Always On Personal Agent」（自述 research review、无实测；所引 Sebastian 晨间简报、40 封回复草稿等细节出自已收的 Shahine 官方博文，其余为编辑判断）。
- 放弃（无法证实的所谓实测）：RemoteWorkSaaS「Microsoft Autopilot Review 2026」（netlify 免费托管博客，无署名，发布于 11-11，却称用两周时间在租户中实测——早于 11-17 Frontier 推出；所称关键词/正则频道监控、私人摘要等能力不在微软文档中，无租户证据，疑似 AI 生成）。
- 放弃（无一手信息）：Tech Community 讨论帖 4575924（用户 johnnaguib 提问，回复为通用概括且自注「未经独立核实」）。
- 未收、可再看：无。窗口外漏收、仍备查：TestingCatalog 9-25（见第六轮）。
- 新线索（非 Autopilot，不收）：Hiez 文中提到 MC1559638、MC1559632（11-18，Workspaces 活动 feed 等），属 Workspaces，非 Autopilot。
- 环境注意：本轮 /tmp 已满（并行收集员的 venv 各占约 40M），diff 脚本改写到 `~/workspace/tmp-work/` 执行；Tech Community 博客列表页对 browser.open 返回 404，改以检索核对最新博文。

## 第九轮判断记录（2026-12-03 10:16 轮次）

- 新收官方 1 篇 ★：Learn 新文档「Autopilot known issues and limitations」（updated_at 2026-12-03，与 get-started 同日更新；toc.json 新增 `known-issues` 节点，Autopilot 文档集现为 13 篇）。首次官方集中披露已知问题与限制：租户启用判定方法（admin center 两处检查 + MC1557732，Phase 4 租户对应 MC1560954）、用户端提示与常见故障处理、七项当前限制（群组场景未完全支持、仅美国/针对英语优化、无法访问本地文件夹、无模型选择器、记忆无法关闭、eDiscovery/保留/legal hold 尚不覆盖 Autopilot 对话、额度用完无应用内提示）。其中合规缺口（eDiscovery 等）此前只见于 Hiez 11-21 社区分析，现由官方确认。标 ★：官方对产品机制与治理限制的实质披露。
- 原文更新 1 处：Learn get-started（Autopilot 文档集）updated_at 由 11-17 变为 2026-12-03T07:05:00Z，唯一实质改动是 Prerequisites 新增一条「OneDrive creation is required for the Autopilot agent identity.」；已按原文更新规则覆盖 original.md，旧译文已删，translation 改回待翻译，摘要按新版改，updatedAt 与 collectedAt 更新为 2026-12-03。
- 活页核查均无实质更新：Copilot Credits Guide（Autopilot 一节逐行比对无差异，全部定价数字一致）、产品页（仅图片地址与抽取差异，正文无变化）、Learn 两套文档集其余 23 页 updated_at 全部无变化（Scout 集三页实际地址为 use-microsoft-scout、microsoft-scout-responsible-ai-overview/faq，仍为 08-21），toc.json 两套除 Autopilot 集新增 known-issues 外无新增页面；Learn「Microsoft 365 Resources for Agents」updated_at 仍为 12-01；dsebastien 综述页 modified_time 仍为 2026-11-27。
- 消息中心：MC1479277 仍为 11-09 第 4 版，MC1546354 仍为 11-09 版，MC1557730 仍为 11-17 版；MC1557732「Enabling Autopilot in your tenant in Frontier」与 MC1560954（Phase 4）在 mc.merill.net 与 portal.changepilot.cloud 均返回 404，暂无存档可收，本轮不收，known-issues 页已记录两编号备查。
- 官方博客：Copilot 博客列表最新仍为 11-17 Ignite 主稿，无新文章；Tech Community Copilot 博客最新仍为 12-01「无需 Microsoft 365 订阅即可购买 Copilot」短讯（第八轮已判不收，Autopilot 仅清单提及一次）；十二月「What's New in Microsoft Copilot」汇总截至本轮未发布；「What's New in Copilot in SharePoint: December 2026」未提 Autopilot。
- 放弃（只复述 Ignite 公告、无新信息，或 Autopilot 非主角）：explainx Autopilot 详解（SEO，前几轮已放弃）；WindowsForum 452839（第三轮已收）、454552（第八轮已放弃）、CuttingEdge DevOps 启用前核查（第四轮已收）；Big Hat Group Copilot Weekly 11-30（周报，Autopilot 仅一句话带过）；TLDR、ondevice-tools、thebackroomtech（聚合/转载 Windows Latest 与官方说法，无一手信息）；phinit.de 11-19 Ignite 综述（德文管理员博客，Autopilot 一节转述官方材料；其中提到的 Learn 培训单元「Delegate Ongoing Work to Autopilot」疑为 get-started 内容的培训版，无新事实，不另收）；DOS Group 12 月更新（MSP 转述十一月汇总）；WindowsMode 12 月 Copilot 新功能盘点（讲 Home/Projects/Workspaces，未提 Autopilot）；maccus.fr（讲 Copilot 脱离 M365 订阅销售，Autopilot 非主角）；raresoft.cn Windows Latest「slop」随笔转载（第七轮已放弃同文）；ngenioussolutions、rpabotsworld、alphabold Ignite 综述（合作伙伴/SEO 博客，转述官方主稿）；AgentDrawer 目录页（产品目录条目，无新信息）。
- 放弃（Windows Autopilot，与本产品无关）：ongoingideas、pototajolabs、zakitpro 等 Windows Autopilot 设备部署文章一律不收。
- 窗口外漏收、仍备查：TestingCatalog 9-25「Microsoft brings Home, Code and Autopilot to Copilot」（第五轮已记；9-25 公告已有官方博客与多篇媒体覆盖，本轮仍未收）；TechTimes 2026-09-28 OpenClaw CVE 文是否补收仍待 Sky 决定。
- 候选产品注记（不建目录）：Directionally Local 于 12-01 发布开源终端编码智能体「Autopilot」（原 kimiflare，npm 包 autopilot-ai），与 Microsoft Autopilot 同名但无关；属编码智能体而非 Personal Agent，列入报告候选，等 Sky 决定。

## 第八轮判断记录（2026-12-01 22:16 轮次）

- 原文更新 1 处：Learn「Microsoft 365 Resources for Agents」updated_at 由 11-17 变为 2026-12-01T21:35:00Z。实质改动：公开预览可用性日期推迟——Autopilot 11-24→11-30，Sales Development Agent/Service Agent 与 Copilot Studio 两列 12-01→12-03；脚注 3 由「Availability is in Frontier Public」改为「Availability is for Frontier customers only」；「Public Preview requires enrollment」改为「Public Preview customers must be enrolled」；「Microsoft local containers（MXC）」改为「Microsoft Execution Containers（MXC）」；「Agent 365 Dynamic Agent Risk」改为「Dynamic Agent Risk」。已按原文更新规则覆盖 original.md，旧译文已删，translation 改回待翻译，摘要按新版改，updatedAt 与 collectedAt 更新为 2026-12-01；页脚显示的最后更新日期为 2026-11-25，与元数据 updated_at 不一致，dateNote 已注明以 updated_at 为准。不标 ★：日期推迟 6 天属小幅档期调整，非正式版或大规模放量。
- 活页核查均无实质更新：Copilot Credits Guide（归一化比对仅页眉免责声明与页脚差异，定价数字不变）、产品页（仅抽取差异：首屏与页脚社交链接）、Learn 两套文档集 24 页 updated_at 全部无变化（autopilot 集仍为 11-17/11-20/11-24，Scout 集仍为 08-21/06-18/09-01），toc.json 两套均无新增页面；dsebastien 综述页 modified_time 仍为 2026-11-27。
- 消息中心：MC1479277 仍为 11-09 第 4 版（4 个版本，最新 v4 为 11-09 23:03），MC1546354 仍为 11-09 版，MC1557730 仍为 11-17 版。
- 十一月「What's New in Microsoft Copilot」官方汇总已发布（Tech Community，datePublished 11-30，modified 11-24）：全文 0 处出现 Autopilot（原始 HTML 全文检索亦为 0 处），不收；同期 WindowsForum 与 WinCentral 的两篇转述亦只作线索核对，不收。
- 放弃（Copilot 通用功能、Autopilot 仅顺带提及）：Tech Community 12-01「无需 Microsoft 365 订阅即可购买 Copilot」短讯（Autopilot 只在「access to Copilot Cowork, Code, and Autopilot」清单中出现一次，无 Autopilot 专属信息；购买模式变化不改变 Autopilot 已收的准入要求——Microsoft 365 Copilot 许可 + Frontier + 支出策略；若微软后续明确独立购买用户的 Autopilot 准入，再看）；Holger Imbery Medium 12-01「New Models in Copilot」（GPT-6.2 Sol/Astra 在 Copilot/Cowork/Studio 的上线与治理，全文未提 Autopilot；模型资料按原则只收明确与 Personal Agent 相关的）；DOS Group 12 月更新（MSP 转述十一月汇总）；WindowsForum Clipchamp 12 月更新（Clipchamp，不涉及 Autopilot）；sundazegazette Office in Copilot 指南（Office in Copilot，不涉及 Autopilot）。
- 放弃（综合/评述、无一手实测、无超出已收资料的新事实）：WindowsForum 11-29「Always-On AI Agent Controls, Costs and Compliance Risks」（治理清单式综述；所引事实逐项已在已收资料中——审批模型与审批卡见 Learn approval/faq 文档，eDiscovery/保留/法律保留缺口与记忆不可关闭见 Hiez 11-21，模型 GPT-6.1 Sol/回退 GPT-5.6 Sol 与置备 10–30 分钟、停用约一小时、额度用完无提示停机见 CIAOPS 11-24，「optimized for English」与仅限美国客户见 Learn requirements 文档；Nadella「slop」随笔评论部分为编辑观点）；koltiv.com 12-01 Ignite 回顾（MSP 营销稿，Autopilot 仅一段且称「定价未定」，已过时）；schneider.im 11-25 更新（授权咨询商博客，转述 9-25 博客与 Learn 要求文档，加管理中心截图）；explainx Autopilot 详解（SEO，第三、五、六轮已放弃）；2tolead Autopilot 详解（合作伙伴博客，第七轮已放弃，仍为 Ignite 前口径）；Witivio 11 月更新（合作伙伴博客，Scout 桌面版实测为旧口径，称「许可前提与消费场景尚未公布」，已过时）。
- 放弃（无法证实的所谓实测）：RemoteWorkSaaS「Microsoft Autopilot Review 2026」（第七轮已放弃；本轮中文版同文转载亦不收——无署名 netlify 博客，称 11-11 发布却称用两周在租户中实测，早于 11-17 Frontier 推出；所称关键词/正则频道监控等能力不在微软文档中）。
- 重复不收：PlatformForge 11-21 审批机制分析（11-28 22:16 轮已收）、Inside Track 11-19 内部推广（11-28 22:16 轮已收）、WindowsForum 452839（11-17 综述，第三轮已收）、Redmondmag 11-20（第三轮已收）、Tech Community Mechanics 4575030（11-20 演示，第四轮已收）、Holger Imbery 11-26 治理分析（第五轮已收）。
- 窗口外漏收、仍备查：TestingCatalog 9-25「Microsoft brings Home, Code and Autopilot to Copilot」（第五轮已记；9-25 公告已有官方博客与多篇媒体覆盖，本轮仍未收）。

## 第十轮判断记录（2026-12-03 22:16 轮次）

- 新收官方 3 篇 ★ 3 篇：
  - Inside Track「5 tips for building AI agent workflows」（12-03，★，作者 Alyse Maguire）：Microsoft Digital 高级现场 IT 经理 Desmond Lam 的一手使用记录——先后试用 Copilot Studio 与 Cowork 后把核心工作流迁到 Autopilot；所有对外消息先以草稿待审批；自建名为 Cost Sentinel 的成本监控智能体（只提议、不自动执行）；初期每天花两到三小时在工作之外学习打磨；通讯制作约四天降至约半天但明确只是粗略估计、拒绝当作 KPI。标 ★：微软员工一手使用记录，含成本监控与审批实操等未公开细节。
  - Ignite BRK202「Automate the Follow-Through with Autopilot」专场文字稿（11-17，★，Omar Shahine、Adam Sheppard、Daron Spektor、Karl Moukarzel）：Shahine 以自己的 Autopilot「Sebastian」（已用六个月）演示「带我去 Ignite 并回来」长期目标（按 Starlink 偏好订机票酒店、Teams/邮件回复、语音记 8 美元报销、敏感操作升级审批）；首次系统披露 CrossCheck 自动复核机制（第二模型在可信服务中对照用户原意检查动作，明确匹配自动放行、含糊升级、付款等高风险动作永远要人审批）与沙箱—可信服务架构；Scout 桌面版曾在数月内达约 5 万周活、内部数千员工在使用；问答披露每人限一个 Autopilot、邮箱与 OneDrive 费用并入按量计费、浏览器使用与本地电脑、Goals 与语音即将推出。标 ★：CrossCheck 与架构的首次系统披露，加此前未公开的规模数字。
  - Ignite BRK212「Secure the Follow-Through: Trusting Autopilot at Scale」安全专场文字稿（11-18，★，Eric Sachs、Erica Telly）：四条可信原则（唯一身份、有界访问与治理、持续保护、透明可审计）；Entra 中 Autopilot 独立身份与 sponsor/owner、agent blueprint 批量策略、agent user 账号；访问包打包权限并设 30 天过期自动回收；Defender 与 Purview 对智能体同样生效（拦截敏感文件访问、对外误发、提示注入），Agent 365 可单独封停某一个 Autopilot；Defender 高级搜寻按智能体 GUID 拉取事件，Purview 审计日志可导出接 SIEM。标 ★：官方最完整的 Autopilot 安全与治理实操披露。
  - 两篇 Ignite 文字稿为窗口外回填（11-17/11-18）：Ignite 专场页此前轮次未查文字稿下载，本轮新发现渠道（见官方渠道表新增两行）；三篇均为英文原文，translation 待翻译。
- 活页核查均无实质更新：Learn 两套文档集 25 页 updated_at 全部无变化（Scout 集仍为 08-21/06-18/09-01，Autopilot 集仍为 11-17/11-20/11-24/12-03），toc.json 两套均无新增页面；Copilot Credits Guide 定价数字不变（归一化比对仅页眉页脚免责声明与图片地址形式差异）；产品页仅抽取差异（桌面/移动重复块、图片地址形式、页脚社交链接）；Learn「Microsoft 365 Resources for Agents」updated_at 仍为 12-01；dsebastien 综述页 modified_time 仍为 2026-11-27；Kesslernity 部署治理指南与 PlatformForge 审批机制分析正文无变化（仅页脚推广与页面 chrome 差异）。
- 消息中心：MC1479277 仍为 11-09 第 4 版，MC1546354 仍为 11-09 版（其 1 月底生效、延期客户 2 月底的档期已在已收原文中），MC1557730 仍为 11-17 版；MC1557732 与 MC1560954 在 mc.merill.net 与 portal.changepilot.cloud 仍返回 404，本轮不收。
- 官方博客：Copilot 博客列表最新仍为 11-17 Ignite 主稿（列表页 modified_time 2026-11-17）；Tech Community Copilot 博客最新仍为 12-01「无需 Microsoft 365 订阅即可购买 Copilot」短讯（第八轮已判不收）；十二月「What's New in Microsoft Copilot」汇总截至本轮未发布；「What's New in Copilot in SharePoint: December 2026」未提 Autopilot（第九轮已判）。
- 放弃（只复述 Ignite 公告、无新信息，或 Autopilot 非主角）：WindowsForum 12-03 Desmond Lam 文（二手转述 Inside Track 12-03 原文，已收官方原文，不另收）；zeniteq 12-01 独立购买 Copilot 分析（Autopilot 仅在清单中出现，无专属新事实；独立购买用户的 Autopilot 准入微软仍未明确，沿用第八轮先例）；ChangePilot 2026 年 12 月 M365 更新汇总（第三方月度汇总，其中 MC1546354「End Jan 2027（Deferred: end Feb）」与已收原文一致，无新信息）；freellmarena 11-18（AI 生成新闻站，1 分钟转述官方 11-17 博客）；rpabotsworld（第九轮已放弃，仍为转述）；AgentDrawer 目录页（第九轮已放弃）；nrb.bg（AI 新闻聚合，9 月旧文改期，无新信息）；eneralabs 11-23（厂商博客，转述 Ignite 公告与 Learn 文档，且称「最终定价未公布」已过时）；arineo 11-24（12-03 修改，德国微软合作伙伴博客，转述官方材料加售前清单，无一手试点证据）；penthara.ai（6 月口径解释文，GitHub Copilot 许可等 Ignite 前前提，已过时）；nearfi.co（产品目录条目，自述无实测，价格信息过时）；windowsforum 452839（第三轮已收）。
- 放弃（无完整文字稿的音视频）：empowering.cloud Scout 播客（6-23 发布，11-17 更新；页面只有 AI 总结的要点、无完整文字稿，YouTube 视频无官方文字稿；且为 6 月桌面版口径）。
- 放弃（Autopilot 仅顺带提及）：Inside Track FinOps 11-19 文（Autopilot 仅两处出现，均为路由决策树中的一个选项）；Inside Track HR 智能体 12-03 文（全文 0 处 Autopilot）。
- 窗口外漏收、仍备查：TestingCatalog 9-25「Microsoft brings Home, Code and Autopilot to Copilot」（第五轮已记；9-25 公告已有官方博客与多篇媒体覆盖，本轮仍未收）；TechTimes 2026-09-28 OpenClaw CVE 文是否补收仍待 Sky 决定。
- 候选产品：本轮无新增。

## 第十一轮判断记录（2026-12-04 10:16 轮次）

- 无新收；原文更新 2 处：
  - Copilot Credits Guide 12 月版（★，官方）：原网页版地址 2026-12-04 返回 404（curl 与 browser.open 双重确认），现行发布形式为 PDF（https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/bade/documents/products-and-services/en-us/ai/CopilotCreditsGuide.pdf，元数据 ModDate 2026-12-01 23:51:53 UTC）。Autopilot 一节较 11 月版：月度用量估算表被删除（轻度 5,000–10,000、中度 15,000–25,000、重度 40,000+ credits/月不再出现，PDF 第 12 页无图片，第 11 页图片为 Cowork/Code 档位图）；「Microsoft local containers (MXC)」改称「Microsoft Execution Containers (MXC)」；结尾 Frontier Public Preview 适用说明与「How do I get these required…」问答被删除，改为「Licensing for Microsoft Security capabilities」小节；附录 B 变更日志显示 12 月新增仅销售开发智能体与服务智能体两节，Autopilot 标注为 11 月新增。100 credits/智能体/月与 $0.01/credit 不变。已按原文更新规则覆盖 original.md（pdftotext 全文，22 张内嵌图本地化、删 4 张空白图）、index.md 重写、旧译文已删、translation 改回待翻译。
  - Holger Imbery 个人博客版（社区，2026-11-26 发表、12 月修订扩充）：同标题同作者，博客版较已收 Medium 版新增「What the admin documentation adds」一节、四种工作方式风险表、审计拆分细节（以智能体身份的操作记在 Autopilot 名下、以所有者名义的读取记在所有者账号且无智能体标识，用会话 ID 关联）、预算作为第五要素、离职交接细节（封禁约一小时才生效、移出激活范围不移除已有 Autopilot、批量与离职删除须联系微软支持）、建议由 8 条增至 10 条；Sources 引用 2026 年 12 月版 Credits Guide。具体修订日期未标。其文档细节均已在已收 Learn admin-configure / Resources 原文中。已按原文更新规则更新既有页（非新页）：sourceUrl 改为博客地址，Medium 地址移入 altUrls，publisher 改为「Holger Imbery（个人博客）」，translation 改回待翻译，旧译文已删，摘要与保留理由已按扩充版改写。
- 活页核查均无实质更新：Learn 两套文档集 25 页 updated_at 全部无变化（Autopilot 集 11-17/11-20/11-24/12-03，Scout 集 08-21/06-18/09-01），toc.json 两套均无新增页面；Inside Track WP API 清单 12-03 后无新文；Tech Community Copilot 博客最新仍为 12-01「无需 Microsoft 365 订阅即可购买 Copilot」短讯（第八轮已判不收）；Copilot 博客最新仍为 11-17 Ignite 主稿；12 月版「What's New in Microsoft Copilot」汇总截至本轮未发布；消息中心 MC1479277 仍为 11-09 第 4 版，MC1546354 仍为 11-09 版，MC1557730 仍为 11-17 版，MC1557732 与 MC1560954 在 mc.merill.net 仍 404、ChangePilot 新域 mstracker.changepilot.cloud 也 404；产品页与已收 original.md 归一化比对 ratio 0.957，仅横幅/重复块/页脚抽取差异；「Microsoft 365 Resources for Agents」updated_at 仍为 2026-12-01T21:35:00Z；dsebastien 综述页 article:modified_time 仍为 2026-11-27T04:10:21Z；Kesslernity 部署治理指南 dateModified 仍 2026-11-18，比对 ratio 0.984 仅页眉页脚差异；PlatformForge 审批机制分析比对 ratio 0.959 仅导航/作者简介差异。
- 放弃（案头综合、无独立实测，事实均出自已收官方文档）：minds-at-work.com「Microsoft Autopilot Review」（11-12 发表、12-01 更新，作者 Dr. Sanju Abraham，按 Dirty Static 先例不收）；hubsite365.com「runs with its own identity」（2026-12-03，YouTube Short 的 AI 摘要式短页）；workforceobserver.com 12-02 AI 通讯稿改写（无署名）；white-studio.pro（称「最终定价未公布」，已过时）；ot.4sight.cloud（合作伙伴年度回顾，Autopilot 仅一节转述）；distributedlogic 11-25（只复述 Credits Guide）；aidedex.com（案头指南，11-21 核查，事实出自文档）；copilotcursus.nl（通用 Credits 讲解，Autopilot 仅一行）；ngenioussolutions（第九轮已放弃）；explainx.ai（SEO，多轮已放弃）；raresoft.net（Windows Latest「slop」随笔转载，第九轮已放弃）；freellmarena.com（AI 新闻站 1 分钟改写，第十轮已放弃）；cambaysolutions.com（合作伙伴 12 月 9 日网络研讨会推广，非资料；微软 John Wheat 合办，可作未来来源线索）。
- 抓取方法补充：Credits Guide 网页版地址 https://www.microsoft.com/en-us/licensing/guidance/CopilotCreditsGuide 已返回 404，不要原样重试；改用搜索结果给出的 PDF 地址是已验证可行的纠正后输入。
- 候选产品：本轮无新增。

## 第十二轮判断记录（2026-12-04 22:16 轮次）

- 本轮无新收；原文更新 0 处。
- 活页核查均无实质更新：Learn 两套文档集 25 页 updated_at 全部无变化（Autopilot 集仍为 11-17/11-20/11-24/12-03，Scout 集仍为 08-21/06-18/09-01），toc.json 两套均无新增页面；Copilot Credits Guide 12 月版 PDF 内容无变化（Autopilot 一节归一化比对 ratio 0.997，仅项目符号抽取差异；100 credits/智能体/月与 $0.01/credit 不变；PDF 元数据 ModDate 2026-12-01 15:47:58-08:00，与上午记录的 23:51:53 UTC 相差数分钟，属元数据字段口径差异，内容一致）；产品页仅图片/横幅/页脚抽取差异，正文无变化；Inside Track WP API 清单 12-03 后无新文；Copilot 博客列表最新仍为 11-17 Ignite 主稿；Tech Community Copilot 博客最新仍为 12-01「无需 Microsoft 365 订阅即可购买 Copilot」短讯（第八轮已判不收）；十二月「What's New in Microsoft Copilot」汇总截至本轮未发布；dsebastien 综述页 article:modified_time 仍为 2026-11-27T04:10:21Z；Kesslernity 部署治理指南 dateModified 仍 2026-11-18，PlatformForge 审批机制分析 dateModified 仍 2026-11-21。
- 「Microsoft 365 Resources for Agents」updated_at 由 2026-12-01T21:35:00Z 变为 2026-12-04T18:33:00Z，唯一实质改动是销售开发智能体与服务智能体两列的公开预览日期 12-03→12-07，Autopilot 列仍为 11-30 不变；按先例（第八轮因 Autopilot 自身日期变动才更新）不更新页面，记此备查。
- 消息中心：MC1479277 仍为 11-09 第 4 版，MC1546354 仍为 11-09 版，MC1557730 仍为 11-17 版；MC1557732 与 MC1560954 在 mc.merill.net 仍返回 404，portal.changepilot.cloud 301 跳转至 mstracker.changepilot.cloud 后仍 404，本轮不收。
- 放弃（只复述官方公告/文档、无新信息，或窗口外/过时）：thebackroomtech（第九轮已放弃，仍为 Windows Latest 与官方说法的转载）；365apps.pro 11-30（案头综述，事实出自官方文档与 Mechanics 演示，且称 Autopilot「已可直接在 Copilot 应用中创建、已正式可用」，与官方 Frontier 预览口径矛盾）；blockchain.news 11-18（AI 新闻站，转述 OpenClaw 11-18 公告）；coffeecatsolutions Ignite 综述（合作伙伴博客，转述）；ashling.ai Ignite 综述（AI 内容站，Autopilot 一节为转述）；news.mydrivers.com 快科技 11-30（转述官方文档，无新信息）；workforceobserver.com 12-02（第十一轮已放弃，AI 通讯稿改写）；nrb.bg（第十轮已放弃，9 月旧文改期）；winzheng.com（TechCrunch 6-03 原文的转载，窗口外）；onlycopilotfans 6-02（粉丝博客，窗口外）；aireviewcore.com OpenClaw 综述（AI 内容站，Autopilot 一节为转述）；minds-at-work（第十一轮已放弃，案头综合）、hubsite365（第十一轮已放弃，YouTube Short 摘要）、ot.4sight.cloud（第十一轮已放弃，合作伙伴年度回顾）、white-studio.pro（第十一轮已放弃，称「最终定价未公布」已过时）、ngenioussolutions（第九轮已放弃）、phinit.de（第九轮已放弃）、explainx.ai（SEO，多轮已放弃）、raresoft.cn（第九、十一轮已放弃，Windows Latest「slop」随笔转载）。
- 窗口外漏收、仍备查：TestingCatalog 9-25「Microsoft brings Home, Code and Autopilot to Copilot」（第五轮已记；9-25 公告已有官方博客与多篇媒体覆盖，本轮仍未收）；TechTimes 2026-09-28 OpenClaw CVE 文是否补收仍待 Sky 决定。
- 候选产品：本轮无新增。
## 第十三轮判断记录（2026-12-05 10:16 轮次）

- 本轮无新收；原文更新 0 处。
- 活页核查均无实质更新：Learn 两套文档集 25 页 updated_at 全部无变化（Autopilot 集仍为 11-17/11-20/11-24/12-03，Scout 集仍为 08-21/06-18/09-01），toc.json 两套均无新增页面；Copilot Credits Guide 12 月版 PDF 内容无变化（全文归一化比对 ratio 0.972，仅页眉页脚与图片占位抽取差异；ModDate 仍为 2026-12-01 23:51:53 UTC，44 页；100 credits/智能体/月与 $0.01/credit 不变）；产品页仅抽取差异（归一化比对 ratio 0.932，均为 META 头、桌面/移动重复块、图片地址形式与页脚社交链接，ld:dateModified 仍为 2026-11-17）；「Microsoft 365 Resources for Agents」updated_at 仍为 2026-12-04T18:33:00Z；Inside Track WP API 清单 12-03 后无新文（最新仍为 12-03 HR 智能体文，第十轮已判全文 0 处 Autopilot）；Copilot 博客列表最新仍为 11-17 Ignite 主稿；Tech Community Copilot 博客最新仍为 12-01「无需 Microsoft 365 订阅即可购买 Copilot」短讯（第八轮已判不收）；十二月「What's New in Microsoft Copilot」汇总截至本轮未发布；dsebastien 综述页 article:modified_time 仍为 2026-11-27T04:10:21Z；Kesslernity 部署治理指南 dateModified 仍 2026-11-18，PlatformForge 审批机制分析 dateModified 仍 2026-11-21。
- 消息中心：MC1479277 仍为 11-09 第 4 版，MC1546354 仍为 11-09 版，MC1557730 仍为 11-17 版；MC1546354 存档原文已含 12 月中旬自定义 URL 细节（ChangePilot 12 月汇总所列内容与已收原文一致），无需更新；MC1557732 与 MC1560954 在 mc.merill.net 仍返回 404，portal.changepilot.cloud 301 跳转至 mstracker.changepilot.cloud 后仍 404，本轮不收。
- 遗留项了结：industry 2026-12-01 记录的 Ars Technica Ignite 原文已于 2026-12-02 10:16 轮次由本产品收过（media/2026-11-18-copilot-new-os-for-work），不再另行判断。
- 放弃（只复述 Ignite 公告/文档、无新信息，或 Autopilot 非主角）：empowering.cloud 12-02 Ignite 终端用户功能回顾（MVP 视频回顾，Autopilot 一节转述官方材料与 MC1557730；其中「需统一 Copilot 应用 Beta 频道」一点未见官方文档佐证，不单独收）；fellowmind 12-03 Ignite 回顾（合作伙伴博客，Autopilot 仅一段转述）；digitacode 11-19 Ignite 报道（转述官方主稿）；wasserai Copilot 指南（Autopilot 一节转述）；ngenioussolutions Ignite 综述（第九轮已放弃，仍为转述）；IBRS VENDORiQ 12-03「What's New in Microsoft Copilot」（分析师简报，Autopilot 一节事实均出自已收文档，按 Dirty Static/minds-at-work 先例不收）；ChangePilot 2026 年 12 月 M365 更新汇总（第三方月度汇总，MC1546354 内容与已收原文一致，无新信息，只作 MC 编号线索）；white-studio.pro 12-02 Ignite 回顾（第十一轮已放弃，AI 内容站，称「最终定价未公布」已过时）；nrb.bg（第十、十二轮已放弃，9 月旧文改期）；ashling.ai Ignite 综述（AI 内容站，转述）；thebackroomtech（第九、十二轮已放弃，仍为转述）；minds-at-work（第十一、十二轮已放弃，案头综合）；raresoft.net（第九、十一轮已放弃，Windows Latest「slop」随笔转载）；WindowsMode 12 月 Copilot 新功能盘点（讲 Home/Projects/Workspaces，未提 Autopilot）；WindowsForum Copilot Dashboard 报告分类更新（Copilot Chat 报告功能，不涉及 Autopilot）；claypier 独立购买 Copilot 报道（Autopilot 仅清单提及，沿用第八轮先例）；Holger Imbery Medium 12 月新模型文（GPT-6.2 Sol/Astra 在 Copilot/Cowork/Studio 的上线与治理，全文未提 Autopilot；模型资料按原则只收明确与 Personal Agent 相关的）；两段 YouTube 视频（Mike Tholfsen 12 月 Copilot 功能演示、Copilot Cowork 11+12 月更新，无完整文字稿，按音视频规则不收）。
- 窗口外漏收、仍备查：TestingCatalog 9-25「Microsoft brings Home, Code and Autopilot to Copilot」（第五轮已记；9-25 公告已有官方博客与多篇媒体覆盖，本轮仍未收）；TechTimes 2026-09-28 OpenClaw CVE 文是否补收仍待 Sky 决定。
- 候选产品：本轮无新增。

## 第十四轮判断记录（2026-12-06 10:16 轮次）

- 本轮无新收；原文更新 0 处。
- 活页核查均无实质更新：Learn 两套文档集 25 页 updated_at 全部无变化（Autopilot 集仍为 11-17/11-20/11-24/12-03，Scout 集仍为 08-21/06-18/09-01），toc.json 两套均无新增页面；Copilot Credits Guide 12 月版 PDF 与上轮逐字节相同（md5 一致，ModDate 仍为 2026-12-01 23:51:53 UTC，45 页）；产品页仅抽取差异（归一化比对 ratio 0.92，均为 Ignite 横幅、图片地址形式与页脚社交链接，ld:dateModified 仍为 2026-11-17）；「Microsoft 365 Resources for Agents」updated_at 仍为 2026-12-04T18:33:00Z；Inside Track WP API 清单 12-03 后无新文（最新仍为 12-03 HR 智能体文，第十轮已判全文 0 处 Autopilot）；Copilot 博客列表最新仍为 11-17 Ignite 主稿；Tech Community Copilot 博客最新仍为 12-01「无需 Microsoft 365 订阅即可购买 Copilot」短讯（第八轮已判不收）；十二月「What's New in Microsoft Copilot」汇总截至本轮未发布；dsebastien 综述页 article:modified_time 仍为 2026-11-27T04:10:21Z；Kesslernity 部署治理指南 dateModified 仍 2026-11-18，PlatformForge 审批机制分析 dateModified 仍 2026-11-21。
- 消息中心：MC1479277、MC1546354、MC1557730 在 mc.merill.net 的存档文本长度与上轮逐字一致，无新版；MC1557732 与 MC1560954 在 mc.merill.net 与 mstracker.changepilot.cloud 仍返回 404，本轮不收。
- 放弃（只复述官方公告/文档、无新信息，或 Autopilot 非主角）：minds-at-work 12-01 更新（第十一至十三轮已放弃的案头综合；12-01 增补仅引用 11 月版 Credits Guide 的定价数字与轻/中/重度月度用量估算——12 月版 PDF 已删除该估算表，增补内容现已过时，且无独立实测、无超出已收资料的新事实）；arineo 11-24（12-03 修改，第十轮已放弃；德国微软合作伙伴博客，转述官方材料加售前清单，无一手试点证据；Wayback 无快照，无法逐项核对 12-03 改动内容，结构与标题与 11-24 版一致）；365apps.pro 11-30（第十二轮已放弃，案头综述，仍称 Autopilot「已可直接在 Copilot 应用中创建、已正式可用」，与官方 Frontier 预览口径矛盾）；WindowsMode 12 月 Copilot 新功能盘点（九项功能为 Home/Projects/Workspaces/Office 编辑/技能/SharePoint 仪表盘/Brand Kit，Autopilot 全文仅在交叉链接与「更多指南」列表中出现两次，无专属内容；沿用第九、十三轮先例）；raresoft.net Windows Latest「slop」随笔转载（第九、十一轮已放弃）；interfacewire 12-02 Copilot 自定义技能文（AI 新闻站，Autopilot 仅在清单中出现一次，无专属新事实）；ChangePilot 2026 年 12 月 M365 更新汇总（第三方月度汇总；其中 MC1546354「End Jan 2027（Deferred: end Feb）」与已收原文一致，无新信息；新列 MC1557754「Copilot Credits 额度用完后继续运行」为 Copilot 通用计费功能，未涉 Autopilot，只作 MC 编号线索）；lifelongnerd Copilot Radar（AI 新闻聚合简报；Autopilot 仅在 12-01 独立购买条目清单中出现，沿用第八轮先例）；快科技 11-30（第十二轮已放弃，转述官方文档，无新信息）；掘金 12 月独立购买 Copilot 解读（Autopilot 仅在引用的官方清单中出现，无专属新事实，沿用第八轮先例）；wqu.guru（TC 12-01 短讯的转载）；intradatech 12 月 Copilot 许可更新（MSP 博客，Autopilot 仅作为 UBB 功能之一提及，无专属新事实）；「What's New in Copilot in SharePoint: December 2026」（全文 0 处 Autopilot，第九轮已判同文）；Tech Community 12-04 合作伙伴发帖「Land Your Offer」第五期（代理部署合作接洽文，Autopilot 无专属内容）。
- 放弃（无署名或无法追溯来源、或事实存疑）：microsoft.github.io「Microsoft AI Technologies」参考页（无署名、无日期的聚合页；Autopilot 一节事实均出自已收 Learn 文档，「Scout 未见退役公告」为无出处的消极断言，按 source-types.md 无署名无法追溯来源不收；其称 Resources for Agents 于 11-24 进入公开预览，与已收原文的 11-30 不符）；agenttipsheet（10-20 核查的旧页，含「无逐项审批步骤」等与官方文档矛盾的说法）；2tolead（第七轮已放弃，合作伙伴博客，仍为 Ignite 前口径）；Witivio（第三轮已放弃，Scout 桌面版实测为旧口径）；explainx（SEO，多轮已放弃）；WindowsForum 454552（第八轮已放弃，治理清单式综述，所引事实均已在已收资料中）。
- 重复不收：WindowsForum 452839（第三轮已收）、CIAOPS 11-24 启用指南（11-30 已收）、Holger Imbery Medium 11-26 治理分析（第五轮已收，博客版 12 月修订版第十一轮已更新）。
- 窗口外漏收、仍备查：TestingCatalog 9-25「Microsoft brings Home, Code and Autopilot to Copilot」（第五轮已记；9-25 公告已有官方博客与多篇媒体覆盖，本轮仍未收）；TechTimes 2026-09-28 OpenClaw CVE 文是否补收仍待 Sky 决定。
- 候选产品：本轮无新增。
