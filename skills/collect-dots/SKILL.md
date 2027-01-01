---
name: collect-dots
description: 收集 OpenAI dots（ChatGPT 中始终在线的个人智能体）的资料时使用：dots 的官方渠道、抓取方法、收录范围与已知问题。与 collect-sources 配合使用，通用流程与页面规则见 collect-sources。
---

# 收集 Dots 资料

通用流程、页面模板与翻译规则见 `skills/collect-sources/SKILL.md`。本文件只记录 Dots 特有的内容；与通用规则冲突时，以本文件为准。

## 状态

| 项目 | 值 |
| --- | --- |
| 产品目录 | `content/zh-cn/docs/dots/` |
| 发布日期 | 2026-09-29（OpenAI DevDay 2026 前后发布） |
| 最后收集日期 | 2027-01-01（11:16轮：新收1篇社区——Ai Klaar 12-31欧洲计费与管理员盲区核查★；Wallet帮助页原文更新（页首「暂时不可用」横幅★，旧译文保留待补译横幅）；官方无新条目；developers.openai.com WebMCP文与爱范儿Apple Watch实测原文URL仍未定位）；2026-12-31（美东22:25轮，即UTC 01-01 03:25，晚于23:16轮：本目录无新收；3篇涉及dots的同题实测与协作记录收在industry（Tom's Guide 12-28 省钱实测、软银 12-23、ねこ 12-12）；官方发布说明dot条目仍至12-22；OpenAI社区论坛帖按规则不收）；2026-12-31（23:16轮：新收2篇——EPOGRAPH 12-30 Plus dot日限额一手记录（社区）、t3n 12-29两周社媒运营长测★仅链接占位（付费墙、Wayback无快照，作者Florian Zandt）；官方无新条目；developers.openai.com 12-21 WebMCP官方文原文URL仍未定位）；2026-12-31（11:16轮：补收发布说明4条节选（12-15邮箱扩Plus、12-17 Apple Watch条目与iPhone四插件、12-22会议跟随★）；12-28后官方无新条目）；2026-12-31（补齐 12-13 以来：新收 3 篇（Apple Watch 帮助、my2cents 实测、繁中评测）；发布说明 12-15/17/22 条目未逐条建页，待下轮）；2026-12-13（22:16 轮次：新收 1 篇媒体（APPSO 多日实测 12-13，跨 Chat/Work 窗口只读提取原文、MCP 写 Notion，公众号原文未定位、按 AITNT 转载全文收）；官方发布说明最新仍 12-11 GPT-6.3 Astra（不提 dot），帮助中心邮箱页无新变化；案头指南与外呼复述一批不收）；2026-12-13（10:16 轮次：新收 1 篇——社区 1 篇（業務システム.com 久野嘉樹 12-12 Plus 中小企业实测 ★：虚构收件箱六件业务活、报价金额核对一致、紧急邮件约 2 分钟主动通知、混入转发命令未执行亦未指出、约 3 小时审批约 10 次、Plus 12-12 仍建不了 Dotmail）；官方帮助页原文更新 1 篇（20001530 邮箱一节改写：删「不能给 dot 独立邮箱」、新增 dot 自有邮箱先 Pro/Business 后 Plus 与回复规则，短信新增 RCS 可能无端到端加密，旧译文已删改回待翻译）；发布说明最新仍 12-11 GPT-6.3 Astra（不提 dot、纯模型不收），无 12-12/13 条目，Whats-new 最新 12-11 GPT-6.3 Astra 专稿不提 dot、无 12-07 周汇总；learn 9 页、帮助 20001554/20001654/20001732 句子级比对无实质变化（差异为界面示意噪声），隐私中心卡片详情仍在内嵌数据中原文一致、属抽取形式差异，20001529 仍无 original.md 未比对、待 Sky 决定；论坛 12-12–13 新帖均不收（1430474 提问、1430341/1429988 功能请求、1430251 观点文，1429988 只是建议 dot 升 GPT-6.3、无模型实测观察）；Dotmail/外呼复述与指南一批不收（mocirca、bestaitoday、appauxin、signatoro、creatormanch、betanews、andro-news、aiincontext 等），Codex CLI tui_dots 转述不收（airadar、diffvibe 等，已收 TestingCatalog 一手）；跨产品交 industry：thebenchmarque 12-11 Duet vs Dots 配额对照、業務システム.com 12-12 四产品比较页；ZDNET 11-18 文仍未找到，TechTimes 两点核实与 20001529 重做仍待 Sky 决定）；2026-12-12（22:16 轮次：本轮无新资料；官网与发布说明最新 dot 条目仍 12-08 Email your dot，12-11 GPT-6.3 Astra 为纯模型不收；外呼与 Dotmail 复述/指南一批无新信息不收，Sulat 设置实录与已收重叠不收）；2026-12-12（10:16 轮次：新收 1 篇媒体（PCWorld Dotmail 五个注意事项，含作者 BenBit dot 实测、训练数据默认开启）；GPT-6.3 Astra 纯模型不收，帮助中心最新 dot 条目仍 12-08/12-09）；2026-12-11（22:16 轮次：本轮无新资料；GPT-6.3 Astra 官方文 0 次提 dot 按模型原则不收；外呼复述、指南与论坛帖不收；帮助中心最新 dot 条目仍 12-08 Email your dot）；2026-12-11（10:16 轮次：新收 1 篇——官方 1 篇（帮助页 dot 外呼商家与 chatgpt.com/stopcalls 退出机制，约 12-09，漏网补收）；发布说明 12-11 条目为语音模型 GPT-Live 简化、不提 dot；案头指南与外呼复述均不收；TestingCatalog persistent reasoning effort 与 dots 关系未证实、按模型原则不收）；2026-12-10（22:16 轮次：新收 1 篇——媒体 1 篇（TestingCatalog 12-09 dots 进入 Codex CLI Alpha 源码、features.tui_dots 默认关闭、未宣布，窗口漏网）；官方无新 dots 条目（发布说明 12-10 新增条目不提 dot，帮助页与 learn 9 页无实质变化）；放弃——外呼电话同事件复述多家、Salesforce 印度站 ChatGPTforce 地区版（可补 altUrls 未补）、aionx/lzwjava 案头指南、论坛 bug 帖；新渠道：openai/codex 公开仓库提交与 TestingCatalog 作代码迹象发现渠道，未宣布的代码迹象收发现者一手报道、转述不收；20001529 重做、TechTimes 两点核实仍待 Sky 决定）；2026-12-10（10:16 轮次：新收 1 篇——社区 1 篇（note.com なごり 12-08 Plus 新手实测：未受托时 dot 依据既有对话与记忆主动提案准备当晚文章 SNS 告知，用户登记 4 项行动规则，3 次定时提醒推送两端成败不一）；官方帮助页原文更新 4 篇（20001530 删除管理员预览时限表述、新增网页可见而应用不可见排查；20001554 删除管理员预览整段时限表述、页面标题改为 Managing dots in ChatGPT workspaces；20001654 求助一节改写、新增移除卡片/冻结 Wallet 说明；20001732 新增 Business organization slug 四位随机数字后缀与所有者缩短 slug 规则），前三篇旧译文已删改回待翻译，20001732 本就待翻译；What's new 首页最新仍为 11-17 GPT-6.2，无 11-16–20／11-23–27／11-30／12-07 周汇总；发布说明新增 12-09 Health 化验结果条目不提 dot，12-08「Email your dot」条目文字与已收页一致，无 12-10 条目；learn 9 页句子级比对无实质变化（差异全部是界面示意组件展开噪声；getting-started、controls、computers-and-apps、dots-admin-guide、cloud-local-access 五页句子级一致）；隐私中心六张保护卡片内容仍在页面内嵌数据中原文一致，新抽取仅收起卡片详情，属抽取形式差异；20001529 仍无 original.md、未比对；外呼电话同事件复述均不收（9to5Mac、TechTimes、Chip Dispatch、aiweekly、Quantumrun、theaitools、iGeeksBlog、Gajitt、IT之家、凤凰网 CNMO、Deccan Chronicle、TBS CROSS DIG with Bloomberg、TechTurco、Times Now，核心事实已收 Business Times 转载 Bloomberg 原文）；Dotmail 同事件复述均不收（GIGAZINE、slate.co.il、thepromptinsider、datastudios、capmad、martechai、pccentral、justinmckelvey 指南更新）；CNMO 12-08《关掉网页也能继续干活》不收（案头综述、无实测）；Geeky Gadgets 24 小时文为 The AI Advantage 视频二手整理、已判不收；aitestedguide 评测页不收（案头整理且称 Plus 无 dot、已过时）；xcelcor 12-03 发布、12-09 更新的密码检查文不收（自述未在账号上实测，内容为已收官方文档的检查清单）；publicasta 12-03 设置指南不收（案头整理）；论坛 12-09–12-10 新帖均不收（1428783 Household Dots 功能请求、1428773 头像功能请求、1428842 删除 dot 后对话缺失 bug、1428409 功能请求合集），无模型相关实测观察；Brockman 12-08 Fortune Brainstorm AI 发言仍属 industry 范围，Fortune 原文标题「OpenAI's Greg Brockman takes a shot at Meta's free AI agent」，newisty、cryptobriefing、TOI、theaicronicle 均为其转述；TechTimes Dots 文两点核实是否收录仍待 Sky 决定；20001529 无 original.md 待 Sky 决定）；2026-12-09（22:16 轮次：新收 2 篇——媒体 1 篇（The Business Times 12-09/10 Dots 外呼电话小范围测试 ★，转载 Bloomberg 原文，Samir Ahmed 12 月 9 日在 X 上公布，dot 通话中始终表明自己是 AI 助手；Bloomberg 原文在付费墙后、地址未找到，basedOn 填 Bloomberg 2026-12-09，fidelity 转载全文）、社区 1 篇（note.com quick_snake8402 12-09 Plus 用户业务改进实测，评分标准 30/30/20/10/10、80 分及格，复测发现 dot 自行打分对准确性过于宽松）；TechTimes Dots 文两点核实是否收录仍待 Sky 决定；20001529 无 original.md 待 Sky 决定）；2026-12-09（10:16 轮次：本轮无新资料；What's new 首页最新仍为 11-17 GPT-6.2，无 11-16–20／11-23–27／11-30／12-07 周汇总；发布说明无 12-05／12-06／12-07／12-09 条目，12-08「Email your dot」条目文字与已收页一致，12-04／12-03／12-02 条目无变化；learn 9 页句子级比对无实质变化（差异全部是界面示意组件展开噪声与相对／绝对链接形式；dots-security 新增「### Slack」小节标题但三条内容与旧版一致，「Sign in to continue」仍是 Blossom Bank 登录表示例的抽取伪影）；帮助文章 20001530／20001554／20001654／20001732 比对无实质变化（仅 Updated 相对时间滚动与标题层级抽取差异）；隐私中心六张保护卡片内容无变化（卡片详情在页面内嵌数据中原文一致，新抽取仅收起卡片详情，属抽取形式差异）；20001529 仍无 original.md、未比对；Dotmail 同事件复述稿均不收（9to5Mac、MacObserver、itechify、GIGAZINE、Neowin、storyboard18、aiweekly、etvbharat、theoutpost、aitechnews、emailexpert——itechify 所称 Team／归档／纯本地 dot 不可用一点已在已收帮助 20001732 原文，emailexpert 的 dotmail.com DMARC 核查为孤立小核查）；100M 付费用户数已在已收 TechCrunch 12-02 原文第 30 行，Business Insider 一手报道与 emergent.sh 等二手总结不另收；Gadgets360、techmymoney 的 12-02 事件复述不收；ZDNET 11-18 文仍未找到；论坛 Dots 分类 12-05–12-09 新帖均不收（1427903 协同对话功能请求、1427790 长记忆反馈、1427444 Slack bot 间通信功能请求、1427420 赞誉帖、1427381 密码管理功能请求、1427284／1427132 bug 报告、1427133 用量显示功能请求、1426693 观点回复、1426899 葡语记忆 bug、1424280 集成提问；分类最新页 JSON 接口本轮返回空，以 search.json 覆盖）；掘金 12-02 事件解读文（7714924176699916323）不收（自述非实测，事实均已收官方页覆盖）；Brockman 12-08 Fortune Brainstorm AI 发言（Dots vs Muse 定价与模型之争）属 industry 范围，留待 industry 判断，Fortune 原文标题为「OpenAI's Greg Brockman takes a shot at Meta's free AI agent」，TOI／newisty／cryptobriefing／dailynews 均为其转述；pandromeda Grok Bot vs Dots 对照仍属 industry；掘金 Raynaaa 1 亿付费与 Gemini Tasks 免费对照文属 industry；agentrace、projedefteri、getpersonalaiagents、theaidatabase 的 dots 定价／评测页不收（案头整理，部分已过时）；2026-12-08（22:16 轮次：新收 4 篇——官方 2 篇（发布说明「Email your dot」12-08、帮助 20001732 dot 邮箱设置指南）、媒体 1 篇（MacRumors dot 邮箱地址 12-08）、社区 1 篇（Kartalio Dotmail 权限模型分析 12-08）；另更新 2 篇 learn 文档（channels 新增「Email your dot」一节、dots-security 新增「Email your dot」一节与 EKM 限制，旧译文已删、待重译）；Learn Whats-new 最新仍为 2026-11-17 GPT-6.2；帮助 20001530、20001554、20001654 与隐私中心无实质变化；论坛新帖 1427782 为官方 Dotmail 公告的员工转贴，以发布说明为准，不另收；9to5Mac、aiweekly、cryptobriefing 等 Dotmail 复述稿不收；Geeky Gadgets 视频二手总结与 emergent.sh 100M 订阅总结不收；20001529 仍无 original.md，重做待 Sky 决定）；2026-12-08（10:16 轮次：本轮无新资料；Chip Dispatch 12-05《OpenAI Dot Agent Beats Coding Theory Benchmark》为 echo.ls 12-04 一手记述的二手转述，同一事件已收，不另收；TechCrunch 12-02 Plus 放开稿已在库；Engadget 12-05 稿已收；aiwithghost 12-04 指南为案头整理；emergent.sh、aireport.net 为二手汇总/改写，不收）；2026-12-07（22:16 轮次：新收 2 篇——媒体 2 篇（Think Facility 12-06 Altman dot 641 核查 ★、Engadget 12-05 改版向 Plus 放开）；发布说明最新仍为 12-04，无 12-05/06/07 条目；learn 9 页与帮助文章比对无实质变化；channels 页规范地址为 /docs/dots/channels，旧地址 /docs/dots/message-your-dot 返回 404；dots 隐私中心可直接下载，比对无变化；20001529 仍无 original.md、未比对，待 Sky 决定；pandromeda Grok Bot vs Dots 对照、geoweb.tw dots/Tasks 同日文留待 industry 判断；ZDNET 11-18 文仍未找到）；2026-12-07（10:16 轮次：本轮无新资料；发布说明最新仍为 12-04（Composer 预测），无 12-05/06/07 条目；What's New 最新仍为 11-17 GPT-6.2；3 篇帮助文章（20001530/20001554/20001654）与 9 页 learn 文档逐词比对无实质变化（仅 Updated 相对时间滚动与抽取形式差异）；Geeky Gadgets 12-06 文为 The AI Advantage 视频二手整理，已判不收）；2026-12-06（22:16 轮次：本轮无新收；What's new 首页最新仍为 11-17 GPT-6.2，无 11-16–20／11-23–27／11-30 周汇总；发布说明无 12-05／12-06 条目，12-04「Composer predictions for ChatGPT Pro」不提 dot，12-02 三条已收条目文字无变化；learn 9 页比对无实质变化（差异全部是界面示意组件的展开噪声；dots-security 多出的「Sign in to continue」仍是 Blossom Bank 登录表示例的抽取伪影）；帮助文章 20001530／20001554／20001654 比对无实质变化，仅「Updated」相对时间滚动与标题层级抽取差异；20001529 仍无 original.md、未比对；dots 隐私中心直接下载核对无变化（Wayback 最近快照仍为 20261203163918，六张保护卡片的展开详情仍在页面内嵌数据中）；系统卡直接下载核对无变化（extract.py 仅抽到引言，改用 HTML 文本句子级比对，实质句子全部一致）；论坛 12-06–07 新帖 2 篇（1426542 dot 卡住 bug 报告、1426394 多对话功能请求）与功能请求分类 7 篇均不收；媒体 12-02 事件复述均不收（MakeUseOf 限时用量细则文、Digital Trends、justinmckelvey 案头指南、abit.ee 转写、hokai.io 聚合页事实已过时、builderbriefai 自述未实测、pandromeda Salesforce 合作分析无新增 dots 事实）；echo.ls 转述（techminute 等）与每日简报均不收；掘金 Raynaaa Dots vs Gemini Tasks 对照分析文留待 industry 判断；ZDNET 11-18 免费档限制数字一文仍未找到有效链接与快照）；2026-12-06（10:16 轮次：新收 2 篇——社区 2 篇（Explore AI Together 12-03 Plus 实测：Ben Thirlby 12-02 开通后让 dot 诊断双电脑同步问题、整理下载文件夹、接管副业建站任务，含 Plus 用量规则实测观察；echo.ls 12-04 一手记述 ★：dot 未被要求、自行把常重码 A(32,12,15) 改进至 633 词，作者按补丁重建并独立验证，CryptoBriefing、dev.to、Divrite 等多家转述均以此文为出处）；What's new 首页最新仍为 11-17 GPT-6.2，无 11-16–20／11-23–27／11-30 周汇总；发布说明无 12-05／12-06 条目，12-04「Composer predictions for ChatGPT Pro」不提 dot，12-02 三条已收条目文字无变化；learn 9 页比对无实质变化（差异全部是界面示意组件的展开噪声；dots-security 多出的「Sign in to continue」仍是 Blossom Bank 登录表示例的抽取伪影）；帮助文章 20001530／20001554／20001654 比对无实质变化，仅「Updated」相对时间滚动与标题层级抽取差异；20001529 仍无 original.md、未比对；dots 隐私中心 Wayback 最近快照仍为 20261203163918，无更新快照可供比对；Salesforce ChatGPTforce 亚太版地址（12-03，马尼拉）与已收发布文为同一通稿，补进 altUrls（亚太版「Voice in Slackbot」一行多出「rolling out to eligible Slack workspaces in early 2027」）；论坛 12-06 新帖 4 篇（1426252 只读 OAuth 功能请求、1426157 界面改动致谢、1426101 功能请求合集、1425972 Windows 语音延迟）与 12-05 新帖 1425814（主聊天长度上限提问）均不收，其他分类新帖亦无模型相关实测观察；Geeky Gadgets 12-06 文不收（The AI Advantage 视频的二手梗概，无文字稿）；CryptoBriefing／TradingView 12-05 文不收（转述 echo.ls 原文，已收原文）；datastudios、cladecode、mezha、wasifahmed、pulse 的 12-02 事件报道均不收（官方发布复述或案头整理，无新增一手信息）；maccus.fr 12-02 事件综述不收（法媒二手综合，法国上线合作品牌信息无一手出处）；pandromeda Grok Bot vs Dots 对照属 industry 范围，留待 industry 处理；BotGrades 12-03 更新版不收（已判过：自述非实验室实测，Enterprise 计费口径与官方不符）；ZDNET 11-18 免费档限制数字一文仍未找到有效链接与快照）；2026-12-05（22:16 轮次：本轮无新收；What's new 最新仍为 11-17 GPT-6.2；发布说明新增 12-04「Composer predictions for ChatGPT Pro」一条（不提 dot），无 12-05 条目；learn 9 页比对无实质变化；帮助文章 20001530/20001554/20001654 比对无实质变化；论坛 12-05 新帖 2 篇（1425972、1425814）与 12-03–04 新帖 4 篇均不收；帮助文章 20001529 仍无 original.md（未比对），待 Sky 决定是否重做；Zapier Harry Guinness 10-13 一手实测文（窗口外）是否补收，待 Sky 决定；grok-bot RSS 移动端 1.30.0 条目是否另收，见 collect-grok-bot）；2026-12-05（10:16 轮次：无新资料；What's new 首页最新仍为 11-17 GPT-6.2，无 11-16–20／11-23–27／11-30 周汇总；发布说明新增 12-04「Composer predictions for ChatGPT Pro」一条，不提 dot，无 12-05 条目，12-02 三条已收条目文字无变化；learn 9 页比对无实质变化（meet-dots 与 getting-started 的新增句全部是界面示意组件里的示例任务文本，tasks-and-memory、channels 的新增行全部是界面示意组件的模拟聊天文字，dots-security 唯一多出的标题仍是 Blossom Bank 登录表示例的抽取伪影；controls、computers-and-apps、dots-admin-guide、cloud-local-access 四页句子级逐句一致）；帮助文章 20001530／20001554／20001654 比对无实质变化，仅「Updated」相对时间滚动；20001529 仍无 original.md、未比对；论坛 12-05 新帖 1 篇（1425773 本地历史日志功能请求）与 12-04 新帖 3 篇（1425393 强调色功能请求、1425308 产品体验公开信、1424393 用量配额管理指南）均不收；aiwithghost 12-04 对照文已判过（上轮已列入 12-02 事件复述），本轮取全文复核：明确声明未在真实账号上测试，内容为 9 月与 12 月两篇已收官方发布文的逐项对照，无新一手事实；greatwithtech 12-02 文不收（12-02 事件复述加一份免费账号侧栏核查，核心事实已收官方发布文覆盖，唯一的实测点——免费账号无 dot——只是官方套餐口径的直接印证，量级不足以单独成篇）；appdevelopermagazine、siliconreport 的 12-02 报道、掘金 12-03「今日AI大事件」与掘金 The New Stack 中文翻译均不收（前者为事件复述，后者为已收原文的翻译、按重复处理；大事件文另称 dots 首发定位 500 美元档有误）；juliangoldie、ainewground、zenaegis 三篇实测文与 Opera 三智能体对照均窗口外；ZDNET 11-18 文仍未找到有效链接与快照）；2026-12-04（22:16 轮次：新收 1 篇——媒体 1 篇（The New Stack 12-02「OpenAI just turned on dots by default in ChatGPT Enterprise」，记者直接向 OpenAI 求证：Plus 与 Pro 每日用量上限不同、Pro 更高，具体数字未公布；删除单条 dot 记忆无机制；间接提示词注入风险场景；Activity 视图上线时间未定；原站 403，Wayback 20261203123201 快照取文）；What's new 首页最新仍为 11-17 GPT-6.2，无 11-16–20／11-23–27／11-30 周汇总；发布说明新增 12-04「Composer predictions for ChatGPT Pro」一条，不提 dot，12-02 三条已收条目文字无变化；learn 9 页与帮助文章 20001530／20001554／20001654 比对无实质变化（差异全部是界面示意组件展开噪声与相对/绝对链接形式；dots-security 的「Sign in to continue」仍是 Blossom Bank 登录表示例的抽取伪影；20001529 仍无 original.md、未比对）；论坛 12-04 新帖 1 篇（1425249 通话用量上限功能请求）不收；12-02 Plus 开放的中外媒体复述均不收（theaiinsider、esscher、pivotnews、coinotag、Medium 简报、TOI ChatGPTforce、aiwithghost、harch.jp、note.com、彭博中文转载、newsletter 等）；ZDNET 11-18 文仍未找到有效链接与快照）；2026-12-04（10:16 轮次：无新资料；What's new 首页最新仍为 11-17 GPT-6.2，无 11-16–20／11-23–27／11-30 周汇总；发布说明 12-03 两条（Tax Checkup、Edit plugins）均不提 dot，12-02 三条已收条目文字无变化；learn 9 页与帮助文章 20001530／20001554／20001654 比对无实质变化（差异全部是界面示意组件展开噪声与平台措辞；dots-security 的「Sign in to continue」仍是 Blossom Bank 登录表示例的抽取伪影；20001654 的 Wallet 计数差异为 META 行与一级标题所致）；20001529 仍无 original.md、未比对；论坛 12-04 新帖 6 篇均不收（1425148 巴西用户长篇使用记述、无模型观察，1425067 观点文，其余为功能请求与 bug 报告）；12-02 Plus 开放的中外媒体复述均不收（TechCrunch 已收；9to5Mac 12-02、PYMNTS、财联社、PANews、zeniteq、durovscode、mezha.ua、cryptonomist、掘金解读文等）；窗口外实测（Opera 三智能体对照、theslidefactory、a8q9.cn、MacStories、cryptobriefing 五智能体评分）均不收；pandromeda Grok Bot vs Dots 对照属 industry 范围，留待 industry 处理；ZDNET 11-18 文仍未找到有效链接与快照）；2026-12-03（22:16 轮次：无新资料；官方帮助页更新 1 篇（20001530 入门页：删除「Why can't I find my dot on ChatGPT Plus?」一节中联系支持的一句，其余无变化，按原文更新规则覆盖 original.md、译文同步删句、translation 保持「已翻译」）；learn 9 页比对无实质变化（差异全部是界面示意组件的展开噪声，示例提示在新抽取中重复出现；dots-security 的「Sign in to continue」仍是 Blossom Bank 登录表示例的抽取伪影）；What's new 首页最新仍为 11-17 GPT-6.2，无 11-16–20／11-23–27／11-30 周汇总；发布说明新增 12-03 两条（Tax Checkup、Edit plugins）均不提 dot，12-02 三条已收条目文字无变化；帮助文章 20001554／20001654 比对无实质变化，20001529 仍无 original.md、未比对；论坛 Dots 分类 12-03 新帖 5 篇均不收（Gmail 触发、青少年准入功能请求、Android 通话掉线、Galaxy Watch 提问、@提及功能请求），其他分类新帖亦无模型相关实测观察；TechTimes 12-03 Sol 模型与系统卡缺口一文不收（核心事实已收系统卡已写明，余为 API 价目与文本检索观察，无采访实测；其「系统卡未提密码登录测试」经核对现网卡片全文属实，1Password.eu／.ca 账号不受支持一点亦不在已收资料中）；12-02 Plus 开放的中外媒体复述均不收（TechRepublic、PYMNTS、ITmedia AI+、窓の杜、Gadgets360、财联社、INSIDE、ijiwei、blog.code-tw 等）；ZDNET 11-18 免费档限制数字一文仍未找到有效链接与快照）；2026-12-03（10:16 轮次：新收 2 篇——官方 1 篇（dots 隐私中心，12-02 与 Plus 开放同步推出）、媒体 1 篇（The Verge 12-02《OpenAI just dropped the cost of Dots by $80 a month》，首次定位到原文地址、直接下载取全文）；官方文档更新 1 篇（learn meet-dots 开放范围一节：Pro 与 Plus 改为在受支持的 ChatGPT 地区提供、包括 EEA/英国/瑞士，Plus 逐步推出、符合条件的账号可能尚未获得访问权限；按原文更新规则覆盖 original.md、删旧译文改回待翻译）；learn 其余 8 页比对无实质变化；帮助文章 20001530/20001554/20001654 比对无实质变化，20001529 仍无 original.md、未比对；What's new 首页仍停在 11-17 GPT-6.2，无 11-16–20／11-23–27／11-30 周汇总；发布说明 12-02 四条中三条已收，新增「An updated ChatGPT mobile experience」全文不提 dot，不收，12-01 与 11-30 条目均与 dots 无关，三条已收条目文字无变化（Wayback CDX 本轮返回空，以直接下载核对）；论坛 12-02–12-03 Dots 分类新帖 13 篇均不收（VeitB 1424021 为版主转帖官方 12-02 公告，原文已收；1424333 的 GPT-6.2 拒传问题在用 dots 之前已存在；其余为 bug 报告、功能请求与用法讨论）；The Verge 11-20 Plus 小范围测试报道为已收 9to5Mac 的重复报道，不收；ZDNET 11-18 免费档限制数字一文仍未找到有效链接与快照）；2026-12-02（22:16 轮次：新收 8 篇——官方 7 篇（发布文、系统卡、发布说明 3 条、Holiday Extras 客户故事、Salesforce ChatGPTforce 公告）、媒体 1 篇（TechCrunch 12-02）；官方帮助页更新 2 篇（20001530 入门页：Plus 全面开放、EEA/英国/瑞士覆盖、新增 Plus 排查与转套餐一节、Activity 视图、1Password 登录代填；20001654 Wallet 页：扩展至美国 Plus/Pro、银行验证 FAQ 新增），两页均按原文更新规则覆盖 original.md、删旧译文改回待翻译；20001554 工作区管理页比对无实质变化；learn getting-started、controls、channels（即 message-your-dot）三页比对无实质变化；What's new 首页最新仍为 11-17 GPT-6.2，无需处理；The Verge《OpenAI just dropped the cost of Dots by $80 a month》未定位到原文地址（多轮检索只见聚合转载，Wayback 尚无快照），本轮不收；Holiday Extras 页实际日期为 11-16（非简报所称 12-02），已按页面日期落页；openai.com 本轮可直接下载（此前 403）；发布说明 Wayback 尚无含 12-02 一节的快照，3 条以直接下载存档；系统卡表 1 数据行由脚本加载、静态页面未给出，已标无法获取）；2026-12-01（22:16 轮次：官方帮助页更新 2 篇——20001554 工作区管理页删除两处「saved cost tier」（个人 dot 清单与审计日志），20001654 Wallet 页借记卡 FAQ 改写（部分美国发行借记卡可用，Chase 借记卡除外）；两页均按原文更新规则覆盖 original.md、删旧译文改回待翻译；learn 9 页文档比对无实质变化；What's new 首页仍停在 11-17 GPT-6.2，无 11-16–20／11-23–27／11-30 周汇总；发布说明 11-30 快照最新仍为 11-23 GPT-6.2 条目，无新 dots 条目；20001530 仅 Updated 时间滚动、无实质变化；论坛 11-30–12-01 新帖均为 bug 报告、功能请求与用法讨论，无模型相关实测观察；ZDNET 11-18 文仍未找到有效链接）；2026-12-01（10:16 轮次：无新资料；What's new 首页仍停在 11-17 GPT-6.2，无 11-16–20／11-23–27／11-30 周汇总；learn 9 页文档比对无实质变化；帮助文章 20001530／20001554 无实质变化；发布说明新增 11-30「Find live events」与 dots 无关；论坛仅 1 新帖（Windows 粘贴 bug）；ZDNET 11-18 文仍未找到有效链接与快照）；2026-11-30（22:16 轮次：新收 3 篇——官方帮助页更新 2 篇（20001530 入门页：Plus 逐步开放、Enterprise 免费至 2027-01-13、2027-01-14 起计费；20001554 工作区管理页：新增个人 dot 管理与计费启停规则）、媒体 1 篇（Android Authority 11-27 Android 拆解，dots 锁屏可用/设为默认助手，未发布代码）；两篇旧帮助页原先无 original.md（早期直接翻译），本次按本轮任务明确指令重做为全文存档+待翻译，旧译文由 git 保留；口径差异：11-10 轮次记录的 What's new 称 Enterprise「11-18 起计费」，与帮助页现文 2027-01-14 起计费不一致，以现文为准，已记入 dateNote）；2026-11-30（10:16 轮次：新收官方 2 篇——发布说明 11-19「New mobile experience for ChatGPT」「Health on Android, desktop, dots and sites」两条 dots 条目，Wayback 终于有 200 快照（11-19、11-20、11-29 均有），按节选收；11-20「ChatGPT Space」条目只一句提到 dot，不收；What's new 首页仍停在 11-17 GPT-6.2，无 11-16–20／11-23–27 周汇总；learn 文档 9 页比对无实质变化；help.openai.com 直连本轮返回 200 与完整页面（此前 403/301）；ZDNET 11-18 文仍未找到有效链接）；2026-11-29（22:16 轮次：无新资料；What's new 首页仍停在 11-17 GPT-6.2，无 11-16–20／11-23–27 周汇总；learn 文档 9 页比对无实质变化（差异均为界面示意组件展开噪声；dots-security 的「Sign in to continue」仍为 Blossom Bank 登录表示例伪影）；发布说明 11-19–20 三条 dots 条目 CDX 复查仍无可用快照（11-01–11-29 仅一条 301 捕获 20261112165020）；论坛 11-28–30 新帖均为 bug 报告与功能建议；ZDNET 11-18 文仍未找到有效链接）；2026-11-29（10:16 轮次：无新资料；What's new 首页仍停在 11-17 GPT-6.2，无新 dots 条目；learn 文档 9 页比对无实质变化；发布说明 11-19–20 三条 dots 条目仍无 Wayback 快照；ZDNET 11-18 文仍不收；媒体均为 11-19 Plus 测试事件的重复报道，已收 9to5Mac）；2026-11-28（22:16 轮次：补收媒体 1 篇 ★——9to5Mac 11-19，Plus 用户开始测试 dots、Business Standard 全面开放；发布说明 11-19–20 三条 dots 条目一手全文暂取不到（Wayback 11-19 后无快照），记入报告待下轮；ZDNET 11-18 免费档限制数字无快照、二手规则需用户同意，本轮不收）；2026-11-28（10:16 轮次：无新资料；What's new 首页仍停在 11-09–13 周，论坛检索未见模型切换相关新帖）；2026-11-28（美东；增量：官方 5 篇——ChatGPT Wallet 发布文、帮助文章 20001654、发布说明 11-13 条目，What's new 首页 11-09–13 周「自定义指令」与补收的 10-12–16 周「iOS 小组件与快捷指令」；媒体、社区 0 篇）；2026-11-10（增量：What’s new 11 月 2–6 日周汇总 1 篇，全文就是一条 dots 更新：GPT-6.1 Terra 成为驱动模型之一、Enterprise/Edu/Healthcare 可开启、11-18 起计费）；2026-11-06（对照旧笔记补收社区 1 篇：Cyera）；2026-11-05（第一轮完成：官方、媒体、社区）。第二轮起按新流程：原文存 `original.md`，资料页只写摘要与保留理由，不翻译 |
| 页面格式 | 与所有产品一致，见 collect-sources 的 source-page.md「页面正文」。第一轮直接翻译的旧页面已于 2026-11-06 补上内容摘要、保留理由和分隔线（用户 2026-11-06 要求）；其中 learn.chatgpt.com 的 9 页文档已于 2026-11-28 补存 `original.md` |
| 实测材料 | 用户确认没有（2026-11-05） |

