---
name: collect-poke
description: 收集 Poke（The Interaction Company of California，2026-07 起加入 Cognition）的资料时使用：Poke 的官方渠道、抓取方法、收录范围与已知问题。与 collect-sources 配合使用，通用流程与页面规则见 collect-sources。
---

# 收集 Poke 资料

通用流程、页面模板与翻译规则见 `skills/collect-sources/SKILL.md`。本文件只记录 Poke 特有的内容；与通用规则冲突时，以本文件为准。

## 状态

| 项目 | 值 |
| --- | --- |
| 产品目录 | `content/zh-cn/docs/poke/`（2026-11-09 建立） |
| 时间线 | 2025-09-08 公开发布并宣布 1500 万美元种子轮（General Catalyst 领投，估值 1 亿美元；据官方新闻稿与领投方文章）；2026-03 TechCrunch 称「publicly launched in March」，与 2025-09 的发布说法并存，按原文照录不作判断；2026-04-08 TechCrunch 报道追加 1000 万美元、投后估值 3 亿美元；2026-06-04 成为首个获准上 Apple Messages for Business 的 AI 智能体；2026-07-23 Cognition 宣布「welcoming」The Interaction Company，产品照常运营；2026-11-17 发布说明与首页推广 Cognition 的 Devin Bots（在 Apple Messages 上向 Poke 争取免费额度） |
| 最后收集日期 | 2027-01-01（11:16轮：无新资料；release notes顶部仍11-17 Devin Bots，定价$0/$19/$199不变，窗口内均为案头评测不收）；2026-12-31（美东22:25轮，即UTC 01-01 03:25，晚于23:16轮：无新收；release notes仍至11-17）；2026-12-31（23:16轮：无新资料；release notes顶部仍11-17 Devin Bots，定价$0/$19/$199不变）；2026-12-31（11:16轮：无新资料（release notes顶部仍11-17，定价不变））；2026-12-31（补齐 12-13 以来：本轮无单独新收；Deepwater 基准收 industry）；2026-12-13（22:16 轮次：本轮无新资料；官方 release notes 最新仍 2026-11-17 Devin Bots，价格 $0/$19/$199 不变；WhatsApp 12-14 限制仍只点名 Instinct 与 Twin，未见 Poke/Cognition 官方说明；竞品厂商对照与目录站不收，候选新名字 Archer、Ezail 待 Sky 决定）；2026-12-13（10:16 轮次：本轮无新资料；官方 release notes 最新仍 2026-11-17 Devin Bots，价格 $0/$19/$199 不变，llms.txt 仍只列 7 个文档页；WhatsApp 12-14 限制仍只点名 Instinct（12-14）与 Twin（1-04），Poke 仅见 2025 年旧影响的回顾，未见官方说明，不臆测；目录/榜单与旧闻改写不收；见「2026-12-13 判断记录（10:16 轮次）」）；2026-12-12（22:16 轮次：本轮无新资料；release notes 最新仍 2026-11-17，价格 $0/$19/$199 不变；WhatsApp 12-14 限制 TechCrunch 点名 Instinct 与 Twin、未点名 Poke，不臆测，生效后留意官方说明）；2026-12-12（10:16 轮次：本轮无新资料；release notes 最新仍 2026-11-17，价格 $0/$19/$199 不变，WhatsApp 12-14 名单未点名 Poke 不臆测）；2026-12-11（22:16 轮次：本轮无新资料；release notes 最新仍 2026-11-17，目录/榜单页不收）；2026-12-11（10:16 轮次：本轮无新资料；官方 release notes 最新仍 2026-11-17 Devin Bots，价格仍 $0/$19/$199；目录站与榜单案头整理、7 月 Cognition 收购旧闻改写均不收；kblip Reddit 原帖本轮未专项复核）；2026-12-10（22:16 轮次：窗口内无新资料，补收 1 篇——社区 1 篇（Product Hunt Gabe Perez 2025-09-17 一周实测，页面 2026-12-06 更新，此前原站 403 未收、本轮经网页文本抓取全文）；官方 12 页比对无变化（发布说明最新仍 11-17 Devin Bots，价格 $0/$19/$199）；12-14 WhatsApp 限制未见点名 Poke 的报道，不臆测影响；目录站/榜单放弃或留 industry）；2026-12-10（10:16 轮次：本轮无新资料；官方 13 页比对无实质变化（发布说明最新仍为 11-17 Devin Bots，价格仍 $0/$19/$199，llms.txt 仍只列 7 个文档页，首页推文轮播 @handle 集合与存档一致）；kblip Reddit 重测原帖仍未找到；见「2026-12-10 判断记录（10:16 轮次）」）；2026-12-09（22:16 轮次：本轮无新资料；官方 13 页比对无实质变化（发布说明最新仍为 11-17 Devin Bots，价格仍 $0/$19/$199）；kblip Reddit 原帖仍未找到）；2026-12-09（10:16 轮次：本轮无新资料；官方 13 页（含新闻稿）逐页比对无实质变化，发布说明最新仍为 11-17 Devin Bots，价格仍为 $0/$19/$199，llms.txt 仍只列 7 个文档页；首页推文轮播 @handle 集合与存档完全一致，无新增；kblip Reddit 原帖仍未找到——新核 bittide 镜像为首次测试原帖（非重测），仍无重测原帖链接与各产品结果；见「2026-12-09 判断记录（10:16 轮次）」）；2026-12-08（22:16 轮次：本轮无新资料；官方 13 页（含新闻稿）逐页比对无实质变化，发布说明最新仍为 11-17 Devin Bots，价格仍为 $0/$19/$199，llms.txt 仍只列 7 个文档页；首页推文轮播 @handle 集合与存档完全一致，无新增；kblip Reddit 原帖仍未找到——新见 bittide.aicompass.dev 聚合镜像，仍无原帖链接与各产品结果；见「2026-12-08 判断记录（22:16 轮次）」）；2026-12-08（10:16 轮次：本轮无新资料；openassistant.us 12-02 价格复核无变化；tooldirectory 12-04 为目录页；Poke-Aurora（PokeBot 具身机器人）与 Poke 个人智能体不是同一家公司，不得混淆；winzheng 为 7 月收购旧闻重发；wpnews 的 Poke Agents VS Code 扩展为无关粉丝项目）；2026-12-07（22:16 轮次：本轮无新资料；发布说明最新仍为 11-17 Devin Bots；价格页与首页横幅未变；tooldirectory、theaiagentindex 目录站案头整理均不收；kblip Reddit 原帖仍未找到）；2026-12-07（10:16 轮次：本轮无新资料；发布说明最新仍为 11-17 Devin Bots；价格仍为 $0/$19/$199；openassistant.us 指南为多产品对照，最多属 industry；winzheng/pan.parallax 为 6 月苹果审批旧闻转述）；2026-12-06（22:16 轮次：本轮无新资料；官方 13 页（含新闻稿）逐页比对无实质变化，发布说明最新仍为 11-17 Devin Bots，价格仍为 $0/$19/$199，llms.txt 仍只列 7 个文档页；首页推文轮播与已记同一批一致，无新增；kblip Reddit 原帖仍未找到；见「2026-12-06 判断记录（22:16 轮次）」）；2026-12-06（10:16 轮次：本轮无新收；官方 13 页（含新闻稿）逐页比对无实质变化，发布说明最新仍为 11-17 Devin Bots，价格仍为 $0/$19/$199，llms.txt 仍只列 7 个文档页；首页推文轮播与已记同一批一致，无新增；kblip Reddit 原帖仍未找到；见「2026-12-06 判断记录（10:16 轮次）」）；2026-12-05（22:16 轮次：本轮无新收；官方 13 页逐页比对无实质变化；发布说明最新仍为 11-17 Devin Bots；价格仍为 $0/$19/$199；llms.txt 仍只列 7 个文档页；首页推文轮播与已记同一批一致；kblip Reddit 原帖仍未找到）；2026-12-05（10:16 轮次：本轮无新资料；官方 13 页（含新闻稿）逐页比对无实质变化，发布说明最新仍为 11-17 Devin Bots，价格仍为 $0/$19/$199，llms.txt 仍只列 7 个文档页；首页推文轮播与 12-03/12-04 已记的同一批推荐语一致，无新增；kblip 汇总的 Reddit 原帖仍未找到，继续遗留；见「2026-12-05 判断记录（10:16 轮次）」）；2026-12-04（22:16 轮次：本轮无新资料；官方 13 页（含新闻稿）逐页比对无实质变化，发布说明最新仍为 11-17 Devin Bots，价格仍为 $0/$19/$199，llms.txt 仍只列 7 个文档页；首页推文轮播与 12-03 22:16 已记的同一批推荐语一致，无新增；kblip 汇总的 Reddit 原帖仍未找到，继续遗留；见「2026-12-04 判断记录（22:16 轮次）」）；2026-12-04（10:16 轮次：本轮无新资料；官方 13 页（含新闻稿）逐页比对无实质变化，发布说明最新仍为 11-17 Devin Bots，价格仍为 $0/$19/$199，llms.txt 仍只列 7 个文档页；首页推文轮播与 12-03 已记的同一批推荐语一致，无新增；kblip 汇总的 Reddit 原帖仍未找到，继续遗留；见「2026-12-04 判断记录（10:16 轮次）」）；2026-12-03（22:16 轮次：本轮无新资料；官方 13 页（含新闻稿）逐页比对无实质变化，发布说明最新仍为 11-17 Devin Bots，价格仍为 $0/$19/$199，llms.txt 仍只列 7 个文档页；首页推文轮播与 12-01/12-02/12-03 10:16 已记的同一批推荐语一致，无新增；kblip 汇总的 Reddit 原帖仍未找到，继续遗留；见「2026-12-03 判断记录（22:16 轮次）」）；2026-12-03（10:16 轮次：本轮无新资料；官方 13 页（含新闻稿）逐页比对无实质变化，发布说明最新仍为 11-17 Devin Bots，价格仍为 $0/$19/$199，llms.txt 仍只列 7 个文档页；首页推文轮播与 12-01/12-02 已记的同一批推荐语一致，无新增；kblip 汇总的 Reddit 原帖仍未找到，继续遗留；见「2026-12-03 判断记录（10:16 轮次）」）；2026-12-02（22:16 轮次：本轮无新资料）；2026-12-02（10:16 轮次：无新资料；官方 13 页（含新闻稿）逐页比对无实质变化，发布说明最新仍为 11-17 Devin Bots，价格仍为 $0/$19/$199，llms.txt 仍只列 7 个文档页；首页推文轮播与 12-01 已记的同一批推荐语一致，无新增；kblip 汇总的 Reddit 原帖仍未找到，继续遗留；见「2026-12-02 判断记录（10:16 轮次）」）；2026-12-01（22:16 轮次：无新资料；官方 13 页（含新闻稿）逐页比对无实质变化，发布说明最新仍为 11-17 Devin Bots，价格仍为 $0/$19/$199，llms.txt 仍只列 7 个文档页；首页推文轮播内容与 11-29/11-30 两轮已记的同一批推荐语一致，无新增；kblip 汇总的 Reddit 原帖仍未找到，继续遗留；见「2026-12-01 判断记录（22:16 轮次）」）；2026-12-01（10:16 轮次：无新资料；官方 12 页 + 新闻稿逐页比对无实质变化，价格仍为 $0/$19/$199，发布说明最新仍为 11-17 Devin Bots；llms.txt 仍只列 7 个文档页；kblip Reddit 原帖仍未找到，继续遗留）；2026-11-30（22:16 轮次：无新资料；官方 12 页 + 新闻稿逐页比对无实质变化（发布说明最新仍为 11-17 Devin Bots，价格仍为 $0/$19/$199）；kblip 汇总的 Reddit 八助手发短信复测原帖仍未找到，继续遗留）；2026-11-30（10:16 轮次：poke 目录无新资料；官方 12 页 + 新闻稿逐页比对无实质变化，价格仍为 $0/$19/$199，发布说明最新仍为 11-17 Devin Bots；首页推文轮播又新增一批用户推荐语，属宣传材料，不作更新；llms.txt 仍只列 7 个文档页，usage-and-resets 仍未列入；kblip 汇总的 Reddit 原帖仍未找到；见「2026-11-30 判断记录（10:16 轮次）」）；2026-11-29（22:16 轮次：poke 目录无新资料；官方 12 页逐页比对无实质变化，价格仍为 $0/$19/$199，发布说明最新仍为 11-17 Devin Bots；首页推文轮播又新增数条用户推荐语，属宣传材料，不作更新；kblip 汇总链接已找到（2026-11-11），但为聚合摘要、无 Reddit 原帖链接与各产品结果，不收，原帖仍未找到；见「2026-11-29 判断记录（22:16 轮次）」）；2026-11-29（10:16 轮次：poke 目录无新资料，industry 新收 3 篇——Hallie 短信渠道对照与主动发消息对照（11-26，两篇同系列）、AgentMsgr Poke 替代品对照与 X 去留统计（11-25 更新）；官方 12 页逐页比对无实质变化，价格仍为 $0/$19/$199，发布说明最新仍为 11-17 Devin Bots；首页推文轮播新增数条用户推荐语，属宣传材料，不作更新）；2026-11-28（22:16 轮次：补收社区 3 篇——Sulat Devin Bots 换额度实测（11-19）、LINUX DO 砍价失败帖（11-19）、dev.to Shinka Spool 独立谈判实测（11-22，报价梯度相同但非同一经历，另收一页）；活动已于 11-23 结束；官方 12 页逐页比对无实质变化）；2026-11-28（10:16 轮次：无新资料；12 个官方页面逐页比对无实质变化，价格仍为 $0/$19/$199，发布说明最新仍为 11-17 Devin Bots）；2026-11-28（美东；增量：官方 2 篇原文更新——发布说明页首新增 11-17「Devin Bots」条目、首页横幅改为「Introducing Devin Bots」并新增推广卡片，均改回待翻译；其余 10 个官方页面无实质变化；媒体与社区未见 11 月新报道）；2026-11-10（增量：官网、价格页与文档比对无实质变化；媒体未见 11 月新报道）；2026-11-09（美东；第一轮：官方 13 篇、媒体 4 篇、社区 1 篇，industry 1 篇；旧笔记 learning-ai-agent 的 Poke 资料索引已逐条对照，隐私声明按 tracking.md 不收） |

