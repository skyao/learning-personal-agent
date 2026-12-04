---
title: "WorkBuddy：模型"
linkTitle: "模型"
weight: 70
analyzedAt: 2026-12-04
sourcesUntil: 2026-12-04
description: >
  WorkBuddy 不绑定单一模型：内置混元、GLM、MiniMax、Kimi、DeepSeek 多家模型，按快速、均衡、极致三档供用户选择，也可以接自定义 API 或本地 Ollama。国际版 11 月加入 Gemini 4 Carbon（仅 Pro 计划）；国内 11 月中旬接入混元 Hy4 flash 并限免到 12-31，12-01 接入阶跃 Step 5。资料中没有为智能体专门训练模型的说法。
---

## 概要

- 多模型并列：截至 2026-11-10 的模型页列出 14 个内置模型，包括腾讯混元 Hy4 preview、Hy3，以及 GLM、MiniMax、Kimi、DeepSeek 系列；没有资料说明有为 WorkBuddy 专门训练或优化的模型。
- 用户自选：三档模式（快速、均衡、极致）加思考强度、上下文窗口档位，档位越高单轮积分越多；体验版为 Auto 调度，付费版全模型可选。
- 可以接自定义模型：腾讯云 Token Plan、腾讯云/智谱/Kimi 的 Coding Plan、本地 Ollama、自定义 URL；配置和 API Key 只存在本地。
- 算力紧张时有排队：选择器显示模型繁忙度（空闲到不可用四级），但不阻止选择；实测中标「空闲」的模型也排不上。
- 模型下线时自动切换到同系列新模型，本地自定义模型不受影响。
- 自家模型限免拉用量：据 IT之家转述官方公告，Hy4 flash 接入两周累计完成超 4.8 亿个用户任务，限免延长到 12 月 31 日。12-01 发布的阶跃 Step 5 当天接入，倍率 0.33x、上下文 1M。
- 新模型上线常配积分折扣：DeepSeek-V4.1 Flash 9-10 上线时 5 折，11-05 结束时未及时公告，事后致歉返还。国际版 11-15 上线 Gemini 4 Carbon，仅对 Pro 计划开放。

## 内置模型与三档模式

模型配置页（2026-11-10 版）列出的内置模型：Hy4 preview、Hy3、GLM-5.3、GLM-5.3-Flash、GLM-5.2、GLM-5.1、GLM-5v-Turbo、MiniMax-M3、MiniMax-m2.7、Kimi-K3、Kimi-K2.7-Code、Kimi-K2.6、Deepseek-V4-Flash、Deepseek-V4-Pro，其中 GLM-5.3 与 DeepSeek-V4 标注支持 1M 上下文（[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})）。4.5.0 正式版发布时就支持多模型切换（GLM、DeepSeek 等）（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。

用户选择的维度（[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})）：

- **三档模式**：快速（简单任务，响应最快、消耗最低）、均衡（绝大多数任务，不确定时选它）、极致（复杂任务，消耗更高但结果更稳定）。
- **思考强度与上下文窗口**：窗口分默认、适中、超长；页面提醒「更大的窗口不会让模型变聪明」，档位越高单轮积分越大，只对当前任务生效。
- **经济模式**：原「Max 模式」开关移到「设置 → 智能体」，个人版默认开启，自动压缩上下文以降低消耗。

套餐与模型的关系：体验版是「Auto 模型调度（限免全模型可选）」，标准版及以上「全模型可选」（[帮助：价格]({{< relref "/docs/workbuddy/sources/official/2026-09-24-help-pricing" >}})）。积分消耗取决于模型的 Token 定价和任务复杂度，高级模型单价更高（[帮助：积分]({{< relref "/docs/workbuddy/sources/official/2026-10-09-help-credits" >}})）。日志中还有夜间折扣展示（5.2.3、5.3.3）（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。

## 新模型上线与国际版

模型页列表之外，媒体与实测资料记录了两次上新：

- **DeepSeek-V4.1 Flash**：9 月 10 日上线，同时开启两周 5 折积分体验，后延长到 11 月 5 日；恢复原价时未及时公告，腾讯致歉并返还一半消耗（[IT之家：致歉与返还]({{< relref "/docs/workbuddy/sources/media/2026-11-09-workbuddy-apology-discount-refund" >}})，详见[开放与价格]({{< relref "/docs/workbuddy/analysis/access-pricing" >}})）。11-10 版模型页的列表里是 Deepseek-V4-Flash、Deepseek-V4-Pro，没有 V4.1 的写法（[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})），二者是否同一模型资料没有说明。
- **Gemini 4 Carbon（国际版）**：据 IT之家转述官方公告，国际版 11 月 15 日上线谷歌 Gemini 4 Carbon，仅对 Pro 计划用户开放，平台内的调用额度与限制未公布；谷歌称该模型面向长周期智能体工作流，输入输出合计上下文最高 100 万 Token（[IT之家：国际版 Gemini 4 Carbon]({{< relref "/docs/workbuddy/sources/media/2026-11-16-workbuddy-international-gemini-4-carbon" >}})）。这是资料中国际版与国内版模型列表不同的唯一例子。