## 收录范围

产品名在官方文档中写作小写的「dots」，单个称「your dot」。只收 dots 产品本身的资料。

| 资料 | 是否收录 |
| --- | --- |
| dots 的发布、帮助文档、learn.chatgpt.com 上的 dots 文档、安全设计 | 收录 |
| 企业文档中专门针对 dots 的页面：dots-security、dots-admin-guide、cloud-local-access（标题含 dots） | 收录 |
| ChatGPT Work 的通用企业文档（agent-security、chatgpt-work-cloud-security、chatgpt-work-local-security、usage-and-cost 等） | 不收：几乎不涉及 dots |
| 模型资料（GPT-6 Astra、GPT-6.1 Terra 的发布文与系统卡） | 按 collect-sources 的「模型资料的收录原则」逐篇判断；dots 文档写明 dots 会在不同工作部分调用不同模型。判断结果见下文「逐篇判断」 |
| ChatGPT 发布说明 | 只按「节选」收其中的 dots 条目，每条一页，date 取条目所在日期 |
| Codex、ChatGPT Work、ChatGPT agent 本身 | 不收 |

## 官方渠道

| 渠道 | 地址 | 内容 | 抓取方法 |
| --- | --- | --- | --- |
| ChatGPT Learn 文档 | `learn.chatgpt.com/docs/dots`、`/docs/dots/<子页>`；同一页面也可经 `/codex/dots/...` 和 `developers.openai.com/codex/dots` 访问 | 用户文档 6 页：认识 dots、入门、任务与记忆、控制、计算机与应用、消息渠道 | 直接下载；`sourceUrl` 用 canonical 的 `/docs/...` 地址，其余写入 `altUrls` |
| ChatGPT Learn「What's new」 | `learn.chatgpt.com/docs/whats-new/dots-<月>-<日>-2026`；栏目首页 `/docs/whats-new` | dots 专稿（每篇一页）；另有每周汇总和 DevDay 页 | 直接下载；每周汇总与 DevDay 页中的 dots 部分只是专稿和发布文的摘要，不收。**有些周只在栏目首页写一个周标题和几条条目，没有周汇总页（地址 404）**：每轮都要抽取首页，按周标题逐条看 dots 条目，没有专稿的按「节选」收，`sourceUrl` 用首页加周锚点（如 `#november-9-13-2026`），date 取该周第一天（2026-11-28 发现 10-12–16 周的条目此前漏收） |
| ChatGPT Learn 企业文档 | `learn.chatgpt.com/codex/enterprise/<页>` | dots-security、dots-admin-guide、cloud-local-access | 直接下载 |
| OpenAI 官网 | `openai.com/index/` | 发布文、安全文、DevDay 回顾、模型发布 | 直接下载和网页抓取工具都返回 403；改用 Wayback 快照（见 collect-sources 的 source-page.md） |
| 帮助中心 | `help.openai.com/en/articles/<编号>`；有官方简体中文版 `/zh-hans-cn/` | 入门 20001530、隐私安全 FAQ 20001529、工作区管理 20001554、ChatGPT Wallet 20001654；发布说明中的 dots 条目；移动端新体验指南 20001723 | 直接下载和网页抓取工具此前都返回 403，改用 Wayback 快照；2026-11-30 起直连返回 200 与完整页面，发布说明仍以快照存档（固定版本）。发布说明（6825453）的快照用 `id_` 地址下载时返回 gzip 压缩内容，curl 要加 `--compressed` 或下载后 `zcat`，否则 extract.py 报 `NoneType` 错误（2026-11-28）；11-19 之后有 200 快照（11-19、11-20、11-22、11-23、11-24、11-26、11-27、11-28、11-29），11-19 条目 11-19 20:16 快照已有 Health、尚无移动端新体验，11-20 23:43 快照已有两条 |
| 部署安全中心 | `deploymentsafety.openai.com` | 模型系统卡 | 直接下载 |
| 开发者社区 | `community.openai.com`，有「Dots」分类；搜索接口 `/search.json?q=...`，帖子 `/t/<id>.json` | 用户的 bug 报告、功能请求；OpenAI_Support 的回复；版主 VeitB（Leader，非员工）转帖官方更新 | 直接下载；用户主页 `/u/<name>.json` 的 `title` 可区分「OpenAI Staff」与社区版主 |

