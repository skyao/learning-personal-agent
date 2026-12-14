---
title: "WorkBuddy 资料分析和总结"
linkTitle: "分析总结"
weight: 20
analyzedAt: 2026-12-14
sourcesUntil: 2026-12-13
description: >
  WorkBuddy 是腾讯 2026-03-04 正式发布的桌面 AI 工作台，在用户电脑上执行任务，可经微信、企业微信等即时通讯软件远程遥控；分析覆盖截至 2026-12-13 收集的 67 篇 WorkBuddy 资料和 10 篇涉及它的行业资料。
---

## 概要

- WorkBuddy 是 macOS、Windows 桌面客户端，任务在用户自己的电脑上执行；手机 App 和五种即时通讯「助理」（12-08 版帮助页删去微信客服号）只负责下指令和审批，电脑离线远程即中断。11 月起有了可选的「云电脑」（BETA）运行位置，但专家团、套件技能、部分连接器用不了，规格未公开；同月电脑操控公测：社区实测中它在后台截图、逐步点击，能操作微信、企业微信、Blender 等没有接口的桌面软件，但慢（一次 Mac 办公实测单项约 7 到 16 分钟、五个场景共 62.99 积分）；另有手机远程操控整台电脑的远程控制（Beta），10 月上线后曾无说明下线，据社区实测 5.13.0 灰度版回归并加了多屏与防窥。（[运行环境]({{< relref "/docs/workbuddy/analysis/runtime" >}})、[交互渠道]({{< relref "/docs/workbuddy/analysis/channels" >}})）
- 终端很多、执行只在电脑：桌面端有 Mac、Windows、国产 Linux、鸿蒙电脑，手机端有 iOS、Android、鸿蒙、微信小程序，另有网页版；据快科技转述官方数据，鸿蒙版累计下载 266 万次。12 月又经 Flyme AIOS 手机系统和雷鸟 iO 智能眼镜接入，都是合作方口径，接入深度不明。（[设备]({{< relref "/docs/workbuddy/analysis/devices" >}})）
- 第三方普遍据此把它归为「桌面端 Agent」或「Work Agent」，与有自己云端电脑的 Personal Agent 区分；《中国新闻周刊》则把它与 Muse、Dots、Claude Duet 并列为个人智能体。（[运行环境]({{< relref "/docs/workbuddy/analysis/runtime" >}})）
- 后台工作以定时任务为主，另有邮件、项目 Webhook、即时通讯消息三种触发；生命周期和失败重试设计较完整，但无人值守与默认审批相冲突。任务、分组和定时任务可以整体迁到另一台电脑，迁来的定时任务默认暂停，四篇迁移实测都成功；本地记忆的持续同步没有内置方案。（[持续执行]({{< relref "/docs/workbuddy/analysis/continuous-execution" >}})）
- 安全靠本机沙箱、分级审批、删除保护与自动备份；针对模型的审查与提示注入防护默认关闭。日志披露过沙箱逃逸和审批绕过的修复，没有外部安全事件。电脑操控另有禁止操作的应用列表，据社区解读还内置了禁止与确认分级，官方文档没有写。（[安全]({{< relref "/docs/workbuddy/analysis/security" >}})）
- 连接器以腾讯自家办公服务为主，外加自定义 MCP 和兼容 OpenClaw 生态的技能市场，11-23 起连接器、技能、专家统一为「插件」；10 月 14 日以机器人身份进入企业微信，聊天消息经企业微信助手「大圆」处理，发消息前须确认。（[连接器]({{< relref "/docs/workbuddy/analysis/connectors" >}})）
- 多模型并列，用户按三档自选：12-08 版模型页的内置模型表整体换了一批，共 16 个（混元 Hy4、GLM、MiniMax、Kimi、DeepSeek、阶跃 Step-5、小米 MiMo 与匿名的 Space-Bunny），新增「辅助任务模型」；算力紧张时排队；自家 Hy4 flash 限免到 12-31，官方称两周完成超 4.8 亿个任务；各模型积分倍率官方没有公开，社区截图显示从 0 到 0.78x 不等。（[模型]({{< relref "/docs/workbuddy/analysis/models" >}})、[实际效果与可靠性]({{< relref "/docs/workbuddy/analysis/reliability" >}})）
- 实测效果「及格」：汇总、整理、出图多能完成，数据遗漏、检索混入错误、PPT 与海报审美、定时任务排队是反复出现的问题；同模型横评中综合得分 142 比 170 落后于豆包工作；另一篇只比账单的三任务对照里，WorkBuddy 合计 12.39 元，豆包工作 3.79 元（作者立场偏向豆包工作）。12 月的实测多是单次演示，耗时与积分消耗依赖所选模型，社区有「一天 70 块」的抱怨。（[实际效果与可靠性]({{< relref "/docs/workbuddy/analysis/reliability" >}})、[开放与价格]({{< relref "/docs/workbuddy/analysis/access-pricing" >}})）
- 国内个人版按积分计费，体验版免费、付费 99/199/999 元每月三档，积分与 WorkBuddy Code 共享；10 月 29 日发布的 Buddy One 让积分在腾讯文档、ima、网盘间共享，VIP 连续包月 700 元，企业旗舰版 198 元/人/月（后两者据全天候科技）。规模数据都是媒体转述的腾讯口径：累计 90 亿次任务请求、企业版覆盖 500 强的 50%；据一篇社区文章转引腾讯 11-18 三季报与电话会，日活超 1000 万、近 7 天毛收入折算年化超 5 亿美元（含相当比例企业付费），资料库没有财报原文，现有三处转述数字一致。国际版截至 12-11 的定价页为 Free、Pro、Pro+、Ultra 四档，月订阅 10、25、100 美元，另有每日签到积分。第三方月活据转述的 QuestMobile 报告，10 月 WorkBuddy 3666.5 万，排在千问办公之后，口径变化是主因。（[开放与价格]({{< relref "/docs/workbuddy/analysis/access-pricing" >}})、[商业与规模]({{< relref "/docs/workbuddy/analysis/business" >}})）

