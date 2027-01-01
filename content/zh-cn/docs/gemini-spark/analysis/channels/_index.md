---
title: "Gemini Spark：交互渠道"
linkTitle: "交互渠道"
weight: 50
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  Task（原 Spark）的主入口是 Gemini 应用里的 Chat / Task 切换，2026-12-14 起美国、加拿大、澳大利亚、韩国另有 Agent 标签页，用一条持续对话交办事务并接收主动更新；2026-11-17 起在美国新增短信（RCS）、邮件（gemini@google.com）两个入口，并能用 Google 虚拟号码代用户给商家打电话。对外发信仍以用户自己的 Gmail 进行。
---

## 概要

- 主入口在 Gemini 应用（手机、网页、Mac）里：2026-10 起 Spark 从独立空间并入主界面，改成输入框旁的 Chat / Task 切换，改名 Task，官方没有发公告。据 Plain AI Daily 对帮助页存档的比对，改动发生在 10-09 至 10-16 之间，技能召唤同时由 `/` 改为 `@`；11-17 的发布说明是第一份用新名字的发布说明。维络曲线（12-10）则写作 11-17「正式改名」。
- 2026-12-14 起新增 Agent 标签页：一条跨设备同步的持续对话，打字、语音、摄像头都在同一处，后台进度在 Activity 中查看。它不需要用户切换模式，官方称 Chat 与 Tasks 以后也会汇合。主动更新默认发在这条对话里，美国用户可改为短信接收。
- Android 上也可以长按电源键唤起助手，在助手界面里做同样的 Chat / Task 切换。Bloomberg 指出切换要用户手动判断，与 OpenAI 的聊天、工作模式有同样的问题。
- 2026-11-17 起，美国用户可以给 Gemini 发短信（Google Messages 或 iMessage 的 RCS）派任务，也可以把邮件发到 gemini@google.com。I/O 时预告的「给 Spark 发短信和电子邮件」至此落地。
- 同日推出代打电话：Gemini 用 Google 虚拟号码打给经验证的美国商家，开头声明自己是 AI 助手；路易斯安那、印第安纳、明尼苏达、蒙大拿不能自动拨打。
- 所有新入口都限美国、英语、个人账号；短信不是端到端加密。
- Google Messages 测试版（美国）把 Gemini 换成了基于 RCS Business Messaging 的 Tasks 聊天，会每天早上主动发消息；Gemini Live 12-14 起可以交办挂断后继续运行的任务，在 Live 可用地区免费。
- 对外沟通仍以用户的身份进行：起草和发送用户 Gmail 中的邮件，发前确认；Task 没有自己的邮箱或号码（短信与电话用 Google 的号码）。UC Today 指出它与 Claude Duet 一样不进 Teams。让代理人拥有自己企业账号的是 12-09 在 Workspace 推出的 Gemini Minis，那是面向企业的另一个产品。

## Gemini 应用内：Chat / Task 切换

任务只在 Gemini 移动应用（Android、iPhone）、Mac 应用和 gemini.google.com 网页版可用（[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})）。2026-10 的改版：

| 日期 | 变化 | 资料 |
| --- | --- | --- |
| 2026-10-01 前后 | 网页版去掉「Switch to Spark」独立空间，提示框下方改为 Chat / Task 切换，任务与对话合并到同一侧栏，新增「Scheduled」区域；无官方博客 | [Chrome Unboxed]({{< relref "/docs/gemini-spark/sources/media/2026-10-01-chromeunboxed-ditching-spark-brand" >}}) |
| 2026-10-12 | Android 版改版，「Gemini Spark Settings」改名「Task settings」；当时 iOS 和网页版尚未看到 | [9to5Google]({{< relref "/docs/gemini-spark/sources/media/2026-10-12-9to5google-task-redesign" >}}) |
| 2026-10-09 至 10-16 | 帮助文章标题由「使用 Gemini Spark」改为「在 Gemini 应用中管理你的任务与工作流」；入口由侧边栏「切换到 Spark」改为文本框下方的 Chat / Task 切换，「Gemini Spark 设置」改为「任务设置」，技能召唤由 `/` 改为 `@`；隐私中心 10-13 更新时加了「以前称为 Spark」的说明 | [Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}}) |
| 2026-11-17 | 发布说明 2026.11.17 第一次使用新名字，但没有把它当作改名来说明 | [Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}}) |
| 截至 2026-11-28 | 帮助页称 Spark 改名 Task，因为用户总在说要让 Gemini 完成「tasks」；已有任务和计划保留 | [帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}}) |