## 社区论坛的收录规则

community.openai.com 的 Dots 分类帖子量大，以 bug 报告和功能请求为主。用户 2026-11-04 决定：

- 只收与模型原则直接相关的帖子，即用户实测观察到 dots 运行时使用了哪个模型、模型如何切换的帖子。归 `community/`，收录说明写明作者身份、有无官方回复。
- 其余 bug 报告、功能请求一律不收，即使其中透露了实现机制（工具名、授权规则、子智能体上限等）。这类机制等媒体或研究者写成文章后再收。
- 版主或员工转帖的官方更新不收，改收原始出处。

已判断的帖子：

| 帖子 | 判断 |
| --- | --- |
| rabbitdaisuke「OpenAI is A/B testing a downgrade of dots to GPT-6.1 Sol Low」（10-16，1406784） | 收 |
| cryptocean「Written dot-to-Work instructions blocked as untrusted delegated authorization」（10-19，1407667） | 不收：机制类 bug 报告 |
| SylvesterX「Subagent Limits, Task Cleanup, and Permission Recovery Issues」（10-01，1402568） | 不收：机制类 bug 报告 |
| 2018wzh「Dot cannot resume after safety pause: HTTP 409」（10-02，1402937） | 不收：bug 报告 |
| speedbot「Verifying ChatGPT Dot provenance in MCP requests」（10-02） | 不收：提问，无回复 |
| theweathersobreezy「Scaling Dots to 1B users & some tips」（10-27） | 不收：功能建议 |