## 定位

官方称 WorkBuddy 是「腾讯出品的全场景 AI 工作台」，口号是「你的办公好搭子」，与传统 AI 对话的区别在于能实际执行任务、自动操作本地文件、处理多步骤任务、交付可验收的成果（[帮助：简介]({{< relref "/docs/workbuddy/sources/official/2026-09-24-help-overview" >}})）。它与腾讯的编程助手 WorkBuddy Code 同属 Buddy AI 系列（12 月前的帮助页写作 CodeBuddy，见价格页的收录说明），共用账号积分（[帮助：价格]({{< relref "/docs/workbuddy/sources/official/2026-09-24-help-pricing" >}})），项目配置也与 WorkBuddy Code CLI 一致（[帮助：项目]({{< relref "/docs/workbuddy/sources/official/2026-10-13-help-project" >}})）。更新日志中的「Claw」术语、兼容 OpenClaw 生态的 Skill、QQ 机器人入口路径中的 `openclaw` 字样，显示它与 OpenClaw 路线的关联（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})、[帮助：助理接入指南]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant-guide" >}})）。

产品重心在 2026 年内从个人桌面助手向团队协作扩展：6 月加入 Teams 与项目，7 月加入企业智能体，10 月接入企业微信，11 月的 5.11.0 下线办公、开发、设计三个入口、统一首页（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。10 月 29 日腾讯发布 Buddy One，腾讯文档、网盘、ima 将调用 WorkBuddy 的 Agent 底座，汤道生称尚未给 WorkBuddy 团队定收入目标（[全天候科技]({{< relref "/docs/workbuddy/sources/media/2026-10-30-quantianhoukeji-buddy-one-integration" >}})）。WorkBuddy 因此不只是一个独立产品，也是腾讯办公产品共用的执行层。

11 月的云电脑、电脑操控、分组与跨设备迁移都是在原有形态上叠加：任务仍以「这台电脑」为主，云电脑标 BETA、能力少于本机，定价仍是积分订阅，面向对象仍是个人与企业并行（[帮助：云电脑]({{< relref "/docs/workbuddy/sources/official/2026-11-23-help-cloud-computer" >}})、[IT之家：电脑操控公测]({{< relref "/docs/workbuddy/sources/media/2026-11-20-workbuddy-computer-use-public-beta" >}})）。

第三方对它的归类不一致：

