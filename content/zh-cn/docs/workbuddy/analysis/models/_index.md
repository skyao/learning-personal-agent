---
title: "WorkBuddy：模型"
linkTitle: "模型"
weight: 70
analyzedAt: 2026-12-13
sourcesUntil: 2026-12-12
description: >
  WorkBuddy 不绑定单一模型：12-08 版模型页列出混元、GLM、MiniMax、Kimi、DeepSeek、阶跃、小米等 16 个内置模型，按快速、均衡、极致三档供用户选择，也可以接自定义 API 或本地 Ollama，内部辅助任务可单设模型。各模型按倍率扣积分，倍率只见于社区截图。国际版 11 月加入 Gemini 4 Carbon，12-11 定价页写明 Free 不能用 GPT、Gemini、Grok 系列；国内 11 月中旬接入混元 Hy4 flash 并限免到 12-31，12-01 接入阶跃 Step 5。资料中没有为智能体专门训练模型的说法。
---

## 概要

- 多模型并列：2026-12-08 版模型页列出 16 个内置模型，内置模型表整体换了一批：新增 Hy4、Hy4 flash、Step-5、Xiaomi MiMo-V2.6-Pro、匿名模型 Space-Bunny 等 11 个，删去 Hy4 preview、Hy3 等 9 个，并注明「以 WorkBuddy 客户端实际展示为准」。没有资料说明有为 WorkBuddy 专门训练或优化的模型。
- 用户自选：三档模式（快速、均衡、极致）加思考强度、上下文窗口档位，档位越高单轮积分越多；体验版为 Auto 调度，付费版全模型可选。12-08 版新增「辅助任务模型」，提示词增强、标题生成、会话摘要、记忆筛选等内部任务可单独指定模型。
- 按倍率计费：官方页面不列倍率；社区截图显示选择器里各模型标倍率（0.00x 到 0.78x 不等），「智能调度」三档为 0.15x、0.50x、1.00x。什么值得买的账单分析称，同一段话换模型扣的积分「可能差几倍甚至十几倍」。
- 可以接自定义模型：腾讯云 Token Plan、腾讯云/智谱/Kimi 的 Coding Plan、本地 Ollama、自定义 URL；配置和 API Key 只存在本地。
- 算力紧张时有排队：选择器显示模型繁忙度（空闲到不可用四级），但不阻止选择；实测中标「空闲」的模型也排不上。
- 模型下线时自动切换到同系列新模型，本地自定义模型不受影响。
- 自家模型限免拉用量：据 IT之家转述官方公告，Hy4 flash 接入两周累计完成超 4.8 亿个用户任务，限免延长到 12 月 31 日。12-01 发布的阶跃 Step 5 当天接入，倍率 0.33x、上下文 1M。
- 新模型上线常配积分折扣：DeepSeek-V4.1 Flash 9-10 上线时 5 折，11-05 结束时未及时公告，事后致歉返还；国际版又在 12-01 至 12-14 对它限免（转述官方 X 帖）。
- 国际版的模型范围按档位区分：11-15 上线的 Gemini 4 Carbon 仅对 Pro 计划开放；12-11 定价页写明 Free 只能用部分模型、不能用 GPT/Gemini/Grok 系列，Pro、Pro+、Ultra 可用全部模型，Ultra 抢先用新模型。

## 内置模型与三档模式

模型配置页 2026-12-08 版的内置模型表有 16 项（[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})）：