沃垠AI 11 月的横评中，WorkBuddy 写小说用的是「Hy4正式版」，其余任务选 DeepSeek V4.1 flash、GLM-5.3、K3.1 Pro（[沃垠AI横评豆包工作]({{< relref "/docs/industry/sources/community/2026-11-18-woyinai-workbuddy-vs-doubao" >}})），说明 11 月中旬国内版已有 Hy4 正式版和 Kimi K3.1 Pro，晚于模型页 11-10 版的列表。

模型与产出质量的关系：光锥智能认为 WorkBuddy 的 PPT 不如 Trae Work、Kimi Work 好看，「也和选择的内置模型有关系」（[光锥实测]({{< relref "/docs/workbuddy/sources/media/2026-08-07-guangzhui-hands-on" >}})）；横评中 WorkBuddy 做海报没有调用图像模型，而是写网页再截图（[沃垠AI横评豆包工作]({{< relref "/docs/industry/sources/community/2026-11-18-woyinai-workbuddy-vs-doubao" >}})）。

## 混元 Hy4 flash 与阶跃 Step 5

- **Hy4 flash**：据 IT之家 11-30 转述官方公告，Hy4 flash 是具备视觉理解能力的大语言模型，接入 WorkBuddy 两周以来累计完成超 4.8 亿个用户任务，单日 Token 调用量较上线首日增长约 5 成，峰值每秒处理超 16 亿 Token；限免延期到 12 月 31 日，每日免费额度「合理分配」，订阅用户额度更高，超出后可用积分继续，资源繁忙时排队；生成图片、视频时切换到相应多模态模型，按正常规则扣积分（[IT之家：Hy4 flash 限免延期]({{< relref "/docs/workbuddy/sources/media/2026-11-30-ithome-hy4-flash-free-extension" >}})）。
- **Step 5**：产品笔记称阶跃星辰 12 月 1 日发布 Step 5 当天，WorkBuddy 就已接入，页面写明 0.33 倍倍率、最大上下文 1M、思考强度 5 级；三轮实测中，24 节气光影历单文件网页用了 20 多分钟、80 多积分，8 页汇报 PPT 几分钟，作者建议复杂、设计、3D 任务选 Step 5，限免场景用 Hy4 flash（[产品笔记：Step 5 上线实测]({{< relref "/docs/workbuddy/sources/community/2026-12-01-chanpinbiji-step5-hands-on" >}})）。同文开头说新模型「限免 2 周」，后文又说 Step 5「不限免」，前后矛盾。

电脑操控与模型的关系：三哥认为电脑操控在 Hy4 发布后上线，是因为 Hy4 首次支持电脑操作（[产品笔记：电脑操控跨应用实测]({{< relref "/docs/workbuddy/sources/community/2026-11-21-workbuddy-computer-control-woshipm" >}})）；cxuanAI 称电脑操控的每一步由内置视觉顾问看截图给出动作（[cxuanAI：电脑操控打通微信]({{< relref "/docs/workbuddy/sources/community/2026-11-30-cxuanai-computer-use-wechat" >}})）。两者都是作者的推断或解读，官方没有说明电脑操控用哪个模型。

模型选择相关的修复：5.12.2（11-30）修复网络异常导致可选模型丢失，临时回退的模型不再覆盖用户原先选的模型（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。

## 自定义模型与本地模型

接入方式有三种（[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})）：提供商接入（腾讯云 Token Plan 的四类套餐，以及腾讯云、智谱、Kimi 的 Coding Plan）、本地 Ollama（默认端口 11434）、自定义 URL。Token Plan 是腾讯云「专为 AI 编程和 WorkBuddy 场景打造」的订阅（[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})）。

自定义模型的配置（含 API Key）只保存在本地 `workbuddy/models.json`，不上传云端；WorkBuddy 只做通信转发，费用由用户向第三方支付（[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})）。同页的提示框又写作 `~/.codebuddy/models.json`，路径口径不一致。本地模型的适用场景是数据不出本机、零成本试用、离线可用（[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})）。5.8.0 起，使用非官方中转域名时会提示数据安全风险（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。

