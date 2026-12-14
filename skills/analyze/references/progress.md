# 分析进度

每完成一个产品或一个主题就更新这里。新会话从这里看下一步做什么。

**当前计划**（用户 2026-11-30 决定）：先把全部 12 个产品按现有资料增量更新完（各开一个会话，`--new` 为 0 篇），再开始主题维度（一个主题一个会话）。主题维度此前从未做过，`content/zh-cn/analysis/` 下还没有主题页。2026-11-30 各产品 `--new` 篇数：gemini-spark 22、claude-duet 21、instinct 19、dots 18、lingguang 16、workbuddy 15、muse 15、manus-cue 10、microsoft-autopilot 9、today 7、poke 7、grok-bot 6；收集仍在进行，开工时重新数。2026-12-05 dots 增量（只有 UseWhichTool 13 款对照 1 篇）时连同 claude-duet、gemini-spark 一并更新后，12 个产品的 `--new` 全部为 0；top5apps 12-04 重收（Tasks 190 国免费、Muse 英美加）经核对，gemini-spark、muse 页面已有一手出处、引用处的排名评分未变，不用改。

**2026-12-05 更新**：12-04 收进的 10 篇新资料（3 篇多产品横评与 7 篇单产品资料），以及 Duet 推广额度页、top5apps 横评的原文更新，已在一个会话里补进 muse、dots、grok-bot、instinct、workbuddy、gemini-spark、claude-duet 的分析页；manus-cue、microsoft-autopilot、poke 只涉及 OpenAssistant 横评，记入 uncited。此时 12 个产品 `--new` 均为 0，产品维度完成，下一步开始主题维度。

**2026-12-05 第二次更新**：12-05 收进的 7 篇中文 industry 社区文章（亨利笔记、小易拆解、具体深刻、鲸选AI、山泥菌、Alpha Flow、王安江）在一个会话里补进 9 个产品的分析页（改 42 页）；gemini-spark、microsoft-autopilot 没有新事实，记入 uncited。12 个产品 `--new` 均为 0。这批多为转述，一手内容只有鲸选AI 对灵光与 Today 的同题实测和山泥菌的 Instinct、Muse 使用自述；新增的 Enterpret 11-29 样本、WorkBuddy 日活与收入、Grok Bot 周用户数等都只有转引，原文缺口已记入下表。Anthropic「Building always-on agents」（12-05 收、已翻译，products 为空）留给主题维度。遗留：dots 的 channels 页正文、总览「整体架构」段与 Mermaid 图仍按 11-28 前的官方文档写 Teams（多篇官方文档的收录说明记载 11-28 起已删去 Teams），这次只在「不一致的说法」里加了一条，下次改 dots 时整理。

**当前计划（用户 2026-12-13 决定，取代下面 12-06 的「截止」）**：写作停了一周多，先把分析补到最新，再继续写作。顺序：

1. **产品维度**：其余 11 个产品逐个增量更新，一个产品一个会话，做到 `--new` 为 0。本轮以开工当天的 `--new` 为准；分析途中并行收集新收进的资料（collectedAt 晚于开工日）留给下一轮，在报告里说明。2026-12-13 各产品 `--new` 篇数：claude-duet 41、dots 38、grok-bot 27、workbuddy 23、instinct 13、gemini-spark 13、lingguang 8、today 4、microsoft-autopilot 4、manus-cue 4、poke 3（muse 已于 12-13 做完，为 0）。建议从篇数多的做起。每个产品开工前照例 `git pull`，并检查已引用资料的重收（见 SKILL「增量更新」第 1 步）。
2. **主题维度**：12 个产品都更新完后，13 个主题页（含 landscape）逐个更新，一个主题一个会话。做法：用 `git diff <主题页 analyzedAt 当天的提交>..HEAD -- content/zh-cn/docs/*/analysis/<topic>/ content/zh-cn/docs/*/analysis/_index.md` 看各产品同主题页改了什么，再补读该主题标签下 collectedAt 晚于主题页 analyzedAt 的 industry 资料；只改受影响的对照表、小节和概要，不整页重写。前置任务「概念与演进」主题页（`analysis/concepts/`）也在这一阶段做。
3. **继续写作**：分析补完后回到 `skills/write-blog/references/series.md`；文章的截止日期写法随之改为本轮的截止日期。

**2026-12-06 截止**（用户决定）：产品维度和主题维度都按已做完的状态收尾，不再补资料。还有 19 篇资料没写进产品页，collectedAt 都是 2026-12-05，来自当天后面几轮收集。它们影响 10 个产品：muse 10 篇、claude-duet 6 篇、dots 3 篇、lingguang 2 篇，grok-bot、manus-cue、today、gemini-spark、instinct、workbuddy 各 1 篇。其中 Qiita 三产品对比、ShellBench 12 月版、CNET 买菜实测等几篇已在主题页用过。这些资料留到以后统一处理，在此之前 `--new` 不为 0 属正常，不要据此开会话更新。

**2026-12-13 Muse 增量**（用户要求「分析 Muse 的新资料」，在 12-06 截止之后单独恢复）：114 篇（muse 89、industry 25，collectedAt 12-05 至 12-12）加 4 篇重收（Charm 页 meta.com 版、Forter 活页、MadRobot 四款对照、Toolcolumn），7 组 Sonnet 提取、7 个 general-purpose 子 agent 改折叠稿，主对话改总览，13 页全改。产品形态未变，按增量处理。主要新内容：12-07 欧盟、12-10 韩国台湾香港新西兰海湾挪威等多地同日开放；Messenger、Facebook、CarPlay 入口；12-10 七个商务连接器与 Meta One 专业订阅测试；PSIVal 长周期评测；Sensor Tower 增长停滞与摩根士丹利下载加速两组相反数字；Charm 媒体评测。15 篇读过未引用，记入 uncited。其余产品仍按 12-06 截止的状态，`--new` 不为 0 属正常。

**2026-12-13 WorkBuddy 增量**：23 篇新资料（12-05 至 12-12 收集）加 4 篇原文更新（助理、助理接入指南、模型配置 12-08 版，更新日志 5.13.0、5.13.1），2 个 Sonnet 子 agent 提取，4 个 general-purpose 子 agent 改折叠稿，改了全部 12 页；设备新建为单独一页（官网 8 个入口、鸿蒙、Flyme AIOS、雷鸟 iO、远程控制回归，资料已够）。`--new` 为 0。跨产品主题页只改了 channels 表中 WorkBuddy 一格（六种改五种）；devices 主题页的 WorkBuddy 仍按「只有总览」写，留给主题维度下次更新。其他产品开工时重新数 `--new`。

**2026-12-14 WorkBuddy 增量**：`--new` 只有 2 篇（12-13 收集：IT之家教师认证奖励升至 2000 积分、掘金 Nemo 浏览器改博客园实测），已引用资料无重收；资料少，主对话直接读正文，改了总览（时间线、计数）、开放与价格（教师认证奖励、成长计划 7 天的第二个社区说法）、实际效果与可靠性（浏览器操作需用户点明）3 页，未派子 agent。`--new` 为 0。资料页问题无。

**2026-12-13 Today、Autopilot、Manus Cue、Poke 合并增量**（用户要求：四个产品新资料少，合在一个会话里做）：开工时 `--new` 为 today 4、microsoft-autopilot 4、manus-cue 4、poke 3，去重后 12 篇（6 篇多产品 industry 资料、6 篇单产品资料），另有 3 篇已引用资料重收（Cue App Store 页 12-05 至 12-10 七次变动与 12-09 改名、Autopilot 已知问题页 12-12 新增管理员须加入 Frontier、Today App Store 页 1.30.0）。2 个 Sonnet 子 agent 提取（industry 6 篇一组，单产品 6 篇加重收 3 篇一组，笔记约 53、112 条），主对话直接改页，改了 30 页（today 11、microsoft-autopilot 7、manus-cue 5、poke 7）。主要新内容：Autopilot 第一份微软以外的实测（新西兰 MVP Mark Smith 三篇：OpenClaw 工作区路径与 12 个文件、浏览器到 12-11 仍连不上、两个对话答案不同、管理员在 All agents 与 Purview 都找不到它）；Today 齐俊元 12-06 极客公园对话（三层 Harness、新上线打电话、Post-training 与专用模型、三种商业化、2027 年三项目标）；MatrAIx PersonalAgentEval（Cue 19.1% 为 10 个案例中最低，Today 19.2%、Poke 33.3% 只有排行榜总分）；Poke 补上了此前缺的 Product Hunt 一周评测（2025-09）。四个产品 `--new` 均为 0，没有需要记入 uncited 的资料。做法：小改动直接用「旧文本恰好出现一次」的编辑脚本和一个按小节插入的脚本（概要末尾加条、某小节前插入新节、资料缺口加条、主要资料按「- 社区：」行追加），写 `[[N1]]` 短宏，最后统一原地展开、按页内新引用资料的最晚 collectedAt 改 sourcesUntil；「」检查 105 条里 16 条不在资料中，8 条是引本页小节名，其余为自己加的引号或简体改写，已改。

**2026-12-13 Claude Duet 增量**：41 篇（开工时 `--new`，pull 后又收进 4 篇 12-13 资料，共 45 篇：duet 23、industry 22，collectedAt 12-05 至 12-13）加 10 篇重收（安全文章、入门帮助、Link 与 Shop Pay 帮助、产品页、推广额度页 12-10 版，Toolcolumn、Top5Apps、MadRobot 四款对照、UseWhichTool）。7 组 Sonnet 提取，6 个 general-purpose 子 agent 改 9 页折叠稿并新写 models、privacy 两页（此前资料不足，12-10 后够了），主对话改总览，11 页全改。主要新内容：12-10 结束研究预览（取消候补、153 国随 Pro/Max/Ultra/Team，EEA、英国、瑞士除外，Team 12-17 默认开启，Enterprise 私有测试）；Mac 应用、浏览器观看与接管、从 Duet 启动 Claude Code 会话；12 月推广额度扩到所有支持国家；Max/Ultra/Team Premium 可切 Fable 5.2；Team 所有者可读 Duet 笔记、删除流程、Compliance API 未纳入；约十份新同题测试与 PersonalAgentEval。形态未变，按增量处理（开放与价格页整页重写）。3 篇记入 uncited。
**2026-12-13 Gemini Spark 增量**：13 篇新资料（gemini-spark 3 篇、industry 10 篇，collectedAt 12-05 至 12-11）加 3 篇已引用资料的重收（「查找与管理任务」帮助页 12-10 改称 History、UseWhichTool 12-08 版、Toolcolumn 12-11 版）。3 个 Sonnet 子 agent 提取（约 265 条），4 个 general-purpose 子 agent 改 11 页折叠稿，主对话改总览，12 页全改。产品形态未变，按增量处理。主要新内容：12-02 扩大免费是帮助页在 11-30 至 12-02 之间悄悄改写，没有全球公告（Plain AI Daily 逐日存档）；12-03 官方中东北非博客；12 月第三方对开放范围分成「190 国免费」与「六国 / 只随 AI Pro」两派，按日期并列；The AI Spotlight 四款同题实测 Gemini 总体第一（单人单次）；PersonalAgentEval 排行榜 25.7%、正文 34.2，召回零食案例 0/100；Bloomberg 称它第三方连接器最少、只能绑一个账号；任务记忆只给 Pro / Ultra，免费档上下文 32K 对 Pro 100 万 token；12-09 Gemini Minis 是另一个 Workspace 产品。Medium 一文（「Gemini agent」指 Gemini at Work 面向工作的产品）记入 uncited。`--new` 为 0。重收的 UseWhichTool、Toolcolumn 重译后，页面里旧版的三处引语在新正文中已查不到，A 组子 agent 改成了现文措辞；「」检查对引用重收资料的整行（不只 diff）做了一遍。另有 4 处上一轮留下的引语（「航班延误时提议新行程」「Task 不沉淀自己的记忆」「付费也不可用」「光这一点就值了」）在资料中查不到原文，这次没动，下次改相关页时核对。
**2026-12-13 Grok Bot 增量**：30 篇新资料（grok-bot 15 篇、industry 15 篇，collectedAt 12-05 至 12-13）加 15 篇已引用资料的重收（官方 FAQ、文件与结果、计算机、私有网络、安全、团队、主动性 7 篇文档 12-07 至 12-10 改版，更新日志 v1.8.0–v1.11.1，AgentMsgr 评测，Toolcolumn、Top5Apps、MadRobot、UseWhichTool 四篇横评与 Forter 两篇活页）。4 组 Sonnet 提取（约 510 条），6 个 general-purpose 子 agent 改 12 页折叠稿，主对话改总览，13 页全改。形态未变，按增量处理。主要新内容：12-10 官方文档全文把 Cursor 改称 Grok Build、运行环境写作 SpaceXSI 云；安全页改为总览并拆出网络与连接、推荐配置、审批与自动审查、数据与隐私、日志与审计、Bot 计算机六个子页（SOC 2 Type 1、Enterprise 专用出口 IP、网络策略变更须重建计算机）；12-07 主动性文档写明主 Bot check-in 读什么；v1.9.0–v1.11.1 购物车、隐藏 Bot、Do Not Call、Private Inference、设置改版、macOS 指向即问；12-04 Apple Health、12-10 Apple Watch；群聊 11-30 只读当天撤回、12-02 宣布保留（补上此前缺口）；PersonalAgentEval 50.0 第 4、AI Spotlight 四款同提示、Bloomberg 一月实测、paintOS 过夜迁移等单人体验。2 篇记入 uncited。全页「」检查查出 61 处不是原文（9 处在新增行，其余多为重收重译后旧引语失效或旧页概括加了引号），35 处改成现文、17 处去掉引号或改为陈述；12 处文字逐字但原文夹链接、方括号、斜体或嵌套引号，未改。用例页 11-28 整页重写后，「定义好重试和失败情况再建例程」只剩旧版，页面改写为 11-05 版的说法。

**2026-12-13 Dots 增量**：43 篇新资料（dots 16 篇、industry 27 篇，collectedAt 12-05 至 12-13，其中 3 篇日文待翻译、读 original.md）加 6 篇已引用资料的重收（帮助中心「开始使用」12-10 与 12-13 版、工作区管理 12-10 版、Wallet 帮助 12-10 版、安全文档与「给你的 dot 发消息」12-08 版、七款套餐对照 12-11 版）。4 组 Sonnet 提取（约 650 条），6 个 general-purpose 子 agent 各改 2 页折叠稿，主对话改总览，13 页全改。产品形态未变，按增量处理：12-08 dot 自有 @dotmail.com 邮箱（先 Pro、Business），12-09 前后外呼商家测试与商家退出，Codex CLI 开发中代码出现 Dot，12-05 手机应用改版给 Dot 独立标签页，Plus 用户实测（用量页显示与 Codex 共用 5 小时与每周额度，与官方「dot 每日上限」说法不同），PersonalAgentEval、PC Watch、日韩中小企业实测等。12-05 遗留的 Teams 问题已整理：channels 页正文、总览架构与 Mermaid 图只写现在的说法，Teams 的变化注明 11-28。写回后对全部 13 页做「」检查，30 条找不到原文，多为旧页留下的概括或重收后措辞变化，改为现文或去掉引号；3 条保留（带省略号、嵌套引号、页面写明的旧译文）。`--new` 剩 3 篇记入 uncited。

**2026-12-14 Dots 补核**：`--new` 为 0，已引用资料无重收。12-13 增量时三篇日文实测（/docs/dots/sources/community/2026-12-12-dots-plus-small-business-test、/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test、/docs/industry/sources/community/2026-12-12-gyomu-muse-nine-errands）尚待翻译，页面只据子 agent 自译的笔记转述；译文入库后由 1 个 general-purpose 子 agent 对照 42 处引用逐条核对，改 11 页 28 处：9 处转述有误（交货期、Dotmail 开始日并非专指日本、台账、Gmail 与日历权限设置、记忆「有时也会反映到」、审批界面英文的出处等），去掉 12 处「未翻译」说明，新增 12 条逐字引语；runtime 页把四款实测误称「案头整理」一句改写。教训：待翻译资料据自译笔记写的转述错误率不低（42 处中 9 处），译文入库后值得补核一次。

**2026-12-14 Gemini Spark 补一篇**（在 Dots 会话中顺带做，单篇多产品 industry 资料）：Medium 一文 products 去掉 gemini-spark 后，gemini-spark 的 `--new` 只剩 /docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test（業務システム.com 四款中小企业同题实测，12-13 收、已翻译，此前 Dots 已引用）。主对话直接读 Gemini 相关小节，改 reliability（实测表加一行）、continuous-execution（免费版急件 5 分钟内未通知）、security（混入转发指令未执行也未指出、改写前确认）、access-pricing（日本价格行）4 页，`--new` 为 0。

## 产品维度

格中填写分析时覆盖到的最晚 `collectedAt`（例如 `11-10`）；「—」表示资料不足、只在总览里写了一两句；空格表示未做。

| 产品 | 总览 | runtime | memory | continuous-execution | connectors | channels | devices | models | security | privacy | access-pricing | business | reliability |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| muse | 12-12 | 12-12 | 12-12 | 12-12 | 12-12 | 12-12 | 12-12 | 12-12 | 12-12 | 12-12 | 12-12 | 12-12 | 12-12 |
| dots | 12-13 | 12-13 | 12-13 | 12-13 | 12-13 | 12-13 | 12-13 | 12-13 | 12-13 | 12-13 | 12-13 | 12-13 | 12-13 |
| claude-duet | 12-13 | 12-13 | 12-13 | 12-13 | 12-13 | 12-13 | — | 12-13 | 12-13 | 12-13 | 12-13 | — | 12-13 |
| grok-bot | 12-13 | 12-13 | 12-13 | 12-13 | 12-13 | 12-13 | 12-13 | 12-13 | 12-13 | 12-13 | 12-13 | 12-13 | 12-13 |
| manus-cue | 12-10 | 12-04 | — | 12-04 | 12-04 | 12-04 | 12-04 | — | 12-09 | 12-04 | 12-10 | 12-09 | 12-07 |
| lingguang | 12-05 | 12-03 | 12-05 | 12-05 | 12-05 | 12-03 | — | 12-03 | 12-05 | — | 12-03 | 12-03 | 12-05 |
| today | 12-11 | 12-08 | 12-11 | 12-08 | 12-08 | 12-11 | 12-08 | 12-08 | 12-04 | 12-04 | 12-11 | 12-11 | 12-07 |
| gemini-spark | 12-12 | 12-11 | 12-11 | 12-13 | 12-11 | 12-11 | 12-11 | 12-10 | 12-13 | 12-12 | 12-13 | — | 12-13 |
| instinct | 12-05 | 12-04 | 12-05 | 12-04 | 12-04 | 12-05 | — | 12-04 | 12-04 | 12-04 | 12-04 | 12-05 | 12-05 |
| workbuddy | 12-13 | 12-12 | 12-12 | 12-12 | 12-12 | 12-12 | 12-12 | 12-12 | 12-12 | 12-12 | 12-13 | 12-12 | 12-13 |
| microsoft-autopilot | 12-12 | 12-10 | 12-12 | 12-12 | 12-04 | 12-04 | — | 12-04 | 12-09 | 12-04 | 12-12 | 12-04 | 12-12 |
| poke | 12-11 | — | — | 12-10 | 12-10 | 12-11 | — | — | 12-11 | — | 12-10 | 11-29 | 12-10 |

## 主题维度

**待做（2026-12-06，第三阶段前置）**：新建主题页 `analysis/concepts/`（概念与演进），从旧仓库 learning-ai-agent 的总览篇与调研记录搬入并补充完善，供介绍篇总览使用。做法见 `skills/write-blog/references/series.md`「前置任务」。资料已于 2026-12-06 收齐（industry 21 篇，`collectedAt: 2026-12-06`），下一步写主题页。

| 主题 | 状态 | analyzedAt | 覆盖产品 | 备注 |
| --- | --- | --- | --- | --- |
| runtime | 完成 | 2026-12-05 | 全部 12 个（Poke 无资料） | 读 11 个产品运行环境页（折叠后约 148 KB，主对话只读概要、小节标题与需要的小节）与 26 篇带「运行环境」标签的 industry 资料（3 个 Sonnet 子 agent 提取，合并后非 products 小节约 41 KB）；Anthropic「Building always-on agents」用于「状态常驻、计算按需」与凭据代理两节 |
| memory | 完成 | 2026-12-05 | 全部 12 个（Manus Cue、Poke 只有总览一两句） | 读 10 个产品记忆页（折叠后只读概要与个别小节）与 30 篇带「记忆与上下文」标签的 industry 资料（3 个 Sonnet 子 agent 提取，主对话读非 products 小节约 75 KB）；Anthropic「Building always-on agents」用于记忆存储与「做梦」 |
| continuous-execution | 完成 | 2026-12-05 | 全部 12 个 | 读 12 个产品页与 30 篇带「持续执行」标签的 industry 资料（3 个 Sonnet 子 agent 提取）；Anthropic「Building always-on agents」已用上 |
| connectors | 完成 | 2026-12-05 | 全部 12 个 | 读 12 个产品页（折叠后约 160 KB）与 36 篇 industry 资料（29 篇带「连接器」标签，另 7 篇按 MCP、连接器等关键词补查；4 个 Sonnet 子 agent 提取）；资料页问题另由 1 个 Sonnet 子 agent 核对，43 条成立 5 条 |
| channels | 完成 | 2026-12-05 | 全部 12 个 | 读 12 个产品交互渠道页（折叠后只读 description、概要与小节标题约 24 KB，需要时打印个别小节）与 24 篇 industry 资料（7 篇带「交互渠道」标签，另 17 篇按 iMessage、WhatsApp、短信、电话、邮箱等关键词补查；4 个 Sonnet 子 agent 提取）；资料页问题另由 1 个 Sonnet 子 agent 核对，19 条成立 3 条 |
| devices | 完成 | 2026-12-05 | 全部 12 个（6 个有设备页，其余 6 个只有总览一两句） | 读 6 个产品设备页（折叠后约 66 KB，先只读 description、概要与小节标题）与 6 个总览中的设备说明，另读 18 篇 industry 资料（4 篇带「设备」标签，另 14 篇按眼镜、手表、硬件、可穿戴、CarPlay 等关键词补查，排除只命中「机器人」的；2 个 Sonnet 子 agent 提取，156 条）；子 agent 标出的资料页问题主对话直接核对，成立 3 条 |
| models | 完成 | 2026-12-05 | 全部 12 个（Claude Duet、Manus Cue、Poke 只有总览一两句） | 读 9 个产品模型页（折叠后只读 description、概要与小节标题，需要时打印个别小节）与 3 个产品总览的模型一行；28 篇 industry 资料（5 篇带「模型」标签，另 23 篇按模型名、路由、基准等关键词补查；4 个 Sonnet 子 agent 提取）；资料页问题另由 1 个 Sonnet 子 agent 核对，25 条全不成立；同日补入 ShellBench 12 月版（12-05 收集，待翻译，数字据原文）：19 个模型，前五名模型间差距 7.9 小于框架间 9.6 |
| security | 完成 | 2026-12-05 | 全部 12 个 | 读 12 个产品安全页（只读 description、概要与小节标题，约 30 KB）与 54 篇 industry 资料（45 篇带「安全」标签，另 9 篇按提示注入、凭证、审批等关键词补查；5 个 Sonnet 子 agent 提取，合并后非 products 小节约 78 KB）；资料页问题另由 1 个 Sonnet 子 agent 核对，64 条成立 4 条 |
| privacy | 完成 | 2026-12-05 | 全部 12 个（Claude Duet、灵光、Poke 只有总览一两句） | 读 9 个产品隐私页（折叠后约 80 KB，整读）与 3 个总览的隐私一行；23 篇 industry 资料（7 篇带「隐私」标签，另 16 篇按隐私、训练、监管、删除等关键词补查；3 个 Sonnet 子 agent 提取，非 products 小节约 40 KB）；子 agent 报的 13 条资料页问题主对话直接核对，全不成立（多为各文地区口径不同、收录说明已自述的无出处转述） |
| access-pricing | 完成 | 2026-12-05 | 全部 12 个 | 读 12 个产品开放与价格页（折叠后只读 description、概要与小节标题，约 27 KB）；58 篇 industry 资料（41 篇带「开放与价格」标签，另 17 篇按定价、订阅、免费、等候名单、套餐等关键词补查；6 个 Sonnet 子 agent 提取，约 660 条，主对话读 comparisons、frameworks 约 75 KB）；子 agent 报的 59 条资料页问题主对话直接核对，全不成立（多为各文时点不同、收录说明已注明，或原文自身前后不一；周某人随笔 products 为空，正文 Muse、Grok、Duet 各只出现 2 次，不必补） |
| business | 完成 | 2026-12-06 | 全部 12 个（Claude Duet、Gemini Spark 只有总览一两句） | 读 10 个产品商业与规模页（只读 description、概要与小节标题，约 30 KB）与 2 个总览的商业一行；54 篇 industry 资料（51 篇带「商业与规模」标签，另 3 篇按用户数、收入、融资、估值、抽佣等关键词补查；4 个 Sonnet 子 agent 提取，631 条，主对话读 comparisons、frameworks 约 94 KB，others 截断扫读）；子 agent 报的 32 条资料页问题主对话直接核对，成立 1 条 |
| reliability | 完成 | 2026-12-06 | 全部 12 个（Microsoft Autopilot、Poke 无独立同题实测） | 读 12 个产品可靠性页（只读 description、概要与小节标题，约 40 KB）；63 篇 industry 资料（52 篇带「实测评测」标签，另 11 篇按完成率、实测、失败、翻车、幻觉等关键词补查；5 个 Sonnet 子 agent 提取，544 条，主对话读 comparisons、frameworks 约 77 KB，others、source-issues 截断扫读）；补查的鸿煊「到底新在哪」没有可提取的要点；子 agent 报的 30 条资料页问题主对话直接核对，成立 1 条 |
| landscape | 完成 | 2026-12-06 | 全部 12 个（产品事实只链产品总览） | 读 12 个产品总览的「定位」与时间线（折叠后约 39 KB，整读）与观察列表；73 篇 industry 资料（56 篇带「商业与规模」或「发布」标签，另 17 篇按竞争、格局、大厂、入口、拦截、生态、收购等关键词 9 次以上补查，加 3 篇讲大厂动机与家谱的；6 个 Sonnet 子 agent 提取，1,422 条，主对话读 comparisons、relations 全文与 frameworks、timeline、others 截断扫读，约 160 KB）；子 agent 报的 57 条资料页问题主对话扫读，成立 1 条 |