## 媒体与社区检索

- 英文检索词：`OpenAI dots agent`、`ChatGPT dots always-on agent`、`"your dot" ChatGPT`
- 中文检索词：`OpenAI dots 智能体`、`ChatGPT dots`
- 「dots」是常见词，检索时要带上 OpenAI 或 ChatGPT。
- Reddit 直接访问返回 403，Wayback 快照只有空壳页；值得收的帖子请用户在浏览器中复制正文保存，并提供作者与发帖日期。

## 媒体与社区的判断记录

已收的不再列出（以 `sourceUrl` 去重）。以下是判断过、没有收或待处理的，避免下一轮重复判断。

| 资料 | 判断 |
| --- | --- |
| TechCrunch、TechRadar、BGR、PYMNTS、Decrypt、INSIDE（繁中）等发布报道 | 不收：复述发布文；发布报道只收 CNBC 直播稿中的 dots 条目（有 Altman、Friar 原话） |
| WIRED「OpenAI’s Dots Are Always-On AI Agents」（09-29） | 不收：复述发布文，新信息仅订餐演示与短信候补名单 |
| WIRED「The Battle to Be Your Personal AI Agent Is Here」（09-30） | 跨产品，已在 industry 建仅链接页 |
| GPT-6.1 Astra 被搁置（WSJ 一手，Engadget、Yahoo、Zvi、The Hacker News、CNBC 转述） | 不收：报道称该模型原计划用于 ChatGPT 与 Codex，未说明与 dots 的关系；把两者挂钩的只有 SEO 站点 |
| IT之家「dots 首次公开演示卡壳」（经凤凰网） | 不收：现场事件短讯，不涉及技术实现 |
| Flavio Copes「A deep dive into OpenAI dots」 | 不收：逐节复述官方文档，无实测 |
| cedrickchee 的 GitHub gist「I tried OpenAI Dots」 | 不收：简短观点，实测信息只有一条（云端计算机为 Linux，预装 Blender） |
| The Neuron「My First Day With OpenAI Dots」（Corey Noles） | 不收：主观体验为主，技术细节转引官方文档 |
| preuve.ai、ai.joaoqueiros.com（Pat Simmons 视频转写）、animaapp、aiagentslibrary、orcarouter、explainx、mindstudio、eesel、composio、datacamp、promptessor、beam.ai 等 | 不收：营销、聚合或 SEO 站点 |
| The Information「OpenAI Announces ‘Dots’ Agents」简报 | 不收：付费墙（403），无法读取 |
| future-stack-reviews.com「ChatGPT Dots, Tested」（Takashi Fujino，10-09） | 已收节选：页首测试概况与第 05、06、10 节（用户 2026-11-04 决定）；其余各节是模板、FAQ 与文档转述 |
| X 用户 ChrisUniverse 的「dot 擅自给市政府发邮件」帖（2026-10-02） | 不收：没有实证（一手帖无法读取，只有 orcarouter、explainx 转述，OpenAI 未确认），按 collect-sources 的「没有实证的说法」规则处理（用户 2026-11-04 决定） |
| WIRED「OpenAI Is Developing a ‘Persistent’ AI Agent」（Maxwell Zeff，2026-08-27） | 不收：报道 Codex CLI 中测试的「Persistent mode」与 proactivity 提示词，全文未提 dots，也没有来源说明两者关系（用户 2026-11-05 决定）；日后官方或媒体确认 dots 源自该功能时再收 |
| APPSO 公众号原文「用了几天 ChatGPT 的 Dot……」（2026-12-13，用户 2026-12-14 发来） | 已用原文替换 12-13 依据的 AITNT 转载（`2026-12-13-appso-dot-cross-window-test`），AITNT 地址记入 altUrls |
| 多边形牧师KK君「用了几天 Dot，我才明白 Personal Agent 和通用 Agent 差在哪」（KK，2026-12-08，用户 2026-12-14 发来） | 不收：实测只有「每天 8 点盯创新创业大赛」一个场景，其余是 OpenAI 帮助中心的 Custom rules 教程与 TechCrunch 访谈转述 |

## 对照旧笔记的判断（2026-11-06）

旧笔记 learning-ai-agent 的 dots 部分引用而本笔记没有的来源，逐条判断如下（上文已判断的 1407667、changelog、explainx、aiagentslibrary 不重复）：

| 资料 | 判断 |
| --- | --- |
| Cyera「Dots: A Double-Edged Sword in the Workplace」（Yaakov Shpigelman，2026-10-14） | 收入 community：安全研究团队的一手检查，列出约 270 个工具和云端电脑的隔离层次（Debian 13、Kata 虚拟机、bubblewrap、HTTP 代理） |
| 社区论坛 VeitB「Dots received another round of updates」（10-13，1405896） | 不收：版主转帖。内容（手机端创建、Codex 接续、编辑 Scheduled Tasks、一批修复）在已收的 What's new 专稿和 ChatGPT 发布说明快照中都没有，原始出处未找到；找到后改收原始出处 |
| GitHub openai/codex issues 55795（Windows 上 Dots 入口消失）、56358（云端 HTTPS 代理证书不含 IPv4 SAN） | 不收：bug 报告，按社区论坛规则处理 |
| 澎湃新闻「首秀演示意外卡壳」 | 不收：与 IT之家同一事件短讯 |
| Medium @aiindustrytoday「OpenAI says 1 million dots are working for users」 | 暂不收：原站返回 Cloudflare 验证页；聚合型账号，一百万这个数字的一手出处待查 |

## 已知问题

### learn.chatgpt.com

- 页面不标日期，也没有结构化日期，`date` 取收集日期。
- 页面夹带界面示意组件（模拟聊天、浏览器、Slack 窗口），抽取后是零散文字，在 `original.md` 中整理为「（界面示意：……）」段落。
- 示例提示在页面中以卡片和可复制文本各出现一次，只保留一次。
- 页内相对链接 `/codex/...` 改为 `https://learn.chatgpt.com/codex/...`。
- 图片在 `/images/codex/dots/` 下，直接下载。

### /tmp 空间

- `/tmp` 是 512M tmpfs，12 个产品并行收集时各建 venv（每份约 40M）会把它占满；2026-11-30 轮次中途报 `No space left on device`，删了 venv 与 HTML 缓存才继续。抽取环境可复用系统 Python 与已装依赖，或把缓存放家目录。

## 逐篇判断

| 资料 | 结论 | 理由 |
| --- | --- | --- |
| GPT-6 Astra 系统卡（deploymentsafety.openai.com/gpt-6-astra） | 节选收第 12 节「Dots」 | 2026-09-29 新增的 dots 专章，评估 dots 运行框架、时间预算、确认策略与自动审查；正文其余部分是模型本身的评估，不收 |
| GPT-6.1 Terra 发布文 | 不收 | 全文不提 dots |
| DevDay 2026 回顾 | 不收 | 20 多条公告中 dots 只有一条两句话，内容与发布文开头重复 |
| 发布说明「Meet your dot」（09-29）与「Texting your dot」（10-28） | 节选收 | 前者含首月用量不计额度的说明；后者是短信功能上线，含第三方服务商 Linq |
| 系统卡正文中的模型评估、Sol、Luna 附录 | 不收 | 模型资料，与 dots 无直接关系 |
| learn.chatgpt.com/docs/changelog | 不收 | 正文没有 dots 条目，只在导航中出现 |
| What's new 专稿 dots-october-9-2026、dots-october-28-2026 | 收 | 官方更新；10-28 篇比发布说明多出渠道选择与批准链接的说明 |
| 社区论坛 VeitB「Fresh dots updates」（10-09） | 不收 | 版主转帖，原文即 What's new 专稿 |
| 社区论坛 VeitB「Dots are now available in the EU on Business and Enterprise plans」（10-28） | 不收 | 转引 X 上 Thomas Ricouard 的帖子；learn 文档 Access 一节已写明 Business Premium 与 Enterprise「正在全球推出」 |
| 社区论坛 vc-openai「About the Dots category」 | 不收 | 分类说明，无内容 |

系统卡页面是单页长文，正文链接用 `#section.N` 锚点和 `/gpt-6-astra/<章节>` 路径，收录时都改为 `https://deploymentsafety.openai.com/...` 绝对地址；图在 `/data/eval-sets/gpt-6-astra/assets/images/dots-N.png`，可直接下载。

## 2026-11-10 增量收集

12 个产品在同一会话里一次跑完（用户 2026-11-10 要求；「一个产品一个会话」的规则保留）。