两篇媒体对网页版改版时间的说法不一致，可能是灰度不同。11 月的官方博客和产品页称「Tasks in Gemini」，入口是把首页开关从 Chat 切到 Task（[免费开放博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-tasks-gemini-free" >}})、[11 月产品页]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-tasks-product-page" >}})）。Lifehacker 描述为 Spark原本住在独立标签页，现在并入 Gemini 界面（[Lifehacker 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-gemini-tasks-surprisingly-useful" >}})）。

note 的日本免费账号实测发现，Chat / Task 切换只在新建对话的首页出现，任务完成后的对话画面里找不到（[note 免费版实测]({{< relref "/docs/gemini-spark/sources/community/2026-11-29-note-tasks-free-hands-on" >}})）。12-02 免费范围扩大到 190 个国家和地区后，更多用户的提示框旁出现了 Chat 与 Task（[9to5Google：190 国免费]({{< relref "/docs/gemini-spark/sources/media/2026-12-02-9to5google-tasks-free-190-countries" >}})）。

改名的日期各资料写法不同：Plain AI Daily 依帮助页存档定在 10-09 至 10-16（[Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}})），十款常驻智能体对照写作「2026 年 10 月更名」（[十款常驻智能体对照]({{< relref "/docs/industry/sources/community/2026-12-03-beyond-chatbot-always-on-agents" >}})），维络曲线写作 11-17「正式改名為 Tasks」（[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})）。后者与 11-17 发布说明首次使用新名字的日期一致。

Android 上，How-To Geek 12-06 写明可以打开 Gemini 应用，或长按电源键通过助手唤起 Gemini，两个界面有同样的 Chat / Task 切换（[一提示词管晨间]({{< relref "/docs/gemini-spark/sources/media/2026-12-06-howtogeek-morning-routine-one-prompt" >}})）。12-03 的中东北非官方博客沿用「在 Gemini 应用内从 Chat 切换到 Task」的说法（[Tasks 中东北非免费]({{< relref "/docs/gemini-spark/sources/official/2026-12-03-tasks-gemini-mena-free" >}})）。Bloomberg 认为这个开关与 OpenAI 的聊天、工作模式问题类似：用户并不总能判断哪些工作需要切到 Task，而 Task 模式通常消耗更多 token（[Bloomberg 五款对照]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})）。

新名字与 Google 的待办应用 Google Tasks 撞名，被 John Gruber 等人嘲讽；heysidekick 称 Google 自己各页的名称也不统一（[heysidekick 辨析]({{< relref "/docs/gemini-spark/sources/community/2026-11-25-heysidekick-tasks-vs-google-tasks" >}})）。UseWhichTool 也记下用户仍把这项功能称作 Gemini Spark，而 Google 帮助中心称之为任务（[UseWhichTool 13 款助手对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}})）。

## Agent 标签页：一条持续对话（2026-12-14 起）

新 agent 放在 Gemini 应用左侧菜单的「Agent」标签页，覆盖 Android、iOS、网页、macOS、Windows（[新 Gemini agent]({{< relref "/docs/gemini-spark/sources/official/2026-12-14-new-gemini-agent" >}})、[帮助：Gemini 智能体]({{< relref "/docs/gemini-spark/sources/official/2026-12-31-help-use-manage-agent" >}})）。与 Task 的差别在交互方式：

| | Task 模式 | Agent 标签页 |
| --- | --- | --- |
| 对话 | 每项任务一个线程，结果留在线程里 | 一条持续对话，各设备同步；删除后可重新开始，不必重新设置 |
| 谁先开口 | 用户派任务或建计划 | 用户交办，也会主动发早间概要和紧急提醒 |
| 进度 | 任务线程与工作面板 | 点按 Gemini 标志进入 Activity，可停止、恢复、批准、接管屏幕 |
| 语音 | Live 中创建任务 | 在对话中直接点按 Live |
| 分享 | 资料未写限制 | 不能生成公开链接 |

主动更新只发到一个地方：设置过短信的美国用户收短信，其余用户在 agent 对话里收，可在任务设置的「渠道」中改（[帮助：Gemini 智能体]({{< relref "/docs/gemini-spark/sources/official/2026-12-31-help-use-manage-agent" >}})）。Google Messages 的连接将以 Android 测试版推出，让 Gemini 读取短信详情、起草和发送回复（[新 Gemini agent]({{< relref "/docs/gemini-spark/sources/official/2026-12-14-new-gemini-agent" >}})）。