| 资料 | 归类 | 理由 |
| --- | --- | --- |
| [黑咖啡全景解读]({{< relref "/docs/industry/sources/community/2026-11-01-heikafei-personal-agent-panorama" >}}) | Work Agent | 「对事情负责」，与 Codex 并列；Personal Agent 对「这个人」负责 |
| [程序员鱼皮]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}}) | 桌面端 Agent | 「用你的电脑干活的实习生」，干完一单就结束 |
| [易论AI 对谈]({{< relref "/docs/industry/sources/community/2026-11-03-yilun-ai-personal-agent-overhyped" >}}) | 不是 AI 助理 | 不会主动做事、没有自己的电脑 |
| [阿言er 长文]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}}) | 中国办公生态入口 | 与千问办公并列，区别于海外从团队、生活、对话上下文切入的产品 |
| [中国新闻周刊]({{< relref "/docs/industry/sources/media/2026-11-08-china-newsweek-personal-agents" >}}) | 个人智能体 | 与 Muse、Dots、Claude Duet、Copilot 并列 |
| [千问办公产品分析]({{< relref "/docs/industry/sources/community/2026-12-10-qwenwork-organizational-path" >}}) | 桌面完成度与可管理性 | 从个人桌面出发，靠任务编排、本地操作与企业微信关系链接续；千问办公比组织流程与云端长任务，豆包工作比知识资产与创意 |
| [腾讯字节阿里争个人智能体]({{< relref "/docs/industry/sources/media/2026-12-05-techstar-office-agent-personal-agent" >}}) | 办公 Agent | 腾讯个人智能体走微信小微、元宝「小元」，办公线用 WorkBuddy；三家大厂「同时重注两边」 |
| [品玩]({{< relref "/docs/workbuddy/sources/media/2026-08-14-pingwest-beyond-office" >}}) | AI 原生的 Office | 以资料库为底座，文件与上下文可以沉淀复用 |
| [沃垠AI横评豆包工作]({{< relref "/docs/industry/sources/community/2026-11-18-woyinai-workbuddy-vs-doubao" >}}) | 与豆包工作同类 | 以字节的豆包工作为直接对手做同模型横评 |

推断：按本笔记跟踪的 Personal Agent 定义，WorkBuddy 的核心差异在运行环境：它主要让用户自己的电脑充当执行环境，用即时通讯软件和远程控制弥补「人不在电脑前」的问题。它在记忆、定时任务、邮箱身份上的设计已接近 Personal Agent；11 月的云电脑开始提供不依赖本机的运行位置，但仍是 BETA、能力受限，「主要任务要电脑在线」的前提截至 2026-11-23 没有改变。

## 时间线