## 背景

- 帕洛阿尔托初创公司 The Interaction Company of California，创始人 Marvin von Hagen、Felix Schlegel。Cognition（Devin 的开发商）公告没有明说是收购；poke.com 写的是「Poke is joining Cognition」。
- 没有独立 App：通过 iMessage、SMS、WhatsApp（部分市场）、Telegram 交互。
- 接入 Gmail、Google Calendar、Outlook、Notion、Asana、Linear、Todoist、Granola、GitHub、Strava 等；能起草和发送邮件、整理收件箱、建提醒；有记忆，会主动发消息。开发者可在 Poke Kitchen 自建 recipe 与集成。
- 价格（2026-11-06 官网）：Free $0；Pro $19/月（前沿模型、后台实时自动化）；Ultra $199/月（每次操作用前沿模型，超出额度按量付费）。
- 官网首页没有说明权限、审批与对外通信的控制设计，第一轮收集时到帮助文档或 FAQ 中找。

## 收录范围

- 收：poke.com 的官方页面与公告、帮助文档、Cognition 关于 Poke 的公告、专门写 Poke 的报道和实测、创始人访谈（有文字稿或节目页文字时）。
- 法律文档按 tracking.md 不收。
- 首页的用户推荐语是宣传材料，不作为实测证据。
- Cognition 把 Poke 的风格带到 Devin 的资料：只讲 Devin 编程能力的不收；明确说明 Poke 产品变化的收。

## 官方渠道

| 渠道 | 地址 | 内容 | 抓取方法 |
| --- | --- | --- | --- |
| 官网 | `poke.com`（首页、`/pricing`、`/faq`） | 产品介绍、集成、价格、常见问题 | curl 直接下载即可（Next.js 静态渲染） |
| 帮助文档 | `poke.com/docs/*` | 欢迎页、Managing Integrations、Merging Accounts、Creating Recipes、MCP Servers、API、Release Notes、Usage & Resets | curl 直接下载；`poke.com/llms.txt` 列出文档页（但漏了 `usage-and-resets`）；没有 sitemap 和 robots.txt |
| 新闻稿 | WebWire `ViewPressRel.asp?aId=343533` | 2025-09-08 发布新闻稿 | 页面是 Windows-1252 编码，先 `iconv -f windows-1252 -t utf-8` 再抽取 |
| Cognition 博客 | `cognition.com/blog/interaction` | 2026-07-23 加入 Cognition 的公告 | curl 直接下载 |
| Poke Kitchen | `poke.com/kitchen` | 开发者 recipe、API key | 需要登录，不收；说明见文档 Creating Recipes 与 API |
| Devin Bots 推广页 | `poke.com/bots` | 2026-11 的限时活动：在 Apple Messages 上向 Poke 说明想法，争取 Devin Bot 免费额度 | 不收（见「已知问题」） |
| X 账号 | `x.com/interaction` | 发布公告（如 2026-03 上线、2026-06-04 Apple Messages） | X 不能自动读取，不收；需要时引用报道中的嵌入推文 |

## 媒体与社区检索

- 英文检索词：`Poke AI assistant`、`Poke iMessage agent`、`poke.com Interaction Company`、`Poke Cognition`
- 中文检索词：`Poke AI 助理`、`Poke 短信 智能体`
- 「Poke」是常见词（还有 poke 菜品、Facebook 的 poke 功能），检索时要带 AI、iMessage 或 Interaction。
- 重点媒体：TechCrunch 的 Sarah Perez（2026-04-08、06-04、07-24 三篇都是她写的）。TechCrunch 的短信类智能体合集（Lauren Forristal）会持续更新、换日期地址（10-03、10-10、10-24），已收入 industry。
- 检索结果中有大量 SEO 与聚合站（dealroom、aidirectory、poster.ly、theaiagentindex、neuronfeed、runtimewire、justthink 等），不收。

## 已知问题

- 文档页、首页、价格页、FAQ 都没有标发布或更新日期，`date` 取收集日期。Release Notes 的 `date` 取最新条目的日期（与 grok-bot 更新日志的做法一致）。
- 首页有桌面版和手机版两套重复的头图区块，抽取后只保留一套；首页的用户推文推荐照录，但它们是宣传材料。
- 价格页的套餐对比表用 SVG 图标（`aria-label="Included"`）表示包含，抽取前先把图标换成「✓」，否则表格是空的。
- TechCrunch 的短地址 `?p=3110530` 会跳到 04-08 那篇，不是 06-04 的 Apple 报道；06-04 的正式地址是 `2026/06/04/apple-approves-poke-as-the-first-ai-agent-on-its-messages-for-business-platform/`。这篇文末有更正：Poke 付费的对象是它的消息服务商，不是 Apple。
- TechCrunch 短信智能体合集的原地址现在返回 404，取自 Wayback 快照。
- Product Hunt 上 Gabe Perez 的一周评测（2025-09）：原站返回 403，Wayback 只有一个快照，下载时返回 404，未收。
- Sources with Alex Heath 的播客（2026-04-09，有 Marvin von Hagen 访谈）没有文字稿，节目页也几乎不谈 Poke，不收。
- 中文报道多是编译（智东西/新浪、IT之家、iThome），复述 TechCrunch，不收。9to5Mac、AppleInsider 的 06-04 报道复述官方公告，不收。
- Unite.AI 评测有多语言机器翻译版（`/zh-cn/`、`/ja/` 等），收英文原文，中文版记入 `altUrls`。
- 第三方「研究」页（rywalker.com/research/poke）只是在复述官网和 FAQ，没有新信息，不收。

## 比对已收页面