CNET 作者的经历显示入口还不稳定：iPad 上的应用更新前看不到 Agent 标签页，却把上一个任务显示为普通对话列表里的步骤清单；更新后标签页出现，那份清单不见了（[CNET 初体验]({{< relref "/docs/gemini-spark/sources/media/2026-12-29-cnet-gemini-agent-first-time" >}})）。

推断：Bloomberg 批评过 Chat / Task 开关要用户自己判断。Agent 标签页取消了这一步，但在 Chat 与 Tasks 汇合之前，用户面对的是 Chat、Task、Agent 三个并存的入口。

## 任务线程的查看与管理

帮助页「查找与管理任务」（12-10 重收，只把 Keep Activity 改称 History）说明，在网页版和 Mac 应用的侧栏「全部」下可以看到最近的任务线程，旁边的图标表示进度：就绪、需要关注、进行中；可以按状态筛选、搜索，置顶、重命名、删除线程，或加入笔记本（notebooks）。网页版用悬停后的「更多」菜单，Mac 应用用右键。只有开启历史记录（History）时，任务才会列在侧栏中（[帮助：查找与管理任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-find-and-manage-tasks" >}})）。

## 短信与邮件（2026-11-17，美国）

| | 短信 | 邮件 |
| --- | --- | --- |
| 方式 | 在 Google Messages 或 iMessage 中给 Gemini 发 RCS 消息，私密一对一线程 | 发到 gemini@google.com（须在「收件人」栏），可用 Gmail 或带「使用 Google 登录」的邮件应用 |
| 条件 | 美国个人账号、账号语言英语、美国手机号且运营商受支持；Android 要开 RCS 并与 Gemini 同号同账号；iPhone 要开 RCS Messaging 与 RCS Business Messages；在 Gemini 设置的 Channels 中验证手机号 | 美国个人账号；Gemini 与 Gmail 同一账号；在设置中开启「用电子邮件联系 Gemini」 |
| 能做什么 | 派任务，中途回复改方向；可发图片（如拍学校传单加日历），附件每个上限 15 MB；Gemini 按时发进度消息，重大操作前暂停等一键确认 | 只能创建任务，回一封含任务链接的邮件；再发邮件询问进展会新建任务 |
| 不支持 | 部分运营商；STOP 退订、START 重新订阅 | 附件超过 10 个；自动转发、委托发送、非 Gmail 账号、工作或学校账号、gemini+xx 一类改写地址；绝不「回复全部」 |
| 资料 | [帮助：短信任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-text-tasks" >}})、[发布说明 11-17]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-release-notes-tasks" >}}) | [帮助：邮件任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-email-tasks" >}})、[发布说明 11-17]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-release-notes-tasks" >}}) |

12 月的第三方资料转述的条件与帮助页一致：Plain AI Daily 写明两者免费、仅美国、仅英语、18 岁以上，在 gemini.google.com「设置」下的「渠道（Channels）」中一次性设置（[Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}})）；FreshSynapse 写明短信需要经验证的美国电话号码，邮件转发到 gemini@google.com 即可启动任务（[Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}})）。四智能体同题实测据 The Verge 转述了同样的美国入口（[四智能体同题实测]({{< relref "/docs/industry/sources/media/2026-12-02-four-agent-same-prompt-test" >}})）。这些资料都没有短信或邮件派任务的实测。