| 日期 | 事件 | 资料 |
| --- | --- | --- |
| 2026-03-04 | 4.5.0 正式发布：macOS、Windows 双平台，多模型切换、工作空间、Skill、文件读写与终端命令 | [更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}}) |
| 2026-03-19 | 4.6.0：专家中心、MCP 集成面板、插件市场、企业微信/钉钉/飞书/QQ 机器人、自动化定时任务 | [更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}}) |
| 2026-03-22 | 4.6.4：微信 ClawBot，可在微信直接对话 | [更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}}) |
| 2026-03-25 至 03-30 | 4.7.x：自定义模型、MEMORY.md、QQ 邮箱连接器、MCP OAuth、Skill 安装前安全扫描 | [更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}}) |
| 2026-04-28 | 4.21.0：腾讯文档资料库、生成内容自动加水印、连接器 DNS Rebinding 防护 | [更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}}) |
| 2026-06-03 | 5.0.0：Teams 团队协作、项目计划看板、锁屏远程、助理面板 | [更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}}) |
| 2026-06-13、06-14 | 5.1.0、5.1.1：Token Plan、企业自建 Skill/插件市场、微信支付内置插件；修复沙箱逃逸攻击链 | [更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}}) |
| 2026-06-26 | 鸿蒙版上线；7 月上架鸿蒙电脑应用市场，覆盖鸿蒙手机、平板、PC（据快科技转述官方数据） | [WorkBuddy 鸿蒙年度应用]({{< relref "/docs/workbuddy/sources/media/2026-12-09-workbuddy-harmonyos-annual-app" >}}) |
| 2026-07-01 | 国内个人版改为体验、标准、高级、旗舰四档 | [帮助：价格]({{< relref "/docs/workbuddy/sources/official/2026-09-24-help-pricing" >}}) |
| 2026-07-21 | 5.3.3：企业智能体、本地长期记忆展示与编辑、安全中心文件自动备份 | [更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}}) |
| 2026-08-04 | 上线「个人工作台」，内置首批 17 个模板 | [光锥实测]({{< relref "/docs/workbuddy/sources/media/2026-08-07-guangzhui-hands-on" >}}) |
| 2026-08-20 | 5.4.0：Worktree 任务、3D 模型生成、每月多日期定时 | [更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}}) |
| 2026-09-08 | 5.5.4：「自动化」改名「定时任务」；锁屏运行三种模式 | [更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}}) |
| 2026-09-10 | DeepSeek-V4.1 Flash 上线，5 折积分体验（后延至 11-05） | [IT之家：致歉与返还]({{< relref "/docs/workbuddy/sources/media/2026-11-09-workbuddy-apology-discount-refund" >}}) |
| 2026-10-03、10-04 | 5.7.5、5.7.6：定时任务汇总页；海外版 Outlook、Gmail 连接器 | [更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}}) |
| 2026-10-14 | 与企业微信打通，以机器人身份进入企业微信通讯录；10-15 联合直播 | [数智奔流企业微信实测]({{< relref "/docs/workbuddy/sources/community/2026-10-19-shuzhibenliu-wecom-hands-on" >}})、[智东西企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-zhidx-wecom-hands-on" >}}) |
| 2026-10-22 | 5.9.1：Buddy One 会员购买、云端记忆、跨电脑导入任务 | [更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}}) |
| 2026-10-27 前后 | 手机远程控制电脑的插件（WorkBuddy Remote，Beta） | [产品笔记：远程控制]({{< relref "/docs/workbuddy/sources/community/2026-10-27-chanpinbiji-remote-control" >}}) |
| 2026-10-29 | 腾讯全球数字生态大会发布 Buddy One：会议、文档、ima、网盘账号与积分打通；宣布将全面开放产品架构 | [全天候科技]({{< relref "/docs/workbuddy/sources/media/2026-10-30-quantianhoukeji-buddy-one-integration" >}}) |
| 2026-11-03 | 5.11.0（灰度中）：首页改版、下线办公/开发/设计入口、定时任务全面升级 | [更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}}) |
| 2026-11-09、11-10 | 帮助页更新：HTTP 类 MCP 受域名规则管控；模型下线后自动切换 | [帮助：权限与沙箱]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-permission-modes" >}})、[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}}) |
| 2026-11-05 至 11-08 | DeepSeek-V4.1 Flash 恢复原价未及时公告，事后致歉并返还一半消耗 | [IT之家：致歉与返还]({{< relref "/docs/workbuddy/sources/media/2026-11-09-workbuddy-apology-discount-refund" >}}) |
| 2026-11-10 | 5.11.2：侧栏「置顶、最近、分组」分区，桌面端与移动端侧栏实时同步 | [更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}}) |
| 2026-11 中旬 | 混元 Hy4 flash 接入并限免（11-30 称已两周） | [IT之家：Hy4 flash 限免延期]({{< relref "/docs/workbuddy/sources/media/2026-11-30-ithome-hy4-flash-free-extension" >}}) |
| 2026-11-15 | 5.11.3；社区实测称自此版起可按分组关联最多 16 个文件夹、跨设备迁移含分组与定时任务 | [更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})、[分组与跨设备迁移实测]({{< relref "/docs/workbuddy/sources/community/2026-11-21-workbuddy-grouping-cross-device-migration" >}}) |
| 2026-11-15 | 国际版上线 Gemini 4 Carbon，仅 Pro 计划 | [IT之家：国际版 Gemini 4 Carbon]({{< relref "/docs/workbuddy/sources/media/2026-11-16-workbuddy-international-gemini-4-carbon" >}}) |
| 2026-11-18 | 据社区文章转引腾讯三季报与业绩电话会：日活超 1000 万，三季度收入达上季度 5 倍以上 | [具体深刻：PA 是怎样的生意]({{< relref "/docs/industry/sources/community/2026-12-04-personal-agent-business-depth" >}}) |
| 2026-11-20 | 电脑操控公测，macOS 与 Windows，需 5.11.0 及以上 | [IT之家：电脑操控公测]({{< relref "/docs/workbuddy/sources/media/2026-11-20-workbuddy-computer-use-public-beta" >}}) |
| 2026-11-23 | 5.12.0：插件市场，连接器、技能、专家统一为「插件」 | [更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}}) |
| 2026-11-23 | 云电脑（BETA）帮助页：任务可选在云端运行 | [帮助：云电脑]({{< relref "/docs/workbuddy/sources/official/2026-11-23-help-cloud-computer" >}}) |
| 2026-11-30 | Hy4 flash 限免延期到 12-31；5.12.2（15 项修复） | [IT之家：Hy4 flash 限免延期]({{< relref "/docs/workbuddy/sources/media/2026-11-30-ithome-hy4-flash-free-extension" >}})、[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}}) |
| 2026-12-01 | 阶跃 Step 5 发布当天接入，倍率 0.33x | [产品笔记：Step 5 上线实测]({{< relref "/docs/workbuddy/sources/community/2026-12-01-chanpinbiji-step5-hands-on" >}}) |
| 2026-12-01 至 12-14 | 国际版 DeepSeek V4.1 Flash 限免（官方 X 帖，据转述） | [DeepSeek 限免两周]({{< relref "/docs/workbuddy/sources/community/2026-11-30-workbuddy-deepseek-v41-flash-free" >}}) |
| 2026-12-02 | AI4S 科研开放生态：磐石 ScienceOra、知网、万方、维普等一批科研 Buddy 应用上线 | [WorkBuddy 科研国家队]({{< relref "/docs/workbuddy/sources/media/2026-12-02-xinlangcaijing-workbuddy-ai4s" >}}) |
| 2026-12-03 | ECARX 宣布 Flyme AIOS OTA，手机助手「工作模式」接入 WorkBuddy、QwenWork、DuMate，12 月初起全国推送 | [Flyme AIOS 接入 WorkBuddy]({{< relref "/docs/workbuddy/sources/community/2026-12-03-ecarx-flyme-aios-workbuddy" >}}) |
| 2026-12-04 | 5.12.3（更新日志 13 项均为修复；社区实测称该版新增「截图提问」） | [更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})、[截图提问实测]({{< relref "/docs/workbuddy/sources/community/2026-12-09-workbuddy-screenshot-question" >}}) |
| 2026-12-08 | 助理、助理接入指南、模型配置三页帮助更新：删去微信客服号，移动端 App 列为推荐的远程方式，内置模型表换新；同日宣布接入苹果 Keynote、Pages、Numbers（Mac） | [帮助：助理]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant" >}})、[帮助：助理接入指南]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant-guide" >}})、[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})、[WorkBuddy 接入苹果三件套]({{< relref "/docs/workbuddy/sources/media/2026-12-08-ithome-workbuddy-apple-iwork" >}}) |
| 2026-12-09 | 5.13.0（灰度中）：临时对话、连接器推荐、移动端登录与远程连接独立开关、高级用量策略、云端任务选分组；远程控制以 Beta 回归（据社区实测）；获 HarmonyOS 年度先锋榜「年度手机应用」 | [更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})、[WorkBuddy 远程控制回归]({{< relref "/docs/workbuddy/sources/community/2026-12-11-workbuddy-remote-control-returns" >}})、[WorkBuddy 鸿蒙年度应用]({{< relref "/docs/workbuddy/sources/media/2026-12-09-workbuddy-harmonyos-annual-app" >}}) |
| 2026-12-10 | 5.13.1（灰度中，8 项修复，含关闭锁屏运行后定时任务仍在锁屏执行） | [更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}}) |
| 2026-12-11 | 国际版定价页（12-11 取文）为 Free、Pro、Pro+、Ultra 四档，新增每日签到积分；雷鸟 iO 智能眼镜发布会称已接入 WorkBuddy | [国际版四档定价]({{< relref "/docs/workbuddy/sources/official/2026-12-11-intl-pricing-details" >}})、[国际版签到积分]({{< relref "/docs/workbuddy/sources/official/2026-12-11-intl-check-in-credits" >}})、[WorkBuddy 接入雷鸟iO]({{< relref "/docs/workbuddy/sources/media/2026-12-11-rayneo-io-workbuddy" >}}) |
| 2026-12-13 | 教师认证奖励从 1000 积分升至 2000 积分（9 月推出），活动计划持续到 2027-03-31，首次领取限量 100 万份 | [IT之家：教师认证奖励升级]({{< relref "/docs/workbuddy/sources/media/2026-12-13-ithome-teacher-credits" >}}) |