| 系列 | 模型（页面简介摘要） |
| --- | --- |
| 腾讯混元 | Hy4（最新旗舰，Agent 与多模态专长）、Hy4 flash（更轻量高效的日常主力，适合高频、规模化场景） |
| 智谱 GLM | GLM-5.4（原生多模态）、GLM-5.3（旗舰，复杂软件工程与长程 Agent 任务）、GLM-5.3-Flash（原生多模态）、GLM-5.2（1M 上下文，长程任务） |
| 匿名模型 | Space-Bunny（推理速度极快、编码能力强、原生多模态输入的「匿名大模型」） |
| MiniMax | MiniMax-M4（全新旗舰，办公与长程编码）、MiniMax-M3.1-Flash（原生多模态，推理速度快） |
| Kimi | Kimi-K3.1-Pro（全新旗舰，「3万亿级参数」）、Kimi-K3、Kimi-K2.8-Preview（两者简介相同：复杂长程自主任务、前端开发） |
| DeepSeek | Deepseek-V4.1-Flash（「已更新至 V4.1-Flash-1017 最新版」，1M 上下文，原生多模态）、Deepseek-V4-Pro（旗舰，1M 上下文） |
| 阶跃星辰 | Step-5（新一代旗舰，软件工程、专业办公与创意设计） |
| 小米 | Xiaomi MiMo-V2.6-Pro（旗舰推理模型，面向专业、长程、复杂工作流） |

与 11-10 版的 14 项相比，12-08 版新增 Hy4、Hy4 flash、GLM-5.4、Space-Bunny、MiniMax-M4、MiniMax-M3.1-Flash、Kimi-K3.1-Pro、Kimi-K2.8-Preview、Deepseek-V4.1-Flash、Step-5、Xiaomi MiMo-V2.6-Pro，删去 Hy4 preview、Hy3、GLM-5.1、GLM-5v-Turbo、MiniMax-M3、MiniMax-m2.7、Kimi-K2.7-Code、Kimi-K2.6、Deepseek-V4-Flash（[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})，资料页 dateNote 记载）。旧表的「可用功能」一列（图片输入、思考模式）在 12-08 版中删去，表前说明加了一句「内置模型请以 WorkBuddy 客户端实际展示为准」。11-10 版中 GLM-5.3 标注支持 1M 上下文，12-08 版的 GLM-5.3 简介不再提 1M，标 1M 的是 GLM-5.2 与两款 DeepSeek（[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})）。4.5.0 正式版发布时就支持多模型切换（GLM、DeepSeek 等）（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。

客户端列表与帮助页并不同步：什么值得买 12-07 文章所附的选择器截图里仍有 Hy3，另有表中没有的 GLM-5.3-FlashX（[一天烧掉70块]({{< relref "/docs/workbuddy/sources/community/2026-12-07-smzdm-billing-points-analysis" >}})）；天工开智 11-24 看到的是「混元Hy4、Hy3限时免费」（[天工开智实测]({{< relref "/docs/workbuddy/sources/media/2026-11-24-tiangongkaizhi-workbuddy-hands-on" >}})）。

用户选择的维度（[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})）：

- **三档模式**：快速（简单、明确的任务，响应最快、消耗最低）、均衡（绝大多数任务，不确定时选它）、极致（跨模块重构、多步骤推理等复杂任务，消耗更高但结果更稳定）。
- **思考强度**：可选等级取决于模型本身支持的档位；12-08 版写明已默认选择适合绝大多数任务的强度，一般无需调整。11-17 版关于会话标题自动生成不开启思考模式的说明在 12-08 版被删去（[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})，资料页 dateNote 记载）。
- **上下文窗口**：窗口分默认、适中、超长；页面提醒「更大的窗口不会让模型变聪明」，档位越高单轮积分越大，只对当前任务生效。
- **经济模式**：原「Max 模式」开关移到「设置 → 智能体」，个人版默认开启，自动压缩上下文以降低消耗。
- **辅助任务模型**（12-08 版新增）：增强提示词、生成标题、会话摘要、记忆筛选等内部辅助任务的模型可以单独指定，不影响主对话；默认跟随产品默认模型，也可选内置、自定义或本地模型；所选模型失效时自动回退为默认并提示（[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})）。三哥 12-10 实测称这一设置已全量开放，并把它解读为把杂活从主模型剥离以省积分（[临时对话与辅助模型]({{< relref "/docs/workbuddy/sources/community/2026-12-10-workbuddy-temporary-chat" >}})）。