| 资料 | 判断 |
| --- | --- |
| What’s new「November 2–6, 2026」 | 收：本周没有 dots 专稿，周汇总全文就是 11-04 的 dots 更新。今后周汇总里的 dots 条目没有对应专稿时，按官方资料收（整页只有 dots 时收全文，否则节选） |
| learn.chatgpt.com 的 dots 文档 6 页与企业文档 3 页 | 待用户决定：第一轮直接翻译的旧页面没有 `original.md`，无法自动比对；周汇总提到的 Terra、iOS 通知回复、标注、Enterprise 预览与计费都链接到这些文档，很可能已更新。要更新需按新流程补存 `original.md` 并重译 |
| GPT-6.1 Terra 发布报道（BleepingComputer、InfoWorld 等，10-26/27） | 不收：模型发布，不提 dots |

## 命名约定

- learn.chatgpt.com 的文档 slug 以 `docs-` 开头，例如 `2026-11-05-docs-meet-dots`。
- 帮助中心文章 slug 以 `help-` 开头。
- What's new 专稿 slug 以 `docs-whats-new-` 开头，日期取 slug 中的日期。
- 发布说明节选 slug 以 `relnotes-` 开头，例如 `2026-10-28-relnotes-texting-your-dot`。

## 2026-11-28 增量收集

| 资料 | 判断 |
| --- | --- |
| OpenAI「Introducing ChatGPT Wallet」（11-13） | 收：dots 代用户付款的官方发布文；目前 Wallet 只在 dots 中推出 |
| 帮助中心「Making purchases with ChatGPT Wallet」（20001654） | 收：写明只能在 dot 对话中使用，含添卡、批准、管理与 FAQ |
| 发布说明 11-13「Introducing ChatGPT Wallet」 | 节选收：按发布说明条目惯例；含「批准不等于下单成功」的提醒 |
| What's new 首页 11-09–13 周「Set custom instructions for your dot」 | 节选收：没有专稿和周汇总页 |
| What's new 首页 10-12–16 周「Open your dot from iOS widgets and Shortcuts」 | 节选收（补收）：没有专稿和周汇总页，此前漏收 |
| What's new「GPT-6.2」（11-17，gpt-62-astra-sol） | 不收：模型发布，全文不提 dots |
| 发布说明 11-10「Retiring Advanced and Standard Voice」「Business Hub」、11-16 Clinicians | 不收：与 dots 无关 |
| Commerce Partner Playbook（developers.openai.com/commerce） | 不收：面向商家的 Wallet 接入指南，不专讲 dots（用户 2026-11-28 决定） |
| Android Authority、9to5Mac、TestingCatalog、gori.me、TechNews 科技新报、品玩、IT之家（经凤凰网）等 Wallet 报道 | 不收：复述发布文；品玩称 Wallet 也支持 ChatGPT Work 与 Codex，与帮助文章「只在 dot 对话中可用」相反 |
| pasqualepillitteri.it「ChatGPT Wallet Is the Missing Piece for OpenAI's dots」等多语种版本 | 不收：发布前的推测文 |
| 社区论坛「Is GPT-6.2 Extra High Actually Thinking?」（11-24，1419981） | 不收：讨论的是 ChatGPT 中的 GPT-6.2，只有一条回复主观提到 dots 子智能体「像 instant」，没有观察到具体模型 |
| 社区论坛「Feature request: Show the model used by each Dot and let me choose it」（11-27，1421573） | 不收：功能请求；作者明确说无法确认 dot 用了哪个模型 |
| 社区论坛 11-07 以后的其余 Dots 帖子（停止响应、Windows 无法续接、语音通话、唤醒词等） | 不收：bug 报告与功能请求 |
| learn.chatgpt.com 的 dots 文档 6 页与企业文档 3 页 | 已按新流程重做（用户 2026-11-28 决定）：9 页都补存 `original.md`、`fidelity` 改为「全文」。7 页有实质变化，旧译文删去、改回「待翻译」、摘要按新版重写；getting-started、cloud-local-access 比对后没有实质变化，保留译文。主要变化：Microsoft Teams 渠道从所有页面撤下；短信扩到加拿大、墨西哥；可连多台电脑；新增自定义指令、页面与文件标注、iOS 分享回复；Access 加入 Plus 与 Business Standard，企业版 11-18 起默认开启；安全页撤下「OpenAI 如何评估模型安全防护」整节，存储驻留加入阿联酋；Wallet 写进控制、安全、管理员三页。每页的具体变化记在 `dateNote` |
| Commerce Partner Playbook | 不收（用户 2026-11-28 决定） |

今后这 9 页的比对：抽取新版存为临时文件，与 `original.md` 做 diff；有新增或改写时按 source-page.md 的「原文更新」处理。界面示意组件的整理方式会让 diff 出现噪声，先看标题列表和 Teams、套餐、地区这类关键词的变化。

## 2026-11-29 增量收集

| 资料 | 判断 |
| --- | --- |
| What's new 首页 | 无新 dots 条目：最新仍为 11-17 GPT-6.2（已判不收），11-09–13 周「自定义指令」与 10-12–16 周「iOS 小组件」已收，无 11-16–20 / 11-23–27 周汇总 |
| learn.chatgpt.com 的 dots 文档 6 页与企业文档 3 页 | 比对无实质变化：9 页标题列表与 Teams、套餐、地区、Wallet 等关键词均与 2026-11-28 存档一致；diff 差异全部是抽取噪声（相对/绝对链接、界面示意组件的展开方式）；dots-security 多出的「Sign in to continue」标题是 Blossom Bank 登录表示例的抽取伪影，非新增章节 |
| 发布说明 11-19–20 三条 dots 条目 | 仍取不到：CDX 复查 11-01–11-29 无任何快照（此前可用的 20261118015603 也未在本次 CDX 返回中出现）；直连 help.openai.com 返回 301 空响应。继续待下轮 |
| ZDNET 11-18 免费档限制数字一文 | 仍不收：本轮未找到该文有效链接与快照，一手全文仍不可读，二手规则需用户同意 |
| Engadget「OpenAI is testing Dots personal agents on its $20 per month Plus tier」（11-19） | 不收：与已收 9to5Mac 11-19 同一事件的重复报道（Tibo X 帖：Plus 小范围测试、Business Standard 全面开放），无新增信息 |
| IT之家「OpenAI 邀部分 Plus 用户体验 dots，移动版 ChatGPT 将为其设独立标签页」（11-20） | 不收：同事件重复报道；其中移动端新体验（dot 独立标签页）细节转述自发布说明 11-19「New mobile experience for ChatGPT」条目，待该条目一手全文可取时再收，不单独收二手稿 |
| economy-media.com、remio.ai 的 11-19 事件报道 | 不收：同事件重复报道；economy-media 明确注明「first reported by Engadget」；remio 为 AI 生成的分析式复述 |
| dev.to「OpenAI DevDay 2026: Dots, GPT-6.1 Sol, Ultrafast」（Paullovelace，约 11-26） | 不收：DevDay 复述稿，日期混乱（称 DevDay 2026 为 11-24，实为 09-29 发布），无新信息 |
| gmelius.com「Everything You Need to Know About Dots by ChatGPT」 | 不收：无实测的汇总指南，复述官方文档与发布信息 |
| explainx.ai「ChatGPT Dots Mobile Tab: Plus & Business」（11-19 事件） | 不收：聚合站，已判不收；内容为发布说明条目与 Tibo 帖子的综合转述，无实测 |
| 社区论坛 11-25–11-27 新帖：1420952 自定义动画头像功能请求、1420930 Dot 卡住、1421777「把 Dot 当包挂件」 | 不收：功能请求与 bug 报告；1421777 为趣味建议帖 |
| 社区论坛 11-20–11-22 帖子：1418587「Dot 只创建了 Cloud 标注的 Codex 任务」（实测观察）、1418663 Dot 无响应、1419517 Dot 能读本地 Codex 线程但不能发消息 | 不收：机制类观察与 bug 报告，非模型相关，按社区论坛规则处理 |

## 2026-11-29（22:16 轮次）增量收集

| 资料 | 判断 |
| --- | --- |
| What's new 首页 | 无新 dots 条目：最新仍为 11-17 GPT-6.2（已判不收），无 11-16–20／11-23–27 周汇总 |
| learn.chatgpt.com 的 dots 文档 6 页与企业文档 3 页 | 比对无实质变化：9 页标题列表与 Teams、套餐、地区、Wallet 等关键词均与 2026-11-28 存档一致；controls、computers-and-apps、dots-admin-guide、cloud-local-access 四页逐行一致；其余五页差异全部是界面示意组件的展开噪声；dots-security 多出的「Sign in to continue」标题仍是 Blossom Bank 登录表示例的抽取伪影 |
| 发布说明 11-19–20 三条 dots 条目 | 仍取不到：CDX 复查 11-01–11-29 仅一条 301 捕获（20261112165020，无内容）；available 接口最近快照仍为 2026-09-11。继续待下轮 |
| ZDNET 11-18 免费档限制数字一文 | 仍不收：本轮检索仍未找到该文有效链接与快照，一手全文仍不可读 |
| trackfuture.ai、shorty-news.com、aiagentsdirectory 简报的 11-19 Plus 测试事件报道 | 不收：与已收 9to5Mac 11-19 同一事件的重复报道，无新增信息 |
| clawcall.dev「OpenAI dots on ChatGPT Plus: Phone Calls」（11-21，11-28 更新） | 不收：第三方通话插件厂商自家产品页，借 Plus 测试事件推销自家插件；其中帮助页关于 Plus 逐步开放的说法与已收官方文档一致，无新一手材料 |
| hey-julia.de「What Are ChatGPT Dots? A Guide for Small Business Owners」 | 不收：无实测的汇总指南，复述官方文档与发布信息 |
| 社区论坛 11-28–11-30 新帖：1422823 Dot 失去 Windows 端 Computer Use 能力、1422681「Living Desktop」设想、1422133 Dot 浏览器内缺应用栏、1421848 图片相关 bug | 不收：bug 报告与功能建议 |
| 社区论坛 1421777、1421573（11-27） | 不收：已判不收（趣味建议帖、功能请求），见 11-29 轮次记录 |

## 2026-11-30 增量收集