企业版中，管理员在后台禁用的模型在客户端隐藏或置灰（[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})）。汤道生称企业可以自主选择模型、Agent 和即时通讯工具（[全天候科技]({{< relref "/docs/workbuddy/sources/media/2026-10-30-quantianhoukeji-buddy-one-integration" >}})）。据数智奔流转述官方直播，企业微信的企业控制台可以统一配置混元、DeepSeek 等模型（[数智奔流企业微信实测]({{< relref "/docs/workbuddy/sources/community/2026-10-19-shuzhibenliu-wecom-hands-on" >}})）。

## 繁忙度、排队与下线切换

5.8.0（10-09）起模型选择器显示繁忙度：空闲、轻微拥堵、极度拥堵、不可用；「繁忙程度仅供参考，不阻止你选择该模型」（[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})、[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。数智奔流的定时任务因「当前模型队列已满」失败，作者切换到标「轻微拥堵」「空闲」的模型也没有改善，称算力排队是早期体验的门槛，原因用户并不清楚（[数智奔流企业微信实测]({{< relref "/docs/workbuddy/sources/community/2026-10-19-shuzhibenliu-wecom-hands-on" >}})）。

模型下线时（2026-11-10 新增说明）：优先切到同系列新模型（如 Kimi-K3 下线后切 Kimi 系列），没有则用系统默认；思考强度与上下文窗口不沿用；本地自定义模型不会被自动替换（[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})）。定时任务的切换规则见[持续执行]({{< relref "/docs/workbuddy/analysis/continuous-execution" >}})。

## 多模态生成

日志显示 WorkBuddy 也承担图片、视频、3D 生成：4.21.0 起生成的视频和图片自动加水印；5.4.0 加入 3D 模型生成；5.5.5 的「创意设计」覆盖图片、视频生成和品牌设计；5.5.3 起 Kling V3 视频支持 720P、1080P（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。资料没有说明这些生成能力分别用哪家模型，除 Kling 外均未写明。

## 资料缺口

- Auto 调度的路由规则；三档模式各对应哪些模型。
- 混元 Hy3、Hy4 是否针对智能体任务做过专门训练（数智奔流转述财新称混元 Hy3 「重点强化 Agent 能力」，但没有说明与 WorkBuddy 的关系）。
- 各模型的积分单价；国际版的模型列表与各计划的模型范围。
- DeepSeek-V4.1 Flash 与模型页 Deepseek-V4-Flash 的关系。
- Hy4 flash 的接入日期与每日免费额度；电脑操控所用的模型。
- 排队的原因与各档套餐的排队优先级。

## 主要资料

- 官方：[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})（模型列表、三档、自定义与本地模型、繁忙度、下线切换）、[帮助：价格]({{< relref "/docs/workbuddy/sources/official/2026-09-24-help-pricing" >}})（套餐与模型调度）、[帮助：积分]({{< relref "/docs/workbuddy/sources/official/2026-10-09-help-credits" >}})（积分与模型单价的关系）、[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})（模型相关的功能演变）
- 媒体：[IT之家：Hy4 flash 限免延期]({{< relref "/docs/workbuddy/sources/media/2026-11-30-ithome-hy4-flash-free-extension" >}})（Hy4 flash 限免延期与用量）、[IT之家：致歉与返还]({{< relref "/docs/workbuddy/sources/media/2026-11-09-workbuddy-apology-discount-refund" >}})（DeepSeek-V4.1 Flash 折扣）、[IT之家：国际版 Gemini 4 Carbon]({{< relref "/docs/workbuddy/sources/media/2026-11-16-workbuddy-international-gemini-4-carbon" >}})（国际版 Gemini 4 Carbon）、[全天候科技]({{< relref "/docs/workbuddy/sources/media/2026-10-30-quantianhoukeji-buddy-one-integration" >}})（企业自选模型）、[光锥实测]({{< relref "/docs/workbuddy/sources/media/2026-08-07-guangzhui-hands-on" >}})（PPT 与模型）
- 社区：[沃垠AI横评豆包工作]({{< relref "/docs/industry/sources/community/2026-11-18-woyinai-workbuddy-vs-doubao" >}})（横评所用模型）、[产品笔记：Step 5 上线实测]({{< relref "/docs/workbuddy/sources/community/2026-12-01-chanpinbiji-step5-hands-on" >}})（Step 5 实测）、[产品笔记：电脑操控跨应用实测]({{< relref "/docs/workbuddy/sources/community/2026-11-21-workbuddy-computer-control-woshipm" >}})、[cxuanAI：电脑操控打通微信]({{< relref "/docs/workbuddy/sources/community/2026-11-30-cxuanai-computer-use-wechat" >}})（电脑操控与模型）、[数智奔流企业微信实测]({{< relref "/docs/workbuddy/sources/community/2026-10-19-shuzhibenliu-wecom-hands-on" >}})（排队实测、企业控制台的模型配置）