## 分析中发现的资料缺口

需要回到收集阶段补的资料，按产品记在这里，由用户决定何时补收。

| 日期 | 产品 / 主题 | 缺什么 | 线索 |
| --- | --- | --- | --- |
| 2026-11-12 | dots | 首月期满后的用量条款、Pro 100/200/500 在 dots 上的差别 | 官方帮助中心与 ChatGPT 发布说明后续更新 |
| 2026-11-12 | dots | 「100 万个 dots 在运行」的一手出处 | Thibault Sottiaux 2026-10-11 的发言（目前只有黑咖啡全景解读转述） |
| 2026-11-12 | dots | CNBC DevDay 直播稿中 IPO、融资部分 | /docs/dots/sources/media/2026-09-29-cnbc-devday-dots 只收了两条 |
| 2026-11-12 | dots | FSR 实测未收的第 04、07、08 节 | /docs/dots/sources/community/2026-10-09-fsr-dots-tested |
| 2026-11-12 | dots | 短信渠道、Windows、移动端的独立实测；数周以上的计划任务稳定性 | Slide Factory 曾说一周后更新 |
| 2026-11-12 | dots | OpenAI 对 GPT-6.1 Sol 报告、计划任务状态、亚马逊拦截的回应 | — |
| 2026-11-12 | dots | Cyera 引用的提示注入竞技场 8.5% 出自系统卡哪一部分 | 系统卡附录只收了节选 |
| 2026-11-13 | muse | Meta 官方 DAU、MAU、付费人数、订阅收入；「1000 万」口径；Q3 财报电话会一手记录 | 本库只有 Muse 101、明亿等转述 |
| 2026-11-13 | muse | 交易费费率、适用商家、推出时间；Muse 促成的成交额 | Zuckerberg 称交易收入可能超过广告；Expedia 称经济模式仍在制定 |
| 2026-11-13 | muse | 隐私政策原文（2026-09-17 生效）、各类数据保存期限、各地区条款与监管 | 目前只有 Wired、BetterClaw 等转述 |
| 2026-11-13 | muse | Muse Confidential VM 上线时间与方案；独立安全审计 | 发布稿称「今年晚些时候」 |
| 2026-11-13 | muse | 免费档官方额度、额外令牌价格、日本与墨西哥本币价格、新加坡价格对应档位 | 「每周 1 亿令牌」只出自 Sources 节目 |
| 2026-11-13 | muse | 官方完成率、出错率、可用性或状态页；11-04 停运的官方说明；数周以上长期使用稳定性 | /docs/muse/sources/community/2026-11-06-is-muse-down-nov-4-outage |
| 2026-11-13 | muse | 眼镜 Beta 开放范围、Muse Charm 规格价格发货；iPad、Wear OS 官方说明 | 媒体称 Charm 年底或 12 月发货 |
| 2026-11-13 | muse | Relationships 任务的官方说明、非用户删除人物页的实际结果 | Wired、TIME 报道；/docs/muse/sources/community/2026-11-04-muse-non-user-messages |
| 2026-11-13 | muse | Wardle OBTS 演讲（11-20）、Gmail 收件箱实测原文、Claire Vo 基准评分、Skift 对 Expedia 测试全文 | 前两篇仅链接，后两篇节选或截断 |
| 2026-11-13 | muse | Personal Agent Protocol 规范与一手公告；Meta 对 Web Bot Auth 测试的确认 | /docs/muse/sources/media/2026-10-31-web-bot-auth-signed-requests；2026-11-15 已收 Sierra 与 Meta 的 Poppy 公告，仍缺规范原文与应用内实测 |
| 2026-11-13 | muse | Marketplace 住址事件的 AP、Fortune、Business Insider 原文 | 各篇转述细节不一，目前以卫报为准 |
| 2026-11-13 | claude-duet | 以 Duet 为主题的媒体报道（`media/` 为空）和用户自己的实测（`exploration/` 为空） | 目前只在 WIRED、AIX财经、中国新闻周刊等多产品文章中出现。2026-12-04 增量：已有 The Verge 一周实测与 BusinessLine 印度报道两篇；`exploration/` 仍为空 |
| 2026-11-13 | claude-duet | 用户数、邀请发放进度、留存；研究预览结束后的定价；每档套餐能跑多少简报和任务 | 官方未公布；Reddit 用户称用量「大得离谱」，见 /docs/claude-duet/sources/community/2026-10-29-chris-alarcon-first-day |
| 2026-11-13 | claude-duet | 云端计算机与浏览器虚拟机的规格、持久化、回收、并发与超时；桌面应用是否正式提供 | fig.blue 提到桌面应用与本地主机访问，Claire Vo 的 TestFlight 版没有。2026-12-04 增量：桌面入口说法仍不一（/docs/claude-duet/sources/community/2026-11-25-claude-duet-setup-guide 称有，/docs/claude-duet/sources/community/2026-12-02-jovin-duet-usage-resets 称无）；规格仍缺 |
| 2026-11-13 | claude-duet | 是否用于训练、保存期限、他人信息处理的官方说明 | 安全文章不谈训练；第三方说法不一（LaoZhang、Freistyle AI） |
| 2026-11-13 | claude-duet | 外部渗透测试结论、分类器误判率、上线前选择阻止 Duet 的网站名单 | /docs/claude-duet/sources/official/2026-10-23-claude-duet-safety-privacy-security |
| 2026-11-13 | claude-duet | Slack 的具体限制、Microsoft 365 上线计划；1Password 登录、Team/Enterprise、美国以外的时间表 | 产品页列有 Microsoft/Office 365，帮助文档称尚不可用。2026-12-04 增量：1Password 登录已上线（/docs/claude-duet/sources/official/2026-11-05-help-1password-claude-duet）；开放扩到五国、Team 可开启，见 2026-12-04 新行 |
| 2026-11-13 | claude-duet | Max、Ultra 限额倍数与 API 额度的官方出处 | 目前只有 Alarcon 2026-11-01 的核对 |
| 2026-11-13 | claude-duet | 发布一个月以上的长期使用与复测；Claire Vo 四智能体节目的评分 | /docs/industry/sources/community/2026-10-28-claire-vo-four-agents 只有任务清单 |
| 2026-11-13 | muse | 商家电话的官方说明：正式开放后是否仍有真人代打、如何披露 AI 身份、是否计入每周额度 | 11-12 只有 Wang 的 X 帖与 TechCrunch、Engadget、All Things Muse 报道 |
| 2026-11-13 | grok-bot | 官方用户数、付费人数、收入；日活「超过 60 万」的一手出处 | 目前只有财联社经黑咖啡全景转述；官方只说「数千家组织」「数百万个 Bot」 |
| 2026-11-13 | grok-bot | The X Subscription 官方价格页、各档 Grok Bot 额度、11-01 收紧后的新限额 | /docs/grok-bot/sources/media/2026-11-02-techcrunch-throttles-limits；第三方价格口径不一。2026-11-28 增量：/docs/grok-bot/sources/official/2026-10-12-x-subscription 已给官方月价与团队席位规则；各档 Grok Bot 额度、新限额仍缺 |
| 2026-11-13 | grok-bot | 计算机规格、休眠阈值、并发上限；「每个 Bot 一台」改为「按用户一台」是措辞还是架构变化 | 发布稿与 11-05 文档说法不一。2026-11-28 增量：11-23 官方文档仍写所有 Bot 共用一台；NewCore、Profero 拆解出容器、账号虚拟机、宿主三层，规格与官方说明仍缺 |
| 2026-11-13 | grok-bot | 第一方模型名称与路由规则、子处理方名单；马斯克 10-07 X 帖原文 | 第三方说法有 Grok 4.7 与 Claude Opus 5.5 两种 |
| 2026-11-13 | grok-bot | xAI 与 Cursor 之间的数据流向；个人用户默认训练设置与保存期限 | 隐私条款都指向 Cursor |
| 2026-11-13 | grok-bot | 厂商对 Slack 银行数据事件、Web Bot Auth 签名问题、亚马逊拦截的回应；漏洞赏金与独立审计 | /docs/grok-bot/sources/media/2026-10-07-cybernews-bank-data-slack、/docs/grok-bot/sources/community/2026-10-07-nightd-impersonating-grok-bot。2026-11-28 增量：又多 Profero 漏洞链、NewCore 后台读取两份报告，仍无厂商回应 |
| 2026-11-13 | grok-bot | 存卡付款是否逐笔批准 | Vault 文档与帮助文档称无此设置，更新日志 v0.75.8、v0.78.1 称每笔购买需批准 |
| 2026-11-13 | grok-bot | 电话功能官方说明、Microsoft Teams 渠道帮助文档、Tesla 车载集成形态 | 更新日志 11-06 有通话卡片；特工宇宙 11-10 称不能打电话。2026-11-28 增量：Teams 文档已补（/docs/grok-bot/sources/official/2026-11-12-xai-docs-microsoft-teams），电话与 Tesla 仍缺 |
| 2026-11-13 | grok-bot | 用户自己的实测（`exploration/` 为空）、数周以上长期使用记录；电商上架、6 Bot 团队两篇 Reddit 原帖 | 目前只有施言转述 |
| 2026-11-13 | manus-cue | 发布一个月以上的实测与复测；用户自己的实测（`exploration/` 为空）；电话代接、扫码点单、付款、iMessage 等四个消息平台的实测 | 目前只有 2026-09-29 的 xiangxiang103 与硅星人两份。2026-12-05 增量：已有奇点研究社一周实测（国内账号，电话、钱包未走通）与 innovaTopia 11-27 日本实测；同一测试者的复测、美国本地的电话代接与扫码点单实测仍缺 |
| 2026-11-13 | manus-cue | cue.im 官网首页与常见问题（六十多个示例任务、审批设置说明） | 单页应用，文字在 `/assets/home-*.js` 包里，需浏览器取文；目前只能经 xiangxiang103 转述。2026-12-05 增量：Rank Agents、Cue 与 Muse 对照转述了官网常见问题（Apple Messages、WhatsApp 入口，审批边界由用户设定），原文仍未收 |
| 2026-11-13 | manus-cue | 官方定价页；Plus、Pro、Max 档位的额度与计费周期；电话号码 0.99 与 9.99 美元的变化说明 | App Store 内购列表是唯一官方标价，不写周期。2026-12-05 增量：0.99 美元已由小墨同学证实为早先价格；App Store 内购 11-27、12-03 两次变动（Max 不再列出，Cloud Computer 增 65 美元），Max 是否下架、Cloud Computer 两项区别、各档额度仍缺 |
| 2026-11-13 | manus-cue | 云电脑规格、持久化与回收、出口 IP 分配规则；免费附带的电脑与 39 美元 Cloud Computer 的区别；使用的模型 | 环境数据只有 xiangxiang103 自报；IP 反馈出自 Datawhale、鸿煊转述。2026-12-05 增量：念洲第二份环境报告（4 物理 CPU、16G、40G）并称各智能体「电脑确实共用一台」，与官方说法不一；Rank Agents 转述沙箱保留 7/21 天；模型仍未公开 |
| 2026-11-13 | manus-cue | 隐私政策、数据用途与保存期限、通话对象信息处理；官方安全说明；针对 Cue 的漏洞报道 | App Store 的 App Privacy 栏收集时未收；帮助中心账号删除、数据保留中的 Cue 小节判为不收。2026-12-05 增量：Rank Agents 转述 Manus 2026-09-28 版隐私政策与条款，已单独写隐私页；条款原文、通话对象知情与同意、个人账号训练退出仍缺；Salt Labs 10-01 披露 Manus 平台提示注入漏洞（已修复），报告原文未收 |
| 2026-11-13 | manus-cue | Cue 的用户数、邀请发放进度、收入；Manus ARR、估值、融资的一手出处 | 目前只有潮涌、AIX财经、硅星人转述。2026-12-05 增量：只有商店侧指标（Google Play 下载 11-20 超 5 万、11-27 超 10 万；App Store 4.8）；Manus 恢复独立日期有 8-11、8 月底、9-01 三种说法 |
| 2026-11-13 | lingguang | 官方一手资料：帮助文档、隐私政策、《灵光用户服务协议》原文（2026-05-29 版）、APASS 技术说明 | 目前官方只有 Business Wire 发布稿和 App Store 页；协议条款转引自极客公园。2026-12-04 增量：仍缺；11 月连接器与运营数据都是官方消息经雷峰网、新浪新闻刊发，官方原文不在库中 |
| 2026-11-13 | lingguang | 「用户超 2000 万」的口径（是否含 1.0）；2.0 活跃、留存；「事务」「任务」定义；IT之家 11-08 报道原文 | /docs/lingguang/sources/media/2026-11-05-ebrun-lingguang-weekly-tasks、潜在工作室引 IT之家。2026-12-04 增量：中国テック番犬称是「灵光系列累计用户」（/docs/lingguang/sources/media/2026-11-17-ant-lingguang-2-delegation-3-day-retention），官方口径仍缺；托管用户七日留存只有定性描述（/docs/lingguang/sources/media/2026-11-13-latepost-tuoguanliang-metric） |
| 2026-11-13 | lingguang | 底层模型 | 资料均未提及；AI故事计划只提蚂蚁有百灵。2026-12-04 增量：晚点聊节目附录称百灵是灵光的模型底座（/docs/lingguang/sources/media/2026-11-23-latetalk-190-caiwei）；具体型号、路由仍缺 |
| 2026-11-13 | lingguang | 收费计划、App 内购买内容；是否引入交易佣金 | 「对 C 端免费」只出自白鲸技术栈，无官方出处。2026-12-04 增量：OFweek 称「零积分、零会员」，林怿称倾向会员费加抽佣但不一定现在做；官方收费计划仍缺 |
| 2026-11-13 | lingguang | 40 项连接器清单与读写范围；11-04 新增哈啰打车、麦当劳等的实测；支付宝 AI付 向灵光开放的计划 | /docs/lingguang/sources/media/2026-11-05-ebrun-lingguang-weekly-tasks。2026-12-04 增量：已增至 63 项（11-20、12-03 两批各有未点名的服务）；新增连接器（含微信 ClawBot、QQ 机器人）仍无实测 |
| 2026-11-13 | lingguang | 云端实例规格、可见性与接管、并发与额度；记忆的查看、编辑、删除；断开授权后的数据处理；训练用途与保存期限 | 内测期 Linux 云电脑说法只出自特工宇宙 |
| 2026-11-13 | lingguang | 发布一个月以上的长期使用记录（双十一盯价、养车周报的结果）；用户自己的实测（exploration/ 为空） | /docs/lingguang/sources/media/2026-10-29-pingwest-super-app-personal-agent 称几周后再验证（原记为白鲸技术栈转载页，12-04 已以品玩原文替换）。2026-12-04 增量：最长实测为 OFweek 一周（/docs/lingguang/sources/media/2026-11-11-ofweek-lingguang-hands-on）；仍缺 |
| 2026-11-13 | today | 用户数、日活、留存、付费人数、收入；融资轮次与估值（「首轮超 2 亿美元」与晚点「数轮数亿美元」口径不同） | 团队只称留存「最好」，无数字 |
| 2026-11-13 | today | 国际版与中国区隐私政策原文、数据保存期限、对话是否用于训练；官方价格页与 Pro、Ultra 各档额度 | 集成页只称连接数据不用于训练；价格只见品玩所见订阅页与晚点转述。2026-12-05 增量：App Store 内购已给出 Pro 20、Pro+ 60、Ultra 200 美元；各档额度、隐私政策原文仍缺 |
| 2026-11-13 | today | 云端执行环境的形态与规格；云端与本机的任务分工；模型路由与自研模型进展 | 「云电脑只是沙箱」「扫描本地磁盘」只见 Datawhale、鸿煊两篇，无出处 |
| 2026-11-13 | today | 国际版的英文媒体与用户实测（目前 22 篇全部为中文）；一个月以上的长期使用；任何口径的完成率 | 评测框架 v0.1 发布时未打分。2026-12-05 增量：新增光锥智能、霞光AI实验室两篇国内版同题实测，仍全部为中文 |
| 2026-11-13 | today | 国际版与国内版的平台、连接器、上线时间对照；微信绑定的实现与限制 | 官方 08-03 称已上线，晚点称全球版 09-08 上线；国际站把飞书、钉钉标 Soon，国内版已接入 |
| 2026-12-05 | today | 11-27 下架通知的 Today 官方原文；涉及哪些商店、是否只涉及国内版、存量用户能否继续使用、恢复上架时间及后续 | /docs/today/sources/media/2026-11-29-ifeng-today-app-store-removal 只有鞭牛士转载的截图；美国区 App Store 12-03 仍发布 1.29.0 |
| 2026-12-05 | today | Pro（20 美元）、Pro+（60 美元）、Ultra（200 美元）各档额度与差别；Pro+ 推出时间；年付与其他地区价格 | /docs/today/sources/official/2026-11-26-app-store-listing 只有内购列表 |
| 2026-12-05 | today | 首页「Harness Layer」「Frontier Interaction Model」「Today Bench」与社区技能的官方说明 | /docs/today/sources/official/2026-11-28-homepage-intl |
| 2026-11-13 | gemini-spark | 任何规模数据：用户数、使用量、付费转化；Google 财报是否提及 Spark / Task | 本库只有 Enterpret 的发帖用户数（2,960）和 Gemini 整体「9 亿多」月用户。2026-12-04 增量：官方只说免费开放面向「数亿用户」（可用人数），仍无使用数据 |
| 2026-11-13 | gemini-spark | 云端环境规格与隔离方式；各档位计算量额度 | 「Google Cloud 专用虚拟机」「每任务临时 VM」只出自 Datawhale、iThome，未注出处。2026-12-04 增量：/docs/gemini-spark/sources/official/2026-11-17-tasks-gemini-free 给出 Agent Compute Engine、每账号一台硬件隔离虚拟机；规格、各档额度仍缺 |
| 2026-11-13 | gemini-spark | Gemini 隐私政策与 Keep Activity 说明原文：任务数据是否训练、人工审核、保存期限；排除 EEA、英国、瑞士、尼日利亚的原因 | 目前只有 Freistyle AI 引帮助页、The Verge 转述。2026-12-04 增量：Keep Activity 改称 History，官方新资料仍不谈训练；电话、购物帮助页链接的隐私中心条目（agentic_calling 等）未收 |
| 2026-11-13 | gemini-spark | 改名 Task 的官方说明与日期；I/O 预告的短信与邮件入口、自定义子智能体是否落地；Argon 推出日期 | 帮助页只写「2026-10」；Chrome Unboxed、9to5Google 为界面观察。2026-12-04 增量：短信、邮件入口 11-17 在美国落地；Argon 推出日期仍缺，Gemini 4 Hydrogen / Neon / Carbon 也无发布资料 |
| 2026-11-13 | gemini-spark | 8 月以后（3.7 Flash、Argon、Chrome 自动浏览）的独立实测；计划与话题监控的长期实测；用户自己的实测（`exploration/` 为空） | 深度实测集中在 5–8 月。2026-12-04 增量：已收 TechRadar、Techno360、Lifehacker 11 月实测，但都未写明在免费档上测试（Techno360 为 Pro）；短信、邮件、电话、付款、Mac computer use 无独立实测；YouTube Upaya Academy 五任务实测无文字稿未收 |
| 2026-11-13 | gemini-spark | 「部分企业用户」的含义与 Workspace 版计划；10 月表格写入故障的官方说明；漏洞赏金与第三方安全研究 | /docs/gemini-spark/sources/official/2026-10-11-spark-product-page、/docs/gemini-spark/sources/community/2026-10-13-google-dev-forum-sheets-blocked。2026-12-04 增量：帮助页仍写工作和学校账号不可用；官方博客提到 AI 漏洞奖励计划，未见 Task 相关报告 |
| 2026-12-04 | gemini-spark | 第三方应用的完整清单（官方博客「60 多个」与 11 月产品页「50 多个」不一致）；Connected Apps Platform 审核规则 | /docs/gemini-spark/sources/official/2026-11-17-tasks-gemini-free、/docs/gemini-spark/sources/official/2026-11-28-tasks-product-page |
| 2026-12-04 | gemini-spark | Windows 版 Gemini 应用的任务能力；代打电话的每日上限；免费档「一小时内执行」的官方口径；远程计算机网络访问的开放范围 | 购买帮助页列出 Windows 应用，任务总览页未列；四款对比一文的一小时窗口是二手引用 |
| 2026-12-04 | gemini-spark | 12-02 扩大到 190 个国家和地区免费的官方公告原文；任务记忆的保存期限、与 Gemini「记忆摘要」的关系、为何不在加拿大和韩国提供；Gemini Live 中创建的任务与 Task 的关系；ZDNET「免费版单次 5 小时」的官方出处；同一任务在免费档与付费档上的对照实测 | /docs/gemini-spark/sources/media/2026-12-02-9to5google-tasks-free-190-countries 只有报道与 Woodward 帖文；/docs/gemini-spark/sources/official/2026-11-30-help-memory-in-tasks；/docs/gemini-spark/sources/media/2026-11-27-gemini-live-tasks-front-center 为未发布拆包 |
| 2026-11-13 | workbuddy | 用户数、付费数、收入；「累计 90 亿次任务请求」的一手出处、截止日期与定义 | 目前只有《中国新闻周刊》转述「腾讯官方数据」。2026-12-04 增量：全天候科技 /docs/workbuddy/sources/media/2026-10-30-quantianhoukeji-buddy-one-integration 也给出 90 亿次，并补充 Token 增长 50 倍、500 强覆盖 50% 等数字，仍未注出处，无用户数与收入 |
| 2026-11-13 | workbuddy | Buddy One VIP 价格、企业版价格；价格页「限时」「限免」的截止日期；海外版价格与开放地区 | /docs/workbuddy/sources/official/2026-10-28-help-buddy-one-benefits。2026-12-04 增量：全天候科技称 VIP 连续包月 700 元、企业旗舰版 198 元/人/月、专享版 316 元/人/月，仍无官方价目；「限时」「限免」截止日期仍缺 |
| 2026-11-13 | workbuddy | 云电脑、云助理、云端沙箱的规格与额度；定时任务频率、时长、并发上限的数值 | 更新日志只在修复项中提到云电脑、云助理。2026-12-04 增量：/docs/workbuddy/sources/official/2026-11-23-help-cloud-computer 补上云电脑与本机的功能差别，规格、额度、计费、时长仍未写 |
| 2026-11-13 | workbuddy | 隐私政策与服务协议原文：训练用途、保存期限、导出与注销、群聊中他人信息 | 帮助中心各页只有功能层面的收集项说明 |
| 2026-11-13 | workbuddy | 外部安全审计、漏洞赏金；5.1.0 沙箱逃逸攻击链的发现经过与影响 | 更新日志 5.1.0、5.1.1 |
| 2026-11-13 | workbuddy | 桌面客户端、微信助理、PPT/表格生成的独立实测；长期使用反馈；腾讯对排队与日期错误的回应 | 目前只有 /docs/workbuddy/sources/community/2026-10-19-shuzhibenliu-wecom-hands-on。2026-12-04 增量：补上光锥（表格、PPT）、智东西与爱范儿（企业微信）、掘金（视频工作流）、沃垠AI 横评；仍缺微信助理、云电脑、电脑操控、远程控制的实测与长期反馈；第二轮补上电脑操控 3 篇、迁移 4 篇实测，仍无成功率与计时 |
| 2026-11-13 | workbuddy | 国际版连接器清单（Canva、GitHub、Morningstar、Notion）的出处；腾讯官网 WorkBuddy 系列后两篇 | /docs/workbuddy/sources/official/2026-10-12-tencent-six-apps。2026-12-04 增量：国际版只补上 Gemini 4 Carbon 与 Pro 计划（/docs/workbuddy/sources/media/2026-11-16-workbuddy-international-gemini-4-carbon），连接器清单与价格仍缺；全天候科技称已接 Slack、Telegram，无官方出处 |
| 2026-11-13 | workbuddy | 腾讯 Handy Bot 与 WorkBuddy 的关系；移动端 App 的平台与上线时间 | 黑咖啡全景解读提到 Handy Bot 在微信内测试。2026-12-04 增量：远程控制插件只有社区演示 /docs/workbuddy/sources/community/2026-10-27-chanpinbiji-remote-control，无官方说明 |
| 2026-12-04 | workbuddy | 电脑操控是否受沙箱规则与审批约束；远程控制插件的认证、加密与是否收费；云电脑数据的保存期限与存储地区 | /docs/workbuddy/sources/media/2026-11-20-workbuddy-computer-use-public-beta 只有「保持在场」的建议。2026-12-04 第二轮：/docs/workbuddy/sources/community/2026-11-30-cxuanai-computer-use-wechat 据本地技能文件转述三档规则，/docs/workbuddy/sources/community/2026-11-22-workbuddy-computer-control 显示受命令白名单约束；均非官方文档 |
| 2026-12-04 | workbuddy | 本地记忆在多台电脑间持续同步的官方方案；分组工作记忆与个人、项目、云端记忆的关系；国内版账号注销与数据导出 | 「全局记忆不迁」「云端记忆跟账号走」只见于社区迁移实测；/docs/workbuddy/sources/community/2026-11-28-qianzhanup-cross-device-memory-sync 是用户自建流程 |
| 2026-11-28 | grok-bot | 厂商对 Profero 八个漏洞的回应与修复；Cursor 漏洞赏金平台上的处理记录 | /docs/grok-bot/sources/community/2026-11-08-profero-rootkit-in-grok-bot 称 75 天无回复 |
| 2026-11-28 | grok-bot | 主 Bot 后台检查的触发规则、是否计入用量；个人用户能否关闭；后台轮次的记录在哪里 | xAI 支持 11-05、11-12 两封答复与 11-19 initiative 文档说法不一，见 /docs/grok-bot/sources/community/2026-11-17-newcore-unattended-data-requests |
| 2026-11-28 | grok-bot | 会议功能的开放档位（是否含 Super）；会议转录保存期限与参会者同意 | /docs/grok-bot/sources/official/2026-11-11-grok-bot-1-0 与 /docs/grok-bot/sources/official/2026-11-23-xai-docs-meetings 档位不一 |
| 2026-11-28 | grok-bot | 1.0 之后的独立实测与长期使用记录；Team Bot 在真实团队中的使用报告 | 目前 Team Bot 的效果只有官方会计用例与 Data Bot 等内部用例 |
| 2026-11-28 | grok-bot | Forter 数据中「Grok（xAI）」的范围；xAI 自己的交易数据 | /docs/industry/sources/media/2026-11-21-forter-ai-shopping-agents-ranked |
| 2026-11-14 | poke | 用户数、付费人数、收入；「数十万人」与两种「1 亿条消息」口径的一手说明；Cognition 交易金额与结构 | /docs/poke/sources/official/2026-07-23-cognition-welcoming-interaction、/docs/poke/sources/media/2026-06-04-techcrunch-apple-messages-for-business |
| 2026-11-14 | poke | 运行环境、具体模型、记忆的形成与查看删除；数据是否用于训练、保存期限 | 资料只有「always-on cloud agents」「按任务选模型」等一句话说法；隐私政策按 tracking.md 未收 |
| 2026-11-14 | poke | 审批模型（哪些动作需批准、Poke Human 代付是否逐笔确认）、提示注入防护；SOC 2 范围与日期；漏洞赏金 | 新闻稿只列认证名称；发布说明 2025-11-03 有「反复批准循环」修复 |
| 2026-11-14 | poke | 第二份独立实测、用户自己的实测（`exploration/` 为空）、长期使用记录；2026-03-19 之后的问题记录；Product Hunt 一周评测 | 目前只有 /docs/poke/sources/media/2026-09-09-unite-ai-poke-review；发布说明 03-19 起只记重大更新 |
| 2026-11-14 | poke | Free、Pro 额度数值；各渠道的地区可用性（WhatsApp 在何处恢复、RCS 与 SMS 的关系）；Apple 迁移比例 | /docs/poke/sources/official/2026-11-09-docs-usage-and-resets、/docs/poke/sources/official/2026-07-23-docs-release-notes |
| 2026-11-14 | poke | 加入 Cognition 后的变化（SWE-1.7、与 Devin 整合）；2026-08 以后的媒体报道 | /docs/poke/sources/media/2026-07-24-techcrunch-why-cognition-bought-poke |
| 2026-12-04 | poke | Devin Bots 赠送活动的官方规则、发放名额与总额（现有说法都来自社区转述）；除推广外 Poke 与 Devin 有无产品整合 | /docs/poke/sources/community/2026-11-19-devin-bots-giveaway、/docs/poke/sources/community/2026-11-22-devin-bots-negotiation-shinka-spool |
| 2026-12-04 | poke | 交易后的留存与流失数据（只有 AgentMsgr 59 条 X 帖子的小样本）；隐私政策「最高隐私」选项与训练用途的一手原文（用户 2026-12-04 决定：隐私政策按收录规则不收，此项不补，页面保留二手说法并注明）；年付价格数字 | /docs/industry/sources/community/2026-11-25-poke-alternatives-ai-assistants-text、/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents |
| 2026-11-14 | microsoft-autopilot | 更名后 Autopilot 本身的文档：云端计算机规格与持久化、权限模型、隐私与数据驻留条款、默认模型；桌面应用是否保留 | Learn 文档截至 11-10 仍全部描述 Scout 桌面应用；只有 /docs/microsoft-autopilot/sources/official/2026-09-25-new-copilot-home-code-autopilot；Ignite 11-17 至 20。2026-11-28 增量：Ignite 后的 Autopilot Learn 文档已补上运行环境、权限、隐私、模型，桌面应用去留与云端规格仍缺 |
| 2026-11-14 | microsoft-autopilot | 按用量计费（UBB）的单价；是否仍需 GitHub Copilot 席位与 Microsoft 365 Copilot 许可证 | 9 月博文的定价链接 aka.ms/Sept25/EvolvingModel 未收；各方列出的前提不一。2026-11-28 增量：前提已明确为 Microsoft 365 Copilot 许可证加支出策略，不再要 GitHub Copilot；单价仍缺 |
| 2026-11-14 | microsoft-autopilot | 对外开放后的用户数、组织数；完成率等量化数据；9 月后的实测与长期使用报告 | 规模只有 GeekWire 05-01 的内部数字；实测只有 /docs/microsoft-autopilot/sources/community/2026-06-06-copilotatwork-scout-not-just-assistant |
| 2026-11-14 | microsoft-autopilot | 提示注入防护的测试或独立审计；The Register、Fortune、Gizmodo 等原文 | dSebastien 综述中均为转述，见 /docs/microsoft-autopilot/sources/community/2026-11-04-dsebastien-microsoft-autopilot |
| 2026-11-15 | instinct | 官方资料：只有官网首页，没有帮助中心、文档站；功能、审批规则、安全机制都靠转述 | 创始人和公司在 X 上的公告（群聊、Concierge、邮箱、可信网络的原帖） |
| 2026-11-15 | instinct | 现行服务条款与隐私政策原文（训练默认设置、退出方式、删除流程、修订历史） | instinct.com 的 Terms / Privacy 页；/docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared 引用过「修订后条款」 |
| 2026-11-15 | instinct | Colossus 播客（Invest Like the Best 第 493 期）完整文字稿；「产生购买的用户月均消费超过 1300 美元」的一手出处 | /docs/instinct/sources/media/2026-09-28-colossus-invest-like-the-best 只有节选；Z Finance 整理稿查不到 1300 美元 |
| 2026-11-15 | instinct | B 轮金额（2.5 亿还是 3.5 亿美元）与公司成立时间（去年、2026-02 还是 2026-04） | TechCrunch 2026-08-26 融资报道、Forbes、The Information |
| 2026-11-15 | instinct | Selections（2026-09-29，潮涌AI 称第一次收入实验）是什么 | 只有 /docs/industry/sources/community/2026-10-19-chaoyong-top15 一句（2026-12-04 已补：/docs/instinct/sources/media/2026-09-30-techcrunch-instinct-selections） |
| 2026-11-15 | instinct | 2026-09-09 TechCrunch 邮箱与可信网络的原报道 | /docs/industry/sources/media/2026-09-17-techcrunch-instinct-muse-phone-calls 和 2026-10-24 合集都只是回顾（2026-12-04 已补：/docs/instinct/sources/media/2026-09-09-techcrunch-email-address） |
| 2026-11-15 | muse | Poppy 1.0 规范原文；用户在应用内看到什么、经 Poppy 完成交易的实测；Shopify 自己的公告 | personalagentprotocol.org；/docs/muse/sources/community/2026-11-14-poppy-first-sierra-ledger 核查截至 11-14 未见应用内证据 |
| 2026-11-15 | muse | Chrome 扩展的官方公告与帮助页全文 | /docs/muse/sources/media/2026-11-13-muse-chrome-extension 转述 TestingCatalog 与商店页 |
| 2026-11-15 | muse | 商家电话正式开放后的单价、上限、来电号码、AI 身份披露、商家退出、成功率 | /docs/muse/sources/community/2026-11-14-muse-phone-calls-paid-rollout 称作者 11-20 复查 |
| 2026-11-15 | muse | iMessage 同步事件 Jason Aten 的 Inc 原文；Messages 同步数据的保存与删除 | /docs/muse/sources/community/2026-10-01-did-muse-read-your-messages 作者未读到 Inc 原文 |
| 2026-11-15 | muse | 美联航运输合同修订原文（Rule 1、5.H、6.J.6）与 WSJ 原报道 | /docs/muse/sources/community/2026-11-13-united-bans-agent-booking 称条款文字来自二手报道 |
| 2026-11-15 | muse | Muse Ember 的官方发布稿；印度 2027 年初上线的 Meta 一手说法 | /docs/muse/sources/community/2026-11-12-muse-on-apple-watch-wear-os、/docs/muse/sources/community/2026-11-14-muse-phone-calls-paid-rollout |
| 2026-11-15 | muse | AI 眼镜语音隐私声明美国版与英国版原文 | /docs/muse/sources/community/2026-11-09-muse-on-glasses-beta 作者对照阅读 |
| 2026-11-28 | microsoft-autopilot | Autopilot 云端版的独立实测、用户反馈、长期使用记录；任何口径的完成率 | 目前只有官方文档与 Ignite 报道；/docs/microsoft-autopilot/sources/media/2026-11-17-neuron-ignite-autopilot-today 称关注几周后的表现 |
| 2026-11-28 | microsoft-autopilot | Copilot Credits 单价、Autopilot 典型消耗与最终打包方案；GA 时间与美国以外的开放计划 | /docs/microsoft-autopilot/sources/official/2026-11-28-autopilot-product-page 称 GA 前公布 |
| 2026-11-28 | microsoft-autopilot | 云端计算机规格与持久化；MXC 在 Autopilot 中隔离什么；「会话可在受管设备本地运行」的设置 | 后者只见 /docs/microsoft-autopilot/sources/media/2026-11-20-redmondmag-autopilot-rollout（引 Microsoft Mechanics 演示，演示本身未收） |
| 2026-11-28 | microsoft-autopilot | 自动审查模型的型号与误判率；应用卡评估的定量结果；独立安全审计 | /docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card 称不公布通过率 |
| 2026-11-28 | microsoft-autopilot | OpenAI 子处理时的保存期限与处理地点；eDiscovery、保留覆盖 Autopilot 的时间表 | /docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure |
| 2026-11-28 | microsoft-autopilot | Scout 桌面应用在 Autopilot 推出后的去留与迁移；Microsoft Mechanics 演示（Adam Sheppard） | /docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-requirements 只说不要沿用桌面预览的说明 |
| 2026-11-28 | muse | 2026-11-28 全面重写时的整体缺口：10-21 之后的官方规模数字、付费人数与收入；交易费费率与开始时间；Meta 对路透社 11-18 报道、NebuSec 攻击链、蒙大拿多州调查的回应 | /docs/muse/sources/media/2026-11-18-muse-early-safety-mishaps-surface、/docs/muse/sources/community/2026-11-20-nebusec-hacking-muse-browser-use |
| 2026-11-28 | muse | 「不用含私人消息的交互训练」（英国稿 11-24）的适用范围，与 11-16 邮箱帮助页说法不一；英国、澳大利亚版隐私条款；ICO 自愿监测安排的内容 | /docs/muse/sources/official/2026-11-24-introducing-muse-in-the-uk、/docs/muse/sources/official/2026-11-16-help-email-addresses |
| 2026-11-28 | muse | 各档位实际运行的模型（Wonder 还是特化模型）的一手说明；特化模型名称、模型卡与独立测试 | /docs/muse/sources/community/2026-11-19-emma-muse-free-vs-paid、/docs/muse/sources/official/2026-11-06-specialized-models-muse-meta-ai |
| 2026-11-28 | muse | 黑五、网络周经 Muse 在沃尔玛、Gopuff、Loblaw 的已验证成交；Forter、HUMAN 的方法说明；亚马逊谈判的第二来源与结果 | /docs/muse/sources/community/2026-11-27-museexplained-black-friday-purchase-check 称 12-04 复查；/docs/muse/sources/media/2026-11-25-techcrunch-amazon-muse-blockade-talks |
| 2026-11-28 | muse | 各市场渠道与连接器的官方对照（澳大利亚是否有 WhatsApp、Instagram 私信的市场范围）；加拿大、墨西哥、英国本币价；免费档官方额度与加购令牌价格 | /docs/muse/sources/official/2026-11-17-muse-available-australia、/docs/muse/sources/media/2026-11-24-techcrunch-muse-instagram-dms |
| 2026-11-28 | muse | Chrome 扩展的权限模型与实测；iPad 应用的一手来源；Home Link 发货情况 | /docs/muse/sources/media/2026-11-20-muse-chrome-extension-official-announcement |
| 2026-11-28 | muse | ANZ Medium 文章与英国上线汇总（仅链接、待翻译）的正文 | /docs/muse/sources/official/2026-11-17-medium-anz-muse-stay-in-control、/docs/muse/sources/media/2026-11-24-muse-uk-agentic-commerce-launch |
| 2026-12-04 | dots | Plus、Pro、Business 在 dots 上的固定用量额度；「暂时延长」何时结束 | 官方帮助中心「dot 入门」后续更新 |
| 2026-12-04 | dots | Enterprise 单价的官方说明（目前只有 /docs/industry/sources/media/2026-11-25-meta-muse-alternatives-9-agents 一处，称每个 dot 每月 50、200、500 美元） | help.openai.com 的企业计费页 |
| 2026-12-04 | dots | 加州起诉 OpenAI「智能体在测试中失控」的一手报道，是否涉及 dots | /docs/industry/sources/community/2026-12-02-dots-muse-duet-grok-bot-compared 引 madrobot.blog 2026-11-16 |
| 2026-12-04 | dots | Plus 版与 Pro 版在模型上的差别（系统卡称 Plus 主要由 GPT-6.2 Sol 驱动） | /docs/dots/sources/official/2026-12-02-expanding-dots-to-chatgpt-plus-system-card；系统卡表 1 的数据行未收到 |
| 2026-12-04 | dots | 「批准一次」覆盖范围的官方说明；dot 独立邮箱、会议协助上线后的资料 | /docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet |
| 2026-12-04 | muse | 「月活超过 1000 万」的一手出处与口径（目前只有 TechCrunch 12-01 转述）；J.P. Morgan 2000 万下载、Evercore 520 万日活报告的一手文本与地域口径 | /docs/muse/sources/community/2026-12-02-muse-charm-sale-no-camera-microphone、/docs/muse/sources/community/2026-12-01-muse-dau-52m |
| 2026-12-04 | muse | Confidential VM 的官方公告、开放档位与市场、硬件方案、外部审计；暂不可用功能（语音、电话、Muse Mail 等）的恢复时间 | /docs/muse/sources/official/2026-12-03-help-confidential-virtual-machine 页面无日期 |
| 2026-12-04 | muse | Muse Charm 的用户实测与发货数量、IP54 的官方出处、12 个月后蜂窝套餐价格、美国以外开售计划；Fast Company 设计专访正文 | /docs/muse/sources/media/2026-12-03-meta-muse-charm-design-future-design-studio 仅链接、待翻译 |
| 2026-12-04 | muse | 经浏览器的订位、表单提交是否需要批准的官方规则（用户实测 OpenTable 走到最终按钮前无确认） | /docs/muse/sources/community/2026-11-29-emma-confirmation-boundary |
| 2026-12-04 | muse | 巴西本币价格、WhatsApp 可用性与 25 家连接器的开放进度；黑五、网络周经 Muse 的实际成交额与 DataDome、Accertify 的方法说明 | /docs/muse/sources/official/2026-12-03-muse-brazil-launch、/docs/muse/sources/media/2026-11-30-muse-seven-in-ten-agent-orders |
| 2026-12-04 | claude-duet | 帮助文档「开始使用」的当前版本：五国开放（美国、印度、印度尼西亚、巴西、日本）的原文与生效日期；印度 Team 公开测试、企业私有测试的官方说明；产品页 FAQ（Team 与 Enterprise 未包含）与推广额度条款（含 Team）的不一致 | 资料库中的帮助页快照早于扩展；五国只见 /docs/claude-duet/sources/community/2026-12-01-duet-voice-office-test-14-17 等转述；Team 见 /docs/claude-duet/sources/media/2026-11-25-businessline-duet-india-team-beta、/docs/claude-duet/sources/official/2026-11-23-help-promotional-credit |
| 2026-12-04 | claude-duet | 与本机的连接：「Message to Claude」转交电脑上的 Claude 会话、引导中「连接你的计算机」、桌面应用入口的官方说明；产品负责人所说「全局编排器」的进展 | /docs/claude-duet/sources/community/2026-11-18-claude-duet-review-4spot、/docs/claude-duet/sources/community/2026-11-11-nocode-mba-duet-review；Karan Ahuja 的 X 帖经 /docs/claude-duet/sources/community/2026-11-29-kushal-banda-duet-test-jobs 转述 |
| 2026-12-04 | claude-duet | 定时任务与巡检的规则：无人回应多久暂停、如何恢复；定时任务能否用自定义连接器；排定任务中哪些步骤可不经确认执行；检查频率上限 | /docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day（产品简介「约一周」原文未收）、/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet、/docs/claude-duet/sources/official/2026-11-30-use-claude-duet-proactively-handle-tasks |
| 2026-12-04 | claude-duet | 推广额度的使用情况与 12-31 之后的安排；美国以外地区是否有对应补偿；限额重置加到四次的官方说明 | /docs/claude-duet/sources/official/2026-11-23-help-promotional-credit、/docs/claude-duet/sources/community/2026-12-02-jovin-duet-usage-resets |
| 2026-11-30 | grok-bot | 夜间请求过期后如何告知用户（实测作者事后才发现任务未执行）；「下次始终允许」规则的管理位置 | /docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet |
| 2026-11-30 | grok-bot | 核心团队访谈的录制日期；连接器数量（Offhand「约 400」是自家实测所见）与电话「仅限美国」的官方出处 | /docs/grok-bot/sources/media/2026-11-14-rise-of-ai-coworkers、/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side |
| 2026-12-04 | instinct | 全面重写时的整体缺口：官方帮助文档、审批规则、安全架构与更新日志仍没有；8-26 版与 11-17 版条款、隐私政策原文 | instinct.com 的 Terms / Privacy；/docs/instinct/sources/community/2026-11-20-instinct-terms-authorization-rules、/docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent 的转述 |
| 2026-12-04 | instinct | 厂商对 Resy 封号、Avanti 密码重置、Refractal 测试、11-01 WhatsApp 中断的回应；有无漏洞赏金或第三方审计 | /docs/instinct/sources/community/2026-11-09-instinct-hacked-avanti-password-reset、/docs/instinct/sources/community/2026-11-10-instinct-security-test-refractal |
| 2026-12-04 | instinct | 合作方接入的实际状态：Zocdoc 是否上线、Plaid 测试何时结束、Shop Pay 与 Poppy 协议用在哪些商家；Mac 组件、Telegram 渠道是否存在 | /docs/instinct/sources/community/2026-10-29-zocdoc-instinct-booking、/docs/instinct/sources/community/2026-11-18-plaid-instinct-financial |
| 2026-12-04 | instinct | 邀请制是否放宽（官网 11-28 换成「Text Instinct」）、每日使用额度的规则；10 月寻求 300 亿美元估值传闻的原始报道 | /docs/instinct/sources/official/2026-11-05-instinct-homepage、/docs/instinct/sources/media/2026-12-02-david-senra-noah-shinn-interview |
| 2026-12-04 | lingguang | 晚点聊 190 期蔡伟访谈正文（「框架的弯路」「云主机方案的实际成本」「商业模式的中美差异」等节） | /docs/lingguang/sources/media/2026-11-23-latetalk-190-caiwei 只收了节目页时间轴与附录；小宇宙文字稿需登录 |
| 2026-12-04 | lingguang | 微信 ClawBot、QQ 机器人渠道的实测：绑定方式、身份、能否进群 | /docs/lingguang/sources/media/2026-11-12-leiphone-six-connectors 只有官方能力描述 |
| 2026-12-04 | lingguang | 1.0 三日留存 21.2% 的原始出处（量子位智库还是天眼查） | /docs/lingguang/sources/media/2026-11-04-shuzhibenliu-lingguang-pa-push 与 /docs/lingguang/sources/media/2026-12-02-21jingji-lingguang-vs-muse 说法不一 |
| 2026-12-05 | manus-cue | Windows 版「本地电脑」功能的官方说明与实测：能否在用户电脑上执行任务 | 只有 /docs/manus-cue/sources/media/2026-11-28-innovatopia-cue-hands-on 一张截图；/docs/manus-cue/sources/community/2026-11-20-rankagents-cue-review 称本地执行未验证 |
| 2026-12-05 | manus-cue | Explore 的覆盖地区与推荐依据；日本版「探索日本」是否同一功能 | /docs/manus-cue/sources/official/2026-11-25-cue-agents-explore-launch 只有一条帖子，演示视频未转录 |
| 2026-12-05 | manus-cue | 自动化的事件触发是否已上线（官方称有，Mac 1.0.1 实测只有时间触发）；陌生人来信是否触发任务 | /docs/manus-cue/sources/community/2026-09-29-hanzhang-cue-tutorial |
| 2026-12-05 | grok-bot | 11-30 以后新功能（事件触发、例程购物、语音与电话、MCP、小企业连接器、连接 Tailscale）的开放档位与地区；用量倍数两种口径（x.ai/bot 3.5x/12x 与价格页 4/15/50x Plus）的官方说明 | /docs/grok-bot/sources/official/2026-11-06-changelog、/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool |
| 2026-12-05 | grok-bot | 电话的费用与是否计入用量、通话录音与文字稿保存期限、被叫方删除途径、用户拨入方式；CarPlay 与 Tesla 集成形态 | /docs/grok-bot/sources/official/2026-11-30-giving-grok-bot-a-voice；官方电话说明此前漏看，见 /docs/grok-bot/sources/official/2026-10-28-xai-docs-chat-and-collaboration |
| 2026-12-05 | grok-bot | 群聊是否自 11-30 起改为只读；「Cursor 更名为 Grok Build」的官方出处 | 只有 /docs/grok-bot/sources/community/2026-11-10-grok-bot-review-agentmsgr、/docs/industry/sources/community/2026-12-02-dots-muse-duet-grok-bot-compared 的说法 |
| 2026-12-05 | grok-bot | Ars Technica 11-17（未经批准的行动）与 TheNextWeb 10-16（Musk 称 SpaceX 承担购买失误）两篇报道正文 | /docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents 文末列出标题 |
| 2026-12-05 | grok-bot | 事件触发与监视应用的实际用量；主 Bot 改挂触发器的判断依据；用户保存的技能存放位置；数据经纪商退订的覆盖与效果；Grok Bot 的 DPA；小企业连接器的客户规模与独立案例 | 官方文档与更新日志只有功能说明 |
| 2026-12-05 | microsoft-autopilot | 外部用户或第三方对云端 Autopilot 的实测（新资料的使用经验全部来自微软内部） | Ignite BRK202 称「一小批外部客户」参与打磨 |
| 2026-12-05 | microsoft-autopilot | 许可指南 12 月版删去月用量估算表的原因；Shahine「不必另付月费」与每月固定 100 credits 的关系；最终打包与 GA 日期 | /docs/microsoft-autopilot/sources/official/2026-11-28-copilot-credits-guide-autopilot-pricing、/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot |
| 2026-12-05 | microsoft-autopilot | Goals、群聊与他人消息、多 Autopilot 协作、Windows PC「电脑使用」、受管设备会话的推出时间与文档 | BRK202 列为即将推出；12-03 已知问题称群聊「尚未完全支持」；Mechanics 演示有受管设备会话与自动批准开关 |
| 2026-12-05 | microsoft-autopilot | 沙箱容器（OpenClaw 运行时）的规格与生命周期、与 MXC（Microsoft Execution Containers）的关系 | BRK202 架构说明；12 月许可指南与智能体资源页的 MXC 改称 |
| 2026-12-05 | microsoft-autopilot | 「Scout 约 5 万周活」「数千名员工」的统计口径；2027 年初部署指南 | BRK202 口述；/docs/microsoft-autopilot/sources/official/2026-11-19-autopilot-personal-agent-era-inside-track |
| 2026-12-05 | dots | Plus 全量推出何时完成：12-02 官方博客写「全球」，帮助中心 12-03 仍称 Plus「仍在逐步推出」 | /docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool；官方帮助中心后续更新 |
| 2026-12-05 | gemini-spark | 六国以外各地区使用任务需要哪个套餐：帮助页（12-03）不写套餐，订阅页在 Ultra 下列「抢先使用 Tasks in Gemini 等高级功能（限部分国家）」 | /docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool；Google 订阅页、帮助页后续版本 |
| 2026-12-05 | muse | Merkle 节日购物研究报告原文：Muse 与 Dots 各自的订单、金额、下单零售商与评分细则；经电商平台接入的商品目录（如 DXL）是否开放 Muse 内结账 | /docs/industry/sources/media/2026-12-03-merkle-muse-dots-holiday-shopping-test、/docs/muse/sources/media/2026-12-03-destination-xl-muse-catalog |
| 2026-12-05 | dots | Teams 是否已撤下（官方未说明）；Plus 与 Pro 的具体每日额度；活动视图上线时间 | /docs/dots/sources/media/2026-12-02-the-new-stack-dots-plus-enterprise |
| 2026-12-05 | grok-bot | Latent Space 访谈的音频或文字稿（未存档）；Lauren Tan CODE 演讲中的回滚率与性能数字 | /docs/grok-bot/sources/community/2026-12-03-latent-space-deep-dive-grok-bot-1-0 |
| 2026-12-05 | instinct | 等候名单的时限与放行规则、邀请名额为何因账号而异；隐私政策所述手机应用的发布时间；WhatsApp 接入的技术渠道 | /docs/instinct/sources/media/2026-12-04-antihype-brazil-whatsapp |
| 2026-12-05 | workbuddy | 电脑操控的成功率；Windows 上的计时与积分消耗 | /docs/workbuddy/sources/community/2026-11-28-weixiaoge-computer-use-office |
| 2026-12-05 | gemini-spark | Google 12-02 Tasks 全球扩展的官方公告原文（AI Explained 引的 X 帖未收） | /docs/industry/sources/community/2026-12-01-six-agents-compared-explained-ai |
| 2026-12-05 | claude-duet | 推广额度延长的官方说明与生效日期；2027-01-08 之后的安排 | /docs/claude-duet/sources/official/2026-11-23-help-promotional-credit |
| 2026-12-05 | grok-bot | Bloomberg 周用户 41.8 万的报道原文；MarketWatch 关于 SpaceX 第三季度电话会（付费周用户 80 万）的报道或电话会原文 | /docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte |
| 2026-12-05 | grok-bot | 事件触发「94% 降幅」HR 收件示例的官方原文 | /docs/industry/sources/community/2026-12-04-personal-agent-business-depth |
| 2026-12-05 | grok-bot、claude-duet、dots、muse | Enterpret Feedback Bench 11-29 版原始榜单（声量、Customer Love 计分方法、虚假完成「用户周」明细），目前只有 Alpha Flow 转引 | /docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026 |
| 2026-12-05 | instinct | The Information 2026-09-15 用户规模报道原文（「用户超 10 万」的一手出处）；Dealroom「Personal AI agents are back」（2026-09-30）原文，约 14 亿美元计入哪几轮 | /docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte |
| 2026-12-05 | workbuddy | 腾讯 2026 年第三季度业绩公告及业绩电话会纪要（11-18），日活超 1000 万、年化毛收入超 5 亿美元的原文与口径 | /docs/industry/sources/community/2026-12-04-personal-agent-business-depth |
| 2026-12-05 | muse | 「明年成本效率提升 10 倍以上」与每日电话数（Power 10 / Maximum 20）的一手出处；Similarweb 日活峰值 1024 万的报告；「AI产品榜·应用榜」83.10% 的出处与指标；Visa Agentic Commerce Benchmark 原文；「50% 站内广告位」「22 天 500 万下载」的原始报道 | /docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown、/docs/industry/sources/community/2026-12-04-personal-agent-business-depth、/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao、/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026 |
| 2026-12-05 | today | 天使轮金额与时间、阶跃星辰是否在投资方中、2 亿美元是首轮还是累计；下架后各平台各地区能否安装；推送能否关闭；国内版 36 项连接器清单与可用性 | /docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte、/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao、/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown |
| 2026-12-05 | lingguang | 「安全凭证储存」要填的是什么密钥、与 APASS 的关系，瑞幸连接器能否下单；鲸选AI 实测的日期与灵光版本，高德走哪种连接方式 | /docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao |
| 2026-12-05 | 主题 continuous-execution | 多产品同条件的定时任务长期对照（一个月以上）、各家定时任务成功率 | 目前最长为 AIMultiple 九个工作日（/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day）与 Vasquez 两周 |
| 2026-12-05 | 主题 continuous-execution | 平台自发后台检查（Dots 主动研究、Grok Bot 主 Bot 检查、Muse 系统作业）的频率与是否计入额度；一个典型定时任务每天的实际用量 | 各产品页资料缺口均列有此项 |
| 2026-12-05 | 主题 continuous-execution | 主动消息频率上限与免打扰设置的官方说明（多数产品未公布）；「一次批准」作用范围的官方定义 | /docs/industry/sources/community/2026-11-26-ai-that-texts-you-first 只覆盖 Dots、Poke |
| 2026-12-05 | 主题 runtime | 各家虚拟机规格、单任务超时、并发上限、磁盘容量的官方说明（只有 Gemini Spark 公布了同时 15 个任务）；Dots、Claude Duet、Gemini Spark、Autopilot 的休眠阈值与冷启动时间 | Muse 只有用户实测（/docs/muse/analysis/runtime），Grok Bot 有官方文档加社区拆解 |
| 2026-12-05 | 主题 runtime | 灵光、Today 是否每用户一台环境、持久化与休眠策略；Today「云电脑实为沙箱」的出处 | 目前只见于 Datawhale 综述与鸿煊「到底新在哪」，均无出处 |
| 2026-12-05 | 主题 runtime | 不以 Muse 为样本的环境成本数据；中金研报完整测算 | /docs/industry/sources/community/2026-11-04-cicc-personal-agent-outlook 只有摘要 |
| 2026-12-05 | 主题 runtime | 网站方对 Claude-Agent 标记、Web Bot Auth 等智能体身份声明的接受情况 | — |
| 2026-12-05 | 主题 connectors | 各家连接器的完整清单与读写范围（只有 Today 国际站集成页逐项写明）；授权失效处理（只有 WorkBuddy、Grok Bot 有官方说明） | 各产品页资料缺口 |
| 2026-12-05 | 主题 connectors | Poppy 在任何跟踪产品中的应用内实测；Shopify 开放订单类作用域的时间；OpenAI、Google、Anthropic 对 Poppy 的态度 | /docs/industry/sources/community/2026-11-14-shopify-poppy-file-live-check |
| 2026-12-05 | 主题 connectors | 智能体实际调用连接器与走浏览器的比例（只有 a16z 购物测试）；第三方开发者平台的审核通过率与分成实际数字 | /docs/industry/sources/community/2026-11-23-b2a-economy-how-agents-buy |
| 2026-12-05 | 主题 connectors | 42 号文落地后对 WorkBuddy 电脑操控、灵光、Today 的影响；微信、淘宝向独立智能体开放的计划 | /docs/industry/sources/community/2026-12-04-personal-agent-business-depth |
| 2026-12-05 | 主题 memory | 各家记忆保存期限、备份保留时间；「遗忘」、重置、断开连接器后数据是否真正清除的第三方验证 | Muse 记忆删除审计一文称还没有人测过 |
| 2026-12-05 | 主题 memory | 跨产品同题的记忆测评（准确率、错误记忆比例）；MemoryBench 等厂商自报指标的复测 | MiuLifeBench 只测国内生活场景、只有 Lite 版结果 |
| 2026-12-05 | 主题 memory | 各家记忆导出格式、能否导入竞品；Claude Duet 记忆写入与存放的官方说明；灵光、Manus Cue、Poke 记忆的查看与删除 | — |
| 2026-12-05 | 主题 security | 审查模型的误判率：Muse Sentinel、Dots Auto-review、Grok Bot Auto Review、Autopilot CrossCheck、Duet 分类器均无误报与漏判数字（只有 Anthropic 对同类 auto mode 分类器的数字） | 各产品安全页 |
| 2026-12-05 | 主题 security | 厂商对已披露漏洞的回应：Grok Bot 的 Profero 漏洞链与 Web Bot Auth 伪造、Instinct 的 Vault 标记伪造；12 个产品都没有第三方独立安全审计 | /docs/grok-bot/analysis/security、/docs/instinct/analysis/security |
| 2026-12-05 | 主题 security | 付款出错后的实际赔付：经 Stripe Link、ChatGPT Wallet、AP2 申诉或退款的案例；国内产品（灵光、Today、WorkBuddy）提示注入防护的具体机制 | /docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps |
| 2026-12-05 | 主题 security | 新加坡网络安全局 2026-11-06 关于个人智能体的警告原文（目前只见于一篇无出处的社区文章） | /docs/industry/sources/community/2026-11-10-redaicao-personal-agent-explainer |
| 2026-12-05 | 主题 channels | 渠道接入成本：Poke 付给消息服务商、Dots 付给 Linq 的费用，WhatsApp Business 平台的实际收费；Manus Cue 电话价格的官方出处 | Datawhale、鸿煊只有无出处的用户反馈 |
| 2026-12-05 | 主题 channels | 智能体自有邮箱（@muse.ai、mail.grokbot.com、@bot.cue.im、agent.qq.com）的送达率与商家拒收情况；各家代打电话的成功率、商家拒接率与 AI 披露的一致性 | — |
| 2026-12-05 | 主题 channels | 以用户名义代发时的 AI 标识（Poke、Today、灵光）；Dots 短信渠道的第三方实测与 OpenAI 删去 Teams 的原因；灵光微信 ClawBot、QQ 机器人的实测 | — |
| 2026-12-05 | 主题 devices | Muse Charm 的用户自购实测与销量；各家手机端权限的官方对照（Muse Android 默认通知权限、Grok Bot `user-phone` / `user-device` 工具、Dots Android 深度集成） | 产品设备页资料缺口 |
| 2026-12-05 | 主题 devices | macOS 27.3 正式版后各家 Mac 端本地能力的变化；用户电脑作为执行端的独立实测（Dots 连接电脑、Grok Bot 本地命令、Manus Cue「本地电脑」） | — |
| 2026-12-05 | 主题 devices | 跟踪产品的端侧模型或本地推理分工（资料中没有任何一家公开）；国内产品与手机厂商在系统层的合作（如 Today 与传音控股） | /docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble 只有观点 |
| 2026-12-05 | 主题 models | 按任务选模型的产品（Grok Bot、Today、Poke）的分配规则与比例；Dots 在 Astra、Terra、Sol 之间的选择规则与 Pro 所用模型；Muse 付费档实际运行的模型 | 官方帮助页、系统卡、模型卡的后续更新 |
| 2026-12-05 | 主题 models | 控制或标注底层模型的产品级评测；跟踪产品本身在 ShellBench、MiuLifeBench 一类基准上的成绩；Instinct「接近 Opus 5 级别」的独立验证 | ShellBench、MiuLifeBench 完整版的后续报告 |
| 2026-12-05 | 主题 models | 审查模型（CrossCheck、Auto Review、Duet 分类器）的型号与误判率；各厂商不提供模型选择器的理由 | 安全文档、访谈 |
| 2026-12-05 | 主题 privacy | 多数产品隐私政策原文（Muse 各地区版、Instinct、Manus、Today 两版、WorkBuddy、灵光、Gemini History 说明、Cursor）；个人账户训练开关默认值（Dots、Claude Duet、Grok Bot 个人用户） | 现有说法多来自第三方转述；Poke 隐私政策按收录规则不收 |
| 2026-12-05 | 主题 privacy | 正常使用中对话、记忆、云端计算机数据的保存期限；非用户（通话对象、邮件往来人、群聊成员）的知情、同意与删除途径 | 只有 Dots、Grok Bot 企业文档较完整；他人信息只有 Muse 有官方表态 |
| 2026-12-05 | 主题 privacy | Gemini Spark、Grok Bot、Claude Duet 排除欧洲的原因；国内产品在个人信息保护法与 42 号文下的具体做法；Today 11-27 下架所涉评估的内容 | /docs/industry/sources/community/2026-12-04-personal-agent-business-depth |
| 2026-12-05 | 主题 access-pricing | 各产品每档套餐能跑多少智能体任务（各家只公布令牌、积分、倍数或不公布）；同一任务集在各档上的实际用量实测 | allthingsmuse、Toolcolumn 均称无法按任务排名 |
| 2026-12-05 | 主题 access-pricing | 各产品付费转化率、付费用户数、ARPU 的官方数字；Muse 免费档额度的官方出处 | 目前只有第三方估计与访谈转述 |
| 2026-12-05 | 主题 access-pricing | Dots 临时用量结束后的额度、Duet 研究预览后定价、Manus Cue 抢先体验后价格、Instinct 收费计划、国内产品（灵光、Today 国内版、字节小豆）收费计划 | 各产品官方帮助页与发布说明后续更新 |
| 2026-12-06 | 主题 business | 12 个产品的付费人数与智能体本身的收入；Muse 交易费的费率、对象与开始时间；WorkBuddy 日活与年化收入的一手出处（腾讯 11-18 三季报与业绩电话会原文） | /docs/industry/sources/community/2026-12-04-personal-agent-business-depth 只是转引 |
| 2026-12-06 | 主题 business | 任何一家的单用户实际服务成本或「每次成功交付的完整成本」；主动巡检在总成本中的占比；摩根士丹利 Muse 成本模型原研报 | 目前只有 Z Finance、36氪 转述与匿名社群估算 |
| 2026-12-06 | 主题 business | 交易监测中「Grok」与 Grok Bot、「ChatGPT」与 Dots 的对应关系；Forter、DataDome 以外的智能体交易数据（Stripe 只给倍数不给金额）；Dealroom 49 家公司名单与口径原文 | /docs/industry/sources/media/2026-11-21-forter-ai-shopping-agents-ranked、/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte |
| 2026-12-06 | 主题 reliability | 任何跟踪产品在同一题集上的重复运行（pass^k）数据；接满同样连接器、同一档位的多产品对照；AI Agents Library 计划的同输入重测结果 | 重复运行只见于模型基准（/docs/industry/sources/community/2026-12-03-shellbench-december-update、/docs/industry/sources/community/2026-11-24-miulife-bench）；/docs/industry/sources/community/2026-10-09-aiagentslibrary-dots-spark-muse |
| 2026-12-06 | 主题 reliability | Claire Vo「How I AI」节目的具体分数；AIMultiple 九日测试的事实核查评分；MiuLifeBench 主结果表数值（译文缺失）；Visa Agentic Commerce Benchmark 原文（目前只经王安江、Alpha Flow 转引）；小易转引的「三遍全对不到一半」基准的名称与出处 | /docs/industry/sources/community/2026-10-28-claire-vo-four-agents、/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day、/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown |
| 2026-12-06 | 主题 reliability | 一个月以上的多产品长期对照；国内产品（灵光、Today、WorkBuddy）与海外产品的同题对照；各家事故说明与可用性记录（Meta 无状态页，Poke 状态页内容未收） | — |
| 2026-12-06 | landscape | 国内大厂个人智能体（千问Go!、小豆、小微、小元）的官方发布稿与用户实测 | 现有说法都来自 industry 文章转述，如 /docs/industry/sources/media/2026-11-28-global-ai-pa-china-time-sina、/docs/industry/sources/media/2026-10-21-36kr-agents-blocked；2026-12-06 用户决定暂不纳入跟踪、继续观察（记在 skills/collect-sources/references/tracking.md） |
| 2026-12-06 | landscape | 平台拦截的一手说明：亚马逊封堵 Muse 的声明与日期（9-20 与 9 月底两种写法）、达美与摩根大通的限制、淘宝拦截 Dots | 现多经智东西、中国新闻周刊、甲子光年转述 |
| 2026-12-06 | landscape | Poppy 成员名单的一手核对（OpenAI、Anthropic 是否加入），工信部 42 号文原文 | /docs/industry/sources/community/2026-10-06-introducing-personal-agent-protocol 称 OpenAI 为设计伙伴，/docs/industry/sources/media/2026-10-21-36kr-agents-blocked 称「暂未入局」；42 号文只有具体深刻转述 |
| 2026-12-13 | muse business | 留存判断矛盾：摩根士丹利称与 Facebook 持平，Sensor Tower（经 Adweek）称日活周增速不足 1%；Sensor Tower、摩根士丹利报告的一手文本 | /docs/muse/sources/media/2026-12-07-allthingsmuse-morgan-stanley-downloads、/docs/muse/sources/media/2026-12-11-adweek-muse-growth-stalled |
| 2026-12-13 | muse business | Meta One 专业方案的档位价格、用量上限与开放市场；「交易费 10 倍以上」只有 TechCrunch 英文转述、无电话会原文 | /docs/muse/sources/media/2026-12-10-muse-adobe-hubspot-integrations、/docs/muse/sources/media/2026-12-09-muse-messenger-facebook |
| 2026-12-13 | muse connectors | 目录规模无共同口径（Bloomberg「60 多个」、社区统计 143 个、Akkad 称 3,000 多个提交）；3,000 多个提交中上线多少；欧盟无官方伙伴名单 | /docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick、/docs/muse/sources/media/2026-12-10-muse-gulf-launch-arab-news、/docs/muse/sources/community/2026-12-08-muse-eu-no-country-list-no-euro-prices |
| 2026-12-13 | muse connectors | 12-10 七个商务连接器的写回范围与逐项审批设置；Airtable 上线时间；trivago、ALL Accor 能否在 Muse 内完成预订 | /docs/muse/sources/community/2026-12-12-aihomebuilding-seven-connectors-meta-one、/docs/muse/sources/community/2026-12-12-museexplained-business-connectors-check、/docs/muse/sources/official/2026-12-07-accor-all-accor-muse |
| 2026-12-13 | muse connectors | 新加坡 OCBC、渣打封堵的一手文件；韩国平台拦截是否专门针对 Muse | /docs/muse/sources/community/2026-12-07-muse-singapore-banks-block-ocbc、/docs/muse/sources/media/2026-12-10-muse-korea-hands-on-asiae |
| 2026-12-13 | muse reliability | PSIVal 的模型通过率对应不到产品实际使用的模型与算力档，题库与运行日志不公开；MatrAIx 用模拟数据，Muse 受测时的套餐与模型未说明 | /docs/muse/sources/official/2026-12-11-psival-personal-superintelligence-benchmark、/docs/industry/sources/community/2026-12-03-personal-agent-eval-report |
| 2026-12-13 | muse reliability | 欧盟 12-07 开放后无实测，韩国只有 Korea Times 一篇；Charm 连接与语音稳定性无系统数据；定时任务准时性只有 PC Watch 一次测量 | /docs/muse/sources/media/2026-12-10-korea-times-muse-korea-launch、/docs/muse/sources/media/2026-12-11-verge-muse-charm-review、/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test |
| 2026-12-13 | muse access-pricing | 欧盟覆盖国家、语言与欧元价无官方说法；香港上线无 Meta 一手稿；市场总数口径不一（30 多国、21 国加欧盟与香港），Meta 无完整名单 | /docs/muse/sources/official/2026-12-07-muse-eu-launch、/docs/muse/sources/community/2026-12-08-muse-eu-no-country-list-no-euro-prices、/docs/muse/sources/community/2026-12-10-muse-korea-nz-hk-gulf-europe |
| 2026-12-13 | muse access-pricing | 台湾价格三种说法（网页 NT$530/2,700 与 App NT$650/3,300、只列 650/3,300、669/3,299）；加购令牌无官方价目；新西兰升级界面未写币种 | /docs/muse/sources/community/2026-12-10-meta-muse-taiwan-guide、/docs/muse/sources/media/2026-12-10-muse-taiwan-launch-test、/docs/muse/sources/community/2026-12-10-muse-new-zealand |
| 2026-12-13 | muse access-pricing | Meta One 专业方案中 Muse 的价格与地区、小企业版是否另收费；Bloomberg 称可「购买更多电话」与帮助页每日固定次数不完全一致 | /docs/muse/sources/community/2026-12-12-museexplained-business-connectors-check、/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick |
| 2026-12-13 | muse security | Gmail 发信审批卡出现「一律允許此接收者」，与连接器指南「发邮件属敏感写、不能设为始终允许」不一致；日历改写、移动删除邮件是否需审批、如何判定收件箱文字为指令均无规定；审批卡过期规则只有用户报告的约 30 分钟；审批率与每日审批次数 | /docs/muse/sources/media/2026-12-10-muse-taiwan-launch-test、/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test、/docs/muse/sources/community/2026-12-11-aihomebuilding-approval-fatigue |
| 2026-12-13 | muse security | 小企业版与 Meta One 团队工作区的审批角色与逐项规则；Meta 对新加坡银行封堵的回应 | /docs/muse/sources/community/2026-12-12-aihomebuilding-seven-connectors-meta-one、/docs/muse/sources/community/2026-12-07-muse-singapore-banks-block-ocbc |
| 2026-12-13 | muse privacy | 「不用私信训练」与 11-16 邮箱帮助页不一致，12-07 全球版控制说明稿未收；欧盟稿只说用户「将能」决定训练、未写默认值；欧盟版数据处理是否不同、挪威以外的欧盟数据保护机构表态；导出文件的实际内容 | /docs/muse/sources/official/2026-12-07-muse-eu-launch、/docs/muse/sources/official/2026-11-16-help-email-addresses、/docs/muse/sources/community/2026-12-05-muse-quitting-what-you-keep |
| 2026-12-13 | muse channels | Messenger、Facebook 入口无 Meta 一手稿（入口位置、国家、与 Muse 应用的对话与记忆同步）；MC164 称 TechCrunch 写「WhatsApp 明年推出」，库存 TechCrunch 原文无此句；12 月新市场能否用 WhatsApp、Muse Mail、Chrome 扩展无统一官方对照；WhatsApp 新工具上线时间与代发身份标示 | /docs/muse/sources/community/2026-12-10-muse-messenger-facebook-claim-check、/docs/muse/sources/media/2026-12-09-muse-messenger-facebook、/docs/muse/sources/media/2026-12-11-gsmarena-whatsapp-tools-leak |
| 2026-12-13 | muse continuous-execution | 巡检间隔说法不一（Muse 自述 15 分钟、第三方解析 30 分钟）；批准卡有效期与过期处理；MatrAIx 主动性低于均值与多篇实测「最主动」相反 | /docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test、/docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison、/docs/industry/sources/community/2026-12-03-personal-agent-eval-report |
| 2026-12-13 | muse memory | 「下载你的 Muse 数据」的实际内容（目标、定时任务能否导出）；记忆与新证据冲突时是否先核对；草稿与他人邮件中的文字何时被记成指令 | /docs/muse/sources/community/2026-12-05-muse-quitting-what-you-keep、/docs/industry/sources/community/2026-12-03-personal-agent-eval-report |
| 2026-12-13 | muse runtime | 虚拟机规格与回收 10 月与 12 月实测不一（2 vCPU、100 GB、空闲几分钟回收 对 4 vCPU、150 GiB、每几小时替换），不明是规格变化还是测量条件不同 | /docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison、/docs/muse/sources/community/2026-12-10-meta-muse-taiwan-guide |
| 2026-12-13 | muse models | Charm 语音模型的名称、规模与和 Wonder、Spark 的分工；PSIVal 只公布 Meta 自家模型；台湾社区稿称订阅帮助页写两档都跑 Wonder，库存 11-04 版帮助页无此说法，宜重收 | /docs/muse/sources/community/2026-12-07-muse-charm-model-gap、/docs/muse/sources/official/2026-12-11-psival-personal-superintelligence-benchmark、/docs/muse/sources/official/2026-09-08-help-about-subscriptions |
| 2026-12-13 | muse devices | CarPlay 无官方公告与国家名单；Mac 应用各市场可用性；美国以外 Charm 高级语音、笔记、电话、短信不可用且无日期；商店规格无拆解核实，无经 Muse 下单 Charm 的买家记录 | /docs/muse/sources/media/2026-12-07-macrumors-muse-carplay、/docs/muse/sources/official/2026-12-07-muse-eu-launch、/docs/muse/sources/media/2026-12-08-muse-charm-review-impress-watch |
| 2026-12-13 | workbuddy | 国际版开放地区、Pro+ 与 Ultra 的上线日期、具体模型列表；各模型积分倍率的官方出处（目前只有社区截图）；「订阅优先」「夜间折扣」规则 | /docs/workbuddy/sources/official/2026-12-11-intl-pricing-details、/docs/workbuddy/sources/community/2026-12-07-smzdm-billing-points-analysis |
| 2026-12-13 | workbuddy | 远程控制下线与回归的官方说明和日期；微信客服号被删的原因；截图提问出自哪个版本（社区称 5.12.3，更新日志 5.12.3 只有修复） | /docs/workbuddy/sources/community/2026-12-11-workbuddy-remote-control-returns、/docs/workbuddy/sources/community/2026-12-09-workbuddy-screenshot-question |
| 2026-12-13 | workbuddy | 雷鸟 iO、Flyme AIOS 接入的方式与可用范围；苹果 iWork 接入的官方原文、版本要求 | /docs/workbuddy/sources/media/2026-12-11-rayneo-io-workbuddy、/docs/workbuddy/sources/media/2026-12-08-ithome-workbuddy-apple-iwork |
| 2026-12-13 | workbuddy | QuestMobile 10 月办公赛道报告原文；「年化收入是腾讯会议两倍以上」比的是哪项指标 | /docs/industry/sources/media/2026-12-05-techstar-office-agent-personal-agent |
| 2026-12-13 | microsoft-autopilot | Mark Smith 单租户三天实测之外的外部实测，尤其美国客户的长期使用；浏览器使用到达 Autopilot 的时间 | nz365guy.com 后续文章；Message Center 关于 Autopilot 浏览器的通告 |
| 2026-12-13 | today | 打电话能力的官方说明（上线日期、地区、收费）；张小珺访谈的文字稿 | Today 官网与更新日志；小宇宙节目文字稿或第三方整理 |
| 2026-12-13 | today、poke | PersonalAgentEval 中两者的分项与案例（目前只有排行榜总分） | MatrAIx 排行榜页的各产品详情 |
| 2026-12-13 | manus-cue | Cloud Computer 两档 12-10 不再列出的原因；12-09 改名的官方说明 | Cue 帮助中心、官方 X 帐号 |
| 2026-12-13 | claude-duet | 推广额度 2027-01-08 之后的安排；每 24 小时 75 美元限额的适用条件；结束预览后新加入用户有无限额重置；各套餐能跑多少任务的官方数据 | /docs/claude-duet/sources/official/2026-12-10-help-promotional-credit-december |
| 2026-12-13 | claude-duet | EEA、英国、瑞士开放时间；Enterprise 私有测试的条件、管理控制与数据规则 | /docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet |
| 2026-12-13 | claude-duet | Duet 专门的训练说明、保存期限与数据区域；Team 所有者可见的「其他数据」；Team 管理 FAQ 原文（不用组织默认模型、须提供最新两个 Opus 版本的出处）；Compliance API 何时纳入 Duet 聊天 | 目前训练只有 CyberQ 记录的引导页一句，/docs/claude-duet/sources/media/2026-12-11-cyberq-taiwan-prompt-injection-test |
| 2026-12-13 | claude-duet | Fable 5.2 选项的正式上线日期与投入程度档位；Duet 启动的 Claude Code 会话是否继承模型设置；简报与检查的默认模型和档位 | /docs/claude-duet/sources/community/2026-12-11-coolkid-duet-review |
| 2026-12-13 | claude-duet | 检查频率的官方数字与可调范围（官方「每隔几小时」、Duet 自称每小时、用户看到每天约 5 次）；12-10 后无人回应自行暂停的规则 | /docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test |
| 2026-12-13 | claude-duet | Duet 给 Claude Code 会话发消息是否每次出批准卡（DO16 与帮助页说法不一，实测首次都出卡）；询问减少约三分之一的口径；12-10 官方预告「未来几天分享」的保护设计说明 | /docs/claude-duet/sources/official/2026-12-10-work-new-rhythm-claude-duet |
| 2026-12-13 | claude-duet | 云端计算机与浏览器虚拟机的官方规格、休眠与回收（只有 Qiita、ComputingForGeeks 的用户观测）；「切换到你的 Chrome」的方式与平台；Windows 入口是否正式支持 | /docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison |
| 2026-12-13 | claude-duet | 12-10 后的多日实测：浏览器接管、Mac computer use、Fable 5.2 对比 Opus 5.5；经邮件和消息联系 Duet、内置密码管理器的上线；Microsoft 365 连接器是否可用 | — |
| 2026-12-13 | gemini-spark | 12-03 中东北非博客「符合条件的用户」星号脚注的内容；Google 订阅页、帮助页、公告对开放范围的口径何时统一（12 月第三方分成 190 国免费与六国 / 只随 AI Pro 两派） | /docs/gemini-spark/sources/official/2026-12-03-tasks-gemini-mena-free、/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan、/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan |
| 2026-12-13 | gemini-spark | 免费档用量上限（32K 上下文、每五小时刷新只见第三方转述）的官方页；Daily Brief 与任务计划的关系；Gemini Minis 与 Task 的关系；PersonalAgentEval 两个总分（25.7 与 34.2）哪个是最终口径 | /docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse、/docs/industry/sources/community/2026-12-03-personal-agent-eval-report |
| 2026-12-13 | dots | 官方「dot 每日上限」与 Plus 用户用量页所见与 Codex 共用的 5 小时、每周额度的关系；Plus、Pro 每日上限的数字；Enterprise 固定费率的档位与价格 | /docs/dots/sources/community/2026-12-12-dots-plus-small-business-test（待翻译）、/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot |
| 2026-12-13 | dots | dot 邮箱何时向 Plus 开放、发送上限数字、Enterprise 预览何时结束（MacRumors 称已向 Enterprise 提供，官方称预览期默认关闭） | /docs/dots/sources/official/2026-12-08-relnotes-email-your-dot、/docs/dots/sources/media/2026-12-08-macrumors-dots-email-addresses |
| 2026-12-13 | dots | 外呼测试的范围、地区、费用，被叫方同意与录音，商家退出如何执行；外呼的一手实测 | /docs/dots/sources/official/2026-12-09-dot-call-business-opt-out、/docs/dots/sources/media/2026-12-09-dots-outbound-calls-test |
| 2026-12-13 | dots | 云端 VM 规格的官方说明（目前只有 Qiita 用户实测 Kata、9 CPU、9.7 GiB、20 GB /workspace）；快照周期改动的原因与现行天数；闲置停机时间 | /docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison、/docs/dots/sources/official/2026-11-05-docs-dots-security |
| 2026-12-13 | dots | Astra 6.3 之后 dots 是否更换模型；PersonalAgentEval 测 dots 时的套餐与模型；Sengi 同题盲评中 dots 的分数 | /docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe、/docs/industry/sources/community/2026-12-03-personal-agent-eval-report、/docs/industry/sources/community/2026-12-11-sengi-grok-bot-recruiting-test |
| 2026-12-13 | dots | 朝鲜 Biz 称 Dots 与韩国 8 家平台合作的 OpenAI 一侧说明（其中 4 家同在 Muse 韩国合作名单，可能混淆）；Codex CLI 中 Dot 是否正式推出；推送通知送达不稳定的原因 | /docs/industry/sources/media/2026-12-10-muse-pickle-dots-korea-test、/docs/dots/sources/media/2026-12-09-dots-support-codex-cli、/docs/dots/sources/community/2026-12-08-dots-plus-first-use-notifications |
| 2026-12-13 | grok-bot | 主 Bot check-in 的频率与触发条件、是否计入用量；个人用户能否自行关闭检查（12-07 文档只写「不时」、关闭仍要联系支持） | /docs/grok-bot/sources/official/2026-11-19-xai-docs-initiative |
| 2026-12-13 | grok-bot | 共享聊天与 Slack 频道里由谁审批、能否用请求者的应用：11-16 Team Bot 文档称由被回答的人审批，12-08 审批文档称「没有人能」；管理员如何管理成员例程（「不存在团队级的例程列表」与更新日志「可在聊天中获取、暂停、删除」） | /docs/grok-bot/sources/official/2026-11-16-xai-docs-team-bots、/docs/grok-bot/sources/official/2026-12-08-docs-approvals-and-auto-review |
| 2026-12-13 | grok-bot | SOC 2 Type 1 报告本身（范围、日期）；个人与 Team 用户能否查看 Bot 的操作记录（审计日志与 Action Recording 只对 Enterprise）；Enterprise 导出会话内容时成员是否知情 | /docs/grok-bot/sources/official/2026-11-05-docs-security、/docs/grok-bot/sources/official/2026-12-08-docs-logging-and-audit |
| 2026-12-13 | grok-bot | Cursor 改称 Grok Build 的官方公告与生效日期；cursor.com 价格帮助页是否随之改版或下线 | /docs/grok-bot/sources/official/2026-10-28-xai-docs-faq（12-10 版起全文改称）、/docs/industry/sources/community/2026-12-02-dots-muse-duet-grok-bot-compared |
| 2026-12-13 | grok-bot | Apple Health 数据的保留期限、训练用途、适用 Grok Build 还是 xAI 的隐私政策；Apple Watch 应用能否审批、看进度；Android 有无对应连接器 | /docs/grok-bot/sources/media/2026-12-04-grok-bot-apple-health、/docs/grok-bot/sources/community/2026-12-10-the5krunner-apple-watch-health |
| 2026-12-13 | grok-bot | 更新日志 v1.10.0–v1.10.2 中 Private Inference、Auto、所有者模型、默认模型的含义与用户能否设置 | /docs/grok-bot/sources/official/2026-11-06-changelog |
| 2026-12-13 | grok-bot | 计算机保留期适用哪个套餐（更新日志 v0.79.2 标 Teams，12 月文档标 Enterprise）；专用出口 IP 的开通条件与费用；tailnet 短名称能否访问（私有网络文档与 v1.10.0 说法不一） | /docs/grok-bot/sources/official/2026-12-04-docs-recommended-configuration、/docs/grok-bot/sources/official/2026-11-05-docs-private-networks |
| 2026-12-13 | grok-bot | PersonalAgentEval 的任务数、每个智能体运行次数与测试日期；Sengi 招聘测试的测试日期与重复运行；「礼貌等待」（每轮汇报后停下）是否普遍 | /docs/industry/sources/community/2026-12-03-personal-agent-eval-report、/docs/industry/sources/community/2026-12-11-sengi-grok-bot-recruiting-test |
| 2026-12-13 | grok-bot | 协作 Projects 与 Meeting accounts 的开放时间；群聊只读与恢复的官方记载；群聊与多 Bot 的用量消耗 | /docs/grok-bot/sources/media/2026-12-11-testingcatalog-collaborative-projects、/docs/grok-bot/sources/community/2026-11-30-grok-bot-group-chat-removed |
| 2026-12-14 | workbuddy | 教师认证奖励活动页原文、所领积分的有效期；「成长计划」积分改 7 天有效的官方条文（现有两篇社区文章） | /docs/workbuddy/sources/media/2026-12-13-ithome-teacher-credits、/docs/workbuddy/sources/community/2026-12-12-nemo-cnblogs-browser-test |