- 官方页面（文档 7 页、首页、价格、FAQ、Cognition 公告）用一个脚本批量下载、`extract.py` 抽取，再与 `original.md` 去掉开头两行后比对。新抽取结果有三类格式差异，不是原文变化，比对前先归一化：标题带站内锚点链接（`## [标题](#锚点)`，用 `sed -E 's/^(#+) \[(.*)\]\(#[^)]*\)$/\1 \2/'` 去掉）、页面标题是一级标题（存档里已降为普通文本）、站内链接是相对地址（存档里已改成绝对地址）；x.com 链接的 `?s=20` 是跟踪参数，存档里已去掉。
- 首页的桌面版、手机版头图和推文轮播重复，存档只留一份；比对时去掉标题符号、图片和链接地址，只比文字行，差异集中在头部几行时，在存档原位置手工插入新内容，不整页重存。价格页新抽取结果多出手机版套餐切换区块（内容与对比表重复），也不算变化。
- 2026-11-28 判断记录：发布说明 11-17 条目只在页首追加，保留旧译文、只补译新增；首页新增内容在中间（横幅替换、头图后的卡片），按 source-page.md 删去旧译文、整页重译。`poke.com/bots` 推广页主要介绍 Devin Bots 的编程与浏览器能力，跟 Poke 相关的只有「Convince Poke how many free credits you deserve. Available on Apple Messages only.」一句，按「只讲 Devin 的不收」处理，这次活动由发布说明与首页的更新记录。`docs.devin.ai/work-with-devin/bots/imessage.md`（Devin Bot 的 iMessage 接入）不提 Poke，不收。媒体检索只见 6–7 月旧报道的复述（letsdatascience、startupfortune、gadgethacks、beebom、mezha 等），不收。
- 2026-11-29 判断记录：官方 12 页逐页比对——首页仅推文轮播新增数条用户推荐语（宣传材料，不作更新），其余文字与 11-28 存档一致；价格页抽取时手机版套餐区块与 SVG 对勾为空是已知抽取差异，价格仍为 $0/$19/$199；发布说明最新仍为 11-17 Devin Bots。Hallie 两篇同系列对照（短信渠道、主动发消息，11-26）收 industry/community；AgentMsgr Poke 替代品对照（11-25 更新，含 59 条 X 帖子去留统计）收 industry/community。dev.to haoyi 的 Devin Bots 赠送短帖（约 11-19，作者本人未领到）无实测过程且与已收 Shinka 实测重复，不收；LINUX DO 另三帖（Devin max 轮椅攻略、poke 的 Devin max还有吗、poke 优惠码无限兑换法）均为活动薅羊毛攻略，非产品实测，不收；Threads 上 kan_cnwh 的谈判成功帖（$23→$43 + Max 月）与已收 Shinka 实测重复且静态下载取不到全文，不收；dailyaibrief / theoutpost / dataconomy 的 Devin Bots 新闻只顺带提及 Poke，不收；aiassistantlist、agentsai.fyi、bestaiagents.app、tooldirectory.ai、rightaichoice.com、anchorterminal、aiagentslist.io 等目录站综合稿不收；spiritt.ai 的 Poke 替代品页为厂商自推软文，Poke 事实均为复述，不收（与 industry 11-24 对 spiritt.ai 的评估一致）；fabric.so 的助手大战综述为厂商自推软文且 Poke 部分含已过时的动态定价信息，不收；kblip 汇总的 Reddit 八助手发短信复测（4/8 通过，10DLC 限制）未找到原文链接，记下轮跟进；dev.to「14 Personal AI Agents」技术综述约 10-30 发布，窗口外，不收。

## 命名约定

- 目录名用 `poke`。

## 2026-11-29 判断记录（22:16 轮次）

- 官方 12 页逐页比对：文档 8 页、Cognition 公告无变化；发布说明最新仍为 11-17 Devin Bots；价格仍为 $0/$19/$199（价格页差异为手机版套餐区块与 SVG 对勾抽取问题，属已知抽取差异）；FAQ 差异仅 `?ultra=` 与 `?ultra` 的链接形式；新闻稿差异全是站点头尾与创始人照片缩略图地址；首页文字行比对仅新增推文轮播推荐语（Adonis、Bryn、Antonio、Paarug Sethi、Geoffrey Litt、Robert Scoble 等用户推文），属宣传材料，不作更新。
- kblip 汇总跟进（上轮遗留）：原文链接已找到，`kblip.com/social/reddit-rerun-gives-8-personal-ai-agents-real-phone-numbers-Yaw2E7D`（2026-11-11），但页面为聚合摘要，未给出 Reddit 原帖链接，也未写明 8 个产品中哪 4 个通过、Poke 是否通过，不收；Reddit 原帖仍未找到，继续记下轮跟进。
- 放弃：techtimes、memeburn 的 6 月 Apple 批准报道（窗口外；同一事件已收 TechCrunch 6-04 一篇）；notis.ai 评测（10-27 更新，竞品厂商自推对比页，窗口外）；explainx 收购分析、remio、cryptobriefing、probackend（7 月收购报道的转述/SEO，窗口外）；dailyaibrief Devin Bots 新闻（只顺带提及 Poke，上轮已判）；rightaichoice、assistantbenchmark、agentcomparison、chochilino、viro.app（目录站/厂商自推综合稿）；therundown.ai 工具概览（8-31 评审，无一手实测，窗口外）；techbuzz、aichief（4 月转述 TechCrunch）。
- 供 industry 轮次注意：TechCrunch 11 月短信类智能体合集「Here are the top AI agents that can live in your text messages」已有新版（gigantum、foxvector 有转载镜像），上轮 industry 收的是 10-24 版，本轮未核对新版内容，未收。

## 2026-12-03 判断记录（10:16 轮次）

- 官方 13 页（含新闻稿）逐页比对：文档 8 页、FAQ、Cognition 公告均无变化（纯文字行比对完全一致）；发布说明最新仍为 11-17 Devin Bots；价格仍为 $0/$19/$199（价格页差异为手机版套餐区块重复与 SVG 对勾抽取为空，属已知抽取差异）；`poke.com/llms.txt` 仍只列 7 个文档页，`usage-and-resets` 仍未列入；新闻稿差异仅站点头尾，属已知抽取差异。
- 首页纯文字行比对：正文无变化；推文轮播推荐语与 12-01/12-02 已记的同一批完全一致（Adonis、Bryn、Antonio、Brock、Paarug Sethi、Balaji、Geoffrey Litt、antonia、Trisolaris、Morgan 两条、Robert Scoble、Dylan、Caleb、Connor Loi、dylan、David Coven、Uxsshann、janina），属宣传材料，不作更新；无新增推荐语（首页抽取的桌面版/手机版头图重复行属已知抽取差异）。
- kblip 汇总跟进（上轮遗留）：本轮直接打开 kblip 页核对，仍为聚合摘要、只列 1 个来源，未给出 Reddit 原帖链接与各产品结果（4/8 通过、Poke 是否通过未写明）；原帖仍未找到，继续遗留。
- 放弃：brea.ai「The best AI assistants you can text in 2026」（多产品短信助手横评，Poke 行价格与官网一致、无新信息；属 industry 范畴，供 industry 轮次判断）；vibecodingresources Devin 评测（以 Devin Bots 为主，Poke 只作为技术来源顺带提及，按「只讲 Devin 的不收」处理，12-01 已判同类）；theoutpost、dataconomy 的 Devin Bots 新闻（只顺带提及 Poke，11-29 已判）；axelwinter B2A 周报 11-12（窗口外，Poke 只作案例一笔带过）；aiexpertmagazine iMessage 收费分析（窗口外，11-30/12-02 已判）；tryplany Poke 对照页（厂商自推，12-01 已判）；rightaichoice、tooldirectory.ai、aiassistantlist、anchorterminal、newsdigestai、aiwire.ai——目录站/聚合站案头整理，Poke 事实均为已收资料的复述，无一手实测；winzheng、pan.parallax.kr（TechCrunch 06-04/07-24 旧稿转载/镜像，窗口外）；assortedgeekery（TechCrunch 旧稿转载）；forbestodays（Forbes 公司简介镜像，种子轮旧信息）。
- devin.ai wiki「Poke Multi-Part Agent Prompts」页（12-01 遗留，本轮核实）：该页是第三方提示词转录仓库 x1xhlol/system-prompts-and-models-of-ai-tools 的自动生成 wiki，内容为 Poke 系统提示词（Poke agent.txt、Poke_p1–p6）的转述与架构解读，无发布日期，提示词来源与真实性无法核实；本轮不收，留待 Sky 决定是否处理（提示词转录是否收录、以及是否涉及泄露的内部资料）。
- 供 industry 轮次注意：brea.ai 短信助手横评（价格按 11-03 官网核查，多产品对照，含 Poke、Tomo、Pally 等）未按 poke 收；TechCrunch 短信合集仍未见 12 月新版。
- 候选产品线索：本轮无新增；Poki（开源 iPhone 智能体应用）仍等 Sky 决定。

## 2026-12-03 判断记录（22:16 轮次）