| 资料 | 判断 |
| --- | --- |
| 发布说明 11-19「New mobile experience for ChatGPT」 | 节选收：dot 获移动端独立标签页；Pro 18+ 优先、一小部分 Plus 用户可见；排除 EEA、英国、瑞士、韩国。11-19 20:16 快照尚无此条，11-20 23:43 快照已有；取 11-29 05:28 快照存档，条目末尾多一行指向帮助文章 20001723 的链接 |
| 发布说明 11-19「Health on Android, desktop, dots and sites」 | 节选收：Health 扩展到 dots，dot 可据 Health Connect 与医疗记录给出主动建议；Health 向美国 Free、Go、Plus、Pro 开放，dots 仍限 Pro。11-19 20:16 快照已有，文字与 11-29 快照一致 |
| 发布说明 11-20「ChatGPT Space is rolling out to Plus」 | 不收：全条只一句提到 dot（可邀请 dot 协作），按 tracking.md「只顺带一句提到」规则处理，列入报告由用户判断 |
| 发布说明 11-23「GPT-6.2, now in the chat tab」 | 不收：模型发布，全文不提 dots |
| 帮助文章 20001723「Using the new experience in the ChatGPT mobile app」 | 不收：移动端新体验通用指南，全文只一句提到 dot（有 dot 选它的标签页），同上按「只顺带一句提到」处理 |
| What's new 首页 | 无新 dots 条目：最新仍为 11-17 GPT-6.2（已判不收），无 11-16–20／11-23–27 周汇总。注意首页「November 2–6, 2026」一节的 data-anchor-id 是「november-26-2026」，不要误认为新增了 11-26 的周 |
| learn.chatgpt.com 的 dots 文档 6 页与企业文档 3 页 | 比对无实质变化：9 页标题列表与 Teams、套餐、地区、Wallet 等关键词计数均与 2026-11-28 存档一致；dots-security 多出的「Sign in to continue」标题仍是 Blossom Bank 登录表示例的抽取伪影 |
| 帮助中心直连 | 新发现：本轮 curl 直连 help.openai.com 返回 200 与完整页面（684 KB，含 11-19 条目），此前为 403/301。发布说明仍以 Wayback 快照存档（固定版本），不再默认断言直连不可用 |
| Neowin、AIBase、IT之家、钛媒体 11-20 移动端改版报道 | 不收：同一事件的重复报道与分析评论；官方发布说明条目已收，无新一手信息 |
| datastudios.org「ChatGPT dots reach Business Standard and a Plus test」 | 不收：二手整理；核心事实（Plus 测试、Business Standard 开放）已由已收 9to5Mac 与本轮官方条目覆盖；另指出截至 11-21 官方文档仍未列出新档位 |
| Engadget 11-19 Plus 测试报道、explainx.ai 移动端页 | 不收：已判过（同一事件重复报道／聚合站） |
| tailkits、aiassistantlist、museaicodes、squad.so 的 dots 指南／定价页 | 不收：AI 生成的案头整理／目录站，无实测（tailkits 自述未创建 dot）；aiassistantlist 11-20 更新版仍写 Plus 无 dot，已过时 |
| dev.to、clawdbytes、clauneck、aireport、ailearningresources、blumify 的 DevDay 2026 复述稿（称 DevDay 为 11-24） | 不收：9 月 29 日主题演讲的复述，无新 dots 信息；日期有误——Simon Willison 直播帖 URL 与内容均为 2026-09-29，证实 DevDay 2026 在 9 月 29 日，11-24 之说不成立 |
| Simon Willison「OpenAI DevDay 2026 live blog」（09-29） | 不收：窗口外（09-29），且 dots 发布内容已有官方发布文与 CNBC 直播稿覆盖 |
| ZDNET 11-18 免费档限制数字一文 | 仍不收：本轮检索仍未找到该文有效链接与快照，一手全文仍不可读 |
| 社区论坛 11-26–11-30 新帖：1422878 跨产品自主协作提问、1423042 Windows 端 HTTP 预览缺失、1422809「Silos of Brilliance」随笔、1421036 建 dot 失败、1422823 Windows 端无法粘贴、1422932 Codex 语音按钮拨 dot、1422342／1422350 Dota 2 教练功能请求、1421267 Chat 与 Work 合并反馈 | 不收：提问、bug 报告、功能请求与观点文，均无模型相关实测观察 |

## 2026-12-01 增量收集

| 资料 | 判断 |
| --- | --- |
| 帮助文章 20001554「Manage dots in ChatGPT workspaces」 | 原文更新：删除两处「saved cost tier」——个人 dot 清单不再列出已保存费用档位，审计日志不再记录费用档位变更；其余内容无变化。按原文更新规则覆盖 original.md、删旧译文改回待翻译、摘要与 dateNote 已更新；updatedAt 2026-12-01（页面显示「Updated: 7 hours ago」） |
| 帮助文章 20001654「Making purchases with ChatGPT Wallet」 | 原文更新：借记卡 FAQ 改写——「部分美国发行的借记卡可用，但 Chase 借记卡除外」（旧版称不支持借记卡，须用符合条件的美国发行信用卡）；其余内容无变化。按原文更新规则覆盖 original.md、删旧译文改回待翻译、摘要与 dateNote 已更新；updatedAt 2026-12-01（页面显示「Updated: 9 hours ago」）；本轮起直接下载，不再用 Wayback 快照 |
| 帮助文章 20001530「Getting started with your dot」 | 无实质变化：仅「Updated: 12 hours ago」变为「9 hours ago」，正文句子级比对一致 |
| 帮助文章 20001529「Dots privacy, security and safety FAQs」 | 本轮未比对：该页为早期直接翻译、无 original.md 存档，按 skill 规则原文更新时不自行重做，留待用户决定 |
| learn.chatgpt.com 的 dots 文档 6 页与企业文档 3 页 | 比对无实质变化：标题列表与 Teams、套餐、地区、Wallet 等关键词均与 2026-11-28 存档一致；新增词全部是界面示意组件的模拟文字（Alfred、Blossom Bank 登录示例等）；dots-security 多出的「Sign in to continue」仍是 Blossom Bank 登录表示例的抽取伪影 |
| What's new 首页 | 无新 dots 条目：最新仍为 11-17 GPT-6.2（已判不收），无 11-16–20／11-23–27／11-30 周汇总 |
| 发布说明（6825453）11-30 快照 | 无新 dots 条目：最新一节为 11-23「GPT-6.2, now in the chat tab」（全文不提 dots）；11-19、11-20 两条已收条目文字无变化；11-20「ChatGPT Space」条目仍只一句提到 dot |
| ZDNET 11-18 免费档限制数字一文 | 仍不收：本轮两次检索均未返回 ZDNET 结果，未找到该文有效链接与快照，一手全文仍不可读 |
| 社区论坛 11-30–12-01 新帖：1423716 业务流程自动化用法讨论、1423503 iPhone 语音打断、1423696 账号级开关功能请求、1423730 QUO 集成反复提示、1423313 异常活动报错、1423397 语音通话中断、1423147 不显示工具调用 | 不收：bug 报告、功能请求与用法讨论，均无模型相关实测观察 |
| agentpedia.codes「Claude Duet vs Grok Bot vs Meta Muse vs ChatGPT Dots vs Gemini Intelligence」（约 11-30） | 跨产品比较，属 industry 范围，dots 本轮不收，见轮次报告（供 industry 处理） |
| botsdothat.com「How to use ChatGPT dots」（12-01） | 不收：案头整理的使用指南，自述事实来自官方帮助页，无实测 |
| nrb.bg「After texting push, OpenAI reportedly adds Dots app tab」（11-22，12-01 更新） | 不收：转述 dev.ua 11-21 单篇未证实报道，官方 11-19 发布说明条目（已收）已写明移动端 dot 独立标签页，无新增一手信息 |
| contenox.com、toolcolumn.com、informeek.com、aiassistantlist.com、agentrace.org、museaicodes.com 的 dots 指南／定价页 | 不收：案头整理或目录站，复述官方文档与已收报道，无实测；其中 toolcolumn 关于首月豁免到期的说法为作者推断，非官方口径 |
| rits.shanghai.nyu.edu 9-29 发布复述、dev.to Paullovelace DevDay 复述稿、Engadget 11-19、gmelius、tailkits | 不收：已判过（发布复述／同一事件重复报道／无实测汇总指南） |

## 2026-12-03 增量收集

| 资料 | 判断 |
| --- | --- |
| The Verge「OpenAI just dropped the cost of Dots by $80 a month」（Jay Peters，12-02） | 收：首次定位到原文地址（`theverge.com/ai-artificial-intelligence/1048500/openai-chatgpt-dots-plus-mobile-redesign`，此前多轮只见聚合转载）；直接下载取全文；一手报道，采访到 OpenAI 技术人员 Samir Ahmed 与发言人 Shaokyi Amdo 关于免费用户时间表的表态，另有移动改版标签栏细节；Wayback 亦有 20261203034309 快照 |
| dots 隐私中心（openai.com/security-and-privacy/dots-privacy/，12-02） | 收：与 Plus 开放同步推出的官方隐私集中说明页；「Protections are built in」六张卡片为点击展开详情，原文从页面内嵌数据中还原，卡片内链按内嵌数据补上（「Learn more about these protections」一处未找到链接地址，保留文字）；页面不标日期，按宣布日期 2026-12-02 记 |
| learn.chatgpt.com meet-dots（/docs/dots） | 原文更新：开放范围一节改写——Pro 与 Plus 改为在受支持的 ChatGPT 地区提供、包括 EEA/英国/瑞士；Plus 由「向部分用户逐步推出」改为「逐步推出，符合条件的账号可能尚未获得访问权限」；引言句删去「正在逐步向部分 Plus 用户和 Business Premium 账号推出」。按原文更新规则覆盖 original.md、删旧译文改回待翻译、摘要与 dateNote 已更新 |
| learn.chatgpt.com 其余 8 页（getting-started、tasks-and-memory、controls、computers-and-apps、channels、dots-security、dots-admin-guide、cloud-local-access） | 比对无实质变化：标题列表与 Teams、套餐、地区、Wallet 等关键词均与 2026-11-28 存档一致；差异全部是界面示意组件的展开噪声；dots-security 多出的「Sign in to continue」仍是 Blossom Bank 登录表示例的抽取伪影 |
| 帮助文章 20001530／20001554／20001654 | 比对无实质变化：仅「Updated」相对时间滚动，正文句子级比对一致 |
| 帮助文章 20001529 | 未比对：仍为早期直接翻译、无 original.md 存档，按 skill 规则不自行重做，留待用户决定；页面显示「Updated: 17 hours ago」 |
| What's new 首页 | 无新 dots 条目：最新仍为 11-17 GPT-6.2（已判不收），无 11-16–20／11-23–27／11-30 周汇总 |
| 发布说明 12-02「An updated ChatGPT mobile experience」 | 不收：全文不提 dot（移动改版向 Plus、Pro、Business 用户逐步推出、可固定常用功能到标签栏）；11-19 条目（已收）已写明 dot 独立标签页 |
| 发布说明 12-01 两条（找电影与场次、直接购买礼品卡）、11-30「Find live events」 | 不收：与 dots 无关 |
| 发布说明 12-02 三条已收条目（dots-plus-eea、1password、salesforce） | 文字无变化：与直接下载的当前版逐句比对一致（仅相对/绝对链接的抽取差异）；Wayback CDX 本轮返回空，available 接口最近快照仍为 2026-09-11，未用快照存档 |
| 社区论坛 VeitB「Dots are going global」（12-02，1424021） | 不收：版主转帖官方 12-02 公告，原始出处（openai.com 发布文）已收 |
| 社区论坛 1424333「GPT-6.2 is refusing internal workshop records」（12-03） | 不收：作者明确说明该问题在开始用 dots 之前已存在，非 dots 模型观察 |
| 社区论坛 12-02–12-03 其余 Dots 分类新帖：1424320 自定义头像重置配色、1424134 独立插件权限功能请求、1423895 部署恢复求助、1424341 两个 dot 功能请求、1423822 远程连接丢失、1424322 未成年访问功能请求、1424269 通话屏幕共享功能请求、1423813 云端浏览器 403、1424406 1Password 选择器改进、1424064 重复确认用法讨论、1424419 可穿戴连接提问、1424139 回复已关闭话题 | 不收：bug 报告、功能请求、用法讨论与提问，均无模型相关实测观察 |
| 社区论坛 12-02–12-03 其他分类的 dots 相关帖：1424481 任务中心界面建议、1424229 双助手协作实验、1424393 用量配额管理指南、1424256 Handoff Mode 功能建议、1424446「Initial Dot Offering」玩笑帖、1424283 Dot Studio 功能建议、1424571 GPT 到 Dot 集成请求、1424116 全平台小组件请求、1424471 改名玩笑帖 | 不收：功能建议、观点文与用法指南，均无模型相关实测观察 |
| The Verge「OpenAI is starting to bring Dots to Plus tier subscribers」（Jess Weatherbed，11-20，1038370） | 不收：11-19 Plus 小范围测试事件的重复报道（已收 9to5Mac 11-19），无新增信息 |
| ZDNET 11-18 免费档限制数字一文 | 仍不收：本轮检索仍未返回 ZDNET 结果，未找到该文有效链接与快照，一手全文仍不可读 |
| Gadgets360、Bloomberg Law、ITmedia AI+、窓の杜、Cryptonomist、TradingView/PANews、mezha.ua、Android Authority、TechRepublic 的 12-02 Plus 开放报道 | 不收：官方发布的复述，无新增一手信息；Bloomberg Law 另有付费墙 |
| blog.code-tw.com「ChatGPT Dots 評測」（12-03） | 不收：标题称评测但无实测过程，内容为公告复述加观点，来源为官方博文与 Android Authority、TechRepublic |
| subagentic.ai、theoutpost.ai、oo.news、freemalta.com、techseen.com 等 12-02 事件聚合复述 | 不收：二手汇总与聚合转载，无新增一手信息 |
| ChatGPT 与 Codex 用量合并报道（The Verge、TechCrunch 11-25，ForkLog、mezha.ua 等转述） | 不收：讲 Chat 与 Codex 共用用量额度，摘要中未提 dots；Codex 本身不在 dots 收录范围 |
| tailkits、aiassistantlist、agentrace.org、museaicodes 的 dots 指南／定价页 | 不收：已判过（案头整理／目录站）；其中多页仍写 Plus 无 dot，已过时 |