## 整体架构

用户在桌面客户端里新建任务，选「这台电脑」或「云电脑」（BETA）作为运行位置；在本机时选一个工作空间目录，WorkBuddy 在本机沙箱中读写文件、执行命令、调用连接器和技能，11 月起还可以经电脑操控直接操作其他软件的界面（[运行环境]({{< relref "/docs/workbuddy/analysis/runtime" >}})）。人不在电脑前时，可以用移动端 App 或在微信、企业微信、QQ、飞书、钉钉中绑定的助理发指令，执行仍在电脑上，结果和审批请求回到手机；WorkBuddy 还有自己的邮箱，邮件到达即可触发任务（[交互渠道]({{< relref "/docs/workbuddy/analysis/channels" >}})）。

上下文来自每晚整理的个人记忆、工作空间与项目的记忆文件和资料库，以及连接器接入的腾讯文档、QQ 邮箱等服务（[记忆与上下文]({{< relref "/docs/workbuddy/analysis/memory" >}})、[连接器]({{< relref "/docs/workbuddy/analysis/connectors" >}})）。定时任务按时间自动发起，本地任务需要电脑在线，云端任务在云端沙箱运行但碰不到本机文件（[持续执行]({{< relref "/docs/workbuddy/analysis/continuous-execution" >}})）。