- 官方 13 页（含新闻稿）逐页比对：文档 8 页、FAQ、Cognition 公告均无变化（纯文字行比对完全一致）；发布说明最新仍为 11-17 Devin Bots；价格仍为 $0/$19/$199（价格页差异为手机版套餐区块重复与 SVG 对勾抽取为空，属已知抽取差异）；`poke.com/llms.txt` 仍只列 7 个文档页，`usage-and-resets` 仍未列入；新闻稿差异仅站点头尾与创始人照片缩略图地址的查询参数，属已知抽取差异。
- 首页纯文字行比对：正文无变化；推文轮播推荐语与 12-01/12-02/12-03 10:16 已记的同一批完全一致（Adonis、Bryn、madebylipsum、Brock、Paarug Sethi、Balaji、Geoffrey Litt、antonia、Trisolaris、Morgan 两条、Robert Scoble、Dylan、Caleb、Connor Loi、dylan、David Coven、Uxsshann、janina），属宣传材料，不作更新；无新增推荐语（首页抽取的桌面版/手机版头图重复行属已知抽取差异；注：往轮记录的「Antonio」在存档原文与本轮抽取中均无此字面名，对应推文为 @madebylipsum 的「blown away by @interaction」一条）。
- kblip 汇总跟进（上轮遗留）：换两个新检索词（"rerun 8 personal AI agents real phone numbers"、"reddit personal AI agents phone numbers 10DLC Poke Tomo"）仍只见 kblip 汇总页本身，未找到 Reddit 原帖，继续遗留。
- 放弃：Unite.AI Poke 实测评测——已收（去重基线有 `unite.ai/poke-review/`），重复；mob.so「Official Poke Breakdown (2026)」（约 10-01，窗口外，案头整理、无一手实测，Poke 事实均为已收官方资料的复述）；blog.rottenwifi.com Poke 说明文（约 10-03，窗口外，二手转述 TechJuice 的 TechCrunch 改写、无独立核实）；bestaipersonalassistants.com Poke 评测（无日期，厂商自推——发布方 3Gen Internet Corporation 自述为 OpenAssistant/Skej/AGNT 的开发方，声明「without hands-on testing」，事实均引自已收官方页）；nearfi.co Poke 索引页（目录站，12-01/12-02 已判同类）；fundraisingfox.com 公司档案页（融资数据库条目，无产品实质内容）；sourceforge.net 四产品对照页（目录站案头整理）；explainx.ai、remio.ai 收购分析（7 月，窗口外，11-29 已判）；autumn.ai 收购时间线页（11-04 更新，窗口外，聚合整理）；therundown.ai Poke 工具概览（8-31 评审，窗口外，11-29 已判）；tooldirectory.ai Poke 评测（目录站，11-29/12-01 已判）；qimuai.cn、techbuzz.ai、aichief.com（TechCrunch 04-08 旧稿的中文翻译/转述，窗口外，原文已收）；memeburn、techtimes 的 6 月 Apple 批准报道（窗口外，11-29 已判）；gadgethacks 6 月 Apple 策略分析（窗口外，二手复述，11-28/11-29 已判）。
- 同名不同产品：tariqchehardyllc.github.io 的 poke-core（.skill 文件编译的个人超级智能体框架，Tariq Chehardy LLC 出品）与 The Interaction Company 的 Poke 无关，不作候选产品记录，仅此注明。
- 供 industry 轮次注意：agentic-affairs.com「AI Texting Agents」（约 11-21，多产品短信助手综述，依据 TechCrunch 11-21 清单）、foundra.ai「AI Agents Now Live in Your Texts」（约 11-21，同前）、arvellcraig.com「AI Agents Just Got Phone Numbers, Wallets and a Seat in the Group Chat」（约 11-14，多产品动态汇总，含 Poke 一笔带过）、vestra.ai 智能体电话号码与邮箱指南（厂商自推，多产品，11-30 已判同类）、textanai.com 短信智能体目录（73 个产品目录站，含 Poke 条目）、crosswalk.to 智能体目录（135 个，11-15 更新，目录站）——均未按 poke 收；brea.ai 短信助手横评本轮检索未再出现；TechCrunch 短信合集仍未见 12 月新版（多处引用仍为 11-21 版）。
- 遗留：app.devin.ai 上「Poke Multi-Part Agent Prompts」wiki 页（疑似 Poke 系统提示词转录，来源不明、无发布日期）仍留待 Sky 决定，本轮只报告、不擅自决定；kblip 汇总的 Reddit 原帖仍未找到，继续遗留。
- 候选产品线索：本轮无新增；Poki（开源 iPhone 智能体应用）仍等 Sky 决定。

## 2026-12-06 判断记录（22:16 轮次）

- 官方 13 页（含新闻稿）逐页比对：文档 8 页、FAQ、Cognition 公告均无变化（纯文字行比对完全一致，仅 META 首行为抽取脚本输出、存档不含）；发布说明最新仍为 11-17 Devin Bots；价格仍为 $0/$19/$199（价格页差异为手机版套餐区块重复与 SVG 对勾抽取为空，属已知抽取差异）；`poke.com/llms.txt` 仍只列 7 个文档页，`usage-and-resets` 仍未列入；新闻稿差异仅站点头尾，属已知抽取差异。
- 首页纯文字行比对：正文无变化；推文轮播推荐语的 @handle 集合与存档完全一致（Adonis、brynkerslake、madebylipsum、brockandru、paarugsethi、killswiitchh、geoffreylitt、CoraComputer、antwomanjjj、TrisolarisCap、morganlinton、Scobleizer、dilllxd、calebdotdev、connortbot、dpshde、mrcoven94、Uxsshann、janinaparker），属宣传材料，不作更新；无新增推荐语（首页抽取的桌面版/手机版头图重复行与推文轮播重复行属已知抽取差异）。
- kblip 汇总跟进（上轮遗留）：换新检索词（"kblip reddit rerun 8 personal AI agents real phone numbers Poke Tomo"）仍只见 kblip 汇总页本身，未找到 Reddit 原帖；汇总页仍未给出原帖链接与各产品结果（4/8 通过、Poke 是否通过未写明），继续遗留。
- 放弃：tooldirectory.ai Poke 评测页——目录站案头整理，12-04 更新，Poke 事实均为已收资料的复述，无一手实测（12-03/12-04/12-05/12-06 10:16 已判）；notis.ai「Notis vs Poke」对照页——竞品厂商自推，12-03 更新，Poke 事实均为已收官方资料的复述，无独立实测（12-05/12-06 10:16 已判同一版本）；rightaichoice Poke 页——目录站，Poke 事实均为已收资料的复述，无一手内容，核查戳仍为 11-29；agentsai.fyi Poke 评测页——目录站，核查戳 10 月，窗口外；aiagentslist.io Poke 评测页——目录站案头整理，无一手实测；anchorterminal Hermes Agent vs Poke——目录站机器评分对照，无实测过程（多轮已判同站）；winzheng、pan.parallax.kr——TechCrunch 04-08/06-04/07-24 旧稿的转载/镜像，窗口外；autobound.ai Cognition 公司页——7 月收购报道的转述，付费墙后无全文；rottenwifi.com Poke 说明文、itechfaqs.com Poke 说明文（约 10-03，窗口外，二手转述 TechJuice 的 TechCrunch 改写、无独立核实）；techbuzz.ai、aichief.com（TechCrunch 04-08 旧稿改写，窗口外）；news.sulat.com Devin Bots 赠送实测——已收（2026-11-19-devin-bots-giveaway），重复。
- 供 industry 轮次注意：usecarly.com「Best AI Personal Assistant in 2026: 14 Tools Compared」（12-02 更新，14 款对照，Poke 行价格与官网一致、无新信息）、haveainews 短信助手横评、9to5ai.tech 短信智能体综述（10-25/26 核查，窗口外）、foundra.ai 与 trendkia.com 的 TechCrunch 11-21 清单摘要（多产品，二手汇总）、crosswalk.to 智能体目录（135 个，11-15 更新，目录站）未按 poke 收；TechCrunch 短信合集仍为 11-21 版，未见 12 月新版。
- 候选产品线索：本轮无新增；AgentMob（12-04 已记）与 Poki（开源 iPhone 智能体应用）仍等 Sky 决定。
- 遗留：app.devin.ai 上「Poke Multi-Part Agent Prompts」wiki 页（疑似 Poke 系统提示词转录，来源不明、无发布日期）仍留待 Sky 决定，本轮只报告、不擅自决定；kblip 汇总的 Reddit 原帖仍未找到，继续遗留。

## 2026-12-06 判断记录（10:16 轮次）

- 官方 13 页（含新闻稿）逐页比对：文档 8 页、FAQ、Cognition 公告均无变化（纯文字行比对完全一致，仅页标题层级为已知抽取差异）；发布说明最新仍为 11-17 Devin Bots；价格仍为 $0/$19/$199（价格页差异为手机版套餐区块重复与 SVG 对勾抽取为空，属已知抽取差异）；`poke.com/llms.txt` 仍只列 7 个文档页，`usage-and-resets` 仍未列入；新闻稿差异仅站点头尾与相关关键词栏，属已知抽取差异。
- 首页纯文字行比对：正文无变化；推文轮播推荐语的 @handle 集合与存档完全一致（Adonis、brynkerslake、madebylipsum、brockandru、paarugsethi、killswiitchh、geoffreylitt、CoraComputer、antwomanjjj、TrisolarisCap、morganlinton、Scobleizer、dilllxd、calebdotdev、connortbot、dpshde、mrcoven94、Uxsshann、janinaparker），属宣传材料，不作更新；无新增推荐语（首页抽取的桌面版/手机版头图重复行属已知抽取差异）。
- kblip 汇总跟进（上轮遗留）：换新检索词（"kblip reddit rerun 8 personal AI agents real phone numbers"）仍只见 kblip 汇总页本身，未找到 Reddit 原帖；汇总页称 8 个产品含 Poke、Tomo、Pally、Orchid，但仍未给出原帖链接与各产品结果（4/8 通过、Poke 是否通过未写明），继续遗留。
- 放弃：tooldirectory.ai Poke 评测页——目录站案头整理，12-04 更新，Poke 事实均为已收资料的复述，无一手实测（12-03/12-04/12-05 已判）；notis.ai「Notis vs Poke」对照页——竞品厂商自推，12-03 更新，Poke 事实均为已收官方资料的复述，无独立实测（12-05 已判同一版本）；anchorterminal Hermes Agent vs Poke——目录站机器评分对照，无实测过程（多轮已判同站）；rightaichoice Poke 页——目录站，Poke 事实均为已收资料的复述，无一手内容；winzheng、pan.parallax.kr——TechCrunch 04-08/06-04/07-24 旧稿的转载/镜像，窗口外；therundown.ai Poke 工具概览（8-31 评审，窗口外，11-29 已判）；techbuzz.ai、aichief.com（TechCrunch 04-08 旧稿改写，窗口外）；rottenwifi.com Poke 说明文、itechfaqs.com Poke 说明文（约 10-03，窗口外，二手转述 TechJuice 的 TechCrunch 改写、无独立核实）；somuchinfo.com（4 月上线报道改写，窗口外）。
- 供 industry 轮次注意：haveainews 短信助手横评（多产品，含 Poke）、openassistant.us 三篇短信/高管/十五款助手横评（Poke 行 12-02 复核、价格与官网一致，无新信息）、brea.ai 短信助手横评（价格按 11-03 官网核查）、bestpersonalagents.com 22 款排名（12-03 更新，Poke 7.1 分，无署名、无实测过程，12-01 已判同站）、9to5ai.tech 短信智能体综述（10-25/26 核查，窗口外）未按 poke 收；TechCrunch 短信合集仍未见 12 月新版。
- 候选产品线索：本轮无新增；AgentMob（12-04 已记）与 Poki（开源 iPhone 智能体应用）仍等 Sky 决定。
- 遗留：app.devin.ai 上「Poke Multi-Part Agent Prompts」wiki 页（疑似 Poke 系统提示词转录，来源不明、无发布日期）仍留待 Sky 决定，本轮只报告、不擅自决定；kblip 汇总的 Reddit 原帖仍未找到，继续遗留。