官方博客的示例：作者早上用短信让 Gemini 往 Instacart 订单里加东西，路上补发一张空麦片盒的照片；把一批学校邮件转发给 gemini@google.com，一分钟内日期进了日历，Gemini 还发现篮球训练冲突，问作者要不要给另一位家长发短信换接送（[免费开放博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-tasks-gemini-free" >}})）。

I/O 发布稿曾预告用户将能「给 Spark 发短信和电子邮件」（[I/O 发布稿]({{< relref "/docs/gemini-spark/sources/official/2026-05-19-next-evolution-gemini-app" >}})），到 11-17 落地。新入口创建的任务以新任务线程出现在 Gemini 应用侧栏（[发布说明 11-17]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-release-notes-tasks" >}})）。删除短信或邮件不会删除 Gemini 中的记录，反之亦然；短信不是端到端加密，运营商可能访问内容（[帮助：短信任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-text-tasks" >}})、[帮助：邮件任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-email-tasks" >}})）。

## Google Messages 与 Gemini Live

- **Google Messages**：9to5Google 在美国的 Messages 测试版（20261120_01_RC00）中看到，Gemini 悬浮按钮引导到 gemini.google.com/channels，设置后进入一个基于 RCS Business Messaging 的新聊天，取代 2024 年起的旧 Gemini 直聊集成；需先在 Gemini 应用中开启任务。作者连续数日每天早上收到当天日程和值得留意的事，也能问天气、发图片和文件，觉得它「比 Gemini 应用更像一位助手」（[9to5Google：Messages 中的 Tasks]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-9to5google-messages-tasks" >}})）。
- **Gemini Live**：已能在 Live 中创建单次或定时任务；Android Authority 在 Google app 17.78.14 中手动激活了未发布的界面，Live 顶部新增 Activity 入口集中查看 Tasks 和 Scheduled，输入方式也可能从中央按钮改为文本框，是否推出不确定（[Gemini Live 拆包]({{< relref "/docs/gemini-spark/sources/media/2026-11-27-gemini-live-tasks-front-center" >}})）。

## 代打电话（2026-11-17，美国）

帮助页的规则（[帮助：代打电话]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-phone-calls" >}})）：

- **方式**：用 Google 虚拟号码拨打，不产生运营商资费；可以同时打给多家、排到以后某个时间；通话前用户审阅任务摘要（拨打的号码、将分享的姓名和联系方式）；通话中屏幕卡片显示进度，结束后在聊天里看摘要和完整记录。
- **披露**：每通电话开头声明自己是来自 Google 的 AI 助手，代表用户在录音线路上通话；商家可随时退出，也可在商家页面退出或重新加入。
- **限制**：只能打给经 Google 验证的美国商家；不拨紧急电话；不在电话中付款或传递社保号、财务、密码、健康信息；不用于电话营销；商家要求超出计划的事时结束通话；每天的通话数有上限。用户须 18 岁以上、在美国、个人账号、设备语言英语。
- **州法**：不能自动拨打路易斯安那、印第安纳、明尼苏达、蒙大拿的商家；内布拉斯加周日和节假日只能在 13:00–21:00 拨打。

官方博客的脚注写的是功能在印第安纳、路易斯安那、明尼苏达、蒙大拿、内布拉斯加五州不可用（[免费开放博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-tasks-gemini-free" >}})），Techno360 沿用了这一说法（[Techno360 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-19-techno360-tasks-free-india" >}})），与帮助页对内布拉斯加的口径不同。博客示例是同时给两家经销商打电话订保养，五分钟内订好并放进日历（[免费开放博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-tasks-gemini-free" >}})）。TechRadar 的五项实测中也有一项汽车保养预约，获批后完成（[TechRadar 五项实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-20-gemini-tasks-free-five-jobs" >}})）。

FreshSynapse 12-03 的对照表把代打电话列为 Tasks 有、Dots「未宣布」的一项，仍限美国（[Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}})）。四款对比一文的对照：代打商家电话，Gemini（美国）与 Muse（付费美国用户，11-12 推出）有，Claude 没有，ChatGPT 的智能体文档中没有（[20 美元四款对比]({{< relref "/docs/industry/sources/community/2026-11-22-four-agents-twenty-dollars" >}})）。

12 月的两篇实测结果相反：

- ZDNET 作者让 agent 打电话订位，约一分钟准备、60 秒通话，随后收到 6:30 的预订确认，作者回电核实预订确实存在；询问三家水管工，不到 10 分钟得到对照结果。通话中没有实时转录，只显示「正在振铃」「通话中」等状态。作者也遇到对方不愿与 AI 交谈，以及一家餐厅已选择拒接 AI 来电（[ZDNET 代打电话]({{< relref "/docs/gemini-spark/sources/media/2026-12-20-zdnet-gemini-agent-calls" >}})）。
- CNET 作者让它给两家花店打电话查库存，两家都不接受或屏蔽自动来电（[CNET 初体验]({{< relref "/docs/gemini-spark/sources/media/2026-12-29-cnet-gemini-agent-first-time" >}})）。