套餐与模型的关系：体验版是「Auto 模型调度（限免全模型可选）」，标准版及以上「全模型可选」（[帮助：价格]({{< relref "/docs/workbuddy/sources/official/2026-09-24-help-pricing" >}})）。积分消耗取决于模型的 Token 定价和任务复杂度，高级模型单价更高（[帮助：积分]({{< relref "/docs/workbuddy/sources/official/2026-10-09-help-credits" >}})）。日志中还有夜间折扣展示（5.2.3、5.3.3）（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。

5.13.0（12-09，灰度中）的模型相关条目：临时对话可指定与主对话不同的模型（三哥实测，主对话用主力模型、临时对话用 flash 或限免模型）；自定义智能体可配置多个模型、发布后自行切换；企业侧「高级用量策略」可在总用量限额之上叠加单个模型的最高限额；修复本地模型长时间无响应时对话被显示为中断（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})、[临时对话与辅助模型]({{< relref "/docs/workbuddy/sources/community/2026-12-10-workbuddy-temporary-chat" >}})）。三哥引述的官方说明称，「仅问答」（快速问答）与默认的自主工作两种模式的模型设置相互隔离（[临时对话与辅助模型]({{< relref "/docs/workbuddy/sources/community/2026-12-10-workbuddy-temporary-chat" >}})）。

## 积分倍率：每个模型一个系数

官方帮助页不列倍率：12-08 版模型页只有名称和简介（[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})），积分页只说消耗取决于 Token 定价和任务复杂度（[帮助：积分]({{< relref "/docs/workbuddy/sources/official/2026-10-09-help-credits" >}})）。倍率只见于社区资料：

| 出处 | 所见倍率 |
| --- | --- |
| 鱼皮 12-04 教程（[国产版 Codex 保姆级教程]({{< relref "/docs/workbuddy/sources/community/2026-12-04-yupi-workbuddy-hands-on" >}})） | 「智能调度」三档：快速 0.15x、均衡 0.50x、极致 1.00x；另有标「夜间折扣」的模型 |
| 产品笔记 12-01（[产品笔记：Step 5 上线实测]({{< relref "/docs/workbuddy/sources/community/2026-12-01-chanpinbiji-step5-hands-on" >}})） | Step 5 为 0.33x |
| 什么值得买 12-07 文章截图（[一天烧掉70块]({{< relref "/docs/workbuddy/sources/community/2026-12-07-smzdm-billing-points-analysis" >}})，截图时间未注明） | Hy4、Hy3「限时免费」0.00x；DeepSeek-V4.1-Flash「夜间折扣」0.11x；GLM-5.3「订阅优先」0.69x；GLM-5.3-Flash 0.08x；GLM-5.3-FlashX 0.19x；GLM-5.2「夜间折扣」0.78x；Space-Bunny、MiniMax-M3.1-Flash 0.08x |

什么值得买作者称，同一段话换一个模型跑，扣的积分「可能差几倍甚至十几倍」；评论区有用户称用 GLM-5.4「几分钟 900 多积分」、用 Kimi K3 一晚上 2,500 积分（[一天烧掉70块]({{< relref "/docs/workbuddy/sources/community/2026-12-07-smzdm-billing-points-analysis" >}})，用户晒单，无任务细节）。截图中旗舰档的倍率（如 Kimi-K3.1-Pro、GLM-5.4）没有出现。详见[开放与价格]({{< relref "/docs/workbuddy/analysis/access-pricing" >}})。

国际版积分页同样把消耗归因于模型 Token 定价（高级模型同样 Token 消耗更多积分）、任务复杂度和上下文长度（[国际版积分规则]({{< relref "/docs/workbuddy/sources/official/2026-12-11-intl-about-credits" >}})）。

## 新模型上线与国际版

模型页列表之外，媒体与实测资料记录了两次上新：