## 2026-12-05 判断记录（10:16 轮次）

- 官方 13 页（含新闻稿）逐页比对：文档 8 页、FAQ、Cognition 公告均无变化（纯文字行比对完全一致）；发布说明最新仍为 11-17 Devin Bots；价格仍为 $0/$19/$199（价格页差异为手机版套餐区块重复与 SVG 对勾抽取为空，属已知抽取差异）；`poke.com/llms.txt` 仍只列 7 个文档页，`usage-and-resets` 仍未列入；新闻稿差异仅站点头尾，属已知抽取差异。
- 首页纯文字行比对：正文无变化；推文轮播推荐语与 12-03/12-04 已记的同一批完全一致（Adonis、Bryn、madebylipsum、Brock、Paarug Sethi、Balaji、Geoffrey Litt、antonia、Trisolaris、Morgan 两条、Robert Scoble、Dylan、Caleb、Connor Loi、dylan、David Coven、Uxsshann、janina），属宣传材料，不作更新；无新增推荐语（首页抽取的桌面版/手机版头图重复行属已知抽取差异）。
- kblip 汇总跟进（上轮遗留）：换新检索词（"kblip reddit rerun 8 personal AI agents real phone numbers"）仍只见 kblip 汇总页本身，未找到 Reddit 原帖；汇总页新增细节称 8 个产品含 Poke、Tomo、Pally、Orchid，但仍未给出原帖链接与各产品结果（4/8 通过、Poke 是否通过未写明），继续遗留。
- 放弃：tooldirectory.ai Poke 评测页——目录站案头整理，12-04 更新，Poke 事实均为已收资料的复述，无一手实测；其中「2027 年起部分任务改用 SWE-1.7」为 7 月 TechCrunch 报道的转述，已收原文；notis.ai「Notis vs Poke」对照页——竞品厂商自推，12-03 更新，Poke 事实均为已收官方资料的复述，无独立实测；personalagentbench.com Poke 页——案头整理、明言未实测，约 30 天前更新、窗口外，复刻品榜单站 11-30 已判；aiassistantlist Poke 评测——目录站，11-08 更新，窗口外；agentsai.fyi Poke 页——目录站，核查戳 10 月，窗口外；winzheng、pan.parallax.kr、thenextgentechinsider、autobound——TechCrunch 04-08/07-24 旧稿的转载/聚合，窗口外；AGI Hunt 商标注册短讯（POKE 商标 2026-11-10 注册，依据创始人 X 帖的聚合摘要，法律/行政事项、无一手文章，不收）；haveainews 短信助手横评、vestra.ai 智能体电话号码与邮箱指南——多产品，属 industry 范畴，未按 poke 收。
- 供 industry 轮次注意：TechCrunch 短信合集仍为 11-21 版，未见 12 月新版（多处引用与转载均为 11-21 版）；haveainews 短信助手横评（多产品，含 Poke）、vestra.ai 电话号码与邮箱指南（厂商自推，多产品）未按 poke 收。
- 候选产品线索：本轮无新增；AgentMob（12-04 已记）与 Poki（开源 iPhone 智能体应用）仍等 Sky 决定。
- 遗留：app.devin.ai 上「Poke Multi-Part Agent Prompts」wiki 页（疑似 Poke 系统提示词转录，来源不明、无发布日期）仍留待 Sky 决定，本轮只报告、不擅自决定；kblip 汇总的 Reddit 原帖仍未找到，继续遗留。

## 2026-12-04 判断记录（22:16 轮次）

- 官方 13 页（含新闻稿）逐页比对：文档 8 页、FAQ、Cognition 公告均无变化（纯文字行比对完全一致）；发布说明最新仍为 11-17 Devin Bots；价格仍为 $0/$19/$199（价格页差异为手机版套餐区块重复与 SVG 对勾抽取为空，属已知抽取差异）；`poke.com/llms.txt` 仍只列 7 个文档页，`usage-and-resets` 仍未列入；新闻稿差异仅站点头尾，属已知抽取差异。
- 首页纯文字行比对：正文无变化；推文轮播推荐语与 12-03 22:16 已记的同一批完全一致（Adonis、Bryn、madebylipsum、Brock、Paarug Sethi、Balaji、Geoffrey Litt、antonia、Trisolaris、Morgan 两条、Robert Scoble、Dylan、Caleb、Connor Loi、dylan、David Coven、Uxsshann、janina），属宣传材料，不作更新；无新增推荐语（本轮抽取的首页桌面版/手机版头图重复行属已知抽取差异）。
- kblip 汇总跟进（上轮遗留）：换新检索词（reddit + "real phone numbers" + Poke/Tomo + 10DLC + rerun）仍只见 kblip 汇总页本身，未找到 Reddit 原帖，继续遗留。
- 放弃：tooldirectory.ai Poke 评测页——目录站案头整理，Poke 事实均为已收资料的复述，无一手实测；其中「2027 年起部分任务改用 SWE-1.7」为 7 月 TechCrunch 报道的转述，已收原文；anchorterminal、agentsai.fyi、rightaichoice、layer3labs——目录站/聚合站，案头整理，Poke 事实均为已收资料的复述，无一手内容（anchorterminal 事实核查日期仍为 10-12，窗口外）；therundown.ai Poke 工具概览（8-31 评审，窗口外，11-29 已判）；techbuzz.ai、winzheng.com、nfinder.ru、pan.parallax.kr、techflame.com——TechCrunch 04-08/06-04/07-24 旧稿的转载/镜像，窗口外；aiexpertmagazine iMessage 收费分析（约 11-02，窗口外，11-30/12-02 已判）；Product Hunt Gabe Perez 一周评测（2025-09，窗口外；原站 403、Wayback 快照 404，仍取不到全文）；dev.to Shinka Spool Devin Bots 谈判实测——已收，重复；thursdai.news Cognition 公司页——以 Devin 为主，Poke 仅在收购条目中顺带提及；36kr、dataphoenix、fanaura 的 Cognition 融资新闻（12-03/12-04，超 $30 亿、估值 $780 亿）——讲 Cognition 融资，Poke 仅在收购盘点中一笔带过，不收；autumn.ai 收购时间线页（11-04 更新，窗口外，聚合整理）；getaibook、awesomeagents.ai——7 月收购旧闻复述/聚合。
- 供 industry 轮次注意：openassistant.us 短信助手横评（Poke、Pally、Instinct、Town 等，Poke 行 12-02 复核、价格与官网一致，无新信息）、brea.ai 短信助手横评（价格按 11-03 官网核查）、byteherald 24 助手价格对照（11-22 核查，窗口外）未按 poke 收；foundra.ai、aiunderstanding.org 的 TechCrunch 11-21 清单摘要（多产品，二手汇总）未按 poke 收；TechCrunch 短信合集仍未见 12 月新版（多处引用仍为 11-21 版）。
- 候选产品线索：AgentMob（aidirs.best 12-03 左右条目）——为个人智能体提供真实运营商手机号的服务（$10/月/号），自称有实测通过/失败清单，列出 Muse、Instinct、Grok Bot、Tomo、Fo、Pally、Poke 等 12 个产品；与 kblip 的 10DLC 话题直接相关，但本页为目录站条目、非一手实测，未建目录，等 Sky 决定是否作为候选产品/服务记录；Poki（开源 iPhone 智能体应用）仍等 Sky 决定。
- 遗留：app.devin.ai 上「Poke Multi-Part Agent Prompts」wiki 页（疑似 Poke 系统提示词转录，来源不明、无发布日期）仍留待 Sky 决定，本轮只报告、不擅自决定；kblip 汇总的 Reddit 原帖仍未找到，继续遗留。

## 2026-12-04 判断记录（10:16 轮次）