高风险操作在默认权限下逐项确认，可以在聊天中回复批准；完全访问权限一键放开全部确认（[安全]({{< relref "/docs/workbuddy/analysis/security" >}})）。模型按快速、均衡、极致三档选择，按积分计费，积分与 WorkBuddy Code、Buddy One 下的腾讯办公产品共享（[模型]({{< relref "/docs/workbuddy/analysis/models" >}})、[开放与价格]({{< relref "/docs/workbuddy/analysis/access-pricing" >}})）。

## 主题分析

| 主题 | 要点 |
| --- | --- |
| [运行环境]({{< relref "/docs/workbuddy/analysis/runtime" >}}) | 本机执行为主，手机和即时通讯只遥控；电脑离线即中断；云电脑（BETA）可选但能力少于本机、规格未公开；电脑操控 11-20 公测，社区实测显示它以技能形式逐步截图操作，可在后台运行 |
| [记忆与上下文]({{< relref "/docs/workbuddy/analysis/memory" >}}) | 每晚从会话提取个人记忆，可查看、编辑、关闭、导入；加上工作空间与项目的记忆文件和资料库；本地与云端记忆的关系不明；5.11.3 分组关联多个文件夹并共用工作记忆；迁移带得走任务与分组记忆，带不走 MCP、专家、全局记忆；Buddy One 跨产品检索已授权内容 |
| [持续执行]({{< relref "/docs/workbuddy/analysis/continuous-execution" >}}) | 定时任务分本地、项目、云端三种，另有邮件、Webhook、即时通讯触发；失败重试与模型切换设计细致；无人值守与审批冲突；定时任务可迁到另一台电脑（默认关闭）；电脑操控可在后台巡检桌面软件；视频工作流、ERP 方案等长任务实测跑通 |
| [连接器]({{< relref "/docs/workbuddy/analysis/connectors" >}}) | 腾讯办公服务为主，海外版加 Gmail、Outlook；自定义 MCP；技能、插件、专家市场兼容 OpenClaw 生态；企业微信分「大圆」与 wecom-unified 两路接入；开放平台称 Skills 超 20 万、SkillPay 按次收费；11-23 起统一为插件；无接口的软件可用电脑操控 |
| [交互渠道]({{< relref "/docs/workbuddy/analysis/channels" >}}) | 桌面客户端为主入口；移动 App（12-08 起列为推荐）与五种即时通讯助理；截图提问；企业微信机器人进通讯录；有自己的 agent.qq.com 邮箱；据媒体已接 Slack、Telegram；电脑操控可直接操作微信桌面端 |
| [设备]({{< relref "/docs/workbuddy/analysis/devices" >}}) | 12-13 起单独成页。桌面端 Mac、Windows、国产 Linux、鸿蒙电脑执行，手机 App、小程序、即时通讯、网页只遥控；鸿蒙版累计下载 266 万次（官方数据转述）；12 月进入 Flyme AIOS 手机系统与雷鸟 iO 眼镜（合作方口径）；远程控制下线后在 5.13.0 回归；没有专用硬件 |
| [模型]({{< relref "/docs/workbuddy/analysis/models" >}}) | 混元、GLM、MiniMax、Kimi、DeepSeek 多模型并列，三档自选；可接自定义 API 与本地 Ollama；繁忙时排队；自家 Hy4 flash 限免、Step 5 当天接入；新模型上线常配积分折扣；国际版有 Gemini 4 Carbon |
| [安全]({{< relref "/docs/workbuddy/analysis/security" >}}) | 本机沙箱、分级审批、删除保护、自动备份、凭证检测；AI 审查与注入防护默认关闭；日志披露沙箱逃逸等修复；电脑操控与远程控制扩大操作面；电脑操控有应用禁止名单与（据社区解读的）内置分级，官方未写 |
| [隐私]({{< relref "/docs/workbuddy/analysis/privacy" >}}) | 记忆仅本人可见、不共享；自定义与本地模型可绕开 WorkBuddy；Buddy One 检索、云电脑、电脑操控截屏扩大数据范围；只有海外版可注销；训练用途、保存期限、导出均无说明 |
| [开放与价格]({{< relref "/docs/workbuddy/analysis/access-pricing" >}}) | 3 月正式发布，无邀请制；积分订阅 0/99/199/999 元四档，与 WorkBuddy Code 共享；Buddy One 积分跨产品共享，VIP 连续包月 700 元；企业旗舰版 198 元/人/月；优惠调整致歉返还 |
| [商业与规模]({{< relref "/docs/workbuddy/analysis/business" >}}) | 规模数字均为转述的腾讯口径（90 亿次请求、500 强覆盖 50%；社区文章转引三季报日活超 1000 万、年化毛收入超 5 亿美元）；尚无收入目标；Buddy One 让它成为腾讯办公的 Agent 底座；对手是豆包工作与千问办公 |
| [实际效果与可靠性]({{< relref "/docs/workbuddy/analysis/reliability" >}}) | 十余篇实测加一篇横评：汇总类任务多能完成，迁移四篇都成功，电脑操控五篇实测能做跨应用办公与 Blender 建模，但慢、结果需人工核对；数据遗漏、检索出错、审美、排队反复出现；横评 142 比 170 落后于豆包工作 |