## 2026-12-03（22:16 轮次）增量收集

| 资料 | 判断 |
| --- | --- |
| 帮助文章 20001530「Getting started with your dot」 | 原文更新：仅删除「Why can't I find my dot on ChatGPT Plus?」一节中的一句（dot 消失、看到报错或认为应有访问权限时联系支持并说明所见情况）；其余内容无变化。按原文更新规则覆盖 original.md、译文同步删除该句、translation 保持「已翻译」、摘要与 dateNote 已更新；updatedAt 2026-12-03（页面显示「Updated: 5 hours ago」）。注意：新抽取把该页的示例提示抽了两遍（界面示意组件展开所致），属抽取噪声 |
| 帮助文章 20001554／20001654 | 比对无实质变化：仅「Updated」相对时间滚动与标题层级抽取差异，正文逐句一致 |
| 帮助文章 20001529 | 未比对：仍为早期直接翻译、无 original.md 存档，按 skill 规则不自行重做，留待用户决定 |
| learn.chatgpt.com 的 dots 文档 6 页与企业文档 3 页 | 比对无实质变化：标题列表全部一致；差异全部是界面示意组件的展开噪声（示例提示重复抽取）；dots-security 多出的「Sign in to continue」仍是 Blossom Bank 登录表示例的抽取伪影；controls、computers-and-apps、dots-admin-guide、cloud-local-access 四页逐行一致 |
| What's new 首页 | 无新 dots 条目：最新仍为 11-17 GPT-6.2（已判不收），无 11-16–20／11-23–27／11-30 周汇总 |
| 发布说明 12-03「Tax Checkup in ChatGPT」「Edit plugins directly in ChatGPT」 | 不收：两条全文均不提 dot |
| 发布说明 12-02 三条已收条目（dots-plus-eea、1password、salesforce） | 文字无变化：与直接下载的当前版逐句比对一致 |
| 社区论坛 Dots 分类（47）12-03 新帖 5 篇：1424779 Gmail 事件只唤醒一个账号的 dot、1424665 扩大青少年准入功能请求、1424659 Android 通话几秒后掉线、1424636 Galaxy Watch 通话提问、1424590 跨对话 @提及智能体功能请求 | 不收：bug 报告、功能请求与用法提问，均无模型相关实测观察 |
| 社区论坛其他分类 12-03 新帖：1424600 dot 个性化覆盖 iOS 强调色、1424602 安卓冻结、1424588 自定义动画头像功能请求、1424775／1424818／1424781／1424760 移动端改版抱怨 | 不收：bug 报告、功能请求与改版抱怨，均无模型相关实测观察；1424571 等 12-03 较早帖子已在 10:16 轮次判过 |
| TechTimes「ChatGPT Plus Dots Launch on Cheaper GPT-6.2 Sol Model; System Card Text Omits Password Sign-In Tests」（Mark Rutherford，12-03） | 不收：核心事实（Plus dots 主要由 GPT-6.2 Sol 驱动、工作场景高严重度不当操作占推演 0.41%）已收系统卡的摘要中已有；其余为 API 价目对照（Sol 200 万 token 输入／输出 2／10 美元，Astra 为 8／40 美元）、系统卡文本检索观察与 1Password.eu／.ca 账号不受支持等二手综合，无采访与实测。本轮核实：现网系统卡全文确实无 password／sign-in／prompt injection／Wallet／credential／1Password 字样；1Password.eu／.ca 不受支持一点亦不在已收资料中，留待用户判断是否值得收 |
| Gadgets360、TechRepublic、PYMNTS、mezha.ua、Cryptonomist、durovscode.com、zenteck.com.br、财联社（163.com）、日经 xTECH、ITmedia AI+、TradingView／PANews、ETtoday、窓の杜（Yahoo!ニュース）、INSIDE、ijiwei、gosearch.ai、botgrades.com、note.com 的 12-02 Plus 开放报道 | 不收：官方发布的复述或案头整理，无新增一手信息；gosearch.ai 称 dots「只跑 GPT-6 Astra」已过时（Plus 版主要由 GPT-6.2 Sol 驱动），botgrades.com 称 Enterprise 之后每 dot 每月 50／200／500 美元与官方计费口径不符、且自述未做实测实验室测试 |
| ZDNET 11-18 免费档限制数字一文 | 仍不收：本轮检索仍未返回 ZDNET 结果，未找到该文有效链接与快照，一手全文仍不可读 |
| 社区论坛 Dots 分类 id 勘误 | 本轮确认 Dots 分类 id 为 47（地址 /c/chatgpt/dots/47），此前误用的 24 号是 ChatGPT 功能请求分类（/c/chatgpt/feature-requests/24）；categories.json 不返回子分类，今后按帖子 category_id 47 取 Dots 分类新帖 |

## 2026-12-04 增量收集

| 资料 | 判断 |
| --- | --- |
| What's new 首页 | 无新 dots 条目：最新仍为 11-17 GPT-6.2（已判不收），无 11-16–20／11-23–27／11-30 周汇总 |
| 发布说明 12-03「Tax Checkup in ChatGPT」「Edit plugins directly in ChatGPT」 | 不收：两条全文均不提 dot |
| 发布说明 12-02 三条已收条目（dots-plus-eea、1password、salesforce） | 文字无变化：与直接下载的当前版逐句比对一致（仅空行与相对/绝对链接的抽取差异） |
| learn.chatgpt.com 的 dots 文档 6 页与企业文档 3 页 | 比对无实质变化：标题列表全部一致，关键词（Teams、Plus、Wallet、Slack、Canada、Mexico、EEA、Switzerland 等）计数一致；差异全部是界面示意组件的展开噪声（示例提示重复抽取）；dots-security 多出的「Sign in to continue」仍是 Blossom Bank 登录表示例的抽取伪影 |
| 帮助文章 20001530／20001554／20001654 | 比对无实质变化：仅「Updated」相对时间滚动与标题层级抽取差异；20001654 的 Wallet 词频差异（31→33）来自新抽取多出的 META 行与一级标题，正文逐句一致 |
| 帮助文章 20001529 | 未比对：仍为早期直接翻译、无 original.md 存档，按 skill 规则不自行重做，留待用户决定 |
| 社区论坛 1425148「I Gave My AI a Workplace of Its Own. Here Is What Happened」（SID.NURCHI，12-04，巴西用户） | 不收：长篇个人使用记述（12-01–04 间把 dot 当作独立工作站用），通篇无模型提及、无具体机制观察；主观体验为主，按社区论坛规则与 The Neuron 先例处理 |
| 社区论坛 1425067「Dots: You spent months building continuity. Why add another interlocutor?」（Dante_01，12-04） | 不收：观点文，讨论持久能力是否应另立对话入口，无模型相关实测观察 |
| 社区论坛 1424854「Give personal Dots a verifiable identity for local integrations」（hshiggins，12-04）、1425142「Make DOT stop moving and beeping!」、1425117「Add dot scale to UI」功能请求、1425070「Can we turn a photo into a living Dot avatar」 | 不收：功能请求与 bug 报告，均无模型相关实测观察 |
| 9to5Mac「OpenAI just made ChatGPT Dots way more affordable while vastly expanding availability」（12-02）、PYMNTS、财联社（163.com）、TradingView／PANews、zeniteq、durovscode、mezha.ua、cryptonomist、LinkedIn 新闻合集的 12-02 Plus 开放报道 | 不收：官方发布（已收）与 TechCrunch（已收）的复述，无新增一手信息；其中提到的 dot 专属邮箱地址、Plus 用量临时放宽等细节已收官方发布文均已写明 |
| 掘金「官方说 ChatGPT 的 dot 能用了，先分清这 4 件事」（12-03） | 不收：依据已收官方博客、发布说明与帮助页整理的核对向解读，无实测、无新事实 |
| pandromeda「Grok Bot vs ChatGPT Dots: Which AI Agent to Use [2026]」 | 跨产品比较，属 industry 范围，dots 本轮不收，留待 industry 处理（文中称 Dots 跑 GPT-6 Astra、11-03 增加 GPT-6.1 Terra，与已收记录一致；另称 Dots 支持 Microsoft Teams 与 CarPlay 通话——Teams 渠道已从官方文档撤下，待核实） |
| Opera News「I Let 3 AI Agents Take Over My Life. Only 1 Didn't Fail」（约 10-12，三智能体同题实测） | 不收：窗口外（10 月），且为跨产品对照，属 industry 范围 |
| theslidefactory「OpenAI Dots Review」（10-02）、a8q9.cn「I Connected ChatGPT dots to Gmail, Calendar, Slack and Notion」（10-07–09 实测）、MacStories「OpenAI's Dots: A First Look」（10 月）、cryptobriefing 五智能体评分（约 10-27） | 不收：均窗口外（10 月） |
| ZDNET 11-18 免费档限制数字一文 | 仍不收：本轮检索仍未返回 ZDNET 结果，未找到该文有效链接与快照，一手全文仍不可读 |

## 2026-12-04（22:16 轮次）增量收集

| 资料 | 判断 |
| --- | --- |
| The New Stack「OpenAI just turned on dots by default in ChatGPT Enterprise. Here’s what they can access.」（Amanda Caswell，12-02） | 收：12 月 2 日 Plus 开放事件的一手媒体报道，记者直接向 OpenAI 求证；新增信息：Plus 与 Pro 每日用量上限不同（Pro 更高，具体数字未公布）、删除单条 dot 记忆没有机制（须删除整个 dot）、间接提示词注入的具体风险场景（外部缺陷报告经集成操纵 dot 发帖）与 OpenAI 的回应（已做独立检查，继续人工红队与自动化评估）、Activity 视图能否在试用期结束前上线未确认；原站直接访问返回 403，Wayback 20261203123201 快照取文，fidelity 为「转载全文」。注意：文中「better at knowing when to follow through」一句、bug bash／Linear 工单、dot 发起的 Codex／Work 计入用量、12 亿周活／1 亿付费用户均已在已收官方发布文与 TechCrunch 中有；记忆删除机制与隐私中心已收内容一致，但此处为发言人直接引述 |
| What's new 首页 | 无新 dots 条目：最新仍为 11-17 GPT-6.2（已判不收），无 11-16–20／11-23–27／11-30 周汇总 |
| 发布说明 12-04「Composer predictions for ChatGPT Pro」 | 不收：全文不提 dot |
| 发布说明 12-02 三条已收条目（dots-plus-eea、1password、salesforce） | 文字无变化：与直接下载的当前版逐句比对一致 |
| learn.chatgpt.com 的 dots 文档 6 页与企业文档 3 页 | 比对无实质变化：归一化句子级比对后，getting-started、controls、computers-and-apps、dots-admin-guide、cloud-local-access 五页逐句一致；meet-dots、tasks-and-memory、message-your-dot、dots-security 四页的新增行全部是界面示意组件的展开噪声（模拟聊天、Slack 窗口、权限示意图的文字），无超过 200 字符的实质正文行；dots-security 多出的「Sign in to continue」仍是 Blossom Bank 登录表示例的抽取伪影；关键词（Teams、Plus、Wallet、Slack、Canada、Mexico、EEA、Switzerland 等）无实质变化 |
| 帮助文章 20001530／20001554／20001654 | 比对无实质变化：仅「Updated」相对时间滚动（20001530「5 hours ago」→「yesterday」、20001554「7 hours ago」→「18 hours ago」、20001654「2 days ago」）与标题层级抽取差异，正文逐句一致 |
| 帮助文章 20001529 | 未比对：仍为早期直接翻译、无 original.md 存档，按 skill 规则不自行重做，留待用户决定 |
| 社区论坛 1425249「Dot call usage limits and remaining voice minutes」（jenniferknighttx，12-04） | 不收：功能请求（要求显示通话用量上限与剩余分钟表），无模型相关实测观察 |
| theaiinsider、esscher、pivotnews、coinotag、Medium 简报（s-l-e-m）、TOI ChatGPTforce、aiwithghost、harch.jp、note.com（さとうかよこ）、彭博中文转载（lhgip.itcwh.cn）、aireadysignal、jinhyoungkim 等 12-02 Plus 开放报道 | 不收：官方发布（已收）与 TechCrunch／The Verge（已收）的复述或案头整理，无新增一手信息；其中 theaiinsider／coinotag 提到的 12 亿周活与 1 亿付费用户已收 TechCrunch 中已有 |
| ai-nots.com「OpenAI Rolls Out Dots Agent to ChatGPT Plus: Fact Check」 | 不收：AI 生成的事实核查文，错误地否认 dots 产品的存在，无可信一手信息 |
| bytechap、mobaeo、devopschat、anantamtech 的 The New Stack 转述 | 不收：均为 The New Stack 原文的 AI 摘要或转述，已收原文 |
| gosearch.ai「OpenAI Dots Pricing and Alternatives」 | 不收：竞品厂商（GoSearch）的营销页，借 dots 话题推销自家产品；其中「Enterprise 01-13 默认开启」的说法与官方口径（试用至 01-13、01-14 起计费）混淆 |
| ZDNET 11-18 免费档限制数字一文 | 仍不收：本轮检索仍未返回 ZDNET 结果，未找到该文有效链接与快照，一手全文仍不可读 |