- 官方 13 页（含新闻稿）逐页比对：文档 8 页、FAQ、Cognition 公告均无变化（纯文字行比对完全一致）；发布说明最新仍为 11-17 Devin Bots；价格仍为 $0/$19/$199（价格页差异为手机版套餐区块重复与 SVG 对勾抽取为空，属已知抽取差异）；`poke.com/llms.txt` 仍只列 7 个文档页，`usage-and-resets` 仍未列入；新闻稿差异仅站点头尾，属已知抽取差异。
- 首页纯文字行比对：正文无变化；推文轮播推荐语与 12-03 已记的同一批完全一致（Adonis、Bryn、madebylipsum、Brock、Paarug Sethi、Balaji、Geoffrey Litt、antonia、Trisolaris、Morgan 两条、Robert Scoble、Dylan、Caleb、Connor Loi、dylan、David Coven、Uxsshann、janina），属宣传材料，不作更新；无新增推荐语。
- kblip 汇总跟进（上轮遗留）：本轮直接打开 kblip 页核对，仍为聚合摘要、只列 1 个来源，未给出 Reddit 原帖链接与各产品结果（4/8 通过、Poke 是否通过未写明）；原帖仍未找到，继续遗留。
- 放弃：Unite.AI Poke 实测评测——已收（去重基线有 `unite.ai/poke-review/`），重复；tooldirectory.ai、aiagentslist.io、agentsai.fyi、bestaiagents.app、hypertools.so Poke 评测页——目录站/聚合站案头整理，Poke 事实均为已收资料的复述，无一手实测（bestaiagents.app 12-02 更新版亦然）；openassistant.us、brea.ai 短信助手横评——多产品对照，Poke 行价格与官网一致、无新信息，属 industry 范畴；spiritt.ai iMessage 助手指南——厂商自推，Poke 部分为官网复述；winzheng 收购旧稿转载（7 月，窗口外）；rightaichoice Poke 页——目录站，11-26 核查戳，无新信息；Devin Bots Org Charts（11-25/26，Sulat）——只讲 Devin，Poke 仅因 Felix Schlegel 用 Bot 演示「build a poke-like personal assistant」顺带提及，按「只讲 Devin 的不收」处理；dailyaibrief、theoutpost、dealroom、vibecodingresources 的 Devin Bots 报道——只讲 Devin 或仅顺带提及 Poke。
- 供 industry 轮次注意：brea.ai 短信助手横评（价格按 11-03 官网核查，多产品对照）、openassistant.us 短信助手横评（Poke、Pally、Instinct、Town 等 12-02 复核）未按 poke 收；TechCrunch 短信合集仍未见 12 月新版。
- 遗留：app.devin.ai 上「Poke Multi-Part Agent Prompts」wiki 页（疑似 Poke 系统提示词转录，来源不明、无发布日期）仍留待 Sky 决定，本轮只报告、不擅自决定；kblip 汇总的 Reddit 原帖仍未找到，继续遗留。
- 候选产品线索：本轮无新增；Poki（开源 iPhone 智能体应用）仍等 Sky 决定。

## 2026-12-02 判断记录（10:16 轮次）

- 官方 13 页（含新闻稿）逐页比对：文档 8 页、FAQ、Cognition 公告、新闻稿均无变化（差异仅标题层级、图片地址形式、`?ultra=`/`?ultra` 链接形式与手机版套餐区块，属已知抽取差异）；发布说明最新仍为 11-17 Devin Bots；价格仍为 $0/$19/$199；`poke.com/llms.txt` 仍只列 7 个文档页，`usage-and-resets` 仍未列入。
- 首页文字行比对：正文无变化；推文轮播推荐语与 12-01 已记的同一批完全一致（Adonis、Bryn、Brock、Paarug Sethi、Balaji、Geoffrey Litt、antonia、Trisolaris、Morgan 两条、Robert Scoble、Dylan、Caleb、Connor Loi、David Coven、Uxsshann、janina），属宣传材料，不作更新；无新增推荐语。
- kblip 汇总跟进（上轮遗留）：本轮直接打开 kblip 页核对，仍为聚合摘要、只列 1 个来源，未给出 Reddit 原帖链接与各产品结果；另换三个检索词（"text a friend" + Poke/Tomo/Pally/Orchid、reddit + 10DLC）仍未找到原帖，继续遗留。
- 放弃：aiexpertmagazine iMessage 收费分析（约 11-02，窗口外，11-30 已判）；foundra.ai 短信智能体分析（约 11-22，窗口外，Poke 只作案例复述 TechCrunch 11-21 清单）；byteherald 24 助手价格对照（11-22 核查，窗口外，多产品对照，Poke 行价格与官网一致、无新信息）；spiritt.ai Poke 替代品页（11-29 更新，厂商自推软文，11-29/12-01 已判，本轮无实质更新）；viro.app Muse/Dots 对照（11-23，多产品聚合，Poke 部分为官网复述）；rightaichoice、nearfi.co、aiassistantlist、bestaiagents.app、agentcomparison.net——目录站/聚合站，案头整理，Poke 事实均为已收资料的复述，无一手内容；usedby.ai「Poke 用什么 AI」（称 Poke 用 Parallel，11-28 核查，单条薄页、无原始证据，目录站性质）；releasebot.io 发布说明镜像（最新仍为 11-17 Devin Bots，官方原文已收）；pan.parallax.kr、winzheng.com（TechCrunch 06-04/07-24 旧稿转载/镜像，窗口外）；dailyaibrief、aiwithghost、tsnmedia、inferrealm、ai-oriens 的 Devin Bots 报道（只讲 Devin，按「只讲 Devin 的不收」处理）；explainx.ai SWE-2.1（Devin 编码模型，不提 Poke）；creatorstoolbox Devin Bots 赠送短讯（11-19，11-30 已判只复述活动）；vestra.ai 电话号码指南（厂商自推，11-30 已判同类）；ainewstodays、techglitz、chochilino、icreat.ai、foxvector（TechCrunch 11-21 清单的转载/聚合，多产品，内容农场性质）；progressiverobot（TechCrunch 清单追踪，10 月版，窗口外）；kblip「独立助手应用一周即弃」Reddit 随笔汇总（多产品行业话题，无 Poke 专属实测）；winzheng「聊天机器人泄露电话号码」（Gemini 隐私事件，与 Poke 无关）。
- 供 industry 轮次注意：TechCrunch 短信类智能体合集 11-21 版（foxvector、byteherald、ainewstodays 等多家转载/聚合，含 24 个产品对照）仍未按 industry 收；thebeat.tech「The Rise of Texting-Native AI Agents」（约 11-21）同前；aiunderstanding.org 的 11-21 清单摘要亦为二手汇总。
- 候选产品线索：Poki（JosssphZhou/poki，开源 iPhone 智能体应用，11-05 创建，约 2.4k stars，用 MCP 控制真机屏幕操作），与 Poke 名称相近但为不同产品，未建目录，等 Sky 决定；kblip 相关条目另见 Aster（WhatsApp 内个人助理）、ctxual（短信群聊助理），仅为聚合页标题提及，未独立核实。
- 未核实（留待主对话）：app.devin.ai 上「Poke Multi-Part Agent Prompts」wiki 页（疑似 Poke 系统提示词转录，12-01 遗留，来源不明、无发布日期），本轮未处理。

## 2026-12-01 判断记录（22:16 轮次）

- 官方 13 页（含新闻稿）逐页比对：文档 8 页、FAQ、Cognition 公告、新闻稿均无变化（差异仅站点头尾、标题锚点链接形式与 `?ultra=`/`?ultra` 链接形式，属已知抽取差异）；发布说明最新仍为 11-17 Devin Bots；价格仍为 $0/$19/$199（价格页差异为手机版套餐区块与 SVG 对勾抽取问题，属已知抽取差异）；`poke.com/llms.txt` 仍只列 7 个文档页，`usage-and-resets` 仍未列入。
- 首页文字行比对：正文无变化；推文轮播内容与 11-29/11-30 两轮已记的同一批推荐语完全一致（Adonis、Bryn、Antonio、Brock、Paarug Sethi、Balaji、Geoffrey Litt、antonia、Trisolaris、Morgan 两条、Robert Scoble、Dylan、Caleb、Connor Loi、dylan、David Coven、Uxsshann、janina），属宣传材料，不作更新；无新增推荐语。
- kblip 汇总跟进（上轮遗留）：Reddit 原帖仍未找到；kblip 页仍为聚合摘要，未给出原帖链接与各产品结果，不收，继续遗留。
- 放弃：dev.to Shinka Spool 11-22 Devin Bots 谈判实测——已收（2026-11-22-devin-bots-negotiation-shinka-spool），重复；spiritt.ai Poke 替代品页——厂商自推软文，Poke 事实均为已收资料的复述，11-29 已判，本轮内容无实质更新，不收；fabric.so 助手大战综述——厂商自推软文且 Poke 部分含已过时的动态定价信息，11-29 已判，不收；tryplany.com Poke 对照页——Plany 厂商自推对比页，Poke 事实均为已收资料的复述，无独立实测，不收；vibecodingresources Devin 评测——以 Devin 为主，Poke 只作为 Devin Bots 技术来源顺带提及，按「只讲 Devin 的不收」处理；agihunt Devin Bots 赠送聚合——聚合站短讯，只复述活动，无新信息，活动已于 11-23 结束；aiassistantlist Poke 评测（11-08 更新）——目录站案头整理，窗口外，11-29 已判同类不收；anchorterminal Poke 评测——目录站，事实核查日期为 10-12，窗口外；agentsai.fyi、rightaichoice.com、nearfi.co、layer3labs.io、autumn.ai、tooldirectory.ai——目录站/聚合站，Poke 事实均为已收资料的复述，无一手内容，不收；therundown.ai、techbuzz.ai——8-31/4 月旧稿复述，窗口外。
- 供 industry 轮次注意：TechCrunch 短信类智能体合集已有新版（aibreakingwire 有转载镜像，含 Instinct、Poke 及 Ask Proxy、Caddy、Comma、Folk、Iris、Martin、Fambot、Ohai 等多产品对照），上轮 industry 收的是 10-24 版，本轮未核对新版内容，未收；thebeat.tech「The Rise of Texting-Native AI Agents: A Field Guide」（约 11-21，多产品综述，含 Poke、Instinct、Martin、Folk、Comma 等）未按 poke 收；crosswalk.to 智能体目录（135 个，2026-11-15 更新）列出 Tomo、folk、Town、Sesame、Skydive、Maverick、Haven 等未跟踪产品，仅作候选线索，未建目录。
- 未核实：检索结果出现 app.devin.ai 上「Poke Multi-Part Agent Prompts」wiki 页（疑似 Poke 系统提示词转录），未打开核实（无发布日期、来源不明），未收，留待主对话决定是否处理。

## 2026-11-30 判断记录（10:16 轮次）