- **DeepSeek-V4.1 Flash**：9 月 10 日上线，同时开启两周 5 折积分体验，后延长到 11 月 5 日；恢复原价时未及时公告，腾讯致歉并返还一半消耗（[IT之家：致歉与返还]({{< relref "/docs/workbuddy/sources/media/2026-11-09-workbuddy-apology-discount-refund" >}})，详见[开放与价格]({{< relref "/docs/workbuddy/analysis/access-pricing" >}})）。11-10 版模型页的列表里是 Deepseek-V4-Flash、Deepseek-V4-Pro，没有 V4.1 的写法；12-08 版换成 Deepseek-V4.1-Flash，简介写「已更新至 V4.1-Flash-1017 最新版」，Deepseek-V4-Flash 从表中删去（[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})）。国际版另据多家转述官方 X 帖的来源，12 月 1 日至 14 日对它限免、调用不扣积分，上一轮免费窗口 10 月 31 日结束（[DeepSeek 限免两周]({{< relref "/docs/workbuddy/sources/community/2026-11-30-workbuddy-deepseek-v41-flash-free" >}})，原帖未取得）。
- **Gemini 4 Carbon（国际版）**：据 IT之家转述官方公告，国际版 11 月 15 日上线谷歌 Gemini 4 Carbon，仅对 Pro 计划用户开放，平台内的调用额度与限制未公布；谷歌称该模型面向长周期智能体工作流，输入输出合计上下文最高 100 万 Token（[IT之家：国际版 Gemini 4 Carbon]({{< relref "/docs/workbuddy/sources/media/2026-11-16-workbuddy-international-gemini-4-carbon" >}})）。12-11 的国际版定价页把模型范围写进了档位：Free 为「Selected models only」，GPT/Gemini/Grok 系列不可用；Pro、Pro+、Ultra 可用全部模型（含 GPT/Gemini/Grok 系列），Ultra 另可抢先用新模型（[国际版四档定价]({{< relref "/docs/workbuddy/sources/official/2026-12-11-intl-pricing-details" >}})）。国际版具体有哪些模型，资料仍没有列表。

沃垠AI 11 月的横评中，WorkBuddy 写小说用的是「Hy4正式版」，其余任务选 DeepSeek V4.1 flash、GLM-5.3、K3.1 Pro（[沃垠AI横评豆包工作]({{< relref "/docs/industry/sources/community/2026-11-18-woyinai-workbuddy-vs-doubao" >}})），说明 11 月中旬国内版已有 Hy4 正式版和 Kimi K3.1 Pro，晚于模型页 11-10 版的列表；这两个模型在 12-08 版模型页中出现（[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})）。掘金 12-05 的对照实测也在 WorkBuddy 与豆包工作中调用同一批模型（DeepSeek V4.1 Flash、GLM 5.3、Kimi K3.1 Pro），说明这些第三方模型同时在竞品中可用（[豆包工作对 WorkBuddy]({{< relref "/docs/industry/sources/community/2026-12-05-doubao-work-vs-workbuddy-cost" >}})）。

模型与产出质量的关系：光锥智能认为 WorkBuddy 的 PPT 不如 Trae Work、Kimi Work 好看，「也和选择的内置模型有关系」（[光锥实测]({{< relref "/docs/workbuddy/sources/media/2026-08-07-guangzhui-hands-on" >}})）；横评中 WorkBuddy 做海报没有调用图像模型，而是写网页再截图（[沃垠AI横评豆包工作]({{< relref "/docs/industry/sources/community/2026-11-18-woyinai-workbuddy-vs-doubao" >}})）。

## 混元 Hy4 flash 与阶跃 Step 5