## 2026-12-05 增量收集

| 资料 | 判断 |
| --- | --- |
| What's new 首页 | 无新 dots 条目：最新仍为 11-17 GPT-6.2（已判不收），无 11-16–20／11-23–27／11-30 周汇总 |
| 发布说明 12-04「Composer predictions for ChatGPT Pro」 | 不收：全文不提 dot；无 12-05 条目 |
| 发布说明 12-02 三条已收条目（dots-plus-eea、1password、salesforce） | 文字无变化：与直接下载的当前版句子级比对一致（仅日期行差异） |
| learn.chatgpt.com 的 dots 文档 6 页与企业文档 3 页 | 比对无实质变化：标题列表全部一致；meet-dots 与 getting-started 的新增句全部是界面示意组件里的示例任务文本（offsite 计划示例），tasks-and-memory 与 channels（message-your-dot）的新增行全部是界面示意组件的模拟聊天文字；dots-security 唯一多出的标题仍是 Blossom Bank 登录表示例的抽取伪影，权限示意图的句子差异全部是排版拼接方式不同；controls、computers-and-apps、dots-admin-guide、cloud-local-access 四页句子级逐句一致 |
| 帮助文章 20001530／20001554／20001654 | 比对无实质变化：仅「Updated」相对时间滚动（20001530「5 hours ago」→「2 days ago」、20001554「7 hours ago」→「yesterday」、20001654「2 days ago」），正文句子级比对一致；本轮抽取多出的一级标题为抽取差异 |
| 帮助文章 20001529 | 未比对：仍为早期直接翻译、无 original.md 存档，按 skill 规则不自行重做，留待用户决定 |
| dots 隐私中心（openai.com/security-and-privacy/dots-privacy/） | 未比对：Wayback 最近快照仍为 20261203163918，即 12-03 收集所用快照，无更新快照可供比对 |
| 社区论坛 1425773「Feature Request: Dots local history logs」（janzacek，12-05） | 不收：功能请求（本地历史日志可见性），无模型相关实测观察 |
| 社区论坛 1425393「Feature Request: Independent Accent Colors and Dot Character Customization」（Dullahan，12-04）、1425308「Open Letter to OpenAI Product Leadership」（glenn_johnson，12-04）、1424393「How to protect your shared usage quota」（Tenriffa，12-03） | 不收：功能请求、产品体验公开信、用量配额管理指南，均无模型相关实测观察 |
| 社区论坛 1425148、1425067、1425249、1424854 等 12-04 帖子 | 不收：已判过（见 12-04 轮次记录）；论坛搜索接口复核 12-03 之后的新帖，无遗漏的模型相关帖子 |
| aiwithghost「ChatGPT Dots Expanded: Who Can Get a Dot, Limits and How to Start」（12-04） | 不收：已判过（上轮已列入 12-02 事件复述）；本轮取全文复核：作者明确声明「Not tested on a live account」，内容为 9 月与 12 月两篇已收官方发布文的逐项对照（插件数 4,000→10,000+、Enterprise 默认开启、新增隐私中心），无新一手事实 |
| lab.greatwithtech.com「ChatGPT's Dots Are Now on Plus Worldwide」（12-02） | 不收：12-02 事件复述加一份免费账号侧栏核查（免费账号无 dot、定价页 Plus/Pro 卡片标有 dots）；核心事实已收官方发布文覆盖，唯一的实测点只是官方套餐口径的直接印证，量级不足以单独成篇；作者声明无付费账号，付费环节均未测试 |
| appdevelopermagazine、siliconreport 的 12-02 Plus 开放报道 | 不收：官方发布的复述，无新增一手信息 |
| 掘金「今日AI大事件｜2026.12.03（午间）」 | 不收：日报式简讯，dots 一节为 12-02 事件复述；另称 dots 首发定位 500 美元档有误（实为 Pro 100 美元起） |
| 掘金「智能体权限与操作范围 OpenAI 在 ChatGPT 企业版和高级版中默认开启了后台智能体功能」 | 不收：已收 The New Stack 原文的中文翻译，同一内容不同语言版本按重复处理 |
| juliangoldie「ChatGPT Dots: Is OpenAI's New Agent Worth It?」（09-30）、ainewground「ChatGPT Dots Review」（11-07 实测）、zenaegis「OpenAI dots review」（09-29 起使用）、Opera「I Let 3 AI Agents Take Over My Life」（约 10-12） | 不收：均窗口外（9–11 月）；其中 ainewground 为 11-07 十项韩语任务实测、zenaegis 为长期使用记述，日期均在窗口外 |
| aiassistantlist、dapols、agentrace、museaicodes 的 dots 指南／定价页 | 不收：已判过（案头整理／目录站）；其中多页仍写 Plus 无 dot，已过时 |
| ZDNET 11-18 免费档限制数字一文 | 仍不收：本轮检索仍未返回 ZDNET 结果，未找到该文有效链接与快照，一手全文仍不可读 |

## 2026-12-08（22:16 轮次）增量收集

| 资料 | 判断 |
| --- | --- |
| 发布说明「Email your dot」（12-08） | 收（官方，节选）：dot 有了自己的 @dotmail.com 邮箱地址，无需连接收件箱；Pro 与 Business 全球推出，Enterprise 默认关闭 |
| 帮助文章 20001732「Set up and use your dot's email」 | 收（官方，全文）：地址规则（1–30 字符、不可更改）、套餐范围、仅账号主人可下指令、Auto-review 检查、欧盟 AI 说明行不可去掉 |
| MacRumors「ChatGPT Dots Can Now Have Their Own Email Addresses」（12-08） | 收（媒体）：上线当日首家主流媒体报道，确认时间与套餐范围 |
| Kartalio「Your Assistant Just Got a Mailbox」（12-08） | 收（社区）：Dotmail 权限模型独立分析，点出转发邮件的间接提示词注入风险 |
| learn channels（message-your-dot） | 原文更新：新增「Email your dot」一节；按原文更新规则覆盖 original.md、旧译文移除待重译 |
| learn dots-security | 原文更新：新增「Email your dot」一节、EKM 限制两处、三路径示例前新增一句；按原文更新规则覆盖 original.md、旧译文移除待重译 |
| learn 其余 7 页（meet-dots、getting-started、tasks-and-memory、controls、computers-and-apps、dots-admin-guide、cloud-local-access） | 比对无实质变化：差异全部是界面示意组件的展开噪声与相对/绝对链接形式 |
| 帮助文章 20001530／20001554／20001654、dots 隐私中心 | 比对无实质变化：仅 Updated 相对时间滚动与标题层级抽取差异；隐私中心缺失文本为折叠卡片的抽取差异 |
| 论坛新帖 1427782「Email for Dots: You've got dotmail!」 | 不收：官方 Dotmail 公告的员工转贴，以发布说明与帮助文章为准，不另收 |
| 9to5Mac、aiweekly、cryptobriefing、aiparabellum、pbxscience Dotmail 稿 | 不收：同一事件的二手复述，无新增一手信息 |
| Geeky Gadgets「ChatGPT Dots Features」 | 不收：The AI Advantage 视频的二手梗概 |
| emergent.sh「ChatGPT Hits 100M Paid Subscribers」 | 不收：12-03 简报的二手总结，100M 数字已有已收 TechCrunch 12-02 覆盖 |

## 2026-12-13 增量收集

| 资料 | 判断 |
| --- | --- |
| 業務システム.com「ChatGPT Dotsの使い方と料金｜Plusで中小企業の仕事を任せる設定と注意点」（久野嘉樹，12-12） | 收（社区，★）：虚构町工厂收件箱（自制邮件 10 通）Plus 实测，报价金额与核算一致、紧急邮件约 2 分钟主动通知、混入的转发命令未执行亦未被指出、约 3 小时审批约 10 次、Plus 12-12 仍建不了 Dotmail；同站 12-12 四产品比较页属 industry 范围，留待 industry 处理 |
| 帮助文章 20001530「Getting started with your dot」 | 原文更新：邮箱一节改写（删「上线时不能给 dot 独立邮箱地址」，新增 dot 自有邮箱先 Pro/Business 后 Plus、仅主人可下指令、可不经确认回复 To/Cc 全部人、Auto-review 检查、私密回复规则与设置入口）；短信一节新增 RCS 可能无端到端加密。覆盖 original.md、删旧译文改回待翻译；页面显示「Updated: 10 hours ago」 |
| 发布说明、Whats-new | 无新 dots 条目：发布说明最新 12-11（GPT-6.3 Astra 等三条加语音退休，均不提 dot），无 12-12/13 条目；Whats-new 最新 12-11 GPT-6.3 Astra 专稿不提 dot，无 12-07 周汇总 |
| learn 9 页、帮助 20001554／20001654／20001732、隐私中心 | 比对无实质变化：learn 差异全部是界面示意组件展开噪声，三篇帮助逐句一致；隐私中心六张卡片详情仍在页面内嵌数据中原文一致，新抽取仅收起卡片详情，属抽取形式差异；20001529 仍无 original.md、未比对，待 Sky 决定 |
| 社区论坛 12-12–13 新帖：1430474 续接普通对话提问、1430341 隐私提醒功能请求、1430251 知情同意观点文、1429988 建议 dot 升 GPT-6.3、1429823／1429821 功能请求 | 不收：提问、功能请求与观点文；1429988 只是建议升级模型，未观察到 dot 实际所用模型，无模型相关实测观察 |
| mocirca、bestaitoday、appauxin、signatoro、creatormanch 的 Dotmail 指南／复述，betanews、andro-news、aiincontext、dev.to 的外呼复述 | 不收：同一事件的二手复述或案头指南，无新增一手信息；signatoro 自述未在 dot 中实测且仍引旧版帮助页「不能给 dot 独立邮箱」一句，已过时 |
| airadar、diffvibe、ochtendkrant 等 Codex CLI tui_dots 转述 | 不收：已收 TestingCatalog 12-09 一手报道的转述 |
| thebenchmarque「Claude Duet vs. ChatGPT Dots: The Hidden Quota Math Behind Both」（12-11） | 跨产品比较，属 industry 范围，dots 本轮不收，留待 industry 处理 |
| ZDNET 11-18 免费档限制数字一文 | 仍不收：本轮检索仍未返回 ZDNET 结果，未找到该文有效链接与快照 |

## 2026-12-14 定向补收（connectors 主题分析中发现的一手出处缺口）

用户要求在分析会话里补收，不是一轮完整收集，「最后收集日期」不改。

| 资料 | 判断 |
| --- | --- |
| AI타임스「오픈AI '닷츠', 올리브영·무신사 등 국내 8개사 연동...플러스 요금제 확대」（12-03） | 收（媒体，待翻译）：OpenAI 12-03 韩国 8 家平台对接的发布（栏目为新闻稿），此前只有朝鲜 Biz 12-10 一句转述；图注称购物插件，结账留在各平台 |
| ZDNet Korea、디지털데일리、바이라인네트워크、머니투데이、서울경제TV、이코노믹리뷰、아이뉴스24、파이낸셜뉴스同日报道 | 不收：同一发布的报道，内容与已收一篇重合；openai.com 未找到对应公告页，以后找到时收官方原文 |