- 官方 12 页 + 新闻稿逐页比对：文档 8 页、FAQ、Cognition 公告无变化（差异仅标题层级与 `?ultra=`/`?ultra` 链接形式，属已知抽取差异）；发布说明最新仍为 11-17 Devin Bots；价格仍为 $0/$19/$199（价格页差异为手机版套餐区块，属已知抽取差异）；新闻稿差异仅站点头尾与 Windows-1252 编码的智能引号；`poke.com/llms.txt` 仍只列 7 个文档页，`usage-and-resets` 仍未列入，无新增文档页。
- 首页文字行比对：正文无变化；推文轮播又新增一批用户推荐语（Brock、Balaji jayakmar、antonia、Trisolaris、Morgan 两条、Dylan、Caleb、Connor Loi、dylan、David Coven、Uxsshann、janina 等，另含 11-29 已记的 Adonis、Bryn、Antonio、Paarug Sethi、Geoffrey Litt、Robert Scoble），属宣传材料，不作更新；其中 Paarug Sethi 称「will write a detailed piece soon」，只是预告、无正文，不收。
- kblip 汇总跟进（上轮遗留）：Reddit 原帖仍未找到；kblip 页仍为聚合摘要，未给出原帖链接与各产品结果，不收。本轮检索另见 bland.ai、ZeroSettle、Dial 的电话号码厂商页，均与该 10DLC 话题相关，见下。
- 放弃：bland.ai「Poke phone calls」页（Bland 厂商自推 Agent Phone Plan（首月 $9.99、之后 $19.99/月）营销页，Poke 侧事实——可接远程 MCP 服务器——已收文档已有，无独立实测，不收）；landing-staging.zerosettle.io 电话号码指南（ZeroSettle 厂商自推，且为 staging 域名）；getdial.ai 电话号码指南（Dial 厂商自推，多产品）；vestra.ai 电话号码指南（厂商自推，上轮 industry 已判过）；teapawt.org 的 Ducky pitch 攻略（X 帖镜像，Devin Bots 谈判成功经历，与已收 Shinka 实测重复，且为单条社交帖子，不收）；AGI Hunt 两篇 Devin Bots 聚合（聚合站，X 帖摘要拼贴）；creatorstoolbox 的 Devin Bots 赠送短讯（只复述活动，无新信息）；ailyre 的 Devin Bots 优惠页（deal 列表页，活动已于 11-23 结束）；pan.parallax.kr、winzheng.com（TechCrunch 07-24 收购报道的转载/镜像）、thenextgentechinsider（07-31 收购复述，窗口外）；tooldirectory.ai AI Graveyard（目录站条目，复述 7 月收购）；aiexpertmagazine 的 iMessage 收费分析（约 11-02，窗口外，且 WWDC「Siri AI」等说法存疑）；PokeClaw、Poka、Pokee、OpenPoke 均为同名或灵感源于 Poke 的其他产品，与 Poke 本身无关；aiassistantlist、anchorterminal、agentsai.fyi、rightaichoice 仍为目录站案头整理，自 11-29 判断后无实质更新，不收。
- 供 industry 轮次注意：layer3labs.io「Best Personal AI Assistant Apps and Agents in 2026」（约 11-19，多产品对照，含 Poke、Muse、Lindy、Instinct，价格按 9 月官网，提及 Gemini Tasks 11-17 免费消息），未按 poke 收。

## 2026-12-08 判断记录（22:16 轮次）

- 官方 13 页（含新闻稿）逐页比对：文档 8 页、FAQ、Cognition 公告、发布说明均无变化（纯文字行比对完全一致）；发布说明最新仍为 11-17 Devin Bots；价格仍为 $0/$19/$199（价格页差异为手机版套餐区块重复与 SVG 对勾抽取为空，属已知抽取差异）；`poke.com/llms.txt` 仍只列 7 个文档页，`usage-and-resets` 仍未列入；新闻稿差异仅站点头尾与相关关键词栏，属已知抽取差异。
- 首页纯文字行比对：正文无变化；推文轮播 @handle 集合与存档完全一致（Adonis、brynkerslake、madebylipsum、brockandru、paarugsethi、killswiitchh、geoffreylitt、CoraComputer、antwomanjjj、TrisolarisCap、morganlinton、Scobleizer、dilllxd、calebdotdev、connortbot、dpshde、mrcoven94、Uxsshann、janinaparker），属宣传材料，不作更新；无新增推荐语（首页抽取的桌面版/手机版头图重复行属已知抽取差异）。
- kblip 汇总跟进（上轮遗留）：换新检索词（"reddit Poke Tomo Pally Orchid texting AI assistants phone numbers passed failed"、"tell Alex I say hi" Poke 10DLC）新见 bittide.aicompass.dev 镜像页「We asked 8 AI personal agents to text a friend for us. None of them could.」——为 Reddit 原帖的聚合转贴（行文「dropping the clip and the link in the comments per rule 3」可证），无署名、无日期、无 Reddit 原帖链接、未写明各产品结果（只称 8 个全拒，Poke 是否通过未单独写明）；按 tracking.md「没有实证的说法」不收；Reddit 原帖仍未找到，继续遗留。
- 放弃：tooldirectory.ai Poke 评测页——目录站案头整理，12-04 更新，Poke 事实均为已收资料的复述，无一手实测（多轮已判）；therundown.ai Poke 工具概览（8-31 评审，窗口外，11-29 已判）；mob.so「Official Poke Breakdown」（约 10-01，窗口外，案头整理、无一手实测，12-03 已判）；dealroom、akta.pro、fundraisingfox 公司档案页——融资数据库条目，无产品实质内容（fundraisingfox 12-03 已判）；sourceforge 四产品对照页——目录站案头整理（12-03 已判同站）；hashlytics、memeburn、techtimes 的 6 月 Apple 批准报道（窗口外，同一事件已收 TechCrunch 6-04 一篇，11-29 已判）；aitoolly、remio.ai、explainx.ai 收购分析（7 月，窗口外，11-29/12-03 已判）；abit.ee、timtis.com、techbuzz.ai、aichief.com、qimuai.cn（TechCrunch 04-08 旧稿的改写/翻译，窗口外，原文已收）；aitoolinsight.com Poke 说明文（4 月 TechCrunch 改写，窗口外，无一手实测）；Unite.AI Poke 实测评测、TechCrunch 04-08、TechCrunch 06-04——已收，重复；tariqchehardyllc.github.io poke-core——同名无关产品（.skill 文件编译的个人超级智能体框架，12-03 已注明）。
- 供 industry 轮次注意：messagingagents.com 短信助手目录（多产品列表，Poke 仅一行，另列 Arlo、Airtap、Tab、Tomo、Fo 等多款未跟踪产品）、logicandlayers.com「AI agents in your texts: 9 worth trying」（约 10-24，多产品综述，Poke 一节为 TechCrunch 11-21 清单复述）、hallie.io「AI friends you can text, no app needed」（约 11-25 更新，多产品，Hallie 厂商自推，Poke 一节事实引自官方文档）、byteherald 24 助手价格对照（11-22 核查，12-04 已判）、agentic-affairs.com「AI Texting Agents」（约 11-21，12-03 已判）、glonce.com TechCrunch 11-21 清单摘要（多产品，二手汇总）未按 poke 收；TechCrunch 短信合集仍未见 12 月新版。
- 候选产品线索：本轮无新增；AgentMob（12-04 已记）与 Poki（开源 iPhone 智能体应用）仍等 Sky 决定；messagingagents.com 目录另列 Arlo、Airtap、asaply、Eugene、Flip、Homer、Persona、textmyagent 等短信助手，仅为目录提及，未独立核实。
- 遗留：app.devin.ai 上「Poke Multi-Part Agent Prompts」wiki 页（疑似 Poke 系统提示词转录，来源不明、无发布日期）仍留待 Sky 决定，本轮只报告、不擅自决定；kblip 汇总的 Reddit 原帖仍未找到，继续遗留。

## 2026-12-09 判断记录（10:16 轮次）

- 官方 13 页（含新闻稿）逐页比对：文档 8 页、FAQ、Cognition 公告、发布说明均无变化（纯文字行比对完全一致）；发布说明最新仍为 11-17 Devin Bots；价格仍为 $0/$19/$199（价格页差异为手机版套餐区块重复与 SVG 对勾抽取为空，属已知抽取差异）；`poke.com/llms.txt` 仍只列 7 个文档页，`usage-and-resets` 仍未列入；新闻稿差异仅站点头尾与创始人照片缩略图地址，属已知抽取差异。
- 首页纯文字行比对：正文无变化；推文轮播 @handle 集合与存档完全一致（Adonis、brynkerslake、madebylipsum、brockandru、paarugsethi、killswiitchh、geoffreylitt、CoraComputer、antwomanjjj、TrisolarisCap、morganlinton、Scobleizer、dilllxd、calebdotdev、connortbot、dpshde、mrcoven94、Uxsshann、janinaparker），属宣传材料，不作更新；无新增推荐语（首页抽取的桌面版/手机版头图重复行与「Meet Poke」行桌面/手机版拼接属已知抽取差异）。
- kblip 汇总跟进（上轮遗留）：直接打开 bittide.aicompass.dev 镜像页核对，确认为首次测试原帖「We asked 8 AI personal agents to text a friend for us. None of them could.」的聚合转贴（r/AI_Agents，2026-10-22 抓取），非重测原帖；仍无 Reddit 原帖链接，也未写明重测各产品结果（4/8 通过、Poke 是否通过未写明），继续遗留。
- 放弃：openassistant.us「Poke AI Acquired by Cognition: What Changed」（12-02 更新，指南/问答站，Poke 事实均为已收官方资料与 TechCrunch 07-24 的复述，12-06 已判同站；「poke.com Company 链接现指向 cognition.com」仅为站内导航细节，无产品实质内容）；rightaichoice.com Poke 页——目录站，Poke 事实均为已收资料的复述，无一手内容（多轮已判）；spiritt.ai iMessage 助手指南（12-02 核查，厂商自推，多产品对照，Poke 部分为官网复述，12-01/12-02 已判同站）；tiwen.com Devin Bots 发布稿——AI 聚合新闻，只讲 Devin Bots 发布与赠送活动，Poke 仅为活动渠道顺带提及，按「只讲 Devin 的不收」处理；saassentinel.com Cognition 78 亿美元融资新闻（12-03，讲 Cognition 融资，Poke 仅在收购盘点中一笔带过，12-04 已判同类）；noriagentic.com Nori vs Devin——以 Devin 为主，Poke 仅在收购条目中顺带提及；autobound.ai Cognition 公司页与新闻列表——7 月收购报道转述/聚合，付费墙后无全文（12-04 已判）；explainx.ai、satelium.com、mezha.net、thebrief.news 收购分析（7 月，窗口外，11-29/12-03 已判）；dailyaibrief、theoutpost.ai 的 Devin Bots 新闻（只顺带提及 Poke，11-29/12-04 已判）；hashlytics.io、memeburn、techtimes 的 6 月 Apple 批准报道（窗口外，同一事件已收 TechCrunch 6-04 一篇，11-29 已判）；techbuzz.ai、aichief.com（TechCrunch 04-08 旧稿改写，窗口外，原文已收）；therundown.ai Poke 工具概览（8-31 评审，窗口外，11-29 已判）；TechCrunch 04-08、06-04、07-24——已收，重复。
- 供 industry 轮次注意：TechCrunch 短信合集仍为 11-21 版，未见 12 月新版（本轮检索仍只见 11-21 版原文与 ailearningground、ai-digest-1、truncated.ai、llmcompass、studio.aisa.one、eyas.cc、newsgab.com 等二手转载/摘要）；aitoday.my.id「Text Me Instead」短信助手综述（约 10 月，TechCrunch 10-10 清单的行业述评，多产品，Poke 仅一节）未按 poke 收。
- 候选产品线索：本轮无新增；AgentMob（12-04 已记）与 Poki（开源 iPhone 智能体应用）仍等 Sky 决定。
- 遗留：app.devin.ai 上「Poke Multi-Part Agent Prompts」wiki 页（疑似 Poke 系统提示词转录，来源不明、无发布日期）仍留待 Sky 决定，本轮只报告、不擅自决定；kblip 汇总的 Reddit 重测原帖仍未找到，继续遗留。