地区上，帮助页（11 月版）写仅美国；维络曲线 12-19 版写美国、加拿大、澳大利亚、新西兰（[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})）；12-14 公告在电话一项加了脚注，本库没有收到脚注内容（[新 Gemini agent]({{< relref "/docs/gemini-spark/sources/official/2026-12-14-new-gemini-agent" >}})）。Deepwater 12-17 称 Gemini 不提供通话（[Deepwater 六款实测]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})），它测的是 9 月下旬起约六周内的 Spark，早于这项功能。

推断：代打电话的技术环节能走通，瓶颈在商家一侧。官方允许商家退出，退出的商家越多，这项能力越依赖对方是否愿意接。

## 对外以用户的身份沟通

Task 没有自己的邮箱。实测中它以用户的 Gmail 起草和发送邮件，发前要确认（[WIRED 上手]({{< relref "/docs/gemini-spark/sources/media/2026-05-29-wired-spark-hands-on" >}})、[The Verge 旅行规划]({{< relref "/docs/gemini-spark/sources/media/2026-06-02-verge-spark-trip-planning" >}})）；TechRadar 的包裹追踪任务中，Gemini 起草催问邮件，作者批准后发出（[TechRadar 五项实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-20-gemini-tasks-free-five-jobs" >}})）。鸿煊把这种做法归为「Gemini 产品内身份」，与给智能体配独立邮箱、号码的 Manus Cue 对照（[鸿煊]({{< relref "/docs/industry/sources/community/2026-11-06-hongxuan-what-is-new" >}})）；Muse 替代品对照一文也把有自己邮箱、号码和钱包列为 Manus Cue 的特点（[Muse 替代品对照]({{< relref "/docs/industry/sources/media/2026-11-25-meta-muse-alternatives-9-agents" >}})）。

维络曲线把 Muse、Dots、Duet、Grok Bot、Gemini Tasks 归为「雲端代管的個人代理人」，并称目前只有 Gemini Minis 和 Microsoft Autopilot 让代理人拥有自己的企业账号（[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})）。Gemini Minis 于 12-09 在 Google Workspace 推出，面向 Business 和 Enterprise，Team Minis 以单独的 `@agents.yourcompany.com` 同事账户开通（[Toolcolumn 按套餐对照]({{< relref "/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan" >}})）；它与个人版的 Task 是两个产品。

UC Today 从企业角度指出，Claude Duet 和 Tasks in Gemini「完全跳过 Teams」，活在自己的应用里，Dots 与 Grok Bot 可以在 Teams 中被 @（[UC Today]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}})）。

## 通知

需要用户输入时，Gemini 推送通知；用户正在网页上看同一任务时不推手机（[更新日志]({{< relref "/docs/gemini-spark/sources/official/2026-07-17-whats-new-for-spark" >}})）。购买就绪、通话结束、需要接管浏览器时也会通知（[帮助：购买与付款]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-purchases-payments" >}})、[帮助：代打电话]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-phone-calls" >}})）。

每日简报（Daily Brief）原是一项较轻的功能：每天一次的个性化晨间摘要，面向付费档位，限年满 18 岁的美国用户（[Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}})）。新 agent 正在取代它：不常用的人侧栏里直接换成「Agent」，常用的人暂时保留原标签页，在 agent 中完成设置后每日简报的通知自动暂停（[帮助：Gemini 智能体]({{< relref "/docs/gemini-spark/sources/official/2026-12-31-help-use-manage-agent" >}})）。

## 资料缺口

- 短信、邮件、电话三个入口开放到美国以外的时间表；Messages 中 Tasks 聊天的正式推出时间。
- Gemini Live 中创建的任务与 Task 模式是否同一套机制、是否共用额度。
- 短信、邮件派任务的独立实测；代打电话的成功率统计（目前只有零星个例）。
- Google Messages 连接的推出时间与实际效果；Chat 与 Tasks 汇合的时间。

## 主要资料