## 资料缺口

- **规模与商业**：用户数、付费数；日活与收入的腾讯财报原文（目前只有社区转引）；「90 亿次任务请求」「500 强覆盖 50%」的一手出处与口径；Buddy One VIP 与企业版价格的官方出处（目前只有全天候科技）。
- **运行环境**：云电脑的规格、额度、计费与时长限制；本地任务的并发与时长上限；电脑操控的官方技术与安全说明（目前只有社区作者对本地文件的解读）。
- **隐私**：隐私政策原文；是否用于训练；保存期限、导出、注销；群聊等场景中他人信息的处理。
- **安全**：外部审计、漏洞赏金；5.1.0 沙箱逃逸问题的发现经过。
- **实测**：云电脑、远程控制、微信助理的实测；电脑操控的成功率与 Windows 上的耗时（现有计时只有一次 Mac 实测）；长期使用反馈；腾讯对实测问题的回应。
- **海外版**：开放地区、Pro+ 与 Ultra 的上线日期（12-11 定价页已列四档价格）、具体模型与连接器清单（腾讯官网文章提到的 Canva、GitHub、Morningstar、Notion）、Slack 与 Telegram 接入的官方说明。
- **相关产品**：腾讯 Handy Bot 与 WorkBuddy 的关系；移动端 App 各平台的上线时间（鸿蒙之外）；远程控制下线与回归的官方说明。
- **设备**：雷鸟 iO、Flyme AIOS 接入的方式与可用范围。
- **版本口径**：「截图提问」出自哪个版本（社区实测称 5.12.3，更新日志 5.12.3 只有修复项）。