## 2026-12-10 判断记录（10:16 轮次）

- 官方 13 页（含新闻稿）逐页比对：文档 8 页、FAQ、Cognition 公告、发布说明均无变化（纯文字行比对完全一致）；发布说明最新仍为 11-17 Devin Bots；价格仍为 $0/$19/$199（价格页差异为手机版套餐区块重复与 SVG 对勾抽取为空，属已知抽取差异）；`poke.com/llms.txt` 仍只列 7 个文档页，`usage-and-resets` 仍未列入；新闻稿差异仅站点头尾，属已知抽取差异。
- 首页纯文字行比对：正文无变化；推文轮播 @handle 集合与存档完全一致，属宣传材料，不作更新；无新增推荐语（桌面版/手机版头图重复行属已知抽取差异）。
- kblip 汇总跟进（上轮遗留）：本轮检索仍只见 kblip 汇总页与 bittide.aicompass.dev 的首次测试镜像，未找到 Reddit 重测原帖，也未写明各产品结果（4/8 通过、Poke 是否通过未写明），继续遗留。
- 放弃：tooldirectory.ai、theaiagentindex.com（12-04 更新）、aiagentfieldguide.com、aitools-directory.com（12-03 核价）、rightaichoice.com（12-09 核查）、aiagentslist.io、bestaiagents.app 的 Poke 页——目录站/聚合站案头整理，Poke 事实均为已收官方资料与 TechCrunch 旧稿的复述，无一手实测（多轮已判同类）；bestpersonalagents.com Poke 评测页与短信助手榜（12-09 更新，Poke 仍 7.1 分、无署名、无实测过程，12-01/12-06 已判同站）；openassistant.us 收购问答与短信助手横评（12-02 复核，12-06/12-09 已判）；winzheng.com、pan.parallax.kr、benzatine.com、digitalfrontier.news 的 7 月收购稿转载/改写（窗口外，原文已收）；autobound.ai Cognition 新闻列表（12-08 更新，7 月收购条目转述，付费墙后无全文，12-04/12-09 已判）；tiwen.com Devin Bots 发布稿（只讲 Devin，Poke 仅为活动渠道，12-09 已判）；saassentinel.com Cognition 融资新闻（12-03，Poke 仅在收购盘点中一笔带过，12-04/12-09 已判同类）；noriagentic.com Nori vs Devin（以 Devin 为主，Poke 仅顺带提及，12-09 已判）；spiritt.ai iMessage 助手指南（12-02 核查，厂商自推，多轮已判）；fabric.so 助手大战综述（厂商自推且 Poke 部分含已过时的动态定价信息，11-29/12-01 已判）；aiassistantlist.com Poke 评测（11-08 更新，窗口外，目录站）；aitoolblaze.com Poke 评测（6 月，窗口外）；Product Hunt Gabe Perez 一周评测（2025-09，窗口外，原站 403、Wayback 快照 404，仍取不到全文）；Unite.AI Poke 实测、TechCrunch 04-08/06-04/07-24——已收，重复；ai123.com 的 Poke-Aurora/RoboAPI 新闻（12-09）为具身机器人公司，与 Poke 个人智能体不是同一家，不得混淆（12-08 已注明）；LINUX DO 12-03/12-05 两帖为 Devin Max 额度转让与赞助活动讨论，Poke 仅为 11 月活动来源顺带提及，非产品实测，不收；geradinpartners.com 的 Meta AI/WhatsApp 案件公告（标注 10/06/26，窗口外，律所自述、法律事项，且全库未收过此案，不在本轮窗口内处理）。
- 供 industry 轮次注意：bodybuddy.app「6 Best AI Agents for iMessage and Texting (2027)」（约 12-06，BodyBuddy 厂商自推多产品对照，明言未做受控实测，Poke 行价格与官网一致、无新信息）、dbotmaker.io「9 Best AI Concierge Apps of 2026」（12-06 更新，多产品案头评分，Poke 8.8 分居首，事实取自厂商页）、brightmind.club「Poke for ADHD」（约 12-05，案头整理，引用 TechCrunch 三篇与 12-05 官网核查，无一手实测）未按 poke 收；TechCrunch 短信合集仍为 11-21 版，未见 12 月新版。
- 候选产品线索：BodyBuddy（iMessage 健康问责助手，$19/月起）仅见于其自家对照文，未独立核实，列候选等 Sky 决定；AgentMob（12-04 已记）与 Poki（开源 iPhone 智能体应用）仍等 Sky 决定。
- 遗留：app.devin.ai 上「Poke Multi-Part Agent Prompts」wiki 页（疑似 Poke 系统提示词转录，来源不明、无发布日期）仍留待 Sky 决定，本轮只报告、不擅自决定；kblip 汇总的 Reddit 重测原帖仍未找到，继续遗留。

## 2026-12-13 判断记录（10:16 轮次）

- 官方复查：poke.com 首页、价格、FAQ、文档 8 页（含 release notes、usage-and-resets）、llms.txt 与 Cognition 公告均可达；release notes 最新仍为 2026-11-17 Devin Bots，价格仍为 $0/$19/$199，llms.txt 仍只列 7 个文档页（usage-and-resets 仍未列入）；首页仍为 Devin Bots 横幅，未见实质变化，不作原文更新。
- WhatsApp 12-14 限制复查：本轮报道（Notebookcheck 12-13、crosswalk 12-12 更新的时间线等）仍只确定点名 Instinct 12-14 在欧洲、巴西、土耳其以外停用、Twin 须在 2027-01-04 前停发；Poke 仅在 crosswalk 中被记为 2025 年曾面临同一问题、mahapps 聚合稿笼统称受影响，未见 Poke/Cognition 官方说明或一手报道点名 Poke 本轮受限，不臆测影响，生效后继续留意官方说明；多产品时间线属 industry 范畴，未按 poke 收。
- kblip 汇总跟进（遗留）：换检索词仍未找到 Reddit 重测原帖与各产品结果（4/8 通过、Poke 是否通过未写明），继续遗留。
- 放弃：rightaichoice（12-13 核查戳）、tooldirectory.ai、dbotmaker.io（12-09 核查）、aiagentfieldguide（12-07 核查）、aitools-directory（12-03 核价）、smsaiagents、aiassistantlist（11-08 更新）、openassistant.us（12-02 更新）、spiritt.ai 替代品页（12-11 更新、厂商自推）——目录站/榜单/案头整理，Poke 事实均为已收官方资料与 TechCrunch 旧稿复述，无一手实测；winzheng 04-08/07-24 旧稿转载（12-13 更新戳为镜像刷新）、cybercorsairs、dailycodesolutions——旧闻改写，原文已收；valueaddvc Cognition 深挖（12-10）以 Cognition 融资与 Devin 为主，Poke 仅收购盘点一笔带过；brightmind.club ADHD 短信助手对照（12-05 核查）为多产品对照、Poke 行无新信息，属 industry；LINUX DO 12-03/12-05/12-09 帖为 Devin 额度/赞助讨论，Poke 仅为 11 月活动来源顺带提及，非产品实测。
- 供 industry 轮次注意：crosswalk.to「AI agents banned from WhatsApp: Instinct, Twin and Poke, a timeline」（12-12 更新，多产品时间线，Poke 部分为 2025 年旧影响）、Notebookcheck 12-13 WhatsApp 限制报道（Instinct/Twin 为主）、brightmind.club ADHD 对照、smsaiagents 短信助手对照未按 poke 收；TechCrunch 短信合集仍为 11-21 版，未见 12 月新版。
- 候选产品线索：AgentPhone（TechCrunch 12-09 报道其 450 万美元种子轮，为智能体提供电话号码的基础设施服务，非个人智能体本身）仅作线索，等 Sky 决定是否记录；AgentMob、Poki、BodyBuddy 仍等 Sky 决定。
- 遗留：app.devin.ai 上「Poke Multi-Part Agent Prompts」wiki 页（疑似 Poke 系统提示词转录，来源不明、无发布日期）仍留待 Sky 决定，本轮只报告、不擅自决定；kblip 汇总的 Reddit 重测原帖仍未找到，继续遗留；WhatsApp 12-14 生效后留意 Poke 官方说明。