- 官方：[帮助：任务与工作流]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-tasks-and-workflows" >}})（入口与改名）；[发布说明 11-17]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-release-notes-tasks" >}})、[免费开放博客]({{< relref "/docs/gemini-spark/sources/official/2026-11-17-tasks-gemini-free" >}})（新渠道）；[帮助：短信任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-text-tasks" >}})、[帮助：邮件任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-email-tasks" >}})、[帮助：代打电话]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-phone-calls" >}})（短信、邮件、电话）；[11 月产品页]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-tasks-product-page" >}})；[更新日志]({{< relref "/docs/gemini-spark/sources/official/2026-07-17-whats-new-for-spark" >}})、[帮助：购买与付款]({{< relref "/docs/gemini-spark/sources/official/2026-11-28-help-purchases-payments" >}})。
- 媒体：[9to5Google：Messages 中的 Tasks]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-9to5google-messages-tasks" >}})、[Gemini Live 拆包]({{< relref "/docs/gemini-spark/sources/media/2026-11-27-gemini-live-tasks-front-center" >}})、[9to5Google：190 国免费]({{< relref "/docs/gemini-spark/sources/media/2026-12-02-9to5google-tasks-free-190-countries" >}})、[Chrome Unboxed]({{< relref "/docs/gemini-spark/sources/media/2026-10-01-chromeunboxed-ditching-spark-brand" >}})、[9to5Google]({{< relref "/docs/gemini-spark/sources/media/2026-10-12-9to5google-task-redesign" >}})、[Lifehacker 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-24-gemini-tasks-surprisingly-useful" >}})、[Techno360 实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-19-techno360-tasks-free-india" >}})、[TechRadar 五项实测]({{< relref "/docs/gemini-spark/sources/media/2026-11-20-gemini-tasks-free-five-jobs" >}})、[WIRED 上手]({{< relref "/docs/gemini-spark/sources/media/2026-05-29-wired-spark-hands-on" >}})、[The Verge 旅行规划]({{< relref "/docs/gemini-spark/sources/media/2026-06-02-verge-spark-trip-planning" >}})；[UC Today]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}})、[Muse 替代品对照]({{< relref "/docs/industry/sources/media/2026-11-25-meta-muse-alternatives-9-agents" >}})。
- 社区：[heysidekick 辨析]({{< relref "/docs/gemini-spark/sources/community/2026-11-25-heysidekick-tasks-vs-google-tasks" >}})、[note 免费版实测]({{< relref "/docs/gemini-spark/sources/community/2026-11-29-note-tasks-free-hands-on" >}})；[鸿煊]({{< relref "/docs/industry/sources/community/2026-11-06-hongxuan-what-is-new" >}})、[20 美元四款对比]({{< relref "/docs/industry/sources/community/2026-11-22-four-agents-twenty-dollars" >}})。
- 2026-12-13 补充：[Tasks 取消付费要求]({{< relref "/docs/gemini-spark/sources/community/2026-12-02-plainaidaily-tasks-free-no-plan" >}})（改名经过的存档比对、渠道条件、每日简报）、[帮助：查找与管理任务]({{< relref "/docs/gemini-spark/sources/official/2026-11-05-help-find-and-manage-tasks" >}})（任务线程管理，12-10 重收）、[一提示词管晨间]({{< relref "/docs/gemini-spark/sources/media/2026-12-06-howtogeek-morning-routine-one-prompt" >}})（Android 电源键入口）、[Tasks 中东北非免费]({{< relref "/docs/gemini-spark/sources/official/2026-12-03-tasks-gemini-mena-free" >}})、[Bloomberg 五款对照]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})（手动切换的问题）、[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})（11-17 改名说法、个人与企业代理人）、[Toolcolumn 按套餐对照]({{< relref "/docs/industry/sources/community/2026-10-22-ai-personal-agents-by-plan" >}})（Gemini Minis）、[十款常驻智能体对照]({{< relref "/docs/industry/sources/community/2026-12-03-beyond-chatbot-always-on-agents" >}})、[Dots 与 Tasks 对照]({{< relref "/docs/industry/sources/community/2026-12-03-dots-vs-gemini-tasks-freshsynapse" >}})、[四智能体同题实测]({{< relref "/docs/industry/sources/media/2026-12-02-four-agent-same-prompt-test" >}})、[UseWhichTool 13 款助手对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}})。
- 2027-01-01 补充：[新 Gemini agent]({{< relref "/docs/gemini-spark/sources/official/2026-12-14-new-gemini-agent" >}})、[帮助：Gemini 智能体]({{< relref "/docs/gemini-spark/sources/official/2026-12-31-help-use-manage-agent" >}})（Agent 标签页、主动更新的接收渠道、每日简报的迁移）、[ZDNET 代打电话]({{< relref "/docs/gemini-spark/sources/media/2026-12-20-zdnet-gemini-agent-calls" >}})、[CNET 初体验]({{< relref "/docs/gemini-spark/sources/media/2026-12-29-cnet-gemini-agent-first-time" >}})（代打电话一成一败、iPad 入口）、[Deepwater 六款实测]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})（称不提供通话，测试早于该功能）。