- **Hy4 flash**：据 IT之家 11-30 转述官方公告，Hy4 flash 是具备视觉理解能力的大语言模型，接入 WorkBuddy 两周以来累计完成超 4.8 亿个用户任务，单日 Token 调用量较上线首日增长约 5 成，峰值每秒处理超 16 亿 Token；限免延期到 12 月 31 日，每日免费额度「合理分配」，订阅用户额度更高，超出后可用积分继续，资源繁忙时排队；生成图片、视频时切换到相应多模态模型，按正常规则扣积分（[IT之家：Hy4 flash 限免延期]({{< relref "/docs/workbuddy/sources/media/2026-11-30-ithome-hy4-flash-free-extension" >}})）。
- **Hy4 flash 的接入日期**：天工开智 11-24 写道「11月16日Hy4 Flash上线，官方口径是平均任务时间缩短七成」，仍限时免费（[天工开智实测]({{< relref "/docs/workbuddy/sources/media/2026-11-24-tiangongkaizhi-workbuddy-hands-on" >}})，作者转述），与 IT之家 11-30「接入两周」的说法吻合（[IT之家：Hy4 flash 限免延期]({{< relref "/docs/workbuddy/sources/media/2026-11-30-ithome-hy4-flash-free-extension" >}})）。12-08 版模型页把 Hy4 flash 写成「更轻量、更高效的日常主力模型」（[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})）。鱼皮 12-04 用它跑完六个场景共花 1.46 积分，称写 Word、整理 Excel、做 PPT、写前端小工具都稳，但写文档「AI 味儿」明显（[国产版 Codex 保姆级教程]({{< relref "/docs/workbuddy/sources/community/2026-12-04-yupi-workbuddy-hands-on" >}})）。
- **Step 5**：产品笔记称阶跃星辰 12 月 1 日发布 Step 5 当天，WorkBuddy 就已接入，页面写明 0.33 倍倍率、最大上下文 1M、思考强度 5 级；三轮实测中，24 节气光影历单文件网页用了 20 多分钟、80 多积分，8 页汇报 PPT 几分钟，作者建议复杂、设计、3D 任务选 Step 5，限免场景用 Hy4 flash（[产品笔记：Step 5 上线实测]({{< relref "/docs/workbuddy/sources/community/2026-12-01-chanpinbiji-step5-hands-on" >}})）。同文开头说新模型「限免 2 周」，后文又说 Step 5「不限免」，前后矛盾。爱AI的大刘同日称 Step 5 就是此前流传的匿名模型 HungerG，并用四个办公场景实测：台账清洗加 Excel、Word、PPT 一套交付，约 1200 字请示公文（与 DeepSeek V4.1 Flash、Claude Opus 5.5 同题，作者评「Claude Opus 约等于稍稍大于 Step 5 大于 Deepseek V4.1 Flash」），单文件 HTML 经营看板，英伟达估值研判（与 Kimi K3.1 Pro 对照）；作者没有记录耗时与积分，评分全凭主观（[Step 5 上线实测]({{< relref "/docs/workbuddy/sources/community/2026-12-01-daliu-step5-hands-on" >}})）。

电脑操控与模型的关系：三哥认为电脑操控在 Hy4 发布后上线，是因为 Hy4 首次支持电脑操作（[产品笔记：电脑操控跨应用实测]({{< relref "/docs/workbuddy/sources/community/2026-11-21-workbuddy-computer-control-woshipm" >}})）；cxuanAI 称电脑操控的每一步由内置视觉顾问看截图给出动作（[cxuanAI：电脑操控打通微信]({{< relref "/docs/workbuddy/sources/community/2026-11-30-cxuanai-computer-use-wechat" >}})）。两者都是作者的推断或解读，官方没有说明电脑操控用哪个模型。

模型选择相关的修复：5.12.2（11-30）修复网络异常导致可选模型丢失，临时回退的模型不再覆盖用户原先选的模型（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。

## 自定义模型与本地模型

接入方式有三种（[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})，12-08 版未变）：提供商接入（腾讯云 Token Plan 的四类套餐，以及腾讯云、智谱、Kimi 的 Coding Plan）、本地 Ollama（默认端口 11434）、自定义 URL。缺接口地址或 API Key 的自定义模型在选择器中置灰，强行发出请求时报错误码 4100，本地 Ollama 不需要 API Key；模型服务使用非标准路径时可开启「自定义协议」开关，跳过路径校验与自动补全（[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})）。Token Plan 是腾讯云「专为 AI 编程和 WorkBuddy 场景打造」的订阅（[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})）。