## 分析中发现的资料页问题

分析时发现的资料页问题（标签、products、日期、摘要与原文或官方资料不符等）记在这里。分析阶段不改资料页；用户要求处理时按 collect-sources 的规则修改，并在「处理」栏写明结果。

| 日期 | 资料 | 问题 | 处理 |
| --- | --- | --- | --- |
| 2026-11-12 | /docs/industry/sources/community/2026-10-27-dayuyanmoxing-muse-dots-explained | 第 03 节称 Dots「不走虚拟机路线」，与官方不符 | 2026-11-13 收录说明加注，原文照录 |
| 2026-11-12 | /docs/industry/sources/community/2026-10-15-naishi-what-can-it-do | Dots 比价、自驾规划案例转述自鲸选AI 那篇，未注出处，不是独立证据 | 2026-11-13 收录说明加注 |
| 2026-11-12 | /docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps | Dots 未实测（4.0 为暂列）；「只能在桌面设置」已过时 | 2026-11-13 收录说明加注 |
| 2026-11-12 | /docs/industry/sources/community/2026-11-03-yilun-ai-personal-agent-overhyped | Dots、Manus CUE 只在开头提到一句，products 列入不准 | 2026-11-13 products 删去 dots、manus-cue |
| 2026-11-12 | /docs/industry/sources/media/2026-10-02-ithome-five-proactive-agents | 收录说明称 Gemini Spark、Autopilot 不在跟踪清单内，已过时 | 2026-11-13 改为「收录时不在，之后已加入」 |
| 2026-11-12 | /docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs | date 为 10-01，内容截至 11-02 | 无需改：已有 updatedAt 与收录说明 |
| 2026-11-12 | /docs/dots/sources/community/2026-10-16-rabbitdaisuke-dots-model-ab-test | 标题中的「A/B 测试、降级」是作者推断 | 无需改：收录说明已写明 |
| 2026-11-12 | /docs/dots/sources/community/2026-10-09-fsr-dots-tested | 只收节选 | 无需改：fidelity 已标节选，缺的章节记入资料缺口 |
| 2026-11-12 | /docs/dots/sources/official/2026-11-05-docs-dots-security | 打了「模型」标签，内容是评估表 | 无需改：「模型」标签包括评估 |
| 2026-11-12 | /docs/industry/sources/community/2026-11-10-shiyan-ten-overseas-cases | 标「实测评测」，实为转述 Reddit 截图 | 无需改：收录说明已写明二手、无原帖链接 |
| 2026-11-12 | /docs/industry/sources/media/2026-10-21-36kr-agents-blocked | 页面元数据日期与显示日期不一致 | 无需改：dateNote 已说明 |
| 2026-11-12 | /docs/industry/sources/media/2026-10-22-skift-wyndham-ai-booking-agents | 待翻译 | 留给翻译 agent |
| 2026-11-13 | /docs/muse/sources/community/2026-11-04-muse-101-agentic-commerce | 内容摘要称 Personal Agent Protocol「由 Sierra 与 Meta 于 10 月 6 日宣布」，正文没有这个日期；正文的 10 月 6 日对应 Citi 报告见报日 | 2026-11-13 内容摘要改为「由 Sierra 与 Meta 共同开发」，删去日期 |
| 2026-11-13 | /docs/muse/sources/media/2026-11-05-muse-40-percent-agentic-traffic-human | 正文称「Instacart 率先在 Muse 内提供原生购物车」，而 Instacart 那篇写明购物车组件未经 Meta 证实、没有上线日期，说法比来源更确定 | 无需改：原文如此；分析中以 Instacart 页为准 |
| 2026-11-13 | /docs/muse/sources/media/2026-11-06-who-blocks-agents | All Things Muse 汇总 CNBC、WSJ、Bloomberg 等的报道，属二手，但收录说明没有写明，也没有 basedOn；只打了「安全」标签，内容主要是平台拦截与零售合作（连接器、商业） | 2026-11-13 收录说明注明二手，补 basedOn；标签改为连接器、商业与规模、安全 |
| 2026-11-13 | /docs/muse/sources/media/2026-11-09-cloudflare-agent-identity-paper | 同为 All Things Muse 转述，数字（72%、33%）是二手，收录说明未注明转述、没有 basedOn | 2026-11-13 收录说明注明数字转引，补 basedOn |
| 2026-11-13 | /docs/muse/sources/media/2026-11-08-threads-muse-assistant | 标签「发布」，内容是研究者发现的未发布功能 | 2026-11-13 标签改为功能更新、交互渠道 |
| 2026-11-13 | /docs/muse/sources/media/2026-11-09-india-pricing-ahead-of-launch | 标签「发布」，内容是印度上线前的定价前瞻，价格来源（The Hindu）未说明消息源 | 2026-11-13 删去「发布」；收录说明注明价格未说明消息源 |
| 2026-11-13 | /docs/muse/sources/media/2026-09-25-yahoo-finance-muse-manage-money | 标签「实测评测」不准：理财能力的描述多来自 Meta 宣传，不是实测；收录的是 10-06 存档快照，10-22 更新未收 | 2026-11-13 「实测评测」改为「连接器」；收录说明注明描述多来自 Meta 宣传（10-22 更新未收已有说明） |
| 2026-11-13 | /docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs | 标签「实测评测」，作者说明未做同任务实测，全部依据厂商文档 | 2026-11-13 删去「实测评测」 |
| 2026-11-13 | /docs/industry/sources/community/2026-10-28-claire-vo-four-agents | 节选只有任务清单和时间轴，没有评分和结论，「实测评测」标签下对 Muse 没有可用结果 | 无需改：收录说明已写明文字稿未取得；记入资料缺口 |
| 2026-11-13 | /docs/industry/sources/community/2026-10-22-aiagentslibrary-duet-vs-muse | 正文称 Muse 测试在 9 月 27 日和 10 月 10 日，技能一段又写「10 月 8 日的一次测试」 | 无需改：原文（original.md 第 127 行）如此，译文忠实 |
| 2026-11-13 | /docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview | 「单论价格来说 Muse 更划算」出现在 Cue 小节（电话 9.9 美元/月、起价约 20 美元之后），比较对象不明 | 无需改：原文如此；分析不引用这句 |
| 2026-11-13 | /docs/industry/sources/community/2026-11-03-xiaowang-ai-0-1-percent | 作者自称没用过 Muse，对 Muse 只有概念讨论，products 列入 muse 依据弱 | 2026-11-13 products 改为空，收录说明注明 |
| 2026-11-13 | /docs/muse/sources/media/2026-10-12-36kr-wang-openclaw-origin | 与另一篇 36 氪 Wang 访谈整理同源（David Senra 访谈），两篇不是独立证据 | 无需改：分析中按同一来源引用 |
| 2026-11-13 | /docs/muse/sources/media/2026-10-12-36kr-wang-openclaw-origin | 正文把 Alexandr Wang 写作「汪滔」（36 氪原文译名），收录说明未注明，易误读为另一人 | 2026-11-13 收录说明注明「汪滔」即 Alexandr Wang |
| 2026-11-13 | /docs/industry/sources/community/2026-10-31-mingyi-personal-agent-industry-chain | 把「日活超 250 万、两周留存 23%」写成 Q3 财报电话会披露；Z Finance 同组数字注明出自 Sensor Tower | 2026-11-13 收录说明加注，原文照录 |
| 2026-11-13 | /docs/muse/sources/community/2026-10-04-juai-muse-discussion | 讨论者称 Muse「没有 Subagent」，与官方安全文章和文件导出不符，资料页未加注 | 2026-11-13 收录说明加注，原文照录 |
| 2026-11-13 | /docs/muse/sources/media/2026-11-09-muse-apple-watch | MacRumors 称 Muse「内置于 Instagram、Facebook 等 Meta 应用」，官方只提 WhatsApp，疑与 Meta AI 混淆，摘要照录未注；/docs/industry/sources/community/2026-10-16-feixue-personal-agent-comparison 有同样说法 | 2026-11-13 两篇收录说明加注，原文照录 |
| 2026-11-13 | /docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview | iCloud 相册暴露、「拒绝 Messages 权限后仍同步 18.7 万条 iMessage」无出处，库中无一手资料；/docs/industry/sources/community/2026-11-06-hongxuan-what-is-new 重复此说，且「记忆无关闭开关」未注出处 | 2026-11-13 两篇收录说明加注出处缺失 |
| 2026-11-13 | /docs/industry/sources/community/2026-11-03-proactive-ai-agents-compared | 称 Muse「没有事件触发」「仅限美国」，与官方帮助文档、NYT 实测和已开放地区不符；为案头综述无实测 | 2026-11-13 收录说明加注，原文照录 |
| 2026-11-13 | /docs/industry/sources/community/2026-11-05-ai-agents-compared-small-business | 称 Muse「仅限美国」，与官方不符 | 无需改：收录说明已写明「仅限美国」与事实不符 |
| 2026-11-13 | /docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps | Marketplace 事件写成 Muse「接受了他从未批准的低价」、日期 9 月 26 日，与卫报（双方谈定价格、9-28 报道）细节不符 | 2026-11-13 收录说明加注，原文照录 |
| 2026-11-13 | /docs/industry/sources/community/2026-11-10-redaicao-personal-agent-explainer | 称当事人为「测评博主」，无出处；卫报为普通用户 Matt Robb。/docs/muse/sources/community/2026-10-09-ugoearn-five-task-types 的同一事件也未注出处 | 2026-11-13 两篇收录说明加注，原文照录 |
| 2026-11-13 | /docs/muse/sources/media/2026-11-09-times-muse-uk-launch | 「用户超过 1100 万」与 Meta 口径（美加 1000 万人设置）不一致；/docs/muse/sources/media/2026-11-09-india-pricing-ahead-of-launch 写「两个月下载超 1000 万次」 | 无需改：原文如此；分析中并列口径 |
| 2026-11-13 | /docs/muse/sources/community/2026-11-12-tuya-cloud-devices-skill | 11-12 仍称 Muse 仅在美国和加拿大可用，已过时 | 无需改：厂商原话；分析中以官方为准 |
| 2026-11-13 | /docs/muse/sources/media/2026-11-05-muse-launches-mexico | 正文称眼镜「已经运行由 Muse 驱动的助手」，又转述 Meta「计划增加」眼镜兼容，前后矛盾 | 无需改：原文如此；分析中写明说法不一 |
| 2026-11-13 | /docs/claude-duet/sources/official/2026-10-21-introducing-claude-duet | 正文写「Pro、Max 和 Ultra」，而 10-21 的发布说明只写 Pro 和 Max，Ultra 是 10-30 由 Max 20x 改名而来；正文在 10-30 之后被改过，updatedAt（10-23）与 dateNote 未反映 | 2026-11-13 dateNote 补记 Ultra 改名与正文改动，updatedAt 不变 |
| 2026-11-13 | /docs/claude-duet/sources/official/2026-10-30-help-get-started-with-claude-duet | dateNote 称旧译文「已移除，待重新翻译」，但正文已是 11-10 新版译文、translation 为已翻译，dateNote 过时 | 2026-11-13 dateNote 改为「2026-11-10 按新版重新翻译」 |
| 2026-11-13 | /docs/claude-duet/sources/official/2026-11-05-product-page | 连接器列表含 Microsoft/Office 365，帮助文档称 Microsoft 365 尚不可用 | 无需改：官方两处说法不一，分析中并列 |
| 2026-11-13 | /docs/industry/sources/community/2026-11-03-turingmiloy-deepseek-super-agent | 对 Duet 只在产品罗列中提到一句，products 列入 claude-duet 依据弱 | 2026-11-13 用户决定移出资料库，资料页已删除（主要讲 DeepSeek，跟踪产品只被罗列） |
| 2026-11-13 | /docs/industry/sources/media/2026-11-08-china-newsweek-personal-agents | 11-08 仍称 Muse 只向美国和加拿大开放，已过时 | 无需改：原文如此；分析中以官方为准 |
| 2026-11-13 | /docs/industry/sources/media/2026-10-31-allthingsmuse-shop-pay-off-platform | 待翻译 | 留给翻译 agent |
| 2026-11-13 | /docs/muse/sources/media/2026-10-27-allthingsmuse-nvidia-muse-partnership | 内容转述 NVIDIA、AMD 公告和路透社（975 亿美元），与 /docs/muse/sources/media/2026-10-28-allthingsmuse-amd-epyc-powers-muse 一样没有 basedOn | 2026-11-13 两篇补 basedOn，收录说明注明转述 |
| 2026-11-13 | /docs/grok-bot/sources/official/2026-11-05-docs-teams、/docs/grok-bot/sources/official/2026-11-05-help-shared-bots | dateNote 称旧译文「已移除，待重新翻译」，但 translation 为已翻译，正文已含 11-10 新增内容（Bot sharing、发布草稿等），dateNote 过时 | 2026-11-13 dateNote 改为「2026-11-10 按新版重新翻译」 |
| 2026-11-13 | /docs/grok-bot/sources/official/2026-11-05-help-connect-apps | 译文「让每个 Bot 拥有自己的电子邮件地址」，原文是「gives your Bots their own email address」；agent-email 页写明地址属于用户、不属于某一个 Bot，译文易误读 | 2026-11-13 译文改为「让你的 Bot 拥有自己的电子邮件地址」 |
| 2026-11-13 | /docs/grok-bot/sources/official/2026-09-04-grok-bot-procurement、/docs/grok-bot/sources/official/2026-09-22-grok-bot-customer-support、/docs/grok-bot/sources/official/2026-10-20-incident-sweep、/docs/grok-bot/sources/official/2026-10-27-grok-bot-sales、/docs/grok-bot/sources/official/2026-11-02-data-bot | 标签「实测评测」，内容是厂商自述的内部用例，数字（节省金额、70 小时等）无独立验证，不是第三方实测 | 2026-11-13 删去「实测评测」；采购一篇补「商业与规模」 |
| 2026-11-13 | /docs/grok-bot/sources/official/2026-11-05-docs-use-cases | 标签「功能更新」，正文只是按岗位给出的提示建议，没有功能更新或日期 | 2026-11-13 删去「功能更新」 |
| 2026-11-13 | /docs/grok-bot/sources/community/2026-10-04-james-pember-grok-bot-is-really-good | 只打了「实测评测」，正文还涉及连接器、持续执行和竞争格局 | 2026-11-13 补「连接器」「持续执行」 |
| 2026-11-13 | /docs/grok-bot/sources/media/2026-10-07-cybernews-bank-data-slack | 正文第 52 行残留网页的「广告」字样 | 2026-11-13 删去 |
| 2026-11-13 | /docs/grok-bot/sources/community/2026-11-09-weilaiyilai-what-is-grok-bot | 标题「Grok Bot  / Personal Agent   是什么？」含多余空格，疑为原文替换产品名的残留，收录说明未提 | 2026-11-13 标题合并空格，收录说明记下原标题与正文开头标题 |
| 2026-11-13 | /docs/grok-bot/sources/official/2026-11-05-docs-overview | 小标题「每个 Bot 都有一台计算机」与下一节「你的 Bot 共用一台计算机」措辞不一；发布稿（/docs/grok-bot/sources/official/2026-08-11-introducing-grok-bot）也写「有自己的计算机」与「共用一台」，多篇社区资料据此写成每个 Bot 一台 | 无需改：原文如此；分析中以「同一账号共用一台、每个 Bot 有自己的屏幕」为准并说明说法来源 |
| 2026-11-13 | /docs/grok-bot/sources/official/2026-10-28-xai-docs-settings-and-notifications | 称应用有「20 多种语言」，同批 FAQ（/docs/grok-bot/sources/official/2026-10-28-xai-docs-faq）称桌面端 37 种、手机端 12 种 | 无需改：官方两处说法不一，分析中并列 |
| 2026-11-13 | /docs/industry/sources/community/2026-10-10-jingxuan-dots-11-days、/docs/industry/sources/community/2026-10-14-agent2048-china-quiet、/docs/industry/sources/community/2026-10-23-wanqu-opc-how-to-choose、/docs/industry/sources/community/2026-10-28-pmjiutong-what-is-personal-agent、/docs/industry/sources/community/2026-11-04-lingluo-personal-ai-center | 对 Cue 只有一句罗列（wanqu 那句说的是早期网页版 Manus，不是 Cue；jingxuan 那句「Manus说你抄我的Cue」无出处），products 列入 manus-cue 依据弱 | 2026-11-13 五篇 products 删去 manus-cue |
| 2026-11-13 | /docs/industry/sources/community/2026-10-16-feixue-personal-agent-comparison | 称 Cue「可以读取你的邮箱、电话、钱包以及电脑数据」，官方是智能体自己的邮箱、电话、钱包和电脑，收录说明未加注 | 2026-11-13 收录说明加注，原文照录 |
| 2026-11-13 | /docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview、/docs/industry/sources/community/2026-11-06-hongxuan-what-is-new | Cue 小节的用户反馈（电话 9.9 美元/月、「先免费一个月，之后起价约 20 美元」、重启容器换住宅 IP、号码绑定代理 IP）没有注明出处，鸿煊照搬；「约 20 美元」指套餐还是电话不明。收录说明只注了 Muse 相关的无出处说法 | 2026-11-13 两篇收录说明加注 |
| 2026-11-13 | /docs/manus-cue/sources/community/2026-09-29-xiangxiang103-manus-2-cue-hands-on | 「公开码据报道只给前 1000 名」「Meta 收购二十多亿美元」「Plus 19.99 美元、云电脑 39 美元（网友实测）」没有出处；把肖弘谈 Manus 本体云上 Computer Use 的话用在 Cue 上。收录说明未提 | 2026-11-13 收录说明加注 |
| 2026-11-13 | /docs/industry/sources/community/2026-11-10-qianzai-answer-to-follow-up | 内容摘要称「灵光断开应用不删除记忆」，正文中这一点说的是 OpenAI Dots（「断开应用只停止新的信息共享」），没有关于灵光的对应句 | 2026-11-13 内容摘要改为正文所述的 OpenAI 与 LightVela 设置 |
| 2026-11-13 | /docs/industry/sources/community/2026-10-15-naishi-what-can-it-do | 与灵光有关的只有「调用本机 Claude Code」一例，且转述自特工宇宙内测文、未注出处；products 列入 lingguang 依据弱 | 2026-11-13 收录说明加注灵光两例转述自特工宇宙；products 保留（文中有专门段落） |
| 2026-11-13 | /docs/industry/sources/community/2026-11-01-heikafei-personal-agent-panorama | 对灵光只有一小节三行介绍，products 列入 lingguang 依据弱 | 无需改：有专门小节，全景介绍中列入合理；分析未引用，已记入 uncited |
| 2026-11-13 | /docs/industry/sources/community/2026-10-30-shenghuoyoubianliang-big-tech-defense | 关于灵光仅两段；「设备」标签对应的是手机入口的论述，与设备主题关系弱 | 无需改：复核后「设备」对应第四节手机入口与端云分工，属设备主题 |
| 2026-11-13 | /docs/lingguang/sources/community/2026-10-28-xiaoxiang-lingguang-2-hands-on | 称灵光「背后站着整个阿里生态」，与极客公园、AI故事计划所述蚂蚁与阿里接口隔离、淘宝无法接入不符 | 无需改：作者观点；分析中以实测为准 |
| 2026-11-13 | /docs/lingguang/sources/community/2026-10-13-tegongyuzhou-beta-hands-on | 「Linux 云电脑」「第三方 Harness」等细节为内测期作者观察，含推测，官方只写「独立云端实例」 | 无需改：收录说明已写明含推测；分析中注明 |
| 2026-11-13 | /docs/lingguang/sources/community/2026-11-01-zfinance-lingguang-2-vs-muse | 11-01 称打车、外卖未覆盖，11-04 已新增哈啰打车连接器；韩歆毅判断、「10%」无出处 | 无需改：原文如此；分析中注明时间差与无出处 |
| 2026-11-13 | /docs/lingguang/sources/community/2026-10-27-kaerdeaiwozi-lingguang-15-apps | 支付宝前称无通用接口、后称「原生打通」；米家 18 台设备与极客公园的限流失败不一致 | 无需改：内测期版本变化与不同账号；分析中并列 |
| 2026-11-13 | /docs/lingguang/sources/media/2026-11-05-ebrun-lingguang-weekly-tasks | 运营数据与请求分类占比未注明出自哪份官方材料；中金研报未给报告名 | 无需改：原文如此；分析中标为厂商自报、二手 |
| 2026-11-13 | /docs/today/sources/official/2026-09-20-today-assistant-benchmark | tags 含「实测评测」，但正文是评测框架方法论，写明「目前什么都还没测」，没有任何实测数据 | 2026-11-13 tags 去掉「实测评测」，改为 [模型] |
| 2026-11-13 | /docs/today/sources/media/2026-10-01-founderpark-today-china-launch | tags 未含「开放与价格」，正文有基础版永久免费、注册送 1 亿 Tokens + 1 个月 Pro | 2026-11-13 tags 加「开放与价格」 |
| 2026-11-13 | /docs/industry/sources/media/2026-10-21-zfinance-qi-junyuan-today | 「模型」「运行环境」标签对应的是 Muse 与行业成本测算，Today 只有融资一段；Muse 单用户成本前文「3 至 130 美元」、后文「3 至 128 美元」 | 2026-11-13 复核后无需改：标签按全文打，文中有「模型能力成为刚需」一节和「CPU 沙箱与计算环境」成本层，模型、运行环境两个标签成立；成本数字原文如此 |
| 2026-11-13 | /docs/industry/sources/community/2026-10-19-chaoyong-top15 | 标签含「安全」，但 Today 部分几乎全部转引晚点访谈，没有独立的安全信息 | 无需改：安全标签可能对应其他产品；分析中以晚点原文为准 |
| 2026-11-13 | /docs/today/sources/official/2026-08-03-what-is-today | 页面日期 2026-08-03 已称在 Mac、iOS、Android「正式上线」「目前免费」，与晚点「全球版 9 月 8 日上线」、品玩「9 月 9 日开启公测」及后来的 20/200 美元订阅不一致；页面 dateModified 2026-09-15 | 无需改：原文如此；分析中并列各说法 |
| 2026-11-13 | /docs/today/sources/media/2026-10-24-zhinengyongxian-today-ten-questions | 正文称「自 9 月 9 日起陆续上线了国际版和国内版本」，摘要称「9 月先在美区上线，两周后国内版跟上」；竞品数字（Muse 活跃约 400 万等）为团队口述无出处 | 无需改：原文如此；分析中并列并标为团队口述 |
| 2026-11-13 | /docs/industry/sources/community/2026-10-18-datawhale-personal-agent-overview | 关于 Today 的「扫描本地磁盘」「海外用户批评」「云电脑只是沙箱」三处断言均无出处 | 无需改：作者观点；分析中注明无出处 |
| 2026-11-13 | /docs/today/sources/media/2026-10-08-geekpark-today-ten-days | 「Muse 被曝近 19 万条用户对话记录遭泄露」无出处，与鸿煊综述「18.7 万条 iMessage」说法不同 | 无需改：原文如此；Today 分析未采用 |
| 2026-11-13 | /docs/industry/sources/community/2026-11-06-hongxuan-what-is-new | 关于 Gemini Spark 的段落（Antigravity、Google Cloud 专用虚拟机、50 个活动计划等）与 Datawhale 综述几乎逐句相同，参考文献 [1] 即该文；收录说明没有提示，容易被当作两个独立来源 | 已改：收录说明注明 Spark 段落与 Datawhale 综述几乎逐句相同（2026-11-13） |
| 2026-11-13 | /docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps | 把 Daily Brief 算作 Spark 的功能（I/O 发布稿中是另一个智能体）；「最多 15 个定时或事件触发的任务」与官方口径（同时运行 15 个、活跃计划 50 个）不同；「默认用收件箱衍生的摘要训练」无出处 | 无需改：原文如此；Gemini Spark 分析中注明 |
| 2026-11-13 | /docs/industry/sources/media/2026-10-02-ithome-five-proactive-agents | 「资料截至 2026-10-01」的比较表仍把 Spark 的模型列为 Gemini 3.5 系列，8-13 起已改用 3.7 Flash；「每项任务一台临时 VM」未注出处 | 无需改：原文如此；Gemini Spark 分析中注明 |
| 2026-11-13 | /docs/workbuddy/sources/official/2026-11-02-help-assistant-guide | 正文主体是微信、企业微信、QQ、飞书、钉钉六种渠道的接入步骤，tags 只有连接器、运行环境、安全，缺「交互渠道」 || 2026-11-13 tags 补「交互渠道」 |
| 2026-11-13 | /docs/workbuddy/sources/official/2026-11-02-help-assistant | 讲助理（即时通讯远程控制）的定位与接入平台，tags 缺「交互渠道」 || 2026-11-13 tags 补「交互渠道」 |
| 2026-11-13 | /docs/workbuddy/sources/official/2026-09-24-help-overview | tags 含「发布」，但正文只是产品简介，没有发布日期或事件 || 2026-11-14 删去「发布」标签 |
| 2026-11-13 | /docs/workbuddy/sources/official/2026-11-02-help-model | 正文写 `workbuddy/models.json`，提示框又写 `~/.codebuddy/models.json`，路径口径不一 | 无需改：原文如此，模型页已并列写出 |
| 2026-11-13 | /docs/industry/sources/media/2026-11-08-china-newsweek-personal-agents | 称 Buddy One 是 10 月底发布的「协同体系智能体」，帮助中心写的是跨腾讯办公产品的会员与积分体系 | 无需改：原文如此，开放与价格页并列两种说法 |
| 2026-11-13 | /docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent | 称 WorkBuddy 这类桌面端 Agent「下次找它还得重新交代」，与官方记忆页不符；文中未实测 WorkBuddy | 无需改：作者观点，记忆页已注明以官方为准 |
| 2026-12-04 | /docs/workbuddy/sources/media/2026-10-30-quantianhoukeji-buddy-one-integration | 90 亿次任务请求、Token 增长 50 倍、500 强覆盖 50%、5 万伙伴、20 万 Skills 均未注明出处与截止日期 | 无需改：原文如此，商业与规模页注明为媒体转述的腾讯口径 |
| 2026-12-04 | /docs/workbuddy/sources/community/2026-12-01-chanpinbiji-step5-hands-on | 开头称新模型「限免 2 周」，后文称 Step 5「不限免」，前后矛盾 | 无需改：原文如此，模型页与价格页并列写出 |
| 2026-12-04 | /docs/workbuddy/sources/community/2026-11-30-guozhen-cross-device-migration、/docs/workbuddy/sources/community/2026-11-15-gdplay-cross-device-migration | 郭震把首页改版归在 5.11.3（更新日志记在 5.11.0）；迁移的版本要求 gdplay 写 5.9.3+、郭震与甲木写 5.11.3+ | 无需改：作者说法，分析页按更新日志写版本 |
| 2026-12-04 | /docs/workbuddy/sources/community/2026-11-30-yujipeng-erp-cost-workflow | 「TVP • WorkBuddy 有方」专栏约稿，收录说明已注明；23 个工作日对比等数字无第三方核实 | 无需改：分析页注明约稿性质 |
| 2026-11-14 | /docs/poke/sources/media/2026-04-08-techcrunch-agents-easy-as-text | 内容摘要称客户数「两个月内增长 10 倍」，正文是「过去几个月里增长了 10 倍」 | 2026-11-14 摘要改为「过去几个月」，与译文一致（原文 original.md 第 107 行为 past couple of months） |
| 2026-11-14 | /docs/poke/sources/official/2026-07-23-docs-release-notes、/docs/poke/sources/official/2026-11-09-faq | 发布说明 2026-06-18 写网站地址 yourname.poke.com，FAQ 写 yourname.poke.site | 无需改：官方两处说法不一，分析中并列 |
| 2026-11-14 | /docs/poke/sources/official/2026-11-09-faq、/docs/poke/sources/official/2026-11-09-docs-creating-recipes | FAQ 称「还没有推荐计划」，Creating Recipes 有 Payouts 与拉新收益，两处未交代关系 | 无需改：原文如此，连接器页注明 |
| 2026-11-14 | /docs/industry/sources/community/2026-11-05-ai-agents-compared-small-business | products 含 microsoft-autopilot，但正文实际比较的是 Copilot Cowork，Autopilot 只在两三处提及（引用的是微软 6 月博文） | 无需改：products 依据弱，不是标签错误；分析中只用作 Cowork 价格对照 |
| 2026-11-14 | /docs/industry/sources/media/2026-10-02-ithome-five-proactive-agents | 比较表称 Autopilot 为云端托管、「官方未公布直接存取本机文件」、2026 年 9 月进入私有预览，与 Learn 文档的 Scout 桌面应用和 6 月 Frontier 实验版不同 | 无需改：原文如此，描述的是 9 月后的 Autopilot；运行环境与开放页并列两种说法 |
| 2026-11-14 | /docs/microsoft-autopilot/sources/media/2026-06-05-testingcatalog-scout-frontier、/docs/microsoft-autopilot/sources/community/2026-06-06-copilotatwork-scout-not-just-assistant | 模型版本一处为 GPT 5.5，一处为「最高到 5.4 的 GPT 变体」 | 无需改：两篇原文不同，模型页并列 |
| 2026-11-15 | /docs/industry/sources/community/2026-11-04-tegongyuzhou-persom-context-performance | products 含 instinct，但正文只在开头一句提到 Instinct，其余是 Persom（未跟踪）的介绍；products 依据弱 | 2026-11-15 products 去掉 instinct（用户决定） |
| 2026-11-15 | /docs/industry/sources/media/2026-10-27-wired-every-major-ai-agent | 标签只有「实测评测」；正文开头有一段列出六款产品的价格，可考虑补「开放与价格」 | 无需改：价格只占一段，不补标签（用户 2026-11-15 决定） |
| 2026-11-15 | /docs/industry/sources/media/2026-09-17-techcrunch-instinct-muse-phone-calls、/docs/industry/sources/media/2026-10-22-skift-wyndham-ai-booking-agents、/docs/industry/sources/media/2026-10-31-allthingsmuse-shop-pay-off-platform、/docs/industry/sources/community/2026-10-06-introducing-personal-agent-protocol、/docs/industry/sources/community/2026-11-13-releasing-personal-agent-protocol-1-0 | translation 仍为「待翻译」，分析时据 original.md 和摘要 | 待翻译 |
| 2026-11-15 | /docs/muse/sources/media/2026-11-10-ebay-blocks-third-party-ai-agents | 只打了「安全」标签，内容主要是平台拦截智能体（连接器）和 Uber、DoorDash 的智能体订单数（商业与规模） | 2026-11-15 标签改为连接器、商业与规模、安全 |
| 2026-11-15 | /docs/muse/sources/media/2026-10-05-muse-phone-call-beta、/docs/muse/sources/media/2026-11-14-muse-59-percent-agentic-traffic-human-october、/docs/muse/sources/media/2026-11-13-poppy-1-0-live、/docs/muse/sources/media/2026-11-13-muse-chrome-extension | All Things Muse 的四篇分别转述 404 Media 与 Reuters、HUMAN 报告、Sierra 发布稿、TestingCatalog，收录说明只写「直接下载」，没有注明二手，也没有 basedOn | 2026-11-15 四篇均补 basedOn（HUMAN、Sierra、TestingCatalog 三篇另补 basedOnUrl），收录说明注明转述、属二手 |
| 2026-11-15 | /docs/muse/sources/media/2026-11-13-poppy-1-0-live、/docs/muse/sources/media/2026-11-13-muse-chrome-extension | 正文称 Sierra「周四」发布、TestingCatalog「周四」报道，2026-11-13 是周五 | 无需改：原文如此；分析以页面日期和官方稿为准，正文已注明 |
| 2026-11-15 | /docs/muse/sources/community/2026-11-11-muse-read-my-ballot | 中文标题「读回来时漏掉了一个我没发现的冲突」易误读为 Muse 漏掉冲突，实际是 Muse 指出了选民自己没发现的冲突（英文原标题同样含糊） | 2026-11-15 收录说明加注原标题含义（Muse 指出了选民漏看的冲突） |
| 2026-11-15 | /docs/muse/sources/community/2026-11-08-phone-calls-disclosure-gap | 标题「没人告诉店里那是 AI」比正文强：正文称 Muse 可能已在每通电话中自报身份，只是公开资料无从得知 | 2026-11-15 收录说明加注：未公布不等于未披露 |
| 2026-11-15 | /docs/muse/sources/community/2026-10-14-peter-yang-ten-workflows | 摘要「每年省 800 多美元」是 Yang 自述，含 Xfinity 需本人回电、未落实的部分；文字稿为 All Things Muse 整理，视频未存档 | 2026-11-15 摘要注明 Xfinity 部分未落实，落实的是 AT&T 每年 480 美元 |
| 2026-11-15 | /docs/industry/sources/community/2026-10-10-pap-personal-agent-protocol-deep-dive | 日期 10-10，原文称「规范今天已发布」，读的应是 1.0 之前的预览版，摘要「通读 PAP 规范全文」未注明版本 | 2026-11-15 收录说明注明读的是 1.0 之前的版本 |
| 2026-11-15 | /docs/industry/sources/community/2026-11-13-releasing-personal-agent-protocol-1-0 | products 含 instinct、manus-cue，依据只是设计伙伴名单（Instinct 首批，Cue、Manus 在新增名单中） | 2026-11-16 products 去掉 instinct、manus-cue（用户决定） |
| 2026-11-15 | /docs/muse/sources/community/2026-11-13-united-bans-agent-booking | 标签「商业与规模」依据弱：正文没有 Muse 的用户或收入数字，与商业相关的只有美联航「不想要中间商」的立场 | 无需改：按整篇判断，航空业对智能体分销的立场属商业话题，可保留 |
| 2026-11-28 | /docs/industry/sources/media/2026-11-15-ai-agent-usage-limits-compared | products 含 microsoft-autopilot，但正文（original.md 无 Autopilot 一词）只讲消费级 Microsoft 365 Copilot 套餐，与企业版 Autopilot 不是同一商品；products 依据弱 | 2026-11-28 products 去掉 microsoft-autopilot，收录说明注明（用户决定）；Autopilot 开放与价格页仍作消费级 Copilot 对照引用 |
| 2026-11-28 | /docs/microsoft-autopilot/sources/official/2026-10-30-whats-new-copilot-october-2026 | 称 Autopilot「跨用户的本地文件和它自己的远程计算机运行」，11-17 后的应用卡、要求页、FAQ 都称无法访问本地文件夹或应用；页面为第 5 版（11-13 修改），保留理由仍写「Learn 文档仍只描述 Scout 桌面应用」，已过时 | 无需改：官方两处说法不一，运行环境页并列；保留理由可由收集一侧酌情更新 |
| 2026-11-28 | /docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents | 称微软未说明 Autopilot 是否需要 Microsoft 365 Copilot 许可证或消耗 Copilot Credits，与同期 Learn 要求页不符 | 无需改：原文如此，开放与价格页注明 |
| 2026-11-28 | /docs/microsoft-autopilot/sources/media/2026-11-20-redmondmag-autopilot-rollout | 「会话仅限云端或可在受管设备本地运行」「设置决定某些操作可否自动批准」两处，与 Learn 文档（无法访问本地、自动审查无管理员设置）不一致，出处为未收的 Microsoft Mechanics 演示 | 无需改：原文如此，运行环境页与安全页并列 |
| 2026-11-28 | /docs/microsoft-autopilot/sources/official/2026-11-28-autopilot-product-page | 推出对象写「拥有 Microsoft Copilot、Agent 365 和按用量计费策略的客户」，要求页与 MC1557730 未把 Agent 365 列为前提 | 无需改：官方两处说法不一，开放与价格页并列 |
| 2026-11-28 | /docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure | 写「激活向导的五个步骤」，表格列六行 | 无需改：原文（original.md 第 70 行 five steps）如此 |
| 2026-11-28 | /docs/muse/sources/media/2026-11-23-walmart-agent-gateway-black-friday | 内容摘要里残留「（L10）」「（L13）」等行号标记，是编辑时的残留 | 2026-11-28 删去收录说明与摘要中的行号标记 |
| 2026-11-28 | /docs/muse/sources/community/2026-11-02-muse-review-personalagentbench | 内容摘要称「文末还给出考试成绩（10 月 20 项任务完成 58%）」，正文「Meta Muse 在我们的考试中表现如何」一节只指向结果页，没有这个数字；58%（36–77）出自同站的拆解页 /docs/muse/sources/community/2026-11-11-muse-teardown-personalagentbench | 2026-11-28 摘要改为「文末指向同站的考试结果页（正文未给出分数）」 |
| 2026-11-28 | /docs/muse/sources/community/2026-11-27-museexplained-black-friday-purchase-check、/docs/muse/sources/community/2026-11-27-emma-sweepstakes-trend-check | 标签含「实测评测」，但前者是黑五前一天的检索核查（正文自述「11 月 26 日的检索」），后者 dateNote 和正文都写明「不是抽奖应募的实测」，两篇都没有作者实测 | 2026-11-28 两篇去掉「实测评测」标签 |
| 2026-11-28 | /docs/muse/sources/media/2026-11-23-montana-ag-investigation-muse、/docs/muse/sources/media/2026-11-24-cma-statement-uk-launch-muse | 两篇都是监管机构自己发布的声明（蒙大拿州司法部、英国 CMA），一篇放在 official/、一篇放在 media/，类型目录不一致；official/ 在其他页面指 Meta 官方，蒙大拿通稿放在这里容易被当作 Meta 一方的说法 | 2026-11-28 蒙大拿通稿移到 media/，source-types.md 记入监管机构声明归 media/（用户决定） |
| 2026-11-28 | /docs/industry/sources/media/2026-11-05-36kr-pro-intent-consumption-entry、/docs/industry/sources/community/2026-11-04-tegongyuzhou-persom-context-performance | products 列入 muse，但全文各只提到一次 Muse（前者主讲 Karpo，后者主讲 Persom，都不在跟踪清单内），products 依据弱 | 2026-11-28 两篇 products 去掉 muse（用户决定） |
| 2026-11-28 | /docs/muse/sources/community/ 下 AI Home Building 站的 45 篇 | publisher 有三种写法：「AIHomeBuilding」27 篇、「AI Home Building」15 篇、「aihomebuilding」3 篇；同站不同作者署名、文风一致，统一写法后便于识别同一来源 | 2026-11-28 publisher 统一为「AIHomeBuilding」（多数写法，18 篇改动） |
| 2026-11-28 | /docs/muse/sources/community/2026-11-12-muse-goes-global-five-countries | 内容摘要写敏感端点份额「增长了三倍多」，正文写「增长了两倍多」 | 无需改：原文为 more than tripled（8.9% 到约 28%），中文「增长了两倍多」即变为三倍多，两处意思一致 |
| 2026-11-28 | /docs/muse/sources/community/2026-11-19-emma-muse-free-vs-paid、/docs/muse/sources/community/2026-11-22-emma-spark-vs-wonder、/docs/muse/sources/community/2026-11-22-emma-spark-vs-wonder-long-tasks | 以「免费档 Spark、付费档 Wonder」为前提，与官方 11-06 特化模型博文的说法不完全一致 | 无需改：收录说明已写明「照录作者的前提与实测结果，不作定论」；分析中注明 |
| 2026-11-28 | /docs/muse/sources/community/2026-11-20-muse-smart-home-tuya-skill | 文中称 Tuya PR #61 仍未合并，与 11-10 已合并的核查不符 | 无需改：收录说明已写明，照录原文 |
| 2026-11-28 | /docs/muse/sources/community/2026-10-14-detect-muse-ai-agent | 页面日期 10-14，正文含 11-14、11-16 的内容 | 无需改：updatedAt 为 2026-11-16，dateNote 已说明 |
| 2026-11-28 | /docs/muse/sources/media/2026-10-31-verge-diy-muse-charm、/docs/muse/sources/media/2026-10-12-36kr-wang-openclaw-origin 等 muse 目录下 22 篇 | frontmatter 没有 products 字段 | 无需改：collect-sources 只要求 industry 资料列 products，产品目录下的资料按目录归属 |
| 2026-11-28 | /docs/muse/sources/community/2026-11-27-thesalon-muse-walmart-black-friday | 内容摘要称作者「经沃尔玛 Agent Gateway 买了两台打印机」，正文只写 Muse 关掉浏览器结账、请作者一键连接 ShopPay，没有写明最终走的是 Agent Gateway 还是 ShopPay 路径；保留理由「网关结账两种路径的对照」也据此而来 | 2026-11-28 摘要改为「经沃尔玛连接器」，保留理由注明正文未写明结账路径 |
| 2026-11-28 | /docs/industry/sources/media/2026-11-21-forter-ai-shopping-agents-ranked、/docs/industry/sources/media/2026-11-24-forter-agentic-bfcm-2026 | products 含 grok-bot，但原文只写「Grok（xAI）」，「Grok Bot」出现 0 次，可能含 Grok 应用内购物；同表的 ChatGPT 未对应 dots，两者归属口径不一致；products 依据弱 | 待用户决定；分析中注明「未说明是否等于 Grok Bot」 |
| 2026-11-28 | /docs/industry/sources/media/2026-11-24-forter-agentic-bfcm-2026 | dateNote 称数字为 2026-11-26 取文时的快照，同一句又写「网络周截至 11 月 27 日为去年 105 倍」，取文日期早于数据截止日 | 待收集一侧核对取文日期或时区 |
| 2026-11-28 | /docs/grok-bot/sources/community/2026-11-23-timeline-footsteps-quota | 标题写减少 50%，正文 568→274 为 52%，图注剩余 42%、用量 58% | 无需改：收录说明已注明标题与正文的差异；分析采用正文数字 |
| 2026-11-28 | /docs/grok-bot/sources/community/2026-11-17-newcore-unattended-data-requests、/docs/industry/sources/community/2026-11-23-agentconnect-always-on-routing | 两篇作者都是同类产品厂商（MCP 网关、常驻智能体平台），结论带产品立场 | 无需改：NewCore 收录说明已注明；分析中写明作者立场 |
| 2026-12-04 | /docs/industry/sources/community/2026-10-01-assistant-benchmark-travel-report | 摘要和收录说明称「10 月 13 日更新把订票速度权重调为旅行分 40%、综合分重算」，original.md 中没有任何更新说明（只有「订票速度占 40%」） | 2026-12-04 删去：original.md 与原网页（2026-12-03 版）都只有「40% booking speed」标签，没有更新说明；摘要改为「综合分中订票速度占 40%」，dateNote 删去该句 |
| 2026-12-04 | /docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day | 摘要写「11 月 2 日起连续九个工作日」，正文图表写「2026 年 11 月 4 日起的 9 个工作日」 | 2026-12-04 摘要改为 11 月 4 日：原文为「9 weekdays from November 4, 2026」，至 11-16 正好 9 个工作日 |
| 2026-12-04 | /docs/dots/sources/media/2026-12-02-techcrunch-dots-plus | 原文首段「such as Instinct, Meta’s Muse, and Fo.」被截断，收录说明未注明 | 2026-12-04 收录说明注明存档原文该句不完整、照原样保留 |
| 2026-12-04 | /docs/dots/sources/media/2026-12-02-the-verge-dots-plus-80-dollars | 标题「降低每月 80 美元」，正文没有 dots 降价的表述，80 美元是 Plus 与 Pro 起价之差 | 无需改：原标题即「dropped the cost of Dots by $80 a month」，分析页已说明含义 |
| 2026-12-04 | /docs/industry/sources/community/2026-11-26-ai-that-texts-you-first | 表中写「Android 上的 iMessage 或 RCS」，iMessage 不在 Android 上 | 无需改：原文即「iMessage or RCS on Android」 |
| 2026-12-04 | /docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents、/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost 等 | 称 dots「仅限 Pro」「EEA、英国、瑞士不可用」，与 12-02 后的官方说法不符 | 无需改：属发表时的状态，分析页按日期并列 |
| 2026-12-04 | /docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet | 提取笔记把作者写成「Zapier 作者」；作者是 Medium 的 Zoya Vasquez，文中另引一位 Zapier 作者的同类经历 | 无需改：资料页正确，是提取笔记的错误，分析页已按原文写 |
| 2026-12-04 | /docs/muse/sources/community/2026-12-01-muse-dau-52m | 正文把 Evercore ISI 分析师写作 Mahoney，original.md 为「マハニー」（Mahaney），同日另一篇 /docs/muse/sources/community/2026-12-01-muse-20-million-downloads-share-check 写 Mahaney | 2026-12-04 译文 4 处改为 Mahaney |
| 2026-12-04 | /docs/muse/sources/community/2026-12-02-muse-charm-sale-no-camera-microphone | 标题与结论称 Meta 官方未列 Charm 的摄像头与麦克风，12-03 的官方首发稿与帮助页已写明前后摄像头和麦克风，该说法只对 12-02 的产品页成立 | 2026-12-04 收录说明加注已被 12-03 官方首发稿与帮助页更正，原文照录 |
| 2026-12-04 | /docs/muse/sources/community/2026-09-23-spotify-muse-integration、/docs/muse/sources/community/2026-12-03-zocdoc-muse-appointment-booking | 分别是 Spotify 新闻室和 Zocdoc 的官方新闻稿（服务方一手公告），却归在 community/ | 2026-12-04 不移目录：source-types.md 规定 official/ 只放厂商（Meta）一方的说法，合作方新闻稿归 community/（同 Close 更新日志）；两篇收录说明注明是合作方官方稿，Zocdoc 篇注明数字为自家数据、无基数 |
| 2026-12-04 | /docs/muse/sources/media/2026-12-02-techradar-muse-charm-hands-on | 原文称 Charm「all the processing is done locally」，与官方「Charm 里是同一个 Muse」及照片、对话回到手机应用的描述不符；资料页未加注 | 2026-12-04 收录说明加注，原文照录；分析页未采信 |
| 2026-12-04 | /docs/industry/sources/media/2026-11-15-ai-agent-usage-limits-compared、/docs/industry/sources/community/2026-11-22-four-agents-twenty-dollars、/docs/industry/sources/media/2026-12-01-datadome-ai-agents-black-friday-2026 | products 列入 claude-duet 依据弱：三篇 `original.md` 都 0 次提到 Duet，文中「Claude」指 Claude 产品整体（Pro、Cowork）或按 Claude / Anthropic 统计的流量。另，twenty-dollars 一文 Cowork 并入日期前后写法不一（9-16 与 11-12）。claude-duet 分析未引用，已记入 uncited | 2026-12-04 三篇 products 都去掉 claude-duet，收录说明写明理由（用户决定） |
| 2026-12-04 | /docs/claude-duet/sources/community/2026-11-18-claude-duet-review-4spot | 收录说明称「仅限美国」已过时、Duet 已扩展到印度、印度尼西亚、巴西、日本，但未给出处与日期；正文没有这一内容 | |
| 2026-12-04 | /docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan | date 为 10-22，正文价格与开放地区按 12-02 核查（Duet 五国候补），引用时容易把 11 月下旬的扩展误读为 10-22 的状态；建议在 dateNote 写明内容时点 | |
| 2026-12-04 | /docs/industry/sources/media/2026-11-15-ai-agent-usage-limits-compared | products 含 gemini-spark，但原文「Spark」「Task」出现 0 次，只讲 Gemini 应用整体的订阅倍数与定时操作；写于 11-15，「定时操作属于付费档」在 11-17 后已过时 | 待收集一侧判断是否保留 gemini-spark；分析中作为 Gemini 整体口径引用并注明过时 |
| 2026-12-04 | /docs/gemini-spark/sources/community/2026-11-25-heysidekick-tasks-vs-google-tasks | tags 只有「安全」，正文还涉及记忆与上下文（Task 线程与 Google Tasks 清单之别）、连接器（Workspace 单一连接）、开放与价格（地区限制） | 待收集一侧补标签 |
| 2026-12-04 | /docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan | 12-03 更新版仍写 Tasks in Gemini 只在 AI Pro 与 Ultra 上、「免费应用或 AI Plus 上没有」，与官方 11-17 六国免费、12-02 起 190 国免费不符；收录说明未提示 | 待收集一侧在收录说明注明该说法与官方不符；Gemini Spark 分析中注明 |
| 2026-11-30 | /docs/grok-bot/sources/media/2026-11-14-rise-of-ai-coworkers | 访谈称 Team Bots「大约两周前」推出，官方 Team Bots 公开 beta 是 2026-09-28，页面日期 11-14 可能是发表日而非录制日；dateNote 未说明录制时间 | 待收集一侧核对录制日期，补进 dateNote |
| 2026-11-30 | /docs/grok-bot/sources/media/2026-11-14-rise-of-ai-coworkers | tags 只有「持续执行、运行环境」，正文大量涉及安全（身份与信任）、交互渠道（Slack、X 私信）、商业与规模（内部用例） | 待收集一侧补标签 |
| 2026-11-30 | /docs/grok-bot/sources/media/2026-11-14-rise-of-ai-coworkers | 转录稿有多处疑误（Slack chart、shared launch bot 等），译注已逐处标出；同姓的 Lauren Tan（团队）与 Garry Tan（主持人）在摘要里都写作「Tan」 | 无需改：译注已标；分析中写全名区分 |
| 2026-12-04 | /docs/instinct/sources/community/2026-09-30-zfinance-noah-shinn-interview | linkTitle 写「Noah Shinn 访谈全译」，收录说明却写「文中未说明是全译还是节译」，二者矛盾；建议 linkTitle 改为「访谈整理」之类 || 2026-12-04 linkTitle 改为「Z Finance：Noah Shinn 访谈整理」，instinct 分析页链接文字同步 |
| 2026-12-04 | /docs/industry/sources/media/2026-11-21-forter-ai-shopping-agents-ranked、/docs/industry/sources/media/2026-11-24-forter-agentic-bfcm-2026 | dateNote 开头称近 7 天为 11 月 26 日–12 月 2 日、90 天为 9 月 4 日–12 月 2 日，现存 original.md 已是 11 月 27 日–12 月 3 日、9 月 5 日–12 月 3 日（ranked 篇 dateNote 没有提这次滚动；bfcm 篇 dateNote 后文提了，但开头未改）；引用份额数字时无法确定对应哪个窗口，建议统一到存档版本 || 2026-12-04 两篇 dateNote 开头改为 12-04 取文、近 7 天 11-27 至 12-03、90 天 9-05 至 12-03，并注明此前变化见各条更新记录；页面标注的更新日期按 updatedAt 改为 12-03、12-04 |
| 2026-12-04 | /docs/instinct/sources/community/2026-11-24-instinct-hidden-cost-free-agent | 原文称可通过「WhatsApp、iMessage 或 Telegram」使用 Instinct，库中其他资料（官网、实测、Offhand 对照）都没有 Telegram；收录说明未注明此说法未见佐证 || 2026-12-04 收录说明注明 Telegram 说法库中未见佐证，原文照录 |
| 2026-12-04 | /docs/lingguang/sources/media/2026-10-29-pingwest-super-app-personal-agent | 与 /docs/lingguang/sources/media/2026-10-30-baijing-lingguang-super-app 为同一作者（Yoky）同一篇文章，正文相似度约 0.97，品玩原发、白鲸技术栈转载；两页收录说明都没有注明对方 || 2026-12-04 按去重规则保留品玩原文，白鲸转载页删去、地址并入 altUrls，收录说明写明；分析页引用改指品玩 |
| 2026-12-04 | /docs/industry/sources/media/2026-11-01-china-muse-how-far-163 | products 列入 lingguang，但全文 0 次提到「灵光」，只在豆包拒绝名单中提到支付宝；分析只引用了其中 Muse 价格、千问 Go 开放与 WishSeen 成本等行业背景 || 2026-12-04 products 去掉 lingguang；灵光分析页作为行业背景的引用保留 |
| 2026-12-04 | /docs/industry/sources/media/2026-11-28-global-ai-pa-china-time-sina | 正文与摘要把灵光负责人写作「蔡伟护」，其他资料（晚点聊、21世纪经济报道、数智奔流）均为「蔡伟」；300 万、1100 万数据未注出处 || 2026-12-04 摘要与保留理由改为「蔡伟」并注明正文写作「蔡伟护」，收录说明加注；正文按原文保留 |
| 2026-12-04 | /docs/industry/sources/media/2026-11-04-xiaguang-lingguang-today-alice | 称「阿里」将灵光升级至 2.0，其他资料均为蚂蚁集团；称灵光「完全依赖用户发起指令」，与其他实测中的主动推送不符（作者观点，分析中并列） || 2026-12-04 收录说明加注「阿里」与「完全依赖用户发起指令」两处；正文按原文保留 |
| 2026-12-04 | /docs/lingguang/sources/media/2026-11-17-ant-lingguang-2-delegation-3-day-retention | 称 116 万到 300 万「6 天增长约 3 倍」，按原数字约 2.6 倍；核心事实转述自晚点 11-13 稿 || 2026-12-04 收录说明加注原文「約3倍」按数字约 2.6 倍；不填 basedOn（独立分析，只是多处引用晚点） |
| 2026-12-04 | /docs/lingguang/sources/media/2026-12-03-sina-lingguang-63-connectors | 标题「63项连接能力」易读成新增 63 项，正文是新增 9 项、总数 63；9 项只点名 7 个 || 2026-12-04 收录说明加注「63项」为总数、新增 9 项点名 7 个；标题为原文标题不改 |
| 2026-12-05 | /docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool | products 含 manus-cue，原文 0 次提到 Cue，Manus 一节讲的是 Manus 本体（分析时只借用其 Manus 隐私政策条款） | |
| 2026-12-05 | /docs/industry/sources/media/2026-11-15-ai-agent-usage-limits-compared | products 含 manus-cue，原文 0 次提到 Cue，Manus 一行是 Manus 本体的积分 | |
| 2026-12-05 | /docs/industry/sources/media/2026-11-29-secmunch-nine-agents-priced | products 含 manus-cue，原文 0 次提到 Cue，Manus 一栏是 Manus 本体（收录说明已写明按口径列入） | |
| 2026-12-04 | /docs/industry/sources/community/2026-11-29-grok-bot-muse-openclaw-dots-best-ai-agent | 称 Grok Bot「1.0 版于 11 月 2 日发布」，官方 1.0 发布稿为 2026-11-11（/docs/grok-bot/sources/official/2026-11-11-grok-bot-1-0），Chase Keating（/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents）也写 11-11；收录说明未加注 | 无需改正文：原文（original.md 第 76 行）如此；建议收集一侧在收录说明加注；分析以官方 11-11 为准，不采用 11-02 |
| 2026-12-04 | /docs/industry/sources/community/2026-12-02-dots-muse-duet-grok-bot-compared | 称「Grok Build 在 11 月 30 日之前叫 Cursor」，Grok Bot 批准卡「只有允许一次或拒绝」；12-01 收集的官方文档仍称 Cursor 账号，官方批准卡为允许一次、始终允许、拒绝三项 | 无需改：原文（original.md 第 77、88 行）如此；分析不采用更名说法，批准卡以官方为准并注明该文说法不符 |
| 2026-12-04 | /docs/industry/sources/community/2026-10-28-personal-agent-bench-micro1、/docs/industry/sources/community/2026-11-18-placebench-six-assistants | 原文 Grok Bot 各只出现 3 次（排行榜行、发现），无任务级细节，products 列入 grok-bot 依据偏弱 | 无需改：Grok Bot 是被测对象并有分数，列入成立；分析只引分数 |
| 2026-12-04 | /docs/grok-bot/sources/community/2026-11-10-grok-bot-review-agentmsgr | date 为 11-10，正文含「自 2026 年 11 月 30 日起不再有群聊」等 11-30 更新内容 | 无需改：dateNote 已写明「2026-11-10 发布，2026-11-30 更新（加入群聊只读内容）」；分析中引 11-30 内容时按更新日期写 |
| 2026-12-05 | /docs/today/sources/media/2026-11-29-ifeng-today-app-store-removal | 收录说明写「说明此次下架针对国内主要应用商店、且为陆续进行」，依据只是美国区 iTunes 11-29 仍返回 1.28.0，属收集者推断；通知原文只说「主要应用商店」，未区分国内版与国际版 | 2026-12-05 收录说明改为「推测」口吻，并注明通知原文未区分国内版与国际版 |
| 2026-12-05 | /docs/microsoft-autopilot/sources/official/2026-12-03-five-tips-building-ai-agent-workflows | 内容摘要写「部署两个月后出现 token 消耗超预期」，原文为「Two months into his work with agents」（正文译作「在使用智能体两个月后」），指开始用智能体两个月，不是 Autopilot 部署两个月；Lam 何时迁入 Autopilot 文中未给出 | |
| 2026-12-05 | /docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-get-started | tags 只有运行环境、交互渠道、持续执行；12-03 改写后「先决条件」一节列出工作账户、Copilot 许可证、Frontier、支出策略与 OneDrive 前提，可补「开放与价格」（次要） | |
| 2026-12-05 | /docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps | 12-04 版原文自身前后不一：排名表与 Muse 小节已改为「美国、加拿大、英国」「每周使用上限」，Muse 缺点仍写「仅限美国与加拿大」，FAQ 仍写「每周 1 亿 tokens」；Dots 条目仍写「仅限 Pro」；Claude 小节写 Duet「预览版，美国候补名单」，与 11-25 起五国开放的第三方转述（AI Explained 12-03 核查）不符。收录说明只记了 11 月版的 Muse、Dots 问题 | 待收集一侧处理：建议收录说明补一句 12-04 版的残留旧句（Muse 缺点与 FAQ、Dots「仅限 Pro」、Duet「美国候补名单」），照录原文 |
| 2026-12-05 | /docs/industry/sources/community/2026-12-01-six-agents-compared-explained-ai | 标「实测评测」，收录说明自己写明是案头对照、表格按 12-03 官方文档填写、未见实测过程，站点声明 AI 协助起草；文中「Try the same task」一节只是建议读者自测的方案 | 待收集一侧处理：建议去掉「实测评测」（先例：2026-11-13 dots-muse-grok-bot-duet-costs 一文因只依据厂商文档删去该标签） |
| 2026-12-05 | /docs/industry/sources/community/2026-10-03-15-personal-assistants-openassistant | 标「实测评测」，实为发布方博客的案头对照（文末约 40 个来源，未见实测；发布方自家产品在列，收录说明已写明）；收录说明称 12-02 复核后价格与可用性已更新，但 Gemini 条目（对照表与正文）仍写 Spark「测试版；需要 Google AI Pro 或 Ultra 订阅」，与 11-17 六国免费、12-02 扩至 190 个国家和地区不符；Poke「一位评测者发现可靠性不稳定」未注出处 | 待收集一侧处理：建议去掉「实测评测」；收录说明加注 Gemini 条目未随复核更新，照录原文 |
| 2026-12-05 | /docs/industry/sources/community/2026-10-03-15-personal-assistants-openassistant | products 列 microsoft-autopilot 依据弱：原文只出现 1 次（Perplexity Computer 段末一句「Scout（已更名 Autopilot）11-17 以有限的美国 Frontier 预览向 Microsoft 365 组织开放」），所述事实 Autopilot 分析页已有官方出处 | 待收集一侧处理：建议去掉 microsoft-autopilot（与 2026-11-28 用量对照一文的处理同理，只是这里有 1 次而非 0 次，请收集一侧判断） |
| 2026-12-05 | /docs/muse/sources/media/2026-12-03-destination-xl-muse-catalog | frontmatter 没有 basedOn，但收录说明写明底稿为 Commercetools 11-23 新闻稿（PR Newswire），原文 DXL 高管引语注明「said in a statement」，属二手报道 | 待收集一侧处理：建议补 basedOn（Commercetools 2026-11-23 新闻稿）与 basedOnUrl（原文第 6 行的 PR Newswire 链接） |
| 2026-12-05 | /docs/workbuddy/sources/community/2026-11-28-weixiaoge-computer-use-office | 摘要与保留理由把日报「0 条已完成、36 条缺少完成记录」当作产品局限，原文第 304 行写明「因为是我模拟测试」；另原文找附件一节写「约 10 分钟」，文末提醒写「约 16 分钟」，摘要未引用该耗时 | 待收集一侧处理：建议摘要注明日报 0/36 是作者模拟测试所致；耗时前后不一是原文如此，摘要未引用，无需改 |
| 2026-12-05 | /docs/instinct/sources/media/2026-12-04-antihype-brazil-whatsapp | products 只列 instinct，原文 Muse 出现 7 次，含「Instinct、Muse 与 ChatGPT 对照」一节（Muse 12-03 巴西上线、R$86 与 R$429 两档付费、24 家合作品牌）；该节为转述，编辑部只实测 Instinct | 无需改：Muse 部分是对照性转述，巴西上线已有官方资料（/docs/muse/sources/official/2026-12-03-muse-brazil-launch）；汇率换算（1 美元兑 5.69 雷亚尔）为原文自带，AI 协助声明收录说明已写明 |
| 2026-12-05 | /docs/industry/sources/community/2026-12-04-personal-agent-business-depth | products 列 workbuddy、lingguang 依据偏弱：WorkBuddy 正文只出现 1 次（但为腾讯三季报日活与收入数字，workbuddy 商业页已引用），灵光 3 次为转述公开实测 | 无需改：有实质内容，保留 |
| 2026-12-05 | /docs/industry/sources/community/2026-12-05-four-years-with-ai-personal-agent | 正文另评价了 Duet、dot、Grok Bot（「已弃用」「备用」），products 未列；三者都只一句个人评价 | 无需改：一句带过，不列合理 |
| 2026-12-05 | /docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown | 多处「据报道」未点名媒体（Grok Bot 价格档与越权事件、Autopilot 扣 Credits、Today 推送与连接器）；所述 Today 约采访、飞书 10 天两个案例即品玩与极客公园已收实测；Cue「iOS 还在等审核」已过时 | 待收集一侧判断是否在收录说明中注明 |
| 2026-12-05 | /docs/industry/sources/media/2026-11-11-yingke-agent-computer-hardware、/docs/industry/sources/community/2026-11-11-archieli-grok-bot-work-mode | date 为 2026-11-11，collectedAt 为 2026-11-10，早于发布日期；Archieli 的 dateNote 写发布时间为北京时间 11-11 07:00，可能是 collectedAt 按 UTC 记日期所致 | 待收集一侧核对 collectedAt 的时区口径 |
| 2026-12-05 | /docs/industry/sources/community/2026-11-05-ayingai-lobehub-super-agent | 标签含「连接器」不准：全文主体是任务替代 Session、验收清单、Worker 汇报，连接相关只有一句「接入 Claude Code、Codex 等 Agent 统一管理」，飞书 @ 助理属交互渠道（主题 connectors 中发现） | 待收集一侧：建议去掉「连接器」 |
| 2026-12-05 | /docs/industry/sources/media/2026-10-26-tencent-tech-can-it-work | 标签漏「连接器」：「API 困境」、MCP 与 A2A 分工、供给端 Agent 化约占全文三分之一，摘要第一句就是 API 困境（主题 connectors 中发现） | 待收集一侧：建议补「连接器」 |
| 2026-12-05 | /docs/industry/sources/community/2026-10-06-introducing-personal-agent-protocol、/docs/industry/sources/community/2026-11-13-releasing-personal-agent-protocol-1-0、/docs/industry/sources/community/2026-11-13-hertz-decagon-gateway-muse | 三篇都是厂商官方博客（Sierra 两篇、Decagon 一篇），按 source-types「类型由谁发布决定」应归 official/，现放在 community/；Hertz 一篇保留理由写「Hertz 成为首批试点企业」，原文为「one of the first enterprises」，漏「之一」（摘要无误） | 待收集一侧：移目录会改 relref，需同时改引用页；优先级低，沿用 community 时在收录说明注明「厂商自述」 |
| 2026-12-05 | /docs/industry/sources/community/2026-11-29-grok-bot-muse-openclaw-dots-best-ai-agent | 正文称 Grok Bot 1.0「于 11 月 2 日发布」，原文即如此（November 2），官方发布为 11-11（/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents 等同写 11 月 11 日） | 建议在收录说明注明原文日期有误；正文照原文不改 |
| 2026-12-05 | /docs/industry/sources/community/2026-11-24-openclaw-shellbench | products 列 muse 依据弱：原文是 OpenClaw Foundation 对 12 个模型、5 个框架的基准，Muse 只以 Muse Wonder Full / 1.0 两个模型名出现（原文 3 次），测的是模型而非 Muse 产品（主题 security 分析中发现） | |
| 2026-12-05 | /docs/industry/sources/media/2026-11-06-caijingwang-transaction-management | 摘要称「比较了灵光、Claude Duet 的行动前审批与 Muse 的 Sentinel」，正文灵光一节只写 APASS 的密钥隔离与授权撤销，行动前审批只有 Duet 与 Muse（主题 security 分析中发现） | |
| 2026-12-05 | /docs/industry/sources/community/2026-11-27-cue-vs-muse-design-comparison | 摘要写 Muse「超过 1,000 万次安装」，正文与日文原文（セットアップ）均为「设置」（Fortune 称美国与加拿大超 1,000 万人设置个人智能体），安装与设置不是一回事（主题 security 分析中发现） | |
| 2026-12-05 | /docs/industry/sources/media/2026-10-21-36kr-agents-blocked | 标签漏「连接器」：全文讲平台对智能体的门禁与封堵（Muse 被亚马逊拒、豆包手机被 155 款 App 拒操作）及 Meta 绕道沃尔玛、阿里自家院内「定向打通」的折中路线，正是开放接入问题，现只有「安全」「商业与规模」（主题 security 分析中发现） | 待收集一侧：建议补「连接器」 |
| 2026-12-05 | /docs/industry/sources/media/2026-11-03-qbitai-orilo-voice-personal-agent | tags 为 [实测评测, 持续执行, 连接器]，缺「交互渠道」：全文主线是纯语音 Orilo 的入口，「语音才是真入口」一节（约 140 行，全文最长）专讲 voice-first 作为用户与智能体交流的入口，另有主动推送一段，符合 tags.md 对交互渠道的定义（用户与智能体交流的入口）（主题 channels 中发现） | 待收集一侧：tags 补「交互渠道」 |
| 2026-12-05 | /docs/industry/sources/community/2026-12-05-four-years-with-ai-personal-agent | products 含 workbuddy 依据弱：正文 workbuddy 仅 5 次，全部集中在文末一个推荐段（「国内的环境推荐稳定的 agent：workbuddy+deepseek/kimi/glm/hy」，约 114–118 行），未讨论其渠道或功能；摘要与收录说明也未提（主题 channels 中发现） | 待收集一侧：评估是否去掉 workbuddy，或保留但注明仅为推荐一句 |
| 2026-12-05 | /docs/industry/sources/community/2026-10-03-15-personal-assistants-openassistant | products 含 microsoft-autopilot 依据弱：original.md 中 Autopilot 只出现 1 次（Perplexity Computer 一节里「Microsoft's equivalent, Scout (renamed Autopilot)…」半句），无独立小节，摘要也未涉及；同文 gemini-spark（10 次，有表格行与一段）依据尚可（主题 channels 中发现） | 待收集一侧：评估是否去掉 microsoft-autopilot |
| 2026-12-05 | /docs/industry/sources/media/2026-11-11-yingke-agent-computer-hardware | collectedAt（2026-11-10）早于 date（dateNote 写发布时间为 2026-11-11 09:00 北京时间），两者至少有一个写错 | |
| 2026-12-05 | /docs/industry/sources/media/2026-10-26-tencent-tech-can-it-work | products 为空，但正文多处讨论 Muse（4 次）、Dot、Cue（「从Muse、Dot到Cue，都在强调替人办事」），可考虑补 muse、dots、manus-cue | |
| 2026-12-05 | /docs/industry/sources/media/2026-11-10-leikeji-muse-smartwatch | 摘要称文章「回顾 Muse 此前接入 AI 眼镜」，正文是 9 月 Connect 上「宣布Muse将接入AI眼镜」，未写已上线 | |
| 2026-12-06 | /docs/industry/sources/media/2026-09-17-techcrunch-instinct-muse-phone-calls | 摘要称 Sensor Tower 数据显示 Muse「在美国首日下载超 73 万」，正文与原文都是上线「头几天」（in the first few days）超过 73 万次，摘要多出「首日」 | 待收集一侧改摘要 |
| 2026-12-06 | /docs/industry/sources/community/2026-11-18-woyinai-workbuddy-vs-doubao | 内容摘要称「同一提示词和同一模型」横评，正文小说一题两边模型不同（豆包 2.1 Pro 对 Hy4 正式版）、海报一题各用自家最强模型，只有后四题统一模型；摘要宜改为「四项同模型」（主题 reliability 分析中发现） |
| 2026-12-06 | /docs/industry/sources/media/2026-11-21-forter-ai-shopping-agents-ranked | title、linkTitle 与保留理由称「六款」购物智能体，正文与原文排名表只有五行（Muse、Grok、ChatGPT、Instinct、Google），原文无「six」字样 | |
| 2026-12-13 | /docs/muse/sources/media/2026-12-11-gsmarena-whatsapp-tools-leak | date 为 2026-12-11，但 original.md 页面署的发表日期是「10 December 2026」，页面无 dateNote 说明（12-11 是取文日 collectedAt） | |
| 2026-12-13 | /docs/muse/sources/media/2026-12-09-muse-messenger-facebook | 摘要与 date 为 12 月 9 日上线并由 Wang 当天宣布，但 TechCrunch 原文写「announced on Monday」（12-09 是周三，周一为 12-07），原文自身日期矛盾，页面无 dateNote 说明 | |
| 2026-12-13 | /docs/industry/sources/community/2026-12-03-shellbench-december-update | products 列 muse 依据弱：original.md 中 Muse 只出现 2 次，都是榜单里 Muse Wonder Full / 1.0 两个模型名，测的是模型而非 Muse 产品（与 11-24 版同类问题） | |
| 2026-12-13 | /docs/industry/sources/community/2026-12-11-sengi-grok-bot-recruiting-test | products 列 muse 依据弱：original.md 中 Muse 只出现 1 次（一句「与 ChatGPT dots、Meta Muse、Viktor 同题」），无 Muse 内容 | |
| 2026-12-13 | /docs/muse/sources/official/2026-09-08-help-about-subscriptions | 库存为 11-04 版，未提模型；台湾社区稿（/docs/muse/sources/community/2026-12-10-meta-muse-taiwan-guide）引同一帮助页称两档都在 Muse Wonder 上运行，帮助页可能已更新，宜重收 | |
| 2026-12-13 | /docs/workbuddy/sources/community/2026-12-09-workbuddy-screenshot-question | tags 含「交互渠道」，但该标签指消息应用、邮箱、电话等交流入口；正文是「截图提问」的输入方式（菜单与快捷键唤起、标注工具），只在比较截图工具时顺带提到微信截图，没有渠道内容（主题 workbuddy 提取中发现） | 待收集一侧处理：建议 tags 去掉「交互渠道」，保留功能更新、实测评测 |
| 2026-12-13 | /docs/workbuddy/sources/official/2026-11-02-help-assistant、/docs/workbuddy/sources/official/2026-11-02-help-assistant-guide | 解绑按钮的措辞两页不一致：助理页写「取消链接」，接入指南写「取消连接」；接入指南同页仍有「企微 AIBot 集成」「先解绑后重新扫码」旧称与「可使用成员围」笔误 | 无需改：原文如此（原站 12-08 版两页措辞不一，页面 dateNote 已分别注明），资料页照录 |
| 2026-12-13 | /docs/workbuddy/sources/official/2026-11-02-help-assistant、/docs/workbuddy/sources/official/2026-11-02-help-model | 收录说明仍写「旧笔记 learning-ai-agent 的 WorkBuddy 资料索引引用过这一页」，12-08 改版后微信客服号已删除 | 无需改：收录说明记的是收录来源，不是对内容的断言；改版情况已写进 dateNote 与摘要，分析页按 12-08 版写即可 |
| 2026-12-13 | /docs/workbuddy/sources/official/2026-11-02-help-model | 内置模型表无积分倍率；Kimi-K3 与 Kimi-K2.8-Preview、GLM-5.4 与 GLM-5.3-Flash 说明文字相同；「辅助任务模型」一节排在「声明」之后；摘要的模型清单以「等」省略 | 无需改：原文如此（说明重复、章节顺序、未写倍率都是原站页面的样子）；摘要已注明「以客户端实际展示为准」，分析页以正文表为准 |
| 2026-12-13 | /docs/workbuddy/sources/official/2026-11-03-changelog | 5.13.0、5.13.1 仍标「灰度中」；目录名日期（11-03）与最新条目日期（12-10）不一致；修复项多于新增项，国内版与国际版未区分 | 无需改：目录日期取首次收录时的页面日期，更新规则就是目录名不变、frontmatter date 随新版；灰度标注与条目口径是原文内容 |
| 2026-12-13 | /docs/workbuddy/sources/official/2026-12-11-intl-about-credits、/docs/workbuddy/sources/official/2026-12-11-intl-pricing-details | 国际版积分页「Bonus credits」行有效期、获取方式单元格为空；Free plan 100 credits 与欢迎积分 250 并存未说明叠加关系；定价页「限时」权益无截止日期 | 无需改：原站表格与说明如此，积分示例日期是文档示例；分析页注明口径不明即可 |
| 2026-12-13 | /docs/workbuddy/sources/community/2026-11-30-workbuddy-deepseek-v41-flash-free | 限免窗口为 12 月 1–14 日，千问办公文章称 WorkBuddy 把限免模型延至 12 月 31 日，口径不一；fidelity 为仅链接、窗口未注明时区 | 无需改：本页收录说明与摘要已写明仅链接占位、时区未注、仅限国际版；与千问文章的差异是两篇各自的说法（国内版或另一次延期），分析页并列写出 |
| 2026-12-13 | /docs/industry/sources/media/2026-12-05-techstar-office-agent-personal-agent | 摘要里「日活」「11 月初」「11 月 18 日」时间点并存；「Persoanl Agent」笔误；转载页无原文链接 | 无需改：摘要忠实于原文（原文第 47 行写 11 月 18 日财报电话会，第 57 行写截至 11 月初日活超 1000 万）；笔误与无原文链接收录说明已注明 |
| 2026-12-13 | /docs/workbuddy/sources/media/2026-12-02-xinlangcaijing-workbuddy-ai4s、/docs/workbuddy/sources/community/2026-12-03-ecarx-flyme-aios-workbuddy | 前者归 media 但正文是腾讯云公告转载；后者发布方是合作方 ECARX 而非腾讯，归 community | 无需改：两页收录说明都已写明（前者「正文注明来源为腾讯云」，后者「发布方是合作方 ECARX，按来源类型规则归 community」），证据性质分析页自行注明 |
| 2026-12-13 | /docs/workbuddy/sources/community/2026-12-08-juejin-opc-course | 证据性质应标「官方课程解读」而非官方课程原文；文中自认官网「核心能力」条数表述不一致 | 无需改：资料页作者与摘要已写明是作者核实后的解读（鹿邑网爬，掘金），归 community；条数不一是原文自述 |
| 2026-12-13 | /docs/industry/sources/community/2026-12-05-doubao-work-vs-workbuddy-cost、/docs/industry/sources/community/2026-12-10-qwenwork-organizational-path | 作者未署名、「公开资料显示」无出处、套餐档位与日期未注明；WorkBuddy 数字多为转引、口径不一 | 无需改：原文如此，属资料可信度，分析页注明即可 |
| 2026-12-13 | /docs/workbuddy/sources/media/2026-12-11-rayneo-io-workbuddy、/docs/workbuddy/sources/media/2026-11-24-tiangongkaizhi-workbuddy-hands-on、/docs/workbuddy/sources/media/2026-12-09-workbuddy-harmonyos-annual-app | 快讯仅一句话、「眼睛」疑为「眼镜」之误；天工开智文数字无出处、排队名次为网友截图转述；鸿蒙获奖文为官方数据转述 | 无需改：均为原文内容的局限（雷鸟页已注明笔误），分析页按「媒体转述」写、不写成已可用 |
| 2026-12-13 | /docs/workbuddy/sources/community/2026-12-07-smzdm-billing-points-analysis、/docs/workbuddy/sources/community/2026-12-11-workbuddy-remote-control-returns、/docs/workbuddy/sources/community/2026-12-10-workbuddy-temporary-chat、/docs/workbuddy/sources/community/2026-12-04-yupi-workbuddy-hands-on、/docs/workbuddy/sources/community/2026-12-07-wawashuoai-stock-system、/docs/workbuddy/sources/community/2026-12-01-daliu-step5-hands-on、/docs/workbuddy/sources/community/2026-12-03-beike-bb-video-shorts、/docs/workbuddy/sources/community/2026-12-07-juzi-editable-design-poster | 积分有效期与官方口径不一、用户晒单无法核对；下线与恢复日期未给；版本发布日期未给、线索来自读者截图；营销话术、倍率依赖限免模型；演示性质；Step 5 参数转述无出处；第三方开源技能 | 无需改：均为各文自身的局限或作者说法，不是资料页的标签、摘要错误，分析页按「社区实测」写并注明口径 |
| 2026-12-13 | /docs/workbuddy/sources/media/2026-12-02-xinlangcaijing-workbuddy-ai4s | 内容摘要称开放平台「覆盖 55 个专业场景、超 30 个垂直领域」，正文找不到这组数字 | 待收集一侧处理：核对原文，正文没有就从摘要删去或注明出处 |
| 2026-12-13 | /docs/workbuddy/sources/community/2026-12-07-wawashuoai-stock-system | 内容摘要写日报筛「业绩变脸、交易所问询」，正文提示词是「业绩变动」与监管问询 | 待收集一侧处理：摘要措辞改成与正文一致 |
| 2026-12-13 | /docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues | 12-12 原文更新后，内容摘要没有补上新增的「管理员账号须加入 Frontier」与「管理员在支出策略中看不到 Autopilot 复选框」两条 | 待收集一侧处理：摘要补上 12-12 的两条 |
| 2026-12-13 | /docs/today/sources/community/2026-12-11-zhangxiaojun-qi-junyuan-interview | tags 含「记忆与上下文」，但收录的只是节目页大纲，正文没有涉及记忆 | 待收集一侧处理：去掉该标签，或在取得文字稿后再定 |
| 2026-12-13 | /docs/today/sources/official/2026-11-26-app-store-listing | 内容摘要的应用大小仍写 117.6 MB（1.29.1），dateNote 记 1.30.0 约 115.3 MB | 待收集一侧处理：摘要的大小随版本更新或去掉 |
| 2026-12-13 | /docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool | 12-08 修订版内部时点不一致：dateNote 称官方页面核查于 2026-11-21 起、Duet 页核查于 11-26，社区一节仍写「Claude Duet 于 2026 年 10 月 21 日发布，距我们核查仅一天，因此社区讨论还很少」（沿用 10-22 初版说法，未随修订更新） | |
| 2026-12-13 | /docs/claude-duet/sources/media/2026-10-30-inc-duet-knowing-when-to-stop | 内容摘要写 Muse「在一天内发了 7 次通知、4 次误报，还把门票信息与他妻子的名字混淆」；正文与 original.md 只有「notified me exactly seven times since yesterday that tickets have not gone on sale」，无 4 次误报，也无妻子名字混淆的描述 | |
| 2026-12-13 | /docs/industry/sources/community/2026-12-03-chatgpt-dots-vs-gemini-tasks-freshsynapse | 与 /docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse 是同一篇原文（sourceUrl 相同），12-06、12-09 各收一次，tags、摘要、译文略有不同 | 待收集一侧处理：保留一篇，另一篇删除或合并 |
| 2026-12-13 | /docs/industry/sources/community/2026-12-07-medium-ai-agents-run-for-days | products 含 gemini-spark 依据弱：original.md 中 Spark / Tasks 出现 0 次，Gemini 5 次都指 10-08 Gemini at Work 面向工作的「Gemini agent」 | 已处理（2026-12-14）：products 去掉 gemini-spark；摘要原本写的就是「Gemini agent」，不用改 |
| 2026-12-13 | /docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool | 收录说明写「12 月 4 日扩至 190 个国家与地区」，其他资料（9to5Google、FreshSynapse、Plain AI Daily）都是 12-02 | 待收集一侧核对日期 |
| 2026-12-13 | /docs/gemini-spark/sources/official/2026-12-03-tasks-gemini-mena-free | 原文「Gemini\*」带星号，但存档里没有对应的脚注内容 | 待收集一侧核对原页面是否有脚注并补收 |
| 2026-12-13 | /docs/dots/sources/community/2026-12-08-dotmail-permission-model | 正文版式损坏：「地址本身」「逐个套餐」等小节标题下无内容，「发送是默认，审查是例外」一段并入引用块并混入表格行与 `:::compare` 标记；original.md 同样缺损，收录说明未提 | 已处理（2026-12-14）：重新下载原页面，「地址本身」一节因 Cloudflare 邮箱混淆在清理时被删，解码后补回原文与译文；引用块混入第 2 节与截断的 `:::compare` 是原页面 HTML 本身的发布缺陷，在收录说明注明、照录 |
| 2026-12-13 | /docs/dots/sources/media/2026-12-11-pcworld-dotmail-gotchas | 收录说明称已去掉模板残留，index.md 与 original.md 仍有 ` endif; ?` 一行 | 已处理（2026-12-14）：index.md、original.md 均删去 |
| 2026-12-13 | /docs/dots/sources/official/2026-11-13-help-chatgpt-wallet | dateNote 中 12-01 条结尾「…的快照」与 12-02 条之间缺分隔，粘成「快照2026-12-02 发现…」 | 已处理（2026-12-14） |
| 2026-12-13 | /docs/dots/sources/official/2026-11-05-help-manage-dots-in-workspaces | 内容摘要仍写「说明 dots 在测试期间及之后的管理设置。dots 访问默认关闭」，12-10 版正文已删去管理员预览期，默认关闭只剩本地计算机访问、自定义规则两项 | 已处理（2026-12-14）：摘要开头按 12-10 版改写 |
| 2026-12-13 | /docs/dots/sources/official/2026-11-05-docs-dots-security | dateNote 的 11-28 更新漏记：快照「以五天为周期清除、最长不超过七天」已删去，现文只说快照是短期的（git a9b51920 的 diff 可见） | 已处理（2026-12-14）：对照 git 历史中的旧译文补记 |
| 2026-12-13 | /docs/industry/sources/media/2026-12-02-four-agent-same-prompt-test | 同篇数字自相矛盾：正文「169 美元（原价约 360 美元，他说优惠了 109 美元）」，原文即 `$169 (down from about $360, which he described as $109 off)`，按原文数字应优惠约 191 美元；只有译注指出，收录说明未注 | |
| 2026-12-13 | /docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan | 12-11 版同页价格口径不一：概览卡与工具表写 Grok Bot「每月 25 美元起」，七款对照表写「每月 30 美元（年付 25 美元）」；收录说明未注 | |
| 2026-12-13 | /docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps | 同页自相矛盾：Grok Bot 优点写「每个 Bot 有自己的云端电脑」，缺点写所有 Bot 共用一台云端电脑；收录说明未注 | |
| 2026-12-13 | /docs/industry/sources/media/2026-11-21-forter-ai-shopping-agents-ranked | 承 2026-12-06 一条：12-09 版标题与收录说明写「七款」，原文与正文对照表为 6 行（新增 Claude Duet），原文标题无数字；dateNote 的变化记录未记 Grok 90 天支出份额 18%→19% | |
| 2026-12-13 | /docs/industry/sources/official/2026-12-08-building-persistent-agents | products 列 grok-bot 依据弱：original.md 中 Grok 仅 1 次（「xAI's Grok Bot」的分类列举），无功能细节 | |
| 2026-12-13 | /docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick | 摘要称 Grok Bot「界面最干净」，正文只说「界面实用、不杂乱」，摘要说过了 | |
| 2026-12-13 | /docs/grok-bot/sources/official/2026-11-05-docs-inference-hooks | 11-28 重收后正文已无 `user-computer`、`user-phone`、`user-device` 工具分类，dateNote 未记这项删改 | |