自定义模型的配置（含 API Key）只保存在本地 `workbuddy/models.json`，不上传云端；WorkBuddy 只做通信转发，费用由用户向第三方支付（[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})）。同页的提示框又写作 `~/.codebuddy/models.json`，路径口径不一致。本地模型的适用场景是数据不出本机、零成本试用、离线可用（[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})）。5.8.0 起，使用非官方中转域名时会提示数据安全风险（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。

企业版中，管理员在后台禁用的模型在客户端隐藏或置灰（[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})）。汤道生称企业可以自主选择模型、Agent 和即时通讯工具（[全天候科技]({{< relref "/docs/workbuddy/sources/media/2026-10-30-quantianhoukeji-buddy-one-integration" >}})）。据数智奔流转述官方直播，企业微信的企业控制台可以统一配置混元、DeepSeek 等模型（[数智奔流企业微信实测]({{< relref "/docs/workbuddy/sources/community/2026-10-19-shuzhibenliu-wecom-hands-on" >}})）。

## 繁忙度、排队与下线切换

5.8.0（10-09）起模型选择器显示繁忙度：空闲、轻微拥堵、极度拥堵、不可用；「繁忙程度仅供参考，不阻止你选择该模型」（[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})、[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。数智奔流的定时任务因「当前模型队列已满」失败，作者切换到标「轻微拥堵」「空闲」的模型也没有改善，称算力排队是早期体验的门槛，原因用户并不清楚（[数智奔流企业微信实测]({{< relref "/docs/workbuddy/sources/community/2026-10-19-shuzhibenliu-wecom-hands-on" >}})）。天工开智 11-24 转述网友截图称，Hy4 限免期间非高峰排在 100 名开外、高峰排到 1000 多名，一个任务等了两小时；排队时系统提示升级会员走快速通道，但有月卡用户高峰期照样排队（[天工开智实测]({{< relref "/docs/workbuddy/sources/media/2026-11-24-tiangongkaizhi-workbuddy-hands-on" >}})）。

模型下线时（2026-11-10 新增说明）：优先切到同系列新模型（如 Kimi-K3 下线后切 Kimi 系列），没有则用系统默认；思考强度与上下文窗口不沿用；本地自定义模型不会被自动替换（[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})）。定时任务的切换规则见[持续执行]({{< relref "/docs/workbuddy/analysis/continuous-execution" >}})。

## 多模态生成

日志显示 WorkBuddy 也承担图片、视频、3D 生成：4.21.0 起生成的视频和图片自动加水印；5.4.0 加入 3D 模型生成；5.5.5 的「创意设计」覆盖图片、视频生成和品牌设计；5.5.3 起 Kling V3 视频支持 720P、1080P（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。资料没有说明这些生成能力分别用哪家模型，除 Kling 外均未写明。

## 资料缺口

- Auto 调度的路由规则；三档模式各对应哪些模型。
- 混元 Hy3、Hy4 是否针对智能体任务做过专门训练（数智奔流转述财新称混元 Hy3 「重点强化 Agent 能力」，但没有说明与 WorkBuddy 的关系）。
- 各模型倍率的官方出处（目前只有社区截图）与「订阅优先」「夜间折扣」标签的规则；国际版的具体模型列表（12-11 定价页只写了各档的模型范围）。
- ~~DeepSeek-V4.1 Flash 与模型页 Deepseek-V4-Flash 的关系~~（12-08 版模型页已改为 Deepseek-V4.1-Flash，V4-Flash 删去）。
- Hy4 flash 的每日免费额度（接入日期天工开智转述为 11-16）；电脑操控所用的模型。
- 匿名模型 Space-Bunny 的来源；客户端列表与帮助页不同步（截图里仍有 Hy3、GLM-5.3-FlashX）的原因。
- 排队的原因与各档套餐的排队优先级（目前只有「升级会员走快速通道」的界面提示与网友截图，[天工开智实测]({{< relref "/docs/workbuddy/sources/media/2026-11-24-tiangongkaizhi-workbuddy-hands-on" >}})）。

## 主要资料

- 官方：[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})（12-08 版模型表、三档、辅助任务模型、自定义与本地模型、繁忙度、下线切换）、[帮助：价格]({{< relref "/docs/workbuddy/sources/official/2026-09-24-help-pricing" >}})（套餐与模型调度）、[帮助：积分]({{< relref "/docs/workbuddy/sources/official/2026-10-09-help-credits" >}})（积分与模型单价的关系）、[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})（模型相关的功能演变）、[国际版四档定价]({{< relref "/docs/workbuddy/sources/official/2026-12-11-intl-pricing-details" >}})（国际版各档模型范围）、[国际版积分规则]({{< relref "/docs/workbuddy/sources/official/2026-12-11-intl-about-credits" >}})（国际版积分消耗因素）
- 媒体：[IT之家：Hy4 flash 限免延期]({{< relref "/docs/workbuddy/sources/media/2026-11-30-ithome-hy4-flash-free-extension" >}})（Hy4 flash 限免延期与用量）、[IT之家：致歉与返还]({{< relref "/docs/workbuddy/sources/media/2026-11-09-workbuddy-apology-discount-refund" >}})（DeepSeek-V4.1 Flash 折扣）、[IT之家：国际版 Gemini 4 Carbon]({{< relref "/docs/workbuddy/sources/media/2026-11-16-workbuddy-international-gemini-4-carbon" >}})（国际版 Gemini 4 Carbon）、[全天候科技]({{< relref "/docs/workbuddy/sources/media/2026-10-30-quantianhoukeji-buddy-one-integration" >}})（企业自选模型）、[光锥实测]({{< relref "/docs/workbuddy/sources/media/2026-08-07-guangzhui-hands-on" >}})（PPT 与模型）、[天工开智实测]({{< relref "/docs/workbuddy/sources/media/2026-11-24-tiangongkaizhi-workbuddy-hands-on" >}})（Hy4 Flash 上线日期、客户端所见模型）
- 社区：[沃垠AI横评豆包工作]({{< relref "/docs/industry/sources/community/2026-11-18-woyinai-workbuddy-vs-doubao" >}})（横评所用模型）、[产品笔记：Step 5 上线实测]({{< relref "/docs/workbuddy/sources/community/2026-12-01-chanpinbiji-step5-hands-on" >}})（Step 5 实测）、[Step 5 上线实测]({{< relref "/docs/workbuddy/sources/community/2026-12-01-daliu-step5-hands-on" >}})（Step 5 四场景实测）、[产品笔记：电脑操控跨应用实测]({{< relref "/docs/workbuddy/sources/community/2026-11-21-workbuddy-computer-control-woshipm" >}})、[cxuanAI：电脑操控打通微信]({{< relref "/docs/workbuddy/sources/community/2026-11-30-cxuanai-computer-use-wechat" >}})（电脑操控与模型）、[数智奔流企业微信实测]({{< relref "/docs/workbuddy/sources/community/2026-10-19-shuzhibenliu-wecom-hands-on" >}})（排队实测、企业控制台的模型配置）、[一天烧掉70块]({{< relref "/docs/workbuddy/sources/community/2026-12-07-smzdm-billing-points-analysis" >}})（模型倍率截图）、[国产版 Codex 保姆级教程]({{< relref "/docs/workbuddy/sources/community/2026-12-04-yupi-workbuddy-hands-on" >}})（智能调度倍率、Hy4 flash 实测）、[临时对话与辅助模型]({{< relref "/docs/workbuddy/sources/community/2026-12-10-workbuddy-temporary-chat" >}})（临时对话与辅助任务模型）、[DeepSeek 限免两周]({{< relref "/docs/workbuddy/sources/community/2026-11-30-workbuddy-deepseek-v41-flash-free" >}})（国际版 DeepSeek 限免）、[豆包工作对 WorkBuddy]({{< relref "/docs/industry/sources/community/2026-12-05-doubao-work-vs-workbuddy-cost" >}})（同模型跨产品对照）
